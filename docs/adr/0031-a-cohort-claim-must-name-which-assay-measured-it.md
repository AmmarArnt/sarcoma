# ADR-0031 — A cohort claim must name which assay measured it

- **Status:** Accepted
- **Date:** 2026-12-27 (night 15)
- **Deciders:** nightly research lane (orchestrator), acting under the standing mandate of 2026-12-19.
  The owner was asleep and the mandate forbids stopping to ask.

## Context

Nights 11, 12, 13 and 14 each considered minting an ADR and each declined, on the ground that an
existing ADR already governed the case. That reasoning was right four times and it is wrong here.

**ADR-0029** split the DepMap "round-cell" cohort by **driver branch** — 24 Ewing + 3 CIC-DUX4 lines
pooled — and required that any claim against the pooled set report the branches separately. It is
silent on something it never had to consider: whether the lines in a branch are **the same lines from
one assay to the next**.

**ADR-0030** requires a reproducible quantity to declare its **estimator, thresholds and detection
floor** before the run. It governs *how a number is computed from a set of cells*. It says nothing
about *which cells*.

Sim 40 (night 15) surfaced the gap by accident. Its `K-40-E1` leg printed, in one sentence,
*"0 of 3 CIC-DUX4 lines and **27 of 24** Ewing lines are in the CRISPR matrix."* "27 of 24" is
arithmetically impossible. It was not a counting bug: it was **two different denominators**, printed
together because the script — like every prior sim in this lane — treated "the Ewing cohort" as one
thing. A post-hoc census then enumerated both:

| `OncotreeSubtype` | labelled in `Model.csv` | with expression | with CRISPR | **with BOTH** | expr-only | CRISPR-only | neither |
|---|---|---|---|---|---|---|---|
| **Ewing Sarcoma** | **51** | **24** | **27** | **17** | 7 | 10 | 17 |
| **CIC-DUX4 Sarcoma** | 3 | 3 | **0** | 0 | 3 | 0 | 0 |

**The lane's expression Ewing cohort and its CRISPR Ewing cohort share only 17 of their lines.** Seven
have expression and no CRISPR (`CBAGPN`, `CCLFPEDS0007T`, `CCLFPEDS0010T`, `CHLA218`, `CHLA32`,
`CHLA9`, `CHLA99`); ten have CRISPR and no expression (`ES4`, `ES5`, `ES8`, `EW1`, `EW16`, `EW22`,
`EW7`, `MCIXC`, `SCCH196`, `TC32`). Of the 51 lines DepMap labels *Ewing Sarcoma*, 17 have neither.

This is not a hypothetical defect. The worked example arrived the same week, from the V3
Synthetic-Lethality specialist (2026-12-26):

> *"`GPX4` is a dependency in **27/27 Ewing lines** (mean −1.569, selectivity −0.736) — and those are
> the **bulk, CD99-high** lines."*

The dependency half is a correct statement about **27 CRISPR lines**. The "and those are the CD99-high
lines" half is a statement about **CD99 expression**, which lives in a different matrix — and **only 17
of those 27 lines have CD99 measured at all** in this release. The sentence attributes two measurements
to one group of cells, and ten of the cells were measured for only one of them. The inference it
licenses — that ferroptosis induction is **disjoint** from the bulk-directed arm — is exactly the
inference that got a `[VERIFY]` tag the same night, and this gives it a **second, independent reason**
reached from provenance rather than from biology.

The general shape: **a dependency and an expression level are routinely joined in this repository as
though they described one population, and in DepMap they usually do not.** The CIC-DUX4 branch escapes
the problem only because it is empty on one side — 3 lines with expression, **0 with CRISPR** — which
is itself the n = 0 constraint that made `CLAUDE.md`'s "CDK4 is driver-robust" wrong, corrected the
same night.

## Decision

**Any claim about a cohort must name the assay that measured it, and any claim that joins two assays
must report the intersection.** Concretely, three obligations.

1. **Name the assay in the cohort statement.** Not *"the 27 Ewing lines"* but *"the 27 Ewing lines in
   the DepMap 24Q4 CRISPR matrix"* or *"the 24 Ewing lines with expression"*. Where a sim uses both,
   it states both counts and does not let one stand for the other.
