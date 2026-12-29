# Sim 45 — ADR-0033 completion: the independent units of every cohort, per branch and per assay

**Night 18 · 2026-12-29 · run by the orchestrator in the main thread** so the two vector lanes could
spend their budget on reasoning. **Arm A and Arm B are PRE-REGISTERED** (kill criteria and both of
their outcomes written in `run_sim45.py`'s docstring before the computation). **Arm B2 is a repair of
Arm B, written after Arm B ran** and labelled as such everywhere.

> Research simulation. **Not medical advice, not a diagnosis, not about any individual** (`SCOPE.md`).
> This run produces **no evidence tier, no therapeutic claim and no ranking**. It is provenance: under
> ADR-0033's own terms it **challenges no result, requires no re-weighting, and retrofits no artifact.**

---

## 0. The one-paragraph version

Night 17 adopted ADR-0033 and then recorded, as a named gap rather than an implication, that it had
**not computed** whether the multi-row patients it found sit inside the 24-line expression or 27-line
CRISPR cohorts. They do. **`K-45-A1` FIRES.** The expression cohort is **24 rows but 23 patients**; the
CRISPR cohort is **27 rows but 26 patients**; the CIC-DUX4 expression cohort is **3 rows but 2
patients**. ⚠ **But the specific worry night 17 raised — that `L-V34-HLAB`, one of only two
`OWNER-READY` rows, rests on an `A673` that is one of five rows under one `PatientID` — is resolved
TONIGHT IN THAT FINDING'S FAVOUR: all four engineered A673 derivatives are in NEITHER matrix, so the
cohort contains exactly one A673 row.** The two patients that *do* contribute two rows each to the
assay cohorts are **two that night 17 never named**, and neither is an engineered derivative. The
derivative set that was visible to inspection is the one that does not matter; the duplicates that
matter are the ones a name-pattern scan cannot see.

---

## 1. Arm A — the census. `K-45-A1` **FIRES**

Source: **DepMap 24Q4 `Model.csv`**, sha256 `b7a0c138…dbdcfa` — recomputed from the bytes on disk this
session, a **seventh** independent recomputation across seven nights (matching Sims 2, 14, 40, 41, 43
and night 17's). Branch membership is `OncotreeSubtype` **verbatim**, no hand-curation. Join key is
`ModelID` against the first column of each matrix. The derivative flag is the **provider-supplied
`EngineeredModel` field**, not a name pattern — a deliberate improvement on night 17, which identified
the A673 derivatives by reading their names.

### 1a. CIC-DUX4 branch — *the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`, one of which (`ACH-000772` / RRID `CVCL_1754`) Cellosaurus labels Rhabdomyosarcoma under the same RRID, and for which DepMap's own fusion table carries a `CIC--DUX4` junction call*

| cohort cell | `n_rows` | `n_patients` | `n_engineered_rows` | null `PatientID` |
|---|---:|---:|---:|---:|
| LABELLED | 3 | **2** | 0 | 0 |
| in the **expression** matrix | 3 | **2** | 0 | 0 |
| in the **CRISPR** matrix | **0** | **0** | 0 | 0 |
| in **both** | **0** | **0** | 0 | 0 |

- The shared-patient pair is **`PT-5JIQX7` → `ACH-002795`, `ACH-002796`**, and it **is inside the
  expression cohort**. So every *"3 of 3 CIC-DUX4 lines"* computed from DepMap expression — Sims 29, 32,
  34, 36, 40, 41, 43, 44 — is biologically **"2 of 2 patients"**, and because the third line is the
  contested `TE441T`, every *"survives dropping the contested line"* verdict is **"survives reducing to a
  single patient."** Night 17 asserted this of the label table; tonight it is established of the matrix
  the claims were actually computed against.
- **`n = 0` in the CRISPR matrix is confirmed for a seventh time.** Every CRISPR number anywhere in this
  repository, in any vector, remains an **Ewing-proxy P1** number (ADR-0031).
- **Neither CIC-DUX4 row is an `EngineeredModel`.** The two are two xenograft passages of one case, which
  the provider does not class as engineering — correctly, and the distinction matters: **a shared patient
  and an engineered derivative are two different defects** and ADR-0033 covers both.

### 1b. Ewing branch — *the lines DepMap 24Q4 `Model.csv` labels an Ewing subtype in `OncotreeSubtype`*

| cohort cell | `n_rows` | `n_patients` | `n_engineered_rows` | null `PatientID` |
|---|---:|---:|---:|---:|
| LABELLED | 51 | **45** | **4** | 0 |
| in the **expression** matrix | 24 | **23** | **0** | 0 |
| in the **CRISPR** matrix | 27 | **26** | **0** | 0 |
| in **both** | 17 | **17** | 0 | 0 |

**Three multi-row patients in the label table, not one:**

| `PatientID` | rows | `EngineeredModel`? | in expression | in CRISPR |
|---|---|---|---|---|
| `PT-IAac7b` | `ACH-000052` (A-673) + `ACH-001007`, `ACH-001008`, `ACH-001009`, `ACH-001010` | **the four derivatives are `genetic knockout`**; A-673 itself is not | **A-673 only** | **A-673 only** |
| **`PT-wGDMGe`** | `ACH-000039`, `ACH-002160` | **neither** | — | **BOTH** |
| **`PT-NX1XUV`** | `ACH-001029`, `ACH-001034` | **neither** | **BOTH** | — |

⚠ **`PT-wGDMGe` and `PT-NX1XUV` were not named on night 17 and are new tonight.** They are not engineered
derivatives, so **no derivative flag and no name-pattern scan would have found them** — they are two
models from one patient, indistinguishable by name. **They are also the only two that land inside an
assay cohort.** That inverts the shape of night 17's concern: the five-row patient that was obvious to
the eye contributes **one** row to each matrix, and the duplicates that actually reduce the n are
invisible to the method that found the obvious one. This is why ADR-0033 asks for a `PatientID` join and
not a derivative audit.

**So the honest headline n for the two cohorts this repository quotes constantly:**

> **the 24 Ewing lines in the DepMap 24Q4 expression matrix are 23 patients**, and
> **the 27 Ewing lines in the DepMap 24Q4 CRISPR matrix are 26 patients.**
> **The 17-line intersection is 17 patients and is clean.**

Both are one-patient reductions. Neither changes a direction, an effect size or a verdict, and **nothing
is re-weighted** — but a claim that says "27 lines" now has a smaller true n available to state, and
ADR-0033 says to state it.

### 1c. ⚠ The `L-V34-HLAB` provenance question — resolved, and resolved the other way

Night 17 wrote that ADR-0033 *"now touches `L-V34-HLAB`'s provenance — its first night rests on `A673`,
one of five rows under a single `PatientID`, four of them engineered derivatives"*, and called it **a
labelling consequence, not a challenge to the finding.** Tonight makes that exact:

**All four engineered derivatives — `A673STAG2KO16`, `A673STAG2KO45`, `A673STAG2NT14`, `A673STAG2NT23`
(`ACH-001007`–`ACH-001010`, `EngineeredModel = "genetic knockout"`) — are in NEITHER the expression
matrix NOR the CRISPR matrix.** `ACH-000052` (A-673) is in both and is the only row from `PT-IAac7b` in
either. **So the cohort `L-V34-HLAB`'s first night was computed against contains exactly one A673, and
the five-row `PatientID` does not inflate it at all.**

This is a **de-escalation of a concern this lane raised about its own work**, and it is recorded as such
rather than quietly dropped (ADR-0025 §1). Night 17's statement was **not wrong** — the five rows are
real and the `PatientID` is shared — but the implication a reader would draw from it, that the computed
cohort carries five A673-derived rows, **is wrong, and would have been carried into night 18's reading
of an `OWNER-READY` row.** ⚠ **`L-V34-HLAB` is still a negative result and a design constraint, not
something to act on, and it is still not re-run tonight.** Nothing about its *evidence* changed; one
worry about its *provenance* is closed.

---

## 2. Arm B — the cached-resource inventory, and the defect in how it was asked

### 2a. What Arm B did, and `K-45-B1`

Arm B globbed `sims/*/data/*series_matrix.txt.gz`, found **three** files — `GSE34800` (14 samples, all
primary tumours, no perturbation arm) and **two byte-identical copies of `GSE60740`** (sha256
`710f7a3e…97594a`, under `sims/19-*/data/` and `sims/44-*/data/`, a duplicated cache worth knowing
about) — and on that basis **`K-45-B1` did not fire.**

### 2b. ⚠ Arm B's glob was narrower than Arm B's question. Recorded, not fixed away

A `find` over the cache afterwards gives **277 files, of which 41 are GEO-derived across 23 accessions**.
Arm B covered **2 of 23**. The formats that carry sample identity and that the glob could not see are
`*family.soft.gz` (which carry `!Sample_title` exactly as a series matrix does), processed count
matrices whose **column headers are the sample names**, `*_samples.json` and cell-metadata files.

The worked proof that the gap was real and not hypothetical:
**`GSE202852_processed_data.tsv.gz` carries 51 columns named `NT-8h-siCT-exp166`,
`NT-8h-siNLRC5-exp166`, `IFN-24h-siNLRC5-exp175` …** — an siRNA perturbation design, invisible to Arm B.

**A narrow glob returning a clean result on a wide question is the same defect class as quoting a number
without its assay: the claim's scope was never its evidence's scope.** Arm B's non-firing is therefore
**withdrawn as an answer to the handoff's remedy**, and Arm B2 exists because of it. Both are kept.

### 2c. Arm B2 — the widened inventory. `K-45-B2` **DOES NOT FIRE**, and the criterion was mis-specified

Arm B2 enumerates sample identity from **every** GEO-derived cached file by whichever mechanism that
format carries it in, then scans the recovered labels against Arm B's two vocabularies, unchanged so the
two arms are comparable. **23 accessions, 41 files, 236 files out of scope by declaration** (DepMap
matrices, NCI-60 workbooks, HPA zips, GDSC CSVs, LINCS per-signature TSVs, verdict JSONs — they have no
sample-title concept). **Five archives (`.tar`, `.tar.gz`, `.xlsx`, `.xls.gz`) are NAMED AND SKIPPED,
not guessed at:** `GSE245914_RAW.tar`, `GSE291596_RAW.tar`, `GSE291134_macs2_peak_files.tar.gz`,
`GSE285015_DESeq2.xlsx`, `GSE159377_gene_exp_with_symbol.xls.gz`.

Every one of the 23 accessions **is** mentioned in some `sims/*/RESULTS.md`, so by the letter of the
pre-declared criterion `K-45-B2` **does not fire**.

> ⚠⚠ **And that non-firing should be given almost no weight, because the criterion I pre-declared does
> not catch the defect it was written for.** `GSE60740` *was* mentioned in `RESULTS.md` — by Sims 19, 29
> and 32 — on the very night the `IB120` arm inside it went unread. **"The accession is mentioned
> somewhere" and "its arms have been read" are different propositions, and I pre-registered the first
> while meaning the second.** Declaring a criterion before the run does not make it the right criterion,
> and this is the clearest example this lane has produced of that distinction. **The handoff's remedy is
> therefore NOT discharged. It is one layer less open than it was**, because the inventory now exists.

### 2d. What the inventory is nonetheless worth — a by-product that bears on the `n = 3` problem

The inventory makes something visible that no individual sim could: **CIC-DUX4-entity material is
present in at least five cached accessions**, not one.

| accession | CIC-DUX4 material it carries | already read for |
|---|---|---|
| **GSE60740** | 14 CIC-DUX4 primary tumour biopsies (14 patients) **+ the `IB120` line with a CIC-DUX4 shRNA arm** | Sims 19, 29, 32 (other genes); Sim 44 read the tumours and 15 genes of the `IB120` arm |
| **GSE165032** | **4 CIC-DUX4 patient-derived models** vs 4 Ewing (`CIC-DUX4_sarcoma_1..4`) | Sim 29 |
| **GSE248116** | **`CDS1`/`CDS2` CIC-DUX4 sarcoma lines with siRNA-against-CIC-DUX4 arms, plus a p300-degrader arm** (`L3_CDS1_CIC_DUX4_KDQ_Rep1` …) | Sim 39 |
| **GSE295623** | 293T **HA-CIC::NUTM1** / dTAD / E-mutant overexpression vs empty vector | Sim 39 |
| **GSE295624** | 293T **HA-CIC::DUX4** overexpression vs empty vector | Sim 39 |

⚠ **So "n = 3 CIC-DUX4 lines, 2 patients, 0 in CRISPR" is a DEPMAP bottleneck, not a repository-wide
one.** The project's hardest standing constraint is specifically a **genetic-dependency-screen**
constraint; on the **expression and perturbation** side this cache already holds four named CIC-DUX4
cell lines (3 DepMap + `IB120`), two more (`CDS1`, `CDS2`) in GSE248116, 14 primary tumours and 4
further patient-derived models, across **four independent providers**. Nothing here is a dependency
screen and none of it closes `L-D1-CRISPR-N0` — but a future night asking "is there any way out of
n = 3" should read this table before it searches for a new resource, which is the cheap remedy the
blindspot row asked for.

---

## 3. Calibrated confidence

| claim | confidence | why not higher / lower |
|---|---|---|
| The expression cohort is 24 rows / **23 patients**; the CRISPR cohort 27 rows / **26 patients**; the intersection 17/17 | **0.97** | A groupby on a provider-supplied key, checksummed, reproducible in one command. The residual is that `PatientID` is itself a DepMap annotation and no second resource was consulted for it (ADR-0032 applies to labels; it is not established that it does not apply to patient keys). |
| The CIC-DUX4 expression cohort is 3 rows / **2 patients**; CRISPR `n = 0` | **0.97** | Same, and the `n = 0` half is now a seventh concordant recomputation. |
| **All four A673 engineered derivatives are absent from both matrices**, so `L-V34-HLAB`'s cohort carries exactly one A673 row | **0.95** | Direct set membership. Lower than 0.97 only because it is a *negative* membership claim about two large matrices, read through their first column alone. |
| `PT-wGDMGe` and `PT-NX1XUV` each contribute two rows to an assay cohort and are not engineered | **0.95** | Same mechanism; the "not engineered" half rests on a provider field being populated, and an unpopulated field is not a proof of absence. |
| **`K-45-B2`'s non-firing means the cache holds no second unread perturbation arm** | **0.15** | Stated low deliberately. The criterion is mis-specified (§2c) and the scan is bounded by a vocabulary and by five unextracted archives. |

---

## 4. What I could not establish

- **Whether `PatientID` is itself reliable.** ADR-0032 requires a second resource for a *disease label*;
  tonight assumes `PatientID` is correct because DepMap says so. **No second resource was consulted for
  any patient key.** Not searched: Cellosaurus' own "originate from same individual" cross-references,
  Cell Model Passport patient fields (ADR-0026).
- **Whether the two newly-named duplicate pairs are two samplings of one tumour, a primary/metastasis
  pair, or two timepoints.** `PrimaryOrMetastasis`, `SampleCollectionSite` and `Age` were **not read**
  for them. That distinction changes how much independence is really lost and it is one column away.
- **Whether any of the 236 non-GEO cached files hides a comparable blindspot.** Out of scope by
  declaration, and that is a bound on this run, not a statement about those files.
- **What is inside the five skipped archives.** Named, not extracted.
- **Whether the arms of the 23 catalogued accessions have been *read*, as opposed to the accessions
  having been *mentioned*.** §2c. This is the open half of the handoff's remedy.

## 5. Kill criteria, as declared and as resolved

| criterion | declared outcome | result |
|---|---|---|
| **`K-45-A1`** — fires if either assay cohort holds >1 row under one `PatientID` | (a) fires → night 17's "NOT COMPUTED" resolves to **contains the problem**; (b) does not fire → cohorts are clean and ADR-0033 binds label tables only | **(a). FIRES.** Both cohorts, plus the CIC expression cohort |
| **`K-45-B1`** — fires if a cached series holds an unmentioned perturbation arm or round-cell entity | (a) fires → second blindspot instance; (b) does not fire → single incident, remedy discharged | **(b) by the letter — then WITHDRAWN**, because the glob covered 2 of 23 accessions (§2b) |
| **`K-45-B2`** — same, over the widened cache | (a) fires → second instance; (b) does not fire → discharged at the widened scope | **(b)** — but the criterion is **mis-specified** and the remedy is **not discharged** (§2c) |

## 6. Grounding

`scripts/openmed_ner.py --check` → **exit 0** (all weights cached, Hub reachable). Grounding run with
`--team v3-synthetic-lethality` → **exit 0**, 32 rows in `grounding.tsv`.

⚠ **A named NER coverage gap, recorded with no score invented:** `A-673` and `TE-441-T` returned **NO
SPAN** from any model in the team, while `IB120` did (`genome_detection_bioclinical`, 0.869) and the
disease terms and gene symbols grounded normally. **Cell-line identifiers are outside what these models
cover**, and this is the second consecutive night a coverage gap has been recorded rather than worked
around (night 17: the class-I line returned no span from the `v4-lead` team). Grounding is **not**
fact-checking and a missing span is not a claim about the line.
