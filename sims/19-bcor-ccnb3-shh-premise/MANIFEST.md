# Sim 19 — data manifest

**Access date: 2026-12-21.** Raw downloads cached under `data/` (gitignored).

| File | Source URL | Accession | Bytes | sha256 |
|---|---|---|---|---|
| `GSE34800_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE34nnn/GSE34800/matrix/GSE34800_series_matrix.txt.gz` | **GSE34800** | 4,397,666 | `75df8633692240601358f34e6841934065de3b4ee1d33323bc41133931e98580` |
| `GSE60740_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/GSE60740_series_matrix.txt.gz` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `GPL570_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL570&targ=self&view=data&form=text` | **GPL570** | 79,501,528 | `ebb6df22d8e0b00a5029151329e5ba37f4dbad54a1866c7469b22b2c9dd3394b` |
| `GPL17811_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |

The platform `annot/` and `soft/` FTP paths both return **404** for these two GPLs; the `acc.cgi`
`targ=self&view=data&form=text` route works and is what was used. Recorded because the FTP path is the
one most tooling tries first.

## Cohort composition — read from each series' own metadata lines, not assumed

**GSE34800** (GPL570, Affymetrix HG-U133 Plus 2.0), 14 samples, frozen primary tumour biopsies:
- **10 × `fusion: BCOR-CCNB3`**
- **4 × `fusion: EWS-FLI1`**

**GSE60740** (GPL17811), 31 samples:
- **14 × CIC-DUX4 primary tumour biopsy**
- **7 × EWSR1-NFATc2 primary tumour** (6 "biopsy" + 1 "tumor")
- **4 × IB120 cell line + CIC-DUX4 shRNA** (2 shRNAs × 2 replicates)
- **2 × IB120 cell line + empty vector**
- 4 × hMSC ± EWSR1-NFATc2 (not used)

## Probe → gene mapping

- **GPL570** carries a `Gene Symbol` column. **Probes mapping to more than one symbol are discarded
  entirely** (42,986 uniquely-mapping probes retained of ~54k). Probes are collapsed to genes by **max
  across probes** — stated in the script, because mean and max differ on Affymetrix panels where some
  probe sets target non-expressed isoforms.
- **GPL17811** carries only `ENTREZ_GENE_ID`, and its probe IDs are literally `<entrez>_at`. Symbols were
  mapped to Entrez IDs using **GPL570's own symbol↔Entrez pairs** (20,464 of them) rather than a third
  API call, so the mapping is internal to the downloaded data. 38/39 panel genes resolved on each platform
  (*DUX4* has no unique probe on GPL570).

## The cross-platform rule, and it is absolute

**GPL570 and GPL17811 are different platforms with different normalisation. No number is ever compared
across the two series in `RESULTS.md`.** Every comparison is within-series: BCOR-CCNB3 vs EWS-FLI1 inside
GSE34800, and CIC-DUX4 vs EWSR1-NFATc2 inside GSE60740. The two series' class-I findings are discussed
side by side as *independent observations in the same direction*, never as a pooled effect.

## Statistical disclosure

Mann–Whitney U, two-sided, **no multiple-testing correction**, ~40 tests in Part A and 24 in Part C.
With n = 10 vs 4 the **minimum attainable p is 0.002**, which is also the value every complete separation
(Cliff's δ = ±1.00) returns — so "p = 0.0020" throughout Part A means "complete separation", not
"p = 0.002 precisely". At that level ~0.13 false positives are expected across the tests run. The
conclusions in `RESULTS.md` rest on effect size and complete separation, not on nominal p-values.

## Grounding

`grounding.tsv` — OpenMed NER, `--team v1-lead` (drugs + genes), run 2026-12-21, entities
period-separated per the night-1 merged-span gotcha. Unrecognised entities are listed in the file's
trailing comment and **no score was invented** for them.

Research simulation / hypothesis generation only. Not medical advice, not a diagnosis.
