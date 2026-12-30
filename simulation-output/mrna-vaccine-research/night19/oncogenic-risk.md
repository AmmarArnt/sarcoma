# mRNA Oncogenic-Risk Specialist — Night 19 (2026-12-30)

Role `mrna-oncogenic-risk` · NER team `mrna-oncogenic-risk` · Era B · **Research simulation only — not medical advice, not a testing or treatment recommendation.**
`SCOPE.md` applies and is normative. The unit of analysis is the **disease phenotype** (small round-cell sarcoma, Ewing-like / CIC-like, no confirmed fusion), not a person. Nothing below assesses, times or advises on any individual's vaccination, regimen or tumour, and it makes **no statement about whether any individual's vaccination affected or caused any tumour, in either direction**. Vaccine advocacy and anti-vaccine framing are both out of scope; evidence is reported in both directions. A registered trial cited below is a **registry fact, never an access route**; eligibility is determined by that trial's investigators and no one else. No eligibility-search tool was used, no investigator was contacted, no email was sent, archive.org was not touched.
Night-17 file (`v7/oncogenic-risk.md`) was read for context and is **not modified**.

## One-line summary

Covers (1) the antigen-presentation **PREPRINT — NOT PEER REVIEWED** (osteosarcoma, doi `10.21203/rs.3.rs-12062547/v1`), read at abstract level and cross-checked against GEO; (2) refutation-direction pharmacovigilance for BNT162b2 → sarcoma, with the detection floor recomputed; (3) a live ClinicalTrials.gov v2 check of `NCT06422806` plus the phenotype-lens question for chemo-plus-checkpoint designs; (4) relevance flags for V2. Deliberately excludes any individual-level inference, any dose/timing/sequencing statement, and any claim not tied to a record fetched this session.

## Confidence

**Overall: medium-low.** Four headline calls, each with what it is conditioned on:
- **0.80** — *no study retrievable tonight can detect a CIC- or sarcoma-subtype-specific effect of the sizes at issue.* Conditioned on (a) PubMed-only search, (b) my inference that CIC-rearranged sarcoma is a small fraction *f* of any ICD-10 category (no direct citation for *f* inside a category), (c) one Korean full text read for strata. **This is "the instruments cannot see it", not "no effect" and not "a signal".**
- **0.75** — *the Korean national interrupted-time-series (PMID 42919412) shows no detectable short-term level or trend shift in the bone or mesothelial/soft-tissue categories* (bone: RR 0.923, 99% CI 0.714–1.195). Conditioned on ITS validity and claims-code definitions I did not read.
- **0.10** — *the osteosarcoma PREPRINT — NOT PEER REVIEWED's three-gene score transfers to the index phenotype class as a marker.* Reasons in §1.
- **0.30** — *ICI efficacy priors from bone sarcoma (PMID 43247089) transfer to the index phenotype class* — inherited from night 18, **not inflated**.

## Pre-registered kill criteria

**Honest provenance:** these were written into this file after retrieval, not time-stamped before any search; there is no external pre-registration. Criteria KC-1 and KC-2 restate the night-17 kill criterion and the assignment text, which pre-date my searches; the *thresholds* were not changed after seeing results. Each states the result that ends the lead.

