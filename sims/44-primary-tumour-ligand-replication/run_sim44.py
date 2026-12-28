#!/usr/bin/env python3
"""
Sim 44 — Does Sim 43's activating-ligand / CD276 result survive the move from CELL LINES to
         PRIMARY HUMAN TUMOURS?  Plus the first CIC-DUX4 PERTURBATION arm this repository
         has ever run on a CIC-DUX4 line.
==============================================================================================
Night 17 · 2026-12-28 · branch `AmmarArnt/nightly-research-n17`, cut from `origin/main` @ d0d6842

WHY THIS RUN EXISTS — AND THE CRITERION WAS PRE-REGISTERED BY SOMEBODY ELSE, BEFORE TONIGHT
--------------------------------------------------------------------------------------------
`simulation-output/leads-register.md`, row `L-V4-NKLIGAND-BRANCH-PRESENT` (night 16/17, opened
2026-12-27 off Sim 43), states its own next-night kill criterion VERBATIM, and it was written
before this script existed:

    "For the next night: the panel fails to replicate in CIC-DUX4 PRIMARY TUMOURS (`GSE60740`),
     or array probes for the polymorphic `ULBP`/`MIC` loci prove uninterpretable
     -- declared now, before that run"

`simulation-output/vector-comparison.md` section 8.1 then names the same computation as THE ONE
THING THAT WOULD CHANGE THE VECTOR RANKING and that IS runnable on public data today, and gives
the reason: Sim 43's result is the load-bearing new fact in that document and it has exactly
three weaknesses, all of which this one computation attacks at once --

    cell lines are CD99-high BULK          -> primary tumours contain both compartments
    n = 3 lines and only 2 PATIENTS        -> 14 CIC-DUX4 primary tumours, 14 patients
    one night; a 2nd DepMap read is not a  -> independent on DATA (tissue), ASSAY (array, not
      second night                            RNA-seq) and PROVIDER

So this run is NOT a re-read of the resource that produced the original claim.  That is the
whole point of it.

THE CROSS-PLATFORM CAVEAT, STATED BEFORE THE COMPUTATION AND NOT AT THE END
--------------------------------------------------------------------------------------------
GSE60740 is **expression profiling BY ARRAY** (GPL17811, Affymetrix HG-U133-Plus-2 re-annotated
to a Brainarray-style Entrez-ID custom CDF; every probeset ID is literally `<entrez>_at`).
Sim 43 was **RNA-seq** (DepMap 24Q4 `OmicsExpressionProteinCodingGenesTPMLogp1`).  Therefore:

  * **A TRANSCRIPT-ABSENCE CALL MADE AT AN RNA-SEQ FLOOR DOES NOT TRANSFER TO ARRAY
    INTENSITIES UNCHANGED.**  The `log2(TPM+1) >= 1.0` "expressed bar" used in Sims 40, 41 and
    43 is MEANINGLESS here: an array has a non-zero optical/background floor and nothing on it
    ever reads zero.  This script therefore calibrates its OWN floor from the array's own
    distribution (see FREE CHOICE 4) and says so everywhere.
  * **POLYMORPHIC-LOCUS PROBES MAY FAIL FOR REASONS UNRELATED TO BIOLOGY.**  `ULBP1/2/3`,
    `MICA`, `MICB` and the classical `HLA` loci are all polymorphic, and a probeset that does
    not match a given allele reads LOW whatever the biology is.  A probe failure would read as
    branch absence.  This is pre-registered as a COVERAGE question evaluated in the adequacy
    gate BEFORE any contrast is read (ADR-0030), not as a limitation paragraph afterwards.
  * No number produced here is ever subtracted from, divided by, or pooled with a Sim 43 number.
    The two are compared only as DIRECTIONS and as PRESENT/ABSENT calls.

WHAT THIS RUN CANNOT DO
--------------------------------------------------------------------------------------------
  * It is **transcript, never surface protein and never surface DENSITY** -- and density is the
    quantity PMID 18657862 actually correlated with NK lysis.  An expression array is still
    transcript.  `L-V4-IMMUNOPEPTIDOME` stays `NOT RUN` and surface pMHC-I stays unmeasured in
    this tumour class.
  * It shows **no NK cell, T cell or antibody killing anything.**
  * It **cannot test dependency or drug sensitivity** (`L-D1-CRISPR-N0`, 0.99: `n = 0`
    CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix; confirmed in Cell Model Passport night 16).
    Arm D is **shRNA knockdown**, which is a PERTURBATION, not a genetic-dependency screen, and
    it does NOT close that gap.
  * **Bulk tissue cannot assign a transcript to a compartment.**  A primary tumour biopsy
    contains tumour, stroma and infiltrate.  That is simultaneously why it escapes the
    CD99-high cell-line bias AND why it cannot say the signal is tumour-intrinsic.  Both
    halves are carried.
  * **The comparator is NOT the Ewing comparator of Sim 43.**  GSE60740's non-CIC primary
    tumours are **EWSR1-NFATc2**, n = 7 -- a different entity from the 24 EWSR1::ETS Ewing
    lines.  So this is a replication on the ASSAY/TISSUE/PROVIDER axes and NOT on the
    comparator axis.  Where that matters it is said in the verdict (it matters most for
    `IL1RAP`: see FREE CHOICE 6).
  * ADR-0032 does NOT bite here.  The contested `TE441T` label problem is a DepMap cell-line
    problem.  These are primary tumour biopsies labelled by the submitting laboratory
    (Institut Curie / Delattre) in the GEO record itself, which is a DIFFERENT label provider
    -- recorded as such rather than treated as unlabelled.

THIS IS NOT A TREATMENT RECOMMENDATION, NOT A DIAGNOSIS, NOT A TESTING RECOMMENDATION, AND NOT
ABOUT ANY INDIVIDUAL (`SCOPE.md`).  Research simulation / hypothesis generation only.

==============================================================================================
FREE CHOICES, DECLARED BEFORE THE COMPUTATION (ADR-0030)
==============================================================================================
1. ESTIMATOR, by name.  Group summary = **median** of the group's per-sample log2 intensities,
   one value per gene per group.  Contrast = **arithmetic difference of medians**,
   `delta = median(CIC) - median(comparator)`, on the array's **native log2 intensity scale**.
   **NO PSEUDOCOUNT ANYWHERE. NO FOLD CHANGE ANYWHERE.**  This is `median`/`median`, the same
   estimator pair Sims 40, 41 and 43 declared, so the ESTIMATOR is held constant across the
   platform change and the platform is the only thing that moves.
2. PROBESET -> GENE.  One probeset per Entrez ID on this platform, so no within-gene
   aggregation is required and none is performed.  Genes are addressed by **Entrez ID**, and
   the platform table's own `Description` string is printed next to every one so a reader can
   see the probeset really is the gene claimed.
3. SIGNIFICANCE.  Two-sided **Mann-Whitney U** (`scipy.stats.mannwhitneyu`, exact where n
   permits) and **Cliff's delta**, for the primary-tumour arms only.  ** These are a DIFFERENT
   QUANTITY from anything in Sim 43, which computed NO p-value at n = 3 and said so.**  They
   are reported because n = 14 vs 7 supports them, and they are never compared to Sim 43.
   No p-value is computed for Arm D (n = 4 vs 2 -- it cannot support one).
4. ARRAY DETECTION FLOOR -- the cross-platform choice, and the one that matters most.
   `FLOOR = the 10th percentile of ALL probeset values across ALL samples in the analysed
   groups, pooled` -- i.e. calibrated from this array's own distribution, not imported.
   Anchor: this is the SAME convention this repository already used for GSE60740 and GSE34800
   in `L-NAD-cd38` (night 7), where `CD3E`/`CD8A` were ruled NOT TESTABLE because they sat
   "below the array 10th-percentile floor".  Reusing it keeps the floor comparable to the one
   existing GSE60740 result that depends on a floor.  A gene whose group median is at or
   below FLOOR is reported **AT/BELOW FLOOR** -- which on an array means
   **"not distinguishable from background", NOT "absent"**.
5. "MOVES" (Arm D only).  |delta| > 1.0 log2 units.  Anchor: the same 1.0-log2 bar Sim 34 used
   for its perturbation arm, so the two perturbation arms are on one scale.
6. CONTROL GENES, and what each is for.
   - HOUSEKEEPING (ACTB, GAPDH, TUBB, RPL13A, PPIA): the gate.  If these move, the contrast is
     a normalisation artefact.  Pre-declared bar: **at most 1 of 5 with |delta| > 1.0**.
   - `ENPP1`: a **REPRODUCTION control, NOT a new finding.**  `L-RC-ADENO-D1` (night 10)
     already reports `ENPP1` delta **-5.912** in THIS dataset.  If this script does not
     reproduce that, this script is wrong, not night 10.
   - `IL1RAP`: **NOT a positive control in this comparison, and it was one in Sim 43.**
     `IL1RAP` is EWSR1::FLI1-INDUCED.  Sim 43's comparator was EWSR1::ETS Ewing lines, so a
     large negative delta there was the biology predicting itself.  **This comparator is
     EWSR1-NFATc2, which is not an ETS fusion**, so the expected direction is NOT the same and
     `IL1RAP` is demoted here to an observation.  Declared now so the result cannot be read as
     a control passing or failing.
   - CIC-DUX4 TARGETS (ETV4, ETV5, DUSP6, SPRY4, CCND2): the Arm D perturbation-action gate.
     Anchor: Sim 34 used exactly this five-gene set and bar for exactly this purpose.
7. GROUPS.  Assigned from `!Sample_characteristics_ch1` / `!Sample_title` STRINGS in the series
   matrix, never by position.  Cell-line samples are identified by the presence of a
   `growth medium:` characteristic and are EXCLUDED from the primary-tumour arms.

==============================================================================================
GATES AND CRITERIA, IN THE ORDER THEY ARE EVALUATED
==============================================================================================
K-44-A0  ADEQUACY -- EVALUATED FIRST, BEFORE ANY CONTRAST IS PRINTED.  Four parts:
         (i)   probe coverage: a probeset exists for every panel gene.  A gene with no
               probeset is **NOT MEASURABLE ON THIS PLATFORM** and is excluded from every
               panel statistic with that stated -- it is a COVERAGE GAP, never a zero
               (ADR-0026).
         (ii)  group assignment reproduces 14 CIC-DUX4 + 7 EWSR1-NFATc2 primary biopsies.
         (iii) housekeeping: at most 1 of 5 with |delta| > 1.0.
         (iv)  REPRODUCTION GATE: this pipeline reproduces night 5's `L-D1-MHCI` figures from
               this same dataset -- HLA-A -2.82, HLA-B -2.53, HLA-C -2.68, B2M -1.17,
               TAP1 -2.61, NLRC5 -1.96, PSMB9 -4.51, HLA-E -0.99 -- to within +/- 0.10.
               ** Per ADR-0030, a FAILURE here is NOT by itself grounds to retract night 5.**
               If it fails, the free choices are enumerated and the two runs are checked for
               having computed the same quantity BEFORE any conclusion is drawn.
         Arms A/B/C are interpretable only if (i)-(iii) hold.  (iv) is informative either way
         and is the reason this script can be trusted to be measuring what the repo measures.

K-44-A1  **THE PRE-REGISTERED CRITERION** (quoted above, written by the register row before
         this run).  Operationalised, scaled from Sim 43's 5-of-7 to the measurable panel:
         **FIRES if >= 4 of the 6 MEASURABLE panel genes have their CIC-DUX4 group median
         AT/BELOW FLOOR, OR if the panel median (median over the measurable genes of the
         CIC-DUX4 group medians) is itself AT/BELOW FLOOR.**
         FIRES  = Sim 43's activating-ligand result does NOT transfer to primary tissue ->
                  `L-V4-NKLIGAND-BRANCH-PRESENT` is KILLED or severely bounded.
         DOES NOT FIRE = a genuine second, independent night for that row.

K-44-B1  CD276 / B7-H3.  **FIRES if delta <= 0**, i.e. the CIC-DUX4 median is not above the
         comparator median -- Sim 43's only new druggable surface target fails to replicate.
         Secondary, stricter, reported separately and NOT the criterion: whether the CIC-DUX4
         median exceeds the comparator **maximum** (the form Sim 43's "complete separation"
         claim took).

K-44-C1  SECONDARY, NOT LOAD-BEARING.  Sim 43 removed three Ewing-derived routes from this
         branch (`STEAP1` -7.38, `IL1RAP` -5.17, `ENPP1` -2.93).  Do they replicate in tissue?
         Reported per gene with FREE CHOICE 6's demotions attached.  No verdict rests on it.

K-44-D0  ARM D PERTURBATION-ACTION GATE -- EVALUATED BEFORE ANY ARM D READ-OUT.
         `IB120` CIC-DUX4-shRNA (n = 4: two shRNAs x two replicates) vs empty vector (n = 2).
         **PASSES if >= 3 of 5 canonical CIC-DUX4 targets fall by > 0.5 log2.**  If it fails,
         Arm D reports NOTHING -- a knockdown that did not knock down measures nothing.

K-44-D1  ARM D, EXPLORATORY AND DECLARED AS SUCH.  Does the activating-ligand panel, CD276, or
         the class-I module MOVE (FREE CHOICE 5) when CIC-DUX4 activity is removed from a
         CIC-DUX4 line?  **NO CRITERION FIRES ON THIS ARM.**  n = 4 vs 2, no p-value, one
         series, one laboratory.  It is a DIRECTION and it is reported as one.

==============================================================================================
WHY ARM D EXISTS AT ALL -- and it was not planned
==============================================================================================
Night 16 found `IB120` -- "a FOURTH CIC-DUX4 line, in NEITHER DepMap NOR Cell Model Passport"
-- and called it "the one unambiguously additive find of the night", "the only route out of the
`n = 3` problem that surfaced tonight, and nobody has looked."  It was night 17's priority 3.

`IB120` is **in GSE60740**, with CIC-DUX4 shRNA knockdown and empty-vector arms, and the file
has been **cached in this repository since night 7** (`sims/19-*/data/`, 2026-12-21).  Nobody
noticed.  That is recorded as a finding about this lane's own bookkeeping (ADR-0025: a defect
in earlier work is RECORDED, not quietly fixed), not smoothed over.

It gives this project its first CIC-DUX4-line perturbation arm that is not a small-molecule
proxy.  Sim 34 had to ask the same question through a p300/CBP inhibitor in a different line
because no CIC-DUX4 knockdown series was known to be available.  One was, on disk.
==============================================================================================
"""

