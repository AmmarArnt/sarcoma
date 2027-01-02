# Evidence refresh — 2027-01-02 (night 23)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis.**
> `SCOPE.md` is normative and overrides this file. The unit of analysis is a **disease phenotype, not a
> person**.
>
> **Written by the orchestrator in the main thread while the two lanes worked — cheap verification before
> expensive simulation, which is the order this night was asked to work in.** It landed first and is
> complete.

**Window:** 2027-01-01 → 2027-01-02. **Lanes tonight:** **V1 Rate-Limiting** (mandatory — three-night
bound) and **`mrna-vaccine-research`** (drawn at random against V4 at equal staleness 2).

**Five sources ran, by curl. No connector was used and none prompted, because none was called.**

---

## 0. What this refresh cost, and what it bought

**Nine PMIDs read live from NCBI via `scripts/pubmed_fetch.py --query "<pmid>[uid]" --summary`. All nine
resolve, all nine carry abstracts, ZERO flagged** (no `Retracted Publication`, no `Expression of Concern`).
**One repository grep** over the five committed `sims/*/*_per_gene.csv` files, run **before** either lane was
dispatched, which is the ADR-0040 corollary applied in advance rather than retroactively — and it **changed
what tonight's headline paper means for this repository** (§2).

⚠ **No trial query was spent on `NCT06820957`.** It is `TERMINATED`, `whyStopped` *"Drug supply issues"*,
enrolment 2, last update **2026-10-05**; the catalog carries it correctly in four places including its
ADR-0013 R5 classification, re-verified by repository grep on night 22 and re-read live by two agents on
night 21.

---

## 1. Europe PMC (primary) — 39 hits in the window, 7 kept

