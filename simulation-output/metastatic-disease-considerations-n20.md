# Metastatic Disease Considerations — night 20 (2026-12-30, second run of the day)

**Metastatic-Disease Specialist · `model: opus` (named explicitly at spawn) · branch
`AmmarArnt/nightly-research-n20`.**
**This file EXTENDS `simulation-output/metastatic-disease-considerations-v3.md`; it does NOT replace it,
and that file is untouched.** v3 is an **Era-A** artifact written in patient-anchored language; this file
is **Era B** and is written about a **disease phenotype**, never a person.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation.** `SCOPE.md` is normative and overrides every line below. The unit of
> analysis is a **disease phenotype, not a person.** Nothing here assesses any individual's regimen,
> produces a dose or anything executable as a dose, recommends starting / stopping / delaying /
> substituting / sequencing any therapy, times an intervention to anyone's treatment window, or serves as
> a second opinion. Where this file says *"the state that makes X relevant exists only while Y holds"*,
> that is a mechanistic claim about the disease. It is **never** a statement about when anyone should act.

> **Driver framing (binding).** The driver is **UNRESOLVED** and the top two hypotheses are **TIED** —
> **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306**, 90% CIs overlapping (Sim 13). **D1 is not reported
> as leading**, and **"not CIC-DUX4" is not written anywhere in this file** (~26% still holds).
> Fusion-contingent material is live on ~0.36 of the posterior (D1+D2) and **silent** on the rest.

> **Two standing corrections carried, because the skill files every agent loads still carry the retracted
> versions** (V3 night-20 §2.6, third consecutive night): tazemetostat's FDA approval (NDA 211723, all
> three indications) was withdrawn **effective 2026-06-22**, not 2026-03-09; the CIC break-apart FISH
> false-negative range is **14–43%**, not 14–46%.

---

## 0. Scope — what this file covers and what it deliberately excludes

**Summary (one line).** Tonight's two lanes transfer to pulmonary metastatic disease **while it is
proliferating** and almost not at all to the post-chemotherapy MRD state — **eight of ten audited claims are
bulk-bound or are compartment-invariant wiring statements with no therapeutic content** — with **one
exception that runs the other way**: the WEE1/Myt1 axis V3 called purely bulk-directed now has a published,
persister-directed arm, at P3, in carcinoma lines, in vitro, without an alkylator, and **gated on a *TP53*
state nobody has measured here** (§1.3). **Evidence in CIC-rearranged or fusion-negative round-cell sarcoma
specifically, for anything in this file about dormancy or the reservoir: `None direct` — not one datum.**

**Covers.** One question, asked of tonight's two lanes: **do their findings transfer from the proliferating
bulk compartment to (a) pulmonary metastatic disease and (b) the post-chemotherapy minimal-residual-disease
(MRD) / persister state this phenotype presents?** Concretely: a claim-by-claim compartment audit of the
V1 and V3 night-20 results; what the published literature actually contains on dormancy, slow-cycling
persistence and endocycling **in the Ewing/round-cell family** and **in pulmonary metastasis**, kept
rigorously apart from cancer broadly; a phenotype-lens call per item; forward hypotheses with falsifiers;
and driver applicability per item, **checked rather than assumed**.

**Deliberately excludes.** Re-deriving either lane's mechanism (read `v1-night20-summary.md` and
`v3-night20-summary.md`); re-stating `metastatic-disease-considerations-v3.md` (its immunoediting,
post-WLI-niche, ctDNA and antioxidant-seeding material stands and is cited, not repeated); any chemo
interaction adjudication (V1/V2/V3 own it); any assessment of an individual; any local-control,
operability or staging judgement (outside this mandate, as in v3); and `search_by_eligibility`, which was
not called — trial text was read only to say which disease and molecular subtype a trial enrols.

**Confidence (whole output): LOW-to-MEDIUM, and lower than either lane's.** The compartment audit itself is
high-confidence, because it is arithmetic on what the lanes measured and in what material — every
cell-cycle number tonight is from proliferating bulk cell lines or bulk tumour tissue, and that is simply
a fact about the resources. **Everything about the reservoir is low-confidence**, because the
round-cell-family dormancy literature is thin to absent and **no round-cell persister dataset was found**
(V3 reached the same conclusion independently, `[FH-N20.4]`).

## 0a. Plan, written before anything was read

| # | Step | Status |
|---|---|---|
| 1 | Claim-by-claim compartment audit of V1 + V3 night-20 results | §1 |
| 2 | Live literature pass: dormancy / slow-cycling / endocycling in Ewing-family and round-cell sarcoma | §2 |
| 3 | Live literature pass: pulmonary metastatic dormancy and the lung niche, in this family vs cancer broadly | §2 |
| 4 | Verify the three PMIDs V3 relayed unverified (43187590, 28619757, 36603130) — they are load-bearing for this question | §2a |
| 5 | Phenotype lens per item: BLUNT / PROTECT / UNTOUCHED / `UNEXAMINED`, with counts | §3 |
| 6 | Forward hypotheses with falsifiers, in-silico-testable where possible, naming the resource | §4 |
| 7 | What I could not establish, with calibrated confidences | §5 |
| 8 | Driver applicability per item, CHECKED | §6 |
| 9 | Proposed register / findings-ranking rows (not written by me into those files) | §7 |

*(Sections below are appended as each step lands.)*

---

## 1. The compartment audit — claim by claim

### 1.0 The grading used, declared before the table

Every claim is graded on **two** questions, kept separate, because collapsing them is how "it applies to
metastatic disease" gets asserted without evidence:

| Question | What it asks |
|---|---|
| **(a) Measurement compartment** | In what cell state was the number actually produced? Tonight the honest answer for every cell-cycle claim is **proliferating bulk cell lines or bulk tumour tissue** — stated by both lanes themselves. |
| **(b) Mechanistic requirement** | Does the mechanism the claim names *require* a cycling cell to be true, or is it a statement about wiring, provenance or method that holds wherever the gene is transcribed? |

Three grades follow, and they are not a ranking:

- **`COMPARTMENT-INVARIANT`** — the claim is about transcriptional wiring, citation provenance, resource
  coverage or a method; it is as true in a dormant cell as in a cycling one, because it never asserted a
  proliferation-dependent phenotype. *Nothing therapeutic follows from invariance.*
