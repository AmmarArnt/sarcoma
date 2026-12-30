#!/usr/bin/env python
"""
Sim 52, PRE-REGISTERED EXTENSION F — TP53 MUTATION STATUS vs WEE1-INHIBITOR RESPONSE
====================================================================================
Night 20 (2026-12-30). V3 (Hot Patching) lane. Interpreter: the main checkout's venv.

WHY THIS EXISTS
---------------
Sim 52 arm C (`K-52-C1`) found that of every gene tested, the ONLY one clearing the
pre-declared |rho| >= 0.20 bar against MK-1775 LN_IC50 was `TP53` **mRNA** (-0.2213,
p 3.3e-9). RESULTS.md recorded that as UNINTERPRETABLE as p53 status, because mRNA
abundance is not p53 function and mutant p53 is frequently stabilised and highly
expressed. The orchestrator asked for the mutation-status join as a pre-registered
extension. This file is that pre-registration. Nothing below was written after
looking at the join.

=====================  SECTION 0 — EVERY FREE CHOICE, DECLARED BEFORE THE READ  =====
(ADR-0030: estimator, thresholds, detection floor and pseudocount are declared in the
script, before the run. ADR-0031: the assay is named. ADR-0033: n_lines AND n_patients.)

SCOPE DECLARATION — BINDING ON EVERY SENTENCE THIS SCRIPT PRINTS
  This is a PAN-CANCER statement and nothing else. TP53 status in the index tumour
  class is NOT ESTABLISHED, and this join CANNOT establish it: the CIC-DUX4 branch
  contributes n = 0 lines to the DepMap CRISPR matrix and n = 1 contested line to
  GDSC. Any result here is P3 at best (solid-tumour-with-named-mechanism) and is
  evidence about the BIOMARKER's behaviour across cancer, not about this disease.

E1  CLASSIFIER (three classes, fixed before the read)
      `hotspot`   : OmicsSomaticMutationsMatrixHotspot['TP53 (7157)'] >= 1
      `damaging`  : NOT hotspot AND OmicsSomaticMutationsMatrixDamaging['TP53 (7157)'] >= 1
      `no-call`   : neither
    ** `no-call` IS NOT "WILD-TYPE". ** DepMap's two matrices between them capture
    known oncogenic hotspots and likely loss-of-function (nonsense / frameshift /
    splice) events. A non-hotspot missense that is neither is scored `no-call` here
    even though it may well be functionally null — TP53 is the gene where that
    misclassification is most likely, because much of its mutational burden is
    missense outside the canonical hotspot list. The `no-call` group is therefore
    CONTAMINATED WITH TRUE MUTANTS IN AN UNKNOWN PROPORTION, which biases any
    mutant-vs-not comparison TOWARD THE NULL. Declared, not discovered.

E2  RESPONSE VARIABLE: GDSC2 `LN_IC50` for DRUG_NAME == 'MK-1775'
    (the single-agent WEE1 inhibitor; nominal targets per GDSC's own annotation are
    WEE1,PLK1 — it is MULTI-TARGET, carried from `K-52-B1` unchanged).
    Higher LN_IC50 = more resistant. Cross-checked against GDSC2 'Wee1 Inhibitor'.

E3  LINE JOIN: GDSC `SANGER_MODEL_ID` -> DepMap Model.csv `SangerModelID` -> ModelID.
    Declared as the ONLY join key. No name-matching fallback, because a name-matching
    fallback is exactly how a labelling error enters (ADR-0032).

E4  EFFECT ESTIMATOR: difference of class MEDIANS in LN_IC50 (median mutant-class minus
    median `no-call`), reported alongside a two-sided Mann-Whitney U (rank-based, no
    normality assumption). NO pseudocount applies — LN_IC50 is already a log-scale
    quantity supplied by the provider and is NOT recomputed here.

T1  EFFECT THRESHOLD: |median difference| >= 0.30 natural-log units (~1.35x in IC50).
    Chosen BEFORE the read and justified as follows: with several hundred lines per
    class, p < 0.05 is nearly free, so a p-value alone is NOT the bar. 0.30 is the
    smallest difference this project has previously been willing to call a real
    sensitivity shift anywhere (it is below the ~0.5 log-unit shifts cited in the
    WEE1 literature, so the bar is NOT set so high that a real published-size effect
    would miss it, and NOT so low that noise clears it).
T2  SIGNIFICANCE: two-sided p < 0.05.
T3  ADEQUACY: n >= 30 lines in EACH of the three classes. Below that the class is
    reported as INADEQUATE and no verdict is drawn from it.

F1  DETECTION FLOOR: none applies. Both inputs are provider-supplied final values
    (a binary call and a fitted LN_IC50); there is no abundance measurement here and
    inventing a floor would be a fabricated quantity.

P1  PROVENANCE: OmicsSomaticMutationsMatrixHotspot.csv fetched 2026-12-30T06:06:18Z,
    HTTP 200, 4,210,723 B, sha256 6444ce819a28d4228ff7b748e309611c5830c551620d8d2c7f86052e2675e3d8,
    md5 a5aeb1deef897ead3c955c372148d840 == figshare's own computed_md5 for file 51065750.
    OmicsSomaticMutationsMatrixDamaging.csv is REUSED FROM sims/14/data (fetched
    2026-12-20, NOT re-fetched today); its md5 is re-verified in this run against
    figshare's computed_md5 cb20fdbe1cf3b9b0d8ed4f53e1f399b6 for file 51065747, and
    a MISMATCH IS A HARD FAIL, not a warning.

=====================  SECTION 0b — PRE-REGISTERED KILL CRITERION  ==================

K-52-F1  "TP53 mutation status does not separate WEE1-inhibitor response pan-cancer."
  FIRES (status is NOT a usable biomarker) if NEITHER mutant class clears T1+T2
  against `no-call`.
  DOES NOT FIRE if either mutant class separates by >= 0.30 log units at p < 0.05.

  WHAT EACH OUTCOME DOES TO THE NIGHT'S POSITION — written before the read:
   (a) FIRES  -> the p53-deficiency rationale for WEE1 inhibition fails on the same
       resource on which `K-52-C1` already killed the CCNE1 rationale. BOTH proposed
       biomarkers for this axis are then dead pan-cancer, and my uninterpretable
       TP53-mRNA correlation is NOT rescued by status; it stays uninterpretable and
       gains a likely-artefactual reading.
   (b) DOES NOT FIRE, mutant classes MORE SENSITIVE (negative difference) -> the
       classical p53-deficiency model is supported pan-cancer, my -0.2213 mRNA
       correlation acquires a coherent status-based reading (mutant p53 stabilised
       and high mRNA, and more sensitive), and the axis keeps ONE live biomarker —
       which is a statement about cancer broadly and STILL NOT about this tumour.
   (c) DOES NOT FIRE, mutant classes MORE RESISTANT -> contradicts the classical
       model; report as it comes out, do not reframe.

  ADR-0034 CHECK — is this gate impossible, or too easy?
    NOT IMPOSSIBLE: TP53 is the most-mutated gene in the resource, so all three
      classes will be populated; the adequacy gate T3 is reachable by construction.
    NOT TOO EASY: the bar is an EFFECT SIZE (T1), not a p-value, precisely because
      n in the hundreds makes p < 0.05 nearly automatic. A gate that fired on p
      alone would be the "too easy" failure ADR-0034 names.
    The defect it is written for: `K-52-C1`'s single clearing gene being a quantity
      (mRNA) that does not mean what its NAME suggests (status). This gate reads the
      thing the name promised.
    WOULD THE LANE'S KNOWN INSTANCE HAVE FIRED IT? Yes — had this been run on night
      20's CCNE1 leg instead, CCNE1 has no comparable status call and the gate would
      have reported INADEQUATE rather than silently passing.
"""

