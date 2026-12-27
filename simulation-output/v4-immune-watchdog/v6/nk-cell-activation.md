# V4 NK Cell Specialist — Run 6, night 15 (2026-12-27) — Era B

**One-line summary:** Re-examines the NK / missing-self route against what is actually published for Ewing-family and CIC::DUX4 tumours, tests the claim that this route "gets stronger as the V3 MHC-I priming bridge weakens", and covers stress-ligand biology, the IL-15 axis, ADCC (GD2), adoptive/CAR-NK, NKG2A/HLA-E, a mechanistic post-chemo-window claim, and a deliberately short dietary track. It excludes T-cell/checkpoint mechanics, microbiome, and neoantigen/junction-specific vaccines (other specialists), and it excludes anything person-level (`SCOPE.md`).

**Confidence: low-to-medium.** The immunology of missing-self is textbook, and Ewing-family NK susceptibility is well documented in vitro. But the premise that the *index* tumour is MHC-I-low has never been measured, NK presence in it is unknown (K1), and the one quantitative Ewing study of the class-I dial (PMID 21191066) shows a **threshold**, not a monotone "lower MHC-I → more killing". The route is robust to the failure of V3 priming; it is not shown to be effective.

**Run constraints honoured.** mRNA-vaccine team not dispatched → any vaccine-induced innate/NK conclusion carries **UNEXAMINED** dependency (none is drawn here). No surface-protein claim is made about the index tumour; every "MHC-I-low" statement below says what was measured (IF on tissue, flow on lines, transcript) and in what tissue. The +0.2895 class-I module rise is not used. Driver is a coin flip (D1 0.311 ≈ D4 0.306); every entry is tagged. No CRISPR numbers are used (CIC-DUX4 n = 0 in the CRISPR matrix), and no DepMap expression numbers are quoted — none were computed tonight.

---

## 1. Status of the premise — what has and has not been measured

| Question | What exists | Tier / rung | Index phenotype? |
|---|---|---|---|
| Is Ewing-family tumour MHC-I-low? | Partial/complete absence of HLA class I in **79% of 67 EWS tumours** by immunofluorescence; **lung metastases consistently lacked** class I; tendency to loss on progression; constitutive heterogeneity attributed to regulation (IFNγ-inducible) not structural loss. Berghuis et al., *J Pathol* 2009, **PMID 19274709** (abstract read) | Preclinical-Cell + human tissue (descriptive), P1 | **Never measured.** |
| Same, transcript level | HLA-A/B/C expression correlates *negatively* with stemness score across 1134 paediatric small-round-blue-cell tumours incl. ESFT n=117, r = −0.46, *Cancers* 2022, **PMID 35892842** (bulk transcriptome) | Mechanistic (transcript), P1 | No |
| Is CIC::DUX4 tumour MHC-I-low? | Inducible-**mouse** CIC::DUX4 model: CIC::DUX4/P300/CBP **suppresses MHCI**; CIC::DUX4 inactivation or P300/CBP inhibition restores MHCI and converts a "cold" to "hot" microenvironment. *Mol Cancer* 2025, **PMID 41299516** (abstract read; whether the readout is surface protein or transcript is `[VERIFY]` — not established from the abstract) | Preclinical-Animal, P0-class **only if D1** | **No — fusion-negative case; applies in proportion to D1+D2 (~0.42).** |
| Immune infiltrate in CIC::DUX4 | One case report: pre-treatment sample with scarce CD3+/CD8+/FOXP3+ cells, negligible PD-L1/PD-1; response to nivolumab + relatlimab with CD8 influx. *npj Precis Oncol* 2025, **PMID 40128305**. NK cells not reported in the abstract. | n = 1, Clinical observation | No |

**Reading.** Two *different* mechanisms (an Ewing-family regulatory/IFN-dependent state; a CIC::DUX4/p300-dependent suppression) both predict low class I. The *conclusion* "index tumour is MHC-I-low" is therefore weakly over-determined across the driver posterior, but it remains an **inference, not an observation**. K1 is unresolved (12 nights): immune-infiltrate data on the index phenotype do not exist; night 8's `L-W1-K1-bound` (cytotoxic lymphocytes in 7/7 Ewing tumours, one rung down) bounds but does not resolve it. **I cannot assert NK cells are present in the index tumour.**

---

## 2. The argument — why the missing-self route survives the V3 bridge downgrade (and what the data really say)

### 2.1 The claim as handed to me
"An MHC-I-low tumour that evades CD8 T cells is, for the same reason, an NK target; V3's class-I restoration bridge is now a hypothesis (0.25); the NK route gets stronger as that story weakens."

