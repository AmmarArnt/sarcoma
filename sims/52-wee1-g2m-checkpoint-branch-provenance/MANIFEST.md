# Sim 52 — MANIFEST

**Run:** 2026-12-30 (night 20, second run of the day), V3 Hot-Patching lane.
**Script:** `sim52_wee1.py` · **Log:** `run_log.txt` · **Machine-readable:** `sim52_results.json`
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`

> **Real data only.** Nothing in this directory is invented. Where a read failed, the failure is
> reported (see `RESULTS.md` §7). Research simulation / hypothesis generation only — not medical
> advice, not a diagnosis, not a testing or treatment recommendation.

## 1. Data actually read

### 1a. Fetched THIS SESSION (sha256 computed from the bytes received)

| File | Source URL | Accession | Access (UTC) | Bytes | sha256 |
|---|---|---|---|---|---|
| `data/GSE295624_family.soft.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295624/soft/GSE295624_family.soft.gz` | GSE295624 | 2026-12-30T05:34:11Z | 3,057 | `bbda5f6879401882e21219d132d4f0801c49502407de4458e1631a8baff57302` |
| `data/GSE295624_logcpm_April2023.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295624/suppl/GSE295624_logcpm_April2023.txt.gz` | GSE295624 | 2026-12-30T05:34:11Z | 1,112,398 | `b64bb2ddd8b3e327d54a1cb1c1396d2b72dd11027dd3ff28c8c51522556fe67a` |

### 1b. Read from this repository's existing cache (NOT re-fetched)

⚠ **Their GEO/DepMap fetch dates are NOT today.** They were cached by Sim 47 (`sims/47-ccnd2-driver-independence/data/`, cached 2026-12-29) and Sim 14 (`sims/14-ezh2-slfn11-chromatin-axis/data/`). **A night re-verifying freshness must re-fetch** — this is stated rather than implied (the Sim 44 §1a convention).

| File | Accession / release | Read from |
|---|---|---|
| `Model.csv` | DepMap 24Q4 Public | `sims/47-*/data/` |
| `CRISPRGeneEffect.csv` | DepMap 24Q4 Public (Chronos) | `sims/47-*/data/` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public | `sims/47-*/data/` |
| `GSE248116_All_samples_data_counts.tsv.gz` + `GSE248116_family.soft.gz` | GSE248116, GPL16791 | `sims/47-*/data/` |
| `GSE60740_series_matrix.txt.gz` + `GPL17811_table.txt` | GSE60740, GPL17811 | `sims/47-*/data/` |
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | GDSC1, release 27Oct23 | `sims/14-*/data/` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | GDSC2, release 27Oct23 | `sims/14-*/data/` |

### 1c. Live API reads (ADR-0027 — a query response is not a stable object, so **served-object fingerprint, NO sha256**)

| Endpoint | Query | Access (UTC) | HTTP | Served |
|---|---|---|---|---|
| `api.cellosaurus.org/search/cell-line` | `id:"NCC-CDS2"` | 2026-12-30T05:33:34Z | 200 | `numFound: 1` → `NCC-CDS2-C1` / `CVCL_YL70` |
| `api.cellosaurus.org/search/cell-line` | `id:"IB120"` | 2026-12-30T05:33:34Z | 200 | **`numFound: 0`** |
| `api.cellosaurus.org/search/cell-line` | `id:"NCC-CDS1"` | 2026-12-30T05:33:34Z | 200 | `numFound: 2` → `CVCL_YL54`, `CVCL_YL55` |

## 2. Cohort assay coverage (ADR-0031 — one row per subtype, per assay, with `both`)

Labelling resource: **DepMap 24Q4 `Model.csv`, column `OncotreeSubtype`** (ADR-0032).

| Labelled subtype | `n_lines` labelled | `n_patients` | in CRISPR matrix | in expression matrix | **in BOTH** |
|---|---|---|---|---|---|
| `CIC-DUX4 Sarcoma` | **3** | **2** | **0** | 3 | **0** |
| Ewing subtypes | **51** | **45** | **27** (26 patients) | 24 | **17** (per Sim 40) |
| all lines | 2,105 rows | — | 1,178 | 1,673 | — |

⚠⚠ **`n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix — re-verified in this script by set
intersection over all 1,178 matrix lines, declared BEFORE Arm A was read.** Every CRISPR-derived
number in this sim is therefore an **Ewing-proxy P1** number and **Arm A cannot speak for the CIC
branch.**

## 3. Per-line label cross-check against a second resource (ADR-0032, mandatory for `n ≤ 5`)

