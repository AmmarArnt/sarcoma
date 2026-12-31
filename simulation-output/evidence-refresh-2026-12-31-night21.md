# Evidence refresh — 2026-12-31 (night 21)

**Window:** the last 24 hours, 2026-12-30 → 2026-12-31. **Five sources queried, all five answered.**
**Symmetric by design: this lane can refute as well as confirm.** Written by the **orchestrator**
(`claude-opus-5`, named explicitly at spawn) in the main thread while the V4 and `mrna-vaccine-research`
lanes ran.

> Research and hypothesis generation only. Not medical advice, not a diagnosis, not a testing
> recommendation, and **not about any individual** (`SCOPE.md`, normative, ADR-0028). Trial records below
> are read **solely** to say which disease and which molecular subtype a trial enrols. **No trial here is
> an access route for anyone, and nothing below is an eligibility determination** — eligibility is
> determined by a trial's own investigators and by no one else. **No investigator named in any record was
> contacted.**

---

## 0. Provenance of the scan itself — stated honestly

**The five source queries were run by the coordinator before dispatch, not by this lane.** This file
records **a coordinator result for the search coverage** and **an independent orchestrator verification
for every identifier it acts on**. A later night must read it that way — the convention nights 16 and 17
used for their own nil returns.

**What the orchestrator verified itself, live this session:** six PMIDs re-fetched from **NCBI
E-utilities** via `scripts/pubmed_fetch.py` (**43251311, 43253917, 43252699, 43251975, 43253589,
43255102**) — **all six resolve, all six are real.** ⚠ **Two return NO ABSTRACT on PubMed** (43255102, a
commentary; 43251311, which PubMed dates **2027**, not 2026), so neither can be triaged beyond its title
without full text, and both are recorded that way rather than summarised from their titles. **Four trial
records re-queried from the ClinicalTrials.gov v2 API** (§2), all HTTP 200, 2026-12-31.

| Source | Result in window | How a silent nil was excluded |
|---|---|---|
| **Europe PMC** | **34 hits**; kept list below after dropping spam, bulk uploads and loosely-related items | reconciled against PubMed **by PMID** |
| **PubMed** | **6 hits**, **4 of them not in Europe PMC** — cited from PubMed and marked as such | the two-source reconciliation is itself the check |
| **Europe PMC `SRC:"PPR"`** | **2 preprints**, both labelled as preprints below | a dedicated preprint query, so the two are a **count, not a residue** |
| **ClinicalTrials.gov v2 — broad** | ⚠ **ZERO** for `query.cond=sarcoma` + `AREA[LastUpdatePostDate]RANGE[2026-12-30,MAX]` | **a genuine nil for the window, not a broken query** — the same query shape has returned results on previous nights |
| **ClinicalTrials.gov v2 — subtype** | **5 records** (`CIC-DUX4` / `CIC-rearranged sarcoma` / `undifferentiated round cell sarcoma`), **none updated in the window** | all five are previously catalogued; **three carried status facts worth re-checking and all three were re-checked live** (§2) |
| **CTIS (EU)** | **nil** | 114 sarcoma records across 2 pages, sorted on `lastUpdated` **client-side because CTIS accepts its `sort` parameter and then ignores it, as documented**; newest record **23/12/2026** (`2023-509500-15-00`, REGOMUNE, regorafenib + avelumab, phase I/II). **A true nil — CTIS moves slowly** |
| **archive.org** | **nil**, `numFound: 0` | ⭐ **A clean nil this time, not the bulk machine-written "Second Medical Opinion" series.** **Fourteenth consecutive nil. Spend no further budget here** |

**Conference abstracts: correctly not checked.** ASCO (May/June), ESMO (September/October) and CTOS
(November) are all out of season on 31 December.

---

## 1. ⭐ The one item in tonight's scan that changes something — and what it changes is a METHOD

### PMID **43253589** — *Distinct DNA repair-associated transcriptional interactions of two HDAC inhibitors with doxorubicin in 143B osteosarcoma cells*

*Journal of Chemotherapy* 2026, doi `10.1080/1120009X.2026.2785284`. **Identifier and abstract re-fetched
live from NCBI this session.** **Tier: `Preclinical-Cell`** (a reanalysis of a public cell-line RNA-seq
series). **Entity: 143B osteosarcoma — not this tumour class.**

**What it is.** A reanalysis of **`GSE218036`**, **18 RNA-seq libraries at 24 h**, comparing the
transcriptional response to **doxorubicin** in 143B cells treated with **PCI-24781 (abexinostat)** or
**PXD101 (belinostat)**. The two HDAC inhibitors differ in their interaction with the anthracycline for
**2,100 of 14,755 genes** at BH FDR < 0.05. The **Hallmark DNA Repair** interaction was **near zero with
PCI-24781 and positive with PXD101**, difference (PCI-24781 − PXD101) **−0.210 (95% CI −0.286 to
−0.133)**; removing genes shared with **E2F Targets** or **G2/M Checkpoint** reduced it to **−0.171
(−0.245 to −0.097)**.

