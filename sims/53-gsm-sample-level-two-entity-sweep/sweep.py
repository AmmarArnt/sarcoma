#!/usr/bin/env python3
"""Sim 53 -- GEO SAMPLE-LEVEL (gsm entry type) sweep for the two-entity round-cell cohort,
plus the un-truncated re-issue of Sim 51's four series-level queries.

Night 20, 2026-12-30. Run by the orchestrator in the main thread. A SEARCH, not a
biological claim in any vector (golden rule 8).

==========================================================================
PRE-REGISTERED BEFORE THE RUN (ADR-0030 / ADR-0034)
==========================================================================
WHY THIS SIM EXISTS. Sim 51 (night 19) declared its own falsifier: GEO series-level
full-text search does not see a series whose SUMMARY never says "CIC" but whose SAMPLES
are labelled CIC. It also truncated two queries at retmax=60 (counts 136 and 167).
Night 19 handoff section 10 priority 6 names both as the next, cheapest unsearched
sources. This script closes exactly those two holes and nothing else.

K-53-A1 -- THE LIFT CRITERION. IDENTICAL to K-51-A1, deliberately unchanged, so a
different answer cannot come from a moved bar. The stall on L-V14-TWOENTITY-COHORT is
lifted ONLY IF at least one series satisfies ALL THREE:
  (a) >= 1 CIC-rearranged / CIC-DUX4 sample AND >= 1 EWSR1::ETS Ewing sample
      (an Ewing arm with a non-ETS partner, or with no fusion stated at sample level,
       does NOT satisfy (a) -- ADR-0032, the label's provider must say it);
  (b) both on a SINGLE platform (one GPL);
  (c) PRIMARY TUMOUR TISSUE -- not cell lines, not PDX, not a mouse model.
Clause (c) is NOT droppable (ADR-0034: a gate made too easy to clear). Additionally,
carried from night 19's two lane leads: a CIC arm of n = 1 has no within-branch
variance, so a series with a one-sample CIC arm is reported as NOT ESTIMABLE even if
(a)-(c) are literally met. That is stated here BEFORE the run so it is not a post-hoc
rescue of the stall.

K-53-G0 -- ADEQUACY GATE, evaluated FIRST. The gsm-level query must RECOVER GSE245914
(known from Sim 51 to carry a sample labelled CIC-DUX4 sarcoma) or at least one of
GSE60740 / GSE248116. If the sample-level query cannot find a series we already know
holds CIC-labelled samples, the query is blind and its nil means nothing.

WHAT THIS SCRIPT DOES NOT DO. It does not adjudicate. It enumerates candidate series
(every GSE reachable from a CIC-labelled GSM, and every GSE in the un-truncated
series-level result, minus Sim 51's 26) and saves their summaries and, for series
NEW relative to Sim 51, the per-sample characteristics. Adjudication against (a)-(c)
is done by reading those saved responses and is written in RESULTS.md.

THE SWEEP'S OWN FALSIFIER. GEO's gds index covers only what submitters typed; a CIC
sample labelled only "sarcoma" or "SRCS" is invisible to it. SRA, EGA, dbGaP,
cBioPortal, ICGC/TARGET and single-cell atlases remain unsearched.

ADR-0027: remote API reads. No sha256 of a stable object; the served-object
fingerprint (HTTP status, content-type, bytes, UTC timestamp) and the verbatim query
are recorded for every read, INCLUDING failed and rate-limited ones. A 429 is
rate-limited, NOT empty; it is re-issued and both attempts are rows.
"""
import json
import os
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
os.makedirs(RAW, exist_ok=True)
FP = os.path.join(RAW, "FINGERPRINTS.tsv")
EUT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

