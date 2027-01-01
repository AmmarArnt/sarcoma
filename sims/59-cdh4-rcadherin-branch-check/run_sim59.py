#!/usr/bin/env python3
"""
Sim 59 -- CDH4 / R-cadherin: is there an antigen here at all?
=============================================================

NIGHT 22 (2027-01-01).  Run by the ORCHESTRATOR in the main thread, not by a vector lane.
V4 owns the surface-antigen axis and V4 IS NOT A LANE TONIGHT (V2 + V3 are), so the
orchestrator absorbs this check -- the night-20 / night-21 precedent for a carried item
whose owning vector is not dispatched.

Research simulation / hypothesis generation only.  NOT medical advice, NOT a diagnosis,
NOT a testing recommendation, and NOT about any individual (`SCOPE.md`, normative).
The unit of analysis is a disease phenotype, never a person.

--------------------------------------------------------------------------------------
WHY THIS RUNS, AND WHY IT RUNS BEFORE ANYTHING EXPENSIVE
--------------------------------------------------------------------------------------
Tonight's literature scan surfaced:

    "Ca(4)Mab-3: A Novel Anti-Human Cadherin-4/R-Cadherin Monoclonal Antibody"
    2026-12-31, Monoclon Antib Immunodiagn Immunother, doi:10.1177/21679436261519359
    (cited from PubMed, PMID 43262301)

A new anti-CDH4 monoclonal antibody.  The scan's own instruction was explicit: run ONE
CHEAP CHECK of whether CDH4 / R-cadherin is expressed in CIC-rearranged or undifferentiated
round-cell sarcoma BEFORE anyone spends more on it -- and do the check BEFORE a simulation,
not after.  This IS that check.  It is deliberately small.

>>> THIS SCRIPT PERFORMS NO NETWORK FETCH.  Both input objects were downloaded by Sim 19
>>> on 2026-12-21 and have been cached in this repository since; both sha256 values are
>>> RECOMPUTED FROM THE BYTES ON DISK IN THIS SESSION by this script.  See MANIFEST.md.

--------------------------------------------------------------------------------------
WHAT AN ANTIBODY TARGET ACTUALLY NEEDS, STATED UP FRONT SO THE RESULT IS NOT OVERSOLD
--------------------------------------------------------------------------------------
TRANSCRIPT is the FIRST of several links: transcript -> protein -> cell-SURFACE protein ->
accessible epitope -> tumour-restricted enough to spare normal tissue.  This script reads
link ONE only.  A POSITIVE here does not open the route; it only fails to close it.
A NEGATIVE here is the cheap way to close it, which is the point.

--------------------------------------------------------------------------------------
FREE CHOICES, DECLARED IN THE SCRIPT BEFORE THE RUN (ADR-0030)
--------------------------------------------------------------------------------------
1. ESTIMATOR.  Group MEDIAN of submitter-supplied log2 values.  Non-parametric because
   n = 14 and n = 7 and the distributions are not assumed normal.  Cliff's delta +
   Mann-Whitney U (two-sided) for the between-group contrast.
2. NO PSEUDOCOUNT ANYWHERE.  NO FOLD CHANGE ANYWHERE.  NO TRANSFORM APPLIED.
   Submitter values are already log2-scaled.
3. TWO BARS, NOT ONE -- and this is a DELIBERATE CORRECTION OF A KNOWN DEFECT.
   (a) BACKGROUND FLOOR = 10th percentile of ALL probeset x sample values.  Same
       definition as nights 7, 17 and 21, so the number stays comparable to every
       existing GSE60740 result that depends on a floor.
   (b) EXPRESSED BAR = the POOLED MEDIAN of all probeset x sample values.
   >>> The night-21 mRNA lane convicted its OWN criterion of being too lenient for using
   >>> (a) alone: a 10th-percentile floor is a BACKGROUND bar, not an EXPRESSED bar, so a
   >>> gene can clear it while sitting at the 36th percentile.  THAT DEFECT IS NOT REPEATED
   >>> HERE.  The operative criterion below is written against the EXPRESSED bar, and the
   >>> percentile RANK is reported alongside so the magnitude is legible without either bar.
4. PERCENTILE RANK of the group median within the same sample's own distribution,
   reported as the magnitude statement that does not depend on either bar.

--------------------------------------------------------------------------------------
ADEQUACY GATE -- EVALUATED FIRST, BEFORE ANY CDH4 NUMBER IS LOOKED AT (ADR-0034)
--------------------------------------------------------------------------------------
`K-59-G0`.  ALL FOUR clauses must pass or NO CLAIM IS MADE:
   (i)   both sha256 values recompute to the values Sims 19 / 44 / 56 recorded;
   (ii)  group assignment reproduces 14 CIC-DUX4 + 7 EWSR1-NFATc2 primary biopsies;
   (iii) the three Sim 56 anchor values reproduce within +/- 0.10:
            PRAME  CIC median 10.6523
            MAGEA4 CIC median  2.6505
            floor              2.1546
   (iv)  `1002_at` is present on GPL17811 and CDH4 is therefore MEASURABLE here.
>>> IF THE GATE FAILS, THE BAR IS NOT RE-CUT.  Three consecutive nights this project has
>>> declined to re-cut a failing gate; that is the standard and it is not lowered tonight.

--------------------------------------------------------------------------------------
KILL CRITERION -- PRE-REGISTERED, WITH A MAGNITUDE AND A CONFOUNDER (the night-21 lesson)
--------------------------------------------------------------------------------------
`K-59-A1`  THE ROUTE-CLOSING CRITERION.
   FIRES -- i.e. the CDH4 antibody route is CLOSED for this phenotype class -- if the
   CDH4 group median in the 14 CIC-DUX4 primary tumours is BELOW THE EXPRESSED BAR
   (choice 3b), NOT merely at-or-above the background floor.
   MAGNITUDE: the expressed bar (pooled median), not the 10th-percentile floor.
   CONFOUNDER IT MUST SURVIVE: if it does NOT fire -- i.e. CDH4 looks expressed -- the
   positive CANNOT be promoted, because BULK TISSUE CANNOT ASSIGN A TRANSCRIPT TO THE
   TUMOUR COMPARTMENT and CDH4/R-cadherin is a documented RETINAL / NEURAL / ENDOTHELIAL
   cadherin.  Vascular and neural stroma in a bulk biopsy is a live alternative explanation
   and NO DECONVOLUTION IS RUN HERE.  A non-firing K-59-A1 therefore yields
   "NOT CLOSED", never "expressed on the tumour cells".
   PRIOR, DECLARED BEFORE LOOKING: 0.55 that CDH4 is below the expressed bar here
   (i.e. that the route closes).  Honestly uncertain: R-cadherin is retinal/neural by
   name, and round-cell sarcomas carry neuroectodermal-leaning programmes, so this is
   not a criterion written to fire.

`K-59-B1`  THE DRIVER-ROBUSTNESS CRITERION.
   The comparator in GSE60740 is EWSR1-NFATc2, which `CASE-BASELINE.md` section 3 makes a
   D4 SUB-ENTITY -- so Arm B tests DRIVER-ROBUSTNESS across the 0.311 / 0.306 D1-vs-D4
   coin flip, and it CANNOT test "CIC vs Ewing".  EWSR1-NFATc2 IS NOT EWING SARCOMA.
   FIRES if CDH4 differs between the two branches by |Cliff's delta| >= 0.50 AND
   Mann-Whitney p < 0.05 -- i.e. if the antigen is NOT driver-robust.
   MAGNITUDE: delta 0.50 and p 0.05 together, not either alone.
   CONFOUNDER: n = 7 on the comparator side; an underpowered non-difference is NOT
   evidence of sameness, and a non-firing K-59-B1 is reported as "not shown to differ".

--------------------------------------------------------------------------------------
PROVENANCE OBLIGATIONS OBSERVED
--------------------------------------------------------------------------------------
ADR-0029  branch split: the CIC arm is reported separately, never pooled with round-cell.
ADR-0031  assay named: EXPRESSION BY ARRAY (Affymetrix HG-U133 Plus 2.0, Entrez custom CDF).
          There is NO protein and NO CRISPR number anywhere in this script.
ADR-0032  labelling resource named: the GEO SUBMITTER's own sample characteristics
          (`GSE60740`, PMID pending in that series' own record) -- NOT DepMap, NOT
          Cellosaurus, NOT Cell Model Passports.
ADR-0033  n_lines AND n_patients reported: these are PRIMARY TUMOUR BIOPSIES, 14 CIC-DUX4
          from 14 patients and 7 EWSR1-NFATc2 from 7 patients -- no shared-patient
          derivatives, which is precisely why this resource is stronger than the 3-line /
          2-patient DepMap CIC branch for a presence question.
"""

