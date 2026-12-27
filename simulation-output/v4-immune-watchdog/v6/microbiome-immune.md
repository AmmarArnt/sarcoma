# V4 Microbiome–Immune Specialist — Run 6 (night 15, 2026-12-27)

**Summary:** What the gut-microbiome → checkpoint-response literature does and does not say about a small round-cell sarcoma with no confirmed fusion. It covers the checkpoint cohorts, antibiotics, SCFA/butyrate, live biotherapeutics, FMT, and diet-pattern association. It excludes any statement about an individual's diet, supplements, regimen or timing (`SCOPE.md`). It supersedes the Era-A `../microbiome-immune.md`, which is not edited (see "Notes on the prior file").
**Confidence (axis matters at all in this phenotype): LOW (~0.15–0.20).** Every positive datum is from melanoma, NSCLC/RCC, or the checkpoint-responsive sarcoma histotypes UPS/DDLPS. Nothing exists in round-cell sarcoma. Even the donor-side effect depends on a checkpoint drug that has shown no activity in Ewing sarcoma. This is a judgement, not a computed figure.
**Every entry is fusion-agnostic** (host-level, no dependence on the CIC/DUX4 junction). The driver is a coin flip (D1 0.311 ≈ D4 0.306); that does not change any entry here, but it also means no entry can borrow a CIC-DUX4-specific rationale.
**mRNA-vaccine team NOT DISPATCHED this run.** Any link to its immune-priming or inflammatory-context output is **UNEXAMINED**, not absent, negative or infeasible.

---

## 1. Why the microbiome–checkpoint evidence does not transfer (read first)

The canonical cohorts (all verified live against PubMed on 2026-12-27; abstract-level, so `[VERIFY]` for anything beyond the abstract):

| Study | PMID | Population | What it showed |
|---|---|---|---|
| Routy 2018, *Science* | 29097494 | "Epithelial tumours" (NSCLC, RCC, urothelial per the paper) plus mouse FMT | Antibiotics associated with reduced ICI benefit; *A. muciniphila* abundance correlated with response; FMT from responders helped germ-free/antibiotic-treated mice |
| Gopalakrishnan 2018, *Science* | 29097493 | Melanoma on anti-PD-1, n=112 (gut n=43: 30 responders, 13 non-responders) | Higher alpha-diversity and Ruminococcaceae in responders |
| Matson 2018, *Science* | 29302014 | Metastatic melanoma, anti-PD-1 | Commensal composition associated with response |
| Baruch 2021, *Science* | 33303685 | Phase 1 FMT + anti-PD-1 re-induction, 10 anti-PD-1-refractory melanoma | 3 clinical responses (2 PR, 1 CR) |
| Davar 2021, *Science* | 33542131 | Phase 2 FMT + pembrolizumab, anti-PD-1-refractory melanoma | Clinical benefit in 6 of 15; single-arm |

**Why this is non-transfer, mechanistically rather than as a hedge.** A microbiome effect on checkpoint blockade is a *modulation of a pre-existing anti-tumour T-cell response*, and each link needs a component the index phenotype has not been shown to have:

1. **It needs a drug with a baseline effect to modulate.** In SARC028, 0 of 13 Ewing sarcoma patients responded to pembrolizumab (PMID 28988646; soft-tissue responses were concentrated in UPS 4/10 and liposarcoma 2/10). A microbiome can shift a response rate that exists; it cannot create one from a near-zero baseline. The responder/non-responder contrast that every cohort above is built on barely exists in this phenotype's closest-available proxy (Ewing).
2. **It needs tumour-reactive T cells primed against presented antigen.** The cohorts are melanoma/NSCLC/RCC, tumours with substantial neoantigen load and a T-cell-inflamed phenotype in the responders. Round-cell fusion-driven sarcomas are generally antigen-poor `[no direct citation; inferred from the SARC028 pattern; TMB of the index tumour is unmeasured; VERIFY]`.
3. **It needs MHC-I on the tumour.** SARC028 paired Ewing biopsies (PMID 40627445) found a poor-response neighbourhood with **high TGF-β response, low IFN response, low HLA class I**, and pembrolizumab did not change infiltrate quantity. The V3→V4 MHC-I bridge is a hypothesis under test (confidence 0.25), and V3 contains **no surface-protein claim**, only transcript/chromatin. Every microbiome entry whose value runs through checkpoint blockade therefore inherits an unshown antigen-presentation step.
4. **K1 is unresolved (12 consecutive nights).** Immune-infiltrate data on the *index* phenotype **do not exist** (not "not found"). Night 8's `L-W1-K1-bound` (cytotoxic lymphocytes in 7/7 Ewing tumours, one rung down) bounds K1; it does not resolve it. A microbiome → T-cell-priming story needs an immune contexture that has never been measured here.

