# V2 Anti-Inflammatory Specialist — DELTA protocol (run v6 solo lane, night 19, 2026-12-30, Era B)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis.** Unit of analysis = a
> **disease phenotype, not a person** (`SCOPE.md`, normative). Nothing here assesses anyone's regimen, gives dosing,
> or says start / stop / delay / substitute / sequence / time anything. Trial doses appear **in prose only, as what a
> cited study administered**. Ifosfamide has already been given in the index phenotype and produced a complete
> radiographic response of relapsed lung nodules (after >95% necrosis to first-line VDC/IE); nothing below treats it as
> upcoming. Questions about a real person's medicines, diet or supplements belong with their oncologist and hospital
> pharmacist.

**Summary.** DELTA to `v6/anti-inflammatory-protocol.md` (night 16; carried **by reference** — cytokine-axis sources, polyphenol
exposure table, OATP bound, defect record of the Era-A file all stand unless amended below). Tonight adds: (1) the
**opposite-signed omega-3 literature night 16 missed** (platinum-induced fatty acids, PIFAs); (2) **inflammation × oxazaphosphorine
activation**; (3) **timosaponin A-III**; (4) standing entries re-lensed; (5) **NF-κB × DNA damage**; (6) live re-verification of all 73
night-16 identifiers. Excludes: any person-directed statement; any claim an anti-inflammatory strategy treats an existing tumour.

**Confidence: LOW overall.** The omega-3 hazard is real in cisplatin mouse models (0.85) but **no study I could read tested an alkylator**,
so transfer to this phenotype is 0.20; the inflammation→CYP direction is human-validated for CYP3A4 but the net effect on
ifosfamide/cyclophosphamide is **not determinable from the literature found**; timosaponin evidence is one cell-line/nude-mouse paper in
osteosarcoma. **No P0 anchor**; Directness for every entry ≤ P3.

**Case framing (Era B, `CASE-BASELINE.md`).** Chemo-responsive, Ewing-like, driver-unresolved. **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306,
90% CIs overlapping — not reported as leading either way.** Alkylator response is the thing not to break; bulk DDR **predicted** sensing-competent /
repair-limited / SLFN11+ (0.937, **never measured**); relapse reservoir = predicted GPX4-dependent persisters. Every claim below is fusion-agnostic
host/pharmacology unless tagged; **none has CIC-DUX4-direct evidence (`None direct`).**

**Lens vocabulary.** `BLUNT` (would weaken the alkylator response ⇒ HAZARD) · `PROTECT` (would preserve/enhance it) · `UNTOUCHED` (looked, no effect on this axis)
· `UNEXAMINED` (never looked) — kept distinct from `UNSUPPORTED` (looked, not supported). **No default to UNTOUCHED.**

## 0. mRNA-team inflammatory-context input — `UNEXAMINED`
No `mrna-vaccine-lead` output exists for this run (solo dispatch; gate waived). **State: `UNEXAMINED` — nobody looked.** It is **not** "no relevant
effect", **not** `UNSUPPORTED`, and not an absence. No older mRNA summary was re-read or used. Every inflammatory-source statement below is
conditional on this unexamined input; I make no claim about vaccine-attributable inflammation in either direction.

---

## 1. TASK 1 — Omega-3 / fish oil × chemoresistance: the collision night 16 missed

### 1.1 Identifiers — all returned by NCBI E-utilities tonight; abstracts read; full text read where marked
| PMID | Citation (as returned) | Read | Shows |
|---|---|---|---|
| **21907927** | Roodhart JM, Daenen LG … Voest EE. *Cancer Cell* 2011. "Mesenchymal stem cells induce resistance to chemotherapy through the release of platinum-induced fatty acids" | abstract only (cell.com 403/Cloudflare) | MSCs activated by **platinum analogs** secrete 2 PIFAs — **KHT (12-oxo-5,8,10-heptadecatrienoic acid)** and **16:4(n-3)** — that "in minute quantities" induce resistance "to a broad spectrum of chemotherapeutic agents"; blocking **COX-1 / thromboxane synthase** prevents MSC-induced resistance |
| **26181186** | Daenen LG, Cirkel GA … Voest EE. *JAMA Oncol* 2015. "Increased Plasma Levels of Chemoresistance-Inducing Fatty Acid 16:4(n-3) After Consumption of Fish and Fish Oil" | abstract only (JAMA 403) | 6 fish oils + 4 fishes assayed: all fish oils contained 16:4(n-3), **0.2–5.7 µM**; herring/mackerel high, salmon/tuna not; **1 µL fish oil + cisplatin sufficed to induce resistance in mice** (tumour growth ≈ vehicle); healthy volunteers given the products' **recommended daily amount (10 mL fish oil)** reached up to **20× baseline plasma 16:4(n-3)**; 11% of 118 responding cancer patients used omega-3 supplements |
| **25387467** | Houthuijzen JM, Daenen LG … Voest EE. *Nat Commun* 2014. "Lysophospholipids secreted by splenic macrophages induce chemotherapy resistance via interference with the DNA damage response" | **full text read** (nature.com) | F4/80⁺CD11b-low **splenic macrophages** mediate PIFA resistance; splenectomy or liposomal clodronate abolishes it; 12-S-HHT acts via **BLT2**, **16:4(n-3) does not**; mediators = **lysophosphatidylcholines**; PIFAs **reverse cisplatin-induced γH2AX** without changing platinum–DNA adducts (ICP-MS) |
| **28183801** | Houthuijzen JM, Oosterom I … Voest EE. *FASEB J* 2017. "Fatty acid 16:4(n-3) stimulates a GPR120-induced signaling cascade in splenic macrophages…" | full text via Europe PMC (PMC5388545) | **GPR120 (FFAR4)** on splenic macrophages is the 16:4(n-3) receptor (GPR120-null splenocytes confirm) → ↑cPLA2 → LPC(24:1) secretion; LPC(24:1)/(24:0) + cisplatin tested in vivo |
| **33183547** | *Clin Nutr ESPEN* 2020. "Plasma levels of platinum-induced fatty acid [16:4n-3] do not affect response to platinum-based chemotherapy: a pilot study in NSCLC" | abstract | **Human outcome data, null:** n = 21 (12 fish oil 2.2 g EPA + 1.1 g DHA/d vs 9 standard care) on platinum chemo; plasma 16:4(n-3) detected in all (NSCLC 122.9 nM total / 23.9 nM free vs healthy 95.2 / 27.6 nM); free 16:4 **not different** between fish-oil and control; **median 16:4 levels similar in responders vs non-responders** |
| 29574584 | *Cancer Chemother Pharmacol* 2018. Phase I indomethacin + platinum | abstract | Indomethacin lowered **12-S-HHT** but **not 16:4(n-3)** (n = 13 enrolled; 3/10 PR in arm I) — COX-1 blockade does not reach the **diet-derived** PIFA |
| 30460390 | *Anal Bioanal Chem* 2019. UHPLC-MS/MS of 16:4(n-3) in supplements | abstract | 16:4(n-3) is **present in fish oil, algae oil**, measurable per product (LOD 0.036 ng/mL) → content is a **product-level, not class-level, property** |
| 23502461 | *J Chromatogr B* 2013. LC-MS/MS assay for 16:4(n-3) | abstract | Validated plasma assay (LLOQ 1 nmol/L) |

