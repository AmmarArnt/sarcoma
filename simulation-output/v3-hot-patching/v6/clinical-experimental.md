# V3 PROTAC / ASO Specialist — Clinical / Experimental Track (Run 6 refresh)

**Clinical / Experimental — not naturally achievable; for awareness only.**

Date-stamp for every registry, regulatory and literature status in this file: **2026-12-26** (access date), unless a different date is given. Supersedes nothing: the June file (`v3/clinical-experimental.md`, 2026-06-14) is retained as the baseline and its defects are recorded in §2, not quietly fixed (ADR-0025 §1).

**Summary.** Covers: a live-verified refresh of published or registered ASO, degrader / induced-proximity, p300/CBP, BET, EZH2/PRC2 and CDK4/6 programmes relevant to a CIC-like / Ewing-like round-cell sarcoma with no confirmed fusion, plus six defects found in my own June file. Excludes: any junction-ASO, degrader or gene-therapy construct that is not a published construct or registered trial; any statement about an individual's care, regimen, dose or timing (`SCOPE.md`); dietary and other V3 sub-tracks (other specialists).

**Confidence: medium** — registry and Federal Register status were read live and are high-confidence; CIC-direct biology rests on a handful of abstract-level preclinical papers (full text was read for only two), and the driver is unresolved (D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping 90% CIs; neither is leading).

Case framing (`CASE-BASELINE.md`, Era B): there is **no P0 anchor**. CIC-DUX4-direct evidence is discounted to the D1+D2 posterior (≈0.42 per §5a: D1 0.311 + D2 0.105), Ewing / fusion round-cell-family evidence is up-weighted, and fusion-agnostic evidence keeps full weight. "Not CIC-DUX4" is not established.

---

## 1. What is new since 2026-06-14 versus unchanged

**Headline: for the core question — is there a CIC-DUX4 ASO, a CIC-DUX4-directed PROTAC or a fusion-specific degrader in the clinic — there is no change since June. None exists in the published or registered record I searched (§4).**

**New registrations (first submitted after 2026-06-14):**
- NCT07772024 — inobrodib + pomalidomide + dexamethasone vs standard available therapy, r/r myeloma, **phase 3**, RECRUITING (first submitted 2026-08-13). Haematological; no sarcoma arm.
- NCT07944105 — ZEN-3694 + radiation in UPS / myxofibrosarcoma (MD Anderson), phase 1/2, NOT_YET_RECRUITING (first submitted 2026-11-16; start 2027-05-31).
- NCT07749586 — ARV-6723 (Arvinas), advanced solid tumour, RECRUITING (first submitted 2026-07-17). **Target not stated in the record I read — not characterised.**
- NCT07862465 — valemetostat Medical Access Program, PTCL/ATLL, AVAILABLE (first submitted 2026-10-01). Haematological.

**Status / result changes:**
- TT125-802 (NCT06403436): now **COMPLETED** (primary and study completion 2026-06-30; n = 45; no results posted). Confirms the v5 "changed since v4" note.
- CCS1477 / inobrodib solid-tumour study (NCT03568656): **COMPLETED**; results first posted 2026-09-25 (**not read** — `[VERIFY]`).
- BMS-986158 paediatric (NCT03936465): COMPLETED (upd 2024-10-01).
- Tazemetostat: US NDA withdrawal formalised 2026-06-22; expanded-access programmes closed; several trials terminated or withdrawn (§3).
- CAMPFIRE (NCT05440786, abemaciclib in relapsed Ewing) and paediatric palbociclib NCT03709680: results posted (§5.4).
- Valemetostat NCT07303387 (solid tumours, Gustave Roussy): now RECRUITING.
- PMID 42599162 (Clin Cancer Res 2026): argument that EZH2i-associated myeloid risk is on-target class biology (§5.3).

**New to this track file, but not new to the repo and not new since June** (my June file omitted or missed them): NCT06414434 (BTX-A51 in CIC-rearranged sarcoma — registered 2024-05-07), NCT05253131 (ZEN-3694 + selumetinib; registered 2022, start 2026-08-04), NCT06820957 (COG VIrR + VDC/IE, terminated for drug supply), PMID 40093518 (BT-O2C), PMID 41299516 (p300/CBP MHCI suppression in an inducible CIC::DUX4 mouse model), PMID 42972022 (CDK2i + CDK9 in CIC models). The exact epub dates of the 2026 papers relative to 2026-06-14 were **not established**.

**Unchanged:** no CIC-DUX4 ASO / siRNA / shRNA / junction construct; no BET, EZH2 or p300/CBP **degrader** registered in any trial I found; no BETi trial selects on CIC molecular status; the clinical BETi agents are largely completed or closed; no p300/CBP-class trial has a sarcoma arm.

---

## 2. Defects found in my own June output (recorded, not quietly fixed)

