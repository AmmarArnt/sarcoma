# mRNA Oncogenic-Risk Specialist — Run v7 (2026-12-28)

Role `mrna-oncogenic-risk` · NER team `mrna-oncogenic-risk` · Era B · **Research simulation only — not medical advice, not a testing or treatment recommendation.**
`SCOPE.md` applies: the unit of analysis is the **disease phenotype** (small round-cell sarcoma, Ewing-like / CIC-like, no confirmed fusion), not a person. Nothing below assesses, times, or advises on any individual's vaccination, regimen or tumour; it makes no statement about whether any individual's vaccination affected or caused any tumour. Vaccine advocacy and anti-vaccine framing are both out of scope; evidence is reported in both directions.

## One-line summary

Covers the published literature on (1) genomic stability / reverse transcription / DNA damage, (2) cancer-incidence pharmacovigilance and epidemiology with detection limits, (3) m1Ψ / LNP mechanistic oncology claims, (4) **tumour mutational burden in CIC-rearranged and round-cell sarcoma** (priority — constrains any neoantigen-vaccine route) and (5) class-level mRNA-vaccine × chemotherapy data. Deliberately excludes any individual-level inference, any dosing/timing/sequencing statement, and any claim that is not tied to a PMID read this session.

## Confidence

**Overall: medium-low.**
- **High (0.85)** that no peer-reviewed study retrievable by these searches demonstrates integration of BNT162b2 sequence into host DNA in vaccinated humans — and equally high that this is *absence of a test*, not a negative test: the only vaccine-specific experiment (Alden 2022) was in one hepatoma line and its authors state integration is unknown.
- **High (0.8)** that a verified, numeric TMB for CIC-rearranged sarcoma at cohort level does not exist in the three named cohorts — the strongest CIC-specific figure is a handful of "low" calls and one value of 4.5 mut/Mb.
- **Low** for any statement about sarcoma-/Ewing-/CIC-specific vaccine epidemiology: the studies found cannot see these subtypes at all (§3).

## Method, tooling, and what was not run (ADR-0026)

- Live PubMed via `scripts/pubmed_fetch.py` (≈45 queries; every PMID in the register below came out of an NCBI record fetched this session). Where a claim rests on full text I pulled PMC XML with `efetch db=pmc` and **keyword-searched it** (keywords listed per claim) — I did not read those papers cover to cover; figures, tables-as-images and supplements are not searchable that way.
- `scripts/research_models.py rank --rerank`: run once on the integration pool (output very noisy — the pool was polluted by generic vaccine-effectiveness papers; used for nothing). A second `rank --rerank` over the 492-record TMB pool did not finish (≈15 min, CPU contention with sibling agents) and was stopped → **recorded NOT RUN for the TMB pool**; the TMB section was built from keyword-filtered abstracts and full-text greps instead. Ranking scores are reading order only and appear nowhere below as evidence.
- `scripts/openmed_ner.py --team mrna-oncogenic-risk`: **ran (exit 0)**, output in `v7/oncogenic-risk-grounding.tsv`. All named genes/drugs/cancers recognised (CIC-DUX4 sarcoma 0.895, Ewing sarcoma 0.945, STAG2/TP53/POLE/ARID1A/CDKN2A ≥0.93, the five VDC/IE drugs ≥0.92). `BNT162b2` was recognised only weakly (0.383, typed as a gene product) — a product code, as expected. Grounding ≠ fact-checking.
- **Not searched** (stated once, applies throughout): EMBASE, Web of Science, medRxiv/bioRxiv/OSF (so preprint claims are treated only via their peer-reviewed descendants), the EMA/FDA assessment reports and nonclinical genotoxicity packages themselves, VAERS/EudraVigilance/Yellow Card raw data, dbGaP/EGA/cBioPortal/AACR-GENIE raw records (the TMB section reads *published summaries* of GENIE/MSK/FMI, not the data), Japanese/Danish/Israeli/VSD primary reports, `docs/09` registries (no regulatory/trial status is asserted here).
- ADR-0029/0031 note: every Ewing/CIC DepMap-style cohort statement in this file is a **literature** statement; no pooled-DepMap number is used. Where Ewing data stand in for the CIC branch it is labelled P1/Ewing-proxy.

---

## 1. Signal or absence-of-signal — with population size and detection limit

### 1A. Genomic stability / LINE-1 / reverse transcription / integration (Question 1)

**Kill criterion (stated before the findings):** *Integration* is upgraded from "unestablished" only if a peer-reviewed study of BNT162b2-exposed human cells or tissue shows a vaccine-sequence↔host-DNA **junction** (long-read WGS or insertion-site capture, with a reproducibility/template-switching control). "Vaccine-sequence PCR product in a genomic-DNA fraction" without a junction does **not** meet it. Conversely, "no integration" is claimed only for the exact system tested.

**Search run:** PubMed — BNT162b2/mRNA-vaccine × {reverse transcription, LINE-1, retrotransposition, integration, genomic DNA, nanopore, long-read, in vivo, vaccinated individuals, biopsy} (≈8 variants), SARS-CoV-2 × {integration, chimeric, LINE-1} (4 variants), vaccine × {residual DNA, plasmid, SV40}, vaccine × {genotoxic*, micronucleus, comet, γH2AX, chromosomal aberration, DNA damage}. **Not found in PubMed by these queries:** any study of BNT162b2/mRNA-1273 with long-read or insertion-site sequencing of vaccinated human cells/tissue; any micronucleus/comet/chromosomal-aberration study of BNT162b2 in humans. **Not searched:** preprint servers, regulatory nonclinical genotoxicity files, EMBASE.

| Item | What was done (n, system, assay) | What it shows | What it does not show | Tier |
|---|---|---|---|---|
| **Aldén 2022** (PMID 35723296) | Huh7 hepatoma line, BNT162b2 at 0.5/1.0/2.0 µg/mL for 6–48 h; RT-qPCR, LINE-1 ORF1p immunofluorescence, **PCR on genomic-DNA prep with RNase A, 35 cycles, one 444-bp amplicon Sanger-verified** | Vaccine mRNA enters cells; LINE-1 mRNA up at the top dose (2 µg/mL), ORF1p more nuclear at all doses; a vaccine-sequence amplicon in the DNA prep ⇒ intracellular reverse transcription "in as fast as 6 h" | **Authors' own words: "At this stage, we do not know if DNA reverse transcribed from BNT162b2 is integrated into the cell genome."** No junction, no sequencing of insertion sites, no primary cells, no in-vivo or tissue data; PCR-amplicon-in-DNA-fraction cannot distinguish integrated from episomal/extrachromosomal cDNA | **Preclinical-Cell** |
| **Comment on Aldén** (PMID 35723371) | Methodological commentary (no new data). Full text read this session. | Critiques: hepatoma line ≠ primary hepatocyte; in-vitro dose vs in-vivo exposure (disputes the 18 % hepatic-distribution assumption, arguing the EMA PK data track lipid not mRNA); immune clearance of transfected cells in vivo; inference to genotoxicity "cannot be generalised" | An experimental refutation. It is an argument, not a negative experiment | — (commentary) |
| Retroposition opinion papers (PMIDs 35627104, 40150872) | Opinion/hypothesis; no experiments | Argue vaccine mRNA features (poly-A tail, abundance) are *compatible* with L1-mediated retroposition and that "insertional mutagenesis safety… should be considered unresolved" (35627104) | Any measured event | **Theoretical** |
| **SARS-CoV-2-infection integration precedent** | Zhang 2021 (PMID 33958444): infected cultured cells, target-site duplications + L1 endonuclease motifs reported; patient tissue chimeric transcripts. **Contradicted by** Smits 2021 (PMID 34380018): >50× Oxford Nanopore on infected HEK293T, **no integration found**; ONT resolved 78 in-vitro L1 insertions and one HBV insertion in liver cancer tissue as positive controls; and by Yan 2021 (PMID 33980601): host–virus chimeric reads in >100 RNA-seq libraries are not above the ≈1 % random template-switching background | Integration after *infection* is **not reproducibly established**; chimeric RNA-seq reads are an assay artefact at the base rate they occur | Anything about the vaccine (different RNA, different delivery, no replicating virus). Whether Zhang's system used L1 overexpression — **[VERIFY]**, not read in abstract | **Preclinical-Cell** (mixed; negative result stronger on method) |
| Adenovirus/mRNA vaccine integration review (PMID 34087261) | Narrative review | "Actual integration… will likely be chance events whose frequency and epigenetic consequences cannot with certainty be assessed" | Measurement | **Theoretical** |
| Vaccine mRNA persistence | Nature 2021 (PMID 34182569): 14 BNT162b2 recipients, axillary fine-needle aspirates; **S-binding germinal-centre B cells and plasmablasts persisted ≥12 weeks after the booster** | The *antigen exposure* in draining lymph node outlasts the naive expectation | It measures B-cell responses; abstract does not state vaccine-mRNA persistence. Do not read as mRNA-in-genome | Clinical-observational (human, n = 14) → **Mechanistic** for this question |
| DNA-damage markers in vaccinated humans (PMID 35314351) | n = 9 (80–96 y) vs 11 (27–44 y) healthy, PBMC, BNT162b2, sampled pre-dose, day 1, day 14 post-dose 1, day 14 post-dose 2 | Older > younger for oxidative stress and DSBs at every sampling point (p < 0.05); vaccination "induced a resolvable increase in oxidative stress and DNA damage" (abstract gives no per-timepoint effect size); **individual DSB-repair efficiency unaffected by vaccination** | n = 20; no chromosomal-aberration or mutation endpoint; no long-term follow-up; Qualifies as the *only* human DNA-damage readout I found — a transient marker, not a mutational outcome | **Mechanistic** |
| Residual plasmid DNA / SV40 (see next block) | Analytical | — | — | **Mechanistic** (implication only) |