Author/journal/year **as given in the brief matched NCBI on all three** (Roodhart 2011 *Cancer Cell*; Daenen 2015 *JAMA Oncol*; Houthuijzen 2014 *Nat Commun* + 2017 *FASEB J*). One correction to the brief's framing: the Cancer Cell paper's mechanism is MSC-derived and **platinum-triggered**; the
fish-oil route (Daenen) bypasses the platinum trigger by supplying 16:4(n-3) exogenously.

### 1.2 What the cited models actually tested (precision matters)
| Question | Answer from sources actually read | Tier |
|---|---|---|
| **Which chemotherapies?** | **Cisplatin** is the only agent I could confirm in primary text (6 mg/kg i.p.; Nat Commun methods; Daenen mouse arm; FASEB). Roodhart 2011 says "a broad spectrum" but **its drug panel was not readable** (cell.com blocked). A 2024 review (PMID 39624081, secondary) lists **oxaliplatin, fluorouracil, irinotecan** — `[VERIFY]`, not primary. FASEB 2017 and Nat Commun 2014 describe "a broad range of DNA-damaging chemotherapeutics" and cite Roodhart for it. **No oxazaphosphorine (cyclophosphamide/ifosfamide), and no other alkylator, was confirmed tested in any source I read. Irinotecan: secondary source only.** | `Preclinical-Animal` |
| **Negative control** | **Paclitaxel and sorafenib were NOT blunted** by PIFAs (Nat Commun Fig 1a,b) → the effect is specific to **genotoxic** agents, not general | `Preclinical-Animal` |
| **Models** | **C26 colon carcinoma in BALB/c** and **Lewis lung carcinoma (LLC) in C57Bl/6**, s.c., treatment at 50–100 mm³; **n = 8–12 per group**; liver-metastasis model used for the splenectomy arm. Not sarcoma. Tumour cells are **not** protected directly in vitro (PIFAs ≠ direct tumour-cell effect) | `Preclinical-Animal` |
| **Doses administered** | PIFAs as **20 nM 12-S-HHT and 25 nM 16:4(n-3)** (concentration of the dosing solution / splenocyte stimulation; per-mouse injected volume not captured by my extraction); cisplatin 6 mg/kg i.p.; sCM 200 µL s.c.; LPC(24:1)/(24:0) 10 nmol (100 µL) s.c. Fish oil arm: **1 µL fish oil** co-administered with cisplatin. Cisplatin **3 µM** in vitro | — |
| **Mechanism** | 16:4(n-3) → **GPR120** on **splenic F4/80⁺/CD11b-low macrophages** → cPLA2 ↑ → **LPC(24:1)** secretion → in tumour **less γH2AX** after cisplatin at **unchanged platinum–DNA binding** (i.e., a blunted DNA-damage response, not reduced drug delivery). 12-S-HHT uses BLT2 instead. Entirely **non-tumour-cell-autonomous** | `Preclinical-Animal` + `Mechanistic` |
| **Did purified EPA/DHA reproduce it?** | **Not stated in any abstract/text I could read.** The mechanism papers attribute the effect to **16:4(n-3)**, a **C16 tetraene — not EPA (C20:5) or DHA (C22:6)**; fish oil is the *vehicle* of 16:4 in Daenen. Separate **non-sarcoma** preclinical reports on **purified** EPA/DHA with chemotherapy found **no interference**: MAC16 colon-adenocarcinoma mice — **EPA enhanced 5-FU and cyclophosphamide growth inhibition; DHA/EPA did not alter gemcitabine** (PMID 15523890); EPA in vitro did not alter cyclophosphamide, cisplatin, L-asparaginase or cytarabine cytotoxicity in neuroblastoma/leukaemia/lymphoma/adult lines (PMID 33678115). **Caveat:** 30460390 shows 16:4(n-3) occurs even in **algae-oil** products, so "purified" is not self-evidently 16:4-free — content is a product assay question | `Preclinical-Animal` / `Preclinical-Cell` (non-sarcoma) |
| **Replicated / contradicted?** | **Replicated within one group** (Roodhart → Houthuijzen 2014 → Houthuijzen 2017 → Daenen 2015, all Voest lab / UMC Utrecht–NKI). **No independent-lab replication found** (PubMed query, ≤60 records). **Human outcome data: one null pilot (n = 21, NSCLC; PMID 33183547) — underpowered, retrospective secondary analysis, 16:4 levels did not differ by fish-oil status for the free form.** A 2018 review (PMC6133177, PMID 29971573) states the human relevance "remains unclear". | — |
| **Human exposure** | 16:4(n-3) is **detected in human plasma at baseline** (~24–27 nM free); rises to ≤20× baseline after the recommended fish-oil amount in healthy volunteers (26181186). The **in-vivo-active** PIFA concentration in the mouse (nM) vs measured human free 16:4 (tens of nM) are **in the same order of magnitude** — i.e., **no concentration mismatch to wave away**, unlike the polyphenols — but the mouse activity was on cisplatin, not an alkylator. | `Clinical-Trial` (PK) |

### 1.3 Lens call — omega-3 / fish oil against the **alkylator** response
| Compartment | Call | "Real in the cited models" | "Transfers to round-cell sarcoma + ifosfamide/cyclophosphamide" |
|---|---|---|---|
| **16:4(n-3)-containing fish oil / fatty fish (herring, mackerel)** — bulk DDR | **BLUNT — HAZARD flag, mechanism-level, `Preclinical-Animal`** | **0.85** (4 papers, 1 lab, cisplatin, 2 mouse tumours, receptor + cell + mediator identified) | **0.20.** Reasons for the low number: (i) no alkylator tested in readable sources; (ii) **platinum** triggers endogenous PIFA release, ifosfamide is not known to (**`UNEXAMINED`**: whether oxazaphosphorines trigger MSC PIFA release); (iii) the DNA-damage-agnostic mechanism (↓γH2AX at fixed adducts) and "broad range of DNA-damaging agents" **do** keep it open for a *non-adduct-forming-platinum* alkylator; (iv) the only human outcome data are null (NSCLC, n = 21); (v) the splenic-macrophage axis is a host mechanism — fusion-agnostic, so **not driver-contingent**. |
| **Purified EPA/DHA (assayed 16:4-free)** | **UNEXAMINED in sarcoma; non-sarcoma preclinical points UNTOUCHED-to-mild-PROTECT (0.25)** | n/a | 0.15 |
| Omega-3 as **biomarker-level anti-inflammatory** (carried from v6 §4/§6) | `UNEXAMINED` for alkylator response (no study measured response under it) | — | — |

