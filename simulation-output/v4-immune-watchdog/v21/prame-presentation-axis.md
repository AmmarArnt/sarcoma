# V4 Neoantigen / Vaccine (clinical) Specialist — PRAME: the presentation axis (night 21, 2026-12-31)

**TAG: Clinical / Experimental — for awareness only.** Research simulation / hypothesis generation. **Not medical advice**, not an
access route, not an eligibility statement. `SCOPE.md` is normative and binds every line below.

**Summary:** tests whether PRAME-directed HLA-class-I-restricted constructs have a target on a tumour whose class-I presentation
axis is suppressed (the "collision"). **Deliberately excludes** the PRAME *expression* question (another lane owns it; 8/8 CIC vs 2/10
Ewing, PMID 37477762, is taken as given and not re-derived), any simulation, and any statement about any individual's HLA type,
regimen, eligibility or timing.

**Confidence (whole output): LOW–MEDIUM.** The presentation literature for PRAME is real but is melanoma/leukaemia/NUT-carcinoma and
HLA-A\*02:01-restricted; **no PRAME peptide has been measured on any CIC-rearranged or Ewing *tumour tissue*** in anything I could
reach, and **no study I read measured TAP/B2M/PSMB status next to its mass spectrometry.** The collision is therefore a
well-motivated **open question, not a finding in either direction.**

**Case framing (Era B, `CASE-BASELINE.md`).** Driver unresolved; **D1 0.311 ≈ D4 0.306, tied** — D1 is **not** reported as leading and
"not CIC-DUX4" is **not** claimed (~26% cryptic CIC-DUX4 still holds). **No P0 anchor.** Every entry below carries
`fusion-confirmed only` or `fusion-agnostic`. PRAME itself is fusion-agnostic (no junction needed — the one feasibility advantage over any
junction construct, which cannot even be designed under the cryptic-fusion hypothesis). **The *reason* class I may be suppressed is NOT
fusion-agnostic** (see §2).

---

## 0. Headline answer

1. **The collision is plausible, partly supported by indirect evidence, and not measured.** PRAME-derived peptides are demonstrably
   eluted from HLA-A\*02:01 on tumour cells and are processed by the proteasome (§1). But **the project's IFN-axis deficit is a
   transcript-level array finding in CIC::DUX4 tumours**, and **no published measurement of PRAME peptide–HLA (pHLA) density exists for
   a CIC-rearranged or Ewing tumour** in what I searched. **Whether the branch "cannot present" PRAME is UNEXAMINED, not established.**
2. **The decisive variable is quantitative, not binary:** *pHLA density per cell vs the sensitivity of the construct.* One company-programme
   in-vitro paper reports killing with **as few as 10 epitopes/cell** (PMID 39659431) — so "low class I" does not by itself mean "no
   target." Conversely, natural-affinity PRAME-specific T cells **failed to recognise native antigen on Ewing cells** (PMID 24973179).
3. **Every verified PRAME-directed construct is HLA-allele-restricted** (HLA-A\*02:01 where the registry states an allele). That is a
   **second gate before the collision**, and it is **independent of tumour biology**.
4. **PRAME is an intracellular antigen reachable ONLY through HLA class I. It is NOT a replacement for a surface antigen — specifically
   not for the demoted surface target `CD276` (B7-H3).** A surface antigen fails by expression/specificity; PRAME fails by
   presentation. They do not substitute, and PRAME **adds a failure mode** (HLA genotype + class-I function) that a surface CAR/ADC does
   not have.
5. **The collision is driver-dependent in its *reversibility*, not in its existence** (§2).

---

## 1. Is PRAME presentation TAP- and immunoproteasome-dependent — established or assumed?

All abstracts re-read live from NCBI today via `scripts/pubmed_fetch.py`; where I also read open-access full text (PMC) it is stated.

