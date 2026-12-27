# V2 Antioxidant Specialist — Antioxidant Protocol (run 6, night 16, 2026-12-27) — Era B

**Summary:** What the published record says about antioxidant biology for the V2 (Compiler Protection) vector, written about the **disease phenotype** (chemo-responsive, Ewing-like, driver-unresolved round-cell sarcoma) and about **published pharmacology**, with the three evidence classes kept apart (dietary pattern / cofactor sufficiency in deficiency / high-dose supplementation in replete people), a per-entry resolution of the "protect the progenitor vs. do not protect the tumour" conflict, a precise ROS-dependence read for doxorubicin / etoposide / ifosfamide, and a first examination of the lipophilic-antioxidant ↔ GPX4-persister-reservoir conflict. It deliberately excludes any assessment of any individual's intake or regimen, any dose, and any start/stop/timing statement (`SCOPE.md` boundaries 1–4); trial doses appear only in prose as what a trial administered.

**Confidence: Medium for the harm / null-trial catalog and the mechanism of chemo-antagonism (human RCTs + replicated mouse work, read at abstract level against live PubMed records); Low for every claim about this phenotype** (no antioxidant study exists in CIC-DUX4 or in Ewing sarcoma patients; the GPX4 reservoir conflict rests on class-level persister biology plus Ewing-proxy cell data). **V2's expected effect on an existing tumour is small — it is a prevention-in-neighbouring-progenitors vector, and in this case (see §0.3) its own causal premise is uncertain.**

*Evidence provenance (read first).* Every PMID below was retrieved as a live PubMed record by `scripts/pubmed_fetch.py` or E-utilities `esummary` on 2026-12-27 in this session. **All numeric claims were read from the PubMed abstract; no full text was opened.** Claims that go beyond what an abstract states are tagged `[VERIFY]`. Entailment checks (`research_models.py entail`, 26 claim–abstract pairs) were used as reading-order triage only; the six `neutral`/`contradiction` returns were each re-read against the abstract (§9). Grounding: `grounding-antioxidant.tsv` (66 spans, 0 entities unrecognised, all ≥ 0.80). **Searches run (ADR-0026):** PubMed only — pools of 298 (supplement RCTs), 500 + 482 (antioxidant/NAC–metastasis), 500 (ferroptosis × persister/vitamin E), 80 (Ewing × redox), 498 (selenium), 500 (antioxidants × chemotherapy), 499 (mechanism) records plus ~25 targeted title/author lookups. **Not searched:** Embase, Cochrane Library directly, ClinicalTrials.gov, bioRxiv/medRxiv, Google Scholar, DepMap (no new query; internal figures are quoted from existing repo files and labelled). A "not found" below means *not found in PubMed under the stated query*.

---

## 0. Framing for this run

### 0.1 Three corrections to Era-A V2 framing (mandatory, applied throughout)
1. **No "imminent" cytotoxic exposure is assumed.** The index phenotype's course (`CASE-BASELINE.md` §1–2) already includes an alkylator-induced complete radiographic response. This file does not model any upcoming treatment and gives no window-based statement.
2. **Nothing here is person-directed.** The Era-A V2 file graded a named individual's self-administered products; that content is not reproduced, restated or updated (`SCOPE.md` 1–4).
3. **No P0 anchor.** CIC-DUX4-direct evidence is discounted to the D1+D2 posterior (~0.42); Ewing/round-cell evidence is up-weighted; fusion-agnostic evidence keeps full weight. Driver posterior D1 0.311 ≈ D4 0.306 (a coin flip). **Nothing below assumes either "CIC-DUX4" or "not CIC-DUX4".**

### 0.2 The conflict, restated sharply (`CASE-BASELINE.md` §4)
The phenotype is modelled **sensing-competent, repair-limited, predicted SLFN11-positive** (0.937, 90% CI 0.820–0.984 — *predicted, never measured*), with **intact mitochondrial apoptotic priming** (inferred from the response itself) and a **GPX4-dependent persister reservoir** (class-level model; unmeasured here). Two consequences for V2:
- Anything that **quenches ROS or preserves mitochondrial integrity under genotoxic stress** pushes against the one mechanism (damage → death in primed cells) that has twice produced a deep response.
- Anything that **spares lipid peroxidation** works for the reservoir's one named dependency.

Against these stands V2's own aim (protect normal mesenchymal progenitors from DSB-generating ROS). **§4 resolves the conflict entry by entry.**

### 0.3 Red-team: is V2's premise even applicable? (Part D of the pre-output check)
- *Load-bearing assumption:* that "reduce ROS → fewer DSBs → fewer new rearrangements in progenitors" is a meaningful prevention route **for a tumour that already exists**. It is not: V2 cannot act on cells already transformed (vector-context "What V2 Cannot Do").
- *Flip test:* if the driver is **D4/D5 (phenocopy / orphan; combined ~0.46)** there may be **no translocation to prevent**, so the "compiler" rationale does not apply at all; if D1 (0.311) it applies only to *future neighbouring* cells. **Every V2 benefit claim in this file is therefore driver-/assumption-contingent; the harm and interference claims are not** (they are properties of the agents, not of the driver). This asymmetry is the main honest finding: **V2's catalogue is mostly a list of things not to do.**
- *Disconfirmation searched for:* evidence that antioxidants **help** (ATBC α-tocopherol arm lowered prostate cancer; Linxian combination arm lowered cancer mortality in a deficient population; NAC blocked hypoxia-induced aneuploidy in endothelial cells; PMIDs below) — all reported, none contradicts the harm catalog because they sit in different classes (b) or different cell types.
- *Alternative outside V1–V4:* **redox-/ferroptosis-state as a therapeutic axis in its own right** (GPX4/FSP1/selenium dependency in Ewing, PMID 42865994) is a candidate supplementary-team topic (it is the forward-lane partner of the "persister reservoir" model), not a fifth vector.
- *Steer audit:* the prompt pointed at the GPX4 conflict; I tested it (found real supporting literature **and** found that the dietary-exposure link is unmeasured), rather than confirming it.

---

## 1. ROS sources in the tumour microenvironment (Mechanistic unless stated)

