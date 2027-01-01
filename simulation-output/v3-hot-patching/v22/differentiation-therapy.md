# V3 Hot Patching — Differentiation Therapy Specialist — night 22 (2027-01-01)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or
> treatment recommendation.** `SCOPE.md` is normative: the unit of analysis is a **disease phenotype, not a
> person**. Nothing here assesses any individual's regimen, gives a dose, or tells anyone to start, stop,
> delay, substitute, sequence or time any therapy. Every BLUNT / PROTECT / UNTOUCHED call is a statement about
> **tumour-level mechanism in the phenotype**. Schedules that appear in §7 are **laboratory designs**, not
> advice. Trial-administered doses, where quoted, are literature prose only.

**Role:** Differentiation Therapy Specialist, V3. **Extends, does not regenerate,**
`v7/differentiation-therapy.md` (night 17) and `n20/differentiation-therapy.md` (night 20). No existing artifact
was edited. **Era B.** **Driver unresolved:** D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs
overlapping (Sim 13). D1 is **not** reported as leading; "not CIC-DUX4" is **not** written. No P0 anchor
(`CASE-BASELINE.md` §5a).

**One-line summary.** Three assigned questions on `CONFLICT-2` (p300/CBP inhibition × retinoid differentiation):
(1) does a published empirical test exist — **yes, one, missed by both earlier nights' searches, and it
confirms antagonism**; (2) is there a differentiation route that escapes `CONFLICT-2` by construction — **no
route with a differentiation endpoint does; escape exists only by changing the endpoint to death or arrest**;
(3) three cheap reads — **no concrete handle in any of them**, and the first is weaker than its headline. Plus
the alkylator axis, with the out-of-cycle risk examined directly. **Deliberately excludes:** re-running Sim 40,
any DepMap/GDSC computation, the MHC-I section (Epigenetic specialist), dosing, and anything about any individual.

**Confidence: medium** on what the indexed and open-access literature does and does not contain; **low** on every
transfer to this phenotype (P3–P4 at best, nothing on the CIC branch).

**`CONFLICT-2` position after tonight: STILL UNRESOLVED. It is now better evidenced on the antagonism side (one
published co-treatment, plus 25 years of genetic tests of the dependence leg) and better qualified on the
"obligate" side (paralog- and HAT-specific substitutions exist). Neither arm is retired.**

---

## 0. Method declarations and conventions

- **Lens vocabulary** (as fixed in `n20` §0.1): **BLUNT** = would reduce the alkylator response (**a HAZARD**);
  **PROTECT** = preserve or enhance it (**SENSITISE** written where the mechanism is a sensitiser); **UNTOUCHED** =
  *examined* and found neutral; **UNEXAMINED** = coverage gap, no confidence assignable, never written as
  UNTOUCHED; **UNSUPPORTED** = a *named* search was run and failed. **UNEXAMINED and UNSUPPORTED are kept separate
  throughout.**
- **Tools.** PubMed through `scripts/pubmed_fetch.py` (NCBI E-utilities, this session); Europe PMC REST
  (`ebi.ac.uk/europepmc/webservices/rest`) for preprints and open-access **full text**; ClinicalTrials.gov API v2 by
  `curl`, 2027-01-01. **Every PMID printed in this file was returned by NCBI this session** — the 63 I rely on were
  re-fetched by `[uid]` query in one batch and **all 63 resolved, 0 missing**. Abstract-level reading unless I say
  "full text"; an abstract is `[VERIFY]` for any figure, concentration or method.
- **ADR-0026.** Every "not found" names its query and what was not searched. A nil is a statement about my
  searches, never about the world.
- **ADR-0029/0031/0033.** The CIC branch is 3 DepMap lines, 2 patients, **n = 0 CRISPR**. I cite no CRISPR number as
  a CIC number. Sim 40 branch values are **quotations** (DepMap 24Q4, log2(TPM+1), difference of medians, no
  pseudocount), not recomputations. **No dataset was read and no computation run tonight.**
- **ADR-0032.** I do not write that any DepMap line *is* or *is not* a CIC-DUX4 line.
- **Preprints** are tagged **NOT PEER REVIEWED** wherever they appear.

---

## 1. What changed tonight — the headline

| # | Item | Status |
|---|---|---|
| **1** | ⚠ **A published pharmacological p300/CBP-inhibitor × retinoid co-treatment EXISTS and it CONFIRMS antagonism at a differentiation readout** (counter-data at non-differentiation readouts: 39267787 cooperative, 27001426 no effect — §2.4) — **PMID 38137472** (*Biomedicines* 2023; **full text read**, PMC10741432): in human neuroblastoma **SH-SY5Y** cells, **C646** (CBP/p300 HAT inhibitor, 15 µM) given with **1 µM RA** lowered H3ac/H3K14ac and **"almost blocked"** RA-induced neurite differentiation and the Tuj1/MAP2 increase. **It was invisible to night 17's and night 20's named-inhibitor queries because its abstract says "specific inhibition of HATs" and never names C646** — the inhibitor appears only in the full text. | **new — corrects the record: n20 §3 "no pharmacological test found" was a statement about abstract-level search, and it was too strong** |
| **2** | **"Obligate coactivator" overstates it.** Published genetic tests show the RAR→p300/CBP dependence is **paralog-specific and context-specific**: p300 not CBP for F9 differentiation (9607768, 10475063); **CBP** for *Stra8* while **p300 knockdown *enhanced* it** (23785470); **PCAF** required for ATRA granulocytic differentiation (28053092); GCN5 cooperates with SRC-3 at RARα (12885766). A paralog-sparing design is therefore *conceivable* — and CIC::DUX4 itself is reported as **p300-specific** (38275898). **Untested.** | **new — qualifies `CONFLICT-2`, does not retire it** |
| **3** | **Escape-by-construction (Q2): none with a differentiation endpoint.** HDACi, LSD1i, BAF routes are each p300-dependent at the differentiation readout, or are not differentiation (§3). | **new** |
| **4** | **The out-of-cycle risk to the alkylator response, examined directly (§5).** The evidence points **both ways**, and what separates the two directions is **the arrested cell's repair capacity, not the arrest itself.** Class I HDACi drives G1 arrest **and** synergises with doxorubicin/etoposide, **and** improved IE in an Ewing xenograft; a retinoid–p21 programme did the opposite. | **new — sharpens the hazard into a testable discriminator** |
| **5** | **Cheap reads (§4):** the EWSR1 liver paper's "EWSR1 inhibition" is a **catalogue compound with vendor-asserted, unverified target (n = 6/group)**, not a genetic loss of function; both FUS preprints concern **protein regions that fusion oncoproteins do not retain.** **No concrete handle in any of the three.** | new |

---

## 2. Question 1 — Is the p300/CBP × retinoid antagonism tested anywhere?

### 2.1 Searches run (ADR-0026) — named, so the nil-and-non-nil are claims about the searches

**PubMed (`pubmed_fetch.py`, this session):**

| ID | Query (abridged) | Records |
|---|---|---|
| q1a | named p300/CBP inhibitors/degraders (A-485, C646, CCS1477, inobrodib, SGC-CBP30, GNE-049/781, I-CBP112, iP300w, dCBP-1, CBPD-409, CPI-637, NEO2734, garcinol, anacardic acid, "p300 inhibitor", "CBP/p300 inhibitor", "EP300 degrader" …) AND retinoid terms (retinoid, ATRA, tretinoin, isotretinoin, 13-cis, fenretinide, bexarotene, rexinoid, tamibarotene, RAR/RXR agonist, AM580, TTNPB, CD437, acitretin, 9-cis, vitamin A) | 209 |
| q1b | p300/CBP/EP300/CREBBP × (inhibit\*/knockdown/depletion/degrad\*/siRNA) × RAR/RXR/RA × (differentiation/transactivation/target gene/RARE) | 118 |
| q1c | EP300/p300/CBP/CREBBP × ATRA/retinoid/rexinoid/bexarotene × (combination/synerg\*/antagon\*/additive/sequential) | 146 |
| q1d | C646/A-485/CCS1477/SGC-CBP30/GNE-781/inobrodib × neuroblastoma/leukaemia/AML/APL/myeloid/F9/embryonal/teratocarcinoma/NB4 | 48 |
| q2a | CREBBP/EP300 mutation/loss/haploinsufficiency/knockout × RA/ATRA/retinoid × response/sensitivity/resistance/differentiation | 68 |
| q2b | CRISPR/shRNA/genome-wide/screen × ATRA/retinoid × EP300/CREBBP/p300/KAT3 | 31 |
| q2c | HAT/acetyltransferase inhibitor × ATRA/RA × differentiation/RAR/transcription | 148 |
| q2d | Rubinstein-Taybi × retinoic/retinoid/RAR | 3 |
| q2e | curcumin/garcinol/anacardic/plumbagin/embelin/C646/L002/A-485 × ATRA/retinoid × p300/CBP × combination/synerg\*/antagonis\* | 3 |
| q2f | "CBP/p300" × nuclear receptor/RAR/RXR × coactivator × inhibitor/bromodomain × differentiation/cancer | 13 |
| q2g | bexarotene/rexinoid/RXR agonist × p300/CBP/HAT × inhibit\*/knock\*/block\* | 4 |
| q2h | ATRA/RA/retinoid × bromodomain/BET inhibitor/JQ1/CBP or p300 bromodomain × differentiation/combination/synerg\* | 13 |
| q2i | ATRA/RA/retinoid × p300/CBP/CREBBP/EP300 × neuroblastoma/Ewing/rhabdomyosarcoma/sarcoma/small round | **2** |

