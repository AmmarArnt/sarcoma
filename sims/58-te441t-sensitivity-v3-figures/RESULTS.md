# Sim 58 — RESULTS

**The `TE441T` with-and-without sensitivity pass over every V3-owned DepMap CIC-branch figure.**
V3 lane · night 22 · 2027-01-01 · `claude-opus-5` · real data, nothing fetched.

> **Research simulation / hypothesis generation only. Not medical advice.** This is a **provenance**
> result, not a biological one. It **retracts nothing** (ADR-0030) and it **does not drop the line**.

---

## 0. The question, and why it was the cheapest open item in the repository

`TE441T` / `ACH-000772` / `SIDM01173` / `CVCL_1754` is labelled `CIC_DUX4` by DepMap 24Q4 and
**Rhabdomyosarcoma by BOTH Cellosaurus (NCIt C3359) and Cell Model Passports** — a 2:1 disease-label
disagreement with no identifier ambiguity, no contamination flag and no "problematic cell line" flag
(night 21 §2.1). **DepMap holds exactly three CIC-DUX4 models and the other two share patient
`PT-5JIQX7`, so `TE441T` is the entire second patient**, and ADR-0033's standing "3 lines, 2 patients"
holds only because this label does.

**Confidence that DepMap holds the *wrong* label is 0.35, unchanged.** CIC-rearranged sarcoma was not a
recognised entity when this line was banked (NBL collection, to ATCC 1982), so **two honest labels is the
leading alternative and is stated as one.** A PubMed query over all three name forms × CIC / DUX4 /
rhabdomyosarcoma returned **zero** hits.

Night 21 named the fix and deliberately did not run it, because the affected figures are V1's and V3's
and neither was a lane. **V3 is a lane tonight. This is that run, over the V3 half.**

---

## 1. Pre-registration — what was declared before any data was read

Full text is in `run_sim58.py` above its `=== RUN ===` banner. Summary:

| Item | Declared value | Calibration anchor |
|---|---|---|
| **Estimator E1/E2** | branch **MEDIAN** over models with an expression row | reproduces Sim 14 / Sim 40 exactly |
| **Estimator E3 (contrast)** | **difference of medians**, Δ = CIC median − Ewing median, in log2(TPM+1) | the matrix is already logged |
| **Pseudocount** | **NONE, by construction.** The matrix is already log2(TPM+1), so Δ is a difference of medians of logged values and **not** `log2((a+c)/(b+c))`. A pseudocount here would be a category error. | ADR-0030 requires the pseudocount be named; the honest answer is "none, and here is why" |
| **Estimator E4 (LOO)** | `median(all 3) − median(remaining 2)`, **for each of the three lines in turn** | the confounder clause, §3 |
| **T1 materiality** | **0.50** log2(TPM+1) (≈1.41-fold) | re-used, not re-invented: V1's `K-54-C2` panel test uses ±0.5 and Sim 55's housekeeping clause used 0.5 |
| **T2 extremeness** | **0.80** of genes | null by symmetry for 3 exchangeable values = **0.6667** |
| **T3 reproduction** | **±0.01** log2(TPM+1) | the precision at which the sources printed the figures |
| **Detection floor F1** | **exactly 0.0** log2(TPM+1) (= 0 TPM) | Sim 14 and Sim 40 both print 0.0000 cells |
| **At-floor handling** | flagged `AT-FLOOR`, delta still computed and reported, verdict reported as **floor-limited**; **nothing imputed, substituted or dropped** | — |

---

## 2. ✅ `K-58-A0` — the adequacy gate, EVALUATED FIRST, PASSES

Evaluated before any statistic it qualifies (ADR-0034).

| Clause | Result |
|---|---|
| (i) exactly 3 CIC-labelled models, all three with an expression row | **PASS** (3 / 3) |
| (ii) Ewing expression cohort is **24** lines, reproducing nights 14 and 17 | **PASS** (24 lines / **23 patients**) |
| (iii) ≥ 0.90 of recomputable published figures reproduce within ±0.01 | **PASS — 82 / 82 = 1.0000** |

### ⭐⭐ The reproduction result is a finding in its own right and it was not the point of the run

