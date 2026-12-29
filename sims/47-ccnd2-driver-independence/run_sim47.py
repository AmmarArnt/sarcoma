#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Sim 47 -- Is `CCND2`'s CIC-DUX4-branch elevation DRIVER-INDEPENDENT?  Plus the first
          computational test of tonight's `UBE3A` literature item.

V1 (Rate Limiting) lane, night 18, 2026-12-29.

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY.  Not medical advice, not a diagnosis,
not a testing or treatment recommendation, and not about any individual (`SCOPE.md`).

======================================================================================
WHY THIS RUN EXISTS -- a COLLISION between two of this lane's own results
======================================================================================
(1) Night 16, Sim 41 (`L-V1-CDK-BRANCHDIFF`, 0.80): in the DepMap 24Q4 expression matrix,
    `CCND2` and `CCNE1` sit ABOVE THE EWING MAXIMUM in all 3 lines DepMap 24Q4 `Model.csv`
    labels `CIC-DUX4 Sarcoma` -- complete separation; 0 of 24 Ewing lines reach even the
    lowest CIC `CCNE1` value.
(2) Night 17, Sim 44 arm D (`K-44-D0`, the action gate): in `IB120` -- a FOURTH CIC-DUX4
    line, found in GSE60740 with a CIC-DUX4 shRNA arm -- the gate PASSES 4 OF 5.  *ETV4*
    -3.9652, *ETV5* -2.5704, *SPRY4* -2.7973, *DUSP6* -1.3808 all fall on driver
    knockdown, and **`CCND2` +0.0926 DOES NOT FALL**.  SAY "4 OF 5", NEVER "5 OF 5".

If `CCND2` is branch-ELEVATED but does NOT fall when the driver is knocked down, then one
of these is true, and they are the hypotheses this run tries to separate:

  (a) `CCND2`'s elevation on this branch is DRIVER-INDEPENDENT;
  (b) the knockdown arm is underpowered, or the array SATURATES at `CCND2`'s level;
  (c) the two observations measure different things across platform and line.

======================================================================================
PRE-DECLARED FREE CHOICES (ADR-0030) -- all of them, BEFORE the computation
======================================================================================
FREE CHOICE 1 -- ESTIMATOR.  Every contrast in every arm is:
      median over the group's samples (or lines), per gene, then the ARITHMETIC
      DIFFERENCE OF MEDIANS on the native log scale of the matrix being read.
      **NO pseudocount.  NO fold change.  NO ratio.**  Both matrices are already
      log-scaled (GSE60740: submitter-supplied log2 intensity; DepMap: log2(TPM+1)), so
      a difference of medians on that scale is the contrast statistic, and that is the
      name it carries everywhere below.  A pseudocount is part of the contrast statistic
      (ADR-0030 clarification, night 11) and there is none here BECAUSE no ratio is taken.
FREE CHOICE 2 -- "MOVES" bar in a perturbation arm = |delta| > 1.0 log2.  Anchor: the bar
      Sim 34 used for its perturbation arm and Sim 44 re-used for `K-44-D1`.  Reused
      unchanged so arm B is commensurable with the run it contests.
FREE CHOICE 3 -- "FALLS" bar in an ACTION gate = delta < -0.5 log2.  Anchor: the bar
      Sim 34 declared and Sim 44 re-used for `K-44-D0`.  Reused unchanged.
FREE CHOICE 4 -- ARRAY DETECTION FLOOR (GSE60740) = the 10th percentile of ALL
      probeset x sample values in the cohorts analysed in that arm.  Anchor: Sim 44's
      FREE CHOICE 4, the one existing GSE60740 result that depends on a floor; reused so
      the two runs' floors are comparable.  A group median at or below it is reported
      AT/BELOW FLOOR = NOT DISTINGUISHABLE FROM BACKGROUND -- never "absent", never 0.
      *** An array floor and an RNA-seq floor are DIFFERENT QUANTITIES and are never
      interchanged in this script. ***
FREE CHOICE 5 -- RNA-SEQ DETECTION FLOOR (DepMap) = log2(TPM+1) <= 0.1, with an
      "expressed" bar of log2(TPM+1) >= 1.0.  Anchor: Sims 40/41/43, unchanged.
FREE CHOICE 6 -- CRISPR DEPENDENCY bar = Chronos gene effect <= -0.5.  Anchor: DepMap's
      own convention for calling a line dependent on a gene.  Reported alongside the raw
      medians so a reader can re-threshold.
FREE CHOICE 7 -- ARRAY SATURATION probe (arm B, hypothesis (b)) = a gene is called
      "possibly saturating" if its empty-vector value sits in the top decile of all
      probeset values in the `IB120` samples.  Declared now so it cannot be chosen after
      seeing whether `CCND2` is up there.
FREE CHOICE 8 -- no multiple-testing correction is applied anywhere, and no p-value is
      computed in arm B or arm C(ii) AT ALL, because n = 4 vs 2 cannot support one.
      Arm A reports Mann-Whitney U two-sided and Cliff's delta as DESCRIPTIVE statistics
      on 14 vs 7, uncorrected, and they are not used in any criterion.

======================================================================================
WHAT COULD KILL EACH ARM -- STATED BEFORE THE RUN (owner mandate, item 3)
======================================================================================
K-47-A0  ADEQUACY, arm A, EVALUATED FIRST (protocol-v5 section 6.1 -- Sim 35's gate
         failed on a bar unreachable BY CONSTRUCTION, so its numbers supported no
         verdict; this gate is reachable and every part is stated as a bar, not a hope):
         (i)   `CCND2` AND `CCNE1` -- the two decision-critical genes -- each have a
               probeset on GPL17811.  If either does not, that gene is NOT MEASURABLE and
               its leg is dropped, never read as zero (ADR-0026).
         (ii)  group assignment from sample STRINGS returns 14 CIC-DUX4 primary tumours
               and 7 EWSR1-NFATc2 primary tumours.
         (iii) housekeeping control: at most 1 of 5 of {ACTB, GAPDH, TUBB, RPL13A, PPIA}
               moves by > 1.0 log2 between the two tumour groups.
         (iv)  REPRODUCTION of Sim 44's tissue numbers to within 0.001: *HLA-B* -2.5253
               and *NLRC5* -1.9603.  This is the check that the two runs computed the
               SAME QUANTITY over the SAME COHORT before any new number is believed.
         FAILING ANY PART => arm A's numbers support NO VERDICT and are reported as such.

K-47-A1  THE KILL CRITERION FOR ARM A, three declared outcomes, no fourth:
         (a) FIRES / tissue leg DIES -- the CIC-DUX4 group median for `CCND2` does NOT
             exceed the comparator group median at all (delta <= 0).
         (b) DEMOTED -- delta > 0 but the CIC median does NOT exceed the comparator
             MAXIMUM.  Complete separation is the form `L-V1-CDK-BRANCHDIFF`'s claim
             takes, so losing it is a demotion of exactly the kind night 17 applied to
             `L-V4-CD276-BRANCH-ENRICHED` (delta +2.58 in lines -> +0.3165 in tissue).
         (c) REPLICATES -- delta > 1.0 AND the CIC median exceeds the comparator maximum.
         *** DECLARED BEFORE THE RUN AND BINDING: outcome (a) or (b) here is CONFOUNDED
         WITH A COMPARATOR CHANGE AND AN ASSAY CHANGE and is NOT a refutation.  Sim 41's
         comparator is 24 DepMap EWING cell lines on RNA-seq; this arm's comparator is 7
         EWSR1-NFATc2 PRIMARY TUMOURS on an array.  There is no EWSR1-FLI1 arm in
         GSE60740.  Two things change at once and this run cannot separate them. ***

K-47-B0  REPRODUCTION gate, arm B, EVALUATED FIRST: this script must reproduce Sim 44's
         five `K-44-D0` values to within 0.001 -- *ETV4* -3.9652, *ETV5* -2.5704,
         *SPRY4* -2.7973, *DUSP6* -1.3808, **`CCND2` +0.0926**.  ADR-0030: a figure is
         not treated as wrong until the two runs are shown to have computed the same
         quantity, and this gate is that showing.  FAILING IT => arm B reports a
         DISCREPANCY and makes no claim about driver-independence either way.

K-47-B1  THE KILL CRITERION FOR ARM B.  The hypothesis under test is (a) -- `CCND2`'s
         branch elevation is NOT acutely driver-dependent.
         It is KILLED if `CCND2` falls by more than 0.5 log2 on driver knockdown, i.e.
         if the reproduction shows Sim 44's +0.0926 was wrong in sign or size.
         It is WEAKENED, not supported, if `CCND2`'s empty-vector value sits in the top
         decile of the `IB120` probeset distribution (FREE CHOICE 7) -- because then
         saturation, hypothesis (b), is a live alternative and this arm cannot exclude it.
         It SURVIVES THIS NIGHT only if `CCND2` does not fall, the action gate passes,
         AND `CCND2` is NOT in the saturating decile while at least one gene that DID
         fall sits at a comparable baseline level.
         *** Surviving one night is not support.  n = 4 vs 2, one series, one laboratory,
         no p-value, transcript only, array platform, and shRNA is a PERTURBATION, not a
         dependency screen. ***

