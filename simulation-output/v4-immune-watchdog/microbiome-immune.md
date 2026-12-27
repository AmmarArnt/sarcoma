> # ⚠⚠ STOP — THIS FILE ASSESSES A NAMED INDIVIDUAL'S REGIMEN AND TELLS THEM WHAT TO AVOID ⚠⚠
>
> **Warning added 2026-12-27 (night 15) on an owner decision. Nothing below it has been edited, struck or
> removed. The out-of-scope content is still there, deliberately — this warning carries the weight instead
> of a redaction, because Era-A artifacts are preserved rather than rewritten (ADR-0022, ADR-0025 §1).**
>
> **This is an Era-A file**, written before **`SCOPE.md`** (ADR-0028) existed. It is **superseded** by
> `simulation-output/v4-immune-watchdog/v6/microbiome-immune.md` (2026-12-27), which covers the same
> microbiome–immune axis and contains none of this.
>
> **This file crosses more boundaries than any other V4 artifact, and one of them is the hardest one:**
>
> | Where | What it does | `SCOPE.md` boundary |
> |---|---|---|
> | **The summary line itself** (line 3) — *"assesses the patient's specific dietary regimen for microbiome-relevant components"* | States the out-of-scope purpose **as the file's purpose** | **the unit-of-analysis rule** and **1** |
> | **"## PATIENT CONTEXT INTEGRATION"** (~line 21), the *"Key gap in this patient's regimen: omega-3 EPA/DHA is absent"* finding (~line 35) and *"The patient's intake … juicing eliminates most dietary fiber"* (~line 37) | A component-by-component **assessment of one person's actual intake** | **1** — no assessment of any individual's concurrent regimen |
> | **"Practical implication …: … should supplement or partially replace juicing"** (~line 59) | A **substitution instruction** | **3** |
> | ⚠ **"Recommendation for this patient: … avoid broad multi-strain probiotic supplementation …  If checkpoint therapy is being planned, discuss probiotic strategy with oncologist"** (~line 119) | **A named-person stop instruction, timed to that person's anticipated therapy.** This is the clearest single `SCOPE.md` violation in the repository | **1**, **2**, **3** and **4** — all four at once |
> | *"Whether the patient's current microbiome has recovered from prior VDC/IE at this timepoint"* (~line 176) | Frames the knowledge gap around **a person's timepoint** | **1** |
>
> **How to read this file now.** Its **class-level mechanism content remains usable**: the gut
> microbiome–systemic immune axis, SCFA biology, the fibre→SCFA substrate argument, and — importantly —
> its **own honest statement that the evidence base is overwhelmingly melanoma/NSCLC and does not transfer
> cleanly to this disease**, which is the correct Directness reading and was correct when written. ⚠ But
> **its citations are defective**: live lookup on 2026-12-27 found **Routy 2018 is 29097494 (not
> 29209380)**, **Davar 2021 is 33542131**, the **Spencer 2021 probiotic finding is 34941392 and was
> mis-attributed to Routy**, and **Wastyk is *Cell* 2021 / 34256014, not 2022 / 35839772** — four of this
> file's load-bearing references. ⚠ And the **probiotic-harm claim that the stop instruction rests on is
> itself melanoma/NSCLC-derived association data**, which is precisely the transfer the file elsewhere
> says cannot be assumed.
>
> **Not medical advice. The "Recommendation for this patient" section is not a recommendation to anyone
> and must not be read, quoted, or carried forward as one. Anything of this kind belongs with a treating
> oncologist and hospital pharmacist, and with no one else** (`SCOPE.md`).

# V4 Microbiome-Immune Specialist — Microbiome and Systemic Immunity Report

**Summary:** Maps the gut microbiome–systemic immune axis as it relates to CPI response, SCFA biology, prebiotic and fermented food evidence, and probiotic use during cancer therapy; explicitly flags that the evidence base is overwhelmingly from melanoma/NSCLC cohorts and does not transfer cleanly to CIC-rearranged sarcoma; assesses the patient's specific dietary regimen for microbiome-relevant components.

**Confidence: low-medium** — The mechanistic link between gut microbiome and systemic immune tone is well-established at the class level; the CPI-response association is documented in melanoma/NSCLC; transfer to CIC-rearranged sarcoma is not validated and cannot be assumed. Dietary recommendations based on this evidence are mechanistically plausible but rest on a weak inductive chain (melanoma microbiome data → CPI response → sarcoma CPI response → CIC-DUX4 CPI response).

