# Sim 45 — data manifest

**Night 18 · 2026-12-29.** Real data only. No value in `RESULTS.md` is simulated, imputed or carried
from memory.

## 1. Sources

| File | Source | Accession / version | Access date | bytes |
|---|---|---|---|---|
| `Model.csv` | DepMap | **24Q4** | **2026-12-20** (Sim 14's session; **not re-downloaded tonight**) | 645,696 |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap | 24Q4 | 2026-12-20 (same) | 506,628,654 |
| `CRISPRGeneEffect.csv` | DepMap | 24Q4 | 2026-12-20 (same) | 428,678,699 |
| `GSE60740_series_matrix.txt.gz` | NCBI GEO | GSE60740 / **GPL17811** | **2026-12-21** (Sim 19's session) | — |
| `GSE34800_series_matrix.txt.gz` | NCBI GEO | GSE34800 | 2026-12-21 (same) | — |
| 38 further GEO-derived cached files under `sims/*/data/` | NCBI GEO | 21 further accessions, listed in `sim45_armb2_verdict.json` | various, **as cached by the sim that fetched them** | — |

All files were read **from the existing cache**; nothing was downloaded tonight. The DepMap files live
under `sims/14-ezh2-slfn11-chromatin-axis/data/` (gitignored), which is the path every prior sim in this
lane uses.

## 2. Checksums — what was recomputed tonight and what was not

| File | sha256 | provenance of this checksum |
|---|---|---|
| `Model.csv` | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` | ⚠ **RECOMPUTED FROM THE BYTES ON DISK IN THIS SESSION** (`run_log.txt`). A **seventh** independent recomputation across seven nights, matching Sims 2, 14, 40, 41, 43 and night 17's |
| `GSE60740_series_matrix.txt.gz` | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` | ⚠ **RECOMPUTED THIS SESSION**, for **both** cached copies independently (`sims/19-*/data/` and `sims/44-*/data/`) — **identical**, confirming a duplicated cache rather than two fetches |
| `GSE34800_series_matrix.txt.gz` | `75df8633692240601358f34e6841934065de3b4ee1d33323bc41133931e98580` | ⚠ **RECOMPUTED THIS SESSION** |
| 38 further GEO-derived files | per `sim45_armb2_verdict.json` is **not** recorded — Arm B2 enumerates labels, it does **not** checksum | **NOT COMPUTED TONIGHT.** Stated rather than omitted |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` | ⚠⚠ **NOT RECOMPUTED TONIGHT — CARRIED FROM `sims/40-*/MANIFEST.md` (recomputed 2026-12-27).** Tonight's run reads **only this file's first column** (`usecols=[0]`), so no whole-file read occurred and no new checksum was earned. **A carried checksum is weaker than a recomputed one and is labelled as such** |
| `CRISPRGeneEffect.csv` | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` | ⚠⚠ **NOT RECOMPUTED TONIGHT — CARRIED FROM `sims/40-*/MANIFEST.md`**, same reason: first column only |

**Never copied from a landing page.** Every recomputed value above came from bytes this session read.
ADR-0027's served-object-fingerprint provision does not apply here: nothing was read by HTTP range
request, every file is whole on local disk, and the two uncomputed checksums are uncomputed **because
the run deliberately read one column of a 500 MB file**, which is stated rather than papered over.

## 3. Assay-coverage enumeration (ADR-0031 — mandatory for any sim defining a cohort)

This table **is** the sim. One row per `OncotreeSubtype` branch; columns are the two assays and their
intersection. `n_rows` / `n_patients` / `n_engineered_rows`, per ADR-0033.

| branch (`Model.csv:OncotreeSubtype`, verbatim) | labelled | in expression matrix | in CRISPR matrix | in **both** |
|---|---|---|---|---|
| **`CIC-DUX4 Sarcoma`** | 3 rows / **2 pt** / 0 eng | 3 rows / **2 pt** / 0 eng | **0 / 0 / 0** | **0 / 0 / 0** |
| **Ewing subtypes** (`OncotreeSubtype` contains "Ewing") | 51 rows / **45 pt** / **4 eng** | 24 rows / **23 pt** / 0 eng | 27 rows / **26 pt** / 0 eng | 17 rows / **17 pt** / 0 eng |

**Multi-row patients, per cell:** CIC-DUX4 labelled + expression → `PT-5JIQX7` (`ACH-002795`,
`ACH-002796`). Ewing labelled → `PT-IAac7b` (5 rows), `PT-wGDMGe` (2), `PT-NX1XUV` (2). Ewing
expression → `PT-NX1XUV` only. Ewing CRISPR → `PT-wGDMGe` only. **No null `PatientID` in any cell.**

## 4. ADR-0032 — the resource that assigned each label, and cross-resource agreement

The branch labels here come from **DepMap 24Q4 `Model.csv`, field `OncotreeSubtype`**. For the
`n ≤ 5` CIC-DUX4 branch, per-line cross-resource status, **carried from Sim 41 and NOT re-fetched
tonight** (no new HTTP call was made, so no new agreement is claimed):

| `ModelID` | RRID | DepMap `OncotreeSubtype` | Cellosaurus | agreement |
|---|---|---|---|---|
| `ACH-000772` | `CVCL_1754` | `CIC-DUX4 Sarcoma` | **Rhabdomyosarcoma** | ⚠ **DISAGREE** — discharged in DepMap's favour by DepMap's own fusion table (`CIC--DUX4`, 9 junction reads / 20 spanning fragments), which is **not independent of DepMap**, so discharged ≠ resolved |
| `ACH-002795` | `CVCL_YL54` | `CIC-DUX4 Sarcoma` | cross-referenced to DepMap and Wikidata **only** | **no second opinion exists** |
| `ACH-002796` | `CVCL_YL55` | `CIC-DUX4 Sarcoma` | cross-referenced to DepMap and Wikidata **only** | **no second opinion exists** |

**`PatientID` itself was NOT cross-checked against any second resource** — ADR-0032 covers disease
labels and it is not established that it does not also apply to patient keys. **Not searched:**
Cellosaurus "originate from same individual" cross-references, Cell Model Passport patient fields
(ADR-0026).

## 5. Free choices, as declared before the run (ADR-0030)

**No statistic is computed — no estimator, no threshold, no detection floor.** This is a set-membership
and groupby census. The choices that exist:

1. Branch membership from `OncotreeSubtype` **verbatim**, no hand-curation (the rule Sims 29/32/34/40/41/43 used).
2. Join key `ModelID` against each matrix's first column (Sim 40's key).
3. Derivative flag = the **provider-supplied `EngineeredModel` field**, never a name pattern.
4. `n_patients` = distinct **non-null** `PatientID`; a null is reported separately and **never collapsed
   into one patient**. (None occurred.)
5. Arm B2: "GEO-derived" = filename begins `GSE` or `GPL`; column headers capped at 400 fields; binaries
   named and skipped; vocabularies identical to Arm B's so the two arms are comparable.

## 6. Scope bound, stated as a bound and not as an absence (ADR-0026)

**236 of the 277 cached files were NOT title-enumerated** — DepMap matrices, NCI-60 workbooks, HPA zips,
GDSC CSVs, LINCS per-signature TSVs and verdict JSONs, which carry no sample-title concept. **Five
archives were named and skipped, not extracted:** `GSE245914_RAW.tar`, `GSE291596_RAW.tar`,
`GSE291134_macs2_peak_files.tar.gz`, `GSE285015_DESeq2.xlsx`, `GSE159377_gene_exp_with_symbol.xls.gz`.
The claim is *"not found by this vocabulary across the GEO-derived cache, archives not extracted"* —
never *"nothing is there"*.

## 7. Reproduction

```
/Users/ammararnautovic/code/sarcoma/.venv/bin/python sims/45-cohort-independent-units-census/run_sim45.py
/Users/ammararnautovic/code/sarcoma/.venv/bin/python sims/45-cohort-independent-units-census/run_sim45_armb2.py
```

Outputs: `run_log.txt`, `run_log_armb2.txt`, `sim45_verdict.json`, `sim45_armb2_verdict.json`.
