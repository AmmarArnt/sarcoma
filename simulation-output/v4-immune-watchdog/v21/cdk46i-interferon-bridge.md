# V4 · Checkpoint / T-cell specialist — Night 21 (2026-12-31): the CDK4/6-inhibitor → interferon → antigen-presentation bridge

**Summary:** Does a CDK4/6 inhibitor (abemaciclib in particular) induce a type-I/type-III interferon programme and raise antigen presentation (MHC-I, TAP, immunoproteasome); is any of it shown in Ewing, CIC-rearranged or any round-cell sarcoma model; does the published mechanism run through STAT1 (the wire PMID 37092726 says the CIC-DUX4 CTD blocks); is PD-L1 co-induced; and what does each lead do to the chemo-responsive phenotype. **Excludes:** CDK4/6i as a cytostatic or as monotherapy; any dosing, scheduling or sequencing instruction for anyone; any assessment of a person's regimen (`SCOPE.md`). Research and hypothesis generation only — **not medical advice**, and nothing here is specific to any person.

**Confidence (whole file): MEDIUM on the literature map, LOW on transfer to this tumour.** Every immune readout in a round-cell model rests on **one paper from one laboratory (PMID 30131386)** in **immunodeficient/in-vitro systems**, and the central collision (§4) is a **prediction that nobody has tested**. Most primary papers were read as **abstracts** only; the four read at full-text level are named in §10. Anything resting on an abstract alone stays `[VERIFY]` at full-text level.

**Case frame (Era B, `CASE-BASELINE.md`):** driver unresolved; **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306**, overlapping 90% CIs. **No P0 anchor.** D1 is not reported as leading; "not CIC-DUX4" (~26% still holds) is not claimed. Access date for every live check below: **2026-12-31**.

---

## 0. Headline answers (one paragraph each)

1. **Non-sarcoma canon — yes, with a specific mechanism.** In breast carcinoma (mouse models + human breast lines + serial human biopsies) CDK4/6 inhibition lowers E2F-driven **DNMT1** in an **RB-dependent** way, de-methylates and de-represses **endogenous retroviral elements**, raises dsRNA and its sensors (RIG-I/MDA5/LGP2), induces **type III interferon (IL-28/29)**, and raises **antigen-processing/presentation genes, surface MHC-I/β2M, MHC-I-restricted peptide presentation, and CD8 T-cell function** (PMID **28813415**). Sub-readouts differ in strength (transcript > surface protein > function); see §1.
2. **Round-cell evidence — one paper, and it is Ewing (P1).** PMID **30131386** (abemaciclib, RB-proficient Ewing lines, *in vitro* + xenografts): **DNMT1↓, a STAT1/IRF1/CXCL10/IDO1/HLA-B transcript programme, pSTAT1-Y701, IRF9 and MHC-I protein ↑**. It reports **no T-cell function, no PD-L1, no TAP/immunoproteasome, and no ERV result in the text I read**, and it claims the response is **ligand-independent** on the strength of a non-detect ELISA. **Nothing exists** in the searches I ran for **CIC-rearranged** sarcoma (ADR-0026 form in §3). One **soft-tissue-sarcoma** paper (PMID **42284392**, *Sci Adv* 2026; UPS/fibrosarcoma/liposarcoma — not round-cell, P2) shows abemaciclib → dsRNA/IFN-I/RIG-I/MDA5/IFN-β and immunoproteasome (PSMB8/9) engagement.
3. **STAT1 verdict: NOT ESTABLISHED as a necessity; STAT1-PATHWAY-ENGAGED in every model that measured it; JAK-dependent in the one model that tested JAK.** The *production* step is multi-route (RB–E2F–DNMT1–ERV–dsRNA; cGAS–STING; TBK1), several of which do not need STAT1. The *output* step (ISG / MHC-I machinery) is run through STAT1/IRF9/IRF1 in the models measured. **No STAT1-, IRF1- or IRF9-loss experiment with a CDK4/6i exists in anything I read** (§4).
4. **Abemaciclib ≠ palbociclib/ribociclib on polypharmacology, but NOT shown to differ on the interferon/MHC-I axis.** Documented extra activity: CDK2/cyclin A/E, CDK1/cyclin B, CDK9, GSK3α/β, CAMKIIγ/δ; a DYRK/HIPK-class contribution to its RB-independent killing is inferred, not shown directly (§5). On MHC-I, palbociclib/ribociclib also raised it in ≥3 non-sarcoma systems — a **class effect with unquantified magnitude differences**.
5. **PD-L1: conflicted outside sarcoma, UNEXAMINED in round-cell.** PD-L1 *protein* rises on CDK4/6 inhibition via SPOP stabilisation (PMID 29160310, STAT1-independent route), rises in resistant/senescent states in MPNST and colorectal models, but was **not** reported with the interferon programme in Goel or (in the text) Dowless (§6).
6. **Phenotype lens:** the concurrent-with-cytotoxic arm of this lead is a **HAZARD (BLUNT-direction)** in RB-proficient cycling cells; the sequential-after arm is **UNEXAMINED** for alkylators in any round-cell model; the interferon output itself is **UNEXAMINED** against chemo response (§7).

---

## 1. Canonical non-sarcoma evidence (verified live against NCBI, abstracts read; full-text level only where marked)

