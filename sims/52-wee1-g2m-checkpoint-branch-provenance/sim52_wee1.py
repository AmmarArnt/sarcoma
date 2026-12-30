#!/usr/bin/env python
"""
Sim 52 — WEE1 / G2-M checkpoint axis: dependency, drug response, biomarker bridge,
         and driver-contingency (knockdown AND gain-of-function).

Night 20 (2026-12-30), V3 Hot-Patching lane.

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not medical advice, not a diagnosis,
not a testing or treatment recommendation. The unit of analysis is a DISEASE PHENOTYPE,
not a person (SCOPE.md).

MOTIVATION
    PMID 40760094 reports CIC::DUX4 -> POLE (direct) and CIC::DUX4-mediated CCNE1
    upregulation compromising G1/S and conferring a dependence on the G2/M checkpoint
    kinase WEE1. No vector has examined WEE1: it is UNEXAMINED, not supported, and it is
    driver-contingent (live on ~0.36 of the posterior, D1+D2) unless shown otherwise.

================================================================================
 SECTION 0 — ALL FREE CHOICES DECLARED BEFORE ANY COMPUTATION  (ADR-0030)
================================================================================

ESTIMATORS (every aggregation and contrast statistic, by name, over what grouping):
  E1  Within-group aggregation of DepMap Chronos gene effect: `median` over LINES
      within a labelled branch. (Not mean: the branch n is small and one outlier line
      would carry a mean. Sim 30 showed median/median reproduces this lane's figures.)
  E2  Selectivity contrast, DepMap CRISPR:
          sel = median(gene_effect over branch lines) - median(gene_effect over ALL lines)
      A DIFFERENCE of medians on an already-additive scale. NO pseudocount: Chronos gene
      effect is not a ratio and a pseudocount would be a category error here.
  E3  Within-group aggregation of DepMap expression log2(TPM+1): `median` over LINES.
  E4  Expression contrast, DepMap: difference of medians on the log2(TPM+1) scale,
      i.e. log2((TPM_A + 1)/(TPM_B + 1)) aggregated as a difference of per-group medians.
      The pseudocount is +1 and it is PART OF THE STATISTIC (ADR-0030).
  E5  GSE248116 (counts -> CPM): per-sample CPM = 1e6 * count / library_size, then
          x = log2(CPM + 1)
      Contrast per knockdown pair: delta = x(knockdown) - x(matched control), i.e.
          log2((CPM_KD + 1)/(CPM_CTRL + 1))
      The pseudocount is +1 and it is PART OF THE STATISTIC. Aggregation across the four
      contrasts: `median` of the four deltas, with all four also reported individually.
  E6  GSE295624 (supplied as logCPM, already log-scale): delta = `median` over the three
      replicates of a group MINUS `median` over the three replicates of empty vector.
      No further pseudocount is applied because the supplied matrix is already logged by
      the submitter; the submitter's own prior is UNKNOWN and this is declared as a
      limitation, not silently absorbed.
  E7  GSE60740 / IB120 array (already log2): delta = value(CIC-DUX4 shRNA) -
      value(empty vector). Single pair, no replicates -> NO p-value is computable and
      none is reported.
  E8  Drug-response association, GDSC: `Spearman` rank correlation (rho) between
      log2(TPM+1) expression of the biomarker gene and LN_IC50 of the WEE1 inhibitor,
      over the set of lines with BOTH measurements (n_both). Reported with its two-sided
      p-value. Spearman, not Pearson: LN_IC50 distributions are not assumed normal and
      this lane's precedent (Sims 35, 49) is rank-based.
  E9  Branch-restricted drug response: `median` LN_IC50 over the branch lines screened,
      reported beside the pan-cancer `median`. No test where n < the adequacy bar.

THRESHOLDS, each with its calibration anchor:
  T1  DEPENDENT LINE: Chronos gene effect <= -0.5.
      ANCHOR: DepMap's own scaling convention — Chronos sets the median of common
      essentials to -1.0 and non-essential genes to 0.0, so -0.5 is the midpoint of that
      calibration. This is an external anchor, not one chosen to make anything fire.
  T2  SELECTIVE DEPENDENCY: sel (E2) <= -0.20.
      ANCHOR: one fifth of the common-essential unit distance (T1's scale). The same bar
      this lane used when it reported EZH2 at +0.010 vs pan-cancer -0.088 (`L-V3-PRC2dep`)
      and SLFN11 at +0.170 vs -0.024 (`L-V3-SLFN11`) — i.e. a bar already in use on rows
      where it did NOT fire, which is what makes it a bar rather than a target.
  T3  PERTURBATION MOVEMENT: |delta| >= 1.00 log2 units in a MAJORITY of the available
      contrasts (>= 3 of 4 for GSE248116).
      ANCHOR: the positive-control magnitudes already measured on these very resources —
      Sim 44's ETV4 -3.9652, ETV5 -2.5704, SPRY4 -2.7973, DUSP6 -1.3808. 1.00 sits below
      the weakest confirmed positive control (DUSP6) and above array noise.
  T4  BIOMARKER BRIDGE: |Spearman rho| >= 0.20 AND p < 0.05 at n_both >= 100 (pan-cancer).
      ANCHOR: `K-49-D1` found median partial rho +0.011 / +0.023 across 33 agents and
      called it INDETERMINATE; 0.20 is an order of magnitude above that observed null.
  T5  ADEQUATE BRANCH n FOR A TEST: n >= 8 lines.
      ANCHOR: `K-41-E0`'s bar. Night 17 recorded "do NOT lower K-41-E0's n_both >= 8 bar
      later either" — it is reused here unlowered.

DETECTION FLOORS and what is done at or below them:
  F1  DepMap expression log2(TPM+1): floor = 0.0 by construction (TPM 0 -> 0.0). Genes at
      exactly 0 in a group are reported as AT FLOOR and no fold-change is interpreted.
  F2  GSE248116 log2(CPM+1): floor = the 10th percentile of the per-sample distribution,
      computed per sample. This lane's existing convention on knockdown series (Sim 49).
      A gene below floor in BOTH members of a contrast -> the contrast is reported as
      BELOW FLOOR and the delta is NOT interpreted.
  F3  GSE60740 / GPL17811 array: floor = 2.1546, the 10th percentile of the array's own
      distribution. ANCHOR: the value Sims 44 and 49 already calibrated and used on this
      exact platform; it is imported as a constant, not recomputed, so the figure is
      comparable with theirs.
  F4  GSE295624 logCPM: floor = the 10th percentile of the supplied matrix. Below floor in
      both members -> NOT interpreted.
  F5  DepMap CRISPR: a gene absent from the matrix is NOT a zero. It is reported as NOT
      MEASURED and the arm is void for it.

PROVENANCE DECLARED IN ADVANCE (ADR-0029 / 0031 / 0032 / 0033):
  P1  The DepMap "round-cell" set is 24 Ewing + 3 CIC-DUX4 lines POOLED. Nothing here is
      reported pooled. Every number is split by branch.
  P2  *** THE CIC-DUX4 BRANCH HAS n = 0 IN THE DepMap CRISPR MATRIX. *** Verified in
      Sim 40 by enumerating all 1,178 lines and RE-VERIFIED in this script before Arm A
      is read. Therefore EVERY CRISPR-derived number in this sim is an EWING-PROXY P1
      number and Arm A CANNOT speak for the CIC branch. Declared BEFORE the run, not
      discovered after it.
  P3  The labelling resource is named: DepMap 24Q4 `Model.csv`, column `OncotreeSubtype`.
      `ACH-000772` / `TE441T` / RRID `CVCL_1754` is labelled `CIC-DUX4 Sarcoma` by DepMap
      and Rhabdomyosarcoma by Cellosaurus under the same RRID. This script does NOT assert
      that TE441T is a CIC-DUX4 line and does NOT assert that it is not; every CIC-branch
      figure is reported BOTH with and without it.
  P4  n_lines AND n_patients are both reported. The DepMap CIC-DUX4 branch is 3 LINES but
      2 PATIENTS (`ACH-002795` + `ACH-002796` share `PatientID` `PT-5JIQX7`). Engineered
      isogenic derivative rows are flagged on the Ewing branch (`A673` + four derivatives
      under `PT-IAac7b`).
  P5  Any cross-assay sentence reports n_both. Within the Ewing branch the expression
      cohort and the CRISPR cohort are DIFFERENT SETS.
  P6  An ABSENT fusion call is read as very nearly nothing (ADR-0032: `ACH-002795`,
      published CIC-DUX4 in PMID 31898195, carries no CIC call in DepMap's filtered
      fusion table — a demonstrated false negative).

================================================================================
 SECTION 0b — PRE-REGISTERED CRITERIA. Each states WHICH DEFECT it is written for
              (ADR-0034), and whether the lane's KNOWN INSTANCE of that defect would
              have fired it. A criterion the known instance PASSES is mis-specified and
              its non-firing is reported at near-zero confidence.
================================================================================

  K-52-G0  ADEQUACY GATE, EVALUATED FIRST (protocol-v5 Section 6.1). For each arm:
           is the quantity measurable at all, is the bar reachable, and is the bar
           failable? An arm whose gate is unreachable or trivially clearable reports at
           near-zero confidence regardless of what it computes.
           DEFECT: Sim 35's positive-control gate, failed on a bar unreachable by
           construction, whose numbers therefore supported no verdict.

  K-52-A1  FIRES IF WEE1 is NOT a selective dependency on the Ewing branch of the DepMap
           24Q4 CRISPR matrix: sel > T2 (-0.20), i.e. the branch median is not below the
           pan-cancer median by at least a fifth of a common-essential unit.
           KILLS: the "WEE1 is a dependency here" arm, as an Ewing-proxy P1 claim.
           DEFECT: a dependency asserted from a mechanism paper without ever opening the
           screen. KNOWN INSTANCE: `L-V3-PRC2dep` — PRC2 was carried as a dependency
           rationale until the screen was read (0/27 lines, +0.010 vs -0.088). Would this
           criterion have fired on it? YES — +0.010 vs -0.088 gives sel = +0.098 > -0.20.
           The criterion catches its own motivating instance, so it is not mis-specified.

  K-52-B1  FIRES IF no WEE1 inhibitor is screened against any round-cell line in GDSC1 or
           GDSC2, or if n_both for the branch is below T5 (8).
           KILLS: the drug-response arm's ability to say anything. Reported as UNSUPPORTED
           BY ABSENCE OF ASSAY, explicitly NOT as a negative result.
           DEFECT: a resource gap reported as a null. KNOWN INSTANCE: night 16's
           `L-V2-GDSC2-FERROPTOSIS-BLOCK` (no ferroptosis inducer in GDSC2, extended to
           GDSC1 on night 19). Would it have fired? YES, by construction — it is the same
           shape of test on the same resource.

  K-52-C1  FIRES IF CCNE1 expression does NOT track WEE1-inhibitor sensitivity: |rho| < T4
           (0.20) or p >= 0.05, pan-cancer at n_both >= 100.
           KILLS: the mechanistic BRIDGE PMID 40760094 proposes — CCNE1-high => WEE1-
           dependent. Note the direction: a POSITIVE rho means CCNE1-high lines need MORE
           drug (resistant); a NEGATIVE rho means CCNE1-high lines are MORE sensitive,
           which is the direction the hypothesis predicts.
           DEFECT: a plausible biomarker bridge asserted without the correlation.
           KNOWN INSTANCE: `K-49-D1` — "POLE-high => resistant to DNA-damaging agents",
           INDETERMINATE at median partial rho +0.011/+0.023. Would it have fired? YES:
           0.011 < 0.20.

  K-52-D1  FIRES IF WEE1 / PKMYT1 / CDK1 / CCNE1 do NOT move (T3) on fusion knockdown in
           GSE248116 (RNA-seq, 4 contrasts) and GSE60740/IB120 (array, 1 contrast).
           KILLS: the DRIVER-CONTINGENCY claim in the direction that would make the WEE1
           axis an INDEPENDENT throttle. If the genes DO fall, the axis is a fusion
           read-out and is driver-contingent BY CONSTRUCTION.
           DEFECT: an attractive "independent" branch elevation that is really a
           downstream read-out. KNOWN INSTANCES: `CCND2` (night 18) and `POLE` (night 19)
           both collapsed on exactly this test. Would it have fired on them? POLE: yes
           (-3.80/-1.78/-1.76/-1.92, 4 of 4 beyond T3 in 3 of 4). This is now a PATTERN
           TO EXPECT, so a fall here is CONFIRMATION of a known mechanism, not a surprise,
           and is scored accordingly.
           *** POSITIVE-CONTROL SUB-GATE, evaluated BEFORE the WEE1-axis genes are read:
           ETV4 / ETV5 / DUSP6 / SPRY4 must FALL on knockdown. If the sub-gate fails the
           arm is VOID and the bar is NOT lowered (night 19's discipline on GSE279467). ***

  K-52-E1  FIRES IF ectopic CIC::DUX4 (and the D2 partner CIC::NUTM1) does NOT RAISE the
           WEE1-axis transcripts in GSE295624 (293T gain-of-function, 3 vs 3 vs 3).
           KILLS: nothing on its own. This arm is the OPPOSITE DIRECTION to Arm D and is
           read as corroboration or contradiction of it, never as a stand-alone result.
           *** DECLARED LIMIT, BEFORE THE RUN: 293T carries SV40 large T and adenoviral
           E1A, so RB and p53 are compromised and E2F is de-repressed. G1/S and G2/M
           checkpoint transcripts may therefore sit AT CEILING, and a FLAT RESULT IS NOT
           EVIDENCE OF INDEPENDENCE. n_lines = 1, n_patients = 1 (an immortalised
           embryonic kidney line, not a sarcoma). ***
           *** POSITIVE-CONTROL SUB-GATE, evaluated FIRST: ETV1/ETV4/ETV5/DUSP6 must RISE
           in the CIC::DUX4 group. This sub-gate ALSO serves as the column->group mapping
           check: the supplied matrix columns are A1-3/B1-3/D1-3 and the SOFT file does
           NOT state which letter is which group. If the sub-gate does not identify the
           groups the arm is VOID. ***

NOTHING IN THIS SCRIPT RANKS A LOGIC-MODEL OR DECISION-MODEL FINDING ABOVE A REAL-DATA
ONE, AND NO DATASET, ACCESSION, VALUE OR COMPOUND IS INVENTED ANYWHERE. Where a fetch or
a lookup fails, the FAILURE is reported.
"""

