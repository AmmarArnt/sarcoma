#!/usr/bin/env python3
"""
Sim 40 — Is the RETINOID / VDR differentiation axis present on the CIC-DUX4 branch?
===================================================================================
Night 15, 2026-12-27.  Branch: AmmarArnt/nightly-research-n15.

WHY THIS RUN EXISTS
-------------------
Two independent threads from the 2026-12-26 V1/V3 specialist tier converge on one unchecked
question.

 (1) The V3 Differentiation specialist reports (its FH-2) that p300/CBP inhibition and retinoids
     should ANTAGONISE each other, because RAR/RXR transcription uses p300/CBP as a coactivator.
     `protocol-v5` carries p300/CBP inhibition as its TOP MHC-I bridge.  So the catalog's leading
     bridge is in tension with its own retinoid differentiation track.  That mechanism is textbook
     and has NO direct citation and NO source testing it -> `Mechanistic`, forward lane.

 (2) ADR-0029: the DepMap "round-cell" cohort is 24 Ewing + 3 CIC-DUX4 lines POOLED, and on seven
     consecutive lane-claimed genes the two branches did NOT agree.  The retinoid and VDR genes
     have NEVER been split by branch.  So the retinoid axis -- the thing the antagonism argument is
     about -- is UNCHECKED on the branch this phenotype may sit on.

The antagonism argument presupposes a retinoid axis that is actually WIRED in these cells.  If the
receptors and the retinoid machinery are absent on the CIC-DUX4 branch, then (a) the retinoid
differentiation track was never a live track there, and (b) the antagonism concern is MOOT on that
branch -- it cannot antagonise a programme that is not expressed.  That is a real result in either
direction and it is cheap: every input is already on disk.

THIS IS NOT A TREATMENT RECOMMENDATION, NOT A DIAGNOSIS, AND NOT ABOUT ANY INDIVIDUAL (SCOPE.md).

=====================================================================================
FREE CHOICES, DECLARED BEFORE THE RUN (ADR-0030 §1).  Every number below is reproducible
only against these choices; a different choice is A DIFFERENT QUANTITY, not a failed
reproduction.
=====================================================================================

ESTIMATOR
  * Per-group central tendency: MEDIAN, over cell lines within a branch.  Named explicitly:
    `median` over the Ewing branch, `median` over the CIC-DUX4 branch.
  * Contrast statistic: ARITHMETIC DIFFERENCE OF MEDIANS on the native log2(TPM+1) scale,
    i.e. `delta = median_CIC - median_Ewing`.  The data is ALREADY log-transformed, so there is
    NO pseudocount and NO fold-change computation anywhere in this script.  (ADR-0030's
    pseudocount clarification therefore does not bite here -- stated so the next night does not
    look for one.)
  * Rank statistic: for each gene, `n_CIC_below_Ewing_median` out of 3 -- the ADR-0029 primitive.
    n = 3 is a DIRECTION.  Where all 3 fall below, the attainable one-sided floor at 24-vs-3 is
    p = 3.4e-4 and it means COMPLETE SEPARATION, not a precise probability.  No p-value is
    computed or quoted in this run.

THRESHOLDS, each with its calibration anchor
  * EXPRESSED bar: log2(TPM+1) >= 1.0  (i.e. >= 1 TPM).  Anchor: the same 1 TPM / 1 CPM floor
    Sims 29, 32, 34 and 36 used; carried unchanged so this run is comparable to them.
  * ASSAY DETECTION FLOOR: log2(TPM+1) <= 0.1.  Anchor: DepMap 24Q4 reports undetected genes as
    exactly 0.0; 0.1 leaves one bin of headroom.  Values at or below it are reported as
    "at the floor" and are NEVER used to compute a ratio or a fold change.
  * BRANCH-ABSENCE bar (the ADR-0029 pattern): all 3 CIC-DUX4 lines strictly below the Ewing
    median AND the CIC-DUX4 median below the EXPRESSED bar.  Anchor: night 9's `KMO`/`QPRT` and
    night 10's `ENPP3` pattern, where 7/7 lane-claimed genes met the first half.
  * HOUSEKEEPING CONTROL: 0 of the 5 control genes may meet the BRANCH-ABSENCE bar.  Anchor:
    night 9, where 0/5 did.  If any control fires, the branch signal is read depth / normalisation
    and NOT biology.

WHAT THE SCRIPT DOES WITH VALUES AT OR BELOW THE DETECTION FLOOR
  Reported verbatim as the number DepMap serves, counted toward "at the floor", and excluded from
  any multiplicative statistic.  They are NOT imputed, NOT dropped, and NOT replaced by a
  pseudocounted value.

=====================================================================================
KILL CRITERIA, PRE-REGISTERED.  Stated here, before the computation, not after.
=====================================================================================

K-40-A0  ADEQUACY GATE, EVALUATED FIRST.  The cohort must be the one ADR-0029 describes:
         exactly 24 `Ewing Sarcoma` and exactly 3 `CIC-DUX4 Sarcoma` lines with expression,
         the three CIC-DUX4 lines being TE441T, NCCCDS1X3C1, NCCCDS1X1C1.  AND the branch
         must be distinguishable at all in this matrix: the lineage control `DUX4` plus at
         least 3 of the 5 housekeeping genes must be present.
         FAILS -> the whole run is NOT EVALUABLE and no arm is reported as a result.

K-40-B1  THE PRIMARY KILL.  "The retinoid axis is a live axis on the CIC-DUX4 branch" is KILLED
         if the CORE RECEPTOR set -- RARA, RARB, RARG, RXRA, RXRB -- meets the BRANCH-ABSENCE bar
         in >= 3 of 5 members.  Consequence if it fires: the retinoid differentiation track is
         an EWING / P1 track only, the p300/CBP-vs-retinoid antagonism concern is MOOT on the D1
         branch, and `protocol-v5`'s top MHC-I bridge loses that particular objection there.

K-40-B2  THE PRE-REGISTERED REVERSAL, so a fired B1 cannot be an artefact of this cohort.  If
         >= 3 of the 5 core receptors are EXPRESSED (median >= the EXPRESSED bar) in the CIC-DUX4
         branch AND >= 2 of them sit ABOVE the Ewing median, then the branch is retinoid-COMPETENT,
         B1 is wrong in the opposite direction, and the antagonism concern is LIVE on the D1 branch
         and must be carried into the bridge re-examination as a real tension.

K-40-C1  HOUSEKEEPING / COMPOSITION CONTROL.  FIRES if >= 1 of the 5 housekeeping genes meets the
         BRANCH-ABSENCE bar.  If it fires, EVERY branch verdict in this run is uninterpretable and
         is reported as such rather than as biology.

K-40-D1  THE VDR ARM.  "The VDR / vitamin-D differentiation axis is a live axis on the CIC-DUX4
         branch" is KILLED if VDR itself meets the BRANCH-ABSENCE bar.  Reported separately from
         the retinoid arm -- they are two axes and must not be blended into one score.

K-40-E1  THE CRISPR BLOCK, asked from the POSITIVE side (night 14's lesson: an absence must be
         established, not inferred from a failure).  FIRES if the number of CIC-DUX4 lines present
         in `CRISPRGeneEffect.csv` is 0.  This is not a biological kill -- it is the constraint
         that makes every functional number in this axis an Ewing-proxy P1 number, and it is
         stated as a BLOCK (ADR-0026), naming what was and was not searched.

=====================================================================================
"""

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"   # reused, not re-downloaded

