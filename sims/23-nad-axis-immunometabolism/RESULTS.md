# Sim 23 — the NAD⁺ axis in small round-cell sarcoma

**Run 2026-12-23 (night 7).** Owner-originated lead, asked 2026-12-22: *"check the effect of NAD⁺
supplements."*

> **Research simulation and hypothesis generation only. Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** Under `SCOPE.md` / ADR-0028 the unit of analysis is a **disease
> phenotype, not a person**: nothing below assesses anyone's supplement use, and nothing below is a
> reason for anybody to start, stop or change anything. The question actually asked and answered is
> *what NAD⁺ precursor availability does to this disease phenotype and to the immune arms already in the
> register* — see §0.

---

## 0. How the owner's question was re-framed, and why

The question as asked — *what do nicotinamide riboside (NR), nicotinamide mononucleotide (NMN) or
niacinamide do, and would supplementation help the immune side or feed the tumour?* — sits one step away
from a boundary `SCOPE.md` draws hard. Framing a compound as *helping / neutral / harmful* **for a
person** is explicitly out of scope (boundary 1), as is anything a reader could execute (boundary 2).

Everything the question is actually driving at is **in** scope at the disease level, so that is where it
was taken:

| Asked | Answered here as |
|---|---|
| "would it feed the tumour?" | is NAD⁺ biosynthesis a **dependency or a selective vulnerability** in this tumour family? |
| "would it help the immune side?" | what does the published pharmacology say about **NAD⁺ and effector T/NK persistence**, and is the **CD38–NAD⁺ axis** operating tumour-intrinsically in this phenotype? |
| "does it touch L-W1?" | does **NAD⁺ status add or remove discrimination** in the AND-gate frame nights 3–6 built? |

**Nothing here converts into an instruction.** Published trial dose ranges are stated in prose as what a
trial administered, with citation, never as a column.

---

## 1. The one-paragraph answer

**The two sides of the owner's question come apart, and they point in opposite directions.** On the
tumour side the result is strong and it is the unfavourable one: round-cell sarcoma lines are
**selectively, dramatically sensitive to NAMPT inhibition** — median IC50 **2.1 nM vs 70.8 nM**
pan-cancer in GDSC1 (p = 6.6 × 10⁻⁶) and **2.6 nM vs 20.1 nM** in GDSC2 (p = 5.5 × 10⁻⁵), two
independently screened arms agreeing — which says NAD⁺ **salvage is load-bearing for these cells** and
that the direction of travel the field has chosen in this lineage is to **lower** tumour NAD⁺, not raise
it. On the immune side the published pharmacology genuinely supports NAD⁺ as a substrate for effector
persistence and memory differentiation, and **CD38 is absent from the tumour cell** in this phenotype
(median 0.084 log₂(TPM+1), **26 of 27 lines at floor**) — so the NAD-consuming brake sits on immune
cells, not on the tumour. **Neither in-silico arm and no clinical evidence establishes which side wins
when a systemic precursor raises NAD⁺ in both compartments at once, and there is no trial of any NAD⁺
precursor in any sarcoma.** The L-W1 sub-question resolved cleanly and negatively: **K-D1 fired exactly
as pre-registered, in the worse-than-neutral direction** — the normal cell types the silence rule
already over-flags are **NAD-lower**, not NAD-higher, so an NAD/quiescence term would select **for**
them.

---

## 2. Pre-registered criteria and what each returned

