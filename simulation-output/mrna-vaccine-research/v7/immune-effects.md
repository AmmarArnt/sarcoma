# mRNA Vaccine Team — Immunological Effects (run v7, 2026-12-28)

**Role:** `mrna-immune-effects` · **Era B** (fusion-agnostic, host-level evidence; full weight per `CASE-BASELINE.md` §5a, but **no sarcoma-specific data were found for any claim below**, so Directness is P3–P4 throughout).

> **Scope (`SCOPE.md`, binding).** Unit of analysis is the disease phenotype class, not a person. Everything below is the published literature on vaccine/LNP immunology in general and cancer populations in general. Nothing here assesses any individual's vaccination, regimen or timing, gives a dose, or says to start/stop/delay/sequence anything. Exposure windows quoted from observational studies (e.g. "±100 days of ICI start") are **how those studies defined exposure**, not a timing recommendation. Questions about an actual person's medications or vaccination schedule belong with their treating oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing and the authority to act. *Research simulation / hypothesis generation only — not medical advice.*

## One-line summary
Peer-reviewed human data show (i) durable T-cell memory and a dose-count-dependent **IgG4 class switch** after repeated mRNA dosing, with *no* convincing evidence of clinically meaningful T-cell exhaustion or durable NK/IFN rewiring beyond ~6 months for BNT162b2; (ii) a **contested, probably largely confounded** retrospective signal that peri-ICI mRNA vaccination improves ICI outcomes (NSCLC/melanoma/RCC; no sarcoma data); (iii) BNT162b2 induces **little** anti-PEG antibody compared with mRNA-1273, and anti-PEG alters PEGylated-drug PK only above a high-titre threshold — direct human data on a *later PEG-LNP mRNA therapeutic* are **not found**; (iv) inflammation-driven CYP3A suppression is real, transient (days), but vaccine-specific and chemotherapy-specific human data are **not found**. *Deliberately excludes:* oncogenic-risk/genomic-stability questions (`oncogenic-risk.md`), reactogenicity/safety pharmacovigilance, and any application to an individual.

## Confidence
**Overall: medium-low.** Strong, replicated findings on IgG4 and T-cell persistence; everything about tumour immune context, ICI interaction and PK consequences of anti-PEG for a *future mRNA-LNP therapeutic* rests on retrospective cohorts, mouse data, or is absent. All claims are abstract-level (NCBI records fetched this session); none is full-text verified, so every number is `[VERIFY]` against full text before entering a protocol version (ADR-0020).

**Tier-vocabulary note.** The contract vocabulary has no slot for "human observational immunophenotyping". Human cohort immunology below is tagged **Mechanistic (human observational)**; retrospective ICI-outcome cohorts are tagged **Mechanistic (human observational, confounded)** and never ranked above prospective data. Only one cited study carries a registered trial ID (PMID 41622397, NCT04470427, as stated in its abstract).

**Tooling status.** `pubmed_fetch.py`: ran, exit 0 on all queries. `research_models.py rank --rerank`: ran (exit 0) on 18 of the pools (see Search ledger); the remaining pools were screened by title/keyword filter only — stated per claim. Scores were used as reading order only. `openmed_ner.py --team mrna-immune-effects`: ran, exit 0; recognised diseases, proteins (IgG/IgM/IgG4, PD-1, PD-L1, TIGIT, NKG2D, HLA class I, IFN-I, IL-6, CYP3A4, CYP2B6, P-gp, pegloticase, pegaspargase) and anatomy; this team has **no pharma/drug model**, so BNT162b2, mRNA-1273, ALC-0159, DMG-PEG2000, autogene cevumeran, mRNA-4157, patisiran, pegylated liposomal doxorubicin and the VDC/IE agents were **not tagged (not a failure; model coverage)**. Grounding is not fact-checking.

## Per-claim tier, mechanism, confidence, kill criterion, search

Format per claim: **kill criterion (stated before looking)** → what was found → tier / confidence. Confidence is separate from tier and is the probability I assign that the claim, as worded, is true of the phenotype-agnostic human literature. "Evidence in CIC-DUX4 / Ewing-like specifically: **None direct**" applies to every claim.

### A. Persistent (≥6, ideally ≥12 month) immune effects of BNT162b2 / repeated mRNA dosing

**A1. Durable antigen-specific T-cell memory persists, with clonal re-shaping on repeated dosing, and no exhaustion phenotype.**
*Kill criterion:* longitudinal single-cell/TCR data in healthy repeat-dosed adults showing an exhausted (PD-1+/TIM-3+/LAG-3+, low-cytokine) spike-specific CD8 program that scales with dose number, replicated in ≥2 cohorts.
*Found:* 3-year cohort, n=78, scRNA-seq: T-cell responses plateau and are stable "without signs of exhaustion or functional impairment" (PMID 40580476). Clonal tracking: early-recruited CD8 clones persist >2 years but show "progressively attenuated recall" with later boosters, and each booster recruits fewer new clones (PMID 41540901); clonal dominance shifts after dose 3 (PMID 38458195). Against: n=36 solid-tumour cohort, mRNA-1273, a minority (11/36) showed IFN-γ fall-off after dose 3 with higher PD1+CD8+/CD57+PD1+CD8+ in 4-vs-4 patients "which might suggest" exhaustion (PMID 36605446) — small, hypothesis-level, authors' own wording.
*Tier:* Mechanistic (human observational). *Confidence:* persistence of memory **0.85**; "no meaningful exhaustion in immunocompetent adults" **0.70**; "exhaustion occurs after ≥3 doses" **0.15**. Attenuated recall (PMID 41540901) is real but is not exhaustion and its functional meaning is unknown.
*Search:* `a_durable` (389 recs), `a_exh` (20), `a_tcr` (38); title/keyword screen only, **no rank pass**. Not searched: TCR-repertoire diversity metrics beyond spike-specific clones; bone-marrow/tissue compartments.

**A2. Repeated mRNA dosing causes spike-specific IgG4 class switch; functional consequence is disputed.**
*Kill criterion:* prospective data showing spike-IgG4 does **not** rise with dose number in infection-naive recipients.
*Found (supports occurrence):* IgG4 undetectable early, rises ≥6 months after dose 2 and approaches/replaces IgG1 after doses 3–4 (PMID 38173725, n=10 + 19, small); IgG4 rises with repeated mRNA-1273 (PMID 41622397, NCT04470427); IgG4 higher after BNT162b2 than mRNA-1273 booster, n=165 (PMID 40681092); IgG4 rise in 48 solid-tumour patients after 4th/5th Omicron-XBB.1.5 dose (8.7→28.3 ng/mL), no difference vs controls, and no difference between 4th and 5th dose (PMID 41415267). Fc-effector function: NK-activation and complement capacity per unit IgG fell as IgG4/IgG1 rose in older adults after repeated dosing (PMID 39272189).
*Found (refutes functional harm):* IgG4 antagonised effector function only when competing for overlapping epitopes; polyclonal plasma ADCC/ADCD not depleted (PMID 40650904); overall Fc-effector functions "maintained", no IgG4 antagonism, IgG4 neutralising (PMID 41622397); IgG4 elevation did not reduce breakthrough protection (PMID 40812315); no IgG4 rise in pre-immune (previously infected) participants after booster (PMID 40812315).
*Tier:* Mechanistic (human observational) ± one Clinical-Trial-registered cohort. *Confidence:* IgG4 rise with ≥3 doses **0.90**; it is clinically harmful or immunosuppressive **0.20**. Relevance to *tumour* immunity is **not demonstrated** (spike-specific, not tumour-antigen-specific). One retrospective single-centre pancreatic-cancer cohort (n=272) reported shorter OS after ≥3 vaccinations, higher total/spike IgG4 and more tumour FOXP3+ cells (PMID 40563656) — hypothesis-generating, confounded, opposite in direction to the ICI-cohort literature in B2; I rate its causal reading **0.10**.
*Search:* `a_igg4` (300), `a_refute` (200); screened by title/keyword, **no rank pass**.

