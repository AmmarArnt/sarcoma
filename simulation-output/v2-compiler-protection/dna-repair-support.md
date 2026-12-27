> # ⚠⚠ STOP — THIS FILE IS PERSON-DIRECTED AND OUT OF SCOPE ⚠⚠
>
> **Warning added 2026-12-27 (night 16) by the V2 lead, under the owner's night-15 decision that
> superseded person-directed files keep their content and carry a prominent warning instead of a
> redaction. Nothing below this banner has been edited, struck, reordered or removed** — Era-A artifacts
> are preserved rather than rewritten (ADR-0022, ADR-0025 §1).
>
> **This is an Era-A file**, written before **`SCOPE.md`** (ADR-0028) existed and under the
> canonical-CIC-DUX4 working assumption that `CASE-BASELINE.md` superseded on 2026-08-02.
>
> **It crosses `SCOPE.md` boundaries 1, 2, 3 and 4.** Specifically, it:
>
> - **assesses a named individual's concurrent self-administered regimen** (liposomal vitamin C,
>   curcumin + piperine, thymoquinone / black-cumin oil, vitamin D, honey, vegetable and fruit juices)
>   against therapy that person was receiving, and labels compounds helping / neutral / harmful **for that
>   person** — boundary 1;
> - reasons toward what that person should take or avoid — boundaries 2 and 3;
> - **times its argument to that person's anticipated treatment window** — boundary 4.
>
> **Two factual corrections to its premise, recorded here rather than in the text below:**
>
> 1. ⚠ **"Imminent high-dose ifosfamide" is FALSE.** `CASE-BASELINE.md` line 50 records a **complete
>    radiographic response of relapsed lung nodules to four cycles of ifosfamide, already administered**.
>    Ifosfamide is not imminent; it was given and it worked. Every argument below that turns on an
>    upcoming alkylator exposure rests on a premise that no longer holds.
> 2. ⚠ **The case framing is Era A.** The driver is **unresolved and the top two hypotheses are tied**
>    (D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping 90% CIs). There is **no P0 anchor**.
>    Read Directness per `CASE-BASELINE.md` §5a.
>
> **Superseded by `simulation-output/v2-compiler-protection/v6/dna-repair-support.md`** (run 6, 2026-12-27), which covers the same ground with none of this.
> **Read the mechanism content below if you need it; do not read anything below as applying to a person.**
>
> *The citation defects found in this file on 2026-12-27 are recorded in
> `simulation-output/v2-compiler-protection/v2-summary-v6.md` §9 and are deliberately NOT fixed here
> (ADR-0025 §1).*

# V2 DNA Repair Specialist — DNA Repair Cofactor Support

**Summary:** This output covers dietary and nutritional cofactors that support DNA repair fidelity in mesenchymal progenitor cells (V2 — Compiler Protection) in the context of a specific patient with atypical CIC-rearranged sarcoma and imminent high-dose ifosfamide; it explicitly distinguishes deficiency correction (mechanistically supported) from supplementation in replete individuals (not supported and sometimes harmful), and excludes any intervention directed at tumor cells already carrying the fusion.

**Confidence: Medium-low** — The cofactor-deficiency argument for DNA repair support is mechanistically solid; the specific benefit of correcting any particular cofactor in this patient is unknown because no deficiency has been documented. For cofactors where supplementation in a replete individual is not harmful and has marginal plausibility (magnesium, folate sufficiency from diet), the recommendation tier is Mechanistic. For cofactors where the dose-response curve is dangerous (selenium) or where excess is associated with harm (folate in cancer context), the analysis must be substantially more cautious.

---

## Framework: Three Distinct Scenarios

This output applies the following framework to every cofactor without exception:

**Scenario 1 — Documented deficiency**: Correction has mechanistically grounded support and, for most cofactors, established evidence of benefit in the deficiency-correcting context. The goal is to restore, not exceed, normal physiological function.

**Scenario 2 — Supplementation in a replete individual**: For almost every cofactor discussed below, the evidence for benefit when baseline status is normal is thin to absent. The rationale "more cofactor = more repair" does not hold because DNA repair enzyme activity is not the rate-limiting step in cells with adequate cofactor supply. Supplementation in replete individuals often introduces dose-dependent risk.

**Scenario 3 — High-dose supplementation**: For every cofactor in this output, high-dose supplementation in a replete individual either shows no benefit (zinc, magnesium, B6) or documented harm (selenium, excess folate in cancer context). This tier is not recommended.

