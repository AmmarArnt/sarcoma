# mRNA Oncogenic-Risk Specialist — Night 23 (2027-01-02)

Role `mrna-oncogenic-risk` · NER team `mrna-oncogenic-risk` · Era B · **Research simulation only — not medical advice, not a testing or treatment recommendation.**
`SCOPE.md` is normative. The unit of analysis is the **disease phenotype** (small round-cell sarcoma, Ewing-like / CIC-like, no confirmed fusion), not a person. Nothing below assesses, times or advises on any individual's vaccination, regimen or tumour, and it makes **no statement about whether any individual's vaccination affected any tumour, in either direction.** Vaccine advocacy and anti-vaccine framing are both out of scope. No investigator was contacted, nothing was posted outside the repository, no file under `.claude/` was written, nothing was committed, and **no `sims/` directory and no sim number was created or claimed** (63 is the lead's). Tonight's trial sweep was not re-run (verified NIL per the brief).

## One-line summary

Covers (A) a live search for any verified TMB figure for CIC-rearranged / CIC-DUX4 sarcoma — **answer: yes, at three levels of specificity, all low (0–4.5 mut/Mb) but none a published cohort-level figure; the only multi-patient figure is a DERIVED subset I built by joining a public release's own structural-variant table to its own TMB field (5 patients with a value, 0–1.0 mut/Mb)**; (B) two bone-targeted osteosarcoma delivery papers — **a recorded checked-negative**; (C) a bounded pharmacovigilance refresh — **nothing new**. Excludes every individual-level inference, any dose/timing/sequencing statement, and any claim not tied to a record fetched this session.

## Confidence (whole output)

**Medium.** Task A's *existence* claims are firm (each read in PMC full text or the provider's served table this session), but the only multi-patient CIC figure is **derived by me, not published, n = 5 with a value**, and the same join method applied to the second public release produced an obviously label-discordant subset — so the method is not validated and I say so in §1.4. Task B is abstract-level by design; Task C is a negative bounded by the named searches.

## Phenotype lens (applies to every item; calls in §8 and §5)

The subtype is the **chemo-responsive** one (>95% necrosis to first-line VDC/IE; complete radiographic response of relapsed lung nodules to four cycles of ifosfamide). **That response is the thing being studied, so it is the thing not to break.** Calls are **BLUNT / PROTECT / UNTOUCHED**, or **UNEXAMINED** (nobody looked) — **never a-priori "untouched"**. A lead that would blunt the response is reported as a **HAZARD** however good its own mechanism looks. **None of tonight's items is advanced as a lead**; the lens calls are therefore mostly `UNEXAMINED` and I say so rather than padding.

## Pre-stated priors (written before I searched)

- P(a *published cohort-level* numeric TMB figure for CIC-rearranged sarcoma exists in PubMed abstracts/PMC text) = **0.15**. *Outcome: not found (as predicted).*
- P(the three survival cohorts carry a TMB figure) = **0.03**. *Outcome: confirmed none (§1.1).*
- P(a public release carries a *CIC-specific* TMB by any route) — **I had no prior; I did not anticipate the structural-variant route.** It was found by listing cBioPortal's molecular profiles, not by literature search. Stated so the reader knows the best finding tonight was not forecast.
- P(both bone papers carry anything that reaches a lung nodule) = **0.05**. *Outcome: confirmed (§2).*
- P(new peer-reviewed BNT162b2 → sarcoma incidence/progression signal since night 21) = **0.05**. *Outcome: none (§3).*

---

## 1. TASK A — is there a verified TMB figure for CIC-rearranged / CIC-DUX4 sarcoma?

### 1.1 The three survival cohorts — RE-FETCHED live this session, and confirmed survival-only

| PMID | Design / n | Endpoint in the abstract | TMB / mutational-burden content (PMC full-text keyword sweep this session) |
|---|---|---|---|
| **28346326** (*Am J Surg Pathol* 2017) | 115 CIC-rearranged patients, clinicopathologic; survival in **57** with follow-up; **CIC-DUX4 detected in only 57% of cases** | 5-yr survival **43%** vs **77%** in age/stage-matched Ewing, P = 0.002 | **0 hits** for TMB / mutation burden / mut/Mb |
| **36537582** (*Cancer Med* 2023) | **79** CIC-RS patients, French NETSARC+, central pathology review | median OS **18 months** | **0 relevant hits** (one spurious regex match in the funding/COI text) |
| **35178869** (*Cancer Med* 2022) | **18** patients (19 cases in a table), multi-centre retrospective | median duration of systemic-treatment response **2.1 months**; one durable complete response to VDC/IE | **Yes, qualitative + one number, in the full text only:** "TMB was reported as **low** in five patients … across different platforms **without defined intervals**"; **one** patient "with a TMB of **4.5 mutation/mb**" |

**Confirmed:** the first two carry no TMB at all; the third carries one number (4.5 mut/Mb, n = 1, platform not stated). The abstracts of all three contain no TMB figure. **n=18 cohort's TMB note is in the body, not the abstract.**

### 1.2 What exists — five levels of specificity (do NOT pool across levels)

**Level I — a CIC-rearranged case, a numeric TMB, in the text of a published paper (n = 1 each):**

| PMID | What it is | TMB | Assay | Note |
|---|---|---|---|---|
| **36591446** (*Front Oncol* 2022, case report) | One CIC–DUX4 fusion-positive pelvic sarcoma, RE-FETCHED + PMC text read | **0.5 Muts/Mb**, MSS | Illumina targeted NGS, **672-gene DNA + 633-gene RNA**; **panel/provider name not stated** in the text I read | Also a *POLE* exon 22–31 long deletion, effect undetermined; TMB 0.5 argues against an ultramutator phenotype **in this one case**. Its own Table 1 cites "Sedighim et al." (n=1, low TMB, MSS) — **named there only; no PMID printed, not fetched.** |
| **40128305** (*npj Precis Oncol* 2025, case) | One CIC::DUX4 sarcoma with a response to nivolumab + relatlimab; RE-FETCHED + PMC text read | **0** (baseline sample), MSS | **MSK-IMPACT 505** (hybridisation capture); TMB = nonsynonymous mutations / bp sequenced; fusion confirmed by Archer RNA panel | **Carried from the register (`L-MRNA-TMB-LOW-CIC`), now re-verified.** The one documented ICI response in this disease occurred at TMB 0 — see §1.5. |
| **35178869** | as §1.1 | **4.5 mut/Mb** | not stated | pembrolizumab-treated patient in the series; n = 1 |

