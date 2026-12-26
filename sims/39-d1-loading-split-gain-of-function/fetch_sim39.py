#!/usr/bin/env python3
"""Sim 39 fetch step — real data only, cached under this sim's own data/.

Night 14, priority 3: `L-D1-LOADING-SPLIT` needs a CIC-DUX4 perturbation series that
nights 11-13 did not touch.  GSE165729, GSE291596 and GSE279467 are SPENT and the
night-14 task forbids re-running a spent series to manufacture a second night.

The GEO sweep run tonight (recorded in searches.json) enumerates every CIC::DUX4 series
in GEO.  Three previously-untouched series with an expression readout are taken:

  ARM A  GSE295623 — 293T, empty vector vs HA-CIC::DUX4, 3 v 3, May-2024 batch, logCPM.
  ARM B  GSE295624 — 293T, empty vector vs HA-CIC::DUX4, 3 v 3, April-2023 batch, logCPM.
         An INDEPENDENT BATCH of the same contrast from the same laboratory: independent
         on batch, CORRELATED on provider and cell background.  Disclosed, not hidden.
  ARM C  GSE248116 — human CIC-DUX4 SARCOMA lines CDS1/CDS2: shRNA CIC-DUX4 knockdown
         (2 shRNAs x 2 lines) and a p300 DEGRADER arm (2 experiments, CDS2).  Raw counts.
         ⚠ CORRELATED ON STUDY with GSE248040/GSE248117, which nights 6 and 9 used for
         CHROMATIN.  The expression half has never been used in this repository.

Arms A and B run the perturbation in the OPPOSITE DIRECTION from every night that has
touched this axis: the fusion is INTRODUCED, not suppressed.  Arm C runs it in the same
direction as nights 11/13 but in a different cell line and with a degrader rather than a
catalytic inhibitor.

Every download failure is reported, never silently skipped (CLAUDE.md s4).
sha256 computed in-session for every file on disk; nothing copied from a landing page.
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
ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"

# Series this repository has already consumed on the CIC-DUX4 axis, by night.
SPENT = {
    "GSE165729": "night 11 + 13 (iP300w expression) — SPENT",
    "GSE291596": "night 11 (CDK2/CDK9) — SPENT",
    "GSE279467": "night 11 (POLE) — SPENT",
    "GSE248040": "nights 6, 9 (chromatin)",
    "GSE248117": "named night 6 (chromatin)",
    "GSE291060": "night 8 (EWS::FLI1 degron — Ewing, not CIC)",
    "GSE328405": "night 11 (Kitra-SRS ENPP3)",
    "GSE165032": "nights 10, 11 (patient-derived models)",
    "GSE60740":  "nights 5, 10 (primary tumours)",
    "GSE34800":  "nights 5, 10, 11 (primary tumours)",
    "GSE245914": "night 11 (PDX)",
    "GSE277083": "night 8 (single cell, Ewing)",
}

GEO_QUERIES = [
    ('("CIC-DUX4"[All Fields] OR "CIC::DUX4"[All Fields] OR "CIC DUX4"[All Fields]) '
     'AND "gse"[Filter]'),
    ('(CIC[All Fields] AND DUX4[All Fields]) AND '
     '"expression profiling by high throughput sequencing"[DataSet Type]'),
    ('("CIC-rearranged"[All Fields] OR "CIC rearranged"[All Fields]) AND "gse"[Filter]'),
    ('(CIC[All Fields] AND DUX4[All Fields]) AND (knockdown[All Fields] OR siRNA[All Fields] '
     'OR shRNA[All Fields] OR degron[All Fields] OR inhibitor[All Fields] '
     'OR degrader[All Fields]) AND "gse"[Filter]'),
]

FILES = {
    "GSE295623_logcpm_May2024.txt.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295623/suppl/"
        "GSE295623_logcpm_May2024.txt.gz",
    "GSE295623_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295623/soft/GSE295623_family.soft.gz",
    "GSE295624_logcpm_April2023.txt.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295624/suppl/"
        "GSE295624_logcpm_April2023.txt.gz",
    "GSE295624_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295624/soft/GSE295624_family.soft.gz",
    "GSE248116_All_samples_data_counts.tsv.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248116/suppl/"
        "GSE248116_All_samples_data_counts.tsv.gz",
    "GSE248116_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248116/soft/GSE248116_family.soft.gz",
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


def eget(url, params, timeout=90):
    full = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(full, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, f"HTTPError {e.code}"
    except Exception as e:                                         # noqa: BLE001
        return None, repr(e)


def main():
    prov = {"access_date": time.strftime("%Y-%m-%d"), "files": {}, "failures": []}
    searches = {"access_date": time.strftime("%Y-%m-%d"), "queries": [], "series": {}}

    print("== GEO sweep: every CIC::DUX4 series, to show which are untouched (ADR-0026) ==")
    ids = set()
    for term in GEO_QUERIES:
        st, res = eget(ESEARCH, {"db": "gds", "term": term, "retmax": 300, "retmode": "json"})
        if isinstance(res, dict):
            r = res["esearchresult"]
            searches["queries"].append({"db": "gds", "term": term,
                                        "http_status": st, "count": r["count"],
                                        "ids": r["idlist"]})
            ids.update(r["idlist"])
            print(f"  count={r['count']:>4}  {term[:80]}")
        else:
            searches["queries"].append({"db": "gds", "term": term,
                                        "http_status": st, "error": res})
            print(f"  FAILED ({st}) {term[:80]}")
        time.sleep(0.4)

    ids = sorted(ids)
    for i in range(0, len(ids), 20):
        st, res = eget(ESUMMARY, {"db": "gds", "id": ",".join(ids[i:i + 20]),
                                  "retmode": "json"})
        if not isinstance(res, dict):
            print(f"  esummary FAILED ({st})")
            continue
        for k, v in res.get("result", {}).items():
            if k == "uids" or not isinstance(v, dict):
                continue
            acc = v.get("accession", "")
            searches["series"][acc] = {
                "n_samples": v.get("n_samples"), "gdstype": v.get("gdstype"),
                "title": v.get("title"), "taxon": v.get("taxon"),
                "status_in_this_repo": SPENT.get(acc, "NOT PREVIOUSLY USED"),
            }
        time.sleep(0.4)
    print(f"  {len(searches['series'])} series enumerated; "
          f"{sum(1 for v in searches['series'].values() if v['status_in_this_repo'] == 'NOT PREVIOUSLY USED')}"
          f" not previously used")

    print("\n== downloads ==")
    for name, url in FILES.items():
        dest = os.path.join(DATA, name)
        if not os.path.exists(dest):
            ok, err = fetch(url, dest)
            if not ok:
                prov["failures"].append({"url": url, "error": err})
                print(f"  FAILED {name}: {err}")
                continue
        prov["files"][name] = {"url": url,
                               "sha256_computed_in_session": sha256(dest),
                               "bytes": os.path.getsize(dest)}
        print(f"  {name}  {prov['files'][name]['bytes']} B  "
              f"sha256 {prov['files'][name]['sha256_computed_in_session'][:16]}...")

    with open(os.path.join(HERE, "provenance.json"), "w") as f:
        json.dump(prov, f, indent=1, sort_keys=True)
    with open(os.path.join(HERE, "searches.json"), "w") as f:
        json.dump(searches, f, indent=1, sort_keys=True)
    print("\nwrote provenance.json + searches.json")
    if prov["failures"]:
        print(f"FAILURES: {len(prov['failures'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
