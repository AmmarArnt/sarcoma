# ADR-0029 — A "round-cell-specific" claim from DepMap is an EWING-specific claim until it is split by driver branch

- **Status:** Accepted
- **Date:** 2026-12-24 (night 9 of the nightly research lane)
- **Supersedes:** nothing. **Extends:** ADR-0022 (Era-B case baseline and the no-P0-anchor rule),
  ADR-0026 (stall provenance and what an `OWNER-READY` promotion must carry), and golden rule 9
  (driver applicability).
- **Origin:** night 9, `sims/27-enpp1-ectoenzyme-route/` criterion `K-27-H1`
- **Context artifacts:** `sims/27-enpp1-ectoenzyme-route/RESULTS.md` §6,
  `sims/27-enpp1-ectoenzyme-route/data/sim27_addendum_verdict.json`,
  `sims/25-nad-reconciliation-kmo/RESULTS.md`, `simulation-output/leads-register.md`

## Context

This lane routinely computes "round-cell-specific" expression claims against DepMap's round-cell set.
That set is **24 Ewing Sarcoma lines and 3 CIC-DUX4 Sarcoma lines**, pooled under one `OncotreeSubtype`
grouping, and the pooled median is reported as the lineage value. Night 8 noticed the problem for one
gene and recorded it as the largest correction of that night: night 7 had logged `L-NAD-kmo` as
*"fusion-agnostic"*, and in fact **all three CIC-DUX4 lines are *KMO*-null at complete separation**
(0.345 / 0.642 / 0.227 vs an Ewing median of 5.138), with *QPRT* separating identically.

Night 9 hit it again, twice, from an unrelated direction: ***ENPP3*** (0.000 / 0.000 / 0.000 vs Ewing
2.888) and ***ENPP1*** itself (0.275 / 0.070 / 0.903 vs Ewing 3.205) in `sims/27-*`. At that point it
stopped being a property of particular genes and became a question about the cohort, so `K-27-H1` was
pre-registered to test it directly, with the obvious artefactual alternative — that the three CIC-DUX4
lines are simply lower across the board for depth or quality reasons — scored alongside as a control.

**The result is unambiguous:**

| Gene set | All three CIC-DUX4 lines below the Ewing median |
|---|---|
| Genes this lane has called "round-cell-elevated" (*KMO*, *QPRT*, *ENPP3*, *ENPP1*, *ENTPD1*, *SLFN11*, *ALPL*) | **7 / 7** |
| Housekeeping controls (*ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA*) | **0 / 5** |
| Lineage markers (*NKX2-2*, *PAX7*, *CD99*) | 3 / 3 |

The housekeeping set excludes the depth/quality explanation. The lineage-marker set shows **this is real
biology, not a defect**: *NKX2-2* and *PAX7* are definitional for the EWSR1::ETS program and CIC-DUX4
tumours do not run it, and even *CD99* — the marker the whole "round-cell" category is built on — is
lower in the CIC-DUX4 lines. **DepMap's round-cell grouping is histological, not transcriptional.**

The consequence is specific to this project rather than general: `CASE-BASELINE.md` §5a establishes that
this case has **no P0 anchor** and that **D1 cryptic CIC-DUX4 (0.311) and D4 phenocopy (0.306) are tied
with overlapping 90% CIs**. So the branch that the pooled median systematically speaks for — Ewing, 24 of
27 lines — is *not* the branch carrying the greater claim on this phenotype, and a pooled "round-cell"
statistic silently converts a P1 Ewing observation into a claim about a family that includes the D1
branch the index phenotype may actually sit on.

Golden rule 9 already requires flagging fusion-dependent ideas. What it did not do is require **checking**
whether an apparently fusion-agnostic expression claim is in fact fusion-contingent, and three nights in
a row the answer has been that it was.

## Decision

### 1. Split by driver branch, in the same output

