#!/usr/bin/env python3
"""
Sim 45 — ADR-0033 COMPLETION: how many INDEPENDENT UNITS does each cohort actually have,
per branch AND per assay?
=========================================================================================
Night 18, 2026-12-29.  PRE-REGISTERED (this docstring is written before the run; the kill
criterion and both of its outcomes are declared below).

WHY THIS RUN EXISTS
-------------------
ADR-0033 (adopted night 17) says a cohort claim names its INDEPENDENT UNITS, not just its rows:
report `n_lines` AND `n_patients`, flag ENGINEERED DERIVATIVES, and where the two differ, the
smaller is the n the claim rests on.  Night 17 established two instances from `Model.csv`:

  * the CIC-DUX4 branch is 3 lines but 2 PATIENTS (`ACH-002795` / `ACH-002796` share
    `PatientID` `PT-5JIQX7`);
  * of the 51 lines DepMap labels an Ewing subtype there are 45 patients, and `PT-IAac7b`
    contributes FIVE rows -- `A673` plus four engineered isogenic derivatives of it.

and then recorded, explicitly and as a named gap rather than an implication:

    "NOT COMPUTED, named rather than implied: whether those multi-line patients sit inside the
     24-line expression or 27-line CRISPR cohorts.  Neither matrix was re-downloaded.  It is NOT
     established that those cohorts are free of the problem, nor that they contain it."

The night-17 handoff names the remedy as night 18's priority 3: "re-run Sim 40's cohort-identity
addendum with a `PatientID` join and an engineered-derivative flag, and publish `n_lines` /
`n_patients` / `n_derivative_rows` per cohort per assay."  That is Arm A.

It is not bookkeeping.  `L-V34-HLAB` is one of only TWO `OWNER-READY` rows in the entire register,
and its first night rests on `A673` -- which is one of the five rows under `PT-IAac7b`.  Until this
runs, nobody can say whether the cohort that row was computed against contains one A673 or five.

ARM A -- THE CENSUS (pre-registered)
------------------------------------
For each driver branch (CIC-DUX4, Ewing) x each assay-coverage class (LABELLED, EXPRESSION,
CRISPR, BOTH), report `n_rows`, `n_patients`, `n_engineered_rows`, and the identity of every
`PatientID` contributing more than one row to that cell.

KILL CRITERION `K-45-A1`, DECLARED BEFORE THE RUN, WITH BOTH OUTCOMES:
  (a) FIRES if EITHER the expression cohort OR the CRISPR cohort contains more than one row under
      a single `PatientID`.  Outcome if it fires: night 17's "NOT COMPUTED" resolves to CONTAINS
      THE PROBLEM; every cross-assay n in this repository that was computed against those cohorts
      is a row count and not a patient count, and `L-V34-HLAB`'s A673 provenance note must name how
      many of the five rows are in the cohort it was computed against.
  (b) DOES NOT FIRE if both cohorts are one-row-per-patient.  Outcome: night 17's "NOT COMPUTED"
      resolves to FREE OF THE PROBLEM, the matrices themselves deduplicate, and ADR-0033's practical
      reach is narrower than the label table suggests -- it would bind label-table claims but not
      assay-matrix claims.
  EITHER outcome is a result.  This arm cannot come back empty, which is exactly why it is cheap.

FREE CHOICES (ADR-0030).  No statistic is computed, so there is NO estimator, NO threshold and NO
detection floor -- this is a set-membership and groupby census and its only failure mode is a wrong
join key.  The choices that do exist are declared:
  1. Branch membership is `Model.csv:OncotreeSubtype` VERBATIM, no hand-curation -- the same rule
     Sims 29/32/34/40/41/43 used.  CIC branch = `OncotreeSubtype == "CIC-DUX4 Sarcoma"`.  Ewing
     branch = `OncotreeSubtype` contains "Ewing" (case-insensitive), which is the 51-line superset
     night 17 used, NOT the 24/27 assay-restricted cohorts -- those are derived here, not assumed.
  2. Join key is `ModelID` against the first column of each matrix (Sim 40's key).
  3. The derivative flag is `Model.csv:EngineeredModel` -- a PROVIDER-SUPPLIED field, not a name
     pattern.  Name patterns are reported alongside it for comparison but are never the flag.
     This is a deliberate improvement on night 17, which identified the A673 derivatives by name.
  4. `n_patients` counts DISTINCT non-null `PatientID`.  Any null `PatientID` is reported
     separately and NEVER silently collapsed into one patient -- a null is unknown provenance, not
     a shared one.

ARM B -- THE CACHED-RESOURCE INVENTORY (pre-registered, and the cheapest audit available)
-----------------------------------------------------------------------------------------
Night 17 found `IB120`, a FOURTH CIC-DUX4 cell line with a CIC-DUX4 shRNA knockdown arm, sitting
in GSE60740 -- a file cached in this repository since 2026-12-21 and read by Sims 19, 29 and 32 for
other genes.  Nobody had read the sample titles.  Logged as `L-METHOD-CACHED-RESOURCE-BLINDSPOT`
(1.00).  The handoff names the remedy: "enumerate the sample titles of every cached series under
`sims/*/data/`.  This is the single cheapest audit available and it already found one fourth cell
line nobody knew was there."

So: enumerate every GEO series matrix cached under `sims/*/data/`, print its `!Sample_title` and
`!Sample_source_name_ch1` lines, and flag any sample title matching a perturbation vocabulary
(shRNA / siRNA / knockdown / KD / knockout / KO / overexpress / dox / inducible / vector / control)
or a CIC / DUX4 / round-cell vocabulary.

`K-45-B1`, DECLARED BEFORE THE RUN, WITH BOTH OUTCOMES:
  (a) FIRES if any cached series contains a perturbation arm or a round-cell entity that no
      `RESULTS.md` in this repository mentions.  Outcome: a second instance of the blindspot, and
      the inventory becomes a standing artifact.
  (b) DOES NOT FIRE if GSE60740 was the only such case.  Outcome: the blindspot was a single
      incident, the inventory is published anyway as the record that it was checked, and the
      remedy is discharged rather than left open for a third night.
  NOTE THE ASYMMETRY, declared so it is not read as a clean bill of health: this arm can
  demonstrate PRESENCE but its non-firing is bounded by the vocabulary -- a resource whose titles
  use none of these words would not be caught.  "Not found by this vocabulary" is the claim;
  "nothing is there" is NOT (ADR-0026).

WHAT THIS RUN IS NOT
--------------------
It challenges no result, requires no re-weighting, and retrofits no artifact (ADR-0033's own
terms).  It is PROVENANCE.  It produces no evidence tier, no therapeutic claim and no ranking.
NOT medical advice, not a diagnosis, not about any individual (SCOPE.md).
"""