2. **A cross-assay claim reports `n_both`.** If a sentence asserts something of the form *"these cells
   depend on X **and** are high in Y"*, it must give the number of lines in which **both** were
   measured, and that number — not the larger of the two — is the n the claim rests on. Where
   `n_both` is materially smaller than either cohort, say so in the same sentence.
3. **A sim that defines a cohort enumerates its assay coverage in its `MANIFEST.md`**, as a table with
   one row per subtype and columns for labelled / assay-A / assay-B / both. This is cheap: it is a set
   intersection over the first column of each matrix, with no download.

**This is a provenance rule, not a statistical one.** It does not say which cohort is correct to use,
and it does not prefer the intersection — restricting to the 17 shared lines would throw away real
data and is **not** required. It says the reader must be able to tell which cells a number came from.

## Consequences

- **`CLAUDE.md` §4 (sim conventions)** gains the assay-coverage obligation alongside the ADR-0030
  declaration requirement, and **golden rule 9** gains the corollary that "split by branch" does not
  imply "the same lines across assays".
- **`simulation-output/leads-register.md` §0** gains the rule that a row joining a dependency to an
  expression level must carry `n_both`.
- **Existing artifacts are NOT retrofitted**, exactly as under ADR-0029 and ADR-0030. A pre-night-15
  cross-assay claim is to be read as **not having established its intersection**, rather than as
  refuted. The way to upgrade one is to recompute the intersection, which costs nothing.
- **The GPX4 example is handled as a tag, not a retraction.** `chemosensitivity-ddr-cellstate-layer.md`
  FH-10.2 keeps its hypothesis and carries a `[VERIFY]` on the word "disjoint", for two independent
  reasons now: the bulk depends on GPX4 too (biology), and the CD99 clause is about a different set of
  lines (provenance). **The 27/27 dependency figure itself is not challenged and is not retracted** —
  this ADR is about what may be joined to it.
- **What this explicitly does NOT do.** It does not touch evidence tiers, Directness rungs, confidences
  or any kill criterion. It does not make any number more trustworthy — like ADR-0030, it makes numbers
  **attributable**. It does not apply outside cell-line resources with per-assay coverage; a primary
  tumour cohort where every sample has every assay needs nothing from it. And it does **not** mean a
  partially-covered cohort is unusable: 27 CRISPR lines are 27 real measurements.
- **Cost.** One table per manifest and one extra clause per cross-assay sentence. The honest trade-off
  is that it makes several existing sentences in this repository longer and less quotable, which is the
  point.

## Alternatives considered

- **Fold it into ADR-0029 as a clarification**, the way night 11 folded the pseudocount into ADR-0030
  §1. Rejected: ADR-0029 is specifically about the **driver branch**, and this is orthogonal to branch
  — it bites within a single branch, and it would have bitten identically if the cohort had never been
  split. Attaching it there would hide it from anyone reading ADR-0029 for its actual subject.
- **Fold it into ADR-0030.** Rejected for the closer call. ADR-0030's three declarables are estimator,
  thresholds and detection floor — all properties of **the computation**. Cohort membership is a
  property of **the input**, and stretching "free choices" to cover it would make that ADR mean
  "declare everything", which is not a rule anyone can check.
- **Require every cross-assay claim to be restricted to the intersection.** Rejected as too strong: it
  would discard 7 expression lines and 10 CRISPR lines from the Ewing cohort for no gain where the
  claim is single-assay, and it would make the 27/27 GPX4 figure unreportable even though it is
  correct.
- **Record it as a register row only**, which is what nights 11–14 did with their method findings.
  Rejected because those were constraints on **one resource or one leg** (`L-L1000-XPR-SELFCONTROL`,
  `L-METHOD-GATE-SITING`); this changes what every future sim must put in its manifest, which is the
  definition of framework-level in `CLAUDE.md` §10. It is **also** recorded as a register row
  (`L-METHOD-COHORT-IDENTITY`), as those were.
