# V4 Checkpoint / T-cell Specialist — T-cell Surveillance (Run 6, night 15, 2026-12-27)

**Summary:** What checkpoint blockade honestly offers a small round-cell sarcoma with no confirmed fusion once the V3→V4 MHC-I "bridge" is a hypothesis under test rather than a bridge; which checkpoint entries were resting on that bridge; the transactivator-versus-chromatin question and whether an interferon route can substitute for an epigenetic one; the TIGIT/PVR and NKG2A/HLA-E axes; and the post-chemotherapy MRD window as a *mechanistic* claim with the study design that would test it. **Deliberately excluded:** anything about an individual's regimen, history or timing (`SCOPE.md`); dosing; dietary candidates (none are recommended here, so the chemo-interaction screen is not triggered); NK-effector biology beyond its interface with this axis (NK specialist's file).

**Confidence: low-to-medium** — the clinical-trial floor is verified and firm; every *mechanistic* statement about this phenotype is transcript or chromatin (never surface peptide–MHC) or is transferred from a different lineage; immune-infiltrate data on the index phenotype does not exist (K1).

**Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or treatment recommendation.** Unit of analysis is a disease phenotype, not a person. Trial exposures appear only as what a trial administered (none are quoted here).

---

## 0. Standing constraints carried into every entry

- **MHC-I bridge = hypothesis under test, confidence 0.25.** Primary leg: p300/CBP inhibition on the **D1 branch only**, `Preclinical-Animal`, abstract level (PMID 41299516). EZH2 leg has no vehicle (FDA approval of NDA 211723 withdrawn effective 2026-06-22; no EU authorisation ever; no round-cell indication ever). Source: `v3-summary-v6.md` (this run).
- **No surface-protein claim exists in V3.** Every MHC-I statement on this phenotype is transcript or chromatin. **No entry below assumes surface peptide–MHC was measured on the index phenotype.** Where I cite a *surface* (flow) measurement it is in a different system and is labelled so.
- **The +0.2895 class-I module rise is not quoted as a positive** — it fell on night 13 on its own pre-registered compositional control (`K-37-B1` fired; percentile-rank +1.403 vs +2.000 bar).
- **No additivity assumption for p300/CBP inhibition + a retinoid arm** — expected to antagonise (RAR/RXR need p300/CBP as coactivator; `Mechanistic`, `[no direct citation; mechanism inferred from RAR/RXR coactivator requirement]`).
- **K1 is UNRESOLVED (12 consecutive nights): immune-infiltrate data on the INDEX phenotype does not exist** (not "not yet found"). The only bound is night 8 `L-W1-K1-bound`: cytotoxic effector lymphocytes in 3.34% (208/6,228) of tumour-compartment cells, present in 7/7 round-cell patients (GSE277083, P1, one rung down) — it **bounds, it does not resolve**. **No conclusion below requires K1 resolved.**
- **Driver is a coin flip:** D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306. Every entry carries a fusion tag.
- **mRNA-vaccine team NOT DISPATCHED this run.** Anything that would have consumed its input carries an **UNEXAMINED** dependency — *not* absent, *not* negative, *not* infeasible. Concretely: the prior-run file's sentence that vaccine history leaves checkpoint logic unchanged is **not carried forward**; for this run that dependency is UNEXAMINED.
- **ADR-0029 + corollary:** DepMap round-cell = 24 Ewing + 3 CIC-DUX4 pooled; none of the 3 CIC-DUX4 lines is in the CRISPR matrix (n = 0). I ran **no** DepMap computation tonight; every register-sourced number I quote keeps its own cohort label, and any CRISPR-derived number is an Ewing-proxy P1 number.
- **Inflammation-state lens (ADR-0006):** tumour-promoting inflammation (1) ≠ anti-tumour activation (2) ≠ treatment toxicity (3). Lowering inflammation ≠ improving anti-tumour immunity; raising IFN is not "more inflammation = better".

## 1. Verification log (live, 2026-12-27)

| Item | Result | Source |
|---|---|---|
| SARC028 | **PMID 28988646** (Tawbi, *Lancet Oncol* 2017); **NCT02301039**, status COMPLETED (registry, verified 2020-09) | `pubmed_fetch.py`; ClinicalTrials.gov v2 API |
| Alliance A091401 | **PMID 29370992** (*Lancet Oncol* 2018); expansion cohorts **PMID 39343511** (*JITC* 2024); **NCT02500797**, COMPLETED | same |
| SARC028 Ewing biopsy analysis | **PMID 40627445** (*Clin Cancer Res* 2025), abstract-level | same |
| SKYSCRAPER-01 final | **PMID 42507968** (*JCO* 2026), abstract-level | same |
| NTX1088 / NCT05378425 | **ACTIVE_NOT_RECRUITING**, Phase 1, solid tumours (not sarcoma-specific); registry status verified 2026-04, last update 2026-04-30; accessed 2026-12-27 | ClinicalTrials.gov v2 API |
| Monalizumab / NKG2A status | **NOT verified** — PubMed search returned reviews only; registry not queried. `[VERIFY]` | — |
| Pembrolizumab / nivolumab label status in any round-cell indication | **NOT checked live** — `[VERIFY]`; none quoted | — |

