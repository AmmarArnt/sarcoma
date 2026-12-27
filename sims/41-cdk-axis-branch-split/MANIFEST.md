# Sim 41 — Data MANIFEST

**Night 16, 2026-12-27.** Interpreter: `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`
(worktrees have no venv of their own).

## 1. DepMap 24Q4 Public — reused from cache, NOT re-downloaded

These are the files already cached by `sims/14-ezh2-slfn11-chromatin-axis/data/` (gitignored per
`.gitignore:5`), read **in place**. On this machine that cache lives in the night-15 worktree, so the
exact path read is recorded rather than assumed:

```
/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims/14-ezh2-slfn11-chromatin-axis/data
```

**Nothing was fetched from the network for the main run**, so there is no egress check to record for it
and no download that could have failed.

**Every sha256 below was recomputed in THIS session from the bytes on disk** (`run_log.txt` prints
them), and **both match `sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md` and `sims/40/MANIFEST.md`
exactly.** Those in turn match `sims/02-dependency-mining/MANIFEST.md`, so this is the **fourth
independent recomputation across four nights**. **No checksum was copied from a landing page**
(ADR-0027, golden rule 1).

| File | bytes | sha256 (recomputed 2026-12-27, night 16) |
|---|---|---|
| `Model.csv` | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |

Units: expression is **log2(TPM+1)**. **This sim reads no CRISPR gene-effect value at all** — not one
column of `CRISPRGeneEffect.csv` — so that file is not listed as an input of this run.

**Release currency, carried from Sim 14/40 and not re-checked tonight:** 24Q4 Public (2024-12-10) is the
newest release indexed on the public figshare API. Tonight's figshare query on article **27993248**
(HTTP 200) returned **73 files** and is recorded in §3. **24Q4 is the newest release obtainable here,
not the newest that exists** — a limitation, not worked around.

## 2. GDSC2 — downloaded THIS SESSION (the addendum only)

| Field | Value |
|---|---|
| **URL** | `https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/GDSC2_fitted_dose_response_27Oct23.xlsx` |
| **Access date** | 2026-12-27 |
| **HTTP** | 200 |
| **bytes** | 21,330,376 (matches the `content-range` total seen on the pre-flight range request) |
| **sha256** | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| **Provenance** | **Whole file downloaded; checksum computed in session from the bytes received. NOT copied from any landing page** (ADR-0027). |
| Sheets | one, `Sheet 1` |
| Columns | `DATASET`, `NLME_RESULT_ID`, `NLME_CURVE_ID`, `COSMIC_ID`, `CELL_LINE_NAME`, `SANGER_MODEL_ID`, `TCGA_DESC`, `DRUG_ID`, `DRUG_NAME`, `PUTATIVE_TARGET`, `PATHWAY_NAME`, `COMPANY_ID`, `WEBRELEASE`, `MIN_CONC`, `MAX_CONC`, `LN_IC50`, `AUC`, `RMSE`, `Z_SCORE` |

Cached under `sims/41-cdk-axis-branch-split/data/` (gitignored). **The column schema was inspected
before the addendum's criteria were declared; no value was read before declaration.** That inspection is
why the cohort rule does **not** use `TCGA_DESC`: it labels `A673`, a canonical Ewing line,
`UNCLASSIFIED`, so it would have silently dropped Ewing lines.

## 2b. DepMap 24Q4 `OmicsFusionFiltered.csv` — downloaded THIS SESSION (the fusion-discharge addendum only)

| Field | Value |
|---|---|
| **URL** | `https://ndownloader.figshare.com/files/51065693` (figshare article **27993248**, DepMap 24Q4 Public) |
| **Access date** | 2026-12-27 |
| **bytes** | 11,409,659 |
| **sha256** | `4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6` |
| **Provenance** | **Whole file downloaded; checksum computed in session from the bytes received. NOT copied from any landing page** (ADR-0027). |
| Rows / models | 50,008 call rows across **1,670** distinct `ModelID`s |
| Columns | `ModelID`, `FusionName`, `JunctionReadCount`, `SpanningFragCount`, `SpliceType`, `LeftGene`, `LeftBreakpoint`, `RightGene`, `RightBreakpoint`, `LargeAnchorSupport`, `FFPM`, `LeftBreakDinuc`, `LeftBreakEntropy`, `RightBreakDinuc`, `RightBreakEntropy`, `annots`, `CCLE_count` |

**This is the FILTERED call set.** The addendum therefore applied **no read-count threshold of its own**
— DepMap's filters are the threshold, and a second undeclared one would have made the lookup
unreproducible. `CIC` was matched as a **whole token** (split on `[-\s(){}\[\],;:/]+`) so that `CICP*`
paralogues and substring hits do not count.

## 3. Live API reads, 2026-12-27 (no file retained, so no checksum applies)

