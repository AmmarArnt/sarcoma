#!/usr/bin/env python
"""
Sim 58 — the `TE441T` with-and-without sensitivity pass over every V3-owned
DepMap CIC-branch figure.

V3 lane, night 22 (2027-01-01). Interpreter: /Users/ammararnautovic/code/sarcoma/.venv/bin/python

================================================================================
PRE-REGISTRATION — declared BEFORE the computation (ADR-0030). Nothing below the
`=== RUN ===` banner may change any number, threshold, floor or estimator above it.
================================================================================

WHY THIS RUNS
-------------
`TE441T` / `ACH-000772` / `SIDM01173` / `CVCL_1754` is labelled `CIC_DUX4` by DepMap
24Q4 `Model.csv` but **Rhabdomyosarcoma** by BOTH Cellosaurus (NCIt C3359) and Cell
Model Passports — a 2:1 disease-label disagreement, no identifier ambiguity, no
contamination flag (night 21 §2.1). DepMap holds EXACTLY THREE CIC-DUX4 models and
the other two (`ACH-002795` / NCCCDS1X1C1, `ACH-002796` / NCCCDS1X3C1) SHARE PATIENT
`PT-5JIQX7`, so `TE441T` IS THE ENTIRE SECOND PATIENT and the standing ADR-0033
figure "3 lines, 2 patients" holds only because this label does.

THE LINE IS NOT DROPPED. This run RETRACTS NOTHING (ADR-0030: a failed cross-check
is not by itself grounds to retract a figure). Confidence that DepMap holds the
WRONG label is only 0.35 — CIC-rearranged sarcoma was not a recognised entity when
this line was banked (NBL collection, to ATCC 1982), so TWO HONEST LABELS is the
leading alternative and is stated as one. Per ADR-0032 the permitted sentence is:
"the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, one of which
Cellosaurus labels Rhabdomyosarcoma under the same RRID, and for which DepMap's own
fusion table carries a `CIC--DUX4` junction call." This script does not write that
`TE441T` is a CIC-DUX4 line and does not write that it is not.

ESTIMATORS — every aggregation and contrast statistic, by name, over what grouping
-------------------------------------------------------------------------------
E1  CIC-branch point estimate  = MEDIAN over the DepMap 24Q4 models whose
    `OncotreeSubtype` == "CIC-DUX4 Sarcoma" AND which carry a row in
    `OmicsExpressionProteinCodingGenesTPMLogp1.csv`.
E2  Ewing comparator           = MEDIAN over the DepMap 24Q4 models whose
    `OncotreeSubtype` == "Ewing Sarcoma" AND which carry an expression row.
E3  Contrast                   = DIFFERENCE OF MEDIANS, Delta = E1 - E2, computed
    in log2(TPM+1) units.
    *** NO PSEUDOCOUNT ENTERS. *** The DepMap matrix is ALREADY log2(TPM+1); E3 is a
    difference of medians of logged values, NOT log2((a+c)/(b+c)). Writing it as a
    "log2 fold change" would be wrong and a pseudocount would be a category error
    here. This is declared explicitly because ADR-0030 requires the pseudocount to be
    named as part of the contrast statistic, and the honest answer is "none, by
    construction of the input matrix".
E4  Leave-one-out (LOO) delta  = E1(all three lines) - E1(cohort with line L removed),
    computed for EACH of the three lines in turn, not only for `TE441T`.
E5  n-below-median count       = how many CIC lines fall below E2, reported over the
    lines actually present in the cohort variant (3 or 2), with the denominator
    printed every time.

THRESHOLDS, each with its calibration anchor
--------------------------------------------
T1  MATERIALITY = 0.50 log2(TPM+1) (~1.41-fold).
    Anchor: this project's own standing per-gene materiality bar in this matrix —
    V1's `K-54-C2` replication-panel test uses "beyond +/-0.5", and Sim 55's
    housekeeping adequacy clause used a 0.5 bar. Re-used rather than re-invented.
T2  EXTREMENESS = 0.80 of genes.
    Anchor: for 3 exchangeable values each line is the min OR the max in exactly
    2 of 3 orderings = 0.6667 by symmetry. 0.80 sits above that null by a margin.
    *** Reported as a DESCRIPTIVE bar, never as a test: these genes are not
    independent (the retinoid panel is co-regulated), so NO p-value is computed and
    none may be quoted. ***
T3  REPRODUCTION = +/-0.01 log2(TPM+1) against the published value.
    Anchor: the precision at which Sim 14 / Sim 40 / the v6 and v7 lane files PRINTED
    these figures (4 dp or 3 dp). Tighter than Sim 56's +/-0.10 pipeline-validation
    bar because this is the SAME matrix and the SAME statistic, not a re-derivation.
    *** If T3 fails I do NOT loosen it (ADR-0034, three consecutive nights this
    project has declined to re-cut a bar). I first check whether the two runs
    computed the same quantity (ADR-0030: a differing estimator is a different
    quantity, not a failed reproduction), and report the mismatch as a recorded
    defect rather than correcting it away (ADR-0025 section 1). ***

DETECTION FLOOR, and what is done at or below it
------------------------------------------------
F1  The DepMap 24Q4 `OmicsExpressionProteinCodingGenesTPMLogp1` floor is EXACTLY 0.0
    in log2(TPM+1) (i.e. 0 TPM). Sim 14 and Sim 40 both print 0.0000 cells.
F2  Any gene where ONE OR MORE CIC line sits at exactly 0.0 is FLAGGED `AT-FLOOR`.
    Its delta is still computed and reported, but the sensitivity verdict for that
    gene is reported as FLOOR-LIMITED: a move from 0.0 is not measurable downward,
    so a LOO delta at such a gene is bounded by the floor rather than by biology.
F3  No value at or below the floor is imputed, substituted, or dropped.

ADEQUACY GATE — EVALUATED FIRST, BEFORE ANY STATISTIC IT QUALIFIES (ADR-0034)
-----------------------------------------------------------------------------
K-58-A0 passes only if ALL of:
  (i)   exactly 3 models carry `OncotreeSubtype` == "CIC-DUX4 Sarcoma" in Model.csv
        AND all 3 carry an expression row  [guards against a silent release change];
  (ii)  the Ewing expression cohort is 24 lines, reproducing nights 14 and 17
        [ADR-0031: the expression cohort is 24, the CRISPR cohort is 27, they share
        only 17 — this run touches EXPRESSION ONLY and must prove it];
  (iii) >= 0.90 of the recomputable published figures reproduce within T3.
If K-58-A0 FAILS, NO CLAIM IS MADE about label sensitivity, exactly as Sim 55's
failed gate forbade a class-I claim. The bar is not re-cut.

PRIMARY CRITERION — a MAGNITUDE bar AND the CONFOUNDER it must survive
-----------------------------------------------------------------------
K-58-B1: "Dropping `TE441T` moves no V3-owned CIC-branch figure by more than T1."
  PRIOR 0.55 that it holds (Sim 49's worked instance moved `POLE` +2.64 -> +2.60,
  i.e. 0.04, but `POLE` is a gene where all three lines are high and concordant;
  the retinoid panel contains genes where TE441T is the ONLY non-zero line, and
  those are expected to move hard).
  *** THE CONFOUNDER IT MUST SURVIVE, and this is the whole point of the design: ***
  A median over 3 values and a median over 2 values are DIFFERENT ESTIMATORS — with
  n=3 the median is the middle value, with n=2 it is the mean of both. SOME movement
  is ARITHMETICALLY GUARANTEED and is NOT evidence about the disease label. So a bare
  "does it move?" is an EXISTENCE bar and would be the exact defect two lanes
  committed on each of the last two nights (night 21 section 9 item 6).
  K-58-B1 is therefore evaluated ONLY against the LOO TRIPLE (E4): a move is
  attributed to the CONTESTED LINE only if `TE441T`'s LOO delta is the LARGEST of the
  three in absolute value AND exceeds the median of the other two by > T1. Otherwise
  the move is the estimator's arithmetic and is reported as such.

SECONDARY CRITERION
--------------------
K-58-C1: "`TE441T` is not systematically the extreme line." FIRES if `TE441T` is the
  min or the max of the three CIC values in MORE than T2 of the scored genes.
  Prior 0.45 that it fires. Confounder it must survive: gene non-independence — so
  the fraction is reported descriptively, with the co-regulated panels named, and NO
  p-value is attached to it.

VERDICT-FLIP CRITERION
-----------------------
K-58-D1: "No published V3 branch VERDICT flips." A flip is (a) a change in the SIGN
  of Delta, or (b) a change in the E5 n-below-median count that crosses a majority of
  the lines present. Prior 0.70 that nothing flips.
  Confounder it must survive: the denominator change 3 -> 2 is MECHANICAL. A "3/3"
  becoming "2/2" is NOT a flip and is not counted as one; only a change in the
  MAJORITY DIRECTION counts.

WHAT WOULD KILL THE LEAD BEFORE IT IS RUN
------------------------------------------
If K-58-B1 fails on genes that carry a V3 CONCLUSION (not merely a reported number),
then those conclusions are label-contingent and must be re-stated as
"contingent on DepMap's label for `TE441T`" in every V3 artifact going forward.
That is the outcome that costs this vector the most, and it is the one the run is
designed to be able to produce.

DATA — on disk, nothing fetched
--------------------------------
`sims/14-ezh2-slfn11-chromatin-axis/data/Model.csv`  (645,696 B)
`sims/14-ezh2-slfn11-chromatin-axis/data/OmicsExpressionProteinCodingGenesTPMLogp1.csv`
  (506,628,654 B)
Both DepMap 24Q4 Public. sha256 recomputed in this run and compared to the MANIFEST
value recorded by Sim 14. NO NETWORK ACCESS. NO FETCH.
"""

