# V3 Synthetic-Lethality Specialist — Dependency Map, Run 6 Refresh (2026-12-26)

**Summary.** Refreshes the 2026-06-14 dependency map (`v3/synthetic-lethality.md`) for a small round-cell sarcoma,
CIC-like / Ewing-like, **no confirmed fusion** (`CASE-BASELINE.md`, Era B): BRD4/BET, PRC2/EZH2, the CDK4/CCND1 axis, the
CIC-branch G1/S and replication-stress axis, MCL1, and two families that were not in the June file (transcription-machinery
dependencies; GPX4/ferroptosis). **Deliberately excludes:** ASO/PROTAC pipeline detail, differentiation therapy, the
p300/CBP writer-level target beyond its V3→V4 flag (other specialists), any assessment of any individual's regimen, and
anything dosing- or timing-shaped (`SCOPE.md`). Research simulation / hypothesis generation only — **not medical advice, not a
testing or treatment recommendation.**

**Confidence: medium on what is listed, low on transfer to the index phenotype.** Every dependency *number* below is either a
real-data computation I re-ran this session (gate passed first) or a record fetched live from NCBI / ClinicalTrials.gov /
openFDA; but **every CRISPR number is an Ewing-proxy (P1) number — there is no CIC-DUX4 CRISPR screen — and this phenotype has
no P0 anchor.**

---

## 0. Read first

**0.1 Scope.** The unit of analysis is a disease phenotype. The 2026-06-14 file contained text that applied dietary-compound
screens to "this patient's" current regimen. **That construction is the one `SCOPE.md` boundary 1 forbids and it is not carried
forward** (ADR-0028; `protocol-v5.md` §8). Documented pharmacology appears below as literature only; anyone with a question
about a real regimen needs the treating oncologist and hospital pharmacist, who hold the medication list, organ function and
cycle timing.

**0.2 Driver state.** D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306 (overlapping 90% CIs; `CASE-BASELINE.md` §3). Do not read
this file as a CIC-DUX4 file or as an Ewing file. CIC-class-direct evidence is discounted to ~D1+D2 (~0.42), not excluded;
Ewing evidence is P1.

**0.3 The two standing biases that touch every number here (stated once).**
- **ADR-0029.** The DepMap CRISPR set contains **27 Ewing lines and 0 CIC-DUX4 lines** (computed this session, §2.1). Every
  dependency number in this file is therefore **an EWING / P1 claim by construction**; the CIC-DUX4 branch is **blocked, not
  zero**. Where I could split (expression only), the three CIC-DUX4 values are given individually (§2.2).
- **CD99-high / persister bias** (`protocol-v5.md` §9 item 7). Established round-cell lines are the chemo-sensitive bulk and are
  systematically biased away from the persister reservoir that `CASE-BASELINE.md` §4 names as the compartment that matters.
  Every cell-panel dependency inherits this.

---

## 1. Genuinely new since 2026-06-14, versus unchanged — per dependency

"New" = **published after 2026-06-14** (checked against NCBI `sortpubdate`/`epubdate`) *or* a status I could only read today.
"New to this file" = older than the cutoff but absent from the June map (reported separately so it is not passed off as new).

| Dependency | Genuinely new since 2026-06-14 | New to this file only (older) | Unchanged |
|---|---|---|---|
| **BRD4 / BET** | Nothing in CIC-rearranged sarcoma. BETi sarcoma trials re-read live (§6). | DTP-escape preprint in Ewing (PMID 40949973, 2025-09) | **Pan-essential, non-selective** (re-run: Chronos −0.962, selectivity +0.009). **No CIC-DUX4 BETi dose-response located.** |
| **CDK4 / CCND1** | Ribociclib + PI3K-inhibitor synergy, G0/G1 arrest, "minimal effect on viability" alone (PMID 42314514, epub 2026-06-18) | **Phase 2 palbociclib + ganitumab, relapsed Ewing: 0/10 responders** (PMID 37306107, 2023); **CAMPFIRE randomized results posted 2026-03-12** (§3.1); chr8/4E-BP1 biomarker (PMID 41100815, 2025-10) | CDK4 remains the most Ewing-enriched dependency in the panel (−1.530; selectivity −0.765). **The June "limited in vivo effect of palbociclib in CIC-DUX4" claim is unsupported** (§5). |
| **CIC-branch G1/S & replication stress** (CCNE1–CDK2, WEE1, POLE) | **CDK2 + CDK9 co-inhibition in CIC::DUX4 *and* CIC::NUTM1 patient-derived models** (PMID 42972022, 2026-10-07); in-vivo DDK + WEE1 + irinotecan in Ewing (PMID 43046312, 2026-11-18) | POLE as a CIC::DUX4 target (PMID 40760094, 2025-08); WEE1 patient-derived CDS (PMID 35315355, 2022); JCI 2019 CCNE1–CDK2 now PMID-verified (31329165) | WEE1 pan-essential (−2.581, 100% of all lines) |
| **Transcription-machinery** *(not in June file)* | **Minnelide** (RNA Pol II, via XPB) selective in CIC::DUX4 lines + GEMM (PMID 42302177, 2026-06-16); **ecubectedin / PM54** CIC PDX regression (PMID 42600063, issue 2026-09) | BTX-A51 (CK1α + CDK7/9) **trial naming CIC-rearranged sarcoma, NCT06414434** (start 2024-09) | CDK9 / CDK7 / ERCC3 are pan-essential in the Ewing proxy (§2.1) |
| **MCL1** | **S64315 phase 1: no objective responses, cardiac DLTs** (PMID 42503467, epub 2026-07-26); **MIK665 cardiac signature in humanised-MCL-1 mouse** (PMID 42609134, 2026-08-18); whole direct-MCL1i trial landscape re-read live (§6) | AZD5991 phase 1 troponin findings (PMID 39167622, 2024) | Both 2025 *Nat Commun* tumoroid papers (40841513, 40841360) unchanged; driver-contingent HOLD stands |
| **PRC2 / EZH2** | **Tazemetostat–GD2 work: model-dependent GD2 induction; T-cell proliferation impaired** (preprint 42539056, 2026-07-24); tazemetostat + entinostat enhances GD2 (PMID 42962070, 2026-10-30) | — | **Not a survival dependency** (re-run EZH2 +0.010, 0/27). Kill of `L-V3-PRC2dep` reproduces exactly. |
| **SLFN11 / PARP-TOP1** | SLFN11 CRISPRa sensitises Wilms/osteosarcoma/medulloblastoma lines to cisplatin and talazoparib, with **tumour-type-specific (positive/negative/neutral) outcome associations** (PMID 42686854, epub 2026-09-02); talazoparib cGAS/STING in Ewing (PMID 42392399, issue 2026-10-01) | **Olaparib + irinotecan phase I/II: ORR 9.1% overall, Ewing cohort 6.3%** (PMID 41591981, 2026-04); EWS::FLI1–DHX9 R-loop mechanism of TOP1-poison sensitivity (PMID 40721661, 2025-10); trabectedin + low-dose irinotecan phase 1/2, ORR 33% (PMID 41991689, 2026-06-01) | *SLFN11* at assay floor in all three CIC-DUX4 lines — reproduces v5 exactly (§2.2) |
| **GPX4 / ferroptosis** *(not in June file)* | **Independent DepMap-derived report that Ewing lines are selectively GPX4-vulnerable; FSP1 modulates the response** (PMID 42865994, 2026-09-28) | Persister–GPX4 (PMID 29088702, 2017) is class-level, never tested in this family | — |

**Honest net.** On BRD4 and PRC2 the answer is **"no change since June"** and I say so plainly. The substantive movement is
(i) a *new family* of CIC-rearranged-specific transcription-machinery findings, (ii) a *clinical reality check* on the CDK4 and
PARP/TOP1 classes that the June file and v5 §6 did not carry, (iii) MCL1's feasibility picture, and (iv) a GPX4 result that
**complicates** a standing layer (§3.6).

---

## 2. Computation record (ADR-0029 / ADR-0030) — what I ran and did not run

Scratch scripts live in `/tmp/sl_depmap/` (not committed, per instruction). Declarations were written in each script's
docstring **before** the computation. Source: **DepMap 24Q4 Public, figshare 27993248 v1**, files `51065297` (Model.csv),
`51064667` (CRISPRGeneEffect.csv), `51065489` (OmicsExpressionProteinCodingGenesTPMLogp1.csv), accessed 2026-12-26. Whole files
were downloaded; **sha256 computed this session** and equal to those recorded in `sims/02` (`b7a0c138…`, `3d8f3ec6…`) and
`sims/14` (`2a71dc94…`) — a provenance check, nothing more. 24Q4 was chosen for comparability with the repository's sims; **it
is not the latest DepMap release, and later releases were not searched** (§8).

### 2.1 CRISPR dependency panel — Ewing proxy, n = 27, CIC-DUX4 n = 0

