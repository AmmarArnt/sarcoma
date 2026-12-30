# mRNA Vaccine Research Team — Summary (night 19, 2026-12-30)

**Summary:** Second Era-B pass by this supplementary team (**not** a fifth vector, golden rule 8). It spent ~80% of its budget on the **antigen / delivery** thread rather than on re-auditing the Era-A citation spine, and the night's single most useful result is an **antigen** one: **PRAME is expressed in 8/8 CIC-rearranged sarcomas vs 2/10 Ewing sarcomas** on whole tissue sections (PMID 37477762, re-verified live tonight) — a cancer-testis antigen that is **not a fusion junction**, so a PRAME-directed mRNA construct would be **junction-agnostic**, while PRAME *positivity itself* is **driver-contingent in expectation** on a coin-flip driver. Against that, the night's two cleanest results are **negative**: the osteosarcoma delivery review the brief pointed this lane at **contains no LNP and no mRNA-vaccine content at all**, and **NY-ESO-1 / MAGE-A4 are near-absent in the Ewing stratum** (1/6 and 0/6) with **no round-cell category in the series at all** — a coverage gap, not a null.

**Confidence: medium-low overall.** One finding is verified at source and replicated across two independent providers (PRAME in the CIC class); one correction to this lane's own night-17 statement is verified (a sarcoma stratum with a count **does** exist in the Korean national series); everything touching the index phenotype specifically rests on **n ≤ 9 patients**, on bone-sarcoma transfer classes, or is **absent**.

> **Scope (`SCOPE.md`, normative, read first).** The unit of analysis is the **phenotype class as it appears in published literature**. Nothing here assesses, times, orders or advises on any individual's vaccination, regimen, supplements or tumour, gives a dose, or says to start / stop / delay / substitute / sequence anything — **including any vaccination**. Exposure windows quoted from cohorts are **how those studies defined exposure**, not timing statements. Registered trials named here are **registry facts and not an access route for anyone**; eligibility is determined by those trials' investigators and by no one else. Where a reader's question is about a real person's medications or vaccination schedule, the answer is routed to the treating oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing and the authority to act. *Research simulation / hypothesis generation only — not medical advice, not a diagnosis.*
>
> ⚠ **This boundary is sharper for this team than for any other, and the project has already crossed it once on this subject.** An Era-A file in this lane is person-directed throughout, and a `findings-ranking.md` row calling mRNA vaccination *"a null finding for this patient's current biology"* was retracted on night 17. **No sentence in this file says whether any individual's vaccination affected their tumour, in either direction.**

---

## § 0. Budget split, stated with its reason

| Thread | Share | Why |
|---|---|---|
| **(b) Antigen / delivery** | **~80%** | Fresher, and it is the half that touches the stated goal — *crack this subtype and find an immunotherapy for it*. Night 17 left the fifth in-scope area (what LNP immunogenicity and platform immunity imply for a future mRNA neoantigen vaccine) as the thinnest section, and the antigen question underneath it — **what would the construct even encode?** — had never been asked by this lane. |
| **(a) Era-A citation re-audit** | **~0%, declined deliberately** | See § 0.1. |
| Reconciliation, verification, writing | ~20% | Including live re-verification of every load-bearing new identifier. |

### § 0.1 Why the citation re-audit was declined — the independence test applied to my own lane

The brief's condition was explicit: a fifth consecutive defective vector spine is a **base rate, not a finding**, so re-auditing `mrna-vaccine-summary-v2.md` is worth budget **only if it can be made independent on data, method, assumption or direction.** Applying that test honestly:

- **Data** — same file, same identifiers. Not independent.
- **Method** — night 17 already used live NCBI `esummary`/`efetch` plus author+topic back-search plus the ClinicalTrials.gov v2 API. I have no second method that is not the same method.
- **Assumption** — none to vary; identifier resolution is not parameterised.
- **Direction** — this is the only live axis, and night 17 **already took it**: it attempted to falsify v2's conclusions by re-deriving them from sources read that night rather than re-asserting them, and found that **most survived directionally while being unsupported as written**.

**Verdict: `NO — same run` on every axis. Re-auditing would have produced a second date on the same result.** `L-MRNA-V2-CITATION-DEFECT` is therefore carried **unchanged at 1.00**, not re-earned, and **no night is credited for it.** Era-A files are **not retro-edited** (ADR-0025 §1) and `mrna-vaccine-summary-v2.md` was not touched.

**What I did instead, which *is* independent on direction:** I turned the audit discipline on **tonight's own new sources** and on **night 17's own conclusions**, and it fired twice — see § 7.1 (a peer-reviewed paper's novelty claim is false) and § 4.1 (this lane's night-17 statement about sarcoma strata is corrected).

---

## § 1. Pre-registered kill criteria — stated before the run

Each with the result that would end the lead. Recorded here before any of tonight's retrieval, and § 8 reports which fired.

| # | Lead | Kill criterion (pre-registered) |
|---|---|---|
| **K-19-A** | A cancer-testis antigen exists that is expressed in the index phenotype's transfer classes densely enough to be an mRNA-construct target | **No CTA reported above ~50% of cases in any round-cell / CIC / Ewing series on whole sections**, or every series is TMA-only at a permissive cut-off |
| **K-19-B** | The osteosarcoma ICB review (PMID 43247692) carries usable LNP / route / adjuvanticity content for this lane | **The review contains no LNP and no mRNA-vaccine content**, or every delivery modality in it is non-systemic and could not reach a small lung nodule |
| **K-19-C** | The three-gene antigen-presentation PREPRINT (NOT PEER REVIEWED) bears on the index phenotype's immune-cold / lung-metastasis axis | **Its genes are MHC class II or stromal rather than tumour-cell class I**, or its survival interval includes 1, or its validation cohort is not independent of discovery |
| **K-19-D** | Night 17's "no epidemiological study reports a sarcoma stratum with a count" survives contact with the full texts | **Any study reports a bone or soft-tissue stratum with an actual case count** — in which case the *statement* is wrong even if the *conclusion* (the instruments cannot see this disease) survives |
| **K-19-E** | Chemotherapy-induced lymphodepletion is a documented modifier of mRNA-vaccine immunogenicity, and the reverse direction is documented too | **Seroconversion is not reduced by cytotoxic chemotherapy**, or no study measures the reverse direction at all — the second of which is `UNEXAMINED`, not a null |
| **K-19-F** | Anything tonight closes even part of V2's standing mRNA coverage gap | **No inflammatory-context, NF-κB or Nrf2/HO-1 result with an oncology endpoint is found** |

---

*(Sections 2 onward were appended as specialist output landed and as the lead re-verified it. This file was written incrementally from its header; nothing was held back for a final pass.)*

**Specialists.** Both landed. `simulation-output/mrna-vaccine-research/night19/immune-effects.md` (Immunological Effects, 78,598 B) and `night19/oncogenic-risk.md` (Oncogenic Risk, 64,283 B), plus `night19/grounding.tsv`. Neither was cut off. **Night 17's `v7/` directory was not touched.** Everything below that is marked **lead-verified** was re-fetched from NCBI or ClinicalTrials.gov by me tonight; everything else is **carried from a specialist at abstract level** and says so.

---

## § 2. Relevance to mRNA Cancer Vaccines — the antigen question, which is the night's substance

This is the lane's fifth in-scope area and the one that touches the stated goal directly. Night 17 answered the *delivery* half (anti-PEG) and never asked the question underneath it: **what would an mRNA construct for this tumour actually encode?**

### 2.1 ⭐ PRAME — the one positive result, and its n is 8

**Lead-verified live from NCBI tonight.** **PMID 37477762**, *Virchows Archiv* 2023, doi `10.1007/s00428-023-03606-6` — PRAME immunohistochemistry (**clone QR005**) on **whole tissue sections** (not a TMA) of **350 soft-tissue tumours and mimics, >50 histotypes**, scored 0 / 1+ (1–25%) / 2+ (26–50%) / 3+ (51–75%) / 4+ diffuse (>75%):

| Entity | PRAME positive | Diffuse (>75%) | Transfer class |
|---|---|---|---|
| **CIC-rearranged sarcoma** | **8 / 8** | **4** | the D1/D2/D3 CIC class |
| **Ewing sarcoma** | **2 / 10** | 1 | P1 fusion round-cell |
| **BCOR-sarcoma** | **2 / 5** | 1 | inside D4 |
| Myxoid liposarcoma | 11 / 11 | 9 | context |
| Synovial sarcoma | 11 / 11 | 6 | context |
| Thoracic SMARCA4-deficient undifferentiated tumour | 5 / 5 | 5 | context |
| Melanoma | 20 / 20 | 14 | the assay's home indication |

**Mechanism (molecular, not analogy).** PRAME is a **cancer-testis antigen** — a *PRAME* gene product normally restricted to testis and expressed aberrantly in tumours; as a nuclear protein it is processed by the proteasome and presented as HLA-class-I-restricted peptide, which is why PRAME-directed TCR-engineered T cells and TCR-bispecifics exist as a modality at all. **It is not a fusion junction.** A PRAME-encoding mRNA construct is therefore **junction-agnostic**: it does not require a resolved CIC::DUX4 breakpoint, which is exactly what makes it different from every junction-specific route in the catalog.

**Tier:** `Preclinical-Cell` is wrong and `Clinical-Trial` is wrong — this is a **human tissue immunohistochemistry series with no intervention**, which the contract's vocabulary has no clean slot for. Nearest honest rung: **`Mechanistic` (human tissue expression)**. Do not let the word "human" promote it.
**Calibrated confidence, separate from tier:**
- that PRAME protein is expressed in most CIC-rearranged sarcomas: **0.70**, conditioned on 8/8 in one series plus one independent case (§ 2.2) and on the entity labels being genuine;
- that it is **differentially** higher in the CIC class than in Ewing: **0.55** — the 8/8 vs 2/10 contrast is arithmetically strong but rests on **18 patients total, in one laboratory, with one antibody clone, and the comparison was not the paper's hypothesis**;
- that a PRAME-directed construct would produce **tumour control** in this phenotype class: **0.10** — expression is not presentation (§ 2.3).

