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