| PMID | Paper | Tumour / system | Agent · concentration | Readout level | What it actually shows | Tier · Directness · Confidence |
|---|---|---|---|---|---|---|
| **28813415** | Goel et al., *Nature* 2017 (**full text read**: PMC accepted manuscript main text + Methods; **Extended Data figures not read**) | Mouse breast carcinoma (MMTV-rtTA/tetO-HER2, MMTV-PyMT) + other solid-tumour lines; human breast lines MDA-MB-453, MCF7, MDA-MB-361; PDX 14-07; serial human trial biopsies (abstract) | Abemaciclib (also palbociclib "similar results" per text). In-vitro concentrations differ by experiment; the JAK-dependency experiment used **500 nM abemaciclib ± 500 nM ruxolitinib for 7 days**; per-readout concentrations not extracted → `[VERIFY]` | **Transcript** (antigen-processing/presentation GSEA; H2d1, H2k1, B2m, Erap1, Tap1, Tap2, Tapbp; STAT1/STAT2/IRF2/IRF9/NLRC5; IFNL; ERV3-1) · **Surface protein** (β2M, MHC-I — text states, Extended Data 2c not seen) · **Function** (OVA/SIINFEKL on MHC-I; OT-I proliferation, IFN-γ, TNF, partly MHC-I-blockable; an anti-CD8 depletion experiment was run in vivo — result sentence not extracted; Treg proliferation suppressed) | **Type III IFN** (gene + protein; neutralising antibody reverses pSTAT1/STAT1 rise); IFN-α/β/γ **not** detected by ELISA; **RB-dependent** (shRNA-RB1 abolishes DNMT1 fall and the IFNL2/STAT1/HLA-B rise); **JAK-dependent** (ruxolitinib); COBRA shows ERV3-1 5′-LTR de-methylation, ERV and dsRNA ↑; RIG-I/LGP2/MDA5 ↑; additive with anti-PD-L1 in vivo | `Preclinical-Animal` + `Preclinical-Cell` · **P3** (named mechanism, solid tumour) · effect real in these models **0.85**; transfers to this tumour **0.25** |
| 29101163 | Deng et al., *Cancer Discov* 2018 (abstract) | Mouse syngeneic models; ex vivo tumour spheroids | CDK4/6i, short-term | Function (T-cell activation, tumour infiltration) | **T-cell-intrinsic** NFAT de-repression; tumour-cell interferon not the mechanism claimed | `Preclinical-Animal` · P3 · 0.75 · *a different lever from the tumour-cell IFN axis* |
| 29539425 | Schaer et al., *Cell Rep* 2018 (abstract) | Murine syngeneic models; MCF-7 | Abemaciclib | Transcript (antigen-presentation genes in MCF-7); signature in tumours | T-cell-inflamed signature, enhanced antigen presentation, complete regression with anti-PD-L1 | `Preclinical-Animal` · P3 · 0.75 |
| 29160310 | Zhang et al., *Nature* 2018 (abstract) | Mouse tumour models; human prostate specimens (SPOP-mutant) | CDK4/6i in vivo | **Protein** (PD-L1 abundance) | CDK4/6i **raises PD-L1 protein** via loss of cyclin D–CDK4 → SPOP phosphorylation → cullin3-SPOP degradation of PD-L1; combination with anti-PD-1 improves survival in mice | `Preclinical-Animal` · P3 · 0.75 · **PD-L1 route not through STAT1** |
| 32488085 / 34104540 | Immunopeptidomics (abstracts) | Melanoma lines (32488085); breast lines (34104540) | CDK4/6i; 34104540 "nontoxic levels", abemaciclib + palbociclib | Peptide-level (HLA ligands) | HLA up-regulation + hundreds of induced HLA ligands enriched for G1/S proteins; **drug-specific** ligand sets scored lower for T-cell recognition than shared ones | `Preclinical-Cell` · P3 · 0.65 |
| 35562811 | Gammaherpesvirus lines (abstract) | KSHV/EBV-positive PEL, Burkitt, HUVEC | **abemaciclib, palbociclib and ribociclib** | mRNA + **surface MHC-I**; T-cell activation bioassay (abemaciclib) | All three raised MHC-I; ERV3-1 and IFN-γ-induced genes co-rose | `Preclinical-Cell` · P4 (virus-driven, IFN already on) · 0.55 |
| 37854019 | Senescence comparison (abstract) | Breast lines | CDK4/6i vs DNA-damaging agents | Protein (MHC-I, B2M, CXCL9/10/11; CD274) | CDK4/6i-senescent cells kept MHC-I/B2M/chemokines **without NF-κB/p53 activation**; **CD274 and SASP pro-tumour ligands rose mainly with DNA-damaging agents, not CDK4/6i** | `Preclinical-Cell` · P3 · 0.60 · *counter-evidence on PD-L1* |
| 37833461 / 38861362 | cGAS–STING arm (abstracts) | Mouse tumours (37833461, **genetic** Cdk4/6 deficiency); prostate lines (38861362, drug) | CDK4/6i or Cdk4/6 loss | Pathway (STING, TBK1 phospho-sites) | CDK4/6 loss → DNA damage → cGAS-STING → IFN-I (STING knockout reverses); CDK4/6 phosphorylates TBK1 S527 (**RB1-independent** arm) | `Preclinical-Cell`/`-Animal` · P3 · 0.55 |

**Honest reading of "canonical":** the Goel result is *one* well-controlled breast-carcinoma mechanism (RB→DNMT1→ERV→dsRNA→IFN-λ→JAK→ISG), reinforced by several independent partial replications of the **output** (MHC-I/HLA up) but **fewer independent replications of the ERV/IFN-λ *input*** (ERV-linked interferon signatures were reported in other settings: 39148328 palbociclib + trametinib in sarcoma models; 35562811 ERV3-1 in gammaherpesvirus lines; 40413207 palbociclib + reovirus — all abstract-level; the **type III IFN arm specifically** has no independent replication in what I read). Where I extracted in-vitro concentrations (Goel 500 nM; Dowless 500 nM–1 µM; Sci Adv 125–500 nM) they are sub-micromolar to ~1 µM; I did **not** independently verify in-vivo tumour exposure, so concentration-achievability is `[VERIFY]`.

---

## 2. Evidence in Ewing / round-cell / sarcoma models — what is there, rung by rung