**Why it is in this file, and it is not the headline the title promises.** ⚠⚠ **The paper deflates its
own result in its own abstract, and that is the part worth carrying:** *"After adjustment for E2F
Targets, the estimate for the original score was **−0.253, with a robust interval spanning zero (−0.516
to +0.010)**. The difference in repair-associated expression **may therefore reflect variation in
proliferation or cell-cycle arrest at 24 h.**"*

> ⭐⭐ **That is the SAME CONFOUND night 20's V3 lane hit, on a different axis, in a different paper, by a
> different route.** Night 20 found ***WEE1*'s rise on CIC-DUX4 knockdown travels with a p21 rise, so the
> arrest-response reading is the more parsimonious one and direct regulation is NOT established.** This
> paper finds a DNA-repair transcriptional signal that **does not survive adjustment for the
> proliferation programme it is confounded with.** **Two independent arrivals at the same methodological
> point in two consecutive nights: a repair-or-cell-cycle transcriptional signal measured at one
> timepoint in a proliferating population cannot be attributed to repair without an arrest control.**

**What this does for the project.** It is a **methodology convergence, and it must never be ranked above
a real-data finding** (ADR-0009). Its concrete value is that it **raises the priority of night 20 §8
priority 2** — the cheapest open test in the repository is now explicitly *"an equal-magnitude arrest
imposed by an unrelated route"*, and an external paper has independently shown what happens when that
control is absent. It also converges with night 20's **`K-54-D1`**, where a CDK2-inhibitor arrest
signature **did not appear against a declared prior of 0.90**.

**Phenotype lens — BLUNT / PROTECT / UNTOUCHED.** ⚠ **DIRECTION-CONFLICTED and NOT NETTABLE, and it must
not be reported as a blunt/protect call for either compound.** The reasons, stated rather than netted:
(i) **doxorubicin is an anthracycline, not an alkylator** — it is the *D* of VDC and therefore on the
first-line backbone, but the phenotype's **complete radiographic response of the relapsed lung nodules
was to four cycles of ifosfamide**, an alkylator, and nothing here touches that; (ii) **transcript is not
repair capacity and 24 h is one timepoint**; (iii) the authors call the analysis **exploratory**;
(iv) **143B osteosarcoma is a different entity** — P3/P4 transfer at best; (v) **the direction-carrying
estimate's own robust interval spans zero.** What it legitimately supports is narrower and real:
**"HDAC inhibitor" is not one pharmacology on the DNA-repair axis** — two agents of the same nominal class
diverged for 2,100 genes — so **any epigenetic-agent blunt/protect call in this catalog that was made at
class level is under-specified.** That is a constraint on how we write, not a result about a drug.

**Handed to V2 as a labelled handover.** V2 is the **stalest vector as night 22 opens** and this sits on
its axis. `GSE218036` is **public and reusable**, which makes it a candidate night-22 arm rather than a
citation. ⚠ **Not opened, not fingerprinted, sample composition NOT ESTABLISHED by anyone** — treat the
"18 libraries" as the paper's number until a sample-level read confirms it (ADR-0038).

---

## 2. The three flagged trial-status checks — all three re-queried live, and one catalog cell is stale

**ClinicalTrials.gov v2 API, 2026-12-31, four records, all HTTP 200.** **Perishable by rule: these are
re-verified live every session and never carried across one** (golden rule 1, `docs/09`).