**Level II — CIC-rearranged, TMB "low", no number:**
**27664537** (*Hum Pathol* 2016; title: "… demonstrates low mutational burden"): **11 samples from 8 patients** (n_records 11, **n_patients 8 — the smaller is the n**, ADR-0033), **Ion AmpliSeq Comprehensive Cancer Panel, 409 genes, 1,688,650 bases targeted**; "twenty high confidence somatic mutations across the eleven samples", no recurrently mutated gene, and the paper itself notes the recurrent *KMT2D* variant in a sample pair is "likely … germline". **No TMB value is reported.** *[derived by me, NOT reported, do not cite as a TMB: 20 / (11 × 1.69 Mb) ≈ 1.1 calls per Mb per sample; it counts duplicated calls across sample pairs and at least one probable germline variant, and I did not establish matched-normal status.]* **29901569** (*Am J Surg Pathol* 2018): **4 renal** CIC-rearranged sarcomas (2 CIC-DUX4, 1 CIC-NUTM1, 1 not profiled), comprehensive genomic profiling on 3; "all 4 … had **low mutation burden**" — **no number**, and 4 cases of which 3 were profiled is the n.

**Level III — DERIVED: SV-called CIC-rearranged samples inside a public release, with that release's own TMB field (mine, not published).** See §1.3. **This is the only multi-patient CIC-specific figure.**

**Level IV — a labelled *round-cell stratum* that contains CIC-rearranged cases (class claim, not a CIC claim).** See §1.3.

**Level V — pan-sarcoma (class claim for "sarcoma"; not CIC):** MSK-IMPACT (Nacev, **PMID 35705560**, 2,138 sarcomas / 45 entities): median TMB range across common subtypes 0.9–3.0 mut/Mb; Foundation Medicine FoundationOne Heme (**PMID 35705558**, 7,494 sarcomas / 44 histologies): median **2.4 mut/Mb (IQR 0.8–4.0)**, TMB ≥10 in **3.9%**, translocation-associated sarcomas lower than genomically complex (median **1.6 vs 2.4**, P < 4×10⁻⁶¹); ORIEN whole-exome (**PMID 40328759**, Nat Commun 2025, **1,340 samples / 1,232 patients / 42 subtypes**): median **0.73 mut/Mb** by WES, metastatic > primary, **no CIC / DUX4 string anywhere in the full text** (HTTP 500 from Europe PMC; read via NCBI efetch). **ARCAGEN (PMID 33262201):** 77 patients, 41 sarcomas, FoundationOne Heme, median 3 Muts/Mb (range 0–52), no CIC. TCGA-SARC (**29100075**): 206 adult STS of **6 types** — *none a round-cell sarcoma* — so it cannot carry a CIC figure by construction. Ewing (P1 proxy): **0.15 mut/Mb** by WGS, **PMID 25010205**, 101 EFT (65 tumours + 36 lines).

### 1.3 The derived finding — how it was made, and what it is

**Route.** Listing cBioPortal's molecular profiles for the two large sarcoma releases showed that **both carry a structural-variant profile**. I pre-declared (ADR-0030, in the script header, before the query) the question, the estimator, the detection floor and the verdict rule, ran `POST /api/structural-variant/fetch` for **CIC (Entrez 23152)**, fixed a **partner tiering from the repo's own D1/D2 list, not from any TMB value**, and only then joined TMB. *(One honest disclosure: the tiering was fixed after I had seen that CIC SV records exist but before I joined any TMB value to them.)* Served-object fingerprints are in `oncogenic-risk-lookup-results.txt` (sha256 of the bytes received; **no upstream checksum exists — ADR-0027**; cBioPortal is a live service, so a re-run may differ).

**Study A — `sarcoma_mskcc_2022` = Nacev et al., PMID 35705560, MSK-IMPACT 341/410/468 genes, 2,138 samples = 2,138 patients.** Provider label for every SV-called sample: **"Round Cell Sarcoma, Other"** (6/6 canonical, 2/2 non-DUX4 — **full concordance between the SV call and the round-cell label**). The SV records are annotated "CIC-DUX4 fusion" and, in one, "DUX4-CIC fusion - Archer" (RNA-confirmed).

| Tier | n_patients (= n_samples) | Partner | TMB (CVR_TMB_SCORE, mut/Mb), individual values | Primary / met | Purity |
|---|---|---|---|---|---|
| **T1 CIC::DUX4** | **6** | DUX4 | **0, 0.9, 0.9** — **3 of 6 have no value in the served table** (cause not established: not-reported vs zero; **not imputed**) | 6/6 primary | 30–80% |
| **T2 CIC::non-DUX4** | **2** | LEUTX, NUTM1 | **1.0, 0** | 2/2 primary | 60% |
| T3 DUX4-paralog (DUX4L4) | 0 in A | — | — | — | — |
| T4 other CIC SV records (intergenic / intragenic / random partner) | 6 (3 labelled Round Cell Sarcoma, Other) | — | **not counted as CIC-rearranged** | — | — |

**Read:** of **8** SV-called CIC-rearranged patients, **5 have a TMB value: 0, 0, 0.9, 0.9, 1.0 mut/Mb** (median 0.9, max 1.0). **Detection granularity is one mutation ≈ 0.9–1.0 mut/Mb on these panels** — so "0", "0.9" and "1.0" are **0, 1 and 1 mutation**. The whole RCS-other stratum (n = 35, 21 with a value) reads **median 0.9, IQR 0.9–1.1, range 0–2.0**, and **8 of its 35** carry a T1/T2 CIC SV call — i.e. roughly a quarter of that stratum is CIC-rearranged **by SV call**, the rest unknown (BCOR-altered, EWSR1-non-ETS, fusion-negative are all candidates; not split out).