import sys, json, hashlib
import pandas as pd
import numpy as np
from scipy.stats import mannwhitneyu

BASE = "/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims"
HOTSPOT = f"{BASE}/52-wee1-g2m-checkpoint-branch-provenance/data/OmicsSomaticMutationsMatrixHotspot.csv"
DAMAGING = f"{BASE}/14-ezh2-slfn11-chromatin-axis/data/OmicsSomaticMutationsMatrixDamaging.csv"
MODEL = f"{BASE}/14-ezh2-slfn11-chromatin-axis/data/Model.csv"
GDSC2 = f"{BASE}/14-ezh2-slfn11-chromatin-axis/data/GDSC2_fitted_dose_response_27Oct23.xlsx"

GENE = "TP53 (7157)"
T1_EFFECT, T2_P, T3_ADEQUATE_N = 0.30, 0.05, 30
EXPECTED_MD5_DAMAGING = "cb20fdbe1cf3b9b0d8ed4f53e1f399b6"

out = {"declared": {"T1_effect_lnIC50": T1_EFFECT, "T2_p": T2_P, "T3_min_n": T3_ADEQUATE_N,
                    "estimator": "median difference + two-sided Mann-Whitney U",
                    "pseudocount": "none; LN_IC50 is provider-supplied and not recomputed",
                    "scope": "PAN-CANCER ONLY; TP53 status in the index tumour class is NOT ESTABLISHED"}}

