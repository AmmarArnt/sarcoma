# MANIFEST — Sim 42, GDSC2 assay inventory for V2 (Compiler Protection)

**Run:** night 16, 2026-12-27 · **Lane:** V2 · **Script:** `gdsc2_v2_inventory.py` ·
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (run with `-I`)

## What this sim is, and what it deliberately is not

It is a **provenance inventory**: which drugs relevant to V2's forward hypotheses are screened in GDSC2 at
all, and in how many models. **It computes no effect size of any kind.** No `LN_IC50`, `AUC` or `Z_SCORE`
value is read or reported; there is **no estimator, no threshold, no contrast and no pseudocount**, because
there is no statistic. A later night wanting a number from GDSC2 must declare its own estimator.

## Input — read-only, no new download

| Field | Value |
|---|---|
| Object | `GDSC2_fitted_dose_response_27Oct23.xlsx` (GDSC2 fitted dose response, **bulk release 8.5**) |
| Source URL | `https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/GDSC2_fitted_dose_response_27Oct23.xlsx` |
| Local path read | `sims/41-cdk-axis-branch-split/data/GDSC2_fitted_dose_response_27Oct23.xlsx` |
| Size | 21,330,376 bytes |
| **sha256** | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| Checksum provenance | **Recomputed in session on 2026-12-27 by this lane** (`shasum -a 256`), independently of the Sim 41 lane that downloaded it, and **matching**. **Not copied from a landing page** (ADR-0027). |
| Access date | 2026-12-27 |
| Download | **None by this sim.** The file was fetched by the Sim 41 lane the same night; this sim read the cached bytes read-only and wrote nothing into `sims/41-*`. |

**No whole-file download was performed by this sim, but a whole-file checksum IS given** — the bytes were
present locally and were hashed in session. There is no unexplained missing sha256.

## Free choices, declared in the script docstring BEFORE any value was read (ADR-0030)

| Choice | Declared value |
|---|---|
| Estimator | **None.** No aggregation and no contrast statistic is computed. |
| Thresholds | **None.** The sole operation is case-insensitive substring matching against a keyword list fixed in the docstring before the file is opened. |
| Pseudocount | **Not applicable** — no ratio or fold change is computed anywhere. |
| Detection floor | **Not applicable** — no dose-response value is read. |
| Cohort rule | **None applied, deliberately.** GDSC's `TCGA_DESC` labels **A673, a canonical Ewing line, `UNCLASSIFIED`**, so that field is not a usable cohort definition. No Ewing or CIC-DUX4 cohort is constructed here. |
| Adequacy gate, evaluated **FIRST** | The file must load and expose `DRUG_NAME`, `PATHWAY_NAME`, `SANGER_MODEL_ID`, or the inventory reports `BLOCKED` and prints nothing else. **PASSED.** |

## Assay coverage (ADR-0031)

**This sim defines no subtype cohort, so it has no per-subtype coverage table of its own to report, and it
reports no `n_both`** — every number it prints is single-assay by construction, which is why it is
reportable without one.

`n` as printed means **"distinct `SANGER_MODEL_ID` screened against that drug in GDSC2 release 8.5"** and
is **joined to no other assay**.

Carried for the reader's orientation, **computed by other sims and NOT recomputed here**:

| Subtype | DepMap expression | DepMap CRISPR | Both | DepMap-expr ∩ GDSC2-palbociclib | Source |
|---|---|---|---|---|---|
| Ewing sarcoma (51 DepMap-labelled) | 24 | 27 | **17** (17 with neither) | **6** | Sim 40 (ADR-0031); Sim 41 |
| CIC-DUX4 sarcoma | 3 | **0** | **0** | not computed | Sim 40 `K-40-E1`; corroborated in **Cell Model Passport `SIDM01173`** (`"crispr_ko_available": false` for TE-441-T), night 16 |

## Named blocks (ADR-0026) — searched, and not searched

**Searched and found absent:** GDSC2 release 8.5, all **286** drug names enumerated — **0 of 7 ferroptosis
keywords** (`RSL3`, `ML162`, `ML210`, `erastin`, `ferrostatin`, `liproxstatin`, `FIN56`).

**Named blocks carried from the Sim 41 lane, not re-derived by this sim:** `www.cancerrxgene.org/api/...`
→ **HTTP 410** · **PharmacoDB** (`pharmacodb.ca/api/v1/...`) → *"Under Maintenance"* page · **DepMap PRISM
and CTRP absent from all 73 files** of the 24Q4 Public figshare article **27993248** · PRISM JS-bot-gated.

**NOT searched by anyone this night:** LINCS_LDP · Cosmic-CLP · ChEMBL-Cells · BioGRID ORCS · GEO custom
screens · bioRxiv.

> **This manifest does not assert that no public ferroptosis screen exists.** It asserts that GDSC2 release
> 8.5 contains none, that four other named resources were blocked or absent, and that six were not searched.

## Outputs

`inventory-stdout.txt` (verbatim run output) · `RESULTS.md` · `entities.txt` · `grounding.tsv`