**A3. Trained immunity / innate epigenetic memory persisting ≥6 months after BNT162b2.**
*Kill criterion:* BNT162b2 recipients show baseline-normalised monocyte/macrophage cytokine and chromatin state equal to pre-vaccination at ≥3 months.
*Found:* **Conflicting.** Persistent H3K27ac at promoters of monocyte-derived macrophages, preserved six months, requiring two consecutive doses (PMID 40133533; ex vivo human cells; cohort size not in abstract). Against: BNT162b2 monocyte/ISG epigenetic changes "occurred only transiently and disappeared 4 weeks after the second vaccination" (PMID 36282593); in a 180-day Danish cohort IL-6/TNF restimulation response was **unchanged for BNT162b2** and sustained only for mRNA-1273 (PMID 41436670). Cytokine/chemokine (CCL2, CCL3, CCL4, IL-8, IL-1Ra) signature persists up to ~1 month after doses 2–3 (PMID 38090597).
*Tier:* Mechanistic (human observational / ex vivo). *Confidence:* durable (≥6 mo) trained immunity after **BNT162b2** **0.25**; after mRNA-1273 **0.40** (single study). Platform-specific: do not generalise between the two products.
*Search:* `a_trained` (35), `a_nk` (51): keyword screen only. Not found: any ≥12-month innate-memory dataset.

**A4. NK-cell changes beyond 6–12 months.**
*Kill criterion:* NK phenotype/function in vaccinees indistinguishable from pre-vaccination baseline at ≥6 months.
*Found:* NK activity on RBD+IL-12/IL-18 re-exposure was still enhanced 240 days after booster; NKG2A+ NK frequency declined over follow-up; NKG2C rose only in CMV+ subjects (PMID 38566585) — antigen-recall readout, not baseline cytotoxicity. Memory-like CD57+NKG2C+ CD56dim NK expansion 1 month after dose 3, n=20 (PMID 37525920). Mouse: NK depletion reduced early IL-1β/IL-6 and draining-node spike-mRNA, but antibody at 1 and 6 months was little affected (PMID 42853633; mouse, IM). Antibody-dependent NK activation falls as IgG4 rises (PMID 39272189, A2).
*Tier:* Mechanistic (human observational; mouse for causality). *Confidence:* a durable antigen-recall NK change ≥6 mo **0.40**; any change in *tumour-directed* NK surveillance **0.05** (no tumour readout exists). Not found at ≥12 months.
*Search:* `a_nk` (51), keyword screen only.

**A5. IFN signalling / cytokine milieu beyond 12 months.**
*Kill criterion:* any persistent (≥3 mo) elevation of circulating IFN/ISG or IL-6 in vaccinees vs matched unvaccinated controls.
*Found:* type-I IFN pathway up after dual immunisation, with CD4 memory established (PMID 36679948); transient IL-15/IFN-γ/CXCL10/TNF/IL-6 signature at 24 h, chemokine shift to ~1 month (PMID 38090597); vaccine recipients lacked the persistent interferon signature seen in acute COVID-19 (PMID 33907755, **medRxiv-sourced record, `[VERIFY]` peer-review status**). **Not found in PubMed set searched:** any controlled ≥12-month measurement of circulating IFN or cytokines. (A single-patient autoantibody-to-IFN report exists in the pull but was not read; not relied on.)
*Tier:* Mechanistic (human observational). *Confidence:* transient (hours-weeks) IFN/cytokine response **0.90**; persistent systemic IFN/cytokine alteration at ≥12 mo **0.10** (absence of evidence from a thin literature, not evidence of absence).
*Search:* `a_durable`, `a_trained`; keyword screen only.

*Exists-but-unconfirmed:* a bulk-RNA-seq study of peripheral blood from patients with post-vaccination adverse events or new cancer diagnoses (PMID 41497694) reports "transcriptional dysregulation"; it has no vaccinated-unaffected comparator described in the abstract, selects on outcome, and I treat it as **uninformative about causation** (**0.05**).

### B. mRNA-LNP vaccination and tumour immune context; ICI outcomes in vaccinated cancer cohorts

**B1. mRNA-LNP vaccination changes tumour PD-L1 / MHC-I / NK-ligand axes.**
*Kill criterion:* controlled data (animal or human tissue) showing no change in tumour PD-L1 or HLA-I after SARS-CoV-2 mRNA vaccination.
*Found:* Preclinical-Animal: SARS-CoV-2 mRNA vaccines raised type-I IFN, enabling innate cells to prime CD8 T cells against tumour-associated antigens; in "cold" models ICI was needed and tumours responded by **increasing PD-L1** (PMID 41125896, *Nature* 2025; mouse models, route per paper). The abstract also states human correlates incl. IFN rise and "PD-L1 expression on tumors" — I did not see sample sizes (full text `[VERIFY]`). **HLA-I/MHC-I expression, NKG2D ligands, DNAM-1/TIGIT/Nectin(PVR/Nectin-2) after BNT162b2 or LNP: not found in PubMed pools `b_tumour` (300 recs) and `b_ici` (398 recs), reranked; other databases (bioRxiv, GEO, ClinicalTrials.gov results) not searched.** Adjacent human observations: spike-reactive Tregs expressing CD39/CTLA4/TIGIT expand after BNT162b2 (PMID 42634894) — peripheral CD4 T-cells, **not tumour**; NKG2A+ NK frequency declines over 240 days (PMID 38566585).
*Tier:* Preclinical-Animal (PD-L1/IFN); Mechanistic for the rest. *Confidence:* transient IFN-driven PD-L1 up-regulation in murine tumours **0.60**; same in human sarcoma **0.10** (never examined); MHC-I/NK-ligand effect **no estimate (not studied)**.
*Directness:* P4 (pathway-only) for round-cell sarcoma. Fusion-agnostic.
*Search:* `b_tumour`, `b_ici`, rerank used.

