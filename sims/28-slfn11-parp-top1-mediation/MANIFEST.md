# Sim 28 — data manifest

**Access date: 2026-12-24** (night 9). All inputs **re-used from `sims/14-ezh2-slfn11-chromatin-axis/data/`**
— nothing new was downloaded. Checksums are of the exact bytes Sim 14 received (originally retrieved
2026-12-20) and are reproduced here as an independent provenance cross-check.

`sims/*/data/` is gitignored; the files are not committed.

## Inputs

| File | Source | sha256 |
|---|---|---|
| `Model.csv` | DepMap Public 24Q4 (figshare API) | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap Public 24Q4 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | GDSC release 8.5 (`cog.sanger.ac.uk`) | `837b0686500fde75179e490de08f034abd9f882d8b0253d637bafe83e156dafd` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | GDSC release 8.5 | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |

## Cohorts as resolved this run

- **GDSC1**: 333,547 rows, **378 compounds**, 8,319 round-cell rows, 970 lines with a general-sensitivity
  estimate.
- **GDSC2**: 242,315 rows, **286 compounds**, 6,255 round-cell rows, 969 lines.
- **32 round-cell entries in `Model.csv`; 11 carry both a `SangerModelID` and a *SLFN11* value**, which is
  the cohort every GDSC×expression statistic here is computed on. This is the source of the *SLFN11*
  median discrepancy against Sim 14's 6.51 (n = 27 with expression) → **6.4578 here**.
- **Exactly ONE CIC-DUX4 line (TE441T) carries GDSC pharmacology, and only in GDSC2.** Every D1-branch
  statement in `RESULTS.md` rests on that single line.
- Niraparib and irinotecan are **absent from GDSC1**; ifosfamide is **absent from both arms**.

## Derived quantities, declared

- `z_within_drug` = per-compound z-score of `LN_IC50` across all screened lines.
- `gen_sens` = each line's mean `z_within_drug` across every compound it was screened against.
- `z_resid` = `z_within_drug − gen_sens` — night 8's general-sensitivity residualisation, reimplemented
  here. ⚠ **This reimplementation does NOT reproduce night 8's selectivity magnitudes (K-28-A0 FAILS);
  the discrepancy most likely originates in this term and was not reconciled.** Direction and rank order
  do reproduce.
- Mediation: ordinary least squares via `numpy.linalg.lstsq`, standard errors from
  `sigma^2 * pinv(X'X)`, two-sided t on `len(y) - 3` degrees of freedom. **No multiple-testing
  correction is applied across the 8 compound-arms.**
- Adequacy: `AUC` as supplied by GDSC; "inadequate" = median AUC >= 0.95 **or** >95% of lines at AUC >= 0.95.

## Live retrieval (perishable, date-stamped, no checksum by nature)

ClinicalTrials.gov API v2, accessed **2026-12-24** → `handoff/perishable-2026-12-24-night9.json`.
⚠ Searches used `pageSize=25` without `countTotal`: they establish **presence**, not exhaustive absence,
except the `PARP AND CIC-rearranged sarcoma` query which returned **0 rows**.

## Grounding

`grounding.tsv` — OpenMed NER, **24/24 entities recognised**, union of teams `v3-synthetic-lethality`,
`v1-lead`, `v4-lead`, with entities joined by `". "` per the night-1 gotcha (`docs/07`).
Grounding is **not** fact-checking.

## What no checksum covers

Nothing was read by remote range request in this sim, so ADR-0027's served-object-fingerprint rule does
not apply. Every byte used is a cached whole file with a checksum above.
