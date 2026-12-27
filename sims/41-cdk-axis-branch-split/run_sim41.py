#!/usr/bin/env python3
"""
Sim 41 — Does the CDK4/6i-RESISTANCE reading survive, and is CDK2/CDK9 any better supported?
=============================================================================================
Night 16, 2026-12-27.  Branch: AmmarArnt/nightly-research-n16.

WHY THIS RUN EXISTS
-------------------
Night 15 withdrew "CDK4 is driver-robust" and restated it as UNMEASURED on the CIC branch,
because none of the three CIC-DUX4 lines is in the DepMap 24Q4 CRISPR matrix at all
(`L-D1-CRISPR-N0`, 0.99).  Out of that withdrawal came a NEW register row:

  `L-V1-CDK-BRANCH-RESISTANCE` (night 1, 2026-12-27, confidence 0.45, `EXPLORING`, forward lane)
  -- "the CIC-branch cyclin/CDK signature may predict CDK4/6i RESISTANCE, not merely ignorance
      of whether it works", resting on THREE expression facts: `CCND2` and `CCNE1` above the
      Ewing MAXIMUM, `CDK6` at the assay floor in all three CIC-DUX4 lines, and `RB1` lower.

Two things about that row are unexamined, and both are cheap to examine.

 (1) ITS SPECIFICITY WAS NEVER TESTED.  Night 1 compared the three CIC-DUX4 lines against the
     Ewing MEDIAN.  It never asked how many of the 24 Ewing lines THEMSELVES meet the same
     resistance bars.  If a large fraction of the Ewing branch also meets them, the profile is
     not a BRANCH property at all, the contrast carries no information, and the row's whole
     framing -- that the CIC branch differs -- is unsupported.  That is a falsification this
     lane can run tonight and it is the sharpest one available.

 (2) ITS PER-LINE COHERENCE WAS NEVER TESTED.  The three facts are each an individually
     recognised route to CDK4/6i insensitivity, but they are ALTERNATIVE routes, not an
     additive signature.  A median over 3 lines can manufacture a "signature" that no single
     line carries.  Reading the three CIC-DUX4 lines INDIVIDUALLY (ADR-0029) settles whether
     there is a mechanism here or an artefact of aggregation.

And one thing is newly relevant.  PMID 42972022 reports CDK2 + CDK9 co-targeting in CIC::DUX4
AND CIC::NUTM1 PATIENT-DERIVED models -- closer Directness than anything behind CDK4 -- so the
register notes that "V1's cell-cycle leg's best-evidenced node is no longer CDK4".  That
replacement node has never been checked for branch presence either.  If CDK2 or CDK9 is
branch-ABSENT on the CIC-DUX4 expression branch, the replacement is no better supported than
the thing it replaced, and that would be worth knowing before any ranking moves.

WHAT THIS RUN CANNOT DO, STATED UP FRONT
----------------------------------------
  * It CANNOT test dependency.  `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix
    (`L-D1-CRISPR-N0`).  Every CRISPR number in this repository is an EWING-PROXY P1 number
    (ADR-0031).  This run reads NO CRISPR gene-effect value.
  * It CANNOT execute the register's own pre-stated falsifier for `L-V1-CDK-BRANCH-RESISTANCE`
    ("if the three CIC-DUX4 lines sit INSIDE the Ewing IQR for palbociclib sensitivity, the
    hypothesis fails").  That needs a drug-sensitivity matrix.  DepMap PRISM and CTRP are
    recorded access blocks.  The search for a reachable substitute is run SEPARATELY and
    reported as a NAMED SEARCH (ADR-0026) in RESULTS.md -- never as "no such data exists".
  * Transcript abundance is NOT protein, NOT activity, and NOT sensitivity.  Nothing here
    establishes that any line would respond or fail to respond to anything.

THIS IS NOT A TREATMENT RECOMMENDATION, NOT A DIAGNOSIS, AND NOT ABOUT ANY INDIVIDUAL
(SCOPE.md).  Research simulation / hypothesis generation only.

=============================================================================================
FREE CHOICES, DECLARED BEFORE THE RUN (ADR-0030 section 1).  Every number below is
reproducible only against these choices; a different choice is A DIFFERENT QUANTITY, not a
failed reproduction.
=============================================================================================

ESTIMATOR
  * Per-group central tendency: MEDIAN over cell lines within a branch.  Named explicitly:
    `median` over the Ewing branch, `median` over the CIC-DUX4 branch.  Chosen to match
    Sim 40 and Sim 30 exactly so tonight's numbers are COMPARABLE to them; `mean`/`mean`
    would be a different quantity (ADR-0030, the night 8/9/10 lesson).
  * Contrast statistic: ARITHMETIC DIFFERENCE OF MEDIANS on the native log2(TPM+1) scale,
    `delta = median_CIC - median_Ewing`.  The matrix is ALREADY log-transformed, so there is
    NO pseudocount and NO fold change computed anywhere in this script.  Stated so the next
    night does not go looking for one.
  * Rank statistic: per gene, `n_CIC_below_Ewing_median` out of 3 -- the ADR-0029 primitive.
    n = 3 is a DIRECTION.  Complete separation at 24-vs-3 has an attainable one-sided floor
    of p = 3.4e-4, which means COMPLETE SEPARATION and not a precise probability.  No p-value
    is computed or quoted anywhere in this run.
  * Extremes: `max` and `min` over the Ewing branch, used ONLY for the above-maximum and
    below-minimum route tests, which are per-LINE tests and never medians.

THRESHOLDS, each with its calibration anchor
  * EXPRESSED bar: log2(TPM+1) >= 1.0 (i.e. >= 1 TPM).  Anchor: the same 1 TPM / 1 CPM floor
    used by Sims 29, 32, 34, 36 and 40; carried UNCHANGED so this run is comparable to them.
  * ASSAY DETECTION FLOOR: log2(TPM+1) <= 0.1.  Anchor: DepMap 24Q4 reports undetected genes
    as exactly 0.0; 0.1 leaves one bin of headroom.  Carried unchanged from Sim 40.
  * BRANCH-ABSENCE bar (the ADR-0029 pattern): all 3 CIC-DUX4 lines strictly below the Ewing
    median AND the CIC-DUX4 median below the EXPRESSED bar.  Carried unchanged from Sim 40.
  * SPECIFICITY bar (NEW tonight, and it is the one that matters): a resistance route is
    BRANCH-INFORMATIVE only if STRICTLY FEWER THAN 50% of the 24 Ewing expression lines
    (i.e. <= 11 of 24) fire that same route by the same per-line rule.  Anchor: 50% is the
    point at which "the CIC branch has this profile" stops distinguishing the branches at all,
    because the modal Ewing line has it too.  Declared before the computation and NOT tuned.
  * HOUSEKEEPING CONTROL: 0 of the 5 control genes (ACTB, GAPDH, TBP, RPL13A, PPIA) may meet
    the BRANCH-ABSENCE bar.  Anchor: night 9 and Sim 40, where 0/5 did.  If any control fires,
    the branch signal is read depth / normalisation and NOT biology.

THE THREE RESISTANCE ROUTES, defined per LINE before the computation
  Each is evaluated on an INDIVIDUAL cell line, never on a median.  A line "fires" a route if:
  * Route E -- cyclin-E1 / CDK2 bypass:  CCNE1 >= EXPRESSED bar AND CCNE1 > the Ewing MAXIMUM.
  * Route R -- RB1 loss / low:           RB1 <= DETECTION FLOOR OR RB1 < the Ewing MINIMUM.
  * Route 6 -- CDK6 absent:              CDK6 <= DETECTION FLOOR.
  For the SPECIFICITY test each Ewing line is scored against the SAME bars, with the Ewing
  max/min computed LEAVE-ONE-OUT for that line, so a line cannot fail to exceed its own
  contribution to the extreme.  Declared here because it is exactly the kind of choice that
  must not be made after seeing the data.

WHAT THE SCRIPT DOES WITH VALUES AT OR BELOW THE DETECTION FLOOR
  Reported verbatim as the number DepMap serves, counted toward "at the floor", and excluded
  from any multiplicative statistic.  NOT imputed, NOT dropped, NOT pseudocounted.  Route 6
  and half of Route R are DEFINED on the floor, so for those two the floor is the measurement
  and is used as such -- stated explicitly rather than left implicit.

=============================================================================================
KILL CRITERIA, PRE-REGISTERED.  Stated here, before the computation, not after.
=============================================================================================

K-41-A0  ADEQUACY GATE, EVALUATED FIRST (protocol-v5 section 6.1: Sim 35's gate failed on a bar
         unreachable by construction, so its numbers supported no verdict).  The cohort must be
         the one ADR-0029 describes: exactly 24 `Ewing Sarcoma` and exactly 3 `CIC-DUX4 Sarcoma`
         lines WITH EXPRESSION, the three being TE441T, NCCCDS1X1C1, NCCCDS1X3C1; the lineage
         controls must reproduce Sim 40's direction (ETV4 delta > 0 and NKX2-2 delta < 0); and
         CCND2, CCNE1, CDK6, RB1, CDK2, CDK9 must all be present in the matrix.
         FAILS -> the whole run is NOT EVALUABLE and no arm is reported as a result.

K-41-B1  THE PRIMARY KILL -- SPECIFICITY.  `L-V1-CDK-BRANCH-RESISTANCE` is KILLED as a BRANCH
         claim if, for EVERY route that the CIC-DUX4 lines fire, >= 12 of the 24 Ewing lines
         fire it too (i.e. no fired route clears the SPECIFICITY bar).  Consequence if it
         fires: the resistance profile is a ROUND-CELL profile, not a CIC-branch one; the
         night-1 reading is restated as not-branch-informative; and the Ewing-proxy problem
         gets WORSE, not better, because the proxy shares the profile.

K-41-B2  THE PER-LINE COHERENCE KILL.  The reading is KILLED as an AGGREGATION ARTEFACT if
         ZERO of the three CIC-DUX4 lines fires >= 1 route by the per-line rule -- i.e. the
         median-level picture is carried by no individual line.  Consequence if it fires: the
         row's three facts are a property of the median over n = 3 and not of any cell.

K-41-B3  THE PRE-REGISTERED REVERSAL, so a non-fired B1/B2 is not read as automatic support.
         If ALL THREE CIC-DUX4 lines fire >= 2 routes AND at least one fired route clears the
         SPECIFICITY bar, then the resistance reading is CONSOLIDATED on this evidence -- and
         it must STILL be written as transcript-level and `Preclinical-Cell`, with NO claim
         about sensitivity, because no drug-sensitivity datum enters this run.

K-41-C1  THE REPLACEMENT-NODE KILL.  "CDK2 + CDK9 is V1's best-evidenced cell-cycle node"
         (post-PMID-42972022) is KILLED at the transcript level if CDK2 OR CDK9 meets the
         BRANCH-ABSENCE bar.  Consequence if it fires: the replacement node is no better
         supported on this branch than CDK4 was, and the ranking change must not be made.

K-41-C2  THE REPLACEMENT-NODE REVERSAL.  If CDK2 AND CDK9 are both >= the EXPRESSED bar in ALL
         THREE CIC-DUX4 lines individually, the node is branch-PRESENT at transcript level.
         That is NOT a dependency claim: `n = 0` CIC-DUX4 lines in the CRISPR matrix, so
         branch presence is the most this resource can establish and it must be written that
         way.

K-41-D1  HOUSEKEEPING / COMPOSITION CONTROL.  FIRES if >= 1 of the 5 housekeeping genes meets
         the BRANCH-ABSENCE bar.  If it fires, every branch-absence result in this run is read
         depth or normalisation rather than biology, and the run reports no biological verdict.

=============================================================================================
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
# The DepMap 24Q4 inputs are NOT re-downloaded.  They are the files cached by
# sims/14-ezh2-slfn11-chromatin-axis/data/ (gitignored per .gitignore:5), which on this machine
# live in the night-15 worktree.  Read in place; sha256 recomputed in THIS session below.
DATA_CANDIDATES = [
    HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data",
    Path("/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims/"
         "14-ezh2-slfn11-chromatin-axis/data"),
]

EWING_SUBTYPE = "Ewing Sarcoma"
CIC_SUBTYPE = "CIC-DUX4 Sarcoma"
EXPECTED_CIC_LINES = {"TE441T", "NCCCDS1X1C1", "NCCCDS1X3C1"}

EXPRESSED_BAR = 1.0
DETECTION_FLOOR = 0.1
SPECIFICITY_MAX_EWING_FIRING = 11  # strictly fewer than 50% of 24

# --------------------------------------------------------------------------- panels, declared
CORE_CYCLE = ["CDK4", "CDK6", "CCND1", "CCND2", "CCND3", "RB1", "RBL1", "RBL2",
              "E2F1", "CDKN2A", "CDKN2B"]
RESISTANCE = ["CCNE1", "CCNE2", "CDK2", "CDKN1A", "CDKN1B", "AURKA", "MYC", "FGFR1"]
ALT_NODE = ["CDK2", "CDK9", "CCNT1", "CCNT2", "CDK7", "CCNH", "MNAT1", "CDK12", "CDK13"]
HOUSEKEEPING = ["ACTB", "GAPDH", "TBP", "RPL13A", "PPIA"]
LINEAGE_CONTROLS = ["DUX4", "ETV4", "CD99", "NKX2-2"]

PANELS = {
    "core_cell_cycle": CORE_CYCLE,
    "resistance_partners": RESISTANCE,
    "alt_node_cdk2_cdk9": ALT_NODE,
}

ROUTE_GENES = ["CCNE1", "RB1", "CDK6"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def log(msg: str = "") -> None:
    print(msg, flush=True)


def fire_routes(row: pd.Series, ew_max: dict, ew_min: dict) -> dict:
    """Per-LINE route firing, by the rule declared in the docstring. Never on a median."""
    out = {}
    ccne1, rb1, cdk6 = row["CCNE1"], row["RB1"], row["CDK6"]
    out["E_cyclinE_bypass"] = bool(ccne1 >= EXPRESSED_BAR and ccne1 > ew_max["CCNE1"])
    out["R_rb1_loss"] = bool(rb1 <= DETECTION_FLOOR or rb1 < ew_min["RB1"])
    out["6_cdk6_absent"] = bool(cdk6 <= DETECTION_FLOOR)
    out["n_routes"] = int(sum(1 for k, v in out.items() if k != "n_routes" and v))
    return out


def main() -> int:
    data = next((d for d in DATA_CANDIDATES if (d / "Model.csv").exists()), None)
    if data is None:
        log("FATAL: DepMap 24Q4 inputs not found in any candidate cache directory:")
        for d in DATA_CANDIDATES:
            log(f"  {d}")
        log("Reported as a FAILURE, not worked around (CLAUDE.md section 4).")
        return 2

    verdict: dict = {
        "sim": 41,
        "night": 16,
        "date": "2026-12-27",
        "question": (
            "Does the CIC-branch CDK4/6i-resistance reading survive a specificity test and a "
            "per-line coherence test, and is the CDK2/CDK9 replacement node branch-present?"
        ),
        "declared_choices": {
            "group_estimator": "median over cell lines within a branch",
            "contrast_statistic": (
                "arithmetic difference of medians on native log2(TPM+1); NO pseudocount and NO "
                "fold change is computed anywhere in this run"
            ),
            "rank_statistic": "count of CIC-DUX4 lines strictly below the Ewing median, out of 3",
            "extremes": "max/min over the Ewing branch, used only in per-line route tests; "
                        "leave-one-out for Ewing lines scored against their own branch",
            "expressed_bar_log2tpm1": EXPRESSED_BAR,
            "detection_floor_log2tpm1": DETECTION_FLOOR,
            "specificity_bar": (
                f"a route is branch-informative only if <= {SPECIFICITY_MAX_EWING_FIRING} of 24 "
                "Ewing expression lines fire it by the same per-line rule"
            ),
            "floor_handling": (
                "reported verbatim, counted as 'at the floor', excluded from any multiplicative "
                "statistic; Route 6 and half of Route R are DEFINED on the floor and use it as "
                "the measurement, stated explicitly"
            ),
            "p_values": "none computed anywhere",
            "crispr": "NO CRISPR gene-effect value is read; n = 0 CIC-DUX4 lines exist there",
        },
        "criteria": {},
        "arms": {},
        "provenance": {},
    }

    model_path = data / "Model.csv"
    expr_path = data / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"

    log("=" * 78)
    log("Sim 41 - CDK axis: specificity and per-line coherence, split by driver branch")
    log("=" * 78)
    log(f"Input cache (read in place, NOT re-downloaded): {data}")
    log("sha256 recomputed in THIS session from the bytes on disk (ADR-0027):")
    for p in (model_path, expr_path):
        digest = sha256(p)
        verdict["provenance"][p.name] = {
            "path": str(p), "bytes": p.stat().st_size, "sha256_this_session": digest,
        }
        log(f"  {p.name:52s} {p.stat().st_size:>12,} B  {digest}")
    log()

    model = pd.read_csv(model_path, low_memory=False)
    ewing_ids = model.loc[model["OncotreeSubtype"] == EWING_SUBTYPE, "ModelID"].tolist()
    cic_rows = model.loc[model["OncotreeSubtype"] == CIC_SUBTYPE]
    cic_ids = cic_rows["ModelID"].tolist()
    cic_names = dict(zip(cic_rows["ModelID"], cic_rows["StrippedCellLineName"]))

    header = pd.read_csv(expr_path, nrows=0)
    col_for_gene: dict[str, str] = {}
    for col in header.columns[1:]:
        col_for_gene.setdefault(col.split(" (")[0], col)

    wanted = sorted(set(CORE_CYCLE + RESISTANCE + ALT_NODE + HOUSEKEEPING + LINEAGE_CONTROLS))
    present = [g for g in wanted if g in col_for_gene]
    missing = [g for g in wanted if g not in col_for_gene]
    usecols = [header.columns[0]] + [col_for_gene[g] for g in present]

    expr = pd.read_csv(expr_path, usecols=usecols, low_memory=False)
    expr = expr.rename(columns={header.columns[0]: "ModelID"})
    expr = expr.rename(columns={col_for_gene[g]: g for g in present}).set_index("ModelID")

    ewing_expr = expr.reindex([i for i in ewing_ids if i in expr.index])
    cic_expr = expr.reindex([i for i in cic_ids if i in expr.index])

    log(f"Genes requested: {len(wanted)}   present: {len(present)}   absent: {len(missing)}")
    if missing:
        log(f"  absent from the matrix (reported, NOT substituted): {', '.join(missing)}")
    log(f"Ewing lines with expression (DepMap 24Q4 expression matrix):    {len(ewing_expr)}")
    log(f"CIC-DUX4 lines with expression (DepMap 24Q4 expression matrix): {len(cic_expr)} "
        f"-> {', '.join(sorted(cic_names[i] for i in cic_expr.index))}")
    log("ADR-0031: this run names ONE assay (expression). It reads no CRISPR value, so no "
        "n_both is applicable and none is asserted.")
    log()

    # ================================================== K-41-A0  adequacy gate, EVALUATED FIRST
    def med(df, g):
        return float(df[g].median()) if g in df.columns else float("nan")

    etv4_delta = med(cic_expr, "ETV4") - med(ewing_expr, "ETV4")
    nkx_delta = med(cic_expr, "NKX2-2") - med(ewing_expr, "NKX2-2")
    required = ["CCND2", "CCNE1", "CDK6", "RB1", "CDK2", "CDK9"]
    required_present = [g for g in required if g in expr.columns]
    got_names = {cic_names[i] for i in cic_expr.index}

    a0_pass = (
        len(ewing_expr) == 24
        and len(cic_expr) == 3
        and got_names == EXPECTED_CIC_LINES
        and len(required_present) == len(required)
        and etv4_delta > 0
        and nkx_delta < 0
    )
    verdict["criteria"]["K-41-A0"] = {
        "description": "adequacy gate, evaluated first",
        "n_ewing_expression": len(ewing_expr),
        "n_cic_expression": len(cic_expr),
        "cic_lines": sorted(got_names),
        "required_genes_present": required_present,
        "lineage_ETV4_delta": round(etv4_delta, 4),
        "lineage_NKX2-2_delta": round(nkx_delta, 4),
        "pass": bool(a0_pass),
    }
    log("K-41-A0 adequacy gate (evaluated FIRST): "
        f"{'PASS' if a0_pass else 'FAIL -> run NOT EVALUABLE'}")
    log(f"  lineage controls reproduce Sim 40's direction: ETV4 delta {etv4_delta:+.4f}, "
        f"NKX2-2 delta {nkx_delta:+.4f}")
    log()
    if not a0_pass:
        verdict["verdict"] = "NOT EVALUABLE - adequacy gate failed; no arm is reported"
        (HERE / "sim41_verdict.json").write_text(json.dumps(verdict, indent=2) + "\n")
        return 1

    # ================================================================== per-gene panel tables
    ew_max = {g: float(ewing_expr[g].max()) for g in ROUTE_GENES}
    ew_min = {g: float(ewing_expr[g].min()) for g in ROUTE_GENES}

    def run_panel(name: str, genes: list[str]) -> list[dict]:
        rows = []
        log(f"--- {name} " + "-" * max(0, 60 - len(name)))
        log(f"{'gene':10s} {'med_EW':>8s} {'med_CIC':>8s} {'delta':>8s} {'nCIC<medEW':>11s}  "
            f"{'the three CIC-DUX4 values individually (ADR-0029)':<52s}")
        for g in genes:
            if g not in expr.columns:
                log(f"{g:10s}    ABSENT FROM MATRIX - reported, not substituted")
                rows.append({"gene": g, "absent_from_matrix": True})
                continue
            me, mc = med(ewing_expr, g), med(cic_expr, g)
            per_line = {cic_names[i]: round(float(cic_expr.loc[i, g]), 4)
                        for i in cic_expr.index}
            n_below = int(sum(1 for v in per_line.values() if v < me))
            branch_absent = bool(n_below == 3 and mc < EXPRESSED_BAR)
            trio = "  ".join(f"{k}={v:+.4f}" for k, v in sorted(per_line.items()))
            log(f"{g:10s} {me:8.4f} {mc:8.4f} {mc - me:+8.4f} {n_below:>8d}/3  {trio}"
                f"{'   [BRANCH-ABSENT]' if branch_absent else ''}")
            rows.append({
                "gene": g, "median_ewing": round(me, 4), "median_cic": round(mc, 4),
                "delta_cic_minus_ewing": round(mc - me, 4),
                "n_cic_below_ewing_median": n_below,
                "cic_values_individually": per_line,
                "ewing_max": round(float(ewing_expr[g].max()), 4),
                "ewing_min": round(float(ewing_expr[g].min()), 4),
                "cic_median_at_or_below_detection_floor": bool(mc <= DETECTION_FLOOR),
                "meets_branch_absence_bar": branch_absent,
            })
        log()
        return rows

    for pname, genes in PANELS.items():
        verdict["arms"][pname] = run_panel(pname, genes)
    verdict["arms"]["lineage_controls"] = run_panel("lineage / entity controls", LINEAGE_CONTROLS)
    verdict["arms"]["housekeeping"] = run_panel("housekeeping controls (K-41-D1)", HOUSEKEEPING)

    # ============================================================ K-41-D1  housekeeping control
    hk_absent = [r["gene"] for r in verdict["arms"]["housekeeping"]
                 if r.get("meets_branch_absence_bar")]
    d1_fires = len(hk_absent) > 0
    verdict["criteria"]["K-41-D1"] = {
        "description": "housekeeping / composition control: fires if >= 1 control is branch-absent",
        "housekeeping_meeting_branch_absence_bar": hk_absent,
        "n_fired_of_5": len(hk_absent),
        "fires": bool(d1_fires),
    }
    log(f"K-41-D1 housekeeping control: {'FIRES' if d1_fires else 'does NOT fire'} "
        f"({len(hk_absent)}/5) -> branch signal is "
        f"{'read depth / normalisation, NOT biology' if d1_fires else 'biology, not read depth'}")
    log()

    # ================================================= per-line routes, CIC branch (K-41-B2/B3)
    log("--- per-LINE resistance routes, CIC-DUX4 branch (never a median) " + "-" * 12)
    log(f"  Route E fires if CCNE1 >= {EXPRESSED_BAR} AND CCNE1 > Ewing max "
        f"({ew_max['CCNE1']:.4f})")
    log(f"  Route R fires if RB1 <= {DETECTION_FLOOR} OR RB1 < Ewing min ({ew_min['RB1']:.4f})")
    log(f"  Route 6 fires if CDK6 <= {DETECTION_FLOOR}")
    cic_routes = {}
    for i in cic_expr.index:
        r = fire_routes(cic_expr.loc[i], ew_max, ew_min)
        cic_routes[cic_names[i]] = r
        log(f"  {cic_names[i]:14s} CCNE1={cic_expr.loc[i, 'CCNE1']:+.4f} "
            f"RB1={cic_expr.loc[i, 'RB1']:+.4f} CDK6={cic_expr.loc[i, 'CDK6']:+.4f}  "
            f"-> E={r['E_cyclinE_bypass']} R={r['R_rb1_loss']} 6={r['6_cdk6_absent']} "
            f"(n_routes={r['n_routes']})")
    verdict["arms"]["cic_per_line_routes"] = cic_routes
    log()

    # ==================================================== K-41-B1  SPECIFICITY, the primary kill
    log("--- SPECIFICITY: the same per-line rule applied to the 24 Ewing lines " + "-" * 8)
    log("  (Ewing max/min computed LEAVE-ONE-OUT per line, declared before the run)")
    ewing_fires = {"E_cyclinE_bypass": 0, "R_rb1_loss": 0, "6_cdk6_absent": 0}
    ewing_detail = {}
    for i in ewing_expr.index:
        loo = ewing_expr.drop(index=i)
        lmax = {g: float(loo[g].max()) for g in ROUTE_GENES}
        lmin = {g: float(loo[g].min()) for g in ROUTE_GENES}
        r = fire_routes(ewing_expr.loc[i], lmax, lmin)
        ewing_detail[i] = r
        for k in ewing_fires:
            ewing_fires[k] += int(r[k])
    for k, v in ewing_fires.items():
        log(f"  {k:20s} fired by {v:2d} / 24 Ewing lines   "
            f"(specificity bar: <= {SPECIFICITY_MAX_EWING_FIRING})")
    verdict["arms"]["ewing_route_counts"] = ewing_fires
    verdict["arms"]["ewing_per_line_routes"] = {k: v for k, v in ewing_detail.items()}

    cic_fired_routes = [k for k in ewing_fires
                        if any(cic_routes[n][k] for n in cic_routes)]
    informative = [k for k in cic_fired_routes
                   if ewing_fires[k] <= SPECIFICITY_MAX_EWING_FIRING]
    b1_fires = bool(cic_fired_routes) and not informative
    verdict["criteria"]["K-41-B1"] = {
        "description": "PRIMARY KILL - specificity: fires if no CIC-fired route clears the bar",
        "routes_fired_by_any_cic_line": cic_fired_routes,
        "ewing_firing_counts": ewing_fires,
        "specificity_bar_max_ewing_lines": SPECIFICITY_MAX_EWING_FIRING,
        "branch_informative_routes": informative,
        "fires": bool(b1_fires),
    }
    log()
    log(f"K-41-B1 (primary kill, specificity): {'FIRES' if b1_fires else 'does NOT fire'}")
    log(f"  routes fired by >= 1 CIC-DUX4 line: {cic_fired_routes or 'NONE'}")
    log(f"  of those, branch-informative (clear the specificity bar): {informative or 'NONE'}")
    log()

    # ============================================= K-41-B2  per-line coherence, K-41-B3 reversal
    n_lines_firing_any = sum(1 for n in cic_routes if cic_routes[n]["n_routes"] >= 1)
    n_lines_firing_two = sum(1 for n in cic_routes if cic_routes[n]["n_routes"] >= 2)
    b2_fires = n_lines_firing_any == 0
    b3_fires = bool(n_lines_firing_two == 3 and informative)
    verdict["criteria"]["K-41-B2"] = {
        "description": "per-line coherence kill: fires if NO CIC line fires >= 1 route",
        "n_cic_lines_firing_at_least_one_route": n_lines_firing_any,
        "fires": bool(b2_fires),
    }
    verdict["criteria"]["K-41-B3"] = {
        "description": ("pre-registered reversal: all 3 CIC lines fire >= 2 routes AND at least "
                        "one fired route is branch-informative"),
        "n_cic_lines_firing_two_or_more_routes": n_lines_firing_two,
        "branch_informative_routes": informative,
        "fires": bool(b3_fires),
    }
    log(f"K-41-B2 (per-line coherence): {'FIRES' if b2_fires else 'does NOT fire'} "
        f"- {n_lines_firing_any}/3 CIC-DUX4 lines fire >= 1 route")
    log(f"K-41-B3 (pre-registered reversal): {'FIRES' if b3_fires else 'does NOT fire'} "
        f"- {n_lines_firing_two}/3 lines fire >= 2 routes; "
        f"branch-informative routes: {informative or 'NONE'}")
    log()

    # ============================================================== K-41-C1 / C2  replacement node
    alt = {r["gene"]: r for r in verdict["arms"]["alt_node_cdk2_cdk9"] if "gene" in r}
    c1_hits = [g for g in ("CDK2", "CDK9")
               if alt.get(g, {}).get("meets_branch_absence_bar")]
    c1_fires = len(c1_hits) > 0
    c2_pass = all(
        g in expr.columns and all(float(cic_expr.loc[i, g]) >= EXPRESSED_BAR
                                  for i in cic_expr.index)
        for g in ("CDK2", "CDK9")
    )
    verdict["criteria"]["K-41-C1"] = {
        "description": "replacement-node kill: fires if CDK2 or CDK9 is branch-absent",
        "branch_absent_members": c1_hits,
        "fires": bool(c1_fires),
    }
    verdict["criteria"]["K-41-C2"] = {
        "description": ("replacement-node reversal: CDK2 AND CDK9 >= expressed bar in all 3 "
                        "CIC-DUX4 lines individually"),
        "cdk2_per_line": {cic_names[i]: round(float(cic_expr.loc[i, "CDK2"]), 4)
                          for i in cic_expr.index},
        "cdk9_per_line": {cic_names[i]: round(float(cic_expr.loc[i, "CDK9"]), 4)
                          for i in cic_expr.index},
        "fires": bool(c2_pass),
    }
    log(f"K-41-C1 (replacement node, CDK2/CDK9 branch-absence): "
        f"{'FIRES' if c1_fires else 'does NOT fire'}  {c1_hits or ''}")
    log(f"K-41-C2 (replacement node, branch-present reversal): "
        f"{'FIRES' if c2_pass else 'does NOT fire'}")
    log("  NOTE: branch PRESENCE at transcript level is NOT a dependency claim. n = 0 CIC-DUX4 "
        "lines exist in the DepMap 24Q4 CRISPR matrix (L-D1-CRISPR-N0, ADR-0031).")
    log()

    verdict["verdict"] = {
        "K-41-A0_adequacy_pass": bool(a0_pass),
        "K-41-B1_specificity_kill_fires": bool(b1_fires),
        "K-41-B2_coherence_kill_fires": bool(b2_fires),
        "K-41-B3_reversal_fires": bool(b3_fires),
        "K-41-C1_replacement_node_kill_fires": bool(c1_fires),
        "K-41-C2_replacement_node_present_fires": bool(c2_pass),
        "K-41-D1_housekeeping_control_fires": bool(d1_fires),
    }
    (HERE / "sim41_verdict.json").write_text(json.dumps(verdict, indent=2) + "\n")
    log("Wrote sim41_verdict.json")
    log("NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
