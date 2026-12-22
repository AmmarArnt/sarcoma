# Evidence Refresh — 2026-12 (access date **2026-12-18**, Era B)

> # ✅ LANES COMPLETE as of 2026-12-22 (night 6) — see **Addendum E**
>
> **The `PARTIAL` banner below is superseded and is kept as the record of how this file was built.**
> As of night 6 **every Lane-B lane is CLOSED or recorded as BLOCKED with the block named**: the last
> four — **host-biology · mRNA · M7 regional hyperthermia · the condensate frontier** — are closed in
> **Addendum E**. Two blockers remain (**EU CTIS 403**, **WHO ICTRP API path 404**) and one blocker is
> **retired** (`GSE248040` was mined on 2026-12-22 and **verifiably contains no H3K27me3 track**).
>
> **What "complete" does and does not mean.** It means no lane is silently unsearched. It does **not**
> make this file's contents permanent: **every perishable regulatory/trial status in it stays perishable**
> and must be re-verified live before reuse, and **full text is still unread for most items**, so
> `[VERIFY]` persists for tables, per-subgroup n and confidence intervals.
>
> **Addendum E's headline is a DOWNGRADE, not a confirmation:** M7 regional hyperthermia's "positive
> phase-3 STS RCT" framing is **setting-dependent** — positive in the localized high-risk neoadjuvant
> trial (EORTC 62961-ESHO 95), whose extremity subgroup re-analysis is **not significant (p = 0.081)**,
> and **NEGATIVE in a new randomized advanced-setting trial** (HyperTET, PFS 3.0 vs 3.5 months,
> p = 0.459). **ADR-0018 and CLAUDE.md §0 both need the qualification.**

> # ⚠ PARTIAL — stopped mid-pass 2026-12-18 on a wrap-up signal *(superseded — see the banner above)*
>
> **This artifact is incomplete and was closed out on a session wrap-up signal, not on completion.**
> Part 1 (perishable statuses) was finished; Part 2 (literature delta) was **stopped mid-pass** — several
> planned searches were never run and most Part-2 items are abstract- or title-level only.
>
> **Every item carries an explicit verification state: `VERIFIED` · `IN PROGRESS` · `NOT YET CHECKED`.**
> The consolidated register is **§0 below** — read it first; it is the resumable index. A list of what was
> *not* reached is as useful as what was, so nothing unchecked has been quietly omitted. **No gap in this
> file is filled with a remembered or inferred status.** Where a status was not confirmed live today it
> says so.
>
> **Resume point: §3f "Resume here" at the end of this file.**
>
> **⚠ Update 2026-12-20 (night 4) — read this before using §0.** Two of the states above have changed,
> and §0 has been edited to match:
> - **Part 2's literature pass is now COMPLETE at abstract level, 24/24.** The twelve items that were
>   `IN PROGRESS` (title-level only) had their abstracts read verbatim via E-utilities on 2026-12-20 →
>   **Addendum C** at the end of this file. All twelve PMIDs resolve and every title matches its claim.
>   Full text is still unread, so `[VERIFY]` persists for tables, per-subgroup n and CIs.
> - **RP1's approval is re-verified** against two primary FDA surfaces (CBER product page + openFDA SPL,
>   **BLA 125827**) — see `translational-feasibility-layer.md` and the dated block in
>   `oncolytic-virotherapy-danger-signal-layer.md`. The **`NOT YET CHECKED` list in §0 is unchanged** —
>   the GEO sweep, methylation classifiers, host-biology, mRNA, M7, pharmacovigilance, EU CTIS/WHO ICTRP,
>   MCL1/BRD-810 and the condensate frontier were **still not searched**. **This file is still PARTIAL.**
>
> **⚠ Update 2026-12-21 (night 5) — see Addendum D at the end of this file.** Five of those nine lanes are
> now **closed**: GEO/dataset sweep (it produced Sims 17–19), methylation classifiers, MCL1/BRD-810,
> pharmacovigilance, and EU CTIS + WHO ICTRP — the last **as blocked (403 / wrong endpoint), not as clear**.
> **Four remain unchecked: host-biology · mRNA · M7 regional hyperthermia · the condensate frontier.**
> Three materially new items, each read verbatim from a live primary abstract: **`zeprumetostat` is an
> approved (China, conditional, Aug 2025, r/r PTCL) oral EZH2 inhibitor — so the class is not stranded**
> (PMID 41410728); **tazemetostat's discontinuation reason is combination-specific and is NOT target
> invalidation** (`NCT05023655` `whyStopped`, quoted verbatim); and a **cfDNA methylome/fragmentome relapse
> monitor that includes 3 CIC-rearranged patients** (PMID 41792463). **This file is STILL PARTIAL.**

> **One-line summary.** This is the live-evidence-refresh delta since
> `evidence-refresh-2026-06.md`: it (a) re-verifies ten perishable regulatory/trial statuses against
> primary registries on **2026-12-18**, and (b) reports new literature published **2026-06-01 →
> 2026-12-18**, weighted per `CASE-BASELINE.md` §5a (no P0 anchor). It **deliberately excludes** the ten
> Era-B citations C1–C10 in `chemosensitivity-ddr-cellstate-layer.md`, which a separate worker is
> full-text-verifying in `era-b-citation-verification-2026-12.md`, and it does **not** re-sort or re-rank
> the existing catalog.
>
> **Confidence: high for Part 1, medium for Part 2.** Part 1 statuses were read directly from
> ClinicalTrials.gov API v2 and FDA/EMA primary pages today; Part 2 findings are **abstract-verified with
> PMID + DOI confirmed via NCBI E-utilities**, but not full-text-read, so they remain forward-lane under
> ADR-0020 unless noted.
>
> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** Published trial dose-ranges are cited where they exist; no prescriptive
> numbers appear here.

**Network status this session:** egress open. ClinicalTrials.gov API v2, NCBI E-utilities (esearch /
esummary / efetch), FDA and news/registry pages all reachable. Contrast with 2026-08-02 (HTTP 403
everywhere), which is why Era B was snippet-level. **OpenMed NER grounding: RUN** — `--team v1-lead`,
all 70 named genes/drugs/diseases in this file recognised (`Tazemetostat`, `valemetostat`, `entinostat`,
`romidepsin`, `Inobrodib`/`CCS1477`, `TT125-802`, `Minnelide`, `Tagtociclib`, `Nogapendekin alfa
inbakicept`/`N-803`, `NKTR-255`, `NTX-1088`, `Vusolimogene oderparepvec`/`RP1`, `talimogene
laherparepvec`, `dinutuximab`, `Regorafenib`, `niraparib`/`olaparib`/`talazoparib`, `coxsackievirus`;
genes `SLFN11 GPX4 FSP1 CDK2 CDK9 MYC IL1RAP PVR/CD155 HDAC3 ICAM-1 CIC DUX4 NUTM1 EWSR1 FLI1 BCOR
ARID1A HMGA2 IGF1R XPB RPB1 p300 CBP EZH2`). Grounding confirms the *names*, not the claims.

---

## TL;DR — what actually changed

**Seven of ten perishable statuses CHANGED since June.** Two are material enough to move a feasibility
band by two steps in opposite directions:

1. **RP1 is now an APPROVED drug.** Vusolimogene oderparepvec-wtpg (**Tudriqev**) received FDA
   **accelerated approval on 2026-08-06** with nivolumab in anti-PD-1-refractory advanced cutaneous
   melanoma — after two CRLs. The catalog's "twice-rejected FDA path" is **obsolete**. OV feasibility
   (ADR-0019) moves **F4 → F2-US**, and there is now a *recruiting* sarcoma OV trial (angiosarcoma,
   `NCT06898970`).
2. **Tazemetostat is worse than the catalog records, and the EU picture is different.** Not just
   market withdrawal: **all trials and all expanded-access programs are discontinued** (confirmed in the
   registry's own termination text, `NCT05023655`, updated 2026-11-17; EAPs `NCT04225429` /
   `NCT03874455` now NO_LONGER_AVAILABLE). In the **EU it was never authorised at all** — the orphan
   designation was removed from the Union Register in **April 2026**. EZH2i-as-MHC-I-primer is
   **F5-global**, not F4-US.
3. **The p300/CBP node held and strengthened.** Inobrodib advanced to **phase 3** (`NCT07772024`,
   recruiting) — but still **no sarcoma arm anywhere**, and the *other* p300/CBP bromodomain inhibitor
   **TT125-802 completed its only trial (2026-06-30) with no results posted**. Net: the *molecule class*
   is more real, the *route for this patient* is not.
4. **Three CIC-rearranged-sarcoma trials exist that the catalog does not carry** — including one
   **CIC-specific** interventional study (`NCT06414434`, BTX-A51) and a *recruiting* ultra-rare-sarcoma
   pembrolizumab basket that explicitly lists CIC-rearranged sarcoma (`NCT07089992`).

**Top three literature deltas** (details in Part 2): **Minnelide in a CIC::DUX4 GEMM** (*J Clin Invest*,
PMID 42302177) · **CDK2+CDK9 co-targeting of MYC in CIC-rearranged sarcoma**, with the first
CIC::NUTM1 patient-derived model (*Commun Med*, PMID 42972022) · **GPX4/FSP1 as a ferroptotic
vulnerability in Ewing sarcoma** (*Front Oncol*, PMID 42865994) — the last one is the first
round-cell-family data under the Era-B persister claim, which until now rested entirely on pan-cancer
work.

**And one genuine refutation-shaped result:** the catalog's §4 SLFN11 spine now has its **first sarcoma
data** — and it **complicates** rather than confirms. In osteosarcoma (*Br J Cancer*, PMID 42686854)
SLFN11 is a *context-dependent* outcome predictor that can be "positive, negative, or neutral" by tumour
type. The catalog's framing ("SLFN11-positive → chemo-sensitive") is a *functional* claim that survives;
the *prognostic* corollary does not transfer cleanly.

---

# §0. Verification-state register (read this first)

Three states only. **`VERIFIED`** = read live from a primary registry or the paper's own abstract on
2026-12-18, with source and identifier recorded in the entry. **`IN PROGRESS`** = identifier confirmed
live but the claim is not fully established (abstract not read, or the posted data were
uninterpretable). **`NOT YET CHECKED`** = never queried this session; **assume nothing about it**.

## Part 1 — perishable statuses (10 requested + extras found)

| Item | State | Note |
|---|---|---|
| 1 Tazemetostat — US withdrawal, trials, EAPs | **VERIFIED** | ClinicalTrials.gov `NCT05023655` / `NCT04225429` / `NCT03874455` + sponsor release + trade coverage, all 2026-12-18 |
| 1b Tazemetostat — EU status | **IN PROGRESS** | EMA orphan EU/3/18/2004 removal (April 2026) **VERIFIED**; existence/outcome of any EU **marketing-authorisation application NOT YET CHECKED** (EMA search 403, EPAR URL 404) |
| 1c Tazverik — Drugs@FDA application record | **NOT YET CHECKED** | accessdata.fda.gov DAF endpoint timed out twice; not retried |
| 2 Valemetostat — FDA / PMDA / trials | **VERIFIED** | FDA OOPD record + 12 ClinicalTrials.gov records. *Japanese approval dates come from a secondary review, not PMDA directly → see §3e.9* |
| 3 Entinostat | **VERIFIED** | `NCT07888114`, `NCT03838042` |
| 4 Romidepsin | **VERIFIED** | `NCT00112463`, `NCT01638533`, `NCT01537744` |
| 5 p300/CBP inhibitors (inobrodib, TT125-802) | **VERIFIED** for status; **IN PROGRESS** for the `NCT03568656` results | 5 trial records read; posted **efficacy** outcomes of `NCT03568656` **NOT YET CHECKED** (only safety/lab/QTcF tables read) |
| 6 N-803 / Anktiva | **VERIFIED** | FDA approval page + 2026-10-14 expansion (trade + sponsor release) + 18 trial records. *FDA's own page for the 2026 expansion NOT YET CHECKED — it is not on the 2024 approval page* |
| 7 Nivolumab + relatlimab | **VERIFIED** | FDA label 761234s011 + approval letter + Swissmedic SwissPAR |
| 8 REGOBONE `NCT02389244` | **VERIFIED** | Registry record + PubMed publication search |
| 9 NTX1088 `NCT05378425` | **VERIFIED** | Registry record |
| 10 T-VEC + pembro `NCT03069378` | **VERIFIED** | Registry record + posted results |
| 11 RP1 / Tudriqev | **VERIFIED** | FDA product page fda.gov/vaccines-blood-biologics/tudriqev + 5 trial records |
| §1a extra trials (`NCT06414434`, `NCT07089992`, `NCT06820957`, `NCT05918640`, `NCT07188532`) | **VERIFIED** | Full records read individually |
| EU CTIS / WHO ICTRP cross-check for any of the above | **NOT YET CHECKED** | Only ClinicalTrials.gov was queried; EU-side trial availability is therefore **unknown**, not absent |
| FAERS / EudraVigilance / Yellow Card signals | **NOT YET CHECKED** | No pharmacovigilance portal was queried this session |

## Part 2 — literature items

| Item | State |
|---|---|
| **L1** Minnelide CIC::DUX4 GEMM · **L2** CDK2+CDK9 CIC · **L5** WHO STB6 · **L10** SLFN11 paediatric/osteosarcoma · **L11** alkylator→SLFN11→PARP1 · **L12** HDAC3–SLFN11 · **L13** GPX4/FSP1 Ewing · **L17** IL1RAP CAR-imNK · **L20** ICAM-1/CVA21 Ewing · **L21** EWSR1-FLI1 peptide vaccine · **L22** SV-ctDNA MRD · **L25** p300/CBP review | **VERIFIED** (abstract read verbatim 2026-12-18; PMID + DOI confirmed via E-utilities) |
| **L3** ecubectedin/PM54 · **L4** HMGA2 IHC · **L7** Nano-RAPID · **L8** NL Ewing epidemiology · **L9** ancillary testing vs WHO · **L14** Ewing ROS/OXPHOS programs · **L15** ovarian persisters · **L16** shogaol Ewing · **L18** IL1RAP ADC · **L19** Trp–Kyn–AHR Ewing · **L23** NK paediatric STS review · **L24** adoptive cell therapy review | **VERIFIED 2026-12-20 (night 4) — abstracts read verbatim via E-utilities `efetch`; all twelve PMIDs resolve and every title matches its claim → see Addendum C.** Was `IN PROGRESS` (title-level only). Full text still unread, so `[VERIFY]` persists for tables, per-subgroup n and CIs, and none may enter a protocol version on an abstract alone. **Part 2's literature pass is now 24/24 abstract-verified.** |
| `NCT05023655` posted results (tazemetostat/ARID1A) | **IN PROGRESS** — results read but **uninterpretable** (unit/denominator inconsistency); no rate asserted |
| `NCT04917042` tazemetostat MPNST ORR 0% / PFS 1.9 mo | **VERIFIED** (registry results section) |

### Part 2 searches planned but **NOT YET CHECKED** (never run)

These are gaps, not negative results. **Nothing may be inferred from their absence.**

- **GEO / dataset sweep** — no new CIC-DUX4 or round-cell accession search was run; `GSE248040` and the
  Nat Commun 2025 tumoroid drug-screen data (June refresh §F) remain **unmined** and unre-checked.
- **BCOR-altered sarcoma therapeutics** — the `BCOR sarcoma` query returned 28 records, but they were
  **triaged by title only** and almost all were uterine/endometrial or case reports. **No BCOR item was
  carried into Part 2.** Given D4 = 0.386 and BCOR-altered sarcoma being a named D4 candidate, this is a
  material gap.
- **Methylation-classifier literature** beyond two titles (`PMID 43003232`, `PMID 42996255` preprint) —
  the Heidelberg/sarcoma-classifier line was not pursued.
- **Microbiome, host-biology, nutrition, exercise, metabolic/sarcopenia** (ADR-0005 scope) — **no search
  run at all** this session.
- **mRNA/BNT162b2** supplementary-team scope — **no search run.**
- **Hyperthermia / HIFU / radiation-priming (M7)**, repurposing, ethnopharmacology — **no search run**
  (L16 surfaced incidentally from a ferroptosis query, not from a phytotherapy sweep).
- **Checkpoint/LAG-3 follow-up** — no search for new work following the npj Precis Oncol 2025 CDS
  dual-ICB case (PMID 40128305).
- **MCL1 / cardiotoxicity update** (June refresh §D) — **not re-checked**; BRD-810's status since
  2026-06 is **unknown**.
- **Condensate / LLPS frontier** (Sim 9, June refresh §E) — **not re-checked**; whether a DUX4 or
  CIC-DUX4 condensate study has appeared since June is **unknown**.
- **Retraction / correction watch** on anything the catalog already cites — **not run.** The June refresh
  caught a WEE1 error only because it ran this check; it was not run tonight.

---

# Part 1 — Perishable status re-verification (access date 2026-12-18)

**Part 1 state: COMPLETE for the ten requested agents** (plus RP1 and five incidental trials). Exceptions
are itemised in §0: tazemetostat's EU marketing-authorisation history, the Drugs@FDA application record,
`NCT03568656`'s efficacy outcomes, and the FDA's own page for the 2026 Anktiva expansion.

