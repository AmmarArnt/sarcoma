# V2 DNA Repair Specialist — DELTA, Night 19 (2026-12-30, run v6, solo lane)

**Summary:** Delta to `../v6/dna-repair-support.md` (night 16; carried by reference where it stands). Tonight: (1) the literature half of the POLE question — what Seligson 2025 (PMID 40542203) actually measured, whether POLE mRNA is a proliferation read-out, whether POLE *expression* predicts DNA-damaging-chemo response, and CCNE1/replication-stress literature; (2) HSP90 clients in the DDR; (3) cofactor entries re-run through the **phenotype lens** with live re-verification of every carried identifier; (4) selenium window; (5) NCT05252416; (6) NAD⁺ (HELD). Excludes: any statement about a named/implied person, dose/start/stop/timing, junction/fusion-dependent interventions, and **all computation on expression/CRISPR/drug-sensitivity data** (the lead runs Sim 49).

**Confidence (whole file): Medium for the Seligson read (full text read) and NCT05252416 (live API); low–medium for HSP90 transfer and cofactor calls (abstract-level, no round-cell data).**

> **Research simulation / hypothesis generation only. NOT medical advice.** `SCOPE.md` is normative. Unit of analysis = disease phenotype, not a person. Ifosfamide has **already been given** in the index phenotype with a complete radiographic response of relapsed nodules; nothing here is a start/stop/delay/sequence/timing statement. Trial doses appear only in prose as what a trial administered.

**Phenotype lens (applied to every entry).** The subtype under study is chemo-responsive, modelled DNA-damage-sensing-competent and REPAIR-LIMITED (predicted SLFN11-positive; never measured). For each entry: **BLUNT** = would reduce the tumour's alkylator (ifosfamide/cyclophosphamide) response · **PROTECT** = would preserve/enhance it · **UNTOUCHED** = examined and no effect expected/found · **UNEXAMINED** = axis never looked at · **UNSUPPORTED** = looked, not supported. Anything that *enhances repair in the tumour* is a **HAZARD** however good its mechanism. Driver unresolved: **D1 0.311 ≈ D4 0.306, overlapping 90% CIs** — not defaulting to CIC-DUX4 biology, not claiming "not CIC-DUX4".

---

## 1. POLE — the literature read (task 1a–1d)

### 1a. What Seligson et al. (PMID 40542203, *npj Precis Oncol* 2025) actually measured — **full text read** (PMC12181340 via Europe PMC `fullTextXML`, 2026-12-30)

| Question | Answer (source: **A** = abstract, **F** = full text) |
|---|---|
| **What is "POLE upregulation"?** | **mRNA only.** No POLE protein, no POLE mutation call (POLE-mutant GDSC lines were *excluded*), no copy number (F, Methods/Results). A is a 3-sentence abstract and says only "upregulation of POLE and DNA repair pathways". |
| **Comparator** | (i) **patient CDS vs Ewing sarcoma (EwS)** tumours, (ii) **CDS cell lines ± shRNA knockdown of CIC::DUX4**, (iii) intra-tumour overexpression in an independent CDS set; then screened against "14,167" SBRCT/other-sarcoma/other-cancer samples (F). Array data: **GSE60740 + GSE34620** (Affymetrix U133A, RMA, GAPDH-normalised, datasets merged) (F, Methods). **GSE60740 is the same accession as tonight's Sim-49 tissue contrast → Seligson's CDS-vs-EwS expression result is not an independent replication of night 18; whether the same sample subsets were used is not stated in the main text.** F also states: "In GSE60740, validation of CIC::DUX4 protein expression has not been published." |
| **Selection** | POLE was one of nine genes at the overlap of three screens run inside a **4,347-gene Hallmarks-of-Cancer list**, then a 5-gene signature (POLE, ETV1/4/5, DUSP4) (F). Prior selection from a cancer-hallmark list, not a transcriptome-wide test. |
| **Statistic** | Wilcoxon (signature validation, ssGSEA comparisons); Pearson r² for POLE–MKI67; FDR q<0.05 and |log2FC|>0.25 for differential expression (F). Per-group n for the RNA comparisons is **not in the main text** (supplement not read) — **the baseline's "n=39" attaches to the DNA cohort (Tempus xT, 39 patients of 28,636 sarcoma), not to the expression evidence.** `CASE-BASELINE.md` §1 phrases it "n=39, pathway-expression evidence"; that conflates two analyses. |
| **What "proficient DNA repair" rests on** | **Single-sample GSEA (Reactome DNA-repair gene sets) — five repair pathways, "consistently upregulated" in CDS vs EwS and CDS vs knockdown; homologous recombination "most consistently, highly expressed"** (F). Plus a *DNA* observation: TMB median 0.8 mut/Mb, none MSI, 41% (16/39) with any pathogenic secondary variant (lowest among 1,417 translocation sarcomas); only 3 genes recurrent, **incl. ARID1A** (F). **No HRD score, no LOH/genomic-scar measure, no functional DDR assay (RAD51 foci, comet, γH2AX), no chemotherapy-response data** (F). |
| **Chemo-resistance premise** | Stated in A and F as *background* ("associated with chemotherapy resistance" — citing Yoshimoto 2017, PMID 28404587 [not re-fetched]); **not tested here**. F's Discussion: "proficient DNA repair *may be necessary*…" — hypothesis language. |
| **POLE ↔ proliferation (F, quoted sparingly)** | POLE vs MKI67 **r² = 0.83 across 14,221 samples and r² = 0.54 within CDS**; authors: "it is possible that active POLE is necessary to sustain intense replication stress". |
| **POLE ↔ drug sensitivity (F)** | GDSC (downloaded 2019-08-22), 1,136 lines, upper vs lower POLE quartile: **high POLE ↔ *sensitivity* to drugs targeting p53 regulators, mitosis, DNA replication, cell cycle; top = venetoclax** (exploratory; named alkylators not discussed in main text; supplement not read). Direction is the *opposite* of "POLE-high → resistant". |
| **Evidence tier** | `Mechanistic` (transcript-level, retrospective, public data); Directness: P0 for CIC::DUX4 branch, **discounted ~D1+D2 (~0.42)** for the index phenotype. |

**Bottom line (1a):** Seligson measured POLE **mRNA**, ranked against EwS and knockdown comparators, in largely public array data, and inferred "proficient repair" from **pathway-expression scores** plus a quiet DNA landscape. It did **not** measure repair function, did **not** correlate with chemotherapy response, and the authors' own data tie POLE tightly to MKI67.