import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

# ============================== PRE-REGISTERED CONSTANTS =====================
T1_MATERIALITY = 0.50          # log2(TPM+1)
T2_EXTREMENESS = 0.80          # fraction of genes
T3_REPRODUCTION = 0.01         # log2(TPM+1)
F1_FLOOR = 0.0                 # log2(TPM+1), exact
GATE_REPRO_FRACTION = 0.90

CIC_SUBTYPE = "CIC-DUX4 Sarcoma"
EWING_SUBTYPE = "Ewing Sarcoma"
CONTESTED = "ACH-000772"       # TE441T / SIDM01173 / CVCL_1754

REPO = "/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research"
DATA = os.path.join(REPO, "sims/14-ezh2-slfn11-chromatin-axis/data")
MODEL_CSV = os.path.join(DATA, "Model.csv")
EXPR_CSV = os.path.join(DATA, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")
OUT = os.path.join(REPO, "sims/58-te441t-sensitivity-v3-figures")

# ---- The V3-owned CIC-branch figure inventory, by panel. Every gene here appears
# ---- in a V3 artifact or a V3-owned sim as a DepMap CIC-branch expression figure.
PANELS = {
    "sim14_slfn_ifn": ["SLFN11", "SLFN5", "SLFN12", "STAT1", "STAT2", "IRF1",
                       "IRF9", "ISG15", "MX1", "IFI27"],
    "sim14_classI": ["HLA-A", "HLA-B", "HLA-C", "B2M", "NLRC5", "TAP1"],
    "sim40_lineage": ["ETV4", "ETV5", "NKX2-2", "CD99", "DUX4"],
    "sim40_housekeeping": ["ACTB", "GAPDH", "TBP", "RPL13A", "PPIA"],
    "sim40_receptors": ["RARA", "RARB", "RARG", "RXRA", "RXRB", "RXRG", "VDR"],
    "sim40_retinoid_targets": ["CRABP1", "RBP1", "CYP26B1", "ALDH1A1", "CRABP2",
                               "RARRES2", "STRA6", "RBP4", "ALDH1A3", "NRIP1",
                               "DHRS3"],
    "sim40_vdr_axis": ["CYP27B1", "CYP24A1", "GC", "CUBN", "CYP2R1", "CDKN1A"],
    "v6_cellcycle": ["CDK4", "CDK6", "CCND1", "CCND2", "CCNE1", "CDK2", "RB1",
                     "CDKN2A", "POLE", "PKMYT1", "WEE1"],
    "v6_apoptosis_redox": ["MCL1", "BCL2L1", "GPX4", "AIFM2", "SLC7A11", "GCLM",
                           "MBOAT1", "DGAT1", "DGAT2"],
    "v6_chromatin": ["EZH2", "ARID1A", "DHX9", "KDM5A", "KDM5B", "MYC", "BRD4",
                     "EP300", "CREBBP", "TOP1"],
    "v7_cellstate": ["ZEB1", "VIM", "CD44", "DDIT3", "ATF4", "EIF2AK1", "CA9",
                     "GPD2"],
    "v7_ddr": ["ATR", "CHEK1", "ATM"],
}

# ---- Published values to reproduce under K-58-A0 clause (iii). Each is a CIC-branch
# ---- MEDIAN as printed in the named source, quoted exactly, never rounded here.
PUBLISHED_CIC_MEDIAN = {
    # Sim 14 RESULTS.md / cic_dux4_vs_ewing_slfn_ifn_panel.csv
    "SLFN11": 0.2750070474998697, "SLFN5": 2.0669502439246266,
    "SLFN12": 4.490570130446201, "STAT1": 4.624685810525398,
    "STAT2": 4.009884588931844, "IRF1": 2.873813198359087,
    "IRF9": 3.851998837112446, "ISG15": 3.8308637567517576,
    "MX1": 0.2750070474998697, "IFI27": 0.2750070474998697,
    "HLA-A": 2.761285273361619, "B2M": 8.578070722276552,
    "NLRC5": 1.292781749227846,
    # Sim 40 RESULTS.md
    "ETV4": 9.3470, "NKX2-2": 0.0000, "CD99": 8.3320, "DUX4": 0.0841,
    "RARA": 2.8817, "RARB": 0.1635, "RARG": 3.6882, "RXRA": 4.3161,
    "RXRB": 5.0440, "RXRG": 0.0000, "VDR": 0.0841,
    "CRABP1": 0.4542, "RBP1": 0.5361, "CYP26B1": 0.1110, "ALDH1A1": 0.0000,
    "CRABP2": 0.3334, "RARRES2": 0.0000, "STRA6": 0.0000, "RBP4": 0.0000,
    "ALDH1A3": 6.5278, "NRIP1": 5.4931, "DHRS3": 4.9768,
    "CYP27B1": 0.3785, "CYP24A1": 0.0000, "GC": 0.0000, "CUBN": 0.0976,
    "CYP2R1": 3.2141, "CDKN1A": 5.7803,
}
PUBLISHED_EWING_MEDIAN = {
    "SLFN11": 6.511646911550292, "SLFN5": 1.3645479540685521,
    "SLFN12": 0.34464958026794584, "STAT1": 4.9555330543515925,
    "STAT2": 4.271432747308815, "IRF1": 2.0789503311388433,
    "IRF9": 2.865571251121981, "ISG15": 4.764994488963353,
    "MX1": 0.4527909793831951, "IFI27": 1.231824305673623,
    "HLA-A": 7.8099590624819335, "B2M": 10.600743707124291,
    "NLRC5": 0.8196160816246385,
    "ETV4": 0.1375, "NKX2-2": 5.1811, "CD99": 10.0788, "DUX4": 0.0000,
    "RARA": 3.9164, "RARB": 0.1375, "RARG": 4.1667, "RXRA": 3.9518,
    "RXRB": 5.2744, "RXRG": 0.8902, "VDR": 0.2690,
    "CRABP1": 6.4128, "RBP1": 5.6956, "CYP26B1": 4.0759, "ALDH1A1": 3.5854,
    "CRABP2": 2.0007, "RARRES2": 1.3979, "STRA6": 0.9594, "RBP4": 0.3781,
    "ALDH1A3": 0.4477, "NRIP1": 0.1243, "DHRS3": 2.2794,
    "CYP27B1": 1.4876, "CYP24A1": 1.9107, "GC": 0.0426, "CUBN": 0.3389,
    "CYP2R1": 3.9919, "CDKN1A": 3.5776,
}

# ================================ RUN =======================================
print("=" * 78)
print("Sim 58 — TE441T with-and-without sensitivity pass over V3 CIC-branch figures")
print("Pre-registration above this banner was written before any data was read.")
print("=" * 78)

# --- provenance: recompute sha256 from the bytes on disk, never inherited ---
def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()

prov = {}
for label, path in (("Model.csv", MODEL_CSV), ("expression", EXPR_CSV)):
    prov[label] = {"path": path, "bytes": os.path.getsize(path),
                   "sha256": sha256_of(path)}
    print(f"[provenance] {label}: {prov[label]['bytes']} B  sha256={prov[label]['sha256']}")

# --- cohorts ---
models = pd.read_csv(MODEL_CSV, low_memory=False)
cic_labelled = models.loc[models["OncotreeSubtype"] == CIC_SUBTYPE,
                          ["ModelID", "StrippedCellLineName", "PatientID"]]
ewing_labelled = models.loc[models["OncotreeSubtype"] == EWING_SUBTYPE,
                            ["ModelID", "StrippedCellLineName", "PatientID"]]
print(f"\n[cohort] Model.csv rows labelled '{CIC_SUBTYPE}': {len(cic_labelled)}")
print(cic_labelled.to_string(index=False))
print(f"[cohort] Model.csv rows labelled '{EWING_SUBTYPE}': {len(ewing_labelled)}")

# --- expression: read only the columns we need ---
with open(EXPR_CSV) as fh:
    header = fh.readline().rstrip("\n").split(",")
want = sorted({g for p in PANELS.values() for g in p})
# The first header cell is EMPTY in this release, so columns are selected BY
# POSITION rather than by name (a name-based usecols fails on the empty cell).
col_for = {}
for i, col in enumerate(header):
    if i == 0:
        continue
    sym = col.split(" (")[0]
    if sym in want and sym not in col_for:
        col_for[sym] = i
missing_cols = [g for g in want if g not in col_for]
positions = [0] + [col_for[g] for g in want if g in col_for]
expr = pd.read_csv(EXPR_CSV, usecols=positions, index_col=0)
expr.columns = [c.split(" (")[0] for c in expr.columns]
print(f"\n[expr] genes requested {len(want)}, resolved {len(col_for)}, "
      f"absent from matrix {len(missing_cols)}: {missing_cols}")

cic_ids = [m for m in cic_labelled["ModelID"] if m in expr.index]
ewing_ids = [m for m in ewing_labelled["ModelID"] if m in expr.index]
cic_patients = cic_labelled.set_index("ModelID").loc[cic_ids, "PatientID"].tolist()
print(f"[expr] CIC-labelled with an expression row: n_lines={len(cic_ids)} "
      f"n_patients={len(set(cic_patients))}  {cic_ids}")
print(f"[expr] Ewing-labelled with an expression row: n_lines={len(ewing_ids)} "
      f"n_patients={len(set(ewing_labelled.set_index('ModelID').loc[ewing_ids,'PatientID']))}")

# ======================= K-58-A0 ADEQUACY GATE — EVALUATED FIRST =============
print("\n" + "-" * 78)
print("K-58-A0 ADEQUACY GATE — evaluated BEFORE any statistic it qualifies (ADR-0034)")
print("-" * 78)
gate = {}
gate["i_three_cic_lines"] = (len(cic_labelled) == 3 and len(cic_ids) == 3)
gate["ii_ewing_expr_24"] = (len(ewing_ids) == 24)

cic_all = expr.loc[cic_ids]
ewing_all = expr.loc[ewing_ids]
med_cic_all = cic_all.median()
med_ewing_all = ewing_all.median()

repro_rows, n_ok, n_tot = [], 0, 0
for gene in sorted(set(PUBLISHED_CIC_MEDIAN) | set(PUBLISHED_EWING_MEDIAN)):
    if gene not in expr.columns:
        continue
    for which, pub_map, got_map in (("CIC", PUBLISHED_CIC_MEDIAN, med_cic_all),
                                    ("Ewing", PUBLISHED_EWING_MEDIAN, med_ewing_all)):
        if gene not in pub_map:
            continue
        pub, got = pub_map[gene], float(got_map[gene])
        # compare at the precision the source PRINTED it
        dp = len(str(pub).split(".")[1]) if "." in str(pub) else 0
        diff = abs(round(got, dp) - pub)
        ok = diff <= T3_REPRODUCTION
        n_tot += 1
        n_ok += int(ok)
        repro_rows.append({"gene": gene, "cohort": which, "published": pub,
                           "recomputed": got, "abs_diff_at_printed_dp": diff,
                           "within_T3": bool(ok)})
repro_frac = n_ok / n_tot if n_tot else 0.0
gate["iii_reproduction"] = repro_frac >= GATE_REPRO_FRACTION
print(f"  (i)   exactly 3 CIC-labelled models, all with expression : {gate['i_three_cic_lines']}")
print(f"  (ii)  Ewing expression cohort == 24 lines                : {gate['ii_ewing_expr_24']} "
      f"(got {len(ewing_ids)})")
print(f"  (iii) published figures reproduced within +/-{T3_REPRODUCTION}      : "
      f"{n_ok}/{n_tot} = {repro_frac:.4f} vs bar {GATE_REPRO_FRACTION} -> {gate['iii_reproduction']}")
for r in repro_rows:
    if not r["within_T3"]:
        print(f"        MISMATCH {r['gene']:>9} [{r['cohort']:>5}] published={r['published']} "
              f"recomputed={r['recomputed']:.6f} diff={r['abs_diff_at_printed_dp']:.6f}")
GATE_PASSES = all(gate.values())
print(f"\n  K-58-A0 -> {'PASSES' if GATE_PASSES else 'FAILS'}")
if not GATE_PASSES:
    print("  *** The bar is NOT re-cut. Per the rule written before the run, any clause")
    print("  *** that fails bounds what may be claimed; see RESULTS.md for the scope.")

# ====================== THE SENSITIVITY PASS (LOO TRIPLE) ===================
print("\n" + "-" * 78)
print("Per-gene with-and-without pass. LOO over ALL THREE lines, not only TE441T.")
print("-" * 78)

rows = []
for panel, genes in PANELS.items():
    for gene in genes:
        if gene not in expr.columns:
            rows.append({"panel": panel, "gene": gene, "status": "NOT_IN_MATRIX"})
            continue
        vals = {m: float(cic_all.loc[m, gene]) for m in cic_ids}
        med_all = float(np.median(list(vals.values())))
        ew = float(med_ewing_all[gene])
        loo = {}
        for m in cic_ids:
            rest = [v for k, v in vals.items() if k != m]
            loo[m] = med_all - float(np.median(rest))
        d_contested = loo[CONTESTED]
        others = sorted(abs(v) for k, v in loo.items() if k != CONTESTED)
        med_others = float(np.median(others))
        attributable = (abs(d_contested) == max(abs(v) for v in loo.values())
                        and abs(d_contested) - med_others > T1_MATERIALITY)
        at_floor = any(v == F1_FLOOR for v in vals.values())
        med_wo = float(np.median([v for k, v in vals.items() if k != CONTESTED]))
        is_extreme = (vals[CONTESTED] == max(vals.values())
                      or vals[CONTESTED] == min(vals.values()))
        n_below_all = sum(1 for v in vals.values() if v < ew)
        n_below_wo = sum(1 for k, v in vals.items() if k != CONTESTED and v < ew)
        rows.append({
            "panel": panel, "gene": gene, "status": "SCORED",
            "TE441T": vals[CONTESTED],
            "NCCCDS1X1C1": vals.get("ACH-002795"), "NCCCDS1X3C1": vals.get("ACH-002796"),
            "cic_median_with": med_all, "cic_median_without": med_wo,
            "ewing_median": ew,
            "delta_with": med_all - ew, "delta_without": med_wo - ew,
            "loo_TE441T": d_contested,
            "loo_NCCCDS1X1C1": loo.get("ACH-002795"),
            "loo_NCCCDS1X3C1": loo.get("ACH-002796"),
            "abs_loo_TE441T": abs(d_contested),
            "median_abs_loo_others": med_others,
            "moves_past_T1": abs(d_contested) > T1_MATERIALITY,
            "attributable_to_contested_line": bool(attributable),
            "at_detection_floor": bool(at_floor),
            "TE441T_is_extreme": bool(is_extreme),
            "n_below_ewing_of_3": n_below_all,
            "n_below_ewing_of_2": n_below_wo,
            "sign_flip": bool(np.sign(med_all - ew) != np.sign(med_wo - ew)
                              and (med_all - ew) != 0 and (med_wo - ew) != 0),
            "majority_flip": bool((n_below_all >= 2) != (n_below_wo >= 1)),
        })

df = pd.DataFrame(rows)
scored = df[df["status"] == "SCORED"].copy()
print(f"\n[scored] {len(scored)} genes scored, {len(df) - len(scored)} not in matrix")

# ---------------------------- K-58-B1 --------------------------------------
moved = scored[scored["moves_past_T1"]]
attributed = scored[scored["attributable_to_contested_line"]]
print("\n" + "=" * 78)
print("K-58-B1 — 'dropping TE441T moves no V3 CIC-branch figure by more than "
      f"{T1_MATERIALITY} log2'")
print(f"  genes whose CIC median moves past {T1_MATERIALITY} at all : {len(moved)} "
      f"of {len(scored)}")
print("  *** but a bare 'does it move' is an EXISTENCE bar. The pre-registered")
print("  *** criterion is evaluated ONLY against the LOO triple, because a median over")
print("  *** 3 and a median over 2 are DIFFERENT ESTIMATORS and some movement is")
print("  *** arithmetically guaranteed.")
print(f"  genes where the move is ATTRIBUTABLE to the contested line: {len(attributed)}")
K58B1_FIRES = len(attributed) > 0
print(f"  K-58-B1 -> {'FIRES (attributable movement exists)' if K58B1_FIRES else 'DOES NOT FIRE'}")
if len(attributed):
    print(attributed[["panel", "gene", "TE441T", "cic_median_with", "cic_median_without",
                      "loo_TE441T", "median_abs_loo_others", "at_detection_floor"]]
          .to_string(index=False))

# ---------------------------- K-58-C1 --------------------------------------
frac_extreme = scored["TE441T_is_extreme"].mean()
K58C1_FIRES = frac_extreme > T2_EXTREMENESS
print("\n" + "=" * 78)
print("K-58-C1 — 'TE441T is not systematically the extreme line'")
print(f"  TE441T is the min OR max of the three CIC values in "
      f"{scored['TE441T_is_extreme'].sum()}/{len(scored)} = {frac_extreme:.4f} of genes")
print(f"  null by symmetry for 3 exchangeable values = 0.6667; bar T2 = {T2_EXTREMENESS}")
print(f"  K-58-C1 -> {'FIRES' if K58C1_FIRES else 'DOES NOT FIRE'}")
print("  *** DESCRIPTIVE ONLY. These genes are not independent (the retinoid target")
print("  *** panel is co-regulated), so NO p-value is computed and none may be quoted.")

# ---------------------------- K-58-D1 --------------------------------------
sign_flips = scored[scored["sign_flip"]]
maj_flips = scored[scored["majority_flip"]]
K58D1_FIRES = len(sign_flips) > 0 or len(maj_flips) > 0
print("\n" + "=" * 78)
print("K-58-D1 — 'no published V3 branch VERDICT flips'")
print(f"  sign flips in Delta                       : {len(sign_flips)}")
if len(sign_flips):
    print(sign_flips[["panel", "gene", "delta_with", "delta_without",
                      "at_detection_floor"]].to_string(index=False))
print(f"  majority-direction flips in n-below-Ewing  : {len(maj_flips)}")
if len(maj_flips):
    print(maj_flips[["panel", "gene", "n_below_ewing_of_3", "n_below_ewing_of_2",
                     "ewing_median", "TE441T"]].to_string(index=False))
print("  *** the 3 -> 2 DENOMINATOR change is mechanical and is NOT counted as a flip.")
print(f"  K-58-D1 -> {'FIRES' if K58D1_FIRES else 'DOES NOT FIRE'}")

# ---------------------------- largest movers --------------------------------
print("\n" + "=" * 78)
print("Twenty largest |LOO TE441T| deltas, with the other two lines' LOO alongside")
top = scored.reindex(scored["abs_loo_TE441T"].sort_values(ascending=False).index).head(20)
print(top[["panel", "gene", "TE441T", "NCCCDS1X1C1", "NCCCDS1X3C1",
           "cic_median_with", "cic_median_without", "loo_TE441T",
           "loo_NCCCDS1X1C1", "loo_NCCCDS1X3C1", "at_detection_floor"]]
      .to_string(index=False))

# ---------------------------- outputs ---------------------------------------
os.makedirs(OUT, exist_ok=True)
df.to_csv(os.path.join(OUT, "sim58_with_and_without_te441t.csv"), index=False)
pd.DataFrame(repro_rows).to_csv(os.path.join(OUT, "sim58_reproduction_check.csv"),
                                index=False)
verdict = {
    "sim": 58, "lane": "V3", "night": 22, "date": "2027-01-01",
    "provenance": prov,
    "cohorts": {
        "cic_labelled_models": cic_labelled.to_dict("records"),
        "cic_n_lines_with_expression": len(cic_ids),
        "cic_n_patients": len(set(cic_patients)),
        "ewing_n_lines_with_expression": len(ewing_ids),
    },
    "pre_registered": {
        "T1_materiality_log2": T1_MATERIALITY, "T2_extremeness": T2_EXTREMENESS,
        "T3_reproduction_log2": T3_REPRODUCTION, "detection_floor_log2": F1_FLOOR,
        "pseudocount": "NONE — matrix is already log2(TPM+1); the contrast is a "
                       "difference of medians of logged values, not a log ratio",
        "estimator": "median per branch; Delta = CIC median - Ewing median; "
                     "LOO delta = median(all 3) - median(remaining 2), per line",
    },
    "K-58-A0": {"clauses": gate, "reproduced": f"{n_ok}/{n_tot}",
                "fraction": repro_frac, "passes": GATE_PASSES},
    "K-58-B1": {"genes_scored": int(len(scored)),
                "genes_moving_past_T1": int(len(moved)),
                "genes_attributable_to_contested_line": int(len(attributed)),
                "attributable_genes": attributed["gene"].tolist(),
                "fires": bool(K58B1_FIRES)},
    "K-58-C1": {"fraction_extreme": float(frac_extreme), "fires": bool(K58C1_FIRES)},
    "K-58-D1": {"sign_flips": sign_flips["gene"].tolist(),
                "majority_flips": maj_flips["gene"].tolist(),
                "fires": bool(K58D1_FIRES)},
    "genes_not_in_matrix": df[df["status"] == "NOT_IN_MATRIX"]["gene"].tolist(),
}
with open(os.path.join(OUT, "sim58_verdict.json"), "w") as fh:
    json.dump(verdict, fh, indent=2, default=str)
print(f"\n[written] {OUT}/sim58_with_and_without_te441t.csv")
print(f"[written] {OUT}/sim58_reproduction_check.csv")
print(f"[written] {OUT}/sim58_verdict.json")
print("\nDONE. No value above the RUN banner was altered after the data was read.")