import gzip
import hashlib
import json
import os
import sys

import numpy as np
from scipy.stats import mannwhitneyu

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

MATRIX = os.path.join(DATA, "GSE60740_series_matrix.txt.gz")
PLATFORM = os.path.join(DATA, "GPL17811_table.txt")

# ---- declared free choices -----------------------------------------------------------
FLOOR_PERCENTILE = 10.0          # choice 3a -- BACKGROUND bar
EXPRESSED_PERCENTILE = 50.0      # choice 3b -- EXPRESSED bar (the operative one)
ANCHOR_TOL = 0.10                # gate clause (iii)

# ---- expected checksums, as recorded by Sims 19 / 44 / 56 ----------------------------
EXPECTED_SHA = {
    "GSE60740_series_matrix.txt.gz":
        "710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a",
    "GPL17811_table.txt":
        "b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191",
}

# ---- Sim 56 anchors, for the adequacy gate -------------------------------------------
ANCHORS = {"PRAME": 10.6523, "MAGEA4": 2.6505}
ANCHOR_FLOOR = 2.1546

# ---- genes ---------------------------------------------------------------------------
# CDH4 entrez id CONFIRMED FROM GPL17811_table.txt itself, not from memory:
#   `1002_at  1002  cadherin 4, type 1, R-cadherin (retinal)`
TARGET = ("CDH4", 1002)
ANCHOR_PROBES = {"PRAME": 23532, "MAGEA4": 4103}
# Cadherin-family context, reported as CONTEXT ONLY and under no criterion:
CONTEXT = {"CDH2": 1000, "CDH3": 1001, "CDH11": 1009, "CDH1": 999}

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
    say("=" * 86)
    say("SIM 59 -- CDH4 / R-CADHERIN: IS THERE AN ANTIGEN HERE AT ALL?")
    say("Night 22 (2027-01-01) -- run by the ORCHESTRATOR; V4 owns this axis and is not a lane")
    say("=" * 86)
    say()
    say("Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis,")
    say("NOT a testing recommendation, and NOT about any individual (SCOPE.md, normative).")
    say()

    # ---------------- gate clause (i): checksums ----------------
    say("-" * 86)
    say("ADEQUACY GATE K-59-G0 -- EVALUATED FIRST, BEFORE ANY CDH4 NUMBER IS LOOKED AT")
    say("-" * 86)
    gate = {}
    say("\n(i) sha256 RECOMPUTED FROM THE BYTES ON DISK THIS SESSION:")
    ok_sha = True
    for name, expected in EXPECTED_SHA.items():
        got = sha256(os.path.join(DATA, name))
        match = (got == expected)
        ok_sha &= match
        say(f"    {name}")
        say(f"      computed {got}")
        say(f"      expected {expected}   -> {'MATCH' if match else 'MISMATCH'}")
    gate["i_checksums"] = bool(ok_sha)

    # ---------------- load matrix ----------------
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

    # ---------------- gate clause (ii): group assignment ----------------
    groups = {"CIC_primary": [], "NFATc2_primary": [], "other": []}
    for i, acc in enumerate(accs):
        blob = sample_blobs[acc]
        if "CIC-DUX4 tumor" in blob:
            groups["CIC_primary"].append(i)
        elif "EWSR1-NFATc2 tumor" in blob:
            groups["NFATc2_primary"].append(i)
        else:
            groups["other"].append(i)

    cic = groups["CIC_primary"]
    cmp_ = groups["NFATc2_primary"]
    say("\n(ii) GROUP ASSIGNMENT, from the GEO SUBMITTER's own sample characteristics (ADR-0032):")
    say(f"     CIC-DUX4 primary tumour biopsies    n_samples = {len(cic)}  "
        f"n_patients = {len(cic)}   (expected 14)")
    say(f"     EWSR1-NFATc2 primary tumour biopsies n_samples = {len(cmp_)}  "
        f"n_patients = {len(cmp_)}   (expected 7)")
    say(f"     other samples in the series (cell lines / knockdown, NOT USED) = {len(groups['other'])}")
    say("     ADR-0033: these are INDEPENDENT PATIENTS, one biopsy each -- no shared-patient")
    say("     derivatives, unlike the 3-line / 2-patient DepMap CIC branch.")
    gate["ii_groups"] = bool(len(cic) == 14 and len(cmp_) == 7)

    # ---------------- bars ----------------
    pool = mat[np.isfinite(mat)]
    FLOOR = float(np.nanpercentile(pool, FLOOR_PERCENTILE))
    EXPRESSED = float(np.nanpercentile(pool, EXPRESSED_PERCENTILE))
    say(f"\n     BACKGROUND FLOOR (choice 3a) = {FLOOR:.4f}  "
        f"({FLOOR_PERCENTILE:.0f}th pct of {len(pool):,} probeset x sample values)")
    say(f"     EXPRESSED BAR    (choice 3b) = {EXPRESSED:.4f}  "
        f"({EXPRESSED_PERCENTILE:.0f}th pct -- THE OPERATIVE BAR for K-59-A1)")

    idx = {p: i for i, p in enumerate(rows)}

    def probe_of(entrez):
        return f"{entrez}_at"

    def group_vals(entrez, gidx):
        p = probe_of(entrez)
        if p not in idx:
            return None
        return mat[idx[p], gidx]

    # ---------------- gate clause (iii): anchors ----------------
    say("\n(iii) SIM 56 ANCHOR REPRODUCTION (tolerance +/- %.2f):" % ANCHOR_TOL)
    ok_anchor = abs(FLOOR - ANCHOR_FLOOR) <= ANCHOR_TOL
    say(f"      floor          computed {FLOOR:.4f}  expected {ANCHOR_FLOOR:.4f}  "
        f"-> {'OK' if ok_anchor else 'FAIL'}")
    for sym, expected in ANCHORS.items():
        v = group_vals(ANCHOR_PROBES[sym], cic)
        got = float(np.median(v)) if v is not None else float("nan")
        good = np.isfinite(got) and abs(got - expected) <= ANCHOR_TOL
        ok_anchor &= bool(good)
        say(f"      {sym:<14} computed {got:.4f}  expected {expected:.4f}  "
            f"-> {'OK' if good else 'FAIL'}")
    gate["iii_anchors"] = bool(ok_anchor)

    # ---------------- gate clause (iv): measurability ----------------
    sym, entrez = TARGET
    measurable = probe_of(entrez) in idx
    say(f"\n(iv) MEASURABILITY: probeset `{probe_of(entrez)}` for {sym} on GPL17811 "
        f"-> {'PRESENT' if measurable else 'ABSENT -- COVERAGE GAP, NEVER A NULL (ADR-0026)'}")
    gate["iv_measurable"] = bool(measurable)

    gate_pass = all(gate.values())
    say()
    say("     GATE K-59-G0: " + ("PASS -- claims may be made" if gate_pass
                                 else "FAIL -- NO CLAIM IS MADE, AND THE BAR IS NOT RE-CUT"))
    for k, v in gate.items():
        say(f"       {k}: {'pass' if v else 'FAIL'}")

    if not gate_pass:
        say("\n  >>> Per the rule written BEFORE the run, no CDH4 claim follows. "
            "The bar is NOT re-cut.")
        with open(os.path.join(HERE, "run_log.txt"), "w") as fh:
            fh.write("\n".join(LOG) + "\n")
        json.dump({"gate": gate, "gate_pass": False},
                  open(os.path.join(HERE, "sim59_verdict.json"), "w"), indent=2)
        return 1

    # ---------------- the contrast ----------------
    def describe(entrez, label, under_criterion):
        a = group_vals(entrez, cic)
        b = group_vals(entrez, cmp_)
        if a is None:
            return {"gene": label, "measurable": False}
        med_a, med_b = float(np.median(a)), float(np.median(b))
        # percentile rank of the CIC median within the pooled distribution
        pct = float((pool < med_a).sum() / len(pool) * 100.0)
        # rank among probeset medians in the CIC group
        cic_medians = np.median(mat[:, cic], axis=1)
        rank = int((cic_medians > med_a).sum() + 1)
        delta = cliffs_delta(a, b)
        try:
            p = float(mannwhitneyu(a, b, alternative="two-sided").pvalue)
        except ValueError:
            p = float("nan")
        return {
            "gene": label, "measurable": True, "probeset": probe_of(entrez),
            "cic_median": round(med_a, 4),
            "cic_min": round(float(np.min(a)), 4), "cic_max": round(float(np.max(a)), 4),
            "cic_n": len(a),
            "cic_n_at_or_below_floor": int(np.sum(a <= FLOOR)),
            "cic_n_below_expressed_bar": int(np.sum(a < EXPRESSED)),
            "median_below_expressed_bar": bool(med_a < EXPRESSED),
            "median_at_or_below_floor": bool(med_a <= FLOOR),
            "percentile_of_pooled": round(pct, 2),
            "rank_of_probeset_medians": rank,
            "n_probesets": len(cic_medians),
            "nfatc2_median": round(med_b, 4), "nfatc2_n": len(b),
            "delta_cic_minus_nfatc2": round(med_a - med_b, 4),
            "cliffs_delta": round(delta, 4),
            "mannwhitney_p": round(p, 4),
            "under_criterion": under_criterion,
        }

    say()
    say("-" * 86)
    say("ARM A -- CDH4 against the two bars, in 14 CIC-DUX4 PRIMARY TUMOURS (14 patients)")
    say("ARM B -- CDH4, CIC-DUX4 vs the EWSR1-NFATc2 comparator (7 patients)")
    say("  >>> ARM B'S COMPARATOR IS *NOT* EWING SARCOMA.  EWSR1-NFATc2 is a D4 SUB-ENTITY")
    say("  >>> per CASE-BASELINE.md section 3, so Arm B tests DRIVER-ROBUSTNESS across the")
    say("  >>> 0.311 / 0.306 coin flip.  It CANNOT test a CIC-vs-Ewing clause.")
    say("-" * 86)

    res = {}
    res[sym] = describe(entrez, sym, True)
    for csym, centrez in CONTEXT.items():
        res[csym] = describe(centrez, csym, False)
    for asym, aentrez in ANCHOR_PROBES.items():
        res[asym] = describe(aentrez, asym, False)

    say()
    say("| gene | probeset | CIC median | CIC min..max | n<expressed bar | n<=floor | "
        "pooled pct | rank | NFATc2 median | delta | Cliff d | MW p | under criterion? |")
    say("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for g in [sym] + list(CONTEXT) + list(ANCHOR_PROBES):
        r = res[g]
        if not r["measurable"]:
            say(f"| **{g}** | -- | NO PROBESET -- COVERAGE GAP, NEVER A NULL | | | | | | | | | | |")
            continue
        say(f"| **{g}** | `{r['probeset']}` | **{r['cic_median']:.4f}** | "
            f"{r['cic_min']:.4f}..{r['cic_max']:.4f} | {r['cic_n_below_expressed_bar']}/{r['cic_n']} | "
            f"{r['cic_n_at_or_below_floor']}/{r['cic_n']} | {r['percentile_of_pooled']:.2f} | "
            f"{r['rank_of_probeset_medians']}/{r['n_probesets']} | {r['nfatc2_median']:.4f} | "
            f"{r['delta_cic_minus_nfatc2']:+.4f} | {r['cliffs_delta']:+.4f} | "
            f"{r['mannwhitney_p']:.4f} | {'YES' if r['under_criterion'] else 'context only'} |")

    # ---------------- criteria ----------------
    t = res[sym]
    say()
    say("-" * 86)
    say("PRE-REGISTERED CRITERIA -- VERDICTS")
    say("-" * 86)

    k59a1 = bool(t["median_below_expressed_bar"])
    say(f"\nK-59-A1 (route closed if CDH4 CIC median is BELOW the EXPRESSED bar):")
    say(f"   CDH4 CIC-DUX4 median      = {t['cic_median']:.4f}")
    say(f"   EXPRESSED bar (operative) = {EXPRESSED:.4f}")
    say(f"   BACKGROUND floor          = {FLOOR:.4f}")
    say(f"   samples below expressed bar = {t['cic_n_below_expressed_bar']}/{t['cic_n']}; "
        f"at/below floor = {t['cic_n_at_or_below_floor']}/{t['cic_n']}")
    say(f"   percentile of pooled distribution = {t['percentile_of_pooled']:.2f}; "
        f"rank {t['rank_of_probeset_medians']} of {t['n_probesets']} probeset medians")
    say(f"   PRIOR DECLARED BEFORE LOOKING = 0.55 that it fires")
    if k59a1:
        say("   >>> K-59-A1 FIRES.  CDH4 transcript is BELOW the expressed bar in this entity.")
        say("   >>> The CDH4 antibody route is CLOSED for this phenotype class ON TRANSCRIPT.")
    else:
        say("   >>> K-59-A1 DOES NOT FIRE.  CDH4 is at or above the expressed bar.")
        say("   >>> PER THE PRE-REGISTERED CONFOUNDER CLAUSE this yields 'NOT CLOSED', NEVER")
        say("   >>> 'expressed on the tumour cells': bulk tissue cannot assign the transcript to")
        say("   >>> the tumour compartment, CDH4/R-cadherin is a retinal/neural/endothelial")
        say("   >>> cadherin, vascular and neural stroma is a live alternative explanation, and")
        say("   >>> NO DECONVOLUTION WAS RUN.")

    k59b1 = bool(abs(t["cliffs_delta"]) >= 0.50 and t["mannwhitney_p"] < 0.05)
    say(f"\nK-59-B1 (NOT driver-robust if |Cliff d| >= 0.50 AND p < 0.05):")
    say(f"   Cliff's delta = {t['cliffs_delta']:+.4f} (bar 0.50) ; "
        f"Mann-Whitney p = {t['mannwhitney_p']:.4f} (bar 0.05)")
    if k59b1:
        say("   >>> K-59-B1 FIRES.  CDH4 differs across the D1 / D4 branches -- NOT driver-robust.")
    else:
        say("   >>> K-59-B1 DOES NOT FIRE.  Reported as 'NOT SHOWN TO DIFFER', never as 'the same':")
        say(f"   >>> n = {t['nfatc2_n']} on the comparator side, and an underpowered non-difference")
        say("   >>> is not evidence of sameness.")

    say()
    say("-" * 86)
    say("WHAT THIS RUN CANNOT ESTABLISH")
    say("-" * 86)
    say("  - PROTEIN.  No protein, no surface protein, no epitope accessibility. Link 1 of 5.")
    say("  - TUMOUR COMPARTMENT.  Bulk biopsy; no deconvolution; stromal/vascular/neural")
    say("    contribution is not excluded in either direction.")
    say("  - NORMAL-TISSUE SPARING.  CDH4 is a retinal/neural cadherin by name; this run says")
    say("    NOTHING about a therapeutic window and nothing about on-target off-tumour risk.")
    say("  - THE UNDIFFERENTIATED ROUND-CELL STRATUM.  GSE60740 carries CIC-DUX4 and")
    href = "    EWSR1-NFATc2 only.  'Undifferentiated round-cell sarcoma' is UNEXAMINED here,"
    say(href)
    say("    NOT unsupported -- a coverage state, not a result (ADR-0026).")
    say("  - THE ANTIBODY ITSELF.  Ca(4)Mab-3's own characterisation was NOT read in this run;")
    say("    only its existence motivated the check.  Its reactivity, format, affinity and any")
    say("    sarcoma testing are UNEXAMINED.")

    verdict = {
        "sim": 59,
        "night": 22,
        "date": "2027-01-01",
        "run_by": "orchestrator (main thread) -- V4 owns this axis and was not a lane",
        "motivating_source": {
            "title": "Ca(4)Mab-3: A Novel Anti-Human Cadherin-4/R-Cadherin Monoclonal Antibody",
            "journal": "Monoclon Antib Immunodiagn Immunother",
            "date": "2026-12-31",
            "doi": "10.1177/21679436261519359",
            "pmid": "43262301",
            "note": "cited from PubMed; the paper itself was NOT read in this run",
        },
        "gate": gate,
        "gate_pass": True,
        "free_choices": {
            "estimator": "group median of submitter log2 values; Cliff's delta + two-sided Mann-Whitney",
            "pseudocount": None,
            "fold_change": None,
            "transform": None,
            "background_floor": round(FLOOR, 4),
            "background_floor_percentile": FLOOR_PERCENTILE,
            "expressed_bar": round(EXPRESSED, 4),
            "expressed_bar_percentile": EXPRESSED_PERCENTILE,
            "operative_bar": "expressed_bar",
        },
        "cohort": {
            "resource": "GSE60740 / GPL17811",
            "assay": "expression BY ARRAY (Affymetrix HG-U133 Plus 2.0, Entrez custom CDF)",
            "labelling_resource": "GEO submitter sample characteristics",
            "cic_n_samples": len(cic), "cic_n_patients": len(cic),
            "comparator": "EWSR1-NFATc2 (a D4 sub-entity; NOT Ewing sarcoma)",
            "comparator_n_samples": len(cmp_), "comparator_n_patients": len(cmp_),
            "crispr_n": 0, "protein_n": 0,
        },
        "results": res,
        "K_59_A1_route_closed_FIRES": k59a1,
        "K_59_A1_prior_declared_before_run": 0.55,
        "K_59_B1_not_driver_robust_FIRES": k59b1,
        "undifferentiated_round_cell_stratum": "UNEXAMINED -- not in this series (ADR-0026)",
    }
    json.dump(verdict, open(os.path.join(HERE, "sim59_verdict.json"), "w"), indent=2)
    with open(os.path.join(HERE, "run_log.txt"), "w") as fh:
        fh.write("\n".join(LOG) + "\n")
    say()
    say("Wrote sim59_verdict.json and run_log.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