**Directness:** P3 at best (solid tumour, named mechanism). The one sarcoma datum (§3 below) is P2 but in UPS/DDLPS, the *responsive* sarcomas, so it does not move this phenotype off P3 either. No P0 anchor exists (CASE-BASELINE §5a). The older "no microbiome–CPI study in sarcoma" statement is no longer strictly true (§3); it is still true for round-cell sarcoma.

---

## 2. Candidate entries

### E1. Peri-checkpoint antibiotic exposure — the strongest and most reproducible signal, and it is a NEGATIVE one
- **Tier:** Clinical-Trial (cohort and RCT post-hoc data; observational, confounded; the vocabulary has no pharmaco-epidemiology tier, so read this tag as "human clinical data, not a randomised test of antibiotics"). **Fusion-agnostic.** Directness P3.
- **Finding:** An updated meta-analysis (*Cancer Cell* 2026, PMID 42945960; 116 cohorts, 97,850 patients) reports worse OS (HR 1.49, 95% CI 1.34–1.65) and PFS (HR 1.44, 1.31–1.58) with antibiotic exposure `[VERIFY: abstract-level]`.
- **Confounding, stated plainly:** antibiotics mark infection, and infection marks sicker patients. An NSCLC-only meta-analysis (PMID 42269396; 41 studies, 54,250 patients) found OS HR 1.47 and PFS HR 1.32 overall, **no ORR difference (OR 0.95)**, and RCT post-hoc estimates that were **non-significant (OS HR 1.20, p=0.07; PFS HR 1.09, p=0.41)**. Its authors judge the observational signal "more compatible with confounding and exposure heterogeneity" than with a uniform pharmacological interaction, while not excluding a context-specific biological effect. GRADE was very low (observational) and low (RCT). `[VERIFY: abstract-level]`
- **Mechanism:** antibiotic-induced loss of taxa that support DC/T-cell priming (Routy: IL-12-dependent recruitment of CCR9+CXCR3+ CD4+ T cells in mice). Tier of the mechanism: Preclinical-Animal.
- **This cannot become an instruction about anyone's antibiotics.** Whether to give one is an infection-control and oncology/ID decision made with culture data, neutropenic status and organ function that this repository does not have.
- **Chemo-axis note (Preclinical-Animal, PMID 24264990, Viaud 2013):** in mice, cyclophosphamide's anti-tumour effect partly depended on translocated Gram-positive gut bacteria driving pTH17/memory TH1 responses, and antibiotics or germ-free status blunted it. This is a microbiome–*chemotherapy* interaction, so "microbiome matters" is not only a checkpoint story. Human translation to ifosfamide/cyclophosphamide regimens is **not established**.

### E2. Dietary fibre and ICI outcome (diet-pattern evidence)
- **Tier:** Dietary-Observational. **Fusion-agnostic.** Directness P3 (melanoma) / P2-but-wrong-histotype (UPS/DDLPS).
- **Spencer 2021, *Science*, PMID 34941392:** in 128 melanoma patients on ICB, higher dietary fibre was associated with better PFS, "most pronounced … in patients with sufficient fibre and no probiotic use." Mice on low-fibre diets or given probiotics responded worse to anti-PD-1, with fewer IFN-γ+ cytotoxic T cells in the tumour. The effect sits in the *association between fibre and PFS*, not in a controlled human intervention.
- **Fields 2026, *Cancer*, PMID 41832741 (PMC12989120; read in full text):** 153 patients with melanoma or sarcoma on ICB. **The sarcoma subset is n=25 (9 UPS, 16 DDLPS), neoadjuvant, stage mostly IIIB.** Fibre intake was associated with pathologic response in the pooled neoadjuvant melanoma+sarcoma cohort (n=52; univariable only) and with OS. The authors state the analyses were limited by cohort heterogeneity. This is the **only sarcoma-containing microbiome/diet-and-ICB dataset I found**, and it is in the checkpoint-responsive histotypes. It does not speak to round-cell disease. Peer-reviewed; sarcoma-only effect size not extracted → `[VERIFY]`.
- **Mechanism (Mechanistic):** fibre → fermentation → SCFA, barrier integrity, DC conditioning. See E3 for why the SCFA step is double-edged.
- Food sources (literature level only): the fibre-rich foods in these cohorts were whole plant foods; this is not a recommendation for any person.