| NCT | Live status, 2026-12-31 | What the catalog holds | Verdict |
|---|---|---|---|
| **`NCT06820957`** | **TERMINATED** · `whyStopped` **"Drug supply issues"** · actual enrolment **2** · PHASE2/PHASE3 · COG · start 2025-11-10, primary completion 2026-06-30 · last update **2026-10-05** · `hasResults` **false** | ✅ **Carried CORRECTLY in four places** — `translational-feasibility-layer.md` (F4, **R5**, "no negative biology"), `feasibility-attrition-reason-extension.md` (R5 "explicitly", "the textbook R5"), `evidence-refresh-2026-12.md`, `findings-ranking.md` §E | ✅ **NOT STALE. No correction needed.** ⚠ **One drift recorded, not fixed away:** two files give the last update as **2026-10-02**; the live record says **2026-10-05**. A three-day `lastUpdatePostDate` drift — recorded because a silently-corrected date is a date nobody can audit |
| **`NCT06414434`** | **ACTIVE_NOT_RECRUITING** · PHASE1 · estimated enrolment **24** · primary completion 2027-01-15, **completion 2027-06-01 (ESTIMATED)** · last update **2026-07-01** · `hasResults` false | ✅ `translational-feasibility-layer.md` **F3**, `findings-ranking.md` §E "est. completion **2027-06-01**" | ✅ **NOT STALE, and the completion date matches the live `completionDate` field exactly.** ⚠ Worth saying once: **CIC-rearranged sarcoma is 1 of 7 registered conditions**, the rest liposarcoma/MDM2 — **a trial naming the entity is not a trial powered in it** |
| **`NCT07089992`** (URSa-1) | **RECRUITING** · PHASE2 · estimated enrolment **32** · MSKCC · start 2025-12-04, primary completion 2028-12 · last update **2026-07-28** · `hasResults` false | ✅ `leads-register.md` `L-V4-URSA1-ELIGIBILITY` (night 15, 0.97) and `vector-comparison.md` CLIN-2, at last update **2026-07-27** | ✅ **NOT STALE in substance.** ⚠ **One-day date drift (2026-07-27 → 2026-07-28)** and ⚠ **the top-level `conditions` module reads only "Sarcoma"** — the five disease-specific arms, one of them "CIC-rearranged sarcoma" by name, live in the **arm and eligibility text**, not in `conditions`. **A term search on `conditions` would miss this trial**, which is the same method lesson night 20 recorded for `NCT05275426` |
| **`NCT02389244`** (REGOBONE Cohort E) | **COMPLETED** · PHASE2 · actual enrolment **163** · primary completion 2024-10-25, **completion 2025-09-03 (ACTUAL)** · last update **2026-07-21** · `hasResults` **false** | ⚠⚠ **`protocol-v5.md` does not carry regorafenib at all. `protocol-v3.md` §202 carries it as `ACTIVE_NOT_RECRUITING`, results NOT posted (verified 2026-06-13).** `feasibility-attrition-reason-extension.md` §273 **already** carries **COMPLETED, unreported, R0 (reporting), not R1/R2** | ⚠ **ONE STALE CELL, and it is in a RETAINED ERA-A FILE.** The status word is wrong (`ACTIVE_NOT_RECRUITING` → **COMPLETED**); **"results NOT posted" is still true** — `hasResults` is false and the trial completed **2025-09-03**, so it is now **unreported for ~16 months.** **Decision in §2.1** |

### 2.1 What was done about the one stale cell, with the alternative named

**`protocol-v3.md` was NOT edited.** The versioned protocols are **historical records**: `protocol-v5.md`
is the headline Era-B catalog and **v1–v4 are retained in Era-A framing on purpose** (`CLAUDE.md` §1,
ADR-0022 — *"existing artifacts are not retrofitted"*). Rewriting a cell inside v3 would make the Era-A
record unauditable and would be the first instance of this lane clobbering a superseded version.

**What was done instead:** the correction is recorded **here** and in `findings-ranking.md`, where a reader
looking up regorafenib will meet it. ⚠ **And the substantive point survives the status change unharmed:
REGOBONE Cohort E remains `R0` — a REPORTING failure, not a negative result.** A completed, 163-patient,
placebo-controlled phase II whose CIC-rearranged cohort has not reported **~16 months** after completion
is **not evidence against regorafenib in this entity** and must never be cited as one. Together with
`NCT06820957`'s **R5** closure, **the regorafenib question in round-cell sarcoma is unanswered at both
ends** — one trial terminated for drug supply after 2 patients, one completed and unreported.

**The alternative considered and rejected:** editing v3 in place with a dated note. Rejected because the
convention that an earlier protocol version is never overwritten is load-bearing, and because the file a
clinician is pointed to is **v5**, which carries nothing on this drug to be stale.

---

## 2b. `NCT03568656`'s posted results — READ, closing night 20 §8 priority 4

**Carried unread across several nights as *"a p300/CBP study, on V3's axis."* **V3 was not a lane
tonight**, so the orchestrator read it, which is the precedent night 20 set when it read
`NCT05275426`'s posted results itself rather than carrying *"the single highest-value unread item"*
forward. **ClinicalTrials.gov v2 API, HTTP 200, 2026-12-31.**

### 2b.1 What it is

**`NCT03568656` — "Study to Evaluate CCS1477 in Advanced Tumours", CellCentric Ltd.** **CCS1477 is
inobrodib, a p300/CBP bromodomain inhibitor** — ⭐ **the exact molecule Sim 9 named in its own falsifier**
(*"falsifier = p300/CBPi (A-485/inobrodib) dissolution test"*). **PHASE1/PHASE2, `COMPLETED`**, start
2018-07-23, completion **2025-07-06**, **actual enrolment 219**, **results first posted 2026-09-25**,
`hasResults` **true**. **36 dose and schedule arms across Parts A–H**, with combination arms against
**abiraterone, enzalutamide, darolutamide, olaparib and atezolizumab**.