**Newly found, not in `CASE-BASELINE.md`: the functional POLE paper.** **Kosibaty, Luck, Okimoto, *Oncogene* 2025, PMID 40760094** (full text read, PMC12436161): CIC::DUX4 **binds intron 1 of POLE** (ChIP-seq, NCC_CDS1_X1_C1; canonical TGAATGAA + 22 TGAATGAG repeats); fusion drives a POLE reporter in HEK293T; **siCIC and an anti-DUX4 siRNA reduce POLE mRNA and protein in two patient-derived lines**; fusion over-expression raises mRNA but **not consistently protein**; in non-sarcoma lines (HEK293T, C2C12, NIH-3T3) the fusion did **not** change POLE (context-specific). **POLE knock-down → γH2AX/pCHK1 up, comet tail up, S/G2 accumulation, p21 senescence, loss of viability, no caspase-3/7 apoptosis** (`Preclinical-Cell`; xenograft arm reported in abstract). MCF7 (low CDK2) unaffected; A673 Ewing line affected, CHLA10 not. **It shows POLE is *necessary* for genome integrity in CIC::DUX4 lines — not that POLE level is *rate-limiting for repair capacity*, and not anything about alkylators.** Caveat the authors do not remove: fusion knock-down also halts proliferation, so a −4.99 log2 POLE drop on knock-down is predicted by *both* direct regulation and loss of cycling.

### 1b. Is POLE mRNA a proliferation / E2F / S-phase read-out? (verified; abstract-level except where stated)

| Claim | Source | Tier |
|---|---|---|
| E2F1 induction in quiescent cells activates S-phase genes (DNA pol α, TS, PCNA, RNR) and **cyclin E** — an autoregulatory loop | Cellular targets of E2F1, PMID **7623816** | Preclinical-Cell |
| E2F1/E2F3 up-regulate **DNA replication, repair and mitosis** gene sets (microarray, inducible lines) | PMID **11821956**; RPA2 and pol-α subunit: PMID **11313881** | Preclinical-Cell |
| E2F4/E2F1 bind promoters of **DNA-damage-checkpoint and repair** genes (ChIP–CpG-island array) — E2F "links DNA synthesis with its surveillance" | PMID **11799067** | Preclinical-Cell |
| **POLE2** (accessory Pol ε subunit) promoter: two E2F elements + Sp1 essential for serum response | PMID **11433027** | Preclinical-Cell |
| **POLE3** (mouse): E2F1/E2F4 and MYC bound in a phase-specific way; peak at S-phase entry | PMID **16403426** | Preclinical-Cell |
| POLE2 pan-cancer co-expression with E2F/EZH2/RB programmes; mRNA↑ "rarely translates" to protein↑ | PMID **42877237** | Mechanistic |
| **Direct E2F-promoter evidence for the *catalytic* subunit POLE itself** | **none found** (PubMed, 26-record pool; the POLE-catalytic-subunit transcription query returned noise) | — |
| E2F-linked "repair" programmes ≠ capacity: in endometrial cancer, high CCNA2/E2F1 correlates with HR/DDR/cell-cycle gene expression (R>0.8) **and with platinum insensitivity** (TCGA, retrospective) | PMIDs **42229042**, **36454788** | `Mechanistic` (retrospective TCGA expression) |

**Reading for the lead:** POLE mRNA is plausibly a *composite* — (i) S-phase/E2F-programme read-out (the repair gene sets in Reactome share these genes, so ssGSEA "repair up" in a high-S-phase tumour is partly circular), (ii) a **direct CIC::DUX4 target** (Kosibaty), (iii) a CCNE1–CDK2-induced **dependency** (see 1d). "POLE high" does **not** straightforwardly mean "repair-proficient". Phenotype lens: **UNEXAMINED** — nobody has asked whether POLE mRNA, adjusted for S-phase fraction, predicts alkylator response.

### 1c. Does POLE *expression* predict response/resistance to DNA-damaging chemotherapy? — **negative result**