**Every one of the 82 published V3 CIC-branch and Ewing-comparator medians reproduces EXACTLY**, to the
full printed precision, from the bytes on disk — including the 16-significant-figure Sim 14 CSV values
(`SLFN11` CIC `0.2750070474998697`, Ewing `6.511646911550292`) and the 4-dp Sim 40 values.
**91 of 91 requested genes resolved in the matrix; none was absent.**

This is the **first full reproduction of V3's CIC-branch figure inventory** and it says two things:
the figures were computed the way their artifacts say they were, and the inherited sha256 values are the
bytes those figures came from. **Confidence 0.97.** ⚠ It is a reproduction of *arithmetic*, not a
validation of *interpretation*, and it says nothing whatever about whether DepMap's label is right.

---

## 3. ⭐⭐ `K-58-B1` — the primary criterion. It FIRES, on exactly ONE gene of 91

**Criterion as pre-registered:** *"Dropping `TE441T` moves no V3-owned CIC-branch figure by more than
0.50 log2."* **Prior 0.55 that it holds.**

**The confounder clause, which is the whole design and the reason this is not an existence bar:** a median
over 3 values and a median over 2 values are **different estimators** — with n = 3 the median is the
middle value, with n = 2 it is the mean of both — so **some movement is arithmetically guaranteed and is
not evidence about the disease label.** The criterion is therefore evaluated **only against the
leave-one-out triple**: a move counts as attributable to the contested line only if `TE441T`'s LOO delta
is the largest of the three in absolute value **and** exceeds the median of the other two by more than T1.

| Reading | Result |
|---|---|
| Genes whose CIC median moves past 0.50 **at all** (the existence reading) | **8 of 91** |
| Genes where the move is **ATTRIBUTABLE to the contested line** (the pre-registered reading) | **1 of 91** |

### 3.1 The eight movers, with the confounder visible

| Panel | Gene | `TE441T` | `NCCCDS1X1C1` | `NCCCDS1X3C1` | median with | median without | LOO `TE441T` | LOO X1 | LOO X3 | attributable? |
|---|---|---|---|---|---|---|---|---|---|---|
| retinoid targets | **`DHRS3`** | 5.063503 | 2.307429 | 4.976822 | 4.976822 | 3.642125 | **+1.334697** | −0.043341 | +1.291356 | **YES** |
| retinoid targets | `ALDH1A3` | 1.485427 | 6.527790 | 7.830990 | 6.527790 | 7.179390 | −0.651600 | +1.869581 | +2.521181 | no |
| class I | `B2M` | 8.393047 | 8.578071 | 9.879124 | 8.578071 | 9.228597 | −0.650526 | −0.558015 | +0.092512 | no |
| SLFN/IFN | `SLFN5` | 2.456806 | 0.815575 | 2.066950 | 2.066950 | 1.441263 | +0.625687 | −0.194928 | +0.430759 | no |
| SLFN/IFN | `IRF1` | 3.179511 | 1.627607 | 2.873813 | 2.873813 | 2.250710 | +0.623103 | −0.152849 | +0.470254 | no |
| chromatin | `MYC` | 6.337176 | 7.638074 | 6.541329 | 6.541329 | 7.089701 | −0.548372 | +0.102077 | −0.446296 | no |
| SLFN/IFN | `IRF9` | 4.635754 | 2.831877 | 3.851999 | 3.851999 | 3.341938 | +0.510061 | −0.391878 | +0.118183 | no |
| cell state | `GPD2` | 2.790772 | 2.192194 | 1.189034 | 2.192194 | 1.690614 | +0.501580 | +0.202291 | −0.299289 | no |

**Read `ALDH1A3` carefully — it is the instructive row.** Its median moves 0.65, but dropping **either of
the other two lines** moves it **more** (+1.87, +2.52). **An existence bar would have flagged
`ALDH1A3` as a `TE441T` problem. It is not one.** That is the defect this design was built to avoid.

### 3.2 ⭐ `DHRS3` — the one genuinely label-contingent V3 figure, and it is in V3's own differentiation track

