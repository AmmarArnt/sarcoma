# V3 Synthetic-Lethality Specialist — WEE1 inhibition vs the alkylator response, plus the night-17 merge, Night 20 (2026-12-30, second run of the day)

**Summary.** Night-20 delta on `v7/synthetic-lethality.md` (night 17; never merged into the ranking) for a small round-cell sarcoma, CIC-like /
Ewing-like, **no confirmed fusion** (`CASE-BASELINE.md`, Era B). **Part 1 is the priority and is first: the WEE1 question** — what PMID 40760094
actually shows for WEE1, what the WEE1 × alkylator / DNA-damaging-agent literature says *in both directions*, and a BLUNT / PROTECT / UNTOUCHED /
`UNEXAMINED` call with its reasoning, plus live clinical status of every WEE1 / PKMYT1 inhibitor. Part 2 states which night-17 candidates still stand and
adds only what is new. **Deliberately excludes:** any DepMap/GDSC computation (the lead's Sim 52 owns it; I name the computation I think is needed, I do not run it),
BRD4/BET, PRC2, ASO/PROTAC, differentiation (other specialists), and anything shaped like an assessment of an individual's regimen, a dose, a sequence or a timing
(`SCOPE.md`). Research simulation / hypothesis generation only — **not medical advice, not a testing or treatment recommendation.**

**Confidence: medium on what the literature says (every PMID below was fetched from NCBI this session; PMC full text was read for 40760094, 35315355, 27324022 and
32010435, the rest are abstract-level); low on every transfer to the index phenotype.** No study I could find tests a WEE1/PKMYT1 inhibitor against ifosfamide or
any oxazaphosphorine, in any model.

---

## 0. Read first

**0.1 Scope.** Unit of analysis is a disease phenotype. Every "alkylator call" below is a statement about whether a mechanism, in the published literature, would
reduce / protect / leave alone the *kind* of kill that produced the phenotype's two deep responses. It is **not** a statement about anyone's regimen, schedule,
interactions or timing. Trial doses appear only in prose as what a registered trial or paper administered. Anyone with a real regimen question needs the treating
oncologist and hospital pharmacist (full medication list, organ function, cycle timing, authority to act).

**0.2 Driver state.** D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, 90% CIs overlapping (`CASE-BASELINE.md` §3). Neither is leading. CIC-class-direct evidence is
discounted to ~D1+D2 (~0.36–0.42, not excluded). **WEE1 dependence as published is CIC::DUX4-and-CCNE1-contingent**, so it is **driver-contingent**, live on the D1+D2 mass and
silent or unmeasured on the rest, unless shown otherwise.

**0.3 Binding method constraints, applied.**
- **ADR-0031 / `L-D1-CRISPR-N0`:** the CIC branch has **n = 0** in the DepMap CRISPR matrix; every CRISPR-derived dependency number in V3 is an Ewing-proxy P1 number. I computed
  none tonight. Within Ewing the expression cohort is 24 lines, CRISPR 27, `n_both` = 17 (night-17 census, not re-run).
- **ADR-0032 / 0033:** I do not state that any DepMap line *is* or *is not* a CIC-DUX4 line. The two patient-derived lines used in both WEE1 papers are **NCC_CDS1_X1_C1** and **NCC_CDS2_C1**;
  the papers report fusion confirmation by RNA-seq read-matching (35315355 Methods) — a positive call is read as support. **`n_lines` = 2.** `n_patients` is **not stated** in
  either paper; the names (CDS1 vs CDS2) suggest two cases but I did not verify it. The night-17 file lists the three DepMap-labelled CIC lines as TE441T / NCC-CDS1-X1-C1 / NCC-CDS1-X3-C1, so **NCC_CDS2_C1 is not one of the three** and
  the WEE1 evidence rests partly on a line outside DepMap. (ADR-0033: DepMap's X1/X3 lines are one patient, so even the in-DepMap CDS1 lines are one biological unit.)
- **ADR-0026:** where I say "not found", the search is named.

---

# PART 1 — WEE1 (PRIORITY)

## 1.1 Bottom line, first

| | |
|---|---|
| **Call on WEE1 inhibition against the alkylator response** | **UNTOUCHED, leaning potentiating, on mechanism and on the one closest datum — NOT BLUNT, NOT PROTECT for the tumour. The net effect in this phenotype is `UNEXAMINED`.** Both directions are documented in the wider literature; **the antagonism that is documented is of a different kind (it is the WEE1 inhibitor's own effect being blunted by upstream cell-cycle arrest, and normal-cell protection by arrest) and has NOT been shown for any alkylator.** |
| **Confidence** | P(a WEE1 inhibitor *reduces* the alkylator kill of cycling tumour cells) **≤ 0.08** · P(it potentiates alkylator/ICL-agent kill in a WEE1-dependent cycling model, in vitro) **≈ 0.60** · P(the net sign in *this* phenotype is knowable from existing literature) **≈ 0.05** · transfer of any WEE1 result to the index phenotype **≤ 0.2** (driver-contingent; CCNE1-dependent; no measurement in this tumour) |
| **The real hazard is not blunting; it is overlap** | Documented myelosuppression/GI toxicity and **dose-limiting toxicity in combination trials with platinum, irinotecan and temozolomide**, and **two registered combination studies stopped citing toxicity** (§1.5 C). No trial pairs a WEE1/PKMYT1 inhibitor with ifosfamide or cyclophosphamide. |
| **Compartment** | **Bulk, not reservoir** — WEE1 dependence in this class is replication-stress-driven (CCNE1 → S-phase stress), i.e. the cycling compartment the alkylator already cleared twice. Aimed at the solved problem (agrees with night 17 §3.3). Effect on slow-cycling persisters: unmeasured. |
| **Fusion contingency** | **Driver-contingent.** In the one paper that tested it, **WEE1 knockdown did NOT reduce viability of the Ewing line A673 or the alveolar-RMS line RH41, and the CCNE1-dependence of adavosertib sensitivity was seen in the CIC lines and not in A673/RH41** (35315355, text of Results; supplementary figures not opened). |
| **Feasibility** | **F3–F4 for this phenotype.** Adavosertib: AstraZeneca's registry text says the programme was **discontinued** (§1.6). Azenosertib / Debio 0123 / lunresertib: clinical-stage, **no open trial naming any sarcoma condition**. R-reason **not assignable from the registry** — do not read as R1. |
| **Class-level interaction flag (literature, not applied to anyone)** | Adavosertib is a **weak inhibitor of CYP3A, CYP1A2, CYP2C19** in a human probe-cocktail study (PMID 37394627); ifosfamide/cyclophosphamide are activated by CYP3A4/2B6. A PK route to reduced prodrug activation is *conceivable* and **unmeasured** for these pairs. `Mechanistic`. Route any real question to the oncologist and pharmacist. |

---

## 1.2 What PMID 40760094 actually shows for WEE1 — and by what route I read it

**Route (all read this session, `Oncogene` 2025, DOI 10.1038/s41388-025-03507-9):**

| Step | What I did | Result |
|---|---|---|
| Identifier | `scripts/pubmed_fetch.py --query '40760094[uid]'` (NCBI E-utilities) | HTTP OK, 1 record, no retraction/erratum flag; PMCID **PMC12436161** returned by NCBI |
| Abstract | same record | read in full |
| Full text, route 1 | NCBI E-utilities `efetch db=pmc id=PMC12436161 retmode=xml` | **HTTP 200, 111,262 B; `<body>` present, ~43,000 characters of body text** — Introduction, Methods, Results, Discussion, figure legends and the reference list all read. **This route worked first time; I did not need the publisher front-end.** (`<restricted-by>pmc</restricted-by>` appears in the XML front matter; the body was nonetheless delivered.) |
| Full text, route 2 (journal front-end) | **Not attempted** — route 1 succeeded, so no 403/429 arose to be mistaken for a nil. Supplementary figures/tables (Supp Figs 1–13, Supp Table 1) were **not opened**. |

**What the paper SHOWS (experiments in this paper):** **NONE of them is a WEE1 experiment.** Every experiment is POLE-directed, in **NCC_CDS1_X1_C1 and NCC_CDS2_C1** (patient-derived),
HEK293T, MCF7 (low-CDK2 control) and A673 (Ewing):
- ChIP-seq peak for CIC::DUX4 in *POLE* intron 1 (392 high-confidence targets; canonical TGAATGAA motif plus 22 variant TGAATGAG repeats); luciferase reporter activation in **HEK293T**; *POLE* mRNA and protein fall after siCIC and after an siRNA against the DUX4 C-terminus in both lines.
- siPOLE → more cells in S/G2/sub-G1, **raised p-CHK1 (S345) and γH2AX**, more comet-tail DNA, reduced growth/viability, **p21 up, senescence-associated β-gal up, no caspase-3/7 apoptosis**; shPOLE reduced tumour take in nude mice (**shGFP 9/10, shPOLE_1 2/10, shPOLE_2 4/8**; stated N = 6 power calculation; the reported cohorts are 10/10/8; one mouse excluded; no randomisation; and **POLE was re-expressed in the tumours that did form** — knockdown not sustained).
- A673 (EWS::FLI1) also loses viability on POLE suppression; MCF7 does not.
- "Collectively, we credential POLE as a CIC::DUX4 target" — that is the claim.

**What the paper ASSERTS (and cites rather than shows) for WEE1:** the sentence the baseline quotes — *"CIC::DUX4-mediated CCNE1 upregulation compromises the G1/S transition, leading to high DNA replication stress and conferring a dependence on the G2/M checkpoint kinase, WEE1"* — sits in the **abstract's background** ("We and others have defined…") and is, in the Introduction and Discussion, **explicitly attributed to prior work: ref [6] = Okimoto 2019 (PMID 31329165, CCNE1/CDK2) and ref [7] = Ponce 2022 (PMID 35315355, WEE1).** The Discussion's closing model ("CIC::DUX4 cells escape mitotic catastrophe by delaying mitotic entry (WEE1-dependence) to enable POLE-mediated DNA repair") is an **integrative model, not a tested one**: the paper has no WEE1 inhibitor or WEE1 knockdown arm, and no POLE × WEE1 combination. The authors list the "lack of a POLE-specific pharmacologic approach" as a limitation and say they "anticipate that this conserved CCNE/CDK2-POLE-WEE1 axis will serve as a molecular network to therapeutically exploit."

**So, stated plainly:** PMID 40760094 is a **POLE paper that cites WEE1**. The WEE1 pointer in `CASE-BASELINE.md` §1 is **correctly located but its evidential weight belongs to PMID 35315355**, not to 40760094. The paper adds one WEE1-relevant *observation*: POLE loss raises p-CHK1 and γH2AX and causes G2 accumulation — i.e. replication stress activates the ATR–CHK1 arm in these lines, consistent with, not a test of, WEE1 reliance. `Preclinical-Cell` (+ `Preclinical-Animal` for the POLE xenograft); evidence for WEE1 *in this paper*: **none direct**.

---

## 1.3 The actual WEE1 evidence in this tumour class — PMID 35315355 (Ponce 2022, *JCI Insight*), read in full text via PMC8986087 (efetch HTTP 200, 83,364 B)

**What it shows (`Preclinical-Cell` + `Preclinical-Animal`; P0 for CIC::DUX4 models, discounted ~0.36–0.42 for this case):**
- **System, n:** two patient-derived lines (NCC_CDS1_X1_C1, NCC_CDS2_C1; `n_lines` = 2). In vitro: adavosertib reduced viability (CellTiter-Glo, crystal violet), lowered CDK1 Y15 phosphorylation, raised γH2AX and PARP cleavage/caspase-3/7; **siWEE1 with two independent siRNAs reproduced it.** Replicate structure as stated in legends: "performed in duplicate / triplicate" — **technical-to-low-n; no biological-replicate n stated.**
- **In vivo:** adavosertib monotherapy in nude-mouse xenografts: **objective response (≥30% volume reduction) 7/8 and 6/6** for the two lines; vehicle n = 6 and 5; durable growth suppression over a 24-day course in one line. **Adavosertib was never combined with any cytotoxic in this paper.**
- **Mechanism:** reduced CDK1 Y15, DNA damage and unscheduled mitotic entry. **CCNE1 knockdown (and CCNE1+CCNE2 double knockdown) *reduced* adavosertib sensitivity** in the CIC lines — "partially dependent on CCNE1/CCNE2 expression" — and **CDK1+CDK2 silencing raised the IC50**.
- **Specificity data that matter for transfer:** WEE1 knockdown **did not decrease viability of A673 (Ewing, EWSR1::FLI1) or RH41 (alveolar RMS, PAX3::FOXO1)**; CCNE1 knockdown did not alter adavosertib IC50 in those lines. The authors' own conclusion: CIC-DUX4 sarcomas, "but not other small round blue cell tumors including ES or alveolar rhabdomyosarcoma, will benefit from WEE1 inhibitor treatment." ⚠ This sits uneasily with DepMap, where *WEE1* is dependent in 94–100% of lines (night 17 §1.5, pan-lineage; **the lead's Sim 52 should look at the A673/Ewing values directly — see §1.7**); siRNA viability and CRISPR essentiality are different assays and I have not reconciled them.
- **Authors' clinical framing:** CIC-DUX4 sarcomas are "insensitive to conventional chemotherapy agents" — the **opposite** of the index phenotype. This is the central tension for transfer: the WEE1-dependent state is described in a chemo-*insensitive* entity. A chemo-responsive tumour that nevertheless carried the CCNE1-high / WEE1-dependent state would be a D1 outlier (`CASE-BASELINE.md` §8).
- **`CCNE1` in this repo:** night 18's `CCNE1` Δ +4.8152, Cliff's δ = 1.0 in CIC-DUX4 **primary** tumours (`L-V1-CDK-BRANCHDIFF`, register) is the expression-level correlate of Okimoto's direct-target claim, in a different assay and cohort; **it says nothing about the index phenotype's CCNE1**, which is unmeasured.

**Authors' own caution on CDK pharmacology (relevant to §1.5):** "pharmacologic manipulation of key cell cycle regulators (CDK1 and/or CDK2) can potentially limit the efficacy of WEE1 inhibitors."

---

## 1.4 The phenotype lens — what a G2/M checkpoint inhibitor would have to do to an alkylator-responsive tumour

The alkylator response requires S-phase transit and then repair-limited damage conversion to death (`CASE-BASELINE.md` §4: proliferative, priming intact, repair-limited). For an oxazaphosphorine the lesion class is **monoadducts and DNA interstrand crosslinks**, whose repair (Fanconi/HR) runs in S/G2 and which hold cells in an ATR–CHK1–WEE1-maintained G2 arrest. `Mechanistic` [no direct citation for the ICL-specific arrest; mechanism inferred from the general ATR–CHK1–WEE1–CDK1 checkpoint literature below]. A WEE1 inhibitor removes CDK1 Y15 inhibition and pushes cells with unrepaired damage into mitosis. **That acts in the same direction as the alkylator in the same compartment.** A BLUNT result would need one of: (i) an arrest-mediated protection (the cell is held out of the vulnerable phase), (ii) a PK interaction, (iii) loss of the replication-stress state that WEE1i exploits, or (iv) selection of survivors. The literature I read supports (i) only for a **different mechanism and different cells**, never for a tumour treated with an alkylator.

## 1.5 The published WEE1i × DNA-damaging-agent literature, in both directions

**Tumour-class separation is explicit in every table: `[RC]` = round-cell / CIC / Ewing / rhabdomyosarcoma / other sarcoma; `[CB]` = cancer broadly.**

### A. POTENTIATION (the standard rationale)

| Agent(s) | Model | Class | Finding | Tier | PMID |
|---|---|---|---|---|---|
| **4-hydroperoxycyclophosphamide (4HC; active cyclophosphamide metabolite) + AZD1775** — the **closest alkylator datum found** | **4 rhabdomyosarcoma lines (RD, SMS-CTR, RH30, RH41)**, 72-h CellTiter-Glo, 5×5 checkerboard, Chou–Talalay | **`[RC]`** | **Synergy (CI < 0.9) at the studied ratios; 1.8- and 2.0-fold IC50 reduction of AZD1775 and 4HC in combination**; also synergy with SN-38, etoposide, vinorelbine; (bortezomib and cabozantinib combinations were *antagonistic* CI > 1.1 in the same screen). Authors chose concentrations they call "clinically achievable" — **[VERIFY]; the combination used 4HC at a high ng/mL concentration and AZD1775 at tens-to-hundreds of ng/mL; a cell-line concentration, not an exposure claim**. Concurrent exposure only; no sequence arm; no in vivo; **mafosfamide/4-hydroxyifosfamide not tested** | `Preclinical-Cell` | **27324022** (full text PMC4965487) |
| Gemcitabine + MK-1775 | sarcoma cell lines (varied p53), patient-derived sarcoma explants, osteosarcoma PDX | `[RC]` | single-agent MK-1775 → unscheduled mitosis/apoptosis in all sarcomas tested; enhanced gemcitabine in lines of different p53 status; PDX osteosarcoma cell death/terminal differentiation | `Preclinical-Animal` | **23520471** |
| **Cisplatin (a crosslinker) + PKMYT1 inhibitor RP-6306 (lunresertib)** | **osteosarcoma** cells; kinome-wide CRISPR screen, patient specimens | **`[RC]`-adjacent (sarcoma, not round-cell)** | PKMYT1 is **activated by cisplatin** in OS cells; PKMYT1 silencing sensitises; RP-6306 **synergises** with cisplatin (PKMYT1 → NPM1 S260 phosphorylation → impaired BRCA1/RAP80/RAD51 recruitment → worse DSB repair). Abstract-level; concentrations not in the abstract `[VERIFY]` | `Preclinical-Cell` | **40393983** |
| Irinotecan + adavosertib (+ DDK inhibitor) | **Ewing xenografts (TC-32, A673, RD-ES, one PDX)** | `[RC]` | triplet DDKi + WEE1i + irinotecan > comparators in TC-32; half-dose irinotecan as effective as full (a "chemo de-escalation" claim) | `Preclinical-Animal` | **43046312** |
| Triapine (RNR inhibitor) + WEE1i | Ewing lines, p53 wt and mutant | `[RC]` | synergistic, similar in p53 wt/mut | `Preclinical-Cell` | **39962391** |
| Ewing replication-stress combinations | Ewing lines | `[RC]` | ATR–CHK1–WEE1 inhibition kills S-phase-arrested Ewing cells via CDK1/caspase without mitotic entry (night-17 source) | `Preclinical-Cell` | **42270776** |
| **CDK4/6i first, then doxorubicin or AZD1775** | Rb-positive sarcoma lines (SK-LMS1, HT-1080), LMS PDX | `[RC]` (non-round-cell) | palbociclib-induced **reversible** G1 arrest "poises" cells to be **more** sensitive to S-G2 agents (doxorubicin, AZD1775); synergy in xenograft + PDX. **Sign-reversing relative to the TNBC antagonism in §B** | `Preclinical-Animal` | **28619757** |
| CHOP (incl. cyclophosphamide) + AZD1775 | 8 DLBCL lines, γH2AX/pH3 | `[CB]` | synergy with CHOP and RT; **but the effect is carried by doxorubicin — parent cyclophosphamide alone had no effect on viability at the (low, prodrug, no hepatic activation) concentrations used, so this paper is NOT alkylator evidence** | `Preclinical-Cell` | **32010435** (full text PMC6971956) |
| Gemcitabine / cisplatin / carboplatin / 5-FU / pemetrexed / doxorubicin / camptothecin / MMC | carcinoma and colon lines; **p53-deficient specificity** | `[CB]` | G2-checkpoint abrogation enhanced efficacy **selectively in p53-deficient** cells; **no sensitisation of p53-wt colon cells to 5-FU** | `Preclinical-Animal` | **20107315** |
| Temozolomide + adavosertib (+RT) | GBM | `[CB]` | in vitro **no sensitisation by MK-1775 + TMZ** in GBM lines; flank model combinatorial, **orthotopic model ineffective (drug distribution)**; clinical phase I below | `Preclinical-Animal` | **25609063** |
| Vincristine + adavosertib | TP53-mutant SHH medulloblastoma (organoids; limited in vivo PDX efficacy) | `[CB]` (paediatric brain) | top hit of a 333-compound screen; WEE1 knockdown reduced growth in vitro/in vivo; drug combination limited in vivo | `Preclinical-Cell` | **41585496** |
| Azenosertib + topo-I / microtubule ADC payloads | multiple, PDX | `[CB]` | enhanced efficacy, "well tolerated in vivo" (abstract) | `Preclinical-Animal` | **42338483** |

### B. ANTAGONISM, PROTECTION, SIGN-REVERSAL AND SEQUENCE-DEPENDENCE

**None of the following is an alkylator × WEE1i antagonism. That absence is itself the finding; it is not a clearance** (search named in §6).

| What is documented | Direction vs WEE1i / DNA damage | System | Class | Tier | PMID |
|---|---|---|---|---|---|
| **Pre-arresting p53-proficient cells (Nutlin-3a) reduces the killing by MK-1775 ± gemcitabine** — less caspase activation, less γH2AX, fewer premature mitoses; "when a tumour contains wild-type p53, care should be taken not to induce its activity before applying Wee1 inhibitors" | **PROTECTION by upstream arrest; order-dependent** | p53-proficient cell lines | `[CB]` | `Preclinical-Cell` | **26431163** |
| **CDK2 knockdown and roscovitine *antagonise* MK-1775**; CDK1+CDK2 silencing and CCNE1 knockdown raise the adavosertib IC50 in CIC lines | the **WEE1 inhibitor's effect is itself blunted by CDK inhibition / loss of CCNE1** | AML lines/primary cells; **CIC::DUX4 lines** | `[CB]` / **`[RC]`** | `Preclinical-Cell` | **24179152**; **35315355** |
| **Simultaneous AKTi + AZD1775 synergistic; sequential antagonistic** (cell-cycle/DDR deregulation lost in sequence) | **sign reversed by schedule** (not a DNA-damaging agent) | melanoma lines + tumour growth | `[CB]` | `Preclinical-Animal` | **29242354** |
| **Early, not delayed, WEE1 inhibition** blocks a senescence-like reprogramming of TMZ survivors and synergises with TMZ (MYC-high GBM; orthotopic survival prolonged) | **timing decides whether the effect appears** (abstract-level; brain-penetrant tool inhibitor) | MYC-high GBM | `[CB]` | `Preclinical-Animal` | **42918484** |
| **WEE1i efficacy depends on DNA-repair status**: FANCC/FANCG/BRCA2-mutant PDA lines less sensitive to MK-1775 than two of four repair-proficient lines; BRCA2/FANCD2 knockdown lowers sensitivity; tested with **MMC (a crosslinker)** and oxaliplatin — the combination readout is **not stated in the abstract `[VERIFY]`** | **repair-deficient cells are *less* WEE1i-sensitive** — note the index phenotype is read as "**repair-limited**" (`CASE-BASELINE.md` §4); that read is expression/competence-based, not FA-gene mutation, so I give this **low weight** | PDA lines | `[CB]` | `Preclinical-Cell` | **27616351** |
| With 5-FU the WEE1i effect is double-strand breaks, **not** premature mitosis, and exogenous nucleosides rescue it — "optimal timing and duration" caution | **mechanism and rescue depend on the partner** | p53-mutant colon line | `[CB]` | `Preclinical-Cell` | **28296564** |
| **Sequential PARPi → WEE1i preserves efficacy and spares normal cells** (low basal replication stress protects them); concurrent is poorly tolerated | **schedule changes toxicity, not efficacy** | ovarian xenograft/PDX | `[CB]` | `Preclinical-Animal` | **31185210** |
| **CDK4/6 inhibition antagonises anthracycline/taxane kill in RB-proficient cells** (arrest prevents induction of damage and death) | **BLUNT-type, TNBC, concurrent arrest** — the basis of night 17's hazard row | TNBC lines | `[CB]` | `Preclinical-Cell` | **22751436**; **22733811** |

**⚠ A necessary correction to how the brief reads the project's CDK4/6 precedent (PMID 32109375, erratum 33049208).** I read both records this session. The abstract of 32109375 says the
opposite of "a cell-cycle-directed agent degrading a cytotoxic response": it reports that CDK4/6 inhibitors given **sequentially after** taxanes **cooperate** to prevent proliferation in PDAC
cells, PDX and mice, that this correlates with CDK4/6i repressing **homologous-recombination proteins needed for recovery from chromosomal damage**, and that CDK4/6i "prevent recovery from multiple
DNA-damaging agents." **The title's "impair recovery" is about the *tumour's* recovery — i.e. potentiation when ordered after the cytotoxic.** The abstract itself notes the opposite expectation held a priori ("not expected to cooperate").
So this paper is a **sequence-dependence precedent whose sign is potentiating**, not a documented blunting of a cytotoxic response. The documented *blunting* precedents in this repository are 22751436 / 22733811 (TNBC, concurrent arrest). The erratum record (`ErratumFor` the same article) carries no abstract; **what it corrected I did not read.** **Net: "the order or schedule reverses the sign" is documented (PDAC 32109375 vs TNBC 22751436; sarcoma 28619757 vs TNBC 22751436; AKTi/WEE1i 29242354) — but in the direction that cell-cycle agents can *help* when scheduled after damage and *hurt* when arrest precedes it.**

### C. OVERLAPPING TOXICITY — documented harm (literature; no doses given as actionable)

| Study | Combination | What was reported |
|---|---|---|
| **27601554** (JCO 2016, phase I, **n = 202**) | AZD1775 monotherapy and with gemcitabine, cisplatin or carboplatin | most common AEs **fatigue, nausea/vomiting, diarrhoea, haematologic toxicity**; 53% stable disease, 10% partial response among 176 evaluable; response 21% in TP53-mutant vs 12% in TP53-wt |
| **31857431** (COG ADVL1312, phase I, paediatric relapsed solid tumours) | adavosertib + irinotecan | haematologic and GI toxicity; dose-limiting grade 3 dehydration at the top level; **one Ewing sarcoma patient had a confirmed partial response** |
| **37081608** (ADVL1312 phase II, relapsed neuroblastoma, medulloblastoma/CNS embryonal, **rhabdomyosarcoma**) | adavosertib + irinotecan | well tolerated at the RP2D; **the rhabdomyosarcoma part did not meet its efficacy endpoint**; neuroblastoma part met it |
| **38051741** (AcSé-ESMART arm C, paediatric, n = 20) | adavosertib + carboplatin | **dose-limiting prolonged grade 4 neutropenia and grade 3/4 thrombocytopenia requiring transfusions; two de-escalations; no RP2D defined**; ORR 11% |
| **33257427** (phase II, metastatic TNBC) | adavosertib + cisplatin | **grade 3–5 treatment-related AEs in 53%**, diarrhoea 21%, one sepsis death possibly related; **missed the prespecified response cutoff** |
| **39220748** (WISTERIA, head and neck) | AZD1775 + cisplatin ± RT | **5 dose-limiting toxicities in 4 of the 6 post-operative patients; closed early** |
| **39820282** (phase I, newly diagnosed GBM) | adavosertib + RT + **temozolomide (an alkylator)** | **6 of 12 patients had DLTs in the combination cohort; concurrent adavosertib "too toxic for further examination"**; a lower-intensity adjuvant-TMZ schedule was the recommended one |
| **42172998** (Debio 0123 phase I, n = 27) | monotherapy | **QTcF prolongation and creatinine rises** most frequent TRAEs; grade 3 QTcF only at the top dose |
| **Registry, read live 2026-12-30** | azenosertib + gemcitabine (`NCT06015659`); azenosertib + carboplatin + pembrolizumab (`NCT06351332`) | both **TERMINATED**; `whyStopped` (verbatim, not inferred): *"Study stopped early due to reaching the minimum number of DLTs required for halting the study due to toxicity"* and *"Zentalis terminated contract due to concern for toxicity safety from previously reported serious adverse events…"* |

**No study I found reports a WEE1/PKMYT1 inhibitor with ifosfamide, cyclophosphamide or any nitrogen mustard** (PubMed ×~20 queries; ClinicalTrials.gov intervention listing over all 95 records returned for the ten search terms, 89 of which name a WEE1/PKMYT1 inhibitor — the only record listing cyclophosphamide is `NCT02813135` (AcSé-ESMART), whose **adavosertib arm is adavosertib + carboplatin; cyclophosphamide is in a separate nivolumab arm**). The only alkylator combination trials I found are **temozolomide** ones (the GBM phase I above; `NCT05765812`, §1.6).

### D. Reading the two directions together

1. **Potentiation** is documented, mostly in S/G2-damaging-agent × WEE1i pairs, **mostly in p53-deficient or replication-stress-high cells**, in cell lines and xenografts; the one sarcoma-specific crosslinker datum (4HC in 4 RMS lines) is synergistic.
2. **Antagonism / protection** is documented **only** as (a) arrest-before-WEE1i protecting p53-proficient cells, (b) CDK/CCNE1 loss lowering WEE1i sensitivity, (c) schedule-dependent sign reversal for non-alkylator pairs, (d) concurrent CDK4/6-arrest protecting from anthracyclines/taxanes. **None is WEE1i blunting an alkylator.**
3. **Neutral/negative:** TMZ + MK-1775 in GBM was null in vitro and in an orthotopic model (distribution-limited); the TNBC cisplatin phase II missed its endpoint; the RMS phase II part missed its endpoint.
4. **Therefore: both directions are documented in the literature as a whole; for the specific pair that matters here the net is unmeasured, and the best-supported expectation is non-blunting with a toxicity cost.**

---

## 1.6 The call — reasoning

1. **Mechanism points to the same compartment, same direction** (§1.4); I found no mechanism by which WEE1 inhibition removes alkylator-induced damage or protects the cycling bulk.
2. **The nearest datum** (4HC × AZD1775 in four RMS lines, full-text read) is synergy; it is `Preclinical-Cell`, concurrent, concentration-chosen by the authors, and **not ifosfamide** (4-hydroxyifosfamide/ifosfamide mustard untested).
3. **The antagonism that exists acts through arrest and through CDK/CCNE1 state**, i.e. it conditions *whether WEE1i works*, not whether it subtracts from an alkylator. It is **a hazard to WEE1i's own efficacy** (a CCNE1-low or arrested tumour is not WEE1-dependent) — and 35315355 itself shows A673/RH41 are not.
4. **The sign is schedule-set in at least four systems** (§1.5 B), so "no blunting found" is a statement about the literature's gaps, not a demonstration of safety. That is why the honest label is **UNTOUCHED (leaning potentiating) with the net `UNEXAMINED`**, not "POTENTIATES".
5. **The decisive harm is overlap**, documented with platinum, irinotecan, temozolomide and gemcitabine; with an oxazaphosphorine it is **unmeasured** — I do not assess it for anyone.
6. **What would change the call:** a WEE1/PKMYT1i × 4-hydroxyifosfamide result in a CIC-DUX4 or Ewing model that is **antagonistic** (→ BLUNT); CCNE1/CDK2 status of the index phenotype (unmeasured) — a **CCNE1-low** tumour removes the WEE1-dependence rationale entirely (→ the question becomes moot, not BLUNT); persister-compartment data (none).

## 1.7 Live clinical status — ClinicalTrials.gov API v2, read 2026-12-30 (`https://clinicaltrials.gov/api/v2/studies/<NCT>`, HTTP 200 for all 95 records; discovery via the v2 `query.intr` listing for ten search terms (adavosertib, AZD1775, MK-1775, azenosertib, ZN-c3, Debio 0123, lunresertib, RP-6306, PKMYT1, "WEE1 inhibitor"), then every record fetched individually; **no MCP connector, no `search_by_eligibility`; eligibility text not read**)

**`whyStopped` is quoted verbatim; null is null — no stop reason inferred (ADR-0013).** openFDA `drugsfda` returned **404 "No matches found"** for adavosertib, azenosertib, zedoresertib and lunresertib (2026-12-30): **no US-approved product located; EMA/PMDA not checked `[VERIFY]`; openFDA lags the Federal Register.**

| Programme | Trials returned | Live status (selected; `lastUpdatePostDate`) | `whyStopped` | Sarcoma condition named? | F / R |
|---|---|---|---|---|---|
| **Adavosertib / AZD1775 / MK-1775** | 61 records (class-assigned from the 89 inhibitor-named records) | 33 COMPLETED · 13 TERMINATED · 12 ACTIVE_NOT_RECRUITING · 2 WITHDRAWN · **1 RECRUITING** (`NCT02813135`, AcSé-ESMART, Gustave Roussy, upd. 2026-07-10, est. primary completion 2031-02, n = 472 est.; **adavosertib + carboplatin arm**). Three AstraZeneca phase 1 studies TERMINATED (last updated 2022-09: `NCT04949425` upd. 2022-09-02; `NCT04959266` upd. 2022-09-16; `NCT05008913` upd. 2022-09-06). Terminated for toxicity: `NCT03718143` (AML/MDS, upd. 2020-06-02). Terminated for combination toxicity: `NCT02381548` (adavosertib + belinostat, upd. 2026-01-30). | **AstraZeneca, three trials: "Study terminated because the clinical development programme for Adavosertib has been discontinued"** ⚠ **the programme IS discontinued per sponsor text; the registry gives no reason.** `NCT03718143`: "Safety concerns." `NCT02381548`: "Other - Adverse Events." Merck (`NCT01047007`, `NCT01076400`): business/enrolment reasons "not related to any concerns over product safety." | **Recurrent rhabdomyosarcoma** in `NCT02095132` (adavosertib + irinotecan, **COMPLETED**, n = 76, upd. 2023-09-26, results posted). `NCT02813135` lists "Pediatric Cancer" only. **No Ewing, no CIC-rearranged, no round-cell condition.** | **F4** (no manufacturer programme; only academic/NCI studies remain, mostly ACTIVE_NOT_RECRUITING) / **R-reason not assignable** from registry text — do not read as R1 |
| **Azenosertib (ZN-c3)** | 17 records | 6 RECRUITING (incl. **phase 3 `NCT07546500`** vs investigator-choice chemotherapy, cyclin E1-positive platinum-resistant ovarian, start 2026-04-17, upd. 2026-11-09; `NCT04516447` upd. 2026-12-28; `NCT06364410` with trastuzumab deruxtecan, NCI, upd. 2026-12-28) · 4 COMPLETED · 4 TERMINATED · 2 WITHDRAWN · 1 UNKNOWN | `NCT05682170` "Sponsor decision"; `NCT05743036` "Study terminated due to change in therapeutic landscape"; toxicity reasons on `NCT06015659` and `NCT06351332` (§1.5 C) | **Osteosarcoma**: `NCT04833582` azenosertib + gemcitabine, phase 1, **COMPLETED**, n = 31, upd. 2026-04-03, **no results posted**. No other sarcoma condition. | **F3** / R-reason not assignable (mixed: toxicity, landscape, sponsor) |
| **Debio 0123 = zedoresertib** (WEE1) | 6 records | **RECRUITING:** `NCT05765812` (**+ temozolomide**, GBM/astrocytoma, ph 1/2, upd. 2026-12-22, est. completion 2028-09) · `NCT04855656` (**lunresertib** ± RP-3500 or zedoresertib, advanced solid tumour, n = 464 est., upd. 2026-11-17) · `NCT06612203` ACTIVE_NOT_RECRUITING (+ sacituzumab govitecan, upd. 2025-12-05). **3 TERMINATED** (`NCT05109975` monotherapy upd. 2026-06-23; `NCT03968653` + carboplatin upd. 2025-12-05; `NCT05815160` + carboplatin/etoposide SCLC upd. 2026-05-04) | **all three: "…concluded for strategic reasons"** (verbatim; not a stated safety reason) | **None.** | **F3** / R5-type *only if* "strategic" is read as commercial — **I do not infer it** |
| **Lunresertib = RP-6306 (PKMYT1)** | 5 records here + `NCT04855656` (counted under the Debio row) | `NCT04855656` **RECRUITING** (above); `NCT05601440` RECRUITING (CCTG phase 2, ER+/HER2− breast, upd. 2026-12-14); `NCT05605509` COMPLETED (upd. 2026-02-06); `NCT06107868` ACTIVE_NOT_RECRUITING (+ carboplatin/paclitaxel, TP53 ovarian/uterine, upd. 2026-06-10); `NCT05147272` and `NCT05147350` **TERMINATED** (gemcitabine; FOLFIRI; upd. 2025-12-05) | **"Sponsor decided to terminate the study"** (both; verbatim) | **None.** | **F3** / R not assignable |

⚠ **No WEE1/PKMYT1 inhibitor trial returned in this search names Ewing sarcoma, a CIC-rearranged sarcoma, or any round-cell sarcoma as a condition.** `NCT04833582` (osteosarcoma) and `NCT02095132` (rhabdomyosarcoma) are the only sarcoma conditions. **Not searched:** EU CTIS/EudraCT, WHO ICTRP, PMDA, EMA, expanded-access registries, `NCT06820957`-type closures of other classes (not in scope tonight).

## 1.8 What I think Sim 52 needs — **named, not run** (I ran no DepMap/GDSC computation)

1. **Which cohort and assay each number rests on, per ADR-0031:** *WEE1* (and *PKMYT1*, *CCNE1*, *CDK1*, *CDK2*, *CHEK1*, *ATR*) **CRISPR gene effect over the 27 Ewing-labelled CRISPR lines** and **expression over the 24 Ewing expression lines**, with **`n_both` = 17** for any joint statement; the 3 CIC-labelled lines contribute **expression only**, individually (TE441T / NCC-CDS1-X1-C1 / NCC-CDS1-X3-C1) and as **2 patients**.
2. **The discordance to test directly:** Ponce 2022 finds no viability loss on WEE1 knockdown in **A673**; night 17 reports *WEE1* dependent in 100% of 1,103 lines. **Report A673's own *WEE1* gene-effect (and the Ewing distribution) and say whether "non-selective" survives.** *WEE1* being pan-essential means it **cannot discriminate CIC from Ewing** — the useful read is **within-Ewing association with a replication-stress/CCNE1 axis, direction-only at `n_both` = 17** (needs |ρ| ≈ 0.48 for p < 0.05 at that n, per night 17).
3. **GDSC/PRISM drug columns:** if any adavosertib (AZD1775) or azenosertib column exists, the useful contrast is **sensitivity vs *CCNE1* expression within Ewing/sarcoma-lineage lines** (Ponce's own biomarker claim) — declare estimator, floor and pseudocount first (ADR-0030); **do not read a GDSC "alkylator × WEE1i" interaction as measured — GDSC/PRISM are single-agent screens** (a combination is not in them).
4. **Do not infer a stop reason, and do not read any pan-cancer correlation as the WEE1 × alkylator interaction** — that interaction has no resource I know of.

---

# PART 2 — Night-17 candidates: which still stand, and what is new

Night 17's file (`v7/synthetic-lethality.md`) was never merged into `v3-summary-v7.md` §9.1. One line per candidate; **I do not re-derive it.** `KILLED`/`STALLED` rows are **not** restated as live.

## 2.1 Status of the night-17 candidates

| # | Night-17 candidate | Status tonight | Register row | F / R | Why |
|---|---|---|---|---|---|
| 1 | **GPX4/FSP1 axis (+ HDACi sensitiser)** | **STANDS as written** — Ewing-proxy dependency 0.9, persister-selectivity ≤ 0.15, alkylator call UNTOUCHED with the shared-glutathione safety unknown; K-V7-A disclosure stands | none (not registered) | F5 / R0 (HDACi F3) | nothing new read; no tonight data bears on it |
| 2 | **CDK4/6i × GPX4i — BLUNT hazard** | **STANDS but its sign is now shown to be schedule-conditional; confidence trimmed 0.35 → 0.30** (see 2.2) | none | F2 / R2 | concurrent-arrest antagonism is sourced only in TNBC (22751436, 22733811); two sources now point the other way when arrest is reversible/ordered after damage (28619757 sarcoma lines; 32109375 PDAC) |
| 3 | **ATR / CHK1 / WEE1** | **WEE1 line superseded by Part 1; ATR/CHK1 rows stand.** Night 17 grouped two *different* WEE1 routes: the **CIC route is CCNE1/CDK2-driven** (35315355) and the **Ewing/FET route is EWS::FLI1→*CHEK1* / FET→ATM-impairment** (38506712; 41811428). They do not share a marker. | none | F3 / R2-provisional | trial rows `NCT05071209`, `NCT05275426` **not re-read tonight** (carried, `[VERIFY]`) |
| 4 | **SLFN11-loss state (ATR/CHK1i; GPL arm)** | **STANDS**; moot if *SLFN11* positive (predicted 0.937, never measured) | none (the Ewing EZH2→SLFN11 lever is `L-V3-SLFN11`, **KILLED, not restated**) | F5 / R0 (GPL) · F3 (ATR) | unchanged |
| 5 | **BH3-mimetic sublethal-MOMP persister seeding** | **STANDS as a hazard to the held MCL1 line** (durability, not acute response) | none | F4–F5 (carried) | unchanged |
| — | PRC2 dependency; EZH2→SLFN11 on the Ewing branch | **`KILLED` (`L-V3-PRC2dep`, `L-V3-SLFN11`) — not re-opened** | existing | — | — |

## 2.2 What is new tonight (beyond WEE1 itself)

**N-1. The CDK4/6 sign question is now documented in both directions *inside sarcoma lines*** — and the PDAC precedent points the other way from how it has been read (Part 1 §1.5 B).
`Preclinical-Animal` (28619757: Rb-positive sarcoma lines SK-LMS1 and HT-1080, leiomyosarcoma PDX; reversible palbociclib G1 arrest followed by release sensitises to doxorubicin and AZD1775). Mechanism: arrested cells re-enter S/G2 synchronised; S/G2-acting agents then act on a poised population. **Evidence in CIC-DUX4 specifically: none.** Directness P2 (sarcoma, non-round-cell). **Alkylator call: unchanged BLUNT-hazard-at-concurrency, POTENTIATION-possible-at-release; for a crosslinker it is unsourced in either direction** `[VERIFY]`. Confidence the BLUNT direction applies to a crosslinker in this phenotype: **0.30** (was 0.35). Falsifier: arrest–release in round-cell lines shows no change in 4-hydroxyifosfamide kill relative to concurrent. This is a **trim and a re-labelling, not a retraction.**

**N-2. PKMYT1 (Myt1) is the WEE1 paralog and is the documented route of acquired adavosertib resistance** (31594837: Myt1 higher in intrinsically resistant cells and after short-term adavosertib; Myt1 knockdown restores sensitivity; `Preclinical-Cell`, cancer broadly). **PKMYT1 is activated by cisplatin in osteosarcoma cells and its inhibition synergises with cisplatin** (40393983, above). **PKMYT1 inhibition is synthetically lethal with CCNE1 amplification and synergises with an ATR inhibitor in CCNE1-amplified ovarian/endometrial xenografts** (40169546; `Preclinical-Animal`, cancer broadly). Mechanism: Myt1 phosphorylates CDK1 at T14 (and Y15), a redundant brake on cyclin B–CDK1 at the G2/M transition; with WEE1 blocked, Myt1 holds the brake. **Evidence in CIC-DUX4: none direct.** The CCNE1 logic is the same CCNE1-gating as for WEE1 — so a PKMYT1 inhibitor is a *second* inhibitor class to which the §1.6 conditions apply, not an independent lever. F3 (lunresertib; Part 1 §1.7) / R not assignable.

**N-3. Ewing-class WEE1 sensitivity is state-dependent, not uniform** (36394520, `Preclinical-Animal` PDX validation): one group of Ewing tumour cells has high basal replication stress, low WEE1/RAD21 and is WEE1-inhibitor-sensitive; the other has low replication stress, **high** WEE1 and is **insensitive**; matched primary and metastatic tumours differed. **That supports a CCNE1/replication-stress gate in Ewing too** — consistent with 35315355's A673 negative. It also means **"Ewing-proxy WEE1 dependence" cannot be read as a flat property of the proxy cohort.**

## 2.3 Ranked summary (defensibility as written; **not a testing recommendation; does not prune Part 3**)

| Rank | Candidate | Tier | Directness | Compartment | Alkylator call | Fusion | F / R | Transfer confidence |
|---|---|---|---|---|---|---|---|---|
| 1 | **WEE1/PKMYT1 inhibition (new this night; Part 1)** | Preclinical-Cell/Animal | **CIC-class P0-discounted (2 lines); Ewing P1 mixed/negative** | **bulk** | **UNTOUCHED, leaning potentiating; net `UNEXAMINED`; toxicity overlap documented** | **driver-contingent (CCNE1-gated)** | F3–F4 / R not assignable | ≤ 0.2 |
| 2 | GPX4/FSP1 (+HDACi) | Preclinical-Cell (Ewing) / Animal (other cancers) | P1 / P3–P4 | both; selectivity unestablished | UNTOUCHED (GSH-pool unknown) | agnostic in mechanism; Ewing-checked only | F5 R0 / HDACi F3 | dep 0.9 · persister ≤ 0.15 |
| 3 | ATR/CHK1 (Ewing route) | Preclinical-Cell/Animal | P1 (FET/EWS::FLI1) | bulk | potentiates, no BLUNT | **fusion-contingent** | F3 R2-prov. | ≤ 0.2 |
| 4 | SLFN11-loss state | Preclinical-Cell | P1–P4 | resistant/relapse | UNTOUCHED | Ewing; CIC *SLFN11* floor (mRNA) | F5 R0 / F3 | 0.2 |
| 5 | BH3 persister seeding (hazard) | Preclinical-Cell/Animal | P3–P4 | generates reservoir | UNTOUCHED acute; **HAZARD durability** | agnostic | F4–F5 | 0.2 |
| 6 | CDK4/6i × GPX4i / arrest–release | Preclinical-Cell/Animal | P2–P4; CIC unmeasured | bulk → arrested | **BLUNT hazard at concurrency; sign schedule-set** | agnostic (CIC unmeasured) | F2 / R2 | hazard **0.30** |

---

# PART 3 — Forward Hypotheses (golden rule 5; `Theoretical`/`Mechanistic`; never pruned by any F-band)

- **[Forward Hypothesis] FH-W1 — The WEE1 × alkylator sign in a round-cell model is set by the CCNE1/CDK2 state of the cell, not by the alkylator: WEE1 inhibition potentiates 4-hydroxyifosfamide in CCNE1-high round-cell lines and is neutral or antagonistic in CCNE1-low lines.**
  *Mechanistic basis:* CIC::DUX4 → CCNE1 → CDK2 hyperactivity → replication stress → WEE1-held G2 arrest (35315355, 31329165); WEE1i sensitivity falls with CCNE1/CDK1/CDK2 knockdown (35315355) and with CDK2 loss/roscovitine (24179152); CCNE1-low A673/RH41 are WEE1-knockdown-insensitive (35315355). An ICL-bearing cell in G2 relies on the same checkpoint. `Mechanistic`.
  *Test (laboratory design only; not a sequencing proposal for any person):* 2 × 2 × 2 in NCC_CDS1_X1_C1, NCC_CDS2_C1 and two Ewing lines of contrasting replication-stress state (36394520): ± CCNE1 knockdown/overexpression × 4-hydroxyifosfamide × adavosertib or PKMYT1i, **concurrent and pre-/post-exposure arms both included so the sign is measured rather than assumed**; Chou–Talalay CI, γH2AX, pH3, clonogenic readout; report biological replicates.
  *Falsifier:* CI > 1.1 in CCNE1-high lines, or CCNE1 manipulation does not move the sign.
  *Why untested:* no study pairs a WEE1/PKMYT1 inhibitor with an oxazaphosphorine metabolite in any round-cell model; the one RMS 4HC screen (27324022) was concurrent, four lines, no CCNE1 stratification.

- **[Forward Hypothesis] FH-W2 — Alkylator survivors up-regulate PKMYT1 (Myt1) to buffer CDK1, making them WEE1-inhibitor-refractory but dual-WEE1/PKMYT1-sensitive — a persister-state dependency distinct from the bulk's.**
  *Mechanistic basis:* cisplatin activates PKMYT1 in OS cells (40393983); Myt1 up-regulation is the acquired-resistance route to adavosertib (31594837); CASE-BASELINE §4 reservoir = slow-cycling, epigenetic. Connects FH-SL7 and FH-SL9 (night 17). `Mechanistic`.
  *Test:* isolate survivors of graded 4-hydroxyifosfamide exposure in Ewing and CIC-labelled lines; read *PKMYT1*/*WEE1* protein, p-CDK1 T14 vs Y15, and WEE1i vs PKMYT1i vs dual sensitivity versus the non-surviving bulk; **name the assay and report `n_lines` and `n_patients`** (ADR-0033).
  *Falsifier:* survivors show no PKMYT1 rise or are equally sensitive to WEE1i as bulk.
  *Why untested:* no round-cell persister model exists (night-17 §8.1); the Myt1 paper used adavosertib-selected cells, not alkylator survivors.

- **[Forward Hypothesis] FH-W3 — In round-cell lines, a reversible CDK4/6 arrest *followed by release* sensitises to crosslinker and WEE1i killing (as in Rb-positive sarcoma lines and leiomyosarcoma PDX, 28619757 — doxorubicin and AZD1775 were the agents tested, not a crosslinker), whereas *concurrent* arrest blunts it (as in TNBC, 22751436); the CIC branch's *CCND2*/*CCNE1* bypass (`L-V1-CDK-BRANCH-RESISTANCE`) predicts that **neither** arm works there.**
  *Basis:* 28619757 vs 22751436/22733811; 32109375 (post-cytotoxic CDK4/6i cooperates in PDAC via HR-protein repression); branch signature (night 16).
  *Test:* arrest-release × 4-hydroxyifosfamide × WEE1i in an RB-proficient Ewing line and the CIC-labelled lines; include RB1/CCND2/CCNE1 readout.
  *Falsifier:* release-arm does not exceed the concurrent-arm in either branch. `Theoretical`.
  *Why untested:* no CDK4/6i arm has been paired with an oxazaphosphorine in any round-cell model.

---

# PART 4 — Atypical-case notes (golden rule 9; "fusion-agnostic" is CHECKED, not assumed)

| Entry | Contingency | Applies if no confirmed fusion? |
|---|---|---|
| WEE1 / PKMYT1 inhibition | **CIC::DUX4 → CCNE1 (direct, ChIP/reporter; 31329165) → replication stress**; no CIC-DUX4-independent source of the same state tested | **Driver-contingent.** Applies on D1/D2 (~0.36–0.42); silent on D3 unless CCNE1 is high through another route; **D4 (Ewing/phenocopy): A673 and RH41 insensitive in the one paper, Ewing subset-dependent (36394520)**; **D5: no data.** CCNE1 of the index phenotype is **unmeasured**. |
| POLE dependence (40760094) | direct CIC::DUX4 target | **driver-contingent**, and `GSE279467` is **siPOLE, not a fusion knockdown** (ADR-0038) |
| ATR/CHK1 (Ewing route) | EWS::FLI1→*CHEK1*; FET→ATM impairment | **fusion-contingent** |
| GPX4/FSP1 | metabolic; Ewing-checked; CIC expression-only | plausibly; unmeasured off Ewing |
| SLFN11-loss | conditional on *SLFN11* status | moot if *SLFN11* positive (predicted, unmeasured) |
| CDK4/6i arrest–release | RB-function-dependent | CIC branch unmeasured; sign schedule-set |

---

# PART 5 — What I Could Not Establish

1. **Any WEE1/PKMYT1 inhibitor × ifosfamide / cyclophosphamide / 4-hydroxyifosfamide result in any model.** *Searched:* PubMed (~20 queries: WEE1/adavosertib/AZD1775/MK-1775/azenosertib × cyclophosphamide, mafosfamide, 4-HC, ifosfamide, alkylating, crosslink, temozolomide, melphalan, mitomycin, platinum, sequence/schedule/antagonism); ClinicalTrials.gov v2 (ten inhibitor search terms, 95 records fetched individually). *Not searched:* Embase/Scopus, bioRxiv/medRxiv beyond PubMed's preprint indexing, conference abstracts (ASCO/CTOS/ESMO), the ADVL1312 and ESMART supplementary data, the supplementary files of 40760094 and 35315355, and 4-hydroxyifosfamide specifically (the one datum is 4HC, the cyclophosphamide metabolite). **A nil in these is "not found in X, Y; Z not searched", never "does not exist."**
2. **Whether the 4HC × AZD1775 synergy is schedule-dependent, p53-dependent, or reproduces in vivo** — the screen was concurrent, 4 lines, 72 h; p53 status of the lines not read.
3. **Whether the index phenotype is CCNE1-high**, WEE1-dependent, p53-wild-type or p53-mutant — all unmeasured (`CASE-BASELINE.md` carries none). CCNE1 Δ +4.8152 is a CIC-DUX4-primary-tumour comparison (`L-V1-CDK-BRANCHDIFF`), not this tumour.
4. **What the supplementary figures of 35315355 show** (n of biological replicates for A673/RH41 WEE1 knockdown; knockdown efficiency). A673 insensitivity rests on a **text statement** and an siRNA read-out; **CRISPR essentiality in DepMap says WEE1 is essential in nearly every line** — unreconciled (§1.8).
5. **What the erratum 33049208 corrected** — the record has no abstract; I read the abstract of the original only.
6. **The stop reason for the adavosertib programme.** The sponsor's registry text states discontinuation of the programme; it states no reason. Toxicity signals are documented elsewhere (§1.5 C) but are **not** the stated reason.
7. **EU CTIS/EudraCT, WHO ICTRP, EMA, PMDA status** of every inhibitor; openFDA returned no record (404), which is "not found in openFDA `drugsfda`", not "unapproved everywhere" — `[VERIFY]`.
8. **Full text of any paper beyond 40760094, 35315355, 27324022, 32010435.** Every other figure (concentrations, n, route, species) is abstract-level `[VERIFY]`.
9. **Persister-compartment behaviour of WEE1i/PKMYT1i** — no data in any round-cell resource (night-17 §8.1).
10. **Estimator/declaration note.** I ran **no** statistic tonight; the only numbers reported are the cited papers' own and registry fields read verbatim. No pseudocount, estimator or floor applies (ADR-0030).

**Red team (ADR-0017), one pass.** *Load-bearing assumption:* that the alkylator kill and the WEE1-dependent state share a compartment (S/G2, replication-stressed) so that WEE1i adds rather than subtracts; if the tumour's chemo-response runs through a mechanism where cells are *held* out of S/G2, the sign could flip. *Disconfirmation searched as hard as support:* the entire §1.5 B table; the sequence/antagonism queries; the Nutlin, CDK2-antagonism, AKTi-sequence, DNA-repair-status, TMZ-null and TNBC-cisplatin-miss papers — **none is alkylator × WEE1i antagonism, and I report that as absence of found evidence, not evidence of absence.** *Alternative outside V3:* persister generation by alkylators and PKMYT1/Myt1 buffering (FH-W2) belongs with a possible supplementary "persister biology" team (not a fifth vector) — flagged again, as night 17 did. *Flip test:* the call is **driver-/CCNE1-contingent**; if the index phenotype is CCNE1-low the WEE1 question is moot, not BLUNT. *Steer audit:* the brief's framing tested, not confirmed, in two places — (i) the WEE1 pointer to 40760094 is correct as a location but **the paper contains no WEE1 experiment**; (ii) the CDK4/6 precedent (32109375) is **potentiating, not blunting**, in its own abstract. I report both disagreements with the framing rather than conforming to it.

---

# PART 6 — PROPOSED REGISTER ROWS (for the lead/orchestrator; **I edited no register, ranking or index file**)

| Proposed row | Statement | Night | Confidence (basis) | Tier | Independent? | Kill criterion |
|---|---|---|---|---|---|---|
| **L-V3-WEE1-SOURCE** | PMID 40760094 contains **no WEE1 experiment**; its WEE1/CCNE1 sentence is cited from refs [6] (31329165) and [7] (35315355). The WEE1 evidence in this tumour class is 35315355: **2 patient-derived lines, adavosertib monotherapy, xenograft ORR 7/8 and 6/6, A673 and RH41 insensitive to WEE1 knockdown.** | 20 | **0.95** (full text read via PMC efetch HTTP 200; supplementary not opened) | Preclinical-Cell/Animal | n/a — first row, reading fact | a WEE1 experiment appears in 40760094's supplementary files |
| **L-V3-WEE1-ALKYLATOR-NET** | Net of WEE1/PKMYT1i on the alkylator response of this phenotype is **`UNEXAMINED`**; call UNTOUCHED leaning potentiating; P(BLUNT) ≤ 0.08; closest datum is **4HC × AZD1775 synergy in 4 RMS lines**; no ifosfamide, no in vivo, no sequence arm | 20 | **0.08** that WEE1i blunts the alkylator kill (basis: mechanism + absence of any antagonistic alkylator datum; **absence ≠ evidence of absence**) | Preclinical-Cell | **YES — Direction** (an attempt to find antagonism, not to reproduce) | a published WEE1/PKMYT1i × 4-hydroxyifosfamide/ifosfamide-mustard CI > 1.1 |
| **L-V3-WEE1-CCNE1-GATE** | WEE1 dependence is **CCNE1/CDK1/CDK2-gated** (CIC lines) and **absent in A673/RH41**; Ewing is replication-stress-state dependent (36394520). Driver-contingent; index-phenotype CCNE1 unmeasured | 20 | 0.50 | Preclinical-Cell/Animal | Data (full-text vs night-18's expression layer) | CCNE1-low CIC-labelled lines remain WEE1i-sensitive |
| **L-V3-CDK46-PRECEDENT-SIGN** | PMID 32109375 reports **potentiation** (CDK4/6i after cytotoxic → impaired tumour recovery), not blunting; documented blunting is 22751436/22733811 (TNBC, concurrent); sarcoma-line evidence points the other way (28619757). Trim night-17 hazard 0.35 → 0.30 | 20 | **0.90** that the abstract says what I report (abstract-level; erratum unread) | Preclinical-Cell/Animal | Method (source reading) | full-text of 32109375 shows an arm in which CDK4/6i reduces a cytotoxic's effect on tumour cells |
| **L-V3-WEE1-STATUS-20261230** *(perishable)* | Adavosertib: **sponsor-discontinued programme** per AstraZeneca registry text; azenosertib, Debio 0123 (zedoresertib), lunresertib clinical-stage; **no WEE1/PKMYT1 trial names Ewing, CIC-rearranged or round-cell sarcoma**; `NCT05765812` (zedoresertib + temozolomide) and `NCT04855656` recruiting | 20 | 0.9 (live, 95 records) | n/a | Data | any inhibitor trial adds a round-cell/Ewing/CIC condition |
| **L-V3-MYT1-BUFFER** *(forward)* | FH-W2 | 20 | 0.15 | Mechanistic | Direction | alkylator survivors show no PKMYT1 rise |

*Existing rows I did not touch and did not re-log:* `L-V3-SLFN11`, `L-V3-PRC2dep`, `L-D1-CRISPR-N0` (referenced as a constraint only; **no night is credited for restating it**), `L-V1-CDK-BRANCHDIFF` (referenced as the CCNE1 anchor), `L-V1-CDK-BRANCH-RESISTANCE`.

---

# PART 7 — Method record

- **Literature:** `scripts/pubmed_fetch.py` (NCBI E-utilities, live, this session) — ~25 queries; every PMID printed here came from those records. **Full text read:** 40760094 (PMC12436161), 35315355 (PMC8986087), 27324022 (PMC4965487), 32010435 (PMC6971956) via `efetch db=pmc` (all HTTP 200). All other PMIDs abstract-level. No record carried a retraction flag (PMID 33049208 is an erratum record, read as such). `research_models.py` **not used** (no scoring needed; navigation only). The only publisher front-end question did not arise: PMC delivered the body on the first request.
- **Registry:** `https://clinicaltrials.gov/api/v2/studies/<NCT>` for 95 NCT IDs, 2026-12-30, all HTTP 200; discovery by the v2 `query.intr` listing for ten search terms; **no MCP connector, no `search_by_eligibility`, no eligibility text read.** openFDA `drugsfda`, four queries, all 404.
- **Computation:** none (Sim 52 owns it).
- **Interaction screen (`sarcoma-chemo-interactions`):** no dietary compound advanced. Class-level drug note only: adavosertib is a **weak inhibitor of CYP1A2, CYP2C19 and CYP3A** (37394627, human probe-cocktail phase I); ifosfamide and cyclophosphamide are CYP3A4/2B6-activated prodrugs (skill table) — an in-principle PK route that is **unmeasured for these pairs and not applied to anyone's regimen**. P-gp, ROS-axis, CBR1/UGT: **not screened — out of scope.**
- **Grounding:** see §8.

## 8. Grounding (`scripts/openmed_ner.py --team v3-synthetic-lethality`)
**Ran, exit 0** (`--check`: runnable offline, all weights cached; Hub HTTP 200). Entities were supplied as 7 running sentences (not one-per-line, which merged spans on night 17), threshold 0.5; **89 TSV lines (88 spans) in `synthetic-lethality-grounding.tsv`**, one model (`oncology_detection_superclinical`) in the file. Per-entity confidences: drugs adavosertib 0.971, azenosertib 0.972, zedoresertib 0.966, lunresertib 0.971, ifosfamide 0.960, temozolomide 0.949, palbociclib 0.961; genes WEE1 0.926, PKMYT1 0.933–0.936, CCNE1 0.930, CDK1 0.910, CDK2 0.912, TP53 0.944, SLFN11 0.941, GPX4 0.947. **Weak / mis-typed:** *ZN-c3* typed **Organism** 0.806; *Debio* 0.558 and the rest of 'Debio 0123' not captured as one span; *4-hydroperoxycyclophosphamide* split into '4' + 'hydroperoxycyclophosphamide'; 'CDK4/6' split into 'CDK4' + '6'. **Grounding is not fact-checking and not tiering.**

---

## 9. Bibliography (every PMID below was fetched from NCBI E-utilities this session through `pubmed_fetch.py`)
**WEE1 / CIC::DUX4:** 40760094 (*Oncogene* 2025) · 35315355 (*JCI Insight* 2022) · 31329165 (*J Clin Invest* 2019).
**WEE1i × cytotoxic (potentiation):** 27324022 (*Cancer Chemother Pharmacol* 2016, RMS 4HC) · 23520471 (*PLoS One* 2013) · 20107315 (*Cancer Biol Ther* 2010) · 32010435 (*Ther Adv Hematol* 2020) · 25609063 (*Clin Cancer Res* 2015) · 42918484 (*Cancer Lett* 2026) · 40393983 (*Signal Transduct Target Ther* 2025) · 41585496 (*iScience* 2026) · 42338483 (*iScience* 2026) · 43046312 (*Mol Cancer Ther* 2026) · 39962391 (*BMC Cancer* 2025) · 42270776 (*Oncogene* 2026) · 36394520 (*Clin Cancer Res* 2023) · 39207225 (*Clin Cancer Res* 2024).
**Antagonism / sign / sequence:** 26431163 (*Oncotarget* 2015) · 24179152 (*Haematologica* 2014) · 29242354 (*Mol Pharmacol* 2018) · 27616351 (*Sci Rep* 2016) · 28296564 (*Cell Cycle* 2017) · 31185210 (*Cancer Cell* 2019) · 31594837 (*Cancer Res* 2019) · 40169546 (*Nat Commun* 2025) · 28619757 (*Mol Cancer Ther* 2017) · 22751436 (*Cell Cycle* 2012) · 22733811 (*J Biol Chem* 2012) · **32109375 (*Cancer Cell* 2020) and its erratum 33049208**.
**Clinical safety:** 27601554 (*J Clin Oncol* 2016) · 31857431 (*Clin Cancer Res* 2020) · 37081608 (*Cancer* 2023) · 38051741 (*Clin Cancer Res* 2024) · 33257427 (*Clin Cancer Res* 2021) · 39220748 (*BJC Rep* 2024) · 39820282 (*Clin Cancer Res* 2025) · 42172998 (*Eur J Cancer* 2026) · 37394627 (*Cancer Chemother Pharmacol* 2023) · 42647763 (*JCO Precis Oncol* 2026, read, not used for a claim).
**Ewing / FET (night-17 sources re-fetched):** 38506712 (*Clin Cancer Res* 2024) · 41811428 (*Cancer Res* 2026).
**Data:** ClinicalTrials.gov API v2 (95 NCT records, 2026-12-30); openFDA `drugsfda` (404 ×4, 2026-12-30); `CASE-BASELINE.md`, `v3-summary-v7.md` §9.4, `v7/synthetic-lethality.md`, `simulation-output/leads-register.md`, `simulation-output/translational-feasibility-layer.md` (read, not edited).
