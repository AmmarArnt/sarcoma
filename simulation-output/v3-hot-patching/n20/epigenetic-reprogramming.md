# V3 — Epigenetic Therapy Specialist — night 20 (2026-12-30, second run of the day)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or
> treatment recommendation.** `SCOPE.md` is normative: the unit of analysis is a **disease phenotype, not a
> person**. Nothing here assesses any individual's regimen, gives a dose, or tells anyone to start, stop,
> delay, substitute, sequence or time any therapy.

**Role:** Epigenetic Therapy Specialist, V3 (Hot Patching). **Extends, does not regenerate,**
`simulation-output/v3-hot-patching/v3-summary-v7.md` §1, §3, §4, §5 (night 17) and the night-17 specialist file
`v7/epigenetic-reprogramming.md`. **No existing artifact was edited.**
**Era:** B. **Driver:** unresolved — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs overlapping
(Sim 13). D1 is not reported as leading; "not CIC-DUX4" is not written anywhere. No P0 anchor
(`CASE-BASELINE.md` §5a).

**Written INCREMENTALLY.** This header and plan were on disk before any live query ran; each section below is
appended as it lands. A stop signal may truncate the file — the **Status table** is updated as sections land.

**One-line summary.** What is new since night 17 for V3's epigenetic lever: (1) the V3→V4 MHC-I **trade-off**
section, with the **branch problem**; (2) live re-verification of the EZH2i / p300-CBPi trial registry
position; (3) new epigenetic-therapy literature in round-cell / CIC / Ewing sarcoma; (4) whether any epigenetic
lever bears on the **WEE1 / G2-M-checkpoint axis** (PMID 40760094). **Deliberately excludes:** re-running Sims
44/45/46/47/49, re-reading GSE60740, any repository list for the dead-end chromatin leg of
`L-D1-MHCI-chromatin`, any dosing, any statement about any person's regimen.

**Confidence (whole file): MEDIUM-LOW.** Registry and regulator reads are first-hand on 2026-12-30 (high); the
literature items are abstract-level except one full text (PMC12202856); **no lead has the multi-night bar and
nothing here is `OWNER-READY`.** The phenotype-lens table (§5) is mostly `UNEXAMINED`/`UNSUPPORTED`, which is the
finding. **Evidence in CIC-DUX4 specifically: none direct for any epigenetic lever tested here** except the
WEE1 dependence (35315355) and the CDK2/CDK9 and UBE3A papers, all `fusion-confirmed only`.

## MHC-I Upregulation Candidates  *(V3 → V4 bridge — TOP SECTION, mandatory; for the V4 lead and the orchestrator)*

### 1.0 The headline is a TRADE-OFF, not a win — carry this wording, and do not reproduce `protocol-v4`'s framing

> **The V3 → V4 bridge is a TRADE-OFF, not a win.** Raising ***HLA-B*** **removes a missing-self signal.** The
> ***ULBP*** **cluster is also PRC2-marked and also rises** under EZH2 inhibition (***ULBP1* +0.71 / +0.50,
> *ULBP2* +1.03, *ULBP3* +0.36 / +1.18**), **as does *HLA-E*, the NKG2A brake** (**+0.65** in RDES). **EZH2
> inhibition does not "make the tumour visible": it RE-ROUTES the kill mechanism from NK missing-self toward
> CD8 / NKG2D while partly arming the NKG2A brake.** **Which arm dominates is UNKNOWN and UNMEASURED.**
> **Confidence 0.70 that the *direction* of the trade-off is real. NO confidence is offered on the net.**
> *[`protocol-v5.md` §5 item 3; Sim 17 §4f; `v3-summary-v7.md` §1.0, §4]*