### 2.2 What survives, stated exactly
1. **Independence from the restoration bridge (survives, strongly).** NK recognition of Ewing cells is driven chiefly by *activating* ligands. In *Mol Immunol* 2008 (Verhoeven et al., **PMID 18657862**): all 7 EWS lines lysed by allogeneic NK; lysis increased by IL-15; lysis depended on combined NKG2D + DNAM-1 signalling (blocking either abolished lysis by resting NK); **induction or blockade of HLA class I "did not significantly influence lysis"**; the authors conclude activating, not inhibitory, signals determine susceptibility. Cho et al., *Clin Cancer Res* 2010 (**PMID 20542985**): EWS lines median cytotoxicity 87.2% (5 lines, expanded NK, 1:1), "not related to levels of expression of NK receptor ligands". So the route does not need class I raised, lowered, or measured to be mechanistically live. **If V3 fails to raise class I, nothing in this route breaks.** Tier: Preclinical-Cell, P1 (Ewing lines). Fusion-agnostic *as a mechanism*; applicability to the index tumour is by Ewing-family transfer (P1) and carries the D4 branch most directly.
2. **It is an anti-correlate of V3's success, not of V3's failure (survives, and is the sharper form of the claim).** Verhoeven's and Cho's Ewing lines are susceptible *at baseline class-I levels*. The only quantitative study of the class-I dial in Ewing (*J Immunol* 2011, **PMID 21191066**, abstract read) found that **lowering MHC-I on monolayers did not change NK susceptibility, whereas raising it made cells resistant**; 3-D spheroids with higher class I were "highly resistant" with greatly reduced NK activation; the authors define a **threshold** that predicts the number of NK-resistant cells. Therefore the NK route is *flat* below a class-I threshold and *collapses* above it. The route is only damaged by V3 priming if priming **crosses the threshold** — and a bridge at confidence 0.25 makes that crossing less likely, not more.