### E3. SCFA / butyrate → Treg vs effector balance (a genuine tension, not a settled direction)
- **Tier:** Preclinical-Animal (mouse mechanisms) with small human observational support. **Fusion-agnostic.** Directness P3-P4.
- **Pro-tolerogenic arm:** butyrate and other SCFAs expand colonic Treg homeostasis (Smith 2013, *Science*, PMID 23828891, mouse). The human anti-CTLA-4 data (Coutzac 2020, *Nat Commun*, PMID 32358520) found **high blood butyrate and propionate associated with resistance to ipilimumab and with a higher Treg proportion**; in mice butyrate restrained anti-CTLA-4-induced CD80/CD86 on DCs, ICOS on T cells, and accumulation of tumour-specific and memory T cells.
- **Pro-effector arm:** pentanoate and butyrate enhanced CTL and CAR-T function ex vivo via mTOR activation and class-I HDAC inhibition, and improved adoptive-therapy efficacy in syngeneic melanoma and pancreatic mouse models (Luu 2021, *Nat Commun*, PMID 34210970).
- **Reading:** same molecule, opposite sign depending on compartment (gut versus systemic), cell type being acted on (DC priming versus CTL effector), and the checkpoint (anti-CTLA-4 versus anti-PD-1/adoptive). Mixed-sign data should not be summarised as "fibre and SCFA help immunity."
- **Concentration mismatch (golden rule 6):** I did not find a sourced systemic butyrate level in this session. The portal/peripheral figures in the Era-A file are unsourced → `[VERIFY]`; do not carry them. Colonic exposure is not tumour exposure. Whether SCFA reach a lung nodule or soft-tissue lesion at an HDAC-inhibitory level is **unestablished**.
- **Link to the V3 HDACi/MHC-I bridge:** dietary butyrate as a tumour-side MHC-I primer rests on the same systemic-exposure gap; treat as Theoretical, not as support for the bridge.

### E4. Probiotics / live biotherapeutic products — a documented harm, not a theoretical one
- **Tier:** Preclinical-Animal + case-level clinical harm. **Fusion-agnostic.** Directness P3-P4.
- **Anti-benefit signal:** in Spencer (PMID 34941392) commercial probiotic use was associated with worse ICB outcome in melanoma, and probiotic-fed mice responded worse. Observational in humans; commercial-product heterogeneity and confounding by indication are unaddressed.
- **Mechanistic (Mechanistic):** broad non-resident strains may displace or fail to engraft against resident SCFA/IFN-supportive taxa. This is an inference from the same cohort, not shown directly here.
- **Documented harm in immunocompromised hosts (verified live):** Lactobacillus bacteraemia is infrequent but carries higher mortality, with risk factors including immune suppression, ICU stay and central venous catheters, and is more common in probiotic users (review, PMID 37110319). Recurrent *L. rhamnosus* bacteraemia in an immunocompromised probiotic user (case report, PMID 38550408); *S. cerevisiae* fungaemia after *S. boulardii* (case report, PMID 41476631); *B. clausii* bacteraemia (PMIDs 38721227, 42921365, mostly paediatric). In **mice undergoing chemotherapy**, *L. rhamnosus* GG or *B. longum* worsened gut-derived *P. aeruginosa* sepsis, with barrier-protein loss and bacterial translocation (PMID 38397855, Preclinical-Animal).
- **What I could not establish:** a rate of probiotic bacteraemia specifically in neutropenic **sarcoma** patients (none found). The harm is documented in the immunocompromised and central-line population generally, and that population includes patients on ifosfamide/etoposide-class regimens. State as a class risk, not a number.
- **The one documented benefit is toxicity, not tumour response:** probiotic/prebiotic use for chemotherapy-induced GI toxicity has systematic reviews (e.g., PMIDs 42185245, 37908158; abstracts not read in detail → `[VERIFY]`). This is the clearest case of the §4 point: a benefit on *treatment toxicity* does not imply a benefit on anti-tumour immunity.
- **Chemo screening:** probiotics — CYP3A4: none found in sources checked (PubMed abstracts only; DrugBank/label not checked this session) | P-gp: same | ROS-axis: n/a | Other: **live-organism infection risk in a neutropenic or catheterised host** (PMIDs 37110319, 38397855).