Any claim of the form *"gene / node X is elevated (or depleted) in round-cell sarcoma"* derived from the
DepMap round-cell set — in a `RESULTS.md`, a `leads-register.md` row, `findings-ranking.md`, or any
`simulation-output/` layer — **must report the 24 Ewing lines and the 3 CIC-DUX4 lines separately, with
the three CIC-DUX4 values given individually**, alongside any pooled figure. A pooled median on its own is
not reportable output.

### 2. The default reading is EWING-specific

Where the split has not been done, the claim **is to be read, and written, as an Ewing / EWSR1::ETS
claim** — **P1 on the Directness ladder** — and not as a round-cell-family claim. This is the default, not
a caveat to be added if someone remembers.

### 3. n = 3 is a direction, and `p ≈ 3.4 × 10⁻⁴` is a floor

Three CIC-DUX4 lines cannot establish anything about the D1 branch. Every split is a **direction**, and
`p = 3.4 × 10⁻⁴` is the attainable Mann-Whitney floor at n = 3 vs 24 — so **every such p means complete
separation, not a precise probability** (the Sim 19 lesson, restated for this cohort). State "complete
separation, n = 3" rather than quoting the p-value as if it carried information it does not.

### 4. Retrofitting is explicitly NOT required

Era-A artifacts are never retro-edited (ADR-0022) and existing Era-B artifacts are **not** to be rewritten
for this. Where an existing claim is revisited by a later night, the split is done **then**, in the new
artifact, and the correction recorded there — the way nights 8 and 9 handled `L-NAD-kmo` and
`L-RC-ENPP1`.

## Consequences

- **`CLAUDE.md` is updated** — golden rule 9 gains the split obligation, and §0's "Where each kind of
  question is already answered" table gains a pointer to this rule.
- **`leads-register.md` gains the obligation** for new rows; three existing rows are re-stated under it on
  night 9 (`L-RC-ENPP1`, `L-RC-PARP-TOP1`, and the new `L-RC-ENPP3`).
- **It makes several of this lane's leads weaker, on purpose.** `L-NAD-kmo`'s expression half,
  `L-RC-ENPP1`, `L-RC-ENPP3` and `L-RC-PARP-TOP1` are all now explicitly Ewing-branch claims. That is the
  honest state and the rule exists to stop it being quietly forgotten a fourth time.
- **It does NOT say the D1 branch is unimportant, nor that these nodes are absent in CIC-DUX4 tumours.**
  Three cell lines are not a cohort, and no CIC-DUX4 *tissue* expression evidence was used here at all.
  The rule is about what may be **claimed**, not about what is true.
- **It does NOT apply to fusion-agnostic data layers** — normal-tissue atlases, chromatin from a single
  named model, or any analysis where the round-cell set is not the unit of comparison. It is specific to
  claims computed against the pooled DepMap round-cell cohort.
- **Cost:** every such claim now needs three extra numbers. That is small, and the alternative is the
  error this lane has made on three consecutive nights.

## Alternatives considered

- **Drop the 3 CIC-DUX4 lines from the round-cell set and call it the Ewing set.** Rejected: it would
  discard the only CIC-DUX4 cell-line evidence this lane has, and that evidence is exactly what produced
  the three corrections. The problem is pooling without reporting, not the lines' presence.
- **Require n ≥ 10 CIC-DUX4 lines before any split is reported.** Rejected: no such cohort exists
  publicly, so the rule would be unsatisfiable and would amount to permission to keep pooling.
- **Handle it as a caveat sentence in `sarcoma-contract` rather than an ADR.** Rejected: it changes what
  counts as reportable output and it corrects a recurring error across three nights, which is the
  threshold `docs/adr/README.md` sets for a framework-level record.
- **Treat it as a defect in DepMap's `OncotreeSubtype` labelling.** Rejected on the evidence: the
  lineage-marker controls show the grouping is a faithful *histological* grouping. The labels are not
  wrong; using them as a transcriptional cohort is.
