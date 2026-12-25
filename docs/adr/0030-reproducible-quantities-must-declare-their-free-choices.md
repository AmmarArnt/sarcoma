# ADR-0030 — A quantity a later night must reproduce has to declare its free choices before the run

- **Status:** Accepted
- **Date:** 2026-12-25 (night 10 of the nightly research lane)
- **Supersedes:** nothing. **Extends:** ADR-0009 (the findings register and its maintenance rule),
  ADR-0025 (per-night confidence and the independence axes), ADR-0026 (stall provenance),
  ADR-0027 (data provenance when no file is downloaded) and ADR-0029 (split by driver branch).
- **Origin:** night 10, `sims/30-selectivity-estimator-reconciliation/` — opened to resolve night 9's
  `K-28-A0` adequacy failure
- **Context artifacts:** `sims/30-selectivity-estimator-reconciliation/RESULTS.md`,
  `sims/30-selectivity-estimator-reconciliation/selectivity_scan_by_estimator.csv`,
  `sims/30-selectivity-estimator-reconciliation/sim30_verdict.json`,
  `sims/28-slfn11-parp-top1-mediation/RESULTS.md` (`K-28-A0`),
  `sims/29-enpp3-driver-branch-primary/RESULTS.md` (`K-29-A0(b)`)

## Context

This lane's quality control rests on a single move: a later night **re-computes an earlier night's
headline number from the same data and checks it reproduces**, usually as the sim's first, pre-registered
adequacy gate. When that gate fails, the lane is supposed to treat the earlier figure as unreliable. On
night 9 it failed for the first time in a way that mattered.

`K-28-A0` compared night 9's independent reimplementation of round-cell drug selectivity against night
8's four published magnitudes. The result was **same sign, same rank order, and none of the four within
the 0.02 bar** (GDSC1 talazoparib −1.5135 vs −1.893; GDSC2 −1.4798 vs −1.500; GDSC1 olaparib −1.1837 vs
−1.310; GDSC2 −1.3942 vs −1.468). Night 9 applied the stated consequence — nothing was presented as
replicating night 8, and the register was annotated *"night 8's deltas should be read as
implementation-specific"*. That was the correct conservative call on the information available, and it
was also, as night 10 established, **the wrong diagnosis**.

Night 10 ran the obvious test that had never been run: a 2×2×2 factorial over the three choices the
definition of "selectivity" leaves free — the general-sensitivity aggregator (median | mean), the group
contrast (median | mean) and NaN handling (drop | keep). The outcome was unambiguous:

