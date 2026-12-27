# ADR-0032 — A cohort claim must name the resource that assigned the label, and check whether the resources agree

- **Status:** Accepted
- **Date:** 2026-12-27 (night 16)
- **Deciders:** nightly research lane (orchestrator), acting under the standing mandate of 2026-12-19.
  The owner was away and the mandate forbids stopping to ask.
- **Supersedes:** nothing. **Extends:** ADR-0029 and ADR-0031.

## Context

This lane now has three rules about cohorts, and night 16 found that they stack up one short.

| ADR | What it governs | What it is silent on |
|---|---|---|
| **0029** | the cohort must be **split by driver branch** (24 Ewing + 3 CIC-DUX4 pooled), with the three CIC-DUX4 values given individually | whether the lines in a branch are the same lines from one assay to the next |
| **0031** | **name the assay** that measured the cohort, and report **`n_both`** for any cross-assay claim | whether the **label** that put a line in the branch is itself agreed |
| **0030** | declare the **estimator, thresholds and detection floor** before the run | *how* a number is computed, never *which cells* |

All three take the subtype label as given. Night 16's Sim 41 found that the label is not given.

While looking for a route to execute `L-V1-CDK-BRANCH-RESISTANCE`'s own pre-stated drug-sensitivity
falsifier, the run read Cellosaurus and the Sanger Cell Model Passport live for each of the three
CIC-DUX4 lines. One of the three came back with a **different disease**:

| Resource | Record | Disease label |
|---|---|---|
| **DepMap 24Q4 `Model.csv`** | `ACH-000772`, `StrippedCellLineName` `TE441T`, `SourceType` ATCC, `CatalogNumber` **CRL-7767**, `RRID` **CVCL_1754** | **`CIC-DUX4 Sarcoma`** — in *both* `OncotreePrimaryDisease` and `OncotreeSubtype` |
| **Cellosaurus** (`api.cellosaurus.org`, read live 2026-12-27) | **`CVCL_1754`** — the *same* RRID | **Rhabdomyosarcoma** |

Two primary resources, one RRID, two diseases. **That is one of three lines — one third of the entire
CIC-DUX4 branch this project computes on.**

Four things make it worse than a stray annotation difference.

1. **The conflict is unresolved, and the lane could not resolve it.** Two PubMed searches were run and
   both came back empty of anything on point: `"TE-441.T" OR "TE441.T" OR "TE 441.T"` (27 records, none
   mentioning the line in title or abstract) and `"CIC-DUX4" AND cell line AND (rhabdomyosarcoma OR
   misclassified OR reclassif*)` (one record, PMID 28643791, about EWSR1 fusions and PAX7 — not on
   point). The ATCC `CRL-7767` product record, the Cell Model Passport publication links and the DepMap
   portal's own provenance notes were **not** searched. Per ADR-0026 that is a statement about the
   search and not about the world, and the honest state is **unresolved in both directions**.
2. **`TE441T` is the line that behaves differently.** In Sim 41 it is the only one of the three with
   `CDK6` above the detection floor, the only one below the Ewing `RB1` minimum, and the lowest
   `CCND2`. A contested label sitting on the atypical member of an n = 3 group is the worst possible
   place for it to sit.
3. **It is the only one of the three with any third-party data at all.** Cellosaurus cross-references
   `CVCL_1754` to GDSC, Cell Model Passport, PharmacoDB, LINCS_LDP, Cosmic-CLP and ChEMBL-Cells, while
   `NCC-CDS1-X1-C1` (`CVCL_YL54`) and `NCC-CDS1-X3-C1` (`CVCL_YL55`) are cross-referenced to **DepMap
   and Wikidata only**. So **every route out of DepMap for this branch runs through the one line whose
   membership of the branch is in question.**
4. **ADR-0031's own machinery made it visible and could not have caught it.** `n_both` counts how many
   lines were measured by both assays. It cannot notice that the resources disagree about what the line
   *is*. Reporting `n_both = 1` for the CIC-DUX4 branch in GDSC2 is perfectly correct and perfectly
   uninformative about the label.

