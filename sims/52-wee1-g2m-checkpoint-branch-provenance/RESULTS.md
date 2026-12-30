# Sim 52 — RESULTS

**WEE1 / G2-M checkpoint axis: dependency, drug response, biomarker bridge, and driver-contingency
tested in BOTH perturbation directions.** Night 20, 2026-12-30, V3 Hot-Patching lane.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person**
> (`SCOPE.md`, normative). Nothing here assesses any individual's regimen, gives a dose, or instructs
> anyone to start / stop / delay / substitute / sequence anything.

**Verdicts:** `K-52-A1` **FIRES** · `K-52-B1` **does not fire** · `K-52-C1` **FIRES** ·
`K-52-D1` **FIRES on WEE1 and NOT on the rest of the axis** · `K-52-E1` **FIRES**.
All free choices were declared in `sim52_wee1.py` §0 **before** the computation (ADR-0030).

---

## 0. The headline, and it is not the one the night was dispatched to find

> ⚠⚠ **THE PREMISE WAS WRONG IN BOTH DIRECTIONS, and three agents reached that independently.**
>
> **(a) WEE1 was NOT `UNEXAMINED` by this repository.** `simulation-output/v3-hot-patching/v7/synthetic-lethality.md`
> line 172 already carried *"WEE1 vulnerability in CIC-DUX4 sarcoma models (PMID 35315355)"*, and
> `v6/synthetic-lethality.md` already reported **WEE1 Ewing mean −2.581, "not enriched" at −0.13**
> (night 14). Night 19 §10.3, this sim's own dispatch and `CASE-BASELINE.md` §1 all describe WEE1 as
> *"a NAMED, UNEXAMINED dependency"* on which *"no vector has examined it."* **V3 had examined it, twice.**
> The honest statement is: **WEE1 is EXAMINED by this repository and was mis-recorded as `UNEXAMINED`.**
>
> **(b) PMID 40760094 shows NOTHING EXPERIMENTAL ON WEE1.** It is a *POLE* paper that restates the
> WEE1 claim as background, citing others. The primary sources are **PMID 31329165** (*J Clin Invest*
> 2019;129(8):3401, doi `10.1172/JCI126366` — ETV4 and *CCNE1* rise via direct neomorphic effects of
> CIC-DUX4; dependence on the CCNE–CDK2 complex) and **PMID 35315355** (*JCI Insight* 2022;7(6):e152293,
> doi `10.1172/jci.insight.152293` — *"WEE1 kinase is a therapeutic vulnerability in CIC-DUX4
> undifferentiated sarcoma"*). **Cite those two, never 40760094, for the dependency.**
> **This is an ADR-0038 defect found OUTWARD** — every identifier resolves and every citation points
> where its author meant; what was wrong was a *downstream* restatement treating a background citation
> as a primary result. A grep cannot find it.
>
> **(c) And the correction cuts AGAINST the lead, which is the half worth keeping.** PMID 35315355's own
> opening sentence characterises CIC-DUX4 as *"an aggressive and **chemotherapy-insensitive** subset of
> undifferentiated sarcomas."* **`CASE-BASELINE.md` §5a says evidence conditioned on the chemo-RESISTANT
> CIC phenotype is CONTRADICTED by the index phenotype and must be DOWN-WEIGHTED SHARPLY.** So the WEE1
> vulnerability carries **two independent discounts**, not one: the **~0.36 D1+D2 driver contingency**
> *and* a **Directness discount for having been characterised in the opposite phenotype.**

---

## 1. `K-52-G0` — adequacy gate, evaluated FIRST

| Arm | Quantity measurable? | Bar reachable? | Bar failable? | Verdict |
|---|---|---|---|---|
| **A** | yes — all 11 axis genes present in the CRISPR matrix (0 missing) | yes — 27 Ewing lines ≥ T5 (8) | **yes, in both directions**: `sel > −0.20` fires, and a pan-essential *also* fires | **PASS** |
| **B** | yes | yes | yes | **PASS** |
| **C** | yes | yes — `n_both` 615–699 ≫ 100 | yes | **PASS** |
| **D** | yes | yes | yes, via the positive-control sub-gate | **PASS** (sub-gate 2/2 strong controls) |
| **E** | yes | yes | yes, via the positive-control / mapping sub-gate | **PASS** (4/4) |

⚠ **Arm A's gate carries a declared structural limit, not a failure: the CIC-DUX4 branch has `n = 0` in
the DepMap 24Q4 CRISPR matrix** — re-verified here by intersecting the 3 labelled `ModelID`s against all
1,178 matrix lines, result **`0 []`**. **Arm A cannot speak for the CIC branch at all**, and every Arm-A
number below is an **Ewing-proxy P1** number. Declared before the run, not discovered after it.

---

## 2. `K-52-A1` — **FIRES.** WEE1 is a PAN-ESSENTIAL, not a selective dependency (Ewing-proxy P1)

**Assay:** the **27 Ewing-subtype lines in the DepMap 24Q4 CRISPR (Chronos) matrix** — `n_lines` 27,
`n_patients` **26**. Estimator **E2** = `median`(branch) − `median`(all 1,178 lines), a difference on an
additive scale, **no pseudocount** (a Chronos gene effect is not a ratio).

| gene | median pan-cancer | median Ewing | **selectivity (E2)** | Ewing lines dependent at ≤ −0.5 | pan-cancer percentile of the Ewing median |
|---|---|---|---|---|---|
| **WEE1** | −2.4852 | **−2.5664** | **−0.0813** | **27 / 27 (100%)** | **42.78** |
| ATR | −1.3446 | −1.4070 | −0.0624 | 27 / 27 | 40.32 |
| CDC25A | −0.2625 | −0.2798 | −0.0173 | 3 / 27 | 45.33 |
| CDC25C | −0.0417 | −0.0468 | −0.0052 | 0 / 27 | 48.39 |
| CCNE2 | −0.0833 | −0.0803 | +0.0030 | 0 / 27 | 51.19 |
| CDC25B | −0.2873 | −0.2655 | +0.0218 | 1 / 27 | 54.67 |
| CHEK1 | −1.8667 | −1.8429 | +0.0238 | 27 / 27 | 53.14 |
| **CCNE1** | −0.1513 | **−0.1252** | **+0.0261** | **0 / 27** | 58.23 |
| CDK1 | −2.3876 | −2.3095 | +0.0781 | 27 / 27 | 57.05 |
| CDK2 | −0.6239 | −0.5162 | +0.1078 | 17 / 27 | 66.47 |
| **PKMYT1** | −1.2433 | **−0.9945** | **+0.2488** | 25 / 27 | **74.11** |

**Read this the right way round.** *"WEE1 is a dependency in 27 of 27 Ewing lines"* is **true and
uninformative**: WEE1 sits at the **42.8th pan-cancer percentile**, i.e. Ewing lines are an
*unremarkable* member of a population in which WEE1 is essential almost everywhere. **The selectivity
contrast is −0.0813 against a −0.20 bar.** `K-52-A1` **FIRES.**

Two by-products worth carrying:
- ⚠ ***CCNE1* is NOT a dependency anywhere here — 0 of 27 Ewing lines, median −0.1252, 58th percentile.**
  So "CIC::DUX4 raises *CCNE1*" (true, see §5) and "cells therefore depend on *CCNE1*" are different
  claims, and the screen supports only the first.
- ⚠ ***PKMYT1* runs the OTHER WAY: +0.2488, 74th percentile — Ewing lines are LESS PKMYT1-dependent than
  pan-cancer.** PKMYT1 is the documented route to acquired adavosertib resistance (PMID 31594837, from
  the Synthetic-Lethality specialist, abstract-level `[VERIFY]`), so this is a direction worth a night,
  not a result.

### 2a. ⚠ Arm A-bis — a DIRECT CROSS-ASSAY CONTRADICTION on one named line, NOT reconciled here

**PMID 35315355 reports that WEE1 knockdown did NOT reduce the viability of A673 (Ewing) or RH41
(alveolar RMS).** This matrix scores **`ACH-000052` / A-673 at WEE1 = −2.5754**, strongly dependent.

| `ModelID` | line | WEE1 | PKMYT1 | CDK1 |
|---|---|---|---|---|
| `ACH-000052` | **A-673** | **−2.5754** | −1.2174 | −2.6266 |
| `ACH-001007` | A673STAG2KO16 | **NOT IN CRISPR MATRIX** — not a zero | — | — |
| `ACH-001008` | A673STAG2KO45 | **NOT IN CRISPR MATRIX** — not a zero | — | — |
| `ACH-001009` | A673STAG2NT14 | **NOT IN CRISPR MATRIX** — not a zero | — | — |
| `ACH-001010` | A673STAG2NT23 | **NOT IN CRISPR MATRIX** — not a zero | — | — |

Ewing branch WEE1 range: **min −3.5201, median −2.5664, max −1.5163; 0 of 27 lines above the −0.5 bar.**
**There is no Ewing line in this matrix that looks WEE1-independent.**

**ADR-0030 governs and nothing is retracted:** a **CRISPR (Chronos) gene effect** and a **short-term
siRNA/shRNA viability assay** are **different quantities**, and neither reading may be called wrong until
they are shown to have computed the same thing — **they have not been.** Both are reported.
⚠ **But note which way the asymmetry points, because it is the opposite of this project's habit: the
Ewing-proxy substitution FAILS here on its own terms.** The one published experiment says the Ewing
line is insensitive while the CIC lines respond — so for once the **CIC branch carries the better
evidence and the P1 proxy carries the worse.** `ADR-0029`'s "fusion-agnostic is CHECKED, not assumed" is
checked here **and it does not hold.**

⚠⚠ **And `ACH-000052`/A-673 is one of FIVE rows under `PatientID` `PT-IAac7b`** — four of them engineered
isogenic STAG2 derivatives, **none of which is in the CRISPR matrix.** Also found: `PT-NX1XUV`
(CHLA-9 + CHLA-10) and `PT-wGDMGe` (SK-N-MC + MC-IXC) contribute 2 rows each. **51 Ewing lines,
45 patients.**

---

## 3. `K-52-B1` — **does NOT fire.** The assay exists, and it is better-covered than expected

| resource | drug | `PUTATIVE_TARGET` | `DRUG_ID` | lines screened | conc. range (µM) | CIC-labelled lines | Ewing lines |
|---|---|---|---|---|---|---|---|
| GDSC1 | Wee1 Inhibitor | WEE1, CHEK1 | 1046 | 843 | 0.0078 – 2.0 | **0** | **22** |
| GDSC2 | **MK-1775** (adavosertib) | WEE1, PLK1 | 1179 | 967 | 0.0100 – 10.0 | **1** (`TE441T`) | **23** |
| GDSC2 | Wee1 Inhibitor | WEE1, CHEK1 | 1046 | 957 | 0.0100 – 10.0 | **1** (`TE441T`) | **23** |

**Max round-cell lines screened = 23, against the T5 bar of 8.** The criterion does **not** fire: this
is **not** a resource gap, unlike night 16/19's ferroptosis-inducer block.

⚠ **But the CIC branch is `n_lines = 1`, and that one line is the CONTESTED one.** Per ADR-0032 this sim
does not write that `TE441T` is a CIC-DUX4 line and does not write that it is not. **No CIC-branch drug-
response claim is made from `n = 1`.** `NCC-CDS1-X1-C1`, `NCC-CDS1-X3-C1` and `NCC-CDS2-C1` are **not in
GDSC1 or GDSC2.**

**Branch-restricted `LN_IC50` (E9), reported and not tested below T5:**

| resource / drug | pan median (n) | Ewing median (`n_lines`, `n_patients`) | CIC `n_lines` |
|---|---|---|---|
| GDSC1 Wee1 Inhibitor | 1.8406 (843) | **1.3297** (22, 22) | 0 |
| GDSC2 MK-1775 | 0.4476 (967) | **0.5712** (23, 23) | 1 |
| GDSC2 Wee1 Inhibitor | 1.8238 (957) | **1.6011** (23, 23) | 1 |

⚠ **The direction is INCONSISTENT across the two compounds**: Ewing lines look modestly *more* sensitive
than pan-cancer to both "Wee1 Inhibitor" entries (−0.51 and −0.22 in LN_IC50) and modestly *less*
sensitive to MK-1775 (+0.12). **No Ewing sensitivity claim is made.** Note also that both compounds carry
**multi-target annotations** (`WEE1, CHEK1` and `WEE1, PLK1`) — neither is a clean WEE1 probe, which is a
limit on every number in §3 and §4.

---

## 4. `K-52-C1` — **FIRES.** *CCNE1* level does NOT predict WEE1-inhibitor sensitivity

Estimator **E8**: `Spearman` rho between log2(TPM+1) expression and `LN_IC50`, over lines with **both**
measurements. **Negative rho = high expression → more sensitive**, which is the hypothesis' direction.

| resource / drug | gene | `n_both` | rho | p |
|---|---|---|---|---|
| GDSC1 Wee1 Inhibitor | **CCNE1** | 615 | **+0.0238** | 0.556 |
| GDSC2 MK-1775 | **CCNE1** | 699 | **−0.1071** | 0.0046 |
| GDSC2 Wee1 Inhibitor | **CCNE1** | 691 | **−0.0552** | 0.147 |
| GDSC2 MK-1775 | CCNE2 | 699 | +0.0167 | 0.659 |
| GDSC2 MK-1775 | **WEE1** | 699 | **−0.1706** | 5.7 × 10⁻⁶ |
| GDSC2 Wee1 Inhibitor | **WEE1** | 691 | **−0.1874** | 7.0 × 10⁻⁷ |
| GDSC2 Wee1 Inhibitor | PKMYT1 | 691 | −0.1415 | 1.9 × 10⁻⁴ |
| GDSC2 MK-1775 | CDK2 | 699 | −0.0798 | 0.035 |
| GDSC2 Wee1 Inhibitor | CDK2 | 691 | −0.1271 | 8.1 × 10⁻⁴ |
| **GDSC2 MK-1775** | **TP53** | **699** | **−0.2213** | **3.3 × 10⁻⁹** |
| GDSC2 Wee1 Inhibitor | TP53 | 691 | −0.1699 | 7.1 × 10⁻⁶ |

**No *CCNE1* test clears |rho| ≥ 0.20 with p < 0.05 at `n_both` ≥ 100 in any resource.** `K-52-C1`
**FIRES.** The largest *CCNE1* effect is **−0.107** — statistically significant at n = 699 and
**biologically negligible**, which is exactly the shape of `K-49-D1`'s *POLE* null.

⚠ **This does NOT contradict PMID 35315355's own finding that *CCNE1* knockdown REDUCED WEE1i
sensitivity.** "*CCNE1* is REQUIRED for the sensitivity" and "*CCNE1* LEVEL GRADES the sensitivity" are
different claims. The screen refutes only the second — i.e. **the biomarker half of the model, not the
mechanism half.** Confidence that *CCNE1* expression is not a usable WEE1i-sensitivity biomarker
pan-cancer: **0.90**, conditioned on two multi-target compounds and one expression resource.

⚠⚠ **The only gene clearing the bar is `TP53`, and it must NOT be read as p53 status.** rho **−0.2213**
with MK-1775 means lines with **higher *TP53* mRNA** are **more sensitive** — which is the *opposite* of
the textbook "p53-deficient cells depend on WEE1" story. **But *TP53* mRNA abundance is not *TP53*
function: missense-mutant p53 is frequently stabilised and highly expressed.** This figure is
**uninterpretable as p53 status** and is reported only so that nobody later mistakes it for support
either way. **`TP53` mutation status was NOT joined** — that is the arm's single most obvious cheap
extension.

---

## 5. `K-52-D1` — the night's real result. **FIRES on WEE1, and does NOT fire on the rest of the axis**

### 5a. Positive-control sub-gate, evaluated BEFORE the axis — **PASSES**

| gene | CDS1_KDQ | CDS1_KDS | CDS2_KDQ | CDS2_KDS | median | n beyond T3 |
|---|---|---|---|---|---|---|
| **ETV4** | −2.8590 | −1.0654 | −1.4344 | −1.3966 | **−1.4155** | **4 / 4** |
| **ETV5** | −3.2462 | −1.2537 | −1.6039 | −1.4570 | **−1.5304** | **4 / 4** |
| SPRY4 | −0.4907 | −0.8986 | −1.5128 | −1.6776 | −1.2057 | 2 / 4 |
| DUSP6 | **+1.4308** | **+0.7865** | −1.0993 | −1.2950 | −0.1564 | 2 / 4 |

⚠ **Reported as it came out, including the awkward cell: *DUSP6* goes UP in CDS1 and DOWN in CDS2.**
The fusion-action gate passes on *ETV4* and *ETV5* (4/4 each), which is the canonical read-out, and the
bar was **not** lowered to accommodate *DUSP6*.

### 5b. The WEE1 axis on CIC-DUX4 knockdown — `GSE248116`, RNA-Seq, GPL16791

Estimator **E5**: `delta = log2((CPM_KD + 1)/(CPM_CTRL + 1))`; the **pseudocount +1 is part of the
statistic**. `n_lines` **2** (CDS1, CDS2); `n_patients` **presumptively 2 but NOT ESTABLISHED**
(see MANIFEST §3a). 4 contrasts, one replicate each.

| gene | CDS1_KDQ | CDS1_KDS | CDS2_KDQ | CDS2_KDS | **median** | n beyond T3 | direction |
|---|---|---|---|---|---|---|---|
| **WEE1** | **+0.8939** | **+0.9241** | **+0.7586** | **+1.0380** | **+0.9090** | 1 / 4 | ⭐ **UP in 4 of 4** |
| PKMYT1 | −2.3177 | −1.8580 | −1.4496 | −1.4685 | **−1.6633** | **4 / 4** | down |
| CDK1 | −2.5074 | −2.2725 | −1.7687 | −1.9592 | **−2.1159** | **4 / 4** | down |
| **CCNE1** | −2.6504 | −1.5831 | −1.4145 | −1.2069 | **−1.4988** | **4 / 4** | **down** |
| CCNE2 | −2.5818 | −1.7957 | −1.6948 | −1.5097 | **−1.7453** | **4 / 4** | down |
| CDC25A | −1.6642 | −1.6332 | −1.5368 | −1.5696 | **−1.6014** | **4 / 4** | down |
| CDC25C | −2.0989 | −1.7560 | −1.5327 | −1.7231 | **−1.7395** | **4 / 4** | down |
| CDK2 | −0.8727 | −0.9358 | −0.7952 | −0.9525 | −0.9042 | 0 / 4 | down, sub-threshold |
| CHEK1 | −0.0961 | −0.2717 | −0.9197 | −0.8478 | −0.5597 | 0 / 4 | down, sub-threshold |
| CDC25B | −0.2471 | −0.0261 | +0.4225 | +0.5530 | +0.1982 | 0 / 4 | flat, inconsistent |
| ATR | +0.1219 | −0.4063 | +0.2840 | −0.1479 | −0.0130 | 0 / 4 | flat |

### 5c. ⭐⭐ The same pattern in an INDEPENDENT provider, platform and cell line — `GSE60740` / `IB120`

Estimator **E7**, array floor **F3 = 2.1546** (imported constant, not recomputed). `n_lines` **1**.
**Single design → no p-value is computable and none is reported.**

| gene | empty vector | shRNA | **delta** | beyond T3 |
|---|---|---|---|---|
| **WEE1** | 7.7746 | 8.6889 | **+0.9143** | no |
| PKMYT1 | 4.1775 | 2.8924 | **−1.2851** | yes |
| CDK1 | 10.1738 | 6.5205 | **−3.6533** | yes |
| **CCNE1** | 9.7137 | 7.0959 | **−2.6178** | yes |
| CCNE2 | 7.2380 | 3.2697 | **−3.9683** | yes |
| CDC25A | 4.7379 | 3.3125 | −1.4255 | yes |
| CDC25B | 8.7403 | 6.7865 | −1.9538 | yes |
| CDC25C | 5.0224 | 2.8867 | −2.1357 | yes |
| CDK2 | 7.9974 | 6.8289 | −1.1685 | yes |
| CHEK1 | 7.5783 | 7.7924 | +0.2141 | no |
| ATR | 8.4493 | 9.0536 | +0.6044 | no |
| *ETV4* (control) | 9.3275 | 5.3623 | **−3.9652** | yes |
| *ETV5* (control) | 11.3076 | 8.7371 | **−2.5704** | yes |
| *DUSP6* (control) | 11.1058 | 9.7250 | **−1.3808** | yes |
| *SPRY4* (control) | 7.4333 | 4.6360 | **−2.7973** | yes |

⭐ **The four positive controls reproduce Sim 44's published figures EXACTLY to four decimals**
(*ETV4* −3.9652, *ETV5* −2.5704, *SPRY4* −2.7973, *DUSP6* −1.3808). **That is a reproduction gate and it
earns NO night** — what it buys is the assurance that the new genes were computed with the same
estimator Sim 44 used, so the disagreements below are about the data and not the arithmetic.

### 5d. What the two arms jointly establish

> ⭐⭐ **`CCNE1` IS A FUSION READ-OUT — confirmed on BOTH resources, 4/4 contrasts plus IB120, which is
> what the V1 lane predicted in advance.** `CCNE1` −1.4988 (GSE248116) and −2.6178 (IB120). So does the
> whole execution module: *CDK1*, *CCNE2*, *CDC25A*, *CDC25C*, *PKMYT1* all fall 4/4 **and** in IB120.
> **This is the THIRD time a second knockdown provider has converted an attractive branch elevation into
> a downstream read-out** — after `CCND2` (night 18) and *POLE* (night 19). **It is now a pattern to
> expect, so this is CONFIRMATION of a known mechanism and is scored as such, not as a discovery.**
>
> ⚠⚠ **BUT *WEE1* ITSELF IS NOT A READ-OUT, AND IT MOVES THE OTHER WAY.** *WEE1* rises on fusion
> knockdown in **4 of 4 contrasts in GSE248116 (+0.7586 to +1.0380, median +0.9090)** and in
> **IB120 (+0.9143)** — **three cell lines, two platforms (RNA-Seq and array), two providers, and the two
> medians agree to 0.0053.** By the pre-declared T3 bar of 1.00 this is **sub-threshold, so `K-52-D1`
> FIRES on *WEE1*** — and the bar was **not** lowered to make it a positive. **The consistency is the
> finding; the magnitude is not.**
>
> **The mechanistic consequence, and it is the useful one: the fusion SUPPRESSES *WEE1* transcript while
> RAISING its substrate load (*CCNE1*, *CDK1*, *CDC25A/C*).** A cell with high cyclin-E-driven
> replication stress and *less* WEE1 is a cell running its G2/M brake near its limit — which is **the
> state in which removing the remaining brake would matter most.** So the transcript direction, far from
> refuting PMID 35315355, is **consistent with** a WEE1 dependence. **Confidence that the *direction* is
> real: 0.80** (three lines, two platforms, two providers, no p-value anywhere).
> **Confidence that it establishes a WEE1 DEPENDENCE: 0.15** — transcript abundance is not kinase
> activity, is not a dependency, and no viability was measured in either arm.

---

## 6. `K-52-E1` — **FIRES.** Ectopic fusion does NOT raise the WEE1 axis in 293T

**`GSE295624`**, 293T, 3 × empty vector / 3 × HA-CIC(ex20)::NUTM1(ex6) / 3 × HA-CIC::DUX4, GPL24676.
Estimator **E6**, floor **F4 = −0.1239**. `n_lines` **1**, `n_patients` **1**.

**Mapping sub-gate — PASSES 4/4 and identifies the columns** (the SOFT file does not state them):
*ETV4* **+8.4244** (B) / **+8.2086** (D), *ETV5* **+8.3465** / **+7.9441**, *DUSP6* **+7.1695** /
**+6.0929**, *ETV1* **+4.6917** / **+3.6190** → **A = empty vector, B = CIC::NUTM1, D = CIC::DUX4.**

| gene | median A (EV) | median B (CIC::NUTM1) | median D (CIC::DUX4) | **B − A** | **D − A** | beyond T3 |
|---|---|---|---|---|---|---|
| **WEE1** | 6.0602 | 6.5340 | 6.1284 | +0.4738 | **+0.0681** | no |
| PKMYT1 | 7.0623 | 6.9545 | 7.1155 | −0.1078 | +0.0532 | no |
| CDK1 | 6.9372 | 6.7817 | 6.7232 | −0.1555 | −0.2140 | no |
| **CCNE1** | 4.8743 | 5.4118 | 5.4465 | **+0.5375** | **+0.5723** | no |
| CCNE2 | 4.0068 | 4.1502 | 3.8825 | +0.1434 | −0.1242 | no |
| CDC25A | 7.5338 | 7.8520 | 7.7222 | +0.3182 | +0.1883 | no |
| CDC25C | 4.6776 | 5.1972 | 4.8824 | +0.5197 | +0.2048 | no |
| CHEK1 | 5.9287 | 6.0252 | 6.1300 | +0.0965 | +0.2013 | no |
| ATR | 5.6368 | 5.7623 | 5.7309 | +0.1255 | +0.0941 | no |
| CDK2 | 6.8814 | 6.7783 | 6.8247 | −0.1031 | −0.0567 | no |
| CDC25B | 6.9388 | 6.7021 | 6.8919 | −0.2367 | −0.0469 | no |

⚠⚠ **THE DECLARED LIMIT IS LOAD-BEARING AND WAS WRITTEN BEFORE THE RUN: 293T carries SV40 large T and
adenoviral E1A, so RB and p53 are compromised and E2F is de-repressed. G1/S and G2/M transcripts may sit
AT CEILING, and A FLAT RESULT IS NOT EVIDENCE OF INDEPENDENCE.** With positive controls moving **6–8
log2 units** and the entire WEE1 axis moving **< 0.6**, the honest reading is that **this system does not
transmit the fusion's effect to the cell-cycle module at all** — most likely because the module is
already maximally de-repressed. **`K-52-E1` fires, and its informational content is close to zero.**
Confidence that the arm supports fusion-independence of the WEE1 axis: **0.10.**

⚠ **One sub-threshold signal reported rather than discarded: *CCNE1* rises +0.5375 under CIC::NUTM1 and
+0.5723 under CIC::DUX4 — the largest axis movement in the arm, concordant across BOTH fusion partners,
and the only gene to behave that way.** It is **below the pre-registered 1.00 bar and is NOT counted as
firing.** Read beside §5's 4/4 knockdown falls, it is **weakly concordant with *CCNE1* being a direct
fusion target in both a D1 and a D2 partner** — which is the one place this arm adds anything.
**`CCNE1` on this series belongs to the V1 lane; it is reported here for the WEE1-axis context and V1 is
cited for the CCNE1 read itself.**

---

## 7. Defects in THIS run — recorded, not fixed away (ADR-0025 §1)

Three implementation faults were found and corrected **in-session, before any WEE1 number was
interpreted.** They are recorded because a reader must know the first run's output was wrong.

1. ⚠⚠ **DEFECT-1, the serious one: Arm D-i was VOIDED BY MY OWN INDEXING BUG on the first run.**
   `GSE248116`'s counts matrix is indexed `ENSG00000000003_TSPAN6`, not by bare symbol. The
   positive-control sub-gate therefore reported *ETV4* / *ETV5* / *DUSP6* / *SPRY4* as **"NOT IN
   MATRIX"** and declared the whole arm void. **A void-on-a-bug is a false negative of exactly the class
   ADR-0034 exists to catch, and it would have silently removed the night's only real result.** Fixed by
   mapping on the symbol suffix after the last `_`, with duplicate symbols **summed at count level**
   (declared).
2. **DEFECT-2: floor F2 as declared is DEGENERATE on this matrix.** More than 10% of the 57,820 rows are
   all-zero, so the 10th percentile is exactly **0.0** and cannot discriminate. A second, clearly
   labelled floor (**F2b**, 10th percentile of expressed rows: 0.054–0.073) was added **and the declared
   one retained and printed**. No verdict turns on it — every axis gene sits far above both.
3. **DEFECT-3: `GPL17811` has NO gene-symbol column**, and the first run crashed with a `ParserError`
   because the platform file's `^PLATFORM` / `!platform_table_begin` lines are not comments. Symbols are
   now mapped **via Entrez ID taken from the DepMap column headers** (`WEE1 (7465)`) — an identifier this
   session already held, rather than one looked up elsewhere.

⚠ **A fourth, methodological, recorded against this sim's own pre-registration (ADR-0034): `K-52-E0` was
pre-registered in the lane summary as the ADEQUACY GATE and is called `K-52-G0` in the script**, because
the relay that produced Arm E arrived after pre-registration and needed an `E`. **The gate's content is
unchanged; only the label moved, and it is recorded rather than silently renamed.**

⚠ **And one about T3.** The movement bar (1.00 log2) was anchored on Sim 44's weakest confirmed positive
control (*DUSP6* −1.3808). In Arm E the positive controls came in at **6–8**, so relative to *that* arm
the bar is very permissive; in Arm D-i they came in at **1.4–1.5**, so it is tight. **The bar was not
changed between arms, and `WEE1` +0.909 / +0.914 fails it in both.** A reader who thinks 1.00 is the
wrong bar should note that **the direction, not the magnitude, is what §5d claims.**

---

## 8. Grounding

`openmed_ner.py --team v3-synthetic-lethality` → **exit 0, 146 rows** (`grounding.tsv`).
`WEE1` 0.944, `PKMYT1` 0.945 as `Gene_or_gene_product`. ⚠ **Coverage gaps recorded, no score invented:**
the tokeniser splits `cdc2-inhibitory` into `cdc2` + `inhibitory` and scores the latter as a gene
(0.918) — a **false positive**, and a reminder that **grounding is not fact-checking and is not tiering**.
This is the **fourth consecutive night** a bare-gene-symbol / compound-name coverage gap has been
recorded.

---

## 9. What this sim could NOT establish, and the next unsearched source (ADR-0026)

- **Whether WEE1 is a dependency on the CIC-DUX4 branch at all in a screen.** `n = 0` CRISPR.
  **Searched: DepMap 24Q4 CRISPR (all 1,178 lines enumerated). NOT searched: DepMap RNAi/Achilles legacy,
  Project Score (Sanger), PRISM repurposing.** `L-D1-CRISPR-N0` is **not closed; it is re-confirmed.**
- **Any WEE1-inhibitor × oxazaphosphorine experiment in this tumour class.** None exists in GDSC1 or
  GDSC2 **by construction** — both are **single-agent** screens and **structurally cannot measure a
  combination**. That is a property of the resource, not a null.
- **`TP53` mutation status joined to §4's `TP53` mRNA figure** — the single cheapest extension, not run.
- **`WEE1` protein or kinase activity anywhere.** Everything here is transcript or gene effect.
- **`n_patients` for `GSE248116`** — presumptively 2 from line provenance, **not established**; the
  series carries no patient identifier (a resource gap, not a zero).
- **`IB120`'s label beyond one provider.** **Searched: Cellosaurus (`numFound: 0` — a coverage gap, not
  a disagreement). NOT searched: Cell Model Passport, ATCC, DSMZ, the source publication's methods.**
