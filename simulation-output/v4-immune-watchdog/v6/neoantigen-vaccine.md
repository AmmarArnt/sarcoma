# V4 Neoantigen Vaccine Specialist (clinical) — Run 6, night 15 (2026-12-27)

> ## **Clinical / Experimental — for awareness only.**
> **Nothing in this file is an option anyone can pursue tonight.** It is a literature-and-registry map of what exists, what it needs, and what it cannot yet be shown to need. Not medical advice; not a testing or treatment recommendation; no dosing, sequencing or timing for any individual (`SCOPE.md`). Every trial dose range, where mentioned, is what a published trial administered.

**Summary:** vaccine, engineered-T-cell and oncolytic-virus modalities for the fusion-unresolved round-cell phenotype, verified live on 2026-12-27; it excludes anything dietary, any individual's regimen, and any junction-specific construct design (none can be designed).
**Confidence: low** — every modality's *transfer* to this phenotype is `Theoretical`; the three inputs a vaccine most needs (surface peptide–MHC-I, antigen/TMB landscape, immune-infiltrate data on the index phenotype) have **not been measured and in the case of the last do not exist**.

---

## 0. The three gates that sit upstream of every entry

**Gate 1 — the driver is a coin flip (D1 0.311 ≈ D4 0.306, overlapping 90% CIs; `CASE-BASELINE.md` §3).** Do not read anything below as "CIC-DUX4 biology" or as "not CIC-DUX4".

**Gate 2 — MHC-I priming is a *hypothesis under test* (confidence 0.25), not a bridge.** A vaccine's effector arm is a CD8⁺ T cell that must see peptide–MHC-I on the tumour. Primary leg: p300/CBP inhibition, D1 branch only, `Preclinical-Animal`, abstract-sourced (inducible *CIC::DUX4* mouse model, PMID **41299516**, *Mol Cancer* 2025 — abstract read 2026-12-27, `[VERIFY]` against full text). **No V3 statement is a surface-protein claim; every one is transcript or chromatin. Surface peptide–MHC-I has never been measured on this phenotype or on any CIC-DUX4 tumour I could find.** The +0.2895 class-I module rise is **not** quoted as a positive (fell on its own compositional control, night 13).

**Gate 3 — K1 is unresolved (12 consecutive nights): immune-infiltrate data on the index phenotype does not exist.** `L-W1-K1-bound` (cytotoxic lymphocytes in 7/7 Ewing tumours, one rung down) *bounds* it; it does not resolve it. The only CIC::DUX4 human immune data I found is a **single case** (PMID **40128305**, *npj Precis Oncol* 2025: minimal baseline CD3/CD8/PD-L1, then CD8 influx with PD-1/LAG-3 co-expression after nivolumab + relatlimab; n = 1, D1-branch, abstract only). Nothing here is built on K1 being resolved.

**mRNA-vaccine team: NOT DISPATCHED for run 6 → the platform findings I would normally consume are UNEXAMINED** — not absent, not negative, not infeasible. Conclusions that carry it are marked **[mRNA-UNEXAMINED]** below. I deliberately do **not** re-use run-1's anti-PEG/LNP statements (prevalence figure and `Kozma` citation were never re-verified; they are Era-A, out of date, and I could not re-check them tonight).

### The two-step fusion argument (junction-specific vaccines / TCR-T / CAR-T)
1. **Existence.** A *CIC::DUX4* junction neoepitope has a target only if a CIC-fusion exists. D1 (0.311) + D2 (0.105) ≈ 0.42 is the fusion-bearing mass; under D3/D4/D5 (≈ 0.56) there is **no junction at all**, and the junction is not a "weak target" there — it is absent.
2. **Specification.** Even on D1, the fusion is by definition *cryptic* — short-read callers have already failed to see it (PMID 24950227) — so the **breakpoint sequence, and therefore the peptide, is unknown**. A construct cannot be designed from an unobserved sequence. Step 2 binds independently of step 1: resolving the driver (long-read WGS + RNA-seq) would clear step 2 *only* on D1, and would simply close the question on D4. Registered precedent agrees: PerVision (NCT06094101) lists **fusion-breakpoint RNA-seq data available at registration** as an inclusion requirement (§1.2).