### 1.4 How this sits against **FH-2** (night 16) — opposite signs, different compartments
FH-2 (v6 §12): membrane PUFA enrichment may **sensitise** a GPX4-dependent persister reservoir (DHA lowers GPx-4 ≥50% in 6 lines, PMID 17431126 — re-read tonight,
abstract matches, vitamin E reverses). The PIFA literature points the **other way, on the bulk**: **16:4(n-3) → GPR120/splenic macrophage/LPC → blunted DDR in the tumour.**
They are not contradictory: **FH-2 acts cell-autonomously on persister lipid peroxidation (EPA/DHA incorporated into membrane PUFA-PL); the PIFA axis is a
systemic host circuit acting on bulk DNA-damage response and needs a 16:4-containing input.** They **share one input class (fish oil)** and can come apart on one variable — **product 16:4 content**. A product that raises membrane EPA/DHA while carrying 16:4(n-3) would
(per the models) sensitise the reservoir *and* blunt the bulk, i.e., **the net on a chemo-responsive phenotype could be negative even if FH-2 is right**. This is turned into **FH-5** (§8). FH-2 is **not withdrawn** (the two-lane rule: Forward lane never pruned) but its confidence stays 0.20 and it now carries the explicit **16:4 contamination confound** and the **vitamin-E-reversal** note.

---

## 2. TASK 2 — Inflammation × oxazaphosphorine ACTIVATION

### 2.1 Enzymology (verified, abstracts read)
| Fact | PMID | Tier |
|---|---|---|
| **Cyclophosphamide is "mainly bioactivated by CYP2B6"**; other enzymes contribute; PK outcome relations "controversial" | 38966316 (review 2024) | `Established`-type enzymology; review |
| In human liver microsomes **CYP2A6, 2B6, 2C8, 2C9, 3A4** are each competent for CPA/IFA 4-hydroxylation; **2B6, 2A6, 3A4 = high-Km** forms; 4–9-fold inter-individual variation | 8242617 (1993) | `Preclinical-Cell` |
| **Ifosfamide: CYP3A4 mediates BOTH activation (4-hydroxylation) and inactivating N-dechloroethylation**; the shared enzyme "prohibits selective inhibition" | 8161344 (1994); 11503007 (2001: activation by 3A4, deactivation by 3A4 + 2B6) | `Preclinical-Cell` + `Clinical-Trial` (PK crossover, n = 16) |
| **N-dechloroethylation** (inactive, → neurotoxic chloroacetaldehyde): CYP3A4 catalyses **≥95% for CPA**, **~70% (40–90%) for IFA**, rest CYP2B6 | 10692561 (2000) | `Preclinical-Cell` |

### 2.2 Inflammation → CYP suppression in humans
| Finding | PMID | Tier / conf. |
|---|---|---|
| **Anti-IL-6R/IL-6 therapy restores CYP3A4 activity (human, RA):** tocilizumab → simvastatin AUC to **43% (1 wk) and 61% (5 wk)** of baseline, tracking CRP normalisation (n = 12); sarilumab → simvastatin AUC∞ **54.7%** (n = 19); olokizumab → midazolam exposure **−30–33%**, omeprazole −26–32% (n = 16) | 21430660; 27722854; 38984761 | `Clinical-Trial` (PK), 0.85 for direction |
| **Dose-of-inflammation dependence:** clazakizumab in kidney-transplant ABMR **without** raised IL-6/CRP had **no meaningful** CYP effect (n = 20) | 34153143 | `Clinical-Trial` — the effect scales with baseline inflammation |
| **Cancer patients:** advanced solid tumours, midazolam CL/F **33 L/h (NLR<5) vs 20 L/h (NLR≥5)**; PBPK: CYP3A4 reduced ~40% liver, ≥90% gut in high-NLR (n = 44); advanced ovarian cancer: CYP3A repressed (omeprazole sulfone/omeprazole 0.23 vs 0.49), correlating with CRP, IL-6, IL-8, TNF-α | 40186675; 31236938 | `Clinical-Trial` (PK, non-sarcoma) 0.65 |
| **In vitro:** IL-6 down-regulates mRNA of all P450s studied in human hepatocytes; **CYP2B6 mRNA responded only to IL-6 and IFN** (not TNF/IL-1/LPC); JAK1/2 inhibition reverses IL-6 repression of CYP1A2/**2B6**/3A4 (EC50 ≈1.0–1.2 µM) | 17576808; 29162613 | `Preclinical-Cell` |
| **⚠ Counter-signal in vivo for CYP2B6:** after hip surgery (acute inflammation, n = 30) CYP3A MR fell **61%**, CYP1A2 −53%, CYP2C19 −57%, **but CYP2B6 MR ROSE 120% and CYP2C9 +79%** | 33341941 | `Clinical-Trial` (PK) — **isoform-specific; the in-vitro "IL-6 lowers 2B6" does not hold in this in-vivo model** |
| FDA-database trend analysis: anti-IL-6 co-administration shifts CYP-substrate exposure **−58% to +35%**; none reported as clinically significant dose changes | 38383116 | review |
| **Direct evidence that inflammatory state alters ifosfamide/cyclophosphamide activation or outcome** | — | **None found.** PubMed queries (ifosfamide/cyclophosphamide × CRP/IL-6/inflammation × PK/activation/CYP, 50 + 30 records) returned no on-point primary study; **ClinicalTrials.gov, Embase, label/pharmacometric covariate tables NOT searched** |

### 2.3 Mechanistic direction (window-level claim about the disease, not an instruction)
- **LOWERING systemic IL-6/CRP-driven inflammation by a pharmacologic IL-6 blockade is expected to RAISE hepatic/gut CYP3A4 activity** (human, 0.85), i.e., raise ifosfamide turnover through **both** the 4-hydroxylation and the N-dechloroethylation branches. **The net on the active:toxic ratio is not determinable**: the same enzyme makes both. For **cyclophosphamide** (CYP2B6-led) the sign is **uncertain** — in-vitro IL-6 suppression vs a human in-vivo 2B6 *increase* in acute inflammation (33341941).
- **Scale:** diet-level shifts documented in v6 (IL-6 −0.42 to −1.31 pg/mL) are **orders smaller** than the anti-IL-6 biologics that produced the CYP effects, and 34153143 shows the effect needs baseline inflammation. Expected diet-level effect on activation ≈ **small to nil (0.70)**, but **no study measured it**.
- **Is the index phenotype inflamed at all?** No CRP/IL-6/NLR data exist for it (`K1` unresolved) — `UNEXAMINED`.
- **Lens call: `UNEXAMINED`** (never looked at dietary anti-inflammatory × oxazaphosphorine). **Mechanistic lean: PROTECT-ward for ifosfamide activation if inflammation were lowered, but offset by toxic-branch co-induction — confidence 0.25.** Tier `Mechanistic`; Directness P4 (non-sarcoma PK, non-oxazaphosphorine probes). Fusion-agnostic.
- *Chemo-interaction screen note (class stated as literature):* the documented ifosfamide DDI pattern with a CYP3A4 inhibitor/inducer (PMID 11503007) is the same enzyme axis; **not applied to anyone**.

