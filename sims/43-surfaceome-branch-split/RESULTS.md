# Sim 43 — The surfaceome branch split

**Date:** 2026-12-27 · **Era B** · **Branch:** `AmmarArnt/vector-comparison` · **Status:** RUN, adequacy gate PASSED
**Executes:** `L-V4-SURFACEOME-SPLIT`, the design night 15 pre-registered and left `NOT RUN`
**Written for:** `simulation-output/vector-comparison.md` (the cross-vector comparison), not a nightly lane

> **Not a treatment recommendation, not a testing recommendation, not a diagnosis, and not about any
> individual** (`SCOPE.md`). Research simulation and hypothesis generation only. Nothing here says
> anybody should receive, seek, or avoid any antibody, cell product, or trial.

---

## 0. The one-paragraph answer

For the first time in sixteen nights, a branch split came back **in favour of a V4 premise rather than
against it.** The activating-ligand panel that **CLIN-1** (missing-self / activating-ligand NK
engagement) rests on is **present on the CIC-DUX4 branch — 0 of 7 genes branch-absent, and 4 of the 7
higher on the CIC branch than the Ewing median.** `K-43-C1` did not fire, and it did not fire by a wide
margin. Separately, **`CD276`/B7-H3 is branch-ENRICHED with complete separation** — all three CIC-DUX4
lines sit above the Ewing **maximum**. Against that, three Ewing-derived surface targets are
**branch-absent and specificity-clean**: **`STEAP1` (Δ −7.38)**, **`IL1RAP` (Δ −5.17)** and **`ENPP1`
(Δ −2.93)**, which removes the STEAP1-CAR and IL1RAP-ADC routes from the CIC-DUX4 branch. The GD2 route
was **not** killed on the branch but was **damaged generically**: `ST8SIA1`, the rate-limiting GD3
synthase, is at the assay floor in all three CIC lines — but the pre-registered specificity criterion
`K-43-E1` **FIRED** on it (18 of 24 Ewing lines are *also* below the expressed bar, and the Ewing median
0.3276 is itself below it), so this is **round-cell sarcoma generally, not a branch difference**, and it
is the `CDK6` correction repeating. Everything here is **transcript in cell lines**, not surface protein.

---

## 1. What was run, and what it can and cannot support

| | |
|---|---|
| **Data** | DepMap 24Q4 Public — `Model.csv` (labels) + `OmicsExpressionProteinCodingGenesTPMLogp1.csv` (expression). Downloaded fresh into this sim's own `data/`; **the `nightly-research` worktree was deliberately not read.** |
| **Assay (ADR-0031)** | the **24Q4 protein-coding expression matrix**, `log2(TPM+1)`. **No CRISPR value was read and no expression↔CRISPR join was made**, so `n_both` is undefined rather than omitted. |
| **Cohort** | **24** lines DepMap 24Q4 `Model.csv` labels `Ewing Sarcoma` in `OncotreeSubtype` **with a row in the expression matrix** (51 are labelled; 24 have expression) vs **3** labelled `CIC-DUX4 Sarcoma`, all 3 with expression. |
| **Estimator (ADR-0030)** | `median` over lines within a branch, both branches. Contrast = **arithmetic difference of medians on native `log2(TPM+1)`**. **No pseudocount, no fold change** — the matrix is already log-transformed. Panel statistic = `median` of the per-gene CIC medians. |
| **Thresholds** | EXPRESSED bar `log2(TPM+1) ≥ 1.0`; detection floor `≤ 0.1`; branch-absence = all 3 CIC lines below the Ewing median **and** CIC median below the expressed bar; specificity = **≤ 11 of 24** Ewing lines may also be below the expressed bar. All carried unchanged from Sims 40/41. |
| **Declared before the run** | every item above, plus all six kill criteria, in the script docstring, committed before execution. |

**What it cannot support, stated here and not at the end:**

1. **It is transcript, not surface protein, and never surface density.** No flow cytometry, no IHC, no
   immunopeptidome. `protocol-v5` §9 item 5 already says every MHC-I claim in this repository is
   transcript or chromatin; the same is now true of every surface-target claim.