**Corrections to the prior-run (Era-A) `tcell-surveillance.md`, recorded here and NOT edited in that file:** (i) it cites SARC028 as PMID 28988796 — the verified SARC028 PMID is **28988646** (I did not fetch 28988796); (ii) it cites A091401 as *NEJM* 2018 PMID 30501812 — the verified paper is *Lancet Oncol* **29370992** (I did not fetch 30501812); (iii) **NCT04196738**, cited there as tazemetostat + pembrolizumab, **resolves to an unrelated ventilation-mode ARDS trial**, and **NCT02890069**, cited as entinostat + pembrolizumab, **resolves to a PDR001 + LCL161/everolimus/panobinostat Phase 1 in colorectal/NSCLC/TNBC/RCC** — neither supports the sentence it was attached to; (iv) its "UPS 18% (4/22)" is wrong — see §2. All four are golden-rule-1 events and should enter the correction record.

## 2. Checkpoint reality (the floor)

| Claim | Tier | Detail | Directness |
|---|---|---|---|
| **SARC028 (pembrolizumab, NCT02301039; PMID 28988646)** — primary endpoint **not met in either cohort**. Soft-tissue 7/40 (18%): UPS 4/10, liposarcoma 2/10, synovial 1/10, leiomyosarcoma 0/10. Bone 2/40 (5%): osteosarcoma 1/22, chondrosarcoma 1/5, **Ewing 0/13**. | `Clinical-Trial` | Round-cell sarcomas without a Ewing label were not a cohort; CIC-rearranged not mentioned in the abstract. | Ewing arm P1; the rest P2 |
| **Alliance A091401 (nivolumab ± ipilimumab, NCT02500797; PMID 29370992)** — nivolumab 2/38 (5%) vs nivolumab+ipilimumab 6/38 (16%); the authors concluded nivolumab alone does not warrant further study in unselected sarcoma. **Expansion (PMID 39343511)**: no response in GIST; UPS/DDLPS 2/12 with the combination vs 1/12 with nivolumab; "traditional biomarkers of immunotherapy response were not correlated with response"; abstract also says gene fusions and increased subclonal mutations correlated with *improved* outcomes (**abstract-level, `[VERIFY]` against full text**). | `Clinical-Trial` | Ewing/CIC-rearranged not named in either abstract (`[VERIFY]` full text). | P2 |
| **Ewing sarcoma: no PD-1-axis objective response in SARC028's 13 patients.** | `Clinical-Trial` | n = 13; a null in n = 13 bounds nothing tightly, but it is the only trial-level datum in the round-cell family. | P1 |
| **Why, in Ewing biopsies (PMID 40627445, paired pre-/8-week-post pembrolizumab, SARC028):** pembrolizumab did not change immune-cell infiltration; a spatial neighbourhood (CN10) enriched in poor responders carried a tumour subpopulation with **high TGF-β response, low IFN response and low HLA class I**; **IFN response, HLA class I and overall immune infiltration were correlated.** | `Clinical-Trial`-embedded correlative (abstract only, `[VERIFY]` full text) | The single closest empirical statement tying *class-I level* and *IFN response* to anti-PD-1 non-response in the round-cell family. Ewing (EWSR1::ETS) — **not** a CIC-class tumour. | P1 |
| **Evidence in CIC-rearranged sarcoma / index phenotype specifically** | — | **None direct.** No CIC-DUX4 or fusion-negative round-cell checkpoint dataset was found. | — |

Tag: **fusion-agnostic** (PD-1/PD-L1/CTLA-4 blockade acts on host T cells), but **fusion-agnostic here describes the mechanism class, not a verified property of the effect in this phenotype.** Feasibility: no round-cell-specific access route verified (`[VERIFY]`).

A note the prior file asserted without a source: "CIC-rearranged sarcoma is typically TMB-low." `[no direct citation; inferred from translocation-driven genomes generally]` — and it sits in tension with the A091401 expansion abstract above, so I do not use TMB as a premise.

## 3. Which checkpoint entries were resting on the MHC-I bridge

Entries in the prior-run V4 files whose stated logic was "V3 priming restores MHC-I → T cells can act", i.e. **bridge-dependent** (all `Mechanistic` or weaker for this phenotype):