| PMID | Model (rung) | Agent · concentration · duration | Readout level | Finding | Tier · confidence |
|---|---|---|---|---|---|
| **30131386** (Dowless 2018, *Clin Cancer Res*; **full text read**, Supplementary Figures **not** seen) | **Ewing, P1**: RB+ lines (A673, RD-ES, TC71 and others named in Methods; SK-N-MC RB1-mutant = resistant control); CDX/PDX in **immunodeficient** mice | **Abemaciclib 500 nM continuous up to 16 days** (Fig 4), **1 µM** for IFN ELISA; cell-line EC50s mostly <1 µM; performed in the drug sponsor's laboratory (Eli Lilly named in Methods) | **Transcript** (qPCR: STAT1, IRF1, CXCL10, IDO1, HLA-B; RNA-seq heatmap groups "interferon-stimulated genes" and "HLA genes" — figure not seen) · **Protein** (immunoblot: pSTAT1-Y701, IRF9, MHC-I, DNMT1; immunofluorescence "% MHC-1 positive" in A673; **not flow-cytometric surface staining as described**) · **Secreted** (CXCL10/IP-10, MCP-1, IL-8; IFN ELISA) · **No function readout** | DNMT1 protein and mRNA ↓ (24 h–16 d, RB+ lines only); global methylation ↓ **without** change at CDK6, LINE-1, RASSF1 promoters; **MHC-I persisted for ~4 days after washout**; IFN-α/β/γ/λ **largely undetected** (IFN-β/λ detected in RD-ES only) → authors infer a **ligand-independent** response and state that exogenous IFN raised MHC-I only at ELISA-detectable concentrations; they hold that trace undetected IFN is "unlikely". **An `ERVH48-1` assay is listed in Methods; no ERV result is stated in Results/Discussion text I read.** | `Preclinical-Cell` (immune readouts) · **P1** · 0.65 in these lines; transfer to this tumour **0.30**, **branch-dependent** (see §4) |
| 36892582 (abstract) | Ewing lines + transiently humanised xenografts, **P1** | Oncolytic adenovirus XVir-N-31 **+** CDK4/6i (which inhibitor/concentration not in abstract) | HLA-I (transcript/protein not specified in abstract), IP-10, DC maturation, T-cell infiltration | **Combination** induced HLA-I and IP-10; **cannot be attributed to the CDK4/6i alone from the abstract** | `Preclinical-Animal` · P1 · 0.40 for CDK4/6i-specific attribution |
| **42284392** (*Sci Adv* 2026; **partial full text read** — Results, Methods and legends via targeted extraction, not every paragraph) | **Soft-tissue sarcoma, P2** — mouse *Ccne1-overexpressing/Trp53-null* UPS model; human fibrosarcoma, liposarcoma, uterine sarcoma lines (fig. S1, not seen) | Abemaciclib **125–500 nM, 96 h** in vitro; oral dosing in vivo | dsRNA (J2 staining), ISG/IFN-I transcripts, RIG-I/MDA5 protein, **IFN-β secretion**; PSMB8/PSMB9 + pSTAT1 (after Lpar4 silencing); CD3/CD4/CD8/NK/myeloid infiltration | Abemaciclib → viral-mimicry IFN-I in sarcoma cells; Ifnar1-deficient hosts grew larger tumours; **LPAR4 is a brake** on the response. **MHC-I surface and PD-L1 not reported in the text read.** Type III IFN not the reported arm (IFN-I) | `Preclinical-Animal` · **P2** · 0.65 |
| 39148328 (abstract) | RAS-mutant soft-tissue-sarcoma models, P2 | **Palbociclib + trametinib** | Pathway/transcript | IFN pathway ↑ with retroviral-element upregulation; **TBK1 inhibitor blocked it** (arrest and IFN response "separable") | `Preclinical-Cell`/`-Animal` · P2 · 0.60 |
| 41325133 / 42082272 / 37695642 (abstracts) | **Dedifferentiated liposarcoma patients, P2** | Palbociclib + retifanlimab (two phase-2 papers); abemaciclib monotherapy phase 2 | Human tissue scRNA-seq, IHC/blood flow | 41325133: tumour T/B-cell proportions ↑, senescence score ↑, **a resistant cluster with cycling genes ↑ and HLA class I ↓**; study halted at 12 patients for a **42% immune-related toxicity rate**; 42082272: ORR 20%/n=30, grade ≥3 TRAE 61%; 37695642: abemaciclib-induced senescence tracked with leukocyte infiltration **and** with later resistance | `Clinical-Trial` · P2 · 0.70 for what was observed; **no interferon/MHC-I surface readout reported in the abstracts** |
| 37410426 (abstract) | MPNST, P2 | CDK4/6 + MEK inhibition | Tissue (plasma cells, CD8, tumour-cell PD-L1) | Responsive tumours: plasma cells + cytotoxic T; **resistant tumours: increased tumour-cell PD-L1** and suppressive myeloid | `Preclinical-Animal` · P2 · 0.60 |

**Round-cell clinical context (not immune data, recorded because it bears on the lens):** palbociclib + ganitumab, relapsed Ewing, n=10, **0 objective responses** (PMID 37306107, abstract). **CAMPFIRE `NCT05440786`** (abemaciclib + irinotecan/temozolomide vs irinotecan/temozolomide, relapsed Ewing; **ClinicalTrials.gov API v2, accessed 2026-12-31: ACTIVE_NOT_RECRUITING, last update 2026-10-20, results first posted 2026-03-12, enrolment 46 actual**; BIRC-assessed median PFS **2.79 mo (1.74–13.32) vs 2.89 mo (1.25–5.13)**). **No immune endpoint** was read from either. Other registry hits (2026-12-31): `NCT04238819` abemaciclib + chemotherapy in children (COMPLETED), `NCT02644460` abemaciclib phase 1 (COMPLETED), `NCT06113809` palbociclib + pembrolizumab in sarcoma (**RECRUITING**, phase 1; **registry status only — I did not read eligibility**). FDA/EMA approval status of abemaciclib was **not load-bearing and not re-verified beyond confirming a current label exists on DailyMed (published 2026-10-01); breast-cancer indication text not read → `[VERIFY]`; EMA not checked.**

---

## 3. ADR-0026-form negative-result register (searches run 2026-12-31, PubMed via `scripts/pubmed_fetch.py`)

"Not found in query X" — **never** "no such evidence exists". PubMed only; bioRxiv/medRxiv, GEO, conference abstracts, and full-text-only mentions were **not searched**.

| ID | Query (abbreviated) | Result |
|---|---|---|
| e1 | (CIC-DUX4 OR CIC::DUX4 OR CIC-rearranged OR CIC-NUTM1) AND (CDK4/6 OR palbociclib OR abemaciclib OR ribociclib) | 3 hits; **none tests a CDK4/6 inhibitor's immune effect in CIC-rearranged sarcoma** (42972022 tests **CDK2 + CDK9** inhibition in CIC::DUX4/CIC::NUTM1 lines; 28404587 is the CIC-DUX4 mouse model; 41065077 is off-topic) |
| e2 | (CIC-DUX4 OR CIC::DUX4 OR CIC-rearranged) AND (interferon OR MHC class I OR antigen presentation OR HLA OR STAT1) | 4 hits; relevant: **37092726** (STAT1), **41299516** (MHC-I/P300–CBP); **no CDK4/6i** |
| e3 | CIC-DUX4 AND (PD-L1 OR checkpoint OR immunotherapy OR T cell) | 3 hits; relevant: **40128305** (case report, ICB responder, negligible baseline PD-L1/PD-1 by IHC) |
| e4 | (undifferentiated round cell sarcoma OR BCOR-CCNB3 OR BCOR-rearranged OR EWSR1-non-ETS) AND (CDK4/6 OR palbociclib OR abemaciclib) | 2 hits: **32923894** (case report titled "Sustained Complete Response to Palbociclib" in BCOR-CCNB3 sarcoma — **PubMed returned no abstract; I read the title only**) and 32156473 (BCOR uterine sarcoma, CDK4 amplification); **no immune readout** |
| e5 | Ewing sarcoma AND CDK4/6 AND (interferon OR MHC OR HLA OR antigen presentation OR immun*) | 6 hits; immune-relevant: 30131386, 36892582, 38318175 (TCR-T + virus, not CDK4/6i); rest are growth/combination papers |
| e6 | Ewing sarcoma AND CDK4/6 AND (cyclophosphamide OR ifosfamide OR etoposide OR vincristine OR doxorubicin) | 4 hits; only **30131386** tests a CDK4/6i with a VDC/IE-class drug (doxorubicin, cyclophosphamide) |
| s2 | SLFN11 AND (CDK4/6 OR palbociclib OR abemaciclib OR ribociclib) | **0 hits** |
| b4 | (CDK4/6 OR palbociclib OR abemaciclib) AND (STAT1 OR IRF1 OR JAK-STAT) AND (MHC OR HLA OR antigen presentation) | **0 hits** — i.e. **not found in this query** a paper joining the three concepts in title/abstract; PubMed indexing of full-text experiments is incomplete, so this does **not** show STAT1-loss work is absent |
| (also) q1/q2/c1–c3 | broad CDK4/6i × interferon/MHC/PD-L1/ERV/sarcoma sweeps | Source of 30131386, 42284392, 39148328, 41325133, 37410426, 41887392 |