2. **GD2 is a glycolipid, not a gene.** There is no `GD2` row in any expression matrix. This run reads
   its **synthases** — a two-step proxy (transcript → enzyme → glycolipid → surface density). A negative
   is evidence the branch cannot *build* the antigen; **a positive is not evidence the antigen is on the
   surface.** The asymmetry is carried in every verdict below.
3. **It cannot test dependency or drug sensitivity.** `L-D1-CRISPR-N0` (0.99, two resources):
   **zero** CIC-DUX4 lines in the 24Q4 CRISPR matrix.
4. **The CD44-high persister caveat applies in full** (PMID 42925917). Established round-cell lines are
   **CD99-high** — the proliferative, repair-competent, doxorubicin-sensitive **bulk**. They are
   systematically biased *away* from the CD44-high slow-cycling compartment that `CASE-BASELINE.md` §4
   names as the relapse-seeding reservoir. **Every number here describes the compartment chemotherapy
   already clears twice, not the one that seeds relapse.** `CD99` itself: Ewing median 10.0788, CIC
   8.3320 / 9.8622 / 8.0180 — high in both branches, confirming these are bulk-phenotype lines.
5. **n = 3 is a direction.** No p-value is computed or quoted anywhere in this run. At 24-vs-3 the
   attainable one-sided floor is p ≈ 3.4 × 10⁻⁴, which means *complete separation*, not a probability.

---

## 2. ⚠ The branch is three LINES but TWO PATIENTS — new, and it tightens every "3/3" in this lane

ADR-0032 requires each member of an `n ≤ 5` branch to be cross-checked against a second resource by
RRID. Doing that live this session returned the expected label conflict **and one thing nobody has
recorded before**: the three lines come from **two patients, not three.**

| DepMap `ModelID` | `StrippedCellLineName` | RRID | DepMap `OncotreeSubtype` | **Cellosaurus `DI`, read live 2026-12-27** | Agree? | DepMap `PatientID` | Sex / age |
|---|---|---|---|---|---|---|---|
| `ACH-000772` | `TE441T` | `CVCL_1754` | `CIC-DUX4 Sarcoma` | **`NCIt; C3359; Rhabdomyosarcoma`** + `ORDO; Orphanet_780; Rhabdomyosarcoma` | **NO — CONFLICT** | `PT-nDp3Xt` | Female 14Y |
| `ACH-002795` | `NCCCDS1X1C1` | `CVCL_YL54` | `CIC-DUX4 Sarcoma` | `NCIt; C165663; CIC-DUX4 sarcoma` | **yes** | `PT-5JIQX7` | Female 29Y |
| `ACH-002796` | `NCCCDS1X3C1` | `CVCL_YL55` | `CIC-DUX4 Sarcoma` | `NCIt; C165663; CIC-DUX4 sarcoma` | **yes** | `PT-5JIQX7` | Female 29Y |

**`ACH-002795` and `ACH-002796` share `PatientID` `PT-5JIQX7`** and Cellosaurus independently gives both
the same sex and age (Female, 29Y). They are two culture lines off the **X1 and X3 xenograft passages of
one case.** So:

> **Every "3/3 CIC-DUX4 lines" statement in this lane — in this sim and in Sims 29, 32, 34, 36, 40 and
> 41 — is biologically "2/2 PATIENTS", with one patient contributing two of the three lines.** The
> effective independent n on the CIC-DUX4 branch is **2**, not 3.

This is **not** a reason to discard anything, and existing artifacts are **not** retrofitted. It is a
sharpening of what the number means, in the same spirit as ADR-0029 ("n = 3 is a direction") and
ADR-0031 ("name the assay"). It is recorded here as a **candidate ADR-0033** rather than asserted as a
standing rule, because adding a standing rule is not this run's authority.

**On the label conflict:** this run **reproduced it live and independently** — Cellosaurus still calls
`CVCL_1754` Rhabdomyosarcoma under two separate terminologies. Night 16 discharged it in DepMap's favour
via a pre-registered criterion (DepMap's own filtered fusion table carries `ACH-000772` → `CIC--DUX4`,
9 junction reads / 20 spanning fragments), and **"discharged" remains weaker than "resolved"** because
that check sits inside the disputed resource. What *is* new and mildly reassuring: **the two lines the
two resources AGREE on are the two that come from the same, non-contested patient** — so the agreed-label
patient contributes the majority of the branch, and no verdict below depends on `TE441T` alone. Each
verdict states explicitly whether it survives dropping `TE441T`.