### 2b.2 ⚠⚠ The first thing to say about it, because it governs everything else

> **It enrols NO SARCOMA.** Registered conditions: **metastatic castration-resistant prostate cancer,
> metastatic breast cancer, non-small cell lung cancer, advanced solid tumours.** The eligibility text
> (3,481 characters, read in full) contains the word **sarcoma zero times**; its single *"soft tissue"*
> mention is a RECIST phrase about soft-tissue disease in mCRPC. **No arm group mentions sarcoma.**
>
> **For this tumour class that is a COVERAGE GAP, NOT A NULL** (ADR-0026) — the identical shape to
> `NCT05275426`, and it must be cited that way. **It is not evidence about p300/CBP inhibition in
> round-cell sarcoma, in either direction.**

### 2b.3 What it DOES settle — human tolerability of a p300/CBP bromodomain inhibitor

**The arm's "results-pending" framing is now closed: the results exist and have been read.** Aggregated
across all 36 arms (each participant sits in exactly one arm; the at-risk sum **219** equals the actual
enrolment, so the aggregation is coherent):

| Quantity | Value | Reading |
|---|---|---|
| **Serious adverse events** | **84 / 219 = 38.4%** — monotherapy **63/153 = 41.2%**, combination **21/66 = 31.8%** | **The meaningful safety number.** ⚠ Advanced, heavily pretreated solid tumours; **no comparator arm** |
| **All-cause deaths** | **174 / 219 = 79.5%** | ⚠⚠ **DO NOT QUOTE THIS AS A SAFETY SIGNAL.** It is **all-cause mortality over a follow-up of up to 363 weeks (~7 years)** in metastatic prostate, breast and lung cancer. **It is not treatment-attributed and reads as expected for the population and the window** |
| **Other (non-serious) AEs** | **214 / 219 = 97.7%** | ⚠ **At a posted `frequencyThreshold` of 0%** — i.e. every event at any frequency is listed, so "almost everyone had an AE" is **an artefact of the threshold and is not a signal** |
| **Schedule search** | **36 dose/schedule arms** in one study | ⭐ **Informative in itself.** A programme that spent 36 arms — once daily, twice weekly, 3-on/4-off, 4-on/3-off, 5-on/2-off, 10-on/4-off, BD, and two formulations — **is a programme searching hard for a therapeutic window.** That is a feasibility datum for any p300/CBP arm in this catalog |

⭐ **And one arm is directly on the V3 → V4 bridge: Part H1, CCS1477 + atezolizumab** — the only
**p300/CBP inhibitor × checkpoint inhibitor** human datum anywhere in this project. ⚠⚠ **`n` = 7, with
5 of 7 reporting a serious AE. SEVEN PATIENTS. No inference of any kind is drawn from it** — it is
recorded because its existence, not its numbers, is the finding.

### 2b.4 What was not established, and one disclosure

- ⚠ **No limitations or caveats text is posted** (`limitationsAndCaveats` absent).
- ⚠ **A disclosure in the record itself, recorded because it bears on how the posting is read:
  `certainAgreement.piSponsorEmployee` is `true`** — the principal investigator is a sponsor employee.
- **Efficacy was NOT extracted.** The secondary outcomes are **PSA response and circulating-tumour-cell
  response in mCRPC** — endpoints with no analogue in this disease — and no response-rate figure was
  pulled. **Not an omission by accident: there is no transferable efficacy endpoint here.**
- **No publication was searched for.**

---

## 2a. ⚠⚠ The carried `TE441T` item, closed — and it is the most consequential thing this file contains

**Night 20 §8 priority 8 handed night 21 a one-line item: *"`TE441T` remains UNRESOLVED between
Cellosaurus and DepMap."* It is now resolved, it took four API calls and one read of a file already on
disk, and the answer is worse than the question implied.**

**This is the ADR-0032 cross-check — *"name the labelling resource; cross-check an `n ≤ 5` branch"* — and
the CIC branch is `n = 3`. It had never been done.**

### 2a.1 What each resource says — the same line, the same Sanger ID, two different diseases

