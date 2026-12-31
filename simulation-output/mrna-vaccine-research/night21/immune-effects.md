# mrna-immune-effects — Night 21 (2026-12-31)

**One-line summary.** Four items for the mRNA Vaccine Research Team: **(1)** whether BNT122 / autogene cevumeran or mRNA-4157 / intismeran autogene contains a PEG-lipid, searched **beyond PubMed** (it is **not stated in any document I could reach for either product**; the sponsor-side evidence points to **a PEG-lipid probably being present in mRNA-4157 and probably absent in BNT122**); **(2)** FAP as a stromal delivery route (a **coverage gap in the CIC branch** and **weak, mixed, case-level** in Ewing); **(3)** vaccine → chemotherapy, direction B, widened one notch (still nothing for an alkylator endpoint); **(4)** two perishable regulatory tags closed live. **Deliberately excluded:** anything about any individual's vaccination, regimen, timing or tumour, in either direction; trial eligibility is used only to say which disease a trial enrols; no investigator was contacted and no eligibility-matching tool was used (`SCOPE.md`).

**Confidence (whole output): medium.** The regulatory identities (Comirnaty, Spikevax, the afami-cel status, the lete-cel "not approved" status) are read from regulatory documents and are high; the headline Task 1 answer is **an absence in the documents I could reach plus an inference from sponsor language**, which is medium at best, and the FAP and direction-B answers are coverage statements, not findings.

> **Scope.** `SCOPE.md` read first; it is normative and nothing here waives its five boundaries. Quantities quoted from cohorts are how those studies defined exposure, not timing statements. The sentence "mRNA-1273 produces larger anti-PEG boosts than BNT162b2" is a **population-level** statement about product classes and says nothing about any person's exposure history. Where a reader's question is about a real person's vaccination, medications or schedule, the answer is the treating oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing and the authority to act.

---

## TASK 1 — The PEG-lipid question

### 1.0 Answer, leading with it

| Item | PEG-lipid in the product? | Particle class | Route | How I know |
|---|---|---|---|---|
| **BNT122 / autogene cevumeran** (RO7198457) | **Not stated in any document I could reach.** Probability it contains one: **~0.10**. The only composition named for BioNTech's RNA-LPX platform is **DOTMA/DOPE cationic liposomes**, with **zero "PEG" strings** in the text I could read | **RNA-lipoplex (RNA-LPX)**, uridine mRNA, **not** an ionizable-lipid LNP | **Intravenous** | Nature Medicine full text (PMID 39762422) + ClinicalTrials.gov records, `Established` for class and route; **composition `[VERIFY]`** |
| **mRNA-4157 / intismeran autogene** (V940) | **Not stated in any document I could reach.** Probability it contains one: **~0.75**. Sponsor poster says the LNP is **"similar to the previously described Spikevax LNP"**, and Spikevax contains **PEG2000-DMG** (regulatory source below) | **Ionizable-lipid LNP** | **Intramuscular** | Moderna/Merck SMR 2025 poster + ClinicalTrials.gov, `Established` for route; **PEG-lipid presence is an inference, `[VERIFY]`** |
| **BNT162b2 / Comirnaty** | **Yes: ALC-0159**, `2-[(polyethylene glycol)-2000]-N,N-ditetradecylacetamide`, with ionizable lipid ALC-0315, DSPC, cholesterol | LNP | IM | EMA SmPC §6.1, read live from the EMA product-information PDF, 2026-12-31. `Established` |
| **mRNA-1273 / Spikevax** | **Yes: PEG2000-DMG**, `1,2-dimyristoyl-rac-glycero-3-methoxypolyethylene glycol-2000`, with SM-102, cholesterol, DSPC | LNP | IM | EMA SmPC §6.1, same date. `Established` |

⚠ **Correction to the brief's wording.** The task text called ALC-0159 "PEG2000-DMG-type". **It is not**: ALC-0159 is a **PEG2000-conjugated ditetradecylacetamide** (an amide, two C14 chains), whereas PEG2000-DMG is a **glycerol dimyristoyl ester**. Both are PEG-2000 lipids, but they are **different molecules**, and the one that is *literally* PEG2000-DMG is **Spikevax's**. Both EMA documents' "date of revision of the text" line was **blank in the extracted text**; the documents are the current EMA PDF as served on 2026-12-31.

### 1.1 Every source searched, and what it returned (ADR-0026, access date 2026-12-31 for all)