⚠ **And the standing by-product still binds** (night 16): the same DepMap fusion table has **no CIC call
for `ACH-002795`**, which PMID 31898195 founds as patient-derived CIC-DUX4. A filtered short-read fusion
table demonstrably misses a real CIC::DUX4 junction inside this very branch (PMID 24950227). **Read a
positive fusion call as support and an absent one as very nearly nothing**, and never run that criterion
in reverse against a line's label.

---

## 3. Adequacy gate — `K-43-A0` **PASSED**

| Check | Result |
|---|---|
| exactly 24 Ewing lines with expression | **PASS** (51 labelled → 24 with expression) |
| exactly 3 CIC-DUX4 lines with expression | **PASS** (3 labelled → 3) |
| the three are `TE441T` / `NCCCDS1X1C1` / `NCCCDS1X3C1` | **PASS** |
| every **decision-critical** gene present in the matrix | **PASS** (35/35 panel genes resolved, so the narrowing never bound) |
| lineage control `ETV4` Δ > 0 (Sims 40/41) | **PASS** — Δ **+9.2095** |
| lineage control `NKX2-2` Δ < 0 (Sims 40/41) | **PASS** — Δ **−5.1811** |

The lineage controls do not merely pass, they reproduce the known branch biology at large magnitude:
`ETV4` is 0.1375 in the Ewing median and **9.1352–10.1365 in all three CIC lines**; `NKX2-2` is 5.1811
in the Ewing median and **0.0000–0.1243** in the CIC lines. The matrix is reading the right branches.

`K-43-D1` **housekeeping control: 0 of 5 fired** (`ACTB`, `GAPDH`, `TBP`, `RPL13A`, `PPIA` all expressed
in both branches, |Δ| ≤ 0.75). So no branch verdict below is read depth or normalisation.

---

## 4. `K-43-C1` — the activating-ligand gate: **DOES NOT FIRE.** The CLIN-1 premise survives.

This is the load-bearing result. CLIN-1's corrected premise (PMIDs 18657862 and 21191066 — NK killing of
round-cell lines is driven by **NKG2D + DNAM-1 ligand density** and merely *threshold-gated* by class I)
has never been checked on the CIC-DUX4 branch. It now has been.

| Gene | Receptor | Ewing median | Ewing min–max | **CIC values, individually (ADR-0029)** | CIC median | **Δ** | CIC < Ewing median | Branch-absent? |
|---|---|---|---|---|---|---|---|---|
| `ULBP1` | NKG2D | 2.4390 | 0.1375–3.7104 | **0.2141 / 1.4751 / 1.3161** | 1.3161 | **−1.1228** | 3/3 | no (expressed) |
| `ULBP2` | NKG2D | 1.5969 | 0.0000–2.7592 | **3.3320 / 2.0976 / 2.6369** | 2.6369 | **+1.0400** | 0/3 | no |
| `ULBP3` | NKG2D | 1.1470 | 0.0000–2.1473 | **3.1094 / 2.6485 / 3.2750** | 3.1094 | **+1.9624** | 0/3 | no |
| `MICA` | NKG2D | 4.7857 | 2.2660–5.8887 | **5.2585 / 4.6112 / 4.1334** | 4.6112 | −0.1746 | 2/3 | no |
| `MICB` | NKG2D | 3.4092 | 0.0566–5.1326 | **6.0132 / 4.5765 / 4.7148** | 4.7148 | **+1.3056** | 0/3 | no |
| `PVR` / CD155 | DNAM-1 (+ TIGIT) | 4.0036 | 3.0268–5.2380 | **3.4515 / 3.1811 / 3.0704** | 3.1811 | −0.8225 | 3/3 | no (expressed) |
| `NECTIN2` / CD112 | DNAM-1 (+ TIGIT) | 4.7906 | 3.5838–6.2083 | **6.8489 / 6.2428 / 6.0961** | 6.2428 | **+1.4522** | 0/3 | no |

- **Panel statistic (median of the seven per-gene CIC medians) = 3.1811**, against an expressed bar of
  1.0 — more than two log2 units clear.
- **0 of 7 genes meet the branch-absence bar.** The criterion required ≥ 5 of 7 *and* a panel statistic
  below the bar. Neither half came close.