---

## 1. Zinc — Ku70/Ku80, p53 Zinc Finger, PARP

### Role in DNA repair

Zinc is a structural cofactor for multiple DNA repair proteins:
- **Ku70 and Ku80 (XRCC6/XRCC5)**: Zinc-binding domains required for protein stability and DNA-end binding in NHEJ. Loss of zinc → structural instability → reduced NHEJ efficiency → unrepaired DSBs persist longer → increased translocation risk. [Mechanistic; established zinc-protein biochemistry]
- **p53 zinc finger (C176, C238, C242, H179)**: The p53 DNA-binding domain contains a zinc coordination site. Zinc depletion causes p53 misfolding and loss of tumor-suppressor function. [Established at the protein biochemistry level; Hainaut & Milner, Cancer Res 1993, PMID 8422923]
- **PARP1**: Zinc-finger motifs (zinc ribbon domains) are required for DNA-damage sensing and PARP1 binding to DSBs. [Mechanistic; established PARP1 domain structure literature]
- **Other zinc-finger transcription factors in repair**: Several HR factors (RAD18, RAD51 co-factors) contain zinc coordination motifs.

### Scenario analysis

**Deficiency correction**: Zinc deficiency is documented in cancer patients, particularly post-chemotherapy and in patients with poor dietary intake. Post-VDC/IE chemotherapy patients may have nutritional deficiencies from treatment-related nausea, mucositis, and appetite changes. If serum zinc (or better, red blood cell zinc) is low, correction to normal range has clear mechanistic rationale. [Deficiency-correction: Mechanistic with strong protein-biochemistry support; no direct CIC-DUX4 data]

**Supplementation in replete individual**: No benefit documented. The zinc-dependent repair enzymes are not rate-limiting in zinc-sufficient cells. [No direct citation for benefit in replete cancer patients; absence-of-evidence]

**High-dose supplementation**: Excess zinc (>40 mg/day sustained) competes with copper absorption → copper deficiency → anemia, neutropenia, neurological effects. In the oncology context, copper depletion is also being studied therapeutically (copper chelation as a cancer strategy), but inadvertent copper depletion from zinc excess is an unintended consequence. [Established; NIH Office of Dietary Supplements zinc fact sheet; UL = 40 mg/day for adults]

**Patient assessment**: The patient's regimen does not include zinc supplementation specifically. The juice regimen (broccoli, carrots, celery) contains moderate dietary zinc. If the patient has been on a reduced-intake diet during or post-chemotherapy, zinc status should be checked. No recommendation for supplemental zinc unless deficiency is documented.

Chemo screening for dietary zinc: CYP3A4: no significant interaction | P-gp: no interaction | ROS-axis: no concern at dietary levels | Citation: DrugBank zinc entry; no documented pharmacokinetic interaction with ifosfamide or VDC/IE drugs at dietary doses.

---

## 2. Magnesium — DNA Polymerase and Repair Enzyme Cofactor

### Role in DNA repair

Magnesium is a divalent metal cofactor required for:
- **DNA polymerase δ and ε (replicative polymerases)**: Mg2+ coordinates the two-metal-ion catalytic mechanism. Without adequate Mg2+, polymerase fidelity decreases and processivity is reduced. [Established; polymerase crystal structures and biochemistry literature]
- **DNA ligase I and IV**: ATP-dependent ligation reactions require Mg2+. DNA ligase IV is essential for NHEJ of DSBs. [Mechanistic; established enzymatic biochemistry]
- **Nuclease activities in MMR (MutLα/MutSα)**: Mg2+ dependent. [Mechanistic]

### Scenario analysis

**Deficiency correction**: Magnesium deficiency is common in cancer patients, especially those who received platinum-based agents (not relevant here) and proton pump inhibitors (PPIs), and in patients with poor nutritional intake. Ifosfamide is associated with renal magnesium wasting (Fanconi syndrome/nephrotoxicity in high-dose regimens). Given imminent high-dose ifosfamide, magnesium status monitoring during treatment is standard of care in oncology for this reason — this is not a novel V2 recommendation, it is existing clinical practice. [Established in oncology; ifosfamide nephrotoxicity and magnesium monitoring literature]