**ADR-0031 / ADR-0032 / ADR-0033 discipline.** Assay: immunohistochemistry, clone **QR005**, whole sections. **`n_patients` = 8** for the CIC arm and **10** for Ewing; `n_both` for the contrast = **18**. The **labelling resource is the authors' own pathology diagnosis** — there is no independent molecular re-call of those 8 cases reported in the abstract, and **I did not reach the full text**. Cross-check of an n ≤ 5 branch (BCOR, 5 cases) **NOT DONE**. The entity label provider therefore is a single provider and is recorded as such, **never as agreement**.

### 2.2 The apparent contradiction, resolved — and it is a citation-defect class in a peer-reviewed paper

**Lead-verified live tonight.** **PMID 40599504**, *Cureus* 2025, doi `10.7759/cureus.85154`, "CIC::DUX4 Sarcoma With Preferentially Expressed Antigen in Melanoma (PRAME) Immunopositivity" — a 51-year-old male, gluteal undifferentiated small round-cell sarcoma with bilateral lung metastases, **RNA sequencing confirmed CIC::DUX4**, "very strong" PRAME immunopositivity. Its abstract states twice: *"To date, PRAME immunopositivity has not been reported in CIC-rearranged sarcomas"* and *"a diagnostic finding that has not yet been reported on CIC::DUX4 sarcomas."*

> ⚠ **That novelty claim is FALSE, and I verified both sides of it from NCBI tonight.** PMID **37477762** (*Virchows Arch* **2023**, two years earlier) reports PRAME in **8/8 CIC-rearranged sarcomas, 4 of them diffuse.** The 2025 case report missed it.

Two consequences, and they pull in opposite directions — both are stated:
1. **The 2025 paper cannot be counted as evidence that this is novel.** This is a new instance of the defect class the project has been cataloguing — *a claim contradicted by a locatable source* — found this time **in the external peer-reviewed literature rather than in this repository's own files.** A grep would not have found it; only reading both papers did.
2. **But it IS an independent confirmation of the expression itself** — a second provider, a different institution, a single case whose CIC::DUX4 status was confirmed by **RNA sequencing** rather than by morphology. Taken together: **PRAME positive in 9/9 CIC-class cases across two independent providers.** That is the strongest form the finding takes, and it is still 9 patients.

### 2.3 ⚠ The hazard that sits on top of PRAME, and it is the cross-lane collision

**A cancer-testis antigen is only a target if it is presented.** V4's night-18 pass established that in **CIC-DUX4 primary tumours** there is **one IFN-axis deficit** — low HLA class I together with low `PSMB9`, low `TAP1` and `CD274`/PD-L1 at array background. **That is ONE deficit, not four facts, it is fusion-contingent, and it is a hazard as much as a lever.** PRAME is a **nuclear protein dependent on proteasomal processing and TAP-mediated peptide transport** for class-I presentation. So the branch where PRAME is most densely expressed (CIC-class) is **the same branch that is reported to be worst at presenting it**.

