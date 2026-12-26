#!/usr/bin/env python3
"""Sim 38 fetch step — real data only, cached under this sim's own data/.

Night 14. Three acquisitions, each answering a named night-13 priority:

  PART A  SigCom LINCS metadata API — resolve the night-13 HTTP 504 on the combined
          `A673 x CRISPR Knockout` query.  Night 13 could not distinguish "A673 has no
          CRISPR-KO signatures" from "the endpoint timed out", and ADR-0026 forbids
          reporting a 504 as an absence.

          ⚠ THE NEGATIVE QUERY DOES NOT SETTLE IT, AND THAT IS ESTABLISHED TONIGHT, NOT
          ASSUMED.  The identical `A673 x CRISPR Knockout` request was issued four times
          in this session and returned BOTH `HTTP 200 []` (fast) and `HTTP 504 Gateway
          Timeout` (after 60 s).  An endpoint that intermittently 504s on a query cannot
          have its empty responses to that same query read as a verified zero — the
          empty body is as likely to be a failed enumeration as an answer.  Every
          attempt, with its status and wall-clock latency, is recorded.

          So Part A answers the question FROM THE POSITIVE SIDE instead: it paginates
          the unfiltered `pert_type = "CRISPR Knockout"` universe and censuses which
          cell lines actually appear.  The LINCS CRISPR-KO (XPR) arm uses a small fixed
          panel, so a saturated census of that panel decides A673's membership without
          relying on any negative response.
          STOPPING RULE, DECLARED BEFORE THE RUN: paginate in pages of 200 until either
          STOP_PAGES consecutive pages add no new cell line, or MAX_PAGES is reached.
          Report which of the two ended it — a run that ends on MAX_PAGES is NOT a
          saturated census and is reported as unsaturated.
          The per-line queries are still issued and recorded, as corroboration only.

  PART B  GSE159377 (GEO) — human umbilical vein endothelial cells, siNLRC5 vs siNC,
          n = 3 vs 3, VEGFA-165-stimulated, NO interferon.  Named by the night-13
          handoff as the unused second cell context.  It is also the IFN-LOW condition
          Sim 36 could not evaluate (NLRC5 sat below the 1.0 TPM floor in EndoC-betaH1
          without IFNa, so three of its four arms were NOT EVALUABLE).

  PART C  GSE233194 (GEO) — mouse B16F10 melanoma, sgNlrc5 vs sgScramble CRISPR KO,
          two sublines in vitro plus an in-vivo tumour arm.  A third cell context, a
          third species, and a CRISPR modality where Parts B and Sim 36's GEO arm are
          both siRNA.  Found tonight in the same GEO query night 13 ran (12 series);
          night 13 used one of the twelve.

  PART D  GSE203385 — re-probed, and the night-13 handoff's description of it is WRONG.
          It is recorded here as a provenance fact, not silently corrected.

Every download failure is reported, never silently skipped (CLAUDE.md s4).
sha256 is computed in-session for every file that lands on disk; no checksum is ever
copied from a landing page (ADR-0027).
"""
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)

UA = "sarcoma-research-lane/1.0"
SIGCOM_FIND = "https://maayanlab.cloud/sigcom-lincs/metadata-api/signatures/find"

# The ten lines Sim 36 (night 13) found NLRC5 CRISPR-KO signatures in.
# These are the ADEQUACY GATE for Part A: the identical query shape must return
# records for them, or A673's answer carries no information.
GATE_LINES = ["A375", "A549", "AGS", "BICR6", "ES2", "HT29", "MCF7", "PC3", "U251MG", "YAPC"]

# Round-cell / Ewing / sarcoma lines referenced anywhere in this repository,
# plus the LINCS-canonical spellings. Declared here, before the query.
ROUNDCELL_LINES = [
    "A673", "SKNMC", "SK-N-MC", "TC71", "TC-71", "RDES", "RD-ES", "A4573",
    "CHLA10", "CHLA-10", "CHLA9", "EWS502", "EW8", "TTC466", "SKES1", "SK-ES-1",
    "TE441T", "TE-441-T", "IB120", "KITRASRS", "U2OS", "SJSA1", "SAOS2", "HT1080",
    "RD", "RH30", "RH41", "A204", "SW872", "MESSA",
]