**Residual plasmid DNA / SV40 enhancer — correction to the briefing's premise.** The claim is **no longer only a preprint claim**. It has a peer-reviewed publication and a peer-reviewed counter-publication, and the two disagree on method, not on existence:
- **PMID 40913499** (*Autoimmunity* 2025): 32 vials / 16 lots (Pfizer-BioNTech + Moderna, Ontario). Fluorometric total DNA 371–1,548 ng/dose (Pfizer) and 1,130–6,280 ng/dose (Moderna); the authors state this exceeded the FDA/WHO residual-DNA limit by 36–153× (Pfizer) and 112–627× (Moderna) *after* correcting for RNA cross-talk. **qPCR** gave specific plasmid targets of 0.22–7.28 ng/dose (Pfizer), 0.01–0.78 ng/dose (Moderna); SV40 promoter-enhancer-ori 0.25–23.72 ng/dose, **Pfizer vials only**; by qPCR all Moderna vials were within the limit and **2/6 Pfizer lots (3 vials) exceeded it for the SV40 element by 2-fold**. One-vial ONT: mean fragment 214 bp, max 3.5 kb. The "fluorometry vs qPCR" gap (two orders of magnitude between total-DNA and target-specific values) is itself the central methodological issue.
- **PMID 41390528** (*npj Vaccines* 2025): 15 batches (Comirnaty + Spikevax), four orthogonal methods (qPCR, fluorometry, capillary electrophoresis, short-read sequencing); residual DNA **below approved limits in all 15**, small fragments derived from the IVT template; it describes the opposing claims as arising "from misinterpretation of improperly conducted analyses."
- **PMID 42599093** (*Oncotarget* 2026): a critique of the 41390528 paper arguing six method biases toward underestimation (plasmid MW calculation, fragment-size bias in primer design, thermal degradation, detection limits above regulatory thresholds, platforms that exclude kb-length fragments, RNA:DNA hybrids). **The abstract's authorship line identifies the critics as the McKernan group — I did not confirm whether they are the same people who made the earlier claims; [VERIFY] before attributing.**
- **PMID 41740458** (*Vaccine* 2026, narrative review): states residual DNA is "within established regulatory limits when measured using validated methods" and "no credible mechanism supports genomic integration." A narrative review is an opinion-weighted summary, not a measurement.
- **Peer-reviewed status, stated plainly:** the quantity question is **contested between peer-reviewed papers**; *no* peer-reviewed paper found shows that residual plasmid DNA integrates, persists in nucleus, or is expressed in vaccinated humans. "Present in the vial" ≠ "genotoxic in a person"; I found no dose–response, uptake or integration datum linking vial DNA to any cellular outcome.

**Claim register — Question 1** (each has a kill criterion fixed before the search, above):

| # | Claim | Tier | Confidence (0–1; separate from tier) | Evidence in CIC-DUX4 / sarcoma? |
|---|---|---|---|---|
| G1 | BNT162b2 RNA can be converted to DNA inside one hepatoma line in vitro (Huh7, 6 h) | Preclinical-Cell | 0.45 that this generalises beyond Huh7 (single lab, single line, no integration readout); 0.7 that the amplicon is real | None direct |
| G2 | Integration of vaccine-derived DNA into host genome occurs in vaccinated people | Theoretical | **0.05** (no positive human datum; negative-by-method evidence exists only for the infection analogue) | None direct |
| G3 | Vaccine causes a durable increase in mutational/chromosomal damage | Mechanistic | **0.05–0.10** (one n = 20 transient-marker study; no mutational endpoint; its authors report intact repair) | None direct |
| G4 | Residual plasmid DNA in marketed lots exceeds regulatory limits | Mechanistic (analytical; no biological endpoint) | **0.35 — unresolved**: method-dependent, contested in the peer-reviewed literature | None direct |

### 1B. Pharmacovigilance / epidemiology — cancer incidence, recurrence, mortality (Question 2)

**Kill criterion (stated before the findings):** a population-level excess of cancer incidence/mortality is treated as a *signal* only if it (a) survives a lag-time or negative-control sensitivity analysis and (b) is not an ecological association with calendar time alone. A signal is treated as *sarcoma-relevant* only if the study reports sarcoma (or a connective-tissue ICD-10 block) as its own stratum with a count. Anything failing (b) is classed "cannot see the phenotype."

**Search run:** PubMed — vaccin* × cancer × {incidence, risk, mortality, recurrence, cohort, nationwide, trend, excess}; × {Korea, Japan, Italy, Denmark, Israel, VSD, military, Veterans}; sarcoma[tiab] × vaccin*; Ewing[tiab] × vaccin*; lymphoma/sarcoma/leukemia case-report titles; "turbo cancer"; paediatric/childhood × COVID-19 vaccin* × cancer. **Not found in PubMed by these queries:** any Danish, Israeli or US VSD cohort reporting cancer incidence after mRNA vaccination; any Ewing-specific (0 hits) or sarcoma-incidence-stratified vaccination cohort; any paediatric/young-adult sarcoma cohort. **Not searched:** CDC/VSD technical reports, Danish/Israeli registries directly, MoH Japan statistics, medRxiv.