### E5. FMT — registered trials only, clinical/experimental track
- **Tier:** Clinical-Trial (melanoma/NSCLC/RCC). **Fusion-agnostic. Not naturally achievable; for awareness only.** F-band not formally scored; F4 for any sarcoma patient pending a sarcoma-eligible protocol.
- Registry status verified on ClinicalTrials.gov API v2, accessed 2026-12-27:
  - NCT03341143 (melanoma, phase 2, Davar): COMPLETED, record updated 2026-10-27.
  - NCT03353402 (melanoma, phase 1, Baruch): UNKNOWN status, last update 2019-04-03.
  - NCT05286294 (MITRIC, melanoma/HNSCC and others, phase 2): ACTIVE_NOT_RECRUITING.
  - NCT04758507 (RCC, TACITO): COMPLETED. NCT04951583 (NSCLC/melanoma, FMT-LUMINate): UNKNOWN status.
  - NCT04735289 (observational, diet/metabolome/microbiota in bone sarcoma incl. Ewing): UNKNOWN status. This is observational, not an intervention.
- **Results, with the setting:** Baruch 3/10 responders (PMID 33303685); Davar 6/15 clinical benefit (PMID 33542131); **MITRIC: 0 objective responses in 12 refractory patients, immune-related toxicity in 6/12, median PFS 1.5 months** (PMID 42476727); **TACITO** (randomised, placebo-controlled, mRCC): primary endpoint (12-month PFS 70% vs 41%) **not met, P=0.053**; median PFS 24.0 vs 9.0 months (HR 0.50, P=0.035) was secondary (PMID 41606119). **FMT-LUMINate** (PMID 41606121): ORR 80% NSCLC and 75% melanoma, **but single-arm, first-line, with ICI backbone**; 65% grade ≥3 AEs in the melanoma dual-ICI arm. With no control arm and a drug already active in first-line, this does not isolate an FMT effect. Responders were defined by loss of specific baseline species, not donor engraftment. All abstract-level → `[VERIFY]`.
- **Sarcoma:** my ClinicalTrials.gov search for FMT/microbiome + sarcoma (and FMT + checkpoint + sarcoma/solid tumour) returned **no FMT-plus-ICI trial listing sarcoma**. The basket NCT04264975 ("solid carcinoma") was not checked for sarcoma eligibility. Search was limited to registry text matching; ex-US registries (EU CTIS, ChiCTR) **not searched**.
- **Chemo screening:** FMT — CYP3A4/P-gp: not screened (no relevant mechanism identified) | Other: procedure and donor-material infection risk in an immunosuppressed host; MITRIC's 6/12 immune-related toxicity. Whether FMT is safe during neutropenia is **not established in any source I read**.

### E6. Fermented foods and prebiotic fibre types (microbiome-diversity evidence)
- **Tier:** Clinical-Trial (healthy adults; the only human randomised dietary-microbiome study in this file). **Fusion-agnostic.** Directness P4 (no cancer patients).
- **Wastyk 2021, *Cell*, PMID 34256014:** 17-week randomised study, n=18 per arm. The **high-fermented-food** arm steadily increased microbiota diversity and decreased inflammatory markers; the **high-fibre** arm did *not* increase community diversity (it increased glycan-degrading CAZymes) and showed three distinct immunological trajectories tied to baseline diversity. The primary outcome (cytokine response score) was unchanged.
- **Implication:** the fibre-associated ICB benefit (E2) and the diversity effect (E6) come from *different* dietary levers, so "increase diversity" and "increase fibre" are not the same intervention and neither has been tested for ICB benefit in a randomised design.
- Prebiotic classes in the literature (inulin/FOS, resistant starch, β-glucan, pectin) are **Mechanistic** here: I did not verify class-specific human ICB data this session. Food-source associations are literature description only.
- **Neutropenia food-safety caveat:** unpasteurised fermented foods carry infection risk in neutropenic hosts `[no direct citation; general neutropenic food-safety principle; VERIFY]`.
- **Chemo screening:** fibre and fermented foods at food intake — CYP3A4: none found in sources checked (PubMed abstracts only this session) | P-gp: same | ROS-axis: n/a | Other: neutropenic infection risk as above.