| Source | Mechanism | Tier | Citation | Evidence in CIC-DUX4 / Ewing? |
|---|---|---|---|---|
| Mitochondrial electron-transport leak in rapidly cycling, metabolically loaded cells | Superoxide from complexes I/III → SOD2 → H₂O₂ | Mechanistic | `[no direct citation; textbook redox biology]` | Ewing: elevated ROS reported; EWSR1-FLI1/SOX6 axis raises oxidative stress and creates an elesclomol vulnerability — PMID **32415069** (*Nat Commun* 2020; 3D + PDX models) `[Preclinical-Animal, EWING / P1]`. CIC-DUX4: none direct |
| Macrophage/neutrophil NADPH-oxidase burst; inflammatory signalling (NF-κB/TNF) | NOX2-derived O₂⁻/H₂O₂ | Mechanistic | review PMID **22794113** (*Antioxid Redox Signal* 2013, TME redox sources) | Ewing CD44-high state enriched for TNFα/NF-κB, inflammatory and ROS programmes — PMID **42925917** (proteomics, *J Proteomics* 2026) `[Preclinical-Cell, EWING / P1]` |
| Hypoxia–reoxygenation | HIF-1-linked ROS; **ROS-dependent aneuploidy in tumour-associated endothelial cells, blocked by NAC** | Preclinical-Cell | PMID **24260373** (*PLoS One* 2013) | None in sarcoma; stromal not tumour cells |
| Prior cytotoxic exposure itself (anthracycline/alkylator/topo-II poison) | Drug-specific; see §5 | — | — | — |

**What this supports for V2:** a *mechanistic* path from ROS to chromosomal abnormality in non-malignant cells exists (24260373). **What it does not support:** that diet changes that ROS flux in a human tumour bed, or that it changes translocation incidence. No such study was found in PubMed under the queries above.

---

## 2. The endogenous antioxidant system and how diet supports it vs. bypasses it

| Component | Function | Dietary dependence (support) | What supplementation *bypasses* |
|---|---|---|---|
| **SOD1 / SOD2** | O₂⁻ → H₂O₂ (Cu/Zn cytosol; Mn mitochondria) | Cu, Zn, Mn sufficiency `[no direct citation; textbook]` | Nothing meaningful — a replete system is not rate-limited by cofactor |
| **CAT** | H₂O₂ → H₂O + O₂ | Heme iron `[no direct citation; textbook]` | — |
| **GPX1 / GPX4 / TXNRD1** | Peroxide / **lipid-hydroperoxide** reduction; thioredoxin reduction | **Selenium** (selenocysteine). GPX4's selenocysteine confers resistance to irreversible overoxidation — PMID **29290465** (*Cell* 2018) `[Preclinical-Animal]` | A replete person is not selenoprotein-limited; supplement adds substrate the enzymes do not use (narrow window, §7.3) |
| **GSH / GST axis** | Reductant for GPX; **also detoxifies alkylator metabolites** | Cysteine/glycine/glutamate from protein | **NAC / GSH supplements bypass the sulphur-amino-acid rate limit** — and the same axis confers alkylator resistance (§5.3) |
| **FSP1–CoQ10, lipophilic α-tocopherol** | **GPX4-independent radical-trapping of lipid peroxidation** — FSP1 reduces CoQ10, "acts in parallel to GPX4" — PMID **31634900** (*Nature* 2019) `[Preclinical-Cell + xenograft]` | Vitamin E from food/lipoproteins | Supplemental α-tocopherol / CoQ10 supply the *same trapping capacity from outside* (§6) |
| **NFE2L2 (NRF2) / KEAP1** | Master inducer of the above, plus HMOX1, SLC7A11, GCLM | Electrophilic phytochemicals (e.g., isothiocyanates, curcuminoids) activate it | NRF2 activation is **tumour-promoting as well as protective**: PMID **29731393** (*Cancer Cell* 2018 review: "driver of cancer progression, metastasis, and resistance to therapy"); **Nrf2 stabilises BACH1 via HO-1/heme, promoting lung-cancer metastasis** — PMID **31257023** (*Cell* 2019, mouse) |

**Implication.** Food supports the endogenous system by supplying cofactors the enzymes consume (Se, Cu/Zn/Mn, Fe, sulphur amino acids). **High-dose antioxidant molecules do not do this — they add a *non-enzymatic* ROS/radical sink on top of a replete system, which in tumour models switches off ROS-sensing tumour-suppressive signalling (p53, §7.5) and activates BACH1.** This is the mechanistic dividing line between classes (a)/(b) and (c).

---

## 3. The three evidence classes, kept strictly apart

| Class | Question it can answer | Best evidence found | Verdict for V2 |
|---|---|---|---|
| **(a) Dietary pattern / whole food** | Does a diet rich in plant foods associate with lower incident cancer? | EPIC (n = 142,605 men + 335,873 women): HR **0.97** (0.96–0.99) per 200 g/day more fruit+vegetables; authors: "very small inverse association… caution should be applied" — PMID **20371762** `[Dietary-Observational]` | Weak, population-level, **incidence not outcome in an existing tumour**; pattern ≠ nutrient |
| **(b) Cofactor sufficiency in *deficient* people** | Does correcting a documented deficiency help? | Linxian (nutritionally deficient population, 29,584 adults): β-carotene + vitamin E + selenium combination → total mortality RR **0.91** (0.84–0.99), cancer RR **0.87** (0.75–1.00) — PMID **8360931** (cannot isolate which component) `[Clinical-Trial]`; NPC trial secondary analysis: selenium's prostate-cancer reduction confined to men with **low baseline plasma selenium** (significant treatment × baseline interaction) — PMID **12699469** `[Clinical-Trial, subgroup]` | The **only** class with positive randomized signals — and both are in *deficient* populations and are not sarcoma |
| **(c) High-dose supplementation in *replete* people** | Do isolated antioxidants prevent cancer / improve outcomes? | Overwhelmingly **null or harmful** — ATBC, CARET, SELECT, Cochrane meta-analysis (78 RCTs, 296,707 participants), mouse tumour-progression work (§7) | **Not recommended.** A conclusion amounting to "take antioxidant supplements" is not supported by any source found |

The single most common error in this literature is borrowing the class-(a) epidemiology to justify class-(c) products. The ATBC/CARET/SELECT arms are class (c); EPIC is class (a); they are not interchangeable.

---

## 4. Ranked entries — each with its protect-progenitor / protect-tumour resolution

*Ranking = defensibility of the claim for V2, best first. Every entry: tier · mechanism · evidence in CIC-DUX4 · fusion-agnostic? · chemo screen · which side of the conflict. Directness uses the `docs/10` ladder, Era-B weighting. No feasibility F-band is assigned (dietary / no clinical-development product).*