| # | June statement | What the source / registry actually shows | Consequence |
|---|---|---|---|
| D1 | "dCBP-1 reduced CIC-DUX4 target expression", citing PMC8511258 (PMID 34642317) | Full text (119,334 chars) has **0** mentions of dCBP, dCBP-1, degrader or PROTAC; 103 mentions of iP300w. The paper is about the p300/CBP **inhibitor** iP300w (and A-485). Entailment of the June claim vs the abstract = neutral (0.65), resolved by the full-text grep. dCBP-1 is a myeloma-origin tool compound (PMID 42228563; advanced analogue dCBP-30). The actual CIC::DUX4 p300 degrader data are **BT-O2C** (PMID 40093518). | June claim **retracted**. June "Forward Hypothesis 2" was built on it and is **retracted in place**; replaced by FH-A below. |
| D2 | PMC10814785 (PMID 38275898) cited for PRC2-dependent states, BRD4 super-enhancer dependence and a CCND1/CDK4 link | Full text (74,541 chars) has **0** mentions of BRD4, BET, bromodomain, JQ1, OTX015, EZH2, PRC2, H3K27me3, CDK4, CCND1 or tazemetostat; it is p300-centric (77 mentions). A scan of 276 CIC-pool abstracts found **no CIC-DUX4 abstract** establishing BET or EZH2 dependency. | BET and EZH2/PRC2 rationale **in CIC-DUX4 specifically** is unsupported by the June citation → `[VERIFY]` and downgraded to P1/P2 transfer. The one abstract-level CIC-direct basis for CDK4/6i is PMID 28404587 (mouse CDS; Ccnd2 up; palbociclib and trabectedin blocked growth). |
| D3 | ARV-771 cited as PMID 27274050 | PubMed returns 27274050 = an unrelated paper ("Scaling identity connects human mobility and social interactions"). The ARV-771 paper is **PMID 27274052** (PNAS 2016, BET-PROTAC in CRPC). | Corrected. A wrong-PMID citation is a golden-rule-1 defect even though the PMID was not invented. |
| D4 | Tazemetostat "FDA withdrawn effective 2026-03-09"; withdrawal "worldwide"; would sweep in NCT04917042 | 2026-03-09 is **Ipsen's announcement** (all Ipsen markets). Epizyme notified FDA 2026-03-06; FDA's approval of NDA 211723 was withdrawn **as of 2026-06-22** (91 FR 37120). "Worldwide" is overstated: partners acted separately (§3). NCT04917042 (MPNST) is **ACTIVE_NOT_RECRUITING**, last submit 2026-05-08, no stop reason. | Corrected in §3. The repo-wide "2026-03-09" shorthand (CLAUDE.md, `sarcoma-contract`) is **not edited by me**; the discrepancy is reported to v3-lead. |
| D5 | June §4 used "Practical implication for this patient"; quoted a valemetostat trial dose | Breaches `SCOPE.md` (phenotype, not person; no dose in a form that can be acted on). | Not carried forward. Nothing in this file addresses an individual. |
| D6 | NCT03936465 (BMS-986158 paediatric) "includes Ewing sarcoma" | Registry conditions: Solid Tumor Childhood / Lymphoma / Brain Tumor Pediatric; eligibility text contains no "ewing". | **Unsupported by the registry record** → `[VERIFY]`. Not asserted here. |

Also recorded, not an error of mine: the lead's brief gave tazemetostat dates (2026-07-02, 2026-10-28, 2026-01-07, 2026-12-10) that are ClinicalTrials.gov **`lastUpdatePostDate`** values; the registry's **`lastUpdateSubmitDate`** values are one to three days earlier (§3). Both are shown below.

---

## 3. Tazemetostat — position exactly as each endpoint returned it (2026-12-26)

The discrepancy between sources is **recorded, not resolved by assertion**. Different endpoints measure different events.

| Endpoint | What it returned |
|---|---|
| **Federal Register** 2026-12367 (91 FR 37120, published 2026-06-22; Docket FDA-2026-N-6402) | "Approval is withdrawn as of June 22, 2026" under 21 CFR 314.150(d). Epizyme notified FDA **2026-03-06** of an increased second-primary-malignancy rate in SYMPHONY-1 (EZH-302) and of US market withdrawal. FDA met Epizyme 2026-04-16 and wrote 2026-04-20; Epizyme's request letter (2026-04-30) waived expedited procedures. NDA 211723 covers epithelioid sarcoma (2020-01-23) and the follicular-lymphoma indications (2020-06-18). |
| **openFDA drugsfda** (meta last_updated 2026-12-22) | NDA211723, TAZVERIK, marketing_status "**Discontinued**". Submissions listed: ORIG-1 AP 2020-01-23; SUPPL-5 AP 2024-08-13; SUPPL-4 AP 2023-11-16. **No 2026 withdrawal submission is listed** — openFDA lags the Federal Register. |
| **openFDA label** (last_updated 2026-12-25) | effective_time **20260429**, version 9. Both indications still present; Warnings & Precautions include secondary malignancies. A label is not a statement of current marketing. |
| **openFDA NDC** (last_updated 2026-12-25) | NDC 72607-100, marketing_start 20200123, **marketing_end 20290430**, category NDA. A listed future end date, not evidence of continued supply. |
| **Ipsen press release 2026-03-09** | Withdrawing Tazverik "in all indications from all Ipsen markets", "effective immediately"; "discontinuing all active tazemetostat clinical trials and expanded access programs". Notes continued availability in Japan, Macau, Hong Kong and China via partners. |
| **HUTCHMED 6-K 2026-03-09** (sec.gov) | Withdrawal and recall from mainland China, Hong Kong and Macau. |
| **Eisai 2026-03-19** | Discontinue administration in Japan; sales stop once no patients are receiving it. **PMDA formal status not checked** → `[VERIFY]`. |
| **EMA** (orphan page EU/3/18/2004) | Orphan designation (DLBCL) withdrawn April 2026 at sponsor request. No EU marketing authorisation is mentioned. The EMA central EPAR index was **not searched**, so "never authorised in the EU" is `[VERIFY]` for completeness. |

**ClinicalTrials.gov** (61 tazemetostat-intervention records: 17 ACTIVE_NOT_RECRUITING, 15 COMPLETED, 10 WITHDRAWN, 9 TERMINATED, 5 RECRUITING, 2 NO_LONGER_AVAILABLE, 2 NOT_YET_RECRUITING, 1 SUSPENDED):

| NCT | Status | Submit / Post | Registry stated reason |
|---|---|---|---|
| NCT04225429 (EAP, epithelioid sarcoma) | NO_LONGER_AVAILABLE | 2026-07-01 / 2026-07-02 | — |
| NCT03874455 (EAP, solid tumours) | NO_LONGER_AVAILABLE | 2026-07-01 / 2026-07-02 | — |
| NCT02875548 | TERMINATED | 2026-10-05 / 2026-10-28 | "Sponsor decision; no additional participant enrollment was anticipated" |
| NCT04204941 (+ doxorubicin, ES/STS) | TERMINATED | 2026-01-05 / 2026-01-07 | "FDA and Ipsen alignment: unfeasibility … inability to meet enrolment targets. No safety concerns" |
| NCT05023655 (ARID1A) | TERMINATED | 2026-11-17 / 2026-12-10 | Ipsen discontinued all active tazemetostat trials and EAPs for a clinically unfavourable benefit-risk profile (with lenalidomide + rituximab) |
| NCT04241835 | TERMINATED | 2026-11-12 (submit) | "emerging safety data from another clinical trial" |
| NCT05983965 | TERMINATED | 2026-04-14 (submit) | "increased risk of secondary malignancies" |
| NCT07282548 | WITHDRAWN | 2026-04-24 (submit) | "updated safety data" |
| NCT06692452 | WITHDRAWN | 2026-03-27 (submit) | "temporary closure due to a safety concern" |
| NCT04917042 (MPNST) | ACTIVE_NOT_RECRUITING | 2026-05-08 (submit) | not terminated |
| NCT02601950 (STS basket) | COMPLETED | 2025-06-19 (submit) | — |

