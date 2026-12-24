# Sim 27 — data manifest

**Access date: 2026-12-24** (night 9). All inputs are **re-used from earlier sims' caches** — nothing new
was downloaded for this sim, so the checksums below are of the exact bytes those sims received and are
reproduced here as an independent provenance cross-check (the Sim 14 / Sim 24 manifests carry the
originals).

`sims/*/data/` is gitignored; the files are not committed.

## DepMap 24Q4 Public — from `sims/14-ezh2-slfn11-chromatin-axis/data/`

Source: DepMap Public 24Q4, figshare API (originally retrieved 2026-12-20 by Sim 14).

| File | sha256 | Used for |
|---|---|---|
| `Model.csv` | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` | `OncotreeSubtype` / `OncotreeLineage` cohort definition |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` | Parts B, G2, H1 — expression, log2(TPM+1) |
| `CRISPRGeneEffect.csv` | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` | Part C — Chronos gene effect |

Cohorts as resolved this run: **1,673 lines with expression** · **27 round-cell** (24 Ewing Sarcoma +
3 CIC-DUX4 Sarcoma) · **104 other bone/soft-tissue sarcoma** · **1,542 non-sarcoma** ·
**1,178 lines with CRISPR gene effect**.
`Model.csv` and `CRISPRGeneEffect.csv` sha256 reproduce Sim 02's manifest, as Sim 14 recorded.

## GSE277083 — from `sims/24-roundcell-singlecell-cd38/data/`

Source: NCBI GEO, `GSE277083` (originally retrieved 2026-12-24 by Sim 24, same date as this sim).
Primary Ewing sarcoma tumours with matched peripheral blood, single-cell RNA-seq, author-annotated.

| File | sha256 |
|---|---|
| `GSE277083_counts_matrix_primary.txt.gz` | `5b53344ea485047398ce723aa8cea40015697cf627d711cc137485b0df2697ae` |
| `GSE277083_cell_metadata_primary.txt.gz` | `f01f4d983ad4a68aa85b3ab266b3b7cb13cf64f893bfa538343b6b4a5bad541b` |
| `GSE277083_counts_matrix_blood.txt.gz` | `2a71ed5465e2e8594fd0d69e6ec70346a0a8248d545fec021fb93d9d131981e0` |
| `GSE277083_cell_metadata_blood.txt.gz` | `27a460b92f92b8c90e6bbd9b5ba798ccd9d54ac0e9c4ae9d68f81df56bd6cc51` |

As resolved this run: **primary 6,228 cells** (Ewing sarcoma 5,253 · T 488 · Myeloid 224 · Fibroblast 141
· Endothelial 68 · B 34 · Osteoclast 20, `Broad.Cell.Type`) and **blood 7,139 cells** (T 3,843 · Monocyte
2,339 · Platelet 246 · B 204 · Ewing sarcoma 157 · Plasmacytoid dendritic 145 · Dendritic 112 ·
Erythrocyte 93). **4 patients (001, 005, 010, 038) have both tumour and blood**, matching Sim 24.

⚠ **Symbol note, load-bearing:** this matrix carries **`TMEM173`, not `STING1`**, and does **not** carry
`IFNB1` or `MB21D1`. The main run's `K-27-E1` enumerated `STING1` and silently got NaN; the addendum
re-evaluates with `TMEM173` and both evaluations are retained in the verdict JSONs.

## Normalisation and conventions

- Single-cell: **detection fraction** = share of cells in a compartment with ≥ 1 UMI for the gene. The
  main script also computes CP10K-log1p for context; **every criterion above is evaluated on detection
  fraction**, which is dropout-sensitive by construction — see the power disclosures in `RESULTS.md`.
- Expression floor convention `log2(TPM+1) < 1.0`, inherited unchanged from Sims 23 and 25.
- Cell-line cohort labels taken verbatim from `OncotreeSubtype`; no manual reassignment.

## Live retrieval performed in this sim's session (perishable, date-stamped)

ClinicalTrials.gov API v2, accessed **2026-12-24** — written to
`handoff/perishable-2026-12-24-night9.json`. `NCT06178614`'s ENPP3 × CD3 target assignment was taken from
its **official title** via the single-study endpoint, not inferred from the search result.
⚠ **These statuses are perishable and must be re-verified live before any reuse.**
⚠ The searches used `pageSize=25` without `countTotal`, so they establish **presence**, not exhaustive
absence, except where **0 rows** were returned (PARP + CIC-rearranged sarcoma).

## Grounding

`grounding.tsv` — OpenMed NER, **43/43 entities recognised**, union of teams
`v3-synthetic-lethality`, `v1-lead`, `v4-lead`.
⚠ **The night-1 gotcha recurred and is recorded:** the first pass fed `entities.txt` newline-separated
and recognised only 12/43 because the models read the list as running text. Re-run with the entities
joined by `". "`, as `docs/07` requires, it is 43/43. Grounding is **not** fact-checking.

## What no checksum covers

Nothing in this sim was read by remote range request, so ADR-0027's served-object-fingerprint rule does
not apply here — every byte used is a cached whole file with a checksum above. The **live
ClinicalTrials.gov** retrieval has no checksum by nature and is date-stamped instead.