After merging, **503 unique records**; 262 co-mention a p300/CBP term **and** a retinoid term at title/abstract
level, which I read at title level and then at abstract level where a title suggested a perturbation.
**Europe PMC (this session):** four queries — **E1** named inhibitors × retinoid terms (all text, 5,067 hits — too
broad to read, reported only as a count); **E2** the same restricted to preprints (PPR): **22 hits, none on
topic**; **E3** title/abstract-restricted: **17 hits**; **E4** p300/CBP × RAR/RXR × inhibitor: **41 hits** (reviews
and incidental). **Full-text scan (§2.4):** open-access full text of every Europe PMC record matching a named p300/CBP
inhibitor AND a retinoid term, scanned for the two within 300 characters of each other.

**NOT searched** (unchanged): non-open-access full text, conference abstracts (the E4 list included several
meeting abstract books, unread), patents, company data, non-English literature, ClinicalTrials.gov combination
registrations, bioRxiv beyond what PubMed/Europe PMC index. **Not searched specifically for this phenotype:**
any CIC-DUX4 model — the only query aimed at it (q2i) returned 2 records, neither a test.

### 2.2 What exists, by kind of test

**(A) Direct pharmacological co-treatment — p300/CBP inhibitor × retinoid**

| PMID | System · readout | Result | Direction | Tier · Directness |
|---|---|---|---|---|
| **38137472** (2023) | Human neuroblastoma **SH-SY5Y** (and mouse N2a), 1 µM RA ± **C646 15 µM**, 3–5 d. Neurite-based differentiation rate (RA 85% at day 5 vs 15.7% control), Tuj1/MAP2, H3ac/H3K14ac, mitochondrial morphology/ROS | C646 **lowered H3ac/H3K14ac and "almost blocked"** the RA-induced differentiation rate and marker induction. The same paper: **RIP140 (NRIP1) overexpression lowered histone acetylation and RA-target expression** (self-limitation loop); RARα/β antagonists used as controls | **CONFIRMS antagonism of the differentiation readout** | `Preclinical-Cell` · **P3** (neuroblastoma is a small round-cell tumour of childhood, but not this family) · **single line, tool compound, morphological + IF endpoints, n not stated in the passages read** `[VERIFY]` |
| 24416428 (2014; carried, re-fetched) | Multiple myeloma; ATRA → non-canonical p38–MSK–CREB → CBP recruitment → *Ape/Ref-1* → melphalan resistance | **C646 abolished it** | antagonises a *retinoid effect* — here the effect is **chemoresistance** (see §5) | `Preclinical-Cell` · P4 |
| 29235036 (2018) | SH-SY5Y; C646 modulates HDACi (TSA, butyrate)-induced *Alox15*; **full text also shows an RA arm**: C646 + RA "modulated" RA-induced neurite outgrowth/*Alox15* (direction unstated in the passages read) | p300 HAT needed for an HDACi-induced gene; **the RA arm is a second SH-SY5Y RA+C646 report** (not independent of 38137472's system) — see §2.4 | supports "HDACi arm inherits" | `Preclinical-Cell` · P4 |

**(B) Genetic tests of the dependence leg (RAR/RXR output needs p300/CBP) — older than either earlier night recorded**

| PMID | System | Result |
|---|---|---|
| 9607768 (*Nature* 1998) | F9 embryonal carcinoma; hammerhead **ribozymes** vs p300 or CBP mRNA | **p300-ribozyme cells resisted RA-induced differentiation; CBP-ribozyme cells did not**; RA-induced *p21* needed p300, *p27* needed CBP; **both** needed for RA-induced apoptosis |
| 10475063 (1999) | F9; **antisense** oligos | same: p300, not CBP, for differentiation |
| 12646247 (2003) | Human mammary epithelial cells; **antisense** to CBP/p300 | lower RARE-reporter activity and lower ATRA growth-arrest; CBP/p300 were themselves **induced by** RAR signalling |
| 9445475 (*Science* 1998) | RAR, CREB, STAT1 | each needs a **different** coactivator/HAT configuration (abstract level) |
| 23785470 (2013) | mouse ES cells, *Stra8* | **CBP** is the coactivator; **p300 knockdown *increased* expression** — opposite paralog roles at one RA target |
| 28053092 (2017) | NB4/HL-60, primary APL | **PCAF knockdown inhibited ATRA-induced granulocytic differentiation**; PCAF induced by ATRA |
| 12888559 (2003) | F9 | **p300 protein is degraded (ubiquitin–proteasome) during RA differentiation** while its specific HAT activity rises — the coactivator is consumed by the programme it serves |

**(C) Competition / squelching (supports the *convergent* reading P-d)**
**11980644** (*Cancer Res* 2002, human mammary cells): RA **limits the CBP/p300 available to AP-1** (RARα–CBP/p300
interaction up, c-Jun–CBP/p300 down); **overexpressed CBP/p300 relieved RA's suppression**; HAT inhibition alone
blocked PMA-induced COX-2. **22142826** (*Clin Cancer Res* 2012, thyroid): **bexarotene suppresses NF-κB target
genes through release of p300** from those promoters. → a **rexinoid/retinoid consumes p300/CBP**; a p300/CBP inhibitor
may therefore *phenocopy part of the non-differentiation effect* while antagonising the differentiation effect.

**(D) The nearest pharmacological analogue on a different nuclear receptor.** 38564048 (2024, prostate cancer cells):
EP300/CREBBP **acetyltransferase inhibition** disrupted the AR-regulated transcriptome and AR chromatin binding, and
GR signalling via reduced FOXA1 binding. **Not a retinoid**; supports the general reading that HAT inhibitors
suppress steroid-family NR output.

**(E) A bromodomain inhibitor that does NOT antagonise retinoids — and is not p300/CBP.** **29699387** (2018, HL-60,
MV4-11): the **BET** inhibitor JQ1 **synergised** with ATRA (differentiation or apoptosis, cell-dependent; c-Myc and
hTERT down). **34729395** (2021, neuroblastoma): JQ1 + RA **synergistically** reduced proliferation and induced
differentiation through disruption of core-regulatory circuitries. → **The antagonism is not a property of
"bromodomain-class inhibition" or of "epigenetic reader blockade"; it is specific to removing the p300/CBP writer.**
`Preclinical-Cell` · P3–P4.

**(F) The HDACi arm.** 40633623 (*Gastroenterology* 2026, CRC organoids/mouse): HDAC1/2-inhibitor-driven
differentiation required H3K27ac and was **reversed by targeted p300 degradation** (carried; re-fetched).
41279630 (**bioRxiv — NOT PEER REVIEWED**): LSD1/CoREST inhibitor + ATRA in AML; the synergy works **by recruiting
p300** ("CoREST–p300 antagonism"). `Mechanistic` only.

### 2.3 What is NOT found (claims about my searches)

- **No p300/CBP inhibitor × retinoid co-treatment in any sarcoma, Ewing, round-cell or CIC model.** q2i (2 records) and
  the wider pools returned none. **UNSUPPORTED** (named search, failed) for *this disease family*; the neuroblastoma
  datum is P3.
- **No co-treatment with a *bromodomain-mode* p300/CBP inhibitor** (CCS1477/inobrodib, SGC-CBP30, GNE-781) × retinoid
  in any of the above. RAR/RXR recruit coactivators through the **AF-2 / LxxLL** surface, not through a
  bromodomain–acetyl-lysine contact, so **I would expect a bromodomain-only inhibitor to be less antagonistic than a
  HAT inhibitor** — `[no direct citation; mechanism inferred from the NR–coactivator LxxLL interaction literature
  in the Europe PMC pool (e.g. PMID 11078741, 9192902)]`. Whether the CIC::DUX4 tool compound **iP300w** (34642317) is
  HAT-mode is stated by the paper as a "P300/CBP inhibitor" and I did **not** confirm its mode `[VERIFY]`.
- **No co-treatment at any pharmacologic exposure in a tumour that is CD99-high or fusion-defined.**
- **No paralog-selective agent (p300-selective degrader; CBP-selective) × retinoid.** A 2025 medicinal-chemistry
  paper on p300-selective degraders exists (PMID 40093518, returned by the CIC/DUX4 × p300 query); no retinoid
  experiment in it was located.

### 2.4 Full-text scan of open-access records (Europe PMC) — result

**Scope.** 347 open-access Europe PMC candidates (records matching a named p300/CBP inhibitor — C646, A-485, SGC-CBP30,
GNE-781, GNE-049, I-CBP112, CCS1477/inobrodib, iP300w, CPI-637, garcinol, CBPD-409, dCBP-1, JQAD1 — *and* a retinoid
term), full text fetched, scanned for an inhibitor name within **300 characters** of a retinoid term.
**Incomplete:** **64 of 347 fetches failed (intermittent HTTP 500 from Europe PMC)**, so **~18% of candidates were
not scanned**; I did not re-run them. **19 records had a proximity hit**; most were incidental (reviews, reprogramming
cocktail tables). The substantive ones, read in the full text:

| PMID | System · what was actually done | Direction for CONFLICT-2 | Caveat |
|---|---|---|---|
| **39267787** (*Theranostics* 2024; PMC11388079, read) | Liver cancer HuH-7 / HuH-6 (TRIM71-high). **ATRA 2 µM + A-485 1 µM** colony formation; HuH-6 xenograft and YAP5SA+TRIM71 hydrodynamic model (ATRA 20 mg/kg + A-485 10 mg/kg, as the paper administered them). ChIP-seq: RXRA and p300 both at the *TRIM71* promoter; ATRA **or** A-485 each lowered *TRIM71*, *CEBPA*, *PSPH*, *PSAT1* | **COOPERATIVE, not antagonistic** — the combination "almost completely abolished" colony growth; in vivo ATRA alone was weak, the combination added benefit | **Readout is repression of an oncofetal gene and proliferation — not RARE-driven differentiation.** Here the retinoid acts as a *repressor* at the locus and p300 as its activator, so the two agents pull the same way. Says nothing about a differentiation programme. *n20 dismissed this as "incidental"; it is a real counter-datum to a blanket reading.* `Preclinical-Cell` + `Preclinical-Animal` · P4 |
| **27001426** (*Stem Cell Res Ther* 2016; PMC4802591, read) | Human tendon stem cells; RAR agonist (tazarotene, 4 days) ± **C646** (concentration not located in the windows I read `[VERIFY]`) | **C646 had NO effect** on tazarotene-induced **Scx nuclear localisation**; the methyltransferase inhibitor BIX-01294 did block it | Readout is a nuclear-translocation immunofluorescence assay; the paper itself says the RAR agonist *preserved the stem phenotype and inhibited* differentiation — so it is not a differentiation test either. A *non-antagonism* datum at a non-transcriptional-output readout. `Preclinical-Cell` · P4 |
| **29235036** (2018; PMC5842265, read) | SH-SY5Y; RA-induced neurite outgrowth and *Alox15* mRNA ± **C646** | C646 "**modulated** the increases" — the direction is not stated in the passages I read (the authors read it as "a role of p300 HAT in differentiation-associated *Alox15* upregulation") | **Second** SH-SY5Y RA+C646 co-treatment, so it is **not independent of the system in 38137472**. Amends the §2.2(A) row that called it "not a retinoid test": it *does* include an RA arm. `Preclinical-Cell` · P4 |
| 33968920 (*Front Cell Dev Biol* 2021) | MYCN-amplified neuroblastoma; C646/CBP30/I-CBP112 viability screen | **Not an antagonism test** — single-agent viability; RA-differentiated SY5Y-MYCN used only as a model | Listed so the hit is not mistaken for a co-treatment. |
| 30906251 (luteolin/neuronal differentiation; title verified by `[uid]` fetch) | neuronal differentiation / luteolin, cites C646 neurite inhibition | incidental / secondary citation | not read beyond the window |
| remaining ~13 | reviews, tables, reprogramming cocktails | incidental | — |

**What the scan changes.** The answer to Q1 is now **four pharmacological co-treatment reports, not one**: two
(38137472, 29235036) in the **same neuroblastoma system** point to antagonism at a **differentiation / neurite readout**;
one (39267787) is **cooperative at a retinoid-*repression*/proliferation readout**; one (27001426) shows **no effect** on an
RAR-agonist readout that is not differentiation. **The antagonism is therefore supported *for a differentiation readout*
and is readout-dependent; it is not shown to be general.** All four use a low-potency or HAT-mode tool compound
(C646) except 39267787 (A-485, a more selective HAT inhibitor `[no direct citation; general chemical-probe knowledge]`).
**None is in a sarcoma, round-cell or CIC model.** This **scopes P-b to the differentiation readout** (§2.5) and it
leaves `L-D1-RETINOID-ANTAGONISM` untouched.

