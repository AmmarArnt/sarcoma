#!/usr/bin/env python3
"""
Sim 28 — Does *SLFN11* actually explain the PARP/TOP1 selectivity, line by line?
================================================================================

Night 9 of the nightly research lane (2026-12-24). Lead under test:
`L-RC-PARP-TOP1`, opened on night 8 at confidence 0.70 — *PARP and TOP1
inhibitors, not NAMPT inhibition, are the most round-cell-selective compound
classes in GDSC*, with the claim that this "independently recovers Sim 14's
*SLFN11*-high finding ... with no knowledge of SLFN11 used in the ranking."

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not medical advice, not a
diagnosis, not a testing or treatment recommendation, and NOT a statement about
what any person should receive. The unit of analysis is a disease phenotype, not
a person (SCOPE.md, ADR-0028). No dose appears anywhere in this file.

WHY THIS LANE
-------------
Night 8 asserted a CONVERGENCE between an unbiased 375/286-compound selectivity
ranking and Sim 14's independent finding that Ewing lines are *SLFN11*-high.
**That convergence was inferred, never tested.** Two facts being true at once is
not a mechanism. Night 8's own next-step table named the move verbatim: *"Does
the GDSC ranking agree with SLFN11 status LINE BY LINE rather than as a lineage
summary?"*

The question matters well beyond tidiness, for three reasons:

1. If *SLFN11* does NOT explain the lineage effect, then `L-RC-PARP-TOP1` is a
   lineage observation with no mechanism, and the "two unrelated routes point at
   the same node" framing in the register has to come out.
2. Sim 14 established that the three CIC-DUX4 lines are ***SLFN11*-NULL**
   (0.275 / 0.903 / 0.029 vs an Ewing median of 6.51). If *SLFN11* drives
   response, **the D1 branch — one of the two joint-highest driver posteriors —
   should be PARP/TOP1-RESISTANT.** That is a falsifiable prediction about the
   branch this case may actually be on, and nobody has checked it.
3. `L-V4-FHV1`'s objection is that the classes GDSC calls selective are not the
   ALKYLATORS, which is what this phenotype's clinical course responded to. That
   objection is only as good as the alkylator assay adequacy, which night 4
   showed is absent in GDSC. **Rank and adequacy must be reported together.**

PRE-REGISTERED KILL CRITERIA — fixed before first execution
============================================================
Evaluation order fixed; adequacy gates FIRST (the Sim 14 branch-order rule:
statistical significance must never outrank assay adequacy).

K-28-A0  ADEQUACY, FIRST. The GDSC x DepMap merge must reproduce night 8's
         selectivity deltas for talazoparib (-1.893 GDSC1 / -1.500 GDSC2) and
         olaparib (-1.310 / -1.468) to within 0.02, and Sim 14's round-cell
         *SLFN11* median (6.51 log2(TPM+1)) to within 0.05. If it does not, the
         cohort differs and nothing downstream is comparable to nights 4 or 8.

K-28-B0  METHOD CONTROL, FIRST, and it must pass before C or D is read.
         *SLFN11* expression must predict sensitivity PAN-CANCER for the
         PARP/TOP1 classes — Spearman rho <= -0.15 at p < 0.01 for at least 3 of
         the 5 index compounds. This is the established Pommier result; if it
         does not reproduce here, the method cannot detect the relationship at
         all and **K-28-C1 and K-28-D1 are NOT TESTABLE**, not negative.
         A NEGATIVE-control class is carried alongside: *SLFN11* should NOT
         predict sensitivity to a non-DNA-damaging agent. If it predicts
         everything, the readout is a general-sensitivity artefact.

K-28-C1  THE LINE-BY-LINE TEST, in the round-cell lines only. *SLFN11* does not
         predict sensitivity WITHIN the round-cell subset: no index compound
         reaches rho <= -0.25 at p < 0.05.
         **POWER DISCLOSED IN ADVANCE: n is 21-37 lines. At n = 25, rho = -0.25
         sits near p = 0.23 two-sided — i.e. THIS TEST IS UNDERPOWERED BY
         CONSTRUCTION and a "fires" verdict is substantially a statement about n.
         It is pre-registered anyway, with that reading fixed before the run, so
         it cannot be spun afterwards.** The informative half is K-28-D1.

K-28-D1  THE MEDIATION TEST — the one that actually decides the convergence
         claim. In an OLS of ln(IC50) on round-cell status, adding *SLFN11*
         must absorb part of the lineage coefficient. D1 FIRES if the lineage
         coefficient retains >= 80% of its unadjusted magnitude after *SLFN11*
         is added, for a majority of the index compounds — i.e. *SLFN11*
         explains essentially none of the round-cell selectivity and the
         convergence is a coincidence of two separate true facts.

K-28-E1  THE DRIVER-BRANCH PREDICTION, registered as a direction before the run.
         *SLFN11*-null CIC-DUX4 lines SHOULD be less PARP/TOP1-sensitive than
         *SLFN11*-high Ewing lines if *SLFN11* drives response. E1 FIRES if the
         CIC-DUX4 lines are NOT less sensitive (median ln(IC50) not higher than
         the Ewing median) in a majority of index compounds with data.
         **POWER DISCLOSED IN ADVANCE: at most 1-3 CIC-DUX4 lines carry
         pharmacology in GDSC. THIS IS A DIRECTION, NOT A RESULT, and it is
         recorded as such whichever way it falls.**

K-28-F1  THE ALKYLATOR ADEQUACY RE-CHECK. Night 4 found 97-100% of lines never
         reach IC50 for any GDSC alkylator, and that cyclophosphamide — inert in
         a plate — still returned q = 1.7e-4 with an opposite-signed AUC
         correlation. F1 FIRES if the alkylators STILL fail adequacy (median AUC
         >= 0.95 or >95% of lines above the top dose), in which case `L-V4-FHV1`
         stays STALLED and no alkylator rank from this scan may be quoted.
         **A rank without its adequacy flag is not reportable output.**

WHAT THIS SIM CANNOT DO, STATED IN ADVANCE
------------------------------------------
* Cell lines in plates. Nothing here is clinical activity and nothing here is a
  treatment claim. No drug status is verified in this file.
* **The CD44-high persister bias (PMID 42925917) applies to every DepMap- and
  GDSC-derived statement here**, as it does to every such statement in this repo.
* *SLFN11* transcript is not SLFN11 protein and not SLFN11 function. BH3/SLFN11
  functional profiling was found to carry ~0 EVSI for this phenotype (Sim 10).
* Mediation on observational cross-sectional data is not causal mediation. A
  lineage indicator and an expression level are collinear with a great deal
  else; the test tells you whether *SLFN11* carries the lineage signal, not
  whether it causes the response.
* All but a handful of the round-cell lines are Ewing/EWSR1::ETS — **P1, and
  this case has NO P0 anchor.**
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

ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]
INDEX_COMPOUNDS = ["Talazoparib", "Olaparib", "Niraparib", "Irinotecan", "SN-38"]
NEG_CONTROL = ["Trametinib", "Selumetinib", "PD0325901", "Nutlin-3a (-)"]
ALKYLATORS = ["Cyclophosphamide", "Ifosfamide", "Temozolomide", "Bendamustine",
              "Melphalan", "Carmustine", "Dacarbazine", "Mitomycin-C",
              "Bleomycin", "Cisplatin", "Carboplatin", "Oxaliplatin"]

verdict = {"sim": 28, "date": "2026-12-24", "criteria": {}}


def log(m):
    print(m, flush=True)


def need(p):
    if not os.path.exists(p):
        sys.exit(f"FATAL: required input missing: {p}")
    return p


log("=" * 78)
log("Sim 28 — does *SLFN11* explain the PARP/TOP1 round-cell selectivity?")
log("=" * 78)

models = pd.read_csv(need(os.path.join(CACHE, "Model.csv")), low_memory=False)
expr = pd.read_csv(need(os.path.join(
    CACHE, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")), index_col=0)
expr.columns = [c.split(" (")[0] for c in expr.columns]
mod = models.set_index("ModelID")

key = models[["ModelID", "SangerModelID", "OncotreeSubtype", "OncotreeLineage",
              "StrippedCellLineName"]].dropna(subset=["SangerModelID"])
slfn = expr["SLFN11"].rename("SLFN11")
key = key.merge(slfn, left_on="ModelID", right_index=True, how="left")
rc_lines = key[key["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
slfn_rc_med = float(rc_lines["SLFN11"].dropna().median())
log(f"  round-cell lines in Model.csv: {len(rc_lines)}; with SLFN11: "
    f"{int(rc_lines['SLFN11'].notna().sum())}; median SLFN11 = {slfn_rc_med:.4f} "
    f"(Sim 14: 6.51)")

arms = {}
for arm, fn in [("GDSC1", "GDSC1_fitted_dose_response_27Oct23.xlsx"),
                ("GDSC2", "GDSC2_fitted_dose_response_27Oct23.xlsx")]:
    df = pd.read_excel(need(os.path.join(CACHE, fn)))
    df.columns = [str(c).strip() for c in df.columns]
    df["DRUG_NAME"] = df["DRUG_NAME"].astype(str).str.strip()
    df = df.merge(key, left_on="SANGER_MODEL_ID", right_on="SangerModelID",
                  how="left")
    df["is_rc"] = df["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
    # per-line general drug sensitivity (night 8's residualisation), computed on
    # the full screen and then subtracted from each drug's z
    df["z_within_drug"] = df.groupby("DRUG_NAME")["LN_IC50"].transform(
        lambda s: (s - s.mean()) / s.std(ddof=0) if s.std(ddof=0) > 0 else s * 0)
    gen = df.groupby("SANGER_MODEL_ID")["z_within_drug"].mean().rename("gen_sens")
    df = df.merge(gen, left_on="SANGER_MODEL_ID", right_index=True, how="left")
    df["z_resid"] = df["z_within_drug"] - df["gen_sens"]
    arms[arm] = df
    log(f"  {arm}: {len(df)} rows, {df['DRUG_NAME'].nunique()} compounds, "
        f"round-cell rows {int(df['is_rc'].sum())}")

# ===========================================================================
# K-28-A0 — merge adequacy, FIRST
# ===========================================================================
log("\n" + "=" * 78)
log("K-28-A0  MERGE ADEQUACY (evaluated FIRST) — reproduce nights 4, 8")
log("=" * 78)
EXPECT = {("GDSC1", "Talazoparib"): -1.893, ("GDSC2", "Talazoparib"): -1.500,
          ("GDSC1", "Olaparib"): -1.310, ("GDSC2", "Olaparib"): -1.468}
a0_rows, a0_ok = [], True
for (arm, drug), exp in EXPECT.items():
    d = arms[arm]
    d = d[d["DRUG_NAME"] == drug]
    rc = d[d["is_rc"]]["z_resid"].dropna()
    pan = d[~d["is_rc"]]["z_resid"].dropna()
    if len(rc) < 5 or len(pan) < 50:
        log(f"  {arm} {drug}: insufficient lines (rc={len(rc)}, pan={len(pan)})")
        a0_ok = False
        continue
    delta = float(rc.mean() - pan.mean())
    ok = abs(delta - exp) < 0.02
    a0_ok = a0_ok and ok
    a0_rows.append({"arm": arm, "drug": drug, "delta": round(delta, 4),
                    "night8_value": exp, "n_rc": int(len(rc)),
                    "match": bool(ok)})
    log(f"  {arm} {drug:12s} delta = {delta:+7.4f}  (night 8: {exp:+7.4f})  "
        f"n_rc = {len(rc):3d}  {'MATCH' if ok else 'MISMATCH'}")
slfn_ok = abs(slfn_rc_med - 6.51) < 0.05
log(f"  round-cell SLFN11 median = {slfn_rc_med:.4f} (Sim 14: 6.51)  "
    f"{'MATCH' if slfn_ok else 'MISMATCH'}")
a0_pass = a0_ok and slfn_ok
log(f"\n  K-28-A0: {'PASSES' if a0_pass else 'FAILS'}")
verdict["criteria"]["K-28-A0"] = {
    "statement": ("merge reproduces night 8's talazoparib/olaparib selectivity "
                  "deltas (+/-0.02) and Sim 14's round-cell SLFN11 median (+/-0.05)"),
    "rows": a0_rows, "slfn11_roundcell_median": round(slfn_rc_med, 4),
    "outcome": "PASSES" if a0_pass else "FAILS"}
if not a0_pass:
    log("\n  *** A0 did not pass. Downstream results are reported but are NOT")
    log("      comparable to nights 4/8 and must not be presented as replication.")
    verdict["criteria"]["K-28-A0"]["consequence"] = (
        "downstream results not comparable to nights 4/8")


def rho(df, drug, subset=None, col="z_resid"):
    d = df[df["DRUG_NAME"] == drug].dropna(subset=[col, "SLFN11"])
    if subset == "rc":
        d = d[d["is_rc"]]
    elif subset == "pan":
        d = d[~d["is_rc"]]
    if len(d) < 8:
        return None
    r, p = stats.spearmanr(d["SLFN11"], d[col])
    return {"rho": float(r), "p": float(p), "n": int(len(d))}


# ===========================================================================
# K-28-B0 — method control, FIRST
# ===========================================================================
log("\n" + "=" * 78)
log("K-28-B0  METHOD CONTROL (FIRST) — does *SLFN11* predict PAN-CANCER?")
log("=" * 78)
b0, b0_hits = {}, 0
for arm in arms:
    for drug in INDEX_COMPOUNDS:
        r = rho(arms[arm], drug, subset="pan")
        if r is None:
            log(f"  {arm} {drug:12s} ABSENT or n<8")
            continue
        b0[f"{arm}/{drug}"] = {k: (round(v, 5) if isinstance(v, float) else v)
                               for k, v in r.items()}
        hit = r["rho"] <= -0.15 and r["p"] < 0.01
        b0_hits += int(hit)
        log(f"  {arm} {drug:12s} rho = {r['rho']:+7.4f}  p = {r['p']:.3e}  "
            f"n = {r['n']:4d}   {'HIT' if hit else '-'}")
log("\n  --- negative control (SLFN11 should NOT predict these) ---")
b0_neg = {}
for arm in arms:
    for drug in NEG_CONTROL:
        r = rho(arms[arm], drug, subset="pan")
        if r is None:
            continue
        b0_neg[f"{arm}/{drug}"] = {k: (round(v, 5) if isinstance(v, float) else v)
                                   for k, v in r.items()}
        log(f"  {arm} {drug:14s} rho = {r['rho']:+7.4f}  p = {r['p']:.3e}  "
            f"n = {r['n']:4d}")
neg_hits = sum(1 for v in b0_neg.values()
               if v["rho"] <= -0.15 and v["p"] < 0.01)
b0_pass = b0_hits >= 3
log(f"\n  index-compound hits: {b0_hits} (need >= 3) | negative-control hits: "
    f"{neg_hits}/{len(b0_neg)}")
log(f"  K-28-B0: {'PASSES' if b0_pass else 'FAILS'}  -> C1/D1 are "
    f"{'EVALUABLE' if b0_pass else 'NOT TESTABLE'}")
verdict["criteria"]["K-28-B0"] = {
    "statement": ("SLFN11 predicts pan-cancer sensitivity for >= 3 of the 5 index "
                  "compounds at rho <= -0.15, p < 0.01"),
    "index": b0, "negative_control": b0_neg,
    "index_hits": b0_hits, "negative_control_hits": neg_hits,
    "outcome": "PASSES" if b0_pass else "FAILS",
    "consequence": ("K-28-C1 and K-28-D1 evaluable" if b0_pass
                    else "K-28-C1 and K-28-D1 NOT TESTABLE, not negative")}

# ===========================================================================
# K-28-C1 — line by line WITHIN the round-cell subset
# ===========================================================================
log("\n" + "=" * 78)
log("K-28-C1  LINE-BY-LINE within round-cell lines  (UNDERPOWERED BY DESIGN)")
log("=" * 78)
c1 = {}
if not b0_pass:
    log("  NOT TESTABLE — the method control K-28-B0 failed.")
    verdict["criteria"]["K-28-C1"] = {
        "statement": ("SLFN11 does not predict sensitivity WITHIN round-cell lines: "
                      "no index compound reaches rho <= -0.25 at p < 0.05"),
        "outcome": "NOT TESTABLE (K-28-B0 failed)"}
else:
    hits = 0
    for arm in arms:
        for drug in INDEX_COMPOUNDS:
            r = rho(arms[arm], drug, subset="rc")
            if r is None:
                log(f"  {arm} {drug:12s} n < 8 — not evaluable")
                continue
            c1[f"{arm}/{drug}"] = {k: (round(v, 5) if isinstance(v, float) else v)
                                   for k, v in r.items()}
            hit = r["rho"] <= -0.25 and r["p"] < 0.05
            hits += int(hit)
            log(f"  {arm} {drug:12s} rho = {r['rho']:+7.4f}  p = {r['p']:.4f}  "
                f"n = {r['n']:3d}   {'HIT' if hit else '-'}")
    c1_fires = hits == 0
    # the power statement, computed rather than asserted
    ns = [v["n"] for v in c1.values()]
    nmed = int(np.median(ns)) if ns else 0
    p_at_cut = (float(2 * (1 - stats.t.cdf(
        abs(-0.25) * np.sqrt((nmed - 2) / (1 - 0.25 ** 2)), nmed - 2)))
        if nmed > 3 else float("nan"))
    log(f"\n  hits: {hits}; median n = {nmed}; at n = {nmed}, rho = -0.25 "
        f"corresponds to p ~ {p_at_cut:.3f} two-sided")
    log(f"  K-28-C1: {'FIRES' if c1_fires else 'does NOT fire'}")
    log(f"  *** POWER: the criterion's own thresholds are mutually near-infeasible")
    log(f"      at this n. A 'FIRES' verdict here is substantially a statement")
    log(f"      about sample size, and that reading was fixed BEFORE the run.")
    verdict["criteria"]["K-28-C1"] = {
        "statement": ("SLFN11 does not predict sensitivity WITHIN round-cell lines: "
                      "no index compound reaches rho <= -0.25 at p < 0.05"),
        "per_arm_drug": c1, "hits": hits, "median_n": nmed,
        "p_implied_by_rho_cut_at_median_n": (None if p_at_cut != p_at_cut
                                             else round(p_at_cut, 4)),
        "outcome": "FIRES" if c1_fires else "does NOT fire",
        "power_disclosure": ("underpowered by construction; a FIRES verdict is "
                             "substantially a statement about n, declared before "
                             "the run")}

# ===========================================================================
# K-28-D1 — the mediation test, the one that decides the convergence claim
# ===========================================================================
log("\n" + "=" * 78)
log("K-28-D1  MEDIATION — does *SLFN11* absorb the round-cell lineage effect?")
log("=" * 78)
d1 = {}
if not b0_pass:
    log("  NOT TESTABLE — the method control K-28-B0 failed.")
    verdict["criteria"]["K-28-D1"] = {"outcome": "NOT TESTABLE (K-28-B0 failed)"}
else:
    retained = []
    for arm in arms:
        for drug in INDEX_COMPOUNDS:
            d = arms[arm]
            d = d[d["DRUG_NAME"] == drug].dropna(subset=["LN_IC50", "SLFN11"])
            if d["is_rc"].sum() < 5 or len(d) < 50:
                continue
            y = d["LN_IC50"].to_numpy(float)
            rc = d["is_rc"].to_numpy(float)
            s = d["SLFN11"].to_numpy(float)
            X1 = np.column_stack([np.ones_like(rc), rc])
            b1 = np.linalg.lstsq(X1, y, rcond=None)[0]
            X2 = np.column_stack([np.ones_like(rc), rc, s])
            b2 = np.linalg.lstsq(X2, y, rcond=None)[0]
            # standard error of the adjusted lineage coefficient
            resid = y - X2 @ b2
            dof = len(y) - X2.shape[1]
            sigma2 = float(resid @ resid) / dof
            cov = sigma2 * np.linalg.pinv(X2.T @ X2)
            se = float(np.sqrt(cov[1, 1]))
            tstat = b2[1] / se if se > 0 else float("nan")
            p_adj = float(2 * (1 - stats.t.cdf(abs(tstat), dof)))
            frac = abs(b2[1]) / abs(b1[1]) if abs(b1[1]) > 1e-9 else float("nan")
            retained.append(frac)
            d1[f"{arm}/{drug}"] = {
                "lineage_coef_unadjusted": round(float(b1[1]), 4),
                "lineage_coef_adjusted_for_SLFN11": round(float(b2[1]), 4),
                "slfn11_coef": round(float(b2[2]), 4),
                "fraction_retained": round(float(frac), 4),
                "p_adjusted_lineage": round(p_adj, 6),
                "n": int(len(d)), "n_rc": int(d["is_rc"].sum())}
            log(f"  {arm} {drug:12s} lineage {b1[1]:+7.4f} -> {b2[1]:+7.4f} "
                f"({frac*100:5.1f}% retained)  SLFN11 coef {b2[2]:+7.4f}  "
                f"p(adj lineage) = {p_adj:.3e}  n = {len(d)}")
    n_high = sum(1 for f in retained if f >= 0.80)
    d1_fires = len(retained) > 0 and n_high > len(retained) / 2
    log(f"\n  lineage coefficient retains >= 80% of its magnitude in "
        f"{n_high}/{len(retained)} compound-arms")
    log(f"  median fraction retained = "
        f"{(np.median(retained) if retained else float('nan')):.4f}")
    log(f"  K-28-D1: {'FIRES' if d1_fires else 'does NOT fire'}")
    verdict["criteria"]["K-28-D1"] = {
        "statement": ("the lineage coefficient retains >= 80% of its unadjusted "
                      "magnitude after SLFN11 is added, in a majority of "
                      "compound-arms, i.e. SLFN11 explains essentially none of the "
                      "round-cell selectivity"),
        "per_arm_drug": d1,
        "n_retaining_80pct": f"{n_high}/{len(retained)}",
        "median_fraction_retained": (round(float(np.median(retained)), 4)
                                     if retained else None),
        "outcome": "FIRES" if d1_fires else "does NOT fire",
        "caveat": ("observational cross-sectional mediation is not causal "
                   "mediation; this says whether SLFN11 CARRIES the lineage "
                   "signal, not whether it causes the response")}

# ===========================================================================
# K-28-E1 — the driver-branch prediction
# ===========================================================================
log("\n" + "=" * 78)
log("K-28-E1  DRIVER BRANCH — are *SLFN11*-null CIC-DUX4 lines LESS sensitive?")
log("         (direction registered before the run; n <= 3, A DIRECTION NOT A RESULT)")
log("=" * 78)
e1 = {}
cic_names = sorted(set(key[key["OncotreeSubtype"] == "CIC-DUX4 Sarcoma"]
                       ["StrippedCellLineName"].dropna()))
log(f"  CIC-DUX4 lines in Model.csv: {cic_names}")
log(f"  their SLFN11: " + ", ".join(
    f"{r.StrippedCellLineName} {r.SLFN11:.3f}"
    for r in key[key['OncotreeSubtype'] == 'CIC-DUX4 Sarcoma'].itertuples()
    if r.SLFN11 == r.SLFN11))
e1_not_less = 0
e1_total = 0
for arm in arms:
    d0 = arms[arm]
    for drug in INDEX_COMPOUNDS:
        d = d0[d0["DRUG_NAME"] == drug]
        cic = d[d["OncotreeSubtype"] == "CIC-DUX4 Sarcoma"]["LN_IC50"].dropna()
        ew = d[d["OncotreeSubtype"] == "Ewing Sarcoma"]["LN_IC50"].dropna()
        if len(cic) == 0 or len(ew) < 5:
            continue
        e1_total += 1
        cm, em = float(cic.median()), float(ew.median())
        less_sensitive = cm > em  # higher ln(IC50) = less sensitive
        e1_not_less += int(not less_sensitive)
        e1[f"{arm}/{drug}"] = {"cic_median_lnIC50": round(cm, 4),
                               "ewing_median_lnIC50": round(em, 4),
                               "n_cic": int(len(cic)), "n_ewing": int(len(ew)),
                               "cic_less_sensitive_as_predicted": bool(less_sensitive)}
        log(f"  {arm} {drug:12s} CIC-DUX4 median ln(IC50) {cm:+7.3f} (n={len(cic)}) "
            f"vs Ewing {em:+7.3f} (n={len(ew)})  -> CIC "
            f"{'LESS sensitive (as predicted)' if less_sensitive else 'NOT less sensitive'}")
e1_fires = e1_total > 0 and e1_not_less > e1_total / 2
log(f"\n  CIC-DUX4 NOT less sensitive in {e1_not_less}/{e1_total} compound-arms")
log(f"  K-28-E1: {'FIRES' if e1_fires else 'does NOT fire'}")
log(f"  *** POWER: n_CIC <= 3 everywhere. This is a DIRECTION, not a result, and")
log(f"      that reading was fixed before the run whichever way it fell.")
verdict["criteria"]["K-28-E1"] = {
    "statement": ("SLFN11-null CIC-DUX4 lines are NOT less PARP/TOP1-sensitive "
                  "than SLFN11-high Ewing lines, in a majority of index compounds"),
    "prediction_registered_before_run": ("if SLFN11 drives response, CIC-DUX4 "
                                         "should be LESS sensitive"),
    "per_arm_drug": e1, "cic_lines": cic_names,
    "not_less_sensitive": f"{e1_not_less}/{e1_total}",
    "outcome": "FIRES" if e1_fires else "does NOT fire",
    "power_disclosure": "n_CIC <= 3; a direction, not a result"}

# ===========================================================================
# K-28-F1 — alkylator adequacy re-check
# ===========================================================================
log("\n" + "=" * 78)
log("K-28-F1  ALKYLATOR ADEQUACY — may any alkylator rank be quoted at all?")
log("=" * 78)
f1 = {}
inadequate = 0
evaluated = 0
for arm in arms:
    d0 = arms[arm]
    present = [c for c in ALKYLATORS if (d0["DRUG_NAME"] == c).any()]
    log(f"\n  --- {arm}: alkylator/crosslinker compounds present: {present}")
    for drug in present:
        d = d0[d0["DRUG_NAME"] == drug]
        auc = d["AUC"].dropna() if "AUC" in d.columns else pd.Series(dtype=float)
        if auc.empty:
            continue
        evaluated += 1
        med_auc = float(auc.median())
        frac_high = float((auc >= 0.95).mean())
        bad = med_auc >= 0.95 or frac_high > 0.95
        inadequate += int(bad)
        rc = d[d["is_rc"]]["z_resid"].dropna()
        pan = d[~d["is_rc"]]["z_resid"].dropna()
        delta = (float(rc.mean() - pan.mean())
                 if len(rc) >= 5 and len(pan) >= 50 else float("nan"))
        f1[f"{arm}/{drug}"] = {"median_AUC": round(med_auc, 4),
                               "frac_AUC_ge_0.95": round(frac_high, 4),
                               "selectivity_delta": (None if delta != delta
                                                     else round(delta, 4)),
                               "adequate": bool(not bad), "n": int(len(auc))}
        log(f"    {drug:18s} median AUC {med_auc:.4f}  frac>=0.95 {frac_high:.3f}  "
            f"selectivity delta "
            f"{('nan' if delta != delta else f'{delta:+.4f}')}  "
            f"{'INADEQUATE — rank NOT quotable' if bad else 'adequate'}")
f1_fires = evaluated > 0 and inadequate >= evaluated / 2
log(f"\n  inadequate assays: {inadequate}/{evaluated}")
log(f"  K-28-F1: {'FIRES' if f1_fires else 'does NOT fire'}")
verdict["criteria"]["K-28-F1"] = {
    "statement": ("alkylators still fail adequacy in GDSC (median AUC >= 0.95 or "
                  ">95% of lines above top dose) in a majority of compounds"),
    "per_arm_drug": f1, "inadequate": f"{inadequate}/{evaluated}",
    "outcome": "FIRES" if f1_fires else "does NOT fire",
    "consequence": ("L-V4-FHV1 stays STALLED; no alkylator rank from this scan "
                    "may be quoted" if f1_fires else
                    "alkylator dynamic range exists — L-V4-FHV1 may be re-opened")}

with open(os.path.join(DATA, "sim28_verdict.json"), "w") as fh:
    json.dump(verdict, fh, indent=1)

log("\n" + "=" * 78)
log("SUMMARY OF PRE-REGISTERED CRITERIA")
log("=" * 78)
for k, v in verdict["criteria"].items():
    log(f"  {k}: {v['outcome']}")
log("\n  wrote data/sim28_verdict.json")
log("  Research simulation only. Not medical advice, not a diagnosis.")