- **PMIDs 40463157 and 41575738** (the GSE295624 series papers) — **UNREAD.**
- ⚠ **NEXT SOURCE, pre-registered and NOT run: `GSE248040`'s H3K27ac bigWigs at the *WEE1*, *PKMYT1* and
  *CCNE1* loci under `siCTRL` vs fusion knockdown in CDS1, by remote range read (ADR-0027 fingerprint,
  no sha256).** It would test whether §5d's **opposite-direction *WEE1* transcript response** has a
  matching **enhancer-acetylation** signature — i.e. whether the fusion suppresses *WEE1* through
  chromatin. **Its criterion must be written before the read**, and the series has **no DUX4 ChIP in the
  three primary tumours**, so fusion occupancy exists only in the two cell lines.

---

## 10. Source correlation — a limit the independence table cannot see

⚠⚠ **Carried from the V1 relay and APPLIED AGAINST THIS SIM'S OWN BEST PROVENANCE RESULT.**
**PMIDs 31329165, 35315355 and 40760094 share one senior author and laboratory (Okimoto, UCSF) and,
per their author lists, the same patient-derived model source (Kondo, NCC Tokyo). They are NOT three
independent providers.** And the same correlation **bites MANIFEST §3a**: `NCC-CDS1-X1-C1`,
`NCC-CDS1-X3-C1` and `NCC-CDS2-C1` are **all members of one laboratory's panel** (*"Part of: NCC sarcoma
cell line panel"*, Kondo, NCC Tokyo), and **Cellosaurus's label for them is itself derived from that
laboratory's publications** — so *"two independent providers agree"* is **weaker than it looks**: the
GEO submitter and Cellosaurus may both be downstream of one source.

