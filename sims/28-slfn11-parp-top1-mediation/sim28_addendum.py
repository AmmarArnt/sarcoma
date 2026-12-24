#!/usr/bin/env python3
"""
Sim 28 ADDENDUM — is TE441T's PARP/TOP1 resistance real, or is it just a
generally resistant cell line?
========================================================================

Night 9 (2026-12-24). RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not
medical advice, not a diagnosis, not a treatment recommendation.

WHY THIS ADDENDUM EXISTS
------------------------
The main run's **K-28-E1 did not fire and its pre-registered prediction was
borne out in 5 of 5 compound-arms**: the one CIC-DUX4 line in GDSC (TE441T,
*SLFN11* 0.275 — effectively null) is LESS PARP/TOP1-sensitive than the Ewing
median for talazoparib, olaparib, niraparib, irinotecan and SN-38.

**That is exactly the result a generally drug-resistant cell line would
produce**, and night 8 invented the per-line general-sensitivity residualisation
for precisely this confound — then this lane went and read a raw ln(IC50)
comparison anyway. Night 8 also recorded that TE441T is the LEAST
NAMPT-inhibitor-sensitive line in its arm. **A line that is the least sensitive
to two unrelated mechanisms is a line to check before it is a finding.**

PRE-REGISTERED CRITERIA FOR THIS ADDENDUM — fixed before it ran
===============================================================
K-28-E2  THE CONFOUND TEST, and it is the one that decides whether K-28-E1's
         direction means anything. TE441T's PARP/TOP1 resistance does NOT
         survive removal of its own general drug sensitivity: after
         residualisation, TE441T's z_resid for the index compounds is NOT
         higher (more resistant) than the Ewing median in a majority of them.
         **If E2 FIRES, K-28-E1's 5/5 is an artefact of a globally resistant
         line and must be reported as such, with the 5/5 retracted as evidence
         for the SLFN11 reading.**

K-28-E3  THE SPECIFICITY TEST. TE441T is resistant to EVERYTHING: its general
         sensitivity sits above the 90th percentile of all screened lines
         (i.e. among the most resistant 10%). If E3 fires, every TE441T-based
         directional claim in this lane — night 7's NAMPT reading, night 8's
         `L-NAD-feed-naprt-cic` tension, and tonight's E1 — inherits the same
         confound and the register must say so in one place.

K-28-E4  IS THE RESISTANCE *SLFN11*-SHAPED? Among all lines, TE441T's residual
         resistance to the index compounds should be predicted by its *SLFN11*
         level if SLFN11 is the mechanism. Concretely: TE441T's percentile rank
         for z_resid within each index compound should be comparable to the
         percentile rank of other *SLFN11*-null lines. E4 fires if TE441T is
         MORE resistant than the median *SLFN11*-null line, i.e. its resistance
         exceeds what its SLFN11 status alone would predict.

POWER, STATED BEFORE THE RUN
----------------------------
**n = 1 CIC-DUX4 line.** No criterion here can produce a result about the D1
branch. What they can do is establish whether the ONE observation this lane
keeps leaning on is interpretable at all. Everything below is a property of
TE441T, not of CIC-DUX4 sarcoma.
"""

import json
import os
import sys
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)
CACHE = os.path.join(os.path.dirname(HERE), "14-ezh2-slfn11-chromatin-axis", "data")

INDEX = ["Talazoparib", "Olaparib", "Niraparib", "Irinotecan", "SN-38"]
ROUND_CELL = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]
add = {"sim": "28-addendum", "date": "2026-12-24", "criteria": {}}


def log(m):
    print(m, flush=True)


