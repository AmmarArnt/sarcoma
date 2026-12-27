"""
V2 (Compiler Protection) — GDSC2 FEASIBILITY INVENTORY, night 16, 2026-12-27.

PURPOSE: establish ONLY whether the agents a V2 forward hypothesis would need are
screened in GDSC2 at all, and in how many models. This is a PROVENANCE inventory,
NOT a result.

DECLARED BEFORE ANY VALUE IS READ (ADR-0030):
  * ESTIMATOR: none. No aggregation, no contrast, no fold change, no pseudocount.
    This script computes NO effect size of any kind and reports NO LN_IC50, AUC or
    Z_SCORE value. If a later night wants one it must declare its own estimator.
  * THRESHOLDS: none. The only operation is exact/substring name matching against the
    pre-declared keyword list below, which is fixed in this docstring before reading.
  * COHORT RULE: none applied. No Ewing / CIC-DUX4 cohort is defined here, precisely
    because GDSC's TCGA_DESC labels A673 (a canonical Ewing line) UNCLASSIFIED and is
    therefore not a usable cohort field (coordinator, night 16).
  * DETECTION FLOOR: not applicable - no dose-response value is read.
  * ADEQUACY GATE (evaluated FIRST, before anything is reported): the file must load and
    expose the columns DRUG_NAME, PATHWAY_NAME, SANGER_MODEL_ID. If any is absent the
    inventory is reported as BLOCKED and nothing else is printed.
  * ASSAY NAMED (ADR-0031): GDSC2 fitted dose response, bulk release 8.5,
    GDSC2_fitted_dose_response_27Oct23.xlsx. n reported per drug is
    "models screened against that drug IN GDSC2", and is NOT joined to any other assay.

PRE-DECLARED KEYWORD LIST (fixed before reading the file):
  backbone        : doxorubicin, etoposide, ifosfamide, cyclophosphamide, vincristine
  ferroptosis     : rsl3, ml162, ml210, erastin, ferrostatin, liproxstatin, fin56
  redox/ROS       : buthionine, bso, elesclomol, auranofin, napabucasin, menadione
  nad_axis        : fk866, daporinad, apo866, nampt
  parp            : olaparib, talazoparib, niraparib, rucaparib, veliparib

Input is read-only from another lane's cache; this script writes nothing to sims/.
"""
import sys, pandas as pd

PATH = "sims/41-cdk-axis-branch-split/data/GDSC2_fitted_dose_response_27Oct23.xlsx"
KEYWORDS = {
    "backbone":    ["doxorubicin","etoposide","ifosfamide","cyclophosphamide","vincristine"],
    "ferroptosis": ["rsl3","ml162","ml210","erastin","ferrostatin","liproxstatin","fin56"],
    "redox_ros":   ["buthionine","bso","elesclomol","auranofin","napabucasin","menadione"],
    "nad_axis":    ["fk866","daporinad","apo866","nampt"],
    "parp":        ["olaparib","talazoparib","niraparib","rucaparib","veliparib"],
}

df = pd.read_excel(PATH)
need = ["DRUG_NAME","PATHWAY_NAME","SANGER_MODEL_ID"]
missing = [c for c in need if c not in df.columns]
if missing:
    print("ADEQUACY GATE FAILED -> BLOCKED. Missing columns:", missing); sys.exit(0)
print("ADEQUACY GATE PASSED. rows=%d  unique_drugs=%d  unique_models=%d"
      % (len(df), df.DRUG_NAME.nunique(), df.SANGER_MODEL_ID.nunique()))

names = sorted(df.DRUG_NAME.dropna().unique())
low = {n: n.lower() for n in names}
for cls, kws in KEYWORDS.items():
    print("\n=== %s ===" % cls)
    for kw in kws:
        hits = [n for n in names if kw in low[n]]
        if not hits:
            print("  ABSENT  %-16s" % kw); continue
        for h in hits:
            sub = df[df.DRUG_NAME == h]
            print("  PRESENT %-16s -> %-22s n_models_in_GDSC2=%d  pathway=%s"
                  % (kw, h, sub.SANGER_MODEL_ID.nunique(),
                     "; ".join(sorted(sub.PATHWAY_NAME.dropna().unique()))))

print("\n=== PATHWAY_NAME classes present (count of drugs each) ===")
print(df.groupby("PATHWAY_NAME").DRUG_NAME.nunique().sort_values(ascending=False).to_string())