⭐ **What survives that discount, and it is the part that matters: `IB120` is NOT in the NCC panel** (it
is not in Cellosaurus at all) **and comes from a different series and a different submitter.** So
**§5c's reproduction of the *WEE1*-up direction in `IB120` is the one genuinely cross-source leg of
§5d**, and it is why that finding is scored at 0.80 rather than lower.

---

## 11. EXTENSION F (post-hoc dispatch, PRE-REGISTERED BEFORE THE READ) — TP53 mutation STATUS vs WEE1-inhibitor response

**Why it exists.** Arm C (`K-52-C1`) found that the **only** gene in the whole panel clearing the
|rho| ≥ 0.20 bar against MK-1775 `LN_IC50` was **`TP53` mRNA (−0.2213, p 3.3e-9)**, and §4 recorded
that as **uninterpretable as p53 status** — mRNA abundance is not p53 function, and mutant p53 is
frequently stabilised and highly expressed. The orchestrator asked for the status join as a
pre-registered extension of arm C. `sim52_tp53_ext.py` SECTION 0 is that pre-registration; its three
classes, effect threshold, adequacy gate and the ADR-0034 check were written **before** the join was
read. Script `sim52_tp53_ext.py`, log `run_log_tp53_ext.txt`, output `sim52_tp53_ext_results.json`.