**Δ falls from +2.6974 to +1.3627** — the magnitude **halves**. `TE441T` 5.0635 and `NCCCDS1X3C1` 4.9768
are both high while `NCCCDS1X1C1` 2.3074 is not, so the median sits on the two high lines and drops to
their mean when one is removed. **The sign does not change, the gene stays elevated on the branch, and the
verdict "DHRS3 is up on the CIC branch" survives — but its effect size is label-contingent and must
henceforth be reported as the pair `+2.6974 / +1.3627`.**

`DHRS3` is a **retinoid-target** figure — it belongs to Sim 40, `L-D1-RETINOID-ANTAGONISM` and V3's
differentiation sub-track. So the one figure this pass found to be label-sensitive is in the sub-track
that `CONFLICT-2` is about. **Confidence 0.90** (it is arithmetic).

---

## 4. ⭐⭐ The counter-intuitive result, and it runs in favour of keeping the line

**`TE441T` moves V3's figures LESS than either of the other two lines does, on average.**

| Quantity | Value |
|---|---|
| Median \|LOO delta\| for **`TE441T`** | **0.1196** |
| Median \|LOO delta\| for the other two lines | **0.2196** |
| Genes where `TE441T`'s LOO is the **largest** of the three | **22 of 91 = 0.2418** — *below* the 1/3 null |
| Largest \|LOO\| of any line at any gene | 2.5212 (`NCCCDS1X3C1` at `ALDH1A3`) |

**The mechanism is arithmetic, not biology, and it is worth stating because it is not obvious.**
`TE441T` is the **extreme** (min or max) of the three CIC values in **85.7%** of genes (§5), and **a
median of three ignores its extremes.** Removing an extreme value moves a 3-median less than removing the
*middle* value does, because the middle value *is* the median. **So the very property that makes
`TE441T` look like an outlier is the property that makes V3's branch medians robust to dropping it.**

⚠ **This is a statement about the ESTIMATOR, not a defence of the label.** If the label is wrong, the
right response is not "the medians barely move" — it is that **a 3-line median of which one line may be a
different disease is a weak estimator regardless of its sensitivity.** Confidence 0.92 in the arithmetic;
**no confidence offered** that it makes the branch figures trustworthy.

---

## 5. `K-58-C1` — the secondary criterion FIRES, and it surfaced something new

**Criterion:** *"`TE441T` is not systematically the extreme line."* **Prior 0.45 that it fires. It
FIRES: `TE441T` is the min or max of the three CIC values in 78 / 91 = 0.8571 of genes**, against a
symmetry null of 0.6667 and a declared bar of 0.80.

### ⭐ And the direction is not symmetric: `TE441T` is the HIGH line, not just an extreme one

| | count | share |
|---|---|---|
| `TE441T` is the **HIGH** line | **63 / 91** | **0.6923** |
| `TE441T` is the **LOW** line | 15 / 91 | 0.1648 |
| `TE441T` is the **MIDDLE** line | 13 / 91 | 0.1429 |

Per panel, `TE441T` is HIGH in **9 of 11** cell-cycle genes, **9 of 11** retinoid targets, **6 of 6** VDR
axis, **8 of 10** chromatin, **6 of 9** apoptosis/redox, **7 of 10** SLFN/IFN. The cell-cycle panel in
full: `TE441T` is the highest of the three at `CDK4`, `CDK6`, `CCND1`, `CCNE1`, `CDK2`, `CDKN2A`, `POLE`,
`PKMYT1` and `WEE1`, and the lowest only at `CCND2` and `RB1`.

**Two readings, and I am not choosing between them:**
1. **A different entity.** A rhabdomyosarcoma line would be expected to differ systematically from two
   passages of one CIC-rearranged case.
2. **A faster-cycling or differently-cultured line.** A coherent upward offset across cell-cycle,
   chromatin and metabolic genes is exactly what a proliferation-rate or culture-condition difference
   produces, and it needs no disease-label explanation at all. ⚠ **This is the same
   arrest-vs-direct-regulation confound this lane is carrying elsewhere tonight, arriving a fourth time
   and in a fourth place** — here as a *between-line* rather than a *within-perturbation* version of it.