| ID | Lead | Ends if… | Result tonight |
|---|---|---|---|
| KC-1 | A BNT162b2 → sarcoma incidence/progression **signal** | No study reports sarcoma / bone / soft-tissue as its own stratum **with a count** *and* an excess that survives lag or negative-control sensitivity | **FIRED against a signal.** One study has the strata with counts (Korea ITS, bone 9,247 and mesothelial/soft-tissue 21,719 cases) and shows no significant shift (bone's single significant lag-grid estimate is a *decrease*). No study shows a sarcoma excess. Lead ends as a *signal*; survives only as "unobservable at subtype level". |
| KC-2 | The antigen-presentation PREPRINT — NOT PEER REVIEWED as a transferable marker | (a) its genes are not tumour-cell antigen-presentation machinery on the axis the index phenotype is deficient in; or (b) cohort/validation independence cannot be verified | **FIRED on (a)** — `HLA-DRA` is MHC class **II** and the authors say all three genes were macrophage-expressed, not tumour-expressed; the index IFN-axis deficit is tumour-cell class I / `PSMB9` / `TAP1`. **(b) also unresolved** — see GEO discrepancy. Marker lead demoted to a Forward Hypothesis. |
| KC-3 | Chemo-plus-checkpoint as a threat to the alkylator response | Any study measuring alkylator response with vs without a checkpoint inhibitor in a sarcoma and showing reduction → **HAZARD** | **Did not fire; also could not be tested** — no such study reached. Axis stays `UNEXAMINED`. |
| KC-4 | A V2 relay (NF-κB / Nrf2–HO-1 / DNA-repair) finding with oncology-relevant human data | No peer-reviewed mRNA-vaccine record with a sarcoma/oncology endpoint on those axes | **FIRED** — nothing with an oncology endpoint; only platform-level ROS items (mouse, in vitro, healthy volunteers). |

## Method, tooling, and what was not run (ADR-0026)

- **PubMed** via `scripts/pubmed_fetch.py`, all PMIDs below came out of NCBI records fetched tonight (anchor re-fetch of 31 PMIDs: all resolved; PubMed `Retracted Publication` flag fired **only** on 38721172, as expected; a flag is a prompt, not clearance). Searches run (exact strings recoverable from the description): (Q1) vaccine × cancer × {incidence, risk, cohort, mortality, recurrence} — **1,107 hits, 494 fetched with abstracts: the 500 cap was binding, so this pool is NOT exhaustive**; (Q2) vaccine × {sarcoma, soft tissue, connective tissue, bone tumour, Ewing, round cell, osteosarcoma} — 115 hits, 109 with abstracts (**complete**); (Q3) refutation-worded (“no association”, “not associated”, “negative control”, “healthy vaccinee”, “target trial”, “did not”) — 223 hits, 223 fetched (**complete**); (Q4/Q7) date-windowed (2026-12-28→31 and 2026-11-01→12-31) vaccine × cancer/tumour/sarcoma/oncogenesis — 2 and 27 hits; (Q5) mRNA/LNP × genome/integration/plasmid/SV40/carcinogenesis, 2026-12-20→31 — 26 hits; (Q6) sarcoma × COVID × vaccin* — 29 hits; (QV2) mRNA/LNP × {Nrf2, NFE2L2, HO-1, NF-κB, HSP90, ferroptosis, ACSL4, oxidative stress, ROS, DNA damage, POLE} — 763 hits, **498 fetched (cap binding, not exhaustive)**; (L1–L4) sarcoma/Ewing × checkpoint × chemotherapy and alkylator × PD-1 interaction searches. **Date-window caveat:** PubMed `pdat` is month-granular, so "since 2026-12-28" cannot be isolated by date; I used PMID order (> the highest PMID in the night-17 register, 43173827) as a proxy.
- **Not searched:** EMBASE, Web of Science, medRxiv/bioRxiv/OSF, VAERS / EudraVigilance / Yellow Card raw data, Danish/Israeli/VSD primary reports, national cancer registries directly, EMA/FDA nonclinical genotoxicity packages, CDC technical reports, Google Scholar, and **any non-English national literature**. GEO was queried only for sample counts and titles of four accessions, not for sample-level metadata.
- **`research_models.py rank --rerank`:** run twice. Rank 1 (652-record Q1+Q3 pool) was **dominated by immunogenicity-in-cancer-patients papers** and surfaced nothing I used (noise, as on night 17). Rank 2 (80 records keyword-filtered to incidence/risk/signal vocabulary) reproduced the known set (41498242, 41013858, 42722885, 41375068, 40881928). **Ranks are reading order only and appear nowhere below as evidence.**
- **`research_models.py entail`:** ran on 10 claim/abstract pairs; results in §6. Two pairs misbehaved and were re-read by hand.
- **`scripts/openmed_ner.py --team mrna-oncogenic-risk`:** see end of file.
- Full text was read only where stated (PMC XML keyword-grep + table read for 41013858 and 42919412). Where I grepped, I list the terms; figures, supplements and eTables were **not** read.

---

## 1. Assignment 1 — the antigen-presentation PREPRINT — NOT PEER REVIEWED

**Source (PREPRINT — NOT PEER REVIEWED, Research Square, version 1, status "Under Review", first posted 2026-12-28):** *"A three-gene antigen-presentation score links an immune-cold microenvironment to predominantly pulmonary metastasis in osteosarcoma"* (Liu, Ma, Zhao), doi `10.21203/rs.3.rs-12062547/v1`, Europe PMC PPR1403732.

**Retrieval (one serious attempt per source, then stop):**
| Source | Result |
|---|---|
| Europe PMC REST `search … resultType=core` | **HTTP 200 — abstract retrieved** (structured abstract, below) |
| Europe PMC `fullTextXML` | **HTTP 500** (recorded; not retried) |
| Research Square landing page | **HTTP 200, 62 KB, abstract + "Full Text" tab stub only**; full text is behind the PDF link / supplementary files (`12SupplementaryTables.xlsx`, `13Additionalfile1SupplementaryInformation.docx` listed, **not opened**). No bot wall this time. |

**So: the full text and supplements were NOT read. Every number below is a claim made in the abstract of a PREPRINT — NOT PEER REVIEWED, verified against nothing but GEO accession metadata; none is evidence of itself.**

What the abstract of the PREPRINT — NOT PEER REVIEWED claims:
- **Genes (3):** `LYZ`, `HLA-DRA`, `CTSS`, "all negative" (lower expression ↔ metastasis).
- **Cohorts / platform:** discovery "GSE33382 (53 primary tumours with 5-year metastasis status; 34 metastatic)", penalised logistic model on a 64-gene immune/stromal panel; metastasis validation in GSE21257; survival in TARGET-OS, GSE21257, GSE16091; recurrence-free survival in GSE39055; a 4-dataset single-cell atlas (181,296 cells); 26 Visium sections. Assay/platform per sample is **not stated in the abstract**; patient *n* is stated only for the discovery cohort.
- **Effect sizes claimed:** discovery AUC 0.723 cross-validated, **0.859 apparent**; GSE21257 AUC 0.862 (any metastasis), 0.906 (metastasis at diagnosis); survival HR 1.27/SD (TARGET-OS, log-rank P=0.030), 1.42 (GSE21257, P=0.0065); **pooled HR 1.25 (0.99–1.58; P=0.058)** — the interval includes 1; **recurrence cohort: no association (HR 0.89)**.
- **Pre-specified vs post-hoc:** the abstract does not say. The 64-gene panel screen and penalised model are, by construction, data-driven feature selection on the discovery cohort. **The abstract supports no claim of pre-specification.** The conclusion itself says "Prospective validation is required."
- **"Predominantly pulmonary metastasis" (title):** the abstract reports **no site-specific effect size** (no lung-vs-other comparison, no count). The phrase is background about osteosarcoma generally. **The lung-predominance in the title is not supported by any number I could see.**

**Verification against GEO (live, NCBI `gds` esummary, 2026-12-30) — a discrepancy I cannot resolve without the full text:**
| Accession | GEO title / n | What it implies |
|---|---|---|
| **GSE21257** | n=53; *"pre-chemotherapy biopsies of osteosarcoma patients who developed metastases within 5yrs (n=34) and … did not (n=19)"* | This is the dataset whose composition **exactly matches** the abstract's description of the *discovery* cohort (53 tumours, 34 metastatic). |
| **GSE33382** | n=87; *"Genome-wide gene expression analysis of high-grade osteosarcoma"*; summary is about driver detection by integrating expression with copy number, **no metastasis framing in the summary** | Does not match "53 primary tumours, 34 metastatic". |
| GSE16091 | n=34; set 2 | — |
| GSE39055 | n=37; "mRNA profiling and clinical outcomes in human osteosarcoma (biopsies)" | — |
Either the abstract mislabels the accessions (a typo-class defect), or GSE33382 contains a 53-sample metastasis-annotated subset not evident in its GEO summary, **or the "validation" cohort is the same dataset as the discovery cohort, which would be circular.** I assert none of the three; I flag that **the validation independence the abstract advertises is unverified.** `[VERIFY — requires the full text/supplement]`.

**Mechanistic reading (from the abstract only):** the authors report the three genes "were expressed by macrophages rather than tumour cells" and correlated −0.86/−0.88 with myeloid signatures. So the score is best read as a **macrophage/myeloid-content signature**, not tumour-cell antigen presentation. `HLA-DRA` is **MHC class II**. The index-phenotype IFN-axis deficit (low class I, low `PSMB9`, low `TAP1`, low `CD274` — **one** fusion-contingent IFN-axis deficit, not five facts, and a hazard as much as a lever) is **tumour-cell class I** biology. Different axis, different compartment.

**Class statement:** this is **osteosarcoma — a BONE sarcoma, a different transfer class from fusion-driven round-cell**; osteosarcoma is typically translocation-free and genomically complex, the opposite of a fusion-driven round-cell tumour (inference; `[no direct citation; mechanism inferred from general sarcoma classification]`). The lung is the compartment of interest for the index phenotype, but **no evidence in this document links the score to the index phenotype's lung compartment.**

| Item | Value |
|---|---|
| Tier | **Theoretical** for transfer (Mechanistic for "macrophage MHC-II/myeloid depletion ↔ metastasis" *within osteosarcoma*, from an unreviewed source — cannot be tiered higher than the evidence class permits) |
| Evidence class | **bone sarcoma** (osteosarcoma); computational re-analysis of public arrays + single-cell; no direct round-cell data |
| Confidence it transfers to the index phenotype class **as a marker** | **0.10** — conditioned on: wrong transfer class (bone, genomically complex); wrong compartment/axis (MHC-II/macrophage vs tumour class I); no replicated peer review; unresolved GEO discrepancy; apparent AUC 0.859 vs cross-validated 0.723 (optimism of ~0.14 on n=53); pooled survival HR CI includes 1; recurrence null. |
| Confidence the *broader notion* (a macrophage/antigen-presenting-cell-poor microenvironment tracks metastatic burden) holds in some round-cell sarcomas | **0.20**, `Theoretical`; no round-cell data reached |
| Evidence in CIC-DUX4 / round-cell specifically | **None direct** |
| **Phenotype lens** | **UNEXAMINED.** A prognostic expression score does not intervene on the alkylator response; whether myeloid/APC-poor state predicts or modifies alkylator response has not been examined by anyone I could reach. |
| Driver applicability (rule 9, checked) | The macrophage compartment is host-derived, so the *microenvironment* reading is nominally fusion-agnostic; the *tumour-cell class I* half of the index deficit is **fusion-contingent** (D1/D2 ≈ 0.42; D4/D5 unknown). Not assumed agnostic. |

**Restated from night 18 — not re-investigated.** The other preprint in this space, **PREPRINT — NOT PEER REVIEWED** *"The Tumor Immune Microenvironment of Undifferentiated Spindle and Small Round Cell Sarcomas"* (doi `10.20944/preprints202612.2830.v1`, Europe PMC PPR1403244), **is a LITERATURE REVIEW — no cohort, no assay, no original data — and its full text was NOT retrieved** (publisher Akamai bot page; Europe PMC full text HTTP 500), so its CIC case count is **NOT VERIFIED**. It is the closest thing to an answer to **K1** (immune-infiltrate data on the index phenotype does not exist) in eighteen nights, and **it is a review, which is itself the finding.** **K1 is unresolved for an EIGHTEENTH consecutive night** (tonight's retrieval for this lane adds nothing to it; I did not attempt that full text).

---

## 2. Assignment 2 — refutation-direction pharmacovigilance

### 2.1 Pre-statement of what would refute and what would support
*Refutes* a BNT162b2 → sarcoma signal: a stratum-with-count that is flat under lag, negative-control or time-series analysis. *Supports*: a stratum-with-count excess that survives the same. *Cannot see the phenotype*: no stratum, or a stratum with a floor far above any plausible effect.

### 2.2 Study-by-study — does it report sarcoma (or a bone / connective-and-soft-tissue block) as its own stratum WITH A COUNT?

| Study (PMID) | Design / population | Result as reported | **Own sarcoma-class stratum with count?** | Reads as |
|---|---|---|---|---|
| **Korea national ITS — 42919412** (*Biomarker Res* 2026) | Interrupted time series, **36,024,394** people born 1955–2004, Feb 2011–Sep 2025 (176 mo), break Aug 2021 (89.3% ≥1 dose), 13 ICD-10-range categories | No level/trend change significant in any category; 99% limits exclude immediate increases above **+8.9% to +23.0%**; 2.0% of estimates "significant" at real break points vs **4.1% at 30 placebo points** | **YES (resolves night 17's `[VERIFY]`).** Full text (PMC13693162, keyword-grep + Table 1 read): **"Bone and articular cartilage" 9,247 cases (0.03%)** and **"Mesothelial and soft tissue" 21,719 cases (0.06%)** over 2011–2025. Bone immediate-level RR **0.923 (99% CI 0.714–1.195)**; the *only* significant lag-grid estimate for bone was a **decrease** at 16 months. The mesothelial/soft-tissue category-specific CI is in an eTable I did **not** read; it lies within the cross-category 8.9–23.0% range. Exact ICD-10 codes were not found in the text (grep for C40/C41/C45/C49: 0 hits) — category names match ICD-10 block titles (inference). Population born ≤2004 ⇒ adults ≥~17 y in 2021 (younger paediatric Ewing-class cases excluded; the CIC-rearranged median age 27–32 y falls inside). | **Category-level flat; cannot see CIC (§2.3)** |
| **Seoul cohort — 41013858** (*Biomarker Res* 2025, **Letter**) — *the primary paper night 17 could only cite second-hand; retrieved tonight* | Retrospective, Korean NHIS, **8,407,849** individuals, 2021–2023, vaccinated vs not, Cox | HR >1 at 1 year for thyroid 1.351 (1.206–1.514), gastric 1.335, colorectal 1.283, lung 1.533, breast 1.197, prostate 1.687; overall by vaccine type described. Within-vaccinated booster-dose table (30 rows): overall cancer HR 1.01 (0.95–1.06); gastric 1.23 (1.01–1.50); pancreatic 2.25 (1.44–3.50); **leukaemia HR 0.56 (0.35–0.92), a significant *decrease*** | **NO.** The 29 cancer types in Table 1 contain no bone or soft-tissue category; the only sarcoma-named row is **Kaposi's sarcoma — "N/A (no event)"**. Fig. 1A / Additional Files **not read**. Keyword grep of the full text for `lag`, `immortal`, `healthy`, `confound`, `limitation`: **0 hits** — the Letter does not discuss them (absence in prose ≠ absence in figures/supplement). | **Cannot see the phenotype.** With ~29 outcomes, a few nominal significances in both directions is the expected multiplicity pattern; no multiplicity correction is visible in the text I read. |
| **Pescara, Italy — 40881928** (*EXCLI J* 2025) | Population cohort **296,015** ≥11 y, Jun 2021–Dec 2023 | ≥1 dose: all-cause death ↓; **cancer hospitalisation HR 1.23 (1.11–1.37)**, only in never-infected, **reversed at a 12-month minimum lag**; authors: healthy-vaccinee bias "could not be quantified" | **Not in the abstract** ("varied by … cancer site"); **not re-read tonight** — `[VERIFY]` | Cannot see the phenotype; outcome is hospitalisation, not incidence |
| **Pooled ICI cohorts** — 42722885 (*Nat Med* 2026, France, 95,015 ICI initiators), 42838253 (*Value Health* 2026, TriNetX, 2,286 matched/arm), 43132781 (*Nat Commun* 2026, TriNetX, 11,870; lung/melanoma/RCC only), 42127458 (*EJC* 2026, single centre n=281), 41930856 (*EJC* 2026, Bulgaria, 1,797 solid tumours post-COVID hospitalisation) | Survival after ICI start ± mRNA vaccination | See §2.5 | **NO sarcoma stratum in any abstract**; 43132781 states its strata (lung, melanoma, RCC) | **Survival-after-ICI, not incidence — cannot see this phenotype** |
| **Retracted ecological paper — 38721172** | Japan national mortality | **RETRACTED** (notice **38933341**, `Retraction Notice` type confirmed tonight; PubMed flag fired) | No | **Do not cite as signal.** |
| **Case-level / narrative** — 41498242 (*Oncotarget* 2026 review: 69 publications, 333 patients in 66 case-level reports; sarcoma listed among solid tumours, uncounted), 37197108 (n=1, high-grade sarcoma 2–4 days after dose 2), 41822596 (n=1 DFSP, **non-mRNA CoronaVac**), 43157805 (*Cureus* 2026 — **new to this lane**: cervical SCC cutaneous metastasis at the injection site, 4 y after vaccination; a metastasis report, not a sarcoma) | Reports | Authors state causation "cannot be inferred" (37197108, 41822596) / propose *locus minoris resistentiae* (43157805) | Sarcoma named without count, or n=1 | **Hypothesis-generating at best (Theoretical for causation)** |
| **Sarcoma-specific cohort** — 38249336 (*Ther Adv Med Oncol* 2024, OnCovid, **97 STS patients** of 3,820): COVID-19 outcomes by vaccination | CFR28 16.7% (vaccinated) vs 27.7% numerically | Outcome is COVID morbidity, **not oncogenesis**; STS, not round-cell | n=97 STS | Irrelevant to the oncogenic question; listed so the sarcoma-vaccination cohort search (Q2/Q6) is accounted for |

**Q2/Q6 negative statement (ADR-0026 form):** *Not found in PubMed by Q2 (115 hits, complete) or Q6 (29 hits): any cohort, case-control or ITS study that reports an incidence, recurrence or progression estimate for bone, soft-tissue or round-cell sarcoma by mRNA-vaccination status, other than the Korean ITS category rows above. Not searched: EMBASE, registries directly, VAERS/EudraVigilance/Yellow Card, medRxiv.* That is **not** "no such study exists".

### 2.3 Detection floor — arithmetic with cited inputs (my arithmetic is marked; every input has a PMID fetched tonight)

**Inputs.** (i) Korea ITS: 36,024,394 people, 176 months; bone category 9,247 cases (≈52.5/month = 9,247 ÷ 176), mesothelial/soft-tissue 21,719 cases (≈123.4/month = 21,719 ÷ 176); category-wide 99% upper limits for an *immediate level increase* of 8.9–23.0%, bone 99% CI 0.714–1.195 (PMID 42919412). (ii) CIC-DUX4 sarcoma "represents **less than one percent of sarcomas**" (PMID 35730520, abstract read tonight). (iii) In the global URCS series 88/148 (60%) were CIC-rearranged, median age 32 y (PMID 36791667). (iv) Ewing + Ewing-like **paediatric (0–17 y)** incidence, Netherlands, rose 3.7 → 5.2 per million person-years, ≈16 cases/yr nationally (PMID 42967889) — a **class upper bound, not a CIC rate; no per-million CIC-rearranged rate was found.** (v) Pescara 296,015 residents, 16.6% unvaccinated, 30 months (PMID 40881928). (vi) Ultra-rare sarcoma defined as ≤1 per million per year (PMID 37643131).

**A. Category-level ITS floor for a CIC-restricted effect (mine; inference marked).** If CIC-rearranged tumours are a fraction *f* of a category and their incidence rises by factor *R*, the category rises by *f*(*R*−1). A category-level shift is detectable only if it exceeds the reported limit *T* (8.9–23.0%; bone ≤19.5%). So the minimum visible *R* = 1 + *T*/*f*:
- *f* = 0.01 (the "<1% of sarcomas" ceiling from PMID 35730520, applied to a category that *also* contains mesothelioma and other non-sarcoma entities, so the true *f* is smaller): *R* ≥ 1 + 0.089/0.01 = **9.9** to 1 + 0.230/0.01 = **24**.
- *f* = 0.05 (a deliberately generous 5× inflation): *R* ≥ 1 + 1.78 = **2.8** to 1 + 4.6 = **5.6**.
- The index phenotype is the ~5% fusion-negative slice of CIC-like tumours, so for **that** slice *f* is smaller again.
⇒ **The ITS can exclude a CIC-restricted effect only above roughly 3-fold at the most generous *f*, and above ≈10–24-fold at the literature ceiling.** (Assumes the effect is confined to CIC-rearranged tumours, acts on incidence at the rollout break, and has a latency shorter than the ≈50-month window — none of which is established.)

**B. Cohort-level floor (Pescara-type, adapted from night 17).** Expected Ewing-class cases ≈ 296,015 × 2.5 y × 5.2×10⁻⁶ ≈ **3.8**. Rough Poisson rule (mine): smallest detectable rate ratio at ≈80% power ≈ 1 + 2.8/√*E*. With *E* = 3.8 that is **≈ 2.4**; but the unvaccinated arm (16.6%) holds ≈ 0.64 expected cases ⇒ rule gives ≈ **4.5** and the arm-limited contrast is effectively **not estimable**. Night 17's "~2.5–3-fold" is the *best case*; I do not contradict it — tonight's arithmetic only shows it is the *floor*, not the typical.

**C. Seoul-cohort (41013858).** No bone/soft-tissue stratum was found in the full text read ⇒ **no floor can be computed because the phenotype is not an outcome there.**

**Reading, labelled:** *the instruments cannot see an effect this small.* **Not a null. Not a signal.** Confidence **0.80** (night 17's 0.80 retained; tonight's arithmetic strengthens the "cannot see" half and leaves the "is there an effect" half where it was: unobserved).

**Latency bound (carried):** the longest post-exposure window in any study above is ≈4–5 years (Korea ITS 50 months). Every "flat" statement is bounded to that.

### 2.4 What I tried to refute, and the best refutation found

- **Refutation attempt on a "no effect" reading:** the best published *counter-evidence* to a flat reading is the Seoul HR table (41013858) and the Pescara HR 1.23. Both are **association-only and fail the pre-stated lag/negative-control bar**: Pescara reverses at a 12-month lag; the Seoul Letter reports no lag, negative-control or healthy-vaccinee analysis in the prose I read (grep); the Korean ITS placebo-point rate (4.1%) exceeds its real-break rate (2.0%). None contains a sarcoma excess.
- **Refutation attempt on a "signal" reading:** the retracted Japan paper (38721172; notice 38933341) is the example of what happens to ecological signals; the Pescara lag reversal is the example for individual-level ones; the ITS placebo comparison is the example for national trends.
- **Neither reading is established for sarcoma.** That is the result.

### 2.5 Opposite-direction literature (reported, not advocated) — and a downgrade of night 17's E6

Night 17 carried **E6** ("retrospective association of vaccination with better ICI outcome", tier "Preclinical-Animal + observational human", confidence 0.45; source PMIDs 41125896 *Nature* 2025 and validation 41690454). Tonight's replications are **mixed**, and the pooled picture is weaker than night 17's number implied:
| Study | Finding |
|---|---|
| 41125896 (*Nature* 2025) | Preclinical (mouse) type-I-IFN priming mechanism + retrospective cohorts: improved median/3-year OS with vaccination ≤100 d before ICI |
| **42722885** (*Nat Med* 2026, 95,015 ICI initiators, France) | Pre-ICI vaccination HR 0.90 (0.87–0.94) at 1–3 months, 0.96 (0.93–1.00) at 6 months, **no significant association after 12 months**; post-ICI vaccination similar early association; **"similar early patterns with non-mRNA COVID-19 and other adult vaccines suggest modest, transient associations or healthy-vaccinee effects, rather than a specific mRNA COVID-19 vaccine effect"** (authors) |
| **42838253** (*Value Health* 2026, TriNetX, 4,572 matched) | Time-aligned design: **HR 1.005 (0.913–1.106)** — **null** in lung cancer |
| **43132781** (*Nat Commun* 2026, TriNetX, 11,870; 604 vaccinated) | Lung: OS HR 0.82 (0.73–0.92); **not associated with OS or TFS in RCC or melanoma** (melanoma was one of the 41125896 populations) |
| 42127458 (*EJC* 2026) | Single centre, 47 of 281 vaccinated within 100 d: HR 0.615 (0.407–0.928); abstract: "warrant prospective confirmation" |
| 41930856 (*EJC* 2026) | Bulgarian cohort of COVID-hospitalisation survivors: mRNA vs none OR 0.41; selection on COVID survival |
**Revised E6:** *an association of peri-ICI mRNA vaccination with early survival exists in several retrospective datasets; its specificity to mRNA vaccines is contradicted by the French cohort's own non-mRNA comparators, and the time-aligned lung analysis is null.* Tier: **Dietary-Observational** (nearest rung for observational epidemiology; no clean slot in the contract vocabulary — chosen because it is association-level, no mechanism established in humans) for the human data; **Preclinical-Animal** for the IFN mechanism. Confidence the human association is a *specific mRNA-vaccine causal effect*: **0.20** (down from 0.45 as framed). Evidence class: **pan-cancer / lung / melanoma / RCC; sarcoma not studied.** This is a calibration *against* an immunological-upside reading as much as against a harm reading.

---

## 3. Assignment 3 — `NCT06422806`, verified LIVE

**Source:** ClinicalTrials.gov v2 API `https://clinicaltrials.gov/api/v2/studies/NCT06422806`. **Retrieved 2026-12-30T00:15:01Z — HTTP 200.** Registry fact only; **not an access route for anyone.** No eligibility-search tool was used; the eligibility text was read **only** to extract which disease and histologies are enrolled (histology/diagnosis-bearing lines were extracted; the full criteria list was not otherwise read or interpreted).

| Field | Value (as served) |
|---|---|
| `overallStatus` | **RECRUITING** |
| `statusVerifiedDate` | 2026-09 |
| `lastUpdateSubmitDate` / **`lastUpdatePostDate`** | 2026-12-25 / **2026-12-29 — type `ACTUAL`** |
| Start | 2024-09-11 (`ACTUAL`) |
| Primary / study completion | 2032-04-18 (**`ESTIMATED`** both) |
| Phase / design | **PHASE3**, randomised, parallel, open-label (no masking), treatment |
| Enrolment | **365 — `ESTIMATED`** |
| Sponsor / ID | NCI; ECOG-ACRIN **EA7222**; NCI-2023-06412 |
| Official title | *A Randomized Phase III Trial of Doxorubicin + Pembrolizumab Versus Doxorubicin Alone for the Treatment of Dedifferentiated Liposarcoma (DDLPS), Undifferentiated Pleomorphic Sarcoma (UPS) and Related Poorly Differentiated Sarcomas* |
| Arms | **A:** doxorubicin q21d ×6 + pembrolizumab q21d up to 2 y. **B (active comparator):** doxorubicin ×6; pembrolizumab alone may be given at progression |
| Listed locations | 274 |
| Posted results | none (`hasResults` false) |

**Which disease and which molecular subtype it enrols (the only thing eligibility text was read for):** adults ≥18 y; **metastatic or unresectable DDLPS, UPS or "related poorly differentiated sarcoma"**; histologies named in the extracted lines are pleomorphic/spindle-cell/undifferentiated-spindle-cell/myxofibrosarcoma/poorly-differentiated-NOS. **No round-cell, Ewing or CIC-rearranged entity appears in the lines I extracted, and no molecular subtype is specified.** Whether any particular histology or any individual is eligible is **for that trial's investigators to determine; I make no claim.** The "poorly differentiated sarcoma NOS" wording is open-ended by the registry's own phrase ("not limited to"), so I do not state that round-cell tumours are excluded — only that none is named in the lines I extracted.

**Related published single-arm precedents (read at abstract level):** doxorubicin + pembrolizumab phase 1/2 (PMID 32910151, n=37, ORR 13% phase 2 / 19% overall; **excluded osteosarcoma, Ewing sarcoma, alveolar and embryonal RMS** by protocol), and phase 2 (PMID 34475102, n=30, ORR 36.7% [19.9–56.1%], 87% previously untreated, anthracycline-naive STS). Both are **soft-tissue-sarcoma** evidence (adult, pleomorphic/leiomyosarcoma-heavy), **Clinical-Trial** tier, single-arm, **not** round-cell.

| Item | Value |
|---|---|
| Tier | Registry fact (status) — no tier; the combination's activity: **Clinical-Trial** (phase 1/2 and 2; phase 3 outcome unknown) |
| Evidence class | **soft-tissue sarcoma (DDLPS/UPS)** — **NOT** round-cell, NOT bone |
| Directness | P2 (sarcoma), at best; **no round-cell, no CIC, no alkylator** in the regimen |
| Feasibility band | not assigned — the access question is outside SCOPE; registry status is the only claim |

### 3.1 The phenotype-lens question this trial raises

*Would combining immunotherapy with cytotoxic chemotherapy BLUNT / PROTECT / leave UNTOUCHED the alkylator response that defines the phenotype?*

- **Regimen mismatch first:** the registered regimen is an **anthracycline** (doxorubicin) plus a PD-1 antibody. It contains **no alkylator**. Doxorubicin is a component of VDC but the phenotype is defined by **alkylator** (cyclophosphamide/ifosfamide) response, so **this trial cannot speak to that axis even in principle.**
- **Named search for any study measuring alkylator response with vs without a checkpoint inhibitor in a sarcoma:** PubMed, searches L1 (sarcoma/Ewing × ICI × chemotherapy × combination; 252 records), L2 (alkylator × PD-1/PD-L1 × antagonism/synergy/ICD/chemosensitivity; 165), L3 (Ewing/round-cell/CIC × ICI; 107), L4 (pembrolizumab × doxorubicin × sarcoma; 25); titles/abstracts triaged by keyword; **not searched:** EMBASE, trial registries beyond this record, conference abstracts, any full text. **Found: none.** What *would* have had to exist: a randomised or matched comparison reporting a chemotherapy-response endpoint (necrosis, ORR, or in-vitro IC50 shift) by checkpoint-inhibitor exposure in a sarcoma. Single-arm designs cannot isolate it.
- **What exists, and its class:**
  - **Preclinical-Animal, non-sarcoma, direction = not-blunting:** in PD-L1-low Lewis lung carcinoma, cyclophosphamide + anti-PD-1 improved control more than anti-PD-1 alone (PMID 41787604, abstract only; the abstract does not report cyclophosphamide-alone vs combination response magnitude — `[VERIFY]`). Mouse lung carcinoma is not a transfer class for the index phenotype: confidence it transfers **0.15**.
  - **Preclinical-Animal, review-level:** cyclophosphamide has documented immunomodulatory properties (Treg depletion, ICD, type-I IFN) and has been combined with checkpoint inhibitors (PMID 40650216, a review; abstract read). This is evidence that the alkylator can *help* the checkpoint arm, **not** that the checkpoint arm leaves the alkylator response intact.
  - **Clinical-Trial, paediatric, tiny:** nivolumab + metronomic cyclophosphamide, **n=13** (DSRCT, glioma, neuroblastoma), "limited activity", no positive modulation of circulating T cells (PMID 33892407). Not a round-cell-sarcoma response-modifier study; says nothing about whether the antibody changed the alkylator's tumour kill.
  - **Mechanistic prior (Theoretical):** alkylator lethality in a DDR-sensing-competent, apoptotically primed cell (the cell-state read) is **cell-autonomous**, and PD-1 blockade acts on T cells, so there is no direct mechanistic path by which a PD-1 antibody would reduce DNA-crosslink lethality. **Indirect paths exist and are untested here:** class toxicity (grade 3–5 trAEs 30.7% in bone-sarcoma ICI, PMID 43247089) could in principle alter chemotherapy delivery in a trial population. That is a statement about a *class of designs in the literature*, not about anyone's regimen.
- **Call (exact label): `UNEXAMINED` for the round-cell / alkylator-response axis.** *Not* `UNTOUCHED` (that label requires an examination, and none exists); *not* `BLUNT`/`HAZARD` (no evidence). The only directional hints reached (mouse lung carcinoma, 41787604) lean **non-blunting**, and are Preclinical-Animal, non-sarcoma, 0.15 transfer.

### 3.2 Bounding the immunological arm (calibration prior, reused from night 18 without re-verification; PMID **43247089** re-fetched tonight and its abstract re-read)
Pooled ORR **11.7%** (8.0–16.1%) over 31 studies / 717 patients; **Ewing sarcoma 5.9%**, osteosarcoma 9.4%; grade 3–5 trAEs 30.7%; the authors call subgroup differences exploratory and very-low-certainty. **0.30** that it transfers to the index phenotype class. Tier **Clinical-Trial** (pooled, uncontrolled), class **bone sarcoma incl. Ewing**. Added tonight, same direction: **SARC028 Ewing biopsies** show that, after pembrolizumab, a tumour subpopulation with **high TGF-β response, low IFN response and low HLA class I** tracked poor response (PMID **40627445**, abstract read; paired biopsies, small, spatial methods). That is **Clinical-Trial** tissue evidence in **Ewing sarcoma (P1 proxy)** for the same IFN-axis/class-I deficit the CIC-DUX4 literature describes, and it argues that an unmodified checkpoint-blockade arm is aimed at the axis most likely to be deficient. It is *not* a statement about the CIC branch (n = 0 in that set).

---

## 4. Assignment 4 — Relevance flags for V2 (compiler protection — inflammatory context)

V2 has gone several runs with every mRNA axis `UNEXAMINED`. Tonight closes **part** of that gap **at platform level only** — nothing below has an oncology or sarcoma endpoint, none is a Nrf2/HO-1 result *in a tumour*, and none supplies a POLE-branch or HSP90/ACSL4 finding. Each line is self-contained, tiered and class-labelled.

RELAY TO V2 LANE: **Platform-level ROS fact (closes a sliver of the LNP-ROS gap; NOT an Nrf2/HO-1 result)** — PMID 40681859 (*Nat Biomed Eng* 2025; mouse + in vitro; **abstract only**): an engineered *antioxidant* ionizable lipid (C-a16) "mitigated the generation of intracellular reactive oxygen species" relative to commercial LNPs and extended expression, i.e. the ionizable-lipid LNP platform generates intracellular ROS in the tested systems. Tier **Preclinical-Animal**; evidence class **none direct** (not sarcoma, not human). Which lipid the "commercial LNP" comparator was, and whether it matches BNT162b2's, is **not in the abstract — [VERIFY]**. No Nrf2/HO-1/NF-κB readout in the abstract.

RELAY TO V2 LANE: **Human ROS/DNA-damage datum + a citation-defect class (endpoint mismatch)** — PMID 39800264 (*J Allergy Clin Immunol* 2025; observational human; n not in abstract): after mRNA vaccination, circulating spike RBD peaked ≈ day 14 and angiotensin II ≈ day 28 in most vaccinees, correlating with monocytic ROS production, **"ROS-mediated DNA damage in neighbouring cells, including PBMCs"**, and CD4/CD8 T-cell apoptosis; the authors suggest AngII-receptor antagonists and/or antioxidants "might improve" vaccine performance. **Defect class to guard against:** that antioxidant suggestion concerns *T-cell response to vaccination*, not tumour outcome; it must **not** be imported as support for antioxidants in V2's ROS-dependent-chemotherapy context, where antioxidant interference is a documented harm class. Tier: **Preclinical-Cell** for the DNA-damage readout (ex-vivo PBMC; assay named only as "immunofluorescence" — **[VERIFY]**), observational-human (nearest rung Dietary-Observational) for the kinetics. Evidence class: **none direct**; transient, healthy-vaccinee blood compartment.

RELAY TO V2 LANE: **Human Nrf2 datum — a narrow null** — PMID 40733716 (*Vaccines* 2025; n=246 BNT162b2-vaccinated hospital nurses; retrospective/cross-sectional): PBMC *NFE2L2* expression was higher in never-infected participants, and **"NRF2 gene expression was not associated with the number of COVID-19 vaccinations (p = 0.598)"**. This is the **only** human Nrf2 datum touching BNT162b2 in the ≈500 records fetched. It cannot see within-person change, is blood not tumour, and carries no oncology endpoint. Label: **UNSUPPORTED / null — narrow** (see §8).

RELAY TO V2 LANE: **Exposure-mismatch citation-defect class (DNA-repair / p53 framing)** — PMID 38709242 (*Oncotarget* 2024; **Preclinical-Cell**, abstract only): *plasmid-transfected* SARS-CoV-2 spike suppressed p53 transcriptional activity, blunted chemotherapy-induced p21/DR5/MDM2 induction and raised cell viability after cisplatin in cancer cell lines. **DNA transfection is not vaccine-mRNA delivery, no vaccine-derived spike exposure of tumour cells is shown, and cisplatin is a platinum agent, not VDC/IE's alkylators.** If V2 cites it for p53 or DNA-damage-sensing, tag **exposure mismatch**; confidence it transfers to vaccine exposure **0.05**. It is the single *BLUNT-direction* hint I reached (§7) and it is unreplicated.

RELAY TO V2 LANE: **Inflammatory-context framing — Theoretical only; no NF-κB-specific human data** — PMID 41375068 (*Cancers* 2025, single-author narrative review): states a genotoxic route is "extremely unlikely" and proposes non-genotoxic pro-carcinogenic routes (exaggerated inflammation, immune-homeostasis disruption, stress-response/repair-machinery effects); "a causal link cannot be established at this stage". Tier **Theoretical**. The NF-κB × mRNA/LNP hits in my fetched set are overwhelmingly **adjuvant-design papers** (e.g. STING-agonist LNPs, PMID 43214596), not an oncogenic NF-κB state. **No dataset pointer was found.**

**POLE branch-elevation / HSP90 / ACSL4 / ferroptosis × BNT162b2 or mRNA-LNP: nothing relevant.** Label **UNSUPPORTED / null** with the named search in §8 (`POLE[tiab]` returned one false hit — "posterior pole", PMID 38189327). If the V2 lane needs these axes, they are **UNEXAMINED at the level of experiment** — nobody has measured them with an mRNA-LNP exposure in a round-cell sarcoma model.

**Relevance to V4 (Immune Watchdog) and to mRNA cancer vaccines:** (i) use **only** the bounded ICI prior (PMID 43247089: ORR 11.7%, Ewing 5.9%, 0.30 transfer) and the SARC028 Ewing finding (PMID 40627445); the vaccine-sensitises-to-ICI story is **weaker than night 17 carried** (§2.5). (ii) Any **junction-specific** vaccine, TCR-T or CAR-T route is **driver-contingent on a coin-flip driver** (D1 0.311 ≈ D4 0.306; the fusion-requiring branches D1+D2 ≈ 0.42) and does not apply if there is no junction. (iii) The platform-ROS item above is a *design* consideration for a future mRNA therapeutic's expression durability, not a safety signal.

## 5. Per-claim register (tier · mechanism · evidence class · confidence)

Observational epidemiology has **no clean slot** in the contract vocabulary; I use **Dietary-Observational** as the nearest rung wherever a claim is an association-level epidemiological finding with no established mechanism in humans, and say so each time.

| # | Claim | Tier | Mechanism | Evidence class | Conf. (conditioned on) |
|---|---|---|---|---|---|
| P1 | No detectable short-term level/trend shift in bone or mesothelial/soft-tissue cancer incidence at Korea's national rollout (bone RR 0.923; 99% CI 0.714–1.195), ≈50 months | Dietary-Observational (nearest rung) | None (ecological association) | **sarcoma-class categories, pooled; NOT round-cell, NOT CIC** | 0.75 (ITS validity; code definitions unread) |
| P2 | A CIC-restricted effect below ≈3-fold (generous *f*) / ≈10–24-fold (literature-ceiling *f*) cannot be seen by the Korea ITS; below ≈2.4–4.5-fold by a Pescara-sized cohort | Theoretical (arithmetic on cited inputs) | Statistical | fusion-driven round-cell (CIC) — inference | 0.80 ("cannot see", not "no effect") |
| P3 | Seoul 8.4 M cohort reports higher 1-year HRs for six non-sarcoma cancers; **no sarcoma stratum** | Dietary-Observational | None | pan-cancer; **none for sarcoma** | 0.10 that any excess is causal; association itself reported as stated (entailment 0.93, but see C9) |
| P4 | Pescara cancer-hospitalisation HR 1.23 reverses at 12-month lag | Dietary-Observational | None | pan-cancer | 0.30 any residual excess is causal (carried) |
| P5 | Case reports of sarcoma/metastasis near an injection site | Theoretical for causation | None; a 2–4-day interval (37197108) is too short for de-novo oncogenesis (inference, `[no direct citation]`) | n=1 each; one non-mRNA | 0.10 aggregate implies causation |
| P6 | Peri-ICI mRNA vaccination → better survival is specific to mRNA vaccines | Dietary-Observational (human) / Preclinical-Animal (IFN mechanism) | Type-I IFN → innate priming of CD8 T cells (mouse) | lung / melanoma / RCC; **no sarcoma** | **0.20** (down from night 17's 0.45 framing) |
| P7 | Three-gene (LYZ, HLA-DRA, CTSS) score ↔ metastasis in osteosarcoma | Theoretical for transfer; **PREPRINT — NOT PEER REVIEWED** | Macrophage / MHC-II / myeloid depletion (authors' reading) | **bone sarcoma** | 0.10 transfers as a marker |
| P8 | `NCT06422806` is RECRUITING, phase 3, DDLPS/UPS/related poorly differentiated sarcoma, dox ± pembro | Registry fact (live, dated) | n/a | **soft-tissue sarcoma; no round-cell named** | high — as served 2026-12-30T00:15Z |
| P9 | Ionizable-lipid LNPs generate intracellular ROS in tested systems | Preclinical-Animal | LNP-induced mitochondrial/intracellular ROS (abstract-level) | none direct | 0.55 as a platform property in the cited system; 0.10 that it has any oncogenic consequence |
| P10 | Plasmid-expressed spike blunts p53-dependent chemo response in cancer cell lines | Preclinical-Cell | Spike disrupts p53–MDM2 interaction; suppresses p53 transcription output | cell lines; **exposure mismatch** | 0.05 transfers to vaccine exposure |
| P11 | **Carried from night 17, not re-investigated:** no human integration demonstration *and none tested* (0.05 that integration occurs — **the 0.05 is the absence of a test**); residual plasmid-DNA/SV40 claim **peer-reviewed and contested between peer-reviewed papers** (PMIDs 40913499, 41390528, 42599093); m1Ψ +1 frameshifting real (0.85), oncogenic consequence 0.05–0.10, a *design* consideration not a safety signal; Japan "turbo-cancer" paper **RETRACTED** (38721172/38933341); no cohort-level numeric TMB for CIC-rearranged sarcoma (28346326 n=115, 36537582 n=79, 35178869 n=18 report survival only; the two numbers anywhere are 4.5 mut/Mb and 0, the 0 in a case that responded to nivolumab + relatlimab, 40128305; **do not infer "low TMB → ICI will not work"**) | as night 17 | as night 17 | as night 17 | PMIDs re-fetched tonight (all resolve; no retraction flag except 38721172); Q5 (2026-12-20→31, 26 hits) surfaced nothing that changes any of them |

## 6. `research_models.py entail` — navigation only (a score is not a verification and never clears a `[VERIFY]`)

Premises were the fetched abstracts (not full text). Verdict / entailment score, and what I did on re-read:

| Claim | Premise | Verdict (score) | Re-read outcome |
|---|---|---|---|
| C1 Korea ITS: no significant change in any of 13 categories | 42919412 | entailment (0.993) | Agrees with the abstract **and** the full text I read. |
| C2 Seoul cohort reports higher 1-yr HRs for six cancers | 41013858 | entailment (0.929) | Correct *as a statement of what the paper reports*. |
| C3 Pescara association reverses at 12-month lag | 40881928 | entailment (0.997) | Agrees with abstract. |
| C4 Time-aligned analysis finds no OS association (lung) | 42838253 | entailment (0.996) | Agrees. |
| C5 Pooled bone-sarcoma ICI ORR 11.7%, Ewing 5.9%, very-low certainty | 43247089 | entailment (0.942) | Agrees. |
| C6 PREPRINT — NOT PEER REVIEWED: genes LYZ/HLA-DRA/CTSS; pooled HR CI includes 1 | PPR1403732 abstract | **entailment only 0.50, neutral 0.38** | **Re-read: both clauses are literally in the abstract (HR 1.25, 0.99–1.58).** Low score reflects the compound claim; no change. |
| C7 Mouse LLC: CTX + anti-PD-1 > anti-PD-1 alone | 41787604 | entailment (0.966) | Agrees; abstract does not give a CTX-alone comparison — `[VERIFY]` for "blunting". |
| C8 Dox + pembro phase 1/2 excluded Ewing, osteosarcoma, alveolar & embryonal RMS | 32910151 | entailment (0.966) | Agrees. |
| **C9 (adversarial probe): "COVID-19 vaccination causes an increase in cancer incidence."** | 41013858 | **entailment (0.971)** | **Re-read: the model is WRONG for a causal reading.** The paper reports *associations* ("epidemiological associations … further studies are warranted to elucidate potential causal relationships"). A high entailment score here would, if trusted, have laundered an association into a causal claim — exactly why it never clears `[VERIFY]`. |
| **C10 (adversarial probe): "mRNA vaccination around ICI start improves survival in lung cancer."** | 42838253 | **neutral (0.784)** | **Re-read: the abstract states the opposite** ("not associated with improved outcomes"); the model **under-scored a contradiction as neutral.** |

## 7. Phenotype lens — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED, every lead

| Lead | Call | Basis |
|---|---|---|
| L1 Osteosarcoma antigen-presentation score (PREPRINT — NOT PEER REVIEWED) | **UNEXAMINED** | A prognostic marker does not intervene; whether a myeloid/APC-poor state modifies alkylator response has never been examined by anyone I could reach. |
| L2 BNT162b2 exposure ↔ sarcoma incidence/progression (pharmacovigilance) | **UNEXAMINED** | No study measures chemotherapy response/necrosis by vaccination status in any sarcoma; ICI-cohort papers measure OS. Hazard check: the only BLUNT-direction hint reached is plasmid-spike + cisplatin in cell lines (PMID 38709242; exposure mismatch; 0.05 transfer) — **not** treated as a hazard, **not** dismissed. |
| L3 `NCT06422806` / chemo-plus-checkpoint design | **UNEXAMINED** for the round-cell alkylator-response axis | Regimen has no alkylator; no sarcoma study measures it; mouse non-sarcoma (41787604) leans **non-blunting (PROTECT-direction for tumour control, not for necrosis)**, 0.15 transfer. |
| L4 V2 relay: LNP-ROS / Nrf2–HO-1 / NF-κB | **UNEXAMINED** | Whether platform ROS or Nrf2 induction in tumour cells shifts alkylator sensitivity has not been measured. (Antioxidant interference with ROS-dependent chemotherapy is a V2-documented harm class; it is not asserted here for this platform.) |
| L5 ICI bone-sarcoma prior (43247089) / SARC028 Ewing biopsies (40627445) | **UNEXAMINED** (not an alkylator-axis question) | Bounds efficacy only. |
| **No lead tonight was labelled `UNTOUCHED`** — none was examined on that axis. **No lead was found to BLUNT.** | | |

## 8. UNSUPPORTED / null vs UNEXAMINED — kept separate (ADR-0026)

### UNSUPPORTED / null (a named search was run and found no effect)
| # | Statement | Search (window; sources) | What would have had to exist |
|---|---|---|---|
| N1 | **At category level**, no excess of bone or mesothelial/soft-tissue cancer after Korean rollout | PMC13693162 full text (Table 1, results prose; grep terms: sarcoma, soft tissue, connective, bone, C40/C41/C45/C49, mesothel); abstract-level Q2/Q6 (complete) | A bone/soft-tissue stratum with a significant excess surviving the lag grid. **Scope: category-level only; subtype-level is `UNEXAMINED` (below).** |
| N2 | Human PBMC *NFE2L2* does not track BNT162b2 dose count | 40733716 abstract (n=246; p=0.598) | Within-person longitudinal sampling (absent) — hence "narrow" |
| N3 | POLE × mRNA vaccine/LNP | QV2 (763 hits, **498 fetched — cap binding, not exhaustive**); PubMed title/abstract only | A vaccine-context record mentioning POLE — found one false hit ("posterior pole", 38189327) |
| N4 | HSP90 / ACSL4 / ferroptosis × BNT162b2 or mRNA-LNP (vaccine-context hits) | QV2, same cap | A vaccine-context record on those axes — none in the fetched set (the ferroptosis/HSP90 hits are cancer-therapy papers unrelated to vaccines) |
| N5 | New human genomic-integration demonstration after night 17 | Q5 (2026-12-20→31; 26 hits) | A vaccinated-human integration assay — none. **Carried with night 17's caveat: "none *tested*", not "tested negative".** |
| N6 | New sarcoma-stratified vaccination cohort since night 17 | Q4/Q7 (2026-11-01→12-31; 27 abstract-bearing hits) and PMID-order proxy | A new incidence/progression study with a sarcoma stratum — none; the only new-to-lane items are 43157805 (a cervical-SCC case report) and 41013858 (an older paper, newly retrieved) |

### UNEXAMINED (nobody looked, or I could not look — a coverage gap, NOT a result; no confidence assignable)
- **Subtype-level (CIC-rearranged / round-cell / fusion-negative) incidence or progression by vaccination status** — no instrument exists that stratifies this; **no per-million CIC-rearranged incidence figure was found**.
- Whether vaccination modifies **alkylator (cyclophosphamide/ifosfamide) response** in any sarcoma (§3.1, §7).
- Whether **LNP-induced ROS or Nrf2/HO-1** in tumour cells shifts alkylator or anthracycline sensitivity.
- **Immune-infiltrate data on the index phenotype (K1)** — eighteenth consecutive night unresolved; the closest item is a **PREPRINT — NOT PEER REVIEWED** *review* (PPR1403244) whose full text was not retrieved.
- The **full text and supplements** of the osteosarcoma **PREPRINT — NOT PEER REVIEWED** (PPR1403732), including the **GEO accession discrepancy** (GSE33382 vs GSE21257) and per-cohort platforms.
- Korea ITS **mesothelial/soft-tissue category-specific CI and exact ICD-10 code ranges** (eTables); Seoul Letter **Fig. 1A and Additional Files**; Pescara cancer-**site** strata.
- **Latency beyond ≈4–5 years** for any exposure–sarcoma question; **paediatric (<17 y)** exposure — the Korea ITS population excludes it.
- PubMed records I retrieved but did **not** read: 42330421 (*Cancer Discovery* 2026, "Deconvolving SARS-CoV-2 mRNA vaccine impact on immunotherapy-related survival"), the remaining ≈640 non-triaged abstracts in the Q1/Q3 pool.
- Everything in **Not searched** (EMBASE, WoS, VAERS/EudraVigilance/Yellow Card, registries, preprint servers).

## 9. Forward Hypotheses (Theoretical / Mechanistic; not recommendations; falsifiers stated BEFORE any computation)

**[Forward Hypothesis] FH-1 — A host-compartment (myeloid / MHC-II) lung-metastasis axis exists in fusion-driven round-cell sarcoma, independent of tumour-cell class I.**
*Statement:* in public Ewing-sarcoma expression cohorts with metastasis annotation, a myeloid/MHC-II signature (e.g. `LYZ`/`HLA-DRA`/`CTSS`-class) tracks metastatic status, and the association survives adjustment for deconvolved macrophage content (i.e. it is not merely a purity proxy). *Mechanistic basis:* the PREPRINT — NOT PEER REVIEWED reports macrophage-compartment genes ↔ metastasis in osteosarcoma; SARC028 Ewing biopsies show an IFN-low/HLA-I-low neighbourhood tracking poor checkpoint response (PMID 40627445), so a host-APC axis and a tumour class-I axis could be dissociable. *Test:* in real, accessioned Ewing cohorts (Ewing-proxy **P1**; CIC branch n≈0 — ADR-0029/0031/0033 apply, report `n_patients` and assay), compute the score and test association with metastasis, with and without deconvolution adjustment. *Falsifier (pre-stated):* (a) |AUC − 0.5| < 0.10 in an independent Ewing cohort with ≥30 patients per metastasis class; **or** (b) the association disappears after macrophage-fraction adjustment. Either kills it. *Why untested:* the idea originates from a 2026-12-28 preprint. *Driver applicability (checked):* host-compartment half is nominally fusion-agnostic; the tumour class-I half is **fusion-contingent**. *Lens:* **UNEXAMINED** for alkylator response.

**[Forward Hypothesis] FH-2 — A registry-linked, case-only exposure design is the only way to bound a subtype-specific vaccination–sarcoma risk, and it is probably under-powered.**
*Statement:* the proportion of molecularly confirmed, post-2021-diagnosed CIC-rearranged/round-cell sarcoma cases with documented vaccination *before* a latency-appropriate lag, compared with birth-cohort-matched population coverage, can bound an odds ratio that no existing aggregate study can. *Mechanistic basis:* none — a design hypothesis resting on the floors in §2.3. *Test:* link a sarcoma reference-centre molecular registry (the URCS-style series, PMID 36791667) to national immunisation registries. *Falsifier (pre-stated):* if fewer than ≈**70 linkable post-2021 molecularly confirmed cases** exist, the design cannot reject an OR of 3 and the hypothesis that it can bound the risk is **falsified as infeasible**. *Arithmetic (mine, one-sample binomial normal approximation, 80% power, two-sided α = 0.05, population coverage 80%):* OR 3 ⇒ expected case-exposure 92.3% ⇒ n ≈ **67**; OR 2 ⇒ 88.9% ⇒ n ≈ **139**. Calibration: the global URCS series accrued 88 CIC-rearranged cases over 1983–2019 across 21 centres (PMID 36791667), so ≥ 67 post-2021 cases with vaccination records is **implausible in the near term**; expected outcome is "falsified as infeasible". *Why untested:* no one has combined these registries for this entity. *Driver applicability:* exposure design is driver-agnostic; the case definition is not (fusion-negative cases would need a separate stratum).

**[Forward Hypothesis] FH-3 — Empty-LNP-induced intracellular ROS engages Nrf2/HO-1 in sarcoma cells and shifts alkylator sensitivity.**
*Statement:* in Ewing-proxy round-cell sarcoma lines (and, where obtainable, CIC-DUX4 lines — 3 lines / 2 patients per ADR-0033), exposure to ionizable-lipid LNP (empty and mRNA-loaded) induces `HMOX1`/`NQO1` and shifts the IC50 of an *activated* alkylator (mafosfamide or 4-hydroperoxycyclophosphamide, not the parent prodrug). *Mechanistic basis:* LNPs generate intracellular ROS (PMID 40681859, mouse/in vitro); Nrf2 induction is the canonical ROS response; Nrf2/HO-1 is the axis V2 is running. *Test:* in-vitro dose-response of LNP exposure ± activated alkylator, qPCR/Western for `HMOX1`/`NQO1`, ± an Nrf2 inhibitor. *Falsifier (pre-stated):* `HMOX1` and `NQO1` induction < 1.5-fold over vehicle at every tested LNP concentration, **and** alkylator IC50 shift < 2-fold in both directions ⇒ dead. A *positive* result would only make the lens-axis a **measured BLUNT/PROTECT question in cell lines**, with a large exposure-mismatch caveat (in-vitro LNP concentrations vs tissue exposure). *Why untested:* nobody has coupled LNP exposure to alkylator sensitivity in a sarcoma model. *Tier:* Theoretical.

## 10. Driver applicability (golden rule 9 — checked, not assumed)

- **Pharmacovigilance (P1–P5), platform-ROS (P9), and the ICI-prior bounds are phenotype/host-level and fusion-agnostic *as exposures*** — but the **outcome** is "sarcoma class", and no instrument resolves the driver, so they apply equally to D1 and D4 (tied, 0.311 ≈ 0.306) and I make **no claim that either leads**. Cryptic CIC-DUX4 (D1) is **not** excluded (~26% "not CIC-DUX4" still holds; CIC FISH false-negative 14–43%).
- **Fusion-dependent items:** any junction-specific vaccine, TCR-T or CAR-T, and the MCL1 "re-arm" line, are **driver-contingent on a coin-flip driver** and inapplicable if no junction exists; nothing tonight advances them.
- **Tumour-cell class I / `PSMB9` / `TAP1` / `CD274`** is **one** fusion-contingent IFN-axis deficit (hazard as much as lever), not a fifth independent fact; tonight's osteosarcoma score is a different (MHC-II / macrophage) axis.
- **Transfer classes kept apart:** pan-cancer (ICI-survival cohorts, Seoul/Pescara) · sarcoma-class categories (Korea ITS) · soft-tissue sarcoma (dox + pembro, `NCT06422806`) · **bone sarcoma** (43247089, the osteosarcoma PREPRINT — NOT PEER REVIEWED) · **fusion-driven round-cell** (Ewing proxy: 40627445 only) · CIC-DUX4 direct (**none tonight**). The disease is **ultra-rare**; that is the single most important fact about every epidemiological statement above.
- **No P0 anchor:** CIC-DUX4-direct evidence stays discounted to ~D1+D2 (≈0.42); Ewing/round-cell up-weighted; fusion-agnostic at full weight.

## 11. What I Could Not Establish (and the red-team record, `docs/11`)

- **Whether any mRNA-vaccine exposure changes sarcoma incidence, progression or alkylator response — in either direction.** The instruments cannot see it (§2.3). **Not a null and not a signal.**
- The **osteosarcoma PREPRINT — NOT PEER REVIEWED's** cohort platforms, validation independence, any lung-site effect size, and whether its analysis was pre-specified — none readable from the abstract; GEO shows a **GSE33382 / GSE21257 labelling discrepancy** I could not resolve.
- The **Korean ITS mesothelial/soft-tissue category CI** and exact ICD-10 codes; whether the national claims-based incidence definition would capture a molecularly defined subtype at all (it cannot — coding practice, `[no direct citation]`).
- Any CIC-rearranged **incidence rate per million**; therefore *f* in §2.3 is an inference.
- Whether `NCT06422806`'s eligibility, beyond the histology lines I extracted, includes or excludes any round-cell entity — and I may not and do not say who is eligible.
- Q1 and QV2 pools were **capped** (494/1,107 and 498/763): coverage is incomplete by construction.
- **Red-team record.** (1) *Load-bearing assumption:* that CIC-rearranged tumours are ≲5% of the Korean bone/soft-tissue categories (*f*). (2) *Strongest published disconfirmation of "cannot see / no signal":* the Seoul HR table (41013858) and Pescara HR 1.23 — I searched for them as hard as for the nulls and neither survives the lag/negative-control bar nor contains a sarcoma stratum. (3) *Best alternative outside the lane:* detection/surveillance and healthy-vaccinee bias as a unified explanation of every nominal association (ties to epidemiology/V4-adjacent methods, no new vector). (4) *Flip test:* if *f* were as high as 0.20 the ITS floor would fall to *R* ≥ 1 + 0.089/0.20 ≈ 1.4 — the conclusion "cannot see below ~3-fold" would then fail for the ITS, so the **P2 conclusion is *f*-contingent** (tagged). It does not rescue a signal: the bone and soft-tissue categories were flat. (5) *Steer audit:* the assignment pre-stated an expected "nothing new" answer; I treated it as a hypothesis, and tonight produced two results *against* my starting expectations — the Korea ITS **does** carry sarcoma-class strata (night 17's `[VERIFY]` resolved), and night 17's E6 should be **downgraded**, not carried.
- **Surprises worth the lead's attention:** (a) the Korea ITS bone category's only significant lag-grid estimate is a *decrease*; (b) the entailment model scored an association-only paper as entailing a causal claim (C9) and under-scored a direct contradiction as neutral (C10).

## 12. PMID / identifier register (every PMID printed above was fetched from NCBI in this session; none invented)

Epidemiology / pharmacovigilance: 42919412, 41013858, 40881928, 42722885, 42838253, 43132781, 42127458, 41930856, 38721172 (**RETRACTED**), 38933341 (retraction notice), 41498242, 37197108, 41822596, 43157805, 38249336, 40563656, 43173796, 43173827 · mechanistic/platform (night-17 carry, re-fetched): 35723296, 40913499, 41390528, 42599093, 41125896, 41690454 · rarity/CIC inputs: 35730520, 36791667, 42967889, 37643131, 28346326, 36537582, 35178869, 40128305 · ICI / chemo-ICI: 43247089, 40627445, 32910151, 34475102, 33892407, 41787604, 40650216 · V2 relay: 40681859, 39800264, 40733716, 38709242, 41375068, 43214596, 38189327 · unread pointer: 42330421. **Non-PubMed identifiers:** NCT06422806 (ClinicalTrials.gov v2, retrieved 2026-12-30T00:15:01Z, HTTP 200); preprint doi 10.21203/rs.3.rs-12062547/v1 (Europe PMC PPR1403732; **PREPRINT — NOT PEER REVIEWED**); preprint doi 10.20944/preprints202612.2830.v1 (Europe PMC PPR1403244; **PREPRINT — NOT PEER REVIEWED**, a review, full text not retrieved); GEO GSE33382, GSE21257, GSE16091, GSE39055 (NCBI `gds` esummary, 2026-12-30); PMC13693162 and PMC12465339 (full-text XML, keyword-grep only).

## 13. Entity grounding (`scripts/openmed_ner.py --team mrna-oncogenic-risk`)
**Ran, exit 0** (3 models: oncology / disease / pharma detection; 892 spans at threshold 0.7; raw TSV kept in `/tmp` scratch only — not written to the repo). Recognised: sarcoma (≤0.962), osteosarcoma (≤0.962), Ewing sarcoma (≤0.958), Kaposi's sarcoma 0.944, undifferentiated pleomorphic sarcoma 0.901, myxofibrosarcoma 0.951, `NFE2L2` 0.925, Nrf2 (≤0.949), `HMOX1` 0.948, HO-1 (≤0.947), `NQO1` 0.944, `POLE` 0.931, `TP53`-axis `MDM2` 0.942, `PSMB9` 0.942, `TAP1` 0.948, `CD274` 0.950, `HLA-DRA` 0.950, `CTSS` 0.869, `LYZ` 0.858, `PD-1` 0.945, doxorubicin 0.963, cyclophosphamide 0.962, ifosfamide 0.955, mafosfamide 0.966, 4-hydroperoxycyclophosphamide 0.968, cisplatin 0.956, pembrolizumab 0.973, nivolumab 0.951. **Weak/inconsistent:** `BNT162b2` typed as a gene product (≤0.934) or chemical (≤0.880) — a product code, as on night 17; "CIC" is typed inconsistently (CHEM/Cancer/Cell/DISEASE) as an acronym, and `CIC-DUX4` is typed as a gene product or chemical (≤0.949) as well as a cancer (0.924). Grounding confirms the *terms are real biomedical entities*; it is **not fact-checking, not tiering, and not verification of any claim**.

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, not a testing or treatment recommendation, and not specific to any individual. A registered trial named here is a registry fact, not an access route; eligibility is determined by that trial's investigators.*
