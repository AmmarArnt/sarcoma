#!/usr/bin/env python3
"""
Sim 35 — L-V4-FHV1 on an INDEPENDENT SOURCE, and FH-N10.1's falsifier in an independent resource
=================================================================================================
Night 12 (2026-12-25). Research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a treatment or testing recommendation.

WHY THIS RUNS
-------------
`L-V4-FHV1` arm (a) — "*SLFN11* predicts sensitivity to directly-acting alkylators" — stands at 0.80
after two nights, and BOTH nights used **CellMiner / NCI-60**. That resource is the Pommier
laboratory's own, and this repository's entire *SLFN11* spine descends from that laboratory, so
nights 10 and 11 are **NOT independent on source**. Changing the source has been the named priority
for three nights and has not been done. It is the single thing standing between arm (a) and a second
genuine night.

It also carries a hard bound that no better statistic can touch: **NCI-60 contains no sarcoma line of
any kind.**

WHAT CHANGES HERE (the independence claim, stated before the run)
-----------------------------------------------------------------
  * Drug response : **GDSC release 8.5 (Sanger / Wellcome + MGH)**  vs  NCI-60 (NCI DTP).
                    Different institution, different assay protocol, different panel.
  * Expression    : **DepMap Public 24Q4 (Broad)**  vs  CellMiner RNA-seq composite (NCI).
  * Panel         : ~900 lines **including 69 sarcoma-lineage lines with a Sanger model ID**
                    vs 60 lines with **no sarcoma line at all**.
  * Method        : identical in spirit (gene-drug rank correlation), deliberately, so that a
                    difference in result is a difference in SOURCE and not in statistic.

What does NOT change, and is therefore not fixed by this run: both are **cell-line monolayer
viability screens**, and neither can activate ifosfamide or cyclophosphamide. **Arm (c) —
ifosfamide — stays stalled whatever this returns.** That stall is not a search failure.

============================ DECLARED FREE CHOICES (ADR-0030) ============================
Every number this script prints that a later night may be asked to reproduce is produced by the
following choices, declared HERE, BEFORE the computation.

 1. ESTIMATORS, by name.
    a) `z_within_drug` = per-`DRUG_ID` z-score of `LN_IC50` across every line screened on that
       DRUG_ID. Centre = **mean**, scale = **standard deviation with ddof=0**.
    b) SIGN CONVENTION: `sensitivity = -z_within_drug`, so that a POSITIVE Spearman rho means
       "*SLFN11*-high lines are MORE sensitive" — the same sign convention nights 10-11 used on
       CellMiner. Stated because getting it backwards would invert every verdict below.
    c) `gen_sens(line)` = aggregation of that line's `z_within_drug` over every DRUG_ID it was
       screened against. **Computed BOTH ways, `mean` AND `median`, and both reported.** This exact
       choice moved a conclusion on nights 8-10 (ADR-0030 / `L-RC-SELECTIVITY-ESTIMATOR`), so it is
       never taken silently in this lane again.
    d) `sens_resid` = `-(z_within_drug - gen_sens)` — night 11's residualisation move, replicated
       on the new source.
    e) CONTRAST STATISTIC: **Spearman rank correlation** (scipy.stats.spearmanr) between
       *SLFN11* log2(TPM+1) and sensitivity, per DRUG_ID, over the lines carrying both values.
    f) CLASS SUMMARY: **median of the per-compound rho** within a declared class. (Median, to match
       the class-median convention nights 10-11 used on CellMiner. The mean is also printed.)
    g) NO pseudocount is used anywhere in this script: there is no ratio and no log of a count.
       Stated explicitly because of the night-11 pseudocount clarification.

 2. THRESHOLDS, each with the anchor it was calibrated against.
    a) ADEQUACY, per compound: `frac_above_max` = fraction of screened lines whose `LN_IC50`
       exceeds `ln(MAX_CONC)`. **A compound is ADEQUATE iff `frac_above_max` < 0.50.**
       ANCHOR: night 4 recorded 97-100% of lines above top dose for the regimen alkylators in
       GDSC, and night 9 recorded cyclophosphamide at 97.4%. 0.50 is therefore a deliberately
       LOOSE bar set far below the observed failure mode. **The exact fraction is printed for
       every compound**, so the bar cannot hide anything.
    b) SIGNIFICANCE: p < 0.05, two-sided, **uncorrected**. NO multiple-testing correction is
       applied across compounds, and none was pre-registered — the same disclosure nights 10-11
       carried. Where a leg's n makes p < 0.05 unreachable, the script PRINTS the attainable floor
       and refuses a strong verdict (the night-11 ADD-1 lesson).
    c) MINIMUM n per compound-correlation: **>= 15 lines**. Anchor: at n = 15, rho = 0.52 is needed
       for p < 0.05, so anything below this cannot distinguish a real moderate effect from noise.

 3. ASSAY DETECTION FLOOR.
    DepMap `OmicsExpressionProteinCodingGenesTPMLogp1` is log2(TPM+1); the floor is **0.0**.
    **Lines with *SLFN11* = 0.0 are KEPT.** They are the informative low end of the predictor and
    dropping them would bias every correlation upward. The count of floor lines is printed.

=============================== PRE-REGISTERED KILL CRITERIA ===============================
Stated before the run, designed so the lead can fail.

 K-35-A0  GATE, EVALUATED FIRST. The TOP1 class — *SLFN11*'s established class — must show a
          positive class median rho with at least 3 of its compounds at p < 0.05.
          IF IT FAILS, the whole run is **NOT TESTABLE** and NO statement is made about any
          alkylator. (The Sim 14 lesson: establish the pipeline works before reading the index.)

 K-35-B1  INDEX CRITERION. The crosslinker classes (ALK_BIFUNC + PLATINUM, pooled) show a class
          median rho **at or below the negative-control band**.
          FIRES  => arm (a) does NOT replicate on an independent source, and the lead must be
                    written as SOURCE-DEPENDENT.

 K-35-B2  REVERSAL. The crosslinker class median rho is **negative** (*SLFN11*-high is more
          RESISTANT).
          FIRES  => GDSC actively CONTRADICTS CellMiner, which is a stronger result than B1 and
                    would require the lead to be re-written rather than down-rated.

 K-35-C1  FH-N10.1's FALSIFIER, IN AN INDEPENDENT RESOURCE — exactly what night 10 asked for and
          night 11 could only attempt inside CellMiner (where it decided nothing, by 0.0037).
          Monofunctional methylators (temozolomide, dacarbazine) show a class median rho **>= the
          crosslinker class median**.
          FIRES  => the crosslinking-vs-methylation partition does not hold on this source, and
                    FH-N10.1 should be written down rather than up.

 K-35-D1  THE SARCOMA LEG — the one that addresses NCI-60's hard bound. Restricted to
          sarcoma-lineage lines, the TOP1 and crosslinker classes lose their direction.
          DECLARED IN ADVANCE: n here is small and **p < 0.05 may be unreachable**. The script
          prints the attainable exact floor; where a strong verdict is unreachable, it reports
          DIRECTION AND MAGNITUDE ONLY and says so.

 K-35-E1  ESTIMATOR ROBUSTNESS. If the B1 / C1 verdicts differ between the `mean` and `median`
          general-sensitivity estimators, that difference is itself the finding and is reported as
          one (ADR-0030).

 K-35-F1  PRODRUG SANITY CHECK, ONE-DIRECTIONAL BY CONSTRUCTION. Cyclophosphamide cannot be
          activated in a plate and must read NULL. If it instead shows a strong positive rho
          (>= the crosslinker median), the pipeline is suspect. This can only ever cast doubt on
          the run; it can never support the lead, and it is written that way on purpose.

DEFECTS FOUND IN THE FIRST EXECUTION AND FIXED HERE (logic only - NO declared threshold moved)
--------------------------------------------------------------------------------------------
The first run of this script produced TWO FALSE verdicts and they are recorded rather than quietly
corrected, because a false "does NOT fire" is the most dangerous output this lane can emit.

 D1. **An EMPTY class returned `fires = False`, which printed as "does NOT fire - replicates on an
     independent source".** In GDSC2 the crosslinker class is empty after the adequacy filter
     (mitomycin-C is absent from GDSC2; the platinums sit at 0.76-0.85 above max concentration), so
     the class median was NaN and `NaN <= band` is False in Python. **An empty class cannot support
     any verdict.** Fixed: a class with zero evaluable compounds now returns `NOT EVALUABLE`.
 D2. **A Python truthiness bug**: `(x or 1.0) < ALPHA` where `x` was an attainable p-floor of
     **0.0** evaluated `0.0 or 1.0` to 1.0, so a leg whose strong verdict WAS reachable reported
     `strong_verdict_reachable: false`. Fixed with an explicit None test.
 D3. The sarcoma leg and the class summaries were computed only for arms whose gate passed, so
     GDSC1's mitomycin-C numbers were never reported. Fixed: they are computed for every arm and
     printed **under an explicit gate caveat** where the gate failed.

 THRESHOLD DISCLOSURE, reported as declared and NOT re-cut (the night-11 ADD-1 precedent)
 ----------------------------------------------------------------------------------------
 **K-35-A0's "at least 3 compounds at p < 0.05" is UNREACHABLE in GDSC1 BY CONSTRUCTION**: that arm
 has only **2** TOP1 compounds that clear the adequacy and minimum-n filters (two SN-38 entries), so
 no biology could have satisfied the bar there. The bar is **left exactly as declared and GDSC1 is
 reported as NOT TESTABLE under it.** The script now also prints `n_adequate_class_compounds` and
 `bar_attainable` so the NATURE of the failure is visible, and GDSC1's numbers are printed under
 that caveat rather than suppressed or rescued.

 A SECOND DISCLOSURE, of the ADD-2 kind: this script's adequacy bar is a **max-concentration bar**
 (`frac(LN_IC50 > ln(MAX_CONC)) < 0.50`), and under it **cisplatin is INADEQUATE** (0.68-0.76).
 Night 9 called cisplatin adequate using an **AUC-based** framing. **Both are true of the same
 data**, they are different bars, and neither is re-cut here. Inadequate compounds are therefore
 **printed with their values and excluded from every class summary** - reported, not counted.

WHAT THIS SCRIPT CANNOT DO
--------------------------
It cannot answer ifosfamide (no hepatic metabolism in a plate). It cannot speak about any person,
any regimen, or any treatment decision. It measures a gene-drug rank association in cell lines.
"""

