#!/usr/bin/env python3
"""
Sim 43 — The surfaceome branch split: do V4's BRIDGE-INDEPENDENT routes have a target on the
         CIC-DUX4 branch at all?
=============================================================================================
2026-12-27, written for the cross-vector comparison (`simulation-output/vector-comparison.md`),
NOT for a nightly lane.  Branch: AmmarArnt/vector-comparison.

WHY THIS RUN EXISTS
-------------------
Night 15 (`v4-summary-v6.md` section 13) recorded a design and did not run it:

  `L-V4-SURFACEOME-SPLIT` -- "branch-split of surface targets (`CD276`, the GD2-synthesis
  enzymes, `STEAP1`, `PRAME`, `ENPP1`) across 24 Ewing vs 3 CIC-DUX4 DepMap lines"
  Status: **NOT RUN**.  Kill criterion as recorded: "The three CIC-DUX4 lines do NOT fall below
  the Ewing median".  Pre-registration requirements stated in advance: three CIC values listed
  individually (ADR-0029); estimator, thresholds and pseudocount declared in the script before
  the computation (ADR-0030); and the assay named for every cohort, with `n_both` for any
  expression-to-CRISPR join (ADR-0031).

It is the single most decision-relevant unrun computation for the question the cross-vector
comparison asks, and that is why it is run here rather than left for a nightly lane.  After the
night-15 MHC-I bridge downgrade, the V4 routes that rank highest are precisely the ones that
need NEITHER a resolved driver NOR a restored class I:

  CLIN-1  missing-self / activating-ligand NK engagement  -- needs NKG2D + DNAM-1 LIGAND DENSITY
  CLIN-3  GD2-directed ADCC (dinutuximab beta)            -- needs GD2 on the cell surface
  CLIN-5  allogeneic NK / CAR-NK (GD2, IL1RAP, MCAM, EphA2) -- needs one of those surface targets
  `L-V4-GDT-GD2`  Vdelta2 gammadelta-T MHC-independent ADCC against GD2+ Ewing -- needs GD2

EVERY ONE of those premises is an EWING / P1 premise.  Not one has ever been checked on the
CIC-DUX4 branch, which carries one of the two joint-highest driver posteriors (D1 0.311 vs
D4 0.306, overlapping 90% CIs).  Under ADR-0029 a target claimed from the pooled DepMap
"round-cell" cohort is an EWING claim until it is split, and on seven consecutive lane-claimed
genes the split has gone AGAINST the CIC branch (KMO, QPRT, ENPP3, ENPP1, ENTPD1, SLFN11, ALPL).
So the prior that these surface targets transfer is NOT neutral -- it is poor, and it has never
been measured.

WHAT THIS RUN CANNOT DO, STATED UP FRONT AND NOT AT THE END
-----------------------------------------------------------
  * GD2 IS A GLYCOLIPID, NOT A GENE.  There is no `GD2` row in any expression matrix.  This run
    reads the BIOSYNTHETIC ENZYMES (`ST8SIA1` GD3 synthase, `B4GALNT1` GM2/GD2 synthase) and the
    CONSUMING enzyme (`B3GALT4`, GD1b synthase).  That is a TWO-STEP PROXY: transcript -> enzyme
    -> glycolipid -> surface density.  A negative here is evidence that the branch cannot build
    the antigen; a positive here is NOT evidence that the antigen is on the surface.  The
    asymmetry is real and is carried in every verdict below.
  * It CANNOT measure surface protein for ANYTHING.  Every number is transcript.  `protocol-v5`
    section 9 item 5 already states that every MHC-I claim in this repository is transcript or
    chromatin; the same is true of every surface target here.  No flow cytometry, no
    immunohistochemistry, no immunopeptidome.
  * It CANNOT test dependency or sensitivity.  `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR
    matrix (`L-D1-CRISPR-N0`, 0.99, confirmed in Cell Model Passport on night 16).  This run
    reads NO CRISPR gene-effect value and makes NO expression-to-CRISPR join, so ADR-0031's
    `n_both` requirement is satisfied vacuously and is recorded as such rather than skipped.
  * n = 3 IS A DIRECTION.  Complete separation at 24-vs-3 has an attainable one-sided floor of
    p = 3.4e-4, which means COMPLETE SEPARATION and not a precise probability.  No p-value is
    computed or quoted anywhere in this run.
  * ADR-0032 BINDS: one of the three CIC-DUX4 lines (`ACH-000772` / `TE441T` / RRID
    `CVCL_1754`) carries a CONTESTED disease label -- DepMap says `CIC-DUX4 Sarcoma`,
    Cellosaurus says Rhabdomyosarcoma.  Night 16 put that to a pre-registered discharge
    criterion and it fired in DepMap's favour (DepMap's own fusion table carries
    `ACH-000772` -> `CIC--DUX4`, 9 junction reads / 20 spanning fragments) -- DISCHARGED, NOT
    RESOLVED, because the check sits inside DepMap.  The per-line values below are therefore
    always given individually so a reader can see whether any verdict depends on that one line.

THIS IS NOT A TREATMENT RECOMMENDATION, NOT A DIAGNOSIS, NOT A TESTING RECOMMENDATION, AND NOT
ABOUT ANY INDIVIDUAL (SCOPE.md).  Research simulation / hypothesis generation only.  Nothing
here says anybody should receive, seek, or avoid any antibody, cell product or trial.

=============================================================================================
FREE CHOICES, DECLARED BEFORE THE RUN (ADR-0030 section 1).  A different choice is A DIFFERENT
QUANTITY, not a failed reproduction.
=============================================================================================

ESTIMATOR
  * Per-group central tendency: MEDIAN over cell lines within a branch.  Named explicitly:
    `median` over the 24 Ewing lines, `median` over the 3 CIC-DUX4 lines.  Chosen to match
    Sim 40 and Sim 41 EXACTLY so these numbers are comparable to them.  `mean`/`mean` is a
    different quantity (the night 8/9/10 lesson, ADR-0030).
  * Contrast statistic: ARITHMETIC DIFFERENCE OF MEDIANS on the native log2(TPM+1) scale,
    `delta = median_CIC - median_Ewing`.  The DepMap matrix is ALREADY log-transformed, so
    there is NO PSEUDOCOUNT and NO FOLD CHANGE computed anywhere in this script.  Stated so a
    later night does not go looking for one and does not compare against one (the night-11
    `L-RC-PSEUDOCOUNT` clarification).
  * Rank statistic: per gene, `n_CIC_below_Ewing_median` out of 3 -- the ADR-0029 primitive.
  * Panel statistic: MEDIAN over the per-gene CIC-DUX4 branch medians within a panel.  Named
    because a panel-level verdict is a second aggregation and ADR-0030 requires both to be
    declared, not just the first.

THRESHOLDS, each with its calibration anchor
  * EXPRESSED bar: log2(TPM+1) >= 1.0 (i.e. >= 1 TPM).  Anchor: the same 1 TPM / 1 CPM floor
    used by Sims 29, 32, 34, 36, 40 and 41; carried UNCHANGED so this run is comparable.
  * ASSAY DETECTION FLOOR: log2(TPM+1) <= 0.1.  Anchor: DepMap 24Q4 reports undetected genes as
    exactly 0.0; 0.1 leaves one bin of headroom.  Carried unchanged from Sims 40 and 41.
  * BRANCH-ABSENCE bar (the ADR-0029 pattern): all 3 CIC-DUX4 lines strictly below the Ewing
    median AND the CIC-DUX4 median below the EXPRESSED bar.  Carried unchanged from Sims 40/41.
  * SPECIFICITY bar: a gene called branch-absent is BRANCH-INFORMATIVE only if STRICTLY FEWER
    THAN 50% of the 24 Ewing expression lines (i.e. <= 11 of 24) ALSO sit below the EXPRESSED
    bar.  *** SITED ON AN ABSOLUTE THRESHOLD, NEVER ON THE COMPARATOR'S MAX/MIN. *** That is
    night 16's threshold disclosure NINETEEN applied in advance: under leave-one-out exactly
    one of 24 lines can exceed the max of the other 23, so a prevalence criterion sited on an
    extremum is pinned at 1/24 and cannot fail whatever the data say.  Declared here, before
    the computation, precisely because that is the choice that must not be made afterwards.
  * HOUSEKEEPING CONTROL: 0 of the 5 control genes (ACTB, GAPDH, TBP, RPL13A, PPIA) may meet
    the BRANCH-ABSENCE bar.  Anchor: night 9, Sim 40 and Sim 41, where 0/5 did.  If any control
    fires, the branch signal is read depth / normalisation and NOT biology.

WHAT THE SCRIPT DOES WITH VALUES AT OR BELOW THE DETECTION FLOOR
  Reported verbatim as the number DepMap serves, counted toward "at the floor", and excluded
  from no statistic (all statistics here are additive on the log scale, so the floor needs no
  special handling).  NOT imputed, NOT dropped, NOT pseudocounted.

=============================================================================================
KILL CRITERIA, PRE-REGISTERED.  Stated here, before the computation, not after.
=============================================================================================

K-43-A0  ADEQUACY GATE, EVALUATED FIRST (protocol-v5 section 6.1: Sim 35's gate failed on a bar
         unreachable by construction, so its numbers supported no verdict).  Requires:
           (i)   exactly 24 lines labelled `Ewing Sarcoma` and exactly 3 labelled
                 `CIC-DUX4 Sarcoma` in `Model.csv`.`OncotreeSubtype` WITH a row in the
                 expression matrix, the three being TE441T, NCCCDS1X1C1, NCCCDS1X3C1;
           (ii)  the lineage controls reproducing Sims 40/41: ETV4 delta > 0, NKX2-2 delta < 0;
           (iii) every DECISION-CRITICAL gene present in the matrix -- `ST8SIA1`, `B4GALNT1`
                 (K-43-B1), the seven ligand-panel genes (K-43-C1), the five housekeeping
                 controls (K-43-D1), and `ETV4` + `NKX2-2` (the direction check itself).
         *** The gate is DELIBERATELY NOT "every panel gene present". *** A gene can be absent
         from the 24Q4 PROTEIN-CODING expression matrix for reasons that have nothing to do
         with this tumour -- `DUX4` sits in the D4Z4 macrosatellite repeat and is routinely
         absent or unquantifiable in short-read protein-coding matrices (the same class of
         problem as PMID 24950227).  Aborting the whole run on a decoration gene would be a
         bar unreachable by construction, which is exactly the Sim 35 failure.  So: any
         NON-decision-critical panel gene absent from the matrix is reported as
         `NOT IN THE 24Q4 PROTEIN-CODING EXPRESSION MATRIX` and excluded from every statistic
         -- *** NEVER read as zero, NEVER read as absent from the tumour. ***  Declared in
         this form BEFORE the run so the distinction cannot be drawn after seeing which genes
         happen to be missing.
         FAILS -> the whole run is NOT EVALUABLE and no arm is reported as a result.

K-43-B1  THE GD2 GATE -- the one that decides `L-V4-GDT-GD2` and bounds CLIN-3/CLIN-5.
         FIRES if the GD2 BIOSYNTHETIC route is branch-absent: BOTH `ST8SIA1` AND `B4GALNT1`
         meet the BRANCH-ABSENCE bar.
         FIRES   -> the CIC-DUX4 branch cannot build GD2, so every GD2-directed route
                    (CLIN-3 dinutuximab ADCC, the GD2 arm of CLIN-5, `L-V4-GDT-GD2` gammadelta-T
                    ADCC) is UNSUPPORTED on roughly half the driver posterior, and must be
                    written as an EWING-BRANCH route and not a fusion-agnostic one.
         DOES NOT FIRE -> the synthases are present on the branch.  This does NOT establish
                    that GD2 is on the surface (see "WHAT THIS RUN CANNOT DO"); it removes one
                    specific way the route could have been dead.

K-43-C1  THE ACTIVATING-LIGAND GATE -- the one that decides CLIN-1, V4's top-ranked route.
         Panel: NKG2D ligands `ULBP1`, `ULBP2`, `ULBP3`, `MICA`, `MICB` + DNAM-1 ligands
         `PVR`, `NECTIN2`.  FIRES if the panel is branch-absent: the PANEL statistic (median of
         the seven per-gene CIC-DUX4 medians) is below the EXPRESSED bar AND >= 5 of the 7
         genes individually meet the BRANCH-ABSENCE bar.
         FIRES   -> CLIN-1's corrected premise (PMIDs 18657862, 21191066: NK killing of
                    round-cell lines is driven by NKG2D + DNAM-1 ligand DENSITY and is merely
                    threshold-GATED by class I) does not hold on the CIC-DUX4 branch, and V4's
                    only bridge-independent framework route becomes branch-contingent too.
         DOES NOT FIRE -> the ligands are present as transcript on both branches, which is the
                    single most load-bearing thing this run could return for the comparison.

K-43-D1  HOUSEKEEPING / DEPTH CONTROL.  FIRES if ANY of the 5 housekeeping genes meets the
         BRANCH-ABSENCE bar.  FIRES -> every branch verdict in this run is NOT EVALUABLE,
         because the signal is read depth or normalisation rather than biology.
         (Evaluated immediately after K-43-A0 and before any biological verdict is printed.)

K-43-E1  SPECIFICITY, on an ABSOLUTE threshold.  For every gene this run calls branch-absent,
         FIRES if >= 12 of the 24 Ewing lines ALSO sit below the EXPRESSED bar for that gene.
         FIRES   -> that gene is low across ROUND-CELL SARCOMA GENERALLY and is NOT a branch
                    difference.  This is exactly the correction night 16 had to make to `CDK6`,
                    where the EWING median (0.2985) was itself below the expressed bar; it is
                    pre-registered here so the same mistake cannot be made twice.
         DOES NOT FIRE -> the branch-absence call is informative for that gene.

K-43-F1  CLASS-I THRESHOLD CONTEXT (reported, NOT a lead).  Per PMID 21191066 the NK route is
         threshold-gated by class I, so the class-I panel is read ALONGSIDE the ligand panel to
         say which side of that gate each branch sits on.  NO criterion fires on it: the
         repository already carries `L-D1-MHCI` at 0.90 (CORROBORATED, 2 nights) and this run
         cannot and does not add a third night to it.  Declared as CONTEXT so that it cannot
         later be quoted as an independent night on `L-D1-MHCI`.  *** This arm produces NO
         confidence and NO register row. ***

=============================================================================================
"""