All ClinicalTrials.gov records read via `https://clinicaltrials.gov/api/v2/studies/{NCT}` on
2026-12-18. F-bands per `simulation-output/translational-feasibility-layer.md`; R-codes per
`feasibility-attrition-reason-extension.md` (ADR-0013).

| # | Agent | Catalog's recorded status | **Status today (2026-12-18) + source** | Changed? | Band / R-code |
|---|---|---|---|---|---|
| 1 | **Tazemetostat** (EZH2i) | "withdrawn from all US indications 2026-03-09 (secondary malignancies)", R4, **F4-US** | **Confirmed and broader than recorded.** Withdrawal 2026-03-09, all indications (FL + epithelioid sarcoma), *all Ipsen markets*, effective immediately; driver = IDMC signal of **secondary haematologic malignancies** in phase Ib/III **SYMPHONY-1** (taz + lenalidomide + rituximab). **Additionally: all active trials and all EAPs discontinued** — the registry's own termination text on `NCT05023655` (updated 2026-11-17) reads *"Ipsen has discontinued all active tazemetostat clinical trials and expanded access programs due to the emergence of a clinically unfavorable benefit risk profile for tazemetostat in combination with lenalidomide and rituximab"*; EAPs `NCT04225429` (epithelioid sarcoma) and `NCT03874455` (solid tumours) both **NO_LONGER_AVAILABLE** (updated 2026-07-01). **EU: never had a marketing authorisation**; EMA orphan designation **EU/3/18/2004 removed from the Union Register April 2026 at sponsor request**. Sources: Ipsen release 2026-03-09 (Euronext); targetedonc.com 2026-03-10; ClinicalTrials.gov `NCT05023655`/`NCT04225429`/`NCT03874455`; EMA orphan page EU/3/18/2004 | **YES — worse** | **F5-global** (was F4-US). R4 regulatory **+ R2 trial-fail** — note the attribution is *dual*: a confirmatory-trial safety signal drove a regulatory action. Under ADR-0013 the R2 component **does** carry biology, but it is **class-safety** biology (EZH2i → secondary malignancy), not target invalidation (not R1). EZH2i-as-MHC-I-primer therefore loses its *vehicle*, not its *rationale*. |
| 2 | **Valemetostat** (EZH1/2i) | "the alternative EZH2i, in trials" | **Japan-only approval; no FDA approval.** PMDA: approved Sept 2022 (r/r ATL) and 2024 (r/r PTCL) as **Ezharmia**. FDA: orphan designation for PTCL (12/01/2021) with explicit *"Not FDA Approved for Orphan Indication"* in the FDA OOPD database; no 2026 FDA action found. Pivotal `NCT04703192` (VALENTINE-PTCL01) **ACTIVE_NOT_RECRUITING, results posted**, updated 2026-10-23. A US **expanded-access** medical-access program for r/r PTCL is now listed: `NCT07862465`, status **AVAILABLE** (updated 2026-12-01). **Solid-tumour programme is real but has no sarcoma arm:** `NCT07303387` (phase 2 solid tumours — clear-cell endometrial / ovarian) **RECRUITING**; `NCT06244485` (+ DXd ADCs, advanced solid tumours) ACTIVE_NOT_RECRUITING; `NCT06294548` (HCC) RECRUITING; `NCT07244341` (mCRPC) RECRUITING; `NCT06644768` (1L NSCLC) ACTIVE_NOT_RECRUITING. Also note `NCT03879798` (SCLC + irinotecan) **TERMINATED "due to DLTs"**. Sources: FDA OOPD detailedIndex cfgridkey=850021; ClinicalTrials.gov records above | **YES — expanded** (solid-tumour footprint grew; an EAP now exists) | **F3-global / F1-Japan-for-PTCL-only.** No sarcoma arm → for this case the only realistic route is a solid-tumour basket or single-patient access. **R0** for sarcoma (never built). The DLT termination in SCLC is a tolerability caution worth carrying. |
| 3 | **Entinostat** (class-I HDACi) | SLFN11-reactivation route, status unrecorded | **A recruiting paediatric sarcoma trial now exists.** `NCT07888114` — *"A Single-Center Clinical Study Evaluating the Safety and Antitumor Activity of Entinostat in Children With Malignant Soft Tissue Sarcoma Harboring PAX-family Gene Abnormalities"*, **RECRUITING**, phase 1, n=16 est., Beijing Tongren Hospital, updated 2026-10-15; two cohorts — entinostat monotherapy and entinostat + VAC/VTC chemotherapy. Also `NCT03838042` (INFORM2, nivolumab + entinostat, paediatric refractory CNS/solid) **ACTIVE_NOT_RECRUITING**, updated 2026-12-01. Source: ClinicalTrials.gov | **YES — new** | **F3** (clinical-stage in sarcoma, but PAX-fusion-selected and single-centre, so not an access route for this case). Mechanistically it is the **first registered HDACi-in-sarcoma study with a chemo-combination arm** — the design the catalog's HDACi→SLFN11 route would need. |
| 4 | **Romidepsin** (class-I HDACi) | same route | **No active sarcoma programme.** All sarcoma-touching records are historical and **COMPLETED**: `NCT00112463` (phase 2, metastatic/unresectable soft-tissue sarcoma; results posted), `NCT01638533` (phase 1, incl. recurrent adult soft-tissue sarcoma; completed, last update 2025-02-06), `NCT01537744` (oral azacitidine + romidepsin, incl. liposarcoma; completed). No recruiting sarcoma trial as of 2026-12-18. Source: ClinicalTrials.gov | **No change** (confirmed dormant) | **F4** for sarcoma — approved drug (US, CTCL/PTCL class), but **R0/R3**: the sarcoma trials ran unselected and closed. A biomarker-enriched (SLFN11-methylated) re-ask has never been done. |
| 5 | **p300/CBP inhibitors** | inobrodib `NCT04068597` RECRUITING, `NCT03568656` COMPLETED; TT125-802 `NCT06403436` ACTIVE_NOT_RECRUITING; band ≈ **F3**, no sarcoma arm | **Mixed — the class advanced, the solid-tumour route narrowed.** **`NCT04068597`** (inobrodib, haematological) still **RECRUITING**, phase 1/2, n=250 est., primary completion 2027-03-31, updated 2026-06-19. **NEW: `NCT07096778`** (inobrodib + pomalidomide + dexamethasone, r/r MM, phase 2) **RECRUITING**, updated 2026-09-16, and **`NCT07772024`** (same combination vs standard available therapy, **phase 3**) **RECRUITING**, updated 2026-11-19 — inobrodib is now a **phase-3 asset**. **`NCT03568656`** (advanced solid tumours) **COMPLETED**, primary completion 2025-07-06, **results first posted 2026-09-25** (n=219 actual; 36 dose/schedule/combination groups incl. a Part H1 **atezolizumab** combination; the posted primary outcomes are safety/laboratory/QTcF shift tables — the ones I read show dose-dependent thrombocytopenia and QTcF prolongation, consistent with an on-target but narrow window). **`NCT06403436`** (TT125-802) **COMPLETED 2026-06-30, no results posted**, updated 2026-07-06 — this is a **downgrade from ACTIVE_NOT_RECRUITING**. **Still no sarcoma arm in any p300/CBP trial.** Sources: ClinicalTrials.gov, all five records | **YES — both directions** | **F3 maintained, with a changed shape.** The *drug* is more credible (phase 3, results posted, pharmacodynamic modulation achievable in patients — see PMID 42229678 in Part 2); the *solid-tumour arm* is now a closed phase-1 and a silent completed study. **No R-code applies** (nothing was stopped for failure). For protocol-v4's central p300/CBP node this is **net-neutral-to-positive on the mechanism, net-negative on the near-term access route.** |
| 6 | **N-803** (nogapendekin alfa inbakicept, IL-15 superagonist) | **F1-US** `[re-verify]` | **Approved and label-expanded — but route-mismatched, and now with a sarcoma trial.** FDA approved **2024-04-22** with BCG for BCG-unresponsive NMIBC with CIS ± papillary tumours (Anktiva; FDA "Resources for Information on Approved Drugs" page, content current 04/22/2024). **Label expanded 2026-10-14** to include high-grade **papillary-only** BCG-unresponsive NMIBC, by extrapolation from the CIS data rather than a new trial (ImmunityBio/Altor release 2026-10-14; FDA notice; trade coverage). **The approved route is intravesical**, so systemic use in sarcoma is off-label *and* off-route. **NEW and directly relevant: `NCT07261657`** — *"A Pilot Trial of N-803 in Patients With Synovial Sarcoma and Myxoid/Round Cell Liposarcoma Previously Treated With Adoptive Cellular Therapy"*, **RECRUITING**, early phase 1, n=8 est., PI Seth Pollack, updated **2026-12-05**. Also note programme churn: `NCT03520686` (QUILT-2.023, phase 3 NSCLC) **TERMINATED**; `NCT07524257` and `NCT07492875`/`NCT07492888` (phase 2/3) **WITHDRAWN** on *sponsor decision* / *new protocol developed*. Source: ClinicalTrials.gov; FDA | **YES — label expanded; first sarcoma trial** | **F1-US as a marketed drug; F2 for a round-cell-family question** via `NCT07261657`. The withdrawn phase-3 NSCLC programme is **R5 commercial / R4-adjacent sponsor decision, not R1** — it says nothing about IL-15 biology. |
| 7 | **Nivolumab + relatlimab** (Opdualag) | **F1-US** `[re-verify]` | **Still approved, still melanoma-only.** Initial US approval 2022; current label (BLA 761234, supplement s011) carries a **Warnings & Precautions revision dated 6/2026** (severe/fatal immune-mediated adverse reactions); FDA approval letter 761234Orig1s011ltr (2026). **No new indication**; no sarcoma indication. EU/UK: advanced melanoma 1L, adults and adolescents ≥12. **Switzerland: indication extension approved 2026-04-20** (Swissmedic SwissPAR, PD-L1 <1%). Sources: accessdata.fda.gov label 761234s011lbl.pdf; Swissmedic SwissPAR 68609 | **Minor — safety-language revision only** | **F1-US / F1-EU as a marketed drug, off-label for sarcoma.** The npj Precis Oncol 2025 CDS response case (PMID 40128305, §C of the June refresh) remains the only CIC-DUX4-adjacent signal; nothing new found. |
| 8 | **REGOBONE / `NCT02389244`** CIC cohort | "results pending, not negative" (R-code annotation) | **Trial is now COMPLETED and results are still unposted.** Overall status **COMPLETED**; actual primary completion **2024-10-25**; actual study completion **2025-09-03**; last update 2026-07-17; status verified 2025-09; **hasResults = false**; n=163 actual; conditions explicitly include **"CIC-Rearranged Sarcoma"**. PubMed searches for a REGOBONE CIC publication returned nothing (the Ewing cohort PMID 37914801 (2023) and chordoma cohort PMID 37285716 remain the published arms; pooled DDI analysis PMID 40412007, 2025). Source: ClinicalTrials.gov `NCT02389244`; PubMed | **YES — "ongoing, pending" → "closed, still unreported"** | The ADR-0013 annotation **holds but hardens**: still **not negative biology**, but now **>14 months past study completion with no posted results and no publication**. This is a *reporting* gap, and it is the single cheapest piece of real CIC-cohort efficacy data in existence. **Flag for the maintenance rule in `findings-ranking.md`.** |
| 9 | **NTX1088** (anti-PVR/CD155) | phase 1 | **`NCT05378425` ACTIVE, NOT RECRUITING**, phase 1 FIH, n=90 est., Nectin Therapeutics, monotherapy and + pembrolizumab, advanced solid malignancies; **last update 2026-04-24** — i.e. **no update in ~8 months**, which is itself a soft signal. No results posted. Source: ClinicalTrials.gov | **YES — RECRUITING → ACTIVE_NOT_RECRUITING** (enrolment closed) | **F4** (was F3). No stop reason recorded → **no R-code**; do **not** read closure of enrolment as failure. |
| 10 | **T-VEC + pembrolizumab in sarcoma, `NCT03069378`** | ORR 30% | **ACTIVE_NOT_RECRUITING** (primary completion 2025-07-22; estimated study completion 2027-03; updated 2026-06-18). **Results were posted 2025-10-29** — i.e. *before* the last refresh, which did not carry them. Registry primary outcome, "Best Objective Response Rate (CR+PR), RECIST 1.1, 24 weeks", single group of **41** participants: **CR+PR = 13, SD = 13, PD = 14 → 13/41 = 31.7%**. Conditions listed: Sarcoma, Epithelioid Sarcoma, Cutaneous Angiosarcoma. Source: ClinicalTrials.gov results section | **YES — results now in the registry**; the catalog's 30% is **consistent** (31.7% registry-wide) | **F2** unchanged (T-VEC approved for melanoma; sarcoma use trial-only). No new publication found. **Important denominator caveat:** the 31.7% is across the whole 41-patient multi-cohort study; it is **not** a round-cell-sarcoma figure, and no CIC or Ewing-family patient is identifiable in the posted data. |
| 11 | **RP1** (vusolimogene oderparepvec) | "twice-rejected FDA path" | **APPROVED. The catalog entry is obsolete.** FDA **accelerated approval 2026-08-06** as **Tudriqev** (vusolimogene oderparepvec-wtpg, Replimune), with nivolumab, for adults with unresectable advanced **cutaneous melanoma** progressing on a PD-1-blocking regimen; basis ORR + DoR; continued approval contingent on confirmatory verification. History confirmed: CRL July 2025, second CRL April 2026, resubmission accepted with PDUFA 2026-08-02, ODAC-equivalent (Cell/Tissue/Gene Therapies Advisory Committee) vote 10–3 in favour. Confirmatory phase 3 `NCT06264180` (IGNYTE-3) **RECRUITING** (updated 2026-07-14). **NEW sarcoma trial: `NCT06898970`** — phase 2 with safety lead-in, **intratumoral VO + pembrolizumab in angiosarcoma**, **RECRUITING**, n=18 est., updated 2026-08-28, explicitly *"the first study evaluating this novel combination in participants with advanced angiosarcoma."* Counter-signal: `NCT06067061` (neoBREASTIM, RP1 + atezolizumab, TNBC) **TERMINATED — "insufficient recruitment"**; `NCT06590480` (melanoma EAP) **NO_LONGER_AVAILABLE**. Sources: FDA Tudriqev product page (fda.gov/vaccines-blood-biologics/tudriqev); ClinicalTrials.gov | **YES — the biggest single change in this refresh** | **F2-US** (was F4): marketed in the US for a different indication → an off-label/compassionate conversation is now *possible in principle*, and there is a live sarcoma arm. **R-code on the TNBC closure = R5 (recruitment/commercial), not R1/R2.** **Still bounded by the visceral-anatomy constraint ADR-0019 already records** — this patient's disease is lung-nodular, and the approved and trialled route is **intratumoral**, which lung nodules do not readily accommodate. The regulatory barrier fell; the **delivery** barrier did not. |

## 1a. Trials the catalog does not carry (found incidentally, all verified 2026-12-18)

These change *feasibility*, not tier or mechanism (ADR-0018: the modality axis moves feasibility only).

| NCT | What it is | Status (2026-12-18) | Why it matters here |
|---|---|---|---|
| **`NCT06414434`** | *"A Pilot Study of BTX-A51 in Patients With Metastatic and/or Recurrent Liposarcomas Characterized by MDM2 Amplifications, Myxoid Liposarcoma, and **CIC-Rearranged Sarcoma**"* — phase 1, n=24 est., PI Michael Wagner; BTX-A51 is a multi-kinase inhibitor whose reported targets include CK1α, CDK7 and CDK9 | **ACTIVE, NOT RECRUITING**; start 2024-09-30; est. primary completion 2027-01-15; updated 2026-06-29 | **The only interventional trial with a named CIC-rearranged-sarcoma cohort now running.** It converges independently with the new CDK2/CDK9 result (PMID 42972022) on **transcriptional-CDK dependence** in CIC-rearranged sarcoma. Enrolment is closed, so it is an **information source, not an access route**: a readout here would be the first prospective targeted-therapy signal in this entity. **F4** for access, but high VoI. |
| **`NCT07089992`** | **URSa-1** — *"A Minibasket Study of Pembrolizumab in Ultra-Rare Sarcomas"*, MSKCC, phase 2, n=32 est.; registry condition list includes **CIC-rearranged sarcoma** | **RECRUITING**; start 2025-12-04; est. primary completion 2028-12; updated 2026-07-27 | A **currently-open checkpoint-monotherapy route** for a CIC-labelled or ultra-rare round-cell sarcoma — the first such route the catalog can point at. Tempers the "round-cell sarcomas are too rare for dedicated trials" line in the v4 framing. **F2.** Note this is PD-1 **monotherapy** into a documented immune-cold baseline, which is exactly the configuration the June refresh argued against (prime first, then checkpoint) — so it is an access route, not an endorsement. |
| **`NCT06820957`** | COG randomised **phase 2/3**, VIrR (vincristine–irinotecan–regorafenib) + VDC/IE vs VDC/IE in **newly diagnosed metastatic** Ewing *and other round-cell sarcomas*; condition list includes **CIC-Rearranged Sarcoma, Metastatic Undifferentiated Round Cell Sarcoma, Round Cell Sarcoma With EWSR1-non-ETS Fusion, Sarcoma With BCOR Genetic Alterations** | **TERMINATED — whyStopped: "Drug supply issues"**; actual enrolment **2**; updated 2026-10-02 | A textbook **ADR-0013 R5 (commercial/logistics)** closure: the single largest planned prospective dataset covering *exactly this patient's diagnostic category* (driver-unresolved metastatic round-cell sarcoma) died of drug supply after two patients. **Carries zero negative biology** and should never be cited as one. It also means the regorafenib question in round-cell sarcoma stays unanswered on *both* ends (REGOBONE unreported, this trial terminated). |
| **`NCT05918640`** | *"Lurbinectedin in FET-Fused Tumors"*, CHOP, phase 1/2; phase 1 requires a documented **FET fusion (EWSR1, FUS or TAF15)** | **RECRUITING**; updated 2026-09-01 | Fusion-**contingent** by eligibility: a driver-unresolved case is **excluded** unless long-read sequencing finds a FET fusion. Concrete illustration of why driver resolution has residual option value (ADR-0008 as qualified by `CASE-BASELINE.md` §5b): resolving the driver re-opens enrolment doors, not just biology. |
| **`NCT07188532`** | **BEAR** (Mayo) — biologically-adapted dose-escalated radiotherapy; conditions: Ewing sarcoma **and "Round Cell Sarcoma With EWSR1-non-ETS Fusion"** | **RECRUITING**; updated 2026-10-02 | Local-regional modality (M5) route that admits a non-canonical round-cell entity. Feasibility note only. |

