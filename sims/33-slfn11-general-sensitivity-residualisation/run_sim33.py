#!/usr/bin/env python
"""
Sim 33 — does *SLFN11*'s alkylator association survive removal of per-line GENERAL drug
sensitivity?  The Sim 25 lesson applied to night 10's NCI-60 result.

Night 11 · 2026-12-25 · research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS RUN EXISTS
-------------------
Night 10 (Sim 31) lifted half of a seven-night stall: in NCI-60/CellMiner, **18/21 (86%)
directly-acting alkylating agents correlate positively with *SLFN11***, class median Spearman
**+0.2954**, with melphalan **+0.5942** and bendamustine **+0.4283** answered for the first
time.  Its own `RESULTS.md` names the single most valuable thing a second night could add:

    "Not residualised for per-line general drug sensitivity the way Sims 25/28/30 were for
     GDSC — the single most valuable addition a second night could make."

That is the **Sim 25 lesson**.  On night 8, Sim 25 removed per-line general sensitivity from
night 7's daporinad result and **~40% of the effect went with it** (z −1.164 -> −0.697).  The
corresponding worry here is simple and has never been tested: **if *SLFN11*-high NCI-60 lines
are simply more drug-sensitive across the board, every compound class will correlate with
*SLFN11*, and a class median of +0.2954 means nothing in particular.**

The night-10 handoff makes this priority 2.  It needs no new download.

THE SECOND THING THIS RUN DOES
------------------------------
`L-RC-ALKYLATOR-CROSSLINK` (FH-N10.1) was opened on night 10 at **0.30** and labelled
**post-hoc**, with two falsifiers named: (i) partition the alkylators by functionality
**before** looking at the rhos, and (ii) **if MGMT status explains more variance than
functionality does, the hypothesis is dead.**  Falsifier (i) asked for an *independent*
compound-activity resource; PRISM and CTRP are still named blocks, so tonight cannot supply
one.  What tonight CAN do, and does, is (a) **declare the bifunctional/monofunctional
partition from published chemistry BEFORE the residualised rhos are computed** — it is in the
constant block below, written before the run — and (b) run falsifier (ii) in full.
**That is a within-resource test of a pre-declared partition, NOT the independent replication
falsifier (i) asked for, and it is reported as such.**

DATA
----
CellMiner v2.16 (released 2026-10-28), downloaded by Sim 31 on 2026-12-25 and reused:
  - `DTP_NCI60_ZSCORE.xlsx`  26,572 compounds x 60 lines, activity z scores (higher z = MORE
    sensitive), with CellMiner's own `Mechanism of action` and `Clinical status` fields.  The
    MOA field defines the classes; they are not hand-picked here either.
  - `RNA__RNA_seq_composite_expression.xls`  log2(FPKM+1) per gene per line.
**No new download.  Nothing re-fetched.  Same bytes as night 10 (checksums in MANIFEST.md).**

THE TWO HARD BOUNDS FROM NIGHT 10 STILL APPLY, UNCHANGED
--------------------------------------------------------
B1  **NCI-60 CONTAINS NO ROUND-CELL LINE AND NO SARCOMA LINE OF ANY KIND.**  This is a
    pan-cancer gene-drug association, **P3/P4** on the Directness ladder, and residualisation
    does not move it one rung.
B2  **NOT INDEPENDENT ON SOURCE.**  CellMiner/NCI-60 is the Pommier laboratory's own resource
    and this repository's whole *SLFN11* spine descends from that laboratory.  Tonight is
    independent of night 10 on **method** and on **direction** (it is run to break the
    result), and is **still the same source**.  The night-10 handoff's priority 3 — change the
    SOURCE — is **NOT** what this sim does, and is reported as still outstanding.

FREE CHOICES, DECLARED BEFORE THE COMPUTATION (ADR-0030)
--------------------------------------------------------
1  ESTIMATOR, and this time BOTH are run rather than one being chosen.
   - Per-line general drug sensitivity = the line's **MEDIAN** activity z across all compounds
     with usable data, AND separately its **MEAN**.  Night 10's Sim 30 showed this exact
     choice moved GDSC ranks below rank three, so it is enumerated here, not picked.
   - Confound removal = **partial Spearman** of *SLFN11* vs compound activity, controlling for
     general sensitivity, computed on ranks (primary); plus **OLS-residual Spearman**
     (secondary) as a method check on the partial.
   - Class summary = **median** of the member compounds' rho.  (Night 10's choice, named.)
2  THRESHOLDS, with anchors.
   - Positive-control bar: **TOP1 class median partial rho > +0.30**.  Anchor: night 10's
     `K-31-A0`, the same bar, so the two nights are comparable.
   - Negative-control band: the **TUBB** and **HDAC** class medians, **recomputed after
     residualisation** rather than inherited.  Anchor: night 10's K-31-A0 band
     [−0.1265, −0.1171].
   - Compound inclusion: `Clinical status` in {FDA approved, Clinical trial} and >= 30 lines
     with usable data.  Anchor: night 10's inclusion rule, unchanged.
3  DETECTION FLOOR.  CellMiner activity z scores have no assay floor in the usual sense; the
   analogous guard is **dynamic range in the predictor**.  *SLFN11* expression across the 60
   lines must span at least 2 log2 units or the correlation is uninterpretable — checked and
   reported in K-33-A0, with the distribution printed.

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-33-A0  ADEQUACY, EVALUATED FIRST, GATES EVERYTHING.  Three legs.
         (a) *SLFN11* dynamic range >= 2 log2 units across the 60 lines.
         (b) The CONFOUND MUST BE MEASURED BEFORE IT IS REMOVED: report Spearman(*SLFN11*,
             general sensitivity) under both estimators.  This is the quantity the whole sim
             turns on and it has never been computed in this lane.
         (c) POSITIVE CONTROL AFTER RESIDUALISATION: the TOP1 class median partial rho must
             stay **> +0.30** and above the recomputed negative band.  If residualisation
             destroys the one association *SLFN11* is established for, it has removed signal
             rather than confound, and every verdict below is **METHOD UNINFORMATIVE**.

K-33-B1  **THE KILL.**  FH-V.1(a) — "*SLFN11* predicts sensitivity to directly-acting
         alkylators" — is KILLED if, after residualisation, the AlkAg-direct class median
         partial rho falls **inside the recomputed negative-control band**, OR fewer than half
         the member agents retain a positive partial rho.  Consequence if it fires: night 10's
         0.70 on that half is withdrawn and the row returns to "no confidence assignable", with
         the reason being a confound rather than a data block.

K-33-B2  **THE ATTENUATION READING** (reported either way; not a kill).  Sim 25 found ~40% of
         night 7's daporinad effect was general sensitivity.  Report the same ratio here:
         class median rho before vs after, per class.  A large attenuation that still clears
         the negative band is a **weaker but surviving** result and must be written that way.

K-33-C1  **THE ORDERING.**  Night 10's actual result was an ordering, not a point estimate:
         TOP1 +0.6027 > platinum +0.5123 > TOP2 +0.3846 > AlkAg-direct +0.2954 >> negatives.
         FIRES if residualisation changes that ordering — specifically if AlkAg-direct moves
         **above** TOP2 or platinum, or **below** the negative band.  Either way the
         deflationary reading night 10 published has to be restated.

K-33-D1  **ESTIMATOR ROBUSTNESS (ADR-0030 §4).**  FIRES if K-33-B1's outcome differs between
         the `median` and `mean` general-sensitivity estimators.  A verdict that depends on
         that choice may not be quoted without saying so.

K-33-E1  **THE FH-N10.1 FALSIFIER NIGHT 10 NAMED: does MGMT explain more than functionality?**
         The bifunctional/monofunctional partition below is declared from published chemistry
         before any rho is computed.  FIRES — i.e. FH-N10.1 dies — if the agents' correlation
         with **MGMT** expression separates the two functional groups at least as well as their
         correlation with *SLFN11* does, measured as the between-group difference in class
         median rho.  Reported with the explicit bound that this is the SAME resource, not the
         independent one falsifier (i) asked for.

SECONDARY, PRE-REGISTERED AS SECONDARY
--------------------------------------
S1  The three agents the register names individually — **melphalan, bendamustine, carmustine**
    — before and after residualisation, since those are the PRISM-blocked targets night 10
    answered.
S2  The regimen-context agents (doxorubicin, etoposide, vincristine) before and after, as
    published-protocol context only, never as anything about any individual (`SCOPE.md`).

WHAT THIS CANNOT SHOW
---------------------
No sarcoma line, no round-cell line — residualisation cannot create Directness.  60 lines is a
small n for a rho and a smaller one for a partial rho.  Activity z scores summarise -log10(GI50)
across screens, not a single clean dose-response.  Removing a general-sensitivity covariate
removes a *statistical* confound and not necessarily a biological one: if *SLFN11* genuinely
causes broad DNA-damage sensitivity, residualising on general sensitivity removes real signal,
and **this sim cannot distinguish those two cases** — K-33-A0(c) is the only guard against it and
it is a weak one.  No protein, no DNA-damage readout, no in-vivo data.  Ifosfamide remains
unanswerable by any plate.
"""
from __future__ import annotations

