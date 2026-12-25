#!/usr/bin/env python
"""
Sim 30 — reconciling K-28-A0: why night 9 could not reproduce night 8's selectivity
magnitudes, and whether the difference changes anything.

Night 10 · 2026-12-25 · research simulation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS RUN EXISTS
-------------------
Night 9's Sim 28 evaluated its merge-adequacy gate FIRST, as the branch-order rule requires,
and **K-28-A0 FAILED**: night 8's round-cell selectivity deltas did not reproduce under an
independent reimplementation.

    GDSC1 talazoparib  -1.5135  vs night 8's  -1.893
    GDSC2 talazoparib  -1.4798  vs            -1.500
    GDSC1 olaparib     -1.1837  vs            -1.310
    GDSC2 olaparib     -1.3942  vs            -1.468

Same sign, same rank order, **none within the 0.02 bar**.  Night 9 applied the consequence
(nothing in Sim 28 was presented as replicating night 8) and recorded the diagnosis as a
hypothesis: *"most likely sits in the general-sensitivity term"*.  The night-9 handoff lists
reconciling it as priority 2 and notes it is **a code question, resolvable with no new data.**

This run resolves it.  No download: every input is already cached by Sim 14.

THE CANDIDATE EXPLANATION, STATED BEFORE THE RUN
------------------------------------------------
Reading the two scripts side by side gives three places where they differ, and all three are
free choices that nobody wrote down as choices:

  F1  the per-line GENERAL-SENSITIVITY aggregator
      Sim 25 (night 8): `groupby(model)['z'].median()`
      Sim 28 (night 9): `groupby(model)['z_within_drug'].mean()`
  F2  the GROUP-CONTRAST statistic
      Sim 25: median(round-cell) - median(comparator)
      Sim 28: mean(round-cell)   - mean(comparator)
  F3  whether rows with a missing LN_IC50 / model ID are DROPPED before z and the
      general-sensitivity term are computed (Sim 25 drops; Sim 28 does not)

2 x 2 x 2 = eight estimators.  All eight are computed on identical inputs.  Exactly one
question is being asked: does one of them reproduce night 8, and if so which.

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-30-A0  INPUT ADEQUACY, EVALUATED FIRST, GATES EVERYTHING.
         The cached GDSC1/GDSC2 releases and DepMap Model.csv must load, the round-cell line
         counts must be non-trivial in both arms, and the *SLFN11* round-cell medians must
         reproduce BOTH values night 9 reconciled (6.51 over the lines with expression;
         6.4578 over the subset that also carries a Sanger model ID).  If the harness does not
         reproduce a quantity that is already explained, it is not the same harness and
         nothing below is a reconciliation of anything.

K-30-B1  THE RECONCILIATION KILL.  If NONE of the eight estimators reproduces all four of
         night 8's quoted deltas within the +/-0.02 bar K-28-A0 itself used, then the gap is
         NOT an estimator choice.  It would sit in cohort membership, filtering, or a
         different data release — a materially worse finding, because it would mean night 8's
         figures cannot be reproduced at all and must be RETRACTED rather than labelled
         implementation-specific.

K-30-B2  THE SPECIFICITY GUARD.  A combination counts as reproducing night 8 only if it
         matches on ALL FOUR (arm, drug) cells.  Matching 1-3 of 4 is coincidence at this
         resolution and is reported as a non-match.

K-30-C1  DOES THE CHOICE CHANGE THE SCIENCE?  Recompute night 8's unbiased selectivity scan
         (every compound with >=5 round-cell and >=50 comparator lines) under all eight
         estimators.  KILL the claim that the estimator choice is immaterial if EITHER the
         identity of the top-5 most round-cell-selective compounds changes between
         estimators, OR daporinad's rank moves by more than one decile.
         If it does not fire, `L-RC-PARP-TOP1`'s ranking claim is estimator-robust and the
         A0 failure is a magnitude problem only — which is what night 9 assumed but did not
         test.

K-30-D1  SECONDARY, with its own kill.  Night 9's K-28-E1 found TE441T (the only CIC-DUX4
         line with GDSC pharmacology) less sensitive than the Ewing median in 5/5 compounds.
         KILL that reading as an estimator artefact if the 5/5 direction flips under ANY of
         the eight estimators.

WHAT THIS CANNOT SHOW
---------------------
This is a reconciliation of two of this lane's own computations.  It adds NO new biology, no
new data and no new cohort.  It cannot tell which estimator is "correct" — median and mean are
both defensible — only which one night 8 used and whether the choice is load-bearing.  A
reconciliation is not evidence about the tumour.
"""
from __future__ import annotations

