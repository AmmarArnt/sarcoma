# Sim 32 — RESULTS

**Is the ectoenzyme chain CIC-DUX4-LOW, or is it EWING-HIGH? The comparator decomposition
`L-RC-ADENO-D1` has never had.**

Night 11 · 2026-12-25 · research simulation / hypothesis generation only.
**NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.**

---

## 0. The one-paragraph answer

**Night 10's `L-RC-ADENO-D1` is right about one gene and wrong about two.** Against an **Ewing**
comparator, ***ENPP1*** is suppressed on the CIC-DUX4 branch exactly as night 10 said (log₂FC
**−5.050**, Cliff's δ **−1.000**, p = 0.0286) — and so is ***ENPP3***, already killed on that branch
last night. But ***ENTPD1*** and ***NT5E*** are **not suppressed against Ewing at all** (both
δ **−0.375**, p = **0.486**), while being at **complete separation against EWSR1-NFATc2**
(δ −1.000 and −0.918). **`K-32-B1` fires for both**, and `K-32-B2`, the pre-registered reversal,
does not. So for two of the three core genes the night-10 result is a property of the
**comparator**, not of the CIC-DUX4 branch: it is an **NFATc2-high** effect. The phrase *"the whole
adenosine-generating ectoenzyme route is suppressed on the CIC-DUX4 branch"* must be retired and the
row rewritten gene by gene. Separately, **`K-32-C1` fires**: *ADORA2B*, night 10's single
"goes-the-other-way" observation, is **not elevated against Ewing** (δ +0.500, p = 0.343), so that
observation dies too. **`K-32-D1` fires for *ENPP3*** in a cohort containing **no CIC sample at
all** (GSE34800: EWS-FLI1 vs BCOR-CCNB3, Δ **+6.420**, δ **+0.950**, p = 0.004) — the Ewing-high
framing is the right one for that gene, and *ENPP1* is **not** Ewing-high there (δ +0.450,
p = 0.240), which is what makes *ENPP1*'s CIC-lowness a real branch property rather than
Ewing-highness seen from the other side.

**And the night's adequacy gate failed on the leg that produced night 10's headline.** `K-32-A0`
**FAILS** because in GSE60740 the housekeeping gene ***TBP* reaches δ +0.918, p = 2.06 × 10⁻⁴** —
under both formulations of the gate. Night 10's housekeeping control on the same matrix used a
**magnitude** bar (max |Δ| 0.793) and passed; this run's is a **rank** bar and does not. Both
statements are true of the same data.

---

## 1. What was run, and what each part is for

| Part | Data | n | New to this repo? | Role |
|---|---|---|---|---|
| **A** | GSE165032 RNA-seq, one counts matrix | 4 CIC-DUX4 vs **4 Ewing** | no (Sim 29's cache) | the comparator the night-10 row never used — **register-maintenance correction, NOT an independent night** |
| **B** | GSE60740 array, primary tumours | 14 CIC-DUX4 vs 7 EWSR1-NFATc2 | no (Sim 19's cache) | night 10's own comparator, recomputed under the same declared estimators so A and B are like-for-like |
| **C** | GSE245914 RNA-seq PDX, featureCounts | 3 Ewing vs **3 DSRCT** | **YES — new provider** | "Ewing-high" tested where **no CIC sample exists** |
| **D** | GSE34800 array, primary tumours | 4 EWS-FLI1 vs 10 BCOR-CCNB3 | no (Sim 19's cache) | same test, a **fourth entity on a second platform** |
| **E** | DepMap 24Q4 expression | **3 CIC-DUX4** vs 24 Ewing lines | no (Sim 14's cache) | the ADR-0029 split, three values given individually |
| **F** | GSE328405, Kitra-SRS CIC::DUX4 | 2 untreated replicates | no (Sim 29's cache) | third provider on the CIC side, **direction only** |

### Independence, stated plainly

**Part A is not an independent night.** Night 10's Sim 29 computed the whole ectoenzyme panel in
GSE165032 against Ewing *inside the ENPP3 run* and never applied it to `L-RC-ADENO-D1`. Part A
re-derives those numbers with their free choices declared and applies them. It is a **register
correction**, and the register must log it as one.

**Parts C, D and E are tonight's independent work** — on the **data** axis (a provider this
repository has never used, plus a second and a third round-cell entity) and on the **direction**
axis (C and D are constructed to test the *alternative* framing rather than confirm the row).

---

## 2. The criteria

| Criterion | Statement (as pre-registered) | Outcome |
|---|---|---|
| **K-32-A0** | entity control + dynamic-range guard + housekeeping control, every leg | **FAILS** — leg B only (*TBP*) |
| **K-32-B1** | per gene: strongly suppressed vs EWSR1-NFATc2 but NOT suppressed vs Ewing → the collective wording dies for that gene | **FIRES** — ***ENTPD1*, *NT5E*** |
| **K-32-B2** | *ENPP1*, *ENTPD1*, *NT5E* all suppressed vs **both** comparators → the night-10 row stands as written | **does NOT fire** |
| **K-32-C1** | *ADORA2B* is killed as a CIC-DUX4 elevation if it is not strongly elevated against Ewing | **FIRES** |
| **K-32-D1** | the chain is strongly elevated in the Ewing arm of a cohort with **no CIC sample** → "Ewing-high" is the better framing | **FIRES** — ***ENPP3*** (decided by Part D; see the power caveat) |
| **K-32-E1** | the DepMap 3-vs-24 direction disagrees with tissue on *ENPP1* or *ENPP3* → the cell-line layer is not a valid third read | **does NOT fire** |

---

## 3. Part A — the decomposition, gene by gene

GSE165032, 4 CIC-DUX4 vs 4 Ewing patient-derived models, one library prep, one aligner, one
counter. Entity control passes emphatically (*ETV4* **1410.37** vs **0.20** CPM). Housekeeping
passes under **both** formulations of the gate. Power: n = 4 vs 4, exact two-sided Mann-Whitney
floor **p = 0.0286**, so a strong verdict is reachable and **p = 0.0286 means complete separation,
nothing finer** (ADR-0029 §3).

| Gene | CIC-DUX4 median | Ewing median | log₂FC | Cliff's δ | p | verdict |
|---|---|---|---|---|---|---|
| ***ENPP1*** | 14.293 | 489.672 | **−5.050** | **−1.000** | 0.0286 | **STRONGLY SUPPRESSED** |
| ***ENPP3*** | 0.231 (0/4 ≥ 1 CPM) | 124.614 (4/4) | **−7.419** | **−1.000** | 0.0286 | **STRONGLY SUPPRESSED** |
| *ENTPD1* | 11.782 (4/4) | 32.019 (4/4) | −1.405 | **−0.375** | **0.486** | **NOT SUPPRESSED** |
| *NT5E* | 13.232 (4/4) | 25.398 (4/4) | −0.915 | **−0.375** | **0.486** | **NOT SUPPRESSED** |
| *CD38* | 1.108 (2/4) | 0.723 (1/4) | +0.395 | +0.375 | 0.486 | NOT SUPPRESSED |
| *ADORA1* | 9.834 (4/4) | 1.017 (2/4) | +2.768 | +0.750 | 0.114 | NOT SUPPRESSED |
| ***ADORA2A*** | 5.562 (4/4) | 3.133 (4/4) | +0.739 | **+1.000** | 0.0286 | **STRONGLY ELEVATED** |
| *ADORA2B* | 5.671 (4/4) | 3.234 (3/4) | +0.725 | +0.500 | 0.343 | NOT SUPPRESSED |
| *ADORA3* | 0.993 (2/4) | 6.647 (3/4) | −2.259 | −0.625 | 0.200 | NOT SUPPRESSED |

And against night 10's comparator (Part B, 14 vs 7 primary tumours), for the same genes:
*ENPP1* Δ −5.912 δ **−1.000**; *ENTPD1* Δ −3.607 δ **−1.000**; *NT5E* Δ −3.225 δ **−0.918**;
*ADORA2B* Δ +1.475 δ +0.735 (**EQUIVOCAL** under tonight's declared bands, which is already weaker
than night 10's framing); *ENPP3* **NOT TESTABLE** — the dead probe night 10's own guard caught
(total range 0.130 log₂ across all 31 samples), re-confirmed here.

**The decomposition, which is the whole point:**

| | vs **Ewing** (A) | vs **EWSR1-NFATc2** (B) | reading |
|---|---|---|---|
| ***ENPP1*** | suppressed, δ −1.000 | suppressed, δ −1.000 | **genuinely CIC-DUX4-low** |
| ***ENPP3*** | suppressed, δ −1.000 | not testable (dead probe) | **Ewing-restricted** (see Part D) |
| ***ENTPD1*** | **not** suppressed | suppressed, δ −1.000 | **NFATc2-high**, not CIC-low |
| ***NT5E*** | **not** suppressed | suppressed, δ −0.918 | **NFATc2-high**, not CIC-low |

---

## 4. Part C and Part D — "Ewing-high" tested where no CIC sample exists

### Part C — GSE245914, new provider, 3 Ewing PDX vs 3 DSRCT PDX

Entity control passes on three markers in two directions: *NR0B1* **165.87** vs **0.07** CPM and
*FLI1* 75.20 vs 20.84 (Ewing higher, as required), *WT1* 0.33 vs **75.01** (DSRCT higher). Four of
the five housekeeping genes behave; *ACTB* and *GAPDH* reach |δ| = 1.000.

**And the leg cannot decide a criterion, which was declared before it was read.** At n = 3 vs 3 the
exact two-sided Mann-Whitney floor is **p = 0.1**, so the declared `p < 0.05` half of
"STRONGLY ELEVATED" is **unreachable for every gene in Part C, whatever the biology**. Part C is
therefore reported as **direction and magnitude only** and contributes nothing to `K-32-D1`'s
verdict. (This is night 9's `K-28-C1` lesson restated: a criterion known to be unable to decide
anything is not evidence either way.)

Direction, Ewing over DSRCT: *ENPP3* **+2.414** log₂FC (6.402 vs 0.795 CPM) · *CD38* +1.963 ·
*ENPP1* +0.978 · *NT5E* +0.708 · *ADORA2B* +0.681 · *ENTPD1* +0.197. *ADORA2A* (max 0.252 CPM) and
*ADORA3* (max 0.095) are **below the detection bar in this series** and are reported as such, never
as "lower in" anything.

### Part D — GSE34800, 4 EWS-FLI1 vs 10 BCOR-CCNB3 primary tumours (second platform, fourth entity)

Power: p floor **0.002**, so a strong verdict is reachable. Entity control passes (*CCNB3* 12.040 in
the BCOR arm vs 2.256). Housekeeping passes under both formulations.

| Gene | EWS-FLI1 | BCOR-CCNB3 | Δ log₂ | Cliff's δ | p | verdict |
|---|---|---|---|---|---|---|
| ***ENPP3*** | 9.401 | 2.981 | **+6.420** | **+0.950** | **0.004** | **STRONGLY ELEVATED** |
| *ENPP1* | 7.851 | 6.385 | +1.467 | +0.450 | 0.240 | NOT SUPPRESSED |
| *ENTPD1* | 3.357 | **5.145** | **−1.788** | −0.850 | 0.014 | EQUIVOCAL — *and it goes the other way* |
| *NT5E* | 3.126 | 3.195 | −0.068 | +0.050 | 0.945 | NOT SUPPRESSED |
| *CD38* | 2.444 | 3.690 | −1.246 | −0.700 | 0.054 | NOT SUPPRESSED |
| *ADORA2B* | 3.072 | 2.074 | +0.998 | +0.700 | 0.054 | NOT SUPPRESSED |
| *ADORA3* | — | — | — | — | — | **NOT TESTABLE** (range 0.065 log₂) |

**So the chain does not move as a chain in any of the four cohorts.** *ENPP3* is Ewing-high against
BCOR-CCNB3 with a criterion attached, and Ewing-high against DSRCT by direction — it is
**Ewing-restricted within the round-cell family**, which corroborates night 10's incidental
GSE34800 observation with a pre-registered test. *ENPP1* is **not** Ewing-high against either
non-Ewing entity, which is what leaves its CIC-DUX4-lowness standing. *ENTPD1* is **higher** in
BCOR-CCNB3 than in Ewing — the opposite direction — which is the cleanest possible demonstration
that it has no Ewing/CIC axis at all.

---

## 5. Part E — the ADR-0029 split, three values given individually

DepMap 24Q4, **TE441T · NCCCDS1X1C1 · NCCCDS1X3C1** vs 24 Ewing lines. Entity control passes
(*NKX2-2* Ewing median 5.181 vs CIC-DUX4 **0.000**). All five housekeeping controls are flat
(max |δ| 0.611, all p > 0.10) — the ADR-0029 depth/QC control, passed.

| Gene | the three CIC-DUX4 values | Ewing median | Δ | δ | p | verdict |
|---|---|---|---|---|---|---|
| *ENPP1* | **0.275 · 0.903 · 0.070** | 3.205 | −2.930 | −0.917 | 0.0048 | STRONGLY SUPPRESSED |
| *ENPP3* | **0.000 · 0.000 · 0.000** | 2.888 | −2.888 | −1.000 | 0.0061 | STRONGLY SUPPRESSED |
| *ENTPD1* | **0.669 · 0.903 · 0.585** | 1.731 | −1.062 | −1.000 | 0.0062 | STRONGLY SUPPRESSED |
| *NT5E* | **1.208 · 0.000 · 0.014** | 0.338 | −0.324 | −0.431 | 0.247 | NOT SUPPRESSED |
| *CD38* | **1.753 · 0.322 · 0.189** | 0.077 | +0.245 | +0.806 | 0.027 | EQUIVOCAL |
| *ADORA1* | **1.884 · 1.454 · 0.705** | 0.118 | +1.336 | +0.806 | 0.028 | EQUIVOCAL |
| *ADORA2A* | **0.895 · 0.536 · 1.007** | 0.815 | +0.080 | −0.028 | 0.969 | NOT SUPPRESSED |
| *ADORA2B* | **2.705 · 1.774 · 0.623** | 1.281 | +0.493 | +0.139 | 0.743 | NOT SUPPRESSED |

**`K-32-E1` does not fire** — the cell-line layer agrees with tissue on *ENPP1* and *ENPP3*, so it is
a valid third read. **But it disagrees on *ENTPD1***: cell lines say CIC-low at complete separation,
while patient-derived models and primary tissue against an Ewing comparator say not suppressed. The
honest statement is that *ENTPD1*'s branch status is **unresolved across layers**, and n = 3 is a
**direction** (ADR-0029 §3) — three cell lines do not overturn an 8-sample within-pipeline
comparison.

---

## 6. Part F — the third CIC-DUX4 provider, direction only

GSE328405, Kitra-SRS CIC::DUX4, 2 untreated replicates. Fusion active (*ETV4* **1044 / 1089** CPM),
housekeeping normal. *ENPP1* **0.596 / 0.389** CPM (0/2 ≥ 1) · *ENPP3* **0.000 / 0.000** · *CD38*
0.000 · *ADORA2A* 0.000 · *ADORA3* 0.000 · *NT5E* 0.921 / 0.833 (0/2) — but ***ENTPD1* 4.766 /
4.943*** and ***ADORA2B* 5.741 / 7.637**, both clearly above the bar.

**A third provider therefore agrees that *ENPP1* and *ENPP3* are at or near zero on the CIC-DUX4
branch, and agrees that *ENTPD1* is not.**

---

## 7. The adequacy failure, reported rather than resolved

`K-32-A0` fails on leg **B**: in GSE60740, ***TBP*** separates CIC-DUX4 from EWSR1-NFATc2 at
δ **+0.918**, p = **2.06 × 10⁻⁴** — a **STRONGLY ELEVATED** verdict on a housekeeping gene. *GAPDH*
(δ −0.714) and *PPIA* (δ +0.694) are EQUIVOCAL in the same leg. *RPL13A* has no uniquely-mapping
probe on GPL17811, so only four controls were available.

Night 10 scored the same panel on the same matrix with a **magnitude** bar — "max |Δ| 0.793" — and
recorded the control as passed. Tonight's bar is a **rank** bar. **Both are correct descriptions of
the same data**, and the difference is the sixth instance this lane has logged of a threshold whose
*specification* carries the verdict. It is recorded here, not resolved in my favour.

**What follows, and what does not.** The chain's magnitudes in leg B (Δ −5.912, −3.607, −3.225) are
four to seven times the largest housekeeping move (0.793), so they are not *created* by this offset.
What the offset does remove is the rhetorical force of "**complete separation**" in that cohort:
δ = ±0.9 is reachable there by a housekeeping gene. **And note which leg failed** — it is the leg
that produced night 10's headline, while the leg that passed cleanly (A, against Ewing) is the one
saying *ENTPD1* and *NT5E* are not suppressed. The adequacy failure points the same way the
criteria do.

---

## 8. A free choice ADR-0030 did not name, caught one night after the ADR

Night 10's Sim 29 and tonight's Sim 32 compute the *same* log₂ fold change on the *same* cached
matrix and disagree:

| Gene | night 10 (Sim 29) | tonight (Sim 32) | difference |
|---|---|---|---|
| *ENPP1* | −5.004 | −5.050 | 0.046 |
| ***ENPP3*** | **−6.673** | **−7.419** | **0.746** |

The cause is a single undeclared number: **Sim 29 used a pseudocount of +1 CPM, Sim 32 declared
+0.5.** `log₂((0.231 + 1)/(124.614 + 1)) = −6.673`; `log₂((0.231 + 0.5)/(124.614 + 0.5)) = −7.419`.
Both are right; they are different quantities.

**A pseudocount is part of the contrast statistic, so ADR-0030 §1 already covers it — but ADR-0030's
own wording says "every aggregation and contrast statistic *by name*", and nobody thought a
pseudocount was a name.** It bites hardest exactly where this lane's claims live: on a gene whose
numerator is near zero. The practical rule, added to `leads-register.md` §0 and `CLAUDE.md` §4
tonight as a clarification rather than a new ADR: **the pseudocount is a declared free choice, and a
log fold change on a near-floor gene must carry it.** No night-10 figure is retracted — this is the
ADR-0030 §2 outcome, reached deliberately.

---

## 9. What this does to the register

| Row | Before | After tonight |
|---|---|---|
| `L-RC-ADENO-D1` | 0.85, "the **whole** route is suppressed on the D1 branch" | **split.** *ENPP1*: holds, raised. *ENTPD1* / *NT5E*: **killed as D1-branch claims** — they are NFATc2-high. The collective wording is retired. |
| `L-RC-ADENO-D1`'s *ADORA2B* observation | "one gene moves the other way" | **killed** — not elevated against Ewing |
| `L-RC-ENPP3` (a) Ewing-selective | 0.80 | supported by a criterion in a fourth entity with no CIC sample |
| `L-RC-ENPP1` | 0.30 | the *branch* half is the part that survived; the selectivity half stays dead (night 9) |
| `L-V34-NLRC5` | 0.70 | a **fifth** comparator in which *NLRC5* does not separate (Part D: δ −0.100, p = 0.839) |

---

## 10. What I could not establish

- **No adenosine was measured.** Not here, not on any night of this lane. Every statement is
  transcript. *ENPP1* protein, ectoenzyme activity and extracellular adenosine concentration are all
  unmeasured, and a transcript difference of 5 log₂ does not establish an enzymatic one.
- **Compartment.** A, B, D, E and F are bulk; a transcript scored here may be stromal. The only
  compartment-resolved layer in this lane (GSE277083, nights 8–9) is **Ewing-only**.
- **Model status.** A, C and E are patient-derived models, PDX and cell lines. Only B and D are
  primary human tumours, and B is the leg whose adequacy gate failed.
- **n.** 4 vs 4, 3 vs 3, 4 vs 10 and 3 vs 24. At three of those the p value quoted is the exact
  attainable floor, which means complete separation and nothing finer.
- ***ENTPD1*'s branch status is left unresolved,** not settled — cell lines and tissue disagree, and
  this sim does not adjudicate between them.
- **Part C's annotation.** *TAP1* (max 0.027 CPM), *HLA-E*, *PSMB8*, *PSMB9* (0.000) read at or
  below the detection bar across **all six** GSE245914 samples. For genes that are normally
  expressed in most tissues this most likely reflects that series' RefSeq-GTF/symbol collapse rather
  than biology, and those genes are reported as **below the detection bar in that series**, never as
  absent. The Part C MHC-I numbers that *are* above the bar (*HLA-A*, *HLA-B*, *HLA-C*, *B2M*,
  *NLRC5*) should be read with that caveat attached.
- **Nothing causal.** No perturbation of any gene in this panel was run.
- **Not a diagnosis, not a testing recommendation, not a treatment recommendation.** No clinical
  action follows from any number in this file.
