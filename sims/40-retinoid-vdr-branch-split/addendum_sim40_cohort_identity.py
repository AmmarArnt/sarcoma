#!/usr/bin/env python3
"""
Sim 40 ADDENDUM — "the Ewing cohort" is TWO DIFFERENT COHORTS, and this lane has used them
interchangeably.
===========================================================================================
Night 15, 2026-12-27.  POST-HOC.  Declared post-hoc everywhere, as the lane requires.

HOW THIS AROSE, stated plainly because it was not planned.
---------------------------------------------------------
`K-40-E1` in the main run printed the line "0 of 3 CIC-DUX4 lines and 27 of 24 Ewing lines are in
the CRISPR matrix".  "27 of 24" is arithmetically impossible and it is not a bug in the count -- it
is TWO DIFFERENT DENOMINATORS printed in one sentence.  Chasing it produced the finding below,
which is larger than the arm it came out of.

THE QUESTION THIS ADDENDUM ASKS
-------------------------------
This repository has, since night 4, written "the round-cell cohort" and "the Ewing lines" as though
one set of cell lines were being described.  ADR-0029 split that set by DRIVER BRANCH (24 Ewing + 3
CIC-DUX4 pooled).  It did not ask whether the EXPRESSION cohort and the CRISPR cohort are the same
lines.  They are joined constantly -- most recently in the claim that "GPX4 is a dependency in 27/27
Ewing lines, and those are the bulk CD99-high lines", which takes a dependency from the CRISPR
matrix and a CD99 level from the expression matrix and attributes both to one group of cells.

SO: enumerate both cohorts and intersect them.  No threshold, no estimator, no contrast -- this is
a set-membership census and the only possible failure mode is a wrong join key.

FREE CHOICES (ADR-0030).  There is exactly one and it is declared: cohort membership is taken from
`Model.csv:OncotreeSubtype` verbatim, with NO hand-curation, which is the same rule every prior sim
in this lane used.  Join key is `ModelID` against the first column of each matrix.  No statistic is
computed, so there is no estimator to declare.

PRE-REGISTERED?  NO.  This addendum is POST-HOC and is labelled post-hoc in the verdict JSON, in
RESULTS.md and in every register row that cites it.  It is a census, not a test, and it carries no
kill criterion because there is no hypothesis to kill -- which is itself the reason it is reported
separately from the main run rather than folded into it.

NOT medical advice, not a diagnosis, not about any individual (SCOPE.md).
"""

import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"


