#!/usr/bin/env python3
"""
Sim 56 -- THE CONSTRUCT SIDE OF THE PRAME LEAD: is the cancer-testis antigen a coherent thing
          for an mRNA construct to ENCODE in this phenotype class at all?  Measured in
          CIC-DUX4 PRIMARY TUMOURS (14 patients), not cell lines, and tested for whether the
          antigen is FUSION-DRIVEN using the IB120 CIC-DUX4-shRNA arm.
==============================================================================================
Night 21 - 2026-12-31 - `mrna-vaccine-research` lane - branch `AmmarArnt/nightly-research-n21`,
cut from `origin/main` @ 1799b0c.  Interpreter: the main checkout's venv.

THIS IS NOT A TREATMENT RECOMMENDATION, NOT A DIAGNOSIS, NOT A TESTING RECOMMENDATION, AND NOT
ABOUT ANY INDIVIDUAL (`SCOPE.md`, normative).  Research simulation / hypothesis generation only.
The unit of analysis is a DISEASE PHENOTYPE, never a person.

==============================================================================================
WHY THIS RUN EXISTS -- AND THE FALSIFIER WAS PRE-REGISTERED BY A PREVIOUS NIGHT, NOT BY ME
==============================================================================================
`simulation-output/mrna-vaccine-research/mrna-night19-summary.md` section 14, forward hypothesis
`FH-19-1`, states its own falsifier VERBATIM and it was written before this script existed:

    "Fails if `PRAME` transcript is NOT elevated in CIC-DUX4 relative to Ewing in the DepMap
     round-cell expression matrix with the branches reported INDIVIDUALLY (ADR-0029 ...), or if
     `PRAME` sits at or below the array detection floor in CIC-DUX4 primary tumours in GSE60740
     (14 tumours / 14 patients), or if PRAME protein is reported positive at comparable
     frequency in a class-I-competent round-cell comparator."

                            *** AND THE FIRST CLAUSE WAS ALREADY ANSWERED ***

**Sim 43 (night 17, the V4 lane) had ALREADY COMPUTED `PRAME` in DepMap, branch-split, two
nights BEFORE night 19 wrote that falsifier**, in `sims/43-surfaceome-branch-split/
sim43_per_gene.csv`:

    PRAME | ewing_median 5.5519 | ewing_min 0.0566 | ewing_max 8.4122 | ewing_n_at_floor 1
          | cic_median 6.4484 | cic_values [3.0618, 7.0178, 6.4484]
          | delta_median +0.8965 | cic_expressed True | branch_absent False

So clause 1 does NOT fire (PRAME is not branch-absent in the CIC lines) -- **but it also does
not support the IHC contrast's MAGNITUDE: +0.90 log2 is less than two-fold, and the CIC values
are heterogeneous, with the low value (3.0618) belonging to `TE441T`, the contested-label
line.**  Night 19 pre-registered a falsifier against a quantity its own project had already
computed and nobody connected the two.  **That is RECORDED here as a bookkeeping defect, not
quietly fixed (ADR-0025 section 1), and it is why this script does NOT re-run the DepMap
clause.**  Re-reading DepMap would be `NO -- same run` on data, method and assumption.

**What is left genuinely unrun is clause 2, and it is the better of the two:**

    cell lines, 3 lines / 2 PATIENTS (ADR-0033)  ->  14 CIC-DUX4 primary tumours, 14 PATIENTS
    RNA-seq (DepMap 24Q4)                        ->  expression ARRAY (GPL17811)
    DepMap label provider, `TE441T` contested    ->  GEO submitter (Institut Curie / Delattre)
    bulk CD99-high cell line                     ->  tumour + stroma + infiltrate
    expression only                              ->  + a FUSION-PERTURBATION arm (Arm D)

Independent on DATA, ASSAY, PROVIDER and -- in Arm D -- on DIRECTION.

==============================================================================================
SCOPE OF THIS RUN AGAINST THE CONCURRENT V4 LANE -- read before interpreting anything
==============================================================================================
**V4 owns the PRESENTATION axis on night 21 and this script does not compute it.**  The
class-I / `TAP1` / `PSMB9` module appears here in exactly ONE role: as the **REPRODUCTION GATE**
that proves this pipeline computes the same quantity this repository already computed from this
same dataset on night 5 (`L-D1-MHCI`).  It is **pipeline validation, not a presentation
finding**, no criterion of this run rests on it, and nothing in this script may be read as a
second night for `L-V4-IFN-INPUT`.

The question THIS run asks is the construct-side one and only that:
**does the antigen a construct would encode actually EXIST in this tumour class, and is its
expression DRIVEN BY THE FUSION (hence driver-contingent) or independent of it?**

==============================================================================================
WHAT THIS RUN CANNOT DO -- stated before the result, not after
==============================================================================================
  * It is **TRANSCRIPT**.  It is not protein, it is not peptide, and it is NOT presentation.
    For a vaccine antigen the chain is transcript -> protein -> proteasomal processing -> TAP
    transport -> pMHC-I on the surface.  **This run measures the FIRST link only.**  A positive
    result here is NECESSARY and nowhere near SUFFICIENT.  `L-V4-IMMUNOPEPTIDOME` stays
    `NOT RUN`.
  * **Bulk tissue cannot assign a transcript to a compartment.**  A primary tumour biopsy
    contains tumour, stroma and infiltrate.  That is simultaneously why it escapes the
    cell-line bias AND why it cannot say the signal is tumour-intrinsic.  Both halves carried.
    (This is the same ambiguity `K-49-S1` hit for `SLFN11` on night 19: infiltrate cannot be
    excluded.  It is a DESIGN limit of bulk tissue, not a defect of this run.)
  * **The comparator is NOT Ewing sarcoma.**  GSE60740's non-CIC primary tumours are
    **EWSR1-NFATc2**, n = 7 -- a DIFFERENT ENTITY from EWSR1::ETS Ewing sarcoma, and from the
    10 Ewing cases in the PMID 37477762 IHC series.  **Arm B therefore CANNOT test the
    "CIC vs Ewing" differential clause of FH-19-1 and does not claim to.**  Declared here,
    before the computation, so the result cannot later be read as that test.
  * It cannot test dependency or drug sensitivity.  Arm D is **shRNA knockdown** = a
    PERTURBATION, not a genetic-dependency screen; the CIC branch has **n = 0 CRISPR**
    (ADR-0031) and this does not close that.
  * It says nothing whatever about any vaccine, any vaccination, or any person.

==============================================================================================
FREE CHOICES, DECLARED BEFORE THE COMPUTATION (ADR-0030)
==============================================================================================
1. ESTIMATOR, by name.  Group summary = **median** of the group's per-sample log2 intensities.
   Contrast = **arithmetic difference of medians**, `delta = median(CIC) - median(comparator)`,
   on the array's **native log2 intensity scale**.
   **NO PSEUDOCOUNT ANYWHERE.  NO FOLD CHANGE ANYWHERE.  NO TRANSFORM APPLIED.**
   This is the SAME `median`/`median` pair declared by Sims 40, 41, 43 and 44, so the estimator
   is held constant and only the gene panel moves.
2. PROBESET -> GENE.  One probeset per Entrez ID on this platform; no within-gene aggregation
   is required and none is performed.  Genes are addressed by **Entrez ID**, and the platform
   table's own `Description` string is printed beside every one so a reader can verify the
   probeset really is the gene claimed.  **No gene symbol in this script is trusted from
   memory.**
3. ARRAY DETECTION FLOOR.  `FLOOR = the 10th percentile of ALL probeset values across ALL
   samples in the analysed groups, pooled`.  Calibrated from this array's own distribution,
   NOT imported.  Anchor: the SAME convention this repository already used for GSE60740 in
   `L-NAD-cd38` (night 7) and in Sim 44 (night 17), so the floor stays comparable to the
   existing GSE60740 results that depend on a floor.
   ** The `log2(TPM+1) >= 1.0` RNA-seq "expressed bar" of Sims 40/41/43 is MEANINGLESS on an
   array, which has a non-zero optical/background floor and on which nothing reads zero.  The
   two bars are NEVER interchanged and no number here is subtracted from, divided by or pooled
   with a Sim 43 number.  Sim 43 is compared as DIRECTION and PRESENT/ABSENT only. **
   A group median at or below FLOOR is reported **AT/BELOW FLOOR**, which on an array means
   **"not distinguishable from background", NOT "absent"**.
4. SIGNIFICANCE.  Two-sided **Mann-Whitney U** (`scipy.stats.mannwhitneyu`) and **Cliff's
   delta**, for the primary-tumour arms only (n = 14 vs 7 supports them).  **No p-value is
   computed for Arm D** (n = 4 vs 2 cannot support one) and none is computed for Sim 43's
   n = 3, which reported none either.
5. "MOVES" (Arm D only).  `|delta| > 1.0` log2 units.  Anchor: the same 1.0-log2 bar Sim 34
   and Sim 44 used for their perturbation arms, so all three are on one scale.
6. GROUPS.  Assigned from `!Sample_title` / `!Sample_characteristics_ch1` **STRINGS** in the
   series matrix, **never by column position**.  Cell-line samples are identified by the
   presence of a `growth medium:` characteristic and are EXCLUDED from the primary-tumour arms.
7. HOUSEKEEPING GATE.  (ACTB, GAPDH, TUBB, RPL13A, PPIA): at most **1 of 5** with
   `|delta| > 1.0`.  If these move, the contrast is a normalisation artefact.

==============================================================================================
GATES AND CRITERIA, IN THE ORDER THEY ARE EVALUATED.  ADEQUACY FIRST (ADR-0034).
NO GATE IS LOWERED TO MAKE A CRITERION FIRE.
==============================================================================================
K-56-A0  ADEQUACY -- EVALUATED FIRST, BEFORE ANY CONTRAST IS INTERPRETED.  Four parts:
         (i)   PROBE COVERAGE.  A gene with no probeset is **NOT MEASURABLE ON THIS PLATFORM**
               and is excluded from every panel statistic with that stated -- a COVERAGE GAP,
               never a zero (ADR-0026).
               ** PRE-REGISTERED, ESTABLISHED BEFORE THE RUN BY INSPECTING THE PLATFORM TABLE:
               `CTAG1B` / NY-ESO-1 (Entrez 1485) has NO PROBESET on GPL17811, and neither do
               `MAGEA2` (4101) or `MAGEA3` (4102).  NY-ESO-1 IS THEREFORE NOT MEASURABLE IN
               THIS COHORT AND THIS RUN CANNOT TEST IT IN EITHER DIRECTION. **  That is stated
               up front so it can never be mistaken for a negative result about NY-ESO-1.
         (ii)  GROUP ASSIGNMENT reproduces 14 CIC-DUX4 + 7 EWSR1-NFATc2 primary biopsies.
         (iii) HOUSEKEEPING: at most 1 of 5 with |delta| > 1.0 (FREE CHOICE 7).
         (iv)  REPRODUCTION GATE -- the reason this pipeline can be trusted.  It must reproduce
               night 5's `L-D1-MHCI` figures from this same dataset (HLA-A -2.82, HLA-B -2.53,
               HLA-C -2.68, B2M -1.17, TAP1 -2.61, NLRC5 -1.96, PSMB9 -4.51, HLA-E -0.99) and
               night 10's `ENPP1` -5.912, to within +/- 0.10.
               ** Per ADR-0030 a FAILURE here is NOT by itself grounds to retract night 5 or
               night 10 ** -- the two runs would first have to be shown to compute the same
               quantity.  ** And per the V4 scoping note above, these figures are used HERE
               PURELY AS A PIPELINE CHECK.  No criterion of this run rests on them and they are
               NOT a presentation finding and NOT a second night for `L-V4-IFN-INPUT`. **
         Arms A/B are interpretable only if (i)-(iii) hold.

K-56-A1  **THE PRE-REGISTERED FALSIFIER, clause 2 of `FH-19-1`, quoted verbatim above.**
         **FIRES if the `PRAME` CIC-DUX4 primary-tumour group median is AT OR BELOW FLOOR.**
         FIRES         = the construct side of `L-MRNA-PRAME-CIC` is KILLED in primary tissue,
                         independently of anything V4 finds on presentation.  An antigen that
                         is not transcribed cannot be encoded usefully.
         DOES NOT FIRE = antigen availability survives its first test in real tumour tissue at
                         14 patients -- which is NECESSARY, NOT SUFFICIENT, and is NOT a
                         therapeutic claim.
         Prior, before looking: **0.60** that PRAME is above floor here.

K-56-B1  **THE COVERAGE GAP NIGHT 19 FLAGGED, NOW ACTUALLY MEASURABLE FOR MAGE-A4.**
         Night 19 found NY-ESO-1 1/6 and MAGE-A4 0/6 in the only round-cell-adjacent stratum
         in PMID 43252078, and **no CIC and no undifferentiated-small-round-cell category in
         that series at all** -- recorded as a COVERAGE GAP, not a null.  `MAGEA4` IS on this
         platform and these ARE CIC-DUX4 primary tumours, so the gap is partly closable.
         **FIRES if `MAGEA4`'s CIC-DUX4 group median is AT OR BELOW FLOOR** -- which would
         CONFIRM night 19's 0.10 de-prioritisation with transcript data in the RIGHT ENTITY
         rather than by transfer from a 6-case Ewing stratum.
         ** NY-ESO-1 is NOT TESTED here (K-56-A0(i)) and its absence from this panel is a
         platform coverage gap, NOT a result. **
         Prior: **0.55** that MAGEA4 is at/below floor.

K-56-D0  ARM D PERTURBATION-ACTION GATE -- EVALUATED BEFORE ANY ARM D READ-OUT.
         `IB120` + CIC-DUX4 shRNA (n = 4: two shRNAs x two replicates) vs empty vector (n = 2).
         **PASSES if >= 3 of 5 canonical CIC-DUX4 targets (ETV4, ETV5, DUSP6, SPRY4, CCND2)
         FALL by > 0.5 log2.**  Anchor: Sim 34 and Sim 44 used exactly this five-gene set and
         this bar for exactly this purpose.
         **If it FAILS, Arm D reports NOTHING** -- a knockdown that did not knock down measures
         nothing.

K-56-D1  ARM D, THE DRIVER-APPLICABILITY QUESTION, AND THE MOST INFORMATIVE THING HERE.
         **Is PRAME expression FUSION-DRIVEN?**  Golden rule 9 requires driver applicability to
         be CHECKED, not assumed, and night 19 asserted PRAME is "junction-agnostic as a
         CONSTRUCT; driver-contingent in EXPECTATION as a biomarker" -- an assertion from an
         IHC frequency contrast, never from a perturbation.  This arm tests the mechanism.
         Direction is pre-stated BOTH WAYS so neither can be claimed as a win after the fact:
           * `PRAME` FALLS > 1.0 log2 on fusion knockdown -> PRAME is a FUSION-DEPENDENT
             antigen -> driver-contingent in the STRONG sense, live on only ~0.42 of the
             posterior (D1+D2) and SILENT on the rest.  **This is the result that would hurt
             the lead**, and it is the direction this lane should most want to find.
           * `PRAME` DOES NOT MOVE -> expression is fusion-INDEPENDENT -> favourable for a
             construct on a coin-flip driver, because the antigen would not evaporate if the
             driver turns out to be D4.
         **NO CRITERION FIRES ON THIS ARM AND IT IS DECLARED EXPLORATORY.**  n = 4 vs 2, no
         p-value, one series, one laboratory, one line.  It is a DIRECTION and is reported as
         one.  Prior: **0.35** that PRAME falls > 1.0.

==============================================================================================
PROVENANCE
==============================================================================================
Both input files were downloaded by **Sim 19 on 2026-12-21** from GEO and have been cached in
this repository since; they are copied here from `sims/44-primary-tumour-ligand-replication/
data/` and **both sha256 values are RECOMPUTED FROM THE BYTES ON DISK IN THIS SESSION**.  No
checksum is copied from a landing page (ADR-0027).  This is a THIRD independent recomputation
of these two objects' checksums.  **No network fetch is performed by this script and this
manifest does not assert that GEO still serves identical bytes today.**
==============================================================================================
"""

