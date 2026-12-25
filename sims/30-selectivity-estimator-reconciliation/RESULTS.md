# Sim 30 — K-28-A0 reconciled: it was `median` vs `mean`, and the choice is load-bearing

**Night 10 · 2026-12-25 · `sims/30-selectivity-estimator-reconciliation/`**

> Research simulation only. **Not medical advice, not a diagnosis, not a testing or treatment
> recommendation.** This run adds **no new biology and no new data** — it reconciles two of this
> lane's own computations. A reconciliation is not evidence about the tumour.

---

## Headline

**Night 9's K-28-A0 failure is fully explained, and night 8's numbers are not wrong.** Night 8
computed the per-line general-sensitivity term as a **median** and contrasted the groups by
**median**; night 9's independent reimplementation used **mean** for both. Running the full
2 × 2 × 2 estimator grid on identical inputs:

| | GDSC1 talazoparib | GDSC2 talazoparib | GDSC1 olaparib | GDSC2 olaparib |
|---|---|---|---|---|
| **night 8 quoted** | −1.893 | −1.500 | −1.310 | −1.468 |
| **median / median** | **−1.8851** | **−1.4980** | **−1.3078** | **−1.4650** |
| mean / mean (Sim 28) | −1.5135 | −1.4798 | −1.1837 | −1.3942 |

All four median/median cells land within **0.008** of night 8, well inside the ±0.02 bar that
K-28-A0 itself set. **K-30-B1 does not fire.** The gap was never in the data, the cohort or the
release — it was two unwritten estimator choices. The third candidate factor, whether rows with a
missing `LN_IC50`/model ID are dropped before the z-scores are computed, turns out to be
**completely immaterial**: all eight cells are identical in pairs.

**The consequence for the register is a correction to night 9's own consequence.** Night 9
applied the honest reading available to it — "night 8's deltas should be read as
implementation-specific" — and that reading can now be **sharpened rather than retracted**:
night 8's figures are **reproducible, and reproducible to four significant figures, under the
estimator night 8 used**. They are not implementation-specific in the sense of being unstable;
they are estimator-specific in the sense of being one of two defensible summaries. **Neither
night was wrong. Neither night wrote down which summary it had chosen.** That is the defect.

**And the unanticipated half: K-30-C1 FIRES.** The estimator choice *does* change the
compound-level ranking conclusion, which night 9 assumed it did not and never tested.

---

## Pre-registered criteria and what each returned

All fixed in the script docstring before first execution (`run_sim30.py`, lines 44–82).

| Criterion | Pre-registered statement | Outcome |
|---|---|---|
| **K-30-A0** input adequacy, **FIRST** | cached inputs load and **both** *SLFN11* round-cell medians night 9 reconciled are reproduced | **PASSES** — 6.4835 over the 27 lines with expression (quoted as 6.51), **6.4578** over the 11 that also carry a Sanger model ID (quoted as 6.4578, exact) |
| **K-30-B1** the reconciliation kill | **no** estimator reproduces all four deltas within ±0.02 → the gap is not an estimator choice and night 8's figures must be **retracted** | **does NOT fire.** `median`/`median` reproduces 4/4 |
| **K-30-B2** specificity guard | a combination counts only if it matches **all four** cells | **applied.** `mean`/`median` matched **1/4** and is recorded as a non-match, as written |
| **K-30-C1** does the choice change the science | top-5 selectivity identity changes **or** daporinad's rank moves more than one decile | **FIRES** — see below |
| **K-30-D1** TE441T direction (secondary) | night 9's 5/5 K-28-E1 direction flips under **any** estimator | **does NOT fire — 5/5 under all eight** |

---

## K-30-C1 — what actually moves, and what does not

The full unbiased scan (every compound with ≥5 round-cell and ≥50 comparator lines; 375 GDSC1 /
286 GDSC2, reproducing night 8's counts exactly) was recomputed under all eight estimators.

**Invariant across all eight, in both arms:**
- **Talazoparib is rank 1.** Every estimator, both arms.
- The top of the ranking is **PARP inhibitors**, and daporinad is behind them, in the **top two
  deciles but not exceptional** — night 8's deflationary `K-25-A2` conclusion survives intact.
- GDSC2's top three are **talazoparib, olaparib, niraparib** under every estimator.

**Not invariant — this is why the criterion fires:**
- **GDSC1 top-5 membership.** The union across estimators is {Talazoparib, PARP_9482, SB52334,
  Linsitinib, Olaparib, PARP_0108, Rucaparib} — seven compounds competing for five slots.
- **GDSC2 slots 4–5** swap between **Linsitinib** (`median` contrast) and **Irinotecan**
  (`mean` contrast), with Schweinfurthin A in both.
- **Daporinad's GDSC1 decile moves 1 → 2** (rank 33 under median/median, 38 under
  mean/median) — exactly at the pre-registered bar.

