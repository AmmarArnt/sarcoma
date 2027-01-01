# Sim 58 — MANIFEST

**Lane:** V3 Hot-Patching · **Night:** 22 · **Date:** 2027-01-01 · **Model:** `claude-opus-5`
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (run with `-I`)

## Data sources — NOTHING WAS FETCHED

**No network access of any kind was made by this simulation.** Both inputs were already on disk in this
repository, cached by Sim 14 (night 5) and re-used in place. Night 21 §9 priority 2 records this
explicitly: *"THE DATA IS ON DISK AND NO FETCH IS NEEDED."*

| File | Release | Bytes | sha256 (RECOMPUTED from the bytes on disk in this run, not inherited) |
|---|---|---|---|
| `sims/14-ezh2-slfn11-chromatin-axis/data/Model.csv` | DepMap 24Q4 Public | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `sims/14-ezh2-slfn11-chromatin-axis/data/OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |

**Upstream provenance** (not re-verified this session — recorded as inherited, with its source named):
DepMap 24Q4 Public, figshare article 27993248, `Model.csv` = file 51065297,
`OmicsExpressionProteinCodingGenesTPMLogp1.csv` = file 51065489. Access date and original fetch are
Sim 14's (`sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md`). ⚠ A byte-identical copy of both files also
sits in `sims/47-ccnd2-driver-independence/data/`; the Sim 14 copies were used.

⚠ **Night 20 §8 item 10's candidate-ADR question — verifying a re-used remote object against the
repository's own published checksum — IS exercised here**: both sha256 values above were recomputed from
the bytes and compared against the values Sim 14's MANIFEST records. **They match.** This is the
figshare-`computed_md5`-style habit being exercised a second time, which night 21 recorded as not having
happened yet.

## Assay

**EXPRESSION ONLY.** `OmicsExpressionProteinCodingGenesTPMLogp1` is log2(TPM + 1). **No CRISPR, no
mutation, no copy-number and no fusion number is computed by this simulation** (ADR-0031: name the assay
that measured the cohort). The CIC-DUX4 branch has `n = 0` CRISPR, so no dependency figure could have
been produced here even if it had been wanted.

## Cohorts, with independent units (ADR-0033)

| Cohort | `OncotreeSubtype` in `Model.csv` | Labelled rows | Rows **with an expression row** | **`n_patients`** |
|---|---|---|---|---|
| CIC-DUX4 branch | `CIC-DUX4 Sarcoma` | **3** | **3** | **2** |
| Ewing comparator | `Ewing Sarcoma` | **51** | **24** | **23** |

**The three CIC-labelled models, enumerated:**

| `ModelID` | `StrippedCellLineName` | `PatientID` |
|---|---|---|
| `ACH-000772` | `TE441T` | `PT-nDp3Xt` |
| `ACH-002795` | `NCCCDS1X1C1` | `PT-5JIQX7` |
| `ACH-002796` | `NCCCDS1X3C1` | `PT-5JIQX7` |

⚠ **`ACH-002795` and `ACH-002796` share `PatientID` `PT-5JIQX7`.** `TE441T` carries `PT-nDp3Xt` and is
therefore **the entire second patient of the branch.** Dropping it would leave **2 lines from 1 patient**,
which is why the line is **not dropped** and why this is a *sensitivity* pass and not a deletion.

⚠ **The Ewing comparator is 24 expression lines / 23 patients, NOT the 51 labelled rows and NOT the
27-line CRISPR cohort** (ADR-0031). Every Ewing figure here is an **Ewing / P1** figure.

## Label provenance (ADR-0032) — stated in the permitted form

The 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, **one of which (`CVCL_1754`) Cellosaurus
labels Rhabdomyosarcoma (NCIt C3359) under the same RRID and Cell Model Passports labels
"Rhabdomyosarcoma" under `SIDM01173`**, and for which DepMap's own filtered fusion table carries a
`CIC--DUX4` junction call. **This simulation does not write that `TE441T` is a CIC-DUX4 line and does not
write that it is not.**

## Outputs

| File | Contents |
|---|---|
| `run_sim58.py` | the script, with the full pre-registration above the `=== RUN ===` banner |
| `sim58_with_and_without_te441t.csv` | 91 genes × the full with/without/LOO table |
| `sim58_reproduction_check.csv` | the 82 published-figure reproduction comparisons |
| `sim58_verdict.json` | machine-readable gate and criterion verdicts |
| `entities.txt` / `grounding.tsv` | NER grounding input and output |
| `RESULTS.md` | real numbers and honest limitations |