K-47-E0  ADEQUACY / ACTION GATE, arm E -- GSE248116, a SECOND, INDEPENDENT CIC-DUX4
         KNOCKDOWN PROVIDER (CDS1 + CDS2 lines, siRNA-Q and siRNA-S against CIC-DUX4,
         RNA-seq counts; relayed to this lane by the orchestrator, read by Sim 39 for
         OTHER genes and never for `CCND2`).
         *** THE CANONICAL-TARGET ACTION GATE HERE EXCLUDES `CCND2`, DELIBERATELY AND
         FOR A STATED REASON: `CCND2` is the gene under test, and Sim 44's `K-44-D0`
         included it in the gate it was being judged against.  Using a five-gene gate
         containing the test gene makes "4 of 5" partly circular.  This gate is the FOUR
         non-`CCND2` targets {ETV4, ETV5, DUSP6, SPRY4} and the bar is >= 3 of 4 falling
         by more than 0.5 log2 in the median of the four knockdown contrasts. ***
         FAILING IT => the knockdown did not demonstrably act and arm E supports no
         verdict about `CCND2` in either direction.

K-47-E1  THE KILL CRITERION FOR ARM E, and the sharpest falsifier in this run, because it
         is a SECOND PROVIDER ON A SECOND PLATFORM rather than a reread of the first:
         driver-independence is **KILLED** if `CCND2` falls by more than 0.5 log2 in
         **>= 3 of the 4** knockdown contrasts (2 lines x 2 siRNAs, each reported
         individually and never only as a pooled number).
         It **SURVIVES A SECOND INDEPENDENT NIGHT ON THE DATA AXIS** if it does not.
         Arm E is also where the SATURATION alternative (hypothesis (b)) is addressed
         properly: GSE248116 is RNA-seq counts, which do not saturate the way an array
         does, so if `CCND2` fails to fall HERE TOO, hypothesis (b) is substantially
         weakened by a route arm B cannot provide.

K-47-E2  EXPLORATORY, NO CRITERION FIRES -- the p300 degrader arm (dGBP1, CDS2, two
         experiments) in the SAME series.  Sim 34's iP300w arm reported `CCND2` FALLING
         (-1.833) under p300/CBP bromodomain inhibition.  If a p300 DEGRADER also drops
         `CCND2` while CIC-DUX4 knockdown does not, that is a DISSOCIATION: `CCND2` would
         be coactivator-amplitude-dependent but not acutely fusion-target-dependent.
         Recorded as exploratory because no bar was set for it in advance.

K-47-F0  ADEQUACY / ENTITY CONTROL, arm F -- GSE165032, 4 CIC-DUX4 vs 4 Ewing
         patient-derived models (the THIRD resource; read by Sim 29, whose `K-29-A0(a)`
         entity control reports `CCND2` **+1.10** on the CIC side).  Gate: *ETV4* must
         read higher on the CIC-DUX4 side, reproducing Sim 29's direction.