**B2. Outcomes of ICI-treated cancer patients who were vaccinated — both directions.**
*Kill criterion (for "mRNA-specific benefit"):* the same survival association appears with non-mRNA vaccines and in vaccine-eligible-period landmark analyses.
*That kill criterion has substantially fired.* Summary of the literature found (all retrospective unless noted; exposure windows are the studies' own definitions):

| Direction | Study (PMID) | Population / design | Result as stated in abstract |
|---|---|---|---|
| Supports benefit | 41125896 | NSCLC & melanoma, multiple large retrospective cohorts; mouse mechanism | mRNA vaccine within 100 days of ICI start: improved median and 3-yr OS |
| Supports | 41690454 | Clalit cohort, n=4,407, reproduces primary analysis | confirms improved outcomes |
| Supports (cancer-specific) | 43132781 | TriNetX target-trial emulation, n=11,870 (604 vaccinated), lung/melanoma/RCC | lung: OS HR 0.82 (0.73–0.92); **no OS/TFS benefit in RCC or melanoma** |
| Supports (small) | 41976774 | NSCLC 2L nivolumab, single centre, n=88 | ≥2 mRNA doses in prior 6 mo: PFS 14.0 vs 9.6 mo, aHR 0.52 (0.31–0.88) |
| Attenuated / transient | 42722885 | French national data, n=95,015, target-trial emulation | early HR ~0.84–0.90, **no association after 12 months**; similar early pattern for non-mRNA COVID and other adult vaccines → "modest, transient associations or healthy-vaccinee effects" |
| Non-specific | 42673464 | US Medicare, 121,676 beneficiaries (10,824 on ICI) | lower mortality with mRNA, adenoviral and influenza vaccines alike; no mRNA-specific interaction |
| Confounding | 41332811 | independent dataset (**medRxiv record, `[VERIFY]`**) | benefit diminished after 2021, extended to non-ICI therapies, vanished in landmarked analyses → selection bias; (a record with a similar title, PMID 42330421, was **not read**) |
| Null | 40563598 | prospective Vax-On-Third, NSCLC, n=226 | boosters near ICI start: PFS HR 0.81 (0.59–1.09), no OS/PFS effect overall; OS gain only in high-PD-L1 single-agent subgroup (univariate, HR 0.59) |
| Null | 42379805 | NSCLC 2L nivolumab, n=138 | response/PFS/irAE not different by vaccine type |
| Safety signal | 42350043 | TriNetX, 7,218 metastatic pts | irAE HR 1.22 (1.17–1.28), driven by ocular irAEs (HR 1.48); severe irAE HR 1.11 |
| No irAE change | 37428196 | Vax-On-Third, n=56 | irAE frequency before vs after 3rd dose did not differ |

*Cancer types:* NSCLC, melanoma, RCC only. **Sarcoma: not found.** Searched `b_covtumor` (60 recs, reranked) and keyword-screened `b_ici`/`b_ici2` for "sarcoma"+"vaccin": the only sarcoma hits were case reports and a COVID-19-*outcome* cohort in soft-tissue sarcoma (PMID 38249336 — vaccination associated with better COVID-19 outcomes, not tumour outcomes). Case reports of tumour appearance/regression after vaccination exist and cannot support any causal reading.
*Tier:* Mechanistic (human observational, confounded). *Confidence:* "peri-ICI mRNA vaccination causally improves ICI efficacy" **0.20**; "a modest transient association exists in some cohorts, largely explained by selection/healthy-vaccinee effects" **0.65**; "applies to sarcoma" **0.05**.
*Directness:* P3 at best (solid tumours with a named IFN→PD-L1 mechanism); no round-cell/Ewing data.

### C. Anti-PEG / anti-LNP immunity and a later LNP-delivered therapeutic mRNA (priority question)

Three separate tiers are kept apart: **(C-class)** class-level mechanism; **(C-animal)** animal data; **(C-human)** human data.

**C1. Prior mRNA vaccination induces/boosts anti-PEG antibodies — human data.**
*Kill criterion:* controlled pre/post human data showing no anti-PEG IgG/IgM increase after BNT162b2 on a validated assay.
*Found (human, IM):* **Baseline prevalence in unvaccinated** — anti-PEG detectable in ~72% of contemporary specimens (18% IgG, 25% IgM, 30% both), but only ~7% (IgG) and ~1% (IgM) above 500 ng/mL; ~56% in 1970–1999 samples (PMID 27804292). In children/adults with ALL before PEG-asparaginase: 13.9% IgG-positive, 29.1% IgM-positive vs cut-points from 58 infants (PMID 33299233; assay-dependent).
**BNT162b2 (ALC-0159 PEG-lipid; abstract-confirmed chemical name in PMID 36115801):** mean fold-rise 1.78 (range 0.68–16.6) IgG and 2.64 (0.76–12.84) IgM, versus 13.1 and 68.5 for mRNA-1273 (n=130 adults across vaccines/unvaccinated; PMID 35758934). No BNT162b2-vs-prevaccination anti-PEG increase by ELISA while mRNA-1273 (DMG-PEG2000) increased in a prime-boost-dependent manner (PMID 36115801). IgG rose 3 weeks after dose 1 (n=79), IgM and IgE did not (PMID 36549393). Repeated dosing: IgG no booster effect, IgM rose after doses 1 and 3 (PMID 36012103). Anti-LNP antibodies unchanged 2–6 months after dose 2, n=21 (PMID 36952227). Avidity/specificity repertoire shifts reported in vaccinees, most for Spikevax (n=325 plasma, PMID 42514893).
**Durability:** elevated anti-PEG persisted >6 months in ~33% of mRNA-1273 recipients (~10-fold), while BNT162b2 recipients resembled controls (PMID 42477513). **No ≥12-month BNT162b2 anti-PEG durability data found** (`c_durable`, 12 recs; `c_antipeg`, 57 recs, reranked). Pre-existing anti-PEG did not blunt neutralising antibody response in these cohorts (PMIDs 35758934, 36012103).
*Tier:* Mechanistic (human observational). *Confidence:* BNT162b2 produces a *small, variable* anti-PEG boost, less than mRNA-1273: **0.80**; BNT162b2 produces a durable (≥6 mo) clinically relevant anti-PEG titre: **0.15**; durability ≥12 mo: **not established**.

**C2. Does anti-PEG alter PK/efficacy of PEGylated products in humans?**
*Kill criterion:* human PK data showing no clearance change with high pre-existing anti-PEG.
*Found (human, IV):* **PEG-asparaginase:** population PK in 1,444 children (AIEOP-BFM ALL 2009): high pre-existing anti-PEG, strongest for IgM, raises initial clearance — **+41.4% per log unit above a cut-point**, nothing below it (PMID 34878584); pre-existing anti-PEG significantly reduced first-dose activity in a concentration-dependent way but did not abolish it, and IgG was associated with first-exposure hypersensitivity (PMID 33299233); undetectable activity in 15 selected patients, 9–12 anti-PEG-positive (PMID 17516438, n=28, selected). **Pegloticase:** 40% (67/169) developed anti-PEG antibodies; loss of urate-lowering response tracked high-titre anti-pegloticase antibody; *baseline* anti-pegloticase did not predict loss (PMID 24588936). **Quantitative model:** mPBPK predicts clearance is compromised only above ~**500 ng/mL** anti-PEG IgG, consistent with most patients still responding (PMID 29879519; model, human + mouse fit). **PEGylated liposomal doxorubicin:** anti-PEG titres in PLD-treated patients did not rise and trended down between cycles (PMID 38743264); the PK effect of anti-PEG on PLD in humans: **not found** (rat IM data show IgM correlating with PLD clearance, PMID 37256791, Preclinical-Animal). **Patisiran (LNP-siRNA):** abstracts read (PMIDs 30644768, 34757287) contain no anti-PEG PK analysis — **not found in PubMed `c_patisiran` pool (54 recs); label/EPAR/FDA review documents not searched.** Measurement artefact: anti-PEG from mRNA-1273 lowered *detection* of pegfilgrastim in vitro (PMID 42477513) — an assay issue, not shown PK change.
*Tier:* Mechanistic (human observational/population PK) for asparaginase and pegloticase; Preclinical-Animal for PLD. *Confidence:* high-titre anti-PEG (>~500 ng/mL IgG, high IgM) accelerates clearance of some PEGylated biologics in humans **0.80**; effect at the titres typically produced by BNT162b2 **0.15**; extends to PEG-LNP nucleic-acid drugs in humans **0.30** (no direct human data found).
*Search:* `c_pegpk` (236, reranked), `c_pegloticase` (57), `c_pegloticase2` (33), `c_pld` (148), `c_patisiran` (54), `c_prev` (41), `c_covpeg` (82) — all reranked.

**C3. Does prior mRNA vaccination alter response to a later mRNA vaccine or mRNA-LNP therapeutic?**
*Kill criterion:* any human analysis with prior-COVID-mRNA-vaccination or anti-PEG as a covariate for a subsequent mRNA-LNP product, showing no association.
*Found:* **Human data: not found.** `c_neo` (9), `c_neo2` (56), `c_neo3` (14), `c_mrnaprior` (65), `c_lnpimm` (60), `c_lncovid` (31) — all reranked; I read the top hits and keyword-screened abstracts for "COVID", "prior vaccination", "anti-PEG" with mRNA-4157/V940 or BNT122: none reported such a covariate analysis. A 2026 review states "no conventional pharmacokinetic dataset exists" for any individualised mRNA neoantigen vaccine and no concentration-time/clearance data have been reported (PMID 43097163). *Not searched:* trial protocols/CSRs, ClinicalTrials.gov results, conference abstracts, sponsor documents.
**Animal data (mouse):** pre-existing anti-PEG IgM had only a minor effect on **IM-site** translation and distribution, but did not raise liver accumulation and **markedly diminished hepatic protein translation** — LNP redirected to Kupffer cells, complement activation suppressing translation (PMID 40339658, mouse, IM). In mice, anti-PEG antibodies did not notably change immune priming by an IM mRNA-LNP (OVA) vaccine, and repeated IM mRNA-LNP induced anti-PEG IgM and IgG (PMID 39324825, mouse). Efficacy loss of repeated PEG-LNP dosing correlated with anti-PEG IgM, **persisted across PEG-lipid chemistry, PEG content, cargo and route**, and a prior anti-PEG-inducing LNP also impaired a subsequent MC3 (patisiran-type) formulation (PMIDs 42326525 / 42864592 — same title; one record is a **Research Square preprint, `[VERIFY]` peer-review status**); authors conclude innate engagement by the ionizable lipid, not formulation tuning, governs repeat-dose success. Route matters for induction: anti-PEG IgM induced by IM, IP and SC PEG-liposomes, splenic cells contributing (PMID 37355210, mouse).
**Class-level mechanism (no human demonstration):** IgM-mediated complement activation and opsonisation of PEGylated particles → hepatic/splenic phagocyte capture → accelerated blood clearance (ABC) → reduced hepatocyte delivery. Reviews note therapeutic mRNA-LNPs need design principles distinct from vaccines (PMID 41729118).
*Tier:* Preclinical-Animal (efficacy-loss claims); Mechanistic (class). *Confidence:* in mice, high anti-PEG IgM reduces systemic (IV/hepatic) mRNA-LNP expression **0.75**; humans previously given BNT162b2 show a clinically relevant loss of response to a later PEG-LNP mRNA product **0.10** (no human evidence either way; BNT162b2's small anti-PEG boost argues against, mRNA-1273's larger one argues for a platform-dependent effect).

**C4. Route: lymph-node delivery vs IM; do neoantigen vaccines use PEG-lipid?**
*Kill criterion:* none stated beforehand for this sub-question; searched for any direct anti-PEG × route comparison in humans.
*Found:* rat IV vs SC: after SC injection mRNA-LNP components were **10–1000× higher in thoracic lymph than plasma**, with low mRNA bioavailability (0.42–0.87% of dose) and lymphatic recovery of ionizable lipid (3.1–4.3%), PEG-lipid (1.9–2.0%) and mRNA (0.62–1.4%) (PMID 42933668, Preclinical-Animal, rat). **Anti-PEG effect on lymph-node delivery specifically: not found** (`c_ln`, 10 recs, reranked; the only route-comparing records concern induction of anti-PEG IgM, PMID 37355210/37256791, not its effect on delivery). In humans the one blood-kinetics study found baseline anti-PEG did **not** correlate with decay of mRNA or ionizable lipid in blood after a Spikevax booster (n=19) though the *boost* in anti-PEG correlated with detected LNP amount (PMID 39298422).
*PEG-lipid in neoantigen platforms (abstract-level):* **autogene cevumeran (BNT122)** = uridine mRNA-**lipoplex** (RNA-LPX), given IV (PMIDs 37165196, 39762422; IV RNA-LPX description in PMID 27281205). RNA-LPX is a cationic-lipid system, called a "DOTMA:DOPE Lipoplex (RNA-LPX) platform" in PMID 41792746; **no abstract read names a PEG-lipid in RNA-LPX** — full-text/Drug-substance documents `[VERIFY]`. **mRNA-4157 / V940 (intismeran autogene)** is described as LNP-delivered mRNA (PMIDs 42427502, 41638631, review-level); **its PEG-lipid identity (ALC-0159, DMG-PEG2000 or other) is not stated in any abstract retrieved — not found in PubMed; sponsor documents not searched.** Systemic (IV) lymphoid-targeted lipoplex versus IM LNP are different anti-PEG exposure situations; no study compares them.
*Tier:* Mechanistic. *Confidence:* BNT122 formulation lacks PEG-lipid **0.60** `[VERIFY]`; mRNA-4157 uses a PEG-lipid **0.70** (class norm for LNP) `[VERIFY]`.

### D. mRNA-LNP vaccination and cytotoxic-chemotherapy pharmacology (class-level only)

*Kill criterion:* controlled human data showing no CYP3A/2B6 phenotype change under IL-6/IFN elevation of the magnitude produced by vaccination.
*Found:* **Mechanism (Preclinical-Cell, human hepatocytes/HepaRG):** IL-6 down-regulated all P450 mRNAs examined; CYP2B6 mRNA responded only to IL-6 and IFN-γ (PMID 17576808, primary human hepatocytes); IL-6 + IL-1β drove ~98% CYP3A4 downregulation in HepaRG (PMID 39349298; 24 h expression, 72 h activity; supraphysiologic dosing context not assessed from abstract). **Human in vivo (phenotyping cocktail):** after hip surgery CYP3A metabolic ratio fell 61% (nadir day 3), CYP1A2 53% (day 1); CRP/IL-6/TNF peaked days 1–2 (PMID 33341941, n=30). In moderate–severe COVID-19, CYP3A MR fell 22.8%, CYP1A2 52.6%, CYP2C19 74.7% (n=28; PMID 34473836). **Contradiction with the in vitro "IL-6 down-regulates CYP2B6" premise:** *in both human studies the CYP2B6 metabolic ratio rose* (+120% and +101%), so in vivo CYP2B6 phenotype under acute inflammation does **not** follow hepatocyte mRNA data (mechanism unresolved in these abstracts). A systematic review of 26 studies found a "moderate inhibitory effect on CYP3A4-mediated metabolism" in cytokine-modulated states (PMID 36059001; AUC magnitude truncated in the abstract I read). PBPK modelling of a transient IL-6 rise from a T-cell bispecific predicted ≤2-fold increase in CYP3A4/2C9/1A2 substrate exposure (PMID 38044486; model). Cancer-associated inflammation also lowers CYP3A4 expression (PMID 18248309, review).
**Vaccines specifically:** an older review concluded post-vaccination CYP reduction may occur "most likely via interferon-γ", clinically relevant for narrow-index drugs such as theophylline (PMID 25258293); small mRNA-vaccine cohorts: 13 psychiatric inpatients — no essential change in psychotropic plasma levels, CRP/IL-6 changes minor (PMID 41083916); 16 patients — isolated changes (quetiapine +101% in 1 patient, fluoxetine +31%, escitalopram +24.9% at one week) (PMID 37296505); clozapine case reports and a 298-subject rapid review, mostly observational (PMIDs 38058314, 38639430). P-gp/transporters: a symposium report states innate immune activation also affects drug transporters (PMID 36273826); **no vaccine-specific P-gp data found.** **Cytotoxic chemotherapy: no study of any COVID-19/mRNA vaccine on cyclophosphamide/ifosfamide/doxorubicin/etoposide/vincristine PK was found** (`d_chemo`, 150 recs, title-screened; `d_vacc` 295, `d_cyp` 187, `d_covid` 48, `d_clozapine` 144 — keyword screens, **no rank pass**). The substrate-enzyme assignments of those agents are standard pharmacology I did not re-verify here (`[no direct citation in this pull; VERIFY against current labels]`) and I do **not** map them onto any individual.
**Time-course:** the inflammatory CYP suppression in the human models above develops over 1–3 days after the cytokine peak (PMID 33341941); the post-BNT162b2 IL-6/IFN-γ/CXCL10 signature is documented as transient, ~24 h (PMID 38090597). Recovery kinetics were not in the abstracts read.
*Tier:* Preclinical-Cell (mechanism) + Mechanistic (human observational, non-vaccine inflammation); vaccine-specific: Mechanistic, very small n. *Confidence:* inflammation transiently suppresses CYP3A-mediated clearance in humans **0.90**; mRNA vaccination produces a *clinically relevant* CYP3A suppression **0.15**; it measurably changes cytotoxic-chemotherapy exposure **no estimate (unstudied)**. Not an assessment of any person's regimen — that is for the treating oncologist and hospital pharmacist.

## Duration-of-effect evidence (summary)

| Effect | Best-supported time-course | Longest follow-up seen (human) | Durable ≥12 mo? |
|---|---|---|---|
| Spike-specific CD8/CD4 T-cell memory | persists; clonal dominance set by doses 1–2; recall attenuates with later boosters | >2 yr clones (41540901); 3 yr (40580476) | **Yes** (adaptive, antigen-specific) |
| Spike-IgG4 class switch | emerges ≥6 mo after dose 2; grows with dose count | ~2 yr, 4+ doses (38173725, n=29) | **Yes**; function disputed |
| Monocyte/macrophage epigenetic training | BNT162b2: gone by 4 wk (36282593) vs H3K27ac kept 6 mo after 2 doses (40133533); sustained cytokine response only for mRNA-1273 at 180 d (41436670) | 6 mo | **Not shown** |
| NK recall function | enhanced RBD+IL-12/18 response at 240 d (38566585) | ~8 mo | **Not shown** |
| IFN / cytokine signature | hours (24 h IL-15/IFN-γ/CXCL10) to ~1 mo (chemokines) (38090597) | ~1 mo | **No evidence** |
| Anti-PEG (BNT162b2) | small IgG/IgM boost; no durable rise vs controls (42477513; 36952227) | 2–6 mo | **Not shown** (mRNA-1273: >6 mo, 42477513) |
| Peri-ICI survival association | early (≤3–6 mo), none after 12 mo in French national cohort (42722885) | 3 yr in original (41125896) | **No** (attenuates) |
| CYP3A suppression by inflammation | nadir day 1–3 after cytokine peak (33341941) | days | **No** (transient) |

## Relevance flags for V4 (Immune Watchdog)

*All fusion-agnostic (apply equally to D1–D5 hypotheses); all carry P3–P4 Directness; none has sarcoma data. Mark as annotations, not recommendations; they condition, and never override, real-data V4 evidence (ADR-0009).*

1. **IFN→PD-L1/DC cross-priming (B1):** a mRNA-vaccine-driven type-I IFN pulse is a documented *mouse* danger-signal source that raised tumour PD-L1. In V4 terms it is an artificial danger-signal generator on the visibility axis (cf. `oncolytic-virotherapy-danger-signal-layer.md`) with the same caveat: tumour HLA-I, NKG2D-ligand, PVR/Nectin-2 response is **unmeasured**, and DNAM-1/TIGIT, NKG2A–HLA-E consequences are untested. Inflammation-state lens: transient IFN activation ≠ sustained tumour-promoting inflammation (no evidence of the latter, A5).
2. **ICI-outcome literature (B2):** the strongest, honest reading is "modest, transient, largely selection-confounded, NSCLC/melanoma/RCC only". Do not cite as "a positive signal" without that setting (cf. the M7 hyperthermia lesson in CLAUDE.md §0). No sarcoma data.
3. **NK:** durable NK *recall* but declining NKG2A+ frequency (38566585, small n); IgG4 reduces antibody-dependent NK activation (39272189) — relevant only if a future antibody-directed (ADCC) strategy relies on *vaccine-induced* antibodies, which none does for tumour antigens.
4. **Anti-PEG and LNP-delivered immunotherapy (C):** class-level constraint for any future PEG-LNP mRNA therapeutic (neoantigen/junction mRNA, mRNA-encoded cytokines, in-vivo CAR-LNP): high-titre anti-PEG IgM can divert IV-delivered LNP to Kupffer cells and suppress hepatic expression in mice; BNT162b2 gives a smaller boost than mRNA-1273; **no human data on a subsequent mRNA therapeutic**. Junction-specific neoantigen vaccination is additionally **fusion-contingent (held, ADR-0008)**; RNA-LPX (autogene cevumeran) differs from PEG-LNP by composition — `[VERIFY]` PEG status.
5. **Flag for V2 (host-biology layer):** IgG4 rise and inflammatory CYP suppression are host-modifier items (`host-biology-modifier-layer.md`), not V4 mechanisms.
6. **No documented effect** was found on: tumour MHC-I/HLA expression after BNT162b2, NKG2D-ligand shedding, DNAM-1/TIGIT–Nectin axis in tumours (stated explicitly per the schema: "no documented relevant effect" ≠ "no effect").

## What I Could Not Establish

- **Anything in sarcoma, Ewing-like or CIC-like tumours.** No vaccine×ICI, vaccine×tumour-immune-context, or anti-PEG×therapeutic dataset was found for any sarcoma (pools searched: PubMed only; not searched: ClinicalTrials.gov results, EU CTIS, bioRxiv/medRxiv beyond records PubMed surfaced, GEO, sponsor documents, conference abstracts). Directness is therefore P3–P4 for every claim.
- **ADR-0029/0031 note:** none of this uses the DepMap round-cell cohort; no CIC-DUX4-vs-Ewing split is applicable. Stating so to prevent misreading as an Ewing/P1 result.
- **Full-text verification:** all numbers are from abstracts (some truncated at ~1,700 characters when read); every figure is `[VERIFY]` pre-protocol.
- **Human data on anti-PEG effect on a *subsequent mRNA-LNP therapeutic*:** not found in PubMed (`c_mrnaprior`, `c_neo*`, `c_lnpimm`, `c_lncovid`); sponsor/trial documents not searched. Patisiran anti-PEG PK in humans: not found in PubMed; FDA/EMA review documents not searched.
- **Whether mRNA-4157's LNP contains ALC-0159/DMG-PEG2000, and whether RNA-LPX contains any PEG-lipid:** not stated in any abstract; unresolved.
- **BNT162b2 anti-PEG durability ≥12 months, and any anti-PEG × lymph-node-targeted delivery human data:** not found.
- **MHC-I/HLA, NKG2D ligand and DNAM-1/TIGIT–Nectin responses to LNP or mRNA vaccination in tumours:** not found; only IFN→PD-L1 in mouse.
- **Vaccine effect on cytotoxic-chemotherapy PK, P-gp, or CYP2B6 in vivo:** not found. The 2B6 in-vitro-versus-in-vivo contradiction (D) is unresolved.
- **Search incompleteness:** keyword screens (not model rank) were used for pools `a_*` and `d_*`; pull sizes capped at 100–400 records, so relevant papers outside the cap, or not matching my title regex, may have been missed.
- **Retrospective cohorts cannot establish causality** (B2); several of the very large cohorts show the same association for non-mRNA vaccines.

**Red-team pass (one pass, `docs/11`).**
1. *Load-bearing assumption:* that the weak BNT162b2 anti-PEG boost (PMIDs 35758934, 36115801, 42477513) generalises across assays and populations. The conclusion "C-human risk is small for BNT162b2" would weaken if an assay-harmonised study (cf. the assay-standardisation problem noted in PMID 25205349) shows durable IgM elevation after multiple BNT162b2 doses. Note PMID 36012103 saw IgM rises after doses 1 and 3.
2. *Disconfirmation search:* queried both directions for IgG4 (A2), ICI (B2, incl. selection-bias and null studies), trained immunity (A3, transient vs persistent) and CYP (D, 2B6 contradiction). The one place support is mostly absent — human PK consequence of anti-PEG for PEG-LNP nucleic-acid drugs — I report as "not found", not "absent".
3. *Alternative outside V1–V4:* infection (including asymptomatic SARS-CoV-2 exposure, ~30% in one cohort, PMID 40580476) and CMV serostatus (PMID 38566585) shape T/NK phenotypes more than vaccination does — host-biology layer, not a fifth vector.
4. *Flip test:* if the ICI association were real (B2), V4 relevance becomes "IFN pulse as adjunct danger signal" (forward lane only, unmeasured in sarcoma); if it is confounding, the V4 relevance is nil. The A/C/D conclusions survive either way. B-claims are therefore tagged **driver-agnostic but evidence-contingent**.
5. *Steer audit:* the task named anti-PEG as "priority"; I tested it, not confirmed it. The result is deflationary for BNT162b2 and "not found" for humans receiving later mRNA-LNP therapeutics.

## Forward Hypotheses (not tested in the literature found)

Lane rule (golden rule 5): these annotate the forward lane only; they are not pruned by tier/feasibility, and they are not recommendations for any person.

**[Forward Hypothesis] FH1 — Titre threshold for human ABC of PEG-LNP nucleic-acid drugs.** *Statement:* the ~500 ng/mL anti-PEG IgG threshold modelled for PEGylated biologics (PMID 29879519) also predicts reduced hepatic delivery of a *systemically* administered PEG-LNP mRNA/siRNA drug, mainly via anti-PEG IgM + complement + Kupffer-cell capture (mouse support: PMID 40339658), but not IM-site expression. *Mechanistic basis:* IgM-complement opsonisation (class mechanism); asparaginase popPK hockey-stick cut-point (PMID 34878584). *Test:* retrospective biobank analysis of any approved PEG-LNP therapeutic programme (PK sampling + baseline/serial anti-PEG IgG/IgM with a harmonised assay); or ex vivo human serum + PEG-LNP uptake assay by monocytes/complement deposition stratified by titre (cf. PMID 35758934's phagocyte-association method). *Falsifier:* no association between baseline anti-PEG (IgM or IgG, above/below cut-point) and AUC/expression after adjusting for age, in ≥100 subjects, or ex vivo uptake flat across titre quartiles. *Why untested:* anti-PEG is rarely collected in PEG-LNP trials; sponsor data not public (not searched).

**[Forward Hypothesis] FH2 — PEG-lipid anchor chemistry, not PEG length, explains BNT162b2 vs mRNA-1273 anti-PEG immunogenicity.** *Statement:* the BNT162b2 PEG-lipid (2-[(polyethylene glycol)-2000]-N,N-ditetradecylacetamide) is less immunogenic/less cross-reactive than DMG-PEG2000 (PMIDs 35758934, 36115801, 42477513), so anti-PEG induced by one product cross-binds the other's LNP incompletely. *Mechanistic basis:* anti-PEG epitope includes backbone/terminal groups (PMID 42514893 reports end-group/backbone specificity shifts after vaccination). *Test:* paired sera from randomised BNT162b2 vs mRNA-1273 recipients binding LNPs built with each PEG-lipid (equilibrium/avidity assay as in PMID 42514893). *Falsifier:* equal binding to both anchor chemistries, or no titre difference when dose/lipid mass are matched.

**[Forward Hypothesis] FH3 — Vaccine-type IFN pulse on tumour antigen presentation and NK ligands in round-cell sarcoma models (V4, fusion-agnostic).** *Statement:* a transient type-I IFN exposure of the magnitude produced by mRNA-LNP vaccination raises HLA-I and PD-L1 and alters PVR/Nectin-2 and NKG2D-ligand display on small round-cell sarcoma cells, which is the unmeasured link between PMID 41125896 and NK/T-cell visibility. *Mechanistic basis:* IFN-driven MHC-I/PD-L1 induction (mouse PD-L1 up, PMID 41125896; HLA-I/NK-ligand arm untested). *Test:* PBMC + empty-LNP vs spike-mRNA-LNP conditioned medium (IFN-neutralised and un-neutralised arms) applied to Ewing and CIC-DUX4 lines; flow for HLA-A/B/C, PD-L1, PVR, Nectin-2, MICA/B, ULBP; **report the Ewing lines and the 3 CIC-DUX4 lines separately with individual values (ADR-0029)**, and note CRISPR n=0 for CIC-DUX4 (ADR-0031) is irrelevant here since this is a phenotype assay. *Falsifier:* <1.5-fold change in HLA-I and PD-L1 at 24–72 h in either branch, or induction fully explained by IFN-γ/IFN-β alone with no LNP-specific component.

**[Forward Hypothesis] FH4 — The CYP2B6 paradox: low-amplitude vaccine IL-6/IFN does not reproduce the surgery/COVID phenotype shift, and 2B6 ratio moves *up*, not down.** *Statement:* because vaccine IL-6/IFN pulses are small and brief (PMID 38090597), CYP3A metabolic ratio falls <25% (versus 61% after surgery, PMID 33341941), while CYP2B6 ratio rises as in other inflammatory states (PMIDs 33341941, 34473836). *Test:* single-dose probe-cocktail phenotyping (Geneva-type cocktail) pre/post mRNA vaccination in healthy volunteers with IL-6/CRP/IFN sampling. *Falsifier:* CYP3A ratio fall ≥40%, or CYP2B6 ratio falls (concordant with hepatocyte data). *Why untested:* the vaccine–CYP studies found are psychiatric TDM cohorts (n=13–16), not probe-cocktail studies.

## Search ledger (ADR-0026: searched / not searched)

Searched: PubMed via `pubmed_fetch.py` (`--require-abstract`, 2026-12-28). Not searched: ClinicalTrials.gov/CTIS results, Drugs@FDA/EMA review documents and labels (patisiran, PEGylated products, mRNA-4157, BNT122), bioRxiv/medRxiv directly, GEO, conference abstracts, Embase. Pool name → records retrieved → rank pass? (`--rerank`):

| Pool | Topic / query theme | Recs | Rerank? |
|---|---|---|---|
| a_durable | NK/T/innate/IFN/cytokine durability after mRNA vaccine | 389 | no (keyword screen) |
| a_igg4, a_refute | IgG4/class-switch/exhaustion; supporting + refuting | 300, 200 | no |
| a_nk, a_trained, a_exh, a_tcr | NK; trained immunity; exhaustion; TCR repertoire | 51, 35, 20, 38 | no |
| b_tumour | PD-L1/MHC-I/NKG2D/TIGIT/DNAM-1 × mRNA-LNP × tumour | 300 | yes |
| b_ici, b_ici2 | COVID/mRNA vaccine × ICI outcomes | 398, 95 | yes |
| b_covtumor | COVID vaccine × sarcoma | 60 | yes |
| c_antipeg, c_prev, c_durable | anti-PEG induction; baseline prevalence; durability | 57, 41, 12 | yes |
| c_pegpk, c_pegloticase(+2), c_pld, c_patisiran, c_covpeg | anti-PEG × PK/efficacy of PEGylated drugs; PLD; patisiran; COVID-vaccine×PEG drugs | 236, 57, 33, 148, 54, 82 | yes |
| c_neo, c_neo2, c_neo3, c_lpx, c_mrnaprior | neoantigen vaccines × prior vaccination/anti-PEG/composition | 9, 56, 14, 7, 65 | yes |
| c_lnpimm, c_lncovid, c_ln | pre-existing immunity × mRNA-LNP therapeutics; route | 60, 31, 10 | yes |
| d_cyp, d_vacc, d_covid, d_clozapine, d_chemo | IL-6/IFN × CYP3A4/2B6; vaccine × drug metabolism; COVID × CYP; vaccine × drug levels; vaccine × cytotoxic chemo | 187, 295, 48, 144, 150 | no |

Reading-order scores were never used as evidence. Raw pools are in `/tmp/imm_*.jsonl` (scratch, not committed; reproducible with the queries above via `scripts/pubmed_fetch.py`).

## PMIDs cited

"Read abstract live this session" = the abstract text of the NCBI record fetched this session was read (abstract only, never full text; some read to ~1,700 characters). "partial" = only a keyword-matched sentence from the abstract was seen. "no" = cited by record/title only; `[VERIFY]`.

| PMID | Year | Title (truncated) | Read abstract live this session |
|---|---|---|---|
| 17516438 | 2007 | Antibody against poly(ethylene glycol) adversely affects PEG-asparaginase therapy in acute lymp | yes |
| 17576808 | 2007 | Gene-specific effects of inflammatory cytokines on cytochrome P450 2C, 2B6 and 3A4 mRNA levels  | yes |
| 18248309 | 2008 | Inflammation and CYP3A4-mediated drug metabolism in advanced cancer: impact and implications fo | yes |
| 24588936 | 2014 | Pegloticase immunogenicity: the relationship between efficacy and antibody development in patie | yes |
| 25205349 | 2014 | Potential induction of anti-PEG antibodies and complement activation toward PEGylated therapeut | yes |
| 25258293 | 2015 | Can vaccines interact with drug metabolism? | yes |
| 27281205 | 2016 | Systemic RNA delivery to dendritic cells exploits antiviral defence for cancer immunotherapy. | yes |
| 27804292 | 2016 | Analysis of Pre-existing IgG and IgM Antibodies against Polyethylene Glycol (PEG) in the Genera | yes |
| 29879519 | 2018 | A minimal physiologically based pharmacokinetic model that predicts anti-PEG IgG-mediated clear | yes |
| 30644768 | 2019 | Patisiran for the treatment of hereditary transthyretin-mediated amyloidosis. | yes |
| 33299233 | 2022 | Pre-existing antibodies against polyethylene glycol reduce asparaginase activities on first adm | yes |
| 33341941 | 2021 | Impact of Acute Inflammation on Cytochromes P450 Activity Assessed by the Geneva Cocktail. | yes |
| 33907755 | 2023 | mRNA COVID-19 vaccine elicits potent adaptive immune response without the persistent inflammati | yes (preprint-sourced; `[VERIFY]`) |
| 34473836 | 2021 | Impact of SARS-CoV-2 Infection (COVID-19) on Cytochromes P450 Activity Assessed by the Geneva C | yes |
| 34757287 | 2021 | Difference in the lipid nanoparticle technology employed in three approved siRNA (Patisiran) an | yes |
| 34878584 | 2022 | Impact of Antibodies Against Polyethylene Glycol on the Pharmacokinetics of PEGylated Asparagin | yes |
| 35758934 | 2022 | Anti-PEG Antibodies Boosted in Humans by SARS-CoV-2 Lipid Nanoparticle mRNA Vaccine. | yes |
| 36012103 | 2022 | Monitoring Anti-PEG Antibodies Level upon Repeated Lipid Nanoparticle-Based COVID-19 Vaccine Ad | yes |
| 36059001 | 2022 | The Cytokine Release Syndrome and/or the Proinflammatory Cytokines as Underlying Mechanisms of  | yes |
| 36115801 | 2022 | mRNA-1273 but not BNT162b2 induces antibodies against polyethylene glycol (PEG) contained in mR | yes |
| 36273826 | 2023 | COVID-19 Vaccines and the Virus: Impact on Drug Metabolism and Pharmacokinetics. | yes |
| 36282593 | 2022 | Consecutive BNT162b2 mRNA vaccination induces short-term epigenetic memory in innate immune cel | yes |
| 36549393 | 2023 | Anti-PEG antibodies before and after a first dose of Comirnaty® (mRNA-LNP-based SARS-CoV-2 vacc | yes |
| 36605446 | 2022 | Evidence of exhausted lymphocytes after the third anti-SARS-CoV-2 vaccine dose in cancer patien | yes |
| 36679948 | 2023 | SARS-CoV-2 mRNA Dual Immunization Induces Innate Transcriptional Signatures, Establishes T-Cell | yes |
| 36952227 | 2023 | Investigating Generation of Antibodies against the Lipid Nanoparticle Vector Following COVID-19 | yes |
| 37165196 | 2023 | Personalized RNA neoantigen vaccines stimulate T cells in pancreatic cancer. | partial |
| 37256791 | 2023 | Dose-Dependent Production of Anti-PEG IgM after Intramuscular PEGylated-Hydrogenated Soy Phosph | yes |
| 37296505 | 2023 | Changes in Psychotropic Drug Blood Levels After SARS-CoV-2 Vaccination: A Two-Center Cohort Stu | yes |
| 37355210 | 2023 | Anti-PEG IgM production induced by PEGylated liposomes as a function of administration route. | yes |
| 37428196 | 2023 | Immune-related adverse events and disease outcomes after the third dose of SARS-CoV-2 mRNA-BNT1 | yes |
| 37525920 | 2023 | Natural Killer Cells in SARS-CoV-2-Vaccinated Subjects with Increased Effector Cytotoxic CD56di | yes |
| 38044486 | 2024 | Evaluation of the potential impact on pharmacokinetics of various cytochrome P450 substrates of | yes |
| 38058314 | 2023 | Clozapine Serum Concentrations Are Disrupted by SARS-CoV-2 Vaccinations. | yes |
| 38090597 | 2023 | Rapid transient and longer-lasting innate cytokine changes associated with adaptive immunity af | yes |
| 38173725 | 2023 | Appearance of tolerance-induction and non-inflammatory SARS-CoV-2 spike-specific IgG4 antibodie | yes |
| 38249336 | 2024 | Impact of SARS-CoV-2 vaccines and recent chemotherapy on COVID-19 morbidity and mortality in pa | yes |
| 38458195 | 2024 | CD8+ T cell memory induced by successive SARS-CoV-2 mRNA vaccinations is characterized by shift | yes |
| 38566585 | 2024 | Long-term dynamics of natural killer cells in response to SARS-CoV-2 vaccination: Persistently  | yes |
| 38639430 | 2024 | A Rapid Review of the Effects of the COVID-19 Vaccine Among Individuals Taking Clozapine. | yes |
| 38743264 | 2024 | Optimized Enzyme-Linked Immunosorbent Assay for Anti-PEG Antibody Detection in Healthy Donors a | yes |
| 39272189 | 2024 | Repeated COVID-19 mRNA vaccination results in IgG4 class switching and decreased NK cell activa | yes |
| 39298422 | 2024 | Blood Distribution of SARS-CoV-2 Lipid Nanoparticle mRNA Vaccine in Humans. | yes |
| 39324825 | 2024 | Effect of Anti-PEG Antibody on Immune Response of mRNA-Loaded Lipid Nanoparticles. | yes |
| 39349298 | 2024 | CYP P450 and non-CYP P450 Drug Metabolizing Enzyme Families Exhibit Differential Sensitivities  | yes |
| 39762422 | 2025 | Autogene cevumeran with or without atezolizumab in advanced solid tumors: a phase 1 trial. | partial |
| 40133533 | 2025 | Persistent epigenetic memory of SARS-CoV-2 mRNA vaccination in monocyte-derived macrophages. | yes |
| 40339658 | 2025 | Impact of pre-existing anti-polyethylene glycol (PEG) IgM on biodistribution and humoral respon | yes |
| 40563598 | 2025 | Periodic Boosters of COVID-19 Vaccines Do Not Affect the Safety and Efficacy of Immune Checkpoi | yes |
| 40563656 | 2025 | Repeated COVID-19 Vaccination as a Poor Prognostic Factor in Pancreatic Cancer: A Retrospective | yes |
| 40580476 | 2025 | Evolution of SARS-CoV-2 T cell responses as a function of multiple COVID-19 boosters. | yes |
| 40650904 | 2025 | Spike-specific IgG4 generated post BNT162b2 mRNA vaccination is inhibitory when directly compet | yes |
| 40681092 | 2025 | Class switch toward IgG2 and IgG4 is more pronounced in BNT162b2 compared to mRNA-1273 COVID-19 | yes |
| 40812315 | 2025 | Elicitation of neutralizing antibodies and IgG4 subclass switching following booster vaccinatio | yes |
| 41083916 | 2025 | SARS-CoV-2 vaccination and plasma levels of psychotropic agents: a prospective cohort study. | yes |
| 41125896 | 2025 | SARS-CoV-2 mRNA vaccines sensitize tumours to immune checkpoint blockade. | yes |
| 41332811 | 2025 | Deconvolving SARS-CoV-2 mRNA vaccine impact on immunotherapy-related survival in a pandemic. | yes (preprint-sourced; `[VERIFY]`) |
| 41415267 | 2025 | Variant-adapted COVID-19 vaccine boosters enhance humoral immunity and limit IgG4 accumulation  | yes |
| 41436670 | 2025 | Signatures of Trained Immunity Following mRNA Vaccination: Differences Between mRNA-1273 and BN | yes |
| 41497694 | 2025 | Synthetic messenger RNA vaccines and transcriptomic dysregulation: Evidence from new-onset adve | yes |
| 41540901 | 2026 | Repeated mRNA vaccination and breakthrough infection reveal durable dominance but diminishing r | yes |
| 41622397 | 2026 | IgG4 Neutralization and Sustained Total IgG Fc-Effector Functions Following Repeated SARS-CoV-2 | yes |
| 41638631 | 2026 | Biomimetic and personalized nanovaccines in cancer immunotherapy: Design innovations, translati | partial |
| 41690454 | 2026 | Validation of "SARS-CoV-2 mRNA vaccines sensitize tumors to immune checkpoint blockade" in an i | yes |
| 41729118 | 2026 | From Vaccines to Therapeutics: The Need for Distinct mRNA-LNP Design Principles. | yes |
| 41792746 | 2026 | A stable two-component cationic liposome platform for mRNA delivery induces CD8+ T-cell respons | partial |
| 41976774 | 2026 | Impact of Prior mRNA COVID-19 Vaccination on PFS2 in NSCLC Patients Receiving Second-Line Immun | yes |
| 42326525 | 2026 | PEG-associated efficacy loss in lipid nanoparticles persists across formulation modifications f | yes (preprint-sourced; `[VERIFY]`) |
| 42330421 | 2026 | Deconvolving SARS-CoV-2 mRNA Vaccine Impact on Immunotherapy-Related Survival. | no — title only; not read |
| 42350043 | 2026 | COVID-19 mRNA vaccination and immune-related adverse events in patients with cancer receiving i | yes |
| 42379805 | 2026 | Impact of COVID-19 Vaccine Type on the Efficacy and Safety of Nivolumab in Patients With Metast | yes |
| 42427502 | 2026 | Multi-compartment immune and tumor cell reprogramming by IFNa2 overcomes colon cancer immunothe | partial |
| 42477513 | 2026 | Anti-PEG Antibodies From mRNA COVID-19 Vaccines Affect In Vitro Measurements of Pegylated Drug  | yes |
| 42514893 | 2026 | Anti-PEG Immunogenicity of mRNA-LNP Vaccines in Humans: Evidence for Population-Level Changes i | yes |
| 42634894 | 2026 | BNT162b2 mRNA vaccination activates spike-reactive regulatory T cells in humans. | yes |
| 42673464 | 2026 | Interpreting vaccine-associated survival differences in immune checkpoint inhibitor therapy. | yes |
| 42722885 | 2026 | COVID-19 vaccination around immune checkpoint inhibitor start and survival in a nationwide coho | yes |
| 42853633 | 2026 | Effects of natural killer cell depletion on innate and adaptive immune responses to COVID mRNA  | yes |
| 42864592 | 2026 | PEG-associated efficacy loss in lipid nanoparticles persists across formulation modifications f | no — duplicate-title record of 42326525; text read via 42326525 (preprint-sourced; `[VERIFY]`) |
| 42933668 | 2026 | Uncovering the lymphatic uptake, pharmacokinetics, and biodistribution of mRNA-lipid nanopartic | yes |
| 43097163 | 2026 | Clinical Pharmacology of Personalized mRNA Neoantigen Vaccines in Oncology: Molecular Design, C | yes |
| 43132781 | 2026 | COVID-19 Vaccination around ICI initiation and survival in lung, kidney, and melanoma. | yes |

*Every PMID above appears in a record returned by NCBI E-utilities this session (`pubmed_fetch.py`), so none is fabricated; whether each supports the claim attached to it is limited to what the abstract states. No NCT other than the one printed in PMID 41622397's abstract is cited.*