**Confidence 0.95** that the offset is real and directional. **Confidence 0.30** that it is attributable
to the disease label rather than to proliferation rate or culture history — i.e. **reading 2 is the
leading explanation**, which is the same conclusion night 21 reached about the label itself.

⚠⚠ **DESCRIPTIVE ONLY. No p-value is computed and none may be quoted.** The 91 genes are **not
independent** — the retinoid-target panel is co-regulated, the class-I panel is co-regulated, and the
cell-cycle panel is co-regulated. The 0.6667 null assumes exchangeability that does not hold across a
correlated gene set. T2 is a descriptive bar, not a test.

---

## 6. ⚠⚠ `K-58-D1` — and TWO OF ITS CLAUSES WERE MIS-SPECIFIED BY ME. Recorded, not fixed away

**Criterion:** *"No published V3 branch verdict flips."* **Prior 0.70 that nothing flips.**
**As pre-registered, it FIRES.** Both of its clauses, however, are defective, and the defects are in the
direction this project has now failed in for three consecutive nights.

### 6.1 Clause (a) — sign flip, **with no magnitude floor**. That is an EXISTENCE bar

| Reading | Flips |
|---|---|
| **As pre-registered** (any sign change in Δ) | **5** — `ACTB`, `TBP`, `EP300`, `CD44`, `ATF4` |
| Under a coherent clause (sign change **and** max\|Δ\| > T1 = 0.50 on either side) | **0** |

All five "flips" are of deltas that were never materially non-zero: `ACTB` +0.0391 → −0.1989,
`TBP` +0.0478 → −0.1310, `EP300` +0.0938 → −0.0922, `CD44` +0.2332 → −0.0410, `ATF4` +0.1167 → −0.0698.
**A sign flip of a number that is indistinguishable from zero is not a verdict flip**, and my clause had
no floor to say so. **This is the same defect family as the mRNA lane's three-of-six on nights 20 and 21:
an existence bar where a magnitude bar was needed.**

### 6.2 Clause (b) — an **incoherent majority denominator**

I wrote the majority test as `(n_below ≥ 2 of 3) ≠ (n_below ≥ 1 of 2)`, which compares a **two-thirds
majority** against a **one-half share**. A 1-of-2 split is not a majority.

| Reading | Flips |
|---|---|
| **As pre-registered** (2-of-3 vs 1-of-2) | **13** |
| Under a coherent clause (2-of-3 vs 2-of-2, strict majority both sides) | **4** — `PPIA`, `RARG`, `KDM5B`, `MYC` |

The four under the coherent clause are all the same shape: a gene where `TE441T` was one of two lines
below the Ewing median, so removing it leaves a 1–1 split rather than reversing anything.

| Gene | `TE441T` | X1 | X3 | Ewing median | below, of 3 | below, of 2 |
|---|---|---|---|---|---|---|
| `PPIA` | 11.644983 | 11.780335 | 12.132693 | 12.078856 | 2 | 1 |
| `RARG` | 2.853996 | 3.688180 | 4.207893 | 4.166709 | 2 | 1 |
| `KDM5B` | 4.660495 | 4.742006 | 4.488644 | 4.718322 | 2 | 1 |
| `MYC` | 6.337176 | 7.638074 | 6.541329 | 7.200026 | 2 | 1 |

### 6.3 Clause (a) and (b) together were a **COMPOUND criterion**, which `ADR-0040` forbids

`ADR-0040` was minted **tonight, by the orchestrator, while this simulation was running** —
`docs/adr/0040-a-kill-criterion-must-state-a-magnitude-and-a-confounder.md`. It requires every criterion
to state **(a) a magnitude** — a numeric threshold with its quantity named — and **(b) a confounder it
must survive, named in advance with the verdict it pre-commits the criterion to** — and its corollaries
include **no compound criteria**.

**`K-58-D1` violates all three requirements and I am recording that rather than rewording it:**

