# ADR-0025 — Era-B correction protocol, and the nightly lane's standing mandate

- **Status:** Accepted
- **Date:** 2026-12-19
- **Supersedes:** nothing. **Amends:** ADR-0022 (Era-A/Era-B demarcation), ADR-0020 (evidence-refresh lane),
  ADR-0009 (findings-ranking maintenance).

## Context

Two framework-level things happened in the nightly research lane on 2026-12-19 and neither was recorded in
the decision log.

**1. Era-B artifacts needed correcting, and the rules did not say how.** ADR-0022 established that Era-A
artifacts are **preserved, not retro-edited**, and that `CASE-BASELINE.md` is an Era-B document. It did not
say what happens when an **Era-B** artifact turns out to be wrong. Night-1 verification found that two
numbers in the Era-B spine are unsupported by their cited sources, and one of them
(the "~30% of CIC patients respond well" figure) was the **calibration target** for Sim 10's driver
posteriors — i.e. the thing `CASE-BASELINE.md` §3 reports as the current belief about the case.
Without a rule, the choices were to edit silently or to leave a known-wrong number in a Tier-1 file.

**2. The owner issued a standing mandate** (write access, bolder in-silico work, and a multi-night
corroboration gate before anything reaches them). It was written into `.claude/agents/orchestrator.md` and
`handoff/HANDOFF.md` on night 2, and a new standing deliverable — `simulation-output/leads-register.md` —
was created for it. A new standing deliverable and a change to what may reach the owner are both
framework-level and belong in the log.

## Decision

### 1. Era-B correction protocol

When an Era-B artifact is found to be wrong:

1. **Correct the canonical baseline in place.** `CASE-BASELINE.md` is editable. Mark each correction with a
   dated inline box or strike-through so the previous claim stays visible — **do not silently overwrite a
   number a reader may have quoted.**
2. **Do not rewrite a superseded sim.** Add a **correction banner** to its `RESULTS.md` naming what is
   superseded and what still stands, and write the re-derivation as a **new sim**. The superseded sim
   remains the record of what was concluded under the retracted inputs — the same discipline ADR-0022
   applies to Era A, extended to a superseded Era-B artifact.
3. **Write a dated correction record** (`era-b-correction-record-YYYY-MM.md`) listing, per artifact: the old
   text, the new text, and the verification that forced the change.
4. **Propagate in the same change** to the registers and layers the number reached, per ADR-0009.
5. **A retracted number is not replaced by a guess.** If no verified replacement exists, say so and widen
   the uncertainty. The absence of a verified figure is itself recorded as a finding.

### 2. Simulation design requirements (mandate item 3)

Every simulation must state, **before the run**: what result would **kill** the lead, and a **calibrated
confidence** on each claim it reports. Confidence is in the **computation**, never a promotion of the
evidence tier. "Bolder" means more computational work — structural, expression, perturbation, network,
reanalysis — and **never weaker evidence standards**. The golden rules are unchanged.

### 3. `simulation-output/leads-register.md` is a standing deliverable (mandate item 4)

One row per lead per night, appended never overwritten. A night counts as **independent** corroboration
only if **data, method, assumption or direction** differed. **Nothing reaches the owner on a single
night**; `OWNER-READY` requires ≥3 independent nights. **A kill criterion that fires, fires** — `KILLED` is
available on the first night, because the multi-night rule governs promotion, not refutation.

### 4. Retraction watch runs with two passes

ADR-0020's retraction/correction watch must screen load-bearing identifiers **both** on `esummary`
**publication type** (catches formal retractions, errata, expressions of concern) **and** on
**title-vs-claim match** (catches a PMID that simply points at the wrong paper). The second pass is what
caught `PMID 42022387` on 2026-12-19; the first pass alone would have missed it.

## Consequences

- Tier-1 files are no longer frozen, but every correction is auditable and reversible by inspection.
- Superseded sims accumulate rather than disappear, so the repository keeps a record of *why* beliefs moved.
- A lead can now be killed quickly and cheaply, which is the point — the register treats a fired kill
  criterion as its most valuable entry.
- The cost: `CASE-BASELINE.md` grows correction boxes over time. Accepted; legibility of the correction
  history is worth more than a clean file.

## Related

ADR-0008 (driver as latent variable) · ADR-0009 (findings-ranking maintenance) · ADR-0020 (evidence-refresh
lane, symmetric) · ADR-0021 (chemo-response cell-state layer) · ADR-0022 (Era-B baseline) ·
`simulation-output/era-b-correction-record-2026-12.md` · `sims/13-era-b-posterior-recalibration/` ·
`sims/12-lw1-watchdog-accumulation/`