# Positive-side census parameters — DECLARED BEFORE THE RUN (ADR-0030).
PAGE = 200            # records per request
STOP_PAGES = 20       # consecutive pages adding no new cell line -> saturated
MAX_PAGES = 120       # hard cap; a run that ends here is reported UNSATURATED
N_REPEAT_A673 = 4     # how many times the contested query is repeated, all recorded

GEO_FILES = {
    # Part B
    "GSE159377_gene_exp_with_symbol.xls.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE159nnn/GSE159377/suppl/"
        "GSE159377_gene_exp_with_symbol.xls.gz",
    "GSE159377_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE159nnn/GSE159377/soft/GSE159377_family.soft.gz",
    # Part C
    "GSE233194_TDM_DESeq2_log2_plus1_normalized_count.csv.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE233nnn/GSE233194/suppl/"
        "GSE233194_TDM_DESeq2_log2_%2B1_normalized_count.csv.gz",
    "GSE233194_TDMa_DESeq2_log2_plus1_normalized_count.csv.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE233nnn/GSE233194/suppl/"
        "GSE233194_TDMa_DESeq2_log2_%2B1_normalized_count.csv.gz",
    "GSE233194_VIVO_DESeq2_log2_plus1_normalized_count.csv.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE233nnn/GSE233194/suppl/"
        "GSE233194_VIVO_DESeq2_log2_%2B1_normalized_count.csv.gz",
    "GSE233194_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE233nnn/GSE233194/soft/GSE233194_family.soft.gz",
}