import hashlib
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
MODEL_CSV = DATA / "Model.csv"
EXPR_CSV = DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"

EWING_SUBTYPE = "Ewing Sarcoma"
CIC_SUBTYPE = "CIC-DUX4 Sarcoma"
EXPECTED_CIC_LINES = {"TE441T", "NCCCDS1X1C1", "NCCCDS1X3C1"}

EXPRESSED_BAR = 1.0
DETECTION_FLOOR = 0.1
SPECIFICITY_MAX_EWING_BELOW_BAR = 11  # strictly fewer than 50% of 24

# ----------------------------------------------------------------- panels, declared in advance
# GD2 route.  GD2 is a GLYCOLIPID; these are its synthases and the enzyme that consumes it.
GD2_SYNTH = ["ST8SIA1", "B4GALNT1"]          # build GD3 then GD2
GD2_CONSUME = ["B3GALT4"]                     # GD2 -> GD1b, i.e. HIGH here lowers GD2
GD2_UPSTREAM = ["ST3GAL5"]                    # GM3 synthase, the substrate supply
# Activating ligands -- the CLIN-1 premise.
NKG2D_LIGANDS = ["ULBP1", "ULBP2", "ULBP3", "MICA", "MICB"]
DNAM1_LIGANDS = ["PVR", "NECTIN2"]
LIGAND_PANEL = NKG2D_LIGANDS + DNAM1_LIGANDS
# Antibody / CAR / TCR surface targets named in V4's CLIN-3 / CLIN-5 and the night-15 design.
SURFACE_TARGETS = ["CD276", "STEAP1", "PRAME", "ENPP1", "IL1RAP", "MCAM", "EPHA2", "L1CAM"]
# Class-I context only (K-43-F1).  NOT a lead, NOT a night on `L-D1-MHCI`.
CLASS_I = ["HLA-A", "HLA-B", "HLA-C", "B2M", "HLA-E", "TAP1", "NLRC5"]
HOUSEKEEPING = ["ACTB", "GAPDH", "TBP", "RPL13A", "PPIA"]
LINEAGE_CONTROLS = ["ETV4", "NKX2-2", "CD99", "DUX4"]