- **4 of 7 are higher on the CIC branch** (`ULBP2` +1.04, `ULBP3` +1.96, `MICB` +1.31, `NECTIN2` +1.45),
  and `ULBP3` is **above the Ewing maximum in all three CIC lines** (2.6485–3.2750 vs Ewing max 2.1473).
- **Survives dropping the contested line?** **Yes.** Excluding `TE441T`, the remaining two lines
  (`NCCCDS1X1C1`, `NCCCDS1X3C1` — the patient both resources agree on) are above the expressed bar for
  **7 of 7** genes. No part of this verdict depends on the contested label.

**Verdict.** `Preclinical-Cell`, Directness **P1→branch-checked**, fusion-agnostic. The transcript
substrate CLIN-1 needs is **present on both branches**, which is the first branch-split result in this
lane to come back positive for a lane-claimed premise. **It does not show NK cells kill these cells**, and
it does not measure ligand *density* on the surface, which is the quantity PMID 18657862 actually
correlated with lysis. It removes one specific way CLIN-1 could have been dead on arrival, on roughly
half the driver posterior where it had never been checked.

### Class-I context (`K-43-F1`) — **reported, NOT a lead, NO criterion fires**

Pre-registered as context precisely so it cannot later be quoted as a third night on `L-D1-MHCI` (0.90,
CORROBORATED, nights 5 and 10). It is the same resource family and is **not independent** of it.

| Gene | Ewing median | **CIC values, individually** | Δ | CIC < Ewing median |
|---|---|---|---|---|
| `HLA-A` | 7.8100 | **2.7613 / 2.9279 / 2.1440** | **−5.0487** | 3/3 |
| `HLA-B` | 4.5463 | **3.3190 / 2.0670 / 2.7824** | −1.7639 | 3/3 |
| `HLA-C` | 4.8159 | **2.5033 / 0.2016 / 0.2987** | **−4.5173** | 3/3 — **branch-absent, specificity-clean (0/24)** |
| `B2M` | 10.6007 | **8.3930 / 8.5781 / 9.8791** | −2.0227 | 3/3 |
| **`HLA-E`** | 4.9794 | **6.0659 / 6.1125 / 6.4033** | **+1.1331** | **0/3** |
| `TAP1` | 3.4502 | **2.5084 / 0.9782 / 3.1010** | −0.9418 | 3/3 |
| `NLRC5` | 0.8196 | **1.4594 / 0.4330 / 1.2928** | +0.4732 | 1/3 |

Classical class I down across the board while **`HLA-E` is the one member that goes UP** is, as a
transcript pattern, the textbook **missing-self-with-an-NKG2A-brake** configuration: the activating
ligands are there, the classical inhibitory ligands are reduced, and the non-classical inhibitory ligand
that signals through NKG2A/CD94 is raised. **Stated as a pattern worth a hypothesis, not as a result** —
it is one arm of one run, it is transcript, `L-D1-MHCI` already covers the classical half, and this adds
no night to it. It does bear on **CLIN-8** (NKG2A blockade, e.g. monalizumab), which `v4-summary-v6`
ranks low partly because the anti-TIGIT phase 3s failed — and note `PVR` and `NECTIN2`, the TIGIT
ligands, are **both expressed on both branches** here, so the TIGIT-axis failure is not explained by
ligand absence in this tumour class.

---

## 5. `K-43-B1` — the GD2 gate: **DOES NOT FIRE**, but the route is damaged for a *different* reason

| Gene | Role | Ewing median | Ewing min–max | **CIC values, individually** | CIC median | Δ | Branch-absent? |
|---|---|---|---|---|---|---|---|
| **`ST8SIA1`** (GD3 synthase) | **rate-limiting for GD2** | **0.3276** | 0.0000–2.3477 | **0.0286 / 0.0000 / 0.0144** | 0.0144 | −0.3132 | **YES** |
| `B4GALNT1` (GM2/GD2 synthase) | the committed step | 3.6443 | 1.1243–5.3561 | **4.9672 / 1.8237 / 2.5336** | 2.5336 | −1.1107 | **no** (expressed, 2/3 below median) |
| `B3GALT4` (GD1b synthase) | **consumes** GD2 | 0.6276 | 0.0566–2.8758 | **0.9928 / 0.8718 / 1.2449** | 0.9928 | +0.3652 | no |
| `ST3GAL5` (GM3 synthase) | substrate supply | 3.7519 | 1.8875–4.6949 | **2.9336 / 2.3561 / 3.2311** | 2.9336 | −0.8183 | no (expressed) |