**Not searched:** DepMap/GEO CDK4/6i perturbation data in Ewing or CIC lines (no sim run — constraint); Europe PMC full-text-only mentions; ClinicalTrials.gov outcome-measure text for immune endpoints in CAMPFIRE or `NCT06113809`.

---

## 4. The collision, tested rather than restated: the lever and the block on the same wire

**What PMID 37092726 actually says (verified live; abstract read, then Results text read for the CIC-DUX4 section — the full PDF was *not* read end-to-end, ~99k characters extracted and searched):**
- The DUX4 C-terminal domain, via conserved (L)LxxL(L) motifs, **binds STAT1 (pY701 enhances the interaction)**, lowers STAT1 occupancy and **Pol-II recruitment** at ISG promoters, and **broadly suppresses IFNγ-induced ISGs**.
- **For CIC-DUX4 specifically, the evidence is one human sarcoma line, Kitra-SRS** (siRNA knockdown of the fusion raises IFNγ induction of ISGs; PLA consistent with STAT1/pSTAT1–CIC-DUX4 interaction) **plus ectopic doxycycline-inducible CIC-DUX4 in MB135 myoblasts** (suppresses IFIH1, CXCL9, CD74 but **not ISG20**). **The only ligand tested in the sarcoma-specific section is IFNγ.**
- In myoblasts with ectopic DUX4, suppression of **IFNβ-, poly(I:C)/MDA5-, RIG-I-, and cGAMP-driven** ISG induction was **partial and gene-subset-specific** (e.g. CXCL9 induced by IFNβ/poly(I:C)/RIG-I ligand was **not** suppressed). The authors' discussion calls the IFNβ/cGAS/MDA5/RIG-I inhibition "partial".
- PMID 41299516 (mouse CIC::DUX4 model, abstract read live) reports a **second, apparently separate** repression of MHC-I: **CIC::DUX4/P300/CBP-mediated**, reversible by CIC::DUX4 loss or P300/CBP inhibition. Whether this overlaps the STAT1 mechanism is **not established**.

**Where the published CDK4/6i mechanism sits relative to STAT1 — the verdict is NOT ESTABLISHED as to necessity:**

| Step | Is STAT1 required? | Evidence |
|---|---|---|
| RB hypophosphorylation → E2F↓ → DNMT1↓ | No | RB-dependent (PMID 28813415, shRNA-RB1); in Ewing the DNMT1 fall is reported in RB+ lines, with the RB1-mutant SK-N-MC line serving as the arrest-resistant control (30131386) |
| ERV de-repression → dsRNA → MDA5/RIG-I → **IRF3**/TBK1 → IFN-β/λ **production** | **No** (IRF3, not STAT1, drives IFN gene transcription) — *inferred from canonical pathway biology, not tested here* `[no direct citation; mechanism inferred from the RB→DNMT1→ERV→dsRNA chain in 28813415 and the TBK1-inhibitor block in 39148328]` | 39148328 (TBK1 inhibitor blocks); 38861362 (CDK4/6→TBK1 S527, RB1-independent) |
| IFN-λ/β/ligand → receptor → **JAK → pSTAT1(/STAT2/IRF9)** → ISG and MHC-I machinery transcription | **Pathway-yes** | **JAK dependence** shown by ruxolitinib; **type-III-IFN neutralisation** reverses pSTAT1/STAT1 rise (28813415); pSTAT1-Y701, IRF9, STAT1/IRF1 transcripts rise in Ewing (30131386); pSTAT1 and PSMB8/9 in sarcoma (42284392). **STAT1 itself was a readout, not perturbed, in everything I read.** |
| "Ligand-independent" response in Ewing | **Unknown** | 30131386 invokes it from non-detect ELISA; JAK dependence **not tested in Ewing**; Goel's breast data argue the opposite (JAK-dependent, IFN-λ-dependent) |
| MHC-I protein rise | **Not shown to need STAT1** (no STAT1/IRF1/NLRC5 loss with a CDK4/6i found) | b4 query: 0 hits |

**Collision statement.**
- *If* the CDK4/6i effect on class I/ISGs is executed through pY701-STAT1 at ISG promoters — the only mechanism for which there is any evidence — then **on a tumour whose driver carries the DUX4 CTD** the lever's *output* step meets the block's *action site* (STAT1/Pol-II at the same promoters). **Prediction (Mechanistic, confidence 0.45): attenuated, not abolished, and ISG-subset-dependent**, because (a) the ligand would be IFN-λ/β acting through STAT1–STAT2–IRF9 rather than the IFNγ-driven STAT1 homodimer for which the block is best characterised, and (b) block strength against non-IFNγ routes was partial in the myoblast model.
- The lever's *production* arm (IFN-λ/β from dsRNA sensing) is **not predicted to be blocked** by STAT1 antagonism. This yields an **IFN-ligand-rich / ISG-output-poor** state on D1 that has **never been observed or excluded**.
- **Applicability by driver hypothesis:** the DUX4-CTD mechanism bears on **D1 (≈0.311)** only. D2 partners (NUTM1/FOXO4/LEUTX/NUTM2A) are not DUX4 and so would not carry the DUX4 CTD (inferred from fusion structure; not tested) — whether they antagonise STAT1 by another route is `NOT ESTABLISHED`. **D4/D5 (≈0.46 combined): no DUX4 block**; there the Ewing evidence (30131386) is the nearest anchor (P1) and the lever–block collision does not arise. **So the collision is a D1-branch-contingent risk, not a case-wide verdict.**
- **A second, STAT1-independent route** to MHC-I on D1 (P300/CBP inhibition, PMID 41299516) is documented in the mouse model; that is the V3 node already in the catalog and is outside this file's question.

---

## 5. Does abemaciclib differ from palbociclib/ribociclib on this axis?

