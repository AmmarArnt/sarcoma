# V3 Hot Patching — Differentiation Therapy Specialist (Run 6 refresh, 2026-12-26)

**Summary:** Literature-and-evidence refresh of the 2026-06-14 file (`v3/differentiation-therapy.md`) for the **index
phenotype** in `CASE-BASELINE.md` (chemo-responsive, Ewing-like small round-cell sarcoma, **no confirmed fusion**,
driver unresolved: **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306**, 90% CIs overlapping). Covers: retinoid
pathway (ATRA/APL existence proof; sarcoma retinoid data; fenretinide), dietary vitamin A / β-carotene (ATBC/CARET
harm), vitamin D3 / VDR (deficiency-correction vs high-dose evidence kept apart), dietary butyrate (colonic vs
systemic gap, quantified), and differentiation + epigenetic combinations. **Deliberately excluded:** the HDACi/EZH2i/
DNMTi/BETi clinical landscape (Epigenetic specialist, `v6/epigenetic-reprogramming.md` — HDAC entries are expected to
be merged at reconciliation), ASO/PROTAC, synthetic lethality, and the **MHC-I Upregulation Candidates** section
(Epigenetic specialist's deliverable; one cross-reference below). **No P0 anchor exists for this phenotype**
(`CASE-BASELINE.md` §5a); every Directness rung below is P1–P4.

**Confidence: low overall, medium on the negative statements.** Confident about *what the literature does and does not
contain* (no retinoid, vitamin D or butyrate study in CIC-DUX4 or in a fusion-unresolved Ewing-like tumour was found;
two randomized high-dose vitamin D trials are null; β-carotene harm is replicated). Low confidence that any
differentiation mechanism transfers to this phenotype's relapse-seeding compartment, which has **never been measured**
and which every cell-panel number in this repository is **systematically biased away from** (CD44-persister caveat,
`protocol-v5.md` §9 item 7).

> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or treatment
> recommendation.** `SCOPE.md` governs this file: the unit of analysis is a **disease phenotype, not a person**; nothing
> here assesses anyone's regimen, gives a dose, or says when to start, stop, delay, substitute or sequence anything.
> Trial-administered doses appear only in prose, only as what a named trial gave, and only where they carry the argument.

---

## 0. What is genuinely new since 2026-06-14, versus unchanged

"New" is split in two, because they are not the same thing: **(a) new in the world** — publication date on or after
2026-06-14 as returned by `pubmed_fetch.py --mindate 2026/06/14` (PubMed `pdat`; epub-ahead items may be missed) — and
**(b) new to this file** — older literature the June file did not cite.

| Track | Verdict | (a) New in the world, since 2026-06-14 | (b) New to this file (older) |
|---|---|---|---|
| **Retinoids in CIC-DUX4 / CIC-rearranged sarcoma** | **NO CHANGE — still zero.** | Nothing. PubMed query `(retinoic OR retinoid OR retinol OR ATRA OR tretinoin OR "vitamin D" OR calcitriol OR butyrate) AND (CIC-DUX4 OR "CIC::DUX4" OR "CIC-rearranged" OR "CIC rearranged" OR "CIC-NUTM1" OR "CIC::NUTM1" OR "CIC-fusion")`, run 2026-12-26 with **no date limit and no abstract requirement**, returned **0 records**. *(A claim about that query in PubMed — Europe PMC, bioRxiv/medRxiv and Cellosaurus/DepMap annotation not searched.)* | — |
| **Retinoids in Ewing / round-cell family** | **NO CHANGE in primary data.** | No new Ewing- or round-cell-specific retinoid paper in the window (35 retinoid-and-tumour records in the window were screened by title: neuroblastoma, AML, Kaposi, case reports, formulation papers; screening was by title, so an abstract-only mention could be missed). | **Fenretinide / Ewing** (PMID 17700534, 2008): cell death is **EWS-FLI1-dependent** — a fusion-contingent result. **RA + rhabdomyosarcoma xenograft MRD model** (PMID 21755593, 2012): a **null**. **Synovial sarcoma** (PMID 39550391, 2024): EZH2i + ATRA. **RA in Ewing SK-ES-1** (PMID 38785514) is the same paper June cited as PMC11119684 — now with its concentrations read (5–10 µM) and a **CD99-rises-with-RA** observation that matters for the persister caveat. |
| **Retinoids in other solid tumours (transfer anchor)** | **Strengthened as a contrast, not as support.** | PMID 42940006 (2026): 13-cis-RA in relapsed/refractory neuroblastoma — an unanchored cohort comparison, **imprecise, inconclusive** (EFS HR 0.92, 95% CI 0.31–2.73; OS HR 1.95, 95% CI 0.46–8.20). PMID 42978914 (2026 review): ATRA's immune effects in solid tumours are **context-dependent, "mixed clinical results"**. | **The one randomized retinoid result in a solid-tumour MRD setting** — high-risk neuroblastoma, 13-cis-RA after consolidation (PMID 10519894, 1999): 3-year EFS 46±6% vs 29±5%, P=0.027. |
| **Retinoid trials (registry)** | **Two new-to-file sarcoma registrations.** | `NCT07355855` (ATRA + VAC, **rhabdomyosarcoma**) started 2026-09-10 and is **RECRUITING** (first posted 2026-01-21, so not new to the world). | `NCT06528769` (ATRA + cemiplimab, **leiomyosarcoma**) RECRUITING. **Neither is Ewing/round-cell/CIC.** See §9. |
| **Vitamin D** | **MATERIALLY CHANGED — the high-dose arm is now two RCT nulls plus one phase-3 null.** | **SOLARIS** (JAMA 2026, PMID 42545685), phase 3, n = 455, first-line metastatic colorectal: high-dose vs standard-dose vitamin D3 added to chemotherapy — median PFS 11.8 vs 10.3 months, 1-sided log-rank P = .25; ORR and OS not different; **primary endpoint not met.** PMID 43014140 (2026): UK-Biobank emulation — inverse association with cancer mortality **only in insufficient/deficient**, none in replete. PMID 42417469 (2026): a 42-patient preoperative RCT changed immune-cell composition but **tumour VDR expression fell** and the spatial profile was "predominantly repressive". | **ViDMe** (PMID 38913652, 2024): high-dose D3 in resected melanoma, relapse-free survival HR 1.27 (0.79–2.03), P = 0.32. **D-Health** (PMID 40096917, 2025): no effect on cancer incidence, HR 1.02 (0.95–1.10). **VITAL** (PMID 30415629, 2019). June's "high-dose trials generally null or marginal" was **uncited**; it now has citations. |
| **β-carotene / vitamin A** | **NO CHANGE.** Harm signal re-verified against the primary abstracts (ATBC PMID 8127329; CARET PMID 8602180; ATBC tar/nicotine analysis PMID 29889248; 18-year post-trial follow-up PMID 24338499). Nothing in the window overturns it. | SELECT post-intervention analysis (PMID 42581651, 2026; month unresolved): selenium arm — higher long-term risk for Hodgkin lymphoma, multiple myeloma, ALS from few cases; **reinforces "selenium's narrow window"**. | — |
| **Butyrate** | **CHANGED — a documented pro-metastatic signal in a bone sarcoma, and the "1–13 µM" figure is withdrawn.** | PMID 42575284 (2026, RCT, n = 28): SCFA delivered to the **small intestine** gives higher circulating SCFA than the **same dose to the colon** — i.e. colonic fermentation is the *low*-systemic-exposure route. | **PMID 40759300** (2025): intratumoral-microbiome butyrate **promotes pulmonary metastasis in osteosarcoma** (migration via Wnt/β-catenin in U2OS/143B/MG-63; accelerated metastasis in vivo). PMID 38827233 / 40274191 / 40498116: the plasma data that replace June's figure (§7). |
| **Differentiation + epigenetic combinations** | **Modest additions; no round-cell retinoid combination exists.** | PMID 42962070 (2026): tazemetostat + entinostat sustains tumour GD2 in Ewing/osteosarcoma xenografts for GD2-CAR-T control — a **differentiation-adjacent antigen readout, not differentiation, and not MHC-I**. PMID 43173910 (2026): HDACi + ATRA in primary non-APL AML marrow — **modest, donor-dependent CD11b rise; the authors state it does not establish restored retinoid signalling**. | PMID 34654445 (Ewing class-I HDAC, 2021), PMID 37858275 (RMS EZH2i + RA), PMID 39550391 (synovial). |

**Net statement, one line:** *the June conclusion stands — differentiation therapy has no evidentiary bridge to this
phenotype's driver-unresolved biology — and it is now better bounded: the dietary arms are mismatched by one to three
orders of magnitude, the high-dose vitamin D arm has failed in randomized trials, and one dietary HDACi (butyrate) has a
documented pro-metastatic signal in a bone sarcoma.*

---

## 1. Defects and superseded statements in the 2026-06-14 file (recorded, not quietly fixed — ADR-0025 §1)

| # | What the June file did | Status | What still stands |
|---|---|---|---|
| 1 | **Section 5 "Patient Regimen Assessment"** and sentences throughout about "this patient's" juicing, supplements and upcoming chemotherapy; ratings of "neutral / helpful" per component; a timing-relevant interaction flag ("raise before/while starting high-dose ifosfamide") | **Superseded — out of scope under `SCOPE.md` boundaries 1, 3, 4, 5. Not reproduced in any form here.** Its pharmacology is carried only as disease-level literature (§5–§7). | The underlying published pharmacology (retinoid/vitamin D interaction with CYP3A4, ATBC/CARET) is restated in §4–§7 without reference to any person. |
| 2 | "Plasma butyrate ~1–13 µM" | **Withdrawn.** June itself recorded that it came "from aggregated search summaries" with no pinned primary source. It is not carried. | The qualitative colon-to-blood gap stands and is now quantified from pinned sources (§7). |
| 3 | "ATRA at clinically-achievable concentrations (~1 µM)", cited to PMC5399637 | **Not reproduced.** PMC5399637 was not re-retrieved this session. The figure pinned this run: **peak plasma 28.6–513 nM** (wide inter-patient range) in 14 children with APL at a reduced dose schedule, which the authors call "the lower range of those considered effective in vitro" (PMID 12652617). Adult values not retrieved. Treat "~1 µM" as `[VERIFY]`. | The qualitative point (pharmacologic ATRA ≫ dietary retinoid) stands. |
| 4 | "High-dose vitamin D trials in cancer … generally shown null or marginal results" — **no citation** | Now cited (§0, §6). | Direction unchanged. |
| 5 | Section 3b "if replete, continued supplementation is most honestly Neutral" | The *mechanistic* sentence survives (receptor saturation); **the "Neutral for a person" label is removed** (SCOPE boundary 1). Replaced by a population-level statement: randomized high-dose trials in cancer have not shown benefit (§6). | The deficiency-vs-supplement distinction. |
| 6 | Thymoquinone / black-cumin-oil and sulforaphane-juicing sections | **Not carried.** They belonged to the removed regimen section. The June thymoquinone CYP3A4 claim rested on a lower-confidence secondary source (an Academia.edu PDF) and a conflicting isolated-compound finding; I did **not** re-examine it. Treat as `[VERIFY]`; it is a V1 / Epigenetic-specialist matter. | — |
| 7 | PMC identifiers without PMIDs | Mapped this run via `pubmed_fetch.py`: PMC11119684 → **PMID 38785514**; PMC10588044 → **PMID 37858275**; PMC10203545 → **PMID 37228489**. | The papers and their claims. |
| 8 | "Ewing RA data: RA reduced SOX2 / increased p21" | **Stands** (PMID 38785514; entailment 0.988 against the abstract). **Omission corrected:** the same paper reports **CD99 rises with RA** (10 µM) — see §2. | — |

---

## 2. Case-fit: does a differentiation / permanent-exit argument touch the compartment that matters?

`CASE-BASELINE.md` §4: chemotherapy has solved the **cycling, chemo-sensitive bulk** twice; the unsolved problem is a
**drug-tolerant persister reservoir** (slow-cycling, epigenetic/reversible, GPX4-dependent) with a different
vulnerability profile. A differentiation / cell-cycle-exit argument can be read in both directions. **Neither reading
is measured.**

**Direction A — why a permanent-exit mechanism could be *more* relevant to a slow-cycling reservoir than a cytotoxic
agent is.** Cytotoxic efficacy against alkylators and topoisomerase poisons depends on S-phase transit and on DNA-damage
sensing; a quiescent cell is largely outside both. A differentiation mechanism does not require cycling: its target is
the *reversibility* of the state. If the reservoir is reversibly quiescent, the relapse-seeding property is precisely
"can re-enter the cycle", and an agent that converted quiescence to an irreversible post-mitotic state would act on that
property directly. **Evidence that this is not empty:** in a randomized **minimal-residual-disease** setting in a
different solid tumour, 13-cis-RA after consolidation improved 3-year EFS in high-risk neuroblastoma (46±6% vs 29±5%,
P = 0.027; PMID 10519894; `Clinical-Trial`, **P3** — named mechanism, different tumour, not a sarcoma, not a fusion
disease). That is the single strongest argument for the strategy class in a post-cytotoxic residual-disease setting.

**Direction B — why it could be *irrelevant*, or harmful.**
1. **Differentiation markers are not proliferative exit.** In rhabdomyosarcoma, ATRA slowed proliferation and promoted a
   more myogenic phenotype in vitro but **failed to delay relapse in a minimal-residual-disease xenograft model**, and the
   tumours that recurred "showed evidence of enhanced muscle differentiation" — the authors attribute this to **cell-cycle
   arrest being uncoupled from the pro-differentiation effects** (PMID 21755593; `Preclinical-Animal`, **P1** for the
   round-cell family, fusion status of the lines not stated in the abstract; entailment 0.971). A differentiated-looking
   cell that can still divide is a persister-compatible state. In Ewing SK-ES-1 cells RA raised p21 and lowered SOX2 and
   tumorsphere formation (PMID 38785514) — a cell-cycle/stemness signal, **not a terminal-differentiation readout**.
2. **The measurement base is the bulk, not the reservoir.** In that same Ewing paper RA at 10 µM **increased CD99**.
   CD99-high is the marker of the chemo-sensitive bulk that every established line over-represents. So a retinoid screen
   run on those lines can show the drug moving cells *toward the state the lines already are*, and says nothing about the
   CD44-high / CD99-low compartment. **No retinoid or vitamin D experiment was found in any persister-enriched
   round-cell model** (searched: PubMed 2026-12-26, queries in §0 and §13; Europe PMC and preprint servers not searched).
3. **Retinoid response is chromatin-gated.** In non-APL AML, retinoic-acid response elements "remain closed by
   chromatin-based repression" and HDACi + ATRA produced only modest, donor-dependent CD11b gains (PMID 43173910, 2026).
   A reversible-epigenetic reservoir is, by definition, a state with different chromatin accessibility; whether its RAREs
   are open or closed is **unmeasured**.
4. **Reversible-state agents can cut the other way.** Dietary butyrate — the epigenetic agent in this track — promoted
   migration and **pulmonary** metastasis in osteosarcoma models via Wnt/β-catenin (PMID 40759300). The index phenotype's
   relapses are pulmonary. That is a *counter-signal about an HDAC-inhibitor-class exposure in a lung-metastasising bone
   sarcoma*, not a finding in this tumour — but it removes "benign" from the dietary arm.

**What is unmeasured (stated once, applies to every entry below):** whether the reservoir exists as a distinct
retinoid-/VDR-responsive state; RAR/RXR/VDR/CYP26/CYP24A1 expression and RARE accessibility **on the CIC-DUX4 branch at
all** (ADR-0029 — see §8); and any retinoid or vitamin D response in a persister-enriched round-cell model.

---

## 3. Ranked Candidate List

*No dose column. Tier = first axis only; confidence and feasibility are separate (`sarcoma-contract`). Rung = Directness
on the P0–P4 ladder, **no P0 here**; any claim computed against the pooled DepMap round-cell set and not split by
branch would read as **Ewing / P1** (ADR-0029) — none of the entries below rests on a pooled-DepMap computation.*

| Rank | Entry | Mechanism (molecular) | Tier | Directness | Fusion tag (checked, §10) | Cross-vector | Key source |
|---|---|---|---|---|---|---|---|
| 1 | **Vitamin D — deficiency correction** (host-level) | Restores 25-OH-D substrate for local CYP27B1 → 1,25(OH)₂D → VDR/RXR on VDREs (p21/p27, differentiation genes); effect expected only where substrate is limiting | Mechanistic + Dietary-Observational | **P4** (host-level; sarcoma data are cell/animal; PMID 43014140 is carcinoma epidemiology) | **fusion-agnostic by construction** (host exposure; no tumour-expression claim made) | V4 (NK/T cell) | PMID 43014140, 42417469 |
| 2 | **Vitamin D — high-dose supplementation** | Same axis pushed past replete; receptor-saturation argument | Clinical-Trial (**negative**) | **P3–P4** (carcinoma / melanoma RCTs) | fusion-agnostic by construction | V4 | **PMID 42545685 (SOLARIS)**, 38913652, 40096917 |
| 3 | **ATRA / RAR agonism, as a strategy class** (not dietary) | RARα ligand-binding displaces corepressor on PML-RARA in APL; in solid tumours acts via RAR/RXR transcription, p21 induction, stemness suppression | Established (APL) / Theoretical (this phenotype) | APL **P4**; Ewing SK-ES-1 **P1 (Ewing branch only)**; RMS **P1**; neuroblastoma **P3**; synovial **P2** | **UNCHECKED on CIC-DUX4 branch** — treat as Ewing/P1 | V3 only (+ V4 via interferon, RMS) | PMID 20929432, 38785514, 21755593, 10519894 |
| 4 | **Fenretinide** (synthetic retinoid; ROS-dependent death, not differentiation) | ROS from mitochondrial complex II → dynamin-dependent cell death in fusion-positive RMS; in Ewing, death **attenuated when EWS-FLI1 is knocked down** (p38 MAPK) | Preclinical-Cell | **P1 (Ewing, EWS-FLI1+ only)** | **fusion-confirmed only** (EWS-FLI1; not EWS-ERG) | V3 (ROS axis → persister GPX4 point — see FH-1 and §2) | PMID 17700534, 32144381 |
| 5 | **Dietary vitamin A / β-carotene** — whole-food | BCO1 cleavage → retinal → RA; provitamin A, regulated and saturable | Dietary-Observational | **P4** | fusion-agnostic by construction | — | PMID 8127329, 8602180 (contrast) |
| 6 | **Isolated β-carotene ± retinyl palmitate supplements** | Same substrate, supraphysiologic, isolated; proposed pro-oxidant / smoke-context mechanism | **Clinical-Trial — documented HARM in smokers / asbestos-exposed** | P4 | fusion-agnostic by construction | V2 | PMID 8127329, 8602180, 29889248, 24338499 |
| 7 | **Butyrate (dietary-fibre fermentation)** | Class I/IIa HDAC inhibition at ≥0.1 mM; colonic fermentation product; GPR43/109A signalling | Preclinical-Cell / Preclinical-Animal; **pro-metastatic signal in osteosarcoma** | **P2** (osteosarcoma cell/animal) / **P4** for systemic exposure | fusion-agnostic by construction; **tumour-intrinsic response UNCHECKED** | V4 (microbiome), V3 | PMID 29363375, 40759300, 38827233 |
| 8 | **Differentiation + epigenetic combinations** (RA + EZH2i / HDACi) | Epigenetic de-repression of RAREs / retinoid targets; PRAME–RARα–EZH2 complex in synovial sarcoma | Preclinical-Cell | RMS **P1**, synovial **P2**, Ewing HDACi **P1** | **fusion-confirmed only** in each source (PAX3-FOXO1; SS18-SSX; EWS-FLI1) | V3 / V4 | PMID 37858275, 39550391, 34654445 |

---

## 4. Retinoid pathway

### 4a. ATRA in APL — the existence proof, and what it does and does not transfer
**Mechanism (Established, APL):** PML-RARA recruits NCoR/SMRT–HDAC corepressor complexes to RAR targets and blocks
promyelocyte differentiation; pharmacologic ATRA displaces them and drives degradation of the fusion protein. The lesion
and the drug target are the *same molecule* (a nuclear-receptor fusion). `[PMID 20929432, "All trans retinoic acid and
cancer", abstract states ATRA is first-choice in APL; mechanism sentence is textbook and not re-derived from that
abstract.]` CIC-DUX4 is not a receptor fusion, and the driver of this phenotype is unresolved — **there is no
mechanistic bridge from the APL result to a CIC-class or unresolved-driver tumour, and none was found this run.**

### 4b. Evidence ladder for retinoids in this tumour's neighbourhood
| Setting | Finding | Tier | Rung | Fusion-dependence | PMID |
|---|---|---|---|---|---|
| **CIC-DUX4 / CIC-rearranged** | **Nothing** (0 PubMed records, query in §0) | — | — | — | — |
| Ewing SK-ES-1 (EWS-FLI1+ line) | RA at 5 and 10 µM for 7 days: live cells −40.6% at 5 µM and a larger fall at 10 µM (≈56%; second decimal not read), ↑p21, ↓SOX2, ↓tumorsphere formation; **CD99 ↑ at 10 µM** (full-text methods/results retrieved 2026-12-26) | Preclinical-Cell | **P1, Ewing-only** | EWS-FLI1+ line; not tested on any CIC-DUX4 line | 38785514 |
| Ewing family, fenretinide | Highly sensitive; **sensitivity falls when EWS-FLI1 is knocked down; absent for EWS-ERG lines** | Preclinical-Cell | **P1, EWS-FLI1 only** | **fusion-confirmed only** | 17700534 |
| Fusion-positive RMS, fenretinide | ROS-dependent, dynamin-dependent non-apoptotic death; PAX3-FOXO1 expression affected | Preclinical-Cell | P1 | PAX3-FOXO1 context | 32144381 |
| RMS, ATRA, **MRD xenograft** | In vitro slowing and myogenic differentiation; **no delay of relapse** in vivo; arrest uncoupled from differentiation | Preclinical-Animal (**negative**) | P1 | alveolar and embryonal lines both | 21755593 |
| RMS, EZH2i + RA | Larger anti-proliferative / apoptotic effect than either alone, via interferon-pathway induction | Preclinical-Cell | P1 (PAX3-FOXO1+) | PAX3-FOXO1 context | 37858275 |
| Synovial sarcoma, EZH2i + ATRA | SS18-SSX → PRAME → PRAME–RARα–EZH2 complex represses RA targets; EZH2i + ATRA reconstitutes RA signalling, **senescence** | Preclinical-Cell | **P2** | **fusion-confirmed only** (PRAME is SS18-SSX-driven) | 39550391 |
| High-risk neuroblastoma, 13-cis-RA after consolidation | Randomized: 3-yr EFS 46±6% vs 29±5% (P = 0.027) | **Clinical-Trial** | **P3** (named retinoid-differentiation mechanism; not sarcoma, not fusion-driven) | n/a | 10519894 |
| Neuroblastoma, 13-cis-RA, 2026 unanchored comparison | Inconclusive, wide intervals | Clinical-Trial (weak) | P3 | n/a | 42940006 |
| Non-APL AML, HDACi + ATRA | Modest, donor-dependent; "do not establish restored retinoid signaling" | Preclinical-Cell | P4 | n/a | 43173910 |

**Evidence in this tumour specifically?** **None direct.** The closest items are Ewing-branch (P1, Ewing-only) and every
one of them is on an EWS-FLI1+ line or a different fusion.

### 4c. Concentration mismatch (mandatory) — retinoid axis
| Quantity | Value | Source | Gap vs cell-line-active 5–10 µM RA |
|---|---|---|---|
| RA active in Ewing SK-ES-1 cells | **5–10 µM** | PMID 38785514 (full-text methods, retrieved 2026-12-26) | — |
| **Endogenous** plasma all-trans-RA, healthy adults (n = 28) | **≈4.5–5.1 nM** | PMID 12512741 | **≈1,000–2,200×** below |
| Plasma retinol, same adults | ≈2.1–2.5 µM | PMID 12512741 | not a like-for-like comparator (retinol is the precursor pool; RA is the ligand) |
| **Pharmacologic** ATRA peak, 14 children with APL (reduced schedule) | **28.6–513 nM**, inter-patient range | PMID 12652617 | **≈10–350×** below |
| Pharmacologic ATRA under continuous oral dosing | plasma levels **fall progressively**; attributed to inducible CYP catabolism | PMID 8230282 (APL + lung cancer, 54 patients); CYP26 review PMID 42023600 (2026) | — |

**Reading:** even a *pharmacologic* retinoid reaches only the bottom of what the Ewing cell line responded to, and a
*dietary* retinoid is three orders of magnitude short. **No human PK exists** that would put a dietary retinoid at
tumour-tissue 5–10 µM; stop there. This is the largest mismatch in the track.

---

## 5. Dietary retinoid precursors — vitamin A (animal) and β-carotene (plant)

**Mechanism.** Preformed retinol (liver, egg yolk, dairy fat, oily fish) → retinaldehyde → RA via ADH/RDH and RALDH.
β-carotene (carrots, sweet potato, leafy greens) is a provitamin-A carotenoid cleaved by **BCO1** to retinal — regulated,
saturable, inefficient. `Dietary-Observational / Mechanistic`; **P4**; fusion-agnostic by construction (host exposure);
**evidence in this tumour: none.**

**The documented harm (load-bearing, not boilerplate).** Verified this run against the primary abstracts:
- **ATBC** (PMID 8127329): 29,133 male smokers; β-carotene **20 mg/day** (what the trial administered) → lung-cancer
  incidence **+18% (95% CI 3–36%)**, total mortality **+8% (1–16%)**; α-tocopherol arm: fewer prostate cancers but more
  haemorrhagic-stroke deaths. 18-year post-trial follow-up: no late effect on lung cancer (RR 1.04) but β-carotene
  recipients' prostate-cancer mortality RR 1.20 (1.01–1.42) (PMID 24338499). The excess lung-cancer risk held across
  tar and nicotine strata, "regardless of the tar or nicotine content" (PMID 29889248; entailment model returned
  *neutral* 0.78 on my paraphrase — I re-read the abstract and the sentence is present verbatim).
- **CARET** (PMID 8602180): 18,314 smokers, former smokers and asbestos-exposed workers; β-carotene **30 mg/day plus
  25,000 IU retinol** as retinyl palmitate → lung-cancer RR **1.28 (1.04–1.57)**, all-cause death RR **1.17 (1.03–1.33)**,
  lung-cancer death RR 1.46 (1.07–2.00); trial stopped 21 months early.
- **SELECT** (selenium + vitamin E; PMID 42581651, 2026 post-intervention analysis): selenium arm showed higher long-term
  risk of Hodgkin lymphoma, multiple myeloma and ALS from few cases. **Selenium's window is narrow**; vitamin E in SELECT
  was a prostate-cancer harm signal (primary result, not re-retrieved this run `[VERIFY]` — the 2011 JAMA citation was not
  fetched; a recalled PMID was wrong on checking and is **not** used).

**Whole food vs isolated supplement.** The harm signal is for **isolated, supraphysiologic β-carotene capsules** in
smoke-exposed cohorts. Whole-food carotenoid intake is a different exposure; the trials do not test it, and this file
makes **no claim that whole-food carotenoids help or are inert for the phenotype.** "Natural = safe" is not asserted
anywhere.

**Concentration gap.** The ligand (RA) at dietary exposure is ≈5 nM against ≈5–10 µM in the Ewing cell line (§4c):
**≈1,000–2,000×.** No human tumour-tissue RA measurement after dietary vitamin A was found.

**Chemo-interaction screen (`sarcoma-chemo-interactions`):**
```
Whole-food β-carotene / vitamin A — chemo screening:
  CYP3A4: none found in {PubMed query "(retinoid* OR retinoic acid OR tretinoin OR isotretinoin) AND (CYP3A4 OR CYP26 OR P-glycoprotein)", 30 records, titles/abstracts scanned}; whole-food carotenoid not specifically studied
  | P-gp: none found in the same query | ROS-axis: isolated antioxidant supplements — observational breast-cancer cohort (n≈2,300) found antioxidant supplement use (vitamins A/C/E, carotenoids, Q10) associated with poorer prognosis at both pre- and post-operative visits, depending on tumour AhR (PMID 38307727; Dietary-Observational, breast, hypothesis-grade); whole-food intake treated differently from supplement-level exposure
  | Other: teratogenic-class retinoid label warnings exist for pharmacologic retinoids (label body not read this session)
  | Citation: PMID 38307727; DrugBank/label not checked
Isolated β-carotene ± retinyl palmitate supplements — documented harm in smokers (above); ROS-axis concern as above.
```
*Documented pharmacology, not applied to anyone's medication list. Questions about a real regimen belong with the
treating oncologist and hospital pharmacist, who hold the full list, organ function, cycle timing and the authority to
act.*

---

## 6. Vitamin D3 / VDR axis — deficiency correction and high-dose evidence kept apart

**Mechanism (Mechanistic).** 25-OH-D is converted (CYP27B1, renal and local) to 1,25(OH)₂D, which binds VDR; VDR/RXR
heterodimers bind VDREs, inducing cell-cycle inhibitors (p21, p27) and differentiation genes. The pathway is
**receptor-occupancy**: it needs enough ligand to occupy VDR, and past saturation more substrate is not expected to
produce proportionally more signal. `[no direct citation for the saturation statement; mechanism inferred from receptor
pharmacology — Mechanistic.]`

### 6a. Deficiency correction (clearer evidence; a mechanism statement, not an instruction)
- **PMID 43014140** (2026): in UK-Biobank analyses designed to mirror VITAL and D-Health, cancer-mortality associations
  appeared **only among vitamin D-insufficient (HR 0.93; 0.86–1.02 and 0.92; 0.85–0.99) and deficient (0.87; 0.77–0.97
  and 0.87; 0.80–0.96)** individuals and **not** among replete ones — which the authors offer as the reason the large
  trials were null. `Dietary-Observational`; **an observational emulation, not a trial**; entailment 0.886.
- **Sarcoma-specific, thin:** vitamin D deficiency in 28% of 25 sarcoma patients vs 19% of 48 with benign soft-tissue
  tumours, not significantly different (PMID 25667508, 2015, small). A 331-patient real-world series reports low serum
  1,25(OH)₂D in sarcoma, falling in progressive disease (PMID 39207640, 2024; abstract states units as nmol/L, which is not
  the usual scale for 1,25(OH)₂D — **`[VERIFY]` the units before reuse**; association only).
- **Osteosarcoma VDR IHC** (PMID 41872253, 2026, n = 57): significant tumour VDR expression in 43.9% and **associated with
  metastasis** (p < 0.001), "especially in patients with low serum vitamin D". Cross-sectional, single centre; shows that
  tumour VDR is a **variable, context-dependent** quantity, not a constant.

### 6b. High-dose supplementation (the arm that has now failed in randomized trials)
- **SOLARIS** (PMID 42545685, JAMA 2026, `Clinical-Trial`, phase 3, **P3–P4**): n = 455, previously untreated metastatic
  colorectal cancer, double-blind; high-dose vitamin D3 (loading, then maintenance) vs standard-dose, added to
  chemotherapy plus bevacizumab. **Median PFS 11.8 vs 10.3 months, 1-sided log-rank P = .25; ORR 51% vs 44% (P = .12); OS
  25.6 vs 27.0 months (P = .66).** No meaningful difference in grade ≥3 events or vitamin D-associated toxicity.
  **Primary endpoint not met**, in a trial designed because a phase 2 had suggested benefit (entailment 0.819). *Note a
  limit: median follow-up 20 months; carcinoma, not sarcoma.*
- **ViDMe** (PMID 38913652, 2024): resected melanoma, n = 436, monthly high-dose cholecalciferol for 6–42 months;
  relapse-free survival HR 1.27 (0.79–2.03), P = 0.32 — **no improvement**.
- **D-Health** (PMID 40096917, 2025): n = 21,308, no effect on overall cancer incidence (HR 1.02; 0.95–1.10).
- **Cancer Discovery 2026** (PMID 42417469): 42-patient preoperative RCT in stage I–III colon cancer — CD3⁺CD8⁺ memory T
  cells ↑, FoxP3⁺ Tregs ↓, **but tumour VDR expression fell** and spatial transcriptomics "reflected predominantly
  repressive VDR activity". Immune-composition signal, `Clinical-Trial` (tiny); **not a differentiation or outcome
  result.**

### 6c. Sarcoma preclinical evidence (cell/animal; none in Ewing, round-cell or CIC-DUX4)
Osteosarcoma: calcitriol/VDR → SNAI2↓, EMT/NMD reprogramming (PMID 37228489); Saos-2 effects at 50–200 nM
(PMID 32955002); 1–1,000 nM in osteosarcoma lines for differentiation/apoptosis (PMID 22042758). Embryonal RMS (patched
mouse): calcitriol inhibits Hedgehog signalling, activates Vdr signalling and induces differentiation in vivo
(PMID 22550417, 2012); RD cells: 1,25D reduced S-phase and triggered apoptosis (PMID 35710090). **`Preclinical-Animal` /
`Preclinical-Cell`, P2.** **Evidence in this tumour: none.**

### 6d. Concentration mismatch (mandatory) — vitamin D axis
| Quantity | Value | Source | Gap |
|---|---|---|---|
| 1,25(OH)₂D active on sarcoma cells | 10 nM (MG-63, with genistein) · **50–200 nM** (Saos-2) · 1–1,000 nM range (osteosarcoma lines) | PMID 28125641; 32955002; 22042758 | — |
| **Circulating** 1,25(OH)₂D, control group of 51 patients without calcium-phosphate imbalance | median **46.2 pg/mL ≈ 0.11 nM** (×2.40 pmol/L per pg/mL, arithmetic) | PMID 41427056 | **≈90× below 10 nM; ≈450–1,800× below 50–200 nM** |
| Quoted laboratory normal range | 60–120 pmol/L (0.06–0.12 nM) | PMID 34519274 | consistent |

Supplements raise **25-OH-D** (the substrate), not circulating calcitriol, which is tightly regulated
`[Mechanistic; no direct citation]`. The single published signal that pushing the hormone far above the normal range is
not benign is a **case report** of calcitriol-induced hypercalcaemia at 89 pg/mL (reported normal 18–72; PMID 31967061,
n = 1; abstract fragment only) — included as a boundary marker, not as evidence of frequency. **No human PK exists that
would deliver 10–200 nM calcitriol to a tumour by dietary vitamin D3; stop there.**

### 6e. Chemo-interaction screen — vitamin D
```
Vitamin D3 / calcitriol — chemo screening:
  CYP3A4: INDUCTION documented — 1α,25(OH)2D3 raised CYP3A4 expression and midazolam 1'-hydroxylation in human hepatocytes (2D and 3D) (PMID 35184385, Preclinical-Cell); CYP3A4 is the main VDR-regulated drug-metabolising enzyme in intestine; review PMID 35654576. Relevant axis: CYP3A4 activates ifosfamide/cyclophosphamide and clears vincristine/etoposide/doxorubicin.
  | P-gp: not screened in this session (June cited an animal ileal-transport signal via PMC9262690 — not re-retrieved; [VERIFY])
  | ROS-axis: none found in {PubMed "(vitamin D OR calcitriol) AND CYP3A4 AND (cancer OR drug OR interaction)", 30 records scanned}
  | Other: hypercalcaemia boundary (above); SOLARIS reported no meaningful difference in grade ≥3 events between arms (PMID 42545685)
  | Citation: PMID 35184385, 35654576, 42545685
```
*Class-level pharmacology only; not an assessment of anyone's therapy (see §5 note).*

---

## 7. Butyrate via dietary fibre — colonic vs systemic, now quantified from pinned sources

**Mechanism.** Short-chain fatty acid from bacterial fermentation of resistant starch/inulin; HDAC inhibitor (class I/IIa),
histone hyperacetylation, differentiation-gene re-expression; also GPR signalling. Coordinate with the Epigenetic
specialist, whose `v6/epigenetic-reprogramming.md` carries the HDAC-class entry; the entry here contributes the
**differentiation readout and the sarcoma-specific counter-signal.**

**The gap, using only sources read this run.**
- **Cell-line-active butyrate in sarcoma cells:** SaOS-2 osteosarcoma cells, sodium butyrate **0.1, 0.5, 1 mM** for 24 h–7
  d: dose- and time-dependent induction of RUNX2, COL1A1 and osteopontin (a differentiated phenotype) with only mild effects
  on proliferation (PMID 29363375; my paraphrase "differentiated phenotype at 0.1–1 mM" returned *neutral* 0.86 — re-read,
  the statement matches the abstract). A 1994 human sarcoma line: arginine butyrate / tributyrylxylitol **1–5 mM**
  butyrate-equivalent increased ALP and protein, with toxicity above 3 mM for the latter (PMID 7531414). Ewing SK-ES-1 and
  RD-ES: sodium butyrate synergised with zoledronic acid and with doxorubicin/etoposide/vincristine (PMID 24316794);
  **concentrations are not in the abstract** `[VERIFY]`.
- **Human circulating SCFA:** in 157 healthy Thai adults, **total plasma SCFA 60.0 ± 45.9 µM, of which acetate is 93%**
  (PMID 38827233; entailment 0.992). By subtraction, **propionate + butyrate together are ≈7% ≈ 4 µM** (arithmetic from
  the reported mean; the abstract does not give butyrate alone `[VERIFY]` against full text).
- **Effect of fibre on circulating butyrate:** inulin 30 g/day for 7 days raised plasma butyrate **34% in older adults and
  not in young adults**, and the authors note concentration is a **less sensitive** readout than tracer-measured
  production (PMID 40274191, RCT, 61 participants; `NCT04459156`); three cereal fibres each at 11 g gave **no significant
  difference in average daily plasma concentration** with **very high inter- and intra-subject variability — about half of
  participants had minimal SCFA increase** (PMID 40498116, n = 20; `NCT05443828`). Delivering SCFA to the **small
  intestine** gave higher circulating SCFA than the same dose to the **colon** (PMID 42575284, 2026, n = 28) — consistent
  with colonic butyrate being consumed locally.

| Quantity | Value | Gap (upper bound on plasma butyrate ≈ 4 µM) |
|---|---|---|
| Cell-line-active, sarcoma | 0.1–1 mM (SaOS-2); 1–5 mM (1994 line) | **≥25–250×**; ≥250–1,250× |
| Human plasma (propionate + butyrate combined, derived) | ≈4 µM | — |
| Colonic lumen | millimolar-to-tens-of-millimolar (qualitative; the primary figure June cited was not re-pinned) | colonic exposure matches cell-line range; **systemic does not** |

**This is an indicative bracket, not a measurement of butyrate alone.** It is an *upper bound* (all non-acetate SCFA
assigned to butyrate), so the true gap is larger.

**The counter-signal.** **PMID 40759300** (*Pharmacol Res* 2025; entailment 0.996): intratumoral Roseburia-associated
butyrate metabolism was a hallmark of **pulmonary** osteosarcoma metastasis; butyrate raised migration in U2OS, 143B and
MG-63 via **Wnt/β-catenin** and accelerated metastasis in vivo. Opposite-direction evidence also exists in another tumour
(butyrate deficiency promoting liver metastasis in pancreatic cancer, PMID 43098970, 2026, abstract title only) — **the
direction of a butyrate effect is tumour- and compartment-dependent**, which is itself the finding.

**Tier / rung / fusion:** Preclinical-Cell and Preclinical-Animal; **P2** for the osteosarcoma observations, **P4** for any
systemic-exposure claim; fusion-agnostic by construction (host-derived), **tumour-intrinsic response unchecked on the
CIC-DUX4 branch.** **Evidence in this tumour: none.**

**Chemo-interaction screen:**
```
Dietary fibre / butyrate — chemo screening:
  CYP3A4: none found in {PubMed "(butyrate OR short-chain fatty acid* OR dietary fiber OR inulin) AND (cyclophosphamide OR ifosfamide OR doxorubicin OR etoposide OR vincristine) AND (interaction OR efficacy OR pharmacokinetic*)", 30 records scanned — no relevant hit}
  | P-gp: same | ROS-axis: none found in the same query
  | Other: in vitro, butyrate synergised with doxorubicin, etoposide and vincristine in two Ewing lines (PMID 24316794; Preclinical-Cell, concentrations not in abstract); gastrointestinal tolerability of high-fibre intake during mucotoxic chemotherapy is a practical, non-PK consideration (no citation retrieved)
  | Citation: PMID 24316794; DrugBank/label not checked
```

---

## 8. Differentiation + epigenetic combinations (merge point with the Epigenetic specialist)

**HDAC inhibitors (credit both mechanisms at reconciliation):** *Ewing:* class I HDAC proteins are constitutively
expressed, higher expression tracks shorter survival, HDAC1/2 knockout blocked invasiveness and local tumour growth,
HDACi blocked an **EWS-FLI1-specific expression profile**, treated cells showed **increased endothelial and neuronal
differentiation ability**, and HDACi **synergised with an EED inhibitor** in vitro and in xenografts, and increased
doxorubicin susceptibility (PMID 34654445, 2021; `Preclinical-Cell` + `Preclinical-Animal`; **P1**; **EWS-FLI1 context**).
This is the closest thing in the literature to a differentiation readout in the Ewing branch, and it belongs to the
epigenetic class, not to the retinoid class. *GD2:* tazemetostat alone could not hold tumour GD2 high enough for control
in a metastatic xenograft; **tazemetostat + entinostat** did, and gave long-term control with GD2-CAR-T (PMID 42962070,
2026; `Preclinical-Animal`; **P1/P2**) — an antigen-expression result, **not** MHC-I and **not** differentiation per se.
*Cross-reference for the V4 lead:* no round-cell or CIC retinoid-plus-epigenetic **MHC-I** measurement exists; EZH2i + RA
induced an **interferon-pathway** programme in RMS (PMID 37858275), mechanistically adjacent to class-I induction but
**not measured as such** — flagged, not claimed.

**Retinoid + epigenetic:** RMS (PAX3-FOXO1+): EZH2i + RA > either alone (PMID 37858275); synovial sarcoma: PRAME–RARα–
EZH2 complex, EZH2i + ATRA → senescence (PMID 39550391; **depends on an SS18-SSX-driven PRAME, so fusion-confirmed only**);
non-APL AML: HDACi + ATRA modest (PMID 43173910). **For the index phenotype the relevant question is not whether these
combinations work elsewhere but whether the retinoid axis is expressed and its chromatin open in either driver branch —
unmeasured (§10, FH-2 in §11).**

**A named interaction the orchestrator should see.** `protocol-v5.md` §0 row 6 carries **p300/CBP inhibition** as the most
direct still-accessible MHC-I bridge. RAR/RXR transcription depends on **p300/CBP as coactivators** (textbook nuclear-
receptor biology; `[no direct citation; mechanism inferred from nuclear-receptor coactivator biology]`). A p300/CBP
inhibitor and a retinoid would therefore be **expected to antagonise each other mechanistically** where the retinoid
effect needs coactivator output. No source tests this in a sarcoma — it is a **forward hypothesis (FH-3)**, not a finding.

---

## 9. Perishable status — re-verified LIVE, date-stamped **2026-12-26** (supersedes any 2026-12-25 read as of today)

Sources and what each returned. A read that returned an error is a **block**, not a zero.

| Item | Source queried (access date 2026-12-26) | Result | Band / note |
|---|---|---|---|
| **Tretinoin (ATRA) oral capsules** — US | openFDA `drug/label.json` (index last updated 2026-12-25) and `drug/drugsfda.json` (last updated 2026-12-22) | **Approved, generic capsules.** Labels read: Glenmark (effective 2026-01-30), Major Pharmaceuticals (2026-05-26), Bryant Ranch (2024-07-16). Indication (as returned, truncated): induction of remission in adults and paediatric patients ≥1 year with **acute promyelocytic leukaemia** characterised by t(15;17) or PML/RARα expression, in patients refractory to / relapsed from anthracycline chemotherapy or for whom anthracycline is contraindicated. `drugsfda` returned ANDA 201687 (PH Health) and ANDA 208279 (Glenmark) for capsules; **no brand NDA row surfaced in that query** `[not searched further]`. | **Established for APL only.** No sarcoma indication. |
| **Tretinoin — EU** | EMA site (`ema.europa.eu/en/search`) | **BLOCK — HTTP 403 Forbidden.** No EMA read obtained. Not searched: EMA EPAR pages by direct slug, national competent-authority registries. | **`[VERIFY]`** — no EMA/EU claim made. |
| **Isotretinoin** — US | openFDA `drug/label.json` | Labels read (effective 2024-06-26; 2026-02-13): indicated for **severe recalcitrant nodular acne**; **no oncology indication on the labels returned.** Neuroblastoma use (PMID 10519894) is a trial context, not a label statement I verified. | Established (acne); oncologic use **not** labelled in what was read. |
| **Fenretinide** — US | openFDA `drug/drugsfda.json`, `generic_name:"fenretinide"` | `NOT_FOUND` — **no FDA application returned for that name.** This is a search statement, not proof of absence; CBER/biologics are irrelevant here. | Investigational as far as these reads go; **no sarcoma/Ewing trial of fenretinide was returned** by the CT.gov queries below. No F-band asserted. |
| **Calcitriol** — US | openFDA `drug/label.json` | Oral calcitriol labels (effective 2024-12-12 … 2025-11-13) open with **secondary hyperparathyroidism / metabolic bone disease in renal failure**; **no oncology indication seen in the fragment read** (full label not read). | Established (non-oncology). |
| **`NCT07355855`** — ATRA + VAC, intermediate-to-high-risk **rhabdomyosarcoma** (Fudan University), phase 2, est. n = 106, ages 14–60, previously untreated | `clinicaltrials.gov/api/v2/studies/NCT07355855` | **RECRUITING**; first posted 2026-01-21; start 2026-09-10; last update posted **2026-11-27**. | **F2** for RMS; **not Ewing / round-cell / CIC** — P1 transfer only. |
| **`NCT06528769`** — ATRA + cemiplimab, advanced **leiomyosarcoma**, phase 2, est. n = 16 | same API | **RECRUITING**; start 2025-09-10; last update **2026-10-01**. | F2; P2 (different sarcoma lineage). |
| `NCT02712905` — INCB059872 (LSD1 inhibitor) ± ATRA ± azacitidine ± nivolumab; **Ewing sarcoma** was an expansion cohort of the monotherapy part, ATRA combinations were in the AML part | same API | **TERMINATED**, last update 2025-11-04, why-stopped "**Strategic Business Decision**" (R5 commercial; **not a biology result**). | F3→closed; carries **no** negative biology (R5). |
| `NCT00217412` — SAHA, then SAHA + 13-cis-RA in paediatric recurrent solid tumours (includes recurrent neuroblastoma) | same API | **COMPLETED** (2014-06-17). | historical |
| **Vitamin D / calcitriol / butyrate + sarcoma/Ewing/round-cell** | same API, query `(sarcoma OR Ewing OR round cell …) AND (calcitriol OR cholecalciferol OR "vitamin D" … )` and `(sarcoma OR Ewing) AND (butyrate OR tributyrin OR "short chain fatty acid" OR "dietary fiber" OR inulin OR beta-carotene OR "vitamin A")` | **No registered interventional study of vitamin D, butyrate or dietary fibre as a *treatment* in Ewing/round-cell/CIC sarcoma was returned.** (Hits were unrelated: tissue-banking, supportive care, KS topical retinoids, unrelated agents.) | *A claim about one registry and two query formulations. Not searched: EU CTIS, WHO ICTRP/ChiCTR, `NCT` queries by single drug name.* |
| **Retinoid + Ewing/round-cell** | same API | **None returned** (the only Ewing-containing hit was `NCT02712905`, above). | same caveat |
| **Tazemetostat / EZH2i status** | not re-queried by this specialist | Carried by the Epigenetic specialist's file (`v6/epigenetic-reprogramming.md` records exactly what each endpoint returned today). I do not restate it. | defer |

---

## 10. Atypical-case notes — "fusion-agnostic" is CHECKED, not assumed (ADR-0029)

The DepMap round-cell set is **24 Ewing + 3 CIC-DUX4 lines pooled**, and on three consecutive nights a "round-cell"
node proved **absent on the CIC-DUX4 branch** (7/7 lane-claimed genes; 0/5 housekeeping controls). **No pooled-DepMap
computation was run in this refresh** (a search for `sims/*/data` directories in this worktree and in the main checkout
found only `sims/09-condensate-llps/data`, i.e. no cached DepMap expression table; a fresh download was out of scope for
a literature refresh — recorded as **NOT RUN**; a broader filesystem search for other DepMap copies was interrupted and
is **not** a claim that none exists). The checks below are therefore **literature-level**:

| Entry | What was checked | Result |
|---|---|---|
| Vitamin D deficiency correction / high-dose; dietary vitamin A / β-carotene harm; dietary butyrate *as a host exposure* | Does the claim depend on a tumour-expressed gene? | **No — host-level.** *Fusion-agnostic by construction.* **But** any statement about the tumour's **response** (VDR, RAR/RXR, CYP24A1/CYP26, BCO1-independent RA synthesis, HDAC dependence) is **tumour-intrinsic and unchecked** on either branch. |
| ATRA / RAR strategy class | Source lines | **Ewing EWS-FLI1+ (SK-ES-1)**, RMS PAX3-FOXO1, synovial SS18-SSX. **No CIC-DUX4 line and no fusion-unresolved model.** Read and write as an **Ewing / P1** claim. |
| Fenretinide | Source lines | **EWS-FLI1-dependent** (attenuated by knockdown; absent for EWS-ERG) → **fusion-confirmed only**; it should not be carried as applying to a fusion-unresolved or non-EWS-FLI1 tumour. |
| EZH2i/HDACi + RA | Source lines | PAX3-FOXO1 (RMS), SS18-SSX/PRAME (synovial), EWS-FLI1 (Ewing HDACi) → **fusion-confirmed only** in every source. |
| p300/CBPi–retinoid antagonism (FH-3) | — | Mechanistic, untested; **D1-branch-relevant by construction** (CIC-DUX4 recruits p300), unknown for D4. |

**Driver contingency stated plainly.** Under **D1** (cryptic CIC-DUX4, 0.311), the CIC-DUX4 program is p300/CBP-
dependent and the retinoid axis is unmeasured; under **D4** (phenocopy, 0.306) the relevant literature becomes that of
whichever entity it is (Ewing-like EWSR1-non-ETS, BCOR-altered, undifferentiated) — for which **no retinoid data were
found either** (PubMed query on retinoid/vitamin D/butyrate/differentiation therapy × BCOR/CCNB3/Ewing-like/small-round-
cell, 15 records, none relevant; the one retinoid/BCOR hit is a *BCOR-RARA fusion in APL*, a different disease). Nothing
here depends on the CIC-DUX4 junction sequence.

---

## 11. Forward Hypotheses (not yet in the literature; each with an explicit falsifier)

### [Forward Hypothesis 1] — Retinoid-induced "differentiation" and irreversible proliferative exit dissociate in the reservoir state
*Statement.* In a persister-enriched round-cell model, ATRA (and ATRA + HDACi) will induce differentiation markers
without suppressing proliferative **re-entry** after drug withdrawal, reproducing the rhabdomyosarcoma MRD result
(PMID 21755593); any reservoir response will require concentrations in the **bulk-line 5–10 µM range** (PMID 38785514),
not the **28.6–513 nM** pharmacologic range (PMID 12652617). *Mechanistic basis.* Arrest uncoupled from differentiation
in RMS; RA raising CD99 (the bulk marker) in SK-ES-1; closed RAREs in non-APL AML (PMID 43173910); a reversible-
epigenetic reservoir has no reason to be RARE-open. `Theoretical`.
*Design.* Derive a persister-enriched population from an Ewing line **and** from a CIC-DUX4 line (separately — ADR-0029),
by drug-tolerance selection with an alkylator exposure (agent and schedule to be declared in the protocol before the
run); define state by **CD44 / CD99 sorting** and a cycling reporter; treat with RA at **28 nM, 100 nM, 500
nM and 5 µM**, ± an HDACi; withdraw drug; quantify **cycling re-entry over a fixed washout** (EdU / reporter) and
**clonogenic recovery**. Free choices to declare *before* the run (ADR-0030): estimator = **median over biological
replicates per branch**; contrast = `log2((median_RA + 0.5)/(median_vehicle + 0.5))` on re-entry fraction (pseudocount
**0.5**, part of the statistic); thresholds anchored to the vehicle-treated fraction in the same sort; assay floor = the
EdU/reporter-negative gate set on an unlabelled control, and what is done at/below it stated up front.
*Falsifier.* Re-entry fraction after withdrawal is **reduced** by ≤500 nM RA in the persister-enriched fraction relative to
vehicle in both branches **and** the effect is larger in the enriched fraction than in the bulk-sorted fraction — that
would make Direction A of §2 the live reading. *Why untested.* No persister-enriched round-cell retinoid experiment was
found; established lines are CD99-high by selection.

### [Forward Hypothesis 2] — The retinoid / VDR axis is expressed and chromatin-open on the Ewing branch but absent or closed on the CIC-DUX4 branch, as ENPP3 and KMO were
*Statement.* *RARA, RARB, RXRA, VDR, CYP26A1, CYP24A1, PRAME* expression and RARE accessibility will place the **three
CIC-DUX4 lines below the Ewing median**, while a housekeeping control panel will not. *Mechanistic basis.* 7/7
lane-claimed round-cell genes placed all three CIC-DUX4 lines below the Ewing median (`protocol-v5.md` §1.1); a retinoid
axis claim computed on pooled lines would be an **Ewing / P1** claim. `Theoretical`.
*Design (analysis only; no new data required beyond public DepMap/primary expression).* **Adequacy gate first:** the
housekeeping panel (ACTB, GAPDH, RPL13A, TBP, PPIA) must **not** shift between branches; if it does, stop and report a
depth/QC block, not a result. Estimator: `median` per branch over the 24 Ewing and 3 CIC-DUX4 lines; contrast
`log2((med_Ewing + 0.5)/(med_CIC-DUX4 + 0.5))`; report **all three CIC-DUX4 values individually**; assay floor and the
treatment of values at/below it **copied verbatim from `sims/32-…/RESULTS.md`, not re-chosen**; n = 3 is a **direction**,
p = 3.4×10⁻⁴ is the attainable floor.
*Falsifier (pre-registered).* If **≥1 of the 3 CIC-DUX4 lines is at or above the Ewing median for at least half of the
panel**, the "branch-absence" reading is rejected for the retinoid/VDR axis. *Why untested.* The lane's branch-split
work has not included nuclear-receptor genes. *Status:* **NOT RUN** this session.

### [Forward Hypothesis 3] — A p300/CBP inhibitor and a retinoid antagonise each other on the CIC-DUX4 branch
*Statement.* In a CIC::DUX4 model, the retinoid-target transcriptional response (RARB, CYP26A1, CDKN1A) after ATRA is
**blunted** by a p300/CBP inhibitor, while the fusion-target collapse (ETV4) is unaffected by ATRA. *Mechanistic basis.*
RAR/RXR transcription uses p300/CBP as coactivators `[no direct citation; textbook coactivator biology]`; p300/CBP
inhibition collapses the CIC-DUX4 program and raises the class-I module in one in-silico lead (`protocol-v5.md` §0 row 6,
at 0.45, with the compositional caveat). `Mechanistic`.
*Design.* CIC::DUX4 line ± iP300w-class tool compound ± ATRA, RNA-seq with spike-ins to address the compositional-vs-
absolute problem flagged in v5; estimator and contrast declared as in FH-2.
*Falsifier.* The RA-induced target set is **not** reduced by p300/CBP inhibition (≥ vehicle-fold induction retained) — which
would make a retinoid + p300/CBPi pairing mechanistically compatible and worth testing as a combination. *Why untested.*
The two lines of work have not co-occurred in any model found.

### [Forward Hypothesis 4] — Butyrate's pro-metastatic effect extends to round-cell sarcoma lung colonisation
*Statement.* Butyrate at 0.1–1 mM increases migration and lung colonisation of Ewing and CIC-DUX4 lines via Wnt/β-catenin
as in osteosarcoma (PMID 40759300). `Theoretical` (P2 transfer). *Design.* Transwell migration and tail-vein colonisation,
with a β-catenin readout; branch-separated. *Falsifier.* No increase in migration or colonisation at any tested
concentration — which would limit the osteosarcoma signal to that lineage. *Why untested.* The osteosarcoma paper is from
2025 and no round-cell butyrate experiment was found.

---

## 12. What I Could Not Establish

1. **Any retinoid, vitamin D or butyrate effect in CIC-DUX4, or in any fusion-unresolved Ewing-like model.** Zero PubMed
   records (query, §0). Not searched: Europe PMC, bioRxiv/medRxiv full text, Cellosaurus.
2. **Whether the persister reservoir is retinoid- or VDR-responsive**, or whether its RAREs/VDREs are accessible. Not measured
   anywhere I could find; every cell-panel number is from the CD99-high bulk.
3. **RAR/RXR/VDR/CYP26/CYP24A1/PRAME expression on the CIC-DUX4 branch.** The ADR-0029 branch-split was **NOT RUN** (no
   cached DepMap table found under `sims/*/data`; download out of scope). The retinoid axis is therefore **unchecked**, not "fusion-
   agnostic".
4. **EMA/EU status of tretinoin.** The EMA page returned **HTTP 403**; no EU claim is made. `[VERIFY]`
5. **A pinned butyrate-alone plasma concentration.** ≈4 µM is an **upper bound derived by subtraction** from a total-SCFA
   figure; the Thai-cohort full text was not read.
6. **Concentrations in the Ewing butyrate/zoledronic-acid paper** (PMID 24316794) — not in the abstract.
7. **Adult ATRA peak plasma concentration** (June's ~1 µM source not re-retrieved) — `[VERIFY]`.
8. **SELECT's primary vitamin E result.** A recalled PMID was wrong on checking and is **not used**; SELECT enters only via
   its 2026 post-intervention paper (PMID 42581651).
9. **Whether the thymoquinone/black-cumin CYP3A4 conflict in the June file is real.** Not re-examined; `[VERIFY]`; belongs to V1.
10. **Month of publication for several 2026 items** (PMID 42581651, 41872253): inside 2026, relative to 2026-06-14 unresolved.
11. **Full text** for essentially every abstract-sourced claim here, except the Ewing-RA concentrations (full-text methods
    retrieved from PMC11119684). Per ADR-0020, claims wholly contained in an abstract are stated as such; any claim needing
    a figure, methods detail or supplement remains `[VERIFY]`.
12. **Red-team (ADR-0017).** *Disconfirm:* the strongest case for the strategy class is the neuroblastoma MRD RCT (§2);
    I could not find an equivalent in any sarcoma. *Alternative:* the RMS MRD null may reflect single-agent ATRA in
    immunodeficient mice, not the strategy class. *Flip-test:* if the reservoir were RARE-open and non-cycling, Direction A
    would dominate and the dietary-arm mismatch would become the only barrier — FH-1 is designed to detect exactly that.
    *Steer-audit:* the brief framed "permanent exit vs persister" as a two-direction question; the assembled evidence
    leans toward Direction B (markers ≠ exit; bulk-biased measurement) and I have stated that lean as a *reading of thin
    evidence*, not as a result.

---

## 13. Verification and tooling record (this run, 2026-12-26)

| Step | Outcome |
|---|---|
| `pubmed_fetch.py` (wide pools: retinoid × sarcoma [491], vitamin D × sarcoma [490], vitamin D RCT/meta [72], butyrate PK [498], butyrate × sarcoma [283], β-carotene × lung [484], differentiation × fusion sarcoma [219]; window pools since 2026/06/14 [35 / 119 / 498 / 46 / 61 / 26]; targeted `[uid]` fetches for ATBC, CARET, VITAL, APL-ATRA, neuroblastoma RCT) | **RAN.** Every PMID cited is from a record this run returned. Two recalled PMIDs (10441603, 21990453) were **wrong on checking and discarded**. |
| `research_models.py rank --rerank` | **RAN** on 5 pools (butyrate PK, retinoid × sarcoma, vitamin D RCT, β-carotene, differentiation × fusion sarcoma); outputs read as **reading order only**. Top of the retinoid pool was neuroblastoma-dominated (consistent with §2: the retinoid literature sits in neuroblastoma, not sarcoma). |
| `research_models.py entail` (16 claim/abstract pairs) | **RAN.** 14 entailment (0.71–0.996); **2 neutral re-read against the abstract** — β-carotene "regardless of tar or nicotine" (phrase present in the abstract's conclusion) and butyrate SaOS-2 "differentiated phenotype at 0.1–1 mM" (matches). **No contradiction returned.** Scores are triage; none clears a `[VERIFY]` tag. |
| `openmed_ner.py --team v3-differentiation` | **RAN** (exit 0); **all 52 entities recognised** (drugs 0.92–0.97; genes 0.78–0.95, lowest *CIC* 0.779, *RARA*/*PML-RARA* 0.855; disease 0.83–0.93). Grounding confirms names only — not facts, not tier. |
| ClinicalTrials.gov API v2 | **RAN**; results in §9. |
| openFDA label + drugsfda | **RAN**; results in §9. |
| EMA | **BLOCKED (HTTP 403)** — recorded as a block. |
| ADR-0029 branch-split (DepMap) | **NOT RUN** — no cached DepMap table found under `sims/*/data` (worktree or main checkout); out of scope; designed in FH-2. |

---

## 14. Bibliography — every PMID below was returned by `pubmed_fetch.py` in this run; every NCT by the CT.gov v2 API in this run

**Retinoid / differentiation:** 20929432 (ATRA & cancer, APL) · 38785514 (RA, Ewing SK-ES-1; = PMC11119684) · 17700534
(fenretinide, Ewing, EWS-FLI1/p38) · 32144381 (fenretinide, FP-RMS) · 21755593 (ATRA, RMS MRD xenograft) · 37858275
(EZH2i + RA, RMS; = PMC10588044) · 39550391 (EZH2i + ATRA, synovial sarcoma, PRAME) · 34654445 (class I HDAC, Ewing) ·
42962070 (tazemetostat + entinostat, GD2, Ewing/osteosarcoma) · 43173910 (HDACi + ATRA, non-APL AML) · 10519894
(13-cis-RA, high-risk neuroblastoma RCT) · 42940006 (13-cis-RA unanchored comparison, 2026) · 42978914 (ATRA solid-tumour
immunity review, 2026) · 42023600 (CYP26 and RA clearance review, 2026) · 12512741 (biological variation of retinoids,
n = 28) · 12652617 (ATRA PK in children with APL) · 8230282 (ATRA PK variability, ketoconazole) · 37864393
(isotretinoin and CYP2D6/CYP3A activity, n = 33; urinary 3HM/DX marker ratio increased, GMR 1.18 [1.03–1.35])

**Vitamin A / β-carotene / selenium:** 8127329 (ATBC) · 8602180 (CARET) · 29889248 (ATBC tar/nicotine) · 24338499 (ATBC
18-yr follow-up) · 42581651 (SELECT post-intervention, 2026) · 38307727 (antioxidant use, breast cancer cohort)

**Vitamin D:** 42545685 (SOLARIS) · 38913652 (ViDMe) · 40096917 (D-Health incidence) · 30415629 (VITAL) · 43014140
(UK-Biobank emulation) · 42417469 (preoperative D, colon TME) · 41872253 (VDR IHC osteosarcoma) · 25667508 (vitamin D in
sarcoma patients) · 39207640 (1,25(OH)₂D in sarcoma, real-world) · 37228489 (osteosarcoma VDR/SNAI2; = PMC10203545) ·
32955002 · 22042758 · 28125641 · 22550417 · 35710090 (calcitriol, sarcoma cells and RMS) · 35184385 · 35654576 (CYP3A4)
· 41427056 · 34519274 · 31967061 (calcitriol levels / hypercalcaemia case)

**Butyrate / SCFA:** 29363375 · 7531414 · 24316794 (butyrate, sarcoma cells) · 40759300 (osteosarcoma lung metastasis) ·
43098970 (pancreatic cancer, 2026; title only) · 38827233 · 40274191 · 40498116 · 42575284 (human SCFA)

**Trials (CT.gov v2, 2026-12-26):** `NCT07355855` · `NCT06528769` · `NCT02712905` · `NCT00217412` · `NCT04459156` and
`NCT05443828` (cited via their PubMed abstracts, registry records not separately queried)

**Regulatory (2026-12-26):** openFDA `drug/label.json` and `drug/drugsfda.json` (tretinoin, isotretinoin, calcitriol,
fenretinide); EMA — blocked, not read.
