#!/usr/bin/env python3
"""
Sim 26 — The D1 (CIC-DUX4) branch gets cell lines and a CAUSAL arm
===================================================================

Night 9 of the nightly research lane (2026-12-24, started early at the owner's
request). Lead under test: `L-D1-MHCI-chromatin` (FH-N6.1), opened on night 6 at
confidence 0.35 on THREE primary tumours and never revisited.

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not medical advice, not a
diagnosis, not a testing or treatment recommendation. The unit of analysis is a
disease phenotype, not a person (SCOPE.md, ADR-0028).

WHY THIS LANE, AND WHY NOW
--------------------------
The single largest structural weakness in this register is that `L-V34-HLAB` is
`OWNER-READY` on three nights of chromatin data in which **every sample is
Ewing/EWSR1::ETS** — P1 on the Directness ladder, and this case has **no P0
anchor** (CASE-BASELINE.md §5a). The D1 branch carries one of the two
joint-highest driver posteriors (0.311 vs D4 0.306, overlapping 90% CIs, Sim 13)
and is almost absent from the chromatin evidence.

Night 6 got three CIC-DUX4 primary tumours out of GSE248040 and found
**K-C1 FIRED**: *HLA-B* is the least-active class-I gene in **0/3** samples; it
carries H3K4me3 3.115x / 6.444x / 15.569x. That is the one piece of CIC-DUX4
chromatin evidence in the repo and it points AWAY from the Ewing chromatin row
transferring. It is n = 3, observational, with no replicates and no comparator.

Night 8's source sweep found what night 6 missed: **GSE248117, the superseries**,
carries CIC-DUX4 **cell lines** (CDS1, CDS2) with replicated H3K27ac / H3K4me1 /
H3K4me3 / Input, **a siCIC-DUX4 H3K27ac arm** (two independent siRNAs), and a
**degrader arm**. Night 8 named it and did not run it.

DISCLOSED BEFORE THE RUN — the independence and correlation structure
--------------------------------------------------------------------
* Independent of night 6 on **SAMPLE TYPE** (cell lines vs primary tumours) and
  on **DIRECTION** (perturbation vs observation).
* **CORRELATED on provider and laboratory**: GSE248117 is the superseries of
  GSE248040. Same depositor, same lab. The register is to record this, not to
  claim three clean axes.
* **ACTIVE MARKS ONLY.** There is no H3K27me3 track anywhere in GSE248117, so
  this sim **cannot** test the repressive-mark alternative. Night 8 verified that
  no repressive-mark chromatin data exists for ANY CIC-DUX4 model in GEO, SRA,
  ArrayExpress/BioStudies or ENCODE. That is a verified absence, not a gap.
* hg19/GRCh37 throughout (chr1 = 249,250,621 in every served header).

NORMALISATION, DECLARED (ADR-0027)
----------------------------------
Signal is read by HTTP range request from the served bigWig; **no whole file is
downloaded, so no sha256 is computed** — a served-object fingerprint (exact URL +
the header read from the remote object + access date) is recorded instead.
For each track the statistic is `mean(interval) / (sumData / nBasesCovered)`,
i.e. fold enrichment over that file's own genome-wide mean, identical to Sim 20's
method. Where a matched Input exists the **input-normalised** value
`fold(ChIP) / fold(Input)` is ALSO reported. What this fails to control for:
copy-number state (a deletion reads as an unmarked locus — Sim 17's *CDKN2A*
lesson), mappability in the MHC region, and the HLA polymorphism confound that
Sim 20's K-M3 addressed and this sim does not re-run.

PRE-REGISTERED KILL CRITERIA — fixed before first execution
============================================================
Evaluation order is fixed. A1/C0 are ADEQUACY GATES and are evaluated FIRST
(the Sim 14 branch-order rule: statistical significance must never outrank assay
adequacy).

K-26-A1  ADEQUACY, FIRST, per track. A track is a DEAD ASSAY and is excluded
         before anything else if the three housekeeping promoters (*ACTB*,
         *GAPDH*, *RPL13A*) do not reach fold >= 1.5 for an H3K4me3/H3K27ac
         track. Sim 20's EW24 and RH1 were dead assays, not counter-examples;
         this criterion exists so that is caught before it becomes a result.

K-26-B1  THE PRE-REGISTERED REVERSAL. *HLA-B* is the LEAST-active class-I gene
         (lowest H3K4me3 promoter fold among HLA-A/B/C) in a MAJORITY of the
         CIC-DUX4 CELL LINE samples. If this FIRES, night 6's "promoters are
         competent on the D1 branch" reading does not transfer from tumours to
         cell lines, and FH-N6.1 is sample-type-specific.
         PREDICTION REGISTERED NOW: it does NOT fire (night 6 saw 0/3).

K-26-C0  ADEQUACY FOR THE CAUSAL ARM, FIRST. The siCIC-DUX4 knockdown must
         demonstrably remove H3K27ac from known CIC-DUX4 target loci
         (*ETV4*, *ETV5*, *DUSP6*, *CCND2*, *MUC5AC*) — median log2 ratio
         siRNA/siCTRL over the target set must be <= -0.20 in at least one of the
         two siRNAs. If C0 FAILS, **K-26-C1 is NOT TESTABLE and is reported as
         such**, never as a negative.

K-26-C1  THE CAUSAL FALSIFIER. H3K27ac over the presentation module
         (HLA-A/B/C/E, B2M, TAP1, TAP2, PSMB8, PSMB9, NLRC5, CIITA, IRF1) does
         NOT rise on CIC-DUX4 knockdown — median log2(siRNA/siCTRL) <= 0 across
         the module in BOTH independent siRNAs. If it fires, the fusion is not
         what holds the module's chromatin down, and the "fusion-driven
         suppression" reading of the D1 branch loses its causal leg.

K-26-D1  THE DRIFT CONTROL, written into the criterion rather than re-learned
         (nights 7 and 8 each had to discount a result for housekeeping drift
         after the fact). The module's rise is NOT separable from global drift:
         the module's median log2 ratio does not exceed the housekeeping set's
         median log2 ratio by at least 0.20. **D1 firing wounds C1's "does not
         fire" regardless of C1's own arithmetic**, and the honest reading is
         then that nothing specific happened to the module.

K-26-E1  *NLRC5*'s OWN PROMOTER. FH-N6.1's most economical reconciliation was
         "the promoters are open and the module is held down by low *NLRC5*".
         That requires *NLRC5* itself to be transcriptionally competent. E1
         fires if *NLRC5*'s promoter H3K4me3 fold is BELOW the silent-control
         median (*MYOD1*, *ALB*) in a majority of CIC-DUX4 samples — which would
         push the explanation one level up and make *NLRC5* itself
         chromatin-silenced rather than merely un-transactivated.

WHAT THIS SIM CANNOT DO, STATED IN ADVANCE
------------------------------------------
* It cannot measure transcript. Chromatin competence is not expression and
  neither is surface peptide-MHC. Nights 4-8 all carry this caveat; it is not
  relieved here.
* It cannot test the repressive-mark alternative (no H3K27me3 track exists).
* n = 2 cell lines. Two is not a cohort.
* It says nothing about the INDEX phenotype, which has no confirmed fusion.
  CIC-DUX4 material is the D1 BRANCH, not the case.
"""