| DepMap `ModelID` | DepMap name | RRID | DepMap `OncotreeSubtype` | Cellosaurus (read 2026-12-30 / carried) | Agreement |
|---|---|---|---|---|---|
| `ACH-000772` | TE 441.T | `CVCL_1754` | `CIC-DUX4 Sarcoma` | **Rhabdomyosarcoma** (14Y, African American, connective tissue) | ⚠ **DISAGREE** |
| `ACH-002795` | NCC-CDS1-X1-C1 | `CVCL_YL54` | `CIC-DUX4 Sarcoma` | **CIC-DUX4 sarcoma** (NCIt C165663); 29Y; *first*-generation xenograft; CIC-DUX4 fusion variant cited to PMID 28680140 | **AGREE** |
| `ACH-002796` | NCC-CDS1-X3-C1 | `CVCL_YL55` | `CIC-DUX4 Sarcoma` | **CIC-DUX4 sarcoma** (NCIt C165663); 29Y; *third*-generation xenograft | **AGREE** |

**The permitted sentence is used throughout and no other:** *"the 3 lines DepMap 24Q4 `Model.csv`
labels `CIC-DUX4 Sarcoma`, one of which Cellosaurus labels Rhabdomyosarcoma under the same RRID, and
for which DepMap's own fusion table carries a `CIC--DUX4` junction call."*
**This sim does not write that `TE441T` is a CIC-DUX4 line and does not write that it is not.**
Every CIC-branch figure is reported **with and without** it. An **absent** fusion call is read as very
nearly nothing (`ACH-002795`, published CIC-DUX4 in PMID 31898195, carries **no** CIC call in DepMap's
filtered fusion table — a demonstrated false negative; ADR-0032).

### 3a. ⭐ NEW THIS SESSION — night 19 priority 8, partly discharged

| Line | Resource(s) carrying it | Result |
|---|---|---|
| **`NCC-CDS2-C1`** | **Cellosaurus `CVCL_YL70`** (read live 2026-12-30T05:33:34Z) **+** the GEO submitter of GSE248116 | **A FIFTH CIC-DUX4-labelled line.** Cellosaurus labels it **`CIC-DUX4 sarcoma`** (NCIt **C165663**) and records a **`CIC + DUX4` gene-fusion sequence variant cited to PMID 31898195**, Japanese, NCC sarcoma cell line panel, doubling ~28 h. ⚠ It is **NOT** flagged *"Part of: Cancer Dependency Map project"* — consistent with its absence from `Model.csv`. **TWO independent providers agree on the label, and one of them carries the junction.** |
| **`IB120`** | the GEO submitter of GSE60740 **only** | **Cellosaurus returned `numFound: 0`** — the line is **not in Cellosaurus at all**. ⚠ **A COVERAGE GAP, never a disagreement and never a refutation** (ADR-0026). Its label still rests on **one provider**. **Searched: Cellosaurus (`id:"IB120"`). NOT searched: Cell Model Passport, ATCC, DSMZ, the source publication's own methods.** |

**Consequence for independent units (ADR-0033), stated carefully.** `GSE248116`'s two lines are
**`CDS1` and `CDS2`** — which are **two distinct Cellosaurus entries with separate accessions, separate
establishment publications (PMID 28680140 vs 31898195) and no recorded derivation relationship between
them.** DepMap's two NCC lines, by contrast, are `NCC-CDS1-**X1**-C1` and `NCC-CDS1-**X3**-C1`, i.e.
**first- and third-generation xenograft passages of the SAME case** under one `PatientID`.
**So `n_lines = 2` in GSE248116 is presumptively `n_patients = 2`, which is BETTER than DepMap's
3 lines / 2 patients — but `n_patients = 2` is INFERRED FROM LINE PROVENANCE, NOT ESTABLISHED:
`GSE248116` carries no patient identifier at all** (a resource gap, not a zero) **and Cellosaurus does
not publish patient identity.**

## 4. Sample-level reads performed BEFORE any series was named as evidence (ADR-0038)

| Accession | What the SAMPLE TITLES say | Consequence |
|---|---|---|
| **GSE248116** (n = 10, GPL16791, RNA-Seq) | **4 samples are a dGBP1 p300-DEGRADER arm** (`CDS2_Degrader_Exp_A/B`, ±`100_mM`, characteristic `treatment: dGBP1 P300 degrader from MedChemExpress` / `DMSO`) — **NOT a fusion knockdown.** 6 samples are `CDS1`/`CDS2` × `CIC_DUX4_KDQ` / `KDS` / `CTRL`, one replicate each. | **The 4 degrader samples are EXCLUDED from Arm D.** The fusion-knockdown design is **4 contrasts over 2 lines**, and the sim says so rather than reporting "n = 10". |
| **GSE295624** (n = 9, GPL24676, RNA-Seq) | `293T, empty vector ×3` / `293T, HA-CIC(ex20)::NUTM1(ex6) ×3` / `293T, HA-CIC::DUX4 ×3`. Series PMIDs on the record: **40463157, 41575738 — both UNREAD.** | Gain-of-function arm. ⚠ **The supplementary matrix columns are `A1-3`/`B1-3`/`D1-3` and the SOFT file does NOT state which letter is which group** — the mapping is established by the pre-registered positive-control gate, not assumed. |
| **GSE60740** (GPL17811, array) | Six `IB120` samples: `CIC-DUX4 shRNA_1` ×2 reps, `shRNA_2` ×2 reps, `empty vector` ×2 reps. | Arm D-ii. **4 knockdown columns vs 2 empty-vector columns**, aggregated by `median` (declared). |

