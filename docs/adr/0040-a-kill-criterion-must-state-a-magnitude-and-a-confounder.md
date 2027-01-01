# ADR-0040 — A kill criterion must state a magnitude and a confounder it has to survive, not merely an existence condition

- **Status:** Accepted
- **Date:** 2027-01-01 (night 22 of the nightly research lane)
- **Supersedes:** nothing. **Extends:** ADR-0030 (a reproducible quantity must declare its free choices
  before the run) and ADR-0034 (a pre-registered criterion must be checked against the defect it was
  written for). **Constrains:** every future `sims/*` script and every vector-lead mandate.
- **Origin:** proposed **by the `mrna-vaccine-research` lane itself** on night 21 (2026-12-31), in the
  register row `L-MRNA-CRITERION-TOO-LENIENT`, after that lane convicted **three of its own six**
  pre-registered criteria in a single night. Night 21's handoff §9 item 6 recorded it as *"a candidate ADR
  if a third night sees it; not written tonight."*
- **Context artifacts:** `simulation-output/leads-register.md` rows `L-MRNA-CRITERION-TOO-LENIENT` and
  `L-MRNA-FALSIFIER-ALREADY-ANSWERED`; `handoff/HANDOFF.md` night 21 §5.4 and §9 item 6, night 19 (`K-19-A`);
  `sims/56-cta-construct-antigen-primary-tumour/RESULTS.md` (`K-56-B1`);
  `sims/55-chromatin-class-i-axis/RESULTS.md` (clause (v));
  `sims/59-cdh4-rcadherin-branch-check/` (the first sim written to this rule)

## Context

This lane's central quality move is **pre-registration**: a sim declares, in its script, before the run,
what result would kill the lead it is testing. That discipline has held remarkably well — no gate has been
re-cut after a failure for four consecutive nights, and lanes routinely report criteria as pre-registered
even when the pre-registered form is the one that makes them look worst.

**The discipline that has NOT held is calibration.** Over three nights the project accumulated five
instances of the same defect, in both directions, across three different agents:

| Night | Criterion | What it asked | What it should have asked |
|---|---|---|---|
| 19 | `K-19-A` | mRNA lane; convicted by the lane itself | too easy to clear |
| 21 | `K-56-B1` | Does `MAGEA4` sit **at or below a 10th-percentile background floor**? | Does it sit **below an EXPRESSED bar**? It cleared the floor **while sitting at the 36.37th percentile, rank 11,857 of 18,960** — i.e. at background. **The corrected form fires; the pre-registered form did not** |
| 21 | `K-21-F` | Does an HDACi × doxorubicin DNA-repair divergence **exist**? | Does it **survive adjustment for proliferation / cell-cycle arrest**? It exists, and **does not survive** — the authors' own E2F adjustment puts the robust interval at **−0.516 to +0.010, spanning zero** |
| 21 | `K-21-E` | A **compound** criterion, two clauses joined | Its operative clause held and its *"mechanistically distinct"* clause was **false**. **A compound criterion whose halves split is a badly-written criterion** |
| 21 | Sim 55 clause (v) | V4; held an **Input** track to an **H3K27ac** background threshold | ⭐ **Too STRICT — a gate can be mis-specified in EITHER direction**, which is a genuinely new entry in this project's defect catalogue |

Three of these are the **same failure mode in the same direction**: an **existence bar written where a
magnitude bar or a survives-confounding bar was needed.** The mRNA lane's own verdict on itself is the
cleanest statement of the problem:

> *"That is the most important methodological output of the night and it is about me, not the data."*

Night 21's honest summary of the pattern was that **this project is now better at DECLARING criteria than at
CALIBRATING them.** An existence bar is cheap to write and almost always clears, because in a
high-dimensional expression matrix *something* is nearly always present, nearly always different, and nearly
always correlated with something. A criterion that almost always clears is **not a falsifier** — it is a
formality that produces the *appearance* of pre-registration while protecting the lead it was supposed to
endanger.

⚠ **The defect is more dangerous than an ordinary error precisely because every surrounding process worked.**
Every one of the five was declared in advance, evaluated in the declared order, reported with its
pre-registered verdict, and never rewritten after the fact. **The paperwork was impeccable and the
instrument was blunt.**

## Decision

**Every kill criterion, adequacy-gate clause and forward-hypothesis falsifier written anywhere in this
repository must state both of the following, in the script, before the run:**