---

## 3. The inflammation-state lens (ADR-0006) — applied to named candidates

Three things get called "inflammation": **tumour-promoting inflammation**, **anti-tumour immune activation**, and **treatment toxicity**. Lowering any one of these is not the same as improving anti-tumour immunity, and most "anti-inflammatory diet" claims blur them.

- **Named candidate 1 — fermented-food diet (E6).** Wastyk reports *decreased inflammatory markers* in healthy adults. That is a reduction in systemic inflammatory tone, and it was measured in people without cancer. In the Ewing SARC028 biopsies the resistant neighbourhood was **IFN-response-low** (PMID 40627445). The inflammation this phenotype appears to *lack* is IFN-type anti-tumour activation. A food pattern that lowers circulating inflammatory markers may do nothing to that axis, and a pattern that dampened IFN signalling would be counter-productive. The two readouts are not the same measurement.
- **Named candidate 2 — probiotics for chemotherapy-induced GI toxicity (E4).** A benefit on diarrhoea/mucositis (treatment toxicity) is documented at the systematic-review level, while the only cohort data on probiotics and *tumour* outcome point the other way (Spencer). The same product shows opposite sign on two different "inflammation" targets.
- **Named candidate 3 — butyrate (E3).** Its anti-inflammatory/Treg-promoting action is the mechanism that, in the anti-CTLA-4 data, associates with *resistance*. "Anti-inflammatory" here is the adverse direction for anti-tumour priming.

---

## 4. Forward Hypotheses

**[Forward Hypothesis 1] Antibiotic–outcome association is infection confounding, not microbiome pharmacology — testable with a chemotherapy-only negative control.**
- *Hypothesis:* in sarcoma patients (any histotype) the adverse association between antibiotic exposure and ICI outcome is no larger than the same association in patients receiving cytotoxic chemotherapy alone, because antibiotics are a marker of infection and frailty.
- *Basis:* the NSCLC meta-analysis showed attenuation of the signal from observational to RCT post-hoc data and no ORR difference (PMID 42269396). If the effect were microbiome-mediated priming loss, it should be specific to ICI and absent in chemo-only controls. Viaud 2013 (PMID 24264990) predicts the opposite for cyclophosphamide, so a chemo-only arm is not a clean null; both outcomes are informative.
- *Design:* retrospective analysis of existing sarcoma ICI cohorts (e.g., the Fields cohort, PMID 41832741) plus a matched chemo-only sarcoma cohort, with an antibiotic-by-treatment-type interaction term and landmark analysis to limit immortal-time bias.
- *Falsifier:* an antibiotic × ICI interaction that is significant and absent in chemo-only controls supports microbiome pharmacology; equal effect sizes in both strongly favour confounding. Tier: Theoretical.

**[Forward Hypothesis 2] Gut-microbiome features correlate with the tumour-side IFN/HLA-I state that defines Ewing checkpoint resistance, rather than with response itself.**
- *Hypothesis:* in round-cell/Ewing-family sarcoma, stool alpha-diversity and SCFA-producer abundance predict the IFN-response/HLA-I score of a baseline biopsy, even though they do not predict objective response (because response is ≈0 in the whole group).
- *Basis:* SARC028 Ewing biopsies show IFN, HLA-I and infiltration correlate with each other (PMID 40627445). The "response" endpoint of the melanoma cohorts is uninformative here, but a continuous tumour-immune state *is* measurable. Mechanism: `[no direct citation; inferred from DC-conditioning mechanisms in Routy 2018]`.
- *Design:* prospective paired stool + biopsy at baseline in sarcoma ICI/neoadjuvant trials with a round-cell stratum; spatial transcriptomic IFN/HLA-I scoring as the endpoint.
- *Falsifier:* no association between stool features and the tumour IFN/HLA-I score (|ρ| near zero at adequate n) would remove the mediator and close the axis for this phenotype. Tier: Theoretical.