| Searched | Found |
|---|---|
| PubMed, POLE/Pol ε × expression/knockdown × cisplatin/oxaliplatin/temozolomide/cyclophosphamide/ifosfamide/melphalan/MMC/"DNA damaging" (70 abstracts, `research_models rank` for reading order, 2026-12-30) | **No study in which POLE (catalytic-subunit) mRNA/protein level is tested as a predictor of alkylator or crosslinker response.** |
| Nearest: **POLE2** (accessory subunit) knock-down lowers cisplatin IC50 in bladder cancer cells and a proliferation-essential-gene signature predicts poorer chemo response (PMID **38370377**) | Direction: high accessory-subunit expression ↔ **resistance** (cell + TCGA signature; `Preclinical-Cell`/retrospective) — **opposite** to Seligson's GDSC read for POLE |
| Seligson GDSC: high POLE ↔ sensitivity (PMID 40542203, exploratory) | see 1a |
| **POLE exonuclease-domain *mutation* (kept separate):** ultramutated, immunotherapy-responsive; platinum-resistant in vitro in uterine lines (PMID **27894751**); review PMID **42386138** ("relative resistance to conventional chemotherapy… marked sensitivity to ICI"). **A mutation phenotype; nothing here transfers to expression.** | — |
| Pol ε *loss* sensitises to genotoxic stress (patient POLE1-variant fibroblasts, PMID **41891994**, IR/clonogenic) and POLE suppression kills CDK2-hyperactive basal-like breast cancer (PMID **33152268**) | dependency, not an expression-predictor |
| **Not searched:** CTRP/PRISM/GDSC re-analysis (lead's computation; I ran none), Ewing/CIC cohorts with POLE and response, EU/Japanese literature beyond PubMed. | — |

### 1d. Replication-stress framing — CCNE1 (+4.8152 in the same tissue contrast; Ewing-proxy rules do not apply: this is CIC-branch tissue data, computed by the lead)

| Statement | Source | Tier / note |
|---|---|---|
| CIC-DUX4 **directly** up-regulates ETV4 and **CCNE1**; tumours depend on CCNE–CDK2; "sensitive to inhibition of the CCNE-CDK2 complex" | Okimoto 2019, PMID **31329165** | Preclinical-Cell/Animal, P0-CIC |
| CIC-DUX4 sarcomas **depend on WEE1** to limit DNA damage and unscheduled mitotic entry; WEE1 inhibition → apoptosis in patient-derived models | PMID **35315355** (abstract also calls the subset "chemotherapy-insensitive") | Preclinical-Cell/Animal |
| **PMID 42972022 re-verified live:** *Commun Med* 2026 — patient-derived cell lines + xenografts from **CIC::DUX4 and CIC::NUTM1** tumours; **CDK2 inhibitor tagtociclib** suppresses MYC-regulated genes and tumour growth; **CDK2 + CDK9 co-inhibition synergistic**. It shows MYC-transcription dependence, **not** DNA-repair or chemo-response data. | PMID **42972022** | Preclinical-Animal; abstract-level |
| Cyclin E1 IHC: **CRS 4/5 (80%), "unclassified" EWSR1⁻/CIC⁻ 8/13 (61.5%), Ewing 1/22 (4.5%)** (n=40; FISH-based classes, so "unclassified" may hide cryptic CIC) | PMID **38703529** | `Mechanistic`; **CCNE1 does not separate fusion-confirmed CIC from the fusion-negative class — and the index phenotype is fusion-negative** |
| CCNE1 overexpression → replication stress → **sensitivity to ATR/WEE1** (non-transformed RPE-1; worse with p53 loss); reversed by cyclin E1 down-regulation | PMID **33028815** | Preclinical-Cell |
| CCNE1 high → exquisite **WEE1** (azenosertib) sensitivity incl. early clinical activity in a phase I; synergy with several chemotherapy classes | PMID **39755818** | Preclinical + Clinical-Trial (early) |
| WEE1/PLK1 inhibitors more effective in cyclin-E1-high ovarian cells irrespective of TP53; PKMYT1+ATR synergy in CCNE1-amp PDX; CHK1i active in CCNE1-amp PARPi-resistant models | PMIDs **39994376**, **40169546**, **39021796** | Preclinical-Animal |
| **CCNE1 amplification ↔ resistance to platinum/PARPi** and shorter PFS under standard therapy (ovarian, BRCA wt, n=478: PFS 14.2 vs 18.2 mo) | PMIDs **39021796** (abstract statement), **43072046** | Clinical, retrospective |
| CDK2i (BLU-222) + carboplatin "renders chemotherapy-resistant tumours strongly sensitive" in CCNE1-aberrant models | PMID **39945650** | Preclinical-Cell/Animal |
| CDK2-hyperactive cancers acquire a **POLE dependency** (the mechanism Kosibaty invoke) | PMID **33152268** | Preclinical-Cell |

**Reading:** CCNE1-high = replication-stressed = **vulnerable to checkpoint (WEE1/ATR/CHK1/PKMYT1) and CDK2 inhibition**; in the one clinical dataset on CCNE1 amplification it travels with **resistance** to platinum — i.e. the CIC-branch CCNE1 signal does **not** by itself explain an alkylator-*sensitive* phenotype, and an alkylator-sensitive tumour with low CCNE1 would be the contrast case. Lens: checkpoint/CDK2 inhibitors × alkylator = mechanistic **PROTECT** (sensitising) in ovarian models; **UNEXAMINED** in round-cell sarcoma × oxazaphosphorine. **No CIC-DUX4 study combines these with any DNA-damaging agent.**

---

## 2. HSP90 as a chaperone of DDR clients (task 2)

**The scan hit — read and set aside:** Europe PMC MED/**43247758** (Li, Yao, Fei, 2026): HSP90 silencing stabilises ACSL4 (↓SUMOylation) → lipid peroxidation/ferroptosis → **imatinib** resensitisation in **GIST** (`Preclinical-Cell/Animal`). It is a ferroptosis/kinase-inhibitor paper: **no DDR, no DNA-damaging agent.** Lens: **UNEXAMINED**; not carried further.

| DDR client / effect of HSP90 inhibition | Agent(s) sensitised | Model | PMID | Tier |
|---|---|---|---|---|
| **FANCA** is an HSP90 client; 17-AAG → proteasomal FANCA degradation, ↓FANCD2 activation; ↑ **DNA cross-linker** cytotoxicity and chromosome aberrations, much less in FA-defective cells | cross-linkers (MMC-class) | human cells | **17327415** | Preclinical-Cell |
| Ganetespib + carboplatin: FA components and checkpoint mediators decay; **FancA over-expression rescues** (causal); synergy strongest in **p53-non-wild-type** lines; xenograft activity | carboplatin | 15 ovarian lines + xenografts | **27834954** | Preclinical-Animal |
| Onalespib + cisplatin: FA-factor degradation, ↑ DNA-bound platinum; KPC orthotopic efficacy | cisplatin | PDAC lines + mouse | **34944784** | Preclinical-Animal |
| 17-AAG → **BRCA1** ubiquitination/degradation; compromised platinum/IR repair; BRCA1-deficient cells hypersensitive to 17-AAG | platinum | cells | **22869732** | Preclinical-Cell |
| 17-AAG (sublethal) ↓ BRCA1/RAD51 → HR suppression → ↑ carboplatin/olaparib | carboplatin | HR-proficient ovarian | **24798692** | Preclinical-Cell |
| AUY922 ↓ RAD51/pS1524-BRCA1, FANCA; synergy in **p53-mutant** HNSCC with cisplatin ± RT | cisplatin | HNSCC lines + in vivo | **28143445** | Preclinical-Animal |
| Onalespib depletes **CHK1 and RAD51**; sensitises GSCs to RT + **temozolomide** (methylating alkylator) | TMZ | glioma lines, zebrafish, mouse | **35140124** | Preclinical-Animal |
| Hsp90 inhibition ↓ **DNA-PKcs** (protein stability + SP1-dependent transcription) | hyperthermia-DSBs | HCC | **34376581** | Preclinical-Animal |
| HSP90 binding by GL-V9 → **WEE1** degradation, abrogated checkpoint | oxaliplatin | colorectal | **38767973** | Preclinical-Animal |
| Withaferin A (ashwagandha-derived) → HSP90 inhibition → **FANCA** loss → ↑ MMC sensitivity; sub-µM *in cells* | MMC | cells | **30844655** | Preclinical-Cell; **concentration mismatch: dietary/supplement exposure not established** |
| Ganetespib + cyclophosphamide, **mutant-p53 T-lymphoma** mice: synergy only in p53^R248Q/-; **in p53-null mice OS *worsened* (0.85×) vs CTX alone** | **cyclophosphamide** | autochthonous mouse | **28300840** | Preclinical-Animal; **sign depends on p53 context** |
| AUY922 + melphalan (CI<0.3); HSP90i overcomes melphalan resistance via Src | **melphalan** | myeloma cells | **20028416**, **31650359** | Preclinical-Cell |
| HSP90i buffers BRCA1-BRCT variants; HSP90i-contingent synthetic lethality | PARPi | cells | **41265458** | Preclinical-Cell |
| Bridge: **FA-pathway-defective tumours are hypersensitive to cross-linkers incl. a single cyclophosphamide dose in xenografts**; human FA cells hypersensitive to cyclophosphamide metabolites | cyclophosphamide | PDAC xenografts; FA lymphocytes | **16243825**, **17483082** | Preclinical-Animal; Mechanistic |

**Round-cell data.** HSP90 inhibition in Ewing: 17-AAG kills lines and reverses IGF1R-inhibitor resistance (**18676850**); PU-H71 depletes EWS-FLI1, c-MYC, IGF1R (**24388362**); **AUY922 + ATR inhibitor VE821 cooperative, reduces DNA-repair proteins, p53-independent** (**33743824**); HSP90-conjugated SN-38 regresses sarcoma xenografts (**27608846**). **Pediatric phase I of 17-AAG (15 patients incl. Ewing, DSRCT): no objective responses (PMID 17363533).** **CIC-rearranged: no HSP90-inhibitor study found** (PubMed, 18-record pool, 2026-12-30). **HSP90 × ifosfamide/cyclophosphamide in any sarcoma: none found.** The oxazaphosphorine link is a **Mechanistic bridge** (HSP90→FANCA; FA-loss→cyclophosphamide hypersensitivity), not a measured result.

**Phenotype-lens call — "HSP90 inhibition × alkylator response": PROTECT (mechanistically sensitising; a *repair-removing*, not repair-enhancing, intervention).** Confidence **0.65 that it is real in the cited models for cross-linkers** (≈12 independent reports, causal FancA rescue in one); **0.20 that it transfers to a round-cell sarcoma × oxazaphosphorine** (no direct data; p53-context sign reversal in the only cyclophosphamide study; FA/HSC marrow and other normal tissues carry the same dependency — a toxicity-side `Mechanistic` hazard not assessed here). Sign flips to **BLUNT-capable** via HSF1-driven heat-shock response/compensation [`Mechanistic`; general class biology per PMID 42314908 abstract, no alkylator data].

**Clinical-development status of the class (ClinicalTrials.gov API v2, accessed 2026-12-30):** ganetespib — 38 studies (25 completed, 9 terminated, 2 withdrawn, 1 unknown, 1 recruiting = I-SPY platform NCT01042379); **GALAXY-2 NCT01798485 TERMINATED, whyStopped verbatim: "The study was stopped after the first Interim Analysis due to futility."** (docetaxel ± ganetespib, NSCLC; last update posted 2016-07-01). Onalespib — 8 studies, none active. Pimitespib (TAS-116) — NCT05245968 phase 1 with imatinib in GIST, ACTIVE_NOT_RECRUITING. A 2026 review abstract (PMID 42314908) states pimitespib is the first HSP90 inhibitor with regulatory approval, for refractory GIST — **jurisdiction/label not verified in any regulatory source → `[VERIFY]`**. **No registered round-cell/CIC-rearranged HSP90-inhibitor study was surfaced** by the class searches (search terms limited to named agents).

---

## 3. Cofactors — three evidence classes × phenotype lens (task 3)

Mechanism, deficiency data and trial results are **carried by reference to `../v6/dna-repair-support.md` §3** (not restated). Delta here = (a) the lens call per evidence class, (b) what tonight's searches added, (c) the brake-vs-substrate test. **No cofactor has any tumour-side alkylator-response study** (searched: each cofactor × cyclophosphamide/ifosfamide/melphalan/"alkylating agent"/ICL, PubMed, 2026-12-30). The searches returned instead **normal-tissue protection in non-tumour-bearing rodents** (e.g. selenium/selenium-nanoparticle titles vs cyclophosphamide organ injury; **titles only read, not cited**) — which says nothing about tumour response. **UNEXAMINED is therefore the honest call throughout; hazard flags below are `Mechanistic`/`Theoretical` readings, not findings.**

| Cofactor | (i) Correcting documented deficiency | (ii) Supplementation in replete | (iii) High dose | Lens call (i / ii / iii) | Hazard arm (tumour repair/replication buffering) |
|---|---|---|---|---|---|
| **Zinc** | p53/PARP1 function and strand-break restoration, **non-selective** (v6; PMIDs 12481036, 19515738, 33645215) | none documented for repair (v6) | **copper-deficiency cytopenia/neuro** (3335323, 37070154) | **UNEXAMINED ×3**; the only chemo-sensitising zinc paper is **doxorubicin in p53-WT colorectal** (26297485, `Preclinical-Animal`) — not an alkylator, not this tumour | PARP1-support arm, `Mechanistic`, conf. 0.20 (BLUNT-hazard) |
| **Magnesium** | polymerase-fidelity cofactor; platinum Mg wasting (375794); ifosfamide-related hypomagnesaemia 1.2% in a long-term paediatric series (19826134) | none documented | none documented; hypermagnesaemia with renal impairment [no direct citation] | **UNEXAMINED ×3** (tumour side: one 25-year-old review line, 11295157, "promotes growth of existing tumours") | weak; conf. 0.10 |
| **Folate / B12 / B6** | uracil misincorporation, chromosome breaks reversible (9096386, 9806758) | folic-acid RCT signals (17551129, 19276452) **not confirmed pooled** (23352552, 20937919) | B6 neuropathy [no direct citation] | **UNEXAMINED ×3**; antifolate interaction irrelevant to VDC/IE | **dNTP buffering of replication stress** (the stress cross-links exploit); `Theoretical`, conf. 0.20 (BLUNT-hazard) |
| **Selenium** | selenoprotein restoration; no cancer benefit even at low baseline status (24563519) | SELECT null (19066370) | **harm at higher status** (24563519; §4) | **UNEXAMINED ×3** | TXNRD1→RNR and **GPX4/persister supply** (29290465, 37435859, 29088702); `Mechanistic`/`Theoretical`, conf. 0.20 (BLUNT-hazard on the reservoir) |
| **NAD⁺ precursors** | frank niacin deficiency only; "NAD⁺ insufficiency" not a diagnosis | no sarcoma trial; mixed preclinical (§6) | nicotinamide = PARP/sirtuin product inhibitor at high conc. [no direct citation] | **UNEXAMINED ×3 (HELD); hazard-flagged** | PARP/NAD salvage dependence; conf. 0.25 BLUNT-hazard, opposed by 41349909 (§6) |

**Chemo screening (`sarcoma-chemo-interactions`), tonight's pass:** class 9 (OATP/luminal chelation) **not screened — out of scope tonight** (divalent cations can chelate some oral drugs; oral etoposide *is* used in relapsed Ewing, so "IV-only, irrelevant" is not asserted). CYP3A4/P-gp/ROS rows **carried from v6 §6, whose sources were PubMed + ClinicalTrials.gov only — DrugBank/labels not checked**, so "none found" means none found in those. HSP90 inhibitors: CYP/P-gp screen **not run**. Whether any of this applies to any person's medication list belongs with the treating oncologist and hospital pharmacist (`SCOPE.md`).

### 3.1 "Brake vs substrate" — does the literature test or contradict night 16's claim? (conf. 0.40, untested)

**No study tests whether nutrient/nucleotide/folate supply changes SLFN11-dependent killing.** Verified mechanism papers:

| Paper | Shows | Bearing on the claim |
|---|---|---|
| Murai 2018 *Mol Cell*, PMID **29395061** | SLFN11 binds stressed forks via **RPA1 + MCM3**, blocks fork progression (ATPase domain), independent of ATR | brake is **recruited by extended RPA-ssDNA** — its *input* is replication stress |
| PMID **33536335** (*PNAS* 2021) | SLFN11–DDB1–CUL4^CDT2 → **CDT1 degradation**; SLFN11-KO resensitised by **ATR/CHK1 inhibitors** | brake acts downstream of damage; bypassed by checkpoint inhibition, not nutrients |
| PMID **41372167** (*Nat Commun* 2025) | SLFN11 suppresses fork restart via **RFWD3–PRIMPOL** repriming; ATPase-dependent, **not tRNA hydrolysis** | fork-level effect on tolerance |
| PMID **40808299** (*NAR* 2025) | SLFN11 cleaves **tRNA^Leu(TAA)** → ER stress, IRE1α-regulated death | a second, tRNA-based arm; partly at odds with 41372167 |
| PMID **39096698** (*DNA Repair* 2024, review) | **SLFN11 loss mitigates DNA-damage sensitivity of Fanconi-anaemia cells** | cross-link-relevant interplay with the FA pathway |
| PMIDs **29391350**, **35681099**, **27557498** | SLFN11 sensitises to **hydroxyurea**, to an **RNR inhibitor (TAS1553)**; Ewing sensitivity to RNR inhibition partly SLFN11-mediated | **the brake is also engaged by nucleotide-supply stress** |

**Verdict:** the dichotomy is **leaky**. For **lesion-driven** stalling (cross-links, TOP1 complexes) a nutrient cannot remove the lesion → v6's claim is supported there (`Mechanistic`, 0.40, unchanged for ICL/oxazaphosphorine stress). For **supply-driven** stalling (RNR/antifolate-type) SLFN11 killing sits *downstream of a substrate shortage*, so repleting substrate **could** lower brake engagement — untested (FH-N19.3). **v6 claim-level defect:** FH-V2.1's "SLFN11 work has been TOP1/PARP/platinum (never alkylators)" is **overstated** — temozolomide appears with PARPi in PMID **25779942** (EWS-FLI1→SLFN11; abstract) and PMID **42260628** (ccRCC), and trabectedin in a sarcoma 8-gene signature containing SLFN11 (**36110934**, n=32). But **PubMed returns 0 records for SLFN11 × ifosfamide/cyclophosphamide/melphalan/busulfan/bendamustine/mafosfamide** (2026-12-30): the *oxazaphosphorine* axis is unstudied; the alkylator axis in general is not.

---

## 4. Selenium's narrow window — verified citations (task 4)

| Finding | Source (abstract-level, read today) | Tier |
|---|---|---|
| Supplementation null for cancer overall in low-risk-of-bias trials: **RR 1.01 (0.93–1.10), 3 studies, 19,475 participants, high-certainty** | Cochrane 2018, PMID **29376219** | Clinical-Trial (meta-analysis) |
| SELECT: prostate-cancer HR 1.04 — null | PMID **19066370** | Clinical-Trial |
| **Repletion does not help even at low status; harm at higher status:** no effect <60th percentile toenail Se; **+91% high-grade prostate cancer (P=.007)** at higher status; authors: avoid supplementation above recommended intakes | PMID **24563519** | Clinical-Trial (case-cohort) |
| NPC skin-cancer trial, full blinded period: **SCC HR 1.25 (1.03–1.51)**, total NMSC HR 1.17 | PMID **14519754** | Clinical-Trial |
| NPC earlier report: prostate cancer **RR 0.37** (secondary endpoint, 13 vs 35 cases) — original positive signal, not replicated in SELECT | PMID **9634050** | Clinical-Trial (secondary endpoint) |
| **Resected-NSCLC survivors, selenized yeast (ECOG 5597): no benefit; stopped at interim for trend favouring placebo; 5-yr DFS 74.4% vs 79.6%** | PMID **24002495** | Clinical-Trial |
| U-shaped synthesis (dog data + SELECT; commentary) | PMID **29305107** | Mechanistic/commentary |
| Supportive-care meta-analysis: 4-study primary analysis (188 participants) **inconclusive** (RR 0.89, 0.50–1.56) — *toxicity*, not tumour response | PMID **42909097** | Clinical-Trial (meta-analysis) |

**Reading.** Replete → nothing to gain; above need → harm signals (prostate, skin); **no trial tests selenium against tumour response to chemotherapy.** Lens: **UNEXAMINED**; GPX4-supply arm is a theoretical BLUNT hazard (cross-lane flag stands, v6 §11). Confidence the narrow-window finding applies to a round-cell sarcoma: 0.25 (prevention trials in carcinomas; P4).

---

## 5. NCT05252416 (VELA, BLU-222) — live fetch (task 5)

ClinicalTrials.gov API v2 `GET /api/v2/studies/NCT05252416`, **accessed 2026-12-30 00:17 UTC**. (Record-history endpoint returned HTTP 403, so prior versions could not be checked.)

| Field | Value |
|---|---|
| `overallStatus` | **TERMINATED** |
| **`whyStopped`** | **ABSENT — the field does not exist in the returned record** (whole JSON walked for any key containing stop/terminat/why; only `overallStatus` matched). Not blank text: no field. |
| `lastUpdatePostDate` | **2026-12-29** (`lastUpdateSubmitDate` 2026-12-20); `statusVerifiedDate` **2025-11** |
| Enrolment | **50 (ACTUAL)** |
| Dates | start 2022-04-07; primary and study completion **2025-07-04 (ACTUAL)** |
| Phase / sponsor | coded PHASE1 (title "Phase 1/2"); Blueprint Medicines, a Sanofi Company; `hasResults` False |
| Disease/subtype (eligibility text only) | Advanced solid tumours beyond SoC; **HR+/HER2⁻ breast cancer after a CDK4/6 inhibitor**; **endometrial and gastric cancer** after ≥2 prior therapies; **platinum-refractory/-resistant ovarian cancer with CCNE1 amplification** (conditions also list carcinosarcoma, oesophageal adenocarcinoma). **No sarcoma-histology cohort; no round-cell or CIC-rearranged disease.** Prior CDK2i/PKMYT1i/WEE1i excluded (limited Part 1A exception). |

**R-class from `whyStopped` only: UNCLASSIFIABLE — the registry states no reason.** I did not read results or posted counts (none exist) and do not infer a reason from enrolment, dates or sponsor. Perishable: the record was edited the day before this fetch while `statusVerifiedDate` is 2025-11 — re-fetch before use. Relevance: CDK2-inhibitor development in CCNE1-high **carcinoma**; no inference for CIC-rearranged sarcoma (whose CDK2 data are preclinical, PMID 42972022).

---

## 6. NAD⁺ precursors — status **HELD** (task 6)

Night-16 position carried unchanged (Mechanistic, conf. 0.15, rank 5, registered conflict with `L-NAD-feed` n8 0.65 `EXPLORING` and `L-NAD-immune`). New, verified today — the literature points **both ways, even within one tumour type**:

| Direction | Source |
|---|---|
| Chemo-**resistance**/growth support: NAM and NMN conferred resistance to oxaliplatin/5-FU/gemcitabine in PDAC lines and in immunocompetent and immunodeficient mice; ↓DNA damage and apoptosis | PMID **41724424** (*Cancer Lett* 2026) |
| Chemo-**potentiation**: NR synergised with gemcitabine in PDAC models via SIRT3 | PMID **41349909** (*Biochem Pharmacol* 2026) |
| Immune: high-dose NMN ≈ anti-PD-1 efficacy in murine mesothelioma via M1-like macrophage reset | PMID **42179971** |
| Angiogenesis: high-dose NR raised tumour vessel density in Lewis lung carcinoma mice | PMID **42509435** |
| Restriction side: nicotinic-acid restriction potentiates NAMPT inhibition in AML xenografts (dietary NA is an escape route) | PMID **42862786** |
| Alkylator context (carried): 4PYR catabolite *reduced* cyclophosphamide effect in 4T1 mice (39795893; **metabolite, not precursor**); NAD⁺ restriction + NAPRT-KO sensitised myeloma cells to melphalan (39661983; **abstract is cell/modelling-based despite "in patients" in the title**) | v6 §4 |

**No NAD⁺-precursor study in any sarcoma; none using an oxazaphosphorine in a precursor-supplementation design.** Lens: **UNEXAMINED; hazard-flagged BLUNT-leaning 0.25** (one precursor study resistance, one potentiation, plus a metabolite signal and the NAMPT-inhibitor side). `L-NAD-feed` extrapolation bounds unchanged and not recomputed.

---

## 7. Identifier re-verification (every PMID carried from v6, plus tonight's)

All fetched live via `scripts/pubmed_fetch.py` (NCBI E-utilities) on 2026-12-30. **Carried from v6: 53 distinct PMIDs requested → 53 resolved, 0 unresolvable.** Titles consistent with v6 usage for all. **Abstracts read and claim spot-checked: 17** of the 53 (marked Y); the other **36** are **identity-verified by title only ("T")** and remain abstract-level per v6.

| PMID(s) | What it is | Verified live | Says what cited for |
|---|---|---|---|
| 40542203 | Seligson 2025 POLE/CDS | Y | **Y (full text)** — but see 1a: n=39 is the DNA cohort |
| 19066370, 24563519, 26297485, 33645215, 19515738, 19826134, 8486147, 25779942, 34413129, 42909097 | SELECT; Kristal; Garufi; Wedler; Song; Oberlin; IFO-Fanconi; Tang; SLFN11 sarcoma; Se meta-analysis | Y | **Y** |
| 39128506 | NR/SIRT3 paclitaxel neuropathy | Y | **Y at abstract level** ("NR can enhance the anticancer activity of paclitaxel") — *one sentence*, paclitaxel is not DNA-damaging; weak counter-example only. (Night 16's draft error was a different citation use, caught by the lead.) |
| 41620417 | SLFN11 loss → GPL biosynthesis, Ewing | Y | **Partly** — the cited "binding/inhibiting repair complexes" sentence is *background in the abstract*, not that paper's finding; primary mechanism sources are §3.1 |
| 39661983 | NAD⁺ restriction + melphalan, myeloma | Y | **Y**, but title says "in patients"; abstract is cell/modelling — tier `Preclinical-Cell` stands |
| 39795893, 41724424, 22287547 | 4PYR/CTX; PDAC vitamin B3; PARP-1/EWS-FLI1 | Y | **Y** |
| 18680228, 8422923, 21990298 | Era-A defects recorded in v6 §9 | Y (title) | **T** — titles re-confirm they are *not* the sources Era-A used them as (18680228 = World J Gastroenterol folic-acid paper; 8422923 = Arabidopsis ascorbate peroxidase; 21990298 = SELECT vitamin E) |
| the other 33 v6 PMIDs (e.g. 12481036, 11295157, 9096386, 9806758, 17551129, 19276452, 23352552, 20937919, 11034085, 19769465, 29290465, 37435859, 29088702, 25223734, 3335323, 37070154, 40700102, 375794, 20515945, 26488693, 28160567, 25374341, 40117359, 12163709, 11142099, 10746348, 15750180, 16856073, 34772923, 35604734, 37256950, 43155058) | as v6 | Y (title) | **T** |

**Defect count — v6 carried set: 0 identifier defects; 3 claim-level imprecisions** (SLFN11 "never alkylators"; 41620417 background-sentence use; 39661983 title-vs-abstract), **1 caveat** (39128506 weak relevance). **Baseline file: 1** (`CASE-BASELINE.md` §1 attaches "n=39" to expression evidence; it is the DNA cohort). **My own draft: 0 identifier defects.** One *second-hand* item is flagged rather than cited as verified: Thomas et al. bioRxiv 2023 (10.1101/2023.10.11.561932) and Sturm 2016 (PMID 26919435) are cited **via Kosibaty's reference list**, not fetched by me → `[VERIFY]`. Not verified by me and not carried: Doll 2024 (PMID 38705279) resolves but its CCNE1 claim is Kosibaty's, **not visible in the abstract excerpt I read**.

**New PMIDs read tonight (abstract unless stated):** 40542203 (full text), 40760094 (full text), 31329165, 35315355, 42972022, 38703529, 33152268, 7623816, 11313881, 11821956, 11799067, 11433027, 16403426, 42877237, 42229042, 36454788, 38370377, 27894751, 42386138, 41891994, 33028815, 39755818, 39994376, 40169546, 39021796, 43072046, 39945650, 17327415, 27834954, 34944784, 22869732, 24798692, 28143445, 35140124, 34376581, 38767973, 30844655, 28300840, 20028416, 31650359, 41265458, 18676850, 24388362, 33743824, 27608846, 17363533, 16243825, 17483082, 14555520, 10516695, 42314908, 43247758, 29395061, 33536335, 41372167, 40808299, 39096698, 29391350, 35681099, 27557498, 37599787, 42260628, 36110934, 29376219, 14519754, 9634050, 24002495, 29305107, 41349909, 42179971, 42509435, 42862786.

---

## 8. Every entry — phenotype-lens call (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED / UNSUPPORTED)

Axis = effect on the tumour's **alkylator (ifosfamide/cyclophosphamide) response**. **No entry earns UNTOUCHED** — none was examined *and* found without effect. "Conf." = confidence in the call as stated (not in the underlying biology). Evidence in CIC-DUX4 specifically is in the last column. All entries are literature statements about disease phenotypes, none about a person.

| # | Entry | Tier | Call | Conf. | Evidence in CIC-DUX4 specifically? |
|---|---|---|---|---|---|
| 1 | POLE mRNA level as a predictor of alkylator response | Mechanistic | **UNEXAMINED** (no study; weak adjacent signals point both ways: GDSC high-POLE→sensitive, POLE2→cisplatin-resistant) | 0.50 that no direct study exists (search-limited) | Seligson 40542203 (mRNA, no response data); Kosibaty 40760094 (necessity, no chemo) |
| 2 | "POLE high = repair-proficient" inference | Mechanistic | **UNSUPPORTED** as stated (looked: ssGSEA only, r²=0.83 with MKI67, no functional assay; Kosibaty shows necessity not capacity) | 0.60 | as above |
| 3 | POLE exonuclease-domain *mutation* (ultramutator) | Clinical/Established (other tumours) | **Not applicable to expression; kept separate** (platinum-resistant in vitro, PMID 27894751) | — | none |
| 4 | CCNE1–CDK2 inhibition (incl. CDK2i, CDK2+CDK9) × alkylator | Preclinical-Animal | **UNEXAMINED** in sarcoma; mechanistic **PROTECT** in ovarian × carboplatin (39945650) | 0.20 transfer | 31329165, 42972022 (dependency; no chemo combination) |
| 5 | WEE1 / ATR / CHK1 / PKMYT1 inhibition × alkylator | Preclinical-Animal | **UNEXAMINED** × oxazaphosphorine; mechanistic **PROTECT** (sensitising; ATR/CHK1 also overcome SLFN11-null resistance, 33536335) | 0.25 transfer | 35315355 (WEE1 alone) |
| 6 | **HSP90 inhibition × alkylator/cross-linker** | Preclinical-Animal | **PROTECT** (repair-removing; FANCA/BRCA1/RAD51/CHK1/WEE1/DNA-PKcs) | **0.65 real in cited models; 0.20 transfers to round-cell × oxazaphosphorine** | none in CIC; Ewing HSP90 data exist without alkylators |
| 7 | HSP90 inhibition × cyclophosphamide, p53-null context | Preclinical-Animal | **BLUNT-capable** (OS 0.85× vs CTX alone, 28300840) | 0.25 | none |
| 8 | Withaferin A (dietary-derived HSP90 inhibitor) | Preclinical-Cell | **PROTECT in cells at sub-µM; dietary exposure UNEXAMINED** — concentration mismatch | 0.15 | none |
| 9 | HSP90/ACSL4 ferroptosis (imatinib, GIST; 43247758) | Preclinical-Cell/Animal | **UNEXAMINED** (not DNA-damage; not an alkylator) | — | none |
| 10 | Zinc: deficiency / replete / high dose | Mechanistic | **UNEXAMINED ×3**; BLUNT-hazard arm (PARP1 support) | 0.20 | none |
| 11 | Magnesium ×3 | Mechanistic | **UNEXAMINED ×3** | 0.10 hazard | none |
| 12 | Folate/B12/B6 ×3 | Mechanistic/Theoretical | **UNEXAMINED ×3**; BLUNT-hazard (dNTP buffering) | 0.20 | none |
| 13 | Selenium ×3 | Mechanistic | **UNEXAMINED ×3**; BLUNT-hazard on GPX4/reservoir; documented prevention-trial harm at high status | 0.20 | none |
| 14 | NAD⁺ precursors ×3 (HELD) | Mechanistic | **UNEXAMINED; hazard-flagged BLUNT-leaning** | 0.25 | none |
| 15 | "Brake (SLFN11) is immune to cofactor repletion" (v6 FH-V2.1) | Mechanistic | **Supported for lesion-driven stress; UNEXAMINED for supply-driven stress**; v6 wording overstated | 0.40 (unchanged) | none (SLFN11 unmeasured in CIC-DUX4 at all) |
| 16 | SLFN11 × oxazaphosphorine | — | **UNEXAMINED** (0 PubMed records) | 0.80 that the gap is real | none |
| 17 | BLU-222 (CDK2i) trial NCT05252416 | — | no lens call; stop reason **unclassifiable** | — | none (carcinoma-only enrolment) |

---

## 9. Forward Hypotheses (hypothesis space only; none is a recommendation)

**[Forward Hypothesis] FH-N19.1 — POLE mRNA in round-cell tumours is a proliferation/CCNE1–CDK2-dependency read-out, not a repair-capacity read-out; after adjusting for S-phase fraction it will not predict alkylator sensitivity.**
*Basis:* POLE–MKI67 r²=0.83 (PMID 40542203); E2F control of POLE2/POLE3 and replication/repair genes generally (11433027, 16403426, 11821956); POLE essentiality is *induced* by CDK2 hyperactivity (33152268; invoked in 40760094); POLE protein ceiling on over-expression (40760094). *Design:* panel of round-cell lines (CIC::DUX4, EWSR1-ETS, fusion-negative; reported **separately**, ADR-0029/0033), EdU S-phase fraction + POLE mRNA/protein, dose-response to **4-hydroperoxycyclophosphamide/mafosfamide** (the in-vitro-active oxazaphosphorine), regress out S-phase/E2F score. *Falsifier:* POLE retains independent prediction of mafosfamide resistance after adjustment (partial r significant) — then POLE is a repair-capacity marker. *Untested because:* POLE has been studied as a fusion target (40760094) and mutation biomarker, not as a chemo-response covariate.

**[Forward Hypothesis] FH-N19.2 — HSP90–FANCA dependence is the reservoir-relevant arm: in a slow-cycling, drug-tolerant persister state, interstrand-crosslink repair (FA pathway) is the survival route, so HSP90 inhibition + a cross-linker kills persisters that bulk-sensitive cells do not reveal.**
*Basis:* FANCA is an HSP90 client (17327415); FancA over-expression rescues the HSP90i+carboplatin phenotype (27834954); FA-defective tumours are cross-linker/cyclophosphamide-hypersensitive (16243825); persister biology is in `CASE-BASELINE.md` §4. *Design:* an in-vitro persister model from an alkylator-sensitive round-cell line (4-HC pulse, survivors), ± HSP90i ± 4-HC re-challenge, FANCA add-back and FANCD2-monoubiquitination readout, with a normal-marrow-progenitor arm (FA-dependent) to size the therapeutic window. *Falsifier:* no persister-specific potentiation, or FANCA add-back fails to rescue. *Untested because:* no round-cell persister model exists (v6 FH-V2.3) and HSP90i × oxazaphosphorine was never studied in sarcoma.

**[Forward Hypothesis] FH-N19.3 — Brake-vs-substrate, resolved by lesion type: nucleoside supplementation rescues SLFN11-dependent killing by a dNTP-depleting agent but not by an interstrand cross-linker.**
*Basis:* §3.1 — SLFN11 is recruited by RPA-coated stressed forks (29395061) and sensitises to hydroxyurea/RNR inhibition (29391350, 35681099, 27557498) as well as TOP1 poisons; no nutrient-supply test exists. *Design:* isogenic SLFN11-WT/KO Ewing lines (KO models exist, 34413129); hydroxyurea vs 4-HC ± deoxynucleoside supplementation ± folate/zinc manipulation in the physiological range; readouts: CDT1 stability, γH2AX, clonogenic survival. *Prediction:* rescue of HU killing in WT, none of 4-HC killing. *Falsifier:* equal rescue of both (the dichotomy collapses) or none of either (SLFN11 killing is supply-independent). *Why untested:* SLFN11 work has used TOP1/PARP/platinum; oxazaphosphorines are absent from the literature (0 PubMed records).

**[Forward Hypothesis] FH-N19.4 — CCNE1 expression is a replication-stress/checkpoint-vulnerability marker that is orthogonal to alkylator sensitivity; the index-type phenotype (alkylator-sensitive, fusion-negative) is the CCNE1-*discordant* corner.**
*Basis:* CCNE1 IHC high in 61.5% of FISH-"unclassified" vs 4.5% Ewing (38703529, n=40) yet CCNE1 amplification travels with platinum/PARPi resistance in ovarian cancer (39021796, 43072046). *Design:* in vitro, round-cell lines stratified by CCNE1 (mRNA/IHC) × WEE1i sensitivity × 4-HC sensitivity (2×2). *Falsifier:* CCNE1 level correlates monotonically (either sign) with 4-HC sensitivity across lines. *Untested because:* checkpoint-inhibitor and alkylator sensitivity are never co-measured in CIC-branch models.

---

## 10. Atypical-case note (golden rule 9, checked)

| Entry | Fusion-agnostic? | Basis |
|---|---|---|
| POLE as a **CIC::DUX4 target** (Kosibaty) and the Seligson signature | **No — fusion-contingent** (D1/D2); for D4/D5 phenocopies POLE would be a *proliferation* read-out only | direct ChIP/reporter/KD in two fusion-positive lines; non-sarcoma lines unaffected |
| CCNE1–CDK2/WEE1 dependency | **Fusion-contingent as published** (CIC::DUX4/NUTM1 models); CCNE1 high also in "unclassified" class (38703529) | — |
| HSP90→FANCA/BRCA1/RAD51 × cross-linkers | **Fusion-agnostic mechanism** (checked across ovarian, PDAC, HNSCC, glioma, myeloma); p53 context matters (27834954, 28300840) | TP53 status of CIC-class tumours unknown |
| Cofactors (Zn, Mg, folate/B12/B6, Se) | Fusion-agnostic mechanism (v6 §8); tumour-side direction unmeasured | — |
| NAD⁺ | Fusion-contingent (EWS-FLI1–NAMPT/PARP1 links, v6 §8) | — |

---

## 11. What I Could Not Establish (and what was searched)

1. **Seligson supplements** (per-group n, Supplemental Figs 6–7, GDSC drug list incl. any alkylators, POLE high/low quartile details) — not read; main text only. Whether GSE60740 sample subsets overlap with the lead's.
2. **Any study where POLE catalytic-subunit expression predicts alkylator response** — none found (PubMed 70-abstract pool; CTRP/PRISM/GDSC not re-analysed — **no computation run tonight**). Direct E2F-promoter proof for *POLE* (vs POLE2/POLE3) — not found.
3. **Whether HSP90 inhibition × ifosfamide/cyclophosphamide works in any sarcoma, or in CIC-rearranged models** — nothing found; the oxazaphosphorine link is a bridge (HSP90→FANCA; FA loss→cyclophosphamide hypersensitivity). TP53 status of CIC-class tumours unknown (v6). Normal-tissue (marrow, HSC) consequence of the same dependency — not assessed.
4. **HSP90-class regulatory status** — pimitespib approval jurisdiction/label `[VERIFY]` (only a review abstract); EU CTIS, PMDA, Drugs@FDA **not queried**. Trial counts reflect named-agent searches only.
5. **NCT05252416 stop reason** — absent in the registry; record history unreachable (HTTP 403); sponsor communications not sought (and not appropriate).
6. **Whether SLFN11 is expressed in the index phenotype** (still unmeasured); whether any micronutrient shifts SLFN11-dependent killing (untested, FH-N19.3).
7. **Full text** for every paper except 40542203 and 40760094 — all else abstract-level; `[VERIFY]` before promotion (ADR-0020).
8. **Search disclosure (ADR-0026):** searched — PubMed E-utilities (≈25 queries; pools of 9–200 records), Europe PMC REST (3 queries + 2 full texts), ClinicalTrials.gov API v2 (≈9 calls). **Not searched:** Embase, EU CTIS, ISRCTN, DrugBank, FDA/EMA/PMDA labels, GEO/DepMap/cBioPortal (no computation by instruction), bioRxiv (Thomas 2023 preprint not fetched), the Seligson supplement.
9. **Tooling honesty.** `research_models.py rank` (MedCPT) used once for reading order (70 candidates); it produced noise-heavy rankings (a Pol η DLBCL paper ranked #2 for a POLE query) — reading governs. `entail` **not used**.

**Red-team pass (ADR-0017, one pass).** *Load-bearing assumption:* that "UNEXAMINED" is a literature gap and not a search artefact — if a CTRP/PRISM-type analysis already shows POLE-expression×alkylator association, entries 1–2 change. *Disconfirmation searched:* I looked as hard for **POLE-high→sensitive** (found: GDSC, exploratory) as **POLE-high→resistant** (found: POLE2/cisplatin; E2F1/CCNA2/platinum in endometrial). *Alternative outside V1–V4:* the chemo response is **setting, not state** (v6 §10), making POLE/CCNE1 biomarker questions moot — not a new vector. *Flip test:* HSP90 PROTECT call survives a flipped SLFN11 status (it removes repair, upstream of the brake) but **flips sign in p53-null contexts** (28300840) → **tagged TP53-contingent**. *Steer audit:* the brief framed POLE as possibly a proliferation artefact; I **tested** it — the literature supports *composite* (fusion-direct + proliferation-linked), not "merely proliferation", and not "repair-proficient" either.

## 12. Cross-lane flags for the V2 lead / orchestrator

1. **`CASE-BASELINE.md` §1** conflates "n=39" (DNA cohort) with expression evidence, and omits the functional POLE paper **40760094** (Kosibaty 2025) — suggest a correction note (owner-gated edit; not made here).
2. **Seligson's RNA comparison uses GSE60740** — the lead's night-18 contrast is a re-measurement on the same accession, not independent confirmation.
3. **HSP90 × cross-linker** is the most developed *repair-removing* literature this lane touches; it sits with V3-style clinical pharmacology, not V2 diet — but **withaferin A** is the one dietary-derived bridge and is concentration-mismatched.
4. **V1/V3:** CCNE1/CDK2/WEE1 (PMIDs 31329165, 35315355, 42972022) and selenium–GPX4 flags carry from v6 §11.

## 13. Grounding record (ADR-0024 / `openmed_ner.py`)

`entities-dna-repair.txt` (66 lines). **Run 1: `--team v2-dna-repair`, exit 0; run 2: `--team v2-lead`, exit 0 (appended to `grounding-dna-repair.tsv` after a `## second pass` line).** The script received the file as one text block, so only **12 spans were returned** (GPX4, PARP1 ×3, B12, B6, "polymerase", "epsilon", hydroxyurea (CHEM 0.934), Fanconi anemia (DISEASE 0.965), mitomycin C (labelled GENE/PROTEIN 0.649 — a **mis-label**)). **Most entities were not recognised or were fragmented; I do not infer scores for the rest.** Grounding is not fact-checking, not tiering.

*Internal artifacts read:* `SCOPE.md` · `CASE-BASELINE.md` · `docs/06` DNA-repair role · `../v6/dna-repair-support.md`. *Not edited:* anything outside `n19/`.