### R1. Whole-food, plant-forward dietary pattern (class a)
- **Tier:** Dietary-Observational · **Confidence:** low-medium (effect is tiny, PMID 20371762; confounded) · **Directness:** P4 (pathway-only; no sarcoma data).
- **Mechanism:** food-matrix delivery of Se, Cu/Zn/Mn, Fe, sulphur amino acids, carotenoids, polyphenols at concentrations the endogenous system can regulate; does not deliver any compound at supplement-level plasma exposure.
- **Evidence in CIC-DUX4 / Ewing:** None direct.
- **Fusion-agnostic? — checked:** yes (acts on host nutrition, not on the driver). Its *benefit premise* (prevent new rearrangements) is driver-contingent (§0.3).
- **Chemo screen:** CYP3A4: food-level none found in sources checked (PubMed pools above; no study retrieved); P-gp: same; ROS-axis: food-level intake did not appear in any harm signal (all harm signals are isolated supplements); Other: `not screened — out of scope` (anticoagulant/bleeding; food-level). *Caveat:* "none found" ≠ "none exist" — no study of dietary antioxidant pattern × anthracycline/alkylator efficacy was found.
- **Side of the conflict:** **Neither / protect-progenitor, weakly.** Food-level exposure has not been shown to alter tumour redox. Resolution: *lowest-risk entry; also lowest-yield.* A pattern also carries phytochemicals that activate NRF2 (§2) — an unmeasured tumour-side term, flagged for V1 (§11).

### R2. Selenium sufficiency — **only where a deficiency is documented** (class b)
- **Tier:** Clinical-Trial (subgroup/secondary: PMID 12699469; Linxian 8360931 confounded by co-supplements) for the *clinical* signal; Preclinical-Animal for the GPX4 mechanism (PMID 29290465) · **Confidence:** low-medium · **Directness:** P4 (prostate/oesophageal/skin cohorts; not sarcoma); GPX4 dependence in Ewing: P1 (§6).
- **Mechanism:** selenocysteine is required for catalytically robust GPX4 (and GPX1, TXNRD1); GPX4 prevents lipid-peroxide-driven ferroptosis.
- **Evidence in CIC-DUX4:** None. **Ewing:** Ewing lines show selective dependency on selenium-metabolism genes and on GPX4, with FSP1 modulating the response — PMID **42865994** (*Front Oncol* 2026; DepMap-derived + inhibitor/degrader/KO experiments) `[Preclinical-Cell, EWING / P1]`.
- **Fusion-agnostic? — checked:** **unmeasured on the CIC branch.** The GPX4 CRISPR dependency in the repo is 27/27 Ewing lines (existing layer, night 15); **none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix (n = 0)** — so this is an **EWING / P1** claim, **not** a CIC-class claim (ADR-0029/0031).
- **Chemo screen:** CYP3A4/P-gp: none found in sources checked (not a CYP substrate/modulator in any retrieved record) · ROS-axis: selenium feeds peroxide-detoxifying enzymes, so excess is conceptually in the antioxidant class — and has an actual trial record of harm (§7.3).
- **Side of the conflict: BOTH — and unresolvable from the literature.** Correcting a deficiency protects the normal progenitor's GPX4/TXNRD1 **and** the tumour's (Ewing cells are *selenium-metabolism dependent*). **Resolution:** the argument for acting rests on harm from deficiency itself in a deficient person (a clinical-nutrition question), **not** on a V2 benefit; it is not a lever and must not be framed as one.

### R3. Food-level vitamin C / vitamin E / carotenoid sufficiency (class b, replete → no further gain)
- **Tier:** Mechanistic · **Confidence:** low · **Directness:** P4.
- **Mechanism:** ascorbate and α-tocopherol are radical-trapping antioxidants; ascorbate regenerates tocopheroxyl radical `[no direct citation; textbook redox chemistry]`. In a replete person, a further increment is not shown to reduce DSBs.
- **Evidence in CIC-DUX4:** None direct.
- **Chemo screen:** ROS-axis: **isolated** vitamin C antagonised doxorubicin, cisplatin, vincristine, methotrexate and imatinib in leukaemia/lymphoma cells and reduced doxorubicin efficacy in a lymphoma xenograft (PMID **18829561**, *Cancer Res* 2008), and low-dose ascorbic acid reduced the antitumour effect of cisplatin/5-FU in sarcoma-180-bearing mice (PMID **41974524**) — both **supplement-level, not food-level**; no food-level study found.
- **Side of the conflict: protect-progenitor at best; the moment this becomes supplement-level it flips to protect-tumour (§7.6).** Resolution: keep at food-level; do not extrapolate any benefit upward.

### Considered and **excluded** (golden rule "when in doubt, exclude")
- **Polyphenols as antioxidants (curcumin, EGCG, quercetin):** radical-scavenging at achievable plasma concentrations is not established, and their *dominant* in-vivo action is xenobiotic-stress signalling (NRF2 induction), which is tumour-protective on the §2 evidence. No V2 entry; **cross-lane flag to V1 (§11).**
- **Thymoquinone / other phytotherapy:** no sarcoma or chemo-efficacy study retrieved; not ranked.
- **Pharmacologic (intravenous) ascorbate:** a *pro-oxidant* drug class (extracellular H₂O₂ generation — PMID **17502596**, *PNAS* 2007), not a dietary antioxidant; outside V2 and not assessed.
- **Dietary glutathione/NAC boosters:** → DO NOT RECOMMEND (§7.5, §7.7).

---

## 5. Antioxidant interference with doxorubicin, etoposide and ifosfamide — as published pharmacology

> **Not applied to anyone's regimen.** This is a mechanism-by-mechanism read of what the literature says each agent needs in order to kill, and where antioxidants have been tested.