| # | Entry (where it lived) | Depends on bridge? | Status tonight |
|---|---|---|---|
| B1 | "EZH2i → MHC-I restoration → anti-PD-1" as the headline combination (prior `tcell-surveillance.md`, `v4-summary.md` rows C1/C2) | **Entirely** | EZH2 leg: no vehicle; measured class-I effect = Ewing/P1, 2 lines, 1 night, a *re-routing* not a restoration. **Demoted to forward lane.** |
| B2 | "HDACi (entinostat) + pembrolizumab" and "DNMTi + checkpoint (viral mimicry → STING → IFN → MHC-I)" | **Entirely**; the cited NCT IDs for these did not verify (§1) | The HDACi/DNMTi *interferon* route is **unmeasured here, not absent** (see §4). Forward lane. |
| B3 | "V3 priming is a required prerequisite for checkpoint efficacy in MHC-I-low tumours" | It *is* the bridge premise | Now a conditional: *if* surface class-I is limiting. Surface class-I is **unmeasured** on this phenotype. |
| B4 | EZH2i + anti-PD-1 + prior-irradiation "triplet" (prior FH-2) | Entirely, plus a person-specific premise | **Not carried forward** (person-specific timing premise out of scope; EZH2 vehicle gone). |
| B5 | `protocol-v5` primary bridge: p300/CBP inhibition → class-I → T-cell arm | Is the bridge | 0.25, **D1 branch only** (≈ D1+D2 mass ~0.42), `Preclinical-Animal`, abstract-level; lost in-silico support night 13. |
| B6 | "NK first → MHC-I restoration → T-cell/checkpoint" ordering (`immune-watchdog-expansion.md`, FH-1) | Presupposes a restoration step exists | Retained only as a *mechanistic* ordering of which killer type each class-I state favours — **not as a sequence instruction**. |

**Not** bridge-dependent: the NK / MHC-I-independent arm; PVR/DNAM-1 ligand-side blockade; ICD/danger signalling (expansion §A). These are covered by the NK specialist and the expansion file.

### What is left of anti-PD-1 in this phenotype

Stated plainly, in three parts:

1. **A positive case for monotherapy does not exist.** The round-cell-family trial datum is 0/13; the only mechanistic explanation in the literature for that null (PMID 40627445) is a **low-IFN / low-HLA-I / high-TGF-β** tumour state — which is the state the D1 transcript data also describe (`L-D1-MHCI`, 0.90: *HLA-A* −2.82, *HLA-B* −2.53, *PSMB9* −4.51 in 14 primary CIC-DUX4 tumours vs EWSR1-NFATc2; −3.81 / −2.55 / −2.69 vs Ewing in GSE165032; transcript, `Preclinical-Cell`/`Mechanistic`).
2. **What survives is a conditional, not a plan:** anti-PD-1 can matter only for the subset of tumour cells that (a) still present on the surface, and (b) are contacted by antigen-experienced CD8 cells. (b) is bounded but unresolved (K1-bound: effector cells present in 7/7 P1 tumours at ~3%); (a) is **unmeasured** (B2M transcript detected in 99.4% of tumour cells and *HLA-A* in 87.0% in GSE277083 while the loading machinery is low — *TAP2* 11.4%, *PSMB9* 18.1%, *TAP1* 18.5% — which is compatible with surface presentation being partial, not zero; **transcript detection is not surface presentation**).
3. **Flip test.** If surface class-I turns out adequate, anti-PD-1 does not need a bridge — but then the Ewing 0/13 needs a *different* explanation (TGF-β exclusion / myeloid, or absence of antigen). If surface class-I is low, anti-PD-1 without a restoration route has no target. **The entry is therefore contingent on one unmeasured variable, and I assign it no ranking above "conditional on a surface class-I measurement".** Also: PD-L1 is IFN-induced, so a low-IFN state also predicts *less* PD-1-axis ligand (`Mechanistic`, textbook, `[no direct citation]`) — fewer targets for the same drug.

## 4. The transactivator-versus-chromatin question

