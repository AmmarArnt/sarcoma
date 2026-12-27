#!/usr/bin/env python3
"""
Sim 41 ADDENDUM 2 — THE REGISTER'S OWN PRE-STATED FALSIFIER, EXECUTED (partly)
=============================================================================
Night 16, 2026-12-27.  PRE-REGISTERED: every criterion, estimator, threshold and cohort rule
below was written into this docstring BEFORE the GDSC file was read for any value (ADR-0030).
The only thing inspected beforehand was the file's COLUMN SCHEMA, which is stated here.

WHY THIS EXISTS
---------------
`leads-register.md` row `L-V1-CDK-BRANCH-RESISTANCE` carries this falsifier, written on night 15
before any of tonight's work:

   "If the three CIC-DUX4 lines sit INSIDE the Ewing IQR for palbociclib sensitivity, the
    hypothesis fails -- and 'driver-robust' gets reinstated on positive evidence rather than on
    the absence of a measurement."

Night 15 recorded that this could not be run because DepMap PRISM and CTRP are access blocks.
Tonight's provenance work found a route it had not named: **TE-441.T is cross-referenced to
GDSC and to the Sanger Cell Model Passport**, and Cell Model Passport `SIDM01173` reports
`"drugs_available": true` (read live from the primary API, 2026-12-27).  So the falsifier is
executable -- for ONE of the three lines.

WHAT IS AND IS NOT EVALUABLE, STATED BEFORE THE RUN
---------------------------------------------------
  * Of the three DepMap CIC-DUX4 lines, Cellosaurus cross-references put only **TE 441.T
    (CVCL_1754)** in GDSC / Cell Model Passport / PharmacoDB / LINCS.  **NCC-CDS1-X1-C1
    (CVCL_YL54)** and **NCC-CDS1-X3-C1 (CVCL_YL55)** are cross-referenced to **DepMap and
    Wikidata ONLY**.  So this run can bind AT MOST ONE of the three lines, and a result here is
    **n = 1 line**: an anecdote about one model, NOT a branch result.  It cannot satisfy the
    falsifier as the register wrote it, which named all three.  Stated now so it cannot be
    overclaimed later.
  * Cell Model Passport `SIDM01173` reports **`"crispr_ko_available": false`** -- so Project
    Score / Sanger has NO CRISPR KO data for TE-441-T either.  That is reported as its own
    finding for `L-D1-CRISPR-N0` and is NOT part of this addendum's criteria.
  * **⚠ A LABEL CONFLICT SITS ON THIS EXACT LINE.** DepMap `Model.csv` labels `ACH-000772` /
    `TE441T` / RRID `CVCL_1754` as **`CIC-DUX4 Sarcoma`**; **Cellosaurus labels the same RRID
    `CVCL_1754` as Rhabdomyosarcoma.**  The conflict is UNRESOLVED (the literature searches run
    tonight are named in RESULTS.md).  So a palbociclib value for this line may not be a
    CIC-DUX4 value at all.  **This is declared as a limitation of the measurement, not as a
    reason to skip it.**
  * `PharmacoDB` was a named BLOCK tonight: `https://pharmacodb.ca/api/v1/...` served an
    "Under Maintenance" page.  `https://www.cancerrxgene.org/api/...` returned **HTTP 410**.
    The GDSC **bulk** release was reachable and is what this run uses.

=============================================================================================
FREE CHOICES, DECLARED BEFORE THE RUN (ADR-0030)
=============================================================================================

ESTIMATOR
  * Sensitivity measure: `LN_IC50` **exactly as GDSC serves it** (natural log of IC50 in uM).
    LOWER = MORE SENSITIVE.  `AUC` is reported alongside for every row but NO criterion is
    sited on it.  No transformation, no pseudocount, no fold change is computed anywhere.
  * Comparator central tendency and spread: **median** and **quartiles Q1 / Q3** over the
    comparator cohort, computed by `numpy.percentile` **linear interpolation (the numpy
    default, equivalent to R type 7)** -- named explicitly, because a different quantile
    definition is A DIFFERENT QUANTITY and not a failed reproduction.
  * IQR = Q3 - Q1.  "Inside the IQR" means **Q1 <= value <= Q3**, inclusive at both ends.
    Declared inclusive now so the boundary case cannot be decided after seeing the number.

COHORT RULE (ADR-0031 -- name the assay, report n_both)
  * The comparator is the **intersection** of (a) the 24 `Ewing Sarcoma` lines in the **DepMap
    24Q4 expression matrix** -- this project's standing Ewing cohort -- and (b) the lines with
    a palbociclib row in **GDSC2 (release 8.5, fitted dose response, 27Oct23)**.  **`n_both` is
    reported and it, not 24, is the n this comparison rests on.**
  * Matching rule, declared before the run: uppercase both names and strip every non-
    alphanumeric character, then match exactly.  `SANGER_MODEL_ID` is reported for every match
    so the join is auditable.  GDSC's own `TCGA_DESC` is **NOT** used to define the cohort --
    the schema inspection showed A673, a canonical Ewing line, is `UNCLASSIFIED` there, so that
    field would silently drop Ewing lines.  Stated as the reason, not left implicit.
  * A **second, separately labelled** comparator is also reported for context: ALL GDSC2 lines
    with a palbociclib row, as the full-panel distribution.  No criterion is sited on it.

DRUGS
  * Primary: **Palbociclib**, because that is the drug the register's falsifier names.
  * Also reported, declared now so they are not cherry-picked later: **Ribociclib** and
    **Abemaciclib** if present in GDSC2 under those names.  **No criterion is sited on them**;
    they are reported for completeness and a divergence between them is itself worth recording.

=============================================================================================
KILL CRITERIA, PRE-REGISTERED
=============================================================================================

K-41-E0  ADEQUACY GATE, EVALUATED FIRST.  Requires: `SIDM01173` present in GDSC2 with a
         Palbociclib row; and `n_both` >= 8 DepMap-Ewing lines with a Palbociclib row, so the
         comparator IQR rests on something.  FAILS -> NOT EVALUABLE, and no E-criterion is
         reported as a result.  (protocol-v5 section 6.1: evaluate the gate before the statistic.)

K-41-E1  THE REGISTER'S FALSIFIER, EXECUTED FOR ONE LINE.  FIRES (the resistance reading is
         falsified FOR THIS LINE) if TE-441-T's Palbociclib `LN_IC50` sits INSIDE the DepMap-Ewing
         comparator IQR, Q1 <= value <= Q3.  Consequence if it fires: on the only CIC-DUX4-labelled
         model with a measurement, palbociclib sensitivity is indistinguishable from the Ewing
         proxy, and the transcript-level resistance reading is NOT corroborated where it can
         finally be checked.

K-41-E2  THE DIRECTIONAL REVERSAL.  FIRES if TE-441-T's Palbociclib `LN_IC50` is STRICTLY ABOVE
         Q3 (less sensitive than three quarters of the comparator).  Consequence if it fires:
         directionally CONSISTENT with the resistance reading -- and it is **n = 1 model, on a
         line whose subtype label is contested**, so it is corroboration of the weakest
         available kind and must be written that way.  A fired E2 does NOT promote the row.

K-41-E3  THE OPPOSITE-DIRECTION KILL, stated so the run can fail in both directions.  FIRES if
         TE-441-T's `LN_IC50` is STRICTLY BELOW Q1 (MORE sensitive than three quarters of the
         comparator).  Consequence if it fires: the transcript-level reading points the WRONG
         WAY on the only model that can be checked, which is a stronger negative than E1.

NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).
No statement here concerns any person, any regimen, or any drug's use.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
GDSC = HERE / "data" / "GDSC2_fitted_dose_response_27Oct23.xlsx"
DEPMAP_CANDIDATES = [
    HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data",
    Path("/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims/"
         "14-ezh2-slfn11-chromatin-axis/data"),
]
TARGET_SANGER_ID = "SIDM01173"          # TE-441-T, per Cellosaurus CVCL_1754 -> Cell Model Passport
PRIMARY_DRUG = "Palbociclib"
ALSO_REPORT = ["Ribociclib", "Abemaciclib"]
MIN_COMPARATOR_N = 8


def norm(s: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", str(s).upper())


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def log(m: str = "") -> None:
    print(m, flush=True)


def main() -> int:
    data = next((d for d in DEPMAP_CANDIDATES if (d / "Model.csv").exists()), None)
    if data is None or not GDSC.exists():
        log("FATAL: required input missing. Reported as a failure, not worked around.")
        return 2

    out: dict = {
        "sim": 41,
        "addendum": "GDSC2 palbociclib - the register's pre-stated falsifier, executed",
        "pre_registered": True,
        "post_hoc": False,
        "night": 16,
        "date": "2026-12-27",
        "declared_choices": {
            "sensitivity_measure": "LN_IC50 exactly as GDSC2 serves it (natural log IC50 in uM); "
                                   "lower = more sensitive; AUC reported but no criterion sited on it",
            "spread_estimator": "median and quartiles Q1/Q3 via numpy.percentile LINEAR "
                                "interpolation (numpy default == R type 7)",
            "inside_iqr_definition": "Q1 <= value <= Q3, INCLUSIVE at both ends",
            "cohort_rule": "intersection of the 24 DepMap 24Q4 EXPRESSION Ewing lines with the "
                           "GDSC2 palbociclib set; n_both reported (ADR-0031)",
            "match_rule": "uppercase and strip non-alphanumerics, then exact match",
            "tcga_desc_not_used": "GDSC2 TCGA_DESC labels A673 (a canonical Ewing line) as "
                                  "UNCLASSIFIED, so it would silently drop Ewing lines",
            "no_pseudocount_no_fold_change": True,
        },
        "limitations_declared_before_the_run": {
            "n_cic_lines_with_any_gdsc_data": 1,
            "other_two_lines": "CVCL_YL54 and CVCL_YL55 are cross-referenced to DepMap and "
                               "Wikidata only (Cellosaurus, read live 2026-12-27)",
            "label_conflict": "DepMap labels ACH-000772 / CVCL_1754 as CIC-DUX4 Sarcoma; "
                              "Cellosaurus labels the same RRID as Rhabdomyosarcoma. UNRESOLVED.",
            "crispr": "Cell Model Passport SIDM01173 reports crispr_ko_available: false",
            "named_blocks": ["pharmacodb.ca API served an Under Maintenance page",
                             "www.cancerrxgene.org/api returned HTTP 410"],
        },
        "criteria": {},
        "provenance": {},
    }

    log("=" * 78)
    log("Sim 41 ADDENDUM 2 - GDSC2 palbociclib: the register's pre-stated falsifier, executed")
    log("=" * 78)
    digest = sha256(GDSC)
    out["provenance"]["GDSC2_fitted_dose_response_27Oct23.xlsx"] = {
        "url": "https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/"
               "GDSC2_fitted_dose_response_27Oct23.xlsx",
        "bytes": GDSC.stat().st_size,
        "sha256_this_session": digest,
        "access_date": "2026-12-27",
        "note": "whole file downloaded this session; checksum computed from the bytes received, "
                "NOT copied from any landing page (ADR-0027, golden rule 1)",
    }
    log(f"  GDSC2 xlsx  {GDSC.stat().st_size:,} B  sha256 {digest}")
    log("  (downloaded this session; checksum from the bytes received, not from a landing page)")
    log()

    gd = pd.read_excel(GDSC)
    model = pd.read_csv(data / "Model.csv", low_memory=False)

    # DepMap Ewing lines WITH EXPRESSION - this project's standing cohort
    expr_path = data / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
    expr_ids = set(pd.read_csv(expr_path, usecols=[0]).iloc[:, 0].tolist())
    ew = model[(model["OncotreeSubtype"] == "Ewing Sarcoma") & (model["ModelID"].isin(expr_ids))]
    ew_names = {norm(n): n for n in ew["StrippedCellLineName"].dropna()}
    log(f"DepMap 24Q4 EXPRESSION Ewing cohort: {len(ew)} lines (the standing cohort)")

    palbo = gd[gd["DRUG_NAME"].astype(str).str.strip() == PRIMARY_DRUG].copy()
    palbo["key"] = palbo["CELL_LINE_NAME"].map(norm)
    log(f"GDSC2 rows for {PRIMARY_DRUG}: {len(palbo)} across "
        f"{palbo['SANGER_MODEL_ID'].nunique()} models")

    both = palbo[palbo["key"].isin(ew_names)]
    n_both = both["SANGER_MODEL_ID"].nunique()
    log(f"n_both (in the DepMap expression Ewing cohort AND the GDSC2 palbociclib set): {n_both}")
    log("  ADR-0031: n_both, NOT 24, is the n this comparison rests on.")
    if n_both:
        log("  matched lines: " + ", ".join(
            f"{r.CELL_LINE_NAME}({r.SANGER_MODEL_ID})" for r in
            both.drop_duplicates("SANGER_MODEL_ID").itertuples()))
    log()

    target = palbo[palbo["SANGER_MODEL_ID"].astype(str).str.strip() == TARGET_SANGER_ID]
    log(f"Target {TARGET_SANGER_ID} (TE-441-T) rows for {PRIMARY_DRUG}: {len(target)}")
    for r in target.itertuples():
        log(f"  {r.CELL_LINE_NAME:12s} LN_IC50={r.LN_IC50:+.4f}  AUC={r.AUC:.4f}  "
            f"RMSE={r.RMSE:.4f}  Z_SCORE={r.Z_SCORE:+.4f}  TCGA_DESC={r.TCGA_DESC}")
    log()

    # ============================================== K-41-E0 adequacy gate, EVALUATED FIRST
    e0_pass = bool(len(target) >= 1 and n_both >= MIN_COMPARATOR_N)
    out["criteria"]["K-41-E0"] = {
        "description": "adequacy gate, evaluated first",
        "target_rows": int(len(target)),
        "n_both": int(n_both),
        "min_comparator_n_required": MIN_COMPARATOR_N,
        "pass": e0_pass,
    }
    log(f"K-41-E0 adequacy gate: {'PASS' if e0_pass else 'FAIL -> NOT EVALUABLE'}")
    log()
    if not e0_pass:
        out["verdict"] = ("NOT EVALUABLE - adequacy gate failed; no E-criterion is reported. "
                          "This is a BLOCK with its sources named (ADR-0026), not an absence.")
        (HERE / "sim41_gdsc_verdict.json").write_text(json.dumps(out, indent=2, default=str) + "\n")
        return 1

    vals = both.groupby("SANGER_MODEL_ID")["LN_IC50"].median().to_numpy(dtype=float)
    q1, med, q3 = (float(np.percentile(vals, p, method="linear")) for p in (25, 50, 75))
    tval = float(target["LN_IC50"].median())
    allp = palbo.groupby("SANGER_MODEL_ID")["LN_IC50"].median().to_numpy(dtype=float)

    log(f"Comparator (DepMap-Ewing x GDSC2 palbociclib, n_both = {n_both}), LN_IC50:")
    log(f"  Q1 {q1:+.4f}   median {med:+.4f}   Q3 {q3:+.4f}   IQR {q3 - q1:.4f}   "
        f"min {vals.min():+.4f}   max {vals.max():+.4f}")
    log(f"Full GDSC2 palbociclib panel (separately labelled, NO criterion sited on it): "
        f"n = {len(allp)}  Q1 {np.percentile(allp, 25):+.4f}  median {np.percentile(allp, 50):+.4f}"
        f"  Q3 {np.percentile(allp, 75):+.4f}")
    log(f"TE-441-T LN_IC50 = {tval:+.4f}")
    log()

    e1 = bool(q1 <= tval <= q3)
    e2 = bool(tval > q3)
    e3 = bool(tval < q1)
    out["comparator"] = {
        "n_both": int(n_both), "Q1": round(q1, 4), "median": round(med, 4), "Q3": round(q3, 4),
        "IQR": round(q3 - q1, 4), "min": round(float(vals.min()), 4),
        "max": round(float(vals.max()), 4),
        "matched_lines": sorted(both.drop_duplicates("SANGER_MODEL_ID")["CELL_LINE_NAME"].tolist()),
    }
    out["full_panel_context"] = {
        "n": int(len(allp)), "Q1": round(float(np.percentile(allp, 25)), 4),
        "median": round(float(np.percentile(allp, 50)), 4),
        "Q3": round(float(np.percentile(allp, 75)), 4),
        "criterion_sited_on_it": False,
    }
    out["target"] = {
        "sanger_model_id": TARGET_SANGER_ID, "cell_line": "TE-441-T",
        "LN_IC50": round(tval, 4),
        "AUC": round(float(target["AUC"].median()), 4),
        "Z_SCORE": round(float(target["Z_SCORE"].median()), 4),
        "n_models_this_binds": 1,
    }
    out["criteria"]["K-41-E1"] = {
        "description": "the register's falsifier: fires if TE-441-T is INSIDE the Ewing IQR",
        "fires": e1}
    out["criteria"]["K-41-E2"] = {
        "description": "directional reversal: fires if strictly ABOVE Q3 (less sensitive)",
        "fires": e2}
    out["criteria"]["K-41-E3"] = {
        "description": "opposite-direction kill: fires if strictly BELOW Q1 (more sensitive)",
        "fires": e3}

    log(f"K-41-E1 (register's falsifier, inside the Ewing IQR): "
        f"{'FIRES' if e1 else 'does NOT fire'}")
    log(f"K-41-E2 (directional reversal, above Q3 = less sensitive): "
        f"{'FIRES' if e2 else 'does NOT fire'}")
    log(f"K-41-E3 (opposite-direction kill, below Q1 = more sensitive): "
        f"{'FIRES' if e3 else 'does NOT fire'}")
    log()

    other = {}
    for dn in ALSO_REPORT:
        sub = gd[gd["DRUG_NAME"].astype(str).str.strip() == dn]
        t = sub[sub["SANGER_MODEL_ID"].astype(str).str.strip() == TARGET_SANGER_ID]
        sub2 = sub.copy()
        sub2["key"] = sub2["CELL_LINE_NAME"].map(norm)
        cb = sub2[sub2["key"].isin(ew_names)]
        cvals = cb.groupby("SANGER_MODEL_ID")["LN_IC50"].median().to_numpy(dtype=float)
        rec = {"present_in_gdsc2": bool(len(sub) > 0),
               "target_rows": int(len(t)), "n_both": int(cb["SANGER_MODEL_ID"].nunique()),
               "criterion_sited_on_it": False}
        if len(t) and len(cvals) >= MIN_COMPARATOR_N:
            tv = float(t["LN_IC50"].median())
            cq1, cq3 = (float(np.percentile(cvals, p, method="linear")) for p in (25, 75))
            rec.update({"target_LN_IC50": round(tv, 4), "Q1": round(cq1, 4), "Q3": round(cq3, 4),
                        "inside_iqr": bool(cq1 <= tv <= cq3), "above_q3": bool(tv > cq3)})
            log(f"  {dn:12s} target LN_IC50 {tv:+.4f}  comparator Q1 {cq1:+.4f} Q3 {cq3:+.4f} "
                f"(n_both {rec['n_both']})  inside_IQR={rec['inside_iqr']}")
        else:
            log(f"  {dn:12s} NOT EVALUABLE here (target rows {len(t)}, n_both "
                f"{rec['n_both']}) - reported, not worked around")
        other[dn] = rec
    out["also_reported_no_criterion"] = other
    log()

    out["verdict"] = {
        "K-41-E0_adequacy_pass": e0_pass,
        "K-41-E1_register_falsifier_fires": e1,
        "K-41-E2_directional_reversal_fires": e2,
        "K-41-E3_opposite_direction_kill_fires": e3,
        "binds_n_models": 1,
        "mandatory_caution": (
            "n = 1 model, and that model's subtype label is contested between DepMap "
            "(CIC-DUX4 Sarcoma) and Cellosaurus (Rhabdomyosarcoma) on the same RRID CVCL_1754. "
            "This cannot satisfy the register's falsifier as written, which named all three "
            "lines. It is not a branch result and it must never be quoted as one."
        ),
    }
    (HERE / "sim41_gdsc_verdict.json").write_text(json.dumps(out, indent=2, default=str) + "\n")
    log("Wrote sim41_gdsc_verdict.json")
    log("NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
