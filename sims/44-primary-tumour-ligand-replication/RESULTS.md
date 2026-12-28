# Sim 44 — Sim 43's surface-target result moved from cell lines to PRIMARY HUMAN TUMOURS, and the first CIC-DUX4-line perturbation arm in this repository

**Night 17 · 2026-12-28 · `sims/44-primary-tumour-ligand-replication/`**
**Leads under test:** `L-V4-NKLIGAND-BRANCH-PRESENT` (n16/17) · `L-V4-CD276-BRANCH` · `L-D1-MHCI-chromatin` (FH-N6.1) · `L-V34-NLRC5` · `L-D1-CRISPR-N0` (bounded, not closed)
**Run:** `.venv/bin/python sims/44-primary-tumour-ligand-replication/run_sim44.py` → exit 0
**Data:** `MANIFEST.md` — GSE60740 / GPL17811, two files, both sha256 recomputed this session from the bytes on disk

> Research and hypothesis generation only. Nothing here is a treatment, testing or dosing
> recommendation, and nothing here applies to any individual's regimen (`SCOPE.md`).

---

## 0. The one-paragraph answer

**The pre-registered criterion did not fire, so Sim 43's activating-ligand panel is not dead on
tissue — but almost everything else about Sim 43 that was quotable got smaller.** The panel is
**present** in 14 CIC-DUX4 primary tumours (0 of 6 measurable genes at or below the array floor), which
is what `K-44-A1` asked and is a genuine second independent night on **presence**. The **enrichment**
is a different story: Sim 43 found **4 of 7 HIGHER on the CIC branch**; in tissue it is **1 of 6**, and
**`PVR` reverses with complete separation** (Δ −0.6586, Cliff's δ = −1.000, p = 1.7 × 10⁻⁵).
**`CD276`/B7-H3 — "the only new druggable surface target this lane has produced" — survives only as a
direction**: Δ **+0.3165** against Sim 43's **+2.58**, p = 0.11, and **not above the comparator
maximum**, so its *complete-separation* form does **not** replicate. And the run's best result was not
the one it was built for: **`IB120`, the fourth CIC-DUX4 line that night 16 said nobody had looked at,
is in this series with a CIC-DUX4 shRNA knockdown arm, and it has been cached in this repository since
night 7.** On knockdown, ***NLRC5* rises +2.6050 and leads the class-I module — the opposite of what
Sim 34 found on night 11**, under conditions where Sim 34's own stated measurement limitation is
absent.

---

## 1. Why this run exists — and the criterion was written by somebody else, before tonight

`simulation-output/leads-register.md`, row **`L-V4-NKLIGAND-BRANCH-PRESENT`**, states its own
next-night kill criterion verbatim and did so **before this script existed**:

> *"For the next night: the panel fails to replicate in CIC-DUX4 PRIMARY TUMOURS (`GSE60740`), or array
> probes for the polymorphic `ULBP`/`MIC` loci prove uninterpretable — declared now, before that run"*

`simulation-output/vector-comparison.md` §8.1 then named the same computation as **the one thing that
would change the vector ranking and that IS runnable on public data today**, with the reason: Sim 43 is
the load-bearing new fact in that document and it has exactly three weaknesses, all of which this
single computation attacks at once.

| Sim 43 weakness | What this run does to it |
|---|---|
| cell lines are **CD99-high BULK** (PMID 42925917), biased away from the CD44-high reservoir | primary tumours contain **both** compartments — the only available move that escapes the cell-line bias without a new experiment |
| **n = 3 lines, and only 2 PATIENTS** (`ACH-002795`/`ACH-002796` share DepMap `PatientID` `PT-5JIQX7`) | **14 CIC-DUX4 primary tumours** — and 14 patients |
| one night; a second DepMap read would not be a second night | independent on **DATA** (tissue), **ASSAY** (array, not RNA-seq) and **PROVIDER** |

**It is not independent on the comparator axis, and that is this run's main structural limitation.**
See §6.

---

## 2. `K-44-A0` — the adequacy gate, evaluated FIRST, all four parts

### (i) Probe coverage — the pre-registered polymorphic-locus concern MATERIALISED

**`MICA` (Entrez 4276) has NO probeset on GPL17811.** The §8.1 caveat that was required to be declared
*before* the computation — *"array probes for `ULBP1/2/3` and `MICA`/`MICB` are polymorphic-locus
probes and may fail for reasons unrelated to biology"* — is the thing that happened. It is recorded as
a **COVERAGE GAP, never a zero and never branch absence** (ADR-0026): `MICA` is excluded from every
panel statistic below and the exclusion is restated wherever a panel number appears. **The panel is
6 of 7 measurable, not 7 of 7.** Every other panel gene (`ULBP1`, `ULBP2`, `ULBP3`, `MICB`, `PVR`,
`NECTIN2`, `CD276`, `STEAP1`, `IL1RAP`, `ENPP1`, and all eight class-I members) has a probeset, and the
platform table's own `Description` string is printed next to each in `run_log.txt` so a reader can see
the probeset is the gene claimed.

### (ii) Group assignment — **PASSES**

14 CIC-DUX4 primary tumour biopsies, 7 EWSR1-NFATc2 primary tumour biopsies, assigned from
`!Sample_characteristics_ch1` / `!Sample_title` **strings**, never by position; the 10 cell-line
samples are identified by a `growth medium:` characteristic and **excluded** from arms A/B/C.

### (iii) Housekeeping — **PASSES**, 1 of 5 movers against a declared bar of ≤ 1

`ACTB` +0.1542 · `GAPDH` −0.2451 · **`TUBB` +1.6153 (mover)** · `RPL13A` +0.4220 · `PPIA` +0.6033.
Declared before the run, not re-cut after it.

### (iv) Reproduction gate — **PASSES 8 of 8**, and this is why the numbers below can be trusted

This pipeline reproduces night 5's `L-D1-MHCI` figures from this same dataset, **every one within
0.006**:

| gene | this run | night 5 | diff |
|---|---|---|---|
| *HLA-A* | **−2.8186** | −2.82 | +0.0014 |
| *HLA-B* | **−2.5253** | −2.53 | +0.0047 |
| *HLA-C* | **−2.6747** | −2.68 | +0.0053 |
| *B2M* | **−1.1682** | −1.17 | +0.0018 |
| *TAP1* | **−2.6120** | −2.61 | −0.0020 |
| *NLRC5* | **−1.9603** | −1.96 | −0.0003 |
| *PSMB9* | **−4.5053** | −4.51 | +0.0047 |
| *HLA-E* | **−0.9856** | −0.99 | +0.0044 |

And the `ENPP1` reproduction control for night 10's `L-RC-ADENO-D1` returns **−5.9120 against a
published −5.912 — exact to four decimal places.**

> ⚠ **This is a reproduction of an existing result and is NOT a new night for `L-D1-MHCI` or
> `L-RC-ADENO-D1`.** A second read of the same dataset with the same estimator is not a second night,
> and neither row is credited one. What it establishes is narrower and still worth having: **the
> estimator declared in this script computes the same quantity the register already quotes**, so when
> §3–§5 disagree with Sim 43, the disagreement is about the data and not about the arithmetic (ADR-0030).

**Verdict: arms A/B/C interpretable — YES.**

---

## 3. Arm A — `K-44-A1`, the pre-registered criterion: **DOES NOT FIRE**

14 CIC-DUX4 primary tumours vs 7 EWSR1-NFATc2 primary tumours. Estimator `median`/`median`, arithmetic
difference of medians on native log2 array intensity, **no pseudocount, no fold change**. **Array
detection floor = 2.1546** (10th percentile of all probeset × sample values in the two cohorts pooled;
FREE CHOICE 4).

| gene | CIC median | cmp median | **Δ** | CIC range | at/below floor | **margin above floor** | Cliff's δ | MWU p | Sim 43 (lines) |
|---|---|---|---|---|---|---|---|---|---|
| `ULBP1` | 2.2579 | 2.2709 | −0.0130 | 2.1905–2.3845 | 0/14 | **+0.10** | −0.265 | 0.36 | (expressed) |
| **`ULBP2`** | 3.7743 | 2.6776 | **+1.0967** | 2.5572–5.2232 | 0/14 | +1.62 | **+0.755** | **0.0042** | **+1.04** |
| `ULBP3` | 2.5327 | 2.5506 | −0.0179 | 2.3970–3.4948 | 0/14 | **+0.38** | +0.122 | 0.689 | **+1.96** |
| **`MICA`** | — | — | — | — | — | — | — | — | **NOT MEASURABLE — no probeset** |
| `MICB` | 8.6517 | 8.9908 | −0.3391 | 3.5709–11.4245 | 0/14 | +6.50 | −0.041 | 0.913 | **+1.31** |
| **`PVR`** | 2.6635 | 3.3221 | **−0.6586** | 2.5207–2.7556 | 0/14 | **+0.51** | **−1.000** | **1.7 × 10⁻⁵** | (expressed) |
| `NECTIN2` | 4.9584 | 5.3404 | −0.3820 | 4.0852–5.3708 | 0/14 | +2.80 | −0.225 | 0.443 | **+1.45** |

**Panel median of the CIC-DUX4 group medians over the 6 measurable genes: 3.2189, against a floor of
2.1546. Genes with a CIC median at or below floor: 0 of 6.**

> **`K-44-A1` DOES NOT FIRE.** Bar: ≥ 4 of 6 at/below floor, **or** the panel median at/below floor.
> Neither condition is met. **Under the register's own pre-registered rule this is a genuine second,
> independent night for `L-V4-NKLIGAND-BRANCH-PRESENT` on the PRESENCE claim** — independent on data
> (tissue), assay (array) and provider.

### 3a. ⚠ But read the second column of that table — the ENRICHMENT claim does NOT replicate

This is the part that matters more than the criterion, and it must be stated at least as loudly.

- **Sim 43: 4 of 7 HIGHER on the CIC branch** (`ULBP2` +1.04, `ULBP3` +1.96, `MICB` +1.31, `NECTIN2`
  +1.45). **Sim 44: 1 of 6.** Only `ULBP2` replicates upward (+1.0967, δ +0.755, p = 0.0042) — and it
  replicates almost exactly.
- **`ULBP3` was Sim 43's headline "complete separation upward"** (three CIC values 3.1094 / 2.6485 /
  3.2750 against an Ewing **maximum** of 2.1473). **In tissue it is −0.0179 with p = 0.689.**
