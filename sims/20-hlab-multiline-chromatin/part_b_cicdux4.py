#!/usr/bin/env python
"""
Sim 20 Part B — GSE248040, the CIC-DUX4 chromatin series. MINED, and the first finding is a
VERIFIED ABSENCE.

NIGHT 6 (2026-12-22). Research simulation only — NOT medical advice, NOT a diagnosis.

----------------------------------------------------------------------------------------------
WHAT THIS PART SETTLES, AND WHAT IT CANNOT
----------------------------------------------------------------------------------------------
`sims/00-INDEX.md` and three successive handoffs name GSE248040 as "the CIC-DUX4 ChIP-seq resource,
still unmined", and the register lists `L-V34-HLAB-fn` as needing "a CIC-DUX4 line or a
primary-tumour EZH2i series".

**VERIFIED TONIGHT, ACROSS ALL 45 FILES IN THE SERIES: GSE248040 CONTAINS NO H3K27me3 TRACK.**
Assays present are H3K27ac, H3K4me1, H3K4me3, Input, p300, DUX4 (MNase), and siCTRL/siQ/siS
H3K27ac. Checked by string match over the complete `filelist.txt`, cached as
`data/GSE248040_filelist.txt`.

So GSE248040 **cannot** test whether PRC2 marks HLA-B in CIC-DUX4. That is a hard block, and per
ADR-0026 it is recorded as a claim about a SEARCH that has now been completed, not as a claim about
the world: *the series was fetched and enumerated; it has no repressive-mark track.*

WHAT IT CAN DO, and what this part therefore asks instead: GSE248040 carries ACTIVE marks on
**CIC2, CIC3, CIC4** plus the CDS1/CDS2 cell lines. If HLA-B is repressed in CIC-DUX4 the way it is
in Ewing, it should show **depleted ACTIVE marks** at HLA-B relative to HLA-A and HLA-C. That is a
DIFFERENT, WEAKER test than the H3K27me3 one — absence of activation is not evidence of PRC2 — and
it is labelled as such everywhere below.

----------------------------------------------------------------------------------------------
PRE-REGISTERED — fixed before first execution
----------------------------------------------------------------------------------------------
K-C0  CONTROL FIRST. Housekeeping (ACTB, GAPDH, RPL13A) must carry H3K4me3 > 2x genome mean and
      the HOX clusters must NOT be the top H3K4me3 loci. If the active-mark pipeline cannot
      identify active genes, nothing below is interpretable -> NOT TESTABLE.

K-C1  THE ACTIVE-MARK TEST. If HLA-B carries active marks at or above HLA-A and HLA-C in CIC-DUX4
      samples, then HLA-B is NOT selectively repressed on this branch, and the Ewing finding does
      not transfer to the branch carrying the joint-highest posterior.
      FIRES IF: HLA-B H3K4me3 is not the lowest of the three in a majority of CIC-DUX4 samples.

K-C2  INPUT CONTROL. Each sample's own Input track must not reproduce the H3K4me3 pattern. If
      Input shows the same HLA-B depletion, it is a coverage/mappability artefact, not chromatin.
      FIRES IF: HLA-B is also the lowest of the three in the Input tracks.
      NOTE: this series HAS Input, which GSE176400 did not — so this part can run a control the
      main sim could not.
"""
import json
from pathlib import Path

import numpy as np
import pyBigWig
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
ACCESS_DATE = "2026-12-22"

# GSM -> (sample, assay). Taken from the cached filelist, not from memory.
SAMPLES = {
    "GSM7905055": ("CIC2", "H3K27Ac"), "GSM7905056": ("CIC2", "H3K4me1"),
    "GSM7905057": ("CIC2", "H3K4me3"), "GSM7905058": ("CIC2", "Input"),
    "GSM7905059": ("CIC3", "H3K27Ac"), "GSM7905060": ("CIC3", "H3K4me1"),
    "GSM7905061": ("CIC3", "H3K4me3"), "GSM7905062": ("CIC3", "Input"),
    "GSM7905063": ("CIC4", "H3K27Ac"), "GSM7905064": ("CIC4", "H3K4me1"),
    "GSM7905065": ("CIC4", "H3K4me3"), "GSM7905066": ("CIC4", "Input"),
}
FNAME = {
    "GSM7905055": "CIC2_H3K27Ac", "GSM7905056": "CIC2_H3K4me1",
    "GSM7905057": "CIC2_H3K4me3", "GSM7905058": "CIC2_Input",
    "GSM7905059": "CIC3_H3K27Ac", "GSM7905060": "CIC3_H3K4me1",
    "GSM7905061": "CIC3_H3K4me3", "GSM7905062": "CIC3_Input",
    "GSM7905063": "CIC4_H3K27Ac", "GSM7905064": "CIC4_H3K4me1",
    "GSM7905065": "CIC4_H3K4me3", "GSM7905066": "CIC4_Input",
}

coords = json.loads((DATA / "ensembl_grch37_coords.json").read_text())
CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
HK = ["ACTB", "GAPDH", "RPL13A"]
HOX = ["HOXA9", "HOXA10", "HOXD10", "HOXD11"]


def promoter(c):
    if c["strand"] == 1:
        return max(0, c["start"] - 2000), c["start"] + 500
    return max(0, c["end"] - 500), c["end"] + 2000


def norm_chrom(bw, chrom):
    ch = bw.chroms()
    if chrom in ch:
        return chrom
    bare = chrom.replace("chr", "")
    return bare if bare in ch else None


print("=" * 94)
print("Sim 20 Part B — GSE248040 CIC-DUX4 chromatin. VERIFIED: no H3K27me3 track in the series.")
print(f"access date {ACCESS_DATE} · hg19 · remote bigWig")
print("Research simulation only — not medical advice, not a diagnosis.")
print("=" * 94)

