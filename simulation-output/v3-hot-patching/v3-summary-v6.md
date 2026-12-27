# Vector 3 — Hot Patching Summary (Run 6)

**Status: COMPLETE.** Written incrementally — the `MHC-I Upregulation Candidates` section was published
first, from the Epigenetic file alone, so Wave 2 (`v4-lead`) could start without waiting on the rest of the
reconciliation.

Summary: Reconciliation of four Run-6 V3 specialist files (Epigenetic, Differentiation, PROTAC/ASO,
Synthetic Lethality — all authored 2026-12-26, live verifications stamped that date) into one ranked,
track-separated, driver-tagged candidate list for a chemo-responsive, Ewing-like, **driver-unresolved**
small round-cell sarcoma (`CASE-BASELINE.md`, Era B).

Confidence: **medium-low** — the mechanism classes are real and the regulatory record is now pinned to
primary sources, but every MHC-I statement in this vector is transcript or chromatin (never surface
peptide–MHC), **none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix (n = 0)** so every CRISPR
number here is an Ewing-proxy P1 number, and the two leading driver hypotheses are a coin flip
(D1 0.311 ≈ D4 0.306, overlapping 90% CIs).

**Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation.** The unit of analysis is a disease phenotype, not a person (`SCOPE.md`). No
dosing, no start/stop/delay/substitute/sequence instruction, no assessment of any individual's regimen.
Published trial exposures appear only in prose, as what a study administered. Regulatory and trial status is
perishable from 2026-12-26 (specialist live checks) / 2026-12-27 (this reconciliation).

---

## MHC-I Upregulation Candidates (V3 → V4 Bridge — TOP SECTION)

**For `v4-lead` and the orchestrator. This section is a REVISION, not a caution list.** `protocol-v5.md`
carries p300/CBP inhibition as the primary MHC-I bridge and EZH2 inhibition as its predecessor. Three
threads that arrived after v5 bear on that bridge — two against, one for — and the owner's instruction for
night 15 was to re-examine it from both directions and **revise** rather than record either challenge as a
footnote. What follows is the revised position.

### The revision in one paragraph

> **The MHC-I bridge is downgraded from a *bridge* to a *hypothesis under test*, and its primary leg is
> re-stated as p300/CBP inhibition *on the D1 branch only*, at `Preclinical-Animal` / abstract level, carried
> at confidence 0.25.** The EZH2 leg is demoted further: it has no vehicle anywhere (tazemetostat's FDA
> approval is withdrawn, there is no EU authorisation and no round-cell indication ever existed), its measured
> class-I effect is **Ewing / P1, two lines, one night**, it is a **re-routing of the kill mechanism rather than
> a restoration**, and a published argument now holds the myeloid second-primary-malignancy signal to be
> **on-target EZH2 biology**, i.e. class-level. The p300/CBP leg keeps the only driver-branch-direct
> experimental statement in the asserted direction (PMID 41299516), but it lost the repository's own in-silico
> support on night 13, it applies to ≈42% of the driver posterior (D1+D2) and not the rest, and it is now in
> **internal tension with V3's own retinoid differentiation track**. **Neither leg is load-bearing as a clinical
> bridge today.** The thread that gained the most functional evidence this window is the one neither challenge
> touches: the **NLRC5 transactivator axis**, which argues the class-I deficit on the D1 branch may be
> **transactivator-limited rather than chromatin-limited** — in which case epigenetic priming is the wrong drug
> class, not an under-dosed one.

### Thread 1 — against the EZH2 leg: the myeloid risk is argued to be on-target, i.e. class-level

- **PMID 42599162** (*Clin Cancer Res* 2026) states Ipsen withdrew tazemetostat "from all markets and
  indications" in March 2026 after SYMPHONY-1 (**NCT04224493**; hematologic second primary malignancies
  **5.7% vs none** in controls; the FDA drug-alert page records 18/318 as of 2026-03-06 and **3 deaths**),
  and **argues the myeloid risk is on-target EZH2 biology** — a concern bearing on *other* EZH2 programmes
  (it names the prostate phase 3s), not a one-drug problem.
  **Tier: `Mechanistic`.** It is a perspective and an argument, **not trial data**, and it must not be quoted
  as trial evidence about the class. Whether it is borne out is unknown.
- Consistent-with but **not evidence for** it: PMID 42932438, therapy-related AML with biallelic *EZH2*
  inactivation after chemoradiotherapy for paediatric Ewing sarcoma — **n = 1, no EZH2i exposure stated**.
- **Regulatory record, corrected and carried from the orchestrator's live re-verification tonight
  (2026-12-27) against the primary record:**
  - **FDA approval of NDA 211723 — all three indications — was withdrawn effective 2026-06-22**
    (Federal Register doc **2026-12367**, **91 FR 37120**, verbatim: *"Approval is withdrawn as of June 22,
    2026"*). Reason given in the notice: the increased rate of second primary malignancies in the
    confirmatory trial.
  - **2026-03-06** = Epizyme notified FDA of the SYMPHONY-1 SPM rate and of its US marketing withdrawal
    (stated in the notice itself). **2026-03-09** = Ipsen's market-withdrawal *announcement*, a separate
    event. **2026-04-30** = Epizyme's letter asking FDA to withdraw approval. These are three distinct events;
    earlier repository text (including `.claude/agents/v3-lead.md`) conflates them under 2026-03-09.
  - **Drop "worldwide."** HUTCHMED (2026-03-09) and Eisai (2026-03-19) acted separately.
  - **EU: there has never been a tazemetostat marketing authorisation** (zero entries in the authorised
    human-medicines Community Register). It held **three** orphan designations, all designated 2018-03-21 to
    Ipsen Pharma, **none of them for any sarcoma**: `EU/3/18/2004` DLBCL — **withdrawn**, removed 2026-04-10;
    `EU/3/18/2006` malignant mesothelioma — **withdrawn**, removed 2026-04-10; `EU/3/18/2005` follicular
    lymphoma — **still active**. So "the EU orphan designation was withdrawn in April 2026" is **two of
    three**, and **there was never an EU sarcoma designation to withdraw**. This also corrects the "F3 (EU)"
    band carried in `translational-feasibility-layer.md` (recorded, layer not edited).
  - **Tazemetostat was never approved for any round-cell sarcoma by any authority.** Every round-cell
    rationale is **extrapolated** from epithelioid sarcoma, a different lineage.
- **Attribution (ADR-0013):** the March action is **R2 + R4** (confirmatory-trial safety + regulatory), **not
  R1 target-invalidation. The epithelioid-sarcoma + doxorubicin trial `NCT04204941` was TERMINATED 2026-01-05
  for "unfeasibility / inability to meet enrolment targets. No safety concerns"** — a feasibility reason, not
  biology. The mechanistic rationale is not refuted by the withdrawal; **the vehicle is gone**, and PMID
  42599162 argues the vehicle problem extends to the class.
- **What this does to the leg.** EZH2i as an MHC-I primer is reduced to: a **Ewing / P1 mechanistic
  precedent** — *HLA-B* +1.15 log₂ (RDES, p = 4.1 × 10⁻⁴) and +3.54 (SKES1, p = 0.029), two lines, one night,
  `Preclinical-Cell`, with SKES1 carrying the result — **with no accessible vehicle, no sarcoma arm anywhere in
  the class, and a class-level safety argument against the successors.** F-band: **F5-global** for tazemetostat;
  **F3** for successors (tulmimetostat, mevrometostat, valemetostat, SHR2554 — **none has a sarcoma-registered
  arm**, live 2026-12-26).

### Thread 2 — against the p300/CBP leg: it antagonises V3's own retinoid track

- p300/CBP inhibition and retinoids are expected to **antagonise** each other: RAR/RXR transcription uses
  p300/CBP as an obligate coactivator, so inhibiting the coactivator should blunt retinoid-driven
  differentiation. **Tier: `Mechanistic`. Textbook mechanism, `[no direct citation; mechanism inferred from
  RAR/RXR coactivator requirement]`, and no source tests it in any sarcoma model.** Forward lane — it must not
  enter catalog text as evidence.
- **Why it matters here and not only in the differentiation file:** `protocol-v5.md` carries p300/CBP
  inhibition as the **top MHC-I bridge** while V3 also carries a retinoid differentiation track. If the
  antagonism holds, the catalog's leading bridge is in tension with another of its own V3 lines, and the two
  cannot be assumed additive. This is a **combination-design constraint**, not a safety claim.
- It is also **not symmetric with Thread 1**: Thread 1 attacks the EZH2 leg's *vehicle and safety*; Thread 2
  attacks the p300/CBP leg's *combinability*. Neither attacks the other leg's core mechanism.

### Thread 3 — for the bridge, from a new direction: a CIC::DUX4 mouse model

- **PMID 41299516** (*Mol Cancer* 2025, imChCDS mouse CIC::DUX4 model, read at **abstract level**): genetic
  CIC::DUX4 inactivation **or P300/CBP inhibition "restores MHCI expression"** and converts a cold
  microenvironment to hot. **Tier: `Preclinical-Animal`. Directness: CIC-DUX4-direct, discounted to the D1+D2
  posterior (~0.42) — the closest thing this vector has to a branch-direct statement, and there is no P0
  anchor** (`CASE-BASELINE.md` §5a).
- **Carried at 0.25, and it does NOT rescue the bridge.** It is an independent experimental statement in the
  same direction as the `L-D1-CAUSAL` register row, but it is a *different* kind of evidence and does not
  restore that row's in-silico number. Per the owner's explicit instruction it is carried at the specialist's
  **0.25**, not at the superseded **+0.2895** reading.
- **What fell on night 13, which V4 must not re-quote as live:** `L-D1-CAUSAL` dropped **0.45 → 0.25**.
  Night 13 reproduced night 11's arithmetic exactly (p300/CBP-degrader iP300w class-I module median
  **+0.2895**, housekeeping **−1.3010**, *ETV4* **−7.0228**) but the pre-registered kill criterion **`K-37-B1`
  FIRED**: measured with a within-sample **percentile rank** (invariant to the compositional artefact) the
  module rises only **+1.403 percentile points against a declared +2.000 bar**, and the replicate panel medians
  interleave (two-sided Mann–Whitney 3v3, **p = 1.0000**). **The module-level reading is removed.** The
  arithmetic +0.2895 is correct; its *interpretation* as "MHC-I rises" is what was withdrawn. **Do not quote
  +0.2895 as a standing positive.**
- Also **not rescued, and relevant because *PSMB8/9* are two of the four EZH2i-releasable genes:**
  `L-D1-LOADING-SPLIT` fell **0.50 → 0.20** on night 14 when its pre-registered falsifier fired in
  GSE295623/GSE295624 (HEK293T, HA-CIC::DUX4 vs empty vector). **The bound that keeps it off zero:** HEK293T
  does not express the immunoproteasome (*PSMB8* absent, *PSMB9* below floor), so the refutation is **silent on
  the immunoproteasome half**.

### Thread 4 (not a challenge — the leg that gained the most, and that neither challenge touches)

On the **D1 branch the lever may be a transactivator, not chromatin.** `L-D1-MHCI-chromatin` (0.55,
`CORROBORATED` nights 6 and 9, **explicitly NOT promoted**): class-I **promoters look competent** —
*HLA-B* carries H3K4me3 in **0/3** primary tumours and **0/4** cell-line samples as the **least-active** gene,
while *NLRC5*'s own promoter is **open in 7/7** — yet the presentation module is transcriptionally **low**
(`L-D1-MHCI`, 0.90, `CORROBORATED` nights 5 and 10; `Preclinical-Cell` + `Mechanistic`, Ewing comparator, no
protein, no surface peptide–MHC). If both hold, **a PRC2 inhibitor is acting on a repressive mark that branch
may not be using.**

The transactivator axis gained its **first functional evidence this window, off-lineage**
(`L-V34-NLRC5-FUNC`, **0.88**, nights 13–14):
- GSE202852 (EndoC-βH1, a **pancreatic β-cell line — P3/P4**; siNLRC5 vs siCT, 6 paired replicates): **all nine**
  class-I module genes fall, module median **−0.8307** vs housekeeping **0.0111**, at the **0.00th percentile of
  10,000 random 9-gene panels**, *TAP1* **−0.9220**, *PSMB9* **−1.0383**, and it is **not** a general interferon
  collapse (*STAT1* flat, −0.0118).
- GSE233194 (mouse B16F10, *NLRC5* **activation** — **P4**): class-I module **+2.086** in the TDMa arm **while the
  interferon programme falls** (*Oas1a* −3.948, *Stat1* −1.422; 6/6 sign agreement) — which no bystander effect
  produces.
- **Sarcoma-lineage, abstract level only:** PMID **40820374** (*Scand J Immunol* 2025) — *Nlrc5*⁻/⁻ mice show
  increased propensity to MCA-induced **fibrosarcoma**, higher growth rate and significantly reduced survival vs
  wild-type (*Rag1*⁻/⁻ controls similar), and lines from *Nlrc5*⁻/⁻ tumours were **not immunoedited**.
  **Mouse, chemically induced, fibrosarcoma not round-cell → P2/P3**; full text paywalled (403), `[VERIFY]`
  cleared for **abstract-level claims only**.
- ⚠ **`L-V34-NLRC5-SARCOMA-GAP` (0.90, `STALLED`): no *NLRC5* perturbation exists in ANY sarcoma model in
  ENCODE, LINCS or GEO** — searched by name with counts. Not searched: unpublished laboratory data.
  `L-V34-NLRC5` itself is **0.65**, and its claim is that *NLRC5* is **low in this family, not lowest** (against
  Ewing it is flat).

### Framing block that V4 must carry verbatim — this bridge is a TRADE-OFF, not a win

> **Raising *HLA-B* removes a missing-self signal.** The *ULBP* cluster is also PRC2-marked and also rises
> (*ULBP1* +0.71 / +0.50, *ULBP2* +1.03, *ULBP3* +0.36 / +1.18), as does ***HLA-E*, the NKG2A brake**
> (+0.65 in RDES). EZH2 inhibition does not simply "make the tumour visible": it **re-routes the kill
> mechanism**, from NK missing-self toward CD8/NKG2D, while partly arming the NKG2A brake. **Which arm
> dominates is unknown and unmeasured** — **confidence 0.70 that the direction of the trade-off is real; no
> confidence is offered on the net.** (Sources: `protocol-v5.md` §5 item 3; `findings-ranking.md`; Sim 17 §4f.
> **Ewing / P1 — two EWSR1::FLI1 lines, RDES and SKES1, one night, `Preclinical-Cell`.**)

The sentence "EZH2i restores immune visibility" is **superseded and must not be reproduced.** The same
trade-off logic applies in principle to **any** agent that raises class-I **and** NKG2D-ligand / *HLA-E*
transcription together — including the HDACi/DNMTi interferon route, where it is **unmeasured, not absent**
— but it has been **measured only for EZH2 inhibition, in two Ewing lines**.

### ADR-0029 constraint on everything above

The DepMap "round-cell" set is **24 Ewing + 3 CIC-DUX4 lines pooled**, and the harder constraint found this
run: **none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix at all (n = 0)**. Therefore **every
CRISPR number in this vector is an Ewing-proxy P1 number**, and any unsplit expression claim against the
pooled cohort reads as an **Ewing / P1** claim. Applied to this section:
- `L-V34-HLAB` (H3K27me3 preferentially marks *HLA-B*; 0.90): **18 Ewing / EWSR1::ETS lines — Ewing / P1**, no
  CIC-DUX4 line in any of the three qualifying nights.
- `L-V34-HLAB-fn` (EZH2i raises *HLA-B*; 0.80): **two Ewing lines, one night — Ewing / P1.**
- **"Fusion-agnostic" here describes the mechanism class (acts on host chromatin), NOT a verified property of
  the effect in this phenotype.** For the EZH2i → class-I claim it was checked on the **Ewing branch only**; on
  the CIC-DUX4 branch it is **unchecked, and the one piece of chromatin evidence argues against it.**
- Releasable set under EZH2i: **{*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}**. Unmarked set:
  **{*HLA-A*, *HLA-C*, *B2M*, *HLA-E*, *NLRC5*}**. `L-V34-HLAB-spec` is **KILLED** as an *HLA-B*-specific
  claim. Related kills **not to be restated as live**: `L-V34-NLRC5-sep` (direction was wrong — *HLA-B* is the
  **most** *NLRC5*-coupled member, partial ρ 0.607) and `L-V34-HLAB-tissue` (the chromatin preference does
  **not** transfer to transcript in primary tissue: *HLA-C* is lowest in 5/7 primary Ewing tumours, *HLA-B* in
  2/7).

### Candidate table (revised)

Directness rung per `docs/10`; **this phenotype has no P0 anchor.** CIC-DUX4-direct evidence is discounted to
the D1+D2 posterior (~0.42), not excluded. F-bands and attrition reasons per ADR-0003/0013.