**One-paragraph answer.** On the D1 branch, the evidence is that the class-I *promoters look competent* (*HLA-B* H3K4me3 in 0/3 primary tumours and 0/4 cell-line samples as the **least**-active class-I gene; *NLRC5* promoter open in 7/7) while the module is transcriptionally low (`L-D1-MHCI-chromatin` 0.55 — CORROBORATED, explicitly *not* promoted; active-mark assays only; n = 3 primary tumours + 2 cell lines). If that holds, a chromatin-directed drug (EZH2i / HDACi / p300i) is acting on a repressive mark the branch may not be using — **wrong class, not under-dosed**. But the claim is far narrower than it sounds: it is **D1-only** (≈ 0.31 of the driver posterior); against a Ewing comparator *NLRC5* is **flat** (GSE165032 log₂FC −0.075, p = 1.000; GSE34800 flat; in CIC01/CIC02 DMSO *NLRC5* is third-lowest, not lowest — `K-34-E1` fired), `L-V34-NLRC5` sits at **0.65**, the causal test `L-D1-CAUSAL` is at **0.25** after night 13, `L-V34-NLRC5-FUNC` (0.88) is **off-lineage** (β-cell siRNA, mouse B16F10) and **no NLRC5 perturbation exists in any sarcoma model** (`L-V34-NLRC5-SARCOMA-GAP`, 0.90 STALLED; searched ENCODE/LINCS/GEO; unpublished lab data not searched). So: **transactivator-limited is the best-supported reading of one branch, not an established property of the phenotype**, and if it is true it removes the bridge entries B1–B2/B5 from the "under-dosed" category into "wrong drug class" for D1.

**What that changes for every checkpoint entry that assumed epigenetic priming would raise visibility:** they lose their stated mechanism for D1 (not merely their dose); they keep an *Ewing/P1* rationale for EZH2i only (two lines, `Preclinical-Cell`, with SKES1 carrying it) and an unmeasured rationale for HDACi/DNMTi; and the unmet question becomes "what lowers *NLRC5* inputs", which is upstream of every drug class in B1–B5.

### Does an interferon route substitute?

| Point | Statement | Tier / directness |
|---|---|---|
| IFN-γ is the physiological NLRC5 inducer | In MHC-I-deficient SKBR3 breast-cancer cells IFN-γ (50 and 100 U/ml, in vitro) raised NLRC5, β2m and HLA-ABC mRNA, and NLRC5/β2m/HLA-ABC protein (PMID 31900803, abstract). **Different lineage, cell line, in vitro; "achievable in a patient" is a separate unanswered PK/toxicity question.** | `Preclinical-Cell`, P3/P4 |
| In round-cell-family biopsies, class-I tracks IFN response | PMID 40627445 (Ewing, SARC028): IFN response, HLA-I and infiltration correlated; poor-response neighbourhood had low IFN response. | `Clinical-Trial` correlative, P1, abstract-level |
| Non-IFN cytokines raise class-I **surface** in paediatric-sarcoma lines | TNF and IL-1β raised **MHC-I (surface, flow)**, ICAM-1, CD83 **and PD-L1** on osteosarcoma/Ewing/rhabdomyosarcoma lines; IL-4, GM-CSF, IL-6, PGE2 did not; TNF raised specific lysis in **1 of 3** HLA-A2⁺ Ewing lines (PMID 39723214). | `Preclinical-Cell`, P1/P2, abstract-level |
| EZH2i is **not** an IFN route | Night-5 interferon mediation was tested and rejected (median IFN log₂FC +0.08 / +0.18; *IFIT1* falls). So "epigenetic priming" and "IFN priming" are different mechanisms; HDACi/DNMTi viral-mimicry is the epigenetic route that *would* be IFN-mediated, and it is **unmeasured here**. | `Preclinical-Cell` (Ewing, 2 lines) |
| D1-specific obstacle | `CASE-BASELINE.md` §5a lists CIC-DUX4-direct "DUX4–STAT1/ISG antagonism" as part of the direct literature. If the fusion blunts STAT1-dependent IFN signalling, **the route that would substitute for chromatin may be the one the fusion blocks** — `[VERIFY]`: I did not verify a PMID for it this session, so it enters as a flagged hypothesis, not a finding. | `Mechanistic`, D1-contingent |

**Costs of an IFN route (state-lens):** IFN-γ is a state-(2) signal, but the *same* signalling raises **PD-L1** (adaptive resistance), IDO1, and — importantly — *HLA-E* and other class-I-family genes, so it carries the same NK-versus-CD8 trade-off recorded for EZH2i (§5). TNF / IL-1β are NF-κB-axis, tumour-promoting-inflammation (state 1) drivers, and PMID 39723214 itself shows they raise PD-L1 with class-I. **A route that raises class-I by raising state-(1) inflammation is not a win.** The IFN source is also the unresolved K1: endogenous IFN-γ comes from the very T/NK cells whose density on the index phenotype is unknown. **This is a candidate route, tier `Mechanistic`, not a replacement bridge.** Tag: D1-branch contingent (DUX4–STAT1 point); the IFN→class-I mechanism class is fusion-agnostic *in principle*, unchecked on the CIC-DUX4 branch.

## 5. TIGIT / PVR / DNAM-1 and NKG2A / HLA-E