from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from itertools import combinations
from math import comb

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"
OUT = HERE

MIN_N = 15
ADEQ_BAR = 0.50
ALPHA = 0.05
GENE = "SLFN11"

# ---- declared compound classes (DRUG_ID -> class), fixed before the run -------------------
CLASSES: dict[str, list[int]] = {
    "TOP1":          [1003, 1088, 1490, 1494, 1808, 1843],   # positive control
    "ALK_BIFUNC":    [136],                                   # mitomycin-C, interstrand crosslinker
    "PLATINUM":      [1005, 1496, 1089, 1806],                # cisplatin x2, oxaliplatin x2
    "ALK_MONOFUNC":  [1375, 1815],                            # temozolomide, dacarbazine
    "ALK_PRODRUG":   [1512],                                   # cyclophosphamide - must read NULL
    "TOP2":          [133, 134, 1386, 1511, 1809, 1810],
    "NEG_TUBULIN":   [11, 140, 1004, 1007, 1080, 1819, 2048],
    "NEG_HDAC":      [88, 272, 274, 437, 438, 1012, 1593, 1817],
}
CROSSLINKER = ["ALK_BIFUNC", "PLATINUM"]
NEGATIVE = ["NEG_TUBULIN", "NEG_HDAC"]


def log(msg: str = "") -> None:
    print(msg, flush=True)


