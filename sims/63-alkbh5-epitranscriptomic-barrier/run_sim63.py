#!/usr/bin/env python3
"""
Sim 63 -- ALKBH5: does the osteosarcoma epitranscriptomic barrier to antigen
           presentation have its upstream node present on the CIC-DUX4 branch?
=============================================================================

NIGHT 23 (2027-01-02).  Run by the `mrna-vaccine-lead` lane.  Sim number 63 was
RESERVED for this lane by tonight's dispatch; 62 belongs to V1 and 64 to the
orchestrator.  `sims/00-INDEX.md` is the authority, not a brief sentence.

Research simulation / hypothesis generation only.  NOT medical advice, NOT a diagnosis,
NOT a testing recommendation, and NOT about any individual (`SCOPE.md`, normative).
The unit of analysis is a disease phenotype, never a person.

--------------------------------------------------------------------------------------
WHY THIS RUNS, AND WHY IT IS THE CHEAPEST THING AVAILABLE TONIGHT
--------------------------------------------------------------------------------------
Tonight's literature scan surfaced, and the lead RE-FETCHED LIVE FROM NCBI on 2027-01-02:

    "An epitranscriptomic barrier to antigen presentation disrupts coordinated tumor
     immunity in osteosarcoma"
    Science Advances 2027, doi:10.1126/sciadv.aej2660, PMID 43265454
    (abstract resolves, `pmc: null` -- FULL TEXT NOT RETRIEVED)

Its reported mechanism: the RNA demethylase ALKBH5 is amplified and overexpressed in
osteosarcoma; ALKBH5 sustains MYC while DESTABILIZING NLRC5, thereby blocking
NLRC5-dependent enhanceosome assembly at MHC-I gene promoters; ALKBH5 depletion restored
MHC-I and triggered tumour regression in syngeneic and humanized models.

WHY THAT LANDS HERE RATHER THAN ANYWHERE ELSE.  This repository's `L-V34-NLRC5` row sits
at 0.78 across FOUR datasets that agree on the OBSERVATION that NLRC5 is the suppressed
node of the class-I module -- and the register's own caution is that NONE of the four is
causal and that "all perturbation evidence remains non-sarcoma (P4)".  PMID 43265454 is a
perturbation in a SARCOMA.  That is a Directness-rung question worth one cheap check.

AND THE CHECK IS CHEAP, BECAUSE THE MEASUREMENT IS ALREADY ON DISK.  NLRC5 was measured on
this exact branch by Sim 46.  The only new quantity needed is ALKBH5 itself -- one probeset
on a matrix this repository has carried since 2026-12-21.  NO NETWORK FETCH IS PERFORMED.

--------------------------------------------------------------------------------------
WHAT THIS CAN AND CANNOT DECIDE -- STATED UP FRONT SO THE RESULT IS NOT OVERSOLD
--------------------------------------------------------------------------------------
The published mechanism is POST-TRANSCRIPTIONAL: ALKBH5 is an enzyme acting on m6A marks
and on transcript stability.  THIS ARRAY MEASURES ALKBH5's OWN TRANSCRIPT, NOT ITS
ENZYMATIC ACTIVITY, NOT ITS PROTEIN, NOT m6A OCCUPANCY ANYWHERE.  No m6A measurement of any
kind exists for the CIC branch (ADR-0026: that is a COVERAGE GAP, not a null).

So this script reads ONE link of a chain: is the upstream node even transcribed here.
A POSITIVE does not open the route; it only fails to close it.
A NEGATIVE is the cheap way to close it, which is the point of running it first.

FOUR BOUNDS TRAVEL WITH THE SOURCE PAPER AND ARE NOT SOFTENED ANYWHERE BELOW:
  (1) OSTEOSARCOMA IS NOT THIS SUBTYPE.  It is not round-cell.  This project has twice in
      the last week had to down-weight an osteosarcoma paper.  On the Directness ladder
      (`docs/10`) osteosarcoma is P2 (sarcoma), NOT P0 and NOT P1.
  (2) "Amplified and overexpressed" is a statement about OSTEOSARCOMA COPY NUMBER.  It is
      not a statement about CIC-branch biology and is not transferred here.
  (3) The regression result is a GENETIC DEPLETION IN MOUSE MODELS.  There is no drug.
  (4) The immunopeptidomics antigens are ITS antigens, found by ITS immunopeptidomics.
      NONE of them is established in any round-cell tumour.

AND THE TRADE-OFF THIS LANE ALREADY KNOWS FROM ITS OWN HISTORY: MHC-I RESTORATION IS NOT A
WIN ON ITS OWN.  Night 21's Sim 55 found `CD274` moving over `HLA-B`, so the V3 -> V4
bridge's WARNING half is better evidenced than its PREMISE.  Any MHC-I route out of this
script is reported as a TRADE-OFF, never as a win.

--------------------------------------------------------------------------------------
FREE CHOICES, DECLARED IN THE SCRIPT BEFORE THE RUN (ADR-0030)
--------------------------------------------------------------------------------------
Choices 1-4 are COPIED UNCHANGED from Sim 59 so that tonight's numbers are commensurable
with night 22's on the same array.  Nothing is re-specified after seeing data (ADR-0034).

1. ESTIMATOR.  Group MEDIAN of submitter-supplied log2 values.  Non-parametric because
   n = 14 and n = 7 and the distributions are not assumed normal.  Cliff's delta +
   Mann-Whitney U (two-sided) for the between-group contrast.
2. NO PSEUDOCOUNT ANYWHERE.  NO FOLD CHANGE ANYWHERE.  NO TRANSFORM APPLIED.
   Submitter values are already log2-scaled.
3. TWO BARS, NOT ONE.
   (a) BACKGROUND FLOOR  = 10th percentile of ALL probeset x sample values.
   (b) EXPRESSED BAR     = POOLED MEDIAN (50th pct) of ALL probeset x sample values.
   >>> THE OPERATIVE BAR BELOW IS (b), THE EXPRESSED BAR.  This is the ADR-0040 lesson and
   >>> THIS LANE IS THE CANONICAL EXAMPLE IN THAT ADR: `K-56-B1` asked whether MAGEA4 sat
   >>> at or below a 10th-percentile BACKGROUND floor, and MAGEA4 CLEARED THAT BAR WHILE
   >>> SITTING AT THE 36.37th PERCENTILE, rank 11,857/18,960 -- i.e. at background.  The
   >>> corrected form fires; the pre-registered form did not.  Not repeated here.
4. PERCENTILE RANK of the group median within the pooled distribution, reported as the
   magnitude statement that does not depend on either bar.
5. NO MULTIPLICITY CORRECTION IS APPLIED, and that is declared as a LIMITATION rather than
   discovered as one: ten genes are examined below, ONE of which carries criteria.  The
   other nine are CONTEXT ONLY and carry NO criterion, which is the reason a correction is
   not applied -- but K-63-B2's confounder clause names the multiplicity explicitly.

--------------------------------------------------------------------------------------
ADEQUACY GATE -- EVALUATED FIRST, BEFORE ANY ALKBH5 NUMBER IS LOOKED AT (ADR-0034)
--------------------------------------------------------------------------------------
`K-63-G0`.  ALL FIVE clauses must pass or NO CLAIM IS MADE:
   (i)   both sha256 values recompute FROM THE BYTES ON DISK to the values Sims 19 / 44 /
         56 / 59 recorded -- a FIFTH independent recomputation;
   (ii)  group assignment reproduces 14 CIC-DUX4 + 7 EWSR1-NFATc2 primary biopsies from the
         GEO submitter's own sample characteristics;
   (iii) the three Sim 56 / 59 anchors reproduce within +/- 0.10:
            PRAME  CIC median 10.6523
            MAGEA4 CIC median  2.6505
            floor              2.1546
   (iv)  the SIM 46 NLRC5 ANCHOR reproduces within +/- 0.10: CIC median 3.6728.
         This clause is NEW tonight and it is the one that matters most, because tonight's
         whole reading rests on NLRC5's already-measured position relative to the bar.
         If Sim 46's number does not reproduce under THIS script's estimator, the two were
         not computing the same quantity and NOTHING is concluded (ADR-0030: a failed
         reproduction is not grounds to retract until the two runs are shown to have
         computed the same quantity).
   (v)   `54890_at` is present on GPL17811 and ALKBH5 is therefore MEASURABLE here.
         >>> The Entrez id was READ OUT OF `GPL17811_table.txt` ITSELF, NOT FROM MEMORY:
         >>>   `54890_at   54890   alkB, alkylation repair homolog 5 (E. coli)`
         >>> A grep for the SYMBOL "ALKBH5" returns NOTHING on this platform file -- the
         >>> annotation predates the symbol.  A lane that had grepped the symbol and
         >>> stopped would have recorded a false COVERAGE GAP.  Recorded as a method note.
>>> IF THE GATE FAILS, THE BAR IS NOT RE-CUT.  Four consecutive nights this project has
>>> declined to re-cut a failing gate; that is the standard and it is not lowered tonight.

NOT A GATE CLAUSE, AND WHY -- stated so the omission is a choice and not an oversight.
An `ETV4` direction check (ETV4 being a canonical direct CIC-DUX4 target, PMID 31329165)
was CONSIDERED as a sixth clause and DELIBERATELY NOT ADOPTED.  Clauses (ii)+(iii)+(iv)
already prove that this file, this grouping and this estimator reproduce three prior sims'
numbers exactly, which is a STRONGER label-integrity check than a direction test would be;
adding an ETV4 bar this lane would have had to INVENT risks a gate that is TOO STRICT
without adding information, and ADR-0040 is explicit that a gate can fail in that direction
too.  ETV4 is therefore reported below as declared CONTEXT, with its expectation stated in
advance (delta >= +0.50) so that a surprise is still legible.

--------------------------------------------------------------------------------------
KILL CRITERIA -- PRE-REGISTERED, EACH WITH A MAGNITUDE AND A CONFOUNDER, NONE COMPOUND
--------------------------------------------------------------------------------------
ADR-0040, minted last night and PARTLY BECAUSE OF THIS LANE.  Every clause below names a
numeric threshold WITH ITS QUANTITY, names the most plausible alternative explanation, and
names the verdict its non-firing pre-commits this lane to.  Sim 59's `K-59-B1` bundled a
delta bar and a p bar into one clause; that form is SPLIT here into B1 and B2.

`K-63-A1`  THE ROUTE-CLOSING CRITERION.
   FIRES -- i.e. the ALKBH5 epitranscriptomic-barrier route is CLOSED for this phenotype
   class -- if the ALKBH5 group median in the 14 CIC-DUX4 primary tumours is BELOW THE
   EXPRESSED BAR (choice 3b), NOT merely at-or-above the background floor.
   MAGNITUDE: the expressed bar = pooled median of all 18,960 x 31 probeset x sample log2
   values.  NOT the 10th-percentile background floor.
   CONFOUNDER IT MUST SURVIVE: if it does NOT fire -- i.e. ALKBH5 looks expressed -- the
   positive CANNOT be promoted, because BULK TISSUE CANNOT ASSIGN A TRANSCRIPT TO THE
   TUMOUR COMPARTMENT and ALKBH5 is a BROADLY EXPRESSED RNA demethylase present in stroma,
   endothelium and infiltrating immune cells.  NO DECONVOLUTION IS RUN HERE.  A non-firing
   K-63-A1 therefore yields "the ALKBH5 route is NOT CLOSED", never "ALKBH5 is expressed by
   the tumour cells" and never "ALKBH5 is overexpressed".
   PRIOR, DECLARED BEFORE LOOKING: 0.20 that ALKBH5 is below the expressed bar.  This is a
   criterion this lane EXPECTS NOT TO FIRE, and says so in advance: a broadly expressed
   housekeeping-adjacent enzyme clearing a pooled-median bar is close to uninformative on
   its own.  Its value is as the CHEAP CLOSE -- it is the only clause here that could have
   ended the thread for the cost of one probeset lookup.

`K-63-B1`  THE MAGNITUDE HALF OF THE OVEREXPRESSION QUESTION.
   FIRES if ALKBH5's Cliff's delta between the 14 CIC-DUX4 and the 7 EWSR1-NFATc2 primary
   tumours is >= +0.50.
   MAGNITUDE: delta = +0.50, a large effect on the 0-1 rank-dominance scale, the same bar
   Sim 59 used on this array so the two are commensurable.
   CONFOUNDER IT MUST SURVIVE: n = 7 on the comparator side, and EWSR1-NFATc2 is a D4
   SUB-ENTITY (`CASE-BASELINE.md` section 3) -- IT IS NOT EWING SARCOMA AND NO CLAUSE HERE
   TESTS A CIC-vs-EWING CONTRAST.  A positive delta is EQUALLY CONSISTENT with the
   comparator being LOW as with CIC being HIGH -- the identical comparator confound that
   `L-D1-MHCI` needed an actual comparator CHANGE (night 10, against Ewing) to resolve.
   A non-firing K-63-B1 is reported as "NOT SHOWN TO BE HIGHER", never as "equal" and never
   as "ALKBH5 is not overexpressed here".
   PRIOR: 0.25 that B1 fires.

`K-63-B2`  THE SEPARABILITY HALF.  Deliberately a SEPARATE clause, not a conjunct of B1.
   FIRES if the two-sided Mann-Whitney U p-value for ALKBH5 between the same two groups is
   < 0.05.
   MAGNITUDE: p = 0.05 at n = 14 vs n = 7.
   CONFOUNDER IT MUST SURVIVE: ten genes are read out by this script and NO MULTIPLICITY
   CORRECTION IS APPLIED (choice 5).  A single p just below 0.05 among ten reads is
   consistent with chance.  Pre-commitment: B2 firing WITHOUT B1 firing is reported as
   "statistically separable, magnitude below the large-effect bar" -- NOT as overexpression.
   PRIOR: 0.25 that B2 fires.

`K-63-C1`  THE CRITERION THAT ACTUALLY DECIDES THE TRANSFER.
   The published mechanism requires ALKBH5 HIGH driving NLRC5 LOW.  NLRC5 is ALREADY KNOWN
   to be low on this branch (Sim 46: CIC median 3.6728, comparator 5.6331, delta -1.9603,
   Cliff's delta -0.8776, Mann-Whitney p 0.000516) and that value is REPRODUCED BY GATE
   CLAUSE (iv) rather than cited, so it is a FIXED ANCHOR here and not a second live clause.
   The only live quantity in this criterion is ALKBH5's delta.
   FIRES -- i.e. the osteosarcoma mechanism is NOT SUPPORTED as the explanation of the CIC
   branch's class-I deficit -- if ALKBH5's Cliff's delta is <= 0.00 in the SAME 14-vs-7
   contrast in which NLRC5's delta is -0.8776.
   MAGNITUDE: delta = 0.00, the no-difference point, on the same rank-dominance scale, in
   the same samples, on the same array, under the same estimator.  A same-denominator
   comparison, not a transfer.
   CONFOUNDER IT MUST SURVIVE: THE MECHANISM IS POST-TRANSCRIPTIONAL AND THIS IS A
   TRANSCRIPT ARRAY.  Flat ALKBH5 mRNA is FULLY CONSISTENT with elevated ALKBH5 PROTEIN,
   altered localization, or greater substrate availability -- none of which is measured
   here and NONE OF WHICH EXISTS FOR THIS BRANCH IN ANY PUBLIC DATASET.
   PRE-COMMITMENT: a firing K-63-C1 reads "THE OSTEOSARCOMA MECHANISM IS NOT SUPPORTED AT
   THE TRANSCRIPT LEVEL ON THIS BRANCH, AND IS NOT CLOSED" -- never "ALKBH5 is not
   involved", and never "the epitranscriptomic barrier does not operate here".  This is the
   same confounder clause that kept Sim 59's non-firing verdict reading "the CDH4 route is
   NOT CLOSED" instead of "CDH4 is expressed on the tumour cells".
   PRIOR: 0.55 that C1 fires.

--------------------------------------------------------------------------------------
PROVENANCE OBLIGATIONS OBSERVED
--------------------------------------------------------------------------------------
ADR-0026  a stall names its search; a failed fetch is REPORTED, never rendered as a nil.
ADR-0027  no sha256 here is copied from a landing page; all are recomputed from bytes.
ADR-0029  branch split: the CIC arm is reported separately, never pooled with round-cell.
          NOTHING here touches the pooled DepMap round-cell set (24 Ewing + 3 CIC-DUX4).
ADR-0030  estimator, thresholds, detection floor and pseudocount declared ABOVE, before the
          run.
ADR-0031  assay named: EXPRESSION BY ARRAY (Affymetrix HG-U133 Plus 2.0, Entrez custom
          CDF).  n CRISPR = 0.  n PROTEIN = 0.  n m6A = 0.  There is no functional
          measurement of any kind in this script.
ADR-0032  labelling resource named: the GEO SUBMITTER's own sample characteristics for
          GSE60740 -- NOT DepMap, NOT Cellosaurus, NOT Cell Model Passports.
ADR-0033  n_samples AND n_patients reported: 14 CIC-DUX4 biopsies from 14 patients, 7
          EWSR1-NFATc2 from 7 patients, one biopsy each, no shared-patient derivatives.
ADR-0040  every criterion above carries a magnitude with its quantity named, a confounder
          named in advance, and the verdict its non-firing pre-commits this lane to.  No
          compound criteria: Sim 59's bundled delta-and-p clause is split into B1 and B2.
"""