| Estimator (aggregator / contrast) | Cells reproducing night 8 within ±0.02 |
|---|---|
| **`median` / `median`** | **4 / 4** (max error **0.008**) |
| `mean` / `median` | 1 / 4 |
| `median` / `mean` | 0 / 4 |
| `mean` / `mean` (Sim 28's) | 0 / 4 |

`dropna` turned out to be **completely immaterial** — all eight cells identical in pairs. Night 8's
numbers were never wrong; both nights had computed a well-defined quantity, and they were **not the same
quantity**. Neither script said which one it was computing, because both authors treated the choice as an
implementation detail rather than part of the definition.

The failure mode generalises beyond estimators. The same night, `sims/29-*` nearly reported *"ENPP3 is
absent in CIC-DUX4 primary tumours"* off a microarray probe whose **total dynamic range across all 31
samples is 0.130 log₂** — a dead probe. What stopped it was a **detection-floor guard pre-registered as
leg (b) of the adequacy criterion**, written before the data were seen. The register also records
**five badly-specified thresholds in five nights** (most recently `K-27-D1`'s uncalibrated 5% cut against
an anchor whose maximum is 1.25%). Estimator, threshold and detection floor are the same category of
thing: **free choices that look like implementation and are actually definition.**

## Decision

### 1. A reproducible quantity must declare its free choices in the script, before the run

Any sim that computes a number a later night is expected to reproduce — in practice anything that enters
`RESULTS.md` as a headline figure, a `leads-register.md` row, or `findings-ranking.md` — must state, **in
the script, before the computation runs**:

1. **the estimator** — every aggregation and contrast statistic by name (`median` or `mean`, and over
   what grouping), not just the formula;
2. **every threshold**, with the anchor it was calibrated against; and
3. **the detection floor of the assay**, and what the script does with values at or below it.

"Declared" means present in the docstring or in the pre-registered criteria block, which is what a later
night reads. A number whose estimator is implicit in the code is **not a reproducible quantity** and a
later night's failure to reproduce it says nothing about either night.

### 2. An adequacy gate that fails must distinguish "wrong" from "a different quantity"

When a reproduction gate fires, the night may **not** conclude that the earlier figure is unreliable until
it has checked whether the two nights computed the same quantity. Where the free choices are few and
enumerable — as here, eight combinations over one cached dataset — **enumerate them**: it is cheap, and it
is the difference between retracting a correct result and correcting a wording. Where enumeration is not
possible, the night records the gate as **"not reconciled"**, which is weaker than both "reproduces" and
"does not reproduce", and names what it would take to tell them apart.

### 3. The consequence applied to night 9's annotation

Night 9's register wording *"night 8's deltas are implementation-specific"* is corrected to
**"estimator-specific"**, and **night 8's four figures stand and are not retracted.** This is a correction
to an annotation, not a retraction of a measurement, and both nights' numbers remain in the register with
the estimator each used now named.

### 4. A declared estimator does not make a result robust

Declaring the choice is a **provenance** requirement, not a validity claim. Where the choice changes a
conclusion, that must be reported as its own finding. Night 10's `K-30-C1` fired exactly here: the top of
the round-cell selectivity ranking is invariant (talazoparib rank 1 in both arms under all eight
estimators; GDSC2's top three always PARP), but **below rank three it is not** — GDSC1's top-5 is a union
of seven compounds and daporinad's decile moves 1 → 2. **A rank that moves with the estimator may not be
quoted without saying so.**

## Consequences

- **CLAUDE.md §4 (sim conventions)** gains the declaration requirement, alongside the existing real-data,
  manifest and `RESULTS.md` obligations.
- **`simulation-output/leads-register.md` §0** gains the rule that a quoted magnitude carries the
  estimator that produced it, and that a reproduction failure is **not** by itself grounds to retract.
- **Cost.** Enumerating estimators costs a run over cached data — Sim 30 downloaded nothing. The real cost
  is discipline: it adds a paragraph to every sim docstring, including the ones where the choice turns out
  not to matter (as `dropna` did not).
- **What this explicitly does NOT do.** It does not make any night's numbers more trustworthy; it makes
  them *comparable*. It does not apply retroactively — **existing artifacts are not retrofitted**, exactly
  as under ADR-0029 — so a pre-night-10 figure quoted without an estimator must be read as **not
  reproducible rather than reproduced**, and the way to upgrade it is to reconcile it, as Sim 30 did. It
  does not touch evidence tiers, Directness rungs or confidences: an estimator declaration is tooling
  provenance, and the `docs/12` boundary applies — **it is not evidence of anything.**
- **It cuts both ways.** The same rule that rescued night 8's figures would have required night 8 to
  declare the choice in the first place, and the register now carries a methodology row
  (`L-RC-SELECTIVITY-ESTIMATOR`) whose entire content is a constraint on how this lane's own numbers may
  be read.

## Alternatives considered

- **Mandate one estimator for the whole lane** (e.g. always `median`/`median`). Rejected: the right
  aggregator depends on the distribution, the lane does not know in advance which it will need, and a
  mandated default would silently become an undeclared choice again the first time a sim deviated.
  Declaring beats standardising.
- **Treat the night-9 gate failure as a retraction and move on.** Rejected on the evidence — the figures
  reproduce exactly under one estimator, so retracting them would have removed a correct result from the
  register, which is a worse error than carrying an ambiguous one.
- **Require full re-derivation of every earlier number each night.** Rejected as unaffordable and as the
  wrong target: the problem was never arithmetic, it was an undeclared definition.
- **Fold this into ADR-0009's maintenance rule** rather than a new ADR. Rejected: ADR-0009 governs *what
  goes in* the register, this governs *what a number means* once it is there, and the detection-floor leg
  reaches sims that never touch the register.
