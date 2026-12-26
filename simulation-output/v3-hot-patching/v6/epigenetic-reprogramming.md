# V3 Epigenetic Therapy Specialist — Epigenetic Reprogramming (Run 6 refresh, 2026-12-26)

**One-line summary:** A literature-and-status refresh (PubMed window 2026-06-01 → 2026-12-26; perishable
status re-read live 2026-12-26) of the clinical epigenetic-modifier classes — EZH2 modulators, HDAC
inhibitors, DNMT inhibitors, BET inhibitors — and the weak dietary modulators, framed through the V3 → V4
MHC-I bridge for the **Era-B index phenotype** (small round-cell sarcoma, CIC-like / Ewing-like, no
confirmed fusion; `CASE-BASELINE.md`). **Deliberately excludes:** differentiation therapy, PROTAC/ASO
constructs and the full EZH2i/BETi/CDK4-6i trial landscape (other V3 specialists), the PRC2/BET/p300
*dependency* mapping (synthetic-lethality specialist — only cross-referenced here), and anything about any
individual's regimen (`SCOPE.md`; the unit of analysis is a disease phenotype, not a person).

**Confidence: medium-low overall** — class-level pharmacology is real, but **every** MHC-I statement in this
file is transcript or chromatin (never surface peptide–MHC); the only direct evidence on the two leading
driver branches is one Ewing functional pair (two lines, one night) and one mouse CIC::DUX4 paper read at
abstract level; and the single most-discussed agent (tazemetostat) is not a live option anywhere.

**Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation.** No dosing, no start/stop/delay/substitute/sequence instruction, no assessment of
any individual's regimen. Published trial exposures appear only in prose, as what a study administered or
measured.

---

## MHC-I Upregulation Candidates (V3 → V4 Bridge — TOP SECTION, mandatory)

For the V4 lead and the orchestrator. **Read the three framing blocks before the table.**

### Framing block 1 — this bridge is a TRADE-OFF, not a win (carry this wording)

> **Raising *HLA-B* removes a missing-self signal.** The *ULBP* cluster is also PRC2-marked and also rises
> (*ULBP1* +0.71 / +0.50, *ULBP2* +1.03, *ULBP3* +0.36 / +1.18), as does ***HLA-E*, the NKG2A brake**
> (+0.65 in RDES). EZH2 inhibition does not simply "make the tumour visible": it **re-routes the kill
> mechanism**, from NK missing-self toward CD8/NKG2D, while partly arming the NKG2A brake. **Which arm
> dominates is unknown and unmeasured** — **confidence 0.70 that the direction of the trade-off is real; no
> confidence offered on the net.** (Sources: `protocol-v5.md` §5 item 3; `findings-ranking.md`; Sim 17 §4f.
> Ewing / P1 — two EWSR1::FLI1 lines, RDES and SKES1, one night, `Preclinical-Cell`.)

