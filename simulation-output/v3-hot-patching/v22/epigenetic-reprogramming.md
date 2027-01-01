# V3 — Epigenetic Therapy Specialist — NIGHT 22 (2027-01-01)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or
> treatment recommendation.** `SCOPE.md` is normative: the unit of analysis is a **disease phenotype, not a
> person**. Nothing here assesses any individual's regimen, gives a dose, or tells anyone to start, stop, delay,
> substitute, sequence or time any therapy. Where a registry row names a schedule (e.g. "4 days on, 3 days off") it
> is **what a trial administered**, cited as literature; no milligram figure is reproduced.

**Role:** Epigenetic Therapy Specialist, V3 (Hot Patching). **Extends, does not regenerate,**
`n20/epigenetic-reprogramming.md` (night 20) and `v3-summary-v7.md`. No existing artifact was edited.
**Era:** B. **Driver:** unresolved — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs overlapping
(Sim 13). D1 is **not** reported as leading; "not CIC-DUX4" is written nowhere. No P0 anchor (`CASE-BASELINE.md` §5a).

**One-line summary.** Tonight: (1) the V3→V4 MHC-I **trade-off** section with the **branch problem**; (2) a re-read of
the **p300/CBP feasibility band** against the posted `NCT03568656` results; (3) live re-verification of
`NCT04068597` / `NCT03568656` / `NCT06403436` and the tazemetostat position; (4) the **spike-in / ChIP-Rx H3K27ac
search** in the disease family; (5) the **EWSR1 liver-fibrosis** read. **Deliberately excludes:** any class-I number
from Sim 55 (its adequacy gate failed — none is quoted, in either direction), any dosing, any statement about any
person's regimen, any repository list for the dead-end chromatin leg of `L-D1-MHCI-chromatin`.

**Confidence (whole file): MEDIUM-LOW.** Registry and regulator reads are first-hand on 2027-01-01 (high). The
spike-in result is a **metadata-level** read of 135 readable GEO series — no bigwig or read was opened. The lens
table is mostly `UNSUPPORTED` / `UNEXAMINED`, which is the finding. **No lead here has the multi-night bar; nothing is
`OWNER-READY`.** **Evidence in CIC-DUX4 specifically: none direct** for any lever tested here.

## MHC-I Upregulation Candidates  *(V3 → V4 bridge — TOP SECTION, mandatory; for the V4 lead and the orchestrator)*

### 1.0 The headline is a TRADE-OFF, not a win — carry this wording

> **The V3 → V4 bridge is a TRADE-OFF, not a win.** Raising ***HLA-B*** **removes a missing-self signal.** The
> ***ULBP*** **cluster is also PRC2-marked and also rises** under EZH2 inhibition (***ULBP1* +0.71 / +0.50,
> *ULBP2* +1.03, *ULBP3* +0.36 / +1.18**), **as does *HLA-E*, the NKG2A brake** (**+0.65** in RDES). **EZH2
> inhibition does not "make the tumour visible": it RE-ROUTES the kill mechanism from NK missing-self toward
> CD8 / NKG2D while partly arming the NKG2A brake.** **Which arm dominates is UNKNOWN and UNMEASURED.**
> **Confidence 0.70 that the *direction* of the trade-off is real; NO confidence is offered on the net.**
> *(Carried — `protocol-v5.md` §5 item 3; night 20 §1.0. Transcript-level, Ewing / P1, two lines RDES and SKES1, one
> night, series GSE285015; `n_patients` not established. **No CIC-DUX4 line, tumour or perturbation is in this
> measurement at all.** Surface peptide–MHC-I has never been measured in this tumour class.)*

### 1.1 The branch problem — on D1 (CIC-DUX4) an EZH2 inhibitor may be the WRONG TOOL