| Source (verified live; abstracts read) | What it establishes | Tier · confidence |
|---|---|---|
| **31178407** Hafner 2019, *Cell Chem Biol* | Transcriptional, proteomic and phenotypic changes **differ significantly** among the three; abemaciclib partially overlaps alvocidib; **in cells and mice abemaciclib also inhibits CDK2/cyclin A/E and CDK1/cyclin B** | `Preclinical-Cell`/`-Animal` · 0.80 |
| **27496135** *Mol Cancer Ther* 2016 (kinome/CDK-interaction study; abstract) | With clinical exposures, palbociclib/ribociclib behave as CDK4/6 inhibitors, **abemaciclib as CDK4/6/9**; non-CDK proteins "may contribute" for abemaciclib | `Preclinical-Cell` · 0.70 |
| **29133594** *Mol Cancer Res* 2018 | **Abemaciclib (not palbociclib/ribociclib) directly inhibits GSK3α/β and CAMKIIγ/δ at low nM** and activates β-catenin/WNT signalling; 83 target kinases by MIB/MS | `Preclinical-Cell` · 0.80 |
| **28620137** *Oncotarget* 2017 | Abemaciclib's cell-cycle activity is RB-dependent at clinical concentrations, but at **250 nM–1 µM it killed RB-deficient lines** (lysosomal phenotype; reproduced by a DYRK/HIPK-active inhibitor); in vivo activity RB-dependent; abemaciclib dosed continuously, palbociclib/ribociclib discontinuously (as stated in the abstract) | `Preclinical-Cell`/`-Animal` · 0.75 |

**On the interferon/MHC-I axis specifically:** palbociclib and ribociclib raised MHC-I in breast (Goel: palbociclib "similar", text; Extended Data not seen), gammaherpesvirus lines (35562811, all three), and palbociclib in the DDLPS and RAS-mutant sarcoma papers (clinical/39148328). **No head-to-head quantification of IFN-λ/β, ERV, or class I magnitude across the three agents was found.** Two abemaciclib-specific features are worth *reading as hypotheses, not findings*: (i) **CDK2 inhibition** — relevant on the CIC branch because CIC-DUX4 directly up-regulates *CCNE1* and creates a CCNE–CDK2 dependence (PMID **31329165**, abstract read live; and 42972022 for CDK2 dependence in CIC::DUX4/CIC::NUTM1 patient-derived models) — so CDK4/6-only inhibition may leave RB phosphorylated by cyclin E–CDK2 (FH-N21.3); (ii) **CDK9** (P-TEFb) is required for inducible-gene transcription elongation, so a CDK9-active drug could in principle *dampen* the very ISG transcription the lever is meant to raise (`Theoretical`; **no citation tests this for abemaciclib**; `[no direct citation; mechanism inferred from 27496135 (CDK9 activity) and canonical P-TEFb biology]`).

---

## 6. Is PD-L1 / CD274 co-induced?

| Model | Finding | Source | Rung |
|---|---|---|---|
| Mouse tumours, prostate specimens | **PD-L1 protein ↑** with CDK4/6 inhibition via SPOP (post-translational, STAT1-independent route) | 29160310 | P3 |
| Breast senescence comparison | CD274/SASP pro-tumour ligands rose **mainly with DNA-damaging agents, not CDK4/6i**; MHC-I/B2M/CXCL9-11 rose with both | 37854019 | P3 |
| Colorectal | Palbociclib-induced senescence → **PD-L1 upregulation** and CD8 dysfunction | 41887392 (abstract) | P3 |
| MPNST | Resistant tumours: **tumour-cell PD-L1 ↑** | 37410426 (abstract) | P2 |
| Goel (breast) | Full text read: PD-L1 appears only as the **combination antibody**; **no PD-L1 expression readout in the main text** (Extended Data not read) | 28813415 | P3 |
| Ewing | **Not reported in the text of 30131386** (qPCR list: STAT1, IRF1, CXCL10, IDO1, HLA-B, ERVH48-1); the RNA-seq ISG heatmap may include it — **figure not seen** `[VERIFY]`. **IDO1, an immunosuppressive ISG, rose** | 30131386 | P1 |
| Soft-tissue sarcoma | Not reported in the text read | 42284392 | P2 |
| CIC-DUX4 | **No CDK4/6i data.** Separately, baseline PD-L1/PD-1 negligible by IHC in the one ICB-responding case report | 40128305 | P0-ish (single case) |

**Verdict for `[FH-N18.1]`:** **its PD-L1 co-induction prediction is neither supported nor refuted in any round-cell CDK4/6i model — `UNEXAMINED`, not `UNSUPPORTED`.** The non-sarcoma literature shows **at least two distinct routes** (interferon-transcriptional; SPOP-post-translational) and a context in which CDK4/6i raised class I **without** CD274 (37854019). That makes a **dissociated** outcome plausible — see FH-N21.2.

---

## 7. Phenotype lens (mandatory) — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED

The subtype is chemo-responsive (>95% necrosis to VDC/IE; radiographic CR of relapsed lung nodules after four ifosfamide cycles). That response is the thing being studied and the thing not to break. CDK4/6 inhibitors are **arrest-class**; the CDK4/6i × genotoxic literature is **RB-dependent** and **schedule-dependent**. Mechanism and literature only — **no scheduling, sequencing or timing instruction is made or implied for any person.**

### 7.1 The three requested papers, read live (abstracts; full texts of 22751436/22733811/32109375 **not** read)

| PMID | System | Result | **RB-dependent?** | **Concurrent or sequential?** | Directness · confidence |
|---|---|---|---|---|---|
| **22751436** (*Cell Cycle* 2012) | Triple-negative breast cancer cells; doxorubicin | In **RB-proficient** TNBC, CDK4/6i is cytostatic-cooperative but **protects cells from doxorubicin cytotoxicity** and yields recurrent populations; **no change in RB-deficient** cells | **YES — explicitly** (RB-proficient only) | **Concurrent** combination ("in combination with … doxorubicin") | `Preclinical-Cell` · P3 · 0.75 |
| **22733811** (*J Biol Chem* 2012) | TNBC; taxanes, anthracyclines, γ-irradiation | CDK4/6i + arrest **prevented induction of DNA damage and cell death** "in an RB-dependent manner"; with IR, **repair burden shifted from HR to NHEJ** (overall repair rate unchanged) | **YES — explicitly** | **Combination ("in combination with taxanes and anthracyclines")**; exact order/timing **not in abstract → `[VERIFY]`** | `Preclinical-Cell` · P3 · 0.70 |
| **32109375** (*Cancer Cell* 2020) | Pancreatic ductal adenocarcinoma cells, PDX, Kras^G12V^;Cdkn2a-null GEMM | ⚠ **The "not expected to cooperate" sentence is the paper's stated *prior expectation*, not its result.** The reported result is **cooperation when the CDK4/6i is given SEQUENTIALLY AFTER a taxane** (suppressing HR proteins needed for recovery from chromosomal damage); also "prevent recovery from multiple DNA-damaging agents" with sequential administration | **NOT STATED in the abstract → `[VERIFY]` against full text** | **Sequential, inhibitor after cytotoxic** | `Preclinical-Cell`/`-Animal` · P3 · 0.70 for the cooperation claim; **never cite for "blunting" without the concurrency qualifier** |