### Retired from the Era-A file (`../neoantigen-vaccine.md`, preserved, not edited)
Not carried forward: the tazemetostat dose/sequence-timing hypothesis (out of scope under `SCOPE.md` §3–4 and rests on the MHC-I step as if proven); the "GPC2 / Mitra" citation (not re-verified); the anti-PEG prevalence figure; **and a factual error — NCT04486378 is *not* a urothelial atezolizumab trial** (see §2).

---

## 1. Ranked entries (defensibility **for this phenotype**, not strength of evidence elsewhere)

Axes kept separate: tier / Directness (docs/10; **no P0 anchor**) / feasibility. F-bands are coarse and perishable. "Dep" = depends on Gate 2 (MHC-I bridge).

| # | Entry | Tier (here) | Fusion tag | Dep: MHC-I bridge | Dep: mRNA-UNEXAMINED | Directness |
|---|---|---|---|---|---|---|
| 1 | Autologous tumour-lysate DC vaccine, post-chemotherapy, Ewing/RMS (+ lymphocyte infusion ± IL-7) | `Clinical-Trial` (non-randomised) | **fusion-agnostic** | **Partly** — T-cell response to lysate is what was measured; killing still needs class-I or class-II presentation | No | P1 (Ewing/RMS) |
| 2 | Surface-antigen CAR (B7-H3 / GD2 / HER2 …) | `Clinical-Trial` (phase 1, paediatric solid tumours) / `Theoretical` here | **fusion-agnostic** (target must be *measured*) | **No — MHC-independent** (this is its distinguishing feature) | No | P1/P2 |
| 3 | Personalised mutanome vaccine (peptide or mRNA) | `Clinical-Trial` (melanoma phase 3; PDAC phase 1) / `Theoretical` here | **fusion-agnostic**, but **TMB-limited** | **Yes** | **Yes if mRNA/LNP** | P3 |
| 4 | Oncolytic virus as in-situ vaccination | `Clinical-Trial` (sarcoma, one phase 2) / `Theoretical` here | **fusion-agnostic** | Indirect (aims to *raise* it; unproven in this phenotype) | No | P2, then collapses |
| 5 | Junction-specific vaccine; junction TCR-T; MAGE-A4/NY-ESO-1 TCR-T | `Established` (synovial TCR-T only) / `Theoretical` here | **FUSION-CONTINGENT (HOLD)** for junction; **antigen-contingent** for MAGE-A4/NY-ESO-1 | **Yes** (TCR needs pMHC-I) | No | P0 junction n/a; P4 otherwise |

Ordering logic: #1 has direct round-cell-family human data and needs no sequencing; #2 is the only entry **not downstream of Gate 2** but its own gate (surface-antigen density) is unmeasured; #3 has the strongest evidence anywhere but the weakest transfer (TMB, Gate 2); #4 is ADR-0019's `Theoretical` line; #5 is held.

### 1.1 Whole-tumour-lysate / dendritic-cell vaccines — round-cell family, verified
- **Mackall-group adjuvant immunotherapy, PMID 26823601** (*Clin Cancer Res* 2016; abstract read 2026-12-27): 43 enrolled, 29 treated with autologous lymphocytes + tumour-lysate/KLH-pulsed DC vaccine ± recombinant human IL-7 after standard therapy. T-cell responses to autologous lysate in **62%**; 5-yr OS **73% with vs 37% without** a response (P = 0.017); newly-diagnosed metastatic Ewing/RMS 5-yr OS 77% vs 25% in an earlier cohort; IL-7 enhanced CD4 recovery. **Caveats that bind the claim:** non-randomised, historical comparison, response-vs-survival comparison is vulnerable to guarantee-time bias, and "Ewing/RMS" is pooled. `Clinical-Trial`; **not** evidence the vaccine worked. `[VERIFY]` (abstract only).
- **FANG (GM-CSF + TGFβ-knockdown autologous cells), PMID 25917459** (*Mol Ther* 2015): 12 Ewing patients; no grade ≥ 2 drug-related toxicity; ELISPOT to autologous tumour cells 0/8 at baseline → 8/8 after; 1 PR; 1-yr survival 75%. Phase 1, immunogenicity not efficacy. `Clinical-Trial`.
- **Decitabine + DC (MAGE-A1/A3, NY-ESO-1) peptide vaccine, PMID 26105625** (*CII* 2015): 15 enrolled / 10 evaluable (neuroblastoma, Ewing, osteosarcoma, RMS); 6/9 developed a response to the peptides; 1 CR. `Clinical-Trial` phase 1. Rationale: decitabine raised CT-antigen/MHC/ICAM-1 in sarcoma lines (PMID 24584817, `Preclinical-Cell`, "pharmacological levels" — achievability not established).
- **DC phase I/II incl. relapsing sarcoma, PMID 31799177** (*Front Oncol* 2019): safety primary; immune-monitoring only.
- **Why this is the most defensible vaccine entry here:** lysate delivers the tumour's own antigen set, so it needs **neither the fusion junction nor a sequenced mutanome**, and it has been given in the post-cytotoxic setting to Ewing/RMS patients. **What it does not do:** show that any T cell it induces can see peptide–MHC on *this* tumour (Gate 2), or that the CIC-like phenotype behaves like Ewing/RMS (no P0).