**Scope, binding on every sentence below.** This is a **pan-cancer** statement and nothing else.
**TP53 status in the index tumour class is NOT ESTABLISHED, and this join cannot establish it** — the
CIC-DUX4 branch contributes **n = 0** lines to the DepMap CRISPR matrix and **n = 1** contested line to
GDSC. Directness **P3** at best.

### 11.1 Classifier and its declared defect

| Class | Definition | Lines resource-wide |
|---|---|---|
| `hotspot` | `OmicsSomaticMutationsMatrixHotspot['TP53 (7157)'] ≥ 1` | **874** |
| `damaging` | not hotspot **and** `OmicsSomaticMutationsMatrixDamaging['TP53 (7157)'] ≥ 1` | **268** |
| `no-call` | neither | **787** |

⚠⚠ **`no-call` IS NOT "WILD-TYPE", and this was declared before the read, not discovered after it.**
Between them the two matrices capture known oncogenic hotspots and likely loss-of-function (nonsense /
frameshift / splice). A **non-hotspot missense that is neither** is scored `no-call` even though it may
be functionally null. `TP53` is the gene where that misclassification is **most** likely, because much
of its mutational burden is missense outside the canonical hotspot list. **The `no-call` group is
therefore contaminated with true mutants in an unknown proportion, which biases this test TOWARD THE
NULL.** A null result here is consequently the *weaker* of the two possible outcomes to defend, and is
reported as such rather than as a clean negative.