def exact_mw_floor(n1: int, n2: int) -> float:
    """Smallest attainable two-sided Mann-Whitney p at these group sizes (for honesty about
    unreachable thresholds; not used as a test here, printed where a leg is small)."""
    if n1 < 1 or n2 < 1:
        return 1.0
    return min(1.0, 2.0 / comb(n1 + n2, n1))


def spearman_p_floor(n: int) -> float:
    """p of a perfect rank correlation at this n - the attainable floor for a Spearman leg."""
    if n < 3:
        return 1.0
    return float(stats.spearmanr(np.arange(n), np.arange(n)).pvalue)


# =============================== LOAD =====================================================
log("=" * 92)
log("Sim 35 - L-V4-FHV1 on an independent source (GDSC 8.5 x DepMap 24Q4)")
log("Research simulation only. Not medical advice, not a treatment or testing recommendation.")
log("=" * 92)

for f in ["Model.csv", "OmicsExpressionProteinCodingGenesTPMLogp1.csv",
          "GDSC1_fitted_dose_response_27Oct23.xlsx", "GDSC2_fitted_dose_response_27Oct23.xlsx",
          "screened_compounds_rel_8.5.csv"]:
    if not (DATA / f).exists():
        log(f"FATAL: missing input {DATA/f}. Reporting the failure rather than proceeding.")
        sys.exit(3)

model = pd.read_csv(DATA / "Model.csv", low_memory=False)
log(f"\nModel.csv: {len(model)} models; {model['SangerModelID'].notna().sum()} with a Sanger model ID")