Many NCI-sponsored tazemetostat trials remain ACTIVE_NOT_RECRUITING with Nov–Dec 2026 updates (e.g. NCT03854474, 2026-12-10). Four records matching the tazemetostat query are still RECRUITING (NCT05627232, NCT04812366, NCT05890352, NCT07407283); **I did not verify that a tazemetostat arm is active in them** → `[VERIFY]`.

**How the differing dates fit together (inference, not an assertion by any source):** (a) the brief's dates are post-dates, the registry also carries submit-dates; (b) openFDA lags the Federal Register; (c) 2026-03-09 is the sponsor announcement, 2026-06-22 is the NDA withdrawal date.

**Position, with F/R annotation (as of 2026-12-26):** tazemetostat is not a live option in any jurisdiction I checked. **F4** (US — withdrawn 2026-06-22; Japan and China/HK/Macau — sponsor/partner withdrawal; EU — no authorisation found, orphan designation withdrawn, `[VERIFY]` EPAR). **R4** (regulatory/safety-triggered; biology-silent for anti-tumour efficacy). PMID 42599162 argues the myeloid risk is **target-mediated**, which would make R4 a class liability rather than a one-agent issue — that is an argument (Mechanistic), not new data. **Never approved for any round-cell sarcoma.** Directness **P2** (epithelioid sarcoma, PMID 33035459). In this tumour: Mechanistic, extrapolated, with no CIC-direct EZH2 dependency evidence (D2); and the DepMap result (`L-V3-PRC2dep`, KILLED: 0/27 EZH2-dependent lines, mean gene effect +0.010 vs −0.088) argues against the extrapolation on the Ewing branch.

> Note to v3-lead: `translational-feasibility-layer.md` lists tazemetostat as "F4 (US), F3 (EU)". My EMA check does not support F3-EU (no EU authorisation found; orphan designation withdrawn). I have not edited that layer.

---

## 4. ASO and junction-directed approaches

**Result: no published or registered CIC-DUX4 ASO, siRNA, shRNA or junction-directed construct was found.** Tier for any such construct: Theoretical. F5, R0. **Driver-contingent HOLD** (fusion-confirmed only).

**Searched (ADR-0026):**
- PubMed (live, `pubmed_fetch.py`, `--require-abstract`): `("CIC-DUX4" OR "CIC::DUX4" OR "CIC-DUX4 sarcoma" OR "CIC-rearranged sarcoma") AND (antisense OR oligonucleotide OR siRNA OR shRNA OR "RNA interference" OR junction OR "fusion-specific")` → 5 records (36849535, 29104083, 28643791, 27879517, 26752546), **none** a CIC-DUX4 oligonucleotide. Entailment negative control ("a published CIC-DUX4 junction ASO has been reported") → neutral 0.98; no score clears `[VERIFY]`.
- ClinicalTrials.gov: conditions CIC-DUX4 / "CIC-rearranged sarcoma" / "CIC rearranged" / Ewing-like / round cell; terms CIC-DUX4, CIC::DUX4, "CIC DUX4 sarcoma", capicua; interventions (antisense, antisense oligonucleotide, oligonucleotide, siRNA, ASO, RNAi) × (sarcoma, Ewing sarcoma). Two hits, both irrelevant.
- **Not searched:** bioRxiv / medRxiv, patents, conference abstracts, company pipelines. "Not found in PubMed or ClinicalTrials.gov; preprints, patents and pipelines not searched" is the correct statement. This is not "no such construct exists".

**Closest published analogue (different fusion).** NCT02736565 — pbi-shRNA EWS/FLI1 Type 1 lipoplex (Gradalis; Ewing; targets the type-1 EWS/FLI1 junction transcript): COMPLETED, phase 1, last submit 2023-11-09, n = 7, **no results posted**. Preclinical: PMID 27166877 (Mol Ther 2016). I found no clinical-results publication. (PMIDs 36780200, 27109631, 28338569 are a different construct — autologous GMCSF/bi-shRNA-furin immunotherapy — and are not this agent.) Tier: Clinical-Trial (phase 1, no readout) for an Ewing junction; P1; **fusion-confirmed only**.

**Why the hold stands.** The CIC-DUX4 junction is variable at the nucleotide level across patients (file 02), so a junction ASO is per-patient by construction. This phenotype has no confirmed fusion. Precedent that individualised ASOs can be made at all: milasen (PMID 31597037, NEJM 2019; a neurological indication, not oncology, and a different delivery problem). **What would release the hold:** long-read WGS + RNA-seq resolving a junction (driver EVSI ranking, Sim 8). Without it, a junction ASO has no target sequence.

---

## 5. Clinical landscape by class

Per-entry fields: modality; tier; mechanism; CIC-DUX4-specific evidence; registry (live, 2026-12-26); F/R; Directness; driver-contingency. Published trial doses are not reproduced.

### 5.1 p300/CBP (inhibitors and degraders)

Mechanism (all): inhibition of the p300/CBP KIX/HAT/bromodomain function reduces H3K27ac-dependent transcription; for CIC::DUX4 the fusion protein recruits p300 and depends on it for target activation.