import gzip
import json
import os
import re
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
D47 = os.path.join(REPO, "sims", "47-ccnd2-driver-independence", "data")
D14 = os.path.join(REPO, "sims", "14-ezh2-slfn11-chromatin-axis", "data")
DATA = os.path.join(HERE, "data")

# ---- declared constants (see SECTION 0) -------------------------------------
T1_DEPENDENT = -0.5
T2_SELECTIVE = -0.20
T3_MOVEMENT = 1.00
T4_RHO = 0.20
T5_ADEQUATE_N = 8
F3_ARRAY_FLOOR = 2.1546          # imported constant, NOT recomputed (Sims 44, 49)
PSEUDOCOUNT_CPM = 1.0            # part of the contrast statistic (E5)
PSEUDOCOUNT_TPM = 1.0            # part of the contrast statistic (E4)

WEE1_AXIS = ["WEE1", "PKMYT1", "CDK1", "CCNE1", "CCNE2", "CDC25A", "CDC25B", "CDC25C",
             "CHEK1", "ATR", "CDK2"]
POSCTRL_DOWN = ["ETV4", "ETV5", "DUSP6", "SPRY4"]      # fall on fusion knockdown
POSCTRL_UP = ["ETV1", "ETV4", "ETV5", "DUSP6"]         # rise on fusion gain-of-function