- **`PVR` reverses, and it is the cleanest single result in the arm**: Δ −0.6586, **Cliff's δ =
  −1.000 — complete separation DOWNWARD — p = 1.7 × 10⁻⁵.** Sim 43 reported `PVR` as expressed on both
  branches and used that to argue the phase-3 TIGIT failures are *"not explained by ligand absence
  here."* **That argument is now weaker on tissue than it was on lines**, though note `PVR` remains
  above the floor in all 14 tumours, so this is a *lower*, not an *absent*, call.
- **`MICB` and `NECTIN2` both lose their enrichment** (+1.31 → −0.34; +1.45 → −0.38), neither
  significant.

### 3b. ⚠ And the margins are thin for half the panel — an array-floor honesty note

The 10th-percentile floor is a **generous** bar on an array, where nothing reads zero. Looking at how
far each gene actually clears it:

- **Convincingly expressed:** `MICB` (+6.50 above floor), `NECTIN2` (+2.80), `ULBP2` (+1.62).
- **Barely above background:** `PVR` (+0.51), `ULBP3` (+0.38), **`ULBP1` (+0.10, with a total
  across-sample range of 0.19 log2 units — 2.1905 to 2.3845).**

**The honest reading is therefore narrower than "0 of 6 absent": in primary CIC-DUX4 tumours, 3 of the
6 measurable activating ligands are convincingly above background and 3 are not far from it.** The
criterion as pre-registered did not fire and is not being re-cut after the fact (ADR-0030) — but a
reader quoting "the panel is present in tissue" should quote this paragraph with it. Sim 43's
cell-line panel statistic of **3.1811 against a bar of 1.0** was a much more comfortable margin than
anything here, and the two bars are **not** comparable because the platforms are not.