### 1.2 The registered fusion-contingent precedent — PerVision (and why it excludes the index phenotype)
- **NCT06094101**, individualized peptide vaccine (IPX) in metastasized **fusion-driven** sarcoma (RMS, Ewing, synovial), age ≥ 2 to < 40, phase I/II, n ≈ 30 screened. **Live status 2026-12-27: RECRUITING** (registry last update 2026-05-04). Construct per registry: one **class-II fusion-breakpoint peptide**, one **class-II mutation-based neopeptide**, a Survivin control peptide, TLR1/2 ligand XS15 in Montanide ISA 51 VG, three vaccinations every 28 days (as registered). Eligibility: CR or stable PR "at the end of adjuvant and/or maintenance cytotoxic treatment", **and fusion-breakpoint RNA-seq data available**.
- **Fusion tag: FUSION-CONTINGENT.** With no confirmed breakpoint the phenotype fails the inclusion gate on step 2 of the two-step argument. `Clinical-Trial` for fusion-confirmed Ewing/RMS/synovial; `Theoretical` here.
- **Design point worth keeping:** both peptides are **class II**. That engages CD4⁺ help and does not itself require tumour class-I — but whether CD4⁺ T cells can kill, or recruit killers, against a class-II-negative round-cell tumour is **not established** (`Mechanistic` at best).
- It is also the nearest **registered in-disease test of a post-chemotherapy-consolidation vaccine design** (see §4).

### 1.3 Personalised mutanome vaccines — strong elsewhere, weakest transfer here
| Evidence | What it shows | Source (live-read 2026-12-27) |
|---|---|---|
| Melanoma phase 2b, mRNA-4157 (V940) + pembrolizumab vs pembrolizumab, resected stage IIIB–IV | RFS HR 0.561 (95% CI 0.309–1.017), p = 0.053, n = 157, median follow-up ~23–24 mo | PMID **38246194** (*Lancet* 2024); NCT03897881 **ACTIVE_NOT_RECRUITING** (registry update 2026-09-08) |
| Melanoma phase 3, intismeran autogene + pembrolizumab vs placebo + pembrolizumab, n = 1137 | 24-mo RFS 82.2% vs 70.0% (P < 0.001); **piecewise HR 0.99 before 6 mo, 0.42 after 6 mo** — benefit emerges late; DMFS 88.5% vs 80.2% | PMID **43013837** (*NEJM* 2026, abstract only → `[VERIFY]`); NCT05933577 **ACTIVE_NOT_RECRUITING** (registry update 2025-09-24) |
| PDAC phase 1, autogene cevumeran + atezolizumab + mFOLFIRINOX, n = 16 vaccinated | de novo neoantigen-specific T cells in **8/16**; responders had longer RFS (not reached vs 13.4 mo, P = 0.003) — **correlative, not randomised** | PMID **37165196** (*Nature* 2023); phase 2 NCT05968326 **ACTIVE_NOT_RECRUITING** (update 2026-12-04) |
| Same platform, CRC, ctDNA⁺ | **TERMINATED, "Sponsor decision"** (verified 2026-12; registry update 2026-12-22); no biological reason stated in the record — per ADR-0013 this is **unclassified** (R5-commercial vs R2 cannot be told apart from the record); it is **not** negative biology | **NCT04486378** (RO7198457 vs watchful waiting; this is the correction to the Era-A file) |