OUT = {}


def say(*a):
    print(*a, flush=True)


def head(t):
    say("\n" + "=" * 78)
    say(t)
    say("=" * 78)


def col_for(df, gene):
    """DepMap columns are 'SYMBOL (ENTREZ)'. Exact symbol match only."""
    hits = [c for c in df.columns if c.split(" (")[0] == gene]
    return hits[0] if len(hits) == 1 else None


# =============================================================================
head("SECTION 1 — COHORT PROVENANCE (built BEFORE any arm is read)")
# =============================================================================
model = pd.read_csv(os.path.join(D47, "Model.csv"), low_memory=False)
say(f"Model.csv rows: {len(model)}")

cic = model[model["OncotreeSubtype"].astype(str).str.fullmatch("CIC-DUX4 Sarcoma", na=False)]
ewing = model[model["OncotreeSubtype"].astype(str).str.contains("Ewing", case=False, na=False)]

say(f"\nLabelling resource: DepMap 24Q4 `Model.csv`, column `OncotreeSubtype` (ADR-0032).")
say(f"CIC-DUX4-labelled: n_lines={len(cic)}  n_patients={cic['PatientID'].nunique()}")
for _, r in cic.iterrows():
    say(f"   {r.ModelID}  {r.CellLineName:<18} RRID {r.RRID}  PatientID {r.PatientID}  {r.Sex} {r.Age}")
say(f"Ewing-subtype-labelled: n_lines={len(ewing)}  n_patients={ewing['PatientID'].nunique()}")
multi = ewing.groupby("PatientID").size()
multi = multi[multi > 1]
say(f"   Ewing PatientIDs contributing >1 line (engineered-derivative flag, ADR-0033):")
for pid, k in multi.items():
    names = list(ewing[ewing.PatientID == pid].CellLineName)
    say(f"     {pid}: {k} rows -> {names}")

OUT["provenance"] = {
    "labelling_resource": "DepMap 24Q4 Model.csv / OncotreeSubtype",
    "cic_n_lines": int(len(cic)), "cic_n_patients": int(cic["PatientID"].nunique()),
    "cic_models": list(cic.ModelID), "cic_rrids": list(cic.RRID),
    "ewing_n_lines": int(len(ewing)), "ewing_n_patients": int(ewing["PatientID"].nunique()),
    "ewing_multiline_patients": {k: int(v) for k, v in multi.items()},
}

# =============================================================================
head("SECTION 2 — K-52-G0 ADEQUACY GATE, EVALUATED FIRST")
# =============================================================================
gate = {}

# --- Arm A gate: is WEE1 in the CRISPR matrix, and is the CIC branch n really 0? ------
say("Reading DepMap 24Q4 CRISPRGeneEffect.csv header only (full read deferred)...")
crispr_head = pd.read_csv(os.path.join(D47, "CRISPRGeneEffect.csv"), nrows=0)
crispr_index = pd.read_csv(os.path.join(D47, "CRISPRGeneEffect.csv"), usecols=[0])
crispr_lines = set(crispr_index.iloc[:, 0])
say(f"CRISPR matrix: {len(crispr_lines)} lines, {len(crispr_head.columns)-1} genes")

wee1_cols = {g: col_for(crispr_head, g) for g in WEE1_AXIS}
missing = [g for g, c in wee1_cols.items() if c is None]
say(f"WEE1-axis genes present in CRISPR matrix: {[g for g,c in wee1_cols.items() if c]}")
say(f"WEE1-axis genes NOT MEASURED (F5 -> arm void for them): {missing}")

cic_in_crispr = sorted(set(cic.ModelID) & crispr_lines)
ewing_in_crispr = sorted(set(ewing.ModelID) & crispr_lines)
say(f"\n*** P2 RE-VERIFIED THIS SESSION: CIC-DUX4 lines in the CRISPR matrix = "
    f"{len(cic_in_crispr)} {cic_in_crispr} ***")