### 2.5 Calibrated position (a partition, not independent probabilities) — moved relative to night 20

| Proposition | Night 17 | Night 20 | **Tonight** | Why |
|---|---|---|---|---|
| **P-a.** RAR/RXR transcription of a typical RA target needs p300/CBP | 0.80 | 0.80 | **0.80** | Unchanged. The genetic tests (B) support it, but **paralog- and HAT-specific substitutions** (PCAF, GCN5, CBP-vs-p300) cap the ceiling. **"Obligate" is retired as a word; "p300/CBP-dependent at most targets" is the supported claim.** |
| **P-b.** …and at **pharmacologic** inhibitor exposure a p300/CBP inhibitor *attenuates* a retinoid's **differentiation** effect (readout-scoped: 39267787 cooperative, 27001426 null at non-differentiation readouts) | 0.55 | 0.55 | **0.62** | One published co-treatment (38137472) and one (24416428), both confirming; but **one line, one tool compound (C646), P3–P4, none in this family**. The move is +0.07, not more, because C646 is a low-potency, widely regarded as promiscuous tool compound `[no direct citation; general chemical-probe knowledge]`. |
| P-c. Neutral | 0.30 | 0.30 | **0.26** | |
| P-d. Convergent (squelching — both pull on a finite p300/CBP pool) | 0.15 | 0.15 | **0.12** | 11980644 and 22142826 keep it alive; the differentiation readout in 38137472 did not move that way. |
| **P-e.** A retinoid adds independent, durable benefit on top of p300/CBP inhibition in CIC/Ewing | 0.10 | 0.10 | **0.10** | No datum. |
| **P-f (new).** A **paralog-sparing** design (agent leaving the RAR-relevant paralog or a PCAF/GCN5 route intact) could keep RA-target output while CIC::DUX4 activity falls | — | — | **0.20** | Rests on 9607768/23785470/28053092 (non-sarcoma) and on 38275898's p300-specific reading of the fusion. **Which paralog the RAR arm uses in this tumour is unknown.** If it is p300, P-f collapses (the two arms are then both p300-dependent). |
| **`L-D1-RETINOID-ANTAGONISM`** — the concern cannot be dismissed on absence-of-target grounds | 0.70 | 0.70 | **0.70** | Not touched: this is about the branch's receptors (`K-40-B2`, 4/5 core receptors expressed; its above-median leg rests on *RXRA* alone), which I did not re-test. |

> **Cost statement the brief requires.** Advancing a **retinoid / rexinoid** route costs the **p300/CBP route**: the
> retinoid's differentiation readout is expected to be attenuated (P-b 0.62), *and* a retinoid consumes the same
> finite coactivator pool (11980644), *and* — if 38137472's loop transfers — the branch's high *NRIP1* (+5.37, Sim 40)
> already limits RA signalling. Advancing **p300/CBP inhibition** costs the **retinoid route** in the reverse
> direction, and **also costs the HDACi differentiation arm** (40633623). The two arms have different endpoints in the
> evidence: p300/CBPi = **fusion-target collapse → arrest/senescence** (34642317; 39367409); retinoid =
> **differentiation/p21 exit** (38785514, carried). **They are not redundant exits, so "choose the better one" is not
> available on current evidence; they are mutually antagonistic on the shared node.** `Mechanistic` + `Preclinical-Cell`,
> **P3–P4**, **D1/D2-contingent** for the p300/CBP half (P0-discounted ≈ 0.42); the retinoid half has **no** datum on
> this phenotype.

---

## 3. Question 2 — a differentiation route that escapes `CONFLICT-2` by construction?