| # | Source | Product | Result |
|---|---|---|---|
| 1 | **PubMed** (this session; night 19 had searched only this) — PMID **39762422** abstract; PMID **27281205** (Kranz 2016) and **27700619** (Grabbe 2016) abstracts | BNT122 | Abstracts confirm **lipoplex, intravenous, DC-targeting by net charge "without … molecular ligands"**; **none states a lipid composition** |
| 2 | **Nature Medicine 2025 full text** (Lopez et al., PMID 39762422, doi 10.1038/s41591-024-03334-7), Methods + body, text-extracted | BNT122 | *"Net cationic charge liposomes, manufactured using an adopted proprietary protocol [Grabbe 2016; Batzri & Korn 1973], were mixed with RNAs to form RNA–LPXs."* **The composition is called proprietary; no lipid is named; zero hits for "PEG", "DOTMA" or "DOPE" in the extracted text.** Route: *"The RNA–LPX is intravenously administered to target DCs…"* |
| 3 | **Kranz 2016, *Nature*** (PMID 27281205), author-copy PDF text-extracted | BNT122 platform (**preclinical**, not the clinical lot) | *"Cationic liposomes composed of the broadly used lipids DOTMA and DOPE formed colloidally stable nanoparticulate RNA-LPX"*; **zero "PEG" hits**. ⚠ The copy I could read did not clearly include the Methods, so **"no PEG" is for the text I had, not a confirmed formulation statement** |
| 4 | **ClinicalTrials.gov API v2** records **NCT03289962**, **NCT04486378** (RO7198457) | BNT122 | **No attached protocol/SAP** (`largeDocs` empty); no lipid/PEG text; route **IV** |
| 5 | **ClinicalTrials.gov API v2** records **NCT03313778**, **NCT05933577** | mRNA-4157 | **No attached protocol/SAP**; no lipid/PEG text; route **IM** |
| 6 | **Moderna/Merck poster, SMR 2025** ("Intismeran Autogene: the End-to-End Process…"; Ojalvo et al.), PDF text-extracted | mRNA-4157 | *"…encapsulated in lipid nanoparticles (LNPs; similar to the previously described Spikevax LNP⁶)"*; 9 IM doses. Its footnote 6 is *Hassett KJ et al., Mol Ther Nucleic Acids 2024;35(1):102083* = **PMID 38161733**, whose **abstract names no lipid** ("our vaccine"). **A conference poster, not peer-reviewed; the lipids are not named** |
| 7 | **Moderna poster, SITC 2023** (Gainor et al.), PDF text-extracted | mRNA-4157 | *"Encapsulated in a **novel** lipid nanoparticle and delivered intramuscularly."* **No lipid named.** ⚠ "novel" sits in mild tension with "similar to Spikevax" and is the main reason I stay at 0.75 and not higher |
| 8 | **Merck/Moderna INTerpath Clinical Program Backgrounder** (Aug 2026 PDF), text-extracted | mRNA-4157 | **No formulation text at all** (no hits for lipid/LNP/PEG) |
| 9 | **Patent WO2020097291A1** ("RNA cancer vaccines", ModernaTX, pub. 2020-05-14), Google Patents page | mRNA-4157 *family-level only* | Embodiments with *"about 0.5–15% PEG-modified lipid"* and *"the PEG lipid is PEG-DMG"*. ⚠ **The patent never names mRNA-4157**, so this is **a platform template, not a product statement** |
| 10 | **EMA EPAR / SmPC §6.1** — Comirnaty and Spikevax | comparators | **Read; see table above** |
| 11 | **FDA CBER "Approved Cellular and Gene Therapy Products" page / DailyMed** | both | **Neither BNT122 nor mRNA-4157 is an approved product**, so **no FDA review document or Summary Basis exists to read**. A **BLA for intismeran + pembrolizumab (adjuvant, resected stage IIB–IV melanoma) was accepted with priority review, PDUFA 2027-06-28** — **OncLive, 2026-12-22, citing a Merck news release I did not read** (`[VERIFY]` against the primary release). **A future FDA review package for mRNA-4157 is the most likely place this gets answered** |
| 12 | **EMA** | both | **No marketing-authorisation application found** for either (web search of EMA documents; I did not query the EMA medicines database directly). So **no EPAR exists to read** |

**NOT searched, named so the stall is honest:** TGA and Health Canada documents (no approval expected, not queried); WIPO Patentscope for BioNTech RNA-LPX patents and for any patent that names mRNA-4157 or V940; the **Supplementary Information / protocol of PMID 39762422**; the Roche/Genentech investigator brochure (non-public); Hassett 2024 full text; EU CTIS. **"Not stated in any document I could reach" is the complete answer; it is not "no such document exists."**

### 1.2 Consequence for the standing 0.10

Night 17's figures are re-read from the abstract this session (PMID **35758934**, ACS Nano 2022): anti-PEG IgG boosted **1.78-fold (BNT162b2)** vs **13.1-fold (mRNA-1273)**; IgM **2.64-fold** vs **68.5-fold**. **The ">6-month durable elevation for mRNA-1273 only" clause is not in that abstract**; it is carried from night 17 and stays carried, `[VERIFY]` against the full text. The only mechanism evidence for constraint (PMID **40339658**, *J Control Release* 2025) is **mouse, passive anti-PEG IgM**: **markedly diminished hepatic translation, only a minor effect at the intramuscular injection site.**

**The finding splits the standing claim in two, and the two halves move in opposite directions:**

| Product class | Particle / route | Does anti-PEG evidence apply? | Direction |
|---|---|---|---|
| **IV RNA-lipoplex (BNT122-class)** | no PEG-lipid evidenced; IV; DOTMA/DOPE | **Mismatched on species *and* particle** (as night 19 said, now with a full-text basis for the particle half, not just an abstract) | **Down**: ≈ **0.03–0.05** that anti-PEG constrains it |
| **IM ionizable-lipid LNP (mRNA-4157-class)** | probable PEG2000-DMG-type lipid; **IM, the same route as the mouse study** | **Mismatched on species only.** The particle-class discount that made night 19 call 0.10 "if anything generous" **does not survive for this product**. But the mouse result at the **IM site is "only minor"** and the marked effect is hepatic, which is not the priming compartment | **Not down**: ≈ **0.10**, held |

