#!/usr/bin/env python3
"""
Sim 41 ADDENDUM — POST-HOC. Labelled post-hoc in the script, in the JSON and in RESULTS.md.
===========================================================================================
Night 16, 2026-12-27.  THIS IS NOT A RE-CUT OF K-41-B1.  K-41-B1 is reported in
`sim41_verdict.json` and `RESULTS.md` EXACTLY AS DECLARED, with its verdict unchanged.  This
addendum exists because running the declared criterion revealed that TWO OF ITS THREE LEGS ARE
NOT EVALUABLE BY CONSTRUCTION, and the honest response to that is to disclose it and to
measure the evaluable version SEPARATELY and VISIBLY — not to quietly redefine the criterion.

WHAT WENT WRONG WITH THE DECLARED CRITERION
-------------------------------------------
K-41-B1 asks how many of the 24 Ewing expression lines fire each resistance route under the
SAME per-line rule, with the Ewing max/min taken LEAVE-ONE-OUT.  Two of the three routes are
defined against an EXTREMUM of the Ewing branch:

  Route E  fires if  CCNE1 > the Ewing MAXIMUM
  Route R  fires if  RB1   < the Ewing MINIMUM  (or RB1 <= the detection floor)

Under leave-one-out, exactly ONE Ewing line can exceed the maximum of the other 23, and exactly
ONE can fall below the minimum of the other 23.  So those two counts are PINNED AT 1/24 BY
ARITHMETIC, whatever the biology is.  They cannot fail a specificity bar of <= 11, so they
cannot kill anything, and quoting "1 of 24" as evidence of specificity for those two routes
would be quoting a property of the definition as if it were a property of the data.

This is the same failure class as night 13's `K-36-D1` and night 15's `K-40-D1`
(NOT EVALUABLE BY CONSTRUCTION) and it is recorded as THRESHOLD DISCLOSURE NINETEEN.

Only ROUTE 6 (`CDK6 <= detection floor`) is defined on an ABSOLUTE threshold, so only Route 6
gave a genuinely evaluable specificity fraction in the declared run: 5 of 24 Ewing lines,
against 2 of 3 CIC-DUX4 lines.

WHAT THIS ADDENDUM COMPUTES INSTEAD, AND WHY IT IS A DIFFERENT QUANTITY
----------------------------------------------------------------------
An absolute-threshold restatement, anchored on the OBSERVED CIC-DUX4 values rather than on an
Ewing extremum.  This is POST-HOC: the anchors could only be chosen after seeing the CIC values,
which is precisely why it is labelled post-hoc and reported beside the declared criterion
rather than in place of it.

  E'  how many of the 24 Ewing lines have CCNE1 >= min(CCNE1 over the 3 CIC-DUX4 lines)?
  R'  how many of the 24 Ewing lines have RB1   <= max(RB1   over the 3 CIC-DUX4 lines)?
  6'  how many of the 24 Ewing lines have CDK6  <= the detection floor?   (unchanged; this leg
      was already absolute, and it is recomputed here only so all three sit in one table)

These are reported as FRACTIONS OF THE EWING BRANCH and nothing else.  They are NOT a kill
criterion, they do NOT change any K-41 verdict, and a later night must not cite them as though
they had been pre-registered.

NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
DATA_CANDIDATES = [
    HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data",
    Path("/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims/"
         "14-ezh2-slfn11-chromatin-axis/data"),
]
EWING_SUBTYPE = "Ewing Sarcoma"
CIC_SUBTYPE = "CIC-DUX4 Sarcoma"
DETECTION_FLOOR = 0.1
GENES = ["CCNE1", "RB1", "CDK6"]


def log(m: str = "") -> None:
    print(m, flush=True)


def main() -> int:
    data = next((d for d in DATA_CANDIDATES if (d / "Model.csv").exists()), None)
    if data is None:
        log("FATAL: DepMap 24Q4 inputs not found. Reported as a failure, not worked around.")
        return 2

    model = pd.read_csv(data / "Model.csv", low_memory=False)
    ewing_ids = model.loc[model["OncotreeSubtype"] == EWING_SUBTYPE, "ModelID"].tolist()
    cic_rows = model.loc[model["OncotreeSubtype"] == CIC_SUBTYPE]
    cic_names = dict(zip(cic_rows["ModelID"], cic_rows["StrippedCellLineName"]))

    expr_path = data / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
    header = pd.read_csv(expr_path, nrows=0)
    col_for_gene = {}
    for col in header.columns[1:]:
        col_for_gene.setdefault(col.split(" (")[0], col)
    usecols = [header.columns[0]] + [col_for_gene[g] for g in GENES]
    expr = pd.read_csv(expr_path, usecols=usecols, low_memory=False)
    expr = expr.rename(columns={header.columns[0]: "ModelID"})
    expr = expr.rename(columns={col_for_gene[g]: g for g in GENES}).set_index("ModelID")

    ew = expr.reindex([i for i in ewing_ids if i in expr.index])
    cic = expr.reindex([i for i in cic_rows["ModelID"] if i in expr.index])

    log("=" * 78)
    log("Sim 41 ADDENDUM - POST-HOC absolute-threshold specificity. NOT pre-registered.")
    log("=" * 78)
    log(f"Ewing expression lines: {len(ew)}   CIC-DUX4 expression lines: {len(cic)}")
    log()
    log("WHY: two of K-41-B1's three legs are NOT EVALUABLE BY CONSTRUCTION. Under "
        "leave-one-out,")
    log("exactly 1 of 24 Ewing lines can exceed the max of the other 23, and exactly 1 can fall")
    log("below the min of the other 23. Those two counts are PINNED AT 1/24 BY ARITHMETIC.")
    log("K-41-B1 IS REPORTED AS DECLARED AND IS NOT RE-CUT. This is a separate quantity.")
    log()

    cic_vals = {g: {cic_names[i]: round(float(cic.loc[i, g]), 4) for i in cic.index}
                for g in GENES}
    anchors = {
        "E_prime_CCNE1_ge_min_CIC": float(cic["CCNE1"].min()),
        "R_prime_RB1_le_max_CIC": float(cic["RB1"].max()),
        "6_prime_CDK6_le_detection_floor": DETECTION_FLOOR,
    }
    counts = {
        "E_prime_CCNE1_ge_min_CIC": int((ew["CCNE1"] >= anchors["E_prime_CCNE1_ge_min_CIC"]).sum()),
        "R_prime_RB1_le_max_CIC": int((ew["RB1"] <= anchors["R_prime_RB1_le_max_CIC"]).sum()),
        "6_prime_CDK6_le_detection_floor": int((ew["CDK6"] <= DETECTION_FLOOR).sum()),
    }
    cic_counts = {
        "E_prime_CCNE1_ge_min_CIC": int((cic["CCNE1"] >= anchors["E_prime_CCNE1_ge_min_CIC"]).sum()),
        "R_prime_RB1_le_max_CIC": int((cic["RB1"] <= anchors["R_prime_RB1_le_max_CIC"]).sum()),
        "6_prime_CDK6_le_detection_floor": int((cic["CDK6"] <= DETECTION_FLOOR).sum()),
    }

    log(f"{'restated leg':38s} {'anchor':>9s} {'Ewing firing':>14s} {'CIC firing':>11s}")
    for k in counts:
        log(f"{k:38s} {anchors[k]:9.4f} {counts[k]:>9d} / 24 {cic_counts[k]:>8d} / 3")
    log()
    log("The three CIC-DUX4 values individually (ADR-0029):")
    for g in GENES:
        log(f"  {g:7s} " + "  ".join(f"{n}={v:+.4f}" for n, v in sorted(cic_vals[g].items())))
    log()
    log("These are FRACTIONS OF THE EWING BRANCH and nothing else. They are NOT a kill "
        "criterion,")
    log("they change NO K-41 verdict, and they must not be cited as pre-registered.")
    log("NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).")

    out = {
        "sim": 41,
        "addendum": "post-hoc absolute-threshold specificity",
        "post_hoc": True,
        "pre_registered": False,
        "changes_any_k41_verdict": False,
        "reason": (
            "two of K-41-B1's three legs are not evaluable by construction: under leave-one-out, "
            "exactly 1 of 24 Ewing lines can exceed the max of the other 23 and exactly 1 can "
            "fall below the min of the other 23, so those counts are pinned at 1/24 by arithmetic"
        ),
        "n_ewing_expression": len(ew),
        "n_cic_expression": len(cic),
        "anchors": {k: round(v, 4) for k, v in anchors.items()},
        "ewing_lines_firing_of_24": counts,
        "cic_lines_firing_of_3": cic_counts,
        "cic_values_individually": cic_vals,
    }
    (HERE / "sim41_addendum_verdict.json").write_text(json.dumps(out, indent=2) + "\n")
    log("Wrote sim41_addendum_verdict.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