### 11.2 Result — `K-52-F1` **FIRES**

GDSC2, `LN_IC50`, one median value per line, join on `SANGER_MODEL_ID` → `SangerModelID` → `ModelID`
(the **only** declared key; no name-matching fallback, because name-matching is how a labelling error
enters — ADR-0032).

| Compound | `n_both` | `n_lines` / `n_patients` | hotspot (n, median) | damaging (n, median) | `no-call` (n, median) | hotspot − `no-call` | damaging − `no-call` |
|---|---|---|---|---|---|---|---|
| **MK-1775** | **956** | 956 / 956 | 488, +0.4349 | 147, +0.5823 | 321, +0.4268 | **+0.0081, p 0.344** | **+0.1556, p 0.612** |
| **"Wee1 Inhibitor"** | **946** | 946 / 946 | 483, +1.8254 | 145, +1.8318 | 318, +1.8361 | **−0.0107, p 0.657** | **−0.0043, p 0.287** |

**All three classes clear the adequacy gate T3 (n ≥ 30) in both compounds — so this is a real test, not
a resource gap.** **Not one of the four comparisons clears the 0.30 ln-unit effect bar, and not one
reaches p < 0.05 either.** The largest effect anywhere in the table is **+0.156 ln-units (~1.17× in
IC50) at p 0.61** — i.e. in the *resistant* direction and not remotely significant.