| Resource | Identifier | Disease label | Read |
|---|---|---|---|
| **DepMap 24Q4** `Model.csv` | `ACH-000772`, `SangerModelID` **`SIDM01173`** | **`OncotreePrimaryDisease` = CIC-DUX4 Sarcoma**; `OncotreeSubtype` = CIC-DUX4 Sarcoma; **`ModelSubtypeFeatures` = `CIC_DUX4`** | `sims/47-ccnd2-driver-independence/data/Model.csv`, already on disk, 2,105 models |
| **Cellosaurus** | **`CVCL_1754`**, "TE 441.T" (synonyms TE-441-T, TE441T) | ⚠ **`DI NCIt C3359 Rhabdomyosarcoma`** and **`DI ORDO Orphanet_780 Rhabdomyosarcoma`**. ⚠⚠ **The record mentions CIC nowhere, DUX4 nowhere, and sarcoma-NOS nowhere** | `api.cellosaurus.org`, HTTP 200, 2026-12-31 |
| **Cell Model Passports** | **`SIDM01173`** (`sample SIDS00409`, `patient SIDP00352`) | ⚠ **`cancer_type` = "Rhabdomyosarcoma"**, tissue Soft Tissue, age at sampling 14, female | `api.cellmodelpassports.sanger.ac.uk`, HTTP 200, 2026-12-31 |

**There is no identifier ambiguity to hide behind.** Cellosaurus's own cross-references list
**`DepMap; ACH-000772`** and **`Cell_Model_Passport; SIDM01173`** — all three resources agree they are
describing one line, and **two of the three call it rhabdomyosarcoma.** ⚠ **Cellosaurus carries NO
"Problematic cell line" comment and NO misidentification flag** — this is not a contamination report, it
is a straight **disease-label disagreement**.

⚠ **And no paper was found on either side.** A PubMed query over `TE441T` / `TE 441.T` / `TE-441-T`
combined with `CIC`, `DUX4` or `rhabdomyosarcoma` returned **ZERO hits**. **So neither label rests on a
citable molecular re-call that this search can find** — both come from the resources themselves.
**Searched: PubMed only.** **NOT searched: the seven PMIDs Cellosaurus's own `RX` lines carry** (20164919,
22460905, 26589293, 27397505, 30894373, 31068700, 35839778), **ATCC `CRL-7767`'s own catalogue page, DSMZ,
COSMIC-CLP, and the DepMap release notes that would say where the `CIC_DUX4` subtype feature came from.**
⚠ **That is a resource boundary, not an absence** (ADR-0026). **One attempted call failed honestly and is
recorded rather than worked around: the CMP `ncit_classifications/110` endpoint returns HTTP 404 — the
NCIt code behind CMP's label was NOT OBTAINED and is not guessed.**

### 2a.2 ⚠⚠ Why this is not a footnote — what it costs if DepMap is wrong

**DepMap 24Q4 contains exactly THREE CIC-DUX4 models, and this file enumerated all three:**

| Model | Line | Patient |
|---|---|---|
| `ACH-000772` | **`TE441T`** | **`PT-nDp3Xt`** |
| `ACH-002795` | `NCCCDS1X1C1` | `PT-5JIQX7` |
| `ACH-002796` | `NCCCDS1X3C1` | **`PT-5JIQX7` — the same patient** |

> ⚠⚠ **`TE441T` IS THE ENTIRE SECOND PATIENT.** The repository's standing ADR-0033 figure for this branch
> — **"3 lines, 2 patients"** — is **3 lines, 2 patients only because `TE441T` is counted as CIC-DUX4.**
> **If that label is wrong, the CIC branch is 2 lines from ONE patient, and those two are derivatives of
> each other.**

**Every DepMap-derived CIC-branch number in this repository sits on that**, and ⚠ **the contested line is
also the only one of the three that Cell Model Passports carries at all** — so it is the line behind
`SIDM01173`'s `"crispr_ko_available": false`, the fact the project quotes for the CRISPR block.

**What this does NOT do, stated plainly so the finding is not over-read:**

- ⚠ **It does not establish that DepMap is wrong.** DepMap carries an explicit `ModelSubtypeFeatures`
  value (`CIC_DUX4`), which is a deliberate annotation and not a default; a depositor may have
  re-characterised a line that ATCC catalogued as rhabdomyosarcoma in 1982, and **CIC-rearranged sarcoma
  was not a recognised entity when this line was banked** — which is a genuinely plausible route to two
  honest labels. **Confidence DepMap's label is the wrong one: 0.35.** **Confidence the two labels
  genuinely conflict and only one can be right: 0.95.**
- ⚠ **It does not retract any existing number**, and under ADR-0030 a failed cross-check is **not by
  itself grounds to retract an earlier figure**. Night 19's Sim 49 already reported ***POLE* at +2.64 with
  `TE441T` and +2.60 without it** — a sensitivity analysis that, for that gene, shows the label barely
  matters. ⭐ **That is the template: the fix is per-gene sensitivity, not deletion.**
- ⚠ **It is a PROVENANCE finding, not a biological one** (ADR-0009), and it must never be ranked above a
  real-data result.