The general form: **this lane has been treating a disease label as a measurement. It is an annotation,
it has a provider, and providers disagree.** ADR-0031 made the lane name the assay; it did not make it
name the annotator.

## Decision

**A cohort claim must name the resource that assigned the label, and, where the cohort is small enough
that one line matters, must check whether the resources agree.** Concretely:

1. **Name the labelling resource and the field, not just the assay.** Write *"the 3 lines DepMap 24Q4
   `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`"*, never *"the 3 CIC-DUX4 lines"*. The
   assay-naming requirement of ADR-0031 stands unchanged and is additional, not replaced: a claim now
   names **which resource labelled the cohort** *and* **which assay measured it**.
2. **For any branch with `n <= 5`, cross-check every member's label against a second resource** —
   Cellosaurus by RRID is the cheap default, and it is one HTTP call per line. Record the result per
   line in the sim's `MANIFEST.md`, including agreement, not only disagreement.
3. **A disagreement is recorded as a conflict and never resolved by assertion.** Name the searches run
   and the sources not searched (ADR-0026). Do **not** drop the line, do **not** keep it silently, and
   do **not** pick the label that suits the result. Where a conflict exists, **every claim resting on
   that branch carries it**, in the sentence that states the claim and not in a footnote.
4. **Where a contested line is the atypical member of the group, say so explicitly.** The sensitivity
   of an n = 3 direction to its one deviant member is exactly what ADR-0029's "n = 3 is a direction"
   warning is about, and a contested label makes it sharper.
5. **Existing artifacts are NOT retrofitted.** As with ADR-0029 and ADR-0031, this binds new work.
   Sim 41's own `RESULTS.md` §7b and `MANIFEST.md` §3 are the reference implementation.

**This is a provenance rule, not a statistical one.** It does **not** require excluding a contested
line, it does **not** require restricting any analysis, and it does **not** make an n = 3 result into an
n = 2 result. It requires that a reader can see whose label put each cell in the group.

## Consequences

- **`CLAUDE.md` is updated**: a new bullet in §4's conventions-for-a-new-sim block, a line in the
  golden-rule-9 ADR-0029/0031 cluster, and a row in the §0 table pointing at Sim 41.
- **Every future branch-split sim costs three extra HTTP calls.** That is the whole cost, and it is
  negligible against the cost of a branch claim resting on a miscategorised line.
- **It generalises past DepMap.** The same rule covers GEO series characteristics fields, Cell Model
  Passport cancer types, ATCC product descriptions and any registry that assigns a disease to a model.
- **It creates one new standing obligation and no new artifact type.** No new team, no new axis, no new
  file. It is a line in a `MANIFEST.md`.
- **Honest trade-off: it cannot resolve anything.** Cross-checking tells you that two resources
  disagree; it does not tell you which is right. Night 16 is the worked example — the check fired, the
  literature searches failed to settle it, and the compliant output is a conflict carried forward rather
  than a decision. **That is the point**: the alternative was a silent assumption, which is worse than a
  stated unknown.
- **It does NOT weaken Sim 41's results.** `CCNE1`'s complete separation holds with or without
  `TE441T` — `TE441T` is the *highest* of the three. What it bounds is the `RB1` leg, which `TE441T`
  alone carries, and that leg was already reported as weak on its own merits.

## Alternatives considered

- **Treat it as covered by ADR-0031.** Rejected, and this is the close call, because nights 11–14 each
  declined to mint an ADR on exactly that reasoning and were right four times. ADR-0031 is about *which
  cells were measured by which assay*; the label conflict is about *what the cell is*. The two are
  orthogonal, and ADR-0031's `n_both` was computed correctly tonight while being blind to the problem,
  which is the clearest possible demonstration that it does not cover the case.
