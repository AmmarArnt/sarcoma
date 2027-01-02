# Sim 62 — MANIFEST

**Lane:** V1 Rate-Limiting · **Night:** 23 · **Date:** 2027-01-02 · **Model:** `claude-opus-5`
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (run with `-I`)

## Data sources — NOTHING WAS FETCHED

**No network access of any kind was made by this simulation.** Both inputs were already on disk in this
repository, cached by Sim 14 (night 5), and were read in place, read-only. Nothing was written into
`sims/14-*`.

| File | Release | Bytes | sha256 (**RECOMPUTED from the bytes on disk in this run**, not inherited) |
|---|---|---|---|
| `sims/14-ezh2-slfn11-chromatin-axis/data/Model.csv` | DepMap 24Q4 Public | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `sims/14-ezh2-slfn11-chromatin-axis/data/OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |

**Both values were compared in-run against the values Sim 14's and Sim 58's MANIFESTs record, and both
MATCH.** The comparison is clause (i) of the adequacy gate: had either differed, no criterion would have
been reported. This is the third exercise of the "verify a re-used local object against the repository's
own published checksum" habit (night 20 §8 item 10; Sim 58 was the second).

**Upstream provenance** (not re-verified this session — recorded as inherited, with its source named):
DepMap 24Q4 Public, figshare article 27993248, `Model.csv` = file 51065297,
`OmicsExpressionProteinCodingGenesTPMLogp1.csv` = file 51065489. Access date and original fetch are
Sim 14's (`sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md`). ⚠ A byte-identical copy of both files also
sits in `sims/47-ccnd2-driver-independence/data/`; the Sim 14 copies were used, as Sim 58 used them.

**One further file was read, as a reference and not as data:**
`sims/41-cdk-axis-branch-split/sim41_verdict.json` — the published figures this run reproduces against.
It is a repository artifact, not an external dataset, and no checksum is claimed for it.

## Assay (ADR-0031)

**EXPRESSION ONLY.** `OmicsExpressionProteinCodingGenesTPMLogp1` is **log2(TPM + 1)**. **No CRISPR, no
mutation, no copy-number and no fusion number is computed anywhere in this simulation.** The CIC-DUX4
branch has **n = 0 CRISPR lines**, so no dependency figure could have been produced here even if one had
been wanted, and **every Ewing figure below is an Ewing-proxy P1 figure**.

## Cohorts, with independent units (ADR-0029, ADR-0033)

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

⚠ **`ACH-002795` and `ACH-002796` share `PatientID` `PT-5JIQX7`** — re-verified from the bytes in this
run, as night 22 re-verified it. `TE441T` carries `PT-nDp3Xt` and is therefore **the entire second
patient of the branch.** Dropping it would leave **2 lines from 1 patient**, which is why the line is
**not dropped** and why this is a *sensitivity* pass and not a deletion.

⚠ **The 24 + 3 set is never pooled.** It is split by branch throughout (ADR-0029: pooled and unsplit, it
would be an Ewing / P1 claim).

## Label provenance (ADR-0032) — stated in the permitted form

The 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`, **one of which
(`ACH-000772` / RRID `CVCL_1754`) Cellosaurus labels Rhabdomyosarcoma (NCIt C3359) under the same RRID
and Cell Model Passports labels "Rhabdomyosarcoma" under `SIDM01173`**, and for which DepMap's own
filtered fusion table carries a `CIC--DUX4` junction call (Sim 41 fusion addendum).

> **This simulation does not write that `TE441T` is a CIC-DUX4 line and does not write that it is not.**
> The conflict is **UNRESOLVED**. Label-error confidence is **0.35** and **nothing in this run moves it**,
> because nothing in this run is evidence about the label — it is an arithmetic statement about what V1's
> published numbers would be if the line were removed.

⚠ Read with it the standing asymmetry (`CASE-BASELINE.md` §2 addendum): the same filtered fusion table
carries **no CIC-involving call at all** for `ACH-002795`, a line PMID 31898195 independently reports as
a patient-derived CIC-DUX4 line. **A positive fusion call is support; an absent one is very nearly
nothing.**

## Outputs

| File | Contents |
|---|---|
| `run_sim62.py` | the script, with the full pre-registration above the `=== RUN ===` banner |
| `sim62_per_gene.csv` | 37 genes × the full with/without/leave-one-out table |
| `sim62_reproduction_check.csv` | the 222 published-figure reproduction comparisons |
| `sim62_verdict.json` | machine-readable gate and criterion verdicts |
| `run_log.txt` | the full run transcript |
| `entities.txt` / `grounding.tsv` | NER grounding input and output (**exit 0**) |
| `entities_sentence_delimited.txt` / `grounding_sentence_delimited.tsv` | the **mitigation test** for the reproducible nested-span defect (§6 of `RESULTS.md`) |
| `RESULTS.md` | real numbers and honest limitations |