### 2a.3 `IB120`, the other half of the item — confirmed absent, and the absence is now three resources deep

**Cellosaurus returns `numFound: 0` for `IB120`** (HTTP 200, 2026-12-31) — confirming night 20's finding
rather than taking it on trust. Combined with the repository's standing records, `IB120` is **absent from
Cellosaurus, absent from DepMap and absent from Cell Model Passport**, while **its shRNA data exists and
is used** (GSE60740). ⚠ **ATCC and DSMZ were NOT queried for `IB120` — the two resources night 20 named
and the item is therefore only PARTLY closed.** **Say "not in these three resources", never "not a real
line."**

### 2a.4 What should happen next, and what should not

1. ⭐ **Cheapest and highest value: the per-gene sensitivity pass.** Every CIC-branch DepMap figure the
   catalog quotes should carry a **with-and-without-`TE441T`** pair, the way Sim 49 did for *POLE*. **The
   data is on disk and no fetch is needed.** ⚠ **It was NOT run tonight** — V1 and V3 were not lanes, the
   figures belong to their rows, and an orchestrator recomputing another vector's headline numbers
   unasked is the wrong order.
2. **Read Cellosaurus's seven `RX` PMIDs and the ATCC `CRL-7767` page.** One of them may say where either
   label came from. **Not done.**
3. ⚠ **What should NOT happen: dropping `TE441T` from the branch.** It would take the branch to one
   patient and make every contrast worse, which is the ADR-0034 failure mode in a new costume — making a
   number look cleaner by shrinking what it rests on.

---

## 3. The rest of the kept list — triaged, with who owns each item