**Study B — `sarcoma_msk_2022` = the 7,494-sarcoma release (PMID 35705558), which is FoundationOne Heme (465 genes + RNA-seq of 333 rearranged genes), tumour-only ("Unmatched").** ⚠ **cBioPortal titles this study "MSK"; the paper's own text says Foundation Medicine's F1Heme — a provider-label mismatch (ADR-0032), noted, unresolved.** **Study B's stratum "Undifferentiated Round Cell Sarcoma/Ewing-Like" (URC/EL): n = 58 (= 58 patients), `MUTATION_LOAD` median 1.61, IQR 0.81–3.23, max 6.46, 0/58 ≥ 10 mut/Mb; granularity 0.807 mut/Mb (one mutation ≈ 1/1.24 Mb).** That is a **class figure** (fusion-negative-or-unspecified round-cell/Ewing-like), **not a CIC figure** — and **0 of the 58 carry a CIC SV record.**

### 1.4 Quality flags — read before quoting anything in §1.3 (these are findings)

1. **The same join, applied to Study B, produces a label-discordant subset — the method is NOT validated.** Study B has **41 CIC-partner SV records; 16 patients with a CIC–DUX4 call; 14 of them are labelled WD liposarcoma, leiomyosarcoma, angiosarcoma, solitary fibrous tumour, osteosarcoma, UPS, etc., 2 are labelled Ewing, and none is labelled URC/EL** (0 of 58). Either those are **DNA/RNA-caller artefacts** (DUX4 sits in a multi-copy repeat — compatible with the documented caller-failure literature, PMID 24950227 — but I did not establish that mechanism) or **provider mis-labels**; I cannot distinguish them. **Their TMB (median 1.61, range 0–5.65) is therefore NOT reported as a CIC figure.** Study A's 6/6 concordance is internal evidence *for A*, not validation of the method.
2. **A pre-declared field was wrong and the error was caught by a reproduction check.** Lookup 1 declared Study B's `TMB_NONSYNONYMOUS` as the TMB field; its values are multiples of 1/30 (count ÷ 30 Mb), pan-sarcoma median 0.033 — **not mut/Mb**. `MUTATION_LOAD` reproduces the paper's own stated median and IQR to three figures (**2.4224, IQR 0.8075–4.0373 vs stated 2.4, 0.8–4.0**). Switching fields is declared **post-hoc** in `oncogenic-risk-lookup-3-…` with no threshold or stratum changed (ADR-0034: the re-cut was of a *unit*, validated externally, not of a bar). **Any later sim pulling TMB from this release must use `MUTATION_LOAD`, not `TMB_NONSYNONYMOUS`.**
3. **Missing values.** 3/6 T1 samples have no TMB in the served table; 14/35 RCS-other samples have neither `CVR_TMB_SCORE` nor `MUTATION_COUNT`. If "missing" means "not reported" the 5-value subset is a selected subset; if it means "zero" the true values are lower. Either way **no value exceeds 1.0 mut/Mb**, but the direction of the bias is unknown.
4. **All 8 SV-called samples are primary, diagnostic-era tissue.** Nothing is post-alkylator. **The index phenotype's own TMB at relapse is unmeasured, and this release cannot speak to it** (FH-1).
5. **Overlap.** Studies A and B are different assays on overlapping institutions; patient overlap cannot be excluded, so **I did not pool them**.
6. **Short-read / panel detection floor.** A zero in a served SV table is not the absence of a CIC rearrangement (`CASE-BASELINE.md` §2 addendum; FISH false-negative 14–43%).

### 1.5 The claim about the SEARCH (ADR-0026), stated as such

> **Found:** (i) no *published cohort-level* numeric TMB for CIC-rearranged sarcoma **in PubMed (abstracts) or PMC full text** across the ~18 queries/records listed in §9; (ii) three single-case numbers (0.5, 0, 4.5 mut/Mb) and two qualitative "low" series (n_patients 8 and 4); (iii) **a derived SV-called subset in one public release: 5 of 8 patients with a value, 0–1.0 mut/Mb.**
> **Not found in:** the three survival cohorts (28346326, 36537582, 35178869-abstract); TCGA-SARC (no round-cell type by construction); the ORIEN WES cohort (no CIC stratum); ARCAGEN; **16 public cBioPortal studies scanned for any sample-level label naming CIC or DUX4 — 0 hits in all 16** (the two SV-bearing releases hold SV *records*, not CIC *labels*).
> **NOT searched / not retrievable — the next sources:** **(1) Nacev et al. Supplementary Data 1 (per-subtype TMB incl. "RCS (other)")** — Europe PMC's supplementary endpoint returned HTTP 500 and a hang, then I stopped; **(2) the Source Data for Fig. 4b of PMID 35705558** (URC/EL TMB distribution); **(3) AACR GENIE proper** (not served by cBioPortal's public API; needs Synapse login — the tool is missing, not the data); **(4) cBioPortal's *mutation* profiles for the 8 SV-called samples, to recompute a per-sample count myself** (including the 3 with no TMB value); (5) Foundation Medicine / Tempus / Caris registry data (proprietary); (6) the OncoTree API (redirected to an HTML page; not resolved); (7) EMBASE and preprints.
> **I am NOT claiming that no such figure exists.** "Not found" is a statement about these sources on 2027-01-02.

### 1.6 What it means for CLIN-10 (feasibility constraint only — not a lead)

- **Tier `Mechanistic`** (descriptive human-tumour sequencing; no intervention). **F-band effect on CLIN-10: the SNV-neoantigen route rests on a small candidate pool** — the most specific data put CIC-rearranged tumours at **0–1 detected mutations on a ~1 Mb panel, 0–4.5 mut/Mb across all published numbers**, none near the ≥10 mut/Mb convention (35705558: 3.9% of all sarcomas reach it). A panel of 410–505 genes samples ~1 Mb; it **cannot resolve a neoantigen count**, only a ceiling on its order of magnitude.
- **Do not run the inference "low TMB ⇒ immunotherapy will not work" in this file.** The one published ICI response in this disease occurred at TMB 0 (40128305, n = 1). TMB is not a validated predictor here.
- **Driver applicability:** the TMB observation is **fusion-agnostic as a tumour property** (SNV counts do not depend on the fusion) but the *SV-called subset* is by definition **fusion-called** (D1+D2, ≈ 0.42); under D4/D5 the class figures (RCS-other, URC/EL) are the closer proxy. **That the index phenotype has no confirmed fusion makes the URC/EL-type stratum arguably the nearer label, not the CIC-DUX4 cases** — a label-level observation, not a molecular one.
- **Evidence in CIC-DUX4 specifically:** yes for Levels I–III above (low n); **none direct for the index phenotype.**
- ⚠ `vector-comparison.md` line 582 ("**No verified TMB figure exists for CIC-rearranged sarcoma**") is **now partly stale — corrected forward, not in place** (see §13).