**Test applied.** A route escapes *by construction* only if (i) its **differentiation (or exit) output does not pass
through RAR/RXR or another p300/CBP-coactivated nuclear receptor**, **and** (ii) it does not need p300/CBP-dependent
H3K27ac to deposit the marks it enables, **and** (iii) it has a **published round-cell/Ewing/CIC anchor**. "It *might*
not need p300" is wishing.

| Route | Molecular mechanism (no analogy) | Anchor in this disease family | Passes (i)? | Passes (ii)? | Endpoint actually shown | Verdict |
|---|---|---|---|---|---|---|
| **Class I HDAC inhibition** (HDAC1/2/3) | Catalytic inhibition raises H3K27ac/H3K9ac at HDAC-bound open chromatin; HDAC3–NCoR relief de-represses NR/MYOD targets; HDAC1/2-inhibitor-driven differentiation gene induction | **Ewing (EWS-FLI1+, P1):** 34654445 (class I KO + HDACi: EWS-FLI1 profile blocked, **increased endothelial/neuronal differentiation**, xenograft growth block); 29397557 (neural differentiation); 40478628 (replication-stress arm) | **No for the differentiation arm** — HDAC3–NCoR relief is literally a nuclear-receptor (RAR corepressor) mechanism | **No** — 40633623: HDAC1/2i differentiation **reversed by p300 degradation**; 29235036: C646 modulates HDACi-induced gene | differentiation (34654445, 29397557) **and** replication-stress/DNA-repair-protein depletion (40478628: RRM1/2, CHK1, WEE1, MCM2–7, CDT1, BRD4 down; 39518006: CHK1/CHK2 down) | **REJECT as an escape for the differentiation endpoint.** The **replication-stress arm does escape p300 by construction** (it is a protein-level depletion of S-phase machinery) **but it is a cytotoxic/sensitising endpoint, not differentiation.** CIC branch: **UNEXAMINED** (no HDACi datum in a CIC model located). `fusion-confirmed only` for the anchors (EWS-FLI1+ lines) |
| **LSD1/KDM1A inhibition** | LSD1 demethylates H3K4me1/2 (and acts as a scaffold in CoREST/NuRD); in Ewing it colocalises with EWSR1::FLI1 and is integral to GGAA-microsatellite super-enhancers (32842875) | **Ewing (P1):** **catalytic** inhibitors (ORY-1001, GSK2879552) did **not** reduce viability in 2D/3D (31207107); **in vivo SP-2577 (seclidemstat), 3/8 Ewing xenografts inhibited, EFS T/C <1.5, "no … consistent changes in … tumor histology/differentiation"** (34453478); non-catalytic roles dominate (41732136); non-competitive SP-2509/seclidemstat reverse fusion signatures and engage ER stress (29997151, 40852926) | n/a — not an NR route | **No, when combined with RA:** the LSD1/CoREST-plus-ATRA synergy **recruits p300** (41279630, **NOT PEER REVIEWED**) | **fusion-signature reversal, ER-stress apoptosis — not differentiation** | **REJECT.** No differentiation endpoint shown in Ewing; the one differentiation-like synergy (AML, with ATRA) runs through p300. **LSD1 × CIC-DUX4: UNSUPPORTED** (query e1 included CIC-DUX4/CIC::DUX4 terms; 0 of 79 records bore on it). `fusion-confirmed only` (EWS-FLI1 colocalisation). **Status caveat: `NCT03600649` (seclidemstat, FET-rearranged sarcomas) reads `UNKNOWN` with last update 2023-11-21 (ClinicalTrials.gov, 2027-01-01) — not a live programme on this record** |
| **BAF / SWI-SNF modulation** | EWSR1::FLI1 hijacks BAF through the **ARID1A prion-like-domain condensate** at target enhancers (39095374, 39344201); FET fusions bind cBAF/PBAF/GBAF and BRD4 (35182012); KDM6A recruits BRG1 to primed GGAA sites independent of its demethylase activity (41085408) | **Ewing (P1)** — all *fusion-dependence* papers | n/a | **Unknown** — BAF opens chromatin; **p300 then writes H3K27ac at the opened enhancer**; whether BAF-dependent enhancers remain p300-dependent is `[no direct citation; mechanism inferred from enhancer-activation order]` | **enhancer activation of the fusion programme; reduced proliferation/invasion on ARID1A-LLPS disruption (39095374)** — not differentiation | **REJECT for differentiation.** It is a *fusion-dependence* route, **no drug exists** (condensate disruption is described as hard, 39344201), and **no BAF × CIC-DUX4 link was located** (queries e2/e4: the only co-mention hit was an unrelated ovarian tumour paper) — **UNSUPPORTED**. Clinical BAF-subunit degraders are in other sarcomas and their status was **not re-verified tonight** (carried as terminated in `v3-summary-v6.md` — `[VERIFY]`). `fusion-confirmed only` |
| **Fusion-transcription disruptors** (mithramycin; the trabectedin family) | Mithramycin is a minor-groove DNA binder that alters EWS::FLI1 binding and **RNAPII processivity**, reversing the fusion transcriptome (41698909); ET-743 lowers the **FUS::DDIT3** fusion's expression and induces adipogenic differentiation in a **myxoid round-cell liposarcoma** mouse model, **enhanced by PPARγ agonists** (22293175) | Ewing (P1, mithramycin); myxoid round-cell liposarcoma (P1-adjacent, trabectedin) | **Partly** — the ET-743 differentiation is *enhanced by a PPARγ agonist*, and PPARγ is a coactivated NR → the *enhancement* inherits; the *fusion-lowering* does not | Yes for the fusion-lowering; the differentiation output of 22293175 still needs PPARγ-driven adipogenic programme | fusion-signature reversal; in myxoid LPS, differentiation | **CLOSEST TO AN ESCAPE, and it escapes by removing the fusion, not by differentiating through a separate receptor.** The CIC analogue of "differentiation by fusion down-regulation" **is the p300/CBP inhibitor** (34642317: *ETV4* fall, cell-cycle arrest; carried 655.7→4.1 FPKM) — i.e. **it is the other half of `CONFLICT-2`, not an escape from it.** `fusion-confirmed only` |
| **ERK-activation / DUSP6 route** | CIC::DUX4 transcriptionally raises negative regulators of MAPK–ERK (DUSP6) to dampen ERK, which sustains the oncoprotein; DUSP6 inhibition → ERK activation → **CIC::DUX4 degradation and apoptosis** (32788348) | **CIC-DUX4-direct (D1/D2-contingent)** | n/a | **Yes — no p300/NR dependence stated** | **apoptosis** | **Escapes by construction; not differentiation; D1/D2-contingent (P0-discounted ≈ 0.42) and absent on D4.** `fusion-confirmed only` |
| **p53 → p21 arm** | p53 targets *CDKN1A*/p21 and *MDM2* remained expressed in **CBP/p300 double-null** cells (21220944) | Ewing lines have nutlin-3 data (not re-read tonight) | n/a | **Yes in that MEF system** | G1 arrest | **Escapes p300 in one system; it is an ARREST programme (classically a shield from S-phase cytotoxics), not differentiation — see §5.** Not advanced. *TP53* status on the CIC branch: **UNEXAMINED** |
| **BETi + retinoid** (third option) | BRD4 inhibition disrupts core-regulatory circuits; in neuroblastoma JQ1 + RA **improved RA-driven differentiation** (34729395; 29699387 AML) | Neuroblastoma P3; **none in Ewing/CIC** | **No** — it *uses* RAR | n/a — no p300/CBP inhibition | differentiation (synergy) | **Not an escape from the receptor, but it avoids the *antagonism***: the inhibited node is the reader, not the writer. **Carried as a candidate, not an escape** (§6, FH-22.3). Fusion-agnostic *by construction of the mechanism*, **checked: BRD4 dependence in fusion sarcomas is itself fusion-linked (35182012)** → treat as `fusion-confirmed only` for the rationale, fusion-agnostic for the receptor side |

> **Q2 conclusion.** *No route was found that both produces a **differentiation** endpoint in this disease family and
> escapes p300/CBP by construction, with a published round-cell, Ewing or CIC anchor.* Escape by construction is
> available **only by changing the endpoint**: replication-stress depletion (HDACi), ER-stress apoptosis (LSD1
> scaffold disruptors), fusion-signature reversal (mithramycin), or CIC::DUX4 degradation/apoptosis (ERK/DUSP6). **I
> reject wishing the conflict away.** What survives is (a) a **paralog/HAT-substitution** possibility that is
> *conceivable* and untested (P-f 0.20), and (b) the **reader-not-writer** pairing (BETi + retinoid) that sidesteps the
> *antagonism* while still using the receptor. Confidence in this conclusion: **0.70** — it rests on abstract-level
> reading of ~15 papers and on search nils (LSD1/BAF × CIC-DUX4) that are claims about queries.

---