| Agent | Modality | Evidence in CIC-DUX4 | Registry (2026-12-26) | F / R | Directness | Driver tag |
|---|---|---|---|---|---|---|
| iP300w | Tool inhibitor | PMID 34642317 (Oncogenesis 2021; PMC8511258): CIC-DUX4 requires P300/CBP; iP300w suppresses CIC-DUX4 activity and xenograft growth. **Preclinical-Animal**, abstract + full text. Entailment 0.996. | not clinical | F5 / R0 | CIC-DUX4-direct (≈D1+D2 weight) | CDS-direct only; fusion-agnostic applicability **unchecked** |
| **BT-O2C** (iP300w-based p300 degrader) | Degrader (published) | PMID 40093518 (RSC Med Chem 2025): cytotoxic in CDS lines (IC50 152–221 nM); reduces ETV1/4/5. **Preclinical-Cell**. This is the real CIC::DUX4 p300 degrader datum (see D1). Entailment 0.994. | not clinical | F5 / R0 | CIC-DUX4-direct | as above |
| p300 / MHCI in inducible CIC::DUX4 mouse (imChCDS) | Biology | PMID 41299516 (Mol Cancer 2025; PMC12659477): P300/CBP-mediated MHCI suppression; P300/CBP inhibition restores MHCI and triggers anti-tumour immune responses in an immunocompetent host. **Preclinical-Animal**, abstract level. Entailment 0.996. | — | — | CIC-DUX4-direct | see §7 |
| Inobrodib (CCS1477) | Bromodomain inhibitor | None direct | NCT04068597 (haem, P1/2, RECRUITING, upd 2026-06-19; n = 250 est.; primary completion 2027-03-31; no results). NCT03568656 (solid tumours, P1/2, **COMPLETED**, upd 2026-09-01; n = 219; results posted 2026-09-25, **unread**). **NCT07772024 (myeloma P3, RECRUITING, upd 2026-11-19; NEW).** NCT07096778 (myeloma P2, RECRUITING, upd 2026-09-16). | haem F3; **this phenotype F3/F4** (solid-tumour study closed; no sarcoma arm) / R0 for sarcoma | P3/P4 | fusion-agnostic *mechanism*, CDS-dependence unchecked on other drivers |
| TT125-802 | CBP/p300 bromodomain inhibitor | None direct | NCT06403436 — **COMPLETED** (P1, n = 45; primary and study completion 2026-06-30; last submit 2026-07-06; no results posted). | F4/F3 / R0 (no readout) | P3/P4 | as above |
| Pocenbrodib | p300/CBP inhibitor | None | NCT06785636 mCRPC, P1/2, RECRUITING, upd 2026-08-18 | F3 / R0 | P4 | — |
| EP31670 | Dual BET + CBP/p300 | None | NCT05488548 P1, status UNKNOWN, upd 2025-01-12 | F4-ish (unknown) / R0 | P4 | — |
| FT-7051 | CBP/p300 | None | NCT04575766 mCRPC, TERMINATED, upd 2023-08-08 (stop reason not read) | F4 / `[VERIFY]` | P4 | — |

Other p300/CBP degrader literature (none CIC-specific): PMID 42091886 (paralog-selective p300 degrader, haematological), PMID 42228563 (dCBP-30, myeloma). Reviews PMID 42911688 and 42061730 state clinical approval of this class lags. **No p300/CBP or BET degrader is registered in any trial I found** (queries: `p300 degrader`, `CBP degrader`, `BET degrader`, `BRD4 degrader`, `ARV-771`). Surfaced by a "CBP inhibitor" query but **not characterised** (mechanism not verified): NCT06433947 (OPN-6602), NCT07030257 (CP-383) — omitted from the table on purpose.

`L-D1-CAUSAL` is a separate question from clinical-stage inobrodib / TT125-802: see §7.

### 5.2 BET inhibitors and BET degraders

Mechanism: displace BRD2/3/4 from acetylated H3K27 at super-enhancers; degraders (PROTACs) recruit an E3 ligase to BRD4 for proteasomal removal.

| Agent / trial | Status (2026-12-26) | Notes | F / R | Directness |
|---|---|---|---|---|
| BMS-986158 NCT02419417 (advanced tumours) | COMPLETED, results posted 2022-06-16, n = 83; PMID 36077617 (PMC9454848) | Phase 1/2a published | F4 / R2 or R5 `[VERIFY]` | P3 |
| BMS-986158 NCT03936465 (paediatric) | COMPLETED, upd 2024-10-01, n = 41, no results | **Ewing not named in registry conditions (D6)** | F4 / — | P2–P3 `[VERIFY]` |
| BMS-986158 NCT04817007 (myelofibrosis) | ACTIVE_NOT_RECRUITING | haem | — | P4 |
| AZD5153 NCT03205176 | COMPLETED, upd 2021-05-05, n = 49, no results | — | F4 / `[VERIFY]` | P3 |
| Birabresib NCT02259114 / NCT02698176 | COMPLETED / TERMINATED (upd 2021-01-07) | NUT midline etc. | F4 / `[VERIFY]` | P3 |
| **ZEN-3694 + selumetinib ± durvalumab NCT05253131 (UAB)** | RECRUITING, P2, upd 2026-08-21; start 2026-08-04 | Conditions MPNST / NF1 / Sarcoma. Phase 1 Parts A/B eligibility lists **"Ewing or Ewing-like sarcoma"**, UPS, unclassified sarcoma, RMS, MPNST, OS, synovial, DSRCT | **F2/F3** for the sarcoma class; not CIC-selected / R0 | P1–P2 |
| **ZEN-3694 + RT NCT07944105 (MD Anderson, UPS/MFS)** | NOT_YET_RECRUITING, P1/2, upd 2026-11-16 (**new**) | start 2027-05-31 | F3 / R0 | P2 (not round-cell) |
| ZEN-3694 + nivolumab ± ipilimumab NCT04840589 | RECRUITING, upd 2026-12-11 | **excludes sarcoma** | — | — |
| Other ZEN-3694 NCI trials (NCT05111561, NCT05803382, NCT05053971, NCT05327010, NCT05019716 NUT carcinoma) | not sarcoma-specific | — | — | P4 |
| Pelabresib, INCB057643, ABBV-744, JAB-8263 | primarily myelofibrosis / other; not individually re-verified | — | `[VERIFY]` | P4 |
| OTX015 NCT02296476 | **not re-checked** | — | `[VERIFY]` | — |

**No BETi trial selects on CIC molecular status.** CIC-DUX4-direct BET dependence is unsupported by the June citation (D2). Literature: PMID 41161568 (systematic review of BETi in paediatric sarcoma; GNE-987 BRD4 degrader promising, clinical translation difficult); Ewing BETi preclinical PMIDs 26623725, 27259270, 29898995, 27006472 (P1 only; **not split by CIC-DUX4 branch**). PMID 41161003 (EPICYCLE, RMS): primary synergy objective not met. Preclinical BET-PROTAC: ARV-771 **PMID 27274052** (corrected, D3); an osteosarcoma BET-PROTAC paper (PMC6814818; title verified via esummary only — content `[VERIFY]`).
Driver tag: BETi mechanism is fusion-agnostic *in principle*, but **BET dependence on the CIC-DUX4 branch is unchecked** (ADR-0029) and the Ewing evidence is P1 only.

### 5.3 EZH2 / PRC2 (post-tazemetostat)