import gzip
import hashlib
import json
import os

import numpy as np
from scipy.stats import mannwhitneyu

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

MATRIX = os.path.join(DATA, "GSE60740_series_matrix.txt.gz")
PLATFORM = os.path.join(DATA, "GPL17811_table.txt")

# ---- declared free choices (copied UNCHANGED from Sim 59) -----------------------------
FLOOR_PERCENTILE = 10.0          # choice 3a -- BACKGROUND bar
EXPRESSED_PERCENTILE = 50.0      # choice 3b -- EXPRESSED bar (THE OPERATIVE ONE)
ANCHOR_TOL = 0.10                # gate clauses (iii) and (iv)

# ---- pre-registered criterion thresholds ---------------------------------------------
B1_DELTA_BAR = 0.50              # K-63-B1  magnitude bar
B2_P_BAR = 0.05                  # K-63-B2  separability bar
C1_DELTA_BAR = 0.00              # K-63-C1  no-difference point

EXPECTED_SHA = {
    "GSE60740_series_matrix.txt.gz":
        "710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a",
    "GPL17811_table.txt":
        "b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191",
}

# ---- anchors for the adequacy gate ---------------------------------------------------
ANCHORS = {"PRAME": 10.6523, "MAGEA4": 2.6505}     # Sim 56, re-verified Sim 59
ANCHOR_PROBES = {"PRAME": 23532, "MAGEA4": 4103}
ANCHOR_FLOOR = 2.1546                              # Sim 56
NLRC5_ANCHOR = 3.6728                              # Sim 46 -- gate clause (iv), NEW tonight