| Agent | Primary cytotoxic mechanism | Is ROS needed for tumour-cell kill? | Where antioxidants were actually tested | Tier / confidence |
|---|---|---|---|---|
| **Doxorubicin** | **Topoisomerase-II poisoning** (DSBs) plus DNA binding / histone and helicase effects; redox cycling to semiquinone → ROS is a *proposed* additional arm. Gewirtz's critical review sets ROS beside DNA-synthesis inhibition, DNA binding, cross-linking and Top2 inhibition, and restricts its weighing to drug concentrations seen in patients — PMID **10075079** (*Biochem Pharmacol* 1999; abstract does not state its ranking `[VERIFY full text]`). In **heart**, DSB formation via **Top2β** precedes the ROS/mitochondrial dysfunction — PMID **23104132** (*Nat Med* 2012; mouse) | **Contested and secondary at clinical concentrations; not established as required.** *Do not assert ROS-dependence.* | **Vitamin C pretreatment attenuated doxorubicin cytotoxicity in K562/RL cells and cut efficacy in an RL xenograft** (PMID **18829561**). **Critically, the authors found only modest ROS effects and a *broader* protection than NAC — mechanism = preserved mitochondrial membrane potential, "not mediated by ROS".** Rebuttal comment exists (PMID 19843868; no abstract retrievable) `[VERIFY]` | Preclinical-Animal (lymphoma xenograft) / Preclinical-Cell; **hematologic lines, not sarcoma**; confidence medium that the *phenomenon* exists, low that it transfers |
| **Etoposide** | **Topoisomerase-II poison**: traps Top2–DNA cleavage complexes, forms DSBs (PMID **36717712**, *Nat Chem Biol* 2023, perspective). A peroxidase-oxidised metabolite (quinone/MPO route) raises etoposide's DNA-damaging activity in *myeloid progenitors* — PMID **38531625** (*FEBS Open Bio* 2024) | **No evidence of ROS-dependence of tumour kill found.** Oxidative *bioactivation* matters for normal haematopoietic genotoxicity, which is a V2-relevant observation (therapy-related translocations) but arises from MPO, not from dietary antioxidant exposure | **No study of antioxidant supplementation × etoposide efficacy found** in PubMed under the queries above (etoposide hits were mechanistic or toxicity-protection in rats, e.g., lycopene/hepatic toxicity — PMID 35940575, which does not measure antitumour efficacy) | Mechanistic; confidence medium on mechanism, **none on interference** |
| **Ifosfamide** | **Direct DNA alkylation**: hepatic activation → ifosforamide mustard "produces irreparable cross-links between DNA strands"; "resistance is due to the ability of neoplastic cells to repair DNA damages"; acrolein → cystitis; chloroacetaldehyde → nephro-/neurotoxicity — PMID **14586139** (*Oncology* 2003 review) | **No — not for the cytotoxic arm.** ROS/GSH enter through *toxicity* (CAA inhibits renal complex I — PMID **16885387**; NAC protects renal tubular cells in vitro with BSO — PMID **17585863**) | **No antioxidant-supplement × ifosfamide efficacy study found.** Relevant adjacent data: **GSH/GST detoxifies alkylator metabolites** — GST P1-1 raised ifosfamide-mustard conjugation 2.3-fold (PMID **8555414**, in-vitro chemistry); in 14 ovarian-cancer patients, ≥ 20% lymphocyte GSH suppression after ifosfamide accompanied remission in 8/9 vs. 1/6 non-suppressors (PMID **9118472**, tiny, observational, different tumour); the thiol **mesna** did not reduce ifosfamide antitumour activity in testicular xenografts (PMID **8180015**; authors attribute mesna's action to binding urinary acrolein) | Mechanistic + Preclinical-Cell; confidence **low-medium** that GSH augmentation would blunt it; **the "not ROS-dependent ⇒ safe" inference is unreliable** (below) |

**Three conclusions, stated plainly.**
1. **Doxorubicin:** ROS-dependence is *not* the right test. The only direct antagonism data (vitamin C) say the damage was **not** ROS-mediated but acted through **mitochondrial integrity** — the very step that the phenotype's intact apoptotic priming depends on. That is the sharpest reading of the protect-progenitor / protect-tumour tension for this phenotype `[Preclinical; hematologic models; FH-2]`.
2. **Etoposide:** a Top2 poison; no evidence either way for antioxidant interference. **State: no study exists** (PubMed, queries above).
3. **Ifosfamide:** the alkylating step does not need ROS, so *mechanism-based reassurance is reasonable for the ROS arm* — **but** (i) the Heaney result shows antagonism of mechanistically dissimilar agents (including a microtubule poison) without ROS involvement, (ii) the GSH/GST axis is an established alkylator-resistance route, and (iii) there is no direct study. The Era-A statement "alkylation-primary ⇒ lower concern" is therefore **half right on mechanism and unsupported as a safety claim.** The only clinical-trial evidence of antioxidant × cytotoxic therapy in cancer is **breast cancer (anthracycline/cyclophosphamide/taxane)**: antioxidant-supplement use before **and** during chemotherapy → recurrence adjHR **1.41** (0.98–2.04; P = .06), death adjHR 1.40 (0.90–2.18) — *prospective cohort ancillary to a randomized trial; supplement use not randomized; not statistically significant* — PMID **31855498** (SWOG S0221) `[Dietary-Observational]`; vitamin B12 and iron signals there are separate and larger.

*Contrast case (not an antioxidant):* dexrazoxane — which removes the **Top2β/iron arm in heart** — showed no overall-survival difference in adults (HR 1.04, 0.88–1.23; 4 studies) in a Cochrane meta-analysis (PMID **36162822**), i.e., blocking a normal-tissue arm *selectively* need not cost efficacy. This is **not** evidence that antioxidants are safe; it illustrates that *selectivity of the protected compartment* is what matters, which a systemic antioxidant does not have. (Regulatory status not asserted here.)

---

## 6. ⚠ GPX4 / ferroptosis note — the sharpest internal conflict in V2 (first examination)

**Model premise (`CASE-BASELINE.md` §4; `chemosensitivity-ddr-cellstate-layer.md` §FH-10.2).** The relapse-seeding compartment is a **GPX4-dependent drug-tolerant persister reservoir**. Hangauer 2017 (PMID **29088702**, *Nature*): persisters from many cancers/drugs acquire GPX4 dependency; GPX4 loss kills them and prevents relapse in mice `[Preclinical-Animal]`. Viswanathan 2017 (PMID **28678785**, *Nature*): a therapy-resistant high-mesenchymal state, **explicitly including sarcomas "fixed in a mesenchymal state"**, depends on the GPX4 lipid-peroxidase pathway `[Preclinical-Cell]`. **Standing bound (night 15):** "GPX4-dependent" does not by itself separate reservoir from bulk (27/27 Ewing lines depend on it, existing layer), and 27/27 is **EWING / P1 — CIC branch n = 0.**

**The V2 problem, step by step.**
1. Ferroptosis defence has **three layers**: GPX4 (GSH/selenium), **FSP1–CoQ10** (PMID 31634900) and **lipophilic radical-trapping antioxidants**, of which **α-tocopherol** is the dominant lipoprotein cargo. *Nature* 2025 (PMID **40500442**): lipoprotein supplementation "robustly inhibits ferroptosis across diverse cancer types, primarily through the delivery of α-tocopherol"; uptake via GAG-linked proteoglycans; disrupting GAG synthesis sensitises cells and **impairs tumour growth in mice** `[Preclinical-Animal; sarcoma not identified in the abstract — panel composition not verified]`. A 2026 HDL/SR-B1 study (PMID **42660455**) restates that α-tocopherol rescues ferroptosis "in vitro and in vivo even in the absence of GPx4" `[Preclinical-Cell; the primary source for the "even without GPx4" statement is not identified here — VERIFY]`.
2. **On this model a lipophilic antioxidant is not neutral — it supplies the reservoir's escape route.** Any exposure that raises α-tocopherol/CoQ10 availability to a GPX4-dependent cell *could* make ferroptosis induction (the forward-lane persister strategy, FH-10.2) less effective, and *could* blunt any ferroptotic component of chemotherapy-induced death.
3. Selenium cuts the other way: it is the **substrate** GPX4 needs (PMID 29290465), and Ewing cells are selenium-metabolism-dependent (PMID 42865994). Repletion helps normal progenitor **and** tumour GPX4.
4. NRF2 activation (§2) induces SLC7A11/GCLM/HMOX1 — the cystine→GSH supply — i.e., **upstream of GPX4**.

**Per-entry verdict on the reservoir side**

| Exposure class | Works for the reservoir? | Evidence quality | Tier |
|---|---|---|---|
| Isolated α-tocopherol (and tocopherol-containing lipoprotein enrichment) | **Plausibly yes — mechanistically the closest match** | Preclinical (cell + mouse); **no study of dietary or supplemental α-tocopherol altering tumour lipoprotein-α-tocopherol in humans or in persisters** | Mechanistic (link to diet = Theoretical) |
| CoQ10 supplementation (FSP1 substrate) | Plausibly yes | Purely mechanistic extrapolation from PMID 31634900; no CoQ10 × tumour-ferroptosis study retrieved | Theoretical |
| Selenium repletion (deficiency) | Supports GPX4 in both compartments | Clinical-Trial subgroup + Preclinical | Mechanistic |
| NAC / GSH boosters | Plausibly yes (cystine/GSH supply) and independent of this, tumour-promoting in mice (§7.5) | Preclinical-Animal | Preclinical-Animal |
| Food-level pattern | **Unmeasured** | none | — |

**What I could not establish (GPX4):** (i) that this phenotype has a persister reservoir at all (unmeasured, `CASE-BASELINE.md` §2); (ii) that food-level or supplement-level α-tocopherol reaches a tumour compartment at an anti-ferroptotic concentration; (iii) whether ferroptosis contributes to chemotherapy-induced death in this phenotype (no sarcoma study retrieved; the retrieved ferroptosis × doxorubicin papers were chemo-sensitisation or resistance models in breast/osteosarcoma, none read in full); (iv) GPX4/FSP1 dependency **on the CIC branch** (n = 0 CRISPR). **Net:** the conflict is real in mechanism and **not demonstrated in dietary exposure** — which is precisely why isolated lipophilic antioxidants stay on the DO NOT RECOMMEND list while this remains open.

---

## 7. DO NOT RECOMMEND

*Load-bearing counter-examples under `SCOPE.md`, not boilerplate. For each: what was randomized, population, effect size, proposed mechanism, identifier verified live 2026-12-27. Doses are what the trial administered, not a statement about anyone.*

### 7.1 ATBC — β-carotene (PMID **8127329**; *N Engl J Med* 1994)
- **Randomized:** 29,133 male smokers, 50–69 years, Finland; 2×2 factorial: α-tocopherol **50 mg/day**, β-carotene **20 mg/day**, both, or placebo; 5–8 years.
- **Result:** lung-cancer incidence **+18%** (95% CI +3 to +36%) with β-carotene; total mortality **+8%** (+1 to +16%), chiefly more lung-cancer and ischaemic-heart-disease deaths. **α-tocopherol: lung cancer −2% (−14 to +12%) — no effect (Era-A said "non-significant reduction"; it was null)**; fewer prostate cancers and **more hemorrhagic-stroke deaths** with α-tocopherol.
- **Post-intervention (PMID 24338499, *Int J Cancer* 2014; 18-year follow-up):** no late effects on incidence (β-carotene lung RR 1.04, 0.96–1.11) — the harm was an on-supplement effect; α-tocopherol's prostate benefit persisted ~8 years; **BMI modified it (interaction p = 0.01): RR 0.87 (0.77–0.98) in overweight vs 1.25 (1.01–1.55) in obese men** — i.e. effect-modification by host state.
- **Proposed mechanism (not demonstrated in the trial):** β-carotene pro-oxidant/oxidised-metabolite behaviour under high oxidative load (smoke) and altered retinoid signalling; **[no direct citation in this session; mechanism inferred from the trial authors' "unexpected" framing and ATBC secondary literature — VERIFY]**. The trial itself *did not identify* a mechanism.
- **Tier:** Clinical-Trial (population: smokers; Directness P4 to this phenotype).

### 7.2 CARET — β-carotene + retinyl palmitate (PMID **8602180**; *N Engl J Med* 1996)
- **Randomized:** 18,314 smokers, former smokers and asbestos-exposed workers; **30 mg/day β-carotene + 25,000 IU/day retinol (retinyl palmitate)** vs placebo; mean 4.0 years.
- **Result:** lung-cancer RR **1.28** (1.04–1.57; 388 cases / 73,135 person-years); all-cause death RR **1.17** (1.03–1.33); lung-cancer death RR 1.46 (1.07–2.00); cardiovascular death RR 1.26 (0.99–1.61, n.s.). Stopped 21 months early.
- **Mechanism:** not established by the trial; same pro-oxidant/retinoid hypotheses as ATBC `[VERIFY]`. **USPSTF evidence review (PMID 35727272, *JAMA* 2022) pools β-carotene ± vitamin A: lung-cancer OR 1.20 (1.01–1.42; 4 RCTs, n = 94,830); CV mortality OR 1.10 (1.02–1.19).**
- **Tier:** Clinical-Trial.
- **Dietary vs supplement:** both trials randomized **isolated supplements**; neither tested carotenoid-rich food. Do not read either as a statement about vegetables (Era-A made this point correctly).

### 7.3 SELECT — vitamin E, and selenium (PMIDs **19066370** [*JAMA* 2009], **21990298** [*JAMA* 2011]; **NCT00006392**)
- **Randomized:** 35,533 men (34,887 in primary analysis; ≥ 50 y Black / ≥ 55 y other; PSA ≤ 4 ng/mL), four arms: **selenium 200 µg/day as L-selenomethionine**, **vitamin E 400 IU/day as all-rac-α-tocopheryl acetate**, both, placebo; planned 7–12 years; stopped for futility/safety.
- **Result (2011 update):** vitamin E → prostate cancer **HR 1.17 (99% CI 1.004–1.36; P = .008)**; absolute +1.6 cases/1,000 person-years; selenium HR 1.09 (0.93–1.27; n.s.); combination HR 1.05 (0.89–1.22; n.s.). 2009 first report: vitamin E HR 1.13 (0.95–1.35; n.s.), selenium 1.04, with a non-significant excess of type 2 diabetes with selenium (RR 1.07, n.s.).
- **Proposed mechanism:** Era-A attributed it to α-tocopherol depleting γ-tocopherol. **The two abstracts do not state a mechanism `[VERIFY; do not cite as established]`.** What is established is the **supplement formulation** tested (a single α-tocopherol ester), not an explanation.
- **Selenium's narrow window — kept separate from SELECT's null:**
  - **NPC trial (selenium 200 µg/day as selenised yeast, n = 1,312 with prior skin cancer): no skin-cancer prevention; later analysis → squamous-cell carcinoma HR 1.25 (1.03–1.51), total non-melanoma skin cancer HR 1.17 (1.02–1.34)** — PMID **14519754**; original report PMID **8971064**. The **prostate-cancer benefit was confined to low baseline selenium** (PMID **12699469**) — the "window".
  - **Cochrane (PMID 29376219; 10 RCTs, 27,232 participants):** any-cancer RR **1.01 (0.93–1.10)** in low-risk-of-bias RCTs — i.e., **no preventive effect of supplements**.
  - **SELECT post-intervention analysis (PMID 42581651, *Am J Epidemiol* 2026):** a *secondary* analysis reports higher risk for Hodgkin lymphoma, multiple myeloma and ALS "based on few cases" — **hypothesis-generating only**.
  - **Era-A inconsistency corrected:** Era-A called 200 µg/day "above the UL (400 µg/day)"; 200 < 400. The UL is **not** the reason for SELECT's null. Tolerable-upper-intake opinion: PMID 36698500 (EFSA 2023, exists; value not read here `[VERIFY]`).
- **Tier:** Clinical-Trial (vitamin E, selenium). Directness P4.

### 7.4 Pooled supplement trials — Cochrane (PMID **22419320**, 2012) and USPSTF (PMID **35727272**, 2022)
- 78 RCTs, 296,707 participants: overall RR 1.02 (0.98–1.05) random-effects; **in 56 low-risk-of-bias trials, supplements increased mortality (RR 1.04, 1.01–1.07)**; β-carotene RR 1.05 (1.01–1.09) and vitamin E RR 1.03 (1.00–1.05) increased mortality; vitamin C 1.02 (0.98–1.07), selenium 0.97 (0.91–1.03) did not. Entailment check returned `neutral` (long abstract); re-read: numbers as stated.
- **Tier:** Clinical-Trial (meta-analysis; **no cancer-treatment populations**).

### 7.5 N-acetylcysteine and the antioxidant–metastasis literature (Sayin 2014 and follow-up)
> **Correction to a recurring shorthand:** Sayin 2014 is a **lung** tumour-*progression* paper; **melanoma metastasis** is Le Gal 2015. The `sarcoma-vector-context` (V2 table), `sarcoma-pre-output-check` (A6) and `sarcoma-orchestrator-intake` (line 88) skills describe Sayin as a "mouse melanoma" metastasis result — that is wrong (§10).

| Paper | Model / what was given | Finding | Mechanism proposed |
|---|---|---|---|
| **Sayin 2014** — PMID **24477002** (*Sci Transl Med*) | B-RAF- and K-RAS-driven mouse lung cancer; dietary **NAC** and **vitamin E** | Markedly **increased tumour progression and reduced survival**; unrelated molecules gave coordinated transcriptome changes (reduced endogenous antioxidant genes) | **Reduced ROS → reduced DNA damage → reduced p53 expression → more proliferation**; p53 inactivation phenocopies and abolishes the effect (abstract). Authors flag smokers/COPD patients receiving NAC. *(Era-A's "suppresses Nrf2-VEGF angiogenesis" is not in the abstract — unverified.)* |
| **Le Gal 2015** — PMID **26446958** (*Sci Transl Med*) | Endogenous mouse melanoma; **NAC**; human melanoma cells with NAC/Trolox | **Increased lymph-node metastases**, no effect on primary tumour size; increased migration/invasion, not proliferation | Raised GSH/GSSG ratio; new-GSH-synthesis-dependent; **RHOA activation** |
| **Wiel 2019** — PMID **31257027** (*Cell*) | KRAS-driven lung cancer; long-term **NAC** and **vitamin E** | **Promote metastasis** | Reduced free heme → **BACH1 stabilised** → ↑ HK2/GAPDH → glycolysis-dependent metastasis; BACH1 targeting prevents it. Companion **Lignitto 2019**, PMID **31257023**: Nrf2 → HO-1 → heme loss → Bach1 stabilised → metastasis |
| **Piskounova 2015** — PMID **26466563** (*Nature*) | Human melanomas in NSG mice | Metastasising cells experience blood/visceral oxidative stress not seen in subcutaneous tumours; **"antioxidants promoted distant metastasis"**; folate-pathway (NADPH) inhibition suppressed it | Oxidative stress is a barrier to distant metastasis; antioxidants lift it |
| **Kashif 2023** — PMID **36774779** (*Redox Biol*) | 104 redox compounds screened; four diet-relevant (vit C, β-carotene, retinyl palmitate, canthaxanthin) in BRAF^V600E melanoma mice | **Accelerated metastasis**; BACH1 activated; vitamin C ranked first for increasing migration | BACH1 |
| **Counter-signal — PMID 35892873** (*Cancers* 2022; NAC in melanoma xenografts) | NAC in melanoma xenografts | Metastatic spread, but **NAC *increased* ROS there** and **Trolox *decreased* metastatic growth** | Nrf2/GCL/xCT-dependent — **conflicts with a simple "ROS-lowering → metastasis" story** |
| **Counter-signal — Zhu 2016, PMID 29721548** (*React Oxyg Species*) | **Nrf2-null host mice** receiving B16-F10 cells | Melanoma growth and lung metastasis *increased* | Host (not tumour-cell) Nrf2 loss; shows the effect is context-dependent |

- **Dose/human relevance flag:** all are mouse studies; the abstracts do not give human-equivalent exposures `[concentration-mismatch not resolvable from abstracts]`. **No human evidence that NAC promotes metastasis; no CIC-DUX4 or Ewing study of NAC/vitamin E found** (PubMed queries above).
- **Tier:** Preclinical-Animal (confidence medium that the phenomenon is real and replicated across ≥ 3 groups and ≥ 3 tumour types; low for transfer — the models are RAS/RAF-driven carcinoma and melanoma; Directness P4). **Lung is a metastatic site of the index phenotype**, which is the reason this is load-bearing here (FH-4).
- **Related (GSH supply, human, observational):** retrospective propensity-matched breast-cancer cohort — glutathione intake associated with recurrence 31.8% vs 22.2% (P = .010) — PMID **39709466**; single centre, retrospective, treatment-indication confounded → **Dietary-Observational, confidence low**.

### 7.6 Vitamin C supplements alongside cytotoxic therapy
- PMID 18829561 (Heaney 2008, *Cancer Res*): above (§5) — hematologic lines + lymphoma xenograft; antagonism via mitochondrial membrane potential, not ROS. **PMID 41974524 (2026):** low-dose ascorbic acid reduced the antitumour effect of cisplatin or 5-FU in sarcoma-180-bearing mice (old murine line; non-index drugs). **SWOG S0221 (PMID 31855498):** §5. **Tier:** Preclinical-Animal / Dietary-Observational. **No study in Ewing/round-cell sarcoma with the index agents found.** Concentration flag: cell-loading with dehydroascorbate in culture ≠ oral intake (no human PK in these abstracts).

### 7.7 α-Tocopherol (± β-carotene) during radiotherapy — a *non-chemo* treatment trial worth knowing
- PMIDs **15812073** (*JNCI* 2005) and **16027437** (*JCO* 2005): 540 stage I–II head-and-neck cancer patients; **α-tocopherol 400 IU/day ± β-carotene 30 mg/day** (β-carotene arm stopped for ethical concerns after 156 enrolled) from the first day of RT and for 3 years. Second primary cancers **HR 2.88 (1.56–5.31) during supplementation** but HR 0.41 (0.16–1.03) after stopping; recurrence-or-second-primary HR 1.86 (1.27–2.72) during; local recurrence HR 1.37 (0.93–2.02; n.s.); **fewer acute radiation adverse effects** (OR 0.72, 0.52–1.02). Authors: high-dose antioxidants "might compromise radiation treatment efficacy". **Radiotherapy, not cytotoxic chemotherapy — transfer to VDC/IE is by analogy.** Tier: Clinical-Trial.

### 7.8 Stacking and "lipophilic anti-ferroptotic" antioxidants (α-tocopherol, CoQ10)
- Stacking: no trial shows additive V2 protection; Cochrane (7.4) pools β-carotene, vitamins A/C/E and selenium singly and in combination without benefit. Mechanistic interactions (ascorbate–tocopherol recycling) `[no direct citation; textbook]`.
- Lipophilic RTAs: **Theoretical** per §6 — **not recommended while the reservoir conflict is unresolved.**

---

## 8. Forward Hypotheses

**[Forward Hypothesis FH-V2-1] — Antioxidant interference tracks mitochondrial priming, not the drug's ROS-dependence.**
- *Hypothesis:* In apoptotically primed round-cell lines, vitamin C / DHA loading attenuates cell death from **doxorubicin, etoposide and the active ifosfamide metabolite 4-hydroperoxy-ifosfamide** in proportion to baseline BH3-profiling priming, irrespective of whether the drug is ROS-dependent; unprimed lines show little antagonism.
- *Mechanistic basis:* PMID 18829561 (preserved ΔΨm, "not mediated by ROS", across mechanistically dissimilar drugs) + the Era-B finding of intact priming in this phenotype (ADR-0021).
- *Test:* Ewing lines and the three DepMap CIC-DUX4 lines (n = 3, reported separately — ADR-0029), ± DHA loading, readouts: BH3 profile, ΔΨm (TMRM), cleaved-caspase, clonogenic survival; pre-registered kill criterion: antagonism uncorrelated with priming (|ρ| < 0.3, n ≥ 8 lines) or absent for the alkylator.
- *Why untested:* the 2008 study used K562/RL hematologic lines and did not test alkylators/etoposide.

**[Forward Hypothesis FH-V2-2] — Lipophilic radical-trapping antioxidants shield GPX4-dependent persisters from GPX4/FSP1 inhibition.**
- *Hypothesis:* Ifosfamide-metabolite-derived persister populations in Ewing/CIC-DUX4 lines are GPX4-dependent (PMID 29088702) and their sensitivity to GPX4 inhibition is shifted by α-tocopherol delivered as lipoprotein cargo (PMID 40500442) and by CoQ10/FSP1 (PMID 31634900, 42865994). A tocopherol/CoQ10-rich milieu therefore *rescues* persisters from the ferroptosis arm of FH-10.2.
- *Test:* generate persisters in vitro with 4-hydroperoxy-ifosfamide (or doxorubicin); ± GPX4 inhibitor (e.g., RSL3/ML210) ± FSP1 inhibitor; ± α-tocopherol-loaded lipoprotein or serum with measured α-tocopherol; readouts: C11-BODIPY lipid-peroxide, persister survival, relapse-like regrowth. **Falsifier:** α-tocopherol does not shift the GPX4-inhibitor dose-response in persisters (> 2-fold, pre-registered).
- *Why untested:* the 2025 lipoprotein work did not (to my reading of its abstract) examine chemotherapy-derived persisters or round-cell sarcoma. **Design implication for any ferroptosis-directed trial: record α-tocopherol and CoQ10 status as covariates** (study-design statement, not advice).

**[Forward Hypothesis FH-V2-3] — Antioxidant-induced BACH1 stabilisation promotes lung colonisation in round-cell sarcoma.**
- *Hypothesis:* NAC/vitamin E increase heme-depletion-dependent BACH1 and glycolysis-driven lung colonisation of Ewing-like cells, as in KRAS lung cancer (PMID 31257027).
- *Test:* tail-vein and orthotopic Ewing and CIC-DUX4 xenograft lung-colonisation assays ± NAC/vitamin E ± BACH1 knockout; also test whether the Ewing CD44-high ROS-adaptive state (PMID 42925917) is the BACH1-responsive subpopulation. **Falsifier:** no change in lung burden with antioxidants, or no BACH1 stabilisation (immunoblot).
- *Why untested:* all antioxidant-metastasis work is carcinoma/melanoma.

**[Forward Hypothesis FH-V2-4] — Which of the three layers of ferroptosis defence the reservoir relies on is a biomarker question with a V2 consequence.** If persisters rely on FSP1/α-tocopherol rather than GPX4, the lipophilic-antioxidant caution above strengthens (FSP1-high); if on GPX4/selenium, selenium status matters more. *Test:* paired GPX4/FSP1/AIFM2 expression and lipidomics in persister vs bulk within one model (the existing layer already states the within-model comparison is what is needed). *Falsifier:* no persister-specific shift in FSP1 or α-tocopherol uptake genes.

---

## 9. What I Could Not Establish (including red-team results)

1. **Any antioxidant × cytotoxic-drug interference in sarcoma with doxorubicin, etoposide or ifosfamide** — not found in PubMed (queries in header). The closest sarcoma evidence is a murine sarcoma-180 study with different drugs (PMID 41974524); the closest clinical evidence is breast cancer (PMID 31855498).
2. **Whether ROS contributes to doxorubicin or etoposide killing of this tumour at clinical concentrations** — Gewirtz (PMID 10075079) was read at abstract level only `[VERIFY full text]`.
3. **Whether dietary or supplemental α-tocopherol/CoQ10 changes tumour ferroptosis sensitivity in humans** (§6).
4. **CIC-DUX4-specific anything.** No antioxidant, NRF2/KEAP1, GPX4 or ROS measurement in CIC-DUX4 was found; CIC-DUX4 CRISPR n = 0. Every GPX4/Ewing figure is **EWING / P1**.
5. **Selenium status, SLFN11, persister reservoir** — all unmeasured in the phenotype.
6. **Human-equivalent exposure** for every mouse study (abstracts give none).
7. **Mechanism of SELECT's vitamin-E harm and ATBC's β-carotene harm** — not established by the trials; the proposed mechanisms in the Era-A file are `[VERIFY]` and I do not endorse them.
8. **Piskounova 2015, Gewirtz 1999, EFSA selenium UL** were located but not read in full; **the Heaney rebuttal comment (PMID 19843868) had no retrievable abstract.**
9. **Entailment triage, 26 pairs:** 20 `entailment`; **6 non-entailment returns re-read against the abstract**: ATBC β-carotene (neutral, E 0.18 — abstract states +18%, 3–36%: confirmed by reading); ATBC α-tocopherol "reduced lung cancer" (neutral — deliberately false test claim; abstract says −2%, no effect); CARET (neutral, E 0.15 — abstract RR 1.28: confirmed); SELECT selenium "did not prevent" (contradiction, C 0.78 — negation artefact; abstract HR 1.04, n.s.: confirmed); SWOG S0221 "significantly associated" (neutral — my claim was *too strong*; abstract P = .06 — **I wrote it as not significant**); Cochrane "β-carotene and vitamin E significantly increased mortality" (neutral — abstract RRs 1.05 and 1.03, the latter's lower CI 1.00: **I wrote it with the intervals**). Scores are reading order only and clear nothing.
10. **Directness / feasibility:** no F-band assigned (diet/supplement; nothing in clinical development). Directness P4 almost throughout; Ewing GPX4 P1.

**Atypical-case note.** All V2 antioxidant entries are **fusion-agnostic in mechanism** (host redox machinery) — **checked, not assumed**: the harm/interference claims are property-of-agent and independent of the driver; the *benefit* premise (prevent new translocations) is driver-contingent (§0.3); and any tumour-side ferroptosis/NRF2 statement is **Ewing / P1 with the CIC branch unmeasured**. They apply to the fusion-unconfirmed subgroup no worse and no better than to anyone.

---

## 10. Era-A `antioxidant-protocol.md` — defects recorded (not fixed)

| # | Identifier / claim in the Era-A file | Finding |
|---|---|---|
| 1 | **PMID 22009905** ("Cook et al., JAMA 2011", SELECT) | **Resolves to an unrelated paper:** *Posterior cervical spine arthrodesis incorporating C2 laminar screw fixation…* (Hu Y, *Orthop Surg* 2010). **Defective identifier.** (SELECT's 2011 vitamin-E report is Klein EA, PMID 21990298 — the file also cites it, correctly.) |
| – | PMIDs 8127329, 8602180, 19066370, 21990298, 24477002 | **Resolve correctly** (titles and journals match). |

**Count: 1 defective PMID of 6 PMIDs cited.** Non-PMID problems (not identifiers, listed for completeness): "Hickey et al., *J Nutr Env Med* 2008", "Janelle et al., 2020" and "Abdelhamid et al., 2020" carry **no identifier** (the first two tagged "verify" by Era-A itself; an author+title PubMed query for Hickey returned nothing — **not found in PubMed**); factual errors — ATBC α-tocopherol "non-significant reduction in lung cancer" (actually −2%, CI −14 to +12%), "selenium 200 µg/day above the 400 µg/day UL" (self-contradictory), Sayin's title paraphrased ("Lung *Tumor*" vs "Lung *Cancer*"), and the Sayin "Nrf2-VEGF" mechanism not present in the abstract. **The sibling Era-A copy `v3/antioxidant-protocol.md` cites five PMIDs (16393888, 18829561, 17502596, 24552266, 26446958); all five resolve to real records on topic — I did not audit its claims.** **Skill-text defect (outside this file; `.claude/` not edited):** `sarcoma-vector-context` (V2 table), `sarcoma-pre-output-check` (A6) and `sarcoma-orchestrator-intake` (NAC line) describe "Sayin 2014 … mouse melanoma [metastasis]"; Sayin 2014 is a mouse *lung* progression study — the melanoma-metastasis work is Le Gal 2015 (PMID 26446958).

---

## 11. Cross-vector flags

- **V1 (tonight's other lane — polyphenol exposure):** **curcumin, EGCG, quercetin, sulforaphane** serve both vectors with **opposite-signed readings of the same mechanism.** V2's antioxidant rationale for them is Mechanistic at best (radical-scavenging at plasma-achievable concentrations not established); their dominant in-vivo action is **NRF2/xenobiotic-stress induction**, which §2 shows is tumour-protective and BACH1/ferroptosis-resistance-promoting (PMIDs 29731393, 31257023). **V1 should not cite "antioxidant benefit"; V2 gives these no ranked entry.** Era-A V1 also carries an unsourced curcumin–Topo-II attribution (V1 v6 summary) — consistent with this lane's "polyphenol claims need re-sourcing".
- **Omega-3 EPA/DHA (V1/V2/V4):** PUFAs are the **substrates** of lipid peroxidation that GPX4 defends against (PMID 28678785 describes PUFA-synthesis enzymes in the GPX4-dependent state). An omega-3-rich milieu could be pro-ferroptotic *or* neutral for persisters — **not examined in any retrieved source**; flagged as a V1/V4 forward question, not a claim.
- **Selenium (V1/V2/DNA-repair specialist):** same narrow window; the DNA-repair specialist should carry the §7.3 selenium bullet verbatim rather than re-derive it.
- **V3:** a ferroptosis-induction arm (GPX4/FSP1) is the forward-lane partner of the "reservoir" model — V2's lipophilic-antioxidant caution is a **design constraint on it** (FH-V2-2).
- **V4:** NRF2 activation and chronic antioxidant exposure effects on immune/NK function not examined here.
- **Orchestrator:** `findings-ranking.md` maintenance — the new Era-B items are (i) *antioxidant interference tracks mitochondrial integrity, not ROS-dependence* (Preclinical, hematologic) and (ii) *lipophilic RTA ↔ GPX4-reservoir conflict* (Mechanistic/Theoretical; Ewing-proxy; CIC n = 0). Neither should rank above a real-data vector finding.

---

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or treatment recommendation, and not an assessment of any individual's intake or regimen. Anyone considering any supplement or dietary change alongside cytotoxic therapy should take this document to their treating oncologist and hospital pharmacist, who hold the medication list, organ function, cycle details and the authority to act. Revisit when: a CIC-branch GPX4/NRF2 dataset exists; a sarcoma antioxidant × chemotherapy study appears; or persister-vs-bulk lipidomics in a round-cell model is published.*