import itertools
import json
import os
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
CACHE = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"

ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]
NIGHT8 = {("GDSC1", "Talazoparib"): -1.893, ("GDSC2", "Talazoparib"): -1.500,
          ("GDSC1", "Olaparib"): -1.310, ("GDSC2", "Olaparib"): -1.468}
BAR = 0.02
DAPORINAD = {"Daporinad", "FK866", "APO866"}
E1_DRUGS = ["Talazoparib", "Olaparib", "Niraparib", "Irinotecan", "SN-38"]

verdict: dict = {"sim": 30, "night": 10, "date": "2026-12-25", "criteria": {}}


def log(m: str = "") -> None:
    print(m, flush=True)


def need(p) -> str:
    p = str(p)
    if not os.path.exists(p):
        sys.exit(f"FATAL: required cached input missing: {p}")
    return p


def build(df: pd.DataFrame, gen_agg: str, drop_na: bool) -> pd.DataFrame:
    """Return df with z_within_drug, gen_sens and z_resid under the chosen options."""
    d = df.copy()
    if drop_na:
        d = d.dropna(subset=["LN_IC50", "SANGER_MODEL_ID"])
    d["z_within_drug"] = d.groupby("DRUG_NAME")["LN_IC50"].transform(
        lambda s: (s - s.mean()) / s.std(ddof=0) if s.std(ddof=0) > 0 else s * 0)
    g = d.groupby("SANGER_MODEL_ID")["z_within_drug"]
    gen = (g.median() if gen_agg == "median" else g.mean()).rename("gen_sens")
    d = d.drop(columns=[c for c in ("gen_sens", "z_resid") if c in d.columns])
    d = d.merge(gen, left_on="SANGER_MODEL_ID", right_index=True, how="left")
    d["z_resid"] = d["z_within_drug"] - d["gen_sens"]
    return d


def delta(d: pd.DataFrame, drug: str, contrast: str) -> tuple[float, int, int]:
    s = d[d["DRUG_NAME"] == drug]
    rc = s[s["is_rc"]]["z_resid"].dropna()
    pan = s[~s["is_rc"]]["z_resid"].dropna()
    if len(rc) < 5 or len(pan) < 50:
        return float("nan"), len(rc), len(pan)
    f = np.median if contrast == "median" else np.mean
    return float(f(rc) - f(pan)), len(rc), len(pan)