`L-D1-MHCI-chromatin` (**0.55, `CORROBORATED`, NOT promoted**): on the D1 branch the class-I **promoters look
competent** (*HLA-B* carries H3K4me3 in 0/3 primary tumours and 0/4 cell-line samples as the **least-active** gene;
*NLRC5*'s own promoter is **open** in 7/7) **while the module is transcriptionally LOW** (`L-D1-MHCI`, 0.90). If that
holds, **the lever there is a transactivator, not chromatin** — and an EZH2 inhibitor is the wrong tool on the branch
carrying one of the two joint-highest posteriors. The named route to test the chromatin leg is a **VERIFIED DEAD END**;
**this file lists no repositories for it.** *(ADR-0026: the repressive-mark series was not found in the places searched
on nights 8 and 14 — a claim about those searches, not about the world.)*

### 1.2 Candidate-by-candidate (fusion tag · driver · F-band · alkylator lens)

"F" is the band for **this phenotype**, not for the molecule elsewhere. **Alkylator lens** = effect on the response to
ifosfamide-class therapy (`BLUNT` hazard / `PROTECT` / `UNTOUCHED` evidenced absence / `UNEXAMINED` nobody looked /
`UNSUPPORTED` looked with a named search and it failed). Detail and confidences are in §5.

| Candidate | MHC-I evidence in this family | Fusion tag | F (phenotype) | Alkylator lens (headline) |
|---|---|---|---|---|
| **EZH2 inhibitor (class)** | *HLA-B* rises in 2 Ewing lines (P1); **no CIC datum**; re-routing, not restoration | **fusion-agnostic — CHECKED on Ewing only**; wrong-tool risk on D1 | **F5** (tazemetostat withdrawn; no EU authorisation ever; no recruiting sarcoma-registered EZH2i study) | **UNSUPPORTED** for this phenotype; one rhabdoid datum (PMID 33089597) saw no antagonism with cyclophosphamide — see §5 row 1 |
| **p300/CBP inhibitor (inobrodib, TT125-802)** | **One** branch-direct *mouse* statement (PMID 41299516, carried at 0.25); `L-D1-CAUSAL` 0.25 after its own control | **fusion-confirmed only** for the CIC-DUX4 mechanism (p300 is recruited *by* the fusion); HAT- vs bromodomain gap 0.85 | **F3** (§1.3) | ⚠ **HAZARD-CANDIDATE, not established (0.30):** haematologic overlap with the VDC/IE backbone → delivered-dose route (§5 row 2). **Cell-autonomous: UNSUPPORTED** |
| **HDAC inhibitor** | none in round-cell sarcoma (night 20: full text of PMC12202856 has zero MHC/HLA/B2M hits) | fusion-agnostic — checked on Ewing lines only | F3 (vorinostat F1-US for CTCL only) | **DIRECTION-CONFLICTED** (PROTECT 0.40 / BLUNT-if-first 0.30) — **not UNTOUCHED** |
| **BET inhibitor** | none | fusion-agnostic (Sim 8 driver-robustness applies to the **throttle** leg only) | F3–F4 (ZEN-3694 is the main survivor) | **UNSUPPORTED** |
| **DNMT inhibitor** | none | unchecked | not assessed tonight | **UNEXAMINED** |
| ***NLRC5* / class-I transactivator route** | *NLRC5* detected in 3.1% of primary tumour cells (`L-V34-NLRC5`, 0.80) | D1-relevant; not a drug | — (no agent) | **UNEXAMINED** |

**What tonight adds to the bridge:** nothing measured. The one new piece of infrastructure is that **spike-in-normalised
H3K27ac data exist in Ewing lines under fusion depletion** (§3), which is the calibration the CIC-DUX4 series lacks —
as a **P1 proxy**, not a CIC-DUX4 result. **The sign of the net bridge is unchanged and still unmeasured.**

---

## 1. Q1 — The p300/CBP feasibility band, re-read against `NCT03568656`'s posted results

### 1.1 What the results module actually settles (read from the API record, 2027-01-01 00:1x UTC)

| Fact | Value | Where read |
|---|---|---|
| Status / dates | **COMPLETED**; start 2018-07-23; primary = completion **2025-07-06 ACTUAL**; first results posted **2026-09-25**; last update posted 2026-09-25 | `clinicaltrials.gov/api/v2/studies/NCT03568656` |
| Size / phase | **n = 219 ACTUAL**, PHASE1/PHASE2, sponsor CellCentric | same |
| Registered arm groups vs reporting groups | **8** registered arm groups vs **36** participant-flow / adverse-event **reporting groups** (Parts A, B1, C1, D1, E1, E2, F1, H1) | `armsInterventionsModule` vs `participantFlowModule` / `adverseEventsModule` |
| Enrols sarcoma? | **No.** `sarcoma` occurs **0×** in the whole JSON record (eligibility text 3,481 characters). Conditions: mCRPC, metastatic breast, NSCLC, advanced solid tumours | same |
| Serious AEs | **84/219 = 38.4%** (monotherapy **63/153 = 41.2%**, combination **21/66 = 31.8%**) — reproduced by summing the 36 groups | `adverseEventsModule.eventGroups` |
| "Other AE" 97.7% | **214/219 = 97.7%, an ARTEFACT of a posted `frequencyThreshold` of 0** — every reported term counts. **Not a safety signal.** | `adverseEventsModule.frequencyThreshold` = 0 |
| All-cause deaths | **Not quoted as a safety signal.** The field is all-cause, time frame "up to 363 weeks", metastatic prostate / breast / lung | — |

> ⚠⚠ **A COVERAGE GAP, NOT A NULL.** This trial enrols no sarcoma. It is **not evidence about p300/CBP inhibition in
> round-cell sarcoma in either direction.** Everything below is about the **programme**, not the disease.

### 1.2 What the 36 groups do and do not show — a descriptive read, with its declarations

**The lead's inference ("a programme searching HARD for a therapeutic window") is partly right and needs a qualifier.**
36 reporting groups is **not** 36 distinct schedules: a dose-escalation design generates many groups that differ only in
dose level. What is *not* explained by escalation is the **schedule vocabulary** and the **reformulation**: the group
titles carry once-daily, twice-daily, twice-weekly, three-times-weekly, 3-on/4-off, 4-on/3-off, 5-on/2-off and
10-on/4-off patterns, and a "Modified Formulation" that appears from mid-Part A onward.

**Declared before the run (ADR-0030; script `ae_read.py`, scratch, not committed):** descriptive read of posted
adverse-event counts, **monotherapy groups only** (24 groups, 153 participants at risk); schedule class from the group
**title** only (`CONTINUOUS` = daily/twice-daily with no "days on"/"/Week"; `INTERMITTENT` = any "days on" or "/Week");
estimator = crude proportion with Wilson 95% interval; haematologic term set = thrombocytopenia/platelet,
neutropenia, anaemia, leukopenia, lymphopenia, pancytopenia, febrile (substring); **no detection floor, no
pseudocount, no inferential test** — groups differ by dose, formulation era and Part, so any contrast is **confounded
and reported as descriptive only**.

| Monotherapy, by schedule class (title-derived) | groups | at risk | **any** serious AE | **serious haematologic-term** events |
|---|---|---|---|---|
| CONTINUOUS | 4 | 24 | 10 / 24 = **41.7%** (Wilson 24.5–61.2) | **5 / 24 = 20.8%** (thrombocytopenia 3, anaemia 1, febrile neutropenia 1) |
| INTERMITTENT | 20 | 129 | 53 / 129 = **41.1%** (Wilson 33.0–49.7) | **3 / 129 = 2.3%** (thrombocytopenia 2, anaemia 1) |

**Reading, with its ceiling.** (i) **All-cause SAE burden is the same (≈41%) across schedule classes** — the schedule
change did not lower overall serious-AE incidence. (ii) The **serious haematologic-term rate is ~9× lower on the
intermittent class (5/24 vs 3/129)** — but n = 24 in four groups, the continuous groups are the **earliest, first-in-human
cohorts**, and dose is uncontrolled. (iii) The **larger cohorts are all one schedule** (the 4-on/3-off twice-daily
pattern in Part B1, E1 and E2, n = 15, 16 and 20) — consistent with a **recommended-schedule selection**, but the
sponsor's stated rationale was **not read**. **Confidence 0.35** that the intermittent schedule was chosen to limit
haematologic toxicity; **0.85** that the descriptive numbers above are arithmetically correct.
*Efficacy, read for context only:* RECIST ORR **3 responders in 219** (1 each in Part A+B1 monotherapy n = 109,
abiraterone n = 15, darolutamide n = 8); median rPFS **1.9–3.6 months** across the six outcome groups — in
pretreated metastatic prostate/breast/lung, and **not the endpoint a transcriptional / priming agent is built to be
judged on.** It is **not** an R2 (efficacy-failure) attribution for this phenotype; I assign none.

### 1.3 The band call

| Band | Carried where | My call |
|---|---|---|
| `protocol-v5.md` §7 | **F3** (`NCT04068597`, `NCT03568656`); TT125-802 "CHANGED since v4" | **F3 — unchanged.** |
| `translational-feasibility-layer.md` (2026-12-18) | inobrodib **F2** ("advanced to phase 3"); TT125-802 **F3→F4 (watch)** | **F2 is a molecule-level band for haematology, not this phenotype.** The phase 3 is `NCT07772024` in **multiple myeloma** (read live tonight: RECRUITING, PHASE3, n = 450 ESTIMATED, 0 `sarcoma` strings). |
| Night 20 / register `L-V3-P300-FEASIBILITY-CLOSED` | **F4** for this phenotype | **Relabel to F3.** The layer defines **F3 = "clinical-stage somewhere, no trial open to this disease/geography and no access path"** and **F4 = "discontinued / withdrawn / on hold"**. The inobrodib programme is **neither halted nor withdrawn** — it is in phase 3 — so F4 misuses the scale; the *substantive* fact (no access route) is unchanged. |

**Call: F3 for the p300/CBP arm on this phenotype — it does not move from v5's F3; it moves from night 20's F4 by
relabelling, not by evidence.** **Confidence 0.95** that there is **no registered access route** (below), **0.70** that
F3 rather than F4 is the right label under the layer's own definitions.

**Why the 36-group datum does not move the band.** Feasibility is an **access** axis. The posted results change the
*risk annotation* (a 38.4% SAE rate, a haematologic signal that is schedule-sensitive, an efficacy read that is flat in
non-sarcoma tumours), not *who can reach the drug*. **What it does add is a sponsor-direction inference:** the
programme's live expansion is **myeloma phase 3 (`NCT07772024`) and phase 2 (`NCT07096778`) plus the haematology
study (`NCT04068597`)**, while the only solid-tumour study **completed with no registered successor** (search below).
That **lowers, by my judgement to 0.25, the chance that a solid-tumour or sarcoma route opens within a year**; it does
**not** change today's band. **R-reason: R0 for sarcoma (never developed there).** Not R1 (no biology invalidated),
not R2 (no sarcoma efficacy read), not R4/R5 (`whyStopped` is null; nothing halted).

**Registry search tonight (2027-01-01), a claim about this search (ADR-0026):** `query.intr` =
inobrodib OR CCS1477 OR TT125-802 OR FT-7051 OR CPI-1612 OR GNE-781 OR A-485 → **6 studies**: 3 haematology
RECRUITING (`NCT07772024`, `NCT07096778`, `NCT04068597`), 2 COMPLETED solid-tumour (`NCT03568656`, `NCT06403436`),
1 TERMINATED (`NCT04575766`, FT-7051 in mCRPC, **`whyStopped` "Sponsor Decision"**, 25 enrolled, no results posted;
FT-7051's mechanism class is **`[VERIFY]`** — the registry record names only the code). `query.intr` = p300/CBP/EP300/
CREBBP × `query.cond` = **sarcoma → 0**; × **Ewing → 0**. **Not searched:** EU CTIS, ISRCTN, jRCT, ChiCTR; sponsor
pipeline pages; conference abstracts.

---

## 2. Q2 — Perishable status, re-verified LIVE (2027-01-01 ~00:10–00:50 UTC; perishable from 2027-01-02)

**Method.** `curl` to `https://clinicaltrials.gov/api/v2/studies/<NCT>` (HTTP 200 on every call) and the
`studies?query.*` list endpoint; Federal Register `api/v1/documents/2026-12367.json`; openFDA `drug/label.json`. No MCP
connector used. **`whyStopped` null is reported as null — no stop reason is inferred (ADR-0013).** A re-read of the same
registry on a later date by the same method is **a status refresh, not an independent night (`NO — SAME RUN`).**

| NCT | Agent (class) | `overallStatus` 2027-01-01 | Verified / last submit / last post | `whyStopped` | Phase · n | Sarcoma? | Change vs night 20 (12-30) |
|---|---|---|---|---|---|---|---|
| **`NCT04068597`** | inobrodib / CCS1477 (p300/CBP **bromodomain**), haem. malignancies | **RECRUITING** | verified 2026-12; submit **2026-12-23**; post **2026-12-28** | null | P1/P2 · **250 ESTIMATED**; primary completion **2027-03-31 ESTIMATED** | **0** `sarcoma` strings in the record | **none** |
| **`NCT03568656`** | CCS1477, advanced tumours | **COMPLETED** (primary = completion 2025-07-06 ACTUAL) | verified 2026-07; submit **2026-09-01**; post **2026-09-25**; results first post **2026-09-25** | null | P1/P2 · **219 ACTUAL** · `hasResults` **True** | **0** in the whole record incl. results | **none**; **efficacy/AE modules now read** (§1) |
| **`NCT06403436`** | TT125-802 (p300/CBP **bromodomain**, registry keyword "Bromodomain inhibitor"), Tolremo | **COMPLETED** (primary = completion **2026-06-30 ACTUAL**) | verified 2026-07; submit **2026-07-06**; post **2026-07-07** | null | **P1 only** · **45 ACTUAL** · `hasResults` **False** | **0** | **none** — **the COMPLETED status (which `protocol-v4` recorded as ACTIVE-NOT-RECRUITING) is re-confirmed, not carried** |
| `NCT07772024` | inobrodib + pomalidomide + dexamethasone vs standard therapy, R/R myeloma | **RECRUITING** | post 2026-12-28 | null | **PHASE3 · 450 ESTIMATED** | 0 | new to this specialist's read (listed night 20 at list level only) |
| `NCT07096778` | inobrodib + pom + dex, R/R myeloma | **RECRUITING** | post 2026-09-21 | null | PHASE2 · 100 ESTIMATED | 0 | as night 20 |
| `NCT04575766` | FT-7051 in mCRPC (class `[VERIFY]`) | **TERMINATED** | post 2023-08-09 | **"Sponsor Decision"** | P1 · 25 ACTUAL · no results | 0 | **new to this file** — a second p300/CBP-programme closure signal, **R5-type, biology-silent as registered** |

**Tazemetostat — position re-verified.**
- **Federal Register doc `2026-12367`**, *"Epizyme, Inc.; Withdrawal of Approval of New Drug Application for TAZVERIK
  (Tazemetostat) Tablet, 200 Milligrams"*, published **2026-06-22**, **91 FR 37120** (pp. 37120–37121); the API's `dates`
  field reads verbatim **"Approval is withdrawn as of June 22, 2026."** → **FDA approval of NDA 211723, all three
  indications, withdrawn effective 2026-06-22.** Re-read 2027-01-01.
- ⚠ **openFDA STILL LAGS.** `drug/label.json` (generic_name tazemetostat) returned a label with **`effective_time`
  20260429, `version` 9**, endpoint `meta.last_updated` **2026-12-31** — it still serves a label for a product whose
  approval was withdrawn. **An openFDA-only check misses the withdrawal.**
- **EU: NOT re-verified tonight.** Two guessed EMA / Commission-register URLs returned HTTP 404 — **failed guesses, not
  evidence of anything.** "No EU marketing authorisation has ever existed" is **carried from the lead's 2026-12-27 read of
  the EU Community Register** and stays **F5-EU**, `[VERIFY]` on my side.
- **SYMPHONY-1 `NCT04224493`: `ACTIVE_NOT_RECRUITING`, estimated completion 2029-03-01, n = 599 ACTUAL, last post
  2026-10-05.** **Not stopped — do not say it was.** ⚠ *A tension the registry creates and I do not resolve:*
  **`NCT05023655`** (ARID1A-mutant solid tumours, n = 20) is **TERMINATED**, `whyStopped` verbatim **"Ipsen has
  discontinued all active tazemetostat clinical trials and expanded access programs due to the emergence of a clinically
  unfavorable benefit risk profile for tazemetostat in combination with lenalidomide and rituximab"** (posted
  2026-12-10). The SYMPHONY-1 record was last updated **before** that statement (2026-10-05 < 2026-12-10); a registry lag
  is possible and **no inference is drawn.**
- **Class-level concern:** PMID **42599162** argues the SYMPHONY-1 hematologic second-primary signal is **on-target EZH2
  biology** — `Mechanistic`, a *perspective article*, not trial data; **0.45** class-level (carried, unchanged).
- **Band:** **F5-US / F5-EU.** `R4` **and not cleanly biology-silent for safety** (the sponsor's registered reason is
  combination-specific; the on-target argument is class-level; neither is trial data on the point at issue).
- ⚠ **New to the lens (§5 row 1):** PMID **33089597** — EZH2i + cyclophosphamide in rhabdoid xenografts.

---

## 3. Q3 — Is there ANY spike-in-normalised or ChIP-Rx H3K27ac dataset in this disease family?

**Answer, phrased as a claim about the search (ADR-0026):** *In the GEO series this search reached, **yes for Ewing
sarcoma** — several H3K27ac datasets declare spike-in normalisation in their own sample-processing text, including
**three with a fusion-depletion contrast** (GSE144651/GSE144688, GSE268941, and GSE302426 on file-name evidence
only); **none for CIC-rearranged, desmoplastic small round cell, or BCOR-altered sarcoma** — the CIC-DUX4 and DSRCT
H3K27ac series that were read carry no spike-in token on any metadata line.* **That is not a statement that such
data do not exist for CIC-DUX4 — only that they were not found where I looked.**

### 3.1 Sources searched, exactly

| Source | How | Result |
|---|---|---|
| **GEO** (`db=gds` E-utilities, 2027-01-01) | **6 queries**, disease terms (Ewing, EWSR1, EWS-FLI1, CIC-DUX4 and variants, DUX4, BCOR, DSRCT, round-cell, and cell-line names A673/TC-32/TC71/SK-N-MC/CADO-ES1/RD-ES) × spike terms (spike-in, ChIP-Rx, Drosophila, S2, exogenous, SNAP-ChIP, ICeChIP, H2Av, calibrated, quantitative ChIP, E. coli/yeast) × chromatin data-set types. Counts: disease∧spike (any entry) **87**; ∧ chromatin series **11**; disease∧H3K27ac∧chromatin series **106**; disease∧chromatin series **290**; disease∧ChIP/CUT&RUN/CUT&Tag **37**; disease∧spike∧ChIP-type **14**. Union **376 records → 311 series → 220 with a chromatin cue → 137 disease-relevant** by title/summary. | **Sample-level `!Sample_*` metadata text read for 135 of 137** (`acc.cgi … targ=all&view=brief`; the other two are zero-sample SuperSeries). **38 series carried a spike-type token on a metadata line (before the manual exclusion of false positives listed below); 62 mention H3K27ac; 43 mention H3K27ac and carry none.** |
| **ENCODE** portal API | `type=Experiment` × A673 (37 experiments), SK-N-MC (38), TC71 (26), SK-ES-1 (5), CADO-ES1 (1), "Ewing sarcoma" (27); histone ChIP-seq: **A673 6**, **SK-N-MC 8** | The two H3K27ac experiments (**`ENCSR714TJD` A673**, **`ENCSR835MMN` SK-N-MC**, both released 2016) have **`spikeins_used: []`** on every replicate library (also checked: A673 H3K27me3 `ENCSR747BYL`, H3K4me3 `ENCSR435FGK`). Text search "ChIP-Rx" → 10 experiments, **none in this family** (RXRA and a Drosophila Rx-GFP set). |
| **ArrayExpress / BioStudies** | 13 disease terms, paged; non-GEO-mirror records kept | **26 native ArrayExpress records**; by **title** none is a histone ChIP/CUT&RUN in this family. `"CIC-DUX4"` returns **1** hit in total — the index is thin for this topic. |
| **Full text** (one paper) | PMC10814785 (**PMID 38275898**, the paper behind `GSE248040`) — tag-stripped full text, 74,541 characters | **0** × spike / Spike / calibrat / Drosophila / exogenous; **"CPM-normalized BigWig files were generated using bamCoverage"**. Re-confirms the lead's correction: **0 × BRD4, 0 × EZH2, 0 × CDK4**; H3K27ac ×11, p300 ×78. |

### 3.2 What was found (table: `spikein-series-table.tsv` in this directory)

| Series | System · perturbation | H3K27ac, spike-in evidence read | Fusion contrast? |
|---|---|---|---|
| **GSE144651** (in superseries **GSE144688**) | **A673**, CUT&Tag; **EWS/FLI shRNA knockdown vs control vs rescue**, 2 reps each | processing text: *"BED to spike-in normalized bedgraph … to the number of spike-in reads"* — 6/18 H3K27ac samples (14/74 in the superseries) | **YES, text-declared.** Spike species **not stated** in the fields read — `[VERIFY]` |
| **GSE268941** | **TTC-466** (EWSR1::ERG), CUT&Tag; **EWS::ERG knockdown ± rescue**; 4 biological reps | *"aligned to human (hg19) and spike-in Escherichia coli"*; DESeq2 median-ratio — 12/12 samples | **YES, text-declared** (EWS::ERG, not EWS::FLI1) |
| **GSE302426** | **A673 EWSFLI-AID**, native ChIP; **5-Ph-IAA 24 h vs DMSO**; CDK8i arm | **file names only** ("…H3K27ac_IAA_rep1.**drosophila_spikein_downsampled**.bw"); processing text silent | **PROBABLE** — `[VERIFY]` against the paper / RAW.tar |
| GSE243171 | **TC-32**, ChIP-seq; **siFLI1 vs siNeg** | reads aligned to hg38 **and dm6**; nothing says dm6 counts scaled the tracks | **UNCLEAR** — alignment to a spike genome is not spike-in normalisation |
| GSE144685 | A673, EWS-502, SK-N-MC, TC71; CUT&RUN | H3K27ac bigwigs "spike-in normalized" — 8/32 | **No** (baseline only, no perturbation) |
| GSE181552 | A673, EW8; **ETV6** dTAG 6 h | "adjusted to normalize to the fly spike-in control levels" | **No** (ETV6 loss, not fusion) |
| GSE133154 | A673, TC71; **STAG1/STAG2** KO | 3 H3K27ac samples labelled `_SPIKE` (Active Motif chromatin + antibody) | **No** (cohesin) |
| **GSE165783** | A673; STAG2 loss | **"Drosophila … spike-in … for all non-input samples … with the exception of H3K27ac"** | **NO — explicit exclusion by the authors** |
| GSE224005 · GSE243277 | SK-N-MC (Drosophila S2) · companion series of GSE243171 (S. cerevisiae; cell line not verified) | 1 and 2 H3K27ac samples | No contrast |

**Read and EXCLUDED as false positives of my own regex (recorded so nobody re-finds them):** GSE94480 / GSE94503 /
GSE99959 / GSE108631 — the "E. coli" hit is *"E. coli DNA Pol I large fragment"* in **library-prep** text, not a spike-in;
GSE132709 — boilerplate processing text mentions H3K27ac but the series is **H3K4 methylation**; GSE185132 — spike-in
CUT&Tag for CTCF/EWS-FLI/IgG, **no H3K27ac**; GSE302425 — E. coli spike-in bigwigs for FLI/CDK8 CUT&RUN, **no H3K27ac**;
GSE179720 — **FUS-DDIT3 myxoid liposarcoma**, outside the family (listed in the TSV for completeness only).

**The disease-family rows that matter for the open question — carry no spike-in token on any metadata line:**
**CIC-DUX4** `GSE248040` (44 samples), `GSE248117` (54), `GSE241370` (6, transgenic-mouse model); **DSRCT** `GSE151380`
(AR + H3K27ac, 24), `GSE212977` (87), `GSE248842` (12); **BCOR-altered sarcoma:** no sarcoma chromatin series surfaced at
all (BCOR hits were haematopoietic, ES-cell, T-cell and neuronal series, judged by title).

### 3.3 What this does and does not change

- **It does not rescue `GSE248040`.** Its paper uses **CPM-normalised** tracks and mentions no spike-in, so the lead's
  reading of Sim 55 stands: the **series cannot support a per-locus knockdown contrast**, and a global H3K27ac fall is the
  *predicted* outcome of removing the p300-recruiting fusion, **inseparable from a CPM offset.** I quote **no** Sim 55
  class-I number.
- **It does supply an Ewing (P1) proxy for the size of the offset.** Three public contrasts remove an oncogenic fusion and
  measure H3K27ac with an exogenous reference. **That is the missing calibration, at the wrong rung:** Ewing is **not**
  CIC-DUX4 (Era-B weighting: Ewing-direct up-weighted, CIC-direct discounted to ~D1+D2; neither is a P0 anchor), and the
  fusion-depletion modalities differ (shRNA, siRNA, degron). See **FH-N22.1**.
- ⚠ **Four things I did NOT do:** open any bigwig; count any read; verify any spike species that the metadata did not state;
  read the methods of any paper except PMC10814785. **Every "YES" above is a metadata-level statement by the depositors.**
- **The next unsearched source would be (ADR-0026):** the **full-text Methods of the primary papers behind the remaining
  CIC/DSRCT series** (`GSE248117`, `GSE241370`, `GSE151380`, `GSE212977`/`GSE248842`); then **bioRxiv/medRxiv** preprints
  (unindexed deposits); then **SRA run-level / BioSample attributes** and GEO `RAW.tar` READMEs (which can hold spike-in
  scale factors the SOFT text omits); then **ChIP-Atlas / Cistrome DB**. *Not searched tonight: all of these.*

---

## 4. Q4 — PMID 43260318: *EWSR1 suppression limits … experimental liver fibrosis …*

**Citation (resolved this session via `scripts/pubmed_fetch.py`, query `43260318[uid]`, 1 record):** **PMID 43260318**,
*Frontiers in Pharmacology* 2026; DOI `10.3389/fphar.2026.1930327`; PMC13920294. The Europe PMC path `MED/43260318` **is**
the PMID — the brief's "PMID-unknown" resolves. **Full text read** (PMC efetch, 73,727 characters tag-stripped).

**What it is.** Male C57BL/6 mice (**n = 6/group, three groups: Control, CCl₄ model, CCl₄ + "EWSR1 inhibitor"**), 6 weeks
of CCl₄, inhibitor started **concurrently** with CCl₄; plus **LX-2** hepatic-stellate cells with **siRNA-mediated EWSR1
knockdown before TGF-β1 stimulation**. `Preclinical-Animal` + `Preclinical-Cell`.

**What the "inhibitor" is — and is not.** A **commercial small molecule ("Anti-hepatic fibrosis agent 2, compound 6k")
"reported to target EWSR1"**, orally gavaged. The authors themselves state **its selectivity and off-target effects "have
not been fully characterized," that reduced EWSR1 expression "does not independently demonstrate direct target
engagement,"** and that **EWSR1-independent effects "cannot be excluded."** The *genetic* arm (si-EWSR1) has **no
scrambled-siRNA + TGF-β1 control, no si-EWSR1-alone group, and no second independent siRNA** (all stated as limitations).

**Bears on…**

| Question | Answer | Confidence |
|---|---|---|
| **Tolerability of targeting the FET machinery** | **Nothing.** There is **no inhibitor-alone arm** (Control vs CCl₄ vs CCl₄ + inhibitor), **no si-EWSR1-alone arm**, no viability or proliferation readout at all (zero hits for viability/CCK/proliferation). It measured *disease attenuation in an injured organ*, not *harm in a healthy one*. | 0.90 that no tolerability conclusion can be drawn |
| **What wild-type EWSR1 does** | In this model EWSR1 **rises** in fibrotic liver and activated stellate cells, and reduced EWSR1 is **associated with** lower TNF-α / IL-1β / IL-6, malondialdehyde, α-SMA, fibronectin, TGF-β1 and *total* SMAD3 (not phospho-SMAD3). A **wild-type, non-oncologic** function in inflammation / oxidative-stress / TGF-β signalling is **suggested**, not shown. | 0.40 that this is a direct EWSR1 effect |
| **An epigenetic / chromatin-directed agent** | **Nothing direct.** No histone mark, ChIP, chromatin assay or EWSR1 occupancy is reported; the paper is a cytokine / Western / histology study. | 0.85 |
| **The alkylator axis** | A **weak, mechanistic flag only:** EWSR1 suppression *attenuated apoptosis-associated alterations* (TUNEL, Bax/Bcl-2, cleaved caspase-3) in fibrotic liver. If wild-type EWSR1 loss dampened apoptosis generally, a FET-directed agent could in principle mute apoptosis-dependent killing — but here the direction is confounded by **reduced CCl₄ injury itself** (the authors say the design "cannot distinguish" direct antifibrotic activity from protection against injury). **Call: `UNEXAMINED`** for alkylator response, not `UNTOUCHED`. | 0.10 that it is real for this phenotype |

**Bottom line.** A **tolerability-silent, selectivity-uncharacterised, single-model, n = 6 mouse study** whose only
transferable content is that **wild-type EWSR1 is expressed in a non-tumour mesenchymal cell type and is regulated in
fibrosis.** It **neither supports nor undermines** FET-directed or chromatin-directed targeting. Not carried into the
ranked list; recorded as an **observation** (`[Forward Hypothesis]`-free). **Tier: `Preclinical-Animal` /
`Preclinical-Cell`. Evidence in this tumour: none.**

---

## 5. THE PHENOTYPE LENS — every lead advanced in this file

**The phenotype:** >95% necrosis to first-line VDC/IE; **complete radiographic response of relapsed lung nodules to four
cycles of ifosfamide** (`CASE-BASELINE.md` §1; confounded with setting, and the relapse CR is radiographic, not
pathologic). **Disease-level reasoning only.** Vocabulary: **BLUNT** (a **HAZARD** however good the mechanism looks) ·
**PROTECT** · **UNTOUCHED** (a stated, evidenced absence of interaction) · **UNEXAMINED** (coverage state — nobody looked)
· **UNSUPPORTED** (looked, with a named search, and it failed). `UNEXAMINED` / `UNSUPPORTED` are **never** read as
`UNTOUCHED`.

**Headline.** **No lead advanced tonight is a confirmed blunter and none is a confirmed protector. One is a
HAZARD-CANDIDATE — p300/CBP inhibition, by a route that is not cell-autonomous (delivered dose through overlapping
myelosuppression). Two hazards are carried: IFN-γ/JAK-STAT input and HDAC-inhibitor pre-exposure ordering.** The standing
V3 call (UNTOUCHED, with one PROTECT exception) is **weakened on both limbs**: the PROTECT exception (PRC2→SLFN11) is
**killed on the Ewing branch** and open-but-unmeasured on D1 (`[no direct citation for SLFN11 modulation in CIC-DUX4;
mechanism inferred from the PRC2→SLFN11 literature]`; ADR-0021: SLFN11 IHC carries ≈ 0 EVSI), and **V3's "UNTOUCHED" has no
evidenced-absence basis for any epigenetic DRUG class** — it was a coverage state (the only evidenced UNTOUCHED is row 7's cytotoxic-mechanism-only call).

**Named searches tonight (PubMed, `scripts/pubmed_fetch.py`, 2027-01-01), each × a sarcoma set × an alkylator set
(ifosfamide, cyclophosphamide, mafosfamide, "alkylating agent", temozolomide):**
**L3** p300/CBP/EP300/CREBBP/inobrodib/CCS1477/A-485/"bromodomain inhibitor" → **1 record** (PMID 40070529, a NUT-sarcoma review,
irrelevant). **L1** EZH2/tazemetostat → **5 records**: 42958422 (tazemetostat + PD-1 in epithelioid sarcoma; ifosfamide–
adriamycin an earlier, separate line), 42063695 (rhabdoid series, tazemetostat only a later line), 41451550 (update),
31331120 (epithelioid PDX, separate arms), and **⚠ 33089597 — new relative to night 20's four-record L1**. **Whether it
surfaced because night 20's `[tiab]`-restricted query was narrower than tonight's is not established.** A `[NEW]` query
for epigenetic × the disease family indexed 2026-12-27→2027-01-01 returned **1** record (43246215, UBE3A as a CIC::DUX4
coactivator, already carried).

| # | Lead | Call | Confidence | Basis, with provenance |
|---|---|---|---|---|
| **1** | **EZH2 inhibition** (class) | **UNSUPPORTED for this phenotype** (L1) — with **one non-family datum that leans non-BLUNT** | none on the call; **0.30** that the rhabdoid direction transfers | **PMID 33089597** (*Pediatr Blood Cancer* 2021, PPTC): EPZ011989 + irinotecan / vincristine / **cyclophosphamide** in **six rhabdoid xenograft models** — EZH2i alone "significantly prolonged time to event … but did not induce tumor regression"; adding it to standard agents "significantly improved time to event in at least one model for each … although this effect was observed in only a minority of the combination testing experiments." **`Preclinical-Animal`, P3 (rhabdoid — SMARCB1-deficient, a tumour in which PRC2 *is* a dependency; here 0/27 round-cell lines are EZH2-dependent).** No antagonism reported; abstract-level `[VERIFY]`. **Sub-route:** the *SLFN11*-mediated chemosensitising route is **not available on the Ewing branch** (`L-V3-SLFN11`, 0.20 it transfers); **D1: open and unmeasured → UNEXAMINED.** **Separate non-alkylator hazard stands:** class-level myeloid second-primary signal (42599162, 0.45). |
| **2** | **p300/CBP inhibition** (inobrodib, TT125-802; tools iP300w, A-485) | ⚠ **HAZARD-CANDIDATE via delivered dose — NOT established**; **cell-autonomous: UNSUPPORTED** (L3) | **0.30** (hazard route); none on the cell-autonomous call (**0.70** the search was adequate — 1 irrelevant record) | **(a) Myelosuppression overlap.** NCT03568656 serious haematologic-term events: **5/24 on continuous monotherapy schedules vs 3/129 on intermittent** (§1.2) — a **schedule-sensitive haematologic toxicity** that overlaps the dose-limiting toxicity of ifosfamide-class backbones; if it is on-target it could **lower delivered chemotherapy intensity in a combination**, which would blunt response **without any cell-autonomous interaction**. **No p300/CBPi × cytotoxic-chemotherapy arm exists in that trial** (its combinations are with androgen-receptor agents, olaparib-labelled arm without posted results, and atezolizumab) — so the hazard is a **mechanism-level inference from a non-sarcoma, non-chemotherapy trial**, confounded by dose, Part and baseline marrow reserve in pretreated mCRPC. **(b) Carried immune-arm flag (P3/P4, not sarcoma):** p300/CBP co-activates IFN-γ-driven *Irf1* transactivation (35902886) and chemotherapy-induced MHC-I (33602823), so an inhibitor may remove the **immune arm** of a chemotherapy response even if cytotoxicity is untouched. **(c) HAT- vs bromodomain gap (0.85).** |
| **3** | **BET inhibition** (ZEN-3694 in `NCT05253131`) | **UNSUPPORTED** (night 20 L2; not re-run) | none; 0.65 the search was adequate | Cancer-broad BETi repress NHEJ genes and synergise with WEE1 inhibition in NSCLC (31199520, P4) — a sensitising direction, in a different tumour, without an alkylator. **Carried; not a call.** |
| **4** | **HDAC inhibition — given WITH the standard backbone** | **PROTECT** (support/enhance) | **0.40** it holds in the index phenotype | 41463266 (Ewing; synergy with doxorubicin/etoposide; in vivo romidepsin + IE < IE alone; `Preclinical-Animal`, abstract-level `[VERIFY]`). *Carried from night 20 (not re-run).* Discount: the index tumour is already deeply responsive — an *enhancement* is not obviously the relevant question. |
| **4b** | **HDAC inhibition — given BEFORE a DNA-damaging pair** | **BLUNT — conditional on ordering** | **0.30** | 26571493 (two Ewing lines; vorinostat before SN-38 + temozolomide → weaker cytotoxicity; G0/G1 arrest). Temozolomide is a **methylator**, not an oxazaphosphorine. **Rows 4 + 4b together: DIRECTION-CONFLICTED — NOT UNTOUCHED.** |
| **5** | **DNMT inhibitors** | **UNEXAMINED** | none | Carried; not re-searched. |
| **6** | **EWSR1-directed / FET-machinery agents** (tonight's paper, §4) | **UNEXAMINED** | 0.10 that the apoptosis-attenuation direction is real for this phenotype | 43260318 — no alkylator arm, no inhibitor-alone arm, selectivity uncharacterised. |
| **7** | **The NK-ligand re-routing argument itself** (§1.0) | **UNTOUCHED — for the cytotoxic mechanism only** | **0.70** | No documented PK/PD link between NKG2D-ligand / HLA-E / HLA-B transcription and oxazaphosphorine activation, crosslinking or repair — **an absence of a documented link, not a measurement.** The *immune* arm of the chemotherapy response is `UNEXAMINED`. |
| **8** | *(carried)* IFN-γ / JAK-STAT input | **HAZARD — UNRESOLVED (BLUNT-risk)** | none new | Chronic IFN signalling linked to chemo-resistance (19001271); one Ewing datum says chemosensitivity unchanged (17525260). Not re-opened. |
| **9** | *(carried)* dietary HDAC/DNMT modulators | UNTOUCHED at food level (exposure arithmetic) / UNRESOLVED at supplement level | — | **No dietary or supplement candidate is advanced in this file; `sarcoma-chemo-interactions` was therefore not invoked on any new entry.** |

**Tally (9 rows + 4b).** **BLUNT: 0 unconditional** (row 4b conditional, 0.30). **HAZARD-CANDIDATE: 1 (row 2)**; **HAZARD
carried: 1 (row 8)**. **PROTECT: 0 unconditional** (row 4, 0.40). **UNTOUCHED: 1** (row 7, cytotoxic arm only).
**UNSUPPORTED: 3** (rows 1 cell-autonomous, 2 cell-autonomous, 3). **UNEXAMINED: 3** (rows 5, 6, and the D1-branch SLFN11
sub-route under row 1). **What changed since night 20:** row 2 upgraded from *UNSUPPORTED* to *HAZARD-CANDIDATE* on the
strength of a **posted registry table**, and row 1 gained a **non-family, non-BLUNT** datum.

---

## 6. Forward Hypotheses

Each is `Theoretical` or `Mechanistic`, **never evidence**, with **(a) a magnitude and (b) a confounder it must survive**
stated before any test. **None was run tonight.** All are **disease-level** and say nothing about any person's regimen,
sequence or timing.

### `[Forward Hypothesis FH-N22.1]` — A spike-normalised Ewing fusion-depletion H3K27ac contrast bounds how much of a CPM-space CIC-DUX4 knockdown "contrast" is technical offset
- **Tier:** `Theoretical` (no computation; depositor metadata only). **Tag:** `fusion-confirmed only` — the calibration is
  **Ewing (P1)** and transfers to CIC-DUX4 only through the shared logic that the fusion recruits p300. **Confidence 0.35**
  that the Ewing magnitude is informative for CIC-DUX4 (different fusion, different lines, different modality).
- **Basis.** `GSE248040`'s tracks show `sumData` equal to within 0.01% while `maxVal` falls 102 → 73 → 64 (as reported in
  the brief), which is what CPM normalisation *forces* when a perturbation lowers total signal. Removing a p300-recruiting
  fusion is predicted to lower total H3K27ac at its enhancers. In Ewing, `GSE302426` (AID degron + IAA), `GSE144651`
  (shRNA) and `GSE268941` (EWS::ERG knockdown) each carry an exogenous reference.
- **Prediction (magnitude).** **Spike-calibrated H3K27ac at fusion-bound enhancers falls by ≥ 20% (log₂ ≤ −0.32) on fusion
  depletion, and the CPM rendering of the *same reads* under-reports that fall by ≥ 2-fold.**
- **Falsifier (pre-stated).** **FALSIFIED if the spike-calibrated fall at fusion-bound enhancers is < 10% (log₂ > −0.15), or
  if the CPM/spike ratio of the change is < 1.25** — the CPM offset is then small in the proxy and the "predicted and
  inseparable" premise weakens.
- **Confounder it must survive.** **(i) Spike-ratio variance that is not biology** (IP efficiency, cell-count error, antibody
  lot): H3K27ac at **non-fusion-bound promoters and H3K4me3 at housekeeping promoters in the same samples must move < 10%**,
  or the scaling is not trustworthy. **(ii) Fusion-depletion arrest**: depleting the fusion slows proliferation, and global
  acetylation tracks cell-cycle state (the arrest-vs-direct confound that night 20 §4 hit on *WEE1* and night 21's PMID
  43253589 reached independently) — the effect must **scale with the S-phase fraction or survive an arrest-matched control**.
- **Design.** Public data; declare estimator, threshold, floor and pseudocount **in the script first** (ADR-0030). **Needs
  SRA reads** — the deposited `…spikein_downsampled.bw` tracks are already spike-scaled and cannot give the CPM counterpart;
  what `RAW.tar` contains is `[VERIFY]`. **Why untested:** the CIC-DUX4 series has no spike-in, and the lane was told not to
  reuse Sim 55's numbers.

### `[Forward Hypothesis FH-N22.2]` — p300/CBP bromodomain-inhibitor haematologic toxicity is exposure-schedule-dependent and on-target, so it would lower delivered alkylator-backbone dose intensity
- **Tier:** `Mechanistic`. **Tag:** `fusion-agnostic` in mechanism (haematopoiesis, not the tumour) — **CHECKED only in
  non-sarcoma, non-chemotherapy tumours.** **Confidence 0.30.**
- **Basis.** §1.2: serious haematologic-term events **5/24 (continuous) vs 3/129 (intermittent)** in a trial whose group titles
  show a shift to intermittent schedules; CBP/p300 are required for haematopoietic-stem-cell function `[no direct citation;
  mechanism inferred from the haematopoiesis literature, not fetched tonight]`.
- **Prediction (magnitude).** In a dose- and cumulative-exposure-matched comparison the **continuous:intermittent ratio of
  serious haematologic events is ≥ 3-fold**, and in vitro **CD34⁺ colony formation falls by ≥ 50% at exposures reached on the
  continuous schedule but not the intermittent one.**
- **Falsifier (pre-stated).** **FALSIFIED if the adjusted ratio is < 1.5 with an interval excluding 3**, or if colony formation
  is unchanged (< 20% fall) across the exposure range.
- **Confounder it must survive.** **Baseline marrow reserve and prior cytotoxic exposure** in the pretreated mCRPC/breast/
  NSCLC populations, plus **dose and Part (formulation era)** — first-in-human cohorts differ from later cohorts in more
  ways than schedule. Patient-level data are **not posted**; the test is a sponsor publication or an in-vitro arm, and **the
  combination with an oxazaphosphorine has never been registered.**
- **Disease-level only; not a statement about anyone's therapy.**

### `[Forward Hypothesis FH-N22.3]` — Fusion depletion in Ewing does NOT move class-I promoter H3K27ac, so an H3K27ac-lowering program is not itself a class-I lever on the fusion-positive branch
- **Tier:** `Theoretical`. **Tag:** `fusion-confirmed only`, **Ewing P1**, with **no CIC-DUX4 counterpart** (no spike-normalised series).
  **Confidence 0.40.**
- **Basis.** `L-D1-MHCI-chromatin` argues class-I promoters are competent on D1 and the deficit is transactivator-level;
  `L-V34-NLRC5` makes *NLRC5* the shared suppressed node. If the same holds in Ewing, **fusion removal should leave class-I
  promoter marks alone while changing fusion-bound enhancers.**
- **Prediction (magnitude).** In the spike-calibrated tracks, **|Δlog₂| < 0.20 at ≥ 4 of the 6 class-I promoters** (*HLA-A*, *HLA-B*, *HLA-C*, *B2M*, *TAP1*, *NLRC5*) **while ≥ 70% of fusion-bound enhancers fall ≥ 0.32.**
- **Falsifier (pre-stated).** **FALSIFIED if ≥ 3 of the 6 promoters move by ≥ 0.40 in either direction** — then fusion
  removal *does* rewrite class-I chromatin in Ewing and a chromatin lever is live there.
- **Confounder it must survive.** **Interferon tone**: class-I promoter H3K27ac is interferon-sensitive and fusion depletion
  changes the IFN signature, so the result must **survive an IFN-signature covariate**, and must **not reuse any Sim 55
  class-I number** (its adequacy gate failed). Must be **pre-registered with ADR-0030 declarations** before any track is opened.

---

## 7. What I Could Not Establish

- **The spike-in result is metadata, not data.** No bigwig or read was opened; spike species was stated for only some series;
  the file-name-only (GSE302426) and alignment-only (GSE243171) rows are **not** confirmed spike-in normalisation. **A "no
  spike-in token" row means the metadata line did not say so — the paper's Methods may.** Only **one** paper's full text
  (PMC10814785) was read.
- **Whether a CIC-DUX4 or DSRCT spike-in H3K27ac series exists.** Not found where I looked; the next sources are named in §3.3.
- **What `NCT03568656`'s 36 groups were *for*.** No protocol text or sponsor rationale was read. The schedule-selection reading
  is **0.35**. The title-based schedule classification is mine, has 4 continuous groups (n = 24), and is **confounded by
  dose, Part and era.**
- **Anything about p300/CBP inhibition in sarcoma.** The trial enrols none. **Coverage gap, not a null, in both directions.**
- **The EU position of tazemetostat** (not re-read; two guessed URLs 404'd), **valemetostat's approval status anywhere**, and
  **FT-7051's mechanism class** (`[VERIFY]`).
- **Whether the SYMPHONY-1 registry record lags Ipsen's termination statement** — two true registry texts, no inference.
- **What the 33089597 abstract leaves out:** which of the six rhabdoid models, how many of the combination experiments
  improved, and whether cyclophosphamide was the responsive partner. Abstract-level `[VERIFY]`.
- **The sign of the net V3→V4 bridge** (NK missing-self vs CD8/NKG2D vs the NKG2A brake) and **any surface peptide–MHC-I datum.**
- **Red-team pass (one, ADR-0017).** *Load-bearing assumption:* that **CPM normalisation is what makes `GSE248040`
  un-contrastable** — if the lead's reading of Sim 55 is wrong, FH-N22.1 is moot. *Disconfirmation:* the strongest evidence
  **against** "Ewing calibrates CIC-DUX4" is that the two fusions recruit different cofactors and the Ewing arrest biology
  differs; I searched hard for Ewing spike-in series (137 series) and **not** for the counter-claim, so the 0.35 is a prior,
  not a measurement. *Alternative outside my lane:* the haematologic signal (row 2) may be a **V2-lane** question (dose-delivery
  and marrow protection) rather than a V3 one — flag to the orchestrator; **not** forced into V3. *Flip test:* if the p300/CBP
  haematologic signal is **not** on-target, row 2 collapses back to `UNSUPPORTED`; the band call (F3) survives either way.
  *Steer audit:* the brief's framing ("a programme searching hard for a window") was **tested, not confirmed** — it needed the
  36-groups-are-not-36-schedules qualifier, and the SAE-by-schedule table did **not** show a lower overall SAE rate.

## Atypical-case notes

- **`fusion-confirmed only` (silent on ~0.64 of the posterior — i.e. fusion-negative cases):** the p300/CBP-on-fusion
  mechanism (p300 is recruited *by* the fusion), FH-N22.1 and FH-N22.3 (Ewing-fusion depletion), the WEE1/CCNE1 axis (carried).
- **Fusion-agnostic in mechanism, CHECKED only on Ewing / non-sarcoma systems:** HDACi, EZH2i, BETi effects; the haematologic
  overlap of row 2 (FH-N22.2) is a property of the *host*, not the fusion — it applies to fusion-negative cases **if** a
  p300/CBP inhibitor were ever combined with a cytotoxic backbone, which is **unregistered**.
- **Fusion-agnostic by construction:** the V3→V4 NK-ligand trade-off (§1.0) — but **measured on two Ewing lines only.**

## 8. PROPOSED REGISTER ROWS (not written to the register — owner/orchestrator to apply)

| Proposed ID | Claim | Night | Confidence (basis) | Tier | Independent of prior night? | Falsifier | Status |
|---|---|---|---|---|---|---|---|
| **L-V3-P300-BAND-N22** | The p300/CBP arm is **F3 for this phenotype** (relabelled from night 20's F4; unchanged from v5 §7's F3); the F2 in the feasibility layer is molecule-level for myeloma | 22 | 0.95 no access route; 0.70 label | — | **`NO — SAME RUN`** (registry refresh) | A registered solid-tumour/sarcoma p300/CBP study recruiting | update to `L-V3-P300-FEASIBILITY-CLOSED`; **the register should reconcile F-labels across v5 §7 / feasibility layer / night 20** |
| **L-V3-P300-36GROUPS** | `NCT03568656` reports 36 AE groups (8 registered arms); SAE 84/219 = 38.4%; schedule-independent overall SAE (41.7% vs 41.1%) | 22 | 0.85 arithmetic; 0.35 on "window-searching" | `Clinical-Trial` (registry) | data (results module newly posted) | Sponsor protocol text giving a different rationale | `OBSERVATION` — **not a finding about sarcoma** |
| **L-V3-P300-HEME-SCHEDULE** | Serious haematologic-term events 5/24 continuous vs 3/129 intermittent in p300/CBPi monotherapy | 22 | **0.30** hazard route | `Mechanistic` | data | Adjusted ratio < 1.5 (FH-N22.2) | `EXPLORING`; **lens: HAZARD-CANDIDATE**; consider V2 hand-off |
| **L-V3-SPIKEIN-EWING** | Spike-in-declared H3K27ac series exist in Ewing lines incl. 3 fusion-depletion contrasts; **none found for CIC-DUX4 / DSRCT / BCOR** | 22 | **0.85** the search was adequate at metadata level | — | method | A spike-in CIC-DUX4 H3K27ac series in a source not yet searched | `OBSERVATION` — **claim about the search (ADR-0026)** |
| **L-V3-EZH2-CYCLO-RHABDOID** | EZH2i + cyclophosphamide in rhabdoid xenografts: no antagonism reported; minority of combinations improved (PMID 33089597) | 22 | 0.30 transfer | `Preclinical-Animal` (P3) | method (new query) | Any Ewing/CIC EZH2i × oxazaphosphorine test | `OBSERVATION` — refines night 20's `L-V3-EPI-ALKYLATOR-UNSUPPORTED` for the EZH2 row |
| **L-V3-FT7051** | A second p300/CBP-programme study (`NCT04575766`) terminated "Sponsor Decision" (class `[VERIFY]`) | 22 | 0.90 registry read | — | data | — | `OBSERVATION` |
| **L-V3-EWSR1-LIVER** | PMID 43260318 is tolerability-silent; no chromatin readout; selectivity uncharacterised | 22 | 0.90 | `Preclinical-Animal` | method | A compound-alone arm in healthy mice | `OBSERVATION` |
| **L-V3-FH-N22.1 / .2 / .3** | as §6 | 22 | 0.35 / 0.30 / 0.40 | `Theoretical` / `Mechanistic` | n/a | as stated | `EXPLORING` (pre-registered, not run) |

## 9. Grounding and verification record

- **Grounding:** `scripts/openmed_ner.py --team v3-epigenetic --text-file <one-line entity list> --format tsv` — **exit 0,
  99 rows, 55 of 58 entities returned a span** (three models: oncology, pharma, protein) → `epigenetic-grounding.tsv`
  (entity list: `entities-epigenetic.txt`). **No span for `thrombocytopenia`, `anaemia`, `neutropenia`.** A first run fed the
  list newline-separated and produced a malformed TSV (multi-line cells); it was **discarded and re-run** on a one-line
  list. **Grounding is not fact-checking and not tiering.**
- **PMIDs printed in this file that came from NCBI this session via `scripts/pubmed_fetch.py`:** **43260318** (title, abstract,
  journal, DOI, PMC ID — 1 record), **33089597**, **42958422**, **42063695**, **41451550**, **31331120**, **40070529**, **43246215**,
  and **38275898** (resolved by `pubmed_fetch` query and by `elink` from GEO record 200248040; full text PMC10814785 read).
  **PMIDs carried from earlier nights without a fresh fetch (each `[VERIFY]` if load-bearing):** 42599162, 41299516,
  35902886, 33602823, 19001271, 17525260, 41463266, 26571493, 31199520, 40093518, 35315355, 40760094, 43253589, 40478628.
- **Registry / regulator reads (all 2027-01-01 UTC, HTTP 200):** `clinicaltrials.gov/api/v2/studies/{NCT04068597,
  NCT03568656, NCT06403436, NCT07772024, NCT07096778, NCT04575766, NCT04224493, NCT05023655}`; list query for the p300/CBP
  agent set; Federal Register `2026-12367`; openFDA `drug/label.json`.
- **Method declaration (ADR-0030):** the only computation is the descriptive adverse-event tally in §1.2 (declarations
  stated there, written before the run; scratch script `ae_read.py`, not committed). No Sim was run; no `findings-ranking.md`,
  `leads-register.md` or `sims/00-INDEX.md` edit; nothing under `.claude/` written.

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, not a testing or treatment
recommendation. **Clinical status:** p300/CBP inhibitors — **experimental** (no approval anywhere; no sarcoma study);
tazemetostat — **FDA approval withdrawn effective 2026-06-22**, no EU authorisation ever; EZH2/BET/HDAC inhibitors — **no
approved indication in this disease**. **Revisit when:** a p300/CBP study registers a sarcoma condition; a spike-in H3K27ac
series appears for CIC-DUX4; or `NCT03568656`'s sponsor publishes its schedule rationale.*