---

## 3. TASK 3 — Timosaponin A-III in osteosarcoma (scan item)

**PMID 43252699 verified live** (*Front Biosci (Landmark)* 2026; doi 10.31083/FBL56297 matches; Chen Q, Yang Z … Zhao W; Journal Article, no erratum/retraction flag). **Full text read** (open access at imrpress.com).

| Item | What the paper reports | Tier |
|---|---|---|
| Cells / concentrations | **143B and KHOS** osteosarcoma lines; **1, 2, 4 µM**; **IC50 2.556 µM (143B), 2.829 µM (KHOS)**; RNA-seq on 143B at 2 µM/48 h; mechanism mainly in 143B only; no normal osteoblast/MSC control | `Preclinical-Cell` |
| In vivo | **143B CDX in female BALB/c-nu mice, n = 5/group**; **2.5, 5, 7.5 mg/kg i.p. daily × 3 wk**; slower tumour growth, no weight loss, no liver/kidney histology toxicity; **immunodeficient host, so no immune read-out**; **no plasma/tumour concentration measured** | `Preclinical-Animal` |
| Mechanism claimed | 576 DEGs; TLR/NF-κB/TNF and PI3K-AKT enriched; docking −7.1 kcal/mol + **SIP assay** (binding in lysate) to **NCF4**; ↓PI3K/AKT/p-mTOR, ↓NF-κB pathway proteins, ↓IL-1β/IL-6/IL-10/TNF-α (tumour); apoptosis ↑; cell-cycle G0/G1 shift | `Preclinical-Cell` / `Mechanistic` |
| **NCF4 and the sign of the redox effect** | **The paper does NOT establish that NCF4 up-regulation raises NOX2 ROS.** No ROS was measured; **lipid peroxidation (BODIPY C11) was unchanged; ferrostatin-1 and 3-MA did not rescue**; the authors write that whether Tim A-III "promotes activation or inhibition of NOX2 activity via NCF4 is speculative" and propose the *opposite* of ROS-generation — NCF4 overexpression may **stabilise an inactive cytosolic NCF1/NCF2 pool and prevent membrane NOX2 assembly**. **NCF4 expression was *reduced* in OS** (GSE28424), so "up" here means restoring a low gene. **My brief's premise that NCF4 ↑ = ROS-generating is therefore unsupported by this paper; sign = `UNEXAMINED` here.** | — |
| Other tumours | TAIII is **pro-oxidant in other cancers**: ROS-dependent apoptosis in prostate (PMID 40820448); **ROS-mediated DNA damage and radiosensitisation in breast** (PMID 39933562: ↑γH2AX, ATM-CHK2 activation); ferroptosis via HSP90/GPX4 degradation in NSCLC (PMID 37056925, abstract-level only tonight, title read); enhances doxorubicin/5-FU apoptosis in colon cells (PMID 36233202). Also reduces OS migration/lung metastasis in a separate osteosarcoma paper (PMID 33799345). | `Preclinical-Cell` / `Preclinical-Animal`, all non-round-cell |
| Human PK | **Not found.** PubMed (timosaponin × pharmacokinetic/bioavailability/plasma/rat/human, 30 records) returned **rat only**: plasma concentrations of 8 *Anemarrhena* saponins "all very low", t½ 4.06–9.77 h, "relatively low oral bioavailability" (PMID 36651556); TAIII is a **P-gp substrate in MDCK-MDR1 cells** (efflux ratio >2; PMID 36500651). **ClinicalTrials.gov** (`timosaponin OR Anemarrhena asphodeloides`): **5 records, all multi-herb TCM formulae** (diabetes, knee OA, heart failure, anal fistula, PCOS) — **none a TAIII trial that I could identify; formula contents not read.** Not searched: Embase, CNKI, Chinese trial registries. | — |

**Direction and transfer.** A compound that ↓TLR-PI3K-NF-κB survival signalling and (in other tumours) ↑ROS/γH2AX is **not an antioxidant and not an anti-inflammatory in the V2-prevention sense**; its OS signal is a **cytotoxic/pro-apoptotic** one. Lens vs alkylators: **UNEXAMINED** (no alkylator combination study found); mechanistic lean **PROTECT-ward** (NF-κB↓, PI3K↓, ROS↑ in breast; §5) at **confidence 0.15**; a **P-gp-substrate** note is a theoretical competition with doxorubicin/vincristine/etoposide, **not examined**. **Transfer is very weak:** osteosarcoma ≠ round-cell; 2–3 µM in vitro and i.p. mg/kg in nude mice vs **no human exposure data and low oral bioavailability in rat** (Achievability ≈ 0.05); driver-agnostic. Tier `Preclinical-Cell`; Directness P2 (sarcoma) for the OS data, P3–P4 for the ROS data. **Not recommended for any use; scan item retained as an `EXPLORING` curiosity, below the evidence floor for the confirmatory lane.**

## 4. TASK 4 — Standing entries, re-verified and lens-applied (v6 §4–§9 stand; only changes shown)

**Epidemiology vs mechanism, restated.** Every "anti-inflammatory diet lowers cancer risk" row below is **association or biomarker, outside sarcoma**: Mediterranean adherence ↔ cancer mortality RR **0.86** (0.81–0.91, I² 82%; PMID 28954418); post-diagnosis cohorts HR **0.83** (0.70–0.99; **6 cohorts, n = 6,697, colorectal-weighted**; PMID 41829977 — abstract re-read, numbers match); all-cancer-patient mortality RR **0.96** (PMID 41579434, from v6, abstract not re-read tonight). Biomarker RCT pools (IL-6 −0.42 pg/mL; PMID 24787907 / 41211687, re-read, match). **Effect sizes on existing-tumour outcomes are small; an association is not a mechanism; no sarcoma data exist** (v6 PubMed query; not re-run).
**PREDIMED (retraction handling).** NEJM 2013 **PMID 23432189 = *Retracted Publication*** (re-verified tonight: ErratumIn/RepublishedIn/RetractionIn links present). **Republication verified: PMID 29897866** (*NEJM* 2018, "Corrected and Republished Article", RepublishedFrom links to the original) — cardiovascular endpoint. The **breast-cancer PREDIMED derivative (PMID 26365989, JAMA IM 2015) carries a Published Erratum, PMID 30398520, "Protocol Deviations and Reanalyses in Derivative Studies of the PREDIMED Trial"** — I could read the erratum's *record* but **not its text** (no abstract; JAMA site blocked), and I found **no republished version**. **v6 quoted its HR 0.32 (0.13–0.79; 35 cases) without this erratum (defect, §6). Tonight I withdraw that number from use: `[VERIFY]`.**

