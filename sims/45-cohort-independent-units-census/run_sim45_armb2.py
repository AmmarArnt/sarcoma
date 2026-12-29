#!/usr/bin/env python3
"""
Sim 45 ARM B2 — the cached-resource inventory, WIDENED, because Arm B as written did not
discharge the remedy it claimed to.
=========================================================================================
Night 18, 2026-12-29.  Written AFTER Arm B ran and BEFORE this run.  The reason it exists is a
defect in Arm B, and the defect is recorded rather than quietly fixed (ADR-0025 §1).

THE DEFECT IN ARM B
-------------------
Arm B globbed `*/data/*series_matrix.txt.gz` and found THREE files (two of them the same
GSE60740 bytes under two sim directories, identical sha256).  On that basis `K-45-B1` did not
fire and the handoff's remedy -- "enumerate the sample titles of every cached series under
`sims/*/data/`" -- would have been reported as discharged.

It is not discharged.  A `find` over the cache afterwards shows **277 cached files**, of which
**36 are GEO-derived under roughly 20 accessions** -- `*family.soft.gz` (which carry
`!Sample_title` exactly as a series matrix does), processed count matrices whose COLUMN HEADERS
are the sample names, `*_samples.json`, `*_filelist.txt` and cell-metadata files.  Arm B covered
**2 of ~20 accessions**.  A narrow glob reporting a clean result on a wide question is the same
defect class as quoting a number without its assay: the claim's scope was never its evidence's
scope.

Worked proof that the gap is real and not hypothetical: `GSE202852_processed_data.tsv.gz` carries
**51 columns named `NT-8h-siCT-exp166`, `NT-8h-siNLRC5-exp166`, `IFN-24h-siNLRC5-exp175` ...** --
an siRNA perturbation design, in a file Arm B's glob could not see.

WHAT ARM B2 DOES
----------------
Enumerate sample identity from EVERY cached GEO-derived file, by the mechanism each format
actually carries it in:
  * `*family.soft.gz`            -> `!Sample_title`, `!Sample_geo_accession`, `!Sample_source_name_ch1`
  * `*series_matrix.txt.gz`      -> the same headers (re-covered, for completeness)
  * `*.tsv.gz` / `*.csv.gz` / `*.txt.gz` / `*.tsv` / `*.csv` / `*.txt` matrices -> FIRST-LINE COLUMN HEADERS
  * `*_samples.json`, `*_filelist.txt`, `*metadata*`  -> read as text, first 200 lines
Then scan every recovered label against the same two vocabularies Arm B used.

FREE CHOICES (ADR-0030).  No statistic; this is a census.  Declared choices:
  1. "GEO-derived" = filename begins `GSE` OR `GPL`.  Non-GEO caches (DepMap matrices, NCI-60
     workbooks, HPA zips, GDSC CSVs, LINCS per-signature TSVs, verdict JSONs) are listed by name
     and count but NOT title-enumerated, because they have no sample-title concept -- stated as a
     bounded scope, never as an absence.
  2. Column-header reading is capped at the first 400 fields per file, and files are read with
     `errors="replace"`.  A binary (`.tar`, `.zip`, `.xls`, `.xlsx`) is NAMED AND SKIPPED, not
     guessed at -- archives would need extraction, and extraction of untrusted archives is out of
     scope for a census.
  3. The vocabularies are Arm B's, verbatim and unchanged, so B and B2 are comparable.

`K-45-B2`, DECLARED BEFORE THIS RUN, WITH BOTH OUTCOMES:
  (a) FIRES if any cached GEO resource carries a CIC / DUX4 / round-cell entity, or a
      perturbation arm, that is NOT already named in some `RESULTS.md` in this repository.
      Outcome: a SECOND instance of `L-METHOD-CACHED-RESOURCE-BLINDSPOT`, and the inventory
      becomes a standing artifact that every future night checks before searching for a new
      resource.
  (b) DOES NOT FIRE if every such arm is already named.  Outcome: GSE60740/`IB120` was a single
      incident; the remedy is discharged AT THE WIDENED SCOPE, and the inventory is published as
      the record that it was checked.
  THE BOUND, declared so non-firing is not read as a clean bill of health (ADR-0026): this arm
  can demonstrate PRESENCE; its non-firing is bounded by the vocabulary and by choice 2 above.
  The claim on a non-fire is "not found by this vocabulary across the GEO-derived cache,
  archives not extracted", NEVER "nothing is there".

NOT medical advice, not a diagnosis, not about any individual (SCOPE.md).
"""

import gzip
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIMS = HERE.parent
REPO = SIMS.parent

PERTURB_VOCAB = re.compile(
    r"\b(sh[- ]?rna|shrna|si[- ]?rna|sirna|knock[- ]?down|\bkd\b|knock[- ]?out|\bko\b|"
    r"over[- ]?express|dox|inducible|empty vector|vector|scramble|non[- ]?target|control)\b",
    re.I,
)
ENTITY_VOCAB = re.compile(r"(CIC|DUX4|round[- ]?cell|ewing|EWSR1|BCOR|NFATc2|IB120|IB-120)", re.I)

BINARY_SUFFIXES = {".tar", ".zip", ".xls", ".xlsx", ".html", ".bw", ".bigwig"}
TEXTISH = {".txt", ".tsv", ".csv", ".json", ".soft", ".gz"}