| Rank | Candidate | Documented MHC-I effect | Tier | Directness / branch | Driver tag | Trade-off / constraint | F-band + R-reason (live) |
|---|---|---|---|---|---|---|---|
| **1** | **p300/CBP inhibition** (inobrodib/CCS1477, TT125-802; dCBP-1 and BT-O2C as tool degraders) | Mouse CIC::DUX4 model (imChCDS): genetic CIC::DUX4 inactivation **or** P300/CBP inhibition "restores MHCI expression", cold→hot microenvironment (PMID 41299516, abstract level) | `Preclinical-Animal` | **CIC-DUX4-direct, discounted (~0.42); mouse; D1 only** | **fusion-contingent** (the p300 dependency is the fusion's) | Repository in-silico support **FELL** night 13 (`L-D1-CAUSAL` 0.45→0.25, `K-37-B1` fired). Class-I readout method unverified — `[VERIFY]` full text. **Antagonises the retinoid track (Thread 2, `Mechanistic`).** Does not apply to D4/D5 (~58% of posterior) | **F3** — `NCT04068597` inobrodib RECRUITING, `NCT07772024` phase 3 myeloma RECRUITING, `NCT03568656` COMPLETED, `NCT06403436` COMPLETED. **No p300/CBP trial has a sarcoma arm.** R0 for sarcoma (never built) |
| **2** | **EZH2 inhibition** (tazemetostat as the tool compound only; class successors) | *HLA-B* +1.15 / +3.54 log₂, two Ewing lines; module-wide (*TAP1*, *PSMB8/9* marked); **interferon mediation tested and REJECTED** (median IFN log₂FC +0.08 / +0.18) | `Preclinical-Cell` | **P1 (Ewing only, two lines, one night); NONE on D1** | **fusion-agnostic in mechanism class, branch-contingent in effect** | **Trade-off (block above).** **On D1 possibly the WRONG TOOL** (`L-D1-MHCI-chromatin`). Transcript only. Class-level safety argument (PMID 42599162, `Mechanistic`) | **F5-global** (tazemetostat: FDA approval withdrawn eff. 2026-06-22; no EU MA ever; never any round-cell indication) — **R2 + R4**, NOT R1. **F3** for successors, none with a sarcoma arm |
| **3** | **HDAC inhibitors** (vorinostat, romidepsin, entinostat, belinostat) | Human sarcoma lines: decitabine + entinostat **increased MHC I** (PMID 42368028 — **bioRxiv preprint, not peer-reviewed, lines unnamed in abstract**); glioma lines (PMID 31737100); osteosarcoma HDAC3–NCOR1–RUNX2 repression of type-I IFN, HDAC3i + anti-PD-1 regression in syngeneic mice (PMID 42678247) | `Preclinical-Cell` / `Preclinical-Animal` | **P2 (non-round-cell sarcoma) / P3**; **no Ewing or CIC-DUX4 MHC-I measurement found** | **fusion-agnostic** (host chromatin; effect on either branch unmeasured) | Interferon/viral-mimicry route is **ligand-agnostic** — it also raises **PD-L1/PD-L2** (42678247) and, by the EZH2 analogy, possibly NKG2D ligands and *HLA-E*. The trade-off here is **unmeasured, not absent** | **F4** for sarcoma use (approved for T-cell lymphomas only). Paediatric sarcoma trials: `NCT04308330` (vorinostat + VIT, incl. Ewing, RECRUITING), `NCT07888114` (entinostat, PAX-fusion STS, RECRUITING), `NCT03838042` INFORM2 ACTIVE_NOT_RECRUITING |
| **4** | **DNMT inhibitors** (decitabine, azacitidine, guadecitabine) | Same preprint (42368028, mouse KP Sarc + human lines); breast: guadecitabine + IFN-γ (PMID 29339738); MPNST: decitabine raises **immune-response genes** without direct killing, azacitidine is directly cytotoxic (PMID 42552623) | `Preclinical-Animal` / `Preclinical-Cell` | **P2 / P3**; none on either branch | **fusion-agnostic** (host methylome) | **Do not pool the two nucleosides — they hit different targets** (42552623). Hypomethylation alone is **not** cytotoxic in a PRC2-deficient sarcoma | **F4** for sarcoma use (MDS/AML approvals). **No DNMTi trial in round-cell/CIC sarcoma found** (CT.gov Ewing × DNMTi returned only `NCT01241162`, COMPLETED) |
| **5** | ***NLRC5* transactivator restoration** | Off-lineage functional: all nine class-I genes fall on knockdown (EndoC-βH1), module **+2.086** on activation with interferon **falling** (B16F10); sarcoma-lineage mouse immunoediting phenotype (PMID 40820374, abstract level) | `Preclinical-Cell` / `Preclinical-Animal` | **P3/P4 off-lineage; P2/P3 sarcoma-lineage mouse; none in round-cell** | **fusion-agnostic as a target**; the *rationale* for prioritising it is **D1-branch-contingent** | **Not a drug — a target and a discriminating perturbation.** No *NLRC5* perturbation exists in any sarcoma model in ENCODE/LINCS/GEO (`STALLED`, searched by name) | **F5 / concept-only — R0 (never built).** No clinical agent exists |
| **6** | **BET inhibitors** | Context-dependent direction; **still the weakest class for MHC-I** | `Preclinical-Cell` | P3 | **fusion-agnostic** mechanism | Nothing this window changes it. Rationale lives in V1 / synthetic-lethality. **⚠ The BET/EZH2/CDK4-dependence-in-CIC-DUX4 claim it rested on is RETRACTED — see Corrections** | **F3** — both BMS-986158 trials **COMPLETED** (`NCT02419417` 2022-05-23, `NCT03936465` 2024-10-01) |
| **7** | **Sulforaphane / butyrate / EGCG / curcumin** (dietary) | **No measurement of tumour MHC-I after dietary exposure in any tumour type located** (0-record PubMed query, named in the specialist file) | `Mechanistic` | P4 | **fusion-agnostic** | Exposure-unestablished; quantified concentration mismatch (EGCG peak plasma ≈ 0.17 µM vs cell-free Ki 6.89 µM) | n/a — **DIETARY TRACK**, adjunctive at best |

### What a V4 reader MAY and MAY NOT build on

**May build on:**
1. **The trade-off framing, verbatim.** Any class-I-raising epigenetic agent should be modelled as
   **re-routing** NK→CD8/NKG2D while partly arming the NKG2A brake, not as restoring visibility. Measured for
   EZH2i in two Ewing lines; **direction 0.70, no confidence on the net.**
2. **The existence of an epigenetic class-I-raising route in sarcoma lineages other than round-cell**
   (HDACi/DNMTi, P2, one of the two key papers a preprint) and in **two Ewing lines** (EZH2i, P1).
3. **One branch-direct animal statement** that p300/CBP inhibition restores MHC-I in a CIC::DUX4 model
   (PMID 41299516), **at 0.25, abstract level, D1 only**.
4. **The NKG2A/*HLA-E* and NKG2D/*ULBP* co-movement** as a concrete, testable V4 design constraint — this is
   the most actionable thing in this section for V4 experiment design.
5. **The honest regulatory picture**, which bounds every combination design: no EZH2i, p300/CBPi, HDACi or
   DNMTi has a **sarcoma arm** anywhere, and tazemetostat is not an option in any jurisdiction.

**May NOT build on:**
1. **"EZH2i restores MHC-I in this tumour."** Never measured on either leading driver branch; on D1 the
   chromatin evidence argues the lever is wrong.
2. **The +0.2895 p300/CBP class-I module rise as a standing positive.** Removed on night 13 (`K-37-B1` fired).
   Quoting it without the fall is a misrepresentation.
3. **PMID 41299516 as a rescue of `L-D1-CAUSAL`.** It is an independent statement in the same direction; it is
   carried at **0.25** and does not restore the in-silico number.
4. **Any surface-protein claim.** **Every MHC-I statement in this vector is transcript or chromatin.** There is
   no surface peptide–MHC measurement anywhere in it. A V4 design that assumes surface class-I is assuming a
   step this vector has never measured.
5. **Additivity of p300/CBP inhibition with a retinoid differentiation arm** — expected antagonism, Thread 2.
6. **Any CRISPR-derived "round-cell" dependency as a CIC-branch statement.** n = 0 CIC-DUX4 lines in the DepMap
   CRISPR matrix; all of it is Ewing-proxy P1.
7. **Tazemetostat as an available priming agent**, in any jurisdiction, for any purpose.

**Nothing in this section is a testing or treatment recommendation, and nothing in it is specific to any
person.**

---

## DIETARY TRACK — adjunctive at best, and one arm now carries a counter-signal

**Separated from the clinical/experimental track deliberately.** In V3 the power sits in the clinical track;
the dietary track is **adjunctive at best, and this run it got weaker, not stronger.** Every entry is a
statement about a compound class in the literature, not about anyone's intake. No doses. No preparation
advice. No timing.

| Entry | Mechanism (molecular) | Tier | Directness | Evidence in this tumour | Driver tag | Concentration mismatch (the governing fact) |
|---|---|---|---|---|---|---|
| **Vitamin D — deficiency correction** | 25-OH-D substrate for local CYP27B1 → 1,25(OH)₂D → VDR/RXR on VDREs (p21, p27, differentiation genes); effect expected only where substrate is limiting | `Mechanistic` + `Dietary-Observational` | **P4** (host-level) | **None direct.** Sarcoma data are thin and cross-sectional: deficiency 28% of 25 sarcoma patients vs 19% of 48 benign, **not significant** (PMID 25667508); low 1,25(OH)₂D in a 331-patient series, falling with progression (PMID 39207640 — abstract gives units as nmol/L, **not the usual scale for 1,25(OH)₂D; `[VERIFY]` before reuse**) | **fusion-agnostic by construction** (host exposure; no tumour-expression claim) | Supplements raise **25-OH-D** (substrate), not circulating calcitriol, which is tightly regulated. Circulating 1,25(OH)₂D median **46.2 pg/mL ≈ 0.11 nM** (PMID 41427056) vs sarcoma-cell-active **10 nM–200 nM** → **≈90× to ≈1,800× short.** **No human PK exists that would deliver 10–200 nM calcitriol to a tumour by dietary vitamin D3.** |
| **Vitamin D — high-dose supplementation** | Same axis pushed past replete; receptor-occupancy saturation `[no direct citation; inferred from receptor pharmacology]` | **`Clinical-Trial` — NEGATIVE** | P3–P4 | None | fusion-agnostic by construction | **This arm has now failed in randomized trials.** **SOLARIS** (PMID 42545685, *JAMA* 2026, phase 3, n = 455, metastatic CRC): median PFS 11.8 vs 10.3 months, 1-sided log-rank **P = .25**; ORR 51% vs 44% (P = .12); OS 25.6 vs 27.0 (P = .66) — **primary endpoint not met**, in a trial run *because* a phase 2 suggested benefit. **ViDMe** (PMID 38913652): resected melanoma, RFS HR **1.27 (0.79–2.03)**, P = 0.32. **D-Health** (PMID 40096917, n = 21,308): cancer incidence HR **1.02 (0.95–1.10)**. **VITAL** (PMID 30415629). UK-Biobank emulation finds the association **only in insufficient/deficient, not replete** (PMID 43014140, observational). A 42-patient preoperative RCT shifted immune composition but **tumour VDR expression FELL** and the spatial profile was "predominantly repressive" (PMID 42417469) |
| **Dietary vitamin A / β-carotene — whole food** | BCO1 cleavage of β-carotene → retinal → RA; regulated and saturable; preformed retinol from liver/egg yolk/dairy fat/oily fish | `Dietary-Observational` / `Mechanistic` | **P4** | None | fusion-agnostic by construction | Endogenous plasma all-*trans*-RA ≈ **4.5–5.1 nM** (PMID 12512741) vs **5–10 µM** active in the Ewing line (PMID 38785514) → **≈1,000–2,200× short.** **The largest mismatch in the whole vector.** |
| **Isolated β-carotene ± retinyl palmitate supplements** | Same substrate, supraphysiologic and isolated; proposed pro-oxidant / smoke-context mechanism | **`Clinical-Trial` — DOCUMENTED HARM** | P4 | n/a | fusion-agnostic by construction | **Load-bearing counter-example, re-verified against the primary abstracts this run. ATBC** (PMID 8127329, 29,133 male smokers, β-carotene 20 mg/day as administered): lung-cancer incidence **+18% (95% CI 3–36%)**, total mortality **+8% (1–16%)**; the excess held **across tar and nicotine strata** (PMID 29889248); at 18-year follow-up β-carotene recipients' prostate-cancer mortality RR **1.20 (1.01–1.42)** (PMID 24338499). **CARET** (PMID 8602180, 18,314 smokers/former smokers/asbestos-exposed, β-carotene 30 mg/day + 25,000 IU retinyl palmitate): lung cancer RR **1.28 (1.04–1.57)**, all-cause death RR **1.17 (1.03–1.33)**, lung-cancer death RR 1.46 (1.07–2.00); **stopped 21 months early.** **SELECT** post-intervention (PMID 42581651, 2026): selenium arm, higher long-term risk of Hodgkin lymphoma, myeloma, ALS from few cases — **selenium's window is narrow.** "Natural = safe" is asserted nowhere in this vector |
| **Butyrate via dietary-fibre fermentation** | SCFA from bacterial fermentation of resistant starch/inulin; class I/IIa HDAC inhibition ≥0.1 mM → histone hyperacetylation, differentiation-gene re-expression; also GPR43/109A | `Preclinical-Cell` / `Preclinical-Animal`; **plus a pro-metastatic signal** | **P2** (osteosarcoma) / **P4** (systemic exposure) | None direct. Ewing SK-ES-1/RD-ES: butyrate synergised with zoledronic acid and with doxorubicin/etoposide/vincristine (PMID 24316794) — **concentrations not in the abstract, `[VERIFY]`** | fusion-agnostic by construction; **tumour-intrinsic response UNCHECKED on both branches** | **Two things changed this run.** (1) The June "plasma butyrate ~1–13 µM" figure is **WITHDRAWN** (no pinned source). Replacement bracket: total plasma SCFA **60.0 ± 45.9 µM, 93% acetate** (PMID 38827233) ⟹ propionate+butyrate ≈ **4 µM** by subtraction — an **upper bound**, so the true gap is larger — against **0.1–1 mM** active in SaOS-2 (PMID 29363375) → **≥25–250×**. Inulin 30 g/day × 7 days raised plasma butyrate 34% **in older adults only** (PMID 40274191); three cereal fibres gave **no significant change** and about **half of participants had minimal increase** (PMID 40498116); SCFA delivered to the **small intestine** gives higher circulating SCFA than the **same dose to the colon** (PMID 42575284) — i.e. colonic fermentation is the *low*-systemic-exposure route. (2) **A counter-signal in a lung-metastasising bone sarcoma:** intratumoral-microbiome butyrate **promoted pulmonary metastasis in osteosarcoma** via Wnt/β-catenin (U2OS, 143B, MG-63; accelerated in vivo) — **PMID 40759300.** The index phenotype's relapses are pulmonary. This is not a finding in this tumour, but **it removes "benign" from the dietary arm.** Direction is tumour- and compartment-dependent (opposite direction in pancreatic cancer, PMID 43098970, title only) — which is itself the finding |
| **Sulforaphane** | Class-I HDAC protein depletion via 14-3-3/Pin1-mediated corepressor dissociation (PMID 21624135); HDAC inhibition in prostate/colon lines (PMID 15313918, 16280330) | `Preclinical-Cell` (+ human PBMC pharmacodynamics) | P4 | None | fusion-agnostic | **Human pharmacodynamics stop at blood:** one sprout serving inhibited HDAC activity in **PBMC** at 3 and 6 h (PMID 17259330) — **no tumour tissue, no MHC-I readout.** Cell-line effects used low-to-mid µM **sustained over days**; food exposure is transient. Chemistry: sulforaphane does not pre-exist in the plant — it is formed from glucoraphanin by myrosinase, which heat inactivates (PMID 41692762 shows exogenous myrosinase raises bioavailability). *Stated as food chemistry, not as preparation advice.* |
| **EGCG** | Reported competitive DNMT inhibition, **Ki 6.89 µM in a cell-free assay**; silenced-gene reactivation at ~5–50 µM over days (PMID 14633667) | `Preclinical-Cell` | P4 | None | fusion-agnostic | **Quantified:** peak plasma EGCG after a single oral green-tea dose in eight volunteers **77.9 ± 22.2 ng/mL** (PMID 12376503) = **≈0.17 µM** (÷458.4 g/mol; conversion declared) — **≈40× below the Ki**, 30–300× below the cell-line working range, with wide inter- and intra-individual variation |
| **Curcumin (± piperine)** | Broad polypharmacology; **the BRD4/H3K27ac claim still has NO located primary source** | `Preclinical-Cell` | P4 | None | fusion-agnostic | Bioavailability-limited; the Shoba 1998 caveat lives in V1. **`[VERIFY]`** |

**Dietary-track chemo-interaction screen (`sarcoma-chemo-interactions`; class-level pharmacology, NOT applied
to anyone's medication list).** The VDC/IE backbone is vincristine, doxorubicin, cyclophosphamide,
ifosfamide, etoposide; CYP3A4 activates ifosfamide/cyclophosphamide and clears
vincristine/etoposide/doxorubicin.
- **Vitamin D / calcitriol — the one positively documented axis in this track.** **CYP3A4 INDUCTION is
  documented:** 1α,25(OH)₂D₃ raised CYP3A4 expression and midazolam 1′-hydroxylation in human hepatocytes
  (2D and 3D) — **PMID 35184385, `Preclinical-Cell`**; CYP3A4 is the principal VDR-regulated
  drug-metabolising enzyme in intestine (review PMID 35654576). P-gp **not screened** this run (June's
  animal ileal-transport source not re-retrieved, `[VERIFY]`). SOLARIS reported no meaningful difference in
  grade ≥3 events between arms (PMID 42545685). Hypercalcaemia boundary marker: a **case report** (n = 1) of
  calcitriol-induced hypercalcaemia at 89 pg/mL (PMID 31967061).
- **Retinoids / vitamin A / β-carotene:** no CYP3A4 or P-gp interaction found in the query run (30 records
  scanned); whole-food carotenoid not specifically studied. ROS axis: an observational breast-cancer cohort
  (n ≈ 2,300) associated **antioxidant supplement** use with poorer prognosis (PMID 38307727,
  `Dietary-Observational`, hypothesis-grade). Pharmacologic retinoids carry teratogenic-class label
  warnings (label body not read).
- **Butyrate / dietary fibre:** no CYP3A4, P-gp or ROS-axis interaction found in the query run (30 records).
  In vitro synergy with doxorubicin/etoposide/vincristine in two Ewing lines (PMID 24316794,
  **concentrations not in abstract**). GI tolerability of high-fibre intake during mucotoxic chemotherapy is
  a practical, non-PK consideration `[no citation retrieved]`.
- **Sulforaphane:** CYP3A4 — *no strong documented dietary-level modulator found in the sources checked*
  (8 records, all reviews/nanocarrier papers); P-gp not established; Nrf2-activating rather than a direct
  scavenger. **`[VERIFY]`; not a pharmacist-level review.**
- **EGCG:** a 4-week supplement-level green-tea-catechin intervention in 42 healthy volunteers did **not**
  alter CYP1A2/2D6/2C9 phenotype indices and raised buspirone AUC ~20% (p = 0.01), read by the authors as a
  small CYP3A4 reduction and "not likely" clinically significant (PMID 17164372); an RCT found **no change
  in endoxifen exposure** with green-tea capsules (PMID 32803636). **Documented-harm note:** high-dose
  green-tea extracts carry a hepatotoxicity signal in the clinical literature — not re-searched, `[VERIFY]`.
- **Curcumin / piperine:** CYP3A4 / P-gp modulation reported broadly; anti-platelet activity relevant around
  surgery. **`[VERIFY]`;** V1 is the home for the full screen.

> **Routing, not a disclaimer.** Any question about an actual regimen belongs with the treating oncologist
> and hospital pharmacist, who hold the full medication list, organ function, cycle timing, and the
> authority to act. This repository holds none of those (`SCOPE.md`).

**Net dietary-track statement:** the dietary chain — weak HDACi/DNMTi → acetylation/methylation →
differentiation or MHC-I — has **no human tumour readout at any exposure, in any tumour type**, and the
mismatches are one to three orders of magnitude. **Nothing in this track is a dietary recommendation.**

---

## CLINICAL / EXPERIMENTAL TRACK

**`Clinical / Experimental — not naturally achievable; for awareness only.`** Everything below is for
molecular-tumour-board discussion and challenge, never for action. F-bands and R-reasons are from live
verification on the dates stamped; they are **perishable**.

### Block A — Differentiation therapy (Differentiation specialist)

**The headline is a negative, and it is the honest one:** there is **no evidentiary bridge from
differentiation therapy to this phenotype**, and this run bounded it better rather than opening it.

| Entry | Mechanism (molecular) | Tier | Directness | Driver tag | F-band + R-reason (live 2026-12-26) |
|---|---|---|---|---|---|
| **ATRA / RAR agonism as a strategy class** | RARα ligand binding displaces NCoR/SMRT–HDAC corepressors; in solid tumours acts via RAR/RXR transcription, p21 induction, stemness suppression | **`Established` (APL only)** / **`Theoretical` (this phenotype)** | APL **P4**; Ewing SK-ES-1 **P1, Ewing-only**; RMS **P1**; neuroblastoma **P3**; synovial **P2** | **UNCHECKED on the CIC-DUX4 branch — read and write as an Ewing / P1 claim** | Tretinoin: **F1 as a drug, but `Established` for APL ONLY** (openFDA 2026-12-26: generic capsules, ANDA 201687, ANDA 208279; indication = APL with t(15;17)/PML-RARα). **No sarcoma indication anywhere.** EU status **BLOCKED (HTTP 403)** — `[VERIFY]`, no EU claim made |
| **Retinoid trials that exist in sarcoma** | — | `Clinical-Trial` | P1–P2, **not round-cell** | fusion-agnostic registration, wrong lineage | **`NCT07355855`** ATRA + VAC, **rhabdomyosarcoma**, phase 2, RECRUITING (start 2026-09-10, last update 2026-11-27) → **F2 for RMS**; **`NCT06528769`** ATRA + cemiplimab, **leiomyosarcoma**, phase 2, RECRUITING → F2. **Neither is Ewing / round-cell / CIC.** **`NCT02712905`** (LSD1i ± ATRA; Ewing was an expansion cohort of the *monotherapy* part) **TERMINATED, why-stopped "Strategic Business Decision" → R5 commercial, carries NO negative biology.** **`NCT00217412`** (SAHA → SAHA + 13-*cis*-RA, paediatric solid tumours) COMPLETED 2014 |
| **Fenretinide** | ROS from mitochondrial complex II → dynamin-dependent non-apoptotic death; in Ewing, death is **attenuated when EWS-FLI1 is knocked down** and **absent for EWS-ERG lines** | `Preclinical-Cell` | **P1, EWS-FLI1 only** | **🔴 FUSION-CONFIRMED ONLY (EWS-FLI1, not even EWS-ERG).** Must not be carried as applying to a fusion-unresolved tumour | openFDA `generic_name:"fenretinide"` returned **NOT_FOUND** — a search statement, not proof of absence. **No sarcoma/Ewing fenretinide trial returned.** No F-band asserted |
| **Differentiation + epigenetic combinations** (RA + EZH2i / HDACi) | Epigenetic de-repression of RAREs; in synovial sarcoma SS18-SSX → PRAME → PRAME–RARα–EZH2 complex represses RA targets, and EZH2i + ATRA reconstitutes RA signalling → senescence | `Preclinical-Cell` | RMS **P1**, synovial **P2**, Ewing HDACi **P1** | **🔴 FUSION-CONFIRMED ONLY in every source** (PAX3-FOXO1; SS18-SSX; EWS-FLI1) | No round-cell or CIC retinoid-plus-epigenetic combination exists. PMID 37858275 (RMS), 39550391 (synovial), 43173910 (non-APL AML: **modest, donor-dependent CD11b; authors state it does NOT establish restored retinoid signalling**) |
| **Calcitriol / vitamin D as a pharmacologic agent** | VDR/RXR → VDRE; osteosarcoma calcitriol → SNAI2↓, EMT/NMD reprogramming; embryonal RMS (patched mouse): Hedgehog inhibition + in vivo differentiation | `Preclinical-Animal` / `Preclinical-Cell` | **P2**; **none in Ewing, round-cell or CIC-DUX4** | fusion-agnostic mechanism; **tumour response unchecked** | Calcitriol labels (openFDA 2026-12-26) open with secondary hyperparathyroidism / renal-failure bone disease — **no oncology indication in what was read.** **No registered interventional study of vitamin D, butyrate or dietary fibre as a *treatment* in Ewing/round-cell/CIC sarcoma was returned** (CT.gov v2; EU CTIS and WHO ICTRP/ChiCTR **not searched** — a block statement about one registry and two query formulations, ADR-0026) |

**The case-fit question, stated honestly in both directions (this is the most useful thing in the block).**
`CASE-BASELINE.md` §4: chemotherapy has solved the cycling, chemo-sensitive **bulk** twice; the unsolved
problem is the **relapse-seeding reservoir**. A differentiation argument reads both ways and **neither
reading is measured**:
- **Direction A (why it could matter more than cytotoxicity):** alkylator and topoisomerase efficacy needs
  S-phase transit and damage sensing; a quiescent cell is largely outside both. A differentiation mechanism
  does not require cycling — its target is the *reversibility* of the state. The strongest non-empty
  argument for the class is **the one randomized retinoid result in a solid-tumour minimal-residual-disease
  setting**: 13-*cis*-RA after consolidation in high-risk neuroblastoma, 3-year EFS **46 ± 6% vs 29 ± 5%,
  P = 0.027** (PMID 10519894, `Clinical-Trial`, **P3** — named mechanism, different tumour, not a sarcoma,
  not a fusion disease). A 2026 unanchored cohort comparison is **inconclusive** (EFS HR 0.92, 95% CI
  0.31–2.73; OS HR 1.95, 0.46–8.20; PMID 42940006), and a 2026 review calls ATRA's solid-tumour immune
  effects **context-dependent with "mixed clinical results"** (PMID 42978914).
- **Direction B (why it could be irrelevant or harmful), which the assembled evidence leans toward:**
  1. **Differentiation markers are not proliferative exit.** In rhabdomyosarcoma ATRA slowed proliferation
     and promoted a myogenic phenotype in vitro but **failed to delay relapse in an MRD xenograft**, and the
     recurrent tumours "showed evidence of enhanced muscle differentiation" — the authors attribute it to
     **arrest being uncoupled from the pro-differentiation effects** (PMID 21755593, `Preclinical-Animal`,
     **negative**, P1). A differentiated-looking cell that still divides is a persister-compatible state.
  2. **The measurement base is the bulk, not the reservoir.** In Ewing SK-ES-1, RA (5–10 µM, 7 days) raised
     p21, lowered SOX2 and tumorsphere formation — **and at 10 µM RAISED CD99** (PMID 38785514, full-text
     methods retrieved). CD99-high is the marker of the chemo-sensitive bulk that every established line
     over-represents, so a retinoid screen on those lines can show the drug moving cells *toward the state
     the lines already occupy*, and says nothing about the CD44-high / CD99-low compartment.
  3. **Retinoid response is chromatin-gated.** In non-APL AML, retinoic-acid response elements "remain
     closed by chromatin-based repression" (PMID 43173910). A reversible-epigenetic reservoir is by
     definition a different-accessibility state; whether its RAREs are open is **unmeasured**.
  4. **Reversible-state agents can cut the other way** — the butyrate pulmonary-metastasis signal above.
- **Concentration mismatch kills the dietary version outright and bounds even the pharmacologic one.** RA
  active in SK-ES-1 = **5–10 µM**; endogenous plasma all-*trans*-RA ≈ **4.5–5.1 nM** (≈1,000–2,200× short);
  **pharmacologic** ATRA peak in 14 children with APL on a reduced schedule = **28.6–513 nM** (PMID
  12652617) — still **≈10–350× below** the cell-line-active range, and plasma levels **fall progressively**
  under continuous dosing via inducible CYP catabolism (PMID 8230282; CYP26 review PMID 42023600). June's
  "~1 µM clinically achievable ATRA" is **not reproduced and is `[VERIFY]`.** Adult values not retrieved.

### Block B — Junction-directed constructs, degraders and the registered trial landscape (PROTAC/ASO specialist)

#### B1. The junction-directed answer, unchanged since June — and the HOLD stands

> **No published or registered CIC-DUX4 ASO, siRNA, shRNA or junction-directed construct exists in the
> record searched.** Tier for any such construct: **`Theoretical`. F5, R0. 🔴 DRIVER-CONTINGENT HOLD
> (fusion-confirmed only).** These are **not presented as recommendations**, per the standing instruction.

**Searched (ADR-0026 — a block statement, never a claim that none exists).** PubMed live via
`pubmed_fetch.py --require-abstract`: `("CIC-DUX4" OR "CIC::DUX4" OR "CIC-rearranged sarcoma") AND
(antisense OR oligonucleotide OR siRNA OR shRNA OR "RNA interference" OR junction OR "fusion-specific")`
→ **5 records (36849535, 29104083, 28643791, 27879517, 26752546), none an oligonucleotide.**
ClinicalTrials.gov: conditions CIC-DUX4 / CIC-rearranged / Ewing-like / round cell; terms CIC-DUX4,
CIC::DUX4, capicua; interventions (antisense, ASO, oligonucleotide, siRNA, RNAi) × (sarcoma, Ewing) →
2 irrelevant hits. **Not searched: bioRxiv/medRxiv, patents, conference abstracts, company pipelines.**

**Why the hold is structural, not administrative.** The CIC-DUX4 junction is variable at the nucleotide
level across patients, so a junction ASO is **per-patient by construction** — and this phenotype has no
confirmed fusion, so **there is no target sequence to design against.** Precedent that individualised ASOs
can be built at all: milasen (PMID 31597037, *NEJM* 2019 — a neurological indication, a different delivery
problem). **What would release the hold: long-read WGS + RNA-seq resolving a junction** (top EVSI, Sim 8).

**Closest published analogue, a different fusion:** `NCT02736565`, pbi-shRNA EWS/FLI1 Type 1 lipoplex
(Gradalis), targeting the **type-1 EWS/FLI1 junction transcript** — **COMPLETED, phase 1, n = 7, NO RESULTS
POSTED** (last submit 2023-11-09); preclinical PMID 27166877. No clinical-results publication found.
`Clinical-Trial` (phase 1, no readout), **P1, 🔴 fusion-confirmed only.** *(Note: PMIDs 36780200, 27109631,
28338569 are a different Gradalis construct and are not this agent.)*
Also fusion-contingent: **EB-TCIP** (PMID 41307210, *JACS* 2025) — chemically induced proximity that
**rewires** rather than degrades a fusion; EWS::FLI1 context, **not CIC-DUX4**; F5/R0, P1.

#### B2. p300/CBP — the clinical-stage node, separated from the in-silico lead

| Agent | Modality | Evidence on this branch | Registry (live 2026-12-26) | Tier | F / R | Directness | Driver tag |
|---|---|---|---|---|---|---|---|
| **iP300w** | Tool inhibitor | CIC-DUX4 requires P300/CBP; iP300w suppresses CIC-DUX4 activity and xenograft growth (PMID 34642317, *Oncogenesis* 2021 — **full text read**) | not clinical | `Preclinical-Animal` | F5 / R0 | **CIC-DUX4-direct (≈0.42 weight)** | CDS-direct only; applicability to a D4 phenocopy **unchecked** |
| **BT-O2C** | **Published p300 degrader** | Cytotoxic in CDS lines (**IC₅₀ 152–221 nM**); reduces ETV1/4/5 (PMID 40093518, *RSC Med Chem* 2025) — **this, not dCBP-1, is the real CIC::DUX4 p300-degrader datum** | not clinical | `Preclinical-Cell` | F5 / R0 | CIC-DUX4-direct | as above |
| **Inobrodib (CCS1477)** | Bromodomain inhibitor | None direct | `NCT04068597` haem P1/2 **RECRUITING** (upd 2026-06-19, n ≈ 250, primary completion 2027-03-31); `NCT03568656` solid tumours **COMPLETED** (upd 2026-09-01, n = 219; **results posted 2026-09-25 — UNREAD, `[VERIFY]`**); **`NCT07772024` myeloma phase 3 RECRUITING** (2026-11-19, new since June); `NCT07096778` myeloma P2 RECRUITING | `Clinical-Trial` | haem **F3**; **this phenotype F3/F4** (solid-tumour study closed, **no sarcoma arm**) / **R0 for sarcoma** | P3/P4 | fusion-agnostic *mechanism*; CDS-dependence unchecked on other drivers |
| **TT125-802** | CBP/p300 bromodomain inhibitor | None direct | `NCT06403436` **COMPLETED** (P1, n = 45, completion 2026-06-30, last submit 2026-07-06, **no results posted**) | `Clinical-Trial` | F4/F3 / **R0 (no readout)** | P3/P4 | as above |
| Pocenbrodib | p300/CBP inhibitor | None | `NCT06785636` mCRPC P1/2 RECRUITING (2026-08-18) | `Clinical-Trial` | F3 / R0 | P4 | — |
| EP31670 | Dual BET + CBP/p300 | None | `NCT05488548` P1, status **UNKNOWN** (2025-01-12) | `Clinical-Trial` | F4-ish (unknown) / R0 | P4 | — |
| FT-7051 | CBP/p300 | None | `NCT04575766` mCRPC **TERMINATED** (2023-08-08; stop reason not read, `[VERIFY]`) | `Clinical-Trial` | F4 / `[VERIFY]` | P4 | — |

**No p300/CBP or BET degrader is registered in any trial found** (queries: `p300 degrader`, `CBP degrader`,
`BET degrader`, `BRD4 degrader`, `ARV-771`). Two agents surfaced by a "CBP inhibitor" query were
**deliberately omitted as uncharacterised**: `NCT06433947` (OPN-6602), `NCT07030257` (CP-383). Reviews
(PMID 42911688, 42061730) state the class's clinical approval lags. **Protocol-v4's move of the primary MHC-I
bridge from EZH2i to p300/CBP inhibition is therefore a move to a class with no sarcoma arm anywhere, whose
one closed solid-tumour readout is posted and unread.**

#### B3. BET inhibitors and degraders

| Agent / trial | Status (live 2026-12-26) | Notes | Tier | F / R | Directness |
|---|---|---|---|---|---|
| BMS-986158 `NCT02419417` | **COMPLETED**, results posted 2022-06-16, n = 83; published PMID 36077617 | phase 1/2a | `Clinical-Trial` | F4 / R2 or R5 `[VERIFY]` | P3 |
| BMS-986158 `NCT03936465` (paediatric) | **COMPLETED** (2024-10-01), n = 41, no results | **⚠ Ewing is NOT named in the registry conditions** (June defect D6; conditions are Solid Tumor Childhood / Lymphoma / Brain Tumor Pediatric, and the eligibility text contains no "ewing") — **not asserted here** | `Clinical-Trial` | F4 | P2–P3 `[VERIFY]` |
| AZD5153 `NCT03205176` | COMPLETED (2021-05-05), n = 49, no results | — | `Clinical-Trial` | F4 / `[VERIFY]` | P3 |
| Birabresib `NCT02259114` / `NCT02698176` | COMPLETED / **TERMINATED** (2021-01-07) | NUT midline etc. | `Clinical-Trial` | F4 / `[VERIFY]` | P3 |
| **ZEN-3694 + selumetinib ± durvalumab `NCT05253131`** | **RECRUITING**, P2 (upd 2026-08-21, start 2026-08-04) | Conditions MPNST/NF1/Sarcoma; **phase 1 Parts A/B eligibility lists "Ewing or Ewing-like sarcoma"**, UPS, unclassified sarcoma, RMS, MPNST, OS, synovial, DSRCT. **The closest open BET door to this phenotype.** Not CIC-selected | `Clinical-Trial` | **F2/F3** / R0 | **P1–P2** |
| ZEN-3694 + RT `NCT07944105` (UPS/MFS) | **NOT_YET_RECRUITING** P1/2 (2026-11-16, start 2027-05-31) | new since June; not round-cell | `Clinical-Trial` | F3 / R0 | P2 |
| ZEN-3694 + nivolumab ± ipilimumab `NCT04840589` | RECRUITING (2026-12-11) | **excludes sarcoma** | `Clinical-Trial` | — | — |
| Pelabresib, INCB057643, ABBV-744, JAB-8263, OTX015 `NCT02296476` | not individually re-verified | — | — | `[VERIFY]` | P4 |

**No BETi trial selects on CIC molecular status.** Literature: PMID 41161568 (systematic review, BETi in
paediatric sarcoma — GNE-987 BRD4 degrader promising, clinical translation difficult); PMID 41161003
(EPICYCLE, RMS — **primary synergy objective not met**); Ewing BETi preclinical PMIDs 26623725, 27259270,
29898995, 27006472 (**P1 only, not split by branch**, carried from June and not individually re-read).
Preclinical BET-PROTAC: **ARV-771 is PMID 27274052** — the June citation 27274050 was a **wrong PMID**
resolving to an unrelated human-mobility paper (June defect D3, corrected).

#### B4. EZH2 / PRC2 after tazemetostat

| Agent | Registry (live 2026-12-26) | Tier | F / R | Directness |
|---|---|---|---|---|
| **Valemetostat** (EZH1/2) | `NCT07303387` (Gustave Roussy, solid tumours incl. clear-cell endometrial/ovarian) **RECRUITING** P2 (2026-04-16); `NCT06244485` (+ DXd ADCs) ACTIVE_NOT_RECRUITING (2026-09-11); `NCT06644768` 1L NSCLC ACTIVE_NOT_RECRUITING (2026-12-15); pivotal `NCT04703192` ACTIVE_NOT_RECRUITING (2026-10-23); `NCT07862465` US medical-access programme **AVAILABLE** (PTCL/ATLL, 2026-12-01). **16 studies, NONE in sarcoma.** Japan (Ezharmia) approvals and FDA orphan designation **carried from 2026-12-18, PMDA/FDA not re-queried — `[VERIFY]`** | `Clinical-Trial` | **F3** for solid tumours / **R0 for sarcoma** | P2–P4 |
| Tulmimetostat (DZR123 / CPI-0209) | `NCT04104776` **RECRUITING** P1/2 (2026-12-04); `NCT05467748` + PD-1 NSCLC RECRUITING | `Clinical-Trial` | F3 / R0 | P3 |
| **HH2853** (EZH1/2, Haihe) | `NCT04390737` **RECRUITING** P1/2 (2026-01-28) — **conditions include Epithelioid Sarcoma** | `Clinical-Trial` | F3 / R0 | **P2** (epithelioid, not round-cell) |
| Mevrometostat (Pfizer) | `NCT06551324`, `NCT06629779` (phase 3) ACTIVE_NOT_RECRUITING; `NCT07028853` RECRUITING | `Clinical-Trial` | — | P4 (prostate) |
| Rinzimetostat (ORIC) | `NCT07723248` phase 3 **RECRUITING** (2026-12-02) | `Clinical-Trial` | — | P4 (prostate) |
| SHR2554 | China; lymphoma/solid | `Clinical-Trial` | — | P4 |

**No EZH2 degrader is in clinical development that was found.** **None of these has a sarcoma-registered
arm** except HH2853's epithelioid-sarcoma condition. The class-level SPM argument (PMID 42599162,
`Mechanistic`) is directed at precisely these programmes; **there is no valemetostat-specific SPM data** —
it answers the June question only as a hypothesis.
**Sarcoma clinical benefit of EZH2i outside epithelioid sarcoma is negative where measured:** MPNST
`NCT04917042` ORR 0%, PFS 1.9 months (P2, not round-cell) — and that trial is **ACTIVE_NOT_RECRUITING**, not
terminated (correcting June's claim that the withdrawal swept it in).

**Tazemetostat registry sweep, for the record (61 tazemetostat-intervention records: 17
ACTIVE_NOT_RECRUITING, 15 COMPLETED, 10 WITHDRAWN, 9 TERMINATED, 5 RECRUITING, 2 NO_LONGER_AVAILABLE, 2
NOT_YET_RECRUITING, 1 SUSPENDED).** Stop reasons worth separating by R-code:
`NCT04204941` (+doxorubicin, ES/STS) TERMINATED — "unfeasibility … **No safety concerns**" (**feasibility,
not biology**); `NCT05023655` TERMINATED — Ipsen discontinued all active tazemetostat trials and EAPs for a
clinically unfavourable benefit–risk profile; `NCT04241835` TERMINATED — "emerging safety data from another
clinical trial"; `NCT05983965` TERMINATED — "increased risk of secondary malignancies"; `NCT07282548`
WITHDRAWN — "updated safety data"; `NCT06692452` WITHDRAWN — "temporary closure due to a safety concern";
EAPs `NCT04225429` and `NCT03874455` **NO_LONGER_AVAILABLE**. **Four records matching the query are still
RECRUITING (`NCT05627232`, `NCT04812366`, `NCT05890352`, `NCT07407283`) — whether a tazemetostat arm is
actually active in them was NOT verified → `[VERIFY]`. Registry status ≠ actual dosing.**

#### B5. CDK4/6, CDK2/9 — fusion-agnostic, bulk-directed, and now with posted results

**Mechanism:** block CDK4/6-mediated RB phosphorylation → G1 arrest **in cycling cells**. Per
`chemosensitivity-ddr-cellstate-layer.md` this targets **the cycling bulk, not the persister reservoir** —
i.e. the part of the disease chemotherapy has already solved twice. Driver tag: **fusion-agnostic**
mechanism (cell cycle) — **but see the branch caveat in Block C, which withdraws "CDK4 is driver-robust."**

| Trial | Status (live 2026-12-26) | Result / note | Tier | F / R | Directness |
|---|---|---|---|---|---|
| **CAMPFIRE `NCT05440786`** (abemaciclib + irinotecan/temozolomide vs irinotecan/temozolomide, relapsed Ewing, **randomised phase 2**) | ACTIVE_NOT_RECRUITING (2026-10-02); **results posted 2026-03-12** | n = 46 (30 vs 16). Registry-posted median PFS (BIRC, frequentist, 95% CI): **2.79 (1.74–13.32) vs 2.89 (1.25–5.13) months**; censored 8 vs 3. **No PFS separation is visible and the intervals are wide.** | `Clinical-Trial` | **R2 for the combination tested** — not a monotherapy and not biomarker-selected | **P1** |
| `NCT03709680` (palbociclib + chemo, paediatric Ewing/solid) | COMPLETED (2026-09-14); results posted 2026-10-07, n = 128 | Primary outcomes safety/DLT/ORR; **ORR by tumour type NOT extracted → `[VERIFY]`** | `Clinical-Trial` | — | P1–P2 |
| `NCT04129151` (palbociclib + ganitumab, Ewing) | TERMINATED (2024-07-31) | PMID 37306107: **10 evaluable, 0 responders**, 6-month PFS 30%; closed for **ganitumab supply** | `Clinical-Trial` | **R5 (supply)** | P1 |
| `NCT04040205` (abemaciclib, bone/STS with **CDK-pathway alterations**) | **RECRUITING** P2 (2026-07-27) | alteration-selected | `Clinical-Trial` | **F2/F3** | P2 |
| `NCT06113809` (palbociclib + pembrolizumab, sarcoma) | **RECRUITING** P1 (2026-05-20) | — | `Clinical-Trial` | F2/F3 | P2 |
| `NCT04238819` (abemaciclib + irinotecan/temozolomide, paediatric solid) | COMPLETED (2026-02-08) | — | `Clinical-Trial` | — | P2 |
| DDLPS `NCT02846987`; SARC041 `NCT04967521` (phase 3) | ACTIVE_NOT_RECRUITING (2026-09-30) | amplification-driven | `Clinical-Trial` | — | P2 |

**CIC-direct basis** is a single abstract-level mouse paper: PMID 28404587 (*Cancer Res* 2017, mouse CDS;
*Ccnd2* up; palbociclib and trabectedin **blocked** growth), `Preclinical-Animal`. **A June claim of
"limited in vivo effect of palbociclib" is WITHDRAWN** — the only retrievable abstract says the opposite,
and the `entail` model had scored the *wrong* direction as entailed (0.67). It was caught by **re-reading
the abstract**, which is exactly the `docs/12` boundary working as designed.

**New CIC-direct line — CDK2 + CDK9:** PMID 42972022 (*Commun Med* 2026) — CIC-rearranged sarcoma depends on
**MYC**; the CDK2 inhibitor **tagtociclib** plus CDK9 co-inhibition is synergistic in patient-derived
**CIC::DUX4 and CIC::NUTM1** models (the first CIC::NUTM1 model). `Preclinical-Animal` (NSG xenografts),
abstract level. **Tagtociclib (PF-07104091) `NCT04553133`: phase 2, ACTIVE_NOT_RECRUITING (2026-05-04),
SCLC/ovarian/breast — no sarcoma arm.** F3 / R0; **CIC-DUX4-direct; fusion-contingent as evidenced** (CIC
models only). Also: Minnelide (PMID 42302177). **This MYC-axis transcription line is not covered by the
V1–V4 chromatin framing and is flagged to the orchestrator as a possible supplementary item — not a fifth
vector** (golden rule 8).

#### B6. The one registered trial that names this phenotype

**`NCT06414434` — BTX-A51 (CK1α + CDK7/9 inhibitor; PMID 40665325 for its MDS/AML phase 1) in liposarcoma
or CIC-rearranged sarcoma. ACTIVE_NOT_RECRUITING, phase 1, first submitted 2024-05-07, start 2024-09-30,
primary completion 2027-01-15, no results.** This is **the only registered trial found that names
CIC-rearranged sarcoma as a target condition**. It is **new to the file, not new to the world** — the June
file omitted it. **Enrolment is not open → F3 / R0.**

Adjacent CIC-listing records: `NCT06820957` (COG VIrR + VDC/IE, conditions include CIC-rearranged sarcoma)
**TERMINATED — "Drug supply issues", n = 2 actual → R5, biology-silent**; `NCT05357768` (observational
CIC-DUX4 / BCOR-CCNB3 / URCS collaboration, Rizzoli) RECRUITING; `NCT07188532` (Mayo BEAR radiotherapy;
Ewing + round-cell with EWSR1-non-ETS) RECRUITING; `NCT07089992` (pembrolizumab ultra-rare sarcoma basket)
RECRUITING.

#### B7. Degraders and induced proximity near this phenotype

| Entry | Modality | Status / evidence (live 2026-12-26) | Tier | F / R | Directness | Driver tag |
|---|---|---|---|---|---|---|
| **ST-01156 `NCT07197554`** | **RBM39 molecular-glue degrader** (SEED) | **RECRUITING**, P1/1B (2026-11-10, start 2025-12-01). **Conditions include Ewing Sarcoma**; eligibility has an adolescent-with-Ewing clause. No efficacy data. The RBM39→splicing dependency in this tumour is **unestablished** | `Clinical-Trial` (platform) / `Theoretical` for this phenotype | **F2/F3** / R0 | **P1 (Ewing)** | fusion-agnostic *mechanism*; CIC branch **unchecked** |
| DT2216 + irinotecan `NCT06620302` | **BCL-XL PROTAC** (COG) | ACTIVE_NOT_RECRUITING P1/2 (2026-12-03). Recurrent childhood solid neoplasm + fibrolamellar; **sarcoma not named** | `Clinical-Trial` | F3 / R0 | P3 | fusion-agnostic |
| CFT8634 `NCT05355753` | BRD9 degrader | **TERMINATED** (2024-12-12), whyStopped: "High levels of BRD9 degradation did not result in sufficient efficacy in heavily pre-treated synovial sarcoma and SMARCB1-null solid tumor patients … as a single agent" | `Clinical-Trial` | F4 / **R2, biomarker-enriched — this one DOES carry negative biology** for single-agent BRD9 degradation in synovial | P2 | synovial/SMARCB1-specific |
| FHD-609 `NCT04965753` | BRD9 degrader | TERMINATED (2025-02-27), "Sponsor decision" | `Clinical-Trial` | F4 / **no R-code assignable** | P2 | — |
| ARV-6723 `NCT07749586` | **uncharacterised — target not stated in the record read** | RECRUITING (2026-11-18) | — | `[VERIFY]` | — | — |
| dCDK9-010; MDM2-recruiting P-TEFb/BET degraders | Degrader | Preclinical, Ewing xenograft, **p53-WT dependent** (PMID 42318649, 41970231) | `Preclinical-Animal` | F5 / R0 | P1–P2 | **p53-status-contingent** |
| RVU120 (CDK8/19) `NCT05052255` | Kinase inhibitor | solid tumours **TERMINATED** (2026-09-15); AML/MDS continue. Ewing CDK8/Mediator literature PMIDs 42968649, 42447057, 42447071 (*Cancer Discovery* 2026 — **no CIC mention in abstracts**) | `Clinical-Trial` | F4 / `[VERIFY]` | P1 (Ewing) | fusion-agnostic claim **unchecked** on CIC branch |

**Closed Ewing-fusion-directed programmes, flagged so nobody re-proposes them as open:** LSD1 —
`NCT03514407` (INCB059872, relapsed Ewing) **TERMINATED, "Strategic Business Decision" → R5, biology-silent**;
`NCT03600649` (seclidemstat) **UNKNOWN**. TK216 (EWS-FLI1 inhibitor) — `NCT02657005` **TERMINATED, "Sponsor
Decision"**, results posted 2024-11-07 (n = 85); `NCT05046314` (TK216 + vincristine, China) COMPLETED
(2026-03-18, n = 15). **Both Ewing (P1) and 🔴 fusion-confirmed only.**

### Block C — Dependency map (Synthetic-Lethality specialist)

#### C0. The constraint that governs every number in this block — read it before the table

> **The DepMap CRISPR matrix contains 27 Ewing lines and ZERO CIC-DUX4 lines.** The three CIC-DUX4 ModelIDs
> (**ACH-000772** TE 441.T, **ACH-002795** NCC-CDS1-X1-C1, **ACH-002796** NCC-CDS1-X3-C1) are present in
> `Model.csv` and **absent from the 1,178-line CRISPR matrix** — computed this session, not assumed.
> **Therefore every CRISPR dependency number in Vector 3 is an EWING-PROXY / P1 number by construction, and
> the CIC-DUX4 branch is BLOCKED, not zero** (ADR-0026 phrasing: not found in DepMap 24Q4, Cellosaurus and
> twelve PubMed queries; **not searched**: DepMap releases after 24Q4, Project Score/Sanger, BioGRID ORCS,
> GEO custom screens, Kitra-SRS and NCC-CDS2-C1 CRISPR, bioRxiv/medRxiv beyond PubMed indexing). Where a
> split was possible — **expression only** — the three CIC-DUX4 values are given individually below.
> A second standing bias applies to every cell-panel number: established round-cell lines are the
> **CD99-high chemo-sensitive bulk** and are systematically biased away from the persister reservoir.

**Provenance (ADR-0030).** DepMap 24Q4 Public, figshare 27993248 v1; whole files downloaded and **sha256
computed this session, equal to those recorded in `sims/02` and `sims/14`**. Declared estimators:
`ewing_mean` = arithmetic mean Chronos gene effect over 27 Ewing lines; `selectivity` = `ewing_mean −
all_mean` with `all_mean` over **all lines including Ewing** (Sim 2's convention); `dependent` = gene effect
< −0.5. **Adequacy gate evaluated first — PASS:** reproduces Sim 2's nine published Ewing means **to ≤ 0.005**.
Expression unit is `log2(TPM+1)` **as shipped — the +1 is the file's own pseudocount, not the +0.5 of nights
11+, so these deltas are NOT directly comparable to a +0.5 contrast** (a differing pseudocount is a
different quantity, not a failed reproduction). Expression gate — PASS: *SLFN11* reproduces v5 exactly and
**0/5 housekeeping controls** (*ACTB, GAPDH, RPL13A, TBP, PPIA*) place all three CIC lines below the Ewing
median. **n = 3 is a DIRECTION; p = 3.4 × 10⁻⁴ is the attainable floor and means complete separation, not a
probability.**

#### C1. Ranked dependency summary (reconciled)

| Rank | Dependency | Tier | Directness (no P0) | Driver tag | F-band + R-reason | Computation / transfer confidence |
|---|---|---|---|---|---|---|
| 1 | **CDK4 (± CCND1)** | `Preclinical-Cell` (strong) → **`Clinical-Trial` (negative-leaning)** | **P1 (Ewing)**; CIC branch expressed, **dependency unmeasured** | **fusion-agnostic mechanism — but NOT "driver-robust" (withdrawn, see C2)** | **F1** (breast label, off-indication) / **F2** (trials) | 0.95 / **≤ 0.35** |
| 2 | **Transcription machinery** (CDK2+CDK9, CDK7/9, XPB/Pol II, ecteinascidins) | `Preclinical-Cell` + `Preclinical-Animal` | **CIC-class-direct, discounted ~0.42**; P1 for ecteinascidins | **D1 + D2** (CIC::NUTM1 included — not DUX4-domain-dependent) | **F3** (`NCT06414434` BTX-A51 names the disease, **not recruiting**) / F4–F5 otherwise | 0.9 / ≤ 0.25 |
| 3 | **PARP / TOP1 + SLFN11** (a **class** claim) | `Preclinical-Cell` + `Clinical-Trial` (**modest**) | P1; P3/P4 for the alkylator arm | Ewing branch; **CIC branch has *SLFN11* at the assay floor** | **F2** | 0.70 / ≤ 0.25 |
| 4 | **BRD4 / BET** | `Preclinical-Cell`; **CIC-selective = `Theoretical`** | P1 | **fusion-agnostic AND non-selective — "addiction" is not selectivity** | F2–F3 | 0.95 (non-selectivity) / **≤ 0.15** |
| 5 | **CIC-branch G1/S** (CCNE1–CDK2, WEE1, POLE) | `Preclinical-Animal` | CIC-class-direct, discounted | **🔴 D1 / D2 ONLY** | F3–F4 | 0.6 / ≈ 0.25 |
| 6 | **MCL1** | `Preclinical-Cell` + `Preclinical-Animal` | CIC-class-direct, discounted | "re-arm": **🔴 D1 / DUX4-family D2**; the *dependency* may be state-contingent | **F4–F5** | 0.7 / **≤ 0.1** |
| 7 | **GPX4 / ferroptosis** | `Preclinical-Cell`; `Mechanistic` for the persister link | P1 (Ewing); persister P3/P4 | Ewing-checked; CIC-branch = an expression **prediction** | **F5 — concept-only, R0** | 0.9 / persister **≤ 0.2** |
| 8 | **PRC2 / EZH2 as a survival dependency** | **KILLED** | P1 | — | F5-global (tazemetostat) | 0.95 (kill reproduces) |

**Two June rankings are revised:** MCL1 falls from **#1 to #6**, and **CDK4 is no longer called
"driver-robust."** Rank order is **not** a testing recommendation and **does not prune the forward lane**.

#### C2. The dependency panel, and the four claims it changes

**Ewing-proxy CRISPR panel (n = 27; P1 by construction).** Selected rows:

| Gene | Ewing mean | Ewing % dependent | All-lines % dependent | Selectivity | Reading |
|---|---|---|---|---|---|
| **CDK4** | −1.530 | 88.9 | 66.7 | **−0.765** | Ewing-selective **in degree**; also dependent in 2/3 of all lines |
| **GPX4** | −1.569 | **100 (27/27)** | 70.5 | **−0.736** | Ewing-selective in degree — **second only to CDK4** |
| **CCND1** | −1.467 | 88.9 | 64.9 | −0.485 | Ewing-selective in degree |
| **IGF1R** | −0.730 | 70.4 | 21.3 | −0.415 | Ewing-selective and **NOT pan-essential** |
| MYC | −2.095 | 100 | 94.8 | −0.352 | modest enrichment on a pan-essential gene |
| CDK7 / ERCC3 / CDK9 | −2.016 / −1.524 / −1.508 | 100 | 99.9 / 99.8 / 99.4 | −0.247 / −0.058 / −0.060 | **pan-essential** |
| WEE1 / CHEK1 / ATR / POLE | −2.581 / −1.896 / −1.462 / −1.403 | 100 | 100 / 100 / 99.2 / 100 | −0.126 / −0.005 / −0.109 / +0.117 | **pan-essential** |
| **BRD4** | −0.962 | 100 | 95.2 | **+0.009** | **pan-essential, non-selective** |
| MCL1 / BCL2L1 | −0.953 / −0.942 | 77.8 / 77.8 | 70.7 / 84.6 | −0.155 / +0.118 | **both broadly required; NEITHER Ewing-selective** |
| **CCNE1** | −0.136 | **0** | 7.4 | +0.061 | **not a dependency in Ewing** |
| CDK6 / CCND2 | −0.048 / −0.033 | 0 | 50.5 / 5.7 | +0.541 / +0.105 | not dependencies |
| **EZH2 / EED / SUZ12** | **+0.010** / −0.168 / −0.418 | **0** / 18.5 / 37.0 | 7.0 / 15.2 / 45.2 | +0.096 / +0.021 / +0.065 | **NO PRC2 dependency — `L-V3-PRC2dep` kill reproduces exactly** |
| EP300 / CREBBP | −0.301 / +0.151 | 22.2 / 0 | 28.4 / 7.6 | +0.011 / +0.180 | EP300 modest, ≈ pan-cancer; CREBBP none |
| **SLFN11** / PARP1 | **+0.170** / −0.185 | 0 | 0 / 2.5 | +0.189 / −0.001 | ***SLFN11* loss is a mild FITNESS GAIN** (reproduces v5) |
| AIFM2 (FSP1) / SLC7A11 | +0.031 / +0.133 | 0 | 0.6 / 1.5 | +0.025 / +0.061 | **not dependencies** |
| CIC / ETV4 / ETV5 | +0.043 / −0.032 / +0.138 | 0 | ≤ 0.6 | ≈ 0 | not dependencies |

*Estimator note:* v5 reports *SLFN11* as "+0.170 vs −0.024" (round-cell vs **other** lines); this run is Ewing
vs **all lines including Ewing** (−0.019). **A different comparator is a different quantity, not a failed
reproduction** — the +0.170 matches (ADR-0030).

**Expression branch split (the only split that was possible; order = TE 441.T / NCC-CDS1-X1-C1 /
NCC-CDS1-X3-C1).** Transcripts only — **no protein, no function, no dependency.**

| Gene | Ewing median [min–max] | The three CIC-DUX4 lines | Branch differs? |
|---|---|---|---|
| *CDK4* | 8.247 [7.21–9.21] | 7.974 / 7.549 / 7.639 | no — all below median but **inside the Ewing range** |
| *CDK6* | 0.298 [0.00–1.85] | 0.433 / 0.084 / 0.014 | no — **all three at the assay floor** |
| *CCND1* | 8.970 [7.14–10.26] | 8.087 / 7.609 / 7.529 | **yes** (−1.36), still expressed |
| ***CCND2*** | 2.348 [0.00–4.86] | **5.060 / 7.300 / 7.391** | **YES — all three ABOVE the Ewing maximum (+4.95)** |
| ***CCNE1*** | 3.121 [1.41–4.55] | **5.865 / 4.916 / 5.400** | **YES — all three ABOVE the Ewing maximum (+2.28)** |
| ***RB1*** | 4.497 [2.14–5.53] | **1.986** / 3.256 / 3.366 | **yes** (−1.24; first below the Ewing minimum) |
| ***POLE*** | 5.592 [3.84–7.44] | **9.958 / 8.148 / 8.228** | **YES — all above the Ewing maximum (+2.64)** |
| *MCL1* | 5.881 [4.81–6.85] | 6.343 / 6.071 / 6.653 | no (+0.46) — at or above median |
| ***BCL2L1*** | 4.495 [3.56–5.19] | **3.960 / 3.131 / 3.339** | **yes** (−1.16; two below the Ewing minimum) → **an MCL1-high / BCL-XL-low state** |
| ***AIFM2* (FSP1)** | 2.215 [0.46–4.54] | **0.934 / 0.740 / 0.585** | **YES — all three at the floor: no FSP1 backup on this branch** |
| *EZH2* | 6.409 [5.13–8.36] | 5.750 / 3.745 / 4.609 | **yes** (−1.80) |
| *ARID1A* | 5.327 [4.20–6.90] | 4.823 / 3.837 / 3.108 | **yes** (−1.49) |
| *DHX9* | 7.867 [6.85–8.34] | 7.423 / 6.687 / 6.652 | **yes** (−1.18), expressed |
| ***SLFN11*** | 6.512 [5.07–8.25] | **0.275 / 0.029 / 0.903** | **YES — complete separation, all at the floor** |
| *GPX4* | 8.041 [7.37–8.95] | 8.232 / 6.976 / 7.157 | no (mixed) |

**Four claims this changes — carried as corrections, not re-litigated:**

1. **🔴 "CDK4 is driver-robust (Sim 8)" is WITHDRAWN as written** — and this is a **V1 claim as much as a V3
   one** (`CLAUDE.md` and `.claude/agents/v1-lead.md` both carry it). CDK4 **is** expressed on both branches,
   but on the CIC branch **`CCND2` and `CCNE1` sit above the Ewing maximum, `CDK6` is at the assay floor in
   all three lines, and `RB1` is lower** (one below the Ewing minimum, and CDK4/6 inhibitors need RB1
   *function*, which expression does not establish). **A CIC-branch CDK4 dependency is therefore UNMEASURED,
   not robust.** The honest wording is **"driver-plausible, branch-unchecked."**
2. **🔴 The GPX4 "reservoir-disjoint" framing is not supported.** `GPX4` is a dependency in **27/27 Ewing
   lines** (mean −1.569, selectivity −0.736) — and those are the **bulk, CD99-high** lines the persister arm
   was supposed to be disjoint from. **This summary does not restate the unqualified disjoint framing.** At
   most the claim narrows to *"the reservoir is **also** GPX4-dependent."* **ADR-0021 /
   `chemosensitivity-ddr-cellstate-layer.md` FH-10.2 is NOT retracted** — its claim was class-level and
   these cells are not persisters — and the orchestrator has tagged the layer's wording `[VERIFY]` itself;
   **no layer file was edited by V3.** Independent corroboration of the Ewing GPX4 vulnerability: PMID
   42865994 (*Front Oncol* 2026, DepMap-derived, **FSP1 expression sets the magnitude**).
3. **🔴 The June "limited in vivo effect of palbociclib in CIC-DUX4" claim is WITHDRAWN.** The only
   retrievable abstract (PMID 28404587) says palbociclib **blocked** mouse CDS growth — and the `entail`
   model had scored the **opposite** claim as entailed (0.67). It was caught by **re-reading the abstract**.
   This is the `docs/12` boundary working exactly as specified, and it is the clearest worked example in the
   run of why a score is never a verification.
4. **🔴 `L-V3-PRC2dep` and `L-V3-SLFN11` kills reproduce exactly.** PRC2 is **not** a survival dependency
   (0/27, EZH2 +0.010 vs pan-cancer −0.088). *SLFN11* on the Ewing branch is **high** (median 6.51 log₂
   TPM+1, 97.7th pan-cancer percentile), its locus in A673 carries H3K4me3 0.865 / H3K27ac 0.663 and **zero
   H3K27me3**, and its knockout gives a **fitness gain** — **there is nothing at that locus for an EZH2
   inhibitor to de-repress on the Ewing branch.** The PRC2→SLFN11 route stays open **only on the CIC-DUX4
   branch**, where *SLFN11* is at the floor (0.275 / 0.903 / 0.029 vs Ewing median 6.512) — **and the blocker
   there is concrete: no CIC-DUX4 line has histone ChIP-seq in ENCODE.** The origin paper (PMID 28196596,
   *Cancer Cell* 2017, SCLC) is verified and is **not** evidence about this family.

#### C3. The clinical reality check the June file and v5 §6 did not carry

- **CDK4/6i in Ewing is negative-leaning, not promising.** Palbociclib + ganitumab, relapsed Ewing:
  **10 evaluable, 0 objective responses**, 3 stable > 4 cycles, 6-month PFS 30%; closed on **drug supply**
  (PMID 37306107 → **R5, not R1**). CAMPFIRE randomised results posted 2026-03-12: median PFS **2.79 vs 2.89
  months**, HR 0.639 (0.282–1.449), p = 0.281, **ORR 10.0% vs 25.0%** — **inconclusive and underpowered;
  neither positive nor a clean negative**, and **no peer-reviewed publication of it was found → `[VERIFY]`
  as a publication.** Ribociclib alone gives G0/G1 arrest with "minimal effect on Ewing cell viability"
  (PMID 42314514) — consistent with a **cytostatic, bulk-cycling** mechanism. **And the standing caveat is
  now central: CDK4/6i aims at the part of the disease chemotherapy has already solved twice.**
- **PARP/TOP1 in Ewing is modest.** Olaparib + irinotecan, AcSé-ESMART arm D: **n = 70, ORR 9.1% overall;
  Ewing cohort n = 36, ORR 6.3%** — with one complete and one partial response lasting 10 and 42 cycles
  (PMID 41591981). Among five PARP inhibitors in Ewing PDX-derived models, talazoparib (the strongest
  PARP-trapper) was markedly more effective than olaparib or veliparib and engaged cGAS/STING; **the authors
  open by noting the limited clinical response of Ewing sarcoma to PARPi despite promising preclinical data**
  (PMID 42392399). Read with PMID 34413129 (SLFN11 positive in 90% of Ewing, **no outcome association**, and
  a high-SLFN11 PDOX that **failed** talazoparib + irinotecan): **a positive biomarker with a modest clinical
  record.** Counterpoint in a *different* population: SLFN11 IHC in **242 soft-tissue sarcomas** found
  SLFN11-high tumours had longer OS/DFS after (neo)adjuvant chemotherapy and in the palliative first-line and
  trabectedin cohorts (PMID 41883956) — **a mixed, non-round-cell STS series.** And SLFN11 CRISPRa sensitises
  Wilms/osteosarcoma/medulloblastoma lines to cisplatin and talazoparib while being a positive, negative
  **or neutral** outcome predictor depending on tumour type (PMID 42686854). **Context-dependence is the
  finding.**
- **An alternative to SLFN11 for the lineage effect, and it is fusion-contingent.** *EWS::FLI1* sequesters
  **DHX9**, so TOP1-poison-induced R-loops go unresolved → replication stress; lowering EWS::FLI1 or raising
  DHX9 renders cells **SN-38-resistant** (PMID 40721661). This is a **fusion-dependent route to TOP1
  sensitivity that does not run through *SLFN11*** — a candidate for part of the **75.4%** of the lineage
  coefficient that survives *SLFN11* adjustment (`L-RC-SLFN11-MED` full mediation **killed**) — and it
  **predicts that a tumour without EWS::FLI1 would not share it.** 🔴 **Inapplicable by construction if the
  driver is not EWSR1::ETS (D1–D3, most of D4).** Relevant Ewing context: trabectedin + low-dose irinotecan,
  phase 2 **ORR 33%**, 6-month PFS 48%, partial reversal of the EWS::FLI1 transcriptome (PMID 41991689,
  *Nat Med* 2026) — `Clinical-Trial`, **Ewing P1 and mechanistically EWS::FLI1-contingent.**
- **MCL1's feasibility picture is now the dominant fact, and it closes the line more firmly than the biology
  does.** **S64315 phase 1 in myeloid malignancies (`NCT02979366`, n = 38): 7 DLTs including raised cardiac
  biomarkers (n = 3) and decreased ejection fraction (n = 1), the 500-mg dose intolerable, no MTD defined,
  and NO OBJECTIVE RESPONSES** (PMID 42503467). AZD5991 phase 1: three MDS responses; asymptomatic troponin
  elevations in 8/61 (10.3%) — **but a post-hoc analysis found elevated troponin T in 14/31 patients BEFORE
  any dose**, a confounded signal (PMID 39167622). MIK665 in a humanised-MCL-1 mouse: troponin T rises
  without detectable LV systolic impairment, largely reversible (PMID 42609134). **Across S64315, MIK665,
  AMG 176, AZD5991 and PRT1419 there is NO recruiting solid-tumour MCL1-inhibitor study**: `NCT02979366`,
  `NCT02992483`, `NCT03672695`, `NCT04629443` and `NCT04837677` (advanced solid tumours incl. sarcoma, n = 26,
  **no results posted**) COMPLETED; `NCT04702425` ("business reasons"), `NCT02675452` and `NCT05209152`
  ("sponsor decision, unrelated to safety"), **`NCT03797261` ("Safety")**, `NCT03218683`, `NCT05107856`
  TERMINATED. **Attrition reading: mostly R5/R2 — sponsor, commercial, or no response in AML — with a class
  cardiac signal. These R-reasons are NOT biology-negative for this disease.** In a disease whose first-line
  standard includes an anthracycline, a documented troponin / ejection-fraction class signal is a
  **feasibility gate**. *(General mechanistic statement; no individual is assessed.)*

#### C4. Two qualifiers the specialist added to standing positions — carried deliberately

- **MCL1: "phenotypically argued against" needs its own red-team.** `CASE-BASELINE.md` §4 reads intact
  apoptotic priming as a reason to demote the line ("no death program to re-arm"). That argues against the
  **marginal value over chemotherapy**, not against **efficacy**: in BH3-profiling logic a primed,
  MCL1-reliant cell is typically *more* BH3-mimetic-sensitive, not less. **Both statements can hold, and this
  summary does not use priming as evidence that MCL1 inhibition would fail.** The demotion stands on
  **driver-contingency + feasibility + cardio-gating**, which is enough. *(Note the softening recorded in
  `protocol-v5` §0 row 8: drop-out across driver-posterior sweeps moved **99.1% → 91.3%** as D1 rose — do not
  over-state the demotion either. It is **HOLD**, not "dead.")*
- **MCL1 may be STATE-contingent rather than DRIVER-contingent.** In the Ewing proxy, **MCL1 is a genetic
  dependency with no DUX4 domain anywhere** (−0.953, 21/27 lines) — and so is *BCL2L1* (−0.942, 21/27),
  **neither Ewing-selective**. On the CIC branch *MCL1* sits at or above the Ewing median while *BCL2L1* is
  lower on all three lines. So the CIC-DUX4 sensitivity reads two ways: **(A)** the DUX4 domain drives *MCL1*
  and installs the dependency (the June reading), or **(B)** the CIC lines are simply an **MCL1-high /
  BCL-XL-low state** whose MCL1 reliance does not require the fusion. **These cannot be separated on current
  data** (expression only, no BH3 profile). **If (B) holds, the line is state-contingent and the D1-only gate
  softens** — still cardiac- and feasibility-gated. This is FH-SL3 below.

#### C5. The one genuinely new dependency family — CIC-branch transcription machinery

This is the most substantive *new* thing in V3 this run, and it is **CIC-class-direct**, which almost nothing
else in this vector is.
- **CDK2 + CDK9:** CIC-rearranged sarcoma "depends on the MYC oncogene and is vulnerable to CDK2 inhibition";
  tagtociclib suppresses MYC-regulated expression and tumour growth, and **CDK2 + CDK9 inhibition is
  synergistic** in vitro and in vivo in patient-derived cell lines and matching xenografts of **both
  CIC::DUX4 and CIC::NUTM1** (PMID 42972022, *Commun Med* 2026). **The CIC::NUTM1 arm matters: it is D2 and
  not DUX4-domain-dependent.**
- **Minnelide** (RNA Pol II inhibitor, via **XPB**): the hit of a transcription-modulator library on human CDS
  lines; alters RPB1 phosphorylation and degrades it; efficacious in a new dual-recombinase GEMM and in
  xenografts (PMID 42302177, *JCI* 2026). ⚠ **"Selective" there is a library-screen statement on CDS lines,
  not a CRISPR-selectivity statement**, and the comparator panel was not read. **Minnelide is a prodrug of a
  plant-derived natural product (triptolide) — "plant-derived" must NOT be read as "safe" or as a dietary
  route.**
- **Ecubectedin / PM54** (next-generation ecteinascidins): **63% / 24% regression from baseline in ONE
  CIC-rearranged PDX** (PMID 42600063, n = 1 CIC model, modest activity elsewhere); trabectedin itself blocked
  mouse CDS (PMID 28404587) and synergised with PI3K/mTOR inhibition in CDS PDX (PMID 34903601).
- **⚠ What is NOT shown, and it bounds the whole family.** *CDK9* (−1.508, 99.4% of all lines), *CDK7*
  (−2.016, 99.9%) and *ERCC3*/XPB (−1.524, 99.8%) are **pan-essential in the Ewing proxy**, and *CCNE1* is
  **not** a dependency there. **So the selectivity of this family cannot come from the gene being essential —
  it must come from a therapeutic window, exactly as for BRD4 and WEE1.** And there is **no CIC-DUX4 CRISPR
  screen with which to test it.**
- **CIC-branch G1/S genetics — the one place CIC-direct functional genetics exist** (knockdown/knockout, not
  a screen): CIC::DUX4 directly up-regulates **CCNE1**, compromising G1/S and creating replication stress with
  dependence on **WEE1** (PMID 35315355, patient-derived CDS); a molecular dependence on the **CCNE–CDK2**
  complex (PMID 31329165 — PMID verified; the **June "dinaciclib at 20 mg/kg" dose detail is unsupported by
  the abstract and is not repeated, `[VERIFY]`**); and **POLE** essential for DNA integrity in CIC::DUX4
  sarcoma, its loss causing damage and p21-mediated senescence (PMID 40760094). **🔴 D1/D2 only — not
  driver-robust.**
- **Connection to the DDR read, and it cuts against D1.** *POLE* is above the Ewing maximum on **all three**
  CIC lines, matching the **POLE-high / repair-proficient** CIC::DUX4 phenotype (PMID 40542203, n = 39,
  expression not function). The index phenotype's chemo response argues for a **repair-limited** state
  (`CASE-BASELINE.md` §4). **So this axis is the one most likely to describe D1 and LEAST likely to describe
  the index phenotype's measured behaviour** — a genuine internal tension worth stating.

---

## Merged entries — where two specialists proposed the same compound

Per the reconciliation rule: one entry, strongest tier kept, **both mechanisms credited.**

| Compound / class | Epigenetic specialist's mechanism | Differentiation specialist's mechanism | Merged entry | Tier kept |
|---|---|---|---|---|
| **HDAC inhibitors** (vorinostat, romidepsin, entinostat, belinostat) | ↑H3K27ac/H4ac at APM loci; retroelement de-repression → nucleic-acid sensing → type-I IFN → STAT1/IRF1 → **class-I/APM transcription**; sarcoma anchor is the **HDAC3–NCOR1–RUNX2** corepressor arm, which de-represses IFN-I via cGAS–STING–IFNB1 **and raises PD-L1/PD-L2** (PMID 42678247, osteosarcoma) | In **Ewing** (PMID 34654445): class-I HDACs constitutively expressed, higher expression tracks shorter survival, HDAC1/2 knockout blocked invasiveness and local growth, HDACi blocked an **EWS-FLI1-specific expression profile**, treated cells showed **increased endothelial and neuronal differentiation ability**, HDACi **synergised with an EED inhibitor** in vitro and in xenografts, and raised doxorubicin susceptibility | **One entry: HDACi is simultaneously the best-supported MHC-I/APM route in any sarcoma lineage AND the closest thing in the literature to a differentiation readout on the Ewing branch.** It is also the chemosensitisation entry (romidepsin + doxorubicin/etoposide synergy and romidepsin + IE in vivo, PMID 41463266, Ewing P1). **Driver tag: fusion-agnostic mechanism (host chromatin); effect size on either branch unmeasured** — and the Ewing differentiation result is itself **EWS-FLI1-context** | `Clinical-Trial` (approved for T-cell lymphomas; **no sarcoma indication by FDA or EMA**) for the drugs; `Preclinical-Animal`/`Preclinical-Cell` for the MHC-I and differentiation mechanisms |
| **Butyrate** | Weak class I/IIa HDAC inhibition at ≥0.1 mM; dietary HDACi arm of the MHC-I chain | Differentiation readout: SaOS-2, sodium butyrate 0.1–1 mM → **RUNX2, COL1A1, osteopontin induction** with only mild proliferation effects (PMID 29363375) — plus the **pro-metastatic counter-signal** (PMID 40759300) | **One entry in the DIETARY TRACK**, carrying both the HDACi mechanism and the differentiation readout — **and the counter-signal, which is the reason it is not presented as benign** | `Preclinical-Cell` / `Preclinical-Animal` |
| **EZH2 inhibition** | MHC-I de-repression (the V3→V4 bridge; a **trade-off**) | Combination partner: **EZH2i + ATRA** reconstitutes RA signalling in synovial sarcoma via the PRAME–RARα–EZH2 complex → senescence (PMID 39550391); **EZH2i + RA** in RMS acts via an **interferon-pathway** programme (PMID 37858275) | **One entry.** The combination arm is **🔴 fusion-confirmed only in every source** (SS18-SSX-driven PRAME; PAX3-FOXO1). The RMS interferon programme is **mechanistically adjacent to class-I induction but was never measured as such** — flagged, not claimed | `Preclinical-Cell` for both arms; the drug's own `Established` tier is **withdrawn** |
| **Entinostat** | GD2 inducer / HDACi | **tazemetostat + entinostat** sustained tumour GD2 and enabled GD2-CAR-T control in Ewing/osteosarcoma xenografts where tazemetostat alone could not (PMID 42962070) | **One entry.** This is an **antigen-expression** result — **not MHC-I and not differentiation per se.** It is the one place an EZH2i combination achieved what the single agent could not, and it is the counterweight to PMID 42539056 (tazemetostat **impaired T-cell proliferation** in vitro while enhancing per-cell cytolysis; **GD2 induction model-dependent and not consistently reproducible**; preprint) | `Preclinical-Animal` (42962070); `Preclinical-Cell` preprint (42539056) |
| **EGCG / quercetin** | Weak DNMT / EZH2 modulators (dietary) | Weak BRD4 / MCL1 modulators (synthetic-lethality dietary column) | **One entry in the DIETARY TRACK.** Every proposed node here is **non-selective and exposure-mismatched**; quercetin's documented facts are **P-gp inhibition raising oral etoposide and doxorubicin exposure IN RATS** (PMIDs 19414395, 21544726) — a pharmacology flag, not a dietary rationale | `Preclinical-Cell` |

---

## Cross-Vector Flags

For `v1-lead`, `v2-lead`, `v4-lead` and the orchestrator.

| → Vector | Flag |
|---|---|
| **V1 (Rate Limiting) — ACTION NEEDED** | **1. "CDK4 is driver-robust (Sim 8)" is withdrawn as written, and it is V1's claim too.** `CLAUDE.md` and `.claude/agents/v1-lead.md` both carry it. The correct wording is **"driver-plausible, branch-unchecked"** (Block C2 item 1). **2. The BET/EZH2/CDK4-dependence-in-CIC-DUX4 claim rested on a misattributed citation and is unsupported** — **PMC10814785 / PMID 38275898 contains ZERO mentions of BRD4, EZH2 or CDK4** (full-text grep); the paper is p300-centric (77 mentions). **BET and CDK4 are V1's rationale.** **3. BRD4 is pan-essential and non-selective** (−0.962, 95.2% of ALL lines dependent, selectivity **+0.009**) — "addiction" is not selectivity; any BETi case must be a therapeutic-window argument, not a dependency argument. **4. The nearest open BET door to this phenotype is `NCT05253131`** (ZEN-3694 + selumetinib ± durvalumab, RECRUITING; phase 1 eligibility lists "Ewing or Ewing-like sarcoma"). **5. Dietary CDK4/BRD4 modulators (fisetin, genistein, EGCG) are µM-active with conjugated circulating forms** — the target is validated, the dietary lever is not. |
| **V2 (Compiler Protection)** | **1. The ATBC / CARET / SELECT harm signals are re-verified against the primary abstracts this run** with exact effect sizes (DIETARY TRACK above: ATBC PMID 8127329, CARET PMID 8602180, tar/nicotine PMID 29889248, 18-year follow-up PMID 24338499, SELECT post-intervention PMID 42581651) — use these numbers, not paraphrases. **2. A ferroptosis-direction conflict V2 must own:** selenium status supports selenoprotein (GPX4) function and vitamin E is a radical-trapping suppressor of lipid peroxidation, so **both point OPPOSITE to ferroptosis induction** `[Mechanistic; general ferroptosis biology, not re-sourced — `[VERIFY]`]`. **3. One dietary HDAC inhibitor now has a documented pro-metastatic signal in a lung-metastasising bone sarcoma** (butyrate, PMID 40759300) — this is the cleanest available counter-example to "natural = safe" inside V3's own track. |
| **V4 (Immune Watchdog) — GATING INPUT** | The `MHC-I Upregulation Candidates` section at the top of this file is V4's gate. **Read its "MAY and MAY NOT build on" list before designing anything.** Three additions beyond that section: **1. `NCT07089992`** (pembrolizumab, ultra-rare sarcoma basket, RECRUITING 2026-07-27) and **`NCT03838042`** INFORM2 (nivolumab + entinostat, ACTIVE_NOT_RECRUITING) are the registered CPI-adjacent doors surfaced here. **2. The GD2 axis is live and contradictory** — PMID 42962070 (tazemetostat + entinostat sustains GD2, enables CAR-T control) vs PMID 42539056 (preprint: GD2 induction **model-dependent**, **T-cell proliferation impaired**, authors argue **against** concomitant GD2-CAR-T). **3. 🔴 Junction-specific vaccines / CAR-T / TCR-T are HELD** — same structural reason as junction ASOs: no confirmed fusion, no junction sequence, and the junction is variable per patient. |
| **Orchestrator — possible supplementary item, NOT a fifth vector** | **MYC-axis transcription in CIC-rearranged sarcoma** (CDK2 + CDK9 synergy, PMID 42972022; Minnelide/XPB/Pol II, PMID 42302177; ecteinascidins, PMID 42600063) is **CIC-class-direct, covers CIC::NUTM1 (D2) as well as CIC::DUX4, and is not covered by the V1–V4 chromatin framing.** Flagged by **two independent specialists** (Epigenetic §red-team, Synthetic-Lethality §3.2) as a supplementary-team candidate. **Golden rule 8: not a fifth vector.** |
| **Orchestrator — layer corrections to record (no layer file was edited by V3)** | **1. `translational-feasibility-layer.md` carries tazemetostat as "F3 (EU)" — this is not supported.** There has **never** been an EU marketing authorisation, and the orphan picture is **two of three designations withdrawn** (`EU/3/18/2004` DLBCL and `EU/3/18/2006` mesothelioma removed 2026-04-10; **`EU/3/18/2005` follicular lymphoma still ACTIVE**), **none of them ever for any sarcoma**. **2. ADR-0021 / `chemosensitivity-ddr-cellstate-layer.md` FH-10.2's "reservoir-disjoint" framing for GPX4** — tagged `[VERIFY]` by the orchestrator; **the layer is not retracted**, and this summary does not restate the unqualified framing. |

---

## Forward Hypotheses

Curated from the four specialist files; **the forward lane is never pruned by tier, feasibility or rank**
(golden rule 5). Every entry is `Theoretical` or `Mechanistic` and **none is evidence**.

### [Forward Hypothesis 1] — On the D1 branch the class-I deficit is NLRC5-transactivator-limited, so *NLRC5* re-expression, not an epigenetic drug, is the discriminating perturbation

**This is V3's strongest forward hypothesis and the one that would most change the catalog.**
*Statement.* In a CIC::DUX4 model, **restoring *NLRC5* (or CIITA-like transactivator function) raises the
class-I module even with CIC::DUX4 still expressed**, whereas **EZH2 or HDAC inhibition alone raises it
little or not at all.**
*Mechanistic basis.* Class-I promoters look **competent** on that branch (*NLRC5*'s own promoter open 7/7;
*HLA-B* H3K4me3 0/3 and 0/4 as the least-active gene) while the module is transcriptionally **low**
(`L-D1-MHCI`, 0.90). *NLRC5* dependence of the class-I module is **functionally demonstrated off-lineage**
(EndoC-βH1 knockdown: all nine module genes fall, module median −0.8307 at the 0.00th percentile of 10,000
random panels, *STAT1* flat; B16F10 activation: module +2.086 **while the interferon programme falls**) and
in a **sarcoma-lineage mouse** (PMID 40820374: *Nlrc5*⁻/⁻ mice, increased fibrosarcoma propensity, higher
growth rate, reduced survival, tumours **not immunoedited**; abstract level).
*Test.* The imChCDS model (PMID 41299516) or a human CIC::DUX4 line, with *NLRC5* overexpression **vs** EZH2i
**vs** HDACi **vs** p300/CBPi, scored by **within-sample percentile rank AND an absolute spike-in or
cell-count-normalised readout** (the night-13 compositional lesson), **plus surface class-I by flow** — not
transcript.
*Falsifier.* *NLRC5* re-expression fails to raise class-I in a CIC::DUX4 model, **or** an EZH2/HDAC inhibitor
raises it as much. Either removes the "transactivator, not chromatin" reading.
*Why untested.* Ten-plus nights have found **no *NLRC5* perturbation in ANY sarcoma model** in ENCODE, LINCS
or GEO (`L-V34-NLRC5-SARCOMA-GAP`, searched by name with counts; **not searched: unpublished laboratory
data**). `Mechanistic`. **🔴 D1-branch-contingent.**

### [Forward Hypothesis 2] — A branch-resolved EZH2i × NKG2D/NKG2A read-out would turn the trade-off from "direction real" into a measured net

*Statement.* In an Ewing line where an EZH2 inhibitor raises *HLA-B*, in co-culture with HLA-matched CD8⁺ T
cells **and** NK cells, **T-cell killing will increase while NK killing of the same targets falls or is
unchanged** (missing-self lost; *HLA-E*/NKG2A brake gained), the net sign depending on effector ratio.
*Mechanistic basis.* The PRC2-marked set includes *ULBP1–3* and *HLA-E* alongside the class-I set (Sim 17
§4f); NKG2A–HLA-E is inhibitory, NKG2D–ULBP activating.
*Test.* Matched RDES/SKES1-type lines ± an EZH2 inhibitor (**any available tool compound, since tazemetostat
is withdrawn**), then **separate** T-cell and NK co-cultures with NKG2A-blocking and NKG2D-blocking arms;
read **surface** pMHC/ULBP/HLA-E by flow.
*Falsifier.* NK killing **rises** with EZH2i in both lines, or T-cell killing does not rise despite surface
class-I rising — either breaks the re-routing model.
*Why untested.* **Every MHC-I claim in this repository is transcript or chromatin**, and the only EZH2i
perturbation series is two lines on one night. `Theoretical` / `Mechanistic`, **Ewing-only.**

### [Forward Hypothesis 3] — A p300/CBP inhibitor and a retinoid antagonise each other on the CIC-DUX4 branch

**The forward-lane home of the owner's Thread 2. It must not enter catalog text as a finding.**
*Statement.* In a CIC::DUX4 model, the retinoid-target transcriptional response (*RARB*, *CYP26A1*,
*CDKN1A*) after ATRA is **blunted** by a p300/CBP inhibitor, while the fusion-target collapse (*ETV4*) is
unaffected by ATRA.
*Mechanistic basis.* RAR/RXR transcription uses p300/CBP as obligate coactivators
`[no direct citation; textbook nuclear-receptor coactivator biology]`; p300/CBP inhibition collapses the
CIC-DUX4 programme, and PMID 41299516 reports it restores MHC-I in a CIC::DUX4 mouse.
*Test.* CIC::DUX4 line ± an iP300w-class tool compound ± ATRA, RNA-seq **with spike-ins** to address the
compositional-vs-absolute problem that fired `K-37-B1`; estimator, contrast and pseudocount declared before
the run.
*Falsifier.* **The RA-induced target set is NOT reduced by p300/CBP inhibition** (≥ vehicle fold-induction
retained) — **which would make a retinoid + p300/CBPi pairing mechanically compatible and worth testing as a
combination**, i.e. the falsifier is the more useful outcome.
*Why untested.* The two lines of work have **not co-occurred in any model found**. `Mechanistic`.

### [Forward Hypothesis 4] — MCL1 reliance in CIC::DUX4 is an MCL1-high / BCL-XL-low STATE, not a DUX4-domain consequence

*Statement.* MCL1-inhibitor sensitivity in CIC::DUX4 models tracks **BCL-XL level**, not fusion status.
*Mechanistic basis.* *BCL2L1* is lower on all three CIC lines (two below the Ewing minimum) with *MCL1* at or
above the Ewing median; Ewing lines depend genetically on **both** *MCL1* and *BCL2L1* (21/27 each, **neither
Ewing-selective**) **with no DUX4 domain anywhere.**
*Test.* BH3 profiling plus *BCL2L1* titration (overexpression / knockdown) in CIC::DUX4 tumoroids ± the DUX4
transactivation domain deleted; S63845-class sensitivity vs BCL-XL level across the tumoroid biobank
(PMID 40841360, which contains EWSR1::FLI1, EWSR1::ERG, CIC::DUX4 **and BCOR-rearranged** models), fusion
status as a covariate.
*Falsifier.* BCL-XL level does not predict MCL1-inhibitor sensitivity once fusion status is modelled, **or**
domain deletion abolishes MCL1 reliance.
*Why untested.* The tumoroid papers framed the result as "*MCL1* is a direct fusion target"; the BCL-XL axis
was not the question. **Consequence if true: the line becomes state-contingent, so the D1-only gate softens —
still cardiac- and feasibility-gated (F4–F5, no recruiting solid-tumour MCL1i study).** `Theoretical`.

### [Forward Hypothesis 5] — The CIC transcription-machinery sensitivity is a MYC-transcription-LOAD phenotype that a BCOR-rearranged or Ewing model will not share at matched exposure

*Statement.* At matched exposure, CDK9/CDK7/XPB/ecteinascidin sensitivity separates CIC-rearranged models
from BCOR-rearranged and Ewing round-cell models.
*Mechanistic basis.* Three independent groups, four mechanisms (PMIDs 42972022, 42302177, 42600063,
34903601), all MYC/Pol II-proximal — **and the genes are pan-essential in the DepMap Ewing proxy, which
means the window must be quantitative, not genetic.**
*Test.* The tumoroid biobank run against BTX-A51-class, Minnelide and an ecteinascidin with
**matched-exposure curves; report SELECTIVITY INDEX, not IC₅₀.**
*Falsifier.* BCOR-rearranged or Ewing tumoroids fall within **2-fold** of the CIC lines.
*Why untested.* The three studies used different panels; **no head-to-head exists.** `Mechanistic`.
**If it holds, it is the one CIC-class entry that would extend to D2 (CIC::NUTM1) and potentially inform
D4's BCOR branch.**

### [Forward Hypothesis 6] — Retinoid-induced "differentiation" and irreversible proliferative exit dissociate in the reservoir state

*Statement.* In a persister-enriched round-cell model, ATRA (± HDACi) induces differentiation markers
**without suppressing proliferative re-entry after drug withdrawal**, reproducing the RMS MRD result
(PMID 21755593); any reservoir response needs the **bulk-line 5–10 µM** range, not the pharmacologic
**28.6–513 nM** range.
*Mechanistic basis.* Arrest uncoupled from differentiation in RMS; **RA raising CD99 — the bulk marker — in
SK-ES-1**; RAREs closed by chromatin-based repression in non-APL AML (PMID 43173910).
*Test.* Derive persister-enriched populations from an Ewing line **and** a CIC-DUX4 line **separately**
(ADR-0029) by drug-tolerance selection; define state by **CD44 / CD99 sorting** plus a cycling reporter;
treat with RA at **28 nM, 100 nM, 500 nM, 5 µM** ± HDACi; withdraw drug; quantify **cycling re-entry over a
fixed washout** and clonogenic recovery. **Free choices declared before the run (ADR-0030):** estimator =
**median over biological replicates per branch**; contrast = `log2((median_RA + 0.5)/(median_vehicle + 0.5))`
on re-entry fraction (**pseudocount 0.5 is part of the statistic**); thresholds anchored to the
vehicle-treated fraction in the same sort; assay floor = the reporter-negative gate on an unlabelled control,
with its handling stated up front.
*Falsifier.* Re-entry is **reduced** by ≤500 nM RA in the enriched fraction in both branches **and** the
effect is larger in the enriched than the bulk-sorted fraction — which would make Direction A the live
reading.
*Why untested.* No persister-enriched round-cell retinoid experiment was found; **established lines are
CD99-high by selection.** `Theoretical`.

### [Forward Hypothesis 7] — p300 degradation beats p300 inhibition at matched engagement (replaces the retracted June FH-2)

*Statement.* At matched p300 engagement, **degrading** p300 depresses the ETV1/4/5 programme and restores
MHC-I **further** than iP300w-type **inhibition** in the same immunocompetent imChCDS host, because an
inhibitor leaves the protein as a **scaffold** for fusion-recruited complexes while a degrader removes it.
*Mechanistic basis.* CIC::DUX4 acts largely through direct p300 interaction (PMID 38275898, full text read);
BT-O2C degradation is cytotoxic in CDS lines at **IC₅₀ 152–221 nM** (PMID 40093518).
*Test.* Paired iP300w vs BT-O2C in imChCDS and CDS lines, **matched on residual p300 protein**; readouts
ETV1/4/5, **surface** MHC-I, CD8 infiltration, tumour growth; include a CIC-wild-type / Ewing line as a
specificity control and a **CBP-paralog readout**.
*Falsifier.* Inhibitor and degrader are equivalent on ETV/MHC-I/growth at matched engagement, or the degrader
shows no MHC-I effect.
*Why untested.* Degrader tools are recent (2025) and CIC::DUX4 models are few.
**⚠ Provenance note: June's Forward Hypothesis 2 was built on a MISATTRIBUTED citation (dCBP-1 → PMC8511258,
which is iP300w) and is RETRACTED. This replaces it. Do not re-cite dCBP-1 to that paper.** `Theoretical`.

