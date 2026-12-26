# Leads Register — per-night confidence history

> **Created 2026-12-19** under the owner's standing mandate (item 4). **Purpose: make repetition visible
> and auditable.** A lead is worth a real lab only when **the same simulation returns high confidence on
> several separate nights, independently** — not one run repeated. **Nothing in this register goes to the
> owner off a single night.**
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.**

---

## How to use this file

**One row per lead per night.** Never overwrite a previous night's confidence — append. The history *is*
the deliverable; a lead that was 0.8 on one night and 0.3 on the next is a more honest and more useful
record than either number alone, and silently replacing the first with the second destroys the signal this
register exists to capture.

### Independence — the rule that makes this register mean anything

Re-running the same script on the same data on a second night is **not** a second night of evidence; it is
the same result with a new date, and logging it as independent corroboration would be self-deception.
For a night to count as independent, **at least one of these must differ**:

| Axis | What a genuinely independent repeat changes |
|---|---|
| **Data** | a different cohort, dataset, accession or assay |
| **Method** | a different algorithm, model, statistic or tool |
| **Assumption** | a different parameterisation, prior or null model |
| **Direction** | an attempt to *falsify* rather than reproduce |

Record which axis differed in the `Independent of prior night?` column. If nothing differed, write
**`NO — same run`** and do not count it toward the multi-night threshold.

### Confidence

Calibrated, 0.0–1.0, with the basis named. Not a vibe: say what it is conditioned on. **Confidence is not
evidence tier** — a `Theoretical` lead can carry high confidence that the *computation* is right while the
*biology* remains unproven. Keep the two columns separate and never let a high confidence silently promote
a tier.

### Kill criterion

**Mandatory — a row without one is not a lead, it is a hope.** State the result that would end the lead
before running the simulation, not after. If a night's work cannot name what would kill the lead, that
itself is the finding to record.

### A quoted magnitude carries its estimator (ADR-0030, added 2026-12-25)

**A number in this file must be readable with the choice that produced it.** Where a row quotes a
magnitude a later night is expected to reproduce, name the **estimator** (which aggregation and which
contrast statistic, over what grouping), the **threshold's calibration anchor**, and the **assay detection
floor**. And — the half that cost this lane a night — **a failed reproduction gate is not by itself grounds
to retract the earlier figure.** Night 9's `K-28-A0` could not reproduce night 8's four selectivity
magnitudes and annotated them *"implementation-specific"*; night 10 enumerated the eight possible
estimators and found **`median`/`median` reproduces all four to within 0.008** while `mean`/`mean` matches
**0/4**. Both nights were right and they had computed **different quantities**. So before writing a figure
down as unreliable, check whether the two nights computed the same thing; where the free choices are
enumerable, enumerate them. A declared estimator is **provenance, not robustness** — where the choice moves
a rank, say so in the row (`K-30-C1`: this lane's selectivity top-3 is estimator-invariant, below rank
three it is not).

**Clarification added 2026-12-25 (night 11): a PSEUDOCOUNT is part of the contrast statistic and must be
declared with it.** ADR-0030 §1 already requires the contrast statistic to be named, and a pseudocount is
inside it — but this lane did not read it that way. Night 10's Sim 29 used **+1** and night 11's Sim 32
declared **+0.5**, and the same *ENPP3* comparison reads **−6.673 vs −7.419** (0.746 apart) while *ENPP1*
reads −5.004 vs −5.050 (0.046 apart). **The divergence is largest exactly where this lane makes its
branch-absence claims**, because it scales with how close the suppressed group sits to zero. So write
`log2((med_A + 0.5)/(med_B + 0.5))`, not "log₂ fold change". **Neither figure above is retracted; they are
correct computations of different quantities.**

### Stall provenance — mandatory on any `STALLED` row (ADR-0026, added 2026-12-21)

`STALLED` is the one status that asserts an **absence**, and an absence claim is only as good as the
search behind it. A row stalled on data or tool availability **must name**:

- **which sources were searched**, by name — e.g. *"cBioPortal and DepMap; **GEO, SRA and ArrayExpress not
  searched**"* — and
- **what the next unsearched source would be**, or **which missing tool** is the block.

**Phrase it as a claim about the search, not about the world.** Write *"not found in X or Y; Z not
searched"*, never *"no public dataset contains it"*. **A stall whose search is unrecorded is treated by the
next night as unverified, not as settled.** This rule exists because night 4 logged `L-FH-BCOR2` as stalled
on the grounds that no public matrix carried a *BCOR::CCNB3* fusion — it had searched genotype matrices and
not GEO, where **GSE34800 had been public since 2012**, and night 5 lifted the stall and killed the node.

### What an `OWNER-READY` row must carry (ADR-0026)

Promotion makes a row **eligible** to reach the owner; it is **never by itself a clinical recommendation**,
and the golden rules are unaffected by it. Before any row goes, the register must carry adjacent to it:

1. **What kind of claim it is** — actionable finding, or **negative result / design constraint**. If it is
   not actionable, say so in the **first sentence**.
2. **Any unresolved criterion gating the frame** the finding sits in, with the consequence if it resolves
   adversely.
3. **Any residual source correlation** across the qualifying nights that the independence table structurally
   cannot catch (shared provider, shared laboratory, shared comparator disease).

### Pre-registered cross-night predictions (ADR-0026)

Where one night's entry states what a **later** night's result should be and the later night tests it,
**call out both the prediction and its outcome**. A prediction registered in advance and then borne out is
stronger than the same result found post hoc, and the register should make that visible rather than leave
it to be reconstructed.

### Promotion status

| Status | Meaning |
|---|---|
| `EXPLORING` | fewer than 2 independent nights |
| `CORROBORATED` | ≥2 independent nights, same direction, high confidence |
| `OWNER-READY` | ≥3 independent nights; the only status that may reach the owner |
| `KILLED` | the kill criterion fired — **keep the row**, it is the most valuable kind of entry |
| `STALLED` | cannot be advanced in silico; say what is blocking |

---

## Register

