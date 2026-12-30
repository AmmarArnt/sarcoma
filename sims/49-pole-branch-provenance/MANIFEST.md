# Sim 49 — data manifest

**Night 19 · 2026-12-30 · V2 (Compiler Protection) lane · `sims/49-pole-branch-provenance/`**

> Research simulation / hypothesis generation only. Not medical advice, not about any individual.

## 1. Files — every sha256 **recomputed from the bytes on disk in this session** by `run_sim49.py`

| File | Read from | Source URL | Accession / file ID | Bytes | sha256 (computed this session) |
|---|---|---|---|---|---|
| `GSE60740_series_matrix.txt.gz` | `sims/47-*/data/` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `GPL17811_table.txt` | `sims/47-*/data/` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |
| `GSE248116_All_samples_data_counts.tsv.gz` | `sims/47-*/data/` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248116/suppl/` | **GSE248116** | 1,036,245 | `c608c410d47d68251ce04cc0f66bdb4ad570c776f42c8a51460c8b7604db5380` |
| `GSE165032_RAW_Counts.txt.gz` | `sims/47-*/data/` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE165nnn/GSE165032/suppl/` | **GSE165032** | 350,881 | `13eb2457b3e5cb27684048c853261f08fe8f5d315c6e771e3cc7fbe52a91983e` |
| `Model.csv` | `sims/47-*/data/` | DepMap 24Q4 Public, figshare article `27993248`, file `51065297` | DepMap 24Q4 | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | `sims/47-*/data/` | DepMap 24Q4 Public, figshare article `27993248`, file `51065489` | DepMap 24Q4 | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `CRISPRGeneEffect.csv` | `sims/47-*/data/` | DepMap 24Q4 Public, figshare article `27993248` | DepMap 24Q4 | 428,678,699 | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | `sims/14-*/data/` | GDSC release 8.5 bulk download (`cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/`) | GDSC2 8.5 | 21,330,376 | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | `sims/14-*/data/` | same release | GDSC1 8.5 | 29,353,210 | `837b0686500fde75179e490de08f034abd9f882d8b0253d637bafe83e156dafd` |
| `GSE279467_gene_counts.txt.gz` | `sims/49-*/data/` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE279nnn/GSE279467/suppl/GSE279467_gene_counts.txt.gz` | **GSE279467** | 400,820 | `105ed13569c291fb1b72e9b3bf7ed81050e7d1f12df738877304fafc84c2d4a3` |
| `GSE279467_family.soft.gz` | `sims/49-*/data/` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE279nnn/GSE279467/soft/GSE279467_family.soft.gz` | **GSE279467** | 2,972 | `00c2e1236140811fdadb8676a60c1083f0a3363f73d4c3838810de5edc2f595e` |
| `cellosaurus_CVCL_1754.json` | `sims/49-*/data/` | `https://api.cellosaurus.org/cell-line/CVCL_1754?format=json` | Cellosaurus | 2,291 | `793500fb5c1b9e4f18fd0fabcb31ce488bc0d1ff71dfb847b21fc770f4240dfb` |
| `cellosaurus_CVCL_YL54.json` | `sims/49-*/data/` | `…/cell-line/CVCL_YL54?format=json` | Cellosaurus | 1,499 | `b1b8c629d542b90a12564bceb511f0f9fd679e9e20f6d454fcebf08e6fef6380` |
| `cellosaurus_CVCL_YL55.json` | `sims/49-*/data/` | `…/cell-line/CVCL_YL55?format=json` | Cellosaurus | 1,499 | `458ae85861bfa2223716353797369cb2f553e2877571f1e970d44214b018d20d` |

The three Cellosaurus checksums were computed with `shasum -a 256` in this session, not by `run_sim49.py`
(the script does not read them). `sims/*/data/` is git-ignored; the checksums are the record.

### 1a. Download provenance — stated, not implied

| Files | Network fetch date |
|---|---|
| **`GSE279467_*`, `cellosaurus_*.json`** | **2026-12-30 (this session)** — HTTP 200 on each |
| `GSE60740`, `GPL17811` | 2026-12-21 (Sim 19); **not re-fetched** |
| DepMap 24Q4 files, GDSC 8.5 files | 2026-12-20 (Sim 14); **not re-fetched** |
| `GSE248116`, `GSE165032` | per `sims/39-*/MANIFEST.md` and `sims/29-*/MANIFEST.md`; **not re-fetched** |

This manifest makes **no claim** that GEO, figshare or Sanger still serve identical bytes today for the
re-used files. ⚠ **Sim 47's manifest recorded that it did not checksum the `GSE248116` and `GSE165032`
files it read; this run does** (values above) — a gap in an earlier run's provenance closed, and
recorded rather than silently absorbed (ADR-0025 §1).

## 2. ADR-0031 — assay coverage, one row per cohort, with `n_both`

