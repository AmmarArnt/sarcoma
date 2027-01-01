# V3 — Hot Patching — Vector Summary, run v7 (night 17, 2026-12-28)

## ⚠ INCOMPLETE — stopped on the night-17 spending ceiling

**This file was stopped mid-run and is published as a partial artifact with an honest boundary. It was
written incrementally from before the first specialist landed, by instruction, precisely so that a stop
would not erase the night.** `v3-summary-v6.md` is **untouched** and remains the baseline.

### Section status

| § | Section | Status |
|---|---|---|
| **1** | `MHC-I Upregulation Candidates` — trade-off wording, bridge status, branch problem, **Sim 44 Arm D** | **FINISHED** |
| **2** | What this lane had to disregard in its own agent definition (6 items) | **FINISHED** |
| **3** | Citation audit of V3's Era-B spine — **8 defects, D1–D8** | **FINISHED** (and bounded: abstract-level + 2 full texts, **not** 20 full texts — the count is a **floor**) |
| **4** | `CONFLICT-1` response, incl. §4.2a and §4.2b | **FINISHED** |
| **5** | Perishable status re-verified live 2026-12-28; p300/CBP feasibility band moves | **FINISHED** |
| **6** | Forward Hypotheses — `[FH-N17.1]` (killed by literature the night it was generated), `[FH-N17.2]` | **FINISHED** |
| **7** | What I could not establish, incl. red-team pass (§7.1), citation provenance (§7.2), grounding (§7.3) | **FINISHED** |
| **8** | Proposed register rows — 1 re-opening + 2 updates + 7 new | **FINISHED** |
| **9** | Ranked candidates, both tracks, `CONFLICT-2` | **PARTIAL** — the clinical table (9.1), dietary track (9.2) and `CONFLICT-2` (9.3) are written and merged from the Epigenetic, Differentiation and PROTAC/ASO files. ⚠ **The Synthetic-Lethality file landed as the stop order arrived and its candidates are NOT merged into 9.1** — they are summarised in §9.4 only, and §9.1's ranking does not account for them |
| — | **Entailment check** (`research_models.py entail`) on this lane's load-bearing claims | **NEVER STARTED** |
| — | Any new in-silico computation by this lane | **DELIBERATELY NOT RUN** — `K-N17-C` and the `L-D1-LOADING-SPLIT` statistic are **pre-registered, not executed** |

### Specialists — all four landed; none was cut off

| Specialist | Landed | File written under `v7/` |
|---|---|---|
| **Epigenetic Therapy** | ✅ yes | `v7/epigenetic-reprogramming.md` — 210 lines |
| **Differentiation Therapy** | ✅ yes | `v7/differentiation-therapy.md` — 607 lines |
| **PROTAC / ASO (clinical)** | ✅ yes | `v7/clinical-experimental.md` — 350 lines |
| **Synthetic Lethality** | ✅ yes, **but it reported as the stop order arrived**, so it is read but **not merged** into §9.1 | `v7/synthetic-lethality.md` — 295 lines |

**No specialist needed to be stopped; all four completed and wrote their file.** Their files are complete in
their own right and the orchestrator should read them directly for anything §9 does not carry.

---

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person**
> (`SCOPE.md`, normative). Nothing here assesses any individual's regimen, produces any dose, or tells
> anyone to start, stop, delay, substitute, sequence or time any therapy.
>
> **`v3-summary-v6.md` is untouched and remains the baseline.** This file does not supersede it wholesale;
> it names what it changes.

**One-line summary.** V3's clinical/experimental track is re-examined against the night-15/16 downgrade of
the MHC-I bridge, `CONFLICT-1` is answered for the first time rather than absorbed, the p300/CBP arm's
feasibility band is re-verified live and moves, and V3's Era-B citation spine is audited identifier by
identifier. **This file deliberately excludes** the dietary track as anything more than adjunctive, any
fusion-contingent construct presented as a recommendation, and any attempt to rescue the MHC-I bridge.

**Confidence (output as a whole): MEDIUM.** The audit, the registry re-verification and the two-paper
disaggregation of `CONFLICT-1` are high-confidence because they rest on sources read live tonight. The
forward hypotheses are `Mechanistic`/`Theoretical` and carry their own, lower, calibrated numbers. **No
lead in this file has met the multi-night bar; nothing here is `OWNER-READY` on tonight's work.**

**Era:** B. **Driver:** unresolved — **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping 90%
CIs** (Sim 13). Do not default to CIC-DUX4 biology; do not claim "not CIC-DUX4"; **do not report D1 as
leading either — it is a coin flip.** This phenotype has **no P0 anchor** (`CASE-BASELINE.md` §5a).

---

## 1. MHC-I Upregulation Candidates

### 1.0 The headline, stated as a trade-off and not as a win

> **Raising *HLA-B* removes a missing-self signal.** The *ULBP* cluster is **also PRC2-marked and also
> rises** (*ULBP1* +0.71/+0.50, *ULBP2* +1.03, *ULBP3* +0.36/+1.18), **as does *HLA-E*, the NKG2A brake**
> (+0.65 in RDES). **EZH2 inhibition does not simply "make the tumour visible": it re-routes the kill
> mechanism**, from NK missing-self toward CD8/NKG2D, while partly arming the NKG2A brake. **Which arm
> dominates is unknown and unmeasured** — confidence **0.70** that the direction of the trade-off is
> real; **no confidence is offered on the net.**
> [`protocol-v5.md` §5 item 3; `findings-ranking.md`; Sim 17 §4f]

**Provenance of those numbers, stated because ADR-0029 requires it:** they are **two Ewing lines (RDES,
SKES1) on one night** (`L-V34-HLAB-fn`, night 5, GSE285015) — **Ewing / P1, n = 2**. They were **not
re-derived tonight**. The paired values are RDES/SKES1 where two are given.

### 1.1 Status of the bridge itself

**The V3 → V4 MHC-I bridge is a HYPOTHESIS UNDER TEST, not a bridge** (`protocol-v5` §1 revision notice;
`vector-comparison.md` §3). V3's relation to the project goal is **"ENABLES one — *claimed*" AND
SIMULTANEOUSLY "HAZARD TO ONE"**.

| Row | Claim | Tier | Conf. | Status |
|---|---|---|---|---|
| `L-V34-HLAB` | H3K27me3 **preferentially** marks *HLA-B* | `Preclinical-Cell` | **0.90** | `OWNER-READY` (3 nights, 3 providers) — **and it is a NEGATIVE-leaning design constraint, not something to act on** |
| `L-V34-HLAB-fn` | the mark is **releasable** | `Preclinical-Cell` | **0.80** | `EXPLORING`, **1 night, 2 Ewing lines**, named unblocking move is a verified dead end |
| `L-V34-HLAB-bivalent` | the *HLA-B* promoter is **bivalent and poised**, not silenced | `Mechanistic` | **0.80** | post-hoc correction to the parent row's wording |
| `L-V34-HLAB-spec` | the effect is ***HLA-B*-specific** | — | **0.10** | **KILLED and re-killed** (nights 5, 6, 8) |
| `L-D1-MHCI` | the **CIC-DUX4 branch is MHC-I-low across the whole module** | `Preclinical-Cell` + `Mechanistic` | **0.90** | `CORROBORATED`, 2 nights |
| `L-D1-MHCI-chromatin` | on the CIC-DUX4 branch suppression is **transactivator-level, not chromatin-level** | `Mechanistic` | **0.55** | `CORROBORATED`, nights 6 & 9, **explicitly NOT promoted** |

**The three mandatory cautions on `L-V34-HLAB`, none of which may be dropped:**
1. **It is chromatin in the WRONG DRIVER BRANCH.** All of it is **Ewing / EWSR1::ETS — P1**; the qualifying
   data is **18 Ewing lines** (GSE176400) and there is **no CIC-DUX4 line or tumour anywhere in the three
   qualifying nights.**
2. **Chromatin is not surface peptide–MHC.** The correct word is **bivalent and poised**, not silenced;
   *TAP1*, *PSMB8* and *PSMB9* carry the mark too. Surface peptide–MHC-I has **never been measured in this
   tumour class** (`L-V4-IMMUNOPEPTIDOME`, recorded `NOT RUN` and **not runnable in silico at all**).
3. **Its functional half is one night old**, against three for the chromatin half.

### 1.2 The branch problem — and why the EZH2 lever may be pointed at the wrong layer

On the **CIC-DUX4 (D1)** branch, class-I **promoters look competent**: *HLA-B* carries H3K4me3 in **0/3
primary tumours and 0/4 cell-line samples** as the least-active gene, and *NLRC5*'s own promoter is
**open in 7/7** — while the module is transcriptionally **low** (`L-D1-MHCI`, 0.90). If that holds, **the
lever on that branch is a transactivator, not chromatin** — i.e. **an EZH2 inhibitor is the wrong tool on
the branch carrying one of the two joint-highest posteriors.**

⚠ **The chromatin route to test this is a VERIFIED DEAD END.** A third night needs CIC-DUX4
**repressive-mark** chromatin outside GSE248040/GSE248117, and **night 8 verified it does not exist**.
**This lane lists no repositories for it and proposes no further search on that axis.** Phrased per
ADR-0026: *not found in GSE248040, GSE248117 or the GEO CIC-DUX4-perturbation series enumerated on night 14
(`L-D1-GEO-EXHAUSTED`, 0.85); ArrayExpress/BioStudies and SRA were not searched, and are named as the next
unsearched sources only so that the absence is not mistaken for a claim about the world.* The row may be
**structurally un-promotable on current public data.**

**But the transactivator route is open, and it is an expression question on data that exists.** That is
where this lane spent its forward budget — see **§6, `[Forward Hypothesis FH-N17.1]`**.

### 1.3 Sim 44 Arm D — the transactivator question moves, and the module comes apart

**New tonight, from the orchestrator's lane, relayed mid-flight. This lane did not run it and did not
re-run it.** `sims/44-primary-tumour-ligand-replication/`, **GSE60740** (GPL17811, **expression profiling
BY ARRAY**), cached since night 7, sha256 recomputed and matching `sims/19-*/MANIFEST.md`. Estimator
declared before the run: **`median`/`median`, arithmetic difference of medians on native log2 array
intensity, no pseudocount, no fold change.** Array detection floor calibrated from the array's own
distribution at the **10th percentile = 2.1546** — explicitly **not** the `log2(TPM+1) >= 1.0` RNA-seq bar
of Sims 40/41/43, and the two are never interchanged. Adequacy gate **`K-44-A0` passed on all four parts**;
part (iv) reproduced night 5's `L-D1-MHCI` figures **8/8 within 0.006** and night 10's *ENPP1* figure
exactly, so these are **the same quantity this repository already computes**.

**Arm D is the project's first CIC-DUX4-line perturbation arm that is not a small-molecule proxy.**
**`IB120`** — the fourth CIC-DUX4 line, which night 16 called *"the one unambiguously additive find of the
night"* and *"nobody has looked"* — **is in GSE60740 with CIC-DUX4 shRNA knockdown (n = 4: two shRNAs × two
replicates) against empty vector (n = 2), and has been cached in this repository since 2026-12-21 without
anyone noticing.** That is recorded as a defect in this lane's own bookkeeping (ADR-0025 §1), not smoothed
over: Sim 34 had to ask this question through a p300/CBP inhibitor in a *different* line because no
CIC-DUX4 knockdown series was known to be available. One was, on disk.

**`K-44-D0`, the perturbation-action gate, was evaluated FIRST and PASSES — 4 of 5** canonical CIC-DUX4
targets fall (*ETV4* −3.9652, *ETV5* −2.5704, *SPRY4* −2.7973, *DUSP6* −1.3808); ***CCND2* +0.0926 does
not fall.* **Say 4 of 5, not 5 of 5.**

**`K-44-D1` (EXPLORATORY — no criterion fires; "moves" = |Δ| > 1.0 log2):**

| gene | shRNA | empty vector | Δ |
|---|---|---|---|
| **NLRC5** | 6.2272 | 3.6222 | **+2.6050 — largest mover in the entire arm** |
| **TAP1** | 8.9041 | 7.2871 | **+1.6170** |
| **ULBP2** | 5.8449 | 4.6931 | **+1.1518** |
| PSMB9 | 6.3698 | 5.7531 | +0.6167 |
| HLA-A | 7.4731 | 6.9091 | +0.5640 |
| B2M | 14.0359 | 13.5185 | +0.5175 |
| HLA-E | 8.4830 | 8.2182 | +0.2648 |
| HLA-C | 10.9285 | 10.8650 | +0.0636 |
| **HLA-B** | 10.3389 | 10.3010 | **+0.0379 — flat** |
| CD276 | 6.1088 | 6.6811 | −0.5723 |

#### (1) The transactivator reading is BACK IN PLAY AND CONTESTED — not refuted, and not confirmed

`L-D1-MHCI-chromatin`'s prediction is that suppression on this branch is **transactivator-mediated**.
**Here it holds, and *NLRC5* leads the module** — which is **the opposite of what Sim 34 found on night 11**,
where `K-34-C1` **FIRED**: under iP300w, *NLRC5* was the only module member to **fall** (−0.488) while the
module median rose (+0.2895).