import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
MATRIX = DATA / "GSE60740_series_matrix.txt.gz"
PLATFORM = DATA / "GPL17811_table.txt"

# ------------------------------------------------------------------- FREE CHOICES 3, 5, 7
FLOOR_PERCENTILE = 10.0
MOVE_BAR = 1.0
HOUSEKEEPING_BAR = 1.0
HOUSEKEEPING_MAX_MOVERS = 1
REPRO_TOL = 0.10
KD_BAR = 0.5
KD_MIN_TARGETS = 3

# Entrez ID -> symbol.  EVERY ONE IS VERIFIED AGAINST GPL17811's OWN `Description` AT RUN TIME.
# NY-ESO-1 / CTAG1B (1485), MAGEA2 (4101) and MAGEA3 (4102) are DELIBERATELY LISTED so the
# script PRINTS them as NOT MEASURABLE rather than silently omitting them (K-56-A0(i)).
PANEL_CTA = {
    23532: "PRAME",
    4103: "MAGEA4",
    4100: "MAGEA1",
    30848: "CTAG2",
    1485: "CTAG1B/NY-ESO-1",
    4102: "MAGEA3",
    4101: "MAGEA2",
}
# The two antigens the register rows are actually about:
CTA_PRIMARY = 23532   # K-56-A1
CTA_MAGEA4 = 4103     # K-56-B1