---

# Part 2 — Literature delta, 2026-06-01 → 2026-12-18

> **⚠ Part 2 state: STOPPED MID-PASS.** The searches listed in §0 under *"planned but NOT YET CHECKED"*
> were never run — most importantly **BCOR-altered sarcoma therapeutics, the methylation-classifier
> literature, the GEO/dataset sweep, the host-biology lane, and the retraction/correction watch.** Twelve
> of the 25 items below are **title/identifier-level only** (`IN PROGRESS`). Treat the coverage as a
> **partial sample of the window, not a sweep of it**, and do not read the absence of a topic here as
> evidence that nothing was published on it.

Searched PubMed via E-utilities with `datetype=pdat`, `mindate=2026/06/01`, `maxdate=2026/12/18`
across: CIC-rearranged sarcoma · CIC::DUX4 · undifferentiated round cell sarcoma · round-cell
methylation classifier · SLFN11 (± sarcoma) · BCOR sarcoma · ferroptosis/GPX4 sarcoma · drug-tolerant
persisters · NK cells in sarcoma · Ewing immunotherapy · sarcoma ctDNA/MRD · p300/CBP · CDK9 ·
EWSR1-non-ETS. All PMIDs and DOIs below were returned by esummary/efetch today; the abstracts quoted
were read via `efetch`. **No citation here is reconstructed from memory.**

## 2a. CIC-direct (discounted to ~0.36 per §5a, not excluded)

| # | Finding | Tier | Directness (Era-B) | Citation | What it changes |
|---|---|---|---|---|---|
| **L1** | **Minnelide is a selective inhibitor of CIC::DUX4 sarcoma, active in a new GEMM and in human CDS xenografts.** A transcription-modulator drug screen on human CDS lines identified Minnelide; mechanism is **via xeroderma pigmentosum type B (XPB/ERCC3) → altered phosphorylation of RPB1, the largest RNA Pol II subunit → RPB1 degradation → apoptosis**. Tested in a next-generation **dual-recombinase (Cre + FLPE) FLEx-switch "dFLEx CDS" GEMM** built specifically to fix the spontaneous-tumour leakiness of the three prior CDS GEMMs. Authors note Minnelide "has already been demonstrated to be safe in clinical trials." | **Preclinical-Animal** (GEMM + human xenograft) | **P0-if-D1/D2** → weighted ~0.36. Fusion-contingent: the screen and the model are CIC::DUX4-specific. | ***J Clin Invest* 2026;136(14):e202218** — PMID **42302177**, PMCID PMC13367964, DOI 10.1172/JCI202218 (Browne, Kirsch et al., Duke). Abstract read 2026-12-18. Update of bioRxiv 2025.11.06.687065. | **New entry, and the strongest CIC-direct therapeutic result since the MCL1 tumoroid papers.** It is *mechanistically adjacent to* but **distinct from** the catalog's p300/CBP node: both throttle fusion-driven transactivation, but Minnelide acts on the **Pol II machinery itself**, downstream of any coactivator. **Driver-contingent — tag it so.** Also note the honest caveat the abstract itself implies: triptolide/Minnelide is a *global* Pol II transcription inhibitor, so "selective for CDS" is a therapeutic-index claim about a non-selective agent. Evidence in CIC-DUX4 specifically? **Yes — direct**, and that is rare enough to be worth saying. |
| **L2** | **CIC-rearranged sarcoma depends on MYC and is vulnerable to CDK2 inhibition; CDK2 + CDK9 co-inhibition is synergistic.** New **patient-derived cell lines and matched xenografts from both CIC::DUX4 and CIC::NUTM1 tumours** (the authors state this includes the **first CIC::NUTM1 model**). The CDK2 inhibitor **tagtociclib** suppresses MYC-regulated transcription, inhibits proliferation and reduces xenograft growth; adding CDK9 inhibition further suppresses MYC-driven transcription, enhances apoptosis and improves tumour control in vitro and in vivo. | **Preclinical-Animal** (patient-derived lines + NSG xenografts) | **P0-if-D1/D2** → ~0.36, **but partially extends to D2** because a CIC::NUTM1 model is included — this is one of the few results that spans two driver hypotheses. | ***Commun Med (Lond)* 2026;6(1):572** — PMID **42972022**, PMCID PMC13728178, DOI 10.1038/s43856-026-01956-1 (Odom-Lewis, Schaefer et al., BWH/DFCI). Abstract read 2026-12-18. | **New entry + independent convergence with `NCT06414434` (BTX-A51, a CDK9/CDK7/CK1α inhibitor in a CIC cohort).** Two independent lines — one preclinical, one already-enrolled clinical — now point at **transcriptional-CDK dependence in CIC-rearranged sarcoma**. The catalog's V1 "throttle" vector carries CDK4/6i; this is a **different CDK axis** (CDK2 cell-cycle entry + CDK9 Pol II CTD elongation), and per ADR-0021 it has the same limitation as CDK4/6i: **it targets the cycling bulk**, which chemotherapy has already handled twice in this patient. Driver-contingent. |
| **L3** | **Novel transcriptional inhibitors ecubectedin and PM54 show antitumour activity in soft-tissue sarcoma PDX panels** (the panel surfaced in a CIC-rearranged search). Same PharmaMar trabectedin/lurbinectedin chemical family. | **Preclinical-Animal** (PDX) | **P2 sarcoma** (panel-level; CIC involvement not confirmed from the abstract) | ***Cancer Res Commun* 2026;6(9)** — PMID **42600063**, DOI 10.1158/2767-9764.CRC-26-0377 | Reinforces the **trabectedin-family** link the June refresh flagged from the Cancer Res 2022 IGF1R paper. Low-weight; listed for completeness. `[VERIFY]` — I did not read this full text and cannot confirm a CIC line is in the panel. |
| **L4** | **HMGA2 immunohistochemistry in CIC-rearranged sarcoma and other small round/epithelioid tumours** — diagnostic marker study. | **Preclinical-Cell** / diagnostic | **P1-P0 band** | ***Histopathology* 2026;89(1)** — PMID **41804677**, DOI 10.1111/his.70126 | Touches the **HMGA2 → IGF2BP/IGF2 → IGF1R → AKT/mTOR** axis the June refresh verified (PMID 34903601). An IHC marker on an axis the catalog already carries → **a potentially recoverable P1-archived-FFPE readout**, which is relevant to the provenance taxonomy in `biomarker-voi-provenance-extension.md`. Not a therapeutic finding. |

## 2b. Driver-unresolved / classification — **the highest-priority category for this case (D4 = 0.386)**

| # | Finding | Tier | Directness | Citation | What it changes |
|---|---|---|---|---|---|
| **L5** | **The WHO Classification of Soft Tissue and Bone Tumours, 6th edition (STB6), is published.** Drafted by 203 editors/authors from 27 countries; "essential" and "desirable" diagnostic criteria refined and resource-stratified; **19 new tumour types (entities) added**; "variant" retired in favour of "morphological pattern"; the volume contains **"undifferentiated spindle and round cell sarcomas (n=4)"** among 62 sarcomas total. | **Established** (guideline/classification) | **Fusion-agnostic — full weight.** This is the nomenclature the case's own pathology report is written against. | ***Am J Surg Pathol* 2026;50(12):e48–e64** — PMID **42839882**, PMCID PMC13742349, DOI 10.1097/PAS.0000000000002624 (Hornick, Bovée, Antonescu et al.; WCT Standing Editorial Board). Abstract read 2026-12-18. | **The single most consequential item in this refresh for the D4 hypothesis, and the catalog does not carry it at all.** Every classification statement in `protocol-v1..v4`, `CASE-BASELINE.md` and the pathology framing is implicitly WHO-5th-edition. **What I could NOT establish from the abstract: whether CIC-rearranged sarcoma's placement, criteria or subtypes changed, and which of the 19 new entities are round-cell.** That requires the book or the chapter, which I could not access. → **Action, not a conclusion:** this is a concrete, bounded, high-VoI reading task — "does STB6 change how this tumour would be classified, and does it add an entity that fits it?" directly interrogates D4. |
| **L6** | **Superficial Ewing sarcoma and neurocristic FET::ETS tumours define a diagnostic "gray zone"** — methylation-informed study of entities that are *morphologically and genetically* Ewing-like but behave and classify differently. | **Preclinical-Cell** / diagnostic-cohort | **P1 — up-weighted under Era B** | ***Mod Pathol* 2026;** — PMID **43003232**, DOI 10.1016/j.modpat.2026.101113 | Concrete published support for the `CASE-BASELINE.md` §2 guardrail that **"Ewing-like" is a morphological descriptor covering several entities, not a molecular diagnosis** — written by the field itself, not inferred by us. Confirms existing framing rather than changing it, but it upgrades that framing from *our assertion* to *cited*. |
| **L7** | **Nano-RAPID: integrated sarcoma diagnosis using a nanopore sequencer.** | **Preclinical-Cell** / method | **P2 sarcoma; fusion-agnostic method** | ***Genes Chromosomes Cancer* 2026;65(9)** — PMID **42752933**, DOI 10.1002/gcc.70174 | **Directly relevant to `diagnostic-information-gain-layer.md` (ADR-0015) and to Sim 8's top-EVSI test.** Sim 8 ranked **long-read WGS+RNA-seq above DUX4 IHC above methylation array**; the standing objection has always been turnaround and tissue budget. A nanopore-based integrated sarcoma diagnostic speaks to exactly that acquisition-burden denominator. `[VERIFY]` — abstract not read in full; I confirmed the identifier and title only, so **do not quote performance characteristics**. |
| **L8** | **Increased incidence and improved survival of Ewing and Ewing-like sarcomas in children/young adolescents in the Netherlands since the 1990s** — population-based. | **Dietary-Observational**-adjacent / epidemiological cohort | **P1 — the "Ewing-like" grouping is exactly this case's descriptor** | ***Cancer Med* 2026;15(11)** — PMID **42967889**, DOI 10.1002/cam4.72429 | Background epidemiology for the "Ewing-like" bucket. Does not change any hypothesis; included because it is the only population-level data on the category in this window. `[VERIFY]`. |
| **L9** | **Ancillary testing in paediatric non-CNS solid tumours: a real-world comparison with WHO criteria.** | **Preclinical-Cell** / diagnostic-practice | Fusion-agnostic | ***J Clin Pathol* 2026** — PMID **42791067**, DOI 10.1136/jcp-2026-210719 | Relevant to the **CIC FISH false-negative** and testing-adequacy question that underpins the D1 posterior — but note that specific citation (C10) is the other worker's, so I do not touch it. Listed as a pointer only. `[VERIFY]`. |

## 2c. SLFN11 — the catalog's §4 spine finally gets sarcoma data (and it cuts both ways)

The chemosensitivity layer's §4 states plainly that the SLFN11 prediction rests on **zero sarcoma data**.
That is no longer strictly true.

| # | Finding | Tier | Directness | Citation | What it changes |
|---|---|---|---|---|---|
| **L10** | **SLFN11 in paediatric solid tumours — including osteosarcoma.** Across Wilms tumour, **osteosarcoma** and medulloblastoma, using TARGET/ICGC expression-survival analysis, promoter-methylation profiling and **CRISPR-dCas9-mediated SLFN11 re-activation**: (i) **promoter methylation regulates SLFN11 expression in paediatric cancers as it does in adult tumours**; (ii) **SLFN11 activation sensitised all three cell lines to cisplatin and to the PARP inhibitor talazoparib**; (iii) transcriptomics implicate DNA-damage-response and MAPK signalling; **but** (iv) **"SLFN11 showed tumour type-specific correlations with patient outcome, acting as a positive, negative, or neutral predictor depending on cancer context."** | **Preclinical-Cell** (+ public-cohort bioinformatics) | **P2 sarcoma** — osteosarcoma is a bone sarcoma, not a round-cell sarcoma. Up-weighted from P3 by lineage, but it is **not** P1. | ***Br J Cancer* 2026;135(11):1865–1879** — PMID **42686854**, DOI 10.1038/s41416-026-03571-2 (Jabeen, Raynaud et al., Sidra Medicine). Abstract read 2026-12-18. | **Two effects, in opposite directions, and the orchestrator should carry both.** **(a) Confirms** the catalog's *epigenetic* route: SLFN11 silencing is promoter-methylation-driven and **pharmacologically/genetically reversible**, which is the premise of the PRC2/EZH2→SLFN11 and HDACi→SLFN11 nodes. **(b) Complicates** the catalog's read: SLFN11's *prognostic* direction is **tumour-type-dependent**, so "SLFN11-positive" cannot be assumed to mean "better outcome" in an entity where it has never been measured. The *functional* claim (SLFN11 → DNA-damage sensitivity) survives; a *prognostic* inference does not. It also adds **talazoparib**, i.e. a PARPi, as the second sensitised agent — see L11. |
| **L11** | **Alkylating agents activate an SLFN11-dependent vulnerability that confers PARP-1 inhibitor sensitivity.** In BRCA1/2-wild-type clear-cell RCC: a subset of alkylating agents (**temozolomide, streptozocin**) hyperactivates PARP-1, creating acquired PARP-1 dependency and PARPi sensitivity in vitro, in xenografts and in PDX. Mechanism: **SLFN11 is selectively upregulated and boosts proteasomal degradation of BRCA1**; SLFN11 loss raises BRCA1, restores homologous recombination and rescues the cells. SLFN11 is inversely correlated with BRCA1 and potentiates TMZ+olaparib efficacy in PDX. | **Preclinical-Animal** (cell + xenograft + PDX) | **P3 — solid tumour with a named mechanism.** Kidney, not sarcoma. **But fusion-agnostic**, so it keeps full weight on the §5a axis that matters. | ***J Exp Clin Cancer Res* 2026;45(1):176** — PMID **42260628**, PMCID PMC13471403, DOI 10.1186/s13046-026-03743-1. Abstract read 2026-12-18. | **The most *generative* item in this refresh for this specific patient, and it is new to the catalog.** This patient's deep responses came from **alkylators** (cyclophosphamide, and the relapse CR from 4× **ifosfamide**). This paper provides a published mechanistic chain — **alkylating damage → PARP-1 hyperactivation → acquired PARP-1 dependency, with SLFN11 as the gating node via BRCA1 degradation** — that connects the observed clinical phenotype to a druggable follow-on. **Transfer caveats, stated plainly:** the alkylators tested were TMZ and streptozocin, **not ifosfamide or cyclophosphamide** (different adduct chemistry — ifosfamide forms interstrand crosslinks and its activity is CYP-activation-dependent); the lineage is renal; and SLFN11 in *this* tumour remains **unmeasured**. So this is a **hypothesis generator with a named falsifier**, not a transferable result. See FH-12.2. |
| **L12** | **An HDAC3–SLFN11 axis: novel class-I HDAC inhibitors restore SLFN11 and sensitise ovarian cancer cells to cisplatin and niraparib.** HDAC3 knockdown confirms HDAC3 as the key silencer in W1/W1CR ovarian lines; class-I HDACi **DS-103 and FL-007 at non-toxic concentrations** restored SLFN11 expression, sensitised cisplatin-resistant W1CR to cisplatin down to parental-line levels, and sensitised to **niraparib** — but **not** to olaparib or rucaparib, which the authors show are less SLFN11-dependent. Described as the "first time reported functional link of HDAC3 and SLFN11." | **Preclinical-Cell** (named lines W1, W1CR, SKOV-3) | **P3 — solid tumour with named mechanism.** Fusion-agnostic → full weight. | ***ACS Chem Biol* 2026;21(9):2169–2178** — PMID **42607195**, DOI 10.1021/acschembio.6c00312. Abstract read 2026-12-18. | **Sharpens the catalog's HDACi→SLFN11 node from "class-I HDACi" to "HDAC3 specifically," and adds a PARPi-selectivity caveat the catalog does not have.** Two concrete consequences: (1) among class-I HDACi, **entinostat** (HDAC1/2/3-selective benzamide) and **romidepsin** (HDAC1/2-preferring) are **not interchangeable** for this purpose — HDAC3 coverage differentiates them, which is a mechanism-level distinction the catalog currently blurs; (2) any downstream PARPi reasoning must specify **which** PARPi, because the SLFN11-dependence is not a class property. **Concentration-mismatch note:** "non-toxic concentrations" is the authors' framing for a cell-line experiment with tool compounds DS-103/FL-007; it is **not** a statement about achievable human plasma levels of entinostat or romidepsin, and must not be read as one. |
| — | **Negative result worth recording.** A full-window search for *SLFN11 in CIC-rearranged sarcoma, CIC::DUX4, Ewing sarcoma or any round-cell sarcoma* returned **nothing**. The catalog's statement that **no SLFN11 data exist in CIC-DUX4** remains **true as of 2026-12-18**. The `SLFN11 sarcoma` query returned exactly **one** record in the window — L10, osteosarcoma. | — | — | PubMed esearch, 2026-12-18 | The §4 spine moves from "zero sarcoma data" to "**one osteosarcoma paper, no round-cell data**." That is a real but small upgrade, and it does **not** justify promoting the SLFN11 prediction out of the forward lane. |