def main() -> int:
    log("=" * 78)
    log("Sim 30 — reconciling K-28-A0: an estimator question, not a data question")
    log("=" * 78)
    log("K-30-A0 (input adequacy) is evaluated FIRST and gates everything.\n")

    models = pd.read_csv(need(CACHE / "Model.csv"), low_memory=False)
    expr = pd.read_csv(need(CACHE / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"),
                       index_col=0)
    expr.columns = [c.split(" (")[0] for c in expr.columns]
    key = models[["ModelID", "SangerModelID", "OncotreeSubtype",
                  "StrippedCellLineName"]].copy()
    key = key.merge(expr["SLFN11"].rename("SLFN11"), left_on="ModelID",
                    right_index=True, how="left")
    rc_all = key[key["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
    med_expr = float(rc_all["SLFN11"].dropna().median())
    med_sanger = float(rc_all.dropna(subset=["SangerModelID"])["SLFN11"]
                       .dropna().median())
    n_expr = int(rc_all["SLFN11"].notna().sum())
    n_sanger = int(rc_all.dropna(subset=["SangerModelID"])["SLFN11"].notna().sum())
    log(f"  round-cell lines in Model.csv: {len(rc_all)}")
    log(f"  SLFN11 median over {n_expr} lines with expression        = {med_expr:.4f} "
        f"(night 9 / Sim 14 quote 6.51)")
    log(f"  SLFN11 median over {n_sanger} with expression + Sanger ID = {med_sanger:.4f} "
        f"(night 9 quotes 6.4578)")
    a0 = (abs(med_expr - 6.51) < 0.05) and (abs(med_sanger - 6.4578) < 0.01)
    log(f"\n  >>> K-30-A0: {'PASSES' if a0 else 'FAILS'}")
    verdict["criteria"]["K-30-A0"] = {
        "statement": ("cached inputs load and both SLFN11 round-cell medians night 9 "
                      "reconciled are reproduced"),
        "slfn11_median_expression_lines": round(med_expr, 4), "n": n_expr,
        "slfn11_median_sanger_subset": round(med_sanger, 4), "n_sanger": n_sanger,
        "outcome": "PASSES" if a0 else "FAILS"}
    if not a0:
        log("  -> harness differs from night 9's. Stopping per branch order.")
        for k in ("K-30-B1", "K-30-B2", "K-30-C1", "K-30-D1"):
            verdict["criteria"][k] = {"outcome": "NOT TESTABLE (K-30-A0 failed)"}
        with open(HERE / "sim30_verdict.json", "w") as f:
            json.dump(verdict, f, indent=2)
        return 1

    raw = {}
    for arm, fn in [("GDSC1", "GDSC1_fitted_dose_response_27Oct23.xlsx"),
                    ("GDSC2", "GDSC2_fitted_dose_response_27Oct23.xlsx")]:
        df = pd.read_excel(need(CACHE / fn))
        df.columns = [str(c).strip() for c in df.columns]
        df["DRUG_NAME"] = df["DRUG_NAME"].astype(str).str.strip()
        df = df.merge(key[["SangerModelID", "OncotreeSubtype",
                           "StrippedCellLineName", "SLFN11"]],
                      left_on="SANGER_MODEL_ID", right_on="SangerModelID", how="left")
        df["is_rc"] = df["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
        raw[arm] = df
        log(f"  {arm}: {len(df)} rows, {df['DRUG_NAME'].nunique()} compounds, "
            f"round-cell rows {int(df['is_rc'].sum())}")

    # ======================================================================
    log("\n" + "=" * 78)
    log("K-30-B1 / B2 — eight estimators against night 8's four quoted deltas")
    log("=" * 78)
    log(f"  bar = +/-{BAR} (the bar K-28-A0 itself used)\n")
    log(f"  {'gen_sens':9s} {'contrast':9s} {'dropna':7s} "
        f"{'G1 Talaz':>9s} {'G2 Talaz':>9s} {'G1 Olap':>9s} {'G2 Olap':>9s}  match")
    log(f"  {'':9s} {'':9s} {'':7s} "
        f"{NIGHT8[('GDSC1','Talazoparib')]:>9.4f} "
        f"{NIGHT8[('GDSC2','Talazoparib')]:>9.4f} "
        f"{NIGHT8[('GDSC1','Olaparib')]:>9.4f} "
        f"{NIGHT8[('GDSC2','Olaparib')]:>9.4f}   <- night 8")
    log("  " + "-" * 72)

    grid = []
    built: dict[tuple, pd.DataFrame] = {}
    for gen_agg, contrast, drop_na in itertools.product(
            ("median", "mean"), ("median", "mean"), (True, False)):
        cells, oks = {}, []
        for (arm, drug), exp in NIGHT8.items():
            d = built.get((arm, gen_agg, drop_na))
            if d is None:
                d = build(raw[arm], gen_agg, drop_na)
                built[(arm, gen_agg, drop_na)] = d
            val, n_rc, n_pan = delta(d, drug, contrast)
            cells[f"{arm}_{drug}"] = None if val != val else round(val, 4)
            oks.append(val == val and abs(val - exp) < BAR)
        allmatch = all(oks)
        grid.append({"gen_sens": gen_agg, "contrast": contrast, "dropna": drop_na,
                     "deltas": cells, "cells_matching": int(sum(oks)),
                     "matches_all_four": bool(allmatch)})
        log(f"  {gen_agg:9s} {contrast:9s} {str(drop_na):7s} "
            f"{cells['GDSC1_Talazoparib'] if cells['GDSC1_Talazoparib'] is not None else float('nan'):>9.4f} "
            f"{cells['GDSC2_Talazoparib']:>9.4f} "
            f"{cells['GDSC1_Olaparib']:>9.4f} "
            f"{cells['GDSC2_Olaparib']:>9.4f}  "
            f"{sum(oks)}/4 {'<== REPRODUCES NIGHT 8' if allmatch else ''}")

    winners = [g for g in grid if g["matches_all_four"]]
    partial = [g for g in grid if 0 < g["cells_matching"] < 4]
    b1 = len(winners) == 0
    log(f"\n  >>> K-30-B1 (no estimator reproduces night 8 -> the gap is NOT an "
        f"estimator choice): {'FIRES' if b1 else 'does NOT fire'}")
    log(f"  >>> K-30-B2 (specificity guard — partial matches do not count): "
        f"{len(partial)} combination(s) matched 1-3/4 and are counted as NON-matches")
    if winners:
        w = winners[0]
        log(f"\n  The estimator night 8 used: gen_sens = {w['gen_sens'].upper()}, "
            f"contrast = {w['contrast'].upper()}, dropna = {w['dropna']}")
        log(f"  The estimator night 9 (Sim 28) used: gen_sens = MEAN, "
            f"contrast = MEAN, dropna = False")
    verdict["criteria"]["K-30-B1"] = {
        "statement": ("no combination of the three estimator choices reproduces all four "
                      "of night 8's deltas within +/-0.02"),
        "grid": grid, "n_exact_matches": len(winners),
        "n_partial_matches": len(partial),
        "outcome": "FIRES" if b1 else "does not fire"}
    verdict["criteria"]["K-30-B2"] = {
        "statement": "a combination counts only if it matches all four cells",
        "partial_matches": [{k: g[k] for k in ("gen_sens", "contrast", "dropna",
                                               "cells_matching")} for g in partial],
        "outcome": "applied"}

    # ======================================================================
    log("\n" + "=" * 78)
    log("K-30-C1 — does the estimator choice change the SCIENCE?")
    log("         (night 8's unbiased selectivity scan, recomputed eight times)")
    log("=" * 78)
    scans = {}
    for arm in ("GDSC1", "GDSC2"):
        for gen_agg, contrast, drop_na in itertools.product(
                ("median", "mean"), ("median", "mean"), (True, False)):
            d = built[(arm, gen_agg, drop_na)]
            rows = []
            for drug, g in d.groupby("DRUG_NAME"):
                rc = g[g["is_rc"]]["z_resid"].dropna()
                pan = g[~g["is_rc"]]["z_resid"].dropna()
                if len(rc) < 5 or len(pan) < 50:
                    continue
                f = np.median if contrast == "median" else np.mean
                rows.append((drug, float(f(rc) - f(pan))))
            rows.sort(key=lambda r: r[1])
            scans[(arm, gen_agg, contrast, drop_na)] = rows

    c1_rows, top5_sets, dap_ranks = [], {}, {}
    for arm in ("GDSC1", "GDSC2"):
        log(f"\n  --- {arm} ---")
        for keyt, rows in [(k, v) for k, v in scans.items() if k[0] == arm]:
            names = [r[0] for r in rows]
            top5 = tuple(names[:5])
            dapn = next((n for n in names if n in DAPORINAD), None)
            rank = names.index(dapn) + 1 if dapn else None
            dec = (int(np.ceil(rank / len(names) * 10)) if rank else None)
            top5_sets.setdefault(arm, []).append(top5)
            dap_ranks.setdefault(arm, []).append((rank, len(names), dec))
            c1_rows.append({"arm": arm, "gen_sens": keyt[1], "contrast": keyt[2],
                            "dropna": keyt[3], "n_compounds": len(names),
                            "top5": list(top5), "daporinad_rank": rank,
                            "daporinad_decile": dec})
            log(f"    {keyt[1]:6s}/{keyt[2]:6s}/dropna={str(keyt[3]):5s} "
                f"n={len(names):3d}  top5 = {', '.join(n[:13] for n in top5)}"
                f"   daporinad {rank}/{len(names)} (decile {dec})")

    top5_stable = all(len(set(v)) == 1 for v in top5_sets.values())
    dec_spread = {a: (min(d for _, _, d in v), max(d for _, _, d in v))
                  for a, v in dap_ranks.items()}
    dap_stable = all(hi - lo <= 1 for lo, hi in dec_spread.values())
    c1 = (not top5_stable) or (not dap_stable)
    log(f"\n  top-5 identity constant within each arm across all eight estimators: "
        f"{top5_stable}")
    log(f"  daporinad decile spread per arm: {dec_spread} "
        f"(bar: no more than one decile)")
    log(f"\n  >>> K-30-C1 (the estimator choice changes the ranking conclusion): "
        f"{'FIRES' if c1 else 'does NOT fire'}")
    verdict["criteria"]["K-30-C1"] = {
        "statement": ("top-5 selectivity identity changes, or daporinad's rank moves more "
                      "than one decile, between estimators"),
        "rows": c1_rows, "top5_identity_constant": bool(top5_stable),
        "daporinad_decile_spread": {k: list(v) for k, v in dec_spread.items()},
        "outcome": "FIRES" if c1 else "does not fire"}

    # ======================================================================
    log("\n" + "=" * 78)
    log("K-30-D1 — is night 9's TE441T direction an estimator artefact?")
    log("=" * 78)
    d1_rows = []
    for gen_agg, contrast, drop_na in itertools.product(
            ("median", "mean"), ("median", "mean"), (True, False)):
        worse = 0
        tested = 0
        detail = {}
        for arm in ("GDSC1", "GDSC2"):
            d = built[(arm, gen_agg, drop_na)]
            te = d[d["StrippedCellLineName"].astype(str).str.upper() == "TE441T"]
            if te.empty:
                continue
            ew = d[d["OncotreeSubtype"] == "Ewing Sarcoma"]
            for drug in E1_DRUGS:
                t = te[te["DRUG_NAME"] == drug]["z_resid"].dropna()
                e = ew[ew["DRUG_NAME"] == drug]["z_resid"].dropna()
                if t.empty or len(e) < 3:
                    continue
                tested += 1
                f = np.median if contrast == "median" else np.mean
                is_worse = float(t.mean()) > float(f(e))   # higher z = less sensitive
                worse += int(is_worse)
                detail[f"{arm}_{drug}"] = {
                    "te441t_z_resid": round(float(t.mean()), 4),
                    "ewing_ref": round(float(f(e)), 4),
                    "te441t_less_sensitive": bool(is_worse)}
        d1_rows.append({"gen_sens": gen_agg, "contrast": contrast, "dropna": drop_na,
                        "less_sensitive": worse, "tested": tested, "detail": detail})
        log(f"  {gen_agg:6s}/{contrast:6s}/dropna={str(drop_na):5s}  "
            f"TE441T less sensitive than the Ewing reference in {worse}/{tested}")
    flipped = [r for r in d1_rows if r["tested"] and r["less_sensitive"] < r["tested"]]
    d1 = len(flipped) > 0
    log(f"\n  >>> K-30-D1 (the 5/5 direction flips under some estimator): "
        f"{'FIRES' if d1 else 'does NOT fire'}")
    verdict["criteria"]["K-30-D1"] = {
        "statement": "night 9's K-28-E1 TE441T direction is an estimator artefact",
        "rows": d1_rows, "outcome": "FIRES" if d1 else "does not fire"}

    with open(HERE / "sim30_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2)
    pd.DataFrame(c1_rows).to_csv(HERE / "selectivity_scan_by_estimator.csv", index=False)
    log("\nWrote sim30_verdict.json and selectivity_scan_by_estimator.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
