#!/usr/bin/env python
"""
Sim 65 -- the independent-units census of PRIDE `PXD050234`, the Ewing proteome resource
`K1` / `L-V4-EWS-PROTEOME-HLA-PROGNOSIS` has named and NOT opened for four consecutive nights.

NIGHT 23 (2027-01-02).  Orchestrator, main thread.  V4 is not a lane for the third night running
and this is V4's axis.

THE QUESTION, and it is deliberately NOT the biological one
------------------------------------------------------------
Before anyone spends on this resource: **how many INDEPENDENT UNITS does it actually contain, and
is its disease annotation usable?**  ADR-0033 requires `n_lines` and `n_patients` rather than a
row count, and this project has twice been caught quoting a row count as a cohort size.

⚠⚠ THIS IS NOT A PROTEIN MEASUREMENT AND CONTAINS NO PROTEIN NUMBER.  No expression value, no
abundance, no HLA/B2M/NLRC5/PSMB9 coverage figure is read here, because the file that would carry
them was NOT downloaded -- see the size finding below, which is itself half the result.

⚠ It is an EWING cohort, so anything derived from it is an Ewing / P1 proxy and NEVER a
CIC-branch number (ADR-0029).  Golden rule 8: PROVENANCE, not a biological claim in any vector.

ADR-0030 -- THE FREE CHOICES, DECLARED HERE BEFORE THE RUN
----------------------------------------------------------
  * Estimator: counting.  Distinct values of a field, and distinct values of a REGEX-DERIVED key.
    No statistic, no threshold, no pseudocount, nothing to transform.
  * Run -> sample collapse: strip the trailing compensation-voltage / load suffix
    `_CV<d>_<d>[_<d>]ng.raw` from `comment[data file]`.  This is declared as a STRING OPERATION on
    file names and NOT as a claim that the submitters intended those runs as replicates.
  * Sample -> donor collapse: the first `Ews<digits>` group in the collapsed name.
    ⚠⚠ DECLARED AS AN INFERENCE, NOT A READING: the SDRF carries NO patient, donor, subject or
    individual column at all, so this key is derived from file-name structure and is a
    `[VERIFY]` quantity.  It is reported as an UPPER BOUND on independence, never as a patient
    count.

PRE-REGISTERED CRITERIA -- declared before the run, ADR-0040 compliant
----------------------------------------------------------------------
`K-65-G0`  ADEQUACY GATE, EVALUATED FIRST.  The downloaded file must be the file the archive
           says it is: its sha256 is recomputed from the bytes on disk and its byte count must
           equal the `Content-Length` the server reported on a separate HEAD request
           (255,582 B), and it must parse as a tab-separated table with the SDRF column
           `comment[data file]` present.  MAGNITUDE: exact byte equality and the named column
           present, not "about right".
           CONFOUNDER it must survive: a truncated or error-page response can still arrive with
           HTTP 200 -- night 22 recorded a 200 carrying 51,713 B of catalogue default and a 200
           carrying a JavaScript shell, and this very session saw TWO HTTP 200 responses of ZERO
           BYTES from the PRIDE v2 files endpoint.  PRE-COMMITTED VERDICT: if the byte count or
           the column is wrong the run reports NOTHING and is recorded as a FETCH FAILURE, never
           as a nil (ADR-0026).

`K-65-A1`  MAGNITUDE: the number of INDEPENDENT UNITS is smaller than the number of runs by a
           factor of >= 1.5.  A factor below 1.5 would mean the row count is a usable proxy for
           the cohort size and that no units warning is needed.
           CONFOUNDER it must survive: the collapse keys are DERIVED rather than declared, so an
           over-aggressive regex would manufacture the very finding it is testing for.  The run
           therefore reports the count at THREE levels (runs / collapsed samples / donor
           prefixes) and pre-commits to quoting ALL THREE together, so that a reader can reject
           either collapse and still see the count it rejects.
           PRE-COMMITTED VERDICT IF IT DOES NOT FIRE: "the run count is a usable proxy for the
           cohort size in this resource" -- which would be a useful negative and is reported as
           one.

`K-65-B1`  MAGNITUDE: the fraction of runs whose `characteristics[disease]` field carries a
           usable disease value is < 1.00, i.e. ANY run lacks one.  The bar is set at the only
           place it can be for an annotation-usability question: a resource whose disease column
           is usable for cohort selection must carry a disease value on every row it would
           select.
           CONFOUNDER it must survive: the absence of a disease value in a community-annotated
           SDRF is not evidence that the SUBMITTERS failed to record the disease -- the
           annotation layer and the submission are different artifacts, and the project title
           names the disease.  PRE-COMMITTED VERDICT: a firing criterion says "THIS ANNOTATION
           FILE cannot be used to select a disease cohort", and NEVER "the disease is unknown".

`K-65-C1`  MAGNITUDE: the SDRF's own replicate fields contradict its own file names -- i.e. every
           row declares `technical replicate` = 1 while >= 1 collapsed sample has >= 2 runs.
           A single contradicting sample is enough, because this is a consistency check on a
           metadata file and not an estimate of anything.
           CONFOUNDER it must survive: two runs of one sample at two compensation voltages are
           not necessarily "technical replicates" in the submitters' sense, so the contradiction
           may be a VOCABULARY mismatch rather than an error.  PRE-COMMITTED VERDICT: a firing
           criterion says "the replicate fields cannot be taken at face value", and NEVER "the
           submitters mislabelled their replicates".

One file was downloaded (255,582 B).  The processed search output was NOT downloaded and its size
is reported instead.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SDRF = HERE / "data" / "PXD050234_community_annotated.sdrf.tsv"

EXPECTED_BYTES = 255_582          # from a separate HEAD request, recorded before the GET
REQUIRED_COLUMN = "comment[data file]"
UNITS_FACTOR_BAR = 1.5            # K-65-A1 magnitude
CV_SUFFIX = re.compile(r"_CV\d+_\d+_?\d*ng?\.raw$", re.IGNORECASE)
DONOR_KEY = re.compile(r"Ews(\d+)", re.IGNORECASE)

# Reported, NOT downloaded.  Both figures from HEAD requests in this session.
SEARCH_OUTPUT = {"name": "search_output.7z", "bytes": 3_220_172_683,
                 "last_modified": "Wed, 31 Dec 2025 06:11:24 GMT",
                 "downloaded": False,
                 "why_not": "3.22 GB and a 7z archive; not a cheap download, which is itself "
                            "half this sim's result"}

LOG: list[str] = []


def log(s: str = "") -> None:
    LOG.append(s)
    print(s)


def main() -> int:
    log("=" * 96)
    log("Sim 65 -- independent-units census of PRIDE PXD050234 (Ewing proteome)")
    log("Night 23, 2027-01-02.  Orchestrator, main thread.")
    log("=" * 96)
    log("")
    log("DECLARED BEFORE THE RUN (ADR-0030):")
    log("  estimator            counting distinct values; no statistic, no threshold, no pseudocount")
    log("  run -> sample        strip trailing _CV<d>_<d>[_<d>]ng.raw  (a STRING OPERATION on file")
    log("                       names, NOT a claim about submitter intent)")
    log("  sample -> donor      first Ews<digits> group.  ⚠⚠ AN INFERENCE, NOT A READING -- the SDRF")
    log("                       has NO patient/donor/subject column at all.  [VERIFY].  Reported as")
    log("                       an UPPER BOUND on independence, never as a patient count")
    log(f"  K-65-A1 bar          units factor >= {UNITS_FACTOR_BAR}")
    log("")

    if not SDRF.exists():
        log(f"  *** MISSING INPUT {SDRF} -- recorded as a FETCH FAILURE, not a nil (ADR-0026). ***")
        return 1

    raw = SDRF.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()

    # ------------------------------------------------------------------ K-65-G0, FIRST
    log("-" * 96)
    log("K-65-G0  ADEQUACY GATE -- evaluated FIRST (ADR-0034)")
    log("-" * 96)
    log(f"  sha256 recomputed from the bytes on disk : {digest}")
    log(f"  bytes on disk                            : {len(raw)}")
    log(f"  Content-Length reported by a SEPARATE HEAD: {EXPECTED_BYTES}")
    bytes_ok = len(raw) == EXPECTED_BYTES
    rows = list(csv.DictReader(SDRF.open(newline=""), delimiter="\t"))
    col_ok = bool(rows) and REQUIRED_COLUMN in rows[0]
    log(f"  byte equality                            : {'PASS' if bytes_ok else 'FAIL'}")
    log(f"  required column `{REQUIRED_COLUMN}` present: {'PASS' if col_ok else 'FAIL'}")
    log("  ⚠ The confounder this clause exists for, and it WAS LIVE in this session: the PRIDE v2")
    log("    `files/byProject` endpoint returned HTTP 200 with ZERO BYTES, twice, and night 22")
    log("    recorded a 200 carrying a catalogue default and a 200 carrying a JavaScript shell.")
    log("    A 200 is not an answer.")
    if not (bytes_ok and col_ok):
        log("")
        log("  *** THE RUN IS NOT EVALUABLE.  Recorded as a FETCH FAILURE, never as a nil. ***")
        (HERE / "sim65_verdict.json").write_text(json.dumps(
            {"gate_pass": False, "sha256": digest, "bytes": len(raw)}, indent=2))
        (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
        return 1
    log("")
    log("  => K-65-G0 PASSES 2/2")
    log("")

    # ------------------------------------------------------------------ the census
    files = [r[REQUIRED_COLUMN] for r in rows]
    samples = [CV_SUFFIX.sub("", f) for f in files]
    donors = []
    unkeyed = []
    for s in samples:
        m = DONOR_KEY.search(s)
        (donors.append(m.group(1)) if m else unkeyed.append(s))

    n_runs, n_samples, n_donors = len(rows), len(set(samples)), len(set(donors))
    per_sample = Counter(Counter(samples).values())
    per_donor = Counter(Counter(set(zip(samples, donors))).values())
    samples_per_donor = Counter()
    for s, d in set(zip(samples, donors)):
        samples_per_donor[d] += 1

    log("-" * 96)
    log("K-65-A1  are the independent units materially fewer than the rows?")
    log("-" * 96)
    log(f"  RUNS (rows in the SDRF)                      : {n_runs}")
    log(f"  distinct `source name` values                : {len(set(r['source name'] for r in rows))}")
    log(f"  COLLAPSED SAMPLES (CV suffix stripped)       : {n_samples}")
    log(f"  DONOR PREFIXES (Ews<digits>, INFERRED)       : {n_donors}")
    log(f"  base samples with no Ews<digits> key         : {len(unkeyed)}")
    log(f"  runs per collapsed sample                    : {dict(per_sample)}")
    log(f"  collapsed samples per donor prefix           : {dict(Counter(samples_per_donor.values()))}")
    f_run_sample = n_runs / n_samples
    f_run_donor = n_runs / n_donors
    log(f"  factor runs / samples                        : {f_run_sample:.4f}")
    log(f"  factor runs / donor prefixes                 : {f_run_donor:.4f}")
    a1 = f_run_donor >= UNITS_FACTOR_BAR
    log("")
    log(f"  => K-65-A1 {'FIRES' if a1 else 'DOES NOT FIRE'} "
        f"({f_run_donor:.4f} vs bar {UNITS_FACTOR_BAR})")
    log("  ⚠ Per the confounder clause, ALL THREE counts are quoted together so a reader who")
    log("    rejects either collapse can still see the count they reject.")
    log("")

    log("-" * 96)
    log("K-65-B1  is the disease annotation usable for cohort selection?")
    log("-" * 96)
    dis = Counter(r.get("characteristics[disease]", "<column absent>") for r in rows)
    for v, c in dis.most_common(8):
        log(f"    {c:5d}  characteristics[disease] = {v!r}")
    usable = sum(c for v, c in dis.items()
                 if v.strip().lower() not in ("not available", "not applicable", "", "na", "n/a",
                                              "<column absent>"))
    frac_usable = usable / n_runs
    b1 = frac_usable < 1.0
    log(f"  runs carrying a usable disease value         : {usable}/{n_runs} = {frac_usable:.4f}")
    log("")
    log(f"  => K-65-B1 {'FIRES' if b1 else 'DOES NOT FIRE'}")
    if b1:
        log("     PRE-COMMITTED VERDICT: THIS ANNOTATION FILE cannot be used to select a disease")
        log("     cohort.  ⚠⚠ It does NOT say the disease is unknown -- the project title names it")
        log("     (`Proteomic landscapes of Ewing sarcoma…`) and the annotation layer is a different")
        log("     artifact from the submission.")
    log("")
    log("  ⚠⚠ ADDITIONAL, UNPLANNED AND NOT UNDER ANY CRITERION (ADR-0025 §1): the organism-part")
    log("     field.  It is reported because it is plainly wrong and because anything quoting this")
    log("     file must carry the note, exactly as GSE218036's THYMIC-metadata defect does.")
    op = Counter(r.get("characteristics[organism part]", "<absent>") for r in rows)
    for v, c in op.most_common(5):
        log(f"       {c:5d}  characteristics[organism part] = {v!r}")
    ct = Counter(r.get("characteristics[cell type]", "<absent>") for r in rows)
    for v, c in ct.most_common(3):
        log(f"       {c:5d}  characteristics[cell type]     = {v!r}")
    log("")

    log("-" * 96)
    log("K-65-C1  do the SDRF's own replicate fields contradict its own file names?")
    log("-" * 96)
    tech = Counter(r.get("comment[technical replicate]", "<absent>") for r in rows)
    bio = Counter(r.get("characteristics[biological replicate]", "<absent>") for r in rows)
    log(f"  comment[technical replicate]                 : {dict(tech)}")
    log(f"  characteristics[biological replicate]        : {dict(bio)}")
    multi = sum(1 for k, v in Counter(samples).items() if v >= 2)
    log(f"  collapsed samples carrying >= 2 runs         : {multi}")
    c1 = (multi >= 1) and (set(tech) == {"1"})
    log("")
    log(f"  => K-65-C1 {'FIRES' if c1 else 'DOES NOT FIRE'}")
    if c1:
        log("     PRE-COMMITTED VERDICT: the replicate fields cannot be taken at face value.")
        log("     ⚠⚠ It does NOT say the submitters mislabelled anything -- two runs of one sample")
        log("     at two compensation voltages may not be 'technical replicates' in their sense, so")
        log("     this may be a VOCABULARY mismatch rather than an error.")
    log("")

    log("-" * 96)
    log("WHAT WAS NOT DOWNLOADED, AND IT IS HALF THE RESULT")
    log("-" * 96)
    log(f"  {SEARCH_OUTPUT['name']}  =  {SEARCH_OUTPUT['bytes']:,} bytes "
        f"({SEARCH_OUTPUT['bytes'] / 1e9:.2f} GB), last modified {SEARCH_OUTPUT['last_modified']}")
    log("  ⚠⚠ The processed DIA-NN search output EXISTS and is IDENTIFIED -- and it is 3.22 GB in a")
    log("     7z archive.  The handoff has called this item 'concrete and cheap' for FOUR NIGHTS.")
    log("     It is concrete.  It is NOT cheap, and that mis-scoping is why four nights passed.")
    log("  ⚠ So the HLA/B2M/TAP1/PSMB8/PSMB9/NLRC5/PRAME coverage question that `K1` actually asks")
    log("    remains a COVERAGE GAP and is NOT answered here (ADR-0026).  Nothing in this sim reads")
    log("    a single protein abundance.")
    log("")

    verdict = {
        "sim": 65, "night": 23, "date": "2027-01-02",
        "run_by": "orchestrator, main thread",
        "resource": "PRIDE PXD050234",
        "resource_title": "Proteomic landscapes of Ewing sarcoma unravel immunological "
                          "regulation of tumor progression",
        "resource_public_since": "2025-12-30", "resource_submitted": "2024-02-29",
        "question": "How many INDEPENDENT UNITS does PXD050234 contain, and is its disease "
                    "annotation usable? NOT a protein measurement.",
        "declared_before_run": {
            "estimator": "counting distinct values of declared and regex-derived keys",
            "run_to_sample": "strip _CV<d>_<d>[_<d>]ng.raw -- a string operation, not a claim "
                             "about submitter intent",
            "sample_to_donor": "first Ews<digits> group -- AN INFERENCE, [VERIFY]; the SDRF has "
                               "no patient/donor/subject column",
            "units_factor_bar": UNITS_FACTOR_BAR,
        },
        "input": {"file": "data/PXD050234_community_annotated.sdrf.tsv", "sha256": digest,
                  "bytes": len(raw), "head_content_length": EXPECTED_BYTES,
                  "url": "https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/12/PXD050234/"
                         "PXD050234_community_annotated.sdrf.tsv",
                  "accessed": "2027-01-02"},
        "not_downloaded": SEARCH_OUTPUT,
        "K-65-G0": {"bytes_ok": bytes_ok, "column_ok": col_ok, "pass": True},
        "K-65-A1": {"runs": n_runs, "collapsed_samples": n_samples,
                    "donor_prefixes_inferred": n_donors,
                    "factor_runs_per_sample": f_run_sample,
                    "factor_runs_per_donor": f_run_donor,
                    "runs_per_sample_distribution": {str(k): v for k, v in per_sample.items()},
                    "samples_per_donor_distribution":
                        {str(k): v for k, v in Counter(samples_per_donor.values()).items()},
                    "fires": a1},
        "K-65-B1": {"disease_values": dict(dis), "usable_runs": usable,
                    "fraction_usable": frac_usable, "fires": b1},
        "K-65-C1": {"technical_replicate": dict(tech), "biological_replicate": dict(bio),
                    "samples_with_multiple_runs": multi, "fires": c1},
        "unplanned_not_scored": {"organism_part": dict(op), "cell_type": dict(ct)},
        "scope": "PROVENANCE, not a biological claim in any vector (golden rule 8). EWING cohort, "
                 "so anything derived from it is an Ewing/P1 proxy and NEVER a CIC-branch number "
                 "(ADR-0029). NO protein abundance is read anywhere in this sim.",
    }
    (HERE / "sim65_verdict.json").write_text(json.dumps(verdict, indent=2))
    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
    log("Wrote sim65_verdict.json, run_log.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