| `ADR-0040` requirement | `K-58-B1` (primary) | `K-58-C1` (secondary) | **`K-58-D1`** |
|---|---|---|---|
| states a **magnitude** | **yes** — T1 = 0.50 log2(TPM+1), quantity named | **yes** — T2 = 0.80 of genes, against a 0.6667 symmetry null | ⚠ **clause (a) NO** (sign change with no floor); clause (b) yes but **incoherent** |
| names a **confounder in advance** | **yes** — the n=3→n=2 estimator change, via the LOO triple | **yes** — gene non-independence, hence no p-value | **clause (b) yes** (the mechanical 3→2 denominator); **clause (a) no** |
| pre-commits the **verdict** for a non-firing result | ⚠ **partly** — it said what *attributable* means but did not say in advance that a non-firing reading is *"not closed"* rather than *"label-robust"* | yes | no |
| **not compound** | yes | yes | ⚠⚠ **NO — two clauses in one criterion** |

⚠ **`ADR-0040` retrofits nothing, and this is not a re-scoring.** `K-58-D1` keeps its pre-registered
verdict (**FIRES**) with the shortfall stated beside it. **A criterion convicted of mis-specification is
not thereby one that fired**, and equally it is not thereby one that did not.

⚠ **And I state the `K-58-B1` shortfall explicitly, because it is the criterion that carries the result:**
had it *not* fired, the correct reading under `ADR-0040` would have been **"label-contingency is NOT
CLOSED for V3's branch figures"**, not "the figures are label-robust." It *did* fire, on one gene, so the
distinction does not change tonight's verdict — **but the pre-registration should have said so in advance
and did not.**

### 6.4 ⚠ `ADR-0040`'s grep requirement was NOT performed before pre-registration. Run retrospectively

`ADR-0040` requires `grep sims/*/*_per_gene.csv` for a gene **before** pre-registering a criterion about
it. **I did not do this** — the ADR did not exist when the pre-registration was written, but the habit
would have been correct anyway. **Run retrospectively and reported as retrospective:**

Five such files exist. Overlap with Sim 58's 91 genes: Sim 43 **15**, Sim 44 **13**, Sim 46 **10**,
Sim 47 **11**, Sim 49 **16**. **Would it have changed the pre-registration? No** — Sim 44's and Sim 47's
overlapping arms are **primary-tissue** (`A_tissue`, `B_knockdown`) and contain no DepMap cell-line CIC
values, so there was no prior per-gene DepMap figure to align to. ⚠ **But it would have found something
better, which is §6.5.**

### 6.5 ⭐⭐ An UNPLANNED second reproduction check, found by `ADR-0040`'s grep and agreeing 16 / 16

`sims/49-pole-branch-provenance/sim49_per_gene.csv` carries a **`B_depmap` arm** computed by a different
script, on a different night (19), by a different lane's question, **from the same two files on disk**.
Sixteen of its genes overlap Sim 58's panel.

**Sim 58 agrees with Sim 49's `B_depmap` arm on the CIC median, the Ewing median AND the delta, to 4 dp,
on 16 of 16 overlapping genes** — `ACTB`, `AIFM2`, `ALDH1A1`, `ATM`, `ATR`, `CCNE1`, `CDKN1A`, `CHEK1`,
`GAPDH`, `GCLM`, `GPX4`, `POLE`, `PPIA`, `RPL13A`, `SLC7A11`, `SLFN11`. Including the two that matter
most: **`POLE` +2.6358 / 8.2280 / 5.5922** and **`SLFN11` −6.2366 / 0.2750 / 6.5116**.

**This was not pre-registered and is not claimed as a criterion.** It is a free independent
reproduction on top of `K-58-A0` clause (iii), and it raises confidence that the inventory is computed
consistently across this repository's sims from **0.97 to 0.98.** ⚠ It is still a reproduction of
arithmetic, and two scripts agreeing says nothing about whether DepMap's label is right.

### 6.6 How this is handled, and what is NOT being done

**Per ADR-0025 §1, a defect found in earlier work is recorded, not quietly fixed — and that applies to a
defect found in my own work three minutes after I committed it.** Following the precedent V4 set on
night 21 with its mis-specified clause (v):

- **The as-pre-registered verdict stands as the pre-registered verdict: `K-58-D1` FIRES.** I am not
  retro-declaring the corrected clause as though it had been pre-registered.