**What these three do and do not license (read as a set):** *Concurrent* CDK4/6i with S-phase- or mitosis-dependent cytotoxics **protects RB-proficient cells** in two TNBC studies; *sequential-after* is, in the one PDAC study, **cooperative**. The reversal is therefore a **schedule effect in RB-proficient cells**, tested in breast/pancreatic models and **with anthracyclines/taxanes/IR, not with alkylators**. **No paper I read tested ifosfamide, and the only alkylator that was tested in any round-cell model is cyclophosphamide in PMID 30131386 (in vivo, no added benefit).**

### 7.2 Round-cell-family data bearing on the lens (PMID 30131386, full text read)
- **In vitro, concurrent:** Ewing cells held on abemaciclib for 14 days became **resistant to chemotherapy and targeted agents during simultaneous treatment**, but **this resistance reversed after a 7-day washout**; the cells re-entered S-phase (EdU, pRB). The authors call it **quiescence, not senescence**.
- **In vivo (immunodeficient mice, concurrent dosing):** abemaciclib + **doxorubicin** superior to both single agents in **8 of 14 PDX models**; + temozolomide/irinotecan additive in A673, partial regression in RD-ES, one complete regression and mostly SD/PD in 8/9 PDX; **abemaciclib + cyclophosphamide: no added benefit**. The authors themselves write that sequencing may matter and was **not** explored. **This resolves the earlier `[VERIFY]` "concurrent vs sequential NOT STATED" on V-34 for the in-vivo arm: it was concurrent.**
- **Clinical echo (not immune, not mechanistic):** CAMPFIRE concurrent abemaciclib + irinotecan/temozolomide did not separate from chemotherapy alone on blinded-review median PFS (2.79 vs 2.89 months, wide CIs) — **effect on the chemo-responsive phenotype cannot be read from a relapsed, pretreated trial**.

### 7.3 Per-lead calls

| Lead | Call | Reasoning · evidence · confidence |
|---|---|---|
| **A. Abemaciclib/CDK4/6i given CONCURRENTLY with VDC/IE-class cytotoxics (as a route to interferon priming)** | 🔴 **BLUNT-direction — HAZARD** | RB-dependent protection of RB-proficient cycling cells from anthracycline/taxane/IR (22751436, 22733811); reversible concurrent-treatment resistance in Ewing (30131386); CASE-BASELINE §4 says the CR needed **cycling cells in S-phase**. **Confidence the cell-level direction holds 0.65; that it translates to this tumour 0.30** (RB1 status unmeasured here; in-vivo Ewing results with doxorubicin were additive, not antagonistic). `Preclinical-Cell`, P3→P1. |
| **B. CDK4/6i given SEQUENTIALLY AFTER a cytotoxic (cooperation per 32109375)** | **UNEXAMINED** for alkylators and for any round-cell model; the one supportive result is **P3, PDAC, taxane-class** | Not a PROTECT call; absence of a tested alkylator and of a round-cell model means this is **not supported and not disproved**. No schedule recommendation is made. |
| **C. The interferon / antigen-presentation OUTPUT itself (any route)** | **UNEXAMINED** against chemosensitivity | **0 hits** for SLFN11 × CDK4/6i (query s2). SLFN11 is described as IFN-inducible and ETS(FLI-1)-regulated (34693224, abstract; 31128155 links SLFN11 to interferon/T-cell responses, abstract) — a **Mechanistic bridge, not evidence**, to the baseline's predicted-SLFN11-positive state. Whether interferon relief helps, protects or blunts DNA-damage sensitivity here: **nobody looked.** |
| **D. CDK4/6i effect on the drug-tolerant persister reservoir** | 🔴 **BLUNT-direction (reservoir-enlargement), conflicted, `Mechanistic`** | Dowless: quiescence that reverses on washout; arrest drives cells toward the slow-cycling state the baseline names as the relapse seed. The repository already scores V-34 "DIRECTION-CONFLICTED"; **I do not net it.** |
| **E. Reading CDK4/6i immune effect without RB1 status** | **Driver-/RB-contingent** | Every mechanism here is RB-dependent where tested; **RB1 status of this tumour is unmeasured**, and in CIC-DUX4 the CCNE1/CDK2 axis may bypass RB phosphorylation control (31329165). |
| **F. The lever–block collision (§4) as a D1-branch risk** | **UNTOUCHED** with respect to chemo response (it concerns immune output, not DNA damage) | — |

---

## 8. UNEXAMINED is not UNSUPPORTED — separating what was disproved from what nobody looked at

| Claim | Status |
|---|---|
| CDK4/6i raises class I / ISGs in **non-CDK4/6-dependent or CIC** models | **UNEXAMINED** in CIC (queries e1–e3); **partially examined** in Ewing (one paper) |
| CDK4/6i induces **ERV de-repression in Ewing** | **UNEXAMINED as a reported result** (assay listed in Methods; no result stated in the text read) |
| CDK4/6i raises **TAP1/2, immunoproteasome** in Ewing | **UNEXAMINED** in Ewing; **partly observed** in sarcoma (PSMB8/9, Sci Adv 2026, conditional on LPAR4 silencing) and in breast (Tap1/Tap2, Goel) |
| CDK4/6i-induced IFN is **ligand-independent** in Ewing | **UNSUPPORTED as stated** *only in the sense that it rests on a non-detect ELISA and was not JAK-tested*; **not disproved** |
| STAT1 is **necessary** for the CDK4/6i antigen-presentation effect | **NOT ESTABLISHED / UNEXAMINED** |
| PD-L1 co-induced with the CDK4/6i interferon programme in round-cell | **UNEXAMINED** |
| CDK4/6i **blunts** alkylator (ifosfamide) cytotoxicity in a chemo-responsive round-cell tumour | **UNEXAMINED**; cell-level antagonism with anthracyclines/taxanes/IR is **demonstrated** (RB-dependent, concurrent) in TNBC |
| "CDK4/6i increases T-cell infiltration in sarcoma patients" | **Observed** (DDLPS 41325133, 37695642) — in DDLPS, with an HLA-class-I-low resistant cluster; **not examined** in round-cell |
| Abemaciclib vs palbociclib differ in **interferon-axis magnitude** | **UNEXAMINED** head-to-head |

**Disproved (nothing in this file is "disproved" in the strict sense).** The nearest to a disproof is the Ewing study's own **negative** result for abemaciclib + cyclophosphamide in vivo (no added benefit) — a *null on benefit*, not a demonstration of harm.

---

## 9. Ranked candidate list (this file's entries; tier / directness / confidence / feasibility kept orthogonal)

