#!/usr/bin/env python3
"""
Sim 41 ADDENDUM 3 — THE LABEL CONFLICT'S PRE-STATED DISCHARGE CRITERION, EXECUTED
=================================================================================
Night 16, 2026-12-27.  PRE-REGISTERED: the criterion below was written into the night-16
leads-register row `L-V1-TE441T-LABEL` and into `handoff/HANDOFF.md` §4 **before** this file
was fetched or read.  The only thing inspected beforehand was the file's column header, which
is quoted in `MANIFEST.md`.

WHY THIS EXISTS
---------------
Sim 41's main run and the V1 lane independently found that **DepMap 24Q4 `Model.csv` labels
`ACH-000772` / `TE441T` / RRID `CVCL_1754` as `CIC-DUX4 Sarcoma`, while Cellosaurus labels the
same RRID Rhabdomyosarcoma** -- a conflict on one of the three CIC-DUX4 lines, i.e. one third
of the branch this project computes on, and on the atypical member of that group.  Neither
agent could resolve it from the literature: PubMed returned 0 records under three spellings,
and Europe PMC full text returned 7 papers, none characterising the line as CIC-DUX4.

**The pre-stated discharge criterion was the DepMap fusion-call table**, and it was recorded as
"the cheapest open item in the lane".  It is one lookup, so it is done tonight rather than
deferred.

=============================================================================================
CRITERION, PRE-REGISTERED (quoted from the register row, written before this fetch)
=============================================================================================

K-41-F1  "If [the DepMap fusion-call table] records a CIC::DUX4 fusion call for `ACH-000772`,
         the conflict DISCHARGES IN DEPMAP'S FAVOUR; if it records none, the doubt HARDENS."

         Three outcomes are possible and all three are stated before the run, so none can be
         re-framed afterwards:

         (a) A CIC fusion call is present for ACH-000772  -> DISCHARGES IN DEPMAP'S FAVOUR.
             DepMap's label has a molecular basis in DepMap's own data.  Cellosaurus's
             Rhabdomyosarcoma label is then the legacy annotation.  ADR-0032's worked example
             gets an ending, and the n = 3 branch is sound.

         (b) No CIC fusion call is present for ACH-000772, AND the table DOES record CIC fusion
             calls for other lines  -> THE DOUBT HARDENS.  The table can detect what it is being
             asked about and does not detect it here.

         (c) No CIC fusion call is present for ACH-000772 AND the table records none for any
             line  -> NOT EVALUABLE.  The absence is a property of the table or of the fusion
             caller's filters, not of the cell line.  This is the ADEQUACY case and it is
             evaluated FIRST.

ADEQUACY GATE, EVALUATED FIRST (K-41-F0)
  The table must contain (1) ACH-000772 at all -- if the model is absent, nothing can be
  concluded about it; and (2) at least one CIC::DUX4 or CIC::* fusion call somewhere in the
  file, so the caller demonstrably emits calls of the class being asked about.  FAILS -> the
  whole addendum is NOT EVALUABLE and outcome (c) is reported.

  **⚠ A known bound on the adequacy gate, declared now rather than discovered later:** the
  CIC::DUX4 junction is documented to defeat short-read fusion callers (PMID 24950227, carried
  in `CASE-BASELINE.md` §2).  So a NEGATIVE here is weaker evidence than a negative would
  normally be, and outcome (b) must be written with that bound attached.  **Outcome (a) is not
  weakened by it** -- a positive call is a positive call.

DECLARED FREE CHOICES (ADR-0030)
  * Matching: exact string match on `ModelID` == "ACH-000772".  No fuzzy matching.
  * Gene-name matching: a call counts as CIC-involving if "CIC" appears as a WHOLE token in
    `FusionName`, `LeftGene` or `RightGene` -- split on "-", "--", "(" and whitespace -- so
    that CICP*, CIC-pseudogenes and substring hits like "GCICA" do NOT count.  Declared because
    a naive substring match on "CIC" would match dozens of unrelated symbols.
  * No threshold is applied to JunctionReadCount, SpanningFragCount or FFPM: the file is the
    FILTERED call set, so DepMap's own filters are the threshold, and imposing a second one
    would be an undeclared free choice. Every matching row is printed in full.
  * No statistic, no estimator, no p-value is computed anywhere in this addendum.  It is a
    lookup.

NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
FUSION = HERE / "data" / "OmicsFusionFiltered.csv"
TARGET = "ACH-000772"
CIC_LINES = {"ACH-000772": "TE441T", "ACH-002795": "NCCCDS1X1C1", "ACH-002796": "NCCCDS1X3C1"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def has_cic_token(*fields: object) -> bool:
    for f in fields:
        for tok in re.split(r"[-\s(){}\[\],;:/]+", str(f)):
            if tok == "CIC":
                return True
    return False


def log(m: str = "") -> None:
    print(m, flush=True)


def main() -> int:
    if not FUSION.exists():
        log("FATAL: fusion table missing. Reported as a failure, not worked around.")
        return 2

    out: dict = {
        "sim": 41, "addendum": "label-conflict discharge criterion, executed",
        "pre_registered": True, "post_hoc": False, "night": 16, "date": "2026-12-27",
        "criterion_quoted_from_register": (
            "If the DepMap fusion-call table records a CIC::DUX4 fusion call for ACH-000772, the "
            "conflict discharges in DepMap's favour; if it records none, the doubt hardens."
        ),
        "declared_choices": {
            "model_match": 'exact string match on ModelID == "ACH-000772"',
            "gene_match": 'CIC as a WHOLE TOKEN in FusionName/LeftGene/RightGene, so CICP* and '
                          'substring hits do not count',
            "read_thresholds": "none applied - this is the FILTERED call set, so DepMap's own "
                               "filters are the threshold; a second one would be undeclared",
            "statistics": "none - this is a lookup",
        },
        "declared_bound": (
            "the CIC::DUX4 junction is documented to defeat short-read fusion callers "
            "(PMID 24950227), so a NEGATIVE here is weaker than a negative would normally be; "
            "a POSITIVE is not weakened by it"
        ),
        "criteria": {}, "provenance": {},
    }

    log("=" * 78)
    log("Sim 41 ADDENDUM 3 - the label conflict's PRE-STATED discharge criterion, executed")
    log("=" * 78)
    digest = sha256(FUSION)
    out["provenance"]["OmicsFusionFiltered.csv"] = {
        "url": "https://ndownloader.figshare.com/files/51065693",
        "figshare_article": 27993248, "release": "DepMap 24Q4 Public",
        "bytes": FUSION.stat().st_size, "sha256_this_session": digest,
        "access_date": "2026-12-27",
        "note": "whole file downloaded this session; checksum from the bytes received, NOT "
                "copied from a landing page (ADR-0027)",
    }
    log(f"  OmicsFusionFiltered.csv  {FUSION.stat().st_size:,} B")
    log(f"  sha256 (this session)    {digest}")
    log()

    fus = pd.read_csv(FUSION, low_memory=False)
    log(f"Rows: {len(fus):,}   distinct ModelIDs: {fus['ModelID'].nunique():,}")

    # ------------------------------------------------- K-41-F0 adequacy gate, EVALUATED FIRST
    target_present = bool((fus["ModelID"] == TARGET).any())
    cic_mask = fus.apply(
        lambda r: has_cic_token(r["FusionName"], r["LeftGene"], r["RightGene"]), axis=1)
    cic_rows = fus[cic_mask]
    cic_models = sorted(cic_rows["ModelID"].unique().tolist())
    f0_pass = bool(target_present and len(cic_rows) > 0)

    log(f"ACH-000772 present in the fusion table at all: {target_present} "
        f"({int((fus['ModelID'] == TARGET).sum())} call rows)")
    log(f"CIC-involving calls anywhere in the file (CIC as a whole token): {len(cic_rows)} rows "
        f"across {len(cic_models)} models")
    out["criteria"]["K-41-F0"] = {
        "description": "adequacy gate, evaluated first",
        "target_model_present": target_present,
        "target_call_rows": int((fus["ModelID"] == TARGET).sum()),
        "cic_calls_in_file": int(len(cic_rows)),
        "cic_models_in_file": cic_models,
        "pass": f0_pass,
    }
    log(f"K-41-F0 adequacy gate: {'PASS' if f0_pass else 'FAIL -> outcome (c), NOT EVALUABLE'}")
    log()

    if len(cic_rows):
        log("Every CIC-involving call in the file, printed in full (no threshold applied):")
        for r in cic_rows.itertuples():
            nm = CIC_LINES.get(r.ModelID, "")
            log(f"  {r.ModelID}{(' [' + nm + ']') if nm else '':14s} {str(r.FusionName):28s} "
                f"JR={r.JunctionReadCount:>5} SF={r.SpanningFragCount:>5} FFPM={r.FFPM:.4f} "
                f"splice={r.SpliceType}")
        log()

    # ------------------------------------------------------------------- the three CIC lines
    log("The three DepMap-labelled CIC-DUX4 lines, each checked individually (ADR-0029):")
    per_line = {}
    for mid, name in CIC_LINES.items():
        rows = fus[fus["ModelID"] == mid]
        cic_here = rows[rows.apply(
            lambda r: has_cic_token(r["FusionName"], r["LeftGene"], r["RightGene"]), axis=1)]
        per_line[name] = {
            "model_id": mid,
            "in_fusion_table": bool(len(rows) > 0),
            "total_calls": int(len(rows)),
            "cic_involving_calls": [str(x) for x in cic_here["FusionName"].tolist()],
        }
        log(f"  {name:14s} {mid}  in table: {bool(len(rows) > 0)}  total calls: {len(rows):>4}  "
            f"CIC-involving: {per_line[name]['cic_involving_calls'] or 'NONE'}")
    out["per_cic_line"] = per_line
    log()

    # ------------------------------------------------------------------------- K-41-F1
    target_cic = per_line["TE441T"]["cic_involving_calls"]
    if not f0_pass:
        outcome, verdict = "c", "NOT EVALUABLE - the adequacy gate failed"
    elif target_cic:
        outcome, verdict = "a", "DISCHARGES IN DEPMAP'S FAVOUR"
    else:
        outcome, verdict = "b", "THE DOUBT HARDENS"
    out["criteria"]["K-41-F1"] = {
        "description": "the pre-stated discharge criterion",
        "outcome": outcome, "verdict": verdict,
        "target_cic_calls": target_cic,
    }
    log(f"K-41-F1 -> OUTCOME ({outcome}): {verdict}")
    if outcome == "b":
        log("  ⚠ BOUND, DECLARED BEFORE THE RUN: the CIC::DUX4 junction is documented to defeat")
        log("    short-read fusion callers (PMID 24950227), so this negative is WEAKER than a")
        log("    negative would normally be. It hardens the doubt; it does not resolve it.")
        log("  ⚠ AND IT DOES NOT MAKE CELLOSAURUS RIGHT. Neither label is established by this.")
    log()

    out["mandatory_cautions"] = [
        "This is a LOOKUP in one resource's own fusion calls. It cannot establish what the cell "
        "line is; it can only say whether DepMap's label has support in DepMap's own data.",
        "A negative is bounded by PMID 24950227: short-read callers are documented to fail on "
        "CIC::DUX4. The same caller limitation is why the index phenotype's own fusion-negative "
        "report is weak evidence of fusion absence (CASE-BASELINE.md section 2).",
        "Nothing here is a diagnosis, a treatment recommendation, or about any individual "
        "(SCOPE.md).",
    ]
    (HERE / "sim41_fusion_verdict.json").write_text(json.dumps(out, indent=2, default=str) + "\n")
    log("Wrote sim41_fusion_verdict.json")
    log("NOT a treatment recommendation, NOT a diagnosis, NOT about any individual (SCOPE.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