---

## 4. Arm B — `CD276` / B7-H3: `K-44-B1` does not fire, and the target is DEMOTED anyway

| | CIC-DUX4 primary (n=14) | EWSR1-NFATc2 primary (n=7) |
|---|---|---|
| median | **6.8285** | 6.5120 |
| range | 6.2868 – 7.6780 | 6.0805 – **7.3646** |

**Δ = +0.3165 · Cliff's δ = +0.449 · MWU p = 0.11.**

> **`K-44-B1` DOES NOT FIRE** (it fires at Δ ≤ 0). The **direction** replicates.
>
> ⚠ **The stricter, secondary form — is the CIC median above the comparator MAXIMUM? — is NO.** And
> that is the form Sim 43's claim actually took: *"all three CIC lines 7.8779 / 6.2730 / 7.3598 above
> the Ewing maximum 5.6628, Δ +2.58 — complete separation."*

**So `CD276`'s magnitude falls by a factor of eight (+2.58 → +0.3165), its separation is lost, and its
p-value is 0.11.** `vector-comparison.md` §7.4 named `CD276` as the antigen V4's internal ADCC + NK
pairing *"should be rebuilt on"*, explicitly flagged as one night of Sim 43 data. **One night later, on
tissue, it is a weak direction and not a separation.** The target is not eliminated — it is expressed
well above the floor in every tumour (median 6.83 vs floor 2.15) — but **"branch-enriched with
complete separation" is a cell-line statement and must not be repeated as a tissue one.**

