# Sim 30 — data manifest

**Run date:** 2026-12-25 (night 10)

Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
recommendation.

## Nothing was downloaded this run

Sim 30 is a **reconciliation of two of this lane's own computations** and deliberately uses no
new data. Every input is the cache Sim 14 created on 2026-12-20 and Sims 23, 25 and 28 reused.
This is the point: if the inputs had changed, the reconciliation would mean nothing.

| File (all under `../14-ezh2-slfn11-chromatin-axis/data/`) | Source | Release | Bytes | sha256 |
|---|---|---|---|---|
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | `https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/` | GDSC **8.5** | 29,353,210 | carried from `sims/14-*/MANIFEST.md` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | `https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/` | GDSC **8.5** | 21,330,376 | carried from `sims/14-*/MANIFEST.md` |
| `Model.csv` | DepMap figshare | **24Q4** | 645,696 | carried from `sims/14-*/MANIFEST.md` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap figshare | **24Q4** | 506,628,654 | carried from `sims/14-*/MANIFEST.md` |

`sims/14-*/MANIFEST.md` records that the `Model.csv` and `CRISPRGeneEffect.csv` sha256 values
reproduce Sim 02's manifest exactly — an independent provenance cross-check that has now held
across six sims.

## Row and compound counts actually seen this run

| Arm | Rows | Compounds | Round-cell rows |
|---|---|---|---|
| GDSC1 | 333,547 | 378 | 8,319 |
| GDSC2 | 242,315 | 286 | 6,255 |

Eligibility for the selectivity scan (≥5 round-cell and ≥50 comparator lines per compound)
leaves **375** GDSC1 and **286** GDSC2 compounds — reproducing night 8's 375/286 exactly.

## Round-cell cohort definition

`OncotreeSubtype ∈ {"Ewing Sarcoma", "CIC-DUX4 Sarcoma"}`, unchanged from Sims 23/25/28 so the
reconciliation compares like with like. **ADR-0029 applies: this cohort is 24 Ewing + 3
CIC-DUX4 pooled**, and nothing in Sim 30 splits it — Sim 30 is not making an expression claim,
it is checking an estimator. The one branch-specific quantity it touches (TE441T, K-30-D1) is
reported as the single CIC-DUX4 line it is.

## Grounding

`grounding.tsv` — OpenMed NER, union of three teams, 2026-12-25. See the file header for the
per-entity recognition audit. `entities.txt` is period-separated (night-1 gotcha).