# ---------------------------------------------------------------- declared constants
EXPRESSED_BAR = 1.0        # log2(TPM+1) >= 1.0  == >= 1 TPM
DETECTION_FLOOR = 0.1      # at or below -> "at the floor"
EWING_SUBTYPE = "Ewing Sarcoma"
CIC_SUBTYPE = "CIC-DUX4 Sarcoma"
EXPECTED_CIC_LINES = {"TE441T", "NCCCDS1X3C1", "NCCCDS1X1C1"}

# The five core retinoid receptors.  RXRG is deliberately NOT in the core set (it is
# muscle/brain-restricted and would bias the set toward absence); it is reported in the wider panel.
CORE_RECEPTORS = ["RARA", "RARB", "RARG", "RXRA", "RXRB"]

RETINOID_PANEL = {
    "receptor": ["RARA", "RARB", "RARG", "RXRA", "RXRB", "RXRG"],
    "binding_transport": ["CRABP1", "CRABP2", "RBP1", "RBP4", "STRA6", "TTR"],
    "synthesis": ["ALDH1A1", "ALDH1A2", "ALDH1A3", "RDH10", "DHRS3", "ADH7"],
    "catabolism": ["CYP26A1", "CYP26B1", "CYP26C1"],
    "target_readout": ["RARRES1", "RARRES2", "RARRES3", "STRA8", "HOXA1", "CYP26A1"],
    "corepressor_coactivator": ["NCOR1", "NCOR2", "EP300", "CREBBP", "NRIP1"],
}