def fetch(url, dest, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as r, open(dest, "wb") as f:
                f.write(r.read())
            return True, None
        except Exception as e:                                     # noqa: BLE001
            last = repr(e)
            print(f"  attempt {i+1}/{tries} failed for {url}: {e}", file=sys.stderr)
            time.sleep(2 + 2 * i)
    return False, last


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def post_find(where, limit=200, skip=0, timeout=35, tries=2):
    """Return (http_status_or_None, payload_or_error_string).

    Timeout is deliberately short (35 s, 2 tries): night 13's combined
    `A673 x CRISPR Knockout` query returned HTTP 504, so a hang is an expected
    outcome here and must be RECORDED as a named block, not waited out (ADR-0026).
    """
    body = json.dumps({"filter": {"where": where, "limit": limit, "skip": skip}}).encode()
    last = None
    for i in range(tries):
        req = urllib.request.Request(
            SIGCOM_FIND, data=body,
            headers={"Content-Type": "application/json", "User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, f"HTTPError {e.code}"
        except Exception as e:                                     # noqa: BLE001
            last = repr(e)
            time.sleep(1)
    return None, last


def geo_self(acc):
    """Fetch a GEO series' own text record. Returns (status, text)."""
    url = ("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?"
           + urllib.parse.urlencode({"acc": acc, "targ": "self",
                                     "form": "text", "view": "brief"}))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:                                         # noqa: BLE001
        return None, repr(e)


def head(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:                                              # noqa: BLE001
        return None


def main():
    prov = {
        "access_date": time.strftime("%Y-%m-%d"),
        "part_a_lincs": {"gate": {}, "roundcell": {}, "notes": []},
        "part_bc_geo": {},
        "part_d_gse203385": {},
        "failures": [],
    }

    # ---------------------------------------------------------------- PART A
    print("== PART A: SigCom LINCS CRISPR-Knockout availability by cell line ==")

    # A.0 — the contested query, repeated, every attempt recorded (ADR-0026).
    print(f"   A.0 the contested query `A673 x CRISPR Knockout`, {N_REPEAT_A673}x", flush=True)
    attempts = []
    for i in range(N_REPEAT_A673):
        t0 = time.time()
        st, res = post_find({"meta.cell_line": "A673", "meta.pert_type": "CRISPR Knockout"},
                            5, timeout=90, tries=1)
        attempts.append({"attempt": i + 1, "http_status": st,
                         "n_records": len(res) if isinstance(res, list) else None,
                         "error": None if isinstance(res, list) else res,
                         "latency_s": round(time.time() - t0, 1)})
        print(f"       attempt {i+1}: status={st} "
              f"n={len(res) if isinstance(res, list) else None} "
              f"({attempts[-1]['latency_s']} s)"
              f"{'' if isinstance(res, list) else '  <- ' + str(res)[:60]}", flush=True)
        time.sleep(2)
    statuses = {a["http_status"] for a in attempts}
    prov["part_a_lincs"]["contested_query_attempts"] = attempts
    prov["part_a_lincs"]["contested_query_verdict"] = (
        "INCONSISTENT — the same request returned more than one outcome, so an empty "
        "body from it is NOT a verified zero (ADR-0026)" if len(statuses) > 1
        else f"consistent: every attempt returned {statuses.pop()}")
    print(f"       -> {prov['part_a_lincs']['contested_query_verdict']}", flush=True)

    # A.1 — the positive-side census: which cell lines does the CRISPR-KO arm use?
    print(f"   A.1 positive-side census of pert_type='CRISPR Knockout' "
          f"(pages of {PAGE}, stop after {STOP_PAGES} barren pages, cap {MAX_PAGES})",
          flush=True)
    seen, pages, since_new, sampled, page_log = {}, 0, 0, 0, []
    ended = "MAX_PAGES"
    while pages < MAX_PAGES:
        t0 = time.time()
        st, res = post_find({"meta.pert_type": "CRISPR Knockout"}, PAGE,
                            skip=pages * PAGE, timeout=120, tries=2)
        if not isinstance(res, list):
            page_log.append({"page": pages, "http_status": st, "error": res,
                             "latency_s": round(time.time() - t0, 1)})
            print(f"       page {pages}: BLOCKED status={st} {str(res)[:50]}", flush=True)
            ended = f"BLOCKED at page {pages} (status {st}) — census is UNSATURATED"
            break
        pages += 1
        sampled += len(res)
        new = 0
        for s in res:
            cl = s.get("meta", {}).get("cell_line")
            key = cl if cl else "<<missing cell_line field>>"
            if key not in seen:
                new += 1
            seen[key] = seen.get(key, 0) + 1
        since_new = 0 if new else since_new + 1
        page_log.append({"page": pages - 1, "http_status": st, "n": len(res),
                         "new_cell_lines": new, "latency_s": round(time.time() - t0, 1)})
        if pages % 10 == 0 or new:
            print(f"       page {pages-1}: n={len(res)} new_lines={new} "
                  f"total_lines={len(seen)} ({page_log[-1]['latency_s']} s)", flush=True)
        if len(res) < PAGE:
            ended = f"END OF RESULT SET at page {pages-1} — census is COMPLETE"
            break
        if since_new >= STOP_PAGES:
            ended = (f"SATURATED — {STOP_PAGES} consecutive pages added no new cell line")
            break
    prov["part_a_lincs"]["census"] = {
        "pages_fetched": pages, "records_sampled": sampled,
        "stopping_rule": {"page": PAGE, "stop_pages": STOP_PAGES, "max_pages": MAX_PAGES},
        "ended_because": ended, "cell_line_counts": seen,
        "a673_in_census": "A673" in seen, "page_log": page_log,
    }
    print(f"       census ended: {ended}", flush=True)
    print(f"       {sampled} records, {len(seen)} distinct cell lines: {sorted(seen)}",
          flush=True)
    print(f"       A673 present in census: {'A673' in seen}", flush=True)

    # A.2 / A.3 — the per-line queries, CORROBORATION ONLY.
    #
    # ⚠ FAST-FAIL, and the reason is recorded rather than hidden: by the time A.1
    # finished, the endpoint had degraded to the point of returning 504 to the per-line
    # queries too (see `run_log_fetch_attempt1.txt`, where A375 and A549 both 504'd after
    # the census had already returned 8,400 records for them).  Waiting 90 s x 2 on each
    # of 40 queries buys nothing: the census in A.1 already answers the question from the
    # positive side, and ADR-0026 says a 504 is a NAMED BLOCK, not an absence.  So these
    # queries get ONE try and a SHORT timeout, and every block is recorded as a block.
    # A `n_records = None` row below means BLOCKED, never "zero".
    CORROB_TIMEOUT = 20
    print(f"   A.2 per-line corroboration — the ten gate lines Sim 36 used "
          f"(fast-fail, {CORROB_TIMEOUT}s, 1 try; blocks recorded as blocks)", flush=True)
    for line in GATE_LINES:
        st, res = post_find({"meta.cell_line": line, "meta.pert_type": "CRISPR Knockout"},
                            5, timeout=CORROB_TIMEOUT, tries=1)
        n = len(res) if isinstance(res, list) else None
        prov["part_a_lincs"]["gate"][line] = {
            "http_status": st, "n_records_capped_at_5": n,
            "error": None if n is not None else res,
            "reading": "records returned" if n else
            ("BLOCKED — not an absence (ADR-0026)" if n is None else "empty response")}
        print(f"   {line:10s} status={st} n={n}", flush=True)
        time.sleep(0.3)

    print("   A.3 round-cell / sarcoma lines, by name (corroboration only)", flush=True)
    for line in ROUNDCELL_LINES:
        st, res = post_find({"meta.cell_line": line, "meta.pert_type": "CRISPR Knockout"},
                            5, timeout=CORROB_TIMEOUT, tries=1)
        n_xpr = len(res) if isinstance(res, list) else None
        # The unfiltered probe characterises WHAT the line does carry. Limit 25 keeps
        # the request inside the timeout; it is a pert-type census, not a count.
        st2, res2 = post_find({"meta.cell_line": line}, 25, timeout=CORROB_TIMEOUT, tries=1)
        n_any = len(res2) if isinstance(res2, list) else None
        types = {}
        if isinstance(res2, list):
            for s in res2:
                t = s.get("meta", {}).get("pert_type", "?")
                types[t] = types.get(t, 0) + 1
        prov["part_a_lincs"]["roundcell"][line] = {
            "crispr_ko": {"http_status": st, "n_records": n_xpr,
                          "error": None if n_xpr is not None else res,
                          "reading": "records returned" if n_xpr else ("BLOCKED — not an absence (ADR-0026)" if n_xpr is None else "empty response")},
            "any_pert": {"http_status": st2, "n_records_capped_at_25": n_any,
                         "pert_type_counts": types,
                         "error": None if n_any is not None else res2},
        }
        print(f"   {line:10s} CRISPR-KO n={n_xpr} (status {st})   any-pert n<=25: {n_any} "
              f"types={types}", flush=True)
        time.sleep(0.3)

    # ---------------------------------------------------------------- PARTS B/C
    print("\n== PARTS B/C: GEO ==")
    for name, url in GEO_FILES.items():
        dest = os.path.join(DATA, name)
        if not os.path.exists(dest):
            ok, err = fetch(url, dest)
            if not ok:
                prov["failures"].append({"url": url, "error": err})
                print(f"  FAILED {name}: {err}")
                continue
        prov["part_bc_geo"][name] = {
            "url": url,
            "sha256_computed_in_session": sha256(dest),
            "bytes": os.path.getsize(dest),
        }
        print(f"  {name}  {prov['part_bc_geo'][name]['bytes']} B  "
              f"sha256 {prov['part_bc_geo'][name]['sha256_computed_in_session'][:16]}...")

    # ---------------------------------------------------------------- PART D
    print("\n== PART D: GSE203385 re-probe (night-13 handoff calls it 'the single-cell "
          "half, n = 68, named and unused') ==")
    st, txt = geo_self("GSE203385")
    rel = [l.strip() for l in txt.splitlines() if l.startswith("!Series_relation")]
    typ = [l.strip() for l in txt.splitlines() if l.startswith("!Series_type")]
    suppl_status = head("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE203nnn/GSE203385/suppl/")
    subs = {}
    for acc in ["GSE203384", "GSE203430"]:
        s2, t2 = geo_self(acc)
        design = [l.strip() for l in t2.splitlines() if l.startswith("!Series_overall_design")]
        subs[acc] = {"http_status": s2, "overall_design": design}
    prov["part_d_gse203385"] = {
        "http_status": st, "series_type": typ, "series_relation": rel,
        "suppl_dir_http_status": suppl_status, "subseries": subs,
    }
    print(f"   GSE203385 status={st}  suppl dir -> {suppl_status}")
    for r in rel:
        print(f"   {r}")
    for acc, v in subs.items():
        print(f"   {acc}: {v['overall_design']}")

    with open(os.path.join(HERE, "provenance.json"), "w") as f:
        json.dump(prov, f, indent=1, sort_keys=True)
    print("\nwrote provenance.json")
    if prov["failures"]:
        print(f"FAILURES: {len(prov['failures'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