Mechanism: inhibit the EZH2 (or EZH1/2) methyltransferase subunit of PRC2, reducing H3K27me3. Tier in this tumour: Mechanistic (no CIC-direct dependency evidence, D2; `L-V3-PRC2dep` KILLED on the Ewing branch).

| Agent | Registry (2026-12-26) | Notes | F / R | Directness |
|---|---|---|---|---|
| Valemetostat (EZH1/2) | NCT07303387 (Gustave Roussy, solid tumours incl. clear-cell endometrial/ovarian) RECRUITING P2, upd 2026-04-16; NCT06244485 (+ DXd ADCs) ACTIVE_NOT_RECRUITING, upd 2026-09-11; NCT07862465 (haem access) AVAILABLE | Many other trials not scanned for terminations → `[VERIFY]`. Japan approval claim (from the feasibility layer) not re-verified (PMDA unchecked). | F3 for solid tumours / R0 for sarcoma | P2–P4 |
| Tulmimetostat (DZR123/CPI-0209) | NCT04104776 RECRUITING P1/2, upd 2026-12-04 (advanced solid tumour, mesothelioma, ovarian clear cell) | — | F3 / R0 | P3 |
| HH2853 (EZH1/2, Haihe) | NCT04390737 RECRUITING P1/2, upd 2026-01-28; conditions include **Epithelioid Sarcoma** | registered 2020; epithelioid, not round-cell | F3 / R0 | P2 |
| Mevrometostat (Pfizer) | NCT06551324, NCT06629779 (P3) ACTIVE_NOT_RECRUITING; NCT07028853 RECRUITING | prostate programmes | — | P4 |
| Rinzimetostat (ORIC) | NCT07723248 P3 RECRUITING, upd 2026-12-02 | prostate | — | P4 |

The class is still being developed after tazemetostat's withdrawal. **PMID 42599162** (Clin Cancer Res 2026): argues EZH2i myeloid second-primary-malignancy risk is on-target class biology (cited SPM 5.7% vs none — verified from the abstract; the "18/318" figure carried from an earlier note is **`[VERIFY]`**). Tier: Mechanistic (a perspective, not new data). It answers my June question about valemetostat only as a hypothesis — there is no valemetostat-specific SPM data. **No EZH2 degrader is in clinical development that I found.**

### 5.4 CDK4/6 inhibitors (and adjacent cell-cycle agents)

Mechanism: block CDK4/6-mediated RB phosphorylation → G1 arrest in cycling cells. Targets the **cycling bulk, not the persister reservoir** (`chemosensitivity-ddr-cellstate-layer.md`). Mechanism is fusion-agnostic (cell cycle), so the driver tag is **fusion-agnostic** — but see the tolerability and outcome data below.

| Trial | Status | Result / note | F / R | Directness |
|---|---|---|---|---|
| **CAMPFIRE NCT05440786** (abemaciclib + irinotecan + temozolomide vs irinotecan + temozolomide, relapsed Ewing; randomised P2) | ACTIVE_NOT_RECRUITING, upd 2026-10-02; results posted 2026-03-12 | n = 46 (30 vs 16). Registry-posted median PFS (BIRC, frequentist; 95% CI): **2.79 (1.74–13.32) vs 2.89 (1.25–5.13) months**; censored 8 vs 3; Bayesian analysis shows NA. No PFS separation is visible; the confidence intervals are wide. | R2 for the *combination tested* (not a monotherapy or biomarker-selected negative) | P1 |
| NCT03709680 (palbociclib + chemo, paediatric Ewing/solid tumours) | COMPLETED, upd 2026-09-14; results posted 2026-10-07; n = 128 | Primary outcomes are safety/DLT/ORR; **ORR by tumour type not extracted** → `[VERIFY]` | — | P1–P2 |
| NCT04129151 (palbociclib + ganitumab, Ewing) | TERMINATED, upd 2024-07-31 | PMID 37306107: 10 evaluable, 0 responders, 6-month PFS 30%; closed for ganitumab supply | R5 (supply) | P1 |
| NCT04238819 (abemaciclib + irinotecan + temozolomide, paediatric solid) | COMPLETED, upd 2026-02-08 | — | — | P2 |
| NCT04040205 (abemaciclib, bone/soft-tissue sarcoma with CDK pathway alterations; MCW) | RECRUITING P2, upd 2026-07-27 | alteration-selected | F2/F3 | P2 |
| NCT06113809 (palbociclib + pembrolizumab, sarcoma) | RECRUITING P1, upd 2026-05-20 | — | F2/F3 | P2 |
| DDLPS: NCT02846987; SARC041 NCT04967521 (P3) | ACTIVE_NOT_RECRUITING, upd 2026-09-30 | amplification-driven; P2 | — | P2 |

CIC-direct basis: PMID 28404587 (Cancer Res 2017; mouse CDS; Ccnd2 up; palbociclib and trabectedin blocked growth) — abstract level, **Preclinical-Animal**. Other: PMID 42314514 (ribociclib + copanlisib synergy in Ewing, preclinical); PMID 37875500 (palbociclib in advanced sarcoma selected by CDK4/CDKN2A expression; PMC10598203).
**CDK2 / CDK9 / CDK7 (new CIC-direct line):** PMID 42972022 (Commun Med 2026; PMC13728178): CIC-rearranged sarcoma depends on MYC; CDK2i tagtociclib + CDK9 co-inhibition synergistic in patient-derived CIC::DUX4 and CIC::NUTM1 models (first CIC::NUTM1 model). **Preclinical-Animal** (NSG xenografts), abstract level; entailment 0.991. Tagtociclib (PF-07104091) NCT04553133: P2, ACTIVE_NOT_RECRUITING, upd 2026-05-04; SCLC/ovarian/breast — **no sarcoma arm**. F3 / R0 for this phenotype; CIC-DUX4-direct; **fusion-contingent as evidenced** (CIC models only).

### 5.5 CIC-specific registrations and adjacent