models = pd.read_csv(os.path.join(CACHE, "Model.csv"), low_memory=False)
expr = pd.read_csv(os.path.join(
    CACHE, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"), index_col=0)
expr.columns = [c.split(" (")[0] for c in expr.columns]
key = models[["ModelID", "SangerModelID", "OncotreeSubtype",
              "StrippedCellLineName"]].dropna(subset=["SangerModelID"])
key = key.merge(expr["SLFN11"], left_on="ModelID", right_index=True, how="left")

log("=" * 78)
log("Sim 28 ADDENDUM — is TE441T's resistance specific, or global?")
log("=" * 78)

results = {}
for arm, fn in [("GDSC1", "GDSC1_fitted_dose_response_27Oct23.xlsx"),
                ("GDSC2", "GDSC2_fitted_dose_response_27Oct23.xlsx")]:
    df = pd.read_excel(os.path.join(CACHE, fn))
    df.columns = [str(c).strip() for c in df.columns]
    df["DRUG_NAME"] = df["DRUG_NAME"].astype(str).str.strip()
    df = df.merge(key, left_on="SANGER_MODEL_ID", right_on="SangerModelID",
                  how="left")
    df["z_within_drug"] = df.groupby("DRUG_NAME")["LN_IC50"].transform(
        lambda s: (s - s.mean()) / s.std(ddof=0) if s.std(ddof=0) > 0 else s * 0)
    gen = df.groupby("SANGER_MODEL_ID")["z_within_drug"].mean().rename("gen_sens")
    df = df.merge(gen, left_on="SANGER_MODEL_ID", right_index=True, how="left")
    df["z_resid"] = df["z_within_drug"] - df["gen_sens"]
    results[arm] = df

    te = df[df["StrippedCellLineName"] == "TE441T"]
    if te.empty:
        log(f"\n  {arm}: TE441T absent")
        continue
    te_gen = float(te["gen_sens"].iloc[0])
    allgen = df.groupby("SANGER_MODEL_ID")["z_within_drug"].mean()
    pct = float(stats.percentileofscore(allgen.dropna(), te_gen))
    n_cmpds = int(te["DRUG_NAME"].nunique())
    log(f"\n  --- {arm} ---")
    log(f"  TE441T general sensitivity z = {te_gen:+.4f} "
        f"({n_cmpds} compounds screened)")
    log(f"  that is the {pct:.1f}th percentile of {len(allgen.dropna())} lines "
        f"(higher = MORE RESISTANT overall)")
    results[f"{arm}_te_gen"] = te_gen
    results[f"{arm}_te_pct"] = pct
    results[f"{arm}_n_cmpds"] = n_cmpds

# ===================================================== K-28-E3, evaluated first
log("\n" + "=" * 78)
log("K-28-E3  Is TE441T globally resistant?  (evaluated FIRST — it gates E2)")
log("=" * 78)
pcts = [results[f"{a}_te_pct"] for a in ("GDSC1", "GDSC2")
        if f"{a}_te_pct" in results]
e3_fires = any(p >= 90.0 for p in pcts)
for a in ("GDSC1", "GDSC2"):
    if f"{a}_te_pct" in results:
        log(f"  {a}: TE441T general-resistance percentile = "
            f"{results[f'{a}_te_pct']:.1f}")
log(f"  K-28-E3: {'FIRES — TE441T is among the most resistant 10% of lines' if e3_fires else 'does NOT fire — TE441T is not a globally resistant outlier'}")
add["criteria"]["K-28-E3"] = {
    "statement": ("TE441T's general drug sensitivity sits above the 90th "
                  "percentile of all screened lines, i.e. it is globally resistant"),
    "percentiles": {a: round(results[f"{a}_te_pct"], 2) for a in ("GDSC1", "GDSC2")
                    if f"{a}_te_pct" in results},
    "general_sensitivity_z": {a: round(results[f"{a}_te_gen"], 4)
                              for a in ("GDSC1", "GDSC2")
                              if f"{a}_te_gen" in results},
    "outcome": "FIRES" if e3_fires else "does NOT fire",
    "consequence": ("every TE441T-based directional claim in this lane inherits "
                    "the confound and the register must say so in one place"
                    if e3_fires else
                    "TE441T-based directional claims are not confounded by global "
                    "resistance")}

# ============================================================ K-28-E2 the test
log("\n" + "=" * 78)
log("K-28-E2  Does TE441T's PARP/TOP1 resistance SURVIVE residualisation?")
log("=" * 78)
rows, n_resistant, n_tot = {}, 0, 0
for arm in ("GDSC1", "GDSC2"):
    df = results[arm]
    for drug in INDEX:
        d = df[df["DRUG_NAME"] == drug]
        te = d[d["StrippedCellLineName"] == "TE441T"]
        ew = d[d["OncotreeSubtype"] == "Ewing Sarcoma"]["z_resid"].dropna()
        if te.empty or len(ew) < 5:
            continue
        tez = float(te["z_resid"].iloc[0])
        ewm = float(ew.median())
        raw_te = float(te["z_within_drug"].iloc[0])
        raw_ew = float(d[d["OncotreeSubtype"] == "Ewing Sarcoma"]
                       ["z_within_drug"].dropna().median())
        more_resistant = tez > ewm
        n_tot += 1
        n_resistant += int(more_resistant)
        rows[f"{arm}/{drug}"] = {
            "te441t_z_raw": round(raw_te, 4), "ewing_median_z_raw": round(raw_ew, 4),
            "te441t_z_resid": round(tez, 4), "ewing_median_z_resid": round(ewm, 4),
            "te441t_more_resistant_after_residualisation": bool(more_resistant),
            "n_ewing": int(len(ew))}
        log(f"  {arm} {drug:12s} raw z: TE441T {raw_te:+6.3f} vs Ewing median "
            f"{raw_ew:+6.3f}  |  RESIDUALISED: TE441T {tez:+6.3f} vs Ewing median "
            f"{ewm:+6.3f}  -> {'still MORE resistant' if more_resistant else 'NO LONGER more resistant'}")
e2_fires = n_tot > 0 and n_resistant <= n_tot / 2
log(f"\n  TE441T still more resistant after residualisation in "
    f"{n_resistant}/{n_tot} compound-arms")
log(f"  K-28-E2: {'FIRES' if e2_fires else 'does NOT fire'}")
if e2_fires:
    log(f"  *** CONSEQUENCE: K-28-E1's 5/5 is an artefact of a globally resistant")
    log(f"      line. The 5/5 is RETRACTED as evidence for the SLFN11 reading.")
add["criteria"]["K-28-E2"] = {
    "statement": ("TE441T's PARP/TOP1 resistance does NOT survive removal of its "
                  "own general drug sensitivity: residualised z not higher than "
                  "the Ewing median in a majority of index compounds"),
    "rows": rows, "still_resistant": f"{n_resistant}/{n_tot}",
    "outcome": "FIRES" if e2_fires else "does NOT fire",
    "consequence": ("K-28-E1's 5/5 is retracted as evidence for the SLFN11 reading"
                    if e2_fires else
                    "K-28-E1's direction survives the confound night 8 invented "
                    "the residualisation for")}

# ========================================================== K-28-E4 the shape
log("\n" + "=" * 78)
log("K-28-E4  Is the resistance *SLFN11*-SHAPED, or more than SLFN11 predicts?")
log("=" * 78)
e4_rows, n_excess, n_e4 = {}, 0, 0
for arm in ("GDSC1", "GDSC2"):
    df = results[arm]
    for drug in INDEX:
        d = df[df["DRUG_NAME"] == drug].dropna(subset=["z_resid", "SLFN11"])
        te = d[d["StrippedCellLineName"] == "TE441T"]
        null_lines = d[(d["SLFN11"] < 1.0)
                       & (d["StrippedCellLineName"] != "TE441T")]
        if te.empty or len(null_lines) < 20:
            continue
        tez = float(te["z_resid"].iloc[0])
        nullmed = float(null_lines["z_resid"].median())
        excess = tez > nullmed
        n_e4 += 1
        n_excess += int(excess)
        e4_rows[f"{arm}/{drug}"] = {
            "te441t_z_resid": round(tez, 4),
            "slfn11_null_lines_median_z_resid": round(nullmed, 4),
            "n_slfn11_null_comparators": int(len(null_lines)),
            "te441t_more_resistant_than_slfn11_null_median": bool(excess)}
        log(f"  {arm} {drug:12s} TE441T {tez:+6.3f} vs median of "
            f"{len(null_lines):3d} other SLFN11-null lines {nullmed:+6.3f}  -> "
            f"{'MORE resistant than SLFN11 alone predicts' if excess else 'within what SLFN11-null predicts'}")
e4_fires = n_e4 > 0 and n_excess > n_e4 / 2
log(f"\n  TE441T exceeds the SLFN11-null median in {n_excess}/{n_e4} compound-arms")
log(f"  K-28-E4: {'FIRES' if e4_fires else 'does NOT fire'}")
add["criteria"]["K-28-E4"] = {
    "statement": ("TE441T is MORE resistant than the median SLFN11-null line, "
                  "i.e. its resistance exceeds what SLFN11 status alone predicts"),
    "rows": e4_rows, "exceeds": f"{n_excess}/{n_e4}",
    "outcome": "FIRES" if e4_fires else "does NOT fire"}

with open(os.path.join(DATA, "sim28_addendum_verdict.json"), "w") as fh:
    json.dump(add, fh, indent=1)

log("\n" + "=" * 78)
log("ADDENDUM SUMMARY")
log("=" * 78)
for k, v in add["criteria"].items():
    log(f"  {k}: {v['outcome']}")
log("\n  n = 1 CIC-DUX4 line throughout. Every result here is a property of")
log("  TE441T, NOT of CIC-DUX4 sarcoma.")
log("  Research simulation only. Not medical advice, not a diagnosis.")