| Entry (lens call in §7) | Change vs v6 | Sources re-read tonight |
|---|---|---|
| **IL-6 / TNF-α / IL-1β axes** | Unchanged sources. **Efficacy-arm row re-checked:** PMID 19767732 abstract shows P2RX7→NLRP3→caspase-1→IL-1β in DCs is required for "anticancer chemotherapy" efficacy in knockout hosts; **the mouse chemotherapy drug is not named in the abstract — v6's "anthracycline efficacy in mice" over-specified it** (the human *P2RX7* allele cohort is anthracycline-treated breast cancer). PMID 17704786 (TLR4/MyD88/HMGB1): chemo/RT, mice + breast-cancer TLR4 allele — matches. | 19767732; 17704786 |
| **M1/M2 and what diet can shift** | Unchanged: "M1/M2" is a marker-based shorthand (PMID 42982366); **no human trial measured diet-induced macrophage-program shifts in any tumour**; tumour-derived MIF/CSF1/IL-10/TGF-β dominate in the core. Ewing TAM prognostic value **unresolved** (41 pts, CD68⁺ poorer OS, PMID 21771572, vs 74 pts, no CD68/CD163–survival correlation, PMID 41896958 — both re-read, both match v6). | 21771572; 41896958 |
| **Omega-3 → SPMs** | **Sceptical literature verified (both abstracts re-read):** PMID **42665162** (*J Lipid Res* 2026): lipoxygenase catalysis and SPM-receptor signalling "raise serious doubt that SPMs are endogenous mediators of the resolution of inflammation"; many reports rest on LC-MS/MS "that do not meet the quality standards" or on ELISAs "that lack selectivity"; autoxidation artefacts can be misread. PMID **42264331** (validated 72-oxylipin/19-SPM UHPLC-MS/MS, LLOQ 10–100 pg/mL): **no relevant SPM in stimulated whole blood and unstimulated cells; trace in PBMC/M1/neutrophil/platelet; significant only in stimulated M2a-macrophages and neutrophil–platelet co-incubations**; low organ-specific SPM in healthy mice (note the paper's own title says it "confirms SPM formation in vitro and in vivo" — **formation is real, in specific stimulated matrices**). **The 5 human supplementation papers v6 listed were not read then; read tonight at abstract level:** all use LC-MS/MS; **baseline E/D-series SPM 0.1–0.2 nM**; 2.4 g/d n-3 for 7 days (n = 21) raised **RvE1 and the mono-hydroxy precursors (18-HEPE, 17-HDHA, 14-HDHA) "but not other SPMs"** (PMID 25187667); 4.4 g/d fish oil × 3 months in PAD (n = 24) and EPA 1/2/4 g/d × 12 wk in MDD (n = 61) report dose-dependent rises mostly of **precursors/EPA metabolites** (PMIDs 30771686, 33316626); n = 20 assay-development paper 22912397; MetS paper 26561623. **I did not audit these papers against the 2026 quality criteria**, so "supplementation raises *validated* circulating SPMs" stays **unestablished, contested** (conf 0.30). Mono-hydroxy precursors are also autoxidation-prone (the critique's point) — an inference, not tested here. | 42665162; 42264331; 25187667; 22912397; 26561623; 30771686; 33316626 |
| **Polyphenols at achievable concentration** | v6 table stands (curcumin 0.51–1.77 µM only at multi-gram trial exposure and undetectable at 0.5–8 g in healthy volunteers; EGCG ≈0.15–0.17 µM plasma; quercetin 52 nmol/L unchanged by diet; 30–960× gap to the *unverified* cell-line 5–50 µM range `[VERIFY]`). **Exposure-lowering class: quote both halves — 0.90 that the class is real (register `L-V1-POLYPHENOL-EXPOSURE-DROP`, night-2 value; v6 and the checklist file still carry the earlier 0.85/0.20), ~0.10 or below that it transfers to the IV backbone.** Anchor re-read: PMID 43009441 (pazopanib AUC GMR 0.53 [0.41–0.68], Cmax 0.44, t½ 1.12; n = 14–15; single-dose). **Not an instruction about anyone's intake.** | 43009441 |
| **Mediterranean pattern vs isolated compounds** | Pattern-level benefit does **not** transfer to supplements; ATBC/CARET/SELECT remain the V2 lead's warning. Lens: `UNEXAMINED` for alkylator response (no chemotherapy-setting trial read). | 28954418; 41829977 |
| **Interaction screen (checklist classes 1–9)** | Omega-3: CYP3A4/P-gp none found (v6 PubMed query; DrugBank/label not accessed); **class 9 analogue — a host-circuit mechanism neither CYP nor transport nor chemistry (PIFA/GPR120/LPC) that no checklist axis covers: proposed 10th axis "host-signalling antagonism of the DNA-damage response" → `.claude/` is read-only for me; flagged to parent.** EGCG: class 9 documented. Timosaponin: P-gp substrate (cell). Fish oil class 7 (bleeding) `[VERIFY]`, not re-sourced. | — |

---

## 5. TASK 5 — NF-κB as a chemoresistance pathway: does inhibition point to PROTECT?

**Mechanism (primary papers verified, abstracts read).** Genotoxic stress → **PARP-1 PAR-dependent signalosome** assembles IKKγ/NEMO, PIASy and ATM → NEMO SUMOylation (PMID 19917246); **ATM → TRAF6/cIAP1 → TAK1** and **ELKS-ubiquitin** routes converge on IKK (PMIDs 20932475; 20932476) → NF-κB-dependent resistance to apoptosis. Further: **IKKα–NEMO–ATM at chromatin promotes NHEJ repair; "inhibition of IKKα enhances the efficacy of cancer therapy based on inducing DNA damage"** (PMID 40067909, *Sci Signal* 2025). `Preclinical-Cell` (non-sarcoma lines), 0.75 for the pathway. **Direction: NF-κB/IKK inhibition would mechanistically move toward PROTECT (enhance) the DNA-damaging response, not blunt it.**

**Where it is not monotonic (disconfirmation searched):** with **extensive** damage ATM–NEMO drives a **TNF-α feed-forward loop → RIP1 → caspase-8 pro-apoptotic** programme (PMID 21458669, *Cell* 2011) — NF-κB machinery contributes to death at high damage, so blanket inhibition could in principle blunt that arm. `Preclinical-Cell`. Net sign for an alkylator-sensitive phenotype: **PROTECT-ward, 0.35.**

