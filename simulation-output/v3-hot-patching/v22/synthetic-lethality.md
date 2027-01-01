# V3 Synthetic-Lethality Specialist — is the arrest confound on the night-20 *WEE1* result SEPARABLE? Night 22 (2027-01-01)

**Summary.** One question, asked of public data: can the **arrest-vs-direct-regulation confound** (night 20 `WEE1` ↔ `K-54-D1` ↔ PMID 43253589) be separated, even in principle, and is there an **equal-magnitude arrest imposed by an UNRELATED route** anywhere in public data? Extends Sim 52 §5d (night 20) for a small round-cell sarcoma, CIC-like / Ewing-like, **no confirmed fusion** (`CASE-BASELINE.md`, Era B). Computation: `sims/61-arrest-confound-separability/` (**number provisional — the lead assigns it**; scripts `sim61_arrest.py`, `61b`, `61c`, `61d`). **Deliberately excludes:** `GSE218036` and PMID 43253589's dataset (the V2 lane's item — never opened, and I reason about the *confound*, not their data); Sim 58 (`TE441T` with/without pass — not run, not duplicated); any CRISPR number (none appears; ADR-0031); BETi/PRC2/ASO/PROTAC/differentiation; and anything shaped like a dose, a sequence, a timing or an assessment of anyone's regimen (`SCOPE.md`). Research simulation / hypothesis generation only — **not medical advice, not a testing or treatment recommendation.**

**Confidence: medium on the data facts (every number below reproduced from a script with its free choices declared before the first file was opened); low on any transfer to the index phenotype.** The only arms that actually arrest cells are in **Ewing** and **liposarcoma** lines; the only arrest arm inside the **CIC branch** did not arrest (§3). No arm in any dataset I read contains an alkylator.

**Driver state.** D1 0.311 ≈ D4 0.306, overlapping 90% CIs — not leading either way. Every entry is tagged `fusion-confirmed only` or `fusion-agnostic`, and "fusion-agnostic" is *checked*.

---

## 0. The answer, first