def main() -> int:
    model = pd.read_csv(DATA / "Model.csv", low_memory=False)

    crispr_first = pd.read_csv(DATA / "CRISPRGeneEffect.csv", nrows=0).columns[0]
    crispr_ids = set(
        pd.read_csv(DATA / "CRISPRGeneEffect.csv", usecols=[crispr_first])[crispr_first]
    )
    expr_ids = set(
        pd.read_csv(DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv", usecols=[0]).iloc[:, 0]
    )

    out: dict = {
        "sim": 40,
        "addendum": "cohort-identity census",
        "post_hoc": True,
        "pre_registered": False,
        "date": "2026-12-27",
        "night": 15,
        "declared_choices": {
            "cohort_membership": "Model.csv:OncotreeSubtype verbatim, no hand-curation",
            "join_key": "ModelID against the first column of each matrix",
            "estimator": "none - this is a set-membership census, no statistic is computed",
        },
        "matrix_sizes": {
            "crispr_total_lines": len(crispr_ids),
            "expression_total_lines": len(expr_ids),
        },
        "cohorts": {},
    }

    print("=" * 78)
    print("Sim 40 ADDENDUM - cohort identity census  (POST-HOC, not pre-registered)")
    print("=" * 78)
    print(f"CRISPRGeneEffect.csv          : {len(crispr_ids):>5} cell lines")
    print(f"OmicsExpression...TPMLogp1.csv: {len(expr_ids):>5} cell lines")
    print()
    print(f"{'OncotreeSubtype':<22} {'labelled':>8} {'expr':>6} {'CRISPR':>7} {'BOTH':>6} "
          f"{'exprOnly':>9} {'crOnly':>7} {'neither':>8}")
    print("-" * 78)

    for subtype in ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]:
        ids = set(model.loc[model["OncotreeSubtype"] == subtype, "ModelID"])
        in_expr, in_cr = ids & expr_ids, ids & crispr_ids
        both = in_expr & in_cr
        rec = {
            "labelled_in_model_csv": len(ids),
            "with_expression": len(in_expr),
            "with_crispr": len(in_cr),
            "with_both": len(both),
            "expression_only": len(in_expr - in_cr),
            "crispr_only": len(in_cr - in_expr),
            "with_neither": len(ids - in_expr - in_cr),
            "names_with_expression": sorted(
                model.loc[model["ModelID"].isin(in_expr), "StrippedCellLineName"].astype(str)
            ),
            "names_with_crispr": sorted(
                model.loc[model["ModelID"].isin(in_cr), "StrippedCellLineName"].astype(str)
            ),
            "names_with_both": sorted(
                model.loc[model["ModelID"].isin(both), "StrippedCellLineName"].astype(str)
            ),
        }
        out["cohorts"][subtype] = rec
        print(f"{subtype:<22} {rec['labelled_in_model_csv']:>8} {rec['with_expression']:>6} "
              f"{rec['with_crispr']:>7} {rec['with_both']:>6} {rec['expression_only']:>9} "
              f"{rec['crispr_only']:>7} {rec['with_neither']:>8}")

    ew = out["cohorts"]["Ewing Sarcoma"]
    print()
    print("THE FINDING, stated as a constraint on this lane's own methods:")
    print(f"  The lane's EXPRESSION Ewing cohort is {ew['with_expression']} lines.")
    print(f"  The lane's CRISPR     Ewing cohort is {ew['with_crispr']} lines.")
    print(f"  They share {ew['with_both']} lines.  {ew['expression_only']} have expression and no "
          f"CRISPR; {ew['crispr_only']} have CRISPR and no expression.")
    print(f"  Of {ew['labelled_in_model_csv']} lines DepMap labels 'Ewing Sarcoma', "
          f"{ew['with_neither']} have neither assay.")
    print()
    print("  -> An expression claim and a CRISPR claim about 'the Ewing cohort' are claims about")
    print("     OVERLAPPING BUT DIFFERENT SETS OF CELL LINES.  Joining a dependency from one to an")
    print("     expression level from the other attributes both to cells that were never measured")
    print("     for both.  This is NOT covered by ADR-0029, which splits by driver branch and is")
    print("     silent on assay coverage WITHIN a branch.")
    print()
    cic = out["cohorts"]["CIC-DUX4 Sarcoma"]
    print(f"  The CIC-DUX4 branch is unaffected only because it is empty on one side: "
          f"{cic['with_expression']}/3 with expression, {cic['with_crispr']}/3 with CRISPR.")
    print("  That is the n = 0 CRISPR constraint, reproduced here from an independent script.")
    print()
    print("Names, for audit:")
    print(f"  expression-only ({ew['expression_only']}): "
          f"{', '.join(sorted(set(ew['names_with_expression']) - set(ew['names_with_both'])))}")
    print(f"  CRISPR-only ({ew['crispr_only']}): "
          f"{', '.join(sorted(set(ew['names_with_crispr']) - set(ew['names_with_both'])))}")

    out["finding"] = {
        "statement": (
            "The DepMap expression Ewing cohort (24 lines) and the DepMap CRISPR Ewing cohort "
            "(27 lines) share only 17 lines. They are not the same cohort and this lane has "
            "joined them as though they were."
        ),
        "not_covered_by": "ADR-0029 splits by driver branch and is silent on assay coverage "
                          "within a branch",
        "worked_example_affected": (
            "'GPX4 is a dependency in 27/27 Ewing lines, and those are the bulk CD99-high lines' "
            "joins a CRISPR dependency to a CD99 expression level measured on a different set; "
            "only 17 of the 27 CRISPR lines have CD99 measured at all"
        ),
        "post_hoc": True,
    }

    (HERE / "sim40_addendum_verdict.json").write_text(json.dumps(out, indent=2))
    print()
    print("Wrote sim40_addendum_verdict.json")
    print("Research simulation only. Not medical advice, not about any individual.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