**Ewing / round-cell data (searched: 60 PubMed records; none tests NF-κB inhibition × an alkylator):**
| Finding | PMID | Reading |
|---|---|---|
| **Basal NF-κB activity very low** in Ewing cells; inducible by TNF; **EWS-FLI1 impairs TNF-induced NF-κB transcription** (p65 interaction) | 20691659 | **P1, EWSR1::FLI1-class driver only** — not claimed for D1–D5 |
| IκBα-super-repressor in EW7 cells: no in-vitro growth change, **lost tumorigenicity in nude mice** and gained TNF-induced apoptosis | 11857407 | `Preclinical-Animal`, NF-κB = survival signal in vivo, not DNA-damage-specific |
| NF-κB blocks TNFα-induced oxidative apoptosis via thioredoxin + MnSOD | 15581626 | `Preclinical-Cell` |
| **BAY 11-7082 kills ESFT cells by NF-κB-independent mechanisms**; NF-κB knockdown did not kill under normal growth | 18471963 | ⚠ Pharmacologic "NF-κB inhibitors" are **unreliable readouts** of NF-κB; any dietary compound called an NF-κB inhibitor inherits that caveat |
| Proteasome inhibition (blocks NF-κB activation but pleiotropic): bortezomib IC50 20–50 nM in 5 ESFT lines (18223318); MG132 + etoposide additive/synergistic in all Ewing lines tested (29970520); **bortezomib phase II in metastatic sarcomas inactive** (1 PR/21, Ewing arm closed for low accrual; 15739208) | as listed | not an NF-κB-specific test |
| **Pro-inflammatory NF-κB, STAT3, cGAS-IFN-I programmes in Ewing driven by endogenous retroelements; RT inhibitors reduce NF-κB signalling and cytokines** | 42479486 (*Cell Rep* 2026) | EWS::FLI1-linked; tumour-cell-intrinsic inflammation — a **state-1** source independent of host diet |
| Mouse, non-sarcoma, **metronomic cyclophosphamide + NF-κB-lowering agent** (parthenolide, LLC; metformin, Ehrlich) improved tumour control | 39071467; 42836835 | `Preclinical-Animal`, direction **PROTECT-ward**, parthenolide is multi-target (NF-κB + STAT3) — weak |
| Tumour-free-rodent cyclophosphamide organ-toxicity papers pairing NF-κB-lowering agents with *protection of normal tissue* are numerous (dozens in the PubMed hit list) | not cited individually | **Different compartment (host toxicity, no tumour efficacy arm)** — cannot be read as PROTECT or BLUNT of tumour response |

**Tier: `Mechanistic` (stays); Ewing/round-cell data = none on the question; confidence 0.35; Directness P4 for the DNA-damage link, P1 only for the EWS-FLI1–NF-κB observation.** `UNEXAMINED`: any D1–D5-specific NF-κB state; CIC-DUX4 NF-κB data (none retrieved).

---

## 6. TASK 6 — Live re-verification of the identifiers carried from `v6/`