**Dispatch note, stated so it cannot be misread as a finding.** Two lanes ran tonight: **V4** (mandatory,
staleness 3) and **`mrna-vaccine-research`**. **V1, V2 and V3 were NOT dispatched.** Every item below
routed to a vector that was not a lane is therefore **`UNEXAMINED` — not yet examined — and never
"found infeasible"** (ADR-0026, and the night-20 handoff's standing instruction to say this by name).

### 3.1 Routed to a lane that ran tonight

| Item | Routed to | Note |
|---|---|---|
| **PMID 43252078** — NY-ESO-1 / MAGE-A4 in 64 STS, Cureus, `10.7759/cureus.120393` | **V4 + mRNA** | ⚠ **ALREADY READ IN FULL on night 19** (PMC13916490) — re-appearing in a 24-hour scan does not make a paper new. **Triaged as already-read and NOT re-read.** Settled: NY-ESO-1 13/64, MAGE-A4 20/64; the age association **disappears after adjustment for synovial histology**; Ewing stratum **1/6 and 0/6, none trial-eligible**; **no CIC and no undifferentiated-small-round-cell category in the 64 at all — a COVERAGE GAP, not a null**; scoring **unblinded to diagnosis**. Both antigens stay **de-prioritised at 0.10**, a bound from a 6-case stratum |
| **PMID 43255102** — senescence scores / immune contexture in osteosarcoma, Int J Immunogenet | **V4** | ⚠ **Verified real; PubMed returns NO ABSTRACT.** Sent as a **check on our own signature-based immune inference, not as a result.** A methodology item: it ranks **below** any real-data row (ADR-0009) |
| **PMID 43253297** — FAP-targeted imaging → FAP-directed radioligand therapy, metastatic cardiac sarcoma | **mRNA** | A **stromal** target, so a delivery-vector question as much as an imaging one — and delivery to a small well-perfused lung nodule is what killed the mRNA lane's night-19 delivery item. ⚠ **A case report in a different entity** |
| **PMID 43254928** — QSP modelling of OPB-171775, a PDE3A-SLFN12 molecular glue, in GIST | **mRNA** | Sent as **method** — a worked in-silico QSP-to-clinical-response pipeline in a sarcoma. ⚠ Note **`SLFN12`**: `SLFN11` appeared nights 3–4 and night 19's **`K-49-S1` did NOT confirm *SLFN11*-low in tissue** (ambiguous by design — infiltrate cannot be excluded). Whether the two share anything mechanistically relevant **is an open question and the answer may be no** |
| **PMID 43253589** — two HDACi × doxorubicin, DNA repair | **mRNA → V2 handover** | §1. **The night's one method find** |

### 3.2 Verified live, triaged by the orchestrator, and routed to a vector that was NOT a lane

| Item | Verdict | State |
|---|---|---|
| **PMID 43252699** — *Timosaponin A-III induces apoptosis in osteosarcoma in association with upregulation of `NCF4` and suppression of TLR-PI3K-NF-κB*, Front Biosci, `10.31083/FBL56297`. **Abstract read live** | **Natural-product compound, osteosarcoma, in-vitro + CDX, mechanism screened by network pharmacology and transcriptomics.** ⚠ **The exposure-feasibility question comes FIRST, exactly as `L-V1-POLYPHENOL-EXPOSURE-DROP` was handled** — a saponin's achievable free plasma concentration against an in-vitro active concentration is the gate, and **no pharmacokinetic figure was read.** Tier `Preclinical-Cell`/`Preclinical-Animal`. **Phenotype lens: `UNEXAMINED`** — a compound that suppresses NF-κB sits on an axis where **lowering inflammation is not the same as improving anti-tumour immunity** (ADR-0006), and its interaction with a ROS-dependent backbone was not examined | ⚠ **`UNEXAMINED` — V1 was not a lane.** **Not "found infeasible."** No `sarcoma-chemo-interactions` screen was run, because running it on an unadvanced candidate would be vacuous |
| **PMID 43251311** — *NTRK fusions in osteosarcoma: distinguishing passenger events from actionable drivers*, J Pathol Clin Res, `10.1002/2056-4538.70131` | ⚠ **Verified real. PubMed returns NO ABSTRACT, and PubMed dates it 2027, not 2026.** **It is triaged on its title alone and that is stated rather than hidden.** The passenger-vs-driver discipline is **genuinely the problem the fusion-negative stratum poses** — but a title is not evidence, and nothing is drawn from it | **`UNEXAMINED` — full text not retrieved.** A candidate read for a later night, flagged **not claimed** |
| **PMID 43253917** — *Optimization of a subcutaneous EHE xenograft model*, Neoplasia, `10.1016/j.neo.2026.101451`. **Abstract read live** | **Rare-sarcoma model building, and it speaks to the "no model exists" stall class** — a patient-derived line used to optimise and validate a subcutaneous xenograft, 0.25–5 × 10⁶ cells/mouse, with growth, host tolerability, histopathology and IHC characterised. ⚠ **A different ultra-rare sarcoma.** Its transferable content is **procedural, not biological**: it is a worked example of what it takes to stand up a model in an entity with none | **Relevant to the standing stall class, NOT to any vector's biology.** No row proposed |
| **PMID 43251975** — *The metabolic trilemma of osteosarcoma*, Front Oncol, `10.3389/fonc.2026.2005395`. **Abstract read live** | ⚠ **A NARRATIVE REVIEW, and it is not evidence of its own claims.** To its credit it says so, offering the trilemma as *"a falsifiable organizing framework, rather than as a new label for generic metabolic flexibility"* across lactate-coupled glycolysis, OXPHOS, and glutamine/serine-supported biosynthesis and redox | **No vector owns metabolic plasticity**, and night 20's metastatic lane already flagged that autophagy/`FAM134B`, `FSP1` and polyamine-depletion ferroptosis **map onto none of the four fixed vectors.** ⚠ **Candidate supplementary-team material, NEVER a fifth vector (golden rule 8), and a team needs the user's agreement** |

### 3.3 Verified live, and they do not bear on this stratum — which is itself the answer

Three items the scan flagged as worth a look were checked rather than assumed, and all three came back
negative for this project. **Recording a checked negative is the point.**

- **PMID 43256525** — *Rapidly enlarging post-menopausal uterine mass — undifferentiated uterine sarcoma*, Oncoscience, `10.18632/oncoscience.682` (also PMC13919384). **Abstract read live.** The scan asked whether its molecular workup says anything about the **uncharacterized stratum**, and expected it does not. ⚠ **It does not: the diagnosis was reached by histopathology and then confirmed by IMMUNOHISTOCHEMISTRY alone — no molecular workup is reported in the abstract at all.** "Undifferentiated" here is a gynaecological-pathology category, not this phenotype's driver-unresolved stratum. **Checked, negative, closed.**
- **PMID 43251181** — *Multifocal soft tissue sarcomas after neoadjuvant chemoradiation for rectal cancer*, BMJ Case Rep, `10.1136/bcr-2026-276004`. **Abstract read live.** Two synchronous sarcomas **within the radiation field** in a man in his 40s. **A genuine therapy-related late-effect datum at `n = 1`** — but the axis is **RADIATION**, and this phenotype's standing late-effect question is about an **alkylator/anthracycline** backbone. **Adjacent, not on-axis.**
- **PMID 43250286** — *Systemic histiocytic sarcoma following nodal marginal zone lymphoma: transdifferentiation and divergent clonal evolution*, Am J Dermatopathol, `10.1097/DAD.0000000000003518`. **Abstract read live.** ⭐ **The most interesting of the three, and still not ours:** BIOMED-2 PCR and NGS showed **identical immunoglobulin heavy- and light-chain rearrangements across all three tumours**, i.e. a documented **lineage transdifferentiation with a shared clonal origin and divergent evolution.** That is a real precedent for **lineage plasticity**, which is the Tumorigenesis / Cell-of-Origin team's axis (ADR-0007, the team with no agent file — **reuse its artifacts first**). ⚠ **But it is B-cell → histiocytic, a haematologic lineage, `n = 1`, and nothing connects it to a mesenchymal round-cell phenotype.** **Flagged for that team's artifact set, not proposed as a finding.**

### 3.4 Off-axis — recorded as scanned, with no claim attached

**Not independently verified by the orchestrator; coordinator scan only, and labelled as such.** Nuclear-medicine
imaging in other entities (**43253594** synovial sarcoma `[68Ga]Ga-DOTA-TATE`/`[18F]FDG` discordance;
**43253280** alveolar RMS `18F-FAPI-42`; **43257775** thyroid synovial sarcoma, **PubMed only**);
clinical/outcomes work in other entities or at health-system level (**43253849** time to diagnosis and
OS/HRQoL; **43257561** Kaposi real-world cohort, **PubMed only**; **43254715** hydrolyzed collagen and
wound complications after irradiated extremity STS resection; **43252219** synchronous retroperitoneal
liposarcoma; **43255169** low-grade endometrial stromal sarcoma; **43251182** extra-adrenal myelolipoma
mimic; **43252136** nerve transfer after median-nerve MPNST resection; **PMC13918073** heparin-induced
thrombocytopenia in cardiac angiosarcoma debulking; **43255320** vascularised fibular graft;
**43251614** biopsychosocial rehabilitation feasibility; **43256514** epithelioid schwannoma, **PubMed
only**). **None reaches the index phenotype class, and none is cited anywhere in this repository as a
result of tonight's scan.**

---

## 4. The two preprints — **NOT PEER REVIEWED**, and labelled as such everywhere they appear

Europe PMC source `PPR`, indexed 2026-12-30. ⚠ **Neither identifier was independently re-verified by the
orchestrator** (Europe PMC `PPR` IDs are not PubMed UIDs and `pubmed_fetch.py` cannot resolve them);
both are recorded on the coordinator's scan.

- **[PREPRINT] PPR1404690** — *CDKN2A/B deletion predicts overall survival in gastrointestinal stromal tumor*, doi `10.64898/2026.12.21.26371195`. **Different entity, preprint tier.** ⚠ **It overlaps the cell-cycle / CDK work V1 and V3 did on night 20, and the overlap is the trap:** night 20 left **per-tumour `CDKN2A` against the detection floor** runnable on data already on disk, and ***CCNE1* copy number never searched at all** — and **both belong to no current vector.** A GIST prognostic preprint **does not license** either, and must not be cited to motivate them. **Preprint-tier evidence only, and a prognostic association in GIST transfers to this class at approximately nothing.**
- **[PREPRINT] PPR1404127** — *Integrating non-coding RNAs into bone tumor diagnostics*, doi `10.20944/preprints202612.2900.v1`, **a Preprints.org posting.** Routed to the **mRNA lane for framing only.** **Preprint tier, and the posting venue is recorded because it bears on what the label is worth.**

---

## 5. What this refresh could NOT establish

- **Full text for any item in §3.** Everything above is **abstract-level or title-level**, and **two of the
  six verified PMIDs carry no abstract at all** (43255102, 43251311). Every claim drawn from them stays
  `[VERIFY]` until a live full source is read (ADR-0020, `docs/09`).
- **`GSE218036`'s sample composition** (§1). The "18 RNA-seq libraries at 24 h" is **the paper's number**,
  not a sample-level read. **Nobody has opened the series**, no fingerprint exists, and under ADR-0038 it
  must be read at sample level **before** it is relayed as a resource rather than as a citation.
- **Whether `NCT06820957`'s drug-supply closure has any public follow-up** — whether the COG intends to
  reopen the question. **Not searched.** `hasResults` is false and no publication was looked for.
- **Any posted result for `NCT02389244`.** `hasResults` **false**, ~16 months after an **ACTUAL**
  completion date of 2025-09-03. **No publication search was run tonight**, and the catalog's existing
  note that no primary Cohort-E publication was found is **carried, not re-earned**.
- **The two preprint identifiers, independently.** §4.
- **Whether the two-source reconciliation missed anything.** Europe PMC returned 34 and PubMed 6, 4 of
  them absent from Europe PMC — which means **the two sources genuinely disagree about coverage in this
  window**, and nothing here establishes that a third source would not add more. **Scopus, Web of Science
  and bioRxiv were NOT queried.** A nil in five sources is **a statement about five sources**, never
  about the world (ADR-0026).
- **Conference abstracts.** Out of season, correctly not checked — so **any late-December conference
  activity is unmeasured, not absent.**