| # | Claim | Tier | Directness | Conf. | Source (verified 2026-12-31) |
|---|---|---|---|---|---|
| C1 | **PRAME-derived HLA class I ligands are physically detected by mass spectrometry** — NUT carcinoma: HLA-A\*02:01/SLLQHLIGL (PRAME425) in **4/4** HLA-A\*02+ PRAME+ patient samples by targeted MS; 9 PRAME ligands vs 5 for all other cancer-testis antigens combined | Preclinical-Cell (cell lines/PDX) + human tissue (no tier slot — `Mechanistic` by project convention) | **P3** (fusion-driven, p300-dependent solid tumour, not round-cell sarcoma) | 0.85 that presentation is real *in those tumours* | PMID **41644270** (*J Immunother Cancer* 2026; preprint PMID 40161761). Full text PMC12887479 keyword-searched |
| C1b | HLA-A\*02:01 immunopeptidome of OS and EWS cell lines yielded PRAME peptides **SLLQHLIGL and ALLPSLSHC**; SLLQHLIGL specifically attributed to **U2OS (osteosarcoma)**; Ewing line TC32 (PRAME-negative parent, ectopic PRAME) was killed by a PRAME TCR | Preclinical-Cell / Preclinical-Animal (TC32 metastatic NSG model) | **P2** (OS); P1 only for the *ectopic-PRAME* TC32 result | 0.8 | PMID **34818552** (*Cell Rep* 2021); PMC8642810 keyword-searched, **not read end-to-end** — which cell line yielded ALLPSLSHC is not stated in text I read |
| C1c | HLA-I IP-MS in chondrosarcoma models detected PRAME-derived pHLA | Preclinical-Cell | P2 | 0.6 (abstract only) | PMID **42438600** |
| C1d | "Immunopeptidomic analysis of primary tumors detected HLA class I-restricted PRAME peptides" | Mechanistic | P3 | 0.55 (abstract-level statement, tumour types not given in abstract) | PMID **39659431** |
| C2 | **Proteasome dependence is demonstrated per epitope, in vitro**: four HLA-A\*02:01 epitopes (incl. **SLLQHLIGL = PRA425**) were efficiently proteasome-generated (only 4 of 19 high-affinity binders were) | Preclinical-Cell | P3 (melanoma, RCC, lung, breast lines) | 0.8 | PMID **11136822** (*J Exp Med* 2001). In-vitro digestion; does **not** say constitutive vs immuno-proteasome |
| C2b | **Immunoproteasome modulates PRAME presentation, epitope-specifically**: ALYVDSLFFL (PRA300) pHLA rose after IFN-γ via **β5i (*PSMB8*)**; the immunoproteasome reduced internal destructive cleavage within the epitope | Preclinical-Cell | P3 (leukaemia lines) | 0.8 | PMID **28628042** (*J Clin Invest* 2017). ⚠ **β5i (*PSMB8*), not β1i (*PSMB9*)** — the project's measured gene is *PSMB9*; do not equate them |
| C3 | **Immunoproteasome dependence of SLLQHLIGL (the epitope used by brenetafusp and the anzutresgene-class TCR — PMIDs 41644270, 39659431)** | — | — | — | **NOT FOUND** in PubMed queries `(SLLQHLIGL OR "PRAME425" …) AND (HLA OR TCR OR peptide)` (7 hits) and `PRAME AND (proteasom* OR immunoproteasome OR TAP…) AND (epitope OR CTL)` (8 hits); **bioRxiv/conference abstracts, Immatics/Immunocore filings, UniProt/IEDB epitope records NOT searched** |
| C4 | **TAP dependence of any PRAME-derived peptide** | Mechanistic | P4 | 0.9 for the *general* pathway; **no PRAME-specific datum** | `[no direct citation; mechanism inferred from the canonical cytosolic-peptide → TAP → ER → HLA class I pathway]`. **Not found** in query `("TAP-deficient" OR "TAP-independent" OR TAP1 OR TAP2 OR tapasin) AND (cancer-testis OR MAGE OR NY-ESO-1 OR PRAME) AND (epitope OR peptide OR T cell)`. ⚠ The NUT paper's "TAP-deficient T2 cells" are used only for **exogenous peptide pulsing** — they say nothing about PRAME's TAP dependence |
| C5 | **Was TAP1/TAP2/B2M/PSMB8/PSMB9 status measured alongside the mass spectrometry?** | — | — | — | **No, in the three papers whose full text I keyword-searched**: NUT (PMC12887479: 0 hits for TAP1/TAP2/B2M/PSMB/immunoproteasome/interferon), ImmTAC (PMC11631188: 0 hits for TAP/B2M/PSMB), Brohl 2021 (PMC8642810: 0 hits for TAP1/TAP2/B2M/PSMB/proteasome). Chondrosarcoma 42438600: **abstract only — unknown** |

**Establishment verdict (sub-question 1):** *Proteasomal processing of specific PRAME epitopes — established in vitro. Immunoproteasome
modulation — established for one epitope (ALY/PRA300, β5i). TAP dependence — **assumed from canonical biology, never tested for
PRAME.** Immunoproteasome dependence of the clinically used SLLQHLIGL epitope — not found. Antigen-processing-machinery status alongside
any PRAME immunopeptidome — not measured in any paper I read.* **The chain "proteasome → TAP → HLA-I" in the project's U-6 row is
therefore half-established and half-assumed.**

**Premise note (not a challenge to the question):** PRAME is described as nuclear on IHC (e.g. PMID 43085663, angiosarcoma) but is
reported to be **partially nuclear, cytoplasmic and Golgi-targeted, and IFN-γ/PAMP-inducible in leukaemia lines** (PMID 23460923,
`Preclinical-Cell`, P4). Subcellular compartment is not what gates proteasomal access; **do not build on "nuclear".** The IFN-γ
inducibility is worth a second look: it suggests PRAME *transcription* can itself be IFN-responsive in some systems, so a STAT1-blocked
branch (§2) making PRAME high regardless is **not** the default expectation — **UNEXAMINED**, expression lane's question.

---

## 2. Presentation-axis evidence in this entity and its neighbours (the collision, tested)