| Entry | Status (re-verified where marked) | Tier | Fusion tag | Bridge-dependent |
|---|---|---|---|---|
| **Anti-TIGIT receptor blockade** | SKYSCRAPER-01 final (PMID 42507968, *JCO* 2026): PD-L1-high NSCLC, n = 521; median OS 23.1 vs 16.9 months, **HR 0.87 (0.7–1.1), P = .22**; PFS HR 0.78 (P = .02, nonsignificant by design). SKYSCRAPER-02 (SCLC) negative (carried from `immune-watchdog-expansion.md`; **not re-verified tonight**). No sarcoma data. | `Clinical-Trial` (negative, other tumours) | fusion-agnostic *(unchecked on CIC branch)* | No |
| **NTX1088 (anti-PVR, ligand-side)** | **NCT05378425, Phase 1, ACTIVE_NOT_RECRUITING** (verified 2026-04, last update 2026-04-30; accessed 2026-12-27). **This is a change from the "recruiting" the expansion file carried.** Solid-tumour basket, not sarcoma-specific. **F4/F5 for access — closed to accrual per registry** (`translational-feasibility-layer.md` should be re-banded; I did not edit it). | `Clinical-Trial` Phase 1 | fusion-agnostic *(unchecked)* | No |
| **PVR/CD155, Nectin-2, TIGIT, DNAM-1 expression on the index phenotype** | **No data found.** The whole axis is extrapolated. | `Mechanistic` | — | — |
| **NKG2A / HLA-E (monalizumab-class)** | Registry status **not verified** → `[VERIFY]`. | `Mechanistic` for this phenotype | fusion-agnostic *(unchecked)* | **Yes, indirectly — see below** |