| NCT | What | Status (2026-12-26) | Notes | F / R |
|---|---|---|---|---|
| **NCT06414434** | BTX-A51 (CK1α + CDK7/9 inhibitor; PMID 40665325, MDS/AML P1) in liposarcoma or **CIC-rearranged sarcoma** | ACTIVE_NOT_RECRUITING, P1, upd 2026-06-29; first submitted 2024-05-07; start 2024-09-30; primary completion 2027-01-15; no results | Pre-dates June — an **omission in my June file**, not a new registration. The only registered trial I found that names CIC-rearranged sarcoma as a *target* condition. Enrolment is not open. | **F3** (no longer recruiting) / R0 |
| NCT06820957 | COG P2/3 VIrR + VDC/IE; conditions include CIC-rearranged sarcoma | TERMINATED, upd 2026-10-02; whyStopped "Drug supply issues"; n = 2 actual (per `evidence-refresh-2026-12.md`) | Cross-reference only. **R5, biology-silent.** | F4 / R5 |
| NCT05357768 | Observational CIC-DUX4 / BCOR-CCNB3 / URCS collaboration (Rizzoli) | RECRUITING, upd 2025-05-29 | observational | — |
| NCT07188532 | Mayo BEAR radiotherapy; Ewing + round-cell sarcoma with EWSR1-non-ETS | RECRUITING, upd 2026-10-02 | not a drug | — |
| NCT05253131 | see §5.2 | — | — | — |

### 5.6 Degraders and chemically induced proximity near this phenotype

| Entry | Modality | Status / evidence (2026-12-26) | F / R | Directness | Driver tag |
|---|---|---|---|---|---|
| **ST-01156 (NCT07197554)** | RBM39 molecular-glue degrader (SEED Therapeutics) | RECRUITING, P1/1B, upd 2026-11-10; first submitted 2025-08-28; start 2025-12-01. Conditions include **Ewing Sarcoma**; eligibility has an adolescent-with-Ewing clause. No efficacy data seen. Mechanism of the RBM39 → splicing dependency in this tumour is **unestablished** (Theoretical for this phenotype). | **F2/F3** / R0 | P1 (Ewing) | fusion-agnostic *mechanism*; CIC branch **unchecked** |
| DT2216 + irinotecan (NCT06620302) | BCL-XL PROTAC (COG) | ACTIVE_NOT_RECRUITING, P1/2, upd 2026-12-03. Conditions: recurrent childhood solid neoplasm + fibrolamellar carcinoma; sarcoma not named | F3 / R0 | P3 | fusion-agnostic |
| CFT8634 (NCT05355753) | BRD9 degrader | TERMINATED, upd 2024-12-12. whyStopped: "High levels of BRD9 degradation did not result in sufficient efficacy in heavily pre-treated synovial sarcoma and SMARCB1-null solid tumor patients treated with CFT8634 as a single agent" | F4 / **R2, biomarker-enriched** (carries negative biology for single-agent BRD9 degradation in synovial) | P2 | synovial/SMARCB1-specific |
| FHD-609 (NCT04965753) | BRD9 degrader | TERMINATED, upd 2025-02-27, "Sponsor decision" | F4 / no R-code assignable | P2 | — |
| ARV-6723 (NCT07749586) | **uncharacterised** (target not stated in the record I read) | RECRUITING, upd 2026-11-18; first submitted 2026-07-17 | — / `[VERIFY]` | — | — |
| EB-TCIP (PMID 41307210, JACS 2025; PMC12851799; 40166278 is the preprint-indexed duplicate) | Chemically induced proximity: fusion **rewiring** rather than degradation | Preclinical (EWS::FLI1 context); not CIC-DUX4 | F5 / R0 | P1 | fusion-confirmed only |
| dCDK9-010 and MDM2-recruiting P-TEFb/BET degraders (PMID 42318649, Adv Sci 2026; PMID 41970231, MedComm 2026) | Degrader | Preclinical; Ewing xenograft; **p53-WT dependent** | F5 / R0 | P1–P2 | p53-status-contingent |
| Degron tools in Ewing (PMID 42879021) | Research tool | Preclinical | F5 | P1 | — |
| RVU120 (CDK8/19; NCT05052255) | Kinase inhibitor | solid tumours TERMINATED, upd 2026-09-15; others in AML/MDS. CDK8 / Mediator-trapping Ewing literature: PMIDs 42968649, 42447057, 42447071 (Cancer Discovery 2026; **no CIC mention in abstracts**) | F4 / `[VERIFY]` | P1 (Ewing) | fusion-agnostic claim **unchecked** on CIC branch |

Adjacent, flagged to the lead: LSD1 — NCT03514407 (INCB059872, relapsed Ewing) TERMINATED, upd 2025-10-20, "Strategic Business Decision" (**R5**); NCT03600649 (seclidemstat) UNKNOWN. TK216 (EWS-FLI1 inhibitor): NCT02657005 TERMINATED, upd 2025-01-29, "Sponsor Decision", results posted 2024-11-07 (n = 85); NCT05046314 (TK216 + vincristine, China) COMPLETED, upd 2026-03-18, n = 15. Both are Ewing (P1) and **fusion-confirmed only**.

---

## 6. Driver-contingency summary