## 5. Platform / assay names, written out

- DepMap 24Q4 **CRISPR** = `CRISPRGeneEffect.csv`, **Chronos** gene effect. DepMap 24Q4 **expression** =
  `OmicsExpressionProteinCodingGenesTPMLogp1.csv`, log2(TPM+1).
- **GSE248116** = RNA-Seq, **GPL16791** (Illumina HiSeq 2500).
- **GSE60740** = *expression profiling BY ARRAY*, **GPL17811**. ⚠ **GPL17811 carries NO gene-symbol
  column** (`ID` / `ENTREZ_GENE_ID` / `Description` / `SPOT_ID`); symbols were mapped **via Entrez ID
  taken from the DepMap column headers** (`WEE1 (7465)`), an identifier already held in this session.
- **GSE295624** = RNA-Seq, **GPL24676** (NovaSeq 6000); the matrix is **submitter-supplied logCPM** and
  the submitter's own prior/offset is **UNKNOWN** — declared as a limitation, not absorbed.
- **GDSC1 / GDSC2** = fitted dose-response, release **27Oct23**; `LN_IC50` is the fitted quantity used.

## 6. Grounding

`python scripts/openmed_ner.py --team v3-synthetic-lethality --text-file entities.txt --format tsv`
→ **exit 0**, **146 rows** in `grounding.tsv`. No score was invented anywhere. Coverage notes are in
`RESULTS.md` §8.

## 7. Not used, and why

- **`research_models.py`** — **NOT RUN at lead level. A deliberate choice, not an exit-3 failure.** The
  night's reading list was four papers named by two specialists from NCBI reads; reranking adds nothing
  below that threshold, and night 19 recorded `entail` failing **in both directions in one night**.
- **`GSE223546`** (13 CIC-fusion CNS tumours, methylation) — **logged, not opened.** CNS not sarcoma,
  no in-series comparator, transfer unestablished.
- **`GSE248040`** (p300/H3K27ac ChIP, bigWigs) — **pre-registered for a future night, not run here.**
  See `RESULTS.md` §9.

---

## 8. EXTENSION F sources (TP53 status join, added same night, 2026-12-30)

| File | Source | Fetched | Bytes | Checksums | HTTP |
|---|---|---|---|---|---|
| `data/OmicsSomaticMutationsMatrixHotspot.csv` | `https://ndownloader.figshare.com/files/51065750` (DepMap 24Q4 Public, figshare article **27993248**) | **2026-12-30T06:06:18Z** | 4,210,723 | sha256 `6444ce819a28d4228ff7b748e309611c5830c551620d8d2c7f86052e2675e3d8` · md5 `a5aeb1deef897ead3c955c372148d840` | 200 |

⭐ **The md5 above equals figshare's own `computed_md5` for file 51065750**, read from
`https://api.figshare.com/v2/articles/27993248/files` in the same session — so the local object is
verified to be the served object by the provider's own digest, not only by self-consistency.

**Reused, NOT re-fetched today:**

| File | Location | Originally fetched | Provenance re-verified this run |
|---|---|---|---|
| `OmicsSomaticMutationsMatrixDamaging.csv` | `sims/14-ezh2-slfn11-chromatin-axis/data/` | **2026-12-20** (Sim 14) | ⭐ **md5 recomputed in-run = `cb20fdbe1cf3b9b0d8ed4f53e1f399b6` = figshare's `computed_md5` for file 51065747. A mismatch was coded as a HARD FAIL (`sys.exit(2)`), not a warning.** Sim 14's MANIFEST had recorded only a sha256; this run adds the provider-side digest match. |
| `Model.csv`, `GDSC2_fitted_dose_response_27Oct23.xlsx` | `sims/14-.../data/` | 2026-12-20 | unchanged; same objects as arms A–C of this sim |

**Figshare article listing** (`GET /v2/articles/27993248/files?page_size=500`, HTTP 200, 73 files) was
read live this session and is the source of both `computed_md5` values. ⚠ `GET /v2/file/51065750`
returns **HTTP 404** — the per-file endpoint is not public; the article-files endpoint is. Recorded so
the next run does not retry the 404 route.
