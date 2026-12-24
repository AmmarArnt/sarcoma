# Sim 27 — ENPP1: right about the enzyme, wrong about the mechanism; and *ENPP3* is the one that is actually round-cell-specific

**Night 9 · 2026-12-24 · lane: nightly research · Era B**

> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person**
> (`SCOPE.md`, ADR-0028). Nothing here is an assessment of any individual's regimen and no dose appears
> anywhere in this directory.

**Lead under test:** `L-RC-ENPP1` (night 8, 0.60) — *an adenosine-generating ectoenzyme route IS
assembled in this tumour and it is CD38-INDEPENDENT, running ENPP1 (tumour) → ENTPD1 (myeloid/stromal)
→ NT5E (CAF/endothelium)*.

**Scripts:** `sim27_enpp1.py` (main), `sim27_addendum.py` (two criterion defects + the *ENPP3* finding).
**Data:** DepMap 24Q4 (cached, `sims/14-*/data/`) · GSE277083 (cached, `sims/24-*/data/`).
**Verdicts:** `data/sim27_verdict.json`, `data/sim27_addendum_verdict.json`.

---

## The three-sentence version

**The lead is right that ENPP1 is on the tumour cell and wrong about almost everything else.** *ENPP1*
is **not** round-cell-specific (K-27-B1 **FIRES**: 2.761 vs 2.503 in 104 other sarcoma lines, **p =
0.342**), the adenosine receivers are not detectable on the infiltrate (K-27-D1 **FIRES**, and a
properly calibrated within-patient re-test agreed), and the final enzyme of the route — *NT5E*/CD73 — is
**selectively LOW in this lineage** (0.287 vs 5.154 in other sarcoma, 15.8th pan-cancer percentile).
**What survived instead is a different mechanism and a different gene**: the cGAS–STING machinery is
intact in the tumour cells (*TMEM173* **48.1%**, *IFI16* 72.8%, *IRF3* 40.5%), which is the substrate
ENPP1 is actually being drugged against in the clinic — and ***ENPP3*, carried only as a control, is the
ectoenzyme with complete separation from 104 other sarcoma lines and a recruiting ENPP3 × CD3 bispecific
behind it.**

---

## Pre-registered criteria and outcomes

Order fixed in the script docstring before first execution. Adequacy gates evaluated **first**.

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-27-A0** | DepMap merge reproduces Sim 25 (round-cell *KMO* 4.822, n = 27) | **PASSES** — 4.8222, n = 27, 1,673 lines |
| **K-27-A1** | single-cell merge reproduces Sim 24 (6,228 cells, *ENPP1* tumour 63.8%) | **PASSES** — 6,228 cells, **63.79%** |
| **K-27-B1** | *ENPP1* is not round-cell-specific | **FIRES** |
| **K-27-C1** | *(NOT a kill — one-directional by declaration)* is *ENPP1* a dependency? | **NOT INFORMATIVE** — no dependency, as expected; refutes nothing |
| **K-27-D1** | no adenosine receptor reaches 5% in tumour-infiltrating T or myeloid cells | **FIRES**, with a power disclosure |
| **K-27-E1** | cGAS–STING machinery at floor in tumour cells | **does NOT fire** — *and the criterion's gene set was wrong; see below* |
| **K-27-E1b** | re-evaluated with the symbol the matrix actually carries | **does NOT fire** — 3/5, verdict unchanged, denominator corrected |
| **K-27-D2** | *ADORA2A* not enriched on tumour-infiltrating vs circulating T cells, paired | **FIRES** — and the direction is 2/4, inconsistent |
| **K-27-F1** | no single compartment can complete ATP → adenosine alone | **does NOT fire** — but only via fibroblasts (4.26%); tumour cells 0.38% |
| **K-27-G1** | *ENPP3* is not tumour-cell-restricted in primary tissue | **does NOT fire** — 29.64% tumour vs 2.13% highest non-tumour |
| **K-27-G2** | *ENPP3*'s lineage separation is not clean | **does NOT fire** — **104/104** other-sarcoma lines below the round-cell median |
| **K-27-H1** | the CIC-DUX4-below-Ewing pattern is not general | **does NOT fire — 7/7 lane-claimed genes, 0/5 housekeeping controls** |