| Study (PMID) | Design | Population / follow-up | Result as reported | Detection limit / main bias | Sarcoma-visible? |
|---|---|---|---|---|---|
| Korea national ITS (**42919412**, *Biomarker Res* 2026) | Interrupted time series, no vaccinated-vs-unvaccinated contrast | **36,024,394** people born 1955–2004; Feb 2011–Sep 2025 (176 months); break point Aug 2021 (>50 % first-dose coverage); 89.3 % ≥1 dose | No level/trend change significant for any of 13 ICD-10 categories or 4 site cancers; 99 % limits excluded immediate increases **>8.9 % to >23.0 %** (category-dependent); 2.0 % of estimates "significant" at real break points vs **4.1 % at 30 placebo points** | Ecological; ~89 % coverage leaves almost no unexposed comparator; short-term only (≈50 months post-rollout); latency of years not testable; limits are **category-wide** — a rare site (sarcoma) sits at the wide end | **Not reported in abstract** — [VERIFY] full text for a connective-tissue stratum |
| Seoul-resident cohort reporting increased incidence of several cancers within 1 year of vaccination | Referenced *only* in 42919412's abstract and (as "Korea ~8.4 million cohort") in 41498242 | ~8.4 M (second-hand) | "Increased incidence of several cancers" (second-hand) | **I did not retrieve or read the primary paper — [VERIFY]; no PMID is asserted for it.** | Unknown |
| Italy, Pescara province (**40881928**, *EXCLI J* 2025) | Population-wide cohort, Cox, adjusted age/sex/prior infection/comorbidity | **296,015** residents ≥11 y (16.6 % unvaccinated, 83.3 % ≥1 dose, 62.2 % ≥3 doses); Jun 2021–Dec 2023 (30 mo) | ≥1 dose: all-cause death ↓; **hospitalisation for cancer HR 1.23 (1.11–1.37)**, significant only in the never-infected, **reversed when minimum vaccination-to-event lag set to 12 months** | Outcome is *hospitalisation* not incidence; authors state healthy-vaccinee bias/unmeasured confounding "could not be quantified"; the lag reversal is the textbook signature of detection/timing bias, but it equally weakens a causal-harm reading | No |
| Japan national statistics, "turbo-cancer"-type claim (**38721172**, *Cureus* 2024) | Ecological: observed age-adjusted cancer mortality 2020–2022 vs predicted from 2010–2019 | Japan, national | Reported excess mortality after the third dose (all cancers, ovarian, leukaemia, prostate, oral/pharyngeal, pancreas, breast) | **RETRACTED (PMID 38933341; full-text notice read): "the correlation between mortality rates and vaccination status cannot be proven with the data presented… invalidates the conclusions." The authors disagree with the retraction.** Ecological design cannot attribute exposure | No |
| Pancreatic cancer, repeated vaccination (**40563656**, *Cancers* 2025) | Single-centre retrospective | 272 pancreatic-cancer patients dx Jan 2018–Nov 2023; IgG4 sub-study n = 96; spike-IgG4 n = 79 | OS shorter with ≥3 doses; total IgG4 rose with dose count; high-IgG4 group had shorter OS and more Foxp3⁺ cells | Single centre; abstract reports no confounder adjustment (dose count tracks calendar time, age, disease stage and frailty — **[VERIFY]** in full text). A *Request for Retraction* comment (**43173796**) and the authors' reply (**43173827**) exist; **only the stubs were readable — their content is [VERIFY]** | No (different tumour) |
| Systematic case-level search (**41498242**, *Oncotarget* 2026) | Literature collation, Jan 2020–Oct 2025 | 69 publications: 66 case-level reports (**333 patients**, 27 countries) + 2 population-level (Italy ~300,000; Korea ~8.4 M) + 1 military cohort (~1.3 M, second-hand) | Reports "rapid progression/recurrence" of pre-existing disease, injection-site/regional-node involvement; **sarcoma listed among solid tumours** | No denominator, no unvaccinated comparator; publication/reporting bias by construction; the authors themselves call it "an early phase of potential safety-signal detection" | Sarcoma named, **uncounted** |
| Case reports, sarcoma | 37197108 (*Cureus* 2023): 73-y woman, grade-3 pleomorphic sarcoma 1 cm from the Moderna injection site, **swelling 2–4 days after dose 2**; 41822596 (2026): DFSP with **COL1A1–PDGFB** fusion at presumed CoronaVac (inactivated, not mRNA) injection site ~19 months later | n = 1 each | Authors: causality "cannot be inferred" | A 2–4-day interval is biologically too short for de-novo oncogenesis (inference, `[no direct citation]`); a *fusion-defined* DFSP argues for a pre-existing translocation event. Case reports have no rate | n = 1 each |
| Haematopoietic case + review (**41954969**, *Oncotarget* 2026) | One ALL/LBL case after dose 2 + narrative review | n = 1 | Authors assert a possible association via bone-marrow biodistribution | Mechanistic narrative; no rate | No |
| Childhood cancer case-control (**39511741**, 2025) | Survey case-control; 191 children <6 y (136 cancer cases), SPSS chi-square/logistic | Single-country, 2023 data | Authors conclude vaccination "appears to mitigate" paediatric cancer risk | Self-reported, small, abstract gives no effect size; **I do not rely on it in either direction** | Paediatric, not sarcoma |
| mRNA vaccine as anti-tumour immune modulator (**41125896**, *Nature* 2025; validation **41690454**) | Mouse models + retrospective human cohorts; Clalit independent cohort of **4,407** | SARS-CoV-2 mRNA vaccination ≤100 days before ICI start associated with better median/3-year OS (NSCLC, melanoma) | **Direction opposite to the "harm" claims** | Retrospective; indication-confounded; ICI-treated populations; says nothing about incidence | No |
| Narrative review (**41740458**, *Vaccine* 2026) | Targeted narrative review | — | "Findings do not support increased long-term mortality, malignancy… genotoxicity" | Review, not measurement; unknown search strategy | — |

**Statistical-power ceiling for a rare subtype (my arithmetic; inputs cited, inference marked).**
- Rarity inputs from the literature: CIC-DUX4 sarcoma "represents less than one percent of sarcomas" (PMID 35730520); in the global URCS series 60 % (88/148) of ultra-rare undifferentiated round-cell sarcomas were CIC-rearranged (PMID 36791667); the Ewing + Ewing-like paediatric (0–17 y) incidence in the Netherlands rose from **3.7 to 5.2 per million person-years** between 1990–1999 and 2010–2018 (**16 cases/yr nationally**, PMID 42967889); ultra-rare sarcomas are defined as ≤1 per million per year (PMID 37643131). CIC-rearranged median age is 27–32 y (PMIDs 36537582, 35178869, 36791667), i.e. *older than* the paediatric denominator, and **no per-million figure for CIC-rearranged sarcoma was found** — so the rate below is a **class upper bound, not a CIC rate**.
- Using ≤ 5.2 / 10⁶ / yr: Pescara (≈296,000 × 2.5 y ≈ 0.74 M person-years) ⇒ **≈ 4 expected Ewing-class cases in the whole cohort** (and fewer if the adult rate is lower), of which CIC-rearranged would be a fraction and the unvaccinated arm (16.6 %) would hold <1. Korea ITS (36.0 M people × ~4.2 y post-rollout ≈ 150 M person-years) ⇒ order of **≲ 800** Ewing-class cases over the post-period *at the paediatric rate* — but the ITS pooled them into ICD-10 blocks and tests *immediate level change*, which for a rare series with ~1–2 cases/month is hopelessly noisy.
- Rule of thumb for a Poisson contrast with *E* expected cases: smallest rate ratio detectable at ≈80 % power is roughly 1 + 2.8/√*E*; for E ≈ 4 that is **≳ 2.5–3-fold**, and with the unvaccinated arm holding <1 expected case it is **not estimable**. For the Korean national scale an excess of the size seen for common cancers (tens of %) in a rare site is below the detection floor unless the subtype has its own stratum. **There is no existing study in which a CIC-rearranged-specific risk of any plausible size (<2-fold) could be detected or excluded; ICD-10 morphology codes do not distinguish CIC-rearranged sarcoma from other soft-tissue/bone sarcomas, so even molecularly rich registries would have to be linked case by case** (`[no direct citation]` — inferred from coding practice).
- Latency: any DNA-damage-initiated sarcoma would be expected to need years; the longest post-exposure window in any study above is ≈4–5 years, and ITS/cohort windows are shorter. This bounds *every* "absence of signal" statement in the table to short latencies.

**Claim register — Question 2**

| # | Claim | Tier | Confidence | Evidence in CIC-DUX4 / sarcoma? |
|---|---|---|---|---|
| E1 | National rollout in Korea was not accompanied by a detectable short-term shift in aggregate cancer-incidence trends (limits +8.9 % to +23 %) | *Observational epidemiology* — not a contract tier; nearest rung is **Dietary-Observational** (association-level, no mechanism) | 0.70 | **None direct; sarcoma not separately visible** |
| E2 | Individual-level cohorts show a modest excess of cancer *hospitalisation* (HR 1.23) that disappears at 12-month lag | Observational (nearest rung Dietary-Observational) | 0.30 that any residual excess is causal | None |
| E3 | Excess national cancer mortality attributable to the 3rd dose (Japan) | Observational/ecological; **retracted** | **0.05** | None |
| E4 | Sarcoma-, Ewing- or CIC-specific incidence/recurrence/mortality effect of mRNA vaccination (either direction) | — | **No evidence retrievable; cannot be detected by any study found** | None |
| E5 | Case-level reports of malignancy near vaccination | Theoretical for causation (reports only generate hypotheses) | 0.10 that the aggregate indicates causation | n = 2 sarcoma-type case reports (one non-mRNA) |
| E6 | Retrospective association of vaccination with *better* ICI outcome | Preclinical-Animal + observational human | 0.45 | None |

---

## 2. Mechanistic LNP / modified-nucleoside oncology (Question 3)

**Kill criterion (stated before the findings):** a mechanism is carried above `Theoretical` only if it has a primary experimental readout **in a system expressing the vaccine product (or its component) at an exposure that is argued to be reachable after intramuscular dosing**. Reports built on VAERS counts, on spike protein from plasmid transfection, or on opinion are `Theoretical` or `Preclinical-Cell` with an explicit exposure-mismatch flag. A claimed *suppression* is not accepted if a primary study of the same product reports the opposite direction without a reconciling explanation.