import json
import os
import sys
import datetime
import numpy as np
import pyBigWig
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)
ACCESS_DATE = "2026-12-24"

GEO_BASE = "https://ftp.ncbi.nlm.nih.gov/geo/samples/{stub}nnn/{gsm}/suppl/{fname}"

# ---------------------------------------------------------------- sample table
# (gsm, filename, sample_label, mark, group)
SAMPLES = [
    # CIC-DUX4 PRIMARY TUMOURS (night 6's samples; re-read for merge validation)
    ("GSM7905055", "GSM7905055_CIC2_H3K27Ac.bw", "CIC2", "H3K27ac", "tumour"),
    ("GSM7905056", "GSM7905056_CIC2_H3K4me1.bw", "CIC2", "H3K4me1", "tumour"),
    ("GSM7905057", "GSM7905057_CIC2_H3K4me3.bw", "CIC2", "H3K4me3", "tumour"),
    ("GSM7905058", "GSM7905058_CIC2_Input.bw", "CIC2", "Input", "tumour"),
    ("GSM7905059", "GSM7905059_CIC3_H3K27Ac.bw", "CIC3", "H3K27ac", "tumour"),
    ("GSM7905060", "GSM7905060_CIC3_H3K4me1.bw", "CIC3", "H3K4me1", "tumour"),
    ("GSM7905061", "GSM7905061_CIC3_H3K4me3.bw", "CIC3", "H3K4me3", "tumour"),
    ("GSM7905062", "GSM7905062_CIC3_Input.bw", "CIC3", "Input", "tumour"),
    ("GSM7905063", "GSM7905063_CIC4_H3K27Ac.bw", "CIC4", "H3K27ac", "tumour"),
    ("GSM7905064", "GSM7905064_CIC4_H3K4me1.bw", "CIC4", "H3K4me1", "tumour"),
    ("GSM7905065", "GSM7905065_CIC4_H3K4me3.bw", "CIC4", "H3K4me3", "tumour"),
    ("GSM7905066", "GSM7905066_CIC4_Input.bw", "CIC4", "Input", "tumour"),
    # CIC-DUX4 CELL LINES — NEW on this night
    ("GSM7905075", "GSM7905075_CDS1_H3K27ac_1.bw", "CDS1_r1", "H3K27ac", "cellline"),
    ("GSM7905076", "GSM7905076_CDS1_H3K27ac_2.bw", "CDS1_r2", "H3K27ac", "cellline"),
    ("GSM7905077", "GSM7905077_CDS1_H3K4me1_1.bw", "CDS1_r1", "H3K4me1", "cellline"),
    ("GSM7905078", "GSM7905078_CDS1_H3K4me1_2.bw", "CDS1_r2", "H3K4me1", "cellline"),
    ("GSM7905079", "GSM7905079_CDS1_H3K4me3_1.bw", "CDS1_r1", "H3K4me3", "cellline"),
    ("GSM7905080", "GSM7905080_CDS1_H3K4me3_2.bw", "CDS1_r2", "H3K4me3", "cellline"),
    ("GSM7905081", "GSM7905081_CDS1_Input_1.bw", "CDS1_r1", "Input", "cellline"),
    ("GSM7905082", "GSM7905082_CDS1_Input_2.bw", "CDS1_r2", "Input", "cellline"),
    ("GSM7905087", "GSM7905087_CDS2_H3K27ac_1.bw", "CDS2_r1", "H3K27ac", "cellline"),
    ("GSM7905088", "GSM7905088_CDS2_H3K27ac_2.bw", "CDS2_r2", "H3K27ac", "cellline"),
    ("GSM7905089", "GSM7905089_CDS2_H3K4me1_1.bw", "CDS2_r1", "H3K4me1", "cellline"),
    ("GSM7905090", "GSM7905090_CDS2_H3K4me1_2.bw", "CDS2_r2", "H3K4me1", "cellline"),
    ("GSM7905091", "GSM7905091_CDS2_H3K4me3_1.bw", "CDS2_r1", "H3K4me3", "cellline"),
    ("GSM7905092", "GSM7905092_CDS2_H3K4me3_2.bw", "CDS2_r2", "H3K4me3", "cellline"),
    ("GSM7905093", "GSM7905093_CDS2_Input_1.bw", "CDS2_r1", "Input", "cellline"),
    ("GSM7905094", "GSM7905094_CDS2_Input_2.bw", "CDS2_r2", "Input", "cellline"),
    # siCIC-DUX4 PERTURBATION ARM — NEW, and the causal leg
    ("GSM7905067", "GSM7905067_CDS1_siCTRL_H3K27ac.bw", "CDS1_siCTRL", "H3K27ac", "si"),
    ("GSM7905068", "GSM7905068_CDS1_siCTRL_Input.bw", "CDS1_siCTRL", "Input", "si"),
    ("GSM7905069", "GSM7905069_CDS1_siQ_H3K27ac.bw", "CDS1_siQ", "H3K27ac", "si"),
    ("GSM7905070", "GSM7905070_CDS1_siQ_Input.bw", "CDS1_siQ", "Input", "si"),
    ("GSM7905071", "GSM7905071_CDS1_siS_H3K27ac.bw", "CDS1_siS", "H3K27ac", "si"),
    ("GSM7905072", "GSM7905072_CDS1_siS_Input.bw", "CDS1_siS", "Input", "si"),
]