- **Treat it as covered by golden rule 1 (no fabricated citations).** Rejected. Nothing was fabricated;
  both labels are real, sourced and live. The failure mode is a silently-chosen annotation, not an
  invented one.
- **Exclude `TE441T` from the CIC-DUX4 branch pending resolution.** Rejected on two grounds. It would
  take the branch to n = 2 on an unresolved question, and it would resolve by assertion in the
  *opposite* direction — Cellosaurus's legacy label is not more authoritative than DepMap's current one.
  Recording the conflict is the conservative reversible option; dropping the line is not reversible once
  downstream artifacts are written against n = 2.
- **Require the intersection of labels across resources** (keep only lines every resource agrees on).
  Rejected for the same reason ADR-0031 does not require an assay intersection: it is a statistical
  restriction dressed up as a provenance rule, and it would silently shrink cohorts that are already at
  n = 3.
- **Resolve it by reading the ATCC record and the primary literature tonight.** Deferred rather than
  rejected. It is the right next step and it is named in the night-16 handoff as such; it was not done
  tonight because the searches that were run came back empty and the remaining routes needed more
  session budget than the night had. **Deferring a resolution and recording the conflict is different
  from concluding there is no answer.**

## Addendum — the worked example got an ending the same night (2026-12-27)

The last alternative above says resolving the conflict was *deferred, not rejected*. One route turned out
to be cheap enough to run before the night closed, and it was **pre-registered before the data was read**:
`addendum_sim41_fusion_discharge.py`, criterion `K-41-F1`, quoted verbatim from the register row —
*"if the DepMap fusion-call table records a CIC::DUX4 fusion call for `ACH-000772`, the conflict
discharges in DepMap's favour; if it records none, the doubt hardens."*

**It records one.** `OmicsFusionFiltered.csv` (DepMap 24Q4 Public, sha256
`4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6`, computed in session) carries
`ACH-000772` → **`CIC--DUX4`**, 9 junction reads, 20 spanning fragments, FFPM 0.5429. Outcome **(a)**:
**discharges in DepMap's favour.**

**What this changes in this ADR: the example's ending, and nothing in the decision.**

- The **rule stands exactly as written.** It is what surfaced the conflict in the first place, and the
  disagreement is still live *at the annotation layer* — Cellosaurus still labels `CVCL_1754`
  Rhabdomyosarcoma and has not been shown to be wrong. The discharge is **within DepMap's own data**,
  which is **not independent of DepMap**. Clause 3's "never resolved by assertion" is satisfied by
  evidence, not waived.
- The **"it cannot resolve anything" consequence is softened, not deleted.** Cross-checking still cannot
  say which resource is right. What night 16 adds is that a cross-check can sometimes be *discharged* by
  asking the disagreeing resource for its molecular support — and that a pre-registered criterion is what
  makes that discharge trustworthy rather than motivated.
- **Clause 4 (the contested line is the atypical member) still binds.** `TE441T` is still the only one of
  the three with `CDK6` above the floor, the only one below the Ewing `RB1` minimum, and the lowest
  `CCND2`, and the `RB1` leg still rests on it alone.
- **A caution the check itself produced, which strengthens clause 3.** The same table has **no**
  CIC-involving call for `ACH-002795` / `NCC-CDS1-X1-C1`, a line **PMID 31898195 independently reports as
  a patient-derived CIC-DUX4 line** (9 total call rows against `TE441T`'s 247). A filtered short-read
  fusion table therefore **misses a real CIC::DUX4 junction inside this very branch**, as PMID 24950227
  predicts. **Read a positive call as support and a negative call as very nearly nothing** — and never
  run this criterion in reverse to cast doubt on a line's label.

The ATCC `CRL-7767` product record and the DepMap portal's provenance notes remain **NOT SEARCHED**
(ADR-0026), and the night-17 handoff keeps them.

---

*Night 16, 2026-12-27. Research simulation / hypothesis generation only — not medical advice, not a
diagnosis.*