Fixed in the script docstring and **committed before first execution** (commit `dba7996`, "Sim 23
pre-registration").

| Part | Criterion | Outcome |
|---|---|---|
| A | **K-A1 adequacy / positive control, evaluated FIRST** | **PASSES** — *NAMPT* pan-cancer mean gene effect **−0.4357** (bar < −0.30). Part A is evaluable. |
| A | **K-A2 lineage-specificity kill** | **Does not fire — by 0.0024, and that is not a result.** Round-cell *NAMPT* median **−0.394** vs pan **−0.292**, Δ **−0.1024** against a |Δ| < 0.10 bar, **p = 0.295**. See §6 "my threshold was badly specified" — the honest reading is that CRISPR dependency is **not** lineage-selective. |
| A | **K-A3 Preiss–Handler escape** | **FIRES.** *NAPRT* round-cell median **4.867** vs pan **4.411**, **59.7th pan-cancer percentile**, **0 of 27 lines at floor**. These cells retain the nicotinic-acid bypass. |
| B | **K-B0 assay adequacy gate, evaluated FIRST** | **PASSES in both arms.** GDSC1: 26.3% of lines never reach IC50, ln(IC50) sd **100th percentile of all 542 screened drugs**. GDSC2: 20.9%, sd 100th percentile. This is the opposite of Sim 14's alkylator failure. |
| B | **K-B1 no selective sensitivity** | **Does not fire, decisively and twice.** See §4. |
| C | **K-C0 immune control in the tumour cohorts** | **FAILS in both.** *CD3E* is **below the array 10th-percentile floor** in GSE60740 (1.861 vs 2.165) and GSE34800 (1.902 vs 2.212); *CD8A* likewise. |
| C | **K-C1 tumour-intrinsic CD38** | **NOT TESTABLE in the tumour cohorts** — see §5 for why this is reported rather than scored, and what the cell-line half does establish on its own. |
| D | **K-D0 method control** | **PASSES** (after a disclosed bug, §6): *NAMPT* immune **1.461** > neural **1.279**; other 2.123. |
| D | **K-D1 NAD status adds no discrimination** | **FIRES, and in the pre-registered worse direction.** See §6. |

---

## 3. Part A — NAD⁺ biosynthesis is needed, and that is unremarkable

DepMap 24Q4 Chronos, **1,178 lines × 17,916 genes**, **27 round-cell lines** (26 Ewing + CIC-DUX4
subtypes by `OncotreeSubtype`, the same definition Sim 14 used).

**No NAD-pathway gene is a selective round-cell dependency.** *NAMPT* is the only one that is a
dependency at all, and it is a **pan-cancer** one: mean gene effect −0.469 in round-cell lines vs −0.435
elsewhere, **p = 0.295**, and only **8 of 27 (29.6%)** round-cell lines cross the −0.5 threshold. Every
other node — *NMNAT1/2/3*, *NADK*, *NAPRT*, *QPRT*, *NADSYN1*, the seven sirtuins, *PARP1/2*, *CD38*,
*BST1* — sits at or near zero in both groups.

**So the plain reading of Part A is: these cells need NAD⁺ the way most cells need NAD⁺.** That by
itself neither recommends nor warns against anything. What makes the picture directional is Part B.

### Three expression findings that matter more than the dependency scan

| Gene | Round-cell median log₂(TPM+1) | Pan-cancer percentile | Why it matters |
|---|---|---|---|
| ***NMRK1*** | **1.465** | **7.8th** (q = 2.4 × 10⁻⁷) | **The nicotinamide-riboside kinase — NR's own entry route into a cell — is near the bottom of the pan-cancer distribution in these tumour cells.** *NMRK2* is zero in every line and every comparator. |
| ***KMO*** | **4.822** | **99.5th** (q = 5.5 × 10⁻¹³) | Kynurenine 3-monooxygenase, the de-novo/tryptophan route. See §7 — this **converges** on a finding the lane already holds. |
| ***NAPRT*** | 4.867 | 59.7th, 0/27 at floor | The nicotinic-acid bypass is intact, which is the **selectivity biomarker** for NAMPT inhibitors (PMID 20515945, PMID 19703994, PMID 34200964). |

*SIRT4* (91.3rd), *SIRT1* (88.7th) and *PARP1* (88.1st) are all high — i.e. the NAD **consumers** are
well expressed even though none is a dependency.

---

## 4. Part B — the result that actually answers the tumour half

GDSC release 8.5. **Daporinad** (synonyms APO866, FK866) is the only NAMPT inhibitor among the 542
screened compounds, and both GDSC arms screened it independently.

| Arm | Lines | Max tested | Round-cell n | Round-cell median ln(IC50) → IC50 | Pan median ln(IC50) → IC50 | p | Round-cell median AUC vs pan |
|---|---|---|---|---|---|---|---|
| **GDSC1** | 877 | 1 µM | 21 | **−6.146 → 2.14 nM** | −2.648 → 70.8 nM | **6.6 × 10⁻⁶** | **0.076** vs 0.520 |
| **GDSC2** | 594 | 0.1 µM | 16 | **−5.940 → 2.63 nM** | −3.909 → 20.1 nM | **5.5 × 10⁻⁵** | **0.423** vs 0.636 |

The round-cell median sits at the **14.5th / 13.8th percentile** of the pan-cancer ln(IC50)
distribution. In GDSC1 the AUC separation is extreme — 0.076 against a cohort median of 0.497 — and
**every one of the 21 lines** falls below the pan-cancer median. The most sensitive are **SKES1
(ln IC50 −7.29), EW7 (−7.15), ES1 (−7.08), ES7 (−7.01)**; **A673 is −6.55**.

**This replicates published work that was found independently, after the run, by literature retrieval
and not used to build it:** *"EWS-FLI1 confers exquisite sensitivity to NAMPT inhibition in Ewing
sarcoma cells"* (Mutz et al., *Oncotarget* 2017, **PMID 28160567**, verified live) reports FK866 →
exhaustive NAD depletion → metabolic collapse and death, with IC50 **mostly below 1 nM** across 7 EwS
lines versus 5 non-EwS lines and mesenchymal stem cells. Same order of magnitude, same direction,
different laboratory and different assay. Supporting: OT-82 in Ewing preclinical models (**PMID
32908120**) and a PARPi × NAMPTi synergy matrix screen in Ewing (**PMID 28899971**).

### Two bounds on this result, and they are load-bearing

1. **It is fusion-contingent (golden rule 9).** PMID 28160567's own mechanism is that **conditional
   EWS-FLI1 knockdown *reduces* FK866 sensitivity** — the vulnerability is downstream of the fusion.
   **This case has no confirmed fusion.** And the GDSC panel is almost entirely Ewing: **21 of 21** in
   GDSC1, **15 of 16** in GDSC2. The single CIC-DUX4 line, **TE441T, is the least sensitive round-cell
   line in its arm (ln IC50 −5.05 vs the Ewing median −5.94)**. n = 1 is a direction, not a result — but
   it points the cautious way, and it is the same **P1-without-a-P0-anchor** limitation the register has
   been recording on `L-V34-HLAB` for three nights.
2. **Culture conditions probably overstate it.** The selectivity biomarker for NAMPT inhibitors is
   **NAPRT-low** status (PMID 20515945: nicotinic acid at 50 mg/kg protected mice from an APO866 dose
   four times the monotherapy MTD, and **NAPRT-low cell lines were *not* rescued while NAPRT-expressing
   ones were**). K-A3 fired: these lines are **NAPRT-adequate**. In a plate with no nicotinic acid that
   bypass has no substrate; in a person it does. **The vitamin-B3 species composition of the GDSC media
   was not verified in this run and is named as an unmeasured modifier**, not waved away.

### Context comparators (not part of any criterion, and read with their adequacy)

- **Selisistat** (SIRT1): **99.4% of lines never reach IC50** → **NOT INTERPRETABLE**. No SIRT1 claim
  can be made from GDSC, in either direction.
- **Tenovin-6** (SIRT): adequate (15.3% never reach IC50); round-cell modestly more sensitive (1.289 vs
  2.006, p = 4.4 × 10⁻⁶).
- **Niraparib** (PARP1/2): round-cell much more sensitive (1.635 vs 4.429, p = 3.2 × 10⁻¹⁰) — but
  **86.1% of lines never reach IC50**, so by this repo's own adequacy rule this is **a data gap, not a
  finding**. It is consistent with PMID 28899971's PARPi direction; it does not evidence it.

---

## 5. Part C — the CD38 axis is not tumour-intrinsic here

**Cell lines (the half that is interpretable).** Across 27 round-cell lines:

| Gene | Round-cell median log₂(TPM+1) | Fraction at floor (< 0.5) | Pan percentile |
|---|---|---|---|
| ***CD38*** | **0.084** | **96.3% (26/27)** | 40.1 |
| *BST1* (CD157) | 0.848 | 18.5% | 60.7 |
| *NT5E* (CD73) | 0.287 | 66.7% | 15.2 |
| *ENPP1* (CD203a) | 2.761 | 11.1% | **82.7** |
| *ENTPD1* (CD39) | 1.669 | 0% | 74.1 |

**The NAD⁺-consuming step is missing from the tumour cell while the downstream adenosine-generating
machinery is present.** *CD38* — the principal mammalian NADase and the enzyme that would convert
extracellular NAD⁺ to ADP-ribose — is at floor in 26 of 27 lines, and *NT5E*/CD73, which completes the
route to adenosine, is at floor in two thirds. *ENPP1* is high. So in this phenotype the classical
**CD38 → ADPR → AMP → adenosine** route is **not a tumour-cell-intrinsic one**; if it operates, it
operates on infiltrating or stromal cells.

**Primary tumours: NOT TESTABLE, and the branch order is why that is reported rather than scored.**
GSE60740 (31 samples, GPL17811) and GSE34800 (14 samples, GPL570) both **fail K-C0**: *CD3E* sits below
each array's 10th-percentile floor, and so does *CD8A*. **An array that cannot see CD45 and CD3 cannot
see CD38 on a tumour-infiltrating lymphocyte either**, so "CD38 is not elevated in these tumours" there
would be a statement about assay sensitivity, not about biology. Both cohorts are therefore **excluded
from K-C1** rather than counted as evidence of absence. This is the Sim 14 branch-order rule applied
deliberately: **in the first pass, before the rule was wired in, K-C1 "FIRED" on exactly this
uninterpretable data.** It would have been a false negative in print.

*(Separately: that both bulk cohorts show essentially no T-cell transcript is consistent with an
immune-cold round-cell sarcoma, which is what V4's framing already assumes. It is an observation, not a
measurement — these are bulk arrays on small cohorts.)*

### What the literature says about the immune half, with its tiers

| Claim | Source (verified live, 2026-12-23) | Tier |
|---|---|---|
| CD38 is the principal ectoenzyme regulating cellular NAD⁺ levels, and degrades NAD⁺ and its precursors | PMID 42709393 · PMID 37840445 | `Established` |
| T cells with reduced surface CD38 have intrinsically higher NAD⁺, better oxidative phosphorylation and **vastly improved tumour control**; the effect is Sirt1-dependent; blocking CD38 improves control even in Th0 cells | **PMID 29129787** (*Cell Metab* 2018) | `Preclinical-Animal` |
| CD38 drives CD8⁺ T-cell dysfunction cell-autonomously | PMID 35602958 (*iScience* 2022) | `Preclinical-Cell` |
| CD38 blockade restores immunotherapy sensitivity | PMID 38405985 — **note: this record is a *bioRxiv preprint*, confirmed by esummary; do not cite it as a journal paper** · PMID 40578364 (*Cell Rep Med* 2025, human tumour explants) | `Preclinical-Animal` / `Preclinical-Cell` |
| CD38 stabilises Treg suppressive function by depleting NAD⁺ | PMID 40117361 (*Sci Adv* 2025) | `Preclinical-Animal` |
| **NR improves adoptive-T-cell therapy** by promoting central-memory differentiation and mitochondrial fitness, partly via Foxo1 | **PMID 42231576** (*Mol Ther* 2026, subcutaneous + metastatic HCC models) | `Preclinical-Animal` |
| NMN resets macrophages toward an inflammatory M1-like phenotype and enhances anti-tumour effect | PMID 42179971 (*Mol Ther Oncol* 2026) | `Preclinical-Animal` |
| In vitro NAD⁺ supplementation increases CD4⁺/CD8⁺ T-cell function | PMID 42972877 (*HIV Med* 2026) | `Preclinical-Cell` |
| **Depleting** NAD⁺ *potentiates* anti-CD38 immunotherapy in myeloma — the same axis argued in the opposite direction | PMID 31952784 (*Trends Cancer* 2020) | `Mechanistic` (review) |
| NAD⁺ metabolism in cancer is **context-dependent**, with tumour and immune compartments competing for one pool | PMID 42880252 (*Cell Metab* 2026) · PMID 42995292 (*Cancer Metastasis Rev* 2026) · PMID 39026037 (*Nat Rev Mol Cell Biol* 2024) | `Mechanistic` (reviews) |

**There is no round-cell-sarcoma immune evidence at any tier.** Every immune claim above is **P3/P4 on
the Directness ladder** — another tumour type with a named mechanism, or pathway-only.

---

## 6. Part D — the L-W1 interaction, and the kill that was predicted

**What was asked.** The owner's framing was that *NAD⁺ decline in slow-dividing cells could interact
with the timeout arm* — i.e. that an NAD/quiescence term might be the second signal the L-W1 AND-gate
has been looking for since night 3.

**Design.** CZI CELLxGENE Census, release **`2025-11-08` pinned** (ADR-0027), with Sim 22's
`MIN_CELLS = 500`, `CAP = 60`, `SEED = 20261222` and sorted joinids **copied verbatim** — so Part D
scores NAD metabolism on **the same 36,960 cells across the same 616 cell types** that Sim 22 scored
presentation on. **The merge reproduces Sim 22 exactly**: 154/616 = **25.0% flagged** at the matched cut
(Sim 22: 25.0%), and **53 flagged neural types** (Sim 22: 53 of 57). That agreement is the internal
validity check for this part.

**Result — K-D1 fires, in the worse direction, as pre-registered.**

| Cut | Flagged on silence alone | NAD capacity flagged vs unflagged | Δ | p | Housekeeping Δ (the confound) |
|---|---|---|---|---|---|
| p20 | 124/616 | 0.598 vs 1.001 | **−0.403** | 7.9 × 10⁻¹⁰ | −0.495 (p = 0.0014) |
| **p25 (matched)** | **154/616 = 25.0%** | 0.656 vs 0.991 | **−0.335** | 2.0 × 10⁻⁷ | −0.370 (p = 0.011) |
| p33 | 203/616 | 0.782 vs 0.989 | **−0.207** | 3.2 × 10⁻⁵ | −0.277 (p = 0.0096) |

At every cut the flagged normal cell types are **NAD-capacity-lower**, monotonically. **No setting
produces the helpful direction.** The flagged neural types are lowest of all (capacity 0.595 vs cohort
0.936).

**So the lead dies, and it dies worse than neutral.** An "NAD-low / quiescent" term added to a
surveillance rule keyed on MHC-I silence would **not** separate a silent tumour cell from a silent
normal one; it would **select for** the 53 neural cell types the rule already over-flags. The L-W1
specificity problem that nights 3–6 established gets **harder**, not easier.

### The honest discount on Part D, stated prominently because it is large

**Housekeeping falls too.** At the matched cut *ACTB* is **−0.622 (p = 7.8 × 10⁻¹¹)** in the flagged
types. A good part of the NAD-capacity difference is therefore **transcript depth / library complexity**,
not NAD biology. Separating what survives that:

- ***NAMPT* falls MORE than housekeeping** — **−0.852 (q = 6.4 × 10⁻¹⁰)** vs *ACTB*'s −0.622, and
  *GAPDH* actually rises (+0.603, ns). That part is **not** explained by depth.
- ***NAPRT* (−0.467), *NMRK1* (−0.378) and *NADK* (−0.272)** all fall **by less than *ACTB* does**.
  Those three are **not separable from the depth confound** and should not be quoted as NAD findings.
- **The direction of the verdict survives; the magnitude does not.** K-D1 would fire on *NAMPT* alone.

**An internal validity signal worth recording:** in the flagged set *NMNAT2* **rises** (+0.124,
q = 1.4 × 10⁻¹⁵) and *SARM1* rises (+0.100, q = 3.1 × 10⁻⁵), while *CD38* and *BST1* are at **exactly
zero median**. That is the **NMNAT2–SARM1 axonal NAD-maintenance axis**, which is precisely what one
should see if the flagged set is genuinely neuronal. It was not asked for and it is reassuring.

### Disclosed bug — the control failed for a string, not for the data

The first completed run reported **K-D0 FAIL / NOT TESTABLE**. The cause was not biological: Part D
matched `klass` against `["neural", "CNS"]` while Sim 22's classifier emits the single label
**`"CNS/neural"`**. The neural subset was **empty**, its median was **NaN**, and `immune > neural`
evaluated False. **This is the same NaN-propagating-into-a-control failure mode night 4 recorded in
Sim 15**, and it is recorded here for the same reason: *a kill criterion whose control can fail for a
reason unrelated to the biology is worse than none.* The fix matches on substring and additionally
requires both medians to be finite. **It changed no number in the analysis** — K-D0 then passed
(immune 1.461 > neural 1.279) and K-D1 fired. The run is also the second recorded instance of the
ADR-0027 performance trap: **the first version of Part D asked Census for every matching cell, did not
return, and was stopped** — the same lesson Sim 22 had already written down, re-learned.

### My K-A2 threshold was badly specified, and I am recording it rather than rounding it

K-A2 required `p > 0.05` **and** `|Δ| < 0.10`. The measured Δ was **−0.1024** — it missed the bar by
**0.0024**, on a quantity with p = 0.295. Reporting "K-A2 does not fire" as though a lineage-specific
dependency had been demonstrated would be false precision. **The honest statement is that *NAMPT* CRISPR
dependency in round-cell lines is statistically indistinguishable from pan-cancer**, and the criterion
should have been written as a single test rather than a conjunction with an arbitrary effect-size cut.
Night 5 made the same class of mistake on `K3-pr-C` and recorded it; this is the second.

---

## 7. Convergences with work the lane already holds

1. ***KMO* at the 99.5th pan-cancer percentile** meets **PMID 43161291** — the tryptophan–kynurenine–AHR
   paper night 4 logged from Lane B, in which low EWSR1::ETS activity drives kynurenine production that
   **impairs NK cytotoxicity**, with AHR inhibition restoring NK killing. Night 4 recorded that finding
   as fusion-agnostic and orthogonal to L-W1. Tonight's expression scan **independently puts the
   pathway's rate-limiting hydroxylase at the top of the pan-cancer distribution in these cells.** Two
   routes, same node. It is not a kill criterion and no row is opened on it — but it is the clearest
   new thread this sim surfaced that nobody asked for.
2. ***KDM5A* again.** **PMID 42962052** (*Sci Immunol* 2026) shows nuclear NAD⁺ binds **KDM5A** and
   inhibits its demethylase activity, sustaining H3K4me3 and chromatin accessibility at inflammatory
   promoters — the mechanism of **trained innate immune memory** — and that **NMN supplementation
   rescued defective trained-immunity antitumour activity in NAMPT-deficient and aged mice**. KDM5A is
   already in this repo: night 1's Lane A found the Era-B KDM5A/B claim misattributed and fixed its
   source to Sharma *Cell* 2010 (**PMID 20371346**), **KDM5A only**. See §8 for why this does **not**
   revive `L-W1-A`.
3. **The bivalency story from night 6 has a metabolic counterpart.** H3K4me3 is the mark night 6 found
   alongside H3K27me3 at the *HLA-B* promoter; PMID 42962052 makes nuclear NAD⁺ a direct regulator of
   H3K4me3 turnover through KDM5A. **This is a mechanistic adjacency, not a result**, and no experiment
   here tested it.

---

## 8. What this does NOT do

- **It does not revive `L-W1-A`.** PMID 42962052 describes memory of **strong stimulation** (trained
  immunity after a potent agonist), in **myeloid** cells. Night 3 killed `L-W1-A` on precisely the
  distinction that NK/innate memory is *of engagement, never of absence*. Nothing here counts silent
  encounters. What it does supply is a **named candidate substrate** — a nuclear-NAD⁺-sensitive
  chromatin mark — for the still-`EXPLORING` **engineered** arm `L-W1-A-eng` (0.60), which was always
  confidence in a primitive rather than in a construct. **That is a pointer, not a night.**
- **It does not measure NAD⁺.** Every number here is transcript, gene effect or drug response. **No
  NAD⁺, NMN, NR or nicotinamide concentration was measured anywhere in this sim**, in any compartment.
- **It does not establish what a systemic precursor does.** NR and NMN are substantially converted
  before reaching tissues — **PMID 40117359** (*Sci Adv* 2025) reports NR and NMN facilitating NAD⁺
  synthesis via **enterohepatic circulation**, i.e. what reaches a distant tissue is not what was
  swallowed. Combined with *NMRK1* at the **7.8th percentile** in these tumour cells, the mechanistic
  chain "oral NR → tumour-cell NAD⁺" has **at least two weak links and neither was measured here.** The
  chain "oral NR → circulating nicotinamide → NAMPT salvage" is the more plausible one and is the route
  Part B says these cells depend on — but that is **`Mechanistic`, inferred, and untested in this
  disease**.
- **It does not touch the question of whether anyone should take anything.** `SCOPE.md`, boundaries 1–3.

---

## 9. Feasibility, verified live 2026-12-23 (perishable — re-verify, never carry)

ClinicalTrials.gov API v2, queried this session.

| Agent / route | Status | Band |
|---|---|---|
| **RPT1G**, selective NAMPT inhibitor, oral | **`NCT07107126` RECRUITING**, phase 1, **AML**, last update 2026-03-25 | **F4** — the class is **not** dead |
| **KPT-9274** (PAK4/NAMPT) + niacin ER ± nivolumab, solid tumours/NHL | **`NCT02702492` TERMINATED**, "sponsor decision" | F5 for this program; attribution **R5 commercial**, *not* R1 target-invalidation |
| **ATG-019** (PAK4/NAMPT) ± niacin ER | **`NCT04281420` TERMINATED**, "sponsor modified the study-product development strategy" | F5; **R5** |
| **KPT-9274** in R/R AML | **`NCT04914845` COMPLETED**, phase 1, last update 2026-01-27 | — |
| **OT-82** in R/R lymphoma | **`NCT03921879` UNKNOWN status**, last update **2020-10-23** | stale registry record; not evidence of anything |
| **NAMPT inhibition in any sarcoma** | **no trial found** | **F5** |
| **NR / NMN in any sarcoma** | **no trial found**. Nearest oncology-adjacent: NR in **Li-Fraumeni syndrome** (`NCT03789175`, COMPLETED, ph 1/2); NR for cancer-therapy-related cardiac dysfunction (`NCT05732051`, RECRUITING, ph 2); NR in MDS (`NCT07579429`, RECRUITING, ph 2); NR for persistent CIPN (`NCT04112641`, ACTIVE_NOT_RECRUITING, ph 2); oral NMN + DC vaccine (`NCT06036355`, EARLY_PHASE1, **UNKNOWN**) | **F5 for this disease.** NR/NMN are widely available as supplements, which is **availability, not evidence**, and availability is not a recommendation |

**Two of the three terminated NAMPT-inhibitor oncology programs co-administered niacin ER** — the
nicotinic-acid rescue strategy of PMID 20515945, carried into the clinic. Neither stopped for target
invalidation.

---

## 9b. Overlap with the standard-of-care regimen, as general mechanism only

Golden rule 7 requires standard-of-care interactions to be flagged. `SCOPE.md` boundary 1 forbids an
interaction check **presented as applying to a named or implied individual**. Both are satisfied by
stating the **published general mechanism** and saying plainly what it does and does not establish.
**Nothing below is an interaction assessment for anyone, and none of it is a reason to start, stop,
delay or time anything.** The regimen this disease is treated with is VDC/IE — vincristine,
doxorubicin, cyclophosphamide, ifosfamide, etoposide.

**The mechanistic overlap is real and it is PARP.** PARP1/2 consume NAD⁺ stoichiometrically to build
poly(ADP-ribose) during the repair of exactly the lesions this regimen makes: topoisomerase-II-poison
damage from doxorubicin and etoposide, and alkylator adducts from the two oxazaphosphorines. In these
tumour cells *PARP1* sits at the **88.1st pan-cancer expression percentile** (Part A) — well expressed,
though **not a dependency** (gene effect −0.185, indistinguishable from pan-cancer).

**The published evidence points in both directions and is thin in both.**

| Direction | Finding | Source | Tier / transfer |
|---|---|---|---|
| **Unfavourable — NAD⁺ availability buffers alkylator stress** | **NAD⁺ depletion with FK866 *sensitised* cells to alkylator genotoxic stress, and NR supplementation *rescued* that sensitisation.** The alkylators are sulfur- and nitrogen-mustard derivatives (CEES, **mechlorethamine**) — the same chemistry class as the oxazaphosphorines, not the same molecules | **PMID 37830610** (*Cells* 2023;12(19):2396), abstract read verbatim 2026-12-23 | `Preclinical-Cell`; **P3** — immortalised human keratinocytes and a monocyte line, **no sarcoma** |
| **Favourable — NAD⁺ repletion protects normal tissue during chemotherapy** | Boosting the NAD(P)⁺ metabolome protected fertility during chemotherapy | PMID 39169162 (*EMBO Mol Med* 2024) | `Preclinical-Animal`; **P4** — a normal-tissue endpoint, not a tumour one |
| **Favourable — NAD⁺ repletion potentiates chemotherapy** | **NR potentiated gemcitabine** in vitro and in subcutaneous PDAC models, via SIRT3 | **PMID 41349909** (*Biochem Pharmacol* 2026) | `Preclinical-Animal`; **P3** — pancreatic adenocarcinoma, **and gemcitabine is not in this regimen** |

**Read PMID 37830610 beyond its title, because the title overstates it.** Its own result is
**system-specific**: in HaCaT keratinocytes NR raised NAD⁺ and the PAR response but **did not** improve
DNA-damage repair, ATP levels or short- or long-term survival; it attenuated toxicity only in THP-1
cells. The authors' own conclusion is *"cell line-dependent protective effects … indicative of
system-specificity."* **The load-bearing half for this repository is the FK866 arm** — depleting NAD⁺
sensitised, and restoring it reversed that — because that is the arm whose direction is consistent with
Part B.

**What this establishes: nothing about this disease.** There is **no study of any NAD⁺ precursor with
any component of VDC/IE, in any sarcoma, at any tier.** The three findings above are two tumour types
and one normal-tissue endpoint, none of them round-cell, and they disagree. **The honest output is that
the mechanistic overlap exists, is plausible in both directions, and is unmeasured here** — which is
also why `sarcoma-chemo-interactions` cannot be run to a conclusion on this compound class and was not
forced to produce one.

---

## 10. What I could not establish

- **Which compartment wins.** The tumour arm and the immune arm are both real and they oppose each
  other. **No experiment in this sim, and no study located, measures the net effect of raising NAD⁺ in a
  round-cell sarcoma with an intact immune compartment.** This is the central question and it is open.
- **Anything about CD38 on tumour-infiltrating cells in this disease.** Part C's tumour cohorts cannot
  see lymphocytes at all. Single-cell or spatial data on a round-cell sarcoma would be needed, and none
  was searched for in this run (see the stall provenance in the register row).
- **Whether the Part B sensitivity transfers off the Ewing branch.** One CIC-DUX4 line exists in GDSC
  and it is the least sensitive in its arm. **P1 evidence, no P0 anchor.**
- **Any NAD⁺ concentration, anywhere.** Transcript and drug response only.
- **Whether the GDSC media contain nicotinic acid.** Named as the modifier that would change the
  in-vivo read of Part B, and not verified.
- **Whether *KMO* elevation is functional.** Expression only; no kynurenine measurement, no AHR readout,
  no NK co-culture.

---

## 11. Red-team pass (ADR-0017)

- **Disconfirm.** The strongest case against the tumour-side reading: Part A says NAMPT is **not** a
  selective CRISPR dependency, and Part B says NAMPT inhibition **is** selectively potent. Those
  disagree, and the disagreement is recorded rather than resolved in the result's favour. Plausible
  reconciliations — 21-day CRISPR knockout permits adaptation that acute pharmacology does not; the
  Preiss–Handler bypass (K-A3 fired) rescues knockout cells in media but has no substrate against
  FK866; off-target activity — **were not tested here.** If the CRISPR read is the truer one, the whole
  "feeds the tumour" direction weakens to "these cells need NAD⁺ like most cells do."
- **Alternative.** The whole Part B effect could be an **EWS-FLI1 artefact of the panel** rather than a
  round-cell property. PMID 28160567 supports exactly that, and the one CIC-DUX4 line points that way.
- **Flip-test.** If the result had come out the other way — round-cell lines *resistant* to NAMPT
  inhibition — I would have reported "the tumour has no particular appetite for NAD⁺ salvage", which
  would have made the immune arm the only live one. The criteria were written to allow that and did not
  need loosening.
- **Steer-audit.** The owner asked a question with a built-in hope ("would it help the immune side").
  The instruction was explicit that honest negatives are useful and the lead must not be forced to be
  promising. **The strongest finding of the night is the unfavourable one**, and the L-W1 sub-lead was
  killed by a criterion whose direction was written down before the run.

---

*Register rows: `simulation-output/leads-register.md` → `L-NAD-feed`, `L-NAD-cd38`, `L-NAD-timeout`,
`L-NAD-immune`. Research simulation only — not medical advice.*