**Declared estimators.** `ewing_mean` = arithmetic mean of Chronos gene effect over the 27 Ewing lines; `selectivity` =
`ewing_mean − all_mean`, with `all_mean` over **all** lines **including** Ewing (Sim 2's convention); `dependent` = gene effect
< −0.5 (Sim 2's convention). No pseudocount applies (Chronos is not a count). No p-values (27 vs ~1,100; descriptive).
Labels: *Ewing-selective* = selectivity ≤ −0.30 **and** ≥ 50% of Ewing lines dependent (anchored on Sim 2's calls: CDK4 −0.77,
CCND1 −0.49, IGF1R −0.42, MYC −0.35 enriched; WEE1 −0.13, BRD4 +0.01 not). *Pan-essential* flag = ≥ 50% of **all** lines
dependent. **A gene can carry both** — Ewing-selective *in degree* is not selective *in kind*.

**Adequacy gate, evaluated first — PASS.** Reproduces Sim 2's nine published Ewing means to ≤ 0.005 with n = 27 (WEE1 −2.581,
MYC −2.095, CDK4 −1.530, CCND1 −1.467, BRD4 −0.962, IGF1R −0.730, CDK6 −0.048, CCND2 −0.033, EZH2 +0.010). **The CIC-DUX4
ModelIDs (ACH-000772 TE 441.T, ACH-002795, ACH-002796) are in `Model.csv` and absent from the 1,178-line CRISPR matrix.**

| Gene | Ewing mean | Ewing % dep (<−0.5) | All-lines % dep | Selectivity | Reading |
|---|---|---|---|---|---|
| **CDK4** | −1.530 | 88.9 | 66.7 | **−0.765** | Ewing-selective (degree); also dependent in 2/3 of all lines |
| **GPX4** | −1.569 | 100 | 70.5 | **−0.736** | Ewing-selective (degree); **27/27 lines dependent** |
| **CCND1** | −1.467 | 88.9 | 64.9 | −0.485 | Ewing-selective (degree) |
| **IGF1R** | −0.730 | 70.4 | 21.3 | −0.415 | Ewing-selective, **not** pan-essential |
| MYC | −2.095 | 100 | 94.8 | −0.352 | modest enrichment on a pan-essential gene |
| CDK7 / ERCC3 / CDK9 | −2.016 / −1.524 / −1.508 | 100 | 99.9 / 99.8 / 99.4 | −0.247 / −0.058 / −0.060 | **pan-essential** |
| WEE1 / CHEK1 / ATR | −2.581 / −1.896 / −1.462 | 100 | 100 / 100 / 99.2 | −0.126 / −0.005 / −0.109 | pan-essential |
| POLE / DHX9 / TOP1 | −1.403 / −1.348 / −1.014 | 100 | 100 / 99.2 / 97.9 | +0.117 / −0.146 / −0.012 | pan-essential |
| BRD4 | −0.962 | 100 | 95.2 | +0.009 | pan-essential, non-selective |
| MCL1 / BCL2L1 | −0.953 / −0.942 | 77.8 / 77.8 | 70.7 / 84.6 | −0.155 / +0.118 | **both broadly required; neither Ewing-selective** |
| CDK2 | −0.559 | 63.0 | 68.8 | +0.119 | not selective |
| CCNE1 | −0.136 | 0 | 7.4 | +0.061 | **not a dependency in Ewing** |
| CDK6 / CCND2 / CCND3 | −0.048 / −0.033 / −0.127 | 0 | 50.5 / 5.7 / 14.2 | +0.541 / +0.105 / +0.193 | not dependencies |
| EZH2 / EED / SUZ12 | +0.010 / −0.168 / −0.418 | 0 / 18.5 / 37.0 | 7.0 / 15.2 / 45.2 | +0.096 / +0.021 / +0.065 | **no PRC2 dependency** (kill reproduces) |
| EP300 / CREBBP | −0.301 / +0.151 | 22.2 / 0 | 28.4 / 7.6 | +0.011 / +0.180 | EP300 modest, ≈ pan-cancer; CREBBP none |
| ARID1A / SMARCA4 / SMARCB1 | −0.209 / −0.406 / −0.862 | 7.4 / 40.7 / 88.9 | 15.4 / 24.6 / 83.3 | +0.027 / −0.098 / −0.042 | ARID1A not required |
| SLFN11 / PARP1 | +0.170 / −0.185 | 0 / 0 | 0 / 2.5 | +0.189 / −0.001 | **SLFN11 loss is a mild fitness gain** (reproduces v5) |
| AIFM2 (FSP1) / SLC7A11 | +0.031 / +0.133 | 0 | 0.6 / 1.5 | +0.025 / +0.061 | **not dependencies** |
| CIC / ETV4 / ETV5 | +0.043 / −0.032 / +0.138 | 0 | ≤ 0.6 | ≈ 0 | not dependencies |

*Estimator note (ADR-0030).* v5 reports *SLFN11* as "+0.170 vs −0.024" (round-cell vs **other** lines); mine is Ewing vs **all**
lines including Ewing (−0.019). **A different comparator is a different quantity, not a failed reproduction**; the +0.170 matches.

### 2.2 Expression branch split — Ewing n = 24 vs the three CIC-DUX4 lines individually

**Declared:** unit `log2(TPM+1)` as shipped (the **+1 is the file's own pseudocount, not the +0.5 of nights 11+**, so these deltas
are not directly comparable to a +0.5 contrast); group statistic = **median** over Ewing; "at/near floor" = ≤ 1.0 (anchor: the
register's KMO row, "23/24 Ewing lines above 1.0"); "branch differs" = all three CIC values on one side of the Ewing median **and**
|median-CIC delta| ≥ 1.0. **Gate, first — PASS:** *SLFN11* CIC = 0.275 / 0.029 / 0.903 vs Ewing median 6.512 (matches v5 §1.1), and
**0/5** housekeeping controls (*ACTB, GAPDH, RPL13A, TBP, PPIA*) place all three CIC lines below the Ewing median. The CIC target
program is present as a line-identity control (*ETV4* 10.136 / 9.347 / 9.135 vs 0.138; *ETV5* 8.705 / 8.996 / 8.948 vs 2.493).

Order within each cell: **TE 441.T / NCC-CDS1-X1-C1 / NCC-CDS1-X3-C1**.

| Gene | Ewing median [min–max] | The three CIC-DUX4 lines | Branch differs? | Why it matters |
|---|---|---|---|---|
| *CDK4* | 8.247 [7.21–9.21] | 7.974 / 7.549 / 7.639 | no (all below median, **inside Ewing range**) | substrate present on the CIC branch |
| *CDK6* | 0.298 [0.00–1.85] | 0.433 / 0.084 / 0.014 | no — **all three at floor** | CDK4-not-CDK6 logic carries over |
| *CCND1* | 8.970 [7.14–10.26] | 8.087 / 7.609 / 7.529 | **yes** (all lower, −1.36) | still expressed |
| *CCND2* | 2.348 [0.00–4.86] | **5.060 / 7.300 / 7.391** | **yes — all above Ewing max** (+4.95) | the D-cyclin on the CIC branch |
| *CCNE1* | 3.121 [1.41–4.55] | **5.865 / 4.916 / 5.400** | **yes — all above Ewing max** (+2.28) | CIC-DUX4 target; **not a dependency in Ewing** |
| *CDK2* | 6.198 [4.83–6.81] | 5.573 / 4.757 / 5.210 | no (+0.99) | |
| *RB1* | 4.497 [2.14–5.53] | 1.986 / 3.256 / 3.366 | **yes** (all lower, −1.24; first below Ewing min) | CDK4/6i need RB1 *function*; expression is not function |
| *CDKN2A* | 4.011 [0.00–7.29] | 4.159 / 3.591 / 2.811 | no | not lost in these three |
| *POLE* | 5.592 [3.84–7.44] | **9.958 / 8.148 / 8.228** | **yes — all above Ewing max** (+2.64) | consistent with PMID 40542203 / 40760094 |
| *MCL1* | 5.881 [4.81–6.85] | 6.343 / 6.071 / 6.653 | no (+0.46) | |
| *BCL2L1* | 4.495 [3.56–5.19] | **3.960 / 3.131 / 3.339** | **yes** (all lower, −1.16; two below Ewing min) | **MCL1-high / BCL-XL-low state** |
| *GPX4* | 8.041 [7.37–8.95] | 8.232 / 6.976 / 7.157 | no (mixed) | |
| *AIFM2* (FSP1) | 2.215 [0.46–4.54] | **0.934 / 0.740 / 0.585** | **yes — all at floor** | no FSP1 backup on this branch (expression only) |
| *EZH2* | 6.409 [5.13–8.36] | 5.750 / 3.745 / 4.609 | **yes** (all lower, −1.80) | |
| *ARID1A* | 5.327 [4.20–6.90] | 4.823 / 3.837 / 3.108 | **yes** (all lower, −1.49) | consistent with recurrent *ARID1A* loss in tumoroids |
| *DHX9* | 7.867 [6.85–8.34] | 7.423 / 6.687 / 6.652 | **yes** (all lower, −1.18) | |
| *MYC, BRD4, EP300, CREBBP, WEE1, TOP1* | — | mixed | no | |
| *SLFN11* | 6.512 [5.07–8.25] | 0.275 / 0.029 / 0.903 | **yes — complete separation, all at floor** | reproduces v5 |

**n = 3 is a direction.** 3.4 × 10⁻⁴ is the attainable floor at 24-vs-3 and means complete separation, not a probability. These
are cell-line transcripts: **no protein, no function, and no dependency** (the CIC lines have no CRISPR data).

---

## 3. Dependencies, ranked by what survives scrutiny

Rank is by *defensibility of the claim as written for this phenotype* (tier, then Directness, then feasibility), not by
biological interest. Forward-lane items are in §7 and are never pruned by this ordering.

### 3.1 CDK4 (± CCND1) — the strongest Ewing-proxy dependency, with a **negative-leaning clinical record** and an unresolved CIC-branch cyclin

- **Mechanism.** CDK4–cyclin D phosphorylates RB1 and releases E2F-driven S-phase entry; CDK4/6 inhibitors re-impose G1 arrest.
  The genetic dependency is **CDK4-specific**: CDK6 is not required (0/27) and sits **at the assay floor in all three CIC-DUX4
  lines**. [`Mechanistic`]
- **Evidence in Ewing (P1).** Re-run: *CDK4* −1.530 (24/27 dependent), *CCND1* −1.467 — reproduces Sim 2. Independent
  super-enhancer/shRNA/small-molecule screen: PMID 26337082. Preclinical abemaciclib activity: PMID 30131386. **Tier:
  `Preclinical-Cell` (strong) → `Clinical-Trial` (negative-leaning).**
- **Clinical translation in Ewing (new to this file; read in full as registry/abstract).** (a) **Phase 2 palbociclib + ganitumab
  in relapsed Ewing: 10 evaluable, 0 objective responses, 3 stable > 4 cycles, 6-month PFS 30%; study closed on drug supply**
  (PMID 37306107). (b) **CAMPFIRE (`NCT05440786`), randomized abemaciclib + irinotecan/temozolomide vs irinotecan/temozolomide
  in relapsed Ewing; results posted to ClinicalTrials.gov 2026-03-12:** n = 30 vs 16; median PFS by blinded central review
  **2.79 mo (95% CI 1.74–13.32) vs 2.89 mo (1.25–5.13)**, HR 0.639 (0.282–1.449), p = 0.281; ORR **10.0% vs 25.0%**.
  **Inconclusive and underpowered, not positive and not a clean negative.** It is registry-posted; **I found no peer-reviewed
  publication of it** (PubMed query returned only the 2018 preclinical paper) → `[VERIFY]` as a publication. (c) Ribociclib alone
  produces G0/G1 arrest with "minimal effect on Ewing cell viability" (PMID 42314514) — consistent with a **cytostatic, bulk-
  cycling** mechanism.
- **CIC branch (ADR-0029 split, §2.2).** The substrate exists (*CDK4* 7.55–7.97, inside the Ewing range) but **the cyclin
  partner differs**: *CCND2* is **above the Ewing maximum in all three lines** (5.06 / 7.30 / 7.39 vs Ewing median 2.35) and
  *CCNE1* likewise, which fits the mouse literature (*Ccnd2* via ETV4/PEA3, PMID 28404587). Whether the **CCND1** dependency
  transfers is therefore **not shown**; *CDK4* itself is the shared kinase. *RB1* transcript is lower in all three lines.
  **"Driver-robust (1,1,1,1,1)" in the June file was an assumption, not a check; it is now: *CDK4 is expressed on both branches,
  its dependency on the CIC branch is unmeasured*.**
- **Corrected claim.** June said palbociclib had "limited effect in vivo" in a CIC-DUX4 model `[VERIFY]`. The only retrievable
  CIC-DUX4 + palbociclib abstract (PMID 28404587, mouse CDS) says **"palbociclib … also blocked the growth of mouse CDS"** and does
  not say in vitro or in vivo. **The "limited in vivo effect" claim has no source I could find and is withdrawn** (the entailment
  model scored the claim *entailed* at 0.67 against that abstract — a wrong answer, which is what the reading-order boundary is
  for; I re-read the abstract).
- **Standing caveat, now central.** CDK4/6i act on the **cycling bulk**, which chemotherapy has already handled; they do not
  reach the slow-cycling persister reservoir (`CASE-BASELINE.md` §4). Nothing new this session changes that.
- **Clinical drug / status (verified 2026-12-26).** Palbociclib (IBRANCE NDA207103/NDA212436), ribociclib (KISQALI NDA209092),
  abemaciclib (VERZENIO NDA208716): openFDA `drugsfda` marketing status **"Prescription"**; approved indications are breast
  cancer and were **not re-read** this session `[VERIFY]`; **no sarcoma indication is asserted.** EMA not checked `[VERIFY]`.
  Sarcoma/Ewing trials live today: `NCT05440786` ACTIVE_NOT_RECRUITING (posted 2026-10-20); `NCT04040205` abemaciclib, CDK-pathway-
  altered bone/soft-tissue sarcoma, RECRUITING (2026-07-28); `NCT03155620` NCI-COG Pediatric MATCH, ACTIVE_NOT_RECRUITING
  (2026-11-24). **Feasibility F1 (breast label, off-indication) / F2 (trials).** `[re-verify]`.
- **Dietary modulator — fisetin / genistein (carried, not re-researched).** Reported CDK4-suppressing activity in cell lines
  [`Preclinical-Cell`]; **exposure mismatch:** the effective concentrations are in the micromolar range and circulating forms are
  largely conjugated metabolites, far below what reported dietary intake gives (the June file's specific ranges were uncited and are
  **not repeated**). The target is validated; **there is no evidence a dietary lever engages it.** Genistein is estrogenic.
  Chemo screening — fisetin/genistein: CYP3A4 / P-gp / ROS-axis: **not screened this run (refresh scope); none found in the
  sources checked in June (no human data located)**. Consult the treating team before any supplement; this file applies nothing to any regimen.
- **Driver contingency.** Ewing branch: supported at P1. CIC branch: expressed, dependency unmeasured. D4 branches other than
  Ewing: unknown. **Not "driver-robust"; "driver-plausible, branch-unchecked".**
- **What would kill it.** A CIC-DUX4 model (or a CRISPR/shRNA in CDS lines) in which CDK4 loss or CDK4/6i is tolerated;
  *RB1* loss or non-functional RB in the index phenotype; or a CAMPFIRE-type result that is confirmed negative in a powered trial.
- **Confidence.** Computation 0.95; transfer to the index phenotype ≤ 0.35 (clinical record negative-leaning, CIC branch unmeasured).

### 3.2 Transcription-machinery dependencies in CIC-rearranged sarcoma — **new family** (CDK2/CDK9, CDK7/9, XPB/Pol II, ecteinascidins)

- **What is new.** (i) **CDK2 + CDK9**: CIC-rearranged sarcoma "depends on the MYC oncogene and is vulnerable to CDK2 inhibition"; the
  CDK2 inhibitor **tagtociclib** suppresses MYC-regulated expression and tumour growth; **CDK2 + CDK9 inhibition is synergistic** in
  vitro and in vivo — in patient-derived cell lines and matching xenografts of **both CIC::DUX4 and CIC::NUTM1** (PMID 42972022,
  *Commun Med*, 2026-10-07). The **CIC::NUTM1** arm matters: it is **D2**, not DUX4-domain-dependent. (ii) **Minnelide** (Pol II
  inhibitor) was the hit of a transcription-modulator library on human CDS lines, acts via **XPB** to alter RPB1 phosphorylation and
  degrade it, and is efficacious in a new dual-recombinase GEMM and in xenografts (PMID 42302177, *JCI*, 2026-06-16). (iii)
  **Ecubectedin / PM54** (next-generation ecteinascidins): in **one** CIC-rearranged PDX, 63% / 24% regression from baseline
  (PMID 42600063; n = 1 CIC model, modest activity elsewhere); trabectedin itself blocked mouse CDS (PMID 28404587) and
  synergised with PI3K/mTOR inhibition in CDS PDX (PMID 34903601).
- **What is NOT shown.** *CDK9* (−1.508, 99.4% of all lines), *CDK7* (−2.016, 99.9%) and *ERCC3*/XPB (−1.524, 99.8%) are
  **pan-essential in the DepMap Ewing proxy** (§2.1) and *CCNE1* is **not** a dependency there (−0.136). So the selectivity of this
  family **cannot come from the gene being essential** — it has to come from a therapeutic window, exactly as for BRD4 and WEE1. "Selective" in
  the Minnelide abstract is a **library-screen** statement on CDS lines, not a CRISPR-selectivity statement; I have not read the
  comparator panel. **There is no CIC-DUX4 CRISPR screen to test it.**
- **Tier.** `Preclinical-Cell` + `Preclinical-Animal` (patient-derived models, GEMM, xenografts). **Directness: P0-for-the-CIC-branch,
  discounted to ~D1+D2 ≈ 0.42; P1 only for the Ewing-side ecteinascidin literature.** Mechanism: pan-transcriptional (Pol II
  initiation/elongation, MYC-driven transcription) rather than fusion-specific. [`Mechanistic`]
- **Clinical drug / status (verified 2026-12-26).** **BTX-A51** (an oral CK1α + CDK7/9 inhibitor — PMIDs 40665325, 39483885 titles):
  **`NCT06414434`, phase 1, liposarcoma *and CIC-rearranged sarcoma*, ACTIVE_NOT_RECRUITING, n = 24 estimated, started 2024-09-30,
  last update posted 2026-07-01, primary completion estimated 2027-01-15, no results posted.** This is the only registered
  interventional trial I found that names CIC-rearranged sarcoma as a condition (also `NCT05357768`, a recruiting
  tissue/registry collection for CIC-DUX4, BCOR::CCNB3 and undifferentiated round-cell sarcoma — **not** a therapy trial).
  Tagtociclib (CDK2): only `NCT04553133` (SCLC/ovarian) ACTIVE_NOT_RECRUITING found; **no sarcoma CDK2-inhibitor trial** (query
  `CDK2 inhibitor` × sarcoma returned one WITHDRAWN breast/ovarian study). CDK9: `NCT05159518` PRT2527 (advanced solid tumours incl.
  sarcoma) **COMPLETED 2023-12-11**. Minnelide: nine registered studies, none in sarcoma. **Feasibility F3 (BTX-A51, a trial that
  names the disease) / F4–F5 for the rest.** `[re-verify]`. R-reason for the closed ones: not determined from the registry.
- **Dietary modulator.** **None identified.** The Minnelide abstract states the drug "has already been demonstrated to be safe in clinical trials" (PMID 42302177, authors' statement; I did not verify the
  trial record — nine registered studies, none in sarcoma). Minnelide is a prodrug of a plant-derived natural product (triptolide, `[VERIFY — general pharmacology, not re-sourced]`);
  "plant-derived" must not be read as "safe" or as a dietary route.
- **Driver contingency.** Defined on CIC::DUX4 and CIC::NUTM1 (**D1, D2**); the MYC-transcription logic is *plausibly* general but
  **untested outside CIC-rearranged models and Ewing-side ecteinascidin work**. Applies to D4/D5 only by extrapolation.
- **What would kill it.** A CDS/CIC model in which the class shows no window over normal proliferating cells; a CIC-DUX4-negative
  panel (e.g. the tumoroid biobank's BCOR-rearranged and Ewing models) responding equally; or the BTX-A51 phase 1 reporting
  no signal in the CIC cohort.
- **Confidence.** Computation 0.9; biology transfer ≤ 0.25 (all preclinical, three independent groups, selectivity unquantified).

### 3.3 BRD4 / BET — "addiction" is not selectivity (unchanged)

- **Mechanism.** BRD4 reads H3K27ac at super-enhancers and recruits P-TEFb (CDK9) to drive Pol II elongation; BET inhibitors displace
  it. In Ewing, BET proteins form a transcriptional complex with EWS/FLI1 and BET inhibition attenuates the EWS/ETS signature
  (PMID 29898995). [`Mechanistic` / `Preclinical-Cell`]
- **Evidence.** **Re-run: *BRD4* −0.962, 27/27 Ewing lines dependent, 95.2% of all lines dependent, selectivity +0.009 —
  universal and non-selective (reproduces June).** *BRD2* −0.547 (intermediate), *BRD3* −0.016 (none). **No CIC-DUX4 BETi
  dose-response study located:** PubMed query `(CIC-DUX4 OR CIC::DUX4) AND (JQ1 OR bromodomain OR BRD4 OR "BET inhibitor" OR palbociclib
  OR "CDK4/6")` returned 2 records, neither testing a BET inhibitor. Any CIC-DUX4-**selective** BETi claim is **`Theoretical`.**
  The June statement that BET inhibitors were the "top synergy hits" with S64315 in PMID 40841513 comes from full text; **the
  abstract does not say it** → `[VERIFY]`.
- **Escape.** A 2025 **preprint** reports that Ewing cells and xenografts respond to BMS-986158 then **rebound, with drug-tolerant
  persister cells dependent on FAK** (PMID 40949973) — a BETi-specific persister signal consistent with §3.6; preprint, `[VERIFY]`.
- **Clinical drug / status (verified 2026-12-26).** BMS-986158 `NCT03936465` COMPLETED (2024-10-02). **ZEN-3694 in sarcoma:**
  `NCT05253131` (selumetinib + ZEN-3694 ± durvalumab; phase 1 portion open to refractory/relapsed sarcomas, phase 2 NF1-MPNST)
  RECRUITING, start 2026-08-04; `NCT07944105` (ZEN003694 + radiotherapy, UPS/MFS) NOT_YET_RECRUITING, posted 2026-11-18. **No
  Ewing- or CIC-specific BETi trial found** (the one `BET × Ewing` query hit, `NCT03514407` TERMINATED, is INCB059872 — which I
  believe is an LSD1 inhibitor, not a BETi `[VERIFY]`). OTX015/AZD5153 not re-queried. **Feasibility F2–F3.** `[re-verify]`.
- **Dietary modulator — EGCG.** Reported to bind BRD4 BD1 and lower H3K27ac in cell-free/cell-line systems `[Preclinical-Cell;
  no citation in the June file; not re-sourced]`. **Exposure mismatch: cell-line-active concentrations are micromolar; reported
  dietary plasma EGCG is orders of magnitude lower with extensive first-pass conjugation** — and BRD4 is non-selective, so even
  full pharmacologic BET exposure gives a narrow window. Chemo screening — EGCG: **CYP3A4:** modulator in vitro at higher
  concentrations `[no direct citation]` | **P-gp:** reported modulator in cell transport assays `[no direct citation]` |
  **ROS-axis:** pro-oxidant at high concentration in some assays, clinical relevance unestablished | Citation: class flag only;
  **not screened beyond in-vitro/animal PK literature**.
- **Driver contingency.** Treated D1–D5 = (1,1,1,0.5,1) in Sim 8; the BRD4 *dependency* is pan-cancer, so it is **fusion-agnostic
  but also not a window**. The "CIC-DUX4 super-enhancer" rationale is D1/D2-only; **ADR-0029 applies — nothing here was split.**
- **What would kill it.** (It is already a non-selective claim.) A CIC-DUX4 model with BETi IC50 equal to non-CIC lines; or a clinical
  BETi cohort in a CIC/Ewing setting showing no window.
- **Confidence.** Non-selectivity 0.95; CIC-selective BETi benefit ≤ 0.15.

### 3.4 PARP / TOP1 class and SLFN11 — a CLASS claim, tempered by a clinical record and an alternative mechanism

- **Position (kept).** `L-RC-PARP-TOP1` (0.70) is a **class** claim; the named-compound list is estimator-dependent below rank 3;
  `L-RC-SLFN11-MED` full mediation is killed (median 75.4% of the lineage coefficient survives *SLFN11* adjustment) and the partial
  reading is this lane's position; `L-V4-FHV1` (a) stays at 0.80 on **one** independent night. I added nothing that moves those.
- **Clinical record not in v5 §6 (new to this file).** Olaparib + irinotecan, AcSé-ESMART arm D: **n = 70, ORR 9.1% (diverse
  cohort 11.8%; Ewing cohort, n = 36, 6.3%)**, with a complete and a partial response in Ewing lasting 10 and 42 cycles (PMID 41591981,
  2026-04). Among five PARP inhibitors in Ewing PDX-derived cells and mouse models, talazoparib (the strongest PARP-trapper) showed markedly greater efficacy than olaparib or veliparib and engaged cGAS/STING with an interferon/macrophage response; the authors open by noting the
  **limited clinical response of Ewing sarcoma to PARPi despite promising preclinical data** (PMID 42392399); autophagy impairs PARPi
  response in Ewing cells (PMID 42215796, 2026-05-30). **Read together with PMID 34413129 (SLFN11 positive in 90% of Ewing,
  no outcome association, high-SLFN11 PDOX that failed talazoparib + irinotecan): a positive biomarker with a modest clinical record.**
- **An alternative to SLFN11 for the lineage effect (fusion-contingent).** *EWS::FLI1* sequesters **DHX9**, so TOP1-poison-induced
  R-loops are not resolved → replication stress; lowering EWS::FLI1 or raising DHX9 **renders cells SN-38-resistant** (PMID
  40721661). This is a **fusion-dependent** route to TOP1 sensitivity that does not run through *SLFN11*; it is a candidate for
  part of the 75.4% that SLFN11 does not explain, **and it predicts that a tumour without EWS::FLI1 would not share it** — consistent
  with a CIC-DUX4-line prediction I did **not** test (no CIC-DUX4 pharmacology was pulled this run). `[Preclinical-Cell]`, Ewing P1, **inapplicable by construction if the driver is not
  EWSR1::ETS** (D1–D3, most of D4).
- **CIC-branch expression.** *SLFN11* at floor in all three CIC-DUX4 lines (0.275 / 0.029 / 0.903; complete separation from Ewing
  min 5.07). *DHX9* lower on all three (7.423 / 6.687 / 6.652 vs 7.867) but expressed. *TOP1* mixed. **Neither the SLFN11 nor the
  DHX9 mechanism is established on the CIC branch** and the DepMap CIC lines have no pharmacology beyond TE441T.
- **Also new (P2/P3).** SLFN11 CRISPRa sensitises Wilms/osteosarcoma/medulloblastoma lines to cisplatin and talazoparib but is a
  positive, negative **or neutral** outcome predictor depending on tumour type (PMID 42686854): context-dependence again.
  SLFN11 loss in an Ewing model → **GPD2** down / glycerophospholipid synthesis up, **FSG67** restores SN-38 sensitivity (PMID 41620417).
  **SLFN11 IHC in 242 soft-tissue sarcomas (PMID 41883956): SLFN11-high tumours had longer OS/DFS after (neo)adjuvant chemotherapy and longer OS/PFS in the palliative first-line and trabectedin cohorts — a positive outcome association in a mixed, non-round-cell STS series, which sits against the null association in paediatric sarcoma (PMID 34413129; that paper also reports that BCL-xL inhibition increased sensitivity to talazoparib + irinotecan in SLFN11-positive resistant cells).** Read together: context-dependent, as PMID 42686854 says. Trabectedin + low-dose irinotecan in relapsed Ewing: **phase 2 ORR 33%,
  6-month PFS 48%, partial reversal of the EWS::FLI1 transcriptome** (PMID 41991689, *Nat Med* 2026-06-01; two weeks before the
  cutoff) — `Clinical-Trial`, **Ewing P1 and mechanistically EWS::FLI1-contingent**; SLFN11 also associates with trabectedin
  activity in sarcoma lines (PMID 31262879). Open question: **do the CIC PDX models that respond to ecteinascidins (PMIDs 34903601,
  42600063) carry SLFN11?** The DepMap CIC lines do not.
- **Clinical drugs / status (verified 2026-12-26).** `NCT04901702` (Onivyde + talazoparib or temozolomide, recurrent paediatric solid
  tumours) RECRUITING; `NCT06827717` (irinotecan liposome + temozolomide + fluzoparib, recurrent Ewing) RECRUITING; `NCT07830667`
  CBX-12 NOT_YET_RECRUITING; `NCT03880019` olaparib + temozolomide in uterine LMS ACTIVE_NOT_RECRUITING. **All ten NCTs in v5 §7
  re-read: no status changed since 2026-12-25** (last-update dates differ in the table below because I read the API's *posted*
  field, v5 the *submitted* one). **Feasibility F2.** Talazoparib: openFDA lists TALZENNA NDA217439 "Prescription" and legacy NDA211651
  "Discontinued"; indication not re-read `[VERIFY]`.
- **Dietary modulator.** None with a mechanism at this node. (NAD⁺ precursors are in the NAD thread, not here.)
- **What would kill it.** A SLFN11-negative-but-sensitive and SLFN11-positive-but-resistant series in a Ewing PDX panel; DHX9 expression
  explaining the lineage residual better than *SLFN11*; or an adequately-gated second-provider test that fails to reproduce the TOP1
  control.
- **Confidence.** Class arithmetic 0.70 (unchanged); clinical-benefit transfer ≤ 0.25.

### 3.5 MCL1 — **demoted from #1; HOLD stands; neither buried nor promoted**

- **What the June file ranked #1 and why it needs revising.** It placed MCL1 at the top of the vector as the "highest-ceiling" entry.
  Since then: Sim 8 and Sim 10 demoted it on **driver-contingency** and **phenotype** (`CASE-BASELINE.md` §5b); `protocol-v5.md` §0
  row 8 softened that **marginally** (drop-out across sweeps 99.1% → 91.3% as D1 rose). I **record both and do not over-state
  either.** The demotion is **not** "MCL1 is dead"; it is "this is a driver-contingent, feasibility-blocked, cardiac-gated line".
- **Evidence (unchanged).** MCL1 is a **direct transcriptional target** of CIC::DUX4; inhibition induces rapid apoptosis in
  CIC::DUX4 tumoroids and inhibits a xenograft (PMID 40841513); a small-round-cell tumoroid biobank (EWSR1::FLI1, EWSR1::ERG,
  CIC::DUX4, **BCOR-rearranged**) shows entity-specific sensitivity "including MCL-1 inhibitors for CIC::DUX4" (PMID 40841360).
  `Preclinical-Cell` + `Preclinical-Animal`; **P0 for the CIC branch, discounted ~0.42.** The June nanomolar and in-vivo-schedule
  figures were taken from full text and are **not repeated** (`[VERIFY]` — abstracts do not state them).
- **New, and it bears on the driver-contingency framing.** In the **Ewing proxy, MCL1 is a genetic dependency without any DUX4
  domain**: *MCL1* mean −0.953, **21/27 lines dependent**, selectivity −0.155; *BCL2L1* (BCL-XL) −0.942, 21/27 — **co-required, neither
  Ewing-selective** (§2.1). On the CIC branch (§2.2) *MCL1* transcript sits at or above the Ewing median (6.343 / 6.071 / 6.653 vs 5.881) while
  ***BCL2L1* is lower on all three lines** (3.960 / 3.131 / 3.339 vs 4.495; two below the Ewing minimum). So the CIC-DUX4 sensitivity
  can be read two ways: **(A) the DUX4 domain drives *MCL1* and installs the dependency** (the June reading), or **(B) the CIC lines
  are simply an MCL1-high / BCL-XL-low *state*** whose MCL1 reliance does not require the fusion. **I cannot separate (A) from (B)**;
  (B) would make the line **state-contingent rather than driver-contingent**, i.e. potentially open to D4. Expression only; no
  BH3 profile. This is §7 FH-SL3.
- **Feasibility — the dominant fact, new today.**
  - **S64315 phase 1 in myeloid malignancies (`NCT02979366`; n = 38): 7 DLTs including increased cardiac biomarkers (n = 3), decreased
    ejection fraction (n = 1) and hepatic events; the 500-mg dose was intolerable; no MTD defined; *no objective responses*** (PMID
    42503467, epub 2026-07-26; 1 MDS + 32 AML + 5 older untreated AML). AZD5991 phase 1 (monotherapy n = 61; combination n = 17): three MDS objective
    responses; asymptomatic troponin I/T elevations in 8 patients (10.3%) **but** a post-hoc analysis found elevated troponin T in 14/31 patients
    before any dose — a confounded signal, no association with cardiovascular risk factors (PMID 39167622, *Clin Cancer Res* 2024).
    **Both are haematological series; no solid-tumour MCL1-inhibitor efficacy or tolerability dataset was found.** **MIK665 in a humanised-MCL-1 mouse: troponin T rises without detectable
    LV systolic impairment, largely reversible after cessation** (PMID 42609134, 2026-08-18).
  - **Trial landscape, ClinicalTrials.gov API v2, 2026-12-26:** across S64315, MIK665, AMG 176, AZD5991 and PRT1419 I found
    **no recruiting solid-tumour MCL1-inhibitor study.** `NCT02979366` COMPLETED; `NCT02992483`, `NCT03672695`, `NCT04629443`
    COMPLETED; `NCT04702425` TERMINATED ("business reasons"); AMG 176 `NCT02675452` and `NCT05209152` TERMINATED ("sponsor decision,
    unrelated to safety"), **`NCT03797261` TERMINATED ("Safety")**; AZD5991 `NCT03218683` TERMINATED ("sponsor decision");
    **PRT1419 `NCT04837677` (advanced solid tumours incl. sarcoma, n = 26) COMPLETED, no results posted**; `NCT05107856` TERMINATED
    ("company decision"). (`NCT03013998`, an AML biomarker umbrella, is RECRUITING and was returned by the AZD5991 text match; I did not
    open its arms.) **Attrition reading (ADR-0013): mostly R5/R2-type (sponsor/commercial/no response in AML), with a class cardiac
    signal — R-reasons are not biology-negative for this disease.** **Feasibility F4–F5, perishable.**
- **Why "phenotypically argued against" needs its own red-team.** `CASE-BASELINE.md` §4 reads intact apoptotic priming as a reason
  to demote the line ("no death program to re-arm"). That argues against the **marginal value over chemotherapy**, not against
  **efficacy**: in BH3-profiling logic a primed, MCL1-reliant cell is typically *more* BH3-mimetic-sensitive, not less. Both
  statements can hold; the file should not use priming as evidence that MCL1 inhibition would fail.
- **Cardio-gating.** In a disease setting where anthracycline exposure is standard first-line, a class with a documented troponin /
  ejection-fraction signal is a feasibility gate. General mechanistic statement; no individual is assessed.
- **Dietary modulator — quercetin.** Reported Mcl-1 down-regulation and BH3-mimetic activity in non-sarcoma cell studies (the June
  file cites *Clin Cancer Res* 2010;16(23):5679; **PMID not re-confirmed this session `[VERIFY]`**). **Exposure mismatch: the clinical MCL1
  inhibitor acts at nanomolar concentrations in the cited tumoroid work `[VERIFY: full text]`; quercetin's reported effects are at
  micromolar concentrations — several orders of magnitude apart — and its circulating forms are conjugated.** This is a
  clinical-pharmacology question, not a dietary one. Chemo screening — quercetin: **CYP3A4:** documented inhibitor in vitro
  `[IC50 ≈ 1.97 µM carried from June, uncited — [VERIFY]]` | **P-gp:** documented inhibitor — raises oral etoposide and
  doxorubicin exposure **in rats** (PMIDs 19414395, 21544726 — both verified to exist this session) | **ROS-axis:** redox-active;
  human significance at dietary intake not established | Citation: those two rat PK studies only. Route any real-world question to
  the treating oncologist/pharmacist.
- **Driver contingency.** **D1 (and DUX4-family D2): the "re-arm the DUX4 death program" mechanism applies; D3–D5: it does not.**
  The *dependency* itself may be state-contingent (FH-SL3). Prior-weighted applicability of the "re-arm" mechanism ≈ the D1+½·D2 mass.
- **What would kill it.** BCL2L1/BCL-XL-low state turning out to explain the CIC sensitivity (then it is real but not fusion-gated);
  or the DUX4-domain-deleted CIC::DUX4 construct retaining MCL1 reliance; or any MCL1i class safety event that closes the cardiac gate for good.
- **Confidence.** Mechanism in CIC::DUX4 models 0.7; **actionability ≤ 0.1** (no recruiting solid-tumour trial; cardiac-biomarker DLTs; no S64315 responses in 38 myeloid patients — AZD5991 had three, all MDS).

### 3.6 GPX4 / ferroptosis — **new family; it complicates the persister layer rather than confirming it**

- **Mechanism.** GPX4 (a selenoprotein) reduces membrane lipid hydroperoxides; its loss triggers iron-dependent ferroptosis; FSP1
  (*AIFM2*) is a parallel CoQ-dependent suppressor. Persister cells in other cancers are GPX4-dependent (PMID 29088702, *Nature*
  2017, `Preclinical-Animal`, P3/P4 — the panel did not include this disease). [`Mechanistic`]
- **Evidence, Ewing (P1).** **Re-run: *GPX4* −1.569, 27/27 Ewing lines dependent, selectivity −0.736 — second only to CDK4 in the
  panel**; *AIFM2* +0.031 and *SLC7A11* +0.133 are **not** dependencies. An independent DepMap-based paper reports that Ewing lines are selectively
  sensitive to selenium-metabolism genes and to GPX4 loss/inhibition/degradation, with **FSP1 expression setting the magnitude** (PMID 42865994,
  *Front Oncol*, 2026-09-28). `Preclinical-Cell`. **GPX4 is also dependent in 70.5% of all lines**, so "selective" is in degree.
- **CIC branch (expression only).** *GPX4* is expressed (8.232 / 6.976 / 7.157; mixed vs Ewing median 8.041) and ***AIFM2* is at/near the
  assay floor in all three lines** (0.934 / 0.740 / 0.585 vs Ewing median 2.215) — i.e. **no detectable FSP1 backup on this
  branch**, which would predict *at-least-equal* GPX4 reliance. **Prediction, not a result** (no CRISPR, no protein, no lipid-peroxidation assay).
- **The conflict with the standing layer, stated plainly.** `chemosensitivity-ddr-cellstate-layer.md` FH-10.2 argues the reservoir
  has a **different vulnerability profile from the bulk** and names ferroptosis induction as a reservoir-side lever "disjoint" from
  bulk-directed agents. **In the Ewing-proxy lines — which are the bulk (CD99-high) — GPX4 is a dependency in 27/27.** So GPX4
  dependence here is **not persister-specific by this evidence**; at most the claim narrows to "the reservoir is *also* GPX4-dependent".
  This **does not retract** the layer (its claim was class-level, and these cells are not persisters) but it **removes the
  disjointness argument for GPX4**. Tag `[VERIFY]` the layer's wording; do not carry "disjoint" forward on GPX4.
- **Clinical drug / status (verified 2026-12-26).** **No clinical GPX4 inhibitor trial exists in any form I could find:** ClinicalTrials.gov
  `ferroptosis AND sarcoma` returns **0** studies; `GPX4` returns 6 studies, all non-interventional biomarker studies in unrelated
  conditions. GPX4 inhibitors/degraders are tool compounds. **Feasibility F5 (concept-only).** EMA/FDA: nothing to check.
- **Dietary modulator — direction matters.** Selenium status supports selenoprotein (incl. GPX4) function and the lipophilic
  antioxidants (vitamin E) are radical-trapping suppressors of lipid peroxidation `[Mechanistic; general ferroptosis biology, not
  re-sourced this session — [VERIFY]]`. **Mechanistically, both point in the direction opposite to ferroptosis induction**; this is
  a disease-level directional statement with **no human evidence in this disease** and is not an assessment of anyone's intake.
  **Documented-harm counter-examples are load-bearing:** selenium's narrow window; vitamin E in SELECT; ATBC/CARET for β-carotene
  (all per `sarcoma-vector-context`, not re-opened). Chemo screening — selenium/vitamin E: **ROS-axis:** high-dose antioxidant
  supplementation is a standing oncology concern with ROS-dependent cytotoxics (doxorubicin, ifosfamide) `[per
  sarcoma-chemo-interactions; source not re-opened — [VERIFY]]` | CYP3A4 / P-gp: not screened this run.
- **Driver contingency.** Fusion-agnostic *in principle* (a metabolic dependency), **checked only on the Ewing branch**; CIC-branch
  support is an expression prediction. **D4 non-Ewing: unknown.**
- **What would kill it.** GPX4 or FSP1 knock-out in a CIC-DUX4 model that is tolerated; GPX4 dependence that disappears in
  persister-enriched Ewing models; a clinically achievable exposure that cannot cross the ferroptotic threshold without
  unacceptable normal-tissue toxicity (GPX4 is essential in 70% of all lines, which is the real constraint).
- **Confidence.** Ewing-proxy dependency 0.9 (two independent computations); persister-specificity ≤ 0.2; actionability ≈ 0.05.

### 3.7 PRC2 / EZH2 — **not a survival dependency; the de-repression rationale is a separate question**

- **Revised framing.** The June file treated "PRC2/EZH2 in BAF-disrupted contexts" as a candidate dependency and then, after Sim 2,
  reframed it as MHC-I priming. **That reframing was correct and is now the only framing.** Two questions are kept apart:
  (1) **dependency — killed** (`L-V3-PRC2dep`); (2) **de-repression (MHC-I; V3→V4 bridge) — separate, alive, with its own caveats**.
- **(1) Dependency, re-run.** *EZH2* +0.010 (0/27 dependent); *EED* −0.168 (5/27 below −0.5), *SUZ12* −0.418 (10/27) against pan-cancer
  means of −0.189 / −0.483 — **no Ewing enrichment**. (EED/SUZ12 cross −0.5 in some lines because they are partly essential
  everywhere; v5's "likewise" refers to means indistinguishable from pan-cancer.) `L-V3-SLFN11` stays killed on the Ewing branch:
  *SLFN11* is high, mildly fitness-*negative* when lost (+0.170), and the locus is PRC2-free in A673.
- **The ARID1A bridge from June (FH-SL2) — status.** *ARID1A* transcript is **lower on all three CIC-DUX4 lines** (4.823 / 3.837 /
  3.108 vs Ewing 5.327) and **recurrent *ARID1A* mutations are reported in the CIC::DUX4 tumoroids** (PMID 40841513, abstract:
  "recurrent ARID1A mutations in CIC::DUX4 sarcoma"); *EZH2* is also lower on all three (5.750 / 3.745 / 4.609 vs 6.409). *ARID1A*
  loss → EZH2-inhibitor sensitivity is reported in **gastric** cancer (PMID 32506298, title-level read, P3 `[VERIFY]`). **Never
  tested in CIC-DUX4**; lower *EZH2* transcript in these lines is, if anything, a reason for caution. `Mechanistic`.
- **(2) De-repression, and what moved.** v5 §0 row 7 / §5 stand: EZH2 inhibition raises *HLA-B* (and *TAP1/PSMB8/PSMB9*) in Ewing lines;
  on the CIC branch the class-I promoters look competent (so PRC2 inhibition may be the **wrong tool** there; p300/CBP is the node that gained
  support). **New this run:** in Ewing models **tazemetostat raised GD2 in a model-dependent, not consistently reproducible way and
  markedly impaired T-cell proliferation**, with the authors arguing **against** concomitant GD2-CAR-T and noting the drug's "recent
  withdrawal from the market" (preprint, PMID 42539056, 2026-07-24); tazemetostat + entinostat held GD2 up and enabled CAR-T tumour
  control in multiple xenograft models (PMID 42962070, 2026-10-30). **A V3→V4 trade-off, not a win, with a T-cell-biology cost.**
- **Clinical drug / status (verified 2026-12-26).** Tazemetostat (TAZVERIK, **NDA211723, Epizyme**): **openFDA `drugsfda` lists marketing
  status "Discontinued"**; original approval 2020-01-23 (type 1 NME), last labelling supplement 2024-08-13. **The 2026-03-09 withdrawal
  *date* in `CLAUDE.md`/v5 is not carried by that record and was not independently re-confirmed this session `[VERIFY]`**; the 2026-07
  preprint corroborates that it left the market. **EMA status not retrieved (the EPAR URL I tried returned 404) `[VERIFY]`.**
  Valemetostat not checked. **Feasibility F4 (US).**
- **Dietary modulator — EGCG / quercetin** (weak EZH2 modulators, cell-line `Preclinical-Cell`, no citation re-sourced): **exposure
  mismatch** as §3.3; and because the clinically-relevant PRC2 effect is a *transcriptional de-repression* endpoint, dietary exposure
  is **unestablished** to reach any tumour-relevant change. Screening lines as §3.3 / §3.5.
- **Driver contingency.** De-repression rationale: Ewing branch (and D1 only if PRC2 holds the module, which v5 says the chromatin evidence argues against).
- **What would kill it.** CIC-DUX4 H3K27me3 over class-I promoters comparable to Ewing (the test v5 says current public data cannot do);
  an EZH2i that does not raise class-I in a CIC model. **Confidence** dependency-kill 0.95; de-repression rationale unchanged (v5).

### 3.8 CIC-branch G1/S and replication-stress dependencies — CCNE1–CDK2, WEE1, POLE (D1/D2-leaning; the one place CIC-direct genetics exist)

- **Mechanism.** CIC::DUX4 directly up-regulates **CCNE1**, compromising G1/S and creating replication stress with dependence on the G2/M
  kinase WEE1 (PMID 35315355, patient-derived CDS; `Preclinical-Animal`); a molecular dependence on the **CCNE–CDK2 complex** is
  reported (PMID 31329165 — now PMID-verified; the abstract gives **no dinaciclib or dose**, and the entailment model returned *neutral* for that claim, so
  **the June "dinaciclib at 20 mg/kg" detail stays `[VERIFY]` and is not repeated**); and **POLE** is essential for DNA integrity in
  CIC::DUX4 sarcoma, its loss causing damage and p21-mediated senescence (PMID 40760094). `CIC-DUX4`-direct genetics (knockdown/knockout; not a screen).
- **Cross-branch contrast (ADR-0029).** In the Ewing proxy **CCNE1 is not a dependency (−0.136, 0/27)** while *CDK4/CCND1* are; on the CIC
  branch *CCNE1* (5.865 / 4.916 / 5.400) and *CCND2* are above the Ewing maximum. This **is** a direct hint that the two branches rely on
  *different* G1/S nodes — but the CIC side is expression + the three cited genetic papers, not a screen. *WEE1* (−2.581), *CHEK1*, *ATR*
  and *POLE* (−1.403) are **pan-essential**: the case is a therapeutic window, not selectivity, as Sim 2 already said.
- **Connection to the DDR read.** *POLE* is above the Ewing maximum on all three CIC lines (9.958 / 8.148 / 8.228 vs 5.592), matching the
  POLE-high / repair-proficient CIC::DUX4 phenotype (PMID 40542203, n = 39, expression not function). The index phenotype's chemo response
  argues for a *repair-limited* state (`CASE-BASELINE.md` §4); **this axis is therefore the one most likely to describe D1 and least likely to describe D4.**
- **New (Ewing, P1).** In vivo, **DDK (CDC7) + WEE1 + irinotecan** reduced Ewing xenograft volume more than SOC regimens, with half-dose
  irinotecan equally effective (PMID 43046312, 2026-11-18). Preclinical; Ewing only.
- **Clinical drug / status.** WEE1 inhibitor and CDK2-inhibitor access: no sarcoma WEE1 or CDK2 trial confirmed this run (§3.2 for CDK2).
  WEE1-inhibitor registry status **not re-queried** `[VERIFY]`. **Feasibility F3–F4.**
- **Dietary modulator.** None.
- **Driver contingency.** **D1/D2 (CIC-class)**; Ewing branch distinct. **Not driver-robust.**
- **What would kill it.** CCNE1/CDK2/POLE independence of CIC-DUX4 lines in a screen; WEE1 inhibition equally toxic to non-CIC round-cell lines at the same exposure.
- **Confidence.** CIC-branch genetics 0.6 (three groups, no screen); transfer to the index phenotype ≈ D1+D2 ≈ 0.4 × that.

---

## 4. Ranked summary

| Rank | Dependency | Tier | Directness (this case: no P0) | Driver branch | Feasibility | Computation / transfer confidence |
|---|---|---|---|---|---|---|
| 1 | **CDK4 (±CCND1)** | Preclinical-Cell → Clinical-Trial (negative-leaning) | P1 (Ewing); CIC branch expressed, unmeasured | Ewing-supported; CIC unchecked | F1/F2 | 0.95 / ≤0.35 |
| 2 | **Transcription-machinery** (CDK2/9, CDK7/9, XPB/Pol II, ecteinascidins) | Preclinical-Cell + Animal | CIC-class-direct (discounted ~0.42); P1 for ecteinascidins | **D1, D2** (NUTM1 included) | F3 (BTX-A51 names CIC) / F4–F5 | 0.9 / ≤0.25 |
| 3 | **PARP/TOP1 + SLFN11** (class) | Preclinical-Cell + Clinical-Trial (modest) | P1; P3/P4 for the alkylator arm | Ewing branch; **CIC branch SLFN11 at floor** | F2 | 0.70 / ≤0.25 |
| 4 | **BRD4 / BET** | Preclinical-Cell; CIC-selective = **Theoretical** | P1 | Non-selective, fusion-agnostic | F2–F3 | 0.95 (non-selective) / ≤0.15 |
| 5 | **CIC-branch G1/S** (CCNE1–CDK2, WEE1, POLE) | Preclinical-Animal | CIC-class-direct (discounted) | **D1, D2** | F3–F4 | 0.6 / ≈0.25 |
| 6 | **MCL1** | Preclinical-Cell + Animal | CIC-class-direct (discounted) | "re-arm": **D1/DUX4-D2**; dependency possibly state-contingent | **F4–F5** | 0.7 / **≤0.1** |
| 7 | **GPX4 / ferroptosis** | Preclinical-Cell; Mechanistic (persister) | P1 (Ewing); persister P3/P4 | Ewing-checked; CIC prediction only | **F5** | 0.9 / persister ≤0.2 |
| 8 | **PRC2 / EZH2 as dependency** | **KILLED** (re-run) | P1 | — | F4 (US) | 0.95 (killed) |

**Revision of the June ranking.** June ranked **MCL1 #1** and CDK4/CCND1 as the "only fully driver-agnostic and well-supported" entry.
**Both change:** MCL1 falls to #6 (feasibility and cardiac signal, with the demotion recorded rather than silently dropped), and CDK4 is
**no longer called "driver-robust"** (§3.1). Rank within this table is **not** a testing recommendation and **does not prune the forward lane** (§7).

---

## 5. Defects found in earlier work — recorded, not quietly fixed (ADR-0025 §1)

| Superseded statement | Where | What replaces it | What still stands |
|---|---|---|---|
| MCL1 "highest-value forward direction", rank #1 of the vector | June file §4, bottom line | §3.5 / §4: rank 6, HOLD, F4–F5, cardiac class signal | Mechanism in CIC::DUX4 models; driver-contingency of the "re-arm" reading |
| "CDK4/CCND1 is the only fully driver-agnostic entry" | June file §0, bottom line | "expressed on both branches; CIC dependency unmeasured; CCND2/CCNE1 differ" | CDK4 (not CDK6) as the Ewing-proxy dependency |
| Palbociclib "inhibited CDS growth in vitro but showed only limited effect in vivo" `[VERIFY]` | June file §3 | **Withdrawn — no source found; the one retrievable abstract says palbociclib blocked mouse CDS growth** | — |
| "dinaciclib at 20 mg/kg/d … efficacy" attributed to JCI 2019 | June file §3 | PMID 31329165 verified; abstract states CCNE–CDK2 sensitivity only; **dose detail unsupported, not repeated** | The CCNE1–CDK2 dependence itself |
| Dietary-compound chemo screens phrased against "this patient's" current ifosfamide, etoposide, doxorubicin | June file §1–§4 | **Removed** (`SCOPE.md` boundary 1; ADR-0028); literature-level pharmacology only | PMIDs 19414395, 21544726 (rat PK) |
| "Highest-value next action: nuclear DUX4 IHC" for the MCL1 line | June file §4 | Not carried: a testing recommendation is outside this lane's mandate; the driver-resolution EVSI lives in `driver-uncertainty-specialist.md` | EVSI ranking there |
| Specific µM/nM and fold-gap figures for EGCG, quercetin, fisetin, genistein | June file | Not repeated (uncited); mismatch stated qualitatively | The direction of every mismatch |
| "EZH2 dependency framing from the prompt" with an inferred ARID1A bridge | June file §2 | §3.7: dependency killed; bridge kept as `Mechanistic`, never tested in CIC-DUX4 | De-repression rationale |

---

## 6. Perishable status table — read live **2026-12-26** (clinicaltrials.gov API v2; openFDA `drugsfda`)

| Item | Status as returned | Notes |
|---|---|---|
| `NCT06414434` BTX-A51, liposarcoma / **CIC-rearranged sarcoma**, phase 1 | **ACTIVE_NOT_RECRUITING**; start 2024-09-30; update posted 2026-07-01; est. primary completion 2027-01-15; no results | **new to the register of this lane** |
| `NCT05440786` CAMPFIRE, abemaciclib + irinotecan/temozolomide, relapsed Ewing | **ACTIVE_NOT_RECRUITING**; update 2026-10-20; **results posted 2026-03-12** | PFS 2.79 vs 2.89 mo; HR 0.639 (0.282–1.449); registry-posted, not peer-reviewed |
| `NCT04040205` abemaciclib, bone/soft-tissue sarcoma with CDK pathway alteration | RECRUITING; 2026-07-28 | |
| `NCT03155620` NCI-COG Pediatric MATCH | ACTIVE_NOT_RECRUITING; 2026-11-24 | |
| `NCT05253131` selumetinib + ZEN-3694 ± durvalumab, sarcomas | RECRUITING; start 2026-08-04 | BETi |
| `NCT07944105` ZEN003694 + RT, UPS/MFS | NOT_YET_RECRUITING; 2026-11-18 | BETi |
| `NCT03936465` BMS-986158 / BMS-986378 | COMPLETED; 2024-10-02 | BETi |
| `NCT04553133` PF-07104091 (tagtociclib) | ACTIVE_NOT_RECRUITING; 2026-05-06 | SCLC/ovarian; **no sarcoma CDK2 trial found** |
| `NCT05159518` PRT2527 (CDK9), advanced solid tumours incl. sarcoma | COMPLETED; 2023-12-11 | |
| MCL1i: `NCT02979366`, `NCT02992483`, `NCT03672695`, `NCT04629443`, `NCT04837677` | **COMPLETED** | none recruiting in a solid tumour |
| MCL1i: `NCT04702425`, `NCT02675452`, `NCT05209152`, `NCT03797261` (**"Safety"**), `NCT03218683`, `NCT05107856` | **TERMINATED** | reasons in §3.5 |
| `NCT05357768` CIC-DUX4 / BCOR-CCNB3 / URCS collaboration (tissue, no therapy) | RECRUITING; update 2025-05-30; est. primary completion 2026-12-31 (completion 2028-12-31) | not a treatment trial |
| v5 §7 ten NCTs (`NCT06178614`, `NCT06063681`, `NCT04901702`, `NCT06827717`, `NCT07830667`, `NCT04068597`, `NCT03568656`, `NCT06403436`, `NCT05886634`, `NCT03880019`) | **all unchanged in status** (RECRUITING ×5, NOT_YET_RECRUITING ×1, COMPLETED ×2, ACTIVE_NOT_RECRUITING ×2) | I did not re-check the ENPP-related scientific claims |
| `NCT02389244` REGOBONE | COMPLETED; update 2026-07-21 | CIC-cohort result **pending ≠ negative** (per `CLAUDE.md`); I did not find a published result |
| Tazemetostat (TAZVERIK, NDA211723) | openFDA: **"Discontinued"** (US) | withdrawal *date* `[VERIFY]`; **EMA `[VERIFY]`** |
| Palbociclib / ribociclib / abemaciclib | openFDA: **"Prescription"** | indications not re-read `[VERIFY]` |
| GPX4 / ferroptosis agents | **no interventional trial found** | `ferroptosis AND sarcoma` = 0 studies |

**Not checked:** EU CTIS / EudraCT, WHO ICTRP, PMDA, EMA for any agent, WEE1-inhibitor registrations, valemetostat, OTX015/AZD5153,
CBER biologics (n/a here). A status I could not read is `[VERIFY]`, not asserted.

---

## 7. Forward Hypotheses (golden rule 5 — bold in hypothesis space, `Theoretical`/`Mechanistic`, never evidence)

- **[Forward Hypothesis] FH-SL1 — The CIC branch is *CCNE1/CDK2 + transcription-limited*, the Ewing branch *CDK4/CCND1-limited*, and a
  single "G1/S" label hides a branch-specific kinase choice.** *Basis:* *CCNE1* and *CCND2* are above the Ewing maximum on all three
  CIC-DUX4 lines (§2.2) while *CCNE1* is not a dependency in 27 Ewing lines (§2.1); CIC-rearranged CDK2/CDK9 data (PMID 42972022);
  CDK6 at floor on the CIC branch. *Test:* arrayed CRISPR/degron of *CDK4*, *CDK2*, *CCNE1*, *CCND1*, *CCND2* in TE 441.T and the two
  NCC-CDS1 lines against two Ewing lines, readout viability + RB phosphorylation; add a CDK2-inhibitor/CDK4-inhibitor 2×2.
  *Falsifier:* *CDK4* loss is as lethal in the CIC lines as in Ewing **and** *CCNE1/CDK2* loss is tolerated. *Why untested:* no CIC-DUX4
  line has CRISPR data in DepMap 24Q4 (§2.1). `Theoretical`.
- **[Forward Hypothesis] FH-SL2 — The CIC-rearranged transcription-machinery sensitivity (CDK9/CDK7/XPB/ecteinascidin) is a *MYC-
  transcription-load* phenotype that a BETi-insensitive, BCOR-rearranged or Ewing round-cell model will *not* share at the same exposure.**
  *Basis:* three independent groups, four mechanisms (PMIDs 42972022, 42302177, 42600063, 34903601), all MYC/Pol II-proximal; pan-essential
  genes in DepMap Ewing imply the window is quantitative. *Test:* the tumoroid biobank (PMID 40841360; contains EWSR1::FLI1,
  EWSR1::ERG, CIC::DUX4 and **BCOR-rearranged** models) run against BTX-A51-class, Minnelide and an ecteinascidin with matched-exposure
  curves; report **selectivity index, not IC50**. *Falsifier:* BCOR-rearranged or Ewing tumoroids fall within 2-fold of the CIC lines.
  *Why untested:* the three studies used different panels; no head-to-head exists. `Mechanistic`. **If it holds it is the one
  CIC-class entry that would extend to D2-NUTM1 and potentially inform D4's BCOR branch.**
- **[Forward Hypothesis] FH-SL3 — MCL1 reliance in CIC::DUX4 is an *MCL1-high / BCL-XL-low state*, not a DUX4-domain consequence.**
  *Basis:* *BCL2L1* is lower on all three CIC lines (two below the Ewing minimum) with *MCL1* at or above the Ewing median; Ewing lines
  depend genetically on **both** *MCL1* and *BCL2L1* (21/27 each). *Test:* BH3 profiling plus *BCL2L1* titration (overexpression /
  knockdown) in CIC::DUX4 tumoroids ± the DUX4 transactivation domain deleted; S63845-class sensitivity versus BCL-XL level across the
  biobank, fusion status as a covariate. *Falsifier:* BCL-XL level does not predict MCL1-inhibitor sensitivity once fusion status is
  modelled, **or** domain deletion abolishes MCL1 reliance. *Why untested:* the tumoroid papers framed the result as *MCL1 is a
  direct fusion target*; the BCL-XL axis was not the question. **Consequence if true: the line is state-contingent, so the D1-only gate softens (still cardiac- and feasibility-gated).** `Theoretical`.
- **[Forward Hypothesis] FH-SL4 — The ecteinascidin response of CIC PDX models is *SLFN11-independent*, which would make the
  SLFN11-gating of the TOP1/alkylator-class story branch-specific.** *Basis:* DepMap CIC lines carry *SLFN11* at floor; strong CIC PDX
  regression to ecubectedin (PMID 42600063) and trabectedin (PMID 34903601); SLFN11 associates with trabectedin activity in sarcoma lines
  (PMID 31262879). *Test:* *SLFN11* mRNA/IHC on the CIC PDX models of those two papers, response as outcome. *Falsifier:* responders
  are SLFN11-high. *Cheap; archived material may suffice.* `Theoretical`.
- **[Forward Hypothesis] FH-SL5 — A FSP1-low (*AIFM2* at floor) state makes the CIC branch *more* GPX4-dependent than Ewing.**
  *Basis:* §2.2 (FSP1 at/near floor on all three lines) + PMID 42865994 (FSP1 sets the magnitude). *Test:* GPX4 degron/knockout in the three
  CIC lines versus FSP1-low and FSP1-high Ewing lines; FSP1 re-expression as the rescue. *Falsifier:* GPX4 loss is *less* lethal in the CIC lines or
  FSP1 re-expression does not rescue. `Theoretical`; **persister-specificity is a separate, untested layer on top.**
- **[Forward Hypothesis] FH-SL6 — The residual 75% of the PARP/TOP1 lineage effect that *SLFN11* does not explain tracks *EWS::FLI1–DHX9* R-loop
  load.** *Basis:* PMID 40721661; `L-RC-SLFN11-MED` (75.4% remains). *Test:* in the existing GDSC×DepMap join, regress the TOP1-class
  sensitivity on *SLFN11* **and** *DHX9* expression (a pre-declared model, estimator named, adequacy gate first); then the same model
  restricted to non-EWSR1::ETS sarcoma lines as a negative control. *Falsifier:* *DHX9* adds no explanatory power over *SLFN11* in
  EWSR1::ETS lines, or the effect is as large in non-fusion sarcoma. `Mechanistic`. **Consequence: if true, it is fusion-contingent and
  does not transfer to a non-EWSR1 driver.**

---

## 8. What I Could Not Establish

1. **Any CIC-DUX4 CRISPR / synthetic-lethal screen hit.** *Searched:* DepMap 24Q4 `CRISPRGeneEffect.csv` (1,178 lines — the three
   CIC-DUX4 ModelIDs ACH-000772 / ACH-002795 / ACH-002796 are **absent**); Cellosaurus API, query `CIC-DUX4`, 2026-12-26 (five lines
   returned: Kitra-SRS CVCL_YI69, NCC-CDS2-C1 CVCL_YL70, NCC-CDS1-X1-C1 CVCL_YL54 [ACH-002795], NCC-CDS1-X3-C1 CVCL_YL55
   [ACH-002796], ECD1 CVCL_F4CT; DepMap cross-references on two; TE 441.T is in DepMap's `Model.csv` but was not returned by that query string);
   PubMed (twelve queries incl. `CIC-DUX4 AND (CRISPR OR dependency OR vulnerability …)`) — the only genome-wide item is a CIC-DUX4 **ChIP/
   chromatin** map (PMID 38275898), and the closest functional genetics are the three gene-level papers in §3.8. **Not searched:** DepMap
   releases after 24Q4; Project Score / Sanger CRISPR; BioGRID ORCS; GEO for deposited custom CRISPR/shRNA screens in CDS lines; Kitra-SRS and
   NCC-CDS2-C1 CRISPR; bioRxiv/medRxiv beyond what PubMed indexes. **Phrase this as "not found in X; Y not searched", never "none exists".**
2. **Whether any Ewing-proxy dependency holds on the CIC-DUX4 branch.** No CRISPR, no protein, no function; §2.2 is mRNA only, n = 3, and a direction.
3. **Whether *SLFN11* is expressed in the index phenotype** (never measured; predicted ~94%). Everything in §3.4 is conditional on it, and
   the one branch that has been measured (CIC-DUX4 lines) has it at floor.
4. **Peer-reviewed publication of CAMPFIRE.** Registry-posted results only; I did not open the protocol, the analysis populations or the stopping rule.
5. **Full text of any paper.** Every PMID below was resolved live via `pubmed_fetch.py`/E-utilities (all exist, none carries a
   retraction/erratum publication type in the records I pulled), but **claims needing a figure, a concentration or a methods detail
   (e.g. nanomolar IC50s, BETi synergy, dinaciclib dose, the Minnelide comparator panel, GD2 magnitudes) are `[VERIFY]` and were not made.**
6. **Estimator caveats.** `selectivity` includes the Ewing lines in `all_mean` (Sim 2's convention), which slightly *understates*
   enrichment; the ≤ −0.30 / ≥ 50% rule is anchored on Sim 2's own calls, not independently calibrated. No multiple-testing correction
   (40-gene panel, descriptive). **Declaring is provenance, not robustness** — e.g. MYC reads "Ewing-selective" at −0.352 yet is dependent in 94.8% of all lines.
7. **Red-team (ADR-0017), one pass.** *Load-bearing assumption:* that Ewing-proxy CRISPR (bulk, CD99-high lines) informs the index
   phenotype — if the driver is D1 it is the *wrong branch*, if D4-non-Ewing it is the wrong family. *Disconfirmation searched for as hard as
   support:* CAMPFIRE, the 0/10 palbociclib + ganitumab study, olaparib + irinotecan ORR, S64315's null responses and cardiac DLTs, the
   unsupported palbociclib claim, the GPX4 result that contradicts the persister layer's disjointness, and the BCL-XL alternative to the DUX4-domain reading of MCL1.
   *Best alternative outside V3:* the **NAD⁺/immune** and **chemo-response cell-state** layers already hold the more decision-relevant questions
   for this phenotype; an **ecteinascidin/transcription** line is arguably a *systemic-pharmacology* topic worthy of a supplementary-team
   look rather than a fifth vector. *Flip test:* CDK4 (flips with the CIC-branch measurement), MCL1 (flips with FH-SL3), SLFN11 route
   (flips with the driver) are tagged contingent above. *Steer audit:* the brief supplied the kills and the demotions; I **tested** them
   (the gate reproduced EZH2 and SLFN11 exactly) and found two places where they need a qualifier, not a reversal (MCL1 state-contingency; GPX4 not persister-specific).
8. **Not done:** a `findings-ranking.md` / `leads-register.md` update (forbidden for this role); BCOR::CCNB3-specific dependencies beyond the
   `L-BCOR-PRC11` signature (no literature in the 44-record BCOR pool bore on a dependency); HDAC-inhibitor / SLFN11 re-derepression in
   CIC-DUX4 (no data); dietary screens for fisetin/genistein/EGCG/quercetin beyond carried status.

---

## 9. Atypical-case notes (golden rule 9; ADR-0029 — "fusion-agnostic" is checked, not assumed)

| Entry | Fusion / driver contingency | Applies if no confirmed fusion? |
|---|---|---|
| CDK4 / CCND1 | Ewing-supported; CIC branch **expressed, unmeasured** | Plausible; **not shown on either non-Ewing branch** |
| Transcription-machinery | CIC::DUX4 **and** CIC::NUTM1 models | D1/D2; **D4/D5 by extrapolation only** |
| PARP/TOP1 + SLFN11 | Ewing; *SLFN11* at floor on the CIC lines; DHX9 route **EWS::FLI1-dependent** | **Only** if the driver is EWSR1::ETS-like; D1 argues against |
| BRD4 / BET | Pan-essential; no window anywhere shown | Fusion-agnostic and **non-selective** |
| CIC-branch G1/S (CCNE1–CDK2, WEE1, POLE) | CIC::DUX4-direct genetics | **D1/D2 only** |
| MCL1 | "re-arm": DUX4-domain-dependent; dependency possibly state-contingent | **D1 / DUX4-family D2**; D3–D5 only if FH-SL3 holds |
| GPX4 / ferroptosis | Metabolic; Ewing-checked | Plausibly agnostic; **unchecked off Ewing** |
| PRC2 as dependency | Killed | — |

---

## 10. Method record

- **Reading order (research-assist, ADR-0024):** `scripts/research_models.py check --team v3-lead` → runnable (all weights cached);
  `rank --rerank` over a pooled 1,085-record candidate set from 12 `pubmed_fetch.py` queries — **ran, exit 0; I read the first six ranked
  items on screen and selected the rest by title/date scan of the fetched pools**, so the ranking did not exclude anything; `entail` run
  on 14 load-bearing claims against the cited abstracts (13 entailed or neutral as expected; **the palbociclib claim scored entailment 0.67 / contradiction 0.30 and was
  *wrong* — I re-read the abstract and withdrew the claim; the dinaciclib claim returned neutral 0.98 and stays `[VERIFY]`; the
  ribociclib "minimal effect" claim returned neutral 0.92 although the sentence is in the abstract text**). Scores are reading order only and cleared nothing.
- **Grounding (`openmed_ner.py --team v3-synthetic-lethality`):** `--check` runnable offline; **ran, exit 0**, 45 entities (genes, drugs,
  two disease names) all recognised as exact spans by ≥ 1 model. Weak: POLE (genome model 0.759), *CIC* (0.817), trabectedin (oncology model
  0.662, typed as a gene by the genome model), ZEN-3694 (0.769), BTX-A51 (0.828). Drug names are mis-typed as GENE/PROTEIN by the
  gene-only model, as expected. **Grounding is not fact-checking.** The entity list and TSV are in `/tmp` (not committed).
- **Live status:** ClinicalTrials.gov API v2 and openFDA `drugsfda`, 2026-12-26; EMA attempt failed (404) and is recorded as `[VERIFY]`.
- **Computation:** §2; scripts in `/tmp/sl_depmap/`, **not committed**; whole-file sha256 computed; no raw data in the repository.
- **Not run:** nothing in the required steps was skipped; EU CTIS / WHO ICTRP / PMDA were not queried (§6).

---

## 11. Bibliography (every PMID resolved this session through NCBI E-utilities; NCTs through the ClinicalTrials.gov API)

- **CIC-rearranged:** 38275898 (CIC-DUX4 chromatin profiling, *Cancers* 2024); 27664537 (NGS, 1p loss, *Hum Pathol* 2016); 28404587 (mouse CDS,
  *Cancer Res* 2017); 31329165 (CCNE1/ETV4, *JCI* 2019); 34903601 (CDS PDX, trabectedin + PI3K/mTOR, *Cancer Res* 2022); 35315355 (WEE1,
  *JCI Insight* 2022); 40542203 (POLE / repair-proficient, *NPJ Precis Oncol* 2025); 40760094 (POLE target, *Oncogene* 2025);
  40841513 and 40841360 (MCL1 tumoroids, *Nat Commun* 2025); 41299516 (MHCI/p300, *Mol Cancer* 2025); **42302177 (Minnelide, *JCI*
  2026-06-16); 42600063 (ecubectedin/PM54, *Cancer Res Commun* 2026); 42972022 (CDK2 + CDK9, *Commun Med* 2026-10-07).**
- **Ewing:** 26337082 (CDK4/CCND1, *Oncotarget* 2015); 30131386 (abemaciclib, *CCR* 2018); 29898995 (BET, *Cancer Res* 2018); 37306107
  (palbociclib + ganitumab, *Cancer Med* 2023); 40721661 (EWS::FLI1–DHX9, *Oncogene* 2025); 40949973 (BETi DTP → FAK, preprint 2025);
  41100815 (4E-BP1 / CDK4/6i, *JCI* 2025); 41591981 (olaparib + irinotecan, *CCR* 2026); 41991689 (trabectedin + irinotecan, *Nat Med* 2026);
  **42314514 (ribociclib + copanlisib, *Transl Oncol* 2026); 42392399 (talazoparib/cGAS-STING, *Cancer Lett* 2026); 42865994 (GPX4/FSP1,
  *Front Oncol* 2026-09-28)**; 42215796; 43046312; 42539056 (preprint); 42962070.
- **SLFN11 / DDR:** 25779942 (*CCR* 2015); 28196596 (EZH2–SLFN11, SCLC, *Cancer Cell* 2017); 31262879; 34413129; 40560936; 41620417; 41883956; **42686854**.
- **MCL1 / BH3:** 39167622 (AZD5991 phase 1, *CCR* 2024); **42503467 (S64315 phase 1, 2026); 42609134 (MIK665 cardiac, 2026)**.
- **Persister:** 29088702 (*Nature* 2017).
- **Pharmacology (rat PK, literature-level):** 19414395, 21544726. **ARID1A–EZH2i (gastric, title-level):** 32506298. **BTX-A51:** 39483885, 40665325 (titles).
- **Data:** DepMap 24Q4 Public, figshare 27993248 v1 (files 51065297, 51064667, 51065489); Cellosaurus API (accessed 2026-12-26);
  ClinicalTrials.gov API v2; openFDA `drugsfda`; `simulation-output/protocol-v5.md`, `CASE-BASELINE.md`, `simulation-output/leads-register.md`
  (read, not edited), `sims/02`, `sims/14` (provenance comparison).

*Research simulation; hypothesis generation only. Not medical advice, not a treatment or testing recommendation, no dosing, no
assessment of any individual's regimen. Regulatory and trial status is perishable and date-stamped 2026-12-26.*