The gate required **both** synthases branch-absent. `B4GALNT1` is comfortably expressed on the CIC
branch, so **`K-43-B1` does not fire** and the pre-registered criterion is reported exactly as declared.

**But the interesting number is `ST8SIA1`, and the specificity criterion is what makes it readable.**
`ST8SIA1` is at or near the assay floor in all three CIC lines (0.0000–0.0286) — which, taken alone,
looks like a clean branch kill of the rate-limiting step. **`K-43-E1` FIRED on it:**

> `ST8SIA1` — **18 of 24** Ewing lines are *also* below the expressed bar, and the **Ewing median
> (0.3276) is itself below the expressed bar.** So `ST8SIA1` is low across **round-cell sarcoma
> generally** in this matrix, **NOT a CIC-DUX4 branch difference.**

This is precisely the `CDK6` correction of night 16 repeating in a different panel, and it is the reason
the absolute-threshold specificity criterion was pre-registered rather than a max/min one. Written
correctly: **GD2-synthesis transcript is low in established round-cell sarcoma lines on both branches**,
with the rate-limiting enzyme below the expressed bar in the Ewing median too.

**How much weight can that carry? Less than it looks, and in a specific direction.** GD2 is a glycolipid
measured by IHC/flow in tissue, and the published case for GD2 in Ewing rests on **protein-level
positivity in tumours**, not on synthase transcript in lines. Three things cut against over-reading this:
(1) the **two-step proxy** — transcript → enzyme → glycolipid → surface density, with GD2 turnover and
the `B3GALT4` consuming step not captured by any transcript ratio; (2) the **CD44/CD99 line bias** (PMID
42925917) — these are bulk-phenotype lines and glycolipid programmes are differentiation-state
dependent; (3) `B4GALNT1`, the *committed* GD2 step, is **expressed on both branches**, so the pathway
is not transcriptionally shut.

**Verdict.** `Mechanistic`, and it is a **generic caution on CLIN-3 / `L-V4-GDT-GD2` across round-cell
sarcoma lines, not a CIC-branch kill.** The pre-registered branch criterion **did not fire** and is
reported as not firing. The honest consequence for the comparison: **GD2-directed routes cannot be
ranked on cell-line transcript either way, and the gating measurement is GD2 IHC or flow on tissue** —
which is not an in-silico experiment and is not runnable on public data.

---

## 6. The surface-target panel — three routes removed from the branch, one added

| Gene | Named route | Ewing median | Ewing min–max | **CIC values, individually** | Δ | Branch call | `K-43-E1` specificity |
|---|---|---|---|---|---|---|---|
| **`CD276`** / B7-H3 | ADC + CAR-T/NK | 4.7832 | 3.7856–**5.6628** | **7.8779 / 6.2730 / 7.3598** | **+2.5767** | **ENRICHED — all 3 above the Ewing MAXIMUM** | n/a (not absent) |
| **`STEAP1`** | Ewing CAR-T | **7.4933** | 4.3561–8.8161 | **0.4330 / 0.1110 / 0.0841** | **−7.3823** | **BRANCH-ABSENT** | **clean — 0/24** |
| **`IL1RAP`** | ADC / CAR, **fusion-induced in Ewing** | 5.6509 | 1.6960–7.4151 | **0.4854 / 1.4330 / 0.2510** | **−5.1654** | **BRANCH-ABSENT** | **clean — 0/24** |
| **`ENPP1`** | immune/purinergic | 3.2045 | 0.0566–5.6011 | **0.2750 / 0.9030 / 0.0704** | **−2.9295** | **BRANCH-ABSENT** | **clean — 1/24** |
| `L1CAM` | CAR-T | 2.2614 | 0.1890–5.7325 | **5.1510 / 4.3262 / 5.6868** | **+2.8895** | enriched (0/3 below median) | n/a |
| `EPHA2` | CAR-NK | 3.1863 | 0.7137–5.7887 | **6.5679 / 4.2288 / 3.2311** | +1.0425 | enriched (0/3 below) | n/a |
| `PRAME` | **TCR-T — HLA-restricted** | 5.5519 | 0.0566–8.4122 | **3.0618 / 7.0178 / 6.4484** | +0.8965 | heterogeneous (1/3 below) | n/a |
| `MCAM` | CAR-NK | 3.7614 | 1.6554–5.5211 | **6.7104 / 2.7570 / 1.7004** | −1.0044 | heterogeneous (2/3 below) | n/a |