| Cohort | n (rows) | Assay | Arm | `n_both` |
|---|---|---|---|---|
| CIC-DUX4 primary tumour biopsy | **14** | GSE60740 / GPL17811 **array** | G0, A | n/a |
| EWSR1-NFATc2 primary tumour biopsy (comparator) | **7** | same | G0, A | n/a |
| `IB120` + CIC-DUX4 shRNA / empty vector | **4 / 2** | same | G0, A(ii), A(v) | n/a |
| DepMap `Ewing Sarcoma` | 51 labelled → **24** expression, **27** CRISPR | DepMap 24Q4 **expression** + **CRISPR** | B | **17** |
| DepMap `CIC-DUX4 Sarcoma` | 3 labelled → **3** expression, **0** CRISPR | same | B | **0** |
| CIC-DUX4 vs Ewing patient-derived models | **4 / 4** | GSE165032 **RNA-seq counts** | B2 | n/a |
| `CDS1`, `CDS2` + siRNA-Q / siRNA-S / control | **2 lines × 3** | GSE248116 **RNA-seq counts** | C | n/a |
| `CDS2` + p300 degrader / control | **2 / 2** | same | C (exploratory) | n/a |
| `NCC-CDS1-X1-C1` siPOLE / non-targeting | **2 / 2** | GSE279467 **RNA-seq counts** | P | n/a |
| GDSC2 8.5 × DepMap 24Q4 expression | **714** models with both (the count of GDSC2-screened models before the join was not logged) | fitted dose-response × RNA-seq | D | **714** (Ewing **6**, CIC-DUX4 **1**) |
| GDSC1 8.5 × DepMap 24Q4 expression | → **713** with both | same | D2 | **713** (Ewing **6**, CIC-DUX4 **1**) |

**Every CRISPR number in this sim is an Ewing-proxy P1 number** — the CIC-DUX4 branch has `n = 0` in the
CRISPR matrix. **The drug arms' Ewing `n_both` is 6 of 24 and the CIC-DUX4 `n_both` is 1 — and that one
line is `TE441T`, the contested label.** No within-Ewing or within-CIC drug statistic is reported (the
script's declared minimum of 8 was not met; the column prints `nan` by design).

## 3. ADR-0033 — independent units

| Cohort | `n_lines` / rows | **`n_patients`** | Note |
|---|---|---|---|
| DepMap CIC-DUX4 (expression) | 3 | **2** | `ACH-002795` + `ACH-002796` share `PT-5JIQX7` (two xenograft passages of one case) |
| DepMap Ewing (expression / CRISPR) | 24 / 27 | **23 / 26** | per Sim 45 |
| GSE60740 primary tumours | 14 / 7 | **14 / 7** | one biopsy per case |
| `IB120` | 1 line, 6 samples | **1** | 2 hairpins × 2 replicates + 2 empty-vector |
| GSE248116 `CDS1` / `CDS2` | 2 lines | **NOT ESTABLISHED** | no patient identifier in the series |
| GSE165032 | 4 + 4 models | **NOT ESTABLISHED** | no patient identifier in the series |
| GSE279467 | 1 line (`NCC-CDS1-X1-C1`) | **1** | **the same line as DepMap `ACH-002795` — NOT a new patient relative to arm B** |

⚠ **Cross-resource patient overlap is NOT EXCLUDED and is probable by name.** `NCC-CDS1-X1-C1` appears
in DepMap (arm B) and GSE279467 (arm P); GSE248116's `CDS1` carries the same stem. **Whether GSE248116's
`CDS1` is the `NCC-CDS1` patient was NOT established** — the SOFT file gives no RRID or patient field;
Cellosaurus was searched for the three DepMap RRIDs only, **not** for `CDS1`, `CDS2` or `IB120`. So the
honest count of *demonstrably distinct* CIC-DUX4 patients behind the POLE result is: **14 (tissue) + 1
(`IB120`) + 2 (DepMap) = 17, with GSE248116 and GSE165032 adding between 0 and 6 more.**

## 4. ADR-0032 — labelling resource named, per line, second resource checked LIVE tonight

| DepMap ModelID | Name | RRID | DepMap 24Q4 `OncotreeSubtype` | Cellosaurus disease (fetched 2026-12-30) | Agree? |
|---|---|---|---|---|---|
| `ACH-000772` | `TE441T` | `CVCL_1754` | CIC-DUX4 Sarcoma | **Rhabdomyosarcoma** | **NO — unresolved, unchanged since night 16** |
| `ACH-002795` | `NCCCDS1X1C1` | `CVCL_YL54` | CIC-DUX4 Sarcoma | CIC-DUX4 sarcoma | yes |
| `ACH-002796` | `NCCCDS1X3C1` | `CVCL_YL55` | CIC-DUX4 Sarcoma | CIC-DUX4 sarcoma | yes |

**Do not write that `TE441T` is a CIC-DUX4 line and do not write that it is not.** Every branch statistic
in `RESULTS.md` is given with and without it. GEO-submitter labels (`IB120`, `CDS1`, `CDS2`, the
GSE165032 models, the GSE60740 tumours) rest on **one provider each**; a second resource was **NOT
SEARCHED** for them tonight — recorded as not searched, never as agreement.

## 5. ADR-0030 — free choices

Declared in the `run_sim49.py` docstring and mirrored in
`simulation-output/v2-compiler-protection/v2-night19-summary.md` §2/§2a **before the first execution**.
The script was executed **once**; no bar, panel or estimator was changed after output was seen.

## 6. Named gaps (ADR-0026)

- **`ACSL4` and `XRCC6` have no probeset on GPL17811** — not measurable in tissue or `IB120`; a coverage
  gap, never a zero.
- **`RPL13A` is present for only 349 lines (12 Ewing) in the 24Q4 CRISPR matrix** — a column with
  missing values, reported with its own n.
- **No ferroptosis inducer in GDSC1 or GDSC2** (`rsl3`, `ml162`, `ml210`, `erastin`, `fin56` all absent
  by name in both files). **CTRP, PRISM, PharmacoDB, LINCS, Cosmic-CLP, ChEMBL-Cells were NOT searched
  tonight**; Sim 42 records the earlier blocks on the first three.
- **Ifosfamide and vincristine are absent from both GDSC files; cyclophosphamide is in GDSC2 only and is
  excluded as an unactivated prodrug. Doxorubicin and etoposide ARE in GDSC1.**