---

## 2. TASK B — the two bone-targeted delivery papers: **recorded checked-negative** (thin, as expected)

Both abstracts **RE-FETCHED live this session** (`pubmed_fetch.py`); **abstract-level only — full text not read, by design.**

- **PMID 43262778** (*Biomater Adv* 2026, doi 10.1016/j.bioadv.2026.215375): a **review** of injectable hydrogels for **osteosarcoma** (localised chemo, photothermal/photodynamic, immunotherapy, gene delivery, macrophage regulation, bone regeneration). **A review is not evidence of its own claims.** Tier: no claim advanced.
- **PMID 43265059** (*Bioact Mater* 2026/27, doi 10.1016/j.bioactmat.2026.12.012): a **spatially engineered gelatin-methacryloyl/nano-hydroxyapatite hydrogel** — an antitumour domain (Prussian blue + glucose oxidase → ATP depletion, HSP70/HSP90 suppression, mild photothermal therapy; PB's catalase-like activity clears GOx-generated H₂O₂) over a regenerative domain — tested in a **rat post-tumorectomy osteosarcoma bone-defect model**, suppressing tumour bioluminescence with no recurrence at the endpoint. Tier `Preclinical-Animal` (rat, one model).

**Why it closes:** both are **surgically implanted, bone-defect-local** delivery for a **bone** tumour that is **not round-cell** (osteosarcoma — the project has twice this week down-weighted an osteosarcoma paper), and this phenotype's disease burden is the **lung** (12 nodules at diagnosis; oligometastatic lung relapse). **Neither is a route that reaches a small, well-perfused lung nodule.** Same finding as the existing **`L-MRNA-OSTEO-DELIVERY-NIL`** (night 19), now for two more papers; no mRNA or LNP content in either abstract. **Confidence 0.90** in the negative *for this lane*; `UNEXAMINED` for the full text. **Alkylator call: `UNEXAMINED`** (local ROS generation/quenching is not a systemic-alkylator interaction, but nobody looked). **Closed; no budget spent beyond two fetches.**

---

## 3. TASK C — pharmacovigilance refresh: **nothing new** (bounded)

All searches run this session with `pubmed_fetch.py`, PubMed, date-windowed (PubMed `pdat` is month-granular, so windows are imperfect):

| # | Search (vaccine term = BNT162b2 / mRNA vaccine / COVID-19 vaccine/vaccination / SARS-CoV-2 vaccine / mRNA-LNP) | Window | Records |
|---|---|---|---|
| c1 | vaccine × {cancer, tumour, neoplasm, malignancy, sarcoma, carcinogenesis, oncogenesis} × {incidence, risk, cohort, recurrence, progression, case report, mortality, surveillance, pharmacovigilance} | 2026-12-01 → 2027-01-02 | 24 |
| c2 | vaccine × {sarcoma, soft tissue, bone tumour, Ewing, osteosarcoma, round cell} | 2026-11-01 → 2027-01-02 | 3 |
| **c3 — refutation-worded** | vaccine × {cancer, sarcoma, malignancy} × {"no association", "not associated", "no increased risk", null, "no evidence", "did not increase", safety, "no significant"} | 2026-11-01 → 2027-01-02 | 16 |
| c4 — supporting-direction | vaccine × {"turbo cancer", "rapid/accelerated progression", "tumour progression", "post-vaccination", "following vaccination"} × {cancer, tumour, lymphoma, sarcoma} | 2026-11-01 → 2027-01-02 | 6 |

**42 unique records; none is an oncogenesis-incidence, progression or pharmacovigilance signal study.** Highest PMID above night 21's 43254928 that is on-topic: none (43262843 is an in-silico HPV vaccine design paper). Items seen: **43132781** (*Nat Commun* 2026; TriNetX target-trial emulation, n = 11,870 on first-line ICI, **604** vaccinated; lung OS HR 0.82, none in RCC/melanoma) — **carried, a survival-in-treated-cancer association, not oncogenesis**; **43239577** (*Vaccines* 2026; prospective, **n = 284**, 110 at 4.5 years; immunogenicity + COVID outcomes only, no oncologic endpoint) — **new to the repo by grep, irrelevant to the question**; **43227571** (n = 216) and **42118165** (n = 30, autoantibody array) — carried from night 21; **42634894** (spike-reactive Tregs after BNT162b2; title-level only, not read — for the immune lane).

**No non-peer-reviewed source was used.** The brief's own sweep (Europe PMC `SRC:"PPR"`, 0 preprints for the window) is carried, not re-run.

**Population and detection limit of the standing negative evidence (CARRIED from night 19/21, NOT re-fetched this session):** the Korean national series (PMID 42919412; **36,024,394** people; 176 months; bone **9,247**, mesothelial/soft-tissue **21,719**; bone RR **0.923**, 99% CI **0.714–1.195**) **excludes a CIC-restricted effect only above ~3-fold at a generous 5%-of-category share, and only above ~10–24-fold at the "<1% of sarcomas" ceiling. "The instruments cannot see an effect this small" — NOT "no effect."** The Seoul cohort (PMID 41013858; n = 8,407,849) reports positive 1-year HRs in common cancers and **has no bone or soft-tissue stratum** (detection limit not computable — the phenotype is not an outcome). PMID 38721172 is **retracted** (notice 38933341) and is not cited as signal.

---

## 4. Signal or absence-of-signal, with population size and detection limit

| Instrument | Population | Result | Detection limit |
|---|---|---|---|
| TMB, CIC SV-called subset (Study A; **derived**) | **5** patients with a value of **8** SV-called (0, 0, 0.9, 0.9, 1.0 mut/Mb) | all ≤ 1.0 | Granularity **1 mutation ≈ 0.9–1.0 mut/Mb**; cannot distinguish 0 from 1 mutation; 3/8 missing; **cannot resolve a neoantigen count** |
| TMB, RCS-other stratum (Study A) | n = 35 (21 with value) | median 0.9, IQR 0.9–1.1, 0–2.0 | same; stratum only ~¼ CIC by SV call |
| TMB, URC/EL stratum (Study B) | n = 58 | median 1.61, IQR 0.81–3.23, max 6.46, 0 ≥ 10 | granularity 0.807 mut/Mb; tumour-only calls; **0/58 carry a CIC SV record** |
| Three CIC cohorts, survival (28346326 / 36537582 / 35178869) | 115 / 79 / 18 | no TMB (one 4.5 mut/Mb in n = 1) | — |
| 16 cBioPortal studies, any label naming CIC/DUX4 | see `oncogenic-risk-lookup-results.txt` (samples 41–2,138 each, sum > 9,000) | **0 label hits** | A **label** zero, not a tumour zero (ADR-0032) |
| Korea ITS (42919412), **carried** | 36,024,394; 176 mo | flat in bone, mesothelial/soft-tissue | ≳3× (generous) / 10–24× (ceiling) |
| Seoul NHIS (41013858), **carried** | 8,407,849 | positive in common cancers; no sarcoma stratum | **not computable** |
| Tonight's PubMed pharmacovigilance sweep | 42 records, 4 queries | no signal study | a *search* floor, not a population floor |

**Net:** no vaccine oncogenesis signal tonight; detection floor unchanged; "cannot see" ≠ "no effect"; **no statement about any individual.**

---

## 5. Per-claim table — tier · mechanism · confidence · phenotype-lens call · evidence in CIC-DUX4 specifically

| # | Claim | Tier | Mechanism (molecular) | Confidence | **Lens** | CIC-DUX4 direct? |
|---|---|---|---|---|---|---|
| T1 | CIC-rearranged sarcoma has low panel TMB in every case/series that reports a number (0.5; 0; 4.5 mut/Mb; n = 1 each) | `Mechanistic` | Fusion-driven, genomically simple tumour: few somatic SNVs on 410–672-gene panels | **0.70** | N/A (descriptive) | **Yes, n = 3 single cases** |
| T2 | A derived SV-called CIC-rearranged subset in MSK-IMPACT has TMB ≤ 1.0 mut/Mb (5 of 8 with a value) | `Mechanistic` | same | **0.55** — derived, missing data, method unvalidated on Study B | N/A | **Yes, n = 5 (derived)** |
| T3 | The round-cell strata in public releases are low-TMB (RCS-other median 0.9, n = 35; URC/EL median 1.61, n = 58) | `Mechanistic` | same | **0.70** as class facts; **0.20** as a CIC statement | N/A | **Partly (~¼ of RCS-other is CIC by SV call); none for URC/EL** |
| T4 | A CIC-specific cohort median TMB is **not** available in any source searched | — (search claim) | — | **0.85** that the search was adequate to the named sources; **0.00** that no figure exists anywhere | N/A | — |
| T5 | Study B's CIC–DUX4 SV calls are label-discordant (14 of 16 in unrelated histologies) | — (data fact) | artefact vs mis-label unresolved | **0.95** on the count; **unknown** on the cause | N/A | — |
| T6 | Low TMB constrains an SNV-neoantigen (CLIN-10) route's candidate pool | `Theoretical` | Fewer somatic coding variants → fewer candidate mutant peptides | **0.60** on direction; **panel TMB cannot quantify the pool** | **UNEXAMINED** against the alkylator response (no data on vaccine × ifosfamide) | None direct |
| T7 | Both bone hydrogels are out of compartment for a lung-dominant phenotype | `Preclinical-Animal` (43265059) / review (43262778) | Implanted local delivery at a bone-defect site | **0.90** (abstract-level) | **UNEXAMINED** | None; osteosarcoma |
| T8 | No new peer-reviewed BNT162b2 → sarcoma signal since night 21 | `Dietary-Observational` rung (association-level; used for the rung only) | none (no mechanism) | **0.80** that nothing new reached me | **UNTOUCHED** is *not* asserted — **UNEXAMINED** on the alkylator axis | None |

**Atypical-case / driver note:** everything in §1 is **fusion-agnostic as a tumour property but fusion-called as a cohort definition.** SNV-neoantigen vaccination is driver-robust in principle; **junction-specific** approaches are not (≈ 0.42 posterior, D1+D2; D1 0.311 ≈ D4 0.306 tied; "not CIC-DUX4" is not established — ~26% cryptic CIC-DUX4 still holds).

---

## 6. Relevance flags for V2 (Compiler Protection / DNA repair)

1. **Low TMB is compatible with repair-proficient biology and with the POLE-as-direct-fusion-target finding (40760094, carried) — and does not discriminate them.** A low mutation count does not measure repair capacity; TMB in this class is also low in Ewing (0.15 mut/Mb WGS, 25010205). Read as `UNEXAMINED` for V2's repair-limited/SLFN11 read — **do not use TMB as a DDR proxy.**
2. **Alkylators are mutagenic; every TMB in §1 is diagnostic-era (primary) tissue.** The relapse-era TMB after alkylator exposure is **unmeasured** in this class (FH-1). That is a V2-relevant gap, stated as a gap.
3. **A POLE deletion with TMB 0.5** in one CIC-DUX4 case (36591446) is a single observation; no proofreading-domain claim is made (`[VERIFY]`).
4. mRNA-vaccine oncogenesis: **no V2 oncogenesis route is supported**; the standing V2 coverage gap for POLE/HSP90/ACSL4 × BNT162b2 (night 21 `UNSUPPORTED`) is unchanged.

## 7. Relevance flags for V4 (Immune Watchdog)

1. **CLIN-10 (mutanome vaccine):** the feasibility constraint is now **quantified at the order-of-magnitude level** (§1.6) — ceiling ~0–4.5 mut/Mb, panel-resolved at ≤ 1.0 in the only multi-patient subset — **but CLIN-10 stays `Theoretical`**: panel TMB cannot count neoantigens, a relapse-era TMB is unmeasured, and tissue for calling them is a property of the phenotype (chemo-complete-response lesions leave no residual tissue to sequence) — stated as a mechanism of the phenotype, not as advice.
2. **Do not read low TMB as predicting ICI failure** (TMB 0 in the documented responder, 40128305, n = 1; and MHC-I suppression by CIC::DUX4/P300/CBP is a separate, immunologic mechanism — 41299516, mouse model).
3. **Fusion-agnostic vs fusion-contingent:** SNV-neoantigen route = fusion-agnostic (but needs SNVs that barely exist); junction-specific = fusion-contingent.
4. **A low TMB constrains the mutanome/neoantigen (SNV) route specifically; it does NOT constrain an unmutated tumour-associated-antigen (TAA) or aberrantly-expressed tumour-specific-antigen route.** The lead reports that tonight's headline paper (PMID 43265454) describes immunopeptidomics antigens that are unmutated TAAs and aberrantly expressed TSAs, not junction neoantigens. **That PMID is CARRIED from the lead's message; I did not fetch it this session and did not read it.** This sits alongside FH-2, which is about non-SNV sources; it is not evidence for it.
5. No mRNA-vaccine-specific V4 item arises from this specialist tonight; the immune-effects specialist owns that.

## 8. Alkylator call (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED) on everything advanced

| Item | Call | Why |
|---|---|---|
| TMB findings (§1) | **N/A — descriptive measurement, no intervention** | Not a lead; nothing to blunt |
| CLIN-10 / SNV-neoantigen route constrained by §1 | **UNEXAMINED** | No data on a neoantigen vaccine × ifosfamide/cyclophosphamide response; an *a-priori* "untouched" is not an examination |
| Bone hydrogels (43262778, 43265059) | **UNEXAMINED** | Local; systemic alkylator interaction never examined; out of compartment regardless |
| Pharmacovigilance negative (§3) | **UNEXAMINED** | A signal search, not an interaction study. *The one route that could blunt with no PK change is `L-MRNA-DOSEINTENSITY-HAZARD` (night 19, 0.10), which I did not re-examine — named so its absence tonight is not read as refutation.* |
| FH-1 (relapse TMB) | **UNEXAMINED** | A measurement hypothesis about alkylator *consequences*; it would not be acted on as a lead |
| FH-2 (non-SNV neoantigen sources) | **UNEXAMINED** | In-silico enumeration; no intervention |

**No HAZARD flagged tonight — and that is because nothing advanced, not because anything was cleared.**

---

## 9. Identifiers — RE-FETCHED this session vs CARRIED

**RE-FETCHED live from NCBI this session (`pubmed_fetch.py`, abstract read):** 28346326 · 36537582 · 35178869 · 43262778 · 43265059 · 27664537 · 36591446 · 40128305 · 41299516 · 41792463 · 25010205 · 41880642 · 35705560 · 35705558 · 40328759 · 33262201 · 42531431 · 29100075 · 29901569 · 41725147 · 41130522 · 42125688 · 40298239 · 42653206 · 43132781 · 43239577 · 43227571 · 42118165 · 42634894 (title only).
**Full text (PMC) also read this session** (keyword sweeps + context, not skims): 35705560 · 35705558 · 40328759 · 40128305 · 36591446 · 27664537 · 35178869 · 33262201; keyword sweep only: 28346326 · 36537582. **Not full-texted: everything else above (abstract level).** 42531431 has no PMC copy.
**CARRIED, NOT re-fetched:** 42919412, 41013858, 38721172 / notice 38933341 (night 19/21 pharmacovigilance); 40760094 (POLE as a direct CIC::DUX4 target; `CASE-BASELINE.md`); 24950227 (short-read caller failure on CIC::DUX4; `CASE-BASELINE.md`); the register rows `L-MRNA-TMB-LOW-CIC`, `L-MRNA-TMB-NOCOHORT`, `L-MRNA-OSTEO-DELIVERY-NIL`, `L-MRNA-DOSEINTENSITY-HAZARD`, `L-MRNA-EPI-CANNOT-SEE` (read, not re-earned). **"Sedighim et al."** appears only as a citation inside 36591446's Table 1 — **named, no PMID printed, not fetched.**
**Non-PubMed services queried:** cBioPortal public REST API (`www.cbioportal.org`, 2027-01-02; 16 studies' sample-level clinical data, 2 SV profiles); Europe PMC full-text REST (partial; HTTP 500 on 2 records, then NCBI efetch); OncoTree API (redirected to HTML, not resolved).
**Citation-defect guard (species / route / endpoint):** every PMID above is printed with its design and n. The ones most at risk of being stripped at reconciliation: **40128305 and 36591446 are n = 1 case reports, not cohorts; 27664537 is 8 patients, not 11; 35178869's 4.5 mut/Mb is one patient; 43132781 is an observational target-trial emulation of vaccinated-vs-not within ±100 days of ICI, a *survival-in-treated-cancer* association, not an oncogenesis finding; 43265059 is a rat model; 43262778 is a review; 41299516 is a mouse model; 35705558 is FoundationOne Heme, 35705560 is MSK-IMPACT — two different assays on overlapping institutions.** "Zero fabricated identifiers" would not make any of this clean; it is not a claim of cleanliness.

## 10. Grounding (`scripts/openmed_ner.py --team mrna-oncogenic-risk`)

**Exit code 0** (ran; 46 spans, `grounding-oncogenic-risk.tsv`). Entity list was **comma-separated** (the known newline/space defect avoided). **Grounding is WEAK, not clean:** `CIC::DUX4` split into `CIC` (0.508) + `DUX4`; `mRNA-lipid nanoparticle` truncated to `mRNA-lipid` (0.506); `FoundationOne Heme` mis-typed `Simple_chemical` (0.610); `BNT162b2` and `MSK-IMPACT` typed `Gene_or_gene_product`; `tumor mutational burden`, `microsatellite stability`, `mut/Mb` not recognised at all; `gelatin methacryloyl` split (`methacryloyl` 0.520). Drugs (ifosfamide 0.960, etoposide 0.960, relatlimab 0.972, nivolumab 0.957, pembrolizumab 0.962, doxorubicin 0.876) and genes (*POLE* 0.924, *ARID1A* 0.934, *KMT2D* 0.945) ground well. **Grounding is not fact-checking and not tiering.** `scripts/research_models.py` was **not used** (nothing to rank; navigation bought nothing tonight).

---

## 11. What I Could Not Establish (and the red-team pass, ADR-0017)

- **A published cohort-level TMB for CIC-rearranged sarcoma** — not found; next sources in §1.5. **The derived subset is n = 5 with a value; 3 of 8 missing; every sample primary.**
- **Why Study B's CIC–DUX4 SV calls sit in unrelated histologies** (artefact vs mis-label), and therefore whether the join method is trustworthy at all. *This is the load-bearing weakness.*
- **Whether "missing TMB" means zero or not-reported** in Study A.
- **Whether the URC/EL or RCS-other strata contain any CIC-rearranged cases beyond the 8 SV-called** (BCOR-altered, EWSR1-non-ETS, and fusion-negative cases are the alternatives; none split out).
- **The index phenotype's own TMB**, at any timepoint — the case record (not this lane) would hold it, and this lane does not read it.
- **The supplementary per-subtype TMB table** (35705560) and **URC/EL source data** (35705558) — retrieval failed.
- **Anything about the full text of the two bone papers; the mechanism by which BNT162b2/LNP could affect any sarcoma biology** (that is the immune-effects specialist's and is `UNEXAMINED` here).

**Red-team (one pass).** (1) *Load-bearing assumption:* that a provider's SV call "CIC-DUX4 fusion" in Study A marks a real CIC-rearranged tumour — supported by 6/6 label concordance and an Archer RNA confirmation on one record, **undermined by Study B's 14/16 discordance under the identical method.** (2) *Disconfirmation searched as hard as support:* I looked for a CIC-stratum TMB **above** the low range (any of the 16 studies; the ORIEN text; the renal series) and found none — but a *search for a high value in a set that is 0.9-granular* cannot fail loudly. (3) *Alternative outside my lane:* the low counts are a **panel/tissue-quality** property (FFPE, low purity 30–80%, ~1 Mb capture) rather than biology — the panel cannot see a moderate TMB in a 30%-purity sample; this is not a vector, just an assay limit. (4) *Flip test:* if the SV-join subset is wrong, **the conclusion "CIC-rearranged tumours are low-TMB" survives on Levels I–II (three n = 1 numbers and two qualitative series) — but the "multi-patient numeric" claim does not**; so the derived subset is tagged **derived / method-unvalidated**, and T2 carries 0.55. (5) *Steer audit:* the brief framed a "real, sourced low-TMB figure" as substantive; I tested that framing rather than confirming it, and the honest result is **"low, yes; cohort-level, no; derived subset, n = 5, with a method that failed its own cross-check on the sister dataset."**

---

## 12. Forward Hypotheses (≥ 2; `Theoretical`/`Mechanistic`, never dressed as evidence; ADR-0040 falsifiers state a magnitude *and* a confounder *and* the verdict)

### [Forward Hypothesis] FH-1 — Post-alkylator relapse TMB exceeds diagnostic TMB in CIC-like / round-cell sarcoma, so every figure in §1 understates the tumour an SNV-neoantigen route would face at relapse

- **Hypothesis:** in this phenotype class, a relapse sampled after ifosfamide/cyclophosphamide-class exposure carries a higher TMB than its matched diagnostic sample.
- **Mechanistic basis:** alkylating agents produce DNA adducts and crosslinks whose error-prone repair leaves substitutions/indels in surviving clones; *in other tumours* alkylator exposure is documented to raise TMB and leave a signature `[no direct citation; mechanism inferred from alkylator mutagenesis in other tumour types]`. In sarcoma, an exome series reports **higher TMB in recurrent/metastatic Ewing than treatment-naive primaries** (PMID 41880642, WES, 39 Ewing; treatment and recurrence confounded) and the 1,340-sample ORIEN cohort reports **higher mutational burden in metastatic than primary samples, p < 0.001** (PMID 40328759). All 8 SV-called CIC samples tonight are *primary*.
- **Study design:** paired diagnostic/relapse WES (matched normal, purity-adjusted, SBS/ID signature extraction) in Ewing-like / round-cell sarcoma with documented alkylator exposure between samples; SAR-GEN (41880642) and ORIEN (40328759) are the nearest existing sources; **the CIC branch is too small to power it** (ADR-0033: the DepMap CIC branch is 3 lines, 2 patients; the MSK-IMPACT SV subset has 8 patients, all primary).
- **Falsifier (ADR-0040):** the hypothesis is **supported only if** the median paired ΔTMB ≥ **+0.3 mut/Mb** (≈ 2× the 0.15 mut/Mb Ewing WGS baseline, PMID 25010205) in ≥ 10 pairs; it is **falsified if** the upper 95% CI bound of the median paired Δ is **< +0.15 mut/Mb** (i.e. no larger than the baseline itself). **Confounder it must survive:** differential tumour purity and clonal sampling between timepoints (a low-purity diagnostic biopsy under-calls TMB; a purity-enriched relapse resection over-calls it) and survivor selection. **Pre-committed verdict: a non-firing falsifier reads "not closed", not "established".**
- **Why untested:** matched pre/post-alkylator WES in a round-cell subtype is rare and the CIC branch is tiny.
- **Alkylator call:** UNEXAMINED. **Driver applicability:** fusion-agnostic.

### [Forward Hypothesis] FH-2 — In the low-SNV CIC-rearranged tumour, the tumour-restricted immunopeptide pool is dominated by non-SNV sources (junction-spanning and derepressed CIC-target products), so a "mutanome" count is the wrong feasibility metric for CLIN-10

- **Hypothesis:** in fusion-called CIC tumours the candidate HLA-I ligands are more numerous from **fusion-junction ORFs and neomorphic CIC-target transcripts (e.g. ETV4/ETV1/ETV5-family, CCNE1 — the direct targets, PMIDs 31329165 and 40760094, carried)** than from SNVs, by a wide margin.
- **Mechanistic basis:** SNV yield is ≤ ~1 mutation per ~1 Mb panel (§1.3). CIC::DUX4 de-represses PEA3-family and CCNE1 transcription (carried from `CASE-BASELINE.md`), producing tumour-restricted *over-expression* rather than novel sequence; junction ORFs are novel sequence by construction. *Mechanistic*; **fusion-contingent (D1+D2 ≈ 0.42) — silent under D4/D5.**
- **Study design (in-silico, real data only):** in the public CIC::DUX4 lines and tumours already used by this repo (DepMap CIC branch: **3 lines, 2 patients**; `GSE60740`, `GSE279467`), enumerate junction-spanning ORFs and CIC-target transcripts versus called SNVs; predict HLA-I binders at a fixed pre-declared affinity threshold; compare counts. **Counts are navigation, not validation.**
- **Falsifier (ADR-0040):** **falsified if** the non-SNV : SNV predicted-binder ratio is **< 2 : 1** at the declared threshold in **≥ 2 of the 3 lines**; supported only at ≥ 2 : 1. **Confounder it must survive:** predicted binding without immunopeptidomic confirmation has a very high false-positive rate, and 3 lines / 2 patients cannot separate line effects from tumour effects (ADR-0033). **Pre-committed verdict: a non-firing falsifier reads "not closed."**
- **Why untested:** no CIC immunopeptidome exists in the literature I searched `[VERIFY: not searched beyond PubMed titles]`. **Alkylator call:** UNEXAMINED. **Driver applicability:** fusion-contingent.

---

## 13. Proposed register rows — ready to paste (I did NOT edit `leads-register.md` or `findings-ranking.md`)

| Lead | Claim | Night | Confidence | Tier | Independence axes | Kill criterion (ADR-0040) | Status / note |
|---|---|---|---|---|---|---|---|
| **L-MRNA-TMB-LOW-CIC — UPDATE** | CIC-rearranged TMB is low in **all three single-case numbers (0.5; 0; 4.5 mut/Mb)** and in **a derived SV-called subset of a public MSK-IMPACT release (5 patients with a value of 8: 0, 0, 0.9, 0.9, 1.0 mut/Mb)**; two series report "low" without a number (n_patients 8; 4) | **23** (2027-01-02) — **credit is the lead's call; I propose `data` axis only** (a new cohort via a different source) | **0.70** on "low" at Levels I–II; **0.55** on the derived subset | `Mechanistic` | data: **YES** (different source/cohort from night 17); method: no; assumption: no; direction: no | **Falsified if** a CIC-rearranged cohort of **≥ 5 patients** reports a **median ≥ 10 mut/Mb** on the same class of panel. **Confounder:** tumour-only calling and FFPE purity (30–80% here) can under- or over-call at 1-mutation granularity; a non-firing criterion reads "not closed" | `EXPLORING`. ⚠ Derived, not published; method **failed its cross-check on Study B** (T5). **Do not run "low TMB ⇒ ICI fails"** (responder at TMB 0, n = 1) |
| **L-MRNA-TMB-NOCOHORT — UPDATE** | **Still no published cohort-level numeric TMB for CIC-rearranged sarcoma** (ADR-0026 search claim); **but the "no verified figure exists" wording in `vector-comparison.md` line 582 is now stale**: three n = 1 numbers and one derived n = 5 subset exist | **23** | **0.85** on the search; **0.00** that no figure exists | none — a search statement | n/a | **A numeric CIC-restricted cohort TMB** in a supplement (35705560 Supp. Data 1; 35705558 Fig. 4b source data), GENIE, or a proprietary registry | `STALLED` on **named, missing tools/sources** (§1.5), not on biology |
| **L-MRNA-TMB-SV-PROVIDER-DISCORDANCE — NEW** | In the 7,494-sarcoma FoundationOne Heme release, **16 patients carry a CIC–DUX4 SV call, 14 in unrelated histologies (WD liposarcoma, leiomyosarcoma, angiosarcoma, SFT, osteosarcoma, UPS…), 2 labelled Ewing, 0 of 58 in the URC/EL stratum** — artefact or provider mis-label, unresolved | **23** | **0.95** on the count; cause unknown | none — a data-integrity fact | n/a | A reconciliation of those 16 SV records against their source reports | **`OBSERVATION`, no night credited.** Provider-label disagreement (ADR-0032); cBioPortal titles the release "MSK" though the paper says Foundation Medicine |
| **L-MRNA-TMB-FIELD-SCALE — NEW (method)** | In the same release `TMB_NONSYNONYMOUS` is **count ÷ 30 (multiples of 0.033), not mut/Mb**; `MUTATION_LOAD` reproduces the paper's own median/IQR (2.4224 / 0.8075–4.0373 vs 2.4 / 0.8–4.0) | **23** | **1.00** | none — a tooling fact | n/a | n/a | `OBSERVATION`, no credit. **A later sim must read `MUTATION_LOAD`.** A pre-declared field was wrong and a reproduction check, not the data, caught it |
| **L-MRNA-OSTEO-DELIVERY-NIL — UPDATE** | Two further bone-targeted osteosarcoma delivery papers (43262778 review; 43265059 rat post-tumorectomy hydrogel) are **out of compartment for a lung-dominant phenotype** and not round-cell | **23** | **0.90** (abstract-level) | review / `Preclinical-Animal` | direction: no (same pointer class) | n/a | `KILLED` as a source for this lane, **extended; no night credited** — same compartment argument as night 19 |
| **L-MRNA-EPI-CANNOT-SEE — NO-CHANGE NOTE** | Night-23 pharmacovigilance sweep (4 queries, 42 records, one refutation-worded) found **no new oncogenesis-incidence or progression signal**; floor unchanged (≳3× generous / 10–24× ceiling) | 23 | **0.80** that nothing new reached me | `Dietary-Observational` rung | direction/method same as night 21 → **no credit** | — | `OBSERVATION`; carried numbers **not re-fetched** |
| **`findings-ranking.md` — CLIN-10 feasibility row (proposed wording)** | "TMB constraint on the mutanome route is now **quantified at order-of-magnitude level** (0–4.5 mut/Mb, ≤ 1.0 in the only multi-patient subset; derived, n = 5) — **CLIN-10 stays `Theoretical`**; the supporting subset is method-unvalidated (T5) and primary-tissue-only." | 23 | see above | `Mechanistic` | — | — | Promotion of any of this to a protocol is user-gated |

## 14. Files written this session (all inside `simulation-output/mrna-vaccine-research/night23/`)

`oncogenic-risk.md` (this file) · `grounding-oncogenic-risk.tsv` · `oncogenic-risk-lookup-results.txt` (verbatim outputs + served-object sha256 fingerprints) · `oncogenic-risk-lookup-1…5-*.py` (scratch lookups, each with its ADR-0030 declaration in the header, **not a sim**; lookup 3 is the declared post-hoc field correction). **Whether any of this should be promoted to a sim — and its number — is the lead's decision; I have not created a `sims/` directory.** Lookup scripts read cBioPortal's live API; paths to the locally saved response (`/tmp/n23/api/…`) are not in the repo, so a re-run re-downloads and may differ (ADR-0027).

*Research simulation / hypothesis generation only — not medical advice, not a testing or treatment recommendation; no statement is made about any individual.*
