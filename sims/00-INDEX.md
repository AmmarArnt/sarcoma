# In-Silico Simulations — Index

Three computational simulations of the CIC-DUX4 forward hypotheses, run on **real public data**
(no wet lab), each with a reproducible Python script, a data MANIFEST (source URLs + sha256 +
access date), and **OpenMed NER grounding** of named entities. No fabrication: every number traces
to executed code on downloaded data or a live API; where data was unavailable it is reported as such.

Run from the repo root with the project venv: `.venv/bin/python`
(Raw downloads are cached under each sim's `data/` and are gitignored; scripts re-download on demand.)

| # | Simulation | Real input | Engine | Headline result |
|---|---|---|---|---|
| 1 | Signature reversal | GEO **GSE60740** (IB120 CIC-DUX4 on/off) | L1000CDS2 API | Top reversers = **IGF1R→PI3K/AKT/mTOR, CDK4/6, MEK** |
| 2 | Dependency mining | **DepMap 24Q4** CRISPR (Ewing proxy, n=27) | Chronos gene-effect | **EZH2 not a dependency**; CDK4 selective; IGF1R enriched; WEE1 pan-essential |
| 3 | Network dynamics | docs/02 + cited biology | Boolean + ODE | Only **WEE1 + ifosfamide** robustly collapses viability |
| 4 | Immune-state / selective clearance | Sim-1 immune-gene data + cited biology | Boolean (nectins + immune markers) | **DNA-damage-free clearance reachable**; minimal route **CDK4/6i + αTIGIT** (NK/senescence); "strangle only" ≠ cleared. See `04-immune-state-model/STATES.md` |
| 5 | Whole-body system-state + sequencing | Sim-4 model + cited biology | Boolean + delays (5 compartments, temporal) | **Order matters: NK-first** clears fastest; checkpoint-first never; **host state must be repaired** (IL-15) in unfit-NK hosts. Reveals the "MHC-I restoration gap." |
| 6 | Biomarker value-of-information | Sim-4 model (context params as biomarkers) | Boolean decision-sensitivity | **Nectin CD155/CD112 is the highest-VoI missing biomarker** (not MHC-I — NK fallback covers antigen loss); HLA-E + NK-fitness select the route; PD-L1 baseline is low-VoI (adaptive). Answers issue #7; three-tier missing-data taxonomy. |
| 7 | Tumorigenesis "build recipe" (FORWARD/inverse) | docs/02–03 + team specialist briefs | Boolean transformation model | **Transformation = AND of 6 steps, 5 non-substitutable** (progenitor + fusion + MCL1/BCL2 buffer + immortalization + p300/super-enhancer; senescence bypass CDKN2A *or* TP53 = the only substitutable one); **order matters** (buffer the DUX4 death program before the driver); 4 build steps have **no current attack vector** → forward-hypothesis frontier. Reverse-engineers the construction (ADR-0007). |
| 8 | Driver-uncertain ("fusion-unconfirmed" patient) | driver-uncertainty brief (lit-anchored priors) | Bayesian latent-variable + EVSI + prior sweep | Driver is a latent variable D1–D5; **throttle/cell-cycle/immune vectors are robust regardless of driver** (BETi top-robust in 96.6% of priors); **the DUX4/MCL1 "re-arm" hypothesis is driver-contingent and should NOT be pursued until the driver is resolved**; **resolving the driver is the highest-value action** (long-read WGS+RNA-seq > DUX4 IHC > methylation array; long-read top-VoI in 100% of priors). Handles "another unknown variable" by marginalizing + valuing information (ADR-0008). |
| 9 | Condensate / LLPS of the DUX4 transactivation module (FORWARD Track B) | UniProt Q9UBX2/Q01844/P35637/Q96RK0 (CRC64-verified fetch; FT-verified domain boundaries) | localcider Das-Pappu/Uversky + metapredict disorder + **PLAAC** prion-HMM/PAPA | **EXECUTED 2026-06-25** (network-permissive). **Informative partial-negative:** the DUX4 C-term is a disordered (metapredict 0.65) **acidic activation domain**, **NOT** a FET-type prion-like LCD — **PLAAC PRDscore 0** vs EWSR1 77.6 / FUS 113.7; it clusters with the folded CIC HMG-box control. → **FET homotypic self-assembly does NOT transfer.** Refines **FH-9.1**: if CIC-DUX4 forms a condensate it is **heterotypic** (acidic AD → p300/CBP coactivator hub), not prion-like; falsifier = p300/CBPi (A-485/inobrodib) dissolution test. Fusion-agnostic (covers the ~5%). FuzDrop/PScore/catGRANULE not obtained (servers down/interactive — not fabricated). No DUX4/CIC-DUX4 LLPS study exists (2026-06 sweep). |

| 10 | Chemo-response phenotype → driver re-conditioning + DDR cell-state (ADR-0021) | Sim-8 priors + published response rates (CIC ~30% / Ewing ~53%) + named DDR mechanisms | Hierarchical Bayesian latent-variable update (`D → S → O`) + EVSI + 20k sweep | **Treats the patient's observed chemotherapy response as evidence.** The response **resolves the DDR/SLFN11 cell state to ~94%** (90% CI 0.83–0.98) **while entropy over the DRIVER *rises*** — it answers "what is the cell doing?", not "which fusion?". Most-likely driver **flips D1→D4 in 75.2%** of samples. **SLFN11-maintenance (EZH2i/class-I HDACi) is the biggest mover (+1.145)**, in the pursue-set in 100% of samples — and is **dual-purpose** (preserves chemo-sensitivity *and* primes MHC-I: one node, V3+V4). **MCL1 "re-arm" drops out in 99.1%** — a 2nd, phenotypic argument for Sim 8's demotion. **SLFN11 IHC / BH3 profiling have ~0 EVSI because the clinical course already bought that information.** All citations `[VERIFY]` (literature egress blocked). |
| 11 | **Literature-triage retrieval validation** (tooling, ADR-0024) | **Live NCBI PubMed E-utilities** (20 sweeps, 2026-12-18) + 11 gold PMIDs quoted from `protocol-v4.md` | MedCPT bi-encoder retrieval + MedCPT cross-encoder rerank (`scripts/research_models.py`) | **Validates the research-assist retrieval layer against the repo's own load-bearing citations.** Fetch-wide (`retmax 500`) + rerank puts **11/11 gold papers in the top 10, 10/11 top-5, 8/11 at rank 1**; a narrow `retmax 60` query misses 3. Gains are largest where PubMed's own ordering fails: **SARC028 #78→#1, Wastyk #124→#1, ATBC #385→#6**. Blindly re-derived protocol-v4's "load-bearing" PMID 41299516 at rank 1 from 289 undifferentiated hits. **Resolved an open `[PMID VERIFY]`** (EORTC 62961-ESHO 95 → PMID 29450452 + 20434400, both live-confirmed). Measures *agreement with past judgment, not discovery*; a rank is not a tier. |

## Convergence (the point of running three orthogonal methods)
| Target | Sim 1 transcriptomic | Sim 2 genetic dependency | Sim 3 dynamical | Net read |
|---|---|---|---|---|
| **WEE1 + DNA damage** | n/a (kinase) | strong essentiality | **only robust collapse** | **Strongest convergent + actionable (patient on ifosfamide)** |
| **IGF1R axis** | top reverser (2 drugs) + whole PI3K/AKT/mTOR arm | Ewing-enriched dependency | upstream-bypassed as monotherapy | Real target; biomarker-selected subset; combine, don't solo |
| **CDK4 (not CDK6)** | palbociclib reverser | most Ewing-selective | works unless cyclin-E bypass | Real; pair to prevent bypass |
| **EZH2** | absent | **not a survival dependency** | — | **Reposition tazemetostat as MHC-I priming, not cytotoxic** |
| **BRD4/BETi** | absent | universal-essential, non-selective | escapes via reaccumulation; needs combo | Narrow window; degrade + combine |

Two of these (EZH2-is-not-a-dependency; WEE1+ifosfamide) materially update the earlier catalog,
and one (DepMap *does* contain 3 CIC-DUX4 models — TE441T, NCC-CDS1-X1-C1, NCC-CDS1-X3-C1 — but with
no CRISPR screens) corrects a stated assumption.

## Forward / next runnable steps
- **PRISM drug-sensitivity** cross-check of the Sim 1 hits in the Ewing/CIC lines (DepMap repurposing).
- **Get CRISPR onto a CIC-DUX4 line** (TE441T exists in DepMap registry without a screen) — the single highest-value experiment to convert "Ewing proxy" into CIC-DUX4-direct.
- **Sim 9 condensate/LLPS — DONE (2026-06-25):** executed with localcider + metapredict + PLAAC; the only remaining gap is the **heterotypic-aware web servers** (FuzDrop interactive-only; PScore + catGRANULE 2.0 servers were unreachable) — retry when up to directly test the refined *heterotypic* FH-9.1.
- **Mine GSE248040** (2024 CIC-DUX4 ChIP-seq) and the **Nat Commun 2025 patient-derived tumoroid drug-screen/CRISPR** data — real CIC-DUX4 dependency resources that can replace the Ewing proxy (see `simulation-output/evidence-refresh-2026-06.md` §F).

All results are research-simulation hypotheses, not medical advice.

---

## Sims 12–13 (night 3 of the nightly research lane, 2026-12-19)

| Sim | Question | Data | Headline result | Kill criterion |
|---|---|---|---|---|
| **12 — `12-lw1-watchdog-accumulation/`** | **L-W1 (owner-originated):** does anything accumulate across repeated non-signalling encounters — "three strikes you are out" — or does the watchdog instead just wait long enough? | **Real GTEx v8** median expression, **20 genes × 54 normal tissue sites** (sha256 in MANIFEST.md) for the K3 specificity test; stochastic encounter model for the two arms; nine verified PMIDs | **K3 evaluated first and did NOT fire at tissue resolution** — silence alone flags **14/54** normal tissues (CNS-dominated), the AND-gate reduces it to **1/54** (testis, with **no HLA-E brake**, rank 53/54). **Arm A (counting) KILLED as natural biology** on three independent adverse literature lines. **Arm B STALLED** above the synapse timescale. **Effector turnover is the only real discriminator** and it kills counters: Arm A **1.000 → 0.037** as effectors go 1 → 300, Arm B-target unchanged. **Sparse encounters do *not* discriminate — this corrects the brief.** | K0/K1/K2/K3 all pre-registered in `simulation-output/leads-register.md`. **K0(a) fired, K2 partially fired, K3 did not fire, K1 unresolved** (needs immune-infiltrate data on this tumour — the top gap). |
| **13 — `13-era-b-posterior-recalibration/`** | Do the Era-B driver posteriors survive once the two response-rate figures they were calibrated against are retracted as unsupported? | No download: live-verified literature anchors only (NCBI E-utilities 2026-12-19). Replacement bound **derived** from published quartiles, **PMID 40526143** (n=181: median histological response 90%, IQR 60–100% ⟹ P(≥95%) ∈ [0.25, 0.50]); enforced by rejection sampling, 42.1% acceptance of 200,000 draws | **The kill criterion FIRED.** D4's lead over D1 does not survive: margin **+0.122 → −0.006** (D1 **0.311**, D4 **0.306**, overlapping 90% CIs). The DDR/SLFN11 cell state **survives unchanged** (0.937, CI 0.820–0.984), as does the whole S-gated top of the intervention ranking. A published 2×2 attributes ~25% of the collapse to the verified bound and ~67% to removing false precision. **Downstream: the driver-contingent lines got *less* dead** (MCL1 drop-out 99.1% → 91.3%; junction ASO/vaccine re-enters in 23.7%) | Stated before the run: D4 is no longer modal in a majority of accepted samples ⟹ retract `CASE-BASELINE.md` §3's headline. **It fired.** |

**Note on Sim 10.** Its *driver* posteriors are superseded by Sim 13 and its `RESULTS.md` carries a
correction banner. It is **not rewritten** — it is the record of what was concluded under the retracted
anchors. Its model *structure*, its cell-state result and its intervention logic all stand.

All results are research-simulation hypotheses, not medical advice.

---

## Sim 14 (night 4 of the nightly research lane, 2026-12-20)

| Sim | Question | Data | Headline result | Kill criterion |
|---|---|---|---|---|
| **14 — `14-ezh2-slfn11-chromatin-axis/`** | Does the **EZH2/PRC2 → SLFN11** axis — Era B's one mechanism spine that cleared the ADR-0020 gate (Gardner, **PMID 28196596**, established in **SCLC**) — transfer to the round-cell sarcoma family? | **DepMap 24Q4 Public** (figshare 27993248; `Model.csv` + `CRISPRGeneEffect.csv` reproduce Sim 02's sha256 exactly), **GDSC release 8.5** (425,826 measurements × 717 lines after the join), **ENCODE GRCh38 replicated peaks** for A673 (H3K27me3/H3K4me3/H3K27ac) and SK-N-MC, **Ensembl REST** GRCh38 coordinates. Hashes + recorded download failures in `MANIFEST.md` | **The axis is driver-contingent, and on the Ewing-like branch there is nothing to de-repress.** Ewing lines are SLFN11-**high** (median 6.51, **97.7th** pan-cancer percentile — above SCLC's 65.7), A673's *SLFN11* carries H3K4me3 0.865 / H3K27ac 0.663 and **zero H3K27me3**, and *SLFN11* knockout gives these lines a **fitness gain** (+0.170 vs −0.024, p = 6.8 × 10⁻¹⁰). The three CIC-DUX4 lines are SLFN11-**null** (0.28 median) — gene-specific, **not** an interferon-tone artefact and **not** a block silencing (SLFN12 is *higher*). **Unanticipated positive: H3K27me3 selectively marks *HLA-B*** — the lowest-expressed class-I gene in A673 — with *TAP1* and *ULBP1* bivalent: the repo's first **direct chromatin** evidence for the V3 → V4 MHC-I-priming bridge. **K-D is NOT TESTABLE:** 97–100% of GDSC lines never reach IC50 for any alkylator, and **cyclophosphamide — a prodrug that cannot act in vitro — still returns q = 1.7 × 10⁻⁴ with an opposite-signed AUC correlation**, which calibrates the temozolomide "hit" as extrapolation artefact | Four pre-registered in the script docstring. **K-A does not fire** (but splits on the driver); **K-B FIRES** — 0/27 round-cell lines are EZH2-dependent and PRC2 dependency is unrelated to SLFN11 expression pan-cancer (ρ ≤ +0.046); **K-C UNINFORMATIVE by construction** — the only round-cell line with H3K27me3 is on the SLFN11-high side; **K-D NOT TESTABLE**, reported as a data gap rather than a negative. Method control (SLFN11 → TOP1/PARP) replicates 5/5 and 9/9 |

All results are research-simulation hypotheses, not medical advice.