---

## 1. *ENPP1* is not a round-cell gene (K-27-B1 FIRES)

Night 7 put *ENPP1* at the 82.2nd pan-cancer percentile and the register read that as support. The check
that was decisive for *KMO* on night 8 — **round-cell vs 104 OTHER SARCOMA lines** — had never been run.

| Gene | Round-cell median | Other sarcoma (n = 104) | p | Non-sarcoma | Other-sarcoma lines **above** the RC median |
|---|---|---|---|---|---|
| ***ENPP1*** | 2.761 | **2.503** | **0.342** | 0.993 | **46/104** |
| *ENTPD1* | 1.669 | 1.094 | 8.5 × 10⁻⁴ | 1.151 | 22/104 |
| ***NT5E*** | **0.287** | **5.154** | **1.1 × 10⁻⁸** | 4.155 | **88/104** |
| ***ENPP3*** | **2.310** | **0.091** | **3.2 × 10⁻⁹** | 0.070 | **0/104** |
| *ALPL* | 2.860 | 1.929 | 0.096 | 0.183 | 37/104 |
| *CD38* | 0.084 | 0.084 | 0.875 | 0.138 | 49/104 |
| *KMO* (night-8 reference) | 4.822 | 0.084 | 9.1 × 10⁻¹⁴ | 0.176 | 0/104 |

**ENPP1's elevation is a solid-tumour-versus-blood-cancer elevation, not a round-cell one.** Against
other sarcomas it is a coin flip. The "assembled in THIS tumour" framing loses its lineage claim.

**And the unanticipated half of the same table is larger than the intended half:** ***NT5E*/CD73 is
round-cell-LOW — 15.8th pan-cancer percentile, with 88 of 104 other sarcoma lines above the round-cell
median.** Night 7 recorded CD73 as "at floor in 18/27 lines" and read it as *absent from the tumour
cell*. It is more than absent: it is **selectively depleted in this lineage relative to other
sarcomas**, which is why night 8 found CD73 on CAFs and endothelium instead.

## 2. The route has no detectable receiver (K-27-D1 fires, and the honest re-test agrees)