| # | Claim | Tier | Directness | Conf. | Source | Driver tag |
|---|---|---|---|---|---|---|
| C6 | **CIC::DUX4 / P300/CBP suppress MHC-I** in a doxycycline-inducible mouse model and a derived line; genetic CIC::DUX4 inactivation or P300/CBP inhibition **restores MHCI** and converts a "cold" to a "hot" microenvironment | Preclinical-Animal (mouse) | **P0 for D1 only; discounted to ~D1+D2 ≈ 0.42 under Era B** | 0.7 (mouse, one lab, abstract only) | PMID **41299516** (*Mol Cancer* 2025) | `fusion-confirmed only` |
| C7 | **DUX4 C-terminal domain binds STAT1 and broadly blocks IFN-γ induction of ISGs**; the CIC-DUX4 fusion carrying that domain did so in a sarcoma cell line | Preclinical-Cell | P0 for D1 (CIC::**DUX4** only; D2 non-DUX4 partners lack the DUX4 CTD) | 0.75 (abstract only) | PMID **37092726** (*eLife* 2023) | `fusion-confirmed only` (DUX4 partner) |
| C8 | **Ewing sarcoma: complete/partial absence of HLA class I in 79% of tumours (n = 67, IF); lung metastases consistently lacked class I**; yet **IFN-γ induced TAP-1/-2, tapasin, LMP-2/-7 and β2m/HLA class I in cell lines (n = 6)** → loss is largely *regulatory/reversible* | Preclinical-Cell + human tissue (`Mechanistic`) | **P1** | 0.7 (2009, abstract only) | PMID **19274709** | `fusion-agnostic` (family-level) |
| C9 | **PRAME-specific CTLs generated by optimized in-vitro priming failed to interact with native antigen processed by Ewing cells, or EwS cells expressing the antigen** | Preclinical-Cell | **P1** | 0.5 as *presentation* evidence — the abstract cannot separate low pHLA from low T-cell avidity | PMID **24973179** (2014, abstract only) | `fusion-agnostic` |
| C10 | Across 576 advanced paediatric solid tumours: class-I loss "commonly associated with transcriptional downregulation of HLA-B and TAP genes"; class-I LOH 5.9–7.7% overall, **~15–25% in osteosarcoma**; **Ewing class-II (DRB1-DQA1-DQB1) LOH ~23–28%** — ⚠ class II, not class I | Mechanistic (human tissue/PDX) | P1–P2 | 0.7 | PMID **38318504** | `fusion-agnostic` |
| C11 | **In TCGA/CCLE sarcomas, PRAME expression correlates *negatively* with antigen-presentation genes**; synovial sarcoma shows class-I deficiency | Mechanistic (database analysis) | **P2** | 0.5 (abstract only; correlational) | PMID **28630682** | `fusion-agnostic` |
| C12 | A Ewing-like ectopic-PRAME line (TC32) *can* process and present SLLQHLIGL when class I is high (HLA-A2-high selected) | Preclinical-Animal | P1 | 0.8 | PMID **34818552**, PMC8642810 | `fusion-agnostic` |
| C13 | **Quantitative sufficiency:** PRAME-TCR×CD3 bispecific killing with **as few as 10 epitopes/cell**; T-cell activation tracks pHLA abundance | Preclinical-Cell | P3 | 0.6 (single system, abstract) | PMID **39659431** | `fusion-agnostic` |
| C14 | Project-internal: CIC-DUX4 primary tumours show low HLA heavy chains, *TAP1*, *PSMB9* (7/14 at/below array background), *STAT1*, *IRF1*, *CD274*; one IFN-axis deficit, array/transcript, 14 tumours | `Mechanistic` | P0 for D1 only | per `v4-night18-summary.md` (**not re-derived tonight**; *B2M* is taken from the tasking and I did **not** re-read it in the artifact) | `simulation-output/v4-immune-watchdog/v4-night18-summary.md` | `fusion-confirmed only` |

**Reading C6–C14 together (Mechanistic inference, not evidence):**

* **The collision does not need CIC::DUX4 to exist.** Under **D1** the IFN-axis is blocked at STAT1 by the DUX4 CTD (C7) *and* class I is
  p300/CBP-suppressed (C6) — and **the IFNγ-reversal route that works in Ewing lines (C8) is predicted not to work**, while p300/CBP
  inhibition is the documented reversal in the mouse model. Under **D4 / Ewing-like** class-I loss is documented by a different,
  *regulatory* mechanism (C8, C10), reversible by IFN-γ in lines, and lung metastases are the worst-affected compartment. **Both branches
  of the tie therefore carry a class-I problem; they differ in *why* and in *what reverses it*.** (D2/D3/D5: no data — UNEXAMINED.)
* **Why the collision is not simply decisive:** (i) it is built on transcripts, not protein or pHLA; (ii) the mouse and DUX4–STAT1
  evidence is D1-contingent; (iii) C12/C13 show engineered constructs can work at modest density; (iv) C9 (failure) used natural-affinity
  CTLs, which is not the construct class in the trials in §3.