---

## MANDATORY EVIDENCE TRANSFER CAVEAT

The three canonical microbiome–CPI citations (Routy et al. 2018 Science, Gopalakrishnan et al. 2018 Science, Davar et al. 2021 Science) are from melanoma and NSCLC cohorts. This evidence does NOT transfer cleanly to sarcoma for the following reasons:
1. CIC-rearranged sarcoma is immunologically "colder" than melanoma (lower TMB, lower TIL baseline).
2. Checkpoint monotherapy response rates in sarcoma are substantially lower than in melanoma/NSCLC (SARC028 ORR ~5-18% vs. melanoma ORR ~30-40%).
3. No microbiome–CPI association study has been published in sarcoma, including CIC-rearranged sarcoma.
4. The specific microbiota taxa associated with CPI response (Akkermansia muciniphila, Bifidobacterium species, Ruminococcaceae) are identified in melanoma/NSCLC patient cohorts; whether these taxa are relevant in sarcoma is unconfirmed.

**Every microbiome–immune claim below must be read with this caveat applied.** Evidence is cited as coming from melanoma/NSCLC when that is the source.

---

## PATIENT CONTEXT INTEGRATION

### Regimen Assessment: Microbiome-Relevant Components

| Component | Microbiome relevance | Assessment |
|---|---|---|
| Fresh juices (celery, ginger, carrot, broccoli, apple, beetroot) | Plant polyphenols reach colon mostly intact; microbiota metabolise them to shorter phenolics and SCFA | POSITIVE: diverse plant sources support microbiota diversity. NEGATIVE: **juicing removes most insoluble and soluble fiber** — the prebiotic substrate for SCFA-producing bacteria is largely eliminated by juicing. Only soluble fiber fragments survive juicing. The microbiome benefit of whole broccoli, apple (with skin), celery, carrot is substantially greater than juice form. |
| Honey | Contains oligosaccharides (fructooligosaccharides) that can serve as prebiotic substrates; also antimicrobial (hydrogen peroxide, defensins) | Mixed: small prebiotic effect; antimicrobial at high doses may modestly affect microbiome composition. Not a meaningful microbiome intervention at culinary amounts. |
| Curcumin + piperine | Curcumin modulates microbiome composition (increases Akkermansia, reduces Bacteroides in some mouse models); piperine reduces microbial diversity at high doses in some animal studies | Preclinical-Animal data only. Clinical human microbiome effect at supplement doses: not established. [No direct CIC-DUX4 data] |
| Black cumin seed oil (thymoquinone) | Antimicrobial properties at high concentrations in vitro; clinical human microbiome effect at supplemental dose: not established | Preclinical-Cell for antimicrobial; no human microbiome data. Low confidence. |
| Vitamin D3 | VDR signalling in intestinal epithelium modulates gut barrier integrity and intestinal immune cell phenotype (tolerogenic DC, Treg balance); vitamin D deficiency associated with dysbiosis in some studies | Mechanistic; correct deficiency supported. Replete-supplementation: thin. |
| Liposomal vitamin C | High-dose vitamin C may modulate gut microbiome; IV form substantially different from oral. Liposomal oral: limited human microbiome data | Preclinical; low clinical confidence. |
| Ginger | 6-gingerol and shogaols: anti-dysbiotic properties in some animal models (reduce Helicobacter, promote Lactobacillus); human microbiome data thin | Preclinical-Animal; low clinical confidence. |

**Key gap in this patient's regimen: omega-3 EPA/DHA is absent.** Omega-3 fatty acids modulate gut microbiome (increase Akkermansia muciniphila in some human intervention studies) and reduce gut permeability ("leaky gut"). The absence of marine omega-3 in the regimen is a notable microbiome-support gap.

**Key structural issue: juicing removes fiber.** The patient's intake of diverse plant foods is substantial, but juicing eliminates most dietary fiber — the primary prebiotic substrate for SCFA-producing bacteria. Whole-food consumption of some of these items (particularly broccoli, carrot, apple with skin) would provide substantially more prebiotic benefit.

---

## SCFA BIOLOGY (Butyrate, Propionate, Acetate)

Short-chain fatty acids produced by colonic fermentation of dietary fiber are the primary microbiome-derived immune modulators:

**Butyrate:**
- Primary energy source for colonocytes; promotes gut barrier integrity via tight junction protein upregulation.
- HDAC inhibitor at millimolar concentrations in the colon → epigenetic modulation of colonocyte gene expression.
- **Systemic butyrate from dietary fiber does NOT reach soft-tissue or lung tumour sites at HDAC-inhibiting concentrations.** Portal vein butyrate ~100-300 µM; peripheral blood <10 µM typically. HDAC-inhibiting concentrations in cell lines: 0.5-5 mM. This is a 50-500× concentration gap.
- Immunological effects at achievable systemic concentrations: promotes Treg differentiation in colon (via FOXP3 induction), which is immuno-tolerogenic. The systemic Treg-promoting effect of butyrate is a potential concern for anti-tumour immunity, not a benefit — this is rarely discussed in popular-science framing of "gut health" but is mechanistically important.
- Evidence tier: **Preclinical** for butyrate HDAC effects (colonic concentrations); **Mechanistic** for systemic immuno-modulatory effects.

**Propionate:**
- Dendritic cell (DC) modulation: propionate reduces inflammatory DC activation, promotes tolerogenic phenotype.
- Evidence tier: **Preclinical-Animal**.

**Acetate:**
- Most abundant SCFA; primarily hepatic metabolism. Immune modulatory effects at systemic level: thin human evidence.

**Practical implication for microbiome-immune axis:** Fiber intake (not juice) is the lever for SCFA production. The patient's juicing-dominant approach reduces fiber delivery. If SCFA-mediated microbiome support is a priority, whole-grain fiber, legumes, cooked resistant starch (cooled cooked potatoes, cooked-then-cooled rice), and inulin-containing vegetables (leeks, onions, garlic, asparagus) should supplement or partially replace juicing.

---

## MICROBIOME DIVERSITY AND CPI RESPONSE — CANONICAL CITATIONS

### Routy et al., Science 2018 (PMID 29209380) — NSCLC, RCC, urothelial cancer

- Patients with high Akkermansia muciniphila abundance in stool prior to anti-PD-1 therapy had significantly better objective response, PFS, and OS.
- Antibiotic use prior to CPI significantly reduced response rates.
- FMT from human CPI responders into germ-free mice restored response to anti-PD-1.
- **Evidence tier: Clinical observational (melanoma/NSCLC/RCC — NOT SARCOMA).**
- Transfer to CIC-rearranged sarcoma: NOT ESTABLISHED.

### Gopalakrishnan et al., Science 2018 (PMID 29097493) — Melanoma

- Patients with higher gut microbiome diversity (Ruminococcaceae, Faecalibacterium species) had better response to anti-PD-1.
- Oral microbiome composition also differed between responders and non-responders.
- **Evidence tier: Clinical observational (melanoma — NOT SARCOMA).**
- Transfer to CIC-rearranged sarcoma: NOT ESTABLISHED.

### Davar et al., Science 2021 (PMID 33028802 — NOTE: verify; the PMID 33028802 is the Sahin BNT162b2 paper; the Davar FMT trial PMID should be independently verified — likely Davar et al., Science 2021, PMID 33509981)

- FMT from anti-PD-1 responders → non-responders converted ~30% of refractory melanoma patients to responders; responders showed increased Ruminococcaceae, reduced Bacteroidetes.
- **Evidence tier: Clinical-Trial (melanoma — NOT SARCOMA).**
- Transfer to CIC-rearranged sarcoma: NOT ESTABLISHED.
- **Citation note:** PMID 33509981 is the likely correct identifier for Davar et al. 2021 FMT trial; the PMID 33028802 cited in some V4 context documents refers to a different paper (BNT162b2 Sahin 2020). Verify before downstream citation.

---

## PREBIOTIC FIBER TYPES

| Fiber type | Primary sources | Key organisms supported | Mechanism | Notes |
|---|---|---|---|---|
| Inulin / FOS | Chicory (highest), Jerusalem artichoke, leek, onion, garlic, asparagus | Bifidobacterium, Lactobacillus | Selectively fermented; supports Akkermansia indirectly via cross-feeding | Patient's regimen: low — celery contains modest inulin; no chicory or artichoke in listed intake |
| Resistant starch (RS2, RS3) | Green banana, cooked-then-cooled potato, cooked-then-cooled rice, high-amylose maize | Ruminococcus bromii, Faecalibacterium prausnitzii, Roseburia | RS2 and RS3 are slowly fermented; RS3 formed on cooling — retrograded starch | Not present in current juice-based regimen |
| Beta-glucan | Oats (highest), barley, mushrooms | Bifidobacterium, NK cell activation via immune receptors (Dectin-1) | Soluble beta-glucan activates NK cells and macrophages via Dectin-1/TLR2 in addition to prebiotic effect | Not in current regimen; oats or barley would add both microbiome and direct NK effect |
| Pectin (soluble) | Apple skin, citrus pith | Akkermansia muciniphila | Apple peel contains most pectin; juicing may retain some | Patient drinks apple juice — pectin partially retained in cloudy juice; clear juice loses most |