**The blood sensitivity anchor was computed first, as pre-registered** (night 8's `K-24-A1` lesson).

| Receptor | Blood monocyte | Blood T | Tumour T | Tumour myeloid | Tumour cell |
|---|---|---|---|---|---|
| *ADORA1* | 0.00% | 0.00% | 0.00% | 0.00% | 0.10% |
| ***ADORA2A*** | 0.17% | **1.25%** | **4.51%** | 1.34% | 1.71% |
| *ADORA2B* | 0.09% | 0.03% | 0.00% | 0.89% | 3.12% |
| *ADORA3* | 0.17% | 0.00% | 0.00% | 2.23% | 0.02% |

⚠ **DEFECT 2, recorded rather than quietly fixed.** The 5% cut was fixed **without reference to the
anchor measured in the same run**. *ADORA1*, *ADORA2B* and *ADORA3* sit at ≤1% even in blood monocytes,
where they are certainly expressed — for those three the protocol cannot tell absence from
insensitivity, and the verdict is **"below the detection floor", not "absent"**. *ADORA2A* is the only
receptor this assay demonstrably sees, and 4.51% cannot clear a 5% bar on a gene whose blood maximum is
1.25%. **A cut that could not be cleared is not a test.** This is the **fifth badly-specified threshold
in five nights** and a new variety.

**So it was re-tested properly, within patient (K-27-D2) — and the kill stood anyway:**

| Patient | Tumour T | Blood T | |
|---|---|---|---|
| 001 | 0.00% (n = 41) | 3.95% (n = 152) | not higher |
| 005 | 4.00% (n = 25) | 1.31% (n = 610) | higher |
| 010 | 0.00% (n = 21) | 1.27% (n = 158) | not higher |
| 038 | 1.03% (n = 97) | 0.49% (n = 1,237) | higher |

**2/4, inconsistent; median 0.52% tumour vs 1.29% blood — a ratio of 0.40×, i.e. LOWER in the tumour.**
Paired Wilcoxon p = 0.875, against a stated exact-test floor of 0.125 at n = 4. **The suspicion that the
criterion was badly specified was correct; the conclusion it reached was not changed by fixing it.**
Tumour T-cell counts are 21–97, so one positive cell is 1–5% — this is sampling noise either way.

## 3. The mechanism reassignment (K-27-E1b) — and the field is already there

ENPP1's best-evidenced immuno-oncology role is not ATP → AMP. It is hydrolysis of extracellular
2′3′-cGAMP, blunting STING. That reading needs the cGAS–STING machinery present:

| Component | Tumour cells | Blood-monocyte anchor |
|---|---|---|
| *CGAS* | 8.38% | 4.06% |
| ***TMEM173*** (STING) | **48.11%** | 5.69% |
| *IFI16* | **72.82%** | 25.14% |
| *TBK1* | 7.08% | 4.32% |
| *IRF3* | **40.53%** | 5.77% |
| *ISG15* (output) | 24.54% | 8.04% |
| *IFIT1* (output) | 11.06% | 1.84% |

⚠ **DEFECT 1, recorded.** The main run's criterion enumerated `STING1`; **GSE277083 carries the old
symbol `TMEM173`**, so the central node returned NaN and "2 of 5 present" was computed over a set whose
most important member was structurally unmeasurable. Corrected: **3 of 5, and STING itself is the
second-most-detected component in the panel.** The verdict is unchanged; the denominator was wrong
either way. **This is the third recurrence in this lane of a silent symbol/label mismatch inside a
control** (Sim 15's NaN, night 7's `"CNS/neural"`, this) — and a **fourth** followed immediately
(§5).

**Perishable status, verified live 2026-12-24 — and it points the same way.** Every clinical-stage
ENPP1 inhibitor found is developed as a **STING-pathway potentiator**, not as an adenosine-axis agent:

| Agent | NCT | Status | Phase | Last update |
|---|---|---|---|---|
| **SR-8541A** (ENPP1 inhibitor) + ICI | `NCT06063681` | **RECRUITING** | 1 | 2025-06-08 |
| **TXN10128** | `NCT05978492` | **RECRUITING** | 1 | 2025-04-24 |
| **TXN10128** combination | `NCT07933055` | **RECRUITING** | 1b/2 | 2026-11-12 |
| **RBS2418** + tremelimumab/durvalumab | `NCT07175441` | **RECRUITING** | 2 | 2026-04-24 |
| **RBS2418** (colorectal) | `NCT06824064` | **RECRUITING** | 2 | 2026-11-25 |
| **ENPP1/cGAS + FAP IHC profiling in solid tumours** | `NCT07808164` | **RECRUITING** | — | 2026-10-26 |

⚠ **`INZ-701` must NOT be conflated with these: it is ENPP1 *replacement* for hereditary ENPP1
deficiency — the opposite direction, non-oncology.** ⚠ **Zero ENPP1-inhibitor trials in any sarcoma.**
Band: **F3/F4** — a real recruiting oncology class, no sarcoma study, no approval.

**So the honest reassignment is: the enzyme is present and round-cell-unremarkable; the adenosine story
it was attached to does not hold here; the cGAMP/STING story has its machinery, an IFN output above the
blood anchor, and the entire clinical-stage pipeline behind it.** That is a better hypothesis than the
one the lead carried, and it is **not** a confirmation of the lead.

## 4. The route is obligately paracrine (K-27-F1 does not fire — barely)

| Compartment | n | *ENPP1* | *NT5E* | **both** | all three |
|---|---|---|---|---|---|
| Ewing sarcoma (tumour) | 5,253 | 63.79% | 0.80% | **0.38%** | 0.00% |
| Fibroblast (CAF) | 141 | 8.51% | 36.88% | **4.26%** | 2.13% |
| Endothelial | 68 | 0.00% | 13.23% | 0.00% | 0.00% |
| Myeloid | 224 | 1.34% | 0.45% | 0.00% | 0.00% |
| T | 488 | 2.25% | 0.82% | 0.00% | 0.00% |

The criterion survives **only through the 141-cell fibroblast compartment**. **No tumour cell can
complete ATP → adenosine** (0.38%). This is a **tractability statement, not a refutation**: an
obligately paracrine three-compartment chain is harder to interrupt and harder to assay than a
cell-autonomous one, and the register should carry that rather than imply a clean axis.

## 5. *ENPP3* — the unanticipated lead, and the fourth time a control panel has out-produced the hypothesis

The ectoenzyme panel was carried as context for ENPP1, exactly as Sim 14 carried its chromatin panel,
Sim 23 its de-novo panel and Sim 25 its compound ranking.

- **Round-cell median 2.310 vs other sarcoma 0.091 — 104/104 other-sarcoma lines below the round-cell
  median, p = 3.2 × 10⁻⁹, 96.2nd pan-cancer percentile. Complete separation, the same signature *KMO*
  showed on night 8.**
- **Tumour-cell-restricted in primary tissue: 29.64% of tumour cells vs a maximum of 2.13% in any other
  compartment** (T 0.00%, myeloid 0.45%, endothelial 0.00%, B 0.00%, osteoclast 0.00%).
- **Clinical-stage agent, verified live from the official title 2026-12-24: `NCT06178614`,
  JNJ-87890387, an *"Ectonucleotide Pyrophosphatase/Phosphodiesterase Family Member 3 (ENPP3) × CD3
  Bispecific Antibody"*, phase 1, advanced solid tumours, RECRUITING, last update 2026-12-18.** Also
  `NCT07564232` (LNK001, ccRCC, RECRUITING). **No sarcoma study of either.**
- **Nothing in this repository has ever examined *ENPP3*.**

⚠ **Three bounds travel with it, and the first is fatal on one branch.**
1. **All three CIC-DUX4 lines are *ENPP3* = 0.000**, against an Ewing median of 2.888. **Golden rule 9
   in its strongest form: on the D1 branch — one of the two joint-highest posteriors — the target is
   absent, not merely weaker.**
2. **29.64% detection means ~70% of tumour cells are negative.** A T-cell engager against a target on
   under a third of cells leaves a large antigen-negative reservoir by construction.
3. Transcript is not surface protein, single-cell dropout inflates "negative", and nothing here
   measured ENPP3 protein or enzyme activity. The agent's own status is perishable.

⚠ **DEFECT 3.** `K-27-D2`'s first run reported `0 shared patients` and **NOT EVALUABLE** because it
preferred the `Sample2` column (`Primary_001` / `CTC_001`), whose `_`-split yields `Primary` and `CTC`
and never matches; Sim 24 used `Sample` (`001_Primary` / `001_CTC`). **Fourth recurrence of a silent
label/symbol mismatch in a control or a join, and the second tonight.** The join now asserts rather than
assumes, and refuses to report NOT EVALUABLE off a failed join.

## 6. ⚠ The result with the widest consequences: "round-cell-specific" has been meaning "Ewing-specific"

K-27-H1 was pre-registered in the addendum after the main run showed *ENPP3* and *ENPP1* both near zero
in the three CIC-DUX4 lines. **It asks whether that is a property of these genes or of the cohort.**

| Group | Gene | CIC-DUX4 values | Ewing median | CIC below Ewing median | |
|---|---|---|---|---|---|
| lane-claimed | *KMO* | 0.345, 0.642, 0.227 | 5.138 | **3/3** | complete separation |
| lane-claimed | *QPRT* | 0.696, 0.043, 0.163 | 5.424 | **3/3** | complete separation |
| lane-claimed | *ENPP3* | 0.000, 0.000, 0.000 | 2.888 | **3/3** | complete separation |
| lane-claimed | *ENPP1* | 0.275, 0.070, 0.903 | 3.205 | **3/3** | |
| lane-claimed | *ENTPD1* | 0.669, 0.585, 0.903 | 1.731 | **3/3** | complete separation |
| lane-claimed | *SLFN11* | 0.275, 0.903, 0.029 | 6.512 | **3/3** | complete separation |
| lane-claimed | *ALPL* | 0.856, 0.111, 0.322 | 2.869 | **3/3** | |
| **housekeeping** | *ACTB* | 11.103, 11.221, 10.508 | 11.064 | 1/3 | |
| **housekeeping** | *GAPDH* | 12.085, 11.505, 11.332 | 11.963 | 2/3 | |
| **housekeeping** | *RPL13A* | 11.375, 12.389, 12.764 | 11.641 | 1/3 | |
| **housekeeping** | *TBP* | 5.121, 4.064, 3.706 | 4.016 | 1/3 | |
| **housekeeping** | *PPIA* | 11.645, 12.133, 11.780 | 12.079 | 2/3 | |
| lineage marker | *NKX2-2* | 0.124, 0.000, 0.000 | 5.181 | 3/3 | |
| lineage marker | *PAX7* | 0.057, 0.000, 0.000 | 5.716 | 3/3 | |
| lineage marker | *CD99* | 9.862, 8.018, 8.332 | 10.079 | 3/3 | |

**7/7 lane-claimed "round-cell-elevated" genes place all three CIC-DUX4 lines below the Ewing median.
0/5 housekeeping controls do.** The depth/quality artefact alternative is excluded by the housekeeping
set; the lineage-marker controls (*NKX2-2*, *PAX7*, and even *CD99*) separating too shows this is **real
biology, not a bug** — the two driver branches run profoundly different transcriptional programs and
DepMap's "round-cell" grouping is **histological, not transcriptional**.

**Consequence, and it is a framework rule rather than a result about one gene: every
"round-cell-specific" expression claim this lane has made from the 27-line DepMap set is an
EWING-specific claim until it is split by driver branch.** Recorded as **ADR-0029**.

---

## What I could not establish

- **No metabolite was measured anywhere.** No ATP, AMP, adenosine, NAD⁺, ADPR or cGAMP. Transcript,
  gene effect and drug response only — the standing limitation of nights 7, 8 and 9 alike.
- **Transcript is not surface protein and not enzyme activity.** An ectoenzyme's function depends on
  surface localisation and local substrate, neither observable here. This bites hardest on *ENPP3*,
  where the 29.64% figure is the whole case for tumour-restriction.
- **Whether the STING reassignment is correct.** Machinery presence and a modest IFN output are
  necessary, not sufficient; nothing here showed cGAMP is produced, that ENPP1 hydrolyses it in this
  tissue, or that inhibiting ENPP1 would raise STING signalling in these cells.
- **Anything about the D1 branch from tissue.** All 7 tumours are Ewing/EWSR1::ETS — **P1, and this case
  has NO P0 anchor.** The D1 statements rest on **3 cell lines**.
- **Whether ADORA2A is genuinely absent.** 21–97 tumour T cells per patient is below the resolution the
  question needs; a 5% difference is 1–5 cells.
- **Dissociation bias** (`GSE200529`) is published for sarcoma single-cell data and every compartment
  fraction here inherits it. The CAF and endothelial compartments (141 and 68 cells) carry §4's verdict.
- **The CD44-high persister bias** (PMID 42925917) applies to every DepMap-derived number above.

## Red-team pass (ADR-0017)

- **Disconfirm:** the strongest case *against* the STING reassignment is that *CGAS* itself is only
  8.38% and *TBK1* 7.08% — both below the 10% bar — so the pathway's sensor and kinase are near the
  floor while only the adaptor and the IRF are high. **A STING pathway with a low sensor is a pathway
  that may not be firing.** Stated rather than smoothed; it is why no confidence above 0.50 is offered.
- **Alternative:** *ENPP3*'s complete separation could reflect the Ewing lineage program rather than
  anything druggable — *NKX2-2* and *PAX7* separate identically, and those are definitional. **A target
  that tracks the fusion's lineage program is fusion-contingent by construction.**
- **Flip-test:** had *ENPP1* shown 104/104 separation and *ENPP3* a coin flip, I would have reported
  the lead confirmed. The asymmetry is the point of running the comparator cohort.
- **Steer-audit:** night 8 named one move ("is *ENPP1* a dependency?"). Running only that move would
  have produced an uninformative one-directional answer and nothing else. The three questions night 8
  did **not** ask are where all of tonight's content came from.