# SLFN11 expression column
hdr = pd.read_csv(DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv", nrows=0)
col = [c for c in hdr.columns if c.split(" ")[0] == GENE]
if not col:
    log(f"FATAL: {GENE} not found in the DepMap expression matrix.")
    sys.exit(3)
expr = pd.read_csv(DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv",
                   usecols=[hdr.columns[0], col[0]])
expr.columns = ["ModelID", "SLFN11"]
log(f"DepMap expression: {len(expr)} models carry a {GENE} value (column '{col[0]}')")
log(f"  {GENE} at the 0.0 detection floor: {(expr['SLFN11'] == 0).sum()} models - KEPT, as declared")

xref = model[["ModelID", "SangerModelID", "OncotreeLineage", "OncotreePrimaryDisease"]].merge(
    expr, on="ModelID", how="inner")
xref = xref[xref["SangerModelID"].notna()]
log(f"Models with BOTH a Sanger ID and a {GENE} value: {len(xref)}")

sarcoma_ids = set(xref.loc[
    xref["OncotreeLineage"].astype(str).str.contains("Soft Tissue|Bone", case=False, na=False),
    "SangerModelID"])
log(f"  of which sarcoma-lineage (Soft Tissue | Bone): {len(sarcoma_ids)}"
    f"  <-- NCI-60 has ZERO of these")
rc = xref[xref["OncotreePrimaryDisease"].astype(str).str.contains("Ewing|CIC-DUX4", na=False)]
log(f"  round-cell among them: {len(rc)} "
    f"({(rc['OncotreePrimaryDisease'] == 'CIC-DUX4 Sarcoma').sum()} CIC-DUX4, "
    f"{(rc['OncotreePrimaryDisease'] == 'Ewing Sarcoma').sum()} Ewing)")

slfn = dict(zip(xref["SangerModelID"], xref["SLFN11"]))

all_ids = sorted({d for v in CLASSES.values() for d in v})
results: dict[str, dict] = {}

# =============================== PER-ARM ANALYSIS =========================================
for arm, fname in [("GDSC1", "GDSC1_fitted_dose_response_27Oct23.xlsx"),
                   ("GDSC2", "GDSC2_fitted_dose_response_27Oct23.xlsx")]:
    log("\n" + "=" * 92)
    log(f"ARM {arm}")
    log("=" * 92)
    g = pd.read_excel(DATA / fname)
    g = g[g["SANGER_MODEL_ID"].notna()].copy()
    log(f"{len(g):,} fitted curves; {g['DRUG_ID'].nunique()} compounds; "
        f"{g['SANGER_MODEL_ID'].nunique()} lines")

    # declared estimator (1a): per-DRUG_ID z of LN_IC50, mean centre, sd ddof=0
    grp = g.groupby("DRUG_ID")["LN_IC50"]
    g["z_within_drug"] = (g["LN_IC50"] - grp.transform("mean")) / grp.transform(
        lambda s: s.std(ddof=0))
    g = g[np.isfinite(g["z_within_drug"])]

    # declared estimator (1c): general sensitivity BOTH ways
    gs_mean = g.groupby("SANGER_MODEL_ID")["z_within_drug"].mean()
    gs_median = g.groupby("SANGER_MODEL_ID")["z_within_drug"].median()
    log(f"general-sensitivity estimates: {len(gs_mean)} lines "
        f"(mean and median both computed, as declared)")

    arm_res = {"n_curves": int(len(g)), "n_lines": int(g["SANGER_MODEL_ID"].nunique()),
               "compounds": {}}

    for drug_id in all_ids:
        sub = g[g["DRUG_ID"] == drug_id]
        if sub.empty:
            continue
        name = str(sub["DRUG_NAME"].iloc[0])
        frac_above = float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean())
        adequate = frac_above < ADEQ_BAR

        sub = sub.assign(slfn=sub["SANGER_MODEL_ID"].map(slfn)).dropna(subset=["slfn"])
        n = len(sub)
        rec = {"drug_name": name, "n_lines_with_expr": n,
               "frac_above_max_conc": round(frac_above, 4), "adequate": bool(adequate),
               "class": next(c for c, v in CLASSES.items() if drug_id in v)}
        if n >= MIN_N:
            raw = stats.spearmanr(sub["slfn"], -sub["z_within_drug"])
            rec["rho_raw"] = round(float(raw.statistic), 4)
            rec["p_raw"] = float(raw.pvalue)
            for tag, gs in (("mean", gs_mean), ("median", gs_median)):
                resid = -(sub["z_within_drug"] - sub["SANGER_MODEL_ID"].map(gs))
                r = stats.spearmanr(sub["slfn"], resid)
                rec[f"rho_resid_{tag}"] = round(float(r.statistic), 4)
                rec[f"p_resid_{tag}"] = float(r.pvalue)
            # sarcoma leg
            s = sub[sub["SANGER_MODEL_ID"].isin(sarcoma_ids)]
            rec["n_sarcoma"] = int(len(s))
            rec["p_floor_sarcoma"] = round(spearman_p_floor(len(s)), 4)
            if len(s) >= 6:
                rs = stats.spearmanr(s["slfn"], -s["z_within_drug"])
                rec["rho_sarcoma"] = round(float(rs.statistic), 4)
                rec["p_sarcoma"] = float(rs.pvalue)
        arm_res["compounds"][str(drug_id)] = rec

    # ---- PART G: Spearman(SLFN11, per-line general drug sensitivity) ------------------
    # ⚠ POST-HOC AND NOT PRE-REGISTERED. Added after the first execution, because the negative
    # control classes moved from +0.12 (raw) to about -0.01 (residualised) in this arm, which is
    # the OPPOSITE of what night 11 saw in NCI-60 and suggests a general-sensitivity confound that
    # CellMiner does not have. This is the direct analogue of night 11's K-33-A0, replicated on the
    # new source. It is labelled post-hoc here and in RESULTS.md and is NOT presented as a
    # pre-registered criterion.
    conf = {}
    for tag, gs in (("mean", gs_mean), ("median", gs_median)):
        df = pd.DataFrame({"gs": gs})
        df["slfn"] = df.index.map(slfn)
        df = df.dropna()
        r = stats.spearmanr(df["slfn"], -df["gs"])   # sign: positive = SLFN11-high generally more sensitive
        conf[tag] = {"n_lines": int(len(df)), "rho": round(float(r.statistic), 4),
                     "p": float(r.pvalue)}
    arm_res["partG_slfn11_vs_general_sensitivity"] = conf
    arm_res["partG_note"] = ("POST-HOC, NOT PRE-REGISTERED. Sign convention: positive rho = "
                             "SLFN11-high lines are generally MORE drug-sensitive. Night 11 measured "
                             "this in NCI-60 and got -0.0073 (median) / +0.0080 (mean), i.e. NO "
                             "confound. Compare directly.")
    log(f"\nPART G (POST-HOC, not pre-registered) - Spearman(SLFN11, general drug sensitivity):")
    for tag, c in conf.items():
        log(f"  gen_sens={tag:<7} n={c['n_lines']:<5} rho={c['rho']:+.4f}  p={c['p']:.3e}")
    log("  night 11, NCI-60, same quantity: -0.0073 (median) / +0.0080 (mean) - NO confound there")

    results[arm] = arm_res

    # ---- per-compound table ----
    log(f"\n{'class':<14}{'compound':<18}{'n':>5}{'>maxC':>8}{'adeq':>6}"
        f"{'rho_raw':>9}{'p':>11}{'rho_res_md':>11}{'p':>11}{'n_sar':>7}{'rho_sar':>9}")
    log("-" * 117)
    for cls in CLASSES:
        for did in CLASSES[cls]:
            r = arm_res["compounds"].get(str(did))
            if not r:
                continue
            log(f"{cls:<14}{r['drug_name'][:17]:<18}{r['n_lines_with_expr']:>5}"
                f"{r['frac_above_max_conc']:>8.3f}{('Y' if r['adequate'] else 'n'):>6}"
                f"{r.get('rho_raw', float('nan')):>9.4f}{r.get('p_raw', float('nan')):>11.2e}"
                f"{r.get('rho_resid_median', float('nan')):>11.4f}"
                f"{r.get('p_resid_median', float('nan')):>11.2e}"
                f"{r.get('n_sarcoma', 0):>7}{r.get('rho_sarcoma', float('nan')):>9.4f}")