| # | Item | Verified | What it is, and what it is worth here |
|---|---|---|---|
| 1 | **PMID 43262804** — *Cooperative suppression of the CDK4/6 and PI3K pathways provides a novel therapeutic approach for Ewing sarcoma*, Transl Oncol, doi 10.1016/j.tranon.2026.103190 | ✅ live, abstract, `pmc: null`, 0 flags | ⚠⚠ **It is a COMMENTARY, not primary data** — its own abstract reads *"Gloege et al. [1] conducted a high-throughput screen and discovered…"*. **Routed to V1** with an instruction to find and cite the primary source if the result is used at all. Content: **copanlisib (PI3Ki) × ribociclib (CDK4/6i)** synergy; *"ribociclib traps ES cells at the **G0/G1** checkpoint"*; *"froze tumor progression and extended survival in vivo"* with **rapid post-treatment rebound** indicating residual tumour-initiating / cancer-stem populations survive; authors' own framing is a ***"non-genotoxic concept for a maintenance or bridge therapy."*** ⚠⚠ **The G0/G1 trap IS this project's measured alkylator hazard described approvingly** — night 22's V3 lane holds CDK4/6 inhibition at **BLUNT / HAZARD 0.30 with the hazard as the headline** (E2F-module substrate loss **−0.80 to −1.65 log2** in 3 Ewing lines, 0.95 that the module falls; the link from module fall to alkylator kill still inference; documented blunting precedents are **anthracycline/taxane in TNBC, not alkylators**). ⚠⚠ ***"Maintenance or bridge therapy" is a SEQUENCING concept and `SCOPE.md` §4 forbids turning it into a start/stop/delay/substitute/sequence statement for any individual** — mechanism and the authors' published framing, cited as literature, are in scope; an instruction is not. ⚠ **`copanlisib` is stated in the abstract as WITHDRAWN FROM THE US MARKET — a perishable regulatory fact, flagged for live verification rather than carried.** ⭐ Cross-link nobody engineered: **Sim 61 already has a copanlisib arm** (night 22 §4.2) |
| 2 | **PMID 43263580** — *RHOH Is Transcriptionally Activated by EWS-FLI1 Through a GGAA Microsatellite in Ewing's Sarcoma Cells*, Cancer Genomics Proteomics, doi 10.21873/cgp.20626 | ✅ live, abstract, `pmc: null`, 0 flags | Real data in the **fusion-POSITIVE** setting: `RHOH` expressed in Ewing lines and patient samples, **nearly absent from mesenchymal stem cells**; knockdown of EWS-FLI1 **or** EWS-ERG reduced `RHOH` **and** `RAC1` mRNA while `RHOA`/`RHOB`/`RHOC` were **not** reduced; FLI1 bound upstream of `RHOH` with H3K27ac present in primary tumours; promoter activation ≈ 5-fold, **lost without the GGAA-microsatellite region**. ⭐ **Its value here is as the CONTRAST CASE, which is the most useful shape a fusion-positive paper can take in this repository: GGAA-microsatellite enhancer formation is an `EWSR1::ETS` mechanism that CIC-DUX4 does not use**, so it licenses a sharp pre-registrable prediction — *a target whose activation depends on a GGAA microsatellite should not be maintained on a CIC branch* — with a real falsifier. ⚠ **`RHOH` and `RAC1` are absent from every per-gene CSV on disk (checked tonight), so this needs a real read; the expressed bar is the right bar.** **`RHOH` in this phenotype is `UNEXAMINED`.** **Routed to V1** |
| 3 | **PMID 43261708** — *Molecular Mischief: EWSR1 Rearrangement Confounding Melanoma with Clear Cell Sarcoma*, Am J Dermatopathol, doi 10.1097/dad.0000000000003445 | ✅ verified live on **night 22** and not re-fetched tonight (carried, and said so) | **Already triaged on night 22 and the conclusion stands: it changes NO number.** Its one real use was to stress-test the POSITIVE half of `CASE-BASELINE.md` §2's asymmetry guardrail (*read a positive fusion call as support and an absent one as very nearly nothing*) — and the index phenotype has **no reported EWSR1 fusion at all**, so a caution about reading positive EWSR1 calls has nothing to attach to. **`n` = 2, case reports, MELANOMA.** **Not re-routed to a lane** |
| 4 | **PMID 43264206** — *Case Report: High-grade NTRK3-rearranged spindle cell neoplasm with an atypical FISH pattern and CDKN2A deletion*, Front Med, doi 10.3389/fmed.2026.2003682 | ✅ live, abstract, **PMC13928093**, 0 flags | ⚠⚠ **Kept as a DIAGNOSTIC-REASONING note and NOT routed to a lane, because the scan's own framing of it was wrong in one word that matters: it is a SPINDLE-cell neoplasm, not a "round-and-spindle cell" one.** The abstract is explicit — *NTRK-rearranged **spindle cell** neoplasms*, a **calf spindle cell tumour**, pan-TRK positive, S100/SOX10 negative, retained H3K27me3. **This is the second week running that a scan item reached a lane or nearly did on a read that the abstract contradicts** (night 22 §5.5 downgraded a YAP1::KMT2A routing for the same reason). ⭐ What survives is narrow and real: **an in-frame `SPECC1L` exon 6::`NTRK3` exon 14 fusion was found by RNA-based NGS in the primary while DNA-based NGS additionally reported `STK39::NTRK3` whose transcript was NOT identified in the available RNA-NGS data** — a clean worked instance of the DNA-call-without-RNA-confirmation problem that sits underneath this project's own driver question, and the authors say the use of different specimens for FISH and NGS *"precludes direct correlation."* ⚠ **`CDKN2A/B` deletion here is an MPNST-mimic context, not a CIC-branch datum** — night 22 left `CDKN2A` **partly closed at best** on this branch (transcript detected in 14/14 CIC-DUX4 biopsies, median 5.00, ⚠ **against the array's own 10th PERCENTILE, an imported convention and NOT a calibrated detection limit**, and **detection is not p16 function**). **Nothing here moves that** |
| 5 | **PMID 43261166** — *Costimulatory molecule-related gene-based prognostic signature and immune characteristics in osteosarcoma*, Arch Med Sci, doi 10.5114/aoms/218150 | ✅ verified live on **night 22**, carried tonight | **Already triaged and already found not to clear this project's bar**: no external validation cohort named, drug "sensitivity" is **CellMiner PREDICTION not measurement**, and the validation is **qRT-PCR of three genes in cell lines**, which validates expression rather than prognosis. **Not re-routed** |
| 6 | **PMID 43262778** — *Injectable multifunctional platforms for osteosarcoma management, immunomodulation and simultaneous bone regeneration*, Biomater Adv, doi 10.1016/j.bioadv.2026.215375 | ✅ live, abstract, `pmc: null`, 0 flags | ⚠ **It is a REVIEW and says so — *"The current review provides a concise overview…"*.** Local hydrogel delivery for **post-surgical bone defects**. **Routed to the mRNA lane as a delivery-route reference with an explicit instruction NOT to spend real budget on it**: the burden in this phenotype is **LUNG, not bone**, `L-MRNA-OSTEO-DELIVERY-NIL` already exists, and night 22 rejected a hydroxyapatite-targeting item for exactly this reason. **A recorded checked-negative is the correct output here and is worth more than a stretch** |
| 7 | **PMID 43265143** — *QUEST: a prospective longitudinal multicentre HRQoL study in over 500 patients with newly diagnosed sarcoma (NL + UK)*, EClinicalMedicine, doi 10.1016/j.eclinm.2026.104424 | ✅ live, abstract, **PMC13931803**, 0 flags | Disease-level HRQoL trajectories over the first two years, five Dutch and three UK sarcoma centres. **Background; no mechanism, no molecular content, and nothing this repository ranks.** **Not routed.** Recorded so the next night does not re-triage it |

---

## 2. PubMed — 21 hits, 7 not held by Europe PMC, 4 kept

### ⭐⭐⭐ The night's most relevant item, and the repository already held a measurement that speaks to it

**PMID 43265454** — *"An epitranscriptomic barrier to antigen presentation disrupts coordinated tumor
immunity in osteosarcoma"*, **Science Advances** 2027, doi **10.1126/sciadv.aej2660**.
✅ **Read live from NCBI today: resolves, carries an abstract, `pmc: null`, zero flags.**

**What it reports, from the abstract:** the RNA demethylase **ALKBH5** is a **tumour-intrinsic
epitranscriptomic suppressor of antigen presentation and immune surveillance** in osteosarcoma; it is
**amplified and overexpressed** there; **its depletion triggered tumour regression in syngeneic and
humanized models** through restoration of a coordinated antitumour immune programme. Mechanistically
**ALKBH5 sustained MYC while destabilizing NLRC5, thereby blocking NLRC5-dependent enhanceosome assembly at
MHC-I gene promoters and suppressing antigen presentation.** Loss of ALKBH5 **restored MHC-I** and induced a
**CCL5-centred** immune-permissive programme; a division of labour followed — **B cells** acquired an
antigen-presenting phenotype required for priming, **NK cells** emerged as the dominant cytotoxic effectors,
**CD8+ T cells** transitioned to a **stemlike memory** state conferring durable protection against
recurrence. **Immunopeptidomics revealed highly expressed unmutated tumour-associated antigens plus
aberrantly expressed tumour-specific antigens, several eliciting robust antigen-specific responses,
"marking them as bonafide vaccine candidates."**

⭐⭐ **Why it was given to both lanes: antigen presentation is the exact bottleneck the immunotherapy goal
hits in a genomically quiet, neoantigen-poor subtype, and an epitranscriptomic barrier is a REVERSIBLE one —
it does not require a mutation.** The mRNA lane owns the antigen-presentation half; V1 was given only the
**MYC** clause, at the weight one clause of someone else's abstract supports.

### ⭐⭐ The grep that was run BEFORE dispatch, and what it found

ADR-0040's corollary says to grep `sims/*/*_per_gene.csv` for a gene **before** pre-registering a criterion
about it. Night 22 ran it retroactively in two lanes and it would have caught something both times. **It was
run here first, across all five committed per-gene CSVs (sims 43, 44, 46, 47, 49):**

- **`ALKBH5`, `METTL3`, `METTL14`, `YTHDF1`, `FTO`, `RHOH`, `RAC1` — absent from every per-gene CSV on disk.**
- ⭐⭐ **`NLRC5` IS PRESENT** — `sims/46-b7-family-branch-split/sim46_per_gene.csv`, panel role
  `CLASSI_CONTEXT`, probeset `84166_at`, committed since night 18:

| Arm | Figure |
|---|---|
| **Primary tumour tissue** (GSE60740, 14 CIC-DUX4 vs 7 comparator) | CIC median **3.6728**, comparator median **5.6331**, **Δ −1.9603**, **Cliff's δ −0.8776**, **Mann-Whitney p 0.000516**, margin above floor **1.5182**, `tissue_cic_above_cmp_max` **False** |
| **DepMap lines** | Ewing median 0.8196, Ewing max 4.7613, **CIC median 1.2928, Δ +0.4732**, per-line CIC values **1.4594 / 0.4330 / 1.2928**, 1 of 3 below the Ewing median, 0 of 3 above the Ewing max |
| **Arm C** (`IB120` shRNA vs empty vector) | median 3.6222, **Δ −0.0506** — materially unmoved |

⚠⚠ **Read against the right bar before anyone builds on it, which is the whole of ADR-0040: `3.6728` sits
essentially AT night-22 Sim 59's EXPRESSED bar of `3.6732` on the same array and platform — one
ten-thousandth below it. On the operative bar `NLRC5` in CIC-DUX4 primary tumours is MARGINAL: not clearly
expressed and not clearly absent.** A criterion written against a **background floor** (≈ 2.16 on this array)
would have cleared comfortably and said nothing, which is exactly the `K-56-B1` defect the ADR was minted
for.

⚠⚠ **The tissue and line arms point in OPPOSITE directions** — tissue **δ −0.88 against the comparator**,
lines **+0.47 against Ewing**. **A discordance to report, not to resolve by preferring one arm.**

⚠⚠ **And the confounder that must be named in advance, because bulk tissue cannot assign a transcript to a
compartment: `NLRC5` is expressed by immune cells, so a lower bulk `NLRC5` in tumour tissue is equally
consistent with a LOWER IMMUNE INFILTRATE as with tumour-intrinsic suppression. No deconvolution was run.**
This is the same confounder clause that kept Sim 59's non-firing verdict reading *"the CDH4 route is NOT
CLOSED"* rather than *"CDH4 is expressed on the tumour cells"*, and it is why the figures above are recorded
as **a starting point with a named alternative explanation, not as a finding.**

### Bounds on the Science Advances paper, stated before either lane could overreach

- ⚠ **OSTEOSARCOMA is not this subtype.** It is not round-cell, and this project has twice in one week had to
  down-weight an osteosarcoma paper (the costimulatory signature above; the CDH4 reagent paper's U2OS datum).
- ⚠ **The antigens are ITS antigens, found by ITS immunopeptidomics.** None is established in any round-cell
  tumour.
- ⚠ *"Amplified and overexpressed"* is a statement about **osteosarcoma copy number**, not about CIC-branch
  biology. **`ALKBH5` is not on disk here at all.**
- ⚠ **ALKBH5-depletion tumour regression is a GENETIC depletion in mouse models, not a drug.**
- ⚠⚠ **MHC-I restoration is not a win on its own, and this lane already knows it: night 21's Sim 55 found
  `CD274` moving OVER `HLA-B`, so the V3 → V4 bridge's WARNING half is better evidenced than its PREMISE. An
  MHC-I route is reported as a TRADE-OFF.**

### The other three PubMed keeps

| Item | Verified | Verdict |
|---|---|---|
| **PMID 43265078** — *Radiation therapy for breast cancer in patients with Li-Fraumeni syndrome: a single institution cohort*, Clin Transl Radiat Oncol, doi 10.1016/j.ctro.2026.101394 | ✅ live, abstract, **PMC13931680**, 0 flags | **Background only, and the paper bounds itself better than the scan did.** 39 patients, 21 irradiated, median follow-up 95 months: **no radiation-induced sarcoma after breast irradiation**, subsequent malignancies 48% irradiated vs 44% not (**p = 1.0**), RT not significantly associated with OS (**HR 0.56, 95% CI 0.19–1.67, p = 0.29**) — and its own conclusion states *"only a large excess risk could have been detected; a clinically meaningful increase cannot be excluded."* ⚠ **It is a TP53-germline-host radiosensitivity question in BREAST cancer, and the repair-proficiency question in this repository is about the TUMOUR's response to ALKYLATORS. Kept as background, routed to no lane** |
| **PMID 43264321** — *Profilin 1 loss disrupts nuclear envelope architecture and genome stability transcriptional programs*, Front Cell Dev Biol, doi 10.3389/fcell.2026.2017258 | ✅ live, abstract, **PMC13928445**, 0 flags | ⚠ **Weaker than the scan's own framing, and the reason is in the abstract: the experiments are in `hTERT-RPE1` cells — a retinal pigment epithelial line, NOT a sarcoma.** The only osteosarcoma link is the background sentence *"PFN1 is often mutated in osteosarcoma."* The transcriptomic result is *"coordinated dysregulation of pathways…including the G2/M checkpoint, chromosome segregation, DNA replication and DNA repair"* — ⚠⚠ **a gene-set-level read-out in PFN1-knockout clones, i.e. precisely the class of signal night 22's Sim 57 showed cannot be separated from proliferation at transcript level.** **Not routed.** Its axis is V2's and V2 is not a lane tonight |
| **PMID 43265059** — *A spatially engineered hydrogel reconciles the paradox of eradication and regeneration for post-tumorectomy bone reconstruction*, Bioactive Materials, doi 10.1016/j.bioactmat.2026.12.012 | ✅ live, abstract, **PMC13931582**, 0 flags | Same note as item 6: **post-tumorectomy BONE reconstruction, and the burden here is LUNG.** Mechanism is a GOx/Prussian-blue staged antitumour-then-regenerative domain. **Routed to the mRNA lane only as a delivery-route reference with an explicit do-not-spend instruction** |

---

## 3. Preprints — a real, verified nil

**None.** The Europe PMC `SRC:"PPR"` query for the window returned **0** — bioRxiv and medRxiv indexed no
matching preprint on 1–2 January. ⚠ **Night 22's two preprints remain NOT PEER REVIEWED and may not be cited
at any tier while that is true.**

---

## 4. ClinicalTrials.gov — a real nil, verified rather than assumed

- **Broad `condition=sarcoma`, `LastUpdatePostDate ≥ 2027-01-01`: 0 records.** ⭐ **Verified as a real nil:
  the same query run from 2026-12-28 returns 29, so the date filter works and the registry simply posted
  nothing over New Year.**
- **Subtype query** (`CIC-DUX4` OR `CIC-rearranged sarcoma` OR `undifferentiated round cell sarcoma`):
  **5 records, all already known, none updated in the window** — `NCT05357768` (RECRUITING, the URCS global
  collaboration), **`NCT06820957` (TERMINATED, last update 2026-10-05** — re-queried on nights 21 and 22),
  `NCT06414434` (BTX-A51, ACTIVE_NOT_RECRUITING), `NCT02389244` (regorafenib, COMPLETED), **`NCT07089992`
  (pembrolizumab in ultra-rare sarcomas, RECRUITING**, last update 2026-07-28).
- **Nothing new to add to the trial catalog tonight, and both lanes were told not to re-run the sweep.**
- ⚠ **`search_by_eligibility` was not called and must never be called; no investigator named in any trial
  record is contacted.**

## 5. CTIS (EU) — a real nil

Both pages fetched (**114 sarcoma records**), **sorted on `lastUpdated` locally because CTIS accepts and
ignores its sort parameter**. **Newest record updated 23/12/2026 — nothing in the window.**

## 6. archive.org — the tenth consecutive nil

**0 items added in the window.** Query verified working: the same query over 2026-12-20 → 2027-01-02 returns
**38**, all of them the bulk AI-written *"Second Medical Opinion (2027)"* / *"Segunda Opinión Médica"*
series. ⚠ **Tenth consecutive night with nothing usable — spend no further budget there.**

## 7. Conference abstracts — out of season

**Not checked.** ASCO is late May/June, ESMO September/October, CTOS November.

---

> ⚠⚠ **A nil in five sources is a statement about FIVE SOURCES, never about the world** (ADR-0026). Four of
> tonight's five sources returned nils and every one of them was **checked for query validity** rather than
> reported as found-nothing.

---

## 8. What this refresh could NOT establish

- **Whether `copanlisib`'s US market withdrawal is current** — flagged as perishable and handed to the V1
  lane for live verification rather than carried from an abstract sentence. **The abstract is the source of
  the claim, not a regulatory record.**
- **Whether the Science Advances result transfers to a round-cell tumour in any direction.** Nothing in the
  paper is round-cell, and `ALKBH5` has never been measured on this branch.
- **Whether the lower bulk `NLRC5` in CIC-DUX4 primary tissue is tumour-intrinsic or infiltrate-driven.** No
  deconvolution exists here, and the confounder is named rather than resolved.
- **Anything about `IB120`'s cell-line provenance.** Night 22's four attempts are recorded as a **failure
  report, not a nil**, and nothing was retried tonight in the main thread. The only permitted wording remains
  ***"not in these three resources"***, never *"not a real line"*.
- **Tazemetostat's EMA status** — carried `[VERIFY]` from night 22, where the surface returned an error page.
  ⚠ Its **US** approval (NDA 211723, all three indications) was **withdrawn effective 2026-06-22** (Federal
  Register doc 2026-12367, 91 FR 37120–37121), and **openFDA lags the Federal Register**.

## 9. Identifiers: re-fetched versus carried

⭐ **The mitigation V3 invented on night 22 and every lane was told to copy, applied here first.**

- **RE-FETCHED LIVE TONIGHT (9):** 43265454, 43262804, 43263580, 43264206, 43265078, 43264321, 43262778,
  43265143, 43265059.
- **CARRIED from night 22 and not re-fetched (2), and said so rather than implied:** 43261708, 43261166.
- **CARRIED as repository facts, not re-fetched:** 40542203, 40760094, 31329165, 35315355, 28346326,
  36537582, 35178869, 43009441, 39713774, 21077648, 1623211 and the NCT set in §4 (`NCT06820957` resolved by
  repository grep on night 22; the other four from tonight's sweep).
- ⚠⚠ **Every one of the nine is abstract-level. An abstract is not full text, and night 22's one clear
  load-bearing citation defect was found precisely BY READING FULL TEXT.** Claims resting only on these stay
  `[VERIFY]` against the live full source (ADR-0020, `docs/09`).