import json
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
SIM31 = HERE.parent / "31-slfn11-alkylator-nci60" / "data" / "output"
ACT = SIM31 / "DTP_NCI60_ZSCORE.xlsx"
EXPR = SIM31 / "RNA__RNA_seq_composite_expression.xls"

PRODRUGS = {26271: "Cyclophosphamide", 109724: "Ifosfamide"}
PLATINUMS = {"cisplatin", "carboplatin", "oxaliplatin", "nedaplatin", "satraplatin",
             "picoplatin", "tetraplatin", "iproplatin", "spiroplatin"}
NEG_CONTROL_MOA = ["TUBB", "HDAC"]
REGIMEN_CONTEXT = {141540: "Etoposide", 123127: "Doxorubicin hydrochloride",
                   67574: "Vincristine sulfate"}
NAMED_AGENTS = {8806: "Melphalan", 138783: "Bendamustine", 409962: "Carmustine"}

# --- K-33-E1's partition, DECLARED FROM PUBLISHED CHEMISTRY BEFORE ANY RHO IS COMPUTED ----
# Bifunctional = two reactive arms, can form an INTERSTRAND CROSSLINK.
# Monofunctional = one reactive arm / O6-alkylation, no crosslink.
# Assigned by drug chemistry, not by looking at the numbers.
BIFUNCTIONAL = {"uracil mustard", "thiotepa", "chlorambucil", "melphalan", "mitomycin",
                "bendamustine", "mechlorethamine", "busulfan", "cyclophosphamide",
                "ifosfamide", "trabectedin", "mitomycin c", "pipobroman",
                "bizelesin", "chlorozotocin"}