# =============================== CLASS SUMMARIES & VERDICTS ================================
def class_median(arm: str, classes: list[str], field: str, adequate_only: bool = True) -> tuple:
    """Returns (median, mean, n_compounds). n_compounds == 0 means NOT EVALUABLE - never a verdict
    (defect D1: an empty class previously printed as 'does NOT fire')."""
    vals = [r[field] for r in results[arm]["compounds"].values()
            if r["class"] in classes and field in r and (r["adequate"] or not adequate_only)]
    if not vals:
        return (float("nan"), float("nan"), 0)
    return (float(np.median(vals)), float(np.mean(vals)), len(vals))


verdicts: dict[str, dict] = {}
log("\n" + "=" * 92)
log("CLASS SUMMARIES (median of per-compound rho; adequate compounds only)")
log("=" * 92)
for arm in results:
    log(f"\n--- {arm} ---")
    log(f"{'class':<16}{'n_cmpd':>7}{'raw med':>10}{'raw mean':>10}"
        f"{'res(mean) med':>15}{'res(median) med':>17}")
    for cls in CLASSES:
        m_raw, mu_raw, k = class_median(arm, [cls], "rho_raw")
        m_rm, _, _ = class_median(arm, [cls], "rho_resid_mean")
        m_rmd, _, _ = class_median(arm, [cls], "rho_resid_median")
        if k:
            log(f"{cls:<16}{k:>7}{m_raw:>10.4f}{mu_raw:>10.4f}{m_rm:>15.4f}{m_rmd:>17.4f}")