PRESENTATION = ["HLA-A", "HLA-B", "HLA-C", "HLA-E", "B2M", "TAP1", "TAP2",
                "PSMB8", "PSMB9", "NLRC5", "CIITA", "IRF1"]
CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
FUSION_TARGETS = ["ETV4", "ETV5", "DUSP6", "CCND2", "MUC5AC"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A"]
SILENT_CTRL = ["MYOD1", "ALB"]
POLYCOMB_CTRL = ["HOXA9", "HOXD10"]

PROMOTER_PAD = 2000


def load_coords():
    with open(os.path.join(HERE, "..", "20-hlab-multiline-chromatin", "data",
                           "ensembl_grch37_coords.json")) as fh:
        base = json.load(fh)
    with open(os.path.join(DATA, "ensembl_grch37_extra.json")) as fh:
        extra = json.load(fh)
    base.update(extra)
    return base


def regions(coords, gene):
    c = coords[gene]
    if c["strand"] == 1:
        tss = c["start"]
    else:
        tss = c["end"]
    prom = (c["chrom"], max(0, tss - PROMOTER_PAD), tss + PROMOTER_PAD)
    body = (c["chrom"], c["start"], c["end"])
    return prom, body


def read_track(url, coords, genes):
    """Return per-gene promoter/body fold enrichment over the file genome mean."""
    bw = pyBigWig.open(url)
    hdr = bw.header()
    chroms = bw.chroms()
    gmean = hdr["sumData"] / hdr["nBasesCovered"] if hdr["nBasesCovered"] else float("nan")
    out = {}
    for g in genes:
        if g not in coords:
            continue
        prom, body = regions(coords, g)
        vals = {}
        for tag, (ch, s, e) in (("promoter", prom), ("body", body)):
            if ch not in chroms:
                vals[tag] = float("nan")
                continue
            s = max(0, min(s, chroms[ch] - 1))
            e = max(s + 1, min(e, chroms[ch]))
            # Promoters (4 kb) are read EXACT. Gene bodies are read from the
            # bigWig zoom levels (exact=False) because some bodies here are
            # 50-95 kb on 300-400 MB served files and an exact read of those is
            # what made the first attempt unmonitorably slow. **Only promoter
            # values enter any pre-registered criterion**; body values are
            # context only, and are labelled as zoom-level estimates in the
            # manifest. Declared rather than silently changed.
            try:
                m = bw.stats(ch, s, e, type="mean",
                             exact=(tag == "promoter"))[0]
            except Exception:
                m = None
            vals[tag] = (float(m) / gmean) if (m is not None and gmean == gmean) else float("nan")
        out[g] = vals
    bw.close()
    return out, hdr, gmean


def main():
    coords = load_coords()
    genes = (PRESENTATION + FUSION_TARGETS + HOUSEKEEPING + SILENT_CTRL
             + POLYCOMB_CTRL + ["SLFN11", "CDKN2A"])
    genes = [g for g in dict.fromkeys(genes) if g in coords]
    missing = [g for g in (PRESENTATION + FUSION_TARGETS + HOUSEKEEPING
                           + SILENT_CTRL + POLYCOMB_CTRL) if g not in coords]
    if missing:
        print(f"[warn] no GRCh37 coordinates for: {missing}", file=sys.stderr)

    signal = {}
    fingerprints = []
    failures = []
    for gsm, fname, label, mark, group in SAMPLES:
        stub = gsm[:-3]
        url = GEO_BASE.format(stub=stub, gsm=gsm, fname=fname)
        key = (label, mark)
        print(f"[read] {label:14s} {mark:8s} {gsm}", flush=True)
        try:
            vals, hdr, gmean = read_track(url, coords, genes)
        except Exception as exc:
            print(f"   FAILED: {str(exc)[:100]}", file=sys.stderr)
            failures.append({"gsm": gsm, "file": fname, "error": str(exc)[:200]})
            continue
        signal[key] = vals
        fingerprints.append({
            "gsm": gsm, "file": fname, "sample": label, "mark": mark,
            "group": group, "url": url, "header": hdr,
            "genome_mean": gmean, "access_date": ACCESS_DATE,
            "sha256": None,
            "sha256_absent_because": ("read by HTTP range request; no whole file "
                                      "downloaded (ADR-0027)"),
        })

    with open(os.path.join(DATA, "sim26_signal.json"), "w") as fh:
        json.dump({"/".join(k): v for k, v in signal.items()}, fh, indent=1)
    with open(os.path.join(DATA, "sim26_served_object_fingerprints.json"), "w") as fh:
        json.dump({"access_date": ACCESS_DATE, "assembly": "GRCh37/hg19",
                   "normalisation": ("mean(interval) / (sumData/nBasesCovered) "
                                     "per served file"),
                   "tracks": fingerprints, "failures": failures}, fh, indent=1)

    verdict = {"sim": 26, "date": ACCESS_DATE, "criteria": {}}

    # ============================================= K-26-A1 adequacy gate, FIRST
    print("\n" + "=" * 78)
    print("K-26-A1  ADEQUACY GATE (evaluated FIRST) — dead-assay exclusion")
    print("=" * 78)
    dead, live = [], []
    for (label, mark), vals in sorted(signal.items()):
        if mark == "Input":
            continue
        hk = [vals[g]["promoter"] for g in HOUSEKEEPING
              if g in vals and vals[g]["promoter"] == vals[g]["promoter"]]
        hk_med = float(np.median(hk)) if hk else float("nan")
        ok = hk_med >= 1.5
        (live if ok else dead).append((label, mark, hk_med))
        print(f"  {label:14s} {mark:8s} housekeeping promoter median fold = "
              f"{hk_med:8.3f}   {'PASS' if ok else 'DEAD ASSAY — EXCLUDED'}")
    verdict["criteria"]["K-26-A1"] = {
        "statement": "track is a dead assay if housekeeping promoter median fold < 1.5",
        "live": [[a, b, round(c, 4)] for a, b, c in live],
        "dead": [[a, b, round(c, 4)] for a, b, c in dead],
        "outcome": ("ALL TRACKS PASS" if not dead
                    else f"{len(dead)} track(s) excluded as dead assays"),
    }
    livekeys = {(a, b) for a, b, _ in live}

    # ======================================== K-26-B1 the pre-registered reversal
    print("\n" + "=" * 78)
    print("K-26-B1  Is *HLA-B* the LEAST-active class-I gene in CIC-DUX4 CELL LINES?")
    print("         (prediction registered before the run: does NOT fire)")
    print("=" * 78)
    cl_labels = sorted({lab for lab, m, g in
                        [(s[2], s[3], s[4]) for s in SAMPLES] if g == "cellline"})
    tu_labels = sorted({lab for lab, m, g in
                        [(s[2], s[3], s[4]) for s in SAMPLES] if g == "tumour"})

    def lowest_classI(label, mark):
        vals = signal.get((label, mark))
        if not vals:
            return None, {}
        f = {g: vals[g]["promoter"] for g in CLASS_I
             if g in vals and vals[g]["promoter"] == vals[g]["promoter"]}
        if len(f) < 3:
            return None, f
        return min(f, key=f.get), f

    b1_rows = []
    for group, labels in (("CELL LINE", cl_labels), ("PRIMARY TUMOUR", tu_labels)):
        print(f"\n  --- {group} (H3K4me3 promoter fold) ---")
        for label in labels:
            if (label, "H3K4me3") not in livekeys:
                continue
            low, f = lowest_classI(label, "H3K4me3")
            if low is None:
                continue
            print(f"  {label:14s} " + "  ".join(f"{g} {f[g]:7.3f}" for g in CLASS_I)
                  + f"   -> lowest: {low}")
            b1_rows.append({"group": group, "sample": label, "lowest": low,
                            **{g: round(f[g], 4) for g in CLASS_I}})
    cl_rows = [r for r in b1_rows if r["group"] == "CELL LINE"]
    n_hlab_low = sum(1 for r in cl_rows if r["lowest"] == "HLA-B")
    b1_fires = len(cl_rows) > 0 and n_hlab_low > len(cl_rows) / 2
    print(f"\n  *HLA-B* lowest in {n_hlab_low}/{len(cl_rows)} cell-line samples")
    print(f"  K-26-B1: {'FIRES' if b1_fires else 'does NOT fire'}"
          f"   (prediction: does NOT fire -> "
          f"{'WRONG' if b1_fires else 'BORNE OUT'})")
    verdict["criteria"]["K-26-B1"] = {
        "statement": ("*HLA-B* is the least-active class-I gene (lowest H3K4me3 "
                      "promoter fold) in a majority of CIC-DUX4 CELL LINE samples"),
        "prediction_registered_before_run": "does NOT fire",
        "rows": b1_rows,
        "hla_b_lowest_in": f"{n_hlab_low}/{len(cl_rows)}",
        "outcome": "FIRES" if b1_fires else "does NOT fire",
    }

    # =============================================== K-26-C0 causal-arm adequacy
    print("\n" + "=" * 78)
    print("K-26-C0  CAUSAL-ARM ADEQUACY (evaluated FIRST) — does siCIC-DUX4 work?")
    print("=" * 78)

    def log2ratio(treat, ctrl, gene, mark="H3K27ac", region="promoter",
                  input_norm=False):
        t = signal.get((treat, mark), {}).get(gene, {}).get(region, float("nan"))
        c = signal.get((ctrl, mark), {}).get(gene, {}).get(region, float("nan"))
        if input_norm:
            ti = signal.get((treat, "Input"), {}).get(gene, {}).get(region, float("nan"))
            ci = signal.get((ctrl, "Input"), {}).get(gene, {}).get(region, float("nan"))
            if not (ti > 0 and ci > 0):
                return float("nan")
            t, c = t / ti, c / ci
        if not (t > 0 and c > 0):
            return float("nan")
        return float(np.log2(t / c))

    CTRL = "CDS1_siCTRL"
    SIRNAS = ["CDS1_siQ", "CDS1_siS"]
    c0_detail, c0_pass_any = {}, False
    for si in SIRNAS:
        for norm, tag in ((False, "raw"), (True, "input-normalised")):
            r = [log2ratio(si, CTRL, g, input_norm=norm) for g in FUSION_TARGETS]
            r = [x for x in r if x == x]
            med = float(np.median(r)) if r else float("nan")
            c0_detail[f"{si}/{tag}"] = {"per_gene": dict(
                zip(FUSION_TARGETS,
                    [round(log2ratio(si, CTRL, g, input_norm=norm), 4)
                     for g in FUSION_TARGETS])), "median": round(med, 4)}
            print(f"  {si:14s} {tag:18s} CIC-DUX4 target H3K27ac median "
                  f"log2 ratio = {med:+8.4f}")
            if med <= -0.20:
                c0_pass_any = True
    for si in SIRNAS:
        print(f"    {si} per-target (raw): " + "  ".join(
            f"{g} {log2ratio(si, CTRL, g):+6.3f}" for g in FUSION_TARGETS))
    print(f"\n  K-26-C0: {'PASSES' if c0_pass_any else 'FAILS'}"
          f"  -> K-26-C1 is {'EVALUABLE' if c0_pass_any else 'NOT TESTABLE'}")
    verdict["criteria"]["K-26-C0"] = {
        "statement": ("siCIC-DUX4 must remove H3K27ac from CIC-DUX4 target loci: "
                      "median log2(siRNA/siCTRL) over the target set <= -0.20 in "
                      "at least one siRNA"),
        "detail": c0_detail,
        "outcome": "PASSES" if c0_pass_any else "FAILS",
        "consequence": ("K-26-C1 evaluable" if c0_pass_any
                        else "K-26-C1 NOT TESTABLE — reported as such, not as a negative"),
    }

    # ================================================= K-26-C1 the causal falsifier
    print("\n" + "=" * 78)
    print("K-26-C1  Does the presentation module's H3K27ac RISE on fusion knockdown?")
    print("=" * 78)
    c1_detail = {}
    if not c0_pass_any:
        print("  NOT TESTABLE — the adequacy gate K-26-C0 failed.")
        verdict["criteria"]["K-26-C1"] = {
            "statement": ("H3K27ac over the presentation module does NOT rise on "
                          "CIC-DUX4 knockdown (median log2 <= 0 in BOTH siRNAs)"),
            "outcome": "NOT TESTABLE (K-26-C0 failed)",
        }
    else:
        meds = {}
        for si in SIRNAS:
            vals = {g: log2ratio(si, CTRL, g) for g in PRESENTATION}
            good = [v for v in vals.values() if v == v]
            med = float(np.median(good)) if good else float("nan")
            meds[si] = med
            c1_detail[si] = {"per_gene": {g: round(v, 4) for g, v in vals.items()},
                             "median": round(med, 4)}
            print(f"\n  {si} vs {CTRL} — presentation module H3K27ac promoter log2 ratio")
            for g in PRESENTATION:
                print(f"      {g:8s} {vals[g]:+8.4f}")
            print(f"      MEDIAN  {med:+8.4f}")
        c1_fires = all((meds[s] == meds[s] and meds[s] <= 0) for s in SIRNAS)
        print(f"\n  medians: " + ", ".join(f"{s} {meds[s]:+.4f}" for s in SIRNAS))
        print(f"  K-26-C1: {'FIRES' if c1_fires else 'does NOT fire'}")
        verdict["criteria"]["K-26-C1"] = {
            "statement": ("H3K27ac over the presentation module does NOT rise on "
                          "CIC-DUX4 knockdown (median log2 <= 0 in BOTH siRNAs)"),
            "detail": c1_detail,
            "medians": {k: round(v, 4) for k, v in meds.items()},
            "outcome": "FIRES" if c1_fires else "does NOT fire",
        }

    # ================================================== K-26-D1 the drift control
    print("\n" + "=" * 78)
    print("K-26-D1  DRIFT CONTROL — is any module change separable from global drift?")
    print("=" * 78)
    d1_detail, d1_fires_any = {}, False
    for si in SIRNAS:
        mod = [log2ratio(si, CTRL, g) for g in PRESENTATION]
        mod = [v for v in mod if v == v]
        hk = [log2ratio(si, CTRL, g) for g in HOUSEKEEPING]
        hk = [v for v in hk if v == v]
        pc = [log2ratio(si, CTRL, g) for g in POLYCOMB_CTRL]
        pc = [v for v in pc if v == v]
        mmed = float(np.median(mod)) if mod else float("nan")
        hmed = float(np.median(hk)) if hk else float("nan")
        pmed = float(np.median(pc)) if pc else float("nan")
        delta = mmed - hmed
        fires = not (delta >= 0.20)
        d1_fires_any = d1_fires_any or fires
        d1_detail[si] = {"module_median": round(mmed, 4),
                         "housekeeping_median": round(hmed, 4),
                         "polycomb_median": round(pmed, 4),
                         "delta_module_minus_housekeeping": round(delta, 4),
                         "fires": fires}
        print(f"  {si:14s} module {mmed:+7.4f} | housekeeping {hmed:+7.4f} | "
              f"polycomb {pmed:+7.4f} | delta {delta:+7.4f} "
              f"-> {'FIRES' if fires else 'does not fire'}")
    print(f"\n  K-26-D1: {'FIRES in at least one siRNA' if d1_fires_any else 'does NOT fire'}")
    verdict["criteria"]["K-26-D1"] = {
        "statement": ("the module's rise is not separable from global drift: "
                      "module median log2 does not exceed housekeeping median "
                      "log2 by >= 0.20"),
        "detail": d1_detail,
        "outcome": ("FIRES" if d1_fires_any else "does NOT fire"),
        "note": ("D1 firing wounds C1's 'does not fire' regardless of C1's own "
                 "arithmetic — stated before the run"),
    }

    # ====================================== K-26-E1 NLRC5's own promoter competence
    print("\n" + "=" * 78)
    print("K-26-E1  Is *NLRC5*'s OWN promoter chromatin-competent in CIC-DUX4 material?")
    print("=" * 78)
    e1_rows = []
    for label in tu_labels + cl_labels:
        if (label, "H3K4me3") not in livekeys:
            continue
        vals = signal[(label, "H3K4me3")]
        nlrc5 = vals.get("NLRC5", {}).get("promoter", float("nan"))
        sil = [vals[g]["promoter"] for g in SILENT_CTRL
               if g in vals and vals[g]["promoter"] == vals[g]["promoter"]]
        silmed = float(np.median(sil)) if sil else float("nan")
        hk = [vals[g]["promoter"] for g in HOUSEKEEPING
              if g in vals and vals[g]["promoter"] == vals[g]["promoter"]]
        hkmed = float(np.median(hk)) if hk else float("nan")
        below = nlrc5 == nlrc5 and silmed == silmed and nlrc5 < silmed
        e1_rows.append({"sample": label, "NLRC5_promoter": round(nlrc5, 4),
                        "silent_ctrl_median": round(silmed, 4),
                        "housekeeping_median": round(hkmed, 4),
                        "below_silent": bool(below)})
        print(f"  {label:14s} NLRC5 {nlrc5:8.3f} | silent-ctrl median {silmed:7.3f} "
              f"| housekeeping median {hkmed:8.3f}  -> "
              f"{'BELOW silent controls' if below else 'above silent controls'}")
    n_below = sum(1 for r in e1_rows if r["below_silent"])
    e1_fires = len(e1_rows) > 0 and n_below > len(e1_rows) / 2
    print(f"\n  *NLRC5* below the silent-control median in {n_below}/{len(e1_rows)} samples")
    print(f"  K-26-E1: {'FIRES' if e1_fires else 'does NOT fire'}")
    verdict["criteria"]["K-26-E1"] = {
        "statement": ("*NLRC5*'s promoter H3K4me3 fold is below the silent-control "
                      "median (MYOD1, ALB) in a majority of CIC-DUX4 samples"),
        "rows": e1_rows, "below": f"{n_below}/{len(e1_rows)}",
        "outcome": "FIRES" if e1_fires else "does NOT fire",
    }

    # ==================================== context: full class-I / module table
    print("\n" + "=" * 78)
    print("CONTEXT — presentation module promoter fold, all live tracks")
    print("=" * 78)
    ctx = {}
    for (label, mark) in sorted(livekeys):
        vals = signal[(label, mark)]
        row = {g: round(vals.get(g, {}).get("promoter", float("nan")), 4)
               for g in PRESENTATION}
        ctx[f"{label}/{mark}"] = row
    hdrline = "  " + f"{'sample/mark':24s}" + "".join(f"{g:>9s}" for g in PRESENTATION)
    print(hdrline)
    for k, row in ctx.items():
        print("  " + f"{k:24s}" + "".join(
            f"{row[g]:9.2f}" if row[g] == row[g] else f"{'nan':>9s}"
            for g in PRESENTATION))
    verdict["context_promoter_fold"] = ctx

    with open(os.path.join(DATA, "sim26_verdict.json"), "w") as fh:
        json.dump(verdict, fh, indent=1)

    print("\n" + "=" * 78)
    print("SUMMARY OF PRE-REGISTERED CRITERIA")
    print("=" * 78)
    for k, v in verdict["criteria"].items():
        print(f"  {k}: {v['outcome']}")
    print(f"\n  tracks read: {len(signal)} | failures: {len(failures)}")
    print("  wrote data/sim26_verdict.json, data/sim26_signal.json, "
          "data/sim26_served_object_fingerprints.json")
    print(f"\n  Research simulation only. Not medical advice, not a diagnosis.")


if __name__ == "__main__":
    main()