**Net for the pooled claim (anti-PEG immunity measurably constrains a later LNP-delivered therapeutic mRNA product in humans): 0.10 stands, unmoved as a pooled number, but the reason changes.** Night 19's *"class-mismatched twice over … 0.10 if anything generous"* **must be retracted for the mRNA-4157 class** and kept for the BNT122 class. If mRNA-4157 uses a Spikevax-class LNP, the **mRNA-1273 boost magnitudes (13.1 / 68.5-fold)**, not the BNT162b2 ones, are the relevant population-level analogue. **No human study of anti-PEG immunity and a later therapeutic mRNA product was located** (`UNEXAMINED` in humans beyond PubMed + the sources above). Evidence tier for the constraint: **`Preclinical-Animal` (mouse, IM and hepatic)**; confidence 0.10 (≈0.04 lipoplex class / ≈0.10 IM-LNP class).

⚠ This is a **mechanism-and-class** statement. It does not say, and cannot be used to say, whether any person's prior vaccination has any bearing on any person's tumour or any later product.

---

## TASK 2 — FAP as a stromal delivery route

**PMID 43253297** (*Clin Nucl Med* 2026; doi 10.1097/RLU.0000000000006808), abstract fetched live: **2 heavily pretreated patients with metastatic cardiac sarcoma**, [68Ga]Ga-3BP-3940 PET/CT showing intense uptake in the cardiac/pericardial mass and metastases; both then received FAP-directed radioligand therapy (177Lu, and a 177Lu+225Ac "TANDEM" approach). **No outcome data in the abstract.** **A case report in a different entity; `Mechanistic` (human imaging, n = 2); it has no standing for round-cell sarcoma.**

### 2.1 Does FAP have any documented basis in round-cell sarcoma stroma?

**Named searches (PubMed, fetched live):** FAP / FAPI / fibroblast activation protein × (Ewing | round cell | small round cell | CIC-DUX4 | CIC-rearranged) → 14 hits; × (PET | IHC) × sarcoma × histotype → 25; × Ewing family → 9; × FAPI tracers × sarcoma × (Ewing | RMS | round cell | pediatric) → 18; × (CIC-DUX4 | CIC-rearranged | undifferentiated round cell | Ewing-like | BCOR) → 7 (**none FAP-relevant**).

| Branch | What exists | `n_patients` / `n_lines` | Assay | Labelling resource | Read |
|---|---|---|---|---|---|
| **CIC-rearranged / CIC-DUX4** | **Nothing located.** The CIC-specific search returned only unrelated BCOR/CIC fusion papers | **0 / 0** | none | none | **`UNEXAMINED` in the literature I could reach** (coverage gap, not a null). **RNA-level FAP in CIC-DUX4 tumours was not queried tonight** — the on-disk expression sets were not opened; that is a real, cheap, unsearched route |
| **Ewing family, IHC** | **PMID 19817894** (*Histopathology* 2009): FAP IHC on pre-fixed frozen sections was **"negative in Ewing's sarcomas and rhabdomyosarcomas"**, positive in myofibroblastic sarcoma, osteosarcoma fibroblastic component and MFH; RT-PCR found FAP mRNA in all tissues | 25 malignant + 13 benign tumours across **all** histotypes; **the Ewing count is not in the abstract** `[VERIFY]` | IHC (clone not in abstract) + RT-PCR (bulk) | histopathological diagnosis; **no fusion confirmation stated in the abstract** | ⚠ **Ambiguous on the question that matters**: "negative" is about the *tumour cells*; the abstract does not say whether the **stroma** stained. Bulk RT-PCR positivity is compatible with stromal FAP. `Mechanistic` (human tissue expression; the word "human" does not promote it), **confidence 0.4 that Ewing tumour cells are FAP-negative, no read on stroma** |
| **Ewing family, FAPI-PET (case reports, 2025–26)** | **42912546** (n = 2, 99mTc-FAPI-46 SPECT: high contrast); **42710081** (n = 1, 68Ga-FAPI-04: "avid"); **42710080** (n = 1, 177Lu-FAP-2286 + reduced-dose ifosfamide/epirubicin: "marked metabolic response", 2-month follow-up); **39601075** (n = 1, nasal, **weak** FAPI vs avid FDG); **41931744** (n = 1, mediastinal, **"relatively low … peripheral rim"** vs intense FDG) | **~6 patients / 0 lines** | PET/SPECT with FAPI-04 / -46 / -74 / FAP-2286; **no IHC** | institutional histopathology; **fusion status not in abstracts** | **Mixed, 4 avid : 2 weak, with obvious positive-report bias.** The rim-only pattern in 41931744 is **the pattern a stromal-restricted signal would produce** (`Theoretical` reading, one patient). FAPI-PET is a **tumour-plus-stroma composite and cannot separate the two** |
| **Mixed sarcoma series** | **33931468** (JNM 2022, n = 47, FAPI-PET vs histopathologic FAP, Spearman r = 0.43); **38724279** (JNM 2024, **n = 200**, FAPI uptake heterogeneous by subtype; highest in solitary fibrous tumour, UPS, leiomyosarcoma; histopathologic FAP score n = 89; 45% of 138 metastatic patients met an SUVmax > 10 eligibility definition); **40979140** (systematic review: 36 studies, 316 patients, ~30 STS subtypes); **39097807** (n = 11 mixed, one Ewing: *"not suitable for evaluating GBM and Ewing sarcoma"*) | Ewing breakdown **not in any abstract** | FAPI-PET + IHC score | institutional | **Ewing / round-cell is not among the high-uptake subtypes named in the abstracts**; the subtype table needs the full text (`[VERIFY]`, **not read**) |