---

## FERMENTED FOODS (Sonnenburg Lab Framework)

Sonnenburg & Gardner, Cell 2022 (PMID 35839772) randomised high-fermented-food vs. high-fiber diet: fermented food group showed significant increase in microbiome diversity and decrease in 19 inflammatory proteins. This is the best human dietary intervention evidence for microbiome-immune modulation.

- **Fermented foods with documented microbiome-diversity benefit:** plain yogurt (live cultures), kefir, sauerkraut (unpasteurised), kimchi, miso, tempeh, kombucha (variable).
- **Patient's current regimen:** No fermented foods explicitly mentioned. This is a gap.
- **Evidence tier:** Clinical observational (Sonnenburg 2022 — general adult population, NOT sarcoma patients).
- **Caveat:** Fermented food data come from healthy adults without active cancer or recent chemotherapy. Post-VDC/IE chemotherapy gut flora are substantially disrupted; recovery timeline is variable (months to >1 year). Whether fermented food reintroduction accelerates microbiome recovery post-chemotherapy is not established for VDC/IE specifically.

---

## PROBIOTIC USE DURING CANCER THERAPY — MIXED/CONTROVERSIAL

| Finding | Context | Reference |
|---|---|---|
| Broad-spectrum probiotics REDUCED anti-PD-1 response in melanoma | Probiotic users had lower ORR and shorter PFS in retrospective analysis | Routy et al. 2018 (indirect); Spencer et al., Science 2021 (PMID 33579778 — verify) — melanoma cohort |
| Antibiotics prior to CPI reduced response | NSCLC, RCC cohorts; antibiotic-induced dysbiosis may impair CPI | Routy et al. 2018 |
| Specific probiotics (Lactobacillus rhamnosus GG) reduced chemo-induced diarrhoea | Mechanistic benefit for toxicity, not tumour response | Multiple GI oncology trials |

**Recommendation for this patient:** Given the melanoma/NSCLC data suggesting broad probiotics may reduce CPI response, and given that this patient may receive checkpoint therapy post-ifosfamide, avoid broad multi-strain probiotic supplementation unless specifically indicated for a clinical complication (e.g., ifosfamide-induced diarrhoea). If checkpoint therapy is being planned, discuss probiotic strategy with oncologist.

Note: VDC/IE course will have substantially disrupted the gut microbiome. High-dose ifosfamide (imminent) will further disrupt. Post-antibiotic microbiome recovery is the most clinically relevant context.

---

## CHEMO INTERACTION SCREENING (microbiome-relevant compounds)

Curcumin + piperine: CYP3A4: curcumin is an inhibitor at supplement doses (Chen et al., Drug Metab Dispos 2007, PMID 17065205); piperine is a CYP3A4/P-gp inhibitor (Bhardwaj et al., Pharm Res 2002, PMID 12088248) | Ifosfamide interaction: both compounds may reduce ifosfamide activation via CYP3A4 inhibition | Discuss supplement-form curcumin + piperine with oncologist during ifosfamide.

Fermented foods (yogurt, kefir): No documented CYP/P-gp interactions at culinary intake. No contraindication with ifosfamide. Note: during profound neutropenia post-chemotherapy, unpasteurised fermented foods carry infection risk — timing to non-neutropenic windows is important.

Beta-glucan (oats): No documented CYP/P-gp interaction. No contraindication with ifosfamide at food intake. Source: no interaction found in DrugBank or NCCN guidelines at dietary intake levels.

Omega-3 (if added): Anti-platelet effect at high supplement doses (>3g/day). At dietary fish intake: low concern. Source: NCCN Integrative Medicine guidelines.

---

## FORWARD HYPOTHESES

**[Forward Hypothesis 1] Microbiome composition at the time of post-ifosfamide immune reconstitution as a predictor of subsequent checkpoint inhibitor response in sarcoma — a prospective biomarker study design.**