**`STEAP1` is the single largest clean branch difference this lane has produced.** Ewing median 7.4933
with **0 of 24** Ewing lines below the expressed bar — it is uniformly, strongly expressed across the
Ewing branch — against **0.4330 / 0.1110 / 0.0841** in the CIC lines, two of them at the detection floor.
Δ = −7.38. **Survives dropping `TE441T`: yes** (0.1110 and 0.0841 are the two agreed-label lines; it is
`TE441T` at 0.4330 that is the *highest* of the three). **Consequence: the STEAP1 CAR-T route is an
Ewing-branch route and is unsupported on the CIC-DUX4 branch.**

**`IL1RAP` is the control that validates the whole exercise.** `IL1RAP` is reported as **induced by
EWSR1::FLI1**. A tumour branch without EWSR1::FLI1 *should* lack it, and it does — Δ −5.17, 0/24 Ewing
lines below the bar, all three CIC lines at or near the floor. This is the branch split returning the
answer the biology predicts, which is some evidence the method is reading real signal rather than batch.

**`ENPP1` independently reproduces night 9**, now with specificity cleared (1/24) and the three values
listed individually, as ADR-0029 requires.

**`CD276` / B7-H3 is the new positive, and it is the strongest one.** All three CIC lines (7.8779 /
6.2730 / 7.3598) sit **above the Ewing maximum (5.6628)** — complete separation in the direction of
*presence*, the same pattern `CCNE1`/`CCND2` showed in Sim 41 but pointing at a druggable surface
antigen rather than a resistance marker. **Survives dropping `TE441T`: yes** — 6.2730 and 7.3598 both
exceed the Ewing maximum on their own. B7-H3 is modality-rich (ADCs and CAR constructs both exist), it
is **MHC-independent**, and it is **fusion-agnostic** — so it needs neither the unresolved driver nor the
downgraded MHC-I bridge.

⚠ **`PRAME` must not be read as a route here.** It is a **TCR-T** target, which means it is presented
**as peptide on HLA class I** — so it inherits the entire class-I problem (`L-D1-MHCI` 0.90; `HLA-A`
Δ −5.05, `HLA-C` branch-absent above). A high `PRAME` transcript with reduced class I is the **worst**
combination for a TCR-T route, not a good one. And its CIC values are heterogeneous (3.0618 / 7.0178 /
6.4484) — the low value is `TE441T`, so this is the one row where the contested line matters.

---

## 7. What this changes, and what it explicitly does not

**Changes:**

1. **CLIN-1 (activating-ligand NK) gets its first branch check and passes it.** The ranking of V4's
   bridge-independent routes can now rest on something branch-checked rather than on an Ewing-proxy
   premise. This is the finding that matters most for `vector-comparison.md`.
2. **A new branch-enriched, MHC-independent, fusion-agnostic surface target exists: `CD276`/B7-H3**,
   with complete separation above the Ewing maximum and surviving removal of the contested line.
3. **Three Ewing-derived target routes are removed from the CIC-DUX4 branch** (`STEAP1`, `IL1RAP`,
   `ENPP1`) — so any catalog text calling them fusion-agnostic needs the ADR-0029 treatment.
4. **The `HLA-E`-up / classical-class-I-down pattern** is now on the record as a context observation,
   relevant to CLIN-8.
5. **The CIC-DUX4 branch is 2 patients, not 3 lines** — a provenance sharpening that applies
   retroactively to the *meaning* of every "3/3" in this lane, without retrofitting any artifact.

**Does not change:**

- **Nothing here is protein, surface density, dependency, or sensitivity.** Not one of these targets has
  been shown to be *killable* on this branch. `L-D1-CRISPR-N0` still blocks that for every gene named.
