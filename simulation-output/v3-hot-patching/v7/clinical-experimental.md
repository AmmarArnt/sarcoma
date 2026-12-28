# V3 PROTAC / ASO Specialist — Clinical / Experimental Track (Run 7, night 17)

**Clinical / Experimental — not naturally achievable; for awareness only.**

Date-stamp for every registry, regulatory and literature status in this file: **2026-12-28** (access date), unless another date is given. Supersedes nothing: `v6/clinical-experimental.md` (2026-12-26) and `v3/clinical-experimental.md` (2026-06-14) are retained as baselines; their defects are **recorded** here (§1), not edited in place (ADR-0025 §1).

**Summary.** Covers: a live re-verification of every ASO / degrader / induced-proximity, p300/CBP, BET, EZH2/PRC2 and CDK programme named in the v6 file (50 NCT records re-read from `clinicaltrials.gov/api/v2`, the Federal Register, openFDA and the EMA centralised-medicines list); the first read of the posted CCS1477 solid-tumour results; a **BLUNT / PROTECT / UNTOUCHED call against the alkylator response on every advanced candidate**; and an explicit lung-reachability section for oligonucleotides and degraders. Excludes: any construct that is not a published construct or registered trial (the only unbuilt items are tagged `[Forward Hypothesis]`, R0); anything about an individual's care, regimen, dose or timing (`SCOPE.md`); dietary and other V3 sub-tracks.

**Confidence: medium.** Registry, Federal Register, openFDA and EMA status were read live (high confidence in the status lines). Biology rests mostly on abstract-level preclinical papers; no CIC-direct evidence exists for BET, EZH2 or any ASO; and the driver is unresolved (D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, overlapping 90% CIs; neither leads; "not CIC-DUX4" is not established). The alkylator-lens calls are **mechanistic inferences from other tumour types and carry low confidence**.

Case framing (`CASE-BASELINE.md`, Era B): no P0 anchor. CIC-DUX4-direct evidence is discounted to ≈ D1+D2 (≈0.42); Ewing / fusion round-cell evidence is up-weighted; fusion-agnostic evidence keeps full weight. Resolving the driver (long-read WGS + RNA-seq > DUX4 IHC > methylation by EVSI, Sim 8) is the highest-value *information* gain for this phenotype's option space — a value-of-information statement about the phenotype, **not** a testing recommendation; which test anyone has, and when, belongs with a treating clinician.

---

## 0. What changed since the 2026-12-26 file

**Core headline unchanged: no published or registered CIC-DUX4 ASO, siRNA, shRNA-therapeutic, junction construct or fusion-directed degrader exists in what I searched (§6).** Two days after v6, nothing in the status lines of the entries below moved.

| # | Change | Where |
|---|---|---|
| 1 | **Every NCT status in v6 §5 re-read live.** Each `lastUpdateSubmitDate` I compared equals the one v6 recorded on 2026-12-26 (compared by eye, v6 §5 entries only). One record had no v6 counterpart worth a status change: **NCT02389244 (REGOBONE) is `COMPLETED`, last submit 2026-07-17, `hasResults: false`** — the CIC cohort is *results pending, not negative*. | §2 |
| 2 | **CCS1477 solid-tumour results (NCT03568656, posted 2026-09-25) read at summary level** — v6 had them unread. No sarcoma named in the registry conditions; serious adverse events include haematological terms. | §3.1 |
| 3 | **Tazemetostat Federal Register text re-read this session** (91 FR 37120, doc 2026-12367): verbatim *"Approval is withdrawn as of June 22, 2026"*; Epizyme notified FDA on **2026-03-06** of an increased second-primary-malignancy rate and of its US withdrawal; Epizyme *voluntarily requested* withdrawal and waived expedited procedures. **EMA gap discharged:** v6 could not say "never authorised in the EU" because the EPAR index was unsearched; the EMA centralised-medicines JSON (2,778 records, timestamp 2026-12-27T18:02:43Z, includes Withdrawn / Application withdrawn / Refused / Opinion) was searched tonight and returns **no record** for tazemetostat, valemetostat, inobrodib or vepdegestrant. | §3.3 |
| 4 | **First FDA-approved PROTAC:** vepdegestrant (ER degrader, NDA 219835, ORIG-1 approved 2026-05-01 per openFDA `drugsfda`, last_updated 2026-12-22). Irrelevant target; relevant as modality-maturity evidence for oral degraders. | §5.1 |
| 5 | **DT2216 platelet-sparing now sourced** (PMID 41225624, phase 1, n = 20, VHL-recruiting). v6 FH-C had to withhold this claim. | §3.6 |
| 6 | **New registrations not in v6:** NCT06586957 (NKT3964, uncharacterised target, includes a doxorubicin combination arm), NCT07244835 (DEG6498, uncharacterised), NCT06964009 (DT2216 + paclitaxel, ovarian). None has a sarcoma arm. | §3.9 |
| 7 | **Flag to lead (outside my lane, material to `CASE-BASELINE.md` §8):** PMID 41554678 (*Cancer Med* 2026, CanSaRCC, n = 27) reports RECIST chemotherapy responses in CIC-rearranged sarcoma. | §7 |
| 8 | **Caution on a registered CIC-eligible combination:** the MEK inhibitor partner in NCT05253131 runs against PMID 32788348 (MAPK-ERK activation *degrades* CIC-DUX4). | §3.2 |

---

## 1. Defect register (recorded, not quietly fixed)

**Carried from v6 (all still stand):** D1 dCBP-1 misattributed to PMC8511258 (it is iP300w) → **June Forward Hypothesis 2 RETRACTED**; D2 PMC10814785 / PMID 38275898 contains **0** mentions of BRD4, EZH2 or CDK4 → **not re-cited here for any claim**; D3 ARV-771 is PMID **27274052** (27274050 is an unrelated paper); D4 tazemetostat dates (2026-03-06 notification / 2026-03-09 announcement / 2026-06-22 approval withdrawn; not worldwide); D5 June "implication for this patient" section breaches `SCOPE.md`; D6 NCT03936465 "includes Ewing" unsupported by the registry record (conditions: Solid Tumor Childhood / Lymphoma / Brain Tumor Pediatric — re-read tonight, unchanged).

**Found tonight in v6 (recorded, not edited in v6):**

