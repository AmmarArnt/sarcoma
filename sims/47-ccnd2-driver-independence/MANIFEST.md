# Sim 47 — data manifest

**Night 18 · 2026-12-29 · `sims/47-ccnd2-driver-independence/`**

## 1. Files — every sha256 **recomputed from the bytes on disk in this session**

| File | Source URL | Accession / file ID | Bytes | sha256 (computed **this session**, from the bytes on disk) |
|---|---|---|---|---|
| `data/GSE60740_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/GSE60740_series_matrix.txt.gz` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `data/GPL17811_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |
| `data/GSE248116_All_samples_data_counts.tsv.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248116/suppl/` | **GSE248116** | 1,036,245 | *(see §1b — read via the Sim 39 cache; checksum recomputation recorded there)* |
| `data/GSE248116_family.soft.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248116/soft/` | **GSE248116** | 4,350 | *(as above)* |
| `data/GSE165032_RAW_Counts.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE165nnn/GSE165032/suppl/` | **GSE165032** | 350,881 | *(see §1b — read via the Sim 29 cache)* |
| `data/Model.csv` | DepMap 24Q4 Public, figshare | article `27993248`, file `51065297` | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `data/OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public, figshare | article `27993248`, file `51065489` | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `data/CRISPRGeneEffect.csv` | DepMap 24Q4 Public, figshare | article `27993248` | 428,678,699 | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` |

### 1a. Download provenance — stated honestly rather than implied

**Nothing was downloaded in this session.** Every file is re-used from this repository's own cache:

| File | First downloaded by | Date of the network fetch |
|---|---|---|
| `GSE60740_series_matrix.txt.gz`, `GPL17811_table.txt` | **Sim 19** | **2026-12-21** |
| `GSE248116_*` | **Sim 39** | per `sims/39-*/MANIFEST.md` |
| `GSE165032_RAW_Counts.txt.gz` | **Sim 29** | per `sims/29-*/MANIFEST.md` |
| `Model.csv`, `OmicsExpressionProteinCodingGenesTPMLogp1.csv`, `CRISPRGeneEffect.csv` | **Sim 14** (DepMap 24Q4) | **2026-12-20** |

**The access date for every network fetch is the date in the right-hand column, not 2026-12-29.**
A future night re-verifying freshness against GEO or figshare **must re-fetch**; this manifest makes
**no claim** that either source still serves identical bytes today.

The four checksums printed by `run_sim47.py` (`GSE60740`, `GPL17811`, `Model.csv`, the expression
matrix) **match the values in `sims/19-*/MANIFEST.md` and `sims/43-*/MANIFEST.md` exactly** — for
`Model.csv` this is the **sixth** independent recomputation. **No checksum in this file is copied from a
landing page** (ADR-0027).

### 1b. ⚠ Three checksums NOT printed by this run, and why — recorded, not omitted

`run_sim47.py` computes sha256 for the five files listed in its provenance block. The three GEO
supplementary files relayed mid-run (`GSE248116` ×2, `GSE165032`) were added to the script after that
block and are **read, but not checksummed by this script**. Their byte counts above were read from the
filesystem this session. **This is a gap in this run's own provenance, recorded rather than papered
over**; the authoritative checksums are in `sims/39-*/MANIFEST.md` and `sims/29-*/MANIFEST.md`, and a
future night re-using these three files from this directory should recompute rather than trust this row.

## 2. ADR-0031 — assay coverage, one row per cohort, with `n_both`

| Cohort | n (rows) | Assay | Used in | `n_both` |
|---|---|---|---|---|
| CIC-DUX4 primary tumour biopsy | **14** | GSE60740 / GPL17811 **array** | arm A | n/a — single assay |
| EWSR1-NFATc2 primary tumour biopsy (**the comparator**) | **7** | same | arm A | n/a |
| `IB120` + CIC-DUX4 shRNA / empty vector | **4 / 2** | same | arms B, C(ii) | n/a |
| `CDS1`, `CDS2` + CIC-DUX4 siRNA-Q / siRNA-S / DMSO | **2 lines × 3** | GSE248116 **RNA-seq counts** | arm E | n/a |
| `CDS2` + dGBP1 p300 degrader / control, Exp A + B | **2 / 2** | same | arm E2 | n/a |
| CIC-DUX4 patient-derived models vs Ewing | **4 / 4** | GSE165032 **RNA-seq counts** | arm F | n/a |
| DepMap `Ewing Sarcoma` | 51 labelled → **24** expression, **27** CRISPR | DepMap 24Q4 **expression** + **CRISPR** | arm C | **17** |
| DepMap `CIC-DUX4 Sarcoma` | 3 labelled → **3** expression, **0** CRISPR | same | arm C | **0** |

**Arm C is the only arm that joins two assays, and its `n_both` on the CIC-DUX4 branch is `0`.**
Every CRISPR number in this sim is therefore an **Ewing-proxy P1** number (`L-D1-CRISPR-N0`).

## 3. ADR-0033 — independent units, and where they differ from rows

| Cohort | `n_lines` / `n_rows` | **`n_patients`** | Engineered derivatives / shared patients |
|---|---|---|---|
| DepMap `CIC-DUX4 Sarcoma` (expression) | **3** | **2** | `ACH-002795` + `ACH-002796` share `PatientID` **`PT-5JIQX7`** — two xenograft passages of one case |
| DepMap `Ewing Sarcoma` (expression) | **24** | **23** | `PT-NX1XUV` contributes **2** rows |
| DepMap `Ewing Sarcoma` (CRISPR) | **27** | **26** | — |
| `IB120` knockdown arm | **1 line**, 6 samples | **1** | 4 shRNA samples = 2 hairpins × 2 replicates of ONE line |
| `CDS1` / `CDS2` knockdown arm | **2 lines**, 6 samples | **NOT ESTABLISHED** | GSE248116 carries no patient identifier |
| GSE165032 models | **4** | **NOT ESTABLISHED** | no patient identifier in the series |
| GSE60740 primary tumours | 14 / 7 samples | **14 / 7** | one biopsy per case; no derivative rows |

**Where `n_lines` and `n_patients` differ, the smaller is the n the claim rests on.** Every
"3 of 3 CIC-DUX4 lines" in arm C is biologically **"2 of 2 patients"**, and because the third line is the
contested `TE441T`, **"survives dropping the contested line" is "survives reducing to a single patient."**

## 4. ADR-0032 — the labelling resource is named, per line, agreement included

| Line | Labelling resource + field | Label | Second resource | Agree? |
|---|---|---|---|---|
| `ACH-000772` / `TE441T` / RRID `CVCL_1754` | DepMap 24Q4 `Model.csv`.`OncotreeSubtype` | `CIC-DUX4 Sarcoma` | **Cellosaurus `DI`: Rhabdomyosarcoma** (night 16, Sim 41) | **NO — conflict, DISCHARGED in DepMap's favour by DepMap's own fusion table (`CIC--DUX4`, JR 9 / SF 20), NOT RESOLVED** |
| `ACH-002795` / `NCCCDS1X1C1` | same | `CIC-DUX4 Sarcoma` | Cellosaurus cross-referenced to DepMap + Wikidata only | no independent check available |
| `ACH-002796` / `NCCCDS1X3C1` | same | `CIC-DUX4 Sarcoma` | as above | as above |
| **`IB120`** | **GEO submitter (GSE60740) — ONE PROVIDER** | CIC-DUX4 sarcoma line | **Cellosaurus and Cell Model Passport NOT SEARCHED in this run** | **NOT SEARCHED — never recorded as agreement** |
| **`CDS1`, `CDS2`** | **GEO submitter (GSE248116) — ONE PROVIDER**, `!Sample_characteristics_ch1` = *"cell type: Human CIC-DUX4 sarcoma cell line"* | CIC-DUX4 sarcoma lines | **NOT SEARCHED** | **NOT SEARCHED** |
| GSE165032 models | **GEO submitter — ONE PROVIDER**, column names | CIC-DUX4 / Ewing | **NOT SEARCHED** | **NOT SEARCHED** |

⚠ **And carry the by-product (ADR-0032): DepMap's own filtered fusion table has NO CIC call for
`ACH-002795`, a line PMID 31898195 founds as patient-derived CIC-DUX4 (PMID 24950227 — short-read callers
fail on CIC::DUX4). Read a positive fusion call as support and an absent one as very nearly nothing, and
never run that criterion in reverse to cast doubt on a line's label.**

## 5. Searched vs NOT SEARCHED (ADR-0026) — phrased as a claim about the search

**Searched:** DepMap 24Q4 `Model.csv`, expression matrix, CRISPR matrix (all enumerated in full);
GSE60740 (tissue arms + `IB120` arm); GSE248116 (knockdown + degrader arms); GSE165032.

**NOT SEARCHED, named as such:** BioGRID ORCS · Project Score / Sanger (searched and negative on night 16
for `TE-441-T` **only**) · GEO custom CRISPR screens beyond these three series · bioRxiv / medRxiv ·
Cellosaurus and Cell Model Passport **for `IB120`, `CDS1` and `CDS2`** · GDSC2 drug-sensitivity (the
`L-V1-CDK-GDSC-GATE` falsifier is **still not executed**, a third consecutive night, and `K-41-E0`'s
`n_both ≥ 8` bar was **not lowered**).

**Nothing above asserts that no public dataset contains what was not found.**

## 6. Outputs

| File | Contents |
|---|---|
| `run_sim47.py` | the script; **every free choice and every kill criterion declared in the docstring before the computation** |
| `run_log.txt` | the complete run transcript |
| `sim47_verdict.json` | machine-readable criteria outcomes + per-gene numbers |
| `sim47_per_gene.csv` | per-gene rows, arms A and B |
| `RESULTS.md` | real numbers, the three recorded defects, honest limitations |
| `entities.txt`, `grounding.tsv` | OpenMed NER grounding, **exit 0**, 63 rows, merged-span artefacts recorded |

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual.*