1. **A MAGNITUDE.** A threshold that a result must cross, with the quantity and the units named — not
   "is present", "is expressed", "differs", "is correlated", "exists". Where the natural bar is a
   distributional one, **the bar must be the one that answers the question asked**: an *expressed* bar for an
   expression question, not a *background* bar; a *replication-programme* margin for a specificity question,
   not a bare fold change.
2. **A CONFOUNDER IT MUST SURVIVE.** The single most plausible alternative explanation for the result, named
   in advance, **together with the verdict that alternative pre-commits the criterion to.** If the confounder
   cannot be excluded by the run, the criterion must say so in advance and must pre-commit to the weaker
   reading — so that a non-firing criterion yields *"not closed"* rather than *"established"*, and
   *"not shown to differ"* rather than *"the same"*.

**Three corollaries, each earned by one of the five instances above:**

- **No compound criteria.** A criterion joining two clauses must be split into two criteria, each with its own
  magnitude and confounder. `K-21-E`'s halves split, and a criterion whose halves can disagree has no single
  verdict to report.
- **A gate may be mis-specified by being too STRICT.** Sim 55's clause (v) held an Input track to an H3K27ac
  threshold, and the consequence was a lane forbidden to read its own result. **Over-strictness is a defect of
  the same class as over-leniency and is recorded the same way** — and, per ADR-0034, **neither is grounds to
  re-cut the bar after seeing the data.**
- **Grep before you pre-register.** `L-MRNA-FALSIFIER-ALREADY-ANSWERED` records a falsifier written against a
  quantity another lane had **already computed two nights earlier**. The cheap remedy the lane proposed
  against itself stands: **`grep sims/*/*_per_gene.csv` for a gene before pre-registering a criterion about
  it.**

**What this ADR does NOT do.** It does not retrofit existing artifacts (ADR-0030's rule: provenance, not
statistics; existing artifacts are not retrofitted). **The five criteria above keep their pre-registered
verdicts exactly as reported.** A criterion convicted of being mis-specified is **not** thereby a criterion
that fired — `K-56-B1` is still reported as not firing, with the conviction beside it. **Nothing here
licenses re-scoring a past night.**

## Consequences

**Good.**

- A criterion that states a magnitude and a confounder **can actually fail**, which is the entire point of
  writing one. The cost of the discipline is paid in the ten minutes it takes to ask *"what is the most
  plausible boring explanation, and what does it commit me to?"*
- ⭐ **It was applied to the orchestrator before it was asked of anyone else.** `sims/59-*` — written the same
  night this ADR was minted — declares **two bars rather than one** (background floor **2.1647** *and* an
  expressed bar **3.6732**, the latter operative, explicitly because of `K-56-B1`), and both of its criteria
  carry a pre-committed confounder clause. `K-59-A1` did not fire, and **its confounder clause is what keeps
  the result reading "the route is NOT CLOSED" rather than "CDH4 is expressed on the tumour cells"** —
  a materially weaker and materially more honest claim than the same number would otherwise have supported.
  `K-59-B1` fired, and **its confounder clause is what forced both readings of the firing to be recorded**
  rather than only the one that suited the lane.
- It gives the pre-output check a concrete, mechanical thing to look for, which a `model: sonnet` helper can
  verify without reasoning about biology: *does every criterion name a number and an alternative?*

**Bad, and accepted.**

- ⚠ **It raises the cost of writing a sim**, and a lane under budget pressure will be tempted to name a
  confounder pro forma. **A pro-forma confounder is a new way to fail this ADR**, and the next night that
  catches one should record it here rather than quietly fixing it.
- ⚠ **It does not make anyone better at GUESSING the right magnitude.** A declared bar can still be the wrong
  bar. What it guarantees is that the bar is **visible in advance and auditable afterwards** — which is what
  let the mRNA lane convict itself in the first place. **This ADR institutionalises that self-conviction; it
  does not prevent the error.**
- ⚠ **Two of the five instances were caught by the agent that committed them, not by review.** That is the
  healthy version and it is also fragile: it depends on lanes continuing to red-team themselves under
  `sarcoma-pre-output-check`. **If self-conviction stops, this ADR has no enforcement mechanism.**

## Compliance

Every agent mandate in `agent-mandates/` inherits this through the `sarcoma-contract` skill and
`sarcoma-pre-output-check`. **Mechanically checkable form, for the pre-output check:**

> For each pre-registered criterion: (a) does it name a numeric threshold and the quantity that threshold
> applies to? (b) does it name one alternative explanation and the verdict that alternative pre-commits it
> to? (c) is it a single clause rather than a conjunction? **If any answer is no, the criterion is not
> pre-registered to this repository's standard and must be rewritten BEFORE the run — never after.**