SIM51_SERIES = {
    "GSE328405", "GSE328406", "GSE328407", "GSE291596", "GSE289017", "GSE289137",
    "GSE279546", "GSE279467", "GSE276299", "GSE272957", "GSE269295", "GSE248117",
    "GSE248116", "GSE248040", "GSE245914", "GSE241369", "GSE241370", "GSE241371",
    "GSE221131", "GSE217874", "GSE206039", "GSE165032", "GSE165729", "GSE90978",
    "GSE60740", "GSE295623",
}

# Sample-level terms. Declared before the run; the list is not extended after seeing results.
GSM_TERMS = [
    '"CIC-DUX4"', '"CIC::DUX4"', '"CIC-rearranged"', '"CIC rearranged"',
    '"CIC-fused"', '"CIC fusion"', '"CIC-NUTM1"', '"CIC::NUTM1"',
    '"undifferentiated round cell sarcoma"', '"Ewing-like sarcoma"',
]
# Sim 51's four series-level queries, verbatim, re-issued un-truncated.
GSE_TERMS = ["CIC-DUX4", "CIC-rearranged", "CIC::DUX4", "undifferentiated round cell sarcoma"]


def fetch(label, url, ext="json", tries=4):
    out = os.path.join(RAW, f"{label}.{ext}")
    for attempt in range(1, tries + 1):
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        r = subprocess.run(
            ["curl", "-s", "--max-time", "90", "-o", out, "-w",
             "%{http_code}\t%{content_type}\t%{size_download}", url],
            capture_output=True, text=True)
        meta = r.stdout.strip() or "curl-failed\t\t0"
        with open(FP, "a") as fh:
            fh.write(f"{stamp}\t{label}\tattempt{attempt}\t{url}\t{meta}\t{os.path.relpath(out, HERE)}\n")
        code = meta.split("\t")[0]
        time.sleep(0.5)
        if code == "200":
            return out
        time.sleep(2.0 * attempt)  # 429 / 5xx: back off and re-issue; every attempt is a row
    return None


def esearch(label, term):
    url = EUT + "esearch.fcgi?db=gds&retmax=5000&retmode=json&term=" + urllib.parse.quote(term)
    p = fetch(label, url)
    if not p:
        return None, None
    try:
        d = json.load(open(p))["esearchresult"]
        return int(d["count"]), d["idlist"]
    except Exception as e:  # unparseable is a FAILURE, never a nil
        print(f"!! {label}: unparseable response ({e})")
        return None, None


def esummary(label, ids):
    res = {}
    for i in range(0, len(ids), 150):
        chunk = ids[i:i + 150]
        p = fetch(f"{label}_{i // 150}",
                  EUT + "esummary.fcgi?db=gds&retmode=json&id=" + ",".join(chunk))
        if not p:
            print(f"!! {label} chunk {i // 150}: FAILED -- {len(chunk)} ids unresolved")
            continue
        d = json.load(open(p)).get("result", {})
        for k in d.get("uids", []):
            res[k] = d[k]
    return res