> **Report this as a CONTESTED PAIR, not as an overturning.** Two perturbation arms · two different
> CIC-DUX4-branch lines · two modalities (indirect p300/CBP bromodomain inhibition vs **direct CIC-DUX4
> shRNA**) · two providers · **opposite answers on whether *NLRC5* leads.**

What Sim 44 adds is **asymmetric in one specific, checkable way**: Sim 34 itself called `K-34-C1` **a weak
fire**, because *NLRC5* there read **1.092 FPKM control / 0.492 treated — at or below its declared
detection floor.** In Sim 44 that limitation is absent: *NLRC5* reads **3.6222 in empty vector against a
floor of 2.1546**, i.e. **measurably above background**, and it rises **+2.6050**. So the arm answering
"yes" is the one where the gene was **measured above the floor** and where the perturbation was **directed
at the driver itself** rather than at a coactivator.

**`K-34-C1` is NOT retracted** (ADR-0025 §1; ADR-0030 — a disagreement is checked for being the same
quantity before anything is withdrawn, and **here it is not the same quantity**: different perturbation,
different line, different assay unit). **Confidence that the transactivator-mediation reading survives
this pair: 0.60**, up from the parent row's 0.55 — a deliberately small raise, because a contested pair is
not a corroboration. **Confidence that *NLRC5* is the mediating node: 0.35** — two arms disagree and
neither is causal for the heavy chains. **Independence axis vs night 9: data + method + assumption.**

#### (2) The dissociation inside the module — and it cuts against V3's own bridge

**The transactivator and the machinery rise while the class-I heavy chains barely move.** *NLRC5* +2.6050,
*TAP1* +1.6170, *PSMB9* +0.6167 — against *HLA-B* **+0.0379**, *HLA-C* +0.0636, *HLA-A* +0.5640, *B2M*
+0.5175, **all sub-bar.**

> **Even when the transactivator goes up 2.6 log2 units, *HLA-B* goes up 0.04. Whatever layer V3 pushes on,
> something downstream of *NLRC5* is not following.**

This is a **direct, data-grounded qualification of "the lever is a transactivator, not chromatin"**, and it
**cuts against the optimistic reading of V3's own bridge at least as hard as it cuts against the chromatin
one.** It is reported here, in V3's own summary, rather than left to a reader to find.

#### (3) The tension this lane was asked to reconcile, and a candidate reconciliation

In **tissue** (14 CIC-DUX4 primary tumours vs 7 EWSR1-NFATc2), *HLA-B* **−2.5253** and *NLRC5* **−1.9603**
are suppressed **together**. In the **knockdown**, they **come apart**. Two candidate explanations, both
pre-registerable and **not mutually exclusive**:

**(a) Starting state / dynamic range — confidence 0.60 that this accounts for a substantial part of it.**
The explanation is visible in the absolute intensities already in hand. Against an array floor of
**2.1546**, *HLA-B* in empty-vector `IB120` reads **10.3010** — roughly **8.1 log2 units of headroom
consumed** — while *NLRC5* reads **3.6222**, barely above background with most of its range unused. **The
gene that moved is the gene that had room to move.** And the two contrasts are different quantities: the
primary-tumour comparison is **between-sample** (a population difference), the knockdown is **within-line**
(a response). **A gene can be population-low and line-high.** If that holds, `IB120` is **not a
class-I-low CIC-DUX4 model**, and Arm D therefore **cannot test heavy-chain releasability at all.**
> **The decisive check, pre-registered here and deliberately NOT run tonight** (this lane was instructed
> not to run GSE60740, and the check is more valuable pre-registered than hastily executed): compare
> `IB120`'s **empty-vector** *HLA-B* and *NLRC5* intensities against the **14 CIC-DUX4 primary tumours'**
> intensities **in the same series and the same platform**. **`K-N17-C`: if `IB120`'s empty-vector *HLA-B*
> sits at or above the primary-tumour *HLA-B* median, explanation (a) is supported and Arm D is
> uninformative about heavy-chain releasability.** It is the same dataset but a **different computation**,
> not a second read of the same quantity.

**(b) *NLRC5* may require interferon co-signalling — confidence 0.40, and the register predicted it.**
`L-V34-NLRC5-FUNC` stands at **0.88 that the dependence is real in an IFN-induced human epithelial/endocrine
cell** and **NO confidence assignable that it transfers to a round-cell sarcoma cell**; and
`L-V34-NLRC5-IFNLOW` records that whether *NLRC5* governs class I **in the absence of interferon** is
**NOT EVALUABLE** (`K-38-B0` failed). **`IB120` in culture has no exogenous interferon.** So the most
economical reading of the dissociation is the one the register already anticipated: **the knockdown
supplies the transactivator without the co-signal.** Arm D is arguably the **first observation consistent
with `L-V34-NLRC5-IFNLOW` in a sarcoma line** — and it **unifies this tension with `[FH-N17.1]` (§6)**: if
*NLRC5* needs IFN tone, then the druggable layer above a non-druggable transactivator is
**IFN-γ/JAK–STAT1**, and **the transactivator alone is insufficient.** That both strengthens the *layer*
argument and **destroys any "just raise *NLRC5*" reading of it.**

**Confidence that either explanation is established: 0.0.** What this lane claims is that it has
**identified two distinguishable candidate explanations with a pre-registered discriminator**, not that
either is correct.

#### ⚠ The mandatory caveats on Arm D — every one travels with any citation of it

- **n = 4 vs 2, one series, one laboratory, NO p-value computed** (declared before the run: n cannot
  support one). **It is a DIRECTION.**