import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
SIMS = HERE.parent
DATA = SIMS / "14-ezh2-slfn11-chromatin-axis" / "data"

PERTURB_VOCAB = re.compile(
    r"\b(sh[- ]?rna|shrna|si[- ]?rna|sirna|knock[- ]?down|\bkd\b|knock[- ]?out|\bko\b|"
    r"over[- ]?express|dox|inducible|empty vector|vector|scramble|non[- ]?target|control)\b",
    re.I,
)
ENTITY_VOCAB = re.compile(r"(CIC|DUX4|round[- ]?cell|ewing|EWSR1|BCOR|NFATc2|IB120|IB-120)", re.I)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def arm_a() -> dict:
    model = pd.read_csv(DATA / "Model.csv", low_memory=False)

    crispr_first = pd.read_csv(DATA / "CRISPRGeneEffect.csv", nrows=0).columns[0]
    crispr_ids = set(
        pd.read_csv(DATA / "CRISPRGeneEffect.csv", usecols=[crispr_first])[crispr_first]
    )
    expr_ids = set(
        pd.read_csv(DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv", usecols=[0]).iloc[:, 0]
    )

    sub = model["OncotreeSubtype"].fillna("")
    branches = {
        "CIC-DUX4": model[sub == "CIC-DUX4 Sarcoma"],
        "Ewing": model[sub.str.contains("Ewing", case=False, na=False)],
    }

    out = {}
    for bname, bdf in branches.items():
        cells = {
            "LABELLED": bdf,
            "EXPRESSION": bdf[bdf["ModelID"].isin(expr_ids)],
            "CRISPR": bdf[bdf["ModelID"].isin(crispr_ids)],
            "BOTH": bdf[bdf["ModelID"].isin(expr_ids) & bdf["ModelID"].isin(crispr_ids)],
        }
        bout = {}
        for cname, cdf in cells.items():
            pid = cdf["PatientID"]
            n_null = int(pid.isna().sum())
            counts = pid.dropna().value_counts()
            multi = {
                str(p): sorted(cdf.loc[cdf["PatientID"] == p, "ModelID"].tolist())
                for p in counts[counts > 1].index
            }
            eng = cdf["EngineeredModel"].fillna("")
            eng_rows = sorted(cdf.loc[eng.astype(str).str.strip() != "", "ModelID"].tolist())
            bout[cname] = {
                "n_rows": int(len(cdf)),
                "n_patients": int(counts.shape[0]),
                "n_null_patientid": n_null,
                "n_engineered_rows": int(len(eng_rows)),
                "engineered_rows": eng_rows,
                "multi_row_patients": multi,
            }
        out[bname] = bout

    # A673 specifically: L-V34-HLAB's first night rests on it.
    a673 = model[model["StrippedCellLineName"].fillna("").str.upper() == "A673"]
    a673_pid = a673["PatientID"].dropna().unique().tolist()
    sibs = model[model["PatientID"].isin(a673_pid)] if a673_pid else model.iloc[0:0]
    out["_A673"] = {
        "a673_modelids": sorted(a673["ModelID"].tolist()),
        "patient_ids": [str(p) for p in a673_pid],
        "sibling_rows": [
            {
                "ModelID": r.ModelID,
                "CellLineName": r.CellLineName,
                "EngineeredModel": (
                    None if pd.isna(r.EngineeredModel) else str(r.EngineeredModel)
                ),
                "EngineeredModelDetails": (
                    None if pd.isna(r.EngineeredModelDetails) else str(r.EngineeredModelDetails)
                ),
                "in_expression": r.ModelID in expr_ids,
                "in_crispr": r.ModelID in crispr_ids,
            }
            for r in sibs.itertuples()
        ],
    }
    out["_checksums"] = {
        "Model.csv": sha256(DATA / "Model.csv"),
    }
    return out


def arm_b() -> dict:
    series = sorted(SIMS.glob("*/data/*series_matrix.txt.gz"))
    inv = []
    for path in series:
        rec = {
            "path": str(path.relative_to(SIMS.parent)),
            "sha256": sha256(path),
            "titles": [],
            "source_names": [],
            "perturbation_hits": [],
            "entity_hits": [],
        }
        with gzip.open(path, "rt", errors="replace") as fh:
            for line in fh:
                if line.startswith("!Sample_title"):
                    rec["titles"] = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
                elif line.startswith("!Sample_source_name_ch1"):
                    rec["source_names"] = [
                        t.strip('"') for t in line.rstrip("\n").split("\t")[1:]
                    ]
                elif line.startswith("!series_matrix_table_begin"):
                    break
        for t in rec["titles"] + rec["source_names"]:
            if PERTURB_VOCAB.search(t):
                rec["perturbation_hits"].append(t)
            if ENTITY_VOCAB.search(t):
                rec["entity_hits"].append(t)
        rec["perturbation_hits"] = sorted(set(rec["perturbation_hits"]))
        rec["entity_hits"] = sorted(set(rec["entity_hits"]))
        inv.append(rec)
    return {"n_series": len(inv), "series": inv}


def main() -> int:
    print("=" * 78)
    print("Sim 45 — ADR-0033 completion: independent units per cohort per assay")
    print("=" * 78)

    a = arm_a()
    for bname in ("CIC-DUX4", "Ewing"):
        print(f"\n--- BRANCH: {bname} (DepMap 24Q4 Model.csv OncotreeSubtype, verbatim) ---")
        print(f"{'cell':<12} {'n_rows':>7} {'n_patients':>11} {'n_eng':>6} {'n_nullPID':>10}")
        for cname in ("LABELLED", "EXPRESSION", "CRISPR", "BOTH"):
            c = a[bname][cname]
            print(
                f"{cname:<12} {c['n_rows']:>7} {c['n_patients']:>11} "
                f"{c['n_engineered_rows']:>6} {c['n_null_patientid']:>10}"
            )
        for cname in ("LABELLED", "EXPRESSION", "CRISPR", "BOTH"):
            c = a[bname][cname]
            if c["multi_row_patients"]:
                print(f"  {cname} multi-row patients: {c['multi_row_patients']}")
            if c["engineered_rows"]:
                print(f"  {cname} EngineeredModel rows: {c['engineered_rows']}")

    print("\n--- A673 and its PatientID siblings (L-V34-HLAB provenance) ---")
    print(json.dumps(a["_A673"], indent=2))

    fired_a = any(
        a[b][c]["multi_row_patients"]
        for b in ("CIC-DUX4", "Ewing")
        for c in ("EXPRESSION", "CRISPR")
    )
    print(f"\nK-45-A1 {'FIRES' if fired_a else 'DOES NOT FIRE'}")

    print("\n" + "=" * 78)
    print("Sim 45 Arm B — cached GEO series inventory")
    print("=" * 78)
    b = arm_b()
    print(f"cached series matrices found: {b['n_series']}")
    for rec in b["series"]:
        print(f"\n{rec['path']}")
        print(f"  sha256 {rec['sha256']}")
        print(f"  n_samples(title) {len(rec['titles'])}")
        print(f"  titles: {rec['titles']}")
        if rec["source_names"]:
            print(f"  source_names: {sorted(set(rec['source_names']))}")
        print(f"  PERTURBATION vocab hits: {rec['perturbation_hits']}")
        print(f"  ENTITY vocab hits: {rec['entity_hits']}")

    verdict = {
        "sim": 45,
        "date": "2026-12-29",
        "night": 18,
        "pre_registered": True,
        "arm_a": a,
        "arm_b": b,
        "K-45-A1_fires": bool(fired_a),
    }
    (HERE / "sim45_verdict.json").write_text(json.dumps(verdict, indent=2, default=str))
    print("\nwrote sim45_verdict.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