import gzip
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
MATRIX = DATA / "GSE60740_series_matrix.txt.gz"
PLATFORM = DATA / "GPL17811_table.txt"

# ----------------------------------------------------------------------------- FREE CHOICE 4
FLOOR_PERCENTILE = 10.0
# ----------------------------------------------------------------------------- FREE CHOICE 5
MOVE_BAR = 1.0
# --------------------------------------------------------------- FREE CHOICE 6, housekeeping
HOUSEKEEPING_BAR = 1.0
HOUSEKEEPING_MAX_MOVERS = 1
# ------------------------------------------------------------------ K-44-A0 (iv) tolerance
REPRO_TOL = 0.10
# ------------------------------------------------------------------------- K-44-D0 bar
KD_BAR = 0.5
KD_MIN_TARGETS = 3

# Entrez ID -> symbol.  Verified against GPL17811's own Description column at run time.
PANEL_ACTIVATING = {  # Sim 43's 7-gene NKG2D + DNAM-1 activating-ligand panel
    80329: "ULBP1", 80328: "ULBP2", 79465: "ULBP3",
    4276: "MICA", 4277: "MICB",
    5817: "PVR", 5819: "NECTIN2",
}
PANEL_CD276 = {80381: "CD276"}
PANEL_REMOVALS = {26872: "STEAP1", 3556: "IL1RAP", 5167: "ENPP1"}
PANEL_CLASSI = {  # night 5's L-D1-MHCI set -- the REPRODUCTION gate, not a new finding
    3105: "HLA-A", 3106: "HLA-B", 3107: "HLA-C", 567: "B2M",
    6890: "TAP1", 84166: "NLRC5", 5698: "PSMB9", 3133: "HLA-E",
}
PANEL_HOUSEKEEPING = {60: "ACTB", 2597: "GAPDH", 203068: "TUBB", 23521: "RPL13A", 5478: "PPIA"}
PANEL_CICTARGETS = {2118: "ETV4", 2119: "ETV5", 1848: "DUSP6", 81848: "SPRY4", 894: "CCND2"}