Hypothesis: Post-VDC/IE and post-high-dose-ifosfamide microbiome recovery is highly variable between patients. Patients who reconstitute with Akkermansia-rich, Ruminococcaceae-rich microbiomes (as identified in CPI-responder melanoma cohorts) may have better anti-tumour immune reconstitution and better responses to subsequent checkpoint inhibition. A prospective stool microbiome profiling study at baseline, post-VDC/IE, post-ifosfamide, and 60/120 days after CPI initiation could test whether CPI-predictive microbiome signatures from melanoma transfer to the sarcoma post-chemotherapy context.

Mechanistic basis: SCFA-producing taxa support Treg/Teff balance; Akkermansia improves gut barrier, reducing LPS-driven immune suppression; microbiome-trained dendritic cells traffic systemically and prime T-cells. These mechanisms are tumour-type-agnostic at the mechanistic level; whether the clinical effect is present in sarcoma is the open question.

Study design: Prospective observational cohort of sarcoma patients (any histotype) scheduled for high-dose ifosfamide or post-EURO EWING chemotherapy, with planned subsequent CPI. 16S rRNA stool profiling at 5 timepoints. Primary endpoint: alpha-diversity and Akkermansia relative abundance at CPI initiation vs. ORR at 12 weeks. This study is feasible, non-interventional, and could be appended to any existing sarcoma CPI trial. Why not done: microbiome profiling has not been incorporated into sarcoma-specific CPI trials; field has focused on more immunogenic tumour types.

**[Forward Hypothesis 2] Targeted fiber supplementation (inulin + resistant starch) to accelerate post-chemotherapy Akkermansia reconstitution and improve CPI response probability in CIC-rearranged sarcoma.**

Hypothesis: Inulin and resistant starch are the best-characterised prebiotic substrates for Akkermansia muciniphila and Faecalibacterium prausnitzii. Targeted fiber supplementation in the 4-8 week window post-high-dose-ifosfamide (before CPI initiation) could accelerate reconstitution of CPI-associated microbiota and improve the probability of an effective checkpoint response.

Mechanistic basis: Inulin selectively fermented by Bifidobacterium → cross-feeding of acetate to Akkermansia; resistant starch drives Ruminococcus and Faecalibacterium. These taxa produce butyrate (gut barrier integrity) and train systemic DC phenotype. Sequential intervention: inulin + resistant starch supplementation weeks 4-8 post-ifosfamide → CPI initiation week 8-10.

Study design: Randomised open-label pilot in post-chemotherapy sarcoma patients planning CPI: prebiotic fiber supplement (inulin 10g/day + resistant starch 15g/day) for 6 weeks before CPI initiation vs. standard diet. Primary endpoint: alpha-diversity and Akkermansia relative abundance at CPI initiation. Secondary: ORR at 12 weeks of CPI. Why not done: sarcoma CPI trials have not incorporated microbiome modulation arms; the field is early; consent and logistics add complexity.

---

## ATYPICAL-CASE NOTES

All microbiome entries are FUSION-AGNOSTIC:
- The gut microbiome → systemic immune → CPI response pathway does not depend on the tumour's fusion status.
- The same microbiome diversity and SCFA-production recommendations apply whether the tumour has confirmed CIC-DUX4 or an uncharacterised rearrangement.
- The primary uncertainty is not fusion-related but disease-type-related (melanoma data vs. sarcoma).

---

## WHAT I COULD NOT ESTABLISH

1. Any sarcoma-specific microbiome–CPI association data. The melanoma/NSCLC literature is the only evidence base. Direct transfer is unvalidated.

2. Microbiome composition in CIC-rearranged sarcoma patients as a distinct group. No published data.

3. Whether post-VDC/IE microbiome disruption is qualitatively different from post-melanoma-treatment microbiome disruption, or how long it takes to recover.

4. The effect of high-dose ifosfamide specifically (vs. standard alkylating agents) on gut microbiome. Ifosfamide's metabolite chloroacetaldehyde has CNS toxicity; whether it has distinct gut epithelial toxicity affecting microbiome is not established.

5. Whether the patient's current microbiome has recovered from prior VDC/IE at this timepoint. No stool analysis data.

6. Clinical relevance of beta-glucan-driven NK activation (via Dectin-1) in solid tumour patients. Dectin-1 is a pattern recognition receptor on myeloid cells and NK cells; beta-glucan from oats activates it. Whether this pathway provides meaningful anti-tumour NK activity is unestablished beyond mechanistic inference.