# ---- the target ----------------------------------------------------------------------
# Entrez id READ OUT OF GPL17811_table.txt, NOT from memory:
#   `54890_at   54890   alkB, alkylation repair homolog 5 (E. coli)`
TARGET = ("ALKBH5", 54890)

# ---- context only: NO CRITERION ATTACHES TO ANY OF THESE ------------------------------
# All Entrez ids read out of GPL17811_table.txt in this session.
CONTEXT = {
    "NLRC5":  84166,   # the already-measured anchor; class-I transactivator
    "METTL3": 56339,   # m6A writer
    "METTL14": 57721,  # m6A writer
    "FTO":    79068,   # the other m6A eraser
    "YTHDF1": 54915,   # m6A reader
    "YTHDF2": 51441,   # m6A reader
    "YTHDF3": 253943,  # m6A reader
    "MYC":     4609,   # the arm PMID 43265454 reports ALKBH5 sustaining
    "CCL5":    6352,   # the immune-permissive programme PMID 43265454 reports
    "ETV4":    2118,   # canonical direct CIC-DUX4 target; DECLARED CONTEXT, NOT A GATE
}
ETV4_EXPECTATION = 0.50   # stated in advance so a surprise stays legible; NOT a gate bar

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
    a, b = np.asarray(a, float), np.asarray(b, float)
    gt = sum(int(x > y) for x in a for y in b)
    lt = sum(int(x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


def main():
    say("=" * 88)
    say("SIM 63 -- ALKBH5: IS THE OSTEOSARCOMA EPITRANSCRIPTOMIC BARRIER'S UPSTREAM NODE")
    say("          EVEN PRESENT ON THE CIC-DUX4 BRANCH?")
    say("Night 23 (2027-01-02) -- mRNA vaccine research lane")
    say("=" * 88)
    say()
    say("Research simulation / hypothesis generation only. NOT medical advice, NOT a")
    say("diagnosis, NOT a testing recommendation, and NOT about any individual")
    say("(SCOPE.md, normative). The unit of analysis is a disease phenotype, never a person.")
    say()
    say("SOURCE PAPER: PMID 43265454, Sci Adv 2027, doi 10.1126/sciadv.aej2660 --")
    say("  abstract RE-FETCHED LIVE FROM NCBI 2027-01-02, `pmc: null`, FULL TEXT NOT READ.")
    say("  OSTEOSARCOMA IS NOT THIS SUBTYPE (P2, sarcoma; not round-cell, not P0, not P1).")
    say()

    verdict = {
        "sim": 63,
        "night": 23,
        "date": "2027-01-02",
        "lane": "mrna-vaccine-lead",
        "source_pmid": "43265454",
        "free_choices": {
            "estimator": "group median of submitter-supplied log2 values; Cliff's delta + "
                         "two-sided Mann-Whitney U",
            "pseudocount": "none",
            "fold_change": "none computed",
            "transform": "none applied (submitter values already log2)",
            "background_floor_pct": FLOOR_PERCENTILE,
            "expressed_bar_pct": EXPRESSED_PERCENTILE,
            "operative_bar": "EXPRESSED BAR (pooled median) -- not the background floor",
            "multiplicity_correction": "NONE APPLIED -- declared, see choice 5",
            "thresholds": {"K-63-B1_delta": B1_DELTA_BAR,
                           "K-63-B2_p": B2_P_BAR,
                           "K-63-C1_delta": C1_DELTA_BAR},
            "priors_declared_before_run": {"K-63-A1": 0.20, "K-63-B1": 0.25,
                                           "K-63-B2": 0.25, "K-63-C1": 0.55},
        },
    }

    # ================= ADEQUACY GATE -- FIRST =================
    say("-" * 88)
    say("ADEQUACY GATE K-63-G0 -- EVALUATED FIRST, BEFORE ANY ALKBH5 NUMBER IS LOOKED AT")
    say("-" * 88)
    gate = {}

    say("\n(i) sha256 RECOMPUTED FROM THE BYTES ON DISK THIS SESSION (fifth recomputation):")
    ok_sha = True
    sha_report = {}
    for name, expected in EXPECTED_SHA.items():
        got = sha256(os.path.join(DATA, name))
        match = (got == expected)
        ok_sha &= match
        sha_report[name] = {"computed": got, "expected": expected, "match": match}
        say(f"    {name}")
        say(f"      computed {got}")
        say(f"      expected {expected}   -> {'MATCH' if match else 'MISMATCH'}")
    gate["i_checksums"] = bool(ok_sha)
    verdict["sha256"] = sha_report

    # ---- load matrix ----
    accs, rows, values = [], [], []
    sample_blobs = {}
    with gzip.open(MATRIX, "rt", errors="replace") as fh:
        in_table = False
        char_lines = []
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("!Sample_geo_accession"):
                accs = [p.strip('"') for p in line.split("\t")[1:]]
            elif line.startswith("!Sample_") and ("characteristics" in line
                                                  or "title" in line
                                                  or "source_name" in line):
                char_lines.append([p.strip('"') for p in line.split("\t")[1:]])
            elif line.startswith("!series_matrix_table_begin"):
                in_table = True
            elif line.startswith("!series_matrix_table_end"):
                in_table = False
            elif in_table:
                parts = line.split("\t")
                probe = parts[0].strip('"')
                if probe == "ID_REF":
                    continue
                try:
                    vals = [float(p.strip('"')) for p in parts[1:]]
                except ValueError:
                    continue
                rows.append(probe)
                values.append(vals)

    mat = np.array(values, dtype=float)
    for i, acc in enumerate(accs):
        sample_blobs[acc] = " | ".join(cl[i] for cl in char_lines if i < len(cl))
    say(f"\n    matrix: {mat.shape[0]:,} probesets x {mat.shape[1]} samples")

    # ---- (ii) groups ----
    groups = {"CIC_primary": [], "NFATc2_primary": [], "other": []}
    for i, acc in enumerate(accs):
        blob = sample_blobs[acc]
        if "CIC-DUX4 tumor" in blob:
            groups["CIC_primary"].append(i)
        elif "EWSR1-NFATc2 tumor" in blob:
            groups["NFATc2_primary"].append(i)
        else:
            groups["other"].append(i)
    cic, cmp_ = groups["CIC_primary"], groups["NFATc2_primary"]

    say("\n(ii) GROUP ASSIGNMENT, from the GEO SUBMITTER's own sample characteristics "
        "(ADR-0032):")
    say(f"     CIC-DUX4 primary tumour biopsies      n_samples = {len(cic)}  "
        f"n_patients = {len(cic)}   (expected 14)")
    say(f"     EWSR1-NFATc2 primary tumour biopsies  n_samples = {len(cmp_)}  "
        f"n_patients = {len(cmp_)}   (expected 7)")
    say(f"     other samples (cell lines / knockdown, NOT USED) = {len(groups['other'])}")
    say("     ADR-0033: INDEPENDENT PATIENTS, one biopsy each -- no shared-patient")
    say("     derivatives, unlike the 3-line / 2-patient DepMap CIC branch.")
    say("     >>> THE COMPARATOR IS EWSR1-NFATc2, A D4 SUB-ENTITY. IT IS NOT EWING SARCOMA.")
    gate["ii_groups"] = bool(len(cic) == 14 and len(cmp_) == 7)

    # ---- bars ----
    pool = mat[np.isfinite(mat)]
    FLOOR = float(np.nanpercentile(pool, FLOOR_PERCENTILE))
    EXPRESSED = float(np.nanpercentile(pool, EXPRESSED_PERCENTILE))
    say(f"\n     BACKGROUND FLOOR (choice 3a) = {FLOOR:.4f}  "
        f"({FLOOR_PERCENTILE:.0f}th pct of {len(pool):,} probeset x sample values)")
    say(f"     EXPRESSED BAR    (choice 3b) = {EXPRESSED:.4f}  "
        f"({EXPRESSED_PERCENTILE:.0f}th pct -- THE OPERATIVE BAR for K-63-A1)")
    verdict["bars"] = {"background_floor": FLOOR, "expressed_bar": EXPRESSED,
                       "n_pooled_values": int(len(pool))}

    idx = {p: i for i, p in enumerate(rows)}
    probe_of = lambda e: f"{e}_at"

    def group_vals(entrez, gidx):
        p = probe_of(entrez)
        return None if p not in idx else mat[idx[p], gidx]

    def pct_rank(v):
        return float((pool < v).sum()) / len(pool) * 100.0

    # ---- (iii) Sim 56/59 anchors ----
    say("\n(iii) SIM 56 / 59 ANCHOR REPRODUCTION (tolerance +/- %.2f):" % ANCHOR_TOL)
    ok_anchor = abs(FLOOR - ANCHOR_FLOOR) <= ANCHOR_TOL
    say(f"      floor          computed {FLOOR:.4f}  expected {ANCHOR_FLOOR:.4f}  "
        f"-> {'OK' if ok_anchor else 'FAIL'}")
    for sym, expected in ANCHORS.items():
        v = group_vals(ANCHOR_PROBES[sym], cic)
        got = float(np.median(v)) if v is not None else float("nan")
        good = bool(np.isfinite(got) and abs(got - expected) <= ANCHOR_TOL)
        ok_anchor &= good
        say(f"      {sym:<14} computed {got:.4f}  expected {expected:.4f}  "
            f"-> {'OK' if good else 'FAIL'}")
    gate["iii_anchors"] = bool(ok_anchor)

    # ---- (iv) Sim 46 NLRC5 anchor -- NEW tonight, the clause that matters most ----
    say("\n(iv) SIM 46 NLRC5 ANCHOR REPRODUCTION -- NEW TONIGHT (tolerance +/- %.2f):"
        % ANCHOR_TOL)
    nl = group_vals(CONTEXT["NLRC5"], cic)
    nl_med = float(np.median(nl)) if nl is not None else float("nan")
    ok_nl = bool(np.isfinite(nl_med) and abs(nl_med - NLRC5_ANCHOR) <= ANCHOR_TOL)
    say(f"      NLRC5 CIC med  computed {nl_med:.4f}  expected {NLRC5_ANCHOR:.4f}  "
        f"(Sim 46)  -> {'OK' if ok_nl else 'FAIL'}")
    say(f"      exact delta from Sim 46: {nl_med - NLRC5_ANCHOR:+.6f}")
    gate["iv_nlrc5_anchor"] = ok_nl

    # ---- (v) measurability ----
    sym, entrez = TARGET
    measurable = probe_of(entrez) in idx
    say(f"\n(v) MEASURABILITY: probeset `{probe_of(entrez)}` for {sym} on GPL17811 -> "
        f"{'PRESENT' if measurable else 'ABSENT -- COVERAGE GAP, NEVER A NULL (ADR-0026)'}")
    say("    >>> METHOD NOTE: a grep of this platform file for the SYMBOL 'ALKBH5' returns")
    say("    >>> NOTHING. The annotation predates the symbol and reads 'alkB, alkylation")
    say("    >>> repair homolog 5 (E. coli)'. A lane that grepped the symbol and stopped")
    say("    >>> would have recorded a FALSE COVERAGE GAP. Entrez id read from the file.")
    gate["v_measurable"] = bool(measurable)

    gate_pass = all(gate.values())
    say()
    say("     GATE K-63-G0: " + ("PASS -- claims may be made" if gate_pass
                                 else "FAIL -- NO CLAIM IS MADE, AND THE BAR IS NOT RE-CUT"))
    for k, v in gate.items():
        say(f"       {k}: {'pass' if v else 'FAIL'}")
    verdict["gate"] = gate
    verdict["gate_pass"] = bool(gate_pass)

    if not gate_pass:
        say("\n  >>> Per the rule written BEFORE the run, no ALKBH5 claim follows.")
        say("  >>> The bar is NOT re-cut (ADR-0034).")
        with open(os.path.join(HERE, "run_log.txt"), "w") as fh:
            fh.write("\n".join(LOG) + "\n")
        json.dump(verdict, open(os.path.join(HERE, "sim63_verdict.json"), "w"), indent=2)
        return 1

    # ================= THE MEASUREMENT =================
    def describe(entrez, label):
        a, b = group_vals(entrez, cic), group_vals(entrez, cmp_)
        if a is None:
            return {"gene": label, "measurable": False,
                    "note": "probeset absent -- COVERAGE GAP, not a null (ADR-0026)"}
        am, bm = float(np.median(a)), float(np.median(b))
        d = cliffs_delta(a, b)
        p = float(mannwhitneyu(a, b, alternative="two-sided").pvalue)
        return {
            "gene": label, "measurable": True, "probeset": probe_of(entrez),
            "cic_median": round(am, 4), "cmp_median": round(bm, 4),
            "delta": round(am - bm, 4), "cliffs_delta": round(d, 4),
            "mwu_p": p,
            "cic_pct_rank": round(pct_rank(am), 2),
            "above_expressed_bar": bool(am >= EXPRESSED),
            "above_background_floor": bool(am >= FLOOR),
            "margin_vs_expressed_bar": round(am - EXPRESSED, 4),
            "cic_values": [round(float(x), 4) for x in a],
        }

    say()
    say("-" * 88)
    say("THE TARGET -- ALKBH5 (the only gene carrying criteria)")
    say("-" * 88)
    t = describe(entrez, sym)
    verdict["target"] = t
    say(f"  probeset                 {t['probeset']}")
    say(f"  CIC-DUX4 median          {t['cic_median']:.4f}   "
        f"(percentile rank {t['cic_pct_rank']:.2f} of the pooled distribution)")
    say(f"  EWSR1-NFATc2 median      {t['cmp_median']:.4f}")
    say(f"  delta (CIC - comparator) {t['delta']:+.4f}")
    say(f"  Cliff's delta            {t['cliffs_delta']:+.4f}")
    say(f"  Mann-Whitney two-sided p {t['mwu_p']:.6f}")
    say(f"  vs EXPRESSED BAR {EXPRESSED:.4f} -> "
        f"{'AT OR ABOVE' if t['above_expressed_bar'] else 'BELOW'} "
        f"(margin {t['margin_vs_expressed_bar']:+.4f})")
    say(f"  vs background floor {FLOOR:.4f} -> "
        f"{'at or above' if t['above_background_floor'] else 'below'}")
    say(f"  per-sample CIC values: {'; '.join(f'{v:.4f}' for v in t['cic_values'])}")

    say()
    say("-" * 88)
    say("CONTEXT -- NO CRITERION ATTACHES TO ANY ROW BELOW (choice 5; ADR-0030)")
    say("-" * 88)
    say(f"  {'gene':<9}{'CIC med':>9}{'cmp med':>9}{'delta':>9}{'cliffs':>9}"
        f"{'mwu p':>11}{'pct':>8}  expressed?")
    ctx = {}
    for label, e in CONTEXT.items():
        r = describe(e, label)
        ctx[label] = r
        if not r.get("measurable"):
            say(f"  {label:<9}  PROBESET ABSENT -- coverage gap, not a null")
            continue
        say(f"  {label:<9}{r['cic_median']:>9.4f}{r['cmp_median']:>9.4f}"
            f"{r['delta']:>+9.4f}{r['cliffs_delta']:>+9.4f}{r['mwu_p']:>11.6f}"
            f"{r['cic_pct_rank']:>8.2f}  {'YES' if r['above_expressed_bar'] else 'no'}")
    verdict["context"] = ctx
    say()
    say(f"  ETV4 expectation declared BEFORE the run: Cliff's delta >= {ETV4_EXPECTATION:+.2f}")
    if ctx.get("ETV4", {}).get("measurable"):
        got_d = ctx["ETV4"]["cliffs_delta"]
        say(f"  ETV4 observed: {got_d:+.4f} -> "
            f"{'consistent with the declared expectation' if got_d >= ETV4_EXPECTATION else 'BELOW THE DECLARED EXPECTATION -- report as a surprise, NOT as a gate failure'}")
    say("  (ETV4 is DECLARED CONTEXT and was deliberately NOT made a gate clause -- see the")
    say("   'NOT A GATE CLAUSE, AND WHY' block in the docstring.)")

    # ================= CRITERIA =================
    say()
    say("=" * 88)
    say("PRE-REGISTERED CRITERIA -- EVALUATED AFTER THE GATE, NEVER RE-CUT (ADR-0034/0040)")
    say("=" * 88)

    a1 = bool(t["cic_median"] < EXPRESSED)
    say(f"\nK-63-A1  route-closing. ALKBH5 CIC median {t['cic_median']:.4f} vs EXPRESSED BAR "
        f"{EXPRESSED:.4f}")
    say(f"         -> {'FIRES' if a1 else 'DOES NOT FIRE'}   (prior 0.20)")
    if a1:
        say("         READING: the ALKBH5 epitranscriptomic-barrier route is CLOSED for this")
        say("         phenotype class at the transcript level.")
    else:
        say("         READING, PRE-COMMITTED BEFORE THE RUN: 'the ALKBH5 route is NOT")
        say("         CLOSED'. NOT 'ALKBH5 is expressed by the tumour cells' and NOT")
        say("         'ALKBH5 is overexpressed'. Bulk tissue cannot assign a transcript to")
        say("         the tumour compartment; ALKBH5 is broadly expressed in stroma,")
        say("         endothelium and infiltrating immune cells; NO DECONVOLUTION IS RUN.")

    b1 = bool(t["cliffs_delta"] >= B1_DELTA_BAR)
    say(f"\nK-63-B1  magnitude half. ALKBH5 Cliff's delta {t['cliffs_delta']:+.4f} vs bar "
        f"+{B1_DELTA_BAR:.2f}")
    say(f"         -> {'FIRES' if b1 else 'DOES NOT FIRE'}   (prior 0.25)")
    if not b1:
        say("         READING, PRE-COMMITTED: 'NOT SHOWN TO BE HIGHER'. Never 'equal' and")
        say("         never 'ALKBH5 is not overexpressed here'. n = 7 comparator; and")
        say("         EWSR1-NFATc2 is a D4 SUB-ENTITY, NOT EWING.")

    b2 = bool(t["mwu_p"] < B2_P_BAR)
    say(f"\nK-63-B2  separability half (SPLIT from B1, not a conjunct). p {t['mwu_p']:.6f} vs "
        f"bar {B2_P_BAR:.2f}")
    say(f"         -> {'FIRES' if b2 else 'DOES NOT FIRE'}   (prior 0.25)")
    if b2 and not b1:
        say("         READING, PRE-COMMITTED: 'statistically separable, magnitude below the")
        say("         large-effect bar' -- NOT overexpression. Ten genes read, NO")
        say("         multiplicity correction applied (choice 5).")

    c1 = bool(t["cliffs_delta"] <= C1_DELTA_BAR)
    say(f"\nK-63-C1  the transfer criterion. ALKBH5 Cliff's delta {t['cliffs_delta']:+.4f} vs "
        f"no-difference point {C1_DELTA_BAR:+.2f},")
    say(f"         in the SAME 14-vs-7 samples in which NLRC5's delta is "
        f"{ctx['NLRC5']['cliffs_delta']:+.4f} (gate-reproduced)")
    say(f"         -> {'FIRES' if c1 else 'DOES NOT FIRE'}   (prior 0.55)")
    if c1:
        say("         READING, PRE-COMMITTED BEFORE THE RUN: 'THE OSTEOSARCOMA MECHANISM IS")
        say("         NOT SUPPORTED AT THE TRANSCRIPT LEVEL ON THIS BRANCH, AND IS NOT")
        say("         CLOSED.' Never 'ALKBH5 is not involved'. The mechanism is")
        say("         POST-TRANSCRIPTIONAL and this is a TRANSCRIPT ARRAY: flat ALKBH5 mRNA")
        say("         is fully consistent with elevated ALKBH5 PROTEIN, altered")
        say("         localization or greater substrate availability -- n PROTEIN = 0,")
        say("         n m6A = 0 for this branch in every public dataset.")
    else:
        say("         READING: ALKBH5 is higher in CIC-DUX4 than in the comparator, which is")
        say("         DIRECTIONALLY CONSISTENT with the osteosarcoma mechanism in ONE cohort")
        say("         against ONE comparator -- never 'ALKBH5 is overexpressed in CIC")
        say("         sarcoma'. The comparator confound is unresolved (see K-63-B1).")

    verdict["criteria"] = {
        "K-63-A1": {"fires": a1, "prior": 0.20,
                    "quantity": "ALKBH5 CIC group median (log2, array)",
                    "bar": EXPRESSED, "observed": t["cic_median"]},
        "K-63-B1": {"fires": b1, "prior": 0.25,
                    "quantity": "ALKBH5 Cliff's delta, CIC vs EWSR1-NFATc2",
                    "bar": B1_DELTA_BAR, "observed": t["cliffs_delta"]},
        "K-63-B2": {"fires": b2, "prior": 0.25,
                    "quantity": "ALKBH5 Mann-Whitney two-sided p, CIC vs EWSR1-NFATc2",
                    "bar": B2_P_BAR, "observed": t["mwu_p"]},
        "K-63-C1": {"fires": c1, "prior": 0.55,
                    "quantity": "ALKBH5 Cliff's delta vs the no-difference point, in the "
                                "same samples where NLRC5 delta = "
                                f"{ctx['NLRC5']['cliffs_delta']:+.4f}",
                    "bar": C1_DELTA_BAR, "observed": t["cliffs_delta"]},
    }

    say()
    say("=" * 88)
    say("WHAT THIS RUN DOES NOT CONTAIN")
    say("=" * 88)
    say("  n CRISPR = 0 . n PROTEIN = 0 . n m6A = 0 . n deconvolution = 0 .")
    say("  No m6A measurement of any kind exists for the CIC branch in any public dataset --")
    say("  that is a COVERAGE GAP (ADR-0026), not a null.")
    say("  The GSE60740 knockdown samples exist and were DELIBERATELY NOT USED (Sim 59's")
    say("  precedent): an Arm-D-style fusion-dependence test is a separate, named follow-on.")
    say("  MHC-I restoration is reported as a TRADE-OFF, never a win: night 21's Sim 55 found")
    say("  CD274 moving over HLA-B on this axis.")

    with open(os.path.join(HERE, "run_log.txt"), "w") as fh:
        fh.write("\n".join(LOG) + "\n")
    json.dump(verdict, open(os.path.join(HERE, "sim63_verdict.json"), "w"), indent=2)
    say("\nwrote run_log.txt and sim63_verdict.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