- **`L-D1-MHCI` stays at 0.90 on two nights.** §4's class-I arm was pre-registered as context and adds
  no night.
- **K1 has not moved.** Immune-infiltrate data on the index phenotype still does not exist — fourteen
  consecutive nights. Ligand transcript in a cell line is not an infiltrate and is not engagement.
- **The persister reservoir is untouched.** Every line here is CD99-high bulk. `CASE-BASELINE.md` §4's
  strategic point stands: chemotherapy solved the bulk twice; the unsolved problem is the reservoir, and
  this run says nothing about it.
- **No lead reaches `OWNER-READY`.** Everything here is **one night**. The promotion ladder requires
  ≥ 3 independent nights, and independence is by data/method/assumption/direction — a second DepMap read
  would not be a second night.

---

## 8. Kill criteria — outcomes exactly as pre-registered

| Criterion | Pre-registered trigger | **Outcome** |
|---|---|---|
| `K-43-A0` | adequacy: 24 + 3, named lines, lineage direction, decision-critical genes present | **PASSED** — run is evaluable |
| `K-43-D1` | any of 5 housekeeping genes branch-absent | **DID NOT FIRE** — 0/5 |
| `K-43-B1` | **both** `ST8SIA1` **and** `B4GALNT1` branch-absent → GD2 route dead on branch | **DID NOT FIRE** — `B4GALNT1` expressed |
| `K-43-C1` | ligand panel branch-absent (panel < bar **and** ≥ 5/7 absent) → CLIN-1 premise fails on branch | **DID NOT FIRE** — panel 3.1811, **0/7** absent |
| `K-43-E1` | a branch-absent gene with ≥ 12/24 Ewing lines also below the bar → round-cell-general, not branch | **FIRED on `ST8SIA1`** (18/24). Did **not** fire on `STEAP1` (0/24), `IL1RAP` (0/24), `ENPP1` (1/24), `HLA-C` (0/24) |
| `K-43-F1` | *none — context arm, declared non-firing in advance* | reported; **no lead, no night, no confidence** |

**The bar was not lowered anywhere, and no criterion was re-cut after seeing the data.** `K-43-E1`
firing on `ST8SIA1` is the criterion doing its job: it converted what would have been a false branch
claim into a correctly-scoped round-cell-general observation.

---

## 9. What I could not establish

1. **Whether any of these targets is on the cell surface as protein** — transcript only, for all 35 genes.
2. **Whether GD2 is present on CIC-DUX4 tumours.** The synthase proxy is two steps removed, `K-43-E1`
   fired on the rate-limiting enzyme, and the committed enzyme is expressed. **Unresolved in both
   directions.** The gating measurement is IHC/flow on tissue and is **not runnable in silico**.
3. **Whether NK cells actually lyse CIC-DUX4 cells.** Ligand transcript is present; lysis is not shown.
   No CIC-DUX4 NK cytotoxicity assay exists in any source read here.
4. **Whether any target is a dependency or a drug-sensitivity node** — `n = 0` CIC-DUX4 CRISPR lines.
5. **Anything about the persister reservoir** — CD99-high bulk lines only.
6. **Whether the `HLA-E`-up pattern holds at protein level or in tissue** — one transcript arm, context only.
7. **Whether `TE441T` is a CIC-DUX4 sarcoma.** Reproduced the Cellosaurus conflict live; night 16's
   discharge stands and is still weaker than a resolution. Each verdict above states its dependence.
8. **Whether two lines from one patient behave as one or two observations.** Flagged; not modelled.

---

## 10. Files

| File | Contents |
|---|---|
| `run_sim43.py` | the script, with every free choice and all six criteria declared in the docstring **before** the computation |
| `run_log.txt` | full console output including both input sha256 values |
| `sim43_per_gene.csv` | per-gene table, all 35 genes, with the three CIC values in the `cic_values` column |
| `sim43_verdict.json` | machine-readable criterion outcomes |
| `MANIFEST.md` | sources, accessions, access date, sha256, ADR-0031 assay-coverage table, ADR-0032 per-line resource cross-check |
| `entities.txt` / `grounding.tsv` | OpenMed NER grounding (§5) |

**Reproduce:** `.venv/bin/python sims/43-surfaceome-branch-split/run_sim43.py` after fetching the two
inputs named in `MANIFEST.md`.
