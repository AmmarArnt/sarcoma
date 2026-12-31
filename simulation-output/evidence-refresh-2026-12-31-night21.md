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

<!-- N21-PENDING: §3 the remaining kept list, §4 the two preprints, §5 what this refresh could not establish -->
