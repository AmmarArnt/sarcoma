# ADR-0034 — A pre-registered criterion must be checked against the defect it was written for

**Status:** Accepted
**Date:** 2026-12-29 (night 18)
**Supersedes:** nothing. **Extends:** ADR-0030 (declare the free choices before the run), and the
standing "evaluate the adequacy gate first" rule.
**Raised by:** Sim 45 Arm B / B2 (`sims/45-cohort-independent-units-census/`), which pre-registered a
criterion, satisfied it, and then found that satisfying it established nothing — **because the criterion
did not test the defect it had been written to catch.**

> Research and hypothesis generation only. Nothing in this ADR is a treatment, testing or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`).

---

## 1. The decision

> **Declaring a criterion before the run does not make it the RIGHT criterion. A pre-registered kill
> criterion carries, with its outcome, an explicit statement of WHICH DEFECT it would catch and which it
> would not — and where a worked instance of that defect already exists, the criterion is checked against
> that instance before the run.**
>
> **A criterion that the known instance of the defect would have PASSED is mis-specified, and its
> non-firing is reported at near-zero confidence rather than as a clean result.**

Concretely, from night 18 onward:

1. **Name the defect, not just the test.** A criterion reads *"fires if X, which would catch defect D"* —
   not merely *"fires if X"*.
2. **Back-test against the known instance.** Where the lane already has a concrete example of D (a
   recorded `L-METHOD-*` row, a correction, a previous night's miss), state whether the proposed
   criterion **would have fired on that example**. If it would not have, the criterion is mis-specified:
   fix it before the run, or declare in advance that its non-firing is uninformative.
3. **Report scope with the result.** A non-firing criterion's report says what the test covered and what
   it could not reach — vocabulary bounds, glob bounds, unextracted archives, unqueried fields (ADR-0026's
   phrasing applies: *"not found by X; Y not searched"*, never *"nothing is there"*).
4. **A satisfied-but-mis-specified criterion is recorded, not deleted.** Both the original criterion and
   the finding that it was the wrong criterion stay in `RESULTS.md` and in the register row (ADR-0025 §1).

## 2. Context — the worked instance that produced this rule

Night 17 recorded `L-METHOD-CACHED-RESOURCE-BLINDSPOT` (confidence 1.00): the lane called `IB120` *"the
only route out of the `n = 3` problem … and nobody has looked"*, when `IB120` was sitting in `GSE60740`
with a CIC-DUX4 shRNA arm in a file **cached in this repository since 2026-12-21** and already read by
Sims 19, 29 and 32 for other genes. **Nobody had read the sample titles.** The remedy the handoff named:
*"enumerate the sample titles of every cached series before searching for a new resource."*

Sim 45 Arm B implemented that remedy and pre-registered `K-45-B1`: *fires if any cached series contains a
perturbation arm or round-cell entity that no `RESULTS.md` in this repository mentions.* It did not fire.
Arm B2 widened the enumeration from 3 files to all 41 GEO-derived cached files across 23 accessions and
pre-registered the same criterion as `K-45-B2`. **It did not fire either: every one of the 23 accessions
is mentioned in some `RESULTS.md`.**

⚠ **And that is worthless as reassurance, because `GSE60740` WAS mentioned in `RESULTS.md` — by Sims 19,
29 and 32 — on the very night the `IB120` arm inside it went unread.** The known instance of the defect
**passes the criterion written to catch it.** *"The accession is mentioned somewhere"* and *"its arms have
been read"* are different propositions, and the criterion pre-registered the first while meaning the
second.

Two further bounds surfaced in the same run and belong to the same family: **Arm B's glob
(`*series_matrix.txt.gz`) covered 2 of 23 GEO accessions**, missing every format that carries sample
identity in column headers — demonstrated concretely by `GSE202852_processed_data.tsv.gz`'s 51 columns
(`NT-8h-siCT-exp166`, `IFN-24h-siNLRC5-exp175` …). **A narrow glob returning a clean result on a wide
question is the same defect class as quoting a number without its assay: the claim's scope was never its
evidence's scope.**

## 3. Why this is not already covered by ADR-0030

ADR-0030 makes a run declare its **free choices** — estimator, thresholds, detection floor — so that a
later night computes the same quantity. It is about **reproducibility**. It has nothing to say about
whether the quantity is the right one. A perfectly ADR-0030-compliant run can declare its estimator by
name, reproduce to four decimal places on any later night, and still be measuring something that cannot
answer its own question. Sim 45's Arm B is exactly that: fully declared, fully reproducible, and
uninformative.

The same gap is visible in the lane's history on the other side: `protocol-v5.md` §6.1 records Sim 35's
positive-control gate failing **on a bar that was unreachable by construction**, which produced the
standing "evaluate the adequacy gate first" rule. ADR-0034 is its mirror — **a gate can also be too easy
to clear**, and clearing an easy gate is reported as weakly as failing an impossible one.

## 4. Consequences

- **`CLAUDE.md` §4** gains the rule alongside ADR-0030's declaration requirement.
- **Every sim from night 18 onward** states, per criterion, which defect it would catch; and where the
  lane has a recorded instance of that defect, whether the criterion would have fired on it.
- **Confidence reporting changes for non-firings.** A non-firing whose criterion has not been
  back-tested is reported with that stated, and a non-firing whose criterion the known instance would
  have passed is reported at near-zero confidence. Sim 45 reports `K-45-B2`'s non-firing at **0.15**.
- **It creates no new axis, no new artifact and no new team**, and it does **not** retrofit existing
  sims. Prior criteria are not re-audited; nothing in the catalog is re-weighted.
- **Honest trade-off:** back-testing a criterion is only possible where an instance of the defect is
  already recorded. For a genuinely novel defect class there is nothing to back-test against, and this
  rule then reduces to requirement 1 (name the defect) plus requirement 3 (report scope). It does not
  make a first-of-its-kind criterion safe, and it should not be read as doing so.
- **It does NOT say "do not pre-register".** Pre-registration remains mandatory. It says pre-registration
  is necessary and not sufficient, and that the lane's own recorded defects are the cheapest available
  test of a criterion's adequacy.

## 5. Alternatives considered

- **Treat it as a Sim 45 note and not a standing rule.** Rejected for the same reason ADR-0033 was
  adopted wider than proposed: the failure mode is general, not specific to a cache audit. A criterion
  that cannot catch its own motivating example is a failure available to every arm of every sim, and the
  lane has already produced the mirror case (Sim 35's unreachable bar) in a completely different context.
- **Require every criterion to be back-tested against *all* prior recorded defects.** Rejected as
  unaffordable on a budgeted night and as mostly noise — the relevant test is against the defect the
  criterion was written for, which is normally one named row.
- **Automatically retract a result whose criterion is later found mis-specified.** Rejected, consistent
  with ADR-0030: the finding is that the criterion establishes less than claimed, not that the
  measurement is wrong. Both are kept, and the confidence is lowered in place.