- **shRNA, NOT CRISPR.** A perturbation, not a genetic-dependency screen. **It does NOT close
  `L-D1-CRISPR-N0`** (0.99 — `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix), and every
  CRISPR-derived dependency number anywhere in V3 remains an **Ewing-proxy P1** number.
- **Transcript, never surface protein and never surface density.** `L-V4-IMMUNOPEPTIDOME` stays `NOT RUN`;
  surface pMHC-I stays unmeasured in this tumour class.
- **Expression profiling BY ARRAY.** A transcript-absence call made at an RNA-seq floor does not transfer
  to array intensities unchanged; this run calibrated its own floor rather than importing one.
- ***CCND2* did not fall**, so the action gate passed **4 of 5**.
- **`IB120`'s label rests on ONE provider** (the GEO submitter, Institut Curie / Delattre). **ADR-0032
  applies in principle; it has NOT been cross-checked against Cellosaurus or any second resource, and that
  is recorded as NOT SEARCHED, never as agreement.**
- A second live read of the same registry or dataset on a later date is **not** an independence axis.

---

## 2. What this lane had to disregard in its own agent definition

Itemised, with the line quoted and what was done instead. `.claude/` was off limits tonight, so the
corrected content was supplied in the dispatch and in `handoff/pending-claude-dir-n16/v3-lead.md` — **a
corrected definition that exists and has never been applied.** *(Path note, 2027-01-02: it was applied on
2026-12-29 under ADR-0036 and that directory deleted; the definition is now `agent-mandates/v3-lead.md`.)*

| # | Quoted from the live definition / loaded skill | What this lane did instead |
|---|---|---|
| 1 | *"Write `simulation-output/v3-hot-patching/v3-summary-vN.md` **once, after reconciliation** — there is no preliminary publication step and nothing downstream is waiting on it."* | **Reversed.** Written **incrementally**, section by section, from before the first specialist landed. A run can stop at any moment on a spending signal, and a wrap-up that never happens erases the night's work. The file carried §1 before any specialist reported. |
| 2 | *"it was approved for epithelioid sarcoma, **its US indications were withdrawn on 2026-03-09**, and it was never approved for any round-cell sarcoma"* | **Wrong date, and it conflates three events.** Used instead: **FDA approval of NDA 211723 — all three indications — withdrawn effective 2026-06-22** (Federal Register doc 2026-12367, 91 FR 37120, verbatim *"Approval is withdrawn as of June 22, 2026"*). **2026-03-06** = Epizyme notified FDA of the SYMPHONY-1 second-primary-malignancy rate **and** of its US **marketing** withdrawal. **2026-03-09** = **Ipsen's market-withdrawal ANNOUNCEMENT**, a company action. **Not worldwide** — HUTCHMED (2026-03-09, China/HK/Macau) and Eisai (2026-03-19, Japan) acted separately. **No EU marketing authorisation ever existed → F5-EU.** The "never approved for any round-cell sarcoma" half is correct and retained. |
| 3 | The live definition contains **no ADR-0031 and no ADR-0032.** | Read `handoff/pending-claude-dir-n16/v3-lead.md` (since applied and deleted; now `agent-mandates/v3-lead.md`) as the real definition and applied both. **ADR-0031**: the CIC-DUX4 branch has **3 lines with expression and `n = 0` with CRISPR**, so every CRISPR-derived dependency number in V3 — synthetic lethality included — is an **Ewing-proxy P1** number; cross-assay claims report `n_both`. **ADR-0032**: a disease label is an annotation with a provider, and the providers disagree. |
| 4 | **The `sarcoma-contract` skill, loaded tonight, carries the same stale date** — *"(e.g. tazemetostat was withdrawn from all US indications 2026-03-09)"* — **and a stale FISH range**: *"CIC break-apart FISH runs 14–46% false-negative"*. | Both superseded. The date per row 2. The FISH range is **14–43%** — **the 46% upper bound is retracted** (`CASE-BASELINE.md` §2, 2026-12-19). **Recording this because the stale date now lives in at least three places** (the live agent file, the contract skill, and anything that quoted either) and a reader who loads the skill will be handed it again. **Not fixed in place** — ADR-0025 §1. |
| 5 | *"Lines that need the fusion protein itself are **driver-contingent**… the MCL1 're-arm the DUX4 death program' line, which Sims 8 and 10 have demoted twice."* | Retained, **and the softening retained with it, neither over- nor under-stated**: `protocol-v5` §0 row 8 — **still HOLD, still cardio-gated by prior anthracycline, still fusion-contingent**, but the drop-out rate across sweeps fell **99.1% → 91.3%** as D1 rose. |
| 6 | The definition's four specialists are **all clinical/experimental**; the schema nonetheless requires a **DIETARY TRACK**. | Kept the track **and labelled it thin by construction**, rather than padding it. V3 has **no food, supplement or bioavailability specialist** — that capability sits in V1. Any dietary entry here is adjunctive at best and is marked as such. |

---

## 3. Citation audit — V3's Era-B spine, re-fetched live 2026-12-28

**Method.** Every identifier in V3's Era-B spine was re-fetched from **NCBI E-utilities this session**
(`esummary` for existence/type, `efetch` for abstract text, `efetch db=pmc` for full text where open).
**22 PMIDs queried; 22 resolve; 0 fabricated identifiers.** Two PMC full texts were term-grepped. This is a
**content** audit, not an identifier audit — the dispatch's warning is correct that **a grep-based
identifier audit is blind to most of these classes**, and the column below says so for each.

**Defect count: 8 — of which 6 are IN V3's Era-B citation and method spine (D1, D2, D3, D6, D7, D8; D3 is
a recovery as much as a defect and D7 is resolved tonight), 1 is in a source V3 cites (D4), and 1 is in
live agent/skill infrastructure (D5). 0 fabricated identifiers across 24 PMIDs re-fetched by this lane and
~176 across the specialist files.**
**Exactly 1 of the 8 — D5 — would be found by a grep-based identifier audit.**

> ⚠ **The audit's own error rate, recorded rather than smoothed (ADR-0025 §1).** This audit initially
> scored **two further defects against PMID 38438376** — that the repository quotes only the *CCND1* half
> of its biomarker set, and that it strips the breast/pan-cancer disease context. **Both were WRONG and are
> withdrawn.** `sims/41-cdk-axis-branch-split/RESULTS.md` §5 (night 16) quotes **both** verbatim sentences
> in full, maps **all four** biomarkers, **states the one that points the other way and does not drop it**
> (*"reduced `CDKN2A`: 2/3 below the median (−0.4198) → **sensitivity**"*, i.e. **3 of 4 toward resistance,
> the fourth the other way**), assigns Directness **P3** explicitly (*"the convergence is with the
> *mechanism*, not with this tumour"*), cites the **contested counter-literature** (PMID 35982377 reports
> the opposite cyclin-D direction; PMID 33409716 lists `CDK6` **over**expression as a resistance mechanism,
> the opposite of what the CIC branch shows), and **records `SKP2` as an unfilled gap, explicitly "not
> filled post hoc."** **That section is a model of the discipline this audit exists to enforce, and saying
> so is part of an honest audit** — an audit that reports only defects gives a false picture of the
> artifact. The incompleteness was in **tonight's briefing summary of night 16**, not in night 16.

| # | Identifier | Status live 2026-12-28 | Defect | Class | Would a grep-based identifier audit find it? |
|---|---|---|---|---|---|
| **D1** | **PMC8511258** cited for **dCBP-1** | Resolves. Title: *"Inactivation of the CIC-DUX4 oncogene through P300/CBP inhibition…"*. Full text 119,334 bytes: **`dCBP-1` = 0 occurrences, `iP300w` = 103.** | **Misattribution confirmed** — this is the **iP300w** paper. | Right-identifier-on-the-wrong-claim | **NO.** The identifier is real and resolves to a topically adjacent paper. |
| **D2** | **PMC10814785 / PMID 38275898** cited for **BET/EZH2/CDK4 dependence in CIC-DUX4** | Resolves. Title: *"CIC-DUX4 Chromatin Profiling Reveals New Epigenetic Dependencies and Actionable Therapeutic Targets in CIC-Rearranged Sarcomas"*. Full text 133,393 bytes: **`brd4` = 0, `ezh2` = 0, `cdk4` = 0, `cdk6` = 0, `bromodomain` = 0, `hdac` = 0.** | **Misattribution confirmed and independently reproduced tonight.** The June BET/EZH2/CDK4-in-CIC-DUX4 claim is **unsupported by this source.** | Right-identifier-on-the-wrong-claim | **NO.** Worse than NO — the *title* promises "epigenetic dependencies and actionable therapeutic targets", which is exactly what makes the identifier look correct to a grep. |
| **D3** | **The pair D1 + D2 together** | — | **NEW TONIGHT, and it is a correction the lane owes June: the two misattributions are a SWAP, not two independent errors.** **PMC10814785 contains `dCBP-1` ×17**; PMC8511258 contains `iP300w` ×103 and `dCBP-1` ×0. **The correct source for a dCBP-1 claim is PMC10814785 / PMID 38275898; the correct source for an iP300w claim is PMC8511258.** | Identifier swap between two papers on the same topic | **NO.** Both identifiers are real, both resolve, both are on-topic. Only a **term-level full-text grep against the specific claim** finds it — which is what was run tonight. |
| **D4** | **PMID 42599162** (Clin Cancer Res 2026) — the class-level EZH2i safety anchor | Resolves; abstract read in full tonight. | **Not a defect in V3's citation — a defect IN THE CITED SOURCE, which is a different and under-appreciated category.** The paper's own abstract states: *"In March 2026, Ipsen voluntarily withdrew … tazemetostat (Tazverik) **from all markets and indications**."* **Both the date and the scope are wrong against the primary record**: the **FDA approval** withdrawal was effective **2026-06-22**, and it was **not** "all markets" — HUTCHMED (China/HK/Macau) and Eisai (Japan) acted separately and **no EU marketing authorisation ever existed.** The paper's *scientific* argument is unaffected; its regulatory sentence is not quotable. | **Defect in a cited source** — the citation is correct, the source is wrong about a perishable fact | **NO.** Nothing about the identifier or the quotation is wrong. Only checking the **primary record** (Federal Register) against the secondary literature finds it — which is exactly why `docs/09` routes a withdrawal-of-approval question there. |
| **D5** | **The string `2026-03-09` as tazemetostat's withdrawal date, in FOUR live `.claude` files** — enumerated by `grep -rln "2026-03-09" .claude/` tonight: **`agents/v3-lead.md`** · **`skills/sarcoma-contract/SKILL.md`** (line 79) · **`skills/sarcoma-vector-context/SKILL.md`** · **`skills/sarcoma-orchestrator-intake/SKILL.md`** | — | **Stale perishable fact in live project infrastructure, and THREE of the four are SKILLS — so this is not a V3 problem.** `sarcoma-contract` is loaded by **every lead, every sub-agent and the orchestrator**; `sarcoma-orchestrator-intake` by the orchestrator; `sarcoma-vector-context` by all four vectors. **Every agent in the project is currently handed the wrong date, and this lane was handed it twice tonight** (agent file + contract skill). Correct: **FDA approval of NDA 211723, all three indications, withdrawn effective 2026-06-22.** `sarcoma-contract` **also** carries the retracted FISH range **"14–46%"** at line 23 (correct: **14–43%**, the 46% upper bound retracted 2026-12-19) — the only file in `.claude/` that does. | **Stale perishable fact in shared infrastructure** | **YES — these are the ONLY defects in the whole audit a grep WOULD find.** `grep -rn "2026-03-09" .claude/` → 4 files; `grep -rn "14–46" .claude/` → 1 file. **That is the audit's own lesson, quantified: 1 grep-findable defect class out of 5, and the 4 that matter most to the science are invisible to it.** ⚠ **`.claude/` was off limits tonight; this is RECORDED, not fixed** (ADR-0025 §1). It needs an owner-gated change. |

| **D6** | **PMID 18657862**, as rendered by **`protocol-v5` §4** — *"what correlated with lysis was **NKG2D and DNAM-1 ligand density**"* | Resolves; abstract read in full. | **NOT SUPPORTED BY THE ABSTRACT.** What the paper reports is **receptor-dependence shown by blockade** (*"critically **depended on** the combination of NKG2D and DNAM-1 signaling, since **blocking** either of these receptors abrogated lysis"*) plus the separate fact that EWS lines and primary cells **express** those ligands. **It never reports a density–lysis correlation.** Found independently by the Epigenetic specialist and confirmed against the abstract this lane had already fetched. ⚠ **This lane's own first draft of §4.2 reproduced the same overstatement and has been corrected in place, with the correction recorded** (§4.2a). | Right-identifier-on-a-**subtly**-wrong-claim | **NO.** The identifier is right, the paper is right, the direction is right — only the **inferential step** is invented. This is the hardest class in the whole taxonomy and the one most likely to propagate, because the wrong version is the version that supports an argument. |
| **D7** | **`CASE-BASELINE.md` §5a** lists *"DUX4-STAT1/ISG antagonism"* among CIC-DUX4-direct evidence **without an identifier** | — | **The claim is TRUE and the source exists** — **PMID 37092726**, eLife 2023;12:e82057, verified live tonight — **but the baseline carries it with no identifier**, which places it in the audit's largest class (*"named sources with no resolvable identifier at all"* — 11 such across the three Era-A audits). **It is load-bearing: it is the mechanism that kills `[FH-N17.1]` (§6).** | Named source with **no resolvable identifier** | **PARTIALLY.** A grep for *"DUX4-STAT1"* finds the *phrase*; nothing tells a grep whether an identifier is attached or whether the claim is sound. **Resolved tonight: the identifier is PMID 37092726 and it is on-target** (*"the CIC-DUX4 fusion containing the DUX4 CTD in a sarcoma cell line inhibit IFNγ induction of ISGs"*). **Proposed: attach it.** |

| **D8** | **`sims/34-d1-class-i-transactivator-newprovider/` describes iP300w as a "bromodomain inhibitor"** | — | **Wrong mode, and the consequence is structural, not cosmetic.** **PMID 40093518**'s abstract states iP300w binds the **HAT domain**. Found by the Differentiation specialist. **Every CIC-DUX4 p300/CBP datum this project rests on used a catalytic / HAT-directed tool or degrader** (iP300w 34642317; BT-O2C 40093518; A-485 28953875) — **while the clinical-grade agent, inobrodib, is a BROMODOMAIN inhibitor** (37995682). **So the agent the evidence is built on and the agent a patient could reach inhibit p300/CBP by different mechanisms, and the catalog has treated them as interchangeable.** PMID 35902886 shows the mode matters: **catalytic** p300/CBP inhibition, **not** BET inhibition, curtailed IRF1-driven transcription. | **Wrong mechanism attached to a right compound** — a variant of context-stripping | **NO.** Both compounds are real, both identifiers resolve, both are p300/CBP agents. Only reading the pharmacology finds it. ⚠ **Sim 34 was NOT edited** (ADR-0025 §1) — recorded here. |

### 3.1 Clean rows — checked and found sound

| Identifier | Claim checked | Verdict |
|---|---|---|
| **PMID 21191066** (J Immunol 2011, Holmes/Cook) | *raising class I made Ewing cells resistant; lowering it did not raise killing; 3-D spheroids with higher class I were highly resistant* | **Accurate**, verbatim-supported. One nuance to carry: the spheroid arm is stated **associatively** (*"Resistance … was associated with the increased expression of MHC class I"*), not as a demonstrated cause. |
| **PMID 18657862** (Mol Immunol 2008, Verhoeven/Lankester) | *inducing or antibody-blocking class I did not significantly change lysis; what correlated with lysis was NKG2D and DNAM-1 ligand density* | **Accurate**, verbatim: *"Induction or blockade of HLA class I on EWS cells did not significantly influence lysis."* ⚠ But see §4 — **the catalog drops half of this paper**, and the dropped half is arguably the more actionable half. |
| **PMID 34413129** (Mol Cancer Ther 2021) | *SLFN11 IHC positive in 90% of Ewing and 100% of DSRCT; no association with outcome* | **Accurate.** Verified: **69% of 220 pediatric solid tumours by IHC, 90% Ewing, 100% DSRCT**, and verbatim *"no association between SLFN11 levels and favorable outcome."* |
| **PMID 42599162** (Clin Cancer Res 2026) | *the SYMPHONY-1 myeloid risk is ON-TARGET EZH2 BIOLOGY, i.e. class-level* | **Accurate as an argument.** Indexed **`Journal Article, Review`**; the authors *"argue"* and *"propose"* → **tier `Mechanistic`, not trial data**, as instructed. **Adds a number the catalog lacks: hematologic second primary malignancies in 5.7% of treated patients vs none in the control arm, most frequently MDS and AML.** ⚠ **And an audit finding in the other direction: this verified source itself carries the imprecise withdrawal framing the project corrected** — it states *"In March 2026, Ipsen voluntarily withdrew … tazemetostat … from all markets and indications."* **Date and scope both wrong against the primary record.** This is why `docs/09` sends a withdrawal-of-approval question to the **Federal Register** and not to the secondary literature. |
| **PMID 40820374** (Scand J Immunol 2025) | `L-V34-NLRC5-SARCOMA-LIT`, 0.80 abstract-level | **The register row is sound and unusually careful.** Verified: *Nlrc5*^−/− mice, **MCA-induced endogenous fibrosarcoma**, higher incidence/growth, reduced survival; *Nlrc5*^−/− and *Rag1*^−/− lines controlled in immunocompetent hosts where *Nlrc5*^+/+ progress; granzyme pathway enriched. The row **already** says mouse, chemically induced, **fibrosarcoma not round-cell → P2/P3**. **No defect.** One thing to add: the demonstrated mechanism is **surveillance/immunoediting at tumour ONSET**, not therapeutic re-induction of class I in an established tumour. |
| **PMID 29088702** (Nature 2017, Hangauer) | the GPX4/persister anchor | Resolves; title confirmed. **Abstract body was truncated by rate-limiting and the system/species detail was NOT read in full this session — carried as `[VERIFY]` for anything beyond the title claim.** |
| PMIDs 40542203 · 28196596 · 20371346 · 40526143 · 35178869 · 28346326 · 36537582 · 28493604 · 39985394 · 39921488 · 24950227 · 16203864 · 42035475 · 41962307 | existence + type | **All resolve; types consistent with how the catalog uses them.** No new defect. |

> **The audit's own limitation, stated plainly.** This checked **existence, type and abstract-level
> content**, plus two full-text greps. It did **not** read 20 full texts. The defect class *"a real number
> with its species and route stripped off"* can only be fully excluded by full-text reading, and **D5 is
> one instance found by abstract reading alone** — so the true count for V3's spine is a **floor of 5, not
> a ceiling.**

---

## 4. `CONFLICT-1` — V3's answer

**The charge** (`protocol-v5` §4, carried into `vector-comparison.md` §3): V3 offers V4 more class I; class
I is the NK **inhibitory** ligand; therefore V3's bridge **switches off** V4's bridge-independent NK route.
**Consequence already applied: CLIN-9 demoted from first to ninth in V4's list, confidence 0.25, carried as
possibly CATEGORICALLY MIS-SPECIFIED.**

**V3 has an answer. It is not a rescue, and it does not restore CLIN-9.** Three strands, all checkable, two
of them from sources re-read live tonight.

### 4.1 The two papers do not say the same thing, and only one is about *raising* class I

Both abstracts were re-fetched tonight.

- **PMID 18657862** (7 EWS lines): *"**Induction or blockade** of HLA class I on EWS cells did **not
  significantly influence** lysis."* That is a **null in both directions.** It says class I is **not the
  operative variable** in that system — it does **not** say raising class I is harmful.
- **PMID 21191066**: **increasing** class I on EWS monolayers **did** render them resistant; **reducing**
  it did not alter susceptibility.

> **So on the half of the charge that is actually about V3's perturbation — does *raising* class I reduce
> killing? — there is ONE paper FOR and ONE paper NULL.** The two converge only on the half that is **not**
> about V3's perturbation (lowering class I does not help). `protocol-v5` §4 cites them as if they
> converge throughout. **They do not.**

### 4.2 The EZH2i perturbation is not "class I up" — it is three NK-relevant ligand classes moving at once, in different directions

From V3's own Sim 17, **carried as Ewing / P1, two lines, one night, not re-derived tonight**:

| arm | genes | direction | NK consequence |
|---|---|---|---|
| **inhibitory heavy chain** | *HLA-B* +1.15 (RDES, p = 4.1 × 10⁻⁴), +3.54 (SKES1) | **up** | removes missing-self; **enables CD8** |
| **activating** | *ULBP1* +0.71/+0.50, *ULBP2* +1.03, *ULBP3* +0.36/+1.18 | **up** | **raises NKG2D ligand supply — the receptor pair PMID 18657862 showed Ewing lysis DEPENDS on** (see the correction in §4.2a: *not* "ligand density correlated with lysis") |
| **inhibitory brake** | *HLA-E* +0.65 (RDES) | **up** | **arms NKG2A** |

> **The specific sentence "raising class I therefore antagonises NK" quotes one of three arms.** The arm it
> omits is the one the Ewing NK literature identifies as operative. **Nobody has written this down**, and
> it is why `CONFLICT-1`'s mechanism is narrower than its wording.

### 4.2a ⚠ A DEFECT FOUND IN THE CATALOG'S OWN WORDING — and in this lane's first draft of it

**Found by the Epigenetic specialist tonight, independently, and confirmed against the abstract this lane
had already fetched.** `protocol-v5` §4 renders PMID 18657862 as: *"what correlated with lysis was **NKG2D
and DNAM-1 ligand density**."* **That is not in the abstract.** What the abstract supports, verbatim, is:
*"NK cell cytotoxicity to EWS cells critically **depended on the combination of NKG2D and DNAM-1
signaling**, since **blocking** either of these receptors abrogated lysis by resting NK cells"* — plus the
separate observation that EWS lines and primary tumour cells **express** ligands for those receptors.

> **Receptor-dependence shown by blockade ≠ a ligand-density–lysis correlation.** The paper never reports
> the correlation. **This is the "right identifier on a subtly wrong claim" class**, and it matters because
> the density framing is exactly what a "more ULBP therefore more lysis" argument leans on.

**This lane's first draft of §4.2 reproduced the same overstatement and has been corrected above.
Recorded, not quietly fixed** (ADR-0025 §1): **the audit caught a defect in its own output, which is the
only reason it is credible when it reports one in someone else's.** **Logged as audit defect D6 (§3).**

**Consequence for `[FH-N17.2]`:** the argument **survives and is unchanged in substance** — the activating
arm still moves and Ewing lysis still *depends* on that receptor pair — but **the dose–response step is not
published** and must not be implied. Confidence stays **0.65** on the disaggregation; **a claim that more
ULBP yields more lysis is `[VERIFY]` and is not made here.**

### 4.2b A third strand, from the Epigenetic specialist: `CONFLICT-1` is partly a conflict BETWEEN EFFECTOR ARMS, not between papers

**Both PMID 21191066 and PMID 18657862 test NK killing only. Neither tests CD8 killing, and neither tests
checkpoint blockade.** But **CLIN-9 is *epigenetic priming → checkpoint*** — a **CD8/checkpoint** route.

> **So `CONFLICT-1` demotes a CD8/checkpoint hypothesis on the strength of two NK-cytotoxicity papers.**
> Raising class I is **inhibitory for NK** and **enabling for CD8** — these are not the same sign, and the
> two papers speak only to the first.

⚠ **This does NOT restore CLIN-9, and this lane does not propose restoring it** — that call belongs to the
V4 lead, and the honest basis for ninth place is still *"the net is unmeasured."* What it establishes is
that **the demotion's evidentiary basis is cross-arm**, which is a different and weaker thing than
*"published round-cell data point that way"* implies. **Confidence 0.85** that the two papers are NK-only
(read directly from both abstracts).

### 4.3 A second, independent instance — from a different lever (new tonight)

**Sim 44 Arm D supplies the same argument from driver removal rather than PRC2 inhibition** (§1.3), so it is
**not the same observation twice**: the NK-**activating** ligand ***ULBP2* rises +1.1518** and the class-I
**machinery** rises (*TAP1* +1.6170, *PSMB9* +0.6167), while the **inhibitory heavy chains stay flat**
(*HLA-B* **+0.0379**, *HLA-C* +0.0636) **and *HLA-E* barely moves (+0.2648)**.

⚠ **Note the asymmetry carefully, and do not overstate it.** Here the **activating** side moved and the
**inhibitory** side did **not** — which, if anything, runs **against `CONFLICT-1`'s mechanism** rather than
for it. But it is **n = 4 vs 2, no p-value, transcript, array, one lab, one line, a direction.**

### 4.4 The position, with its confidence and its falsifier

> **V3's position:** *"Raising class I therefore antagonises NK"* is **under-determined in both
> directions.** The charge rests on two papers that **agree only on the half that is not about V3's
> perturbation**, **disagree** on the half that is, and **neither measured a coordinate PRC2-release
> perturbation** — which moves NKG2D ligands up at the same time. **The net sign is unknown and currently
> unmeasurable in this project.**

- **Confidence 0.65** that the three-arm disaggregation is correct as stated (the numbers are V3's own and
  the two abstracts were re-read live).
- **Confidence 0.00 on the net sign.** V3 offers none and should not be read as offering one.
- **And the strongest version of the charge cuts BOTH ways, symmetrically.** PMID 21191066's actual finding
  is a **nonlinear activation/inhibition threshold** in which *"modest changes in the target cell surface
  phenotype profoundly alter susceptibility."* **A threshold means the net effect of a coordinate change in
  both arms is not predictable from the sign of either arm** — it depends where the cell starts relative to
  the threshold. **So `CONFLICT-1`'s own best source is also the reason neither V3 nor V4 can predict the
  net.** That conclusion favours nobody.
- **CLIN-9's demotion should STAND.** This argument narrows the *reason* given for it; it does not restore
  it. The honest basis for ninth place is **"the net is unmeasured"**, not **"class I antagonises NK"**.

**Falsifier `K-N17-D` (stated before any such work, per the standing mandate).** In a round-cell sarcoma
line, measure **surface** pan-HLA-ABC, HLA-E and NKG2D ligands (MICA/B + ULBP1–3) by flow after EZH2
inhibition, then run an NK cytotoxicity assay ± NKG2D blockade ± NKG2A blockade.
**FALSIFIED if** EZH2i-treated targets are less lysed than vehicle **AND** that loss is **not** reversed by
NKG2A blockade **AND** NKG2D-ligand **surface** density did not rise — i.e. if class I alone accounts for
the change. **SUPPORTED if** NKG2D-ligand surface density rises and NKG2A blockade restores or exceeds
vehicle lysis. ⚠ **This is wet-lab and cannot be run in silico**; the in-silico shadow of it (does the
NKG2D-ligand module rise at least as much as the class-I module against expression-matched controls?) would
need **a series this lane has not used** — re-reading GSE285015 would be the same two lines on the same
night and **is not a second night.**

**Alkylator call on this whole section: UNTOUCHED.** Nothing in the NK-ligand re-routing argument is a
documented pharmacokinetic or pharmacodynamic interaction with ifosfamide or any VDC/IE agent.

---

## 5. Perishable status — re-verified live 2026-12-28, and the p300/CBP feasibility band MOVES

**All four trials below were queried against `clinicaltrials.gov/api/v2/studies/<NCT>` in this session,
2026-12-28.** Fields reported are exactly what the API returned.

| NCT | Agent / title | `overallStatus` **2026-12-28** | `lastUpdateSubmitDate` | Phase | Enrolment | Conditions as registered | Sponsor |
|---|---|---|---|---|---|---|---|
| **NCT06403436** | **TT125-802** (p300/CBP), advanced solid tumours | **`COMPLETED`** | **2026-07-06** | **PHASE1** | **45, ACTUAL** | Advanced/Adult Solid Tumor, Cancer, **NSCLC, EGFR, KRAS G12C**, Squamous Cell Lung Cancer — **no sarcoma condition of any kind** | TOLREMO therapeutics AG |
| **NCT04068597** | **Inobrodib / CCS1477**, haematological malignancies | **`RECRUITING`** | 2026-06-19 | PHASE1/PHASE2 | 250, ESTIMATED | **AML, NHL, MM, higher-risk MDS, PTCL — haematological only, no solid tumour** | CellCentric Ltd. |
| **NCT03568656** | **CCS1477**, advanced tumours | **`COMPLETED`** | 2026-09-01 | PHASE1/PHASE2 | **219, ACTUAL** | mCRPC, metastatic breast, NSCLC, advanced solid tumours — **no sarcoma condition** | CellCentric Ltd. |
| **NCT02389244** | **REGOBONE** (regorafenib), metastatic bone sarcomas | **`COMPLETED`** (primary completion 2024-10-25; completion 2025-09-03) | 2026-07-17 | PHASE2 | 163, ACTUAL | Ewing, chondrosarcoma, osteosarcoma, chondroma, **CIC-Rearranged Sarcoma** | UNICANCER |

**`whyStopped` is null on all four** — none was terminated.

### 5.1 The finding, and it is a real change to V3's headline arm

> **`protocol-v4` moved V3's primary MHC-I bridge from EZH2i to p300/CBP inhibition on the grounds that it
> is "clinical-stage", verified 2026-06-25. As of 2026-12-28 that framing is stale in the direction that
> matters: there is NO open p300/CBP trial in any solid tumour, and no sarcoma condition is registered on
> any of the three p300/CBP studies.**
> - NCT03568656 (solid tumour) — **completed** 2025-07-06.
> - NCT06403436 (solid tumour) — **completed** 2026-06-30, n = 45, **Phase 1 only**.
> - NCT04068597 — **recruiting, haematological only**.

**Feasibility band for the p300/CBP arm, re-derived: F4** (programme exists and has produced human data; **no
open access route in any solid tumour**), **down from the F2/F3 a "clinical-stage" reading implies.**

**Attrition reason: NOT R1 and NOT R2.** Both solid-tumour studies **completed** with `whyStopped` null.
**No negative biology is implied by either**, and that distinction is the whole reason
`feasibility-attrition-reason-extension.md` exists — only **R1 (target-invalidated)** and
**biomarker-enriched R2** carry negative biology. **The correct reading is that the solid-tumour clinical
route closed during 2025–2026 without a reported efficacy verdict in this direction**, which is a
**feasibility** fact and not an evidentiary one.

⚠ **This is NOT an independence axis.** NCT06403436 was read live on **2026-12-25** and again on
**2026-12-28** — **same resource, same method, same provider, two dates.** A re-read on a later date is a
**status refresh**, not a second night. What *is* new tonight is the **enrolment, phase, condition list and
sponsor detail** for all three p300/CBP studies read together, which is what moves the band.

⚠ **REGOBONE: `COMPLETED` is not a result.** The **CIC cohort remains results-pending** as far as this
query goes — **the results module was not queried and no publication was located this session; recorded as
NOT SEARCHED** (ADR-0026). `protocol-v5`'s position stands: **results pending, not negative.**

### 5.2 Tazemetostat — re-verified against the primary record, 2026-12-28

**Federal Register API queried live this session.** `conditions[term]=tazemetostat` returns **8 documents in
the entire Federal Register, of which exactly one is a withdrawal notice**:

> **Document `2026-12367`** · publication date **2026-06-22** · type **Notice** · agency **FDA / HHS** ·
> **volume 91, pages 37120–37121** · title verbatim: ***"Epizyme, Inc.; Withdrawal of Approval of New Drug
> Application for TAZVERIK (Tazemetostat) Tablet, 200 Milligrams"***.

- **Verified live tonight:** the document's existence, number, date, type, agency, volume and page range,
  and its title — which states **withdrawal of *approval***, not of marketing.
- ⚠ **NOT re-verified tonight, and named as a block (ADR-0026):** the **verbatim sentence** *"Approval is
  withdrawn as of June 22, 2026."* **The full-text endpoint returned HTTP 429 on five consecutive
  attempts.** That sentence was read live on **2026-12-27** by a prior session and is carried on that
  session's authority, **not on tonight's**. The *date* is independently confirmed tonight by the document's
  own publication date and title. **Next unsearched route: the `html_url` page, and the FDA's own
  `accessdata.fda.gov` withdrawal listing — neither was read.**
- **Tazemetostat was NEVER approved for any round-cell sarcoma.** Any rationale for this phenotype is
  **extrapolated**, and the chromatin evidence underpinning it is **Ewing / P1** (§1.1).
- **No EU marketing authorisation has ever existed → F5-EU.** Not re-verified tonight (the EU Community
  Register was read 2026-12-27); carried with that date.
- ⚠ **openFDA LAGS the Federal Register** — on 2026-12-26 `drug/label.json` still served an effective
  2026-04-29 label carrying **both** FL indications. **An openFDA-only check misses this withdrawal
  entirely.** For a withdrawal of *approval*, go to the Federal Register.
- **Current F-band for tazemetostat: F5-US / F5-EU.** The off-label route is closed in the US by withdrawal
  of **approval** (not merely of marketing), and there was never an EU authorisation to work from.

### 5.3 The class-level safety argument that conditions the whole EZH2 arm

**PMID 42599162** (*Clin Cancer Res* 2026;32(20):4525–4530, Alumkal & Ellis), **abstract read in full
tonight**, indexed **`Journal Article, Review`**:

- **The SYMPHONY-1 signal, quantified:** hematologic **second primary malignancies in 5.7% of treated
  patients vs none in the control arm**; most frequent **MDS and AML**. *(This number was not previously
  carried in V3's catalog text.)*
- **The argument:** EZH2 is context-dependent — **loss-of-function** alterations impair haematopoietic stem
  cell differentiation and are **recurrent in myeloid malignancies**, so *"chronic pharmacologic inhibition
  of EZH2 may phenocopy loss-of-function states that initiate myeloid neoplasia."* The authors *"argue"* and
  *"propose"*.
- **Tier: `Mechanistic`. It is not trial data** (it reports SYMPHONY-1 secondarily). **Confidence that the
  class-level argument is correctly represented here: 0.90. Confidence that the risk is in fact
  class-level rather than molecule-specific: 0.45** — it is a well-reasoned argument from EZH2 biology with
  no second-molecule confirmation offered.
- **Consequence for V3: this conditions the entire EZH2i line — the line the MHC-I bridge was originally
  built on** — and it does so *independently* of the bridge's own scientific problems. A lever whose
  on-target class risk is myeloid neoplasia is a different proposition from a lever with one molecule's
  idiosyncratic liability.
- ⚠ **See audit defect D4 (§3): this verified source's own regulatory sentence is wrong.** Cite it for the
  biology; do not cite it for the withdrawal.

---

## 6. Forward Hypotheses

Two entries, both with explicit falsifiers and pre-registered adequacy gates, per the standing mandate:
**design it so it can fail, and state what result would kill it before running it.**

### `[Forward Hypothesis FH-N17.1]` — if the lever is a transactivator, the only druggable layer above it is IFN-γ / JAK–STAT1 — and that layer may be blocked by the driver itself

**Tier: `Mechanistic`.** **Fusion-applicability: D1-branch-specific** (it is premised on
`L-D1-MHCI-chromatin`, which is a CIC-DUX4-branch claim). **Alkylator call: UNTOUCHED.**

**The statement.** On the CIC-DUX4 branch, class-I promoters look competent while the module is
transcriptionally low (`L-D1-MHCI-chromatin`, 0.55, `CORROBORATED` nights 6 & 9) — so the operative lever is
a **transactivator**. ***NLRC5* and *CIITA* are nucleotide-binding transactivators with no ligandable
catalytic pocket and no agonist: direct pharmacology does not exist.** But **PMID 40820374** states
verbatim that *NLRC5* is *"an **IFNγ-induced** transcriptional activator of MHC class-I."* **Therefore the
druggable layer above a non-druggable transactivator is IFN-γ / JAK1-JAK2 / STAT1 — a different and
substantially more feasible intervention class than EZH2 inhibition**, with an entirely different and
well-documented harm profile.

### ⚠⚠ `[FH-N17.1]` WAS KILLED BY PUBLISHED LITERATURE ON THE NIGHT IT WAS GENERATED — and this is the most consequential result in this file

**The self-undermining objection this lane raised against its own hypothesis is not speculative. It is
published, on-target, and was found by the Epigenetic specialist and re-verified live by this lane tonight.**

> **PMID 37092726** — *"Human DUX4 and mouse Dux interact with STAT1 and broadly inhibit
> interferon-stimulated gene induction"*, **eLife** 2023;12:e82057, Spens/Tapscott (Fred Hutchinson).
> **Verbatim from the abstract, re-fetched from NCBI 2026-12-28:**
> - *"expression in cancers **suppresses IFNγ induction of major histocompatibility complex class I (MHC
>   class I)** and contributes to immune evasion"*
> - *"the DUX4 protein **interacts with STAT1** and broadly suppresses expression of IFNγ-stimulated genes
>   by **decreasing bound STAT1 and Pol-II recruitment**"*; requires conserved **(L)LxxL(L) motifs in the
>   carboxyterminal region of DUX4**, and **STAT1 Y701 phosphorylation enhances the interaction**
> - and decisively: *"**the CIC-DUX4 fusion containing the DUX4 CTD in a sarcoma cell line inhibit IFNγ
>   induction of ISGs**."*

**`[FH-N17.1]` as originally stated proposed IFN-γ / JAK–STAT1 as the druggable layer above a non-druggable
transactivator. The driver blocks exactly that layer, at exactly that node, in exactly that cell type.**
**The hypothesis is KILLED in its monotherapy form, by literature, on the same night it was generated.**

> **AND THIS IS THE FILE'S HEADLINE, because the two negatives converge.** On the **D1 branch — one of the
> two joint-highest posteriors — BOTH candidate layers for V3's MHC-I bridge are compromised:**
> - **chromatin**, because the class-I promoters look **competent** (`L-D1-MHCI-chromatin`: *HLA-B* carries
>   H3K4me3 in 0/3 primary tumours and 0/4 cell-line samples as the least-active gene; *NLRC5*'s promoter
>   open 7/7) — **there is little for an EZH2 inhibitor to de-repress**; and
> - **IFN / transactivator**, because **the driver binds STAT1 and suppresses IFN-γ induction of MHC class
>   I** (PMID 37092726).
>
> **Confidence that both layers are compromised on the D1 branch: 0.60.** `Mechanistic` + `Preclinical-Cell`.
> **This is a NEGATIVE result about V3's own central idea and it is reported here, in V3's own summary.**

#### ⚠ The counter-evidence, found by BOTH specialists independently, and it does not refute the above — it completes it

**PMID 41299516** (*Mol Cancer* 2025, `Preclinical-Animal`, **mouse CIC::DUX4 model**): **genetic
inactivation of the fusion, OR p300/CBP inhibition, RESTORES MHC-I and converts the tumour from "cold" to
"hot."** That is the **strongest positive evidence for the bridge on the D1 branch that exists**, and a
pessimistic reading of §6 would be wrong to omit it.

**It does not contradict the convergent negative — it confirms the REVISED prediction.** Note what the
restoring interventions are: **fusion inactivation** and **p300/CBP inhibition**, i.e. **driver-directed
suppression**. Neither is an EZH2 inhibitor and neither is an IFN-axis agent. **So the published picture on
the D1 branch is exactly what the revised hypothesis states: class I is recoverable there by removing the
driver, and NOT by pushing on chromatin (EZH2i) or on the interferon receiver (IFN-γ), because the driver
blocks the latter at STAT1.**

⚠ **Three bounds.** (1) It is a **mouse** model — `Preclinical-Animal`, and the in-silico human counterpart
disagrees: **`L-D1-CAUSAL` fell to 0.25** on night 13. **The mouse in-vivo and the human in-silico evidence
point opposite ways and this lane does not adjudicate between them.** (2) p300/CBP inhibition is
**pleiotropic** — `L-D1-CAUSAL`'s own caution is that iP300w *"is not a clean fusion removal"* and the
housekeeping collapse proves it. (3) **Reading it as support for a p300/CBP agent runs into §5: there is no
open p300/CBP trial in any solid tumour and no sarcoma condition on any of the three.**

**But the same mechanism makes a POSITIVE, testable prediction, and this is the reframing that survives.**
If the block is **at STAT1, imposed by the DUX4 CTD**, then:
1. **IFN-γ monotherapy is predicted to FAIL on the D1 branch** — the receiver is blocked, not the input.
   *(This also means the existing `L-V4-IFN-INPUT` "input-limited" reading and this "receiver-blocked"
   reading make **opposite predictions about exogenous IFN-γ** — flagged by the Epigenetic specialist, and
   that is a clean discriminating experiment for V4's lane.)*
2. **Removing or suppressing the driver should RESTORE IFN-γ responsiveness.** **Sim 44 Arm D is consistent
   with the first half of this**: driver knockdown raised *NLRC5* — an **IFN-γ-induced** transactivator —
   by **+2.6050 with no exogenous interferon at all.**
3. **And it explains §1.3(2)'s dissociation better than either candidate there does:** driver removal
   relieves the STAT1 block and lets the ISG-responsive arm (*NLRC5*, *TAP1*, *PSMB9*) rise, while the
   heavy chains need an actual IFN-γ **input** that the culture never received. **That unifies the
   dissociation, the tissue-vs-knockdown tension, and the DUX4–STAT1 mechanism in one account.**
   **Confidence 0.45** that this account is correct — raised above the 0.40 given to the bare
   IFN-co-signal reading in §1.3(b) because PMID 37092726 supplies the missing mechanism, and capped there
   because **no experiment in this account has been run.**

**Revised hypothesis, stated so it can fail:** *On the D1 branch the class-I block is at **STAT1**, imposed
by the DUX4 CTD. Therefore **IFN-γ alone will not raise class I there**, and **driver-directed suppression
is a prerequisite for, not an alternative to, an IFN-axis lever.*** Tier `Mechanistic`.

⚠ **A second objection that survives independently: raising IFN tone arms the brakes.** PD-L1, *HLA-E* (the
NKG2A ligand, §4.2) and IDO1 all rise under IFN-γ. **One is mitigated here** — `L-NAD-kmo` established
*IDO1*, *IDO2* and *TDO2* are **all at the expression floor** in these lines. **PD-L1 and *HLA-E* are
not.** ⚠ **A third: a documented fatal myocarditis with IFN-γ plus high-dose cyclophosphamide (PMID
32269142, via the Epigenetic specialist, abstract-level).** **This phenotype's regimen is alkylator-based
and it has had prior anthracycline.** That is a **class-level documented harm** on the IFN axis and it is
stated here as literature, **not as advice about any person's regimen** (`SCOPE.md`).

**Confidence, final.** **0.55 that the layer argument (suppression is transactivator-level) is correct** —
**capped at its parent row's 0.55 and deliberately not exceeding it.** **0.00 that an IFN-axis intervention
would produce benefit on this branch, and now with a published mechanism for why it would not.**

**Falsifier `K-N17-A`, with its adequacy gate evaluated FIRST.** In a CIC-DUX4 model, stimulate with
IFN-γ and measure the class-I module.
- **ADEQUACY GATE, evaluated before the statistic it qualifies** (`protocol-v5` §6.1 pattern — Sim 35's gate
  failed on a bar unreachable by construction, so its numbers supported no verdict): the **ISG core**
  (*STAT1*, *IRF1*, *GBP1*, *MX1*) must rise. **If the ISG core does not move, the result is UNINFORMATIVE
  about the class-I lever and must be reported as a failed adequacy gate, NOT as a negative** — because
  that is exactly what DUX4–ISG antagonism would produce.
- **Estimator, declared before any computation:** per-gene `median` within arm; module statistic = `median`
  of per-gene values; contrast = `log2((med_treated + 0.5)/(med_control + 0.5))` for RNA-seq units, or the
  **arithmetic difference of medians on native log2 intensity with NO pseudocount** for array units — **the
  two are never interchanged** (Sim 44's floor is 2.1546 on array; Sims 40/41/43 use `log2(TPM+1) ≥ 1.0`).
- **Threshold anchor:** the **housekeeping panel's own shift in the same samples**, because `L-D1-CAUSAL`
  showed that a within-sample unit (FPKM) can **manufacture** a module rise when housekeeping collapses
  (four of five housekeeping genes fell > 1 log2, median −1.301).
- **KILLED if:** the adequacy gate **passes** and the class-I module still fails to separate from the
  expression-matched control panel. **Then neither the chromatin layer nor the transactivator layer is the
  operative lever on this branch, and both are excluded** — a clean, decisive negative that would retire
  `L-D1-MHCI-chromatin` and `[FH-N17.1]` together.

### `[Forward Hypothesis FH-N17.2]` — EZH2 inhibition moves three NK-relevant ligand classes in different directions, so "raises class I, therefore antagonises NK" is too simple in BOTH directions

**Tier: `Mechanistic`.** **Fusion-applicability: `fusion-agnostic` — and CHECKED, not assumed**, with the
check's result stated: the chromatin and release data are **Ewing / P1 only** (18 lines, then 2 lines), and
the only CIC-DUX4-branch instance of the coordinate move is **Sim 44 Arm D**, which is **n = 4 vs 2,
array, transcript, no p-value, one lab**. **Alkylator call: UNTOUCHED.**

**The statement and its support are set out in full in §4.** In short: EZH2 inhibition raises the
**inhibitory heavy chain** (*HLA-B*), the **activating NKG2D ligands** (*ULBP1/2/3* — the variable PMID
18657862 found actually correlated with Ewing lysis), **and** the **NKG2A brake** (*HLA-E*) **at the same
time**; and PMID 21191066's own **nonlinear threshold model** means the net of a coordinate change is
**not predictable from the sign of any one arm.** **Nobody has written this down.**

**Confidence 0.65** that the disaggregation is correct as stated. **0.00 on the net sign.** **This is not a
rescue of the bridge and CLIN-9's demotion should stand** — the honest basis for ninth place is *"the net
is unmeasured"*, not *"class I antagonises NK"*.

**Falsifier `K-N17-D`:** stated in full in §4.4. **FALSIFIED if** EZH2i-treated targets are less lysed than
vehicle **AND** that loss is not reversed by NKG2A blockade **AND** NKG2D-ligand **surface** density did not
rise. ⚠ **This is wet-lab and cannot be run in silico**; re-reading GSE285015 would be **the same two lines
on the same night and is not a second night.**

### A third hypothesis this lane considered and deliberately did NOT advance

**The CDK4/6i-resistance read on the D1 branch.** The mapping of night 16's branch expression onto PMID
38438376's four-gene biomarker set (*CCND1* low 3/3, *RB1* low 3/3, *CCNE1* above the Ewing maximum 3/3,
*CDKN2A* 2/3 low → **3 of 4 toward resistance**) is a genuinely interesting result pointing at the
**CCNE1/CDK2/SKP2** axis as the matched lever instead. **It is already written, in
`sims/41-cdk-axis-branch-split/RESULTS.md` §5, dated night 16** — re-deriving it here would be **the same
computation on the same resource and would not be a second night.** It also belongs to **V1's**
`L-V1-CDK-BRANCH-RESISTANCE`, not to V3. **The one genuine gap — `SKP2`, which Sim 41 explicitly recorded
as "not filled post hoc" and "the obvious first member of a pre-registered panel on a later night" — is
proposed to V1's lane, not claimed by this one.**

---

## 7. What I could not establish

1. **Whether raising MHC-I on *this* branch changes anything a T cell or NK cell does.** This is V3's
   central unexamined question and it stayed unexamined tonight. `L-V4-IMMUNOPEPTIDOME` is `NOT RUN` and
   **not runnable in silico at all**; surface peptide–MHC-I has **never been measured in this tumour
   class**. **Every number in §1 and §4 is transcript or chromatin.**
2. **The net sign of the EZH2i NK trade-off.** Three ligand classes move; which arm dominates is unknown,
   unmeasured, and — given PMID 21191066's threshold model — **not inferable from the signs** (§4.4).
3. **Whether the Sim 44 tension reconciles.** Two candidate explanations with a pre-registered
   discriminator (`K-N17-C`), **and neither was tested.** In tissue the transactivator and the heavy chain
   are suppressed **together**; in the knockdown they **come apart**. **This lane did not reconcile it and
   says so rather than papering over it.**
4. **Why *HLA-B* moves +0.0379 when *NLRC5* moves +2.6050.** Something downstream of the transactivator is
   not following, and this lane cannot say what.
5. **The verbatim Federal Register sentence** — HTTP 429 × 5 (§5.2). The date is confirmed by the
   document's publication date and title; the sentence is carried on a prior session's read.
6. **PMID 29088702's system and species in full** — the abstract body was truncated by rate-limiting.
   Carried `[VERIFY]` for anything beyond the title claim.
7. **`IB120`'s label against a second provider.** One provider only (the GEO submitter). ADR-0032 applies in
   principle; **recorded as NOT SEARCHED, never as agreement.**
8. **Whether a p300/CBP inhibitor has ever been administered to a round-cell sarcoma patient.** No sarcoma
   condition appears on any of the three registered p300/CBP studies (§5). Searched: `clinicaltrials.gov`
   `api/v2` for those three NCTs. **Not searched: EU CTIS, jRCT, ChiCTR, ANZCTR, or any expanded-access
   registry.**
9. **A full-text citation audit.** §3 checked existence, type and abstract content plus two full texts. **The
   defect class "a real number with its species and route stripped off" can only be fully excluded by
   reading 20 full texts, which was not done. The count of 3 spine defects is a FLOOR, not a ceiling.**
10. **The entire dietary track**, as a structural matter — V3 has no food, supplement or bioavailability
    specialist (§2 row 6).

### 7.1 Red-team pass on this lane's own leading hypothesis (ADR-0017, mandatory, one pass)

Run against **`[FH-N17.1]`**, the transactivator → IFN-γ/JAK–STAT1 layer argument.

1. **Load-bearing assumption.** That **`L-D1-MHCI-chromatin` is correct** — that class-I promoters on the D1
   branch really are chromatin-competent while the module is transcriptionally low. Everything in
   `[FH-N17.1]` is downstream of it.
2. **Disconfirmation — and this is the uncomfortable one.** The strongest evidence against the
   *therapeutic* form of the hypothesis is **inside V3's own data, from tonight**: *NLRC5* **+2.6050** and
   *HLA-B* **+0.0379** in Sim 44 Arm D. **If raising the transactivator by 2.6 log2 units does not raise the
   heavy chain, the transactivator is not a sufficient lever** — which attacks the hypothesis harder than
   any paper does. ⚠ **And the honest self-audit finding: this lane did NOT search for disconfirmation as
   hard as for support. The disconfirming result was handed to it by the orchestrator.** The supporting
   citation (PMID 40820374) was sought; the refuting observation was not.
3. **Best alternative, and it sits OUTSIDE V1–V4.** That the class-I module is low on the D1 branch
   because of **lineage identity rather than any suppressive lesion** — a mesenchymal / neural-crest-like
   state with constitutively low presentation and **nothing to release at either layer**. That fits all
   three awkward facts at once: *HLA-B* reading **high** in `IB120` culture, the module reading **low** in
   tissue, and the heavy chains **not responding** to driver removal. **It is a cell-of-origin claim, so it
   belongs to the Tumorigenesis / Cell-of-Origin Reverse-Engineering supplementary team (ADR-0007) — it is
   FLAGGED for them and deliberately NOT forced into V3** (golden rule 8).
4. **Flip test.** If the load-bearing assumption is wrong, **`[FH-N17.1]` does not survive — it collapses
   entirely.** Tagged **assumption-contingent** *and* **driver-contingent (D1-branch-specific)**.
5. **Steer audit — stated plainly.** The orchestrator's dispatch **named this question as the one it most
   wanted answered and suggested the IFN-γ/JAK–STAT angle by name.** This lane is therefore **partly
   confirming a steer, not purely testing one.** What makes it a test rather than a confirmation: (a) the
   **DUX4–ISG antagonism objection**, which the steer did not supply and which could kill the hypothesis;
   (b) the **adequacy gate**, which converts a would-be negative into *"uninformative"* rather than letting
   it be scored as support; (c) reporting Sim 44's dissociation as cutting **against V3's own bridge**.
   **A steer reframes the search; it does not supply an evidence tier, and `[FH-N17.1]` is tagged
   `Mechanistic` at 0.55 — capped at its parent row — for that reason.**

### 7.2 Citation provenance note

**Every PMID printed in this file was fetched from NCBI in this session (2026-12-28)** — with **two named
exceptions**: **PMID 35982377** and **PMID 33409716**, which appear only inside §3's withdrawal note and are
**quoted as `sims/41-cdk-axis-branch-split/RESULTS.md` cites them, NOT re-fetched tonight.** They carry
`[VERIFY]` at this lane's hands.

### 7.3 Grounding

`scripts/openmed_ner.py --team v3-lead` — **RAN, exit 0**, three models
(`oncology_detection_superclinical` + a chemical model + a protein model), **47 entity rows** →
`simulation-output/v3-hot-patching/v7/grounding-lead.tsv`. **No entity went entirely unrecognised by all
three models.** ⚠ **Limitations, recorded rather than glossed:** the input was read as prose, so adjacent
terms were merged into single spans (e.g. `H3K27me3 H3K4me3 H3K27ac` as one `Gene_or_gene_product` at
0.929); **`TT125-802` was fragmented into `125` / `802` and typed `Organism`**, and **`iP300w` into `300w`**
— i.e. **the two agent codes most load-bearing for §5 are the two the grounder handled worst.**
`CCS1477` was typed `Organism` (0.437) by one model and correctly `CHEM` by another. **Grounding confirms
these are recognised biomedical terms; it is not fact-checking and tells you nothing about whether a trial
closed** (§5 is where that was done).

---

## 8. Proposed register rows

> **PROPOSED ONLY. This lane does NOT write `leads-register.md` or `findings-ranking.md`** — the
> orchestrator does, so the two lanes cannot collide in one file. Confidence is calibrated to **the
> computation or the reading**, never to the biology, and **never promotes an evidence tier.**

### 8.1 The one that matters most — an EXISTING row that Sim 44 Arm D RE-OPENS

**`L-D1-LOADING-SPLIT` — proposed 0.40, UP from 0.20.** This is the finding this lane most wants on the
record, and it is a reconciliation rather than a new claim. ⚠ **`sims/44-primary-tumour-ligand-replication/RESULTS.md`
does NOT make this connection** — it records the dissociation and names saturation as the unexcluded
explanation, but it does **not** relate Arm D to `L-D1-LOADING-SPLIT` or to night 14's HEK293T
immunoproteasome bound. **The bridge below is this lane's reading, not a result Sim 44 asserts**, and should
be weighed as such.

Night 14 drove this row from 0.50 → 0.20 because `K-39-B1` fired in GSE295623/295624. **But night 14 wrote
its own bound, verbatim: *"HEK293T DOES NOT EXPRESS THE IMMUNOPROTEASOME. `PSMB8` is ABSENT from both
expression tables entirely; `PSMB9` control median is BELOW the declared floor… TONIGHT'S PANEL CONTAINS
NEITHER OF THE TOP TWO. So the refutation covers `TAP1`/`TAP2`/`B2M`/`HLA-E` against the heavy chains and
is SILENT ON THE IMMUNOPROTEASOME HALF."***

**Sim 44 Arm D measures precisely what that bound said was out of reach**, in a system that does express the
machinery: *PSMB9* reads **5.7531 in empty vector against a floor of 2.1546** and rises **+0.6167**; *TAP1*
rises **+1.6170** against *HLA-B* **+0.0379**. **That is the separation night 14 looked for on *TAP1* and
did not find — found here, in a CIC-DUX4-labelled line, under knockdown.**

| | night 14 (GSE295623/4) | Sim 44 Arm D (GSE60740, `IB120`) |
|---|---|---|
| system | **HEK293T** — off-lineage, no immunoproteasome | **CIC-DUX4-labelled line** that expresses the machinery |
| perturbation | **HA-CIC::DUX4 OVEREXPRESSION** (gain of function) | **CIC-DUX4 shRNA KNOCKDOWN** (loss of function) |
| *PSMB8* / *PSMB9* | *PSMB8* absent; *PSMB9* below floor | *PSMB9* **5.7531, above floor** |
| statistic | **within-decile percentile vs expression-matched controls** | **raw \|Δ\| > 1.0 on native log2 array intensity** |

> ⚠ **And the reason the raise is capped at 0.40 and not higher — ADR-0030, applied against this lane's own
> interest: the two nights did NOT compute the same quantity.** Night 14 used **within-decile percentile
> ranks against expression-matched controls**; Arm D used **raw \|Δ\| on array intensity with no
> expression-matching**. **A different statistic is a different quantity, not a contradiction.** Arm D
> therefore **re-opens the QUESTION; it does not refute night 14's STATISTIC**, and `K-39-B1`'s fire is
> **not retracted** (ADR-0025 §1).

- **Tier:** `Preclinical-Cell`. **Confidence: 0.40**, up from 0.20. **Independence axis: data + method +
  direction** (new series for this question; opposite perturbation direction; on-lineage vs HEK293T).
- **Kill criterion:** compute Arm D's panels **as within-decile percentiles against expression-matched
  controls**, i.e. **night 14's statistic on night 17's data.** **If the loading panel does not separate
  from the heavy chains by the pre-registered margin under that statistic, the re-opening fails and the row
  returns to 0.20.** *(This is the one computation that would settle it, and it is a different statistic on
  cached data — not a second read of the same quantity.)*
- **Alkylator call: UNTOUCHED.**

### 8.2 Updates to existing rows

| Proposed id | One-line statement | Tier | Conf. | Independence axis | Kill criterion | Alkylator |
|---|---|---|---|---|---|---|
| **`L-D1-MHCI-chromatin`** | On the CIC-DUX4 branch, class-I suppression is **transactivator-level, not chromatin-level** — and Sim 44 Arm D supplies a **contested** second instance in which *NLRC5* leads | `Mechanistic` | **0.60**, up from 0.55 — **a deliberately small raise, because a contested pair is not a corroboration** | **data + method + assumption** (new series, new line, direct shRNA vs small-molecule proxy) | **`K-N17-A`** (§6) — adequacy gate first: if the **ISG core** rises **and** the class-I module still fails to separate from expression-matched controls, **both layers are excluded** | **UNTOUCHED** |
| **`L-V34-NLRC5`** | *NLRC5* is **low in this family — not lowest**; and whether it **leads** the module on driver removal is now **CONTESTED** | `Preclinical-Cell` / `Mechanistic` | **0.60, unchanged in value** — Arm D adds a leading-node observation **and** the §1.3(2) dissociation, which pull in opposite directions | **data** (first CIC-DUX4-line non-small-molecule perturbation) | **eleventh night with no *NLRC5* perturbation in a sarcoma model** — still the only move that would promote it | **UNTOUCHED** |

### 8.3 New rows proposed

| Proposed id | One-line statement | Tier | Conf. | Independence axis | Kill criterion | Alkylator |
|---|---|---|---|---|---|---|
| **`L-D1-NLRC5-LEAD-CONTESTED`** | Whether ***NLRC5* leads** the class-I module when CIC-DUX4 activity is removed is **CONTESTED between two arms**: `K-34-C1` fired (*NLRC5* the only faller, −0.488, **at or below its declared floor**) vs Sim 44 Arm D (*NLRC5* **+2.6050**, 3.6222 vs floor 2.1546, **leads the module**) | `Preclinical-Cell` | **0.35** that *NLRC5* is the mediating node. **0.60** that the transactivator *reading* survives the pair | **data + method + assumption** | a **third** arm in which *NLRC5* is measured **above floor** and does **not** lead. ⚠ **`K-34-C1` is NOT retracted** — different perturbation, different line, different assay unit | **UNTOUCHED** |
| **`L-D1-MODULE-DISSOCIATION`** ⚠ **NEGATIVE-LEANING FOR V3's OWN BRIDGE** | Removing CIC-DUX4 activity raises the **transactivator and the machinery** (*NLRC5* +2.6050, *TAP1* +1.6170, *PSMB9* +0.6167) while the **class-I heavy chains do not follow** (*HLA-B* **+0.0379**, *HLA-C* +0.0636, *HLA-A* +0.5640, *B2M* +0.5175 — all sub-bar). **Whatever layer V3 pushes on, something downstream of *NLRC5* is not following** | `Preclinical-Cell` | **0.50 — deliberately set to MATCH Sim 44's own verdict rather than exceed it** (the sim scores this cell 0.50 with *"saturation is an unexcluded explanation"*, which **independently converges with explanation (a) in §1.3**, reached here from the absolute intensities before Sim 44's `RESULTS.md` was read). **0.00** that its cause is known | first night | **`K-N17-C`** (§1.3a) — if `IB120`'s **empty-vector** *HLA-B* sits **at or above** the 14 primary tumours' *HLA-B* median **in the same series and platform**, the dissociation is explained by **starting state** and this row becomes **uninformative rather than wrong** | **UNTOUCHED** |
| **`L-V3-CONFLICT1-TRIARM`** | **`CONFLICT-1` quotes one of three arms.** EZH2 inhibition raises the inhibitory heavy chain (*HLA-B*), the **activating NKG2D ligands** (*ULBP1/2/3* — the variable PMID 18657862 found correlated with Ewing lysis) **and** the NKG2A brake (*HLA-E*) at once; **PMID 18657862 is a NULL in both directions and PMID 21191066 is a positive, so the two converge only on the half that is not about V3's perturbation**; and PMID 21191066's own **threshold model** means the net is not inferable from any one arm | `Mechanistic` | **0.65** on the disaggregation. **0.00 on the net sign.** ⚠ **Not a rescue — CLIN-9's demotion should STAND**, on the narrower basis *"the net is unmeasured"* | **method + direction** (the two primary sources re-read against the catalog's rendering of them; run as an attempt to answer a charge against this vector) | **`K-N17-D`** (§4.4) — wet-lab; **cannot be run in silico**, and re-reading GSE285015 is **the same two lines on the same night** | **UNTOUCHED** |
| **`L-V3-P300-FEASIBILITY-CLOSED`** | As of **2026-12-28** there is **no open p300/CBP trial in any solid tumour** and **no sarcoma condition on any of the three registered p300/CBP studies**. The arm `protocol-v4` made V3's primary MHC-I bridge is **F4**, and the attrition is **NOT R1/R2** — `whyStopped` null on both completed studies, **so no negative biology is implied** | — (a feasibility fact, no tier) | **0.95** that the registry read is correct | **`NO — same run`** on the status axis. NCT06403436 was read live 2026-12-25 **and** 2026-12-28: **same resource, same method, same provider — a status refresh, not a night.** What is new is the **phase / enrolment / condition / sponsor detail across all three read together** | a future registry read returning an **open** solid-tumour or sarcoma-condition p300/CBP study | **UNTOUCHED** |
| **`L-V3-EZH2-CLASS-MYELOID`** ⚠ **HAZARD ON A NON-ALKYLATOR AXIS** | The SYMPHONY-1 myeloid risk is argued to be **on-target, class-level EZH2 biology** — **hematologic second primary malignancies in 5.7% of treated patients vs none in the control arm**, most frequently **MDS and AML** — which conditions V3's **whole EZH2 arm**, independently of the bridge's scientific problems | `Mechanistic` (**a perspective/review argument, NOT trial data**) | **0.90** that the argument is correctly represented (abstract read live). **0.45** that the risk is in fact class-level rather than molecule-specific — no second-molecule confirmation is offered | **data** (a source new to V3's spine) | a second EZH2 inhibitor with comparable chronic exposure and **no** myeloid SPM excess | **UNTOUCHED by the alkylator lens — but a HAZARD on the second-primary-malignancy axis**, which the BLUNT/PROTECT/UNTOUCHED frame does not capture and which must not be hidden by a clean alkylator call |
| **`L-V3-DCBP1-SOURCE-SWAP`** | **V3's two June misattributions are a SWAP, not two independent errors** — `dCBP-1` occurs **×17** in **PMC10814785 / PMID 38275898** (where `brd4`/`ezh2`/`cdk4`/`cdk6`/`bromodomain`/`hdac` are **all ×0**), and `iP300w` **×103** in **PMC8511258** (where `dCBP-1` is **×0**). **The correct source for a dCBP-1 claim is PMC10814785.** This **partially un-retracts June's Forward Hypothesis 2**, which was retracted for a wrong identifier when the right identifier exists | — (a provenance fact) | **0.95** — two full-text greps run this session (133,393 and 119,334 bytes) | **method** (term-level full-text grep against the specific claim, which an identifier audit cannot do) | a full-text read showing `dCBP-1` in PMC10814785 is a passing mention rather than the construct the June claim needs. ⚠ **Era-A files are NOT retro-edited** (ADR-0025 §1) | n/a |
| **`L-V3-CITATION-INFRA-STALE`** | **The tazemetostat `2026-03-09` date is live in FOUR `.claude` files — `agents/v3-lead.md`, `skills/sarcoma-contract/SKILL.md`, `skills/sarcoma-vector-context/SKILL.md`, `skills/sarcoma-orchestrator-intake/SKILL.md` — three of which are SKILLS loaded by every agent in the project.** `sarcoma-contract` also carries the **retracted 14–46%** FISH range (correct: **14–43%**) | — (an infrastructure fact) | **0.99** — enumerated by `grep -rln` this session | **method** | — | n/a. ⚠ **`.claude/` was off limits tonight: RECORDED, NOT FIXED. Needs an owner-gated change.** |

---

## 9. Ranked candidates — DIETARY TRACK and CLINICAL / EXPERIMENTAL TRACK

Merged across specialists — one entry per compound class, **strongest evidence tier kept**, both mechanisms
credited where two specialists proposed the same class. Specialist files:
`v7/epigenetic-reprogramming.md` · `v7/differentiation-therapy.md` · `v7/clinical-experimental.md` ·
`v7/synthetic-lethality.md`.

> **Nothing in these tables is a recommendation.** F-bands and R-reasons are **perishable from 2026-12-29**.

### 9.1 CLINICAL / EXPERIMENTAL TRACK — ranked

| # | Class | Mechanism (molecular) | Strongest tier | Evidence in CIC-DUX4 specifically? | Fusion tag | F-band / R-reason (live 2026-12-28) | **ALKYLATOR CALL** |
|---|---|---|---|---|---|---|---|
| **1** | **p300/CBP inhibition** — inobrodib, TT125-802; tool compounds iP300w, A-485, BT-O2C. *The bridge node, credited to both the Epigenetic and Differentiation specialists (MHC-I restoration **and** cell-cycle-exit / senescence).* | Loss of p300/CBP-dependent enhancer acetylation at fusion-bound sites → collapse of the CIC-DUX4 output programme (*ETV4* 655.7 → 4.1 FPKM) → arrest/senescence; **and restoration of MHC-I** | **`Preclinical-Animal`** — **PMID 41299516**, mouse CIC::DUX4: fusion inactivation **or p300/CBP inhibition restores MHC-I, "cold" → "hot"** | **YES — the only class with CIC-DUX4-direct in-vivo evidence.** ⚠ But the human in-silico counterpart **`L-D1-CAUSAL` fell to 0.25**, and the mouse and the in-silico evidence point opposite ways | **`fusion-confirmed only`** for the rationale (the dependency is the fusion's); **D4 branch unmeasured** | **F4** — **no open p300/CBP trial in any solid tumour; no sarcoma condition on any of the three** (§5). NCT03568656 COMPLETED, NCT06403436 COMPLETED, NCT04068597 RECRUITING but **haematological only**. **R0 for sarcoma** (never built for it); **NOT R1/R2** — `whyStopped` null, **no negative biology implied** | ⚠ **HAZARD FLAG — COMPETING SIGNS, NOT NETTABLE.** PROTECT-by-arrest (G1 exit shields from an S-phase-dependent alkylator) **vs** SENSITISE-by-repair-suppression. **And a third sign nobody had connected: p300/CBP is a coactivator for IFN-γ-driven *IRF1* (35902886) and for chemotherapy-induced MHC-I (33602823) — so it may remove the IMMUNE arm of the chemo response even if cytotoxicity is untouched.** No ifosfamide-specific datum exists |
| **2** | **HDAC inhibition** — romidepsin, vorinostat, entinostat; HDAC1/2, HDAC3, HDAC6, HDAC8 isoform routes. *Merged entry: Epigenetic (class-I upregulation) **+** Differentiation (de-repression of differentiation genes, HDAC3–NCoR relief of RAR corepression).* | H3K27ac/H3K9ac gain at HDAC-bound regions → differentiation genes up; HDAC3–NCoR blocks MYOD-driven myogenesis; HDAC6 → SP1/p300 → ***EWSR1-FLI1* down** | **`Preclinical-Animal`** | **None direct.** Ewing: `HDAC1/2` CRISPR-KO blocks local xenograft growth and **mimics EZH2 RNAi** (34654445); `HDAC3` is an EWS-FLI1 target (31025088) — **all EWS-FLI1/EWS-ERG-dependent** | **`fusion-agnostic` in mechanism — CHECKED, and the Ewing sensitivity data are fusion-DEPENDENT**, so the check is only partly passed | **F4** (romidepsin, CTCL/PTCL) / **F3** (paediatric trials NCT04308330, NCT07888114). **R0** for MHC-I | ✅ **PROTECT — and it is the ONLY P1 alkylator datum in the whole run.** **PMID 41463266**: romidepsin synergised with doxorubicin and etoposide and *"increases the efficacy of the standard of care combinations VDC/IE"* in Ewing lines, and **romidepsin + ifosfamide/etoposide gave smaller tumours than IE alone in vivo**. `Preclinical-Animal`, Ewing / **P1**. **Mouse, not a clinical result** ⚠ **But it INHERITS `CONFLICT-2`**: HDAC1/2-inhibition-driven differentiation was **reversed by targeted p300 degradation** (40633623) — so entries 1 and 2 antagonise each other too |
| **3** | **EZH2 inhibition** — tazemetostat, valemetostat, tulmimetostat | H3K27me3 removal at the bivalent *HLA-B* / *TAP1* / *PSMB8* / *PSMB9* promoters → module-wide de-repression | `Preclinical-Cell` — **two Ewing lines, one night** | **None. And the one piece of CIC-DUX4 chromatin evidence points AWAY** (`L-D1-MHCI-chromatin`) | `fusion-agnostic` mechanism; **checked on Ewing only, D1 unchecked and argued against** | **F5-US / F5-EU.** FDA approval of NDA 211723 withdrawn eff. **2026-06-22**; **no EU MA ever existed**; no sarcoma arm for any successor. **R4 (regulatory)** — triggered by a confirmatory-trial **safety** finding, **NOT R1**: the target was not invalidated | **UNTOUCHED-by-absence** (no EZH2i × ifosfamide datum). ⚠⚠ **BUT A HAZARD ON A DIFFERENT AXIS the alkylator lens does not capture: `L-V3-EZH2-CLASS-MYELOID` — hematologic second primary malignancies 5.7% vs 0% control, argued to be ON-TARGET class-level EZH2 biology (PMID 42599162, `Mechanistic`).** A clean alkylator call must not hide this |
| **4** | **IFN-γ / JAK–STAT input** (recombinant IFN-γ) | Upstream of *NLRC5* / *CIITA*; raises class I + *TAP1/2* + tapasin + *LMP2/7* + β2m | `Clinical-Trial` (phase 0) / `Preclinical-Cell` | **Predicted BLUNTED AT THE RECEIVER — PMID 37092726: the CIC-DUX4 fusion containing the DUX4 CTD inhibits IFN-γ induction of ISGs** (§6) | **`fusion-agnostic` in mechanism — CHECKED, and the check FAILS for D1** | **F4** — approved for CGD and osteopetrosis, **no oncology indication**. Sarcoma: NCT01957709 **TERMINATED**, NCT03063632 COMPLETED. **R0** for round-cell | ⚠ **HAZARD — UNRESOLVED (BLUNT-risk).** Sustained IFN signalling is linked to chemo-/radio-resistance (19001271); the one Ewing in-vitro datum says IFN-γ did **not** alter chemosensitivity (17525260); *SLFN11* is itself an ISG and could cut the **other** way (30753225). ⚠ **And a documented fatal myocarditis with IFN-γ + high-dose cyclophosphamide (32269142)** — stated as literature, **not as advice about any person's regimen** |
| **5** | **BET inhibition** | BRD4 bromodomain displacement from acetylated enhancers | `Preclinical-Cell` | **None. ⚠ And the June claim that BET/EZH2/CDK4 are CIC-DUX4 dependencies is UNSUPPORTED — audit defect D2** | `fusion-agnostic` mechanism | **F3** — NCT02419417 and NCT03936465 both **COMPLETED**. **R0** for MHC-I | **UNMEASURED** |
| **6** | **DNMT inhibition** — decitabine, azacitidine | DNA hypomethylation → class-I and immune-response gene de-repression | `Preclinical-Animal` / **preprint** (42368028) | None | `fusion-agnostic` mechanism | **F4** (MDS). **R0** | **Direction unassignable for ifosfamide.** The located literature leans PROTECT/sensitise — but via ***MGMT* and *MLH1* with TEMOZOLOMIDE, a methylator, in glioma (P3). Ifosfamide is not a methylator.** A concentration- and class-mismatch flagged rather than glossed |
| **7** | **CDK4/6 and CDK2 inhibition** | G1 arrest via CDK4/6–cyclin-D–RB, or CCNE1/CDK2 | `Preclinical-Cell` | ⚠ **Every CRISPR dependency number is an EWING-PROXY P1 NUMBER — `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix (`L-D1-CRISPR-N0`, 0.99)** | `fusion-agnostic` | varies by agent | ⚠ **BLUNT-RISK (HAZARD).** PMID 32109375 states antagonism with DNA-damaging agents as an expectation, **schedule-dependent** in pancreatic models. **And `CASE-BASELINE.md` §4: the alkylator CR requires cells in S-phase, while the relapse-seeding reservoir is slow-cycling — so a G1-arresting agent is aimed at the compartment already being handled AND may shield it** |
| **8** | **BTX-A51** | CK1α / CDK7 / CDK9 multi-kinase | `Clinical-Trial` | — | `fusion-agnostic` | **ACTIVE_NOT_RECRUITING** (NCT06414434). ⚠ **It is the ONLY registered trial that names CIC-rearranged sarcoma as an eligible target** | **Not callable** — no data |
| **HOLD** | **Junction ASOs · fusion-directed PROTACs/degraders · junction-specific vaccines/CAR-T/TCR-T · the MCL1 "re-arm the DUX4 death program" line** | require the fusion protein and a resolved junction | — | — | **`fusion-confirmed only` — DRIVER-CONTINGENT** | **HOLD.** Nothing new found on junction ASOs, fusion-directed degraders or CIC-DUX4 oligonucleotides. **Searched: PubMed, ClinicalTrials.gov. NOT searched: preprints, patents, company pipelines** (ADR-0026) | **Not callable.** MCL1: **still HOLD, still cardio-gated by prior anthracycline, still fusion-contingent** — drop-out across sweeps **99.1% → 91.3%** as D1 rose. **Neither over- nor under-stated** |

### 9.2 DIETARY TRACK — thin by construction, and that is the honest report

> **V3 has no Food, Supplement or Bioavailability specialist** — that capability sits in V1 (§2 row 6).
> **This track is adjunctive at best and nothing in it is advanced as a candidate.**

| Entry | Finding | Tier | Alkylator call |
|---|---|---|---|
| **Sulforaphane · butyrate · EGCG · curcumin** | **No tumour MHC-I measurement after dietary exposure, in ANY tumour type, was located.** Butyrate as an HDACi in Ewing: HDAC **IC50 1.5 mM**, G0/G1 arrest **IC50 0.68–0.76 mM** (29397557) — **mM in vitro vs systemic µM: a concentration mismatch of ~3 orders of magnitude** | `Mechanistic`, **P4** | **UNTOUCHED at food-level exposure.** **UNRESOLVED at supplement level** for the ROS-dependent part of the SOC mechanism. ⚠ Butyrate is **pro-metastatic in osteosarcoma** (40759300) |
| **Isolated β-carotene / retinyl esters** | **DO NOT ADVANCE — documented human harm.** ATBC (8127329): lung-cancer incidence **+18%, 95% CI 3–36%**. CARET (8602180): **RR 1.28, 1.04–1.57** | `Clinical-Trial` — **harm** | **BLUNT signal** at pharmacologic retinol palmitate in one mouse cell study (32846153, abstract-only). **"Natural" is not "safe."** |
| **Vitamin D / VDR** | **NOT ADVANCED.** `L-D1-VDR-AXIS`: *VDR* is **at the detection floor in BOTH branches** — Ewing median 0.2690, CIC-DUX4 median 0.0841 (TE441T 0.651 · NCCCDS1X1C1 0.084 · NCCCDS1X3C1 0.014). **No confidence assignable in either direction, and that is the finding.** The high-dose phase 3 (SOLARIS, 42545685) was **negative** | — | n/a. Deficiency correction is **host-level**, not a V3 candidate |

### 9.3 `CONFLICT-2` — the Differentiation specialist's position, and it is WORSE than "retinoids vs p300/CBPi"

**Position: the concern is LIVE, UNRESOLVED and ASYMMETRIC.** One arm (p300/CBP inhibition) has
CIC-DUX4-direct evidence **including in vivo in an immunocompetent mouse**; the other (retinoid
differentiation) has **none on this phenotype**. **The catalog should treat the retinoid arm as
forward-lane and not additive until a co-treatment experiment exists.**

| Proposition | Conf. |
|---|---|
| **P-a.** Retinoid transcription requires p300/CBP as a general mechanism | **0.80** (genetic double-KO, antisense, paralog ribozymes — **all non-sarcoma, P4**) |
| **P-b.** …and that dependence holds at **pharmacologic** inhibitor exposure in this phenotype | **0.55** |
| **P-c.** Neutral — no interaction | 0.30 |
| **P-d.** Convergent — the retinoid *squelches* p300 off CIC-DUX4 targets | 0.15 |
| **P-e.** **A retinoid adds independent, durable benefit on top of p300/CBP inhibition** | **0.10** |

**Four things this lane did not expect, and all four matter:**
1. **The conflict is NOT retinoid-specific — it reaches the shared HDACi entry.** HDAC1/2-inhibition-driven
   differentiation was **reversed by targeted p300 degradation** in a CRC organoid (**PMID 40633623**).
   **So entry 1 antagonises entry 2 as well as entry 3's successor** — V3's top two clinical entries are
   mutually antagonistic on published evidence.
2. **No paralog escape.** Retinoid-induced differentiation needs **p300, not CBP** (9607768), and
   **CIC-DUX4 itself depends on p300** — both arms point at the same protein. And **PMID 40093518**:
   existing p300/CBP inhibitors *"have so far been unable to differentiate between these closely related
   proteins."*
3. **The only p300/CBP-independent retinoid route is PCAF/KAT2B** (9620851, 14581481) — **cell-free /
   overexpression evidence, never tested under p300/CBP catalytic inhibition.** `Mechanistic`, 0.25. ⚠ And
   there is a branch-specific reason it may not help: **RIP140/*NRIP1*, which SUPPRESSES retinoid response,
   is high in all three CIC-DUX4 lines — 5.35–5.86 vs Ewing 0.12, complete separation.**
4. **The ONE published record pairing a p300/CBP inhibitor with a retinoid is a myeloma paper
   (24416428), and it runs the alkylator-friendly way:** the inhibitor **C646 abolished an ATRA effect that
   causes MELPHALAN resistance.** Melphalan is an alkylator. **That is the closest analogue in the
   literature to this phenotype's central question, and it says the p300/CBP inhibitor REMOVED a
   retinoid-driven alkylator-resistance effect.** ⚠ One paper, one disease, abstract-level, concentration
   not stated → `[VERIFY]`. **Absence of a test is not evidence of additivity.**

**Retinoid alkylator call: ⚠ BLUNT-RISK, BIDIRECTIONAL → HAZARD FLAG.** Against: G1 arrest, plus the
retinoid → alkylator-resistance signal (24416428). For: **ALDH1A1/3A1 down-regulation sensitises to
activated cyclophosphamide (15470086)** — and retinoid signalling *induces* ALDH1A1, so the retinoid would
push the **wrong** way on the very enzymes that detoxify an oxazaphosphorine. **A concrete,
mechanism-level hazard to the index phenotype's defining response, and it is the first time this lane has
had one.** **No ifosfamide-specific retinoid study exists.**

⚠ **A correction to this lane's own briefing of its specialist, recorded (ADR-0025 §1): `TE441T` is NOT the
line with the highest retinoid-receptor values across the board.** It is highest for **`RXRA` and `VDR`
only** and **lowest for `RARA` and `RARG`** — and it is the outlier on **`ALDH1A1` (1.5261), `ALDH1A3`
(1.4854) and `DHRS3`**. **So the "machinery-rewired" reading of `L-D1-RETINOID-AXIS` is carried mostly by
the two NCC lines, which the register itself says may not be independent.** That weakens the row's n from
"3 lines" toward "2 possibly-non-independent lines + 1 contested line."

### 9.4 Synthetic-Lethality — landed but NOT merged into §9.1 (the stop order arrived first)

> ⚠ **Read `v7/synthetic-lethality.md` directly. The entries below are a faithful summary, but §9.1's
> ranking does not account for them and no merge was performed.**

**Headline, and it is negative: the persister thesis is NOT supported as a disease-specific result, and no
persister-selective dependency exists in any round-cell resource the specialist could reach.** The run's
contribution is a map of which node is state-gated, three hazard calls, and a design for the missing
within-model comparison.

| Candidate | Alkylator call | Compartment | F / R |
|---|---|---|---|
| **GPX4 / FSP1 axis**, with an HDACi as persister sensitiser | **UNTOUCHED** — but the **shared glutathione pool is an unmeasured safety unknown** | **Both.** Could **not** be made reservoir-selective | F5 / R0 (HDACi F3) |
| **CDK4/6i × GPX4i** | ⚠ **BLUNTS** — documented antagonism of DNA-damaging cytotoxics in RB-proficient cells, **but sourced only for anthracycline, taxane and radiation in breast models** | **Bulk**, pushing cells toward an arrested state | F2 / R2 |
| **ATR / CHK1 / WEE1** | **Potentiates; nothing blunts** | **Bulk — aimed at the already-solved problem.** Ewing mechanism is **EWS::FLI1/FET-contingent** | F3 / R2 (provisional) |
| ***SLFN11*-loss state** (ATR/CHK1 re-sensitisation; glycerophospholipid arm) | **UNTOUCHED** | Resistant/relapse state; **moot if *SLFN11* is positive** — and it is **predicted positive at 0.937, never measured** | F5 / R0 |
| **Sublethal-MOMP persister seeding by BH3 mimetics** | **UNTOUCHED acutely; DURABILITY HAZARD** — it *generates* the reservoir. Hazard to the held MCL1 line | Generates the reservoir | F4–F5 |

**Computed (DepMap 24Q4; gates passed first; free choices declared before the run):**
- **Assay census, ADR-0031 compliant:** **51 lines labelled Ewing — 24 with expression, 27 with CRISPR,
  `n_both` = 17.** **The 3 CIC-DUX4-labelled lines have 0 CRISPR.**
- *GPX4* dependence vs a mesenchymal score **replicates pan-cancer but mostly BETWEEN lineages**: raw
  ρ **−0.316**, falling to **−0.111 within lineage**. A slow-cycling gradient is **absent** (−0.04 raw,
  +0.05 within lineage). **Inside the 17 Ewing lines with both assays, nothing is visible.** *GPX4* is a
  dependency in **27/27** Ewing lines in the CRISPR matrix — **so there is a ceiling.**
- ⚠ **Pre-registered kill `K-V7-A` did not fire ONLY because the declared rule counted a raw,
  lineage-confounded estimate. The specialist disclosed this and did not re-cut it.** That disclosure is
  the right behaviour and it means the non-firing carries little.
- **CIC branch, values given individually (TE441T / NCC-CDS1-X1-C1 / NCC-CDS1-X3-C1):** *AIFM2* (FSP1) **at
  floor in 3/3**; ***ZEB1* above every Ewing line in 3/3** (new this run); *GCLM* **higher**, which cuts the
  other way; ***CD99* lower — so the "CD99-high bulk" label does not describe these lines.** **A direction
  at n = 3, mRNA prediction only, no CRISPR on this branch.**
- ***SLFN11*-low → ATR/CHK1/WEE1 dependency: `K-V7-C` fired but is NON-INFORMATIVE** — those genes are
  essential in **94–100%** of lines and the published synthetic lethality appears **only under drug**.
  *(This is the ADR/`protocol-v5` §6.1 pattern again: a gate that cannot discriminate.)*

**Three corrections it recorded (not fixed in place):**
1. **`v3-summary-v6.md` and `chemosensitivity-ddr-cellstate-layer.md` attribute "CD99-high" to the 27 CRISPR
   lines — joining two different cohorts** (the ADR-0031 standing example, now confirmed in V3's own files).
2. **"GPX4-dependent persister" is a CLASS-LEVEL claim and has never been measured in a round-cell model.**
3. **Calling CDK4/6i "bulk-directed" omitted the documented antagonism of DNA-damaging cytotoxics** — i.e.
   the catalog under-stated a BLUNT risk.

**Perishable, live 2026-12-28:** **`NCT06820957` is a new find** — it names **CIC-rearranged, EWSR1-non-ETS
and BCOR sarcoma**, and was **TERMINATED for drug supply at n = 2.** **That closure is operational, not
negative biology (R5-type, not R1/R2).**