---

## Atypical-Case Notes and Driver Applicability

**This is the heart of Vector 3.** Approximately 5% of tumours presenting as CIC-rearranged sarcoma on
clinical and histological grounds have **no confirmed fusion** on genomic testing. **This phenotype is one of
them, and the driver posterior is a coin flip: D1 cryptic CIC-DUX4 0.311 [0.133, 0.494] ≈ D4 phenocopy
0.306 [0.164, 0.476], 90% CIs overlapping.** Do **not** report D1 as leading. Do **not** state "it is not
CIC-DUX4" either — that is not established.

### 🔴 Fusion-confirmed only — HELD, and NOT presented as recommendations

| Entry | Why it is held | What would release it |
|---|---|---|
| **Junction ASO / siRNA / shRNA** | Needs the junction **sequence**; per-patient by construction; none published or registered anyway | Long-read WGS + RNA-seq resolving a junction |
| **Fusion-directed PROTAC; EB-TCIP-style rewiring** | Needs the **fusion protein** | same |
| **Junction vaccine / CAR-T / TCR-T** | Needs both a real fusion and a resolved junction (V4's lane; noted only) | same |
| **MCL1 "re-arm the DUX4 death program"** | **Demoted twice (Sims 8 and 10) and HELD on three independent axes**: driver-contingent (D1 / DUX4-family D2 only); phenotypically argued against (intact apoptotic priming — *though see the C4 qualifier*); and **cardio-gated** by prior anthracycline with a class troponin/EF signal and **no recruiting solid-tumour MCL1i trial**. Drop-out across driver-posterior sweeps **99.1% → 91.3%** as D1 rose — **do not over-state the demotion; it is HOLD, not dead** | A resolved CIC-class driver **plus** a cardiac-safe agent — or FH-4 showing it is state-contingent |
| **Fenretinide** | Death is **attenuated when EWS-FLI1 is knocked down and absent for EWS-ERG lines** — narrower than "fusion-confirmed": **EWS-FLI1 specifically** | An EWS-FLI1 fusion, which has not been reported here either |
| **EZH2i + ATRA / HDACi + RA combinations** | **Fusion-confirmed only in every source** (SS18-SSX-driven PRAME; PAX3-FOXO1; EWS-FLI1) | A branch-matched model |
| **DHX9 / R-loop route to TOP1-poison sensitivity** | **EWS::FLI1-dependent by mechanism** — it predicts a tumour without EWS::FLI1 would not share it | An EWSR1::ETS fusion |
| **CIC-branch G1/S (CCNE1–CDK2, WEE1, POLE)** | CIC::DUX4-direct genetics; **D1/D2 only**. And note the tension: *POLE*-high / repair-proficient fits D1, while the index phenotype's chemo response argues **repair-limited** | A resolved CIC-class driver |
| **p300/CBP inhibition** | **Fusion-contingent *as evidenced*** — the p300 dependency is the fusion's, and the CIC-DUX4 evidence is discounted to ~0.42. Applicability to a D4 phenocopy is **unchecked** | A resolved CIC-class driver, or evidence in a non-CIC round-cell model |

### Fusion-agnostic — still applicable, but **CHECKED, not assumed** (ADR-0029)

| Entry | What "fusion-agnostic" does and does not mean here |
|---|---|
| **HDACi, DNMTi, BETi, EZH2i (mechanism class)** | They act on **host chromatin**, so they apply in principle to a fusion-unconfirmed tumour. **But the documented effects are on the Ewing side only, and for EZH2i the one D1-branch chromatin observation argues it may not engage.** "Fusion-agnostic" describes the **mechanism class**, not a verified property of the effect in this phenotype. |
| **CDK4/6i** | Cell-cycle mechanism is fusion-agnostic — **but "driver-robust" is withdrawn.** CDK4 is expressed on both branches; on the CIC branch *CCND2* and *CCNE1* exceed the Ewing maximum, *CDK6* is at the floor, *RB1* is lower, and **a CIC-branch CDK4 dependency is unmeasured.** Also: it targets the **cycling bulk**, not the reservoir. |
| **BRD4 / BET** | Fusion-agnostic **and non-selective** — pan-essential in 95.2% of all lines, selectivity +0.009. There is no window shown anywhere. |
| **GPX4 / ferroptosis** | A metabolic dependency, fusion-agnostic **in principle, checked only on the Ewing branch**; the CIC-branch case is an **expression prediction** (*AIFM2*/FSP1 at the floor in all three lines). **GPX4 is also essential in 70.5% of all lines — that is the real constraint.** |
| **Dietary track (vitamin D, vitamin A/β-carotene, butyrate, sulforaphane, EGCG, curcumin)** | **Fusion-agnostic by construction** — these are host exposures and make no tumour-expression claim. **But any statement about the tumour's *response* (VDR, RAR/RXR, CYP24A1/CYP26, HDAC dependence) is tumour-intrinsic and UNCHECKED on both branches.** |
| **ADR-0029 hard constraint** | **None of the three CIC-DUX4 lines is in the DepMap CRISPR matrix (n = 0)**, so every CRISPR number in this vector is an **Ewing-proxy P1** number, and the pooled "round-cell" set is **24 Ewing + 3 CIC-DUX4**. Where a split was possible it was **expression only**, with the three CIC values given individually. **n = 3 is a direction.** |

**If the driver resolves:** a confirmed CIC::DUX4 junction re-opens the held rows and promotes the
p300/CBP, CCNE1–CDK2/WEE1/POLE and transcription-machinery lines; a **non-CIC** methylation class (BCOR,
Ewing) collapses them and leaves the fusion-agnostic chromatin, cell-cycle and dietary entries standing.
**Resolving the driver is the highest-value next action — long-read WGS + RNA-seq > DUX4 IHC > methylation
array, by EVSI (Sim 8).** Its purpose is now narrower than Era A claimed: it mainly serves to **re-open the
fusion-contingent options**, because the therapeutically decisive variable (DDR / cell state) was already
resolved by the clinical course. **This is a statement about information value, not a testing
recommendation.**

---

## Corrections carried forward (recorded, NOT retro-edited — ADR-0022 / ADR-0025 §1)

Era-A files are **preserved**. Nothing in `v3/` (June 2026) was edited by this run.

| # | Correction | Source of the correction | Consequence |
|---|---|---|---|
| 1 | **🔴 PMC10814785 / PMID 38275898 contains ZERO mentions of BRD4, EZH2 or CDK4** (full-text grep, 74,541 chars; the paper is p300-centric, 77 mentions). The June file cited it for **BET / EZH2 / CDK4 dependence in CIC-DUX4** | PROTAC/ASO specialist, defect D2 | **That dependence claim is UNSUPPORTED and downgraded.** A scan of 276 CIC-pool abstracts found **no CIC-DUX4 abstract** establishing BET or EZH2 dependency. **Do not re-cite it. Affects V1 as well as V3.** |
| 2 | **🔴 dCBP-1 was misattributed to PMC8511258 / PMID 34642317, which is about the p300/CBP INHIBITOR iP300w** (0 mentions of dCBP, degrader or PROTAC; 103 of iP300w) | PROTAC/ASO specialist, defect D1 | **June's Forward Hypothesis 2 is RETRACTED in place** and replaced by FH-7 above. The real CIC::DUX4 p300-degrader datum is **BT-O2C, PMID 40093518.** **Do not re-cite dCBP-1 to that paper.** |
| 3 | **🔴 ARV-771 was cited as PMID 27274050, which is an unrelated human-mobility paper. The correct PMID is 27274052** | PROTAC/ASO specialist, defect D3 | A wrong-PMID citation is a golden-rule-1 defect even when the PMID was not invented. Corrected. |
| 4 | **🔴 The tazemetostat regulatory record** — three events conflated under 2026-03-09 | Orchestrator live re-verification 2026-12-27 against the Federal Register, plus PROTAC/ASO defect D4 | **FDA approval of NDA 211723, all three indications, withdrawn effective 2026-06-22** (FR doc **2026-12367**, **91 FR 37120**: *"Approval is withdrawn as of June 22, 2026"*). **2026-03-06** = Epizyme's notification to FDA; **2026-03-09** = Ipsen's announcement; **2026-04-30** = Epizyme's withdrawal-request letter. **"Worldwide" is dropped** (HUTCHMED 2026-03-09, Eisai 2026-03-19 acted separately). **openFDA LAGS the Federal Register** — `drugsfda` shows "Discontinued" with no 2026 submission, the label is still effective 20260429 **with the indications present**, and the NDC `marketing_end` is 20290430. **An openFDA-only check would have missed the withdrawal entirely.** `.claude/agents/v3-lead.md` still carries the old date in its text; the corrected record above governs. |
| 5 | **🔴 EU tazemetostat status** | Orchestrator live re-verification 2026-12-27, EU Community Register | **No EU marketing authorisation has ever existed.** Three orphan designations, all 2018-03-21 to Ipsen Pharma, **none for any sarcoma**: `EU/3/18/2004` DLBCL **withdrawn** (removed 2026-04-10); `EU/3/18/2006` mesothelioma **withdrawn** (removed 2026-04-10); **`EU/3/18/2005` follicular lymphoma STILL ACTIVE.** So "the EU orphan designation was withdrawn in April 2026" is **two of three**, and **there was never an EU sarcoma designation to withdraw.** This corrects `translational-feasibility-layer.md`'s "F3 (EU)". |
| 6 | **🔴 "CDK4 is driver-robust (Sim 8)" withdrawn as written** | Synthetic-Lethality specialist | Correct wording: **"driver-plausible, branch-unchecked."** Affects `CLAUDE.md` and `.claude/agents/v1-lead.md`. |
| 7 | **🔴 GPX4's "reservoir-disjoint" framing is not supported** (27/27 Ewing bulk lines dependent) | Synthetic-Lethality specialist; layer tagged `[VERIFY]` by the orchestrator | **The ADR-0021 layer is NOT retracted.** This summary does not restate the unqualified framing. |
| 8 | **🔴 "Limited in vivo effect of palbociclib in CIC-DUX4" withdrawn** — the only retrievable abstract says palbociclib **blocked** mouse CDS growth, and the `entail` model scored the **opposite** claim as entailed (0.67) | Synthetic-Lethality specialist, caught by **re-reading the abstract** | The clearest worked example in this run of the `docs/12` boundary: **a score is never a verification.** |
| 9 | **🔴 "EZH2i restores immune visibility"** | Epigenetic specialist | **Superseded** by the trade-off wording. Must not be reproduced. |
| 10 | **🔴 `L-D1-CAUSAL` fell 0.45 → 0.25 (night 13); `L-D1-LOADING-SPLIT` fell 0.50 → 0.20 (night 14)** | Nights 13–14 | **Do not quote +0.2895 as a standing positive.** The arithmetic is correct; the "MHC-I rises" interpretation was removed. |
| 11 | **🔴 BMS-986158 `NCT03936465` "includes Ewing sarcoma" is unsupported by the registry record** | PROTAC/ASO specialist, defect D6 | Conditions are Solid Tumor Childhood / Lymphoma / Brain Tumor Pediatric; the eligibility text contains **no "ewing"**. **Not asserted here.** |
| 12 | **🔴 `SCOPE.md` violations in the superseded June V3 files, found independently by THREE specialists** | Differentiation (§5 "Patient Regimen Assessment", "this patient's" framing, per-component **"neutral / helpful" ratings**, a timing flag); PROTAC/ASO (June §4 "Practical implication for this patient" + a quoted valemetostat dose in actionable form); plus the Epigenetic file's patient-specific constructions | **Boundaries 1, 3, 4 and 5.** **Not reproduced here in any form.** Era-A files are not edited, so **those violations still stand in the June files** — an owner-level decision, flagged not resolved. |
| 13 | **Withdrawn figures with no pinned source** | Specialists | "Plasma butyrate ~1–13 µM" **withdrawn** (replaced by a derived **≈4 µM upper bound**); "ATRA ~1 µM clinically achievable" **not reproduced, `[VERIFY]`**; "dinaciclib 20 mg/kg" **unsupported by its abstract, not repeated**; the predecessor's "azacitidine + entinostat, MHC-I up in five patients" citation **remains unlocated — do not cite it.** |
| 14 | **Cosmetic, not corrected** | Dispatcher | `v6/epigenetic-reprogramming.md` stamps its perishable block "perishable from 2026-12-27" while its run date is 2026-12-26. **Recorded rather than silently edited** (ADR-0025 §1). |

---

## What I Could Not Establish

1. **Whether EZH2 inhibition affects class-I on the CIC-DUX4 branch at all.** No CIC-DUX4 EZH2i series exists,
   and **no CIC-DUX4 repressive-mark chromatin exists outside GSE248040/GSE248117** — night 8 **verified** it
   does not, and GSE248040 was re-mined 2026-12-22 and verifiably carries **no H3K27me3 track.**
   `L-D1-MHCI-chromatin` may be **structurally un-promotable on current public data.** ⚠ **"Search another
   repository" is not the test**, and this summary does not list repositories as a route.
2. **Which arm of the V3→V4 trade-off dominates** — NK missing-self lost vs CD8/NKG2D gained vs the NKG2A
   brake. **Direction 0.70; NO confidence is offered on the net.**
3. **Anything about surface peptide–MHC.** **Every MHC-I statement in this vector is transcript or chromatin.**
   The preprint and mouse papers' "MHC I expression" readouts were read at **abstract level only** — including
   **whether PMID 41299516's MHCI restoration is protein- or transcript-level** (`[VERIFY]`).
4. **Whether any CRISPR dependency in this vector holds on the CIC-DUX4 branch.** n = 0 CIC-DUX4 lines in the
   DepMap CRISPR matrix; **no CRISPR, no protein, no function.** The expression split is mRNA only, n = 3, and
   a **direction**. *Searched:* DepMap 24Q4, Cellosaurus (2026-12-26), twelve PubMed queries. *Not searched:*
   DepMap releases after 24Q4, Project Score/Sanger, BioGRID ORCS, GEO custom screens, Kitra-SRS and
   NCC-CDS2-C1 CRISPR, bioRxiv/medRxiv beyond PubMed indexing. **"Not found in X; Y not searched" — never
   "none exists."**
5. **Whether *SLFN11* is expressed in the index phenotype.** Never measured; predicted ~94%. The whole PARP/TOP1
   branch is conditional on it, and **the one branch that HAS been measured (the three CIC-DUX4 lines) has it
   at the assay floor.**
6. **Whether a differentiation mechanism touches the compartment that matters.** The reservoir has never been
   measured, and **every cell-panel number in this vector is systematically biased away from it** (CD99-high
   selection). **RAR/RXR/VDR/CYP26/CYP24A1/PRAME expression on the CIC-DUX4 branch: the ADR-0029 split was NOT
   RUN** (no cached DepMap table under `sims/*/data`; download out of scope for a literature refresh). The
   retinoid axis is therefore **unchecked, not "fusion-agnostic."**
7. **Peer-reviewed publication of CAMPFIRE.** Registry-posted results only; protocol, analysis populations and
   stopping rule not opened. `[VERIFY]`
8. **Whether the class-level EZH2i myeloid-risk argument (PMID 42599162) is correct.** It is a **perspective
   article**, tiered `Mechanistic`. PMID 42932438 (n = 1, no EZH2i exposure stated) is **consistent with, not
   evidence for**, it. **There is no valemetostat-specific SPM data.**
9. **Unread posted results that bear directly on the bridge:** `NCT03568656` (inobrodib solid tumours, results
   posted 2026-09-25) and `NCT06403436` (TT125-802, completed, no results). **`NCT03709680` ORR by tumour type
   not extracted.** All `[VERIFY]`.
10. **Whether the four still-RECRUITING tazemetostat records (`NCT05627232`, `NCT04812366`, `NCT05890352`,
    `NCT07407283`) are actually dosing** — not opened. **Registry status ≠ actual dosing.** Note the internal
    registry contradiction: `NCT05023655`'s own `whyStopped` says Ipsen discontinued **all** active
    tazemetostat trials.
11. **EMA/EU status for vorinostat, belinostat, valemetostat and tretinoin.** EMA search endpoints are
    robots-blocked (HTTP 403) and several guessed EPAR slugs returned 404 — **reported as BLOCKS, not zeros.**
    **PMDA not queried** for tazemetostat or valemetostat. **EU CTIS and WHO ICTRP not queried.**
12. **No CIC-DUX4 ASO, siRNA, shRNA or junction construct** in PubMed or ClinicalTrials.gov. **Not searched:**
    preprints, patents, conference abstracts, company pipelines.
13. **Mechanisms of OPN-6602, CP-383 and ARV-6723** — not established; deliberately omitted from the tables.
14. **Any human tumour measurement after dietary HDAC/DNMT/retinoid/vitamin-D exposure, in any tumour type.**
    None located (a **0-record** PubMed query, named in the specialist file). **No primary source located** for
    butyrate systemic concentration, for curcumin → BRD4/H3K27ac, or for adult ATRA peak plasma.
15. **Depth.** Full text was read for **only two papers** in this vector (PMC8511258 and PMC10814785, by
    keyword grep) plus the Ewing-RA methods (PMC11119684). **Everything else is abstract level.** Any claim
    needing a figure, a concentration or a methods detail is `[VERIFY]` and was not made.

### Red-team pass (ADR-0017, one pass, at the lead level)

1. **Load-bearing assumption.** That **the driver is CIC-class (D1/D2, ~0.42)**. The entire p300/CBP leg of the
   MHC-I bridge, the whole transcription-machinery family, the CIC-branch G1/S axis and the MCL1 "re-arm"
   reading rest on it. **It is a coin flip.**
2. **Disconfirmation, searched as hard as confirmation.** Pulled *against* the leading position: the night-13
   fall of `L-D1-CAUSAL`; `L-D1-MHCI-chromatin`, which argues EZH2i is the **wrong tool** on D1;
   `L-V3-PRC2dep` and `L-V3-SLFN11` **KILLED**; the CAMPFIRE non-separation; the 0/10 palbociclib + ganitumab
   study; olaparib + irinotecan ORR 6.3% in Ewing; S64315's **zero** responses with cardiac DLTs; CFT8634's
   biomarker-enriched **R2**; the GPX4 result that removes the layer's disjointness argument; the withdrawn
   palbociclib claim; the retinoid MRD null; **and the retinoid/vitamin-D/butyrate literature returning a
   genuine ZERO in CIC-rearranged sarcoma.** **No published paper was found showing EZH2i raising class-I on a
   CIC-DUX4 model** — that is a **gap, not support**.
3. **Best alternative outside the lane.** **MYC-axis transcription** (CDK2/CDK9, Minnelide/XPB, ecteinascidins)
   is CIC-class-direct, covers D2, and fits none of the V1–V4 chromatin framings — **flagged as a
   supplementary-team candidate, not forced into a vector, and not a fifth vector.** Separately: the
   **cell-state / DDR layer** may explain more of this tumour's clinical picture than any epigenetic entry
   here.
4. **Flip test.** If the driver is **D4** (Ewing-like or other phenocopy): the p300/CBP leg, the
   transcription-machinery family, the CIC G1/S axis and the MCL1 "re-arm" line all **lose applicability**;
   what survives is the fusion-agnostic chromatin class (HDACi/DNMTi/BETi/EZH2i **as a class**), CDK4/6i (with
   its negative-leaning clinical record), GPX4 and the dietary track. If the driver is **D1**: the EZH2i leg is
   **demoted further** by the chromatin argument, while the p300/CBP leg strengthens. **Either way the MHC-I
   bridge does not come out load-bearing — which is why it is revised rather than defended.**
5. **Steer audit.** The dispatch supplied the three threads, the tazemetostat/EU corrections and the GPX4
   tagging. I **applied them as instructed where they were verification results** (the primary-record dates,
   the EU register, the 0.25 carry for PMID 41299516) and **tested rather than adopted the interpretive ones**:
   the conclusion that **neither leg of the bridge is load-bearing** is mine, not the brief's, and I reached it
   by reading the two challenges *with* Thread 3 rather than letting Thread 3 offset them. Where the specialists
   disagreed with the brief's framing (Epigenetic corroborated 2026-03-09 as the **announcement** date against a
   primary source; Synthetic-Lethality added a BH3-logic qualifier to the MCL1 demotion) I **carried the
   difference rather than flattening it**. A steer supplies no evidence tier.