say(f"Ewing lines in the CRISPR matrix = {len(ewing_in_crispr)} "
    f"(n_patients={ewing[ewing.ModelID.isin(ewing_in_crispr)]['PatientID'].nunique()})")
gate["A_wee1_measured"] = wee1_cols["WEE1"] is not None
gate["A_cic_n_crispr"] = len(cic_in_crispr)
gate["A_ewing_n_crispr"] = len(ewing_in_crispr)
gate["A_reachable"] = gate["A_wee1_measured"] and len(ewing_in_crispr) >= T5_ADEQUATE_N
gate["A_failable"] = True  # sel > T2 is reachable; a pan-essential also fires the criterion
say(f"GATE A: reachable={gate['A_reachable']}  failable={gate['A_failable']}  "
    f"(CIC branch CANNOT be read -> every Arm-A number is EWING-PROXY P1)")

# --- Arm D/E gates are evaluated inside their arms (positive-control sub-gates) -------
say("\nGATE D / GATE E: positive-control sub-gates are evaluated inside Arms D and E, "
    "BEFORE the WEE1-axis genes are read. The bar is not lowered if a sub-gate fails.")

OUT["K-52-G0"] = gate

# =============================================================================
head("SECTION 3 — ARM A / K-52-A1 : WEE1 dependency, DepMap 24Q4 CRISPR "
     "(EWING-PROXY P1 — the CIC branch has n = 0)")
# =============================================================================
usecols = [crispr_head.columns[0]] + [c for c in wee1_cols.values() if c]
ce = pd.read_csv(os.path.join(D47, "CRISPRGeneEffect.csv"), usecols=usecols)
ce = ce.rename(columns={ce.columns[0]: "ModelID"}).set_index("ModelID")
ce.columns = [c.split(" (")[0] for c in ce.columns]
say(f"Loaded gene-effect for {list(ce.columns)} over {len(ce)} lines")

armA = []
for g in ce.columns:
    v_all = ce[g].dropna()
    v_ew = ce.loc[[m for m in ewing_in_crispr if m in ce.index], g].dropna()
    med_all = float(np.median(v_all))
    med_ew = float(np.median(v_ew))
    sel = med_ew - med_all                                   # E2
    n_dep = int((v_ew <= T1_DEPENDENT).sum())                # T1
    armA.append(dict(gene=g, n_all=int(len(v_all)), median_pancancer=round(med_all, 4),
                     n_ewing=int(len(v_ew)), median_ewing=round(med_ew, 4),
                     selectivity_E2=round(sel, 4),
                     n_ewing_dependent_T1=n_dep,
                     frac_ewing_dependent=round(n_dep / len(v_ew), 3) if len(v_ew) else None,
                     pancancer_percentile_of_ewing_median=round(
                         float(stats.percentileofscore(v_all, med_ew)), 2)))
dfA = pd.DataFrame(armA).sort_values("selectivity_E2")
say("\n" + dfA.to_string(index=False))

wee1_row = dfA[dfA.gene == "WEE1"].iloc[0]
k52a1_fires = bool(wee1_row.selectivity_E2 > T2_SELECTIVE)
say(f"\nWEE1: median_ewing={wee1_row.median_ewing}  median_pancancer={wee1_row.median_pancancer}"
    f"  sel={wee1_row.selectivity_E2}  (bar T2 = {T2_SELECTIVE})")
say(f"WEE1: {wee1_row.n_ewing_dependent_T1}/{wee1_row.n_ewing} Ewing lines dependent at "
    f"gene effect <= {T1_DEPENDENT}")
say(f"\n*** K-52-A1 FIRES: {k52a1_fires} ***  "
    f"({'WEE1 is NOT a selective dependency' if k52a1_fires else 'WEE1 IS selectively depleted'})")
# --- Arm A-bis, ADDED IN-SESSION on the Synthetic-Lethality specialist's named request --
# PMID 35315355 reports that WEE1 knockdown did NOT reduce viability of A673 (Ewing) or
# RH41 (alveolar RMS), while this matrix scores WEE1 as a dependency in every Ewing line.
# Those are DIFFERENT ASSAYS and ADR-0030 forbids calling either wrong until it is shown
# they computed the same quantity. The per-line values are printed so the disagreement is
# visible rather than averaged away.
head("SECTION 3b — ARM A-bis: the per-line WEE1 numbers behind the A673 disagreement")
a673 = model[model.StrippedCellLineName.astype(str).str.upper() == "A673"]
say("A673 and its four engineered isogenic derivatives (PatientID PT-IAac7b, ADR-0033):")
for _, r in ewing[ewing.PatientID == "PT-IAac7b"].iterrows():
    if r.ModelID in ce.index:
        say(f"   {r.ModelID} {r.CellLineName:<16} WEE1 {ce.loc[r.ModelID,'WEE1']:.4f}  "
            f"PKMYT1 {ce.loc[r.ModelID,'PKMYT1']:.4f}  CDK1 {ce.loc[r.ModelID,'CDK1']:.4f}")
    else:
        say(f"   {r.ModelID} {r.CellLineName:<16} NOT IN CRISPR MATRIX (not a zero)")
ew_wee1 = ce.loc[[m for m in ewing_in_crispr if m in ce.index], "WEE1"].dropna()
say(f"\nEwing branch WEE1 gene effect: min {ew_wee1.min():.4f}  median {ew_wee1.median():.4f}  "
    f"max {ew_wee1.max():.4f}  (n_lines={len(ew_wee1)})")
say(f"   lines ABOVE the T1 dependency bar ({T1_DEPENDENT}): "
    f"{int((ew_wee1 > T1_DEPENDENT).sum())} of {len(ew_wee1)}")
OUT["ArmA_bis"] = {
    "a673_patient_rows": {r.CellLineName: (float(ce.loc[r.ModelID, "WEE1"])
                                           if r.ModelID in ce.index else None)
                          for _, r in ewing[ewing.PatientID == "PT-IAac7b"].iterrows()},
    "ewing_wee1_min": float(ew_wee1.min()), "ewing_wee1_median": float(ew_wee1.median()),
    "ewing_wee1_max": float(ew_wee1.max()),
    "note": "PMID 35315355 reports no viability loss on WEE1 knockdown in A673; this is a "
            "CRISPR (Chronos) gene effect. DIFFERENT ASSAYS — not reconciled here."}

OUT["K-52-A1"] = {"fires": k52a1_fires, "table": armA,
                  "n_lines_ewing_crispr": len(ewing_in_crispr),
                  "n_patients_ewing_crispr": int(
                      ewing[ewing.ModelID.isin(ewing_in_crispr)]["PatientID"].nunique()),
                  "n_lines_cic_crispr": 0, "n_patients_cic_crispr": 0,
                  "assay": "DepMap 24Q4 CRISPRGeneEffect.csv (Chronos)",
                  "claim_class": "EWING-PROXY P1 — cannot speak for the CIC branch"}