- **The sarcoma-relevant registered neighbours:** NCT06932861 (personalised mRNA vaccine, refractory **rhabdomyosarcoma**, early phase 1, n ≈ 5, RECRUITING, update 2026-10-26) and NCT05269381 (PNeoVCA, personalised **peptide** vaccine + pembrolizumab, advanced solid tumours, RECRUITING, update 2026-08-20; its listed interventions include cyclophosphamide and sargramostim). Neither is round-cell-specific.
- **The TMB problem (the biggest mechanistic problem for this entry — stated plainly).** Melanoma and (to a lesser degree) PDAC give the platform many candidate mutations; Ewing is described as a **low-TMB** fusion-driven malignancy in PMID 42674817 (*Cancer Genomics Proteomics* 2026, abstract only, `[VERIFY]`). **I found no verified TMB figure for CIC-rearranged sarcoma** and none for a CIC-fusion-negative phenocopy. Whether *any* tumour here carries enough expressed, high-binding non-self mutations to fill a ≥ 10-epitope construct is therefore **unknown, and the prior is unfavourable.** In the fusion-driven setting the single most recurrent non-self sequence — the junction — is exactly the one this phenotype cannot supply (two-step argument). Directness is P3 at best (solid tumour, named mechanism).
- **Two further transfer breaks:** (i) melanoma efficacy is shown **only combined with an anti-PD-1 arm**, so the vaccine's own contribution to a non-inflamed tumour is untested; (ii) the PDAC survival association is between "responder" and "non-responder" groups, not randomised arms.
- **Dep: MHC-I bridge — Yes. Dep: [mRNA-UNEXAMINED] — Yes** for the mRNA/LNP versions; the peptide platform (NCT05269381, PerVision) does not carry it.
- **Evidence in CIC-DUX4 specifically:** none.

### 1.4 Engineered T cells in sarcoma — verify the target, never assume it
**TCR-T (needs pMHC-I, i.e. Gate 2, plus HLA-A\*02 and a measured antigen).**
- **Afamitresgene autoleucel (afami-cel), MAGE-A4, HLA-A\*02:** SPEARHEAD-1 (PMID **38554725**, *Lancet* 2024; NCT04044768 **ACTIVE_NOT_RECRUITING**, registry update 2026-11-05): cohort 1 n = 52 (synovial 44, myxoid/round-cell liposarcoma 8), ORR **37%** overall, 39% synovial, **25% (2/8) MRCLS**; CRS 71% (one grade 3), lymphopenia 96%. **FDA: full approval reported 2026-06-22** (press-release-level source via search; **`[VERIFY]` against Drugs@FDA — not read directly tonight**; the label is for synovial sarcoma, HLA-A\*02 + MAGE-A4 by companion diagnostic). **EMA status: not checked tonight → unverified.** `Established` in **synovial sarcoma only** — a *different, SS18::SSX-driven disease*; for the index phenotype `Theoretical`. MAGE-A4 expression in CIC-like/Ewing-like round-cell sarcoma: **not found** in what I read.
- **Letetresgene autoleucel (lete-cel), NY-ESO-1:** NCT03967223 **ACTIVE_NOT_RECRUITING** (update 2026-08-11). A BLA submission by 2026-12-31 was reported as committed by the acquirer (search-sourced → `[VERIFY]`); I found no evidence of acceptance. Not approved as far as I could establish.
- **NY-ESO-1 in round-cell sarcoma must be measured, not assumed:** the only IHC series I read (PMID **22388761**, *Mod Pathol* 2012, 417 tumours, 76% of synovial sarcomas) reports Ewing sarcoma as "individual cases" positive and gives no per-histology rate for it; no CIC-rearranged result. `Preclinical-Cell`/pathology-level, abstract only.
- **CHM1319-specific TCR-T + oncolytic adenovirus in Ewing xenografts** (PMID 38318175, *Front Immunol* 2024): `Preclinical-Animal`; synergy shown; Ewing-restricted antigen.