---

## 5. Arm C — secondary: Sim 43's three removals, in tissue

| gene | CIC median | cmp median | Δ (tissue) | Cliff's δ | MWU p | Sim 43 (lines) | reading |
|---|---|---|---|---|---|---|---|
| `STEAP1` | 2.4467 | 2.7569 | **−0.3102** | −0.408 | 0.149 | **−7.38** | see below |
| `IL1RAP` | 4.2398 | 3.4109 | **+0.8290** | +0.980 | 3.4 × 10⁻⁵ | −5.17 | **pre-declared as DEMOTED** |
| `ENPP1` | 2.5142 | 8.4261 | −5.9120 | −1.000 | 1.7 × 10⁻⁵ | −2.93 | **reproduction control — exact** |

- **`STEAP1`: the branch DIFFERENCE vanishes, but the absence does not — it broadens.** Sim 43's
  −7.38 was *"the largest clean branch difference the lane has produced"* and it *"ends the STEAP1-CAR
  route on this branch."* In tissue the difference is −0.3102 at p = 0.149. **But `STEAP1` sits at
  2.4467 in CIC tumours and 2.7569 in the comparator — i.e. only +0.29 and +0.60 above a floor of
  2.1546, near background in BOTH entities.** The correct restatement is therefore **not** "STEAP1 is
  back on the table": it is that **in primary tissue `STEAP1` is near-background in CIC-DUX4 *and* in
  EWSR1-NFATc2 tumours, so the quantity Sim 43 measured as a branch difference reads in tissue as a
  shared near-absence.** The route stays closed; the *kind* of claim closing it changes. ⚠ Sim 43's
  comparator was 24 **Ewing** lines, where `STEAP1`'s median was 7.4933 with 0/24 below the bar — so
  the collapse of the difference here is **confounded with the comparator change** (§6) and cannot be
  attributed to tissue-vs-line.
- **`IL1RAP` reverses, exactly as this script pre-declared it might.** FREE CHOICE 6 stated before the
  run that `IL1RAP` **is not a positive control in this comparison**: it is EWSR1::FLI1-induced, Sim 43
  compared against EWSR1::ETS Ewing lines, and **EWSR1-NFATc2 is not an ETS fusion**, so the expected
  direction is not the same. It came back **+0.8290** — higher on the CIC branch. **The pre-registration
  is what makes this an observation rather than a surprise**, and it is logged as an observation, not a
  finding: an `IL1RAP` difference against an NFATc2 comparator carries no information about the
  EWSR1::FLI1 biology that made `IL1RAP` a control in the first place.