**The practical consequence, stated plainly:** the register's `L-RC-PARP-TOP1` row names a
specific compound list — *"talazoparib, olaparib, niraparib, irinotecan and SN-38"*. **Irinotecan
enters the GDSC2 top five only under the `mean` contrast.** The **class-level** claim (PARP and
TOP1 inhibitors are the most round-cell-selective classes in GDSC, talazoparib first) is
estimator-robust and should be how the row is written; the **compound-level ordering below rank
three is not**, and should stop being quoted as though it were.

### An unlooked-for compound, and the reason it does not become a lead

**SB52334**, a TGF-β type-I receptor (ALK5) inhibitor, sits in the GDSC1 top five under **all
eight** estimators and has never been mentioned anywhere in this lane. It does not become a
register row, and the reason is structural rather than a judgement call: **SB52334 is absent from
GDSC2 entirely**, as are **PARP_9482** and **PARP_0108**. They cannot be cross-validated in the
second arm, and the two-arm replication requirement is the thing that made night 8's ranking
claim worth anything in the first place. Recording an unreplicable GDSC1-only hit as a lead
would be the `L-V4-FHV1` ifosfamide problem in reverse — **the compound is not screened in the
other arm, so its absence there is not a negative result and its presence here is not a
confirmation.** It is noted so it is not re-discovered as new.

**Linsitinib** (IGF-1R) is in the top-5 union of **both** arms, which SB52334 is not. That is
worth a sentence because IGF-1R was a real Ewing clinical program, but it is not pursued tonight
and no confidence is offered for it.

---

## K-30-D1 — night 9's TE441T result is estimator-robust

TE441T, the only CIC-DUX4 line with GDSC pharmacology at all, is less sensitive than the Ewing
reference in **5/5** compounds under **every one** of the eight estimators. Night 9's
`L-NAD-feed-naprt-cic` tension does not depend on how the summary was taken.

**The bound night 9 stated still stands verbatim and is not weakened by this:** three criteria
agreeing on one cell line is **one cell line**.

---

## What I could not establish

- **Which estimator is *right*.** Median and mean are both defensible summaries of a per-line
  general-sensitivity term, and nothing here adjudicates between them. The finding is which one
  each night used and whether the choice is load-bearing — not which one to prefer.
- **Whether other quantities in nights 7–9 carry the same unstated choice.** Only the four
  deltas K-28-A0 named were checked against night 8. The GDSC-based numbers elsewhere in the NAD
  and PARP/TOP1 lanes were not re-audited and **may carry the same ambiguity**.
- **Anything biological.** No new cohort, no new assay, no new mechanism. This run cannot move
  any lead's evidence tier and is not counted as a night of evidence for any biological claim.
- **The CD44-high persister bias** (PMID 42925917) applies to every DepMap/GDSC-derived statement
  here as it does everywhere in this repo.
- **ADR-0029 is not addressed by this run.** The round-cell cohort is still 24 Ewing + 3 CIC-DUX4
  pooled. Sim 30 makes no expression claim against it, so the rule is not violated, but neither
  is the pooling fixed.

## Red-team pass

- **Disconfirm.** The attack on K-30-B1's "does not fire" is that four numbers matching could be
  coincidence. Against that: they match on **four independent (arm, drug) cells** to within
  0.008, 0.002, 0.002 and 0.003 respectively, while the mean/mean cell misses by 0.38, 0.02,
  0.13 and 0.07. The specificity guard K-30-B2 was written precisely to make a 1/4 match
  (which `mean`/`median` produced) count as a failure, and it was applied.
- **Alternative explanation.** A different GDSC release would also produce a systematic shift —
  ruled out by K-30-A0, which reproduces a quantity night 9 had already explained, and by the
  375/286 compound counts matching night 8's exactly.
- **Flip test.** Had K-30-B1 fired, the required action was retraction of night 8's figures, and
  the script says so in advance. It did not fire.
- **Steer audit.** The handoff predicted the gap "most likely sits in the general-sensitivity
  term". It does — but only half of it: the **contrast** statistic contributes as much as the
  general-sensitivity aggregator (compare `median`/`mean` at −1.4583 with `mean`/`median` at
  −2.0108 for GDSC1 talazoparib). The handoff's diagnosis was right in direction and incomplete
  in content, which is recorded rather than smoothed over.
- **Lesson that generalises, and it is the fifth of its kind in this lane.** Nights 3–9 have
  logged five badly-specified *thresholds*. This is a different defect with the same shape: a
  **badly-specified estimator**. Two scripts implemented "the same" quantity and neither wrote
  down the summary it took. **The generalising fix: any quantity a later night is expected to
  reproduce must name its aggregator in the script, not just its definition.**