### 11.3 What this does to the night's position — the pre-registered reading (a)

**Both proposed biomarkers for this axis are now dead pan-cancer, on the same resource.** `K-52-C1`
killed the *CCNE1*-level bridge; `K-52-F1` kills the p53-deficiency bridge. **The `TP53` mRNA
correlation from arm C is NOT rescued by status** — the gene whose *transcript* was the single best
correlate in the panel shows **no response difference whatever by mutation class**, which is positive
evidence that the −0.2213 was tracking something other than p53 function (lineage, proliferation rate,
or mRNA-abundance confounding) and should not be read as a p53 signal. **Arm C's one apparent hit is
now affirmatively de-interpreted rather than merely flagged.**

⚠ **What this does NOT say.** It does **not** say p53 status is irrelevant to WEE1 biology — the
classical model is about checkpoint abrogation in a p53-deficient *context*, and a pooled pan-cancer
`LN_IC50` across 956 lines of ~30 lineages is a poor instrument for a context effect. It says the
status→monotherapy-potency **biomarker** does not hold at this resolution, with two multi-target
compounds, and with a `no-call` group biased toward the null.

⚠ **One oddity reported, not explained:** `n_patients` equals `n_lines` in both joins (956/956,
946/946), whereas the round-cell cohort has known multi-line patients (`PT-IAac7b`, `PT-NX1XUV`,
`PT-wGDMGe`). Those lines are DepMap-only and are not in GDSC, so the 1:1 mapping is a property of the
*joined* subset. Stated because an unexplained 1:1 is normally a join bug; here it is not.