- **`ENPP1` reproduces night 10 exactly** (§2 (iv)).

---

## 6. ⚠ The structural limitation of this whole run, stated plainly

**The comparator changed at the same time as the platform and the material.** Sim 43 compared 3
CIC-DUX4 **lines** against **24 EWSR1::ETS Ewing lines** by RNA-seq. Sim 44 compares 14 CIC-DUX4
**primary tumours** against **7 EWSR1-NFATc2 primary tumours** by array.

> **So wherever a direction differs between the two, the difference is CONFOUNDED between four
> simultaneous changes — tissue vs line, array vs RNA-seq, provider, and comparator entity — and this
> run cannot attribute it to any one of them.**

This cuts both ways and both halves are carried:

- It **strengthens** the presence call. A gene above background in 14 tumours *and* in 3 lines, on two
  platforms, from two providers, is a more robust presence statement than either alone — and presence
  is what `K-44-A1` tested.
- It **weakens** every enrichment comparison. "4 of 7 higher → 1 of 6 higher" is not cleanly a
  tissue-vs-line result, because EWSR1-NFATc2 is a different entity from Ewing and no reason has been
  established why it should carry Ewing-like ligand levels. **The register row must say "enrichment not
  replicated against a DIFFERENT comparator", not "enrichment refuted in tissue."**

What it would take to remove the confound: the same panel in **CIC-DUX4 primary tumours vs EWSR1::ETS
Ewing primary tumours** on one platform. **Sources searched for one tonight: GSE60740 (this series —
contains no Ewing/EWSR1::ETS primary arm) and GSE34800 (cached, already on disk from night 7). NOT
searched: a GEO/ArrayExpress sweep for a round-cell series carrying both entities, the ICGC/TARGET
sarcoma cohorts, or any single-cell round-cell dataset.** Per ADR-0026 this is a statement about the
search and not about the world — **it is NOT established that no such cohort exists.**

---

## 7. Arm D — `IB120`: the fourth CIC-DUX4 line, and the first CIC-DUX4-line perturbation arm in this repository

### 7a. First, a defect in this lane's own bookkeeping, recorded and not smoothed over

Night 16 found `IB120` — *"a FOURTH CIC-DUX4 line, in NEITHER DepMap NOR Cell Model Passport"* — and
called it **"the one unambiguously additive find of the night"**, *"the only route out of the `n = 3`
problem that surfaced tonight, and nobody has looked."* It was night 17's priority 3.

**`IB120` is in GSE60740, with CIC-DUX4 shRNA knockdown and empty-vector arms, and that file has been
cached in this repository since 2026-12-21 (`sims/19-*/data/`).** It was read by Sims 19, 29 and 32 for
other genes. **Nobody looked at the sample titles.** Recorded here under ADR-0025 as a defect in
earlier work rather than quietly fixed; the lesson is narrow and practical — **this lane re-downloads
and re-searches for resources it already has on disk**, and the cheapest audit available to a future
night is to enumerate the sample titles of every cached series.

Its consequence is larger than the embarrassment. **Sim 34 had to test "does removing CIC-DUX4 activity
release the MHC-I module?" through a p300/CBP bromodomain inhibitor in a different line, because no
CIC-DUX4 knockdown series was known to be available.** One was.

### 7b. `K-44-D0` — perturbation-action gate, evaluated FIRST: **PASSES, 4 of 5**

CIC-DUX4 shRNA (n = 4: two shRNAs × two replicates, `GSM1486558`–`GSM1486561`) vs empty vector
(n = 2: `GSM1486562`, `GSM1486563`). Bar declared before the run: ≥ 3 of 5 canonical CIC-DUX4 targets
down by > 0.5 log2 — the same five-gene set and bar Sim 34 used for the same purpose.

*ETV4* **−3.9652** · *ETV5* **−2.5704** · *SPRY4* **−2.7973** · *DUSP6* **−1.3808** · *CCND2* **+0.0926
(does NOT fall)**.