The sentence "EZH2i restores immune visibility" — which the 2026-06-14 predecessor of this file used in
substance — is **superseded** and must not be reproduced. The same trade-off logic applies, in principle, to
any agent that raises class-I **and** NKG2D-ligand/*HLA-E* transcription together; it has been **measured only
for EZH2 inhibition**, in two Ewing lines.

### Framing block 2 — on the CIC-DUX4 (D1) branch an EZH2 inhibitor may be the WRONG TOOL

`L-D1-MHCI-chromatin` (confidence **0.55**, `CORROBORATED` nights 6 and 9, explicitly **NOT promoted**;
`protocol-v5.md` §5 item 4): class-I **promoters look competent** on the CIC-DUX4 branch — *HLA-B* carries
H3K4me3 in **0/3** primary tumours and **0/4** cell-line samples as the **least-active** gene, while
*NLRC5*'s own promoter is **open in 7/7** — yet the presentation module is transcriptionally **low**
(`L-D1-MHCI`, **0.90**, `CORROBORATED` nights 5 and 10; **Preclinical-Cell + Mechanistic; Ewing comparator;
no protein, no surface peptide–MHC**). If both hold, the lever on that branch is a **transactivator, not
chromatin**, and a PRC2 inhibitor acts on a repressive mark the branch may not be using. **This branch carries
one of the two joint-highest driver posteriors (D1 0.311 ≈ D4 0.306, 90% CIs overlapping — a coin flip; do not
report either as leading).**

⚠ **What would test it is not "search another repository."** A third night needs CIC-DUX4 **repressive-mark**
chromatin outside GSE248040/GSE248117, and **night 8 verified that it does not exist** (GSE248040 was also
mined on 2026-12-22 and verifiably carries no H3K27me3 track — `evidence-refresh-2026-12.md`). The row may be
**structurally un-promotable on current public data.** This file does not list repositories as a route.

### Framing block 3 — the evidence base for the Ewing side is narrower than it reads (ADR-0029)

The DepMap "round-cell" set is **24 Ewing + 3 CIC-DUX4 lines pooled**; anything computed against it without a
branch split is an **Ewing / P1** claim. Applied here:
- `L-V34-HLAB` (H3K27me3 preferentially marks *HLA-B*; 0.90): qualifying data = **18 Ewing / EWSR1::ETS lines**
  — **Ewing / P1**, no CIC-DUX4 line anywhere in the three qualifying nights.
- `L-V34-HLAB-fn` (EZH2i raises *HLA-B*; 0.80): **two Ewing lines on one night** — tazemetostat *HLA-B*
  **+1.15** log₂ (RDES, p = 4.1 × 10⁻⁴) and **+3.54** (SKES1, p = 0.029) vs *HLA-A* +0.16 / +0.47 (both ns) —
  **Ewing / P1**, and SKES1 carries the result (RDES residual z = +0.95 vs SKES1 +2.54).
- "Fusion-agnostic" is **CHECKED, not assumed**. For the EZH2i → class-I claim it was checked on the **Ewing**
  branch only; on the CIC-DUX4 branch it is **unchecked and the one piece of chromatin evidence argues against
  it.** The label "fusion-agnostic" below describes the *mechanism class* (acts on host chromatin), **not** a
  verified property of the effect in this phenotype.
- The releasable set under EZH2i is **{*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}**; the unmarked set is
  **{*HLA-A*, *HLA-C*, *B2M*, *HLA-E*, *NLRC5*}** (`L-V34-HLAB-spec`, **KILLED** as an *HLA-B*-specific claim).
  Related kills, not to be restated as live: `L-V34-NLRC5-sep` (the direct/indirect split — direction was
  wrong; *HLA-B* is the **most** *NLRC5*-coupled member, partial ρ 0.607) and `L-V34-HLAB-tissue` (the
  chromatin preference does **not** transfer to transcript in primary tissue: *HLA-C* is lowest in 5/7 primary
  Ewing tumours, *HLA-B* in 2/7).

### Candidate table

Directness rung per `docs/10`; **this phenotype has no P0 anchor** (`CASE-BASELINE.md` §5a).
"CIC-DUX4-direct" evidence is discounted to the D1+D2 posterior (~0.42), not excluded.

| Candidate | Documented MHC-I effect | Tier | Directness / branch | Trade-off or caveat | F-band (live 2026-12-26) |
|---|---|---|---|---|---|
| **EZH2 inhibition** (tazemetostat as the tool compound; class) | *HLA-B* +1.15 / +3.54 log₂ in two Ewing lines; module-wide (*TAP1*, *PSMB8/9* marked); **interferon mediation tested and rejected** (median IFN log₂FC +0.08 / +0.18) | `Preclinical-Cell` | **P1 (Ewing only, two lines, one night)**; **none on D1** | **Trade-off (block 1).** **D1: possibly the wrong tool (block 2).** Transcript only. Newer class-level safety argument (PMID 42599162). | **F5-global** for tazemetostat; no round-cell/CIC EZH2i trial anywhere |
| **p300/CBP inhibition** (cross-reference; owned by synthetic-lethality/PROTAC specialists) | **Mouse CIC::DUX4 model (imChCDS): genetic CIC::DUX4 inactivation or P300/CBP inhibition "restores MHCI expression"** and converts a cold microenvironment to hot (PMID 41299516, *Mol Cancer* 2025, abstract level) | `Preclinical-Animal` / `Preclinical-Cell` | **CIC-DUX4-direct, discounted (~0.42); mouse; D1 only** | ⚠ **The in-silico support for it in this repository has FALLEN — see "Post-v5 corrections" below.** Class-I readout method not verified (`[VERIFY]` full text) | **F3** — no sarcoma arm in any p300/CBP trial |
| **HDAC inhibitors** | Human sarcoma lines: decitabine + entinostat **increased MHC I** (PMID 42368028, **bioRxiv preprint, not peer-reviewed**, lines unnamed in abstract); glioma lines (PMID 31737100); osteosarcoma: HDAC3–NCOR1–RUNX2 repression of type-I IFN, HDAC3i + anti-PD-1 regression in syngeneic mice (PMID 42678247) | `Preclinical-Cell` / `Preclinical-Animal` | **P2 (non-round-cell sarcoma) / P3**; **no Ewing or CIC-DUX4 MHC-I measurement found** | Interferon/viral-mimicry route is **ligand-agnostic**: it would also move PD-L1/PD-L2 (42678247) and, by the EZH2 analogy, possibly NKG2D ligands and *HLA-E* — **never measured here.** The trade-off in block 1 is **unmeasured, not absent** | Approved drugs exist for other cancers (F4 for sarcoma use); paediatric sarcoma trials: `NCT07888114` (entinostat, PAX-fusion), `NCT04308330` (vorinostat + chemo, incl. Ewing) |
| **DNMT inhibitors** (decitabine, azacitidine, guadecitabine) | Same preprint (42368028, mouse KP Sarc + human lines); breast cancer: guadecitabine + IFN-γ (PMID 29339738); MPNST: decitabine upregulates **immune-response genes** without direct killing, azacitidine is directly cytotoxic (PMID 42552623) | `Preclinical-Animal` / `Preclinical-Cell` | **P2 / P3**; none on either branch | The two nucleosides **differ in targets** (42552623) — do not pool them. Hypomethylation alone is **not** cytotoxic in a PRC2-deficient sarcoma | Approved for MDS/AML (F4 for sarcoma); no sarcoma DNMTi trial found |
| **BET inhibitors** | Context-dependent direction; **still the weakest class for MHC-I** | `Preclinical-Cell` | P3 | Nothing new this window changes this. Rationale lives in V1/synthetic-lethality | Both BMS-986158 trials **COMPLETED** |
| **Sulforaphane / butyrate / EGCG** (dietary) | **No measurement of tumour MHC-I after dietary exposure in any tumour type found** | `Mechanistic` | P4 | Exposure-unestablished; concentration mismatch (dietary section) | n/a |

### Post-v5 corrections this section must carry (they are newer than `protocol-v5.md` and change its §0 row 6)

1. **`L-D1-CAUSAL` fell to 0.25 on night 13 (2026-12-26), from 0.45.** v5 §0 row 6 reported the p300/CBP
   (iP300w) class-I module median rise **+0.2895** as this lane's strongest causal positive. Night 13
   reproduced night 11's arithmetic exactly (**+0.2895** / housekeeping **−1.3010** / *ETV4* **−7.0228**) but
   **`K-37-B1` FIRED**: measured with a within-sample **percentile rank** (invariant to the compositional
   artefact) the module rises only **+1.403 percentile points against a declared +2.000 bar**, and the
   replicate panel medians interleave (two-sided Mann–Whitney 3v3 **p = 1.0000**). **The module-level reading
   is removed.** **Do not quote +0.2895 as a standing positive without this.** What survives is the *literature*
   claim (PMID 41299516, mouse, abstract level), not the in-silico one. *(Superseded number kept visible, not
   deleted: +0.2895 is correct arithmetic; its interpretation as "MHC-I rises" is what was removed.)*
2. **`L-D1-LOADING-SPLIT` fell to 0.20 on night 14, from 0.50** — the pre-registered falsifier fired in
   GSE295623/GSE295624 (HEK293T, HA-CIC::DUX4 vs empty vector). **Bound that keeps it off zero:** HEK293T does
   not express the immunoproteasome (*PSMB8* absent, *PSMB9* below floor), so the refutation is **silent on the
   immunoproteasome half.** (Relevant here because *PSMB8/9* are two of the four EZH2i-releasable genes.)
3. **The transactivator axis gained its first *functional* evidence — off-lineage.** `L-V34-NLRC5-FUNC`
   **0.88** (nights 13–14): in GSE202852 (EndoC-βH1, a **pancreatic β-cell line, P3/P4**; siNLRC5 vs siCT, 6
   paired replicates) **all nine** class-I module genes fall, module median **−0.8307** vs housekeeping
   **0.0111**, at the **0.00th percentile of 10,000 random 9-gene panels**, *TAP1* **−0.9220**, *PSMB9*
   **−1.0383**, and it is **not** a general interferon collapse (*STAT1* flat, −0.0118); and in GSE233194
   (mouse B16F10, *NLRC5* **activation**, **P4**) the class-I module rises **+2.086** in the TDMa arm **while
   the interferon programme falls** (*Oas1a* −3.948, *Stat1* −1.422; 6/6 sign agreement), which no bystander
   effect can produce.
   ⚠ **No *NLRC5* perturbation exists in ANY sarcoma model in ENCODE, LINCS or GEO** (`L-V34-NLRC5-SARCOMA-GAP`,
   0.90, `STALLED`, searched by name with counts). `L-V34-NLRC5` itself is **0.65**, and the claim is that
   *NLRC5* is **low in this family, not lowest** (against Ewing it is flat).
   **Sarcoma-lineage functional evidence does exist in the literature, at abstract level only:** PMID
   **40820374** (*Scand J Immunol* 2025;102(2), "Essential Role of NLRC5 in Cancer Immune Surveillance and
   Cancer Immunoediting"): *Nlrc5*⁻/⁻ mice show **increased propensity to develop MCA-induced fibrosarcoma, a
   higher growth rate and significantly reduced survival** vs *Nlrc5*⁺/⁺ (*Rag1*⁻/⁻ controls similar), and
   cell lines from *Nlrc5*⁻/⁻ tumours were **not immunoedited** (efficiently controlled when implanted in
   immunocompetent hosts). **Mouse, chemically induced, fibrosarcoma not round-cell → P2/P3.** Full text is
   paywalled (403); **`[VERIFY]` is cleared for abstract-level claims ONLY.** A second, newer abstract-level
   item: PMID 42326466 (*Immunother Adv* 2026; B16-F10 melanoma, tumour-intrinsic *NLRC5* expression needs both
   CD8⁺ and NK1.1⁺ cells for control) — **P4**.

**Net statement for V4 (what this section does and does not say):** an epigenetic MHC-I-raising route is
documented in *other* tumour types and in **two Ewing lines**; it is **a re-routing, not a restoration**; it
has **not been measured on the D1 branch, where chromatin evidence argues it may be the wrong lever**; and the
repository's only in-silico support for the D1-direct alternative (p300/CBP) **lost its module-level reading
on night 13.** Nothing in this section is a testing or treatment recommendation.

---

## What changed since 2026-06-14, class by class

"New" = a primary source or live status that did not exist in, or was not carried by, the 2026-06-14
predecessor. **"No change" is a legitimate result and is stated plainly.**

| Class / track | Verdict | What is new | What is unchanged |
|---|---|---|---|
| **EZH2 modulators** | **New on safety and status; no change on sarcoma access** | (1) **Class-level safety argument:** PMID 42599162 (*Clin Cancer Res* 2026) states Ipsen withdrew tazemetostat "from all markets and indications" in March 2026 after SYMPHONY-1 (hematologic SPMs 5.7% vs none) and **argues the myeloid risk is on-target EZH2 biology**, bearing on other EZH2 programmes (it names prostate phase 3s). *It is a perspective/argument, not trial data* — tier `Mechanistic`. (2) Ewing GD2 work: PMID 42962070 (*Mol Cancer Ther* 2026: tazemetostat raised GD2 in culture and xenografts but could not hold it in a metastatic model; **+ entinostat** gave tumour control with GD2.CAR T) and preprint PMID 42539056 (tazemetostat GD2 induction **model-dependent, not consistently reproducible**; **impaired T-cell proliferation** in vitro while enhancing per-cell cytolysis). (3) Repository-internal: the *HLA-B* functional pair, `L-V3-PRC2dep` and `L-V3-SLFN11` kills, the trade-off wording — none of which the predecessor had. (4) A case report (PMID 42932438) of therapy-related AML with **biallelic *EZH2* inactivation** after chemoradiotherapy for paediatric Ewing sarcoma — **n = 1, no EZH2i exposure stated**; reported only as *consistent with* the class-safety argument, not as evidence for it. | **Still no EZH2i trial in Ewing, round-cell or CIC-rearranged sarcoma** (CT.gov, live; below). Mechanism class unchanged: PRC2/H3K27me3 de-repression. |
| **HDAC inhibitors** | **Mostly no change; two P2 signals and two registry facts** | PMID 42368028 (preprint; decitabine → entinostat sequential; mouse KP Sarc + human sarcoma lines up MHC I); PMID 42678247 (osteosarcoma HDAC3); PMID 42962070 (entinostat as GD2 inducer in Ewing/osteosarcoma xenografts). Registry: `NCT04308330` (vorinostat + vincristine/irinotecan/temozolomide, relapsed solid tumours incl. **Ewing**; phase 1; RECRUITING) and `NCT07888114` (entinostat, paediatric PAX-fusion soft-tissue sarcoma; RECRUITING). | Romidepsin–Ewing efficacy paper (PMID 41463266, 2025) predates the window and is **unchanged**; **no round-cell/CIC MHC-I measurement for any HDACi** found. Romidepsin has no active sarcoma trial (carried from 2026-12-18; not re-queried by drug today). |
| **DNMT inhibitors** | **No change in access; two P2 papers** | PMID 42368028; PMID 42552623 (MPNST: decitabine vs azacitidine differ; hypomethylation alone not cytotoxic). | No DNMTi trial in round-cell/CIC sarcoma found (CT.gov: Ewing × DNMTi query returned only `NCT01241162`, a **COMPLETED** decitabine-then-vaccine study). The predecessor's un-sourced "azacitidine + entinostat, MHC-I up in five patients" citation **remains unlocated** (below). |
| **BET inhibitors** | **No change** | No BETi paper in round-cell or CIC-DUX4 in the window. Osteosarcoma BETi/Th17-Treg (PMID 43052505, P2) and MDM2-recruiting BET/P-TEFb degraders in a paediatric-sarcoma panel (PMID 42318649, preclinical) are adjacent. | **Both BMS-986158 trials `NCT02419417` and `NCT03936465` are COMPLETED** (the predecessor did not give status). BETi remains the weakest MHC-I class. CIC-rearranged work moved toward **MYC-axis transcription** (CDK2 + CDK9, PMID 42972022; Minnelide, PMID 42302177) — outside this lane. |
| **p300/CBP (bridge only)** | **New in-silico result and then a fall; no sarcoma trial** | PMID 41299516 (mouse CDS MHCI restoration; first indexed in the 2026-06-25 refresh, i.e. after the predecessor) and the night 11 → 13 rise-and-fall of `L-D1-CAUSAL` (above). | **No sarcoma arm in any p300/CBP trial** (live, below). |
| **Dietary modulators** | **No change** | **Nothing found in the window:** PubMed query `(sulforaphane OR butyrate OR EGCG OR curcumin OR dietary) AND (HDAC OR DNMT OR histone acetylation OR DNA methylation OR EZH2) AND (sarcoma OR Ewing OR MHC class I OR antigen presentation)`, 2026/06/01–2026/12/31, returned **0 records** (this is a claim about that query, not about the literature). Only tangential: preprint PMID 43059843 (SAM supply controls DNA-methylation *turnover* in synovial-sarcoma lines). | Exposure-unestablished chain unchanged. Real-source PMIDs now attached to the predecessor's un-numbered citations (below). |

---

## Ranked Candidate List

| Rank | Compound / class | Mechanism (molecular) | Tier | In this tumour? | Directness | Cross-vector | Fusion-dependence |
|---|---|---|---|---|---|---|---|
| 1 | **HDAC inhibitors** (vorinostat, romidepsin, entinostat, belinostat) | Class I/II HDAC inhibition → ↑H3K27ac/H4ac at APM loci; derepression of endogenous retroelements → nucleic-acid sensing → type-I IFN → STAT1/IRF1 → class-I/APM transcription (shown in osteosarcoma for HDAC3, PMID 42678247) | `Clinical-Trial` (approved for T-cell lymphomas; sarcoma use trial-only) / `Preclinical-Cell` for MHC-I | **None direct.** Closest: romidepsin potentiates VDC/IE-class agents in Ewing lines (PMID 41463266) — that is chemosensitisation, not MHC-I | P1 (Ewing efficacy) / P2–P3 (MHC-I) | V4 bridge; V1 (SLFN11-route per `chemosensitivity-ddr` layer — **Ewing-branch lever KILLED, see below**) | Mechanism class host-chromatin; **effect on either branch unmeasured** |
| 2 | **DNMT inhibitors** | Nucleoside incorporation → DNMT trapping → passive demethylation; retroelement derepression → IFN | `Clinical-Trial` (MDS/AML) / `Preclinical-Animal` (sarcoma preprint) | **None direct** | P2 | V4 bridge | Host-methylome; branch effect unmeasured |
| 3 | **EZH2 inhibitors** (tazemetostat; valemetostat; successors) | EZH1/2 SET-domain inhibition → ↓H3K27me3 → de-repression (class-I module incl. *HLA-B*/*TAP1*/*PSMB8/9*; also *ULBP1–3*, *HLA-E*) | `Preclinical-Cell` (two Ewing lines) for MHC-I; `Established` only for epithelioid sarcoma/FL, **now withdrawn** | **Ewing yes (two lines); D1 none, chromatin argues against** | P1 (Ewing) / none (D1) | V4 bridge (**trade-off**) | **Branch-contingent** |
| 4 | **BET inhibitors** | BD displacement of BRD4 from H3K27ac → super-enhancer collapse | `Clinical-Trial` (completed phase 1/2 incl. paediatric) | None direct | P3 | V1 primary | Fusion-agnostic mechanism; MHC-I direction inconsistent |
| 5 | **Sulforaphane** | Weak class-I HDAC inhibition (HDAC3 depletion via 14-3-3/Pin1, PMID 21624135; HDAC-inhibition in PBMC after sprout ingestion, PMID 17259330) | `Preclinical-Cell` (+ human PBMC pharmacodynamics) | None | P4 | V1, V4 | Exposure-unestablished at tumour |
| 6 | **EGCG** | Reported competitive DNMT inhibitor, Ki 6.89 µM in a cell-free assay (PMID 14633667) | `Preclinical-Cell` | None | P4 | V1 | Bioavailability-limited |
| 7 | **Butyrate** | HDAC inhibition at colonic-luminal concentrations | `Preclinical-Cell` | None | P4 | V4 | Systemic exposure unestablished |
| 8 | **Curcumin** | Broad polypharmacology; BRD4/H3K27ac claim still without a located primary source | `Preclinical-Cell` | None | P4 | V1, V4 | Bioavailability-limited |

Rank order is by **how much of the MHC-I mechanism chain is documented in any sarcoma**, not by therapeutic
promise. EZH2i is ranked 3 despite carrying the only Ewing-line functional data because **its D1-branch
premise is contradicted and its access is nil.** No rank here is a recommendation.

---

## Detailed Entries

### 1. EZH2 modulators — status, mechanism, and what is no longer live

**Mechanism.** EZH2 (PRC2 catalytic subunit with EED, SUZ12) deposits H3K27me3. Inhibition lowers H3K27me3
at PRC2-marked loci. In Ewing lines the marked class-I set is {*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}; *HLA-B*'s
promoter is **bivalent** (H3K4me3 10.684× alongside H3K27me3 3.634× across 18 lines — `L-V34-HLAB-bivalent`,
0.80, post-hoc, same data and night as the parent row), i.e. **poised, not silenced**.

**Not-live routes — stated so a reader does not restate them.**
- **PRC2/EZH2 → *SLFN11* de-repression is KILLED on the Ewing branch** (`L-V3-SLFN11`, **confidence 0.20** that it
  transfers as a therapeutic lever). Ewing lines are *SLFN11*-**high** (median **6.51** log₂ TPM+1, **97.7th**
  pan-cancer percentile, above SCLC's 65.7); A673's *SLFN11* locus carries H3K4me3 **0.865** / H3K27ac **0.663**
  and **zero H3K27me3**; and *SLFN11* knockout gives round-cell lines a **fitness gain** (+0.170 vs −0.024,
  p = 6.8 × 10⁻¹⁰). **There is nothing at this locus for an EZH2 inhibitor to de-repress.** It stays open
  **only on the CIC-DUX4 branch**, where *SLFN11* is off — the three CIC-DUX4 values (as recorded in `protocol-v5.md`
  §1.1; units as recorded there) are **0.275 / 0.903 / 0.029** against an Ewing median of **6.512** — and the
  blocker there is concrete: **no CIC-DUX4 line has histone ChIP-seq in ENCODE.** The verified SCLC paper
  (PMID 28196596, *Cancer Cell* 2017) is the origin of the idea and is **not** evidence about this family.
- **PRC2 is not a survival dependency** (`L-V3-PRC2dep`, **KILLED**): **0/27** lines EZH2-dependent, mean gene
  effect **+0.010** vs pan-cancer −0.088 (pooled 24 Ewing + 3 CIC-DUX4 — read as an Ewing / P1 statement; the
  register does not give the three CIC-DUX4 values separately). **That kills the *dependency* rationale only.**
  A de-repression rationale is a different question and is the one that survives (as a trade-off, Ewing-only).
  The predecessor's red-team note that PRC2 dependency might not hold in CIC-DUX4 is now measured on the pooled
  set and is consistent with it.

**Regulatory and trial status — re-read live 2026-12-26** (full table in "Perishable status" below).
- **Tazemetostat (Tazverik):** **FDA accelerated approval 2020-01-23, epithelioid sarcoma** (and, separately,
  follicular lymphoma); **never approved for any round-cell sarcoma**, so every round-cell rationale is
  **extrapolated**. **Not a live option anywhere**: Ipsen announced the voluntary withdrawal **in all
  indications from all Ipsen markets on 09 March 2026** (Ipsen press release, read 2026-12-26); the FDA alert
  page reads it as a risk–benefit determination after SYMPHONY-1 (**NCT04224493**; 18/318 = 5.7% hematologic
  SPMs as of 2026-03-06 vs none in controls; 3 deaths in the 18). EMA: **no EPAR at the tazemetostat URL I
  tried (404; a guessed slug — inconclusive on its own)**; the 2026-12-18 refresh records the EU orphan
  designation removed April 2026 and no EU marketing authorisation, **carried, not re-verified** (the EMA
  search pages are robots-blocked to my client). **The openFDA record does not corroborate a US regulatory
  withdrawal — see the discrepancy box below.**
- **Valemetostat (EZH1/2):** not FDA-approved for any indication (FDA orphan designation for PTCL only, per the
  2026-12-18 refresh — **carried, `[VERIFY]` not re-queried today**); Japan approval as Ezharmia (2022 ATL,
  2024 PTCL) **carried from 2026-12-18, PMDA not queried today, `[VERIFY]`**; **no EPAR found at guessed EMA
  URLs `valemetostat` / `ezharmia` (404; inconclusive)**. Live CT.gov: **16 valemetostat studies, none in
  sarcoma**; solid-tumour studies include `NCT07303387` (selected solid tumours, clear-cell endometrial/ovarian;
  RECRUITING, updated 2026-04-16), `NCT06244485` (+ DXd ADCs, advanced solid tumours, ACTIVE_NOT_RECRUITING,
  2026-09-11), `NCT06644768` (1L NSCLC, ACTIVE_NOT_RECRUITING, 2026-12-15); pivotal `NCT04703192` ACTIVE_NOT_RECRUITING
  (2026-10-23); a US medical-access programme `NCT07862465` **AVAILABLE** (PTCL/ATLL; 2026-12-01).
- **Other EZH2-class agents (live CT.gov 2026-12-26):** tulmimetostat (`NCT04104776` advanced solid tumours,
  RECRUITING, 2026-12-04; `NCT05467748` + PD-1 NSCLC, RECRUITING), mevrometostat (prostate phase 3s,
  `NCT06629779`/`NCT06551324` ACTIVE_NOT_RECRUITING, `NCT07028853` RECRUITING), SHR2554 (China; lymphoma/solid),
  CPI-0209 = tulmimetostat. **None has a sarcoma-registered arm.** The class-level SPM argument (PMID 42599162)
  is directed at precisely these programmes; **whether it is borne out is unknown.**
- **Registry discrepancy worth flagging (not resolved):** `NCT05023655`'s own `whyStopped` text says Ipsen
  discontinued **all active tazemetostat trials**, yet the same CT.gov query still lists tazemetostat studies
  `NCT04812366` (prostate, RECRUITING, last submit 2026-08-12), `NCT05890352` (large B-cell lymphoma, RECRUITING,
  2026-11-16) and `NCT05627232` (AML, RECRUITING, 2026-03-10). Most are third-party/NCI-sponsored; I did not
  open them. **Registry status ≠ actual dosing; `[VERIFY]`.**
- **Why the programme closed (ADR-0013 attribution):** the epithelioid-sarcoma+doxorubicin trial
  `NCT04204941` was **TERMINATED 2026-01-05 (post 2026-01-07) — before the March action — for "unfeasibility /
  inability to meet enrolment targets. No safety concerns"** (R-code: feasibility, **not** biology). The
  March withdrawal is a **class-safety** finding (R2 + R4), not target invalidation (not R1). EZH2i-as-MHC-I-primer
  therefore loses its **vehicle**, not its mechanistic rationale — but PMID 42599162 argues the safety signal is
  target-linked, which would extend the vehicle problem to the class.

**Tier / rung / evidence in this tumour.** MHC-I de-repression: `Preclinical-Cell`; **Ewing P1 (two lines, one
night); D1 none**. Epithelioid-sarcoma approval: `Established` (P2, different lineage), **now withdrawn**.
Sarcoma clinical benefit of EZH2i outside epithelioid sarcoma: negative where measured — MPNST `NCT04917042`
(ORR 0%, PFS 1.9 months per the 2026-12 refresh; **P2, not round-cell**). **Feasibility: F5-global (tazemetostat);
F3 for successors with no sarcoma arm.**

**Cell-therapy interaction caution (literature, not advice).** Two Ewing GD2 studies disagree on whether
tazemetostat helps or hinders a cellular-therapy partner (T-cell proliferation impaired in vitro, PMID 42539056;
combination control achieved only with **entinostat** added, PMID 42962070). **Both are mouse/in-vitro; one is a
preprint.**

### 2. HDAC inhibitors

**Mechanism.** See ranked list. Sarcoma-lineage mechanistic anchor: the **HDAC3 corepressor arm** — RUNX2 forms a
repressor complex with NCOR1 and HDAC3, reducing H3K9ac at type-I IFN enhancers; HDAC3 inhibition derepresses
IFN-I via cGAS–STING–IFNB1 and also **raises PD-L1/PD-L2** (PMID 42678247, osteosarcoma, `Preclinical-Animal`, P2).
**Clinical agents and status (openFDA, 2026-12-26):** vorinostat (Zolinza, NDA021991, label eff. 2024-11-12) —
CTCL; romidepsin (Istodax, NDA022393, label eff. 2023-01-31) — CTCL; belinostat (Beleodaq, NDA206256, label eff.
2025-04-07) — relapsed/refractory PTCL (accelerated approval); panobinostat (Farydak, NDA205353, SECURA) —
**marketing status "Discontinued"** in openFDA. **EMA (direct EPAR pages, 2026-12-26):** Farydak page reads
"authorised" (EPAR revision 14; orphan designation withdrawn from the register Sept 2025 at end of exclusivity);
**Istodax: "Refusal of marketing authorisation" 12/02/2013**; Zolinza and Beleodaq: no page at the guessed slug
(404, inconclusive) — **EU status for vorinostat and belinostat `[VERIFY]`.** None is approved for any sarcoma by
either authority.
**Sarcoma/Ewing evidence:** romidepsin + doxorubicin/etoposide synergy in Ewing lines and romidepsin + IE
reduces tumour volume vs IE alone in vivo (PMID 41463266, *Cancers* 2025, `Preclinical-Animal`, **Ewing / P1**;
chemosensitisation, not MHC-I). Registry: `NCT04308330` (vorinostat + vincristine/irinotecan/temozolomide;
conditions list Ewing sarcoma, rhabdomyosarcoma, Wilms, neuroblastoma, hepatoblastoma, germ cell tumour; phase 1;
RECRUITING, updated 2026-04-10) and `NCT07888114` (entinostat ± VAC/VTC, PAX-fusion paediatric STS; RECRUITING,
2026-10-15; per the 2026-12-18 refresh); `NCT03838042` INFORM2 (nivolumab + entinostat; ACTIVE_NOT_RECRUITING).
A review (PMID 41957177, 2026) reports LSD1/HDAC/EZH2 inhibitors **attenuate EWS-FLI1 programs and enhance
chemosensitivity** in Ewing sarcoma — review-tier, **not** an MHC-I statement.
**Evidence in CIC-DUX4 specifically:** none. **Atypical-case note:** host-chromatin mechanism; applicable in
principle to fusion-unconfirmed cases, **effect size on either branch unmeasured.** **Chemo-interaction note
(literature):** vorinostat/romidepsin are CYP3A4 substrates (clinician-managed; **not screened in depth here**);
overlapping myelosuppression with alkylators is a class concern — route to the treating team (`SCOPE.md`).

### 3. DNMT inhibitors

**Mechanism.** See ranked list. **Evidence:** the 2026-06 preprint PMID 42368028 (decitabine then entinostat, mouse
KP Sarc, Kras-driven; ↑ cancer-testis antigens and MHC I; irradiated treated-cell vaccine gave T-cell-dependent,
checkpoint-potentiated protection; **shared antigens across two murine sarcomas; human sarcoma lines up MHC I
and shared targets**) — **preprint, sarcoma lines unnamed in the abstract, `[VERIFY]` full text**, P2. MPNST
(PMID 42552623, *Genes Chromosomes Cancer* 2026): **PRC2 status does not change global methylation**, decitabine
and azacitidine upregulate **different** targets (decitabine: immune response, no direct killing; azacitidine:
RNA processing, direct cytotoxicity), hypomethylation alone is insufficient to kill — P2 sarcoma,
`Preclinical-Cell`. Breast: guadecitabine-induced class-I rise (PMID 29339738, *Nat Commun* 2018, P3).
**Status (openFDA 2026-12-26):** azacitidine — Vidaza (NDA050794), Onureg (NDA214120); decitabine — Dacogen
brand **Discontinued**, generics "Prescription", **Inqovi** (decitabine/cedazuridine, NDA212576, label eff.
2026-05-25) for MDS; **EMA EPAR pages: Vidaza, Dacogen, Onureg "authorised"** (direct pages, 2026-12-26). Neither
is approved for any sarcoma. **Evidence in CIC-DUX4:** none. **Atypical-case:** host-methylome mechanism.
**Chemo-interaction note:** shared myelosuppression with alkylators — class concern, route to the treating team.

### 4. BET inhibitors — MHC-I angle only

Mechanism, status and verdict as in the table: BD displacement from H3K27ac; **weakest** class for the V4 bridge
with an inconsistent direction. `NCT02419417` (BMS-986158, phase 1/2a advanced cancers) **COMPLETED** (2022-05-23);
`NCT03936465` (BMS-986158 and BMS-986378, paediatric solid tumours incl. Ewing) **COMPLETED** (2024-10-01). No
round-cell or CIC-DUX4 MHC-I measurement. **Cross-reference only:** CIC-rearranged sarcoma is MYC-dependent and
CDK2-sensitive, with CDK2 + CDK9 synergy in new patient-derived CIC::DUX4 / CIC::NUTM1 models (PMID 42972022,
*Commun Med* 2026, `Preclinical-Animal`, **CIC-DUX4-direct, discounted**) — a V1/synthetic-lethality item, noted
because it is the nearest relative of BET-axis throttling in this branch.

### 5. p300/CBP — status only (the bridge node; detail belongs to other specialists)

`NCT04068597` inobrodib, haematological, **RECRUITING** (updated 2026-06-19); `NCT07772024` inobrodib +
pomalidomide + dexamethasone, **phase 3**, myeloma, **RECRUITING** (2026-11-19); `NCT03568656` CCS1477 advanced
solid tumours **COMPLETED** (2026-09-01); `NCT06403436` TT125-802 **COMPLETED** (2026-07-06). **No p300/CBP trial
has a sarcoma arm.** F3. CIC-DUX4 transactivation is p300-dependent (PMID 38275898, *Cancers* 2024, GSE248040).
The two post-v5 corrections above govern how much MHC-I weight this node carries.

### 6. Dietary modulators — mechanism, concentration mismatch, interaction screen

*Every entry is a literature statement about a compound class, not about anyone's intake.*

**Sulforaphane (glucoraphanin → sulforaphane).** Mechanism: HDAC3 (and other class-I/II HDAC) protein depletion
via 14-3-3/Pin1-mediated corepressor-complex dissociation in colon cancer cells (PMID 21624135), and HDAC
inhibition in prostate and colon lines (PMID 15313918; 16280330). `Preclinical-Cell`. **Human pharmacodynamics
exist but stop at blood:** a single sprout serving inhibited HDAC activity in **peripheral blood mononuclear
cells** at 3 and 6 h (PMID 17259330; the same paper reports xenograft HDAC inhibition in mice) — **no tumour
tissue, no MHC-I readout.** Chemistry note: sulforaphane does not pre-exist in the plant; it is formed from
glucoraphanin by myrosinase, which heat inactivates, so formation depends on the plant matrix and gut
microbiota; an RCT shows exogenous myrosinase raises sulforaphane bioavailability from a glucoraphanin-rich
extract (PMID 41692762). **Concentration mismatch:** the cell-line HDAC effects used low-to-mid µM concentrations
sustained over days; food exposure is transient. **Evidence in this tumour: none (P4). MHC-I after dietary exposure:
not measured in any tumour type located.**
`sarcoma-chemo-interactions` line: **Sulforaphane — chemo screening:** CYP3A4: *no strong documented
dietary-level modulator found in the sources checked (PubMed query 'sulforaphane AND (CYP3A4 OR P-glycoprotein OR
drug interaction OR pharmacokinetics) AND (human OR clinical)', 8 records, all reviews/nanocarrier papers — none
read as primary interaction data)* | P-gp: not established | ROS-axis: Nrf2-activating rather than a direct
scavenger; **no primary source read here** | Other: none found | Citation: none located — **`[VERIFY]`; not a
pharmacist-level review.**

**Butyrate.** HDAC inhibition at **colonic-luminal (low mM)** concentrations; systemic/portal levels after
absorption and hepatic first pass are far lower. **My PubMed query for a primary portal/systemic-concentration
paper returned only reviews and one animal/neuro study — no primary source located; the "2–3 orders of
magnitude" figure in the predecessor remains `[no direct citation; mechanism inferred from SCFA absorption
physiology]`.** `Mechanistic`, P4. Chemo screening: not screened — out of scope for this output.

**EGCG.** Competitive DNMT inhibition with **Ki 6.89 µM in a cell-free assay**, and reactivation of silenced
genes at roughly 5–50 µM over days in cell lines (PMID 14633667, *Cancer Res* 2003). **Concentration mismatch,
quantified:** after a single oral green-tea dose in eight volunteers the peak plasma EGCG was **77.9 ± 22.2 ng/mL**
(PMID 12376503) — **≈ 0.17 µM** (77.9 ng/mL ÷ 458.4 g/mol; my unit conversion, declared), i.e. roughly **40-fold
below the Ki** and 30–300-fold below the cell-line working range, with wide inter- and intra-individual
variation. `Preclinical-Cell`, P4. **Chemo screening:** CYP3A4: a 4-week, supplement-level green-tea-catechin
intervention in 42 healthy volunteers **did not alter CYP1A2/2D6/2C9 phenotype indices and raised buspirone AUC
~20% (p = 0.01), read by the authors as a small reduction in CYP3A4 activity and "not likely" to be clinically
significant** (PMID 17164372); an RCT of green-tea capsules found **no change in tamoxifen metabolite (endoxifen)
exposure** (PMID 32803636) | P-gp: documented in preclinical/animal work in the literature; **not resolved to a
primary source here** | ROS-axis: not assessed | Topo II: cell-free poison activity at high concentration is
reported for polyphenols in general — **flag and stop** | Citation: PMIDs above. **Documented-harm note: "natural"
is not "safe"; high-dose green-tea extracts carry a hepatotoxicity signal in the clinical literature — not
re-searched this session, `[VERIFY]`.**

**Curcumin (± piperine).** Broad polypharmacology; the BRD4/H3K27ac claim **still has no located primary source**
(the 2026-06-14 note stands; my 2026 curcumin–interaction query returned reviews and nanocarrier papers only).
`Preclinical-Cell`, P4; bioavailability-limited (Shoba 1998 caveat lives in V1). **Chemo screening:** CYP3A4 /
P-gp modulation reported broadly for curcumin and piperine; anti-platelet activity relevant around surgery |
Citation: none read this session — **`[VERIFY]`; the V1 files are the home for the full screen.**

**Net:** the dietary chain (weak HDACi/DNMTi → acetylation/methylation → MHC-I) has **no human tumour readout
at any exposure.** Nothing in this subsection is a dietary recommendation.

---

## Perishable status — re-verified LIVE and date-stamped 2026-12-26

Perishable from 2026-12-27. `protocol-v5.md` §7's 2026-12-25 reads are **not** quoted as fresh; the
overlapping rows below were re-queried.

### Tazemetostat — exactly what each endpoint returned today

| Source / endpoint (queried 2026-12-26) | Returned |
|---|---|
| openFDA `drug/drugsfda.json` `openfda.brand_name:"TAZVERIK"` (meta last_updated **2026-12-22**) | **NDA211723, EPIZYME INC, TAZVERIK, marketing_status "Discontinued"**; submissions ORIG 2020-01-23 (AP, Type 1 NME), SUPPL 4 2023-11-16, SUPPL 5 2024-08-13 (Labeling). **No 2026 submission.** |
| openFDA `drug/drugsfda.json` `application_number:"NDA213400"` (**a second record not noted in the night-14 entry**) | **NDA213400, EPIZYME INC, TAZVERIK 200 mg, marketing_status "Prescription"**; single submission ORIG 2020-06-18, "Type 9 — New Indication Submitted as Distinct NDA, Consolidated with Original NDA after Approval". **No 2026 submission.** (Most likely a record-keeping artefact of the consolidation; I could not establish that. `[VERIFY]`) |
| openFDA `drug/label.json` `brand_name:"TAZVERIK"` | Label **version 9, effective_time 20260429**; **Indications still list epithelioid sarcoma and both follicular-lymphoma indications**; W&P 5.1 Secondary Malignancies ("risk … increased", trial pool of 758 adults); no `boxed_warning` field present. |
| openFDA `drug/ndc.json` `brand_name:"TAZVERIK"` | NDC 72607-100: marketing_start 20200123, **marketing_end_date 20290430**, category NDA — a forward-dated listing expiry, **not** a withdrawal. |
| FDA drug-alert page (fda.gov, "Content current as of: 05/11/2026") | Alert on "the voluntary withdrawal of Tazverik tablets from the market due to an increased rate of hematologic SPMs … the risks of treatment with Tazverik outweigh its benefits"; SYMPHONY-1 (NCT04224493), **18/318 (5.7%) as of 2026-03-06 vs none in controls**, 3 deaths; Ipsen "notified FDA of their **plans** to discontinue … and withdraw Tazverik from the U.S. market"; all expanded-access programmes discontinued. |
| Ipsen press release "09 March 2026" | "voluntarily withdrawing Tazverik in all indications from **all Ipsen markets**". |
| ClinicalTrials.gov API v2 (`lastUpdateSubmitDate` / `lastUpdatePostDate`) | `NCT04224493` ACTIVE_NOT_RECRUITING (2026-09-30 / 2026-10-05); EAPs `NCT04225429`, `NCT03874455` **NO_LONGER_AVAILABLE** (2026-07-01 / 2026-07-02); `NCT05023655` **TERMINATED** (2026-11-17 / **2026-12-10**; whyStopped quoted above); `NCT02875548` TERMINATED (2026-10-05 / 2026-10-28; "Sponsor decision"); `NCT04204941` TERMINATED (2026-01-05 / 2026-01-07; "unfeasibility … No safety concerns"). |
| Primary literature | PMID 42599162 (*Clin Cancer Res* 2026) states the withdrawal "from all markets and indications" in March 2026. |

**Reconciliation, stated as a claim about the evidence:** (1) **Substance supported** — tazemetostat is not a live
option: Ipsen's own release, the FDA alert, the discontinued EAPs and a peer-reviewed article all agree, and
the openFDA application record reads "Discontinued". (2) **The date "2026-03-09" is corroborated as the
*announcement* date of the voluntary withdrawal** by the Ipsen press release (primary source). What **no
openFDA endpoint corroborates** is a *regulatory withdrawal event*: no 2026 NDA submission exists in either
application record, the label still serves both indications (eff. 2026-04-29), the NDC listing runs to 2029,
and NDA213400 reads "Prescription". (3) **"Worldwide" is more than the primary source says** — Ipsen says "all
Ipsen markets"; whether non-Ipsen licensees' markets were also withdrawn is **not established** here.
(4) Dates in the night-14 register entry (2026-11-17 / 2026-12-10 for `NCT05023655`) reconcile as **submit vs
post dates** — no conflict. **I edited no file to "fix" the date** (per instruction); this is the record.

### Other agents and registrations

| Item | Live 2026-12-26 result | Band |
|---|---|---|
| Valemetostat | CT.gov: 16 studies, none sarcoma; `NCT04703192` ACTIVE_NOT_RECRUITING (2026-10-23); `NCT07862465` AVAILABLE (2026-12-01); FDA/PMDA/EMA status **carried from 2026-12-18, not re-queried — `[VERIFY]`** | F3 (no sarcoma arm) |
| HDACi, DNMTi (FDA) | openFDA as tabulated above; panobinostat and Dacogen-brand **Discontinued** | F4 for sarcoma use |
| HDACi, DNMTi (EMA) | Direct EPAR pages: Vidaza, Dacogen, Onureg, Farydak **authorised**; Istodax **refused (2013)**; Zolinza, Beleodaq, valemetostat/Ezharmia, tazemetostat: **no page at guessed slugs (404) — inconclusive, `[VERIFY]`** | — |
| `NCT04308330` vorinostat + chemo (Ewing et al.) | RECRUITING, updated 2026-04-10 | F3 |
| `NCT07888114` entinostat (PAX-fusion paed STS) | RECRUITING, 2026-10-15 | F3 |
| `NCT03838042` INFORM2 | ACTIVE_NOT_RECRUITING, 2026-12-01 | F3 |
| BETi `NCT02419417` / `NCT03936465` | COMPLETED (2022-05-23 / 2024-10-01) | F3 |
| p300/CBP `NCT04068597`, `NCT07772024`, `NCT03568656`, `NCT06403436` | RECRUITING / RECRUITING (phase 3 MM) / COMPLETED / COMPLETED | F3, no sarcoma arm |
| CIC-specific trials `NCT06414434` (BTX-A51, liposarcoma or CIC-rearranged; ACTIVE_NOT_RECRUITING, 2026-06-29), `NCT07089992` (pembrolizumab ultra-rare sarcoma basket; RECRUITING, 2026-07-27) | read live; **not epigenetic MHC-I agents** — listed because they are the only CIC-listing trials surfaced | — |
| `NCT07854639` zeprumetostat, CTCL | NOT_YET_RECRUITING (2026-09-27); not a sarcoma study; mechanism not independently verified here | — |

**Not re-verified today and carried with its date:** EU orphan-designation removal for tazemetostat (April 2026),
Japan valemetostat approvals, FDA orphan record for valemetostat, zeprumetostat's Chinese conditional approval
(PMID 41410728, from 2026-12-18). EU CTIS and WHO ICTRP were not queried (blocked in the 2026-12-18 refresh;
not retried).

---

## Superseded and corrected in earlier work (recorded, not quietly fixed — ADR-0025 §1)

The 2026-06-14 predecessor (`v3/epigenetic-reprogramming.md`) is **preserved and not edited**. What it gets
wrong or no longer supports:

1. **"Raise MHC-I = restore visibility"** is superseded by the trade-off wording above.
2. **Patient-specific constructions.** The predecessor contains sentences that apply compounds and preparations
   to "the patient" (in its sulforaphane, curcumin and atypical-case sections, and in its tazemetostat
   "practical consequence" paragraph). **That construction is out of scope (`SCOPE.md` boundary 1, ADR-0028)
   and is not reproduced here in any form.** What stands from those passages is the general food-chemistry
   (myrosinase is required to form sulforaphane) — stated above without any preparation advice.
3. **EZH2i "cleanest example," premised on PRC2 dependency.** The dependency premise is now measured on the pooled
   set (0/27) and the de-repression rationale is a Ewing-only trade-off with a D1-branch contradiction.
4. **"Fusion-agnostic."** The predecessor applied it to every entry by mechanism class. Under ADR-0029 it is
   **checked, not assumed**; for the EZH2i class-I effect it has been checked on one branch only.
5. **Un-numbered citations resolved against NCBI today:** "PMC12730613" = **PMID 41463266**; "Wang et al. 2019,
   PMC6843866" = **PMID 31737100**; "Luo et al. 2018" = **PMID 29339738**; "PMC10814785" = **PMID 38275898**;
   Rajendran 2011 = **PMID 21624135**; Myzak & Dashwood 2004 = **PMID 15313918**; Fang 2003 = **PMID 14633667**
   (Ki 6.89 µM confirmed in its abstract).
6. **Still unresolved from the predecessor:** the "5-azacitidine + entinostat, MHC-I up in five patients with
   matched biopsies" breast-cancer citation. **Searched: one PubMed query ('azacitidine entinostat breast cancer
   MHC class I upregulation biopsies') — 0 hits. Not searched: Europe PMC, conference abstracts, ClinicalTrials.gov
   results sections.** It stays `[no direct citation]`; do not cite it. The predecessor's `NCT00701298`
   decitabine+IFN caution is **dropped** (not re-examined; it was never direct MHC-I evidence).
7. **"Worldwide" withdrawal** (predecessor and `CLAUDE.md` wording): the primary source says "all Ipsen
   markets" (see reconciliation).
8. **The predecessor's open question 5** (does p300 inhibition help or hurt MHC-I in CIC-DUX4?) is **partly
   answered at abstract level** by PMID 41299516 (mouse; restores MHCI) — and **the repository's own in-silico
   answer was then removed** (`L-D1-CAUSAL`, night 13). Both facts stand.

---

## Method declaration (ADR-0030)

**No new statistical computation was run for this file.** Every number above is quoted from a cited source, a
register row, or a live API, with the estimator carried **as that source recorded it** (e.g. `K-37-B1`'s
percentile-rank statistic; two-sided Mann–Whitney 3v3; "module median" for the class-I module). The only
arithmetic I performed is **one unit conversion** — 77.9 ng/mL EGCG ÷ 458.4 g/mol ≈ 0.17 µM — and a
ratio against the cited Ki. Registry dates are declared by field (`lastUpdateSubmitDate` vs
`lastUpdatePostDate`). The research-assist scores (below) are **reading order only**. No pseudocount appears
in any contrast I computed (none was computed); the log₂ figures quoted are the register's own.

---

## Forward Hypotheses

**[Forward Hypothesis 1] — a branch-resolved EZH2i × NLRC5/NKG2D read-out would turn the trade-off from "direction real"
into a measured net.**
*Statement:* In an Ewing line where tazemetostat raises *HLA-B*, the **net NK/CD8 killing** under EZH2 inhibition is
decided by which arm is available — and in a co-culture with HLA-matched CD8⁺ T cells **and** NK cells, **T-cell
killing will increase while NK killing of the same targets falls or is unchanged** (missing-self lost; *HLA-E*/NKG2A
brake gained), with the net sign depending on the effector ratio. *Mechanistic basis:* the PRC2-marked set includes
*ULBP1–3* and *HLA-E* alongside the class-I set (Sim 17 §4f); NKG2A–HLA-E is an inhibitory axis, NKG2D–ULBP an
activating one. *Test:* matched RDES/SKES1-type lines ± an EZH2 inhibitor (any available tool compound, since
tazemetostat is withdrawn), then **separate** T-cell and NK co-cultures with NKG2A-blocking and NKG2D-blocking
arms; read surface pMHC/ULBP/HLA-E by flow, not transcript. *Falsifier:* NK killing **rises** with EZH2i in both
lines, or T-cell killing does not rise despite surface class-I rising — either breaks the re-routing model.
*Why untested:* every MHC-I claim in this repository is transcript or chromatin (v5 §9 item 5) and the only
EZH2i perturbation series are two lines on one night. `Theoretical`/`Mechanistic`, Ewing-only.