| Question | Answer | Confidence |
|---|---|---|
| **(a) Does an unrelated-route arrest arm exist in public data?** | **YES — in other tumour types, NOT in the CIC branch.** Three Ewing lines (A673, EW8, TC32; ribociclib vs DMSO; `GSE279738`, source abstract PMID 42314514 states *"ribociclib primarily induced a G0/G1 arrest"*) and one liposarcoma line (LS8817; palbociclib days 3–28; `GSE295260`, PMID 42425764). **Four independent lines, four patients.** All clear the declared adequacy gate (their E2F-module fall is −0.80 … −1.65 log2 against a bar of −0.37). | arms exist: **0.95** |
| | **No adequate arrest arm exists inside the CIC branch** in anything I searched: the only CIC-branch arm (`GSE291596`, CDK2i tagtociclib, CIC01/CIC02) moved the same module by **+0.019 / +0.095** — it **did not arrest**, corroborating `K-54-D1` on a *different* module (§3), and CDK2 is a **related** route to the WEE1 axis in any case. | none in CIC branch: **0.85** (GEO text search, top-20 per query; LINCS and Perturb-seq not opened) |
| **(b) Is the confound separable in principle?** | **Yes, under three stated assumptions, and partly with data this project can reach.** **The SIGN is separable now; the MAGNITUDE of the arrest-independent component is NOT.** | sign: **0.85** · magnitude: **0.10** |
| **(c) What did the arrest arms do to *WEE1*?** | ⭐ **They pushed it DOWN, in 7 of 7 eligible arms (−1.20 … −3.19 log2), the opposite of the fusion arm (UP in 5 of 5: +0.76 … +1.04).** An RB/E2F-type arrest therefore predicts a *fall*; it cannot be what produced the *rise*. | P(the WEE1 rise is carried by an RB/E2F-type arrest) **≤ 0.10**; P(carried by *any* arrest, incl. unexamined G2/S/M types) **≤ 0.25** |
| **(d) Declared verdict on the subtraction** | **`K-61-W1` = `INDETERMINATE`.** The pre-declared negative-control gate **failed on *ETV4*** (the arrest arms "explain" 57 % of the canonical fusion read-out's fall, bar 25 %). **Not re-cut (ADR-0034).** | — |

⚠ **Two things this does NOT show.** (i) It does **not** show the fusion *directly represses* *WEE1* — §5 gives the evidence against that reading (p300 degrader, one route, did not replicate the rise). (ii) It does **not** fix the *size* of any direct effect: per-arm slopes differ **3×** (0.72 … 2.15 per unit module fall), so the arrest component is identified only as "negative", not to a number.

---

## 1. What a separation needs — stated before the results

The confound is a **mediator**, not a nuisance: fusion loss → CCNE1/E2F fall → cells leave cycle → hundreds of E2F-coupled transcripts move. *WEE1 itself is a member of Hallmark E2F_TARGETS*, so "adjust for E2F" (the PMID 43253589 move) removes the very signal under test and is a **controlled-direct-effect** estimate resting on assumptions it cannot check. Subtracting an **independently measured** arrest component is the cleaner estimator, and needs:

| Assumption | What it says | Testable with public data? | Status tonight |
|---|---|---|---|
| **A1 additivity** | arrest and the direct fusion effect add; no interaction | only with a **fusion-loss × arrest combination arm in the same cells** | **UNTESTED — no such arm exists in any dataset I read** |
| **A2 route & background invariance** | an arrest by route R in cell background B moves *WEE1* as it would in the CIC cells | partly: across routes/backgrounds already public | **PARTLY SUPPORTED on sign (7/7, 4 independent lines, 2 tumour types, 2 drugs); FAILS on magnitude (3× spread)** |
| **A3 matched depth on an independent readout** | "equal magnitude" is measured on a readout that excludes the genes under test | yes — done here | module = Hallmark E2F_TARGETS **minus** 14 excluded genes (`WEE1 PKMYT1 CDK1 CDK2 CCNE1 CCNE2 CDC25A/B/C CHEK1 ATR CDKN1A POLE POLE2`); 187 genes pass |

**Design (declared before any data were read).** Estimators: `log2(TPM+1)` (RSEM; `GSE279738`), `log2(CPM+1)` (raw counts; `GSE248116`, MCF7), `log2(normalised count+1)` (LS8817), array `log2` with imported floor 2.1546 (IB120) — **the +1 is part of the statistic**; deltas are additive. Detection floor ≥ 1 linear unit (convention, not calibrated); ≥ 50 module genes. **Gates in this order, a failed bar not re-cut:** G0a (fusion arm is itself an arrest: module Δ < 0 in ≥ 4/5) → G0b (arm adequate iff module Δ ≤ 0.5 × the *weakest* fusion fall) → G1 (sign agreement ≥ 75 %, ≥ 3 arms) → negative-control gate (fusion read-outs *ETV4/ETV5/SPRY4/DUSP6* must be left alone) → only then the verdict bars (EXPLAINED if |residual| ≤ 0.28 = Sim 52's own contrast-to-contrast range; SURVIVES if residual ≥ +0.60 = two-thirds of the observed median). **Magnitude-and-survives-confounding bars, not existence bars** — a residual "above zero" counts for nothing.

---

## 2. Results — gates, then the statistic

**G0a PASS 5/5.** The fusion-loss arm *is* an arrest by the module: −1.025, −0.928, −0.731, −0.817 (GSE248116, CDS1/CDS2, 1 replicate each) and −1.208 (IB120 array). *Fusion-arm Sim 52 values reproduced exactly:* IB120 *WEE1* +0.9143, *ETV4* −3.9652.

| Arrest arm (`n_lines`/`n_patients`) | Route | module Δ (n genes) | **WEE1** | CDKN1A (p21) | G0b |
|---|---|---|---|---|---|
| A673 ribociclib (1/1; `PT-IAac7b`) | CDK4/6i, Ewing | −1.031 (186) | **−1.942** | −0.818 | ✓ |
| EW8 ribociclib (1/1; `PT-m8xCzo`) | CDK4/6i, Ewing | −0.800 (187) | **−1.713** | +0.115 | ✓ |
| TC32 ribociclib (1/1; `PT-eQaQl0`) | CDK4/6i, Ewing | −1.487 (186) | **−3.194** | −0.596 | ✓ |
| LS8817 palbociclib d3 / d14 / d21 / d28 (1/1; **timepoints not independent**) | CDK4/6i, liposarcoma | −1.651 / −1.593 / −1.452 / −1.350 | **−1.196 / −1.491 / −1.656 / −1.569** | −0.36 / −2.01 / −2.48 / −2.30 | ✓ ×4 |
| MCF7 fulvestrant + palbociclib (1/1) | CDK4/6i + ER axis | **+0.284** | +0.578 | +0.106 | **✗ — no arrest by this instrument; excluded** |
| LS8817 **doxorubicin** d3 / d14 / d21 | **DNA damage — a RELATED route, loads the checkpoint under test** | −0.33 / −0.99 / −1.52 | −0.70 / −0.99 / −1.34 | **+2.48 / +2.46 / +2.35** | reported, **never pooled** |
| copanlisib (PI3Ki), 3 Ewing lines | not an arrest arm | +0.11 / −1.05 / −1.37 | +0.71 / −0.67 / −0.34 | — | descriptive only |

| Fusion contrast | module Δ | **WEE1** | CDKN1A (p21) | *ETV4* |
|---|---|---|---|---|
| CDS1_KDQ | −1.025 | +0.894 | **−0.056** | −2.859 |
| CDS1_KDS | −0.928 | +0.924 | +0.297 | −1.065 |
| CDS2_KDQ | −0.731 | +0.759 | +0.179 | −1.434 |
| CDS2_KDS | −0.817 | +1.038 | +0.480 | −1.397 |
| IB120 shRNA | −1.208 | +0.914 | +1.069 | −3.965 |

**Three observations, none gated, each labelled by how it was reached.**
1. **Sign (declared G1 — PASS):** 7/7 eligible arms fall; **4/4 independent lines** fall. The fusion arm rises 5/5.
2. **p21 is not the carrier.** The brief framed the *WEE1* rise as travelling with a p21 rise. In the fusion arm p21 rises by a median **+0.30** (below Sim 52's 1.00 movement bar), and in **`CDS1_KDQ` p21 FALLS (−0.056) while *WEE1* rises +0.894.** Conversely the **doxorubicin** arm (p21 **+2.4**, the p53-type arrest) *lowers* *WEE1* (−0.70 … −1.34) and the CDK4/6i arms (p21 mostly down) lower it too. **Neither a p21-high nor a p21-low arrest reproduces the fusion-arm sign.** *(Post-hoc reading of descriptive columns; n = 1 replicate per fusion contrast.)*
3. **Rank inside the module (post-hoc, not pre-declared):** *WEE1* is the **most-up** of 188 E2F-module members in the CDS contrasts (99.5–100th percentile, 4/4) and the **8th–18th percentile** in the three Ewing ribociclib arms. The contrast is in rank as well as sign.

**Declared verdict.** Eligible arms 7 (4 independent). Subtraction: observed *WEE1* +0.914, arrest-predicted −1.079, residual +2.003 — but the **negative-control gate FAILED** (*ETV4*: predicted −0.811 of observed −1.434; *ETV5*, *SPRY4*, *DUSP6* pass) ⇒ **`K-61-W1` = `INDETERMINATE`**. Read the failure correctly: *ETV4* is itself partly arrest-coupled (it falls 0.8–2.7 log2 in A673 and LS8817 arms and not in EW8/TC32), so **the canonical fusion read-out the project has leaned on is not arrest-clean either** — a finding about the instrument, not a defect to fix away.
*Post-hoc arithmetic, no verdict:* across all **35 eligible-arm × fusion-contrast pairs** the residual is **+1.29 … +3.51; 0 of 35 below +0.60**. That holds on every arm individually, including the smallest slope — **but it assumes A1 (untested) and a linear slope, and the declared verdict stands.**

---

## 3. Searches (ADR-0026) — what was looked for, in what, and the next unsearched source

| Resource | Query / object | Result | Used |
|---|---|---|---|
| **GEO DataSets** (`esearch db=gds`, 2027-01-01, retmax 20 each) | *palbociclib Ewing sarcoma RNA-seq* (0) · *CDK4/6 inhibitor Ewing sarcoma cell lines expression* (1) · *palbociclib sarcoma cell line RNA-seq* (6) · *abemaciclib OR ribociclib sarcoma RNA-seq* (1,292; top 20 read) · *adavosertib RNA-seq cell line treated* (2) · *WEE1 inhibitor palbociclib RNA-seq* (0) · *WEE1 knockdown palbociclib transcriptome* (0) · *CIC-DUX4 palbociclib OR ribociclib OR abemaciclib* (1,898; non-specific; top 20 read) · *CIC-DUX4 sarcoma RNA-seq* (7) · *Ewing sarcoma serum starvation OR hydroxyurea OR thymidine block RNA-seq* (4,445; top 20 read, none Ewing) · *Perturb-seq cell cycle arrest essential genes CRISPRi* (0) · *Ewing sarcoma adavosertib OR MK-1775 RNA-seq* (19) | **`GSE279738`** and **`GSE295260`** (the two usable arms); **`GSE291596`** (the only CIC-branch arm); `GSE165729` (p300/CBP inhibition in CIC-DUX4 cells) and `GSE220114` / `GSE302748` (WEE1i mechanistic series) **seen, not opened**. **No dataset pairs a WEE1/checkpoint perturbation with an unrelated arrest arm in the SAME cells.** | yes |
| **DepMap 24Q4** (CRISPR, expression, CN) | can a CRISPR/CN resource host an arrest arm? | **No** — gene-effect and copy-number carry no perturbation transcriptome (structural, not a null) | CN only (§6) |
| **GDSC1/GDSC2** | single-agent screens | **structurally cannot carry an arrest-arm transcriptome or a combination** (night 20) | not used |
| **LINCS L1000** (`GSE92742` directory listing read 2027-01-01; Level 2 "delta" 49,216 × 978 = 99 MB; Level 3 49 GB) | whether an Ewing/sarcoma line × CDK4/6i or WEE1i signature exists | **NOT OPENED** — `cell_info`/`sig_info` not read; whether *WEE1* is among the 978 landmark genes **not established** | — |
| **Replogle 2022 genome-scale Perturb-seq** (K562 / RPE1) | within-phase stratification by single-cell phase | **figshare page returned HTTP 202 with no body; not opened** | — |
| **`GSE218036`** | — | **V2's item; not opened** | — |

⚠ **Next unsearched source, and the one I would run first: LINCS L1000 `GSE92742` `sig_info` + `cell_info`** — the only resource that could hold a CDK4/6i **and** a WEE1i perturbagen **in the same cell line at matched time/dose**, which is A1's missing test. Criterion must be written before the read: the cell line must appear under **both** perturbagens; the arrest arm must pass a module-adequacy gate on landmark genes only. **Second:** `GSE165729` (p300/CBP inhibition in CIC-DUX4 cells) — a *second* route to losing the fusion programme, in the right branch — and the H3K27ac bigWigs in `GSE248040` at the *WEE1* locus (Sim 52 §9, already pre-registered, not run).

---

## 4. The one arrest arm inside the CIC branch did not arrest — `61b`

`GSE291596`, **tagtociclib (CDK2i) 200 nM vs DMSO, CIC01 and CIC02, 3 replicates each** (`n_lines` 2; `n_patients` not established; **which partner each line carries is not established**, Sim 54 §4.4):

| line | module Δ (n genes) | G0b bar −0.3654 | *WEE1* | p21 | *CCNE1* | *CDK1* | *MYC* |
|---|---|---|---|---|---|---|---|
| CIC01 | **+0.019** (187) | **NOT ADEQUATE** | −0.062 | +0.033 | +0.382 | +0.117 | −0.106 |
| CIC02 | **+0.095** (187) | **NOT ADEQUATE** | +0.073 | +0.279 | +0.631 | −0.082 | −0.183 |

This is `K-54-D1` re-measured with **a different instrument** (Hallmark E2F minus the tested genes, vs Sim 54's panel) and agreeing: **no arrest signature**. Two readings, both kept: (i) CDK2i at this dose/time does not remove the replicative programme in these lines, so it is **not a usable arm** for subtraction (and CDK2 sits on the CCNE1–CDK2 axis that carries the documented WEE1 dependency, so it would be a **related** route regardless); (ii) the lines are insensitive to CDK2i arrest, which would *itself* be informative about the CCNE1–CDK2 dependence (PMID 31329165) and is **not** something this sim can resolve. *Preclinical-Cell.*

---

## 5. Does the WEE1 rise replicate by a second route? Not in the one place it could — `61d`

`GSE248116` also holds a **p300 degrader** arm (CDS2, dGBP1 100 nM vs DMSO, experiments A and B, **1 replicate each, no p-value computable**; 20 % KnockOut serum replacement, a **different medium** from the siRNA arm, declared). Sim 52 excluded it from the fusion arm on purpose.

| pair | module Δ | G0b (−0.365) | **WEE1** | *ETV4* | *MYC* | *CCNE1* |
|---|---|---|---|---|---|---|
| A | −0.746 | ✓ | **−0.190** | −1.921 | −2.053 | −2.275 |
| B | −0.167 | ✗ (weak) | **−0.441** | −0.986 | −1.229 | −1.631 |

**The fusion *programme* falls (*ETV4*, *MYC*, *CCNE1*) and the module falls, but *WEE1* FALLS, not rises.** Not a refutation — p300 is a general co-activator and may be required for *WEE1* transcription independent of the fusion, and pair B is not an adequate arrest — but it **removes a route-independence argument**: the rise is so far seen only with **siRNA (CDS1, CDS2) and shRNA (IB120)**, both *knockdown of the fusion transcript itself*. It also means the night-20 "three cell lines, two platforms, two providers" replication is a replication of **knockdown**, not of **loss of fusion activity by any route**.

| Claim | Confidence | Basis |
|---|---|---|
| *WEE1* mRNA **rises on CIC-DUX4 knockdown** (CDS1, CDS2, IB120) | **0.80** (unchanged from Sim 52) | 5/5 contrasts, 2 platforms; single replicates |
| The rise is **carried by an RB/E2F- or p53-type arrest** | **≤ 0.10** | 7/7 arrest arms (doxorubicin, p21-high, included as a related-route check) go the *other* way; 4 independent lines |
| The rise is carried by **some arrest of a type not examined** (G2, S, mitotic, differentiation-linked exit) | **≤ 0.25** | nothing examined; CDK1/CDC25/CCNE fall in the fusion arm, which reads as cycle *exit*, not G2 accumulation — an inference |
| The fusion **directly represses** *WEE1* | **0.30** | sign test survives the confound; the p300-degrader route does not replicate it; **no binding evidence at the *WEE1* locus read** |
| The rise establishes a **WEE1 dependence** | **0.15** (unchanged) | transcript ≠ activity ≠ dependency; no viability measured |

---

## 6. The two owned-by-no-vector items (taken after the confound, budget permitting) — `61c`

**6.1 *CCNE1* copy number — searched for the first time tonight.** DepMap 24Q4 `OmicsAbsoluteCNGene` (cell-line assay only; primary tumours have no copy-number data here). Label resource DepMap `OncotreeSubtype` (ADR-0032). **Amplified** = ≥ the 99th percentile of all 1,607 lines = **12.6** (17 lines reach it; file maximum 68.6).

| group | `n_lines` / `n_patients` | *CCNE1* absolute CN |
|---|---|---|
| `TE441T` `ACH-000772` (DepMap `CIC-DUX4 Sarcoma`; Cellosaurus and Cell Model Passports say **Rhabdomyosarcoma**, ADR-0032) | 1 / 1 | **2** (diploid) |
| `NCC-CDS1-X1-C1` `ACH-002795` | 1 / — | **2** |
| `NCC-CDS1-X3-C1` `ACH-002796` (same `PatientID` `PT-5JIQX7` as X1) | 1 / — | **2** |
| **Three CIC-labelled lines, 2 patients — each line reported separately, never pooled** | 3 / 2 | **all diploid; the verdict is identical with and without `TE441T`** (every one of 11 cell-cycle genes is CN 2 in all three except *CCNE2* = 3 in `TE441T`) |
| Ewing-labelled lines present in the CN file | **40 of 51 / 39 patients** | 25 × CN 2, 7 × 3, 7 × 4, **1 × 8 (`EW8`)**; **0 reach the amplification bar**; CN-vs-expression Spearman +0.293 (`n_both` 20, p 0.21, descriptive) |

**Reading.** *CCNE1* is **high in the CIC-labelled lines by expression (log2 TPM+1 4.9–5.9) but diploid** — so its elevation is **regulatory, not copy-number**, consistent with a fusion-driven target (PMID 31329165). **The *CCNE1*-amplification logic that underwrites the published PKMYT1-inhibitor synthetic lethality (PMID 40169546, ovarian/endometrial, *Preclinical-Animal*) does not transfer by its stated mechanism** — whether transcriptional *CCNE1* elevation in a diploid background behaves the same is **unestablished**. `[no direct citation; mechanism inferred from amplification-defined models]`.
**Arrest-arm context (same file):** A673 and TC32 are **CDKN2A homozygous-deleted** (CN 0) with *RB1* retained (CN 1, 2), which is the configuration in which CDK4/6i *can* arrest — consistent with their −1.03 and −1.49 module falls; **EW8 carries *CCNE1* CN 8 and *CDK4* CN 4** and still arrested (−0.80), i.e. the weakest of the three.

**6.2 Per-tumour *CDKN2A* against the detection floor.** `GSE60740` (array, floor F3 = 2.1546 **imported, not recomputed; it is the array's own 10th-percentile floor, not a calibrated limit of detection**). **14 CIC-DUX4 biopsies (`n_patients` not established):** *CDKN2A* median **5.00**, range 3.82–5.76, **0 of 14 at or below floor**; *CDKN2B* median 2.45 (range 2.40–3.27 — **close to the floor but above it**). *CCNE1* median 9.58 (7.99–10.66), *CDK4* 10.67, *RB1* 6.13, *WEE1* 7.08 (5.09–8.40), *MKI67* 6.10 (3.17–7.90), 0/14 at floor for all. Seven **EWSR1-NFATc2** tumours are a *different fusion* (*CDKN2A* median 3.04, 0/7 at floor) and are **not** a comparator for the index phenotype. **Above the floor is not p16 function**, and the **CDKN2A/B GIST preprint is refused as a licence** for this (a prognostic association in GIST transfers to this class at approximately nothing). `Preclinical`-class expression only; `Mechanistic` for every interpretation.

---

## 7. Candidates, tiers, and the alkylator-axis call (THE PHENOTYPE LENS)

The subtype is the **chemo-responsive** one (>95 % necrosis to first-line VDC/IE; complete radiographic response of relapsed lung nodules to four cycles of ifosfamide). **No dataset used tonight contains an alkylator arm, so every BLUNT/PROTECT call below is a statement about mechanism, not a measurement.** `UNEXAMINED` is a **coverage state, never written as `UNTOUCHED`.**

| # | Candidate | Tier | Evidence in CIC-DUX4 specifically? | Fusion | **Alkylator call** | Confidence |
|---|---|---|---|---|---|---|
| 1 | **Any RB/E2F-type arrest imposed concurrently (CDK4/6i)** — the *substrate-removal* question | `Preclinical-Cell` (measured transcript loss); `Mechanistic` (link to alkylator kill) | **None direct.** Measured tonight in Ewing and liposarcoma lines: module median falls **0.80–1.49 log2** (≈1.7–2.8×) in Ewing lines at the 48-h IC50 — **the S-phase substrate loss is now measured, not assumed.** *CIC cells: not measured at all.* | fusion-agnostic (RB-dependent; **CIC-branch CDK4 unmeasured**, and `CDK4` is **not** driver-robust) | **BLUNT-hazard under concurrency (mechanistic), not measured for any alkylator.** The documented blunting precedents are anthracycline/taxane in TNBC (PMIDs 22751436, 22733811 — abstracts read this session) — **not alkylators**. Reservoir side **inverts**: abemaciclib "induced quiescence in ES cell lines via a G1 cell-cycle block" (PMID 30131386) — a hazard of *manufacturing* the slow-cycling compartment, a different claim. | hazard **0.30** (carried from night 20; the *premise* is now measured, the *link* is not) |
| 2 | **CDK2 inhibition in CIC cells** (tagtociclib, `GSE291596`) | `Preclinical-Cell` | **Yes** (CIC01/CIC02; partner not established) — **and it did not remove the substrate** (module Δ +0.02/+0.10) | D1/D2-live (CIC-class) | **`UNEXAMINED`** — no arrest was produced, so the S-phase-removal hazard is *not shown* for this agent here, and no alkylator arm exists. **Not written as `UNTOUCHED`.** | — |
| 3 | **WEE1 / PKMYT1 inhibition** (carried from night 20; **no new evidence on the alkylator pair tonight**) | `Preclinical-Cell` / `Preclinical-Animal` (PMID 35315355; one laboratory with 31329165 and 40760094) | Yes, 2 patient-derived lines; **characterised in the chemo-INSENSITIVE phenotype (PMID 35315355's own first sentence) — down-weight sharply (§5a)** | driver-contingent (CCNE1-gated); CIC lines are **CCNE1-diploid** (§6.1) | **UNTOUCHED, leaning potentiating; net `UNEXAMINED`** (night 20, unchanged); P(BLUNT) ≤ **0.08**. Tonight's add: *WEE1* mRNA **falls** under CDK4/6 arrest in 4/4 independent lines — arrest-then-WEE1i is a hazard to **WEE1i's own efficacy** (PMID 26431163: p53-proficient cells pre-arrested are protected), **not** an alkylator-blunting finding. It acts on the **bulk**, not the persister reservoir. | as night 20 |
| 4 | **Arrest-matched subtraction design** (§8) | method — `Theoretical` | n/a | fusion-agnostic (method) | **not an intervention — no alkylator axis** | — |
| 5 | **CCNE1 copy-number / CDKN2A as gating biomarkers** | `Preclinical-Cell` (CN); `Mechanistic` | CN in 3 CIC-labelled lines (2 patients); tumour *CDKN2A* expression in 14 biopsies | fusion-agnostic as a *state*; CIC-branch values only | **`UNEXAMINED`** — no study links either state to alkylator response in this class | — |

**Clinical status (perishable; NOT re-verified tonight — `[VERIFY]` before any reliance).** CDK4/6 inhibitors are marketed products in another indication and have not been shown to benefit this phenotype; the WEE1/PKMYT1 inhibitor trial landscape is **as read live 2026-12-30** (adavosertib programme sponsor-discontinued per registry text; no WEE1/PKMYT1 trial names a round-cell or CIC-rearranged condition) and was **not** re-read tonight. **Revisit when:** (i) a CIC-DUX4-cell arm with an **adequate** arrest exists; (ii) LINCS or a paired dataset supplies the same-cell CDK4/6i × WEE1i arm (§3); (iii) any WEE1/PKMYT1i × oxazaphosphorine result appears. **Not medical advice; nothing here is specific to any individual.**

**Interaction screen (`sarcoma-chemo-interactions`).** No dietary or supplement compound advanced. Class-level pharmacology only; no interaction is applied to any person's medication list.

---

## 8. Minimum sufficient design if the confound is to be separated — stated concretely

**One experiment, run in CIC-DUX4 cells (CDS1 and CDS2 at minimum — not Ewing lines), one laboratory, one medium, one time-point, ≥ 3 biological replicates per cell** (the existing fusion arm is **1 replicate per contrast**, so no variance is estimable today):

1. **Fusion loss** by two independent siRNAs *and* one non-siRNA route (degron/CRISPRi), each with the non-targeting control.
2. **Unrelated-route arrest, graded:** CDK4/6i at **≥ 3 concentrations**, chosen so the *independent* module readout (E2F targets minus the tested genes) **brackets** the fusion-loss fall (−0.73 … −1.21). Matching is done on the readout, not on the dose.
3. **A second, mechanistically distinct arrest** (serum deprivation/contact inhibition, or an MDM2 inhibitor for a p21-high arrest — PMID 26431163 is the precedent that p53-proficient cells arrest and are protected), so A2 (route invariance) is tested *inside* the cells rather than across backgrounds.
4. **The combination arm (fusion loss + CDK4/6i) — the only test of A1 (additivity).** Interaction term declared with a bar before the run (|β| ≤ 0.28 log2 = Sim 52's own contrast-to-contrast range).
5. **Phase-resolved read-out** (FUCCI sort or single-cell RNA-seq with phase assignment) so the comparison is **within phase** — *stratify rather than subtract*. This is the only design that does not need A1 or A2.
6. **Nascent-RNA labelling** (4sU-seq or PRO-seq) to separate a **transcription** change from a **stability** change at *WEE1*, and **CIC::DUX4 ChIP/CUT&RUN or H3K27ac at the *WEE1* locus** as direct-binding evidence independent of the arrest. (GSE248040 H3K27ac at *WEE1* is already pre-registered from Sim 52 §9.)
7. **Readout that is independent of the transcripts under test** (EdU/PI flow, Ki-67, phospho-RB) to define "equal magnitude".

**Decision rule, declared in advance:** *WEE1* is **arrest-independent** iff the within-phase Δ is ≥ +0.60 log2 **and** survives both arrest routes **and** the combination arm shows |interaction| ≤ 0.28. **Anything less is `INDETERMINATE`, not a negative.** This design needs new wet-lab work; no public dataset contains it.

**Revision after V2's Sim 57 (received while writing; carried WITH its bounds).** V2 reports `HALLMARK_DNA_REPAIR` is 10.46× enriched for GO:0006281 and only 7.4 % mitotic-cell-cycle (11/149), so the arrest confound is a **regulation** problem (repair genes are E2F targets), not a gene-set-membership artefact. **Bounds, attached as instructed:** V2's `K-57-B1` did **not** fire — the positive control failed (`G2M_CHECKPOINT` 0.4091 vs a 0.65 bar), its adequacy gate failed (12,402 genes above floor vs 15,000; not re-cut), Arms C/D carry no claim, and V2's own confidence is 0.55. I do **not** treat 10.46× / 7.4 % as settled. **What it changes here:** (i) §8 never assumed a cleaner gene set would help; (ii) **my own subtraction is a transcript-level E2F adjustment in disguise** (it scales by an E2F-module readout) and *WEE1 is itself an E2F target* — so its **negative-control failure on *ETV4* is the predicted behaviour of that estimator class, not an anomaly**, and the **magnitude** arm of the answer should be read as structurally unidentifiable from transcript-level scaling. What survives is the **sign** result (it uses an *independent arm*, not the test genes' own module) and §8 items 5–7 (within-phase stratification, nascent RNA, binding) — the only elements that do not route through E2F transcripts. Item 2 (matching on an E2F-module readout) is therefore **retained only as a depth-matching convenience, not as the separating device**.

**ADR-0040 shortfalls in what I pre-registered, stated beside the criteria, not rewritten (ADR-0034):** (1) **G1 is a compound criterion** (≥ 75 % sign agreement *and* ≥ 3 arms) — it passed on both clauses (7/7; 7 arms, 4 independent units), so no result turns on the compounding; (2) the **adequacy gates G0a/G0b name a magnitude but no named confounder or pre-committed verdict for non-firing** (G0b failure silently excludes an arm — MCF7 and the doxorubicin/copanlisib arms were excluded that way); (3) the **EXPLAINED/SURVIVES bars (0.28 / 0.60) name a magnitude but no confounder**; the only pre-committed non-firing verdict was `INDETERMINATE` via the negative-control gate, which is what was returned. The forward-hypothesis falsifiers in §9 name a magnitude and a confounder; FH-A1 pre-commits `INDETERMINATE`, and **FH-A2/FH-A3 pre-commit: failing the named confounder = "not closed", never "established".**


---

## 9. Forward Hypotheses (golden rule 5; never pruned by an F-band)

- **[Forward Hypothesis] FH-A1 — A graded CDK4/6 arrest in CIC-DUX4 cells LOWERS *WEE1* mRNA, with a slope of −0.7 to −2.1 log2 per unit module fall, whereas fusion loss of equal module depth RAISES it; the arrest-independent residual is ≥ +0.60 log2 and survives a second arrest route.**
  *Mechanistic basis:* *WEE1* is an E2F-target transcript (Hallmark E2F_TARGETS membership; 7/7 arrest arms fall); the fusion arm is the only context in which it runs against the module. `Mechanistic`.
  *Falsifier — (a) MAGNITUDE:* the within-phase fusion-loss Δ is **< +0.60** log2 (or the arrest-predicted component ≥ +0.60 of the observed +0.909 median) ⇒ the rise is arrest-attributable. *(b) CONFOUNDER it must survive:* a **second, mechanistically distinct arrest** (p21-high via MDM2 inhibition) and the **fusion-loss × CDK4/6i combination arm** (A1). Failing either returns `INDETERMINATE`, not "confirmed".
  *Why untested:* no public dataset pairs fusion loss with an adequate arrest in the same CIC cells; the only CIC-branch arrest arm (`GSE291596`) did not arrest.

- **[Forward Hypothesis] FH-A2 — *WEE1* transcription is p300-dependent independent of the fusion, which is why the p300 degrader lowers it while fusion knockdown raises it.**
  *Mechanistic basis:* `GSE248116` p300-degrader pairs: *WEE1* −0.190 / −0.441 with the fusion programme falling (*ETV4* −1.92, *MYC* −2.05); p300/CBP is a general H3K27ac writer. `Mechanistic`.
  *Falsifier — (a) MAGNITUDE:* in a **fusion-negative** line (e.g., A673) the p300 degrader lowers *WEE1* by **< 0.15 log2** at a module-matched (±0.2) arrest ⇒ the degrader effect is fusion-dependent and the model fails. *(b) CONFOUNDER:* the module-matched CDK4/6i arm in the same line must **not** reproduce the *WEE1* fall (else the fall is just arrest).
  *Why untested:* the p300 arm is single-replicate, single-line, different medium, and was excluded from the fusion arm.

- **[Forward Hypothesis] FH-A3 — A CIC-DUX4 cell that is arrested by a CDK4/6 inhibitor retains its *CCNE1*-high, CDK2-dependent state, and that state is what leaves it WEE1-inhibitor-sensitive after release (the 28619757 "poised" logic), whereas a CDK2-inhibited cell is not poised because it never arrests (`GSE291596`).**
  *Basis:* PMID 28619757 (reversible palbociclib arrest then release sensitises Rb-positive sarcoma lines to S/G2 agents; doxorubicin and AZD1775 tested, no alkylator); §4 (CDK2i produced no module fall). `Theoretical`.
  *Falsifier — (a) MAGNITUDE:* CI > 1.1 (Chou–Talalay) for WEE1i after arrest-release in *CCNE1*-high CIC lines, or module recovery to < 50 % of the untreated level at the release time-point. *(b) CONFOUNDER:* compare against a *CCNE1*-low Ewing line of equal arrest depth (EW8 is the wrong comparator — it carries *CCNE1* CN 8).
  *Why untested:* no arrest-release arm exists in any round-cell model with an alkylator or a WEE1i.

---

## 10. Atypical-case notes (golden rule 9; "fusion-agnostic" is CHECKED, not assumed)

| Entry | Contingency | Applies if no confirmed fusion? |
|---|---|---|
| The arrest-confound *question* | defined on a **fusion-loss** contrast | **Fusion-confirmed only** — there is no fusion to remove in D3/D4/D5; on those branches the confound is a property of the *tumour's* state, not of any perturbation |
| *WEE1*-rise / direct-repression claim | CIC::DUX4 knockdown | **Fusion-confirmed only** (D1+D2 ≈ 0.42, 0.311 + 0.105) |
| CDK4/6 arrest as substrate removal | RB function; **CIC-branch *CDK4* unmeasured** | **fusion-agnostic in mechanism, CHECKED: measured in Ewing/liposarcoma only** — a CIC cell has never been CDK4/6-arrested in the data I could reach |
| *CCNE1* diploid, *CDKN2A* intact by CN | 3 cell lines, 2 patients; expression 14 biopsies | describes the **CIC branch only**; says nothing about D4/D5 |
| WEE1/PKMYT1 inhibition | CCNE1-gated, CIC-characterised | **driver-contingent**; the index phenotype's *CCNE1* is unmeasured |

---

## 11. What I Could Not Establish

1. **The size of the arrest-independent component.** Verdict `INDETERMINATE`; per-arm slopes differ 3× (0.72–2.15); A1 untested; the negative-control gate failed.
2. **Any arrest arm with a *CIC*-branch background.** The only one did not arrest. *Searched:* GEO text search (12 queries, **top-20 per query only**), the DepMap and GDSC resources (structurally unable). ***Not* searched:** LINCS L1000 `sig_info`/`cell_info`; Replogle Perturb-seq; `GSE165729`, `GSE220114`, `GSE302748` (seen, unopened); ArrayExpress; CMap 2020 (`clue.io`, page opened, data not); conference abstracts.
3. **Non-RB/E2F arrest types** — G2 (CDK1i would be a *related* route), S-phase (HU/thymidine), mitotic (nocodazole), serum deprivation, contact inhibition, differentiation-linked exit. **Not examined; this is the residual ≤ 0.25 in §5.**
4. **Whether *WEE1* is bound by CIC::DUX4.** `40760094`'s 392-target list was **not** searched for *WEE1*; supplementary tables not opened. Direct binding is the evidence that would move the 0.30.
5. **Any alkylator, ifosfamide or 4-hydroxyifosfamide arm in any dataset read.** All alkylator calls in §7 are mechanism, not measurement.
6. **`n_patients` for `GSE248116`, `GSE291596`, `GSE60740`** — no patient identifier in any of them (a resource gap, not a zero). `LS8817` is absent from DepMap `Model.csv`.
7. **`K-61-W1` rests on *E2F-module Hallmark* as the matching readout**, which *contains* the arrest and is also sensitive to proliferation-independent E2F regulation; the G2/M module (printed, `modDelta2`) agrees in sign but was not gated.
8. **Time and dose are not matched** across datasets (48-h IC50 ribociclib; palbociclib 1 µM day 3–28; siRNA/shRNA time not read; p300 degrader 1–3 days in a different medium); **ribociclib's arrest depth was set by each line's own IC50**, so "equal magnitude" is matched on the readout, not on the exposure.
9. **Tonight's DepMap CN is a cell-line assay** and the CIC-branch 3 lines include the contested `TE441T`. The CN verdict is insensitive to it (all diploid), but **any other figure resting on the CIC branch needs the with-and-without pair** — Sim 58 owns that.
10. **Regulatory/trial status** was not re-verified tonight (`[VERIFY]`).
11. **Grounding ran (exit 0, 79 rows; `sims/61-…/grounding.tsv`) with typing gaps recorded, no score invented:** *ETV5* typed `Organism` 0.392, *tagtociclib* typed `GENE/PROTEIN` 0.719 by the genome model (`Simple_chemical` 0.975 by the oncology model), *Ribociclib* `GENE/PROTEIN` 0.804 in one model. The bare-symbol / compound-name typing gap recurs (night 20 recorded the fifth consecutive night). Not fact-checking, not tiering.

**Red team (ADR-0017), one pass.** *Load-bearing assumption:* that *WEE1*'s fall under CDK4/6i arrest in **Ewing/liposarcoma** lines describes what an arrest does in **CIC** cells — if CIC cells arrest through a route that raises *WEE1* (G2-type), §5's ≤ 0.10 collapses to ≤ 0.25. *Disconfirmation searched as hard as support:* the p300-degrader arm (which **cut against** the direct-repression reading — kept), the CDK2i arm (which **failed the gate** — kept), the *ETV4* negative control (which **failed** — kept and not re-cut). *Alternative outside V3:* a **differentiation/lineage-exit** confound (fusion loss → loss of an ETS/MAPK output → change in chromatin state) fits the same data and is not an "arrest" at all; it belongs with the differentiation specialist or a supplementary team, not a fifth vector. *Flip test:* if A2 fails (route invariance), the **sign** result weakens to "CDK4/6i lowers *WEE1* in four lines" and nothing about CIC cells; the conclusion is **background-contingent**. *Steer audit:* the brief framed the rise as **p21-linked**; tested, not confirmed — in `CDS1_KDQ` p21 falls while *WEE1* rises, and the p21-high doxorubicin arm lowers *WEE1* too. The brief also framed the night as a *search for an equal-magnitude arm*; the arm exists, but **"equal magnitude" turned out to be the wrong target** — the decisive result is sign and within-phase structure, not depth-matching.

---

## 12. Proposed register rows (for the lead/orchestrator; **I edited no register, ranking or index file**)

| Proposed row | Statement | Confidence | Independent? | Kill criterion |
|---|---|---|---|---|
| **L-V3-ARREST-WEE1-SIGN** | An unrelated-route RB/E2F arrest lowers *WEE1* mRNA in 7/7 eligible arms (4 independent lines, 2 tumour types); the CIC-loss arm raises it 5/5. The arrest confound does **not** carry the rise in sign; magnitude `INDETERMINATE` | 0.85 (sign) / 0.10 (magnitude) | **Direction** (an attempt to break the night-20 result) | an adequate arrest arm in CIC-DUX4 cells **raises** *WEE1* |
| **L-V3-ETV4-ARREST-COUPLED** | *ETV4*, the canonical fusion read-out, is partly arrest-coupled (predicted 57 % of observed fall; bar 25 %); *ETV5/SPRY4/DUSP6* are not | 0.70 | Method | a module-matched arrest in a fusion-negative line leaves *ETV4* flat |
| **L-V3-P300-WEE1-DIVERGENCE** | p300 degrader lowers *WEE1* (−0.19/−0.44, 1 replicate each) while fusion knockdown raises it; the rise has replicated only by knockdown routes | 0.35 | Data | a non-knockdown route of fusion loss raises *WEE1* |
| **L-V3-CCNE1-CN-DIPLOID** | *CCNE1* absolute CN = 2 in all three CIC-labelled lines (2 patients; verdict identical with and without `TE441T`); 0/40 Ewing lines at the 99th-percentile bar | 0.90 (cell-line assay) | Data | a CIC-branch line or tumour with CN ≥ 12.6 |
| **L-V3-CIC-ARREST-ARM-ABSENT** | No adequate arrest arm exists in CIC-branch cells in any searched public data; `GSE291596` does not arrest (module Δ +0.02/+0.10) — corroborates `K-54-D1` on a second instrument | 0.85 | Method (second instrument) | a public CIC-cell dataset with an adequate arrest arm |

*Existing rows not re-logged:* `L-D1-CRISPR-N0` (referenced as a constraint only; no CRISPR number appears here).

## Bibliography (every PMID below was fetched from NCBI E-utilities this session through `scripts/pubmed_fetch.py`; abstract-level only)
**Arms:** 42314514 (*Transl Oncol* 2026, `GSE279738`) · 42425764 (*Life Sci Alliance* 2026, `GSE295260`).
**WEE1 / CIC::DUX4:** 35315355 (*JCI Insight* 2022) · 31329165 (*J Clin Invest* 2019) · 40760094 (*Oncogene* 2025) — **one laboratory, not three providers**.
**Arrest, sequence and sign:** 26431163 (*Oncotarget* 2015) · 28619757 (*Mol Cancer Ther* 2017) · 22751436 (*Cell Cycle* 2012) · 22733811 (*J Biol Chem* 2012) · 30131386 (*Clin Cancer Res* 2018).
**CCNE1 / Ewing state:** 40169546 (*Nat Commun* 2025) · 36394520 (*Clin Cancer Res* 2023).
**The confound's third arrival (abstract only; dataset not opened):** 43253589 (*J Chemother* 2026).
**Data:** `GSE279738`, `GSE295260`, `GSE291596`, `GSE248116`, `GSE60740` (+ `GPL17811`), DepMap 24Q4 (`Model.csv`, `OmicsAbsoluteCNGene`, expression), MSigDB Hallmark 2023.2.Hs — hashes and access times in `sims/61-arrest-confound-separability/MANIFEST.md`.