**Call, kept strict:** **CIC branch = `UNEXAMINED`** (named search, zero hits, RNA data not opened). **Ewing branch = *examined* and `UNSUPPORTED`-to-mixed** (one old IHC study saying tumour cells are negative; six case-level PET reports split 4:2). **K-21-C's criterion is therefore *not* met in its strict form** ("no FAP data in any round-cell sarcoma"): Ewing data exist, but they are **n ≈ 6 case-level patients plus one undersized IHC series with an unreported Ewing n**, and none is in the CIC branch. The prior of 0.15 for the lead stands, and I would not move it.

### 2.2 Would a stromal-targeted vector change the priming-vs-effector split? (`Theoretical`)

Reasoned mechanistically, not found in the literature:

- **Priming** of a vaccine antigen occurs in **lymphoid tissue**, where DCs present it with co-stimulation and type-I-IFN context. A payload delivered to FAP⁺ fibroblasts **inside a lung nodule** is **not in the priming compartment**; fibroblasts express MHC-I but supply little co-stimulation, so antigen made there would **at best be ignored and at worst tolerize**. **A stromal route is therefore irrelevant to priming and cannot substitute for the IM/IV priming route.**
- **Effector killing** needs tumour cells to present the antigen. Antigen expressed by CAFs makes **CAFs, not tumour cells, the targets**. FAP-targeting CAR-T in mouse models **reduced FAP-high stromal cells and *augmented endogenous CD8⁺ responses*** (PMID **24778279**, `Preclinical-Animal`), so stromal depletion *can* help the effector arm, **but by remodelling the microenvironment, not by delivering a tumour antigen**. The same literature carries a safety caveat: PMID **39086477**'s own abstract notes FAP-CAR T "on-target off-tumor toxicity (OTOT), including **lethal osteotoxicity and cachexia**" as a concern from earlier work (`Preclinical-Animal`; I did not read that primary literature).
- **The only configuration in which a stromal vector plausibly helps an mRNA construct is a *secreted* payload** (an effector-recruiting chemokine/cytokine made by CAFs and acting on neighbouring tumour/immune cells), which is **an effector-arm modifier, not a vaccine**.
- ⚠ **The compartment mismatch is the stronger argument.** The index phenotype relapsed in **small, well-perfused lung nodules**. Desmoplastic stroma, FAP⁺ CAF density and a delivery-limiting barrier are properties of **larger, established lesions**; a small perfused nodule is the case in which a stromal route **solves a problem that nodule probably does not have** (`Theoretical`, confidence 0.35, no direct data on stromal content of small round-cell sarcoma lung nodules).

**Tier `Theoretical`; confidence that a FAP-stromal vector changes the priming-vs-effector split in a useful direction for this phenotype: 0.10.** **Phenotype lens:** FAP-directed mRNA vector → **UNEXAMINED** (no data on interaction with alkylator response; the mechanism does not touch oxazaphosphorine activation). **FAP-directed radioligand therapy** (DNA-damaging β/α emission) → **UNEXAMINED** as to whether it would add to or conflict with a repair-limited, alkylator-responsive state; one Ewing case (42710080) combined it with ifosfamide/epirubicin, n = 1, 2-month follow-up, no inference possible.

---

## TASK 3 — Chemotherapy-induced lymphodepletion × mRNA-vaccine immunogenicity, DIRECTION B

**Direction A is carried, not re-earned** (Vax-On PMID 34942438; Vax-On-Profile PMID 35461110; chemotherapy lowers antibody **magnitude** but seroconversion stays ~65–97%). I did not re-fetch those.

**Widened one notch (this session).**

- **PubMed, five further queries:** vaccine × chemotherapy × (neutropenia | lymphopenia | toxicity | outcome) → 46 hits; vaccine × (cyclophosphamide | ifosfamide | alkylating) × lymphocytes → 7; vaccine × lymphocyte count × chemotherapy × (survival | dose intensity) → 9; **vaccine × sarcoma/Ewing/osteosarcoma/paediatric solid tumour × chemotherapy × (neutropenia | dose intensity | delay) → 0 hits**; vaccine × (cyclophosphamide | ifosfamide | doxorubicin) × (neutropenia | leukopenia | AE | dose reduction) → 2 hits, both irrelevant (case reports in neurology and rheumatology).
- **ClinicalTrials.gov API v2:** (COVID-19 vaccine | mRNA vaccine) AND chemotherapy AND (neutropenia | dose intensity) → **18 records; none has a vaccine → chemotherapy-toxicity or -efficacy endpoint** (they are vaccine immunogenicity or cancer-vaccine combination trials).