| Rank | Candidate | Layer | Mechanism (molecular) | Tier | CIC-DUX4 direct? | Directness (case has no P0) | Confidence (axis 2) | Feasibility (axis 3) | Phenotype lens |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Abemaciclib → RB–E2F–DNMT1 ↓ → ERV/dsRNA → IFN → ISG/HLA** in Ewing | V3→V4 bridge | RB hypophosphorylation lowers E2F target *DNMT1*; reduced maintenance methylation; (breast: ERV/dsRNA/MDA5-RIG-I/IFN-λ; Ewing: pSTAT1-Y701, IRF9, HLA-B/MHC-I) | `Preclinical-Cell` | **None direct** | **P1** (fits D4 branch ~0.31 tied; D1 branch collides, §4) | 0.65 in lines · 0.30 transfer | **F-band not re-scored here** — drug is approved for HR+ breast (label present, not read); **not approved for sarcoma; ewing trial landscape in §2**; registry status access-dated 2026-12-31 | 🔴 BLUNT-direction if concurrent with cytotoxics; seq. **UNEXAMINED** |
| 2 | CDK4/6i → **TBK1/STING route** to IFN-I (RB-independent arm) | V4 | CDK4/6 phosphorylates TBK1 S527; inhibition de-represses STING–TBK1–IRF3 | `Preclinical-Cell` | None direct | P3 | 0.50 | as above | UNEXAMINED |
| 3 | CDK4/6i **PD-L1 protein stabilisation** (SPOP) as the co-induced brake | V4 | CDK4/6 inhibition → SPOP degradation → PD-L1 accumulation | `Preclinical-Animal` | None direct | P3 | 0.75 (breast/prostate/mouse) · 0.20 transfer | as above | UNTOUCHED (immune axis) |
| 4 | CDK4/6i T-cell-intrinsic NFAT de-repression | V4 | Reduced CDK4/6 activity de-represses NFAT target genes in T cells | `Preclinical-Animal` | None direct | P3 | 0.70 | as above | UNTOUCHED |

---

## 10. What was read at what depth (so `[VERIFY]` is honest)

- **Full text (via PMC accepted-manuscript/open text, main text + Methods; supplementary/Extended Data figures NOT seen):** 30131386 (Dowless), 28813415 (Goel).
- **Partial full text (targeted extraction, not every paragraph):** 37092726 (CIC-DUX4 section + Discussion lines), 42284392 (Results/Methods/legends).
- **Abstract only:** everything else cited, **including 22751436, 22733811 and 32109375**. Their RB-dependence/ordering statements are those the **abstracts** make; the 32109375 RB-dependence is stated as `NOT STATED`.
- **Grounding (`scripts/openmed_ner.py --team v4-checkpoint`, exit 0, threshold 0.5):** drugs (abemaciclib, palbociclib, ribociclib, doxorubicin, cyclophosphamide, ifosfamide, temozolomide, irinotecan, ruxolitinib) and diseases (breast cancer, Ewing sarcoma, soft tissue sarcoma, CIC-DUX4 sarcoma) were detected at 0.85–0.97. **Genes/proteins and kinases (DNMT1, STAT1, CDK9, GSK3β, PD-L1, TBK1, STING, RB) were NOT detected — the known coverage gap; spelled-out forms were still not tagged by this team's models.** "Schlafen 11" was tagged CHEM and DISEASE — an NER artefact, not a finding. Grounding is not fact-checking and not tiering.
- `scripts/research_models.py` was **not used.** No score here is a tier, citation, confidence or verification.

---

## 11. Forward Hypotheses (Theoretical/Mechanistic; not evidence; the Forward lane is never pruned)

**`[Forward Hypothesis]` `[FH-N21.1]` — On the D1 branch the CDK4/6i effect is "ligand-rich, output-poor": interferon is *made* but class I is not *raised*.** `Mechanistic`.
*Statement.* In a CIC-DUX4 model, abemaciclib raises IFNL/IFNB transcripts and secretion (IRF3-dependent production, upstream of the block) while **ISG output and surface HLA-A/B/C remain depressed relative to a CIC-DUX4-knockdown control**, because pY701-STAT1 is sequestered by the DUX4-CTD (PMID 37092726).
*Mechanistic basis.* §4: production and output are separable steps; the block acts at STAT1/Pol-II (partial against non-IFNγ routes in myoblasts).
*Test.* Kitra-SRS (the one human CIC-DUX4 line with published ISG data) ± CIC-DUX4 siRNA, **RB1 status confirmed first (not established for this line)**, abemaciclib dose-and-time series, **with palbociclib as the CDK4/6-only comparator**: RT-qPCR *IFNB1/IFNL1-3*, ELISA, pSTAT1-Y701 by immunoblot/PLA, ISG panel, **flow-cytometric surface HLA-ABC and PD-L1** at matched times, ± ruxolitinib to test JAK dependence.
*Falsifier.* Surface class I rises to the same fold in fusion-intact cells as in fusion-knockdown cells → the collision is not operative. Or no IFN production at all → the lever never reaches the block.
*Why untested.* No CIC-DUX4 × CDK4/6i immune experiment found (e1–e3); not examined in DepMap/GEO (not searched). `fusion-confirmed only` for the D1 arm.

**`[Forward Hypothesis]` `[FH-N21.2]` — On D1, a CDK4/6i can raise PD-L1 *without* restoring class I: the STAT1-independent SPOP route decouples the brake from the signal.** `Mechanistic`. *Refines `[FH-N18.1]`.*
*Statement.* If STAT1 output is blocked, PD-L1 protein would still rise through cyclin D–CDK4–SPOP loss (PMID 29160310), producing **PD-L1 up, class I flat** — the worst pairing for a checkpoint-blockade-plus-priming strategy. In a D4/Ewing-like line without the DUX4 block, both would rise.
*Mechanistic basis.* 29160310 (post-translational PD-L1 stabilisation) versus STAT1-dependent MHC-I machinery (§4); 37854019 (class I up without CD274 in CDK4/6i-senescent breast cells) shows dissociation is possible.
*Test.* Same design as FH-N21.1 reading **surface PD-L1 and class I by flow**, plus *SPOP* status/knockdown and a proteasome/CHX-chase for PD-L1 half-life.
*Falsifier.* PD-L1 and class I move together in fusion-intact cells (no decoupling), or PD-L1 fails to rise at all with SPOP wild-type.
*Why untested.* PD-L1 was never reported with the CDK4/6i interferon programme in Ewing or CIC (§6).

