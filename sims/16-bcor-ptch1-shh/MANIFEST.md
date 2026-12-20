# Sim 16 — Data MANIFEST

**Access date: 2026-12-20.** Interpreter `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`.

## Part 1 — cell lines

**DepMap 24Q4 Public** and **GDSC release 8.5**, read from **Sim 14's cache rather than re-downloaded**
(`sims/14-ezh2-slfn11-chromatin-axis/data/`, ~1.1 GB; `run_bcor_ptch1.py:data_path` looks in this sim's
own `data/` first and falls back to Sim 14's). File ids, byte counts and sha256 for every file are in
**`sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md` §1–2** and are not restated here. Files used:

| File | Used for |
|---|---|
| `Model.csv` | line annotation, `SangerModelID` for the GDSC join |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | SHH target and machinery expression |
| `OmicsSomaticMutationsMatrixDamaging.csv` | **BCOR / PTCH1 / SUFU damaging-alteration calls** |
| `GDSC1_fitted_dose_response_27Oct23.xlsx`, `GDSC2_…` | **vismodegib** (DRUG_ID 1033) and **cyclopamine** (DRUG_ID 17) dose response |

Genotype groups from DepMap damaging calls, over the 1,673 ∩ 1,929 lines with both matrices:
**BCOR-alt / PTCH1-WT n = 38 · PTCH1(or SUFU)-alt / BCOR-WT n = 39 · both n = 3 · neither n = 1,517.**

## Part 2 — primary tumours

| | |
|---|---|
| **Source** | cBioPortal public API, `https://www.cbioportal.org/api` |
| **Retrieved** | 2026-12-20 by `run_tumour_cohort.py` (cached to `data/cbioportal_shh_panel.json`, gitignored) |
| **Studies** | all **32** `*_tcga_pan_can_atlas_2018` studies. **Zero study failures** — the run's own failure list is empty, and every study returned both a `_mutations` profile and an mRNA z-score profile |
| **Mutation profile** | `<study>_mutations`, sample list `<study>_all`, genes **BCOR · PTCH1 · SUFU** |
| **Expression profile** | `<study>_rna_seq_v2_mrna_median_all_sample_Zscores` (fallback `_median_Zscores`), genes **GLI1 · HHIP · PTCH2 · GLI2 · SMO · PTCH1** |
| **Entrez ids, as resolved by the API (not assumed)** | BCOR 54880 · PTCH1 5727 · SUFU 51684 · GLI1 2735 · GLI2 2736 · HHIP 64399 · PTCH2 8643 · SMO 6608 |
| **Scope after the join** | **10,071 samples** with a defined SHH-core z-score across **32 studies**. Groups: neither 9,511 · BCOR-mut/PTCH1-WT 256 · PTCH1(or SUFU)-mut/BCOR-WT 231 · both 73 |

## Composite definition

`SHH_core` = mean over **GLI1, HHIP, PTCH2** — the least ambiguous direct SHH transcriptional targets.
**PTCH1 is excluded from the composite and reported separately**, because it is simultaneously a direct
target and one of the altered genes, so including it would build the genotype into the readout.

## Downloads and cohorts checked and found unusable — recorded, not worked around

| Checked | Result |
|---|---|
| cBioPortal studies of **SHH-driven** entities — `bcc_unige_2016` (n=293), `mbl_dkfz_2017` (n=491), `mbl_broad_2012`, `mbl_icgc`, `mbl_pcgp`, `mbl_sickkids_2016` | **mutations only — none has an mRNA profile.** This is the single reason the contrast cannot be completed: the cohorts with SHH-driven biology have no expression, and the cohorts with expression have no SHH-driven biology. |
| Rhabdomyosarcoma studies (`rms_nih_2014`, `rms_msk_2023`, `rms_msk_2026`, `soft_tissue_msk_2023`) | same — mutations only |
| GDSC SMO inhibitors | present but **inert in the tested range**: vismodegib IC50 above the top dose in **99–100%** of lines (top dose 10 µM, median AUC 0.974–0.976); cyclopamine 94% (16 µM, AUC 0.975) |

## Literature anchor — the claim under test

| PMID | Source | Role |
|---|---|---|
| **41419593** | chondrosarcoma organoids (n = 2) + xenograft — the origin of the BCOR-LOF → SHH → SMO-inhibitor node | **Carried forward as `[VERIFY]`** from `bcor-altered-therapeutics-2026-12.md` (night 3). **This sim did not re-verify it**, because the sim tests the node's generalisation rather than the paper's content. Treat the PMID as night 3 left it. |

---
*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing
or treatment recommendation.*