### 11.4 Grounding, re-run after extension F

`scripts/openmed_ner.py --team v3-synthetic-lethality --text-file entities.txt --format tsv` →
**exit 0, 175 rows** (was 146 before the four extension-F sentences were added). New entities scored:
**`TP53` 0.934**, **`CDKN1A` 0.931**, **`PKMYT1` 0.944–0.953**, **`WEE1` 0.929–0.950**,
**`LY2880070` 0.944** and **`gemcitabine` 0.941** (both `Simple_chemical`,
`oncology_detection_superclinical`). **No score was invented and nothing was re-scored by hand.**

⚠ **Two tokenisation defects recorded, neither fixed away:**

1. An entity span that **contains a newline** (`"WEE1\nPKMYT1"`, scored 0.906 and 0.944) is emitted as
   a span crossing the line break, which **breaks the TSV row structure** — the gene name lands in
   column 1 where the model name belongs. Visible in `grounding.tsv` as rows beginning `CDKN1A`,
   `PKMYT1`, `Cyclin E1`. The underlying scores are real; the row framing is not.
2. `genome_detection_bioclinical` scored **`"TP53 hotspot"` as a single GENE/PROTEIN span (0.816)** —
   a two-token overreach, where `protein_detection_pubmed` correctly scored `TP53` alone at 0.934.

**This is the fifth consecutive night on which a bare-symbol / compound-name / tokenisation gap has
been recorded in this tool.** Grounding is **not** fact-checking and **not** tiering (CLAUDE.md §5);
these scores say the strings are recognised biomedical entities, nothing more.