* **Why it is not simply dismissible:** C9 + C8 + C11 are three independent hints, in P1/P2 material, that PRAME-positive sarcomas tend
  to be poor presenters. **PRAME-high ∧ class-I-low is a documented *pattern*, not an invented one** (C11).

---

## 3. Sub-question 2 — the PRAME-directed constructs that exist: HLA restriction, status, sarcoma eligibility

**Source: `clinicaltrials.gov/api/v2/studies/{NCT}`; access date 2026-12-31 (UTC); status strings quoted exactly.** ⚠ **Every row is a
REGISTRY FACT and is perishable. None is an access route. Eligibility is determined by those trials' investigators and by no one else
(`SCOPE.md`). No investigator, site or contact in any record was contacted or is reproduced here.**

| NCT | Construct (registry wording) | `overallStatus` | Phase | HLA requirement **as written in the record** | Sarcoma histology an eligible condition? | Lymphodepletion in record text |
|---|---|---|---|---|---|---|
| **NCT03686124** | ACTengine IMA203/IMA203CD8 ± nivolumab (autologous PRAME TCR-T; Immatics US) | `RECRUITING` (record updated 2026-05-13) | 1/2 | **HLA-A\*02:01 positive**; tumour PRAME by "IMADetect RT-qPCR" | **Not listed** (conditions generic; keywords name melanoma, ovarian, uterine incl. carcinosarcoma). ⚠ The phase-1 paper (PMID 40205198) reports treating "melanoma **and sarcoma**" — so sarcoma patients were treated; the registry does not list the histology | **Cyclophosphamide + fludarabine** (detailed description) |
| **NCT04262466** | Brenetafusp (IMC-F106C) ± checkpoint/chemo/other (PRAME ImmTAC; Immunocore) | `ACTIVE_NOT_RECRUITING` (2026-03-06) | 1/2 | **HLA-A\*02:01 positive; PRAME-positive tumour** | Condition "Select Advanced Solid Tumors" — **no sarcoma named** in the record | none in record text |
| **NCT05958121** | IMA402 TCER, "bispecific … Targeting PRAME" (title) | `RECRUITING` (2026-11-24) | 1/2 | "Confirmed HLA status" — **allele NOT stated in the record**; I do **not** assert one | Generic "Solid Tumor, Adult"; "specific … indication as per cohort" — cohorts not enumerated in text I read | none in record text |
| **NCT07686367** | Brenetafusp in rare cancers (NCI) | `NOT_YET_RECRUITING` (2026-11-19) | 2 | **HLA-A\*02:01 positive** | **Yes — metastatic/unresectable synovial sarcoma and myxoid/round-cell liposarcoma only (fusion-confirmed by FISH/IHC/NGS)**. CIC-rearranged / Ewing / fusion-negative round-cell: **not eligible conditions** | none in record text |
| **NCT07156136** | IMC-P115C in advanced PRAME-positive cancers (Immunocore) | `RECRUITING` (2026-02-25) | 1 | **HLA-A\*02:01-positive; PRAME-positive** | "Metastatic or unresectable solid tumors"; no sarcoma named | none in record text |
| **NCT07172958** (SABRE) | B7-H3 CAR T **plus** PRAME-specific (DNR-TβRII) T cells (Children's National) | `RECRUITING` (2026-08-13) | 1 | **No HLA allele criterion found in the criteria text I searched** (autologous TAA-specific T cells, not an engineered allele-restricted TCR — [VERIFY] by reading the full protocol) | **Yes — relapsed/refractory rhabdomyosarcoma, Ewing sarcoma, neuroblastoma, Wilms tumour**; registry ages **1–23 years** (`stdAges` CHILD, ADULT) | **Fludarabine + cyclophosphamide** |
| NCT07266298 | NW-101C PRAME TCR-T (Neowise) | `RECRUITING` (2026-12-28) | 1 | HLA-A\*02:01 positive; PRAME by central lab | Platinum-resistant ovarian only in the criteria I read | Cyclophosphamide + fludarabine |
| NCT05812027 | **Screening only**: TAA, HLA **and HLA loss-of-heterozygosity** sample collection (TScan) | `ACTIVE_NOT_RECRUITING` (2026-12-18) | n/a | collects HLA genotype + LOH | **"Sarcoma" and "NUT Carcinoma" listed** — a screening study, not a treatment | n/a |
| NCT06743126 / NCT06112314 | IMA203 vs investigator's choice / brenetafusp vs nivolumab regimens, **melanoma phase 3** | `RECRUITING` | 3 | HLA-A\*02:01 (NCT06743126: "or one of its P-group alleles") | No (melanoma) | — |
| NCT03503968 | MDG1011 (PRAME-VLD TCR-T, myeloid) | `TERMINATED` (2023-02-15) | 1/2 | HLA-A\*02:01 (per PMID 41008812) | No | — |

**Epitope facts (verified in sources, not assumed):** the brenetafusp-class ImmTAC and the IMA203-class TCR-T are described as targeting
**SLLQHLIGL (PRAME425) on HLA-A\*02:01** (PMIDs 41644270 abstract, 39659431; 40205198 states HLA-A\*02+). The INN↔code-name mapping
"IMA203 = anzutresgene autoleucel" is **not verified in this session** — treat as `[VERIFY]`. **BNT211 is not a PRAME construct** (it is not
in my verified set; I do not use it).

**Clinical-Trial tier, outcomes (P3, mostly melanoma):** IMA203 phase 1, 40 treated, cORR 28.9% (11/38) across indications, median
DoR 4.4 months; "deep responses were enriched at higher PRAME expression" — **expression, not presentation** (PMID 40205198).
Brenetafusp phase 1, 126 HLA-A\*02:01 patients, 11% PR among 99 evaluable at ≥20 µg (PMID 43167395). **Neither abstract reports class-I /
B2M / TAP status against response**; whether any sarcoma patient responded is **not in either abstract**.

**What the registry says about *this* entity:** **no PRAME-directed registry record I found lists CIC-rearranged sarcoma.** One
(NCT07172958) lists Ewing sarcoma (age-limited); one (NCT07686367) lists two *other* fusion sarcomas — the latter is, incidentally, **the
first registered test of "PRAME-high, class-I-deficient sarcoma" in a P2 setting** (synovial sarcoma has documented class-I deficiency,
C11), so its results are the nearest available read on the collision. Search used: `query.term=PRAME` (54 studies, all read by
title/condition) and `PRAME AND sarcoma` (7). **Not searched:** EU CTIS, ISRCTN, ChiCTR, Japanese registries.

---

## 4. Sub-question 3 — antigen-loss / presentation-machinery escape in PRAME-directed therapy

* **No PRAME-specific case found.** Not found in PubMed query `(PRAME) AND (TCR OR bispecific OR brenetafusp OR IMA203 OR "T cell therapy")
  AND (resistance OR relapse OR "HLA loss" OR "B2M" OR "antigen loss" OR "immune escape" OR "loss of expression")` (21 hits, none
  reporting PRAME-construct escape) or in `…("TCR-T" OR "ImmTAC") AND (resistance OR escape) AND (B2M OR "HLA loss" OR LOH …)` (60 hits, titles
  screened). **Conference abstracts, FDA/EMA reviews and sponsor disclosures NOT searched** — "none found" is not "none exists".
* **Neighbouring documented escapes (all `P4`/`P3` by analogy; none is PRAME):**

| Precedent | What was lost | Tier | Source |
|---|---|---|---|
| **WT1-TCR-T, AML relapse** despite persisting T cells and continued WT1 + HLA-A2 | **Immunoproteasome subunit β1i (*PSMB9*)** — required for presentation of that epitope; standard proteasome retained. **The same gene the V4 lane measures as low.** An alternative WT1 epitope generated by immunoproteasome-*deficient* cells (incl. solid-tumour lines) bypassed it | Clinical-Trial (patient-level mechanism; n = 2 analysed) | PMID **35138909** (*Sci Transl Med* 2022) |
| **Tebentafusp (gp100 ImmTAC) resistance**, uveal melanoma, after 30 months | **Genomic loss of the HLA haplotype carrying HLA-A\*02:01** | `Mechanistic` (n = 1 case report; no tier slot) | PMID **42165161** |
| **TCR-T for Merkel cell carcinoma** (NCT03747484 per abstract; 7 patients) | **HLA class I silencing** limited activity; HLA-enhancing interventions (radiation / IFN-γ-1b) were used; regression coincided with HLA restoration in one patient | Clinical-Trial | PMID **42715345** |
| WT1 literature note: "solid tumour cells frequently lack immunoproteasomes" | — | Mechanistic (statement in an abstract, uncited there) | PMID 41534901 |

**Inference (Mechanistic, P4):** the three escape routes this project's axis predicts — **β1i/immunoproteasome loss, HLA loss/LOH, class-I
silencing** — each has a *documented clinical precedent in a sibling HLA-restricted programme*. **That makes the axis a real, known
failure surface; it does not show it operates for PRAME.** `B2M` loss and *TAP* downregulation as PRAME-therapy escape: **not found.**

---

## 5. Sub-question 4 — the decisive framing question

**If a tumour has high PRAME protein and a suppressed class-I presentation axis, does a PRAME-directed HLA-restricted construct have a target at all?**

| Layer | Statement | Tier | Conf. |
|---|---|---|---|
| **Established (logic of the construct)** | An HLA-restricted TCR/TCR-bispecific recognises **peptide–HLA, not PRAME protein.** With zero cognate pHLA there is zero target, regardless of PRAME level. Each verified construct also needs the patient to carry the **specific allele** (HLA-A\*02:01 where stated) — a genotype gate that **no tumour measurement can satisfy** | Established (definitional) | 0.95 |
| **Established (precedent)** | Loss of HLA, of a required proteasome subunit, or class-I silencing has each been documented as *the* escape from a sibling HLA-restricted programme (§4) | Clinical-Trial / Mechanistic | 0.8 |
| **Mechanistic inference** | Target presence is a **threshold**: pHLA density vs construct sensitivity (C13: ~10/cell sufficient in vitro for one ImmTAC; C9: natural-affinity CTLs failed on Ewing cells). A *partial* IFN-axis deficit (low *PSMB9*/*TAP1*, adequate constitutive class I) may leave constitutive-proteasome epitopes intact; a *heavy-chain/B2M* deficit would not | Mechanistic | 0.5 |
| **Mechanistic inference** | For D1 the reversal route is **different** from Ewing's: STAT1 block (C7) argues against IFN-γ priming; p300/CBP inhibition (C6, mouse) is the documented reversal, **and it may also lower PRAME if PRAME is p300-driven as in NUT carcinoma (PMID 41644270: BRD4::NUTM1 knock-out reduced PRAME)** → net pHLA could move non-monotonically (FH-N21.1) | Mechanistic | 0.3 |
| **UNEXAMINED** | PRAME pHLA density on any CIC-rearranged or Ewing tumour; protein-level class I / B2M / TAP1 / β1i / β5i by IHC in CIC-rearranged tumours; whether SLLQHLIGL needs the immunoproteasome; HLA genotype / LOH in this entity; any PRAME-construct response in any round-cell sarcoma | — | — |

**Not a replacement for `CD276`.** `CD276` (B7-H3) is a **surface** antigen reachable by CAR/ADC with **no HLA restriction, no
antigen-processing dependence and no genotype gate.** Its demotion (expression/specificity) is a *different* failure from PRAME's
(presentation) and **PRAME does not fill the slot it vacated**: it substitutes an HLA-genotype gate, a class-I-function gate and a
conditioning requirement for a surface-expression question. (SABRE, NCT07172958, registers the two *together* — a registry fact, no
more.) *Mechanistic note, not advice:* the same low class I that starves a PRAME TCR of target **raises missing-self visibility to NK cells**
(owned by the NK specialist lane) — the two directions are the project's standing V4 trade-off, not a free lunch.

---

## 6. Phenotype lens — **BLUNT / PROTECT / UNTOUCHED / UNEXAMINED** (mandatory, every lead)

The phenotype under study is the **chemo-responsive** one: >95% necrosis to first-line VDC/IE and complete radiographic response of
relapsed lung nodules to four cycles of ifosfamide. That response is both the thing studied and the thing not to break.

| Lead | Call | Reason (mechanism / registry level; no individual regimen is assessed) |
|---|---|---|
| **PRAME TCR-T** (IMA203-class; NCT03686124, NCT07266298, NCT07172958) | **UNEXAMINED** | **Registry text states cyclophosphamide + fludarabine lymphodepletion.** Cyclophosphamide and ifosfamide are both **CYP-activated oxazaphosphorine prodrugs** and cyclophosphamide is a VDC component — `[no direct citation; mechanism inferred from the shared oxazaphosphorine prodrug-activation pathway, canonical pharmacology not re-retrieved this session]`. Whether conditioning **blunts**, **protects**, or is irrelevant to the alkylator-sensitive state (SLFN11-competent, apoptosis-primed, `CASE-BASELINE.md` §4) **has never been examined in this project.** *Report as `UNEXAMINED`, not `UNTOUCHED`.* |
| **TCR-bispecifics** (brenetafusp, IMA402, IMC-P115C) | **UNEXAMINED** | No lymphodepletion appears in the record text I read — that is **a registry-text observation, not a finding of safety**; cytokine-release management (steroids, IL-6 blockade) touches the CYP3A4/CYP2B6 axis flagged unexamined for the PD-L1 row (`L-V4-PDL1-BRANCH-LOW-TISSUE`). Not examined tonight. |
| **Presentation-restoring partners** (IFN-γ, p300/CBP, EZH2 and HDAC inhibition) | **UNEXAMINED here** | Owned by V3/V4 bridge rows; not re-scored tonight. |
| **Any PRAME-directed approach vs the lung-nodule compartment** | **UNEXAMINED** | Ewing lung metastases "consistently lacked HLA class I" (PMID 19274709); the index relapse resolved on ifosfamide — the two facts are not reconciled and no PRAME datum bears on either. |

**No lead tonight is called `UNTOUCHED` or `PROTECT`.** Honest reading: the conditioning axis is a real, open phenotype-lens question for
every cell-therapy route.

---

## 7. Forward Hypotheses (Theoretical/Mechanistic — NOT evidence)

**[Forward Hypothesis] FH-N21.1 — PRAME and class-I suppression may share an upstream p300/CBP dependence in CIC::DUX4, making net pHLA non-monotonic under p300/CBP inhibition.** `Mechanistic`; **`fusion-confirmed only` (D1)**; Directness P3 for the NUT parallel, P0-for-D1 for the class-I half.
*Basis:* NUT carcinoma: BRD4::NUTM1 recruits p300, and fusion knock-out lowers PRAME (PMID 41644270); CIC::DUX4: P300/CBP inhibition restores MHCI (PMID 41299516). If PRAME is also p300-driven in CIC::DUX4, p300/CBP inhibition would raise class I **and** lower the antigen.
*Test:* human CIC::DUX4 lines (three exist in DepMap; ADR-0029/0033 — list individually) ± p300/CBP inhibitor, measuring PRAME protein and **SLLQHLIGL/HLA-A\*02:01 by targeted MS** (the NUT-paper method) with an HLA-A\*02:01 transgene where needed.
*Falsifier:* PRAME protein unchanged **and** pHLA rises monotonically — hypothesis dead and the p300/CBP partner is clean for PRAME. Thresholds and estimator to be declared in-script *before* the run (ADR-0030). *Not tested because:* no CIC-DUX4 PRAME regulation dataset was found (PubMed `(CIC-DUX4) AND (PRAME …)` returned only the two IHC reports).

**[Forward Hypothesis] FH-N21.2 — The collision is epitope-specific: PRAME epitopes that do not need the immunoproteasome survive a low-*PSMB9*/*PSMB8* background; the clinically used SLLQHLIGL may or may not be one.** `Theoretical`; `fusion-agnostic`; P3-by-analogy (PMID 35138909 WT1; PMID 28628042 PRAME-ALY, β5i-enhanced).
*Basis:* β1i dependence was epitope-specific for WT1 and its loss was the clinical escape; ALY is immunoproteasome-enhanced; SLLQHLIGL's dependence is **not found** (C3).
*Test:* isogenic HLA-A\*02:01+ round-cell lines with *PSMB8*/*PSMB9* knock-out/knock-in ± IFN-γ → targeted MS for SLLQHLIGL vs ALYVDSLFFL vs VLDGLDVLL.
*Falsifier (cuts both ways):* if SLLQHLIGL pHLA is **unchanged** by immunoproteasome loss, the project's measured *PSMB9* deficit is **irrelevant to the clinical constructs** and part of the collision dissolves; if it **falls**, the collision is real at the epitope the trials use. *Not tested because:* nothing retrieved examines this.

**[Forward Hypothesis] FH-N21.3 — An IFN-γ challenge is a driver-discriminating functional assay: DUX4-CTD-bearing tumour cells should fail to induce class I/ISGs where Ewing-type cells succeed.** `Mechanistic`; **driver-discriminating (D1 vs D2–D5)**; P1/P0-for-D1.
*Basis:* PMID 37092726 (CIC-DUX4 CTD blocks ISG induction) vs PMID 19274709 (IFN-γ restores TAP/LMP/β2m/class I in Ewing lines). D2 (non-DUX4 partners) should behave like neither by default — itself a prediction.
*Test:* published CIC::DUX4 lines vs Ewing lines ± IFN-γ, readouts *HLA-A/B/C*, *B2M*, *TAP1*, *PSMB8/9*, *STAT1* phospho-Y701, surface class I by flow.
*Falsifier:* CIC::DUX4 and Ewing lines induce class I and ISGs **equally** → the DUX4–STAT1 block is not operative at the protein level in this entity and **FH-N21.3 gives no driver signal.** *Registry-side:* NCT05812027 collects HLA/LOH in sarcoma but not a functional IFN-γ response — a **design gap, not a recommendation**.

---

## 8. UNEXAMINED is not UNSUPPORTED

| Disproved today (we looked and it failed) | Nobody looked (UNEXAMINED) | Looked for, **not found** (ADR-0026 form) |
|---|---|---|
| **Nothing was disproved.** (One premise was *qualified*: "nuclear" does not gate processing, §1.) | PRAME pHLA density in CIC-rearranged/Ewing tissue · protein-level class I/B2M/TAP1/β1i/β5i in CIC-rearranged tumours · conditioning × alkylator phenotype · IFN-γ response of CIC::DUX4 lines · D2/D3/D5 class-I state · whether any registered PRAME construct has treated a CIC-rearranged tumour | SLLQHLIGL immunoproteasome dependence — not found in PubMed queries X, Y; epitope databases not searched · PRAME-construct escape cases — not found in PubMed queries X, Y; conference/regulatory sources not searched · TAP dependence of any PRAME peptide — not found in PubMed query X; IEDB not searched · APM status alongside PRAME MS — 0 hits in three full texts; chondrosarcoma full text not read |

---

## 9. What I could not establish (+ one-pass red-team)

* **Abstract-only claims:** C1c, C1d, C6–C11, C13 and every escape precedent rest on abstracts (`[VERIFY]` against full text).
  Full text (PMC) was **keyword-searched, not read end-to-end,** for 34818552, 41644270, 39659431.
* **The collision's substrate is a transcript array in 14 tumours** (project artifact, not re-derived); `B2M` was taken from the tasking.
* **HLA genotype, LOH and class-I protein of the index phenotype are not in the baseline** and are not requested here.
* **Sponsor/conference data** (Immatics, Immunocore) and EU/other registries were not searched; **mapping IMA203 ↔ anzutresgene autoleucel unverified.**
* **No PRAME-construct outcome in any round-cell sarcoma was found.** IMA203's sarcoma patients (PMID 40205198) are not broken out in the abstract.

**Red-team (one pass).**
1. *Load-bearing assumption:* that low IFN-axis **transcripts** mean low surface **pHLA**. If class-I protein is adequate, the collision dissolves.
2. *Disconfirmation searched for:* C13 (10 epitopes/cell), C12 (TC32 kills when presenting), and the IFN-γ reversibility in Ewing (C8) — all weaken it; C9, C8-lung, C11 strengthen it. Not resolved.
3. *Alternative outside the lane:* MHC-independent surface routes (the demoted `CD276` row, GD2-synthesis, `STEAP1`) and **NK missing-self** — flagged for the NK lane/orchestrator, not forced into this entry.
4. *Flip test:* if class-I protein is adequate, the conclusion **does not survive** → the collision is **assumption-contingent** (proteome-level class I) and **D1-contingent in its reversibility.**
5. *Steer audit:* the tasking asserted the branch is "worst at presenting" PRAME; I **tested, not confirmed**: direction supported by indirect P1/P2 evidence, **magnitude and relevance unmeasured**. The "nuclear" framing was likewise tested and qualified (PMID 23460923).

---

## 10. Proposed register content (for the lead; I edited none of the protected files)

* `L-MRNA-PRAME-CIC` is **not** advanced by this output; the collision is **`EXPLORING`, 1 night, not independent of `L-V4-IFN-INPUT`.**
* New candidate rows for the lead's discretion: **`L-V4-PRAME-SLL-IMMUNOPROTEASOME`** (C3 unknown; FH-N21.2), **`L-V4-PRAME-P300-NONMONOTONIC`** (FH-N21.1, D1-contingent), **`L-V4-IFNG-DRIVER-ASSAY`** (FH-N21.3).
* Calibrated confidences: expression-contrast real **high** (given); PRAME peptides are presentable on HLA-A\*02:01 in *some* tumours **0.85**; the CIC branch presents PRAME at constructible density **0.25 — unmeasured**; a PRAME-directed construct yields tumour control in this entity **≤0.10 (unchanged from `L-MRNA-PRAME-CIC`)**; the collision is real at the protein level **0.45**.

## 11. Entity grounding

`scripts/openmed_ner.py --team v4-neoantigen` — result recorded below.

**RAN (exit 0, all weights cached, `--threshold 0.5`, text = the entity list above in spelled-out form; raw output `/tmp/prame21/ner.out`, not committed).**
Grounding is **not** fact-checking and **not** tiering. Models: `pharma_detection_superclinical`, `protein_detection_pubmed`, `oncology_detection_superclinical`.

| Grounded (confidence) | Entity |
|---|---|
| ≥0.9 | cyclophosphamide, fludarabine, ifosfamide, vincristine, doxorubicin, etoposide, nivolumab, brenetafusp (0.966, oncology model), IMA203 (0.942), transporter associated with antigen processing 1, beta-2 microglobulin, signal transducer and activator of transcription 1, proteasome subunit beta 8 / beta 9 (0.939 / 0.940, oncology model), interferon gamma, p300 / CBP, HLA-A, HLA class I, Ewing sarcoma, synovial sarcoma, myxoid liposarcoma, NUT carcinoma, CIC |
| 0.7–0.9 | osteosarcoma (0.863), melanoma (0.848), TCR-T (0.703–0.937), CD276 (0.850, protein model), SLLQHLIGL (0.713, mis-typed `Simple_chemical`), "DUX4 sarcoma" (0.684) |
| **Coverage gaps (do not read as absence)** | **PRAME was NOT grounded as a gene**: the spelled-out form "Preferentially expressed antigen in melanoma" was split — only "in melanoma" fired as `protein` (0.529). **"B7-H3" was tokenised as "B7" + "H3"** (and "H3 (CD276) CAR T cells" as `Cell`). `CIC::DUX4` grounded only as `Cancer: CIC` + "DUX4 sarcoma". The peptide SLLQHLIGL and the allele HLA-A\*02:01 are not typed correctly. Bare symbols (*PSMB9*, *TAP1*) were not tested (spelled-out forms used, as documented). |

## 12. Bibliography (every PMID read live from NCBI 2026-12-31; every NCT read from `clinicaltrials.gov/api/v2` 2026-12-31)

PMIDs: 11136822 · 19274709 · 23460923 · 24973179 · 28628042 · 28630682 · 34818552 (PMC8642810) · 35138909 · 37092726 · 37477762 · 38318504 · 39659431 (PMC11631188) · 40161761 · 40205198 · 40599504 · 41008812 · 41299516 · 41534901 · 41644270 (PMC12887479) · 42165161 · 42438600 · 42715345 · 43085663 · 43167395.
NCTs: 03686124 · 04262466 · 05958121 · 06112314 · 06743126 · 03503968 · 07686367 · 07156136 · 07172958 · 07266298 · 05812027 · 06660420 (read, not tabulated: PRAME-TCR NK, melanoma, MDACC).
*Research simulation only — not medical advice, not an access route, not an eligibility statement. Revisit when: a PRAME pHLA measurement exists for any CIC-rearranged/Ewing tissue, or the NCT07686367 synovial-sarcoma readout appears.*