for arm in results:
    v: dict = {}
    top1_med, _, top1_k = class_median(arm, ["TOP1"], "rho_raw")
    top1_sig = sum(1 for r in results[arm]["compounds"].values()
                   if r["class"] == "TOP1" and r["adequate"]
                   and r.get("p_raw", 1) < ALPHA and r.get("rho_raw", 0) > 0)
    gate_pass = bool(top1_k > 0 and top1_med > 0 and top1_sig >= 3)
    v["K-35-A0"] = {
        "gate": "TOP1 positive control",
        "class_median_rho": round(top1_med, 4),
        "n_adequate_class_compounds": top1_k,
        "n_compounds_sig_positive": top1_sig,
        "bar": "class median rho > 0 AND >= 3 compounds at p < 0.05",
        "bar_attainable": bool(top1_k >= 3),
        "passes": gate_pass,
        "verdict": ("PASS" if gate_pass else
                    ("FAIL -> ARM NOT TESTABLE **and the bar was UNREACHABLE BY CONSTRUCTION**: "
                     f"only {top1_k} adequate TOP1 compound(s) exist in this arm, so no biology "
                     "could satisfy a >=3-compound bar. Reported AS DECLARED, not re-cut."
                     if top1_k < 3 else "FAIL -> ARM NOT TESTABLE")),
    }

    # --- class summaries are computed for EVERY arm (defect D3). Where the gate failed they are
    # --- reported under an explicit caveat and support NO verdict.
    neg_band_raw = float(np.nanmax(np.abs(
        [class_median(arm, [c], "rho_raw")[0] for c in NEGATIVE])))
    for tag in ("raw", "resid_mean", "resid_median"):
        f = "rho_raw" if tag == "raw" else f"rho_{tag}"
        xl_med, xl_mean, xl_k = class_median(arm, CROSSLINKER, f)
        mono_med, _, mono_k = class_median(arm, ["ALK_MONOFUNC"], f)
        nb = float(np.nanmax(np.abs([class_median(arm, [c], f)[0] for c in NEGATIVE])))
        gate_note = None if gate_pass else ("⚠ ARM GATE FAILED (K-35-A0): this is REPORTED, and it "
                                            "supports NO verdict.")

        if xl_k == 0:                       # defect D1: empty class is NOT a 'does not fire'
            v[f"K-35-B1[{tag}]"] = {
                "crosslinker_class_median_rho": None, "n_compounds": 0,
                "negative_control_band": round(nb, 4), "fires": None,
                "verdict": ("NOT EVALUABLE - zero adequate crosslinker compounds in this arm. "
                            "An empty class cannot fire and cannot fail to fire."),
                "gate_note": gate_note}
            v[f"K-35-B2[{tag}]"] = {"fires": None, "verdict": "NOT EVALUABLE - empty class",
                                    "gate_note": gate_note}
        else:
            v[f"K-35-B1[{tag}]"] = {
                "crosslinker_class_median_rho": round(xl_med, 4), "n_compounds": xl_k,
                "negative_control_band": round(nb, 4),
                "fires": bool(xl_med <= nb),
                "verdict": ("FIRES - does not replicate on this source" if xl_med <= nb
                            else "does NOT fire - replicates on an independent source"),
                "gate_note": gate_note}
            v[f"K-35-B2[{tag}]"] = {
                "crosslinker_class_median_rho": round(xl_med, 4),
                "fires": bool(xl_med < 0),
                "verdict": "FIRES - CONTRADICTS CellMiner" if xl_med < 0 else "does NOT fire",
                "gate_note": gate_note}

        if xl_k == 0 or mono_k == 0:
            v[f"K-35-C1[{tag}]"] = {
                "monofunctional_class_median_rho": (None if mono_k == 0 else round(mono_med, 4)),
                "n_monofunctional": mono_k,
                "crosslinker_class_median_rho": (None if xl_k == 0 else round(xl_med, 4)),
                "n_crosslinker": xl_k, "fires": None,
                "verdict": ("NOT EVALUABLE - one side of the partition has zero adequate compounds "
                            "in this arm. The comparison requires both sides."),
                "gate_note": gate_note}
        else:
            v[f"K-35-C1[{tag}]"] = {
                "monofunctional_class_median_rho": round(mono_med, 4), "n_monofunctional": mono_k,
                "crosslinker_class_median_rho": round(xl_med, 4), "n_crosslinker": xl_k,
                "separation": round(xl_med - mono_med, 4),
                "fires": bool(mono_med >= xl_med),
                "verdict": ("FIRES - the crosslinking partition does not hold here"
                            if mono_med >= xl_med else
                            "does NOT fire - crosslinkers above monofunctional methylators"),
                "gate_note": gate_note}
    v["negative_control_band_raw"] = round(neg_band_raw, 4)

    # --- inadequate compounds are PRINTED, never counted (the ADD-2-style disclosure) ---
    v["reported_not_counted"] = [
        {"compound": r["drug_name"], "class": r["class"],
         "frac_above_max_conc": r["frac_above_max_conc"],
         "rho_raw": r.get("rho_raw"), "p_raw": r.get("p_raw")}
        for r in results[arm]["compounds"].values()
        if not r["adequate"] and r.get("rho_raw") is not None
        and r["class"] in CROSSLINKER + ["ALK_MONOFUNC", "TOP1", "ALK_PRODRUG"]]

    # --- K-35-D1 sarcoma leg, every arm, with the D2 truthiness bug fixed ---
    sar = {}
    for cls in ("TOP1", "ALK_BIFUNC", "PLATINUM", "ALK_MONOFUNC"):
        vals = [{"compound": r["drug_name"], "rho_sarcoma": r.get("rho_sarcoma"),
                 "p_sarcoma": r.get("p_sarcoma"), "n_sarcoma": r.get("n_sarcoma"),
                 "p_floor_sarcoma": r.get("p_floor_sarcoma")}
                for r in results[arm]["compounds"].values()
                if r["class"] == cls and r["adequate"] and r.get("rho_sarcoma") is not None]
        if vals:
            med = float(np.median([x["rho_sarcoma"] for x in vals]))
            # D2 FIX: explicit None test - 0.0 is falsy and `x or 1.0` silently became 1.0
            reachable = any(x["p_floor_sarcoma"] is not None and x["p_floor_sarcoma"] < ALPHA
                            for x in vals)
            n_sig = sum(1 for x in vals if x["p_sarcoma"] is not None and x["p_sarcoma"] < ALPHA)
            sar[cls] = {"class_median_rho_sarcoma": round(med, 4), "n_compounds": len(vals),
                        "n_compounds_sig": n_sig, "strong_verdict_reachable": bool(reachable),
                        "compounds": vals}
    t1 = sar.get("TOP1", {}).get("class_median_rho_sarcoma")
    xb = sar.get("ALK_BIFUNC", {}).get("class_median_rho_sarcoma")
    v["K-35-D1"] = {
        "detail": sar,
        "fires": (None if not sar else
                  bool((t1 is not None and t1 <= 0) or (xb is not None and xb <= 0))),
        "gate_note": None if gate_pass else "⚠ ARM GATE FAILED: reported, supports no verdict.",
        "note": ("DECLARED IN ADVANCE: n is small here. 'strong_verdict_reachable' now reports "
                 "correctly (defect D2 fixed). Where it is false, this leg gives DIRECTION AND "
                 "MAGNITUDE ONLY and no strong verdict follows."),
    }

    # --- K-35-E1 estimator robustness, skipping NOT-EVALUABLE legs ---
    b1 = {t: v[f"K-35-B1[{t}]"]["fires"] for t in ("raw", "resid_mean", "resid_median")}
    c1 = {t: v[f"K-35-C1[{t}]"]["fires"] for t in ("raw", "resid_mean", "resid_median")}
    b1v = {k2: x for k2, x in b1.items() if x is not None}
    c1v = {k2: x for k2, x in c1.items() if x is not None}
    flips = len(set(b1v.values())) > 1 or len(set(c1v.values())) > 1
    v["K-35-E1"] = {
        "B1_by_estimator": b1, "C1_by_estimator": c1,
        "fires": (None if not (b1v or c1v) else bool(flips)),
        "verdict": ("NOT EVALUABLE - no evaluable leg" if not (b1v or c1v) else
                    ("FIRES - a verdict depends on the estimator; that IS the finding" if flips
                     else "does NOT fire - verdicts are estimator-invariant here")),
    }

    # --- K-35-F1 prodrug sanity, one-directional by construction ---
    cp = [r for r in results[arm]["compounds"].values() if r["class"] == "ALK_PRODRUG"]
    xl_med_raw = class_median(arm, CROSSLINKER, "rho_raw")[0]
    if cp:
        r0 = cp[0]
        fires = (None if (r0.get("rho_raw") is None or not np.isfinite(xl_med_raw))
                 else bool(r0["rho_raw"] >= xl_med_raw and r0.get("p_raw", 1) < ALPHA))
        v["K-35-F1"] = {
            "compound": r0["drug_name"], "adequate": r0["adequate"],
            "frac_above_max_conc": r0["frac_above_max_conc"],
            "rho_raw": r0.get("rho_raw"), "p_raw": r0.get("p_raw"),
            "crosslinker_class_median_rho": (None if not np.isfinite(xl_med_raw)
                                             else round(xl_med_raw, 4)),
            "fires": fires,
            "note": ("ONE-DIRECTIONAL BY CONSTRUCTION: this check can only cast doubt on the run, "
                     "never support the lead. Cyclophosphamide cannot be activated in a plate - "
                     f"and it reads {r0['frac_above_max_conc']:.3f} above max concentration here, "
                     "i.e. INADEQUATE, which is itself the pharmacology of section 1 of the "
                     "revised regimen-timing document."),
        }
    verdicts[arm] = v