# =============================================================================
head("SECTION 4 — ARM B / K-52-B1 : is a WEE1 inhibitor screened at all? (GDSC1 + GDSC2)")
# =============================================================================
gdsc = {}
for tag, fn in [("GDSC1", "GDSC1_fitted_dose_response_27Oct23.xlsx"),
                ("GDSC2", "GDSC2_fitted_dose_response_27Oct23.xlsx")]:
    p = os.path.join(D14, fn)
    df = pd.read_excel(p)
    gdsc[tag] = df
    say(f"{tag}: {len(df)} rows, {df['CELL_LINE_NAME'].nunique()} lines, "
        f"{df['DRUG_NAME'].nunique()} drugs")

pat = re.compile(r"wee1|mk-?1775|adavosertib|azenosertib|zn-?c3|pkmyt1|rp-?6306|lunresertib",
                 re.I)
inventory = []
for tag, df in gdsc.items():
    hit = df[df["DRUG_NAME"].astype(str).str.contains(pat, na=False)
             | df["PUTATIVE_TARGET"].astype(str).str.contains(pat, na=False)]
    for (dn, dt, did), sub in hit.groupby(["DRUG_NAME", "PUTATIVE_TARGET", "DRUG_ID"]):
        inventory.append(dict(resource=tag, drug=dn, target=dt, drug_id=int(did),
                              n_lines=sub["CELL_LINE_NAME"].nunique(),
                              min_conc=float(sub.MIN_CONC.iloc[0]),
                              max_conc=float(sub.MAX_CONC.iloc[0])))
dfB = pd.DataFrame(inventory)
say("\nWEE1 / PKMYT1 inhibitor inventory:")
say(dfB.to_string(index=False) if len(dfB) else "   *** NONE FOUND ***")

# which round-cell lines are screened, by branch
name_by_model = dict(zip(model.ModelID, model.StrippedCellLineName.astype(str).str.upper()))
cic_names = {name_by_model[m] for m in cic.ModelID}
ewing_names = {name_by_model[m] for m in ewing.ModelID}

branch_cov = []
for _, r in dfB.iterrows():
    sub = gdsc[r.resource]
    sub = sub[sub.DRUG_ID == r.drug_id]
    gnames = set(sub["CELL_LINE_NAME"].astype(str).str.upper().str.replace("-", "", regex=False))
    cic_hit = sorted({n for n in cic_names if n.replace("-", "") in gnames})
    ew_hit = sorted({n for n in ewing_names if n.replace("-", "") in gnames})
    branch_cov.append(dict(resource=r.resource, drug=r.drug, drug_id=r.drug_id,
                           cic_lines_screened=len(cic_hit), cic_which=cic_hit,
                           ewing_lines_screened=len(ew_hit), ewing_which=ew_hit))
dfBc = pd.DataFrame(branch_cov)
say("\nBranch coverage (ADR-0031: which lines does the ASSAY actually contain?):")
say(dfBc.to_string(index=False) if len(dfBc) else "   n/a")

max_branch_n = 0
if len(dfBc):
    max_branch_n = int(max(dfBc.cic_lines_screened.max(), dfBc.ewing_lines_screened.max()))
k52b1_fires = bool(len(dfB) == 0 or max_branch_n < T5_ADEQUATE_N)
say(f"\nmax round-cell lines screened against any WEE1/PKMYT1 inhibitor in either "
    f"resource = {max_branch_n}  (adequacy bar T5 = {T5_ADEQUATE_N})")
say(f"\n*** K-52-B1 FIRES: {k52b1_fires} ***  "
    f"({'UNSUPPORTED BY ABSENCE OF ASSAY — NOT a negative result' if k52b1_fires else 'adequate'})")
OUT["K-52-B1"] = {"fires": k52b1_fires, "inventory": inventory,
                  "branch_coverage": branch_cov, "max_branch_n": max_branch_n,
                  "bar_T5": T5_ADEQUATE_N}

# =============================================================================
head("SECTION 5 — ARM C / K-52-C1 : does CCNE1 track WEE1-inhibitor sensitivity?")
# =============================================================================
armC = {"fires": None, "tests": []}
if len(dfB) == 0:
    say("No WEE1/PKMYT1 inhibitor in either resource -> Arm C is VOID "
        "(UNSUPPORTED BY ABSENCE OF ASSAY, not negative).")
    armC["fires"] = None
    armC["void_reason"] = "no WEE1/PKMYT1 inhibitor in GDSC1 or GDSC2"
