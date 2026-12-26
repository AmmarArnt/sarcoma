#!/usr/bin/env python3
"""Sim 36 fetch step — real data only, cached under this sim's own data/.

Downloads, with provenance recorded for MANIFEST.md:

  1. GSE202852 (GEO) — `processed_data.tsv.gz` + `family.soft.gz`.
     Human EndoC-betaH1 pancreatic beta-cells, siNLRC5 vs siCT, +/- IFNa, 8 h / 24 h,
     6 paired biological replicates = 48 samples.
  2. LINCS L1000 CRISPR-KO characteristic-direction (CD) signatures for NLRC5
     (SigCom LINCS metadata API -> per-signature TSV on lincs-dcic S3), plus a
     LINE-MATCHED NULL of other-gene KO signatures from the same cell lines.

NULL SELECTION IS DECLARED BEFORE THE RUN (ADR-0030): for each NLRC5 cell line we take
the FIRST `N_NULL_PER_LINE` CRISPR-KO signatures the metadata API returns for that
cell line, in API order, excluding any whose pert_name is NLRC5 or any class-I module
gene. No reselection, no second draw, no filtering on the result.

Every download failure is reported, never silently skipped (CLAUDE.md s4).
sha256 is computed in-session for every file that lands on disk.
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)

UA = "sarcoma-research-lane/1.0"
N_NULL_PER_LINE = 15          # declared before the run
NULL_API_FETCH = 40           # how many candidates to request per line before trimming
MODULE_GENES = ["HLA-A", "HLA-B", "HLA-C", "HLA-E", "B2M", "TAP1", "TAP2", "PSMB8", "PSMB9"]

GEO_FILES = {
    "GSE202852_processed_data.tsv.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE202nnn/GSE202852/suppl/GSE202852_processed_data.tsv.gz",
    "GSE202852_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE202nnn/GSE202852/soft/GSE202852_family.soft.gz",
}

SIGCOM_FIND = "https://maayanlab.cloud/sigcom-lincs/metadata-api/signatures/find"


def fetch(url, dest, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
                f.write(r.read())
            return True
        except Exception as e:                                  # noqa: BLE001
            print(f"  attempt {i+1}/{tries} failed for {url}: {e}", file=sys.stderr)
            time.sleep(2 + 2 * i)
    return False


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def post_find(where, limit, skip=0):
    body = json.dumps({"filter": {"where": where, "limit": limit, "skip": skip}}).encode()
    req = urllib.request.Request(SIGCOM_FIND, data=body,
                                 headers={"Content-Type": "application/json", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())


def main():
    prov = {"geo": {}, "lincs_nlrc5": {}, "lincs_null": {}, "failures": []}

    print("== GEO ==")
    for name, url in GEO_FILES.items():
        dest = os.path.join(DATA, name)
        if not os.path.exists(dest):
            if not fetch(url, dest):
                prov["failures"].append(url)
                print(f"  FAILED {name}")
                continue
        prov["geo"][name] = {"url": url, "sha256": sha256(dest), "bytes": os.path.getsize(dest)}
        print(f"  {name}  {prov['geo'][name]['bytes']} B  sha256 {prov['geo'][name]['sha256'][:16]}...")

    print("== LINCS NLRC5 CRISPR-KO signatures ==")
    sigs = post_find({"meta.pert_name": "NLRC5"}, 60)
    cells = {}
    for s in sigs:
        m = s["meta"]
        if m.get("pert_type") != "CRISPR Knockout" or not m.get("cell_line"):
            continue
        pid, lid = m.get("persistent_id"), m.get("local_id")
        if not (pid and lid):
            continue
        dest = os.path.join(DATA, "lincs", f"{lid}.tsv")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if not os.path.exists(dest):
            if not fetch(pid, dest):
                prov["failures"].append(pid)
                continue
        prov["lincs_nlrc5"][lid] = {
            "url": pid, "cell_line": m["cell_line"], "cmap_id": m.get("cmap_id"),
            "sha256_computed_in_session": sha256(dest),
            "sha256_as_published_in_metadata": m.get("sha256"),
            "disease": m.get("disease"), "tissue": m.get("tissue"),
        }
        cells.setdefault(m["cell_line"], []).append(lid)
    print(f"  {len(prov['lincs_nlrc5'])} NLRC5 signatures over {len(cells)} cell lines: "
          f"{sorted(cells)}")

    print("== LINCS line-matched null (other-gene KOs, same cell lines) ==")
    banned = set(MODULE_GENES) | {"NLRC5"}
    for cell in sorted(cells):
        cand = post_find({"meta.cell_line": cell, "meta.pert_type": "CRISPR Knockout"}, NULL_API_FETCH)
        taken = 0
        for s in cand:
            if taken >= N_NULL_PER_LINE:
                break
            m = s["meta"]
            if m.get("pert_name") in banned:
                continue
            pid, lid = m.get("persistent_id"), m.get("local_id")
            if not (pid and lid) or "/cd/xpr/" not in pid:
                continue
            dest = os.path.join(DATA, "lincs_null", f"{lid}.tsv")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if not os.path.exists(dest):
                if not fetch(pid, dest):
                    prov["failures"].append(pid)
                    continue
            prov["lincs_null"].setdefault(cell, []).append(
                {"local_id": lid, "pert_name": m.get("pert_name"), "url": pid,
                 "sha256_computed_in_session": sha256(dest)})
            taken += 1
        print(f"  {cell}: {taken} null signatures")

    with open(os.path.join(DATA, "provenance.json"), "w") as f:
        json.dump(prov, f, indent=1, sort_keys=True)
    print(f"\nfailures: {len(prov['failures'])}")
    for u in prov["failures"]:
        print("  FAILED:", u)


if __name__ == "__main__":
    main()
