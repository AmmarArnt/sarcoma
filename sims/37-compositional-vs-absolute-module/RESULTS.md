# Sim 37 — the strongest positive on the causal axis does not survive its own caution

**Night 13 · 2026-12-26 · `sims/37-compositional-vs-absolute-module/`**

> Research simulation and hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** Disease phenotype, not a person (`SCOPE.md`, ADR-0028).

---

## 0. The one thing to read

**Night 11's numbers are exactly right and night 11's reading of them does not hold.**

Sim 34 arm A reproduces to the fourth decimal under its own declared estimator — class-I module
median **+0.2895**, housekeeping **−1.3010**, *ETV4* **−7.0228** (`K-37-A0` passes on all three). But
when the same comparison is made with a statistic that is **invariant to exactly the compositional
artefact night 11 warned about**, the module rise is **+1.403 percentile points against a declared
+2.000 bar, with a 3 v 3 Mann-Whitney p of 1.0000**. **`K-37-B1` FIRES.**

**And night 11's own caution was anchored to the wrong reference.** Its five housekeeping genes
(*ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA*) sit at the **9.52nd percentile** of the transcriptome-wide
log₂ contrast — but against an **expression-matched** null they are completely ordinary: median
within-decile percentile **51.8**, where 50 is the null. Four of the five are in the top expression
decile, and the top decile is what a p300/CBP inhibitor hits. **The −1.301 was a property of those
five genes' expression class, not evidence that the transcriptome collapsed.** `K-37-E1` fires.

**What survives is narrower and is a direction, not a result.** Within matched expression classes the
**peptide-loading / immunoproteasome arm sits 46.5 percentile points above the classical heavy
chains** (loading panel 81.6 vs heavy-chain panel 35.0) — but **neither panel clears the declared
≥ 90 bar**, and **only *PSMB9* clears it individually (94.4)**. It is written as a direction with a
falsifier, and nothing more.

**`L-D1-CAUSAL` falls 0.45 → 0.25.** Night 9 killed it; night 11 partly reversed the kill on the
module-level reading; **night 13 removes that reading and leaves a sub-module observation in its
place.**

---

## 1. Why this run exists