**CAR-T / CAR-NK (MHC-independent — the one engineered-cell class that does *not* ride on Gate 2).**
- **HER2-CAR-T, PMID 25800760** (*JCO* 2015): 19 patients (16 osteosarcoma, **1 Ewing, 1 PNET, 1 DSRCT**), no DLT, 4/17 stable disease 12 wk–14 mo, median OS 10.3 mo. `Clinical-Trial` phase I/II; **no objective responses**; round-cell numbers are 3.
- **B7-H3 CAR-T:** NCT04483778 (children/young adults, recurrent solid tumours) **ACTIVE_NOT_RECRUITING**; NCT07751380 **RECRUITING**; NCT07428993 (consolidative, osteosarcoma only) **RECRUITING** — all read 2026-12-27. **GD2:** several phase 1 trials (e.g. NCT01953900 ACTIVE_NOT_RECRUITING; NCT07897968 NOT_YET_RECRUITING). Outcome data for round-cell patients: not found.
- **The target is the unmeasured thing.** GD2 in Ewing is described as heterogeneous and "often below the threshold required for CAR-mediated T-cell activation," and tazemetostat induced it **only model-dependently** (Research Square 2026 preprint, PMID 42539056 — **not peer-reviewed**; it also concludes against giving tazemetostat concurrently with GD2-CAR T cells because it impaired T-cell expansion, and notes tazemetostat's market withdrawal). B7-H3/CD276, STEAP1, PRAME, CD99, ENPP1 appear as comparator antigens in the Ewing target atlas (PMID 42674817) — *Ewing, RNA-level, not CIC*. **Surface expression on the index phenotype: never measured.**
- **ADR-0029:** any pooled DepMap-type expression claim for these targets must be split into **24 Ewing and 3 CIC-DUX4 lines, with the three CIC-DUX4 values listed**; on seven of seven lane-claimed genes the three CIC-DUX4 lines sat below the Ewing median. I have **not** computed this tonight; read every Ewing-derived target above as an **Ewing / P1** claim.
- Fusion-induced surface targets (e.g. IL1RAP, PMID 41973074, induced by *EWSR1-ETS*, ADC not CAR) are **fusion-contingent by construction**.

### 1.5 Oncolytic viruses as in-situ vaccination (ADR-0019; stays `Theoretical` for this phenotype)
- **T-VEC + pembrolizumab, PMID 31971541** (*JAMA Oncol* 2020): single-institution phase 2, **n = 20** mixed histologies, best ORR at 24 wk **30%** (95% CI 12–54%), overall ORR 35%, grade 3 TRAE 20%. **NCT03069378: ACTIVE_NOT_RECRUITING, registry update 2026-07-17.** Requires injectable lesion(s). `Clinical-Trial`. Wide CI, no Ewing/round-cell stratum reported in the abstract.
- **Round-cell-specific evidence is preclinical and mixed:** patient-derived Ewing cultures expressed ICAM-1 and were sensitive to coxsackievirus A21, *unlike established Ewing lines* (PMID 43022387, *Mol Ther Oncol* 2026) — i.e. susceptibility depends on the model; XVir-N-31 (YB-1-driven adenovirus) + CDK4/6 inhibition raised HLA-I and DC-stimulatory capacity in Ewing xenografts (PMID 36892582, *Clin Cancer Res* 2023). `Preclinical-Animal`/`Preclinical-Cell`. **No CIC-DUX4 oncolytic data found.**
- Registered sarcoma OV trials seen: NCT06660810 (neoadjuvant T-VEC, ACTIVE_NOT_RECRUITING), NCT06126510 (VG161, status RECRUITING but **registry verified only 2024-12 → stale**). 
- **Mechanistic role:** releases the tumour's own antigen set without sequencing and supplies PAMP/DAMP adjuvant — it addresses *recognition*, not *effector availability*. Honest limit: it needs lesions that are accessible to injection, and nothing shows it raises surface class-I in this phenotype. **Dep: MHC-I bridge — indirect/unproven. mRNA: not carried.**

---

## 2. Registry/PMID verification ledger (all read live 2026-12-27)

| ID | What | Live status / check |
|---|---|---|
| NCT03069378 | T-VEC + pembro, sarcoma | ACTIVE_NOT_RECRUITING (2026-07-17) |
| NCT03897881 | mRNA-4157 + pembro, melanoma ph2b | ACTIVE_NOT_RECRUITING (2026-09-08) |
| NCT05933577 | intismeran ph3 melanoma | ACTIVE_NOT_RECRUITING (2025-09-24) |
| NCT05968326 | autogene cevumeran PDAC ph2 | ACTIVE_NOT_RECRUITING (2026-12-04) |
| NCT04486378 | RO7198457, ctDNA⁺ CRC | **TERMINATED – Sponsor decision** (2026-12-22); *not urothelial* |
| NCT04044768 | SPEARHEAD-1 | ACTIVE_NOT_RECRUITING (2026-11-05) |
| NCT03967223 | lete-cel master protocol | ACTIVE_NOT_RECRUITING (2026-08-11) |
| NCT06094101 | PerVision | RECRUITING (2026-05-04) |
| NCT07089992 | URSa-1 pembrolizumab, ultra-rare sarcomas **incl. CIC-rearranged**; primary = response rate | RECRUITING (2026-07-28); start 2025-12-04 |
| NCT06932861, NCT05269381, NCT04433221 (CAR-T + vaccine combo, sarcoma; NOT_YET_RECRUITING), NCT04483778, NCT07751380, NCT07428993, NCT06660810, NCT06126510 | as above | read; statuses as stated |
| PMIDs | 26823601, 25917459, 26105625, 24584817, 31799177, 38246194, 37165196, 43013837, 38554725, 25800760, 31971541, 22388761, 38318175, 36892582, 43022387, 41299516, 40128305, 40627445, 38318504, 42674817, 42539056, 41973074 | all returned by `scripts/pubmed_fetch.py` this run; **abstract-sourced → `[VERIFY]` for any number quoted** |
| Afami-cel FDA full approval 2026-06-22; lete-cel BLA by 2026-12-31 | — | **web-search sourced only; `[VERIFY]` against Drugs@FDA**; EMA not checked |

Grounding (OpenMed, `--team v4-neoantigen`): **ran, exit 0** — `neoantigen-vaccine.grounding.tsv`. Recognised: pembrolizumab, T-VEC, afami-cel, lete-cel, decitabine, tazemetostat, ifosfamide, NY-ESO-1, MAGE-A4, HLA-A, TAP1, EZH2, EP300, CREBBP, GD2, HER2, IL1RAP, the three sarcoma entities, "cevumeran" (partial; 0.679). **Not recognised / fragmented:** "neoantigen", "tumor mutational burden", "B7-H3" (split to B7 / H3), "intismeran autogene" (partial). Grounding confirms terms are biomedical names — it is not verification.

---

## 3. Immune-visibility evidence that every vaccine entry inherits

| Finding | Tier | Branch | Source |
|---|---|---|---|
| *CIC::DUX4*/P300/CBP suppresses MHC-I; P300/CBP inhibition or fusion knock-down restores MHC-I expression and drives regression in a mouse model | `Preclinical-Animal` | **D1 only** | PMID 41299516 |
| Ewing biopsies pre/post pembrolizumab (SARC028): resistant neighbourhood = high TGF-β, low IFN, **low HLA class I**; infiltration unchanged by pembrolizumab | `Clinical-Trial` (correlative biopsies) | Ewing / P1 | PMID 40627445 |
| Advanced paediatric solid tumours: HLA class I expression heterogeneous; class-I loss tied to HLA-B/TAP transcriptional silencing; Ewing HLA class-II LOH ~23–28% | `Clinical-Trial` cohort (genomics/IHC) | Ewing among many | PMID 38318504 |
| One CIC::DUX4 patient responded to nivolumab + relatlimab from a cold baseline | case report, n = 1 | D1 | PMID 40128305 |

**Reading:** both ends point the same way — low class-I is the *expected* state, not a surprise — and the only route shown to raise it is D1-specific and murine. **Inflammation-state lens (ADR-0006):** a vaccine adjuvant or OV raises inflammatory signalling by design; whether that is anti-tumour activation, tumour-promoting inflammation, or treatment toxicity is not distinguishable from any datum here, and lowering inflammation elsewhere in this catalog would not be evidence of improved anti-tumour immunity.

---

## 4. The post-chemotherapy window — mechanistic claim only, and how it would be tested

- **Mechanistic tension (no timing to any individual).** Lowest tumour burden and synchronous antigen release after cytotoxic therapy favour vaccination; but a T-cell-dependent vaccine needs a T-cell repertoire, and **T-cell reconstitution after cytotoxic/lymphodepleting therapy lags NK-cell recovery**. `Mechanistic`; `[no direct citation; carried from chemosensitivity-ddr-cellstate-layer.md, which is forward-lane; its §5 source was refuted (C7) and the window argument stays forward-lane per CASE-BASELINE §7]`. The in-disease hint I *can* cite: the Mackall regimen pairs vaccination with autologous lymphocytes and IL-7 specifically, and IL-7 increased CD4 recovery (PMID 26823601) — consistent with reconstitution being limiting, not proof.
- **Registered designs already sit in the window:** PerVision vaccinates after completion of cytotoxic therapy in CR/stable PR (NCT06094101); the SJ B7-H3-CAR trial gives CAR-T "at the end of upfront chemotherapy" in osteosarcoma (NCT07428993). Neither randomises timing.
- **Study that would test a window claim (not an instruction):** within one vaccine platform and one disease, randomise or at minimum pre-stratify participants by **interval since last cytotoxic dose and by CD4/CD8 count and TCR-repertoire diversity at vaccination**; primary outcome = **vaccine-specific T-cell frequency by multimer/ELISpot with clonotype tracking** at fixed post-dose intervals; secondary = NK/T reconstitution kinetics. Confounds to pre-specify: tumour burden, steroid/G-CSF exposure, age. **Falsified if** vaccine-specific T-cell response rate is flat across reconstitution strata.

---

## 5. Forward hypotheses

**[Forward Hypothesis 1] — A class-I-bypassing modality can pass a test the class-I-dependent ones fail (`Theoretical`; fusion-agnostic).**
*Statement:* if the index phenotype is class-I-low (the Ewing-family prior, PMIDs 40627445/38318504), a surface-antigen CAR or CAR-NK is not downstream of Gate 2, so the decision-relevant measurement for it is **surface antigen density**, not peptide–MHC.
*Mechanism:* CAR recognition is MHC-independent; its requirement is antigen density above an activation threshold (GD2 in Ewing is reported below it, preprint PMID 42539056).
*Test (in-silico first, runnable on public data):* compute CD276/B7-H3, GD2-synthesis enzymes (e.g. *B4GALNT1*, *ST8SIA1*), STEAP1, PRAME, ENPP1 across DepMap round-cell lines **reporting the 24 Ewing and 3 CIC-DUX4 lines separately with the three CIC-DUX4 values listed, estimator and pseudocount declared** (ADR-0029/0030), then orthogonal protein (flow/IHC) on any available CIC-DUX4 model. *Falsifier:* the three CIC-DUX4 lines sit below the Ewing median and near the detection floor for all candidate targets (the ADR-0029 pattern), or protein density is below published CAR thresholds. *Why untested:* no CIC-DUX4 surfaceome; n = 3.

**[Forward Hypothesis 2] — Restored class-I does not mean restored vaccine targets (`Mechanistic`; D1 branch).**
*Statement:* in *CIC::DUX4* cells, p300/CBP inhibition raises class-I at the transcript/chromatin level (PMID 41299516) but the **immunopeptidome it exposes is dominated by self/lineage peptides**, because mutation- and junction-derived epitopes are few (low TMB, cryptic junction); a vaccine would then prime T cells against peptides that are not on the surface.
*Test:* HLA-I immunopeptidomics (mass-spec ligandomics) of *CIC::DUX4* mouse and human models ± p300/CBP inhibitor, scored for (a) total presented peptides and (b) fraction mapping to mutations/the junction; also the first **surface** pMHC-I measurement in this tumour class. *Falsifier:* non-self peptides recovered in numbers sufficient for a vaccine panel, **or** no increase in presented peptides despite increased class-I transcripts (which would instead falsify the V3 bridge itself). **No additivity assumed with any retinoid arm — expected antagonism, untested.**

**[Forward Hypothesis 3] — Antigen-agnostic vaccination is limited by reconstitution, not by antigen, and a lymphocyte-support arm could shift it (`Mechanistic`/`Theoretical`; fusion-agnostic).**
*Statement:* for a lysate/DC or OV in-situ platform, response rate scales with post-chemotherapy T-cell recovery; the Mackall IL-7 arm is the existing hint. *Test:* the stratified design in §4. *Falsifier:* flat response across strata. *Why untested:* historical vaccine trials did not stratify by interval; IL-7 was not randomised in PMID 26823601.

---

## 6. What I could not establish

1. **TMB / expressed-mutation count for CIC-rearranged sarcoma or any fusion-negative phenocopy** — not found. The "low-TMB" premise rests on Ewing (abstract-only atlas).
2. **Surface peptide–MHC-I** on this phenotype or any CIC-DUX4 tumour — never measured; nothing in V3 is a surface claim.
3. **K1** — immune-infiltrate data on the index phenotype **do not exist**; n = 1 CIC::DUX4 case is the entire human immune record I found.
4. **MAGE-A4, NY-ESO-1, B7-H3, GD2, HER2 expression** in CIC-like / fusion-unconfirmed round-cell tumours — not found; Ewing IHC reports "individual cases" only.
5. **Afami-cel FDA full-approval date, lete-cel BLA status, EMA status** — web-search-level, `[VERIFY]` against Drugs@FDA/EMA.
6. **Full-text verification** of every quoted PMID — abstracts only; numbers `[VERIFY]`.
7. **mRNA-platform dependency — UNEXAMINED** (not dispatched): carries §1.3 mRNA/LNP lines, the pre-existing-immunity question, and any LNP-specific hypothesis. Not absent, not negative, not infeasible.
8. **Whether NCT04486378's termination reflects biology** — record says "Sponsor decision" only.
9. **Red-team (one pass).** *Load-bearing assumption:* that Gate 2 (class-I) stays unresolved — if surface pMHC-I were shown high, entries #1/#3/#5 move up and the CAR entry's distinguishing advantage disappears. *Disconfirmation searched:* positive melanoma/PDAC data are the strongest evidence **for** vaccines, but they are external to this phenotype; the strongest evidence **against** transfer is low class-I in SARC028 Ewing biopsies and the TMB prior. *Alternative outside the lane:* a **non-T-cell, innate-effector route** (NK / antibody-dependent) fits the same low-class-I data and belongs to the NK specialist and `immune-watchdog-expansion.md`, not here — flagged, not forced. *Flip test:* if the driver resolves to D4, every junction entry is void and all else is unchanged; if D1, step 2 still blocks until the junction is sequenced. *Steer audit:* the assignment steered toward vaccines; I am testing it, and my ranking puts the one entry *not* downstream of the vaccine mechanism (#2) second.
10. No dietary entries exist in this file, so `sarcoma-chemo-interactions` was not applicable; protocols that include low-dose cyclophosphamide or lymphodepletion (e.g. NCT05269381; CAR/TCR-T conditioning) interact with the immune-reconstitution question in §4 and are a pharmacist/oncologist matter for any individual.

## 7. Atypical-case note
**FUSION-CONTINGENT — possibly inapplicable (HOLD):** CIC::DUX4 junction vaccines, junction TCR-T/CAR-T, PerVision-type fusion-breakpoint peptide, IL1RAP-type fusion-induced targets. **FUSION-AGNOSTIC (still applicable, still gated by Gates 2–3):** lysate/DC vaccines, mutanome vaccines (TMB-limited), surface-antigen CAR/CAR-NK (target-measurement-limited), oncolytic viruses.
**Revisit when:** a long-read WGS/RNA-seq or methylation result resolves the driver; a surface-pMHC-I or surfaceome dataset exists for any CIC-DUX4 model; NCT07089992 (URSa-1, includes CIC-rearranged) or NCT06094101 reports; or an EMA/FDA primary source is read for the TCR-T entries.

*Research simulation / hypothesis generation only — not medical advice, not a testing or treatment recommendation.*