log("\n" + "=" * 92)
log("PRE-REGISTERED KILL CRITERIA")
log("=" * 92)
log(json.dumps(verdicts, indent=2, default=str))

payload = {
    "sim": 35, "night": 12, "date": "2026-12-25",
    "lead": "L-V4-FHV1 (a) + FH-N10.1 / L-RC-ALKYLATOR-CROSSLINK",
    "question": ("Does the SLFN11 -> directly-acting-alkylator/crosslinker association replicate on a "
                 "source that is NOT CellMiner/NCI-60, and does it hold in sarcoma lines, which NCI-60 "
                 "does not contain?"),
    "sources": {"drug_response": "GDSC release 8.5 (Sanger/MGH)",
                "expression": "DepMap Public 24Q4 (Broad)"},
    "independence_vs_nights_10_11": ["provider", "panel", "assay", "expression source"],
    "what_it_cannot_do": ["ifosfamide (no hepatic activation in a plate - arm (c) stays stalled)",
                          "anything about a person, a regimen or a treatment decision"],
    "declared_choices": {
        "z_within_drug": "per-DRUG_ID z of LN_IC50; centre=mean, scale=sd(ddof=0)",
        "sign": "sensitivity = -z_within_drug (positive rho = SLFN11-high more sensitive)",
        "general_sensitivity": "mean AND median, both reported",
        "contrast": "Spearman rank correlation",
        "class_summary": "median of per-compound rho (mean also printed)",
        "adequacy_bar": "frac(LN_IC50 > ln(MAX_CONC)) < 0.50, anchored on night 4/9 observed 0.97-1.00",
        "min_n_per_correlation": MIN_N,
        "detection_floor": "DepMap log2(TPM+1) floor 0.0; floor lines KEPT",
        "multiple_testing": "none applied, none pre-registered",
        "pseudocount": "not applicable - no ratio or log of a count anywhere in this script",
    },
    "cohort": {"models_with_sanger_id_and_expr": int(len(xref)),
               "sarcoma_lineage_lines": int(len(sarcoma_ids)),
               "round_cell_lines": int(len(rc)),
               "slfn11_at_floor": int((expr["SLFN11"] == 0).sum())},
    "results": results, "verdicts": verdicts,
    "disclaimer": ("Research simulation / hypothesis generation only. Not medical advice, not a "
                   "diagnosis, not a testing or treatment recommendation."),
}
(OUT / "sim35_verdict.json").write_text(json.dumps(payload, indent=2, default=str))

rows = []
for arm, a in results.items():
    for did, r in a["compounds"].items():
        rows.append({"arm": arm, "drug_id": did, **r})
pd.DataFrame(rows).to_csv(OUT / "slfn11_gdsc_rho_by_compound.csv", index=False)

log(f"\nwrote {OUT/'sim35_verdict.json'}")
log(f"wrote {OUT/'slfn11_gdsc_rho_by_compound.csv'}")
log("\nResearch simulation only. Not medical advice, not a treatment or testing recommendation.")