| # | v6 statement | What tonight's source shows | Consequence |
|---|---|---|---|
| D7 | v6 FH-A *Statement* cites PMID 38275898 for "CIC::DUX4 acts mainly through direct p300 interaction" | The paper is p300-centric (v6's own grep: 77 mentions) but is the same paper v6 D2 shows was misattributed on three other claims. The *scaffolding* sentence ("inhibitors leave p300 as a scaffold") has **no source in either file** | FH-A is carried below as **Theoretical** with 34642317 / 41299516 / 40093518 as its only citations; the scaffold clause is marked unsourced |
| D8 | v6 §3 "Four records … still RECRUITING (NCT05627232 …): arm not verified" | Re-read tonight (§2): all four are `RECRUITING`, none is sarcoma; tazemetostat is listed as an intervention in two of them; whether it is dosing is **not established** | Recorded as an unresolved registry-vs-regulatory discrepancy; not asserted |
| D9 | v6 §5.1 inobrodib solid-tumour row "results posted, **unread**" | Read tonight at summary level (§3.1) | Updated; not an error, a gap closed |

No numerical defect was found in v6's registry quotes. CAMPFIRE (NCT05440786) was re-read: frequentist median PFS **2.79 months (95% CI 1.74–13.32) vs 2.89 months (1.25–5.13)**, Bayesian analysis `NA` — matches v6.

---

## 2. Registry status — re-read live 2026-12-28 (`clinicaltrials.gov/api/v2/studies/<NCT>`)

Perishable from 2026-12-29. "Submit" = `lastUpdateSubmitDate`. Enrolment is as the API returned it (ACTUAL / ESTIMATED).

| NCT | Agent / setting | `overallStatus` | Submit | Phase | Enrolment | Results posted |
|---|---|---|---|---|---|---|
| NCT06403436 | TT125-802 (CBP/p300 bromodomain), advanced solid tumours | **COMPLETED** | 2026-07-06 | P1 | 45 A | no |
| NCT04068597 | Inobrodib (CCS1477), haematological | RECRUITING | 2026-06-19 | P1/2 | 250 E | no |
| NCT03568656 | CCS1477, advanced tumours | **COMPLETED** | 2026-09-01 | P1/2 | 219 A | **yes (posted 2026-09-25)** |
| NCT07772024 | Inobrodib + pomalidomide + dex, myeloma | RECRUITING | 2026-11-19 | P3 | 450 E | no |
| NCT07096778 | Inobrodib + pom + dex, myeloma | RECRUITING | 2026-09-16 | P2 | 100 E | no |
| NCT06785636 | Pocenbrodib, mCRPC | RECRUITING | 2026-08-18 | P1/2 | 120 E | no |
| NCT05488548 | EP31670 dual BET + CBP/p300 | **UNKNOWN** | 2025-01-12 | P1 | 75 E | no |
| NCT04575766 | FT-7051, mCRPC | TERMINATED ("Sponsor Decision") | 2023-08-08 | P1 | 25 A | no |
| NCT02419417 | BMS-986158, selected advanced cancers | COMPLETED | 2022-05-23 | P1/2 | 83 A | yes |
| NCT03936465 | BMS-986158 / BET inhibitors, paediatric | COMPLETED | 2024-10-01 | P1 | 41 A | no |
| NCT03205176 | AZD5153, solid tumours incl. lymphoma | COMPLETED | 2021-05-05 | P1 | 49 A | no |
| NCT02259114 / NCT02698176 | Birabresib (MK-8628) | COMPLETED / TERMINATED ("limited efficacy and not due to safety reasons") | 2021-01-07 both | P1 | 47 A / 13 A | yes / yes |
| NCT05253131 | Selumetinib + ZEN-3694 ± durvalumab, sarcomas (UAB; CDMRP, CHOP) | **RECRUITING** | 2026-08-21 | P2 | 41 E | no |
| NCT07944105 | ZEN-3694 + radiation, UPS/MFS | NOT_YET_RECRUITING | 2026-11-16 | P1/2 | 57 E | no |
| NCT04840589 | ZEN-3694 + nivolumab ± ipilimumab | RECRUITING | 2026-12-11 | P1 | 66 E | no |
| NCT04104776 | Tulmimetostat, advanced solid tumours | RECRUITING | 2026-12-04 | P1/2 | 300 E | no |
| NCT04390737 | HH2853 (conditions incl. Epithelioid Sarcoma) | RECRUITING | 2026-01-28 | P1/2 | 254 E | no |
| NCT07303387 | Valemetostat, selected solid tumours | RECRUITING | 2026-04-16 | P2 | 900 E | no |
| NCT06244485 | Valemetostat + DXd ADCs | ACTIVE_NOT_RECRUITING | 2026-09-11 | P1 | 210 E | no |
| NCT07862465 | Valemetostat medical access, PTCL/ATLL | AVAILABLE | 2026-12-01 | — | — | no |
| NCT05440786 | CAMPFIRE, abemaciclib + irinotecan + temozolomide, relapsed Ewing | ACTIVE_NOT_RECRUITING | 2026-10-02 | P2 | 46 A | yes |
| NCT03709680 | Palbociclib + chemo, paediatric solid tumours | COMPLETED | 2026-09-14 | P2 | 128 A | yes |
| NCT04129151 | Palbociclib + ganitumab, Ewing | TERMINATED ("discontinuation of ganitumab supply") | 2024-07-31 | P2 | 10 A | yes |
| NCT04040205 | Abemaciclib, bone/soft-tissue sarcoma **with CDK-pathway alteration required** | RECRUITING | 2026-07-27 | P2 | 44 E | no |
| NCT06113809 | Palbociclib + pembrolizumab, sarcoma | RECRUITING | 2026-05-20 | P1 | 8 E | no |
| NCT04553133 | Tagtociclib (PF-07104091, CDK2) — SCLC / ovarian / breast | ACTIVE_NOT_RECRUITING | 2026-05-04 | P2 | 157 A | no |
| NCT06414434 | BTX-A51 — liposarcoma **or CIC-rearranged sarcoma** (eligibility text re-read) | **ACTIVE_NOT_RECRUITING** | 2026-06-29 | P1 | 24 E | no |
| NCT06820957 | COG VIrR + VDC/IE; conditions include CIC-Rearranged Sarcoma | **TERMINATED ("Drug supply issues")** | 2026-10-02 | P2/3 | 2 A | no |
| NCT02389244 | **REGOBONE** regorafenib vs placebo, bone sarcomas incl. CIC-Rearranged Sarcoma | **COMPLETED** | 2026-07-17 | P2 | 163 A | **no** |
| NCT07197554 | ST-01156 (RBM39 degrader; SEED); conditions incl. Ewing Sarcoma | RECRUITING | 2026-11-10 | P1 | 171 E | no |
| NCT06620302 | DT2216 + irinotecan (Children's Oncology Group) | ACTIVE_NOT_RECRUITING | 2026-12-03 | P1/2 | 81 E | no |
| NCT04886622 | DT2216 first-in-human, solid tumours / haematological | COMPLETED | 2025-04-11 | P1 | 20 A | no |
| NCT06964009 | DT2216 + paclitaxel, ovarian/endometrial | RECRUITING | 2026-11-10 | P1 | 30 E | no |
| NCT05355753 | CFT8634 (BRD9 degrader), synovial / SMARCB1-null | TERMINATED (efficacy; text in §3.7) | 2024-12-12 | P1 | 49 A | no |
| NCT04965753 | FHD-609 (BRD9 degrader), synovial / SMARCB1-loss | TERMINATED ("Sponsor decision") | 2025-02-27 | P1 | 55 A | no |
| NCT07749586 | ARV-6723 — **target not stated** | RECRUITING | 2026-11-18 | P1/2 | 499 E | no |
| NCT06586957 | NKT3964 — **target not stated** (new) | RECRUITING | 2026-11-02 | P1 | 238 E | no |
| NCT07244835 | DEG6498 — **target not stated** (new) | RECRUITING | 2026-06-29 | P1 | 100 E | no |
| NCT02736565 | pbi-shRNA EWS/FLI1 Type 1 lipoplex, Ewing | COMPLETED | 2023-11-09 | P1 | 7 A | no |
| NCT04917042 / NCT05023655 | Tazemetostat MPNST / ARID1A solid tumours | ACTIVE_NOT_RECRUITING / **TERMINATED** (Ipsen "discontinued all active tazemetostat clinical trials and expanded access programs due to … clinically unfavorable benefit risk … with lenalidomide and rituximab") | 2026-05-08 / 2026-11-17 | P2 | 10 A / 20 A | yes / yes |
| NCT05052255 | RVU120 (CDK8/19), solid tumours | TERMINATED ("Sponsor decision") | 2026-09-15 | P1/2 | 66 A | no |
| NCT03514407 / NCT02657005 | INCB059872 (LSD1) / TK216 (EWS-FLI1), relapsed Ewing | TERMINATED ("Strategic Business Decision") / TERMINATED ("Sponsor Decision") | 2025-10-20 / 2025-01-29 | P1 / P1/2 | 25 A / 85 A | no / yes |

**Lead-sponsor notes:** NCT06620302's lead sponsor is the Children's Oncology Group (v6's "COG" confirmed). NCT06414434's lead sponsor is an individual investigator (collaborator Edgewood Oncology).

**Rows re-read tonight that v6 left `[VERIFY]`:**
- **NCT02296476** (the OTX015 / birabresib record v6 did not re-check): **TERMINATED**, upd 2021-01-07, P2, n = 12 A, results posted, "terminated due to lack of clinical activity and not due to safety reasons" — in **recurrent glioblastoma** → **R2, population-specific (not sarcoma)**.
- **The four tazemetostat records v6 could not characterise** are all `RECRUITING` and none is a sarcoma trial: NCT05627232 (tazemetostat + palbociclib + CPX-351, R/R AML; P1; upd 2026-03-10; n = 24 E), NCT07407283 (prostate; P1/2; upd 2026-04-16; n = 100 E; tazemetostat listed among interventions), NCT04812366 (prostate neoadjuvant umbrella; P2; upd 2026-08-12; n = 315 E) and NCT05890352 (lymphoma; P2; upd 2026-11-16; n = 227 E). **I read only the first six listed interventions of each; tazemetostat is listed in NCT05627232 and NCT07407283, not in the first six of the other two.** All four are non-Ipsen-sponsored (not checked beyond title), so Ipsen's "discontinued all active trials" statement need not govern them. **Whether a tazemetostat arm is actually dosing in any of them — after the US approval withdrawal — is not established**; the registry status may lag. Recorded as an **unresolved discrepancy**, not asserted either way.

---

## 3. Entries (advanced candidates only)

Each entry: modality · tier · mechanism · CIC-DUX4-direct evidence · driver tag · F-band / R-reason (live, 2026-12-28) · Directness · **alkylator lens** · lung reachability. Published trial doses are deliberately **not** reproduced.

**How the alkylator-lens calls were made.** The index phenotype's response to ifosfamide implies cycling cells in a repair-limited, apoptotically primed state (`CASE-BASELINE.md` §4). I ask of each candidate: by its documented mechanism, does it **BLUNT** (reduce cytotoxic yield — e.g. by arresting cells outside the phase an alkylator needs, or restoring repair), **PROTECT** (preserve or add to the damage → death route, e.g. lowering repair capacity or the apoptotic threshold), or leave **UNTOUCHED**? **A call is a class-level mechanistic statement about a phenotype, drawn from other tumour types; it is not a statement about any person's regimen and not a recommendation.** Where I have no usable data I say "not callable" rather than guess.

### 3.1 p300/CBP — inhibitors and degraders (V3 → V4 bridge candidate)

| Entry | Modality / tier | CIC-DUX4-direct evidence | Driver tag | F / R (2026-12-28) | Directness |
|---|---|---|---|---|---|
| **iP300w** | Tool inhibitor · **Preclinical-Animal** | PMID **34642317** (*Oncogenesis* 2021): P300/CBP inhibition inactivates CIC-DUX4 and suppresses xenograft growth (human CDS cells, mouse xenograft) | CDS-direct; **fusion-contingent as evidenced** | F5 / R0 | CIC-DUX4-direct |
| **BT-O2C** (iP300w-based p300 degrader) | Degrader · **Preclinical-Cell** | PMID **40093518** (*RSC Med Chem* 2025): cytotoxic in CIC::DUX4 sarcoma cell lines, IC50 152–221 nM (human cell lines, in vitro), reduces *ETV1/4/5*; an HAP1 comparison is the paper's main selectivity claim | as above | F5 / R0 | CIC-DUX4-direct |
| p300/CBP ↔ MHC-I in an inducible CIC::DUX4 mouse (imChCDS) | Biology · **Preclinical-Animal** (abstract level) | PMID **41299516** (*Mol Cancer* 2025): CIC::DUX4/P300/CBP suppresses MHC-I; P300/CBP inhibition restores it, arrests the cell cycle and triggers anti-tumour immunity **in an immunocompetent mouse** | as above | — | CIC-DUX4-direct |
| **Inobrodib / CCS1477** (oral bromodomain inhibitor) | Inhibitor · **Clinical-Trial** (other tumours) | None direct | mechanism fusion-agnostic *in principle*; dependence outside CDS **unchecked** | **F3** for this phenotype: haematological NCT04068597 RECRUITING (upd 2026-06-19); myeloma P3 NCT07772024 RECRUITING (upd 2026-11-19); solid-tumour NCT03568656 **COMPLETED** (upd 2026-09-01) with no sarcoma named in its conditions / **R0** (completed, not terminated; I did not establish an efficacy failure) | P3/P4 |
| **TT125-802** | Inhibitor · **Clinical-Trial** | None direct | as above | **F3–F4** — NCT06403436 **COMPLETED** (upd 2026-07-06; n = 45; no results posted) / **R0** | P3/P4 |
| Pocenbrodib, EP31670, FT-7051 | Inhibitors | None | — | F3 (NCT06785636 RECRUITING) · F4 (NCT05488548 **UNKNOWN**; NCT04575766 **TERMINATED**, "Sponsor Decision" — R5-like, **stop reason otherwise not read → `[VERIFY]`**) | P4 |

**CCS1477 solid-tumour results (NCT03568656), read tonight at summary level:** the posted participant-flow lists 36 cohorts (single-agent schedule/formulation escalation plus combinations with abiraterone, enzalutamide, darolutamide and atezolizumab); registry conditions are prostate, breast, NSCLC and "advanced solid tumours"; **no sarcoma is named**. The serious-adverse-event terms present include anaemia, febrile neutropenia, thrombocytopenia, heparin-induced thrombocytopenia and disseminated intravascular coagulation, plus cardiac and gastrointestinal events. I did **not** scan the results module for tumour-type strata or extract efficacy by tumour type → anything beyond "no sarcoma named; haematological serious events are listed" is `[VERIFY]`. It is marrow toxicity listed in a dose-finding population, not a second-malignancy signal (that remains FH-B, untested).

**Tier assignment for the MHC-I bridge:** the p300/CBP → MHC-I link in CDS is **Preclinical-Animal, abstract-level, mouse**. The in-silico `L-D1-CAUSAL` +0.2895 figure was dropped by night 13 (0.45 → 0.25) and is not carried (v5 §0 row 6 / v6 §7).

**Alkylator lens — p300/CBP: UNTOUCHED, low confidence, with two opposing terms I cannot net.**
- *Toward PROTECT:* CBP inhibition (C646 HAT-domain; inobrodib bromodomain) sensitised **breast-cancer** cells and a **breast xenograft** to **doxorubicin** by compromising DNA-repair and cell-cycle pathways (PMID **42702301**, *Transl Res* 2026; entailment 0.981). Doxorubicin is a topoisomerase-II poison, **not an alkylator** — direction transfers only by shared "DNA-damage-response" logic.
- *Toward BLUNT:* in the CDS mouse model P300/CBP inhibition causes **cell-cycle arrest** (PMID 41299516), and an alkylator needs cycling cells.
- Net direction in this phenotype is **unmeasured**; no p300/CBP × ifosfamide (or mafosfamide / 4-hydroperoxyifosfamide) experiment was found. See FH-E.
- Class-level pharmacology only: haematological toxicity is listed in the posted CCS1477 results (above); whether that overlaps with marrow effects of alkylator-containing regimens is a question for a treating oncologist and hospital pharmacist, not answerable here.

**Lung reachability:** small molecules are not delivery-limited in small, well-perfused lung nodules (`CASE-BASELINE.md` §4); no p300/CBP tissue-distribution datum for lung was read. BT-O2C has **no in-vivo PK of any kind** in what I read.

### 3.2 BET — inhibitors and degraders

| Entry | Tier | Evidence (species / route stated) | F / R (2026-12-28) | Directness |
|---|---|---|---|---|
| **BMS-986158** | Clinical-Trial | PMID **36077617** (*Cancers* 2022; NCT02419417, n = 83, oral, humans): diarrhoea 43% and thrombocytopenia 39% were the commonest treatment-related AEs; stable disease in 12/46, 3/8 and 9/29 patients on the three schedules; **partial response in 2 patients (ovarian, NUT carcinoma)** | F4 / R2 or R5 `[VERIFY]` (completed, results posted; no sponsor reason read) | P3 |
| BMS-986158 paediatric NCT03936465; AZD5153 NCT03205176; birabresib NCT02259114 / NCT02698176 | Clinical-Trial | statuses in §2; NCT02698176 stopped for "limited efficacy and not due to safety reasons" in a mixed advanced-tumour population (NUT, TNBC, NSCLC, CRPC) | F4 / **R2, population-specific** (not sarcoma, not biomarker-enriched for this phenotype) | P3 |
| **ZEN-3694 + selumetinib ± durvalumab (NCT05253131)** | Clinical-Trial | P2, **RECRUITING** (upd 2026-08-21). Eligibility text lists "Ewing or Ewing-like sarcoma" among permitted subtypes. **Not CIC-selected.** | **F2** for the sarcoma class / R0 | P1–P2 |
| ZEN-3694 + RT, UPS/MFS (NCT07944105) | Clinical-Trial | NOT_YET_RECRUITING (upd 2026-11-16) | F3 / R0 | P2 (not round-cell) |
| BET degraders (ARV-771; GNE-987; ZBC260) | Preclinical | ARV-771: PMID **27274052** (*PNAS* 2016, **castration-resistant prostate cancer** models). Review PMID **41161568**: BETi in paediatric sarcoma in vitro / in vivo, clinical translation difficult. PMID **43025096** (*Cancer Treat Rev* 2026): 76 degrader studies in paediatric cancer models, **BET the most frequent target; "translation to clinical evaluation … mostly lacking"** | F5 / R0 — **no BET, p300/CBP or EZH2 degrader is registered in any trial I found** (§6) | P1–P3 |

**CIC-direct support for BET: none.** Unchanged from v6 D2: the June citation does not support BET dependence in CIC-DUX4, and a 251-abstract CIC pool (this session) surfaced no CIC-DUX4 abstract establishing BET dependence. **BET evidence is Ewing-derived (P1) and was not split by branch (ADR-0029); the DepMap CRISPR matrix contains `n = 0` CIC-DUX4 lines (ADR-0031), so any dependency number from it is an Ewing-proxy.** I computed no pooled DepMap quantity tonight.

**Caution on NCT05253131 (Mechanistic inference, not a finding about the trial).** PMID **32788348** (*PNAS* 2020; patient-derived CIC-DUX4 cells): CIC-DUX4 up-regulates negative regulators of MAPK-ERK to *dampen* ERK activity, which sustains CIC-DUX4 expression; MAPK-ERK **activation** (DUSP6 inhibition) leads to **CIC-DUX4 degradation** and apoptosis. By that logic a **MEK inhibitor** — the other drug in NCT05253131 — would be predicted to push the opposite way **if the driver is CIC-DUX4 (D1/D2)**. No experiment of MEK inhibition in CDS was read; the logic is inapplicable if the driver is a phenocopy (D4).

**Alkylator lens — BET: UNTOUCHED-to-PROTECT, low confidence (Preclinical-Cell, other tumours).** BRD4 inhibition (+)-JQ1 and a BRD4 degrader (ZBC260) down-regulated homologous-recombination genes (*BRCA1*, *RAD51*) via a FOXM1–MYC axis and synergised with a PARP inhibitor in **ovarian-cancer cells** (PMID **41820523**, *npj Precis Oncol* 2026; entailment 0.949). MDM2-recruiting BET/P-TEFb degraders likewise "consistently impair the homologous recombination repair pathway and confer synthetic lethality with PARP inhibitors" in paediatric-sarcoma models (PMID **42318649**, *Adv Sci* 2026). Both are **PARP-inhibitor, not alkylator, experiments** and neither was run in a CIC line. Opposing term: BET inhibition is cytostatic in many models, which could reduce S-phase yield; no data either way here. Class toxicity (thrombocytopenia 39% in PMID 36077617) is the same flag as in §3.1.

**Lung reachability:** small-molecule BETi not delivery-limited; BET-PROTACs are beyond-rule-of-five molecules with no lung-distribution datum read (§5).

### 3.3 EZH2 / PRC2 — inhibitors (degraders exist only as tool compounds)

| Entry | Tier | Evidence | F / R (2026-12-28) | Directness |
|---|---|---|---|---|
| **Tazemetostat** | Established (epithelioid sarcoma, *historical*) / Mechanistic (this tumour) | PMID **33035459** (*Lancet Oncol* 2020): phase 2 basket in INI1/SMARCB1-loss epithelioid sarcoma. **Never approved for any round-cell sarcoma.** | **US: F5** — approval of NDA 211723 withdrawn, 91 FR 37120, "Approval is withdrawn as of June 22, 2026" (**re-read in the Federal Register text tonight**); the off-label route is closed because *approval* — not only marketing — was withdrawn. **EU: F5, never authorised** — the EMA centralised-medicines list (2,778 records incl. withdrawn / refused) has no tazemetostat record; **centralised procedure only; national procedures not searched.** Japan (Eisai, 2026-03-19) and China/HK/Macau (HUTCHMED, 2026-03-09) acted separately and were **not re-checked tonight; PMDA unchecked → `[VERIFY]`**. / **R4** (safety-triggered, sponsor-requested: SPM rate; "voluntarily requested withdrawal") — **biology-silent for anti-tumour efficacy** | P2 |
| openFDA `drugsfda` (last_updated 2026-12-22) | — | NDA211723 `marketing_status` **"Discontinued"**; submissions listed ORIG-1 (2020-01-23), SUPPL-5 (2024-08-13), SUPPL-4 (2023-11-16) — **no withdrawal submission listed: openFDA lags the Federal Register** | — | — |
| **Valemetostat** (EZH1/2) | Clinical-Trial | NCT07303387 RECRUITING P2 (n = 900 E; upd 2026-04-16); NCT06244485 ACTIVE_NOT_RECRUITING; NCT07862465 medical access (PTCL/ATLL) AVAILABLE. Japan approval claim (feasibility layer) **not re-verified**. | F3 for solid tumours / R0 for sarcoma | P2–P4 |
| Tulmimetostat, HH2853 | Clinical-Trial | NCT04104776 RECRUITING; NCT04390737 RECRUITING (conditions incl. Epithelioid Sarcoma) | F3 / R0 | P3 / P2 |
| EZH2 degrader | Preclinical-Cell | PMID **43216646** (*Bioorg Med Chem Lett* 2026): hydrophobic-tag degrader derived from a tazemetostat-binding ligand; **TNBC cell line and one xenograft, single i.v. injection, 48-h observation** | F5 / R0 | P4 |

**Class safety (argument, not data).** PMID **42599162** (*Clin Cancer Res* 2026, review): SYMPHONY-1 reported haematological second primary malignancies in **5.7% of treated patients vs none in the control arm** (abstract); the authors argue the risk is on-target EZH2-class biology. The Federal Register notice names the signal "in the TAZVERIK … combination" trial context; whether it is combination-specific or class-wide is **not settled by any data I read.** (The "18/318" figure carried in v6 remains `[VERIFY]`.)

**CIC-direct dependency: none.** `L-V3-PRC2dep` is KILLED on the Ewing branch (0/27 EZH2-dependent lines; **Ewing-proxy P1; n = 0 CIC-DUX4 lines in the CRISPR matrix**). The CIC-DUX4 class-I promoters look competent (v5 §0 row 7), which would make an EZH2 inhibitor the **wrong** MHC-I tool on that branch.

**Alkylator lens — EZH2i: PROTECT-direction by mechanism, low confidence, conditional on SLFN11 that is unmeasured here.**
- EZH2 inhibition prevented acquired chemo-resistance and **augmented chemotherapy efficacy** via the EZH2–SLFN11 axis in **small-cell lung cancer patient-derived xenografts** (PMID **28196596**, *Cancer Cell* 2017; chemotherapy there was cisplatin/etoposide; entailment 0.991). EZH2 inhibitors also down-regulated base-excision-repair genes and enhanced sensitivity to genotoxic stress in **castration-resistant prostate-cancer cells** (PMID **35031563**, *PNAS* 2022).
- **SLFN11 in this phenotype is never-measured.** In **Ewing** sarcoma SLFN11 is a transcriptional target *of EWS-FLI1* (PMID **25779942**, *Clin Cancer Res* 2015) — so a phenocopy without EWS-FLI1 (D4) cannot be assumed to carry the high SLFN11 that the axis needs. This is the same fusion-contingency trap ADR-0029 names.
- Neither study used ifosfamide; SLFN11's role for alkylators specifically is thinner than for topoisomerase / replication-stress agents (alkylator-triggered SLFN11 biology: PMID **42260628**, kidney cancer, temozolomide/streptozocin — a different tumour and agent).
- **Hazard flag the other way:** the class has just had a safety-driven withdrawal (R4) and a published argument for on-target myeloid risk. A mechanism-level PROTECT call does not offset that.

**Lung reachability:** oral small molecule; not delivery-limited. No EZH2-degrader PK in lung exists.

### 3.4 CDK4/6 and neighbouring CDKs

| Entry | Tier | Evidence | F / R (2026-12-28) | Directness |
|---|---|---|---|---|
| **CDK4/6i in Ewing** | Clinical-Trial | **CAMPFIRE** NCT05440786 (randomised P2, n = 46 A, humans): frequentist median PFS 2.79 vs 2.89 months (wide CIs; no visible separation). NCT04129151 palbociclib + ganitumab, PMID **37306107** (*Cancer Med* 2023): 10 evaluable, **no responders**, 6-month PFS 30% (95% CI 1.6–58.4); closed for ganitumab supply | F2 for the class in sarcoma (NCT04040205 RECRUITING but **requires a CDK-pathway alteration never measured in this phenotype**; NCT06113809 RECRUITING) / **R2 for the *combinations tested*** (CAMPFIRE) · **R5** (NCT04129151, supply) | P1 |
| CIC-direct support for CDK4/6i | Preclinical-Animal | PMID **28404587** (*Cancer Res* 2017; **mouse** CIC-DUX4 model): *Ccnd2* up-regulated; palbociclib and trabectedin blocked mouse CDS growth | — | CIC-DUX4-direct |
| **CDK2 + CDK9 co-inhibition** | Preclinical-Animal | PMID **42972022** (*Commun Med* 2026): CIC-rearranged sarcoma MYC-dependent; tagtociclib (CDK2i) + CDK9 co-inhibition synergistic in patient-derived **CIC::DUX4 and CIC::NUTM1** models (NSG xenografts) | tagtociclib NCT04553133 ACTIVE_NOT_RECRUITING, **no sarcoma arm** → **F3 / R0** | CIC-DUX4-direct · **fusion-contingent as evidenced** |
| **BTX-A51** (CK1α + CDK7/9 small-molecule inhibitor; not a degrader) | Clinical-Trial | **NCT06414434**: the only registered trial that names CIC-rearranged sarcoma as an eligible target; **ACTIVE_NOT_RECRUITING**, P1, primary completion 2027-01-15; PMID **40665325** (MDS/AML phase 1) | **F3** (not open) / R0 | CIC-class eligibility, no results |

**Driver tag:** the cell-cycle mechanism is fusion-agnostic, **but "CDK4 is driver-robust" is withdrawn** (v5 §0 row 9): `n = 0` CIC-DUX4 lines in the DepMap CRISPR matrix, confirmed in a second resource on night 16. Every CRISPR number behind CDK4/6i is an Ewing-proxy P1 number. The same file records `CCNE1` above the Ewing maximum in all three expression-assayed CIC-DUX4 lines (Sim 41; **not re-derived tonight** — taken from the repository). PMID **40760094** (*Oncogene* 2025) independently states CIC::DUX4-mediated *CCNE1* up-regulation compromises the G1/S transition and gives high replication stress.

**Alkylator lens — CDK4/6i: BLUNT-risk (HAZARD flag), moderate-low confidence, schedule-dependent in the literature.**
- The *stated expectation* in the abstract of PMID **32109375** (*Cancer Cell* 2020) is that CDK4/6 inhibitors "are not expected to cooperate with DNA-damaging or antimitotic chemotherapies as the former prevent cell-cycle entry, thus interfering with S-phase- or mitosis-targeting agents." **Its finding is that sequential administration *after* a taxane (and after other DNA-damaging agents) prevented recovery in pancreatic-cancer models** (human cells, PDX, GEMM) — i.e. the interaction is **schedule-dependent in those models**, not simply antagonistic (entailment of the antagonism sentence 0.789, read by me against the abstract). I report this as **literature on a drug class and make no scheduling statement for anyone.**
- The index phenotype's alkylator response requires cycling cells (`CASE-BASELINE.md` §4), so concurrent G1 arrest is the mechanistic worry. Whether the phenotype is RB-proficient was never measured.
- **CDK2 inhibition** (tagtociclib) shares the same logic (blocks S-phase entry) — BLUNT-risk by mechanism, **no data**.
- Also: CDK4/6i targets the cycling bulk that chemotherapy has already handled twice, not the persister reservoir (`chemosensitivity-ddr-cellstate-layer.md`).
- **Alkylator lens — BTX-A51 / CDK7/9: not callable.** No relevant datum read.

**Lung reachability:** oral small molecules; not delivery-limited.

### 3.5 RBM39 molecular-glue degrader — ST-01156 (NCT07197554)

**Modality:** molecular glue / degrader (CRL4-DCAF15-type mechanism class). **Tier:** Clinical-Trial (phase 1, humans, no efficacy data seen) for the molecule; **Theoretical** for this phenotype. **Evidence:** registry only — conditions include Ewing Sarcoma and the eligibility text carries an adolescent-with-Ewing clause. Literature on the class: PMID **42085934** (*Eur J Med Chem* 2026) — RBM39 degrader YSA64 active in **A673 Ewing cells (in vitro)**; **the in-vivo xenograft efficacy in that abstract is in the MV4-11 leukaemia model, not Ewing**; in HCT-116 and K562 cells RBM39 degradation caused extensive alternative splicing and **G2/M arrest without apoptosis**. **No CIC-direct evidence. Whether ST-01156's splicing dependency exists in a CIC-like cell is unestablished.** **Driver tag:** mechanism fusion-agnostic *in principle*; the CIC branch is **unchecked** (ADR-0029). **F2–F3** (RECRUITING; P1; Ewing named; no CIC arm) / **R0**. **Directness** P1 (Ewing). **Alkylator lens: not callable.** The only datum (G2/M arrest without apoptosis in non-sarcoma cells) is neither clearly BLUNT nor PROTECT. **Lung:** oral/IV route not stated in what I read; no distribution datum.

### 3.6 BCL-XL degrader — DT2216

**Modality:** VHL-recruiting PROTAC. **Tier:** Clinical-Trial for the molecule (phase 1); **Theoretical** for this phenotype (FH-C). **Evidence:** PMID **41225624** (*J Hematol Oncol* 2025; NCT04886622; **humans, i.v. twice weekly, n = 20, solid tumours of any histology**): only one dose-limiting toxicity (grade 4 thrombocytopenia resolving within 48 h); platelet counts recovered within days; **stable disease in 20%**; BCL-XL degradation shown in peripheral leukocytes. The abstract states the VHL E3 ligase is minimally expressed in platelets, which is the stated platelet-sparing rationale (entailment 0.970) — **sparing is relative, not absent.** **CIC-direct evidence: none.** **Driver tag:** fusion-agnostic *in principle* (apoptotic dependency); whether BCL-XL is a dependency on either branch is **unmeasured**. **F3** (NCT06620302 ACTIVE_NOT_RECRUITING, COG, irinotecan combination, sarcoma not named; NCT06964009 ovarian RECRUITING; NCT04886622 COMPLETED) / **R0**. **Directness** P3. **Alkylator lens: PROTECT-direction by mechanism, low confidence** — lowering an anti-apoptotic brake adds to a damage → death route that `CASE-BASELINE.md` §4 reads as intact priming; **no alkylator experiment read** (the clinical combination is with irinotecan, a topoisomerase-I poison). The same intact priming is also the reason for the opposite worry: it argues the bulk does not *need* extra BCL-XL pressure; any benefit would sit in a persister compartment that is unmeasured. **Lung:** i.v. biologic-like pharmacokinetics; no lung datum.

### 3.7 Degraders in sarcoma that failed or were closed (R-reasons)

| Entry | Facts (2026-12-28) | R-reason / what it means |
|---|---|---|
| **CFT8634** (BRD9 degrader), NCT05355753 | TERMINATED, upd 2024-12-12: "High levels of BRD9 degradation did not result in sufficient efficacy in heavily pre-treated synovial sarcoma and SMARCB1-null solid tumor patients treated with CFT8634 as a single agent." | **R2, biomarker-enriched** — carries negative biology for *single-agent BRD9 degradation in synovial / SMARCB1-null*. Says nothing about BRD9 in CIC-like tumours. |
| FHD-609, NCT04965753 | TERMINATED, "Sponsor decision" | stop reason uninformative; not assignable |
| TK216, NCT02657005 | TERMINATED, "Sponsor Decision"; n = 85 A; results posted | **Ewing, fusion-confirmed only**; R5-like; results not read |
| INCB059872 (LSD1), NCT03514407 | TERMINATED, "Strategic Business Decision" | **R5**, biology-silent; Ewing |
| RVU120 (CDK8/19), NCT05052255 | TERMINATED, "Sponsor decision" | uninformative |

### 3.8 Fusion-targeted constructs (all HOLD — see §5)

### 3.9 Registered degraders whose target I could not characterise (not entries)

NCT07749586 (ARV-6723), NCT06586957 (NKT3964; includes paclitaxel and doxorubicin combination arms; expansion cohorts are **CCNE1-amplified** ovarian / upper-GI plus HR+ breast, endometrial and uterine carcinosarcoma — a cell-cycle rationale is *suggested*, not stated), NCT07244835 (DEG6498; oral, once daily), OPN-6602 and CP-383 (from v6). **No target statement in the registry text I read, and a PubMed query for NKT3964 / CDK2-degrader returned nothing that names it → target `[VERIFY]`. None has a sarcoma or Ewing arm** (the only "sarcoma" hit in NCT06586957 is *uterine carcinosarcoma*). Excluded from the entries on purpose.

---

## 4. V3 → V4 / MHC-I flag (for v4-lead and orchestrator) — a trade-off, not a win

- **p300/CBP inhibition → MHC-I restoration:** one independent experimental statement (PMID 41299516; inducible CIC::DUX4 mouse; immunocompetent host; abstract level). In-silico support was dropped (`L-D1-CAUSAL` 0.25). **Driver-contingent:** a D4 phenocopy has no CIC::DUX4/P300 axis to release.
- **Trade-offs carried:** (i) haematological serious-AE terms in the posted CCS1477 results; (ii) the untested FH-B analogy to EZH2i myeloid risk; (iii) cell-cycle arrest as the mechanism for the same effect (§3.1) — potentially in tension with an alkylator-dependent response.
- **EZH2i → MHC-I:** class effect in the literature; class just withdrawn (R4); CIC-direct dependency unsupported; **HLA-B items not re-verified tonight.**
- Whether any registered BET, p300/CBP or EZH2 trial measures MHC-I as a pharmacodynamic endpoint was **not checked** (registry outcome fields not scanned).

---

## 5. Delivery and lung reachability — addressed, not assumed

The lesions are small, well-perfused lung nodules, which favours small molecules and is *less* favourable to large or charged modalities (`CASE-BASELINE.md` §4).

### 5.1 Degraders (PROTACs / glues)
- **Modality maturity is real:** vepdegestrant (VEPPANU) is the first FDA-approved PROTAC — openFDA `drugsfda` NDA 219835, ORIG-1 `AP` 2026-05-01 (accessed 2026-12-28); PMID **43224623** (*Clin Pharmacol Ther* 2026) and **43219213** (*Expert Opin Drug Deliv* 2026) describe an ≈ 724 g/mol **oral** degrader with "extensive tissue distribution with high protein binding" and CYP3A4 / sulfation clearance, efficacy shown only in ESR1-mutant breast cancer. **No EMA record** in the centralised list. **This is delivery proof-of-concept for an oral degrader in humans, not validation for any sarcoma target.**
- **A degrader has produced responses in lung-primary tumours:** PMID **41879829** (*NEJM* 2026, phase 1, **humans, i.v. weekly**, setidegrasib, a KRAS G12D degrader): 36% partial response among 45 NSCLC patients at the selected phase 2 dose; transient infusion-related reactions in 80%. **Different target, different tumour; it shows that systemic degraders can reach lung tumours, nothing more.**
- **Gap:** I found **no lung-nodule or lung-metastasis distribution datum** for any degrader aimed at p300/CBP, BET, EZH2, RBM39 or BCL-XL; BT-O2C has no in-vivo PK in what I read. Reviews: PMID 42849551 (delivery systems for PROTACs), 41619699 (PBPK for PROTACs) — titles only, not read.

### 5.2 Oligonucleotides (ASO / siRNA / shRNA)
- **Systemic ASOs:** PMID **25666165** (*Adv Drug Deliv Rev* 2015, review): systemic biodistribution is broad, with the **highest concentrations in liver and kidney, followed by bone marrow, adipocytes and lymph nodes**; uptake is by endocytosis (entailment 0.990). **Lung is not named among the highest-uptake organs, and the abstract says nothing about tumour nodules.** I found **no source quantifying systemic ASO uptake in lung metastases.**
- **Local lung delivery exists but is airway-directed:** inhaled ASOs have a phase 1 (SPL84, **healthy volunteers, single inhaled dose; low systemic exposure**; PMID **39500647**, cystic-fibrosis indication) and a 13-week **cynomolgus-monkey vs beagle** inhaled-ASO toxicity comparison in which the monkey showed complement activation, anti-drug antibodies and pulmonary inflammation not seen in the dog (PMID **43059283**, *Toxicol Pathol* 2026). **I found no inhaled-ASO oncology trial.** Whether an inhaled oligonucleotide reaches parenchymal metastatic nodules is **unestablished**.
- **Extrahepatic delivery generally remains hard:** PMID **42829049** (*J Control Release* 2026, review) states inhaled pulmonary RNAi "entered Phase 2a development" and that seven GalNAc-siRNAs are FDA-approved (as of 2026-07-18) — i.e. clinical success is concentrated in **hepatocyte** delivery.
- **Closest oncology analogue, different fusion:** the pbi-shRNA EWS/FLI1 **lipoplex** (NCT02736565, Ewing, n = 7, COMPLETED, no results posted; preclinical PMID **27166877**, *Mol Ther* 2016) — Clinical-Trial, no readout; route and lung exposure not read.
- **Consequence for tier:** even if a junction were resolved, an ASO would face an **undemonstrated** lung-nodule delivery question on top of the per-patient design problem. **Delivery for a CIC-DUX4 oligonucleotide is Theoretical.**

---

## 6. HOLD block — fusion-contingent lines (may NOT be presented as a recommendation)

Tag for every row: **`fusion-confirmed only`**.

| Line | Why it needs a confirmed fusion | Status (2026-12-28) | F / R | Release condition |
|---|---|---|---|---|
| **Junction ASO / siRNA / shRNA for CIC-DUX4** | Needs the junction sequence; the CIC-DUX4 junction varies per patient (file 02), so any ASO is per-patient by construction | **None published or registered** in what I searched. **Searched (ADR-0026):** PubMed live (`pubmed_fetch.py`, `--require-abstract`; pool 72 for `CIC-DUX4 … AND (antisense OR oligonucleotide OR siRNA OR shRNA OR RNA interference OR fusion-specific OR degrader OR PROTAC)`; and a 251-record CIC pool) — no CIC-DUX4 oligonucleotide **therapeutic**; **ClinicalTrials.gov** conditions CIC-DUX4 / CIC-rearranged × interventions antisense / oligonucleotide / siRNA / shRNA / PROTAC / molecular glue / degrader → no CIC-DUX4 oligonucleotide or degrader. **Not searched:** bioRxiv / medRxiv, patents, conference abstracts, company pipelines. "Not found in PubMed or ClinicalTrials.gov; preprints, patents and pipelines not searched" is the correct statement — **not** "no such construct exists". | **F5 / R0** | Long-read WGS + RNA-seq resolving a junction (Sim 8 EVSI); even then §5.2 |
| Published **knockdown tools** in CDS | Research reagents, not therapeutics: PMID **28404587** reports gene silencing of CIC-DUX4 (and *Ccnd2*, *Ret*, *Bcl2*) inhibiting mouse CDS growth **in vitro**; construct sequences not read | Preclinical-Cell; target-validation only | F5 / R0 | n/a |
| **Indirect fusion-protein degradation** | PMID **32788348**: MAPK-ERK activation via DUSP6 inhibition degrades CIC-DUX4 and induces apoptosis (patient-derived cells); a small-molecule strategy, not a PROTAC | Preclinical-Cell; **no clinical-stage DUSP6 inhibitor identified** | F5 / R0 | requires D1/D2 |
| **Fusion-directed PROTAC / glue** | Needs the fusion protein as the ligandable target; none exists for CIC-DUX4 | none published | F5 / R0 | requires D1/D2 |
| **EB-TCIP fusion rewiring** | PMID **41307210** (*JACS* 2025; EWSR1::FLI1 tagged with FKBP12^F36V — an engineered tag, **not** a native-protein degrader): proof-of-concept relocalisation of the fusion in Ewing cells | Preclinical; Ewing only | F5 / R0 | requires a fusion and a different protein architecture |
| **Junction vaccine / CAR-T / TCR-T** | V4 specialist's lane | noted only | F5 / R0 | requires junction |
| **MCL1 "re-arm the DUX4 death program"** | Driver-contingent; demoted twice (Sims 8, 10); **cardio-gated by prior anthracycline**; intact priming argues against need | **Still HOLD.** Drop-out across driver-posterior sweeps moved **99.1% → 91.3%** (Sim 13) as D1 rose — **do not over-state the demotion either** | — | resolved driver |
| p300/CBP, CDK2/9 (CDS evidence) | Evidence is CIC::DUX4 / CIC::NUTM1-only | **fusion-contingent *as evidenced***; applicability to a D4 phenocopy **unchecked** | see §3 | driver |

**Fusion-agnostic *in principle* but CHECKED-not-assumed (ADR-0029):** BET, EZH2, CDK4/6, RBM39, BCL-XL. For each, the CIC branch is **unmeasured** and the supporting dependency evidence is **Ewing-proxy P1**. The DepMap round-cell set is 24 Ewing + 3 CIC-DUX4 lines pooled; the CRISPR matrix holds `n = 0` CIC-DUX4 lines (ADR-0031), so no CRISPR-derived number in this file is a CIC-branch number. ADR-0032 note: three lines carry DepMap 24Q4's `CIC-DUX4 Sarcoma` label, one of which Cellosaurus labels Rhabdomyosarcoma under the same RRID, and DepMap's own fusion table carries a `CIC--DUX4` junction call for it — "discharged" inside DepMap is not "resolved". I made no cell-line claim tonight.

**Atypical-case note.** About 5% of clinically and histologically similar cases have no confirmed fusion; the index phenotype is one, with a coin-flip driver posterior. Everything in §6 does not apply until a fusion is resolved. Nothing here says "it is not CIC-DUX4."

---

## 7. Flag to lead / orchestrator — outside my lane, potentially material to the baseline

**PMID 41554678** (*Cancer Med* 2026, CanSaRCC, retrospective, **n = 27**, abstract read, full text not read). Chemotherapy responses by RECIST as reported in the abstract: localized disease, 6 treated — 2 CR, 1 PR, 1 mixed, 1 SD, 1 PD; metastatic disease, 10 treated — 1 CR, 5 PR, 2 mixed, 1 PD (nine of ten categorised in the abstract). The authors conclude chemotherapy benefit "remains uncertain" and complete resection is critical. `CASE-BASELINE.md` §8's last row says a published CIC-rearranged-sarcoma cohort reporting an actual chemotherapy response is a trigger to re-anchor `P(O1|D1)` and re-run Sim 13. **I did not run Sim 13, did not compute a response rate, and did not read the full text** (fusion partners, chemotherapy regimens, lines and response timing are unknown to me). Whether this meets the row's bar is for the lead.

Also adjacent, not mine: **Minnelide** (a transcription inhibitor, not an ASO or degrader) — PMID **42302177** (*J Clin Invest* 2026, peer-reviewed; the preprint is PMID 41279843): selective in CDS cell lines, active in a dual-recombinase GEMM and human CDS xenografts, via XPB / RPB1 degradation. Flag for the epigenetic / transcription specialist.

**REGOBONE (NCT02389244)** — registry `COMPLETED`, `hasResults: false`; PubMed returned the Ewing (PMID 37914801), osteosarcoma (30477937) and chordoma (37285716) cohort papers but **no CIC-cohort report**. Correct statement: *CIC cohort results not found in PubMed or the registry; not negative.* **R-reason: none assignable (results pending).**

---

## 8. Forward Hypotheses

All Theoretical or Mechanistic; none is evidence. They concern the phenotype's option space and experiments, never a person.

**June Forward Hypothesis 2 (dCBP-1 reduces CIC-DUX4 targets) remains RETRACTED** (v6 D1).

**[Forward Hypothesis] FH-A — p300 degradation vs inhibition at matched target engagement in CIC::DUX4 models** (carried from v6; support re-cited, D7).
*Statement (Theoretical):* if p300/CBP acts in CIC::DUX4 sarcoma partly through non-catalytic functions, a degrader (BT-O2C, PMID 40093518) should depress the *ETV1/4/5* programme and restore MHC-I further than an inhibitor (iP300w, PMID 34642317) in the same immunocompetent imChCDS host (PMID 41299516). *The non-catalytic/scaffold premise is unsourced in this lane (D7).*
*Test:* paired iP300w vs BT-O2C in imChCDS and human CDS lines, matched on residual p300 protein / occupancy; readouts *ETV1/4/5*, surface MHC-I, CD8 infiltration, growth; Ewing and CIC-wild-type lines as specificity controls; CBP-paralog readout.
*Falsifier:* equivalence of inhibitor and degrader on *ETV* programme, MHC-I and growth at matched engagement.
*Why untested:* degrader tools date from 2025; CIC::DUX4 models are few.

**[Forward Hypothesis] FH-E — concurrent vs sequential interaction of p300/CBP, BET and CDK4/6 agents with activated ifosfamide in CIC-like vs Ewing-like cells** (new; the lens made operational).
*Statement (Mechanistic):* the §3 calls predict **different signs** for different classes against an S-phase-dependent alkylator in a repair-limited, primed cell: CDK4/6i **antagonistic when concurrent**; BET / EZH2 / p300-CBP agents **neutral-to-sensitising**; DT2216 **sensitising**. These are currently inferred from other tumours (PMIDs 32109375, 41820523, 42702301, 28196596).
*Basis:* §3. *Test (in vitro, design only):* a matrix of the class agents × an **in-vitro activated ifosfamide surrogate** (ifosfamide itself needs hepatic activation) in CIC::DUX4 lines, Ewing lines, and a non-CIC, non-EWS-FLI1 round-cell line, concurrent and sequential arms, scored by synergy models, with RB, SLFN11 and *CCNE1* status recorded. **This is a laboratory design about a phenotype; it carries no implication for anyone's schedule.**
*Falsifier:* no class shows a sign different from additive in any line; or CDK4/6i is not antagonistic in RB-proficient CIC lines concurrently.
*Why untested:* the question only became worth asking once the chemo-sensitive phenotype was the baseline (Era B).

**[Forward Hypothesis] FH-F — lesion-versus-liver oligonucleotide exposure in a CIC::DUX4 lung-metastasis model.**
*Statement (Theoretical):* a systemically given phosphorothioate gapmer reaches lung metastatic nodules at a **lower** lesion-to-liver exposure ratio than a small molecule does, making oligonucleotide delivery — not junction design — the rate-limiting feasibility step. *Basis:* liver/kidney dominance of systemic ASO biodistribution (PMID 25666165) and the absence of any lung-nodule datum (§5.2).
*Test:* in imChCDS-derived lung metastases (PMID 41299516 reports metastatic tumours in immunocompetent hosts), quantify a control gapmer (non-targeting sequence — no CIC-DUX4 construct is proposed) versus a small-molecule comparator in lesion, normal lung and liver by quantitative hybridisation / LC-MS; add an inhaled arm.
*Falsifier:* lesion exposure of the gapmer comparable to the small molecule's lesion-to-liver ratio, or inhaled delivery reaching parenchymal lesions.
*Why untested:* no CIC-DUX4 oligonucleotide programme exists to motivate it.

**[Forward Hypothesis] FH-C — BCL-XL degradation versus a chemo-tolerant persister state** (carried from v6; platelet claim now sourced, PMID 41225624).
*Statement (Theoretical):* the persister reservoir (PMID 34413129) may depend on BCL-XL more than the bulk, so a BCL-XL degrader could engage persisters that CDK4/6i (bulk-targeting) does not. *Test:* BH3 profiling + DT2216 sensitivity in persisters generated from chemo-exposed Ewing and CIC-rearranged lines vs bulk. *Falsifier:* persisters no more BCL-XL-dependent than bulk, or both killed equally. *Note:* BH3 profiling has ≈ 0 EVSI for the **driver** question (`sims/10`); this concerns cell state.

**Carried from v6, not re-argued:** **FH-B** (chronic p300/CBP inhibition may carry a haematopoietic liability analogous to the argued EZH2i class effect; the CCS1477 serious-event terms in §3.1 are *marrow* toxicity in a dose-finding population and **do not test it** — a second-malignancy signal needs long exposure) and **FH-D** (split BET/EZH2 dependency by branch before any repurposing; the CRISPR matrix has `n = 0` CIC-DUX4 lines, so the test is on **expression-level or new-screen** data only).

---

## 9. What I Could Not Establish

- **No CIC-DUX4 ASO / siRNA / junction therapeutic or fusion-directed degrader** in PubMed or ClinicalTrials.gov. **bioRxiv / medRxiv, patents, conference abstracts and company pipelines were not searched.**
- **Lung delivery:** no source quantifying oligonucleotide or degrader exposure in lung metastases for any target relevant here; the §5 statements are about organs named in the cited reviews and about other tumours.
- **Alkylator-lens calls are inferences from other tumour types and other DNA-damaging agents** (doxorubicin, PARP inhibitors, cisplatin/etoposide, taxanes); **no experiment pairing any class with ifosfamide or an activated analogue in a CIC-like or Ewing-like line was found.** The tumour's RB, SLFN11 and p53 status are unmeasured. The calls for ST-01156 and BTX-A51 are "not callable".
- **PMDA / Japan status** of tazemetostat and valemetostat not checked (Eisai 2026-03-19 and HUTCHMED 2026-03-09 were not re-read tonight; carried from v6). The EMA list covers the **centralised** procedure only.
- **Unread:** efficacy by tumour type in NCT03568656's results; NCT03709680 ORR by tumour type; the full text of PMID 41554678 and of every paper cited at abstract level. **Full text was read for none of the papers cited tonight.**
- **Unverified in the registry:** whether a tazemetostat arm is dosing in NCT05627232, NCT04812366, NCT05890352, NCT07407283 (all `RECRUITING`; see §2); stop reason of NCT04575766 beyond "Sponsor Decision"; mechanisms of ARV-6723, NKT3964, DEG6498, OPN-6602, CP-383. (OPN-6602 / CP-383 NCTs from v6 — NCT06433947, NCT07030257 — were **not re-read tonight** and are not printed as entries.)
- **Grounding quality:** OpenMed NER (`--team v3-protac-aso`, 45 entities) **ran, exit 0**; my TSV parse recovered clean spans for only part of the entity list because multi-line spans are merged (42 of 80 data rows have fewer than four tab fields). Observed mis-labels: *CIC-DUX4* as CHEM (0.834) / Cell (0.502); *EP300* as Organism (0.575); *ARV-771* as Organism (0.911); *CCNE1* as CHEM (0.933) / Cell (0.470). **Unrecognised in the clean-span subset: tazemetostat, valemetostat, tulmimetostat, TT125-802, BT-O2C, iP300w, ZEN-3694, BMS-986158, AZD5153, CCS1477 (fragment only), DT2216, ST-01156, RBM39, vepdegestrant, CDK2/4/6/9, SLFN11, POLE, palbociclib, abemaciclib, tagtociclib, BTX-A51** — a parse and model-coverage limitation, **not** evidence the terms are not biomedical. Grounding is not fact-checking. `research_models.py check --team v3-lead` ran, exit 0.
- **Entailment scores** (8 pairs run; 0.789–0.991) are reading-order aids; **none clears a `[VERIFY]` tag.** The lowest (0.789, PMID 32109375) reflects that the abstract states the antagonism as an *expectation* and reports a schedule-dependent *finding* — read by me, §3.4.

**Red-team pass (one pass):**
1. *Load-bearing assumption:* that the index phenotype's alkylator response depends on cycling, repair-limited cells (`CASE-BASELINE.md` §4, itself inferred ~94% from the clinical course). If RB is lost or the response runs through another route, the CDK4/6i BLUNT-risk call collapses and the BET / EZH2 PROTECT-direction calls lose their DDR rationale.
2. *Disconfirmation searched:* for PROTECT-direction I looked for the opposite (CDK4/6i–chemo antagonism; EZH2i-driven SPM; marrow toxicity of CBP/BET inhibitors; CAMPFIRE no-separation; CFT8634 R2). The strongest disconfirmation of the **degrader** premise is clinical, not biological: CFT8634's biomarker-enriched stop for single-agent BRD9 degradation — carried as a warning that degradation ≠ efficacy.
3. *Alternative outside my lane:* the response may be explained by cell-state / DDR biology (`sims/10`) more than by any epigenetic target here; and PMID 41554678 raises the possibility that chemotherapy response in CIC-rearranged sarcoma is more common than the baseline assumes (§7) — which would weaken the "atypical case" framing, not any entry's mechanism. Flagged to the lead; not forced into a vector.
4. *Flip test:* if D4 (phenocopy) is true, every `fusion-confirmed only` row and the CDS-direct p300 / CDK2-9 evidence lose applicability; only BET, EZH2, CDK4/6, RBM39 and BCL-XL survive — and those rest on Ewing-proxy P1 evidence with SLFN11 contingent on EWS-FLI1 in Ewing. Tagged accordingly.
5. *Steer audit:* the brief steered me toward re-verifying v6 and toward the alkylator lens. I **tested** rather than confirmed: the only status changes I found were nil, the lens produced two HAZARD-class calls (CDK4/6i, CDK2) and two "not callable" rather than a uniform endorsement, and I found one MEK-related caution on a registered CIC-eligible trial. The steer supplied no evidence tier.

---

## 10. Method log (2026-12-28)

- **Registries (live):** ClinicalTrials.gov v2 API — 41 individual NCT reads plus five term searches (CIC × degrader / PROTAC × sarcoma / ASO × sarcoma / DT2216); NCT03568656 results module read; Federal Register API + full text (doc 2026-12367); openFDA `drugsfda` (tazemetostat NDA211723, vepdegestrant NDA 219835); **EMA centralised-medicines JSON** (2,778 records, timestamp 2026-12-27T18:02:43Z; sanity-checked: includes Withdrawn 437, Application withdrawn 288, Refused 72; known products Ibrance, Kisqali, Verzenios, Zejula found; `Vorinostat MSD` returns *Application withdrawn*). `lastUpdateSubmitDate` and `lastUpdatePostDate` differ by 1–3 days; I report **submit** dates.
- **PubMed (live, `pubmed_fetch.py --require-abstract`), all exit 0:** pools `cic_aso` 72, `cic_all` 251, `p300deg` 294, `betdeg` 496, `ezh2` 495, `aso_lung` 497, `protac_lung` 93, `cdk46chemo` 499, `betddr` 237, `p300ddr` 206, `ezh2slfn` 9, `ifos` 499, `rbm39` 142, `bclxl` 500, `ewsfli` 492, `asobiodist` 47, `cdkantag` 95, `slfn_alk` 99, `cic_cdk4` 9, `nkt` 100, `rego` ≤60, `carry` 11 (the eleven carried PMIDs, by `[uid]`). **Every PMID printed in this file is in one of these pools.** Pools were scanned by title/abstract regex and, for the CIC pool, ranked.
- **`rank --rerank`:** run on `cic_aso`, `cic_all`, `p300deg` — reading order only.
- **`entail`:** 8 pairs (E1 0.789 · E2 0.949 · E3 0.981 · E4 0.991 · E5 0.990 · E6 0.983 · E7 0.970 · E8 0.990); none clears `[VERIFY]`.
- **Estimators / free choices (ADR-0030):** no numerical contrast, aggregate or threshold was computed in this file; every number is quoted from a registry record, a primary source or a cited abstract, with its species and route given where the source states them. No pseudocount applies.
- **Counts (audited by script against the saved pools):** 58 distinct PMIDs appear in this file; **all 58 were returned by NCBI this session; 0 unresolvable.** Of these, `38275898` is named **only as a defect** (v6 D2), not cited as support; `27274050` (the wrong ARV-771 PMID) is also named only as a defect and is deliberately not in the fetched set. Two titles-only citations (42849551, 41619699) are marked as such. **52 distinct NCTs appear; 50 were re-read from `clinicaltrials.gov/api/v2` this session.** The other two (NCT06433947, NCT07030257) appear only in §9 as unread v6 carry-overs and are printed with **no status**.

---

## 11. Bibliography (every PMID below was returned by NCBI E-utilities via `pubmed_fetch.py` in this session; abstracts read, **full text read for none**)

**CIC-DUX4 / CIC-direct:** 34642317 · 40093518 · 41299516 · 42972022 · 28404587 · 40760094 · 32788348 · 40542203 · 42302177 · 41279843 (preprint; named only) · 41575738 · 41554678 · 36849535 (searched; not relied on)
**p300/CBP / BET / EZH2:** 42702301 · 41820523 · 35031563 · 28196596 · 42599162 · 43216646 · 36077617 · 27274052 · 41161568 · 42228563 · 42091886 · 42911688 · 42061730 · 40665325 · 33035459
**CDK:** 32109375 · 37306107 · 37875500 · 42314514
**SLFN11 / DDR:** 25779942 · 34413129 · 41883956 · 41620417 · 42260628 · 42318649 · 41970231
**Degrader landscape and delivery:** 43025096 · 43219213 · 43224623 · 41879829 · 41225624 · 42085934 · 41307210 · 42849551 · 41619699 (last two titles only)
**Oligonucleotides:** 25666165 · 42829049 · 43059283 · 39500647 · 27166877 · 31597037
**Registry / regulatory sources (all accessed 2026-12-28):** ClinicalTrials.gov NCTs as tabled in §2; Federal Register 2026-12367 (91 FR 37120; Docket FDA-2026-N-6402); openFDA `drugsfda` NDA211723 and NDA 219835; EMA centralised-medicines JSON (2026-12-27T18:02:43Z). Carried from v6 **without re-reading tonight** (`[VERIFY]` if load-bearing): Ipsen press release 2026-03-09; HUTCHMED 6-K 2026-03-09; Eisai 2026-03-19.

*Clinical / Experimental — not naturally achievable; for awareness only. Research and hypothesis generation, not medical advice. Nothing here applies to, or evaluates, any individual's care, regimen, dose or timing; questions of that kind belong with the treating oncologist and hospital pharmacist. Revisit when: a CIC-DUX4 junction is resolved by long-read sequencing; NCT03568656 efficacy-by-tumour-type is read; PMDA is checked; any p300/CBP, BET or EZH2 degrader is registered; or the 41554678 full text is read against `CASE-BASELINE.md` §8.*
