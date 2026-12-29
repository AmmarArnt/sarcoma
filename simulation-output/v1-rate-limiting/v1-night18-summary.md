# V1 — Rate Limiting · Night 18 (2026-12-29)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation, and NOT about any individual.** The unit of analysis is a **disease
> phenotype** (`SCOPE.md`, normative). Nothing here assesses anyone's concurrent regimen, produces a dose,
> frames any compound as helping / neutral / harmful **for a person**, or tells anyone to start, stop,
> delay, substitute, sequence or time anything.
>
> **This file does NOT supersede `v1-summary-v6.md` or any `v1-summary-v*.md`** — those are prior-run
> baselines, preserved and not rewritten (ADR-0025 §1). This is a **single-lane night, not a run**.
>
> **Driver status: UNRESOLVED and a coin flip** — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**,
> overlapping 90% CIs (Sim 13). Nothing below implies a settled driver in either direction.

**Confidence: medium — one pre-registered kill criterion fired decisively on a second independent data
provider, and the night's two literature leads both came back weaker than their titles.**

**What this covers:** the `CCND2` driver-independence question (Sim 47, five arms), the `UBE3A`
literature item tested against three matrices, the phenotype-lens (BLUNT/PROTECT/UNTOUCHED) audit of the
V1 compound tier, and the `L-V1-POLII-THROTTLE` selectivity verification left unmet from night 16.
**What it deliberately excludes:** any drug-sensitivity leg (`L-V1-CDK-GDSC-GATE` is **still not
executed**, a third consecutive night, and `K-41-E0`'s `n_both ≥ 8` bar was **not lowered**); any protein,
activity or surface measurement; the osteosarcoma microbiota item, which is host-biology/V4 territory.

---

## 0. The one-paragraph answer

**The best-specified open V1 question is answered, and the answer is the opposite of the attractive one.**
`CCND2` is **not** a driver-independent branch elevation. On **GSE248116** — a second, independent
knockdown provider, two different lines (`CDS1`, `CDS2`), two different siRNAs, a different laboratory,
RNA-seq rather than an array — **`CCND2` falls in 4 of 4 knockdown contrasts, median −1.2532**, with the
action gate passed **first** and `CCND2` deliberately **excluded** from that gate. The elevation itself is
*more* robust than it was: it **replicates in 14 CIC-DUX4 primary tumours** with complete separation
(Δ **+2.6274**, CIC median **9.8525** above the comparator **maximum 8.3135**) and **reproduces to 0.0001**
in a third resource. So `CCND2` is a **downstream, fusion-driven elevation — not an independent throttle**,
which makes it **driver-contingent** (informative under D1, unexplained under D4) and demotes it as a V1
target rationale. Tonight's headline literature item, **`UBE3A`**, came back **driver-contingent,
genetic-only, and invisible to every resource this lane can reach**: not branch-enriched (0/3 above the
Ewing maximum), **lower** on the CIC side in primary models, unmoved by driver knockdown in **both**
providers, and a dependency in **0 of 27** Ewing CRISPR lines where the same read returns `BRD4` **−0.95
in 27/27**. And **the phenotype lens produced the sharpest hazard datum in the V1 tier's history**:
**PMID 12097302 — dietary curcumin inhibited cyclophosphamide-induced tumour regression *in vivo*.** That
is a **direct BLUNT observation on the alkylator limb**, in an animal, against the drug class this
phenotype demonstrably responds to.

---

## 1. The pre-registered computation — Sim 47, `CCND2` driver-independence

Full numbers, all three recorded defects and the honest limitations:
`/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims/47-ccnd2-driver-independence/RESULTS.md`.
**Every free choice and every kill criterion is declared in the script docstring before the computation**
(ADR-0030) — estimator, all eight free choices, the pseudocount as part of the contrast statistic, both
detection floors, and the saturation probe.

### 1a. The collision, and the three hypotheses declared before the run

`CCND2` is above the Ewing **maximum** in all 3 DepMap CIC-DUX4 lines (Sim 41, night 16) yet **does not
fall** on CIC-DUX4 knockdown in `IB120` (**+0.0926**, Sim 44, night 17 — **say "4 of 5", never "5 of 5"**).
Either **(a)** the elevation is driver-independent, **(b)** the knockdown arm is underpowered or the array
saturates, or **(c)** the two observations measure different things.

### 1b. Outcomes

| Criterion | Pre-registered statement | Outcome |
|---|---|---|
| `K-47-A0` | adequacy, evaluated **first**: coverage + 14/7 groups + housekeeping ≤1/5 + reproduce Sim 44's tissue *HLA-B*/*NLRC5* to 0.001 | **PASS** (after defect D-47-1) |
| `K-47-A1` | `CCND2` tissue replication, three declared outcomes | **`c_REPLICATES`** — Δ **+2.6274**, above the comparator maximum, Cliff's δ 0.9592 |
| `K-47-B0` | reproduce Sim 44's five `K-44-D0` values to 0.001 | **PASS, 5/5 to 0.0000** |
| `K-47-B1` | `CCND2` driver-independence in `IB120` | **`SURVIVES_THIS_NIGHT`** — then killed by arm E |
| `K-47-C0` | `UBE3A` present + pan-essential sign control ≤ −1.0 | **PASS** (3/3 controls) |
| `K-47-C1` | `UBE3A` branch-**enrichment** reading, scope-limited | **`SURVIVES` on the letter; substantively NOT enriched** (defect D-47-3) |
| `K-47-E0` | GSE248116 action gate, **4 non-`CCND2`** targets, ≥3 of 4 fall | **PASS** — 3/4, **0/3** housekeeping movers |
| **`K-47-E1`** | **`CCND2` falls in ≥3 of 4 contrasts on a SECOND provider ⇒ driver-independence KILLED** | **🔴 FIRES — 4 of 4, median −1.2532** |
| `K-47-E2` | exploratory p300-degrader arm, **no bar set in advance** | reported; **no dissociation found** |
| `K-47-F0` | GSE165032 entity control, *ETV4* higher on the CIC side | **PASS** — +10.1975 |
| `K-47-F1` | `CCND2` elevated on the CIC side in the third resource | **`AGREES`** — **+1.1001** vs Sim 29's published **+1.10** |

### 1c. What the result actually is

**Hypothesis (a) is dead. `CCND2`'s elevation is driver-DEPENDENT.** Three perturbations in three
laboratories agree: CIC-DUX4 siRNA **−1.2532** (CDS1+CDS2), a p300 **degrader** **−1.6797** (CDS2), and
Sim 34's p300/CBP bromodomain **inhibitor** **−1.833** (a different line, night 11). `IB120`'s +0.0926 is
the **discordant observation, not the biology** — and saturation was excluded inside arm B itself
(`CCND2`'s empty-vector median **7.7677** sits below the top-decile cut **9.0894**, and *SPRY4* fell
−2.7973 from a **lower** baseline of 7.4333). **Hypothesis (c) is what survives alongside (a)'s death.**

**This demotes `CCND2` as a V1 rationale.** A node that collapses when the driver is removed is
**downstream of the throttle, not the throttle** — it is a *read-out* of fusion activity, not an
independent point of control, and V1's premise is control of transcriptional amplitude.

### 1d. ⚠ A post-hoc check, disclosed as not pre-registered, that could have overturned the kill

The red-team pass flagged that *ACTB* (**−0.4381**) and *GAPDH* (**−0.9291**) both drift down in arm E,
and that `CCND2`'s −1.2532 is only ~0.32 beyond *GAPDH*. So I computed the **genome-wide** distribution of
the same contrast statistic (genes with control CPM ≥ 10): medians **−0.0990 / −0.0824 / +0.0300 /
+0.0250**. **The transcriptome as a whole does not drift down** — the *ACTB*/*GAPDH* movement is
gene-specific, and the kill is not a normalisation artefact. But the refinement is honest: by genome-wide
percentile `CCND2` sits at **6.24 / 13.22 / 3.02 / 3.07** — three of four in the bottom ~6%, **one
(CDS1/KDS, −0.7465) at the 13th percentile, a fall but an unremarkable one. A clear result, not an
overwhelming one**, which is why confidence is **0.85** and not higher.

### 1e. Four things in the tissue panel nobody asked for

1. ***POLE* +5.4183, Cliff's δ 1.0, complete separation.** Night 16 **explicitly excluded `POLE`** from
   `L-V1-CDK-BRANCH-RESISTANCE` because it had not been measured. **It is now measured, in primary
   tissue.** This bears on `CASE-BASELINE.md` §1, where POLE upregulation / repair-proficiency in
   CIC::DUX4 (PMID **40542203**) is the mechanism the index phenotype's chemo-response runs *against*.
   ⚠ **A V2 / DDR datum, flagged not claimed.**
2. ***CDK4* +1.0745 above the comparator maximum in TISSUE, against −0.6083 and 0/3 above the Ewing
   median in LINES — the two resources disagree in sign.** Comparator and assay both differ; a discordance
   to record, not a correction of either.
3. ***RB1* −1.0023, Cliff's δ −0.8980** — night 16 **weakened** `RB1`-lower as a branch claim; it gains a
   tissue leg here, against a different comparator. The only one of night 16's two weakened facts to do so.
4. ***CDK6* −0.2881, and NOT at the floor** (3.1620 vs floor 2.1546). Night 16 found `CDK6`-at-floor
   describes round-cell sarcoma generally. This neither confirms nor refutes that; it is a third reading.

### 1f. The confound, declared before the run and binding

**Arm A's comparator is 7 EWSR1-NFATc2 primary tumours on an array. Sim 41's was 24 DepMap Ewing cell
lines on RNA-seq. There is no EWSR1-FLI1 arm in GSE60740.** Comparator *and* assay change at once. **A
positive replication under a changed comparator is weaker than it looks, exactly as night 17 held a
negative one to be** (`L-V4-CD276-BRANCH-ENRICHED`, demoted when Δ +2.58 became +0.3165). The symmetry is
deliberate: the same discount applies when the result goes this lane's way.

### 1g. Three defects in this run, recorded not quietly fixed (ADR-0025 §1)

- **D-47-1** — the reproduction gate **FAILED** on first execution (`NLRC5` −0.0068 vs Sim 44's −1.9603).
  ADR-0030 requires checking the two runs computed the **same quantity** first. **They did not**: this run
  used Entrez **260436**, which GPL17811 itself describes as *"follicular dendritic cell secreted protein"*.
  `NLRC5` is **84166**. **Sim 44's figure is NOT challenged — the bug was mine.** Re-execution reproduces
  both anchors to **0.0000**.
- **D-47-2** — **`POLR2A` has no column in the DepMap 24Q4 CRISPR matrix.** A **resource gap, never a
  zero and never "POLR2A is not essential"** (ADR-0026). The sign control was widened to three present
  pan-essentials, all of which pass.
- **D-47-3** — **`K-47-C1`'s bar was too weak to discriminate.** "Above the Ewing median in ≥2 of 3"
  returns `SURVIVES` on a margin of +0.2858 lying entirely inside the Ewing range. **The bar is NOT
  retrospectively moved**; the criterion is reported as it fired and the substance against it.

---

## 2. `UBE3A` — tonight's on-target literature item, tested against data on disk

**The source:** *UBE3A functions as a transcriptional coactivator essential for CIC::DUX4 sarcoma
biology*, Front Oncol 2026-12-29, DOI `10.3389/fonc.2026.1985680`, **PMID 43246215** — full text read
live this session. It is a **Brief Research Report**.

### 2a. What the paper does and does not establish (read, not summarised from the scan)

| | |
|---|---|
| **Association** | co-IP, PLA and IP-MS place UBE3A with the CIC::DUX4 **protein** in `NCC-CDS1-X1-C1` and `NCC-CDS2-C1`; **absent in four wild-type-*CIC* lines** (A673, U2OS, Yamato-SS, MCF-7) |
| **Fusion-dependence** | **NOT established — there is no CIC::DUX4 depletion or rescue arm**, and fusion-negative CIC-like contexts were never tested |
| **"Essential"** | **stronger than the data**: one siRNA reagent, 10 nM, 48 h, **no rescue, no knockout, no second reagent, no animal model**, viability by 4-hour alamarBlue dye reduction |
| **Selectivity** | rests on supplementary figure S11B, **which could not be read** |
| **Pharmacology** | **none — genetic-only, feasibility F5.** No UBE3A inhibitor found; ChEMBL, patents and bioRxiv **NOT SEARCHED** |
| **Tier / Directness** | `Preclinical-Cell` · **P0-for-D1 only**, i.e. **driver-contingent**. **ADR-0029 checked, not assumed: it is NOT fusion-agnostic** |

### 2b. What this lane computed against it — and the resource, not the paper, is the limit

| Read | Result |
|---|---|
| DepMap 24Q4 expression branch split | **+0.2858**; **3/3 above the Ewing median but 0/3 above the Ewing MAXIMUM** — entirely inside the Ewing range (compare `CCND2` +4.95 and `CCNE1` +2.28, both 3/3 above the maximum) |
| GSE165032 primary models | **−0.4737 — LOWER on the CIC side**, i.e. the other way |
| `IB120` driver knockdown | **+0.1159 — does not move** |
| GSE248116 driver knockdown | **+0.1424**, all four contrasts between +0.126 and +0.404 — **does not move** |
| p300 degrader | **+0.1480 — does not move** |
| **CRISPR, 27 Ewing lines (EWING-PROXY P1)** | **median gene effect −0.0757; a dependency in 0 of 27 lines** (range −0.4291..+0.3539) |
| Same read, positive controls | `BRD4` **−0.9514 in 27/27** · `CDK9` **−1.5709 in 27/27** · `POLR2B` −2.5166 · `SNRPD1` −2.7299 — **the read finds transcription-machinery dependencies when they exist** |

**So `UBE3A` is NOT branch-enriched, and this lane cannot find it by looking at branch expression.**

### 2c. ⚠ What this does NOT establish, stated as strongly as the result

**None of this refutes the paper.** Four reasons, and each makes the *resource* the limit:

1. **A coactivator can be an essential dependency at constant expression. Expression is not dependency** —
   declared before the run.
2. **`n_both` on the CIC-DUX4 branch is 0** (`L-D1-CRISPR-N0`, 0.99). The claim is **CIC-specific**; the
   only functional read available is an **Ewing proxy**, a different branch.
3. The paper's mechanism is **protein–protein**. A protein-interaction dependency is **invisible to a
   transcript matrix by construction.**
4. The paper's own perturbation is thin (§2a), so "essential" is weakly supported on its own terms.

**What the arm does establish is the shape of the next experiment:** if UBE3A matters here, the dependency
is **fusion-specific**, and only a **CRISPR or degrader arm in a CIC-DUX4 line** would show it. That is a
wet experiment and is named as such.

### 2d. `L-V1-POLII-THROTTLE` — the selectivity claim left unmet from night 16, now verified

**PMID 42302177 resolves and the claim is in it, but narrower than its own abstract's word "selective".**
*Targeting CIC::DUX4 sarcoma with Minnelide in a dual recombinase-initiated genetically engineered mouse
model*, **J Clin Invest 2026**, DOI `10.1172/JCI202218`, PMC13367964 — read live.

- **The 160-compound screen had NO comparator** (3 CDS lines only, 1–1000 nM, 72 h). "Selective" comes
  from a follow-up against **three** comparators — A-673 (Ewing), Rh-4 (fusion-positive RMS), wild-type
  mouse fibroblasts — at 0–200 nM / 48 h, **with no IC50 and no fold-window given in readable text**.
- **Sensitivity varies by line** (X1C1 needed 70 nM against 25 nM).
- *In vivo*: marked response in **39% and 52%** of dFLEx GEMM mice at two doses vs **23%** for
  doxorubicin — **single agent, split responder pattern, no VDC/IE combination tested.**
- **The register's kill criterion has not fired, but neither has it been tested at power.**
- **Toxicity, carried from night 16 and `[VERIFY]`:** grade ≥3 in **69%**, neutropenia 38%, two
  concentration-linked severe cerebellar toxicities.
- **Trial status, verified live:** `NCT05566834` (gastric) is **COMPLETED** (2024-11-15) although the
  paper calls it ongoing; `NCT05166616` (EGFR-mutant NSCLC) is **ACTIVE_NOT_RECRUITING`. **No sarcoma
  Minnelide trial was searched for** — recorded as NOT SEARCHED.

**Recommendation: keep `L-V1-POLII-THROTTLE` at 0.30 and do NOT raise it.** The `[VERIFY]` on the
selectivity claim is **discharged as "the claim exists and is weakly supported"**, which is not the same
as corroborated. **Driver-contingent (P0 for D1 only); D2 untested; under D4 the Ewing comparator was the
*less* sensitive line.**

---

## 3. The phenotype lens — BLUNT / PROTECT / UNTOUCHED, per lead

**The subtype is the chemo-responsive one: >95% necrosis to first-line VDC/IE and a complete radiographic
response of relapsed lung nodules to four cycles of ifosfamide — repair-proficient. That response is the
thing being studied, so it is also the thing not to break.** A lead that would blunt it is reported as a
**HAZARD however good its mechanism looks.** `UNTOUCHED*` below means **no blunting route found and no
direct test** — absence of evidence, which is a coverage state. **Normal-tissue protection is never
counted as PROTECT.**

| Compound / node | Alkylator limb (CP / IFO) | Other limbs (DOX / VCR / ETO) | Basis |
|---|---|---|---|
| **Curcumin ± piperine** | **🔴 BLUNT — direct, *in vivo*** | DOX **BLUNT** (in vitro) | **PMID 12097302**: dietary curcumin **inhibited cyclophosphamide-induced tumour regression *in vivo*** and blocked mechlorethamine and doxorubicin apoptosis in vitro |
| **Ascorbate, oral/supplemental** | BLUNT (candidate), mechanism only | DOX BLUNT in vivo; VCR BLUNT in vitro | PMID 18829561; **no alkylator tested** |
| **Ascorbate, IV** | `UNTOUCHED*` | `UNTOUCHED*` | nothing found with the backbone |
| **EGCG / green tea extract** | `UNTOUCHED*`, with a BLUNT (candidate) arm via NRF2 | VCR PROTECT (candidate), 2 mouse models; DOX PROTECT (candidate) in vitro | weak and mixed; see §3a for the **exposure** hazard, which is the separate and better-evidenced one |
| **Thymoquinone** | `UNTOUCHED*` | DOX PROTECT (candidate) | **CYP2C9 (IC50 0.5 µM), NOT CYP3A4 (25.2 µM)** — PMID 29989011, the ~50× the Era-A files had backwards. Little route to CP, since CYP2C9 showed no correlation with 4-hydroxylation (PMID 12684728) |
| **Sulforaphane** | **BLUNT (candidate)**, mechanism only | DOX **PROTECT (candidate)**, 2 rodent breast models | **the class mechanism and the compound data conflict** |
| **N-acetylcysteine** | BLUNT (candidate) | DOX BLUNT (candidate) | GSH depletion by BSO **sensitised** cells to doxorubicin and cyclophosphamide (PMID 37917375). The NAC-metastasis papers (**24477002** Sayin, lung-cancer progression; **26446958** Le Gal, melanoma metastasis) are a **separate** harm axis |
| **Vitamin D** | `UNTOUCHED*` | `UNTOUCHED*` | induces CYP3A4 and MDR1 in vitro |
| **Selenium** | `UNTOUCHED*` | `UNTOUCHED*` | **sign unresolved**; narrow window |
| **Omega-3** | `UNTOUCHED*` | `UNTOUCHED*` | conflicting: single-arm FEC trial leans PROTECT (19920822); fish-oil 16:4(n-3) **neutralised chemotherapy in mice** (26181186) |
| **Nrf2 / HO-1 modulation** (the GIST item) | **UP ⇒ BLUNT (pathway-level hazard)** · **DOWN / HSP90i ⇒ sensitising** | — | Nrf2 is a resistance determinant for DOX, ETO and CP (29621903, 42704985, 37528446) and drives **ALDH3A1** (34321315); ALDH detoxifies oxazaphosphorines |
| **`CCND2` / cell-cycle (Sim 47)** | **UNTOUCHED** | **UNTOUCHED** | a transcript measurement; no pharmacology attached, nothing administered |
| **`UBE3A`** | **UNEXAMINED** | **UNEXAMINED** | genetic-only, no pharmacological handle exists to examine |
| **Minnelide / triptolide** | **UNEXAMINED** | **UNEXAMINED** | **no VDC/IE combination was tested in PMID 42302177** — and a Pol II poison plus two Topo-II agents is exactly the combination nobody has data on |

**⚠ The GIST paper's transfer is weak and must be stated with the result:** different sarcoma (GIST, P2),
different drug class (a TKI, **not an alkylator**), **no DNA-damaging agent tested at all**. For the
alkylator question it sits at **P4, pathway-inferred**. Its authors say ferroptosis-dependence of the
imatinib effect *"remains to be formally established."* A side effect worth flagging: **HSP90 knockdown
lowers P-gp**, so exposure to P-gp substrates (vincristine, doxorubicin, etoposide) could rise in tumour
**and in normal tissue**.

**⚠ And the deciding observation is unmeasured:** this tumour's **NRF2 / ALDH / CYP3A5 state** has never
been measured, so every BLUNT/PROTECT call above is **mechanism-predicted, not measured**.

### 3a. The worked example for the whole axis: `L-V1-POLYPHENOL-EXPOSURE-DROP`

**Call: 🔴 BLUNT — and it is the clearest hazard example in the project, in the specific sense that it is
the only one demonstrated in HUMANS.** PMID **43009441** (*Clin Pharmacol Ther* 2026): 833 mg/day green
tea extract **halved** pazopanib exposure — AUC₀₋t GMR **0.53 (90% CI 0.41–0.68)**, AUC₀₋∞ **0.57
(0.44–0.74)**, Cmax **0.44 (0.30–0.64)**, t½ **1.12 (1.05–1.20)**; the CIs exclude 1.0 on all three
exposure measures. **"Halved" is accurate and conservative — Cmax fell by more than half.**

**Has sixteen nights of work changed the call? Yes — in both directions, and the net is: the direction is
more firmly established and its transfer to THIS phenotype is more firmly bounded.**

| | Night 15 (when the row opened) | Tonight |
|---|---|---|
| Is the exposure-lowering class real in humans? | one study | **confirmed and widened — seven human PK studies** (43009441, 24419562, 29480324, 35678032, 37639334, 35594703, 39748104); a review of clinical studies found **72% of analyses showed decreased exposure** |
| Mechanism | suspected absorption | **named — intestinal OATP1A2/2B1 uptake inhibition** (V2, night 16). **Half-life is unchanged in nearly every study**, which points at reduced *input* |
| Transfer to the VDC/IE backbone | priced at 0.20 | **lower, ~0.10 or below** — *an input-side mechanism cannot lower the exposure of an injected drug*, and **two transporter routes exist for IV agents and NEITHER lowers tumour exposure**: inhibiting hepatic OATP uptake of doxorubicin points to **higher** plasma exposure, and inhibiting hOCT2 renal uptake of ifosfamide (PMID 21077648) points to **lower toxicity** |
| The one cell still open | "IV-only, therefore bounded" | **still open, and still not closed**: **oral etoposide IS used in relapsed Ewing sarcoma** (PMID 39713774) and oral metronomic cyclophosphamide exists (32658380, 31242978). But **no paper shows etoposide is an OATP1A2/2B1 substrate**, and **cyclophosphamide did not interact with OATs or OCT2** in a transfected-cell panel (21077648) |
| Species transfer | unexamined | **rodent signs do not predict human signs** — rosuvastatin **rose** in rats and **fell ~20%** in humans; fexofenadine **rose** with piperine (+68%) and **fell ~70%** with green tea |

**So the row is simultaneously stronger as a direction and weaker as a transfer, and both halves must be
quoted together.** The hazard it names is real, human, and in a **sarcoma-indicated agent** — and the
mechanism that makes it real is the one least likely to touch five intravenous drugs.

### 3b. The project's standing statement, tested rather than repeated — and it needs amending

The V1 lane's standing finding is *"after six runs there is still no human study of any V1 compound with
any of the five backbone agents."* **As written it is false.** Human studies exist — **none in sarcoma,
none measuring backbone exposure or a sarcoma tumour response**:

- a **141-patient curcumin–vincristine RCT** in paediatric ALL (PMID **40000988**);
- a **nano-curcumin–doxorubicin RCT** (PMID **39223927**);
- an **EGCG–etoposide phase I** (PMID **24444526**);
- **SWOG S0221, n = 1,134** — antioxidant-supplement use with cyclophosphamide + doxorubicin, adjusted
  **HR for recurrence 1.41 (0.98–2.04; p = 0.06)**;
- a Shanghai cohort with the **opposite sign** (PMID **21177425**).

**Proposed amendment, for the orchestrator to apply rather than this lane:** *"No human study has measured
backbone-agent **exposure** or **sarcoma tumour response** with any V1 compound."* That is true, is the
claim the lane actually needs, and does not overstate the gap.

### 3c. Piperine against the backbone — direction per agent **and per enzyme**, as published pharmacology

**This is published pharmacology. It is not an assessment of anyone's regimen** (`SCOPE.md`). ▲ = the
inhibition raises the quantity named; ▼ = lowers it. **Ifosfamide and cyclophosphamide are CYP-activated
prodrugs, so an inhibitor of the activating enzyme and an inhibitor of a clearance enzyme point in
OPPOSITE directions and are not collapsed here.**

| Agent | Enzyme / route | Direction | Human anchor |
|---|---|---|---|
| **Ifosfamide** | CYP3A4/5 **activation** | **▼ active drug** | ketoconazole **reduced** 4-hydroxyifosfamide in 16 patients (PMID **11503007**) |
| | dechloroethylation (inactivation + neurotoxic chloroacetaldehyde) | ▼ toxic metabolite, in vitro | ketoconazole **did not** change it in the same crossover |
| | CYP2B6 activation | ▼ active drug | **piperine is not a CYP2B6 inhibitor in vitro; curcumin is** (IC50 24.5 µM) |
| | chronic PXR **induction** | **▲ clearance — OPPOSITE SIGN to acute inhibition** | rat data (22927137); rifampin analogue +102% clearance |
| **Cyclophosphamide** | CYP2B6 activation (major) | ▼ active drug | curcuminoid route only; **no piperine route in vitro** |
| | CYP3A4 dechloroethylation (≥95%) | ▼ inactivation — **direction ambiguous** | |
| **Vincristine** | **CYP3A5 ≫ 3A4** | ▲ exposure | **piperine is 5–7× more potent on 3A4 than 3A5**, so the effect should sit in **CYP3A5 non-expressers** — `Theoretical` |
| | P-gp | ▲ exposure | fexofenadine probe **+68%** (PMID **27981349**) |
| **Etoposide** | CYP3A / P-gp | ▲ exposure, **route-dependent** | rat: curcumin raised **oral** exposure and left **IV unchanged** (PMID **21506134**); ketoconazole +20% oral AUC in humans |
| **Doxorubicin** | P-gp | ▲ **tissue** distribution | mouse IP piperine left plasma unchanged but raised liver/kidney partitioning (PMID **29414892**) |
| | OATP1A/1B hepatic uptake | ▲ plasma AUC | mouse knockouts, 1.3–1.7× (**24554572**, **27777271**) |

**The one human experiment on the alkylator limb points toward LESS active ifosfamide, not a safer drug.**
And **human probe data for piperine are discordant**: a midazolam **null** at 4 g curcuminoids + 24 mg
piperine against a fexofenadine **+68%** — and in the null study unconjugated piperine stayed **below its
0.6 µM assay threshold**, which is **3.5–128× below** the 2.12–77 µM in-vitro CYP3A4 range.

**Concentration mismatch, the headline one:** curcumin's 1 µM in-vitro effect concentration is **~26–150×
above best-formulation free curcumin** (PMID **40487425**) and **≥ ~500× above typical**. **V1's curcumin
mechanism and the curcumin blunting concern fail the SAME exposure test** — which is the honest and
slightly uncomfortable symmetry.

**The Shoba 1998 caveat, reproduced verbatim from `docs/05-attack-vectors.md` as required**, per
`simulation-output/v1-rate-limiting/n18/bioavailability.md` §3, where it was checked character for
character against that file.

**Harm counter-examples, load-bearing and not boilerplate:** ATBC (**8127329**) and CARET (**8602180**,
RR **1.28**, 1.04–1.57) beta-carotene; SELECT vitamin E; selenium's narrow window; the NAC-metastasis
literature; and SWOG S0221's antioxidant cohort.

---

## 4. Ranked candidates

Ranked on **tier × confidence × feasibility**, with the **fourth axis** (phenotype lens) shown as its own
column — **a BLUNT row ranked on its mechanism with the hazard in a footnote is a defect of the same class
as quoting a CRISPR number without its assay**, so the column is not a footnote.

| # | Candidate | Tier · Directness | Feasibility | **Phenotype lens** | Driver | Note |
|---|---|---|---|---|---|---|
| 1 | **BETi / BRD4** | `Preclinical-Cell` · **P1 (Ewing proxy)** | **F3** | **UNTOUCHED** | **fusion-agnostic (checked)** | **The only V1 cell-cycle/transcription node with a dependency leg that holds: `BRD4` −0.9514 in 27/27 Ewing CRISPR lines (Sim 47 §8d).** ⚠ **Ewing-proxy P1 — `n_both` on the CIC branch = 0** |
| 2 | **CDK9 (± CDK2) co-targeting** | `Preclinical-Cell` · **branch-direct** | **F3** (BTX-A51 / `NCT06414434`, PHASE1, ACTIVE_NOT_RECRUITING) | **UNTOUCHED** | **driver-contingent** | `CDK9` **−1.5709 in 27/27**; PMID **42972022** reports CDK2+CDK9 in CIC::DUX4 **and** CIC::NUTM1 patient-derived models. ⚠ **Branch-PRESENT, not branch-ENRICHED** (`CDK2` 3/3 below the Ewing median) |
| 3 | **CDK4/6i** | `Preclinical-Cell` · **P1/P3** | **F2** (perishable; re-verified night 15) | **UNTOUCHED** | **UNMEASURED on the CIC branch — not "driver-robust"** | ⚠ **`CASE-BASELINE.md` §4: aimed at the chemo-sensitive BULK, not the persister reservoir** — the part of the disease already being handled. `CDK4` −1.4715 / 24-27 is **Ewing-proxy**. ⚠ **Attrition R-reason: not applicable — no CIC program closed; the gap is R0 never-built** |
| 4 | **`CCND2` / cyclin-E axis as a branch MARKER** | `Preclinical-Cell` | — | **UNTOUCHED** | **driver-contingent** | **DEMOTED TONIGHT from "possible independent node" to "downstream read-out"** — `K-47-E1` fired. Still a **real and now triply-replicated branch difference**; no longer a rationale for a V1 target |
| 5 | **`UBE3A`** | `Preclinical-Cell` · **P0-for-D1 only** | **F5 — concept-only, genetic-only, no inhibitor found** | **UNEXAMINED** | **driver-contingent; NOT fusion-agnostic (checked)** | Not branch-enriched, unmoved by knockdown in two providers, **0/27 Ewing dependency**. **The paper is not refuted — the resource is the limit** |
| 6 | **Minnelide / triptolide** | `Clinical-Trial` (safety) · selectivity claim **weakly supported, now read** | **F3/F4** | **UNEXAMINED — no VDC/IE combination tested** | **driver-contingent (P0 for D1 only)** | grade ≥3 in **69%**, two severe cerebellar toxicities; screen had **no comparator** |
| — | **Curcumin ± piperine** | `Preclinical-Animal` for the **hazard** | — | **🔴 BLUNT (alkylator, in vivo)** | fusion-agnostic | **Reported as a HAZARD, not as a candidate.** PMID 12097302 |
| — | **Green tea extract / EGCG** | `Clinical-Trial` (human PK) for the **hazard** | — | **🔴 BLUNT (exposure)** | fusion-agnostic | **Reported as a HAZARD.** §3a |
| — | **Dietary Nrf2 activators as a class** | `Mechanistic` | — | **BLUNT (candidate)** | fusion-agnostic | sulforaphane, curcumin, EGCG, quercetin. ⚠ **class membership `[VERIFY]`; the compound-level data conflict with the class mechanism** |

---

## 5. Cross-Vector Flags

| Flag | To | Why |
|---|---|---|
| ***POLE* +5.4183, complete separation, Cliff's δ 1.0, in 14 CIC-DUX4 primary tumours** | **V2 (and `chemosensitivity-ddr-cellstate-layer.md`)** | Night 16 excluded `POLE` for want of a measurement; it is now measured **in tissue**. Bears directly on `CASE-BASELINE.md` §1's repair-proficiency mechanism (PMID 40542203). **A DDR datum found in a V1 run — flagged, not claimed** |
| **The exposure-LOWERING interaction class** | **V2** (`L-V2-INTERACTION-AXIS-GAP`) | V1 and V2 reached it independently on **one** night. **Still one night with two routes, not two nights.** The checklist amendment is a `.claude/` edit and is **not applied by this lane** |
| **Nrf2 / HO-1 / ALDH3A1 as a BLUNT axis** | **V2** | V2 owns antioxidants; the BLUNT direction against the **alkylator** limb is where this axis bites and V2's `L-V2-GPX4-ANTIOXIDANT-INVERSION` is the adjacent row. **The lipophilic/hydrophilic axis and the Nrf2 axis are different mechanisms and should not be merged** |
| **`UBE3A` is V3's by MODALITY, V1's by MECHANISM** | **V3** | A transcriptional coactivator is a rate-limiting amplitude node (V1's class, like BRD4/p300), but any handle on it would be a degrader/PROTAC (V3's class). **F5 either way** |
| **HSP90 inhibition lowers P-gp** | **V2, V4** | Raises exposure to three backbone P-gp substrates **in tumour and in normal tissue** — a tolerability axis, so `host-biology-modifier-layer.md` |
| **`BRD4` 27/27 and `CDK9` 27/27 vs `EP300` 6/27 and `CREBBP` 0/27** | **V3** | V3's p300/CBP thread rests on a node that is a dependency in **6 of 27** Ewing lines where BRD4 is 27/27. **Ewing-proxy P1, `n_both` = 0 on the CIC branch** — a ranking observation, not a refutation |

---

## 6. Forward Hypotheses

### `[Forward Hypothesis] FH-18.1 — `CCND2`'s fall is a cell-cycle-exit read-out, not a CIC-DUX4 target response`

**Statement.** `CCND2` falls under CIC-DUX4 knockdown, p300 degradation **and** p300/CBP bromodomain
inhibition (−1.2532 / −1.6797 / −1.833, three laboratories) because all three stop the cells cycling —
not because `CCND2` is a direct transcriptional target of the fusion.

**Mechanistic basis.** D-type cyclins are growth-factor-responsive and fall on proliferative arrest
regardless of the arresting signal. Tonight's genome-wide check shows `CCND2` sits at the **6.24 / 13.22 /
3.02 / 3.07** percentile of the expressed transcriptome — **a real fall, but not an outlier**, and the
13th-percentile contrast is weak. Meanwhile `CCND2` is the **only** branch-elevated gene that failed to
fall in `IB120` while `CCNE1` (−2.6178) and `POLE` (−4.9904) fell hard.

**Design that would test it.** Compare `CCND2`'s response to CIC-DUX4 knockdown against its response to a
**cell-cycle arrest imposed by an unrelated route** (palbociclib, serum starvation, nocodazole) in the
same line, with a **matched proliferation read-out** (EdU or confluence) so the arrest magnitude is
equalised. **Falsifier, stated before any run: if `CCND2` falls on driver knockdown but NOT under
equal-magnitude arrest by an unrelated route, FH-18.1 is dead and `CCND2` is a direct target.**

**Why not yet tested.** It needs a matched-arrest arm, which no public series carries. **Not runnable in
silico in any resource read this session.** Tier `Theoretical`.

### `[Forward Hypothesis] FH-18.2 — the blunting risk and the efficacy rationale for curcumin fail the same exposure test, so the hazard is bounded by the same pharmacokinetics that bound the benefit`

**Statement.** The curcumin BLUNT observation (PMID 12097302) and every V1 curcumin efficacy mechanism
both require low-micromolar free curcumin. Achievable free curcumin is **~26–150× below** that with the
best formulation and **≥ ~500× below** typically. **If the exposure gap bounds the benefit, it bounds the
harm by the same factor** — and the two should not be quoted asymmetrically.

**Mechanistic basis.** Both the Nrf2/ALDH blunting route and the BRD4/NF-κB efficacy routes are
concentration-dependent at the same order of magnitude; neither has a documented sub-micromolar
mechanism in this tumour class.

**Design that would test it.** A dose–response of a **defined free-curcumin exposure** (not a dietary
dose) against **4-hydroperoxycyclophosphamide or mafosfamide** — pre-activated oxazaphosphorines a cell
plate can use, which is the design the GDSC2 cyclophosphamide null (**+0.0268, p = 0.858**) failed for want
of hepatic activation — in round-cell lines, with the **NRF2/ALDH3A1 state measured in the same cells.**
**Falsifier, stated before any run: if blunting appears at free concentrations BELOW those required for
any efficacy mechanism, the symmetry is false and the hazard is the greater concern.** ⚠ **A hypothesis
about concentrations in a cell plate. It is NOT a statement about anyone's intake and carries no dose.**

**Why not yet tested.** **No experiment anywhere joins a dietary Nrf2 activator to an oxazaphosphorine in
any tumour** — established as a gap this session, not assumed. Tier `Theoretical`/`Mechanistic`.

### `[Forward Hypothesis] FH-18.3 — if UBE3A is essential in CIC::DUX4 sarcoma, the dependency is fusion-specific and no public resource can see it`

**Statement.** `UBE3A` is not branch-enriched, not driver-responsive and a dependency in 0/27 Ewing lines,
while the paper's own mechanism is a **protein–protein association with the fusion**. These are consistent
only if the dependency is **conditional on the fusion protein's presence** — invisible to transcript
matrices by construction and absent from CRISPR because **`n_both` on the branch is 0**.

**Design that would test it.** A **UBE3A degrader or CRISPR arm in a CIC-DUX4 line with an isogenic
fusion-negative partner**, with the catalytic-dead-UBE3A rescue the paper lacks. **Falsifier: if UBE3A
loss kills a CIC-DUX4 line and its fusion-negative isogenic partner equally, the dependency is not
fusion-conditional and the paper's selectivity claim fails.** **A wet experiment — named as such, not
parked as "needs a lab check" but specified to the point where only the bench is missing.** Tier
`Theoretical`.

---

## 7. Driver applicability — fusion-agnostic vs driver-contingent, **CHECKED not assumed** (ADR-0029)

| Node | Call | How it was checked |
|---|---|---|
| **`CCND2` / `CCNE1` branch elevation** | **driver-contingent** | **Checked and the check changed the answer**: it is fusion-DEPENDENT (`K-47-E1`), so it is informative under **D1** (~0.42 with D2) and **unexplained under D4** (~0.31). **Not fusion-agnostic** |
| **`UBE3A`** | **driver-contingent — NOT fusion-agnostic** | checked: association absent in four wild-type-*CIC* lines; no fusion-negative CIC-like context tested |
| **Minnelide / triptolide** | **driver-contingent (P0 for D1 only)** | checked: D2 untested; **under D4 the Ewing comparator was the LESS sensitive line** |
| **BETi / BRD4** | **fusion-agnostic** | checked: dependency in **27/27 Ewing** lines, i.e. present on the comparator branch too — the dependency does not require the fusion |
| **CDK4/6i** | **UNMEASURED on the CIC branch — neither "driver-robust" nor refuted** | `n_both` = 0; every CRISPR number is Ewing-proxy. **The ADR-0029 correction stands** |
| **Dietary / PK / interaction entries** | **fusion-agnostic** | pharmacokinetics is host biology; full weight (`CASE-BASELINE.md` §5a) |

**Nothing tonight touches a junction-specific modality** (ASO, junction vaccine, junction CAR-T) — those
remain **HELD** and driver-contingent, requiring both a real fusion and a resolved junction.

---

## 8. UNEXAMINED vs UNSUPPORTED — the two states a reader must be able to tell apart

**UNSUPPORTED — looked at, and the evidence is not there:**

| Item | Why unsupported |
|---|---|
| `CCND2` as a **driver-independent** branch node | **Examined and KILLED** — `K-47-E1`, 4 of 4 contrasts, second provider |
| `CCND2`/p300 **dissociation** (`K-47-E2`) | Examined; **no dissociation exists** — all three perturbations drop it |
| `UBE3A` as a **branch-enriched** amplitude node | Examined across three matrices; **not enriched** |
| `UBE3A` as a **round-cell-family dependency** | Examined; **0 of 27** Ewing lines, against `BRD4` 27/27 |
| *"No human study of any V1 compound with any backbone agent"* | **Tested and found false as written** — five human studies exist (§3b) |
| Global-drift artefact in arm E | Examined post-hoc; **the transcriptome does not drift down** |

**UNEXAMINED — a coverage gap, not a null result:**

| Item | State |
|---|---|
| **Any drug-sensitivity leg for the CDK axis** (`L-V1-CDK-GDSC-GATE`) | **UNEXAMINED, third consecutive night.** The bar was **not lowered**. This is the row's own falsifier and it remains unexecuted |
| **`UBE3A` dependency on the CIC-DUX4 branch** | **UNEXAMINED and NOT EXAMINABLE** in any resource read this session — `n_both` = 0 |
| **This tumour's NRF2 / ALDH3A1 / CYP3A5 state** | **UNEXAMINED** — the deciding variable for every BLUNT call in §3 |
| **Minnelide + VDC/IE** | **UNEXAMINED** — no combination arm in PMID 42302177 |
| **`IB120`, `CDS1`, `CDS2` labels against a second provider** | **NOT SEARCHED** (ADR-0026/0032) — recorded as NOT SEARCHED, **never as agreement** |
| **`n_patients` for GSE165032 and GSE248116** | **NOT ESTABLISHED** — no patient identifier in either series. **UNKNOWN, not assumed** |
| **Surface protein for anything in this summary** | **UNEXAMINED** — every number here is transcript or gene effect |
| **The mRNA-team input** | **UNEXAMINED** — `mrna-vaccine-lead` has now gone **four runs undispatched**. Never "no relevant effect" |
| **UBE3A chemical matter** | **NOT SEARCHED** — ChEMBL, patents, bioRxiv |
| **A sarcoma Minnelide trial** | **NOT SEARCHED** |

---

## 9. Proposed `leads-register.md` rows — **handed over, NOT written by this lane**

Per the night-18 instruction, this lane does **not** edit the register (night 17 found two lanes
double-counting one night). **Six proposed rows.** Nothing here is `OWNER-READY`; nothing reaches the
owner.

**⚠ Double-counting guard, stated first: arms A, B, E and F of Sim 47 are FOUR RESOURCES READ ON ONE
NIGHT BY ONE LANE. That is ONE night with four routes, not four nights.** Where a row below claims an
independence axis, it claims it against the **prior** night for that lead, not against its own siblings.

| # | Lead ID | Claim | Confidence + basis | Tier | Independent of prior night? | Blunt/protect/untouched | Kill criterion | Status + sources searched / NOT searched |
|---|---|---|---|---|---|---|---|---|
| 1 | **`L-V1-CCND2-DRIVER-DEPENDENT`** (NEW; supersedes nothing — it **answers** the night-17 collision) | **`CCND2`'s CIC-branch elevation is DRIVER-DEPENDENT, not driver-independent: the pre-registered kill criterion fired on a second, independent knockdown provider** | **0.85** that the computation is right; **0.55** that it generalises to this phenotype, because the phenotype may be D4. `K-47-E1`: **4 of 4** contrasts, median **−1.2532**, 2 lines × 2 siRNAs, RNA-seq, a different laboratory. Action gate `K-47-E0` evaluated **FIRST** and passed (3/4 non-`CCND2` targets; **0/3** housekeeping movers), with `CCND2` **excluded from the gate on purpose**. Estimator `log2((CPM_kd + 1)/(CPM_ctrl + 1))`, **pseudocount +1 on the CPM scale, part of the contrast statistic**. Saturation excluded in arm B (`CCND2` EV median 7.7677 < top-decile cut 9.0894; *SPRY4* fell −2.7973 from a **lower** 7.4333) | `Preclinical-Cell` — **transcript only** | **YES — data AND direction.** A second knockdown provider on a second platform, and an attempt to **falsify** rather than reproduce | **UNTOUCHED** — a transcript measurement with no pharmacology attached | **FIRED, as pre-registered.** For a later night: *`CCND2` fails to fall under an equal-magnitude cell-cycle arrest imposed by an unrelated route* (FH-18.1) | `EXPLORING`, **night 1 for this lead**. ⚠ **POST-HOC, DISCLOSED: genome-wide percentiles 6.24 / 13.22 / 3.02 / 3.07 — 3 of 4 in the bottom ~6%, ONE at the 13th percentile. A clear result, NOT an overwhelming one.** ⚠ **`IB120` remains discordant and this run does not explain why.** **Searched:** GSE248116, GSE60740, GSE165032, DepMap 24Q4 expression. **NOT SEARCHED:** Cellosaurus / Cell Model Passport for `IB120`, `CDS1`, `CDS2`; GDSC2 drug sensitivity |
| 2 | **`L-V1-CDK-BRANCHDIFF`** (night 3 of this lead) | **The `CCND2`/`CCNE1` branch difference REPLICATES in 14 CIC-DUX4 PRIMARY TUMOURS with complete separation — and a third resource reproduces it to 0.0001** | **0.85**, up from 0.80. Arm A: `CCND2` Δ **+2.6274**, CIC median **9.8525** above the comparator **MAXIMUM 8.3135**, Cliff's δ 0.9592, MWU p 6.88e-05; `CCNE1` Δ **+4.8152**, Cliff's δ **1.0**, complete separation. `K-47-A0` adequacy passed **first**, all four parts, including reproduction of Sim 44's tissue *HLA-B*/*NLRC5* to **0.0000**. Arm F: `CCND2` **+1.1001** against Sim 29's published **+1.10** | `Preclinical-Cell` — transcript only | **YES — data** (primary human tissue + patient-derived models, where nights 1–2 were cell lines only) | **UNTOUCHED** | `K-47-A1`'s outcome (a) — *CIC median does not exceed the comparator median at all* — **did not fire** | `EXPLORING` → **candidate `CORROBORATED`, 3 nights, Carol's call not mine.** ⚠ **CONFOUNDED, declared pre-run: the comparator is 7 EWSR1-NFATc2 PRIMARY TUMOURS on an ARRAY; Sim 41's was 24 DepMap EWING CELL LINES on RNA-seq. There is NO EWSR1-FLI1 arm in GSE60740. Comparator AND assay change at once. The same discount night 17 applied to a NEGATIVE replication applies here to a POSITIVE one.** ⚠ **ADR-0033: the 3-line cell is 3 LINES / 2 PATIENTS, and dropping the contested `TE441T` reduces it to a SINGLE PATIENT.** ⚠ **Arm F's `n_patients` is NOT ESTABLISHED** |
| 3 | **`L-V1-UBE3A-NOT-ENRICHED`** (NEW) | **`UBE3A` is NOT branch-enriched and is a dependency in 0 of 27 Ewing CRISPR lines — so if the Front Oncol claim is right, the dependency is FUSION-SPECIFIC and invisible to every resource this lane can reach** | **0.90** in the computation; **0.00** in any statement about UBE3A dependency in CIC-DUX4. +0.2858 over the Ewing median but **0/3 above the Ewing MAXIMUM**; **−0.4737 (lower)** in GSE165032; **+0.1159 / +0.1424 / +0.1480** — unmoved by knockdown in both providers and by the degrader; **0/27** CRISPR, against `BRD4` **−0.9514 in 27/27** and `CDK9` **−1.5709 in 27/27** | `Preclinical-Cell` · **P1 Ewing proxy; `n_both` = 0 on the CIC branch** | **YES — data** (a node never read on this branch, reached from a paper published this morning) | **UNEXAMINED** — genetic-only, no pharmacological handle exists to examine | **It dies as a negative if a UBE3A degrader or CRISPR arm in a CIC-DUX4 line shows a dependency** — **NOT runnable in silico; `n_both` = 0** | `EXPLORING`, night 1. ⚠⚠ **THIS DOES NOT REFUTE PMID 43246215.** The paper's mechanism is **protein–protein** (co-IP/PLA/IP-MS) and is **invisible to a transcript matrix by construction**; expression is not dependency, declared before the run. ⚠ **The paper is itself thin: ONE siRNA reagent, 10 nM / 48 h, no rescue, no knockout, no second reagent, no animal model, 4-h dye-reduction viability; selectivity rests on supplementary S11B, which could NOT be read.** **Searched:** DepMap 24Q4 expression + CRISPR (enumerated), GSE60740, GSE248116, GSE165032, PubMed for a UBE3A inhibitor. **NOT SEARCHED:** ChEMBL, patents, bioRxiv, BioGRID ORCS |
| 4 | **`L-V1-POLII-THROTTLE`** (night 2) | **The selectivity claim is VERIFIED LIVE and it is NARROWER than its own abstract: the 160-compound screen had NO comparator, and "selective" rests on a 3-comparator follow-up with no IC50 in readable text** | **0.30 — UNCHANGED, and the recommendation is explicitly NOT to raise it.** PMID **42302177** = *J Clin Invest* 2026, DOI 10.1172/JCI202218, PMC13367964, read live. In vivo 39% / 52% marked response vs **23%** doxorubicin, single-agent, split responder pattern | `Clinical-Trial` (human phase-1 safety) for toxicity; the **selectivity claim is now READ and weakly supported** — `[VERIFY]` **discharged as "exists and is weak", NOT as corroborated** | **YES — direction** (an attempt to verify a claim the register flagged as unverified for two nights) | **UNEXAMINED — and specifically so: NO VDC/IE combination was tested.** A Pol II poison plus two Topo-II agents is the combination nobody has data on | **The row's stated criterion has NOT fired, but neither has it been TESTED AT POWER** — the paper's data do not show lineage-indistinguishable sensitivity; the test is underpowered | `EXPLORING`, night 2. ⚠ **Toxicity carried from night 16 and still `[VERIFY]`: grade ≥3 in 69%, neutropenia 38%, two concentration-linked severe cerebellar toxicities.** ⚠ **Driver-contingent, P0 for D1 only; D2 untested; under D4 the Ewing comparator was the LESS sensitive line.** **Verified live:** `NCT05566834` **COMPLETED** 2024-11-15 (the paper calls it ongoing); `NCT05166616` ACTIVE_NOT_RECRUITING. **NOT SEARCHED:** any sarcoma Minnelide trial |
| 5 | **`L-V1-POLYPHENOL-EXPOSURE-DROP`** (night 2) | **The exposure-LOWERING class is confirmed and widened to SEVEN human PK studies — and its transfer to the IV backbone is bounded FURTHER, to ~0.10 or below, by the same mechanism that makes it real** | **0.90** that the class is real (seven human studies; a review reporting **72% of analyses showed decreased exposure**); **~0.10 or below** that it transfers to the backbone. **The gap between those two numbers IS the finding.** Half-life unchanged in nearly every study ⇒ **reduced input**, and **an input-side mechanism cannot lower the exposure of an injected drug** | `Clinical-Trial` (human PK) | **YES — data** (six further human PK studies beyond PMID 43009441, and the transporter-route analysis) | **🔴 BLUNT — and it is the project's clearest hazard example BECAUSE it is the only one demonstrated in humans. Sixteen nights have NOT changed the call; they have made the direction firmer and the transfer narrower, and both halves must be quoted together** | **Stated: it dies for this phenotype if no backbone agent is an OATP1A2/2B1 substrate and none has an oral formulation in use.** ⚠ **One leg already fails: oral etoposide IS used in relapsed Ewing sarcoma (PMID 39713774)** | `EXPLORING`, night 2. ⚠ **Two transporter routes exist for IV agents and NEITHER lowers tumour exposure**: inhibiting hepatic OATP uptake of doxorubicin points to **higher** plasma exposure; inhibiting hOCT2 renal uptake of ifosfamide (PMID **21077648**) points to **lower toxicity**. ⚠ **Rodent signs do not predict human signs** (rosuvastatin **up** in rats, **−20%** in humans; fexofenadine **+68%** with piperine, **−70%** with green tea). ⚠ **No paper shows etoposide is an OATP1A2/2B1 substrate; cyclophosphamide did NOT interact with OATs or OCT2** (21077648). ⚠ **Not an instruction about anyone's intake** (`SCOPE.md`) |
| 6 | **`L-V1-CURCUMIN-ALKYLATOR-BLUNT`** (NEW — **and I think this is the night's most consequential row for the fourth axis**) | **The first DIRECT, IN VIVO demonstration that a V1 compound BLUNTS an alkylator response: dietary curcumin inhibited cyclophosphamide-induced tumour regression in an animal** | **0.70** that the observation is real and **`[VERIFY]` at abstract level**; **0.25** that it transfers at achievable exposure. PMID **12097302** — dietary curcumin inhibited cyclophosphamide-induced tumour regression *in vivo*, and blocked mechlorethamine and doxorubicin apoptosis in vitro | `Preclinical-Animal` | **YES — direction.** Every prior V1 hazard row is a **pharmacokinetic** hazard; this is a **pharmacodynamic** one, on the **alkylator limb**, in an animal | **🔴 BLUNT — direct, in vivo, on the limb this phenotype demonstrably responds to. This is the hazard the fourth axis exists to surface** | **Stated before any transfer: it is bounded if the blunting requires free concentrations at or above those required for curcumin's EFFICACY mechanisms** (FH-18.2) — the ~1 µM effect concentration is **~26–150× above best-formulation free curcumin** (PMID 40487425) and **≥ ~500× above typical** | `EXPLORING`, night 1. ⚠ **NOT REPLICATED — this 2002 result has no replication in either direction, established this session, not assumed.** ⚠ **It is NOT in Ewing or CIC-DUX4; no experiment anywhere joins a dietary Nrf2 activator to an oxazaphosphorine in ANY tumour.** ⚠ **The tumour's NRF2/ALDH state — the deciding variable — is UNMEASURED.** ⚠⚠ **This is a statement about a disease phenotype and a published animal experiment. It is NOT an assessment of any individual's regimen, NOT advice to take or avoid anything, and carries no dose** (`SCOPE.md`) |

**Also handed over, not as rows:**
- **An amendment to the V1 lane's standing statement** (§3b): *"no human study of any V1 compound with any
  backbone agent"* is **false as written**; the true and sufficient claim is *"no human study has measured
  backbone-agent **exposure** or **sarcoma tumour response** with any V1 compound."*
- ***POLE* +5.4183 in tissue** → **V2 / the DDR layer**, flagged not claimed (§5).
- **Three Sim 47 defects** (D-47-1 NLRC5 Entrez, D-47-2 `POLR2A` absent from the CRISPR matrix, D-47-3 a
  pre-registered bar too weak to discriminate) — **recorded, not fixed away**, in `RESULTS.md` §3.

---

## 10. Does anything here change `vector-comparison.md`'s ranking of V1?

**No — V1 stays third of four, and tonight's work makes the reason it is third better-evidenced, not
weaker.**

`vector-comparison.md` §859 ranks V3 second and V1 third because *"V1's [hazard] is a pharmacokinetic
hazard to the one modality the phenotype demonstrably responds to"*, and §173 states that *"the
best-documented hazard to the one thing that demonstrably works against this phenotype sits inside V1."*

**Tonight strengthens both sentences and sharpens one of them:**

- The hazard inside V1 is **no longer only pharmacokinetic.** `L-V1-CURCUMIN-ALKYLATOR-BLUNT` is a
  **pharmacodynamic** hazard, **in vivo**, **on the alkylator limb**. ⚠ **If anything, §173 understates
  the case by calling it pharmacokinetic** — and I am flagging that as an amendment for the orchestrator
  rather than editing that file.
- V1's best cell-cycle rationale got **weaker**, not stronger: `CCND2` moved from "possible independent
  node" to "downstream read-out of fusion activity."
- V1's **one genuinely load-bearing target rationale** is now explicitly `BRD4` (27/27) and `CDK9`
  (27/27) — **both Ewing-proxy P1 with `n_both` = 0 on the CIC branch.**
- Nothing tonight moves V1 onto the immunotherapy path, which is the axis the comparison ranks on.

**One thing in that file should be re-read with tonight attached:** `vector-comparison.md` §7.4's
recommendation to rebuild V4's internal pairing on `CD276` was already demoted by night 17's tissue
replication; tonight's arm A shows the **same tissue resource supports a V1 branch claim with complete
separation**, so the resource is not systematically hostile to branch claims — **it demoted `CD276` and
replicated `CCND2`.** That is worth recording because it removes "the tissue cohort kills everything" as
an explanation for the `CD276` demotion.

---

## 11. What I could not establish

1. **Why `IB120` is discordant.** Arm E answers the question in CDS1 and CDS2; `IB120`'s +0.0926 is
   exactly reproducible (5/5 to 0.0000) and **unexplained**. Saturation is excluded. Line-specific
   biology, unmeasured hairpin efficiency, timepoint and array dynamic range are all live and **none is
   distinguished here.**
2. **Whether arm A's replication would survive an EWSR1-FLI1 comparator.** GSE60740 has none.
3. **`n_patients` for GSE165032 (4 models) and GSE248116 (2 lines).** Neither series carries a patient
   identifier — **UNKNOWN, not assumed** (ADR-0033).
4. **Anything about UBE3A dependency on the CIC-DUX4 branch** — `n_both` = 0, and the paper's mechanism is
   protein-level.
5. **Any protein, activity, surface or drug-response measurement.** Every number is transcript or gene
   effect. `L-V1-CDK-GDSC-GATE` is **unexecuted for a third consecutive night** and `K-41-E0`'s
   `n_both ≥ 8` bar was **not lowered**.
6. **This tumour's NRF2 / ALDH3A1 / CYP3A5 state** — the deciding variable for every §3 call.
7. **Whether tonight's human green-tea set fully overlaps V2's night-16 set.** Overlap confirmed on
   **raloxifene only.** So the "seven human PK studies" figure may **double-count across lanes** and
   should not be treated as seven *independent* lines until the overlap is resolved.
8. **The Minnelide selectivity magnitude** (Fig 3B, IC50) and any normal-human or haematopoietic cell data.

**Red-team pass** (ADR-0017), one pass, recorded:
- **Load-bearing assumption:** that the CDS1/CDS2 siRNA actually removed CIC-DUX4 activity. Evidence:
  action gate 3/4 — ⚠ **but *DUSP6* splits by line**, up in CDS1 (+1.43, +0.79) and down in CDS2 (−1.10,
  −1.30). One canonical target behaves oppositely in the two lines. **The gate passes without it; a reader
  should know.**
- **Disconfirmation:** the strongest evidence against the kill is Sim 44's own `IB120` non-fall, and I
  searched for it as hard as for the support — it is arm B, reproduced to 0.0000, and **reported first**.
- **Alternative outside this lane:** `CCND2` falls because the cells stop cycling, not because the fusion
  stopped transcribing it (**FH-18.1**). **I ran a post-hoc genome-wide check specifically to try to
  confirm this alternative and it did not** — but the check does not exclude a *proliferation-specific*
  effect, only a *global* one. **Not excluded.**
- **Flip test:** if the knockdown did not act, `K-47-E1` is void. The action gate was evaluated **first**
  and the three gates that could have voided arms A, E and F all passed before any contrast was read.
- **Steer audit:** the orchestrator relayed GSE248116 and GSE165032 mid-run. **I used the relay to
  attempt a FALSIFICATION of this lane's own attractive hypothesis, and it succeeded in killing it** — a
  steer that produced a negative result about the steering lane's own prior is the least sycophantic use
  of one available. **The relay supplied data, not an evidence tier.**

---

## 12. Grounding

`python scripts/openmed_ner.py --team v1-lead --text-file sims/47-ccnd2-driver-independence/entities.txt`
— **ran, exit 0**, **63 rows** in `sims/47-ccnd2-driver-independence/grounding.tsv`. Entities recognised
(`CCND2` → `Gene_or_gene_product`, `CIC-DUX4 sarcoma` → `Cancer`, `palbociclib` → `CHEM` /
`Simple_chemical`, `curcumin` → `CHEM`), **with merged-span artefacts** where the newline-delimited input
was read as continuous text — **recorded rather than cleaned.** Both specialists ran grounding with
**exit 0** (the supplement specialist noted merged-span artefacts; the bioavailability specialist
recognised all 18 chemicals at confidence 0.873–0.953 and needed the named `v3-synthetic-lethality`
substitution for genes and cancer terms). **`research_models.py` was NOT run by the bioavailability
specialist** — recorded as NOT RUN.

**Grounding is not fact-checking, is not an evidence tier, and cannot tell you a drug was withdrawn or a
trial closed.**

### Specialist files

- `/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/simulation-output/v1-rate-limiting/n18/compound-pharmacology.md`
- `/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/simulation-output/v1-rate-limiting/n18/bioavailability.md`

⚠ **A git note, reported not acted on:** the bioavailability specialist reports that **another session
committed an earlier snapshot of its file in `35e69b1`**, and that its later edits — including the Shoba
verbatim insertion and the verification record — are **uncommitted in the worktree**. **This lane
committed nothing.**

### Cannot fix the driver lesion

**V1 cannot fix the driver lesion and does not claim to.** Tonight makes that sharper rather than
softer: the one node this lane had that looked like an independent control point turned out to be a
**read-out of the driver's own activity**.

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual.*