**What bears on the question, re-read live:**

| PMID | Finding | Read |
|---|---|---|
| **40062735** (*Head Neck* 2025) | **n = 893 non-metastatic nasopharyngeal carcinoma, propensity-matched.** Vaccinated group: **higher neutropenia (p = 0.049) and fatigue (p = 0.011) during induction chemotherapy**, higher fatigue during RT; **no difference in 2-year OS / PFS / DMFS / LRRFS**; absolute lymphocyte count "high and comparable" | **The toxicity half and the outcome half point in different directions.** Night 19 carried "no OS/PFS difference"; **the neutropenia signal (p = 0.049 after multiplicity adjustment, one cohort, anthracycline-free) is the same hazard-candidate night 19 logged, not new.** `Clinical-Trial`-adjacent observational cohort; **label: observational cohort, no tier rung is clean**; confidence that vaccination raises grade-any neutropenia during platinum-based induction in NPC: 0.45 |
| **34236381** (*JAMA Oncol* 2021), **34475136** (*Cancer Discov* 2021) | Serology and reactogenicity of BNT162b2 in patients on treatment (n = 232 / 154) | **Direction A / safety only**; no chemotherapy-outcome endpoint |
| **38688608** (*In Vivo* 2024) | n = 131 GI cancer; 12 of 49 patients who had received chemotherapy before vaccination changed schedule (4 safety, **4 myelosuppression**, 4 convenience) | Confounded (no unvaccinated comparator in the abstract); **its stated aim includes "optimal timing of vaccination", which is deliberately not carried (`SCOPE.md` boundary 4)** |
| **42654486** (*Medicina* 2026) | n = 139 NSCLC, **checkpoint inhibitor**; vaccinated had longer PFS/OS, **attenuated to borderline after adjustment**, authors call it hypothesis-generating | **Not transferable**: checkpoint inhibitor, not an alkylator, and healthy-vaccinee confounding is likely. Listed so it is not later mistaken for a direction-B result |

**Calls (all pan-cancer / class level):** vaccine → **efficacy of cytotoxic chemotherapy**: **UNSUPPORTED** (named searches above; one adequately sized outcome cohort, null) and **`UNEXAMINED` for the alkylator backbone** (no study with an oxazaphosphorine endpoint located). Vaccine → **chemotherapy toxicity → delivered dose intensity**: **HAZARD CANDIDATE, `UNEXAMINED` at the endpoint** (carried from night 19; confidence it operates 0.10, unchanged). **No new human PK data** on oxazaphosphorine activation (carried: `CYP2B6` metabolic ratio rose in both human studies, so a suppression story for cyclophosphamide is `UNSUPPORTED`; ifosfamide activation is multi-enzyme and has **no net direction**). **BLUNT/PROTECT/UNTOUCHED: UNEXAMINED** for the dose-intensity route, because I found no study in which the alkylator-relevant endpoint was measured.

**Sources remaining unsearched:** pharmacovigilance (FAERS, VAERS, EudraVigilance disproportionality), CTCAE registries, trial protocol amendments, Embase/Scopus, preprint servers. **Pharmacovigilance reports could not give a rate against a background even if searched** (reports are not incidence), so the next step is a registry-linked cohort, not a larger literature sweep.

---

## TASK 4 — Standing `[VERIFY]` tags on perishable regulatory status (all checked live 2026-12-31)

| Item | Night-19 text (unchecked Cureus wording) | **Result** | Source |
|---|---|---|---|
| **Afamitresgene autoleucel (afami-cel, TECELRA)** | "approved August 2024 for advanced synovial sarcoma after prior chemotherapy" | **Confirmed, and now OUT OF DATE.** **FDA accelerated approval 2024-08-01** (PMID **40423661**, *Clin Cancer Res* 2025, an FDA approval summary; abstract read). **A second CBER approval letter is dated 2026-06-17**; the **DailyMed label (revised 6/2026) lists "Indications and Usage, AA Statement Removed"**, i.e. the **accelerated-approval statement was removed** (conversion to traditional approval; the label does not itself say "full approval"). **The indication is now "adults and pediatric patients 12 years of age and older"** with **unresectable or metastatic synovial sarcoma, prior chemotherapy, HLA-A\*02:01P/-02P/-03P/-06P positive, tumour MAGE-A4⁺ by an FDA-approved or cleared companion diagnostic.** No withdrawal found. **FDA only: no EMA marketing-authorisation application found** (web search of EMA committee documents, not the EMA medicines database; `[VERIFY]` for EMA) | FDA CBER TECELRA page ("Content current as of 06/18/2026"); DailyMed label; PMID 40423661 |
| **Letetresgene autoleucel (lete-cel)** | "had activity in myxoid/round-cell liposarcoma" | **Activity claim confirmed; approval status: NOT APPROVED.** PMID **39836945** (*J Clin Oncol* 2025, phase II, NCT02992743): **23 enrolled, 10 + 10 treated, investigator ORR 20% (95% CI 2.5–55.6) vs 40% (95% CI 12.2–73.8), median DoR 5.3 vs 7.5 months**, by reduced vs standard lymphodepletion cohort. **Not on the FDA CBER approved-products list (content current 12/22/2026).** A PCORI horizon-scanning entry (secondary) says the sale to **US WorldMeds closed in August 2025 with a commitment to submit a BLA by 2026-12-31**; **I found no BLA acceptance, no approval, and no EMA application** (only an EMA paediatric investigation plan decision of 2025-01-03, which is not an application) | CBER approved-products page; PMID 39836945; PCORI scan (secondary) `[VERIFY]` |