- **The corrected readings above are reported as a clearly-labelled separate quantity**, computed
  post hoc, and are **not** presented as pre-registered.
- **No bar was re-cut.** T1 was not loosened, T2 was not loosened, T3 was not loosened, and the adequacy
  gate was not touched. The corrected clauses **tighten** rather than loosen, which is the direction that
  cannot manufacture a result.
- **The primary criterion `K-58-B1` is NOT affected.** It carried a magnitude (T1) **and** a named
  confounder (the LOO triple) from the start, and it is the criterion that did the work. The defects are
  confined to the secondary verdict-flip criterion.

⚠⚠ **This is the THIRD CONSECUTIVE NIGHT a lane has mis-specified a pre-registered criterion, and the
first on which a lane has caught its own in the same run.** The brief told me a third night mints an ADR
and asked me to break the streak. **I did not break it.** The proposed ADR is in the lane summary.

---

## 7. What this pass means for named V3 rows — the with-and-without pairs

**Every figure below should henceforth be quoted as a pair.** None is retracted.

| V3 figure | Δ with `TE441T` | Δ without | Move | Verdict |
|---|---|---|---|---|
| `SLFN11` (CIC vs Ewing) | **−6.2366** | **−6.0458** | +0.1908 | immaterial — `L-V3-SLFN11`'s branch reading is **label-robust** |
| `HLA-A` | −5.0487 | −5.2740 | −0.2253 | immaterial |
| `HLA-B` | −1.7639 | −2.1216 | −0.3577 | immaterial |
| `B2M` | −2.0227 | −1.3721 | **+0.6505** | past T1 but **not attributable** (X1 moves it 0.558 too) |
| `NLRC5` | +0.4732 | +0.0433 | −0.4299 | immaterial, but see §7.2 |
| `TAP1` | −0.9418 | −1.4106 | −0.4688 | immaterial |
| `EZH2` | −1.8000 | −2.2318 | −0.4318 | immaterial |
| `POLE` | **+2.6358** | **+2.5956** | −0.0402 | immaterial — ⭐ **reproduces Sim 49's +2.64 / +2.60 to the printed precision** |
| `CCNE1` | +2.2790 | +2.0369 | −0.2421 | immaterial |
| `CDK4` | −0.6083 | −0.6531 | −0.0449 | immaterial |
| `WEE1` | +0.4596 | **+0.0529** | −0.4067 | immaterial by T1, **but see §7.3** |
| `ALDH1A3` | +6.0801 | +6.7317 | +0.6516 | past T1, **not attributable** |
| `NRIP1` | +5.3689 | +5.2986 | −0.0703 | immaterial |
| **`DHRS3`** | **+2.6974** | **+1.3627** | **−1.3347** | ⚠ **ATTRIBUTABLE — the one label-contingent figure** |
| `VDR` | −0.1850 | −0.2198 | −0.0349 | immaterial |
| `ETV4` | +9.2095 | +9.1036 | −0.1059 | immaterial |
| `CD99` | −1.7468 | −1.9038 | −0.1570 | immaterial |
| `NKX2-2` | −5.1811 | −5.1811 | 0.0000 | immaterial (all three at/near floor) |

### 7.1 ⭐⭐ `K-40-B2` and `L-D1-RETINOID-ANTAGONISM` SURVIVE the drop intact — `CONFLICT-2` does not go away

This was the single most consequential thing to check, because `CONFLICT-2` (p300/CBP inhibition ×
retinoid differentiation is expected antagonism) rests on the finding that **the receptor apparatus is
PRESENT on the D1 branch** — `K-40-B2` fired, 4 of 5 core receptors expressed, `L-D1-RETINOID-ANTAGONISM`
0.70 that the concern cannot be dismissed on absence-of-target grounds.

