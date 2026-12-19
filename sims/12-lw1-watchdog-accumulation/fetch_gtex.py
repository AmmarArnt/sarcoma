#!/usr/bin/env python3
"""Sim 12 / step 1 — fetch REAL normal-tissue expression for the L-W1 K3 specificity test.

Downloads GTEx v8 median gene expression (TPM) across all normal tissue sites for:
  * the "silence" axis  — HLA class I heavy chains + B2M + the antigen-processing machinery
  * the "second signal" axis — NKG2D ligands (MICA/MICB/ULBP1-6) and DNAM-1 ligands (PVR, NECTIN2)
  * the proliferation axis — MKI67, and HLA-E (the NKG2A ligand) as the inhibitory counter-signal

Real data only. Caches raw JSON under this sim's data/ (gitignored) and records sha256 in MANIFEST.md.
A failed download is reported as a failure, never substituted.
"""
from __future__ import annotations
import os, json, hashlib, sys, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)
API = "https://gtexportal.org/api/v2/"
DATASET = "gtex_v8"

PANEL = {
    # --- the "radio silence" axis: MHC class I presentation ---
    "HLA-A": "silence", "HLA-B": "silence", "HLA-C": "silence", "B2M": "silence",
    "TAP1": "silence", "TAP2": "silence", "NLRC5": "silence",
    # --- the inhibitory counter-signal that is NOT classical MHC-I ---
    "HLA-E": "inhibitory",
    # --- candidate AND-gate second signals: NKG2D ligands (stress/DNA-damage induced) ---
    "MICA": "stress", "MICB": "stress", "ULBP1": "stress", "ULBP2": "stress",
    "ULBP3": "stress", "RAET1E": "stress", "RAET1G": "stress",
    # --- DNAM-1 ligands (the Nectin/TIGIT axis the catalog already carries) ---
    "PVR": "stress", "NECTIN2": "stress",
    # --- proliferation, the other candidate discriminator ---
    "MKI67": "proliferation", "TOP2A": "proliferation", "CCNB1": "proliferation",
}


def gencode_id(symbol: str) -> str | None:
    r = requests.get(API + "reference/gene",
                     params={"geneId": symbol, "page": 0, "itemsPerPage": 20}, timeout=45)
    r.raise_for_status()
    for g in r.json().get("data", []):
        if g.get("geneSymbolUpper") == symbol.upper() and g.get("geneType") == "protein coding":
            return g["gencodeId"]
    for g in r.json().get("data", []):
        if g.get("geneSymbolUpper") == symbol.upper():
            return g["gencodeId"]
    return None


def medians(gencode: str) -> list[dict]:
    r = requests.get(API + "expression/medianGeneExpression",
                     params={"gencodeId": gencode, "datasetId": DATASET, "itemsPerPage": 200},
                     timeout=60)
    r.raise_for_status()
    return r.json().get("data", [])


def main() -> None:
    out, failures = {}, []
    for sym in PANEL:
        try:
            gid = gencode_id(sym)
            if not gid:
                failures.append((sym, "no gencodeId resolved")); continue
            rows = medians(gid)
            if not rows:
                failures.append((sym, f"no expression rows for {gid}")); continue
            out[sym] = {"gencodeId": gid, "axis": PANEL[sym],
                        "medians": {d["tissueSiteDetailId"]: d["median"] for d in rows},
                        "unit": rows[0].get("unit")}
            print(f"  {sym:<9} {gid:<22} {len(rows)} tissues")
        except Exception as e:
            failures.append((sym, str(e)[:120]))
        time.sleep(0.15)

    if failures:
        print("\nFAILED DOWNLOADS (reported, not substituted):")
        for s, why in failures:
            print(f"  {s}: {why}")

    path = os.path.join(DATA, "gtex_v8_lw1_panel.json")
    blob = json.dumps({"dataset": DATASET, "api": API, "panel": out,
                       "failures": failures}, indent=1, sort_keys=True)
    with open(path, "w") as fh:
        fh.write(blob)
    print(f"\nwrote {path}")
    print(f"sha256 {hashlib.sha256(blob.encode()).hexdigest()}")
    print(f"genes retrieved: {len(out)} / {len(PANEL)}")
    if len(out) < len(PANEL) * 0.8:
        print("!! too many failures to proceed — reporting failure, not a result")
        sys.exit(2)


if __name__ == "__main__":
    main()