---

## Verification, grounding and tooling record

| Step | Outcome |
|---|---|
| **OpenMed NER grounding** (`scripts/openmed_ner.py --team v3-lead`) | **RAN, exit 0** on 95 entity strings → 178 TSV rows across three models (`oncology_detection_superclinical`, `pharma_detection_superclinical`, `protein_detection_pubmed`). Genes/proteins tagged `Gene_or_gene_product` / `protein` (0.78–0.95), drugs `CHEM` / `Simple_chemical` (0.76–0.93), cancers `Cancer`. **Known CLI artifact reproduced: newline-separated names are merged into multi-entity spans, so some confidences are span-level, not per-entity.** **Not cleanly recognised:** `CBP` typed `Organism` at **0.141**; `ZEN-3694` typed `Cell` at **0.301**; `iP300w` fragmented (`w` as `Organism`, 0.424); `CIC-DUX4` and `ETV4` typed `Organism` — **a tagger artifact, not a recognition**; **`tulmimetostat` and `mevrometostat` returned NO span at all** (newer INN strings). **Grounding confirms names, not claims, and is not evidence tiering.** |
| Specialist tooling (all 2026-12-26, inherited, not re-run) | `pubmed_fetch.py` **RAN exit 0** across all four specialists (pools 3–499 records, `--retmax 500 --require-abstract`); **every PMID cited in this vector is a record NCBI returned in those runs.** `research_models.py rank --rerank` **RAN exit 0** on 9 + 5 + 8 + 12 pools — **reading order only.** `research_models.py entail` **RAN exit 0** on 15 + 16 + 12 + 14 claim/abstract pairs. `research_models.py check --team v3-lead` and `openmed_ner.py --check` **exit 0** (weights cached). |
| **`entail` outcomes that mattered** | **Two `neutral` returns were re-read against the abstract and the sentences were present** (β-carotene "regardless of tar or nicotine content"; butyrate SaOS-2 "differentiated phenotype at 0.1–1 mM"). **One `entailment` return at 0.67 was WRONG** (palbociclib "limited in vivo effect") and was caught by re-reading the abstract → **claim withdrawn.** **One `neutral` at 0.65** (June's dCBP-1 claim) was resolved by a **full-text grep returning 0 mentions** → claim retracted. Deliberate false controls returned `contradiction` / `neutral` as designed. **No score cleared any `[VERIFY]` tag.** |
| Live regulatory re-verification for this reconciliation | Tazemetostat FDA and EU records **re-verified live 2026-12-27 by the orchestrator** against the Federal Register (doc 2026-12367, 91 FR 37120) and the EU Community Register; carried into Thread 1 and Corrections 4–5 above. All other perishable status is **inherited from the specialists' 2026-12-26 live reads and date-stamped as such** — it was deliberately not re-queried, to preserve that verification record. |
| **`SCOPE.md` enforcement pass over this file** (the duty that went unexercised last run) | **RAN.** No person-directed imperative; no `[PATIENT TAKING]` construct; no `currently taking` / `his|her regimen`; no per-person helping/neutral/harmful verdict; **no dose a reader can act on and no dose column anywhere** — the few trial exposures that carry an argument (β-carotene 20 mg/day in ATBC; 30 mg/day + 25,000 IU retinyl palmitate in CARET; RA 5–10 µM in SK-ES-1; ATRA 28.6–513 nM in 14 children with APL) appear **only in prose, only as what a named trial administered or an assay measured, and only where they carry the concentration-mismatch argument.** No start/stop/sequence/timing instruction. Every "discontinued"/"withdrawn" hit refers to a **drug product's marketing status or a trial arm**, never to a person. |
| ADR-0030 declaration for this file | **No new statistical computation was performed at the lead level.** Every number is quoted from a specialist file, a register row, a primary source or a live API, **with the estimator carried as that source recorded it** — including the two that differ by construction: Chronos `selectivity` computed against **all lines including Ewing** (Sim 2's convention, a different quantity from v5's round-cell-vs-other), and expression contrasts in `log2(TPM+1)` where **the +1 is the file's own pseudocount, not the +0.5 of nights 11+**. **A differing pseudocount or comparator is a different quantity, not a failed reproduction.** |

---

*Vector 3 — Hot Patching, run 6. Reconciliation written 2026-12-27 from four specialist files authored
2026-12-26; no specialist file was regenerated and no Era-A file was edited.*

*Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a protocol, not
a second opinion, and not a testing or treatment recommendation.** The unit of analysis is a disease
phenotype, not a person (`SCOPE.md`). Nothing here assesses any individual's regimen or recommends starting,
stopping, delaying, substituting, sequencing or timing any therapy — questions of that kind belong with the
treating oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing
and the authority to act. **Clinical / Experimental track: not naturally achievable; for awareness only.**
**Revisit when:** a CIC-DUX4 junction is resolved by long-read WGS + RNA-seq; a methylation class returns;
`NCT03568656` or `NCT06403436` results are read; the EMA/PMDA records are checked by a non-blocked route;
`NCT06414434` (BTX-A51) reports its CIC cohort; or any p300/CBP or BET degrader is registered. **Regulatory
and trial status is perishable from 2026-12-26 (specialist reads) / 2026-12-27 (the tazemetostat
re-verification).***