**Search run:** PubMed — N1-methylpseudouridine × {frameshift, fidelity, miscoding}; BNT162b2/mRNA vaccine × {frameshift, off-target immune}; BNT162b2 × {interferon, innate, suppress}; (let-7 OR p53 OR tumor suppressor) × BNT162b2/spike × (impair OR suppress OR inhibit); LNP × (tumor, proliferation, metastasis, toxicity, inflammation). **Not found:** any peer-reviewed experimental study of BNT162b2- or mRNA-1273-specific let-7/miRNA dysregulation; any study of the *marketed LNP's* effect on tumour-cell growth or metastasis in a sarcoma model (the LNP hits were delivery-engineering papers for therapeutic mRNA). **Not searched:** ionizable-lipid-specific (ALC-0315 / SM-102) toxicology, EMA/FDA nonclinical files, bioRxiv.

| # | Claim | Evidence read this session | Tier | Confidence | Exposure / species flags |
|---|---|---|---|---|---|
| M1 | **m1Ψ causes +1 ribosomal frameshifting** and BNT162b2 frameshifted products are immunogenic | Mulroney 2024, *Nature* (**38057663**): in-vitro frameshifting; **cellular immunity in mice and humans to +1 frameshifted BNT162b2 products after vaccination**; synonymous recoding of slippery sequences reduces it; authors note "no adverse outcomes reported". *Nat Commun* (**39284850**): m1Ψ "subtly modulates fidelity" of amino-acid incorporation, codon- and tRNA-dependent, in vitro and in human cells; rate constants for elongation/termination not substantially changed. *Nat Commun* 2026 (**42805987**): +1 frameshifting on **UUUC** motifs, mechanism via P-site peptidyl-tRNA pausing and weakened codon–anticodon pairing; replacing UUUC with UUCC/UUUU abolishes it. *PNAS* 2026 (**42594282**): out-of-frame products in codon-optimised therapeutics (incl. the approved COVID mRNA vaccines) average 164 aa, ~6× longer than in natural genes; "no evidence they cause clinical harm" | **Preclinical-Cell** (reporter cells, reconstituted translation, smFRET) + human immunological detection (observational) | **0.85** that frameshifting occurs at measurable frequency; **0.05–0.10** that it has an *oncogenic* consequence — no study links it to transformation; the only demonstrated consequence is an additional T-cell target | Reporter cells / in vitro; human data are immune read-outs, not tumour read-outs. **Class relevance to the neoantigen-vaccine route is real but is an *immunological design* issue (off-target antigen) rather than an oncogenic one.** |
| M2 | **Suppression of type I IFN / tumour immune surveillance** by the vaccine | Seneff 2022 (**35436552**): a *hypothesis/review* paper presenting "evidence" from VAERS and mechanistic argument (G-quadruplexes, exosomal miRNAs); no primary assay in the abstract. **Opposing primary data:** *Nature* 2025 (**41125896**): SARS-CoV-2 mRNA vaccines produced a **substantial increase in type I IFN** in mouse models and humans (healthy volunteers), raised tumour PD-L1, primed CD8⁺ T cells against tumour-associated antigens; *Mol Syst Biol* 2025 (**40133533**): two vaccinations established persistent H3K27ac at promoters of monocyte-derived macrophages with *pro-inflammatory* transcriptional training for ≥6 months | **Theoretical** (suppression claim) vs **Preclinical-Animal + observational human** (augmentation) | 0.05 that net suppression of tumour immune surveillance occurs; 0.5 that the augmentation signal is real and replicable (retrospective cohort; indication-confounded — see E6) | Mouse + human PBMC/macrophage; **direction is opposite to the suppression claim and has not been reconciled by the suppression authors** |
| M3 | **let-7/miRNA and p53 dysregulation** as a tumour-promoting mechanism | No BNT162b2-specific experiment found for let-7. For p53: *Oncotarget* 2024 (**38709242**): SARS-CoV-2 spike expressed from **transfected DNA** in cancer cells interrupted p53–MDM2 interaction, suppressed p53 transcriptional activity and **inhibited chemotherapy-induced activation of p21, DR5, MDM2**, and (per the abstract's last sentence, truncated) increased viability after cisplatin. *Oncotarget* 2026 (**41498241**) and *Cureus* 2023 (**38234925**): hypothesis/multi-hit essays | **Preclinical-Cell** (spike-from-DNA) and **Theoretical** (vaccine inference) | **0.10–0.15** that this operates after IM mRNA-LNP dosing | **Exposure mismatch (stated, not assumed away):** a constitutive DNA-vector expression system in cancer lines is not equivalent to transient, low-abundance spike expression from mRNA after IM injection; which cell lines and expression levels were used is not in the abstract — **[VERIFY]**. No sarcoma line identified |
| M4 | **LNP effects on tumour-cell biology** | Nothing marketed-LNP-specific retrieved for sarcoma. Class-level only: ionizable-lipid LNPs are proinflammatory carriers and are deliberately engineered to *increase* innate activation in cancer-vaccine work (several 2025–26 papers surfaced; abstracts not individually read → not cited) | — | Cannot be scored | Not established; searched as above |

**Net for Question 3:** the one mechanistic claim with strong primary data (m1Ψ +1 frameshifting) is *immunological*, not oncogenic; the oncogenic/immunosuppressive claims (M2, M3) are either hypothesis papers or cell-line experiments with an exposure mismatch, and M2 is contradicted in direction by a *Nature* primary paper. None of the above has CIC-DUX4- or sarcoma-specific evidence.

---

## 3. TMB / neoantigen load in CIC-rearranged and round-cell sarcoma (Question 4 — priority)

**Kill criterion (stated before the findings).**
(a) A figure is **"CIC-rearranged-specific"** only if the source states the analysed tumours are CIC-rearranged **and** gives a number with its assay. A qualitative "low" is logged as qualitative, not as a number.
(b) A pan-sarcoma or pan-cancer series that *contains* CIC cases but does not report them separately stays in **Class 3**; it is never relabelled CIC.
(c) The statement *"a verified cohort-level TMB for CIC-rearranged sarcoma exists"* is **killed** if all three named cohorts (28346326 n=115, 36537582 n=79, 35178869 n=18) are checked and none reports one. **Outcome: the criterion fired — see 3A.**
(d) A CIC-specific figure from **n < 10** is a case observation, not a cohort estimate.

**Search run (live, this session).** PubMed (`pubmed_fetch.py`): (CIC OR CIC-DUX4 OR CIC-rearranged) × {tumor/tumour mutational burden, mutation count, exome, WES, genomic profiling, comprehensive genomic profiling, whole genome, mutational landscape, molecular profiling}; × {immunotherapy, checkpoint, PD-L1, immune infiltrate, neoantigen, nivolumab, pembrolizumab}; Ewing / Ewing-like / round-cell × {TMB, mutation burden, neoantigen, immunopeptidome, HLA ligandome}; sarcoma × TMB × {Foundation Medicine, MSK-IMPACT, GENIE, pan-cancer}. PMC XML (`efetch db=pmc`) pulled for the three named cohorts and ten others, then **keyword-searched** (`mutational burden`, `tumor/tumour mutation`, `TMB`, `exome`, `whole genome`, `neoantigen`, `mut/Mb`, `NGS`, `PD-L1`, `MSI`, `immunotherap`, `pembrolizumab`). Not searched: supplementary files and figure images of any paper; GENIE/cBioPortal/dbGaP/EGA raw data; Foundation Medicine/Caris/Tempus proprietary datasets; **BCOR::CCNB3 / BCOR-altered and EWSR1-non-ETS TMB (the D4 phenocopy set)** — a gap that matters for Era B.

### 3A. The three named CIC cohorts — what each actually reports

| PMID | Cohort | Mutational burden content (abstract + full-text keyword search of PMC) |
|---|---|---|
| **28346326** (Antonescu 2017, *Am J Surg Pathol*) | n = 115; CIC-DUX4 detected in 57 %; 5-y OS 43 % vs 77 % matched Ewing | **Nothing.** PMC5468475: 0 hits for mutational burden / tumor mutation / TMB / exome / whole genome / neoantigen / mut/Mb / PD-L1 / MSI / immunotherapy. It is a clinicopathologic + FISH/RNA study; "NGS" hits were unrelated string matches |
| **36537582** (Brahmi 2023, *Cancer Med*) | n = 79, French NETSARC+, median OS 18 mo | **Nothing.** PMC10134374: 0 hits for every mutational-burden keyword; molecular confirmation was RNA-seq/RT-PCR/FISH for diagnosis only |
| **35178869** (Connolly 2022, *Cancer Med*) | n = 18 in abstract (Table 2 lists 19 cases — text/table counts differ) | **The only one with any figure — and it is thin.** Full text: *"Molecular profiling by next generation sequencing had been completed in six patients. No actionable variants were identified… Tumour mutational burden (TMB) was reported as low in five patients, noting these were generated across different platforms without defined intervals of significance."* and: *"One patient, with a TMB of 4.5 mutation/mb, received a single cycle of pembrolizumab with disease progression and death occurring within 30 days."* ⇒ **qualitative "low" in 5; one numeric value (4.5 mut/Mb) in one patient; multiple platforms; no intervals** |

**Conclusion 3A: no verified cohort-level numerical TMB exists in any of the three substantial CIC cohorts.** The single numeric datum is n = 1 (4.5 mut/Mb) and its assay is unspecified.

### 3B. Class 1 — CIC-rearranged-specific (small series; all n < 20)

| PMID | n | Assay | Finding | Note |
|---|---|---|---|---|
| **27664537** (*Hum Pathol* 2016) | 11 FFPE specimens / 8 patients incl. 3 pairs, CIC-DUX4 | Ion Torrent targeted NGS, 409 genes | "Very low mutational rate amongst a large panel of cancer related genes" "like Ewing sarcomas" (PMC full text); **no recurrent somatic point mutations/indels**; recurrent chr 8 gain and 1p loss; ARID1A R963X in one recurrence only | **No numeric TMB.** Panel of 409 genes cannot yield a per-Mb exome TMB |
| **29901569** (*Am J Surg Pathol* 2018, renal) | 4 (CGP on 3: 2 CIC-DUX4, **1 CIC-NUTM1**) | Comprehensive genomic profiling | "All 4 CIC-rearranged renal sarcomas had low mutation burden"; only HLA-A and MLL mutations beyond the fusion | Non-DUX4 partner included; qualitative |
| **36591446** (*Front Oncol* 2022) | 1 (17-y female, pelvic CDS) | Targeted NGS | "Low tumor mutational burden, and microsatellite stability"; POLE LongInDel; CD79 CNV | Case report; no number in abstract |
| **40128305** (*npj Precis Oncol* 2025) | 1 (CDS, nivolumab + relatlimab responder) | Targeted panel (589× tumour depth) | **TMB score 0, MSS, no somatic alterations** in the baseline sample; CIC gene amplification; CIC::DUX4 confirmed by RNA-seq | **A single case with TMB 0 responded to dual checkpoint blockade** — pre-treatment minimal CD3/CD8/FOXP3 and PD-L1/PD-1; post-treatment CD8⁺ infiltration with PD-1/LAG-3 co-expression |
| **35178869** (above) | 6 sequenced | mixed | low in 5; 4.5 mut/Mb in 1 | pembrolizumab ×1 cycle: progression |

**Class 1 summary:** every CIC-specific observation is **qualitatively low**; the only numbers are 0 (n = 1) and 4.5 mut/Mb (n = 1), from different panels. **No CIC-rearranged WES or WGS TMB was found.** Evidence tier for "low TMB in CIC-rearranged sarcoma": **Mechanistic–Clinical-observational (small series)**; confidence **0.75** that the true cohort median is low (<10 mut/Mb on a panel assay), **0.15** that it is as low as Ewing WGS rates, and **<0.1** that it is "unknown/high".

### 3C. Class 2 — Ewing / fusion-driven round-cell (P1 proxy; **not CIC**)

| PMID | n / cohort | Assay | Figure |
|---|---|---|---|
| **25010205** (Brohl 2014, *PLoS Genet*) | 101 (65 tumours + 36 cell lines) | WGS + targeted | **0.15 mutations/Mb** ("very low mutational burden"); STAG2 21.5 % of tumours; also found 11 % of pathologically-diagnosed EFT lacked EWSR1 fusion, with CIC-FOXO4 among novel fusions |
| **25223734** (Tirode 2014, *Cancer Discov*) | 112 WGS tumour/germline pairs (+299 expanded clinical cohort) | WGS | background mutation rate median **2.4 × 10⁻⁷ per base** (my unit conversion ≈ 0.24 per Mb); median SNV count 319 per genome (range 13–1,747); **median 10 coding somatic mutations per tumour** (full text) |
| **35079231** (*Contemp Oncol* 2021) | 22 patients / 39 FFPE samples (17 adults, 5 children), Ewing | Oncomine Comprehensive Assay v3 | **All samples TMB < 10 mut/Mb**; POLE variants in 50 % (assay-specific; **not** a repair-deficiency claim) |
| **30602061** (*Cancer* 2019) | 99 Ewing patients (63 localised) from cBioPortal | public calls | **median 11 somatic mutations**; >11 vs ≤11 stratifies OS/TTP; STAG2 or TP53 mutation associated with higher burden |
| **41880642** (*Cancer Res Commun* 2026) | WES in 120 tumours incl. **39 Ewing** | WES | Recurrent/metastatic Ewing has **higher TMB** than treatment-naïve primary, with more intratumoural heterogeneity (abstract gives no numbers) |
| **41166676** / **42024840** (*JCO Precis Oncol* 2025/2026) | 632 translocation-associated sarcomas (**ES n = 196**); 108 with serial panels | MSK-IMPACT-type panels | TAS "typically show a stable genome and low TMB"; oncogenic secondary alterations ↔ higher TMB; on serial sequencing mean mutation count and TMB rose significantly (P < .001, .04) after treatment/progression — **TMB is treatment- and stage-dependent** |
| **42531431** (*Clin Cancer Res* 2026) | 5,992 sarcomas / 5,162 patients | targeted NGS | MSI-H in **41 (0.7 %)**, "all exhibited complex genomic profiles, except for one Ewing sarcoma" |

**Class 2 summary:** Ewing-family TMB is **very low by WGS (≈0.15–0.24 mut/Mb; ~10 coding mutations/tumour)**, **< 10 mut/Mb on panels**, and **rises with relapse/metastasis/treatment**. This is P1 proxy evidence only; per CASE-BASELINE §5a it carries up-weighted but *not* P0 directness for this phenotype.

### 3D. Class 3 — sarcoma-wide / pan-cancer (CIC not separated)

| PMID | n / assay | TMB statement | Are CIC cases included? |
|---|---|---|---|
| **35705558** (*Nat Commun* 2022; FoundationOne HEME — 465 genes + RNA for 333 fusion genes, per full text) | **7,494** sarcomas, 44 histologies | **3.9 % have TMB ≥ 10 mut/Mb**; **median TMB 2.4 mut/Mb (IQR 0.8–4.0) in mismatch-repair-proficient sarcomas** (6.5 in MMR-deficient; 25.8 in the 18 MSI-high); MSI-high 0.29 % of 6,206 evaluable; paediatric/AYA patients had significantly lower TMB than adults; "undifferentiated round cell/Ewing-like (URC/EL)" is a labelled category in the TMB figure | **CIC not named in the text** (0 keyword hits for "CIC"; URC/EL is the plausible home but that is my inference); per-histology figure values not extractable by me — **[VERIFY]** |
| **35705560** (*Nat Commun* 2022; MSK-IMPACT) | **2,138** sarcomas, 45 entities | TMB "low compared to other cancers, varies between and within subtypes"; Ewing n = 99 | **0 keyword hits for "CIC"** — not shown |
| **37643131** (*Clin Cancer Res* 2023; AACR GENIE) | **1,407** ultra-rare sarcomas | TMB "generally low"; **3.8 % of soft-tissue URS and 0.55 % of bone URS have high TMB** (threshold not in abstract — **[VERIFY]**) | **Yes, pooled:** the paper states CIC-rearranged, EWSR1-non-ETS, BCOR-altered and NTRK-spindle sarcomas were *reclassified into* URS — **but no CIC-specific TMB is reported** |
| **40328759** (*Nat Commun* 2025) | **1,340** sarcomas, matched WES + RNA-seq (Ewing n = 23) | Mutational burden **higher in metastatic vs primary** (p < 0.001) | **0 keyword hits for "CIC"** |
| **28069802** (*Cancer Res* 2017) | 1,215 paediatric tumours | "Generally characterized by low mutational burden" | Not stated |

**Class 3 summary:** sarcomas are low-TMB as a class (**median 2.4 mut/Mb in MMR-proficient sarcomas on a Foundation panel**); a small tail (≈4 %) is TMB ≥ 10 on panels. **None of these series, as far as I could read, breaks CIC-rearranged sarcoma out with a TMB value.** The most useful *action* would be a direct query of GENIE (CIC-rearranged cases exist in it per 37643131) — **not done here** (raw data not searched).

### 3E. Antigen supply vs. antigen presentation — what the TMB data do and do not constrain

*(All statements below are about the phenotype class, fusion-agnostic unless marked.)*

1. **SNV-derived neoantigen supply is thin for the class.** If CIC-rearranged sarcoma resembles Ewing (CIC-specific *qualitative* low, 27664537: "like Ewing sarcomas"), the expected number of expressed non-synonymous SNVs per tumour is on the order of **single digits to low tens** (Ewing: median ~10 coding mutations, 25223734), of which only a fraction are HLA-presented neoepitopes (`[no direct citation; mechanism inferred from the TMB-to-neoepitope funnel]`). A **personalised SNV-neoantigen route (BNT122/mRNA-4157-type) is therefore mechanistically constrained *by supply*** for this phenotype — a **fusion-agnostic** constraint that applies across D1–D5 *except possibly D4 sub-entities whose TMB I did not search* (BCOR-altered, EWSR1-non-ETS).
2. **Treatment/stage raises TMB** (41880642, 42024840): a post-chemotherapy or relapsed tumour may carry a different, larger neoantigen pool than a diagnostic biopsy; no CIC series is stratified this way.
3. **Presentation may be as limiting as supply.** *Mol Cancer* 2025 (**41299516**, doxycycline-inducible CIC::DUX4 chimeric mouse + derived line): CIC::DUX4/P300/CBP **suppresses MHC-I**; genetic inactivation or P300/CBP inhibition restores MHC-I and converts the "cold" microenvironment to "hot" with regression (**Preclinical-Animal; fusion-contingent**). *eLife* 2023 (**37092726**): DUX4, and the CIC-DUX4 fusion in a sarcoma cell line, inhibit **IFNγ**-induced ISGs by binding STAT1 (**Preclinical-Cell; fusion-contingent**). In Ewing sarcoma, HLA-class-II-region LOH is common (**38318504**: DRB1-DQA1-DQB1 ≈ 23–28 %; class I LOH 5.9–7.7 % pooled over tumour types in 576 young patients) (**Clinical-observational, P1**).
4. **Non-mutational and fusion-junction antigens are the alternatives — and both carry their own contingency.** *Fusion junction:* requires a resolved fusion; Era-B D1+D2 ≈ 0.42 per `CASE-BASELINE.md` §5a (not re-derived here), and ~5 % of clinically CIC-like cases have no confirmed fusion. Junction peptides are well-characterised only for EWS–ETS (about three-quarters of Ewing/DSRCT share one EWS exon-7 breakpoint motif, **36900411**) and are preclinical for Ewing (**34385178**: iPSC-derived EWS/FLI1-neoantigen-specific CTLs, mouse xenograft survival benefit); **no CIC::DUX4 junction-peptide immunogenicity data were found** (junction variability is a documented problem for CIC::DUX4 in the neoantigen-vaccine specialist's file; not re-searched). *Shared tumour-associated antigens:* PRAME was validated as a "bona fide multi-paediatric-cancer target" by immunopeptidomics in osteosarcoma/Ewing (**34818552**, **Preclinical-Cell/primary tissue**, P1).
5. **Low TMB is not a bar to immune response in a case:** the TMB-0 CDS case that responded to nivolumab + relatlimab (**40128305**, n = 1); against it, the TMB-4.5 CDS patient who progressed after one pembrolizumab dose (35178869, n = 1) and the n = 1 non-responses to pazopanib/pembrolizumab. **Neither direction is a rate.**
6. **This phenotype's own TMB is not recorded** in `CASE-BASELINE.md`; none is assumed here. TMB is assay-dependent (WGS 0.15–0.24 vs panel <10 mut/Mb are not interchangeable) and time-dependent.

**Claim register — Question 4**

| # | Claim | Tier | Confidence | Evidence in CIC-DUX4 specifically? |
|---|---|---|---|---|
| T1 | A verified, cohort-level numerical TMB for CIC-rearranged sarcoma is not in PMIDs 28346326, 36537582, 35178869 | Established-as-literature-fact (what the papers contain) | **0.85** (main text keyword-searched; supplements/figures not searched) | Yes — this is a statement about CIC cohorts |
| T2 | CIC-rearranged sarcoma has a qualitatively low TMB (n ≈ 5 + 11 + 4 + case reports) | Clinical-observational (small series) → **Mechanistic** | 0.75 | Yes (multiple platforms, no intervals) |
| T3 | CIC-rearranged sarcoma is as low as Ewing by WGS (≈0.15–0.24 mut/Mb) | **Theoretical** (Ewing proxy; no CIC WGS found) | 0.15 | **No** — P1 proxy |
| T4 | Ewing-family TMB is very low and rises with relapse/metastasis | Clinical-observational (n = 99–196 per series) | 0.85 | No — P1 |
| T5 | SNV-derived neoantigen supply constrains a personalised-neoantigen vaccine route in this phenotype class | **Mechanistic** | 0.60 | Indirect |
| T6 | Antigen *presentation* (MHC-I suppression via CIC::DUX4/P300/CBP) is a second, driver-contingent limit | Preclinical-Animal | 0.55 conditional on D1/D2 (≈0.42 combined posterior); **driver-contingent** | Yes, but only for the fusion |
| T7 | Pan-sarcoma: ≈ 4 % reach TMB ≥ 10 mut/Mb on panels | Clinical-observational (n = 7,494) | 0.9 as a statement about that cohort; **no CIC-specific inference** | No — Class 3 |

---

## 4. Class-level: COVID-19 mRNA vaccination during chemotherapy (Question 5)

**Kill criterion (stated before the findings):** a *chemotherapy–vaccine interaction* is claimed only where a study reports a PK/PD or toxicity endpoint in vaccinated vs matched unvaccinated chemotherapy recipients. **Immunogenicity data are not interaction data** and are reported separately. Nothing here is applied to any person's regimen or schedule (`SCOPE.md`); such questions belong with the treating oncologist and hospital pharmacist, who hold the medication list, organ function and cycle timing.

**Search run:** PubMed — COVID-19/BNT162b2/mRNA vaccine × chemotherapy × {sarcoma, paediatric, children, adolescent, solid tumour}; × {neutropenia, febrile neutropenia, adverse events, timing, concurrent}; × {drug metabolism, CYP450, CYP3A4, pharmacokinetic, drug interaction}; vaccination × treatment delay. **Not found:** any study of a vaccine effect on the **PK of cytotoxic drugs** (VDC/IE or otherwise); any sarcoma- or Ewing-specific vaccine-during-chemotherapy cohort (the only sarcoma item, OnCovid STS 38249336, is about COVID-19 outcomes). **Not searched:** CTCAE-level adverse-event registries, regulatory labels, manufacturer drug-interaction statements.

| Endpoint | Study (PMID), design | Result |
|---|---|---|
| **Toxicity** | NPC, 893 pts, propensity-matched, vaccinated before chemoradiotherapy (**40062735**) | Higher **neutropenia (p = 0.049)** and fatigue during induction chemotherapy and fatigue during RT after multiple-comparison adjustment; **no difference in 2-y OS/PFS/DMFS/LRRFS** |
| **Toxicity** | Real-practice, 136 on anticancer therapy, mRNA vaccines, counts before/after (**37848958**) | Significant **leukopenia after doses 1 and 2** in chemotherapy and chemo-immunotherapy recipients; treatment delay in 6.6 % (abstract truncated) |
| **Safety** | Single-centre retrospective, 210 pts, BNT162b2 (**35029223**) | Side effects 31 % (vs 27 % general public as quoted); **not associated with treatment type or timing** (p = 0.202; 0.653); 6 hospitalised, 4 died (causes not in abstract) |
| **Safety, paediatric** | 113 children/adolescents 5–19 y, 96 % had received cytotoxic chemotherapy, BNT162b2 (**40774663**) | Adverse events "generally mild to moderate… transient if serious (fever, mucositis, headache), and did not delay cancer treatment"; fever 12 % (doses 1–2), 15 % (dose 3) |
| **Safety, paediatric leukaemia** | PACIFIC phase 1/2, 61 patients + 15 siblings (**41507013**; NCT04969601) | No dose-limiting toxicity; humoral response 52 % vs 100 % in siblings at 2 months; T-cell response 80 % vs 100 % |
| **Immunogenicity** | Adults, solid tumours (**41080595**) | Anti-RBD and neutralising titres lower with chemotherapy, decline faster, boosters help less; reduced CD27 on spike-specific B cells |
| **Immunogenicity** | Children on chemotherapy, n = 20 vs 13 controls (**41727501**) | Seroconversion 55 % vs 92.3 % (p = 0.023); geometric-mean fold increase 6.69 vs 41.64 |
| **Immunogenicity** | Children with cancer (**40774663**) | NAb response 66 % after 2 doses, 80 % after 3; IFN-γ T-cell response 59 % → 74 % |
| **Immunogenicity design** | mRNA-1273 VOICE trial, solid tumours on chemo/immuno/chemo-immuno (**34767759**) | Non-inferiority design with 10 % margin; **results not read (abstract truncated before findings) — [VERIFY]** |
| **Pharmacology** | Review of vaccine–drug interactions (**37021389**) | Proposes that a hyper-inflammatory state *may* alter drug metabolism/PK; says clinical significance "not fully determined." **No cytotoxic-drug PK datum.** |
| **Safety meta** | 120 studies, 171,073 participants (**40472669**) | Overall incidence of serious adverse events "low" in children/adolescents, pregnant, autoimmune and cancer patients |

**Net class-level reading (Question 5):** (i) **No documented effect of mRNA vaccination on cytotoxic-drug pharmacokinetics** was found — absence of a test (no PK study exists in my searches), not a negative result. The only mechanistic route proposed is inflammation-mediated change in hepatic drug metabolism (37021389), **Theoretical** for this drug class. (ii) **Tolerability:** most cohorts show no excess serious events; two show transient haematological signals (neutropenia/leukopenia) whose causality is uncertain given chemotherapy's own marrow effect and no randomisation. (iii) **Immunogenicity is reduced under chemotherapy** (a statement about vaccine response, not about chemotherapy efficacy). (iv) Sarcoma-/Ewing-specific data: none. Tier: **Clinical-observational (non-randomised)**; confidence **0.6** that no large PK-type interaction exists, **0.35** on the haematological-signal causality.

---

## 5. Relevance flags

### For V2 (Compiler Protection / DNA integrity)
- **No documented relevant effect on genomic stability in vaccinated humans beyond a transient oxidative-stress/DSB marker rise with intact DSB-repair (35314351, n = 20).** Integration: unestablished in either direction for the vaccine; the only direct vaccine experiment is one cell line.
- **p53 / chemotherapy-response axis:** the only retrieved data suggesting interference with p53-dependent chemosensitivity are spike-from-DNA-vector cell-line experiments (38709242) — **Preclinical-Cell, exposure-mismatched, not a vaccine finding**; flag as a hypothesis for V2's DDR reasoning only (relevant because the Era-B DDR read is "sensing-competent, repair-limited / SLFN11-predicted", which is *not* p53-dependent — a point against importing it).
- **Transient vaccine-associated ROS** (35314351) is an additional, *mechanistic* reason V2's "antioxidant vs ROS-dependent chemotherapy" framing should be read with the host-inflammation layer; it is not a timing statement and **no antioxidant/timing recommendation follows**.
- No evidence the vaccine alters DNA-repair capacity in any tumour model; no sarcoma-line data.

### For V4 (Immune Watchdog) and neoantigen/vaccine design
- **Type I IFN/PD-L1 augmentation** (41125896) vs the DUX4–STAT1 ISG blockade and MHC-I suppression in CIC::DUX4 models (41299516, 37092726): the *immune-modulator* direction is relevant to V4; its transfer to a CIC::DUX4-driven vs phenocopy tumour is **driver-contingent**.
- m1Ψ +1 frameshifting (38057663 etc.) is a design consideration for any future BNT122-style CIC route: off-target peptides; mitigated by synonymous recoding.
- **TMB constraint (§3E) is the main output for the neoantigen-vaccine specialist.**

### Atypical-case note (fusion-unconfirmed phenotype)
- **Fusion-agnostic:** the low-TMB/limited-SNV-supply constraint; the integration/epidemiology statements; the class-level chemotherapy data.
- **Fusion-contingent (hold):** junction-peptide vaccines/TCR/CAR-T; the MHC-I/ISG-suppression arguments (apply only if the driver is CIC::DUX4-class: D1+D2 ≈ 0.42 per `CASE-BASELINE.md`, not independently re-derived here). The D4 phenocopy set (BCOR-altered, EWSR1-non-ETS) has **unsearched** TMB.

---

## 6. Forward Hypotheses (not yet in the literature; Theoretical/Mechanistic; not recommendations)

**[Forward Hypothesis] FH-1 — Antigen supply is the smaller limit; antigen presentation is the larger one (fusion-class dependent).**
*Statement:* in CIC-rearranged sarcoma the per-tumour count of HLA-predicted, expressed SNV neoepitopes is no higher than in Ewing sarcoma (supply-limited), **and** MHC-I surface expression, not supply, is what separates the CIC::DUX4 branch from fusion-negative round-cell tumours. *Mechanistic basis:* qualitative low TMB (27664537, 29901569, 35178869), Ewing WGS ~10 coding mutations (25223734), CIC::DUX4/P300/CBP MHC-I suppression (41299516), DUX4–STAT1 ISG blockade (37092726). *Test (in-silico, public data):* query AACR GENIE (the CIC-reclassified cases referenced in 37643131 exist there) and any open CIC WES/WGS, compute assay-matched TMB and predicted HLA-I binders per tumour for CIC vs Ewing vs BCOR-altered, reporting assay and n per branch (ADR-0029/0031). *Falsifier:* if the CIC-rearranged median non-synonymous SNV count is **not lower** than Ewing's (CIs overlapping) **or** exceeds 10 mut/Mb on a matched panel, the "thin-supply" premise fails; if MHC-I (HLA-A/B/C) expression in CIC::DUX4 lines is not lower than in Ewing lines in public RNA-seq, the presentation arm fails. *Why untested:* no CIC-rearranged cohort has deposited assay-matched TMB; ultra-rare. *Driver-contingent for the presentation arm only.*

**[Forward Hypothesis] FH-2 — Whether a vaccine-type type I IFN pulse reaches a CIC::DUX4 tumour cell depends on STAT1 availability, so tumour-intrinsic ISG induction discriminates D1/D2 from D4.**
*Statement:* because DUX4 binds STAT1 and blunts IFN**γ**-stimulated ISG induction (37092726), the same cells will show **blunted ISG/MHC-I induction when exposed to IFN-α/β** (the arm that the *Nature* 2025 vaccine mechanism relies on), whereas EWSR1-driven or BCOR-altered round-cell lines will not. *Mechanistic basis:* STAT1 is a shared effector of IFN-γ and IFN-α/β signalling; the type I extension is untested in the abstract I read. *Test (in vitro, class-level):* CIC::DUX4 vs Ewing vs BCOR lines ± recombinant IFN-α/β; read ISG panel + HLA-class-I surface; optionally conditioned medium from vaccine-stimulated PBMC. *Falsifier:* ISG/MHC-I induction in CIC::DUX4 lines ≥ Ewing lines at matched IFN dose ⇒ hypothesis rejected. *Note:* only 3 CIC::DUX4 lines exist in DepMap-type resources (ADR-0029): an n = 3 result is a **direction**. A driver-discriminating readout, **not** a clinical test and not a recommendation.

**[Forward Hypothesis] FH-3 — The vaccine–CIC-sarcoma risk question is undecidable with existing registries; the minimum registry size is computable.**
*Statement:* no existing national/regional cohort contains enough molecularly confirmed CIC-rearranged cases in the unexposed arm to exclude a < 2-fold risk difference. *Basis:* §1B rule-of-thumb RR ≈ 1 + 2.8/√E and a CIC rate that is a fraction of the ≈ 5 per million Ewing-class paediatric rate. *Test:* link NETSARC+-type molecularly-confirmed registries (36537582-type cohorts) to vaccination records and calculate E per arm. *Falsifier:* a registry with **≥ 30 expected** confirmed CIC-rearranged cases in the unexposed arm (⇒ detectable RR ≈ 1.5) and exposure dates already exists. *Why untested:* ICD-10 morphology codes do not isolate CIC-rearranged sarcoma and the unexposed arm is nearly empty after ≈ 90 % coverage.

---

## 7. What I could not establish (and red-team record — `docs/11`)

1. **No CIC-rearranged cohort-level numerical TMB** — not in the three named cohorts; no CIC WES/WGS found; GENIE/cBioPortal/dbGaP raw data **not searched**; panel/figure/supplement content of 35705558, 35705560, 40328759 **not read**.
2. **No evidence on TMB of the D4 phenocopy sub-entities** (BCOR::CCNB3, BCOR-altered, EWSR1-non-ETS) — not searched.
3. **Vaccine integration in humans:** untested, not refuted. Did **not** search preprint servers, regulatory nonclinical files, or EMBASE; the claims "no in-vivo/patient study found" mean *not found in PubMed with the queries listed*.
4. **Seoul-resident cohort** (the study behind the "increased incidence within a year" claim): primary paper **not retrieved or read** — only described second-hand in 42919412 and 41498242.
5. **No Denmark, Israel or US VSD cancer-incidence report was found**; **no sarcoma-, Ewing- or CIC-stratified vaccination study of any kind**; **no paediatric/young-adult sarcoma vaccination cohort**. The Pescara and Korea studies cannot see the phenotype (§1B).
6. **Contested items I could not adjudicate:** residual-DNA quantity (40913499 vs 41390528 vs 42599093); pancreatic-cancer retraction comment/reply (43173796/43173827 — stubs only); whether Zhang 2021's system used L1 overexpression.
7. Several claims rest on **abstracts** only (marked in the register): treat as `[VERIFY]` for load-bearing use. **No regulatory/trial status is asserted** (no `docs/09` registry checks were needed or run).

**Red-team pass (one pass, `sarcoma-pre-output-check` Part D).**
- *Load-bearing assumption:* that keyword-search of three PMC XML full texts is exhaustive for "TMB" in those cohorts. If a supplementary table holds TMB, T1 flips. → T1 confidence capped at 0.85 and labelled "main text only."
- *Disconfirmation searched as hard as support:* I searched for positive integration evidence, for high-TMB CIC cases, for a vaccine–cancer incidence *excess* (found: Pescara HR 1.23, Japan retracted paper, pancreatic single-centre, case series) and for a *protective* signal (Nature 2025 + validation). Excess signals are reported with their lag-reversal/retraction/confounding status, not discounted silently.
- *Alternative outside lane:* the vaccine as an **immune modulator** (type I IFN, PD-L1 up; macrophage training) is a V4/host-biology question, not oncogenic risk — flagged rather than forced into V2. A second out-of-lane item: **treatment- and stage-dependent TMB** (relapsed Ewing has higher TMB) is a reservoir/MRD-lane issue, not a vaccine issue.
- *Flip test:* if the CIC cohort-level TMB is ≥ 10 mut/Mb, T5/FH-1 flip → tagged **assay-contingent**; if the driver is D4 (BCOR/EWSR1-non-ETS) T6 does not apply → tagged **driver-contingent**.
- *Steer audit:* the brief's premise that the SV40/plasmid claim is non-peer-reviewed is **corrected above** (a peer-reviewed paper and a peer-reviewed counter exist); the brief steered *where to search*, not *what tier to assign*. No sentence addresses any individual.

---

## 8. PMID register (every PMID cited; none invented)

"Read abstract live" = the abstract text was returned by an NCBI record this session and read. "Full text" = PMC XML pulled and **keyword-searched** (not read cover to cover).

| PMID | Short ID | Read abstract live this session | Full text keyword-read |
|---|---|---|---|
| 28346326 | Antonescu 2017, CIC n=115 | yes | yes (PMC5468475) |
| 36537582 | Brahmi 2023, CIC n=79 | yes | yes (PMC10134374) |
| 35178869 | Connolly 2022, CIC n=18 | yes | yes (PMC9041083) |
| 27664537 | CIC-DUX4 targeted NGS 2016 | yes | yes (PMC5125884) |
| 29901569 | Renal CIC sarcomas 2018 | yes | no |
| 36591446 | CDS case, targeted NGS 2022 | yes | no |
| 40128305 | CDS + nivolumab/relatlimab 2025 | yes | yes (PMC11933392) |
| 41299516 | CIC::DUX4 mouse model, MHC-I 2025 | yes | no |
| 37092726 | DUX4–STAT1 ISG inhibition 2023 | yes | no |
| 25010205 | Brohl 2014 EFT | yes | no |
| 25223734 | Tirode 2014 Ewing WGS | yes | yes (PMC4264969) |
| 35079231 | Ewing mutational landscape 2021 | yes | no |
| 30602061 | Ewing mutation burden, cBioPortal 2019 | yes | no |
| 41880642 | SAR-GEN Italy WES 2026 | yes | no |
| 41166676 | TAS secondary alterations 2025 | yes | no |
| 42024840 | TAS serial panels 2026 | yes | no |
| 42531431 | MSI in sarcomas 2026 | yes | no |
| 35705558 | Clinical CGP sarcoma n=7,494 | yes | yes (PMC9200814) |
| 35705560 | MSK sarcoma n=2,138 | yes | yes (PMC9200818) |
| 37643131 | GENIE ultra-rare sarcomas | yes | yes (PMC11874058) |
| 40328759 | WES+RNA 1,340 sarcomas | yes | yes (PMC12055966) |
| 28069802 | Paediatric tumours 1,215 | yes | no |
| 38318504 | HLA/LOH paediatric solid tumours | yes | no |
| 36900411 | EWS fusion breakpoint peptides | yes | no |
| 34385178 | iPSC EWS/FLI1 CTL | yes | no |
| 34818552 | Paediatric immuno-transcriptomic/peptidomic | yes | no |
| 35723296 | Aldén 2022 Huh7 | yes | yes (PMC8946961) |
| 35723371 | Comment on Aldén | yes | yes (PMC9164063) |
| 35627104 | Retroposition opinion | yes | no |
| 40150872 | Poly-A / L1 opinion | yes | no |
| 33958444 | Zhang 2021 PNAS | yes | no |
| 34380018 | Smits 2021 Cell Rep | yes | no |
| 33980601 | Yan 2021 J Virol | yes | no |
| 34087261 | Adenovirus/mRNA integration review | yes | no |
| 34182569 | Germinal-centre persistence, Nature 2021 | yes | no |
| 35314351 | PBMC DNA damage after BNT162b2 | yes | no |
| 40913499 | Residual DNA/SV40, Autoimmunity 2025 | yes | no |
| 41390528 | Residual DNA, npj Vaccines 2025 | yes | no |
| 42599093 | Critique of 41390528 | yes | no |
| 41740458 | Narrative review, Vaccine 2026 | yes | no |
| 42919412 | Korea ITS | yes | no |
| 40881928 | Pescara cohort | yes | no |
| 38721172 | Japan ecological (retracted) | yes | no |
| 38933341 | Retraction notice | yes | yes (PMC11204115) |
| 40563656 | Pancreatic cancer, repeated vaccination | yes | no |
| 43173796 | Request for retraction (comment) | stub only — content **[VERIFY]** | no |
| 43173827 | Authors' reply | stub only — content **[VERIFY]** | no |
| 41498242 | Case-level systematic search, Oncotarget | yes | no |
| 37197108 | High-grade sarcoma case after Moderna | yes | no |
| 41822596 | DFSP case, CoronaVac | yes | no |
| 41954969 | ALL/LBL case + review | yes | no |
| 39511741 | Childhood cancer case-control | yes | no |
| 41125896 | mRNA vaccines sensitise to ICB, Nature 2025 | yes | no |
| 41690454 | Clalit validation, 4,407 | yes | no |
| 38249336 | OnCovid STS | yes | no |
| 42967889 | Dutch Ewing/Ewing-like incidence | yes | no |
| 35730520 | CIC-DUX4 sarcomas review | yes | no |
| 36791667 | GRACefUl URCS | yes | no |
| 38057663 | Mulroney 2024 +1 frameshifting | yes | no |
| 39284850 | m1Ψ decoding fidelity | yes | no |
| 42805987 | m1Ψ recoding mechanism | yes | no |
| 42594282 | Codon optimisation / alt-frame stops | yes | no |
| 35436552 | Seneff 2022 hypothesis | yes | no |
| 40133533 | Epigenetic memory, macrophages | yes | no |
| 38709242 | Spike-from-DNA, p53 | yes (abstract truncated) | no |
| 41498241 | HPV E6 / spike hypothesis | yes | no |
| 38234925 | Multi-hit hypothesis essay | yes (abstract truncated) | no |
| 40062735 | NPC vaccination and chemoRT toxicity | yes | no |
| 37848958 | Haematic crasis after vaccination | yes (abstract truncated) | no |
| 35029223 | BNT162b2 safety, 210 cancer pts | yes | no |
| 40774663 | Children with cancer immune response | yes | no |
| 41507013 | PACIFIC leukaemia trial | yes | no |
| 41080595 | Chemo impact on vaccine response | yes | no |
| 41727501 | Children on chemo, seroresponse | yes | no |
| 34767759 | VOICE mRNA-1273 | yes (design only; results truncated) | no |
| 40472669 | Safety meta-analysis | yes | no |
| 37021389 | Vaccine–drug interaction review | yes | no |

*Grounding:* `v7/oncogenic-risk-grounding.tsv` (OpenMed NER, team `mrna-oncogenic-risk`, exit 0). *Not medical advice; not a testing or treatment recommendation; no statement about any individual.*