- **`BULK-BOUND`** — the mechanism requires a cycling cell. It transfers to **pulmonary metastatic disease
  while that disease is proliferating** (which this phenotype's radiographically-progressing nodules were)
  and **does not transfer to a dormant or slow-cycling reservoir.**
- **`COMPARTMENT-REASSIGNED`** — published work outside this repository places the named mechanism
  **inside** the persister compartment, so the repository's own "bulk-directed, therefore low value here"
  assignment is the thing that needs re-examining. ⚠ **Exactly one axis earns this tonight, it earns it on
  P3 evidence in carcinoma lines, and it is gated on an unmeasured variable** (§1.3).

**One framing point that bounds the whole section.** "Pulmonary metastatic disease" and "the
post-chemotherapy MRD state" are **not one compartment**, and tonight's question conflates them at its own
risk. Radiographically visible lung nodules in this phenotype were **proliferating** — an alkylator
achieved complete radiographic response of them, which `CASE-BASELINE.md` §4 reads as requiring cells in
cycle. The MRD/persister reservoir is the compartment that **survived** that. So a claim can transfer
perfectly well to pulmonary metastasis and not at all to MRD, and most of tonight's do exactly that.

### 1.1 The audit table

| # | Claim (lane) | Measured in | Mechanism needs cycling? | Grade | What would have to be true for it to transfer to a slow-cycling pulmonary reservoir |
|---|---|---|---|---|---|
| 1 | ***CCNE1* is fusion-DEPENDENT but not fusion-SUFFICIENT** (V1 Sim 54 A/B/C) | 293T gain-of-function (48 h, proliferating), CDS1/CDS2 knockdown (proliferating), DUX4 ChIP in proliferating lines | **No** — it is a statement about what the fusion's output *is* | **`COMPARTMENT-INVARIANT`** | Nothing. It is a wiring claim and survives into any compartment where the fusion is expressed. ⚠ **But invariance buys nothing therapeutically** — V1 itself withdrew *CCNE1* as a throttle |
| 2 | **The fusion's direct, context-independent output is the ETS/ETV module; the cell-cycle programme is downstream and context-dependent** (V1 `L-V1-FUSION-OUTPUT-IS-ETS-NOT-CELLCYCLE`) | same 293T arm | **No** | **`COMPARTMENT-INVARIANT`** — and ⭐ **the single most metastasis-relevant result of either lane**, for a reason neither lane states: **PMID 31329165, the only CIC-branch metastasis paper, assigns the metastatic phenotype to *ETV4* and the survival phenotype to *CCNE1*** (abstract read live 2026-12-30: increased *ETV4* and *CCNE1* occur "via neomorphic, direct effects of CIC-DUX4 and drive tumor metastasis and survival, **respectively**"). So V1's result says the fusion's context-independent output is **precisely the module to which metastasis is attributed**, and its context-dependent output is the one to which it is not. `Preclinical-Cell`, driver-contingent | A dormant cell still expresses the fusion, so the wiring holds. **What does NOT follow is that ETV4 is therefore a reservoir target** — ETV4's metastasis function in 31329165 is a dissemination/colonisation function in cycling tumours, not a survival-in-dormancy function |
| 3 | **WEE1 is PAN-ESSENTIAL, not a selective dependency** (V3 `K-52-A1`; Ewing median −2.5664 vs pan-cancer −2.4852, 27/27 lines at ≤ −0.5) | DepMap 24Q4 CRISPR — **proliferating lines, by construction** | **Yes, totally.** A CRISPR gene-effect screen scores **proliferation/viability over ~21 days of growth**. A gene cannot score as essential in a cell that is not dividing | **`BULK-BOUND`** — and more sharply than the lane says: ⚠⚠ **a genome-wide CRISPR screen is structurally incapable of reporting a dependency of a non-dividing cell.** "WEE1 is pan-essential" is a statement about **dividing** cells, and the *absence* of selectivity there says nothing about the reservoir either way | A dependency screen run on a drug-tolerant persister derivative, which does not exist for this family. ⚠ **The CIC branch additionally has `n = 0` in this matrix**, so even the bulk claim is Ewing-proxy P1 |
| 4 | ***WEE1* transcript RISES on fusion knockdown (+0.909 / +0.914, 3 lines, 2 platforms, 2 providers) while the execution module falls** (V3 `K-52-D1`) | `GSE248116` + `IB120` — **fusion-knockdown cells** | **Not for the measurement; yes for the interpretation** | ⭐⭐ **`COMPARTMENT-INVARIANT` as a measurement, and — this is new tonight — its leading ALTERNATIVE explanation is a COMPARTMENT claim, not a confound.** V1's `K-54-C2` found *CDKN1A*/p21 rising 4/4 alongside it (+1.48 margin) and both lanes called the "growth-arrest response" reading unexcluded and more parsimonious. **In the Ewing family, suppressing the fusion is a published, characterised route INTO dormancy**: PMID 34997546 (*Cell Oncol* 2022, abstract read live) transiently suppressed `EWSR1/FLI1` by siRNA and profiled **two dormant populations (D1, D2)** at single-cell resolution, finding ~1% dormant-like and 2–4% stem-like cells in exponentially growing cultures **and in xenografts**, with **FAM134B-dependent autophagy** as the survival mechanism of the prolonged-dormant fraction. **So the "arrest response" V1 and V3 both flagged is, in this family, a DORMANCY-ENTRY response** — which means V3's *WEE1* rise may be a transcript signature **of the dormancy-entering state**, not of fusion loss. ⚠ **That makes it MORE relevant to the reservoir question, not less — and it is still not evidence of a dependency.** `Preclinical-Cell`, P1 (Ewing, `EWSR1::FLI1`); **whether CIC-DUX4 knockdown induces dormancy is `UNEXAMINED`** | Direct measurement of WEE1 **protein or kinase activity** in a dormant/persister round-cell cell. Nothing in either lane measured protein anywhere |
| 5 | ***CCNE1* expression does NOT predict WEE1i sensitivity** (`K-52-C1`, rho +0.024/−0.107/−0.055, `n_both` 615–699) **and *TP53* mutation status does not either** (`K-52-F1`, 4 comparisons, `n_both` 956/946) | GDSC1/GDSC2 — **proliferating lines**, `LN_IC50` from short-term growth-inhibition assays | **Yes.** An IC50 is a proliferation-based readout | **`BULK-BOUND` — and the asymmetry must be stated in both directions.** These are **clean negatives in the bulk compartment.** They are **not** negatives in the reservoir: a biomarker can fail to grade a growth-inhibition response in cycling lines and still mark a persister state, and **nothing here tests that.** ⚠ Equally, **nothing licenses reviving either biomarker on that hope** — `UNEXAMINED` in the reservoir is not "still alive" | A persister-vs-bulk drug-response comparison within one model. ⚠ **`n_both` ≥ 615 is a large, adequate test of the bulk question and should not be re-litigated**; the reservoir question is a *different* question, not a bigger version of the same one |
| 6 | **Cyclin E1 PROTEIN high in 61.5% of unclassified `EWSR1−`/`CIC−` round-cell tumours vs 4.5% Ewing, 80% CIC-rearranged** (PMID 38703529, relayed by V1) | **Archival human tumour tissue, TMA, IHC — bulk tissue sections, n = 13 in the stratum that matters** | **No** — expression, not a proliferation phenotype | **`COMPARTMENT-INVARIANT` for the observation; `UNEXAMINED` for the compartment question**, with one addition this file can make: ⚠ **the paper's groups are not annotated by primary vs metastatic site in anything readable from the abstract, so it cannot say whether cyclin E1-high is a property of primaries, of metastases, or of both.** A TMA core from a bulk tumour contains overwhelmingly cycling cells; it reports nothing about a reservoir | Paired primary-vs-metastasis or primary-vs-relapse cyclin E1 scoring. **All the caveats V1 and V3 attached still apply** — single centre, TMA, n = 13, FISH-only classification at a **14–43%** CIC false-negative rate, heterogeneous bin, survival correlation **not significant**, and **expression is not dependency** |
| 7 | **Arrest-class hazard (CDK4/6i, and now CDK2i / tagtociclib)** — `BLUNT`-risk **under concurrency**, 0.45–0.55, mechanistic inference only (`K-54-D1` did not fire) | `GSE291596` transcriptomes of **proliferating** CIC01/CIC02; the hazard itself is an inference | **Yes — and the inference INVERTS between compartments.** This is the sharpest compartment result in the audit | ⚠⚠ **`BULK-BOUND`, and the direction flips.** Against the **cycling bulk**, arrest is a blunting hazard for a response that requires cells in S-phase. Against the **reservoir**, it is not a blunting hazard at all — **it is a hazard of a different kind: a CDK4/6 inhibitor MANUFACTURES the slow-cycling state in this very family.** PMID 30131386 (*Clin Cancer Res* 2018, abstract read live): abemaciclib **"induced quiescence in ES cell lines via a G1 cell-cycle block"**, with falling Ki-67/FOXM1 and RB phosphorylation. **So an arrest-class agent's reservoir-relevant risk is that it enlarges the compartment nobody can treat, which is a different claim from "it blunts the alkylator" and must not be merged with it.** `Preclinical-Cell` for the induced quiescence | ⚠ **And the same paper cuts the other way and is kept because it does:** single-agent abemaciclib reduced tumour volume in ES CDX and PDX models, and **in combination with doxorubicin, or with temozolomide + irinotecan, "durable disease control was observed."** Doxorubicin **is** one of the five VDC/IE agents. `Preclinical-Animal`, P1. ⚠ **The abstract does not state whether the combination was concurrent or sequential**, which is the one variable both lanes identified as sign-setting → **`[VERIFY]`, full text not read** |
| 8 | **The dietary arrest route is unreachable at a systemic tumour site** (V1 `L-V1-ARREST-ROUTE-EXPOSURE-CEILING`; arrest needs ≥ 25–100 µM, systemic-site tissue totals ≤ ~0.2 µM-eq) | Human tissue PK from window trials in **other** organs | **No** — a pharmacokinetic bound | ⭐ **`COMPARTMENT-INVARIANT`, and this file STRENGTHENS it rather than qualifying it.** V1's own framing already names the mechanism: the high tissue numbers are **gut-lumen and portal** compartments. **A pulmonary nodule is the paradigm case of a compartment that shares neither** — it is perfused by systemic arterial blood that has already passed the liver and the lung's own first pass. **So of all metastatic sites, lung is the one where V1's ceiling argument is strongest**, and V1 never says so | Nothing would make the arrest route reachable there on current data. ⚠ **The bound still applies to the ARREST route ONLY** — V1's curcumin ~1 µM ROS/JNK and Nrf2/ALDH hazards sit 1–2 orders lower and are **not** bounded by it |
| 9 | **WEE1 inhibition vs the alkylator response: `UNEXAMINED`, potentiating-leaning, BLUNT ≤ 0.08; and "the whole axis is BULK-DIRECTED — the unsolved problem is the persister reservoir and nothing here touches it"** (V3 §3.3.8/§3.3.9) | V3's own synthesis | — | ⚠⚠ **This is the one claim the audit CONTESTS. Graded `COMPARTMENT-REASSIGNED`, with a gate.** See §1.3 — the mechanism V3 itself relayed (PMID 43187590) places a WEE1/Myt1 dependency **inside** a chemotherapy-induced drug-tolerant persister state, i.e. in the exact compartment V3 says the axis does not touch | §1.3 |
| 10 | ⭐⭐ **`NCT05275426` (CHK1i LY2880070 + gemcitabine): progressive disease 13 of 14 at 6 months in molecularly-defined Ewing sarcoma; NO posted data for the CIC / Ewing-like pilot cohort** (V3, read by the orchestrator 2026-12-30T06:10:42Z) | **Humans with relapsed/refractory disease** — i.e. the only compartment-relevant clinical datum either lane produced | — | **`BULK-BOUND` in the only sense available: it tested bulk, measurable, progressing disease.** ⚠⚠ **And that is the point this file adds: a single-arm trial in heavily pretreated patients with measurable progressing disease is structurally incapable of testing an MRD hypothesis.** Checkpoint abrogation failing in bulk refractory disease is **weak evidence against the same class deployed against MRD**, because the two settings differ in burden, cell state and endpoint. **It is not NO evidence either** — this is a genuine negative in the nearest clinical setting that exists | An MRD-setting or maintenance-setting trial of a checkpoint-abrogating agent in this family. **None was found** (§2d). ⚠ For the CIC / Ewing-like class this record remains a **COVERAGE GAP, not a null** — V3's wording, carried exactly |

### 1.2 The one-line answer to the question I was asked

> **Tonight's two lanes transfer well to pulmonary metastatic disease while it is PROLIFERATING, and almost
> not at all to the post-chemotherapy MRD state — with one exception that runs the other way.** Of the ten
> audited claims: **three are `COMPARTMENT-INVARIANT` wiring/PK statements** (1, 2, 8), **two are invariant
> observations with the compartment question simply unasked** (4's measurement, 6), **four are `BULK-BOUND`**
> (3, 5, 7, 10), and **one is `COMPARTMENT-REASSIGNED`** (9). **The lanes' own self-assessment — "this is
> bulk-directed and nothing here touches the reservoir" — is correct for eight of ten claims and WRONG, or
> at least premature, for the WEE1 axis specifically.**

### 1.3 ⚠⚠ The reassignment, stated with its gate, because the gate is the finding

**V3 relayed PMID 43187590 as "a WEE1/Myt1-dependent ENDOCYCLING persister state", flagged as its own read
and unverified by the orchestrator. I verified it — abstract from NCBI and full text from `PMC13870252`,
both read live 2026-12-30 — and the verification both CONFIRMS the mechanism and BOUNDS it hard.**

**What the paper actually shows** (*Cell Death Dis* 2026;17, doi `10.1038/s41419-026-09305-9`): cancer cells
surviving genotoxic chemotherapy **do not enter quiescence- or senescence-like arrest**; they **bypass
mitosis and continue endocycling**, becoming highly polyploid. Persistent DNA-damage signalling in those
endocycling persisters drives **sustained CDK1 inhibition by WEE1 and Myt1**, survival **depends on that G2
checkpoint**, and **inhibiting WEE1 or Myt1 with clinical-stage small molecules (adavosertib; RP-6306 /
lunresertib, both at 1 µM) reactivates CDK1, forces mitotic entry, catastrophe and death.**
Tier: **`Preclinical-Cell`.**

> ⚠⚠ **Why this matters here, in one sentence: this is the only published mechanism that puts a WEE1/Myt1
> dependency INSIDE a drug-tolerant persister state created BY genotoxic chemotherapy — which is, by
> `CASE-BASELINE.md` §4's own definition, the compartment this project calls the unsolved problem.**

**And now the bounds, every one of which I read rather than inferred:**

1. ⚠ **The models are carcinoma lines, not sarcoma: PC3 and DU145 (prostate) and MDA-MB-231 (breast).**
   **The word "sarcoma" does not appear in the full text — zero occurrences.** Directness is therefore
   **P3** (solid tumour with a named mechanism), **not P1**, and certainly not P0.
2. ⚠⚠ **All three lines are p53-MUTANT, and that is not incidental — it is the paper's design.** Its own
   framing: mitotic bypass "largely requires p53 activation that in turn restricts continued cell cycle
   progression", so in p53-proficient cells bypass "largely results in permanent cell cycle arrest (i.e.,
   senescence)"; the authors deliberately "sought to understand the cell cycle fates of **p53-deficient**
   cancer cells that persist after genotoxic chemotherapy." **The abstract's "p53-independent" refers to the
   CDK1-inhibition signalling INSIDE the endocycling state, not to the p53 status of the cell that can enter
   it. Do not quote "p53-independent" as meaning "works regardless of p53 status" — I nearly did.**
3. ⚠ **No alkylator anywhere.** The genotoxics are **cisplatin, etoposide and doxorubicin** — zero
   occurrences of "ifosfamide" or "cyclophosphamide" in the full text. **Etoposide and doxorubicin are two
   of the five VDC/IE agents**, so the drug classes partially overlap with this phenotype's backbone; the
   agent that produced its complete radiographic response does not.
4. ⚠ **In vitro only, and the authors say so themselves**, verbatim: *"future studies are required to assess
   the relevance of endocycling DTPs in vivo."* **No xenograft** — zero occurrences.
5. ⚠ **It is the ONLY such result.** A named PubMed search — `(WEE1 OR PKMYT1 OR Myt1) AND (persister OR
   "drug-tolerant" OR dormancy OR dormant OR quiescent OR "minimal residual")` — returned **16 records**, of
   which this paper **and its own 2025 bioRxiv preprint (PMID 41278999, the same work)** are the only ones on
   point, and **none is in any sarcoma.** `UNSUPPORTED` by that named search for the sarcoma question;
   `UNEXAMINED` for round-cell sarcoma specifically.

#### The gate, and why it is the most consequential thing in this file

**The endocycling-persister route requires a p53-deficient cell. That makes TP53 status the gate on whether
the only persister-directed WEE1 rationale in existence applies to this phenotype at all — and the
published data say the answer DIFFERS BETWEEN COMPARTMENTS.**

| Compartment | TP53 state in the Ewing family | Source, read live 2026-12-30 |
|---|---|---|
| **Treatment-naive bulk (localized, at diagnosis)** | **Pathogenic *TP53* mutation in 5.1%** — i.e. overwhelmingly wild-type. *STAG2* 7.6%; recurrent CNAs 63.1% | **PMID 41183255**, *J Clin Oncol* 2025, COG **AEWS18B1-Q**, prospective biology study, **n = 351** with sufficient tissue, FFPE/frozen. `Clinical-Trial` |
| ⭐⭐ **The relapse-seeding compartment** | ***TP53*-altered clones are SELECTED AT RELAPSE** — verbatim: *"Longitudinal sampling identified selection of TP53-altered clones at relapse."* | **PMID 42981545**, *J Clin Oncol* 2026, serial ctDNA across **Euro Ewing 2012 + CombinaiR3**, **347 patients, 991 blood/tumour/bone-marrow samples**, targeted + shallow WGS. `Clinical-Trial` |

> **So, mechanistically: the state that makes a WEE1/Myt1-directed persister rationale relevant — p53
> deficiency plus prior genotoxic exposure — is the state this family's literature says is ENRICHED in the
> compartment that survives therapy and RARE in the compartment that presents at diagnosis.** Measuring
> *TP53* in the treatment-naive primary and concluding "p53-wild-type, so the endocycling route does not
> apply" would be measuring **the wrong compartment**, and that is a mechanistic statement about where the
> information lives, not a recommendation that anyone measure anything.

⚠ **Three honest discounts on the gate, stated with it.** (i) Both TP53 figures are **Ewing /
`FET::ETS`-defined cohorts — P1, not this phenotype**; the index phenotype is driver-unresolved and its own
*TP53* status is **unmeasured** (V3 §6.4, V2 night 19, and now this file: **three lanes** blocked on the same
variable). (ii) "Selection of TP53-altered clones at relapse" is a **population-level clonal-evolution
observation**, not a demonstration that any individual persister cell is p53-null — and the endocycling
paper needs the latter. (iii) **Ewing's 5.1% is for LOCALIZED disease**; the metastatic-at-diagnosis
denominator is not established from that source, and the index phenotype was metastatic from diagnosis.

**Net on claim 9. V3's sentence "the whole axis is bulk-directed and nothing here touches the persister
reservoir" should be narrowed to: the axis AS V3 MEASURED IT is bulk-directed — a CRISPR screen, two IC50
resources and two knockdown transcriptomes cannot report on a non-dividing cell — but the axis AS PUBLISHED
now has a persister-directed arm that this repository had not examined, at P3, in carcinoma lines, in vitro,
without an alkylator, and gated on a variable nobody has measured here.** Confidence that a
persister-directed WEE1/Myt1 rationale **exists in the literature**: **0.90** (read first-hand). Confidence
that it **transfers to the reservoir of this phenotype**: **0.15**. Confidence that the **TP53 gate is the
right discriminator** for whether it transfers: **0.55**.

---

## 2. What the literature actually contains on dormancy, slow-cycling persistence and endocycling

**Every PMID in this section was fetched from NCBI E-utilities in this session** via
`scripts/pubmed_fetch.py` and **read as an abstract**, except PMID 43187590, whose **full text** was read
from `PMC13870252`. **Zero fabricated identifiers.** Abstract-level reads carry `[VERIFY]`. Searches are
named so a later night can tell a coverage gap from a null (ADR-0026).

### 2a. Verification of the four PMIDs the lanes relayed unverified

**All four exist, all four resolve, and all four say what the relaying lane said they said — but three of
the four carry a Directness problem the relay did not state.**

| PMID | What it is | Verified content | ⚠ The bound the relay did not carry |
|---|---|---|---|
| **43187590** | *Cell Death Dis* **2026**, doi `10.1038/s41419-026-09305-9`, `PMC13870252` | Endocycling DTPs after genotoxic chemotherapy; WEE1/Myt1-sustained CDK1 inhibition; WEE1i or Myt1i forces mitotic catastrophe | **PC3 / DU145 / MDA-MB-231 — carcinoma, p53-mutant, in vitro only, no alkylator, "sarcoma" appears 0 times. P3.** Full detail in §1.3 |
| **28619757** | *Mol Cancer Ther* **2017**;16(9):1751-64, doi `10.1158/1535-7163.MCT-17-0040` | Palbociclib → **reversible** G1 arrest; on drug removal cells traverse within 6–24 h and are **more sensitive** to S-G2-acting agents — **doxorubicin and AZD1775**; validated in vivo in SK-LMS1 xenografts and **leiomyosarcoma PDX** | ⚠ **The lines are `SK-LMS1` (leiomyosarcoma) and `HT-1080` (fibrosarcoma), and the PDX are leiomyosarcoma — NOT round-cell, NOT fusion-driven. Directness P2 (sarcoma), not P1.** ⭐ But note what *is* in it: **doxorubicin**, a VDC/IE agent, sensitised by prior reversible arrest — a **sequence-dependent PROTECT-direction datum on the backbone**, `Preclinical-Animal` |
| **36603130** | *Cancer Res* **2023**;83, doi `10.1158/0008-5472.CAN-22-2258` | Two-step **sequential** abemaciclib → reversible G1 arrest → synchronous S-phase entry → **gemcitabine or a Wee1 inhibitor** synergistic; monitorable by PET and serum thymidine kinase | ⭐ **Rb expression measured in 1,043 sarcoma tumour specimens, 50% Rb-positive** — a real denominator for the Rb-permissiveness premise. ⚠ **Pan-sarcoma; the abstract names no round-cell subtype. P2.** ⚠ **The whole effect is SEQUENCE-dependent — it is arrest-then-RELEASE, which is the opposite schedule from concurrent arrest** |
| **36394520** | *Clin Cancer Res* **2023**;29, doi `10.1158/1078-0432.CCR-22-2587` | Ewing tumours split into two groups: **nIGF1R / high DNA-damage-tolerance / low replication stress / HIGH WEE1 / high RAD21 → insensitive**, vs **mIGF1R / HIGH replication stress / LOW WEE1 and RAD21 → sensitive to IGF1R or WEE1 inhibition** | ⭐⭐ **The most compartment-relevant paper in this family and neither lane noticed why: it includes "primary and metastatic tumors from the same patient", and reports verbatim that "the matched primary and metastatic tumors differed in IGF1R localization, levels of replication stress, and inhibitor sensitivity."** See §2c |

### 2b. ⭐⭐ What PMID 36394520 does to tonight's WEE1 reading — two findings, one convergent, one cautionary

**(i) A cross-source concordance with V3's own result, reached from human tumours rather than knockdown.**
V3's `K-52-D1` describes a fusion-positive cell running **high cyclin-E-driven replication stress with LESS
WEE1 than its substrate load warrants** — V3's words, from transcript. PMID 36394520 reports that the Ewing
tumours **sensitive** to WEE1 inhibition are exactly the ones with **high replication stress and low WEE1**.
**Two independent routes — a knockdown transcriptome in CIC lines and a protein/functional stratification of
Ewing tumours — describe the same state as the WEE1-vulnerable one.** That is a genuine corroboration of
V3's *mechanistic reading* (not of a dependency), and V3 scored that reading at 0.35; **this raises it, and
I put it at 0.50**, bounded by the fact that 36394520 is Ewing (P1), is abstract-level `[VERIFY]`, and gives
no `n` for the tumour panel in the abstract.

**(ii) The cautionary half, and it answers tonight's question directly.** ⚠⚠ **In the Ewing family,
matched primary and metastatic tumours FROM THE SAME PATIENT differed in replication stress and in
inhibitor sensitivity.** That is, in this disease family and on this exact axis, **metastatic biology
demonstrably changes the picture** — not as a theoretical concern but as a measured within-patient
difference, and the paper's own conclusion is a case for **biopsy-derived predictive biomarkers at multiple
stages of disease management**. `Preclinical-Cell`/`Preclinical-Animal` (tumour-derived cells + PDX), P1,
`[VERIFY]`. **Confidence that within-patient primary-vs-metastasis divergence on this axis is real in the
Ewing family: 0.70.** ⚠ **The matched-pair `n` is not stated in the abstract and may be very small — the
abstract says "including primary and metastatic tumors from the same patient", singular.**

### 2c. Dormancy and slow-cycling persistence IN THE ROUND-CELL / EWING FAMILY — what exists

**Named search:** `(Ewing sarcoma[tiab]) AND (dormancy OR dormant OR quiescent OR quiescence OR
"slow-cycling" OR persister OR "drug-tolerant")[tiab]` → **16 records**, of which **three** are on point.
**Separate named search for the CIC branch:** `("CIC-DUX4" OR "CIC::DUX4" OR "CIC-rearranged" OR "CIC
rearranged")[tiab] AND (metasta* OR dormancy OR persister OR quiescen* OR "minimal residual")[tiab]` →
**67 records, of which ZERO concern dormancy, persistence, quiescence or MRD** — not one title or abstract
in the whole set contains `dormanc*`, `dormant`, `quiescen*`, `persister`, `drug-tolerant`, `slow-cycl*` or
`minimal residual`, checked programmatically over all 67. ⚠ **Correction recorded rather than quietly fixed
(ADR-0025 §1): this query was first run at `--retmax 40` and returned exactly 40 records, i.e. it was CAPPED
and I nearly reported a truncated result set as a complete one. It was re-run at `--retmax 300` and the true
count is 67.** They are clinical series,
case reports, and models.

| Finding | Source | Tier | Directness | What it establishes — and what it does not |
|---|---|---|---|---|
| **Slow-cycling cells (SCCs) EXIST in Ewing sarcoma and are chemoresistant** — isolated by CFSE label-retention; compared with non-SCCs for sphere formation, cell-cycle distribution and chemoresistance; RNA-seq found genes that both inhibit cell-cycle progression and promote malignant properties | **PMID 36148888**, *Int J Oncol* 2022;61(5), doi `10.3892/ijo.2022.5428`, `PMC9529430` | `Preclinical-Cell` | **P1** | ⭐ **This is the existence proof for the reservoir state in this family, and the abstract states it is the FIRST description of SCC properties in ES.** ⚠ **Cell lines only. No tumour, no xenograft, no metastasis, no lung. The abstract's own hedge is "if confirmed."** It does **not** name a druggable dependency |
| ⭐⭐ **Suppressing the fusion INDUCES dormancy, with distinct subpopulation dynamics** — siRNA against `EWSR1/FLI1`, single-cell RNA profiling + CyTOF; three transcriptional states; **~1% dormant-like and 2–4% stem-like/neural-stem-like cells in an exponentially proliferating line AND in xenografts**; cells re-entering cycle show **enhanced stem-like** properties; prolonged-dormant cells survive via **autophagy, FAM134B-dependent** | **PMID 34997546**, *Cell Oncol (Dordr)* 2022, doi `10.1007/s13402-021-00640-x`, `PMC10959445` | `Preclinical-Cell` + `Preclinical-Animal` (xenograft identification) | **P1** | ⭐⭐ **The single most important paper for reading tonight's knockdown data.** It means a fusion-knockdown transcriptome in this family is **partly a dormancy transcriptome**, which reframes V1's p21 co-rise and V3's *WEE1* rise (§1.1 row 4). ⚠ **It is `EWSR1::FLI1`, not CIC — whether CIC-DUX4 knockdown induces dormancy is `UNEXAMINED`.** It also offers **autophagy/FAM134B**, a reservoir-directed axis **no vector in this repository has examined** |
| ⚠ **A CDK4/6 inhibitor INDUCES quiescence in this family** — abemaciclib → G1 block, Ki-67 and FOXM1 down, RB phosphorylation down; plus DNMT1 down and an interferon/antigen-presentation response; single agent reduced tumour volume in ES CDX and PDX, and **with doxorubicin, or with temozolomide + irinotecan, "durable disease control was observed"** | **PMID 30131386**, *Clin Cancer Res* 2018;24(23), doi `10.1158/1078-0432.CCR-18-1256`, `PMC6279561` | `Preclinical-Cell` + `Preclinical-Animal` | **P1** | ⚠⚠ **Direction-conflicted and kept that way.** It supplies the reservoir-side hazard for the arrest class (§1.1 row 7) **and** an in-vivo P1 combination result with **doxorubicin, a VDC/IE agent**, pointing the other way. ⚠ **Concurrent vs sequential NOT STATED in the abstract → `[VERIFY]`.** ⭐ Note also the **interferon/antigen-presentation** half, which is a V3→V4 bridge datum this file does not own |
| **Two distinct cell states in Ewing, and the G2/M programme sits in the PROLIFERATIVE one** — `CD44`-high cells: spindle, migratory, EMT/TNFα-NF-κB/hypoxia/angiogenesis/ROS, **glutathione-metabolism and ferroptosis pathways enriched**; `CD99`-high cells: **E2F targets, G2/M checkpoint, mTORC1, DNA repair, OXPHOS**, higher proliferation and clonogenicity, and **greater sensitivity to doxorubicin** | **PMID 42925917**, *J Proteomics* 2027 (online 2026), doi `10.1016/j.jprot.2026.105752` | `Preclinical-Cell` (multi-omic) | **P1** | ⭐ **A published cell-state assignment that puts tonight's axis where the lanes said it was: the G2/M-checkpoint and E2F programme is enriched in the PROLIFERATIVE `CD99`-high state, and the stress-adaptive/invasive `CD44`-high state is the glutathione/ferroptosis one.** ⚠ **`CD44`-high is NOT a dormant or persister state** — it is an invasive/stress-adaptive state, and conflating the two would be exactly the error this file exists to prevent. Cell lines, abstract-level `[VERIFY]` |
| **No endocycling / endoreduplication literature in round-cell sarcoma at all** | Named search: `(sarcoma OR "round cell")[tiab] AND (endocycling OR endoreduplication OR endoreplication OR "polyploid giant" OR "mitotic bypass")[tiab]` → **6 records**, nearest is **PMID 41297660** (*Cancer Lett* 2026, polyploid giant cancer cells in **undifferentiated pleomorphic sarcoma** — a complex-karyotype entity, not round-cell) | — | **P2 at best** | ⚠ **`UNEXAMINED`, by a named search: endocycling has never been looked for in a round-cell sarcoma.** This is a coverage gap, not a null — and it is the gap `[FH-N20.4]` and my `[FH-M20.1]` both sit in |

### 2d. Pulmonary metastasis and MRD in this family — what exists, and what is simply absent

| Finding | Source | Tier | What it adds to the compartment question |
|---|---|---|---|
| ⭐⭐ **Persistent on-therapy ctDNA and *TP53* variants mark the worst metastatic outcomes; lung-only metastatic disease with low ctDNA and favourable genomics is a distinct INTERMEDIATE-risk group** — prospective, **140 localized + 255 metastatic** patients; elevated baseline ctDNA associated with stage, size, site, **indeterminate pulmonary nodules** and metastatic pattern, and with inferior outcome in both localized (HR 2.36) and metastatic (HR 2.15) disease | **PMID 42743455**, *J Clin Oncol* 2026, COG **AEWS1221** + **LEOPARD**, doi `10.1200/JCO-26-00285` | **`Clinical-Trial`** | ⭐ **This is the strongest MRD-compartment datum in the family and it UPGRADES v3's Forward Hypothesis 2** (fusion-agnostic ctDNA kinetics as an MRD monitor) **from `Mechanistic` to `Clinical-Trial` at P1** — prospectively validated, in this family, with **persistent on-therapy ctDNA** (an MRD quantity, not a bulk one) carrying prognostic weight. ⚠ **`None direct` in CIC-rearranged sarcoma, and the junction-specific assay remains unavailable where no fusion is confirmed** — v3's atypical-case caveat stands unchanged. ⚠ **Prognostic ≠ a monitoring recommendation for anyone** |
| ⭐ ***TP53*-altered clones are selected at relapse**; ctDNA recapitulates the genomic landscape and reveals **intrapatient heterogeneity** vs matched biopsy; blood and bone-marrow plasma highly concordant; TP53/STAG2 LOF and/or CDKN2A focal deletion at diagnosis defines an independent molecular high-risk group (EFS HR 3.6, OS HR 4.3) | **PMID 42981545**, *J Clin Oncol* 2026, **Euro Ewing 2012 + CombinaiR3**, **347 patients / 991 samples**, doi `10.1200/JCO-26-00280` | **`Clinical-Trial`** | ⭐⭐ **The compartment-specific evidence behind §1.3's gate.** It is also the strongest published support in this family for the premise v3 built its whole analysis on — that **the relapse-seeding population differs molecularly from the diagnostic one** — and it supports it with **clonal selection**, which is v3's own "pre-existing clone outgrowth" competing explanation **partially vindicated rather than refuted**: selection of a TP53-altered clone is clonal evolution, not necessarily a reversible persister state |
| **Pathogenic *TP53* in 5.1% of localized Ewing** (*STAG2* 7.6%, recurrent CNAs 63.1%; **n = 351**); in multivariable analysis **only *STAG2*** stayed prognostic | **PMID 41183255**, *J Clin Oncol* 2025, COG **AEWS18B1-Q**, doi `10.1200/JCO-25-00157` | **`Clinical-Trial`** | The denominator for §1.3's gate at diagnosis. ⚠ **Localized disease only** |
| ⭐ **A deep proteomic atlas spanning primary, relapsed and metastatic tumours in this family** — **170 tumour samples from 74 patients**, >10,000 proteins; **"ferroptosis pathways may be associated with chemotherapy response"**; molecular subclasses linking immune landscape, DNA-damage repair and ubiquitin proteins to outcome; multiplexed IF associating neutrophils with worse and macrophages/T cells with better prognosis | **PMID 41813675**, *Nat Commun* 2026, doi `10.1038/s41467-026-70449-5` | `Preclinical-Cell`/translational (human tumour proteomics) | ⭐⭐ **The named resource for `[FH-M20.2]`.** Both lanes said their single biggest gap was **protein** — V3 §6.5 verbatim: *"WEE1 PROTEIN or kinase activity anywhere"* is not established, and its `[FH-N20.1]` falsifier (a) is exactly a protein question. **This is primary-vs-relapse-vs-metastasis PROTEIN in the Ewing family, already published.** ⚠ **Ewing, not CIC. Whether the deposited data are reusable and whether WEE1/PKMYT1/CCNE1 are quantified in them is NOT ESTABLISHED — I did not open the supplementary data** |
| **Primary vs metastatic Ewing transcriptomes, assembled from 7 GEO series** — **37 metastatic and 82 primary** tumour samples; metastatic ES characterised by upregulated **lung surfactant proteins and secretoglobins** and downregulated ECM organisation | **PMID 42355429**, *Life (Basel)* 2026, doi `10.3390/life16060901` | `Preclinical-Cell` (computational meta-analysis) | ⚠⚠ **Named as a resource and simultaneously as a WARNING, because the headline result is most parsimoniously explained as CONTAMINATION, not biology: "lung-associated surfactant proteins and secretoglobin family members" are the marker genes of NORMAL LUNG EPITHELIUM, and the metastatic samples are resected lung metastases.** Anyone running a primary-vs-metastasis bulk-expression contrast in this family **must declare a normal-lung-admixture control before the run** (ADR-0030), or they will rediscover surfactant. **I am recording this so a later night does not.** The p < 0.05 / \|log ratio\| > 0.1 threshold is also very permissive |
| **Sarcoma metastasis follows different principles from the carcinoma paradigm, and DORMANCY is named as a central unresolved gap** — review: mesenchymal origin, intrinsic motility/plasticity without a classic EMT requirement, metastasis-initiating cells, immunosuppressive macrophage-rich TME, **strong predilection for pulmonary metastasis**, CTC/liquid-biopsy limits; concludes that resolution of "plasticity, epigenetic states, microenvironmental interactions, and **dormancy**" is essential | **PMID 42474749**, *Cancer Metastasis Rev* 2026, doi `10.1007/s10555-026-10360-z` | `Mechanistic` (review — cited for the state of the field, not as primary evidence) | ⭐ **Independent, 2026, field-level confirmation that the gap this file reports is a real gap and not a search failure on my part.** ⚠ **A review is not evidence; it is cited for what the field says is missing** |
| **"Lung-induced dormancy" is a recognised mechanism in sarcoma — in OSTEOSARCOMA, with explicitly thin longitudinal data** — scoping review, 43 reports (30 in vivo, 8 in vitro, 5 observational), PRISMA-ScR; dormancy reactivation by inflammatory pathways and immune activation; **"the paucity of longitudinal data on lung dormancy warrants caution"** | **PMID 40676851**, *Technol Cancer Res Treat* 2025, doi `10.1177/15330338251359716` | `Mechanistic` (review) | **P2 — osteosarcoma is a different, complex-karyotype entity.** ⚠ It establishes that **pulmonary dormancy is studied in bone sarcoma and NOT in round-cell sarcoma**, and that even where it is studied the longitudinal evidence is thin |
| **Metastatic disease at presentation is the strongest adverse prognostic factor across undifferentiated small round-cell sarcomas** (p = 0.007); 90 cases, 14 non-Ewing including **5 CIC::DUX4 and 5 fusion-negative SRCS** | **PMID 42125688**, *Front Oncol* 2026, doi `10.3389/fonc.2026.1752091` | `Clinical-Trial`-adjacent (retrospective single-centre series) | A **second** small series touching the index phenotype's bin (5 fusion-negative SRCS, alongside PMID 38703529's 13). ⚠ **No compartment or dormancy biology whatsoever** — it is anatomy, genotype and outcome |

### 2e. ⚠ The GPX4 / ferroptosis line — two new 2026 papers, and they move `CASE-BASELINE.md` §4's reservoir axis in OPPOSITE directions

`CASE-BASELINE.md` §4 models the reservoir as **slow-cycling, epigenetic/reversible, GPX4-dependent**, and
`chemosensitivity-ddr-cellstate-layer.md` carries a standing `[VERIFY]` on the word **"disjoint"** — because
GPX4 is a dependency in 27/27 **bulk** Ewing lines, so it cannot by itself mark a persister-selective arm.
**Two papers found tonight bear on that, and neither closes it:**

- **PMID 42865994** (*Front Oncol* 2026, doi `10.3389/fonc.2026.1945631`): via DepMap, **Ewing lines show
  SELECTIVE sensitivity to loss of selenium-metabolism genes and to `GPX4` knockout relative to other
  cancer lineages**, confirmed with GPX4 inhibitors, **targeted degraders** and genetic knockout; **`FSP1`
  expression level determines the magnitude of the ferroptotic response.** `Preclinical-Cell`, P1.
  ⚠⚠ **This supports selectivity on the LINEAGE axis and says NOTHING about the reservoir-vs-bulk axis** —
  its cells *are* bulk lines. **The layer's `[VERIFY]` on "disjoint" therefore stands unchanged**, and I am
  recording that explicitly so the new paper is not misread as clearing it. ⭐ What it **does** add that the
  repository did not carry: **`FSP1` as a named modifier**, and **GPX4 degraders as existing tools.**
- **PMID 40705089** (*Clin Cancer Res* 2025, doi `10.1158/1078-0432.CCR-24-1778`): DFMO-mediated polyamine
  depletion **inhibits Ewing sarcoma METASTASIS by inducing ferroptosis** — in an **orthotopic
  implantation/amputation metastasis model**, with sphere-formation and soft-agar clonogenicity profoundly
  affected and the ferroptosis mechanism validated by lipid peroxidation and rescue with ferrostatin-1 and
  liproxstatin-1. `Preclinical-Animal`, **P1**. ⭐ **This is the closest thing in the family to a
  reservoir/colonisation-directed intervention with in-vivo metastasis as the endpoint.**
  ⚠⚠ **And it contains a result that cuts against this repository's own arrest-hazard framing and is kept
  for that reason: "DFMO causes a cell cycle arrest" — an arrest-class effect — and it INHIBITED metastasis
  rather than protecting it.** ⚠ **No alkylator was tested → `UNEXAMINED` on the alkylator axis, not
  `UNSUPPORTED`.** ⚠ Abstract-level `[VERIFY]`; no round-cell-family human data.

> **Net: the ferroptosis axis is the one place where the round-cell-family literature has moved toward the
> reservoir compartment in 2025–2026, while the cell-cycle axis the two lanes worked tonight has not.**
> That is an observation about where published effort is going, **not** a ranking — and `L-W1-K3`'s standing
> cautions mean nothing here leaves this repository as a lead.

---

## 3. The phenotype lens — BLUNT / PROTECT / UNTOUCHED, or `UNEXAMINED`, per item I advance

**The subtype studied is the chemo-RESPONSIVE one: >95% necrosis to first-line VDC/IE and complete
radiographic response of relapsed lung nodules to four cycles of ifosfamide** (`CASE-BASELINE.md` §2).
**A lead that would blunt that response is a hazard however good its mechanism.**

> **The two words are kept strictly apart, and I audited my own table for the night-17 vocabulary defect
> V3 recorded in its §4.1.3:** **`UNEXAMINED` = nobody looked; a coverage gap; NO confidence is assignable;
> and it is NEVER written as `UNTOUCHED`.** **`UNSUPPORTED` = looked, with a NAMED search, and it failed.**
> **`UNTOUCHED` must be EARNED** — it is written only where the item is of a kind that cannot touch
> alkylator pharmacology at all, and the reason is given.
> **Disease-level reasoning only. Nothing below is about a person, a regimen, a dose, a schedule or timing.**

| # | Item I advance | Call | Confidence | Basis |
|---|---|---|---|---|
| M1 | **The compartment grading itself** — 8 of 10 of tonight's claims are `BULK-BOUND` or compartment-invariant wiring statements | **`UNEXAMINED`** | — | A meta-claim about measurement compartments. **No pharmacology attached, so there is nothing to blunt or protect.** Not `UNSUPPORTED` |
| M2 | ⚠⚠ **The WEE1/Myt1 ENDOCYCLING-PERSISTER reassignment** (PMID 43187590, full text read) | 🟢 **PROTECT-direction**, and **`UNEXAMINED` for any alkylator** | **0.40** on direction — *lower than V3's 0.60 for the bulk arm, deliberately* | The mechanism acts on cells that have **already survived** a genotoxic, so on its face it cannot antagonise the kill that produced them. ⚠ **But the state was induced by cisplatin / etoposide / doxorubicin, NOT by an oxazaphosphorine; the cells are p53-mutant carcinoma lines; it is in vitro only; and the authors themselves say in-vivo relevance is untested.** ⚠ **A concurrent-exposure version of the same idea has no data at all** |
| M3 | **The *TP53* compartment gate** — p53-deficiency is required for the endocycling route; the family is 5.1% *TP53*-mutant at diagnosis (PMID 41183255) but selects *TP53*-altered clones at relapse (PMID 42981545) | **`UNEXAMINED`** | — | A **stratification** variable, not an intervention. ⚠ **Three lanes are now blocked on the same unmeasured variable** — V3 §3.3.3, V2 night 19, and this file |
| M4 | ⚠⚠ **NEW HAZARD, and it is a COMPARTMENT hazard rather than a pharmacological one: lowering the fusion's output is a published route INTO dormancy in this family** (PMID 34997546 — `EWSR1/FLI1` suppression induced two dormant populations; prolonged-dormant cells survive by FAM134B-dependent autophagy; cells re-entering cycle are MORE stem-like) | 🔴 **BLUNT-direction, at the compartment level** — **and `UNEXAMINED` as a tested interaction** | **BLUNT-direction 0.30 / no net 0.60 / sensitise 0.10.** Confidence the Ewing observation is real: **0.70** (`[VERIFY]`, abstract) | ⚠⚠ **This bears on V1's and V3's ENTIRE "throttle the oncogenic programme" premise, not on one compound.** BETi, p300/CBP inhibition, CDK9/BTX-A51 and any fusion-directed degrader or ASO all act by lowering fusion output — **and in this family that is a characterised route into a slow-cycling, autophagy-dependent state that an S-phase-dependent alkylator cannot reach.** ⚠ **P1 (`EWSR1::FLI1`), not CIC — whether CIC-DUX4 knockdown induces dormancy is `UNEXAMINED`.** ⚠ **No experiment anywhere combines fusion suppression with an alkylator in this family.** ⚠ It is **not** an argument against those agents — a smaller, dormant reservoir may be better than a large cycling tumour, and nothing here measures the trade |
| M5 | ⚠ **A CDK4/6 inhibitor INDUCES quiescence in this family and thereby may ENLARGE the untreatable compartment** (PMID 30131386) | ⚠ **DIRECTION-CONFLICTED — the class is NOT `UNTOUCHED`** | **reservoir-enlargement 0.35 / durable-control-in-combination 0.40, NOT NETTABLE** | The same paper reports **"durable disease control"** for abemaciclib **with doxorubicin** (a VDC/IE agent) or with TMZ + irinotecan in ES CDX and PDX. ⚠ **Concurrent vs sequential NOT STATED → `[VERIFY]`, full text not read.** ⚠ **Reservoir-enlargement and alkylator-blunting are DIFFERENT hazards and must not be merged** — one is about compartment size, the other about pharmacodynamics |
| M6 | **Arrest-then-RELEASE sensitises Rb-positive sarcoma to doxorubicin and to a WEE1 inhibitor** (PMIDs 28619757, 36603130 — both verified live this session) | 🟢 **PROTECT-direction under a SEQUENTIAL schedule only** | **0.55** that the sequential effect is real in sarcoma; **≤ 0.20** that it transfers to round-cell | ⚠⚠ **Directness is P2, not P1 — `SK-LMS1` is leiomyosarcoma, `HT-1080` is fibrosarcoma, the PDX are leiomyosarcoma, and 36603130 is pan-sarcoma with no round-cell subtype named.** ⭐ **Both lanes treated these as supporting a schedule argument; neither recorded that they are not round-cell.** ⭐ **50% of 1,043 sarcoma specimens are Rb-positive** (36603130) — a real denominator for the Rb-permissiveness premise, **and Rb status in this tumour class is unmeasured** |
| M7 | **Persistent on-therapy ctDNA and baseline ctDNA burden are prospectively validated prognostic quantities in this family, including a lung-only metastatic intermediate-risk group** (PMIDs 42743455, 42981545) | ⚪ **UNTOUCHED — and EARNED** | **0.80** | A **measurement**, not an agent: a plasma assay has no pharmacology and cannot interact with an alkylator. ⚠ **Prognostic stratification in a trial cohort is not a monitoring recommendation for anyone** (`SCOPE.md`). ⚠ **`None direct` in CIC-rearranged sarcoma; the junction assay is unavailable without a confirmed fusion** |
| M8 | ⭐ **Lung is the metastatic compartment where V1's dietary exposure ceiling is STRONGEST** — the high tissue concentrations are gut-lumen/portal, which a systemically-perfused pulmonary nodule does not share | ⚪ **UNTOUCHED at achievable exposure — for the ARREST route ONLY** | **0.90** / **≤ 0.05** at a systemic site (V1's numbers, carried, not recomputed) | **Strengthens V1's `L-V1-ARREST-ROUTE-EXPOSURE-CEILING` rather than qualifying it.** ⚠⚠ **Does NOT bound the non-arrest BLUNT routes** — curcumin's ~1 µM ROS/JNK effect (PMID 12097302, V1's read) and the Nrf2/ALDH axis sit 1–2 orders lower and stay live hazards |
| M9 | **Polyamine depletion inhibits Ewing METASTASIS by inducing ferroptosis, in an orthotopic metastasis model** (PMID 40705089) | **`UNEXAMINED`** on the alkylator axis | — | `Preclinical-Animal`, P1. ⚠ **No alkylator tested anywhere in it.** ⚠ Note the internal tension kept rather than smoothed: **DFMO "causes a cell cycle arrest" and still inhibited metastasis** — an arrest-class agent on the *helpful* side of a metastasis endpoint |
| M10 | **GPX4/`FSP1` ferroptotic vulnerability is selective in Ewing on the LINEAGE axis** (PMID 42865994) — **but the reservoir-vs-bulk "disjointness" premise remains `UNSUPPORTED`** | **`UNSUPPORTED`** for disjointness (named reasoning + named search); **`UNEXAMINED`** for reservoir-vs-bulk | 0.80 that lineage selectivity is as reported | ⚠⚠ **Recorded specifically so the 2026 paper is NOT misread as clearing `chemosensitivity-ddr-cellstate-layer.md`'s standing `[VERIFY]` on "disjoint": its cells ARE bulk lines.** ⭐ New to this repository: **`FSP1` as a named response modifier, and GPX4 DEGRADERS as existing tools** |
| M11 | ⚠ **Methodological: a primary-vs-metastasis bulk-expression contrast in this family will recover NORMAL-LUNG markers unless an admixture control is pre-declared** (PMID 42355429's surfactant/secretoglobin result) | n/a — methodology | **0.75** that contamination is the more parsimonious explanation of that specific result | Recorded so a later night does not rediscover surfactant proteins as metastatic biology. ⚠ **I did not re-analyse the data; this is a reading of the published result** |
| M12 | ⭐⭐ **Within-patient primary-vs-metastasis divergence in replication stress, WEE1 level and inhibitor sensitivity, in Ewing** (PMID 36394520) | **`UNEXAMINED`** on the alkylator axis | **0.70** that the divergence is real in the Ewing family | **The direct answer to "does metastatic biology change the picture": on this exact axis, in this family, it measurably does.** ⚠ Matched-pair `n` not stated in the abstract and may be a single patient; `[VERIFY]` |

**COUNTS — 12 items, every one carrying a call:**
🔴 **BLUNT-direction 1** (M4) · 🟢 **PROTECT-direction 2** (M2, M6) · ⚪ **UNTOUCHED, earned 2** (M7, M8) ·
⚠ **DIRECTION-CONFLICTED, not nettable 1** (M5) · **`UNSUPPORTED` 1** (M10, on its disjointness leg) ·
**`UNEXAMINED` 4** (M1, M3, M9, M12) · **methodology 1** (M11).

> ⚠⚠ **The honest summary of this table is NOT reassuring, and it is a different shape from either lane's.**
> The one **BLUNT** call is **new tonight, is at the compartment level, and it lands on the premise shared by
> V1 and V3 rather than on a single compound**: in this tumour family, **lowering the fusion's output is a
> published route into a dormant, autophagy-dependent state**, and every "throttle the programme" lever acts
> by lowering the fusion's output. **It is `UNEXAMINED` as a tested interaction and must not be stated more
> strongly than that** — but it is the first time this project has had a mechanistic reason why a V1/V3-class
> success could make the reservoir problem worse rather than better, and **it was found by asking the
> compartment question, not the pharmacology question.**

---

## 4. Metastatic- and MRD-specific Forward Hypotheses

**None of these is evidence.** Each is tagged `Theoretical` or `Mechanistic`, each names what would kill it,
and three of the four name a **resource already public or already on disk** so the test is runnable in
silico. **The confirmatory lane's contraction above does not prune this lane** (golden rule 5). **None is a
treatment proposal, and none is about any person.**

### `[FH-M20.1]` — This family has TWO persister states, not one, and *TP53* decides which; only one of them is WEE1/Myt1-dependent · `Mechanistic`

**Statement.** `CASE-BASELINE.md` §4 models a single reservoir — "slow-cycling, epigenetic/reversible,
GPX4-dependent". The published mechanism says there are **two mutually exclusive fates** for a cell that
bypasses mitosis after genotoxic damage, and **p53 selects between them**: in a **p53-proficient** cell,
bypass leads to **permanent arrest / senescence** — a quiescent, 2N-or-4N, **WEE1-indifferent** state; in a
**p53-deficient** cell it leads to **continued endocycling** — a polyploid, proliferating-in-a-sense,
**WEE1/Myt1-DEPENDENT** state (PMID 43187590, full text). **If so, then in a family that is ~95%
*TP53*-wild-type at diagnosis (PMID 41183255, n = 351) but selects *TP53*-altered clones at relapse
(PMID 42981545, 347 patients / 991 samples), the WEE1/Myt1-dependent reservoir is NOT the one that forms
after first-line therapy — it is the one that may form after repeated therapy, in the compartment where
p53-altered clones have been selected.** That predicts the reservoir's vulnerability profile **changes with
line of therapy**, which no artifact in this repository currently models.

**Confidence 0.25** that this two-state model is the right frame for round-cell sarcoma. (0.90 that the
two-fate mechanism is as published; 0.25 that it transfers to this family.)

**FALSIFIERS, any one of which kills it.** (a) **DNA-content or single-cell ploidy measurement of a
round-cell sarcoma persister derivative shows POLYPLOIDY in a *TP53*-wild-type background** — the endocycling
route would then not require p53 loss and the gate is void. (b) **WEE1 or Myt1 inhibition kills
p53-wild-type persisters as efficiently as p53-mutant ones** in any model — the gate is void. (c) ***TP53*
alteration is NOT enriched at relapse in non-Ewing round-cell sarcoma**, which would confine the compartment
shift to `FET::ETS` disease. (d) **Round-cell persisters are shown to be G0/G1 2N with no endoreduplication**
— which kills the endocycling half outright and is also V3's own `[FH-N20.4]` falsifier, reached
independently.

**In-silico first step, naming the resource.** **DepMap 24Q4**: ask whether `WEE1` and `PKMYT1` gene effect
differs by *TP53* hotspot/damaging status **within the 27 Ewing-subtype CRISPR lines** and pan-cancer, with
the adequacy gate, estimator, thresholds and `no-call` handling pre-declared (ADR-0030/0031) and the
`no-call`-is-not-wild-type contamination declared in advance, as V3 did for `K-52-F1`. ⚠ **This is a
near-duplicate of `K-52-F1` on a different assay (gene effect, not `LN_IC50`) and it answers only the BULK
question — declared in advance as crediting no night, and as being unable to speak for the reservoir at
all.** ⚠ **The CIC branch has `n = 0` in that matrix, so it would be an Ewing-proxy P1 number** (ADR-0031).

### `[FH-M20.2]` — ⭐ The *WEE1* rise on fusion knockdown is a DORMANCY-ENTRY signature, and this is cheaply decidable on data already on disk · `Mechanistic`

**Statement.** V3's `K-52-D1` found *WEE1* rising 4/4 on CIC-DUX4 knockdown while the execution module
fell; V1's `K-54-C2` found *CDKN1A*/p21 rising 4/4 alongside it, and both lanes concluded the
"growth-arrest response" alternative is unexcluded and more parsimonious. **This hypothesis says the
alternative is not merely an arrest response but specifically a DORMANCY-ENTRY response, because in this
tumour family suppressing the fusion is a published, single-cell-characterised route into dormancy
(PMID 34997546: siRNA against `EWSR1/FLI1` → two dormant populations D1/D2; prolonged-dormant cells survive
via FAM134B-dependent autophagy; re-entering cells are more stem-like).** If true, **V3's *WEE1* result is
not a statement about fusion regulation at all — it is the first transcript this project has measured in a
cell entering the reservoir state**, which would move it from "wiring claim, no therapeutic content" to
"the only reservoir-adjacent measurement in the repository."

**Confidence 0.30** that the dormancy-entry reading is the right one. (0.70 that PMID 34997546's Ewing
observation is real; 0.30 that CIC-DUX4 knockdown does the same thing.)

**FALSIFIERS.** (a) The **autophagy/dormancy programme PMID 34997546 defines — `FAM134B` and the autophagy
gene set — does NOT rise** in the `GSE248116` fusion-knockdown contrasts; the dormancy-entry reading fails
and direct regulation survives. (b) ***WEE1* rises in the `dGBP1` p300-degrader arm of the same series too**
→ the rise is a generic consequence of perturbing the programme, not of fusion loss. (c) ***WEE1* rises but
the dormancy programme does not, while p21 does** → it is an arrest response without dormancy, which
distinguishes nothing and leaves both lanes exactly where they are.

**Design, runnable in silico and cheap — and it is NOT a duplicate of V3's `[FH-N20.1]` falsifier (d).**
`GSE248116` is **already on disk** and already reproduced to 0.0000 by two lanes, so the estimator,
pseudocount, floor and bars are fixed and commensurable. Score the four `siQ`/`siS` contrasts **and the
`dGBP1` p300-degrader arm V3 excluded and did not read** against (i) the 20-gene replication panel
(comparator, already defined), (ii) `CDKN1A` (already computed, +1.48 margin), and (iii) **a pre-declared
dormancy/autophagy panel taken from PMID 34997546 by reading that paper's gene list rather than inventing
one.** V3's falsifier (d) tests only the degrader arm; **adding the dormancy panel is what converts a
"confound" into a positive, directional claim either way.** ⚠ **Pre-register the panel from the source
before opening the matrix, or the test is unfalsifiable.** ⚠ **The reading cannot distinguish dormancy from
senescence on transcript alone; declare that limit in the script.**

### `[FH-M20.3]` — ⭐⭐ The protein question both lanes named as their biggest gap is already answerable on a published human dataset that spans the compartments · `Theoretical`

**Statement.** V3's §6.5 records that **"WEE1 PROTEIN or kinase activity anywhere"** could not be
established, and its `[FH-N20.1]` falsifier (a) is *"WEE1 PROTEIN does not fall with the transcript"* — the
joint it calls its own weakest. **PMID 41813675 (*Nat Commun* 2026) is a deep mass-spectrometry proteomic
analysis of 170 tumour samples from 74 patients spanning PRIMARY, RELAPSED and METASTATIC Ewing sarcoma,
quantifying >10,000 proteins.** The hypothesis: **if the fusion suppresses WEE1 and raises its substrate
load, then WEE1 protein should sit LOW relative to cyclin E1 / CDK1 protein in fusion-positive primaries,
and the WEE1 : cyclin-E1 protein ratio should DIFFER between primary and metastatic/relapsed samples** — the
within-patient divergence PMID 36394520 reports at the level of replication stress and WEE1 level.

**Confidence 0.20** that the ratio differs by compartment as stated — deliberately low, because this is a
prediction about a dataset I have not opened.

**FALSIFIERS.** (a) **WEE1 protein does not differ between primary and metastatic/relapsed samples** → no
protein support for the compartment reassignment. (b) **WEE1 protein tracks cyclin E1 protein positively
rather than inversely** → V3's "brake running near its limit" reading fails at protein, which is the level
that matters. (c) **WEE1 and/or PKMYT1 are not quantified in the dataset at all** → a coverage gap, not a
null (ADR-0026), and the hypothesis stalls on a named resource rather than dying.

⚠⚠ **Three limits stated with it.** The cohort is **Ewing (`FET::ETS`), not CIC and not the fusion-negative
stratum** — P1. **Whether the deposited data are reusable, and whether WEE1/PKMYT1/CCNE1/CDKN1A are among
the quantified proteins, is NOT ESTABLISHED — I did not open the supplementary data or any proteomics
repository deposit.** And a **bulk tumour proteome is still a bulk measurement**: it can compare compartments
by *site*, and cannot isolate a persister population within either.

### `[FH-M20.4]` — Arrest-class agents are hazardous in this phenotype for a SECOND, compartment-level reason that is not blunting, and it is separately testable · `Mechanistic`

**Statement.** The repository's arrest-class hazard (`salvage-0001 S-A3`, now joined by CDK2i) is a
**pharmacodynamic** claim: arrest takes cells out of cycle, and the response this phenotype demonstrated
requires cycling cells. Both lanes have now correctly narrowed that to **"BLUNT under concurrency."**
**This hypothesis proposes a second, independent hazard on the same class that concurrency-narrowing does
not touch: a CDK4/6 inhibitor DEMONSTRABLY INDUCES QUIESCENCE in this tumour family (PMID 30131386 —
abemaciclib, G1 block, Ki-67 and FOXM1 down), and slow-cycling cells in this family are chemoresistant
(PMID 36148888). So an arrest-class agent may ENLARGE the drug-tolerant compartment, which is a hazard even
on a schedule where it does not blunt anything — and it would be invisible to every assay either lane ran,
because every one of them measures bulk proliferation.**

**Confidence 0.30** that the compartment-enlargement effect is real and material in this family. ⚠ **And it
is explicitly NOT an argument against the class** — PMID 30131386's own in-vivo result is durable disease
control in combination with doxorubicin, and **no study anywhere measures reservoir size as an endpoint
after arrest-class exposure.**

**FALSIFIERS.** (a) **Label-retaining slow-cycling-cell frequency (the CFSE assay of PMID 36148888) is
UNCHANGED or REDUCED** in round-cell sarcoma lines after CDK4/6- or CDK2-inhibitor exposure and washout →
the hazard does not exist. (b) **The slow-cycling cells induced by arrest are NOT chemoresistant** → the
enlargement is harmless. (c) **An in-vivo arrest-then-alkylator schedule shows no increase in residual
disease** → the hazard does not survive to an animal endpoint.

**In-silico first step, naming the resource.** `GSE291596` (tagtociclib vs DMSO in `CIC01`/`CIC02`) is
**already opened by V1 and already gated**. Score the pre-declared slow-cycling / dormancy panels from
PMIDs 36148888 and 34997546 in the treated arms. ⚠⚠ **With the limit V1 already recorded stated FIRST, not
after: `GSE291596` carries NO treatment protocol, NO growth protocol and NO exposure time at sample level,
so a negative cannot distinguish "no effect" from "too early to see it" — which bounds this test before it
is run and is the reason it is proposed as a first step, not a decider.**

---

## 5. What I could not establish — with calibrated confidences

1. **Whether the relapse-seeding compartment in THIS phenotype is slow-cycling/quiescent, senescent, or
   endocycling.** This is the central unknown and it is unchanged from v3 and from `CASE-BASELINE.md` §2's
   "Unmeasured" row. ⚠ **What IS new tonight is that there are now three candidate states rather than one,
   and they have DIFFERENT vulnerability profiles** (§4 `[FH-M20.1]`). Confidence that the reservoir is
   slow-cycling as `CASE-BASELINE.md` §4 models it: **0.55** — down from the layer's implicit near-certainty,
   because the endocycling alternative is now published and verified. Confidence that **any** of the three
   is established **for this phenotype: 0.00 — nothing has been measured.**
   **Searched:** PubMed `[tiab]` across six named queries (§2). **NOT searched:** bioRxiv/medRxiv beyond
   PubMed's own index, Embase, conference abstracts, GEO for persister/dormancy series in round-cell
   sarcoma, any single-cell atlas.
2. **Any dormancy, persister, quiescence or MRD study in CIC-rearranged or fusion-negative round-cell
   sarcoma.** A named search returned **~41 CIC-metastasis records and ZERO on any of those four concepts.**
   Confidence that this is a genuine field-level gap rather than a search failure: **0.85**, supported
   independently by PMID 42474749's own conclusion that dormancy is an unresolved gap across sarcoma.
3. **Whether CIC-DUX4 knockdown induces dormancy the way `EWSR1/FLI1` knockdown does** (PMID 34997546).
   `UNEXAMINED`. This is the load-bearing transfer for `[FH-M20.2]` and for the M4 hazard call, and it is
   **P1, not P0**. Confidence it transfers: **0.30.**
4. **WEE1, PKMYT1, cyclin E1 or p21 at PROTEIN level, in any compartment, in this disease.** Everything in
   both lanes and everything in this file is transcript, gene effect, occupancy or IHC-of-one-protein.
   **This is the gap `[FH-M20.3]` names a resource for, and the resource is NOT OPENED.**
5. **Whether PMID 41813675's proteomic data are reusable and whether the genes of interest are quantified
   in them.** `NOT ESTABLISHED` — supplementary data and any proteomics-repository deposit were **not
   opened**. **NOT searched:** PRIDE, ProteomeXchange, the paper's data-availability statement.
6. ***TP53* status in this tumour class**, in any compartment. **Three lanes are now blocked on it** (V3
   §3.3.3, V2 night 19, this file §1.3). ⚠ **And this file sharpens what the join would and would not buy:
   a pan-cancer or DepMap *TP53* join answers the BULK question only, and the compartment question needs
   *TP53* measured in the compartment that survived therapy — which no public dataset for this family
   provides.** Confidence that a *TP53* × WEE1 join in DepMap would resolve the reservoir question: **0.10.**
7. **`Rb` / `RB1` status in this tumour class.** PMID 36603130 establishes that **50% of 1,043 sarcoma
   specimens are Rb-positive** and the whole arrest-then-release PROTECT argument (M6) is **Rb-dependent**,
   with RB-null cells explicitly not protected. **Rb status here is unmeasured and no lane has named it.**
   Confidence it is knowable from public data for this class: **0.20.**
8. **Whether the matched primary-vs-metastasis divergence in PMID 36394520 rests on one patient or several.**
   The abstract says *"primary and metastatic tumors from the same patient"* and gives no `n`.
   **Full text NOT read.** This bounds the strength of the single best answer I have to the question I was
   asked. Confidence the divergence is real in the Ewing family: **0.70**; that it is adequately powered in
   that paper: **0.30.**
9. **Whether a complete radiographic response of pulmonary nodules is a pathologic response.**
   Carried unchanged from `chemosensitivity-ddr-cellstate-layer.md` §10.4 and from `CASE-BASELINE.md` — the
   lung is a confounded imaging compartment after whole-lung irradiation. **This matters more for THIS file
   than for the layer, because the entire premise that "the bulk problem is solved and only the reservoir
   remains" rests on that response being as deep as it looked.** Confidence: **unchanged, not re-derived.**
10. **Any MRD-setting or maintenance-setting trial of a checkpoint-abrogating or arrest-class agent in this
    family.** Not found. ⚠ **`NCT05275426` is a relapsed/refractory measurable-disease trial and is
    structurally unable to test an MRD hypothesis** (§1.1 row 10). **Searched:** nothing new on
    ClinicalTrials.gov this session — **I did NOT run a registry query**, and every trial fact in this file
    is attributed to V1, V3 or the orchestrator with their timestamps, **not re-verified by me.**
    ⚠ **Perishable: any reader must re-verify those live.**
11. **Full text of everything except PMID 43187590.** Fourteen abstracts were read live from NCBI this
    session; **one full text was read (PMC13870252).** Everything else is **abstract-level `[VERIFY]`.**
12. **Whether `FAM134B`/autophagy, `FSP1`, or polyamine depletion belong to any current vector.** They do
    not map cleanly onto V1–V4, and **no fifth vector may be created** (golden rule 8). Flagged as candidate
    **supplementary-team** material, **not forced into a vector**, and **not proposed as a team** — that
    requires the user's agreement (§3 of `CLAUDE.md`).
13. **Anything about the lung niche beyond what `metastatic-disease-considerations-v3.md` already carries.**
    The post-WLI TGF-β-vs-residual-STING tension is **unchanged and unmeasured**; I found no new source on
    it and did not search for one.

---

## 6. Driver applicability — `fusion-confirmed only` vs `fusion-agnostic`, **CHECKED, not assumed** (golden rule 9)

> **The driver is unresolved and D1 ≈ D4 at ~0.31 each. D1 is not leading. "Not CIC-DUX4" is not
> established.** Fusion-contingent material below is live on **~0.36 of the posterior (D1+D2)** and
> **silent on the rest.**

| Item | Applicability | Weight | How it was CHECKED |
|---|---|---|---|
| **The compartment grading (§1) as a method** | ✅ **fusion-agnostic** | full | It is a property of what assay was run, not of the driver |
| **The endocycling-persister WEE1/Myt1 mechanism** (PMID 43187590) | ✅ **fusion-agnostic** — it is host cell-cycle biology in carcinoma lines with no fusion of any kind | full weight **on the mechanism**, but ⚠ **P3 Directness, which is a separate and much larger discount than the driver one** | **Checked by reading the full text: PC3 / DU145 / MDA-MB-231, no fusion driver anywhere.** Fusion-agnosticism here is genuine and is also why the Directness is poor |
| **The *TP53* compartment gate** (PMIDs 41183255, 42981545) | ⚠ **fusion-DEPENDENT in its evidence, fusion-agnostic in its mechanism** | the cohorts are **`FET::ETS`-defined Ewing** → **P1**, silent on the CIC branch and on the fusion-negative stratum | **Checked: both are Ewing-sarcoma trial cohorts** (COG AEWS18B1-Q; Euro Ewing 2012 + CombinaiR3). **The index phenotype would be excluded from both by its own fusion-negative status** |
| ⚠ **M4 — fusion suppression as a route into dormancy** (PMID 34997546) | ⚠⚠ **fusion-CONFIRMED-contingent in BOTH directions, and that is the unusual part.** The *mechanism* requires there to be a fusion to suppress; so does the *hazard* | live on ~0.36 (D1+D2) for a CIC fusion; the Ewing evidence is at **P1**; **silent on D3 (CIC loss-of-function), D4 and D5, where there may be no fusion to suppress** | **Checked, and it cuts the hazard's reach down: on ~0.60 of the posterior there is no fusion, so "lowering fusion output" is not even a coherent intervention there** — which means the M4 hazard **applies only where the fusion-directed lever itself applies.** ⭐ **The hazard and the lever have the same denominator, which is the cleanest thing about it** |
| **Slow-cycling cells exist in this family** (PMID 36148888) · **the CD44/CD99 state split** (PMID 42925917) | **fusion-CONFIRMED evidence** (`EWSR1::FLI1` lines), **fusion-agnostic concept** | **P1** | **Checked: both are Ewing cell-line studies.** Neither includes a CIC or fusion-negative line |
| **Arrest-class compartment-enlargement** (PMID 30131386) · **arrest-then-release sensitisation** (PMIDs 28619757, 36603130) | ✅ **fusion-agnostic** — host cell-cycle pharmacology | full weight on mechanism; ⚠ **30131386 is P1 (Ewing); 28619757 and 36603130 are P2 (leiomyosarcoma, fibrosarcoma, pan-sarcoma)** | **Checked by reading the cell lines and models named in each abstract.** ⭐ **This is the check that produced a correction: both lanes used 28619757/36603130 as if they were in-family, and they are not** |
| **ctDNA / persistent-on-therapy MRD monitoring** (PMIDs 42743455, 42981545) | ⚠ **split.** **Fusion-agnostic** panels (tumour fraction, ultralow-pass WGS, methylation) apply unchanged; the **junction-specific** assay is **fusion-confirmed-only and therefore unavailable here** | the evidence is **P1** (Ewing trial cohorts); the fusion-agnostic method is full weight | **Checked: both studies used hybrid-capture panels and ultralow-pass WGS alongside fusion detection**, so the burden/CNA legs do not require a junction. **v3's atypical-case caveat on this point stands and is re-confirmed rather than restated** |
| **Ferroptosis / GPX4 / `FSP1` / polyamine depletion** (PMIDs 42865994, 40705089) | ✅ **fusion-agnostic** mechanism; evidence is **fusion-confirmed** (Ewing lines and Ewing orthotopic models) | **P1** | **Checked: Ewing lines and Ewing metastasis models; the CIC branch has `n = 0` in the DepMap CRISPR matrix that 42865994's selectivity analysis rests on** (ADR-0029/0031) |
| **Lung as the compartment where the dietary exposure ceiling is strongest** (M8) | ✅ **fusion-agnostic** — host pharmacokinetics | full weight | **Checked: it is a perfusion/first-pass argument about an organ, with no tumour-genotype term in it at all** |

**Atypical-case note (mandatory).** ~5% of tumours presenting as CIC-rearranged on clinical and histological
grounds carry **no confirmed fusion** on genomic testing, and **the index phenotype is one of them.**
⚠ **Nothing advanced in this file is fusion-junction-dependent** — there is no ASO, junction vaccine, TCR-T
or CAR-T item here, so the ADR-0008 fusion-contingency exclusion does not bite directly. ⚠⚠ **But the
inverse bites hard and is the honest headline of this section: EVERY dormancy, persister, slow-cycling and
compartment datum I found in this tumour family is measured in `EWSR1::FLI1`-confirmed Ewing sarcoma, and
NOT ONE is measured in a CIC-rearranged or fusion-negative round-cell tumour.** The reservoir question — the
question this project calls its unsolved problem — **has no evidence at all in the stratum the index
phenotype occupies**, and the two series that touch that stratum (PMID 38703529's 13 unclassified cases,
PMID 42125688's 5 fusion-negative SRCS) contain **no compartment biology whatsoever.**

---

## 7. Per-vector applicability in the metastatic / MRD compartment — the two lanes that ran, and the two that did not

**V1 — Rate Limiting. APPLIES to proliferating pulmonary metastasis; does NOT apply to the reservoir; and
tonight V1's reach NARROWED in the metastatic direction too.** V1's own closing statement is that its two
best-evidenced cell-cycle nodes are markers rather than throttles and that the dietary arrest route cannot
reach a systemic site. **This file adds two things V1 does not say.** (i) ⭐ **V1's biggest result is also its
most metastasis-relevant one, and for a reason V1 did not state: the ETS/ETV module V1 identified as the
fusion's direct, context-independent output is precisely the module to which PMID 31329165 — the only
metastasis paper on the CIC branch — attributes the metastatic phenotype** (*ETV4* → metastasis, *CCNE1* →
survival, "respectively"). **V1 has no handle on that module, which V1 itself says.** (ii) ⭐ **Lung is the
single best case for V1's exposure-ceiling argument** (§3 M8). `Mechanistic` for the overlay; evidence in
CIC-rearranged sarcoma: **`None direct`** for anything compartment-specific.

**V2 — Compiler Protection. NOT DISPATCHED tonight → every V2-side question here is `UNEXAMINED`, BY NAME,
and not `UNTOUCHED`.** Two standing V2-relevant items are nonetheless sharpened by this file and are handed
over rather than adjudicated: the **antioxidant→metastatic-seeding signal** v3 identified as the V2↔metastasis
interaction that matters most (Le Gal 2015 **PMID 26446958** = melanoma **metastasis**; Sayin 2014
**PMID 24477002** = **lung cancer progression** — cite the endpoint you mean, per the night-16 correction),
and night 19's **HSP90/ACSL4/Nrf2-HO-1** call, which V3 reports is **`BLUNT`-capable where *TP53* is null**.
⚠⚠ **That last item now collides with §1.3: the compartment this project cares about is the one in which the
family's literature says *TP53*-altered clones are SELECTED. If V2's blunting hazard is p53-null-conditional
and the reservoir is p53-altered-enriched, then V2's hazard and the reservoir compartment may be the same
place — which is a question for V2, not an answer from me.** `UNEXAMINED`.

**V3 — Hot Patching. APPLIES to proliferating pulmonary metastasis; its WEE1 axis is RE-GRADED for the
reservoir (§1.3); and its p300/CBP and HDACi arms acquire a new compartment-level hazard (§3 M4).** V3's own
sentence — *"the unsolved problem is the persister reservoir, and nothing here touches it"* — is correct for
its CRISPR, GDSC and knockdown arms **because those assays structurally cannot report on a non-dividing
cell**, and is **premature for the axis as published**. ⚠ **Separately, V3's two most-developed clinical arms
(p300/CBP inhibition and class-I HDAC inhibition) both act by lowering the fusion's transcriptional output,
which §3 M4 identifies as a published route into dormancy in this family** — so the compartment-level hazard
lands on V3's strongest arms, not only on V1's. **Not nettable, `UNEXAMINED` as a tested interaction.**

**V4 — Immune Watchdog. NOT DISPATCHED tonight → `UNEXAMINED` by name, and night 21 makes it mandatory.**
Three things in this file are V4's and are relayed rather than claimed: (i) **PMID 30131386 reports that
abemaciclib induces an interferon / antigen-presentation / cytokine-secretion response in Ewing models** —
an arrest-class agent with a V3→V4 bridge attached, which neither lane noted; (ii) **PMID 41813675's
proteomic atlas associates neutrophils with worse and macrophages/T cells with better prognosis across
primary, relapsed and metastatic Ewing tumours** — human immune-landscape data in the compartments V4 cares
about; (iii) `metastatic-disease-considerations-v3.md`'s **MHC-I-low-but-NK-exposed vs "doubly cold"** fork
for the relapse-seeding population **remains the decisive unmeasured immune question and is unchanged** —
I found nothing new on it and did not search for it. **K1 is not answered here either.**

## 7a. mRNA team findings — metastatic relevance

**The mRNA Vaccine Research Team was NOT dispatched on night 20** (V1 and V3 were the only lanes).
**So there is no night-20 mRNA output to read, and every mRNA-side question is `UNEXAMINED` for this run,
by name — not `UNTOUCHED` and not a null.** The standing position from the last run that included it, carried
without re-derivation and **not re-verified by me**, is a **net null at this phenotype's timepoint**, with its
two metastasis-relevant observations being the **post-WLI cGAS–STING persistence** question and the
**TGF-β-dominant fibrotic lung niche** — both `Mechanistic`, both unmeasured, and both pulling in opposite
directions (`metastatic-disease-considerations-v3.md`). **Nothing in this file bears on them.**

## 7b. Tiers, feasibility bands and the molecular mechanism statement — the three items Part B checks

**Evidence tier per item in §3**, where it is not already given in §1 or §2: **M2** `Preclinical-Cell` ·
**M3** `Clinical-Trial` (both TP53 cohorts are prospective trial biology studies) · **M4** `Preclinical-Cell`
+ `Preclinical-Animal` (xenograft identification of the dormant fraction) · **M5** `Preclinical-Cell` +
`Preclinical-Animal` · **M6** `Preclinical-Animal` · **M7** `Clinical-Trial` · **M8** `Clinical-Trial` (human
tissue PK / window trials, V1's read) · **M9** `Preclinical-Animal` · **M10** `Preclinical-Cell` ·
**M11** methodology, no tier · **M12** `Preclinical-Cell`/`Preclinical-Animal`.

**The mechanism at molecular resolution, for the one axis this file re-grades** — stated because "WEE1
inhibition kills persisters" is not a mechanism: in endocycling drug-tolerant persisters, persistent
DNA-damage signalling sustains **inhibitory phosphorylation of CDK1**, with **Myt1 acting on Thr14 and WEE1
on Tyr15** — the paper shows Myt1 inhibition reduces **T14** and WEE1 inhibition reduces **Y15**
phosphorylation in persisters at day 1 and day 8 — holding CDK1 inactive so the cell re-enters S phase
instead of mitosis; relieving either phosphorylation reactivates CDK1 and forces mitotic entry and
catastrophe (PMID 43187590, full text). ⭐ **This is the molecular reason V1's `K-54-C2` dissociation
matters: *WEE1* rises while *PKMYT1* falls on fusion knockdown, so the two residues of one substrate are
controlled by two kinases this branch does NOT co-regulate — and a dual WEE1/PKMYT1 agent and a selective
WEE1 agent are therefore not interchangeable here.** V1 reached the non-interchangeability conclusion from
the transcript dissociation; this supplies the substrate-level reason it is more than a correlation.

**Feasibility bands.** **Carried from V3's live reads, not re-verified by me and therefore `[VERIFY]` from
this file:** WEE1 inhibitors **F3–F4 and worsening** (adavosertib's programme reported DISCONTINUED per
registry text; two azenosertib combination trials stopped for toxicity), PKMYT1 inhibition **F4**
(`NCT04855656` recruiting, **no sarcoma condition**). ⚠ **No feasibility band is invented here for DFMO, for
GPX4 inhibitors or degraders, for `FSP1`, or for autophagy-directed agents — I ran NO live registry query
this session, and a band asserted without one would be exactly the stale-status failure mode.** They are
**unbanded**, which is a gap, not an F5.

## 8. Red-team pass on my own leading conclusion (ADR-0017, one pass, recorded)

**Challenged: "the WEE1/Myt1 axis is `COMPARTMENT-REASSIGNED` — it has a persister-directed arm this
repository had not examined."**

1. **Load-bearing assumption.** That the **p53 → mitotic-bypass → endocycle → WEE1/Myt1-dependence circuit
   is portable between cell lineages** — i.e. that something demonstrated in prostate and breast carcinoma
   lines can occur in a mesenchymal round-cell sarcoma cell at all. **If that is wrong, the reassignment says
   nothing.** I have **no** evidence for portability in this family; it is an assumption, and I am tagging the
   claim **lineage-portability-contingent.**
2. **Disconfirmation — searched as hard as for support.** Four published arguments against, three of which I
   went looking for: **(a)** the source paper's own limits, read from its full text — carcinoma, p53-mutant,
   in vitro, no alkylator, no xenograft, authors state in-vivo relevance untested; **(b)** this family is
   **~95% *TP53*-wild-type at diagnosis** (PMID 41183255, n = 351), and the endocycling route needs
   p53-deficiency, so the route is probably **unavailable in the reservoir that forms after first-line
   therapy** — which is the compartment the index phenotype's relapse came from; **(c)** the one in-family
   persister study isolated its cells by **label RETENTION** (PMID 36148888) and calls them
   **slow-cycling**, i.e. the quiescent pole rather than the endocycling pole; **(d)** the nearest clinical
   test of checkpoint abrogation in this family, `NCT05275426`, **did not show benefit** (progressive disease
   13 of 14 at 6 months in molecularly-defined Ewing sarcoma — V3's relay, read by the orchestrator).
   ⭐ **One of these four does NOT survive scrutiny, and it is the one that looked strongest: (c) is not
   disconfirming, because CFSE label retention measures CELL DIVISION, not DNA replication — an endocycling
   cell replicates its genome and does NOT divide, so it RETAINS the dye exactly like a quiescent cell.**
   **The one persister assay that exists in this family cannot distinguish the two states**, and
   PMID 36148888 reports "cell cycle distribution" but no ploidy or DNA-content separation readable from its
   abstract. **That is a technical observation that cuts in my favour, so I state it as such and flag that I
   found it while looking for evidence against myself** — and it sharpens `[FH-M20.1]`'s falsifier (a) into
   the cheapest real experiment in this file: **DNA content on the label-retaining fraction.**
   **(a), (b) and (d) stand, and (b) is why the claim is gated rather than asserted.**
3. **Alternative hypothesis, outside V1–V4.** **Autophagy-dependent dormancy survival** — PMID 34997546's
   **FAM134B-dependent autophagy** in the prolonged-dormant fraction. It fits the same observation (a
   population survives therapy and seeds relapse) with a mechanism that is **not cell-cycle, not epigenetic
   reprogramming, not immune and not DNA-repair** — i.e. it maps onto **none of the four fixed vectors**.
   ⚠ **Flagged as candidate SUPPLEMENTARY-TEAM material and NOT forced into a vector, and NOT proposed as a
   team — a new team requires the user's agreement** (`CLAUDE.md` §3). **No fifth vector** (golden rule 8).
4. **Flip test.** If lineage portability is wrong, **what survives?** §1's grading survives intact — it is
   arithmetic about which assay was run in which cell state, and does not depend on any mechanism. **M4's
   fusion-suppression-into-dormancy hazard survives** — it rests on a different paper in this family.
   **§1.3's two-compartment *TP53* observation survives** as a fact about the Ewing family regardless.
   **What dies is only the reassignment itself**, which is why it is tagged and scored at **0.15 transfer**.
5. **Steer audit.** The dispatch steered hard and in one direction: *"a dormant or slow-cycling pulmonary
   micrometastatic reservoir is the state in which every cell-cycle-dependent claim tonight is least likely
   to hold."* **I partly confirm it — eight of ten claims — and I partly CONTRADICT it**, because the one
   axis the dispatch most invited me to grade as bulk-bound is the one I re-graded the other way. The
   dispatch also handed me PMID 43187590 as V3's unverified read; **verifying it narrowed the claim in four
   ways (carcinoma, p53-mutant, in vitro, no alkylator) and widened it in one (it is genuinely persister- and
   post-genotoxic-directed)**, which is not the shape of a confirmed steer. ⚠ **I also note the incentive I
   had: a specialist asked whether metastatic biology "changes the picture" is rewarded for finding that it
   does.** My strongest-held results are a **grading in which most claims do NOT change** and a **named
   absence of literature** — and the one reassignment is scored at 0.15.

**⚠ "Natural = safe" guard, and the chemo-interaction check.** **No dietary or supplement compound is
recommended anywhere in this file, and no new dietary entry is introduced**, so the VDC/IE interaction
screens (`sarcoma-chemo-interactions`) are **not newly triggered here**; they remain in force for the dietary
entries V1 and V2 own. The only dietary-adjacent content here **strengthens a bound on a dietary route**
(§3 M8) and **carries V1's hazard entries forward unchanged** — curcumin's ~1 µM ROS/JNK effect and the
Nrf2/ALDH axis remain **live hazards explicitly not bounded by the exposure ceiling.** The documented-harm
literature is cited **only for what it measured**: ATBC/CARET/SELECT are incidence-endpoint trials, and
Le Gal 2015 (PMID 26446958, melanoma **metastasis**) and Sayin 2014 (PMID 24477002, **lung cancer
progression**) are distinct endpoints that must not be interchanged.

---

## 9. PROPOSED REGISTER ROWS

**Ready for `simulation-output/leads-register.md`. I did NOT edit that file** — my operating rules forbid it
and both lane leads are proposing rows into it concurrently. **Night = 20, date 2026-12-30.**
⚠ **Note the two rows proposed at no-night-credited, against my own interest.**

| Lead ID | Claim | Night | Confidence + basis | Tier | Independent of prior night? | Blunt / protect / untouched | Kill criterion | Status |
|---|---|---|---|---|---|---|---|---|
| **`L-MET-COMPARTMENT-AUDIT`** (NEW) | **Eight of ten night-20 claims are BULK-BOUND or are compartment-invariant wiring statements with no therapeutic content; one is compartment-reassigned. A CRISPR gene-effect screen, an `LN_IC50` and a bulk knockdown transcriptome are STRUCTURALLY INCAPABLE of reporting a dependency of a non-dividing cell** | 20 | **0.90** — it is arithmetic on which assay was run in which cell state, not an inference. **Basis: every resource named in Sims 52 and 54** (DepMap 24Q4 CRISPR, GDSC1/GDSC2, `GSE248116`, `GSE60740`, `GSE295624`, `GSE291596`, `GSE248040`) **is a proliferating-cell or bulk-tissue resource, stated by both lanes themselves** | — (a **method/grading** finding; no evidence tier) | **YES — method.** No prior night graded a result by measurement compartment | **`UNEXAMINED`** — no pharmacology attached | n/a — it is a grading, not a hypothesis | `EXPLORING`, night 1. ⚠ **Invariance buys nothing therapeutically and must never be quoted as "it applies to metastatic disease"** |
| **`L-MET-WEE1-PERSISTER-ARM`** (NEW — ⚠ **re-grades a night-20 conclusion of V3's**) | ⚠⚠ **A WEE1/Myt1-dependent DRUG-TOLERANT PERSISTER state created BY genotoxic chemotherapy is published, so V3's "the whole axis is bulk-directed and nothing here touches the reservoir" is premature for the axis AS PUBLISHED (it remains correct for the axis AS V3 MEASURED IT)** | 20 | **0.90** that the mechanism exists as published (**full text read**, `PMC13870252`); **0.15** that it transfers to this phenotype's reservoir; **0.55** that *TP53* is the right discriminator. Basis: **PMID 43187590**, *Cell Death Dis* 2026, doi `10.1038/s41419-026-09305-9` — endocycling DTPs; **Myt1→CDK1 Thr14, WEE1→CDK1 Tyr15**; adavosertib and RP-6306 (lunresertib) **1 µM** force CDK1 reactivation, mitotic catastrophe and death | `Preclinical-Cell` | **YES — data AND direction** (a persister resource and the opposite compartment to every prior WEE1 night) | 🟢 **PROTECT-direction 0.40; `UNEXAMINED` for any alkylator** — the mechanism acts on cells that already survived a genotoxic | **Dies if WEE1/Myt1 inhibition fails to kill persisters in a p53-wild-type background, or if no round-cell persister is polyploid** (`[FH-M20.1]` falsifiers a, b) | `EXPLORING`, night 1. ⚠⚠ **PC3 / DU145 / MDA-MB-231 — carcinoma, p53-MUTANT, in vitro only, cisplatin/etoposide/doxorubicin and NO oxazaphosphorine; "sarcoma" appears 0 times; the authors state in-vivo relevance is untested. Directness P3.** ⚠ **"p53-independent" in its abstract refers to signalling INSIDE the state, NOT to the cell's p53 status — do not quote it otherwise.** ⚠ **Tagged lineage-portability-contingent** |
| **`L-MET-TP53-COMPARTMENT-GATE`** (NEW — ⭐ **the row that changes what the TP53 join is worth**) | ⭐⭐ ***TP53* status DIFFERS BETWEEN COMPARTMENTS in this tumour family: pathogenic *TP53* in 5.1% of localized Ewing at diagnosis, but *TP53*-altered clones are SELECTED AT RELAPSE — so a *TP53* measurement in the treatment-naive primary answers a different question from one in the relapse-seeding compartment** | 20 | **0.85** on both published figures (abstracts read live 2026-12-30); **0.30** that it transfers to the CIC branch or the fusion-negative stratum. Basis: **PMID 41183255** (*J Clin Oncol* 2025, COG **AEWS18B1-Q**, prospective, **n = 351**: *TP53* 5.1%, *STAG2* 7.6%, recurrent CNAs 63.1%; only *STAG2* multivariable-prognostic) and **PMID 42981545** (*J Clin Oncol* 2026, **Euro Ewing 2012 + CombinaiR3**, **347 patients / 991 samples**, serial ctDNA: *"Longitudinal sampling identified selection of TP53-altered clones at relapse"*; TP53/STAG2 LOF and/or CDKN2A focal deletion at diagnosis → EFS HR 3.6, OS HR 4.3) | **`Clinical-Trial`** | **YES — data** (prospective trial cohorts never previously read in this repository) **and direction** (a compartment question, not a biomarker question) | **`UNEXAMINED`** — a stratification variable, not an intervention | **Dies if *TP53* alteration is not enriched at relapse in non-Ewing round-cell sarcoma** (`[FH-M20.1]` falsifier c) | `EXPLORING`, night 1. ⚠⚠ **This REFRAMES the "cheapest open computation" THREE lanes want: a DepMap or pan-cancer *TP53* join answers the BULK question only — confidence it resolves the reservoir question 0.10.** ⚠ **Both cohorts are `FET::ETS`-defined Ewing (P1); the index phenotype would be excluded from both by its own fusion-negative status.** ⚠ **5.1% is LOCALIZED disease only** |
| **`L-MET-FUSION-SUPPRESSION-DORMANCY`** (NEW — ⚠ **a hazard on V1's and V3's SHARED premise, not on one compound**) | ⚠⚠ **In this tumour family, lowering the fusion's output is a published, single-cell-characterised route INTO dormancy — so BETi, p300/CBP inhibition, CDK9 and any fusion-directed degrader or ASO may ENLARGE the drug-tolerant compartment while throttling the bulk** | 20 | **BLUNT-direction 0.30 / no net 0.60 / sensitise 0.10**; **0.70** that the Ewing observation is real (`[VERIFY]`, abstract); **0.30** that CIC-DUX4 knockdown does the same. Basis: **PMID 34997546**, *Cell Oncol (Dordr)* 2022, doi `10.1007/s13402-021-00640-x` — siRNA against `EWSR1/FLI1`, single-cell RNA + CyTOF, **two dormant populations D1/D2**, **~1% dormant-like and 2–4% stem-like cells in an exponentially proliferating line AND in xenografts**, prolonged-dormant survival via **FAM134B-dependent autophagy**, re-entering cells **MORE stem-like** | `Preclinical-Cell` + `Preclinical-Animal` | **YES — direction** (the first time this project has asked whether a V1/V3 success could make the reservoir problem worse) | 🔴 **BLUNT-direction at the COMPARTMENT level, 0.30; `UNEXAMINED` as a tested interaction** | **Dies if CIC-DUX4 suppression does NOT induce a dormancy/autophagy programme** (`[FH-M20.2]` falsifier a) | `EXPLORING`, night 1. ⚠ **P1 (`EWSR1::FLI1`), not CIC.** ⚠ **No experiment anywhere combines fusion suppression with an alkylator in this family.** ⚠⚠ **NOT an argument against those agents — a smaller dormant reservoir may beat a large cycling tumour and nothing measures the trade.** ⭐ **Hazard and lever share one denominator: on ~0.60 of the posterior there is no fusion to suppress** |
| **`L-MET-ARREST-PMIDS-ARE-NOT-ROUNDCELL`** (NEW — **a provenance correction to BOTH lanes, and it costs me nothing to make**) | ⚠ **The two PMIDs both lanes used for the arrest-then-release schedule argument are NOT round-cell and NOT fusion-driven: PMID 28619757 is `SK-LMS1` (leiomyosarcoma) + `HT-1080` (fibrosarcoma) with leiomyosarcoma PDX, and PMID 36603130 is pan-sarcoma naming no round-cell subtype. Directness P2, not P1** | 20 | **0.95** — both abstracts read live 2026-12-30 and the cell lines are named in them. ⭐ **And the check returns something useful rather than only a demotion: 36603130 measured Rb expression in 1,043 sarcoma specimens, 50% Rb-positive — a real denominator for the Rb-permissiveness premise the whole PROTECT argument depends on, and `RB1` status in THIS tumour class is unmeasured and has not been named by any lane** | `Preclinical-Animal` | **YES — direction** (verifying the provenance of two PMIDs two lanes carried unchecked) | 🟢 **PROTECT-direction under a SEQUENTIAL schedule only, 0.55 in sarcoma, ≤ 0.20 transfer to round-cell** | **The split dies if a WEE1 inhibitor is shown to antagonise an oxazaphosphorine in any model** (V1's criterion, unchanged) | `UPDATE` to V1's §8c and V3's §3.3.8. **Original wordings preserved, not overwritten** (ADR-0025 §1) |
| **`L-MET-ROUNDCELL-DORMANCY-ABSENT`** (NEW — **a named absence, and the most reusable thing in this file**) | **ZERO dormancy, persister, quiescence or MRD studies exist in CIC-rearranged or fusion-negative round-cell sarcoma; in the Ewing family there are exactly THREE on-point papers, all cell-line-based; and endocycling has never been looked for in any round-cell sarcoma** | 20 | **0.85** that this is a field-level gap rather than a search failure — supported independently by **PMID 42474749** (*Cancer Metastasis Rev* 2026), whose own conclusion names dormancy as a central unresolved gap across sarcoma. **Named searches, all run 2026-12-30:** `(Ewing sarcoma) AND (dormancy OR dormant OR quiescent OR quiescence OR "slow-cycling" OR persister OR "drug-tolerant")[tiab]` → **16 records, 3 on point** (**36148888**, **34997546**, **30131386**) · `("CIC-DUX4" OR "CIC::DUX4" OR "CIC-rearranged" OR "CIC rearranged")[tiab] AND (metasta* OR dormancy OR persister OR quiescen* OR "minimal residual")[tiab]` → **67 records, ZERO on those concepts, checked programmatically over all 67** (⚠ **first run capped at `--retmax 40`; re-run at 300 — correction recorded, §2c**) · `(sarcoma OR "round cell")[tiab] AND (endocycling OR endoreduplication OR endoreplication OR "polyploid giant" OR "mitotic bypass")[tiab]` → **6 records, nearest is PMID 41297660 in undifferentiated PLEOMORPHIC sarcoma** · `(WEE1 OR PKMYT1 OR Myt1) AND (persister OR "drug-tolerant" OR dormancy OR dormant OR quiescent OR "minimal residual")[tiab]` → **16 records, none in any sarcoma** | `Established` (a claim about these searches on this date, ADR-0026) | **YES — data** (the dormancy literature in this family was never surveyed here) | n/a — an absence has no pharmacology to blunt or protect | n/a | `EXPLORING`, night 1. ⚠ **PubMed `[tiab]` only. NOT searched: Embase, conference abstracts, GEO/ArrayExpress for persister series, any single-cell atlas, bioRxiv beyond PubMed's index** |
| **`L-MET-CTDNA-MRD-UPGRADE`** (NEW — **upgrades a v3 forward hypothesis to `Clinical-Trial`**) | ⭐ **Fusion-agnostic ctDNA as an MRD monitor in this family is no longer `Mechanistic` — baseline burden and PERSISTENT ON-THERAPY ctDNA are prospectively validated prognostic quantities, and lung-only metastatic disease with low ctDNA and favourable genomics is a distinct intermediate-risk group** | 20 | **0.85** on the published findings (abstracts read live). Basis: **PMID 42743455** (*J Clin Oncol* 2026, COG **AEWS1221** + **LEOPARD**: **140 localized + 255 metastatic** evaluable; baseline ctDNA inferior outcome in localized **HR 2.36** and metastatic **HR 2.15**; elevated baseline ctDNA associated with **indeterminate pulmonary nodules**; *TP53* variants and/or persistent on-therapy ctDNA → dismal outcomes) and **PMID 42981545** (blood and bone-marrow plasma highly concordant; ctDNA reveals intrapatient heterogeneity vs matched biopsy) | **`Clinical-Trial`** | **YES — data** (two 2026 prospective trial-integrated ctDNA studies, never in this repository) | ⚪ **UNTOUCHED — EARNED. A plasma assay has no pharmacology and cannot interact with an alkylator** | **Dies for this phenotype if no validated fusion-agnostic assay reaches the required sensitivity at oligometastatic burden** — v3's own stated falsifier, unchanged | `UPDATE` to `metastatic-disease-considerations-v3.md` Forward Hypothesis 2 (**that file NOT edited**). ⚠ **`None direct` in CIC-rearranged sarcoma; the junction assay stays unavailable without a confirmed fusion — v3's atypical-case caveat re-confirmed.** ⚠⚠ **Prognostic stratification in a trial cohort is NOT a monitoring recommendation for anyone** (`SCOPE.md`) |
| **`L-MET-GPX4-DISJOINT-STILL-UNSUPPORTED`** (NEW — ⚠ **proposed specifically so a 2026 paper is NOT misread as clearing a standing `[VERIFY]`**) | **PMID 42865994 confirms GPX4/selenium-metabolism vulnerability is selective in Ewing on the LINEAGE axis and says NOTHING about the reservoir-vs-bulk axis — so `chemosensitivity-ddr-cellstate-layer.md`'s `[VERIFY]` on the word "disjoint" STANDS** | 20 | **0.80** that lineage selectivity is as reported (*Front Oncol* 2026, doi `10.3389/fonc.2026.1945631`: DepMap-derived selectivity, confirmed with inhibitors, **targeted degraders** and knockout; **`FSP1` level determines response magnitude**). **0.95** that it does not address disjointness — **its cells ARE bulk lines** | `Preclinical-Cell` | ⚠ **`NO — same question, new paper.` Credits NO night** | **`UNSUPPORTED`** for disjointness; **`UNEXAMINED`** for reservoir-vs-bulk | the disjointness claim needs a persister-vs-bulk comparison **within one model**, which still does not exist | ⚠ **`STALLED`, deliberately. ⭐ New to this repository and worth carrying: `FSP1` as a named response modifier, and GPX4 DEGRADERS as existing tools.** Also relevant: **PMID 40705089** — DFMO polyamine depletion inhibited Ewing **metastasis** via ferroptosis in an orthotopic model, **and DFMO itself "causes a cell cycle arrest"**, i.e. an arrest-class agent on the helpful side of a metastasis endpoint |
| **`L-MET-SURFACTANT-TRAP`** (NEW — **methodology, for the handoff**) | ⚠ **A primary-vs-metastasis bulk-expression contrast in this family recovers NORMAL-LUNG markers unless a normal-lung-admixture control is pre-declared: PMID 42355429's metastatic Ewing signature is "lung-associated surfactant proteins and secretoglobin family members", in resected LUNG metastases** | 20 | **0.75** that admixture is the more parsimonious explanation of that specific result. Its thresholds (p < 0.05, \|log ratio\| > 0.1) are also very permissive; **37 metastatic / 82 primary samples from 7 GEO series via STARGEO** | — (methodology; no evidence tier) | **YES — method** | n/a — a methodology finding has no pharmacology to blunt or protect | n/a | `EXPLORING`, night 1. ⚠ **I did NOT re-analyse the data — this is a reading of the published result.** ⭐ **The resource is still worth naming for `[FH-M20.2]`-class work, WITH the control declared first** (ADR-0030) |
| **`L-MET-PROTEIN-ATLAS-NAMED`** (NEW — **names the resource for the gap both lanes called their biggest**) | ⭐⭐ **The protein question both lanes could not answer has a published human dataset spanning the compartments: 170 tumour samples from 74 patients across PRIMARY, RELAPSED and METASTATIC Ewing sarcoma, >10,000 proteins by deep mass spectrometry, with ferroptosis pathways reported as possibly associated with chemotherapy response** | 20 | **0.90** that the dataset exists and has that design (**PMID 41813675**, *Nat Commun* 2026, doi `10.1038/s41467-026-70449-5`, abstract read live). **0.00 on any result in it — I did not open it** | `Preclinical-Cell`/translational (human tumour proteomics) | **YES — data** (resource identification) | **`UNEXAMINED`** | the resource not containing WEE1/PKMYT1/CCNE1/CDKN1A → a **coverage gap**, not a null (ADR-0026) | `EXPLORING`, night 1. ⚠⚠ **Reusability and gene coverage NOT ESTABLISHED. NOT searched: PRIDE, ProteomeXchange, the data-availability statement, any supplementary file.** ⚠ **Ewing (`FET::ETS`), not CIC and not the fusion-negative stratum.** ⚠ **A bulk proteome compares compartments by SITE and cannot isolate a persister population within either** |

## 10. PROPOSED FINDINGS-RANKING ROWS

**Ready for `simulation-output/findings-ranking.md`. I did NOT edit that file.**
**Every row carries an alkylator-lens call or `UNEXAMINED`, per the night-17 maintenance rule.**

| Finding | Tier | Confidence | Feasibility | **Alkylator lens** | Note |
|---|---|---|---|---|---|
| 8 of 10 night-20 claims are **bulk-bound or compartment-invariant**; a CRISPR screen cannot report a non-dividing cell's dependency | — method | 0.90 | n/a | **`UNEXAMINED`** | ⚠ **Invariance ≠ "applies to metastatic disease"** |
| ⚠⚠ **A WEE1/Myt1-dependent ENDOCYCLING persister state exists and is killed by adavosertib or RP-6306 at 1 µM** (PMID 43187590, full text) | `Preclinical-Cell` | **0.90 exists / 0.15 transfer** | **F3–F4 WEE1i, F4 PKMYT1i — carried from V3, `[VERIFY]`** | 🟢 **PROTECT-direction 0.40; `UNEXAMINED` for any alkylator** | ⚠ **P3: carcinoma, p53-mutant, in vitro, no oxazaphosphorine, no in vivo** |
| ⭐⭐ ***TP53* differs between compartments: 5.1% mutant in localized Ewing at diagnosis, *TP53*-altered clones SELECTED at relapse** | **`Clinical-Trial`** | 0.85 / 0.30 transfer | n/a | **`UNEXAMINED`** | ⚠⚠ **Reframes the TP53 join three lanes want — it answers the BULK question only (0.10)** |
| ⚠⚠ **Lowering fusion output is a route INTO dormancy in this family** (PMID 34997546) | `Preclinical-Cell` + `Preclinical-Animal` | 0.70 real / 0.30 CIC transfer | n/a | 🔴 **BLUNT-direction 0.30 / no net 0.60 — at the COMPARTMENT level, `UNEXAMINED` as tested** | **Lands on V1's AND V3's shared premise, not on one compound** |
| **Slow-cycling, chemoresistant cells exist in Ewing sarcoma** (PMID 36148888, CFSE label retention) | `Preclinical-Cell` | 0.70 | n/a | **`UNEXAMINED`** | ⚠ **Cell lines only; no tumour, no xenograft, no lung; the abstract's own hedge is "if confirmed".** ⭐ **The assay CANNOT distinguish quiescent from endocycling cells — CFSE tracks division, not replication** |
| **A CDK4/6 inhibitor INDUCES quiescence in Ewing models — and gives durable disease control with doxorubicin in vivo** (PMID 30131386) | `Preclinical-Cell` + `Preclinical-Animal` | reservoir-enlargement 0.35 / combination-benefit 0.40 | n/a | ⚠ **DIRECTION-CONFLICTED, NOT nettable** | ⚠ **Concurrent vs sequential NOT STATED → `[VERIFY]`.** ⭐ Also carries an **interferon / antigen-presentation** response — a V3→V4 datum |
| ⚠ **The arrest-then-release PMIDs (28619757, 36603130) are leiomyosarcoma / fibrosarcoma / pan-sarcoma — P2, not P1** | `Preclinical-Animal` | 0.95 on the provenance | n/a | 🟢 **PROTECT-direction, SEQUENTIAL schedule only, ≤ 0.20 transfer to round-cell** | ⭐ **50% of 1,043 sarcoma specimens are Rb-positive; `RB1` status in this class is UNMEASURED and unnamed by any lane** |
| ⭐ **Fusion-agnostic ctDNA MRD monitoring in this family is `Clinical-Trial`, not `Mechanistic`** (PMIDs 42743455, 42981545) | **`Clinical-Trial`** | 0.85 | **`F1`-adjacent as an assay; NOT a therapy and NOT a monitoring recommendation** | ⚪ **UNTOUCHED — earned** | ⚠ **`None direct` in CIC; junction assay unavailable without a confirmed fusion** |
| ⭐⭐ **In Ewing, MATCHED primary and metastatic tumours from the same patient differ in replication stress, WEE1 level and inhibitor sensitivity** (PMID 36394520) | `Preclinical-Cell`/`Preclinical-Animal` | 0.70 real / 0.30 adequately powered | n/a | **`UNEXAMINED`** | ⭐ **The direct answer to "does metastatic biology change the picture" — on this axis, in this family, it measurably does.** ⚠ Matched-pair `n` not stated |
| **GPX4/`FSP1` selectivity is a LINEAGE-axis result; the reservoir-vs-bulk "disjointness" `[VERIFY]` STANDS** (PMID 42865994) | `Preclinical-Cell` | 0.80 / 0.95 that it does not address disjointness | unbanded — **no live registry query run** | **`UNSUPPORTED`** (disjointness) · **`UNEXAMINED`** (reservoir-vs-bulk) | ⭐ **`FSP1` and GPX4 degraders are new to this repository** |
| **ZERO dormancy / persister / quiescence / MRD studies in CIC-rearranged or fusion-negative round-cell sarcoma; endocycling never looked for in any round-cell sarcoma** | `Established` (a search claim) | 0.85 | n/a | n/a | **Four named searches, 2026-12-30. PubMed `[tiab]` only** |
| ⚠ **Methodology: a primary-vs-metastasis bulk-expression contrast recovers normal-lung surfactant unless admixture is pre-declared** (PMID 42355429) | — method | 0.75 | n/a | n/a | Recorded so a later night does not rediscover surfactant proteins as metastatic biology |
| ⭐⭐ **A published Ewing proteomic atlas spans primary / relapse / metastasis — 170 samples, 74 patients, >10,000 proteins** (PMID 41813675) | `Preclinical-Cell`/translational | 0.90 that it exists / **0.00 on any result — NOT OPENED** | n/a | **`UNEXAMINED`** | **The named resource for the protein falsifier both lanes could not run** |

## 11. RELAY LINES

**RELAY TO ORCHESTRATOR — the one re-grading in this file, and it touches a night-20 conclusion.**
⚠⚠ **V3's sentence *"the unsolved problem is the persister reservoir, and nothing here touches it"* should be
narrowed, not deleted: it is CORRECT for the axis as V3 measured it — a CRISPR gene-effect screen, two
`LN_IC50` resources and two bulk knockdown transcriptomes are structurally incapable of reporting on a
non-dividing cell — and PREMATURE for the axis as published.** **PMID 43187590 verified first-hand (abstract
+ full text `PMC13870252`, 2026-12-30): WEE1 and Myt1 sustain inhibitory CDK1 phosphorylation (Myt1→Thr14,
WEE1→Tyr15) in endocycling drug-tolerant persisters created BY genotoxic chemotherapy, and adavosertib or
RP-6306 at 1 µM forces CDK1 reactivation, mitotic entry and catastrophe.** ⚠ **Bounds, all read rather than
inferred: PC3 / DU145 / MDA-MB-231 — carcinoma, p53-MUTANT; cisplatin, etoposide and doxorubicin only, with
ZERO occurrences of "ifosfamide" or "cyclophosphamide"; in vitro only, zero occurrences of "xenograft", and
the authors state in-vivo relevance is untested; "sarcoma" appears 0 times. Directness P3.** ⚠ **And the
abstract's "p53-independent" refers to signalling INSIDE the state, NOT to the cell's p53 status.**

**RELAY TO ORCHESTRATOR + V3 — the *TP53* join three lanes want is worth LESS than it looks for the
reservoir, and MORE than it looks as a compartment question.** ⚠⚠ **The endocycling-persister route requires
a p53-deficient cell, and in this family *TP53* status DIFFERS BY COMPARTMENT: 5.1% pathogenic *TP53* in
localized Ewing at diagnosis (PMID 41183255, COG AEWS18B1-Q, n = 351) versus documented SELECTION of
*TP53*-altered clones at relapse (PMID 42981545, Euro Ewing 2012 + CombinaiR3, 347 patients / 991 samples).**
**So a DepMap or pan-cancer *TP53* join — V3's `[FH-N20.5]`, already partly executed as `K-52-F1` — answers
the BULK question only; confidence it resolves the reservoir question is 0.10.** **The compartment question
needs *TP53* measured in the compartment that survived therapy, and no public dataset for this family
provides that.** **Run the cheap join anyway if it is cheap — but do not let it be scored as having answered
the reservoir question.**

**RELAY TO V1 + V3 — a provenance correction to a PMID pair BOTH lanes used, and it costs neither lane a
result.** ⚠ **PMID 28619757 is `SK-LMS1` (leiomyosarcoma) + `HT-1080` (fibrosarcoma) with leiomyosarcoma
PDX, and PMID 36603130 is pan-sarcoma naming no round-cell subtype — both abstracts read live 2026-12-30.
The arrest-then-release schedule argument is therefore P2, not P1**, and both lanes' schedule framing (V1
§7b.2 / §8c, V3 §3.3.8) is **narrowed, not withdrawn.** ⭐ **The check also returns something useful: PMID
36603130 measured Rb expression in 1,043 sarcoma specimens and 50% are Rb-positive — a real denominator for
the Rb-permissiveness premise the whole PROTECT direction rests on. `RB1` status in THIS tumour class is
UNMEASURED and has not been named by any lane as a gap. I am naming it.**

**RELAY TO V1 — your ETS result is your most metastasis-relevant one, and the reason is in a paper you cited
for something else.** ⭐⭐ **PMID 31329165's abstract (read live 2026-12-30) states that increased *ETV4* and
*CCNE1* occur via neomorphic direct effects of CIC-DUX4 and drive *"tumor metastasis and survival,
respectively"* — so the fusion output your Sim 54 arm A identified as direct and context-INDEPENDENT (the
ETS/ETV module) is exactly the one to which the only CIC-branch metastasis paper attributes the metastatic
phenotype, and the cell-cycle output you showed is context-DEPENDENT is the one it does not.** ⚠ **It does
not make *ETV4* a reservoir target — 31329165's metastasis function is dissemination in cycling tumours, not
survival in dormancy — and V1 states it has no handle on that module.**

**RELAY TO V3 — a hazard that lands on your two strongest clinical arms, and it is `UNEXAMINED`, not
supported.** ⚠⚠ **p300/CBP inhibition and class-I HDAC inhibition both act by lowering the fusion's
transcriptional output, and in this family lowering fusion output is a published route INTO dormancy:
PMID 34997546 suppressed `EWSR1/FLI1` by siRNA and found two dormant populations, ~1% dormant-like and 2–4%
stem-like cells in exponentially proliferating cultures AND in xenografts, with FAM134B-dependent autophagy
as the prolonged-dormant survival mechanism and re-entering cells MORE stem-like.** **BLUNT-direction 0.30 /
no net 0.60 / sensitise 0.10, at the COMPARTMENT level rather than the pharmacodynamic one — these are two
different hazards and must not be merged.** ⚠ **P1 (`EWSR1::FLI1`), not CIC; whether CIC-DUX4 knockdown does
the same is `UNEXAMINED`; and it is NOT an argument against those agents.**

**RELAY TO V3 — your `[FH-N20.4]` is better supported than you scored it, and its cheapest falsifier has a
technical flaw worth knowing.** ⭐ You scored the endocycling-reservoir hypothesis at **0.20** and said it
was *"the forward hypothesis most worth a night, and the one with the least data."* **The mechanism half is
now verified first-hand and is stronger than 0.20; the TRANSFER half is weaker than it looks (P3,
carcinoma, p53-mutant).** ⚠ **And your falsifier — "single-cell or DNA-content data showing a G0/G1 2N arrest
with no endoreduplication" — is right, but note that the ONE persister assay that exists in this family
(PMID 36148888's CFSE label retention) CANNOT settle it: CFSE dilutes by CELL DIVISION, not DNA replication,
so an endocycling cell retains the dye exactly like a quiescent one.** **DNA content / ploidy on the
label-retaining fraction is the discriminating measurement, and it is the cheapest real experiment named in
my file.**

**RELAY TO V4 (mandatory night 21) — three items are yours and I am not claiming them.** (i) **PMID 30131386:
abemaciclib induces an interferon / antigen-presentation / cytokine-secretion response in Ewing models** —
an arrest-class agent carrying a V3→V4 bridge, which neither lane noted. (ii) **PMID 41813675's proteomic
atlas associates neutrophils with worse and macrophages/T cells with better prognosis across primary,
relapsed and metastatic Ewing tumours** — human immune-landscape data in the compartments V4 cares about,
`[VERIFY]`, abstract-level. (iii) **`metastatic-disease-considerations-v3.md`'s MHC-I-low-but-NK-exposed vs
"doubly cold" fork for the relapse-seeding population is UNCHANGED and remains the decisive unmeasured
immune question** — I found nothing new on it and did not search for it. **K1 is not answered here.**

**RELAY TO ORCHESTRATOR — a methodology trap for any future primary-vs-metastasis contrast in this family.**
⚠ **PMID 42355429's metastatic Ewing signature is "lung-associated surfactant proteins and secretoglobin
family members" from resected LUNG metastases — most parsimoniously normal-lung admixture, not metastatic
biology (0.75). Any such contrast must pre-declare a normal-lung-admixture control (ADR-0030).** The resource
itself — **37 metastatic and 82 primary Ewing samples assembled from 7 GEO series** — is still worth naming.

**RELAY TO ORCHESTRATOR — a candidate supplementary-team topic, flagged and NOT proposed.**
**Autophagy-dependent dormancy survival (`FAM134B`, PMID 34997546), `FSP1`-modulated ferroptotic sensitivity
(PMID 42865994) and polyamine depletion as a metastasis-directed ferroptosis inducer (PMID 40705089) map onto
NONE of the four fixed vectors.** ⚠ **No fifth vector** (golden rule 8) **and no team is proposed — that
requires the user's agreement** (`CLAUDE.md` §3). Recorded so a later night does not rediscover them.

---

## Grounding

`python scripts/openmed_ner.py --team orchestrator` — **exit 0, 64 rows** over a 43-entity list.
Recognised: `WEE1` / `PKMYT1` / `CCNE1` / `TP53` / `CDKN1A` → `Gene_or_gene_product`; every chemical and
drug name grounded (`adavosertib`, `lunresertib`, `abemaciclib`, `palbociclib`, `tagtociclib`, `doxorubicin`,
`etoposide`, `cisplatin`, `ifosfamide`, `cyclophosphamide`, `gemcitabine`, each twice across the two models);
`osteosarcoma` as `Cancer`. ⚠ **Artefacts recorded rather than cleaned**, consistent with the Sim 47 / Sim 54
artefact class: **merged spans across adjacent lines** (the leading `WEE1`/`PKMYT1` rows merged), and two
**mislabels** — `ETV4` and `CIC-DUX4` returned as `Organism`, and a `Tissue`-labelled bare `DNA` span.
⚠ **The bare-gene-symbol coverage gap recurs**, as it has for four consecutive nights in V1's runs.
⚠ **Grounding is NOT fact-checking and is NOT an evidence tier. No score was invented.**
⚠ **The TSV was written to `/tmp/n20_grounding.tsv` and deliberately NOT committed:** a machine artefact is
**Tier 4** and the conventions forbid Tier 4 files inside a Tier 1/2 directory, and this file has no sim
directory to put it in. **Re-runnable from the 43-entity list above.**
**`scripts/research_models.py` was NOT RUN** — every load-bearing abstract was read directly from NCBI
E-utilities instead, and one full text from PMC, which is the stronger route and covers less ground.

**Citation hygiene.** **Ten PubMed queries were run against NCBI E-utilities this session** via
`scripts/pubmed_fetch.py` — six subject searches (16 · 67 · 63 · 6 · 30 · 19 records), one four-PMID
verification, and three targeted single-record fetches — **224 records in total**. ⚠ **Two subject searches
were capped on their first run at `--retmax 40` and were re-run at 300 (→ 67 and 63). ⚠ **The *TP53* search
returned exactly its cap (30 of 30) and is therefore TRUNCATED — it was not re-run, and no claim in this file
rests on its completeness, only on three records read from inside it. The other four searches returned fewer
records than their cap and are complete for their query.**
**21 records are cited in this file and every
one of those 21 was read first-hand here** — 43187590, 41278999, 28619757, 36603130, 36394520, 36148888,
34997546, 30131386, 42925917, 41297660, 42743455, 42981545, 41183255, 41813675, 42355429, 42474749, 40676851,
42125688, 42865994, 40705089, 31329165. **All 21 resolve; zero fabricated identifiers.** ⚠ **The PMIDs this
file mentions but did NOT verify are explicitly attributed to the lane that read them** — 38703529, 35315355,
42972022, 12097302 and `NCT05275426` to V1/V3/the orchestrator, and 26446958 / 24477002 to the night-16
correction in `sarcoma-output-schema` — and they carry `[VERIFY]` from this file.
**One full text read** (PMID 43187590 via `PMC13870252`). **Everything else is
abstract-level and carries `[VERIFY]`.** **Every trial and regulatory fact in this file is attributed to V1,
V3 or the orchestrator with their own timestamps and was NOT re-verified by me — it is perishable and must be
re-checked live before any external use.**

---

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual. Nothing here assesses anyone's regimen, carries a
dose, or recommends starting, stopping, delaying, substituting, sequencing or timing anything. Where this
file states that a biological state exists only while some condition holds, that is a claim about the
disease phenotype and never a statement about when any person should act.*