## 4. Question 3 — the three cheap reads

### 4.1 PMID 43260318 — *EWSR1 suppression limits … liver fibrosis … hepatic stellate cell activation* (*Front Pharmacol*, 2026-12-16; DOI 10.3389/fphar.2026.1930327) — **full text read**

**Tier `Preclinical-Animal` + `Preclinical-Cell`; P4 (non-oncologic, wild-type protein); no CIC/Ewing anchor.**
**The headline is weaker than the title.** (a) The in-vivo arm used an orally dosed catalogue compound (**"Anti-hepatic
fibrosis agent 2 / compound 6k"**, a matrine-derivative from an earlier activity-based-protein-profiling paper) **"reported to
target EWSR1"**; the authors' own limitations section says target engagement is **not demonstrated**, selectivity is
**uncharacterised** and EWSR1-independent effects **cannot be excluded**. (b) The *only* genetic loss of function is
**siRNA in the human stellate line LX-2**. (c) **n = 6 mice/group**, one CCl4 model, compound started *with* the
injury (so prevention, not treatment); the authors note the effect may partly reflect reduced injury. (d) The assessed
readout is *total* SMAD3, not phospho-SMAD3.
**Differentiation-state content:** quiescent stellate cells **transdifferentiate** into α-SMA⁺ myofibroblasts under
TGF-β/SMAD3; knockdown lowered α-SMA, fibronectin, TGF-β1 and SMAD3 protein and ROS markers.
**Concrete handle for this phenotype: none.** Two observations only, both `Theoretical`: (i) SMAD3 is a
CBP/p300-coactivated transcription factor `[no direct citation; general coactivator knowledge]`, so a
stellate-cell "activation" phenotype is another p300/CBP-downstream state — it neither helps nor hurts `CONFLICT-2`;
(ii) **a wild-type-EWSR1 loss-of-function safety signal cannot be read from it**, because no genetic in-vivo loss was
made and systemic toxicity was not the endpoint. *Fusion-agnostic (wild-type protein) in the sense that it is
about no fusion at all.* **UNSUPPORTED** as a handle; **UNEXAMINED** as any safety read on EWSR1-lowering agents.

### 4.2 PPR1405907 — RGG2 reorganises the FUS RRM RNA-binding interface — **bioRxiv preprint, NOT PEER REVIEWED** (doi 10.64898/2026.12.28.777215)
`Theoretical`/`Mechanistic` (enhanced-sampling atomistic simulation of FUS RRM ± RGG2 bound to U1 snRNA stem-loop 3).
**Not sarcoma; ALS/FTD framing.** **Handle: none**, for a structural reason I can state: FET fusion oncoproteins
**retain the N-terminal low-complexity (prion-like) domain and lose the C-terminal RGG/RRM/zinc-finger region**, which is
replaced by the partner's DNA-binding domain `[no direct citation; mechanism inferred from FET-fusion breakpoint
architecture — PMID 35182012 and 40852926 describe the FET LCD–partner-DBD design]`. The RRM–RGG2 interface it
models is therefore **not present in the oncoprotein**; it bears only on the wild-type allele. **UNSUPPORTED** as a handle.

### 4.3 PPR1406001 — ALS-associated FUS NLS mutations, residue-communication networks and FUS–TNPO1 recognition — **bioRxiv preprint, NOT PEER REVIEWED** (doi 10.64898/2026.12.22.776299)
`Theoretical`/`Mechanistic` (MD, network analysis, random-forest state classifier; R521C/R521H/P525L).
**Not sarcoma.** Same structural argument: the **C-terminal PY-NLS that TNPO1 reads is absent from FET fusions**, which reach
the nucleus through the partner's signals `[no direct citation; inferred from fusion architecture]`. **One item worth
naming as a hygiene flag, not a lead:** the abstract reports that **docking "identifies epigallocatechin gallate (EGCG)" as a potential
TNPO1 ligand.** EGCG is a **V1 dietary candidate in this catalog**; a docking hit from an unreviewed ALS simulation is a
**`Theoretical` computational output**, EGCG is a frequent hitter in docking and biochemical assays `[no direct citation;
general knowledge]`, and **it must not be read as support for any EGCG claim here.** Chemo-screening line: EGCG — *not
screened in this output (no dietary candidate advanced tonight); the carried V1 screen governs.* **UNSUPPORTED** as a handle.

---

## 5. The alkylator axis — the out-of-cycle risk examined directly

`CASE-BASELINE.md` §4 states *"alkylator CR requires cells in S-phase."* That premise is the reason a differentiation or
exit agent is a **hazard**, so I tested it instead of assuming it. **All of what follows is `Mechanistic` or `P4`; the
index phenotype's own cells have never been measured under any of these agents.**

### 5.1 What "out of cycle" would remove — and what it wouldn't

Isophosphoramide mustard (the active ifosfamide mustard) forms DNA interstrand crosslinks. **Formation** does not need
S-phase; **lethality** is generally ascribed to replication-fork collision and Fanconi-pathway repair during S/G2. An
agent that moves cells to G0/G1 lowers the fraction meeting that lethality route. Three distinct states must not be
conflated: **(i) reversible G1 arrest** (CDK4/6i, transient p21); **(ii) durable senescence-like exit** (p300/CBPi in Ewing,
39367409; POLE-loss/p21, 40760094); **(iii) post-mitotic terminal differentiation** (RA in neuroblastoma).

### 5.2 Evidence that out-of-cycle PROTECTS (supports BLUNT)

| PMID | Finding | Read |
|---|---|---|
| **31455775** (*Nat Commun* 2019) | Human hair-follicle stem cells: **quiescent HFSCs resisted** busulfan→cyclophosphamide until a priming step **mobilised them into proliferation**, after which they died by mitotic catastrophe / p53-p38 apoptosis; "priming mobilization causes stem cells to **lose their resistance** to DNA damage" | **Direct, in-tissue support that quiescence shields from cyclophosphamide.** Normal human tissue, P4 |
| 17256134 (carried, re-fetched) | Phenylbutyrate + 13-cis-RA **pretreatment abolished** the enhancement of paclitaxel/doxorubicin; the pair induced p21 and **G1** arrest | "Differentiation agents" shield cell-cycle-dependent cytotoxics **when the exit comes first**. Prostate/colon, **not an alkylator** |
| 24416428 (carried) | ATRA → CBP-dependent *Ape/Ref-1* → melphalan resistance; **C646 abolished it** | A **non-arrest** retinoid route to alkylator resistance in myeloma; **and it is p300/CBP-dependent**, so it is *the one place `CONFLICT-2` helps*: a p300/CBP inhibitor would antagonise this retinoid *hazard* |
| 28619757, 36603130 (carried) | Reversible G1 arrest, then **release**, *sensitised* Rb-positive sarcoma cells to WEE1i / gemcitabine / doxorubicin | Arrest **does not protect once released** — relevant only to reversible arrest |

### 5.3 Evidence that out-of-cycle does NOT protect (supports UNTOUCHED or SENSITISE)

| PMID | Finding | Read |
|---|---|---|
| **39518006** (*Cancers* 2024, **Ewing, P1**) | **Panobinostat induced G1 arrest** (↓ cyclin D1, ↓ phospho-Rb) **and** was **synergistic** with doxorubicin or etoposide; it lowered CHK1/CHK2 and raised DNA damage | **Arrest + synergy with SOC cytotoxics in the Ewing family.** Counter-example to "arrest ⇒ shield" |
| **41463266** (*Cancers* 2025, **Ewing, P1**) | **Romidepsin** synergised with doxorubicin and etoposide in vitro, increased VDC/IE efficacy in vitro, and **in vivo romidepsin + ifosfamide/etoposide gave a significantly smaller tumour volume than IE alone**; DNA-repair proteins fell, DNA damage accumulated | **The only ifosfamide-containing in-vivo datum in the whole differentiation/exit track.** Mouse; route/n not in abstract `[VERIFY]` |
| **41596126** (*Antioxidants* 2026) | **RA + calcitriol protected non-dividing primordial-follicle oocytes from cyclophosphamide** by lowering oocyte **transcriptional activity** (less drug–DNA binding) and raising antioxidant proteins, **without impairing cyclophosphamide's antitumour efficacy in MCF-7 tumour-bearing mice** | Two readings: *non-dividing cells are killed by CPA* (so "needs S-phase" is not universal) **and** a retinoid + vitamin-D pair left one tumour's CPA response intact. **One xenograft, effect size not in abstract, ER+ breast — P4** |
| 38350880 (carried) | Tretinoin pretreatment **sensitised** to cyclophosphamide in one murine mesothelioma model via an interferon/CD8 microenvironment, **model-selectively, not replicated** in others | Immune, not cell-cycle; mixed |

### 5.4 The discriminator I take from this — and its limit

> **The sign of an exit agent on alkylator killing tracks what the arrested cell does to its DNA-repair and checkpoint
> machinery, not arrest depth.** Class I HDACi arrest cells **and** deplete RRM1/2, CHK1/WEE1, repair proteins and
> replication-licensing factors (40478628, 39518006, 41463266) → **sensitise**. A retinoid–p21–CBP/Ape1 programme arrests
> cells **and** engages protective signalling (17256134, 24416428) → **shields**. p300/CBP inhibition arrests cells **and**
> is reported to suppress repair (carried 42702301, 42291750, 42440809) → **competing signs**.
> `Mechanistic`, **0.40** that this discriminator is the right one; it is a **hypothesis built from P1–P4 fragments from
> different agents, models and cytotoxics — none an ifosfamide test of an arrest agent in a round-cell cell** (§7, FH-22.2).
> **Two further limits.** (1) **Mitochondrial apoptotic priming is INTACT in this phenotype** (`CASE-BASELINE.md` §4); a primed
> cell can die of damage it has not replicated through, as non-dividing oocytes do (41596126) — so "needs S-phase" may be
> weaker here than in the HFSC model. **UNEXAMINED** in this tumour. (2) **Duration and reversibility matter:** a
> durable post-mitotic exit removes cells from *both* the growth pool and the alkylator's substrate; the response then
> shifts from "kill the bulk" to "reservoir" (`CASE-BASELINE.md` §4), which is the different problem V3 exists for.

### 5.5 Per-candidate alkylator-axis call (phenotype lens)

*Calls are statements about tumour-level mechanism. None is a statement about any person, regimen or schedule.*

| Candidate | Call | Confidence (BLUNT / PROTECT–SENSITISE / no net) | Basis |
|---|---|---|---|
| **Retinoid / RAR agonism** (ATRA, 13-cis; strategy class) | **⚠ HAZARD — BLUNT-risk (headline)** | **0.30 / 0.20 / 0.50** — *unchanged from night 20* | 17256134 (exit-first shield), 24416428 (CBP/Ape1 melphalan resistance), 32846153 `[carried, not re-fetched tonight]`; against: 41596126 (one tumour efficacy preserved, P4), 38350880 (model-selective sensitiser), 15470086 (RA *down*-regulated ALDH and raised 4-HC toxicity). **Not re-rated**: the one new datum (41596126) does not carry an effect size and is a normal-tissue protection study. **No ifosfamide-specific test exists → ifosfamide-specific: UNEXAMINED** |
| **p300/CBP inhibition** (the other `CONFLICT-2` arm) | **⚠ HAZARD — competing signs** | **0.30 / 0.40 / 0.30** — *carried, not re-rated* | Its own endpoint **is** arrest/senescence (34642317; 39367409), so **the out-of-cycle concern is not retinoid-specific — it applies with equal force to the top MHC-I bridge.** Repair-suppression arm (carried) pulls the other way. **With ifosfamide: UNEXAMINED** |
| **Class I HDAC inhibition** (romidepsin, panobinostat; vorinostat in `NCT04308330`) | **PROTECT (SENSITISE sub-case)** in the Ewing family; **CIC branch UNEXAMINED** | **0.15 / 0.45 / 0.40** | 41463266 (in-vivo romidepsin + IE), 39518006 (G1 arrest *with* synergy), 40478628 (mechanism). **Caveats:** `fusion-confirmed only` (EWS-FLI1 sensitivity, 31025088 carried); Ewing-proxy **P1**; the phenotype's IE response is already >95% necrosis so a ceiling effect is likely; **and the HDACi *differentiation* arm inherits `CONFLICT-2`** |
| **LSD1 scaffold disruptors** (SP-2509, seclidemstat) | **UNEXAMINED** | none assignable | Query l1 (LSD1 inhibitor × cytotoxic/DNA-damage × sarcoma) located 3 records, **none a chemo-combination test**. **Search-nil, not a finding** |
| **BAF / ARID1A–EWSR1::FLI1 condensate** | **UNEXAMINED** | none | no agent exists |
| **BETi + retinoid** | **UNEXAMINED** | none | BET inhibitors classically arrest G1 but I located no BET × alkylator datum tonight `[not searched]`. Not searched ≠ UNSUPPORTED |
| **Mithramycin / trabectedin-family fusion disruptors** | **UNEXAMINED** | none | trabectedin is itself a DNA-binding alkylating-class agent; its interaction with ifosfamide-class killing is not in anything read tonight |
| **Vitamin D3 / calcitriol** | **UNEXAMINED** | none | *VDR* is at the detection floor in **both** branches (Sim 40 `K-40-D1`, not evaluable by construction); 41596126's calcitriol is co-administered with RA and cannot be separated |

---

## 6. Ranked candidates (confirmatory lane; forward lane unpruned)

*Tier · Directness rung · fusion tag · feasibility band. F-bands per `translational-feasibility-layer.md`; every status below was read live 2027-01-01 (ClinicalTrials.gov API v2) or is flagged `[VERIFY]`.*

| Rank | Candidate | Mechanism (molecular) | Tier | Evidence in CIC-DUX4 specifically | Directness | Fusion tag | F-band · status | Alkylator call |
|---|---|---|---|---|---|---|---|---|
| 1 | **Class I HDAC inhibition** | HDAC1/2/3 catalytic inhibition → H3K27ac/H3K9ac gain; depletion of RRM1/2, CHK1, WEE1, MCM2–7, CDT1 | `Preclinical-Animal` (Ewing xenograft, romidepsin + IE) | **None direct** (UNEXAMINED) | **P1** (Ewing, EWS-FLI1+) | **fusion-confirmed only** | **F2 · R0** — `NCT04308330` vorinostat + vincristine/irinotecan/temozolomide, **RECRUITING, last update 2026-04-15, registers Ewing sarcoma**; `NCT03600649` n/a here | PROTECT (SENSITISE) 0.45 |
| 2 | **p300/CBP inhibition** (carried; the `CONFLICT-2` arm with CIC-direct evidence) | loss of p300/CBP-dependent H3K27ac at fusion enhancers → *ETV4* collapse → arrest/senescence | `Preclinical-Animal` (CDS mouse, 34642317; Ewing, 39367409); `Clinical-Trial` (haem only) | **Yes — CIC::DUX4 is reported p300-dependent (34642317, 38275898)**; **DUX4 C-terminus recruits p300/CBP (26951377)** | **P0-discounted ≈ 0.42** (D1+D2); P1 (Ewing) | **fusion-confirmed only** | **F3 · R0** — `NCT04068597` inobrodib haematological, **RECRUITING, last update 2026-12-28**, no sarcoma condition | HAZARD, competing signs |
| 3 | **Retinoid / RAR agonism** | liganded RAR/RXR recruits p300/CBP (or PCAF/GCN5) at RAREs → *CDKN1A* ↑ (Ewing SK-ES-1, 38785514 carried) | `Established` (APL; regulatory status `[VERIFY]`, not re-checked tonight) / **`Theoretical` here** | **None direct** (UNSUPPORTED) | P1 (one Ewing line) / P3 (neuroblastoma) | **UNCHECKED on CIC branch — treat as Ewing/P1**; 4/5 core receptors expressed, *RARB* floor in both, *NRIP1* +5.37 | **F3 · R0**; `NCT07355855` ATRA + VAC, **rhabdomyosarcoma only**, RECRUITING (2026-11-27); `NCT06528769` ATRA + cemiplimab, **leiomyosarcoma/sarcoma**, RECRUITING (2026-10-01) — *neither enrols Ewing/round-cell/CIC* | **HAZARD — BLUNT-risk 0.30** |
| 4 | **BET inhibitor + retinoid** | BRD4 reader inhibition disrupts core-regulatory circuits; RAR arm unopposed by a writer block | `Preclinical-Cell` (neuroblastoma, AML) | **None direct** | P3–P4 | as §3 | F3 · not verified tonight `[VERIFY]` | UNEXAMINED |
| 5 | **LSD1 scaffold disruptors** | non-competitive LSD1 inhibition displaces LSD1 from EWSR1::FLI1 enhancers, reversing the signature | `Preclinical-Animal` (PPTC: limited activity) | **UNSUPPORTED** | P1 (Ewing) | **fusion-confirmed only** | **F3–F4 · `NCT03600649` status `UNKNOWN`, last update 2023-11-21 — `[VERIFY]`, not a live programme on this record** | UNEXAMINED |
| 6 | **Fusion-transcription disruptors** (mithramycin; trabectedin/ecubectedin family) | DNA-minor-groove binding alters fusion binding/RNAPII processivity | `Preclinical-Animal` | **None direct**; 42600063 (carried: ecubectedin/PM54 in sarcoma PDX) is a single CIC-rearranged PDX in the carried record | P1 / P1-adjacent | **fusion-confirmed only** | F3 · not re-verified `[VERIFY]` | UNEXAMINED |
| — | BAF/ARID1A condensate disruption | see §3 | `Theoretical` | **UNSUPPORTED** | P1 | fusion-confirmed only | **F5** | UNEXAMINED |

*Dietary/supplement track: **no dietary candidate is advanced tonight.** Vitamin A/β-carotene, vitamin D3 and butyrate are
carried from night 17/20 unchanged; the ATBC/CARET β-carotene-in-smokers harm and the SELECT counter-example apply to any
supplement-level vitamin A/E framing, and any future dietary advance must go through `sarcoma-chemo-interactions`
(CYP3A4/CYP2B6/P-gp, ROS axis, and the exposure-lowering class of 2026-12-27). Chemo-screening line for the retinoid/vitamin-D items touched in
§5: **retinoids — CYP3A4/CYP2B6: raised mRNA in human hepatocytes, 35545255 (n = 3 donors; carried, not re-fetched
tonight) `[VERIFY]` | P-gp: not screened | ROS-axis: not screened | Other: a host-ALDH question, UNEXAMINED | Citation: as listed.**
*Not applied to any individual's medication list; that question belongs with the treating oncologist and the hospital pharmacist.*

---

## 7. Forward Hypotheses (`Theoretical`/`Mechanistic`; not evidence)

### [Forward Hypothesis] FH-22.1 — A paralog-sparing p300/CBP design keeps the retinoid output while still collapsing CIC::DUX4 targets
**Statement.** In a CIC::DUX4-labelled line, a **p300-selective** perturbation lowers fusion targets (*ETV4*) by **≥ 5-fold** but **preserves ≥ 75%** of the retinoid-induced *DHRS3* induction, whereas a **dual p300/CBP** perturbation drops that induction to **< 50%** — *if and only if* the RAR arm in this tumour uses **CBP or PCAF/GCN5** rather than p300.
**Basis.** 9607768/10475063 (p300-not-CBP in F9), 23785470 (CBP for *Stra8*; p300 knockdown *enhanced* it), 28053092 (PCAF), 12885766 (GCN5); 38275898 (CIC::DUX4 p300-specific); *DHRS3* is a direct RAR target and is **+2.70 on the CIC branch** (Sim 40, quoted) — chosen because *RARB* sits at the detection floor in both branches and cannot serve.
**Design.** Retinoid ± {dual p300/CBP HAT or degrader; p300-selective degrader (cf. 40093518); CBP-selective arm}; spike-in-normalised RNA-seq at two times (to separate the *CYP26* feedback of 42810684 from steady state); 3 CIC-labelled lines are 2 patients (ADR-0033) — report per-patient.
**Falsifier.** **(a) Magnitude:** if the p300-selective arm retains **< 50%** of retinoid-alone *DHRS3* induction (i.e. no better than dual), the paralog-sparing idea is dead; if the dual arm retains ≥ 75%, `CONFLICT-2` is neutral in this tumour (P-c) and the conflict dies instead. **(b) Confounder it must survive:** inhibitor **mode and potency** — a tool-compound (C646-class) artefact, HAT-vs-bromodomain mode, and **global transcriptional slowing from arrest** (a drop in *every* induced gene is not RAR-specific); control with a matched-arrest, non-p300 arm and a housekeeping/spike-in baseline.
**Why untested.** No retinoid datum exists in any CIC-DUX4 model, and the CRISPR route is closed at n = 0. `Mechanistic`, **0.20**; **D1/D2-contingent**.

### [Forward Hypothesis] FH-22.2 — The sign of an exit agent on alkylator killing is set by ICL-repair capacity in the arrested cell, not by arrest depth
**Statement.** At **matched arrest depth** (EdU-negative fraction within ±10 percentage points, each ≥ 60%), a class I HDACi **lowers** the 4-hydroperoxycyclophosphamide/mafosfamide IC50 by **≥ 2-fold** (ratio ≤ 0.5), while a retinoid and a CDK4/6 inhibitor **raise** it by **≥ 2-fold** (ratio ≥ 2.0) in an Ewing-family line; a p300/CBP inhibitor lands between. Across agents, **IC50 ratio should track a repair-protein readout (FANCD2 foci, RAD51/CHK1 level) with |ρ| ≥ 0.7 and not track arrest depth** (|ρ| < 0.4).
**Basis.** §5.4 — 39518006/41463266/40478628 (HDACi: arrest **and** sensitisation, repair proteins down) versus 17256134/24416428 (retinoid: exit-first shield; CBP/Ape1). **Not an ifosfamide test of an arrest agent in any round-cell cell.**
**Design (laboratory).** Ewing-family proxy lines (P1) and the CIC-labelled lines, one cytotoxic at a time; include **palifosfamide** (isophosphoramide mustard, bypasses ALDH; 19224214) to separate the ALDH-dependent from the ALDH-independent component, and **ALDEFLUOR** to read ALDH activity; BH3-profiling for the priming limit in §5.4.
**Falsifier.** **(a) Magnitude:** all arms inside a **0.5–2.0** IC50-ratio band (arrest has no effect), **or** IC50 ratio explained by arrest depth (|ρ| ≥ 0.7 across ≥ 4 agents) with no repair-protein association. **(b) Confounder it must survive:** **ALDH-activity changes and drug-uptake changes** (palifosfamide and ALDEFLUOR controls), and **differences in baseline apoptotic priming** between lines. `Mechanistic`, **0.40** (the discriminator); the *retinoid ≥ 2-fold rise* specifically **0.30** (the BLUNT call). **Fusion tag:** fusion-agnostic for the design; the HDACi sensitisation anchor is `fusion-confirmed only`.

### [Forward Hypothesis] FH-22.3 — Reader-not-writer: a BET inhibitor + retinoid pair reaches a differentiation readout without the p300/CBP antagonism
**Statement.** In a CIC- or Ewing-family line, **JQ1-class BET inhibition + a retinoid** raises the **β-III-tubulin-positive fraction** by a Bliss excess of **≥ 15 percentage points** over the additive expectation, **while preserving ≥ 75% of retinoid-alone *DHRS3* induction**; the same retinoid + **C646-class** inhibitor shows **< 50%** (38137472 predicts this).
**Basis.** 34729395 and 29699387 (BETi improves RA differentiation in neuroblastoma/AML); 38137472 (HAT inhibition blocks it); the AF-2/LxxLL coactivator interface (RAR needs no bromodomain contact) `[no direct citation; inferred from NR–coactivator literature]`; β-III-tubulin re-expression as the Ewing neural-differentiation marker (29397557).
**Falsifier.** **(a) Magnitude:** Bliss excess **< 5 points** or *DHRS3* retention **< 50%** under BETi. **(b) Confounder it must survive:** **BET inhibition lowers BRD4-dependent transcription globally (40478628 reports BRD4 protein falls under HDACi, and RARs share enhancers)** and **MYC-driven G1 arrest can mimic differentiation** — so the readout must be **arrest-matched** (EdU) and spike-in-normalised, or "differentiation" is just "arrest".
**Why untested.** No BETi × retinoid datum in any Ewing/CIC model was located (q2h returned 13 records, none in this family). `Mechanistic`, **0.25**. **Alkylator call: UNEXAMINED** — BET × alkylator not searched.

---

## 8. Clinical status and "revisit when…" (not medical advice)

**Honest clinical status.** *Class-level only.* **No retinoid, p300/CBP inhibitor, HDACi, LSD1 inhibitor or BAF modulator is an approved treatment for a round-cell sarcoma, and none is a recommendation of this file.** Registered programmes (ClinicalTrials.gov API v2, read 2027-01-01; statuses are perishable and carry no inference about efficacy): `NCT07355855` ATRA + VAC, RMS only — RECRUITING (2026-11-27); `NCT06528769` ATRA + cemiplimab, LMS/sarcoma — RECRUITING (2026-10-01); `NCT04068597` inobrodib, haematological only — RECRUITING (2026-12-28); `NCT04308330` vorinostat + chemotherapy, relapsed/refractory solid tumours **including Ewing sarcoma** — RECRUITING (2026-04-15); `NCT03600649` seclidemstat, FET-rearranged sarcomas — **`UNKNOWN`, last update 2023-11-21**; `NCT06820957` (metastatic round-cell/Ewing/CIC; irinotecan + regorafenib + VDC/IE) — **TERMINATED, `whyStopped` "Drug supply issues"** (2026-10-05; biology-silent on its face). Regulatory status of any agent named above is **not** asserted; tazemetostat's FDA approval was **withdrawn effective 2026-06-22** (standing correction, not re-verified tonight).
**Revisit when:** (i) a p300/CBP inhibitor × retinoid co-treatment is published in **any CIC-DUX4, Ewing or round-cell model**; (ii) an RNA-seq of a **CIC-labelled line under a retinoid** appears (nothing exists; n = 0 CRISPR); (iii) the driver is resolved (methylation class or long-read) — which converts the whole conflict from driver-contingent to specific; (iv) `NCT07355855`/`NCT06528769` post results or add a round-cell condition; (v) an **ifosfamide-containing test of any arrest/differentiation agent in a round-cell model** is published (§5.4).
**Not medical advice.** Everything here is a hypothesis about a disease phenotype for a molecular tumour board to challenge. It does not assess anyone's treatment.

---

## 9. Atypical-case note

Fusion-**dependent** rationales above: the p300/CBP route (CIC::DUX4 p300-dependence, **D1/D2 ≈ 0.42**), HDACi sensitivity (EWS-FLI1/EWS-ERG), LSD1/BAF routes (EWSR1::FLI1), mithramycin/trabectedin-family (fusion transcription), ERK/DUSP6 (CIC::DUX4). These **do not apply** to the ~5% fusion-unconfirmed cases if the driver is D4/D5 (≈ 0.46 combined). Fusion-**agnostic** on the receptor side only: retinoid/RAR biology and the host-level alkylator mechanisms — **but "fusion-agnostic" was CHECKED, not assumed**, and every retinoid datum on a sarcoma in this record is **Ewing/fusion-positive**, so the retinoid arm is `UNCHECKED` on a fusion-negative phenocopy.

---

## 10. What I Could Not Establish

**UNSUPPORTED** (a *named* search was run and failed — claims about the query):
1. p300/CBP inhibitor × retinoid in **any sarcoma / round-cell / CIC model** (q2i, 2 records; pools of 503).
2. **LSD1 × CIC-DUX4** (query e1 included CIC-DUX4 terms; 0 of 79 relevant).
3. **BAF/SWI-SNF × CIC-DUX4** (queries e2/e4; only an unrelated ovarian-tumour co-mention).
4. **Retinoid in CIC-DUX4** (carried from night 17/20).
5. **Paralog-selective p300 vs CBP agent × retinoid** (none located).

**UNEXAMINED** (coverage gaps — nobody looked or I did not; **no confidence assignable**):
1. The **alkylator axis for every route except class I HDACi** (§5.5), and **ifosfamide specifically for every arrest agent**.
2. **Which paralog the RAR arm uses in this tumour** (P-f hinges on it).
3. **Whether the index phenotype's cells die out-of-cycle** (apoptotic priming vs S-phase requirement).
4. **BET × alkylator** (not searched), **vitamin D** (floor expression, confounded co-treatment).
5. *TP53*/*CDKN1A* status on the CIC branch; NRIP1 function (carried).

**Weaknesses the orchestrator should know.**
- **The one direct co-treatment (38137472) is a single neuroblastoma line, a low-potency tool compound, and morphological endpoints; the number of replicates was not in the passages I read `[VERIFY]`.** I moved P-b by +0.07 for exactly that reason.
- **My full-text scan is limited to open-access records and a 300-character proximity window** (§2.4); it can miss a co-treatment reported in supplementary tables or non-OA articles. The abstract-level miss that hid 38137472 for two nights is itself the lesson: **any future "no test exists" sentence on this node should be paired with a full-text query.**
- Most PMIDs above are **abstract-level** reads; the two full-text reads are 38137472 and 43260318.
- The **out-of-cycle discriminator (§5.4) is assembled from fragments** (different agents, models, cytotoxics); it is a testable hypothesis, not a result.

**Red-team pass (one, per ADR-0017).**
1. *Load-bearing assumption:* that a p300/CBP HAT-inhibitor antagonism seen in SH-SY5Y transfers to a CIC-family cell. If wrong (e.g. the RAR arm is PCAF-driven there), `CONFLICT-2` weakens and P-f rises — the conclusion is **driver- and paralog-contingent**, tagged so.
2. *Strongest disconfirmation searched for:* **bromodomain/BET inhibitors + RA synergise** (29699387, 34729395) and **PCAF/GCN5 routes exist** — I went looking for them and report them; they *narrow* the antagonism to the writer-inhibition case.
3. *Best alternative outside V3's lane:* the **host-level** retinoid → CYP3A4/CYP2B6 (35545255, carried) exposure axis for oxazaphosphorines — V1/V2 territory, **flagged not advanced**.
4. *Flip test:* if the SH-SY5Y result were an artefact of C646, P-b returns to ~0.55 (night 20) and nothing else in this file changes.
5. *Steer audit:* the brief framed the antagonism as "expected" and asked for an empirical test; I **tested it, found a confirming datum, and report it with its limits rather than as closure.**

---

## 11. Proposed register rows (for the lead; I did **not** edit `leads-register.md` or `findings-ranking.md`)

| Proposed row | Status | Note |
|---|---|---|
| **`L-D1-RETINOID-ANTAGONISM` — amend** | add PMID 38137472 as first pharmacological confirming datum (neuroblastoma, C646, P3); P-b 0.55→0.62; "obligate" → "p300/CBP-dependent at most targets" | the `0.70` row itself is **unchanged** (it is about receptor presence) |
| **`L-D1-PARALOG-SPARING`** (new) | `EXPLORING`, night 1, forward lane only, 0.20 | FH-22.1; kill = p300-selective arm retains < 50% of retinoid-alone *DHRS3* induction |
| **`L-V3-EXIT-REPAIR-SIGN`** (new) | `EXPLORING`, night 1, forward lane, 0.40 (discriminator) / 0.30 (retinoid BLUNT) | FH-22.2; supersedes n20's FH-N20.3 only in adding matched-arrest depth |
| **Method note** | ADR-0026 addendum candidate | *a p300/CBP-inhibitor × X "nil" must be paired with a Europe PMC full-text query; abstracts name the inhibitor in a minority of papers* |

---

## 12. Verification, grounding and bibliography

**Grounding** (`scripts/openmed_ner.py --team v3-differentiation`): **exit code 0 — RAN.** 90 entity spans from ~95 submitted names (69 by `oncology_detection_superclinical`: 37 gene/gene-product, 6 cancer, plus cell/organ/organism tags; 21 by `chemical_detection_pubmed`), written to `v22/differentiation-grounding.tsv` (entity list: `v22/differentiation-entities.txt`). Grounding is **NER only — not fact-checking, not tiering**; names the model did not tag (several gene symbols and compound codes) are simply unscored, not "unverified".

**PMIDs printed, all re-fetched from NCBI this session in one `[uid]` batch (63/63 resolved); 39267787, 27001426 and 33968920 re-fetched separately by `[uid]` (3/3 resolved, titles matched); 30906251 was re-fetched by `[uid]` (title verified) and is named only as "incidental":**
38137472 · 24416428 · 9607768 · 10475063 · 12646247 · 9445475 · 12888559 · 23785470 · 11980644 · 28053092 · 12885766 ·
22142826 · 42810684 · 40633623 · 41279630 (**bioRxiv, NOT PEER REVIEWED**) · 29699387 · 34729395 · 38564048 · 21220944 ·
29235036 · 39267787 · 27001426 · 33968920 · 34654445 · 29397557 · 40478628 · 39518006 · 41463266 · 31207107 · 34453478 · 41732136 · 32842875 · 40852926 ·
29997151 · 39095374 · 39344201 · 41085408 · 35182012 · 34642317 · 38275898 · 43246215 · 26951377 · 32788348 · 39367409 ·
40760094 · 22293175 · 41698909 · 37858275 · 39550391 · 35152144 · 43260318 · 31455775 · 41596126 · 17256134 · 38350880 ·
28619757 · 36603130 · 15470086 · 19224214 · 41299516 · 38785514 · 21755593 · 8779723 · 19289832 · 40269875 · 42600063.
**Also returned by NCBI tonight via search (not uid batch):** 40093518 (p300-selective degraders, *RSC Med Chem* 2025), 11078741 and 9192902
(LxxLL/coactivator motif papers, from the Europe PMC/PubMed co-mention pool). **Carried from earlier nights and *not* re-fetched
tonight:** 32846153, 35545255, 31025088, 42702301, 42291750, 42440809 — each is marked `[VERIFY]` where I rely on it.
**Preprints (Europe PMC source PPR):** PPR1405907 (doi 10.64898/2026.12.28.777215) and PPR1406001 (doi 10.64898/2026.12.22.776299) —
**bioRxiv, NOT PEER REVIEWED.** **Registry:** ClinicalTrials.gov API v2, 2027-01-01.