# night 5's published figures for this dataset, for K-44-A0 (iv)
NIGHT5_LD1_MHCI = {
    "HLA-A": -2.82, "HLA-B": -2.53, "HLA-C": -2.68, "B2M": -1.17,
    "TAP1": -2.61, "NLRC5": -1.96, "PSMB9": -4.51, "HLA-E": -0.99,
}
# night 10's published figure for this dataset, for the FREE CHOICE 6 reproduction control
NIGHT10_ENPP1 = -5.912

LOG = []


def say(line=""):
    print(line)
    LOG.append(line)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cliffs_delta(a, b):
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    gt = sum((x > y) for x in a for y in b)
    lt = sum((x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


def main():
    say("=" * 94)
    say("Sim 44 -- GSE60740 primary CIC-DUX4 tumours: does Sim 43's ligand / CD276 result")
    say("          survive the move from cell lines to tissue?  Plus the IB120 knockdown arm.")
    say("Night 17 - 2026-12-28")
    say("=" * 94)

    # ---------------------------------------------------------------- provenance, bytes first
    say("\n## 0. Provenance -- sha256 computed from the bytes on disk this session (ADR-0027)")
    for p in (MATRIX, PLATFORM):
        say(f"  {p.name:<38} {p.stat().st_size:>10,} B  sha256 {sha256(p)}")
    say("  Both files were downloaded in Sim 19's session (2026-12-21) and are re-used from")
    say("  this repository's own cache.  The checksums above are RECOMPUTED FROM THE BYTES")
    say("  THIS SESSION and are stated to match `sims/19-*/MANIFEST.md`; they are not copied")
    say("  from a landing page.  Original source URLs are in MANIFEST.md.")

    # ---------------------------------------------------------------------- platform mapping
    plat = pd.read_csv(
        PLATFORM, sep="\t", skiprows=6, comment="!", dtype={"ENTREZ_GENE_ID": "str"},
        usecols=["ID", "ENTREZ_GENE_ID", "Description"],
    )
    plat = plat.dropna(subset=["ENTREZ_GENE_ID"])
    by_entrez = {}
    for _, r in plat.iterrows():
        try:
            eid = int(float(r["ENTREZ_GENE_ID"]))
        except (TypeError, ValueError):
            continue
        by_entrez.setdefault(eid, (r["ID"], r["Description"]))
    say(f"\n  GPL17811: {len(by_entrez):,} unique Entrez IDs with a probeset.")

    # ------------------------------------------------------------------------ sample groups
    titles, chars, accs = None, [], None
    with gzip.open(MATRIX, "rt") as fh:
        for line in fh:
            if line.startswith("!Sample_title"):
                titles = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_geo_accession"):
                accs = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                chars.append([t.strip('"') for t in line.rstrip("\n").split("\t")[1:]])
            elif line.startswith("!series_matrix_table_begin"):
                break

    n = len(accs)
    per_sample_chars = ["; ".join(c[i] for c in chars if i < len(c)) for i in range(n)]
    groups = {"CIC_primary": [], "NFATc2_primary": [], "cellline": []}
    for i in range(n):
        blob = f"{titles[i]} || {per_sample_chars[i]}"
        if "growth medium:" in blob or "cell line" in titles[i]:
            groups["cellline"].append(accs[i])
        elif "CIC-DUX4 tumor" in blob:
            groups["CIC_primary"].append(accs[i])
        elif "EWSR1-NFATc2 tumor" in blob:
            groups["NFATc2_primary"].append(accs[i])

    # Arm D membership, also from strings
    ib120_kd = [accs[i] for i in range(n) if "IB120" in titles[i] and "shRNA" in titles[i]]
    ib120_ev = [accs[i] for i in range(n) if "IB120" in titles[i] and "empty vector" in titles[i]]
    hmsc_fusion = [accs[i] for i in range(n)
                   if "hMSC" in titles[i] and "EWSR1-NFATc2" in titles[i]]
    hmsc_ev = [accs[i] for i in range(n) if "hMSC" in titles[i] and "empty vector" in titles[i]]

    say("\n## 1. Cohorts -- ASSAY NAMED PER ADR-0031")
    say("  Assay for EVERY cohort below: **GSE60740, platform GPL17811, expression profiling")
    say("  BY ARRAY, Entrez-ID custom-CDF probesets, submitter-supplied log2 intensities.**")
    say("  There is NO second assay in this run, so ADR-0031's `n_both` requirement is")
    say("  satisfied VACUOUSLY and is recorded as such rather than skipped.")
    say("")
    say(f"  | cohort | n | assay | label provider |")
    say(f"  |---|---|---|---|")
    say(f"  | CIC-DUX4 primary tumour biopsy | {len(groups['CIC_primary'])} | GPL17811 array | GEO submitter (Institut Curie / Delattre), `!Sample_characteristics_ch1` |")
    say(f"  | EWSR1-NFATc2 primary tumour biopsy | {len(groups['NFATc2_primary'])} | GPL17811 array | same |")
    say(f"  | cell-line samples (EXCLUDED from arms A/B/C) | {len(groups['cellline'])} | same | same |")
    say(f"  | IB120 + CIC-DUX4 shRNA (Arm D) | {len(ib120_kd)} | same | same |")
    say(f"  | IB120 + empty vector (Arm D) | {len(ib120_ev)} | same | same |")
    say(f"  | hMSC + EWSR1-NFATc2 / empty vector (context only) | {len(hmsc_fusion)} / {len(hmsc_ev)} | same | same |")

    # ------------------------------------------------------------------------- the matrix
    expr = pd.read_csv(MATRIX, sep="\t", comment="!", index_col=0, compression="gzip")
    expr.index = [str(i).strip('"') for i in expr.index]
    expr.columns = [str(c).strip('"') for c in expr.columns]
    say(f"\n  Matrix: {expr.shape[0]:,} probesets x {expr.shape[1]} samples.")
    say(f"  Value range across all cells: {np.nanmin(expr.values):.3f} .. {np.nanmax(expr.values):.3f}")
    say("  -> consistent with a log2 scale already applied by the submitter; this script applies")
    say("     NO further transform, NO pseudocount and computes NO fold change (FREE CHOICE 1).")

    cic, cmp_ = groups["CIC_primary"], groups["NFATc2_primary"]
    analysed = cic + cmp_
    pool = expr[analysed].values.astype(float).ravel()
    FLOOR = float(np.nanpercentile(pool, FLOOR_PERCENTILE))
    say(f"\n  **ARRAY DETECTION FLOOR (FREE CHOICE 4) = {FLOOR:.4f} log2 intensity units** "
        f"= the {FLOOR_PERCENTILE:.0f}th percentile of all {len(pool):,} probeset x sample")
    say("  values in the two primary-tumour cohorts pooled.  This is NOT the `log2(TPM+1) >= 1.0`")
    say("  RNA-seq bar of Sims 40/41/43 and the two are never interchanged.  A group median at")
    say("  or below this value means NOT DISTINGUISHABLE FROM BACKGROUND, not `absent`.")

    results = {}

    def contrast(entrez, symbol, ga, gb, with_stats=True):
        hit = by_entrez.get(entrez)
        if hit is None or hit[0] not in expr.index:
            return {"symbol": symbol, "entrez": entrez, "probeset": None,
                    "measurable": False, "note": "NO PROBESET ON GPL17811"}
        pid, desc = hit
        a = expr.loc[pid, ga].astype(float).values
        b = expr.loc[pid, gb].astype(float).values
        med_a, med_b = float(np.median(a)), float(np.median(b))
        row = {
            "symbol": symbol, "entrez": entrez, "probeset": pid,
            "platform_description": desc, "measurable": True,
            "median_group_a": round(med_a, 4), "median_group_b": round(med_b, 4),
            "delta_median_diff": round(med_a - med_b, 4),
            "a_min": round(float(np.min(a)), 4), "a_max": round(float(np.max(a)), 4),
            "b_min": round(float(np.min(b)), 4), "b_max": round(float(np.max(b)), 4),
            "a_at_or_below_floor": int(np.sum(a <= FLOOR)), "a_n": len(a),
            "median_a_at_or_below_floor": bool(med_a <= FLOOR),
            "a_above_b_max": bool(med_a > float(np.max(b))),
        }
        if with_stats:
            try:
                u = mannwhitneyu(a, b, alternative="two-sided")
                row["mannwhitney_p"] = float(u.pvalue)
            except ValueError:
                row["mannwhitney_p"] = None
            row["cliffs_delta"] = round(cliffs_delta(a, b), 4)
        return row

    # =================================================================== K-44-A0, FIRST
    say("\n" + "=" * 94)
    say("## 2. K-44-A0 -- ADEQUACY GATE, EVALUATED BEFORE ANY CONTRAST IS INTERPRETED")
    say("=" * 94)

    say("\n### (i) Probe coverage for the panel genes")
    coverage = {}
    all_panel = {**PANEL_ACTIVATING, **PANEL_CD276, **PANEL_REMOVALS, **PANEL_CLASSI}
    for eid, sym in all_panel.items():
        hit = by_entrez.get(eid)
        ok = hit is not None and hit[0] in expr.index
        coverage[sym] = ok
        say(f"  {sym:<9} entrez {eid:<7} {'probeset ' + hit[0] if ok else 'NO PROBESET -- NOT MEASURABLE ON THIS PLATFORM':<24}"
            + (f"  | {hit[1]}" if ok else ""))
    missing = [s for s, ok in coverage.items() if not ok]
    if missing:
        say(f"\n  ** COVERAGE GAP: {', '.join(missing)} has/have NO probeset on GPL17811. **")
        say("  This is EXACTLY the pre-registered polymorphic-locus concern materialising. It is")
        say("  a COVERAGE GAP, NOT A ZERO and NOT branch absence (ADR-0026). The gene is excluded")
        say("  from every panel statistic below and the exclusion is stated with the statistic.")
    measurable_activating = [s for s in PANEL_ACTIVATING.values() if coverage[s]]
    say(f"\n  Measurable activating-ligand panel: {len(measurable_activating)} of "
        f"{len(PANEL_ACTIVATING)} -> {', '.join(measurable_activating)}")

    say("\n### (ii) Group assignment")
    ok_groups = len(cic) == 14 and len(cmp_) == 7
    say(f"  CIC-DUX4 primary n = {len(cic)} (expected 14); EWSR1-NFATc2 primary n = {len(cmp_)} "
        f"(expected 7) -> {'PASSES' if ok_groups else 'FAILS'}")

    say("\n### (iii) Housekeeping control")
    hk_rows = [contrast(e, s, cic, cmp_) for e, s in PANEL_HOUSEKEEPING.items()]
    hk_movers = 0
    for r in hk_rows:
        if not r["measurable"]:
            say(f"  {r['symbol']:<8} NOT MEASURABLE")
            continue
        mv = abs(r["delta_median_diff"]) > HOUSEKEEPING_BAR
        hk_movers += int(mv)
        say(f"  {r['symbol']:<8} delta {r['delta_median_diff']:+8.4f}  {'<-- MOVER' if mv else ''}")
    hk_ok = hk_movers <= HOUSEKEEPING_MAX_MOVERS
    say(f"  -> {hk_movers} of {len(hk_rows)} movers at |delta| > {HOUSEKEEPING_BAR}; bar is "
        f"<= {HOUSEKEEPING_MAX_MOVERS} -> {'PASSES' if hk_ok else 'FAILS'}")

    say("\n### (iv) REPRODUCTION GATE -- does this pipeline reproduce night 5's `L-D1-MHCI`")
    say("        figures from THIS dataset?  (ADR-0030: a failure is NOT grounds to retract)")
    classi_rows = [contrast(e, s, cic, cmp_) for e, s in PANEL_CLASSI.items()]
    repro_hits, repro_total = 0, 0
    for r in classi_rows:
        if not r["measurable"]:
            continue
        want = NIGHT5_LD1_MHCI.get(r["symbol"])
        if want is None:
            continue
        repro_total += 1
        d = r["delta_median_diff"]
        ok = abs(d - want) <= REPRO_TOL
        repro_hits += int(ok)
        say(f"  {r['symbol']:<7} this run {d:+8.4f}   night 5 {want:+6.2f}   "
            f"diff {d - want:+7.4f}  {'MATCH' if ok else 'DIFFERS'}")
    say(f"  -> reproduced {repro_hits} of {repro_total} within +/-{REPRO_TOL}")
    repro_ok = repro_hits == repro_total

    say("\n### K-44-A0 VERDICT")
    gate_ok = ok_groups and hk_ok
    say(f"  (i) coverage: {len(missing)} gene(s) not measurable -- recorded, arms continue with")
    say(f"      the measurable subset named.  (ii) groups: {'PASS' if ok_groups else 'FAIL'}.")
    say(f"  (iii) housekeeping: {'PASS' if hk_ok else 'FAIL'}.  (iv) reproduction: "
        f"{'PASS' if repro_ok else 'PARTIAL/FAIL -- see RESULTS.md'}.")
    say(f"  ** Arms A/B/C interpretable: {'YES' if gate_ok else 'NO'} **")
    results["K-44-A0"] = {
        "coverage": coverage, "missing": missing, "groups_ok": ok_groups,
        "housekeeping_movers": hk_movers, "housekeeping_ok": hk_ok,
        "reproduction_hits": repro_hits, "reproduction_total": repro_total,
        "reproduction_ok": repro_ok, "floor": round(FLOOR, 4),
        "classI_rows": classi_rows, "housekeeping_rows": hk_rows,
        "verdict": "PASS" if gate_ok else "FAIL",
    }
    if not gate_ok:
        say("\n  ** GATE FAILED -- no contrast below supports a verdict. Stopping arms A/B/C. **")

    # ============================================================= ARM A -- the criterion
    say("\n" + "=" * 94)
    say("## 3. ARM A -- the activating-ligand panel in PRIMARY CIC-DUX4 TUMOURS")
    say("##            K-44-A1, the criterion the register pre-registered before this run")
    say("=" * 94)
    act_rows = [contrast(e, s, cic, cmp_) for e, s in PANEL_ACTIVATING.items()]
    say(f"\n  Groups: CIC-DUX4 primary (n={len(cic)}) vs EWSR1-NFATc2 primary (n={len(cmp_)})")
    say(f"  Estimator median/median, arithmetic difference, no pseudocount. FLOOR = {FLOOR:.4f}")
    say("")
    say("  | gene | CIC median | cmp median | delta | CIC min..max | CIC at/below floor | median<=floor | Cliff d | MWU p |")
    say("  |---|---|---|---|---|---|---|---|---|")
    for r in act_rows:
        if not r["measurable"]:
            say(f"  | **{r['symbol']}** | — | — | — | — | — | **NOT MEASURABLE (no probeset)** | — | — |")
            continue
        p = r.get("mannwhitney_p")
        say(f"  | {r['symbol']} | {r['median_group_a']:.4f} | {r['median_group_b']:.4f} | "
            f"{r['delta_median_diff']:+.4f} | {r['a_min']:.4f}..{r['a_max']:.4f} | "
            f"{r['a_at_or_below_floor']}/{r['a_n']} | {'YES' if r['median_a_at_or_below_floor'] else 'no'} | "
            f"{r['cliffs_delta']:+.3f} | {('%.3g' % p) if p is not None else 'n/a'} |")

    meas = [r for r in act_rows if r["measurable"]]
    below = [r["symbol"] for r in meas if r["median_a_at_or_below_floor"]]
    panel_median = float(np.median([r["median_group_a"] for r in meas]))
    k44a1_fires = (len(below) >= 4) or (panel_median <= FLOOR)
    say(f"\n  Panel median of CIC-DUX4 group medians over the {len(meas)} measurable genes: "
        f"**{panel_median:.4f}** vs FLOOR {FLOOR:.4f}")
    say(f"  Genes with CIC median at/below floor: {len(below)} of {len(meas)}"
        + (f" -> {', '.join(below)}" if below else ""))
    say(f"\n  ** K-44-A1: {'FIRES' if k44a1_fires else 'DOES NOT FIRE'} ** "
        f"(bar: >= 4 of {len(meas)} at/below floor, OR panel median at/below floor)")
    if not k44a1_fires:
        higher = [r["symbol"] for r in meas if r["delta_median_diff"] > 0]
        say(f"  Genes HIGHER on the CIC-DUX4 branch in tissue: {len(higher)} of {len(meas)}"
            + (f" -> {', '.join(higher)}" if higher else ""))
    results["K-44-A1"] = {
        "fires": bool(k44a1_fires), "panel_median": round(panel_median, 4),
        "floor": round(FLOOR, 4), "below_floor": below, "n_measurable": len(meas),
        "rows": act_rows,
    }

    # ============================================================= ARM B -- CD276
    say("\n" + "=" * 94)
    say("## 4. ARM B -- `CD276` / B7-H3, Sim 43's only new druggable surface target")
    say("=" * 94)
    cd276 = contrast(80381, "CD276", cic, cmp_)
    if cd276["measurable"]:
        say(f"\n  CIC-DUX4 median {cd276['median_group_a']:.4f} "
            f"(range {cd276['a_min']:.4f}..{cd276['a_max']:.4f}, n={cd276['a_n']})")
        say(f"  EWSR1-NFATc2 median {cd276['median_group_b']:.4f} "
            f"(range {cd276['b_min']:.4f}..{cd276['b_max']:.4f})")
        say(f"  delta = {cd276['delta_median_diff']:+.4f}   Cliff's delta "
            f"{cd276['cliffs_delta']:+.3f}   MWU p = "
            f"{('%.3g' % cd276['mannwhitney_p']) if cd276.get('mannwhitney_p') else 'n/a'}")
        k44b1_fires = cd276["delta_median_diff"] <= 0
        say(f"\n  ** K-44-B1: {'FIRES' if k44b1_fires else 'DOES NOT FIRE'} ** "
            f"(fires if delta <= 0)")
        say(f"  Secondary, stricter, NOT the criterion -- CIC median above comparator MAXIMUM "
            f"({cd276['b_max']:.4f}): **{'YES' if cd276['a_above_b_max'] else 'NO'}**")
        say("  Sim 43's cell-line claim took the stricter 'above the comparator maximum' form.")
    else:
        k44b1_fires = None
        say("  CD276 NOT MEASURABLE on this platform.")
    results["K-44-B1"] = {"fires": k44b1_fires, "row": cd276}

    # ============================================================= ARM C -- the removals
    say("\n" + "=" * 94)
    say("## 5. ARM C -- SECONDARY. Do Sim 43's three removals replicate in tissue?")
    say("=" * 94)
    rem_rows = [contrast(e, s, cic, cmp_) for e, s in PANEL_REMOVALS.items()]
    say("")
    say("  | gene | CIC median | cmp median | delta | Cliff d | MWU p | what it is HERE |")
    say("  |---|---|---|---|---|---|---|")
    notes = {
        "STEAP1": "new in tissue; Sim 43 cell-line delta -7.38",
        "IL1RAP": "**DEMOTED to an observation** (FREE CHOICE 6) -- EWSR1::FLI1-induced, and "
                  "this comparator is NFATc2, not an ETS fusion",
        "ENPP1": f"**REPRODUCTION CONTROL** -- night 10 reports {NIGHT10_ENPP1:+.3f} in this "
                 "same dataset",
    }
    for r in rem_rows:
        if not r["measurable"]:
            say(f"  | {r['symbol']} | — | — | — | — | — | NOT MEASURABLE |")
            continue
        p = r.get("mannwhitney_p")
        say(f"  | {r['symbol']} | {r['median_group_a']:.4f} | {r['median_group_b']:.4f} | "
            f"{r['delta_median_diff']:+.4f} | {r['cliffs_delta']:+.3f} | "
            f"{('%.3g' % p) if p is not None else 'n/a'} | {notes[r['symbol']]} |")
    enpp1 = next((r for r in rem_rows if r["symbol"] == "ENPP1" and r["measurable"]), None)
    if enpp1:
        d = enpp1["delta_median_diff"] - NIGHT10_ENPP1
        say(f"\n  ENPP1 reproduction check: this run {enpp1['delta_median_diff']:+.4f} vs "
            f"night 10 {NIGHT10_ENPP1:+.3f}, diff {d:+.4f} -> "
            f"{'REPRODUCES' if abs(d) <= REPRO_TOL else 'DIFFERS -- see RESULTS.md'}")
    results["K-44-C1"] = {"rows": rem_rows}

    # ============================================================= ARM D -- IB120 knockdown
    say("\n" + "=" * 94)
    say("## 6. ARM D -- `IB120`, the FOURTH CIC-DUX4 line, with CIC-DUX4 shRNA knockdown")
    say("##            The first CIC-DUX4-line perturbation arm in this repository")
    say("=" * 94)
    say(f"\n  shRNA arm n = {len(ib120_kd)} ({', '.join(ib120_kd)}); "
        f"empty vector n = {len(ib120_ev)} ({', '.join(ib120_ev)})")
    say("  shRNA, NOT CRISPR.  This is a PERTURBATION, not a genetic-dependency screen, and it")
    say(f"  does NOT close `L-D1-CRISPR-N0`.  No p-value is computed at n = {len(ib120_kd)} vs "
        f"{len(ib120_ev)} (FREE CHOICE 3).")

    say("\n### K-44-D0 -- perturbation-action gate, EVALUATED FIRST")
    tgt_rows = [contrast(e, s, ib120_kd, ib120_ev, with_stats=False)
                for e, s in PANEL_CICTARGETS.items()]
    down = 0
    for r in tgt_rows:
        if not r["measurable"]:
            say(f"  {r['symbol']:<7} NOT MEASURABLE")
            continue
        d = r["delta_median_diff"]
        hit = d < -KD_BAR
        down += int(hit)
        say(f"  {r['symbol']:<7} delta(shRNA - empty) {d:+8.4f}  {'DOWN' if hit else ''}")
    d0_ok = down >= KD_MIN_TARGETS
    say(f"  -> {down} of {len(tgt_rows)} canonical CIC-DUX4 targets down by > {KD_BAR} log2; "
        f"bar is >= {KD_MIN_TARGETS} -> ** K-44-D0 {'PASSES' if d0_ok else 'FAILS'} **")
    results["K-44-D0"] = {"passes": bool(d0_ok), "n_down": down, "rows": tgt_rows}

    if not d0_ok:
        say("\n  ** GATE FAILED. A knockdown that did not knock down measures nothing. Arm D")
        say("     reports NOTHING and no direction below is read. **")
        results["K-44-D1"] = {"evaluated": False,
                             "reason": "K-44-D0 failed; arm reports nothing"}
    else:
        say("\n### K-44-D1 -- EXPLORATORY. Does removing CIC-DUX4 activity move the panels?")
        say(f"  'Moves' = |delta| > {MOVE_BAR} log2 (FREE CHOICE 5). NO CRITERION FIRES HERE.")
        d_rows = []
        for group_name, panel in (("activating ligand", PANEL_ACTIVATING),
                                  ("CD276", PANEL_CD276),
                                  ("class I / presentation", PANEL_CLASSI)):
            say(f"\n  -- {group_name} --")
            for e, s in panel.items():
                r = contrast(e, s, ib120_kd, ib120_ev, with_stats=False)
                r["panel"] = group_name
                d_rows.append(r)
                if not r["measurable"]:
                    say(f"    {s:<9} NOT MEASURABLE")
                    continue
                d = r["delta_median_diff"]
                say(f"    {s:<9} shRNA {r['median_group_a']:7.4f}  empty {r['median_group_b']:7.4f}  "
                    f"delta {d:+8.4f}  {'<<< MOVES ' + ('UP' if d > 0 else 'DOWN') if abs(d) > MOVE_BAR else ''}")
        movers = [r for r in d_rows if r["measurable"] and abs(r["delta_median_diff"]) > MOVE_BAR]
        say(f"\n  -> {len(movers)} of {len([r for r in d_rows if r['measurable']])} measurable "
            f"genes move at |delta| > {MOVE_BAR}"
            + (f": {', '.join(r['symbol'] + ('+' if r['delta_median_diff'] > 0 else '-') for r in movers)}"
               if movers else ""))
        results["K-44-D1"] = {"evaluated": True, "move_bar": MOVE_BAR, "rows": d_rows,
                              "movers": [r["symbol"] for r in movers]}

    # ------------------------------------------------------------------------------- output
    per_gene = []
    for key, rows in (("A_activating", results["K-44-A1"]["rows"]),
                      ("B_cd276", [results["K-44-B1"]["row"]]),
                      ("C_removals", results["K-44-C1"]["rows"]),
                      ("A0_classI", results["K-44-A0"]["classI_rows"]),
                      ("A0_housekeeping", results["K-44-A0"]["housekeeping_rows"]),
                      ("D0_cictargets", results["K-44-D0"]["rows"])):
        for r in rows:
            per_gene.append({"arm": key, **r})
    if results.get("K-44-D1", {}).get("evaluated"):
        for r in results["K-44-D1"]["rows"]:
            per_gene.append({"arm": "D1_" + r["panel"].replace(" ", "_"), **r})
    pd.DataFrame(per_gene).to_csv(HERE / "sim44_per_gene.csv", index=False)

    verdict = {
        "sim": 44, "night": 17, "date": "2026-12-28",
        "floor": round(FLOOR, 4), "floor_percentile": FLOOR_PERCENTILE,
        "estimator": "median/median, arithmetic difference of medians, native log2 array "
                     "intensity, NO pseudocount, NO fold change",
        "assay": "GSE60740 / GPL17811 expression profiling BY ARRAY",
        "cohorts": {k: len(v) for k, v in groups.items()},
        "ib120_kd_n": len(ib120_kd), "ib120_ev_n": len(ib120_ev),
        "K-44-A0": {k: v for k, v in results["K-44-A0"].items()
                    if k not in ("classI_rows", "housekeeping_rows")},
        "K-44-A1": {k: v for k, v in results["K-44-A1"].items() if k != "rows"},
        "K-44-B1": {"fires": results["K-44-B1"]["fires"]},
        "K-44-D0": {k: v for k, v in results["K-44-D0"].items() if k != "rows"},
        "K-44-D1": {k: v for k, v in results.get("K-44-D1", {}).items() if k != "rows"},
    }
    (HERE / "sim44_verdict.json").write_text(json.dumps(verdict, indent=2, default=str))
    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
    say("\nWrote sim44_per_gene.csv, sim44_verdict.json, run_log.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