**[Forward Hypothesis 2] — on the D1 branch the class-I deficit is NLRC5-transactivator-limited, so *NLRC5* re-expression, not an
epigenetic drug, is the discriminating perturbation.**
*Statement:* In a CIC::DUX4 model, **restoring *NLRC5* (or CIITA-like transactivator function) raises the class-I
module even with CIC::DUX4 still expressed**, whereas **EZH2 or HDAC inhibition alone raises it little or not at
all.* *Mechanistic basis:* promoters competent (*NLRC5* open 7/7; *HLA-B* H3K4me3 0/3, 0/4 in the least-active
gene), module low (`L-D1-MHCI`); *NLRC5* dependence of the class-I module is **functionally demonstrated off-lineage**
(EndoC-βH1 knockdown, B16F10 activation; `L-V34-NLRC5-FUNC`) and in a sarcoma-lineage mouse (PMID 40820374). *Test:*
the imChCDS model (PMID 41299516) or a human CIC::DUX4 line, with *NLRC5* overexpression vs EZH2i vs HDACi vs
p300/CBPi, scored by **within-sample percentile-rank** *and* an absolute spike-in or cell-count-normalised
readout (the night 13 compositional lesson) plus surface class-I by flow. *Falsifier:* *NLRC5* re-expression
fails to raise class-I in a CIC::DUX4 model, **or** an EZH2/HDAC inhibitor raises it as much — either removes the
"transactivator, not chromatin" reading. *Why untested:* ten-plus nights have found **no *NLRC5* perturbation in any
sarcoma model** (`L-V34-NLRC5-SARCOMA-GAP`; searched ENCODE, LINCS, GEO by name; not searched: unpublished
laboratory data). `Mechanistic`, **D1-branch-contingent.**

