# Sim 43 — Data Manifest

**Access date:** 2026-12-27 · **Era B** · All checksums computed **in session from the bytes received**
(ADR-0027). **No checksum was copied from any landing page.**

---

## 1. Inputs

| File | Source | Accession / file ID | Bytes | sha256 (computed this session) |
|---|---|---|---|---|
| `Model.csv` | DepMap 24Q4 Public, figshare | article `27993248`, file `51065297` | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public, figshare | article `27993248`, file `51065489` | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |

Retrieved via `https://api.figshare.com/v2/articles/27993248` (HTTP 200) → per-file download URLs
(HTTP 200 for both). Cached under this sim's own gitignored `data/`.

**Both checksums match the values independently recorded in `sims/41-cdk-axis-branch-split/MANIFEST.md`,
`sims/40/MANIFEST.md`, `sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md` and
`sims/02-dependency-mining/MANIFEST.md`.** For `Model.csv` this is the **fifth independent
recomputation across five separate nights**, each from bytes received in that session.

**Provenance note:** the two files were downloaded fresh into this sim's own `data/` rather than read
from the cache in the `nightly-research` worktree, which was deliberately left untouched (the 1 AM
nightly run uses it). The matching checksums confirm the two copies are byte-identical.

| Secondary resource | Endpoint | Calls | Purpose |
|---|---|---|---|
| Cellosaurus | `https://api.cellosaurus.org/cell-line/<RRID>` | 3 (one per CIC-DUX4 line), read live 2026-12-27 | ADR-0032 label cross-check |

No whole file was downloaded from Cellosaurus, so **no sha256 is given for it**; the served content is
fingerprinted by the exact per-line URL, the accession returned, and the access date in §4.

---

## 2. Assay coverage (ADR-0031) — **one row per subtype, columns per assay**

| DepMap 24Q4 `OncotreeSubtype` | Lines **labelled** in `Model.csv` | With a row in the **24Q4 expression matrix** | With a row in the **24Q4 CRISPR matrix** | **Both** |
|---|---|---|---|---|
| `Ewing Sarcoma` | **51** | **24** (this run) | **27** (Sim 40 — **not read this run**) | **17** (Sim 40 — **not read this run**) |
| `CIC-DUX4 Sarcoma` | **3** | **3** (this run) | **0** (`L-D1-CRISPR-N0`, 0.99 — **not read this run**) | **0** |

**This run read the EXPRESSION matrix only.** No CRISPR gene-effect value was loaded and **no
expression↔CRISPR join was made anywhere**, so `n_both` is **undefined for every claim in this sim**
rather than omitted — there is no cross-assay claim for it to qualify. The CRISPR column above is
reproduced from Sim 40 and `L-D1-CRISPR-N0` as standing context and was **not recomputed here**.

Consequences that still bind: 17 of the 51 lines DepMap labels `Ewing Sarcoma` have **neither** assay;
the expression (24) and CRISPR (27) Ewing cohorts **share only 17 lines**; and the CIC-DUX4 branch has
**`n = 0` CRISPR**, confirmed in a second resource (Cell Model Passport `SIDM01173`:
`"crispr_ko_available": false`). **Every CRISPR number anywhere in this repository remains an
Ewing-proxy P1 number.**

---

## 3. Cohort membership

**CIC-DUX4 branch (n = 3 lines, n = 2 patients — see §4):**
`ACH-000772` / `TE441T`, `ACH-002795` / `NCCCDS1X1C1`, `ACH-002796` / `NCCCDS1X3C1`.

**Ewing branch (n = 24 with expression, of 51 labelled).** Enumerated in `sim43_per_gene.csv` provenance
and reproducible from `Model.csv` + the expression matrix index by the filter in `run_sim43.py`:
`OncotreeSubtype == "Ewing Sarcoma"` ∧ `ModelID ∈ expression.index`.

---

## 4. Label cross-check (ADR-0032) — **per line, agreement included**

ADR-0032 requires every member of a branch with `n ≤ 5` to be cross-checked against a second resource by
RRID, with the result recorded **per line, agreement included**. Read live 2026-12-27.

| DepMap `ModelID` | Name | RRID | **DepMap 24Q4 `Model.csv`.`OncotreeSubtype`** | **Cellosaurus `DI` field** | **Agree?** | DepMap `PatientID` | Cellosaurus sex / age |
|---|---|---|---|---|---|---|---|
| `ACH-000772` | `TE 441.T` | `CVCL_1754` | `CIC-DUX4 Sarcoma` | `NCIt; C3359; Rhabdomyosarcoma`<br>`ORDO; Orphanet_780; Rhabdomyosarcoma` | **NO — CONFLICT** | `PT-nDp3Xt` | Female, 14Y |
| `ACH-002795` | `NCC-CDS1-X1-C1` | `CVCL_YL54` | `CIC-DUX4 Sarcoma` | `NCIt; C165663; CIC-DUX4 sarcoma` | **YES** | `PT-5JIQX7` | Female, 29Y |
| `ACH-002796` | `NCC-CDS1-X3-C1` | `CVCL_YL55` | `CIC-DUX4 Sarcoma` | `NCIt; C165663; CIC-DUX4 sarcoma` | **YES** | `PT-5JIQX7` | Female, 29Y |