MONOFUNCTIONAL = {"dacarbazine", "temozolomide", "procarbazine", "streptozocin",
                  "carmustine", "lomustine", "semustine", "altretamine",
                  "hexamethylmelamine", "methyl ccnu"}

SLFN11_RANGE_MIN = 2.0
TOP1_BAR = 0.30
MIN_LINES = 30

verdict: dict = {
    "sim": 33, "night": 11, "date": "2026-12-25", "criteria": {},
    "hard_bounds": {
        "B1_no_sarcoma_line": ("NCI-60 contains no round-cell or sarcoma line. P3/P4 on the "
                               "Directness ladder; residualisation does not move it."),
        "B2_source_correlation": ("CellMiner/NCI-60 is the Pommier laboratory's own resource "
                                  "and this repo's SLFN11 spine descends from it. Independent "
                                  "of night 10 on METHOD and DIRECTION; the SOURCE is "
                                  "unchanged, so the handoff's priority 3 is NOT addressed "
                                  "here and remains outstanding.")},
    "declared_free_choices": {
        "general_sensitivity_estimator": "BOTH median and mean across all usable compounds",
        "confound_removal": "partial Spearman on ranks (primary) + OLS-residual Spearman "
                            "(secondary method check)",
        "class_summary": "median of member compounds' rho (night 10's choice, named)",
        "thresholds": {"top1_bar": TOP1_BAR,
                       "top1_bar_anchor": "night 10's K-31-A0, same bar",
                       "negative_band": "TUBB and HDAC class medians RECOMPUTED after "
                                        "residualisation, not inherited",
                       "inclusion": f"FDA approved / Clinical trial and >= {MIN_LINES} lines"},
        "predictor_dynamic_range": f"SLFN11 must span >= {SLFN11_RANGE_MIN} log2 across the "
                                   f"60 lines or the correlation is uninterpretable"},
    "e1_partition_declared_before_run": {
        "bifunctional": sorted(BIFUNCTIONAL), "monofunctional": sorted(MONOFUNCTIONAL),
        "basis": "published chemistry (two reactive arms vs one / O6-alkylation), not data"}}


def log(m: str = "") -> None:
    print(m, flush=True)


def need(p: pathlib.Path) -> pathlib.Path:
    if not p.exists():
        sys.exit(f"FATAL: required input missing: {p}")
    return p


