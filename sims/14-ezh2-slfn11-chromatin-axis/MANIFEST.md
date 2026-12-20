# Sim 14 — Data MANIFEST

**Access date: 2026-12-20.** Interpreter `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`
(worktrees have no venv of their own). Egress verified at session start: `eutils.ncbi.nlm.nih.gov`,
`clinicaltrials.gov/api/v2`, `rest.uniprot.org`, `huggingface.co`, `www.ncbi.nlm.nih.gov/geo`,
`api.fda.gov`, `www.accessdata.fda.gov`, `rest.ensembl.org`, `www.encodeproject.org`,
`cog.sanger.ac.uk`, `ndownloader.figshare.com` → HTTP 200. **`depmap.org/portal/api/*` → bot-verification
interstitial (not usable programmatically)** — see "Downloads that failed" below.

All raw downloads are cached under this sim's own `data/` (gitignored per `.gitignore:5`).

## 1. DepMap 24Q4 Public — figshare article 27993248

Same release and the same two file hashes as `sims/02-dependency-mining/MANIFEST.md`, which is an
independent provenance cross-check: `Model.csv` and `CRISPRGeneEffect.csv` reproduce that sim's
sha256 exactly.

| File | figshare file id | bytes | sha256 |
|---|---|---|---|
| `Model.csv` | 51065297 | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `CRISPRGeneEffect.csv` | 51064667 | 428,678,699 | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | 51065489 | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `OmicsSomaticMutationsMatrixDamaging.csv` | 51065747 | 147,655,356 | `1b33be5c3bebf30f52421384e268016afbd5e2257b75d65cfe2c09e21daba0f9` |
| `OmicsFusionFiltered.csv` | 51065693 | 11,409,659 | `4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6` |

Download base: `https://ndownloader.figshare.com/files/<id>`.
Units: expression is **log2(TPM+1)**; CRISPR gene effect is **Chronos**, 0 ≈ no effect,
−1 ≈ median common-essential.

**Release currency, checked not assumed.** A figshare title search (`:title: DepMap`, 2026-12-20)
returns **24Q4 Public (2024-12-10) as the newest release indexed on the public figshare API**.
`Chronos parameters (Public 26Q3)` (article 35199892, 2026-12-02) proves newer releases exist, but
they are published on figshare+ and are not reachable through the public search or
`depmap.org/portal/api`. **24Q4 is therefore the newest DepMap release obtainable in this
workspace, not the newest that exists** — recorded as a limitation, not worked around.

### Cohorts as DepMap labels them (no hand-curation)

| Cohort | `OncotreeSubtype` | n with expression | n with CRISPR |
|---|---|---|---|
| Ewing sarcoma | `Ewing Sarcoma` | 24 | — |
| CIC-DUX4 sarcoma | `CIC-DUX4 Sarcoma` | 3 (`TE441T`, `NCCCDS1X3C1`, `NCCCDS1X1C1`) | — |
| round-cell family (both) | — | 27 | 27 |
| Small-cell lung cancer (Gardner's comparator) | `Small Cell Lung Cancer` | 59 | — |
| pan-cancer denominator | all | 1,673 | 1,103 (joined to expression) |

## 2. GDSC release 8.5 — fitted dose response

| File | bytes | sha256 |
|---|---|---|
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | 29,353,210 | `837b0686500fde75179e490de08f034abd9f882d8b0253d637bafe83e156dafd` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | 21,330,376 | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| `screened_compounds_rel_8.5.csv` | 46,414 | `d3cbb8b595980b36bf92d54af1da1dd995d2e2ce624c7cc70aacf2a754dce782` |

Base: `https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/`.
Joined to DepMap on `SANGER_MODEL_ID` ↔ `Model.csv:SangerModelID`.
575,197 measurements → **425,826 after the join to DepMap SLFN11 expression, over 717 cell lines and
542 compounds.**

`openpyxl 3.1.5` was installed into the repo venv in this session to read the GDSC `.xlsx` files
(pandas has no other Excel engine available here). No other dependency changed.

## 3. ENCODE histone ChIP-seq — replicated peaks, GRCh38

Fetched by `fetch_encode.py`; machine manifest in `data/encode_manifest.json`, failures in
`data/encode_failures.json`.

| Biosample | Mark | Experiment | File | Output type | bytes |
|---|---|---|---|---|---|
| A673 (Ewing, EWSR1-FLI1) | H3K27me3 | ENCSR747BYL | ENCFF741EBK | replicated peaks | 2,395,805 |
| A673 | H3K4me3 | ENCSR435FGK | ENCFF404PIP | replicated peaks | 748,559 |
| A673 | H3K27ac | ENCSR714TJD | ENCFF979ACW | replicated peaks | 1,533,083 |
| SK-N-MC (Ewing) | H3K4me3 | ENCSR287VPM | ENCFF163LYZ | replicated peaks | 1,612,278 |
| SK-N-MC | H3K27ac | ENCSR835MMN | ENCFF490ICV | replicated peaks | 2,272,509 |

sha256 for each file is in `data/encode_manifest.json`.

**Recorded failure (not worked around):** `SK-N-MC / H3K27me3 — no released ENCODE experiment`.
**A673 is the only round-cell sarcoma line in ENCODE with H3K27me3**, which is the single largest
limitation on Part C. **No CIC-DUX4 line has any ENCODE histone ChIP-seq.**

Gene coordinates come from **Ensembl REST `lookup/symbol/homo_sapiens`, GRCh38** (live, 2026-12-20) —
not hard-coded. Promoter window = **TSS ± 2,000 bp**, strand-aware.

## 4. Downloads that failed, and what they would have answered

| Wanted | Why | Outcome |
|---|---|---|
| **PRISM Repurposing** (DepMap) secondary screen | contains **melphalan, bendamustine, carmustine** — *direct-acting* alkylators, which is exactly what the K-D alkylator test needs and GDSC lacks | **NOT OBTAINED.** `depmap.org/portal/api/download/files` and `/portal/download/api/downloads` both return a JS bot-verification interstitial (HTTP 200, HTML); the dataset is not on the public figshare API (`:title: PRISM Repurposing` and `:title: Repurposing Public` return no DepMap article). **This is the named blocker on closing FH-V.1.** |
| DepMap 25Q*/26Q* | newer dependency and expression calls | **NOT OBTAINED** — figshare+ only (see §1). |

## 5. Literature anchor — verified live against NCBI E-utilities, 2026-12-20

| PMID | Source | Role in this sim |
|---|---|---|
| **28196596** | Gardner EE et al., *Cancer Cell* 2017;31(2):286–299 — "Chemosensitive relapse in small cell lung cancer proceeds through an EZH2-SLFN11 axis" | **the hypothesis under test.** Verified on night 1 (`era-b-citation-verification-2026-12.md`, claim C4, cleanest pass in the set). Era-B's one mechanism spine that cleared the ADR-0020 gate. Established in **SCLC**; this sim asks whether it transfers. |

No other citation is load-bearing in this sim: Parts A–E are measurements on the datasets above.

---
*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing
or treatment recommendation.*