def open_text(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", errors="replace")
    return path.open("rt", errors="replace")


def labels_from(path: Path) -> tuple[list[str], str]:
    """Return (labels, how) for one cached file."""
    name = path.name
    real_suffixes = [s.lower() for s in path.suffixes]
    if any(s in BINARY_SUFFIXES for s in real_suffixes if s != ".gz"):
        return [], "SKIPPED-BINARY"
    if path.suffix.lower() in BINARY_SUFFIXES:
        return [], "SKIPPED-BINARY"

    labels: list[str] = []
    how = ""
    try:
        if "family.soft" in name or "series_matrix" in name:
            how = "GEO-HEADER"
            with open_text(path) as fh:
                for line in fh:
                    if line.startswith(
                        ("!Sample_title", "!Sample_source_name_ch1", "^SAMPLE", "!Sample_characteristics")
                    ):
                        parts = line.rstrip("\n").split("\t")[1:] or line.rstrip("\n").split("=")[1:]
                        labels.extend(p.strip().strip('"') for p in parts if p.strip())
                    if line.startswith("!series_matrix_table_begin"):
                        break
        elif name.endswith((".tsv.gz", ".csv.gz", ".txt.gz", ".tsv", ".csv", ".txt")):
            how = "COLUMN-HEADERS"
            with open_text(path) as fh:
                first = fh.readline().rstrip("\n")
            sep = "\t" if "\t" in first else ","
            labels = [c.strip().strip('"') for c in first.split(sep)][:400]
        elif name.endswith(".json"):
            how = "JSON-TEXT"
            with open_text(path) as fh:
                blob = fh.read(200_000)
            labels = re.findall(r'"([^"]{3,120})"', blob)[:400]
    except Exception as exc:  # a failed read is REPORTED, never silently empty
        return [], f"READ-FAILED: {type(exc).__name__}"
    return labels, how or "UNHANDLED"


def main() -> int:
    all_files = sorted(p for p in SIMS.glob("*/data/**/*") if p.is_file())
    geo = [p for p in all_files if p.name.startswith(("GSE", "GPL"))]
    nongeo = [p for p in all_files if not p.name.startswith(("GSE", "GPL"))]

    print("=" * 78)
    print("Sim 45 ARM B2 — widened cached-resource inventory")
    print("=" * 78)
    print(f"cached files under sims/*/data/: {len(all_files)}")
    print(f"  GEO-derived (GSE*/GPL*):       {len(geo)}")
    print(f"  NOT title-enumerated (scope):  {len(nongeo)}  <- declared bound, not an absence")

    accessions: dict[str, dict] = {}
    for path in geo:
        acc = re.match(r"(GSE\d+|GPL\d+)", path.name)
        acc = acc.group(1) if acc else path.name
        labels, how = labels_from(path)
        rec = accessions.setdefault(acc, {"files": [], "labels": set(), "hows": set()})
        rec["files"].append(path.name)
        rec["labels"].update(labels)
        rec["hows"].add(how)

    findings = []
    for acc in sorted(accessions):
        rec = accessions[acc]
        labs = sorted(rec["labels"])
        ent = sorted({l for l in labs if ENTITY_VOCAB.search(l)})
        pert = sorted({l for l in labs if PERTURB_VOCAB.search(l)})
        print(f"\n{acc}  files={rec['files']}  how={sorted(rec['hows'])}  n_labels={len(labs)}")
        if ent:
            print(f"  ENTITY hits ({len(ent)}): {ent[:12]}{' ...' if len(ent) > 12 else ''}")
        if pert:
            print(f"  PERTURB hits ({len(pert)}): {pert[:12]}{' ...' if len(pert) > 12 else ''}")
        if not ent and not pert:
            print(f"  no vocabulary hits; sample of labels: {labs[:8]}")
        findings.append(
            {
                "accession": acc,
                "files": rec["files"],
                "how": sorted(rec["hows"]),
                "n_labels": len(labs),
                "entity_hits": ent,
                "perturbation_hits": pert,
            }
        )

    # Which accessions are mentioned in any RESULTS.md?
    mentioned = {}
    results_text = ""
    for rp in SIMS.glob("*/RESULTS.md"):
        results_text += rp.read_text(errors="replace")
    for acc in accessions:
        mentioned[acc] = acc in results_text

    unmentioned_with_arms = [
        f["accession"]
        for f in findings
        if (f["entity_hits"] or f["perturbation_hits"]) and not mentioned[f["accession"]]
    ]
    print("\n--- accession mentioned in some sims/*/RESULTS.md? ---")
    for acc in sorted(mentioned):
        print(f"  {acc:<12} {'YES' if mentioned[acc] else 'NO'}")
    print(f"\nK-45-B2 {'FIRES' if unmentioned_with_arms else 'DOES NOT FIRE'}")
    if unmentioned_with_arms:
        print(f"  accessions with an arm/entity and NO RESULTS.md mention: {unmentioned_with_arms}")

    (HERE / "sim45_armb2_verdict.json").write_text(
        json.dumps(
            {
                "sim": 45,
                "arm": "B2",
                "date": "2026-12-29",
                "night": 18,
                "n_cached_files": len(all_files),
                "n_geo_files": len(geo),
                "n_not_enumerated": len(nongeo),
                "accessions": findings,
                "mentioned_in_results": mentioned,
                "K-45-B2_fires": bool(unmentioned_with_arms),
                "unmentioned_with_arms": unmentioned_with_arms,
            },
            indent=2,
        )
    )
    print("\nwrote sim45_armb2_verdict.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