Night 11 named it as *"the single largest gap in tonight's strongest positive"* and night 12 did not
touch it. The caution, verbatim from the register: *the rise may be **compositional** (housekeeping
falls −1.301 log₂ in a within-sample unit, so "MHC-I rises" and "MHC-I is spared while everything else
falls" are not separable here).*

---

## 2. What this run can and cannot settle — declared before the computation

**It cannot settle the absolute question and does not claim to.** `K-37-D1` is a declared bound that
**cannot fire**: GSE165729 is FPKM with no spike-in, no cell count and no input track, so whether
class-I transcripts *per cell* rise is not recoverable from this series by any method. What is
testable is whether the module rises **relative to the rest of the transcriptome**, which is what
night 11's caution actually turns on.

---

## 3. Results, with their pre-registered criteria

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-37-A0** adequacy, **FIRST** | night 11's three headline numbers must reproduce to within 0.01 under **its** estimator | **PASSES** — class-I **+0.2895** vs +0.2895 · housekeeping **−1.3010** vs −1.301 · *ETV4* **−7.0228** vs −7.023 |
| **K-37-B1** **THE COMPOSITIONAL KILL** | module's within-sample percentile rank does not rise by the bar → FIRES | **FIRES** — **+1.403 pts** vs bar **+2.000**; replicate panel medians interleave (control 63.20 / 53.71 / 59.80 → 24 h 57.63 / 60.52 / 60.14), **MW 3 v 3 p = 1.0000** |
| **K-37-C1** normalisation robustness | sign flips under median-of-ratios → FIRES | **does not fire** — **and the leg is UNPOWERED BY CONSTRUCTION**, see §5 |
| **K-37-D1** declared bound | cannot fire | recorded: no absolute per-cell claim is established or implied |
| **K-37-E1** reference-set disclosure | transcriptome flat while the 5-gene panel collapsed → FIRES | **FIRES** — transcriptome median **+0.0000**, housekeeping **−1.3010** at the **9.52nd percentile** |
| **K-37-F1** member consistency | < 6 of 10 members move with the median → FIRES | **does not fire** — 7/10 |

### 3.1 Leg 1 — within-sample percentile rank, and the split inside it

A percentile rank is invariant under any monotone global rescaling, which is what a compositional
artefact is. Per gene (control → 24 h mean percentile, delta):

| Gene | control pct | 24 h pct | delta |
|---|---|---|---|
| *PSMB9* | 25.12 | 43.96 | **+18.85** |
| *TAP1* | 34.81 | 49.18 | **+14.37** |
| *PSMB8* | 36.42 | 45.69 | **+9.27** |
| *HLA-E* | 85.57 | 90.77 | **+5.20** |
| *TAP2* | 65.74 | 67.18 | +1.44 |
| *B2M* | 98.28 | 99.64 | +1.36 |
| *HLA-A* | 64.69 | 65.34 | +0.66 |
| *HLA-B* | 90.34 | 88.00 | **−2.34** |
| *HLA-C* | 54.59 | 50.99 | **−3.60** |
| *NLRC5* | 26.96 | 23.25 | **−3.71** |
| **module median** | | | **+1.403** |
| housekeeping median (the anchor, computed first) | | | **−0.214** |

### 3.2 Leg 4 — POST-HOC, NOT PRE-REGISTERED: the expression-matched null

A rank is invariant to global **rescaling** but not to a change in the distribution's **shape**. If
p300/CBP inhibition preferentially collapses the highly expressed, enhancer-driven end, every lowly
expressed gene gains rank for free — and *TAP1* (1.53 FPKM), *PSMB9* (0.65) and *PSMB8* (2.12) are at
that end. Leg 4 therefore compares each gene's percentile delta against the deltas of all other
detected genes **in its own baseline-expression decile** (10 bins, ~2,209 genes each).

**The free-rank-gain worry is real but is concentrated where the module is not.** Decile 0 (FPKM
< 0.18) has a median delta of **+8.73** — but deciles 2 and 3, where *PSMB9*, *TAP1* and *PSMB8* sit,
have medians of **−1.69** and **−1.96**. So those three genes gain rank *against* their own class,
not with it.

| Panel | n scored | median within-decile percentile (50 = null, ≥ 90 = above its class) |
|---|---|---|
| class-I module, all 10 | 10 | **66.7** — indistinguishable |
| **LOADING sub-panel** (*TAP1*, *TAP2*, *PSMB8*, *PSMB9*, *B2M*, *HLA-E*) | 6 | **81.6** |
| **HEAVY-CHAIN sub-panel** (*HLA-A*, *HLA-B*, *HLA-C*) | 3 | **35.0** |
| housekeeping (night 11's anchor) | 5 | **51.8** |
| second stable set, 20 genes | 20 | 58.1 |

**Only *PSMB9* clears the ≥ 90 per-gene bar (94.39).** *TAP1* 89.06 misses it **by 0.94** and is
flagged, **not re-thresholded after seeing the data** (the night-10 *TAP2* precedent). The
loading-vs-heavy split is **+46.5 percentile points** and **the panel bar was not met** — direction
only.

⚠ The sub-panel split was taken from this lane's **own prior nights** (Sim 17's module-wide-vs-
allele-specific result and night 6's *HLA-B* bivalency finding) and written into
`addendum_sim37_leg4.py` **before** the numbers were read — but the **leg itself is post-hoc**,
prompted by Leg 1's per-gene table. Both facts are stated wherever it is quoted.

---

## 4. Calibrated confidence

| Claim | Confidence | Conditioned on |
|---|---|---|
| Night 11's arithmetic is correct | **0.99** | exact reproduction of all three headline numbers |
| **The class-I module as a whole rises when CIC-DUX4 activity is suppressed in GSE165729** | **0.20**, down from the 0.45 night 11 assigned `L-D1-CAUSAL` | rank-invariant test fires; expression-matched test gives 66.7 against a ≥ 90 bar; p = 1.0000 at 3 v 3 |
| Night 11's housekeeping anchor was the wrong reference | **0.90** | within-decile percentile 51.8 for a panel 4/5 of which is in the top expression decile |
| The peptide-loading/immunoproteasome arm moves differently from the heavy chains here | **0.50** | +46.5 pts within matched classes, 1/6 genes clearing the per-gene bar, one series, n = 3 v 3 |
| Any **absolute** per-cell increase | **not assignable; structurally unavailable in this series** | `K-37-D1` |

---

## 5. Threshold and method disclosures from this run

**Two new varieties, and the lane's running count goes to ten.**

* **DISCLOSURE NINE — a criterion pinned to its null by the input's own unit.** `K-37-C1` asks
  whether the module contrast survives median-of-ratios renormalisation. **FPKM already normalises to
  the per-sample total, so the median-of-ratios size factor computes to exactly 1.00000 (log₂
  +0.0000) and the leg cannot move anything.** It "does not fire" for an arithmetic reason, not a
  biological one. **Left exactly as declared and NOT re-cut**, with its powerlessness stated here —
  the same handling night 12 gave `K-35-A0`'s unattainable bar.
* **DISCLOSURE TEN — a statistic whose dynamic range depends on where the gene sits.** Percentile
  rank is **compressed at both ends**. *ACTB* at the 99.80th percentile **cannot** show a large fall,
  which is why the top-decile housekeeping genes read −0.2 in rank while reading −1.3 in log₂. Leg 1's
  invariance to rescaling is bought with insensitivity at the extremes, and **Leg 4 exists precisely
  because Leg 1 alone would have been read too confidently in both directions.**
* `K-37-E1`'s "transcriptome median = +0.0000" is **partly definitional** — FPKM forces it. The
  non-definitional half, and the half that carries the finding, is that **the housekeeping panel sits
  in the bottom decile of that distribution (9.52nd percentile)** while being **ordinary for its own
  expression class (51.8)**.
* **No declared threshold was moved.** `K-37-B1` fires at +1.403 vs +2.000 and stays fired; *TAP1* at
  89.06 vs a 90 bar stays a miss.

---

## 6. What I could not establish

* **Whether class-I transcripts per cell rise** — structurally unavailable (`K-37-D1`).
* **Whether the loading/heavy-chain split is real.** One series, 3 v 3, bar not met, one gene clearing
  it individually. **A second CIC-DUX4 perturbation series with an expression readout would settle
  it**, and GSE291596 / GSE279467 are already spent as independent providers for this axis (night 11).
* **Whether iP300w's effect on the module is fusion-mediated at all.** p300/CBP inhibition is
  pleiotropic; night 11 said so and nothing here improves on it.
* **Protein or surface MHC-I.** Transcript only.
* **4 h kinetics** were not re-analysed in the rank frame; only control vs 24 h.

---

## 7. Red-team pass (ADR-0017)

* **Disconfirm.** This run was built to disconfirm **this lane's own strongest positive** and it
  succeeded. The result is reported as a fall, in the headline.
* **Alternative.** Could `K-37-B1` fire for a reason other than compositionality — e.g. rank
  compression hiding a real rise? Yes, and that is Disclosure Ten; Leg 4's expression-matched null is
  the answer to it, and it gives 66.7 against a 90 bar. Both legs agree the module-level claim is not
  supported.
* **Flip test.** Had the module's rank risen above the bar, this file would have raised
  `L-D1-CAUSAL` and said night 11's caution was discharged. The bar and the direction were fixed
  before the data was read.
* **Steer audit.** Night 11 asked for a "ratio-of-ratios against a second housekeeping set" — that is
  Leg 3, and it was run. The two legs that decided the question (1 and 4) are stronger than what was
  asked for, and the weaker one asked for (Leg 2) turned out to be powerless. **Doing only what the
  previous night asked would have produced a wrong answer here.**

---

## 8. Files

`run_sim37.py` · `addendum_sim37_leg4.py` · `RESULTS.md` · `MANIFEST.md` · `entities.txt` ·
`grounding.tsv` · `run_log.txt` · `run_log_leg4.txt` · `sim37_verdict.json` ·
`sim37_leg4_verdict.json`. **No `data/` directory — this run downloaded nothing.**