PANEL_HOUSEKEEPING = {60: "ACTB", 2597: "GAPDH", 203068: "TUBB", 23521: "RPL13A", 5478: "PPIA"}
PANEL_CICTARGETS = {2118: "ETV4", 2119: "ETV5", 1848: "DUSP6", 81848: "SPRY4", 894: "CCND2"}
# PIPELINE CHECK ONLY -- NOT a presentation finding, NOT a second night for L-V4-IFN-INPUT.
PANEL_REPRO_CLASSI = {
    3105: "HLA-A", 3106: "HLA-B", 3107: "HLA-C", 567: "B2M",
    6890: "TAP1", 84166: "NLRC5", 5698: "PSMB9", 3133: "HLA-E",
}
NIGHT5_LD1_MHCI = {
    "HLA-A": -2.82, "HLA-B": -2.53, "HLA-C": -2.68, "B2M": -1.17,
    "TAP1": -2.61, "NLRC5": -1.96, "PSMB9": -4.51, "HLA-E": -0.99,
}
PANEL_ENPP1 = {5167: "ENPP1"}
NIGHT10_ENPP1 = -5.912

# Sim 43's ALREADY-COMPUTED DepMap PRAME numbers, carried for RECONCILIATION ONLY.
# Never subtracted from, divided by or pooled with anything computed here (FREE CHOICE 3).
SIM43_PRAME = {
    "ewing_median": 5.551931861114965, "ewing_min": 0.0565835283663675,
    "ewing_max": 8.412188747160545, "ewing_n_below_expressed_bar": 6, "ewing_n_at_floor": 1,
    "cic_median": 6.448405435069198,
    "cic_values": [3.0617761975866897, 7.017810584640528, 6.448405435069198],
    "delta_median": 0.8964735739542329, "cic_expressed": True, "branch_absent": False,
}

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
    say("Sim 56 -- CTA CONSTRUCT-ANTIGEN AVAILABILITY IN CIC-DUX4 PRIMARY TUMOURS (14 patients)")
    say("          + the IB120 CIC-DUX4-shRNA arm: is PRAME expression FUSION-DRIVEN?")
    say("Night 21 - 2026-12-31 - mrna-vaccine-research lane")
    say("TRANSCRIPT ONLY.  NOT protein, NOT peptide, NOT presentation.  V4 owns presentation.")
    say("=" * 94)

    say("\n## 0. Provenance -- sha256 RECOMPUTED FROM THE BYTES ON DISK THIS SESSION (ADR-0027)")
    checks = {}
    for p in (MATRIX, PLATFORM):
        d = sha256(p)
        checks[p.name] = {"bytes": p.stat().st_size, "sha256": d}
        say(f"  {p.name:<34} {p.stat().st_size:>10,} B  sha256 {d}")
    say("  Downloaded by Sim 19 (2026-12-21) from GEO; re-used from this repo's cache.")
    say("  NO NETWORK FETCH IN THIS SCRIPT.  Source URLs are in MANIFEST.md.")

    # ------------------------------------------------------------------- platform mapping
    plat = pd.read_csv(
        PLATFORM, sep="\t", skiprows=6, comment="!", dtype={"ENTREZ_GENE_ID": "str"},
        usecols=["ID", "ENTREZ_GENE_ID", "Description"],
    ).dropna(subset=["ENTREZ_GENE_ID"])
    by_entrez = {}
    for _, r in plat.iterrows():
        try:
            eid = int(float(r["ENTREZ_GENE_ID"]))
        except (TypeError, ValueError):
            continue
        by_entrez.setdefault(eid, (r["ID"], r["Description"]))
    say(f"\n  GPL17811: {len(by_entrez):,} unique Entrez IDs with a probeset.")

    # ---------------------------------------------------------------------- sample groups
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

    ib120_kd = [accs[i] for i in range(n) if "IB120" in titles[i] and "shRNA" in titles[i]]
    ib120_ev = [accs[i] for i in range(n) if "IB120" in titles[i] and "empty vector" in titles[i]]

    cic, cmp_ = groups["CIC_primary"], groups["NFATc2_primary"]

    say("\n## 1. Cohorts -- ASSAY NAMED (ADR-0031), UNITS NAMED (ADR-0033), PROVIDER (ADR-0032)")
    say("  Assay for EVERY cohort: GSE60740 / GPL17811, expression profiling BY ARRAY,")
    say("  Entrez-ID custom-CDF probesets, submitter-supplied log2 intensities.")
    say("  There is NO second assay in this run, so ADR-0031's `n_both` is satisfied")
    say("  VACUOUSLY and is recorded as such rather than skipped.")
    say("")
    say("  | cohort | n_samples | n_patients | assay | label provider |")
    say("  |---|---|---|---|---|")
    say(f"  | CIC-DUX4 primary tumour biopsy | {len(cic)} | **{len(cic)}** | GPL17811 array | GEO submitter (Institut Curie / Delattre), `!Sample_characteristics_ch1` |")
    say(f"  | EWSR1-NFATc2 primary tumour biopsy | {len(cmp_)} | **{len(cmp_)}** | GPL17811 array | same |")
    say(f"  | IB120 + CIC-DUX4 shRNA (Arm D) | {len(ib120_kd)} | **1 line, 1 patient** | same | same |")
    say(f"  | IB120 + empty vector (Arm D) | {len(ib120_ev)} | **1 line, 1 patient** | same | same |")
    say(f"  | cell-line samples EXCLUDED from Arms A/B | {len(groups['cellline'])} | - | same | same |")
    say("")
    say("  ADR-0032: these are PRIMARY TUMOUR BIOPSIES labelled by the submitting laboratory in")
    say("  the GEO record -- a DIFFERENT label provider from DepMap, and the contested `TE441T`")
    say("  cell-line label problem does NOT bite here.  It is still a SINGLE provider and is")
    say("  recorded as one, never as agreement.")
    say("  ADR-0033: Arms A/B are 14 and 7 patients.  **Arm D is ONE line from ONE patient** and")
    say("  no Arm D number may be quoted as a cohort result.")

    # ---------------------------------------------------------------------- the matrix
    expr = pd.read_csv(MATRIX, sep="\t", comment="!", index_col=0, compression="gzip")
    expr.index = [str(i).strip('"') for i in expr.index]
    expr.columns = [str(c).strip('"') for c in expr.columns]
    say(f"\n  Matrix: {expr.shape[0]:,} probesets x {expr.shape[1]} samples.")
    say(f"  Value range across all cells: {np.nanmin(expr.values):.4f} .. {np.nanmax(expr.values):.4f}")
    say("  -> consistent with a log2 scale already applied by the submitter.  This script applies")
    say("     NO further transform, NO pseudocount, and computes NO fold change (FREE CHOICE 1).")

    pool = expr[cic + cmp_].values.astype(float).ravel()
    FLOOR = float(np.nanpercentile(pool, FLOOR_PERCENTILE))
    say(f"\n  **ARRAY DETECTION FLOOR (FREE CHOICE 3) = {FLOOR:.4f} log2 intensity units**")
    say(f"  = the {FLOOR_PERCENTILE:.0f}th percentile of all {len(pool):,} probeset x sample values")
    say("  in the two primary-tumour cohorts pooled.  Calibrated from THIS array's own")
    say("  distribution.  It is NOT the `log2(TPM+1) >= 1.0` RNA-seq bar of Sims 40/41/43 and the")
    say("  two are NEVER interchanged.  A group median at or below this value means")
    say("  **NOT DISTINGUISHABLE FROM BACKGROUND**, not `absent`.")

    results = {}

    def contrast(entrez, symbol, ga, gb, with_stats=True):
        hit = by_entrez.get(entrez)
        if hit is None or hit[0] not in expr.index:
            return {"symbol": symbol, "entrez": entrez, "probeset": None,
                    "measurable": False, "note": "NO PROBESET ON GPL17811 -- COVERAGE GAP, NOT A ZERO"}
        pid, desc = hit
        a = expr.loc[pid, ga].astype(float).values
        b = expr.loc[pid, gb].astype(float).values
        med_a, med_b = float(np.median(a)), float(np.median(b))
        row = {
            "symbol": symbol, "entrez": entrez, "probeset": pid,
            "platform_description": desc, "measurable": True,
            "median_group_a": round(med_a, 4), "median_group_b": round(med_b, 4),
            "delta_median_diff": round(med_a - med_b, 4),
            "a_values": [round(float(x), 4) for x in a],
            "a_min": round(float(np.min(a)), 4), "a_max": round(float(np.max(a)), 4),
            "b_min": round(float(np.min(b)), 4), "b_max": round(float(np.max(b)), 4),
            "a_n": len(a), "a_n_at_or_below_floor": int(np.sum(a <= FLOOR)),
            "median_a_at_or_below_floor": bool(med_a <= FLOOR),
            "a_above_b_max": bool(med_a > float(np.max(b))),
        }
        if with_stats:
            try:
                row["mannwhitney_p"] = float(mannwhitneyu(a, b, alternative="two-sided").pvalue)
            except ValueError:
                row["mannwhitney_p"] = None
            row["cliffs_delta"] = round(cliffs_delta(a, b), 4)
        return row

    # ================================================================ K-56-A0, FIRST
    say("\n" + "=" * 94)
    say("## 2. K-56-A0 -- ADEQUACY GATE, EVALUATED BEFORE ANY CONTRAST IS INTERPRETED (ADR-0034)")
    say("=" * 94)

    say("\n### (i) PROBE COVERAGE -- a missing probeset is a COVERAGE GAP, never a zero (ADR-0026)")
    cov = {}
    for eid, sym in PANEL_CTA.items():
        hit = by_entrez.get(eid)
        ok = hit is not None and hit[0] in expr.index
        cov[sym] = ok
        if ok:
            say(f"  MEASURABLE      {sym:<18} entrez {eid:<8} probeset {hit[0]:<14} '{hit[1]}'")
        else:
            say(f"  ** NOT MEASURABLE ** {sym:<15} entrez {eid:<8} -- NO PROBESET ON GPL17811")
    not_measurable = [s for s, ok in cov.items() if not ok]
    say("")
    say(f"  CTA panel measurable: {sum(cov.values())} of {len(cov)}.")
    if not_measurable:
        say(f"  ** NOT MEASURABLE ON THIS PLATFORM: {', '.join(not_measurable)} **")
        say("  ** This run CANNOT test NY-ESO-1 in either direction.  Its absence from every")
        say("     panel statistic below is a PLATFORM COVERAGE GAP, NOT a negative result, and")
        say("     must never be quoted as one. **")

    say("\n### (ii) GROUP ASSIGNMENT (from strings, never position)")
    gate_ii = (len(cic) == 14 and len(cmp_) == 7)
    say(f"  CIC-DUX4 primary n = {len(cic)} (expected 14); EWSR1-NFATc2 primary n = {len(cmp_)} (expected 7)")
    say(f"  -> {'PASS' if gate_ii else 'FAIL'}")

    say("\n### (iii) HOUSEKEEPING GATE (FREE CHOICE 7)")
    hk_movers = 0
    for eid, sym in PANEL_HOUSEKEEPING.items():
        r = contrast(eid, sym, cic, cmp_)
        results[f"hk_{sym}"] = r
        if r["measurable"]:
            mv = abs(r["delta_median_diff"]) > HOUSEKEEPING_BAR
            hk_movers += int(mv)
            say(f"  {sym:<8} delta {r['delta_median_diff']:+8.4f}  {'** MOVER **' if mv else ''}")
    gate_iii = hk_movers <= HOUSEKEEPING_MAX_MOVERS
    say(f"  movers = {hk_movers} (bar: <= {HOUSEKEEPING_MAX_MOVERS}) -> {'PASS' if gate_iii else 'FAIL'}")

    say("\n### (iv) REPRODUCTION GATE -- PIPELINE VALIDATION ONLY")
    say("  ** These class-I figures are used HERE PURELY to prove this pipeline computes the")
    say("     same quantity this repository computed from this dataset on night 5.  V4 OWNS THE")
    say("     PRESENTATION AXIS ON NIGHT 21.  No criterion of this run rests on them, they are")
    say("     NOT a presentation finding, and they are NOT a second night for L-V4-IFN-INPUT. **")
    repro_ok, repro_tot = 0, 0
    for eid, sym in PANEL_REPRO_CLASSI.items():
        r = contrast(eid, sym, cic, cmp_)
        results[f"repro_{sym}"] = r
        if r["measurable"] and sym in NIGHT5_LD1_MHCI:
            repro_tot += 1
            exp = NIGHT5_LD1_MHCI[sym]
            dv = abs(r["delta_median_diff"] - exp)
            ok = dv <= REPRO_TOL
            repro_ok += int(ok)
            say(f"  {sym:<8} this run {r['delta_median_diff']:+8.4f} | night 5 {exp:+6.2f} | "
                f"|diff| {dv:.4f} -> {'match' if ok else '** MISMATCH **'}")
    r_enpp1 = contrast(5167, "ENPP1", cic, cmp_)
    results["repro_ENPP1"] = r_enpp1
    enpp1_ok = False
    if r_enpp1["measurable"]:
        dv = abs(r_enpp1["delta_median_diff"] - NIGHT10_ENPP1)
        enpp1_ok = dv <= REPRO_TOL
        repro_tot += 1
        repro_ok += int(enpp1_ok)
        say(f"  {'ENPP1':<8} this run {r_enpp1['delta_median_diff']:+8.4f} | night 10 "
            f"{NIGHT10_ENPP1:+6.3f} | |diff| {dv:.4f} -> {'match' if enpp1_ok else '** MISMATCH **'}")
    say(f"  reproduction: {repro_ok} / {repro_tot} within +/- {REPRO_TOL}")
    if repro_ok < repro_tot:
        say("  ** ADR-0030: a FAILURE here is NOT by itself grounds to retract night 5 or night")
        say("     10.  The two runs would first have to be shown to compute the SAME QUANTITY. **")

    gate_pass = gate_ii and gate_iii
    say("")
    say(f"  **ADEQUACY (ii)+(iii): {'PASS -- Arms A/B are interpretable' if gate_pass else 'FAIL -- Arms A/B are NOT interpretable'}**")

    # ================================================================ ARM A / B
    say("\n" + "=" * 94)
    say("## 3. ARMS A and B -- the CTA panel in CIC-DUX4 primary tumours")
    say("=" * 94)
    say("  Arm A = each CTA vs the ARRAY DETECTION FLOOR in the 14 CIC-DUX4 primary tumours.")
    say("  Arm B = CIC-DUX4 vs the EWSR1-NFATc2 comparator (n = 7).")
    say("  ** ARM B'S COMPARATOR IS *NOT* EWING SARCOMA.  EWSR1-NFATc2 is a DIFFERENT ENTITY")
    say("     from EWSR1::ETS Ewing sarcoma and from the 10 Ewing cases in PMID 37477762.")
    say("     Arm B therefore CANNOT test the 'CIC vs Ewing' differential clause of FH-19-1 and")
    say("     DOES NOT CLAIM TO.  Declared before the computation. **")
    say("")
    say("  | gene | probeset | CIC median | CIC min..max | n at/below floor | median at/below floor? | NFATc2 median | delta | Cliff's d | MW p |")
    say("  |---|---|---|---|---|---|---|---|---|---|")
    for eid, sym in PANEL_CTA.items():
        r = contrast(eid, sym, cic, cmp_)
        results[f"cta_{sym}"] = r
        if not r["measurable"]:
            say(f"  | **{sym}** | - | **NOT MEASURABLE** | - | - | - | - | - | - | - |")
            continue
        say(f"  | **{sym}** | {r['probeset']} | **{r['median_group_a']:.4f}** | "
            f"{r['a_min']:.4f}..{r['a_max']:.4f} | {r['a_n_at_or_below_floor']}/{r['a_n']} | "
            f"**{'YES' if r['median_a_at_or_below_floor'] else 'no'}** | {r['median_group_b']:.4f} | "
            f"{r['delta_median_diff']:+.4f} | {r.get('cliffs_delta')} | "
            f"{r.get('mannwhitney_p'):.4g} |")

    # ---------------------------------------------------------------------- K-56-A1
    say("\n### K-56-A1 -- THE PRE-REGISTERED FALSIFIER (clause 2 of FH-19-1)")
    rp = results["cta_PRAME"]
    k56a1 = bool(rp["measurable"] and rp["median_a_at_or_below_floor"])
    say(f"  PRAME CIC-DUX4 primary-tumour group median = {rp['median_group_a']:.4f}")
    say(f"  ARRAY DETECTION FLOOR                      = {FLOOR:.4f}")
    say(f"  per-sample values (n = {rp['a_n']}): {rp['a_values']}")
    say(f"  samples at/below floor: {rp['a_n_at_or_below_floor']} of {rp['a_n']}")
    say("")
    if k56a1:
        say("  ** K-56-A1 FIRES.  The construct side of `L-MRNA-PRAME-CIC` is KILLED in primary")
        say("     tissue, independently of anything V4 finds on presentation. **")
    else:
        say("  ** K-56-A1 DOES NOT FIRE.  Antigen AVAILABILITY survives its first test in real")
        say("     tumour tissue, at 14 patients. **")
        say("  ** THIS IS NECESSARY AND NOWHERE NEAR SUFFICIENT.  Transcript is the FIRST of")
        say("     five links (transcript -> protein -> proteasome -> TAP -> pMHC-I).  It is NOT")
        say("     a therapeutic claim and NOT a presentation claim. **")

    # ---------------------------------------------------------------------- K-56-B1
    say("\n### K-56-B1 -- MAGE-A4, closing part of night 19's coverage gap in the RIGHT entity")
    rm = results["cta_MAGEA4"]
    k56b1 = bool(rm["measurable"] and rm["median_a_at_or_below_floor"])
    say(f"  MAGEA4 CIC-DUX4 median = {rm['median_group_a']:.4f} vs FLOOR {FLOOR:.4f}; "
        f"{rm['a_n_at_or_below_floor']}/{rm['a_n']} samples at/below floor")
    if k56b1:
        say("  ** K-56-B1 FIRES -- MAGEA4 is NOT DISTINGUISHABLE FROM BACKGROUND in CIC-DUX4")
        say("     primary tumours.  Night 19's 0.10 de-prioritisation is CONFIRMED with")
        say("     transcript data in the RIGHT ENTITY instead of by transfer from a 6-case")
        say("     Ewing stratum. **")
    else:
        say("  ** K-56-B1 DOES NOT FIRE -- MAGEA4 transcript is above floor here. **")
    say("  ** NY-ESO-1 / CTAG1B IS NOT TESTED (no probeset).  Its absence is a PLATFORM")
    say("     COVERAGE GAP and NOT a result about NY-ESO-1. **")

    # ================================================================ RECONCILIATION
    say("\n" + "=" * 94)
    say("## 4. RECONCILIATION with Sim 43's ALREADY-COMPUTED DepMap PRAME numbers")
    say("=" * 94)
    say("  ** Sim 43 (night 17) computed this two nights BEFORE night 19 pre-registered a")
    say("     falsifier for it.  RECORDED as a bookkeeping defect, not quietly fixed")
    say("     (ADR-0025 section 1).  The DepMap clause is NOT re-run tonight: it would be")
    say("     `NO -- same run` on data, method and assumption. **")
    say("")
    say(f"  Sim 43, DepMap 24Q4 RNA-seq, log2(TPM+1):")
    say(f"    Ewing  n = 24 LINES   median {SIM43_PRAME['ewing_median']:.4f}  "
        f"range {SIM43_PRAME['ewing_min']:.4f}..{SIM43_PRAME['ewing_max']:.4f}  "
        f"{SIM43_PRAME['ewing_n_at_floor']} at floor")
    say(f"    CIC    n = 3 LINES / 2 PATIENTS (ADR-0033)  median {SIM43_PRAME['cic_median']:.4f}  "
        f"values {[round(v,4) for v in SIM43_PRAME['cic_values']]}")
    say(f"    delta median {SIM43_PRAME['delta_median']:+.4f} log2  -> branch_absent = "
        f"{SIM43_PRAME['branch_absent']}, cic_expressed = {SIM43_PRAME['cic_expressed']}")
    say("")
    say("  ** THE HONEST READING OF SIM 43, WHICH NIGHT 19 DID NOT HAVE IN FRONT OF IT:")
    say("     +0.8965 log2 is LESS THAN TWO-FOLD.  The DepMap transcript contrast does NOT")
    say("     reproduce the MAGNITUDE of the IHC contrast (8/8 vs 2/10).  The CIC values are")
    say("     HETEROGENEOUS and the low one (3.0618) is `TE441T`, the contested-label line, so")
    say("     this is a row where ADR-0032 bites hardest.  6 of 24 EWING lines are also below")
    say("     the expressed bar -- i.e. PRAME is heterogeneous in BOTH branches. **")
    say("  ** Compared as DIRECTION and PRESENT/ABSENT only.  No number here is subtracted")
    say("     from, divided by or pooled with a Sim 43 number (FREE CHOICE 3). **")

    # ================================================================ ARM D
    say("\n" + "=" * 94)
    say("## 5. ARM D -- IS PRAME EXPRESSION FUSION-DRIVEN?  (golden rule 9, CHECKED not assumed)")
    say("=" * 94)
    say(f"  IB120 + CIC-DUX4 shRNA n = {len(ib120_kd)}  vs  IB120 + empty vector n = {len(ib120_ev)}")
    say("  ** ONE LINE, ONE PATIENT (ADR-0033).  No p-value is computed (FREE CHOICE 4). **")

    say("\n### K-56-D0 -- PERTURBATION-ACTION GATE, EVALUATED BEFORE ANY ARM D READ-OUT")
    fell = 0
    for eid, sym in PANEL_CICTARGETS.items():
        r = contrast(eid, sym, ib120_kd, ib120_ev, with_stats=False)
        results[f"kd_target_{sym}"] = r
        if r["measurable"]:
            f_ = r["delta_median_diff"] < -KD_BAR
            fell += int(f_)
            say(f"  {sym:<8} shRNA {r['median_group_a']:7.4f}  EV {r['median_group_b']:7.4f}  "
                f"delta {r['delta_median_diff']:+8.4f}  {'FELL' if f_ else '-'}")
    k56d0 = fell >= KD_MIN_TARGETS
    say(f"  targets falling > {KD_BAR} log2: {fell} of {len(PANEL_CICTARGETS)} "
        f"(bar: >= {KD_MIN_TARGETS}) -> **{'PASS' if k56d0 else 'FAIL'}**")

    k56d1 = None
    if not k56d0:
        say("\n  ** K-56-D0 FAILED.  ARM D REPORTS NOTHING.  A knockdown that did not knock down")
        say("     measures nothing. **")
    else:
        say("\n### K-56-D1 -- EXPLORATORY.  NO CRITERION FIRES.  Direction only.")
        rk = contrast(CTA_PRIMARY, "PRAME", ib120_kd, ib120_ev, with_stats=False)
        results["kd_PRAME"] = rk
        rk_m4 = contrast(CTA_MAGEA4, "MAGEA4", ib120_kd, ib120_ev, with_stats=False)
        results["kd_MAGEA4"] = rk_m4
        for r in (rk, rk_m4):
            if r["measurable"]:
                say(f"  {r['symbol']:<8} shRNA {r['median_group_a']:7.4f}  EV {r['median_group_b']:7.4f}  "
                    f"delta {r['delta_median_diff']:+8.4f}  "
                    f"{'** MOVES **' if abs(r['delta_median_diff']) > MOVE_BAR else 'does not move'}")
        d = rk["delta_median_diff"]
        k56d1 = "FUSION_DRIVEN_FALLS" if d < -MOVE_BAR else (
            "RISES_ON_KNOCKDOWN" if d > MOVE_BAR else "FUSION_INDEPENDENT_NO_MOVE")
        say("")
        if k56d1 == "FUSION_DRIVEN_FALLS":
            say("  ** DIRECTION: PRAME FALLS on CIC-DUX4 knockdown -> expression behaves as")
            say("     FUSION-DEPENDENT -> the antigen is DRIVER-CONTINGENT IN THE STRONG SENSE,")
            say("     live on only ~0.42 of the posterior (D1+D2) and SILENT on the rest.")
            say("     THIS IS THE RESULT THAT HURTS THE LEAD, and it was pre-stated as such. **")
        elif k56d1 == "FUSION_INDEPENDENT_NO_MOVE":
            say("  ** DIRECTION: PRAME DOES NOT MOVE on CIC-DUX4 knockdown -> expression behaves")
            say("     as FUSION-INDEPENDENT in this one line -> FAVOURABLE for a construct on a")
            say("     coin-flip driver, because the antigen would not evaporate if the driver")
            say("     turns out to be D4. **")
        else:
            say("  ** DIRECTION: PRAME RISES on CIC-DUX4 knockdown -- an unanticipated direction.")
            say("     Reported as observed; no mechanism is claimed for it. **")
        say("  ** ONE LINE, ONE PATIENT, ONE LABORATORY, n = 4 vs 2, NO p-value.  This is a")
        say("     DIRECTION, not a result, and it cannot carry a register row on its own. **")

    # ================================================================ VERDICT
    say("\n" + "=" * 94)
    say("## 6. VERDICT")
    say("=" * 94)
    verdict = {
        "sim": 56, "night": 21, "date": "2026-12-31",
        "floor": round(FLOOR, 4), "floor_percentile": FLOOR_PERCENTILE,
        "n_cic_primary_patients": len(cic), "n_nfatc2_primary_patients": len(cmp_),
        "gate_ii_group_assignment": gate_ii,
        "gate_iii_housekeeping_pass": gate_iii, "housekeeping_movers": hk_movers,
        "gate_iv_reproduction": f"{repro_ok}/{repro_tot} within +/-{REPRO_TOL}",
        "cta_not_measurable_on_platform": not_measurable,
        "K_56_A1_PRAME_at_or_below_floor_FIRES": k56a1,
        "K_56_B1_MAGEA4_at_or_below_floor_FIRES": k56b1,
        "K_56_D0_knockdown_action_gate_PASS": k56d0,
        "K_56_D0_targets_fell": fell,
        "K_56_D1_direction": k56d1,
        "arm_B_comparator": "EWSR1-NFATc2 (n=7) -- NOT Ewing sarcoma; cannot test the CIC-vs-Ewing clause",
        "scope": "TRANSCRIPT ONLY. Not protein, not peptide, not presentation. V4 owns presentation on night 21.",
    }
    for k, v in verdict.items():
        say(f"  {k}: {v}")

    (HERE / "sim56_verdict.json").write_text(json.dumps(verdict, indent=2))
    (HERE / "sim56_per_gene.json").write_text(json.dumps(results, indent=2))
    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
    say("\n  wrote sim56_verdict.json, sim56_per_gene.json, run_log.txt")
    say("\n  NOT MEDICAL ADVICE.  NOT A DIAGNOSIS.  NOT ABOUT ANY INDIVIDUAL.")


if __name__ == "__main__":
    main()