**This is not a reason to drop the lead — it is a reason to state what the lead actually is.** PRAME-directed **TCR-T and TCR-bispecifics are HLA-restricted and would be expected to fail on a class-I-low tumour.** A PRAME-encoding **mRNA vaccine** has the same problem on the effector side but a different one on the priming side, and an **antigen-presentation-restoring intervention (V3's MHC-I priming lane) would be upstream of both.** That is a V3 → V4 → mRNA chain nobody has drawn, and it is `Theoretical`.

### 2.4 NY-ESO-1 and MAGE-A4 — the brief's headline item, tested and largely negative for this class

**Lead-verified live from NCBI (abstract) and from PMC full text (PMC13916490) tonight.** **PMID 43252078**, *Cureus* 2026, doi `10.7759/cureus.120393`: 64 primary soft-tissue sarcomas on **tissue microarrays**, NY-ESO-1 clone **E978**, MAGE-A4 clone **CPTC-MAGEA4-1**, positivity = **>5% of tumour cells**, two pathologists with consensus review, **scoring NOT blinded to histological diagnosis**.

- **Headline:** NY-ESO-1 **13/64 (20.3%)**, MAGE-A4 **20/64 (31.3%)**; the crude age association (median 20 vs 45 y) **disappeared after adjusting for synovial histology** (OR 0.96, 0.91–1.01, p = 0.084) while synovial histology stayed strong (OR 15.56, 3.55–68.16, p < 0.001). **The correlates are the histotype.** Entailment check against its own abstract: **`entailment` 0.909** (navigation only — it does not clear anything).
- **The composition of the 45 non-synovial tumours, which the abstract does not give** (specialist-read from PMC full text, lead spot-verified in the same text): UPS 10, leiomyosarcoma 9, epithelioid sarcoma 6, **Ewing sarcoma 6**, liposarcoma 5, DFSP 3, rhabdomyosarcoma 3, MPNST 1, myxofibrosarcoma 1, myxoinflammatory fibroblastic sarcoma 1.
- **The Ewing stratum, lead-verified in the PMC text:** **NY-ESO-1 1/6, MAGE-A4 0/6, and none trial-eligible.** The paper's own sentence, read directly: *"No leiomyosarcoma, rhabdomyosarcoma, myxofibrosarcoma, or Ewing sarcoma met the threshold for either antigen."* The single positive Ewing case is **13 F, superficial, 0.8 cm, grade 3, NY-ESO-1 40%/20%/0%, H-score 80 — below the eligibility bar**; MAGE-A4 H-score 0. **EWSR1 status is not stated for it.**
- **Eligibility threshold used = ≥2+ staining in ≥30% of tumour cells**, the registration-trial criterion. **12/19 (63.2%) synovial vs 3/45 (6.7%) other.** The three eligible non-synovial tumours were an **MPNST, a DFSP and a pleomorphic liposarcoma** — lead-verified in the PMC text. **None is a round-cell sarcoma.**
- ⚠ **There is NO CIC-rearranged and NO undifferentiated-small-round-cell category anywhere in the 64.** For the index phenotype class that is a **COVERAGE GAP, not a null** (ADR-0026). Searched: this series in full. **Not searched:** Human Protein Atlas, proteomics repositories, ArrayExpress, the three substantial CIC survival cohorts' supplements.

**What a Cureus clinicopathological TMA series can and cannot support — stated bluntly, as the brief asked.** It **can** support: that the age/depth triage rule people have been inferring from pooled series is an artefact of histotype, which is a genuinely useful negative. It **cannot** support: any prevalence figure for a subtype represented by 6 cases or fewer; any statement about an entity absent from the series; anything about outcome. Specific limits: **TMA cores undersample heterogeneous tumours** — the paper itself flags this against its own data, noting its **single myxoid liposarcoma was negative for both antigens** where the literature reports NY-ESO-1 in **72.6–100%** of myxoid/round-cell liposarcoma, and offers core undersampling as the first explanation; a **>5% cut-off** for "positive" alongside a ≥30%-at-≥2+ bar for "eligible" means the two numbers in the paper are not the same quantity; and **scoring was unblinded to the diagnosis**, which on a histotype-is-the-answer conclusion is a non-trivial direction of bias.

**Tier:** `Mechanistic` (human tissue expression). **Confidence that NY-ESO-1 or MAGE-A4 is a viable mRNA-construct antigen in the index phenotype class: 0.10**, conditioned on 1/6 and 0/6 in the only round-cell-adjacent stratum that exists — **and that 0.10 is a bound from a 6-case stratum, not a measurement.**

⚠ **Perishable status NOT verified tonight.** The Cureus text states afamitresgene autoleucel was approved in **August 2024** for advanced synovial sarcoma after prior chemotherapy, and describes letetresgene autoleucel activity in myxoid/round-cell liposarcoma. **I did not check Drugs@FDA or EMA live for either.** `[VERIFY]` — do not carry these forward as current regulatory facts. The relevant point for this lane does not depend on them: **CTA-directed cell therapy is a real modality in sarcoma, and the antigens it uses are absent from this phenotype class's nearest stratum.**

### 2.5 Delivery — the brief's second pointer, and the kill criterion fired against it

**PMID 43247692** (*Front Immunol* 2026, doi `10.3389/fimmu.2026.1989678`, lead-verified live), "Next-generation immune checkpoint blockade in osteosarcoma: microenvironmental reprogramming, multi-pathway synergy, and advanced delivery." **It is a review; it is not evidence of its own claims.**

> ⚠ **`K-19-B` FIRES. The review contains no LNP content and no mRNA-vaccine content — zero hits** (specialist read the PMC full text, PMC13912709). The brief's expectation that "its delivery section is the part relevant to you (LNP, route, adjuvanticity)" **did not hold.** Its delivery material is **responsive hydrogels, 3D-printed scaffolds and biomimetic nanoplatforms** — all preclinical, all implant-placed or externally triggered, and **none of them a route that reaches a small well-perfused lung nodule**, which is the compartment this phenotype relapsed in. **Reported as a negative against the lane's own brief**, which is the honest handling.

**Calibration bound, reused not re-earned.** **PMID 43247089** (*Front Immunol* 2026, lead re-verified live tonight): ICI-based therapy in **BONE sarcomas**, 31 studies / 717 patients, pooled **ORR 11.7% (95% CI 8.0–16.1%)**, DCR 48.7%, mPFS 3.78 mo, mOS 10.41 mo, **Ewing sarcoma 5.9%**, osteosarcoma 9.4%, **grade 3–5 trAEs 30.7%** — and the authors themselves call the subgroup differences **exploratory, uncontrolled between-study comparisons, very-low-certainty**. **Transfer to the index phenotype class: 0.30**, bone-sarcoma class. **Any immunological arm in this project is bounded by roughly this, and nothing tonight raises it.**

### 2.6 Platform immunity — one item resolved, carried otherwise

Night 17's figures are **carried, not re-earned**: BNT162b2's anti-PEG boost is **small** (IgG 1.78-fold, IgM 2.64-fold; PMID 35758934) against **13.1-fold and 68.5-fold for mRNA-1273**, with durable >6-month elevation seen only for mRNA-1273; the only mechanism evidence for constraining a later mRNA-LNP therapeutic is **mouse and hepatic** (markedly reduced hepatic translation, **only a minor effect at the intramuscular site**; PMID 40339658). Confidence it measurably constrains a later LNP therapeutic in humans: **0.10, unchanged.**

**One sub-item moved** (specialist, abstract-level): **BNT122 / autogene cevumeran is an intravenous uridine mRNA-LIPOPLEX, not an intramuscular ionizable-lipid LNP.** If that holds, the mouse anti-PEG evidence is **class-mismatched twice over** — wrong species *and* wrong particle — which makes the 0.10 if anything generous. ⚠ **Whether BNT122 or mRNA-4157 contains a PEG-lipid is STILL UNRESOLVED**: no abstract states the formulation composition. Searched: PubMed. **NOT searched:** sponsor documents, trial protocols, regulatory submissions. `[VERIFY]`, and it stays **UNEXAMINED beyond PubMed**, not a null.

---

## § 3. Immune Modulation

Night 17 examined this at length (claims I-1 to I-7) and **those findings are carried, not re-derived**: durable beyond 12 months and documented in humans are **antigen-specific adaptive memory and the IgG4 class switch only**; everything innate, NK, IFN and cytokine is transient (hours to ~1 month), conflicting, or not measured past ~8 months. Tonight adds **one new axis** and it is the one the brief warned about.

### 3.1 Chemotherapy-induced lymphodepletion × mRNA-vaccine immunogenicity — converting an `UNEXAMINED` into an examination

**Direction A — does cytotoxic chemotherapy blunt the vaccine response?** Documented, at class level (specialist, abstract-level, `[VERIFY]` against full text):
- **Vax-On (PMID 34942438):** alkylating agents and topoisomerase inhibitors lowered **antibody magnitude**; the effect on **seroconversion** was not retained 8 weeks after dose 2.
- **Vax-On-Profile (PMID 35461110):** cytotoxic chemotherapy lowered **all lymphocyte subsets**, and those counts **predicted seroconversion**.
- Seroconversion nonetheless stays **high** — roughly 65–97% depending on threshold and timepoint; the mRNA-1273 VOICE trial reported a 97% binary response in its chemotherapy cohort.
- **Sarcoma: none of the 21 records returned by the sarcoma / paediatric / AYA query is sarcoma-stratified.** Not a null — a stratification gap.

**Tier** `Clinical-Trial` / `Mechanistic (human observational)` depending on the study. **Confidence that cytotoxic chemotherapy lowers mRNA-vaccine antibody magnitude at class level: 0.75.** **Confidence that it prevents a response: 0.10.** **Evidence in this tumour or its transfer classes: none direct.**

**Direction B — does mRNA-LNP vaccination alter the lymphocyte compartment in a way that changes cytotoxic-chemotherapy efficacy or toxicity?** **Not found.** Searched: PubMed, the queries above plus the vaccine-and-chemotherapy-outcome pools. One pan-cancer cohort bears on the outcome end — **nasopharyngeal carcinoma, n = 893, no OS and no PFS difference** (specialist, abstract-level) — and that is **pan-cancer / single-histology, not sarcoma, and not an alkylator study.** **NOT searched:** regulatory pharmacovigilance files, CTCAE registries, trial protocol amendments. **This half is UNSUPPORTED-weak in pan-cancer and `UNEXAMINED` for the alkylator backbone.**

**A hazard candidate, raised and explicitly NOT shown.** *Vaccination → neutropenia → reduced delivered dose intensity* is the only mechanistically coherent route by which a vaccine could blunt an alkylator response without touching pharmacokinetics at all. The only support is **two confounded observational series** (specialist). It is named here so a later night cannot mistake its absence for its refutation. **Confidence it operates: 0.10. Status: `UNEXAMINED` at the dose-intensity endpoint.**

**A documented confounder worth one line:** **dexamethasone blunted RNA-lipoplex vaccine priming** in a mouse and human-PBMC study (PMID 32923115, specialist, abstract-level). That paper's own "careful sequencing" remark is **deliberately not carried** — it is one word from a person-directed timing instruction and `SCOPE.md` boundary 4 forbids it. The in-scope residue is purely mechanistic: **corticosteroid exposure is a documented negative modifier of RNA-lipoplex priming at class level.**

---

## § 4. Inflammatory Context

Night 17's examination stands and is **carried**: the post-vaccination cytokine pulse is a transient event of hours to days with a chemokine shift to about one month; **no controlled study showing persistent (≥3 months) IL-6 / CRP / IFN elevation in immunocompetent adults was found**, and the longest controlled cytokine data reach ~1 month to 6 months, so **"no documented persistent inflammatory contribution" is bounded to ≤6 months of direct cytokine data.** Transient pulse **0.90**; persistent elevation at ≥12 months **0.10**. **No study measures any of it in a tumour compartment**, so "raising or lowering inflammation" may not be read as "improving or worsening anti-tumour immunity."

Tonight adds three platform-level data points, all relayed to V2 in § 9 and none carrying an oncology endpoint: **an LNP-ROS finding** (PMID 40681859, mouse + in vitro, abstract-level — an engineered antioxidant ionizable lipid mitigated intracellular ROS relative to commercial LNPs, i.e. the platform generates ROS in the tested systems; **which commercial lipid was the comparator is not in the abstract, `[VERIFY]`**); **a human monocyte-ROS / DNA-damage observation** (PMID 39800264, abstract-level); and **a narrow human Nrf2 null** (PMID 40733716 — PBMC `NFE2L2` expression **not associated with number of vaccinations, p = 0.598**, n = 246). **No NF-κB-specific human data on an oncogenic NF-κB state were found**; the NF-κB × mRNA/LNP hits in the fetched set are **adjuvant-design papers**, not oncology.

---

## § 5. Genomic Stability

**Carried from night 17 unchanged; no new primary evidence was sought and none was found incidentally.** No human genomic-integration demonstration exists — **and none was tested either** (0.05 that integration occurs; **the 0.05 is the absence of a test, not a negative test**). The only vaccine-specific experiment is one **Huh7 hepatoma** line (PMID 35723296) and **its authors say integration is unknown.** ⚠ **The residual plasmid-DNA / SV40 claim is PEER-REVIEWED and CONTESTED BETWEEN PEER-REVIEWED PAPERS** (PMIDs 40913499, 41390528, 42599093) — the agent definition's standing assumption that the genomic-stability claims are "non-peer-reviewed only" **is wrong and is not restated here.** **m1Ψ +1 frameshifting is real (0.85)** with cellular immunity to frameshifted products as its only demonstrated consequence (**oncogenic consequence 0.05–0.10**); it is a **design** consideration for any future mRNA construct — including a PRAME construct — not a safety signal. **Status this night: `UNEXAMINED` (no new work), explicitly not re-confirmed.**

---

## § 6. Oncogenesis Signal in Surveillance Data

### 6.1 ⚠ `K-19-D` FIRES — against this lane's own night-17 statement

Night 17 wrote, of the epidemiological set: ***"none of the studies found reports a sarcoma stratum with a count"***, and tagged the Korean national study *"Sarcoma stratum not in abstract `[VERIFY]`."*

> **That `[VERIFY]` is DISCHARGED and the statement is WRONG. One study does report strata with counts.** **PMID 42919412** (*Biomarker Research* 2026, lead-verified live tonight; 36,024,394 individuals, 176 months, intervention point August 2021, 89.3% ≥1 dose) — its **full text** carries its own ICD-10 strata with case counts: **bone 9,247 cases** and **mesothelial / soft-tissue 21,719 cases** (specialist-read from full text; I verified the paper, its design and its abstract-level figures live, **not those two counts**). Bone **RR 0.923 (99% CI 0.714–1.195)**; bone's only significant lag-grid estimate was a **decrease**. The abstract's reported level-change range across all 13 categories is **RR 0.923–1.072**, whose lower bound is exactly the bone figure — **a consistency check that passes**, which is why I am willing to carry the counts from the specialist rather than call them unverified.
>
> **Recorded, not quietly fixed (ADR-0025 §1).** The Era-B night-17 file is not retro-edited; this section is the record.

**And the conclusion survives the correction — which is the point.** A **bone** block of 9,247 cases is not a round-cell sarcoma stratum, and CIC-rearranged sarcoma arises predominantly in **deep soft tissue of limbs and trunk** (PMID 40599504, verified tonight), so the relevant block is the **21,719 soft-tissue** one. **ICD-10 morphology blocks do not separate CIC-rearranged from other sarcomas** `[no direct citation; inferred from coding practice]`. Detection floor, recomputed on the real counts (specialist arithmetic, inputs cited): the Korean series **can exclude a CIC-restricted effect only above roughly 3-fold at a generous 5%-of-category share, and only above 10–24-fold at the "<1% of sarcomas" ceiling** (PMID 35730520 for the <1% figure, per night 17).

> **So `L-MRNA-EPI-CANNOT-SEE` is UPGRADED IN BASIS AND UNCHANGED IN DIRECTION.** Night 17 computed the floor from a **class upper-bound incidence rate**; tonight it is computed from an **actual stratum count in the largest relevant series**. **Independence axis: data** (full text vs abstract) **and direction** (an attempt to falsify this lane's own power claim). **Confidence 0.85, up from 0.80.** ⚠ **The correct reading remains "the instruments cannot see an effect this small," NOT "no effect."** For a disease at this incidence those are completely different statements and the literature supports only the first.

### 6.2 The signal-direction paper, reported in full because balance requires it

**PMID 41013858** (*Biomarker Research* 2025, lead-verified live tonight) — the Seoul cohort the Korean national study was written to address. **8,407,849 individuals, 2021–2023, Korean NHI, Cox models.** It reports **significantly increased 1-year hazard ratios**: thyroid **1.351** (1.206–1.514), gastric **1.335** (1.130–1.576), colorectal **1.283** (1.122–1.468), lung **1.533** (1.254–1.874), breast **1.197** (1.069–1.340), prostate **1.687** (1.348–2.111). By type, **mRNA vaccines** were linked to thyroid, colorectal, lung and breast. Entailment against its own abstract: **`entailment` 0.995** (navigation only).

**Both halves, calibrated:**
- It is **real, peer-reviewed, large, and positive in direction.** It is not dismissible and it is not dismissed here.
- It has **no bone and no soft-tissue stratum at all** — only Kaposi sarcoma, with no events. **It cannot see this phenotype class in either direction.**
- A **1-year** window for de-novo solid-tumour incidence is biologically implausible for oncogenesis and is the textbook signature of **detection / surveillance bias** — vaccination is an encounter with the health system, and encounters find prevalent cancers. The specialist reports the text it read carries **no lag analysis and no healthy-vaccinee analysis**; **I did not read the full text and cannot confirm their absence** `[VERIFY]`.
- **Tier:** observational epidemiology has no clean slot in the contract; nearest rung **`Dietary-Observational`** (association-level, no mechanism) — used for the rung, not the diet. **Confidence that the reported associations are mostly detection/surveillance bias rather than causal: 0.75.** **Confidence the design can say anything about sarcoma: 0.02.**
- **The Japan ecological "turbo-cancer" paper (PMID 38721172) is RETRACTED** (notice 38933341) and is **not cited as signal.**

### 6.3 Peri-ICI vaccination — a downgrade

Night 17 put "peri-ICI mRNA vaccination *causally* improves ICI efficacy" at **0.20** and "a modest transient association exists, largely selection / healthy-vaccinee" at **0.65**. Tonight's specialist reached the same **0.20** from its own reading, adding a **time-aligned lung analysis that is null (PMID 42838253)** to the French target-trial emulation (PMID 42722885, n = 95,015, effect fading by 12 months with a similar early pattern for **non-mRNA** vaccines) and the TriNetX cohort with benefit in **lung only** (PMID 43132781). **Same number, reached on partly new data — independence axis: data.** It does not reach a second *independent high-confidence* night because the number did not move and the direction is unchanged. **Sarcoma: still no data.** One adjacent item worth carrying: **SARC028 Ewing biopsies showing a low-IFN, low-HLA-I neighbourhood tracking poor checkpoint response (PMID 40627445**, specialist, abstract-level**)** — which is **concordant with V4's IFN-axis deficit and therefore NOT independent of it.**

### 6.4 `NCT06422806` — lead-verified live, 2026-12-30T00:33Z

**HTTP 200.** `NCT06422806` = **EA7222**, ECOG-ACRIN / NCI (NCI-2023-06412, U10CA180820). **"A Randomized Phase III Trial of Doxorubicin + Pembrolizumab Versus Doxorubicin Alone for the Treatment of Dedifferentiated Liposarcoma (DDLPS), Undifferentiated Pleomorphic Sarcoma (UPS) and Related Poorly Differentiated Sarcomas."** **`overallStatus` RECRUITING**; `statusVerifiedDate` 2026-09; **`lastUpdatePostDate` 2026-12-29, type ACTUAL**; start 2024-09-11 ACTUAL; **Phase 3**; enrolment **365 ESTIMATED**; conditions **metastatic / unresectable DDLPS, metastatic / unresectable UPS, stage III–IV soft-tissue sarcoma of trunk and extremities AJCC v8**. Interventions: **doxorubicin ± pembrolizumab**.

**What may be said about it, and nothing more.** **Which disease and which molecular subtype it enrols:** DDLPS, UPS and related poorly differentiated soft-tissue sarcomas — **no round-cell entity is named and no molecular subtype is named at all.** ⚠ **The index phenotype class is not among its conditions.** ⚠ **It contains NO alkylator** — the comparator is an anthracycline — **so it cannot test the alkylator axis this phenotype is defined by.** **It is a registry fact and NOT an access route for anyone**; eligibility is determined by that trial's investigators and by no one else. No investigator was contacted and no eligibility-matching tool was used.

---

## § 7. The phenotype lens — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED on every lead

**No lead advanced tonight is called BLUNT. No lead is called PROTECT. And that is not a clean bill of health** — it is mostly `UNEXAMINED`, and the table says which is which.

| # | Lead | Alkylator call | Basis for the call |
|---|---|---|---|
| L1 | **PRAME as an mRNA-construct antigen** (§ 2.1–2.3) | **`UNEXAMINED`** | No study has measured any PRAME-directed intervention against alkylator response, in any disease. No a-priori expectation is recorded as an examination. |
| L2 | **NY-ESO-1 / MAGE-A4 as antigens in this class** (§ 2.4) | **`UNEXAMINED`** | Same. The CTA cell-therapy trials enrol after prior chemotherapy; none measures alkylator response as an endpoint. |
| L3 | **The review's delivery modalities** (§ 2.5) | **`UNEXAMINED`** | Dead on arrival for other reasons (`K-19-B` fired); the axis was never reached. |
| L4 | **Anti-PEG / platform immunity** (§ 2.6) | **`UNEXAMINED`** | Night 17 reached the same call; nothing tonight examined it. Carried as `UNEXAMINED`, **not** promoted to `UNTOUCHED`. |
| L5 | **Chemotherapy lymphodepletion → vaccine response** (§ 3.1, direction A) | **`UNTOUCHED`, 0.60** | The documented direction runs **chemotherapy → vaccine**, not vaccine → chemotherapy. The alkylator response is the thing being measured *upstream*; nothing in these studies alters it. The 0.60 is low because none of the studies measured a tumour endpoint. |
| L6 | **Vaccine → lymphocyte compartment → chemotherapy efficacy** (§ 3.1, direction B) | **`UNEXAMINED` for the alkylator backbone**; **UNSUPPORTED-weak pan-cancer** | One nasopharyngeal cohort (n = 893, no OS/PFS difference) is pan-cancer and anthracycline-free. Named search; alkylator endpoint not searched because no such study was found to exist in PubMed. |
| L7 | **Vaccination → neutropenia → reduced delivered dose intensity** | **HAZARD CANDIDATE, `UNEXAMINED` at the endpoint, 0.10 that it operates** | Two confounded observational series only. ⚠ Reported as a hazard route **precisely because it would blunt without any PK change**, which is the form this lane is least equipped to detect. |
| L8 | **Corticosteroid × RNA-lipoplex priming** (PMID 32923115) | **`UNEXAMINED` on the alkylator axis** | A documented negative modifier of *vaccine priming*, not of chemotherapy. Carried at mechanism level only. |
| L9 | **Spike-from-DNA-vector p53 blunting** (PMID 38709242) | **BLUNT-DIRECTION HINT, exposure-mismatched, 0.05–0.15** | Carried unchanged from night 17. **Plasmid transfection is not vaccine-mRNA delivery; the chemotherapy used was cisplatin, a platinum agent, not an oxazaphosphorine.** Unreplicated since. **Not a vaccine finding.** |
| L10 | **Vaccine-induced inflammation as a VDC/IE PK/PD modifier** | **`UNTOUCHED`, 0.80** | **Carried from night 17's named class-level examination, not re-earned.** `CYP2B6`'s metabolic ratio **ROSE** ~100–120% in both human studies, so a suppression story for cyclophosphamide activation stays **UNSUPPORTED**; ifosfamide activation is multi-enzyme (CYP3A5 / 2C19 / 2B6 / 2C9) so suppressing one enzyme gives **no net direction**. Interaction **class 9 does not apply** — an intramuscular vaccine is not an oral OATP1A2/2B1 inhibitor. |
| L11 | **Combining a checkpoint inhibitor with cytotoxic chemotherapy** (§ 6.4) | **`UNEXAMINED`** | A named search found **no sarcoma study measuring alkylator response with vs without a checkpoint inhibitor.** `NCT06422806` contains no alkylator. The only hint is a mouse lung-carcinoma study leaning non-blunting, 0.15 transfer (specialist). |

⚠ **The brief's warning landed and is recorded as having landed:** an immunological argument that reads as "untouched" by cytotoxic chemotherapy was, in this lane, mostly **unexamined**. Converting L5 is the only genuine conversion tonight, and it converts in the *reverse* direction from the one that matters.

---

## § 8. Which kill criteria fired

| # | Verdict | Result |
|---|---|---|
| **K-19-A** | **DID NOT FIRE — and it was nearly too easy to clear** | PRAME at 8/8 clears "above ~50% of cases on whole sections" comfortably. **But applying ADR-0034 to my own pre-registration: the criterion as written says nothing about `n`, and 8/8 on eight patients clears a bar that 8/80 would not.** The criterion was **too easy**. **It must not be reused as written** — the corrected form adds *"in a series of at least 20 cases of that entity, or replicated across two independent providers."* On the corrected form it **still clears, but only via the two-provider clause** (§ 2.2), not via n. |
| **K-19-B** | **🔴 FIRED** | The osteosarcoma review contains **no LNP and no mRNA-vaccine content**, and every delivery modality in it is non-systemic. **Fired against the brief's own pointer.** |
| **K-19-C** | **🔴 FIRED on two of three clauses** | PREPRINT — NOT PEER REVIEWED. Its three genes are **`LYZ`, `HLA-DRA`, `CTSS`** — macrophage-expressed, and **`HLA-DRA` is MHC class II**, whereas the index phenotype's IFN-axis deficit is **tumour-cell class I**: a different axis. Its **pooled survival HR 1.25 (0.99–1.58) includes 1.** Clause three is unresolved rather than cleared: the discovery cohort (53 tumours, 34 metastatic) **matches GSE21257 exactly and not GSE33382**, so validation independence is **unverified — flagged, not concluded.** |
| **K-19-D** | **🔴 FIRED — against this lane's own night-17 statement** | § 6.1. A bone stratum **with a count (9,247)** exists. The statement was wrong; the conclusion survives with a better basis. |
| **K-19-E** | **DID NOT FIRE on direction A; the reverse direction is `UNEXAMINED`** | Seroconversion **is** reduced in magnitude but not prevented; **no study measures the reverse direction**, which is a coverage gap and not a null. |
| **K-19-F** | **DID NOT FIRE** | Five relayable platform-level items were found (§ 9) — **but none carries an oncology endpoint**, so the gap is narrowed, not closed. |

**Three of six fired, two of them against this lane's own material or its own brief.** That is the night's most defensible output.

---

## § 9. Relevance to V2 (Compiler Protection) — inflammatory context

**There IS a finding, and it is a bounded one: no vaccine-attributable persistent inflammatory contribution is documented at the windows searched, and the three platform-level results found tonight are ROS-adjacent rather than NF-κB or Nrf2 results.** V2 has gone several runs with every mRNA axis `UNEXAMINED`; this **narrows** that gap and does not close it. All five lines below are **platform-level, none has an oncology endpoint**, and all are abstract-level `[VERIFY]`.

**RELAY TO V2 LANE:** **LNP-generated ROS is a platform property in the tested systems** — PMID **40681859** (*Nat Biomed Eng* 2025, mouse + in vitro, abstract only): an engineered *antioxidant* ionizable lipid (C-a16) "mitigated the generation of intracellular reactive oxygen species" relative to commercial LNPs and extended expression. Tier `Preclinical-Animal`; evidence class **none direct** (not sarcoma, not human). ⚠ **Which lipid the "commercial LNP" comparator was, and whether it matches BNT162b2's, is not in the abstract — `[VERIFY]`.** No Nrf2 / HO-1 / NF-κB readout.

**RELAY TO V2 LANE:** **A human ROS / DNA-damage datum, and a citation-defect class to guard against** — PMID **39800264** (*J Allergy Clin Immunol* 2025, observational human, n not in abstract): after mRNA vaccination, circulating spike RBD peaked ≈ day 14 and angiotensin II ≈ day 28 in most vaccinees, correlating with monocytic ROS, **"ROS-mediated DNA damage in neighbouring cells, including PBMCs"**, and CD4/CD8 apoptosis; the authors suggest AngII-receptor antagonists and/or antioxidants "might improve" vaccine performance. ⚠⚠ **Defect class: that antioxidant suggestion concerns the T-cell response TO VACCINATION, not tumour outcome. It must NOT be imported as support for antioxidants in V2's ROS-dependent-chemotherapy context, where antioxidant interference is a documented harm class** (ATBC / CARET / SELECT; Le Gal PMID 26446958 = melanoma **metastasis**; Sayin PMID 24477002 = **lung cancer progression** — cite the endpoint you mean). This is an **endpoint mismatch**, the class a grep cannot find.

**RELAY TO V2 LANE:** **A narrow human Nrf2 null** — PMID **40733716** (*Vaccines* 2025; n = 246 BNT162b2-vaccinated hospital nurses; cross-sectional): PBMC **`NFE2L2` expression was NOT associated with the number of vaccinations, p = 0.598**. The **only** human Nrf2 datum touching BNT162b2 in ~500 fetched records. It cannot see within-person change, it is blood and not tumour, and it carries no oncology endpoint. **Label: UNSUPPORTED / null — narrow.** Relevant to V2's **Nrf2–HO-1 chemosensitisation axis** only as a statement that the vaccine platform has not been shown to perturb `NFE2L2` in human blood.

**RELAY TO V2 LANE:** **Exposure-mismatch defect class on any p53 / DNA-repair framing** — PMID **38709242** (*Oncotarget* 2024, `Preclinical-Cell`, abstract only): *plasmid-transfected* spike suppressed p53 transcriptional activity, blunted chemotherapy-induced p21 / DR5 / MDM2 and raised viability after **cisplatin**. **DNA transfection is not vaccine-mRNA delivery; no vaccine-derived spike exposure of tumour cells is shown; cisplatin is a platinum agent, not VDC/IE's alkylator.** If V2 cites it, tag **exposure mismatch**; confidence it transfers to vaccine exposure **0.05**.

**RELAY TO V2 LANE:** **`POLE`, `HSP90` and `ACSL4` × BNT162b2 / mRNA-LNP returned no relevant hits** in the fetched set. **UNSUPPORTED on a capped search** — the main vaccine-and-cancer query had 1,107 hits and 494 were fetched; the V2-axis query had 763 hits and 498 were fetched. **Coverage is incomplete and that is stated rather than hidden.** **No dataset pointer was found for V2.**

---

## § 10. Relevance to V4 (Immune Watchdog) — immune modulation

**There IS a finding, and it is the antigen one.**

1. ⭐ **A fusion-agnostic antigen candidate now exists where V4 had none.** V4's night-18 pass closed with *"V4 has no validated replacement antigen"* after `VTCN1`/B7-H4 died. **PRAME is a candidate on the antigen axis rather than the surface-ligand axis** — 8/8 in CIC-rearranged vs 2/10 Ewing (PMID 37477762, lead-verified), plus one RNA-seq-confirmed CIC::DUX4 case (PMID 40599504, lead-verified). It is **not a replacement for `CD276`** and must not be written up as one: `CD276` was a **surface** target for antibody/CAR approaches; PRAME is an **intracellular antigen** reachable only through HLA class I. **Different modality, different failure mode.**
2. ⚠⚠ **And it collides head-on with V4's own strongest new mechanism.** The **single IFN-axis deficit** — low class I with low `PSMB9`, low `TAP1` and `CD274` at array background — **is the processing and presentation machinery PRAME depends on.** So the branch with the antigen is the branch that cannot present it. **This is a hazard, it is fusion-contingent, and it predicts failure for PRAME-directed TCR-T and TCR-bispecifics on the D1 branch specifically.** It is **NOT independent of `L-V4-IFN-INPUT`** and must never be counted as a second night for it.
3. **The realistic ceiling on any immunological arm is unchanged and bounded:** pooled ICI ORR **11.7%**, **Ewing 5.9%**, grade 3–5 trAEs **30.7%** in **bone** sarcomas (PMID 43247089), **0.30 that it transfers.** Nothing tonight raises it.
4. **NY-ESO-1 and MAGE-A4 should be de-prioritised as construct antigens for this class** — 1/6 and 0/6 in the only round-cell-adjacent stratum that exists, none trial-eligible, and **no CIC or undifferentiated-round-cell category in the series at all** (coverage gap, not a null).
5. **`NCT06422806` is the closest live chemo-plus-checkpoint test and it does not enrol this phenotype class, names no molecular subtype, and contains no alkylator.** Registry fact only.

---

## § 11. K1 — unresolved for an EIGHTEENTH consecutive night

**Immune-infiltrate data on the index phenotype does not exist.** The closest candidate answer in eighteen nights remains the **PREPRINT — NOT PEER REVIEWED** *"The Tumor Immune Microenvironment of Undifferentiated Spindle and Small Round Cell Sarcomas"* (doi `10.20944/preprints202612.2830.v1`, Europe PMC PPR1403244), which **night 18 established is a LITERATURE REVIEW — no cohort, no assay, no original data — and whose full text was NOT retrieved** (publisher served an Akamai bot page; Europe PMC full text HTTP 500), **so its CIC case count is NOT VERIFIED.** It was **not re-attempted tonight**, per the brief. **It is still the closest thing to a K1 answer in eighteen nights and it is a review, which is itself the finding.**

Tonight's nearest adjacent item does **not** close it: a single **CIC::DUX4 case report with checkpoint-blockade response and minimal baseline infiltration** (PMID 40128305 — the same TMB-0 case). **n = 1.** **K1 stands open. Say it again on night 20.**

---

## § 12. Driver applicability — checked, not assumed (golden rule 9)

**D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping 90% CIs. D1 is not reported as leading. "Not CIC-DUX4" is not claimed — ~26% still holds.** `CASE-BASELINE.md` §5a: **no P0 anchor**; CIC-DUX4-direct evidence discounted to the D1+D2 posterior (~0.42), Ewing/round-cell up-weighted, fusion-agnostic at full weight.

| Lead | Fusion-contingent? | Checked how |
|---|---|---|
| **PRAME as a construct antigen** | **Junction-agnostic as a CONSTRUCT; driver-contingent in EXPECTATION as a biomarker** | The construct encodes a germline-restricted antigen, not a breakpoint — so no junction needs resolving. But the *probability the tumour expresses it* is read off the CIC-vs-Ewing contrast: **8/8 in the CIC class, 2/10 in Ewing, 2/5 in BCOR (which sits inside D4)**. On D1/D2/D3 (~0.51 combined) expect positive; on D4 (0.306) it is a coin flip or worse. ⚠ **Checked, and the honest statement is that it is contingent on a coin-flip driver for its prior — but UNLIKE a junction vaccine it is RESOLVABLE BY A SINGLE CHEAP IHC STAIN rather than by long-read sequencing.** That asymmetry is the lead's main value. |
| **Junction-specific vaccine / junction CAR-T / junction ASO** | **Driver-contingent on a coin-flip driver** | Requires both a real fusion **and** a resolved junction. **Held** per `CASE-BASELINE.md` §5b. Stated here because § 2 is an antigen section and a reader could otherwise slide from one to the other. |
| **NY-ESO-1 / MAGE-A4** | Junction-agnostic; **near-absent in the P1 stratum** | 1/6, 0/6. |
| **Anti-PEG / LNP platform pharmacology** | **Fusion-agnostic, full weight** | Host/platform biology by construction. |
| **Chemotherapy × vaccine immunogenicity** | **Fusion-agnostic, full weight** | Host biology. |
| **Epidemiological detection floor** | **Fusion-agnostic**, but the *rarity input* is CIC-class | The "<1% of sarcomas" ceiling is a CIC-class figure; the ICD-10 blocks are not subtype-resolved either way. |
| **The IFN-axis presentation hazard on PRAME** | **Fusion-contingent** | The deficit was measured on the CIC-DUX4 branch. On D4 it is not established. ⚠ So the hazard and the antigen are contingent on the **same** branch in **opposite** directions — if D1, you probably have the antigen and probably cannot present it; if D4, you probably lack the antigen and the presentation defect is unestablished. **Neither branch gives a clean win, and that is the finding.** |

---

## § 13. `UNEXAMINED` — kept rigorously separate from `UNSUPPORTED`

**`UNEXAMINED` (nobody looked; a coverage gap; NO confidence is assignable):**
1. PRAME, NY-ESO-1 or MAGE-A4 directed interventions vs alkylator response — **any disease**.
2. PRAME expression in the **D4 phenocopy sub-entities** other than BCOR (EWSR1::non-ETS, undifferentiated round-cell).
3. PRAME **peptide presentation** (as opposed to protein expression) in any round-cell sarcoma — the mass-spectrometry immunopeptidomics question.
4. Vaccine → lymphocyte compartment → **alkylator** efficacy (§ 3.1 direction B, alkylator endpoint).
5. Vaccination → neutropenia → **delivered dose intensity** endpoint.
6. Whether BNT122 or mRNA-4157 **contains a PEG-lipid** — beyond PubMed. Sponsor documents, protocols and regulatory submissions **not searched**.
7. Combining a checkpoint inhibitor with cytotoxic chemotherapy, measured against **alkylator** response, in sarcoma.
8. Genomic stability — **no new work tonight**, explicitly not re-confirmed.
9. The antigen-presentation **PREPRINT — NOT PEER REVIEWED**'s full text and supplements.
10. The Korean national series' **mesothelial/soft-tissue confidence interval and its ICD codes**; Pescara's cancer-site strata; the Seoul cohort's figures and supplement.
11. V2's `POLE` / `HSP90` / `ACSL4` axes × mRNA platform **beyond a capped PubMed search**.

**`UNSUPPORTED` / null (looked, with a named search, found no effect — each with what would have had to exist):**
1. **Persistent (≥3 mo) systemic inflammatory elevation after BNT162b2.** Would have required a controlled ≥12-month cytokine/CRP/IFN series in vaccinated vs unvaccinated adults; the longest controlled data reach ~1–6 months. **Bounded to ≤6 months of direct data.**
2. **Human `NFE2L2` perturbation by vaccination count** (p = 0.598, n = 246). Would have required a within-person longitudinal design; this is cross-sectional.
3. **NY-ESO-1 / MAGE-A4 as viable antigens in the Ewing stratum** (1/6, 0/6, none eligible). Would have required ≥30% of cells at ≥2+ in a meaningful fraction.
4. **A vaccine → chemotherapy-outcome effect at pan-cancer level** — weakly; one nasopharyngeal cohort, n = 893, no OS/PFS difference.
5. **An NF-κB-specific human oncogenic-state finding** after mRNA/LNP exposure; the hits are adjuvant-design papers.
6. **A sarcoma-, Ewing- or CIC-specific incidence effect in either direction** — and ⚠ **this one is UNSUPPORTED-BY-UNDETECTABILITY, which is a third thing: not estimable, no confidence assignable to the biology, 0.85 confidence in the power statement itself.**

---

## § 14. Forward Hypotheses

Falsifiers stated **before** any computation.

**[Forward Hypothesis] FH-19-1 — PRAME is a junction-agnostic mRNA-construct antigen for the CIC-class branch, and its presentation, not its expression, is the rate-limiting step.**
*Mechanistic basis.* PRAME is a germline-restricted nuclear antigen presented via proteasome → TAP → HLA class I. It is reported in 8/8 CIC-rearranged sarcomas on whole sections (PMID 37477762) plus one RNA-seq-confirmed CIC::DUX4 case (PMID 40599504), against 2/10 Ewing. Independently, CIC-DUX4 primary tumours carry a **single IFN-axis deficit** spanning class I, `PSMB9` and `TAP1` — i.e. the exact processing chain PRAME requires. The hypothesis is that **a PRAME-encoding construct would prime a response that the tumour cannot be seen by**, and that an MHC-I-priming agent from V3's lane is therefore **upstream of, not parallel to, any PRAME route.**
*Falsifier, pre-stated.* **Fails if `PRAME` transcript is NOT elevated in CIC-DUX4 relative to Ewing** in the DepMap round-cell expression matrix with the branches reported **individually** (ADR-0029 — the pooled set is 24 Ewing + 3 CIC-DUX4 and unsplit it is an Ewing/P1 claim), **or** if `PRAME` sits at or below the array detection floor in CIC-DUX4 primary tumours in GSE60740 (14 tumours / 14 patients), **or** if PRAME protein is reported positive at comparable frequency in a class-I-competent round-cell comparator. ⚠ **Note the ADR-0033 bound before anyone runs it: the CIC expression branch is 3 lines / 2 PATIENTS and the CRISPR branch is n = 0, so any DepMap read here is a 2-patient read and any CRISPR read anywhere is an Ewing-proxy P1 number.** **Not computed tonight.** Tier `Theoretical`. Confidence 0.30.
*Why it has not been tested.* The two literatures are separate: the PRAME series is a diagnostic-pathology paper and the IFN-axis deficit is a transcriptomic branch contrast from this project's own sims. **Nobody has had both on the desk at once.**

**[Forward Hypothesis] FH-19-2 — PRAME immunohistochemistry is a cheap class-level discriminator between the CIC class and the Ewing-like class, and would move the driver posterior more per dollar than any sequencing.**
*Mechanistic basis.* 8/8 vs 2/10 vs BCOR 2/5. If that contrast is real, a single stain carries real likelihood-ratio information about D1-vs-D4 — the pair that is currently tied at 0.311 / 0.306 with overlapping CIs, and which long-read WGS is otherwise the only route to separating.
*Falsifier, pre-stated.* **Fails if a second independent series of ≥20 CIC-rearranged and ≥20 Ewing cases does not reproduce a PRAME frequency difference of at least 2-fold**, or if the 8 cases in PMID 37477762 turn out on full-text reading to be labelled by morphology alone without molecular confirmation (ADR-0032 — **the labelling provider is single and unverified**), or if PRAME proves equally frequent across undifferentiated mesenchymal tumours generally, which the paper's own "imperfect specificity" framing and its 11/11 myxoid liposarcoma, 11/11 synovial and 5/5 SMARCA4-deficient results **actively suggest it might.**
*Pre-registered caution against my own enthusiasm.* **This is 18 patients.** Fisher's exact on 8/8 vs 2/10 gives p ≈ 0.001, and **arithmetic on 18 cases is not support** — it is arithmetic. **A diagnostic-discriminator claim is NOT a therapeutic claim and must not be promoted into one.** Tier `Theoretical`. Confidence that it replicates at ≥2-fold: **0.45**.
*Alkylator call:* **`UNEXAMINED`** — a diagnostic stain does not touch the response, but no one has examined it and I will not default to `UNTOUCHED`.

**[Forward Hypothesis] FH-19-3 — the undetectable-by-construction epidemiology is itself testable, via a histology-resolved registry rather than an ICD-10 block.**
*Mechanistic basis.* Every "no signal" statement in this lane is bounded by the fact that **ICD-10 morphology blocks do not separate CIC-rearranged from other sarcomas**, so the 21,719-case soft-tissue block cannot resolve a 2-fold effect in an entity at <1% of sarcomas. A **pathology-registry** design keyed on morphology codes plus molecular confirmation — not an insurance-claims block — would have a different and computable floor.
*Falsifier, pre-stated.* **Fails if a national pathology or sarcoma registry with molecular subtyping and vaccination linkage cannot be identified**, in which case the correct output is `UNEXAMINED` with the registries named, never "no such data exist" (ADR-0026). **Searched: PubMed. NOT searched: national sarcoma registries directly, EUROCARE, RARECARE, the Dutch/Nordic pathology registries.** Tier `Theoretical`. Confidence such a linkage exists and is reachable: **0.20**.
*Alkylator call:* **`UNTOUCHED`** — a registry study is an observational design and cannot touch a treatment response. This is the one `UNTOUCHED` in the forward lane that is safe by construction rather than by examination, and it is labelled as such.

---

## § 15. What I could not establish

- **Whether the 8 "CIC-rearranged sarcoma" cases in PMID 37477762 were molecularly confirmed.** I read the abstract live; **I did not reach the full text.** Under ADR-0032 the labelling provider is single and unverified. **This is the single load-bearing assumption of the night.**
- **PRAME at adequate `n` in the index phenotype class, or in any D4 sub-entity other than BCOR.** Nine patients across two providers is what exists.
- **PRAME peptide presentation** (immunopeptidomics) in any round-cell sarcoma — not searched beyond PubMed titles/abstracts.
- **CTA expression in CIC-rearranged or undifferentiated round-cell sarcoma at adequate `n`** for NY-ESO-1 / MAGE-A4 — the category is **absent** from the only series with a round-cell stratum.
- **Any sarcoma-stratified chemotherapy × vaccine dataset**, and no drug-level data for ifosfamide, cyclophosphamide, vincristine, doxorubicin or etoposide specifically.
- **Whether mRNA-4157 or BNT122 contains a PEG-lipid** — still unresolved; no abstract states the composition.
- **Live regulatory status of afamitresgene autoleucel and letetresgene autoleucel.** Not checked tonight; `[VERIFY]`.
- **The Korean series' soft-tissue stratum confidence interval and ICD code list**, the Seoul cohort's lag and healthy-vaccinee analyses, and the antigen-presentation **PREPRINT — NOT PEER REVIEWED**'s full text and supplements. Europe PMC returned **HTTP 500** on the preprint full text and Research Square served the abstract plus a stub; **one attempt each, then stopped, per the brief.**
- **The publisher page for the Cureus CTA series returned a Cloudflare 403.** One attempt, then the text was taken from NCBI PMC instead — which worked.
- **Search caps, stated rather than hidden.** The main vaccine-and-cancer query returned 1,107 hits and 494 were fetched; the V2-axis query returned 763 and 498 were fetched. **Coverage is incomplete.** One retrieved record was not read: **42330421** (*Cancer Discovery* 2026).
- **`K1` is not closed** and nothing tonight closes it.

### § 15.1 Red-team pass (ADR-0017), one pass, results recorded

1. **Load-bearing assumption.** That the 8 cases labelled CIC-rearranged in PMID 37477762 are genuinely CIC-rearranged. Everything in § 2.1–2.3 and both leading forward hypotheses rest on it.
2. **Disconfirmation — did I search for it as hard as for support?** Yes, and the search returned what *looked* like a direct refutation (PMID 40599504 asserting PRAME has never been reported in CIC sarcoma) which **inverted into weak support** once both papers were read. I found **no series reporting PRAME-negative CIC sarcoma.** **Not searched:** Human Protein Atlas, proteomics repositories, ArrayExpress.
3. **Alternative hypothesis, outside this lane.** **PRAME positivity may be a general property of poorly differentiated / dedifferentiated mesenchymal tumours rather than anything CIC-specific** — the paper's own "imperfect specificity" framing plus 11/11 myxoid liposarcoma, 11/11 synovial, 7/7 embryonal RMS, 5/5 SMARCA4-deficient and 20/20 melanoma point that way. **This is a diagnostic-pathology hypothesis and it fits none of V1–V4.** Flagged, **not forced into a vector**, and **not proposed as a fifth vector** (golden rule 8).
4. **Flip test.** If the labels are wrong the claim collapses to "PRAME is expressed in some round-cell sarcomas," FH-19-2 dies outright and FH-19-1 survives only as a presentation-biology argument. **Both forward hypotheses are therefore tagged assumption-contingent and labelling-provider-contingent.**
5. **Steer audit.** The brief named PMID 43252078 "the single most on-task item of the night." **I tested it rather than confirmed it, and it came back largely negative for this class** (§ 2.4). PRAME was **not** in the steer; it was found by searching outward from it. ⚠ **The bias I must name against myself: PRAME rescued a night whose steered item underdelivered, which is precisely the condition under which a lead gets over-promoted.** It is held at 0.70 / 0.55 / 0.10 and at `n = 9` for that reason, and `BREAKTHROUGH CANDIDATES` is `none`.

---

## § 16. Verification, grounding and tooling record (2026-12-30)

**Read live from NCBI this session (every PMID printed in this file as a lead-verified claim):** **43252078**, **43247692**, **43247089**, **37477762**, **40599504**, **42919412**, **41013858**. **Full text from PMC:** **PMC13916490** (Cureus CTA series; 111,260 B fetched; Ewing row, the "no Ewing met the threshold" sentence, the three eligible non-synovial tumours and the myxoid-liposarcoma self-criticism all read directly). Every other PMID in this file is **carried from a specialist at abstract level and is marked as such** — the specialists each re-fetched their own from NCBI this session; I did not independently re-resolve all of them. **Zero fabricated identifiers.**

**ClinicalTrials.gov API v2, 2026-12-30T00:33Z:** `NCT06422806` **HTTP 200**, RECRUITING, `lastUpdatePostDate` 2026-12-29 **ACTUAL**, `statusVerifiedDate` 2026-09, Phase 3, enrolment 365 ESTIMATED — **lead-verified independently of the specialist.** **`search_by_eligibility` was NOT used** (forbidden, `SCOPE.md` §4.3+§4.5 and `permissions.deny`). **No investigator was contacted and no email was sent.** **No budget spent on archive.org** (twelfth consecutive nil, by declaration rather than by test).

**Grounding:** `openmed_ner.py --team mrna-vaccine-lead` **exit 0**, **69 entity rows**, written to `night19/grounding.tsv`. `PRAME` 0.925, `CIC-rearranged sarcomas` 0.862, `SLFN11` 0.941, `TAP1` 0.931, `PSMB9` 0.946, `LINE-1` 0.952, `CYP2B6` 0.938, `BNT162b2` 0.787/0.762. **Coverage notes, recorded with no score invented:** `NFE2L2` grounded only as the two-token span `NFE2L2 Nrf2` (0.908); `mRNA-4157` scored **0.445** and `PEG-lipid` **0.379**, both below any useful bar — **a NER coverage gap on investigational-product and formulation names**, consistent with the cell-line-identifier gap recorded on nights 17 and 18. Grounding is **not** fact-checking and cannot tell me a status changed. Specialist grounding: both **exit 0**.

**Research-assist models — navigation only, and ⚠ two independent failure modes recorded tonight.**
- `entail` returned **`neutral` 0.8013** (entailment 0.0623) for *"PRAME immunohistochemistry was positive in 8 of 8 CIC-rearranged sarcomas and in 2 of 10 Ewing sarcomas"* against the PMID 37477762 abstract — **a claim that is present VERBATIM in that abstract.** I re-read the source, as the mandate requires, and the claim holds. **The model fails on numeric claims embedded in long enumerations.**
- The specialist independently recorded the **opposite** failure: `entail` scored an **association-only** paper as entailing *"vaccination causes cancer"* at **0.97**, and under-scored a direct contradiction as `neutral`. Both were re-read by hand.
- **Two failure modes in opposite directions in one night. A score is not a tier, not a citation, not a verification, and it never clears a `[VERIFY]` — only reading the live source does.** Other entailment results, for the record and for nothing else: 42919412 `entailment` 0.9951, 43252078 0.9092, 41013858 0.9946.

**No simulation was run. No `sims/` directory was created, so Sim 50 remains unused and is still available to the next lane.** No dataset was fetched, no checksum was computed and **none is claimed.** `dispatch.py gate` and `ready` were **not run** — this was a solo-lane dispatch and neither can exit 0 tonight.

---

## § 17. What this team had to disregard in its own agent definition

Night 17 itemised **15 items** in `.claude/agents/mrna-vaccine-lead.md`. **The mandate has since moved to `agent-mandates/mrna-vaccine-lead.md`** (ADR-0036), which I read tonight as my authoritative instruction set, and **most of those 15 are fixed there** — it now carries the `SCOPE.md` block, the UNEXAMINED-vs-NULL table, the phenotype lens with the CYP reason spelled out, the method-discipline ADRs, interaction class 9, and the no-blocker correction. **That is a real improvement and is recorded as such.** Four residual items, **recorded not fixed** (I did not edit any mandate tonight, per the brief):

1. ⚠ **`sarcoma-contract` — the skill the mandate itself tells me to load first — still carries four stale numbers**, exactly as night 17 found: cryptic CIC-DUX4 at *"~26%"*, FISH false-negative at *"14–46%"*, CIC-DUX4-direct discounting at *"~0.36"*, and tazemetostat withdrawn *"2026-03-09"*. `CASE-BASELINE.md` says **D1 0.311**, **14–43%**, **~0.42**, and the effective withdrawal date is **2026-06-22**. **A reader following the contract literally still carries four wrong numbers, two nights later.** None is load-bearing for this team. **`.claude/` is unwritable from an unattended run, so this is the second consecutive night it is recorded rather than fixed.**
2. **`sarcoma-chemo-interactions` still lacks interaction class 9** (exposure-LOWERING: intestinal OATP1A2/OATP2B1 uptake inhibition, anchor PMID 43009441; counter-example oral etoposide PMID 39713774). Carried by hand again; **it does not apply** — an intramuscular vaccine is not an oral OATP inhibitor and no direct chemical reactivity with the backbone agents is documented.
3. **The `sarcoma-output-schema mrna-vaccine-lead` schema is still thinner than the mandate** — no per-claim confidence, no kill criteria, no alkylator call, no UNEXAMINED/UNSUPPORTED split, no register rows. All added here from the brief and the mandate.
4. **Specialist output path still disagrees between the mandate (`vN/`) and the schema skill (no `vN/`).** Tonight I used **`night19/`** rather than either, because the run number from `dispatch.py` is **v6** while night 17's specialists are in **`v7/`** — using `v6/` would file night 19's work *below* night 17's, and using `v7/` would clobber it. **A night-named directory is unambiguous and clobbers nothing. Flagged for the orchestrator as a naming decision taken without asking;** the alternative was writing into a version number that reads as older than the work it supersedes.

**One addition to the mandate I would propose rather than make** (brief: propose, do not edit): the mandate's § "The goal everything is ranked against" names the anti-PEG and TMB questions as the two concrete answerable items in the fifth in-scope area. **It should name a third: *what antigen would the construct encode?*** That question was never in the file, it is the one that produced tonight's only positive result, and a lane reading the mandate literally would not have asked it.

---

## § 18. `§ PROPOSED REGISTER ROWS`

**Proposed — I did not write to `leads-register.md` or `findings-ranking.md`.** Columns match that file exactly: Lead / What / Night / Confidence / Tier / Independent of prior night? / Kill criterion / Status+notes.

| **L-MRNA-PRAME-CIC** | **PRAME protein is expressed in 8/8 CIC-rearranged sarcomas vs 2/10 Ewing sarcomas on whole tissue sections — a junction-agnostic cancer-testis antigen where V4 has had none** | **19** (2026-12-30) | **0.70** that PRAME is expressed in most CIC-rearranged sarcomas (8/8 in PMID 37477762, re-verified live, plus one RNA-seq-confirmed CIC::DUX4 case in PMID 40599504, also re-verified live = **9/9 across two independent providers**); **0.55** that it is differentially higher than in Ewing; **0.10** that a PRAME-directed construct would produce tumour control in this class | `Mechanistic` (human tissue IHC; the contract has no slot for an interventionless human expression series — do **not** let "human" promote it) | **data — NEW AXIS, nothing in this lane had examined antigen identity before tonight** | **No PRAME elevation in CIC-DUX4 vs Ewing with the branches reported INDIVIDUALLY (ADR-0029), or PRAME at/below array floor in CIC-DUX4 primary tumours, or no ≥2-fold replication in a second series of ≥20+≥20 cases** | **`EXPLORING` (1 night).** Assay: IHC clone **QR005**, whole sections, 350 tumours / >50 histotypes. **`n_patients` = 8 (CIC) and 10 (Ewing); `n_both` for the contrast = 18.** ⚠ **ADR-0032: the entity labels come from the authors' own pathology, a SINGLE provider, and the full text was NOT reached — recorded as single-provider, never as agreement.** ⚠⚠ **Read against `L-V4-IFN-INPUT`: PRAME is a nuclear antigen needing proteasome→TAP→HLA-I, and the CIC branch's ONE IFN-axis deficit (low class I + low `PSMB9` + low `TAP1` + `CD274` at background) is exactly that chain — so the branch with the antigen is the branch that cannot present it. NOT INDEPENDENT of `L-V4-IFN-INPUT`; never count it as a second night for that row.** Alkylator call: **`UNEXAMINED`.** |
| **L-MRNA-PRAME-NOVELTY-DEFECT** | **A peer-reviewed 2025 case report's novelty claim is FALSE: it states PRAME has never been reported in CIC-rearranged sarcoma, two years after a series reported 8/8** | **19** (2026-12-30) | **1.00 — both sides re-fetched from NCBI tonight.** PMID **40599504** (*Cureus* 2025) asserts it twice; PMID **37477762** (*Virchows Arch* **2023**) reports 8/8, 4 diffuse | **NONE — a provenance fact** | **direction** (an audit turned outward onto new sources instead of inward onto the Era-A spine) | n/a | **`OBSERVATION`.** ⚠ **A defect class this project has only ever found in its OWN files, now found in the external peer-reviewed literature — and a grep could not have found it; only reading both papers did.** ⚠ **It cuts BOTH ways: the 2025 paper cannot support novelty, but it IS an independent second-provider confirmation of the expression, with RNA-seq-confirmed CIC::DUX4.** |
| **L-MRNA-CTA-NYESO-MAGEA4-ABSENT** | **NY-ESO-1 and MAGE-A4 are near-absent in the only round-cell-adjacent stratum that exists, and the index phenotype's category is absent from the series entirely** | **19** (2026-12-30) | **0.10** that either is a viable construct antigen for this class — and **that 0.10 is a bound from a 6-case stratum, not a measurement.** Ewing **1/6** NY-ESO-1, **0/6** MAGE-A4, **none trial-eligible**; the series' own sentence, read in PMC: *"No leiomyosarcoma, rhabdomyosarcoma, myxofibrosarcoma, or Ewing sarcoma met the threshold for either antigen"* | `Mechanistic` (human tissue IHC) | **data** | **A round-cell or CIC series reporting either antigen at ≥30% of cells at ≥2+ in a meaningful fraction** | **`STALLED` on availability. ADR-0026: searched = PMID 43252078 in full (PMC13916490). NOT searched = Human Protein Atlas, proteomics repositories, ArrayExpress, the three CIC survival cohorts' supplements.** ⚠ **There is NO CIC-rearranged and NO undifferentiated-round-cell category in the 64 — a COVERAGE GAP, not a null.** Assay: **TMA** (not whole sections), clones E978 / CPTC-MAGEA4-1, positivity >5%, eligibility ≥2+ in ≥30%, **scoring unblinded to diagnosis.** Alkylator call: **`UNEXAMINED`.** |
| **L-MRNA-OSTEO-DELIVERY-NIL** | **The osteosarcoma ICB review contains NO LNP and NO mRNA-vaccine content — the brief's own delivery pointer was empty** | **19** (2026-12-30) | **0.95 on the absence** (PMC13912709 read in full by the specialist; 0 hits for LNP and for mRNA vaccine) | **NONE — a content fact about a review** | **direction** (a pointer tested rather than assumed) | n/a | **`KILLED` as a source for this lane.** ⚠ **`K-19-B` FIRED against the brief's own expectation.** Its delivery material is responsive hydrogels, 3D-printed scaffolds and biomimetic nanoplatforms — **all preclinical, all implant-placed or externally triggered, none a route that reaches a small well-perfused lung nodule**, which is this phenotype's relapse compartment. **A review is not evidence of its own claims.** |
| **L-MRNA-EPI-CANNOT-SEE** | **UPDATE — the power statement is now computed on a REAL STRATUM COUNT instead of a class upper-bound incidence rate, and this lane's own night-17 wording is corrected** | **19** (2026-12-30) | **0.85, up from 0.80.** The Korean national series (PMID **42919412**, 36,024,394 individuals, 176 months) **does** carry ICD-10 strata with counts — **bone 9,247, mesothelial/soft-tissue 21,719** — with bone **RR 0.923 (99% CI 0.714–1.195)**, consistent with the abstract's 0.923 lower bound. Floor: **excludes a CIC-restricted effect only above ~3-fold at a 5%-of-category share, and above 10–24-fold at the "<1% of sarcomas" ceiling** | **NONE — a power statement** | **data** (full text vs night 17's abstract) **AND direction** (an attempt to falsify this lane's own claim) | **A study with a histology-resolved sarcoma stratum and an actual count, not an ICD-10 block** | **`OBSERVATION`.** ⚠⚠ **`K-19-D` FIRED AGAINST THIS LANE'S OWN NIGHT-17 STATEMENT.** Night 17 wrote *"none of the studies found reports a sarcoma stratum with a count"*; **that is wrong and is RECORDED, not retro-edited** (ADR-0025 §1). ⚠⚠ **The conclusion survives with a better basis: "the instruments cannot see an effect this small," NOT "no effect." For a disease at this incidence those are completely different statements and the literature supports only the first.** ⚠ A **bone** block is not a round-cell stratum; CIC-rearranged sarcoma is predominantly **deep soft tissue**, and ICD-10 morphology blocks do not separate it from other sarcomas. |
| **L-MRNA-SEOUL-POSITIVE-NOSARC** | **The one large peer-reviewed cohort reporting POSITIVE cancer associations after vaccination has no bone and no soft-tissue stratum at all** | **19** (2026-12-30) | **0.75** that its associations are mostly detection/surveillance bias rather than causal (1-year window, health-system-encounter design); **0.02** that the design can say anything about sarcoma. Reported HRs: thyroid 1.351, gastric 1.335, colorectal 1.283, lung 1.533, breast 1.197, prostate 1.687; n = 8,407,849 | `Dietary-Observational` (nearest rung — association-level, no mechanism; **used for the rung, not the diet**) | **data** | **A histology-resolved sarcoma stratum with events in this or any comparable cohort** | **`OBSERVATION`.** ⚠ **Recorded deliberately so this lane cannot be read as one-sided: the paper is real, large, peer-reviewed and positive in direction, and it is NOT dismissed here — it simply cannot see this phenotype class in either direction.** Only Kaposi sarcoma appears, with no events. **Vaccine advocacy and anti-vaccine framing are both out of scope.** `[VERIFY]` — I did not read the full text and cannot confirm the absence of lag/healthy-vaccinee analyses. |
| **L-MRNA-CHEMO-VAX-MAGNITUDE** | **Cytotoxic chemotherapy lowers mRNA-vaccine antibody MAGNITUDE but does not prevent seroconversion — and the reverse direction is UNEXAMINED** | **19** (2026-12-30) | **0.75** that chemotherapy lowers magnitude at class level; **0.10** that it prevents a response; **no confidence assignable** to the reverse direction | `Clinical-Trial` / `Mechanistic (human observational)` by study | **data — a NEW axis for this lane** | **A sarcoma-stratified or alkylator-specific cohort showing seroconversion failure, or any study measuring vaccination's effect on cytotoxic efficacy** | **`EXPLORING` (1 night).** Vax-On (**34942438**) alkylators/topoisomerase inhibitors lowered magnitude, effect on seroconversion not retained at 8 weeks post-dose-2; Vax-On-Profile (**35461110**) chemotherapy lowered all lymphocyte subsets and counts predicted seroconversion; seroconversion stays ~65–97%. **All abstract-level `[VERIFY]`; none of 21 sarcoma/paediatric/AYA records is sarcoma-stratified.** Alkylator call: **`UNTOUCHED` 0.60 for direction A** (chemo→vaccine, which does not touch the response), **`UNEXAMINED` for direction B.** |
| **L-MRNA-DOSEINTENSITY-HAZARD** | **FORWARD/HAZARD — vaccination → neutropenia → reduced delivered dose intensity is the one route that could blunt an alkylator response with NO pharmacokinetic change** | **19** (2026-12-30) | **0.10 that it operates** | `Theoretical` | **assumption** | **A cohort reporting delivered dose intensity or cycle delay by vaccination status** | **`EXPLORING` (1 night).** ⚠ **Named explicitly so a later night cannot mistake its absence for its refutation.** Support is **two confounded observational series only.** ⚠ **This is the form of blunting this lane is LEAST equipped to detect, because night 17 examined pharmacokinetics and this route has none.** Alkylator call: **HAZARD CANDIDATE, `UNEXAMINED` at the endpoint.** |
| **L-MRNA-ENTAIL-BIDIRECTIONAL-FAIL** | **The `entail` research-assist model failed in BOTH directions on one night** | **19** (2026-12-30) | **1.00 — both failures reproduced and re-read by hand** | **NONE — a tooling fact** | **method** | n/a | **`OBSERVATION`.** It returned **`neutral` 0.8013** for a claim present **VERBATIM** in its premise (8/8 and 2/10 in the PMID 37477762 abstract — fails on numerics inside long enumerations), while the specialist independently recorded it scoring an **association-only** paper as entailing *"vaccination causes cancer"* at **0.97** and under-scoring a direct contradiction as `neutral`. ⚠ **Opposite failure modes, same night. Reinforces ADR-0024: navigation only — a score never clears a `[VERIFY]`.** ⚠ Night 17 already had one `contradiction` hit (Barda, 0.81) that was CORRECT; **the tool is not uniformly wrong, which is what makes it dangerous.** |
| **L-MRNA-V2-CITATION-DEFECT** | **CARRIED UNCHANGED — not re-audited, and no night credited** | **19** (2026-12-30) | **1.00, carried from night 17; NOT re-earned** | **NONE — a provenance fact** | **`NO — same run` on all four axes.** Data: same file. Method: no second method exists. Assumption: none to vary. Direction: **night 17 already took it.** | n/a | **`OBSERVATION`, carried.** ⚠ **The re-audit was DECLINED DELIBERATELY after applying the independence test to this lane's own work** (§ 0.1). A fifth consecutive defective vector spine is a **base rate, not a finding**. `mrna-vaccine-summary-v2.md` was **not touched** and Era-A files are **not retro-edited** (ADR-0025 §1). **Do not count night 19 toward this row's multi-night total.** |
| **L-W1-K1 (K1)** | **Immune-infiltrate data on the index phenotype does not exist — EIGHTEENTH consecutive night** | **19** (2026-12-30) | n/a — a coverage statement | **NONE** | **`NO — same run`** (restated per the brief; not re-investigated) | n/a | **`STALLED`.** The closest candidate remains a **PREPRINT — NOT PEER REVIEWED** that **night 18 established is a LITERATURE REVIEW** with no cohort, no assay and no original data, whose **full text was NOT retrieved** and whose **CIC case count is NOT VERIFIED**. **Not re-attempted tonight, per the brief.** Tonight's nearest adjacent item is **n = 1** (PMID 40128305). **Say it again on night 20.** |

### Proposed, not written: one ADR and one mandate edit

- **ADR-0038 (proposed, not written — the brief reserved numbering to the orchestrator):** *An external peer-reviewed source's own novelty or priority claim is a claim to verify, not a fact to carry.* Tonight's § 2.2 is the motivating instance: a 2025 case report asserting a finding "has not been reported" two years after a 2023 series reported it 8/8. The project's three citation audits all looked **inward** at this repository's files; this defect class lives **outward**, in the sources, and **a grep over our own files cannot see it.** The remedy is cheap — when a cited paper's value rests on being *first*, search for the thing it says does not exist.
- **Mandate edit (proposed, not applied):** add to `agent-mandates/mrna-vaccine-lead.md` § "The goal everything is ranked against" a **third** concrete answerable question — ***what antigen would the construct encode?*** — alongside the TMB and anti-PEG items. It is not in the file, it produced tonight's only positive result, and a lane reading the mandate literally would not have asked it.

---

**BREAKTHROUGH CANDIDATES: none.**

Tonight produced one genuinely new positive lead — **PRAME, 9/9 in the CIC class across two independent providers, a junction-agnostic antigen in a lane that had none** — and it is **one night old, rests on eight molecularly-unconfirmed labels from a single pathology provider, and collides directly with the IFN-axis presentation deficit on the very branch where the antigen is densest.** Its headline contrast is arithmetic on **18 patients**. The night's two cleanest results are **negative and both fired against this lane's own brief**: the osteosarcoma delivery review is empty of LNP content, and NY-ESO-1 / MAGE-A4 are near-absent in the only round-cell-adjacent stratum that exists. A third fired **against this lane's own night-17 wording** — a sarcoma stratum with a count does exist, and the conclusion survived with a better basis rather than being rescued. **One night is one night. Nothing here should reach the owner.**

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a testing or treatment recommendation.*