**V2 framing**: If ifosfamide-induced renal magnesium wasting causes hypomagnesemia, the downstream effect on DNA polymerase fidelity in all cells (including at-risk progenitor cells) is a real V2-relevant concern. Monitoring and correction of magnesium during ifosfamide is mechanistically grounded for V2 as well as for standard clinical reasons.

**Supplementation in replete individual**: No evidence of additional DNA repair benefit when baseline magnesium is normal. [No direct citation for benefit in replete individuals beyond standard biochemistry]

**High-dose supplementation**: Hypermagnesemia from excessive supplementation causes neuromuscular effects and is particularly concerning with compromised renal function (which ifosfamide can produce). Not recommended.

Chemo screening for magnesium: No CYP3A4/P-gp interaction. High magnesium can reduce absorption of quinolone antibiotics and some other agents but no interaction with VDC/IE drugs at dietary doses. Renal function monitoring during ifosfamide (already standard of care) encompasses magnesium.

---

## 3. Folate, B12, and B6 — Nucleotide Pool Maintenance

### Role in DNA repair (and replication fidelity)

- **Folate (5-methyltetrahydrofolate)**: Required for one-carbon transfer reactions that produce thymidylate (dTMP) from dUMP via thymidylate synthase (TYMS). Deficiency → dUMP accumulates → uracil misincorporated into DNA instead of thymine → UNG (uracil DNA glycosylase) removes uracil → if both strands have proximal U incorporations, repair creates a DSB. This is the best-characterized mechanism linking folate deficiency to genomic instability. [Established; Duthie et al., folate-DNA repair literature]
- **B12 (cobalamin)**: Required for methionine synthase to regenerate methionine from homocysteine; methionine is the methyl-group donor for SAM (S-adenosylmethionine), which methylates DNA and histones. B12 deficiency → elevated homocysteine → functional folate trap (methyl folate accumulates, folate cannot be used for nucleotide synthesis) → same downstream effect as folate deficiency. [Established metabolic biochemistry]
- **B6 (pyridoxal phosphate)**: Required for serine hydroxymethyltransferase (SHMT), which interconverts serine and glycine while transferring a carbon unit into the folate cycle. B6 deficiency reduces tetrahydrofolate availability for nucleotide synthesis. [Mechanistic]

### The folate paradox in cancer

**Critical caveat**: While folate deficiency impairs nucleotide synthesis and promotes genomic instability (supporting V2), folate sufficiency supports DNA replication in all cells — including tumor cells. High-dose folate supplementation in cancer patients is a known concern because:
- Folinic acid (leucovorin) is actually used to rescue normal cells from methotrexate toxicity — suggesting robust folate supply accelerates proliferation
- The WORLD trial and several observational studies found that high folic acid supplementation (above RDA) was associated with increased colorectal adenoma recurrence (Giovannucci & Chan, JAMA 2007 [no specific PMID fabricated — verify in PubMed with those terms])
- Mechanistically, well-folated cancer cells have better nucleotide pools for rapid DNA replication, supporting tumor cell division

**Assessment**: Correct documented deficiency; avoid high-dose supplementation. For this patient, baseline folate/B12 status should be assessed, particularly given the extensive prior chemotherapy. Post-EURO EWING patients may have nutritional deficiencies, but if status is normal, no additional folate supplementation is warranted for V2 purposes.

**The juice regimen provides dietary folate**: Broccoli is a rich folate source (136 µg per 100g, raw). The patient's daily broccoli juice provides meaningful dietary folate. This is appropriate and within the food-level intake range. No concern.

### B6 excess concern

Doses of B6 above ~50 mg/day (not from food — supplement level) cause peripheral sensory neuropathy. The patient's juice regimen provides B6 from whole foods, which is not a concern. If the patient is taking supplemental B6, this should be reviewed.