VDR_PANEL = {
    "receptor": ["VDR", "RXRA"],
    "activation_catabolism": ["CYP27B1", "CYP24A1", "CYP2R1", "CYP27A1"],
    "transport": ["GC", "LRP2", "CUBN"],
    "target_readout": ["CAMP", "CDKN1A", "S100G", "TRPV6"],
}

# Housekeeping control panel -- the ADR-0029 discipline.  Chosen in advance, same five as night 9.
HOUSEKEEPING = ["ACTB", "GAPDH", "TBP", "RPL13A", "PPIA"]

# Lineage / entity controls -- must behave as expected or the cohort labels are wrong.
LINEAGE_CONTROLS = ["DUX4", "ETV4", "CD99", "NKX2-2"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def log(msg: str = "") -> None:
    print(msg, flush=True)


def main() -> int:
    verdict: dict = {
        "sim": 40,
        "night": 15,
        "date": "2026-12-27",
        "question": (
            "Is the retinoid / VDR differentiation axis present on the CIC-DUX4 branch, "
            "or is it an Ewing/P1 axis only?"
        ),
        "declared_choices": {
            "group_estimator": "median over cell lines within a branch",
            "contrast_statistic": (
                "arithmetic difference of medians on native log2(TPM+1); "
                "NO pseudocount and NO fold change is computed anywhere in this run"
            ),
            "rank_statistic": "count of CIC-DUX4 lines strictly below the Ewing median, out of 3",
            "expressed_bar_log2tpm1": EXPRESSED_BAR,
            "detection_floor_log2tpm1": DETECTION_FLOOR,
            "floor_handling": (
                "reported verbatim, counted as 'at the floor', excluded from any multiplicative "
                "statistic; never imputed, dropped or pseudocounted"
            ),
            "p_values": "none computed; at 24-vs-3 the attainable one-sided floor is 3.4e-4 and "
                        "means complete separation, not a probability",
        },
        "criteria": {},
        "arms": {},
        "provenance": {},
    }

    # ------------------------------------------------------------------ inputs
    model_path = DATA / "Model.csv"
    expr_path = DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
    crispr_path = DATA / "CRISPRGeneEffect.csv"

    for p in (model_path, expr_path, crispr_path):
        if not p.exists():
            log(f"FATAL: required input missing: {p}")
            log("Reported as a FAILURE, not worked around (CLAUDE.md section 4).")
            return 2

    log("=" * 78)
    log("Sim 40 - retinoid / VDR axis, split by driver branch (ADR-0029)")
    log("=" * 78)
    log("Inputs (reused from sims/14, not re-downloaded; sha256 recomputed in THIS session):")
    for p in (model_path, expr_path, crispr_path):
        digest = sha256(p)
        verdict["provenance"][p.name] = {"bytes": p.stat().st_size, "sha256_this_session": digest}
        log(f"  {p.name:52s} {p.stat().st_size:>12,} B  {digest}")
    log()

    model = pd.read_csv(model_path, low_memory=False)
    ewing_ids = model.loc[model["OncotreeSubtype"] == EWING_SUBTYPE, "ModelID"].tolist()
    cic_rows = model.loc[model["OncotreeSubtype"] == CIC_SUBTYPE]
    cic_ids = cic_rows["ModelID"].tolist()
    cic_names = dict(zip(cic_rows["ModelID"], cic_rows["StrippedCellLineName"]))

    # ------------------------------------------------------- expression, selected columns only
    header = pd.read_csv(expr_path, nrows=0)
    col_for_gene: dict[str, str] = {}
    for col in header.columns[1:]:
        symbol = col.split(" (")[0]
        col_for_gene.setdefault(symbol, col)

    wanted: list[str] = []
    for panel in (RETINOID_PANEL, VDR_PANEL):
        for genes in panel.values():
            wanted.extend(genes)
    wanted.extend(HOUSEKEEPING)
    wanted.extend(LINEAGE_CONTROLS)
    wanted = sorted(set(wanted))

    present_genes = [g for g in wanted if g in col_for_gene]
    missing_genes = [g for g in wanted if g not in col_for_gene]
    usecols = [header.columns[0]] + [col_for_gene[g] for g in present_genes]

    expr = pd.read_csv(expr_path, usecols=usecols, low_memory=False)
    expr = expr.rename(columns={header.columns[0]: "ModelID"})
    expr = expr.rename(columns={col_for_gene[g]: g for g in present_genes}).set_index("ModelID")

    ewing_expr = expr.reindex([i for i in ewing_ids if i in expr.index])
    cic_expr = expr.reindex([i for i in cic_ids if i in expr.index])

    log(f"Genes requested: {len(wanted)}  present in matrix: {len(present_genes)}  "
        f"absent from matrix: {len(missing_genes)}")
    if missing_genes:
        log(f"  absent (reported, not substituted): {', '.join(missing_genes)}")
    log(f"Ewing lines with expression:    {len(ewing_expr)}")
    log(f"CIC-DUX4 lines with expression: {len(cic_expr)}  "
        f"-> {', '.join(sorted(cic_names[i] for i in cic_expr.index))}")
    log()

    # =================================================================== K-40-A0  adequacy, FIRST
    got_cic_names = {cic_names[i] for i in cic_expr.index}
    hk_present = [g for g in HOUSEKEEPING if g in expr.columns]
    a0_pass = (
        len(ewing_expr) == 24
        and len(cic_expr) == 3
        and got_cic_names == EXPECTED_CIC_LINES
        and "DUX4" in expr.columns
        and len(hk_present) >= 3
    )
    verdict["criteria"]["K-40-A0"] = {
        "description": "adequacy gate, evaluated first: the ADR-0029 cohort is the one described",
        "n_ewing": len(ewing_expr),
        "n_cic": len(cic_expr),
        "cic_lines": sorted(got_cic_names),
        "expected_cic_lines": sorted(EXPECTED_CIC_LINES),
        "DUX4_in_matrix": "DUX4" in expr.columns,
        "housekeeping_present": hk_present,
        "passes": bool(a0_pass),
        "pre_registered": True,
    }
    log(f"K-40-A0 adequacy gate: {'PASSES' if a0_pass else 'FAILS'}")
    if not a0_pass:
        log("  -> THE WHOLE RUN IS NOT EVALUABLE.  No arm is reported as a result.")
        (HERE / "sim40_verdict.json").write_text(json.dumps(verdict, indent=2))
        return 1
    log()

    # =================================================================== per-gene table
    def gene_row(gene: str) -> dict | None:
        if gene not in expr.columns:
            return None
        e = ewing_expr[gene].dropna()
        c = cic_expr[gene]
        if len(e) == 0 or c.isna().all():
            return None
        e_med = float(np.median(e))
        c_vals = [float(c.get(i, np.nan)) for i in cic_expr.index]
        c_names = [cic_names[i] for i in cic_expr.index]
        c_med = float(np.median([v for v in c_vals if not np.isnan(v)]))
        n_below = sum(1 for v in c_vals if not np.isnan(v) and v < e_med)
        return {
            "gene": gene,
            "ewing_median": round(e_med, 4),
            "ewing_n": int(len(e)),
            "ewing_min": round(float(e.min()), 4),
            "ewing_max": round(float(e.max()), 4),
            # ADR-0029: the three CIC-DUX4 values GIVEN INDIVIDUALLY, every time.
            "cic_values_individually": {n: round(v, 4) for n, v in zip(c_names, c_vals)},
            "cic_median": round(c_med, 4),
            "delta_median_cic_minus_ewing": round(c_med - e_med, 4),
            "n_cic_below_ewing_median_of_3": int(n_below),
            "cic_expressed": bool(c_med >= EXPRESSED_BAR),
            "ewing_expressed": bool(e_med >= EXPRESSED_BAR),
            "cic_at_or_below_detection_floor": int(
                sum(1 for v in c_vals if not np.isnan(v) and v <= DETECTION_FLOOR)
            ),
            # the pre-declared BRANCH-ABSENCE bar
            "meets_branch_absence_bar": bool(n_below == 3 and c_med < EXPRESSED_BAR),
        }

    def run_panel(name: str, panel: dict) -> dict:
        log("-" * 78)
        log(f"PANEL: {name}")
        log("-" * 78)
        log(f"{'gene':<10} {'Ewing med':>10} {'CIC med':>9} {'delta':>8} {'<med':>5} "
            f"{'CICexpr':>8}  CIC-DUX4 lines individually (ADR-0029)")
        out: dict[str, dict] = {}
        for group, genes in panel.items():
            for gene in genes:
                if gene in out:
                    continue
                row = gene_row(gene)
                if row is None:
                    log(f"{gene:<10}  -- not in matrix / no data (reported, not substituted)")
                    continue
                row["panel_group"] = group
                out[gene] = row
                vals = "  ".join(f"{k}={v:.3f}" for k, v in
                                 row["cic_values_individually"].items())
                flag = " **BRANCH-ABSENT**" if row["meets_branch_absence_bar"] else ""
                log(f"{gene:<10} {row['ewing_median']:>10.4f} {row['cic_median']:>9.4f} "
                    f"{row['delta_median_cic_minus_ewing']:>8.4f} "
                    f"{row['n_cic_below_ewing_median_of_3']:>5d} "
                    f"{str(row['cic_expressed']):>8}  {vals}{flag}")
        log()
        return out

    log("NOTE: every CIC-DUX4 value is printed individually, for all three lines, in every panel.")
    log("n = 3 is a DIRECTION.  Complete separation is not a probability.")
    log()

    lineage = run_panel("lineage / entity controls", {"control": LINEAGE_CONTROLS})
    hk = run_panel("housekeeping controls (K-40-C1)", {"control": HOUSEKEEPING})
    retinoid = run_panel("RETINOID axis", RETINOID_PANEL)
    vdr = run_panel("VDR axis", VDR_PANEL)

    verdict["arms"]["lineage_controls"] = lineage
    verdict["arms"]["housekeeping"] = hk
    verdict["arms"]["retinoid"] = retinoid
    verdict["arms"]["vdr"] = vdr

    # =================================================================== K-40-C1  composition
    hk_absent = [g for g, r in hk.items() if r["meets_branch_absence_bar"]]
    c1_fires = len(hk_absent) >= 1
    verdict["criteria"]["K-40-C1"] = {
        "description": "housekeeping / composition control: fires if >= 1 control is branch-absent",
        "housekeeping_meeting_branch_absence_bar": hk_absent,
        "n_scored": len(hk),
        "fires": bool(c1_fires),
        "pre_registered": True,
    }
    log(f"K-40-C1 housekeeping control: {'FIRES' if c1_fires else 'does NOT fire'} "
        f"({len(hk_absent)}/{len(hk)} controls branch-absent)")
    if c1_fires:
        log("  -> EVERY branch verdict in this run is UNINTERPRETABLE and is reported as such.")
    log()

    # =================================================================== K-40-B1 / B2  retinoid
    core_scored = {g: retinoid[g] for g in CORE_RECEPTORS if g in retinoid}
    core_absent = [g for g, r in core_scored.items() if r["meets_branch_absence_bar"]]
    core_expressed = [g for g, r in core_scored.items() if r["cic_expressed"]]
    core_above = [g for g, r in core_scored.items()
                  if r["delta_median_cic_minus_ewing"] > 0]

    b1_fires = len(core_absent) >= 3
    b2_fires = len(core_expressed) >= 3 and len(core_above) >= 2

    verdict["criteria"]["K-40-B1"] = {
        "description": ("PRIMARY KILL: the retinoid axis is not a live axis on the CIC-DUX4 branch "
                        "if >= 3 of 5 core receptors are branch-absent"),
        "core_receptors_scored": sorted(core_scored),
        "branch_absent": core_absent,
        "fires": bool(b1_fires),
        "pre_registered": True,
    }
    verdict["criteria"]["K-40-B2"] = {
        "description": ("PRE-REGISTERED REVERSAL: the branch is retinoid-COMPETENT if >= 3 of 5 core "
                        "receptors are expressed AND >= 2 sit above the Ewing median"),
        "cic_expressed": core_expressed,
        "above_ewing_median": core_above,
        "fires": bool(b2_fires),
        "pre_registered": True,
    }
    log(f"K-40-B1 primary kill: {'FIRES' if b1_fires else 'does NOT fire'} "
        f"({len(core_absent)}/{len(core_scored)} core receptors branch-absent: "
        f"{core_absent or 'none'})")
    log(f"K-40-B2 reversal:     {'FIRES' if b2_fires else 'does NOT fire'} "
        f"(expressed in CIC: {core_expressed or 'none'}; above Ewing median: {core_above or 'none'})")
    log()

    # =================================================================== K-40-D1  VDR
    vdr_row = vdr.get("VDR")
    d1_fires = bool(vdr_row and vdr_row["meets_branch_absence_bar"])
    verdict["criteria"]["K-40-D1"] = {
        "description": "VDR arm, reported SEPARATELY from the retinoid arm - two axes, never blended",
        "VDR": vdr_row,
        "fires": bool(d1_fires),
        "pre_registered": True,
    }
    log(f"K-40-D1 VDR arm: {'FIRES' if d1_fires else 'does NOT fire'}"
        + (f" (VDR CIC median {vdr_row['cic_median']:.4f} vs Ewing {vdr_row['ewing_median']:.4f})"
           if vdr_row else " (VDR not scorable)"))
    log()

    # =================================================================== K-40-E1  CRISPR block
    crispr_header = pd.read_csv(crispr_path, nrows=0)
    crispr_ids = set(pd.read_csv(crispr_path, usecols=[crispr_header.columns[0]])
                     [crispr_header.columns[0]].tolist())
    cic_in_crispr = sorted(cic_names[i] for i in cic_ids if i in crispr_ids)
    ewing_in_crispr = [i for i in ewing_ids if i in crispr_ids]
    e1_fires = len(cic_in_crispr) == 0
    verdict["criteria"]["K-40-E1"] = {
        "description": ("CRISPR block, asked from the POSITIVE side: enumerate which CIC-DUX4 lines "
                        "are in the CRISPR matrix at all"),
        "cic_lines_in_crispr_matrix": cic_in_crispr,
        "n_cic_in_crispr": len(cic_in_crispr),
        "n_ewing_in_crispr": len(ewing_in_crispr),
        "total_lines_in_crispr_matrix": len(crispr_ids),
        "fires": bool(e1_fires),
        "is_a_block_not_a_biological_kill": True,
        "searched": ["DepMap 24Q4 CRISPRGeneEffect.csv (Chronos), enumerated in full"],
        "not_searched": ["Project Score / Sanger", "BioGRID ORCS", "GEO custom CRISPR screens",
                         "bioRxiv preprint screens"],
        "named_access_blocks": ["DepMap PRISM", "CTRP", "depmap.org/portal/api (bot verification)"],
        "pre_registered": True,
    }
    log(f"K-40-E1 CRISPR block: {'FIRES' if e1_fires else 'does NOT fire'} - "
        f"{len(cic_in_crispr)} of 3 CIC-DUX4 lines and {len(ewing_in_crispr)} of 24 Ewing lines are "
        f"in the {len(crispr_ids)}-line CRISPR matrix")
    log("  This is a BLOCK, not a biological kill (ADR-0026).  Searched: DepMap 24Q4 CRISPR, "
        "enumerated in full.")
    log("  NOT searched: Project Score/Sanger, BioGRID ORCS, GEO custom screens, bioRxiv.")
    log("  Named access blocks: DepMap PRISM, CTRP, depmap.org/portal/api.")
    log()

    # =================================================================== summary
    log("=" * 78)
    log("SUMMARY")
    log("=" * 78)
    all_absent = sorted(
        [g for g, r in retinoid.items() if r["meets_branch_absence_bar"]]
        + [g for g, r in vdr.items() if r["meets_branch_absence_bar"]]
    )
    log(f"Genes meeting the BRANCH-ABSENCE bar across both axes ({len(all_absent)}): "
        f"{', '.join(all_absent) or 'none'}")
    log(f"Housekeeping controls meeting it: {len(hk_absent)}/{len(hk)} "
        f"({', '.join(hk_absent) or 'none'}) - the ADR-0029 discipline")
    verdict["summary"] = {
        "branch_absent_genes_both_axes": all_absent,
        "n_branch_absent": len(all_absent),
        "housekeeping_branch_absent": hk_absent,
        "interpretable": not c1_fires,
    }

    (HERE / "sim40_verdict.json").write_text(json.dumps(verdict, indent=2))
    log()
    log("Wrote sim40_verdict.json")
    log("Research simulation only. Not medical advice, not a diagnosis, not about any individual.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