**[Forward Hypothesis 3] — sequential decitabine → HDACi priming would raise class-I *and* PD-L1/NKG2D-ligand/*HLA-E* together,
so its net immune effect in a Ewing model is bracketed by the EZH2i trade-off, not by "more MHC-I".**
*Statement:* In Ewing lines, the sequence reported in PMID 42368028 (decitabine then entinostat) will raise *HLA-B*
**and** at least one of {*HLA-E*, *CD274*, *ULBP1–3*}, because the interferon/viral-mimicry route is not
selective for class-I. *Basis:* HDAC3 inhibition raises PD-L1/PD-L2 alongside IFN-I (PMID 42678247); the
EZH2i result shows co-movement of activating and inhibitory ligands. *Test:* the same RNA + flow panel as
Hypothesis 1 on a DNMTi → HDACi sequence in two Ewing lines. *Falsifier:* class-I rises with **no** rise in any
inhibitory/checkpoint ligand — which would make the DNMTi/HDACi route *more favourable* than EZH2i and would
be worth knowing. *Why untested:* the only sarcoma DNMTi → HDACi data are a mouse Kras sarcoma and unnamed human
lines in a preprint. `Theoretical`, P2→P1 transfer.

---

## Atypical-case notes

- **Fusion-agnostic in mechanism class, branch-contingent in effect.** HDACi, DNMTi, BETi and EZH2i act on host
  chromatin and would in principle apply to a fusion-unconfirmed tumour; **for the leading driver hypotheses the
  documented effects are on the Ewing side only, and the one D1-branch chromatin observation argues EZH2i may
  not engage.**
- **Fusion-dependent (flag):** nothing in this file requires a junction. The p300/CBP route is **CIC-DUX4-fusion-
  contingent** (the p300 dependency is the fusion's); if the driver is D4/D5 it does not apply.
- Junction-specific ASOs / vaccines / CAR-T are not in this file's scope (held; `CASE-BASELINE.md` §5b).

---

## What I Could Not Establish

1. **Whether EZH2 inhibition has any effect on class-I on the CIC-DUX4 branch.** No CIC-DUX4 EZH2i series; no
   CIC-DUX4 repressive-mark chromatin outside GSE248040/GSE248117 (night 8: verified not to exist; GSE248040 has no
   H3K27me3 track). A third-night promotion of `L-D1-MHCI-chromatin` may be impossible on current public data.
2. **Which arm of the V3→V4 trade-off dominates** (NK missing-self lost vs CD8/NKG2D gained vs NKG2A brake) — **no
   confidence offered on the net**; direction of the trade-off 0.70.
3. **Anything about surface peptide–MHC.** Every MHC-I statement here is transcript or chromatin; the
   preprint and the mouse papers' "MHC I expression" readouts were read at abstract level only.
4. **Whether PMID 42368028's human sarcoma lines include any Ewing or round-cell line** (preprint abstract does
   not name them) — `[VERIFY]` full text; it is **not peer-reviewed.**
5. **Whether PMID 41299516's MHCI restoration is protein- or transcript-level**, and how it relates to the
   removed in-silico module rise — abstract level only, `[VERIFY]`.
6. **Whether a US regulatory withdrawal of tazemetostat has been *executed*** — openFDA shows "Discontinued" on one
   record, "Prescription" on another, a live label and no 2026 submission; Ipsen's release and the FDA alert
   support a *voluntary withdrawal announced 2026-03-09*. **Searched:** openFDA drugsfda/label/ndc, fda.gov alert,
   Ipsen release, CT.gov v2, PubMed. **Not searched:** the Drugs@FDA web application (not the API), the FDA
   Federal Register notices, Ipsen/EMA pharmacovigilance communications, non-Ipsen licensees' markets.
7. **EMA status for vorinostat, belinostat, valemetostat, tazemetostat.** **Searched:** direct EPAR URLs (some
   resolved; Zolinza, Beleodaq, Ezharmia, valemetostat, tazemetostat returned 404 on guessed slugs); the EMA search
   endpoint is robots-blocked (403) to my client and the medicines JSON report returned 404/429. **Not searched:**
   EMA public-facing medicines tables by another route, EU CTIS (blocked 2026-12-18; not retried), WHO ICTRP.
   Reported as **blocks, not as zeros.**
8. **PMDA (Japan) status for valemetostat** — not queried today; carried.
9. **The sources for the predecessor's azacitidine + entinostat breast-cancer MHC-I claim** (above) — still unlocated.
10. **Whether the class-level EZH2i myeloid-risk argument (PMID 42599162) is correct** — it is a perspective article;
    PMID 42932438 (biallelic *EZH2* inactivation in a therapy-related AML, n = 1, no EZH2i exposure stated) is
    consistent with, not evidence for, it.
11. **Any human tumour measurement after dietary HDAC/DNMT modulators** — none located (0-record PubMed query, named
    above). **Primary source for butyrate systemic concentration and for curcumin → BRD4/H3K27ac** — none located.
12. **Whether the registry-listed tazemetostat studies still RECRUITING (`NCT04812366`, `NCT05890352`,
    `NCT05627232`) are actually dosing** — not opened.

**Red-team pass (ADR-0017), one pass.** *(1) Load-bearing assumption:* that the *HLA-B* functional result in two
Ewing lines says something about a chemo-responsive, driver-unresolved tumour — if the driver is D1, the branch
evidence points the other way. *(2) Disconfirmation searched as hard as confirmation:* `L-D1-MHCI-chromatin`, the
SLFN11 kill, `L-V3-PRC2dep`, `L-D1-CAUSAL`'s fall, the GD2 reproducibility failure and the class-safety argument
were all pulled *against* the EZH2i entry; I found no published paper showing EZH2i raising class-I on a
CIC-DUX4 model. *(3) Alternative outside the lane:* NLRC5-level transactivation and p300/CBP (both flagged for
the synthetic-lethality/PROTAC specialists and V4); MYC-axis transcription (CDK2/CDK9, Minnelide) is a CIC-DUX4
vulnerability not covered by V1–V4 chromatin framing — **flag for the v3-lead as a possible supplementary
item, not a fifth vector.** *(4) Flip test:* if the driver is D4 (Ewing-like), the EZH2i entry survives only as a
trade-off with no access route; if D1, it is demoted; **the entry is tagged driver-contingent.** *(5) Steer
audit:* the brief supplied the four corrections; I tested each against its source row rather than adopting
wording, and where live evidence differed from the brief (tazemetostat date corroborated by a primary source;
a second openFDA record reading "Prescription") I reported the difference.

---

## Research-assist and grounding run record

- **`scripts/pubmed_fetch.py`** — RAN (exit 0) for ten wide queries over 2026/06/01–2026/12/31, `--retmax 500
  --require-abstract` (pool sizes 3–51), plus targeted PMID/title lookups; every PMID cited above is a record NCBI
  returned in this run. One query returned no hits and wrote nothing, as designed (dietary; and the
  azacitidine + entinostat lookup).
- **`scripts/research_models.py rank --rerank`** — RAN (exit 0) on nine pools (EZH2, HDAC, DNMT, BET, CIC, p300,
  NLRC5, tazemetostat-safety, epigenetic-immune). **Reading order only.**
- **`scripts/research_models.py entail`** — RAN (exit 0) on 15 load-bearing claim/abstract pairs: **14 returned
  `entailment`; the one deliberately false control claim ("tazemetostat reliably upregulates GD2 in every Ewing
  xenograft") returned `contradiction`**; no `neutral` outcome to re-read. I also read every cited abstract myself.
  **No score clears a `[VERIFY]` tag.**
- **`scripts/research_models.py check --team v3-lead`** and **`scripts/openmed_ner.py --check`** — both exit 0 (all
  weights cached).
- **OpenMed NER grounding** (`--team v3-epigenetic`) — RAN (exit 0) on 49 entity strings. The CLI merged
  newline-separated names into multi-entity spans, so per-entity confidences are span-level: genes/proteins
  tagged `Gene_or_gene_product`/`protein` (0.88–0.94), drugs `CHEM`/`Simple_chemical` (0.82–0.86), cancers
  `Cancer` (0.67–0.74). **Not cleanly recognised:** *CIC-DUX4* and *ETV4* were labelled `Organism` (0.42 / 0.62 — a
  tagger artefact, not a recognition) and **"myelodysplastic syndrome" produced no span.** Grounding confirms
  names, not claims, and is not evidence tiering.

---

## Bibliography (every identifier fetched live from NCBI, ClinicalTrials.gov or the named page in this run)

**Verified PMIDs (each returned by NCBI this run; abstract read for all except 42229678, 41484205, 16280330 and 41410728, where only the record/title was seen or the item is carried):** 42599162 · 42962070 · 42539056 (preprint) · 42368028 (preprint)
· 42932438 · 42225614 · 41772962 · 42697881 · 42102810 · 42678247 · 42552623 · 43059843 (preprint) · 43052505 ·
42318649 · 42922742 (preprint) · 42972022 · 42302177 · 41299516 · 40128305 · 38275898 · 41463266 · 41957177 ·
40820374 · 42326466 · 42939702 · 42229678 · 31737100 · 29339738 · 14633667 · 21624135 · 15313918 · 16280330 ·
17259330 · 12376503 · 17164372 · 32803636 · 41692762 · 28196596 · 41484205 · 41410728 (carried, 2026-12-18).
**Registry (ClinicalTrials.gov API v2, 2026-12-26):** NCT04224493 · NCT05023655 · NCT02875548 · NCT04204941 ·
NCT04225429 · NCT03874455 · NCT04917042 · NCT04812366 · NCT05890352 · NCT05627232 · NCT04703192 · NCT07862465 ·
NCT07303387 · NCT06244485 · NCT06644768 · NCT04104776 · NCT05467748 · NCT06629779 · NCT06551324 · NCT07028853 ·
NCT04308330 · NCT07888114 · NCT03838042 · NCT02419417 · NCT03936465 · NCT04068597 · NCT07772024 · NCT03568656 ·
NCT06403436 · NCT06414434 · NCT07089992 · NCT07854639 · NCT01241162.
**Regulatory pages read:** openFDA (`drug/drugsfda.json`, `drug/label.json`, `drug/ndc.json`, 2026-12-26); fda.gov
Drug Alert on Tazverik ("content current as of 05/11/2026"); Ipsen press release dated 09 March 2026; EMA EPAR
pages for Vidaza, Dacogen, Onureg, Farydak, Istodax.
**Repository sources:** `SCOPE.md`; `CASE-BASELINE.md`; `protocol-v5.md` §§0, 1, 2, 5, 7; `findings-ranking.md`
(trade-off row; tazemetostat live-check row); `leads-register.md` (`L-V34-*`, `L-D1-*`, `L-V3-*`); Sim 17 §4f;
`evidence-refresh-2026-06.md`, `evidence-refresh-2026-12.md`; predecessor `v3/epigenetic-reprogramming.md`.

*Research simulation / hypothesis generation only. Not medical advice. Nothing here assesses any individual's
regimen or recommends starting, stopping, delaying, substituting or sequencing any therapy; questions of that
kind belong with the treating oncologist and hospital pharmacist, who hold the full medication list, organ
function, cycle timing and authority to act. Regulatory and trial status is perishable from 2026-12-27.*