| Receptor | `TE441T` | X1 | X3 | median with | median **without** | above floor without? |
|---|---|---|---|---|---|---|
| `RARA` | 2.7268 | 2.8817 | 3.1843 | 2.8817 | **3.0330** | **yes** |
| `RARB` | 0.1635 | 0.0286 | 0.6229 | 0.1635 | **0.3257** | **yes** (and it **rises**) |
| `RARG` | 2.8540 | 3.6882 | 4.2079 | 3.6882 | **3.9480** | **yes** |
| `RXRA` | 5.3498 | 4.3161 | 3.7159 | 4.3161 | **4.0160** | **yes** |
| `RXRB` | 5.0440 | 4.7126 | 5.0900 | 5.0440 | **4.9013** | **yes** |

**All five core receptors remain above the detection floor without `TE441T`, and `RARB` — the weakest of
the five and the one that kept `K-40-B2` at 4 of 5 rather than 5 of 5 — RISES from 0.1635 to 0.3257.**

⚠⚠ **So if DepMap's label is wrong, `CONFLICT-2` does not dissolve. It arguably gets marginally worse,
because the receptor whose expression was most marginal becomes less marginal.** Night 15 failed to retire
this concern on absence-of-target grounds; **night 22 establishes that it cannot be retired on
label-error grounds either.** `L-D1-RETINOID-ANTAGONISM` holds at **0.70, unchanged** — and the reason it
is unchanged is now measured rather than assumed. **Confidence 0.90.**

### 7.2 A provenance note on the repository's most-quoted CIC `SLFN11` figure

**The published CIC-branch `SLFN11` median `0.2750070474998697` IS `TE441T`'s own value.** With three
lines the median is the middle value, and `TE441T` (0.2750) sits between `NCCCDS1X1C1` (0.0286) and
`NCCCDS1X3C1` (0.9030). So the number this repository quotes for `SLFN11` on the CIC branch is,
numerically, **the contested line's single measurement.** Without it the figure is 0.4658.

**This changes no conclusion** — `SLFN11` is low on the CIC branch either way, 0.2750 or 0.4658 against
an Ewing median of 6.5116 — but it is exactly the kind of identity a reader should know and nobody had
recorded. ⚠ The same 16-digit value `0.2750070474998697` also appears as the CIC median for `MX1`
(where it is `NCCCDS1X3C1`'s value) and `IFI27` (where it is `NCCCDS1X1C1`'s). **It is a quantisation
artefact of log2(TPM+1) near the floor, not a coincidence and not a data defect.**

### 7.3 ⚠ `WEE1`'s branch-elevation figure very nearly zeroes out

`WEE1`'s CIC-vs-Ewing Δ falls **+0.4596 → +0.0529**. That is **inside** T1 so `K-58-B1` does not fire on
it, and `TE441T`'s LOO (+0.4067) is not the largest of the three by the required margin — but the
*verdict* "WEE1 is elevated on the CIC branch relative to Ewing" **goes from weak to absent** when the
contested line is removed. `TE441T` is the highest of the three at `WEE1` (5.7546 vs 4.5466 / 5.3600).

**This costs night 20's `WEE1` work nothing**, because that work was done on **fusion-knockdown
contrasts in `GSE248116`**, not on this branch delta — the register row `L-V3-WEE1-ARREST-CONFOUND` rests
on a +2.21 margin against a replication panel, not on a +0.46 expression delta. **But any future V3 text
that reaches for "WEE1 is up on the CIC branch" as supporting expression evidence must now quote
+0.4596 / +0.0529 and concede that the second number supports nothing.** Confidence 0.90.

---

## 8. Honest limitations

1. **This is expression only.** No CRISPR, mutation, copy-number or fusion figure was recomputed, because
   the CIC branch has `n = 0` CRISPR (ADR-0031) and no CN file is on disk. **A with-and-without pass over
   any CRISPR-derived V3 figure is not possible and was never possible** — those are Ewing-proxy P1
   numbers with no CIC content to be sensitive to.
2. **Only V3's half of the inventory was run.** **V1's CIC-branch figures — `L-V1-CDK-BRANCH-RESISTANCE`,
   `L-V1-CDK-BRANCHDIFF`, Sim 41, Sim 47's `CCND2`/`CCNE1`, Sim 54 — were NOT run and remain
   `UNEXAMINED`, not infeasible.** They run on the same two files already on disk; V1 can run them in
   minutes. **Ownership, not difficulty, is why they are open.** Several shared rows are likewise not
   covered: `L-RC-BRANCH-SPLIT`'s `KMO`, `QPRT`, `ENPP3`, `ENPP1`, `ENTPD1` and `ALPL` triples (V2/V4
   lanes) and `L-V2-SLFN11-CIC-MEASURED` (V2-owned, quotes the same three values).