---

## 5. Atypical-case / driver notes
All entries are fusion-agnostic; none depends on a CIC::DUX4 junction. That is a strength under the D1/D4 tie, but it also means nothing here is rescued by a CIC-class mechanism. If D4 (a phenocopy such as BCOR-altered or EWSR1::non-ETS) is true, the Ewing SARC028 proxy applies most directly, and that proxy is the *least* favourable one for E1–E6.

## 6. What I could not establish
- Any microbiome–ICI datum in **round-cell** sarcoma. The only sarcoma-inclusive dataset (PMID 41832741) is UPS/DDLPS n=25, neoadjuvant, observational; its sarcoma-only fibre effect size was not extracted.
- Immune contexture of the index phenotype (K1: **does not exist**, not "not found"); whether the tumour presents antigen on MHC-I surface protein (no surface-protein claim anywhere in V3).
- Whether the **antibiotic** signal is causal, and whether it exists in sarcoma.
- A sourced systemic butyrate/SCFA level, and whether any level reaches tumour tissue.
- Probiotic bacteraemia incidence in neutropenic sarcoma patients; whether FMT is safe during neutropenia.
- Any sarcoma-eligible FMT-plus-ICI protocol (search limited to ClinicalTrials.gov text; ex-US registries and NCT04264975 eligibility not checked).
- Class-specific prebiotic data (inulin, resistant starch, β-glucan) for ICB outcome; I did not verify them this session.
- Chemotherapy-interaction screening beyond PubMed abstracts: DrugBank/labels were not queried. "None found" means "none found in the sources named", not "none exist".
- All results are abstract-level except PMC12989120 (Fields), which I read in full text → remaining claims `[VERIFY]`.
- **Dependency on mRNA-vaccine team output: UNEXAMINED.**

## 7. Notes on the prior file (`../microbiome-immune.md`, Era A; not edited)
1. **It contains a "Patient Context Integration" regimen assessment and a "Recommendation for this patient" section. Both fall outside `SCOPE.md`** (assessing an individual's concurrent regimen). They should not be carried into any v6 synthesis. The lead may wish to flag it for a retroactive scope review.
2. **Several of its PMIDs do not match this session's live lookup.** Routy is **29097494** (not 29209380); Davar is **33542131** (the file's "likely 33509981" is wrong); the probiotic finding is **Spencer, PMID 34941392, *Science* 2021** (not "33579778 — verify"), and it is not in Routy; the fermented-food trial is **Wastyk, *Cell* 2021, PMID 34256014** (not "2022, 35839772"). Its "Davar ~30% converted" is 6/15 clinical benefit.
3. Its claim "no microbiome–CPI study has been published in sarcoma" is superseded by PMID 41832741 (UPS/DDLPS only).
4. Its butyrate concentration figures (portal ~100–300 µM, peripheral <10 µM, 50–500× gap) and "19 inflammatory proteins" are not sourced in this session → `[VERIFY]`.

## 8. Verified live this session (2026-12-27)
PubMed E-utilities via `scripts/pubmed_fetch.py`: 29097494, 29097493, 29302014, 33303685, 33542131, 34941392, 34256014, 42945960, 42269396, 32358520, 34210970, 23828891, 24264990, 28988646, 40627445, 37110319, 38550408, 38397855, 41476631, 41606119, 41606121, 42476727, 41832741 (abstract; full text via Europe PMC PMC12989120). ClinicalTrials.gov API v2 statuses for the six NCTs above. **Grounding:** OpenMed `v4-microbiome` ran (exit 0): species and chemical entities recognised (see `microbiome-immune.grounding.tsv`); disease/gene/immune terms (PD-1, CTLA-4, FOXP3, Ewing sarcoma, ipilimumab, nivolumab, etoposide) **not** returned by this team's models, and "bacteremia" was mislabelled SPECIES. Grounding is not verification.