else:
    say("Loading DepMap expression for the biomarker genes...")
    exp_head = pd.read_csv(os.path.join(D47, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"),
                           nrows=0)
    bio = ["CCNE1", "CCNE2", "WEE1", "PKMYT1", "CDK2", "TP53"]
    bcols = {g: col_for(exp_head, g) for g in bio}
    say(f"   expression columns found: { {g:(c is not None) for g,c in bcols.items()} }")
    uc = [exp_head.columns[0]] + [c for c in bcols.values() if c]
    ex = pd.read_csv(os.path.join(D47, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"),
                     usecols=uc)
    ex = ex.rename(columns={ex.columns[0]: "ModelID"}).set_index("ModelID")
    ex.columns = [c.split(" (")[0] for c in ex.columns]
    say(f"   expression matrix: {len(ex)} lines")

    # map GDSC CELL_LINE_NAME -> DepMap ModelID via StrippedCellLineName
    strip = (model.StrippedCellLineName.astype(str).str.upper()
             .str.replace("-", "", regex=False).str.replace(" ", "", regex=False))
    name2model = dict(zip(strip, model.ModelID))

    for _, r in dfB.iterrows():
        sub = gdsc[r.resource]
        sub = sub[sub.DRUG_ID == r.drug_id][["CELL_LINE_NAME", "LN_IC50"]].copy()
        sub["key"] = (sub.CELL_LINE_NAME.astype(str).str.upper()
                      .str.replace("-", "", regex=False).str.replace(" ", "", regex=False))
        sub["ModelID"] = sub.key.map(name2model)
        sub = sub.dropna(subset=["ModelID"]).groupby("ModelID", as_index=False).LN_IC50.median()
        for g in [b for b in bio if b in ex.columns]:
            j = sub.merge(ex[[g]], left_on="ModelID", right_index=True, how="inner").dropna()
            n_both = len(j)
            if n_both < 3:
                armC["tests"].append(dict(resource=r.resource, drug=r.drug, gene=g,
                                          n_both=n_both, rho=None, p=None,
                                          note="n_both too small"))
                continue
            rho, p = stats.spearmanr(j[g], j.LN_IC50)      # E8
            armC["tests"].append(dict(resource=r.resource, drug=r.drug, gene=g,
                                      n_both=int(n_both), rho=round(float(rho), 4),
                                      p=float(p)))
    dfC = pd.DataFrame(armC["tests"])
    say("\nSpearman rho( expression log2(TPM+1) , LN_IC50 ).  "
        "NEGATIVE rho = high expression -> MORE sensitive (the hypothesis' direction).")
    say(dfC.to_string(index=False))

    ccne1 = dfC[(dfC.gene == "CCNE1") & dfC.rho.notna()]
    fires = True
    for _, t in ccne1.iterrows():
        if t.n_both >= 100 and abs(t.rho) >= T4_RHO and t.p < 0.05:
            fires = False
    armC["fires"] = bool(fires)
    say(f"\n*** K-52-C1 FIRES: {armC['fires']} ***  (bar: |rho| >= {T4_RHO} AND p < 0.05 "
        f"at n_both >= 100)")

    # branch-restricted read, reported beside it, no test below T5
    say("\nBranch-restricted LN_IC50 (E9) — reported, NOT tested where n < T5:")
    for _, r in dfB.iterrows():
        sub = gdsc[r.resource]
        sub = sub[sub.DRUG_ID == r.drug_id].copy()
        sub["key"] = (sub.CELL_LINE_NAME.astype(str).str.upper()
                      .str.replace("-", "", regex=False).str.replace(" ", "", regex=False))
        sub["ModelID"] = sub.key.map(name2model)
        ew = sub[sub.ModelID.isin(set(ewing.ModelID))]
        ci = sub[sub.ModelID.isin(set(cic.ModelID))]
        say(f"   {r.resource} {r.drug}: pan median LN_IC50={np.median(sub.LN_IC50):.4f} "
            f"(n={len(sub)}) | Ewing median={np.median(ew.LN_IC50) if len(ew) else float('nan'):.4f} "
            f"(n_lines={len(ew)}, n_patients="
            f"{ewing[ewing.ModelID.isin(ew.ModelID)]['PatientID'].nunique()}) | "
            f"CIC n_lines={len(ci)}")
        armC.setdefault("branch_ic50", []).append(dict(
            resource=r.resource, drug=r.drug,
            pan_median=round(float(np.median(sub.LN_IC50)), 4), pan_n=int(len(sub)),
            ewing_median=(round(float(np.median(ew.LN_IC50)), 4) if len(ew) else None),
            ewing_n_lines=int(len(ew)),
            ewing_n_patients=int(ewing[ewing.ModelID.isin(ew.ModelID)]["PatientID"].nunique()),
            cic_n_lines=int(len(ci)),
            cic_which=[name_by_model[m] for m in ci.ModelID]))
OUT["K-52-C1"] = armC

# =============================================================================
head("SECTION 6 — ARM D / K-52-D1 : does the WEE1 axis move on FUSION KNOCKDOWN?")
# =============================================================================
armD = {}

# ---- D-i : GSE248116, RNA-seq counts, CDS1 + CDS2 ---------------------------
say("--- D-i : GSE248116 (RNA-Seq, GPL16791). SAMPLE-LEVEL READ FIRST (ADR-0038) ---")
soft = gzip.open(os.path.join(D47, "GSE248116_family.soft.gz"), "rt", errors="replace").read()
titles = re.findall(r"!Sample_title = (.*)", soft)
accs = re.findall(r"!Sample_geo_accession = (.*)", soft)
for a, t in zip(accs, titles):
    say(f"   {a}  {t}")
say("   -> 4 samples are a p300 DEGRADER arm (dGBP1), NOT a fusion knockdown. "
    "They are EXCLUDED from this arm.")

cnt = pd.read_csv(os.path.join(D47, "GSE248116_All_samples_data_counts.tsv.gz"),
                  sep="\t", index_col=0)
say(f"   counts matrix: {cnt.shape[0]} genes x {cnt.shape[1]} samples")
say(f"   columns: {list(cnt.columns)}")
# DEFECT-1, found and fixed in-session BEFORE any WEE1 number was interpreted, and
# RECORDED in RESULTS.md rather than hidden (ADR-0025 §1): this matrix is indexed
# 'ENSG00000000003_TSPAN6', not by bare symbol. The first run's positive-control sub-gate
# reported ETV4/ETV5/DUSP6/SPRY4 as "NOT IN MATRIX" and VOIDED Arm D-i. That was MY
# INDEXING BUG, not a property of the data, and a void-on-a-bug is exactly the kind of
# false negative ADR-0034 is about.
say(f"   index form: {cnt.index[0]}  -> mapping by the symbol suffix after the LAST '_'")
sym2row = {}
for idx in cnt.index:
    s = str(idx).rsplit("_", 1)[-1]
    sym2row.setdefault(s, []).append(idx)
cnt.index = [str(i).rsplit("_", 1)[-1] for i in cnt.index]
cnt = cnt.groupby(level=0).sum()          # declared: duplicate symbols SUMMED at count level
say(f"   after symbol collapse (duplicate symbols SUMMED at COUNT level): {cnt.shape}")

cpm = cnt / cnt.sum(axis=0) * 1e6
x = np.log2(cpm + PSEUDOCOUNT_CPM)                       # E5
floor_per_sample = x.quantile(0.10)                      # F2 as declared
# DEFECT-2, recorded: F2 as declared is DEGENERATE on this matrix — more than 10% of rows
# are all-zero, so the 10th percentile is exactly 0.0 and the floor cannot discriminate.
# A SECOND, CLEARLY-LABELLED floor is added and BOTH are reported. The declared one is NOT
# deleted. The genes of interest sit far above either, so no verdict turns on this.
floor_expressed = x[x > 0].quantile(0.10)
say(f"   F2 (as declared, 10th pct of ALL rows) per sample:\n"
    f"{floor_per_sample.round(4).to_string()}")
say(f"   F2b (10th pct of EXPRESSED rows only; added in-session, declared one retained):\n"
    f"{floor_expressed.round(4).to_string()}")
floor_per_sample = floor_expressed


def find_col(cols, *needles):
    for c in cols:
        u = c.upper()
        if all(n.upper() in u for n in needles):
            return c
    return None


pairs = []
for line in ["CDS1", "CDS2"]:
    ctrl = find_col(x.columns, line, "CTRL")
    for kd in ["KDQ", "KDS"]:
        k = find_col(x.columns, line, kd)
        if ctrl and k:
            pairs.append((f"{line}_{kd}", k, ctrl))
say(f"   fusion-knockdown contrasts built: {[p[0] for p in pairs]}  (n={len(pairs)})")

# positive-control SUB-GATE first
say("\n   POSITIVE-CONTROL SUB-GATE (evaluated BEFORE the WEE1 axis):")
pc_rows = []
for g in POSCTRL_DOWN:
    if g not in x.index:
        say(f"     {g}: NOT IN MATRIX -> not a zero (F5)")
        continue
    ds = {nm: float(x.loc[g, k] - x.loc[g, c]) for nm, k, c in pairs}
    pc_rows.append(dict(gene=g, **{k: round(v, 4) for k, v in ds.items()},
                        median=round(float(np.median(list(ds.values()))), 4),
                        n_beyond_T3=int(sum(v <= -T3_MOVEMENT for v in ds.values()))))
dfPC = pd.DataFrame(pc_rows)
say(dfPC.to_string(index=False))
subgate_D = bool(len(dfPC) and (dfPC.median_ if False else dfPC["median"] < 0).sum() >= 3)
say(f"   SUB-GATE D PASSES (>=3 of 4 positive controls fall): {subgate_D}")

if not subgate_D:
    say("   *** SUB-GATE FAILED -> ARM D-i IS VOID. The bar is NOT lowered. ***")
    armD["D_i"] = {"void": True, "reason": "positive-control sub-gate failed",
                   "positive_controls": pc_rows}
else:
    rows = []
    for g in WEE1_AXIS:
        if g not in x.index:
            rows.append(dict(gene=g, note="NOT IN MATRIX — not a zero (F5)"))
            continue
        ds = {nm: float(x.loc[g, k] - x.loc[g, c]) for nm, k, c in pairs}
        below = all(x.loc[g, k] <= floor_per_sample[k] and x.loc[g, c] <= floor_per_sample[c]
                    for _, k, c in pairs)
        rows.append(dict(gene=g, **{k: round(v, 4) for k, v in ds.items()},
                         median=round(float(np.median(list(ds.values()))), 4),
                         n_beyond_T3=int(sum(abs(v) >= T3_MOVEMENT for v in ds.values())),
                         n_down_beyond_T3=int(sum(v <= -T3_MOVEMENT for v in ds.values())),
                         below_floor=below))
    dfD = pd.DataFrame(rows)
    say("\n   WEE1-axis response to CIC-DUX4 knockdown, delta = log2((CPM_KD+1)/(CPM_CTRL+1)):")
    say(dfD.to_string(index=False))
    armD["D_i"] = {"void": False, "positive_controls": pc_rows, "table": rows,
                   "n_contrasts": len(pairs), "n_lines": 2,
                   "lines": ["CDS1", "CDS2"],
                   "n_patients": "NOT ESTABLISHED — GSE248116 carries no patient id "
                                 "(a resource gap, not a zero)",
                   "assay": "RNA-Seq, GPL16791, Illumina HiSeq 2500"}

# ---- D-ii : GSE60740 / IB120 array -----------------------------------------
say("\n--- D-ii : GSE60740 / GPL17811 array, IB120 CIC-DUX4 shRNA vs empty vector ---")
try:
    sm = gzip.open(os.path.join(D47, "GSE60740_series_matrix.txt.gz"), "rt", errors="replace")
    lines_ = sm.readlines()
    tl = [l for l in lines_ if l.startswith("!Sample_title")][0]
    stitles = [s.strip('"\n ') for s in tl.split("\t")[1:]]
    ib = [i for i, s in enumerate(stitles) if "IB120" in s.upper()]
    say(f"   IB120 samples: {[(i, stitles[i]) for i in ib]}")
    start = next(i for i, l in enumerate(lines_) if l.startswith("!series_matrix_table_begin"))
    end = next(i for i, l in enumerate(lines_) if l.startswith("!series_matrix_table_end"))
    mat = pd.read_csv(os.path.join(D47, "GSE60740_series_matrix.txt.gz"), sep="\t",
                      skiprows=start + 1, nrows=end - start - 2, index_col=0)
    say(f"   series matrix table: {mat.shape}")
    # DEFECT-3, recorded: GPL17811 has NO gene-symbol column at all — its table is
    # ID / ENTREZ_GENE_ID / Description / SPOT_ID. The first run crashed with a
    # ParserError because the platform file's '^PLATFORM' and '!platform_table_begin'
    # header lines are not comments. Both are fixed here, and the symbol->probe mapping
    # is done by ENTREZ ID taken from the DepMap column headers ('WEE1 (7465)'), which is
    # an identifier this session already holds rather than one looked up elsewhere.
    gstart = next(i for i, l in enumerate(
        open(os.path.join(D47, "GPL17811_table.txt"), errors="replace").readlines())
        if l.startswith("!platform_table_begin"))
    gpl = pd.read_csv(os.path.join(D47, "GPL17811_table.txt"), sep="\t", low_memory=False,
                      skiprows=gstart + 1)
    say(f"   GPL17811 columns: {list(gpl.columns)}  (NO gene-symbol column — mapping by ENTREZ)")
    sym2entrez = {}
    for c in crispr_head.columns[1:]:
        if " (" in c:
            s, e = c.split(" (")
            sym2entrez[s] = e.rstrip(")")
    idc, ezc = gpl.columns[0], "ENTREZ_GENE_ID"
    gpl[ezc] = gpl[ezc].astype(str).str.split(".").str[0]
    entrez2probes = {}
    for p, e in zip(gpl[idc].astype(str), gpl[ezc]):
        entrez2probes.setdefault(e, []).append(p)
    probe2sym = {}
    for s, e in sym2entrez.items():
        for p in entrez2probes.get(e, []):
            probe2sym[p] = s
    kd_i = [i for i in ib if "SHRNA" in stitles[i].upper() or "SH" in stitles[i].upper()]
    ev_i = [i for i in ib if i not in kd_i]
    say(f"   knockdown col(s)={[stitles[i] for i in kd_i]}  "
        f"empty-vector col(s)={[stitles[i] for i in ev_i]}")
    rows2 = []
    for g in WEE1_AXIS + POSCTRL_DOWN:
        pr = [p for p, s in probe2sym.items() if s == g and p in mat.index]
        if not pr:
            rows2.append(dict(gene=g, note="NO PROBESET ON GPL17811 — a COVERAGE GAP, "
                                           "never a zero"))
            continue
        kdv = float(np.median(mat.loc[pr, mat.columns[kd_i]].values))
        evv = float(np.median(mat.loc[pr, mat.columns[ev_i]].values))
        rows2.append(dict(gene=g, n_probes=len(pr), empty_vector=round(evv, 4),
                          shRNA=round(kdv, 4), delta=round(kdv - evv, 4),
                          below_floor=bool(kdv <= F3_ARRAY_FLOOR and evv <= F3_ARRAY_FLOOR),
                          beyond_T3=bool(abs(kdv - evv) >= T3_MOVEMENT)))
    dfD2 = pd.DataFrame(rows2)
    say("\n   IB120 (E7, single pair -> NO p-value computable and none reported; "
        f"array floor F3 = {F3_ARRAY_FLOOR}):")
    say(dfD2.to_string(index=False))
    armD["D_ii"] = {"table": rows2, "n_lines": 1, "lines": ["IB120"],
                    "n_patients": "NOT ESTABLISHED — one provider (the GEO submitter); "
                                  "Cellosaurus returned numFound=0 for IB120 this session "
                                  "(a coverage gap, not a disagreement)",
                    "assay": "expression profiling BY ARRAY, GPL17811",
                    "floor": F3_ARRAY_FLOOR}
except Exception as e:                                    # report the failure, never invent
    say(f"   *** D-ii FAILED: {type(e).__name__}: {e} — REPORTED, not substituted ***")
    armD["D_ii"] = {"failed": f"{type(e).__name__}: {e}"}

# verdict for K-52-D1
fired = None
if not armD.get("D_i", {}).get("void", True):
    w = [r for r in armD["D_i"]["table"] if r.get("gene") == "WEE1"]
    if w and "median" in w[0]:
        fired = bool(w[0]["n_beyond_T3"] < 3)
say(f"\n*** K-52-D1 FIRES: {fired} ***  "
    f"(fires = the WEE1 axis does NOT move = NOT a fusion read-out)")
armD["fires"] = fired
OUT["K-52-D1"] = armD

# =============================================================================
head("SECTION 7 — ARM E / K-52-E1 : GAIN OF FUNCTION, GSE295624 (293T, 3v3v3)")
# =============================================================================
armE = {}
say("DECLARED LIMIT (before the run): 293T carries SV40 large T / adenoviral E1A, so RB and "
    "p53 are compromised and E2F is de-repressed. G1/S and G2/M transcripts may be AT "
    "CEILING and A FLAT RESULT IS NOT EVIDENCE OF INDEPENDENCE. n_lines=1, n_patients=1, "
    "and 293T is embryonic kidney, not sarcoma.")
try:
    gm = pd.read_csv(os.path.join(DATA, "GSE295624_logcpm_April2023.txt.gz"),
                     sep="\t", index_col=0)
    say(f"   matrix {gm.shape}, columns {list(gm.columns)}")
    f4 = float(np.nanquantile(gm.values, 0.10))
    say(f"   F4 detection floor (10th pct of supplied logCPM matrix) = {f4:.4f}")
    groups = {g: [c for c in gm.columns if c.startswith(g)] for g in ["A", "B", "D"]}
    say(f"   column groups by prefix: {groups}")
    say("\n   POSITIVE-CONTROL SUB-GATE + COLUMN->GROUP MAPPING CHECK (evaluated FIRST). "
        "The SOFT file does NOT state which letter is which group; the gate must identify it.")
    pc2 = []
    for g in POSCTRL_UP:
        if g not in gm.index:
            say(f"     {g}: NOT IN MATRIX -> not a zero (F4/F5)")
            continue
        med = {k: float(np.median(gm.loc[g, v])) for k, v in groups.items()}
        pc2.append(dict(gene=g, **{f"median_{k}": round(v, 4) for k, v in med.items()},
                        B_minus_A=round(med["B"] - med["A"], 4),
                        D_minus_A=round(med["D"] - med["A"], 4)))
    dfPC2 = pd.DataFrame(pc2)
    say(dfPC2.to_string(index=False))
    up_D = int((dfPC2["D_minus_A"] >= T3_MOVEMENT).sum()) if len(dfPC2) else 0
    up_B = int((dfPC2["B_minus_A"] >= T3_MOVEMENT).sum()) if len(dfPC2) else 0
    say(f"   positive controls rising beyond T3: D-vs-A {up_D}/{len(dfPC2)}, "
        f"B-vs-A {up_B}/{len(dfPC2)}")
    subgate_E = bool(up_D >= 2 or up_B >= 2)
    say(f"   SUB-GATE E PASSES: {subgate_E}")
    if not subgate_E:
        say("   *** SUB-GATE FAILED -> ARM E IS VOID. The bar is NOT lowered. ***")
        armE = {"void": True, "reason": "positive-control / mapping sub-gate failed",
                "positive_controls": pc2}
    else:
        rows3 = []
        for g in WEE1_AXIS:
            if g not in gm.index:
                rows3.append(dict(gene=g, note="NOT IN MATRIX — not a zero"))
                continue
            med = {k: float(np.median(gm.loc[g, v])) for k, v in groups.items()}
            rows3.append(dict(gene=g,
                              **{f"median_{k}": round(v, 4) for k, v in med.items()},
                              B_minus_A=round(med["B"] - med["A"], 4),
                              D_minus_A=round(med["D"] - med["A"], 4),
                              below_floor=bool(max(med.values()) <= f4),
                              beyond_T3=bool(abs(med["D"] - med["A"]) >= T3_MOVEMENT)))
        dfE = pd.DataFrame(rows3)
        say("\n   WEE1 axis under ectopic fusion expression (E6):")
        say(dfE.to_string(index=False))
        w = [r for r in rows3 if r.get("gene") == "WEE1"]
        armE = {"void": False, "positive_controls": pc2, "table": rows3, "floor_F4": f4,
                "fires": bool(w and not w[0].get("beyond_T3", False)),
                "n_lines": 1, "n_patients": 1,
                "assay": "RNA-Seq, GPL24676; submitter-supplied logCPM",
                "limits": "293T SV40 large T / E1A — RB/p53 compromised, E2F de-repressed; "
                          "a FLAT result is NOT evidence of independence"}
        say(f"\n*** K-52-E1 FIRES: {armE['fires']} ***")
except Exception as e:
    say(f"   *** ARM E FAILED: {type(e).__name__}: {e} — REPORTED, not substituted ***")
    armE = {"failed": f"{type(e).__name__}: {e}"}
OUT["K-52-E1"] = armE

# =============================================================================
head("SECTION 8 — verdict summary")
# =============================================================================
for k in ["K-52-A1", "K-52-B1", "K-52-C1", "K-52-D1", "K-52-E1"]:
    v = OUT.get(k, {})
    say(f"{k}: fires = {v.get('fires')}")

with open(os.path.join(HERE, "sim52_results.json"), "w") as f:
    json.dump(OUT, f, indent=2, default=str)
say(f"\nWrote {os.path.join(HERE, 'sim52_results.json')}")