print("=" * 78)
print("Sim 52 extension F — TP53 mutation STATUS vs MK-1775 response (PAN-CANCER)")
print("=" * 78)

# --- P1 provenance re-verification on the REUSED file (hard fail) -----------------
h = hashlib.md5()
with open(DAMAGING, "rb") as f:
    for chunk in iter(lambda: f.read(1 << 22), b""):
        h.update(chunk)
got = h.hexdigest()
print(f"\n[P1] Damaging matrix md5 {got}  expected {EXPECTED_MD5_DAMAGING}")
if got != EXPECTED_MD5_DAMAGING:
    print("[P1] HARD FAIL — the cached object is not the served object. Stopping.")
    sys.exit(2)
print("[P1] PASS — cached copy IS the served object (figshare computed_md5 match).")
out["provenance_damaging_md5_match"] = True

# --- load --------------------------------------------------------------------------
# Read ONLY the index column and the TP53 column out of each matrix. The damaging
# matrix is 147 MB / 19,098 columns, so a full read is wasteful, not wrong.
_keep = lambda c: (c == GENE) or (c == "") or (c == "Unnamed: 0")
hs = pd.read_csv(HOTSPOT, index_col=0, usecols=_keep)
dm = pd.read_csv(DAMAGING, index_col=0, usecols=_keep)
for nm, df in (("hotspot", hs), ("damaging", dm)):
    if GENE not in df.columns:
        print(f"[E1] HARD FAIL — '{GENE}' not a column of the {nm} matrix. "
              f"Not substituting a different gene. Stopping.")
        sys.exit(3)

print(f"\n[load] hotspot matrix  : {hs.shape[0]} lines")
print(f"[load] damaging matrix : {dm.shape[0]} lines")

model = pd.read_csv(MODEL)
g2 = pd.read_excel(GDSC2)
print(f"[load] Model.csv       : {len(model)} models")
print(f"[load] GDSC2           : {len(g2)} rows")

# --- E1 classifier -----------------------------------------------------------------
hot = set(hs.index[hs[GENE].fillna(0) >= 1])
dam = set(dm.index[dm[GENE].fillna(0) >= 1]) - hot
allm = set(hs.index) | set(dm.index)


def klass(mid):
    if mid in hot:
        return "hotspot"
    if mid in dam:
        return "damaging"
    return "no-call"


print(f"\n[E1] TP53 hotspot lines            : {len(hot)}")
print(f"[E1] TP53 damaging (non-hotspot)   : {len(dam)}")
print(f"[E1] neither ('no-call', NOT wild-type): {len(allm - hot - dam)}")
out["class_counts_resource_wide"] = {"hotspot": len(hot), "damaging": len(dam),
                                     "no-call": len(allm - hot - dam)}