**Agreement: 2 of 3 lines.** The conflict on `CVCL_1754` is the one night 16 found and is **reproduced
here independently and live**, under two separate terminologies (NCIt and Orphanet). Night 16 put it to
a pre-registered discharge criterion and it fired **in DepMap's favour** — DepMap's own filtered fusion
table carries `ACH-000772` → `CIC--DUX4` (9 junction reads, 20 spanning fragments). **"Discharged" is
weaker than "resolved":** that check sits inside the disputed resource, so it is not independent of it,
and **Cellosaurus has not been shown wrong.**

⚠ **The branch is 3 LINES but 2 PATIENTS.** `ACH-002795` and `ACH-002796` share DepMap `PatientID`
`PT-5JIQX7`, and Cellosaurus independently reports both as Female / 29Y — two culture lines off the X1
and X3 xenograft passages of a single case. **So every "3/3 CIC-DUX4 lines" statement in this lane is
biologically "2/2 patients".** Recorded as a **candidate ADR-0033**, not asserted as a standing rule.
Reassuringly, the two lines the resources **agree** on are the two from the **non-contested** patient, so
that patient contributes the majority of the branch; `RESULTS.md` states for each verdict whether it
survives dropping `TE441T`.

⚠ **Standing by-product (night 16), still binding:** the same DepMap fusion table has **no CIC call for
`ACH-002795`**, which PMID 31898195 founds as patient-derived CIC-DUX4 — a filtered short-read fusion
table demonstrably misses a real CIC::DUX4 junction inside this branch (PMID 24950227). **Read a positive
fusion call as support and an absent one as very nearly nothing**, and never run that criterion in
reverse to cast doubt on a line's label.

**Searched / not searched (ADR-0026):** searched — DepMap 24Q4 `Model.csv`; Cellosaurus REST API (3
lines, live). **Not searched this run** — Cell Model Passport (searched night 16: `SIDM01173`
`"crispr_ko_available": false`), ATCC catalogue, the founding publications for `CVCL_YL54` / `CVCL_YL55`,
BioGRID ORCS, GEO, bioRxiv. **No claim is made that no further resource exists.**

---

## 5. Declared free choices (ADR-0030) — all stated in `run_sim43.py` **before** the computation

| Choice | Value | Calibration anchor |
|---|---|---|
| Group central tendency | **`median`** over lines, **both** branches | identical to Sims 40 and 41, so figures are comparable |
| Contrast statistic | **arithmetic difference of medians** on native `log2(TPM+1)` | the matrix is already log-transformed |
| **Pseudocount** | **NONE** — and **no fold change is computed anywhere** | ADR-0030 / night-11 `L-RC-PSEUDOCOUNT` clarification: a pseudocount is part of the contrast statistic, so a run using one computes a **different quantity** |
| Panel statistic | **`median`** of the per-gene CIC-DUX4 medians | second aggregation, declared because ADR-0030 requires both |
| Rank statistic | per gene, `n_CIC_below_Ewing_median` out of 3 | the ADR-0029 primitive |
| EXPRESSED bar | `log2(TPM+1) ≥ 1.0` (≥ 1 TPM) | unchanged from Sims 29, 32, 34, 36, 40, 41 |
| Assay detection floor | `log2(TPM+1) ≤ 0.1` | DepMap reports undetected as exactly `0.0`; 0.1 leaves one bin |
| Values at/below the floor | reported verbatim, counted, **excluded from no statistic**; never imputed, dropped or pseudocounted | all statistics are additive on the log scale |
| Branch-absence bar | all 3 CIC lines **<** Ewing median **and** CIC median **<** expressed bar | unchanged from Sims 40/41 |
| **Specificity bar** | branch-absence is informative only if **≤ 11 of 24** Ewing lines are also below the expressed bar — **sited on an ABSOLUTE threshold, never on the comparator's max/min** | night-16 threshold disclosure 19: a prevalence criterion sited on an extremum is pinned at 1/24 under leave-one-out and cannot fail |
| Housekeeping control | **0 of 5** may meet the branch-absence bar | nights 9, 40, 41, where 0/5 did |

**No statistical test is run and no p-value is computed or quoted.** At 24-vs-3 the attainable one-sided
floor is p ≈ 3.4 × 10⁻⁴, which denotes complete separation rather than a probability (ADR-0029).

---

## 6. Environment

| | |
|---|---|
| Interpreter | `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`, **Python 3.13.18** (worktrees use the main checkout's venv) |
| Invocation | `python -I run_sim43.py` (isolated mode — the inputs are downloaded data) |
| Libraries | `pandas`, plus stdlib `hashlib` / `json` / `pathlib` |
| Toolchain re-verification (ADR-0027) | **not applicable — nothing was installed into the shared venv this session** |

---

## 7. Grounding (§5)

**Status: RUN** (not skipped). `scripts/openmed_ner.py --check` → exit 0, all 9 model weights cached.
Grounded with `--team v4-lead` (immune entities + surface targets) over the 45 entities in
`entities.txt`; output in `grounding.tsv` (57 rows), exit 0.

**Recognized: 42 of 45.** ⚠ **Not returned as a span by any model in the `v4-lead` team: `MICB`, `PVR`,
`CD276`.** All three are real HGNC symbols appearing in the DepMap 24Q4 expression matrix (which is how
they were read), so this is a **gap in NER span coverage, not a doubt about the entities.** Recorded
rather than silently dropped, and **no score is invented for them.**

**Grounding is not fact-checking** (§5): it confirms these are recognized biomedical terms. It cannot
tell you a trial closed, an approval was withdrawn, or an antibody failed — that is `docs/09` — and it is
not an evidence tier.