def main():
    with open(FP, "w") as fh:
        fh.write("accessed_utc\tresource\tattempt\tquery\thttp\tcontent_type\tbytes\tsaved_as\n")

    # ---- 1. sample-level search -------------------------------------------------
    gsm_ids, failed = {}, []
    for n, t in enumerate(GSM_TERMS):
        cnt, ids = esearch(f"gsm_q{n}", f"{t} AND gsm[Entry Type]")
        if ids is None:
            failed.append(t)
            continue
        print(f"gsm-level  {t:45s} count={cnt:5d} returned={len(ids)}")
        for i in ids:
            gsm_ids.setdefault(i, set()).add(t)
    print(f"gsm-level union: {len(gsm_ids)} sample records; failed queries: {failed}")

    summ = esummary("gsm_summ", sorted(gsm_ids))
    series_from_gsm = {}
    for uid, rec in summ.items():
        gses = [g for g in str(rec.get("gse", "")).split(";") if g]
        for g in gses:
            series_from_gsm.setdefault("GSE" + g, []).append(
                (rec.get("accession"), rec.get("title"), sorted(gsm_ids.get(uid, []))))
    print(f"series reachable from those samples: {len(series_from_gsm)}")

    # ---- 2. un-truncated series-level re-issue ------------------------------------
    gse_uids = {}
    for n, t in enumerate(GSE_TERMS):
        cnt, ids = esearch(f"gse_q{n}", f"{t} AND gse[Entry Type]")
        if ids is None:
            failed.append(t)
            continue
        print(f"gse-level  {t:45s} count={cnt:5d} returned={len(ids)}")
        for i in ids:
            gse_uids.setdefault(i, set()).add(t)
    gsumm = esummary("gse_summ", sorted(gse_uids))
    series_from_gse = {rec.get("accession"): rec for rec in gsumm.values()}
    print(f"series from un-truncated series-level queries: {len(series_from_gse)}")

    # ---- 3. gate K-53-G0 -------------------------------------------------------
    known = {"GSE245914", "GSE60740", "GSE248116"}
    recovered = sorted(known & set(series_from_gsm))
    print(f"K-53-G0 adequacy gate: recovered {recovered} of {sorted(known)} -> "
          f"{'PASS' if recovered else 'FAIL -- sample-level query is blind'}")

    # ---- 4. candidates new relative to Sim 51 ---------------------------------
    all_series = set(series_from_gsm) | set(series_from_gse)
    new = sorted(all_series - SIM51_SERIES, key=lambda s: int(s[3:]))
    print(f"total distinct series: {len(all_series)}; NEW relative to Sim 51's 26: {len(new)}")

    # series-level summaries for new ones found only via samples
    need = [s for s in new if s not in series_from_gse]
    if need:
        cnt_ids = []
        for i in range(0, len(need), 40):
            term = " OR ".join(f"{s}[ACCN]" for s in need[i:i + 40])
            _, ids = esearch(f"newgse_lookup_{i // 40}", f"({term}) AND gse[Entry Type]")
            cnt_ids += ids or []
        extra = esummary("newgse_summ", sorted(set(cnt_ids)))
        for rec in extra.values():
            series_from_gse.setdefault(rec.get("accession"), rec)

    rows = []
    for s in new:
        rec = series_from_gse.get(s, {})
        rows.append({
            "series": s,
            "found_via": ("gsm" if s in series_from_gsm else "") + ("+gse" if s in _SERIES_LEVEL else ""),
            "n_samples": rec.get("n_samples"),
            "gpl": rec.get("gpl"),
            "taxon": rec.get("taxon"),
            "gdstype": rec.get("gdstype"),
            "title": rec.get("title"),
            "summary": (rec.get("summary") or "")[:600],
            "cic_labelled_samples_hit": len(series_from_gsm.get(s, [])),
            "example_sample_titles": [x[1] for x in series_from_gsm.get(s, [])[:6]],
        })
    json.dump(rows, open(os.path.join(HERE, "candidates_new.json"), "w"), indent=1)
    json.dump({k: v for k, v in series_from_gsm.items()},
              open(os.path.join(HERE, "series_from_gsm.json"), "w"), indent=1)
    for r in rows:
        print(f"\n{r['series']}  n={r['n_samples']} GPL{r['gpl']} [{r['taxon']}] {r['gdstype']} "
              f"via={r['found_via']} cic_gsm_hits={r['cic_labelled_samples_hit']}\n   {r['title']}")
    print(f"\nfailed queries (a failure is NOT a nil): {failed}")


_SERIES_LEVEL = set()  # accessions returned by the series-level queries themselves

if __name__ == "__main__":
    # populate _SERIES_LEVEL lazily inside main via a small wrapper
    _orig_esummary = esummary

    def _wrapped(label, ids):
        res = _orig_esummary(label, ids)
        if label == "gse_summ":
            _SERIES_LEVEL.update(r.get("accession") for r in res.values())
        return res

    esummary = _wrapped
    sys.exit(main())