**4 of 5 — say 4 of 5, not 5 of 5.** `CCND2` is the exception and it is the one Sim 34's iP300w arm
reported as falling (−1.833), so the two perturbations do not produce identical target profiles.

### 7c. `K-44-D1` — EXPLORATORY, no criterion fires: what moves when CIC-DUX4 activity is removed

"Moves" = |Δ| > 1.0 log2 (FREE CHOICE 5, the same bar as Sim 34's perturbation arm).

| gene | shRNA | empty vector | **Δ** | |
|---|---|---|---|---|
| ***NLRC5*** | 6.2272 | 3.6222 | **+2.6050** | **MOVES UP — the largest mover in the arm** |
| ***TAP1*** | 8.9041 | 7.2871 | **+1.6170** | **MOVES UP** |
| ***ULBP2*** | 5.8449 | 4.6931 | **+1.1518** | **MOVES UP** |
| *PSMB9* | 6.3698 | 5.7531 | +0.6167 | |
| *HLA-A* | 7.4731 | 6.9091 | +0.5640 | |
| *B2M* | 14.0359 | 13.5185 | +0.5175 | |
| *MICB* | 7.9536 | 7.2516 | +0.7020 | |
| *HLA-E* | 8.4830 | 8.2182 | +0.2648 | |
| *PVR* | 2.9615 | 2.7875 | +0.1741 | |
| *HLA-C* | 10.9285 | 10.8650 | +0.0636 | |
| ***HLA-B*** | 10.3389 | 10.3010 | **+0.0379** | **FLAT** |
| *ULBP1* | 2.3240 | 2.3330 | −0.0090 | |
| *ULBP3* | 2.5780 | 2.6047 | −0.0267 | |
| *CD276* | 6.1088 | 6.6811 | −0.5723 | |
| *NECTIN2* | 4.8141 | 5.4754 | −0.6613 | |

**3 of 15 measurable genes move: *NLRC5* up, *TAP1* up, *ULBP2* up.**

### 7d. This CONTESTS Sim 34's `K-34-C1` — it does not overturn it

Sim 34 (night 11) **fired `K-34-C1`**: under iP300w, ***NLRC5* was the only class-I module member to
FALL** (−0.488) while the module median rose (+0.2895) — *"the exact opposite of what the
transactivator-mediation hypothesis predicts."* **Sim 34 itself called it a weak fire**, and said why:
*NLRC5* read **1.092 FPKM control / 0.492 treated**, i.e. the treated mean **below the declared 1.0
detection floor** and the control mean barely above it. Its own honest statement was: *"in the one
CIC-DUX4 series where the driver program was demonstrably suppressed, NLRC5 did not lead the class-I
module and was measured too close to the floor to say where it went."*

**In Sim 44 that limitation is absent.** *NLRC5* reads **3.6222 in empty vector against an array floor
of 2.1546** — measurably above background — and rises **+2.6050**, leading the module by a margin
(next is *TAP1* at +1.6170).

| | Sim 34 arm A (night 11) | **Sim 44 arm D (night 17)** |
|---|---|---|
| line | GSE165729, a CIC-DUX4 line | **`IB120`** — a fourth CIC-DUX4 line |
| perturbation | **iP300w 0.3 µM** — p300/CBP bromodomain inhibition, *indirect* | **CIC-DUX4 shRNA** — *directed at the driver itself* |
| action control | 5/5 canonical targets down | **4/5 down** |
| *NLRC5* vs the detection floor | **at/below it** (1.092 → 0.492 FPKM, floor 1.0) | **above it** (3.6222, floor 2.1546) |
| *NLRC5* | **−0.488 — falls, `K-34-C1` FIRES** | **+2.6050 — rises and LEADS** |
| provider | one laboratory | a different laboratory |

> **Report this as a CONTESTED PAIR.** Two perturbation arms, two CIC-DUX4-branch lines, two
> modalities, two providers, **opposite answers.** **`K-34-C1` is NOT retracted** — ADR-0030 requires
> checking that two runs computed the same quantity before anything is withdrawn, and **they did not**:
> a bromodomain-inhibitor perturbation of one line is not a driver-knockdown of another. What Sim 44
> adds is that **the arm answering "yes" is the one where the gene was measured above the floor and
> where the perturbation was aimed at the driver rather than at a coactivator.** The
> transactivator-mediation hypothesis behind `L-D1-MHCI-chromatin` is therefore **back in play and
> contested, not refuted.**

### 7e. ⚠ The dissociation inside the module is the more interesting half

**The transactivator and the machinery rise; the class-I heavy chains do not follow.**

*NLRC5* +2.61, *TAP1* +1.62, *PSMB9* +0.62 — against ***HLA-B* +0.04**, *HLA-C* +0.06, *HLA-A* +0.56,
*B2M* +0.52.

So **even a 2.6-log2 rise in the transactivator delivered a 0.04-log2 change in *HLA-B*.** That is a
data-grounded qualification of *"the lever on this branch is a transactivator, not chromatin"* which
cuts against the optimistic reading of V3's bridge as much as against the chromatin one: **whatever
layer is pushed, something downstream of *NLRC5* is not following at this resolution.** Whether that is
a kinetic effect (one timepoint, and Sim 34's module rise was *late*), a saturation effect (*HLA-B* is
already at 10.30, near the top of this array's range, while *NLRC5* starts at 3.62), or a genuine
uncoupling **cannot be distinguished here** — and the saturation explanation is the one a critic should
reach for first, because it is the cheapest.

### 7f. And a tension this run creates and does not resolve

In **tissue**, *HLA-B* (−2.5253) and *NLRC5* (−1.9603) are suppressed **together** in CIC-DUX4 tumours.
In the **knockdown**, they come **apart** (*NLRC5* +2.61, *HLA-B* +0.04). Those two facts sit side by
side and **this run does not reconcile them.** Recorded as an open question rather than papered over.

Likewise: *ULBP2* is **higher** on the CIC-DUX4 branch in tissue (+1.0967) and **rises when CIC-DUX4 is
knocked down** (+1.1518). Read naively that says the fusion *suppresses* *ULBP2*, which would make
*ULBP2*-high on the CIC branch **not** a fusion-driven gain. Different comparators, different
quantities — but the signs do not compose, and that is said rather than hidden.

### 7g. Mandatory caveats on Arm D — carry every one of these with any citation

- **n = 4 vs 2, one series, one laboratory, and NO p-value** (declared before the run: the n cannot
  support one). **It is a DIRECTION.**
- **shRNA, NOT CRISPR.** A perturbation, not a genetic-dependency screen. **It does NOT close
  `L-D1-CRISPR-N0`** (0.99; `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix, confirmed in Cell
  Model Passport on night 16). It **bounds** that constraint — functional data on a CIC-DUX4 line does
  exist — without touching the dependency question.
- **Transcript, never surface protein and never surface density** — and density is the quantity PMID
  18657862 correlated with NK lysis. `L-V4-IMMUNOPEPTIDOME` stays `NOT RUN`.
- **`IB120`'s label rests on ONE provider** — the GEO submitter. ADR-0032 applies in principle;
  **Cellosaurus and Cell Model Passport were NOT searched for it tonight**, and that is recorded as NOT
  SEARCHED, never as agreement.
- A knockdown of the driver is **not** a therapy and nothing here says otherwise.

---

## 8. Criteria summary

| Criterion | Pre-registered statement | Outcome |
|---|---|---|
| **`K-44-A0`** | probe coverage · group assignment · housekeeping ≤ 1 mover · reproduce night 5 within ±0.10 | **PASSES all four** (coverage gap on `MICA` recorded; 8/8 reproduced within 0.006) |
| **`K-44-A1`** | **written by the register row before this run** — panel fails to replicate in primary tumours, or the polymorphic probes prove uninterpretable | **DOES NOT FIRE** — 0/6 at or below floor, panel median 3.2189 vs floor 2.1546. ⚠ Qualified by §3a (enrichment not replicated) and §3b (3 of 6 margins thin) |
| **`K-44-B1`** | `CD276` Δ ≤ 0 → the only new druggable surface target fails | **DOES NOT FIRE** (Δ +0.3165) — but the **complete-separation** form does **NOT** replicate (not above comparator max; p = 0.11) |
| **`K-44-C1`** | secondary, not load-bearing — do Sim 43's three removals replicate? | `STEAP1` −0.3102 (p 0.149, near-background in both); `IL1RAP` **+0.8290, pre-declared as demoted**; `ENPP1` **−5.9120, reproduces exactly** |
| **`K-44-D0`** | ≥ 3 of 5 canonical CIC-DUX4 targets down > 0.5 log2, **evaluated before any Arm D read-out** | **PASSES, 4 of 5** (`CCND2` +0.0926 does not fall) |
| **`K-44-D1`** | exploratory, **no criterion fires** — does the panel move on driver removal? | ***NLRC5* +2.6050**, *TAP1* +1.6170, *ULBP2* +1.1518 move; *HLA-B* +0.0379 flat |

---

## 9. What this run could not establish

1. **Whether any of these transcripts is on the cell surface as protein, at any density.** Every number
   is transcript. An expression array is still transcript. **Surface pMHC-I has never been measured in
   this tumour class, in either direction.**
2. **Whether any immune effector engages this tumour at all (`K1`).** Unmoved for a **fifteenth**
   consecutive night. Nothing here touches it, and nothing here was modelled around it.
3. **Whether the enrichment loss in §3a is a tissue effect, a platform effect, a provider effect or a
   comparator effect.** Four things changed at once (§6). **It cannot be attributed.**
4. **Whether the activating ligands are present on the CD44-high persister reservoir.** Primary tumours
   contain both compartments, which is why this run was worth doing — but **bulk tissue cannot assign a
   transcript to a compartment.** A sorted CD44-high / CD99-high comparison is what the question needs
   and no resource read here provides it. `CASE-BASELINE.md` §4 names the reservoir as the actual
   unsolved problem and it remains the thing this lane cannot reach.
5. **Whether `NLRC5` leads the class-I module on driver removal.** One arm says yes above the floor,
   one arm says no at the floor. **1–1, contested** (§7d).
6. **Whether anything in Arm D is a dependency.** `n = 0` CRISPR on this branch; shRNA ≠ dependency
   screen.
7. **Whether `IB120` is a CIC-DUX4 line by any provider other than the GEO submitter.** Not searched.
8. **Whether a CIC-DUX4-vs-Ewing PRIMARY TUMOUR cohort exists on one platform** — the comparison that
   would remove §6's confound. Searched: GSE60740, GSE34800. Not searched: a GEO/ArrayExpress sweep,
   ICGC/TARGET sarcoma cohorts, any single-cell round-cell dataset. **A statement about the search, not
   about the world** (ADR-0026).

---

## 10. Tiering

| Claim | Tier | Calibrated confidence |
|---|---|---|
| The activating-ligand panel is **present** (above array background) in 14 CIC-DUX4 primary tumours | `Mechanistic` (primary human tumour expression, observational) | **0.85** on presence, qualified by §3b — 3 of 6 margins are thin |
| The panel is **enriched** on the CIC-DUX4 branch | — | **0.15** — 1 of 6 in tissue vs 4 of 7 in lines; **not refuted, confounded** (§6) |
| `CD276`/B7-H3 is **higher** on the CIC-DUX4 branch | `Mechanistic` | **0.45** on direction; **0.10** that *complete separation* replicates |
| `PVR` is **lower** on the CIC-DUX4 branch in primary tumours | `Mechanistic` | **0.80** — Cliff's δ −1.000, p = 1.7 × 10⁻⁵, one cohort, one night |
| Removing CIC-DUX4 activity **releases the class-I transactivator**, and *NLRC5* leads | `Preclinical-Cell` | **0.55** — contested 1–1 against Sim 34; the better-conditioned measurement, but n = 4 vs 2 |
| The transactivator rises **without** a comparable rise in the class-I heavy chains | `Preclinical-Cell` | **0.50** — real in this arm; **saturation is an unexcluded explanation** |

**Not a treatment recommendation. Not a diagnosis. Not a testing recommendation. Not about any
individual.**
