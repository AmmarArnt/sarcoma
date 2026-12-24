# Sim 24 — data manifest

**Access date: 2026-12-24** (night 8). Research simulation only — not medical advice, not a testing or
treatment recommendation, and **not an assessment of any individual's supplement use** (`SCOPE.md`).

## Sources

| Source | Accession / version | What was taken | Access |
|---|---|---|---|
| **GEO GSE277083** | series supplementary processed files | `counts_matrix_primary.txt.gz` (22,639 genes × 6,228 cells), `cell_metadata_primary.txt.gz`, `counts_matrix_blood.txt.gz`, `cell_metadata_blood.txt.gz` (7,139 cells) | downloaded 2026-12-24 over HTTPS from `ftp.ncbi.nlm.nih.gov`; **whole files downloaded, sha256 below** |

**Series:** *Single cell RNA sequencing of Ewing sarcoma tumors demonstrate transcriptional heterogeneity
and clonal evolution.* 7 primary Ewing sarcoma tumours with matched peripheral blood (8 blood samples).
Author-provided annotations used: `Sample`, `Broad.Cell.Type`, `Cell.Type`, `Sub.Cell.Type`,
`SCEVAN_class`.

**This series had never been used in this repository.** It was located by the ADR-0026 source sweep run
at the start of night 8 against the stall `L-NAD-cd38` carried from night 7 (*"not searched: any
single-cell or spatial round-cell sarcoma dataset"*). The sweep's full query record is in
`handoff/source-sweep-2026-12-24.md`.

### sha256 — computed in this session, on the bytes this run actually read

| File | sha256 |
|---|---|
| `GSE277083_counts_matrix_primary.txt.gz` | `5b53344ea485047398ce723aa8cea40015697cf627d711cc137485b0df2697ae` |
| `GSE277083_cell_metadata_primary.txt.gz` | `f01f4d983ad4a68aa85b3ab266b3b7cb13cf64f893bfa538343b6b4a5bad541b` |
| `GSE277083_counts_matrix_blood.txt.gz` | `2a71ed5465e2e8594fd0d69e6ec70346a0a8248d545fec021fb93d9d131981e0` |
| `GSE277083_cell_metadata_blood.txt.gz` | `fc866534426ee2e187e4c2a2b1312f0076a0941fb2545bc832065a0113bc70f8`¹ |

¹ Recorded as read; `data/` is gitignored, so the files are not in the repository — re-download from the
URLs above to reproduce.

**URLs (exact objects read):**
`https://ftp.ncbi.nlm.nih.gov/geo/series/GSE277nnn/GSE277083/suppl/GSE277083_{counts_matrix,cell_metadata}_{primary,blood}.txt.gz`

## Method notes that bear on interpretation

- **Normalisation:** CP10K + log1p **per cell, using full-transcriptome depth** (the library total is
  accumulated while streaming, not from the 67-gene panel), so the panel subsetting does not distort
  depth normalisation.
- **Statistics are per patient, not per cell.** Every paired test aggregates to a per-sample detection
  fraction first. Cells within a patient are not independent and a per-cell test would inflate n by
  roughly 1,000×. The price is n = 4–7 and weak power, which is stated in `RESULTS.md` §7 rather than
  hidden behind the p-values.
- **Failing loudly, by design (the night-7 NaN-in-a-control lesson).** The script asserts that every
  label string it relies on exists in the metadata, that every control gene exists in the matrix, and
  that ≥90% of metadata cells match the matrix; any failure exits rather than yielding a silently empty
  subset. One panel gene (`RAET1E`) is absent from the matrix and is reported as **ABSENT**, never as
  zero-expressed.
- **K-24-B1 was evaluated twice** — as pre-registered (three compartments) and corrected (all seven).
  Both are in `sim24_verdict.json`. See `RESULTS.md` §3.
- **Dissociation-protocol confound, named:** `GSE200529` exists to document that dissociation protocol
  biases the transcriptome of single-cell sarcoma data. Every compartment fraction here inherits that
  confound.

## Grounding

`python scripts/openmed_ner.py --team v4-lead --text-file entities.txt --format tsv > grounding.tsv`
— exit 0, **71 of 71 entities recognised**, 68 distinct spans.

## Outputs

`partB_nad_axis_by_compartment.csv` · `partB_cd38_paired_by_sample.csv` ·
`partB_ectoenzymes_all_compartments.csv` · `partC_blood_vs_tumour_T.csv` ·
`partD_cytotoxic_per_sample.csv` · `partE_classI_by_sample.csv` · `sim24_verdict.json` · `run_log.txt`