**`[Forward Hypothesis]` `[FH-N21.3]` — CIC-DUX4's *CCNE1* up-regulation lets cyclin E–CDK2 keep RB phosphorylated, so a CDK4/6-selective inhibitor fails to trigger the DNMT1→ERV→interferon cascade; abemaciclib's CDK2 activity may be what rescues it.** `Mechanistic`.
*Statement.* In CIC-DUX4 cells, palbociclib/ribociclib leave pRB-S807/811 (CDK2-sensitive) largely intact and DNMT1 unchanged; abemaciclib (CDK2/cyclin E-active, PMID 31178407) lowers both, and only abemaciclib produces the ISG signature.
*Basis.* CIC-DUX4 directly up-regulates *CCNE1* and creates a CCNE–CDK2 dependence (PMID 31329165); CDK2 dependence in CIC::DUX4/CIC::NUTM1 patient-derived models (42972022); abemaciclib inhibits CDK2/cyclin A/E (31178407).
*Test.* Paired palbociclib vs abemaciclib (± a CDK2-selective inhibitor) in a CIC-DUX4 line and an Ewing control; immunoblot pRB-S780 vs S807/811, DNMT1, pSTAT1; RT-qPCR ISGs.
*Falsifier.* Palbociclib and abemaciclib produce the same DNMT1/ISG response → CDK2 plays no role; or neither does (no RB-axis control of DNMT1 in CIC-DUX4).
*Why untested.* CRISPR/CDK4/6-drug data in the CIC branch are **n = 0** (ADR-0031); no one has paired the two agents there. ⚠ **Also a statement about the CDK4/6 effect on the *bulk***, which the baseline §4 says is the part already handled by chemotherapy.

---

## 12. Cross-vector flags

- **V3:** DNMT1↓ by a CDK4/6i is a **demethylation-class MHC-I-priming route** parallel to DNMTi/EZH2i/p300-CBPi; for the V3→V4 bridge ledger it enters as **trade-off, not win** (BLUNT-direction under concurrency; PD-L1 co-induction possible).
- **V1:** CDK4/CCND1 is already a V1 target; **this file adds that the same inhibitor engages immune biology** — V1's "cell-cycle friction" framing under-describes it.
- **V2 / SOC:** The antagonism literature (§7.1) is the **`sarcoma-chemo-interactions`-class** concern for VDC/IE: arrest-class agents × S-phase/mitosis-dependent cytotoxics. Mechanism and documented harm only; **no regimen or schedule is assessed for anyone** — questions of that kind belong with the treating oncologist and hospital pharmacist.
- **Orchestrator:** `findings-ranking.md` V-34 may take a note that the in-vivo Ewing combination arm in PMID 30131386 was **concurrent** (this file's read of the full text); I did **not** edit it (constraint).

## 13. Atypical-case notes

- **Fusion-agnostic arms (apply across D1–D5 by construction):** the RB–E2F–DNMT1 and TBK1/STING production routes, the T-cell-intrinsic NFAT effect, and the PD-L1/SPOP route. "Fusion-agnostic" is **checked, not assumed**: on D1 the *output* step is predicted to meet the DUX4-CTD block (§4), so this lead is **partly D1-contingent**.
- **Fusion-contingent:** FH-N21.1 and FH-N21.2 are `fusion-confirmed only` for their D1 arm (needs a fusion to suppress). FH-N21.3 is `CIC-fusion-contingent` (CCNE1 up-regulation is a fusion target).
- **~5% genomically-uncharacterised subgroup:** this tumour is in it; CIC break-apart FISH false-negative 14–43% (baseline). No statement here assumes the driver.

---

## 14. What I could not establish (and the red-team pass)

**Could not establish**
1. Whether the CDK4/6i interferon programme in Ewing is **ligand-independent** (JAK not tested there) or the IFN-λ/β autocrine loop seen in breast.
2. **Any** CDK4/6i immune readout in CIC-rearranged or other round-cell sarcomas other than the one Ewing paper; any **T-cell function** or **PD-L1** readout in a round-cell model.
3. Whether STAT1/IRF1/IRF9/NLRC5 is **necessary** for the CDK4/6i antigen-presentation effect (no loss experiment found, query b4).
4. Per-readout drug concentrations in Goel (Extended Data not read) and in-vivo tumour exposure; the abemaciclib in-vitro concentrations used (125–1000 nM) vs achievable exposure `[VERIFY]`.
5. RB1 status, SLFN11 status, and CCNE1 state of this tumour (all unmeasured/unknowable from the literature).
6. RB-dependence and exact sequence for 22733811 and 32109375 (abstract-level only).
7. Whether the Dowless ERV, TAP, immunoproteasome and PD-L1 results exist in the **Supplementary Figures or RNA-seq heatmap** I did not see.
8. Whether any registry trial (`NCT06113809`, CAMPFIRE) has an immune endpoint (outcome-measure text not read).
9. Independent replication of Dowless: **none found**; sponsor-laboratory origin, immunodeficient hosts.

**Red-team (one pass)**
- *Load-bearing assumption:* that the **interferon/MHC-I output in Ewing lines (one paper) is a property of CDK4/6 inhibition in a round-cell cell, not of A673/RD-ES culture artefacts or the sponsor's assay.** If wrong, the whole P1 anchor collapses to P3/P4 and the lead rests on breast biology.
- *Disconfirmation searched for:* PD-L1/CD274 non-induction (37854019 — found), class-dependent HLA ligand differences (34104540), DDLPS **HLA-class-I-low resistant cluster** under palbociclib (41325133), irAE rate of 42% (41325133), CAMPFIRE null PFS difference. I searched as hard for these as for support (queries c1–c3, s3).
- *Alternative outside V1–V4:* **senescence/SASP–driven immune effects** (37695642; 37854019) could explain T-cell infiltration without a viral-mimicry/ISG mechanism — an inflammatory-senescence axis that fits none of V1–V4 cleanly. **Flag to the orchestrator for a possible supplementary "therapy-induced senescence–immune" team; do not force into V4.**
- *Flip test:* if the DUX4-CTD block is in fact absent or weak against type I/III signalling (partial in myoblasts; untested in Kitra-SRS for non-IFNγ ligands), **the collision (§4) dissolves** — the conclusion "driver-contingent D1 risk" does not survive; hence **the collision is tagged assumption-contingent**, and the headline "STAT1 necessity NOT ESTABLISHED" survives unchanged.
- *Steer audit:* the prompt pointed me at the collision and at PMID 37092726. I **tested** it: the collision rests on a prediction that no experiment supports or refutes; I report a **mixed** result (production unblocked, output predicted attenuated), not a confirmation.

*Research simulation / hypothesis generation only — not medical advice, not a treatment plan, not an assessment of any person's therapy. Revisit when: an immunocompetent or humanised CIC-DUX4 or Ewing model reports class I + PD-L1 + STAT1 loss under a CDK4/6i; when Dowless Supplementary data are read; or when CAMPFIRE/`NCT06113809` posts immune endpoints.*