⚠ **Two cautions the original wording hid.** **(i)** *Myxoid/round-cell liposarcoma* is a **liposarcoma**; "round cell" is part of its name and it is **not** a CIC- or Ewing-family small round-cell sarcoma. **(ii)** The lete-cel and afami-cel targets (NY-ESO-1, MAGE-A4) are **not established antigens of the CIC/Ewing-like branch**, and **both protocols include lymphodepleting chemotherapy** (stated in PMID 40423661's abstract for afami-cel). **Phenotype lens: UNEXAMINED.** The status check is a **regulatory fact, not a feasibility claim for this disease or for anyone.** `Established` (afami-cel, FDA, synovial sarcoma); `Clinical-Trial` (lete-cel, MRCLS). **No evidence in CIC-DUX4 or Ewing: None direct.**

---

## Per-claim tier, mechanism, confidence

| # | Claim | Tier | Mechanism | Confidence | In CIC-DUX4 / this phenotype? |
|---|---|---|---|---|---|
| C1 | BNT122 is an **IV RNA-lipoplex, not an ionizable-lipid LNP** | `Established` (class/route) | Cationic-liposome/RNA complex; IV DC targeting in lymphoid tissue by net charge, with type-I-IFN induction (Kranz 2016 abstract) | 0.9 | None direct; **fusion-agnostic platform** |
| C2 | BNT122 contains **no** PEG-lipid | `Theoretical` (absence of a statement; **not** an `Established` negative) | Platform literature names DOTMA/DOPE only | **0.10 that it contains one**; composition proprietary, `[VERIFY]` | None direct |
| C3 | mRNA-4157 contains a PEG-lipid (PEG-DMG-class) | `Mechanistic` (sponsor language + platform patent; **no direct statement**) | PEG-lipids are standard LNP surface-stabilisers; Spikevax LNP carries PEG2000-DMG | **0.75**, `[VERIFY]` | None direct; **fusion-agnostic** |
| C4 | Comirnaty = ALC-0159 (PEG-2000 acetamide) + ALC-0315; Spikevax = **PEG2000-DMG** + SM-102 | `Established` | Read from EMA SmPC §6.1 | 0.97 | n/a |
| C5 | Pre-existing anti-PEG immunity constrains a later LNP mRNA product in humans | `Preclinical-Animal` (mouse, passive IgM) | Anti-PEG IgM binds PEG-LNP → complement → Kupffer-cell uptake → reduced **hepatic** translation; **minor at the IM site** | **0.10** pooled (≈0.04 lipoplex-class, ≈0.10 IM-LNP-class) | None direct |
| C6 | FAP is a usable stromal vector for round-cell sarcoma | `Theoretical` | FAP⁺ CAF-restricted payload expression | **0.10** | **None direct** (CIC branch `UNEXAMINED`) |
| C7 | Vaccination alters cytotoxic-chemotherapy efficacy | `UNSUPPORTED` pan-cancer | n/a | no confidence assignable on alkylators | **None direct** |
| C8 | Afami-cel converted from accelerated to traditional approval, 2026-06 (FDA) | `Established` | n/a (regulatory) | 0.92 | None |

## Duration-of-effect evidence

- **Anti-PEG antibodies:** boost sizes are in PMID 35758934 (read this session); **durability (>6 months, mRNA-1273 only) is carried from night 17 and was not re-read** `[VERIFY]`. Population-level, `Mechanistic`/observational.
- **Seroresponse durability in people on treatment:** PMID 34475136, serology at six months in 154 patients on treatment vs 135 controls (79% vs 84% seropositive; titres fell similarly). Direction A, carried context.
- **Anti-PEG constraint on a later product:** **no duration data exist** (no human study located). `UNEXAMINED`.
- **FAP / stromal route:** none; this is a delivery-topology item.

## BLUNT / PROTECT / UNTOUCHED / UNEXAMINED, every item

| Item | Call | Reason |
|---|---|---|
| Anti-PEG immunity → later mRNA product | **UNTOUCHED** (confidence 0.9) | No mechanistic route from anti-PEG binding of a particle to oxazaphosphorine activation or to the cell-state read; examined, none found |
| PEG-lipid presence in BNT122 / mRNA-4157 | **UNTOUCHED** | A formulation fact; no interaction with the chemo response proposed |
| FAP-stromal mRNA vector | **UNEXAMINED** | No data |
| FAP-RLT (DNA-damaging radioligand) | **UNEXAMINED** | Could add to a repair-limited state or conflict with it; **no data**; one case |
| Vaccine → chemo efficacy (alkylator) | **UNEXAMINED** | No study with the endpoint; pan-cancer `UNSUPPORTED` |
| Vaccine → neutropenia → delivered dose intensity | **UNEXAMINED, HAZARD-CANDIDATE** (a HAZARD if it operated, since it would **BLUNT** with no PK change); 0.10 that it operates | One matched cohort showed more neutropenia, **no** outcome difference |
| Cyclophosphamide / ifosfamide activation (CYP2B6/3A4) | carried: **UNSUPPORTED** (cyclophosphamide suppression), **no net direction** (ifosfamide) | Night 17, not re-earned |
| Afami-cel / lete-cel status | **UNEXAMINED** for the phenotype | Targets not established in the branch; both protocols use lymphodepleting chemotherapy |

## Relevance flags for V4 (Immune Watchdog)

1. **FAP is a stromal/CAF-exclusion lever, not an antigen-delivery lever** (`Theoretical`). Relevant to V4 only as an **immune-exclusion modifier** in larger lesions; the index compartment (small, perfused nodules) argues against priority.
2. **MAGE-A4 and NY-ESO-1** (the two licensed/near-licensed TCR-T targets) have **no established status in CIC or Ewing-like tumours** in anything I read tonight; **`UNEXAMINED`, not negative**. PRAME is the lead's construct-side item, not mine.
3. **Platform split for any construct discussion:** IV lipoplex (non-PEG evidence, DC-targeted, IFN-driven) and IM LNP (probable PEG-lipid) have **different anti-vector risk and different priming biology**; V4 should not pool them.
4. Corticosteroid blunting of RNA-lipoplex priming (PMID 32923115, night 19) remains **mechanism-level only**; its sequencing remark is deliberately not carried.

## UNEXAMINED vs UNSUPPORTED (kept separate)

**`UNEXAMINED` (nobody looked, or I could not):** PEG-lipid in BNT122 / mRNA-4157 (beyond the sources in §1.1); FAP in CIC-rearranged tumours (any assay); FAP **stroma** (as distinct from tumour cell) in Ewing; Ewing counts in the 38724279 and 33931468 subtype tables; vaccine → alkylator efficacy; vaccine → dose intensity at the endpoint; pharmacovigilance and registry sources for direction B; EMA status of both TCR-T products via the EMA medicines database; human durability of anti-PEG immunity vs a later product.
**`UNSUPPORTED` (looked, named search, found nothing or negative):** vaccine → cytotoxic-chemotherapy efficacy pan-cancer (PubMed queries above + ClinicalTrials.gov; one null cohort); FAP in Ewing tumour cells (one IHC study says negative); vaccine × sarcoma × chemotherapy toxicity in PubMed (**0 hits**); cyclophosphamide CYP2B6 suppression (carried).

## What I Could Not Establish

- **Whether either product contains a PEG-lipid.** I read no document that states it. The mRNA-4157 call rests on a **conference poster's "similar to … Spikevax LNP"**, a **platform patent that does not name the product**, and a **"novel LNP" description that points slightly the other way**. The BNT122 call rests on **absence** in a full text that explicitly calls the composition proprietary.
- The **Ewing `n`** in PMID 19817894 and the **Ewing share** of the 200-patient FAPI cohort. I read abstracts only.
- Whether the **anti-PEG durability clause** (>6 months, mRNA-1273) survives a read of the full text.
- Whether **FAP-high stroma exists in small round-cell sarcoma lung nodules at all**.
- **EMA position** of afami-cel and lete-cel via the EMA database; the **primary Merck press release** for the intismeran BLA; whether **US WorldMeds filed** the lete-cel BLA before year-end.
- **No tool this session could separate a FAPI-PET signal into tumour-cell and stromal components.**

**Red-team (one pass, ADR-0017).** *Load-bearing assumption:* that "similar to the previously described Spikevax LNP" implies a **PEG-lipid** is present in mRNA-4157. *Disconfirmation searched:* SITC 2023 says "novel LNP"; the poster's own citation (PMID 38161733) gives no composition; I looked for a statement of the lipids and did not find one. *Alternative:* the platform-immunity limit that matters may not be anti-PEG at all but **anti-LNP complement activation or anti-ionizable-lipid responses**, which I did not search. *Flip test:* if mRNA-4157 has **no** PEG-lipid, the **pooled 0.10 falls, the lipoplex-class and LNP-class split collapses, and night 19's "twice mismatched" argument is restored**; if BNT122 **does** have one, the IV route and the species mismatch still stand. The conclusion is **assumption-contingent on C3**, and tagged so. *Steer audit:* the brief called this "the highest-value item" and said a PEG-lipid in a therapeutic product "cuts against" the lane; I **tested** it, found nothing that confirms or refutes it, and **did not let the brief's framing supply a tier**. The one move against the standing 0.10 narrative I did make (retracting "if anything generous" for the IM class) is the direction the evidence pushed, not the direction the brief hoped for.

## Forward Hypotheses

**[Forward Hypothesis] FH-21-IE-1 — The anti-PEG constraint is compartment-specific and does not reach the IM priming compartment.** *Statement.* In a model with pre-existing anti-PEG IgG/IgM raised by a PEG2000-DMG LNP vaccine, a later PEG-containing neoantigen mRNA-LNP given IM shows **reduced hepatic reporter translation but unchanged draining-lymph-node antigen expression and CD8⁺ priming**, while an IV DOTMA/DOPE lipoplex is unaffected throughout. *Mechanistic basis.* PMID 40339658 (IM site "only minor", hepatic marked); complement-mediated Kupffer-cell uptake is a clearance route, not a priming route. `Mechanistic`. *Falsifier (pre-stated).* **≥2-fold reduction in draining-node reporter expression or antigen-specific IFNγ⁺ CD8⁺ frequency** in anti-PEG-high vs anti-PEG-low animals (n ≥ 8 per arm), **or any reduction in the lipoplex arm**, kills it. *Why untested.* The IM/IV, PEG/non-PEG comparison needs the same payload in two particle classes, which neither sponsor has published.

**[Forward Hypothesis] FH-21-IE-2 — Stromal FAP density is lesion-size-dependent, so a stromal route fits large lesions and not small perfused nodules.** *Statement.* In resected or biopsied round-cell sarcoma metastases, FAP⁺ stromal area fraction **rises with lesion diameter**, and lesions < 1 cm have a stromal fraction too low to be a useful delivery or exclusion target. *Basis.* Desmoplastic stroma accumulates as lesions establish; small perfused nodules are reachable without it. `Theoretical`. *Falsifier.* **FAP⁺ stromal area fraction in lesions < 1 cm is ≥ that in lesions > 3 cm** (or shows no size trend, Spearman |ρ| < 0.2) in ≥ 20 lesions from ≥ 8 patients. *Why untested.* No FAP IHC series in this branch exists; `n_patients` and `n_lines` are both 0.

**[Forward Hypothesis] FH-21-IE-3 — FAPI uptake in Ewing/CIC round-cell sarcoma is stromal-rim-restricted, because tumour cells do not express FAP.** *Statement.* Paired FAP IHC and FAPI-PET in confirmed round-cell sarcomas will show **FAP signal confined to stroma and tumour-edge fibroblasts, with <5% FAP-positive tumour cells**, explaining the weak/rim-only reports (PMIDs 39601075, 41931744) against the avid ones (which may reflect **stroma-rich primaries or extraskeletal sites**). `Mechanistic`. *Falsifier.* **≥ 20% FAP-positive tumour cells by IHC** in ≥ 3 of 10 fusion-confirmed cases, or FAPI SUVmax > 10 in tumours with stromal fraction < 10%. *Why untested.* The abstracts report imaging only, and the one IHC series is 17 years old with unreported Ewing `n`.

## Verification and grounding record

**PMIDs fetched live from NCBI this session** via `scripts/pubmed_fetch.py`: 43253297, 40339658, 35758934, 39762422, 38161733, 27700619, 27281205, 19817894, 21680731, 40979140, 33931468, 38724279, 41087606, 42080808, 42912546, 42710081, 42710080, 41931744, 39601075, 39097807, 30954939, 24778279, 39086477, 23259649, 34236381, 34475136, 38688608, 40062735, 42654486, 39836945, 40423661. **Seen as search hits only, abstract not read or empty, nothing cited from them:** 38643836 (DSRCT FAPI, **abstract empty**), 41886137, 41738899, 42660681, 41638492, 42379805, 41261809, 40808308. **Carried from earlier nights, not re-fetched:** 34942438, 35461110, 32923115, 36535985, 37848958.
**Live non-PubMed reads (2026-12-31):** ClinicalTrials.gov API v2 (NCT03289962, NCT04486378, NCT03313778, NCT05933577; plus one registry query, 18 records); EMA Comirnaty and Spikevax product-information PDFs; FDA CBER TECELRA page and approved-products page; DailyMed TECELRA label; Nature Medicine 2025 PDF; SMR 2025 and SITC 2023 posters; Merck/Moderna INTerpath backgrounder; Google Patents WO2020097291A1; OncLive 2026-12-22 (secondary); PCORI horizon-scan entry (secondary, via search).
**Method notes.** PDFs were saved to a scratch directory and text-extracted with `pdftotext`; no PDF was executed or opened by an interpreter from its own directory. WebFetch summaries of PDFs failed on compressed streams, so every PDF quotation above comes from `pdftotext` output, not a model summary. `scripts/research_models.py` was **not used**.
**Grounding.** `scripts/openmed_ner.py --team mrna-immune-effects` ran, exit 0; result recorded below.

**Grounding result:** `openmed_ner.py --team mrna-immune-effects --threshold 0.7` on this file: **exit 0, 331 entity rows** (scratch output, not committed). Cleared ≥0.7: `Ewing sarcoma` 0.944, `CIC-DUX4` up to 0.914, `BNT162b2` up to 0.922, `BNT122` up to 0.919, `CYP2B6` 0.932, `CYP2B6/3A4` 0.949, `MAGE-A4` 0.926, `NY-ESO-1` 0.932, `fibroblasts` 0.958, `myofibroblastic sarcoma` 0.945. **Did NOT clear 0.7, recorded as a coverage gap with no score invented (fifth consecutive night for the investigational-product / formulation-name gap):** `mRNA-4157`, `intismeran autogene`, `PEG-lipid`, `PEG2000-DMG`, `ALC-0159`, `ALC-0315`, `SM-102`, `DOTMA/DOPE`, `afamitresgene autoleucel`, `letetresgene autoleucel`; `FAP` cleared only as a bare 0.722 disease span and as `FAP-high stroma` etc. anatomy spans, not as the protein. Grounding is **not** fact-checking, tiering or verification.