K-47-F1  THE KILL CRITERION FOR ARM F: the GSE165032 leg of the three-resource
         convergence DIES if `CCND2` is NOT higher on the CIC-DUX4 side (contrast <= 0).
         *** ADR-0030, declared before the run: this arm reports the contrast at BOTH
         pseudocount +1 (Sim 29's choice, so the two runs compute the SAME QUANTITY and
         the reproduction is meaningful) AND +0.5 (the ADR-0030 clarification's choice),
         because a differing pseudocount is A DIFFERENT QUANTITY, NOT A FAILED
         REPRODUCTION, and the divergence is largest where a group sits near zero. ***

K-47-C0  ADEQUACY, arm C: (i) `UBE3A` has a row/column in each matrix it is read from;
         if it does not, that leg is NOT MEASURABLE (ADR-0026), never zero.  (ii) CRISPR
         sign-convention control: `POLR2A` median gene effect in the Ewing cohort is
         <= -1.0, confirming the matrix is read with the expected sign and that a real
         pan-essential registers.  FAILING (ii) => no CRISPR number in this run is
         interpretable.

K-47-C1  THE KILL CRITERION FOR ARM C, and its SCOPE IS DELIBERATELY NARROW.
         The sub-hypothesis under test is: "`UBE3A` is a BRANCH-ENRICHED transcriptional-
         amplitude node on the CIC-DUX4 branch, in the same class as BRD4 / p300."
         It DIES if BOTH: (i) `UBE3A` is not above the Ewing median in at least 2 of the
         3 CIC-DUX4 lines, AND (ii) `UBE3A` does not move by > 1.0 log2 on driver
         knockdown in `IB120`.
         *** DECLARED BEFORE THE RUN: failing K-47-C1 DOES NOT FALSIFY the Front Oncol
         2026 claim that UBE3A is a transcriptional coactivator essential for CIC::DUX4
         biology.  A coactivator can be an ESSENTIAL DEPENDENCY AT CONSTANT EXPRESSION,
         and expression is not dependency.  What dies is only the ENRICHMENT reading --
         the idea that this lane could find UBE3A by looking at branch expression. ***

======================================================================================
PROVENANCE RULES THAT BIND THIS RUN
======================================================================================
ADR-0029  Any claim on the pooled DepMap round-cell set is split by branch, and the
          THREE CIC-DUX4 values are listed INDIVIDUALLY.  n = 3 is a DIRECTION.
ADR-0031  The ASSAY is named for every cohort statement.  Arm C joins DepMap EXPRESSION
          to DepMap CRISPR, so `n_both` IS COMPUTED AND REPORTED -- and on the CIC-DUX4
          branch it is 0, which is `L-D1-CRISPR-N0`.  Every CRISPR number here is an
          EWING-PROXY P1 NUMBER and is labelled as one.
ADR-0032  The LABELLING RESOURCE is named: DepMap 24Q4 `Model.csv`, `OncotreeSubtype`.
          One of the three CIC lines (`ACH-000772` / `TE441T` / RRID `CVCL_1754`) carries
          a CONTESTED label -- Cellosaurus calls the same RRID Rhabdomyosarcoma --
          DISCHARGED in DepMap's favour by DepMap's own fusion table (`ACH-000772` ->
          `CIC--DUX4`, 9 JR / 20 SF), which is NOT INDEPENDENT of DepMap.  `IB120`'s
          label rests on ONE provider, the GEO submitter; Cellosaurus and Cell Model
          Passport are NOT SEARCHED for it and that is recorded as NOT SEARCHED, never
          as agreement.
ADR-0033  A cohort claim names its INDEPENDENT UNITS.  `n_lines` AND `n_patients` are
          computed and reported for both DepMap branches, engineered derivatives are
          flagged, and WHERE THE TWO DIFFER THE SMALLER IS THE n THE CLAIM RESTS ON.
          Known before the run: the CIC-DUX4 branch is 3 LINES BUT 2 PATIENTS
          (`ACH-002795` / `ACH-002796` share `PatientID` `PT-5JIQX7`).  So every
          "3 of 3 CIC-DUX4 lines" is biologically "2 of 2 patients" -- and because the
          third line is the contested `TE441T`, "survives dropping the contested line"
          is really "survives reducing to a SINGLE PATIENT".
"""

from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
REPO = HERE.parent.parent

MATRIX = DATA / "GSE60740_series_matrix.txt.gz"
PLATFORM = DATA / "GPL17811_table.txt"
KD2_COUNTS = DATA / "GSE248116_All_samples_data_counts.tsv.gz"
KD2_SOFT = DATA / "GSE248116_family.soft.gz"
PDX_COUNTS = DATA / "GSE165032_RAW_Counts.txt.gz"
MODEL_CSV = DATA / "Model.csv"
EXPR_CSV = DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
CRISPR_CSV = DATA / "CRISPRGeneEffect.csv"

# -------------------------------------------------------------------- free choices, as constants
FLOOR_PERCENTILE = 10.0        # FREE CHOICE 4
MOVE_BAR = 1.0                 # FREE CHOICE 2
FALL_BAR = -0.5                # FREE CHOICE 3
RNASEQ_FLOOR = 0.1             # FREE CHOICE 5
RNASEQ_EXPRESSED = 1.0         # FREE CHOICE 5
CRISPR_DEP_BAR = -0.5          # FREE CHOICE 6
SATURATION_PERCENTILE = 90.0   # FREE CHOICE 7

EWING_SUBTYPE = "Ewing Sarcoma"
CIC_SUBTYPE = "CIC-DUX4 Sarcoma"

# Entrez IDs for the GSE60740 custom-CDF platform (probeset IDs are literally `<entrez>_at`)
PANEL_CDK = {
    595: "CCND1", 894: "CCND2", 898: "CCNE1", 1017: "CDK2", 1019: "CDK4",
    1021: "CDK6", 5925: "RB1", 1029: "CDKN2A", 6502: "SKP2", 5426: "POLE",
}
PANEL_UBE3A = {7337: "UBE3A"}
PANEL_HOUSEKEEPING = {60: "ACTB", 2597: "GAPDH", 203068: "TUBB", 23521: "RPL13A", 5478: "PPIA"}
PANEL_CICTARGETS = {2118: "ETV4", 2119: "ETV5", 1848: "DUSP6", 81848: "SPRY4", 894: "CCND2"}
# K-47-A0(iv), Sim 44's tissue anchors.
# DEFECT D-47-1, RECORDED NOT SILENTLY FIXED (ADR-0025 section 1): the first execution of
# this script used Entrez 260436 for NLRC5 and the reproduction gate FAILED at -0.0068 vs
# Sim 44's -1.9603.  ADR-0030 requires checking that the two runs computed the SAME
# QUANTITY before any figure is treated as wrong.  They did not: 260436 is FDCSP
# ("follicular dendritic cell secreted protein"); NLRC5 is 84166, which is what Sim 44
# used.  SIM 44's FIGURE IS NOT CHALLENGED -- this run's gene mapping was wrong.
PANEL_REPRO = {3106: "HLA-B", 84166: "NLRC5"}

# Sim 44's published K-44-D0 values -- the reproduction target for K-47-B0
SIM44_D0 = {"ETV4": -3.9652, "ETV5": -2.5704, "SPRY4": -2.7973, "DUSP6": -1.3808,
            "CCND2": 0.0926}
# Sim 44's published tissue values -- the reproduction target for K-47-A0(iv)
SIM44_TISSUE = {"HLA-B": -2.5253, "NLRC5": -1.9603}

DEPMAP_GENES = ["UBE3A", "CCND1", "CCND2", "CCNE1", "CDK2", "CDK4", "CDK6", "RB1",
                "CDKN2A", "SKP2", "POLE", "BRD4", "EP300", "CREBBP", "CDK9",
                # DEFECT D-47-2, RECORDED NOT SILENTLY FIXED: the first execution used
                # `POLR2A` as the CRISPR sign-convention control and crashed, because
                # **`POLR2A` HAS NO COLUMN IN THE DepMap 24Q4 CRISPR MATRIX.**  That is a
                # RESOURCE GAP -- not a zero, and emphatically not "POLR2A is not
                # essential" (ADR-0026).  The control is now THREE present pan-essentials
                # so the adequacy gate does not rest on a single gene.
                "POLR2B", "RPL13A", "SNRPD1"]
PANESSENTIAL_CONTROLS = ["POLR2B", "RPL13A", "SNRPD1"]
DEPMAP_DECISION_CRITICAL = ["UBE3A", "CCND2", "CCNE1"]

LOG: list[str] = []


def say(line: str = "") -> None:
    print(line)
    LOG.append(line)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cliffs_delta(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    gt = sum(int(x > y) for x in a for y in b)
    lt = sum(int(x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


# ====================================================================================
def main() -> int:
    verdict: dict = {"sim": 47, "night": 18, "date": "2026-12-29", "arms": {}}

    say("=" * 96)
    say("Sim 47 -- Is `CCND2`'s CIC-DUX4-branch elevation DRIVER-INDEPENDENT?")
    say("          + the first computational test of the UBE3A literature item")
    say("V1 (Rate Limiting) lane -- night 18 -- 2026-12-29")
    say("Research simulation only.  Not medical advice, not a diagnosis, not about anyone.")
    say("=" * 96)

    say("\n## 0. Provenance -- sha256 RECOMPUTED FROM THE BYTES ON DISK THIS SESSION (ADR-0027)")
    say("   No checksum below is copied from a landing page.  Source URLs are in MANIFEST.md.")
    for p in (MATRIX, PLATFORM, MODEL_CSV, EXPR_CSV, CRISPR_CSV):
        if not p.exists():
            say(f"  *** MISSING: {p} -- reported as a failure, nothing invented ***")
            return 2
        say(f"  {p.name:<52} {p.stat().st_size:>13,} B  sha256 {sha256(p)}")
    say("   GSE60740 / GPL17811 were downloaded by Sim 19 on 2026-12-21; the DepMap 24Q4 files")
    say("   on 2026-12-20.  Nothing was downloaded in this session; this run makes NO claim")
    say("   that either source still serves identical bytes today.")

    # ================================================================ platform + GEO cohorts
    plat = pd.read_csv(PLATFORM, sep="\t", skiprows=6, comment="!",
                       dtype={"ENTREZ_GENE_ID": "str"},
                       usecols=["ID", "ENTREZ_GENE_ID", "Description"])
    plat = plat.dropna(subset=["ENTREZ_GENE_ID"])
    by_entrez: dict[int, tuple[str, str]] = {}
    for _, r in plat.iterrows():
        try:
            eid = int(float(r["ENTREZ_GENE_ID"]))
        except (TypeError, ValueError):
            continue
        by_entrez.setdefault(eid, (r["ID"], r["Description"]))
    say(f"\n  GPL17811: {len(by_entrez):,} unique Entrez IDs with a probeset.")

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
    cic_primary, nfat_primary = [], []
    for i in range(n):
        blob = f"{titles[i]} || {per_sample_chars[i]}"
        if "growth medium:" in blob or "cell line" in titles[i]:
            continue
        if "CIC-DUX4 tumor" in blob:
            cic_primary.append(accs[i])
        elif "EWSR1-NFATc2 tumor" in blob:
            nfat_primary.append(accs[i])
    ib120_kd = [accs[i] for i in range(n) if "IB120" in titles[i] and "shRNA" in titles[i]]
    ib120_ev = [accs[i] for i in range(n) if "IB120" in titles[i] and "empty vector" in titles[i]]

    expr_geo = pd.read_csv(MATRIX, sep="\t", comment="!", index_col=0, compression="gzip")
    expr_geo.index = [str(i).strip('"') for i in expr_geo.index]
    expr_geo.columns = [str(c).strip('"') for c in expr_geo.columns]

    say("\n## 1. Cohorts -- ASSAY NAMED PER ADR-0031, INDEPENDENT UNITS PER ADR-0033")
    say("  | cohort | n_lines/samples | n_patients | assay | label provider |")
    say("  |---|---|---|---|---|")
    say(f"  | CIC-DUX4 primary tumour biopsy | {len(cic_primary)} | **{len(cic_primary)}** "
        "(one biopsy per case; no derivative rows) | GSE60740 / GPL17811 array "
        "| GEO submitter (Institut Curie / Delattre) |")
    say(f"  | EWSR1-NFATc2 primary tumour biopsy (THE COMPARATOR) | {len(nfat_primary)} "
        f"| **{len(nfat_primary)}** | same | same |")
    say(f"  | `IB120` + CIC-DUX4 shRNA | {len(ib120_kd)} | **1 line, 1 patient** "
        "(2 shRNAs x 2 replicates of ONE line) | same | same -- ONE PROVIDER |")
    say(f"  | `IB120` + empty vector | {len(ib120_ev)} | **1 line, 1 patient** | same | same |")
    say("")
    say("  *** ADR-0033, stated here and not in a footnote: arm B's n_patients is ONE.  Four")
    say("  shRNA samples are two hairpins x two replicates of a SINGLE cell line from a SINGLE")
    say("  case.  The independent unit is the line, not the sample. ***")
    say("  *** ADR-0032: `IB120`'s disease label rests on ONE provider, the GEO submitter.")
    say("  Cellosaurus and Cell Model Passport were NOT SEARCHED for it in this run.  Recorded")
    say("  as NOT SEARCHED, never as agreement. ***")

    # ============================================================== ARM A -- K-47-A0 FIRST
    say("\n" + "=" * 96)
    say("## 2. ARM A -- `K-47-A0` ADEQUACY GATE, EVALUATED BEFORE ANY CONTRAST IS INTERPRETED")
    say("=" * 96)

    analysed = cic_primary + nfat_primary
    pool = expr_geo[analysed].values.astype(float).ravel()
    FLOOR = float(np.nanpercentile(pool, FLOOR_PERCENTILE))
    say(f"\n  ARRAY DETECTION FLOOR (FREE CHOICE 4) = {FLOOR:.4f} log2 intensity units "
        f"= the {FLOOR_PERCENTILE:.0f}th percentile")
    say(f"  of all {len(pool):,} probeset x sample values in the two primary-tumour cohorts")
    say("  pooled.  NOT the log2(TPM+1) >= 1.0 RNA-seq bar; the two are never interchanged.")

    def contrast_geo(entrez, symbol, ga, gb, with_stats=True):
        hit = by_entrez.get(entrez)
        if hit is None or hit[0] not in expr_geo.index:
            return {"symbol": symbol, "entrez": entrez, "measurable": False,
                    "note": "NO PROBESET ON GPL17811 -- NOT MEASURABLE, never zero"}
        pid, desc = hit
        a = expr_geo.loc[pid, ga].astype(float).values
        b = expr_geo.loc[pid, gb].astype(float).values
        med_a, med_b = float(np.median(a)), float(np.median(b))
        row = {"symbol": symbol, "entrez": entrez, "probeset": pid, "measurable": True,
               "platform_description": desc,
               "median_a": round(med_a, 4), "median_b": round(med_b, 4),
               "delta_median_diff": round(med_a - med_b, 4),
               "a_min": round(float(np.min(a)), 4), "a_max": round(float(np.max(a)), 4),
               "b_min": round(float(np.min(b)), 4), "b_max": round(float(np.max(b)), 4),
               "a_n": len(a), "b_n": len(b),
               "a_at_or_below_floor": int(np.sum(a <= FLOOR)),
               "median_a_at_or_below_floor": bool(med_a <= FLOOR),
               "a_median_above_b_max": bool(med_a > float(np.max(b)))}
        if with_stats and len(a) > 2 and len(b) > 2:
            try:
                row["mannwhitney_p"] = float(mannwhitneyu(a, b, alternative="two-sided").pvalue)
            except ValueError:
                row["mannwhitney_p"] = None
            row["cliffs_delta"] = round(cliffs_delta(a, b), 4)
        return row

    # (i) probe coverage
    say("\n### (i) Probe coverage for the decision-critical genes")
    cov = {}
    for e, s in {**PANEL_CDK, **PANEL_UBE3A}.items():
        hit = by_entrez.get(e)
        cov[s] = bool(hit and hit[0] in expr_geo.index)
        say(f"    {s:<8} entrez {e:<7} probeset "
            f"{(hit[0] if hit else 'NONE'):<14} {'measurable' if cov[s] else '*** NOT MEASURABLE ***'}")
    crit_ok = cov.get("CCND2", False) and cov.get("CCNE1", False)
    say(f"    -> decision-critical (`CCND2` + `CCNE1`) both measurable: {crit_ok}")

    # (ii) group assignment
    say("\n### (ii) Group assignment from sample STRINGS (never column position)")
    grp_ok = (len(cic_primary) == 14 and len(nfat_primary) == 7)
    say(f"    CIC-DUX4 primary = {len(cic_primary)} (bar 14); "
        f"EWSR1-NFATc2 primary = {len(nfat_primary)} (bar 7)  -> {grp_ok}")

    # (iii) housekeeping
    say("\n### (iii) Housekeeping control -- at most 1 of 5 moving by > 1.0 log2")
    hk_rows = [contrast_geo(e, s, cic_primary, nfat_primary) for e, s in PANEL_HOUSEKEEPING.items()]
    hk_movers = [r["symbol"] for r in hk_rows if r.get("measurable")
                 and abs(r["delta_median_diff"]) > MOVE_BAR]
    for r in hk_rows:
        if r.get("measurable"):
            say(f"    {r['symbol']:<8} delta {r['delta_median_diff']:+8.4f}")
    hk_ok = len(hk_movers) <= 1
    say(f"    movers: {len(hk_movers)} of 5 {hk_movers}  -> {hk_ok}")

    # (iv) reproduction
    say("\n### (iv) REPRODUCTION of Sim 44's tissue numbers -- the same-quantity check (ADR-0030)")
    repro_rows = [contrast_geo(e, s, cic_primary, nfat_primary) for e, s in PANEL_REPRO.items()]
    repro_ok = True
    for r in repro_rows:
        tgt = SIM44_TISSUE[r["symbol"]]
        got = r["delta_median_diff"]
        ok = abs(got - tgt) <= 0.001
        repro_ok &= ok
        say(f"    {r['symbol']:<8} Sim 44 {tgt:+8.4f}  this run {got:+8.4f}  "
            f"|diff| {abs(got - tgt):.4f}  {'MATCH' if ok else '*** MISMATCH ***'}")
    say(f"    -> reproduction gate: {repro_ok}")

    a0_pass = crit_ok and grp_ok and hk_ok and repro_ok
    say(f"\n  **`K-47-A0` = {'PASS' if a0_pass else 'FAIL'}** "
        f"(coverage {crit_ok}, groups {grp_ok}, housekeeping {hk_ok}, reproduction {repro_ok})")
    if not a0_pass:
        say("  *** GATE FAILED -> arm A's numbers support NO VERDICT and none is drawn. ***")
    verdict["arms"]["A_gate"] = {"criterion": "K-47-A0", "pass": bool(a0_pass),
                                "coverage": crit_ok, "groups": grp_ok,
                                "housekeeping_movers": hk_movers, "reproduction": repro_ok,
                                "array_floor": round(FLOOR, 4)}

    # ----------------------------------------------------------------- ARM A contrasts
    say("\n" + "=" * 96)
    say("## 3. ARM A -- the CDK panel in CIC-DUX4 PRIMARY TUMOURS (14) vs EWSR1-NFATc2 (7)")
    say("=" * 96)
    say("  Estimator: median/median, ARITHMETIC DIFFERENCE OF MEDIANS on the array's native")
    say("  log2 scale.  No pseudocount, no fold change.  MWU p and Cliff's delta are")
    say("  DESCRIPTIVE and are used in NO criterion (FREE CHOICE 8).")
    say("")
    say("  | gene | CIC med (n=14) | NFATc2 med (n=7) | delta | CIC min..max | cmp min..max "
        "| CIC med > cmp MAX? | at/below floor | Cliff d | MWU p |")
    say("  |---|---|---|---|---|---|---|---|---|---|")
    cdk_rows = [contrast_geo(e, s, cic_primary, nfat_primary) for e, s in PANEL_CDK.items()]
    for r in cdk_rows:
        if not r.get("measurable"):
            say(f"  | *{r['symbol']}* | NOT MEASURABLE ON GPL17811 -- never read as zero |||||||||")
            continue
        say(f"  | *{r['symbol']}* | {r['median_a']:.4f} | {r['median_b']:.4f} | "
            f"**{r['delta_median_diff']:+.4f}** | {r['a_min']:.4f}..{r['a_max']:.4f} | "
            f"{r['b_min']:.4f}..{r['b_max']:.4f} | "
            f"{'**YES**' if r['a_median_above_b_max'] else 'no'} | "
            f"{r['a_at_or_below_floor']}/{r['a_n']} | {r.get('cliffs_delta')} | "
            f"{r.get('mannwhitney_p'):.4g} |")

    ccnd2 = next(r for r in cdk_rows if r["symbol"] == "CCND2")
    d = ccnd2["delta_median_diff"]
    if d <= 0:
        a1 = "a_FIRES_tissue_leg_dies"
    elif not ccnd2["a_median_above_b_max"] or d <= 1.0:
        a1 = "b_DEMOTED_direction_survives_separation_does_not"
    else:
        a1 = "c_REPLICATES"
    say(f"\n  **`K-47-A1` outcome = `{a1}`**  (`CCND2` delta {d:+.4f}; CIC median "
        f"{ccnd2['median_a']:.4f} vs comparator MAXIMUM {ccnd2['b_max']:.4f})")
    say("  *** AND THE PRE-DECLARED CONFOUND, restated because it is binding: this arm's")
    say("  comparator is 7 EWSR1-NFATc2 PRIMARY TUMOURS on an ARRAY.  Sim 41's was 24 DepMap")
    say("  EWING CELL LINES on RNA-seq.  THERE IS NO EWSR1-FLI1 ARM IN GSE60740.  Comparator")
    say("  and assay both change, and this run CANNOT separate them. ***")
    verdict["arms"]["A"] = {"criterion": "K-47-A1", "outcome": a1,
                           "ccnd2": ccnd2, "panel": cdk_rows,
                           "comparator": "EWSR1-NFATc2 primary tumours, n=7",
                           "confound_declared_pre_run": True}

    # ===================================================================== ARM B -- K-47-B0
    say("\n" + "=" * 96)
    say("## 4. ARM B -- `IB120` CIC-DUX4 shRNA (n=4) vs empty vector (n=2)")
    say("=" * 96)
    say("  `K-47-B0` REPRODUCTION GATE FIRST (ADR-0030: establish the two runs computed the")
    say("  SAME QUANTITY before treating any figure as wrong).")
    say("")
    b0_rows = [contrast_geo(e, s, ib120_kd, ib120_ev, with_stats=False)
               for e, s in PANEL_CICTARGETS.items()]
    b0_ok = True
    say("  | gene | Sim 44 | this run | |diff| | match? |")
    say("  |---|---|---|---|---|")
    for r in b0_rows:
        tgt = SIM44_D0[r["symbol"]]
        got = r["delta_median_diff"]
        ok = abs(got - tgt) <= 0.001
        b0_ok &= ok
        say(f"  | *{r['symbol']}* | {tgt:+.4f} | **{got:+.4f}** | {abs(got - tgt):.4f} | "
            f"{'MATCH' if ok else '*** MISMATCH ***'} |")
    say(f"\n  **`K-47-B0` = {'PASS' if b0_ok else 'FAIL'}**")
    fell = [r["symbol"] for r in b0_rows if r["delta_median_diff"] < FALL_BAR]
    say(f"  Action gate re-derived: {len(fell)} of 5 fall below {FALL_BAR} -> {fell}")
    say("  *** SAY '4 of 5', NEVER '5 of 5'. ***" if len(fell) == 4 else "")

    # saturation probe -- FREE CHOICE 7
    ib_pool = expr_geo[ib120_kd + ib120_ev].values.astype(float).ravel()
    sat_cut = float(np.nanpercentile(ib_pool, SATURATION_PERCENTILE))
    say(f"\n  SATURATION PROBE (FREE CHOICE 7, declared pre-run): top-decile cut of all")
    say(f"  {len(ib_pool):,} probeset x sample values in the 6 `IB120` samples = "
        f"{sat_cut:.4f} log2.")
    ccnd2_b = next(r for r in b0_rows if r["symbol"] == "CCND2")
    ccnd2_ev = ccnd2_b["median_b"]
    ccnd2_saturating = ccnd2_ev >= sat_cut
    say(f"    `CCND2` empty-vector median = {ccnd2_ev:.4f}  -> "
        f"{'*** IN THE SATURATING DECILE ***' if ccnd2_saturating else 'NOT in the saturating decile'}")
    say("    Baselines of the genes that DID fall, for comparability:")
    for r in b0_rows:
        if r["symbol"] in fell:
            say(f"      *{r['symbol']:<6}* empty-vector median {r['median_b']:8.4f}  "
                f"delta {r['delta_median_diff']:+.4f}")
    comparable_mover = [r["symbol"] for r in b0_rows if r["symbol"] in fell
                        and abs(r["median_b"] - ccnd2_ev) <= 2.0]
    say(f"    Movers at a baseline within 2.0 log2 of `CCND2`'s: {comparable_mover}")

    say("\n  The rest of the CDK panel in the knockdown arm -- NEVER READ BEFORE in this arm:")
    say("  | gene | shRNA med | empty-vector med | delta | moves (>1.0)? | ev at/below floor? |")
    say("  |---|---|---|---|---|---|")
    bkd_rows = [contrast_geo(e, s, ib120_kd, ib120_ev, with_stats=False)
                for e, s in PANEL_CDK.items()]
    ib_floor = float(np.nanpercentile(ib_pool, FLOOR_PERCENTILE))
    for r in bkd_rows:
        if not r.get("measurable"):
            say(f"  | *{r['symbol']}* | NOT MEASURABLE |||||")
            continue
        say(f"  | *{r['symbol']}* | {r['median_a']:.4f} | {r['median_b']:.4f} | "
            f"**{r['delta_median_diff']:+.4f}** | "
            f"{'**MOVES**' if abs(r['delta_median_diff']) > MOVE_BAR else 'no'} | "
            f"{'YES' if r['median_b'] <= ib_floor else 'no'} |")
    say(f"  (`IB120` array floor, 10th percentile of the 6 IB120 samples = {ib_floor:.4f}.)")

    if not b0_ok:
        b1 = "DISCREPANCY_no_claim_either_way"
    elif ccnd2_b["delta_median_diff"] < FALL_BAR:
        b1 = "KILLED_ccnd2_does_fall"
    elif ccnd2_saturating:
        b1 = "WEAKENED_saturation_alternative_live"
    elif len(fell) >= 3 and comparable_mover:
        b1 = "SURVIVES_THIS_NIGHT_driver_independence_not_excluded"
    else:
        b1 = "WEAKENED_no_comparable_mover"
    say(f"\n  **`K-47-B1` outcome = `{b1}`**")
    verdict["arms"]["B"] = {"criterion_gate": "K-47-B0", "gate_pass": bool(b0_ok),
                           "criterion": "K-47-B1", "outcome": b1,
                           "action_gate_fell": fell, "n_fell_of_5": len(fell),
                           "ccnd2_delta": ccnd2_b["delta_median_diff"],
                           "ccnd2_empty_vector_median": round(ccnd2_ev, 4),
                           "saturation_cut": round(sat_cut, 4),
                           "ccnd2_in_saturating_decile": bool(ccnd2_saturating),
                           "comparable_movers": comparable_mover,
                           "cdk_panel_knockdown": bkd_rows,
                           "n_lines": 1, "n_patients": 1}

    # ========================================================= ARM C -- UBE3A, DepMap + GEO
    say("\n" + "=" * 96)
    say("## 5. ARM C -- `UBE3A`: branch split, knockdown movement, and an EWING-PROXY")
    say("   CRISPR read.  Tonight's literature item, put to data already on disk.")
    say("=" * 96)

    model = pd.read_csv(MODEL_CSV, low_memory=False)
    say(f"\n  Labelling resource and field (ADR-0032): DepMap 24Q4 `Model.csv`, "
        f"`OncotreeSubtype`.  {len(model):,} rows.")
    lab_ew = model.loc[model["OncotreeSubtype"] == EWING_SUBTYPE, "ModelID"].tolist()
    lab_cic = model.loc[model["OncotreeSubtype"] == CIC_SUBTYPE, "ModelID"].tolist()

    header = pd.read_csv(EXPR_CSV, nrows=0)
    first_col = header.columns[0]
    sym2col = {}
    for col in header.columns[1:]:
        sym = col.split(" (")[0]
        if sym in DEPMAP_GENES and sym not in sym2col:
            sym2col[sym] = col
    missing = [g for g in DEPMAP_GENES if g not in sym2col]
    missing_crit = [g for g in DEPMAP_DECISION_CRITICAL if g not in sym2col]
    say(f"  expression columns resolved: {len(sym2col)}/{len(DEPMAP_GENES)}; "
        f"missing {missing or 'none'}")
    if missing_crit:
        say(f"  *** DECISION-CRITICAL MISSING: {missing_crit} -> NOT MEASURABLE, never zero ***")
    expr_dm = pd.read_csv(EXPR_CSV, usecols=[first_col] + list(sym2col.values()))
    expr_dm = expr_dm.rename(columns={first_col: "ModelID",
                                      **{v: k for k, v in sym2col.items()}}).set_index("ModelID")
    ew_x = [m for m in lab_ew if m in expr_dm.index]
    cic_x = [m for m in lab_cic if m in expr_dm.index]

    # CRISPR -- for n_both and the Ewing-proxy dependency read
    chdr = pd.read_csv(CRISPR_CSV, nrows=0)
    cfirst = chdr.columns[0]
    csym2col = {}
    for col in chdr.columns[1:]:
        sym = col.split(" (")[0]
        if sym in DEPMAP_GENES and sym not in csym2col:
            csym2col[sym] = col
    crispr = pd.read_csv(CRISPR_CSV, usecols=[cfirst] + list(csym2col.values()))
    crispr = crispr.rename(columns={cfirst: "ModelID",
                                    **{v: k for k, v in csym2col.items()}}).set_index("ModelID")
    ew_c = [m for m in lab_ew if m in crispr.index]
    cic_c = [m for m in lab_cic if m in crispr.index]
    n_both_ew = len(set(ew_x) & set(ew_c))
    n_both_cic = len(set(cic_x) & set(cic_c))

    name_of = dict(zip(model["ModelID"], model["StrippedCellLineName"]))
    pat_of = dict(zip(model["ModelID"], model["PatientID"]))

    say("\n### ADR-0031 + ADR-0033 -- assay coverage AND independent units, one row per branch")
    say("  | branch (DepMap 24Q4 `Model.csv`.`OncotreeSubtype`) | labelled | in 24Q4 EXPRESSION "
        "| in 24Q4 CRISPR | **n_both** | **n_patients (expression)** |")
    say("  |---|---|---|---|---|---|")
    for nm, lab, xs, cs, nb in ((EWING_SUBTYPE, lab_ew, ew_x, ew_c, n_both_ew),
                                (CIC_SUBTYPE, lab_cic, cic_x, cic_c, n_both_cic)):
        npat = len({pat_of.get(m) for m in xs})
        say(f"  | `{nm}` | {len(lab)} | {len(xs)} | {len(cs)} | **{nb}** | **{npat}** |")

    say("\n  Per-patient breakdown of the CIC-DUX4 expression branch (ADR-0033 -- the smaller")
    say("  n is the n the claim rests on):")
    from collections import Counter
    cic_pats = Counter(pat_of.get(m) for m in cic_x)
    for m in cic_x:
        say(f"    {m}  {name_of.get(m, '?'):<12} PatientID {pat_of.get(m)}  "
            f"(rows from this patient in the branch: {cic_pats[pat_of.get(m)]})")
    say(f"  -> **{len(cic_x)} LINES but {len(cic_pats)} PATIENTS.**  Every '{len(cic_x)} of "
        f"{len(cic_x)} CIC-DUX4 lines' in this lane is biologically "
        f"'{len(cic_pats)} of {len(cic_pats)} patients'.")
    ew_pats = Counter(pat_of.get(m) for m in ew_x)
    multi_ew = {p: c for p, c in ew_pats.items() if c > 1}
    say(f"  Ewing expression branch: {len(ew_x)} lines / {len(ew_pats)} patients; patients "
        f"contributing >1 row: {multi_ew or 'none'}")
    say(f"  Ewing CRISPR branch: {len(ew_c)} lines / "
        f"{len({pat_of.get(m) for m in ew_c})} patients.")
    say("  *** `L-D1-CRISPR-N0` holds and is re-derived here from the positive side: "
        f"n_both on the CIC-DUX4 branch = {n_both_cic}.  EVERY CRISPR NUMBER BELOW IS AN")
    say("  EWING-PROXY P1 NUMBER. ***")

    # K-47-C0
    say("\n### `K-47-C0` ADEQUACY, EVALUATED FIRST")
    ube3a_expr_ok = "UBE3A" in expr_dm.columns
    ube3a_crispr_ok = "UBE3A" in crispr.columns
    ube3a_geo_ok = cov.get("UBE3A", False)
    say(f"    (i) `UBE3A` in DepMap expression: {ube3a_expr_ok}; in DepMap CRISPR: "
        f"{ube3a_crispr_ok}; on GPL17811: {ube3a_geo_ok}")
    say("    (ii) sign-convention control: pan-essential median gene effect in the "
        f"{len(ew_c)} Ewing CRISPR lines must be <= -1.0")
    say("         *** `POLR2A` HAS NO COLUMN IN THE 24Q4 CRISPR MATRIX -- a RESOURCE GAP,")
    say("         never a zero and never 'not essential' (ADR-0026, defect D-47-2). ***")
    pan_meds = {}
    for g in PANESSENTIAL_CONTROLS:
        if g in crispr.columns:
            pan_meds[g] = round(float(np.median(crispr.loc[ew_c, g].dropna())), 4)
            say(f"         {g:<8} median gene effect {pan_meds[g]:+.4f}")
        else:
            say(f"         {g:<8} NOT IN THE MATRIX")
    polr2a_med = pan_meds.get("POLR2B")
    sign_ok = bool(pan_meds) and all(v <= -1.0 for v in pan_meds.values())
    say(f"         -> all {len(pan_meds)} controls <= -1.0: {sign_ok}")
    c0_pass = ube3a_expr_ok and sign_ok
    say(f"  **`K-47-C0` = {'PASS' if c0_pass else 'FAIL'}**")

    # (i) branch split
    say("\n### C(i) `UBE3A` branch split -- DepMap 24Q4 EXPRESSION, log2(TPM+1)")
    say("  Estimator: median/median, arithmetic difference of medians.  No pseudocount.")
    def dm_row(gene):
        if gene not in expr_dm.columns:
            return {"gene": gene, "measurable": False}
        ev = expr_dm.loc[ew_x, gene].dropna().astype(float)
        cv = expr_dm.loc[cic_x, gene].dropna().astype(float)
        return {"gene": gene, "measurable": True,
                "ewing_median": round(float(ev.median()), 4),
                "ewing_min": round(float(ev.min()), 4), "ewing_max": round(float(ev.max()), 4),
                "ewing_n": int(ev.size),
                "cic_values": {name_of.get(m, m): round(float(expr_dm.loc[m, gene]), 4)
                               for m in cic_x},
                "cic_median": round(float(cv.median()), 4),
                "delta_median_diff": round(float(cv.median() - ev.median()), 4),
                "n_cic_above_ewing_median": int((cv > ev.median()).sum()),
                "n_cic_above_ewing_max": int((cv > ev.max()).sum()),
                "ewing_n_at_floor": int((ev <= RNASEQ_FLOOR).sum()),
                "cic_n_at_floor": int((cv <= RNASEQ_FLOOR).sum())}

    dm_rows = [dm_row(g) for g in ["UBE3A", "CCND2", "CCNE1", "CDK4", "CCND1"]]
    say("  | gene | Ewing med (n=%d) | Ewing min..max | **the 3 CIC values, individually** "
        "| CIC med | delta | >Ewing med | >Ewing MAX |" % len(ew_x))
    say("  |---|---|---|---|---|---|---|---|")
    for r in dm_rows:
        if not r["measurable"]:
            say(f"  | *{r['gene']}* | NOT IN THE MATRIX -- NOT MEASURABLE, never zero |||||||")
            continue
        vals = " / ".join(f"{k} **{v}**" for k, v in r["cic_values"].items())
        say(f"  | *{r['gene']}* | {r['ewing_median']:.4f} | "
            f"{r['ewing_min']:.4f}..{r['ewing_max']:.4f} | {vals} | {r['cic_median']:.4f} | "
            f"**{r['delta_median_diff']:+.4f}** | {r['n_cic_above_ewing_median']}/3 | "
            f"{r['n_cic_above_ewing_max']}/3 |")

    # (ii) knockdown movement
    say("\n### C(ii) `UBE3A` in the `IB120` CIC-DUX4 knockdown arm")
    ube3a_kd = contrast_geo(7337, "UBE3A", ib120_kd, ib120_ev, with_stats=False)
    if ube3a_kd.get("measurable"):
        say(f"    shRNA median {ube3a_kd['median_a']:.4f} vs empty vector "
            f"{ube3a_kd['median_b']:.4f}  ->  delta **{ube3a_kd['delta_median_diff']:+.4f}** "
            f"({'MOVES' if abs(ube3a_kd['delta_median_diff']) > MOVE_BAR else 'does NOT move'}"
            f", bar {MOVE_BAR})")
    else:
        say("    NOT MEASURABLE on GPL17811 -- never read as zero (ADR-0026).")

    # (iii) Ewing-proxy CRISPR
    say("\n### C(iii) `UBE3A` CRISPR gene effect -- EWING-PROXY P1, `n_both` on the CIC branch = 0")
    say(f"  | gene | median GE ({len(ew_c)} Ewing CRISPR lines) | min..max | lines <= {CRISPR_DEP_BAR} "
        "| median GE (all lines) | lines in matrix |")
    say("  |---|---|---|---|---|---|")
    crispr_rows = []
    for g in ["UBE3A", "POLR2B", "RPL13A", "SNRPD1", "BRD4", "EP300", "CREBBP", "CDK9", "CDK4", "CDK6",
              "CCND1", "CCND2", "CCNE1", "RB1", "CDK2", "SKP2"]:
        if g not in crispr.columns:
            say(f"  | *{g}* | NOT IN THE CRISPR MATRIX -- not measurable |||||")
            continue
        v = crispr.loc[ew_c, g].dropna().astype(float)
        allv = crispr[g].dropna().astype(float)
        row = {"gene": g, "ewing_median_ge": round(float(v.median()), 4),
               "ewing_min": round(float(v.min()), 4), "ewing_max": round(float(v.max()), 4),
               "ewing_n_dependent": int((v <= CRISPR_DEP_BAR).sum()), "ewing_n": int(v.size),
               "all_lines_median_ge": round(float(allv.median()), 4), "all_n": int(allv.size)}
        crispr_rows.append(row)
        say(f"  | *{g}* | **{row['ewing_median_ge']:+.4f}** | "
            f"{row['ewing_min']:+.4f}..{row['ewing_max']:+.4f} | "
            f"**{row['ewing_n_dependent']}/{row['ewing_n']}** | "
            f"{row['all_lines_median_ge']:+.4f} | {row['all_n']:,} |")

    ube3a_dm = next(r for r in dm_rows if r["gene"] == "UBE3A")
    enriched = ube3a_dm.get("n_cic_above_ewing_median", 0) >= 2
    moved = (ube3a_kd.get("measurable", False)
             and abs(ube3a_kd.get("delta_median_diff", 0.0)) > MOVE_BAR)
    c1 = ("SURVIVES" if (enriched or moved) else "DIES_enrichment_reading_only")
    say(f"\n  **`K-47-C1` outcome = `{c1}`**  (above Ewing median in "
        f"{ube3a_dm.get('n_cic_above_ewing_median')}/3 lines = "
        f"{ube3a_dm.get('n_cic_above_ewing_median')}/2 patients; moves on knockdown: {moved})")
    say("  *** SCOPE, declared before the run and binding: this criterion tests ONLY the")
    say("  ENRICHMENT reading.  It CANNOT falsify the Front Oncol 2026 claim that UBE3A is a")
    say("  transcriptional coactivator ESSENTIAL for CIC::DUX4 biology -- a coactivator can be")
    say("  an essential dependency at CONSTANT EXPRESSION, and expression is not dependency. ***")
    verdict["arms"]["C"] = {"criterion_gate": "K-47-C0", "gate_pass": bool(c0_pass),
                           "panessential_median_ge_ewing": pan_meds, "polr2a_in_matrix": False,
                           "criterion": "K-47-C1", "outcome": c1,
                           "expression_branch_split": dm_rows,
                           "ube3a_knockdown": ube3a_kd,
                           "crispr_ewing_proxy": crispr_rows,
                           "n_both_cic": n_both_cic, "n_both_ewing": n_both_ew,
                           "cic_n_lines": len(cic_x), "cic_n_patients": len(cic_pats),
                           "ewing_n_lines_expression": len(ew_x),
                           "ewing_n_patients_expression": len(ew_pats),
                           "scope_note": ("tests the ENRICHMENT reading only; cannot falsify "
                                          "an essential-dependency claim")}

    # ============================= ARM E -- GSE248116, SECOND INDEPENDENT KNOCKDOWN PROVIDER
    say("\n" + "=" * 96)
    say("## 6. ARM E -- GSE248116: a SECOND, INDEPENDENT CIC-DUX4 KNOCKDOWN PROVIDER")
    say("   CDS1 + CDS2 lines, siRNA-Q and siRNA-S against CIC-DUX4, RNA-seq COUNTS.")
    say("   Relayed to this lane by the orchestrator; read by Sim 39 for OTHER genes and")
    say("   NEVER for `CCND2`, so this is new work on a cached resource, not a re-run.")
    say("=" * 96)
    say("\n  ESTIMATOR, declared before the computation (ADR-0030): counts -> CPM")
    say("  (= count / library total x 1e6, library total over ALL genes in the matrix) ->")
    say("  contrast = **log2((CPM_knockdown + 1) / (CPM_control + 1))**.  The PSEUDOCOUNT IS")
    say("  +1 ON THE CPM SCALE and it is part of the contrast statistic.  n = 1 vs 1 per")
    say("  contrast, so there is NO aggregation inside a contrast; the four contrasts are")
    say("  reported INDIVIDUALLY and their MEDIAN is reported separately as a summary.")

    kd2 = pd.read_csv(KD2_COUNTS, sep="\t", index_col=0, compression="gzip")
    kd2.columns = [c.strip('"').strip('\u201c').strip('\u201d') for c in kd2.columns]
    kd2.index = [str(i).strip('"') for i in kd2.index]
    sym_of = {i: i.split("_", 1)[1] if "_" in i else i for i in kd2.index}
    libtot = kd2.sum(axis=0)
    cpm2 = kd2.divide(libtot, axis=1) * 1e6
    say(f"\n  Matrix {kd2.shape[0]:,} genes x {kd2.shape[1]} samples.  Library totals: "
        f"{libtot.min():,.0f} .. {libtot.max():,.0f} counts.")
    say(f"  Samples: {list(kd2.columns)}")

    PAIRS = [("CDS1", "KDQ", "L3_CDS1_CIC_DUX4_KDQ_Rep1", "L3_CDS1_CTRL_Rep1"),
             ("CDS1", "KDS", "L3_CDS1_CIC_DUX4_KDS_Rep1", "L3_CDS1_CTRL_Rep1"),
             ("CDS2", "KDQ", "L4_CDS2_CIC_DUX4_KDQ_Rep1", "L4_CDS2_CTRL_Rep1"),
             ("CDS2", "KDS", "L4_CDS2_CIC_DUX4_KDS_Rep1", "L4_CDS2_CTRL_Rep1")]
    DEG = [("Exp_A", "CDS2_Degrader_Exp_A_100_mM", "CDS2_Degrader_Exp_A_control"),
           ("Exp_B", "CDS2_Degrader_Exp_B_100_mM", "CDS2_Degrader_Exp_B_control")]
    missing_cols = [c for _, _, a, b in PAIRS for c in (a, b) if c not in cpm2.columns]
    say(f"  Knockdown-pair columns missing: {missing_cols or 'none'}")

    def e_contrast(symbol, a_col, b_col):
        ids = [i for i in kd2.index if sym_of[i] == symbol]
        if not ids:
            return None
        i = max(ids, key=lambda x: float(kd2.loc[x].sum()))
        ca, cb = float(cpm2.loc[i, a_col]), float(cpm2.loc[i, b_col])
        return {"gene": symbol, "gene_id": i, "cpm_a": round(ca, 4), "cpm_b": round(cb, 4),
                "delta_log2_pc1": round(float(np.log2((ca + 1.0) / (cb + 1.0))), 4)}

    E_GENES = ["ETV4", "ETV5", "DUSP6", "SPRY4", "CCND2", "CCND1", "CCNE1", "CDK4",
               "CDK6", "RB1", "CDKN2A", "UBE3A", "ACTB", "GAPDH", "RPL13A"]
    say("\n  | gene | CDS1/KDQ | CDS1/KDS | CDS2/KDQ | CDS2/KDS | **median of 4** | ctrl CPM "
        "CDS1 / CDS2 |")
    say("  |---|---|---|---|---|---|---|")
    e_table: dict[str, dict] = {}
    for g in E_GENES:
        cells = []
        for line, si, a, b in PAIRS:
            r = e_contrast(g, a, b) if not missing_cols else None
            cells.append(r)
        if any(c is None for c in cells):
            say(f"  | *{g}* | NOT FOUND IN GSE248116 -- not measurable, never zero |||||| ")
            continue
        ds = [c["delta_log2_pc1"] for c in cells]
        med = float(np.median(ds))
        e_table[g] = {"deltas": ds, "median": round(med, 4),
                      "ctrl_cpm_cds1": cells[0]["cpm_b"], "ctrl_cpm_cds2": cells[2]["cpm_b"],
                      "gene_id": cells[0]["gene_id"],
                      "n_fell": int(sum(1 for x in ds if x < FALL_BAR))}
        say(f"  | *{g}* | {ds[0]:+.4f} | {ds[1]:+.4f} | {ds[2]:+.4f} | {ds[3]:+.4f} | "
            f"**{med:+.4f}** | {cells[0]['cpm_b']:.2f} / {cells[2]['cpm_b']:.2f} |")

    say("\n  ### `K-47-E0` ACTION GATE, EVALUATED FIRST -- the FOUR non-`CCND2` targets")
    gate_genes = ["ETV4", "ETV5", "DUSP6", "SPRY4"]
    gate_fell = [g for g in gate_genes if g in e_table and e_table[g]["median"] < FALL_BAR]
    hk_e = [g for g in ("ACTB", "GAPDH", "RPL13A")
            if g in e_table and abs(e_table[g]["median"]) > MOVE_BAR]
    e0_pass = len(gate_fell) >= 3
    say(f"    falls (median of 4 contrasts < {FALL_BAR}): {len(gate_fell)} of 4 -> {gate_fell}")
    say(f"    housekeeping movers (|median| > {MOVE_BAR}): {len(hk_e)} of 3 -> {hk_e}")
    say(f"  **`K-47-E0` = {'PASS' if e0_pass else 'FAIL'}**  (bar: >= 3 of 4)")
    say("    *** `CCND2` is EXCLUDED from this gate on purpose: it is the gene under test,")
    say("    and Sim 44's five-gene gate contained it.  Stated pre-run. ***")

    if not e0_pass:
        e1 = "GATE_FAILED_no_verdict_either_way"
    elif "CCND2" not in e_table:
        e1 = "CCND2_NOT_MEASURABLE"
    elif e_table["CCND2"]["n_fell"] >= 3:
        e1 = "KILLED_ccnd2_falls_on_a_second_provider"
    else:
        e1 = "SURVIVES_second_independent_provider"
    if "CCND2" in e_table:
        say(f"\n  `CCND2`: falls in **{e_table['CCND2']['n_fell']} of 4** knockdown contrasts "
            f"(bar for the kill: >= 3 of 4); median {e_table['CCND2']['median']:+.4f}")
    say(f"  **`K-47-E1` outcome = `{e1}`**")

    say("\n  ### `K-47-E2` EXPLORATORY -- the p300 DEGRADER arm (dGBP1, CDS2), NO criterion")
    say("  | gene | Exp_A | Exp_B | median | |")
    say("  |---|---|---|---|---|")
    deg_table = {}
    for g in ["ETV4", "CCND2", "CCND1", "CCNE1", "CDK4", "UBE3A", "ACTB"]:
        cells = [e_contrast(g, a, b) for _, a, b in DEG]
        if any(c is None for c in cells):
            continue
        ds = [c["delta_log2_pc1"] for c in cells]
        deg_table[g] = {"deltas": ds, "median": round(float(np.median(ds)), 4)}
        say(f"  | *{g}* | {ds[0]:+.4f} | {ds[1]:+.4f} | **{np.median(ds):+.4f}** | "
            f"{'FALLS' if np.median(ds) < FALL_BAR else ''} |")
    say("  Compare Sim 34 (night 11, a DIFFERENT line and a bromodomain INHIBITOR rather than")
    say("  a degrader): `CCND2` -1.833.  A degrader and an inhibitor are not the same")
    say("  perturbation and this is a comparison, not a reproduction.")

    verdict["arms"]["E"] = {"series": "GSE248116", "criterion_gate": "K-47-E0",
                           "gate_pass": bool(e0_pass), "gate_fell": gate_fell,
                           "housekeeping_movers": hk_e,
                           "criterion": "K-47-E1", "outcome": e1,
                           "estimator": "log2((CPM_kd + 1)/(CPM_ctrl + 1)), pseudocount +1 on CPM",
                           "per_gene": e_table, "degrader_exploratory": deg_table,
                           "n_lines": 2, "n_patients": "NOT ESTABLISHED from the SOFT file",
                           "label_provider": "GEO submitter only; Cellosaurus NOT SEARCHED"}

    # ============================================= ARM F -- GSE165032, the THIRD resource
    say("\n" + "=" * 96)
    say("## 7. ARM F -- GSE165032: 4 CIC-DUX4 vs 4 Ewing patient-derived models (3rd resource)")
    say("=" * 96)
    say("  ESTIMATOR (ADR-0030): counts -> CPM per sample -> MEDIAN over the 4 models per")
    say("  group -> contrast = log2((med_CIC + pc)/(med_Ewing + pc)).  Reported at BOTH")
    say("  pc = +1 (Sim 29's choice -- so the reproduction compares the SAME QUANTITY) and")
    say("  pc = +0.5 (the ADR-0030 clarification).  A DIFFERING PSEUDOCOUNT IS A DIFFERENT")
    say("  QUANTITY, NOT A FAILED REPRODUCTION.")

    pdx = pd.read_csv(PDX_COUNTS, sep="\t", index_col=0, compression="gzip")
    pdx.index = [str(i).strip('"') for i in pdx.index]
    cic_cols = [c for c in pdx.columns if "CIC-DUX4" in c]
    ew_cols = [c for c in pdx.columns if "Ewing" in c]
    cpm_pdx = pdx.divide(pdx.sum(axis=0), axis=1) * 1e6
    say(f"\n  {pdx.shape[0]:,} genes; CIC-DUX4 models n = {len(cic_cols)}, Ewing n = "
        f"{len(ew_cols)}.  **n_patients NOT ESTABLISHED from this file** -- the series gives")
    say("  no PatientID field, so ADR-0033's independent-unit count cannot be verified here")
    say("  and is recorded as UNKNOWN rather than assumed to be 4.")

    def f_row(symbol):
        if symbol not in cpm_pdx.index:
            return {"gene": symbol, "measurable": False}
        a = cpm_pdx.loc[symbol, cic_cols].astype(float).values
        b = cpm_pdx.loc[symbol, ew_cols].astype(float).values
        ma, mb = float(np.median(a)), float(np.median(b))
        return {"gene": symbol, "measurable": True,
                "cic_cpm": [round(float(x), 3) for x in a],
                "ewing_cpm": [round(float(x), 3) for x in b],
                "cic_median_cpm": round(ma, 4), "ewing_median_cpm": round(mb, 4),
                "contrast_pc1": round(float(np.log2((ma + 1.0) / (mb + 1.0))), 4),
                "contrast_pc05": round(float(np.log2((ma + 0.5) / (mb + 0.5))), 4)}

    say("\n  | gene | CIC median CPM | Ewing median CPM | **contrast pc=+1** | contrast pc=+0.5 |")
    say("  |---|---|---|---|---|")
    f_rows = [f_row(g) for g in ["ETV4", "CCND2", "CCND1", "CCNE1", "CDK4", "CDK6", "RB1",
                                 "CDKN2A", "UBE3A", "ACTB", "GAPDH"]]
    for r in f_rows:
        if not r["measurable"]:
            say(f"  | *{r['gene']}* | NOT IN THE MATRIX -- not measurable, never zero ||||")
            continue
        say(f"  | *{r['gene']}* | {r['cic_median_cpm']:.3f} | {r['ewing_median_cpm']:.3f} | "
            f"**{r['contrast_pc1']:+.4f}** | {r['contrast_pc05']:+.4f} |")

    etv4_f = next(r for r in f_rows if r["gene"] == "ETV4")
    f0_pass = etv4_f.get("measurable") and etv4_f["contrast_pc1"] > 0
    say(f"\n  **`K-47-F0` entity control = {'PASS' if f0_pass else 'FAIL'}** "
        f"(*ETV4* contrast {etv4_f.get('contrast_pc1')}, must be > 0)")
    ccnd2_f = next(r for r in f_rows if r["gene"] == "CCND2")
    if not f0_pass:
        f1 = "GATE_FAILED_no_verdict"
    elif not ccnd2_f.get("measurable") or ccnd2_f["contrast_pc1"] <= 0:
        f1 = "DIES_ccnd2_not_elevated_in_this_resource"
    else:
        f1 = "AGREES_ccnd2_elevated_on_cic_side"
    say(f"  **`K-47-F1` outcome = `{f1}`**  (`CCND2` contrast pc=+1 "
        f"{ccnd2_f.get('contrast_pc1')}; Sim 29's published entity-control figure for the same")
    say("  gene in the same series is **+1.10**, and the comparison below is a SAME-QUANTITY")
    say("  check under ADR-0030, not an independent night.)")
    if ccnd2_f.get("measurable"):
        say(f"    |this run (pc=+1) - Sim 29 (+1.10)| = "
            f"{abs(ccnd2_f['contrast_pc1'] - 1.10):.4f}")
    verdict["arms"]["F"] = {"series": "GSE165032", "criterion_gate": "K-47-F0",
                           "gate_pass": bool(f0_pass), "criterion": "K-47-F1",
                           "outcome": f1, "rows": f_rows,
                           "n_lines": len(cic_cols), "n_patients": "NOT ESTABLISHED",
                           "sim29_published_ccnd2": 1.10}

    # ------------------------------------------------------------------------- outputs
    say("\n" + "=" * 96)
    say("## 8. CRITERIA SUMMARY")
    say("=" * 96)
    say("  | criterion | pre-registered statement | outcome |")
    say("  |---|---|---|")
    say(f"  | `K-47-A0` | adequacy: coverage + 14/7 groups + housekeeping <=1/5 + reproduce "
        f"Sim 44's tissue *HLA-B*/-*NLRC5* to 0.001 | **{'PASS' if a0_pass else 'FAIL'}** |")
    say(f"  | `K-47-A1` | `CCND2` tissue replication, three declared outcomes | **{a1}** |")
    say(f"  | `K-47-B0` | reproduce Sim 44's five `K-44-D0` values to 0.001 "
        f"| **{'PASS' if b0_ok else 'FAIL'}** |")
    say(f"  | `K-47-B1` | `CCND2` driver-independence in `IB120` | **{b1}** |")
    say(f"  | `K-47-C0` | `UBE3A` present + `POLR2A` sign control <= -1.0 "
        f"| **{'PASS' if c0_pass else 'FAIL'}** |")
    say(f"  | `K-47-C1` | `UBE3A` branch-ENRICHMENT reading (scope-limited) | **{c1}** |")
    say(f"  | `K-47-E0` | GSE248116 action gate, 4 non-`CCND2` targets, >= 3 of 4 fall "
        f"| **{'PASS' if e0_pass else 'FAIL'}** |")
    say(f"  | `K-47-E1` | `CCND2` falls in >= 3 of 4 contrasts on a SECOND provider => killed "
        f"| **{e1}** |")
    say(f"  | `K-47-E2` | exploratory p300-degrader arm, no bar set in advance | reported |")
    say(f"  | `K-47-F0` | GSE165032 entity control, *ETV4* higher on the CIC side "
        f"| **{'PASS' if f0_pass else 'FAIL'}** |")
    say(f"  | `K-47-F1` | `CCND2` elevated on the CIC side in the third resource | **{f1}** |")

    (HERE / "sim47_verdict.json").write_text(json.dumps(verdict, indent=2, default=str))
    rows = []
    for r in cdk_rows:
        rows.append({"arm": "A_tissue", **r})
    for r in bkd_rows + b0_rows:
        rows.append({"arm": "B_knockdown", **r})
    pd.DataFrame(rows).to_csv(HERE / "sim47_per_gene.csv", index=False)
    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
    say("\n  Wrote sim47_verdict.json, sim47_per_gene.csv, run_log.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