def partial_spearman(x, y, z):
    """Spearman partial correlation of x and y controlling for z, on ranks."""
    m = ~(np.isnan(x) | np.isnan(y) | np.isnan(z))
    if m.sum() < MIN_LINES:
        return float("nan"), float("nan"), int(m.sum())
    rx, ry, rz = (stats.rankdata(v[m]) for v in (x, y, z))
    def resid(a, b):
        b1 = np.vstack([np.ones_like(b), b]).T
        beta, *_ = np.linalg.lstsq(b1, a, rcond=None)
        return a - b1 @ beta
    ex, ey = resid(rx, rz), resid(ry, rz)
    n = int(m.sum())
    r = float(np.corrcoef(ex, ey)[0, 1])
    # p from the partial-correlation t statistic, dof = n - 3 (one covariate)
    dof = n - 3
    if abs(r) >= 1.0 or dof <= 0:
        return r, float("nan"), n
    t = r * np.sqrt(dof / (1 - r * r))
    return r, float(2 * stats.t.sf(abs(t), dof)), n


def ols_resid_spearman(x, y, z):
    """Secondary method check: Spearman on OLS residuals in the value (not rank) space."""
    m = ~(np.isnan(x) | np.isnan(y) | np.isnan(z))
    if m.sum() < MIN_LINES:
        return float("nan")
    z1 = np.vstack([np.ones(m.sum()), z[m]]).T
    def resid(a):
        beta, *_ = np.linalg.lstsq(z1, a, rcond=None)
        return a - z1 @ beta
    return float(stats.spearmanr(resid(x[m]), resid(y[m]))[0])


