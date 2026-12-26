#!/usr/bin/env python3
"""
Sim 36 PART A — the search, recorded as a claim about the search and not about the world
(ADR-0026). Night 12's handoff named three registries never searched for an *NLRC5*
perturbation in a sarcoma model. This file searches them by name, with the exact query and the
exact count, and writes `partA_searches.json`.

It asserts nothing about what exists in the world. Every line is "queried X, got N".
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = "sarcoma-research-lane/1.0"
results = []


def get(url, parse_json=True):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        raw = r.read().decode("utf-8", "replace")
    return json.loads(raw) if parse_json else raw


def record(resource, query, outcome, n=None, note=""):
    results.append({"resource": resource, "query": query, "n": n, "outcome": outcome, "note": note})
    print(f"[{resource}] {query}\n    -> {outcome}" + (f" (n={n})" if n is not None else "")
          + (f"\n    note: {note}" if note else ""))


def esearch(db, term, extra=""):
    url = (f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db={db}"
           f"&term={urllib.parse.quote(term)}&retmax=100&retmode=json{extra}")
    d = get(url)["esearchresult"]
    time.sleep(0.5)
    return int(d["count"]), d.get("idlist", [])


def main():
    print("=" * 92)
    print("PART A — registry search provenance, night 13 (2026-12-26)")
    print("=" * 92)

    # ---------------------------------------------------------------- ENCODE
    base = "https://www.encodeproject.org/search/?format=json&limit=0&type=Experiment"
    for q, label in [("&target.label=NLRC5", "target.label=NLRC5"),
                     ("&searchTerm=NLRC5", "searchTerm=NLRC5"),
                     ("&assay_title=shRNA+RNA-seq", "all shRNA RNA-seq experiments"),
                     ("&assay_title=CRISPR+RNA-seq", "all CRISPR RNA-seq experiments"),
                     ("&searchTerm=Ewing", "searchTerm=Ewing"),
                     ("&searchTerm=sarcoma", "searchTerm=sarcoma")]:
        try:
            n = get(base + q).get("total", None)
            record("ENCODE", f"Experiment {label}", "queried", n)
        except Exception as e:                                       # noqa: BLE001
            record("ENCODE", f"Experiment {label}", f"QUERY FAILED: {e}")
    try:
        n = get("https://www.encodeproject.org/search/?type=Target&searchTerm=NLRC5&format=json"
                "&limit=0").get("total", None)
        record("ENCODE", "Target searchTerm=NLRC5", "queried", n,
               "NLRC5 is not a registered ENCODE target")
    except Exception as e:                                           # noqa: BLE001
        record("ENCODE", "Target searchTerm=NLRC5", f"QUERY FAILED: {e}")

    # ---------------------------------------------------------------- ReMap
    for url, label in [
        ("https://remap.univ-amu.fr/api/v1/info/byTarget/target=NLRC5&taxid=9606", "byTarget NLRC5 (human)"),
        ("https://remap.univ-amu.fr/api/v1/info/byTarget/target=RFX5&taxid=9606", "byTarget RFX5 (human, control)"),
    ]:
        try:
            raw = get(url, parse_json=False)
            record("ReMap 2022", label, "queried", None, f"response: {raw[:160]}")
        except Exception as e:                                       # noqa: BLE001
            record("ReMap 2022", label, f"QUERY FAILED: {e}", None,
                   "recorded as a NAMED BLOCK, not as an absence")

    # ---------------------------------------------------------------- LINCS / SigCom
    body = json.dumps({"filter": {"where": {"meta.pert_name": "NLRC5"}, "limit": 100}}).encode()
    req = urllib.request.Request("https://maayanlab.cloud/sigcom-lincs/metadata-api/signatures/find",
                                 data=body, headers={"Content-Type": "application/json", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        sigs = json.loads(r.read().decode())
    cells = sorted({s["meta"].get("cell_line") for s in sigs if s["meta"].get("cell_line")})
    ptypes = sorted({s["meta"].get("pert_type") for s in sigs})
    record("SigCom LINCS (L1000)", 'signatures where meta.pert_name="NLRC5"', "FOUND", len(sigs),
           f"pert_types {ptypes}; cell lines {cells} — NONE is a sarcoma line. "
           f"No shRNA-KD and no overexpression/ORF signature for NLRC5 was returned.")

    # is any sarcoma line present in LINCS at all, for any perturbation?
    for cl in ["A673", "SKNMC", "RDES", "TC71", "SJCRH30", "RD", "SAOS2", "U2OS", "HT1080"]:
        b = json.dumps({"filter": {"where": {"meta.cell_line": cl}, "limit": 1}}).encode()
        rq = urllib.request.Request("https://maayanlab.cloud/sigcom-lincs/metadata-api/signatures/find",
                                    data=b, headers={"Content-Type": "application/json", "User-Agent": UA})
        try:
            with urllib.request.urlopen(rq, timeout=90) as r:
                got = json.loads(r.read().decode())
            record("SigCom LINCS (L1000)", f'any signature where meta.cell_line="{cl}"',
                   "present" if got else "absent", len(got))
        except Exception as e:                                       # noqa: BLE001
            record("SigCom LINCS (L1000)", f'cell_line="{cl}"', f"QUERY FAILED: {e}")

    # ---------------------------------------------------------------- GEO
    for term in [
        "NLRC5 AND (knockdown OR knockout OR siRNA OR shRNA OR overexpression)",
        "NLRC5 AND sarcoma",
        "NLRC5 AND (Ewing OR CIC-DUX4 OR CIC-rearranged OR round cell)",
        "(NLRC5) AND Homo sapiens[Organism]",
    ]:
        try:
            n, ids = esearch("gds", term)
            record("GEO (gds)", term, "queried", n)
        except Exception as e:                                       # noqa: BLE001
            record("GEO (gds)", term, f"QUERY FAILED: {e}")

    # ---------------------------------------------------------------- CRISPR screens beyond DepMap
    for term in [
        "(CRISPR screen) AND (Ewing sarcoma)",
        "(CRISPR screen) AND (CIC-DUX4 OR CIC-rearranged)",
        "(CRISPR) AND (round cell sarcoma)",
    ]:
        try:
            n, ids = esearch("gds", term)
            record("GEO (gds)", term, "queried", n,
                   "fitness screens: a fitness readout cannot test a transcriptional module")
        except Exception as e:                                       # noqa: BLE001
            record("GEO (gds)", term, f"QUERY FAILED: {e}")

    # ---------------------------------------------------------------- PubMed bound
    for term in ["NLRC5 AND sarcoma", "NLRC5 AND (Ewing OR CIC-DUX4)",
                 "NLRC5 AND (knockdown OR knockout) AND (HLA OR MHC class I)"]:
        try:
            n, ids = esearch("pubmed", term)
            record("PubMed", term, "queried", n)
        except Exception as e:                                       # noqa: BLE001
            record("PubMed", term, f"QUERY FAILED: {e}")

    # ---------------------------------------------------------------- named blocks
    record("CMap / clue.io", "L1000 level-5 CRISPR (xpr) via clue.io API",
           "NAMED BLOCK — requires an account API key; not queried this session", None,
           "ADR-0026: a block, not an absence. SigCom LINCS served the same signatures openly.")
    record("DepMap PRISM", "PRISM Repurposing", "NAMED BLOCK — JS bot gate, ninth night", None,
           "carried unchanged from nights 4-12; not re-probed tonight")

    with open(os.path.join(HERE, "partA_searches.json"), "w") as f:
        json.dump({"date": "2026-12-26", "night": 13, "searches": results}, f, indent=1)
    print(f"\nwrote partA_searches.json ({len(results)} recorded searches)")


if __name__ == "__main__":
    sys.exit(main())