| Class | Applies without a confirmed fusion? | Status in this file |
|---|---|---|
| Junction ASO / siRNA / shRNA | **No** — needs the junction sequence; per-patient | **HOLD** (F5, R0). Release: junction resolved by long-read WGS + RNA-seq. |
| Fusion-directed PROTAC / EB-TCIP rewiring | **No** — needs the fusion protein | **HOLD** (F5, R0) |
| Junction vaccine / CAR-T / TCR-T | **No** | **HOLD** (V4 specialist's lane; noted only) |
| MCL1 "re-arm" line | Driver-contingent | **HOLD.** Drop-out across driver-posterior sweeps moved 99.1% → 91.3% (Sim 13 re-derivation); do not over-state the demotion — it is still contingent. |
| p300/CBP inhibition or degradation | CDS-direct evidence only; applicability to a D4 phenocopy **unchecked** | Fusion-contingent *as evidenced* |
| BETi | Mechanism fusion-agnostic; CIC-branch dependence **unchecked** (D2) | Ewing/P1 evidence only |
| EZH2i | Mechanism fusion-agnostic; no CIC-direct dependency; `L-V3-PRC2dep` KILLED (Ewing branch) | Mechanistic, extrapolated |
| CDK4/6i; CDK2/9 | Cell-cycle mechanism fusion-agnostic; CIC-direct support from mouse CDS and PMID 42972022 | **Fusion-agnostic** (bulk-targeting caveat) |
| ADR-0029 check | The DepMap round-cell set is 24 Ewing + 3 CIC-DUX4 lines pooled; **any DepMap-derived claim here that was not split is an Ewing/P1 claim**. n = 3 is a direction, not a precise probability. | I made no new pooled-DepMap claims in this file. |

**Atypical-case note.** About 5% of clinically and histologically similar cases have no confirmed fusion; this case is one, and the driver posterior is a coin flip between cryptic CIC-DUX4 and a phenocopy. Everything in the first three rows above does not apply to such a case until a fusion is resolved, and nothing in this file says it is "not CIC-DUX4".

---

## 7. V3 → V4 / MHC-I flag note (for v4-lead and orchestrator)

Reported as a **trade-off**, not a win.
- **p300/CBP inhibition → MHC-I restoration** has an independent experimental statement in PMID 41299516 (inducible CIC::DUX4 mouse, immunocompetent host; Preclinical-Animal, abstract level). It points in the same direction as `L-D1-CAUSAL`, but it **does not rescue the dropped in-silico number**: night 13 (2026-12-26) lowered `L-D1-CAUSAL` 0.45 → 0.25 (percentile-rank statistic +1.403 points against a declared +2.000 bar; Mann-Whitney 3 v 3 p = 1.0000). **Do not carry +0.2895 forward as a standing positive.** Clinical-stage inobrodib / TT125-802 are a separate question from that in-silico module.
- Trade-off: p300/CBP inhibition in haematopoietic cells has a class-level liability question (FH-B); the NCT03568656 results are posted and unread.
- **EZH2i → MHC-I / antigen presentation** is a class effect described in the literature, but the class has just had a safety-driven withdrawal and its CIC-direct dependency is unsupported (D2); I did not verify HLA-B items this run.
- Whether any registered BET, p300/CBP or EZH2 trial measures MHC-I as a pharmacodynamic endpoint was **not checked** (registry outcome fields not scanned).

---

## 8. Forward Hypotheses

All are Theoretical or Mechanistic; none is evidence. They are about the phenotype's option space and experiments, not about any person.

**[Forward Hypothesis] FH-A — p300 degradation vs inhibition at matched target engagement in CIC::DUX4 models (replaces retracted June FH-2).**
*Statement:* because CIC::DUX4 acts mainly through direct p300 interaction (PMID 38275898) and BT-O2C degradation is cytotoxic in CDS lines (PMID 40093518), degrading p300 removes both the HAT-dependent and scaffolding functions, so at matched engagement it should depress the ETV1/4/5 programme and restore MHCI further than iP300w-type inhibition does in the same immunocompetent imChCDS host (PMID 41299516).
*Mechanistic basis:* inhibitors leave the p300 protein as a scaffold for fusion-recruited complexes; a degrader removes it.
*Test:* paired iP300w vs BT-O2C in the imChCDS model and CDS lines, matched on p300 occupancy / residual protein, readouts ETV1/4/5, surface MHC-I, CD8 infiltration, tumour growth; include a CIC-wild-type / Ewing line as a specificity control and a CBP-paralog readout.
*Falsifier:* if inhibitor and degrader are equivalent on ETV/MHC-I and growth at matched engagement, or if degrader MHC-I effect is not seen, the scaffolding argument fails.
*Why untested:* degrader tools are recent (2025) and CIC::DUX4 models few.

**[Forward Hypothesis] FH-B — chronic p300/CBP inhibition may carry a haematopoietic liability analogous to the argued EZH2i class effect.**
*Statement (Theoretical):* if the myeloid second-primary-malignancy signal with EZH2i is on-target chromatin biology (PMID 42599162), chronic p300/CBP inhibition — which also reprograms haematopoietic chromatin — may show a comparable signal in long-exposure cohorts.
*Basis:* by analogy only; no p300/CBP-specific data are cited.
*Test:* pre-specify second-malignancy and clonal-haematopoiesis monitoring in the inobrodib programmes (NCT04068597, NCT07772024), and a murine long-term-exposure study with CHIP-clone tracking.
*Falsifier:* no excess second malignancies or clonal expansion at matched exposure duration in either the mouse study or the registered cohorts.
*Why untested:* exposure durations in the p300/CBP class have been short.

**[Forward Hypothesis] FH-C — BCL-XL degradation versus a chemo-tolerant persister state.**
*Statement (Theoretical):* the chemo-tolerant persister reservoir (PMID 34413129; SLFN11-associated tolerance) may depend on BCL-XL, so a BCL-XL degrader (DT2216, NCT06620302) could preferentially engage persisters that CDK4/6i (bulk-targeting) does not.
*Basis:* DT2216 is an on-target BCL-XL PROTAC in the COG trial; persister anti-apoptotic dependence is a plausible bridge but is **not established** in CIC-like tumours. I make no claim that DT2216 spares platelets without a source → `[VERIFY]`.
*Test:* BH3 profiling plus DT2216 sensitivity in persisters generated from chemo-exposed Ewing / CIC-rearranged lines versus bulk.
*Falsifier:* persisters are no more BCL-XL-dependent than the bulk, or BCL-XL loss kills bulk and persisters equally. (Note: BH3 profiling has ≈ 0 EVSI for the driver question per `sims/10`; this hypothesis is about the cell-state, not the driver.)

**[Forward Hypothesis] FH-D — a registry-level test of CIC-branch dependence before any BET or EZH2 repurposing.**
*Statement (Mechanistic):* the BET and EZH2 rationale for CIC-DUX4 is currently Ewing-derived (D2); splitting the existing Ewing/CIC dependency data by branch (24 Ewing vs 3 CIC-DUX4 lines, with the three CIC values listed individually, ADR-0029) would show whether BRD4 and EZH2 dependencies exist on the CIC branch at all.
*Falsifier:* all three CIC-DUX4 lines sit at or above the Ewing median for BRD4 / EZH2 gene effect (no dependency), which would downgrade BET/EZH2 to P1-only. n = 3 is a direction, not a precise probability.

---

## 9. What I Could Not Establish

- **No CIC-DUX4 ASO / junction construct** in PubMed or ClinicalTrials.gov. Preprints, patents, conference abstracts and company pipelines were **not searched**.
- **EU status of tazemetostat:** EMA central EPAR index not searched (`[VERIFY]`). PMDA formal status for tazemetostat and valemetostat not checked.
- **Tazemetostat still-RECRUITING records** (NCT05627232, NCT04812366, NCT05890352, NCT07407283): whether a tazemetostat arm is active was not verified.
- **Unread posted results:** NCT03568656 (CCS1477 solid, posted 2026-09-25); NCT03709680 ORR by tumour type.
- **Mechanisms** of OPN-6602, CP-383 and ARV-6723 not established.
- **18/318 SPM figure**; OTX015 NCT02296476 status; osteosarcoma ARV-771 paper content (PMC6814818, title only); stop reasons for FT-7051 — all `[VERIFY]`.
- **Epub dates** of the 2026 papers relative to 2026-06-14 not established.
- **Depth:** full text was read for only PMC8511258 and PMC10814785 (keyword grep). Everything else is **abstract level**. NER grounding confirms names, not claims; entailment scores are reading-order aids and clear nothing.
- No BETi or EZH2i **CIC-DUX4-direct** dependency evidence exists in what I read; absence in a 276-abstract pool is not proof of absence.

**Red-team pass (one pass):**
1. *Load-bearing assumption:* that CIC-DUX4-direct preclinical evidence (p300, CDS mouse CDK) carries weight ≈ D1+D2 (≈0.42) for this phenotype. If the phenocopy (D4) is true, those entries fall a rung; the p300 line is the most exposed.
2. *Disconfirmation:* I searched as hard for negatives as positives — CFT8634 (biomarker-enriched R2), CAMPFIRE (no visible PFS separation), BMS-986158/AZD5153 modest clinical activity, `L-V3-PRC2dep` KILLED, `L-D1-CAUSAL` dropped to 0.25. No published evidence directly refutes p300 dependence in CIC-DUX4 — that is a *gap*, not support.
3. *Alternative outside the lane:* the deep chemo response (twice) means cell-state and DDR biology (V3-adjacent / `sims/10`) may explain more of the clinical picture than any epigenetic-targeting entry here; flag for the chemosensitivity layer, not a fifth vector.
4. *Flip test:* if D4 (phenocopy) is true, all junction/fusion-directed and CIC-direct p300 entries lose applicability; CDK4/6i and fusion-agnostic entries survive. Hence the driver tags in §6.
5. *Steer audit:* the brief steered me to reconcile tazemetostat dates and to refresh my own file. I tested rather than confirmed: the brief's dates were correct as post-dates but not as submit-dates, and my own June file had six defects. The steer supplied no evidence tier.

---

## 10. Method log (what was run, 2026-12-26)

- **Grounding (OpenMed NER)**, team `v3-protac-aso`, on 45 entities: **ran, exit 0** (85 TSV lines). Limits: multi-line spans merged; "300"/"300w" labelled Organism for p300/iP300w; TT125-802 fragmented ("TT125"/"802" as Organism, 0.516/0.389) in the oncology model; BTX-A51 Organism (0.723) in the oncology model but CHEM (0.802) in the pharma model; BRD9 labelled Cell (0.296); CBP low confidence (0.40–0.43). Grounding is not fact-checking.
- **`research_models.py check --team v3-lead`:** ran, exit 0 (offline, weights cached).
- **`pubmed_fetch.py`:** pools all exit 0, `--require-abstract` — `cic_aso` 5, `cic_all` 276, `cic_p300` 10, `degrader` 496, `p300deg` 499, `ezh2safe` 23, `beti` 128, `cdk46` 201, `ewsfli` 398, `btxa51` 50, `btx2` 6, `cdk8` 3, `carry` 9, `gradalis` 5, `arv` 5, `arv2` 3. Every PMID cited as verified came from these pools or from esummary this session.
- **`rank --rerank`:** ran on `degrader`, `p300deg`, `ezh2safe`, `beti`, `cdk46`, `ewsfli`, `btxa51`, `cic_all` (exit 0). Reading order only.
- **`entail`:** 12 claim/abstract pairs ran. A1 0.9961; A3 0.9941; A4 0.9961; A5 0.9907; A6 0.9868; A7 0.9819; A8 0.9897; A9 0.9951; A10 0.8008 (neutral 0.17); A11 0.999; **A2 (June dCBP-1 claim vs PMID 34642317) neutral 0.6494, resolved by full-text grep (0 mentions)**; A12 negative control neutral 0.9814. No score clears `[VERIFY]`.
- **Registries (live):** ClinicalTrials.gov v2 API (note `lastUpdateSubmitDate` vs `lastUpdatePostDate`); openFDA drugsfda / label / ndc; Federal Register API; Ipsen, HUTCHMED (sec.gov 6-K), Eisai, EMA orphan page via web fetch/search. A first p300 registry sweep was noisy ("p300" matches EEG/P300 studies); the filter was tightened and re-run.
- **Estimators / free choices (ADR-0030):** no new numerical contrast was computed in this file, so no estimator or pseudocount is declared; every number above is quoted from a registry, a primary source, or a cited abstract with its source.

---

## 11. Bibliography

**Verified this session (record returned by `pubmed_fetch.py` or esummary, or full text read):** 34642317 (full text); 38275898 (full text); 40093518; 41299516; 42972022; 28404587; 42599162; 36077617; 37306107; 37875500; 27166877; 31597037; 40665325; 41161568; 41161003; 27274052 (corrected ARV-771); 42228563; 42091886; 42318649; 41970231; 42879021; 41307210 (and 40166278); 42968649; 42447057; 42447071; 42314514; 42911688; 42061730; 29700887. Titles only (esummary): PMC6814818, PMC11729552, PMC12851799.
**`[VERIFY]`, carried from repo artifacts / June and not re-opened this session:** PMID 33035459 (epithelioid sarcoma tazemetostat); PMID 34413129 (SLFN11 persister tolerance; used only in FH-C); OTX015 NCT02296476; 18/318 SPM; Ewing BETi preclinical PMIDs 26623725, 27259270, 29898995, 27006472 (carried from June; present in the `beti` pool by topic but not individually re-read this session).
**Registry / regulatory sources (all accessed 2026-12-26):** ClinicalTrials.gov NCTs as tabled; openFDA NDA211723; Federal Register 2026-12367 (91 FR 37120); Ipsen 2026-03-09; HUTCHMED 6-K 2026-03-09; Eisai 2026-03-19; EMA EU/3/18/2004.

*Clinical / Experimental — not naturally achievable; for awareness only. Research and hypothesis generation, not medical advice; nothing here applies to or evaluates any individual's care. Revisit when: a CIC-DUX4 junction is resolved by long-read sequencing; NCT03568656 or NCT06403436 results are read; the EMA EPAR index and PMDA are checked; or any p300/CBP or BET degrader is registered.*