### 2.3 What does NOT survive (correction to the framing)
**"Lower MHC-I → more NK killing" is not supported in Ewing.** Below the threshold, killing does not rise as class I falls (PMID 21191066, 18657862). So the honest statement is *"the NK route is orthogonal to the priming bridge and is damaged only by its success"* — a **portfolio/ranking** statement (relative weight within V4 rises when the T-cell arm's prerequisite weakens), **not** a statement that NK efficacy rises. Tier of the full argument: **Mechanistic** (Preclinical-Cell premises, P1; applied by inference to an unmeasured phenotype).

### 2.4 Attack on the argument — what would make it wrong (ranked by how much each would change the conclusion)
| # | Objection | Evidence | Verdict |
|---|---|---|---|
| O1 | **The MHC-I-low neighbourhood is also the TGF-β-high, NK-suppressive neighbourhood.** In paired SARC028 Ewing biopsies, a poor-response neighbourhood (CN10) was enriched for a tumour subpopulation with *high TGF-β response, low IFN response, low HLA class I*; IFN response, class I and immune infiltration correlated. *Clin Cancer Res* 2025, **PMID 40627445**. A TGF-β-imprinting NK programme exists precisely because TGF-β suppresses NK in Ewing TME (**PMID 39266215**, **42398968**). | Same cells that make the missing-self premise true carry the signal that disables the effector. | **Strongest.** Premise and effector failure co-localise. Load-bearing for the whole route. |
| O2 | **NK function is impaired at baseline and by contact.** EWS patients at diagnosis (n = 11) had reduced NK cytotoxicity despite normal counts and *increased* NKG2D; restored by IL-15 in vitro (PMID 18657862). 40 h co-culture with sarcoma cells reversibly down-regulated NKG2D, DNAM-1, NKp30 (contact-dependent, TGF-β-independent); 5-day IL-15 pre-activation prevented NKG2D loss; **CD16/ADCC was spared** (*Cancer Immunol Immunother* 2013, **PMID 23624801**). | Prolonged exposure self-exhausts the activating-receptor arm. | Real; mitigated by IL-15 and by the CD16 route (§4), in vitro only. |
| O3 | **Ligand ≠ outcome in vivo; and NK-engineering failures.** GD2-CAR-NK killed GD2+ EwS in vitro but **failed to eliminate xenografts**, with tumour HLA-G up-regulation (*Oncoimmunology* 2017, **PMID 28197367**). Expanded NK reduced **lung metastasis but not primary growth** in xenografts, with trafficking limits (**PMID 28507811**). | Efficacy is site-dependent and trafficking-limited. The lung-metastasis result is the one *favourable* site-specific signal. | Preclinical-Animal; mixed. |
| O4 | **HLA-E/NKG2A persists when classical class I is low.** HLA-E was detected on tumour or myeloid cells in a majority of EwS biopsies, and induced by IFNγ and by GD2-CAR-T; NKG2A rose on the CAR-T cells; HLA-E had *limited functional impact on CAR-T* (*Cancers* 2021, **PMID 34201079**). That study did **not** test NK killing, so NKG2A/HLA-E as an NK brake in Ewing is **unresolved, not refuted**. | Open. If HLA-E is constitutive, "class-I-low" does not remove all inhibitory input. | Unknown direction. |
| O5 | **Low NK infiltration; "doubly cold".** The CIC::DUX4 case was immune-poor at baseline (PMID 40128305); a 2024 abstract Background states NK number/function are low in ES tumours (PMID 39266215 — author statement in a background sentence, primary source `[VERIFY]`). NK infiltration of the index tumour is unmeasured (K1). | If the tumour is low-ligand *and* NK-poor, the route has no purchase. | Unmeasured; possible. |
| O6 | **Pretreated host.** Prior alkylator/anthracycline chemotherapy and **whole-lung irradiation** may attrite or functionally exhaust the NK compartment. I found **no** study of NK function after whole-lung irradiation in sarcoma (PubMed: one query on lung × NK × irradiation × exhaustion, 10 hits, none relevant; **other sources not searched**). | Absence of evidence in either direction. | Unestablished; see §6. |
| O7 | **No durable NK-monotherapy solid-tumour benefit is established.** The Ewing clinical NK evidence is two haploidentical-HSCT patients in long CR with GvHD and donor-NK effect (Bone Marrow Transplant 2015, **PMID 26039213**, n = 2) and a phase 2 haplo-HSCT + donor-NK trial (STIR, **NCT02100891**) that was **terminated for slow enrolment (15 of 20), not for futility** (registry, accessed 2026-12-27) — so no efficacy conclusion either way. | Clinical evidence is thin, not negative. | Do not read STIR as failure (R5-type attrition per ADR-0013). |

**Net:** the argument is sound as a statement about *dependency structure* (the route does not need V3). It is **unsupported as a statement about efficacy** and is most exposed to O1/O5. Tag: **driver-robust, assumption-contingent** on (a) NK presence and (b) a non-NK-suppressive TME — both unmeasured in the index phenotype.

---

## 3. Stress-ligand / missing-self biology — what is Ewing-specific vs generic

| Axis | Ewing / round-cell-specific evidence found | Solid-tumour-generic | Tier | Fusion tag |
|---|---|---|---|---|
| NKG2D ligands (MICA/MICB/ULBP1–6) | Ligands for NKG2D and DNAM-1 expressed on EWS lines and primary tumour cells by FACS/IHC; lysis requires NKG2D + DNAM-1 (PMID 18657862). **Abstract does not name which individual ligands**; per-ligand data `[VERIFY]` full text. Cho 2010: killing not correlated with ligand level (PMID 20542985). | MICA/MICB shedding (ADAM10/17) → soluble-ligand NKG2D down-modulation (`immune-watchdog-expansion.md` C1; no sarcoma PMID verified) | Preclinical-Cell (P1) / Mechanistic | Fusion-agnostic |
| DNAM-1 ← PVR/CD155, Nectin-2 | DNAM-1 required (PMID 18657862). Per-ligand Ewing expression not extracted. | TIGIT outcompetes DNAM-1 at PVR; anti-TIGIT phase 3 failures (expansion file B4) | Mechanistic | Fusion-agnostic |
| NKp30 ← B7-H6 | **Not found.** PubMed query (Ewing × PVR/CD155/DNAM-1/MICA/ULBP/B7-H6, 7 hits) returned no B7-H6 Ewing paper. NKp30 down-regulation by co-culture seen (PMID 23624801). | — | Mechanistic | Fusion-agnostic |
| HLA-E → NKG2A | HLA-E common in EwS biopsies (PMID 34201079); NK functional consequence untested there. Anti-NKG2A: monalizumab trials listed on ClinicalTrials.gov are non-sarcoma (e.g. NCT06503614 NMIBC, NCT05903092 SCLC, both recruiting; accessed 2026-12-27); a different anti-NKG2A, S095029, phase 1 in advanced solid tumours **NCT05162755**, status COMPLETED (registry 2026-05-12 update), published *J Immunother Cancer* 2026 **PMID 42103356** (abstract only read; efficacy not extracted). **No Ewing/round-cell NKG2A trial found.** Phase-3 outcomes of monalizumab not verified — not asserted. | Standard immunology | Clinical-Trial (other tumours) | Fusion-agnostic |
| HLA-G | Induced in EwS by CAR effectors; GD2-CAR-NK xenografts up-regulated HLA-G (PMIDs 28197367, 34201079) | — | Preclinical-Animal | Fusion-agnostic |

**CIC-DUX4 branch.** Every ligand row above comes from Ewing material. The CIC-DUX4 branch is unsplit/unmeasured for all of them; **read the table as P1 (Ewing) claims** (ADR-0029). I computed no DepMap expression tonight, so I give no per-line CIC-DUX4 values (see candidate lead rows).

---

## 4. Clinical / Experimental track (awareness only — not a recommendation)

Feasibility bands are indicative; re-map against `translational-feasibility-layer.md`. All statuses below read from registries on **2026-12-27**.

### 4.1 IL-15 axis (N-803 / nogapendekin alfa inbakicept; ALT-803 is the historical name) — fusion-agnostic
- **Mechanism:** IL-15Rα-sushi/IL-15N72D superagonist signalling through IL-2/15Rβγ on NK and CD8 cells; does not preferentially expand Tregs (class property of IL-15 vs IL-2; standard immunology, no PMID asserted).
- **Regulatory (FDA, openFDA Drugs@FDA + label endpoint, accessed 2026-12-27):** ANKTIVA, **BLA761336**, original approval **2024-04-22**; most recent submission "SUPPL AP" 2026-10-14 (content of that supplement **not read**). Indication on current label text: **in combination with BCG for BCG-unresponsive non-muscle-invasive bladder cancer (adults)**. **No sarcoma indication.** EMA status: **not verified (EMA site returned HTTP 403 to my fetch) — `[VERIFY]`.** Tier: **Established** (bladder only).
- **Sarcoma-relevant trial:** **NCT07261657**, early phase 1, **RECRUITING** (verified 2026-12; start 2026-04-13), N-803 in synovial sarcoma and myxoid/round-cell liposarcoma **previously treated with adoptive cell therapy** — i.e. aims to sustain transferred cells; **fusion-driven (SS18::SSX / FUS::DDIT3) populations and not NK-directed**; it does not transfer to the index phenotype except as feasibility precedent. Related NK + ALT803 trial NCT02890758 (completed 2023-02) enrolled haematologic malignancies only.
- **Ewing-relevant preclinical:** IL-15 restored impaired NK cytotoxicity of EWS-patient NK in vitro (PMID 18657862) and prevented contact-induced NKG2D loss (PMID 23624801); NKTR-255 (polymer-conjugated IL-15 agonist) + CAR-NK in Ewing xenografts (PMIDs 39266215, 42398968). Tier: Preclinical-Cell/Animal, P1.
- **Feasibility:** approved agent for another indication (access to sarcoma use is trial/off-label only) — indicative **F3** for sarcoma. Attrition annotation: R0 for sarcoma (never built). **Directness:** P1, via Ewing.
- **Evidence in CIC-DUX4 specifically:** None direct.

### 4.2 ADCC — GD2 (dinutuximab / dinutuximab beta) — target fusion-agnostic; expression in index tumour unmeasured
- **Mechanism:** anti-GD2 IgG1 engages FcγRIIIa/CD16 on NK (and γδ T) → ADCC, **independent of MHC-I** — the one effector arm that is neither helped nor hurt by class-I state.
- **Ewing data:** surface GD2 in 10/10 EwS lines, 3/3 primary cultures, and uniform in 12 of 14 diagnostic biopsies, *Br J Cancer* 2012, **PMID 22374462** (abstract read). CD16-mediated killing preserved after prolonged sarcoma co-culture (PMID 23624801). ADCC enhanced NK activity against A673 in the 2-patient haplo-HSCT report (PMID 26039213). Vδ2 γδ T-cell ADCC with ch14.18 against GD2+ Ewing lines (**PMID 26942051**). **EZH2 inhibition up-regulated GD2 in Ewing cells** (2019; **PMID 30879952**, title read only — `[VERIFY]` journal, direction and magnitude from the abstract/full text). That is a candidate **MHC-I-independent V3→V4 bridge** (see FH2). Tazemetostat's US withdrawal (2026-03-09) is carried from `immune-watchdog-expansion.md`, **not re-verified tonight**.
- **Trials (registry, accessed 2026-12-27):** **NCT06839703** — international phase 1, **dinutuximab beta + VDC/IE in GD2-positive Ewing sarcoma, RECRUITING** (verified 2026-10); this is the closest clinical-stage ADCC entry for the Ewing family. **NCT06669013** — phase 3 chemo-immunotherapy in patients <18 with bone/soft-tissue sarcoma, status UNKNOWN; intervention content not read. GD2 CAR-T trials (NCT03373097, NCT03635632) are non-NK.
- **GD2 in CIC-DUX4 / fusion-negative round-cell sarcoma:** I found **no** measurement. Do not assume. Tier: **Clinical-Trial** (Ewing, phase 1) / Preclinical-Cell. **F3.** **Directness P1.**

### 4.3 Allogeneic NK and CAR-NK — published constructs and registered trials only
| Construct / trial | Target | What is verified | Tier | Fusion-contingency |
|---|---|---|---|---|
| GD2-CAR-NK (Kailayangiri/Müller et al.) | GD2 | Effective in vitro; failed to clear xenografts; HLA-G up-regulation (**PMID 28197367**) | Preclinical-Animal | Not junction-dependent; needs GD2 in the index tumour (unmeasured) |
| IL1RAP-CAR-imNK (TGFβ1-imprinted) + NKTR-255 + dinutuximab | IL1RAP (+GD2 via ADCC) | Triple combination superior in Ewing xenografts incl. lung metastasis (*JITC* 2026, **PMID 42398968**; abstract) | Preclinical-Animal | Surface antigen; IL1RAP in index tumour unmeasured |
| MCAM-CAR-NK + NKTR-255 + magrolimab | MCAM | Reduced lung metastasis, prolonged survival in xenografts (**PMID 39266215**) | Preclinical-Animal | Same |
| EphA2-CAR mRNA-NK | EphA2 | Anti-sarcoma activity preclinically (**PMID 39763064**; abstract) | Preclinical-Cell/Animal | Same |
| Expanded NK (K562-mbIL-21) | none (natural cytotoxicity) | Reduced lung, not primary, growth (**PMID 28507811**) | Preclinical-Animal | Fusion-agnostic |
| **NCT05634369** — TGFβ-imprinted universal-donor NK + gemcitabine/doxorubicin, **refractory/relapsed paediatric sarcoma**, phase 1/2 | natural cytotoxicity | **RECRUITING** (verified 2026-01) | Clinical-Trial | Fusion-agnostic |
| **NCT07410676** — EBNK-001 allogeneic NK + low-dose IL-15 ± pembrolizumab, advanced solid tumours (sarcoma listed among conditions), phase 1/2 | natural cytotoxicity | **RECRUITING** (verified 2026-02) | Clinical-Trial | Fusion-agnostic |
| NCT02409576 — expanded haploidentical NK for Ewing/rhabdomyosarcoma | natural cytotoxicity | Status **UNKNOWN** (last verified 2019-04) | Clinical-Trial (stale) | Fusion-agnostic |
| NCT02100891 STIR — haplo-HCT + donor NK, solid tumours incl. Ewing | natural cytotoxicity | **TERMINATED**, slow enrolment (15/20) | Clinical-Trial | Fusion-agnostic |
| NCT07211737 — NKG2D.ζ-NK + C7R.GD2.CAR-T, **osteosarcoma/neuroblastoma** | NKG2D / GD2 | RECRUITING (2026-07) | Clinical-Trial | Not Ewing; precedent only |

**No NK/CAR-NK construct against a CIC::DUX4 junction exists** (the junction is intracellular/peptide–MHC-restricted, so it would not be an NK-receptor target in any case). All entries above are **fusion-agnostic with respect to the junction**, but each CAR depends on a *surface antigen whose expression in the index tumour is unmeasured*. Junction-specific cellular products (TCR-T, junction vaccines) remain **fusion-contingent / held** (not covered here). Feasibility: allogeneic NK trials **F3** (recruiting, paediatric or phase 1); CAR-NK for Ewing **F5** (preclinical).

### 4.4 NKG2A/HLA-E — **hold**
No sarcoma agent; HLA-E→NKG2A function against NK in Ewing is untested (§2.4 O4). Anti-NKG2A in other tumours: PMID 42103356 / NCT05162755 (completed) and the monalizumab trials above. **F3–F4, driver-robust, unresolved premise.**

---

## 5. Chemotherapy and NK biology — the post-chemo "window" as a mechanistic claim

**Claim (Mechanistic; forward-lane; not a recommendation).** After lymphodepleting cytotoxic chemotherapy in a disease where bulk is cleared, NK-dependent effector mechanisms may have a **mechanistic timing advantage** over T-cell-dependent ones because innate lymphocytes recover earlier and need no antigen priming, while **T-cell-dependent modalities** are limited by slower, thymic-output-dependent recovery and need class-I-restricted antigen (the very variable in doubt). The general principle that NK cells reconstitute before T cells is established in the haematopoietic-transplant literature, but **I did not retrieve a verified PMID tonight** — tag `[no direct citation verified this session; HSCT principle]`, **`[VERIFY]`**.

**What I did verify on kinetics:** in 79 children treated with chemotherapy ± irradiation without HSCT (*Cancer Rep* 2024, **PMID 38767518**), neutrophils, lymphocytes, IgG, CD19, CD4 and NK counts mostly **normalised 1–4 months** after treatment; **high treatment intensity** (e.g. high-risk ALL, AML, medulloblastoma, mature B-NHL) was associated with prolonged recovery. The abstract does **not** give NK-vs-T-cell relative kinetics and measures **counts, not function** → it neither confirms nor refutes the ordering claim. It is not a sarcoma cohort.

**Counter-argument (stated as strongly as I can):** a heavily pretreated host may recover NK *numbers* but not *function* (reduced NKG2D/DNAM-1, TGF-β-skewed phenotype — cf. PMIDs 18657862, 23624801); prior whole-lung irradiation may deplete tissue-resident lung NK/lymphoid niches; the post-chemo window is also a period of low tumour burden, i.e. low ligand load and few targets. Peripheral-blood NK recovery does not equal NK presence in lung tissue. **Verdict: window claim is plausible, unverified in sarcoma, and not a result.**

**Study design that would test it (population-level; no individual timing).** Prospective, multi-centre longitudinal cohort of patients with chemotherapy-responsive round-cell/Ewing-like sarcomas, stratified by prior thoracic irradiation (yes/no) and treatment intensity. Serial peripheral blood from end of cytotoxic therapy at pre-registered intervals through ≥ 12 months, measuring in parallel: (i) NK function (degranulation/IFN-γ against K562 and an Ewing line, ± anti-GD2, ± IL-15), NK phenotype (NKG2D, DNAM-1, NKp30, NKG2A, KIR, CD16, CD56bright/dim); (ii) T-cell function and naive/memory composition with TREC-based thymic output; (iii) where tissue is obtained, class I, HLA-E, activating ligands, GD2, and CD56/NKp46 infiltration. **Pre-registered prediction:** NK function reaches the healthy-control range at a median interval *shorter* than T-cell functional recovery, and the interval is not prolonged in the irradiated stratum. **Falsifiers:** (a) T-cell function recovers concurrently or earlier; (b) NK function stays below control through the MRD window; (c) the irradiated stratum shows persistent NK deficit. A window claim cannot be tested without a functional (not count) readout.

**What chemotherapy does to NK-relevant tumour targets (not established).** Cho 2010 (PMID 20542985) reports that cytotoxicity was not affected by pretreatment of targets with daunorubicin "or…" — **the abstract is truncated in my read; `[VERIFY]` the rest** before using. Doxorubicin as an ICD inducer (PMID 16365148, via the expansion file) is Preclinical-Animal in other tumours; not shown for this phenotype.

---

## 6. Dietary track — deliberately short

Almost every NK-relevant dietary claim is Dietary-Observational or Preclinical-Cell with concentration mismatch. I carried forward only two *status-gated* items from the v3 file and **excluded the rest**.

| Candidate | Mechanism | Tier | What this session verified | Documented harm / interaction (as literature) |
|---|---|---|---|---|
| Vitamin D3 (status-gated: only where a deficiency is documented) | VDR signalling in NK precursors/effectors (class-level; no new PMID this session) | Mechanistic + Dietary-Observational | VITAL (general population, not selected for deficiency): no cancer-incidence benefit, *NEJM* 2019, **PMID 30415629** (record retrieved; abstract not re-read for numbers). No sarcoma/NK data. | Hypercalcaemia with sustained high intake — a documented harm class relevant to nephrotoxic regimens; `[VERIFY]` against label/NIH-ODS; whether any of this applies to any person goes to their oncologist and pharmacist |
| Zinc (status-gated) | Cofactor for lymphocyte development; deficiency ↔ reduced NK activity (class-level) | Mechanistic | Nothing new retrieved | Excess zinc displaces copper → secondary copper deficiency (general nutrition pharmacology, **`[VERIFY]`**, not re-sourced) |

**Excluded (not padded):** beta-glucan/mushroom extracts, curcumin, EGCG, omega-3-for-NK, ashwagandha, probiotics — either only Preclinical-Cell at unachievable concentrations, or belong to another specialist (omega-3, microbiome → `microbiome-immune.md`). No candidate is recommended. The `sarcoma-chemo-interactions` scaffold was **not re-run with live sources tonight**; the v3 file's class-level screen is not re-asserted and I rely on none of it. I do not assess any individual's intake, labs or regimen (`SCOPE.md`).

**Inflammation-state lens.** None of the above lowers "inflammation" as a goal. A TGF-β/IL-6-rich state (O1) is tumour-promoting *and* NK-suppressive; an IFN-rich, class-I-high state is anti-tumour *for T cells* but pushes Ewing cells over the NK threshold. Lowering inflammation ≠ improving anti-tumour immunity: the NK route wants IFN-low-class-I and TGF-β-low simultaneously, which are different axes.

---

## 7. Ranked entries

| Rank | Entry | Tier | Directness / transfer | Fusion tag | Track | Feasibility (indicative) |
|---|---|---|---|---|---|---|
| 1 | **E1. NK activation via activating-ligand (NKG2D/DNAM-1) engagement of class-I-permissive tumour; route independent of the V3 priming bridge** | Mechanistic (Preclinical-Cell premises) | P1 (Ewing lines); index premise unmeasured | **Fusion-agnostic** (D4-weighted by evidence; D1 via mouse p300/CBP-MHCI) | Mechanistic frame / experimental | n/a |
| 2 | **E2. IL-15-axis support of NK (N-803 and class)** | Established (bladder only) / Preclinical-Cell for Ewing NK | P1 | **Fusion-agnostic** | Clinical/Experimental | F3 for sarcoma |
| 3 | **E3. GD2 ADCC with NK (dinutuximab / dinutuximab beta)** — MHC-I-independent effector arm | Clinical-Trial (Ewing phase 1, NCT06839703) / Preclinical-Cell | P1; GD2 in index tumour unmeasured | **Fusion-agnostic target; applicability gated on GD2 expression** | Clinical/Experimental | F3 |
| 4 | **E4. Allogeneic NK / TGFβ-imprinted NK ± CAR (GD2/IL1RAP/MCAM/EphA2)** | Clinical-Trial (NCT05634369, NCT07410676) / Preclinical-Animal (CAR-NK) | P1–P2 | **Fusion-agnostic (CAR targets are surface antigens, not junction)** | Clinical/Experimental | F3 (allo-NK) / F5 (CAR-NK) |
| 5 | **E5. Post-chemo NK-window mechanistic claim** | Mechanistic / Theoretical | P2–P3 transfer from HSCT | **Fusion-agnostic** | Forward lane | n/a |
| Hold | **E6. NKG2A/HLA-E blockade** | Clinical-Trial (other tumours) | P4 | Fusion-agnostic, premise unresolved | Clinical | F3–F4 |
| Hold | Dietary vitamin D3 / zinc (status-gated only) | Mechanistic / Dietary-Observational | P4 | Fusion-agnostic | Dietary | n/a |
| Not covered | NK/CAR-NK vs a CIC::DUX4 junction | none exists | — | **Fusion-contingent / held** | — | — |

---

## 8. Forward Hypotheses

**[Forward Hypothesis 1] A class-I headroom (threshold) map determines whether V3 priming and the NK route can coexist — and the D1 and D4 branches make opposite predictions.**
*Hypothesis:* In Ewing and CIC::DUX4 cells, NK susceptibility is a threshold function of class-I surface density (PMID 21191066). V3 agents that raise class I (p300/CBP inhibitors, EZH2i, HDACi) cross the threshold at some dose; the crossing point is lower in 3-D than 2-D. For **CIC::DUX4 lines (D1-relevant)**, p300/CBP inhibition is predicted to restore class I (PMID 41299516) and therefore to cross the threshold at a dose that also arrests proliferation; for **Ewing lines (D4-relevant)**, IFN-pathway restoration is the route. *Mechanistic basis:* §2.2. *Test:* matched Ewing and CIC::DUX4 lines in 2-D and spheroid format; dose-response of each priming agent; paired flow for HLA-A/B/C and HLA-E, NK killing ± anti-GD2 ± IL-15; fit the threshold. *Falsifier:* NK lysis is unchanged across the full range of class-I induction achieved by priming (no threshold in these lines), or priming never reaches the threshold at tolerable exposure. *Why untested:* the threshold paper used Ewing lines only; no CIC::DUX4 NK assay is published that I found (PubMed only; other sources not searched). **Driver-contingent in prediction; fusion-agnostic in design.**

**[Forward Hypothesis 2] An MHC-I-independent priming arm: raise GD2 (a surface antigen) instead of class I, and let NK ADCC do the work.**
*Hypothesis:* EZH2 inhibition up-regulates GD2 in Ewing cells (PMID 30879952, abstract not read) — so the V3 agent most associated with the class-I bridge may deliver the effector-visible antigen even if class I stays low. NK ADCC (CD16) is spared by contact-induced activating-receptor loss (PMID 23624801), and is independent of the class-I threshold. *Test:* EZH2i-treated Ewing and CIC::DUX4 lines → GD2 flow + class I flow + NK ADCC with dinutuximab; in-vivo lung-metastasis model per PMID 28507811. *Falsifier:* EZH2i-induced GD2 rise is absent in CIC::DUX4 lines, or ADCC gain is wiped out by EZH2i-induced HLA-E/NKG2A. *Why untested:* the paediatric-sarcoma NK literature has not paired a V3 epigenetic agent with ADCC in a fusion-negative/CIC context. *Access caveat:* tazemetostat's withdrawal (2026-03-09) carried forward `[VERIFY]`; valemetostat access unverified. **Fusion-agnostic design; GD2 in fusion-negative tumours is unmeasured.**

**[Forward Hypothesis 3] The post-chemo window is closed by function, not number** — see §5 for the full design and falsifiers. *Hypothesis:* in this disease class, peripheral NK numbers recover within months but TGF-β-skewed, NKG2D/DNAM-1-low NK persist after intensive therapy and lung irradiation, so IL-15 pre-activation is what converts a recovered *count* into a recovered *function*. *Falsifier:* NK function is normal at recovery without cytokine, or IL-15 pre-activation does not raise function above matched controls.

---

## 9. Atypical-case note (fusion-unconfirmed)
Everything in §§2–5 is **fusion-agnostic with respect to the junction** and therefore applies to the ~5% fusion-unconfirmed phenotype. What differs is *which evidence transfers*: the NK/ligand/GD2/IL-15 data are **Ewing-family (P1)** and weigh with the D4 branch (0.306) and, by phenotype, with D1; the CIC::DUX4 MHC-I data (PMID 41299516) weigh with D1+D2 (~0.42). Neither is "in this tumour" (no P0). The only fusion-contingent items touching this lane are junction-specific cellular products — held, not developed here.

---

## 10. What I could not establish

**Red-team pass (one).**
1. **Load-bearing assumption:** that NK cells are present, functional, and non-TGF-β-suppressed in the index tumour (K1 unresolved; no measurement exists). If wrong, E1 and E4 have no purchase; E3 (ADCC) is also NK-dependent.
2. **Disconfirmation searched:** I searched Ewing NK-failure literature (PMIDs 28197367, 23624801, 40627445, 21191066) as hard as the supportive literature; the strongest is O1 (co-localised TGF-β / low class I).
3. **Alternative outside this lane:** γδ T cells (Vδ2) also mediate MHC-independent, CD16-ADCC and NKG2D killing in Ewing (PMID 26942051) — a possible effector axis not owned by a specialist; flag for the lead. Also myeloid (macrophage/CD47) phagocytosis (PMID 39266215) — a non-NK, MHC-independent arm.
4. **Flip test:** if the index tumour is class-I-*high* (e.g. D1 branch after IFN exposure), the NK route is shut by the threshold and the T-cell arm is back in play — the conclusion does not survive; tagged **assumption-contingent**.
5. **Steer audit:** the brief asked me to carry the missing-self lever as the strongest in V4 and to make it "stronger as priming weakens". I *tested* it and corrected it (§2.3): the dependency-structure claim survives; "lower class I → more NK killing" does not. A steer reframes the search; it supplies no tier.

**Gaps (specific):**
- Class-I state, NK presence, GD2, ligand set and HLA-E of the **index phenotype**: none measured; no fusion-negative round-cell data found on any of them (PubMed only; ClinicalTrials.gov and openFDA also queried; **other literature sources, preprint servers and conference abstracts not searched**).
- Per-ligand (MICA/MICB/ULBP/PVR/Nectin-2/B7-H6) Ewing expression: only generic NKG2D/DNAM-1 ligand statement available from abstract; B7-H6 not found.
- NKG2A/HLA-E effect on **NK** in Ewing: untested in the paper I found (it tested CAR-T).
- NK function after **whole-lung irradiation** in sarcoma: no relevant hit; not established either way.
- NK-before-T reconstitution ordering: HSCT principle not PMID-verified tonight; the one verified non-HSCT paediatric cohort (PMID 38767518) did not report ordering and measured counts only.
- EMA status of nogapendekin alfa: **not verified** (fetch refused). Content of the 2026-10-14 FDA supplement: **not read.**
- Monalizumab phase-3 outcomes: **not verified; not asserted.**
- Abstract-only sources (all PMIDs here except registry entries) → every mechanism claim drawn from them is `[VERIFY]` against full text before entering a protocol version. PMID 30879952 and 39266215's NK-infiltration statement were not read beyond title/background.
- mRNA-vaccine team not dispatched → vaccine-induced NK/innate activation: **UNEXAMINED**.
- ADR-0029: no pooled-cohort DepMap expression number is quoted here; any future ligand/class-I expression claim must give the 24 Ewing lines and the 3 CIC-DUX4 lines separately, with the three CIC-DUX4 values listed.

**Candidate lead-register rows (NOT written to `leads-register.md`; for the lead):**
- **L-V4-NK1 (candidate):** "NK-activating ligand (MICA/MICB/ULBP1–6/PVR/NECTIN2/NCR3LG1) and class-I (HLA-A/B/C, B2M)/HLA-E expression: Ewing (24) vs CIC-DUX4 (3), reported separately." *Pre-registered kill criterion:* if all three CIC-DUX4 lines sit below the Ewing median on the activating-ligand set while they do not on housekeeping controls (the ADR-0029 pattern), the NK-susceptibility claim is an **Ewing/P1** claim only. Declare estimator (median vs mean), pseudocount and detection floor before running (ADR-0030). Not run tonight.
- **L-V4-NK2 (candidate, literature-derived):** "NK susceptibility of Ewing lines is threshold-gated by class I; class-I-lowering does not raise lysis" (PMIDs 21191066, 18657862). Independence: literature only — data/method independent of in-silico nights, direction-independent of the V3 bridge. Carry as `PRELIMINARY`.

**For the lead — a SCOPE flag on the prior file.** `v3/nk-cell-activation.md` contains statements that `SCOPE.md` §Out-of-scope forbids: references to the "patient's self-administered regimen", "this patient's imminent high-dose ifosfamide", and "not deferring vitamin D3/zinc deficiency-correction" for "this patient". I did not carry any of that forward. That file is an Era-A/early-Era-B record and is preserved, but it should not be quoted into a v6 summary.

*Grounding: `v4-nk` team run, see `nk-cell-activation.grounding.tsv` (42 rows, exit 0). NER confirms entity recognition only — not fact-checking, tiering or status; unrecognised terms are listed in the TSV by omission. Research simulation, hypothesis generation only — not medical advice, not a testing or treatment recommendation.*