PANELS = {
    "gd2_biosynthesis": GD2_SYNTH + GD2_CONSUME + GD2_UPSTREAM,
    "activating_ligands": LIGAND_PANEL,
    "surface_targets": SURFACE_TARGETS,
    "class_i_context": CLASS_I,
    "housekeeping_control": HOUSEKEEPING,
    "lineage_control": LINEAGE_CONTROLS,
}
ALL_GENES = sorted({g for p in PANELS.values() for g in p})

# Decision-critical genes: their absence makes an arm unevaluable, so K-43-A0 requires them.
# Everything else absent from the matrix is reported as NOT MEASURABLE, never as zero.
DECISION_CRITICAL = sorted(set(GD2_SYNTH) | set(LIGAND_PANEL) | set(HOUSEKEEPING)
                           | {"ETV4", "NKX2-2"})

LOG_LINES: list[str] = []


def log(msg: str = "") -> None:
    print(msg)
    LOG_LINES.append(msg)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    verdict: dict = {"sim": 43, "date": "2026-12-27", "criteria": {}}

    log("=" * 94)
    log("Sim 43 — surfaceome branch split (24 Ewing vs 3 CIC-DUX4, DepMap 24Q4 EXPRESSION)")
    log("=" * 94)
    log("")
    log("Inputs — sha256 computed in THIS session from the bytes on disk (ADR-0027); no")
    log("checksum was copied from any landing page.")
    for p in (MODEL_CSV, EXPR_CSV):
        if not p.exists():
            log(f"  MISSING: {p}")
            return 2
        log(f"  {p.name}  bytes={p.stat().st_size}  sha256={sha256(p)}")
    log("")

    # ------------------------------------------------------------------ cohort, from Model.csv
    model = pd.read_csv(MODEL_CSV, low_memory=False)
    log(f"Model.csv rows={len(model)}  (the LABELLING resource and field, named per ADR-0032:")
    log("  DepMap 24Q4 Public `Model.csv`, column `OncotreeSubtype`)")

    labelled = {
        "ewing": model.loc[model["OncotreeSubtype"] == EWING_SUBTYPE, "ModelID"].tolist(),
        "cic": model.loc[model["OncotreeSubtype"] == CIC_SUBTYPE, "ModelID"].tolist(),
    }
    log(f"  labelled `{EWING_SUBTYPE}`   : {len(labelled['ewing'])}")
    log(f"  labelled `{CIC_SUBTYPE}`: {len(labelled['cic'])}")
    log("")

    # ----------------------------------------------- expression matrix, only the columns needed
    log("Reading the expression header to resolve gene column names (DepMap writes")
    log("`SYMBOL (ENTREZ)`), then re-reading ONLY the resolved columns.")
    header = pd.read_csv(EXPR_CSV, nrows=0)
    first_col = header.columns[0]
    sym2col: dict[str, str] = {}
    for col in header.columns[1:]:
        sym = col.split(" (")[0]
        if sym in ALL_GENES and sym not in sym2col:
            sym2col[sym] = col
    missing = [g for g in ALL_GENES if g not in sym2col]
    missing_critical = [g for g in DECISION_CRITICAL if g not in sym2col]
    log(f"  panel genes resolved: {len(sym2col)}/{len(ALL_GENES)}")
    if missing:
        log(f"  NOT IN THE 24Q4 PROTEIN-CODING EXPRESSION MATRIX: {missing}")
        log("    -> reported as NOT MEASURABLE and excluded from every statistic. NEVER read")
        log("       as zero and NEVER read as absent from the tumour (declared pre-run).")
    if missing_critical:
        log(f"  *** DECISION-CRITICAL genes missing: {missing_critical} ***")

    expr = pd.read_csv(EXPR_CSV, usecols=[first_col] + list(sym2col.values()))
    expr = expr.rename(columns={first_col: "ModelID", **{v: k for k, v in sym2col.items()}})
    expr = expr.set_index("ModelID")
    log(f"  expression rows (cell lines with expression): {len(expr)}")
    log("")

    ewing = [m for m in labelled["ewing"] if m in expr.index]
    cic = [m for m in labelled["cic"] if m in expr.index]
    name_of = dict(zip(model["ModelID"], model["StrippedCellLineName"]))
    cic_names = [name_of.get(m, m) for m in cic]

    log("ADR-0031 — the ASSAY is named, and the cohort is whatever survives the join:")
    log(f"  Ewing     : {len(labelled['ewing'])} labelled -> {len(ewing)} in the 24Q4 EXPRESSION matrix")
    log(f"  CIC-DUX4  : {len(labelled['cic'])} labelled -> {len(cic)} in the 24Q4 EXPRESSION matrix")
    log("  CRISPR    : NOT READ. No expression-to-CRISPR join is made anywhere in this run, so")
    log("              ADR-0031's `n_both` requirement is satisfied VACUOUSLY (n_both is not")
    log("              defined because there is no join). The standing constraint is unchanged:")
    log("              Sim 40 found 24 expression / 27 CRISPR / 17 BOTH on the Ewing branch and")
    log("              `n = 0` CIC-DUX4 lines in the CRISPR matrix (`L-D1-CRISPR-N0`).")
    log(f"  CIC-DUX4 lines, named individually (ADR-0029): {cic_names}")
    log("")

    # ----------------------------------------------------------------- K-43-A0 ADEQUACY, FIRST
    log("-" * 94)
    log("K-43-A0 — ADEQUACY GATE, EVALUATED FIRST")
    log("-" * 94)
    a0_checks = {
        "ewing_n_is_24": len(ewing) == 24,
        "cic_n_is_3": len(cic) == 3,
        "cic_lines_as_expected": set(cic_names) == EXPECTED_CIC_LINES,
        "decision_critical_genes_present": not missing_critical,
    }

    def med(ids: list[str], gene: str) -> float:
        return float(expr.loc[ids, gene].median())

    if a0_checks["decision_critical_genes_present"]:
        etv4_delta = med(cic, "ETV4") - med(ewing, "ETV4")
        nkx_delta = med(cic, "NKX2-2") - med(ewing, "NKX2-2")
        a0_checks["lineage_ETV4_delta_positive"] = etv4_delta > 0
        a0_checks["lineage_NKX2-2_delta_negative"] = nkx_delta < 0
        log(f"  lineage control ETV4   delta = {etv4_delta:+.4f} (require > 0, Sims 40/41)")
        log(f"  lineage control NKX2-2 delta = {nkx_delta:+.4f} (require < 0, Sims 40/41)")
    for k, v in a0_checks.items():
        log(f"  {k:34s} {'PASS' if v else 'FAIL'}")
    a0_pass = all(a0_checks.values())
    verdict["criteria"]["K-43-A0"] = {"checks": a0_checks, "pass": a0_pass,
                                      "not_in_expression_matrix": missing,
                                      "cic_lines": cic_names,
                                      "n_ewing_expression": len(ewing),
                                      "n_cic_expression": len(cic)}
    log(f"  => K-43-A0 {'PASSES' if a0_pass else 'FAILS'}")
    if not a0_pass:
        log("")
        log("  *** THE RUN IS NOT EVALUABLE. No arm is reported as a result and the bar is NOT")
        log("      lowered (the Sim 35 / Sim 41 precedent). ***")
        (HERE / "sim43_verdict.json").write_text(json.dumps(verdict, indent=2))
        (HERE / "run_log.txt").write_text("\n".join(LOG_LINES) + "\n")
        return 1
    log("")

    # ------------------------------------------------------------------------ per-gene table
    rows = []
    for panel, genes in PANELS.items():
        for g in genes:
            if g not in expr.columns:
                continue
            ew_vals = expr.loc[ewing, g]
            cic_vals = [float(expr.loc[m, g]) for m in cic]
            ew_med = float(ew_vals.median())
            cic_med = float(pd.Series(cic_vals).median())
            rows.append({
                "panel": panel,
                "gene": g,
                "ewing_median": ew_med,
                "ewing_min": float(ew_vals.min()),
                "ewing_max": float(ew_vals.max()),
                "ewing_n_below_expressed_bar": int((ew_vals < EXPRESSED_BAR).sum()),
                "ewing_n_at_floor": int((ew_vals <= DETECTION_FLOOR).sum()),
                "cic_median": cic_med,
                "cic_values": cic_vals,
                "delta_median": cic_med - ew_med,
                "n_cic_below_ewing_median": int(sum(v < ew_med for v in cic_vals)),
                "cic_expressed": cic_med >= EXPRESSED_BAR,
                "branch_absent": (all(v < ew_med for v in cic_vals)
                                  and cic_med < EXPRESSED_BAR),
            })
    tab = pd.DataFrame(rows)
    tab.to_csv(HERE / "sim43_per_gene.csv", index=False)

    for panel in PANELS:
        sub = tab[tab["panel"] == panel]
        if sub.empty:
            continue
        log("-" * 94)
        log(f"PANEL: {panel}")
        log("-" * 94)
        log(f"  {'gene':10s} {'EwMed':>8s} {'EwMin':>8s} {'EwMax':>8s} {'CICmed':>8s} "
            f"{'delta':>8s} {'<med':>5s} {'expr':>5s} {'ABSENT':>7s}   CIC values individually")
        for _, r in sub.iterrows():
            vals = " / ".join(f"{v:.4f}" for v in r["cic_values"])
            log(f"  {r['gene']:10s} {r['ewing_median']:8.4f} {r['ewing_min']:8.4f} "
                f"{r['ewing_max']:8.4f} {r['cic_median']:8.4f} {r['delta_median']:+8.4f} "
                f"{r['n_cic_below_ewing_median']:3d}/3 "
                f"{'Y' if r['cic_expressed'] else 'N':>5s} "
                f"{'YES' if r['branch_absent'] else 'no':>7s}   {vals}")
        log("")

    def grow(gene: str):
        m = tab[tab["gene"] == gene]
        return None if m.empty else m.iloc[0]

    # ------------------------------------------------------- K-43-D1 housekeeping, before verdicts
    log("-" * 94)
    log("K-43-D1 — HOUSEKEEPING / DEPTH CONTROL (evaluated before any biological verdict)")
    log("-" * 94)
    hk = tab[tab["panel"] == "housekeeping_control"]
    hk_fired = [r["gene"] for _, r in hk.iterrows() if r["branch_absent"]]
    log(f"  housekeeping genes meeting the BRANCH-ABSENCE bar: {len(hk_fired)}/5 {hk_fired}")
    d1 = len(hk_fired) > 0
    verdict["criteria"]["K-43-D1"] = {"fired": d1, "genes": hk_fired}
    log(f"  => K-43-D1 {'FIRES — everything below is NOT EVALUABLE' if d1 else 'does NOT fire'}")
    if d1:
        (HERE / "sim43_verdict.json").write_text(json.dumps(verdict, indent=2))
        (HERE / "run_log.txt").write_text("\n".join(LOG_LINES) + "\n")
        return 1
    log("")

    # ----------------------------------------------------------------------- K-43-B1 the GD2 gate
    log("-" * 94)
    log("K-43-B1 — THE GD2 GATE  (decides `L-V4-GDT-GD2`; bounds CLIN-3 and the GD2 arm of CLIN-5)")
    log("-" * 94)
    st8 = grow("ST8SIA1")
    b4g = grow("B4GALNT1")
    b1 = bool(st8["branch_absent"] and b4g["branch_absent"])
    for r in (st8, b4g):
        log(f"  {r['gene']:10s} CIC = {' / '.join(f'{v:.4f}' for v in r['cic_values'])}  "
            f"(median {r['cic_median']:.4f}, Ewing median {r['ewing_median']:.4f}, "
            f"delta {r['delta_median']:+.4f}) branch-absent={bool(r['branch_absent'])}")
    b3g = grow("B3GALT4")
    log(f"  {b3g['gene']:10s} CIC = {' / '.join(f'{v:.4f}' for v in b3g['cic_values'])}  "
        f"(the CONSUMING enzyme: HIGH here LOWERS surface GD2) delta {b3g['delta_median']:+.4f}")
    verdict["criteria"]["K-43-B1"] = {
        "fired": b1,
        "ST8SIA1": {"cic_values": st8["cic_values"], "ewing_median": st8["ewing_median"],
                    "branch_absent": bool(st8["branch_absent"])},
        "B4GALNT1": {"cic_values": b4g["cic_values"], "ewing_median": b4g["ewing_median"],
                     "branch_absent": bool(b4g["branch_absent"])},
    }
    log(f"  => K-43-B1 {'FIRES' if b1 else 'does NOT fire'}")
    log("")

    # ------------------------------------------------------------- K-43-C1 the activating-ligand gate
    log("-" * 94)
    log("K-43-C1 — THE ACTIVATING-LIGAND GATE  (decides CLIN-1, V4's top-ranked route)")
    log("-" * 94)
    lig = tab[tab["panel"] == "activating_ligands"]
    panel_stat = float(lig["cic_median"].median())
    n_absent = int(lig["branch_absent"].sum())
    c1 = bool(panel_stat < EXPRESSED_BAR and n_absent >= 5)
    log(f"  PANEL statistic (median of the 7 per-gene CIC medians) = {panel_stat:.4f} "
        f"(expressed bar {EXPRESSED_BAR})")
    log(f"  genes individually meeting the BRANCH-ABSENCE bar: {n_absent}/7 "
        f"{[r['gene'] for _, r in lig.iterrows() if r['branch_absent']]}")
    log(f"  require BOTH panel < {EXPRESSED_BAR} AND >= 5/7 branch-absent for K-43-C1 to fire")
    verdict["criteria"]["K-43-C1"] = {
        "fired": c1, "panel_statistic": panel_stat, "n_branch_absent": n_absent,
        "per_gene": {r["gene"]: {"cic_values": r["cic_values"],
                                 "ewing_median": r["ewing_median"],
                                 "delta": r["delta_median"],
                                 "branch_absent": bool(r["branch_absent"])}
                     for _, r in lig.iterrows()},
    }
    log(f"  => K-43-C1 {'FIRES' if c1 else 'does NOT fire'}")
    log("")

    # -------------------------------------------------------- K-43-E1 specificity, ABSOLUTE bar
    log("-" * 94)
    log("K-43-E1 — SPECIFICITY, on an ABSOLUTE threshold (never on the comparator's max/min)")
    log("-" * 94)
    absent_genes = tab[(tab["branch_absent"]) & (~tab["panel"].isin(
        ["housekeeping_control", "lineage_control"]))]
    e1_detail = {}
    e1_any = False
    if absent_genes.empty:
        log("  No gene outside the control panels was called branch-absent — nothing to test.")
    for _, r in absent_genes.iterrows():
        fires = int(r["ewing_n_below_expressed_bar"]) >= (SPECIFICITY_MAX_EWING_BELOW_BAR + 1)
        e1_any = e1_any or fires
        e1_detail[r["gene"]] = {
            "ewing_n_below_expressed_bar": int(r["ewing_n_below_expressed_bar"]),
            "ewing_n_at_floor": int(r["ewing_n_at_floor"]),
            "ewing_median": r["ewing_median"], "fires": fires}
        log(f"  {r['gene']:10s} Ewing lines below the expressed bar: "
            f"{int(r['ewing_n_below_expressed_bar']):2d}/24  (Ewing median {r['ewing_median']:.4f})"
            f"  => {'FIRES — low across ROUND-CELL SARCOMA GENERALLY, NOT a branch difference'
                   if fires else 'does not fire — the branch-absence call is informative'}")
    verdict["criteria"]["K-43-E1"] = {"any_fired": e1_any, "per_gene": e1_detail}
    log("")

    # --------------------------------------------------------- K-43-F1 class-I context, NOT a lead
    log("-" * 94)
    log("K-43-F1 — CLASS-I THRESHOLD CONTEXT.  *** REPORTED, NOT A LEAD.  NO CRITERION FIRES.")
    log("    This arm adds NO night to `L-D1-MHCI` (0.90, CORROBORATED on nights 5 and 10) and")
    log("    must never be quoted as one: it is the same resource family, read for context. ***")
    log("-" * 94)
    ci = tab[tab["panel"] == "class_i_context"]
    log(f"  class-I panel statistic (median of per-gene CIC medians) = "
        f"{float(ci['cic_median'].median()):.4f}   "
        f"Ewing = {float(ci['ewing_median'].median()):.4f}")
    verdict["criteria"]["K-43-F1"] = {
        "is_a_lead": False, "fires": None,
        "cic_panel_median": float(ci["cic_median"].median()),
        "ewing_panel_median": float(ci["ewing_median"].median()),
        "per_gene": {r["gene"]: {"cic_values": r["cic_values"],
                                 "ewing_median": r["ewing_median"],
                                 "delta": r["delta_median"]} for _, r in ci.iterrows()}}
    log("")

    log("=" * 94)
    log("VERDICT SUMMARY (criteria as declared; nothing re-cut)")
    log("=" * 94)
    log(f"  K-43-A0 adequacy        : PASS")
    log(f"  K-43-D1 housekeeping    : does NOT fire (0/5)")
    log(f"  K-43-B1 GD2 gate        : {'FIRES' if b1 else 'does NOT fire'}")
    log(f"  K-43-C1 ligand gate     : {'FIRES' if c1 else 'does NOT fire'}")
    log(f"  K-43-E1 specificity     : {'FIRES on >=1 gene' if e1_any else 'does not fire'}")
    log(f"  K-43-F1 class-I context : not a criterion, reported only")
    log("")
    log("  Transcript is not protein, not surface density, and not sensitivity. GD2 is a")
    log("  glycolipid and was not measured. n = 3 is a DIRECTION. NOT a treatment")
    log("  recommendation and not about any individual (SCOPE.md).")

    (HERE / "sim43_verdict.json").write_text(json.dumps(verdict, indent=2, default=float))
    (HERE / "run_log.txt").write_text("\n".join(LOG_LINES) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
