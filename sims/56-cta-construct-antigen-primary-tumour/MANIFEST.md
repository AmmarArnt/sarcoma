# Sim 56 — data manifest

**Night 21 · 2026-12-31 · `sims/56-cta-construct-antigen-primary-tumour/`**
**Lane:** `mrna-vaccine-research` · branch `AmmarArnt/nightly-research-n21`, cut from `origin/main` @ `1799b0c`
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis
> is a disease phenotype, never a person.*

## 1. Files

| File | Source URL | Accession | Bytes | sha256 (recomputed from the bytes on disk, **this session**) |
|---|---|---|---|---|
| `data/GSE60740_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/GSE60740_series_matrix.txt.gz` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `data/GPL17811_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |

### 1a. Download provenance — stated honestly rather than implied

**Neither file was downloaded in this session, and this script performs NO network fetch.** Both were
downloaded by **Sim 19 on 2026-12-21** from the URLs above and have been cached in this repository
since. They were copied into this sim's own `data/` from
`sims/44-primary-tumour-ligand-replication/data/`, and **both sha256 values were RECOMPUTED FROM THE
BYTES ON DISK IN THIS SESSION** by `run_sim56.py` itself. Both **match `sims/19-*/MANIFEST.md` and
`sims/44-*/MANIFEST.md` exactly.** No checksum here is copied from a landing page (ADR-0027). This is
therefore a **third independent recomputation** of these two objects' checksums, ten nights apart.

*The access date for the network fetch is **2026-12-21** (Sim 19's session), not 2026-12-31. **This
manifest does not assert that GEO still serves identical bytes today**; a future night re-verifying
freshness against GEO must re-fetch.*

## 2. The series

**GSE60740**, platform **GPL17811**, **31 samples**, *"Expression profiles of Ewing family of tumors
authenticate distinct molecular entities"* — **expression profiling BY ARRAY** (Affymetrix HG-U133
Plus 2.0 re-annotated to an Entrez-ID custom CDF; every probeset ID is literally `<entrez>_at`, and
`GPL17811_table.txt` carries `ENTREZ_GENE_ID` and `Description` only). Submitter-supplied values are
already log2-scaled; the script applies **no further transform, no pseudocount and computes no fold
change**. Observed value range across all cells: **0.9967 – 14.6250**. Matrix: **18,960 probesets ×
31 samples**.

### 2a. ADR-0031 — assay coverage, one row per cohort

**There is only ONE assay in this run.** Every cohort below was measured on **GSE60740 / GPL17811
array** and on nothing else. No claim in this sim joins two assays, so **`n_both` is satisfied
vacuously and is recorded as such rather than omitted.**

| Cohort | `n_samples` | `n_patients` (ADR-0033) | Sample accessions | Used in | Label provider (ADR-0032) |
|---|---|---|---|---|---|
| **CIC-DUX4 primary tumour biopsy** | **14** | **14** | `GSM1486533`–`GSM1486546` | Arms A, B + reproduction gate | GEO submitter (Institut Curie / Delattre), `!Sample_characteristics_ch1` |
| **EWSR1-NFATc2 primary tumour biopsy** | **7** | **7** | `GSM1486547`–`GSM1486553` | Arm B — **the comparator** | same |
| hMSC + EWSR1-NFATc2 / empty vector | 2 / 2 | n/a (engineered) | `GSM1486554`–`GSM1486557` | **not used in any criterion** | same |
| **`IB120` + CIC-DUX4 shRNA** | **4** | **1 line, 1 patient** | `GSM1486558`–`GSM1486561` | **Arm D** | same |
| **`IB120` + empty vector** | **2** | **1 line, 1 patient** | `GSM1486562`, `GSM1486563` | **Arm D** | same |

Group membership is assigned from `!Sample_title` and `!Sample_characteristics_ch1` **strings**, never
by column position. Cell-line samples are identified by the presence of a `growth medium:`
characteristic and are **excluded** from Arms A/B.

**ADR-0033 is load-bearing twice here.** Arms A/B rest on **14 and 7 PATIENTS** — which is the whole
reason this run is worth more than the DepMap read it reconciles against (3 lines / **2 patients**).
**Arm D is ONE LINE FROM ONE PATIENT** and no Arm D number may be quoted as a cohort result.

**ADR-0032.** These are **primary tumour biopsies labelled by the submitting laboratory in the GEO
record** — a **different label provider** from DepMap, and the contested `TE441T` cell-line label
problem does **not** bite here. It is still a **single provider** and is recorded as one, **never as
agreement**.

### 2b. ⚠ Probe coverage — THREE panel antigens are NOT MEASURABLE on this platform

**Established by inspecting the platform table BEFORE the run and pre-registered in the script's
`K-56-A0(i)`:**

| Antigen | Entrez | On GPL17811? |
|---|---|---|
| `PRAME` | 23532 | **yes** — `23532_at`, *"preferentially expressed antigen in melanoma"* |
| `MAGEA4` | 4103 | **yes** — `4103_at`, *"melanoma antigen family A, 4"* |
| `MAGEA1` | 4100 | **yes** — `4100_at` |
| `CTAG2` | 30848 | **yes** — `30848_at`, *"cancer/testis antigen 2"* |
| **`CTAG1B` / NY-ESO-1** | **1485** | ⚠ **NO PROBESET** |
| `MAGEA3` | 4102 | ⚠ **NO PROBESET** |
| `MAGEA2` | 4101 | ⚠ **NO PROBESET** |

> ⚠⚠ **This run therefore CANNOT test NY-ESO-1 in either direction.** Its absence from every panel
> statistic is a **PLATFORM COVERAGE GAP, not a negative result about NY-ESO-1** (ADR-0026), and must
> never be quoted as one. The three missing antigens are **deliberately listed in the script's panel**
> so that the run **prints them as NOT MEASURABLE** rather than silently omitting them.

**No gene symbol in this run is trusted from memory.** Every gene is addressed by **Entrez ID**, and
the platform table's own `Description` string is printed beside each one in `run_log.txt` so a reader
can verify the probeset really is the gene claimed.

## 3. Free choices, declared in the script before the run (ADR-0030)

Full text in the `run_sim56.py` docstring. In brief: estimator = **median** per group, contrast =
**arithmetic difference of medians** on the array's native log2 scale, **no pseudocount, no fold
change, no transform**; **array detection floor = the 10th percentile of all probeset × sample values
in the two primary-tumour cohorts pooled** (= **2.1546**), calibrated from this array's own
distribution and **never interchanged** with the `log2(TPM+1) ≥ 1.0` RNA-seq bar of Sims 40/41/43;
significance = two-sided Mann-Whitney U + Cliff's delta for the primary-tumour arms only; "moves" (Arm
D) = `|Δ| > 1.0` log2; housekeeping gate ≤ 1 of 5 movers; knockdown-action gate ≥ 3 of 5 canonical
CIC-DUX4 targets falling > 0.5 log2.

## 4. Reproduction gate — why this pipeline can be trusted

`K-56-A0(iv)` required this pipeline to reproduce two previously published figures from this same
dataset. **Result: 9 / 9 within ± 0.10.**

| Gene | This run | Prior night | &#124;diff&#124; |
|---|---|---|---|
| `HLA-A` | −2.8186 | −2.82 (night 5) | 0.0014 |
| `HLA-B` | −2.5253 | −2.53 (night 5) | 0.0047 |
| `HLA-C` | −2.6747 | −2.68 (night 5) | 0.0053 |
| `B2M` | −1.1682 | −1.17 (night 5) | 0.0018 |
| `TAP1` | −2.6120 | −2.61 (night 5) | 0.0020 |
| `NLRC5` | −1.9603 | −1.96 (night 5) | 0.0003 |
| `PSMB9` | −4.5053 | −4.51 (night 5) | 0.0047 |
| `HLA-E` | −0.9856 | −0.99 (night 5) | 0.0044 |
| `ENPP1` | **−5.9120** | **−5.912 (night 10)** | **0.0000** |

> ⚠⚠ **These class-I figures are used HERE PURELY AS A PIPELINE CHECK. V4 owns the presentation axis
> on night 21.** No criterion of this run rests on them, they are **not** a presentation finding, and
> they are **not** a second night for `L-V4-IFN-INPUT`.

## 5. Outputs

| File | What |
|---|---|
| `run_sim56.py` | the script; its docstring **is** the pre-registration (ADR-0030) |
| `run_log.txt` | full console transcript, gates in evaluation order |
| `sim56_verdict.json` | machine-readable verdict + every gate outcome |
| `sim56_per_gene.json` | per-gene medians, ranges, floor counts, Cliff's δ, Mann-Whitney p |
| `RESULTS.md` | real numbers + honest limitations |
| `entities.txt`, `grounding.tsv` | NER grounding record |