| Lead ID | Lead (one line) | Night | Confidence + basis | Evidence tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-W1-A** | **"Three strikes": a counter over repeated non-signalling encounters exists as natural NK biology** | **3** (2026-12-19) | **0.15** that it exists — i.e. **0.85 that it does not**. Basis: three independent adverse literature lines, each failing for a *different* reason — licensing is a developmental set-point against self-MHC (PMID 16079848); NK memory is of strong engagement, never of absence (15304389, 21825173, 19136945); sustained ligand *desensitizes* (16116470). | `Established` (the literature on each mechanism) | **n/a — first night of the lead** | K0(a): literature shows surveillance is memoryless w.r.t. non-signalling encounters | **KILLED** |
| **L-W1-A-eng** | The same counter as an **engineered** circuit in a cell product | **3** (2026-12-19) | **0.60** that the primitive is constructible. Basis: recombinase/CRISPRa counters are standard synthetic biology — **but no NK or CAR-NK implementation was located**, so this is confidence in the primitive, not in a demonstrated construct. | `Theoretical` | n/a — first night | K0(b): no substrate could hold the count in a deliverable product | `EXPLORING` |
| **L-W1-B** | **Dwell time**: an integrator over silence is the trigger instead of a count | **3** (2026-12-19) | **0.80** it exists at the **synapse** timescale (PMID 26320254, single-cell imaging of NK contact dynamics). **0.20** that anything integrates above it, over hours-to-days — no described mechanism. | `Preclinical-Cell` (synapse) / `Theoretical` (above it) | n/a — first night | K2: dwell sensing is strictly local and resets completely on disengagement | **`STALLED`** above the synapse timescale — Arm B-local is real and useless at the owner's timescale; Arm B-target is the only viable form and has **no known substrate** |
| **L-W1-B-vs-A** | Arm B-target **beats** Arm A under effector turnover | **3** (2026-12-19) | **0.75**. Basis: direct model result — at 5 encounters/day, Arm A falls **1.000 → 0.037** as effectors go 1 → 300, while Arm B-target is **unchanged at 1.000**. Robust across the grid; contact statistics are literature-*informed* ranges, not measurements. | `Theoretical` | n/a — first night | the two arms do not come apart on any physiologically plausible condition | `EXPLORING` — **direction only**, not a probability for this patient |
| **L-W1-K3** | **An AND-gate (missing-self AND stress ligand) is NECESSARY — silence alone is not safe** | **3** (2026-12-19) | **0.90**. Basis: **real GTEx v8 data**, 54 normal tissue sites — silence alone flags **14/54** normal tissues (CNS-dominated); the AND-gate reduces this to **1/54**. | `Mechanistic` (real expression data, normal tissue) | n/a — first night | no second signal separates a silent tumour cell from a silent normal cell | `EXPLORING` — the night's **positive** result |
| **L-W1-K3-suff** | The AND-gate is **SUFFICIENT** for safety | **3** (2026-12-19) | **0.25**. Basis: the GTEx test is **bulk tissue** and structurally cannot see an MHC-I-low sub-population inside an MHC-I-adequate tissue — i.e. it cannot see the stem-cell-niche worry at all. It can rule a problem **in**, not **out**. Residual false positive: **testis**, with **no HLA-E brake** (HLA-E rank 53/54). | `Mechanistic`, with a resolution limitation | n/a — first night | single-cell data show MHC-I-low / stress-high normal sub-populations | `EXPLORING` — **next night: re-run at single-cell resolution** |
| **L-W1-K3** | **An AND-gate (missing-self AND stress ligand) is NECESSARY — silence alone is not safe** | **4** (2026-12-20) | **0.92**, up from 0.90. Basis: reproduced on **independent data at higher resolution** — HPA single-cell consensus, 155 normal cell types: silence alone flags **39/155**, including **8 of 9** neural cell types. Two datasets, two resolutions, same direction. | `Mechanistic` (real human expression, normal cell types) | **YES — data** (HPA single-cell vs GTEx bulk: different source, assay and resolution) **and direction** (run as a falsification attempt) | no second signal separates a silent tumour cell from a silent normal cell | **`CORROBORATED`** — 2 independent nights, same direction, high confidence. **Still not `OWNER-READY`** (needs a 3rd) |
| **L-W1-K3-suff** | The AND-gate is **SUFFICIENT** for safety | **4** (2026-12-20) | **0.10**, down from 0.25. Basis: **K3-sc-B fired on both halves.** AND-gate false-positive share **1/54 = 1.9% (bulk) → 8/155 = 5.2% (single-cell) = 2.79×**, monotone across the whole stringency sweep; and **cardiomyocytes** (presentation 0.27× median, stress 1.42×, **HLA-E below median**) plus **esophageal basal cells** (a stem/progenitor compartment) sit in the attacked quadrant. Residual 0.10 is for protein-level or per-tissue data reversing the cardiomyocyte call. | `Mechanistic`, resolution limitation now **removed** rather than carried | **YES — data and direction** (as above) | single-cell data show MHC-I-low / stress-high normal sub-populations — **this is what fired** | **`KILLED`** — the stated kill criterion fired on the one move the register named. Keep the row. |
| **L-W1-K3-rescue** | The AND-gate **does** rescue the owner's three first-named worries | **4** (2026-12-20) | **0.80**. Basis: at the matched cut the gate spares **8/8** silence-flagged neural cell types, **1/1** flagged hepatocyte population and **6/6** memory-lymphocyte types. Direction agrees with Sim 12's CNS finding from different data. | `Mechanistic` | n/a — first night of this sub-claim | the gate fails to rescue neurons, hepatocytes or memory lymphocytes | `EXPLORING` — the **positive** half of a night that killed the headline |
| **L-V3-SLFN11** | **The EZH2/PRC2 → SLFN11 spine transfers from SCLC to the round-cell family** | **4** (2026-12-20) | **0.20** that it transfers as a *therapeutic lever* on the Ewing-like branch — i.e. **0.80 that it does not**. Basis: three agreeing readouts in Sim 14 — Ewing lines are SLFN11-**high** (median 6.51 log2 TPM+1, **97.7th** pan-cancer percentile, *above* SCLC's 65.7); A673's *SLFN11* carries H3K4me3 0.865 / H3K27ac 0.663 and **zero H3K27me3**; and *SLFN11* knockout gives round-cell lines a **fitness gain** (+0.170 vs −0.024, p = 6.8 × 10⁻¹⁰). There is nothing at this locus for an EZH2 inhibitor to de-repress. | `Preclinical-Cell` / `Mechanistic` (chromatin) | n/a — first night of the lead | SLFN11 absent, or no H3K27me3 gain over the locus in available sarcoma data (the register's own stated criterion) — **the second half fired, the first did not** | **`KILLED` on the Ewing-like branch**, open on the CIC-DUX4 branch |
| **L-V3-PRC2dep** | PRC2 is a **dependency** node in round-cell sarcoma | **4** (2026-12-20) | **0.10**. Basis: **0 / 27** round-cell lines are EZH2-dependent (mean gene effect **+0.010** vs pan-cancer −0.088); EED and EZH1 likewise; PRC2 dependency is unrelated to SLFN11 expression pan-cancer (Spearman ≤ +0.046, n = 1,103). | `Preclinical-Cell` (DepMap 24Q4 Chronos) | n/a — first night | PRC2 gene effect indistinguishable from pan-cancer **and** no SLFN11 relationship — **K-B fired** | **`KILLED`** as a *dependency* claim. Does **not** kill a de-repression rationale, which is a different question. |
| **L-V34-HLAB** | **H3K27me3 selectively marks *HLA-B* in a round-cell sarcoma line** — direct chromatin support for the V3 → V4 MHC-I-priming bridge | **4** (2026-12-20) | **0.60**. Basis: ENCODE A673 replicated peaks — HLA-B promoter H3K27me3 **0.588** / body 0.652 with **zero** H3K4me3 and **zero** H3K27ac, while HLA-A and HLA-C carry active marks and no H3K27me3; *TAP1* and *ULBP1* promoters are **bivalent**. Corroborated by HLA-B being that line's lowest class-I transcript (35.6th pct vs 66.2 / 58.9). **One line, one experiment** — that is what caps this at 0.60. | `Mechanistic` | n/a — first night, and **unanticipated** (the panel was carried as a control) | H3K27me3 absent from all class-I genes, or present on all three equally (which would make it a locus-level artefact, not allele-selective) | `EXPLORING` — **needs a second line with H3K27me3; A673 is the only round-cell line in ENCODE that has it** |
| **L-V4-FHV1** | **FH-V.1 — SLFN11 predicts sensitivity to ALKYLATORS**, the class that actually worked in this patient | **4** (2026-12-20) | **no confidence assignable — NOT TESTABLE in GDSC.** Basis: 97–100% of lines never reach IC50 for any of the three alkylators screened (median AUC ≥ 0.97), two of three are hepatic prodrugs, and **ifosfamide is absent**. The decisive control: **cyclophosphamide, which cannot act in a plate, still returns q = 1.7 × 10⁻⁴ — with an opposite-signed AUC correlation.** The positive control (TOP1 5/5, PARP 9/9) replicates, so this is a data limit, not a pipeline limit. | — (no tier: no claim made) | n/a | no alkylator association **while the assays have adequate dynamic range** — the adequacy condition failed, so the criterion could not be evaluated | **`STALLED`** on data access — blocked on **PRISM Repurposing** (melphalan / bendamustine / carmustine), which `depmap.org` serves only behind JS bot verification |
| **L-FH-BCOR2** | **BCOR loss-of-function → SHH activation → SMO inhibition (vismodegib)** | **4** (2026-12-20) | **no confidence assignable — the positive control failed in BOTH model systems**, so the comparison carries no information. Cell lines: GLI1 ≈ 0.7–1.0 log2(TPM+1) in **every** genotype group including PTCH1-altered; vismodegib IC50 above the top dose in **99–100%** of lines. Primary tumours (10,071 samples, 32 TCGA studies): PTCH1-mutant Δ **−0.066**, p = 0.88, Cliff's δ −0.046, no consistent per-study direction. | — (no tier: no biological claim made) | n/a — first night of the lead | BCOR-altered, PTCH1-wild-type samples show no SHH-target elevation **and** no SMO-inhibitor sensitivity — **could not be evaluated**: the control gate failed first | **`STALLED` — not advanceable in silico.** Stays at Low / `EXPLORING` in `findings-ranking.md`. **Correction to record: the separating falsifier is cheap but NOT "decisive in silico"** — deciding it needs a system where PTCH1 loss demonstrably raises GLI1, and no public dataset carrying BCOR status provides one. |

| **L-W1-K3** | **An AND-gate (missing-self AND stress ligand) is NECESSARY — silence alone is not safe** | **5** (2026-12-21) | **0.95**, up from 0.92. Basis: **protein level, and at cell-type-within-tissue resolution** — HPA immunohistochemistry, 50 (tissue, cell type) pairs with all four presentation markers annotated. Silence alone flags **17/50 = 34%**, *more* than either transcript night (26% bulk, 25% single-cell), and stays at **21–44% across all nine settings** of a min-markers × cut-percentile sweep. Flagged set is the owner's own list: neurons, glia, Purkinje cells, hepatocytes, cardiomyocytes, skeletal and smooth muscle, peripheral nerve. Method control passes (immune-rich 2.234 > all 1.483 > CNS 0.894). | `Mechanistic` (real human **protein** expression, normal tissue) | **YES — method** (protein IHC vs transcript, the axis the register named) **and assumption** (AND-gate + explicit NOT-gates as a different null model). Also removes night 4's cross-tissue pooling. **Residual correlation disclosed: nights 4 and 5 share HPA as provider** — independent on assay, correlated on source. | no second signal separates a silent tumour cell from a silent normal cell | **`OWNER-READY`** — 3 independent nights, same direction, rising confidence. **Read the two cautions in the night-5 section before it goes anywhere.** |
| **L-W1-K3-suff** | The AND-gate is **SUFFICIENT** for safety | **5** (2026-12-21) | **0.12**, up from 0.10 — and the *reason* for the kill changes. Re-opened because the register permitted exactly one trigger ("unless protein-level or per-tissue data appear") and protein data appeared. **The night-4 basis does not replicate:** cardiomyocytes are silent but stress-ligand-**negative** at protein level, and oesophageal squamous cells are **not silent** at the matched cut. **But a worse substitute appeared: neurons are in the attacked quadrant at every sweep setting where anything is attacked** (caudate at the tightest cut, hippocampal from the matched cut up). AND-gate share 1/50 = **2.00%**, between the bulk (1.9%) and single-cell (5.2%) comparators and cut-dependent across 0.00–6.56%. | `Mechanistic`, protein level | **YES — method and assumption** (as above), **and direction**: run as an attempt to *rescue* a killed row, the third distinct direction on this lead | single-cell data show MHC-I-low / stress-high normal sub-populations — **protein data show the same for neurons** | **`KILLED` — stays killed, on firmer ground.** The cell type implicated is now the owner's first-named worry rather than a muscle cell. **Honest debt: my K3-pr-C share threshold was badly specified** (1/50 = 2.00% against a 1/54 = 1.9% bar — different denominators, both "one cell type"); recorded rather than rounded into compliance |
| **L-W1-K3-notgate** | Adding inhibitory **NOT-gates** (NKG2A–HLA-E, SIRPα–CD47) repairs the AND-gate's specificity problem | **5** (2026-12-21) | **0.10**. Basis: at the matched cut **HLA-E rescues 0/1 and CD47 rescues 0/1** — the attacked hippocampal neurons read `Not detected` for both. At looser cuts the gates rescue 1 of 3 and 2–3 of 4–6, i.e. they do real work on the *periphery* of the attacked set and **never on the neurons**. | `Mechanistic` | n/a — first night of this sub-claim | the NOT-gates fail to rescue the cell types the AND-gate attacks | **`KILLED` — and this one was PRE-REGISTERED.** The register predicted it on night 4 ("HLA-E is below median in 5 of the 8 survivors, so an HLA-E NOT-gate is predicted *not* to rescue them"). **A prediction registered in advance and then borne out is the most load-bearing entry in this file.** The obvious engineering fix does not work |
| **L-V34-HLAB** | **H3K27me3 selectively marks *HLA-B*** vs *HLA-A*/*HLA-C* — direct chromatin support for the V3 → V4 MHC-I-priming bridge | **5** (2026-12-21) | **0.85**, up from 0.60. Basis: **orthogonal assay, independent lab, independent peak caller** — GSE291134 A673/A2.2 CUT&RUN (MACS2) gives *HLA-B* promoter H3K27me3 **0.672** / body 0.672 with H3K4me3 0.046 and H3K27ac 0.013, while *HLA-A* is **0.000** and *HLA-C* 0.086. Positive control *HOXA9* 1.000/0.836; negative controls *ACTB*/*GAPDH*/*B2M* 0.000 with high active marks. Night 4's ENCODE values were 0.588/0.652. | `Preclinical-Cell` / `Mechanistic` (chromatin) | **YES — data** (new accession) **and method** (CUT&RUN vs ChIP-seq). **The axis that did NOT change: the cell line is A673 again.** ENCODE has H3K27me3 for no other round-cell line, and every alternative (GSE176400's 18 Ewing lines, GSE61953, GSE61944, GSE176339, GSE267223) is **bigWig-only**, unreadable without a bigWig reader in this venv | H3K27me3 absent from all class-I genes, or present on all three equally (locus-level artefact) — **neither fired** | **`CORROBORATED`** — 2 independent nights. **Not `OWNER-READY`**: needs a third, and the cell line has still never changed |
| **L-V34-HLAB-fn** | The mark is **RELEASABLE** — EZH2 inhibition raises *HLA-B* transcript | **5** (2026-12-21) | **0.80**. Basis: GSE285015, **two Ewing lines this repo had never used** — tazemetostat gives *HLA-B* **+1.15 log2 (RDES, p = 4.1 × 10⁻⁴)** and **+3.54 (SKES1, p = 0.029)** vs *HLA-A* +0.16 / +0.47 (both ns). **Drug-action control passed FIRST** (8/14 canonical PRC2 targets up > 0.5 log2 in both lines; housekeeping flat). **Interferon mediation tested and rejected** (median IFN log2FC +0.08/+0.18; *IFIT1* falls). **A673 chromatin class predicts response in both lines across 49 genes, p = 6.8 × 10⁻⁶ / 5.4 × 10⁻⁵.** Capped below 0.9 by baseline headroom: the panel-wide slope is −0.145 (r = −0.57) and *HLA-B*'s residual is only **z = +0.95 in RDES** (vs +2.54 in SKES1), so SKES1 carries this result. | `Preclinical-Cell` | n/a — first night of this sub-claim (the *mark* is L-V34-HLAB; this is its functional consequence) | EZH2i does not raise *HLA-B*, or raises *HLA-A*/*HLA-C* as much or more — **did not fire**; or the drug-action control fails, making it NOT TESTABLE — **control passed** | `EXPLORING` — **the strongest new positive of the night.** Note the V3→V4 **trade-off**, not a win: raising *HLA-B* removes a missing-self signal, while *ULBP1/2/3* (also PRC2-marked) and *HLA-E* rise too, shifting the kill route from NK missing-self toward CD8/NKG2D |
| **L-V34-HLAB-spec** | The effect is ***HLA-B*-SPECIFIC** rather than module-wide | **5** (2026-12-21) | **0.20**, down from the 0.60 implied by the night-4 row's framing. Basis: **two independent lines of evidence against it, both from tonight.** (1) Sim 17 — *HLA-C* rises substantially too (+0.71/+2.53) and the whole peptide-loading module rises as much as *HLA-B* (*TAP1* +1.16/+3.96, *TAP2*, *PSMB8/9*, *NLRC5* +1.02/+0.77, median APM +1.02/+1.54) **while carrying no H3K27me3**, so that arm is **indirect** — most likely via *NLRC5*, the class-I transactivator. (2) Sim 19 — in **primary tumours** *HLA-C* is the lowest classical class-I transcript in **8/14** CIC-DUX4 and **5/10** BCOR-CCNB3 cases. | `Preclinical-Cell` / `Mechanistic` | **YES — data and direction**, and the two disconfirming datasets are independent of each other | the rise extends to other class-I genes and to the presentation machinery — **this is what fired** | **`KILLED` as an allele-*specific* claim.** What survives is broader and better supported: **PRC2 restrains an MHC-I presentation program in which *HLA-B* is the most repressed and most releasable member.** Keep the row — it is the correction that stops the lead being overstated |
| **L-FH-BCOR2** | **BCOR loss-of-function → SHH activation → SMO inhibition (vismodegib)** | **5** (2026-12-21) | **0.08**. Basis: **the premise is now directly testable and the therapeutic node fails.** GSE34800, 10 BCOR-CCNB3 vs 4 EWS-FLI1 **primary tumours**. SHH transcripts *are* up (*PTCH1* **+3.65**, *GLI2* +3.16, *GLI3* +3.51, all Cliff's δ **+1.00**) — but **not in a ligand-driven pattern**: *GLI1*, the most specific output, is **ns** (+1.53, p = 0.11); the **ligands and *SMO* are flat** (+0.26 / −0.01 / −0.01 / +0.36, all ns); *GAS1* falls at complete separation; and **8 of 24 non-hedgehog Polycomb targets rise just as hard** (*LHX2* +7.15, *DLX1* +7.74, *HOXA10* +6.88, *GATA6* +6.21), effect sizes **indistinguishable** from the SHH set (p = 0.60). BCOR is a **PRC1.1** subunit and *GLI2*/*GLI3*/*PTCH1* are **Polycomb targets**. **Vismodegib acts at SMO — upstream of everything that moved.** | `Mechanistic` (fusion-annotated primary human tumours, n = 10 vs 4, observational) | **YES — data.** Night 4 had **no** BCOR::CCNB3 samples; this is the entity itself. The night-4 instruction "do not re-run Sim 16 against TCGA" was followed — this is not TCGA | BCOR-altered samples show no SHH-target elevation **and** no SMO-inhibitor sensitivity. **The modified, better criterion that actually decided it: the elevation is not SMO-dependent and not SHH-specific** | **`STALLED` → `KILLED` on the vismodegib/SMO node.** Night 3 discounted it on a PTCH1 confound and was right; night 4 could not test it and said so; night 5 names the mechanism. **Correction to the night-4 record: the claim that no public dataset carries the fusion was a SEARCH failure — GSE34800 has been public since 2012.** Night 4 searched genotype matrices, not GEO |
| **L-BCOR-PRC11** | BCOR::CCNB3 tumours carry a broad, directly-measured **PRC1.1-target de-repression signature** | **5** (2026-12-21) | **0.85** that the signature is real; **no confidence offered that it is actionable.** Basis: 8/24 canonical Polycomb targets up > 1 log2 at p < 0.05 in the fusion-positive primary tumours, several at complete separation on genes no hedgehog model predicts. Entity control passed first (*CCNB3* +9.78, *NKX2-2* −9.25, both δ = ±1.00). | `Mechanistic` | n/a — first night; it is what replaced `L-FH-BCOR2` | the de-repression is confined to SHH-adjacent loci, i.e. it is a pathway effect after all | `EXPLORING` — **a better lead than the one it replaces, and a different one.** There is no BCOR-restoring agent, and **PRC1.1 is not PRC2**, so Sim 17's EZH2i result explicitly does **not** transfer to it. Note the clean dissociation: BCOR loss de-represses PRC1.1 targets **massively** while class-I stays **lower** than in EWS-FLI1 — **class-I tracks with PRC2, not PRC1.1** |
| **L-D1-MHCI** | **The CIC-DUX4 (D1) branch is MHC-I-low across the whole presentation module** | **5** (2026-12-21) | **0.85**. Basis: GSE60740, **14 CIC-DUX4 primary human tumours** vs 7 EWSR1-NFATc2 — *HLA-A* **−2.82**, *HLA-B* −2.53, *HLA-C* −2.68, *B2M* −1.17, *TAP1* −2.61, *NLRC5* −1.96, *PSMB9* **−4.51**, *HLA-E* −0.99, **every one at p < 0.005**. Primary **tissue**, so not subject to the CD44-high persister bias that qualifies every DepMap statement in this repo. | `Mechanistic` (primary human tumour expression, observational) | n/a — **logged as night 1 deliberately.** Sim 14 §5 observed the same direction in 3 CIC-DUX4 cell lines on night 4, but **no kill criterion was pre-registered for it and no row was opened**, so counting it as a first night would be backdating. The antecedent is recorded, not credited | class-I and the presentation machinery are at or above comparator levels in CIC-DUX4 tumours | `EXPLORING` — **this is the second dataset the night-4 register demanded** before opening the row ("worth a row once a second dataset confirms it; n = 3 CIC-DUX4 lines is not enough"). **Strengthens V4's missing-self framing on the branch carrying the joint-highest posterior.** One more independent night promotes it |
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **5** (2026-12-21) | **0.55**. Basis: it **converges from two unrelated perturbations in two different systems** — tazemetostat in Ewing lines raises it +1.02/+0.77 (Sim 17) and CIC-DUX4 shRNA knockdown in IB120 raises it **+2.61** (Sim 19, n = 4 vs 2) — and it is the most suppressed presentation node in both cohorts (**10.3rd** pan-cancer percentile in Ewing lines; −1.96 in CIC-DUX4 primary tumours). It carries **no H3K27me3** in A673, so in the EZH2i arm it is **downstream**, not a direct target. | `Preclinical-Cell` / `Mechanistic` | n/a — first night | *NLRC5* is not required for the *TAP1*/*PSMB9* arm — the named experiment is to knock it down and see whether that arm collapses while *HLA-B* does not | `EXPLORING` — **the clearest NEW candidate of the night, and nothing in the repo has examined it.** Held at 0.55 because the knockdown half is n = 4 vs 2 and is a **direction, not a result** |

| **L-V34-HLAB** | **H3K27me3 selectively marks *HLA-B*** vs *HLA-A*/*HLA-C* — direct chromatin support for the V3 → V4 MHC-I-priming bridge | **6** (2026-12-22) | **0.90**, up from 0.85. Basis: **the cell line finally changed, from one to eighteen.** GSE176400, 18 Ewing lines read by remote bigWig: *HLA-B* is the most H3K27me3-marked class-I gene in **16/18** lines at the body and **17/18** at the promoter, median **2.468x** vs *HLA-A* 0.028x and *HLA-C* 0.230x, **paired Wilcoxon p = 3.81 × 10⁻⁵ against both**. Restricted to the 12 lines whose positive control passed: **11/12, p = 9.8 × 10⁻⁴**. The two non-conforming lines are **dead assays, not counter-examples** (EW24 reads 0.003 for all three; RH1's whole-panel maximum is 0.364x). Held below 0.95 by the limitations below, not by the result. | `Mechanistic` (chromatin, 18 biological samples) | **YES — biological sample**, the axis that had never moved across two nights, plus **method** (continuous fold-enrichment over each file's genome mean rather than peak calls). **Residual correlation disclosed: all 18 lines are Ewing/EWSR1::ETS — P1, and this case has NO P0 anchor. No CIC-DUX4 line appears anywhere in this sim, and GSE248040 cannot supply one (see below).** | H3K27me3 absent from all class-I genes, or present on all three equally (locus-level artefact) — **neither fired**; plus **K-M3, a mappability/polymorphism confound added tonight that nights 4 and 5 never applied — also did not fire** (*HLA-B* lowest total coverage in only 4/18; still highest as a fraction of its own signal in 16/18) | **`OWNER-READY`** — 3 independent nights, rising confidence, and the one open axis closed. **Read the three cautions in the night-6 section before it goes anywhere; two of them are new tonight.** |
| **L-V34-HLAB-bivalent** | The *HLA-B* promoter is **BIVALENT and poised**, not silenced — a more precise claim than either earlier night made | **6** (2026-12-22) | **0.80**. Basis: across 18 lines the *HLA-B* promoter carries **H3K4me3 10.684x alongside H3K27me3 3.634x**, while *HLA-C* is unambiguously active (H3K4me3 16.1x, H3K27ac 2.1x, H3K27me3 0.46x). Nights 4 and 5 recorded "zero H3K4me3 and zero H3K27ac" — true of **A673 peak calls**, not of continuous signal in 18 lines. **This fits the Sim 17 EZH2i result better than "silenced" did:** bivalent promoters are poised and resolve toward active when PRC2 is removed, which is why a +1.15/+3.54 log2 response to tazemetostat is possible at all. | `Mechanistic` | n/a — first night of this sub-claim, and **post-hoc** (the pre-registration did not ask about bivalency) | the promoter carries H3K27me3 with **no** active mark, i.e. it is a closed/silenced locus rather than a poised one | `EXPLORING` — **a refinement of the parent row, and a correction to its wording.** Not independent of `L-V34-HLAB`: same data, same night |
| **L-V34-HLAB-spec** | The effect is ***HLA-B*-SPECIFIC** rather than module-wide | **6** (2026-12-22) | **0.10**, down from 0.20. **Stays KILLED, and the basis for the kill is now stronger and different.** Night 5 killed it on expression (the whole module rises under EZH2i). Night 6 removes its chromatin premise too: ***TAP1* (3.299x, 11/18), *PSMB8* (3.143x, 13/18) and *PSMB9* (4.000x, 14/18) DO carry H3K27me3** — and they do so **in A673 itself** (6.584x / 4.049x / 6.534x), where night 5's peak calls reported none. **Binary peak calls missed six-fold continuous enrichment.** What is genuinely unmarked in **0/18** lines: *B2M*, *HLA-E*, *HLA-A*; *HLA-C* in only 3/18. | `Mechanistic` | **YES — data and method** (18 lines, continuous signal vs 1 line, peak calls) | the rise extends to other class-I genes and the presentation machinery — **fired on night 5, and the chromatin premise behind the "indirect" alternative is now removed too** | **`KILLED`, and the row is now load-bearing for a different reason:** the marked set is **{*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}** and the unmarked set **{*HLA-A*, *HLA-C*, *B2M*, *HLA-E*, *NLRC5*}**. Selectivity within the program is real; it does not fall where night 5 drew the line |
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **6** (2026-12-22) | **0.75**, up from 0.55. Basis: **DepMap 24Q4, 1,673 cell lines, with global interferon tone partialled out** — *NLRC5* retains partial Spearman **0.37–0.61 across the whole presentation module** while **housekeeping sits at 0.081**. **K-D2, the interferon-bystander kill, did NOT fire** (module median \|partial ρ\| 0.473, raw 0.618), which was the single strongest objection to this node. Two perturbation directions agree: siNLRC5 in β-cells and *NLRC5* gain-of-function in Jurkat both move class-I with *NLRC5*, housekeeping flat in both (+0.006 / −0.009). | `Preclinical-Cell` / `Mechanistic` | **YES — data** (1,673-line co-expression + two perturbation series, none of them night 5's) **and method** (partial correlation against an explicit IFN covariate) | *NLRC5* coupling to the module is abolished once interferon tone is controlled, i.e. it is a bystander marker — **K-D2 tested exactly this and did not fire** | `EXPLORING` — **strengthened, and it is now the better-supported half of the pair.** Still: **all perturbation evidence is non-sarcoma (P4)** and the whole of Part D is **correlational** |
| **L-V34-NLRC5-sep** | The machinery arm is ***NLRC5*-mediated** while *HLA-B* is **direct-PRC2** — the direct/indirect SPLIT | **6** (2026-12-22) | **0.15.** Basis: **the register pre-registered this direction and the direction is wrong.** Night 5 named the experiment verbatim — *"knock NLRC5 down and see whether the TAP1/PSMB9 arm collapses while HLA-B does not"* — and **three independent lines in two directions all say *HLA-B* is the MOST *NLRC5*-coupled module member, not the least**: DepMap partial ρ **0.607** vs *PSMB8* 0.554, *PSMB9* 0.544, *TAP1* 0.473 (n = 1,673); siNLRC5 **−0.839** vs machinery median −0.407; *NLRC5* gain **+2.180**, the largest rise in the panel. Sim 20 independently removed the chromatin premise. **Counter-evidence reported in full: in the 27-line round-cell subset the ordering REVERSES toward the prediction** (*PSMB8* 0.729 > *PSMB9* 0.603 > *TAP1* 0.514 > *HLA-B* 0.483) — n = 27, wide overlapping intervals, **named as the move for a second night and explicitly NOT used to rescue the row.** | `Preclinical-Cell` / `Mechanistic` | n/a — first night of this sub-claim | the machinery is **not** more *NLRC5*-dependent than *HLA-B* — **K-D1 fired on 1,673 lines** | **`KILLED`.** PRC2 and *NLRC5* act on an **overlapping, not a partitioned**, set of presentation genes. **This does not change whether EZH2i raises class-I — Sim 17 stands — only why.** A decomposition the catalog should not have carried |
| **L-V34-HLAB-fn** | The mark is **RELEASABLE** — EZH2 inhibition raises *HLA-B* transcript | **6** (2026-12-22) | **0.80, unchanged — and the open axis is now a VERIFIED BLOCK rather than a gap.** The register asked for "a CIC-DUX4 line or a primary-tumour EZH2i series", naming `GSE248040`. **GSE248040 was mined tonight and contains NO H3K27me3 track in any of its 45 files** (present: H3K27ac, H3K4me1, H3K4me3, Input, p300, DUX4-MNase). **It cannot answer this question and must stop being carried as the resource that would.** A **pre-registered cross-night prediction WAS borne out** on the lines that exist: Sim 17's 3× difference in drug response (RDES +1.15 vs SKES1 +3.54 log2) is matched by the mark itself — **RDES 2.695x vs SKES1 5.804x**. | `Preclinical-Cell` | **NO new night on the functional claim** — the confidence is carried, not re-earned. What changed is the **block provenance** (ADR-0026) and the **corroborated cross-night prediction** | EZH2i does not raise *HLA-B*, or raises *HLA-A*/*HLA-C* as much or more — **did not fire on night 5** | `EXPLORING` — **blocked, with the block now named and verified.** Sources searched: **GEO GSE248040 (all 45 files enumerated)**. **Not searched: SRA raw reads for the same BioProject, ArrayExpress, ENCODE.** The next unsearched source is a GEO sweep for *CIC-DUX4 + EZH2i expression*, which is a different query from the ChIP one |
| **L-D1-MHCI-chromatin** | On the **CIC-DUX4** branch, class-I suppression is **transactivator-level, not chromatin-level** | **6** (2026-12-22) | **0.35.** Basis: GSE248040's three **CIC-DUX4 PRIMARY TUMOURS** (CIC2/CIC3/CIC4, verified `tissue: CICn Primary tumor`). **K-C1 FIRED: *HLA-B* is the least-active class-I gene in 0/3 samples on all three active-mark assays** — it carries H3K4me3 **3.115x / 6.444x / 15.569x**. So *HLA-B*'s promoter is **competent** on this branch, while night 5 found the module transcriptionally **low** (`L-D1-MHCI`: *HLA-B* −2.53, *NLRC5* −1.96, all p < 0.005). Most economical reconciliation: the promoters are open and the module is held down by low *NLRC5*. | `Mechanistic` (primary human tumour chromatin, n = 3) | n/a — first night | CIC-DUX4 material shows H3K27me3 over *HLA-B* comparable to the Ewing lines, or *NLRC5* restoration fails to raise class-I in a CIC-DUX4 model | `EXPLORING` — **registered as forward hypothesis FH-N6.1, NOT as a finding.** n = 3, no replicates, no within-series comparator, and **the series has no repressive-mark track to check the alternative against.** **If true, an EZH2 inhibitor is the wrong tool on the D1 branch — which carries one of the two joint-highest posteriors.** One night, three tumours: **nothing follows from it yet** |
| **L-M7-HYPERTHERMIA** | Regional hyperthermia added to chemotherapy benefits soft-tissue sarcoma | **6** (2026-12-22) | **no confidence offered as a lead — this row exists to record a CORRECTION.** `therapeutic-modality-layer.md` (ADR-0018) and CLAUDE.md both carried "M7 has a **positive phase-3 STS RCT**" and it had **never been re-verified**. Live retrieval: **HyperTET (PMID 41962307, *ESMO Open* 2026) is NEGATIVE** — trabectedin ± RHT in advanced STS, n = 118, median PFS **3.0 vs 3.5 months**, stratified HR **0.86 (0.57–1.29), p = 0.459**; its "≥5 cycles" subgroup (12.8 vs 7.8 months) is **guarantee-time biased and is not a result**. And the original trial's **extremity subgroup re-analysis is not significant** (PMID 42035475, HR 0.67 [0.39–1.17], **p = 0.081**, absolute 5-yr OS difference 15.6% with a CI **touching zero**). | `Clinical-Trial` (two randomized trials, one positive in one setting, one negative in another) | n/a — a refresh lane, not a simulation | — (not a kill-criterion row) | **`KILLED` as the unqualified claim; the qualified claim survives.** Positive in the **localized high-risk neoadjuvant** setting; **negative** added to a later-line single agent in **advanced** disease. **Setting is the whole story.** M7 still moves **feasibility only**, never tier or mechanism (ADR-0018 unchanged) |
| **L-CONDENSATE** | Fusion-oncoprotein **biomolecular condensates** are a tractable target in the round-cell family | **6** (2026-12-22) | **0.10 that it is actionable for this case**; **0.85 that the mechanism is real.** Basis: in Ewing, **EWS::FLI1 hijacks BAF through condensates formed by the prion-like domains of EWS and ARID1A**, and loss of condensate-competent ARID1A impairs tumour progression (PMID 39344201) — but the same authors state targeting is hard because the interactions are **transient**, and a systematic survey concludes cancer-driving LLPS scaffolds **"lack targeting options by current FDA-approved drugs"** (PMID 41039633, *Genome Biology* 2025, which names soft tissue sarcomas explicitly). | `Mechanistic` (mechanism) / `Theoretical` (transfer and tractability) | n/a — first night; a refresh lane, not a simulation | no agent, no trial, and a prerequisite this case has not met | **`STALLED` — concept-only (F5), and DRIVER-CONTINGENT in the strongest sense (golden rule 9): every mechanism above requires a fusion oncoprotein with a prion-like domain, and THIS PATIENT HAS NO CONFIRMED FUSION.** Sources searched: **PubMed 2024–2026 via `pubmed_fetch.py`, 53 records reranked**. **Not searched: patents, preprint servers, ClinicalTrials.gov for condensate-directed agents.** Changes nothing in the catalog today |
| **L-W1-K3** | **An AND-gate (missing-self AND stress ligand) is NECESSARY — silence alone is not safe** | **6** (2026-12-22) | **0.96**, up from 0.95. Basis: **a third curating organisation** — CZI CELLxGENE Census, release **2025-11-08** (pinned, ADR-0027), **36,841,000** normal/primary/single-cell human cells, **753 cell types**, **616** retained at ≥500 cells. Silence alone flags **154/616 = 25.0%**, **inside** the 21–44% band and **within 0.0 points of night 4's independent 25%**; sweep **10.1%–40.1%**, **no setting at which silence alone is safe**. Method control K4-A passes first (immune **5.412** > all **4.272** > CNS/neural **1.664**). | `Preclinical-Cell` (real human single-cell transcriptomics, normal tissue) | **YES — data provider** (CZI vs HPA vs NIH/GTEx: the one axis per-night auditing structurally could not catch, and the axis the register itself named). **Scoring rule copied UNCHANGED from nights 3–5, so only the data layer differs.** | no second signal separates a silent tumour cell from a silent normal cell | **`OWNER-READY`, caution 3 DISCHARGED.** Four nights · three providers · two assay layers · 54 → 616 units · **25–34%** throughout. **The pre-registered cross-night prediction is BORNE OUT: neural types 3.72× over-represented among the flagged (34.4% vs 9.3%), 53 of 57 neural types flagged.** Still a **negative result and a design constraint** — nothing to act on. |
| **L-W1-K3-notgate-cd47** | A ***CD47*/SIRPα NOT-gate** rescues the attacked cell types — the *CD47* half of the row night 5 killed | **6** (2026-12-22) | **0.35**, **re-opened from 0.10**. Basis: of **21 attacked neural cell types**, ***CD47* rescues 16/21** (cortical neurons 8.687 / 8.270 / 6.973 / 6.241); non-neural attacked 14/30. Night 5 measured **protein by IHC on one** attacked type and got 0/1. | `Preclinical-Cell` (transcript, n=21) **vs** night 5's `Mechanistic` protein IHC, n=1 | **YES — data provider and resolution**, and it **contradicts** rather than confirms | the two nights disagree on the one axis that decides it | **`EXPLORING` — re-opened on the *CD47* half ONLY.** The ***HLA-E* half stays `KILLED` and is strengthened: 0/21 on a fourth night** (non-neural 7/30). Three reasons this qualifies rather than reverses: protein n=1 vs transcript n=21; *"above the cohort median"* is **a weak bar for a broadly expressed gene**, inherited unchanged only so the comparison would be like-for-like; **16/21 ≠ 21/21** — five attacked neural types (GABAergic neurons, *CD47* **0.154**) are rescued by **neither** gate. **Transcript ≠ surface CD47 available to engage SIRPα — neither night measured that.** **It does NOT rescue `L-W1-K3-suff`.** |

| **L-NAD-feed** | **NAD⁺ salvage is load-bearing in the round-cell family, so raising precursor supply is the wrong direction for the tumour arm** | **7** (2026-12-23) | **0.80** that NAD⁺ salvage is a **selective pharmacological vulnerability** in Ewing-like lines; **0.25** that CRISPR dependency is lineage-selective — the two halves **disagree and both are reported**. Basis: GDSC 8.5 daporinad (FK866/APO866), **two independently screened arms agreeing** — GDSC1 round-cell median IC50 **2.14 nM vs 70.8 nM** pan-cancer (ln IC50 −6.146 vs −2.648, **p = 6.6 × 10⁻⁶**; AUC **0.076** vs 0.520; all 21 lines below the pan median), GDSC2 **2.63 nM vs 20.1 nM** (**p = 5.5 × 10⁻⁵**). **Adequacy gate K-B0 passed FIRST in both arms** (26.3% / 20.9% never reach IC50; ln(IC50) sd at the **100th percentile of all 542 screened drugs**) — the opposite of Sim 14's alkylator failure. Against it: DepMap 24Q4 *NAMPT* gene effect is **statistically indistinguishable from pan-cancer** (−0.394 vs −0.292, p = 0.295; only **8/27** lines below −0.5) and **no** other NAD node is a dependency. | `Preclinical-Cell` (drug response, 2 arms) / `Mechanistic` (dependency) | n/a — first night of the lead | round-cell lines show no selective sensitivity to NAMPT inhibition **while the assay has adequate dynamic range** — **adequacy passed and K-B1 did NOT fire** | `EXPLORING` — **and the honest covering sentence is that this answers the tumour half UNFAVOURABLY.** Two bounds, both load-bearing: (1) **fusion-contingent (golden rule 9)** — PMID 28160567's mechanism is that **EWS-FLI1 knockdown *reduces* FK866 sensitivity**, 21/21 GDSC1 and 15/16 GDSC2 round-cell lines are **Ewing**, and the **one CIC-DUX4 line (TE441T) is the LEAST sensitive in its arm** (ln IC50 −5.05 vs Ewing median −5.94; n = 1, a direction only); (2) **K-A3 fired** — these lines are **NAPRT-adequate** (59.7th pct, 0/27 at floor), and nicotinic acid is the published rescue (PMID 20515945), so **a plate with no nicotinic acid probably overstates the in-vivo window.** **GDSC media vitamin-B3 composition NOT verified — named as an unmeasured modifier.** |
| **L-NAD-cd38** | **The CD38 → ADPR → adenosine route operates TUMOUR-INTRINSICALLY in this phenotype** | **7** (2026-12-23) | **0.10** that it is tumour-intrinsic. Basis: across **27 round-cell lines** *CD38* median **0.084 log₂(TPM+1)** with **26/27 (96.3%) at floor**, and *NT5E*/CD73 at floor in **18/27 (66.7%)** — **the NAD⁺-consuming step and the final adenosine step are both missing from the tumour cell**, while *ENPP1*/CD203a (82.7th pct) and *ENTPD1*/CD39 (74.1st) are present. So if the axis operates here it operates on **infiltrating or stromal cells**, which is a different claim. | `Preclinical-Cell` (cell-line expression) | n/a — first night | *CD38* at expression floor in the lines **and** not elevated in primary tumours — **the line half fired; the tumour half could not be evaluated** | **`KILLED` on the tumour-cell-intrinsic reading; the microenvironmental reading is UNTESTED, not refuted.** ⚠ **The primary-tumour half is `NOT TESTABLE` and is reported as such rather than scored:** *CD3E* and *CD8A* sit **below the array 10th-percentile floor** in both GSE60740 and GSE34800, so K-C0 failed and both cohorts were **excluded from K-C1**. **An array that cannot see CD45/CD3 cannot see CD38 on a TIL either.** **In the first pass, before the branch order was wired in, K-C1 "FIRED" on exactly that uninterpretable data — it would have been a false negative in print.** Sources searched: **GSE60740, GSE34800 (both bulk arrays, cached)**. **Not searched: any single-cell or spatial round-cell sarcoma dataset, GEO/SRA/ArrayExpress for one, or the Census tumour (non-`normal`) partition.** The next unsearched source is a GEO sweep for single-cell Ewing/CIC-rearranged tumour data. |
| **L-NAD-timeout** | **NAD⁺ decline in slow-cycling cells adds the discrimination the L-W1 AND-gate lacks** — the owner's own interaction question | **7** (2026-12-23) | **0.10** that it adds discrimination — i.e. **0.90 that it does not, and the failure is worse than neutral.** Basis: CZI CELLxGENE Census release **2025-11-08** (pinned), **616 cell types / 36,960 cells**, with Sim 22's `MIN_CELLS`/`CAP`/`SEED` and sorted joinids **copied verbatim so Part D scores NAD metabolism on the SAME CELLS Sim 22 scored presentation on**. At every cut the silence-flagged normal cell types are **NAD-capacity LOWER**, monotonically: p20 Δ **−0.403** (p = 7.9 × 10⁻¹⁰), **p25 Δ −0.335** (p = 2.0 × 10⁻⁷), p33 Δ **−0.207** (p = 3.2 × 10⁻⁵). **No setting produces the helpful direction.** The 53 flagged neural types are lowest of all (0.595 vs cohort 0.936). | `Preclinical-Cell` (normal-tissue single-cell transcriptomics) | n/a — first night of this sub-claim. **Merge validity confirmed against Sim 22: 154/616 = 25.0% flagged (Sim 22: 25.0%) and 53 flagged neural types (Sim 22: 53 of 57) — exact agreement** | NAD-pathway expression does not separate the flagged from the unflagged cell types — **K-D1 FIRED, and in the direction pre-registered against the lead** | **`KILLED`, and PRE-REGISTERED.** The script docstring stated before the run: *"I expect K-D1 to FIRE, and the failure to be WORSE than neutral."* It was. **An NAD/quiescence term would select FOR the 53 neural cell types the silence rule already over-flags**, so the L-W1 specificity problem gets harder, not easier. ⚠ **Large honest discount, stated prominently:** housekeeping falls too (*ACTB* **−0.622**, p = 7.8 × 10⁻¹¹), so much of the capacity gap is **transcript depth**. What survives: ***NAMPT* falls MORE than housekeeping** (−0.852, q = 6.4 × 10⁻¹⁰) while *GAPDH* rises; ***NAPRT*/*NMRK1*/*NADK* fall by LESS than *ACTB* and are NOT separable from the confound.** **The verdict's direction survives; its magnitude does not. K-D1 would fire on *NAMPT* alone.** Internal validity: *NMNAT2* (+0.124, q = 1.4 × 10⁻¹⁵) and *SARM1* (+0.100) rise in the flagged set — the **axonal NAD-maintenance axis**, which is what a genuinely neuronal flagged set should show. |
| **L-NAD-immune** | **NAD⁺ availability supports effector T/NK persistence, and the CD38 brake sits on the immune compartment rather than the tumour** | **7** (2026-12-23) | **0.55** that the mechanism is real **in other tumour types**; **no confidence offered that it transfers to this disease, and none that the net direction is favourable.** Basis, all verified live 2026-12-23: CD38-low T cells carry intrinsically higher NAD⁺, better OXPHOS and **vastly improved tumour control**, Sirt1-dependent (**PMID 29129787**, *Cell Metab* 2018); CD38 drives CD8 dysfunction cell-autonomously (**PMID 35602958**); CD38 stabilises Treg suppression by depleting NAD⁺ (**PMID 40117361**); **NR improves adoptive T-cell therapy via central-memory differentiation and Foxo1** (**PMID 42231576**, *Mol Ther* 2026); NMN resets macrophages M1-like (**PMID 42179971**); nuclear NAD⁺ sustains **trained innate immune memory** via KDM5A and **NMN rescues it in NAMPT-deficient and aged mice** (**PMID 42962052**, *Sci Immunol* 2026). Part C supplies the local premise: the tumour cell has **no CD38**. | `Preclinical-Animal` (the two strongest) / `Preclinical-Cell` / `Mechanistic` (reviews) | n/a — first night | no mechanism links NAD⁺ availability to effector function, **or** the CD38 brake turns out to be tumour-intrinsic here (which would make precursor supply straightforwardly bad) — **neither fired** | `EXPLORING` — **and explicitly NOT actionable.** ⚠ **There is no round-cell-sarcoma immune evidence at any tier**: every claim above is **P3/P4** on the Directness ladder. ⚠ **The same axis is argued in the OPPOSITE direction in the same literature** — PMID 31952784 advocates **depleting** NAD⁺ to potentiate anti-CD38 therapy — and three 2024–2026 reviews (PMID 42880252, 42995292, 39026037) frame NAD⁺ in cancer as **context-dependent, with tumour and immune compartments competing for one pool**. ⚠ **No NAD⁺ concentration was measured anywhere in this sim**, and **PMID 40117359** shows NR/NMN are substantially re-processed through **enterohepatic circulation** before reaching tissues, so "oral precursor → tumour or effector NAD⁺" has at least two unmeasured links. **`L-NAD-feed` and this row point in opposite directions and nothing here adjudicates between them — that is the finding.** |
| **L-NAD-kmo** | ***KMO* sits at the top of the pan-cancer distribution in round-cell lines**, converging on the kynurenine–AHR route to NK suppression the lane already holds | **7** (2026-12-23) | **0.50** that the elevation is real and worth a second night; **no confidence that it is functional** — expression only. Basis: *KMO* round-cell median **4.822 log₂(TPM+1)** vs pan **0.176**, **99.5th pan-cancer percentile, q = 5.5 × 10⁻¹³**, 2/27 lines at floor; *QPRT* 64.3rd. This meets **PMID 43161291** (*Signal Transduct Target Ther* 2026, logged on night 4), where low EWSR1::ETS activity drives kynurenine production that **impairs NK cytotoxicity** and AHR inhibition restores killing. | `Preclinical-Cell` (expression) / `Mechanistic` (the transfer) | n/a — first night, and **unanticipated** — the de-novo panel was carried as a completeness control, like Sim 14's chromatin panel | *KMO* is not elevated, or its elevation is a pan-sarcoma artefact rather than round-cell — **not yet tested**; the named next experiment is the *KMO*/*IDO1*/*TDO2* axis against **NK co-culture or AHR-target** readouts, which this sim did not do | `EXPLORING` — **a thread nobody asked for, and the clearest new one this sim surfaced.** Two unrelated routes now point at the same node. **No kynurenine was measured, no AHR target read, no NK assay run**, so this is **not** corroboration of PMID 43161291 — it is an independent expression observation consistent with it. **Fusion-agnostic**, unlike `L-NAD-feed`. |

| **L-NAD-cd38** | **The CD38 → ADPR → adenosine route operates TUMOUR-INTRINSICALLY in this phenotype** | **8** (2026-12-24) | **0.05** that it is tumour-intrinsic, down from 0.10. Basis: **primary tumour tissue at single-cell resolution** — GSE277083, 7 primary Ewing tumours, 6,228 cells, author-annotated. *CD38* detected in **0.08% of tumour cells**, **zero in 5/7 patients**; **K-24-A2, the pre-registered REVERSAL criterion, did not fire.** The cell-line kill replicates in tissue. | `Preclinical-Cell` (primary human tumour, single-cell transcriptomics) | **YES — data** (primary tumours vs cell lines; a dataset never used in this repo) **and method** (single-cell vs bulk array). **Residual correlation: all 7 tumours are Ewing/EWSR1::ETS — P1, no P0 anchor; no CIC-rearranged sample appears.** | *CD38* at expression floor in the lines **and** not elevated in primary tumours — **both halves have now fired** | **`KILLED` on the tumour-intrinsic reading, now on two independent nights.** Do not re-log without protein-level data. |
| **L-NAD-cd38-tme** | The CD38–NAD axis operates **on the infiltrate** rather than the tumour cell — the half night 7 left untested | **8** (2026-12-24) | **0.15** that a CD38-driven axis operates on the infiltrate. Basis: **K-24-A1 FIRED** — paired Wilcoxon across 7 patients, immune vs tumour *CD38* detection **p = 0.156**, median difference **+0.0027**, immune higher in only **4/7**; **14 CD38-positive cells in 6,228**. **K-24-C1 also fired** (blood vs tumour T cells, p = 0.125) though the direction is consistent — tumour-infiltrating T cells are CD38-**lower** than the same patient's circulating T cells in **4/4**. | `Preclinical-Cell` | n/a — first night of this sub-claim; it is the half `L-NAD-cd38` explicitly left open | *CD38* shows no enrichment on immune over tumour cells — **FIRED** | **`KILLED` as written, with a POWER DISCLOSURE that must travel with it.** ⚠ *CD38* sits near this protocol's detection floor **even in blood, where CD38⁺ cells are certainly present** (B 3.92%, pDC 3.45%, DC 1.79%, T 1.59%, monocyte 1.11%). **Read the verdict as "no detectable enrichment", NOT as "no CD38 protein".** **Transcript ≠ surface protein and no protein-level CD38 was measured.** Sources searched: **GEO single-cell sweep, 34 series enumerated; GSE277083 used**. **Not searched: spatial transcriptomics, ArrayExpress single-cell, the Census non-`normal` partition.** The next source is **CITE-seq or flow on a round-cell TUMOUR** — `GSE236284` is CITE-seq but **cell lines only**, so it cannot answer this. |
| **L-RC-ENPP1** | **An adenosine-generating ectoenzyme route IS assembled in this tumour — and it is CD38-INDEPENDENT**, running *ENPP1* (tumour) → *ENTPD1* (myeloid/stromal) → *NT5E* (CAF/endothelium) | **8** (2026-12-24) | **0.60** that the route is present as transcript across compartments; **no confidence offered that it is functional or actionable.** Basis: GSE277083, detection by compartment — ***ENPP1* in 63.8% of tumour cells** (mean 70× any other compartment), *ENTPD1* in myeloid 17.9% / endothelial 36.8% / fibroblast 24.8%, ***NT5E*/CD73 in 36.9% of fibroblasts and 13.2% of endothelium** (52 of 108 NT5E⁺ cells are CAFs). Converges with night 7's independent finding that *ENPP1* sits at the **82.7th pan-cancer percentile** in round-cell lines. **ENPP1 hydrolyses NAD⁺ as well as ATP, so the NAD-consuming step here may be ENPP1 rather than CD38.** | `Preclinical-Cell` (primary human tumour, single-cell transcriptomics) | n/a — first night, and **unanticipated**: it came out of CORRECTING a kill criterion, not from a hypothesis | the chain cannot be assembled from the compartments present — **see the disclosure** | `EXPLORING` — **and the row exists partly to record a criterion I got wrong.** ⚠ **K-24-B1 as pre-registered scanned tumour/T/myeloid only and FIRED; re-evaluated across all seven annotated compartments it does NOT fire.** CD73 is a canonical CAF/endothelial enzyme and the criterion structurally could not see it. **The as-written fire is a property of the criterion, not of the tumour; both evaluations are in `sim24_verdict.json` rather than the criterion being silently widened.** Named next move: is *ENPP1* a **dependency** in round-cell lines, and are ENPP1 inhibitors (early clinical, **status perishable — unverified tonight**) relevant at all. |
| **L-W1-K1-bound** | **Cytotoxic lymphocytes ARE present in round-cell sarcoma tumours** — a BOUND on K1 one rung down the Directness ladder, **not a resolution of it** | **8** (2026-12-24) | **0.80** that cytotoxic effectors are present in the tissue at P1; **0.00 that this resolves K1.** Basis: GSE277083, cytotoxic-effector-positive T/NK cells = **208/6,228 = 3.34%** of the tumour compartment, present in **7/7 patients** (0.76%–5.79%). **K-24-D0 method control passes first** (T 0.348 > myeloid 0.014 > tumour 0.009); **K-24-D1 does not fire.** | `Preclinical-Cell` (primary human tumour) | n/a — first night of this sub-claim | cytotoxic lymphocytes are <1% of cells pooled across patients — **did not fire** | `EXPLORING` — ⚠ **THIS DOES NOT RESOLVE K1, AND WAS PRE-REGISTERED AS NOT RESOLVING IT** (in the script docstring, before the run). K1 asks whether the watchdog engages *the index phenotype* — CIC-like, no confirmed fusion. **These are Ewing tumours: P1, and this case has no P0 anchor.** **Presence is not engagement**: a cytotoxic cell in a tumour may never have formed a synapse with a tumour cell and nothing here measures that. What it does is rule out **one** failure mode of the L-W1 frame — that there are no effectors at all — and leave the frame's actual premise untested. **Seventh consecutive night of recording that K1 needs immune-infiltrate data on the index phenotype, which does not exist.** |
| **L-V34-NECTIN-TIGIT** | The **Nectin–TIGIT–DNAM-1** module of `immune-watchdog-expansion.md` has ligand *and* receptor present in this disease family | **8** (2026-12-24) | **0.45** that both sides are present as transcript; **no confidence that it is a tractable axis.** Basis: GSE277083 — on tumour cells *NECTIN2* **16.9%** and *PVR* **11.4%**; on T cells *TIGIT* **12.7%**, *TOX* 10.0%, *CTLA4* 8.0%, *PDCD1* 6.6%, *LAG3* 4.3%, *HAVCR2* 1.6%. | `Preclinical-Cell` | n/a — first night, **post-hoc and descriptive** (not pre-registered) | neither the ligands nor the receptor are present in this disease family | `EXPLORING` — **ADR-0006's Module C rested on NO data from this disease family until tonight.** ⚠ **One dataset, transcript level, post-hoc.** ⚠ **Not a recommendation about TIGIT agents: the anti-TIGIT phase-3 programs FAILED** (ADR-0006, carried forward unverified tonight — **re-verify before any use**). |
| **L-V34-HLAB-tissue** | The chromatin row's *HLA-B* preference **transfers to transcript in primary tissue** | **8** (2026-12-24) | **0.15** that it transfers, i.e. **0.85 that it does not.** Basis: **K-24-E1 FIRED** — in tumour cells of 7 primary Ewing tumours *HLA-B* is the lowest classical class-I transcript in **2/7** patients; ***HLA-C* is lowest in 5/7.** **This reproduces Sim 19's primary-tumour result in a third cohort, a third assay and a third driver branch** (Sim 19: *HLA-C* lowest in 8/14 CIC-DUX4 and 5/10 BCOR-CCNB3). **Chromatin in cell lines says *HLA-B*; transcript in primary tumours says *HLA-C*, now across three branches and 31 tumours.** | `Preclinical-Cell` (primary human tumour, single-cell) | **YES — data and direction** (run as a falsification of a transfer the OWNER-READY row does not itself claim) | *HLA-B* is not the lowest class-I transcript in primary tumour cells — **FIRED** | **`KILLED` as a transfer claim. ⚠ It does NOT un-promote `L-V34-HLAB`,** whose three qualifying nights are chromatin and contain no transcript from tissue. What it does is make **caution 1 on that promotion quantitative** — "chromatin is not surface peptide–MHC" — and give **`L-V34-HLAB-spec` a third independent basis for staying killed.** |
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **8** (2026-12-24) | **0.78**, up from 0.75 — a small move, because this is an **observation in a fourth dataset, not a causal test.** Basis: GSE277083 primary tumour cells — ***NLRC5* detected in 3.1% of tumour cells, the lowest of the entire presentation module** (*TAP2* 11.4%, *PSMB9* 18.1%, *TAP1* 18.5%, *PSMB8* 41.7%, *HLA-C* 63.7%, *HLA-B* 66.6%, *HLA-A* 87.0%, *HLA-E* 87.5%, ***B2M* 99.4%**). **B2M near-universal while the loading machinery is low points at a transactivator-level rather than a structural defect** — the same direction `L-D1-MHCI-chromatin` (FH-N6.1) proposed from CIC-DUX4 chromatin. | `Preclinical-Cell` / `Mechanistic` | **YES — data** (primary human tumour tissue at single-cell resolution; nights 5–6 were cell lines and perturbation series) **but NOT method or direction** — this is the same co-expression-style observation a fourth time | *NLRC5* is not required for the *TAP1*/*PSMB9* arm — **still not tested; the knockdown has never been run in a sarcoma model** | `EXPLORING` — **four datasets now agree on the observation and NONE of them is causal.** All perturbation evidence remains **non-sarcoma (P4)**. Held well below 0.9 for exactly that reason. |
| **L-NAD-feed** | **NAD⁺ salvage is load-bearing in the round-cell family, so raising precursor supply is the wrong direction for the tumour arm** | **8** (2026-12-24) | **0.65**, DOWN from 0.80 — **the lead survives the hardest test available and is cut down to size by it.** Basis: **K-25-A1, the reconciliation night 7 never named, does not fire in either arm** — but **round-cell lines are generally more drug-sensitive than average** (general-sensitivity z **−0.331** GDSC1 / **−0.454** GDSC2 vs pan +0.063 / +0.060), and removing that takes **~40% of night 7's effect**: daporinad z **−1.164 → −0.697** (p 3.3 × 10⁻⁶ → **6.6 × 10⁻⁴**) and **−0.923 → −0.556** (p 2.7 × 10⁻⁵ → **0.047**, at the edge). **K-25-A2 is the deflationary context night 7 never computed: daporinad ranks 27/375 and 48/286 compounds by round-cell selectivity — top decile, NOT exceptional, and 2–3× less selective than talazoparib, olaparib, niraparib, irinotecan and SN-38.** **K-25-B1 does not fire:** *NAPRT* predicts daporinad **resistance** as published (**+0.178**, p = 2.7 × 10⁻⁶, n = 645; **+0.207**, p = 1.2 × 10⁻⁵, n = 412) — **and round-cell lines are NAPRT-HIGHER than pan-cancer (5.601 vs 4.899) while still being more sensitive**, which makes night 7's nicotinic-acid-free-plate caveat **stronger**, not weaker. | `Preclinical-Cell` (drug response, 2 arms) / `Mechanistic` | **YES — method** (per-line general-sensitivity residualisation and an unbiased 375/286-compound selectivity ranking, neither of which night 7 did) **and direction** (run explicitly as an attempt to show the effect was an artefact). **Same GDSC release as night 7 — correlated on data.** | round-cell lines show no selective sensitivity once their own general drug sensitivity is removed — **did not fire, twice** | `EXPLORING` — **night 2, direction unchanged, magnitude materially reduced.** **"Selectively, dramatically sensitive" must become "selectively sensitive, top decile, behind the PARP and TOP1 inhibitors."** ⚠ All three night-7 cautions still stand. ⚠ **The CIC-DUX4 gap is NOT closed: tonight's GEO sweep returns 0 series for NAMPT/FK866/daporinad in any sarcoma or CIC model, ClinicalTrials.gov returns 0 for all four class queries, and PRISM is JS-bot-gated for a SIXTH night.** **Not searched: published CIC-DUX4 PDX pharmacology in the literature** (a PubMed query, not a repository one) — the only named route left. |
| **L-NAD-feed-naprt-cic** | **CIC-DUX4 lines are *NAPRT*-LOW, which predicts they should be MORE NAMPT-inhibitor-sensitive — and the one tested line is the LEAST sensitive** | **8** (2026-12-24) | **no confidence offered — this row is a registered TENSION and a pre-registered prediction for a later night, not a finding.** Basis: *NAPRT* Ewing median **4.991** vs CIC-DUX4 **3.786 / 0.888 / 1.251** (p = 0.001, n = 24 vs 3), while tonight confirmed *NAPRT* predicts daporinad resistance. **Yet TE441T, the only CIC-DUX4 line in GDSC, is the least sensitive in its arm** (night 7: ln IC50 −5.05 vs Ewing median −5.94). | `Mechanistic` | n/a — first night | the prediction is tested in a CIC-DUX4 model with pharmacology and *NAPRT* status explains the result either way | `EXPLORING` — **registered in advance so the next night cannot resolve it post hoc.** n = 1 on the pharmacology side, n = 3 on the expression side. **This is the sharpest cheap experiment left in the NAD lane.** |
| **L-NAD-kmo** | ***KMO* sits at the top of the pan-cancer distribution in round-cell lines**, converging on the kynurenine–AHR route to NK suppression | **8** (2026-12-24) | **SPLIT, and the register must carry both halves separately.** **(a) The expression observation: 0.85, up from 0.50** — **K-25-C1 does not fire, emphatically.** *KMO* median **4.822** vs **0.084** in **104 other bone/soft-tissue sarcoma lines** (p = **4.6 × 10⁻¹⁴**), with **0/104 above the round-cell median**. The elevation is a property of **this lineage, not of sarcoma** — exactly the check night 7 requested. **(b) The kynurenine→AHR→NK mechanism: 0.10, down from the 0.50 the single row implied.** Three independent failures: **K-25-D1 FIRES** (*IDO1*, *IDO2*, *TDO2* **all at floor**, 20/27, 27/27, 20/27 — these cells cannot make kynurenine), the middle of the pathway is missing too (*KYNU* 26/27, *HAAO* 23/27 below floor), **`AHR` itself is LOWER in round-cell lines** (2.108) than other sarcoma (3.404) or non-sarcoma (3.519), and **K-25-F1 FIRES** — *KMO* is **not a dependency** (round-cell +0.0329 vs pan +0.0432, p = 0.284, **0/27** below −0.5). | (a) `Preclinical-Cell` (expression) · (b) `Theoretical` — **downgraded from `Mechanistic`: the mechanistic bridge is what failed** | **YES — assumption** (a sarcoma-internal comparator cohort and a different null model) **and direction** (run as a falsification attempt), **and data** for Part C | *KMO* is not elevated, or its elevation is a pan-sarcoma artefact — **the specificity half did NOT fire**; plus four new criteria of which **two fired** | `EXPLORING` on (a), **effectively KILLED on (b).** **⚠ THE LARGEST CORRECTION OF THE NIGHT: night 7 logged this row as "Fusion-agnostic, unlike `L-NAD-feed`". THAT IS WRONG.** **All three CIC-DUX4 lines are *KMO*-NULL** — 0.345 / 0.642 / 0.227 vs Ewing median **5.138**; **23/24 Ewing lines above 1.0 and 0/3 CIC-DUX4**, **complete separation (CIC max 0.642 < Ewing min 0.678)**, p = 3.4 × 10⁻⁴ (the floor at this n). *QPRT* separates identically. **It is the most fusion-contingent result in the NAD lane — more so than `L-NAD-feed`, where the single CIC-DUX4 line was merely less sensitive.** Golden rule 9 in its strongest form. |
| **L-NAD-kmo-state** | The kynurenine route is **INDUCIBLE by loss of fusion activity**, as PMID 43161291 requires — so Part B's floor-level entry enzymes do not refute it | **8** (2026-12-24) | **0.20** that a complete kynurenine route is assembled in **any** fusion state. Basis: **GSE291060, an EWS::FLI1 degron titration**, 6 dose levels × 10 on-treatment samples. **K-25-H0 passes first** (*NR0B1* −3.100, *NKX2-2* −2.871, max \|housekeeping\| 0.422; *NR0B1* falls monotonically 3.366 → 0.601). **K-25-H2 FIRES: *KMO* COLLAPSES with fusion loss** (rho **−0.435**, p = **5.2 × 10⁻⁴**, 0.381 → 0.038) and *HAAO* collapses with it (−1.894, p = 9.5 × 10⁻⁷). **So in the fusion-HIGH state there is KMO and QPRT but no substrate; in the fusion-LOW state there is substrate (*IDO1* +0.796 p = 0.019, *KYNU* +2.803 p = 6.0 × 10⁻⁵) and no KMO. The pathway is never complete in either state.** | `Preclinical-Cell` | n/a — first night of this sub-claim. **Part C is a NEW pre-registration written after Part B ran and before Part C ran**, because Part B's result required reading PMID 43161291's abstract, which showed Part B could not adjudicate the paper | ***KMO* collapses with fusion loss, i.e. the lead dies from the other end** — **FIRED, on a consequence written down before the run** | **`KILLED`, and PRE-REGISTERED.** ⚠ **Three discounts travel with it.** (1) **Housekeeping drift is not negligible** — *GAPDH* +0.42, *ACTB* +0.39 across the gradient, so ***IDO1*'s +0.80 is only ~2× the drift and K-25-H1's "does not fire" is WEAK**; *CYP1B1* (+4.58), *AHR* (+2.72), *KYNU* (+2.80), *HAAO* (−1.89) clear it. (2) **The AHR target set SPLITS** — *CYP1B1* and *NQO1* rise, **the canonical *CYP1A1* FALLS** (−0.197) and *TIPARP* falls, while **`AHR` itself rises strongly** (rho +0.799, p = 2.0 × 10⁻¹⁴): the receptor and two targets support activation, the most canonical target contradicts it. (3) **Absolute levels stay near floor and no kynurenine was measured.** ⚠ **Residual source correlation disclosed BEFORE the run: GSE291060 shares two authors with PMID 43161291 (Cidre-Aranaz, Grünewald), and the clones are A673-derived — A2.2 is the same clone night 5 used. The cell background in this lane has still never left A673 on this axis.** ⚠ **An adequacy check I did not pre-register and had to run: A673 *KMO* = 4.635, the 41st percentile of 27 round-cell lines, so A673 IS a legitimate KMO model — and it has the HIGHEST *KYNU* and near-highest *HAAO* of any round-cell line, i.e. atypical in the direction that makes the pathway look MORE complete. The collapse result is conservative.** |
| **L-RC-PARP-TOP1** | **PARP and TOP1 inhibitors — not NAMPT inhibition — are the most round-cell-selective compound classes in GDSC** | **8** (2026-12-24) | **0.70** that the ranking is right as a description of GDSC; **no confidence offered that it is clinically actionable**, and it is **not** a treatment claim. Basis: an **unbiased selectivity scan of 375 (GDSC1) and 286 (GDSC2) compounds** with ≥5 round-cell and ≥50 comparator lines, residualised for each line's own general drug sensitivity. Top of both arms: **talazoparib (Δ −1.893 / −1.500), olaparib (−1.310 / −1.468), niraparib (−1.440), irinotecan (−1.049), SN-38 (−0.968)**, with linsitinib and pemetrexed alongside. Daporinad ranks **33** and **47**. | `Preclinical-Cell` (drug response, 2 independent arms) | n/a — first night, and **entirely unanticipated**: the ranking was carried as context for K-25-A2, like Sim 14's chromatin panel and Sim 23's de-novo panel | the ranking does not replicate across the two arms, or collapses once general sensitivity is removed — **neither happened** | `EXPLORING` — **this is a CONVERGENCE, not a digression.** Sim 14 independently established Ewing lines are *SLFN11*-high (**97.7th** pan-cancer percentile, above SCLC's 65.7), and PARP/TOP1 are precisely the classes *SLFN11* sensitises to — **recovered here with no knowledge of SLFN11 used in the ranking.** ⚠ **It also sharpens `L-V4-FHV1`'s unresolved objection: the classes GDSC says are most round-cell-selective are NOT the alkylators, and alkylators are what the clinical course of this phenotype responded to.** ⚠ Cell lines in plates; no PARP or TOP1 inhibitor status was verified tonight and **none may be quoted as feasibility without live re-verification.** |

| **L-RC-BRANCH-SPLIT** | **The pooled DepMap "round-cell" cohort is 24 Ewing + 3 CIC-DUX4, and the two branches do not agree — every expression claim this lane has made is an EWING claim until it is split** | **9** (2026-12-24) | **0.85** that the split is real and general, **not** a sequencing-depth or QC artefact. Basis: **7/7 lane-claimed round-cell-elevated genes place ALL THREE CIC-DUX4 lines below the Ewing median** — *KMO* (0.345/0.642/0.227 vs 5.138), *QPRT* (0.696/0.043/0.163 vs 5.424), *ENPP3* (0.000/0.000/0.000 vs 2.888), *ENPP1* (0.275/0.070/0.903 vs 3.205), *ENTPD1* (0.669/0.585/0.903 vs 1.731), *SLFN11* (0.275/0.903/0.029 vs 6.512), *ALPL* (0.856/0.111/0.322 vs 2.869) — while **0/5 housekeeping controls** do (*ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA*), and the lineage markers separate too (*NKX2-2*, *PAX7*, *CD99* 3/3). A depth artefact would move the housekeeping genes. Capped at 0.85 because **n = 3**. | `Preclinical-Cell` (DepMap 24Q4 expression) | **YES — data and direction.** Night 8 found this for *KMO*/*QPRT* alone and called it a correction to one row; tonight it was tested as a **general** pattern with a housekeeping control panel written in advance, on two further gene sets | housekeeping controls show the same pattern (→ a depth/QC artefact), or the lane-claimed genes split no more than chance — **neither fired, 7/7 vs 0/5** | `EXPLORING`, **and it is a methodology constraint rather than a biological lead.** **n = 3 is a DIRECTION, and p = 3.4 × 10⁻⁴ is the attainable floor at 24-vs-3 — it means complete separation, not a precise probability.** Written up as **ADR-0029**; `CLAUDE.md` golden rule 9 and the register row in §0 are updated to match. **Existing artifacts are NOT retrofitted** |
| **L-D1-MHCI-chromatin** | On the **CIC-DUX4** branch, class-I suppression is **transactivator-level, not chromatin-level** | **9** (2026-12-24) | **0.55**, up from 0.35. Basis: **the night-6 result replicates in a second sample type.** K-26-B1, the pre-registered reversal, **does not fire in 0/4 CIC-DUX4 cell-line samples** — *HLA-B* is the **highest** H3K4me3 class-I gene in every one (5.701 vs 3.329/2.375 · 1.295 vs 0.058/0.800 · 1.057 vs 0.000/0.127 · 1.333 vs 0.030/0.534), matching 0/3 on primary tumours. And the node the hypothesis rests on is **open at its own promoter**: K-26-E1 does not fire, 0/7 — *NLRC5* reads **4.485–26.878** vs a silent-control median of 0.250–1.868 in every CIC-DUX4 sample. Held below 0.6 because **nothing causal supports it** (see `L-D1-CAUSAL`) and the whole series is **active-mark-only** | `Mechanistic` (chromatin, 3 primary tumours + 2 cell lines × 2 reps) | **YES — sample type** (cell lines vs primary tumours, the axis the register named on night 8) **and direction** (run as a falsification attempt, with the prediction written down first). **Residual correlation disclosed in advance and unchanged: same GEO series, same laboratory — independent on sample type, correlated on provider** | *HLA-B* is the least-active class-I gene on the active-mark assays, or *NLRC5*'s own promoter is silent — **neither fired** | **`CORROBORATED`** — 2 independent nights, same direction, rising confidence. **Not `OWNER-READY`**: needs a third, and **the provider has never changed**. The honest remaining gap is a **repressive mark**, which night 8 verified does not exist for any CIC-DUX4 model anywhere |
| **L-D1-CAUSAL** | **Removing CIC-DUX4 releases the MHC-I presentation module** — the causal form of `L-D1-MHCI-chromatin`, tested for the first time | **9** (2026-12-24) | **0.20.** Basis: the knockdown demonstrably works — **K-26-C0 passes**, target H3K27ac falls (median log2 **−0.4035** siQ / **−0.7764** siS; *MUC5AC* −1.640/−1.728) — **and the presentation module does not rise when the driver is removed: K-26-C1 FIRES** (module medians −0.2699 / −0.0869). ⚠ **But the drift control written in advance cuts that reading in half: K-26-D1 FIRES in the siQ arm** (module −0.2699 vs housekeeping −0.2356, Δ **−0.0343** — nothing module-*specific*) while not firing in siS (Δ **+0.3126**). The honest verdict is **"no module-specific response in one arm, nothing interpretable in the other"**, not "the driver does not control presentation" | `Preclinical-Cell` (siRNA perturbation, H3K27ac, n = 1 line × 2 siRNAs) | n/a — **first night of this sub-claim, and the first causal test of this axis in the whole lane** | presentation-module H3K27ac does not rise on CIC-DUX4 knockdown — **FIRED**; with the pre-registered caveat that a drift control firing in the same arm wounds the reading | **`KILLED` as stated, with the kill explicitly DOWN-WEIGHTED by its own control.** Keep both. Post-hoc and labelled as such: only **three** genes rise in both siRNAs — *HLA-B* (+0.289/+0.790), *NLRC5* (+0.202/+0.155), *B2M* (+0.272/+0.089). ⚠ ***ETV4*, a canonical CIC-DUX4 target, goes UP in both** (+0.667/+1.350) — reported, not smoothed |
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **9** (2026-12-24) | **0.80**, up from 0.78 — again a small move, and again because this is **not** a causal test. Basis: the node survives the test it was **most** vulnerable to. If *NLRC5* were silenced at the chromatin level on the CIC-DUX4 branch, the transactivator hypothesis would be a restatement of the chromatin one; instead its promoter is **open in 7/7 CIC-DUX4 samples** (4.485–26.878 vs silent-control median 0.250–1.868), i.e. **the low transcript is not explained by a closed promoter**. It also moves — upward, modestly — in **both** siCIC-DUX4 arms (+0.202/+0.155) | `Mechanistic` (chromatin) + the four prior observational datasets | **YES — method** (chromatin at the locus itself, where every prior night was expression or correlation). Still **no causal perturbation of *NLRC5* in a sarcoma model** anywhere in the record | *NLRC5*'s own promoter is repressed/silent in CIC-DUX4 samples (which would collapse this into the chromatin claim) — **did not fire, 0/7** | `EXPLORING` — **five datasets and two assays now agree on the observation, and not one of them is a *NLRC5* perturbation in a sarcoma model.** That is still the only move that would promote this row |
| **L-RC-ENPP1** | **An adenosine-generating ectoenzyme route is assembled and CD38-independent**, running *ENPP1* (tumour) → *ENTPD1* (stroma) → *NT5E* (CAF/endothelium) | **9** (2026-12-24) | **0.40**, DOWN from 0.60. Basis: **the lead's own primary claim fails. K-27-B1 FIRES — *ENPP1* is NOT round-cell-specific**: 2.761 vs **2.503** in 104 other bone/soft-tissue sarcoma lines, **p = 0.342**, 46/104 above the round-cell median, 82.2nd pan-cancer percentile. Night 8 showed it is *present* (63.8% of tumour cells, reproduced exactly tonight at 63.79%), which is all it ever showed. What survives: **K-27-F1 does not fire** — ENPP1⁺NT5E⁺ co-detection is **0.38%** of tumour cells vs **4.26%** of CAFs, so if the route runs it runs **obligately paracrine**; and **K-27-C1 refutes nothing by declaration** (0/27 lines below −0.5 gene effect; an extracellular ectoenzyme has no reason to be a monoculture dependency, and this was written as one-directional **before** the run) | `Preclinical-Cell` (DepMap expression + single-cell detection) | **YES — data** (DepMap lines vs night 8's single cells) **and direction** (run as a specificity falsification, not a confirmation) | *ENPP1* is no higher in round-cell lines than in other sarcoma lines — **FIRED** | `EXPLORING` at reduced confidence. **ENPP1 inhibitors are a REAL recruiting oncology class, verified live tonight** (`NCT06063681` SR-8541A · `NCT05978492` + `NCT07933055` TXN10128 · `NCT07175441` + `NCT06824064` RBS2418, all RECRUITING) — **band F3/F4, ZERO sarcoma trials**. ⚠ **`INZ-701` is ENPP1 *replacement* for ENPP1 deficiency — the opposite direction, non-oncology, and must never be conflated with inhibition** |
| **L-RC-ADENO-RECEIVER** | The adenosine the route generates **has a receiver** — adenosine receptors are expressed on the tumour-infiltrating immune compartment | **9** (2026-12-24) | **0.10.** Basis: **two criteria fire, and the second was built specifically to fix the first's bad threshold.** Best immune detection across all four receptors is *ADORA2A* **4.51%** (*ADORA1* 0.00%, *ADORA2B* 0.89%, *ADORA3* 2.23%), with *ADORA1*/*2B*/*3* also ≤1% in the matched blood compartments. **K-27-D2, calibrated and tested within patient**, fires too: the *ADORA2A* fraction is **LOWER in tumour than in that patient's own blood** (median **0.52% vs 1.29% = 0.40×**, inconsistent in 2/4 pairs, p = 0.875 against a stated exact floor of 0.125 at n = 4) | `Preclinical-Cell` (single-cell detection, 7 tumours, 4 with matched blood) | n/a — first night of this sub-claim | no adenosine receptor is detectable above a blood-calibrated anchor on tumour-infiltrating immune cells — **FIRED, twice** | **`KILLED` — the route has no demonstrable receiver in this cohort.** ⚠ **Honest debt: K-27-D1's 5% cut was uncalibrated against its own anchor** (ADORA2A's blood maximum is 1.25%, so 4.51% could not clear 5% whatever the biology) — the **fifth badly-specified threshold in five nights, and a new variety**. The anchor was computed first as pre-registered; the cut was then fixed without reference to it. **The kill stood anyway once re-tested properly**, which is why the row survives at all |
| **L-RC-NT5E-low** | ***NT5E*/CD73 is round-cell-LOW rather than merely absent** — which cuts AGAINST the adenosine framing, not for it | **9** (2026-12-24) | **0.85.** Basis: 0.287 vs **5.154** log2(TPM+1) in 104 other bone/soft-tissue sarcoma lines (**p = 1.1 × 10⁻⁸**), **15.8th pan-cancer percentile**, and **88/104** other-sarcoma lines above the round-cell median. Converges with night 7 (*NT5E* at floor in 18/27 lines) and night 8 (CD73 on CAFs and endothelium, not tumour) from a third direction — **a cross-lineage comparison neither of those made** | `Preclinical-Cell` (DepMap 24Q4 expression, n = 27 vs 104) | n/a — first night as its own row, though it is the **third** independent observation of the underlying fact | *NT5E* is at or above the other-sarcoma level in round-cell lines | `EXPLORING` — **unlooked-for, and it is a deflationary result for the lane's own adenosine thread.** The terminal 5′-nucleotidase step is the one the tumour compartment most clearly cannot perform. **CD73 clinical status, verified live tonight: oleclumab `NCT04262388` WITHDRAWN · dalutrafusp `NCT03954704` TERMINATED.** A2A: `NCT05886634` etrumadenant + zimberelimab in dedifferentiated liposarcoma, ACTIVE_NOT_RECRUITING |
| **L-RC-ENPP3** | ***ENPP3*, not *ENPP1*, is the round-cell-selective ectoenzyme — and it has a clinical handle** | **9** (2026-12-24) | **0.70.** Basis: **it is the gene *ENPP1* was claimed to be, on both axes that *ENPP1* failed.** Single cells: **29.64%** of tumour cells vs a maximum of **2.13%** in any other annotated compartment (K-27-G1 does not fire). Cell lines: **2.310 vs 0.091** in 104 other sarcoma lines, **p = 3.2 × 10⁻⁹**, **104/104 below the round-cell median**, **96.2nd pan-cancer percentile** (K-27-G2 does not fire). Two data types, two resolutions, same direction — **but one night**, and **ADR-0029 applies in full**: all three CIC-DUX4 lines read **0.000** against an Ewing median of 2.888, so **as computed this is an EWING / P1 claim** | `Preclinical-Cell` (single-cell detection + DepMap expression) | n/a — first night of the lead, and **unanticipated** (*ENPP3* was carried as a family control for *ENPP1*) | *ENPP3* is no more tumour-restricted, or no more round-cell-selective, than *ENPP1* — **neither fired** | `EXPLORING` — **the strongest new positive of the night, and it is driver-branch-restricted.** **Verified live tonight: `NCT06178614` JNJ-87890387, confirmed from the official title as "an Ectonucleotide Pyrophosphatase/Phosphodiesterase Family Member 3 (ENPP3) x CD3 Bispecific Antibody", phase 1, advanced solid tumours, RECRUITING, last update 2026-12-18**; also `NCT07564232` LNK001 in ccRCC, RECRUITING. **No sarcoma study.** Band F3. **A second night must put the target on the CIC-DUX4 branch or confirm it is Ewing-only** |
| **L-RC-PARP-TOP1** | **PARP and TOP1 inhibitors are the most round-cell-selective compound classes in GDSC** | **9** (2026-12-24) | **0.72**, essentially unchanged from 0.70, and **for different reasons than the number suggests.** The ranking is **reproduced in direction and rank order** and the method control passes emphatically — **7 index hits** (GDSC2 irinotecan rho **−0.4961**, p = 5.1 × 10⁻⁴⁵; SN-38 −0.4096; talazoparib −0.4037) against **0/8 negative controls**, with MEK inhibitors correlating **positively** (+0.126 to +0.176) and nutlin-3a flat. ⚠ **But K-28-A0, the merge-adequacy gate, FAILS: night 8's selectivity magnitudes do not reproduce** under an independent reimplementation (GDSC1 talazoparib **−1.5135** vs −1.893; GDSC2 −1.4798 vs −1.500; GDSC1 olaparib −1.1837 vs −1.310; GDSC2 −1.3942 vs −1.468) — same sign, same order, **none within the 0.02 bar** | `Preclinical-Cell` (GDSC 8.5 dose response) | **YES — method** (an independent reimplementation rather than a re-run) **and direction** (run to test mediation, i.e. to break the lead). Same underlying data, which is the axis that did **not** change | the PARP/TOP1 ranking does not reproduce, or the negative-control classes correlate as strongly — **neither fired** | `EXPLORING`. **Consequences of the A0 failure applied rather than noted: nothing here is presented as replicating night 8's figures, and night 8's quoted deltas should be read as implementation-specific.** The *SLFN11* median mismatch **is** explained (6.51 over 27 lines with expression vs 6.4578 over the 11 that also carry a Sanger model ID); **the selectivity mismatch is NOT**, and most likely sits in the general-sensitivity term. **Perishable, verified live tonight: PARP+TOP1 in Ewing is actively recruiting** — `NCT04901702` (Onivyde + talazoparib/temozolomide, ph1/2) and `NCT06827717` (irinotecan liposome + temozolomide + fluzoparib, recurrent Ewing, ph2). **`PARP AND CIC-rearranged sarcoma` returns 0 rows** |
| **L-RC-SLFN11-MED** | The PARP/TOP1 selectivity is **MEDIATED by *SLFN11*** | **9** (2026-12-24) | **0.25 for full mediation; ~0.70 that the partial version is right.** Basis: **K-28-D1 does NOT fire.** Adding *SLFN11* to the model leaves a median **75.4%** of the lineage coefficient standing; only **2/8** assays reach the 80% mediation bar; and the adjusted lineage term stays significant in **7/8** (GDSC1 SN-38 is the lone exception — 38.5% retained, adjusted p = 0.134). So the selectivity is **mostly lineage, partly *SLFN11*** | `Preclinical-Cell` (regression on GDSC × DepMap, n = 11 round-cell lines with both) | n/a — first night of this sub-claim | the lineage term collapses once *SLFN11* is in the model — **did not fire** | **`KILLED` as a FULL-mediation claim; the partial reading survives and is now the lane's position.** ⚠ **K-28-C1's line-by-line test fires but is uninterpretable and was disclosed as underpowered-by-construction BEFORE the run** — only 2/10 arm compounds reach n ≥ 8, and at n = 12 rho = −0.25 gives p = 0.433. A criterion known to be unable to decide anything is not evidence either way |
| **L-NAD-feed-naprt-cic** | **The CIC-DUX4 branch is pharmacologically distinct from the Ewing branch, in the direction OPPOSITE to the one its *NAPRT* status predicts** | **9** (2026-12-24) | **still no single confidence — this is a registered TENSION, and tonight it got WIDER rather than narrower, which is informative.** Night 8 registered the prediction (*NAPRT*-low CIC-DUX4 lines should be **more** NAMPT-inhibitor-sensitive; TE441T is the **least** sensitive). Tonight **K-28-E1's independently registered prediction came true 5/5 in a different drug class**: TE441T is less sensitive than the Ewing median for talazoparib (+1.252 vs −1.388), olaparib (+3.288 vs +1.782), niraparib (+2.796 vs +1.632), irinotecan (+0.880 vs −0.320) and SN-38 (−4.419 vs −6.249). **It is not an artefact: K-28-E3 does not fire** — TE441T is **not** globally resistant (general-sensitivity **48.1st** and **36.4th** percentile of ~970 lines) — **and K-28-E2 does not fire**, the resistance surviving residualisation 5/5. **K-28-E4 does not fire either, and it cuts the other way**: TE441T is **more** sensitive than the median of ~294 other *SLFN11*-null lines in 5/5, i.e. an **intermediate** position — exactly what D1's partial-mediation model predicts, reached from a different direction | `Preclinical-Cell` (GDSC 8.5, **n = 1 CIC-DUX4 line**) | **YES — direction and drug class.** Night 8 was NAMPT inhibition from expression; tonight is PARP/TOP1 from pharmacology, with three confound controls written in advance | the apparent CIC-DUX4 resistance is global drug resistance, or does not survive residualisation, or matches generic *SLFN11*-null behaviour — **none fired** | `EXPLORING`. ⚠ **The hard bound, stated every time this row is quoted: only ONE CIC-DUX4 line carries GDSC pharmacology at all (TE441T, GDSC2 only).** Three criteria agreeing on one cell line is **one cell line**. This is the same branch split as `L-RC-BRANCH-SPLIT`, arriving from pharmacology instead of expression |
| **L-V4-FHV1** | **FH-V.1 — *SLFN11* predicts sensitivity to ALKYLATORS**, the class that actually worked in this phenotype | **9** (2026-12-24) | **still no confidence assignable on the alkylator claim — but the stall is now PARTIAL rather than total.** **K-28-F1 FIRES: 6/10 alkylator assays are inadequate**, and **cyclophosphamide reproduces night 4's control exactly** (97.4% of lines above the top dose) — it cannot act in a plate. **New tonight, and it changes what "blocked" means here: mitomycin-C (median AUC 0.3933, selectivity −0.4711) and cisplatin (0.9114/0.9389, selectivity −0.5973/−0.8413) ARE adequate AND round-cell-selective.** Neither is the regimen's alkylator, and **ifosfamide is absent from GDSC entirely** | — (no tier on the alkylator claim: no claim made) | **YES — method.** Night 4 asked whether alkylators are screenable and stopped at "no"; tonight asked **which** crosslinkers are screenable and found two | no alkylator association **while the assays have adequate dynamic range** — the adequacy condition fails for 6/10 agents, **and now passes for 2** | **`STALLED` for the SEVENTH night on the regimen's own alkylators**, blocked on **PRISM Repurposing** (melphalan / bendamustine / carmustine), which `depmap.org` serves only behind JS bot verification. **Sources searched (ADR-0026): GDSC 8.5 — all 10 alkylating/crosslinking agents enumerated, 6 inadequate, 2 adequate, ifosfamide absent. Not searched: PRISM (blocked), CTRP, NCI-60, published PDX pharmacology.** ⚠ **The DNA-crosslinker class is not uniformly unscreenable — the regimen's members are. Do not restate the stall as "alkylators cannot be screened"** |

| **L-RC-ENPP3** | ***ENPP3* is the EWING-branch ectoenzyme** — night 9 opened it as "the round-cell-selective ectoenzyme"; that wording is now wrong | **10** (2026-12-25) | **SPLIT, and the register must carry both halves separately.** **(a) *ENPP3* is Ewing-selective: 0.80, up from 0.70.** Basis: a **fourth and fifth data type** — GSE165032, 4 CIC-DUX4 vs 4 Ewing patient-derived models through **one RNA-seq pipeline**, Ewing median **124.61 CPM** (4/4 ≥ 1 CPM); and GSE34800, **4 EWS-FLI1 PRIMARY tumours on a second platform**, 9.401, 4/4 above floor with the probe demonstrably alive (range 6.959). **(b) It transfers to the CIC-DUX4 (D1) branch: 0.05.** **K-29-B1 FIRES** — CIC-DUX4 reads **0.278 / 0.000 / 0.184 / 0.309 CPM, 0/4 ≥ 1 CPM**, log₂FC **−6.673**; and **K-29-B2, the pre-registered REVERSAL, does NOT fire**, so night 9's three DepMap lines were not unrepresentative. A **third provider** agrees: GSE328405's Kitra-SRS CIC::DUX4 line reads **0.000 / 0.000 CPM** untreated with housekeeping normal. **K-29-C1 does not fire** — the Ewing anchor holds, so the lead loses its branch and not its base | (a) `Preclinical-Cell` (single-cell + DepMap + patient-derived RNA-seq + primary-tumour array) · (b) `Preclinical-Cell` | **YES — data** (two series never used in this repo, plus a second array platform) **and direction** (run as a falsification of the branch transfer, with the prediction written down first) | *ENPP3* is no more tumour-restricted or round-cell-selective than *ENPP1* (night 9) — did not fire; **plus tonight's K-29-B1, which did** | **(a) `CORROBORATED` as an EWING / P1 claim — 2 independent nights. (b) `KILLED` on the D1 branch.** **Eight CIC-DUX4 samples, three providers, all at or indistinguishable from zero.** ⚠ **The row's night-9 wording "round-cell-selective" must not be quoted again; write "Ewing-selective".** ⚠ **GSE34800 shows BCOR-CCNB3 primary tumours are *ENPP3*-low too (2.981 vs floor 2.212)** — so it is Ewing-restricted *within* the round-cell family, across two non-Ewing entities. **Perishable, re-verified live 2026-12-25: `NCT06178614` (JNJ-87890387, ENPP3×CD3 bispecific) RECRUITING, last update 2026-12-18; `NCT07564232` (LNK001, ccRCC) RECRUITING, last update 2026-10-09. Still ZERO sarcoma studies. Band F3** — and tonight moves the target **away** from the branch carrying one of the two joint-highest driver posteriors |
| **L-RC-ADENO-D1** | **The whole adenosine-generating ectoenzyme route is suppressed on the CIC-DUX4 branch in PRIMARY TUMOURS** — a deflationary convergence for this lane's own adenosine thread | **10** (2026-12-25) | **0.85** that the route is transcriptionally absent on the D1 branch; **no confidence offered about adenosine itself, which was never measured.** Basis: GSE60740, **14 CIC-DUX4 primary tumours vs 7 EWSR1-NFATc2 primary tumours** — *ENPP1* Δ **−5.912** and *ENTPD1* Δ **−3.607**, both at **Cliff's δ = −1.00 (complete separation), p = 2.0 × 10⁻⁵**; *NT5E* Δ **−3.225** (δ −0.92, p = 2.1 × 10⁻⁴). GSE165032 agrees from a different assay and comparator (*ENPP1* log₂FC −5.004). **The housekeeping control passed in both** (max \|Δ\| 0.793; max \|log₂FC\| 0.642), so this is not a depth artefact | `Mechanistic` (primary human tumour expression, observational) + `Preclinical-Cell` | n/a — first night of this row, and **unanticipated**: the panel was carried to answer the *ENPP3* question | the ectoenzyme route is at or above comparator level in CIC-DUX4 primary tumours | `EXPLORING` — **and it is the third independent deflation of the adenosine thread**, after `L-RC-ADENO-RECEIVER` (`KILLED`, night 9) and `L-RC-NT5E-low` (night 9). ⚠ **One gene moves the OTHER way: *ADORA2B*, a receptor, is HIGHER on the CIC-DUX4 branch** (+1.475, δ +0.73, p = 5.6 × 10⁻³ in primary tumours; +0.656 in GSE165032). **Logged as an observation, NOT a lead — a receptor with no local source is not an axis, and no adenosine was measured anywhere.** ⚠ Bulk assays cannot assign a transcript to a compartment |
| **L-RC-ENPP1** | An adenosine-generating ectoenzyme route is assembled and CD38-independent, running *ENPP1* → *ENTPD1* → *NT5E* | **10** (2026-12-25) | **0.30**, down from 0.40. Basis: the route's first enzyme is **absent on the D1 branch in primary human tissue** — *ENPP1* 2.514 vs 8.426 in EWSR1-NFATc2, **Cliff's δ −1.00**, 14 vs 7 primary tumours; and log₂FC **−5.004** in GSE165032's patient-derived models. Night 9 removed the row's specificity claim; tonight removes its applicability to the branch that matters most here | `Preclinical-Cell` / `Mechanistic` | **YES — data** (primary tumours and patient-derived RNA-seq, vs night 9's DepMap lines and night 8's single cells) **and direction** | *ENPP1* is no higher in round-cell lines than other sarcoma lines — fired on night 9; **the branch-applicability question is new tonight** | `EXPLORING` at further reduced confidence. **Night 8 established presence, night 9 removed selectivity, night 10 removes the D1 branch. What is left is "ENPP1 is present on Ewing tumour cells", which is where it started.** ENPP1-inhibitor status re-verified live 2026-12-25: `NCT06063681` (SR-8541A) **RECRUITING**, last update 2025-06-08. ⚠ `INZ-701` is ENPP1 **replacement**, the opposite direction — never conflate |
| **L-D1-MHCI** | **The CIC-DUX4 (D1) branch is MHC-I-low across the whole presentation module** | **10** (2026-12-25) | **0.90**, up from 0.85. Basis: **a third cohort, a different assay and — the axis that had never moved — a DIFFERENT COMPARATOR.** Night 5 measured it on an array against EWSR1-NFATc2; tonight is RNA-seq against **Ewing**, in GSE165032's one-pipeline cohort. **K-29-D1 does not fire: 10/10 module genes are lower in CIC-DUX4** — *HLA-A* log₂FC **−3.809**, *B2M* **−3.015**, *PSMB9* −2.692, *HLA-B* −2.554, *TAP1* −2.478, *HLA-C* −2.453, *PSMB8* −2.190, *HLA-E* −0.995. Entity control passed first (*ETV4* 1410 vs 0.20 CPM) and housekeeping did not separate | `Preclinical-Cell` (patient-derived model RNA-seq) + `Mechanistic` | **YES — data, assay AND comparator.** The comparator change is the one that matters: the night-5 result could have been a property of EWSR1-NFATc2 being high rather than CIC-DUX4 being low | class-I and the presentation machinery are at or above comparator level in CIC-DUX4 material — **did not fire against either comparator** | **`CORROBORATED`** — 2 independent nights, same direction, rising confidence. **Not `OWNER-READY`**: needs a third. ⚠ **Both branches here are patient-derived MODELS, and *B2M* is expressed by every cell type — a 10-fold bulk difference deserves the composition caveat.** ⚠ No protein, no surface peptide–MHC |
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **10** (2026-12-25) | **0.70**, **DOWN from 0.80 — the first night this node has moved backwards, and one specific sub-claim is what fell.** Basis: in GSE165032, **against a Ewing comparator *NLRC5* is FLAT** (19.89 vs 21.02 CPM, log₂FC **−0.075, p = 1.000**) while *HLA-A* (−3.809), *B2M* (−3.015), *TAP1* (−2.478), *PSMB8* (−2.190) and *PSMB9* (−2.692) are all strongly down. Night 5 found *NLRC5* **−1.96** against EWSR1-NFATc2. **Both can be true, and the economical reading is that Ewing is itself *NLRC5*-low** — which night 8 independently observed (detected in 3.1% of tumour cells, lowest of the whole module, GSE277083) | `Preclinical-Cell` | **YES — data and comparator**, and it **disconfirms** rather than confirms | *NLRC5* is not required for the *TAP1*/*PSMB9* arm — **still never tested; the knockdown has never been run in a sarcoma model** | `EXPLORING`, down-rated. **The correction to carry: "*NLRC5* is the most suppressed presentation node" is a claim RELATIVE TO A NON-EWING COMPARATOR. Against Ewing it is not suppressed at all.** The absolute-level observation survives; one of the comparisons the row has been quoting does not. ⚠ The IB120 knockdown direction (*NLRC5* +2.605) is **the same data Sim 19 already reported and is NOT a new night** |
| **L-RC-SELECTIVITY-ESTIMATOR** | **The lane's round-cell drug-selectivity magnitudes depend on an UNDECLARED estimator choice — and night 8's figures are reproducible once it is declared** | **10** (2026-12-25) | **0.95** that the reconciliation is right; this is a **methodology constraint, not a biological lead.** Basis: an 8-cell factorial on identical cached inputs. **K-30-B1 does NOT fire** — `median` general-sensitivity + `median` group contrast reproduces **all four** of night 8's quoted deltas (**−1.8851 / −1.4980 / −1.3078 / −1.4650** vs −1.893 / −1.500 / −1.310 / −1.468, max error **0.008**), while Sim 28's `mean`/`mean` gives −1.5135 / −1.4798 / −1.1837 / −1.3942. **K-30-A0 passed first**, reproducing both *SLFN11* medians night 9 reconciled (6.4835 over 27 lines; **6.4578** over the 11 with a Sanger ID, exact). Dropping NaN rows is **immaterial** — all eight cells agree in pairs | — (no tier: no biological claim) | **YES — method** (a factorial over estimator choices, which neither night 8 nor night 9 ran) | no combination reproduces night 8 → the gap is not an estimator choice and night 8's figures must be **RETRACTED** — **did not fire** | `EXPLORING` as a constraint. **The correction to night 9's own consequence: night 8's deltas are NOT unstable and must not be retracted — they are reproducible to four significant figures under the estimator night 8 used.** Neither night was wrong; **neither night wrote down which summary it had chosen.** Written up as **ADR-0030**. ⚠ **Only the four deltas K-28-A0 named were re-audited. Other GDSC-derived numbers in the NAD and PARP/TOP1 lanes were NOT, and may carry the same ambiguity** |
| **L-RC-PARP-TOP1** | **PARP and TOP1 inhibitors are the most round-cell-selective compound classes in GDSC** | **10** (2026-12-25) | **0.75**, up from 0.72 — and the reason is that the **class-level** claim is now shown to be estimator-robust while the **compound-level** one is not. Basis: the full 375/286-compound scan recomputed under **all eight** estimators. **Talazoparib is rank 1 in both arms under every one**; GDSC2's top three are talazoparib, olaparib, niraparib under every one; daporinad stays in the top two deciles behind them. **But K-30-C1 FIRES**: GDSC1's top-5 membership rotates across seven compounds, GDSC2's slots 4–5 swap **Linsitinib ↔ Irinotecan** with the contrast statistic, and daporinad's GDSC1 decile moves 1 → 2 | `Preclinical-Cell` (GDSC 8.5, 2 arms) | **YES — method** (estimator factorial). Same underlying data, which is the axis that did **not** change | the ranking does not reproduce, or the negative-control classes correlate as strongly (nights 8–9) — neither fired; **plus tonight's K-30-C1, which did, at the compound level** | `EXPLORING`. **Two corrections to carry.** (1) **Write the row as a CLASS claim.** The named compound list *"talazoparib, olaparib, niraparib, irinotecan and SN-38"* is estimator-dependent below rank three — **irinotecan enters GDSC2's top five only under the `mean` contrast.** (2) **Night 8's magnitudes are reproducible** (see `L-RC-SELECTIVITY-ESTIMATOR`); the night-9 label "implementation-specific" should be read as "estimator-specific", not "unstable". ⚠ **Noted, not opened as a lead: `SB52334` (ALK5/TGF-βRI) sits in GDSC1's top five under all eight estimators and has never been mentioned in this lane — it is ABSENT FROM GDSC2 ENTIRELY, as are `PARP_9482` and `PARP_0108`, so it cannot meet the two-arm replication requirement that makes this row worth anything.** **Perishable, re-verified live 2026-12-25: `NCT04901702` RECRUITING (last update 2026-05-19) · `NCT06827717` RECRUITING (2025-05-31) · NEW TONIGHT — `NCT07830667`, CBX-12 (pH-low-insertion-peptide–exatecan, a TOP1 payload) in relapsed/refractory paediatric solid tumours INCLUDING recurrent and refractory Ewing sarcoma, with "effect of tumor expression of SLFN11 and/or CAIX on CBX-12 activity" as a PRE-SPECIFIED outcome — `NOT_YET_RECRUITING`, last update 2026-09-22. This is the first protocol in this lane's record that puts *SLFN11* and Ewing sarcoma in one trial.** Also `NCT03880019` (olaparib + temozolomide, uterine leiomyosarcoma, *SLFN11* IHC pre-specified) `ACTIVE_NOT_RECRUITING`, last update 2026-12-01 — **P2, a different sarcoma lineage** |
| **L-V4-FHV1** | **FH-V.1 — *SLFN11* predicts sensitivity to ALKYLATORS**, the class that actually worked in this phenotype | **10** (2026-12-25) | **SPLIT after seven nights of "no confidence assignable", and all three halves must travel together.** **(a) *SLFN11* predicts sensitivity to DIRECTLY-ACTING alkylators: 0.70.** **K-31-B1 does NOT fire** — NCI-60/CellMiner v2.16, **18/21 (86%)** FDA-approved/clinical `AlkAg` agents carry a positive Spearman rho, class median **+0.2954** against a pre-registered negative-control band of **[−0.1265, −0.1171]** (TUBB, HDAC). **K-31-A0 passed FIRST and emphatically: TOP1 median +0.6027** (camptothecin +0.682, topotecan +0.672, SN-38 +0.659, irinotecan +0.614); vincristine correctly null at −0.074. **Two of the three PRISM-blocked agents now have an answer: melphalan +0.5942 (p = 5.6 × 10⁻⁷) and bendamustine +0.4283 (p = 1.1 × 10⁻³). The third, carmustine, reads +0.2248 at p = 0.084 — no detectable association.** **(b) The transfer is as strong as the classes *SLFN11* is established for: 0.10.** Class medians **TOP1 +0.6027 > platinum +0.5123 > TOP2 +0.3846 > AlkAg-direct +0.2954 ≫ negatives −0.12**. `K-31-B2` does not fire, but the ordering is the result. **K-31-C1 does not fire** — not circular; the median moves only +0.2954 → +0.3201 with platinums put back. **(c) Ifosfamide specifically: still NO CONFIDENCE ASSIGNABLE.** | (a) `Preclinical-Cell` (60-line pharmacogenomics) · (b) `Preclinical-Cell` · (c) — (no tier: no claim) | **YES — data** (NCI-60/CellMiner, never used in this repo; it is the one public resource that screens **ifosfamide** at all) **and method** (gene–drug rank correlation across 60 lines rather than lineage-selectivity contrast). ⚠ **NOT independent on SOURCE, disclosed BEFORE the run: CellMiner/NCI-60 is the Pommier laboratory's own resource and this repo's whole *SLFN11* spine descends from that laboratory (night 1's finding).** | no alkylator association **while the assays have adequate dynamic range** — the adequacy condition **passed for the first time in seven nights**, and the criterion **did not fire** | **(a) `EXPLORING` — night 1 with an actual confidence. (b) `EXPLORING`, low. (c) `STALLED`, and the BLOCK IS RE-CHARACTERISED.** ⚠ **K-31-A1, the prodrug guard, FIRES for ifosfamide** (+0.3449, p = 0.0132 — *the directly-acting class magnitude*), **and the consequence is applied, not noted.** The reason it is principled rather than rule-following: **cyclophosphamide, identical oxazaphosphorine chemistry and the same hepatic CYP activation requirement, reads +0.0268, p = 0.858 — correctly null.** Two drugs that both fail to alkylate in a plate cannot differ by 0.32 in rho on the strength of their alkylation. ⚠ **HARD BOUND: NCI-60 contains NO round-cell line and no sarcoma line of any kind. This is a pan-cancer gene–drug association, P3/P4, and cannot be written as anything else.** ⚠ **Not residualised for per-line general drug sensitivity** the way Sims 25/28/30 were for GDSC — the single most valuable addition a second night could make. **Sources searched (ADR-0026): CellMiner/NCI-60 used; CTRP via `ctd2-data.nci.nih.gov/Public/Broad/CTRPv2.0_2015_ctd2_ExpandedDataset/` searched 2026-12-25 and now serves a JavaScript SPA rather than a directory listing — a NAMED BLOCK; PRISM still JS-bot-gated, SEVENTH night. Not searched: NCI-ALMANAC, published PDX pharmacology.** ⚠ **The ifosfamide stall is NOT a search failure and will not be fixed by searching harder — no plate can activate ifosfamide. It needs a system with hepatic metabolism. Same category as night 8's verified absence of CIC-DUX4 repressive-mark chromatin: stop listing repositories for it.** |
| **L-RC-ALKYLATOR-CROSSLINK** | **FH-N10.1 — *SLFN11* sensitisation within the alkylating class tracks INTERSTRAND-CROSSLINKING capacity, not alkylation per se** | **10** (2026-12-25) | **0.30 that the partition is real.** Basis, and it is **POST-HOC and labelled so**: the `AlkAg` class is clearly not homogeneous. Top of the table is bifunctional crosslinkers — uracil mustard **+0.675**, thiotepa +0.657, chlorambucil +0.656, melphalan +0.594, mitomycin +0.446, bendamustine +0.428. Bottom is nitrosoureas and monofunctional methylators, all non-significant — carmustine +0.225 (p = 0.084), lomustine +0.212 (0.107), dacarbazine +0.128 (0.328), streptozocin +0.264 (0.067), procarbazine +0.284 (0.053). Mechanistically consistent: *SLFN11* acts at stalled replication forks, and interstrand crosslinks block forks while O⁶-methylguanine runs through MGMT/MMR | `Mechanistic` / `Theoretical` (the partition) | n/a — first night, **post-hoc, NOT pre-registered** | **the falsifier, stated now:** partition the alkylators by functionality **before** looking at the rhos in an independent compound-activity resource; if monofunctional methylators show the same association as bifunctional crosslinkers, or if MGMT status explains more variance than functionality does, the hypothesis is dead | `EXPLORING`, forward lane only. ⚠ **It has a counter-example inside its own table: mechlorethamine is bifunctional and reads only +0.2707.** (It is also the most hydrolytically unstable agent in the table — recorded as an excuse, not an explanation.) ⚠ **No multiple-testing correction across the 21 agents, and none was pre-registered.** ⚠ Held at 0.30 precisely because it is the kind of pattern a post-hoc eye finds whether or not it is there |
| **L-NAD-feed-naprt-cic** | **The CIC-DUX4 branch is pharmacologically distinct from the Ewing branch, in the direction OPPOSITE to the one its *NAPRT* status predicts** | **10** (2026-12-25) | **still no single confidence — and the tension is now ESTIMATOR-ROBUST.** Basis: **K-30-D1 does not fire.** TE441T is less sensitive than the Ewing reference in **5/5** compounds under **all eight** estimator combinations, so night 9's K-28-E1 result does not depend on how the summary was taken | `Preclinical-Cell` | **YES — method** (estimator factorial). Same data and same line | the apparent CIC-DUX4 resistance is an estimator artefact — **did not fire** | `EXPLORING`. ⚠ **The bound stands verbatim and is not weakened by this: only ONE CIC-DUX4 line carries GDSC pharmacology at all (TE441T, GDSC2 only). Three criteria agreeing on one cell line is one cell line — and now eight estimators agreeing on one cell line is still one cell line.** |

| Lead | Claim | Night | Confidence + basis | Tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-RC-ADENO-D1** | **The whole adenosine-generating ectoenzyme route is suppressed on the CIC-DUX4 branch** — night 10's wording | **11** (2026-12-25) | **SPLIT, and the split is the result. (a) *ENPP1* is suppressed on the D1 branch: 0.90, up from 0.85** — GSE165032, 4 CIC-DUX4 vs 4 **Ewing** patient-derived models, log₂FC **−5.050**, **Cliff's δ −1.000, p = 0.0286** (the attainable floor at 4v4), **STRONGLY SUPPRESSED** under the pre-declared three-way classifier. **(b) *ENTPD1* and *NT5E* are NOT: 0.15. K-32-B1 FIRES on both.** Against a Ewing comparator *ENTPD1* reads **−1.405, δ −0.375, p = 0.486** and *NT5E* **−0.915, δ −0.375, p = 0.486** — **NOT SUPPRESSED**. Night 10's δ = −1.00 for both was measured against **EWSR1-NFATc2**, and **K-32-B2, the pre-registered reversal, does NOT fire**, so this is not an artefact of the new cohort | `Preclinical-Cell` (patient-derived model RNA-seq) + `Mechanistic` | **YES — comparator** (Ewing, the one axis night 10 did not have) **and direction** (run as a falsification of night 10's own wording, prediction written first) | the route is at or above comparator level in CIC-DUX4 material — **FIRED for *ENTPD1* and *NT5E*, did not fire for *ENPP1*** | **(a) `CORROBORATED` — 2 independent nights, two comparators. (b) `KILLED` as a D1-branch claim.** ⚠ **The wording "the whole adenosine-generating route is suppressed" is now wrong and must not be quoted. Two of its four enzymes do not separate from Ewing at all.** ⚠ **Leg B's housekeeping gate FAILED on *TBP* (δ +0.918, p = 2.1 × 10⁻⁴)** — see the night-11 status note on ADD-2; the leg is reported, not discarded, and not used alone. ⚠ **DepMap disagrees with tissue on *ENTPD1*** (δ −1.000 across 3 CIC-DUX4 vs 24 Ewing lines, Sim 32 Part E) — **lines and tissue give opposite answers for the same gene and the disagreement is reported, not resolved** |
| **L-RC-ENPP1** | An adenosine-generating ectoenzyme route is assembled and CD38-independent, running *ENPP1* → *ENTPD1* → *NT5E* | **11** (2026-12-25) | **0.25**, down from 0.30. Basis: the branch absence that night 10 established against EWSR1-NFATc2 **reproduces against Ewing** — log₂FC **−5.050**, δ **−1.000** (GSE165032) — and DepMap agrees (δ −0.917, 3 CIC-DUX4 vs 24 Ewing lines). Nothing tonight supports **assembly**, which is what this row actually claims; what keeps moving is the branch exclusion | `Preclinical-Cell` / `Mechanistic` | **YES — comparator** | *ENPP1* is no higher in round-cell lines than other sarcoma lines — fired night 9; the branch question re-asked tonight against a second comparator | `EXPLORING` at further reduced confidence. **Four nights have each removed one of this row's claims and none has added one.** Sim 34's arm A is a **fifth** CIC-DUX4 cohort with *ENPP1* at the detection floor (0.540 FPKM untreated) |
| **L-RC-ENPP3** | ***ENPP3* is the EWING-branch ectoenzyme** | **11** (2026-12-25) | **(a) Ewing-selective: 0.85, up from 0.80 — and the increase is small for a reason given below.** Basis: **K-32-D1 FIRES** — GSE34800, **4 EWS-FLI1 vs 10 BCOR-CCNB3 primary tumours**, Δ **+6.420**, **δ +0.950, p = 0.004**, **STRONGLY ELEVATED**; and in a **new provider**, GSE245914's **3 Ewing PDX vs 3 DSRCT PDX**, +2.414 (direction only — the exact two-sided MW floor at 3v3 is **0.1**, so no strong verdict is reachable there by construction). **(b) D1-branch transfer: 0.05, unchanged (`KILLED` night 10)** — Sim 34's arm A adds a **fifth** CIC-DUX4 cohort reading **0.000 FPKM** untreated | `Preclinical-Cell` (primary-tumour array + PDX RNA-seq) | **PARTLY — entity and comparator** (BCOR-CCNB3 as an active comparator rather than a floor check; DSRCT, a new entity, from a provider new to this repo). ⚠ **NOT independent on data for the GSE34800 half: night 10 used the same series.** The only genuinely new data tonight is GSE245914, and there the result is direction-only | *ENPP3* is no more Ewing-selective than *ENPP1* — did not fire | **`CORROBORATED` and DELIBERATELY NOT PROMOTED.** Three nights have now looked at this, but night 11's strongest leg re-uses night 10's series, so **this is not three independent nights and must not be counted as one.** A genuine third night needs a Ewing-vs-other-entity contrast in a series neither night 10 nor night 11 touched. Trial status **not re-verified tonight** — night 10's live check (2026-12-25) is same-day and stands; it is perishable from tomorrow |
| **L-RC-ADENO-RECEPTOR-OBS** | Night 10's observation that ***ADORA2B* is higher on the CIC-DUX4 branch** | **11** (2026-12-25) | **0.15 — it does not replicate against a Ewing comparator.** Basis: *ADORA2B* reads **+0.725, δ +0.500, p = 0.343 — NOT elevated** in GSE165032, and **EQUIVOCAL** (δ +0.735) against EWSR1-NFATc2 under tonight's declared classifier, where night 10 read it as a separation. The gene that *does* separate against Ewing is a different one — ***ADORA2A* +0.739, δ +1.000, p = 0.0286** | `Preclinical-Cell` | **YES — comparator and direction** | the receptor difference does not hold against a second comparator — **it does not** | **`KILLED` as the night-10 *ADORA2B* observation.** ⚠ **And no new lead is opened for *ADORA2A*:** Sim 32 Part F reads the opposite way in a CIC::DUX4 line (*ADORA2A* **0.000 CPM**, *ADORA2B* **5.741/7.637**), so the two assays contradict each other on which receptor is present. **A receptor with no local source and no adenosine measurement is not an axis** — night 10's own caution, applied to tonight's finding rather than only to night 10's |
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **11** (2026-12-25) | **0.60, DOWN from 0.70 — the second consecutive backwards night, and the absolute-level claim is what is failing now.** Basis, three results in two sims: (1) **a fifth comparator in which it does not separate** — GSE34800, EWS-FLI1 vs BCOR-CCNB3 primary tumours, **δ −0.100, p = 0.839, flat**, while *B2M* (δ +0.950) and *TAP1* (δ +1.000) separate strongly in the same samples. (2) **K-34-E1 FIRES**: in the six DMSO samples of **CIC01 and CIC02** — two CIC-rearranged lines new to this repository — *NLRC5* is **third**-lowest, not lowest (*PSMB9* **0.749** < *PSMB8* **1.360** < *NLRC5* **2.483** CPM). (3) **K-34-C1 FIRES, weakly**: under iP300w *NLRC5* is the **only** module member to fall (−0.488) while the module median rises +0.2895 — but at **1.092 → 0.492 FPKM**, i.e. **at and below the declared 1.0 detection floor**, so this is a weak fire and is written as one | `Preclinical-Cell` | **YES — data** (four series new to this repo across the two sims) **and direction** (all three run as falsification attempts) | *NLRC5* is not required for the *TAP1*/*PSMB9* arm — **STILL never tested. Tenth night. The knockdown has never been run in a sarcoma model** | `EXPLORING`, down-rated again. **Night 10 showed the "most suppressed node" claim was comparator-relative; night 11 shows it also fails on absolute level in two further CIC lines.** What survives is weaker than what the row has been carrying: *NLRC5* is **low** in this family, not **lowest**, and it is **not** what moves first when the driver program is suppressed. ⚠ Priority 5 asked for a *NLRC5* perturbation in a sarcoma model; **searched and not found — see `sims/34-.../RESULTS.md` §7 for which sources were searched and which were not (ADR-0026). The hypothesis is NOT retired: tonight added falsifying observations, not a functional test** |
| **L-D1-MHCI-chromatin** | On the **CIC-DUX4** branch, class-I suppression is **transactivator-level, not chromatin-level** (FH-N6.1) | **11** (2026-12-25) | **0.55, UNCHANGED — and the unchanged number is the honest report of what tonight could and could not do.** Night 10 set the priority: *the third night must change the PROVIDER*. Three series new to this repository were run (**GSE165729**, **GSE291596**, **GSE279467**) and **none is GSE248040/GSE248117**. The provider axis moved; **the assay could not** — all three are expression series with **no chromatin data**, so the row's actual premise (*HLA-B*'s promoter competent, *NLRC5*'s promoter open) was **not tested tonight**. What was tested is its forward *prediction*: **the module release holds** (K-34-B1 does not fire, +0.2895) and **its mediation leg fails** (K-34-C1 fires) | `Mechanistic` (chromatin — from the prior two nights, not tonight) | **YES on provider — and it does not count toward this row**, because the proposition tonight tested is the causal one (`L-D1-CAUSAL`), not the chromatin one | *HLA-B* least-active on active-mark assays, or *NLRC5*'s own promoter silent — **neither fired on nights 6 or 9; neither was testable tonight** | **`CORROBORATED`, explicitly NOT promoted.** ⚠ **This row may be structurally un-promotable on current public data.** A third night needs CIC-DUX4 chromatin outside GSE248040/GSE248117, and **night 8 verified that does not exist** — so the gate this row faces is not "search harder", it is **the data does not exist yet**, the same category as the ifosfamide stall. Say that rather than manufacturing a third night |
| **L-D1-CAUSAL** | **Removing CIC-DUX4 activity releases the MHC-I presentation module** | **11** (2026-12-25) | **0.45, up from 0.20 — and this PARTIALLY REVERSES night 9's kill.** Basis: GSE165729, **0.3 µM iP300w** (p300/CBP inhibitor) in a CIC-DUX4 model. **K-34-A0's action control passes 5/5** — *ETV4* **655.7 → 4.1 FPKM (−7.023 log₂)**, *ETV5* −2.854, *SPRY4* −2.950, *DUSP6* −2.048, *CCND2* −1.833. **K-34-B1 does NOT fire**: the class-I module median rises **+0.2895**, with *B2M* **+1.371**, *PSMB9* **+1.402** and *TAP1* **+1.144**. **K-34-D1 does not fire** — neither control arm reproduces it (tagtociclib **−0.086×**, siPOLE **+0.356×** of arm A's rise). Kinetics agree with a transcriptional release: **−0.179 at 4 h → +0.290 at 24 h** | `Preclinical-Cell` (chemical perturbation, RNA, n = 3 per timepoint) | **YES on all three axes night 9 lacked — provider** (a series new to this repo), **method** (RNA vs H3K27ac) **and modality** (a chemical epigenetic inhibitor vs siRNA) | presentation module does not rise when driver activity is removed — **fired on night 9, did NOT fire tonight** | **`EXPLORING` — RE-OPENED on the record. Night 9's `KILLED` stands as a statement about night 9's data and is kept verbatim; it is not deleted and the conflict is not smoothed.** Three cautions travel with this row and none is optional. ⚠ **(1) The rise may be compositional, not absolute.** FPKM is a within-sample unit and **four of five housekeeping genes fall > 1 log₂** (median −1.301), so "MHC-I rises" and "MHC-I is spared while everything else falls" are **not separable in this data**. ⚠ **(2) K-34-B2, the drift control, is compromised by exactly that** — with housekeeping at −1.301 it cannot fire; see ADD-3 in the night-11 status. ⚠ **(3) iP300w is not a clean fusion removal.** p300/CBP inhibition is pleiotropic; the housekeeping collapse is the proof. ⚠ **On target engagement the two nights are not equal: night 9's siRNA arms had *ETV4* going UP (+0.667/+1.350); tonight's has it at −7.023.** That is a reason to weight tonight's perturbation more heavily on engagement — not a reason to delete night 9 |
| **L-V4-FHV1** | **FH-V.1 — *SLFN11* predicts sensitivity to ALKYLATORS** | **11** (2026-12-25) | **(a) Directly-acting alkylators: 0.80, up from 0.70. The confound night 10 named as the single most valuable addition DOES NOT EXIST.** Spearman(*SLFN11*, per-line general drug sensitivity) = **−0.0073** (median estimator, p = 0.956) / **+0.0080** (mean, p = 0.952) across NCI-60. **K-33-A0 passed with the confound MEASURED BEFORE REMOVAL**, as pre-registered. Residualisation then **strengthens every class rather than attenuating it**: TOP1 +0.6027 → **+0.6515**, platinum +0.5123 → **+0.5370**, TOP2 +0.3846 → **+0.4448**, AlkAg-direct **+0.2954 → +0.3620** (mean estimator +0.3417), negative controls flat (TUBB −0.1265 → −0.1231, HDAC −0.1171 → −0.1239). **K-33-B1 does not fire** (18/21 positive, 86%). **K-33-D1 does not fire** — both estimators agree, and an OLS-residual Spearman agrees compound-by-compound. **(b) Transfer strength: 0.10, unchanged** — **K-33-C1 does not fire**: the ordering **TOP1 > platinum > TOP2 > AlkAg-direct** is preserved **exactly** under both estimators. **(c) Ifosfamide: still NO CONFIDENCE ASSIGNABLE** | (a) `Preclinical-Cell` (60-line pharmacogenomics) · (b) `Preclinical-Cell` · (c) — | **YES — method and assumption** (partial Spearman on ranks against a measured general-sensitivity covariate, plus an OLS-residual cross-check; neither was run on night 10). ⚠ **NOT independent on SOURCE, and priority 3 was NOT met: this is CellMiner/NCI-60 again, the Pommier laboratory's own resource** | no alkylator association while the assays have adequate dynamic range — did not fire; **plus tonight's residualisation leg, which also did not fire** | `EXPLORING`, raised. ⚠ **A correction night 11 owes night 10: carmustine, recorded on night 10 as "answered null" (+0.2248, p = 0.084), reads +0.3133 at p = 0.0157 after residualisation.** With the caveat that applies to both nights: **no multiple-testing correction across the 21 agents on either.** ⚠ **HARD BOUNDS, unchanged and not weakened by a better statistic: NCI-60 contains NO round-cell line and no sarcoma line of any kind — P3/P4 — and this is the same source as night 10.** **Sources searched tonight (ADR-0026): PubMed live — `SLFN11 AND melphalan` → 0 records, `SLFN11 AND bendamustine` → 0 records, so independent replication for those two cannot be found by searching harder and must be generated; `SLFN11 AND sarcoma` → 21 with abstracts; `SLFN11 AND (xenograft OR PDX OR "in vivo")` → 41. Still not searched: NCI-ALMANAC, published PDX pharmacology for melphalan/bendamustine. PRISM (JS bot gate, EIGHTH night) and CTRP (JavaScript SPA) remain NAMED BLOCKS, not absences** |
| **L-RC-ALKYLATOR-CROSSLINK** | **FH-N10.1 — *SLFN11* sensitisation within the alkylating class tracks INTERSTRAND-CROSSLINKING capacity, not alkylation per se** | **11** (2026-12-25) | **0.30, unchanged — and the basis changed in BOTH directions, which is why the number did not move.** **The falsifier night 10 pre-registered was executed tonight, and it decides nothing: K-33-E1 does not fire BY 0.0037.** *SLFN11*'s bifunctional-vs-monofunctional separation is **0.2925** and *MGMT*'s is **0.2888** — recorded as a non-result, not as a pass. **For the hypothesis:** the direction is mechanistically coherent — monofunctional agents are negative on *MGMT* (carmustine −0.2254, procarbazine −0.2221, lomustine −0.1252) and bifunctional positive (+0.07 … +0.27). **Against it:** that makes the *MGMT* and crosslinking explanations **complementary, not competing**, so the partition is not evidence *for* a *SLFN11*-specific mechanism | `Mechanistic` / `Theoretical` | **YES — direction.** ⚠ **Pre-registered cross-night prediction (ADR-0026): night 10 wrote the falsifier down in advance; night 11 ran it; the outcome is "undecided by 0.0037" and is reported as such rather than as support** | partition by functionality in an independent resource; if monofunctional methylators show the same association, or *MGMT* explains more variance than functionality, the hypothesis is dead — **neither established tonight** | `EXPLORING`, forward lane only. ⚠ **The self-counter-example stands: mechlorethamine is bifunctional with the LOWEST bifunctional *SLFN11* rho (+0.3090) and the HIGHEST *MGMT* rho (+0.2668).** ⚠ **A counter-signal from an independent source, new tonight: PMID 42260628's two alkylators are temozolomide and streptozocin — both MONOFUNCTIONAL methylators** `[VERIFY]` |
| **L-RC-PARP-TOP1** | **PARP and TOP1 inhibitors are the most round-cell-selective compound classes in GDSC** | **11** (2026-12-25) | **0.70, DOWN from 0.75 — no computation changed; a paper did.** Basis: **PMID 34413129** (Mol Cancer Ther 2021) — *SLFN11* IHC in **220 children's tumours**, **90% of Ewing and 100% of DSRCT positive**, and *SLFN11* KO loses talazoparib/irinotecan sensitivity **in vitro and in vivo**. That is the strongest P1 support this lane has seen for the class. **And the same abstract reports NO association with outcome, and a high-*SLFN11* recurrent-Ewing PDOX that FAILED talazoparib + irinotecan, rescued by BCL-xL inhibition.** A positive biomarker that does not predict benefit in the relapsed setting is a caution the row did not previously carry | `Preclinical-Cell` (GDSC) + `Preclinical-Animal` `[VERIFY]` (the PDOX result is abstract-sourced) | **YES — data type** (published in vivo pharmacology rather than cell-line screens). Literature, not a new computation | ranking does not reproduce, or negative-control classes correlate as strongly — neither fired (nights 8–10) | `EXPLORING`, down-rated on the caution and **not** on the arithmetic. ⚠ **All four new PMIDs tonight are abstract-sourced and carry `[VERIFY]`; none may enter a protocol version until read against a live full source (ADR-0020).** Also new tonight and relevant to the lane rather than this row: **41883956** (*SLFN11* IHC in 242 STS, neoadjuvant ρ = 0.73, p = 0.016 — **agents not named in the abstract**, P2), **41620417** (*SLFN11* loss → *GPD2* → glycerophospholipid synthesis; FSG67 restores SN-38 sensitivity, P1), **40560936** (ATR inhibition + lurbinectedin in STS, P2) |
| **L-RC-PSEUDOCOUNT** | **A pseudocount is part of a contrast statistic, and this lane did not treat it as a declarable free choice** | **11** (2026-12-25) | **0.95 that the reconciliation is right — a methodology constraint, not a biological lead.** Basis: Sim 29 (night 10) used pseudocount **+1**; Sim 32 (tonight) **declared +0.5**. The same gene in the same comparison therefore reads ***ENPP3* −6.673 vs −7.419 (0.746 apart)** and *ENPP1* **−5.004 vs −5.050** (0.046). Confirmed arithmetically: the divergence scales with how close the suppressed group sits to zero, so it is **largest exactly where this lane makes its branch-absence claims** | — (no tier: no biological claim) | **YES — assumption** (an explicit enumeration of a choice both nights left implicit) | — (not a lead; it is a constraint on how rows are written) | `EXPLORING` as a constraint. **ADR-0030 §1 already covers this — a pseudocount IS part of the contrast statistic — but nobody in this lane thought a pseudocount counted as a "name".** Decision taken tonight with no one available to consult, and recorded as a decision: **handled as a one-line clarification to this file's §0 and to `CLAUDE.md` §4, NOT as a new ADR**, to avoid ADR inflation for something an existing ADR already governs. ⚠ **No night-10 figure is retracted.** Both are correct computations of **different quantities**, exactly as ADR-0030 requires them to be read |

| Lead | Claim | Night | Confidence + basis | Tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-V4-FHV1** | **FH-V.1 — *SLFN11* predicts sensitivity to ALKYLATORS** | **12** (2026-12-25) | **(a) 0.80, UNCHANGED — and the reason it did not move is the result.** Priority 1 (change the SOURCE) was executed on **GDSC 8.5 (Sanger/MGH) × DepMap 24Q4 (Broad)**, 888 lines, which is independent of CellMiner/NCI-60 on **provider, panel, assay and expression source**. **The positive control replicated emphatically: K-35-A0 PASSES in GDSC2**, TOP1 class median rho **+0.4852**, 3/3 adequate compounds at p < 1 × 10⁻²⁷ (camptothecin +0.4852, topotecan +0.5111, LMP744 +0.4411). **But the INDEX class could barely be tested: GDSC 8.5 contains exactly ONE adequately-screened interstrand crosslinker** (mitomycin-C, **+0.3128 raw / +0.2345 residualised**, p = 2.9 × 10⁻¹⁶ / 1.4 × 10⁻⁹ vs a negative-control band of 0.0795 / 0.0606) — **and it is in GDSC1, the arm whose gate FAILED.** **K-35-B1 is `NOT EVALUABLE` in GDSC2 (zero adequate crosslinkers)**. **(b) 0.10, unchanged. (c) ifosfamide: still no confidence assignable, ninth night** | (a) `Preclinical-Cell` (888-line pharmacogenomics) · (b) `Preclinical-Cell` · (c) — | **YES on every axis the register named — provider, panel, assay, expression source.** ⚠ **But the axis that matters for arm (a) is the COMPOUND SET, and GDSC does not have it:** melphalan, bendamustine, chlorambucil, carmustine, thiotepa, mechlorethamine, uracil mustard, procarbazine, streptozocin and ifosfamide are **ALL ABSENT from GDSC release 8.5** | no alkylator association while the assays have adequate dynamic range — **the adequacy condition failed for the class: one compound is not a class** | `EXPLORING`, **NOT raised and NOT lowered.** ⚠ **The hard bound is ADDRESSED, not removed: this run has 35 sarcoma-lineage lines (25–28 screened per compound) where NCI-60 has ZERO, and the TOP1 association is STRONGER in them — rho_sarcoma +0.7838, 3/3 significant; mitomycin-C +0.6300, p = 7.4 × 10⁻⁴.** The sentence *"never measured in a sarcoma line"* is retired. ⚠ **But it is a SUBSET of the same screen, not a replication cohort; mostly osteosarcoma/rhabdomyosarcoma/liposarcoma — P2 at best under ADR-0029 — with exactly ONE CIC-DUX4 line, which cannot be split.** ⚠ **The CD44-persister caveat applies in full** |
| **L-V4-FHV1-CONFOUND-SOURCE** | **The general-drug-sensitivity confound that night 11 reported "does not exist" is a property of NCI-60, not of *SLFN11*** | **12** (2026-12-25) | **0.90 that the measurement is right — a methodology constraint, not a biological lead.** Basis: Spearman(*SLFN11*, per-line general drug sensitivity) reads **+0.1688 (mean) / +0.1628 (median), p = 5.9 × 10⁻⁶ / 1.3 × 10⁻⁵** in GDSC1 (n = 713) and **+0.1560 / +0.1598, p = 2.8 × 10⁻⁵ / 1.8 × 10⁻⁵** in GDSC2 (n = 714) — against night 11's **−0.0073 / +0.0080, p ≈ 0.95** in NCI-60 (n = 60). **Two panels, same quantity, opposite answers.** ⚠ **POST-HOC and NOT pre-registered** — added after the first execution because the negative controls moved from +0.12 raw to ≈ −0.01 residualised, the reverse of NCI-60 | — (no tier: no biological claim) | **YES — data** (a second panel for a quantity measured on only one) | — (not a lead; a constraint on how the rows above are written) | `EXPLORING` as a constraint. **The correction to carry: night 11's "the confound DOES NOT EXIST" must be written "the confound does not exist IN NCI-60."** ⚠ **It does NOT refute the association** — that survives residualisation in both GDSC arms, and GDSC2's TOP1 class actually **rises** (+0.4852 → +0.5302). What it removes is the framing that the confound is a non-issue. ⚠ **And it inverts which statistic is misleading: on GDSC the RAW statistic is, with the tubulin negative controls at +0.1240 raw (several at p < 0.05) and −0.0073 residualised** |
| **L-RC-ALKYLATOR-CROSSLINK** | **FH-N10.1 — *SLFN11* sensitisation tracks INTERSTRAND-CROSSLINKING capacity, not alkylation per se** | **12** (2026-12-25) | **0.30, unchanged for the second consecutive night — and this time because the falsifier is NOT RUNNABLE on the new source either.** **K-35-C1 is `NOT EVALUABLE` in both GDSC arms:** the monofunctional methylators sit at **0.966–0.997 (temozolomide) and 0.997 (dacarbazine)** above max concentration, and the crosslinker side is empty in GDSC2. Night 10 asked for this partition in an independent resource; night 11 could only attempt it inside CellMiner (undecided by 0.0037); **night 12 establishes that GDSC cannot run it. Two resources, two different reasons, no answer** | `Mechanistic` / `Theoretical` | **YES — data** (a second resource), **and the finding is about the resource** | partition by functionality in an independent resource — **the resource cannot support the partition** | `EXPLORING`, forward lane only. **Nothing moved it in either direction and it must not be written as if something did.** ⚠ The named route left is **published compound-activity data outside the two big panels**, not another panel query |
| **L-RC-PRODRUG-ARTEFACT** | **A compound that cannot be activated in a plate still returns a significant rho — which bounds what any single significant rho in these panels is worth** | **12** (2026-12-25) | **0.90.** Basis: **K-35-F1** — cyclophosphamide reads `frac_above_max_conc` = **1.000** (100% of lines never reach IC50, reproducing night 4 and night 9 exactly) **and still returns rho +0.1593 at p = 2.2 × 10⁻⁵** across 705 lines. Night 4 found the same thing on an **AUC** statistic (q = 1.7 × 10⁻⁴); this is a **rank** statistic, a different arm and a different expression source | `Preclinical-Cell` / `Established` (the prodrug pharmacology explaining it) | **YES — method** (rank vs AUC) **and data** (GDSC2 + DepMap vs night 4's) | — (a control, one-directional by construction: it can only cast doubt on a run, never support a lead) | `EXPLORING` as a constraint. **This is why the adequacy gate is evaluated FIRST and not alongside.** It also converges with the revised `regimen-timing-analysis.md` §1.1 from the other direction: **no plate has hepatic CYP activation**, so a correlation computed on an oxazaphosphorine's extrapolated fit is curve-fitting, not biology |

| Lead | Claim | Night | Confidence + basis | Tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-V34-NLRC5** | ***NLRC5*, the class-I transactivator, is the shared suppressed node on both the V3 and V4 threads** | **13** (2026-12-26) | **0.65, UP from 0.60 — and the raise is deliberately small for a reason that is the point of the row.** **The kill criterion this row has carried since night 6 — *"NLRC5 is not required for the TAP1/PSMB9 arm"*, recorded as "STILL never tested" on ten consecutive nights — WAS EXECUTED TONIGHT AND DID NOT FIRE.** GSE202852, EndoC-βH1, **siNLRC5 vs siCT, 6 paired biological replicates**: adequacy gate `K-36-A0` **PASSES** (*NLRC5* median d **−0.5418**, p = 0.03125 = the attainable floor at n = 6, 6/6 negative) and **all nine class-I module genes fall with 6/6 sign agreement each** — module median **−0.8307**, housekeeping **0.0111**, module at the **0.00th percentile** of 10,000 random 9-gene panels. ***TAP1* −0.9220 and *PSMB9* −1.0383** are literally the two genes the criterion names. It is **not** a general interferon collapse: the IFN non-class-I panel moves **−0.157** and *STAT1* is **flat (−0.0118)**. Estimator: `median` over replicates of `log2((kd + 0.5)/(ct + 0.5))`, panel `median`, floor 1.0 TPM | `Preclinical-Cell` (paired siRNA knockdown, 48 samples) | **YES — method and direction** (a *functional perturbation*, where all six prior nights were observational; and run as the row's own registered falsification) | ***NLRC5* is not required for the *TAP1*/*PSMB9* arm — TESTED FOR THE FIRST TIME IN ELEVEN NIGHTS AND DID NOT FIRE** | `EXPLORING`, raised by 0.05 only. ⚠ **THREE BOUNDS, NONE OPTIONAL. (1) It is NOT a sarcoma cell.** EndoC-βH1 is a pancreatic β-cell line — **P3 at best, arguably P4** — and **no *NLRC5* perturbation in ANY sarcoma model exists in ENCODE, LINCS or GEO as searched tonight** (see `L-V34-NLRC5-SARCOMA-GAP`). The sarcoma-specific claim is **still untested; a positive here does not make it tested.** **(2) Only 1 of 4 conditions was evaluable, and the baseline arms failed because *NLRC5* is BELOW the 1.0 TPM floor without IFNα (0.483 / 0.689 TPM).** What was shown is that *NLRC5* is required to **sustain an IFN-INDUCED** module; `K-36-D1` is **NOT EVALUABLE** and the IFN-low question — the state relevant here, since **K1 is unresolved for a twelfth night** — is unanswered **in both directions**. **(3) The ten-line CRISPR arm does NOT reproduce it and `K-36-F1` FIRED (1/10)** — see `L-L1000-XPR-SELFCONTROL` for what that arm can carry. ⚠ **Transcript only; nothing measures surface peptide–MHC.** ⚠ **Class-II specificity rests on ONE scorable gene** (*CD74*): the line expresses no class II at all |
| **L-V34-NLRC5-FUNC** | **NEW — the mechanistic premise under `L-V34-NLRC5`, separated out so it cannot be quoted as a sarcoma claim: the class-I antigen-presentation module DEPENDS on *NLRC5*** | **13** (2026-12-26) | **0.85 that the dependence is real in an IFN-induced human epithelial/endocrine cell. NO CONFIDENCE ASSIGNABLE that it transfers to a round-cell sarcoma cell — not "likely", UNTESTED.** Basis as in the parent row: 9/9 genes, each at the attainable p floor with complete sign agreement, flat housekeeping, 0.00th-percentile empirical null, IFN-programme control at one-fifth the module's magnitude | `Preclinical-Cell` for the measured cell; **`Theoretical` for any transfer to this phenotype** | **n/a — first night of this sub-claim** | the module does not fall under a *verified* knockdown — **did not fire**; the row dies if a sarcoma-model perturbation shows the module unmoved | `EXPLORING`, night 1. **Deliberately opened as a SEPARATE row** so that the parent row's sarcoma-level claim and this off-lineage mechanistic claim can never be conflated — the failure mode ADR-0029 was written about, applied pre-emptively to a Directness gap rather than a cohort split |
| **L-V34-NLRC5-SARCOMA-GAP** | **NEW — the absence itself, stated as a claim about the search (ADR-0026): there is no *NLRC5* perturbation with a transcriptional readout in any sarcoma model in the registries searched** | **13** (2026-12-26) | **0.80 that this is a real absence rather than a search failure** — lower than a "verified absence" because one endpoint 500'd and one 504'd. **Searched by name, with counts: ENCODE** `target.label=NLRC5` **0**, `searchTerm=NLRC5` **0**, `type=Target searchTerm=NLRC5` **0**, while **668 shRNA-RNA-seq and 470 CRISPR-RNA-seq experiments exist** there, so the absence is of the gene, not the assay · **SigCom LINCS** `pert_name=NLRC5` → **21 signatures, 10 cell lines, NONE a sarcoma**, and **no shRNA-KD and no ORF/overexpression signature at all** · **GEO (gds)** `NLRC5 AND sarcoma` → **0**, `NLRC5 AND (Ewing OR CIC-DUX4 OR CIC-rearranged OR round cell)` → **0** · **PubMed** `NLRC5 AND (Ewing OR CIC-DUX4)` → **0** | — (an absence, no tier) | **YES — data** (three registries night 12 named as never searched) | — (not a lead; it bounds one) | `STALLED` with its provenance named. **NOT SEARCHED / BLOCKED, named as such and not as absences: ReMap 2022** — `byTarget=NLRC5` returns **HTTP 500** while the *RFX5* control returns a full record, so *NLRC5* is **not found by that endpoint** and that is **not a verified absence**; **clue.io's L1000 API** (account key required); a combined **`A673 × CRISPR Knockout`** SigCom query returned **HTTP 504**; **DepMap PRISM** (JS bot gate, ninth night). ⚠ **A673 (Ewing) and U2OS ARE in LINCS — with 200 returned records for A673, all `Chemical`.** So the gap is specifically a *perturbation-type* gap in an otherwise-covered line, which is the cheapest thing a later night could re-probe. ⚠ Literature pointer for the next night, `[VERIFY]`: **PMID 41383594**, *"Epigenetic control of antigen presentation failure in osteosarcoma: from single-cell chromatin maps to therapeutic strategies"* — a **sarcoma** antigen-presentation paper indexed against *NLRC5*; and **PMID 40820374** |
| **L-L1000-XPR-SELFCONTROL** | **NEW — an L1000 CRISPR-KO characteristic-direction signature does not register its own knocked-out gene** | **13** (2026-12-26) | **0.90 that the measurement is right — a methodology constraint on this lane's future use of LINCS, NOT a biological lead.** Basis: across the **133 of 150** line-matched null signatures whose knocked-out gene IS in the 12,327-gene L1000 space (**80 distinct genes, 10 cell lines**), the knocked-out gene's **median self-percentile in its own signature is 49.7**, where **50 is what zero sensitivity looks like**; only **17/133 (12.8%)** sit in the bottom decile against **10% expected** (one-sided binomial **p = 0.1757**); Wilcoxon(self-percentile < 50) **p = 0.504**. Estimator declared before the computation: per-signature percentile rank of the perturbed gene, aggregated by `median`, 10th-percentile tail | — (no tier: no biological claim) | **YES — data and direction** (a free self-control inside a null panel built for another purpose) | — (a control; it can only bound a run, never support a lead) | `EXPLORING` as a constraint. ⚠ **POST-HOC and NOT pre-registered** — run because `K-36-F1` fired while `K-36-B1` did not. **Two readings, both given: (a)** CRISPR frameshifts need not reduce the transcript, so a flat self-signal is partly expected biology; **(b)** whichever the cause, **this arm has no demonstrated sensitivity to the perturbation it is built on**, its module effect sizes (±0.005) sit at the CD statistic's resolution floor, and **a negative verdict from it cannot outweigh a verified knockdown.** ⚠ **`K-36-F1` is reported as FIRED, as declared, and was NOT re-cut** — the night-12 discipline. What changes is how much it is allowed to mean |
| **L-D1-CAUSAL** | **Suppressing CIC-DUX4 activity releases the class-I module** | **13** (2026-12-26) | **0.25, DOWN from 0.45 — night 11's partial reversal of night 9's kill does not survive its own caution.** Night 11's arithmetic is **exactly right**: `K-37-A0` reproduces all three headline numbers to the 4th decimal (class-I **+0.2895**, housekeeping **−1.3010**, *ETV4* **−7.0228**) under night 11's own declared estimator. **But `K-37-B1` FIRES**: measured with a within-sample **percentile rank**, which is invariant to exactly the compositional artefact night 11 warned about, the module rises only **+1.403 percentile points against a declared +2.000 bar**, and the replicate panel medians interleave (control 63.20 / 53.71 / 59.80 → 24 h 57.63 / 60.52 / 60.14), **two-sided Mann-Whitney 3 v 3 p = 1.0000**. A post-hoc **expression-matched** null agrees: the 10-gene module reads **66.7** against a declared ≥ 90 bar | `Preclinical-Cell` | **YES — method and assumption** (rank-invariant and expression-matched statistics on the same bytes; sha256 recomputed in session and matching Sim 34's manifest) **and direction** (built to disconfirm this lane's own strongest positive) | the module rise does not survive a statistic invariant to compositional rescaling — **FIRED** | `EXPLORING`, down. **Night 9 killed it; night 11 partly reversed the kill on the module-level reading; night 13 removes that reading.** ⚠ **And night 11's caution was anchored to the WRONG REFERENCE: its five housekeeping genes sit at the 9.52nd percentile of the transcriptome-wide contrast but are ORDINARY for their expression class** (within-decile percentile **51.8**), four of the five being top-decile genes under a p300/CBP inhibitor. The caution was right to be raised and was computed on the wrong statistic. ⚠ **The absolute question is NOT answered and cannot be**: `K-37-D1` is a declared bound — GSE165729 has no spike-in, no cell count and no input track, so per-cell abundance is unrecoverable. **No output may imply one** |
| **L-D1-LOADING-SPLIT** | **NEW — what moves when CIC-DUX4 activity is suppressed is the peptide-loading / immunoproteasome arm, not the classical HLA heavy chains** | **13** (2026-12-26) | **0.50 — a DIRECTION, not a result, and the declared bar was NOT met.** Basis: within **expression-matched** classes (10 deciles over 22,091 detected symbols) the loading panel (*TAP1*, *TAP2*, *PSMB8*, *PSMB9*, *B2M*, *HLA-E*) reads a median within-decile percentile of **81.6** against the heavy-chain panel (*HLA-A*, *HLA-B*, *HLA-C*) at **35.0** — a **+46.5 percentile-point** separation — while night 11's housekeeping anchor reads **51.8** and the 20-gene second stable set **58.1**. Per gene: ***PSMB9* 94.39 is the ONLY one clearing the declared ≥ 90 bar**; ***TAP1* misses it by 0.94 (89.06)** and is **flagged, NOT re-thresholded after seeing the data** | `Preclinical-Cell` / `Mechanistic` | **n/a — first night of this sub-claim.** ⚠ **The leg is POST-HOC**, prompted by Leg 1's per-gene table — though the loading/heavy split itself was taken from this lane's **own prior nights** (Sim 17's module-wide-vs-allele-specific result, night 6's *HLA-B* bivalency finding) and written into the script **before** the numbers were read | if a second CIC-DUX4 perturbation series with an expression readout shows the heavy chains moving with the loading genes, the split is noise | `EXPLORING`, night 1, forward lane. ⚠ **Neither panel clears the per-panel bar, so this is explicitly not an established result.** ⚠ The free-rank-gain worry is **real but concentrated where the module is not**: decile 0 (FPKM < 0.18) has a median delta of **+8.73**, while deciles 2 and 3 — where *PSMB9*, *TAP1* and *PSMB8* sit — read **−1.69** and **−1.96**, so those three gain rank *against* their own class. ⚠ **GSE291596 and GSE279467 are already spent as independent providers on this axis** (night 11), so the second night needs a series none of nights 11–13 touched |

| Lead ID | Lead (one line) | Night | Confidence + basis | Evidence tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-V34-NLRC5-SARCOMA-GAP** | **There is no *NLRC5* perturbation with a transcriptional readout in any sarcoma model in the registries searched** — and tonight NARROWS the wording (see `L-V34-NLRC5-SARCOMA-LIT`) | **14** (2026-12-26) | **0.90, UP from 0.80 — and the raise is earned by closing night 13's own named cheap move, not by re-asking the question that 504'd.** Night 13's contested `A673 × CRISPR Knockout` **cannot be settled from the negative side: the IDENTICAL request returned BOTH `HTTP 200 []` (< 1 s, twice, out-of-script) AND `HTTP 504` (60.3–60.4 s, four times, in-script) in ONE session.** Settled from the **positive** side instead, three routes agreeing: (1) a **SATURATED** census of the whole SigCom `pert_type = "CRISPR Knockout"` universe under a stopping rule declared before the run (pages of 200, stop after 20 barren pages, cap 120) — ended saturated at page 44, **8,800 signatures, 19 named cell lines**, `A375 · A549 · AGS · BICR6 · DANG · DLD1 · ES2 · HCC44 · HS944T · HT29 · HUH751 · IPC298 · LCLC103H · MCF7 · NPC · PC3 · SNU761 · U251MG · YAPC` — **A673 absent, and ZERO sarcoma lines of any kind in the entire CRISPR-KO arm**; (2) the **adequacy gate passed 10/10** (every Sim-36 *NLRC5*-KO line returns records at HTTP 200 under the identical query shape) **in the same run where `A673 × CRISPR Knockout` returned n = 0 at HTTP 200**; (3) the unfiltered `pert_name = NLRC5` query returns **21 signatures, every one CRISPR-KO** — so **no *NLRC5* overexpression and no *NLRC5* shRNA signature exists in SigCom at all**, established without relying on a negative response | — (an absence, no tier) | **YES — method** (the whole question re-asked from the positive side, because the negative side was shown to be unreliable) **and direction** (built to find the records, not to confirm their absence) | — (not a lead; it bounds one) | `STALLED` with its provenance named, at raised confidence. ⚠ **A673 carries 25 records, all `Chemical`; SK-ES-1 the same; U2OS (osteosarcoma) carries 25, all `Overexpression`** — so the *perturbation type* exists for a sarcoma line while the *gene* does not. **Night 15 must NOT chase `U2OS × NLRC5 overexpression`: it is closed from the positive side.** ⚠ **The first census execution ended BLOCKED at page 42 after 8,400 records / 17 lines — UNSATURATED, as the declared rule required it to be reported — and is preserved as `run_log_fetch_attempt1.txt`. The verdict rests on the saturated second run and the unsaturated one is not hidden.** ⚠ **28 of 30 round-cell/sarcoma per-line corroboration queries BLOCKED at a 20 s fast-fail and are recorded as blocks, never as zeroes** (ADR-0026). ⚠ **NOT SEARCHED, named as such: ArrayExpress/BioStudies, SRA.** ⚠ **Wording narrowed tonight — this is a claim about REGISTRIES, not about the field** |
| **L-V34-NLRC5-SARCOMA-LIT** | **NEW — a correction night 14 owes night 13: sarcoma-lineage FUNCTIONAL *NLRC5* evidence DOES exist in the published literature, even though no such dataset exists in the registries** | **14** (2026-12-26) | **0.80 at ABSTRACT LEVEL ONLY, and it may not go further.** **PMID 40820374** — *"Essential Role of NLRC5 in Cancer Immune Surveillance and Cancer Immunoediting"*, **Scand J Immunol 2025;102(2)**, DOI `10.1111/sji.70047` — reports that ***Nlrc5*^−/− mice develop MCA-induced endogenous FIBROSARCOMA at higher incidence and growth rate with significantly reduced survival**, that *Nlrc5*^−/− and *Rag1*^−/− tumour lines are efficiently controlled in immunocompetent hosts where *Nlrc5*^+/+ lines progress unhindered, and that the granzyme-mediated cytolytic pathway is enriched in *Nlrc5*^+/+ tumours. **This IS a sarcoma with a functional *NLRC5* perturbation and an in-vivo immune phenotype.** Mouse, chemically induced, **fibrosarcoma not round-cell → P2/P3** | `Preclinical-Animal` (abstract-level) | **YES — data** (the published literature, an axis the registry census structurally cannot reach) | — (not a lead; it corrects the wording of one) | `EXPLORING`. ⚠ **FULL TEXT PAYWALLED — DOI → HTTP 403, Wiley onlinelibrary → HTTP 403, Europe PMC confirms the record (hitCount 1) with NO open full text. `[VERIFY]` is CLEARED FOR ABSTRACT-LEVEL CLAIMS ONLY; anything beyond the abstract STAYS `[VERIFY]` and may not enter a protocol version (ADR-0020).** ⚠ **The correction, stated plainly: night 13's bound was RIGHT about the registries and OVERSTATED about the field.** ⚠ **And a second correction on the other `[VERIFY]` PMID: 41383594 is a mini-REVIEW with no primary data (Front Immunol 2025, `10.3389/fimmu.2025.1728091`, PMC12689928), full text read in session (157,920 bytes) — ZERO mentions of Ewing, round cell, CIC (the lone "CIC" hit is the software package *Cicero*), DUX4 or rhabdomyosarcoma; 37 mentions of *NLRC5*. It is OSTEOSARCOMA-ONLY. Night 13's "closest thing to on-lineage literature" overstates it: on-SARCOMA, not on-lineage, and secondary not primary. `[VERIFY]` CLEARED (full text read)** |
| **L-V34-NLRC5-FUNC** | **The class-I antigen-presentation module DEPENDS on *NLRC5*** — and tonight adds the **sufficiency** half | **14** (2026-12-26) | **0.88, UP from 0.85 — and the raise is deliberately small, for four reasons given in the status column.** Basis: GSE233194, **post-hoc** re-read as the gain-of-function experiment it is (see `L-METHOD-GATE-SITING`). Estimators declared before the run and unchanged: per-gene contrast = difference of **group medians** on the provider's `log2(DESeq2-normalised + 1)` scale; panel statistic = **median over panel genes**; null = **10,000** random same-size gene panels, seed 20261226; detection floor 1.0. **`G-38-C0'` PASSES 3/3** — *Nlrc5* **+1.911 (TDM, 2 v 2) / +3.662 (TDMa, 2 v 2) / +2.691 (VIVO, 4 v 4)**, full sign agreement. Class-I module **+0.361 / +2.086 / +2.239** against housekeeping **+0.022 / −0.052 / −0.362**, at the **99.70th / 100.00th / 100.00th** percentile of the null. **The decisive arm is TDMa: the interferon programme moves the OPPOSITE WAY — *Oas1a* −3.948, *Isg15* −2.065, *Ifit3* −1.808, *Irf9* −1.629, *Ifit1* −1.186, *Mx1* −0.637, 6/6 full sign agreement, *Stat1* −1.422 — WHILE the class-I module rises +2.086. No interferon bystander effect can produce that.** Per gene in TDMa: *H2-D1* **+4.879**, *Psmb9* **+3.556**, *Tap1* **+2.086**, *B2m* +1.412, *Tap2* −0.195 (lone exception) | `Preclinical-Cell` (mouse) + `Preclinical-Animal` (the in-vivo arm, **excluded** — see below) | **YES — data** (a third cell context and a new species) **and direction** (gain of function, where nights 13's evidence was loss of function) | the module does not move with *NLRC5*, or moves only via interferon — **neither fired; `G-38-C1'` does not fire 3/3 and `G-38-D1'` does not fire 3/3** | `EXPLORING`, raised slightly. **Why only +0.03:** (1) the arm is **POST-HOC** — it was pre-registered in the wrong direction; (2) **mouse melanoma B16F10 is P4**; (3) **`K-38-E1` FIRES in the VIVO arm** (immune-cell markers +2.4815 vs module +2.2392) — blind, pre-registered, one-directional — so **the in-vivo arm is CONFOUNDED BY COMPOSITION and is excluded from any claim**, which costs the row its only in-vivo leg; (4) the **second HUMAN context FAILED its adequacy gate** (see below). ⚠ *H2-K1* and *Psmb8* are absent from both in-vitro tables (5/7 module genes scored). ⚠ **The parent `L-V34-NLRC5` is UNCHANGED at 0.65 and was not re-run** — sufficiency in mouse melanoma says nothing about whether *NLRC5* is the suppressed node in this family |
| **L-V34-NLRC5-IFNLOW** | **NEW — whether *NLRC5* governs class I in the ABSENCE of interferon, the question Sim 36 left open in both directions** | **14** (2026-12-26) | **NO CONFIDENCE ASSIGNABLE — the arm is NOT EVALUABLE, and the reason is the finding.** GSE159377 (**HUVEC**, siNLRC5 vs siNC, VEGFA-165, **no interferon of any kind**, n = 3 v 3): **`K-38-B0` FAILS** — *NLRC5* control median **10.4587** → **9.8034**, contrast **−0.6553**, **sign agreement 7/9, not full** (one siNLRC5 replicate at 10.812 sits above two controls at 10.444 / 10.459). **A weak knockdown is not a licence to read the module.** ⚠ **The genuinely informative part: *NLRC5* reads 10.4587 with NO interferon at all, far above the 1.0 floor — so Sim 36's blocker (the gene at 0.483 / 0.689 TPM without IFNα, which made 3 of 4 arms unevaluable) DOES NOT APPLY in endothelium. The IFN-low question is now blocked by REAGENT QUALITY, not by the detection floor — a different and more tractable block** | — (not evaluable) | **YES — data** (a second human context, and a cell where the gene is expressed without induction) | the knockdown must verify before the module is read — **the gate FAILED and the arm was stopped there** | `STALLED` on reagent quality. ⚠ **Computed but NOT USED to move any confidence, and recorded only so a later night need not recompute it:** module **+0.1079**, housekeeping **+0.2169**, module − hk **−0.109** against a −0.30 bar (would have FIRED); *HLA-B* +0.554, *HLA-C* +0.711, *B2M* +0.788 all RISE; module at the **81.74th** null percentile; *STAT1* +0.044 flat; `K-38-D1` does not fire. **None of this is evidence and none of it may be quoted as a result.** ⚠ **At n = 3 v 3 the two-sided Mann-Whitney floor is p = 0.1, so no p-value could reach significance by construction; none is offered.** ⚠ **Provider scale VERIFIED, not assumed: `G2_vs_G1_log2FoldChange` equals the difference of group means on the per-sample columns to 4.1 × 10⁻⁸ over 31,782 rows, while the linear hypothesis errs by 28.98 — the columns are already log2** |
| **L-D1-LOADING-SPLIT** | **What moves when CIC-DUX4 activity is suppressed is the peptide-loading / immunoproteasome arm, not the classical HLA heavy chains** | **14** (2026-12-26) | **0.20, DOWN from 0.50 — the falsifier night 13 pre-registered was executed in a series nights 11–13 never touched, and it FIRED in its most literal form.** GSE295623 / GSE295624 (**HEK293T, HA-CIC::DUX4 vs empty vector**, provider log2-CPM; column↔sample mapping taken from each GSM's own `!Sample_description = Library name` field, not column order). **`K-39-B1` FIRES in both arms.** Arm A: loading panel within-decile percentile **35.34** vs heavy chains **34.87** — separation **+0.47** where ≤ **−20.0** was required: **the two panels are THE SAME.** Arm B: loading **33.58** vs heavy **13.02**, separation **+20.56** — **right magnitude, WRONG SIGN**, the heavy chains falling further. Empirical nulls: A loading **22.71st** / heavy **27.51st** percentile; B loading **20.54th** / heavy **4.56th** — the only unusual value, and it sits **against** the lead. **`K-39-C1` does not fire. `K-39-E1` does not fire, and that is a WEAK "does not fire": +0.47 and +20.56 agree in sign only because +0.47 is a hair from flipping** | `Preclinical-Cell` | **YES — data** (a CIC-DUX4 perturbation series none of nights 11–13 touched, as the row itself demanded) **and direction** (run to falsify this lane's own night-13 claim) | **if a second CIC-DUX4 perturbation series with an expression readout shows the heavy chains moving WITH the loading genes, the split is noise — FIRED, as written** | `EXPLORING`, sharply down. **⚠ THE BOUND THAT CAPS THE REFUTATION, and the reason this is 0.20 and not 0.05: HEK293T DOES NOT EXPRESS THE IMMUNOPROTEASOME. *PSMB8* is ABSENT from both expression tables entirely; *PSMB9* control median is −0.121 / −0.377 logCPM, BELOW the declared floor. Night 13's loading panel had *PSMB9* at 94.39 — the ONLY gene to clear its ≥ 90 bar — with *TAP1* at 89.06. TONIGHT'S PANEL CONTAINS NEITHER OF THE TOP TWO. So the refutation covers *TAP1* / *TAP2* / *B2M* / *HLA-E* against the heavy chains and is SILENT ON THE IMMUNOPROTEASOME HALF** ⚠ **`K-39-D1` does NOT fire (housekeeping median +0.083 / −0.088) — the FIRST CIC-DUX4 perturbation series in this lane where the compositional confound that wrecked nights 11 and 13 is ABSENT (night 11's iP300w housekeeping median was −1.301). The raw leg is usable and agrees with the rank leg, which is why the refutation counts** |
| **L-D1-GEO-EXHAUSTED** | **NEW — the human CIC-DUX4-perturbation expression series in GEO are EXHAUSTED, stated as a claim about the search (ADR-0026)** | **14** (2026-12-26) | **0.85 that this is a real exhaustion of ONE repository rather than a search failure.** Four GEO queries run live (counts **20 / 18 / 12 / 11**), **27 series enumerated, 18 never used by this lane**, against a declared `SPENT` list of the 12 already consumed. **What is left that is human, CIC::DUX4-perturbing and expression-readout: GSE295623, GSE295624 and GSE248116 — all three used tonight.** Everything else fails on a named axis: **GSE295625 is ATXN1::DUX4, a different fusion**; **GSE279546 (C2C12), GSE269295 (NIH/3T3), GSE241369 / GSE241371, GSE328406 / GSE328407 and GSE90978 are MOUSE — no human *HLA***; **GSE276299 / GSE289017 / GSE289137 are METHYLATION ARRAYS, not expression** | — (a search-provenance claim, no tier) | **YES — data** (the enumeration itself; nights 11–13 named spent series but never enumerated the remainder) | — (not a lead; it bounds one) | `STALLED` with its provenance named. ⚠ **Phrased as a claim about the SEARCH: "not found in GEO after four enumerated queries", NEVER "no public dataset exists".** ⚠ **NOT SEARCHED, named as such: ArrayExpress/BioStudies, SRA, EGA, and any non-public consortium data.** ⚠ **Consequence for night 15: `L-D1-LOADING-SPLIT`'s immunoproteasome half CANNOT be settled with another GEO series — the repository is enumerated and the remaining human series were used tonight. A third night on that axis must leave GEO or change the question** |
| **L-D1-ETV4-DEPTH** | **NEW — how DEEPLY the CIC-DUX4 output program is engaged differs ~5× between perturbation modalities, and this lane has been pooling them** | **14** (2026-12-26) | **0.25 — an OBSERVATION, explicitly NOT a controlled comparison, and recorded at low confidence for that reason.** *ETV4* suppression by modality: **iP300w (p300/CBP inhibitor, nights 11 / 13) −7.023** · **shRNA (GSE248116, reagents Q and S) −1.962 / −1.416** · **p300 degrader (GSE248116) −1.453**. Different series, different cells, different scales, different providers — **the ~5× gap is NOT attributable to modality from these data.** What it IS: night 11's caution 3 arriving **with a number**, and a reason to stop treating "CIC-DUX4 suppressed" as one condition | `Preclinical-Cell` | **n/a — first night** | a within-series comparison of two modalities at matched target engagement shows no difference — **not testable in any series this lane holds** | `EXPLORING`, forward lane, low confidence. ⚠ **AND A NIGHT-9 ANOMALY RECONCILES, which is worth more than the row itself: night 9 flagged *ETV4* going UP in both siRNA arms of GSE248040 (H3K27ac, +0.667 / +1.350). GSE248116 is the EXPRESSION half of the SAME STUDY with the SAME TWO REAGENTS (Q and S), and there *ETV4* goes DOWN (−1.962 / −1.416). H3K27ac and transcript DISAGREE within one study on one perturbation. Neither night is retracted; the assays are measuring different things and this lane has treated them as interchangeable** |
| **L-METHOD-GATE-SITING** | **NEW — an adequacy gate must be sited on the side of the contrast where the gene is EXPECTED to be expressed, and a criterion must declare the PERTURBATION DIRECTION it assumes** | **14** (2026-12-26) | **0.95 that the diagnosis is right — a methodology constraint on this lane's criterion-writing, NOT a biological lead.** **Three of tonight's own criteria were defective, each in a different and new way.** (1) **`K-39-A0` is NOT EVALUABLE BY CONSTRUCTION — my error.** I applied the single declared floor to the **control** group for the CIC-DUX4 target panel, but in a **gain-of-function** design those targets are *supposed* to be absent in empty vector (*ETV4* EV median **−1.261 logCPM**). Amended as **`K-39-A0'`** (floor on the **treated** group for gain-of-function arms only; **bar and every downstream threshold UNCHANGED**) → **PASSES both batches**: arm A targets median **+8.755** (*ETV4* +9.162, *ETV5* +8.348, *SPRY4* +9.332, *DUSP6* +5.433), arm B **+8.076**, full 9/9 sign agreement on every gene. **Both evaluations are kept** — the same discipline as night 8's `K-24-B1`. (2) **`K-38-C0` FAILED 3/3 because I pre-registered the WRONG PERTURBATION DIRECTION**: I read GSE233194's one-line `overall_design` ("scramble sgRNA or Nlrc5 targeting sgRNA") as a knockout; its **title** is *"Targeted demethylation and **ACTIVATION** of NLRC5."* **The adequacy gate caught it** — that is the gate working, not failing. (3) **`K-38-D1` is DIRECTION-BLIND** for the same reason: it fires when the IFN panel sits at or below the module, which is correct for a knockdown and the **opposite** of correct for a gain of function | — (no tier: no biological claim) | **YES — assumption** (three new varieties of criterion defect, none of them arithmetic) | — (not a lead; it is a constraint on how criteria are written) | `EXPLORING` as a constraint. **⚠ NOTHING WAS RE-CUT. `K-38-C0` and `K-38-D1` are reported FIRED / not-fired exactly as declared, with the inversion stated; `K-39-A0`'s original evaluation stands alongside the amendment.** ⚠ **Arm C of Sim 39 (GSE248116) FAILED `K-39-A0` ON THE MERITS — target medians −1.328 / −1.473 / −0.641 against the −2.000 bar — and the bar was NOT re-cut: the arm is reported `"post_hoc": true, "pre_registered": false`, NOT EVALUABLE, and is NOT a night on any lead.** ⚠ **A SEPARATE disclosure from Sim 39, and the one with the longest reach: `MIN_PANEL_GENES = 2` PASSED (4 genes scored) while the panel's COMPOSITION changed out from under the comparison — *PSMB8* absent and *PSMB9* below floor in 293T, i.e. night 13's top two loading genes both gone. A PANEL-SIZE MINIMUM DOES NOT PROTECT AGAINST THE SPECIFIC GENES THAT CARRIED THE PRIOR RESULT DROPPING OUT. No threshold was moved on this; it is written down so the next panel comparison declares gene-level, not count-level, adequacy** |
| **L-GSE203385-RECORD** | **NEW — a correction to night 13's OWN priority list: GSE203385 could never have supplied the second *NLRC5* cell context, and its 404 was not a block** | **14** (2026-12-26) | **0.95 — read directly from the series metadata.** GSE203385 is a **SuperSeries of GSE202852** (the very series night 13 already used), **GSE203384** and **GSE203430**. **It holds no data of its own, which is exactly why its `suppl/` directory returns 404 — the 404 is NOT a block and must not be carried as one.** Both remaining sub-series are *"Islets-like cells exposed, or not, to **IFNα**"* — **interferon exposure with NO *NLRC5* perturbation at all** | — (a record correction, no tier) | **YES — direction** (night 13 listed it as an unused resource; tonight checked what it is) | — (not a lead; it removes one from the queue) | `KILLED` as a resource for this question. ⚠ **GSE203384 / GSE203430 supplementary files were DELIBERATELY NOT DOWNLOADED — a 1.7 GB `.h5ad` to confirm a design stated plainly in its own metadata. Stated, not implied.** ⚠ **The general lesson: night 13 recorded a 404 as a named block, correctly under ADR-0026 — but a block on a SuperSeries that by construction holds no files is a different thing, and the cheapest way to tell them apart is to read the series record before queuing the download** |

> ### Night-14 status (2026-12-26, second run of the day) — read before quoting any row in this file
>
> **Two sims (38, 39), nine register rows, ONE kill, TWO leads raised, ONE lead sharply lowered, no new
> ADR, NO promotions, and NOTHING SENT TO THE OWNER.** **104 rows, 9 added tonight** (counted
> mechanically with `grep -c '^| \*\*L-'`, not incremented from the night-13 header). The two
> `OWNER-READY` rows — `L-W1-K3` and `L-V34-HLAB` — were **not re-run and are unchanged**. **Tonight's
> archive.org input was NOTHING for the SEVENTH consecutive night** (18 hits for `sarcoma` added
> 2026-12-25 → 2026-12-26, **all 18 dropped**: the same bulk machine-written *"Second Medical Opinion
> (2027)"* guide series as nights 8–13, excluded on both night-7 grounds — no research content, and
> `SCOPE.md` boundary 5. Logged as the night-14 section of `handoff/input-triage.md`. **This is a
> property of the input channel, not of the field, and genuine extraosseous-Ewing literature remains
> on-topic and must not be pattern-matched to the exclusion.**)
>
> **The two owner decisions night 12 closed are NOT re-listed. Neither is open.** Night 13's `K-36-F1`
> and `K-37-B1` are **not re-cut** and are quoted as they fired.
>
> **1. PRIORITY 1 IS RESOLVED AND THE ANSWER CLOSES THE ROUTE — and it was resolved by abandoning the
> question's own framing.** Night 13's contested `A673 × CRISPR Knockout` query **cannot be settled from
> the negative side at all: the identical request returned BOTH `HTTP 200 []` (< 1 s, twice,
> out-of-script) AND `HTTP 504` (60.3–60.4 s, four times, in-script) within one session.** So the night
> stopped asking it and asked the **positive** side instead: a **saturated** census of the entire
> SigCom LINCS CRISPR-KO universe (stopping rule declared before the run) — **8,800 signatures,
> 19 named cell lines, A673 absent, ZERO sarcoma lines of any kind** — in the same run where the
> **adequacy gate passed 10/10** and `A673 × CRISPR Knockout` returned **n = 0 at HTTP 200**. Three
> routes, one answer. `L-V34-NLRC5-SARCOMA-GAP` **0.80 → 0.90**. ⚠ **The first census execution ended
> UNSATURATED (BLOCKED at page 42, 8,400 records, 17 lines) exactly as the declared rule required it to
> be reported, and is preserved as `run_log_fetch_attempt1.txt`. The verdict rests on the saturated
> second run; the unsaturated one is not hidden.** ⚠ **Night 15 must not chase `U2OS × NLRC5
> overexpression`: the unfiltered `pert_name = NLRC5` query returns 21 signatures, every one CRISPR-KO,
> so the gene has no overexpression and no shRNA signature in SigCom — established from the positive
> side, without relying on a negative response.**
>
> **2. A CORRECTION NIGHT 14 OWES NIGHT 13, AND IT IS THE MOST IMPORTANT LINE IN THIS BLOCK.** Both
> `[VERIFY]` PMIDs were read against live sources (priority 4), and **one of them makes
> `L-V34-NLRC5-SARCOMA-GAP`'s wording wrong as it stood.** **PMID 40820374** (*Scand J Immunol*
> 2025;102(2)) reports ***Nlrc5*^−/− mice developing MCA-induced endogenous FIBROSARCOMA at higher
> incidence and growth rate with significantly reduced survival**, with non-immunoedited *Nlrc5*^−/−
> lines controlled in immunocompetent hosts. **That is a sarcoma, with a functional *NLRC5*
> perturbation, and an in-vivo immune phenotype.** So: **what does not exist is a *NLRC5* perturbation
> with a transcriptional readout in a sarcoma model IN A PUBLIC REPOSITORY. It is NOT true that no
> sarcoma-lineage functional *NLRC5* evidence exists. Night 13's bound was right about the registries
> and overstated about the field.** ⚠ **Full text PAYWALLED (403 at DOI and at Wiley; Europe PMC
> confirms the record with no open full text) — `[VERIFY]` is cleared for ABSTRACT-LEVEL CLAIMS ONLY.**
> And the other: **PMID 41383594 is a mini-REVIEW with no primary data, OSTEOSARCOMA-ONLY** — full text
> read from PMC in session, **zero mentions of Ewing, round cell, CIC (the lone hit is the software
> package *Cicero*), DUX4 or rhabdomyosarcoma; 37 mentions of *NLRC5*** — so night 13's *"closest thing
> to on-lineage literature"* also overstates it: **on-sarcoma, not on-lineage; secondary, not primary.**
> `[VERIFY]` CLEARED (full text read).
>
> **3. PRIORITY 2 CAME BACK IN TWO PIECES, AND NEITHER IS THE PIECE THAT WAS ASKED FOR.** The second
> **human** context (GSE159377, HUVEC, **no interferon at all**) **FAILED its adequacy gate** — *NLRC5*
> falls only −0.6553 at **7/9 sign agreement** — so `K-38-B0` fails and the arm is **NOT EVALUABLE**.
> **But the informative part is why: *NLRC5* reads 10.4587 with no interferon, far above the floor, so
> Sim 36's blocker (the gene at 0.483 / 0.689 TPM without IFNα) DOES NOT APPLY in endothelium. The
> IFN-low question is now blocked by REAGENT QUALITY, not by the detection floor.** Everything computed
> downstream of the failed gate is recorded in `L-V34-NLRC5-IFNLOW` **explicitly as not-evidence** and
> may not be quoted as a result. The third context arrived **by my own error** (point 5) and is a
> **gain of function**: re-read post-hoc, it is the **sufficiency half** of Sim 36's necessity result,
> and its TDMa arm is the strongest single observation of the night — **the interferon programme falls
> (−1.718, 6/6 sign agreement) WHILE the class-I module rises (+2.086), which no bystander effect can
> produce.** `L-V34-NLRC5-FUNC` **0.85 → 0.88 only**, because the arm is post-hoc, the species is mouse
> melanoma (P4), and **`K-38-E1` FIRES in the in-vivo arm**, costing the row its only in-vivo leg.
> **The parent `L-V34-NLRC5` is UNCHANGED at 0.65 and was not re-run.**
>
> **4. PRIORITY 3 IS ANSWERED AND THE ANSWER IS A REFUTATION OF THIS LANE'S OWN NIGHT-13 CLAIM.**
> `L-D1-LOADING-SPLIT` demanded a CIC-DUX4 perturbation series none of nights 11–13 touched; GSE295623 /
> GSE295624 are that series, and **`K-39-B1` FIRES in both arms** — the loading and heavy-chain panels
> are **the same** in arm A (+0.47 against a required ≤ −20.0) and the heavy chains fall **further** in
> arm B (+20.56, right magnitude, wrong sign). **0.50 → 0.20.** Two things keep it off zero and both are
> in the row: **HEK293T does not express the immunoproteasome** (*PSMB8* absent from both tables,
> *PSMB9* below floor), so **night 13's top two loading genes are not in tonight's panel** and the
> refutation is **silent on the immunoproteasome half**; and `K-39-D1` **does not fire**, making this the
> **first CIC-DUX4 perturbation series in this lane free of the compositional confound that wrecked
> nights 11 and 13** — which is why the refutation counts at all. ⚠ **And GEO is now enumerated for this
> question (`L-D1-GEO-EXHAUSTED`): a third night on this axis cannot come from GEO.**
>
> **5. THREE OF MY OWN CRITERIA WERE DEFECTIVE TONIGHT, EACH IN A NEW WAY, AND NONE WAS RE-CUT.**
> Recorded in full in `L-METHOD-GATE-SITING`: **`K-39-A0` was NOT EVALUABLE BY CONSTRUCTION** (floor
> sited on the control group of a gain-of-function design, where the targets are *supposed* to be
> absent — *ETV4* EV median −1.261); **`K-38-C0` FAILED 3/3 because I pre-registered the wrong
> perturbation DIRECTION** (GSE233194's one-line `overall_design` says "Nlrc5 targeting sgRNA"; its
> **title** says *"Targeted demethylation and **activation**"*) — **the adequacy gate caught it, which is
> the gate working**; and **`K-38-D1` is DIRECTION-BLIND** for the same reason and is reported FIRED 3/3
> as declared, with the inversion stated. **The amendment `K-39-A0'` moves the floor's SITE and nothing
> else — bar and every downstream threshold unchanged — and both evaluations are kept, as night 8 did
> with `K-24-B1`.** ⚠ **Sim 39 arm C failed `K-39-A0` ON THE MERITS (−1.328 / −1.473 / −0.641 against
> −2.000); the bar was NOT re-cut and the arm is reported post-hoc, NOT EVALUABLE, and is not a night on
> any lead.**
>
> **6. THE DISCLOSURE WITH THE LONGEST REACH IS NOT A CRITERION DEFECT.** `MIN_PANEL_GENES = 2` **passed**
> in Sim 39 (4 genes scored) while the panel's **composition** changed out from under the comparison —
> the two genes that carried night 13's result were gone. **A panel-size minimum does not protect against
> the specific genes that carried the prior result dropping out.** No threshold was moved on this; it is
> written down so the next panel comparison declares **gene-level**, not count-level, adequacy.
>
> **K1, for the THIRTEENTH consecutive night: immune-infiltrate data on the index phenotype does not
> exist, and nothing tonight touched it.** `L-W1-K1-bound` remains a bound at **P1**, not a resolution.
> **Say so; do not model around it.**
>
> **Decisions taken alone tonight** (the owner was asleep and the standing mandate forbids stopping to
> ask): **(a) no ADR minted** — next free number remains **0031**; the two candidate subjects (the
> positive-side-census pattern for distinguishing a registry absence from a registry block, and the
> gate-siting rule) are **governed by ADR-0026 and ADR-0030 as they stand**, and nights 11, 12 and 13
> each declined to mint one for the same reason, so they are recorded as register rows and in
> `handoff/HANDOFF.md` instead of as framework changes. **(b) `CLAUDE.md`'s tazemetostat date was NOT
> edited** — see point 7. **(c) GSE203384 / GSE203430 supplementary files were deliberately not
> downloaded** (1.7 GB to confirm a design stated in its own metadata). **(d) Sim 39 arm C was kept in
> the write-up as post-hoc descriptive rather than deleted**, because its *ETV4* numbers reconcile a
> night-9 anomaly. **(e) Night 13's `sims/00-INDEX.md` rows were MOVED, verbatim, and the move is
> recorded in the file itself.** Night 13's two rows were not missing — they were appended to the end of
> the **"Forward / next runnable steps"** bullet list near the top of the index, **with no night heading
> and no table header**, so they rendered as orphaned pipe-rows inside an unrelated list. Night 14 had
> drafted its own paraphrase of both rows and **discarded it**: rewriting another night's record of its
> own run is worse than a misplaced heading. **Under standing mandate item 5 this is recorded, not
> quietly fixed** — and the transferable part is that **night 13's handoff listed
> `sims/00-INDEX.md (sims 36, 37)` under "Files written tonight", which was true of the diff and false of
> the document. A file-touched list is not a placement check.**
>
> **7. PERISHABLE STATUS RE-VERIFIED LIVE (2026-12-26), AND IT DOES NOT FULLY CORROBORATE OUR OWN NOTE.**
> openFDA `drug/drugsfda.json`: **NDA211723, EPIZYME INC, TAZVERIK → marketing_status "Discontinued"**,
> last approved submission SUPPL 5 (AP 2024-08-13), **no 2026 withdrawal submission in the API**.
> ClinicalTrials.gov v2: **NCT04225429** and **NCT03874455** expanded access → **NO_LONGER_AVAILABLE**
> (both upd 2026-07-02) · **NCT02875548** long-term safety → **TERMINATED** (2026-10-28) ·
> **NCT04204941** → **TERMINATED** (2026-01-07) · **NCT05023655** → **TERMINATED** (2026-12-10).
> **But openFDA `drug/label.json` still serves a TAZVERIK label with effective_time 20260429 listing BOTH
> indications intact**, and `drug/ndc.json` gives marketing_end_date **2029-04-30** (a forward-dated
> listing expiry, not a withdrawal). **So: the SUBSTANCE of CLAUDE.md's note — tazemetostat is no longer
> a live US option — is supported. The DATE "2026-03-09" and the characterisation "indications were
> withdrawn" are NOT corroborated by any of the four endpoints queried, and the 2026-04-29 label is
> inconsistent with a March-2026 indication withdrawal unless the label index is stale. Recorded and
> flagged; NOT edited, because night 14 cannot establish the correct date.** ⚠ Separately verified:
> **NCT07854639** is *"Zeprumetosta … Relapsed or Refractory Cutaneous T-Cell Lymphoma"*, **PHASE2,
> NOT_YET_RECRUITING** — **not a sarcoma study, and it changes no feasibility band here.**
>
> **What night 15 should do, in priority order, is in `handoff/HANDOFF.md`. Do not re-probe LINCS for
> A673, do not query another large panel for `L-V4-FHV1`, do not re-list repositories for
> `L-D1-MHCI-chromatin`, and do not re-run a spent CIC-DUX4 series to manufacture a second night.**

> ### Night-13 status (2026-12-26) — read before quoting any row in this file
>
> **Two sims (36, 37), six register rows, ONE kill, ONE lead raised, ONE lead lowered, no new ADR,
> NO promotions, and NOTHING SENT TO THE OWNER.** The two `OWNER-READY` rows — `L-W1-K3` and
> `L-V34-HLAB` — were **not re-run and are unchanged**. **Tonight's archive.org input was NOTHING**
> for the sixth consecutive night (18 items, all the same bulk machine-written "Second Medical
> Opinion (2027)" guide series; logged in `handoff/input-triage.md`).
>
> **The two owner decisions night 12 closed are NOT re-listed. Neither is open.**
>
> **1. THE ELEVEN-NIGHT CRITERION WAS EXECUTED, AND IT DID NOT FIRE — OFF-LINEAGE.** `L-V34-NLRC5`'s
> kill criterion has read *"STILL never tested"* in this file on ten consecutive nights. Tonight
> **LINCS L1000 was found to hold *NLRC5* CRISPR knockouts in ten human cancer lines and GEO to hold
> a 48-sample paired siRNA knockdown series**, and the criterion was run. In the one condition where
> the knockdown is verifiable, **all nine class-I module genes fall with complete sign agreement,
> module median −0.8307 against a flat housekeeping panel, at the 0.00th percentile of a
> 10,000-draw null** — *TAP1* and *PSMB9* included, which is what the criterion names.
> **The row goes 0.60 → 0.65 and no further**, because: the cell is a **pancreatic β-cell line
> (P3/P4)**, there is **no sarcoma-model perturbation anywhere in the registries searched**, and
> **three of four conditions were NOT EVALUABLE** because *NLRC5* is below the detection floor
> without interferon. **The mechanism is now tested. The sarcoma claim is not.** Those are written
> as two separate rows (`L-V34-NLRC5-FUNC`) on purpose.
>
> **2. THIS LANE'S STRONGEST CAUSAL POSITIVE FELL, ON ITS OWN CAUTION.** `L-D1-CAUSAL` **0.45 →
> 0.25**. Night 11's three headline numbers reproduce **to the fourth decimal** — and under a
> statistic invariant to the compositional artefact night 11 itself flagged, the module rise is
> **+1.403 percentile points against a +2.000 bar with p = 1.0000**. ⚠ **And night 11's caution was
> anchored to the wrong reference:** its five housekeeping genes are at the 9.52nd percentile of the
> transcriptome-wide contrast but **completely ordinary for their expression class (51.8)**. A
> caution can be right to raise and wrong to measure that way.
>
> **3. A CONSTRAINT THAT BOUNDS A WHOLE RESOURCE FOR THIS LANE.** `L-L1000-XPR-SELFCONTROL`: across
> **133 signatures and 80 genes**, an L1000 CRISPR-KO signature **does not register its own knocked-
> out gene** (median self-percentile **49.7**, where 50 is zero sensitivity). Any future use of LINCS
> CRISPR signatures in this register must carry it. `K-36-F1` **stays FIRED as declared and was not
> re-cut**; what changes is how much it may mean.
>
> **Three new threshold / method disclosures, taking the lane's running count to ELEVEN.**
> **NINE** — `K-37-C1` is **unpowered by construction**: FPKM pins the median-of-ratios size factor
> to exactly **1.00000**, so the leg could not have moved anything. **TEN** — percentile rank is
> **compressed at both ends**; *ACTB* at the 99.80th percentile cannot show a fall, which is why the
> expression-matched leg exists. **ELEVEN** — `K-36-D1` is a criterion whose **comparison does not
> exist in the data**: a baseline-vs-induced test cannot run when the gene is expressed only in the
> induced state. **No declared threshold was moved in any of them.**
>
> **A provenance disclosure worth carrying.** For **20/20** LINCS signature files the **sha256 and
> md5 recorded in the SigCom metadata differ from the bytes served**, while the **in-session md5
> equals the S3 ETag for 20/20**. The transfer is intact and the published checksums describe some
> other serialisation. **Had they been transcribed, the manifest would have asserted bytes this
> session never received** — ADR-0027's rule earning its keep.
>
> **K1, for the TWELFTH consecutive night: immune-infiltrate data on the index phenotype does not
> exist.** Not "has not been found" — does not exist. **Nothing was modelled around it**, and it is
> the reason tonight's positive cannot be read as an immune-visibility claim for this phenotype.
> ### Night-12 status (2026-12-25, evening) — read before quoting any row in this file
>
> **One sim (35), four register rows, NO kills, NO promotions, NO new ADR, and NOTHING SENT TO THE
> OWNER.** The two `OWNER-READY` rows — `L-W1-K3` and `L-V34-HLAB` — were **not re-run and are
> unchanged**. **No lead's confidence moved in either direction**, which on this night is the honest
> report rather than a quiet one. Night 12 first executed the **two owner decisions** this lane has
> carried since night 7 and correctly refused to make for itself. **Both are now CLOSED and night 13
> must not re-list them as outstanding.**
>
> **1. `protocol-v5` is WRITTEN (`simulation-output/protocol-v5.md`).** The ADR-0020 §3 user gate
> was lifted by the owner. v5 is **incremental over v4**, preserves baselines v1–v4 unrewritten
> (ADR-0022), and states up front exactly what changed **including everything weaker or retracted**.
> **It exists because v4 is misleading, NOT because anything cleared a breakthrough bar — nothing
> has, and v5 says so in its first paragraph.**
>
> **⚠ What v5 quotes from this file, and the ceiling it was held to.** Every row entered **at its
> current confidence and no higher**: `L-D1-MHCI` 0.90 at **two** nights; `L-RC-ENPP3` as
> **Ewing-selective** with its D1 arm **dead**; `L-V4-FHV1` (a) 0.80 on **one** independent night
> from a panel with **no sarcoma line of any kind**; `L-D1-CAUSAL` 0.45 with its **three
> non-optional cautions**; `L-D1-MHCI-chromatin` 0.55 and **structurally possibly un-promotable**;
> `L-V34-NLRC5` 0.60 after two backwards nights. **The two `OWNER-READY` rows are reproduced with
> all six of their mandatory cautions, and `L-W1-K3` is stated as a NEGATIVE RESULT AND A DESIGN
> CONSTRAINT in the first sentence of its section**, as ADR-0026 requires.
>
> **2. `supplementary-pulsed-adjunct/regimen-timing-analysis.md` is REVISED to disease level, not
> retracted** — the owner's choice, against the recommendation to retract, accepting that it may end
> up thin. **It is thinner, and the document says so plainly rather than padding.** The CYP3A4
> pharmacology is kept; **every reference to an individual is removed, not softened.**
>
> **⚠ TWO ATTRIBUTION CORRECTIONS OWED TO NIGHT 11, found by clearing its `[VERIFY]` tags against
> live NCBI (2026-12-25).** All four night-11 PMIDs resolve, carry no retraction publication type,
> and support what was attributed to them — with two exceptions that must be carried:
> - **PMID 34413129:** night 11 wrote that the high-*SLFN11* recurrent-Ewing PDOX was *"rescued by
>   BCL-xL inhibition"*. The abstract says BCL-xL inhibition increased TAL + IRN sensitivity **in
>   *SLFN11*-positive resistant tumour cells** — **it does not say the PDOX itself was rescued.**
> - **PMID 41883956:** night 11 wrote *"agents not named in the abstract"*. **Trabectedin IS named**
>   for the salvage sub-cohort (n = 22); the **neoadjuvant** agents are not.
>
> **What the clearance does and does not do:** full text was **not** read. It clears claims wholly
> contained in the abstract (ADR-0020 §2) and **nothing more** — any claim needing a figure, a
> methods detail or a supplement stays `[VERIFY]` and none was made.
>
> **A decision taken with nobody available to consult, and recorded as a decision: NO new ADR was
> minted tonight.** Exercising the ADR-0020 §3 user gate is the gate **working as designed**, not a
> framework change; the SCOPE-driven revision is governed by **ADR-0028**; the era handling by
> **ADR-0022**. Minting an ADR for any of the three would be ADR inflation, the same reasoning
> night 11 applied to the pseudocount clarification.
>
> **PRIORITY 1 WAS EXECUTED (Sim 35) AND IS PARTLY MET — the part that was met is not the part the
> lead needed most.** The source change itself worked: GDSC 8.5 × DepMap 24Q4 is independent of
> CellMiner/NCI-60 on **provider, panel, assay and expression source**, and the **TOP1 positive
> control replicated emphatically** (+0.4852, 3/3 at p < 1 × 10⁻²⁷) — **including, for the first time
> in this lane's history, in SARCOMA LINES, where it is stronger** (rho_sarcoma +0.7838, 3/3
> significant across 25–28 lines; NCI-60 has zero sarcoma lines). **But the index class could barely
> be tested: GDSC release 8.5 contains exactly ONE adequately-screened interstrand crosslinker, and
> it sits in the arm whose positive-control gate failed.** **So arm (a) does NOT get a second
> independent night from this run and was deliberately not raised.**
>
> **⚠ THREE THINGS FROM SIM 35 THAT THE NEXT NIGHT MUST NOT GET WRONG.**
> 1. **Night 11's "the confound does not exist" is SOURCE-SPECIFIC.** It does not exist in NCI-60
>    (−0.0073 / +0.0080, p ≈ 0.95, n = 60); **it does exist in GDSC (+0.16 / +0.17, p ≈ 10⁻⁵,
>    n ≈ 714).** Write it as *"does not exist in NCI-60"*. The association survives residualisation
>    in both panels, so this deflates the framing and not the finding.
> 2. **Sim 35's first execution emitted TWO FALSE "does NOT fire" verdicts**, from an empty class
>    read as a pass (`NaN <= band` is `False`) and a Python truthiness bug (`0.0 or 1.0` → 1.0).
>    **Both are recorded in `RESULTS.md` §5 rather than quietly corrected, because a false "does not
>    fire" is the most dangerous output this lane can emit.** No declared threshold was moved.
> 3. **Threshold disclosure number EIGHT: `K-35-A0`'s "≥ 3 compounds at p < 0.05" was UNREACHABLE in
>    GDSC1 by construction** — only 2 adequate TOP1 compounds exist there. **Reported as declared and
>    NOT re-cut**; the script now also prints `bar_attainable` so the nature of a gate failure is
>    distinguishable from a biological one. **Same class of error as night 11's ADD-1.**
>
> **PRIORITY 2 WAS NOT STARTED.** A ***NLRC5* perturbation in a sarcoma model** — ENCODE/ReMap
> perturbation registries, Connectivity Map / LINCS, and non-DepMap Ewing/round-cell CRISPR deposits
> remain **unsearched**. It is **not blocked** and it is the first thing night 13 should do.
>
> **K1, for the ELEVENTH consecutive night: immune-infiltrate data on the index phenotype does not
> exist.** Not "has not been found" — does not exist. **Nothing was modelled around it.**

> ### Night-11 status (2026-12-25) — read before quoting any row above
>
> **Three sims (32, 33, 34), eleven register rows, three kills, one partial reversal of a kill,
> no new ADR, and NO promotions. Nothing was sent to the owner.** The two `OWNER-READY` rows —
> `L-W1-K3` and `L-V34-HLAB` — were **not re-run and are unchanged**.
>
> **Tonight's archive.org input was NOTHING.** 18 items, all machine-written "Second Medical
> Opinion (2027)" patient guides, all excluded; logged in `handoff/input-triage.md`, which also
> now records retrospectively that nights 8, 9 and 10 reported the same verdict in the handoff and
> never added a row there.
>
> **Three wordings in this file are now wrong and must not be quoted as written.**
> 1. `L-RC-ADENO-D1`: **"the whole adenosine-generating route is suppressed on the D1 branch"** —
>    *ENTPD1* and *NT5E* do **not** separate from Ewing (δ −0.375, p = 0.486, both). Write it as an
>    ***ENPP1*** claim.
> 2. `L-RC-ADENO-D1` / night 10: the ***ADORA2B*** observation does not replicate against a Ewing
>    comparator. Do not carry it, and do not replace it with *ADORA2A* — two assays disagree on
>    which receptor is even present.
> 3. `L-V34-NLRC5`: ***NLRC5* is LOW in this family, not LOWEST.*** In CIC01/CIC02 *PSMB9* and
>    *PSMB8* are both lower, and in EWS-FLI1-vs-BCOR-CCNB3 primary tumours *NLRC5* is flat
>    (δ −0.100, p = 0.839) while *B2M* and *TAP1* separate strongly.
>
> **Priority 4 was met on the provider axis and not on the claim.** `L-D1-MHCI-chromatin`'s third
> night needed a different provider; three series new to this repository were run and none is
> GSE248040/GSE248117. But all three are **expression** series, and the row's premise is about
> **chromatin**. The row therefore stays `CORROBORATED` and is **deliberately not promoted** — and
> the honest statement is that it may be **structurally un-promotable on current public data**,
> because night 8 verified that CIC-DUX4 repressive-mark chromatin does not exist outside the one
> series. That is the ifosfamide category, not a search failure.
>
> **Three threshold disclosures tonight, taking this lane's running count to seven.** ADR-0030
> governs declaring them; none of these was caught by declaring alone.
> - **ADD-1 (Sim 32):** the declared `p < 0.05` is **unreachable at 3 v 3** (exact two-sided MW
>   floor = 0.1), so Part C structurally could not return a strong verdict for any gene. `K-32-D1`
>   is therefore decided by **Part D alone**, and Part C reports direction and magnitude only.
> - **ADD-2 (Sim 32):** the housekeeping gate (|δ| ≥ 0.90) **fails in two legs for two opposite
>   reasons** — a genuine rank separation in leg B (*TBP* δ +0.918) and near-unsatisfiability in
>   leg C, where at 3 v 3 **every** non-overlapping split gives δ = ±1.000. Reported **both ways**
>   and neither was picked. **Night 10 used a MAGNITUDE bar and passed; tonight's is a RANK bar and
>   does not — both are true of the same data.**
> - **ADD-3 (Sim 34):** `K-34-B2`, the drift control, **cannot fire when its housekeeping reference
>   collapses.** Anchored to night 9 (housekeeping −0.2356), it faced housekeeping at **−1.301**,
>   where a module median of −0.99 would still have "passed". **Not re-cut after the fact** — it is
>   reported as declared, with the reading stated both ways.
>
> **The pseudocount finding, and the decision taken about it.** Night 10 used +1 and tonight
> declared +0.5; the same *ENPP3* comparison reads **−6.673 vs −7.419**. ADR-0030 §1 already
> covers it — a pseudocount is part of the contrast statistic — so this is handled as a
> **clarification to §0 and `CLAUDE.md` §4, not a new ADR**. **No night-10 figure is retracted.**
>
> **K1, for the tenth consecutive night: immune-infiltrate data on the index phenotype does not
> exist.** Not "has not been found" — does not exist. Nothing tonight changes it, nothing was
> modelled around it, and the bound from night 8 (`L-W1-K1-bound`, cytotoxic lymphocytes present
> in the round-cell family, one rung down the Directness ladder) is the most that can be said.
>
> **`protocol-v5` remains gated and unwritten (ADR-0020), and SIX nights of results now sit
> outside any protocol version** — nights 6–11. What is specifically waiting on it is listed in
> tonight's `handoff/HANDOFF.md`. **⚠ SUPERSEDED on night 12 — see the night-12 block, which precedes the
> night-11 block above; the gate was lifted and `protocol-v5.md` was written.**

> ### Night-10 status (2026-12-25) — read before quoting any row above
>
> **Three sims (29, 30, 31), eleven register rows, three kills, one seven-night stall partly
> lifted, one framework ADR (`ADR-0030`), and NO promotions. Nothing was sent to the owner.**
> The two `OWNER-READY` rows — `L-W1-K3` and `L-V34-HLAB` — were **not re-run and are unchanged**.
>
> **Four wordings in this file are now wrong and must not be quoted as written.**
> 1. `L-RC-ENPP3`: **"round-cell-selective" → "Ewing-selective".** Eight CIC-DUX4 samples from
>    three providers read at or indistinguishable from zero.
> 2. `L-RC-PARP-TOP1`: the **compound list below rank three is estimator-dependent.** Write the
>    row as a class claim. Irinotecan enters GDSC2's top five only under the `mean` contrast.
> 3. `L-RC-PARP-TOP1` / night 9: **"night 8's deltas are implementation-specific" → "estimator-
>    specific".** They reproduce to four significant figures under `median`/`median`
>    (`L-RC-SELECTIVITY-ESTIMATOR`). **Do not retract night 8's figures.**
> 4. `L-V34-NLRC5`: **"the most suppressed presentation node" is relative to a NON-EWING
>    comparator.** Against Ewing it is not suppressed at all (log₂FC −0.075, p = 1.000).
>
> **The methodological finding of the night, and it generalises (`ADR-0030`):** two of this
> lane's own scripts implemented "the same" selectivity quantity and **neither wrote down the
> summary statistic it took**, which cost night 9 an adequacy-gate failure. Separately, Sim 29's
> pre-registered dead-probe guard caught an *ENPP3* array probe with a **total range of 0.130
> log₂ across 31 samples** — without it, Part A would have reported the right conclusion from an
> uninterpretable measurement. **A free choice — estimator, threshold or detection floor — must
> be declared in the script before the run.**
>
> **`L-V4-FHV1` after seven nights: the block is re-characterised, not merely moved.** Melphalan
> and bendamustine are **answered** (+0.594, +0.428); carmustine is **answered null** (+0.225,
> p = 0.084); **ifosfamide cannot be answered by any plate, because no plate activates it.** That
> is the same category as night 8's verified absence of CIC-DUX4 repressive-mark chromatin — stop
> listing repositories for it.

> **L-W1 night-3 summary.** Arm A as natural biology is **killed** (K0(a) fired on three independent
> lines). Arm B is **stalled** above the synapse timescale. **K3 did not fire at tissue resolution** and
> produced the night's one positive result: a *quantitative* demonstration that V4's existing missing-self
> + NKG2D-ligand AND-gate is **necessary**, where the catalog previously carried it only qualitatively.
> **K1 (misapplied premise) is unresolved and is the top gap** — it needs immune-infiltrate data on this
> tumour, which does not exist. Full write-up: `sims/12-lw1-watchdog-accumulation/RESULTS.md`.
>
> **One of the owner's two discriminating conditions does not discriminate.** The brief predicted sparse
> encounters would separate the arms; it separates Arm A only from Arm B-**local**, because Arm B-**target**
> is *cumulative* rather than *continuous* and fires slightly more often than the counter under sparseness
> (0.611 vs 0.518). Effector turnover is the only genuine discriminator. Recorded here so it is not
> carried forward uncorrected.

> **L-W1 night-4 summary (2026-12-20).** The register named one move that could shift
> `L-W1-K3-suff` off 0.25 — re-run K3 at single-cell resolution — and that move was made.
> **It fired the kill criterion rather than lifting the confidence.** `L-W1-K3-suff` 0.25 → **0.10**;
> the AND-gate's false-positive share goes **1.9% (bulk) → 5.2% (single-cell), 2.79×**, and
> **cardiomyocytes** and **esophageal basal cells** — a stem/progenitor compartment — sit in the
> attacked quadrant with HLA-E low. **Both L-W1 arms therefore fail on discrimination**, which the
> night-3 brief pre-registered as the consequence of K3 firing. **The necessity result went the other
> way and is now `CORROBORATED`** across two independent nights (`L-W1-K3` 0.90 → 0.92), and the gate
> demonstrably rescues the owner's three first-named worries — neurons 8/8, hepatocytes 1/1, memory
> lymphocytes 6/6. **K1 is still unresolved and still gates the frame.**
> Full write-up: `sims/15-lw1-k3-singlecell/RESULTS.md`.
>
> **Night-4 V3 summary.** The register's "best candidate for night 4's main simulation" — EZH2/PRC2 →
> SLFN11 — was run as Sim 14 and **largely killed on the Ewing-like branch**, by its own stated kill
> criterion, while opening a **driver contingency** the catalog did not carry: Ewing lines are
> SLFN11-high with open, PRC2-free chromatin at the locus, and the three CIC-DUX4 lines are
> SLFN11-null. An **unanticipated positive** came out of the same control panel (`L-V34-HLAB`).
> Full write-up: `sims/14-ezh2-slfn11-chromatin-axis/RESULTS.md`.

**Do not backfill this table from earlier nights' artifacts.** Nights 1 (2026-12-18) and 2 (2026-12-19)
were verification, triage and governance work — they ran no in-silico simulation and produced no lead with
a per-night confidence, so there is nothing to enter that would not be invented. The rows above are the
register's **first** entries, from night 3, the first night to run a bolder-in-silico simulation under
mandate item 3.

> **Note on `KILLED` after one night.** The multi-night rule governs **promotion** — nothing reaches the
> owner on one night. It does not govern **refutation**: a kill criterion that fires, fires. Keeping the
> row is the point (see the status table above).

---

## Candidate leads awaiting their first simulation

Named here so the next night has a starting queue, **not** as entries in the register above — none has a
confidence yet, and none may be reported to the owner.

| Candidate | Why it is a candidate | What the first in-silico attack would be | What would kill it |
|---|---|---|---|
| **p300/CBP catalytic vs bromodomain** | protocol-v4's headline multi-vector node may rest on a pharmacology conflation: the CIC-direct evidence is for **catalytic HAT** inhibition while every clinical-stage asset is a **bromodomain** inhibitor | Separate the two pharmacologies against the CIC-direct data; structural/binding work on the two site classes | If the catalytic and bromodomain routes converge on the same downstream transcriptional effect, the conflation is harmless and the node survives intact |
| **EZH2/PRC2 → SLFN11 → chemo-sensitivity maintenance** | the one Era-B mechanism spine that **cleared** the ADR-0020 gate (Gardner, PMID 28196596) | Chromatin/expression reanalysis for H3K27me3 over *SLFN11* in round-cell sarcoma data; test whether the SCLC axis transfers | SLFN11 not expressed, or no H3K27me3 gain over the locus in available sarcoma data |
| **Persister / GPX4 ferroptosis** | now has its first **lineage-proximate** support (GPX4/FSP1 in Ewing) rather than SCLC-only transfer | Dependency and expression mining in Ewing/round-cell lines; FSP1 as the bypass axis | Ewing/round-cell lines show no GPX4 dependency above background |
| **BCOR-altered sarcoma therapeutics** | **D4 is now 0.306 and TIED with D1, not leading** (corrected 2026-12-19, Sim 13) — still the largest unexamined branch under D4, but the branch carries less posterior weight than when this row was written | Literature + dependency mining for the BCOR-altered branch specifically | BCOR-altered biology offers no therapeutic node distinct from what the catalog already carries |
| **SLFN11 alkylator-axis gap** | **every** cited SLFN11→sensitivity result is TOP1/PARP/platinum — **never alkylators**, which is what actually worked in this patient (FH-V.1) | Reanalyse public SLFN11-vs-drug-response data restricted to the alkylator class | SLFN11 shows no association with alkylator sensitivity — which would undercut the whole §4 spine for *this* patient |
| ~~**L-W1 — "three strikes"**~~ **RUN on night 3** — see the register above and `sims/12-lw1-watchdog-accumulation/` | — | — | — |

---

## L-W1 — the watchdog "three strikes" question (owner-originated, queued for night 3)

**Status: RUN on night 3 (2026-12-19) → `sims/12-lw1-watchdog-accumulation/`.** The brief below is kept
**verbatim as the pre-registration** — it states the arms and kill criteria that were fixed *before* the
run, which is what makes the result auditable. **Read the register rows above for the outcome**; in short,
**Arm A (natural) is KILLED, Arm B is STALLED above the synapse timescale, K3 did not fire at tissue
resolution**, and one of the two named discriminating conditions turned out not to discriminate.

### The owner's question, verbatim
> "if sarcoma is in the infinite loop of not raising a signal back to the watchdog, and the watchdog
> theoretically goes away and comes back again to the radio silence, can we perhaps in the watchdog vector
> try to find means how the watchdog keeps track of this? Like 3 strikes you are out kind of thing"

### Where it belongs in the catalog — ANSWERED (this part was done 2026-12-19)

**The watchdog vector already exists: it is V4 "Immune Watchdog", one of the four fixed attack vectors
(golden rule #8).** This lead works **inside V4** — it is explicitly **not** a fifth vector and not a
parallel structure. Specifically it extends:
- `simulation-output/v4-immune-watchdog/immune-watchdog-expansion.md` (ADR-0006), **Module C — "NK
  surveillance, exhaustion, and stress-ligand evasion"**, and its **Forward Hypothesis 1**, "NK-first
  missing-self + ligand-side de-repression in MHC-I-low".
- `v4-summary-v3.md`, where **"NK missing-self exploitation" is already the Rank-1 V4 candidate** — a
  framing/sequencing priority rather than a new agent.

**What the catalog already has:** missing-self/KIR/NKG2A/NKG2D-ligand logic is well developed and is V4's
top-ranked framing; the post-chemo MRD window and NK-first sequencing are established (Sims 4+5, ADR-0021).

**What it does NOT have — the actual gap, and it is a real one.** A targeted search of the V4 files and
`docs/` found **no treatment anywhere in the repo of accumulation across repeated encounters**: nothing on
**NK education/licensing thresholds**, nothing on **hysteresis or integration over encounters**, and
nothing framing surveillance as anything other than a **single-encounter decision**. "Memory-like NKG2C+"
appears exactly once (`v4-summary-v3.md`), and only as a *cell-product option* (alongside cord-blood NK),
**never as a counting or memory mechanism**. So the owner has identified a genuine blind spot in V4's
framing, independent of whether the mechanism turns out to exist.

### The reading to test
The tumour never raises the signal the watchdog expects (antigen presentation / MHC-I loss — the "radio
silence"); the surveilling cell disengages; it later re-encounters the same silence; **nothing accumulates
across those encounters**, so the loop never terminates. The question: does a counting or memory mechanism
across repeated non-signalling encounters **exist**, or could one be **engineered**?

### The two arms — test them AGAINST EACH OTHER, not in isolation (owner addition, 2026-12-19)

The owner's second thought: the watchdog **may not count occurrences at all, but instead wait long
enough**. L-W1 therefore has **two competing arms**, and the night's job is to discriminate between them —
not to confirm either.

| | **Arm A — discrete counting** | **Arm B — dwell time / persistence** |
|---|---|---|
| **Rule** | *n* separate non-signalling encounters ("three strikes") | one continuous or cumulative period of silence past some duration is *itself* the trigger |
| **State required** | a counter that **survives disengagement and re-encounter** — the hard requirement | **no counter**: only continuous or integrated exposure |
| **Where state lives** | must persist in the effector cell (or the niche) between encounters | can be purely kinetic, within a single engagement |
| **Engineering cost** | higher — needs durable, resettable memory | lower — a timer/integrator is a simpler circuit |

**Why this is genuinely useful rather than a restatement: the arms come apart, and in named conditions.**
They make **different predictions** exactly when (a) **encounters are sparse** — a timer keyed on
continuous exposure never fires if contacts are brief and widely spaced, whereas a counter still
accumulates; and (b) **the same silent cell is met by different effector cells** — a per-cell counter never
reaches threshold because each effector starts at zero, whereas cumulative dwell time across the population
does accumulate on the *target*. **These are the discriminating experiments. Design the simulation around
them.**

**Where to start, and why it may already be solved at a shorter timescale than the owner's framing
assumes:** established timing behaviour in immune surveillance — **kinetic proofreading**, **serial
engagement and dwell times**, **NK immune-synapse duration**. Arm B may already exist as real biology at
the seconds-to-minutes scale, in which case the open question is not "does a timer exist" but "can its
threshold be retuned, and does anything integrate it over hours-to-days". **Establish the native timescale
before assuming a new mechanism is needed.**

### The specificity problem — FIRST-CLASS, not an appendix (owner addition, 2026-12-19)

The owner raises this himself and it is to be treated as a **co-equal part of the lead**. **Any rule keyed
on silence or slowness fires on quiescent and slow-cycling normal tissue.** Healthy cells that naturally
divide slowly meet the same criterion, and we do not want them killed:

- **stem-cell niches** · **hepatocytes** · **neurons** · **memory lymphocytes**
- normal tissue that is **legitimately MHC-low**, including **immune-privileged sites**

So the question is **not only whether the mechanism can exist, but whether it can discriminate at all.**
A perfectly functioning three-strikes or timeout rule that cannot tell a silent tumour from a silent
hepatocyte is not a therapeutic lead — it is a description of autoimmunity.

**What the night must produce on this, concretely:**
1. **The second signal / coincidence requirement** that separates a silent tumour from a silent healthy
   cell. Candidates to assess (not a conclusion): stress-ligand co-presentation (MICA/B, ULBP) as an
   AND-gate on top of missing-self; proliferation or metabolic markers; neoantigen or DAMP context;
   tissue-restricted licensing; a local-niche permission signal. **An AND-gate is the shape of the answer
   if there is one** — silence alone is necessary but must not be sufficient.
2. **The expected false-positive burden on normal tissue**, stated explicitly — which tissues, roughly what
   magnitude, and whether it is survivable. A number or a range with its basis, not "there may be toxicity".
3. **An honest verdict.** "No discriminator exists" is a **publishable finding and a legitimate output.**

> **Note this is a kill criterion in its own right, for BOTH arms simultaneously** — not a caveat attached
> to one of them. If silence cannot be distinguished from benign quiescence, then Arm A and Arm B both fail
> together regardless of how elegantly either counts or waits, and regardless of what the licensing
> literature says. **Report it as the result, not as a limitation paragraph at the end.**

### What night 3 must establish, in order
1. **Is this already answered in the literature?** Say so plainly if it is, and **say whether the answer
   kills the lead.** The prior is that parts are well-studied and must not be re-derived: **NK education /
   licensing** (self-MHC calibration of responsiveness) and **adaptive/memory NKG2C⁺ NK cells after HCMV**
   are established fields. **Note the likely trap:** classical licensing calibrates responsiveness against
   *self*-MHC at a developmental set-point — it is **not** a counter over repeated target encounters, so a
   superficial match to "three strikes" may dissolve on contact with the actual mechanism. Establish that
   before building on it.
2. **Single-encounter vs integrating decision** — is there real evidence for hysteresis, thresholding or
   integration over serial encounters (serial-killing capacity, repeated-stimulation hyporesponsiveness,
   NK "memory" of non-engagement rather than of antigen)?
3. **Where would the state live?** An engineered three-strikes rule needs a physical substrate for the
   count. Candidates to assess: epigenetic marks in the NK/T cell, a surface-receptor set-point, a
   transcriptional circuit in an engineered cell product, or state held *outside* the cell in the niche.
   **If no substrate can hold the count, the engineering half fails regardless of the biology half.**
4. **Run the two arms against each other** on the discriminating conditions named above — sparse encounters,
   and the same silent target met by *different* effector cells. Ask the two questions the owner poses
   explicitly: **which, if either, does the biology actually implement**, and **which is more tractable to
   engineer**? These can have different answers, and that would itself be the finding.
5. **Settle the specificity question (K3) before — not after — concluding anything about either arm.** If
   K3 fires, steps 1–4 are moot and the honest report is "both arms fail on discrimination". Do not
   sequence this last, where it becomes a limitations paragraph.
6. **Then** push the in-silico work as far as computation allows under mandate item 3, with a calibrated
   confidence **per arm** rather than one figure for the lead as a whole.

### Kill criterion — stated before the run, per mandate

**K0 — primary (unchanged, applies to Arm A).** The lead dies if (a) the literature shows NK/T surveillance
decisions are **memoryless with respect to non-signalling encounters** — each encounter evaluated
independently with no persistent state — AND (b) no engineered substrate could plausibly hold such a count
in a deliverable cell product. **Either half alone wounds it:** (a) alone kills the *natural-mechanism*
claim and leaves only the engineered branch; (b) alone kills the *engineering* claim and leaves a
descriptive biology finding with no intervention.

**K1 — the misapplied-premise path (unchanged).** If the tumour's evasion is dominated by a mechanism where
counting is irrelevant — e.g. the watchdog **never engages at all** rather than engaging-and-disengaging —
then the "repeated encounter" premise is wrong and the whole frame is misapplied, however good the counting
biology turns out to be.

**K2 — Arm B specific (new).** Arm B dies if no integrator over silence exists *or can exist* above the
synapse timescale — i.e. if dwell-time sensing is real but strictly **local and non-persisting** (resets
completely on disengagement, integrating nothing beyond a single contact), and no engineered circuit could
extend it. Note the asymmetry worth testing for: **K2 firing does not kill Arm A, and K0 firing does not
kill Arm B.** That is the point of running them against each other.

**K3 — the specificity path, and it kills BOTH arms at once (new, co-equal).** If **silence or slowness
cannot be distinguished from benign quiescence** — if no second signal or coincidence requirement separates
a silent tumour cell from a silent hepatocyte, neuron, stem cell or memory lymphocyte, or from legitimately
MHC-low immune-privileged tissue — then **Arm A and Arm B both fail together**, regardless of how elegantly
either counts or waits, and regardless of what the licensing literature says. **This is a kill criterion,
not a caveat: report it as the result.**

**Neither arm reaches `OWNER-READY` on one night**, however clean the discrimination looks.

### Honest pre-registration
It is entirely possible this resolves to **"the mechanism is known not to exist in the form described, and
cannot be engineered usefully"**. That is an acceptable and valuable outcome and must be reported as such —
**not softened into a forward hypothesis to keep the lead alive.** It is also possible the answer is
"untestable in silico", in which case say that rather than running a simulation that cannot bear on it.
**Do not promote to `OWNER-READY` on one night** regardless of how clean the result looks.

## Register status as of night 3 (2026-12-19) — where tomorrow picks up

**Six rows logged, all from night 3, all `night 1 of their lead`.** Nothing is `CORROBORATED` and nothing
is `OWNER-READY` — by design: the mandate's multi-night gate means **no lead here may be reported to the
owner yet**, however clean it looks. One arm is `KILLED` and one is `STALLED`; those are results, not
failures to promote.

### What a second *independent* night on L-W1 would have to change

Per the independence rule above, re-running Sim 12 unchanged would **not** count. The two axes that are
actually open:

| Axis | The specific move | Which row it tests |
|---|---|---|
| **Data** | Re-run the K3 specificity test at **single-cell** resolution instead of GTEx bulk. This is the only thing that can move `L-W1-K3-suff` off **0.25** — bulk data structurally cannot see an MHC-I-low sub-population inside an MHC-I-adequate tissue, which is the owner's stem-cell-niche worry. | `L-W1-K3-suff`, and by extension `L-W1-K3` |
| **Direction** | Attempt to **falsify** the AND-gate necessity result rather than reproduce it — e.g. find a normal tissue or cell state that is MHC-I-low *and* stress-ligand-high and therefore should be attacked. | `L-W1-K3` |

**Do not** re-log `L-W1-A` as a second night unless new literature appears; it is `KILLED` and the row
stands. **K1 (does the watchdog engage at all) remains unresolved and gates the whole L-W1 frame** — it
needs immune-infiltrate data on this tumour, which does not exist, so it is not advanceable in silico and
should be stated as such rather than modelled around.

---

### The other candidate leads, re-prioritised after night 3

| Candidate | Change after night 3 |
|---|---|
| **p300/CBP catalytic vs bromodomain** | **Largely closed, and in the catalog's favour.** PMID 42229678 was read and does **not** support "every clinical-stage asset is a bromodomain inhibitor" — catalytic HAT inhibitors are in early-phase clinical study. What remains is an **imprecision to fix** (the node should name its pharmacology), not a lead. |
| **EZH2/PRC2 → SLFN11** | **Unchanged and still the strongest spine** — it is the one Era-B mechanism that cleared the ADR-0020 gate, and the Sim 13 correction left the S-gated ranking untouched. **Best candidate for night 4's main simulation.** |
| **Persister / GPX4 ferroptosis** | Unchanged. |
| **BCOR-altered therapeutics** | **Examined on night 3; its kill criterion largely fired** → `bcor-altered-therapeutics-2026-12.md`. What survives is one narrow, cheap experiment: separate the **BCOR** contribution from the **PTCH1** confound on the SHH/vismodegib node (BCOR-altered, PTCH1-wild-type lines). Do that before advancing it past `EXPLORING`. |
| **SLFN11 alkylator-axis gap** | **Unchanged and now more important** — Sim 13 did nothing to it, and it remains the sharpest objection to the §4 spine *for this patient*, since every cited SLFN11 result is TOP1/PARP/platinum and alkylators are what actually worked. |

> Kept verbatim as the night-3 record. **Night 4's re-prioritisation is below, not in place of it** —
> the whole point of this file is that the history is the deliverable.

## Register status as of night 4 (2026-12-20) — where tomorrow picks up

**14 rows, 8 added tonight.** Night 4 is the first night with a **`CORROBORATED`** row and the first
with multiple kills in a single session.

| Status | Rows |
|---|---|
| `CORROBORATED` (≥2 independent nights) | **`L-W1-K3`** — AND-gate **necessity**, 0.90 → 0.92 |
| `KILLED` | `L-W1-A` (n3) · **`L-W1-K3-suff`** (n4) · **`L-V3-SLFN11`**, Ewing-like branch (n4) · **`L-V3-PRC2dep`** (n4) |
| `STALLED` | `L-W1-B` (above the synapse timescale) · **`L-V4-FHV1`** (blocked on PRISM access) · **`L-FH-BCOR2`** (no working positive control exists) |
| `EXPLORING` | `L-W1-A-eng` · `L-W1-B-vs-A` · **`L-W1-K3-rescue`** · **`L-V34-HLAB`** |
| `OWNER-READY` | **none** |

**Nothing may go to the owner.** `L-W1-K3` is the only row with two independent nights and the ladder
requires three. The three kills are *results* and may be written up in the repo, but they are not
promotions and must not be presented as a recommendation of any kind.

### What a third independent night on `L-W1-K3` would have to change

Nights 3 (GTEx bulk, 54 sites) and 4 (HPA single-cell, 155 cell types) are independent on **data** and,
for night 4, also on **direction**. A third night must differ again. The open axes:

| Axis | The specific move | Why it is not a repeat |
|---|---|---|
| **Data** | A third expression source at cell-type resolution — **CZI CELLxGENE Census** or **Tabula Sapiens** (the API responded HTTP 200 in this session's egress probe) — ideally **cell type *within* tissue**, which the HPA per-tissue table could not supply (it 404'd) | different cohort and, critically, removes the cross-tissue pooling that makes night 4 still optimistic |
| **Method** | Score **protein-level** MHC-I instead of transcript — HPA immunohistochemistry, or a surface-proteomics resource | the standing caveat on both nights is that transcript ≠ surface presentation; this is the one move that addresses it rather than restating it |
| **Assumption** | Add the inhibitory inputs the two-signal model omits — **KIR–HLA allotype**, **NKG2A–HLA-E as an explicit NOT-gate**, **SIRPα–CD47** — and re-ask whether the surviving cell types are still attacked | a different null model, not a different dataset. Note HLA-E is **below median in 5 of the 8 survivors**, so an HLA-E NOT-gate is predicted *not* to rescue them — which makes this a real test with a predicted failure |

**Do not re-log `L-W1-K3-suff` as a further night unless protein-level or per-tissue data appear.** It
is `KILLED` and the row stands.

### The other candidate leads, re-prioritised after night 4

| Candidate | Change after night 4 |
|---|---|
| **p300/CBP catalytic vs bromodomain** | Unchanged from the night-3 note: largely closed, in the catalog's favour, with an imprecision left to fix. Sim 14 carried *EP300* and *CREBBP* in its chromatin panel incidentally — both are active loci in A673, which neither supports nor undercuts the node. |
| ~~**EZH2/PRC2 → SLFN11**~~ | **RUN on night 4 → `L-V3-SLFN11`, `L-V3-PRC2dep`, `L-V34-HLAB`.** Killed as a lever on the Ewing-like branch; **open and untested on the CIC-DUX4 branch**, where SLFN11 *is* off. The blocker is concrete and nameable: **no CIC-DUX4 line has any histone ChIP-seq in ENCODE, and DepMap 24Q4 Public carries no methylation matrix**, so neither the PRC2 nor the DNA-methylation explanation can be tested. First move for a future night: a **GEO sweep for CIC-DUX4 ChIP-seq** — `sims/00-INDEX.md` already names **GSE248040** (2024 CIC-DUX4 ChIP-seq) as an unmined resource. |
| **Persister / GPX4 ferroptosis** | Unchanged — not touched on night 4. *GPX4* is an active, H3K27me3-free locus in A673 (incidental, from Sim 14's panel). |
| **BCOR-altered therapeutics** | Night 4 attempted the one surviving cheap experiment — separating **BCOR** from the **PTCH1** confound on the SHH/vismodegib node. **It could not be run to a conclusion** — see `L-FH-BCOR2` in the register above and `sims/16-bcor-ptch1-shh/RESULTS.md`. The experiment is cheap but has **no working positive control in any public dataset**, so the node is neither confirmed nor killed. |
| **SLFN11 alkylator-axis gap (FH-V.1)** | **Promoted into the register as `L-V4-FHV1` and immediately `STALLED`.** It is **not refuted** — it is **not testable in GDSC**, and night 4 established why. Any future "no alkylator association" claim built on GDSC should be rejected on the cyclophosphamide control alone. |
| **NEW — the driver-contingency of the V3/V4 reads** | Sim 14 §5 shows both round-cell branches are **MHC-I-reduced relative to pan-cancer, graded by driver** (Ewing HLA-A 7.81 / CIC-DUX4 2.76 vs pan 8.57). That strengthens V4's missing-self framing across the family and makes it *more* apt on the CIC-DUX4 branch — the opposite direction to the V3 SLFN11 contingency. **Worth a row once a second dataset confirms it; n = 3 CIC-DUX4 lines is not enough.** |

---

## Register status as of night 5 (2026-12-21) — the first `OWNER-READY` row

**24 rows, 10 added tonight.** Three sims (17, 18, 19), **four kills**, one promotion to the top of the
ladder, and one **correction to a night-4 conclusion about data availability**.

| Status | Rows |
|---|---|
| **`OWNER-READY`** (≥3 independent nights) | **`L-W1-K3`** — AND-gate **necessity**, 0.90 → 0.92 → **0.95** |
| `CORROBORATED` (≥2 independent nights) | **`L-V34-HLAB`** — allele-selective H3K27me3 at *HLA-B*, 0.60 → **0.85** |
| `KILLED` | `L-W1-A` (n3) · `L-W1-K3-suff` (n4, re-confirmed n5) · `L-V3-SLFN11` Ewing branch (n4) · `L-V3-PRC2dep` (n4) · **`L-W1-K3-notgate`** (n5, **pre-registered**) · **`L-V34-HLAB-spec`** (n5) · **`L-FH-BCOR2`** (n5, was STALLED) |
| `STALLED` | `L-W1-B` (above the synapse timescale) · `L-V4-FHV1` (blocked on PRISM access) |
| `EXPLORING` | `L-W1-A-eng` · `L-W1-B-vs-A` · `L-W1-K3-rescue` · **`L-V34-HLAB-fn`** · **`L-BCOR-PRC11`** · **`L-D1-MHCI`** · **`L-V34-NLRC5`** |

### ⚠ `L-W1-K3` is `OWNER-READY`. Read this before it goes anywhere.

It is the first row in this register's history to clear the three-night gate: **GTEx bulk tissue (n3,
54 sites) → HPA single-cell transcript (n4, 155 cell types) → HPA immunohistochemistry at protein level
and cell-type-within-tissue resolution (n5, 50 pairs)**, same direction, confidence 0.90 → 0.92 → 0.95,
with a method control passing on each night. Three cautions travel with it and **must not be dropped**:

1. **What it establishes is a NEGATIVE result and a design constraint, not a therapeutic lead.** The claim
   is: *any surveillance rule keyed on MHC-I silence alone would fire on 21–44% of normal human cell types,
   neurons, glia, hepatocytes, cardiomyocytes and muscle among them.* **There is nothing here to act on and
   nothing to recommend.** It constrains how a watchdog-targeting idea could ever be designed; it does not
   propose one.
2. **K1 still gates the entire L-W1 frame** — does the watchdog engage on this tumour at all, or never
   engage? Third consecutive night of recording that this needs immune-infiltrate data on this tumour,
   which **does not exist**, and is therefore **not advanceable in silico**. If K1 resolves the wrong way,
   a well-characterised AND-gate answers a misapplied question.
3. **Source correlation**: nights 4 and 5 both draw on the Human Protein Atlas — different release,
   different assay, different antibodies, but the same curating organisation. Per-night independence
   auditing structurally cannot catch that, which is why it is written down. **A fourth night should use a
   non-HPA source.**

### What a further independent night would have to change

| Lead | The specific open move | Why it is not a repeat |
|---|---|---|
| **`L-V34-HLAB`** | **H3K27me3 in a round-cell line that is not A673** — the one axis that has never moved across two nights. Blocked on tooling, not data: `GSE176400` holds 18 Ewing cell lines with histone marks but deposits **bigWig only**, and no `pyBigWig`/`deeptools` is installed. **Installing a bigWig reader is the single highest-value action available to this lane.** | different biological sample, which neither night has yet supplied |
| **`L-V34-HLAB-fn`** | A **CIC-DUX4** line under EZH2i, or any primary-tumour EZH2i series. Both of tonight's lines are EWSR1::FLI1 (**P1**, and this case has **no P0 anchor**) | tests the branch carrying the joint-highest posterior, which is wholly untested |
| **`L-V34-NLRC5`** | **Knock *NLRC5* down and see whether the *TAP1*/*PSMB9* arm collapses while *HLA-B* does not.** The experiment is named and the prediction is directional | separates the direct PRC2 arm from the indirect transactivator arm — the mechanism question Sim 17 opened and did not close |
| **`L-D1-MHCI`** | A third CIC-DUX4 cohort, ideally **protein or methylation** rather than array transcript | would promote it; two datasets agree and the row needs one more |
| ~~**`L-W1-K3`**~~ **DONE n6** | ~~A non-HPA cell-type resource~~ — CZI CELLxGENE Census answered **HTTP 200** this session (it read-timed-out earlier the same night), but `cellxgene-census` is not installed | breaks the provider correlation named above |
| **`L-BCOR-PRC11`** | Whether the PRC1.1 signature has any **drug-tractable** node at all | nothing was asked about actionability tonight |

**Do not re-log** `L-W1-K3-suff` (killed twice now, on two different bases), `L-W1-A`, `L-V3-SLFN11`,
`L-V3-PRC2dep`, `L-W1-K3-notgate` or `L-FH-BCOR2` without genuinely new data. `L-V4-FHV1` stays blocked on
**PRISM Repurposing**, which `depmap.org` still serves behind JS bot verification.

### The night-5 lesson worth carrying

**"No public dataset contains X" is a claim about a search, not about the world.** Night 4 concluded that
BCOR::CCNB3-fusion expression data did not exist in this repo's reach; it had searched genotype matrices
(cBioPortal, DepMap) and not GEO, where **GSE34800 has been public since 2012**. The methodological finding
night 4 reported is untouched and its files are not retro-edited — but a stall logged on data availability
should name **which sources were searched**, so the next night can search the others. Tonight's stall-lifting
produced one kill, one new lead and the second dataset the register had been waiting for on `L-D1-MHCI`.

A second, smaller one: **tonight is the first night where no pre-registered kill criterion fired on the
main lead** (Sim 17). That is exactly when a write-up is most likely to overstate, which is why Sim 17's
red-team section is its longest — and why `L-V34-HLAB-spec` was opened and immediately killed rather than
letting the narrow framing stand.

---

*Register maintained under the standing mandate in `.claude/agents/orchestrator.md`. Research simulation
only — not medical advice.*

---

## Register status as of night 6 (2026-12-22) — the blocked axis opened, and two mechanism claims fell

**33 rows, 9 added tonight.** Two sims completed (20, 21), **one still running at write-up time** (22).
**Two kills, one promotion held at the top of the ladder, one correction to a Tier-2 layer, and a
verified absence that retires a blocker.** The night began with **tooling**, because the register had
named tooling — not evidence — as the block on two separate rows for three consecutive nights.

| Status | Rows |
|---|---|
| **`OWNER-READY`** (≥3 independent nights) | **`L-W1-K3`** — AND-gate **necessity**, 0.90 → 0.92 → 0.95 → **0.96 (FOUR nights, three providers)** · **`L-V34-HLAB`** — H3K27me3 at *HLA-B*, 0.60 → 0.85 → **0.90** |
| `CORROBORATED` | — (both former `CORROBORATED` rows promoted or superseded) |
| `KILLED` | `L-W1-A` (n3) · `L-W1-K3-suff` (n4, n5) · `L-V3-SLFN11` Ewing branch (n4) · `L-V3-PRC2dep` (n4) · `L-W1-K3-notgate` (n5, pre-registered) · `L-V34-HLAB-spec` (n5, **re-killed n6 on a new basis**) · `L-FH-BCOR2` (n5) · **`L-V34-NLRC5-sep`** (n6, **pre-registered direction, and the direction was wrong**) · **`L-M7-HYPERTHERMIA`** (n6, as the unqualified claim) |
| `STALLED` | `L-W1-B` (above the synapse timescale) · `L-V4-FHV1` (PRISM access) · **`L-CONDENSATE`** (n6, concept-only + fusion-contingent) |
| `EXPLORING` | `L-W1-A-eng` · `L-W1-B-vs-A` · `L-W1-K3-rescue` · `L-V34-HLAB-fn` · `L-BCOR-PRC11` · `L-D1-MHCI` · **`L-V34-NLRC5`** (0.55 → **0.75**) · **`L-V34-HLAB-bivalent`** · **`L-D1-MHCI-chromatin`** · **`L-W1-K3-notgate-cd47`** (n6, **re-opened**) |

### ⚠ `L-V34-HLAB` is now `OWNER-READY`. Read this before it goes anywhere.

Three independent nights, and tonight closed the axis that had never moved:
**ENCODE A673 ChIP-seq (n4, 0.60) → GSE291134 A673 CUT&RUN (n5, 0.85) → GSE176400, EIGHTEEN Ewing cell
lines (n6, 0.90)**, same direction, rising confidence, with a control passing each night.
**Three cautions travel with it, two of them new tonight (ADR-0026):**

1. **WHAT KIND OF CLAIM IT IS: a mechanistic/chromatin observation, NOT a therapeutic lead.** The claim
   is *"H3K27me3 preferentially marks HLA-B over HLA-A and HLA-C in Ewing sarcoma cell lines, and the
   HLA-B promoter is bivalent."* **There is nothing here to act on.** The adjacent functional claim
   (`L-V34-HLAB-fn`, EZH2i raises *HLA-B*) rests on **two cell lines on one night** and is **not**
   `OWNER-READY`. **Chromatin is not surface peptide–MHC**, and nothing in nights 4–6 measured the latter.
2. **⚠ NEW TONIGHT — the residual correlation is now the DRIVER BRANCH, and it is worse than the old
   one.** All 18 lines are **Ewing / EWSR1::ETS** — **P1 on the Directness ladder, and this case has NO
   P0 anchor** (`CASE-BASELINE.md` §5a). **No CIC-DUX4 line or tumour appears anywhere in the three
   qualifying nights.** And the one named route to fix that is now **a verified dead end**: GSE248040
   carries **no H3K27me3 track in any of its 45 files**. Worse, the CIC-DUX4 **primary tumours** in that
   series show *HLA-B* with **active** chromatin (`L-D1-MHCI-chromatin`, K-C1 fired) — i.e. **the one
   piece of CIC-DUX4 evidence obtained tonight points AWAY from this row transferring to the D1 branch**,
   which carries one of the two joint-highest posteriors.
3. **⚠ NEW TONIGHT — the mechanism story attached to this row on night 5 is WRONG, and the row's own
   wording changed.** "Silenced, with zero active marks" → **bivalent and poised** (H3K4me3 10.7x
   alongside H3K27me3 3.6x). "Allele-specific, with the machinery unmarked and therefore indirect" →
   ***TAP1*, *PSMB8* and *PSMB9* are themselves H3K27me3-marked**, in A673 included. **Night 5's reading
   rested on binary peak calls that missed six-fold continuous enrichment.** The row survives; two
   sentences that travelled with it do not.

**Nothing has been sent to the owner.** Two rows are now *eligible*. **Eligibility is not a report**, and
on this row the honest covering sentence is: *a well-replicated chromatin observation in the wrong
driver branch, whose functional half is one night old.*

### ✅ `L-W1-K3`'s fourth night COMPLETED — the HPA provider correlation is BROKEN

The register named the move and the block: *"a non-HPA cell-type resource — CZI CELLxGENE Census … but
`cellxgene-census` is not installed."* **It was installed tonight (1.18.0) and the night ran to
completion.**

**Census release `2025-11-08` (pinned, never the `"stable"` alias — ADR-0027): 36,841,000 normal /
primary / single-cell human cells, 753 cell types, 59 tissues; 616 cell types retained.** By far the
largest cohort any L-W1-K3 night has had, **from a different curating organisation**, with the scoring
rule **copied unchanged** from nights 3–5 so only the data layer differs.

**Silence alone flags 154/616 = 25.0%** at the matched cut — **inside** the 21–44% band and **within 0.0
points of night 4's independent 25%**. The sweep runs **10.1%–40.1%**, with **no setting at which silence
alone is safe**. **K4-B does not fire. K4-A passes** (immune 5.412 > all 4.272 > CNS/neural 1.664).
**K4-C, registered in advance, is borne out emphatically: neural types are 3.72× over-represented among
the flagged, and 53 of the atlas's 57 neural cell types are flagged.**

**Caution 3 on the `OWNER-READY` promotion is now DISCHARGED.** Four nights, **three providers**
(NIH/GTEx · HPA ×2 · CZI), two assay layers, 54 → 616 units of analysis, **25–34%** throughout.

**K1 still gates the whole L-W1 frame.** Fourth consecutive night of recording that it needs
immune-infiltrate data on *this* tumour, which **does not exist**, and is therefore not advanceable in
silico. **If K1 resolves the wrong way, a well-characterised AND-gate answers a misapplied question.**

### ⚠ And the fourth night partially REVERSES one of night 5's kills

Night 5 killed `L-W1-K3-notgate` on **HLA-E 0/1 and CD47 0/1** at protein level. Of tonight's **21
attacked neural cell types**: ***HLA-E* rescues 0/21** — **the kill confirmed on a fourth night and a
different provider, and now the better-supported half** — but ***CD47* rescues 16/21** and **does not
replicate**. *CD47* reads 8.687 / 8.270 / 6.973 / 6.241 in cortical neurons.

**The CD47 half of that row is therefore re-opened; the HLA-E half stays killed and is strengthened.**
Three reasons this qualifies rather than reverses: night 5 measured **protein by IHC on one** attacked
type while tonight is **transcript on 21**; *"above the cohort median"* is **a weak bar for a broadly
expressed gene**, inherited unchanged only so the comparison would be like-for-like; and **16/21 is not
21/21** — five attacked neural types, GABAergic neurons among them (*CD47* 0.154), are **rescued by
neither gate**. **It does NOT rescue `L-W1-K3-suff`**, which stays killed: the AND-gate still attacks
**8.3%** of normal cell types, 21 of them neural.

### What a further independent night would have to change

| Lead | The specific open move | Why it is not a repeat |
|---|---|---|
| **`L-V34-HLAB`** | **A CIC-DUX4 sample with a repressive-mark track.** GSE248040 is excluded (verified: no H3K27me3). The next unsearched sources are **SRA raw reads for GSE248040's BioProject**, ArrayExpress/BioStudies, and ENCODE | the driver branch is now the row's binding limitation, not the cell line |
| **`L-V34-HLAB-fn`** | A **CIC-DUX4 EZH2i expression series** — note this is a *different* GEO query from the ChIP one that found GSE248040, and has not been run | the functional half is 2 lines on 1 night, both EWSR1::FLI1 |
| **`L-V34-NLRC5`** | **The round-cell reversal.** In 27 round-cell lines *PSMB8*/*PSMB9*/*TAP1* out-couple *HLA-B*, the opposite of the 1,673-line result. Re-ask on a larger round-cell cohort, or on primary tumours | tests whether the killed split is true *in this lineage only* — which would partially revive `L-V34-NLRC5-sep` on a narrower claim |
| **`L-D1-MHCI-chromatin`** | *NLRC5* restoration in a CIC-DUX4 model, or any CIC-DUX4 repressive-mark data | FH-N6.1 is n = 3 and one night; it is a hypothesis, not a finding |
| **`L-W1-K3-notgate-cd47`** | **Surface CD47 protein on the attacked neural types.** Transcript says a CD47 NOT-gate would spare 16/21; night 5's protein night said 0/1 | the two nights disagree on the one axis that decides it, and neither measured surface CD47 available to engage SIRPα |
| **`L-D1-MHCI`** | A third CIC-DUX4 cohort, ideally protein or methylation | unchanged from night 5; two datasets agree and it needs one more |
| **`L-BCOR-PRC11`** | Whether the PRC1.1 signature has any drug-tractable node | unchanged from night 5; nothing asked tonight |

**Do not re-log** `L-W1-K3-suff`, `L-W1-A`, `L-V3-SLFN11`, `L-V3-PRC2dep`, `L-W1-K3-notgate`,
`L-FH-BCOR2` or **`L-V34-NLRC5-sep`** without genuinely new data. `L-V4-FHV1` stays blocked on **PRISM
Repurposing** (`depmap.org` JS bot verification). **`L-CONDENSATE` is stalled on there being no agent at
all**, not on a search gap.

### The night-6 lessons worth carrying

1. **When the register says a lane is blocked on TOOLING, believe it and fix the tooling first.** Two
   rows had been stuck for three nights on two missing Python packages. Installing them took minutes;
   one of them moved `L-V34-HLAB` from one cell line to eighteen **the same night**. **Tooling debt
   masquerades as evidence scarcity.**
2. **A pre-registered direction that turns out wrong is the most useful entry this file can hold.** The
   register named the *NLRC5* experiment *and* its expected direction. Three independent lines in two
   directions contradicted it. That is worth more than a confirmation, and `L-V34-NLRC5-sep` is kept as
   a `KILLED` row for exactly that reason — while the parent node it sat under got **stronger**.
3. **Peak calls and continuous signal are not the same evidence, and the difference changed two
   conclusions tonight.** Nights 4 and 5 read "no H3K27me3" off binary peak calls at loci carrying
   **six-fold** continuous enrichment. **Any future chromatin claim in this repo should say which of the
   two it rests on.**
4. **"Still unmined" and "verified absent" are different states, and only one of them is settled.**
   `GSE248040` was carried as an unmined resource in three handoffs and `sims/00-INDEX.md`. It is now
   enumerated: **no repressive-mark track exists in it.** ADR-0026's rule, applied to a *tool*-blocked
   lane rather than a data-blocked one.

---

## Register status as of night 7 (2026-12-23) — the owner's NAD⁺ question, answered in both directions

**40 rows, 5 added tonight, all from one sim (23).** (Counted mechanically, not chained from the
night-6 header: that header's "33 rows" undercounted the then-current **35**, so the running total is
re-derived here rather than incremented. The 5 new rows are the only change to the count.)
The night was given to a single owner-originated
lead and it resolved into **two opposing answers and one clean pre-registered kill**. **No row was
promoted. The two `OWNER-READY` rows are unchanged and nothing has been sent to the owner.**

| Status | Rows |
|---|---|
| **`OWNER-READY`** (≥3 independent nights) | `L-W1-K3` — AND-gate **necessity**, 0.90 → 0.92 → 0.95 → 0.96 (**unchanged tonight**) · `L-V34-HLAB` — H3K27me3 at *HLA-B*, 0.60 → 0.85 → 0.90 (**unchanged tonight**) |
| `CORROBORATED` | — |
| `KILLED` | `L-W1-A` (n3) · `L-W1-K3-suff` (n4, n5) · `L-V3-SLFN11` Ewing branch (n4) · `L-V3-PRC2dep` (n4) · `L-W1-K3-notgate` HLA-E half (n5, pre-registered) · `L-V34-HLAB-spec` (n5, re-killed n6) · `L-FH-BCOR2` (n5) · `L-V34-NLRC5-sep` (n6, pre-registered direction, wrong) · `L-M7-HYPERTHERMIA` (n6, unqualified claim) · **`L-NAD-cd38`** (n7, tumour-intrinsic reading) · **`L-NAD-timeout`** (n7, **pre-registered, and worse than neutral**) |
| `STALLED` | `L-W1-B` · `L-V4-FHV1` (PRISM access) · `L-CONDENSATE` |
| `EXPLORING` | `L-W1-A-eng` · `L-W1-B-vs-A` · `L-W1-K3-rescue` · `L-V34-HLAB-fn` · `L-BCOR-PRC11` · `L-D1-MHCI` · `L-V34-NLRC5` · `L-V34-HLAB-bivalent` · `L-D1-MHCI-chromatin` · `L-W1-K3-notgate-cd47` · **`L-NAD-feed`** · **`L-NAD-immune`** · **`L-NAD-kmo`** |

### ⚠ How the owner's question was re-framed before it was run — and why that was necessary

The lead arrived as *"check the effect of NAD⁺ supplements … whether supplementation would help the
immune side or feed the tumour."* `SCOPE.md` (landed on `main` as PR #48/#49, ADR-0028, **after** night
6) forbids framing a compound as *helping / neutral / harmful* **for a person** (boundary 1) and forbids
anything a reader could execute (boundary 2). **The question was therefore taken at the disease level and
only there** — is NAD⁺ biosynthesis a dependency in this phenotype, is the CD38–NAD⁺ axis operating
tumour-intrinsically, and does NAD⁺ status add discrimination in the L-W1 frame. **All three are in
scope; none of them is advice.** Published trial doses appear in prose with citations, never as a column.
**This was checked before the night was planned, not after** — see the night-7 handoff section.

### The answer, in the shape it actually came out

**The two halves of the owner's question oppose each other, and this night does not adjudicate between
them.** That is the finding, not a failure to reach one.

- **Tumour half (`L-NAD-feed`, 0.80):** round-cell lines are **selectively, dramatically sensitive to
  NAMPT inhibition** — **2.1 nM vs 70.8 nM** (GDSC1) and **2.6 nM vs 20.1 nM** (GDSC2), two independent
  arms, adequacy gate passed first in both. NAD⁺ salvage is load-bearing for these cells and the field's
  direction of travel in this lineage is to **lower** tumour NAD⁺.
- **Immune half (`L-NAD-immune`, 0.55 elsewhere / no transfer claim):** NAD⁺ genuinely supports effector
  persistence and memory differentiation in published preclinical work, and **the CD38 brake is not on
  the tumour cell here** (`L-NAD-cd38` killed: 26/27 lines at floor).
- **Nothing measures the net effect of raising NAD⁺ in both compartments at once in this disease, and
  there is no trial of any NAD⁺ precursor in any sarcoma.** That open question is the honest headline.

### ⚠ Three cautions that must travel with any mention of `L-NAD-feed`

1. **It is a tumour-biology observation about a drug class, NOT a statement about a supplement, and NOT
   a recommendation about either.** The experiment that produced it is a **NAMPT inhibitor** in cell
   lines. It does **not** show that raising NAD⁺ accelerates this tumour in a person; it shows these
   cells depend on NAD⁺ salvage under acute pharmacological blockade in culture.
2. **It is fusion-contingent and the driver branch is wrong.** PMID 28160567's mechanism runs through
   **EWS-FLI1**, 36 of 37 GDSC round-cell lines are Ewing, and **the single CIC-DUX4 line is the least
   sensitive in its arm.** **P1, and this case has no P0 anchor** — the same limitation `L-V34-HLAB`
   carries.
3. **Its two halves disagree.** Pharmacology says selective; CRISPR says not (p = 0.295, 8/27 lines).
   The reconciliations — 21-day adaptation, the **NAPRT bypass that K-A3 confirmed is intact**,
   off-target activity — **were not tested.** If the CRISPR read is truer, the whole direction weakens
   to *"these cells need NAD⁺ like most cells do."*

### What a further independent night would have to change

| Lead | The specific open move | Why it is not a repeat |
|---|---|---|
| **`L-NAD-feed`** | **A CIC-DUX4 model.** The only CIC-DUX4 line in GDSC (TE441T) is the least sensitive in its arm. **PRISM Repurposing** would widen the compound set but is still behind `depmap.org`'s JS bot gate (same block as `L-V4-FHV1`); the unsearched alternatives are a **GEO/SRA sweep for NAMPT-inhibitor response in CIC-rearranged models** and published CIC-DUX4 PDX pharmacology | tests the branch carrying one of the two joint-highest posteriors, which is almost absent tonight |
| **`L-NAD-cd38`** | **Single-cell or spatial data on a round-cell sarcoma**, to ask where CD38 sits in the infiltrate. Sources searched tonight: **GSE60740 and GSE34800 only, both bulk arrays**; **not searched: GEO/SRA/ArrayExpress for single-cell sarcoma, or the Census non-`normal` partition** | the microenvironmental half is **untested**, not refuted, and bulk arrays structurally cannot answer it |
| **`L-NAD-immune`** | Any readout in a **sarcoma** model — the entire arm is P3/P4 today | would move it off "real elsewhere, unknown here" |
| **`L-NAD-kmo`** | *KMO* against a **functional** readout — kynurenine measurement, an AHR target signature, or NK co-culture — and a check that the elevation is round-cell rather than pan-sarcoma | tonight is expression only and says nothing about function |
| **`L-NAD-timeout`** | **Do not re-log it.** `KILLED` on a pre-registered direction, and the depth confound is disclosed. A second night would need a **protein or metabolite** readout of NAD⁺ in the flagged cell types, which no public resource in this lane's reach provides | — |

**Do not re-log** `L-W1-K3-suff`, `L-W1-A`, `L-V3-SLFN11`, `L-V3-PRC2dep`, `L-W1-K3-notgate` (HLA-E
half), `L-FH-BCOR2`, `L-V34-NLRC5-sep` or **`L-NAD-timeout`** without genuinely new data.

### The night-7 lessons worth carrying

1. **A scope boundary that lands between nights must be read before the night is planned, not after the
   work is written.** `SCOPE.md` and ADR-0028 reached `main` in two PRs that did not come from this lane.
   The owner's new lead was, as asked, one sentence from the wrong side of boundary 1. **Re-framing it at
   the disease level cost nothing and changed the whole shape of the deliverable** — the useful answer
   was never "should someone take this", it was "what does this axis do in this disease", which is a
   better question anyway.
2. **The project's own recorded failure modes keep recurring, and the written-down fixes keep working.**
   Tonight hit **three** of them: the Sim 14 **branch-order** rule stopped `L-NAD-cd38` being published
   as a false negative off an array that cannot see T cells; the Sim 15 **NaN-in-a-control** bug recurred
   verbatim (a `"CNS/neural"` label matched against `["neural","CNS"]`) and made K-D0 report NOT TESTABLE
   for a string mismatch; and the ADR-0027 **unbounded-Census-read** trap was re-learned despite Sim 22
   having written it down one night earlier. **Reading the previous night's limitations section is
   cheaper than re-deriving it.**
3. **Two badly-specified thresholds in three nights.** K-A2 required `p > 0.05 AND |Δ| < 0.10` and the
   measured Δ was **−0.1024** — it missed by 0.0024 on a quantity with p = 0.295, so "does not fire"
   would have implied a lineage-specific dependency that the data does not support. Night 5 recorded the
   same class of error on `K3-pr-C`. **A criterion written as a conjunction of a p-value and an arbitrary
   effect-size cut can fail for arithmetic rather than for biology.** Write the single test.
4. **An honest negative on an owner-originated lead is the output, and it must not be softened.** The
   owner asked a question with a hope built into it and explicitly said honest negatives are useful.
   **The strongest result of the night is the unfavourable one, and the sub-lead closest to the owner's
   own L-W1 frame was killed by a criterion whose direction was written down before the run.**

---

## Register status as of night 8 (2026-12-24) — the stalls that were never searched

**52 rows, 12 added tonight** (counted mechanically from the table, not incremented from the night-7
header). Two sims (**24**, **25**, the latter in three parts), **five kills**, **one large correction to
a night-7 row**, **one verified absence that closes a three-night gap**, and **no promotions**. The two
`OWNER-READY` rows are unchanged. **Nothing has been sent to the owner.**

| Status | Rows |
|---|---|
| **`OWNER-READY`** (≥3 independent nights) | `L-W1-K3` — AND-gate **necessity**, 0.90 → 0.92 → 0.95 → 0.96 (**unchanged tonight**) · `L-V34-HLAB` — H3K27me3 at *HLA-B*, 0.60 → 0.85 → 0.90 (**unchanged tonight; bounded, not un-promoted — see below**) |
| `CORROBORATED` | — |
| `KILLED` | `L-W1-A` (n3) · `L-W1-K3-suff` (n4, n5) · `L-V3-SLFN11` Ewing branch (n4) · `L-V3-PRC2dep` (n4) · `L-W1-K3-notgate` HLA-E half (n5, pre-registered) · `L-V34-HLAB-spec` (n5, re-killed n6, **third basis n8**) · `L-FH-BCOR2` (n5) · `L-V34-NLRC5-sep` (n6) · `L-M7-HYPERTHERMIA` (n6) · `L-NAD-cd38` (n7, **re-confirmed on primary tissue n8**) · `L-NAD-timeout` (n7, pre-registered) · **`L-NAD-cd38-tme`** (n8, **with a power disclosure**) · **`L-V34-HLAB-tissue`** (n8) · **`L-NAD-kmo-state`** (n8, **pre-registered**) · **`L-NAD-kmo` mechanism half** (n8) |
| `STALLED` | `L-W1-B` · `L-V4-FHV1` (PRISM access, **sixth night**) · `L-CONDENSATE` |
| `EXPLORING` | `L-W1-A-eng` · `L-W1-B-vs-A` · `L-W1-K3-rescue` · `L-V34-HLAB-fn` · `L-BCOR-PRC11` · `L-D1-MHCI` · `L-V34-NLRC5` (0.75 → **0.78**) · `L-V34-HLAB-bivalent` · `L-D1-MHCI-chromatin` · `L-W1-K3-notgate-cd47` · `L-NAD-feed` (0.80 → **0.65**) · `L-NAD-immune` · `L-NAD-kmo` expression half (0.50 → **0.85**) · **`L-RC-ENPP1`** · **`L-W1-K1-bound`** · **`L-V34-NECTIN-TIGIT`** · **`L-NAD-feed-naprt-cic`** · **`L-RC-PARP-TOP1`** |

### ⚠ The correction that matters most tonight

**Night 7 logged `L-NAD-kmo` as "Fusion-agnostic, unlike `L-NAD-feed`." That is wrong.** All three
CIC-DUX4 lines are ***KMO*-null** — 0.345 / 0.642 / 0.227 vs an Ewing median of 5.138, **23/24 Ewing
lines above floor and 0/3 CIC-DUX4**, **complete separation**. *QPRT* separates identically. **It is the
most fusion-contingent result in the NAD lane**, and on the D1 branch — one of the two joint-highest
driver posteriors — the node is **absent**, not merely weaker.

The row also **splits in two**, and the register now carries both halves separately because they move in
opposite directions: the **expression observation strengthens** (round-cell-specific, not pan-sarcoma,
0/104 other-sarcoma lines above the round-cell median) while the **kynurenine→AHR mechanism fails from
four directions** and its tier drops from `Mechanistic` to `Theoretical`.

### What the three blocked rows looked like after being searched

The night began with the ADR-0026 sweep rather than a simulation, because three rows had been blocked for
between two and six nights on sources the register itself named as **"not searched"**. Full query record:
**`handoff/source-sweep-2026-12-24.md`**.

| Row | Named unsearched source | Outcome |
|---|---|---|
| `L-NAD-cd38` | "any single-cell or spatial round-cell sarcoma dataset" | **34 GEO series exist. Stall lifted and the question answered** (Sim 24). The block is now **assay sensitivity**, not data availability. |
| `L-V34-HLAB` | "SRA raw reads for GSE248040's BioProject, ArrayExpress/BioStudies, ENCODE" | **All three searched, plus all 20 CIC-DUX4 GEO series enumerated. NO repressive-mark chromatin data exists for any CIC-DUX4 model in GEO, SRA, ArrayExpress/BioStudies or ENCODE.** The gap is **not fixable by searching harder** — it needs data that has not been generated. |
| `L-NAD-feed` | "GEO/SRA sweep for NAMPT-inhibitor response in CIC-rearranged models" | **0 GEO series; 0 trials of the class in any sarcoma.** **Not searched: published CIC-DUX4 PDX pharmacology in the literature** — a PubMed query, not a repository one, and the only named route left. |

**Two by-products recorded rather than dropped.** (1) **A correction to the night-5 register**: ENCODE
also carries H3K27me3 for **SK-N-MC** (`ENCSR143HBU`), not only A673 as that night's row states. It
changes nothing now but the claim as written was wrong. (2) **GSE248117, the superseries of GSE248040,
holds CIC-DUX4 material night 6 did not analyse** — CDS1/CDS2 **cell lines** with replicated
H3K4me3/H3K4me1/H3K27ac, a **siCIC-DUX4 H3K27ac arm** and a degrader arm. Active-mark only, same
laboratory. **Named as the next move for `L-D1-MHCI-chromatin`, not run tonight.**

### ⚠ `L-V34-HLAB` is bounded tonight, and NOT un-promoted

`L-V34-HLAB-tissue` fired: in primary tumour cells *HLA-B* is the lowest class-I transcript in 2/7 Ewing
tumours while *HLA-C* is lowest in 5/7 — **reproducing Sim 19's primary-tumour result in a third cohort,
a third assay and a third driver branch** (31 tumours across three branches now agree). **This does not
touch the chromatin row's three qualifying nights**, which contain no transcript from tissue. It makes
**caution 1 on that promotion quantitative** and gives `L-V34-HLAB-spec` a **third** independent basis
for staying killed. The honest covering sentence on `L-V34-HLAB` is unchanged from night 6 and should be
read with one clause added: *a well-replicated chromatin observation in the wrong driver branch, whose
functional half is one night old — and whose preference does not determine which class-I transcript is
lowest in tissue.*

### K1, for the seventh consecutive night

**`L-W1-K1-bound` is a BOUND, not a resolution, and it was pre-registered as not resolving K1 before the
run.** Cytotoxic lymphocytes are present in **7/7** round-cell sarcoma tumours at 0.76–5.79% of cells, so
the L-W1 frame is not vacuous **at P1**. But K1 asks about the **index phenotype** — CIC-like, no
confirmed fusion — and **presence is not engagement.** **Seventh consecutive night of recording that K1
needs immune-infiltrate data on the index phenotype, which does not exist. Say so; do not model around
it.**

### What a further independent night would have to change

| Lead | The specific open move | Why it is not a repeat |
|---|---|---|
| **`L-NAD-feed-naprt-cic`** | **Test tonight's registered prediction**: NAPRT-low CIC-DUX4 lines should be *more* NAMPT-inhibitor-sensitive, and TE441T is not. Any CIC-DUX4 model with pharmacology — PRISM if the gate opens, or **published PDX pharmacology** | a directional prediction registered in advance, on the branch the lead is missing |
| **`L-NAD-kmo`** | **A metabolite.** Kynurenine or 3-hydroxykynurenine, or an AHR reporter, in a fusion-low round-cell model. **No public dataset in this lane's reach supplies either** | three consecutive transcript nights; the mechanism needs a measurement transcript cannot give |
| **`L-NAD-kmo`** | **What IS KMO doing?** KMO-high with *KYNU* at floor implies **3-hydroxykynurenine accumulation**, which is redox-active in its own right | a different mechanistic hypothesis from the one that died, with its own falsifier |
| **`L-NAD-cd38-tme`** | **Protein-level CD38** — CITE-seq or flow on a round-cell **tumour**. `GSE236284` is CITE-seq but **cell lines only** | the only axis that separates "absent" from "below the detection floor" |
| **`L-RC-ENPP1`** | Is *ENPP1* a **dependency** in round-cell lines? DepMap gene effect is the cheap first pass. ENPP1-inhibitor status is **perishable and was not verified tonight** | the adenosine route found tonight runs through ENPP1 and nothing in the repo has examined it |
| **`L-RC-PARP-TOP1`** | Does the GDSC ranking agree with *SLFN11* status **line by line** rather than as a lineage summary? And does it survive in PRISM | tonight is a lineage-level ranking; the SLFN11 link is inferred from Sim 14, not tested here |
| **`L-D1-MHCI-chromatin`** | **GSE248117's CDS1/CDS2 CIC-DUX4 cell lines and the siCIC-DUX4 H3K27ac arm** — available, unanalysed, active-mark only | a second sample type for FH-N6.1 (n = 3 tumours today); **same series and laboratory, so independent on sample type and correlated on provider** |
| **`L-V34-NLRC5`** | A *NLRC5* perturbation in a **sarcoma** model | four datasets agree on the observation; **none is causal** and all perturbation evidence is P4 |

**Do not re-log** `L-W1-K3-suff`, `L-W1-A`, `L-V3-SLFN11`, `L-V3-PRC2dep`, `L-W1-K3-notgate` (HLA-E
half), `L-FH-BCOR2`, `L-V34-NLRC5-sep`, `L-NAD-timeout`, **`L-NAD-kmo-state`** or **`L-NAD-cd38`**
(tumour-intrinsic, now killed twice) without genuinely new data.

### The night-8 lessons worth carrying

1. **"Not searched" is a to-do item, and this lane had three of them sitting for up to six nights.**
   Searching them took under an hour and produced **both** of tonight's simulations: a dataset that
   lifted a stall, and a verified absence that closes a gap permanently. **Night 6's lesson was that
   tooling debt masquerades as evidence scarcity. Night 8's is that SEARCH debt does the same thing, and
   it is even cheaper to pay off.**
2. **Check that a control CAN fire before trusting its verdict.** `K-24-B1` enumerated three cell
   compartments and the enzyme it was looking for lives in a fourth. It fired, and the fire was a
   property of the criterion. **Correcting it produced `L-RC-ENPP1`, which is a better lead than the one
   the criterion was testing.** Both evaluations are recorded; the criterion was not silently widened.
3. **Four badly-specified thresholds in four nights, and tonight's two are NEW varieties.** Night 5's
   `K3-pr-C` and night 7's `K-A2` were arithmetic. Tonight: `K-24-A1` is a **power** failure (a
   detection-fraction test on a gene at the assay floor cannot distinguish absence from insensitivity,
   and the blood sensitivity anchor should have been computed *before* the criterion was fixed), and
   `K-25-E1` is an **effect-size** failure (rho = +0.063 at p = 0.0104 across n = 1,673 "does not fire"
   and would have licensed exactly the opposite of the honest reading). **Write the effect size and the
   power into the criterion, not only the p-value.**
4. **Read the paper you think you have refuted.** Part B's `K-25-D1` looked like a refutation of
   PMID 43161291 until its abstract was read live: the mechanism is explicitly **state-dependent**, so
   floor-level entry enzymes in fusion-high lines are what the paper *predicts*. **That reading turned a
   false refutation into Part C, which then killed the lead properly, on a consequence written down
   before the run.** `entail`-style reasoning over an abstract is not a substitute for reading it
   (ADR-0024's boundary), and this is what that rule is for.

---

## Register status as of night 9 (2026-12-24) — the pooled cohort splits, and a lead swaps genes

**64 rows, 12 added tonight** (counted mechanically from the table, not incremented from the night-8
header). Three sims (**26**, **27**, **28**), **three kills**, **one framework-level constraint written
up as `ADR-0029`**, **one lead down-rated on its own primary claim**, **two unlooked-for rows**, and
**no promotions**. The two `OWNER-READY` rows are unchanged and were not touched. **Nothing has been
sent to the owner.**

| Status | Rows |
|---|---|
| **`OWNER-READY`** (≥3 independent nights) | `L-W1-K3` — AND-gate **necessity**, 0.90 → 0.92 → 0.95 → 0.96 (**unchanged tonight, not re-run**) · `L-V34-HLAB` — H3K27me3 at *HLA-B*, 0.60 → 0.85 → 0.90 (**unchanged tonight, not re-run**) |
| `CORROBORATED` | **`L-D1-MHCI-chromatin`** (0.35 → **0.55**, 2 independent nights) |
| `KILLED` | `L-W1-A` (n3) · `L-W1-K3-suff` (n4, n5) · `L-V3-SLFN11` Ewing branch (n4) · `L-V3-PRC2dep` (n4) · `L-W1-K3-notgate` HLA-E half (n5, pre-registered) · `L-V34-HLAB-spec` (n5, n6, n8) · `L-FH-BCOR2` (n5) · `L-V34-NLRC5-sep` (n6) · `L-M7-HYPERTHERMIA` (n6) · `L-NAD-cd38` (n7, n8) · `L-NAD-timeout` (n7, pre-registered) · `L-NAD-cd38-tme` (n8) · `L-V34-HLAB-tissue` (n8) · `L-NAD-kmo-state` (n8, pre-registered) · `L-NAD-kmo` mechanism half (n8) · **`L-D1-CAUSAL`** (n9, **and the kill is down-weighted by its own control**) · **`L-RC-ADENO-RECEIVER`** (n9, **twice, the second time on a calibrated threshold**) · **`L-RC-SLFN11-MED`** (n9, **as a FULL-mediation claim only**) |
| `STALLED` | `L-W1-B` · `L-V4-FHV1` (PRISM access, **seventh night — now PARTIAL, see below**) · `L-CONDENSATE` |
| `EXPLORING` | `L-W1-A-eng` · `L-W1-B-vs-A` · `L-W1-K3-rescue` · `L-V34-HLAB-fn` · `L-BCOR-PRC11` · `L-D1-MHCI` · `L-V34-NLRC5` (0.78 → **0.80**) · `L-V34-HLAB-bivalent` · `L-W1-K3-notgate-cd47` · `L-NAD-feed` · `L-NAD-immune` · `L-NAD-kmo` expression half · `L-RC-ENPP1` (0.60 → **0.40**) · `L-W1-K1-bound` · `L-V34-NECTIN-TIGIT` · `L-NAD-feed-naprt-cic` · `L-RC-PARP-TOP1` (0.70 → **0.72**) · **`L-RC-BRANCH-SPLIT`** · **`L-RC-NT5E-low`** · **`L-RC-ENPP3`** |

### ⚠ The result with the widest consequences tonight is a constraint on this register, not a lead

`L-RC-BRANCH-SPLIT` is **not a therapeutic hypothesis**. It says that the DepMap "round-cell" cohort this
lane has used since night 4 is **24 Ewing lines + 3 CIC-DUX4 lines pooled**, and that on the genes this
lane has actually claimed, the two branches **do not agree**: **7/7 lane-claimed round-cell-elevated genes
place all three CIC-DUX4 lines below the Ewing median, while 0/5 housekeeping controls do.** Night 8 found
this for *KMO*/*QPRT* and logged it as a correction to one row. Tested as a **general** pattern with a
control panel, it is not one row's problem.

**The consequence, now binding (`ADR-0029`, `CLAUDE.md` golden rule 9):** any claim computed against that
pooled cohort **must report the two branches separately, with the three CIC-DUX4 values given
individually**; where it has not been split, it must be **read and written as an EWING / P1 claim**.
**n = 3 is a direction. p = 3.4 × 10⁻⁴ is the attainable floor at 24-vs-3 — it means complete separation,
not a precise probability.** **Existing artifacts are not retrofitted**; the rule applies from here.

This bears directly on tonight's best new row: **`L-RC-ENPP3` reads 0.000 in all three CIC-DUX4 lines**
against an Ewing median of 2.888. It is a strong lead **on the Ewing branch**, and on the branch that is
tied with it in the driver posterior there is **no evidence for it at all**.

### `L-RC-ENPP1` lost its primary claim and the lane gained a better gene from the same table

Night 8 opened `L-RC-ENPP1` on a single observation — *ENPP1* in 63.8% of tumour cells. Tonight reproduced
that number exactly (63.79%) and then asked the specificity question the register itself had named:
**`K-27-B1` fires.** *ENPP1* is **not** round-cell-specific (2.761 vs 2.503, p = 0.342). In the same
comparison, **unlooked-for**, *ENPP3* came out at 2.310 vs **0.091** (p = 3.2 × 10⁻⁹, 104/104 below the
round-cell median) and *NT5E* came out **low** (0.287 vs 5.154, 15.8th pan-cancer percentile).

**"Present at high percentile" and "selective for this lineage" are different claims, and night 8 only
ever established the first.** The register should have said so when the row was opened.

### K1, for the eighth consecutive night

K1 — whether the L-W1 premise applies to the **index phenotype** — is **unresolved**, and nothing tonight
touched it. `L-W1-K1-bound` remains a bound at **P1** (cytotoxic lymphocytes present in 7/7 Ewing
tumours), not a resolution. **It needs immune-infiltrate data on the index phenotype, which does not
exist. Say so; do not model around it.**

### What a further independent night would have to change

| Lead | The specific open move | Why it is not a repeat |
|---|---|---|
| **`L-RC-ENPP3`** | **Put the target on the CIC-DUX4 branch, or confirm it is Ewing-only.** Any CIC-DUX4 expression source outside DepMap's three lines — GSE60740's 14 primary CIC-DUX4 tumours are already cached in `sims/19-*/data/` and have **never been queried for *ENPP3*** | tonight is one night, two data types, **one driver branch**; ADR-0029 makes the split the deciding question, and the data to do it is already on disk |
| **`L-RC-ENPP3`** | Is it **surface-accessible** and is the bispecific's epitope present? Expression ≠ a targetable surface antigen | the clinical handle (`NCT06178614`) exists, so the gap between transcript and target is the whole distance to feasibility |
| **`L-D1-MHCI-chromatin`** | **A third night must change the PROVIDER.** Nights 6 and 9 are both GSE248117, same laboratory. The repressive-mark axis is a **verified absence** (night 8) and cannot supply it | two nights are independent on sample type and correlated on provider; a third from the same series would not be a third night |
| **`L-D1-CAUSAL`** | A knockdown series with a **second CIC-DUX4 line** and a drift control that does not fire. The siS arm is interpretable; the siQ arm is not | tonight is n = 1 line, and the control written in advance wounded half the result |
| **`L-RC-PARP-TOP1`** | **Reconcile the A0 failure.** Night 8's selectivity magnitudes do not reproduce, and the gap most likely sits in the general-sensitivity term — which is a **code** question, resolvable without new data | an unreconciled adequacy failure sits under every magnitude this row has quoted |
| **`L-NAD-feed-naprt-cic`** | **A second CIC-DUX4 line with any pharmacology.** TE441T is the only one in GDSC | three criteria agreeing on one cell line is one cell line, however the criteria were written |
| **`L-V34-NLRC5`** | A *NLRC5* perturbation in a **sarcoma** model | **five** datasets and two assays now agree on the observation; none is causal |
| **`L-V4-FHV1`** | **CTRP, NCI-60, or published PDX pharmacology** for melphalan / bendamustine / carmustine. PRISM stays blocked behind JS bot verification | GDSC is now **fully enumerated** for this question (10 agents: 6 inadequate, 2 adequate, ifosfamide absent) — the next move must leave GDSC |

**Do not re-log** `L-W1-K3-suff`, `L-W1-A`, `L-V3-SLFN11`, `L-V3-PRC2dep`, `L-W1-K3-notgate` (HLA-E half),
`L-FH-BCOR2`, `L-V34-NLRC5-sep`, `L-NAD-timeout`, `L-NAD-kmo-state`, `L-NAD-cd38` or
**`L-RC-ADENO-RECEIVER`** without genuinely new data.

### The night-9 lessons worth carrying

1. **A cohort definition is an assumption, and this lane carried an unchecked one for five nights.**
   `ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]` was copied forward from Sim 14 into
   every expression claim since, and the second element contributes **3 lines out of 27**. Night 8 saw
   the problem in one gene; tonight's contribution was to **test it as a pattern, with housekeeping
   controls, before writing a rule about it**. **When a result would change a rule, test it like a
   result first.**
2. **"High percentile" is not "selective", and the register let that slide for a night.** `L-RC-ENPP1`
   was opened on a detection fraction and a pan-cancer percentile, neither of which is a comparison
   against the right control group. **The cheap specificity test should be part of opening a row, not
   part of its second night.**
3. **Five badly-specified thresholds in five nights, and tonight's is another new variety: a threshold
   uncalibrated against its own anchor.** `K-27-D1` computed the blood sensitivity anchor first, exactly
   as pre-registered — and then fixed a 5% absolute cut without looking at it, when the anchor's own
   maximum was 1.25%. **Computing the anchor is worthless if the threshold is not then derived from it.**
   The kill stood on re-test, which is luck, not method.
4. **The fourth recurrence of a silent symbol/label mismatch in a control, and the second in one night.**
   *STING1* vs *TMEM173* emptied `K-27-E1`'s denominator; `Sample2` vs `Sample` emptied `K-27-D2`'s join
   and would have reported **NOT EVALUABLE** for a column name. The fix that generalises is the one
   applied tonight: **a criterion that cannot distinguish "absent" from "mislabelled" must exit rather
   than report a verdict** — `sim27_addendum.py` now calls `sys.exit` on a zero-row join.
5. **An adequacy gate that fails against your own previous night is still a result, and the consequence
   is to stop quoting that night's numbers — not to note the discrepancy and carry on.** `K-28-A0`
   failed; nothing in Sim 28 is presented as replicating night 8's figures, and night 8's deltas are now
   labelled implementation-specific in the register row itself.

---