3. **Sim 28's `TE441T`-only GDSC2 figures cannot be sensitivity-tested at all.** There the CIC group
   *is* `TE441T` alone, so "without" is the empty set. Those figures — ln(IC50) talazoparib +1.252,
   olaparib +3.288, niraparib +2.796, irinotecan +0.880, SN-38 −4.419, and the residualised z values —
   are **wholly label-contingent by construction** and should be labelled as such. **This is the sharpest
   unaddressed consequence of the label conflict in the whole repository and it is V3's own row.**
   It was not run tonight because the resource is GDSC rather than DepMap and was out of this sim's
   declared scope; **it is `UNEXAMINED`, and it is the single item I would most want run next.**
4. **Pooled figures containing `TE441T` were excluded as pooled** and are not covered: Sim 28's mediation
   coefficients, Sim 21 Part D's 27-line round-cell partial ρ (whose Oncotree substring match means the
   three CIC lines sit inside it), and Sim 14 §1's pan-cancer quartiles over 1,673 lines.
   ⚠ **A documented inconsistency found while scoping and recorded rather than fixed: Sim 21's
   `RESULTS.md` says its 27-line round-cell subset "almost certainly contains no confirmed CIC-DUX4
   line", which cannot be reconciled with 24 Ewing + 3 CIC = 27.** Not retracted, not corrected —
   recorded (ADR-0025 §1).
5. **No p-value anywhere, by design.** The 91 genes are correlated within panels; §5's 0.6667 null assumes
   an exchangeability that does not hold. Every fraction here is descriptive.
6. **Ten genes sit at the detection floor** in at least one CIC line (`IFI27`, `NKX2-2`, `RXRG`,
   `ALDH1A1`, `RARRES2`, `STRA6`, `RBP4`, `CYP24A1`, `GC`, `CA9`), and `GC` is at 0.0 in all three. Their
   LOO deltas are floor-bounded rather than biology-bounded and are reported as floor-limited.
   ⚠ **Note the pattern: at `ALDH1A1`, `RARRES2`, `STRA6`, `RBP4`, `RXRG`, `CYP24A1` and `NKX2-2`,
   `TE441T` is the ONLY non-zero line.** Those seven "0.0000 on the CIC branch" cells become "0.0000 from
   two lines of one patient" without it — a **coverage** statement, not a measurement.
7. **It says nothing about which label is right.** This pass measures the *consequence* of the
   disagreement, not its resolution. ATCC and DSMZ were **not** queried for `IB120` (night 21's other
   open half), and no molecular re-call of `TE441T` was sought beyond night 21's zero-hit PubMed query.
8. **Reproduction is of arithmetic, not of interpretation.** 82/82 matching says the numbers were computed
   as claimed; it says nothing about whether a 3-line, 2-patient median means anything.

---

## 9. Verdict line

**`K-58-A0` PASSES (82/82 reproduced) · `K-58-B1` FIRES on 1 of 91 genes (`DHRS3`) · `K-58-C1` FIRES
(0.8571, and `TE441T` is the HIGH line in 69.2%) · `K-58-D1` FIRES as pre-registered, with two of its own
clauses recorded as mis-specified.**

**The headline: V3's CIC-branch figures are label-robust almost everywhere, for an arithmetic reason
(`TE441T` is usually the extreme value and a 3-median ignores extremes) rather than a biological one; the
single exception is `DHRS3`, in V3's own differentiation track; `CONFLICT-2` survives the drop and
arguably strengthens; and the genuinely label-contingent figures in this repository are the
`TE441T`-ONLY GDSC2 drug-response numbers in Sim 28, which no sensitivity pass can rescue.**

**The line is not dropped. Nothing is retracted. Confidence that DepMap holds the wrong label remains
0.35.**
