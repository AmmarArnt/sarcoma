# Sim 44 — data manifest

**Night 17 · 2026-12-28 · `sims/44-primary-tumour-ligand-replication/`**

## 1. Files

| File | Source URL | Accession | Bytes | sha256 (recomputed from the bytes on disk, this session) |
|---|---|---|---|---|
| `data/GSE60740_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/GSE60740_series_matrix.txt.gz` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `data/GPL17811_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |

### 1a. Download provenance — stated honestly rather than implied

**Neither file was downloaded in this session.** Both were downloaded by **Sim 19 on 2026-12-21** from
the URLs above and have been cached in this repository since (`sims/19-bcor-ccnb3-shh-premise/data/`).
They were copied into this sim's own `data/` and **both sha256 values were RECOMPUTED FROM THE BYTES ON
DISK in this session**; both **match `sims/19-*/MANIFEST.md` exactly**. No checksum here is copied from
a landing page (ADR-0027). This is therefore a **second independent recomputation** of these two
objects' checksums, four nights apart.

*The access date for the network fetch is **2026-12-21** (Sim 19's session), not 2026-12-28. A future
night re-verifying freshness against GEO must re-fetch; this manifest does not assert that GEO still
serves identical bytes today.*

## 2. The series

**GSE60740**, platform **GPL17811**, **31 samples**, *"Expression profiles of Ewing family of tumors
authenticate distinct molecular entities"* — **expression profiling BY ARRAY** (Affymetrix HG-U133
Plus 2.0 re-annotated to an Entrez-ID custom CDF; every probeset ID is literally `<entrez>_at`, and
`GPL17811_table.txt` carries `ENTREZ_GENE_ID` and `Description` only). Submitter-supplied values are
already log2-scaled; the script applies **no further transform, no pseudocount and computes no fold
change**. Observed value range across all cells: **0.9967 – 14.6250**.

### 2a. ADR-0031 — assay coverage, one row per cohort

**There is only ONE assay in this run.** Every cohort below was measured on **GSE60740 / GPL17811
array** and on nothing else. No claim in this sim joins two assays, so **`n_both` is satisfied
vacuously** and is recorded as such rather than omitted.

| Cohort | n | Sample accessions | Assay | Used in | Label provider |
|---|---|---|---|---|---|
| CIC-DUX4 primary tumour biopsy | **14** | `GSM1486533`–`GSM1486546` | GPL17811 array | arms A, B, C (+ the §2(iv) reproduction gate) | GEO submitter (Institut Curie / Delattre), `!Sample_characteristics_ch1` |
| EWSR1-NFATc2 primary tumour biopsy | **7** | `GSM1486547`–`GSM1486553` | GPL17811 array | arms A, B, C — **the comparator** | same |
| hMSC + EWSR1-NFATc2 / empty vector | 2 / 2 | `GSM1486554`–`GSM1486557` | GPL17811 array | **not used in any criterion** (context only) | same |
| **`IB120` + CIC-DUX4 shRNA** | **4** | `GSM1486558`–`GSM1486561` | GPL17811 array | **arm D** | same |
| **`IB120` + empty vector** | **2** | `GSM1486562`, `GSM1486563` | GPL17811 array | **arm D** | same |

Group membership is assigned from `!Sample_title` and `!Sample_characteristics_ch1` **strings**, never
by column position. Cell-line samples are identified by the presence of a `growth medium:`
characteristic and are **excluded** from arms A/B/C.

### 2b. ⚠ Probe coverage — one panel gene is NOT MEASURABLE on this platform

**`MICA` (Entrez 4276) has no probeset on GPL17811.** This is a **COVERAGE GAP, not a zero and not
branch absence** (ADR-0026). It is excluded from every panel statistic and the exclusion is restated
wherever a panel number appears: **the activating-ligand panel is 6 of 7 measurable.**

This is exactly the caveat `vector-comparison.md` §8.1 required to be **pre-registered before the
computation** — *"array probes for `ULBP1/2/3` and `MICA`/`MICB` are polymorphic-locus probes and may
fail for reasons unrelated to biology"*. It was declared in the script docstring before the run and it
materialised.

All other panel genes resolve to exactly one probeset, verified against the platform table's own
`Description` column at run time (printed in `run_log.txt`): `ULBP1` 80329 · `ULBP2` 80328 ·
`ULBP3` 79465 · `MICB` 4277 · `PVR` 5817 · `NECTIN2` 5819 · `CD276` 80381 · `STEAP1` 26872 ·
`IL1RAP` 3556 · `ENPP1` 5167 · `HLA-A` 3105 · `HLA-B` 3106 · `HLA-C` 3107 · `B2M` 567 · `TAP1` 6890 ·
`NLRC5` 84166 · `PSMB9` 5698 · `HLA-E` 3133 · `ACTB` 60 · `GAPDH` 2597 · `TUBB` 203068 ·
`RPL13A` 23521 · `PPIA` 5478 · `ETV4` 2118 · `ETV5` 2119 · `DUSP6` 1848 · `SPRY4` 81848 ·
`CCND2` 894.

## 3. Free choices (ADR-0030) — all declared in the script docstring BEFORE the computation

| # | Choice | Value | Calibration anchor |
|---|---|---|---|
| 1 | **Estimator**, by name | group summary = **median**; contrast = **arithmetic difference of medians** on native log2 array intensity. **No pseudocount. No fold change.** | the same `median`/`median` pair declared by Sims 40, 41 and 43, so the estimator is held constant while the platform moves |
| 2 | probeset → gene | one probeset per Entrez ID on this platform; **no within-gene aggregation performed** | platform structure |
| 3 | significance | two-sided **Mann–Whitney U** + **Cliff's δ**, primary-tumour arms only; **none for arm D** | n = 14 vs 7 supports it; n = 4 vs 2 does not. ⚠ **A DIFFERENT QUANTITY from Sim 43, which computed no p-value at n = 3 and said so. Never compared to Sim 43.** |
| 4 | **array detection floor** | **2.1546** = the 10th percentile of all probeset × sample values in the two primary-tumour cohorts pooled | **the same convention this repository already used on GSE60740/GSE34800** in `L-NAD-cd38` (night 7), where `CD3E`/`CD8A` were ruled NOT TESTABLE as "below the array 10th-percentile floor". ⚠ **Explicitly NOT the `log2(TPM+1) ≥ 1.0` RNA-seq bar of Sims 40/41/43; the two are never interchanged** |
| 5 | "moves" (arm D) | **\|Δ\| > 1.0 log2** | the same 1.0-log2 bar Sim 34 used for its perturbation arm, so the two perturbation arms sit on one scale |
| 6 | control genes and their roles | housekeeping = the gate (≤ 1 of 5 at \|Δ\| > 1.0); **`ENPP1` = reproduction control** (night 10's −5.912 in this same dataset); **`IL1RAP` = DEMOTED to an observation**; CIC-DUX4 targets = arm D's action gate | `IL1RAP` is EWSR1::FLI1-induced and **this comparator is NFATc2, not an ETS fusion**, so its Sim 43 role as a positive control does **not** transfer — declared before the run so the result could not be read as a control passing or failing |
| 7 | groups | assigned from characteristic/title **strings**, never by position | — |

**What at or below the floor means on an array: NOT DISTINGUISHABLE FROM BACKGROUND. It does not mean
absent.** An array has a non-zero optical/background floor and nothing on it ever reads zero.

## 4. Outputs

| File | Contents |
|---|---|
| `run_sim44.py` | the script; all free choices and all six criteria declared in the docstring before any computation |
| `run_log.txt` | the complete run transcript, including every probeset ID with the platform's own description |
| `sim44_per_gene.csv` | one row per gene per arm — medians, ranges, Δ, floor counts, Cliff's δ, MWU p |
| `sim44_verdict.json` | machine-readable criteria outcomes |
| `RESULTS.md` | the written result, with §6 (the comparator confound) and §7g (arm D's mandatory caveats) |
| `entities.txt`, `grounding.tsv` | OpenMed NER grounding (§5 of `CLAUDE.md`) |

## 5. What this manifest does not assert

- That GEO serves identical bytes today — the fetch was 2026-12-21 (§1a).
- That the GEO submitter's disease labels have been cross-checked against any second provider. **They
  have not** (ADR-0032 applies in principle; **NOT SEARCHED** for `IB120`, recorded as such and never as
  agreement).
- That any number here is comparable to a Sim 43 number as a magnitude. **It is not** — different
  platform, different floor, different comparator entity. The two are compared only as **directions**
  and as **present/absent calls** (`RESULTS.md` §6).
