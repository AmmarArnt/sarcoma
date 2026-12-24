# Sim 25 — data manifest

**Access date: 2026-12-24** (night 8). Research simulation only — not medical advice, not a testing or
treatment recommendation, and **not an assessment of any individual's supplement use** (`SCOPE.md`).

## Sources

| Source | Version / accession | What was taken | Access |
|---|---|---|---|
| **DepMap** Public | **24Q4** | `CRISPRGeneEffect.csv` (1,178 lines), `OmicsExpressionProteinCodingGenesTPMLogp1.csv` (1,673 lines × 19,193 genes), `Model.csv` | **reused in place from Sim 14's cache**, not re-downloaded |
| **GDSC** | release **8.5** (`27Oct23`) | `GDSC1`/`GDSC2` fitted dose response, `screened_compounds_rel_8.5.csv` | reused in place from Sim 14's cache |
| **GEO GSE291060** | series supplementary processed files | `salmon.merged.gene_counts.tsv.gz` (63,086 genes × 164 samples), `sample_metadata.tsv.gz` | **downloaded 2026-12-24**, whole files, sha256 below |
| **Ensembl REST** | live | HGNC symbol → ENSG stable ID for all 31 Part-C panel genes, **resolved at run time, nothing hardcoded** | 2026-12-24, `rest.ensembl.org/xrefs/symbol/homo_sapiens/<symbol>` |
| **ClinicalTrials.gov** API v2 | live | overall status, phase, conditions and last-update date for 5 NCTs; 4 zero-result sarcoma queries | 2026-12-24 |
| **NCBI E-utilities** | live | `esummary`/`efetch` for 5 PMIDs, including the full abstract of PMID 43161291 | 2026-12-24 |

### sha256 — recomputed in this session, so this file asserts bytes this run actually read

| File | sha256 |
|---|---|
| `Model.csv` | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `CRISPRGeneEffect.csv` | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` |
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | `837b0686500fde75179e490de08f034abd9f882d8b0253d637bafe83e156dafd` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| `screened_compounds_rel_8.5.csv` | `d3cbb8b595980b36bf92d54af1da1dd995d2e2ce624c7cc70aacf2a754dce782` |
| `GSE291060_salmon.merged.gene_counts.tsv.gz` | `dc91c7e2eb957c10c496244f38195c5e326540d826376d8b80f0d8f3d038e564` |
| `GSE291060_sample_metadata.tsv.gz` | `fc866534426ee2e187e4c2a2b1312f0076a0941fb2545bc832065a0113bc70f8` |

The six DepMap/GDSC checksums **reproduce Sim 14's and Sim 23's manifests exactly**, which is the point
of recomputing them.

**URLs (exact objects read):**
`https://ftp.ncbi.nlm.nih.gov/geo/series/GSE291nnn/GSE291060/suppl/GSE291060_salmon.merged.gene_counts.tsv.gz`
and `…/GSE291060_sample_metadata.tsv.gz`

## Method notes that bear on interpretation

- **Part A's general-sensitivity baseline.** `ln(IC50)` is z-scored **per drug across all lines**, then
  each line's **median z across every drug it was screened against** is its general sensitivity
  (GDSC1: 378 drugs × 968 lines, median 330 drugs per line; GDSC2: 286 × 967, median 270). The
  residualised daporinad z is `z − general_sensitivity`. Compounds enter the selectivity ranking only
  with ≥5 round-cell and ≥50 non-round-cell lines.
- **Part C normalisation:** CPM + log1p on the **full 63,086-gene library**, not the panel.
  **The housekeeping drift this leaves is reported, not assumed away** — `GAPDH` +0.42 and `ACTB` +0.39
  across the dose gradient, which is why `IDO1`'s +0.80 is discounted in `RESULTS.md` §3.
- **Washout samples are excluded from Part C.** dTAG washout restores fusion activity, so a washout
  sample is not a fusion-low condition; 60 of 144 treated samples are on-treatment with `days_washout == 0`.
- **No multiple-testing correction** is applied across the ~60 gene-level tests in Parts B and C.
  Conclusions rest on effect size, direction and separation. Where a p-value is at its combinatorial
  floor (the n = 24 vs 3 driver split, p = 3.4 × 10⁻⁴) that is stated.
- **Statistical floor, Part A/B:** 21 and 16 round-cell lines in GDSC, 27 in DepMap, **3 CIC-DUX4 lines**.
- **Symbol resolution fails loudly.** If the Ensembl REST API cannot be reached, Part C exits rather than
  falling back on a remembered identifier (golden rule 1). All 31 resolved; all 31 found in the matrix.
- **Pre-registration order.** `run_sim25.py`'s criteria were fixed before it ran. `run_sim25_partC.py` was
  written **after** Part B ran and **before** Part C ran, and its docstring states why — Part B's K-25-D1
  result required reading PMID 43161291's abstract, which showed Part B could not adjudicate the paper.
  **Part C is a new pre-registration, not a post-hoc re-slice of Part B.**
- **Two post-hoc checks are labelled as such in `RESULTS.md`:** the A673-representativeness check (§3) and
  the Ewing-vs-CIC-DUX4 driver split (§4). Neither was pre-registered; both are reported because the
  first could have invalidated Part C and the second corrects a register claim.

## Grounding

`python scripts/openmed_ner.py --team v1-lead --text-file entities.txt --format tsv > grounding.tsv`
— exit 0, **44 of 45 entities recognised**. The one miss is **`QPRT`**, which the `v4-lead` team's models
*did* recognise in Sim 24's run. Recorded, not scored around; grounding is name recognition, never
fact-checking.

## Outputs

`partA_general_sensitivity.csv` · `partA_GDSC1_selectivity_ranks.csv` ·
`partA_GDSC2_selectivity_ranks.csv` · `partB_kynurenine_pathway.csv` · `partB_dependency.csv` ·
`partB_kmo_by_driver.csv` · `partC_dose_response.csv` · `partC_per_dose.csv` ·
`sim25_verdict.json` · `sim25C_verdict.json` · `run_log.txt` · `run_log_partC.txt`