# --- E3 join -------------------------------------------------------------------------
m = model.dropna(subset=["SangerModelID"])[["ModelID", "SangerModelID", "OncotreePrimaryDisease", "PatientID"]]
s2a = dict(zip(m.SangerModelID, m.ModelID))

results = {}
for drug in ["MK-1775", "Wee1 Inhibitor"]:
    d = g2[g2.DRUG_NAME == drug].copy()
    if d.empty:
        print(f"\n[E2] {drug}: NOT PRESENT in GDSC2 — skipped, not imputed")
        continue
    d["ModelID"] = d["SANGER_MODEL_ID"].map(s2a)
    d = d.dropna(subset=["ModelID"])
    d = d.groupby("ModelID", as_index=False)["LN_IC50"].median()   # one value per line
    d["class"] = d.ModelID.map(klass)
    d = d[d.ModelID.isin(allm)]                                      # mutation call must exist
    print(f"\n{'='*78}\n[E2] GDSC2 {drug}: n_both (drug AND mutation call) = {len(d)}")
    npat = m[m.ModelID.isin(d.ModelID)].PatientID.nunique()
    print(f"     n_lines = {len(d)}   n_patients = {npat}   (ADR-0033)")

    base = d[d["class"] == "no-call"]["LN_IC50"]
    row = {"n_lines": int(len(d)), "n_patients": int(npat), "classes": {}}
    for cls in ["hotspot", "damaging", "no-call"]:
        v = d[d["class"] == cls]["LN_IC50"]
        adequate = len(v) >= T3_ADEQUATE_N
        print(f"     {cls:9s} n={len(v):4d} median={v.median():+.4f} "
              f"{'' if adequate else '*** INADEQUATE (T3) ***'}")
        row["classes"][cls] = {"n": int(len(v)), "median": float(v.median()),
                               "adequate": bool(adequate)}
    for cls in ["hotspot", "damaging"]:
        v = d[d["class"] == cls]["LN_IC50"]
        if len(v) < T3_ADEQUATE_N or len(base) < T3_ADEQUATE_N:
            row["classes"][cls]["verdict"] = "INADEQUATE"
            continue
        diff = float(v.median() - base.median())
        u, p = mannwhitneyu(v, base, alternative="two-sided")
        clears = (abs(diff) >= T1_EFFECT) and (p < T2_P)
        print(f"     {cls} vs no-call: median diff {diff:+.4f} ln-units, "
              f"p={p:.4g}  -> {'CLEARS T1+T2' if clears else 'does NOT clear'}")
        row["classes"][cls].update({"diff_vs_nocall": diff, "p": float(p), "clears": bool(clears)})
    results[drug] = row

# --- K-52-F1 verdict ------------------------------------------------------------------
any_clear = any(c.get("clears") for r in results.values() for c in r["classes"].values())
print(f"\n{'='*78}")
print(f"K-52-F1  {'DOES NOT FIRE' if any_clear else 'FIRES'} — "
      f"TP53 mutation status {'DOES' if any_clear else 'does NOT'} separate "
      f"WEE1-inhibitor response at |median diff| >= {T1_EFFECT} ln-units, p < {T2_P}.")
print("SCOPE: pan-cancer. TP53 status in the index tumour class is NOT ESTABLISHED and")
print("this join cannot establish it. `no-call` is NOT wild-type and is contaminated")
print("with true mutants in an unknown proportion, biasing the test toward the null.")
print("=" * 78)

out["results"] = results
out["K-52-F1_fires"] = (not any_clear)
with open(f"{BASE}/52-wee1-g2m-checkpoint-branch-provenance/sim52_tp53_ext_results.json", "w") as f:
    json.dump(out, f, indent=2)
print("\nwrote sim52_tp53_ext_results.json")