| Endpoint | HTTP | What it returned |
|---|---|---|
| `api.cellosaurus.org/search/cell-line?q=TE441T` | 200 | `TE 441.T`, `CVCL_1754`, disease **Rhabdomyosarcoma**, cross-refs incl. DepMap `ACH-000772`, GDSC `924248`, Cell_Model_Passport `SIDM01173`, PharmacoDB `TE441_T_1573_2019`, LINCS_LDP `LCL-1413`, Cosmic-CLP `924248`, ChEMBL-Cells `CHEMBL3308304` |
| `api.cellosaurus.org/search/cell-line?q=NCC-cDS1-X1-C1` | 200 | `NCC-CDS1-X1-C1` `CVCL_YL54` and `NCC-CDS1-X3-C1` `CVCL_YL55`, cross-refs **DepMap and Wikidata only** |
| `api.cellmodelpassports.sanger.ac.uk/models/SIDM01173` | 200 | `TE-441-T`; **`"crispr_ko_available": false`**, `"drugs_available": true`, `"expression_available": true`, `"proteomics_available": true`, `mutations_per_mb` 33.89, `ploidy` 2.0306 |
| `api.figshare.com/v2/articles/27993248` | 200 | DepMap 24Q4 Public file list: **73 files, none** matching prism / drug / repurposing / sanger / gdsc / ctrp / oncref |
| `www.cancerrxgene.org/api/cellline?search=TE441` | **410** | **BLOCK** — Gone |
| `pharmacodb.ca/api/v1/cell_lines?name=TE441_T_1573_2019` | 200 | **BLOCK** — an *"Under Maintenance"* page, not data |
| `score.depmap.sanger.ac.uk/api/model/SIDM01173` | **404** | not a valid endpoint; the Cell Model Passport route above is the one that answered |
| NCBI E-utilities via `scripts/pubmed_fetch.py` | 200 | PMIDs **38438376**, **35982377**, **33409716**, **37801505** and two negative line-name searches (§7b of `RESULTS.md`) |

**ADR-0026 phrasing applies to every "not found" above: these are claims about the search, never about
the world.** Sources named as **NOT SEARCHED**: LINCS_LDP `LCL-1413`, Cosmic-CLP `924248`, ChEMBL-Cells
`CHEMBL3308304`, BioGRID ORCS, GEO custom CRISPR screens, bioRxiv, the ATCC `CRL-7767` product record,
and the DepMap portal's own provenance notes.

## 4. Cohort coverage by assay (ADR-0031 — mandatory for every sim defining a cohort)

| Subtype | labelled in `Model.csv` | with DepMap expression | with DepMap CRISPR | with both | with a GDSC2 palbociclib row **and** DepMap expression | in the **filtered fusion-call** table | with a `CIC--DUX4` **call** |
|---|---|---|---|---|---|---|---|
| `Ewing Sarcoma` | 51 | **24** | 27 | 17 | **6** (`A673`, `SK-ES-1`, `CADO-ES1`, `MHH-ES-1`, `SK-PN-DW`, `TC-71`) | not enumerated by this run | n/a |
| `CIC-DUX4 Sarcoma` | 3 | **3** (`TE441T`, `NCCCDS1X1C1`, `NCCCDS1X3C1`) | **0** | 0 | **1** (`TE441T` / `SIDM01173`, **and its subtype label is contested** — `RESULTS.md` §7b/§7c) | **3 of 3** (247 / 9 / 10 call rows) | **2 of 3** — `TE441T` ✅, `NCCCDS1X3C1` ✅, **`NCCCDS1X1C1` ✗** |

**The fusion-call column is a fourth assay and is reported as one.** `NCC-CDS1-X1-C1` has **no**
CIC-involving call despite **PMID 31898195** reporting it as a patient-derived CIC-DUX4 line — a false
negative visible inside the file itself, consistent with PMID 24950227. **Ewing coverage of this table was
not enumerated**, so no Ewing-side `n_both` is asserted for it.

The 51 / 24 / 27 / 17 figures are carried from Sim 40's census and were not recomputed tonight. **The
last column is new tonight** and it is why the GDSC addendum's adequacy gate failed.

## 5. Genes requested

**36 requested, 36 present, 0 absent.** Panels (`core_cell_cycle`, `resistance_partners`,
`alt_node_cdk2_cdk9`), the five housekeeping controls and the four lineage controls are enumerated in
`run_sim41.py` **before** the computation.

## 6. Outputs

| File | What it is |
|---|---|
| `run_sim41.py` | main run; seven criteria and every free choice declared in the docstring **before** the computation |
| `addendum_sim41_specificity_evaluability.py` | **POST-HOC**, labelled post-hoc in the script, the JSON and `RESULTS.md`; changes no verdict |
| `addendum_sim41_gdsc_palbociclib.py` | **PRE-REGISTERED**; its adequacy gate **failed** and is reported as declared |
| `addendum_sim41_fusion_discharge.py` | **PRE-REGISTERED**; the label conflict's own discharge criterion. `K-41-F0` **PASS**, `K-41-F1` → **outcome (a)** |
| `run_log.txt`, `run_log_addendum.txt`, `run_log_gdsc.txt`, `run_log_fusion.txt` | full stdout of each run |
| `sim41_verdict.json`, `sim41_addendum_verdict.json`, `sim41_gdsc_verdict.json`, `sim41_fusion_verdict.json` | machine-readable verdicts |
| `RESULTS.md` | the write-up, with real numbers and honest limitations |
| `entities.txt`, `grounding.tsv` | OpenMed NER grounding (§5 of `CLAUDE.md`) |

## 7. Known defect in this run, recorded and NOT fixed (ADR-0025 §1)

`addendum_sim41_gdsc_palbociclib.py` **declared** a secondary, criterion-free descriptive statistic —
the full GDSC2 palbociclib panel distribution — but its early return on the failed adequacy gate
**precedes** that computation, so the declared statistic was never produced. **Recorded, not corrected**:
editing the script after the fact would break the provenance of the run that is being reported. A later
night that wants the panel distribution must run it as its own, separately labelled computation.
(GDSC's own `Z_SCORE` column is a panel-wide z and partially substitutes, but it is GDSC's statistic and
not this run's.)

*Night 16, 2026-12-27. Research simulation only — not medical advice, not a diagnosis.*