res = {}
hdrs = {}
for gsm, (samp, assay) in SAMPLES.items():
    url = (f"https://ftp.ncbi.nlm.nih.gov/geo/samples/{gsm[:-3]}nnn/{gsm}/suppl/"
           f"{gsm}_{FNAME[gsm]}.bw")
    try:
        bw = pyBigWig.open(url)
    except Exception as e:
        print(f"  {samp} {assay}: OPEN FAILED {str(e)[:60]}")
        continue
    h = bw.header()
    gmean = h["sumData"] / h["nBasesCovered"] if h["nBasesCovered"] else None
    hdrs[f"{samp}_{assay}"] = {"gsm": gsm, "url": url, **h, "genome_mean": gmean}
    if not gmean:
        bw.close()
        continue
    per = {}
    for g in CLASS_I + HK + HOX:
        if g not in coords:
            continue
        c = coords[g]
        ch = norm_chrom(bw, c["chrom"])
        if ch is None:
            continue
        ps, pe = promoter(c)
        try:
            pm = bw.stats(ch, ps, pe, type="mean")[0]
        except Exception:
            pm = None
        per[g] = (float(pm) / gmean) if pm else 0.0
    res.setdefault(samp, {})[assay] = per
    bw.close()
    print(f"  {samp} {assay}: {len(per)} loci (genome mean {gmean:.4f})")

samps = sorted(res.keys())

# ---------------------------------------------------- K-C0
print("\n" + "=" * 94)
print("[K-C0] CONTROL — can the pipeline identify ACTIVE genes? Evaluated first.")
print("=" * 94)
ok = []
for s in samps:
    k4 = res[s].get("H3K4me3", {})
    if not k4:
        continue
    hk = np.median([k4[g] for g in HK if g in k4])
    hx = np.median([k4[g] for g in HOX if g in k4])
    p = hk > 2.0 and hk > hx
    ok.append(p)
    print(f"  {s}: housekeeping H3K4me3 {hk:7.2f}x · HOX {hx:6.2f}x  {'PASS' if p else 'fail'}")
k_c0 = not (sum(ok) > len(ok) / 2)
print(f"  ==> K-C0 {'FAILS — NOT TESTABLE' if k_c0 else 'PASSES'}")

out = {"access_date": ACCESS_DATE, "series": "GSE248040",
       "verified_no_h3k27me3": True,
       "assays_present": ["H3K27ac", "H3K4me1", "H3K4me3", "Input", "p300", "DUX4(MNase)"],
       "K-C0": "FAIL" if k_c0 else "PASS", "per_sample": res, "headers": hdrs}

if not k_c0:
    # ------------------------------------------------ K-C1
    print("\n" + "=" * 94)
    print("[K-C1] THE ACTIVE-MARK TEST — is HLA-B the LEAST active class-I gene in CIC-DUX4?")
    print("=" * 94)
    for assay in ("H3K4me3", "H3K27Ac", "H3K4me1"):
        print(f"\n  --- {assay} (promoter, fold over genome mean) ---")
        print(f"  {'sample':8s} {'HLA-A':>9s} {'HLA-B':>9s} {'HLA-C':>9s}   lowest")
        lows = []
        for s in samps:
            d = res[s].get(assay, {})
            if not all(g in d for g in CLASS_I):
                continue
            vals = {g: d[g] for g in CLASS_I}
            lo = min(vals, key=vals.get)
            lows.append(lo == "HLA-B")
            print(f"  {s:8s} {vals['HLA-A']:9.3f} {vals['HLA-B']:9.3f} {vals['HLA-C']:9.3f}   {lo}")
        if lows:
            print(f"    HLA-B lowest in {sum(lows)}/{len(lows)} samples")
            out.setdefault("k_c1", {})[assay] = {"hla_b_lowest": int(sum(lows)), "n": len(lows)}

    k4lows = out.get("k_c1", {}).get("H3K4me3", {})
    k_c1 = not (k4lows.get("hla_b_lowest", 0) > k4lows.get("n", 1) / 2)
    print(f"\n  ==> K-C1 {'FIRES — HLA-B is NOT selectively inactive in CIC-DUX4' if k_c1 else 'does NOT fire'}")
    out["K-C1_fired"] = bool(k_c1)

    # ------------------------------------------------ K-C2 input control
    print("\n" + "=" * 94)
    print("[K-C2] INPUT CONTROL — does the Input track reproduce the pattern? (artefact check)")
    print("=" * 94)
    print(f"  {'sample':8s} {'HLA-A':>9s} {'HLA-B':>9s} {'HLA-C':>9s}   lowest")
    ilows = []
    for s in samps:
        d = res[s].get("Input", {})
        if not all(g in d for g in CLASS_I):
            continue
        vals = {g: d[g] for g in CLASS_I}
        lo = min(vals, key=vals.get)
        ilows.append(lo == "HLA-B")
        print(f"  {s:8s} {vals['HLA-A']:9.3f} {vals['HLA-B']:9.3f} {vals['HLA-C']:9.3f}   {lo}")
    k_c2 = bool(ilows) and (sum(ilows) > len(ilows) / 2)
    print(f"\n  HLA-B lowest in Input in {sum(ilows)}/{len(ilows)} samples")
    print(f"  ==> K-C2 {'FIRES — coverage artefact, the H3K4me3 result is NOT interpretable' if k_c2 else 'does NOT fire — pattern is not an Input artefact'}")
    out["K-C2_fired"] = bool(k_c2)

(DATA / "sim20_partB_cicdux4.json").write_text(json.dumps(out, indent=1))
print("\nwrote data/sim20_partB_cicdux4.json")
print("Research simulation / hypothesis generation only. Not medical advice.")