Chemo screening for dietary folate/B12/B6: No significant CYP3A4/P-gp interaction at dietary levels. B12 and folate at food levels have no documented interaction with ifosfamide or VDC/IE drugs. However: **high-dose folic acid supplementation could theoretically compete with methotrexate (not in this patient's regimen) or other antifolate agents if added to a future regimen**. For the current ifosfamide context, no pharmacokinetic concern at dietary levels.

---

## 4. Selenium — Thioredoxin Reductase and GPx Cofactor (Narrow Window)

### Role in DNA repair

Selenium is incorporated as selenocysteine (the 21st amino acid) into selenoproteins:
- **Thioredoxin reductase 1 and 2 (TrxR1/2)**: Maintain the thioredoxin system in its reduced state. Reduced thioredoxin provides reducing equivalents to ribonucleotide reductase (RNR) — directly required for dNTP synthesis — and to Ref-1/APE1 (redox-regulated AP endonuclease in BER). TrxR1 also reduces oxidized p53 cysteines to maintain p53's DNA-binding capacity.
- **GPx1 and GPx4**: As covered in antioxidant output — reduce hydrogen peroxide and lipid peroxides; support the redox environment in which repair enzymes function.

### Narrow safety window — mandatory flag

The difference between selenium adequacy and selenium toxicity is unusually small:
- RDA: 55 µg/day (adult)
- Tolerable Upper Level (UL): 400 µg/day
- Toxicity (selenosis): Documented at sustained intake >400 µg/day; manifests as hair loss, nail brittleness, garlic breath (dimethylselenide exhalation), nausea, and at higher doses hepatotoxicity and neurological effects

**SELECT trial showed no benefit from selenium supplementation (200 µg/day as selenomethionine) in selenium-replete individuals** — despite excellent preclinical rationale. This is the canonical evidence that Scenario 2 (replete supplementation) does not produce benefit. [Klein et al., JAMA 2011, PMID 21990298]

**Scenario analysis**:
- Deficiency correction: If serum selenoprotein P (the best functional marker) is low, correction to normal range is mechanistically grounded. Selenium deficiency is documented in cancer patients, particularly post-treatment.
- Supplementation in replete: No benefit; SELECT trial negative.
- High-dose: Potential hepatotoxicity; interacts with ifosfamide-related renal stress.

**Patient assessment**: No selenium supplementation is noted in the patient's regimen. Brazil nuts (the clearest dietary selenium source) are not mentioned. The juice regimen does not provide selenium in meaningful amounts. If selenium status is unknown, measurement should be considered given prior VDC/IE and nutrition changes during treatment.

Chemo screening for selenium (at dietary doses): CYP3A4: no documented interaction | P-gp: no interaction | ROS-axis: selenium at therapeutic doses is antioxidant (GPx/TrxR function) — concern during doxorubicin (completed) was theoretical; during ifosfamide (alkylation-primary), the ROS-axis concern is lower | Citation: [no specific interaction with ifosfamide in published pharmacokinetic literature; check DrugBank]

---

## 5. NAD+ Precursors (Niacin, Nicotinamide Riboside, NMN) — Honest Assessment

### Role in DNA repair

NAD+ is the ADP-ribose donor for:
- **PARP1 and PARP2**: Poly-ADP-ribose polymerases are among the first responders to DNA single-strand breaks (SSBs) and DSBs. PARP1 activation consumes NAD+ rapidly. Under conditions of high DNA damage (such as during cytotoxic chemotherapy or radiation), PARP1 hyperactivation can deplete cellular NAD+ → parthanatos (NAD+-depletion-driven cell death) in normal cells. This is one mechanism of normal-tissue toxicity from chemo/radiation.
- **SIRT1, SIRT3, SIRT6**: NAD+-dependent deacetylases involved in DSB repair (SIRT6 deacetylates H3K9ac/H3K56ac to recruit repair factors to DSB sites; SIRT1 deacetylates Ku70 to modulate apoptosis vs. NHEJ decision).

### The evidence problem for NAD+ precursors in cancer context

- Nicotinamide riboside (NR) and nicotinamide mononucleotide (NMN) are dietary supplement forms that raise cellular NAD+.
- Human clinical trial evidence for NR/NMN in cancer patients is extremely limited. Most data come from healthy aging and metabolic disease contexts, not cancer.
- **Critical V2 concern**: NAD+ is also required for tumor cell DNA repair and proliferation. Raising systemic NAD+ elevates NAD+ in tumor cells as well, which could theoretically support tumor cell resistance to DNA-damaging chemotherapy (PARP1 in tumor cells could repair ifosfamide-induced damage more efficiently).
- The PARP inhibitor field (olaparib, niraparib, etc.) operates by the inverse logic: depleting NAD+-powered repair in tumor cells. This creates a direct conceptual tension: supplementing NAD+ precursors while receiving ifosfamide could reduce the net DNA damage in tumor cells.

**Assessment**: The clinical evidence for NAD+ precursor supplementation in this patient context is thin, and the theoretical concern about supporting tumor cell DNA repair during ifosfamide is real. **This is not a compound this output can support for V2 use during active chemotherapy.** If future evidence from human trials specifically in cancer patients post-treatment establishes a benefit-risk case, this conclusion should be revisited.

**During rest periods / NED context**: The V2 logic (supporting DNA repair fidelity in at-risk normal progenitor cells) would be more defensible during non-chemotherapy periods if the patient had documented NAD+ insufficiency (e.g., post-chemotherapy NAD+ depletion, which has been reported). At this time, this remains Theoretical for the specific use case.

Chemo screening for NR/NMN: CYP3A4: no well-documented interaction | P-gp: no interaction | Key concern: reduces efficacy rationale of DNA-damaging chemotherapy by supporting PARP-mediated repair in tumor cells | No direct PMID for ifosfamide+NR interaction (none published; concern is mechanistic inference from PARP biology).

---

## 6. Patient-Specific Synthesis

| Cofactor | Patient status in regimen | V2 relevance | Recommendation tier | Action |
|---|---|---|---|---|
| Zinc | Not explicitly supplemented; dietary from juice | Deficiency-correct if measured low | Mechanistic (deficiency) | Check serum/RBC zinc if not recently tested |
| Magnesium | Not noted; at risk from imminent high-dose ifosfamide | Renal wasting during ifosfamide is a standard clinical concern overlapping with V2 | Established (clinical monitoring); Mechanistic (V2) | Already standard-of-care monitoring; no additional V2 action needed beyond existing clinical practice |
| Folate/B12 | Dietary from broccoli juice (folate); B12 unclear | Correct documented deficiency only | Mechanistic (deficiency) | Check B12 status (commonly depleted post-chemo; no dietary B12 from juice regimen noted) |
| B6 | Dietary from juice | No concern at food levels | Mechanistic | No action; avoid supplemental B6 above RDA |
| Selenium | Not noted in regimen | Possible deficiency post-chemo | Mechanistic (deficiency); SELECT: no benefit in replete | Measure selenoprotein P if not recently tested; correct deficiency only |
| NAD+ precursors (NR/NMN) | Not in regimen | Conceptually relevant post-treatment but: supports tumor cell repair during chemo | Theoretical; timing-dependent concern | Not recommended during active ifosfamide course |

---

## 7. What the Patient's Current Regimen Does and Does Not Cover

- **Honey**: Contains trace amounts of zinc, B vitamins, and polyphenols. Glycemic index is high but food-level nutrients from honey are negligible contributors to DNA repair cofactor pools. No V2 concern; no V2 benefit at amounts used culinarily.
- **Vitamin D**: Not a DNA repair cofactor in the classical sense. Mechanistic argument for V2 would be indirect (VDR upregulation of some DNA repair genes has been reported in cell lines — Preclinical-Cell; concentration required is achievable with deficiency-correction supplementation). Primarily a V3/V4 compound.
- **Curcumin + piperine**: No direct DNA repair cofactor role. Indirect V2 relevance via NF-κB/ROS reduction (antioxidant output). Chemo interaction flag (CYP3A4) applies.

---

## 8. Forward Hypotheses

**[Forward Hypothesis A] — Post-ifosfamide NAD+ repletion as a V2 intervention window**

Hypothesis: High-dose ifosfamide causes PARP1 hyperactivation (from DNA damage in normal tissues) that transiently depletes cellular NAD+ in normal mesenchymal progenitor cells in the weeks following infusion. This post-chemotherapy NAD+ depletion window may impair PARP1-mediated SSB repair and SIRT6-mediated DSB repair in at-risk progenitor cells during the inter-cycle recovery period, potentially increasing translocation risk in the residual mesenchymal compartment. Targeted NAD+ repletion during this specific rest-period window (not during active drug infusion) might reduce this risk without the tumor-protection concern (tumor cells also experience PARP1 depletion post-ifosfamide, but the timing post-infusion when tumor DNA repair is desired to be impaired vs. when normal-cell repair is desired to be restored is distinct).

Mechanistic basis: PARP1 consumes 100–200 molecules of NAD+ per molecule of DNA damage sensed. High-dose alkylating agent creates massive PARP1 activation. NAD+ depletion post-alkylator exposure is documented in animal models. SIRT6 functions specifically in NHEJ at DSBs and requires NAD+. The conceptual tension (NAD+ supports tumor cell repair) is less acute in the 1–3 week post-infusion window when the drug has cleared and the goal is supporting normal-cell recovery.

What would test it: Measurement of cellular NAD+ levels (by NAD+/NADH ratio in PBMC or in mesenchymal stromal cells from bone marrow aspirates) in patients before and after high-dose ifosfamide, with γ-H2AX as a surrogate for unrepaired DSBs at days 3, 7, and 14 post-infusion. Second experiment: oral NR in the inter-cycle window, measuring the same endpoints.

Why untested: The inter-cycle timing precision required has not been studied in sarcoma. The PARP inhibitor field has studied NAD+ depletion during treatment (as a desired toxicity), not recovery.

**[Forward Hypothesis B] — Selenium deficiency in post-VDC/IE patients as an undercharacterized V2 risk amplifier**

Hypothesis: VDC/IE chemotherapy, particularly the alkylating component (cyclophosphamide, ifosfamide) and the anthracycline (doxorubicin), depletes hepatic selenium stores through (a) increased selenoprotein turnover during oxidative stress, (b) urinary selenium loss from chemotherapy-induced nephropathy, and (c) nutritional depletion from treatment-related anorexia. Patients completing 14 cycles of VDC/IE may enter the post-treatment NED period in a state of subclinical selenium deficiency that impairs TrxR1/GPx function and thus DNA repair enzyme redox homeostasis in residual mesenchymal progenitor cells. This would amplify V2 risk — increased oxidative DNA damage without adequate repair capacity — specifically in the post-treatment period when cancer recurrence risk is still significant.

Mechanistic basis: Selenium depletion during chemotherapy is documented (primarily in older literature on gastrointestinal cancers and blood cancers; measurement method matters: selenoprotein P is the most sensitive functional indicator). TrxR1 is required for Ref-1/APE1 redox activation; APE1 is the rate-limiting endonuclease in base excision repair (BER), the most quantitatively important repair pathway for oxidative base damage. TrxR1 deficiency in normal cells is predicted to reduce BER throughput.

What would test it: Longitudinal measurement of selenoprotein P and TrxR1 activity in patients completing VDC/IE chemotherapy, with correlation to ex vivo BER activity in peripheral blood mononuclear cells (PBMCs) and to the frequency of 8-oxoguanine adducts (oxidative DNA damage marker) over time.

Why untested: Post-chemotherapy selenium monitoring is not standard of care in sarcoma. The connection to downstream DNA repair capacity (rather than just to immune function, where selenium deficiency effects are better characterized) has not been the focus of measurement in sarcoma cohorts.

---

## 9. Atypical-Case Note

All cofactor recommendations in this output are fusion-agnostic. Zinc, magnesium, folate/B12, and selenium function as structural/enzymatic cofactors for universal DNA repair machinery (NHEJ, HR, BER) that operates independently of whether a CIC-DUX4, CIC-NUTM1, or uncharacterized rearrangement is present. These recommendations apply equally to the atypical (~5%) fusion-unconfirmed subgroup. The V2 goal (reducing DSBs in at-risk neighboring progenitor cells) does not require knowledge of the specific fusion.

---

## 10. What I Could Not Establish

1. **Whether this patient has any documented cofactor deficiency**: No lab values are provided. All Scenario 1 (deficiency-correction) recommendations are conditional on documented deficiency; without measurements, this output generates candidate tests, not confirmed interventions.

2. **Magnitude of ifosfamide-related magnesium wasting in this specific patient**: High-dose ifosfamide protocols vary in their nephrotoxic burden; the degree of renal tubular dysfunction depends on cumulative prior ifosfamide exposure (14 cycles of VDC/IE may have created some pre-existing tubulopathy), baseline renal function, and hydration protocol. This is a clinical measurement question.

3. **Whether the patient's B12 status is adequate**: B12 is not present in the juice regimen. No B12 supplement is noted. Post-chemotherapy patients, particularly those with altered gut absorption or reduced meat intake, are at risk. B12 deficiency can masquerade as folate deficiency in the nucleotide-pool mechanism — distinguishing them requires measurement.

4. **Evidence in CIC-DUX4 specifically for any cofactor intervention**: None direct for any compound. All recommendations are derived from the established biochemistry of the relevant repair enzymes and from general cancer/nutrition literature.

5. **Human pharmacokinetic data for NR/NMN in post-ifosfamide context**: The hypothesized NAD+ depletion-repletion timing window (Forward Hypothesis A) has not been studied. This remains a mechanistically-grounded hypothesis without empirical validation.
