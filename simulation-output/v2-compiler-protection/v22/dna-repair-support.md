# V2 DNA Repair Specialist — Night 22 (2027-01-01): can a transcriptional "DNA repair" signature be read as repair capacity?

**Summary:** A literature answer to the arrest-vs-direct-regulation confound (PMID 43253589 and two sibling cases), plus the functional-assay inventory for round-cell sarcoma, plus a BLUNT / PROTECT / UNTOUCHED call on every entry. Mechanism content is carried from `../n19/dna-repair-support.md` and `../v6/dna-repair-support.md` only where re-verified. **Deliberately excluded:** all computation on expression, CRISPR or drug-sensitivity data (the lead runs it); any statement about a named or implied person; dosing, start/stop/delay/sequence or timing; fusion-junction interventions; any regulatory or trial-status claim (none is load-bearing tonight, so none is asserted).

**Confidence (whole file): Medium** for the inventory and the mechanism coupling between cell-cycle state and repair-gene transcripts (abstract-level for most papers; keyword-level review of five full texts — see §7 item 7). **Low** for any statement about this tumour. No repair-capacity assay of any kind exists for the index phenotype, and none was found for the CIC-rearranged branch beyond two patient-derived lines.

> **Research simulation / hypothesis generation only. NOT medical advice.** `SCOPE.md` is normative. The unit of analysis is a disease phenotype, not a person. Ifosfamide has already been given in the index phenotype with a complete radiographic response of relapsed nodules; nothing here is an instruction about it. Published trial and animal doses appear only in prose, only as what a study administered. Where a finding touches a medication class, whether it applies to anyone's actual list is a question for the treating oncologist and hospital pharmacist, who hold the full list, organ function, cycle timing and the authority to act.

---

## 0. HAZARD HEADLINE — every BLUNT call, before anything else

Axis = effect on the **alkylator response** (ifosfamide / cyclophosphamide; other backbone agents noted). Tension restated: the phenotype has responded deeply to DNA-damaging chemotherapy twice, so anything that raises tumour repair or quenches ROS in the tumour is a candidate to blunt the mechanism that has worked. **None of the calls below has tumour-side alkylator data behind it, and none has human PK behind it.** They are mechanism-level hazard flags, ranked by how much direct evidence each carries. Low confidence is the honest state. Coverage is stated separately, and **`UNEXAMINED` is a coverage state, never an axis value.**

| # | Entry | Call | Tier | Conf. in the call | What is actually documented |
|---|---|---|---|---|---|
| **H1** | **NAD⁺ precursors (NAM / NMN / NR)** | **BLUNT** | Preclinical-Animal (non-sarcoma, non-alkylator) | **0.25** | In PDAC lines and in immunocompetent and immunodeficient mice, NMN and NAM conferred resistance to **oxaliplatin, 5-FU and gemcitabine**, with **less DNA damage and apoptosis** (PMID **41724424**). The opposite sign appears in one PDAC model: NR synergised with gemcitabine through SIRT3 (PMID **41349909**). No alkylator, no sarcoma, no precursor-supplementation design with an oxazaphosphorine. The nearest alkylator item is a **metabolite**, not a precursor (PMID 39795893, murine breast model, carried from n19). |
| **H2** | **HSP90 inhibition × cyclophosphamide, TP53-null context** | **BLUNT** (conditional) | Preclinical-Animal | **0.25** | In the only HSP90i × cyclophosphamide animal study found (n19 search, abstract re-read tonight) (autochthonous mouse T-lymphoma): synergy in the p53-R248Q/− genotype, but **overall survival 0.85-fold vs cyclophosphamide alone in p53-null mice** (PMID **28300840**; abstract re-read tonight). The same class is PROTECT in cross-linker models (entry E8). **TP53 status of the index phenotype is unknown**, so the sign is genotype-contingent. |
| **H3** | **Selenium (above repletion)** | **BLUNT** (hazard arm only) | Mechanistic + human prevention-trial harm signals | **0.20** | Mechanism: TXNRD1→RNR and GPX4 supply feeding the persister reservoir (carried, n19 §3). Documented human signals are **not about alkylator response**: SELECT null (PMID 19066370); **+91% high-grade prostate cancer at higher baseline status** (PMID 24563519); Cochrane RR 1.01 (0.93–1.10), 19,475 participants (PMID 29376219); ECOG 5597, 5-yr DFS 74.4% vs 79.6%, stopped for a trend favouring placebo (PMID 24002495; endpoint = second primaries in resected NSCLC). |
| **H4** | **Zinc (above repletion)** | **BLUNT** (hazard arm only) | Mechanistic | **0.20** | PARP1/p53 zinc-finger support is non-selective between tumour and normal cells (carried, n19 §3). The one chemo-sensitising zinc paper is **doxorubicin in p53-wild-type colorectal cells and xenografts** (PMID 26297485), the **opposite sign** and not an alkylator. |
| **H5** | **Folate / B12 / B6 (above repletion)** | **BLUNT** (hazard arm only) | Mechanistic / Theoretical | **0.20** | dNTP-pool buffering of the replication stress that cross-linkers exploit (carried, n19 §3). No tumour-side alkylator study. |
| **H6** | **Interpretive hazard — not an axis value** | — | — | — | Reading an arrest-driven *fall* in a repair-gene signature as *loss of capacity*, or a rise as gain, would license repair-enhancing or repair-removing inferences without a capacity measurement. See §1. |

**Not flagged BLUNT, on purpose:** Magnesium. The only tumour-side item is a 25-year-old review line, so its call stays coverage-only (E11).

**PROTECT calls in this file** (repair-*removing* or sensitising, so they point with the alkylators): E4 HDAC inhibition, E7 WEE1/ATR/CDK2, and E8 HSP90 (p53-contingent). **Every one is mechanism-level, with `UNEXAMINED` coverage for any oxazaphosphorine × round-cell combination.**

