#!/usr/bin/env python3
"""Fetch real PubMed records (PMID + title + abstract + journal/year/DOI) as JSONL.

Why this exists: golden rule 1. The worst failure mode in this project is a
plausible-looking fabricated citation. Every record this script emits came from NCBI
E-utilities in this run, so a PMID it prints is a PMID that exists. It is the intended
front end for `scripts/research_models.py rank`:

    python scripts/pubmed_fetch.py --query '(CIC-DUX4) AND (EZH2 OR "MHC class I")' \
        --retmax 60 --out /tmp/hits.jsonl
    python scripts/research_models.py rank --query "does EZH2 inhibition restore MHC-I" \
        --candidates /tmp/hits.jsonl --rerank --top 15

What it does NOT do (deliberately):
  - It does not assign an evidence tier, a Directness rung, or a confidence. Those come
    from an agent reading the source (sarcoma-contract, docs/08, docs/10).
  - An abstract is not full text. A claim sourced only from what this returns stays
    `[VERIFY]` until checked against the live full source (ADR-0020, docs/09).
  - It does not know retraction or trial status. Perishable facts are re-verified live
    every session - `--check-retraction` only surfaces PubMed's own publication types
    and is a prompt to look, not a clearance.

Network failures are reported, never papered over: if E-utilities is unreachable the
script exits 3 and writes nothing, so the caller records the step as NOT RUN.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EXIT_UNAVAILABLE = 3

# NCBI asks automated clients to identify themselves with a tool name. We send a generic
# project tool name and NO contact address - never the maintainer's email (privacy).
TOOL = "sarcoma-research-sim"

RETRACTION_TYPES = {
    "Retracted Publication",
    "Retraction of Publication",
    "Expression of Concern",
    "Published Erratum",
}


#: NCBI allows 3 requests/second unauthenticated, 10 with an API key. Exceeding it is
#: answered with HTTP 400/429, so every request goes through one throttle.
_API_KEY = os.environ.get("NCBI_API_KEY")
_MIN_INTERVAL = 0.11 if _API_KEY else 0.36
_last_call = 0.0


def _throttle() -> None:
    global _last_call
    wait = _MIN_INTERVAL - (time.monotonic() - _last_call)
    if wait > 0:
        time.sleep(wait)
    _last_call = time.monotonic()


def _get(endpoint: str, params: dict, retries: int = 5, post: bool = False) -> bytes:
    """Call an E-utilities endpoint. `post` sends the params in the body, which is what
    NCBI asks for when the id list is long (a long GET URL is itself a 400)."""
    params = {**params, "tool": TOOL}
    if _API_KEY:
        params["api_key"] = _API_KEY
    body = urllib.parse.urlencode(params).encode()
    url = f"{EUTILS}/{endpoint}"
    last = ""
    for attempt in range(retries):
        _throttle()
        try:
            if post:
                req = urllib.request.Request(
                    url, data=body,
                    headers={"User-Agent": TOOL,
                             "Content-Type": "application/x-www-form-urlencoded"},
                )
            else:
                req = urllib.request.Request(f"{url}?{body.decode()}",
                                             headers={"User-Agent": TOOL})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            # 400 here is usually rate-limiting, not a malformed query, so it is retried.
            if e.code in (400, 429, 500, 502, 503):
                time.sleep(1.5 * (2 ** attempt))
                continue
            break
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {str(e)[:120]}"
            time.sleep(1.5 * (2 ** attempt))
    sys.stderr.write(
        f"PUBMED UNAVAILABLE: {endpoint} failed after {retries} attempts ({last}).\n"
        "Set NCBI_API_KEY for a higher rate limit if this persists.\n"
        "Record the step as NOT RUN and do not invent citations (CLAUDE.md golden rule 1).\n"
    )
    sys.exit(EXIT_UNAVAILABLE)


def esearch(query: str, retmax: int, mindate: str | None, maxdate: str | None) -> list[str]:
    params = {"db": "pubmed", "term": query, "retmax": str(retmax), "retmode": "json"}
    if mindate or maxdate:
        params.update({"datetype": "pdat", "mindate": mindate or "1900/01/01",
                       "maxdate": maxdate or "3000/01/01"})
    data = json.loads(_get("esearch.fcgi", params))
    res = data.get("esearchresult", {})
    if "ERROR" in res:
        sys.exit(f"error: PubMed rejected the query: {res['ERROR']}")
    return list(res.get("idlist", []))


def _text(node) -> str:
    """Flatten an element's text, including structured-abstract children."""
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def efetch(pmids: list[str], batch: int = 100) -> list[dict]:
    records: list[dict] = []
    for i in range(0, len(pmids), batch):
        chunk = pmids[i : i + batch]
        xml = _get("efetch.fcgi", {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"},
                   post=True)
        root = ET.fromstring(xml)
        for art in root.findall(".//PubmedArticle"):
            pmid = _text(art.find(".//PMID"))
            title = _text(art.find(".//ArticleTitle"))

            # Structured abstracts: keep the section labels, they carry meaning.
            parts = []
            for ab in art.findall(".//Abstract/AbstractText"):
                label = ab.get("Label")
                body = _text(ab)
                parts.append(f"{label}: {body}" if label else body)
            abstract = " ".join(p for p in parts if p)

            pub_types = [_text(t) for t in art.findall(".//PublicationType")]
            doi = next(
                (_text(x) for x in art.findall(".//ArticleId") if x.get("IdType") == "doi"), None
            )
            pmc = next(
                (_text(x) for x in art.findall(".//ArticleId") if x.get("IdType") == "pmc"), None
            )
            year = _text(art.find(".//Journal/JournalIssue/PubDate/Year")) or _text(
                art.find(".//Journal/JournalIssue/PubDate/MedlineDate")
            )[:4]

            records.append({
                "id": f"PMID:{pmid}",
                "pmid": pmid,
                "title": title,
                "abstract": abstract,
                "journal": _text(art.find(".//Journal/Title")),
                "year": year,
                "doi": doi,
                "pmc": pmc,
                "publication_types": pub_types,
                "flags": sorted(set(pub_types) & RETRACTION_TYPES),
                "has_abstract": bool(abstract),
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            })
    return records


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--query", required=True, help="PubMed query string (full E-utilities syntax).")
    ap.add_argument("--retmax", type=int, default=50, help="Max records (default 50).")
    ap.add_argument("--mindate", help="Earliest publication date, YYYY or YYYY/MM/DD.")
    ap.add_argument("--maxdate", help="Latest publication date, YYYY or YYYY/MM/DD.")
    ap.add_argument("--out", help="Write JSONL here (default: stdout).")
    ap.add_argument("--require-abstract", action="store_true",
                    help="Drop records with no abstract (they cannot be ranked or triaged).")
    ap.add_argument("--summary", action="store_true",
                    help="Print a short human summary to stderr as well.")
    args = ap.parse_args()

    pmids = esearch(args.query, args.retmax, args.mindate, args.maxdate)
    if not pmids:
        sys.stderr.write(f"no PubMed hits for: {args.query}\n")
        return
    records = efetch(pmids)
    if args.require_abstract:
        records = [r for r in records if r["has_abstract"]]

    out = "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n"
    if args.out:
        Path(args.out).write_text(out, encoding="utf-8")
        sys.stderr.write(f"wrote {len(records)} record(s) -> {args.out}\n")
    else:
        sys.stdout.write(out)

    if args.summary or args.out:
        flagged = [r for r in records if r["flags"]]
        no_abs = [r for r in records if not r["has_abstract"]]
        sys.stderr.write(
            f"query      : {args.query}\n"
            f"pmids found: {len(pmids)}  records parsed: {len(records)}\n"
            f"no abstract: {len(no_abs)}\n"
            f"FLAGGED    : {len(flagged)}"
            + (" -> " + ", ".join(f"PMID:{r['pmid']}({'/'.join(r['flags'])})" for r in flagged)
               if flagged else "")
            + "\nReminder: abstracts are not full text. Claims stay [VERIFY] until the live\n"
              "source is checked (ADR-0020, docs/09). Flags are a prompt to look, not a verdict.\n"
        )


if __name__ == "__main__":
    main()