**Provenance, as ADR-0029/0031/0033 require (not re-derived tonight — carried):** transcript-level, **two Ewing
lines (RDES, SKES1), one night** (`L-V34-HLAB-fn`, night 5, series GSE285015) → **Ewing / P1, `n_lines` = 2;
`n_patients` not established in this lane** (the two lines' patients of origin were not checked). There is **no
CIC-DUX4 line, tumour or perturbation in this EZH2i measurement at all**, and **the CIC-DUX4 branch has `n = 0` in
the CRISPR matrix**, so no CRISPR-derived number in this section is anything but an Ewing-proxy P1 number.
**Surface peptide–MHC-I has never been measured in this tumour class** (`L-V4-IMMUNOPEPTIDOME`, `NOT RUN`, not
runnable in silico).

### 1.1 The branch problem — on D1 (CIC-DUX4) an EZH2 inhibitor may be the WRONG TOOL

On the **D1 (CIC-DUX4) branch** class-I promoters look **competent**, not silenced (`L-D1-MHCI-chromatin`,
**0.55, `CORROBORATED` nights 6 and 9, explicitly NOT promoted**), while the module is transcriptionally **low**
(`L-D1-MHCI`, 0.90). If that holds, **the lever on that branch is a transactivator, not chromatin — and an EZH2
inhibitor is the wrong tool on the branch carrying one of the two joint-highest posteriors** (D1 0.311 ≈ D4
0.306; **neither is leading**). Night 17's Sim 44 Arm D (`IB120` shRNA, **n = 4 vs 2, no p-value, array, one
line, a direction**) put the transactivator reading back in play **and contested** (`NLRC5` +2.6050, `HLA-B`
+0.0379; contested against Sim 34's `K-34-C1` fire) — see `v3-summary-v7.md` §1.3; **not re-read tonight**.

⚠ **Its chromatin leg is a VERIFIED DEAD END on current public data (night 8; `L-D1-GEO-EXHAUSTED`).** **This
file lists NO repositories for it and proposes no further search on that axis.** *(ADR-0026 phrasing, as
carried: the repressive-mark series was not found in the places searched on nights 8 and 14; this is a claim
about those searches, not about the world.)*

### 1.2 What this specialist adds tonight to the bridge (and what it does not)

| Item | Result | Effect on the bridge |
|---|---|---|
| New MHC-I measurement for any lever | **None.** No new MHC-I / HLA datum in Ewing, CIC or round-cell sarcoma was found by the searches in §3 | **The sign of the net is unchanged and still unmeasurable here.** |
| HDAC inhibitors (the class the bridge also leans on) | **40478628** (Cancer Res Commun 2025, Ewing lines, **full text read**): HDACi reduce RRM1/RRM2/CHK1/**WEE1** protein, the pre-replication complex (MCM2-7, CDT1) and **BRD4** — **the full text (PMC12202856, 73,390 characters of tag-stripped text) contains `MHC` ×0, `HLA` ×0, `B2M` ×0, `interferon` ×0, `NK cell` ×0** (the two "class I" hits are HDAC class I) | **HDACi's MHC-I effect in round-cell sarcoma stays `UNEXAMINED`** — what HDACi demonstrably do in Ewing cells is a **replication-stress** effect, not an antigen-presentation one |
| EZH2i access path | **F5** — see §2: the registry now shows Ipsen terminating all active tazemetostat trials (NCT05023655, `whyStopped` text recorded verbatim) | The bridge's **primary lever has no open access route**; this is a *feasibility* fact (R4), not evidence against the mechanism |
| Class-level hazard | **PMID 42599162** (*Mechanistic*, perspective): hematologic second primary malignancy **5.7% vs none** in SYMPHONY-1, argued **on-target EZH2 biology** | **Conditions the whole EZH2i line independently of the bridge's scientific problems**; confidence class-level rather than molecule-specific **0.45** (carried) |

**Phenotype lens on the EZH2i → MHC-I bridge as a whole: `UNEXAMINED` for ifosfamide-class cytotoxicity** (no
EZH2i × ifosfamide/cyclophosphamide datum in Ewing/CIC/round-cell was found by search L1/L5, §5) — **but see §5:
the lens table gives each lever its own call; this one is the call for the bridge itself, and it is not
`UNTOUCHED`.** Nothing in the NK-ligand re-routing argument is a documented PK/PD interaction with an
alkylator.

### 1.3 Candidate-by-candidate delta

The full night-17 candidate table is `v7/epigenetic-reprogramming.md` "Candidate table" (IFN-γ input · EZH2i ·
p300/CBPi · HDACi · DNMTi · BETi · dietary) and is **not regenerated**. Its calls change tonight only as
follows (everything else carries): **HDACi** — alkylator call refined in §5 (direction **not uniform**);
**p300/CBPi** — `NCT03568656` now **has posted results** (§2) and a **HAT-vs-bromodomain** transfer gap remains
(`L-V3-IP300W-DOMAIN-MISMATCH`, 0.85): **all CIC-DUX4 evidence for p300/CBP used HAT-directed tools while
inobrodib is a bromodomain inhibitor**; **EZH2i** — F-band unchanged **F5**, registry reinforces it.

---

## Status table (updated as sections land)

| § | Section | Status |
|---|---|---|
| 1 | `MHC-I Upregulation Candidates` (trade-off + branch problem) — **top, mandatory** | **FINISHED** |
| 2 | Live trial-registry re-verification (ClinicalTrials.gov v2, 2026-12-30) | **FINISHED** |
| 3 | New epigenetic-therapy evidence in round-cell / CIC / Ewing since night 17 | **FINISHED** |
| 4 | Epigenetic levers × WEE1 / G2-M checkpoint / replication stress | **FINISHED** |
| 5 | Phenotype lens — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED table | **FINISHED** |
| 6 | Forward Hypotheses (≥2, explicit falsifiers) | **FINISHED** |
| 7 | What I could not establish | **FINISHED** |
| 8 | PROPOSED REGISTER ROWS | **FINISHED** |
| — | Grounding (`openmed_ner.py --team v3-epigenetic`) → `n20/epigenetic-grounding.tsv` | **FINISHED** |

## Plan

1. Read SCOPE / baseline / v7 §1,3,4,5 / protocol-v5 / register — **done** before this file was created.
2. Re-verify live, by `curl` to `clinicaltrials.gov/api/v2/studies/<NCT>` (never the MCP): NCT04068597,
   NCT03568656, NCT06403436, valemetostat studies, and a condition-level sweep for any EZH2i / p300-CBPi / BETi
   study registering a sarcoma condition. **`whyStopped` null is null** (ADR-0013).
3. Search PubMed (E-utilities, fetched this session via `scripts/pubmed_fetch.py`) for epigenetic therapy in
   Ewing / CIC-rearranged / round-cell sarcoma since night 17; every PMID reported must have been fetched
   tonight; abstract-sourced claims stay `[VERIFY]`.
4. Search for epigenetic-lever × WEE1 / replication-stress combinations; if nothing: `UNEXAMINED` or a named
   failed search phrased as a claim about the search (ADR-0026).
5. Apply the phenotype lens to every lead advanced (**BLUNT / PROTECT / UNTOUCHED / UNEXAMINED / UNSUPPORTED**,
   with a confidence).
6. `sarcoma-pre-output-check`, grounding, then finalise.

**Method declarations (ADR-0030).** No new quantitative computation is run by this specialist; every number
quoted from Sims 17/34/44 etc. is **carried**, with its provenance (assay, `n_lines`, `n_patients`) stated where
it is used. Registry fields are reported exactly as the API returns them.

---

## 2. Perishable status — re-verified LIVE 2026-12-30 (never carried from night 17)

**Method.** `curl` to `https://clinicaltrials.gov/api/v2/studies/<NCT>` and to the `studies?query.*` list
endpoint, run from this session between ~05:27 and ~05:40 UTC on **2026-12-30**; the Federal Register read is
`federalregister.gov/api/v1/documents/2026-12367.json` (HTTP 200, 05:30 UTC) and openFDA `drug/label.json`
(HTTP 200). **No MCP connector and no `search_by_eligibility` was used.** Eligibility text was read **only** to
say which disease/subtype a study enrols. **`whyStopped` null is reported as null — no stop reason is inferred
(ADR-0013).** A re-read of the same registry on a later date is a **status refresh, not an independent night.**

### 2.1 The p300/CBP studies named in the dispatch, and TT125-802

| NCT | Agent (class) | `overallStatus` **2026-12-30** | `lastUpdatePostDate` (submit) | `whyStopped` | Phase · enrolment | Sarcoma condition? | **F** | **R** | Change vs night 17 (12-28) |
|---|---|---|---|---|---|---|---|---|---|
| **NCT04068597** | inobrodib / CCS1477 (p300/CBP **bromodomain**), haem. malignancies | **RECRUITING** | **2026-12-28** (2026-12-23) | **null** | P1/P2 · 250 ESTIMATED; primary completion **2027-03-31 ESTIMATED** | **No.** Conditions: haematological malignancy, AML, NHL, MM, higher-risk MDS, PTCL; the string `sarcoma` occurs **0×** in the whole record | **F4 for this phenotype** (programme alive, **no solid-tumour or sarcoma access route**) | **R0** for sarcoma | Status unchanged; **record re-submitted 2026-12-23 / posted 2026-12-28** (night 17 recorded post-date 2026-06-19) — **what changed in the record was not read** |
| **NCT03568656** | CCS1477, advanced tumours (mCRPC, breast, NSCLC, solid) | **COMPLETED** (primary completion = completion **2025-07-06 ACTUAL**) | **2026-09-25** (2026-09-01) | **null** | P1/P2 · **219 ACTUAL** | **No.** `sarcoma` occurs **0×** in the whole record **including the results section** | **F4** | **Not R1; not assignable to R2** (results exist but **efficacy was not extracted tonight**) | ⚠ **`hasResults` = True — first results posted 2026-09-25** (`resultsFirstSubmitDate` 2026-07-15). **Night 17 reported this study as "completed" without noting a results module exists.** Sections present: participant flow, baseline, outcome measures, adverse events. **Not read for efficacy — `UNEXAMINED`** |
| **NCT06403436** | TT125-802 (p300/CBP **bromodomain** inhibitor — registry keyword *"Bromodomain inhibitor"*) | **COMPLETED** (primary completion = completion **2026-06-30 ACTUAL**) | **2026-07-07** (2026-07-06) | **null** | **P1 only** · **45 ACTUAL** | **No.** Conditions: advanced/adult solid tumour, cancer, NSCLC, EGFR, KRAS G12C, squamous cell lung cancer; `sarcoma` **0×** | **F4** | **R0** — completed, no results posted (`hasResults` False) | **Re-read; unchanged since night 17** (COMPLETED, n = 45, Phase 1, last update submitted 2026-07-06 — **now confirmed on 2026-12-30**, not carried) |

**What is NEW on the inobrodib side:** the intervention-name search returns **two further studies** that night 17
did not list — **NCT07772024** (inobrodib + pomalidomide + dexamethasone vs standard available therapy,
**RECRUITING**, updated 2026-12-28) and **NCT07096778** (inobrodib + pomalidomide + dexamethasone, relapsed/refractory
multiple myeloma, **RECRUITING**, updated 2026-09-21). **Both haematological. Neither registers a sarcoma
condition.** *(Only list-level fields were read for these two; their eligibility text was not read.)*
**The p300/CBP arm's band stays F4 for this phenotype and its attrition reason stays "not R1"** — a *feasibility*
fact, not an evidentiary one (`L-V3-P300-FEASIBILITY-CLOSED`, which this refresh does **not** independently
re-corroborate — same source, same method, same provider).

> ⚠ **The transfer gap that bears here (`L-V3-IP300W-DOMAIN-MISMATCH`, 0.85):** **all CIC-DUX4 evidence for the
> p300/CBP target used HAT-directed tools** (iP300w — PMID 40093518 states the **HAT domain**; BT-O2C; A-485)
> **while inobrodib and TT125-802 are BROMODOMAIN inhibitors.** Sim 34 calls iP300w a bromodomain inhibitor;
> that is wrong against PMID 40093518. **No registered p300/CBP study enrols a sarcoma, so the gap is
> currently academic for access and live for inference.**

### 2.2 EZH2 inhibitors — tazemetostat and valemetostat

**Tazemetostat — primary regulator record, re-read 2026-12-30.**
- **Federal Register document 2026-12367**, type **Notice**, **publication date 2026-06-22**, **91 FR 37120**
  (pp. 37120–37121), title *"Epizyme, Inc.; Withdrawal of Approval of New Drug Application for TAZVERIK
  (Tazemetostat) Tablet, 200 Milligrams"*. **The API's `dates` field reads, verbatim: *"Approval is withdrawn as
  of June 22, 2026."*** — **this closes the one block night 17 named (the verbatim sentence was carried on a
  prior session's authority after five HTTP 429s); it is now read first-hand** from the Federal Register's own
  JSON front end. (The record's `effective_on` metadata field is `null`; the effective date is carried in the
  `dates` text, not that field.) The FR abstract states Epizyme *"voluntarily requested withdrawal of its NDA and
  has waived the expedited withdrawal procedures."* **FDA approval of NDA 211723, all three indications,
  withdrawn effective 2026-06-22** — the lead's position, **confirmed**. *(Docket FDA-2026-N-6402, as returned.)*
- ⚠ **openFDA STILL LAGS, as of 2026-12-30.** `drug/label.json` (generic_name `tazemetostat`) returns a label
  with `effective_time` **20260429**, `version` **9**, indications text *"TAZVERIK is a methyltransferase
  inhibitor indicated for the treatment of: Adults and pediatric patients aged 16 years and older with
  met…"* — i.e. it **still serves a label for a product whose approval was withdrawn 2026-06-22**; the endpoint's
  `meta.last_updated` is 2026-12-29. **An openFDA-only check misses this withdrawal entirely.**
- `2026-03-09` is **Ipsen's market-withdrawal ANNOUNCEMENT** (a company action) — **not** the approval-withdrawal
  date; **"worldwide" is dropped** (HUTCHMED and Eisai acted separately — carried).
- **EU: `[VERIFY]` — not re-verified tonight.** *"No EU marketing authorisation has ever existed; there was never
  an EU sarcoma orphan designation to withdraw"* is carried from the lead's read of the EU Community Register on
  2026-12-27; **this specialist did not query EMA / the Community Register.**
- **F: F5-US / F5-EU** (v7's band, carried). *(Flag for the orchestrator: the feasibility layer's own wording
  defines **F4 = "discontinued / withdrawn / on hold"**; v7 scored the closed off-label route as F5. The two should
  be reconciled; the substantive fact — no access route — is not in doubt.)* **R: R4 (regulatory), with a
  qualifier the usual R4 gloss misses** — see the safety row below.

**Tazemetostat studies registering a sarcoma/Ewing condition — status census, 2026-12-30** (list query on
`query.intr=tazemetostat`, 61 studies total; 11 register a sarcoma/Ewing condition): **COMPLETED 5 ·
ACTIVE_NOT_RECRUITING 2 · NO_LONGER_AVAILABLE 2 · TERMINATED 2 · RECRUITING 0.** **No tazemetostat study that
registers a sarcoma condition is recruiting.**

| NCT | Title (short) | Status · `lastUpdatePostDate` | `whyStopped` (registered text, verbatim) | Sarcoma condition(s) as registered |
|---|---|---|---|---|
| **NCT05023655** | Phase II tazemetostat, solid tumours with **ARID1A** mutation | **TERMINATED** · **2026-12-10** | *"Ipsen has discontinued all active tazemetostat clinical trials and expanded access programs due to the emergence of a clinically unfavorable benefit risk profile for tazemetostat in combination with lenalidomide and rituximab."* | Solid tumour, ARID1A mutation — **eligibility excludes epithelioid sarcoma**; no round-cell condition |
| **NCT02875548** | Long-term safety, tazemetostat | **TERMINATED** · 2026-10-28 | *"Sponsor decision; no additional participant enrollment was anticipated."* | Synovial sarcoma, epithelioid sarcoma |
| **NCT04204941** | Tazemetostat + doxorubicin, frontline advanced STS/ES | **TERMINATED** · 2026-01-07 | *"…Due to unfeasibility and the resulting inability to meet the required enrolment targets. No safety concerns"* (as registered) | Advanced STS; advanced epithelioid sarcoma |
| **NCT03213665** | **Pediatric MATCH** tazemetostat arm (APEC1621C) — EZH2 / SMARCB1 / SMARCA4-**mutation**-selected | **COMPLETED** · 2026-04-13 · **n = 20 ACTUAL · results posted** | null | Registers **Ewing sarcoma/PNET, recurrent Ewing sarcoma**, recurrent osteosarcoma, RMS, STS …; **enrolment was gated by an actionable mutation**, and **the results section contains `Ewing` ×0 and `sarcoma` ×0**, so **no Ewing-specific result can be read from the registry** |
| **NCT03155620** | Pediatric MATCH **screening** trial | **ACTIVE_NOT_RECRUITING** · 2026-11-24 · n = 1,377 ACTUAL | null | Recurrent/refractory Ewing sarcoma among many — a *screening* record, not a tazemetostat study |
| NCT05407441 · NCT04917042 | tazemetostat + nivolumab/ipilimumab (INI1-neg/SMARCA4-def; epithelioid) · tazemetostat in MPNST | ACTIVE_NOT_RECRUITING (2026-04-13 · 2026-06-04) | null | Epithelioid sarcoma · (MPNST — no sarcoma string in conditions list) |
| NCT03874455 · NCT04225429 | tazemetostat **expanded-access** programmes (solid tumours · epithelioid sarcoma) | **NO_LONGER_AVAILABLE** · 2026-07-02 | null | Epithelioid, spindle-cell, thoracic, myxoid spindle-cell sarcoma, chondrosarcoma, synovial sarcoma |

⚠ **A tension the registry text creates and this file does not resolve.** The sponsor's registered reason
attributes the benefit-risk problem to the **combination with lenalidomide and rituximab**; **PMID 42599162**
(`Mechanistic`, a *perspective*, abstract read live on night 17) **argues the myeloid second-primary risk is
on-target EZH2 biology — a class-level concern.** Both statements are in the record; **neither is trial data on
the point at issue.** **Confidence that the risk is class-level rather than molecule- or combination-specific:
0.45 (carried, unchanged; no second-molecule confirmation exists).** Practical consequence for the R-reason:
**R4, and it is NOT cleanly "biology-silent"** — the R4 gloss that a combination-driven signal "leaves the
mechanism intact" is a statement about *efficacy*; it does **not** dispose of a *safety* argument that is
on-target.

**Valemetostat (EZH1/2).** Intervention search: **16 studies.** **None registers a sarcoma condition.** The
nearest is **NCT07303387** (Gustave Roussy, Phase 2, n = 900 ESTIMATED, **RECRUITING**, updated 2026-04-21,
`whyStopped` null): conditions *Solid Tumor Malignancies · Clear Cell Endometrial Carcinoma · Ovarian Cancer*;
**eligibility text contains no `sarcoma`, `Ewing`, `CIC` or `round-cell` string** — a "selected solid tumours"
label that, on what was read, does not enrol this phenotype. **NCT07862465** is a valemetostat *medical access
program* (**AVAILABLE**, updated 2026-12-03) for **PTCL / ATLL / ALCL / nodal TFH lymphoma — haematological.**
**F3 for the molecule** (clinical-stage elsewhere; **no sarcoma route**), **R0**. *Whether valemetostat is
approved anywhere is `[VERIFY]` — not checked tonight.* **The SYMPHONY-1 / class-level concern applies to an
EZH1/2 dual inhibitor at least as much as to an EZH2-selective one, as far as the argument goes (it is about
EZH2 function) — but no valemetostat-specific myeloid-SPM datum was located; stated as a gap, not a finding.**

### 2.3 Everything else registering a SARCOMA condition and an epigenetic / transcriptional mechanism

A **condition-restricted** sweep (`query.cond=sarcoma OR Ewing` × a list of HDAC, DNMT, LSD1, BET, EZH2 and
transcriptional-CDK agent names; 50 + 4 + 8 + 3 hits read) gives the sarcoma-registered, **currently open or
unknown-status** rows below. **A claim about this search, not about the world (ADR-0026):** *the named agents
returned no **recruiting** study that registers a CIC-rearranged condition (the only CIC-rearranged condition
among them is BTX-A51's, and that study is not accruing); no p300/CBP
inhibitor returned **any** sarcoma-registered study (`query.intr` p300/CBP/EP300/CREBBP × `query.cond` sarcoma →
**0 results**).*

| NCT | Agent (mechanism) | Status · posted | `whyStopped` | Phase · n | What it enrols (conditions / eligibility as read) | F · R |
|---|---|---|---|---|---|---|
| **NCT05253131** | **ZEN-3694** (BET inhibitor) + selumetinib ± durvalumab | **RECRUITING** · 2026-08-24 (started 2026-08-04) | null | P2 (registry) · 41 EST | Conditions MPNST, NF1, **Sarcoma**; eligibility lists **"Ewing or Ewing-like sarcoma"**; the registry summary says phase 1 is open to all refractory sarcomas and **phase 2 is NF1-MPNST**. *(Carried caution, not new: the MEK-inhibitor partner runs against PMID 32788348 — MAPK-ERK activation degrades CIC-DUX4 — `v7/clinical-experimental.md` item 8.)* | **F2** · R0 |
| **NCT06414434** | **BTX-A51** (a transcription-regulating multi-kinase inhibitor — mechanism **`[VERIFY]`**, from background knowledge, **not read tonight**) | **ACTIVE_NOT_RECRUITING** · 2026-07-01 | null | P1 · 24 EST (investigator-sponsored) | **Liposarcoma (MDM2-amplified subtypes) or CIC-rearranged sarcoma** — **the only registered study that names a CIC-rearranged condition AND an epigenetic/transcriptional mechanism**; **not accruing** | **F3** (closed to accrual) · R0 |
| **NCT04308330** | **vorinostat** (HDACi) **+ vincristine, irinotecan, temozolomide** | **RECRUITING** · 2026-04-15 | null | P1 · 30 EST; primary completion **2026-12-31 ESTIMATED** | Conditions **Ewing sarcoma**, rhabdomyosarcoma, Wilms, neuroblastoma, hepatoblastoma, germ-cell; relapsed/refractory paediatric solid tumours; eligibility text has no sarcoma string. **An HDACi on a temozolomide (methylating-alkylator) backbone — no result posted** | **F2** · R0 |
| NCT07944105 | **ZEN003694** + radiation (abscopal) | **NOT_YET_RECRUITING** · 2026-11-18 (start 2027-05-31 EST) | null | P1/P2 · 57 EST | **UPS / myxofibrosarcoma only** — **does not enrol round-cell sarcoma** | F3 · R0 |
| NCT07888114 | **entinostat** (HDACi) + VAC/VTC chemotherapy | **RECRUITING** · 2026-10-22 | null | P1 · 16 EST (Beijing Tongren) | Soft-tissue sarcoma **restricted by eligibility to PAX3/PAX7–FOXO1 fusion-positive** (alveolar RMS) — **does not enrol this phenotype** | F3 (geography-gated) · R0 |
| NCT03600649 / NCT05266196 | **seclidemstat** (LSD1) ± cyclophosphamide + topotecan; its rollover | **UNKNOWN** · last post 2023-11-21 / 2023-08-01 | null | P1 · 50 EST / 10 | Relapsed/refractory **Ewing** and Ewing-related sarcomas (Ewing combination cohort) | **F3–F4, status stale** · **R: not assignable** (registry-stale, not a stop) |
| NCT03514407 | **INCB059872** (LSD1i) | **TERMINATED** · 2025-10-21 | *"Strategic Business Decision"* | P1 · 25 ACTUAL | Relapsed Ewing sarcoma | **F4 · R5** (biology-silent) |

**Adjacent, not epigenetic, passed to the lead for the WEE1 lane:** **NCT04833582** (azenosertib + gemcitabine,
**osteosarcoma**, COMPLETED, 2026-04-03), **NCT02095132** (adavosertib + irinotecan, relapsed/refractory
**rhabdomyosarcoma**, COMPLETED, 2023-09-26), and **NCT06820957** (COG: **regorafenib** with VDC/IE-backbone in
newly diagnosed **metastatic** Ewing / round-cell incl. **CIC-rearranged** / BCOR — **TERMINATED, `whyStopped`
"Drug supply issues", 2 ACTUAL enrolled**, posted 2026-10-05; **a feasibility fact, no biology**). No WEE1
inhibitor study registers a CIC-rearranged condition (search `WEE1 OR adavosertib OR azenosertib OR ZN-c3` ×
`sarcoma` → 2 studies, both above).

---

## 3. New epigenetic-therapy evidence in round-cell / CIC-rearranged / Ewing sarcoma since night 17

**Every PMID below was fetched from NCBI E-utilities in this session by `scripts/pubmed_fetch.py` (or
`esummary`) on 2026-12-30.** Abstract-sourced claims are `[VERIFY]`; the one full text read is stated.

### 3.0 The honest headline: nothing new has been *published* since night 17 in this lane

- **Search A (strict, "since night 17").** `(Ewing OR "round cell" OR CIC-DUX4 OR CIC::DUX4 OR CIC-rearranged OR
  EWS::FLI1 OR EWSR1 OR CIC::NUTM1 OR sarcoma)[tiab] AND (epigenetic* OR EZH2 OR HDAC OR histone OR chromatin OR
  bromodomain OR BRD4 OR p300 OR methyltransferase OR WEE1)[tiab]`, **`[edat]` 2026-12-27 → 2026-12-31 → exactly 1
  record: PMID 43246215** (UBE3A as a CIC::DUX4 coactivator, *Front Oncol*, e-pub 2026-12-11), which **V1's night-18
  lane already read in full text** (`v1-rate-limiting/n18/compound-pharmacology.md`). **No new epigenetic-therapy
  paper was indexed in the window.** *This is a claim about the search and its `[edat]` lag, not about the world.*
- **Search B (December).** A wider Ewing/round-cell/CIC/EWSR1 query on `[edat]` December 2026 returned **58
  records**; scanned for 23 epigenetic/chromatin/replication-stress keywords in title+abstract, **only 43246215
  matched.** Non-epigenetic but pointer-worthy for the lead: **PMID 43180030** (*Crit Rev Oncol Hematol*, 2026-12-12,
  *"CHK1-targeted therapies in bone and soft tissue sarcomas"*, a review) — **title-level only, not read** — for the
  WEE1 / checkpoint lane.
- **Search C (since June, epigenetic therapy × round-cell family).** `(Ewing OR round-cell OR CIC-DUX4 OR
  CIC-rearranged …) AND (EZH2 OR tazemetostat OR HDAC OR BET OR BRD4 OR p300 OR CBP OR LSD1 OR epigenetic OR DNMT OR
  decitabine …)`, `[dp]` 2026-06 → 2026-12: **14 records.** **6** were already cited somewhere in V3 / register /
  protocol files by PMID string (UBE3A 43246215, GD2 + chromatin-directed inhibitors 42962070, HDAC8/STAG2 42677456,
  tazemetostat-GD2 42539056, the Ewing targeted-therapy review 41957177, and one irrelevant pDC-AML hit). **8** were
  not: **3 are therapeutically relevant (§3.1)** and **5 are not** (two EWSR1-fusion pathology/methylation case
  reports, a yeast model of EWS::FLI1 regulation, a stem-cell/paediatric-cancer review, a spatial-proteomics
  methods paper) — **read at title level only; no therapeutic claim**. *(The CIC-restricted search D added 42972022,
  CDK2 + CDK9, already in the register.)*

### 3.1 Three items new to V3's catalog (published Aug–Nov 2026; **not** since night 17)

| PMID | What it reports (abstract-level, `[VERIFY]`) | Tier | Branch · Directness · `n` | Fusion tag | Alkylator call |
|---|---|---|---|---|---|
| **42675859** (*Mol Ther* 2026; e-pub 2026-08-31, issue 2026-11-04) | **dCas9–KRAB ribonucleoprotein, delivered by a non-viral guanidino-functionalised PAMAM polymer, silences *EWSR1-FLI1*** in **cell-line xenografts and in Ewing patient-derived xenografts**, with "potent anti-tumor effects" — an **epigenetic-editing** construct, i.e. **repression by H3K9me3 deposition rather than DNA cleavage**. The authors position it as a delivery advance ("could be adapted for the repression of any oncogene") | `Preclinical-Animal` (CDX + PDX; the abstract gives no `n`) | **Ewing, EWS::FLI1 — P1.** **No CIC-DUX4 or CIC-class line** | **fusion-confirmed only** — it targets the *EWSR1-FLI1* locus; **nothing in the abstract transfers to a fusion-negative or CIC-class tumour** | **UNEXAMINED** — no chemotherapy arm is described |
| **42828699** (*J Cancer Res Clin Oncol* 2026-10-03) | In the **DSRCT line JN-DSRCT-1** (EWSR1::WT1 confirmed by FISH; complex aneuploidy), **HDAC inhibitors (entinostat, vorinostat) and nutlin-3 triggered robust caspase-dependent intrinsic apoptosis with p21/PUMA/NOXA induction**; mithramycin was highly cytotoxic; imatinib ineffective. The authors' panel was **deliberately "non-DNA-damaging"** | `Preclinical-Cell` | **DSRCT (EWSR1-fusion round-cell) — P1-adjacent, not CIC. `n_lines` = **1**, `n_patients` = 1** | **fusion-agnostic in mechanism (p53-pathway activation), CHECKED in ONE EWSR1::WT1 line only** | **UNEXAMINED** — by design the panel excluded DNA-damaging agents, so *nothing* here speaks to an alkylator |
| **43012345** (*eLife* 2026-11-11) | **Single-cell RNA + ATAC co-assay in Ewing lines and primary tumours: multiple co-existing fusion-regulated regulatory modules, variably enriched across and within primary tumours, one modifiable by exogenous TGF-β** | `Preclinical-Cell` (plus primary-tumour tissue) | Ewing EWS::FLI1 — P1; `n_lines` / `n_patients` not stated in the abstract | fusion-confirmed (EWS::FLI1-regulated modules) | **n/a — no therapy tested.** It is, however, the first item this lane has seen that **supports the premise that the relapse-seeding compartment's state is epigenetically plastic within a tumour** (`CASE-BASELINE.md` §4) — as *intratumoral heterogeneity of regulatory networks*, **not** as a measured drug-tolerant persister |

**One more catalog gap, older literature.** **PMID 26571493** (*PLoS One* 2015): in **two Ewing lines**, **vorinostat
with SN-38 plus the alkylating agent temozolomide** was **order-dependent** — enhanced cytotoxicity with the
DNA-damaging pair given **before or simultaneously with** vorinostat; with **vorinostat first** the cells showed
**DNA repair, raised AKT phosphorylation and reduced H2B acetylation**. `Preclinical-Cell`, Ewing P1, `n_lines` = 2,
abstract-level `[VERIFY]`. **It is cited here as a mechanistic observation about this disease's cell biology; it is
not guidance about anyone's schedule (`SCOPE.md` boundary 4).** It matters because it is the only datum located
in which an HDAC inhibitor and an **alkylator** were run together in Ewing cells, and **it points in the BLUNT
direction for one ordering** — see §5.

### 3.2 Re-read tonight at abstract level because it changes a call

- **PMID 41463266** (*Cancers* 2025; already in v6/v7): romidepsin synergised with doxorubicin and etoposide and
  "increases the efficacy of the standard of care combinations VDC/IE" in Ewing lines in vitro; **in vivo,
  romidepsin + ifosfamide/etoposide gave a significantly smaller tumour volume than IE alone**
  (`Preclinical-Animal`, Ewing P1, `[VERIFY]`; the abstract gives no `n`, no `n_patients`, no named line).
- **PMID 43246215** (UBE3A): *depletion of UBE3A reduced CIC::DUX4 occupancy **and p300-mediated histone
  acetylation** at target promoters* — i.e. a **second HAT-linked** CIC::DUX4 co-activator datum, again **HAT/
  acetylation-mechanism evidence, not bromodomain evidence**, and `fusion-confirmed only`.

---

## 4. Do any epigenetic levers bear on the WEE1 / G2-M-checkpoint axis? (PMID 40760094)

### 4.0 First, a provenance correction the lead should have in hand

- **PMID 40760094** (*Oncogene* 2025; abstract re-read live 2026-12-30) **does contain the sentence** the baseline
  records: *"CIC::DUX4-mediated CCNE1 upregulation compromises the G1/S transition, leading to high DNA
  replication stress and conferring a dependence on the G2/M checkpoint kinase, WEE1"* — **but it is written as
  BACKGROUND** (*"We and others have defined a CIC::DUX4 fusion-mediated network…"*). **The paper's own finding is
  POLE** (credentialed as a direct CIC::DUX4 target; POLE loss → DNA damage → p21-mediated senescence).
- **The primary source for the WEE1 dependence is PMID 35315355** (*JCI Insight* 2022-03-22; abstract read live
  today): *"CIC-DUX4-mediated CCNE1 upregulation compromises the G1/S transition to confer a dependence on the
  G2/M cell cycle checkpoint… CIC-DUX4 sarcomas depended on WEE1 activity to limit DNA damage and unscheduled
  mitotic entry. Consequently, genetic or pharmacologic WEE1 inhibition **in vitro and in vivo** led to rapid DNA
  damage-associated apoptotic induction of **patient-derived** CIC-DUX4 sarcomas."* `Preclinical-Animal` +
  `Preclinical-Cell`, **CIC-DUX4-direct (P0 for D1 — discounted to ~D1+D2)**, `fusion-confirmed only`.
  `[VERIFY]` — abstract only; the number of patient-derived models, `n_lines` and `n_patients` were not read.
- **That paper is already in V3's own files** (`v6/synthetic-lethality.md`, `v7/synthetic-lethality.md`,
  `v3-summary-v6.md`). **So the WEE1 *dependence* in CIC-DUX4 is NOT `UNEXAMINED` in the literature — only the
  epigenetic-lever × WEE1 question and this phenotype's own WEE1 state are.** *(Also noted, not acted on: PMID
  35315355's first sentence calls CIC-DUX4 sarcomas "chemotherapy-insensitive" — the Era-A framing the index
  phenotype contradicts; it does not bear on the WEE1 finding itself.)*

### 4.1 What exists, by lever — read as a claim about the searches (ADR-0026)

Searches run 2026-12-30 (PubMed E-utilities, `[tiab]`): **e1** WEE1-inhibitor × EZH2/tazemetostat (12 records) ·
**e2** × BRD4/BET/JQ1/bromodomain (11) · **e3** × p300/CBP/EP300/CREBBP/inobrodib/A-485 (2) · **e4** × HDAC/
vorinostat/panobinostat/romidepsin (48) · **e5** × CDK9/CDK7/transcriptional-CDK/super-enhancer (10) · **e6**
CCNE1 × EZH2/BRD4/HDAC/p300 × sarcoma/Ewing (1) · **e7** BRD4/BET × replication-stress/G2-M × sarcoma/Ewing/CIC (1).

| Lever | In **CIC-rearranged** sarcoma | In **Ewing / round-cell** | In **cancer broadly** | Position |
|---|---|---|---|---|
| **EZH2i × WEE1i** | **Search e1: no record.** | **No record** | One title-level hit — *EZH2 → miR-222-3p methylation → WEE1 expression* in **gastric cancer** (PMID 35765903; **title only, not read**) | **UNSUPPORTED** (named search failed) in the tumour class; the only hit is a regulation-of-expression finding in another tissue |
| **p300/CBPi × WEE1i** | **Search e3: no record** (the 2 hits are a glioma WEE1 paper and a herpesvirus paper — neither is p300/CBP) | **No record** | None | **UNSUPPORTED** (named search failed). **But see the mechanistic bridge, §4.2 — the axis is *plausibly connected* through CCNE1 and this is a Forward Hypothesis, not a result** |
| **BETi × WEE1i** | **No record** | **No record** (e7: only 40478628, below) | **Synergy reported.** NSCLC: JQ1 and AZD5153 + AZD1775 synergistic **in vitro and in vivo**, via **repression of NHEJ genes (*XRCC4*, *SHLD1*) and of *MYT1***, promoting mitotic catastrophe (**PMID 31199520**, abstract read live; `Preclinical-Animal`, P4). *ARID1A*-mutant clear-cell ovarian: BRD4i + ATR/WEE1i synergistic, PDX regression (**PMID 37841875**, **preprint**, `Preclinical-Animal`, P4). **A *BRD4*-protein-lowering effect of HDACi in Ewing cells is documented (40478628)** | **P4 only.** The *MYT1*-repression mechanism is the one most relevant to a G2/M-checkpoint axis, because Myt1 is the compensating kinase when WEE1 is inhibited (a title-level hit in the WEE1 × sarcoma search, PMID 31594837 — *Upregulation of Myt1 promotes acquired resistance… to Wee1 inhibition* — **not read**) |
| **HDACi × WEE1i** | **No record** | **No combination tested.** **PMID 40478628** (*Cancer Res Commun* 2025; **full text PMC12202856 read**): **fimepinostat, romidepsin and panobinostat lower RRM1, RRM2, CHK1 and WEE1 *protein*, the pre-replication complex (MCM2-7, CDT1) and BRD4** in Ewing sarcoma cells (**TC71, EW8, AGPN named in Methods**), impairing replication. **The paper tests no WEE1 inhibitor** (`adavosertib` ×0, `AZD1775` ×0, `MK-1775` ×0 in the full text); its authors write that they *"plan to test for synergy between HDAC and DDK inhibitors"* | **Synergy: vorinostat + AZD1775**, HNSCC with high-risk mutant *TP53*, in vitro + orthotopic mouse, early S-phase apoptosis (**28790110**); **panobinostat + MK-1775**, neuroblastoma, 3 lines (**25308916**). **LIMITED synergy: class-I HDAC inhibition (romidepsin) in bladder cancer lines downregulates G2/M-regulator genes and so MK-1775 "could not overcome" the arrest and "did not synergize"** (**33670166**). **Resistance reversal: AZD1775-resistant acute-leukaemia lines depend on HDAC activity (KDM5A, MYC); HDAC or BRD4 inhibition partly reverses it** (**32195191**). All abstract-read live; all `Preclinical-Cell/Animal`, **P4** | **DIRECTION-CONFLICTED, and the conflict has a specific mechanism that applies to Ewing.** 40478628 shows HDACi **remove the very kinase (WEE1) and its partner (CHK1) that a WEE1 inhibitor targets** — which is the mechanism 33670166 gives for *lack* of synergy — while 32195191 and the HNSCC/neuroblastoma papers show synergy. **No Ewing- or CIC-specific combination datum exists, so the net sign here is unknown. Confidence that the combination is non-antagonistic in a CIC-rearranged line: NOT ASSIGNABLE.** |
| **Transcriptional-CDK (CDK2, CDK9) inhibition** | **PMID 42972022** (*Commun Med* 2026; abstract read): **CIC-rearranged sarcoma depends on MYC and is vulnerable to CDK2 inhibition (tagtociclib); combined CDK2 + CDK9 inhibition is synergistic** in **patient-derived CIC::DUX4 and CIC::NUTM1 models** (cell lines + matching xenografts). `Preclinical-Animal`, **CIC-direct** | — | — | **Consistent with the CCNE1 axis** (CCNE1 is CDK2's partner; a CDK2 dependency is what a CCNE1-high, G1/S-compromised state would predict) — but **consistency is not a test**, and no WEE1 inhibitor is in that paper's abstract. ⚠ **Mechanism class: transcription-directed, not a chromatin writer/eraser; it is in V3's remit only as an adjacent lever.** |

### 4.2 The mechanistic bridge — and why it is a Forward Hypothesis, not a finding

The CIC::DUX4 → *CCNE1* → G1/S-compromise → WEE1-dependence chain has an **epigenetic upstream**: CIC::DUX4
activates its targets **through the coactivator p300** (PMID 43246215 abstract; PMID 34642317 iP300w, carried),
and Sim 34's arm A (iP300w in a CIC-DUX4 line) collapses canonical fusion targets (*ETV4* −7.023, *CCND2* −1.833,
3 v 3, no result able to reach p < 0.05). **If *CCNE1* is a p300-dependent fusion target, a p300/CBP inhibitor
would be expected to lower it and so REMOVE the G1/S compromise that creates the WEE1 dependence — predicting
ANTAGONISM, not synergy, with a WEE1 inhibitor.** That prediction has an **existing, un-read test**: *CCNE1* under
iP300w in Sim 34's arm A. **This specialist did not read it** (Sim 34's A0 table reports *CCNE1* only for arm B —
the CDK2/CDK9-inhibitor arm, +0.411, whose drug-action gate **FAILED** — and **not** for arm A). Stated as
`[Forward Hypothesis FH-N20.1]`, §6.

⚠ **The same HAT-vs-bromodomain gap bounds it:** the CIC-DUX4 p300 data are **HAT-directed (iP300w) and the
clinical agents are bromodomain inhibitors**; whether a bromodomain inhibitor lowers *CCNE1* is unknown.

**Pointer, not opened.** The orchestrator's Sim 53 relays **`GSE295624`** (ectopic HA-CIC::DUX4 and
HA-CIC::NUTM1 vs empty vector, 3 v 3 v 3, 293T, polyA RNA-seq, 48 h) to V3 for the WEE1 axis, **with its limits
stated: 293T carries SV40 large T and adenoviral E1A (RB/p53 compromised, E2F targets possibly at ceiling), so a
flat *CCNE1* there is not evidence of independence; `n_patients` = 1 by construction.** **This specialist did not
open it** (it is the lead's, and a positive-control gate is required first).

### 4.3 Bottom line for the lead

- **Epigenetic lever × WEE1 axis in a CIC-rearranged or Ewing line: `UNEXAMINED` as a *combination* in every
  case; the named searches e1/e3/e6/e7 returned no combination record.** The nearest real datum is a **mechanism
  that cuts both ways** (HDACi lower WEE1/CHK1 protein in Ewing cells; no WEE1 inhibitor was tested).
- **WEE1 dependence in CIC-DUX4 itself is documented** (35315355, P0-for-D1, discounted) and **driver-contingent**
  (live on ~0.36 D1+D2; silent on the rest) — and **no WEE1-dependence measurement exists for the index
  phenotype or any fusion-negative round-cell tumour.**

---

## 5. THE PHENOTYPE LENS — every lead advanced in this file

**The phenotype:** >95% necrosis to first-line VDC/IE; **complete radiographic response of relapsed lung
nodules to four cycles of ifosfamide** (`CASE-BASELINE.md` §1; the response is confounded with setting and the
relapse CR is radiographic, not pathologic). **Disease-level reasoning only** — nothing below is about a person,
a regimen, a dose or a timing. Vocabulary: **BLUNT** (would weaken the alkylator response — **a HAZARD however
good the mechanism looks**) · **PROTECT** (would support/enhance it) · **UNTOUCHED** (a stated, evidenced
absence of interaction) · **UNEXAMINED** (nobody looked — coverage gap — **no confidence assignable**) ·
**UNSUPPORTED** (looked, with a **named search**, and it failed — **no confidence assignable on the lens call**;
the confidence attached is *only* that the search was adequate). `UNEXAMINED` and `UNSUPPORTED` are **never read
as `UNTOUCHED`.**

**Named searches behind the `UNSUPPORTED` calls (PubMed `[tiab]`, run 2026-12-30), each × (sarcoma OR Ewing) × an
alkylator set `ifosfamide OR cyclophosphamide OR mafosfamide OR 4-hydroperoxycyclophosphamide OR "alkylating agent"
OR temozolomide OR chloroacetaldehyde`:** **L1** EZH2/tazemetostat → 4 records · **L2** BET/BRD4/JQ1/OTX015/ZEN-3694
→ 2 · **L3** p300/CBP/EP300/inobrodib/CCS1477/A-485 → 1 · **L4** HDAC/vorinostat/entinostat/romidepsin/panobinostat
→ 7 · **L5** EZH2/HDAC/BRD4/p300 × (ifosfamide OR cyclophosphamide) × (round cell OR Ewing OR CIC) → 4. **Read at
title level, then abstract for the relevant ones:** L1's records are a tazemetostat + PD-1 case report in
epithelioid sarcoma (**ifosfamide–adriamycin was an earlier, separate line**, PMID 42958422), a single-institution
rhabdoid-tumour series of ifosfamide-containing regimens in which **tazemetostat appears only as a later-line
agent in 3 patients, with no responses** (PMID 42063695 — **sequential lines, not a combination test**), a
paediatric-sarcoma update, and **PMID 31331120** (epithelioid-sarcoma PDX — **EPZ-011989 alone vs doxorubicin + ifosfamide alone, as
separate arms, never combined**); L2 and L3's records are NUT-carcinoma/sarcoma reviews and case reports; **L4's
only on-target records are 41463266, 26571493 and 31550266 (LSD1 + HDAC, Ewing lines, no alkylator read).**

| # | Lead advanced | Call | Confidence | Basis, with provenance |
|---|---|---|---|---|
| **1** | **EZH2 inhibition as the V3→V4 MHC-I lever** (class; tazemetostat/valemetostat/tulmimetostat) | **UNSUPPORTED** (search L1/L5) — **no BLUNT / PROTECT / UNTOUCHED call is assignable** | none on the call; **0.75** that L1/L5 would have surfaced an Ewing/CIC/round-cell EZH2i × oxazaphosphorine test had one been indexed | No EZH2i × ifosfamide/cyclophosphamide datum in this tumour class; 31331120 compares the two as **separate** PDX arms in **epithelioid** sarcoma (P2, not round-cell). **Sub-route, evidenced:** the *SLFN11*-mediated chemosensitising route (the one real PROTECT mechanism, PMID 28196596 in SCLC) is **not available on the Ewing branch** — *SLFN11* is high with **zero** H3K27me3 at A673's locus (`L-V3-SLFN11`, **0.20 that it transfers, i.e. 0.80 it does not**). On the D1 branch *SLFN11* is low in 3 lines and the route is **open and unmeasured → UNEXAMINED** there. **A separate, NON-alkylator hazard stands: the class-level myeloid second-primary signal (PMID 42599162, 0.45 class-level)** — the lens is about the alkylator axis; it must not hide this one |
| **2** | **p300/CBP inhibition** (inobrodib, TT125-802; tool compounds iP300w, A-485, BT-O2C) | **UNSUPPORTED** (search L3) | none on the call; **0.70** the search was adequate (only 1 record, an irrelevant review) | **Mechanism flag, carried from v7 (P3/P4, not sarcoma):** p300/CBP co-activates IFN-γ-driven *Irf1* transactivation (35902886) and chemotherapy-induced MHC-I (33602823), so an inhibitor may remove the **immune arm** of a chemotherapy response even if cytotoxicity is untouched. **No sarcoma datum.** HAT-vs-bromodomain gap (0.85) applies |
| **3** | **BET inhibition** (ZEN-3694 in NCT05253131; BMS-986158 completed) | **UNSUPPORTED** (search L2) | none; **0.65** (2 records, both NUT-class) | **Cancer-broad:** BETi repress NHEJ genes (*XRCC4*, *SHLD1*) and *MYT1* and *synergise* with a WEE1 inhibitor in NSCLC (31199520, P4) — that is a **sensitising**, PROTECT-leaning mechanism **in a different tumour and without an alkylator**. Not a call |
| **4** | **HDAC inhibition given WITH the standard backbone** (romidepsin + doxorubicin / etoposide / VDC-IE in vitro; + IE in vivo) | **PROTECT (support/enhance)** | **0.40** that the direction holds in the index phenotype | 41463266: synergy with doxorubicin and etoposide, "increases the efficacy of VDC/IE", **in vivo romidepsin + IE < IE alone** (tumour volume). `Preclinical-Animal`, **Ewing P1**, abstract-level `[VERIFY]`, no `n`/named line/`n_patients`. **Discount:** (i) the index tumour is already deeply responsive twice — an *enhancement* is not obviously the relevant question; (ii) no alkylator was varied independently of etoposide |
| **4b** | **HDAC inhibition given BEFORE a DNA-damaging pair that includes an alkylator** | **BLUNT — conditional on ordering** | **0.30** | 26571493: **two Ewing lines**; vorinostat **before** SN-38 + temozolomide gave **DNA repair, AKT activation, reduced H2B acetylation** and weaker cytotoxicity than the damaging pair first or together; drug combinations downregulated cyclin D1 and induced G0/G1 arrest. `Preclinical-Cell`, Ewing P1, `n_lines` = 2, abstract-level. **Temozolomide is a methylating agent, not an oxazaphosphorine** — so it is a *mechanistic* hint about S-phase-dependent alkylator toxicity, **not** an ifosfamide datum. **Net for row 4 + 4b: DIRECTION-CONFLICTED — NOT `UNTOUCHED`** |
| **5** | **HDACi × WEE1 inhibitor / replication-stress combination** | **UNEXAMINED** | none | No combination tested in Ewing or CIC (40478628 full text: no WEE1i). Cancer-broad direction conflicts (§4.1). **The lens is doubly unexamined:** neither the combination nor its interaction with an alkylator has a datum |
| **6** | **DNMT inhibitors** (decitabine, azacitidine) | **UNEXAMINED** for ifosfamide in this class | none | Carried from v7 ("direction unassignable"); the only located methylating-agent literature is temozolomide in glioma (P3). **Not re-searched tonight** |
| **7** | **LSD1 inhibition** (seclidemstat ± cyclophosphamide + topotecan, NCT03600649 status `UNKNOWN`; INCB059872 terminated) | **UNEXAMINED** | none | A registered **cyclophosphamide-containing Ewing combination exists but no result is posted** (`hasResults` False for NCT03600649 as returned in the list/detail read; registry record stale since 2023-11-21) |
| **8** | **dCas9–KRAB silencing of *EWSR1-FLI1*** (42675859) | **UNEXAMINED** | none | Abstract describes no chemotherapy arm. `fusion-confirmed only` |
| **9** | **HDACi in DSRCT** (42828699) | **UNEXAMINED** | none | The panel was **deliberately non-DNA-damaging** — the study could not have seen an alkylator interaction |
| **10** | **p300/CBPi → *CCNE1* ↓ → loss of WEE1 dependence (FH-N20.1)** | **UNEXAMINED** | none | A forward hypothesis; no datum on either side. The WEE1-inhibitor × alkylator axis is the lead's |
| **11** | **CDK2 / CDK9 inhibition** (42972022) and **BTX-A51** (NCT06414434) | **UNEXAMINED** | none | Transcription-directed, adjacent to V3; neither record describes an alkylator arm |
| **12** | **The NK-ligand re-routing argument itself** (the trade-off in §1) | **UNTOUCHED — for the cytotoxic mechanism only** | **0.70** | No documented PK/PD link between NKG2D-ligand / HLA-E / HLA-B transcription and oxazaphosphorine activation, DNA crosslinking or repair (carried from v7 §4.4; **absence of a documented link, not a measurement**). **The *immune* arm of the chemotherapy response is `UNEXAMINED`** |
| **13** | *(carried, not advanced tonight)* IFN-γ / JAK-STAT input | **HAZARD — UNRESOLVED (BLUNT-risk)** — v7 row stands | none new | Chronic IFN signalling linked to chemo-resistance (19001271); one Ewing datum says chemosensitivity unchanged (17525260); *SLFN11* is an ISG and could cut the other way. **Not re-opened** |
| **14** | *(carried, not advanced tonight)* dietary HDAC/DNMT modulators | v7 row stands: UNTOUCHED at food level (exposure arithmetic) / UNRESOLVED at supplement level | — | **No dietary candidate is advanced in this file; `sarcoma-chemo-interactions` was therefore not invoked on any new entry** |

**Tally (14 rows; 12 advanced or re-examined tonight, 2 carried).** **BLUNT: 0 unconditional** (1 conditional
arm, row 4b, 0.30) · **PROTECT: 0 unconditional** (1 arm, row 4, 0.40; rows 4 + 4b together are
direction-conflicted) · **UNTOUCHED: 1** (row 12, cytotoxic mechanism only, 0.70) · **UNSUPPORTED: 3**
(rows 1–3) · **UNEXAMINED: 7** (rows 5–11) · **HAZARD carried: 1** (row 13) · **carried, no change: 1** (row 14).
**No lead advanced tonight is a confirmed blunter; no lead is a confirmed protector; the most informative
single result is that the HDACi class — the only epigenetic class with Ewing alkylator-adjacent data — points
both ways depending on order, in two papers a decade apart.**

---

## 6. Forward Hypotheses

Each is `Theoretical` or `Mechanistic`, **never evidence**, with a falsifier stated **before** any test. **None
was run tonight** (this specialist ran no computation). All three are **disease-level** and say nothing about any
person's regimen, sequence or timing.

### `[Forward Hypothesis FH-N20.1]` — p300/CBP-directed inhibition lowers *CCNE1* in a CIC::DUX4 model and therefore REMOVES the WEE1 dependence it was predicted to complement
- **Tier:** `Mechanistic`. **Tag: `fusion-confirmed only`** (live on ~0.36 D1+D2 of the posterior; silent on the rest).
  **Confidence 0.35** that *CCNE1* falls under p300/CBP inhibition in a CIC::DUX4 line (reasoning only; no datum).
- **Basis.** (i) CIC::DUX4 drives *CCNE1*, producing G1/S compromise and WEE1 dependence (35315355; restated in
  40760094). (ii) CIC::DUX4 activates its targets **through p300** (43246215) and iP300w collapses canonical
  targets in a CIC-DUX4 line (Sim 34 arm A: *ETV4* −7.023, *CCND2* −1.833; 3 v 3). (iii) So *CCNE1*'s dependence on
  p300 is **a testable intermediate link nobody has reported**; if the link holds, p300/CBP inhibition and WEE1
  inhibition act on the **same axis** and should be **non-additive or antagonistic**, not complementary.
- **Falsifier (pre-stated).** **FALSIFIED if *CCNE1* does not fall by > 0.5 log₂ under iP300w in the CIC-DUX4
  line while the action-gate targets (≥ 3/5 of *ETV4, ETV5, SPRY4, DUSP6, CCND2*) do** — i.e. *CCNE1* is not
  p300-dependent in that system. **Cheapest test is in silico and on cached data:** Sim 34 arm A's own *CCNE1*
  value, read before anything else; estimator, floor and pseudocount to be declared in the script first
  (ADR-0030); **n = 3 v 3, floor p = 0.1, direction and magnitude only**; FPKM/CPM compositional ceiling applies
  (housekeeping median −1.301 in that arm). **Wet-lab arm:** WEE1-inhibitor IC₅₀ ± p300/CBP inhibitor in a
  CIC::DUX4 line with 35315355's WEE1 dependence. **Caveats that travel:** HAT- vs bromodomain-directed tools
  (0.85 gap); CIC-DUX4 `n_lines` = 3 / `n_patients` = 2 on the DepMap side and **`n` = 0 in the CRISPR matrix**;
  a null *CCNE1* result in one line is not evidence about the others.

### `[Forward Hypothesis FH-N20.2]` — Cytostatic epigenetic levers BLUNT an S-phase-dependent alkylator response when they lower the S-phase fraction first; cytotoxic-sensitising ones do not
- **Tier:** `Mechanistic`. **Tag: `fusion-agnostic` — CHECKED only on two Ewing lines (26571493); unchecked on any
  CIC-class or fusion-negative model.** **Confidence 0.30** that ordering matters for an **oxazaphosphorine**
  (the existing datum is a methylator + topoisomerase-I pair).
- **Basis.** `CASE-BASELINE.md` §4: the alkylator CR **requires cycling cells in S-phase**. 26571493 reports
  cyclin D1 downregulation and G0/G1 arrest under the combination and **weaker cytotoxicity when vorinostat
  came first**; 41463266 reports **enhancement** with concurrent romidepsin + IE. A single principle reconciles
  them: *what matters is whether the lever lowers the proliferative fraction before the damaging agent acts.*
  If so, **any cytostatic lever — HDACi, BETi, CDK4/6i, a differentiation inducer — is a BLUNT hazard for an
  alkylator-responsive state in proportion to the S-phase fraction it removes**, independent of mechanism class.
- **Falsifier (pre-stated).** In an alkylator-sensitive Ewing line, a pre-activated oxazaphosphorine
  (mafosfamide / 4-hydroperoxycyclophosphamide) dose-response after HDAC-inhibitor pre-exposure vs concurrent vs
  vehicle, with S-phase fraction (EdU) and γH2AX read per arm. **FALSIFIED if the IC₅₀ shift does not track the
  drop in S-phase fraction** (or if there is no shift at all with an oxazaphosphorine). **SUPPORTED if** the
  pre-exposure arm shifts the IC₅₀ rightward **and** the shift is abolished by restoring S-phase entry. Wet-lab;
  not runnable in silico. **Disease-level mechanism only — it is not guidance on anyone's schedule.**

### `[Forward Hypothesis FH-N20.3]` — HDAC inhibition depletes the WEE1 target and makes a WEE1 inhibitor LESS effective in CIC::DUX4 sarcoma — or, if the dependence is on residual WEE1 activity, more
- **Tier:** `Theoretical` (a two-sided prediction with a mechanism but **no CIC datum**). **Tag: `fusion-confirmed
  only`** (the WEE1 dependence is the fusion's). **Confidence 0.40** that the net is **non-synergistic**; **0.35**
  synergistic; **0.25** neutral — stated as priors, not findings.
- **Basis.** 40478628: HDACi lower WEE1 and CHK1 protein and BRD4 in Ewing cells. 33670166: the same kind of
  G2/M-regulator downregulation is why a WEE1 inhibitor "did not synergize" with romidepsin in bladder cells.
  32195191: HDAC activity *mediates* resistance to WEE1 inhibition in leukaemia and HDAC/BRD4 inhibition reverses
  it. **The literature predicts both signs; which dominates is set by whether the cell's WEE1 dependence scales
  with WEE1 protein or with an upstream replication-stress load that HDACi also raise.**
- **Falsifier (pre-stated).** In a CIC::DUX4 line with a documented WEE1 dependence, **WEE1 protein and WEE1-
  inhibitor IC₅₀ after HDACi pre-exposure**. **Non-synergistic reading FALSIFIED if** IC₅₀ falls (sensitises)
  despite ≥ 50% WEE1 protein loss; **synergistic reading FALSIFIED if** IC₅₀ rises with WEE1 protein loss. Wet-lab.
  **Alkylator axis for this combination: `UNEXAMINED`.**

---

## 7. What I could not establish

1. **No MHC-I / HLA / NK-ligand measurement after any epigenetic lever exists for a CIC-class or fusion-negative
   round-cell tumour**, and the Ewing EZH2i measurement is two lines, one night, transcript only (`n_patients`
   not checked). **The net sign of the V3→V4 trade-off is unmeasured; no confidence is offered on it.**
2. **Whether `NCT03568656`'s newly posted results contain any efficacy signal** — the results module exists
   (first posted 2026-09-25) and was **not read for efficacy**. It registers no sarcoma condition, so it cannot
   speak to this phenotype directly; the R-reason therefore stays "not R1, not assignable to R2".
3. **What changed in `NCT04068597`'s record** between its 2026-06-19 and 2026-12-23 submissions (the API v2
   detail record carries no diff; the history endpoint was not read).
4. **EU status of tazemetostat and any valemetostat approval anywhere — `[VERIFY]`, not queried.** The
   "no EU authorisation ever" statement is carried from the lead's 2026-12-27 read.
5. **Registered-trial eligibility was read only for which subtypes are enrolled.** For NCT07772024 and
   NCT07096778 only list-level fields were read.
6. **Any epigenetic-lever × WEE1-inhibitor combination in Ewing or CIC** — `UNEXAMINED` (searches e1, e3, e6, e7).
   Searches were PubMed `[tiab]` only; **not searched: bioRxiv/medRxiv, conference abstracts (ASCO/CTOS/ESMO),
   Embase, and the full text of any paper except PMC12202856.** A claim about the searches, not the world (ADR-0026).
7. **Whether *CCNE1* falls under p300/CBP inhibition** — Sim 34 arm A's own value was **not read** (FH-N20.1).
8. **Provenance of PMIDs in this file.** *Fetched/read from NCBI tonight:* 40760094, 35315355, 40478628 (+ full
   text), 42270776, 43046312, 33670166, 32195191, 31199520, 28790110, 25308916, 37841875, 41463266, 26571493,
   31331120, 42958422, 42063695, 42675859, 42828699, 43012345, 43246215, 42972022, 43253589. *Metadata only /
   title only, not read:* 35765903, 31594837, 43180030, 42962070. *Carried from v7 / the register, NOT re-fetched
   tonight:* 28196596, 42599162, 34642317, 40093518, 37092726, 32788348, 35902886, 33602823, 19001271, 17525260,
   18657862, 21191066. **Abstract-sourced claims are `[VERIFY]`.**
9. **Whether the ZEN-3694 phase-1 arm of NCT05253131 has actually enrolled any Ewing-like patient** — the
   registry lists eligibility, not enrolment.

**Red-team pass (one pass).** *Load-bearing assumption:* that the HDACi row's conflict (PROTECT 0.40 vs BLUNT 0.30)
reflects biology rather than the **different alkylators** in the two papers (ifosfamide+etoposide in vivo vs
temozolomide in vitro) — if it is an agent difference, the "ordering" story (FH-N20.2) collapses to "two different
questions". *Disconfirmation searched:* looked for HDACi × oxazaphosphorine antagonism (L4/L5): none found, but
neither was a direct oxazaphosphorine test found. *Alternative outside V1–V4:* the lens points at **S-phase
fraction / cytostasis as a cross-class hazard** (FH-N20.2) — a general cell-cycle-state principle that may merit a
supplementary look rather than being filed under epigenetics. *Flip test:* if the driver is D4 rather than D1, the
WEE1/CCNE1/p300 material (§4) is silent; the HDACi/EZH2i material is Ewing-proxy P1 either way. *Steer audit:* the
dispatch steered toward WEE1; the result is that the **literature already contains the WEE1 dependence (35315355)**,
which cuts against "UNEXAMINED" as written in the baseline — reported, not smoothed.

## Atypical-case notes
**Fusion-confirmed only (silent on ~0.64 of the posterior, i.e. fusion-negative cases):** the WEE1/CCNE1 axis
(35315355, 40760094), p300/CBP-on-fusion logic, UBE3A, dCas9-KRAB silencing of *EWSR1-FLI1* (42675859),
BTX-A51's CIC arm. **Fusion-agnostic in mechanism but CHECKED only on Ewing/DSRCT lines:** HDACi, EZH2i, BETi
effects (§5). None is checked on a fusion-negative model.

## 8. PROPOSED REGISTER ROWS (not written to the register — owner/orchestrator to apply)

| Proposed ID | Claim | Night | Confidence (basis) | Tier | Independent of prior night? | Falsifier | Status |
|---|---|---|---|---|---|---|---|
| **L-V3-WEE1-PROVENANCE** | The CIC-DUX4 WEE1 dependence's primary source is **PMID 35315355** (JCI Insight 2022; already in V3 files); **40760094 restates it as background**. The baseline's `UNEXAMINED` applies to the epigenetic-lever combination and to this phenotype's WEE1 state, not to the literature | 20 | **0.95** (both abstracts read live) | `Preclinical-Animal` (source) | n/a (provenance) | A full text showing 40760094 reports new WEE1 data | `OBSERVATION` — suggest a `CASE-BASELINE.md` pointer correction (owner-gated) |
| **L-V3-HDACI-WEE1-DIRECTION** | Epigenetic-lever × WEE1i is `UNEXAMINED` in Ewing/CIC; the HDACi direction is **conflicted** (HDACi lower WEE1/CHK1 protein in Ewing [40478628]; no synergy in bladder via that mechanism [33670166]; synergy in HNSCC/neuroblastoma/leukaemia resistance reversal) | 20 | **No confidence assignable on the sign**; 0.80 that searches e1/e3/e6/e7 were adequate | `Preclinical-Cell` (P4 for the combination) | data (new source set) | Any Ewing/CIC line with WEE1i ± HDACi dose-response | `EXPLORING` |
| **L-V3-HDACI-ALKYLATOR-ORDER** | HDACi × alkylator-bearing backbone is **direction-conflicted** in Ewing preclinical data (PROTECT 0.40 [41463266]; BLUNT-if-first 0.30 [26571493]) | 20 | as stated | `Preclinical-Animal` / `Preclinical-Cell` | data | Oxazaphosphorine dose-response, pre-exposure vs concurrent (FH-N20.2) | `EXPLORING` — **lens: not UNTOUCHED** |
| **L-V3-EPI-ALKYLATOR-UNSUPPORTED** | No EZH2i / BETi / p300-CBPi × oxazaphosphorine test was found in any sarcoma model (searches L1–L3, L5) | 20 | 0.75 that the search was adequate | — | method | A single such test | `OBSERVATION` — **UNSUPPORTED, not UNTOUCHED** |
| **L-V3-EZH2-REGISTRY-N20** | 0 of 11 tazemetostat studies registering a sarcoma/Ewing condition is recruiting; NCT05023655 terminated 2026-12-10 with Ipsen's registered rationale; valemetostat has no sarcoma-registered study | 20 | **0.95** (registry read) | — | **`NO — SAME RUN`** on the status axis (same resource/method as nights 15/17) | An open sarcoma-registered EZH2i study | update to `L-V3-EZH2-CLASS-MYELOID` context; R4 **not** biology-silent for the safety argument |
| **L-TAZ-WITHDRAWAL-RECORD** (update) | Verbatim *"Approval is withdrawn as of June 22, 2026"* read first-hand from the FR API 2026-12-30 (closes night 17's 429 block); **openFDA still serves an effective-2026-04-29 label** | 20 | **0.97** | `Established` (regulator record) | **`NO — SAME RUN`** (status refresh) | — | update only |
| **L-V3-P300-FEASIBILITY-CLOSED** (update) | Still no sarcoma-registered p300/CBP study (search → 0); **NCT03568656 now has posted results (2026-09-25)**; 2 further haematological inobrodib studies exist | 20 | 0.95 | — | **`NO — SAME RUN`** | An open solid-tumour/sarcoma p300/CBP study | update only |
| **L-V3-FH-N20.1** | p300/CBPi lowers *CCNE1* and so removes WEE1 dependence | 20 | 0.35 | `Mechanistic` | n/a | *CCNE1* does not fall > 0.5 log₂ under iP300w in Sim 34 arm A while gate targets do | `EXPLORING` (pre-registered, not run) |
| **L-V3-FH-N20.2** | Cytostatic epigenetic levers BLUNT alkylator response via S-phase depletion | 20 | 0.30 | `Mechanistic` | n/a | IC₅₀ shift does not track S-phase fraction | `EXPLORING` |
| **L-V3-FH-N20.3** | HDACi depletes WEE1 target → WEE1i less effective (or, alternatively, more) in CIC::DUX4 | 20 | 0.40 non-synergistic | `Theoretical` | n/a | IC₅₀ moves opposite to the WEE1-protein change | `EXPLORING` |
| **L-V3-NEWEVIDENCE-N20** | No epigenetic-therapy paper in the round-cell family was indexed 2026-12-27→31 beyond 43246215; 3 items (42675859, 42828699, 43012345) are new to V3's catalog | 20 | 0.85 that the search was adequate | `Preclinical-*` | method | — | `OBSERVATION` |

## 9. Grounding

`scripts/openmed_ner.py --team v3-epigenetic --text-file <entity list> --format tsv` — **exit 0, 112 rows**, three
models (oncology, pharma, protein detectors) → `n20/epigenetic-grounding.tsv`. **Coverage gap:** the fusion names
**`CIC::DUX4`, `EWSR1-FLI1`, `EWS::FLI1` returned no span as written** (the fifth consecutive night this class of
miss is recorded; the hyphenated `CIC-DUX4` did match). Several adjacent drug/gene names are returned as one
merged span (e.g. *"tazemetostat valemetostat tulmimetostat"*) because the list was space-separated — a
formatting artefact of my input, not a model finding. **Grounding is not fact-checking and not tiering.**
