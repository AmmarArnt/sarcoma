# ADR-0033 — A cohort claim must name its INDEPENDENT UNITS, not just its rows

**Status:** Accepted
**Date:** 2026-12-28 (night 17)
**Supersedes:** nothing. **Extends:** ADR-0029 (split by driver branch), ADR-0031 (name the assay),
ADR-0032 (name the label provider).
**Raised as:** a candidate by `simulation-output/vector-comparison.md` §9 item 6 (2026-12-27), which
recorded *"the branch is 3 lines but 2 patients"* in Sim 43's `RESULTS.md` §2 and `MANIFEST.md` §4 and
explicitly declined to make it a standing rule, on the grounds that *"adding a standing rule to the
framework is not this document's authority."* Adopted here, **with a wider scope than proposed** — see §3.

> Research and hypothesis generation only. Nothing in this ADR is a treatment, testing or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`).

---

## 1. The decision

> **A claim about a cohort reports the number of INDEPENDENT BIOLOGICAL UNITS it rests on, not only the
> number of rows in the matrix.**
>
> For cell-line cohorts that means: **report `n_lines` AND `n_patients`, and flag any line that is an
> engineered derivative of another line in the same cohort.** Where the two numbers differ, **the smaller
> one is the n the claim rests on.**

Concretely, from night 17 onward:

1. **Give both counts.** Not *"3 CIC-DUX4 lines"* but *"3 CIC-DUX4 lines from 2 patients"*. Not *"27 Ewing
   lines"* but *"27 Ewing lines in the DepMap 24Q4 CRISPR matrix, from N patients"* — and if N was not
   computed, **say that it was not computed**, rather than letting the line count stand as if it were the
   patient count.
2. **Name engineered derivatives.** A line and its isogenic knockout/control derivatives are **one
   biological unit**, not several. A cohort containing both is not as wide as its row count.
3. **A complete-separation claim is the case where this bites hardest.** *"All 3 CIC-DUX4 lines above the
   Ewing maximum"* reads as three independent observations. If two of the three are culture lines from two
   xenograft passages of one case, it is **two**, and `n = 2` is a direction and barely that.
4. **Existing artifacts are NOT retrofitted**, exactly as under ADR-0029, ADR-0031 and ADR-0032. The rule
   applies from here. Where an older claim is re-quoted in new work, the new work carries the counts.

**This is a PROVENANCE rule, not a statistical one.** It does not require collapsing replicates, averaging
within a patient, or restricting any analysis. It requires **saying what the n is.**

---

## 2. Why — the numbers, verified independently this session

Verified from **DepMap 24Q4 Public `Model.csv`**, sha256
`b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa`, **recomputed from the bytes on disk
in this session** and matching Sims 2, 14, 40, 41 and 43 — a **sixth** independent recomputation across
six nights.

### 2a. The CIC-DUX4 branch — the candidate's claim, confirmed

| ModelID | PatientID | Line | RRID | Age | Sex | Source |
|---|---|---|---|---|---|---|
| `ACH-000772` | **`PT-nDp3Xt`** | TE 441.T | `CVCL_1754` | 14 | Female | ATCC |
| `ACH-002795` | **`PT-5JIQX7`** | NCC-CDS1-**X1**-C1 | `CVCL_YL54` | 29 | Female | Academic lab |
| `ACH-002796` | **`PT-5JIQX7`** | NCC-CDS1-**X3**-C1 | `CVCL_YL55` | 29 | Female | Academic lab |

**3 lines, 2 patients.** `ACH-002795` and `ACH-002796` share `PatientID` `PT-5JIQX7`, are both recorded
Female / 29 years, and their names (`X1` and `X3`) identify them as culture lines from two xenograft
passages of one case. **So every "3 of 3 CIC-DUX4 lines" statement in Sims 29, 32, 34, 36, 40, 41, 43 and
44 is biologically a "2 of 2 patients" statement.**

⚠ **And note the interaction with ADR-0032, which makes it worse rather than better.** The one line from
the *other* patient — `ACH-000772` / `TE441T` — is the line under a **contested disease label** (DepMap
`CIC-DUX4 Sarcoma`; Cellosaurus `Rhabdomyosarcoma` under the same RRID `CVCL_1754`; night 16's
pre-registered criterion discharged this **in DepMap's favour inside DepMap's own data**, which is support
for the label and **not** a resolution of the disagreement). **So the branch is: two culture lines from one
patient, plus one line from a second patient whose label two resources disagree about.** Every verdict in
Sims 43 and 44 that states whether it *"survives dropping the contested line"* is, read through this ADR,
stating whether it survives **reducing to a single patient**.

### 2b. The Ewing branch — ⚠ WHICH THE CANDIDATE ADR DID NOT NOTICE, and which is the reason this rule is general rather than a CIC-branch footnote

Among the **51 lines DepMap 24Q4 `Model.csv` labels an Ewing subtype**:

> **51 lines · 45 unique patients · 3 patients contributing more than one line.**

| PatientID | Lines | Age / Sex |
|---|---|---|
| **`PT-IAac7b`** | **5** — `ACH-000052`/**A673**, `ACH-001007`/A673**STAG2KO16**, `ACH-001008`/A673**STAG2KO45**, `ACH-001009`/A673**STAG2NT14**, `ACH-001010`/A673**STAG2NT23** | 15 / Female |
| `PT-wGDMGe` | 2 — `ACH-000039`/SKNMC, `ACH-002160`/MCIXC | 14 / Female |
| `PT-NX1XUV` | 2 — `ACH-001029`/CHLA10, `ACH-001034`/CHLA9 | 14 / Female |

**`PT-IAac7b` is the decisive case, and it is a different and sharper problem than a shared patient.** Four
of those five rows are **engineered isogenic derivatives of A673** — two *STAG2* knockouts and two
non-targeting controls. They are not five lines from one patient; they are **one line plus four
constructs made from it.** A cohort that counts them as five independent Ewing lines is overstating its
width by four, and no patient-ID check alone would catch the *reason* — which is why §1 item 2 names
engineered derivatives separately.

**A673 is not an incidental line in this repository.** It is the line `L-V34-HLAB`'s first night rests on
(ENCODE A673 replicated peaks, *HLA-B* promoter H3K27me3 0.588), and `L-V34-HLAB` is one of the project's
**two `OWNER-READY` rows**.

### 2c. ⚠ What was NOT computed, named rather than left implied (ADR-0026)

**The patient counts for the two cohorts this repository actually computes on were NOT derived tonight.**
The 24-line **expression** Ewing cohort and the 27-line **CRISPR** Ewing cohort are subsets of the 51
labelled lines, and identifying which subset requires the expression matrix (506,628,654 B) and the CRISPR
matrix, **neither of which was re-downloaded this session**. So:

- **Known:** 51 labelled lines → 45 patients; the three multi-line patients are named above.
- **NOT KNOWN:** whether `PT-IAac7b`'s five rows, `PT-wGDMGe`'s two or `PT-NX1XUV`'s two fall inside the
  24-line expression cohort, the 27-line CRISPR cohort, both, or neither. **This is a statement about what
  was computed, not about the world.** It is **not** established that those cohorts are free of the
  problem, and it is **not** established that they contain it.
- **The next step, which is cheap:** re-run Sim 40's cohort-identity addendum with a `PatientID` join and
  an engineered-derivative flag, and publish `n_lines` / `n_patients` / `n_derivative_rows` per cohort per
  assay. That is a ten-line change to an existing script and it would make §2b exact.

---

## 3. Scope — wider than the candidate proposed, and why

`vector-comparison.md` §9 item 6 raised this as a fact about **the CIC-DUX4 branch**. §2b shows it is not
branch-specific: the comparator branch has the same defect and, in the A673 family, a worse variety of it.
Had the rule been adopted as a CIC-branch footnote, it would have licensed exactly the asymmetry this
project keeps catching itself in — **a discipline applied to the branch whose claims we doubt and not to
the branch we are implicitly treating as the reference.** ADR-0029 exists because of that same asymmetry.

So the rule is written for **any cohort claim in this repository**, cell-line or otherwise. For primary
tumour cohorts it is usually satisfied trivially and should be *stated* to be — e.g. Sim 44's *"14 CIC-DUX4
primary tumour biopsies"* is **14 lines, 14 patients, no derivatives**, which is a real advantage of that
cohort over any cell-line cohort and is worth saying out loud rather than leaving the reader to infer.

### What this ADR does NOT claim

- **It does not challenge any existing result.** Like ADR-0029, ADR-0031 and ADR-0032, it is a labelling
  rule. Sim 43's `ULBP3` separation and Sim 44's reproduction gate are exactly as true after it as before.
- **It does not say `n = 2` is worthless.** It says `n = 2` is a **direction**, and that a claim resting on
  two patients must not be written in a form that reads as three independent observations.
- **It does not require a statistical correction.** Nobody is asked to cluster, average or re-weight. The
  deliverable is two numbers instead of one.
- **It says nothing about any individual** (`SCOPE.md`).

---

## 4. Consequences, and what gets updated in the same change

| Where | What changes |
|---|---|
| `CLAUDE.md` §0 and golden rule 9 | the ADR-0031 corollary gains an ADR-0033 clause: a cohort claim names its independent units |
| `simulation-output/leads-register.md` | a row asserting a 3-of-3 CIC-DUX4 separation carries **"3 lines / 2 patients"**; night 17's rows carry it from the start |
| `simulation-output/findings-ranking.md` | the ADR-0029 "most important constraint on this register's own methods" entry is joined by this one |
| `sims/00-INDEX.md` | Sim 44's row states its cohorts as lines **and** patients |
| new sims | `MANIFEST.md`'s ADR-0031 coverage table gains `n_patients` and `n_derivative_rows` columns |

**Existing artifacts are not retrofitted.** Sims 29, 32, 34, 36, 40, 41 and 43 keep their wording; Sim 43
already records the 3-lines/2-patients fact in its own `RESULTS.md` §2 and `MANIFEST.md` §4, which is where
a reader of that sim will find it.

---

## 5. The one-line version

> **Rows are not units. Say how many patients, and say which rows are constructs — and if you did not
> compute it, say that instead of letting the row count pass for the answer.**