73 identifiers (v6 §15 bibliography + the 5 SPM papers) fetched together from NCBI `efetch` on 2026-12-30.
**Result: 0 PMIDs failed to resolve; 0 resolve to the wrong paper (title, journal, year all match v6's description); 1 correctly flagged retraction (23432189); 2 content/attribution defects (below); 1 new post-v6 erratum observed; 1 framing note. DEFECT COUNT = 2 (not zero).**

| Identifier (selection of the ones that matter) | What it is | Live Y/N | Says what v6 cited it for Y/N |
|---|---|---|---|
| 43009441 | GTE ↓ pazopanib exposure, *CPT* 2026 | Y | **Y** (GMR 0.44/0.53/0.57/1.12 exact) |
| 23432189 | PREDIMED NEJM 2013 | Y — **Retracted Publication** | v6 flagged correctly |
| 29897866 | PREDIMED NEJM 2018, Corrected & Republished | Y | Y |
| **26365989** | PREDIMED breast, JAMA IM 2015 | Y — **carries Published Erratum PMID 30398520** | **N — defect #1: erratum omitted; HR 0.32 withdrawn from use tonight** |
| **19767732** | NLRP3/IL-1β in DCs, *Nat Med* 2009 | Y | **N — defect #2:** abstract does not name the mouse chemotherapy; "anthracycline" is attached only to the human cohort (full text not read) |
| 17704786 | TLR4/HMGB1, *Nat Med* 2007 | Y | Y |
| 29097494 | Routy 2018 (host-layer correction) | Y — **now carries Published Erratum, *Science* 2026-11-05, PMID 42986980** (title only; content not read) | Y; erratum is new information, not a v6 defect |
| 42264331 / 42665162 | SPM validated-assay / critical review | Y / Y | Y (framing note: 42264331's title and conclusion emphasise that SPM formation **is** confirmed in stimulated M2a-macrophages and neutrophil–platelet systems; v6's counter-evidence use is accurate for human whole blood) |
| 24787907; 41211687; 34606391; 36804260; 33232407; 32790827 | biomarker meta-analyses | Y | **Y** (IL-6 −0.42; hs-CRP −0.98; omega-3-on-chemo IL-6 −1.25, AE RR 0.72; curcumin TNF −3.48, IL-1β ns; low-n6/n3 SMDs; EPA≈DHA) |
| 42820668; 34969280; 29033609 | GPS/mGPS (Ewing/STS) | Y | Y (HR 2.67/2.31; n = 493, 41%) — 29033609 abstract not re-read |
| 21771572; 41896958; 17431126; 20691659; 42925917 | TAM ×2; DHA–GPx-4; EWS-FLI1–NF-κB; CD44-high Ewing | Y | **Y** (all abstracts re-read; 17431126 "at least 50% in all six lines" + vitamin-E reversal ✓) |
| remaining ≈50 (curcumin/EGCG/quercetin PK, OATP set, bortezomib–polyphenol, SLFN11, DUX4, IL-6 Ewing/STS, MIF, mesh meta-analyses, NLR) | — | **Y** (title/journal/year match) | **title-level only tonight** — not re-read in full; carried at v6 confidence |
| PMID 40986513 | Ewing spatial profiling, *Clin Cancer Res* 2025 | Y | title only — `[VERIFY]` stands |

**Retracted/flagged records not cited:** none newly encountered in tonight's lookups besides the above.

---

## 7. Every entry — alkylator-response lens call (ifosfamide / cyclophosphamide)

`BLUNT` = HAZARD. Conf = confidence in the **call as a statement about this phenotype** (Directness-weighted), not in the underlying observation. "Tier" per `sarcoma-contract`. All: `None direct` in CIC-DUX4; all fusion-agnostic host/pharmacology unless noted.

| # | Entry | Call | Conf | Tier | Basis (one line) |
|---|---|---|---|---|---|
| 1 | **Fish oil / fatty fish carrying 16:4(n-3)** (bulk DDR) | **BLUNT (hazard)** | **0.85 real in models; 0.20 transfers** | Preclinical-Animal | Cisplatin only; GPR120→splenic macrophage→LPC→↓γH2AX; no alkylator tested; human NSCLC pilot null |
| 2 | **Purified EPA/DHA** (assayed 16:4-free) | **UNEXAMINED** in sarcoma (non-sarcoma: no interference / EPA enhanced CPA in MAC16 mice) | 0.25 | Preclinical-Animal / Cell | 15523890; 33678115; algae oil can carry 16:4 (30460390) |
| 3 | Omega-3 as biomarker-level anti-inflammatory | **UNEXAMINED** | — | Clinical-Trial (biomarker) | No study measured alkylator response under it |
| 4 | **FH-2** membrane n-3 → GPX4-dependent persister sensitisation (reservoir) | **PROTECT-ward for reservoir (Theoretical); confounded by #1** | 0.20 | Theoretical | 17431126; needs 16:4-free input |
| 5 | **Lowering systemic IL-6/CRP → CYP3A4/2B6 activity** | **UNEXAMINED** (mechanism direction stated: CYP3A4 ↑ under anti-IL-6; ifosfamide active:toxic net indeterminate; CPA sign uncertain) | 0.25 | Mechanistic / Clinical-Trial (CYP probes) | 21430660; 27722854; 38984761; 33341941 |
| 6 | Diet-level anti-inflammatory shift on activation | **UNEXAMINED** (expected ≈small; unmeasured) | 0.70 that effect ≈ nil | Mechanistic | Scale: 0.4–1.3 pg/mL vs anti-IL-6 biologics; 34153143 |
| 7 | **Timosaponin A-III** | **UNEXAMINED** (lean PROTECT-ward) | 0.15 | Preclinical-Cell / Animal (OS) | NF-κB/PI3K ↓; ROS sign unmeasured in OS; no human PK |
| 8 | NF-κB/IKK **inhibition** (general) | **PROTECT-ward** | 0.35 | Mechanistic | 19917246; 20932475/6; 40067909; non-monotonic 21458669; no Ewing alkylator data |
| 9 | IL-6/STAT3 axis (diet-level) | **UNEXAMINED** | — | Clinical-Trial (biomarker) / Preclinical-Cell | Tumour-cell STAT3 not reachable by diet at human exposure (v6) |
| 10 | TNF-α axis | **UNEXAMINED** | — | same | EWS-FLI1-contingent in tumour cells (20691659) |
| 11 | IL-1β/NLRP3 axis | **UNEXAMINED** for alkylators (efficacy arm shown for unnamed mouse chemo, 19767732; diet barely moves IL-1β) | 0.30 | Preclinical-Animal | Anthracycline attribution corrected |
| 12 | M1/M2 / macrophage programmes by diet | **UNEXAMINED** | — | Mechanistic | No human diet–macrophage-program trial; Ewing TAM prognosis unresolved |
| 13 | **SPMs (resolvins/maresins)** from omega-3 | **UNEXAMINED** (measurement contested) | 0.30 validity | Mechanistic | 42665162; 42264331; 25187667 |
| 14 | **EGCG / green tea (extract-level)** | **BLUNT** for *orally dosed* agents (class real 0.90); **~0.10 or below** transfer to IV backbone; **oral CPA/etoposide = UNEXAMINED** | 0.90 / ≤0.10 | Clinical-Trial (PK, healthy) | 43009441 + 6 further human PK studies (register); OATP absorption mechanism |
| 15 | Curcumin (supplement-level) | **UNEXAMINED** | — | Clinical-Trial (biomarker) | Tumour-free mouse doxorubicin cardioprotection only (39204450); TLR4 arm unexamined |
| 16 | Quercetin (food-level) | **UNEXAMINED** | — | Preclinical-Cell | Plasma unchanged by diet (12209378) |
| 17 | Resveratrol, thymoquinone, 6-gingerol | **UNEXAMINED** (human PK not searched) | — | — | Era-A numbers unsourced |
| 18 | Mediterranean pattern | **UNEXAMINED** | — | Dietary-Observational / Clinical-Trial (biomarker) | RR 0.86 / HR 0.83 / RR 0.96; outside sarcoma; PREDIMED breast HR withdrawn |
| 19 | Systemic-inflammation marker (NLR/CRP/mGPS) | **UNEXAMINED** (a marker, not an intervention) | — | Clinical (prognostic) | Not self-interpreting (v6 §10) |
| 20 | Anti-IL-6/JAK pharmacology (comparator, not dietary) | **UNEXAMINED** for alkylator response | — | Clinical-Trial (CYP PK) | Raises CYP3A4; no sarcoma/alkylator study |

## 8. Forward Hypotheses (new tonight; FH-1…FH-4 of night 16 stand — FH-2 amended in §1.4)

**[Forward Hypothesis FH-5] The 16:4(n-3) content of an omega-3 source — not its EPA/DHA content — determines whether it blunts the alkylator-induced DNA-damage response.**
- *Statement:* in a splenic-macrophage-competent tumour-bearing mouse, **16:4(n-3)-free EPA/DHA** leaves cyclophosphamide/ifosfamide(-equivalent mafosfamide-primed or prodrug-activated) tumour γH2AX and regression unchanged, whereas **16:4(n-3) at the 25 nM-class** reproduces the cisplatin result (↓γH2AX, ↓regression) via GPR120.
- *Basis:* 25387467, 28183801, 26181186, 30460390; the mechanism is DNA-damage-agnostic (↓γH2AX at unchanged adducts). `Theoretical`, conf **0.20** that an oxazaphosphorine is affected.
- *Test:* C26/LLC (and an Ewing-proxy xenograft with human-compatible host spleen biology is not available — note limit) ± {cisplatin positive control, cyclophosphamide, ifosfamide} ± {16:4(n-3), 16:4-assayed-free EPA/DHA, GPR120 antagonist AH-7614 (used in 28183801), splenectomy / clodronate}. Read-out: tumour volume, γH2AX, LPC(24:1). **Falsifier:** no loss of alkylator efficacy under 16:4 at doses that blunt cisplatin → the host-circuit is platinum-specific. Not yet tested because the PIFA literature was framed around platinum and one lab.

**[Forward Hypothesis FH-6] Oxazaphosphorines do not trigger endogenous PIFA release; platinum does — so the PIFA hazard for this phenotype is *exogenous-only*.**
- *Statement:* MSCs exposed to 4-hydroxycyclophosphamide/mafosfamide or ifosfamide release neither KHT/12-S-HHT nor 16:4(n-3) (COX-1/TXAS-dependent), whereas cisplatin does.
- *Basis:* 21907927 (platinum-triggered, COX-1/TXAS-dependent; abstract), 29574584 (indomethacin lowers 12-S-HHT, not 16:4). `Theoretical`, conf 0.55 that oxazaphosphorines do not. *Test:* MSC conditioned-medium lipidomics (LC-MS/MS, assay of 23502461) after cisplatin vs 4-OH-CPA vs mafosfamide vs ifosfamide-activated microsomes. **Falsifier:** any oxazaphosphorine raises KHT or 16:4(n-3) above vehicle.

**[Forward Hypothesis FH-7] In an inflamed host, the ifosfamide active:neurotoxic-metabolite ratio shifts with IL-6 status because CYP3A4 makes both branches while CYP2B6 does not respond like CYP3A4.**
- *Statement:* IL-6 neutralisation/low baseline CRP raises 4-hydroxylation and N-dechloroethylation proportionally (ratio stable), whereas CYP2B6-weighted activation (cyclophosphamide) moves differently (33341941: 2B6 up in acute inflammation).
- *Basis:* 8161344; 10692561; 17576808; 33341941; 21430660. `Theoretical`, conf 0.30. *Test:* an observational PK cohort of patients receiving each agent for other indications (e.g., autoimmune cyclophosphamide patients with and without anti-IL-6), measuring 4-OH-metabolite and dechloroethylated metabolites against baseline CRP/IL-6 and a CYP probe cocktail. **Falsifier:** metabolite ratios independent of CRP/IL-6 strata.

**[Forward Hypothesis FH-8] NF-κB inhibition enhances an alkylator response in Ewing-proxy cells only when basal NF-κB is not already EWS-FLI1-repressed.**
- *Statement:* IKKα/NEMO inhibition (genetic, not BAY 11-7082-class small molecules) sensitises to 4-OH-cyclophosphamide/mafosfamide in cells with intact TNF-inducible NF-κB, and has **no** effect in EWS-FLI1-dominant lines where TNF-induced NF-κB is impaired.
- *Basis:* 20691659; 40067909; 18471963; 11857407. `Theoretical`, conf 0.30. *Test:* Ewing lines ± EWS-FLI1 knockdown × IKKα/NEMO CRISPR × mafosfamide; γH2AX resolution and apoptosis; **separate D1-type (CIC-DUX4, 3 lines, 2 patients) from Ewing lines — DepMap CRISPR n = 0 for CIC.** **Falsifier:** sensitisation unrelated to EWS-FLI1 status.

## 9. What I Could Not Establish (and what was / was not searched)
1. **Whether any oxazaphosphorine/alkylator is blunted by PIFAs.** Roodhart 2011's drug panel unreadable (cell.com/ScienceDirect 403, JAMA 403, Cloudflare); Daenen 2015 full text unread (abstract only). A secondary review lists oxaliplatin/5-FU/irinotecan `[VERIFY]`. **UNEXAMINED, not UNSUPPORTED.**
2. **Whether purified EPA/DHA reproduce the effect** — not stated in what I read; only non-sarcoma reports of no interference (15523890, 33678115). I did not search the PIFA supplementary data.
3. **Independent replication** — none found in PubMed (≤60 records); Embase, bioRxiv, Google Scholar not searched. **Human outcome data** limited to one n = 21 pilot; DHA-WIN (n = 49, PMID 40490846) reports no incremental benefit and no adverse effects on Ki-67/pCR/3-yr survival but is a different question (4.4 g/d DHA from algae TAG; 16:4 content unreported; the chemotherapy regimen not stated in the abstract).
4. **Direct inflammation × ifosfamide/cyclophosphamide PK or outcome data** — none found; label, population-PK covariate tables, ClinicalTrials.gov, Embase not searched. **No CRP/IL-6/NLR on the index phenotype (K1, unresolved).**
5. **Timosaponin A-III:** human PK absent; NCF4–NOX2 sign unmeasured; Embase/CNKI/Chinese registries not searched; **the claim that NCF4↑ is ROS-generating is not supported by the paper it comes from.**
6. **NF-κB × alkylator in any round-cell sarcoma** — none found; CIC-DUX4 NF-κB data none retrieved.
7. **Erratum text of PMID 30398520 (PREDIMED reanalysis) and of 42986980 (Routy erratum)** — records seen, text unread.
8. **mRNA inflammatory-context input — `UNEXAMINED`** (§0). **Perishable regulatory status:** none claimed; IL-6/JAK agents' sarcoma status not examined.
9. **Red-team (one pass).** *Load-bearing assumption:* that the cisplatin PIFA mechanism is DNA-damage-agnostic enough to reach an oxazaphosphorine — if wrong, entry #1's transfer falls toward 0.05 and it becomes a *platinum-specific* note. *Disconfirmation searched:* NSCLC null pilot, MAC16 EPA-potentiates-CPA, DHA-WIN no-harm — all reported, none sarcoma or alkylator-sarcoma specific. *Alternative outside V2:* the persister reservoir is a V1/V3 question (GPX4) — FH-2 stays cross-lane. *Flip test:* if the platinum-only reading holds, #1 downgrades to `UNEXAMINED` for alkylators; entry tagged **assumption-contingent**. *Steer audit:* the brief supplied author/journal/year and the BLUNT framing; I **tested** it — matches on three papers, **not** on "alkylator tested" and **not** on "NCF4 = ROS-generating".
10. **Grounding.** `openmed_ner.py --team v2-anti-inflammatory` exit 0; 43 entities submitted one per line first yielded **merged multi-entity spans (8 hits, unusable)**; re-run with ` ; ` separators recognised **36 chemicals and 5 diseases (41/43)**; **not recognised: tocilizumab, sarilumab** (biologics; chemical model, expected). **No gene/cytokine entities submitted** (this team has no gene model). Grounding is not fact-checking. Files: `entities-anti-inflammatory.txt`, `grounding-anti-inflammatory.tsv`.

## 10. Atypical-case / driver-contingency
Fusion-agnostic (host/pharmacology, full weight): #1–#3, #5–#6, #9–#20. **Driver-contingent:** tumour-cell NF-κB readout (EWS-FLI1, #8/FH-8) — **an EWSR1::FLI1-class statement, not established for D1–D5**; IFN/MHC-I-dependent tumour-cell arms (DUX4-CTD fusions blunt them; v6 §3). No DepMap claim made tonight, so ADR-0029/0031/0033 are not triggered.

## 11. Bibliography (every PMID below returned by NCBI E-utilities this session)
21907927 · 26181186 · 25387467 · 28183801 · 33183547 · 29574584 · 30460390 · 23502461 · 15523890 · 33678115 · 40490846 · 29971573 · 39624081 · 38966316 · 8242617 · 8161344 · 11503007 · 10692561 · 25934575 · 21430660 · 27722854 · 38984761 · 34153143 · 40186675 · 31236938 · 17576808 · 29162613 · 33341941 · 38383116 · 43252699 · 40820448 · 39933562 · 37056925 · 36233202 · 33799345 · 36651556 · 36500651 · 19917246 · 20932475 · 20932476 · 40067909 · 21458669 · 11857407 · 15581626 · 18471963 · 18223318 · 29970520 · 15739208 · 42479486 · 39071467 · 42836835 · 30398520 · 42986980 · 25187667 · 22912397 · 26561623 · 30771686 · 33316626 · plus the 73-ID night-16 set re-fetched in §6 (incl. 23432189 retracted; 29897866 republication). Scratch: `/tmp/n19ai/` (not in repo).
Also read live: ClinicalTrials.gov (`timosaponin OR Anemarrhena asphodeloides`, 5 hits, accessed 2026-12-30).

*Research-simulation note, not medical advice. Describes published pharmacology and the framework's weighting of evidence; not a recommendation to start, stop, modify, time, avoid or substitute any food, supplement, drug or treatment for anyone.*