**HLA-E is class-I-family, so the classical-class-I deficit reaches the NKG2A axis.** Transcript data: *HLA-E* is down ~1 log₂ (−0.99 vs EWSR1-NFATc2 in GSE60740; −0.995 vs Ewing in GSE165032) — *much less* than the classical genes (−2.45 to −3.81 in the same cohort). That alone reads as "the NKG2A ligand is relatively preserved". **But** HLA-E surface stability depends on peptide loaded from classical class-I leader sequences via TAP (`Mechanistic`, textbook, `[no direct citation; mechanism inferred from HLA-E peptide-loading requirement]`), and *TAP1*/*PSMB9* and the classical genes are all down. So the transcript and the surface can diverge in either direction, and **HLA-E *transcript* is the wrong readout for the NKG2A brake**. Two implications, both `Mechanistic` and unmeasured: (i) in a class-I-low state the NKG2A brake may be *weaker* than its transcript implies, so NKG2A blockade adds little; (ii) *any* route that restores classical class-I / peptide supply — EZH2i, p300i, **or an IFN/NLRC5 route** — would restore HLA-E surface too, re-arming the brake while it restores the CD8 arm. `v3-summary-v6.md` records that EZH2i raised *HLA-E* (+0.65 in RDES) and the *ULBP* NKG2D-ligand cluster in Ewing lines; the same trade-off is **unmeasured, not absent**, for HDACi/DNMTi/IFN. Confidence 0.70 that the *direction* of the trade-off is real (carried verbatim from V3); **no confidence offered on the net.**

## 6. The post-chemotherapy MRD window — a mechanistic claim about this disease

**Claim (`Mechanistic`; fusion-agnostic; K1-unresolved; every sentence is about the disease, not a person):** after cytotoxic cytoreduction, a window can open in which (a) tumour burden and therefore effector:target ratio is most favourable and antigen-driven T-cell exhaustion/tolerance load is lowest, (b) cytotoxic chemotherapy has just released antigen with danger signalling (ICD, anthracycline arm — `immune-watchdog-expansion.md` A1–A4, `Preclinical-Animal`), (c) lymphodepletion is followed by homeostatic expansion, and (d) the remaining disease is the drug-tolerant persister reservoir (`CASE-BASELINE.md` §4). The window then closes as burden regrows and the reservoir re-expands.

**What the sources I could verify do and do not say.**
- *Recovery order.* The one paediatric solid-tumour recovery study I could verify (PMID 8155498, 1994, **n = 11**, abstract-level) found neutrophils/B cells recovered early, **T-cell and total lymphocyte counts needed longer**, **CD8⁺ recovered earlier than CD4⁺**, radiotherapy seemed to prolong T-cell recovery, and most counts normalised within 12 months. **It did not report NK cells.** So the *NK-before-T* ordering is **not supported by anything I could verify**: it is a standard transplant-immunology teaching point `[no direct citation; not verified this session — `[VERIFY]`]`, and the searches I ran for it returned nothing usable. The qualitative statement "T-cell-dependent modalities are disadvantaged early" is therefore **Mechanistic and partly supported** (T lags B/neutrophils; RT prolongs); "NK arrives first" is **unsupported here**.
- *The persister reservoir is probably the most class-I-low compartment.* Stemness score correlates **inversely** with HLA-A/-B/-C expression in Ewing-family tumours (n = 117, r = −0.46, p < 0.001) and across paediatric small-round-blue-cell tumours (PMID 35892842, bulk transcriptome, observational, abstract-level; P1). If drug-tolerant persisters are stem-like, then the compartment that remains in the MRD window is the one in which **a T-cell-dependent modality has the least to engage** (`Mechanistic`, an inference across two literatures, untested). This is the strongest *disease-level* reason to treat the window as favouring MHC-I-independent effectors rather than as favouring anti-PD-1.
- *The ICD premise is tumour-type-specific and unmeasured in this disease* (expansion file, "could not establish" #1).

**Study design that would test a window claim (first-class V4 question).** A window is an *interaction* between time-since-cytoreduction and effector competence, so it cannot be inferred from outcome in single-arm cohorts, where time and burden covary.
1. **Preclinical (`Preclinical-Animal` design):** syngeneic or humanised-PDX fusion-driven round-cell model; cytotoxic cytoreduction, then the *same* immune agent at **randomised intervals**, **burden-matched at administration** (the central confound), plus an unreduced-burden arm given the same agent. Read effector subsets (NK, CD8 naive/memory/exhausted, Treg), TCR clonality, *surface* class-I on residual cells (flow), and relapse-free interval. **Pre-registered kill:** if benefit tracks burden at administration but not interval after cytoreduction, the window claim is dead and the effect is a burden effect.
2. **Human observational (biospecimen-embedded, in any Ewing-like trial or registry):** serial peripheral immunophenotyping (NK, CD8, CD4, Treg, TCR repertoire) at fixed intervals after the last cytotoxic cycle, with MRD/ctDNA, tested against relapse. **Confounds to model, not ignore:** radiotherapy field (prolongs T-recovery), corticosteroid and G-CSF exposure, age, bulk at presentation. **Declared before the run (ADR-0030):** the aggregation estimator for each subset (median vs mean over which grouping), the detection floor for flow/TCR, and the threshold calibrated against a named anchor.
3. **Negative control that matters:** a modality that does *not* depend on T-cell reconstitution given across the same intervals. If the "window" appears for it too, the signal is burden or disease-biology, not reconstitution.

Nothing in this section states when anyone should act; it states what would have to be true, and how to find out.

## 7. Dietary modulation of PD-L1 (honest line)

Class-level only: dietary-compound effects on PD-L1 are cell-line observations at concentrations well above culinary exposure; patient-level evidence is essentially zero (`Preclinical-Cell`, no CIC-DUX4 data). **No compound is recommended or ranked here**; the VDC/IE interaction screen is therefore not triggered. The prior-run file's per-item table of an individual's regimen items is **not carried forward** (`SCOPE.md` §1).

## 8. Ranked entries (this file only)

| Rank | Entry | Tier | Fusion tag | Directness | Feasibility | Depends on the downgraded bridge? |
|---|---|---|---|---|---|---|
| 1 | **MHC-I-independent routes** (NK engagement; PVR-axis ligand-side; ICD adjuvant) — what remains if class-I is limiting | `Mechanistic` (NTX1088: `Clinical-Trial` Ph1) | fusion-agnostic *(unchecked on CIC branch)* | P3/P4 for the axes; none direct | NTX1088 **F4/F5** (closed to accrual, 2026-12-27); rest F5 | **No — it is what is left if the bridge fails** |
| 2 | **IFN / NLRC5-input route to class-I** (the substitute for epigenetic priming) | `Mechanistic`; `Preclinical-Cell` off-lineage | D1-contingent (DUX4–STAT1 `[VERIFY]`); mechanism class fusion-agnostic | P1 correlative (Ewing biopsies); P3/P4 mechanistic | F5 concept-only for this phenotype | **No — it is the alternative to the bridge** |
| 3 | **Anti-PD-1 ± anti-CTLA-4, conditional on a surface class-I measurement** | `Clinical-Trial` (negative/modest, P1–P2) | fusion-agnostic | P1 (Ewing 0/13), P2 | `[VERIFY]` | **Yes (conditional)** |
| 4 | **Epigenetic priming → anti-PD-1** (p300/CBPi D1-only; EZH2i Ewing/P1; HDACi/DNMTi unmeasured) | `Preclinical-Animal` (p300i, abstract) / `Preclinical-Cell` (EZH2i) | p300i **D1 branch only**; EZH2i **Ewing/P1** | P1 / D1-direct discounted ~0.42 | EZH2i F5-global; successors F3 (no sarcoma arm); p300i F5 | **Entirely** — confidence 0.25 |
| 5 | **NKG2A / HLA-E and TIGIT receptor blockade** | `Mechanistic` / `Clinical-Trial` (negative, other tumours) | fusion-agnostic *(unchecked)* | P3/P4 | `[VERIFY]` / F4 | Indirectly (HLA-E surface coupled to class-I peptide supply) |

Rank 3 sits above rank 4 only because rank 3 states its own conditionality; neither outranks a measurement.

## 9. Forward Hypotheses

**[Forward Hypothesis 1] *IFN-input-limited*, not transactivator-intrinsic.** *(Mechanistic; D1-branch)*
- **Hypothesis:** the class-I deficit on the D1 branch is a **low NLRC5 *input*** (IFN/STAT1/IRF signalling, possibly blunted by the fusion) acting on an **open, competent** *NLRC5* promoter and open class-I promoters — so restoring the input, not the chromatin, should raise class-I.
- **Basis:** open class-I promoters in 0/3 + 0/4 samples with low transcripts (`L-D1-MHCI-chromatin`); *NLRC5* promoter open 7/7; IFN-γ → NLRC5 → class-I in a MHC-I-deficient line (PMID 31900803); IFN response and HLA-I correlate in Ewing biopsies (PMID 40627445); EZH2i is not IFN-mediated (night 5).
- **Test:** in ≥2 CIC-DUX4 lines, IFN-γ vs forced *NLRC5* expression vs p300/CBP inhibition vs vehicle; read **surface HLA-ABC and B2M by flow** (not transcript) and the loading-module genes, using a **within-sample percentile-rank statistic with housekeeping control** (the lesson of night 13), with the estimator, threshold and its anchor, and the detection floor declared in the script before the run.
- **Falsifier:** IFN-γ fails to raise surface HLA-ABC in CIC-DUX4 lines while p300i/EZH2i does (→ chromatin- or STAT1-limited; hypothesis dead); or forced *NLRC5* fails to raise surface class-I (→ transactivator-independent).
- **Why untested:** no NLRC5 perturbation exists in any sarcoma model (`L-V34-NLRC5-SARCOMA-GAP`); no surface class-I measurement exists on the index phenotype.

**[Forward Hypothesis 2] The NKG2A brake is *weaker* than HLA-E transcript implies in a class-I-low tumour, and rebuilds as class-I is restored.** *(Mechanistic)*
- **Hypothesis:** HLA-E surface density tracks classical-class-I-derived leader-peptide supply (and TAP), so in a class-I/TAP-low state HLA-E surface is low despite a transcript only ~1 log₂ down; restoring class-I by *any* route raises HLA-E surface and re-arms NKG2A while arming CD8.
- **Test:** across CIC-DUX4, Ewing and a class-I-normal control line, **flow for HLA-E surface vs HLA-A/B/C surface**, ± IFN-γ / forced *NLRC5* / EZH2i; NK killing ± anti-NKG2A.
- **Falsifier:** HLA-E surface stays high at the class-I-low baseline and does not rise with class-I restoration.
- **Why untested:** HLA-E surface has never been measured in this phenotype.

**[Forward Hypothesis 3] The MRD-window benefit accrues to MHC-I-independent effectors because the residual compartment is the stem-like, class-I-lowest one.** *(Mechanistic / Theoretical)*
- **Hypothesis:** paired drug-tolerant-persister and bulk cells from the same model show **lower surface class-I in the persister fraction**, so a T-cell-dependent agent given in the window mostly acts on bulk that cytotoxic therapy has already handled.
- **Basis:** stemness–class-I inverse correlation (PMID 35892842); persister reservoir (`CASE-BASELINE.md` §4).
- **Test:** the §6 preclinical design with persister enrichment and a T-cell-dependent vs an MHC-I-independent arm, burden-matched.
- **Falsifier:** persisters show equal or higher surface class-I than bulk in paired flow, *or* the T-cell-dependent arm outperforms the MHC-I-independent one in the burden-matched window.

## 10. Atypical-case (no confirmed fusion) note

- **Fusion-agnostic mechanism classes:** PD-1/PD-L1/CTLA-4 blockade; TIGIT/PVR; NKG2A/HLA-E; IFN-driven class-I induction; the window design. These act on host immune machinery and apply to fusion-unconfirmed tumours **in principle**; per ADR-0029 that is *not yet checked on the CIC-DUX4 branch* for any of them.
- **Fusion-contingent / branch-contingent:** the **p300/CBP leg (D1 branch only)**; the **transactivator-limited reading (D1 branch; flat vs Ewing)**; the **DUX4–STAT1 interferon obstacle (D1)**; any junction-specific vaccine/TCR/CAR (not examined here; held). Under a D4 phenocopy these become Ewing/BCOR-family questions where the P1 comparators in §2 apply.
- **UNEXAMINED dependency (mRNA team not dispatched):** every immune-state conclusion above that a vaccine-platform review could have modified.

## 11. What I could not establish

1. **Surface class-I / peptide–MHC on the index phenotype** — never measured; every class-I statement here is transcript, chromatin, or an off-lineage/other-lineage surface measurement. This is the **load-bearing assumption**: if surface class-I is adequate, anti-PD-1 needs no bridge and the Ewing 0/13 needs another explanation (flip test fails → entry 3 is assumption-contingent).
2. **K1** — immune infiltrate on the index phenotype does not exist; `L-W1-K1-bound` is a P1 bound only.
3. **SARC028 Ewing biopsy details** (n paired, effect sizes) — abstract only; `[VERIFY]` against full text (PMC12402801).
4. **A091401 expansion's "gene fusions correlate with improved outcomes"** — abstract only; it cuts *against* the "simple translocation genome = poor checkpoint response" intuition and I could not resolve it. It is the strongest published disconfirmation of the premise behind rank 3's low prior.
5. **NK-before-T reconstitution** — no verifiable source; PMID 8155498 (n = 11, 1994) did not measure NK. Not asserted as fact.
6. **DUX4–STAT1/ISG antagonism** — named in `CASE-BASELINE.md` §5a; I did not verify a PMID this session.
7. **Monalizumab registry/regulatory status; SKYSCRAPER-02 re-verification; pembrolizumab/nivolumab labels** — not checked live; nothing quoted as a band.
8. **PVR / Nectin-2 / TIGIT / DNAM-1 / HLA-E expression on the index phenotype** — I ran no DepMap or single-cell computation tonight (ADR-0029: any such number needs the Ewing / CIC-DUX4 split with the three CIC-DUX4 values given individually).
9. **Red-team (one pass).** *Disconfirmation:* A091401 expansion (item 4); `L-V34-NLRC5` fell from 0.80 to 0.60 on nights 10–11 before recovering to 0.65; NLRC5 is flat vs Ewing — the transactivator reading is not robust outside D1. *Alternative outside the checkpoint lane:* TGF-β-driven exclusion and the myeloid/adenosine axis (PMID 40627445 puts TGF-β in the same neighbourhood as low class-I; the repository's adenosine-chain sims — ENPP1/ENPP3 — are not examined here); flagged for the V4 lead, no new team proposed. *Steer audit:* the brief's framing assumes transactivator-limited; I tested it and it is a D1-only 0.55, not a finding.
10. **Grounding (OpenMed NER, `--team v4-checkpoint`):** RAN (exit 0) → `tcell-surveillance.grounding.tsv`. The entities file was passed as one newline-joined block, so spans merged and gene symbols (NLRC5, HLA-E, NKG2A) were mis-tagged as `Anatomy`; drugs and diseases (pembrolizumab, nivolumab, ipilimumab, tiragolumab, atezolizumab, monalizumab, ifosfamide, tazemetostat, Ewing sarcoma, CIC-DUX4 sarcoma) were recognised; **NTX1088 appears only inside a merged span** and is not individually confirmed — its identity rests on the registry record. Grounding is not fact-checking.

## 12. Candidate lead-register rows (NOT written to `leads-register.md`)

| Proposed ID | Claim | Proposed confidence | Kill criterion |
|---|---|---|---|
| `L-V4-SARC028-CLASSI-IFN` | In round-cell-family anti-PD-1 non-response, low HLA-I co-occurs with low IFN response (PMID 40627445) | 0.50 (abstract-level, one study, P1) | A second Ewing/round-cell cohort shows responders with low HLA-I **and** low IFN response |
| `L-V4-IFN-INPUT` | D1 class-I deficit is IFN/NLRC5-*input*-limited rather than chromatin-limited | 0.30 | IFN-γ fails to raise surface HLA-ABC in CIC-DUX4 lines while chromatin-directed inhibition does |
| `L-V4-HLAE-PEPTIDE` | HLA-E surface (not transcript) tracks classical class-I peptide supply in this phenotype | 0.30 | HLA-E surface high at class-I-low baseline |
| `L-V4-CITE-ERRORS` | Prior-run `tcell-surveillance.md` carries four citation errors (§1) | 0.95 (verified) | n/a — correction-record item, not a lead |

*Research simulation only. Not medical advice. Re-verify every perishable status in §1 and §5 before reuse.*