## 2d. Persisters / GPX4 / ferroptosis — the Era-B reservoir claim gets its first round-cell-family data

| # | Finding | Tier | Directness | Citation | What it changes |
|---|---|---|---|---|---|
| **L13** | **GPX4 and FSP1 define a ferroptotic vulnerability in Ewing sarcoma.** DepMap analysis shows Ewing sarcoma lines are **selectively sensitive to loss of selenium-metabolism genes relative to other lineages**, and similarly sensitive to **GPX4** knockout. Confirmed with pharmacological GPX4 inhibitors, **targeted GPX4 degraders**, and genetic knockout. **FSP1 expression level determines the magnitude of the ferroptotic response**, i.e. FSP1 is the parallel-pathway modifier. | **Preclinical-Cell** (DepMap + inhibitors + degraders + KO) | **P1 — Ewing/round-cell family, up-weighted under Era B. Arguably the closest available anchor** for a D4-leading case. | ***Front Oncol* 2026;16:1945631** — PMID **42865994**, PMCID PMC13655701, DOI 10.3389/fonc.2026.1945631 (Mhindu, Gordon et al., Univ. Iowa). Abstract read 2026-12-18. | **The single best-placed new finding in this refresh under Era-B weighting, and it is new to the catalog.** `CASE-BASELINE.md` §4 names the relapse-seeding compartment as a **"drug-tolerant persister reservoir — slow-cycling, epigenetic/reversible, GPX4-dependent,"** sourced to **class-level** persister biology (Hangauer, pan-cancer). This paper supplies **lineage-proximate** evidence that GPX4 dependence is *selectively elevated* in the round-cell family — and it adds **FSP1 as a response modifier**, which the catalog does not carry at all. **Important precision, to avoid over-claiming:** this demonstrates GPX4 dependence in **bulk Ewing lines**, *not* in a persister subpopulation. It therefore strengthens the **"GPX4 is a real dependency in this lineage"** half of the claim and leaves the **"specifically in persisters"** half where it was. Fusion-agnostic as a mechanism; the *data* are EWS::FLI1-driven lines. |
| **L14** | **Distinct ROS-adaptive and OXPHOS-dependent cellular programs underlie Ewing sarcoma heterogeneity** — proteomic dissection of subpopulations with divergent redox dependence. | **Preclinical-Cell** | **P1** | ***J Proteomics* 2027;** (epub 2026) — PMID **42925917**, DOI 10.1016/j.jprot.2026.105752 | Supplies the **intratumoural-heterogeneity substrate** that the persister model needs: distinct ROS-adaptive states within one Ewing tumour population. Pairs naturally with L13 (ferroptosis is a redox-dependent death mode) and with the inflammation/redox cautions in V2. `[VERIFY]` — title/identifier confirmed; abstract not read. |
| **L15** | **Epigenetic adaptations and vulnerabilities in ovarian-cancer drug-tolerant persister cells.** | **Preclinical-Cell** | **P3**, fusion-agnostic | ***NAR Cancer* 2026;8(4)** — PMID **42923094**, DOI 10.1093/narcan/zcag030 | Cross-lineage support for the "epigenetic and therefore reversible" property the Era-B reservoir claim asserts. Background weight only. `[VERIFY]`. |
| **L16** | **Shogaol triggers apoptosis and ferroptosis in Ewing sarcoma via a PLK1/NPM1 axis.** | **Preclinical-Cell** | **P1** by lineage | ***Free Radic Biol Med* 2026;** — PMID **42303003**, DOI 10.1016/j.freeradbiomed.2026.06.026 | A **phytochemical** (ginger-derived shogaol) with a named molecular target in the round-cell family — so it belongs in the ADR-0018 ethnopharmacology lane, not the dietary lane. **Flagged, not recommended:** the abstract gives no achievable-plasma-concentration data, 6-shogaol oral bioavailability is poor, and any such candidate must pass tier + Directness + **concentration-mismatch** + `sarcoma-chemo-interactions` before it may be listed as anything. **Do not promote.** Listed because golden rule #5 says known research is the floor, and because a ferroptosis-inducing natural product in Ewing lines sits adjacent to L13. `[VERIFY]`. |

## 2e. Immune / NK / MRD-window (fusion-agnostic → full weight)

| # | Finding | Tier | Directness | Citation | What it changes |
|---|---|---|---|---|---|
| **L17** | **IL1RAP CAR-modified, TGFβ1-imprinted NK cells + an IL-15 agonist + anti-GD2 in Ewing sarcoma.** PBMC-derived NK and **TGFβ1-imprinted NK (imNK)** cells expanded on IL-21/4-1BBL feeders, electroporated with anti-**IL1RAP** CAR mRNA. Anti-IL1RAP-CAR-NK specifically enhanced cytotoxicity and reduced tumour growth and **lung metastasis** against IL1RAP⁺ Ewing sarcoma; **TGFβ1-imprinting** improved cytotoxicity and tumour infiltration and extended survival orthotopically; the **triple combination (CAR-imNK + the IL-15 agonist NKTR-255 + dinutuximab)** beat all singles and doublets against IL1RAP⁺GD2⁺ Ewing. scRNA-seq/mass cytometry showed increased tumour-cell apoptosis, **upregulated ligands for NK inhibitory receptors** on tumour cells, and macrophage migration. | **Preclinical-Animal** (orthotopic + metastasis xenograft) | **P1 — Ewing family, up-weighted** | ***J Immunother Cancer* 2026;14(7):e014633** — PMID **42398968**, PMCID PMC13343034, DOI 10.1136/jitc-2025-014633 (Luo, Cairo et al.). Abstract read 2026-12-18. | **The most complete new V4 entry, and it lands on three catalog claims at once.** (i) It **validates the NK-first logic** of ADR-0021's post-chemo MRD window with a lineage-proximate model that explicitly addresses **lung metastasis** — this patient's disease compartment. (ii) It gives the **IL-15 agonist** class (the N-803/`NCT07261657` line, item 6) a mechanistic rationale *in the round-cell family* rather than by analogy. (iii) It independently reproduces the **inhibitory-ligand upregulation** adaptation that the immune-watchdog expansion (ADR-0006) predicts — i.e. the tumour's counter-move to NK pressure is on-ligand, which is precisely the NKG2A/HLA-E and Nectin–TIGIT–DNAM-1 territory. **Caveat:** mRNA-electroporated CAR-NK is transient by design; TGFβ1-imprinting and triple combination are research-grade manufacturing. **F5 (concept-only) as a product; high value as a mechanism.** Fusion-agnostic target (IL1RAP is a surface receptor, not a junction). |
| **L18** | **IL1RAP antibody-drug conjugates potently target primary and metastatic disease in multiple oncofusion-driven cancers.** | **Preclinical-Animal** | **P1** (explicitly cross-oncofusion) | ***Cancer Discov* 2026;16(9)** — PMID **41973074**, DOI 10.1158/2159-8290.CD-25-1036 | Same target as L17, different modality (ADC), and the framing — **"multiple oncofusion-driven cancers"** — is unusually well-matched to a driver-unresolved fusion-family case: it is a **surface-antigen** strategy that does not require knowing *which* fusion. **This is the rare immune-adjacent idea that is genuinely driver-robust rather than driver-contingent.** `[VERIFY]` — identifier confirmed, abstract not read; do not quote efficacy numbers. |
| **L19** | **Dynamic oncogene activity metabolically reprograms the tryptophan–kynurenine–AHR axis, driving immune evasion in Ewing sarcoma.** | **Preclinical-Cell/Animal** | **P1** | ***Signal Transduct Target Ther* 2026;11** — PMID **43161291**, DOI 10.1038/s41392-026-03014-7 | A **third immune-evasion arm** in the round-cell family, alongside the two the catalog carries (p300/CBP-mediated MHC-I suppression; DUX4–STAT1/ISG antagonism). Trp–Kyn–AHR is metabolic and IDO/TDO-adjacent, i.e. a different lever entirely — and "dynamic oncogene activity" implies it tracks fusion-expression state rather than fusion identity. **Candidate V4 addition.** `[VERIFY]` — identifier confirmed, abstract not read. |
| **L20** | **ICAM-1 is a biomarker of efficacy for oncolytic coxsackievirus A21 (CVA21) in patient-derived Ewing sarcoma models.** Patient-derived Ewing cultures (PDES) taken at diagnosis and relapse — **unlike established Ewing cell lines** — **express ICAM-1, the CVA21 entry receptor**, and are sensitive to CVA21 oncolysis. **ICAM-1 inducers, including TNF and the clinically deliverable agent all-trans retinoic acid (ATRA), increased ICAM-1 and enhanced oncolysis.** CVA21 replication is inhibited by **type-I interferon**, and ICAM-1 pre-induction **overcame** that inhibition. CVA21-infected PDES co-cultured with PBMCs produced significant immune-mediated killing. | **Preclinical-Cell** (patient-derived cultures) | **P1 — Ewing family, up-weighted** | ***Mol Ther Oncol* 2026;34(4):201367** — PMID **43022387**, PMCID PMC13755567, DOI 10.1016/j.omton.2026.201367 (Baugh, Errington-Mais et al., Leeds). Abstract read 2026-12-18. | **This is the gating experiment ADR-0019 asked for, run by someone else.** The oncolytic-virotherapy layer's conclusion was that "Ewing/round-cell data show **low** susceptibility" and that the next step is **a tropism screen**. This paper does the tropism screen and **partially reverses the premise**: the low susceptibility reported previously is an artefact of **established cell lines lacking ICAM-1**; patient-derived cultures express it and are sensitive. It further supplies a **receptor-induction strategy with a clinically available agent (ATRA)** and an explanation of the type-I-IFN brake. **This is the clearest refutation-shaped result in this refresh** — see §3b. Two honest limits: it is **CVA21**, not an HSV platform (so it does **not** transfer to T-VEC or RP1, which enter via nectin-1/HVEM), and it is Ewing, not CIC. |
| **L21** | **Durable clinical and immunologic response to an off-the-shelf EWSR1-FLI1 peptide vaccine in metastatic Ewing sarcoma.** Multi-peptide vaccine spanning the **type-1 EWSR1-FLI1 breakpoint**, with GM-CSF and topical imiquimod, in one patient with high-burden metastatic Ewing after multimodal therapy. **De novo polyfunctional CD4⁺ T-cell responses against all four fusion-derived peptides**, first detectable at month 7 and persisting beyond two years; grade-1 local reactions only; **durable disease stability >26 months**. | **Clinical-Trial** tier is too strong — this is a **single-patient first-in-human report**; score it **Clinical (single case)** as the June refresh did for the nivo+rela CDS case | **P1 by lineage, but P-rung is the wrong axis here: it is strictly junction-dependent** | ***npj Precis Oncol* 2026;10(1):305** — PMID **42570981**, PMCID PMC13452805, DOI 10.1038/s41698-026-01642-4. Abstract read 2026-12-18. | **Atypical-case flag, mandatory:** this is **fusion-contingent in the strongest sense** — the immunogen *is* the breakpoint. It requires both a real fusion **and** a sequenced junction. Per golden rule #9 and `CASE-BASELINE.md` §5b, junction-specific vaccines are **HELD** for this patient, and this paper does not change that; it raises the *prize* for driver resolution without changing the *probability*. Its transferable, driver-agnostic content is narrower but real: **a fusion-breakpoint peptide vaccine can raise durable polyfunctional CD4⁺ responses in a round-cell sarcoma at all**, which was previously unevidenced in humans. ~5% of clinically/histologically CIC-like cases have no confirmed fusion — this patient is in that group, so **this approach may not apply at all.** |
| **L22** | **SV-based personalised ctDNA detects molecular residual disease in localised soft-tissue sarcoma.** Bespoke assays targeting **4–16 structural-variant breakpoints per patient**; 228 plasma samples from 32 high-risk localised STS patients; **baseline sensitivity 97% (31/32)**. ctDNA detectable in the 8-week postoperative window in **4/22 (18%)**, and **all 4 (100%) developed metastatic disease within 1 year (median 153 days)**; 3/18 (17%) ctDNA-negative in that window still recurred (median 521 days), always **preceded by detectable ctDNA**. ctDNA concentration tracked treatment and radiologic response. | **Clinical-Trial** (prospective proof-of-principle cohort) | **P2 sarcoma; fusion-agnostic method — full weight** | ***Clin Cancer Res* 2026;32(15):3126–3134** — PMID **42240449**, DOI 10.1158/1078-0432.CCR-26-0323 (Park, Abdul Razak et al., Princess Margaret). Abstract read 2026-12-18. | **Fills a named gap in `diagnostic-information-gain-layer.md` (ADR-0015).** That layer sequences **archived P1 → fresh P2 → liquid P3 monitoring → imaging on its own cadence**, and explicitly flags **imaging VoI as an unmodeled gap**. This paper gives the P3 lane real performance numbers in sarcoma — and crucially, a **structural-variant-based** assay does **not require knowing the driver**, only that the tumour has SVs, which this one does by definition. It also speaks to ADR-0021's **"the post-chemo MRD window is the best immunological moment and it closes"**: here is an assay class that could actually *observe* that window instead of inferring it. **Honest limits:** localised STS, not metastatic round-cell; n=32; 100%-of-4 is four patients; and this is a prognostic/monitoring result, **not** evidence that acting on it helps. |
| **L23** | **Natural killer cells in paediatric soft-tissue sarcomas — systematic review.** | **Mechanistic** (evidence synthesis) | **P2** | ***Pediatr Blood Cancer* 2026;73(9)** — PMID **42500831**, DOI 10.1002/1545-5017.70578 | Consolidated reference for the NK arm of V4. No new primary data. `[VERIFY]`. |
| **L24** | **Adoptive cell therapy for bone and soft-tissue sarcomas: from the first TCR-T approval to target landscapes, barriers and engineering solutions.** | **Mechanistic** (review) | **P2** | ***Crit Rev Oncol Hematol* 2026;** — PMID **43186741**, DOI 10.1016/j.critrevonc.2026.105775 | Relevant to modality **M3 (cellular)** in ADR-0018, which that layer lists as a thin spot. A post-first-TCR-T-approval review is the right reference to replace the thin coverage. `[VERIFY]`. |
| **L25** | **Targeting the transcriptional coactivator p300/CBP in cancer: mechanistic insights and translational implications for osteosarcoma.** Reviews catalytic HAT inhibitors, bromodomain inhibitors, dual BET–p300 inhibitors and **targeted protein degraders**; notes that **catalytic p300/CBP inhibition directly suppresses H3K27ac and thereby provides a measurable tumour pharmacodynamic biomarker**, and that **early-phase clinical studies indicate p300-directed agents can achieve pharmacodynamic modulation in patients**. | **Mechanistic** (review) | **P2 sarcoma** (osteosarcoma-framed); fusion-agnostic mechanism | ***Pharmacol Res* 2026;230:108275** — PMID **42229678**, DOI 10.1016/j.phrs.2026.108275. Abstract read 2026-12-18. | **Independent, sarcoma-framed support for protocol-v4's central p300/CBP node** — and it adds something operationally useful the catalog lacks: **H3K27ac as a pharmacodynamic readout**, i.e. a way to tell whether the node was actually engaged. It also distinguishes **catalytic HAT inhibition** from **bromodomain inhibition** — a distinction that matters, because inobrodib and TT125-802 are both **bromodomain** inhibitors, whereas the CIC-DUX4-direct preclinical tools (A-485, iP300w) are **catalytic**. The catalog currently treats "p300/CBP inhibitor" as one thing; **it is two pharmacologies, and the CIC-direct evidence is on the catalytic side while the clinical-stage assets are on the bromodomain side.** That is a real and under-appreciated gap in the v4 node. |

---

# Part 3 — Verdict

## 3a. Promotable now vs. forward-lane `[VERIFY]`