def main() -> int:
    log("=" * 88)
    log("Sim 33 — does SLFN11's alkylator association survive removal of per-line")
    log("         GENERAL drug sensitivity? (the Sim 25 lesson, applied to NCI-60)")
    log("=" * 88)
    log("HARD BOUND B1: no sarcoma line of any kind in NCI-60. P3/P4, and residualisation")
    log("               cannot change that.")
    log("HARD BOUND B2: same SOURCE as night 10 (Pommier laboratory). Independent on METHOD")
    log("               and DIRECTION only. The handoff's priority 3 is NOT addressed here.")
    log("DECLARED (ADR-0030): general sensitivity computed BOTH ways (median and mean);")
    log("  confound removed by partial Spearman on ranks, checked against OLS-residual")
    log("  Spearman; class summary = median of member rhos; negative band RECOMPUTED.")
    log("K-33-A0 (three legs) is evaluated FIRST and gates everything.\n")

    act = pd.read_excel(need(ACT), sheet_name="all", header=8)
    act.columns = [str(c).strip() for c in act.columns]
    line_cols = list(act.columns[6:])
    ex = pd.read_excel(need(EXPR), sheet_name="Results", header=10)
    ex.columns = [str(c).strip() for c in ex.columns]
    gene_col = ex.columns[0]
    common = [c for c in line_cols if c in list(ex.columns[6:])]
    log(f"[0] activity {len(act)} compounds x {len(line_cols)} lines; expression "
        f"{len(ex)} genes; {len(common)} lines in both")
    if len(common) < 50:
        sys.exit(f"FATAL: only {len(common)} lines align")

    A = act[common].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)

    def gene_vec(sym):
        row = ex[ex[gene_col].astype(str).str.strip() == sym]
        if row.empty:
            return None
        return pd.to_numeric(row.iloc[0][common], errors="coerce").to_numpy(dtype=float)

    slfn = gene_vec("SLFN11")
    mgmt = gene_vec("MGMT")
    if slfn is None:
        sys.exit("FATAL: SLFN11 absent from the expression table")

    # ------------------------------------------------------------------
    log("\n" + "=" * 88)
    log("K-33-A0 — ADEQUACY (three legs)")
    log("=" * 88)
    rng = float(np.nanmax(slfn) - np.nanmin(slfn))
    a0a = bool(rng >= SLFN11_RANGE_MIN)
    log(f"  (a) SLFN11 log2(FPKM+1) across {len(common)} lines: min {np.nanmin(slfn):.3f} "
        f"median {np.nanmedian(slfn):.3f} max {np.nanmax(slfn):.3f}; range {rng:.3f}")
    log(f"      -> dynamic-range guard (>= {SLFN11_RANGE_MIN}): "
        f"{'PASSES' if a0a else 'FAILS'}")

    gs = {"median": np.nanmedian(A, axis=0), "mean": np.nanmean(A, axis=0)}
    log("\n  (b) THE CONFOUND, MEASURED BEFORE IT IS REMOVED "
        "(never computed in this lane before):")
    conf = {}
    for k, v in gs.items():
        r, p = stats.spearmanr(slfn, v, nan_policy="omit")
        conf[k] = {"rho": round(float(r), 4), "p": float(f"{p:.3g}"),
                   "gs_min": round(float(np.nanmin(v)), 4),
                   "gs_max": round(float(np.nanmax(v)), 4)}
        log(f"      Spearman(SLFN11, general sensitivity[{k}]) = {r:+.4f}  p = {p:.4g}"
            f"   (gs range {np.nanmin(v):+.3f} .. {np.nanmax(v):+.3f})")
    log("      Read this first: it bounds how much residualisation CAN change.")

    status = act["Clinical status g"].astype(str)
    moa = act["Mechanism of action c"].astype(str)
    nsc = pd.to_numeric(act["NSC # b"], errors="coerce")
    names = act["Drug name"].astype(str)
    clinical = status.isin(["FDA approved", "Clinical trial"])

    def rows_for(mask, label, est, quiet=False):
        out = []
        for i in np.where(mask.to_numpy())[0]:
            y = A[i]
            raw_r, raw_p = stats.spearmanr(slfn, y, nan_policy="omit")
            pr, pp, n = partial_spearman(slfn.copy(), y.copy(), gs[est].copy())
            if pr != pr:
                continue
            out.append({"nsc": int(nsc.iloc[i]) if pd.notna(nsc.iloc[i]) else None,
                        "drug": names.iloc[i], "moa": moa.iloc[i],
                        "status": status.iloc[i],
                        "rho_raw": round(float(raw_r), 4),
                        "p_raw": float(f"{raw_p:.3g}"),
                        "rho_partial": round(pr, 4), "p_partial": float(f"{pp:.3g}"),
                        "rho_ols_resid": round(ols_resid_spearman(
                            slfn.copy(), y.copy(), gs[est].copy()), 4),
                        "n_lines": n})
        out.sort(key=lambda r: -r["rho_partial"])
        med_raw = float(np.median([r["rho_raw"] for r in out])) if out else float("nan")
        med_par = float(np.median([r["rho_partial"] for r in out])) if out else float("nan")
        if not quiet:
            log(f"\n  --- {label} [{est}]: {len(out)} compounds · median rho "
                f"RAW {med_raw:+.4f} -> PARTIAL {med_par:+.4f}  "
                f"(attenuation {100*(1-abs(med_par)/abs(med_raw)):+.1f}% "
                f"of magnitude)" if med_raw else f"\n  --- {label}: none")
            for r in out[:10]:
                log(f"      {r['drug'][:36]:36s} raw {r['rho_raw']:+.4f} -> partial "
                    f"{r['rho_partial']:+.4f} (p={r['p_partial']:.3g}, ols "
                    f"{r['rho_ols_resid']:+.4f}) n={r['n_lines']}")
            if len(out) > 10:
                log(f"      ... and {len(out)-10} more (full list in the verdict JSON)")
        return out, med_raw, med_par

    is_alk = moa.str.contains("AlkAg", na=False)
    is_plat = names.str.lower().apply(lambda s: any(p in s for p in PLATINUMS))
    is_prod = nsc.isin(list(PRODRUGS))
    direct = is_alk & clinical & ~is_plat & ~is_prod

    results: dict = {}
    for est in ("median", "mean"):
        log("\n" + "-" * 88)
        log(f"GENERAL-SENSITIVITY ESTIMATOR: {est}")
        log("-" * 88)
        r: dict = {}
        r["TOP1"] = rows_for((moa == "TOP1") & clinical, "TOP1 (positive control)", est)
        r["TOP2"] = rows_for((moa == "TOP2") & clinical, "TOP2", est)
        r["platinum"] = rows_for(is_alk & clinical & is_plat, "platinums", est)
        r["AlkAg_direct"] = rows_for(direct, "AlkAg, DIRECTLY-ACTING", est)
        for m in NEG_CONTROL_MOA:
            r[f"neg_{m}"] = rows_for(moa.str.startswith(m) & clinical,
                                     f"{m} (negative control)", est)
        results[est] = r

    # ------------------------------------------------------------------
    def band(r):
        meds = [r[f"neg_{m}"][2] for m in NEG_CONTROL_MOA]
        return min(meds), max(meds)

    a0c = {}
    for est in ("median", "mean"):
        r = results[est]
        lo, hi = band(r)
        ok = bool(r["TOP1"][2] > TOP1_BAR and r["TOP1"][2] > hi)
        a0c[est] = {"top1_median_partial": round(r["TOP1"][2], 4),
                    "negative_band_partial": [round(lo, 4), round(hi, 4)], "pass": ok}
        log(f"\n  (c) POSITIVE CONTROL AFTER RESIDUALISATION [{est}]: TOP1 median partial "
            f"rho {r['TOP1'][2]:+.4f} · negative band [{lo:+.4f}, {hi:+.4f}] "
            f"-> {'PASSES' if ok else 'FAILS'}")
    a0 = bool(a0a and all(v["pass"] for v in a0c.values()))
    log(f"\n  >>> K-33-A0: {'PASSES' if a0 else 'FAILS'}")
    verdict["criteria"]["K-33-A0"] = {
        "statement": ("SLFN11 dynamic range; the confound measured before removal; TOP1 "
                      "positive control surviving residualisation above the recomputed band"),
        "a_dynamic_range": {"range_log2": round(rng, 3), "pass": a0a},
        "b_confound": conf, "c_positive_control": a0c,
        "outcome": "PASSES" if a0 else "FAILS"}
    if not a0:
        log("\n  -> residualisation removed the one association SLFN11 is established for.")
        log("     Everything below is METHOD UNINFORMATIVE, not a result.")
        for k in ("K-33-B1", "K-33-B2", "K-33-C1", "K-33-D1", "K-33-E1"):
            verdict["criteria"][k] = {"outcome": "NOT TESTABLE (K-33-A0 failed)"}
        with open(HERE / "sim33_verdict.json", "w") as f:
            json.dump(verdict, f, indent=2)
        return 1

    # ------------------------------------------------------------------
    log("\n" + "=" * 88)
    log("K-33-B1 / B2 / C1 / D1 — the verdicts")
    log("=" * 88)
    b1_by_est, order_by_est, attn = {}, {}, {}
    for est in ("median", "mean"):
        r = results[est]
        lo, hi = band(r)
        rows, med_raw, med_par = r["AlkAg_direct"]
        pos = [x for x in rows if x["rho_partial"] > 0]
        frac = len(pos) / len(rows) if rows else float("nan")
        in_band = bool(lo <= med_par <= hi)
        fires = bool(in_band or frac < 0.5)
        b1_by_est[est] = {"class_median_raw": round(med_raw, 4),
                          "class_median_partial": round(med_par, 4),
                          "n_compounds": len(rows), "n_positive_partial": len(pos),
                          "fraction_positive": round(frac, 4),
                          "negative_band": [round(lo, 4), round(hi, 4)],
                          "inside_band": in_band, "fires": fires}
        log(f"\n  [{est}] AlkAg-direct: {len(rows)} compounds, {len(pos)} positive "
            f"({frac:.0%}); class median rho {med_raw:+.4f} -> {med_par:+.4f}; "
            f"band [{lo:+.4f}, {hi:+.4f}] -> {'INSIDE' if in_band else 'OUTSIDE'}")
        log(f"        K-33-B1 {'FIRES' if fires else 'does NOT fire'}")
        order = sorted((("TOP1", r["TOP1"][2]), ("platinum", r["platinum"][2]),
                        ("TOP2", r["TOP2"][2]), ("AlkAg_direct", med_par)),
                       key=lambda t: -t[1])
        order_by_est[est] = [{"class": k, "median_partial": round(v, 4)} for k, v in order]
        log("        ordering after residualisation: " +
            " > ".join(f"{k} {v:+.4f}" for k, v in order))
        attn[est] = {k: {"raw": round(results[est][k][1], 4),
                         "partial": round(results[est][k][2], 4),
                         "pct_magnitude_lost": (
                             round(100 * (1 - abs(results[est][k][2]) /
                                          abs(results[est][k][1])), 1)
                             if results[est][k][1] else None)}
                     for k in ("TOP1", "TOP2", "platinum", "AlkAg_direct")}

    b1 = any(v["fires"] for v in b1_by_est.values())
    d1 = bool(b1_by_est["median"]["fires"] != b1_by_est["mean"]["fires"])
    night10_order = ["TOP1", "platinum", "TOP2", "AlkAg_direct"]
    c1 = any([x["class"] for x in order_by_est[e]] != night10_order
             for e in ("median", "mean"))
    log(f"\n  >>> K-33-B1 (FH-V.1(a) killed by the confound): "
        f"{'FIRES' if b1 else 'does NOT fire'}")
    log(f"  >>> K-33-C1 (the night-10 ordering changes under residualisation): "
        f"{'FIRES' if c1 else 'does NOT fire'}")
    log(f"      night 10's ordering: {' > '.join(night10_order)}")
    log(f"  >>> K-33-D1 (the verdict depends on the general-sensitivity estimator): "
        f"{'FIRES' if d1 else 'does NOT fire'}")
    verdict["criteria"]["K-33-B1"] = {
        "statement": ("after residualisation the AlkAg-direct class median falls inside the "
                      "recomputed negative band, or fewer than half the agents stay positive"),
        "by_estimator": b1_by_est, "outcome": "FIRES" if b1 else "does not fire"}
    verdict["criteria"]["K-33-B2"] = {
        "statement": "attenuation per class, reported either way (the Sim 25 ratio)",
        "by_estimator": attn}
    verdict["criteria"]["K-33-C1"] = {
        "statement": "residualisation changes night 10's class ordering",
        "night10_order": night10_order, "by_estimator": order_by_est,
        "outcome": "FIRES" if c1 else "does not fire"}
    verdict["criteria"]["K-33-D1"] = {
        "statement": "K-33-B1's outcome differs between the median and mean estimators",
        "outcome": "FIRES" if d1 else "does not fire"}

    # ------------------------------------------------------------------
    log("\n" + "=" * 88)
    log("K-33-E1 — the FH-N10.1 falsifier: does MGMT explain more than functionality?")
    log("=" * 88)
    e1: dict = {"mgmt_available": mgmt is not None}
    if mgmt is None:
        log("  MGMT absent from the expression table -> K-33-E1 NOT TESTABLE, reported as "
            "such rather than skipped")
        e1["outcome"] = "NOT TESTABLE (MGMT absent)"
    else:
        rng_m = float(np.nanmax(mgmt) - np.nanmin(mgmt))
        log(f"  MGMT log2(FPKM+1): min {np.nanmin(mgmt):.3f} median "
            f"{np.nanmedian(mgmt):.3f} max {np.nanmax(mgmt):.3f}; range {rng_m:.3f}")
        rows, _, _ = results["median"]["AlkAg_direct"]
        bi, mono, unass = [], [], []
        for r0 in rows:
            nm = r0["drug"].lower()
            if any(k in nm for k in BIFUNCTIONAL):
                bi.append(r0)
            elif any(k in nm for k in MONOFUNCTIONAL):
                mono.append(r0)
            else:
                unass.append(r0)
        log(f"  partition declared before the run: bifunctional {len(bi)} · "
            f"monofunctional {len(mono)} · unassigned {len(unass)}")
        if unass:
            log(f"    unassigned (reported, not forced into a group): "
                f"{[r0['drug'] for r0 in unass]}")

        def mgmt_rho(nsc_val):
            i = np.where((nsc == nsc_val).to_numpy())[0]
            if not len(i):
                return float("nan")
            r, _ = stats.spearmanr(mgmt, A[i[0]], nan_policy="omit")
            return float(r)

        for grp, lbl in ((bi, "bifunctional"), (mono, "monofunctional")):
            for r0 in grp:
                r0["rho_mgmt"] = round(mgmt_rho(r0["nsc"]), 4) if r0["nsc"] else None
        def med(grp, key):
            v = [r0[key] for r0 in grp if r0.get(key) is not None
                 and r0[key] == r0[key]]
            return float(np.median(v)) if v else float("nan")
        s_bi, s_mo = med(bi, "rho_partial"), med(mono, "rho_partial")
        m_bi, m_mo = med(bi, "rho_mgmt"), med(mono, "rho_mgmt")
        sep_slfn, sep_mgmt = abs(s_bi - s_mo), abs(m_bi - m_mo)
        log(f"\n  SLFN11 partial rho:  bifunctional median {s_bi:+.4f} · monofunctional "
            f"{s_mo:+.4f} -> separation {sep_slfn:.4f}")
        log(f"  MGMT raw rho:        bifunctional median {m_bi:+.4f} · monofunctional "
            f"{m_mo:+.4f} -> separation {sep_mgmt:.4f}")
        for grp, lbl in ((bi, "bifunctional"), (mono, "monofunctional")):
            log(f"    {lbl}:")
            for r0 in sorted(grp, key=lambda z: -z["rho_partial"]):
                log(f"      {r0['drug'][:34]:34s} SLFN11 partial {r0['rho_partial']:+.4f}"
                    f"  MGMT {r0.get('rho_mgmt')}")
        e1_fires = bool(sep_mgmt >= sep_slfn)
        log(f"\n  >>> K-33-E1 (MGMT separates the functional groups at least as well as "
            f"SLFN11 -> FH-N10.1 dies): {'FIRES' if e1_fires else 'does NOT fire'}")
        log("      BOUND: this is the SAME resource night 10 used. Falsifier (i) asked for "
            "an INDEPENDENT compound-activity resource and PRISM/CTRP remain named blocks,")
        log("      so this is a within-resource test of a pre-declared partition, not the "
            "replication that falsifier asked for.")
        e1.update({"mgmt_range_log2": round(rng_m, 3),
                   "bifunctional": bi, "monofunctional": mono,
                   "unassigned": [r0["drug"] for r0 in unass],
                   "slfn11_separation": round(sep_slfn, 4),
                   "mgmt_separation": round(sep_mgmt, 4),
                   "outcome": "FIRES" if e1_fires else "does not fire",
                   "bound": ("same resource as night 10; falsifier (i)'s independent "
                             "resource is still blocked (PRISM, CTRP)")})
    verdict["criteria"]["K-33-E1"] = {
        "statement": ("MGMT correlation separates the pre-declared bifunctional/"
                      "monofunctional partition at least as well as SLFN11 does"), **e1}

    # ------------------------------------------------------------------
    log("\n" + "=" * 88)
    log("S1 — the three agents the register names individually, before and after")
    log("=" * 88)
    s1 = []
    for n_, nm in NAMED_AGENTS.items():
        i = np.where((nsc == n_).to_numpy())[0]
        if not len(i):
            log(f"  NSC {n_:<8} {nm:<14} not in the activity table")
            s1.append({"nsc": n_, "drug": nm, "status": "absent"})
            continue
        y = A[i[0]]
        raw_r, raw_p = stats.spearmanr(slfn, y, nan_policy="omit")
        row = {"nsc": n_, "drug": nm, "rho_raw": round(float(raw_r), 4),
               "p_raw": float(f"{raw_p:.3g}")}
        for est in ("median", "mean"):
            pr, pp, nn = partial_spearman(slfn.copy(), y.copy(), gs[est].copy())
            row[f"rho_partial_{est}"] = round(pr, 4)
            row[f"p_partial_{est}"] = float(f"{pp:.3g}")
            row["n_lines"] = nn
        s1.append(row)
        log(f"  NSC {n_:<8} {nm:<14} raw {raw_r:+.4f} (p={raw_p:.3g}) -> partial "
            f"[median] {row['rho_partial_median']:+.4f} (p="
            f"{row['p_partial_median']:.3g}) · [mean] {row['rho_partial_mean']:+.4f}")

    log("\n" + "=" * 88)
    log("S2 — the published VDC/IE protocol's other agents, as literature context only")
    log("     (about a published protocol; NOT about any individual — SCOPE.md)")
    log("=" * 88)
    s2 = []
    for n_, nm in REGIMEN_CONTEXT.items():
        i = np.where((nsc == n_).to_numpy())[0]
        if not len(i):
            continue
        y = A[i[0]]
        raw_r, _ = stats.spearmanr(slfn, y, nan_policy="omit")
        pr, pp, nn = partial_spearman(slfn.copy(), y.copy(), gs["median"].copy())
        s2.append({"nsc": n_, "drug": nm, "moa": moa.iloc[i[0]],
                   "rho_raw": round(float(raw_r), 4), "rho_partial_median": round(pr, 4),
                   "p_partial_median": float(f"{pp:.3g}")})
        log(f"  NSC {n_:<8} {nm:<28} [{moa.iloc[i[0]]}] raw {raw_r:+.4f} -> partial "
            f"{pr:+.4f} (p={pp:.3g})")

    verdict["secondary"] = {"S1_named_agents": s1, "S2_regimen_context": s2}
    verdict["class_rows"] = {est: {k: v[0] for k, v in results[est].items()}
                             for est in ("median", "mean")}

    out = []
    for est in ("median", "mean"):
        for cls, (rows, mr, mp) in results[est].items():
            for r0 in rows:
                out.append({"gs_estimator": est, "class": cls, **r0})
    pd.DataFrame(out).to_csv(HERE / "slfn11_partial_rho_by_class.csv", index=False)

    with open(HERE / "sim33_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2, default=str)
    log("\nWrote sim33_verdict.json and slfn11_partial_rho_by_class.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