---

## 1. The confound — answered from the literature

**Conventions.** Searches are stated as claims about the search (ADR-0026). Sources searched: PubMed through `scripts/pubmed_fetch.py` (about 35 queries, 2027-01-01), full text for 5 papers, keyword-searched rather than read end to end (Europe PMC: PMC12436161, PMC13223543; NCBI `efetch db=pmc`: PMC4386669, PMC6318124, PMC13404124). **Not searched:** Embase, Web of Science, CTRP / PRISM / GDSC re-analysis (the lead's computation), bioRxiv beyond what PubMed surfaced, MSigDB gene-set membership tables, supplements of every paper. **Next unsearched source:** Embase and a gene-set-membership comparison (Hallmark DNA_REPAIR vs E2F_TARGETS vs G2M_CHECKPOINT), which is the computational half.

### 1.0 What PMID 43253589 says (abstract re-read live; full text not read)

*J Chemother* 2026. 143B osteosarcoma cells; **18 RNA-seq libraries from `GSE218036`**; PCI-24781 vs PXD101, each with doxorubicin; **one time point, 24 h**; 2,100 of 14,755 genes differ in interaction at FDR < 0.05; Hallmark DNA Repair interaction **−0.210 (−0.286 to −0.133)**; excluding E2F / G2M-shared genes **−0.171 (−0.245 to −0.097)**; after adjustment for E2F Targets **−0.253, robust interval −0.516 to +0.010**. The paper calls itself *exploratory*.

Three precisions, stated because the brief leans on them:
1. The abstract's wording is "**may therefore reflect** variation in proliferation or cell-cycle arrest at 24 h". That is a hedge, not an attribution. The brief's "the authors attribute" is stronger than the abstract. **[VERIFY]** against full text.
2. The abstract states **no arrest measurement** (no flow cytometry, EdU or geminin). Whether arrest was measured is unknown to me.
3. The *exclusion* analysis (−0.171) did not make the effect vanish, and the E2F-*adjusted* estimate is *larger in magnitude* (−0.253) with a wider interval. A wide interval crossing zero is **uncertainty**, not evidence of no direct effect. Both "pure arrest" and "pure direct regulation" survive the numbers. So what the abstract supports is *not separable in this design*, not *arrest*.

### 1.1 Q1 — Is there a validated **transcriptional** readout of repair **capacity**?

**Not found in PubMed (title/abstract queries pairing repair-gene expression, expression signatures, or mRNA-based HRD with host-cell-reactivation, comet, RAD51-foci or reporter measurements), Europe PMC full text for the papers below, or the abstracts returned by ~10 follow-up queries. Not searched: Embase, CTRP/PRISM re-analysis, supplements.** That is a statement about the search. I am not saying no such readout exists. What was found instead:

| Finding | Source | What it measured · n | Reading |
|---|---|---|---|
| NER-gene mRNA (ERCC1, XPA, XPB, XPC, XPD, XPF) vs **host-cell-reactivation** repair activity vs **cisplatin and melphalan** IC50 | PMID **9893669** (1998) | **8 human cancer lines**; mRNA correlated among genes, but **neither mRNA nor HCR repair activity correlated with cisplatin or melphalan IC50**, and HCR activity **did not correlate with the NER mRNA levels** | Closest alkylator-relevant discordance. Small, old, carcinoma/leukaemia lines. |
| Ku70/Ku80 mRNA and DNA-PK activity vs DSB repair capacity | PMID **10098733** (1999); PMID **18158193** (2008) | **11 normal human fibroblast strains** each; no correlation with DSB repair capacity or radiosensitivity | Normal cells, radiation endpoint. |
| NER efficiency vs mRNA/protein of NER factors in cisplatin-resistant ovarian lines | PMID **21385444** (2011) | matched sensitive/resistant pairs; "discordance in mRNA and protein levels"; NER protein unrelated to cisplatin sensitivity | Cell lines; a *protein*-level discordance as well. |
| Seven HRD classifiers incl. **mRNA-based** vs **RAD51-FFPE functional** vs WGS-based, early TNBC | PMID **42351273** (2026) | **235 patients**; "substantial concordance" overall, but mRNA- and image-based discordance "appeared associated with molecular subtype features" (abstract truncated at the conclusion) | Transcript HRD calls carry subtype/training-set structure. Abstract-level. |
| Functional HR (RAD51 foci after irradiation) vs BRCA1/2 mutation | PMID **38398132** (2024) | **53 breast + 38 ovarian lines**; 14/17 BRCA-mutant lines were HR-proficient; functional HR tracked **SBS3**, not mutation status | Shows functional readouts disagree with genotype; gene-expression leg only used to explain discrepancies. |
| Repair gene expression in **Ewing** vs clinicopathology | PMID **38707718** (2024) | qPCR of 15 NHEJ/HR genes in **35 patients**; only *XRCC4* associated with survival (p = 0.032) | Expression-only, no capacity measurement. |

**Why transcripts and capacity can separate (mechanism, not analogy).** Capacity depends on protein abundance, localisation, post-translational state, chromatin context and the lesion type. Localisation is a documented separate axis in Ewing (DDX3 sequesters RAD51 in the cytoplasm; PMID 38323009). Transcript level does not carry it.

**Verdict Q1:** the literature I could read treats expression as a *correlate* to be validated against a functional assay, and the small comparisons found (above) did not validate it. `Mechanistic`; confidence 0.65 that the *validated-transcriptional-capacity-readout* gap is real and not a search artefact (search-limited).

### 1.2 Q2 — The real instruments, and which have been run in a round-cell sarcoma

Assay named (ADR-0031), n reported as `n_lines` / replicates; `n_patients` where stated (ADR-0033). **"Round-cell" here is the paper's own label. No disease label was assigned by me (ADR-0032), and `TE441T` is not used anywhere in this file.**

| Instrument | Measures (and what it does not) | Cell-cycle handling | Run in CIC-rearranged? | Run in Ewing / other round-cell? |
|---|---|---|---|---|
| **Alkaline comet** | Strand-break burden at a time point; with a time course, repair kinetics | none built in | **Yes, once:** Kosibaty 2025 (PMID **40760094**, full text read) in **NCC_CDS1_X1_C1 and NCC_CDS2_C1** (2 patient-derived lines; n_patients not stated in the text I read, `[VERIFY]`), siPOLE 48 h, **≥17 cells/group from 7 images**, single time point. It measured **damage after POLE loss**, not repair capacity, and S/G2 accumulation coexisted in the same cells. | **Yes:** Stewart 2014 (PMID **25437539**, full text read): comet after 10 Gy, **30 min vs 11 h**, in ES-8 vs U2OS; PARPi comet in ES-1, ES-6, ES-8, U2OS, plus MSCs. **Ewing lines: 3** |
| **γH2AX / 53BP1 foci** | DSB marker; residual foci at late time = unrepaired; also marks replication stress | none | **Western only** (γH2AX, pCHK1; ≥3 experiments) in the same 2 lines, not foci kinetics | **Yes:** γH2AX immunostaining in ES-1, ES-6, ES-8, EW-8 vs U2OS, SAOS (PMID 25437539); 53BP1 foci in Ewing vs IMR90 (PMID **29513652**) |
| **RAD51 foci** (ideally scored in **geminin-positive** cells) | Functional HR engagement | geminin gating is the field convention in carcinoma (PMIDs **20802015**, **37097615**, **34732853**) | **None found** | **Yes:** Gorthi 2018 (PMID 29513652, full text read): **no IR-induced RAD51 foci** in Ewing lines vs IMR90, although **basal** RAD51 foci were *higher* ("may reflect increased replication stress"). Six Ewing lines are named in Methods (TC32, CHLA10, CHLA258, EWS502, SKES1, RDES); **which were scored, and whether geminin-gated, I could not establish.** |
| **HR/MMEJ/NHEJ/SSA reporters** (DR-GFP, EJ2, SA-GFP, EJ5) | Repair *efficiency* of an induced I-SceI break at a chromosomal reporter | none built in | **None found** | **Yes, but mostly in U2OS (osteosarcoma) cells expressing EWSR1::FLI1**, plus transient reporters in **A673** with dox-inducible shRNA: PMID **41811428** (full text read, **n = 4** per panel); PMID **29513652**; PMID **42480518** |
| **Fluorescence multiplex host-cell reactivation (FM-HCR)** | Direct capacity, several pathways, single-cell | none | **None found** | **None found** in any sarcoma. Published in **56 healthy donors' lymphocytes** (PMID **41058006**), **100 lung-cancer patients' blood** (PMID **41646829**, preprint), cell-line panel (PMID **29122935**). |
| **Mutational-signature / scar deconvolution** (SigProfilerAssignment; COSMIC SBS v2, ID v3.3) | Historical scar of past repair failures, not current capacity | n/a | **None found.** Targeted NGS of **11** FFPE CIC-DUX4 tumours: low mutational burden, recurrent 8 gain / 1p loss (PMID **27664537**). Seligson's Tempus xT DNA cohort (n = 39; TMB median 0.8, none MSI, carried from n19 full text). Both are panels, too small for signatures. | **Yes, Ewing:** WGS from St. Jude Cloud, **EwS n = 30 vs non-EwS n = 142** (SBS3): EwS had **lower SBS3, no ID-6, fewer microhomology deletions** → authors call it HR-proficient and MMEJ-defective (PMID **42480518**, full text read). |

**The instruments disagree, which is informative.** In Ewing sarcoma the functional HR assays (absent IR-induced RAD51 foci; reduced DR-GFP; PMID 29513652, 41811428) point to an **HR-impaired, "BRCA-deficient-like"** state. The genomic-scar readout (low SBS3, no ID-6; PMID 42480518) is read by its own authors as **HR-proficient**, with the defect assigned to **MMEJ** (POLQ exon-25 skipping; reduced Polθ). These are two different questions: current capacity on an induced lesion vs historical scar. **No transcript readout was needed or used to see the discrepancy.**

**What has been run where that matters for the index phenotype.** The CIC-rearranged branch has **one** functional DDR study: **2 patient-derived lines**, comet plus γH2AX/pCHK1 western after POLE knockdown, **no repair-capacity assay of any kind**, no RAD51 foci, no reporter, no HCR, no signature analysis. The index phenotype has no assay at all. **No CRISPR number is used in this section.** Every DepMap CRISPR dependency cited anywhere in this project for a DNA-repair gene is an **Ewing-proxy P1 number** (the CIC branch has **n = 0** in the CRISPR matrix; ADR-0031).

### 1.3 Q3 — How much of a repair-gene signature is proliferation-attributable? Quantified anywhere?

**Not found as a number for a repair-specific gene set.** Searched: PubMed title/abstract queries pairing DNA-repair gene sets or signatures with proliferation, Ki-67, E2F, cell-cycle periodicity, confounding or adjustment (about 8 queries). **Not searched:** gene-set membership tables (the lead's computation), Embase. What exists instead is **adjacent quantification for generic signatures, and a qualitative pathway map for repair genes:**

| Statement | Source | Scope and limits |
|---|---|---|
| Meta-PCNA (the 1% of genes most correlated with PCNA in a normal-tissue compendium): **>50% of the breast-cancer transcriptome correlates with it**; a signature's outcome hazard ratio tracked meta-PCNA (**R² = 0.9**); **adjusting abrogated almost entirely the outcome association of published and random signatures**; **purging cell-cycle genes from a signature failed to remove the confounding** | Venet 2011, PMID **22028643** | Breast cancer *outcome*, not repair capacity; the R² is a property of the signature-vs-outcome relation. |
| 125 published signatures × neoadjuvant-chemo response, **1,419 patients / 17 studies**: **90.5% (38/42) of response-associated signatures in ER+/HER2− and 63.3% (38/60) in TNBC were proliferation-associated**; proliferation-independent predictors in TNBC *included DNA-damage sets* | PMID **27330058** | Breast neoadjuvant chemotherapy (not sarcoma; not alkylator-specific). Cuts both ways: **proliferation itself predicts response**, so a proliferation-confounded repair signature can predict response *for the wrong reason*, and DNA-damage sets are not uniformly proliferation-bound. |
| >850 periodic cell-cycle genes (HeLa); proliferative-tumour expression of replication/segregation genes reflects **"more cycling cells"** | Whitfield 2002, PMID **12058064** | HeLa, cDNA arrays. |
| **Repair pathways differ:** most **HR, Fanconi-anaemia and MMR genes peak in S phase**; long-patch BER is S-enriched; **NER, direct-repair and NHEJ genes show no cell-cycle-related expression** | PMID **25881042** (six synchronised transcriptome sets) | Qualitative, pathway-level; no variance fraction. |
| p53-mediated gene *down*regulation generally requires **p21 (CDKN1A)**, and the downregulated genes are **DREAM-bound cell-cycle genes**; senescent cells repress **mitotic and DNA-repair gene sets through p53/p16–RB–E2F–DREAM** | PMID **27280975**; PMID **37219418** | Mechanism for why *arrest lowers* repair transcripts. Endothelial senescence for 37219418; not a tumour or a sarcoma. |
| POLE mRNA vs MKI67: **r² = 0.83 across 14,221 samples; 0.54 within CIC::DUX4 sarcomas**; assay = Affymetrix U133A arrays (GSE60740 + GSE34620), ssGSEA on Reactome sets | Seligson 2025, PMID **40542203** (carried; full text read n19, not re-read tonight) | The only round-cell-relevant number. |

**The pathway map matters for this phenotype.** Interstrand cross-links, the lesion class that matters for oxazaphosphorines, are repaired through **Fanconi-anaemia / HR / NER** (FA-defective tumours are hypersensitive to cross-linkers *including a single cyclophosphamide dose in xenografts*, PMID **16243825**; FANCA as the HSP90-dependent ICL repair factor, PMIDs **17327415**, **27834954**). **The FA/HR arm is the S-phase-enriched arm** (PMID 25881042). So **the pathway most relevant to the alkylator is the one whose transcript is least interpretable without a cell-cycle adjustment.** `Mechanistic`; inference from three papers, not a measurement.

### 1.4 The direct and the arrest routes are not always distinct — the case that makes 43253589 hard

**PCI-24781 is one of the two HDAC inhibitors in `GSE218036`.** Its HR effects are documented at the *function* level, not only the transcript level:

- PMID **18042714** (PNAS 2007): PCI-24781 **reduced transcription of HR genes including RAD51**, RAD51 protein fell by 24 h in vitro and in vivo, subnuclear **repair foci after ionising radiation were completely inhibited**, and **I-SceI-induced homology-directed repair fell** in transfected CHO cells (a reporter assay).
- PMID **19417021** (*Clin Cancer Res* 2009): in **soft-tissue sarcoma lines and xenografts**, PCI-24781 caused **S-phase depletion and G2/M arrest** *and* **repressed RAD51 "through an E2F binding-site on the Rad51 proximal promoter"**. The agents used in the chemotherapy combinations are **not named in the abstract, `[VERIFY]`**.

**Reading.** The same cis-element (an E2F site) carries both the "arrest" route and a drug-specific "direct" route to RAD51 repression, so **no transcript-level adjustment for E2F targets can cleanly separate them**. "It is just proliferation" is **not supported** either: a documented drug-specific repression has a functional consequence. What *can* separate them is a **capacity assay scored in cycling (geminin-positive or EdU-positive) cells** against an **arrest-matched control**. That is FH-N22.1.

### 1.5 The three confounds are one structural problem

Three independent arrivals (the WEE1 rise travelling with p21, `K-54-D1`'s missing arrest signature, PMID 43253589) share a cause: **repair, replication and checkpoint genes are co-regulated by E2F/DREAM and move with cell-cycle state** (PMIDs 25881042, 27280975, 12058064), and **damage/arrest itself represses that programme via p53–p21–DREAM** (PMIDs 27280975, 37219418). The *direction of causation is reversible*: damage lowers the signature, not only the signature lowering capacity. I read only the WEE1 and `K-54-D1` cases as they are described in the brief; I did not re-open them.

**Baseline consequence (why this matters for the tension).** `CASE-BASELINE.md` §4 lists "proliferative fraction: high, cycling" and "repair-limited" as **two cell-state properties inferred from the same clinical response**. A repair-gene signature measured in a cycling tumour therefore carries **no independent evidence for either**: it is largely a re-statement of the first. POLE-high, HR-set-high or any "repair up" tissue result cannot, on its own, move the "repair-limited" read in either direction. This is the same conclusion Sim 49 reached empirically (`K-49-D1`, INDETERMINATE: median partial ρ +0.011 GDSC2 / +0.023 GDSC1, 33 agents, `n_both` 714; carried from the brief).

### 1.6 A second driver contingency the file should state plainly

Both candidate repair phenotypes in this family of tumours are **made by the fusion**:

| Fusion | Repair feature (assay, source) | Consequence for a fusion-negative phenotype |
|---|---|---|
| **EWSR1::FLI1** | BRCA1 blocked by R-loops; impaired HR (RAD51-foci, DR-GFP; PMID 29513652) · impaired **ATM** activation (PMID 41811428, ATR a "collateral dependency") · **MMEJ** defect via POLQ exon-25 skipping (PMID 42480518) · **SLFN11** transcribed by EWS-FLI1 (PMID **25779942**) | None of these can be *assumed* in a tumour with no EWSR1 fusion. The brief records **no EWSR1 fusion** reported. |
| **CIC::DUX4** | **POLE** is a direct target (ChIP-seq, reporter, siRNA in 2 patient lines; non-sarcoma lines unaffected; PMID 40760094) | Silent on ~0.36 of the posterior per the brief (see §9 on the arithmetic) |

So "Ewing-like chemo-sensitivity ⇒ Ewing-like repair defect" **does not import**. In the index phenotype the alkylator response is the only evidence of repair-limitation, and the route (fusion-made in Ewing; unknown here) is unestablished. **SLFN11 is also not exclusively EWS-FLI1-made:** IHC in 220 paediatric solid tumours found it in **69% of paediatric sarcomas sampled (90% of Ewing, 100% of DSRCT)** with **no association with favourable outcome** in the retrospective analysis (PMID **34413129**). The SLFN11-positive prediction (0.937) stays a prediction; no SLFN11 data exist for CIC-DUX4.

---

## 2. Entries — tier, mechanism, evidence in this tumour, axis call

"Evidence in this tumour" = the index phenotype. Where a CIC-rearranged or Ewing-proxy result exists it is named as such. Every entry states **BLUNT / PROTECT / UNTOUCHED or "not an intervention"**, and separately its **coverage** (`UNEXAMINED` = nobody assessed; `UNSUPPORTED` = assessed and not supported).

| # | Entry | Tier | Mechanism (molecular) | Evidence in this tumour specifically? | Axis call · coverage · contingency |
|---|---|---|---|---|---|
| **E1** | **A transcriptional "DNA repair" signature (Hallmark DNA Repair, Reactome sets via ssGSEA) read as repair capacity** | Mechanistic | E2F/DREAM periodic transcription of HR/FA/MMR/long-patch BER genes (25881042); p53–p21–DREAM repression in arrest (27280975, 37219418) | None direct. 43253589 is osteosarcoma (143B); Seligson's ssGSEA is CIC::DUX4 vs Ewing tissue | **Not an intervention; axis N/A.** **Interpretive hazard H6.** Coverage: capacity validation **UNEXAMINED** in any round-cell sarcoma (none found, §1.2). Readout use **UNSUPPORTED** as a standalone capacity claim (§1.1) |
| **E2** | **POLE mRNA "high" ⇒ repair-proficient ⇒ resistant** | Mechanistic | POLE is a CIC::DUX4 direct target (40760094) and tracks MKI67 (r² 0.83 / 0.54, 40542203); necessity ≠ rate-limiting capacity | CIC::DUX4 lines only (2 lines, comet + western). Fusion-negative: none | **Not an intervention.** **UNSUPPORTED** (`K-49-D1`: the claim and its reverse). "POLE mRNA, proliferation-adjusted, predicts alkylator response" is **UNEXAMINED**. **Driver-contingent: live on D1+D2 only, silent on D3–D5** |
| **E3** | **Fusion-made repair defects (Ewing) as an explanation for the index phenotype** | Preclinical-Cell/Animal (Ewing) | see §1.6 | Ewing-proxy only; no EWSR1 fusion reported | **Not an intervention.** **UNEXAMINED** for the index phenotype. **Driver-contingent** |
| **E4** | **HDAC inhibition (PCI-24781-type) × DNA-damaging agent** | Preclinical-Cell / Preclinical-Animal | Lowers RAD51/HR gene transcription, partly through an E2F element (18042714, 19417021) and lowers HR function (foci, I-SceI reporter) | STS lines + xenograft (19417021); **no round-cell or CIC data** | **PROTECT** (repair-removing; mechanism-level). Caveat: the same agent causes **S-phase depletion** (19417021), the compartment the alkylator kills; net effect on an alkylator is **UNEXAMINED**. Cross-lane flag to V3 (HDACi). Whether it is `PROTECT` or `BLUNT-capable` depends on which effect dominates |
| **E5** | **CCNE1–CDK2 inhibition × alkylator** | Preclinical-Animal | CCNE1 → replication stress → CDK2/WEE1 dependence (31329165; 35315355; 42972022); POLE dependency in CDK2-hyperactive cells (33152268) | CIC-rearranged lines and xenografts (all one-lab lineage per baseline §1 box) | **PROTECT** by construction (sensitising). Coverage: **UNEXAMINED** × oxazaphosphorine in sarcoma. **Fusion-contingent as published**; cyclin-E1 IHC is high in 61.5% of FISH-"unclassified" tumours vs 4.5% Ewing (38703529, n = 40), so **CCNE1 does not separate CIC-confirmed from unclassified** |
| **E6** | **ATM/ATR axis in FET-rearranged tumours** | Preclinical-Animal (PDX) | EWSR1::FLI1 recruitment to DSBs impairs ATM; ATR a collateral dependency (41811428) | Ewing/FET PDX; **no CIC or fusion-negative data** | **PROTECT** (mechanism-level, sensitiser class). Coverage: **UNEXAMINED** in the index phenotype; abstract describes no alkylator combination. **Fusion-contingent** |
| **E7** | **WEE1 / ATR / CHK1 / PKMYT1 inhibition × alkylator** | Preclinical-Animal | Checkpoint abrogation in CCNE1-high, replication-stressed cells (carried, n19 §1d) | WEE1 alone in patient-derived CIC-DUX4 models (35315355); no combination | **PROTECT** (carried; already the catalog's best-evidenced combination, Sims 2+3). Every CRISPR leg is an **Ewing-proxy P1** number |
| **E8** | **HSP90 inhibition × cross-linker / alkylator** | Preclinical-Animal | FANCA/BRCA1/RAD51/CHK1 client depletion; FancA over-expression rescues (17327415; 27834954) | None in CIC; Ewing HSP90 data exist without alkylators (n19 §2) | **PROTECT** in cross-linker models; **BLUNT in TP53-null context (H2)**. Coverage: **UNEXAMINED** × oxazaphosphorine in any sarcoma. **p53-contingent** and TP53 status unknown |
| **E9** | **Zinc** (deficiency / repleted / high) | Mechanistic | Ku70/80, PARP1 and p53 zinc-finger function | None | **BLUNT (hazard arm, H4)** for repleted/high; **deficiency-correction: UNEXAMINED** (clear for normal-tissue repair, no tumour-side alkylator study). Coverage **UNEXAMINED ×3** |
| **E10** | **Folate / B12 / B6** (×3) | Mechanistic / Theoretical | Nucleotide pools; uracil misincorporation when deficient | None | **BLUNT (hazard arm, H5)** for repleted/high; coverage **UNEXAMINED ×3** |
| **E11** | **Magnesium** (×3) | Mechanistic | Polymerase/repair cofactor; platinum and ifosfamide-associated wasting are normal-tissue | None | **No call made on the tumour side** — coverage **UNEXAMINED ×3**. Not written as `UNTOUCHED` |
| **E12** | **Selenium** (×3) | Mechanistic + human trial harm | TXNRD1/GPX4 supply; narrow window | None | **BLUNT (hazard arm, H3)**; coverage **UNEXAMINED** for tumour alkylator response |
| **E13** | **NAD⁺ precursors** (×3; HELD) | Preclinical-Animal, mixed sign | PARP/sirtuin substrate; NAD⁺ restriction is chemosensitising in myeloma cells (39661983, carried) | None in any sarcoma | **BLUNT (H1)**; opposed by 41349909. Coverage: no precursor × oxazaphosphorine study |

**Readiness to rank.** E4–E8 state a side (PROTECT) with low transfer confidence and are rankable as forward-lane / sensitiser entries. E9–E13 state a side only as a hazard arm at ≤ 0.25 and are **not rankable as benefits**. E1–E3 are instrument entries: they cannot enter a benefit ranking and should not be read as capacity evidence. Evidence tiers here annotate the confirmatory lane only; they do not prune §5.

---

## 3. Chemotherapy-interaction screen (`sarcoma-chemo-interactions`)

Format per the skill. **Sources checked tonight:** PubMed (two queries on 2027-01-01: {Zn, Se, Mg, folate, nicotinamide} × {cyclophosphamide, ifosfamide} × PK/CYP/interaction, returning 2 records, of which one is the metabolite paper 39795893; and {Zn, Se, B12, folate, Mg} × {etoposide, vincristine, doxorubicin} × interaction/PK, returning only nanocarrier papers). **Not checked:** DrugBank, FDA/EMA labels, NCCN. Anything stronger than "none found in PubMed" is not claimed.

- **Zinc, magnesium, folate/B12/B6, selenium** — CYP3A4: none found in PubMed (2 queries) · P-gp: none found · ROS-axis: selenium's GPX4/persister arm is the documented-mechanism flag; zinc / folate none found in the queries above · Other: class 9 (uptake-transporter inhibition, chelation) **not screened, no source consulted: `UNEXAMINED`, not "none"**; oral etoposide *is* used in relapsed Ewing sarcoma (PMID **39713774**, retrospective, **n = 33**, all with prior intravenous etoposide) so "IV-only, therefore irrelevant" is not asserted · Citation: none applicable.
- **NAD⁺ precursors** — CYP3A4/P-gp: not screened · ROS-axis: precursors lowered oxidative stress and DNA damage in PDAC cells (41724424) · Other: the opposite sign in 41349909 · Citation: 41724424, 41349909.
- **HDAC inhibitors, HSP90 inhibitors** — CYP3A4/P-gp: **not screened** (carried n19 decision) · Citation: 18042714, 19417021, 28300840.
- **Class-9 anchor, carried from the skill:** green tea extract lowered oral pazopanib exposure in **15 healthy participants**, AUC₀₋t GMR 0.53 (90% CI 0.41–0.68), Cmax 0.44 (PMID **43009441**, re-read live). Oral TKI, healthy volunteers, not a backbone agent. **Confidence 0.85 the class is real, 0.20 that it transfers to the intravenous backbone** (skill's declared bound).

---

## 4. Atypical-case note (golden rule 9, checked not assumed)

| Entry | Fusion-agnostic? | Basis |
|---|---|---|
| E1 (signature read-out problem) | **Yes** — a property of cycling cells and the E2F/DREAM programme | 25881042, 22028643 |
| E2 (POLE) | **No — CIC::DUX4-contingent** (D1/D2 ≈ 0.36 per brief); a proliferation read-out otherwise | 40760094: non-sarcoma lines unaffected |
| E3 (FET-made repair defects) | **No — EWSR1-fusion-contingent** | §1.6 |
| E4 (HDACi × repair) | **Yes as mechanism**; tested in STS, not in round-cell | 19417021 |
| E5 | **Fusion-contingent as published** (CIC::DUX4/NUTM1 models) | 31329165, 42972022 |
| E6 | **FET-fusion-contingent** | 41811428 |
| E7 | Partly — CCNE1-high replication stress is a general vulnerability (carried) | n19 §1d |
| E8 | **Yes**, p53-contingent | 27834954, 28300840 |
| E9–E13 | **Yes** as mechanism; tumour-side direction unmeasured | — |

---

## 5. Forward Hypotheses (hypothesis space only; none is a recommendation; falsifier first)

**[Forward Hypothesis] FH-N22.1 — Arrest-matched null for the repair-signature shift.**
**Falsifier (stated first):** in a design where a **non-HDAC cytostatic arrest** is matched to the HDACi arm on **EdU/S-phase fraction** (same cell line, same 24 h), the arrest-only control reproduces **< 50%** of the Hallmark DNA Repair shift (the 50% is an arbitrary threshold and must be **declared in the script before the run**, ADR-0030) **and** geminin-gated RAD51 foci or DR-GFP efficiency falls with the HDACi in the same direction. Then the transcript shift is not arrest alone. Conversely, if arrest-only reproduces ≥ 50% and capacity is unchanged, the signature is a proliferation read-out in that system.
**Hypothesis:** the −0.210 interaction contrast in PMID 43253589 is mostly reproducible by arrest-matching, while the drug-specific functional HR loss documented for PCI-24781 (18042714) shows up in a capacity assay that the transcript cannot distinguish.
**Basis:** shared E2F element (19417021); p21–DREAM repression in arrest (27280975, 37219418); PCI-24781 function-level effects (18042714).
**Design:** 143B plus at least two round-cell lines, **reported separately by line** (ADR-0029/0033); readouts = EdU fraction, RAD51 foci in **geminin-positive** cells, DR-GFP (where a reporter line is feasible), RNA-seq for the signature; the arrest-only arm is a CDK4/6 or CDK2 inhibitor chosen to match the S-phase fraction. **Why untested:** GSE218036 was designed as a drug-combination transcriptome at one time point, with no capacity assay and (per the abstract) no reported arrest measure.

**[Forward Hypothesis] FH-N22.2 — A periodicity-split signature retains a capacity signal only in the non-periodic arm.**
**Falsifier (stated first):** in a round-cell line panel, the **non-periodic** arm (NER, NHEJ, direct-repair genes per PMID 25881042) loses its association with **mafosfamide or 4-hydroperoxycyclophosphamide sensitivity** after adjustment for a meta-PCNA/E2F score (Venet-type), **or** the periodic arm (HR, FA, MMR, long-patch BER) retains it. Either outcome falsifies the split. **A prediction from Venet (22028643) is that both arms will correlate with meta-PCNA**, so survival of the non-periodic arm is a real test and not a foregone result.
**Mechanism/basis:** the FA/HR arm that handles cross-links is the S-phase-enriched arm (25881042; 16243825; 27834954); in-vitro-active oxazaphosphorine avoids the prodrug-activation confound.
**Design:** round-cell panel split by fusion status, with **n_lines and n_patients reported** and the CIC branch reported **separately** (3 lines, 2 patients in the DepMap set; that set also carries the unresolved `TE441T` label, which this file does not resolve); capacity anchored by geminin-gated RAD51 foci and FM-HCR where feasible. **Why untested:** FM-HCR has not been run in any sarcoma (§1.2) and repair-signature studies rarely report a periodicity split.

**[Forward Hypothesis] FH-N22.3 — After proliferation adjustment, a POLE residual is a fusion-activity read-out that separates D1/D2 from D4/D5 at the tissue-class level.**
**Falsifier (stated first):** after regressing POLE mRNA on MKI67 and a meta-PCNA score, the residual in **fusion-confirmed CIC::DUX4 tissue vs Ewing** is **not > 0** (interval includes zero) in a dataset **independent of GSE60740**. Seligson's comparison and Sim 49's tissue contrast share that accession, so tonight's result cannot confirm itself.
**Hypothesis:** if POLE is a direct fusion target (40760094), a positive residual reflects fusion activity, and a fusion-negative round-cell class lacking it would shift weight from D1/D2 toward D4/D5 **as cohort-level evidence about the class, not a test of any person.**
**Basis:** 40760094 (direct binding, context-specific in non-sarcoma lines); 40542203 (r² 0.54 within CIC::DUX4: a substantial fraction is *not* MKI67-explained).
**Caveat:** knockdown of the fusion also halts proliferation (noted in n19 §1a), and the fusion-negative comparator class is itself unconfirmed. **Why untested:** POLE has been studied as a target and as a mutation biomarker, not as a proliferation-adjusted residual.

---

## 6. Carried claims re-examined tonight

- **n19 FH-V2.1 "SLFN11 work has been TOP1/PARP/platinum (never alkylators)" — the n19 correction stands** (temozolomide appears with PARPi in PMID 25779942). PubMed returns no SLFN11 × ifosfamide/cyclophosphamide records (n19; not re-run tonight).
- **HSP90 × FANCA/cross-linker (n19 §2):** PMIDs 17327415, 27834954, 28300840, 16243825 re-read at abstract level; claims match. The p53-null OS ratio (0.85-fold) **is in the abstract**.
- **Selenium window (n19 §4):** PMIDs 29376219, 24563519, 24002495, 19066370 re-verified; 24002495's endpoint is **second primary tumours after resection**, not chemotherapy response, and must not be quoted as a chemo-interaction result.

---

## 7. What I Could Not Establish

1. **Any capacity measurement in the index phenotype or in fusion-negative round-cell sarcoma.** None found. In CIC-rearranged sarcoma: **one** functional DDR paper, 2 lines.
2. **Whether arrest was measured in 43253589**, and the authors' full-text wording. Abstract only. Its relation to `K-54-D1` and night 20's WEE1 finding is read **from the brief**, not from those artifacts.
3. **A numeric estimate of proliferation-attributable variance for a repair-specific gene set** — none found; the gene-set overlap (Hallmark DNA_REPAIR vs E2F_TARGETS vs G2M_CHECKPOINT) is the lead's computation and I ran none. I also did not check MSigDB membership.
4. **Which Ewing lines were scored for RAD51 foci and whether geminin-gated** (PMID 29513652), and per-panel `n_lines` for the reporter assays (n = 4 is replicates, as stated in the legend).
5. **Which chemotherapy PCI-24781 was combined with in PMID 19417021** — not in the abstract.
6. **Tissue independence:** Seligson's array RNA comparison uses GSE60740 (carried from n19); whether subsets overlap with Sim 49's is not stated in the main text.
7. **Full text keyword-reviewed (not read end to end) for** PMIDs 40760094, 29513652, 25437539, 42480518, 41811428 **only.** Everything else is abstract-level and stays `[VERIFY]` before promotion (ADR-0020).
8. **The DDRD / HR-transcriptome signature literature.** My queries for a 44-gene DNA-damage-response-deficiency assay and an HR-deficiency transcriptome signature returned **no matching records**; I did not pursue them and make no claim about them. They are the first unsearched items for Q1.
9. **n_patients for the two NCC lines** (CDS1, CDS2) — not stated in the text I read.
10. **Retracted item encountered, not cited:** a 2013 *Mol Cancer Ther* Ewing PARP-1 + radiation paper (PMID 23966622) is labelled **RETRACTED** in PubMed's title. Listed so no downstream agent cites it.
11. **No regulatory or trial status was verified or asserted** (nothing load-bearing); the n19 statuses for HSP90 inhibitors and NCT05252416 were not re-checked and should not be carried.

**Red-team pass (ADR-0017, one pass).** *Load-bearing assumption:* that **no capacity-validated transcriptional readout exists** is a search-limited absence (Embase, CTRP/PRISM unsearched; DDRD-type signature search returned nothing). If one exists, E1 changes. *Disconfirmation:* I looked as hard for evidence that expression *does* track capacity as for evidence that it does not. Found on the "does" side: a *transcript change with functional consequence* (18042714). On the "does not" side: 5 small discordance studies (8–11 lines or strains each) of old vintage. The evidence base for "does not" is **thin**, so the claim is weak, not strong. *Alternative outside V1–V4:* the phenotype's chemoresponse is *setting* (burden, lesion size, dose intensity), making every biomarker question secondary (n19 §11; baseline §4). *Flip test:* if capacity *were* transcriptionally readable, E1 flips, but E2/E3 stay driver-contingent. *Steer audit:* the brief framed the confound as probably arrest. I **tested** that, not confirmed it; the abstract supports "not separable", and §1.4 shows a documented drug-specific route through the same E2F element.

---

## 8. Identifier verification and defect count

All fetched live through `scripts/pubmed_fetch.py` (NCBI E-utilities) on 2027-01-01.

- **Carried from n19 / the brief: 27 distinct PMIDs requested → 27 resolved, 0 identifier defects** (25 in the first batch, plus 39661983 and 39795893, which I cite in H1 and E13).
- **New tonight: 31 distinct PMIDs → 31 resolved, 0 identifier defects.** **58 of 58 overall**, and every one has an abstract in the record. A 59th identifier, 23966622, also resolves and is **labelled RETRACTED**; it is listed in §7 and not cited as evidence.
- **Checked beyond "it resolves":** species, route and endpoint were checked at abstract level for every entry used in §0 and §2. The ones that matter: 28300840 is **mouse autochthonous T-lymphoma**, cyclophosphamide, p53-genotype-contingent; 41724424 is **PDAC lines and mice, oxaliplatin / 5-FU / gemcitabine** (not an alkylator); 24002495's endpoint is **second primary tumours**; 43009441 is **15 healthy volunteers, single-dose oral pazopanib**; 39713774 is **retrospective, n = 33**; 43253589's cells are **143B osteosarcoma**, not round-cell; 9893669's lines are **8 carcinoma/leukaemia lines**, not sarcoma.
- **Claim-level defects (all small):**
  1. **The brief's "authors attribute the difference to proliferation"** — the abstract says "*may therefore reflect*" (hedged; §1.0).
  2. **D1+D2 posterior arithmetic:** the brief and `CASE-BASELINE.md` §1(b) give **~0.36**, but the current Sim 13 table sums to **0.311 + 0.105 = 0.416** (and §5a already says "~0.42"). The two figures coexist in the baseline. I used the brief's **~0.36** where it is quoted and flag the discrepancy for the lead.
  3. **n19's three known claim-level imprecisions** (SLFN11 "never alkylators"; 41620417 background sentence; 39661983 title-vs-abstract) were **not re-opened** tonight and not reused.
  4. **`CASE-BASELINE.md` §1** still carries "n=39, pathway-expression evidence" in its own sentence, already withdrawn as written in the box beneath it; no new defect, recorded for completeness.
- **Summary: 0 / 58 identifier defects; 2 new claim-level items, both in the brief/baseline rather than the V2 carried set.** A LOW defect rate for V2 this night.
- Second-hand, not fetched, and not cited as verified: the Thomas et al. bioRxiv 2023 and Sturm 2016 items that n19 flagged `[VERIFY]`.

## 9. Grounding record (ADR-0024 / `openmed_ner.py`)

`entities-dna-repair.txt` (66 lines) and `grounding-dna-repair.tsv` are in this directory. **Three passes, all exit 0:** (1) `--team v2-dna-repair`, file as text; (2) same team, entities joined into one sentence; (3) `--team v2-lead` (adds the chemical and disease models). **Across the three passes, 59 of 66 entities were returned as an exact span** with a score. **Not returned as an exact span:** RAD51 foci, homologous recombination, microhomology-mediated end joining, nucleotide excision repair, interstrand crosslink, DNA repair, CIC-DUX4 sarcoma. **Known mislabels in the TSV:** `doxorubicin`, `ganetespib` and `tagtociclib` are tagged GENE/PROTEIN by the genome-detection model in pass 1–2 (doxorubicin is correctly CHEM in pass 3). `53BP1` fragments to "53" and "BP1". I do not infer scores for anything not returned. Grounding is not fact-checking and not tiering.

*Internal artifacts read:* `SCOPE.md` · `CASE-BASELINE.md` · `docs/06-agent-architecture.md` (DNA Repair role) · `simulation-output/findings-ranking.md` (the fourth-axis section) · `../n19/dna-repair-support.md`. *Not edited:* anything outside `v22/`; `findings-ranking.md`, `leads-register.md` and `sims/00-INDEX.md` are unchanged.