**Promotable** (identifier confirmed live, abstract read verbatim this session, claim stated at the level
the abstract supports — these clear ADR-0020's gate for a protocol version):

| Item | Why promotable |
|---|---|
| **All of Part 1** (statuses 1–11 + §1a trials) | Read directly from ClinicalTrials.gov API v2 and FDA/EMA primary pages today; source + access date recorded per item. These are *status* facts, which is exactly what the registries are authoritative for. |
| **L1** Minnelide / CIC::DUX4 GEMM (PMID 42302177) | Abstract read verbatim; mechanism (XPB → RPB1 phospho-change → degradation → apoptosis), models (dFLEx GEMM + human xenograft) and the drug-screen provenance are all stated in the abstract. |
| **L2** CDK2+CDK9 / MYC in CIC-rearranged sarcoma (PMID 42972022) | Structured abstract read verbatim; models, agent (tagtociclib) and both fusion types stated. |
| **L5** WHO STB6 6th edition (PMID 42839882) | Abstract read verbatim; the promotable claim is narrow — *the 6th edition exists, 19 new entities, 4 undifferentiated spindle/round-cell sarcomas*. The CIC-specific consequences are **not** promotable (see 3c). |
| **L10** SLFN11 in paediatric solid tumours incl. osteosarcoma (PMID 42686854) | Structured abstract read verbatim, both the supporting and the complicating findings. |
| **L11** Alkylator → SLFN11 → PARP-1 dependency (PMID 42260628) | Structured abstract read verbatim. **Promotable as a mechanism in ccRCC**; the extension to ifosfamide/this tumour is **forward-lane only** (FH-12.2). |
| **L12** HDAC3–SLFN11 axis (PMID 42607195) | Abstract read verbatim, including the olaparib/rucaparib non-sensitisation caveat. |
| **L13** GPX4/FSP1 ferroptosis in Ewing (PMID 42865994) | Abstract read verbatim. Promotable as *bulk Ewing-line* GPX4/FSP1 dependence — **not** as persister-specific. |
| **L17** IL1RAP CAR-imNK + IL-15 agonist + anti-GD2 (PMID 42398968) | Structured abstract read verbatim, including the inhibitory-ligand-upregulation finding. |
| **L20** ICAM-1 / CVA21 in patient-derived Ewing cultures (PMID 43022387) | Abstract read verbatim, including the ATRA/TNF induction and type-I-IFN brake. |
| **L21** EWSR1-FLI1 peptide vaccine single case (PMID 42570981) | Abstract read verbatim. Promotable **as a single-case report, tagged fusion-contingent and HELD.** |
| **L22** SV-based ctDNA MRD in localised STS (PMID 42240449) | Structured abstract read verbatim with all numerators/denominators. |
| **L25** p300/CBP review incl. the catalytic-vs-bromodomain distinction (PMID 42229678) | Abstract read verbatim. Promotable as a **review-tier** (Mechanistic) framing, not as primary data. |

**Stays `[VERIFY]` / forward-lane** (identifier and title confirmed via esummary, abstract **not** read —
per ADR-0020 these may not enter a `protocol-vN.md`): **L3, L4, L7, L8, L9, L14, L15, L16, L18, L19,
L23, L24.** Of these, **L18 (IL1RAP ADC, PMID 41973074)**, **L19 (Trp–Kyn–AHR, PMID 43161291)** and
**L7 (Nano-RAPID, PMID 42752933)** are the three worth a dedicated verification pass next, because each
would change a catalog node if it holds.

## 3b. Things that refute, correct or invert a current catalog claim

The lane is symmetric; these are the most valuable results here.

1. **"RP1 has a twice-rejected FDA path" — FALSE as of 2026-08-06.** It is an approved product
   (Tudriqev, accelerated approval). The catalog's feasibility reasoning for the whole OV layer was
   partly built on that rejection. **Correct in place.** The *delivery* constraint (intratumoral route
   vs. lung-nodular disease) survives and is now the binding one.
2. **"Ewing/round-cell tumours show low oncolytic-virus susceptibility" — challenged at the
   methodological root (L20).** The low susceptibility appears to be an artefact of **established cell
   lines lacking ICAM-1**; patient-derived Ewing cultures express the CVA21 entry receptor and are
   oncolysis-sensitive, with ATRA/TNF able to induce it further. ADR-0019's own gating experiment has
   now been run and points the other way **for CVA21** (not for HSV platforms). This is the single most
   catalog-changing refutation in this refresh.
3. **"Tazemetostat is F4-US, R4-regulatory" — materially understated.** All trials and all EAPs are
   discontinued, the EU never authorised it, and the attribution is **dual R4 + R2** (a confirmatory
   trial's safety signal drove the regulatory action). **F5-global.** The MHC-I-priming *rationale*
   survives; the *vehicle* does not, which strengthens the case for the p300/CBP bridge the June refresh
   proposed — for exactly the reason that refresh gave, only more so.
4. **The p300/CBP node has a pharmacology split the catalog does not make (L25).** CIC-DUX4-direct
   evidence (A-485, iP300w) is **catalytic HAT** inhibition; every clinical-stage asset (inobrodib,
   TT125-802) is a **bromodomain** inhibitor. These are not interchangeable, and protocol-v4's
   consolidated node currently reads as if they were. **This is a correction to the catalog's own
   central v4 change.**
5. **SLFN11's prognostic direction does not transfer across tumour types (L10).** Functional
   sensitisation holds; "SLFN11-positive = better outcome" does not. Any catalog language that slides
   from the functional to the prognostic claim should be tightened.
6. **A negative sarcoma EZH2i readout the catalog does not carry.** `NCT04917042`, tazemetostat in
   malignant peripheral nerve sheath tumour: **ORR 0%** (denominator 9 analysed), median PFS **1.9
   months**; results first posted **2026-02-04** (i.e. available before the June refresh, which missed
   it). MPNST is **P2 sarcoma**, not round-cell, and EZH2i in this catalog is positioned as an **MHC-I
   primer, not a cytotoxic** — so a flat monotherapy ORR is **consistent with**, not contradictory to,
   the catalog's Sim-2-derived repositioning. Recording it anyway, because the catalog should own its
   disconfirming data.
7. **`NCT05023655`** (tazemetostat in ARID1A-mutant solid tumours) **posted results on 2026-12-10** —
   eight days ago. **I could not interpret them:** both "Overall Response Rate" and "Disease Control
   Rate" are reported with `unitOfMeasure = "Participants"` and a value of **9** against a denominator
   of **9** analysed (20 started, 9 completed). That is almost certainly a data-entry artefact
   reporting the number analysed rather than a rate. **I am not asserting an ORR for this trial.**
   Relevant because **recurrent ARID1A mutations in CIC::DUX4** are a verified catalog finding (June
   refresh §A), so an ARID1A-selected EZH2i trial is the closest thing to a biomarker-matched readout
   that exists — and it is now both terminated and uninterpretable from the registry.

## 3c. Protocol-v5 — **RECOMMENDED, user-gated, not promoted**

Promotion is user-gated under ADR-0020. **Scope note, given the partial pass:** this recommendation is
deliberately held to **what tonight's pass actually verified**. Because Part 2 stopped mid-sweep (§0),
I recommend a **v5 scoped to Part 1 plus the twelve `VERIFIED` literature items only** — and explicitly
**not** a v5 that claims to reflect the 2026-06→12 literature as a whole, which this pass did not
establish.

My recommendation: **yes, a `protocol-v5` is warranted — on the strength of Part 1 alone, before any
literature is counted.** Seven of ten perishable statuses changed, and two feasibility bands moved by two
steps in opposite directions, which is more status drift than any single prior refresh produced. Part 1
is complete and primary-source-verified, so this part of the recommendation does **not** depend on
finishing Part 2. The literature-driven edits (items 2–8 below) are the ones a resumed pass could still
add to or overturn; **edits 1 and 2 are the two I would not defer**, because one is pure status drift and
the other corrects v4's own headline change.

**If approved, the v5 change would be exactly this** (nothing else; v4 remains a retained baseline):

1. **Re-band the feasibility column** for: tazemetostat **F4-US → F5-global (R4+R2)**; RP1 **F4 →
   F2-US**, with the intratumoral-delivery constraint promoted from a footnote to the binding
   limitation; NTX1088 **F3 → F4**; N-803 **F1-US confirmed, route-mismatched**, plus a new **F2**
   round-cell-family trial route; valemetostat **F3-global / F1-Japan-PTCL-only**; p300/CBP **F3
   maintained with a narrowed solid-tumour route**.
2. **Split the p300/CBP node into its two pharmacologies** — catalytic HAT inhibition (where the
   CIC-direct evidence is) vs. bromodomain inhibition (where the clinical assets are) — and add
   **H3K27ac as the pharmacodynamic readout** (L25). This is a correction to v4's headline change, so it
   is the one edit I would not defer.
3. **Add a "transcriptional-machinery" cluster to V1/V3** holding **L1 (Minnelide/Pol-II-RPB1)** and
   **L2 (CDK2+CDK9/MYC)**, both tagged **driver-contingent**, cross-referenced to the already-enrolled
   `NCT06414434` (BTX-A51) as the convergent clinical datapoint. Carry ADR-0021's caveat: these hit the
   **cycling bulk**, the compartment chemotherapy has already cleared twice.
4. **Upgrade the Era-B reservoir claim's evidence base** from pan-cancer to **P1 lineage-proximate**
   with **L13 (GPX4/FSP1 in Ewing)**, adding **FSP1 as a response-magnitude modifier** — while keeping
   the honest distinction that L13 is bulk-line, not persister-specific.
5. **Rewrite the OV layer's susceptibility premise** per **L20**, platform-scoped to CVA21, with the
   ICAM-1 induction route (ATRA/TNF) and the type-I-IFN brake as the mechanism, and **retire** the
   "RP1 twice-rejected" line.
6. **Add three V4 entries:** **L17** (IL1RAP CAR-imNK + IL-15 agonist, P1, F5-as-product), **L19**
   (Trp–Kyn–AHR as a third immune-evasion arm, `[VERIFY]` so forward-lane only), **L21** (fusion-peptide
   vaccine single case, **HELD, fusion-contingent**).
7. **Add L22 to `diagnostic-information-gain-layer.md`** as real P3-lane performance data, with the
   explicit note that an **SV-based assay is driver-agnostic** and therefore available to this case
   *now*, without resolving the driver.
8. **Flag L5 (WHO STB6) as an open reading task**, not as a conclusion.
9. **Update `findings-ranking.md`** per its own maintenance rule, for every row touched above plus the
   perishable bands. *(The orchestrator owns this file; I did not edit it, per instruction.)*

**What would NOT change in v5:** the four fixed vectors; the driver posterior (nothing here is evidence
about *which* driver this is); the §4 cell-state read; the MCL1 hold; the junction-specific hold. No
finding in this refresh resolves the driver, and none should be read as doing so.

## 3d. Forward Hypotheses

Both are **Theoretical**, carry named falsifiers, and sit in the forward lane, which the scoring axes
never prune (golden rule #5).

**[Forward Hypothesis FH-12.1] — ICAM-1-induced oncolytic susceptibility is a general property of
patient-derived round-cell sarcoma, and the catalog's "OV-resistant" prior is a cell-line artefact
across the whole family, not just Ewing.**
*Mechanistic basis:* L20 shows the previously-reported low CVA21 susceptibility of Ewing sarcoma tracks
**absence of ICAM-1 on established lines**, with patient-derived cultures expressing it and being
sensitive — and ICAM-1 is inducible by TNF and ATRA, with induction also overriding the type-I-IFN
replication brake. ICAM-1 is an NF-κB-responsive adhesion molecule, not a fusion target, so there is no
mechanistic reason the artefact would be Ewing-specific; and the catalog separately carries **DUX4's
STAT1/ISG antagonism** (eLife PMID 37092726), which *predicts a blunted type-I-IFN response* — i.e. if
the driver is CIC-class, the IFN brake L20 identifies should be **weaker**, not stronger, making a
CIC-class tumour a *better* OV host than a Ewing one.
*Test:* ICAM-1 immunohistochemistry (or surface flow) on **archived P1 FFPE** from CIC-labelled and
driver-unresolved round-cell cases, benchmarked against the matched established lines — a cheap,
archived-tissue, no-new-biopsy experiment; then CVA21 oncolysis ± ATRA pre-treatment on any
patient-derived culture available.
*Falsifier:* patient-derived CIC/driver-unresolved round-cell cultures are ICAM-1-negative, or are
ICAM-1-positive but oncolysis-resistant. *Why not yet tested:* no CIC-DUX4 OV data of any kind exist
(ADR-0019), and L20's patient-derived-culture resource is Ewing-only.

**[Forward Hypothesis FH-12.2] — In an alkylator-hypersensitive, predicted-SLFN11-competent round-cell
sarcoma, the alkylator exposure itself creates a transient, acquired PARP-1 dependency that is a
therapeutic window on the persister reservoir rather than on the bulk.**
*Mechanistic basis:* L11 establishes, in BRCA1/2-wild-type ccRCC with cell, xenograft and PDX evidence,
that alkylating damage hyperactivates PARP-1 into an acquired dependency, **gated by SLFN11 via
proteasomal degradation of BRCA1** — SLFN11 loss restores BRCA1, restores homologous recombination and
rescues the cells. This patient's two deep responses came from alkylators; `CASE-BASELINE.md` §4 reads
the tumour as **sensing-competent, repair-limited, predicted SLFN11-positive**; and L10 shows SLFN11
re-activation sensitises a **sarcoma** line to the PARPi talazoparib. The hypothesis is that the window
is **post-alkylator and transient**, which would make it the same temporal window ADR-0021 identifies as
the best immunological moment — and therefore a window that must be *shared*, not spent twice.
*Test:* in Ewing/round-cell-family PDX or patient-derived models, pulse with **ifosfamide's active
metabolite (4-hydroxy-ifosfamide / isophosphoramide mustard)** rather than TMZ, then measure PARP-1
hyperactivation (PAR levels), BRCA1 protein, and PARPi (**niraparib or talazoparib**, per L12's
SLFN11-dependence selectivity — explicitly **not** olaparib or rucaparib) sensitivity as a function of
SLFN11 status, in **bulk vs. slow-cycling/persister-sorted** fractions.
*Falsifier:* (a) ifosfamide-type interstrand-crosslink damage does not hyperactivate PARP-1 the way TMZ
monoadducts do — a real possibility, since the adduct chemistries differ substantially and this is the
hypothesis's weakest joint; (b) SLFN11 is absent, which collapses the gate; (c) the dependency is
confined to the cycling bulk, which would make it redundant with chemotherapy. *Why not yet tested:*
L11 is three months old, is in kidney cancer, and used TMZ/streptozocin — nobody has asked the question
with an oxazaphosphorine in a sarcoma.

## 3e. What I could not establish

1. **Whether WHO STB6 changes anything about CIC-rearranged sarcoma or adds a round-cell entity that
   fits this case.** The abstract gives counts (19 new entities; 4 undifferentiated spindle/round-cell
   sarcomas) but no entity list. I did not have the chapter. **This is the biggest single unresolved
   question in this refresh and it bears directly on D4 (0.386).**
2. **Whether REGOBONE's CIC cohort has any result at all.** Trial COMPLETED 2025-09-03, no posted
   results, no publication found. I cannot say whether the cohort read out internally. The ADR-0013
   "not negative" annotation holds by default, not by evidence.
3. **The ORR in `NCT05023655`** (tazemetostat/ARID1A). The posted outcome units are internally
   inconsistent; I declined to infer a rate. See 3b.7.
4. **Whether any p300/CBP trial result is favourable.** `NCT03568656`'s posted outcomes are
   safety/laboratory/ECG shift tables across 36 dose-schedule groups; I read enough to see
   dose-dependent thrombocytopenia and QTcF prolongation, **but I did not read the efficacy outcomes and
   am not characterising them.** `NCT06403436` (TT125-802) completed with **no results posted at all**.
5. **Tazverik's Drugs@FDA application-level marketing status.** The accessdata.fda.gov DAF endpoint
   timed out twice. The withdrawal itself is confirmed from the sponsor release, trade coverage and the
   registry's own termination text, but I did not see the DAF record. Tagged accordingly.
6. **Whether a formal EU marketing-authorisation application for tazemetostat was ever filed or
   refused.** I established that the **orphan designation** (EU/3/18/2004) was removed from the Union
   Register in April 2026 at sponsor request, and found no EPAR. An orphan designation is not a
   marketing authorisation; absence of an EPAR is suggestive but not proof of no filing. The EMA
   medicines-search endpoint returned HTTP 403 and the EPAR URL 404.
7. **Full texts.** Every L-item is abstract-level. The twelve `[VERIFY]` items are title/identifier-level
   only. No full-text PDF was read this session.
8. **Anything about the driver.** Nothing in this refresh is evidence about *which* driver this tumour
   has. The posterior is untouched.
9. **Valemetostat's Japanese approval dates were not read from PMDA.** The Sept-2022 (r/r ATL) and 2024
   (r/r PTCL) dates come from a **secondary review**, not the PMDA portal, which I did not query. The
   *negative* half — no FDA approval — **is** primary (FDA OOPD record, "Not FDA Approved for Orphan
   Indication"). Treat the Japanese dates as `[VERIFY]`.
10. **Everything in the §0 "NOT YET CHECKED" list**, most consequentially: **BCOR-altered sarcoma
    therapeutics** (a named D4 candidate, and D4 is the leading hypothesis), the **methylation-classifier
    literature**, the **GEO/dataset sweep**, **EU CTIS / WHO ICTRP** trial availability, the
    **pharmacovigilance portals**, and the **retraction/correction watch** on claims the catalog already
    cites. The last of these is the one that previously caught a real error (the 2026-06 WEE1
    retraction), and it was not run tonight.

## 3f. Resume here

**Pick up at this exact item, in this order:**

1. **`WHO STB6` (L5, PMID 42839882) — read the chapter, not the abstract.** Single question: *does the
   6th edition change CIC-rearranged sarcoma's placement or criteria, and do any of the 19 new entities
   or the 4 "undifferentiated spindle and round cell sarcomas" fit a fusion-negative, chemo-responsive,
   Ewing-like round-cell tumour?* This is the highest-VoI unfinished item in the file because it bears
   directly on **D4 = 0.386**, the leading driver hypothesis. Start here.
2. **Run the BCOR-altered sarcoma therapeutic search properly** — tonight's 28 hits were triaged by title
   only and none was carried forward. D4's named candidates are BCOR-altered, EWSR1::non-ETS and
   undifferentiated round-cell; only the second has any coverage in this file.
3. **Promote the three `IN PROGRESS` items most likely to change a catalog node**, by reading their
   abstracts: **L18** IL1RAP ADC (PMID 41973074) · **L19** Trp–Kyn–AHR Ewing immune evasion
   (PMID 43161291) · **L7** Nano-RAPID nanopore sarcoma diagnostics (PMID 42752933).
4. **Close the four Part-1 loose ends:** tazemetostat's EU marketing-authorisation history (EMA search
   returned 403 — try the Union Register or CHMP minutes); the Drugs@FDA application record for Tazverik
   (DAF timed out twice); `NCT03568656`'s posted **efficacy** outcomes; and the FDA's own page for the
   **2026-10-14 Anktiva label expansion**, which is currently sourced only from sponsor and trade
   coverage.
5. **Run the retraction/correction watch** over the citations the catalog already carries. Not run
   tonight; it is the check that caught the WEE1 error in June.
6. **Then** the untouched lanes in §0: GEO/dataset sweep, methylation classifiers, MCL1/BRD-810
   cardiotoxicity update, condensate/LLPS frontier, host-biology, mRNA, M7 hyperthermia, EU CTIS /
   WHO ICTRP, pharmacovigilance portals.

**Do not re-do:** all of Part 1 items 2–4 and 6–11, the §1a trial discoveries, and the twelve `VERIFIED`
literature items — these were read from primary sources on 2026-12-18. Their **statuses are perishable
and dated**, so re-verify before external use, but they do not need re-discovery.

**Red-team pass (ADR-0017), recorded as required.**
*Load-bearing assumption:* that Era-B weighting is right to up-weight Ewing-family evidence over
CIC-direct evidence. *Flip test:* if long-read sequencing finds a CIC::DUX4 junction tomorrow, this
refresh's ranking **inverts** — L1 (Minnelide) and L2 (CDK2/CDK9) become the headline and L13/L20
(Ewing ferroptosis, Ewing OV tropism) demote to P1. I have therefore reported both groups at full
detail and **tagged each by driver-contingency rather than pre-collapsing the ranking.**
*Disconfirmation:* I searched for refutations as hard as for support, and found six (§3b) plus two
negative/uninterpretable trial readouts. *Alternative outside the four vectors:* **ctDNA MRD monitoring
(L22)** is the best idea here that fits no vector — correctly, it belongs to the
diagnostic-information-gain layer, not to V1–V4, and I have **not** forced it into one (golden rule #8).
*Steer audit:* I was told tazemetostat was withdrawn "for secondary malignancies." I **tested** rather
than confirmed it, and found the registry's termination text frames it as unfavourable benefit-risk **in
the lenalidomide/rituximab combination** while the sponsor release and trade coverage specify secondary
**haematologic** malignancies from SYMPHONY-1. These are consistent — same event, two framings — and I
have reported both rather than picking the one I was handed.

---

***PARTIAL artifact — stopped mid-pass 2026-12-18 on a wrap-up signal. Resume at §3f.** Per-item
verification state is in §0; `NOT YET CHECKED` means never queried, and nothing may be inferred from it.
Live evidence-refresh lane, ADR-0020. All PMIDs, DOIs, PMCIDs and NCT IDs above were returned by
ClinicalTrials.gov API v2 or NCBI E-utilities on **2026-12-18**; none is reconstructed from memory.
Regulatory and trial status is **perishable** and date-stamped — re-verify before any external use.
Abstract-only and title-only claims are marked and may not enter a `protocol-vN.md` without full-text
verification. Promotion to `protocol-v5` is **recommended, not performed** — it is user-gated.
Entity grounding: OpenMed NER RUN 2026-12-18 (`--team v1-lead`), all named entities recognised;
grounding confirms names, not claims. Research simulation and hypothesis generation only — not medical
advice, not a diagnosis, not a testing or treatment recommendation.*

---

# ADDENDUM — 2026-12-19: retraction/correction watch + the p300/CBP question resolved

> Two of this file's own open items, closed. Appended rather than edited in place. Research simulation
> only — not medical advice.

## A. Retraction / correction watch — **RUN** (it was unrun through nights 1–2)

All **32** load-bearing PMIDs across the Era-A and Era-B spines plus this refresh were re-resolved against
live NCBI `esummary` on **2026-12-19** and screened for retraction, erratum, correction and
expression-of-concern publication types.

**Result: 31 clean, 1 hit — and the hit matters.**

> ### ⚠ **PMID 42022387 does not exist as cited. Retract the claim.**
>
> This refresh cited `PMID 42022387` for the finding that **patient-derived Ewing cultures do express
> ICAM-1 and are CVA21-sensitive**, which was recorded as *"ADR-0019's premise that Ewing/round-cell
> tumours are OV-resistant is challenged at the root"* and would have weakened the oncolytic-virotherapy
> layer's central caveat.
>
> **That PMID resolves to:** *"Correction: Veterinary clients value animal welfare and environmental
> sustainability in pet food"*, **Front Vet Sci** 2026 (Clark M). An unrelated paper in an unrelated field.
>
> **Disposition: the claim is RETRACTED in place (ADR-0020).** This file flagged it as `[VERIFY]` with
> "the PMID itself still needs confirming" — that check has now been done and it failed. **ADR-0019's
> low-OV-susceptibility caveat stands unchallenged.** The underlying biological question (is the Ewing
> OV-resistance signal a cell-line artefact?) is not answered either way; it has simply lost its only
> support and returns to being an open question.
>
> **This is exactly what the retraction watch is for, and it had gone unrun for two nights.**

**Clean on re-resolution, with titles confirmed matching their claims:** 40542203 · 28196596 · 29088702 ·
20371346 (Sharma, *Cell* 2010) · 16203864 (Gattinoni) · 16230420 (Wang/Shu/Plautz) · 24950227 (Panagopoulos
— the "grep" caller-failure paper) · 28493604 (Yoshida — CIC break-apart FISH misses a subset) · 39985394 ·
39921488 · 35178869 · 28346326 · 36537582 · 38713225 · 40526143 · 42478587 · 41554678 (CanSaRCC) · 36791667
(GRACefUl — Palmerini, and note it covers **CIC-rearranged, BCOR::CCNB3 and other ultra-rare** round-cell
sarcomas, which makes it more directly useful under Era B than recorded) · 16079848 · 15304389 · 21825173 ·
19136945 · 26320254 · 16116470 · 10426993 · 12150888 · 26878797 · 42229678 · 30254634 · 32477964 · 42470855.

**No retractions, errata or expressions of concern** were found on any of these.

### Method note worth reusing

Screening on `esummary` **publication type** catches formal retractions and errata. It does **not** catch a
PMID that simply points at the wrong paper — that needs a **title-vs-claim** check, which is how 42022387
was caught. **Run both.** Separately, nine PMIDs recalled from memory during the L-W1 work resolved to
unrelated papers and were discarded before citation (see `sims/12-lw1-watchdog-accumulation/MANIFEST.md`) —
the same failure mode, caught the same way.

## B. The p300/CBP catalytic-vs-bromodomain conflation — **RESOLVED, and the finding was overstated**

Next-step item 5 asked whether `protocol-v4`'s headline consolidated p300/CBP node rests on a pharmacology
conflation: CIC-direct evidence for **catalytic HAT** inhibition while *"every clinical-stage asset is a
bromodomain inhibitor."* The cited source, **PMID 42229678**, was `[VERIFY]`. It has now been read.

**PMID 42229678 is real and correctly cited** — Masuda T et al., *Pharmacol Res* 2026,
DOI 10.1016/j.phrs.2026.108275, "Targeting the transcriptional coactivator p300/CBP in cancer: Mechanistic
insights and translational implications for **osteosarcoma**." Verified 2026-12-19.

**But it does not support the claim attributed to it.** The review states that p300/CBP can be targeted
through **"catalytic histone acetyltransferase (HAT) inhibitors, bromodomain (BRD) inhibitors, dual
BET-p300 inhibitors, and emerging targeted protein degradation approaches"** — four classes, not one — and
concludes that **"Early-phase clinical studies indicate that p300-directed agents can achieve
pharmacodynamic modulation in patients"**, positioning **"p300 catalytic inhibition as a mechanistically
defined and pharmacologically tractable strategy."**

| Night-1 finding | Status after reading the source |
|---|---|
| "The CIC-direct evidence is for catalytic HAT inhibition" | **Stands.** |
| "**Every** clinical-stage asset is a bromodomain inhibitor" | **NOT SUPPORTED by this source — soften or retract.** The review puts catalytic HAT inhibitors in early-phase clinical study with H3K27ac as a measurable pharmacodynamic biomarker. |
| "v4's central node does not have the clinical translation path it claims" | **Does not follow.** The translation path exists for the catalytic route the CIC-direct evidence actually supports. |

> **Net: `protocol-v4`'s p300/CBP node is in better shape than night 1 suggested, and the blocker on a
> future v5 is lifted.** What survives is narrower and still worth doing: **the node should name which
> pharmacology it means.** Catalytic HAT inhibition and bromodomain inhibition are distinct mechanisms with
> distinct pharmacodynamics, and the catalog currently consolidates them under one heading. That is an
> imprecision to fix, not a structural fault.
>
> **Directness caveat:** PMID 42229678 is a review oriented to **osteosarcoma**, not CIC-rearranged or
> round-cell sarcoma. Under `docs/10` it is **P2**, and under `CASE-BASELINE.md` §5a it carries no P0
> anchor. It establishes that the pharmacology exists; it says nothing about this entity.

*Addendum 2026-12-19. Identifiers verified live against NCBI E-utilities on that date.*

---

# Addendum C — Lane B Part 2: the twelve `IN PROGRESS` items, abstracts now read (2026-12-20)

**Night 4.** The twelve literature items that nights 1–3 left at *"PMID/DOI/title confirmed live via
esummary, **abstract NOT read**"* have had their abstracts fetched verbatim from **NCBI E-utilities
`efetch`** (one request, HTTP 200, 2026-12-20) and their citation details re-confirmed via `esummary`.
**All twelve PMIDs resolve, and every title matches the claim the register attributed to it** — so the
night-3 retraction-watch failure mode (a PMID pointing at an unrelated paper) does not recur here.

**State change: `IN PROGRESS` → `VERIFIED`** for L3, L4, L7, L8, L9, L14, L15, L16, L18, L19, L23, L24,
under this document's own definition of VERIFIED ("abstract read verbatim; PMID + DOI confirmed via
E-utilities"). **Part 2's literature pass is now complete: 24 of 24 items abstract-verified.**
Full-text detail — tables, per-subgroup n, confidence intervals — remains unread, so **`[VERIFY]` still
applies to anything that needs them**, and none of these may enter a protocol version on the strength of
an abstract alone.

## The two that change something

**L3 — PMID 42600063** · Cancer Res Commun 2026;6(9):2056–2066 · DOI 10.1158/2767-9764.CRC-26-0377 ·
**Preclinical-Animal**. *"Antitumor Activity of Novel Transcriptional Inhibitors Ecubectedin and PM54 in
Soft Tissue Sarcoma Patient-Derived Xenografts."*

> **This is in-vivo drug-response data in a CIC-rearranged sarcoma PDX, which barely exists anywhere.**
> Six PDX models (2 LMS, 2 DDLPS, 1 synovial, **1 CIC-rearranged**), 364 mice, dosing days 1/8/15,
> sacrifice day 16. **The CIC-rearranged model showed tumour shrinkage: 63% regression from baseline to
> ecubectedin and 24% to PM54** — against trabectedin, lurbinectedin, doxorubicin and vehicle arms. The
> paper's own framing is that *"translocation-related sarcomas demonstrate higher vulnerability to
> next-generation ecteinascidin treatment compared with more complex sarcoma subtypes."*
>
> **Read the limits before the number.** **n = 1 CIC PDX model**, one experiment, a **16-day** endpoint
> with no survival or durability readout, and the authors describe the overall activity as **"modest"**.
> A 63% regression in a single PDX is a signal, not an effect size. Under `CASE-BASELINE.md` §5a this is
> **CIC-direct evidence with no P0 anchor in this case**, so it is discounted to the D1+D2 posterior
> (~0.36) — but the mechanism (ecteinascidin transcriptional inhibition) is **fusion-agnostic**, and the
> *translocation-related vs complex* contrast the paper draws applies to the Ewing-like branch too.
> Ecubectedin and PM54 are PharmaMar assets in the trabectedin/lurbinectedin family; **their regulatory
> and trial status was NOT checked tonight and must be verified live before any feasibility band.**

**L19 — PMID 43161291** · Signal Transduct Target Ther 2026;11(1) · DOI 10.1038/s41392-026-03014-7 ·
**Preclinical-Animal** (knockdown + pharmacological inhibition, subcutaneous and orthotopic xenografts).
*"Dynamic oncogene activity metabolically reprograms the tryptophan-kynurenine-AHR axis driving immune
evasion and tumor progression in Ewing sarcoma."*

> **A fusion-agnostic, druggable V4 node that the catalog does not carry at all.** Low EWSR1::ETS
> activity in primary tumours associates with adverse outcome and **AHR pathway activation**; low-fusion
> states drive tryptophan catabolism and **kynurenine** accumulation, which **impairs NK-cell
> cytotoxicity** and enriches immunoregulatory infiltrates. **AHR silencing or pharmacological
> inhibition improves NK-mediated killing** of Ewing cells, suppresses proliferation/clonogenicity/
> spheroid growth, reduces tumour burden in subcutaneous xenografts, and **reduces metastatic competence
> in an orthotopic model**.
>
> **Why it matters here specifically.** V4's Rank-1 framing is NK-first missing-self, and Sims 12 and 15
> have been testing whether a missing-self rule can discriminate at all. **This is an orthogonal
> NK-restoring mechanism that needs no discrimination rule**: it removes an NK-suppressive metabolite
> rather than adding a kill signal. It is **state**-dependent (fusion *activity* level), not
> **junction**-dependent, so under golden rule 9 it is **fusion-agnostic and still applicable** to a
> case with no confirmed fusion — unlike the junction ASO/vaccine lines. It also connects to the
> existing MRD-window argument: kynurenine-driven NK suppression is exactly what would blunt the
> post-chemotherapy NK window the catalog says is the best immunological moment.
>
> **Limits:** Ewing (EWSR1::ETS) models throughout — **P1, not P0**; no CIC or round-cell-with-no-fusion
> data; AHR inhibitors' clinical status **not checked tonight**; and the human association is
> correlative (low fusion activity ↔ outcome), with causality carried by the mouse work.

## The other ten, in one line each

| Item | PMID · journal | Tier | What the abstract actually says, and the caveat |
|---|---|---|---|
| **L4** HMGA2 IHC in CIC-rearranged sarcoma | **41804677** · *Histopathology* 2026;89(1):110–121 | `Established` (diagnostic performance) | Sensitivity **78%** (strong) / **100%** (any); specificity **82%** / **70%**; **9 CRS vs 119 other small round/epithelioid tumours**. Positive in a subset of Ewing, EWSR1::NFATC2, SEF, ACTB::GLI1 tumours and melanoma. **"Double-negative CRS cases were strongly positive for HMGA2"** and it is more interpretable than WT1/MUC5AC. **Caveat the authors state themselves: n = 9, needs a larger series, "particularly in non-DUX4 CRS and ATXN1/ATXN1L-rearranged sarcomas"** — i.e. exactly this case's situation is the untested one. A cheap **P1 adjunct with mediocre specificity**, not a rule-in test. |
| **L7** Nano-RAPID nanopore integrated diagnosis | **42752933** · *Genes Chromosomes Cancer* 2026;65(9):e70174 | `Clinical-Trial`-adjacent (diagnostic cohort) | 22 retrospective + 9 prospective sarcoma cases; **correct tumour type by at least one modality in 19/22 and 9/9**; methylation classified 15/22 and 5/9; 46–98 h sequencing + ~12 h analysis, and **halving consumables with 24 h of data gave near-equivalent results**. **Relevant to Sim 8's EVSI ordering** (long-read WGS+RNA > DUX4 IHC > methylation array): this is one platform delivering **fusion detection, SNVs, copy number *and* methylation classification at once**, which the EVSI model treated as separate tests. Authors call it **"exploratory"**; fresh/frozen tissue required, which matters against the P1-archived-FFPE / P2-fresh provenance ladder. |
| **L8** Netherlands paediatric Ewing & **Ewing-like** epidemiology | **42967889** · *Cancer Med* 2026;15(11) | Epidemiological cohort | **n = 464**, 1990–2018, national registry, follow-up to Feb 2024. Incidence **3.7 → 5.2 per million** (AAPC **+2.1%/yr**); 5-yr OS **56% → 70%**, 10-yr **51% → 65%**; multivariable HR **0.4 (95% CI 0.3–0.6)** for 2010–2018 vs 1990–1999. **The "Ewing-like" grouping is this case's own category**, which is why it is P1 rather than P2. **Metastatic disease and older children remain the high-mortality groups** — the patient's own setting. Registry data cannot separate Ewing from Ewing-like within the 464. |
| **L9** Ancillary testing vs WHO criteria | **42791067** · *J Clin Pathol* 2026;79(11):759–765 | Observational diagnostic audit | 309 paediatric non-CNS solid tumours, 2019–2021, single national centre. Morphology alone sufficient in **58.9%**; **morphology + IHC + molecular needed in 24.6%**, and that group is explicitly **"soft tissue tumours and undifferentiated small round cell sarcomas"** — i.e. this case needs the full stack by design, not by bad luck. Supports the diagnostic-information-gain layer's sequencing argument; says nothing about which molecular test. |
| **L14** ROS-adaptive vs OXPHOS-dependent Ewing programs | **42925917** · *J Proteomics* 2027;333:105752 | **Preclinical-Cell** | **CD44-high** cells: spindled, migratory, IL6/CXCL8/CCL2/SERPINE1/SPARC/AXL-high, enriched for EMT, TNFα/NF-κB, inflammation, hypoxia, angiogenesis, ROS — **and for glutathione metabolism and ferroptosis pathways**. **CD99-high** cells: proliferative, clonogenic, enriched for E2F targets, G2/M, mTORC1, DNA repair, **OXPHOS** — and **more sensitive to doxorubicin and tigecycline**. **This is the persister/GPX4 lead's missing lineage-proximate state assignment**: the ferroptosis-vulnerable compartment is the CD44-high invasive one, not the chemo-sensitive bulk — which is exactly the persister-vs-bulk distinction ADR-0021 draws. **Note the tension with Sim 14**: Ewing *lines* are CD99-high and DNA-repair/OXPHOS-skewed, which is the doxorubicin-sensitive side, so a line panel systematically under-samples the CD44-high state. Two cell populations from cultured lines; no patient data. |
| **L15** Ovarian-cancer drug-tolerant persisters | **42923094** · *NAR Cancer* 2026;8(4):zcag030 | `Mechanistic` (**review**) | Epigenetic coordination of DTP phenotypes — quiescence, metabolic/hypoxic stress, EMT plasticity, immune evasion — via DNA methylation, histone PTMs, enhancer rewiring and TF networks, plus epigenetic therapies in trials aimed at depleting MRD. **P3 transfer at best** (HGSOC, not sarcoma) and **a review, so it is not a data source** — it is useful as a framework for the MRD-depletion argument and nothing more. |
| **L16** Shogaol in Ewing sarcoma | **42303003** · *Free Radic Biol Med* 2026;254:281–293 | **Preclinical-Animal** | Ginger-derived shogaol induces apoptosis **and ferroptosis** in Ewing cells (lipid ROS, MDA, Fe²⁺ up; BAX/BCL2/**GPX4**/SLC3A2 altered), inhibits growth in an **SK-N-MC subcutaneous xenograft**, and acts via **PLK1 → reduced NPM1 Thr199 phosphorylation → TRIM28-mediated NPM1 ubiquitination → MAPK suppression**, validated by CETSA, ITDRF, co-IP and ubiquitination assays. **Mechanistically well-supported and a dietary-plausibility trap: this is M8/phytotherapy and the standing concentration-mismatch rule applies in full** — no plasma-concentration argument is made in the abstract, dietary ginger intake is not the exposure tested, and nothing here licenses a supplement. **Must go through `sarcoma-chemo-interactions`** before it appears next to any dietary entry. |
| **L18** IL1RAP antibody-drug conjugates | **41973074** · *Cancer Discov* 2026;16(9):1859–1883 | **Preclinical-Animal** | **EWSR1-ETS oncofusions directly induce surface IL1RAP**; ADCs blocked growth and induced **durable regression** of Ewing xenografts and reduced metastatic dissemination; the same vulnerability holds for **NPM-ALK** ALCL and **ETV6-NTRK3** sarcomas; **no detectable normal-tissue toxicity, including in non-human primates** (limited healthy-tissue expression except placenta). **Flag under golden rule 9: this is FUSION-CONTINGENT in the strict sense** — target expression is *induced by the fusion*. In a case with no confirmed fusion, IL1RAP surface expression is an **unmeasured premise, not an assumption**; it is also directly measurable by IHC, which makes it a cheap conditional test rather than a dead end. |
| **L23** NK cells in paediatric soft-tissue sarcoma | **42500831** · *Pediatr Blood Cancer* 2026;73(9):e70578 | `Mechanistic` (**systematic review**, PROSPERO CRD420251072481) | Several pSTS subtypes are susceptible to NK-mediated lysis; cytokine activation and sensitising agents improve killing in vitro; CAR-NK shows potency **in RMS specifically**; adoptive NK trials ongoing. **The review's own conclusion is the caveat: the evidence base is "largely dominated by studies in RMS."** So V4's NK-first framing has a systematic review behind it but **not in round-cell sarcoma** — which is consistent with, and does not relieve, the L-W1 discrimination problem. |
| **L24** Adoptive cell therapy in bone and soft-tissue sarcoma | **43186741** · *Crit Rev Oncol Hematol* 2026;230:105775 | `Clinical-Trial` (**review** of trial evidence) | Compares TCR-T, CAR-T, TIL and CAR-NK across subtypes; reconciles the approval-cohort, final and integrated confirmatory **SPEARHEAD-1** response rates; separates early NY-ESO-1 studies from **IGNYTE-ESO**. States **afamitresgene autoleucel (afami-cel) received accelerated approval Aug 2024 for synovial sarcoma with full approval in June 2026** — **a perishable regulatory claim taken from a review, therefore `[VERIFY]`: it was NOT checked against the FDA this session** (and note the Sim 16 lesson — afami-cel is a CBER product, so Drugs@FDA is the wrong registry for it). Relevant to M3 in the modality layer, which the audit flagged as thin. |

## What this addendum does not do

- **It does not close the `NOT YET CHECKED` list.** The GEO/dataset sweep (incl. **GSE248040**), the
  methylation-classifier line, host-biology/microbiome/nutrition/exercise, mRNA/BNT162b2, M7
  hyperthermia, repurposing/ethnopharmacology, checkpoint/LAG-3 follow-up, MCL1/BRD-810, the condensate
  frontier, EU CTIS / WHO ICTRP and the pharmacovigilance portals were **not searched tonight**. Those
  remain gaps, and nothing may be inferred from their absence.
- **It does not promote anything to a protocol version.** Abstracts are not full texts; promotion stays
  user-gated (ADR-0020).
- **It checked no regulatory or trial status.** Ecubectedin, PM54, AHR inhibitors and afami-cel all carry
  status claims that are **perishable and unverified as of this addendum**.

*Access date 2026-12-20 · NCBI E-utilities `efetch` + `esummary`, HTTP 200 · research simulation only,
not medical advice.*

---

# Addendum D — night 5 (access date **2026-12-21**): the remaining Lane-B lanes

> **What this addendum closes and what it does not.** Night 4 left nine lanes `NOT YET CHECKED`. This
> addendum **closes five of them** (GEO/dataset sweep · methylation classifiers · pharmacovigilance ·
> MCL1/BRD-810 · EU CTIS + WHO ICTRP, the last as *blocked* rather than clear), and leaves **four still
> unchecked** (host-biology · mRNA · M7 regional hyperthermia · the condensate frontier). **This file is
> therefore STILL PARTIAL, and the §0 register's remaining entries stand.** Every status below was queried
> **live on 2026-12-21** and is **perishable** — do not carry it to another session unchecked.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a treatment recommendation.**

## D1. The three materially new items, all verified against primary abstracts this run

### ⭐ The EZH2-inhibitor class is NOT dead — there is an approved agent, and the catalog says otherwise

**`zeprumetostat` — an oral, selective, small-molecule EZH2 inhibitor (Jiangsu Hengrui Pharmaceutical),
which received CONDITIONAL APPROVAL IN CHINA in August 2025** for adults with relapsed/refractory
peripheral T-cell lymphoma after ≥ 1 line of systemic therapy.
**PMID 41410728** · *Drugs* 2026 Mar;86(3):391–396 · doi `10.1007/s40265-025-02271-0` · abstract read
verbatim via E-utilities 2026-12-21. A phase-2 study in relapsed/refractory cutaneous T-cell lymphoma,
**NCT07854639** (Peking University First Hospital), is `NOT_YET_RECRUITING` with a start date of
**2026-10-31** (registry last update 2026-10-02).

**Why this matters more than its indication suggests.** The night-3 refresh moved tazemetostat
**F4-US → F5-global** and the catalog has since read the EZH2 node as pharmacologically stranded. On
**tier and mechanism nothing changes** — but on the **feasibility axis** the class is not concept-only: a
regulator has approved an EZH2 inhibitor. **Tonight's Sim 17 result (EZH2 inhibition de-represses an MHC-I
presentation program in Ewing lines) therefore has a clinical-stage class behind it, not just a withdrawn
molecule.**

**Three limits, stated so nobody over-reads this.** (1) The approval is **China-only, conditional, and for
r/r PTCL** — **not** a sarcoma indication and **not** an access route for a patient outside China; it does
not become F1/F2 for this case. (2) `zeprumetostat` has **not** been checked against FDA or EMA here.
(3) The name was first encountered as the string "Zeprumetosta" in a registry title and the mechanism is
taken from the *Drugs* first-approval review, which is a secondary (though authoritative and
manufacturer-reviewed) source — **full-label verification is outstanding, so treat the mechanism as
verified-at-abstract and the regulatory detail as `[VERIFY]` against a Chinese NMPA primary source.**

### ⭐ The tazemetostat discontinuation reason is NARROW — and it is not target invalidation

Retrieved in full from `NCT05023655`'s `whyStopped` field (registry last update **2026-12-10**, eleven days
before this run), verbatim:

> *"Ipsen has discontinued all active tazemetostat clinical trials and expanded access programs due to the
> emergence of a clinically unfavorable benefit risk profile for tazemetostat **in combination with
> lenalidomide and rituximab**."*

**This is an ADR-0013 attribution correction.** The adverse benefit–risk finding is **specific to a
combination regimen in lymphoma**. It is **R4 (regulatory/sponsor) + R2 (trial failure) on that
combination** — it is **NOT R1 (target invalidated)** and carries **no negative biology for EZH2 inhibition
as a mechanism, nor for monotherapy**. The feasibility band **F5-global for tazemetostat the molecule is
unchanged and correct**; what changes is the inference the catalog may draw from it. Read together with
zeprumetostat above, the honest statement is: **the molecule's program collapsed on a combination safety
signal; the target did not.**

**A registry inconsistency worth recording rather than resolving:** two tazemetostat studies still read
non-terminated — **NCT04917042** (MPNST, `ACTIVE_NOT_RECRUITING`, last update 2026-06-04) and
**NCT03155620** (pediatric MATCH, `ACTIVE_NOT_RECRUITING`, last update 2026-11-24). Both predate or sit
close to the Ipsen decision and registry records update at different times. **"All active trials
discontinued" is the sponsor's statement; the registry has not fully caught up.** Do not quote either side
as settled.

### ⭐ A cfDNA methylome/fragmentome relapse-monitoring assay that INCLUDES CIC-rearranged cases

**PMID 41792463** · *EMBO Mol Med* 2026 Apr;18(4):1342–1357 · doi `10.1038/s44321-026-00396-7` ·
abstract read verbatim 2026-12-21. T7-MBD-seq whole-genome + methylome sequencing of cfDNA,
**87 serial samples from 23 Ewing sarcoma patients and 3 patients with CIC-rearranged sarcoma**. Their
`EwingSign` model identified disease in **11/16 at diagnosis** and **15/18 clinically confirmed relapse
events**, with **0/24 non-cancer controls** positive; adding global and regional fragmentome analysis
**detected all 18 relapses** (15/18 by two or more modalities, 1/24 controls positive by one modality).

**Tier: `Clinical-Trial`-adjacent observational biomarker study — but the authors' own caveat is explicit
("if validated in a larger cohort"), and n = 3 for CIC.** It belongs in
**`diagnostic-information-gain-layer.md`** as the first real content for its **P3 liquid-biopsy monitoring**
step, which that layer named third in its sequence and had nothing concrete to put there. **It is a
monitoring assay, not a driver-resolving one** — it does not bear on the D1/D4 question and must not be
read as doing so. **Not a testing recommendation.**

## D2. Methylation-classifier lane — **CLOSED**

**PMID 41686231** · *Virchows Arch* 2026 May;488(5):1067–1076 · doi `10.1007/s00428-026-04437-x` ·
**PMCID PMC13176176** · abstract read verbatim 2026-12-21. Fourteen CIC-rearranged sarcomas, single
institution: **12 CIC::DUX4 and 2 identified by break-apart FISH only**; the commonest breakpoint is
**CIC exon 20 – DUX4 exon 1 in 83%**; three novel visceral locations (**mesentery, pancreas,
pterygopalatine fossa**); and DNA methylation analysis on seven cases "proven to be a reliable method with
high sensitivity for clustering CIC-rearranged sarcomas."

Two consequences. **(a)** It supports `CASE-BASELINE.md` §5a's existing position that **methylation
profiling clusters this entity reliably**, which is relevant to the Sim 8 EVSI ordering (long-read WGS+RNA-seq
> DUX4 IHC > methylation array) — it does **not** reorder that ranking, because clustering sensitivity is
not the same as driver resolution in a fusion-negative case. **(b)** It is a further real datapoint for the
FISH-only fraction: **2 of 14 cases here were FISH-positive without a demonstrated fusion partner**, the
mirror image of this case's situation. Also found: **PMID 41706043** (*2026 May*) reports high-grade
endometrial stromal sarcoma is closely related to **BCOR-altered** sarcomas of soft tissue and kidney —
relevant to the D4 branch's boundaries, **title/abstract-listing level only, `[VERIFY]`**.

## D3. MCL1 / BRD-810 lane — **CLOSED, and the clinical class has largely collapsed**

ClinicalTrials.gov API v2, queried 2026-12-21:

| Agent | Registry state |
|---|---|
| **BRD-810** | **no registered study returned at all** |
| AMG 176 | `NCT02675452` TERMINATED ("sponsor decision, unrelated to safety") · `NCT03797261` TERMINATED (**"Safety"**) · `NCT05209152` TERMINATED ("sponsor decision") |
| AZD5991 | `NCT03218683` TERMINATED ("Sponsor Decision") |
| S64315 / MIK665 | `NCT02979366`, `NCT02992483`, `NCT03672695`, `NCT04629443` COMPLETED; `NCT04702425` TERMINATED ("Business reasons") |
| ABBV-467 | `NCT04178902` TERMINATED ("Strategic considerations") |
| S227928 | `NCT06563804` TERMINATED ("Sponsor decision"), last update **2026-03-30** |

**Attribution (ADR-0013): predominantly R5 (commercial) and R4, with one explicit R2-Safety (`NCT03797261`)
— and MCL1 cardiotoxicity is the known class concern.** **Feasibility for any MCL1-dependent line is
F4–F5 and getting worse, with no approved or actively-recruiting asset identified.**

**Consequence for the catalog: this reinforces holding the DUX4/MCL1 "re-arm" line, and adds a second,
independent reason.** It was already on hold as **driver-contingent** (golden rule 9) and Sim 10 dropped it
in 99.1% of sweeps. It is now **also pharmacologically stranded**. The two reasons are independent and
should both be cited — a future session that resolves the driver toward D1 would still face an empty
clinical cupboard.

## D4. Pharmacovigilance lane — **CLOSED as a reachability check, with a caveat on what it can mean**

openFDA FAERS (`api.fda.gov/drug/event.json`), 2026-12-21: **tazemetostat 197** reports · **vismodegib
902** · **entinostat 140** · **vusolimogene oderparepvec `NOT_FOUND` (HTTP 404)**.

**These are raw report counts and nothing more.** FAERS is a spontaneous-reporting system with no
denominator, strong reporting bias, and no causality assessment — **a count is not an incidence and the
comparison between these four numbers is not meaningful.** The vusolimogene 404 is consistent with a
product approved 2026-08-06 and reported under a brand name, not evidence of a clean safety record.
**No safety claim is made or implied here.** The lane is recorded as *reachable and queried*; extracting
anything interpretable would need per-reaction stratification against exposure estimates, which was not
done and should not be improvised.

## D5. EU CTIS and WHO ICTRP — **BLOCKED, recorded as blocked rather than clear**

| Registry | Endpoint tried | Result 2026-12-21 |
|---|---|---|
| **EU CTIS** | `https://euclinicaltrials.eu/ctis-public-api/search` | **HTTP 403** (also 403 in this session's opening egress probe) |
| **WHO ICTRP** | `https://trialsearch.who.int/api/trial/Search` | **HTTP 404** — the portal root returns 200, so the site is reachable; this API path is wrong or retired |

**Neither lane is cleared.** An EU-authorised or ICTRP-only study would not have been seen by any night of
this refresh. The ICTRP 404 is a **tooling** failure (wrong endpoint) and may well be fixable; the CTIS
403 looks like an access policy. **A future night should treat ICTRP as "endpoint not yet found" rather
than "unavailable".**

## D6. GEO / dataset sweep — **CLOSED, and it was the productive lane**

This is the lane that produced tonight's three simulations; full provenance is in each sim's `MANIFEST.md`.
Datasets located and **used**:

| Accession | Content | Used in |
|---|---|---|
| **GSE285015** | RDES + SKES1 Ewing lines × tazemetostat / entinostat / both, isoform counts. Posted **2026-12-18**; **no linked PubMed ID** — cited as a dataset accession, never as a paper | **Sim 17** |
| **GSE291134** | A673/A2.2 CUT&RUN H3K27me3 / H3K4me3 / H3K27ac, MACS2 peaks — **PMID 41484205** | **Sim 17** |
| **GSE34800** | **10 × BCOR-CCNB3 + 4 × EWS-FLI1 fusion-annotated primary tumour biopsies**, public since **2012** | **Sim 19** |
| **GSE60740** | **14 × CIC-DUX4 + 7 × EWSR1-NFATc2 primary tumours**, plus IB120 CIC-DUX4 shRNA knockdown | **Sim 19** |

Located and **NOT** usable, with the reason:

| Accession | Why not |
|---|---|
| **GSE176400** — Ewing Sarcoma Cell Line Atlas, **18 lines with histone marks** | **bigWig only**; no `pyBigWig`/`deeptools` in this venv. **This is the single highest-value blocked resource in the repo right now** — it is the only thing that would give `L-V34-HLAB` a cell line other than A673 |
| GSE61953 · GSE61944 · GSE176339 · GSE267223 · GSE213249 | bigWig only, same reason |
| **GSE248040** (named in `sims/00-INDEX.md` as the unmined CIC-DUX4 ChIP-seq resource) | **not reached this night** — remains unmined |
| GSE188552 / GSE188555 | BCOR-CCNB3 renal sarcoma **methylation IDATs**; would need a minfi-equivalent pipeline |
| GSE188554 | BCOR-CCNB3 renal sarcoma RNA-seq, featureCounts CSV, **n = 2** |

**The lane's own finding, recorded in `leads-register.md` as the night's lesson:** night 4 concluded that
BCOR::CCNB3-fusion expression data was not available in this repo's reach. **GSE34800 had been public for
fourteen years.** Night 4 searched genotype matrices (cBioPortal, DepMap) and did not search GEO. **A stall
logged on data availability must name which sources were searched.**

## D7. What is STILL unchecked after this addendum

**Four lanes, unchanged from night 4 and explicitly not filled with anything inferred:**

1. **Host-biology lane** (microbiome, inflammation/NLR-mGPS, metabolic/sarcopenia, exercise, circadian) —
   `host-biology-modifier-layer.md` has had **no refresh since 2026-06**.
2. **mRNA / BNT162b2 lane** — no refresh since the original team output.
3. **M7 regional hyperthermia** — the modality layer's one positive phase-3 STS RCT has **not** been
   re-verified, and ADR-0018 flags M7 as a thin spot.
4. **Condensate / LLPS frontier** (Sim 09's area) — no literature delta checked.

Plus two carried blockers: **`GSE248040`** (unmined) and **PRISM Repurposing** (`depmap.org` JS bot
verification, blocking `L-V4-FHV1`).

**`evidence-refresh-2026-12.md` remains `PARTIAL`.** Five lanes closed, four open, two blocked.

---

# Addendum E — night 6 (access date **2026-12-22**): the last four lanes. **Lane B is now COMPLETE.**

> **This addendum closes the four lanes Addendum D left open** — host-biology · mRNA · M7 regional
> hyperthermia · the condensate frontier. With these, **every Lane-B lane is either CLOSED or recorded
> as BLOCKED with the block named.** The two blockers that remain are **EU CTIS (403)** and **WHO ICTRP
> (API path 404)**; `GSE248040` is **no longer a blocker** — it was mined tonight (Sim 20 Part B) and the
> result is a verified absence. **PRISM Repurposing** is still behind `depmap.org`'s JS bot gate.
>
> **Method (ADR-0024, fetch wide → rank deep).** Four live `scripts/pubmed_fetch.py` queries returned
> **308 real PMIDs** (hyperthermia 20 · condensates 53 · host-biology 117 · mRNA 118), each reranked with
> MedCPT via `scripts/research_models.py rank --rerank`, and the **top items read at abstract level**.
> **Every PMID below came from NCBI this run.** Abstracts are **not** full text — claims stay `[VERIFY]`
> for any detail not visible in the abstract, and the rerank score is **reading order only, never a tier**.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a treatment recommendation.**

## E1. ⭐ M7 regional hyperthermia — **the lane that changed something, and it is a DOWNGRADE**

**This is the most important item in the addendum.** `therapeutic-modality-layer.md` (ADR-0018) carries
M7 as the modality axis's strongest thin-spot entry on the strength of *"a positive phase-3 STS RCT"*,
and CLAUDE.md §0 repeats that wording. **It has never been re-verified. Two 2026 publications now
qualify it in opposite directions from where the catalog sits.**

### The new randomized trial is NEGATIVE

**HyperTET** — PMID **41962307**, *ESMO Open* 2026, German Interdisciplinary Sarcoma Group.
Randomized, open-label, multicentre: **trabectedin + regional hyperthermia vs trabectedin alone** in
advanced STS progressing after ≥1 anthracycline line, **n = 118** (60 vs 58), enrolled 2014-12-19 to
2021-12-07.

> **Median PFS 3.0 months (95% CI 2.5–5.0) with Tr + RHT vs 3.5 months (95% CI 2.8–5.9) with Tr alone.
> Stratified HR 0.86 (95% CI 0.57–1.29), p = 0.459 — the primary endpoint is NEGATIVE.**

The report also gives a subgroup receiving **≥5 cycles** with median PFS 12.8 vs 7.8 months.
**That subgroup must not be quoted as a result: it is defined by how much treatment a patient received,
so patients who progressed early cannot be in it. This is guarantee-time / immortal-time bias**, and it
is the single most likely way this trial gets misreported. `Clinical-Trial` tier for the negative
primary endpoint; the subgroup is **not** evidence.

### The original positive trial's extremity subgroup is NOT significant

PMID **42035475**, *Cancer* 2026 — post-hoc Sarculator-nomogram analysis of **EORTC 62961-ESHO 95**
(`NCT00003052`), the trial the catalog's claim rests on. Extremity STS subgroup, **n = 135** of 143
(NAC 70, NAC + RHT 65), median follow-up 136 months:

> **HR 0.67 (95% CI 0.39–1.17), p = 0.081.** Absolute 5-year OS difference **15.6% (95% CI 0.0%–31.4%)** —
> the confidence interval **touches zero**. Benefit appeared larger as predicted OS fell, but the
> Sarculator × treatment **interaction** did not establish that.

### Supporting, but uncontrolled

PMID **43167889**, *Radiation Oncology* 2026 — definitive RT + RHT in **unresectable** STS,
**retrospective, n = 42, no comparator arm**. Feasibility high (93% completed RT, 90% RHT), late
≥ grade 2 radiation toxicity 14%, median LPFS/OS/DMFS 21.6 / 31.2 / 13.2 months, **ORR 22%**,
DCR 75%. **Single-arm: it speaks to feasibility and toxicity, not to benefit.**

### What the catalog must now say

| | Before (ADR-0018 / CLAUDE.md §0) | **After this addendum** |
|---|---|---|
| Framing | "M7 regional hyperthermia **has a positive phase-3 STS RCT**" | **"has a positive phase-3 RCT in the LOCALIZED, high-risk, neoadjuvant setting (EORTC 62961-ESHO 95), whose extremity subgroup re-analysis is not significant (p = 0.081), AND a NEGATIVE randomized trial in the ADVANCED, pretreated setting (HyperTET, p = 0.459)."** |
| Setting-dependence | not stated | **Setting is now the whole story.** Nothing supports RHT added to a later-line single agent. |
| Transfer to this case | thin-spot, modality-axis only | **unchanged in kind — M7 moves feasibility, never tier or mechanism** (ADR-0018). This case is not an extremity STS in the EORTC population. |

**This is a refutation and it is recorded as prominently as a confirmation would be (ADR-0020 is
symmetric).** It does not kill M7 — it removes an overstatement.

## E2. Condensate / LLPS frontier — **CLOSED. Real mechanism, no tractable handle, and fusion-contingent.**

Sim 09's area had no literature delta checked since 2026-06. Three items, all read at abstract level:

- PMID **39344201**, *Molecular Oncology* 2025 — **the most lineage-proximate.** In Ewing sarcoma,
  **EWS::FLI1 hijacks the BAF complex through biomolecular condensates** formed by the **prion-like
  domains** of EWS and **ARID1A**; ARID1A is the interface, and **loss of condensate-competent ARID1A
  significantly impairs tumour progression**. The authors state plainly that **targeting condensate
  formation is challenging because the interactions are transient**. `Mechanistic` / `Preclinical-Cell`.
- PMID **41039633**, *Genome Biology* 2025 — systematic mapping of LLPS in cancer. Condensate-driving
  regions are **enriched next to DNA/chromatin-binding domains in oncogenic fusion proteins**, named as a
  **common mechanism across several soft tissue sarcomas and haematologic malignancies**. Its conclusion
  is the operative one: cancer-driving LLPS scaffolds are **potent, dominant oncogenes that lack
  targeting options among current FDA-approved drugs**. `Mechanistic`.
- PMID **42265005**, *Trends in Cancer* 2026 — review of condensates in fusion-oncoprotein leukaemia;
  proposes dissolving condensates, inhibiting components, or altering material properties. **Review,
  leukaemia, no sarcoma data.** `Theoretical` for transfer to this case.

**Verdict for the catalog.** The condensate frontier is **mechanistically real and relevant to the
fusion-driven round-cell family (P1)** — and it is **driver-contingent in the strongest sense
(golden rule 9)**: every mechanism above requires a **fusion oncoprotein with a prion-like domain**, and
**this patient has no confirmed fusion**. Feasibility is **F5 / concept-only** by the authors' own
assessment. **The honest entry is: a mechanism to watch, with no agent, no trial, and a prerequisite
this case has not met.** It changes nothing in the catalog today.

## E3. Host-biology lane — **CLOSED. Two consistent prognostic signals, and a distinction that must not be lost.**

`host-biology-modifier-layer.md` has had no refresh since 2026-06. The refresh produces **convergent
prognostic associations** and **no interventional evidence whatsoever**:

| Finding | Source | Numbers |
|---|---|---|
| **Sarcopenia ↔ worse OS in sarcoma** | PMID **40459648**, *La Radiologia Medica* 2025, systematic review + meta-analysis, **18 studies / 1,699 patients** | pooled **OS HR 1.91 (95% CI 1.09–3.34), p < 0.01** (from 7 articles). **RFS HR 1.16 (0.85–1.59), p = 0.28 — NOT significant.** No evidence of selective publication (p = 0.137) |
| **Low skeletal muscle mass ↔ worse OS, bone + STS** | PMID **43047514**, *Frontiers in Nutrition* 2026, updated meta-analysis, **18 studies / 1,684 patients**, PROSPERO CRD42025640369 | pooled **OS HR 1.72 (95% CI 1.38–2.13), I² = 31.3%, p < 0.001** |
| **Inflammation indices ↔ worse OS in osteosarcoma** | PMID **42393726**, *World J Surg Oncol* 2026, **22 studies / 57 cohort comparisons** | high **NLR → OS HR 1.52 (1.29–1.78), p < 0.0001**; high **SII → OS HR 1.84 (1.05–3.21), p = 0.03** |

**Two independent meta-analyses agree on the sarcopenia/OS direction and magnitude (1.72 and 1.91), with
low heterogeneity in the larger one.** That is as good as this lane gets.

> **The distinction the layer must carry, and the reason this is not a lead.** All of this is
> **prognostic and associational**. **None of it shows that intervening on muscle mass or on an
> inflammation index changes an outcome.** Sarcopenia and a high NLR are plausibly **markers of disease
> burden and systemic illness**, i.e. consequences as much as causes. The layer's existing framing is
> right and is reinforced: host biology **conditions V4 and SOC tolerability** and is weighted *through*
> the three axes — **it is not an intervention arm.** Tier the association `Established`; tier any
> claim that modifying it helps as `Theoretical`.

**Transfer caveat:** the inflammation meta-analysis is **osteosarcoma** (P2 sarcoma, not round-cell);
the sarcopenia meta-analyses are mixed sarcoma with **liposarcoma the most-reported histotype (67%)** and
extremity the most common site (50%). **No round-cell-specific data.**

## E4. mRNA / BNT162b2 lane — **CLOSED, and the one material item points AWAY from the oncogenic-risk concern**

No refresh since the original `mrna-vaccine-lead` output. The materially new item:

PMID **43132781**, *Nature Communications* 2026 — **target-trial emulation** in the TriNetX linked
network: COVID-19 mRNA vaccination within **±100 days of first-line ICI initiation** vs no vaccination,
**11,870 adults** with lung, melanoma or renal cell carcinoma, ICI start Sep 2020 – Sep 2025, of whom
**604 were vaccinated in the window**.

> **Lung cancer: improved OS and treatment-free survival — 4-year mean OS longer by 3.18 months
> (95% CI 1.45–4.81, p < 0.001); OS HR 0.82 (95% CI 0.73–0.92), p < 0.001.
> NO association with OS or TFS in RCC or melanoma.**

**Direction matters here.** The mRNA team's remit (ADR, `mrna-vaccine-lead`) includes an
**oncogenic-risk** sub-question. The best new evidence is **an association with better survival in one
tumour type**, not worse — consistent with the mechanistic story that mRNA vaccination provides
**systemic innate/adjuvant immune activation** around the time of checkpoint blockade.

**Four caveats, none of them small:**
1. **Observational**, not randomized. Target-trial emulation reduces but does not remove confounding.
2. **Healthy-vaccinee bias is the obvious threat** — patients well enough to be vaccinated during ICI
   initiation are, on average, in better condition. The abstract does not establish that this was
   fully addressed; **`[VERIFY]` at full text before this is used for anything.**
3. **Only 604 of 11,870 were vaccinated in the window**, and the benefit appears in **one of three**
   tumour types.
4. **No sarcoma, and the setting is checkpoint-inhibitor initiation** — which is not this patient's
   setting. On the `docs/10` ladder this is **P3 (solid tumour with a named mechanism)** at best.

**Verdict:** `Clinical-Trial`-adjacent observational evidence (emulated trial) for a **favourable or
neutral** association in an ICI setting; **nothing supporting an oncogenic-risk signal**. **"No relevant
adverse effect found" remains a valid and complete output for this team** and is now better supported
than it was. **This is not advice about vaccination for any person.**

## E5. Lane-B status after this addendum

| Lane | Status |
|---|---|
| Part 1 perishable statuses | **CLOSED** (night 1, re-verified nights 3 and 5) |
| Part 2 literature, 24/24 abstract-verified | **CLOSED** (night 4, Addendum C) |
| Retraction / correction watch | **CLOSED** (night 3, Addendum A) |
| p300/CBP catalytic vs bromodomain | **CLOSED** (night 3, Addendum B) |
| GEO / dataset sweep · methylation classifiers · pharmacovigilance · MCL1/BRD-810 | **CLOSED** (night 5, Addendum D) |
| **Host-biology** | **CLOSED (E3)** |
| **mRNA / BNT162b2** | **CLOSED (E4)** |
| **M7 regional hyperthermia** | **CLOSED (E1) — and it produced a downgrade** |
| **Condensate / LLPS frontier** | **CLOSED (E2)** |
| EU CTIS | **BLOCKED — HTTP 403** |
| WHO ICTRP | **BLOCKED — root 200, API path 404; a tooling failure, probably fixable, not an unavailability** |
| ~~`GSE248040` unmined~~ | **NO LONGER A BLOCKER** — mined 2026-12-22 (Sim 20 Part B); **verified to contain no H3K27me3 track** |
| PRISM Repurposing (`L-V4-FHV1`) | **BLOCKED — `depmap.org` JS bot verification** |

> **`evidence-refresh-2026-12.md` is now COMPLETE as to its lanes: nine closed, two blocked with the
> block named, one blocker retired.** The file's `PARTIAL` header is superseded by this addendum — see
> the banner at the top of the file. **Perishable statuses inside it remain perishable** and must be
> re-verified live before reuse, exactly as before.

*Access date 2026-12-22 · NCBI E-utilities `esearch`/`efetch` via `scripts/pubmed_fetch.py`, HTTP 200 ·
308 PMIDs retrieved live, top items read at abstract level · research simulation only, not medical
advice.*
