# Vector 1 — Rate Limiting Summary (run N = 6, reconciliation written 2026-12-27)

Summary: Reconciles the three finished V1 specialist files of run 6 (Food, Supplement/Compound-Pharmacology, Bioavailability, all live-verified 2026-12-26) into one ranked, de-duplicated candidate list for the throttle layer of a chemo-responsive, driver-unresolved, Ewing-like small round-cell sarcoma — carrying forward two findings that are V1's own and that change what this vector may claim: a **reproducible twelve-PMID citation-integrity defect in the Era-A V1 track**, and the **withdrawal of "CDK4 is driver-robust" as written**. **Deliberately excludes:** any individual's regimen, any dose a reader can act on, any start/stop/delay/substitute/sequence or timing instruction, and any claim that V1 can address the driver lesion itself (it cannot — §10).

Confidence: **Medium-low overall.** Medium for the pharmacokinetic concentration-mismatch spine and for the piperine/curcuminoid enzyme-and-transporter pharmacology, both re-verified against live NCBI on 2026-12-26 by two independent specialists. **Low** for every V1 *mechanism* claim at achievable human exposure (the BRD4/ERK/CDK4 rationale is Preclinical-Cell at concentrations 2×–10,000× above achievable plasma), and **low** for the cell-cycle leg specifically, which lost its driver-robust label this run (§1.2).

Case framing: Era B (`CASE-BASELINE.md`, corrected 2026-12-19/ADR-0025). The driver is **unresolved and the top two are tied** — D1 cryptic CIC-DUX4 0.311 [0.133, 0.494] ≈ D4 phenocopy/misclassified 0.306 [0.164, 0.476], overlapping 90% CIs (Sim 13). This case has **no P0 anchor**: CIC-DUX4-direct evidence is discounted to the D1+D2 posterior (~0.42), Ewing/round-cell-family evidence is up-weighted but not ahead of the CIC-class anchor, and fusion-agnostic evidence keeps full weight (§5a). Nothing here is medical advice, a diagnosis, or a testing or treatment recommendation. `SCOPE.md` is normative and overrides this file wherever they appear to conflict.

---

## 0. Scope boundary (binding, and checked over this file)

The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`). This summary therefore contains:

- no person-directed imperative, no `[PATIENT TAKING]` construct, no "Patient Case Anchor", no "Patient Regimen Assessment";
- no per-person helping / neutral / harmful verdict on any compound;
- no dose a reader can execute — published trial doses appear **only in prose, as what a cited study administered**, never as a column a reader can read down;
- no start / stop / delay / substitute / sequence instruction, and **no forward hypothesis about sequencing a compound against anyone's treatment window**;
- chemo-interaction content at the **literature level only** — mechanism, tier, documented harm and antagonism against the VDC/IE backbone — never applied to any individual's medication list.

A question about a regimen someone is actually taking requires the full medication list, renal and hepatic function, the current cycle and its timing, and the authority to act. The treating oncologist and the hospital pharmacist hold all four; this repository holds none of them. Routing the question to them is the correct answer, not a disclaimer.

**Era-A note.** All three specialists report that the June 2026 V1 files they supersede contained exactly the constructions listed above (Food: a "Patient Case Anchor", `[PATIENT TAKING]` tags, and a forward hypothesis about sequencing compounds against a treatment window — `SCOPE.md` boundaries 1, 3 and 4; Bioavailability: a per-person "taking" label and per-person assessments). Per ADR-0022 / ADR-0025 §1 those Era-A files are **recorded, not retro-edited** — they still contain the violations, and that is an owner-level decision, not a quiet fix. **None of it is reproduced here.**

---

## 1. Two findings that change what V1 may claim this run

### 1.1 Citation-integrity defect — twelve defective Era-A PMIDs, found twice, independently

Two V1 specialists, working from different source files, converged on the same defect. The Bioavailability specialist checked every Era-A PMID in its scope against live NCBI on 2026-12-26: **eleven resolve to unrelated papers and one returns no record at all**. The Food specialist independently checked the PMIDs in `v1-summary-v3.md` and found **six defective**, of which **five corrections match the Bioavailability specialist's list exactly**, reached by a different agent from a different file. Two independent agents converging on the same corrections makes this defect **real and reproducible, not one agent's retrieval error**.

**Three replacement PMIDs were spot-re-verified live by this lead on 2026-12-27** before entering this table (§12) — two agents agreeing is good evidence and is still not verification.

| # | Defective PMID (Era-A) | Cited as | What live PubMed returns | Verified replacement | Found by |
|---|---|---|---|---|---|
| 1 | 11763884 | Cheng 2001, curcumin phase I | *Pharm Hist (Lond)* — pharmacy postcards | **11712783** ✔ | Bioavailability **+** Food (exact agreement) |
| 2 | 8693961 | Ferry 1996, quercetin IV phase I | *Hinyokika Kiyo* — urology | **9816216** ✔ | Bioavailability **+** Food (exact agreement) |
| 3 | 18539765 | Vermeulen 2008, sulforaphane cooked vs raw | *Am J Hosp Palliat Care* — palliative-care financing | **18950181** ✔ | Bioavailability **+** Food (exact agreement) |
| 4 | 20674321 | Dyerberg 2010, omega-3 TG vs ethyl ester | *Curr Opin Immunol* — *Candida* IL-17 | **20638827** ✔ | Bioavailability **+** Food (exact agreement) |
| 5 | 18612170 | Lawenda 2008, antioxidants during chemotherapy | *J Exp Bot* — cotyledon organogenesis | **18505970** ✔ | Bioavailability **+** Food (exact agreement) |
| 6 | 21593198 | Clarke 2011, sulforaphane plasma | *Circ Arrhythm Electrophysiol* — ECG | **21816223** (*Pharmacol Res*) — Food's correction; Bioavailability offered 21816223 **or** 21928849, so this is the one of the six that is **not** an exact two-agent match | Bioavailability **+** Food (partial agreement) |
| 7 | 12086865 | Lee MJ 2002, EGCG pharmacokinetics | *Cancer Cell* — p53 in vivo | **12376503** ✔ | Bioavailability |
| 8 | 21413822 | Cuomo 2011, *J Nat Prod* (phospholipid curcumin ~29×) | **no record** (the one non-resolving identifier) | **21413691** ✔ | Bioavailability |
| 9 | 12421854 | Ye L 2002, sulforaphane *J Nutr* ("~80%") | *J Nutr* — honey and rats | **11750273** (*Clin Chim Acta*) — located, but **the "~80%" figure is not confirmed in it** | Bioavailability |
| 10 | 27917113 | Tan 2016, berberine "~1% oral bioavailability" | *Front Integr Neurosci* — neuroscience commentary | **none found — the ~1% figure stays `[VERIFY]`** | Bioavailability |
| 11 | 10571244 | cyclophosphamide/ifosfamide baseline pharmacology | *Biochem Pharmacol* — brazilin and GLUT4 | not recovered; **replaced by 10692561 + 10534317** | Bioavailability |
| 12 | 12363453 | Anuchapreeda, curcumin as P-gp inhibitor | *J Control Release* — paclitaxel PLGA nanoparticles | not recovered; **replaced by 21506134 + 18480186** | Bioavailability |

Additionally: **ATBC and CARET carried no PMIDs in `v1-summary-v3.md` and are now verified as 8127329 and 8602180.** And separately, **PMID 38910277** — the obvious review for the piperine-interaction question, *"WITHDRAWN: Pharmacokinetic Drug Interactions of Piperine"* (*Curr Drug Metab* 2024) — carries PubMed publication type **"Retracted Publication"**, verified live 2026-12-26. It is cited **for no claim** anywhere in the V1 run-6 files; the interaction case is built from primary studies instead.

**Which claims were resting on a wrong identifier.** This is the part the orchestrator needs, because the number does not automatically survive the citation:

| Claim that rested on the defective PMID | Status after correction |
|---|---|
| Curcumin phase-I serum concentrations (#1) | Correct paper located (11712783); **its serum values were not read in full text** → `[VERIFY]` |
| EGCG brewed-tea Cmax 77.9 ng/mL ≈ 0.17 µM, total EGCG (#7) | **Re-established** on 12376503 |
| Quercetin IV phase-I, kinase inhibition at dose-limiting nephrotoxicity (#2) | **Re-established** on 9816216 |
| Sulforaphane raw 37% vs cooked 3.4% broccoli (#3) | **Re-established** on 18950181 |
| Omega-3 relative bioavailability: re-esterified TG 124%, FFA 91%, ethyl ester 73% (#4) | **Re-established** on 20638827 |
| "Supplemental antioxidants during chemotherapy should be discouraged" (#5) — a load-bearing **safety** claim for V1 *and* V2 | **Re-established** on 18505970 (JNCI) |
| Phospholipid-curcumin ~29× total curcuminoid absorption, phase-2 metabolites only (#8) | **Re-established** on 21413691 |
| Sulforaphane "~80% bioavailability" (#9) | **NOT re-established** — `[VERIFY]` |
| Sulforaphane achievable plasma "0.5–2 µM", and the "3–10× mismatch" computed from it (#6) | **NOT re-established** — `[VERIFY]`; the V1 concentration-mismatch row for sulforaphane is now **not computed** |
| Berberine "~1% oral bioavailability" (#10) | **NOT re-established — stays `[VERIFY]`.** No verified replacement exists |
| Curcumin P-gp inhibition (#12) | Re-sourced to **21506134** (rat, oral etoposide) and **18480186** (microsomal enzymology) — note the replacement sources are *not* the same claim as the original, see §6 |
| Ifosfamide/cyclophosphamide N-dechloroethylation enzymology (#11) | Re-sourced to **10692561** and **10534317** |

#### Reconciliation notes a reader needs before reusing this table

**(a) A third specialist, and a thirteenth defective identifier.** The Supplement specialist ran its own independent audit against the Era-A **v3 supplement** files and found **nine** defective PMIDs, seven of which are already in the table above. It contributes **one the Bioavailability audit did not cover**:

| 13 | **17689184** | Appiah-Opong 2007, "curcumin inhibits topoisomerase II" | arsenate removal by zero-valent iron | **17433521** (*Toxicology* 2007) — **but its content is recombinant CYP inhibition by curcumin, not topoisomerase II** | Supplement |

So the **curcumin topoisomerase-II attribution carried in the Era-A V1 track is unsourced** — the replacement paper does not say it. That is a different and slightly worse failure than a wrong identifier: the correct paper exists but does not support the claim. Treat the V1 curcumin–Topo-II line as **retracted, not corrected**. Counting it, the union across the three audits is **thirteen** defective identifiers in V1's scope; the twelve in the main table are the ones the Bioavailability audit established and the ones the dispatcher carried.

**(b) One correction where the specialists disagreed, resolved live by this lead.** For #1 (`11763884`, Cheng 2001 curcumin phase I) the Bioavailability and Food specialists both returned **11712783**; the Supplement specialist reported "not found in two queries" and advised citing it with no PMID. **This lead resolved it live on 2026-12-27:** PMID 11712783 = *"Phase I clinical trial of curcumin, a chemopreventive agent, in patients with high-risk or pre-malignant lesions"*, **Anticancer Research 2001**, publication type Clinical Trial / Clinical Trial Phase I. **Two agents are right and the third's search missed it.** Use 11712783.

**(c) One correction where the specialists disagreed and this lead does NOT resolve it.** For #12 (`12363453`, Anuchapreeda, curcumin as a P-gp inhibitor), Bioavailability substituted **21506134** + **18480186**, while Supplement proposed **15476675** (*Biochem Pharmacol* 2004, curcumin I/II/III modulate P-gp) as "nearest verified — not the same paper." All three resolve live, and on their verified titles **none of them is the originally cited paper**: 21506134 is a *rat etoposide PK* study, 18480186 is *curcuminoid inhibition of CYPs/UGT/SULT*, and 15476675 is the only one about *curcumin and P-gp directly*. **Recommendation to the orchestrator: cite the specific claim to the paper that actually makes it — 15476675 for curcumin→P-gp modulation in cells, 18480186 for curcuminoid CYP/UGT/SULT inhibition, 21506134 for the rat etoposide PK result — and do not carry a single "curcumin P-gp" citation.** The dispatcher's canonical pair (21506134, 18480186) is kept above because that is what was briefed; this note is the correction to it.

**(d) Live spot-check performed by this lead (2026-12-27).** All **eleven** candidate replacement identifiers plus the two harm-trial PMIDs were re-fetched in one `pubmed_fetch.py` UID sweep and their titles compared against the claim each is now carrying: **11712783, 12376503, 9816216, 18505970, 20638827, 18950181, 21506134, 18480186, 21413691, 8127329, 8602180 — 11/11 resolve, titles match.** **38910277** returned with the flag `Retracted Publication` as expected. The brief asked for at least three; all of them were checked.

**Era-A files were not edited** (ADR-0022, ADR-0025 §1) — this is a record, not a rewrite of June. The defect spans `v1-summary-v3.md`, the `bioavailability.md` files, `protocol-v1/v3/v4.md` and `supplement-protocol*.md`, and was **grep-confirmed absent from `protocol-v5.md` and `findings-ranking.md`**. Carrying these corrections into the protocol and the findings ranking is the owner's call and is explicitly **not** done by this file.

### 1.2 "CDK4 is driver-robust" is withdrawn as written — and it is a V1 claim

`CLAUDE.md` and `.claude/agents/v1-lead.md` both carried *"V1's throttle and cell-cycle targets were found largely driver-robust (Sim 8)."* **That is withdrawn for CDK4.** The corrected statement, which this summary matches:

> **CDK4 is UNMEASURED on the CIC branch, not driver-robust.**

The hard constraint underneath it is an availability **block, not a zero** (ADR-0026): **none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix at all (n = 0)**, so **every CRISPR number in this vector is an Ewing-proxy P1 number** — including the ones V1 has been quoting since run 1. On the *expression* side the two branches demonstrably differ: `CCND2` and `CCNE1` sit **above the Ewing maximum**, `CDK6` is **at the assay detection floor in all three CIC-DUX4 lines**, and `RB1` is **lower**. A CIC-branch CDK4 dependency is therefore unmeasured in both directions — it is not shown absent either.

**Sources searched and not searched, named (ADR-0026).** DepMap **PRISM** and **CTRP** are access blocks. **Project Score / Sanger, BioGRID ORCS, GEO custom screens and bioRxiv were NOT searched.** This is not a claim that no public CIC-DUX4 screen exists; it is a claim about which sources were looked at. Provenance for what *was* computed is good: the run reproduced Sim 2's nine Ewing means to within 0.005 and its file checksums match the `sims/02` and `sims/14` manifests, and it declared its comparator difference from v5 (selectivity computed against all lines *including* Ewing) as **a different quantity, not a failed reproduction** (ADR-0030).

**And the citation under the dependence claim fails too.** **PMC10814785 / PMID 38275898 contains zero mentions of BRD4, EZH2 or CDK4** (full-text grep). The June file cited it for BET/EZH2/CDK4 dependence in CIC-DUX4. **That dependence claim is unsupported.** V3 found it, but BET and CDK4 are **V1's rationale**, so V1 carries the retraction explicitly rather than inheriting it: the V1 cell-cycle and BET legs no longer have a CIC-DUX4-specific dependence citation behind them at all.

**What this changes for V1's ranking, precisely:**

| Leg of V1 | Status after this run |
|---|---|
| **Throttle (A: upstream RAS/ERK amplitude)** | **Unaffected** — fusion-agnostic by construction; it never rested on a CIC-branch CRISPR number. Its weakness is PK (§5), not driver applicability. |
| **BET / super-enhancer amplification (B)** | **Rationale weakened, not withdrawn.** The CIC-DUX4-specific dependence citation is retracted (PMID 38275898). BETi remains mechanistically defensible as **fusion-agnostic super-enhancer biology at P2–P4 Directness**, no longer as a CIC-DUX4-demonstrated dependency. |
| **Cell cycle (C: CDK4 / CCND1)** | **Demoted. "Driver-robust" withdrawn → "driver-applicability UNMEASURED on the CIC branch."** Compounded by `CASE-BASELINE.md` §4: CDK4/6i is aimed at the **chemo-sensitive cycling bulk**, which chemotherapy has already handled twice — not at the **persister reservoir**, which is the unsolved problem. Two independent reasons to down-rank the same leg. |
| **Immune rationale** (where V1 touches it) | **Unaffected** — fusion-agnostic, full weight (§5a). |

---

## 2. Ranked Candidate List

**How this list is ordered and what it is not.** Ordered by **(tier of the V1-relevant claim) × (Directness rung)**, with **achievability-in-vivo kept as its own column and never averaged in** (contract, three-axis rule). It is an **evidence ordering, not a recommendation, not a priority for use, and not a protocol**. Each compound appears **once** — the three specialists' entries are merged and the **strongest evidence tier is kept** (`sarcoma-orchestrator-intake` dedup rule, applied here so the orchestrator does not have to reverse it). The **Mismatch** column carries the Bioavailability specialist's fold-gap onto every compound the other two specialists put forward, which is the dispatcher's explicit instruction and this vector's most common failure.

| # | Compound (merged) | V1 layer | Mechanism (molecular) | **Tier (strongest kept)** | CIC-DUX4 direct? | Directness | **Achievable in vivo?** | **Concentration mismatch** | Cross-vector | Key citation |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Shogaol** (ginger-derived) — **NEW this run** | A (MAPK) + ferroptosis | PLK1 ↓ → reduced NPM1 Thr199 phosphorylation → ↑ TRIM28–NPM1 interaction → NPM1 ubiquitination/degradation → MAPK signalling inhibited; concurrently ↑ lipid ROS / Fe²⁺, ↓ GPX4 | **Preclinical-Animal** (SK-N-MC subcutaneous xenograft) | **None** — Ewing-lineage lines only; **CIC-DUX4 branch untested → read as an EWING / P1 claim, not "fusion-agnostic"** (ADR-0029) | **P1** | **No evidence.** Free 6-/8-/10-gingerol and 6-shogaol were **undetectable in every participant** (n = 27, up to 2 g ginger); only conjugates, Cmax ≈ 2.9 µM (6-gingerol) / ≈ 0.5 µM (6-shogaol), t½ < 2 h | **Not computable** — the in-vitro active concentration is not in the abstract and the free-drug plasma level is zero-to-undetectable. A free-drug ratio is undefined, which is worse than a large ratio | **V2** (ferroptosis/lipid-ROS), **V3** (GPX4 / persister axis) | 42303003 (abstract only; not open access, `[VERIFY]`); PK 18708382 |
| 2 | **Ascorbate — IV-pharmacologic** (a *different intervention* from oral/liposomal) | not a V1 throttle mechanism; pro-oxidant H₂O₂ generation | Extracellular Fe/Cu-dependent ascorbate radical → H₂O₂ flux at low-millimolar plasma, i.e. **the opposite of the oral antioxidant regime** | **Clinical-Trial** (phase Ib, n = 25 sarcoma single-arm) | **None**; closest is a **soft-tissue-sarcoma** trial (P2) | P2 | **Yes, but only IV.** Peak plasma **> 20 mM in 57%** at the top dose of a phase Ib; oral ceiling ~220 µM predicted; **liposomal adds only +21–27%** | **IV ÷ oral ceiling ≈ 60–100×** (revised **down** from the Era-A 100–150×, which rested on an unverifiable 25–30 mM figure) | **V2** (the whole antioxidant/ROS axis) | 41197185; 15068981; 39237620; `NCT03508726` |
| 3 | **Sulforaphane** (from glucoraphanin) | B (class-I HDAC inhibition via metabolites) | Isothiocyanate; metabolites inhibit class-I HDACs; Nrf2/phase-II induction | **Preclinical-Cell** (mechanism); **Clinical-Trial** (human PK) | **None** | P4 | **Conditionally yes — the best in the track.** Conversion is the variable: sprout-derived beverage **~70%** vs glucoraphanin beverage **~5%**; raw broccoli **37%** vs cooked **3.4%**; myrosinase-free supplements "dramatically lower" | **NOT COMPUTED this run.** The Era-A "0.5–2 µM ⇒ 3–10×" rested on **defective PMID 21593198** and is **not re-established** → `[VERIFY]`. If 0.5–2 µM is ever confirmed, 10–30 µM cell-active gives 5–60× | **V3** (HDAC/epigenetic), **V4** | 39071758; 21372038; **18950181**; 21816223 |
| 4 | **Omega-3 EPA/DHA** | A (membrane/raft composition → RAS clustering) | Phospholipid incorporation alters lipid-raft composition and, by inference, RAS nanoclustering. **The raft→RAS step is `[no direct citation; mechanism inferred from general lipid-raft biology]`** | **Dietary-Observational + Mechanistic** | **None** | P4 | **Yes — the only compound here whose mechanism has no plasma threshold at all.** Membrane incorporation is diet-achievable; relative bioavailability re-esterified TG **124%** / FFA 91% / ethyl ester 73% | **Not applicable** (compositional, not concentration-threshold) | **V2** (SPM/resolvins, anti-inflammatory) | **20638827**; 42588106 |
| 5 | **Curcumin ± piperine** | B (BRD4 / super-enhancer) | Reported disruption of BRD4–acetylated-chromatin binding plus broad kinase/NF-κB polypharmacology. **The primary BRD4 source could not be found by any of the three specialists** → `[no direct citation; mechanism inferred from the V1 mechanism table in docs/05]` | **Preclinical-Cell** (V1 mechanism); Clinical-Trial for *co-administration supportive-care* endpoints only | **None** | P4 | **Poor, and the two specialists' numbers are different species — see the reconciliation below the table** | **~130–10,000× on free curcumin; ~3–39× on total curcuminoid at gram-scale trial dosing.** Both are real; they measure different analytes | **V2, V3** (claimed epigenetic activity) | 40487425; **21413691**; **11712783**; 9619120 |
| 6 | **Selenium** | C (selenoprotein/thioredoxin-reductase redox axis) | Selenoprotein cofactor; **GPX4 is a selenoprotein**, which is where the disease-specific tension sits | **Mechanistic** for any V1 claim; **Clinical-Trial** for the harm/null record | **None**; the GPX4 dependency is **Ewing / P1** | P1 (tension) / P4 (V1 claim) | **Yes** — RDA-range foods reach it; Brazil nuts 1–2/day meets the adult RDA | Selenite IC50 2.7–11.3 µM vs plasma ~1–1.5 µM `[VERIFY]`; **chemical-form dependence alone is > 10×** (selenite vs methylselenocysteine) | **V2** (antioxidant axis), **V3** (GPX4 synthetic lethality) | 19066370; 29376219; 42581651; **42865994** |
| 7 | **Genistein** | C (cell-cycle/CDK modulation) | Cell-cycle arrest; **ERβ estrogenic activity is a separate, real pharmacological property** | **Preclinical-Animal** (Ewing xenograft with fenretinide) | **None** — **EWING / P1** | P1 | **Poor** — conjugated; isoflavone PK curvilinear in dose | Not computed (cell-active figure not extracted by any specialist) | — | 21822457; 12672914 |
| 8 | **Fisetin** | C (ETS-factor / CDK4 suppression) | Reported CDK4/ETS suppression (primary not retrieved); **the one newly sourced figure is a cell-free DYRK1B enzyme IC50 of 1.2 µM — not a cell-based V1 mechanism** | **Preclinical-Cell**; Preclinical-Animal in **osteosarcoma** (P2, ferroptosis/FOXO3) | **None** | P2 | **Poor.** Unformulated 1,000 mg → Cmax **9.97 ng/mL ≈ 0.035 µM** | Cell-side V1 figure unknown → **not computable**; the human peak is ~0.035 µM, which is below almost any cited cell-active range | V3 (ferroptosis, osteosarcoma only) | 43005627; 36304817; 42093580; 42796982 |
| 9 | **Luteolin / apigenin** | B/C | Cell-cycle arrest / CDK modulation | **Preclinical-Cell** (three soft-tissue-sarcoma lines — SW982, RD, SW872) | **None** | **P2** (sarcoma lines — the best Directness of any dietary entry) | **Poor** | **~340–660×** (apigenin, from Cmax 127 nmol/L after a parsley bolus) and **~300–3,300×** for the luteolin result, which needed **100 µM** for 12–26% apoptosis. **The new sarcoma data raise the gap, they do not close it** | — | 42278191; 16407641; 43108890 |
| 10 | **Quercetin** | A/B | Met and Akt kinase inhibition | **Preclinical-Cell** (mechanism); **Clinical-Trial** (human PK, both oral and IV) | **None**; Ewing: sensitised Ewing/neuroblastoma cells to doxorubicin via HSP inhibition — **EWING / P1** | P1 (the doxorubicin-sensitisation claim) / P4 (V1 claim) | **Poor to nil for the active species** — oral gives **only glucuronides, no detectable free aglycone** | **Not expressible** for the free aglycone. The IV route reached kinase-inhibitory levels **only at doses causing dose-limiting nephrotoxicity** | **V2** | 19244381; 11361045; **9816216**; 17680992 |
| 11 | **EGCG / green-tea catechins** | B (reported BRD4 BD1 binding) | Reported BRD4 BD1 binding plus DNMT/EZH2 modulation. **No primary BRD4 source found by any specialist** (Food: 0 of 2,641 window records mention BRD4 or bromodomain) | **Preclinical-Cell** (mechanism); **Clinical-Trial** (hepatic safety) | **None** | P4 | **Poor** — brewed-tea Cmax **0.17 µM total** EGCG; fasting raises exposure from concentrated preparations | **~370–480×** | V3 (claimed DNMT/EZH2) | 40976903; **12376503**; 26051348; 32625874 |
| 12 | **Thymoquinone / *Nigella sativa*** | B/A (NF-κB / MAPK modulation) | Pleiotropic NF-κB/MAPK modulation and cytotoxicity | **Preclinical-Cell** | **None** | P4 | **Indeterminate — and this is not a zero.** Serum non-detect in **n = 2** with a method whose **reliable range starts at ~30–61 µM**, i.e. above most of the cell-active range; urinary TQ/TQ-H₂ only qualitatively detected (n = 8) | **Indeterminate.** IC50 spans **1.38–69.5 µM — a 50-fold spread across lines** — and the assay cannot see the lower half of it | V2 | 43141849; 38003621; 42744850; **29989011** |
| 13 | **Resveratrol** | A (SIRT1/kinase modulation — **not re-sourced this run**) | SIRT1/kinase modulation; the V1 mechanism itself was not re-sourced by any specialist | **Clinical-Trial** (PK) / **Preclinical-Cell** (effect) | **None** | P4 | **The best ratio in the whole track** — parent **2.4 µM** at the highest single dose vs a ≥ 5 µM in-vitro requirement | **~2×** — but it is a **peak after a large acute dose**, with 77% of urinary species cleared within 4 h, so sustained exposure is nothing like it. Piperine did **not** significantly raise it | V2, V3 | 17548692; 32868637 |
| 14 | **Berberine** | A (AMPK → MAPK) | AMPK activation upstream of MAPK — and the cited evidence is **metabolic, not oncologic** | **Preclinical-Cell** (mechanism); Clinical-Trial (non-oncology PK) | **None** | P4 | **Very poor, and not a food** (trace in barberry only) | **Not computed.** The "~1% oral bioavailability" figure **has no verified source and stays `[VERIFY]`**; a review gives 0.68% in rat and low ng/mL in humans (42653808, abstract-level) — which does **not** clear it | — | 36079851; 18397984; 42653808 |
| 15 | **Vitamin D3** | not a V1 mechanism (V3/V4 relevance; deficiency correction) | VDR transcriptional programme | **Established** for deficiency/bone health **only**; **Clinical-Trial** for the oncology null | **None**; **an Ewing line (RD-ES) showed no significant viability change** | P1 (the negative Ewing result) | Yes for 25(OH)D repletion; **1,25(OH)₂D circulates at picomolar** `[VERIFY]` | **~500–2,000×** if ~100 pM `[VERIFY]`; intracrine 25(OH)D conversion complicates the comparison | **V4** (NK function), V3 | **42545685 (SOLARIS, null)**; 30415629 (VITAL, null); 42598195 |
| 16 | **Zinc** | C (zinc-finger / enzyme cofactor) | Cofactor for Ku70/Ku80 and p53 zinc-finger proteins | **Mechanistic** (deficiency correction is the only well-supported use) | **None** | P4 | Yes from food | **Not computed** — no usable cell-line figure was retrieved by any specialist | **V2** (DNA-repair cofactors — V2 owns this) | — (`[no direct citation; cofactor biology]`) |
| 17 | **Lycopene** | A (ERK — prostate-derived evidence) | ERK modulation, from prostate literature | **Dietary-Observational** | **None** | P4 | Yes (heat + fat raise absorption) | **Not computed** — neither side retrieved | — | 43136751 |
| 18 | **Kaempferol** | B | Flavonol; **no BRD4/MYC data found** | **Mechanistic** (weakest entry in the track) | **None** | P4 | Unestablished | Not computed | — | 42743329 |
| — | **β-carotene** | **no V1 mechanism is claimed for it** | retinoid precursor | **Clinical-Trial — for HARM** | **None** | — | — | — | **V2, V3** | **8127329** (ATBC), **8602180** (CARET) |
| — | **Dietary nitrate** | **not a V1 mechanism** | NO₃⁻→NO₂⁻→NO | Dietary-Observational | None | — | Yes | — | host-biology layer | 42554802 |

### 2.1 The one genuine numerical conflict between specialists, and how it resolves

**Curcumin's achievable plasma concentration.** The Food specialist, using the newly corrected Cheng 2001 identifier (**11712783**), reports peak serum **0.51 / 0.63 / 1.77 µM** at 4 / 6 / 8 g/day and therefore computes a mismatch of only **≈ 3–39×**. The Bioavailability specialist, using the 2025 independent crossover (**40487425**), reports **unconjugated curcumin < 2 nM** and computes **~130–10,000×**. These look like a factor-of-1,000 contradiction and are not one:

- they are **different analytes** — the phase-I figures are total/conjugated curcuminoid by an older method; the 2025 figures are **unconjugated curcumin** by modern LC-MS/MS;
- they are **different exposures** — 4–8 g/day sustained in patients versus single formulated doses in volunteers;
- and the Bioavailability specialist's own metabolite section supplies the bridge: **conjugates run ~100× above parent**, with the best formulation reaching ~1 µM of conjugate against < 2 nM of free drug.

**Reconciled statement for the orchestrator:** *at gram-scale trial dosing, total curcuminoid reaches sub-µM to low-µM plasma (≈ 3–39× below cell-active), while free unconjugated curcumin stays at low-nM at any dose tested including with piperine (≈ 130–10,000× below cell-active). Since every cited V1 mechanism was generated with the parent compound, the free-drug gap is the one that governs — unless someone demonstrates the conjugate hits the target, which nobody has.* The Era-A claim that unenhanced oral curcumin gives "low-nanomolar" plasma levels is a **species conflation** and stays `[VERIFY]`: it is right about free drug and wrong about total.

### 2.2 `[VERIFY]` items this run *resolved*, and one it did not

Worth recording, because a reconciliation that only adds doubt is not doing its job:

- **Thymoquinone's CYP3A4/CYP2C9 microsomal inhibition.** The Bioavailability specialist carried this from June with **no retrievable primary PMID** (`[VERIFY]`). The Supplement **and** Food specialists **independently located the same primary paper — PMID 29989011** (*Saudi Pharm J* 2018, human liver microsomes): **CYP2C9 IC50 0.5 ± 0.4 µM, CYP3A4 25.2 ± 3.1 µM**, CYP1A2 26.5 µM, CYP2D6 > 500 µM. Verified live by this lead 2026-12-27. **`[VERIFY]` lifted to abstract-level sourced.** Note the magnitude: **CYP2C9 inhibition is ~50× more potent than CYP3A4** — thymoquinone's interaction profile is primarily a **CYP2C9** one, which is not what the Era-A files emphasised.
- **Piperine's human "+68%" fexofenadine effect.** Carried as `[VERIFY]` in Era A; **now verified** (PMID 27981349: AUC 3,403.7 → 5,724.7 ng·h/mL, n = 12).
- **Not resolved: berberine's "~1%" oral bioavailability.** No verified replacement source exists. It stays `[VERIFY]`, as briefed.

---

## 3. Food Sources (condensed)

Condensed from the Food specialist. **Servings below are culinary units, not intake targets**, and **no mg-per-serving composition figures are reproduced**: the Era-A table's composition numbers were uncited and were withheld rather than carried, which is the right call and is why this section looks thinner than June's.

| Compound | Best food source | Culinary unit | Preparation note (the load-bearing part) | Bioactive form |
|---|---|---|---|---|
| **Sulforaphane** | Broccoli sprouts; raw broccoli | Small sprout portions, chewed/chopped | **Preparation dominates everything else about this compound**: raw broccoli **37%** vs cooked **3.4%** bioavailability (18950181); myrosinase-free supplements gave dramatically lower metabolite exposure than fresh sprouts (21816223); gut-microbiome-dependent diversion to SFN-nitrile also varies between people (42564592). The Era-A "stand ~40 min before heating" figure is **not supported by any abstract read** → `[VERIFY]` | Sulforaphane ← glucoraphanin via plant myrosinase |
| **Shogaol / gingerol** | Dried or heated ginger (shogaols); fresh rhizome (gingerols) | Culinary spice / tea amounts | Shogaols are dehydration products of gingerols, so fresh, dried and cooked ginger differ in profile. **That heat/drying drives the conversion is Era-A text, uncited** → `[VERIFY]` | Glucuronide conjugates circulate; **free aglycone undetectable in human plasma** |
| **Omega-3 EPA/DHA** | Mackerel, sardines, salmon, herring, oysters | Oily-fish portions | Minimal heat. Re-esterified triglyceride > natural fish oil > ethyl ester for EPA+DHA uptake (72 volunteers, 20638827). ALA→EPA conversion ~5–10% — plant ALA is **not** a substitute | EPA/DHA incorporated into phospholipids |
| **Curcumin** | Turmeric rhizome/powder | Culinary spice amounts | Fat-soluble; oil co-cooking is traditional. **Piperine co-ingestion is not a neutral "absorption trick" — its mechanism is metabolic inhibition and it carries the documented interaction class in §6** | Curcuminoid mixture |
| **EGCG** | Brewed green tea, matcha | A cup of tea | **Brewed tea ≠ concentrated extract.** Hepatic adverse events cluster in catechin-rich **bolus** preparations, not brewed tea, and fasting raises exposure from them (43027674). The Era-A "70–80 °C, no milk" guidance is uncited → `[VERIFY]` | EGCG + glucuronide/sulfate/methylated metabolites |
| **Quercetin** | Capers, raw red onion, kale, apple skin | One apple with skin; garnish amounts | Glycosides need gut deglycosylation (15113710); heat/oxidation labile (uncited) | Glycosides → conjugated metabolites |
| **Selenium** | Brazil nuts, sardines, eggs | **1–2 Brazil nuts/day meets the adult RDA** | **UPPER-LIMIT FLAG.** Nut selenium content is highly variable, the UL sits only a few-fold above the RDA (RDA 55 µg / UL 400 µg/day are standard IOM values, **not re-fetched this run** → `[VERIFY]`), and "more is better" is explicitly contradicted (19066370, 42581651). See also the GPX4 tension in §8 | Selenomethionine (nut) |
| **Zinc** | Oysters, beef, pumpkin seeds | Oysters as an occasional food | **UPPER-LIMIT FLAG.** A single oyster serving can exceed the daily RDA; chronic excess displaces copper and causes cytopenias — which **confounds the reading of chemotherapy myelosuppression**. UL 40 mg/day (IOM, not re-fetched → `[VERIFY]`). Phytate lowers plant-zinc absorption | Zn²⁺ |
| **Fisetin** | Strawberries (dominant); mango, apple skin, persimmon minor | A serving of strawberries | Stable to freeze/thaw (uncited) | Fisetin aglycone → geraldol |
| **Apigenin / luteolin** | Parsley, celery leaves, chamomile; thyme, green pepper | Herb/leaf amounts | Leaves > stalks (uncited) | Flavone glycosides → aglycone |
| **Genistein** | Soy foods | Standard soy portions | Fermentation shifts glycoside → aglycone (uncited). **ERβ estrogenic activity is a separate real mechanism**, not a side note | Genistin / genistein |
| **Lycopene** | Cooked/processed tomato, watermelon | Tomato-paste/sauce amounts | Heat **and** fat *increase* absorption (cis-isomerisation) | cis-/all-trans-lycopene |
| **Kaempferol** | Capers, kale, leeks, dill | Greens | Leaches into cooking water (uncited) | Glycosides |
| **Thymoquinone** | *Nigella sativa* seeds | Culinary seed use only | **Cold-pressed seed oil is a concentrated extract, not a culinary portion** — the two should not be discussed as one exposure | Thymoquinone / TQ-H₂ |
| **β-carotene** | Carrots, sweet potato, leafy greens | Whole-food portions | Fat co-ingestion raises absorption. **The ATBC/CARET harm signal is for isolated supplements in smokers and asbestos-exposed workers (8127329, 8602180), not for whole foods** — the distinction is the whole point and must travel with the entry | β-carotene → retinol via BCMO1 |
| **Berberine** | **No realistic food source** | — | Botanical/supplement only; trace in barberry | Isoquinoline alkaloid |

**What the food track establishes, in one line.** Two compounds have a *food-achievable* exposure argument that survives scrutiny — **sulforaphane, conditionally on myrosinase activity**, and **omega-3, whose mechanism has no concentration threshold at all**. Every other entry is a cell-line mechanism with a two-to-four-order-of-magnitude exposure gap, and the single genuinely new candidate (shogaol) is the starkest example: **the best evidence tier in the whole dietary track sits on the compound with the weakest exposure argument in it.**

**Negative result worth keeping.** The Food specialist's window sweep covered **2,641 unique records** and found **0** mentioning BRD4 or bromodomain in title/abstract, and **0** mentioning ifosfamide. That is a statement about those query pools, not about the literature — but combined with the fact that *none* of the three specialists could retrieve a primary source for "curcumin disrupts BRD4–chromatin" or "EGCG binds BRD4 BD1", **V1's Layer-B dietary rationale currently has no traceable primary citation at all.**

---

## 4. Compound Pharmacology Notes (literature level; NOT a supplement protocol)

Condensed from the Supplement specialist. **This is published pharmacology at disease level.** It is not a supplement protocol, there is no dose column, and no compound is labelled helping, neutral or harmful for anyone. Where a trial dose is load-bearing it appears below **in prose, as what that trial administered**.

### 4.1 The headline: most of this track did not change, and that is the finding

For eleven of sixteen compounds the honest result is **"no change since 2026-06-14"** — no new human interaction study, no new sarcoma-efficacy study. What is genuinely new is almost entirely **safety and interaction pharmacology plus null trials**, which is a meaningful pattern in itself: the 2026 literature on this compound set is accumulating *constraints*, not *support*.

### 4.2 New clinical results since June — four of the five are null or negative

- **SOLARIS (Alliance A021703), JAMA 2026, PMID 42545685** — double-blind phase 3, **n = 455** untreated metastatic colorectal cancer on chemotherapy + bevacizumab, high-dose vitamin D3 vs standard: median PFS **11.8 vs 10.3 months (1-sided P = .25)**, ORR 51% vs 44% (P = .12), OS **25.6 vs 27.0 months**. **Null.** *What the trial administered:* 8,000 IU/day for 14 days of loading then 4,000 IU/day, versus 400 IU/day. Together with VITAL's null cancer-incidence endpoint (30415629) and an in-vitro paper in which **1,25D3 produced no significant viability change in the Ewing line RD-ES** (42598195), the vitamin D3 line in V1 now has a null phase 3, a null prevention trial, and a null round-cell-family cell result.
- **SELECT long-term follow-up 2026, PMID 42581651** — signals of higher risk of Hodgkin lymphoma, multiple myeloma and ALS in the selenium arms, **"based on few cases"**. Post-hoc, hypothesis-level, and explicitly not a result to quote as established harm — but it moves selenium in the same direction as everything else about it.
- **Selenium toxicity-prevention SR/meta-analysis 2026, PMID 42909097** — primary analysis **inconclusive** (RR 0.89, 95% CI 0.50–1.56; 188 patients; **very low certainty**); 8 of 17 groups at high risk of bias.
- **`NCT03508726`** — single-arm phase Ib/II of **IV ascorbate plus preoperative radiation** in resectable high-grade soft-tissue sarcoma, **COMPLETED with results posted** (last update 2026-06-18). Phase Ib n = 6, **0 DLTs**; phase II n = 19. **Pathologic necrosis ≥ 95% in 3 of 25 overall (2/6 and 1/19)**; ORR 0 and 2; 2-year EFS 100% (n = 6) / 46% (n = 19). **This is radiation, not chemotherapy; there is no control arm; and the registry arm label reads "75 mg IV", which is internally inconsistent with an IV-pharmacologic design → `[VERIFY]`, and the dose was not used.** It is the closest thing V1 has to a sarcoma-specific clinical datapoint for any compound in this track, and it is a single-arm n = 25.
- **Green tea extract × pazopanib, *Clin Pharmacol Ther* 2026, PMID 43009441** — in 14 healthy participants, green tea extract **lowered** pazopanib Cmax (GMR 0.44, 90% CI 0.30–0.64) and AUC₀₋∞ (GMR 0.57, 0.44–0.74). Pazopanib is not in the VDC/IE backbone, and the mechanism is not stated in the abstract. **It matters anyway, for one reason:** it is a clean human demonstration that a polyphenol preparation can **cut** an anticancer drug's exposure by roughly half. The V1 track has spent five runs reasoning about polyphenols *raising* drug exposure; this is the direction nobody modelled.

### 4.3 Three documented-harm items that are new or newly sourced

- ***Nigella sativa* bleeding case, 2026, PMID 42682876** — subcutaneous haematoma with **thrombocytopenia (52 × 10³/µL)** in a patient on *N. sativa* oil (escalated to 2,000 mg/day) during FOLFOX + cetuximab with dual antiplatelet therapy; **Naranjo 4 = "possible"**, multiple confounders, resolved on interruption. Case report. **A platelet/bleeding flag is the relevant class concern for any myelosuppressive regimen**, and it is a different axis from the CYP one.
- **Ginger-family bleeding mechanism, PMID 41512386** — 10-gingerol and 6-paradol inhibit **vitamin K epoxide reductase** and prolonged prothrombin/bleeding time in mice (Preclinical-Animal). This lands on the same axis as the item above and on the **new #1-ranked candidate's own plant**, which is worth stating plainly: shogaol arrives with a bleeding-mechanism sibling.
- **Turmeric/curcuminoid DILI** — a 2026 comprehensive review of rare hepatotoxicity (42364655) plus 2025–2026 case reports, several specifically involving **turmeric + black-pepper** products.

### 4.4 Established harm and null trials this vector must not soften

| Item | What was actually shown | Tier / the limit that travels with it |
|---|---|---|
| **ATBC** (8127329; 29889248) | β-carotene **increased** lung-cancer incidence in 29,133 male smokers, confirmed irrespective of tar/nicotine (HR ~1.2–1.3) | Clinical-Trial; **smokers, not a sarcoma population** |
| **CARET** (8602180) | β-carotene + retinol: lung cancer RR **1.28 (1.04–1.57)**, all-cause death RR **1.17 (1.03–1.33)**; stopped 21 months early | Clinical-Trial; smokers/asbestos-exposed |
| **SELECT** (19066370; 21990298) | Selenium null, stopped for futility and adverse concerns; the **vitamin E arm increased prostate-cancer risk** | Clinical-Trial |
| **Selenium, Cochrane 2018** (29376219) | Any-cancer RR **1.01 (0.93–1.10)**, **high certainty** — no preventive effect | Systematic review |
| **Bairati 2005** (15812073) | During radiotherapy for head-and-neck cancer, the abstract's **HR 2.88 (1.56–5.31) for second primaries is the α-tocopherol-vs-placebo comparison**, and it reversed after supplementation stopped (HR 0.41, 0.16–1.03). The β-carotene arm was discontinued after 156 patients "because of ethical concerns" | Clinical-Trial. **The specialist did not extract a β-carotene-specific estimate — do not attribute the 2.88 to β-carotene** |
| **Vitamin C vs cytotoxics** (18829561; 41974524) | Pretreatment with dehydroascorbate attenuated cytotoxicity of **doxorubicin, cisplatin, vincristine, methotrexate and imatinib** in K562/RL lines, and **"vitamin C given before doxorubicin led to a substantial reduction of therapeutic efficacy" in a lymphoma xenograft**. The authors found only *modest* ROS effects and attributed it to **preserved mitochondrial membrane potential**. 2026 murine sarcoma-180: low-dose ascorbate reduced the effect of cisplatin and 5-FU | Preclinical-Cell + Preclinical-Animal, haematopoietic models. **Three of the five attenuated drugs are in the VDC/IE backbone.** Note the mechanism is *not* simple ROS scavenging |
| **NAC / vitamin E → progression and metastasis** (24477002; 26446958; 26466563; 31257023; 42265088) | Antioxidants accelerated lung-tumour progression in B-RAF/K-RAS mice via the **ROS–p53 axis** (abolished when p53 was inactivated); NAC increased lymph-node metastasis in melanoma mice; Nrf2→BACH1 stabilisation promotes metastasis | Preclinical-Animal; lung/melanoma/HCC, **not sarcoma**. V2 owns this axis |
| **EGCG hepatotoxicity** (26051348; 32625874) | Minnesota Green Tea Trial, n = 1,075, **ALT elevation 6.7% vs 0.7% (P < 0.001)**; EFSA 2018 found evidence of liver injury with high-dose supplement-type catechin intake. *What the trial administered:* 843 mg EGCG/day for one year | Clinical-Trial |
| **EGCG neutralises bortezomib** (19190249) | EGCG and other 1,2-benzenediol polyphenols **block bortezomib by direct chemical reaction with its boronic acid**, in vitro and in vivo | Preclinical; **different drug class — no VDC/IE equivalent retrieved.** Kept because it is the cleanest proof that a polyphenol can nullify a cytotoxic by **chemistry**, not by ROS or CYP |
| **PIFAs / fish oil** (21907927; 26181186) | Platinum-induced fatty acid 16:4(n-3) induces broad chemo-resistance in mice; fish oils contain it, fish-oil intake raised plasma 16:4(n-3) in volunteers, and **fish oil neutralised cisplatin activity in mice** | Preclinical-Animal + volunteer PK. **VDC/IE contains no platinum**; applicability to non-platinum regimens is **not established** |
| **Human antioxidant-during-chemo data are discordant** | **SWOG S0221** (31855498, n = 1,134 on cyclophosphamide/doxorubicin/paclitaxel): any antioxidant adjusted HR for recurrence **1.41, 95% CI 0.98–2.04, P = .06 — NOT statistically significant**. **Shanghai** (21177425, n = 4,877): antioxidant users HR recurrence **0.78 (0.63–0.95)** — the opposite direction. **LACE** (21953120): vitamin C/E ↓ recurrence, carotenoids ↑ death (HR 2.07) | **Dietary-Observational**, self-reported, confounded. **No RCT with an efficacy endpoint was retrieved** |

> **The honest net statement, which is neither of the two slogans.** The *mechanistic* antagonism argument (mitochondrial-potential preservation, ROS–p53) is **real in preclinical systems**. The *human* record is **discordant and observational** — one cohort leans toward harm without reaching significance, two lean toward benefit. So **"antioxidants are proven to antagonise anthracyclines" is not supported, and neither is "antioxidants are proven safe during chemotherapy."** Published oncology guidance is cautionary (**18505970**, JNCI 2008: supplemental antioxidants during chemotherapy/radiotherapy "should be discouraged because of the possibility of tumour protection"). That is a statement about the literature. It is not a statement about anyone's supplement use, and applying it to a person's actual regimen is out of scope and belongs with their treating oncologist and hospital pharmacist.

**A research-assist failure worth recording, because it is exactly what the ADR-0024 boundary exists for.** The `entail` model returned *entailment* for the claim "antioxidant supplement use during chemotherapy was associated with a **statistically significant** increase in recurrence" against the S0221 abstract. The abstract reports **P = .06 — not significant.** The specialist caught it by **re-reading the abstract** and rewrote the claim. A score is reading order; it is not a verification, and it cleared no `[VERIFY]` anywhere in this run.

### 4.5 Two items that look adjacent but are **not** dietary or supplement candidates

- **Minnelide / triptolide (PMID 42302177, *J Clin Invest* 2026)** — Minnelide, a water-soluble **prodrug of triptolide** from *Tripterygium wilfordii*, inhibits RNA polymerase II via XPB/ERCC3 and is **selective for CIC::DUX4 sarcoma cells in a dual-recombinase genetically engineered mouse model and in human xenografts**. **IT IS NOT A DIETARY OR SUPPLEMENT CANDIDATE.** Triptolide is a potent global Pol II transcription inhibitor with serious documented toxicity; the tested agent is a **synthetic parenteral prodrug in mice**, not a botanical intake. The Supplement specialist flags honestly that it did **not** independently verify the toxicity record (`[VERIFY]`) and that the paper's own abstract states Minnelide "has already been demonstrated to be safe in clinical trials" — **those two statements are in tension and any clinician-facing text must resolve them rather than pick one.** **Any mention of *Tripterygium*, thunder god vine or triptolide in any downstream file must carry this warning.**
- **Tagtociclib (CDK2) + CDK9 co-targeting (PMID 42972022, *Commun Med* 2026)** — see §7; it is a clinical/experimental-track entry. It does **not** make any dietary CDK modulator (fisetin, genistein, luteolin) a substitute: none of them has CDK2- or CDK9-specific evidence.

---

## 5. Bioavailability Notes — the concentration-mismatch spine

**This is V1's characteristic failure mode and it is where the vector loses most of its candidates.** A 10 µM cell-line effect is not an achievable dietary plasma level, and for most of this compound set the gap is two to four orders of magnitude. Every row below is from the Bioavailability specialist's live-verified table; **no cell-active figure in it comes from a CIC-DUX4 or any sarcoma line**, so the Directness of every row is **P4 (pathway-only) at best**.

| Compound (V1 layer) | Cell-active (source) | Achievable human, route | **Fold mismatch** | Tier at achievable exposure |
|---|---|---|---|---|
| **Curcumin** (B) | "~µM"; the Era-A 5–20 µM is **unsourced** `[VERIFY]` | Oral, **unconjugated**: < 2 nM typical; 6.7–38 nM best formulation (PMID 40487425) | **~130× (best case) – 10,000× (typical)** on the free species | Preclinical-Cell; **Theoretical at achievable exposure** |
| **EGCG** (B) | 63.5 µM / 81.5 µM (ME180, SiHa; PMID 40976903); Era-A 10–50 µM **unsourced** | Brewed tea Cmax 77.9 ng/mL ≈ **0.17 µM total** (PMID 12376503) | **~370–480×** | Preclinical-Cell |
| **Quercetin** (A/B) | Met IC50 12 µM, Akt IC50 2.5 µM (PMID 19244381); 28.7 µM (PMID 39760839) | Oral: **only glucuronides, no free aglycone detectable** (PMID 11361045) | **Not expressible** — free species below detection | Preclinical-Cell |
| **Sulforaphane** (B, HDAC) | 10–30 µM (PMID 39071758) | Conversion is the variable: sprout beverage ~70% vs glucoraphanin ~5% (PMID 21372038); raw 37% vs cooked 3.4% (PMID 18950181). **Plasma µM not retrieved** | **Not computed** — the Era-A "0.5–2 µM ⇒ 3–10×" rested on defective PMID 21593198 → `[VERIFY]` | Preclinical-Cell; **conditionally** the best ratio in the track if the plasma figure is ever re-established |
| **Resveratrol** | ≥ 5 µM for in-vitro chemopreventive effects (PMID 17548692) | Parent **2.4 µM** peak at highest single dose; conjugates 3–8× higher (PMID 17548692) | **~2×** — the **most favourable ratio in the whole track**, but it is a peak after a large acute dose with 77% urinary clearance inside 4 h | Clinical-Trial (PK) / Preclinical-Cell (effect) |
| **Apigenin / luteolin** (B/C) | Apigenin IC50 70.1–84.1 µM (PMID 42278191) | Cmax 127 ± 81 nmol/L after a parsley bolus (PMID 16407641) | **~340–660×** | Preclinical-Cell |
| **Thymoquinone** (A/B) | IC50 1.38–4.8 µM to 23.4–69.5 µM — a **50-fold spread across lines** (PMIDs 43141849, 42327874, 39004062) | Serum **not detectable**, n = 2; **but the method's reliable range starts at 5–10 µg/mL ≈ 30–61 µM** (PMID 38003621) | **Indeterminate — and this is not a real zero** | **Theoretical at achievable exposure** |
| **Ascorbate** — three different interventions | Pro-oxidant H₂O₂ effect ~mM (the "≥ 1 mM" is **unsourced** `[VERIFY]`) | Oral 1.25 g → 134.8 µM; max oral regimen predicted 220 µM; **IV 50 g predicted 13,400 µM** (PMID 15068981); liposomal adds only **+21–27%** (PMID 39237620) | Oral ceiling vs 1 mM **≥ 4.5×**; **IV ÷ oral ≈ 60–100×** (revised **down** from the Era-A 100–150×, which rested on an unverifiable 25–30 mM figure) | Mechanistic (oral) / Clinical-Trial (IV) |
| **Fisetin** (C) | DYRK1B **cell-free enzyme** IC50 1.2 µM (PMID 43005627) — not a cell-based V1 mechanism | **No human PK found** | **Not expressible** | Theoretical |
| **Omega-3 EPA/DHA** (A) | Membrane-compositional — **no plasma threshold applies**; the RAS-nanocluster/raft claim itself is `[no direct citation; inferred from general lipid-raft biology]` | Re-esterified TG 124%, FFA 91%, ethyl ester 73% vs fish oil (PMID 20638827) | **Not applicable** | Dietary-Observational + Mechanistic |
| **Berberine** (A) | 20 µM AMPK phosphorylation (Huh7; PMID 36079851) — *metabolic*, not oncologic | "~1%" oral bioavailability **`[VERIFY]`, no verified source** | **Not computed** | Preclinical-Cell |
| **Vitamin D3** | Calcitriol 50–200 nM (Saos-2; PMID 32955002) | 1,25(OH)₂D circulates at **picomolar** `[VERIFY — no source retrieved]` | If ~100 pM: **~500–2,000×** `[VERIFY]`; intracrine 25(OH)D conversion complicates the comparison | Mechanistic; **cancer-incidence endpoint null in VITAL (PMID 30415629)** |
| **Selenium** | Selenite IC50 2.7–11.3 µM; methylselenocysteine 79.5–322.6 µM (PMID 32656599) | Plasma ~1–1.5 µM `[VERIFY]` | Not computed; **chemical-form dependence > 10×** | Narrow window; **SELECT null/possible harm (PMID 19066370)** |
| **Genistein, lycopene, zinc** | Not extracted / no usable figure | Not retrieved | **Not computed** | — |
| **β-carotene** | No V1 mechanism threshold defined | Era-A plasma figures not re-verified `[VERIFY]` | **Not applicable** | **Harm signal: isolated supplementation raised lung-cancer incidence in smokers — ATBC 8127329, CARET 8602180** |

**Two structural caveats that sit over the whole table.**

1. **Metabolites, not parents, are what humans circulate.** Every V1 cell-line mechanism (BRD4 binding, ERK dampening, CDK4 suppression, HDAC inhibition) was generated with the **parent** compound. Humans circulate conjugates: curcumin glucuronide/sulfate in all subjects with free curcumin detectable in 1 of 12 (PMID 18559556); quercetin as glucuronides only (PMID 11361045); resveratrol conjugates 3–8× parent (PMID 17548692); EGCG as methylated and ring-fission metabolites (PMID 12376503). "Conjugate present" is not "mechanism absent" — but the burden of proof sits with whoever claims the conjugate hits the cited target, and for V1 nobody has discharged it.
2. **Assay floors are not zeros.** Thymoquinone's "no human exposure" statement is the clearest case: the only human serum study is **n = 2** with a method whose reliable range **starts at ~30–61 µM**, which sits *above* most of the cell-active range. A non-detect there excludes supra-30-µM exposure and says almost nothing about 1–10 µM. Likewise Shoba 1998's below-LOD control arm means "< ~100 nM", not "zero" — which is why the 2000% denominator is uninformative in both directions.

### 5.1 The Shoba 1998 caveat — reproduced verbatim (mandatory)

Reproduced by the Bioavailability specialist from `docs/05-attack-vectors.md` line 72 and **verified character-for-character** against that file after writing:

> **Curcumin + piperine**: The widely-cited "~2000% bioavailability increase" comes from Shoba et al., *Planta Medica* 1998 — a single-dose pharmacokinetic study, n=10 healthy volunteers, 2 g curcumin + 20 mg piperine. The curcumin-only control arm produced serum levels below the assay's limit of detection, so the "20×" number is computed against a near-zero baseline. The directional finding (piperine increases curcumin absorption) is real and reproduced; the **specific 2000% figure should not be cited as a universal multiplier**.

Primary record confirmed in live PubMed: Shoba G et al., *Planta Med* 1998;64:353–6, **PMID 9619120**.

**The caveat's own "reproduced" clause now needs qualifying — this is new this run.** The post-1998 independent human data do not reproduce a meaningful gain in the species that matters (free, unconjugated curcumin):

- **iScience 2025** (PMID 40487425), n = 9 crossover, three formulations ± piperine: unconjugated curcumin **< 2 nM in most arms including high-dose + piperine**; best formulation 6.7–38 nM; the authors state "**piperine addition provided no benefit**".
- **Front Nutr 2023** (PMID 38099182), n = 47 people on their own supplements: curcuminoids 1.0–18.6 ng/mL, ~1000-fold below an expected effective level; **piperine-containing products did not give higher concentrations**.
- **Cuomo 2011** (PMID **21413691**, the corrected identifier): phospholipid formulation ~29× total curcuminoids but **only phase-2 metabolites detectable**, and the major circulating curcuminoid became demethoxycurcumin, not curcumin.
- **Resveratrol ± piperine** pilot RCT, n = 24 (PMID 32868637): Cmax 18.5 / 29 / 16 ng/mL at 0 / 5 / 25 mg piperine — **no significant dose relationship**.
- A **Cureus 2025** n = 14 three-arm study (PMID 41426786) shows Cmax 10.9 vs 663.6 ng/mL between a 1% and a 10% piperine curcuminoid product — i.e. the **formulation/dose-form dominates**, in sponsor-developed comparators with n = 4–5 arms (low weight).

Net: the *direction* (piperine can raise exposure of some co-ingested compounds) is established for several **drugs** (§6). For **curcumin specifically**, the sign of the effect on free curcumin is itself uncertain on current independent data. **This matters for the whole vector**: if piperine adds no curcumin benefit, there is no PK benefit to trade against the interaction liability in §6 — the June framing that "PK benefit and interaction risk are inseparable" is weakened in exactly that direction.

---

## 6. Standard-of-care interaction map (literature level; `sarcoma-chemo-interactions`)

**Framing, binding.** Everything in this section is **published pharmacology about a disease phenotype's standard backbone**. None of it is applied to any person's medication list, and none of it is an instruction to start, stop, delay, substitute or sequence anything. **A question about a regimen someone is actually taking requires the full medication list, renal and hepatic function, the current cycle and its timing, and the authority to act — the treating oncologist and hospital pharmacist hold all four, and routing the question to them is the correct answer.**

**Sources checked:** PubMed via `scripts/pubmed_fetch.py` (live 2026-12-26 by the specialists, spot-re-verified 2026-12-27 by this lead), ClinicalTrials.gov API v2, openFDA. **Sources NOT searched (ADR-0026):** EMBASE, Web of Science, Scopus, Cochrane, DrugBank, PubChem, PharmGKB, the Flockhart/Indiana table, Natural Medicines, FDA/EMA product labels beyond the openFDA queries named, EU CTIS, PMDA. **So every "none found" below means "none found in the sources named", never "no interaction exists."**

### 6.1 The priority interaction: piperine at CYP3A4 / P-gp against the VDC/IE prodrugs

**Why it is the priority.** Piperine is the only compound in the V1 set that is (i) routinely co-formulated with a V1 candidate, (ii) a demonstrated inhibitor of both axes the backbone runs through, and (iii) in a position to act on **prodrug activation**, where the direction of harm is loss of active drug rather than excess toxicity — the less intuitive direction and the one a patient-facing supplement label would never mention.

**In-vitro potency, with the estimator caution attached (ADR-0030):**

| Parameter | Value | System | PMID |
|---|---|---|---|
| P-gp inhibition (digoxin transport) | IC50 **15.5 µM** | Caco-2 | 12130727 |
| P-gp inhibition (cyclosporine transport) | IC50 **74.1 µM** | Caco-2 | 12130727 |
| CYP3A4 inhibition (verapamil metabolites) | Ki **36–77 µM**, mixed | Human liver microsomes | 12130727 |
| CYP3A inhibition | IC50 **5.5 µM**, Ki 5.4 µM, non-competitive; other CYPs IC50 > 29 µM | HLM / recombinant | **18480186** |
| CYP3A4 inhibition | IC50 **2.12 µM** (curcumin 11.9 µM) | Recombinant CYP3A4 | 27821437 |
| CYP3A mechanism-based inactivation | K_I **30.7 µM**, k_inact 0.041 min⁻¹ | HLM | 31748224 |
| **CYP3A4 vs CYP3A5 selectivity** | inhibition **~5–7× stronger for CYP3A4 than CYP3A5** | Recombinant | 18480186; 36043771 |

> **Do not average these.** CYP3A4 potency for piperine spans **2.1–77 µM** across five assays — a ~36-fold spread arising from different substrates, enzyme sources and statistics (IC50 vs Ki vs K_I). **These are not the same quantity**, and the spread is not evidence of irreproducibility.

**The human evidence, and the discordance the two specialists independently reported — now reconciled.** This is the single most useful thing this reconciliation produces, because the two specialists reached opposite emphases from non-overlapping study sets:

| Probe | Result | n | PMID | Reported by |
|---|---|---|---|---|
| **Fexofenadine** (P-gp), piperine 20 mg/day × **10 days** | AUC 3,403.7 → 5,724.7 ng·h/mL (**+68%**), Cmax 406.9 → 767 ng/mL, CL/F 35.4 → 20.7 L/h | 12 | **27981349** | **Both** (the one point of full agreement) |
| **Carbamazepine** (CYP3A4), same 10-day regimen | **Cmax +68.7%, AUC +47.9%, t½ +43.2%**; CBZ-epoxide/CBZ ratio down | 12 | **27776366** | Supplement only |
| **Nevirapine** (CYP3A4) | AUC∞ **+~170%**, Cmax **+~120%** | 8 | 17963429 | Supplement only |
| **Phenytoin**, steady state in epilepsy patients | raised | — | 16767797 | Supplement only |
| **Midazolam** (CYP3A), piperine × **3 days** | clearance **~9% lower**; 3 samples, one-compartment fit, implausibly small SDs | 20 | 24398010 | Bioavailability only |
| **Midazolam + flurbiprofen + paracetamol**, **curcuminoid/piperine co-formulation over 2 days** | **No meaningful change** in Cmax, AUC, clearance, half-life or metabolites of **any** probe | 8 (6-way crossover) | **22725836** | Bioavailability only |
| **Tamoxifen** (a prodrug) + curcumin ± piperine, in patients | Endoxifen AUC₀₋₂₄ **−7.7%** (P = 0.07) with curcumin, **−12.4%** (P = 0.02) with curcumin + piperine | patients | 30909366 | Bioavailability only |

**The reconciliation.** The Bioavailability specialist read the null (22725836) as a dose-response paradox — *"the null study used the largest piperine exposure"* (4 g curcuminoids with 24 mg piperine) — and concluded the CYP3A effect at supplement exposure is probably modest. The Supplement specialist, from studies the other did not retrieve, found **two substantial positive human CYP3A4-substrate results** (+47.9% carbamazepine AUC; +~170% nevirapine AUC). Put side by side, **the discriminating variable is not the amount of piperine — it is the duration of exposure and the probe**:

- every **positive CYP3A4-substrate** result used **piperine alone, 20 mg/day, repeated for 10 days**;
- the **null** used a **curcuminoid co-formulation over four doses across two days**, and the ~9% result used **3 days**.

**That dissolves the paradox the Bioavailability specialist flagged.** The honest synthesis is: *repeated piperine dosing over ~10 days produces measurable increases in human exposure to CYP3A4 and P-gp substrates (+48% to +170% in the studies retrieved); short co-formulated exposure does not. Neither design has ever been run with a backbone chemotherapy agent.*

**And a third direction that neither framing anticipated: induction.** Both specialists independently surfaced the opposing mechanism — piperine **activates human PXR and induces CYP3A4 and MDR1** in hepatocytes, intestinal cells and mice (23707768), and 2-week piperine pretreatment **induced intestinal P-gp and *lowered* oral diltiazem exposure by 36–48%** in rats (22927137). Two agents converging on this from different papers is why it belongs in the summary. **Net direction is therefore exposure-duration-contingent and the sign may flip beyond the ~10-day window that is all the human data cover.** This is Forward Hypothesis 2.

### 6.2 Backbone agent by agent — direction of effect, and the human ceiling

**Route matters and is stated.** The standard Ewing-family VDC/IE regimens give vincristine, doxorubicin, cyclophosphamide, ifosfamide and etoposide **intravenously** `[VERIFY against the specific protocol; oral-etoposide schedules exist]`. Intestinal CYP3A/P-gp inhibition mainly changes **oral** drugs' first pass; for IV drugs only hepatic, renal and biliary handling is available to a systemic inhibitor — and whether supplement-level exposure reaches the relevant hepatic concentration is the unresolved question.

| Backbone agent | What inhibition would do | Best **human** anchor (the ceiling) | Piperine/curcumin human data | Net direction |
|---|---|---|---|---|
| **Ifosfamide** (prodrug) | Hits **both** limbs: CYP3A4/3A5 + CYP2B6 activation (4-hydroxylation) **and** CYP3A4-dominant N-dechloroethylation to neurotoxic chloroacetaldehyde (~70%, range 40–90%; CYP2B6 supplies 10–70%) | **Ketoconazole**, randomized 2-way crossover, **16 patients** on ifosfamide 3 g/m²/24 h: **reduced the fraction metabolised to and exposure of 4-hydroxyifosfamide, with the dechloroethylated metabolites unaffected**; **rifampin** raised clearance ~102% and shifted metabolism *toward* dechloroethylation without rescuing activation. Authors: neither modulation offers benefit (**11503007**). **Aprepitant** (moderate inhibitor): no significant PK change in 10 PK-evaluable of 108 sarcoma patients (30607545) and none in a 42-patient population-PK study (36882147 — though **4-hydroxy-IFO and chloroacetaldehyde were not measured**) | **None found** | **Potent CYP3A inhibition reduced activation without reducing the toxic branch** — i.e. the measured direction is *less active drug*, not the intuitive "more neurotoxicity". Magnitude at supplement exposure **unestablished** |
| **Cyclophosphamide** (prodrug) | 4-hydroxylation is **CYP2B6-principal** in humans (`[VERIFY primary]`); N-dechloroethylation is **≥ 95% CYP3A4** (10692561) | Voriconazole (a CYP2B6 inhibitor) reduced active-metabolite formation in mice and suppressed leukopenia/alopecia by ~50% with higher parent concentrations; JADER/FAERS disproportionality showed reduced reporting of neutropenia, haemorrhagic cystitis and alopecia with azoles (33992954) — **hypothesis-generating, not a trial** | **None found.** Piperine is **CYP3A-selective in vitro** (other CYPs IC50 > 29 µM), so a *direct piperine* effect on CYP2B6 activation is **not supported**; the **curcuminoid extract's** CYP2B6 and CYP2C19 inhibition (Ki 7.8 µM for 2C19; 18480186) is the in-vitro concern instead | Piperine: weak reason to expect an activation effect. Curcuminoids: an in-vitro reason, no human data |
| **Vincristine** (substrate) | Clearance via CYP3A4 **and CYP3A5 — and CYP3A5 has 9–14× higher intrinsic clearance** (16679390); P-gp substrate | CYP-inducing antiepileptics **raised vincristine clearance 63%** (n = 15; 10613614). Azole PBPK in children, **CYP3A5-stratified**: AUC ratios of **2.0–2.3× (isavuconazole), 5.0–5.2× (posaconazole), 1.4–1.5× (voriconazole) in CYP3A5 poor metabolizers** vs only **1.05–1.38% in extensive metabolizers** (42484904); posaconazole Ki 1.62/1.35 µM for CYP3A4/3A5 and P-gp IC50 7.72 µM (43006227) | **None found.** One 2025 **pediatric-ALL RCT** co-administered oral curcumin with weekly vincristine (n = 141) and reported **vincristine-induced peripheral neuropathy 39.4% vs 70.0% placebo, P < 0.001**, NCS/EMG-confirmed — but **vincristine PK was not measured**, it is single-region, and the full text was not read (40000988, `[VERIFY]`). A computational paper designs *piperine-inspired* P-gp inhibitors (32633857) — analogues in silico, not an interaction study | **Genotype-dependent.** Piperine's CYP3A4 > CYP3A5 selectivity predicts an effect mainly in CYP3A5 **non-expressers** — testable, untested (Forward Hypothesis 1) |
| **Etoposide** (substrate) | 3′-demethylation mainly CYP3A4 (9732391); catechol formation by CYP3A4 (Km 78 µM) and CYP3A5 (Km 14 µM); P-gp substrate; **also glucuronidated, and Shoba 1998 itself describes piperine as an inhibitor of hepatic and intestinal glucuronidation — a UGT axis exists and was NOT screened** | Ketoconazole raised **oral** etoposide AUC by a **median 20%** (n = 32; 17308893); **aprepitant did not change IV etoposide exposure** (GMR 1.03, 90% CI 0.96–1.10, n = 12; 37867292); cyclosporine cut clearance 71% in children (11986955) | **Rodent, oral-route only.** Oral curcumin raised *oral* etoposide bioavailability in rats and **had no effect on IV etoposide** (**21506134**); oral quercetin raised oral etoposide AUC 43–53% in rats and **not IV** (19414395); a **piperine analogue** (PA-1, *not piperine*) gave **2.32× oral** etoposide bioavailability in mice (21333639) | **Route is decisive. IV administration removes the intestinal first pass that explains the rodent effects** — and the rat IV arms show the effect vanishing. But the PA-1 paper also reports reduced *total plasma clearance* in perfusion, so a systemic component is **not excluded** |
| **Doxorubicin** (substrate) | P-gp substrate; hepatic reduction mainly by carbonyl/aldo-keto reductases (CBR1) with minor CYP3A (`[VERIFY primary]`); **plus a ROS-generating component that is a separate axis** | **Valspodar** (potent P-gp inhibitor) cut clearance from 49.0 to 24.3 L/h/m² (n = 31; 11223552) and in a phase III with VAD **required dose reductions of vincristine and doxorubicin, with grade ≥ 3 toxicity 89% vs 58% and no outcome benefit** (16419071). A retrospective cohort of 171 AC-treated patients found no excess toxicity with moderate/strong CYP3A4 inhibitors (n = 15) but more dose reductions with CYP2D6 inhibitors (38196322) | **None in humans.** Intraperitoneal piperine in mice left plasma doxorubicin unchanged but **raised liver and kidney tissue-to-plasma partitioning** (29414892) | **The piperine signal that exists is in tissue distribution, not plasma** — which is the readout nobody measures clinically. The valspodar programme is the class-level ceiling and shows what potent P-gp inhibition costs |

### 6.3 Per-compound screening lines (skill format)

```
Piperine — chemo screening:
  CYP3A4: INHIBITOR in vitro (IC50 2.1–77 µM, mechanism-based) AND human-confirmed for substrates
    (carbamazepine AUC +47.9%, nevirapine AUC +~170%, 10-day dosing); ALSO a PXR INDUCER of CYP3A4/MDR1
    (cell/mouse) — net is exposure-duration-contingent
  P-gp: INHIBITOR (Caco-2 IC50 15.5 µM; human fexofenadine AUC +68%); INDUCER on 2-week rat dosing
  CYP2B6: not a selective inhibitor in vitro (other CYPs IC50 > 29 µM)
  UGT/SULT: glucuronidation inhibition reported by Shoba 1998 — NOT SCREENED further
  ROS-axis: none documented
  Topo II: not screened
  Bleeding: not screened
  Backbone relevance: substrates vincristine/doxorubicin/etoposide (exposure ↑ direction);
    prodrugs ifosfamide/cyclophosphamide (activation ↓ direction). NO HUMAN STUDY WITH ANY OF THE FIVE.
  CITATION HAZARD: PMID 38910277, the obvious review on this exact topic, is WITHDRAWN
    (PubMed type "Retracted Publication", re-verified live 2026-12-27). NOT cited for any claim here.
  Citation: 12130727, 18480186, 27821437, 31748224, 36043771, 27981349, 27776366, 17963429, 16767797,
    22725836, 24398010, 23707768, 22927137, 9619120 | Sources checked: PubMed, openFDA

Curcumin / curcuminoids — chemo screening:
  CYP3A4: Ki ~11-12 µM in vitro; human net direction UNRESOLVED (no meaningful change in midazolam/
    flurbiprofen/paracetamol, n=8, 22725836; PBPK predicts <1.5-fold for other substrates, 33733472).
    The Era-A "oral curcumin activates hepatic CYP3A4 ex vivo" claim COULD NOT BE SOURCED — treat as
    unsupported, not as an open contradiction.
  CYP2B6 / CYP2C9 / CYP2C19 / UGT / SULT: inhibited in vitro by curcuminoid extract (18480186;
    Ki 7.8 µM for CYP2C19) — the distinct concern for the PRODRUGS
  P-gp: modulated in cells (15476675); rat oral-etoposide effect, no IV effect (21506134)
  ROS-axis: antioxidant in cell assays; no human antagonism signal retrieved. The one doxorubicin-regimen
    RCT found (39223927, n=46) reported preserved LVEF, i.e. CARDIOPROTECTION — efficacy was not its endpoint
  Topo II: UNSOURCED — the Era-A citation was defective and its replacement does not make the claim (§1.1a).
    Treat as RETRACTED, not corrected.
  Bleeding / hepatic: DILI case reports 2025–2026, several with turmeric + black pepper (42364655)
  Human prodrug precedent: tamoxifen endoxifen AUC -7.7% (curcumin) / -12.4% (curcumin+piperine), in patients
    (30909366) — DECREASED active metabolite, attributed by the authors to phase-II effects, not demonstrated
    CYP3A inhibition
  Citation: as listed | Sources checked: PubMed, openFDA, ClinicalTrials.gov

EGCG / green tea — chemo screening:
  Transporter/absorption: HUMAN — green tea extract LOWERED pazopanib Cmax (GMR 0.44) and AUC (GMR 0.57),
    n=14 (43009441). Mechanism not stated in the abstract. Direction is REDUCED drug exposure.
  CYP3A4/P-gp vs the five backbone agents: not established; docking-level 2026 only (43016103)
  Topo II: cell-free poison activity reported, unquantified here — FLAG AND STOP, do not extrapolate to
    etoposide/doxorubicin combination
  ROS-axis: antioxidant class concern at supplement level
  Hepatic: ALT elevation 6.7% vs 0.7% at 843 mg/day x 1 year (26051348); EFSA 2018 (32625874);
    HLA-B*35:01-associated idiosyncratic injury; fasting raises exposure from bolus extracts (43027674)
  Precedent: direct chemical neutralisation of bortezomib by 1,2-benzenediol polyphenols (19190249) —
    different drug class, no VDC/IE equivalent retrieved
  Citation: as listed | Sources checked: PubMed

Thymoquinone / N. sativa — chemo screening:
  CYP2C9: POTENT inhibitor, IC50 0.5 +/- 0.4 uM (human liver microsomes, 29989011) — the primary concern
  CYP3A4: inhibitor, IC50 25.2 +/- 3.1 uM (same source) — ~50x weaker than its CYP2C9 effect
  CYP1A2 26.5 uM; CYP2D6 > 500 uM. CYP2C8: inhibited in HLM, raised repaglinide exposure in rats (42555833)
  P-gp: CONFLICTING statements in the sources searched — NOT RESOLVED
  ROS-axis: both pro- and antioxidant reports; not screened in depth
  Bleeding: haematoma + thrombocytopenia (52x10^3/uL) case on N. sativa oil during FOLFOX + dual
    antiplatelet therapy, Naranjo 4 = "possible" (42682876)
  Backbone relevance (theoretical): CYP3A/2C inhibition could reduce prodrug activation of
    cyclophosphamide/ifosfamide; human hepatic exposure is UNESTABLISHED (urine detection only, 42744850)
  Citation: as listed | Sources checked: PubMed, ClinicalTrials.gov

Quercetin — chemo screening:
  CYP3A4: human direction is OPPOSITE to the in-vitro prediction — midazolam AUC GMR 0.82 (0.61-1.10)
    after a week of repeated intake, i.e. an INDUCTION-direction trend (25988261)
  P-gp: talinolol AUC FELL rather than rose (24472704); rat oral etoposide AUC +43-53%, no IV effect (19414395);
    SR finds clinically significant human interactions only for a few substrates, mainly CYP2C9/CYP2E1/P-gp (42827146)
  ROS-axis / CYP2B6: not screened
  Renal: IV quercetin was dose-limited by nephrotoxicity in phase I (9816216) — a different route from diet
  Citation: as listed | Sources checked: PubMed
  >> This entry is the single best caution in the file: a well-documented in-vitro CYP3A4/P-gp inhibitor
     that did NOT behave as one in humans. It should be read against every other polyphenol line here.

Ginger (gingerol/shogaol/paradol) — chemo screening:
  Bleeding: 10-gingerol and 6-paradol INHIBIT VITAMIN K EPOXIDE REDUCTASE and prolonged prothrombin/bleeding
    time in mice (41512386) — directly relevant to any thrombocytopenic or perioperative setting
  CYP3A4/P-gp: ginger-specific query returned no usable abstract -> not established
  ROS-axis: shogaol's own mechanism is PRO-oxidant in tumour cells (lipid ROS, Fe2+ up; 42303003) — the
    opposite of the antioxidant-interference concern. Whether that ADDS TO or INTERFERES WITH the oxidative
    components of doxorubicin/ifosfamide is UNSTUDIED. FLAG AND STOP.
  Citation: as listed | Sources checked: PubMed

Ascorbate — chemo screening:
  ROS-axis: THE documented concern. Dehydroascorbate pretreatment attenuated cytotoxicity of doxorubicin,
    vincristine, cisplatin, methotrexate and imatinib in cell lines, and reduced doxorubicin efficacy in a
    lymphoma xenograft; mechanism attributed to PRESERVED MITOCHONDRIAL MEMBRANE POTENTIAL, not simple ROS
    scavenging (18829561). 2026 murine sarcoma-180: reduced cisplatin/5-FU effect (41974524)
  Oral vs liposomal vs IV are THREE DIFFERENT INTERVENTIONS and only IV reaches the pro-oxidant regime
  CYP/P-gp: not screened. Renal/G6PD screening is standard in the IV trial literature
  Guidance: supplemental antioxidants during chemo/RT "should be discouraged because of the possibility of
    tumor protection" (18505970, JNCI review)
  Citation: as listed | Sources checked: PubMed, openFDA, ClinicalTrials.gov

Selenium — chemo screening:
  ROS-axis: selenoproteins (GPX, TrxR) ARE the endogenous antioxidant machinery — supplement-level concern
    against doxorubicin/ifosfamide is Mechanistic
  CYP/P-gp: none documented at RDA-UL range (carried from Era A, NOT re-verified this run)
  Documented harm: SELECT null + stopped for adverse concerns (19066370); 2026 long-term signals (42581651);
    Cochrane no preventive effect (29376219); narrow RDA-to-UL window
  DISEASE-SPECIFIC: GPX4 is a selenoprotein and Ewing lines are selectively dependent on selenium-metabolism
    genes and GPX4 (42865994) — see the Forward Hypothesis in §9. EWING / P1, not CIC-DUX4.
  Citation: as listed | Sources checked: PubMed

Sulforaphane — chemo screening:
  Nrf2 / phase-II induction is the class mechanism; NO abstract tested it against any of the five backbone
    drugs -> ROS-axis and conjugation effects are THEORETICAL
    [no direct citation; mechanism inferred from Nrf2 biology]
  PXR: a 2026 in-vitro/in-vivo study reports sulforaphane INHIBITS pregnane X receptor (42939709,
    title-level) [VERIFY] — relevant to CYP3A induction biology and in the opposite direction to piperine
  CYP3A4/P-gp: NOT SCREENED beyond the PubMed queries named
  Citation: as listed | Sources checked: PubMed

Omega-3 EPA/DHA — chemo screening:
  Platinum-resistance signal: 16:4(n-3) (a platinum-induced fatty acid) is present in fish oils at 0.2-5.7 uM,
    fish-oil intake raised plasma 16:4(n-3) in volunteers, and fish oil neutralised cisplatin in mice
    (21907927; 26181186). VDC/IE CONTAINS NO PLATINUM and applicability to non-platinum regimens is NOT
    ESTABLISHED; no confirmatory human outcome study found
  Bleeding/antiplatelet: class concern around surgery — query returned nothing usable -> NOT ESTABLISHED
  CYP/P-gp: not screened
  Citation: as listed | Sources checked: PubMed

Berberine — chemo screening:
  CYP3A4: inhibition AND induction reported; quasi-irreversible CYP2D6/CYP2C9 inhibition (42653808, review)
  P-gp / OCT / MATE: modulation reported (42653808); rat digoxin/cyclosporine AUC rise via intestinal P-gp
    with no significant CYP3A change (19370549)
  Human: 0.3 g twice daily x 10 days with cyclosporine gave NO significant PK change in 6 men; a single
    0.3 g dose gave cyclosporine AUC +19.2% in a different group of 6 (16541194) — small, discordant
  ROS-axis: not screened | Citation: as listed | Sources checked: PubMed

beta-carotene — chemo screening:
  No VDC/IE interaction retrieved. The load-bearing content is the RANDOMIZED HARM RECORD in smokers and
    asbestos-exposed workers at SUPPLEMENT level (8127329 ATBC; 8602180 CARET), which does not transfer
    directly to a sarcoma population and does not apply to whole-food carotenoid intake
  Citation: as listed | Sources checked: PubMed

Vitamin D3 — chemo screening:
  CYP3A4: VDR activation INDUCES intestinal CYP3A4 (22985909), "generally not considered clinically
    significant" at supplemental doses — Mechanistic, low magnitude
  Renal/calcium: relevant alongside ifosfamide-class nephrotoxicity and electrolyte wasting — pharmacology only
  Citation: as listed | Sources checked: PubMed, openFDA

Zinc — chemo screening:
  CYP/P-gp: none documented at RDA-UL (carried from Era A, not re-verified)
  Haematologic: chronic excess displaces copper -> cytopenias, which CONFOUNDS the reading of chemotherapy
    myelosuppression | Citation: none retrieved | Sources checked: PubMed

Resveratrol, fisetin, apigenin/luteolin, genistein, kaempferol, lycopene, dietary nitrate — chemo screening:
  NOT SCREENED this run for CYP3A4 / P-gp / ROS-axis beyond the PubMed queries named in the specialist files.
  "No source found" is not "no interaction". Genistein's Topo-II-poison activity in cell-free assays is a
  standing FLAG AND STOP item against etoposide/doxorubicin and was not quantified here.
```

### 6.4 What this map can and cannot say

**It can say:** piperine inhibits CYP3A4 and P-gp in vitro at µM concentrations and raises human exposure to CYP3A4/P-gp substrates by 48–170% on repeated 10-day dosing; potent pharmaceutical inhibitors measurably change vincristine, etoposide, ifosfamide and doxorubicin exposure; the direction for the **prodrugs is reduced activation**, not increased toxicity; route (IV vs oral), **CYP3A5 and CYP2B6 genotype**, and exposure duration all matter; and at least one polyphenol preparation **halved** an anticancer drug's exposure in humans.

**It cannot say** how large any supplement-level effect on any backbone agent is — because **no human study of any compound in this file with ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin exists in anything the three specialists retrieved.** That is the central gap of this vector's interaction work, and five runs have not closed it.

**It does not** apply any of this to any person's regimen, and nothing here is a reason for anyone to start or stop anything.

---

## 7. Clinical / experimental entries — feasibility bands and attrition reasons

> **Clinical / Experimental — not naturally achievable; for awareness and oncologist/MTB discussion only.** None of this is accessible outside a trial for this phenotype, and nothing here is a recommendation.

**All statuses in this section were verified live by this lead on 2026-12-27** against ClinicalTrials.gov API v2 and openFDA, because regulatory and trial status is perishable and the specialists' stamps are 2026-12-26. **Not searched:** EU CTIS, PMDA, Health Canada, jRCT — so no statement here covers non-US jurisdictions. F-bands per `translational-feasibility-layer.md` (F1 accessible-now … F5 concept-only); R-reasons per `feasibility-attrition-reason-extension.md` (R0 never-built · R1 target-invalidated · R2 trial-fail · R3 subgroup-dilution · R4 regulatory · R5 commercial).

| Intervention | V1 layer | Mechanism | Tier | **F-band (verified 2026-12-27)** | **R-reason** | Directness | Notes |
|---|---|---|---|---|---|---|---|
| **CDK4/6 inhibitors** (abemaciclib, palbociclib, ribociclib) | C (cell cycle) | ATP-competitive CDK4/6 inhibition → Rb hypophosphorylation → G1 arrest | **Established** in HR+/HER2− breast cancer; **Clinical-Trial** in sarcoma | **F1 for breast cancer only; F2 for this phenotype.** openFDA: abemaciclib (Verzenio) label effective **2026-09-18**, indications **HR+/HER2− breast cancer only — no sarcoma indication**. Sarcoma trials live: **NCT04040205 RECRUITING** (abemaciclib, bone and soft-tissue sarcoma **with CDK-pathway alterations**, updated 2026-07-28); **NCT05440786 CAMPFIRE ACTIVE_NOT_RECRUITING** (abemaciclib in **Ewing's sarcoma**, updated 2026-10-20); also NCT06498648, NCT06113809, NCT02846987, NCT04438824, NCT05694871 | **None fired.** No CDK4/6i sarcoma programme has been stopped for target invalidation; CAMPFIRE is closed to accrual, which is not an attrition event | P1 (Ewing trial) / P2 (sarcoma basket) | **The most-demoted entry in this run, for two independent reasons.** (1) **CDK4 is UNMEASURED on the CIC branch, not driver-robust** (§1.2) — and **n = 0 of 3 CIC-DUX4 lines are in the DepMap CRISPR matrix**, so every CRISPR number behind this entry is an Ewing proxy. (2) `CASE-BASELINE.md` §4: CDK4/6i targets the **cycling chemo-sensitive bulk**, which chemotherapy has already cleared twice — **not the persister reservoir**, which is the unsolved problem. Era-A's "limited in vivo effect of palbociclib" claim is separately **withdrawn**: the only retrievable abstract (28404587) says palbociclib *blocked* mouse CDS growth. A CDK-pathway-selected basket (NCT04040205) is the only design that would make the entry informative here, and **the selecting biomarker has never been measured in this phenotype** |
| **BET inhibitors** (BMS-986158, OTX015, AZD5153, CPI-0610, ZEN-3694) | B (super-enhancer / BRD4) | Bromodomain occupancy displaces BRD4 from acetylated chromatin → collapse of super-enhancer-driven transcriptional output | **Preclinical-Cell** for this disease family; Clinical-Trial in other indications | **F4 for this phenotype.** **No BET inhibitor is approved anywhere** (none found in openFDA). Sarcoma-scoped registry query returned exactly two studies and **neither is open**: **NCT03936465** (BMS-986158, **COMPLETED**, last update 2024-10-02) and **NCT02986919** (CPI-0610 in MPNST, **WITHDRAWN**) | **R5 (commercial/logistic), explicitly NOT R1.** `whyStopped` for NCT02986919 reads **"Lack of enrollment."** — **this is the ADR-0013 distinction doing real work: "withdrawn" here carries no negative biology about BRD4 as a target.** NCT03936465 completed normally and fires no R-reason | **P4** (pathway-only) — and this is a **downgrade this run** | **Rationale weakened this run.** The CIC-DUX4-specific BET-dependence claim rested on **PMID 38275898 / PMC10814785, which contains zero mentions of BRD4, EZH2 or CDK4** (full-text grep). **That dependence claim is unsupported** and V1 carries the retraction directly, because BET is V1's own Layer-B rationale, not an inherited V3 one. BETi survives as **fusion-agnostic super-enhancer biology**, not as a demonstrated dependency in this disease |
| **BTX-A51** (CK1α / CDK7 / CDK9 inhibitor) | B + C (transcriptional CDKs) | Multi-kinase inhibition of CK1α plus the transcriptional CDKs 7 and 9 → reduced RNA-Pol-II CTD phosphorylation and MCL1/MYC output | **Clinical-Trial** (phase 1) | **F3.** **NCT06414434**, *"BTX-A51 in Patients With Liposarcoma or CIC-rearranged Sarcoma"*, **PHASE1, ACTIVE_NOT_RECRUITING**, last update **2026-07-01**; conditions list includes **"CIC-Rearranged Sarcoma"** explicitly | **None fired** — closed to accrual, not stopped | **P0-adjacent by trial design** — the registered population *names* this entity | **The single most relevant clinical-track fact in V1's scope: this is the only registered trial found that names CIC-rearranged sarcoma as a target population.** New to our files, not new to the world (registered 2024-05-07). Closed to accrual, so it is not an access route today, but it is the one place where the transcriptional-throttle hypothesis is actually being tested in this entity |
| **Tagtociclib (PF-07104091, CDK2i) + CDK9 co-targeting** | C (cell cycle) + B (transcriptional) | Co-targeting CDK2 and CDK9 collapses MYC oncogenic programmes | **Preclinical-Cell / Preclinical-Animal** — **in CIC::DUX4 *and* CIC::NUTM1 patient-derived models** | **F3 for the agent, F5 for the combination in this disease.** PF-07104091: **NCT04553133 ACTIVE_NOT_RECRUITING** (single agent and combinations, updated 2026-05-06), plus NCT05262400 ACTIVE_NOT_RECRUITING and two completed clinical-pharmacology studies. **No sarcoma trial, and no CDK2+CDK9 combination trial in any sarcoma, was found** | **None fired** | **Among the closest Directness in the whole vector** — CIC-rearranged patient-derived models | **This is where V1's cell-cycle leg's defensible evidence has moved.** CDK4's CIC-branch support is unmeasured; **CDK2/CDK9 has actual CIC-rearranged patient-derived-model data** (PMID 42972022, *Commun Med* 2026, verified live). Flagged for the orchestrator as a **ranking change, not a new compound**: if the cell-cycle leg is to be kept in V1 at all, CDK2/CDK9 is now the better-evidenced node than CDK4. It does **not** make any dietary CDK modulator a substitute |
| **Minnelide** (triptolide prodrug) | B (global transcriptional output) | Inhibits RNA polymerase II via XPB/ERCC3 | **Preclinical-Animal** — **selective for CIC::DUX4 cells in a dual-recombinase GEMM and human xenografts** | **F3–F4.** No approval. Clinically tested elsewhere: **NCT05557851, NCT05566834, NCT03129139, NCT03117920, NCT01927965 all COMPLETED**; **NCT05166616 ACTIVE_NOT_RECRUITING**; **NCT03760523 TERMINATED** (AML) and **NCT03347994 WITHDRAWN** (AML) — **`whyStopped` for those two was NOT retrieved, so no R-reason is assigned rather than guessed.** **No sarcoma trial found** | **Not assigned** — see above | **P0-adjacent** (CIC::DUX4 GEMM) | **The strongest CIC-DUX4-direct preclinical result in V1's scope this run — and it is emphatically NOT a botanical.** Triptolide is a potent global Pol-II inhibitor with serious documented toxicity; the paper's own abstract claims Minnelide "has already been demonstrated to be safe in clinical trials". **Those two statements are in tension, the toxicity record was not independently verified (`[VERIFY]`), and any clinician-facing text must resolve it rather than choose a side.** **Any downstream mention of *Tripterygium*, thunder god vine or triptolide must carry this warning** — the failure mode here is a reader seeing a plant name and reaching for a supplement |

**Host-biology consultation (tolerability only, per the dispatch).** `host-biology-modifier-layer.md` was consulted **only** for tolerability: the entries above sit against a phenotype with **prior anthracycline exposure** (which cardio-gates anything with a cardiac signal) and **prior ifosfamide exposure** (which renally gates anything nephrotoxic). **The full layer reconciliation is the orchestrator's, not this file's**, and no host-biology factor was used to move any tier, Directness rung or F-band here.

---

## 8. Cross-Vector Flags

Compounds and findings the other vector leads and the orchestrator should see. **Per the dispatch, compounds that also serve V2 are flagged for cross-vector preference downstream** — marked **[V2]** below.

| Flag | For | What crosses, and why it matters there |
|---|---|---|
| **The twelve (thirteen) defective Era-A PMIDs** | **Orchestrator (highest priority)** | The defect spans `v1-summary-v3.md`, the `bioavailability.md` files, `protocol-v1/v3/v4.md` and `supplement-protocol*.md`. **Grep-confirmed absent from `protocol-v5.md` and `findings-ranking.md`** — so the current headline catalog is clean and the corrections are a *record-keeping* action, not a catalog emergency. **One of the twelve, 18612170 → 18505970, is the antioxidant-during-chemotherapy safety claim, which is V2's load-bearing citation as much as V1's.** |
| **Ascorbate / the antioxidant–ROS axis** **[V2]** | **V2 (owns this axis)** | V1 re-derived three things V2 needs: (i) oral / liposomal / IV are **three different interventions** and only IV reaches the pro-oxidant regime, with the oral→IV gap **revised down to ~60–100×** from the Era-A 100–150×; (ii) the antagonism mechanism in **18829561** is **preserved mitochondrial membrane potential, not ROS scavenging**, and it attenuated **doxorubicin and vincristine** among others — two backbone agents; (iii) the human record is **discordant** (S0221 P = .06 non-significant; two cohorts in the opposite direction), so neither slogan is supported. **V2 should not inherit the Era-A framing.** |
| **Selenium → GPX4 → the persister reservoir** **[V2]** | **V2, V3, orchestrator** | **Two V1 specialists independently reached the same hypothesis from PMID 42865994**: GPX4 is a selenoprotein, Ewing lines are selectively dependent on selenium-metabolism genes and GPX4, and `CASE-BASELINE.md` §4 names the relapse-seeding reservoir as **GPX4-dependent**. **Two-agent convergence is why this is flagged rather than buried.** But it must carry the correction from handoff §2c-ter: **GPX4 is a dependency in 27/27 Ewing lines, and those are the bulk CD99-high lines** — so the **"reservoir-disjoint" framing in ADR-0021 / `chemosensitivity-ddr-cellstate-layer.md` FH-10.2 is not supported for GPX4** and should be tagged `[VERIFY]`. **The layer is not retracted and this file did not edit it.** |
| **Sulforaphane** | **V3 (HDAC), V4** | Weak class-I HDAC inhibition via metabolites, and **the best food-achievable exposure argument in V1's whole set — conditionally on myrosinase activity** (raw 37% vs cooked 3.4%; sprout beverage ~70% vs glucoraphanin ~5%). V3 should know that V1 **could not re-establish** the achievable plasma concentration this run — the Era-A "0.5–2 µM" rested on a defective PMID. Also: a 2026 report that **sulforaphane inhibits PXR** (42939709, title-level, `[VERIFY]`) — the opposite direction from piperine, and relevant to any CYP3A-induction reasoning. |
| **Omega-3 EPA/DHA** **[V2]** | **V2** | V1's interest is membrane/raft composition; **V2's is the SPM (resolvin/protectin/maresin) and anti-inflammatory axis**, which is the better-evidenced use of the same intake. V1 contributes the formulation hierarchy (re-esterified TG 124% > fish oil > ethyl ester 73%, **20638827**) and the **PIFA/16:4(n-3) chemo-resistance signal** — with the limit that **VDC/IE contains no platinum** and transfer to non-platinum regimens is not established. |
| **β-carotene, selenium, vitamin E harm record** **[V2]** | **V2 (mandatory section)** | ATBC **8127329** and CARET **8602180** are now **PMID-verified** (they carried no PMIDs in `v1-summary-v3.md`). **Correction V2 must not repeat:** in Bairati 2005 (15812073) the **HR 2.88 (1.56–5.31) for second primaries is the α-tocopherol-vs-placebo comparison, not a β-carotene estimate**, and it reversed after supplementation stopped. |
| **The curcumin Topo-II retraction** **[V2]** | **V2, V3** | The Era-A "curcumin inhibits topoisomerase II" line is **unsourced**: its PMID (17689184) was defective and the correct paper (17433521) is about **recombinant CYP inhibition, not Topo II**. Anywhere this was used to argue additivity or antagonism with **etoposide or doxorubicin**, it is **retracted, not corrected**. |
| **Polyphenol Topo-II-poison activity generally** | **V2, V3** | EGCG, genistein and quercetin have cell-free Topo-II-poison activity. V1 **flagged and stopped** per the skill and did not quantify it. Against a backbone containing **etoposide and doxorubicin** — both Topo-II agents — this is a real open question and belongs to whoever owns the DNA-damage axis. |
| **BET / BRD4 dependence retraction** | **V3, orchestrator** | **PMID 38275898 contains zero mentions of BRD4, EZH2 or CDK4.** V3 found it; V1 carries it because **BET and CDK4 are V1's own rationale**. Both vectors' Layer-B/cell-cycle claims lose their CIC-DUX4-specific dependence citation simultaneously. |
| **CDK4 → CDK2/CDK9 ranking shift** | **V3, orchestrator** | V1's cell-cycle leg's best-evidenced node is **no longer CDK4**. **PMID 42972022** reports CDK2 + CDK9 co-targeting in **CIC::DUX4 and CIC::NUTM1 patient-derived models** — closer Directness than anything behind CDK4 here. V3 owns synthetic lethality and should take this. |
| **BTX-A51 / NCT06414434** | **Orchestrator, V3** | The **only registered trial found naming CIC-rearranged sarcoma**, PHASE1 **ACTIVE_NOT_RECRUITING** (verified 2026-12-27). CK1α/CDK7/CDK9 spans V1's transcriptional-throttle and cell-cycle layers. |
| **Minnelide / triptolide warning** | **Every vector, and any patient-facing text** | CIC::DUX4-selective Pol-II inhibition in a GEMM (42302177) — **and a plant name attached to a potent parenteral prodrug.** The warning must travel with every mention. |
| **Vitamin D3 nulls** | **V4** | V4's NK-function rationale for vitamin D should be read against **SOLARIS (42545685, phase 3, n = 455, null)**, VITAL (30415629, null) and an **Ewing line (RD-ES) with no significant viability change** (42598195). V1 claims no vitamin D mechanism of its own. |
| **Thymoquinone is a CYP2C9 story, not a CYP3A4 one** | **V2, V3, V4** | Newly sourced from **29989011**: CYP2C9 IC50 **0.5 µM** vs CYP3A4 **25.2 µM** — a ~50-fold difference the Era-A files did not reflect. Plus a 2026 **bleeding/thrombocytopenia** case (42682876). |
| **Bleeding axis (ginger family, omega-3, curcumin)** | **V2, orchestrator; relevant to any perioperative discussion** | 10-gingerol and 6-paradol **inhibit vitamin K epoxide reductase** and prolonged bleeding time in mice (41512386) — and this is the plant of V1's new #1-ranked candidate. |
| **Quercetin as the method caution** | **All vectors** | A well-documented *in-vitro* CYP3A4/P-gp inhibitor that in humans produced **induction-direction** midazolam trends (GMR 0.82) and a **fall** in talinolol AUC. Any vector reasoning from in-vitro CYP data to a human interaction should read this entry first. |
| **Green tea extract halved pazopanib exposure** | **All vectors, orchestrator** | PMID **43009441** (2026, n = 14): Cmax GMR **0.44**, AUC GMR **0.57**. Five runs of this project have reasoned about polyphenols *raising* drug exposure. **This is the first clean human demonstration of the opposite direction with an anticancer drug**, and no model in this repository anticipated it. |

---

## 9. Forward Hypotheses

Six hypotheses, de-duplicated across the three specialists (two pairs independently converged and are merged here, with provenance shown) plus one original to this reconciliation. All are tagged `Theoretical` or `Mechanistic`, **none is evidence**, and per golden rule 5 the confirmatory-lane rankings above do not prune this lane. **None is about sequencing a compound against anyone's treatment window** (`SCOPE.md` boundary 4): every design below is a laboratory or population design, not an instruction to act.

---

**[Forward Hypothesis 1] — The CIC branch's cyclin/CDK expression signature predicts CDK4/6-inhibitor *resistance* and a CDK2 dependency, which is why CDK4 lost its driver-robust label rather than merely losing a citation.** *(Original to this reconciliation, built on the Synthetic-Lethality specialist's expression data.)*

*Statement.* In the three CIC-DUX4 lines, `CCND2` and `CCNE1` sit **above the Ewing maximum**, `CDK6` is **at the assay detection floor in all three**, and `RB1` is **lower**. Each of those four features is an individually recognised route to CDK4/6-inhibitor insensitivity — cyclin E1 overexpression bypasses the CDK4/6–cyclin-D node via CDK2, loss of CDK6 removes half the drug's target, and low RB1 removes the effector the drug acts through. **Appearing together on one branch, they predict that a CIC-class tumour is a poor CDK4/6i substrate and a comparatively good CDK2 substrate** — which would make the "CDK4 is driver-robust" statement not just unsupported but **wrong in a specific, directional way**, and would independently explain why PMID 42972022 found CDK2 + CDK9 co-targeting effective in CIC-rearranged patient-derived models.

*Mechanistic basis.* Cyclin-E1–CDK2 operates downstream of and parallel to cyclin-D–CDK4/6; Rb is the shared effector. The expression data are real (reproduced against the `sims/02` and `sims/14` manifests, Ewing means reproduced to within 0.005); the **inference from them is not tested**.

*Design that would test it.* Palbociclib/abemaciclib dose–response in **the three CIC-DUX4 lines reported individually** (ADR-0029) alongside ≥ 6 Ewing lines, with (a) `CCNE1` and `CDK6` knockdown/overexpression rescue arms, (b) RB1 status confirmed by protein not transcript, and (c) a CDK2 inhibitor (tagtociclib/PF-07104091) and a CDK2+CDK9 arm as comparators. **Declare the estimator and thresholds before the run** (ADR-0030): aggregation statistic by name, the viability-effect threshold with its calibration anchor, and the assay detection floor for `CDK6`.

*Falsifier.* **If the three CIC-DUX4 lines show CDK4/6i sensitivity within the Ewing interquartile range, the hypothesis fails** and "driver-robust" should be reinstated for CDK4 on positive evidence rather than restored by default. It also fails if the CDK2-arm advantage disappears once `CCNE1` is normalised.

*Why it has not been tested.* **None of the three CIC-DUX4 lines is in the DepMap CRISPR matrix (n = 0)**, so the question has never had a dataset. **DepMap PRISM and CTRP are access blocks; Project Score/Sanger, BioGRID ORCS, GEO custom screens and bioRxiv were not searched** — this is a block, not a zero (ADR-0026), and the first step is a search, not a screen.

---

**[Forward Hypothesis 2] — A pre-registered physiological-concentration kill screen for the entire V1 dietary track.** *(Food specialist FH-3, carried with the Bioavailability specialist's metabolite requirement added.)*

*Statement.* Almost every V1 dietary candidate is cell-active only **10–10,000× above achievable human exposure** (§5), and in six runs **no candidate has ever been tested at its human-achievable concentration** in a round-cell line. Run that test deliberately, as a kill experiment rather than a confirmation.

*Design.* Pre-register a panel — Ewing lines, **the CIC::DUX4 lines individually**, and fusion-negative round-cell controls — treated with each compound **and its principal human conjugate metabolite** (curcumin glucuronide, quercetin glucuronide, resveratrol glucuronide, SFN-NAC/SFN-Cys) at **≤ 1 µM for ≥ 72 h**; read proliferation, pERK, cell cycle. Declare the estimator, the effect threshold and its anchor, and the assay floor before running.

*Falsifier / kill criterion, stated in advance.* **If no compound produces a pre-specified effect at ≤ 1 µM, the V1 dietary-mechanism lane is recorded as closed on achievability grounds** — distinct from the nutrition and host-biology lanes, which are unaffected. **This is a negative result the catalog currently lacks**, and the project's own experience is that a fired kill criterion is the most valuable register entry.

---

**[Forward Hypothesis 3] — Piperine's net effect on CYP3A4 and P-gp is exposure-duration-dependent, with inhibition at ~10 days giving way to PXR-mediated induction.** *(Converged independently: Bioavailability FH-4 from rat P-gp induction, Supplement FH-2 from human PXR activation. Merged.)*

*Statement.* Every positive human result sits at **10 days of 20 mg/day piperine alone** (+68% fexofenadine, +47.9% carbamazepine AUC); the null sits at **two days of a curcuminoid co-formulation**; and piperine **activates human PXR and induces CYP3A4/MDR1** in hepatocytes, intestinal cells and mice, with **2-week rat pretreatment lowering oral diltiazem exposure 36–48%**. Induction requires transcription and takes longer than inhibition, so the **sign of the net effect may invert somewhere beyond the window all human data occupy.**

*Design.* A healthy-volunteer probe study at **day 1, day 10 and a later timepoint** under fixed piperine exposure, with midazolam (CYP3A4) **given both orally and intravenously** to separate intestinal from hepatic contributions — the design already validated for quercetin in PMID 25988261 — plus a P-gp probe. Alternatively a PXR-humanized mouse with serial probe substrates.

*Falsifier.* **AUC ratios stay in one direction across all three timepoints.**

*Why untested.* Every piperine study retrieved is short, single-substrate and small; no time-course exists.

---

**[Forward Hypothesis 4] — CYP3A5 genotype stratifies any piperine–vincristine interaction, and the stratification is predictable from isoform selectivity alone.** *(Bioavailability FH-1, reinforced by the Supplement specialist's independently retrieved PBPK data.)*

*Statement.* Piperine inhibits **CYP3A4 ~5–7× more potently than CYP3A5**, while vincristine is cleared **9–14× more efficiently by CYP3A5 than CYP3A4**. A CYP3A4-selective inhibitor should therefore raise vincristine exposure **mainly in CYP3A5 non-expressers and little in expressers** — the exact pattern the azole PBPK models show (2.0–5.2× in poor metabolizers vs 1.05–1.38× in extensive metabolizers).

*Design.* Ex-vivo vincristine M1-formation in **genotyped human liver microsomes** (CYP3A5\*1 vs \*3/\*3) with piperine across 1–50 µM, read as M1 formation rate.

*Falsifier.* **Piperine's inhibition of M1 formation is genotype-independent, or absent below ~10 µM** — the latter would also place the whole effect outside any plausible supplement exposure.

*Why it matters beyond piperine.* If it holds, it is a general template: **isoform-selective inhibitor × isoform-selective clearance predicts who is affected**, and it would apply to the whole polyphenol set against vincristine.

---

**[Forward Hypothesis 5] — Selenium supply is a *dependency support* for a GPX4-dependent compartment, not a neutral nutrient — but the compartment may be the bulk, not the reservoir.** *(Converged independently: Supplement FH-1 and Food FH-1, from the same source paper. Merged, and corrected against handoff §2c-ter.)*

*Statement.* GPX4 is a selenoprotein; Ewing lines are selectively sensitive to loss of selenium-metabolism genes and of GPX4 (42865994); and `CASE-BASELINE.md` §4 names the relapse-seeding reservoir as GPX4-dependent. If so, selenium **repletion above sufficiency can only support that dependency**, and selenium restriction might sensitise to GPX4 inhibition. **The correction both specialists lacked:** GPX4 is a dependency in **27/27 Ewing lines**, and those are the **bulk, CD99-high** lines — so the premise that GPX4 marks a compartment *disjoint* from the chemo-sensitive bulk is **not supported**, and the hypothesis must be re-stated as *"selenium supply modulates a GPX4 dependency that is present in bulk cells and whose presence in the persister compartment is assumed, not shown."*

*Design.* Selenium-defined media and defined-selenium chow × GPX4 inhibitor/degrader, in Ewing lines **and the three CIC-DUX4 lines reported individually**, with lipid-peroxide (C11-BODIPY) and persister-regrowth readouts, and ferrostatin-1/liproxstatin-1 rescue arms to confirm the death mode is ferroptotic. **Separate bulk from persister explicitly** — the whole point of the correction — using a drug-tolerant-persister derivation step rather than assuming the parental line represents the reservoir.

*Falsifier.* **Ferroptosis sensitivity does not change across selenium states**, or the effect is not rescued by ferroptosis inhibitors — either result removes the selenium tension entirely.

*Note on scope.* This is phenotype-level mechanism. It is **not** a statement about any person's selenium intake and implies nothing about whether anyone should change it.

---

**[Forward Hypothesis 6] — Tumour-local deconjugation, not plasma free-drug, is the only route by which any V1 dietary compound could reach an active concentration.** *(Converged independently: Bioavailability FH-3 and Food FH-2. Merged.)*

*Statement.* Humans circulate V1 compounds almost entirely as **glucuronide and sulfate conjugates at ~100× the parent concentration** (free curcumin < 2 nM vs ~1 µM conjugate; quercetin as glucuronides only; free gingerols/shogaol undetectable with conjugate Cmax ≈ 0.5–2.9 µM). If tumour or inflamed tissue has raised β-glucuronidase activity, local deconjugation could generate aglycone concentrations that plasma measurement would never see. **This is the one hypothesis that, if true, would rescue part of the V1 dietary track from its concentration mismatch — and it is also the one that would explain six runs of null exposure arguments.**

*Design.* (a) Incubate Ewing and CIC-DUX4 lines (reported individually) with **authentic glucuronide standards** ± a β-glucuronidase inhibitor, measuring intracellular aglycone and a pharmacodynamic readout; (b) oral ginger-extract or curcumin dosing in xenograft-bearing mice with **LC-MS/MS of tumour free vs conjugated analyte**, compared against the in-vitro EC50.

*Falsifier.* **Intracellular or intratumoural free aglycone stays below the assay floor, or > 10× below the in-vitro EC50, at any tolerated oral dose** — in which case the dietary route is closed regardless of in-vitro potency, and Forward Hypothesis 2's kill criterion should be allowed to fire.

*Honest status.* The enterohepatic/β-glucuronidase reactivation mechanism is established **for other xenobiotics** (precedent: PMID 43120693, a mycotoxin) and has **never been tested for any V1 compound**. `[no direct citation for tumour β-glucuronidase in sarcoma; mechanism inferred from glucuronide-deconjugation biology]`.

---

## 10. Atypical-case and driver-applicability notes

### 10.1 The thing this vector cannot do

**V1 cannot fix the driver lesion.** Rate-limiting means turning down the *amplitude* of an oncogenic transcriptional programme — upstream RAS/ERK, BRD4/super-enhancer amplification, downstream CDK4/CCND1 execution. **Nothing in this vector repairs, removes, degrades or silences whatever lesion is driving this tumour**, and nothing in it identifies that lesion either. If the driver is resolved tomorrow, every entry above stays exactly as it is; V1's candidates neither gain nor lose a mechanism from that answer. That is simultaneously V1's robustness and its ceiling, and it should be stated plainly rather than implied.

The driver remains **unresolved with the top two tied** — D1 cryptic CIC-DUX4 **0.311** [0.133, 0.494] ≈ D4 phenocopy/misclassified **0.306** [0.164, 0.476], overlapping 90% CIs (Sim 13). **D4 is not leading and neither is D1.** "Not CIC-DUX4" is **not** established: cryptic CIC-DUX4 holds ~31%, CIC break-apart FISH runs a documented **14–43%** false-negative rate, and "Ewing-like" is a morphological descriptor covering several entities.

### 10.2 Per-entry driver applicability — checked, not assumed (ADR-0029)

**No entry in this vector is junction-dependent.** There are no ASOs, junction-specific vaccines, TCR-T or CAR-T constructs in V1, so **nothing here is inapplicable to the ~5% fusion-unconfirmed group on junction grounds**, and the MCL1 "re-arm" line does not appear in this vector at all.

**But "fusion-agnostic" is not a free pass, and this run is where that bites.** ADR-0029 requires the claim to be *checked*. Three distinct situations exist among V1's entries and they must not be collapsed:

| Category | Entries | Status |
|---|---|---|
| **Genuinely fusion-agnostic by construction** | Host pharmacokinetics (every CYP/P-gp/UGT statement in §6), the ROS axis, bioavailability and absorption, formulation, and the documented-harm record | **Full weight, unchanged.** Whether a compound reaches a concentration, and whether it inhibits CYP3A4, is a property of the **drug pair and the host** — it is independent of tumour driver by construction, not by assumption. This is the most robust part of V1 and it is also the part with the least therapeutic content. |
| **Target is not the junction, but the branch was NEVER CHECKED** | Every tumour-directed V1 mechanism: curcumin/EGCG → BRD4, quercetin/berberine/omega-3 → RAS/ERK, fisetin/genistein/luteolin → CDK4, sulforaphane → HDAC | **"Fusion-agnostic" here means only *the target is not the fusion junction*. It does NOT mean the mechanism was tested on the CIC-DUX4 branch — it was not, by any of the three specialists, in this run or any previous one.** No compound in V1 has CIC-DUX4 data of any kind. Directness is **P2–P4**; there is **no P0 anchor**. |
| **EWING / P1 claims being read as fusion-agnostic — the error ADR-0029 exists to prevent** | **Shogaol** (SK-N-MC xenograft), **selenium → GPX4** (42865994), genistein (Ewing xenograft), quercetin→doxorubicin sensitisation (Ewing/neuroblastoma lines), apigenin (Ewing β3-adrenoreceptor), vitamin D3 (RD-ES, **negative**) | **Read and write these as EWING / P1 claims, not fusion-agnostic ones.** The DepMap round-cell set is **24 Ewing + 3 CIC-DUX4 lines pooled**, and on three consecutive nights a "round-cell-specific" node turned out to be **absent on the CIC-DUX4 branch**. No DepMap analysis was run by any V1 specialist this session, so **the CIC-DUX4 branch is untested for every node in this row.** Under a tied D1/D4 posterior, a P1 Ewing claim carries roughly the D4-leaning share of belief — **not all of it.** |

### 10.3 The cell-cycle leg specifically

This is the one place where the driver question **does** change a V1 ranking, which is why §1.2 is in this summary at all:

- **"Driver-robust" is withdrawn for CDK4** and replaced with **"driver-applicability UNMEASURED on the CIC branch."** It is *not* replaced with "inapplicable" — the data are absent in both directions.
- The absence is a **block, not a zero**: **n = 0 of 3 CIC-DUX4 lines are in the DepMap CRISPR matrix**, PRISM and CTRP are access blocks, and **Project Score/Sanger, BioGRID ORCS, GEO custom screens and bioRxiv were not searched.**
- Consequently **every CRISPR number in this vector is an Ewing-proxy P1 number**, including ones V1 has quoted since run 1 without that qualifier.
- The **throttle leg (A) and the immune rationale are unaffected** — neither ever rested on a CIC-branch CRISPR number.
- The **BET leg (B) loses its CIC-DUX4 dependence citation** (PMID 38275898 contains no mention of BRD4) but keeps a fusion-agnostic super-enhancer rationale at P4.
- **Where the cell-cycle leg's evidence has actually moved: CDK2 + CDK9**, which has CIC::DUX4 **and** CIC::NUTM1 patient-derived-model data (42972022). If V1 keeps a cell-cycle leg, that is now its better-evidenced node.

### 10.4 What would change these notes

Per `CASE-BASELINE.md` §8: long-read WGS+RNA-seq finding a canonical CIC::DUX4 junction, or a methylation array returning a CIC or non-CIC class, would re-anchor the Directness of every row in §2 — **upward for the CIC-class entries if D1 confirms, and upward for the Ewing/P1 entries (shogaol, selenium/GPX4) if a non-CIC class returns.** It would **not** change any concentration mismatch, any PK number, or any interaction in §6, because those are host properties. **This is documentation of uncertainty, not a testing recommendation.**

---

## 11. What I Could Not Establish

### 11.1 The central gap, stated first

**After six runs, there is still no human study of any V1 compound with ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin.** Not one, in anything the three specialists retrieved across roughly 70 PubMed queries and two registries. Everything in §6 is therefore either (a) class-benchmark data from *pharmaceutical* modulators (ketoconazole, rifampin, aprepitant, azoles, valspodar, cyclosporine), (b) human probe studies with *non-chemotherapy* substrates, or (c) rodent data on the *oral* route that the IV backbone does not use. **The magnitude of any supplement-level effect on any backbone agent is unknown, and this vector cannot close that gap with literature alone.**

### 11.2 Could not establish — by category

**Evidence that does not exist for this disease**
1. **Any CIC-DUX4 or sarcoma tumour-tissue concentration of any V1 compound.** None, for any compound, by any route.
2. **Any human efficacy study of any V1 compound in round-cell sarcoma.** The closest is `NCT03508726` — IV ascorbate with **radiotherapy**, single-arm, n = 25, in soft-tissue sarcoma generally.
3. **Any cell-line figure for a V1 compound in a CIC-DUX4 line.** Every cell-active concentration in §5 comes from a non-sarcoma line; the few sarcoma-line results (luteolin at 100 µM in SW982/RD/SW872; shogaol in SK-N-MC; vitamin D3 in RD-ES) are soft-tissue or Ewing-lineage.
4. **A primary source for V1's own Layer-B mechanism.** "Curcumin disrupts BRD4–chromatin" and "EGCG binds BRD4 BD1" — the two claims the whole BET-dietary rationale rests on — **could not be traced to a primary paper by any of the three specialists**, and the Food specialist's 2,641-record sweep returned **0** records mentioning BRD4 or bromodomain. These are now `[no direct citation; mechanism inferred from the V1 mechanism table in docs/05]`.

**Numbers that could not be re-established**
5. **Sulforaphane's achievable plasma concentration** — the Era-A "0.5–2 µM", and the "3–10×" mismatch computed from it, rested on defective PMID 21593198 and are **not re-established**. This matters more than the others because sulforaphane has the **best food-achievable exposure argument in the track** and its mismatch is now *uncomputed* rather than *favourable*.
6. **Sulforaphane "~80% bioavailability"** — replacement paper located (11750273) but **the figure is not confirmed in it**.
7. **Berberine "~1% oral bioavailability"** — **no verified replacement source exists**; stays `[VERIFY]`, as briefed.
8. **Cell-active ranges for most of the track** — curcumin 5–20 µM, EGCG 10–50 µM, quercetin, apigenin 10–40 µM, gingerol 10–100 µM, ascorbate "≥ 1 mM" are all **uncited Era-A figures** that none of the three specialists could re-source.
9. **Human plasma concentrations** for purified EGCG, genistein, luteolin, lycopene, zinc, selenium, 1,25(OH)₂D and β-carotene — not extracted or not re-verified.
10. **Free plasma piperine at supplement exposure** — one study reports 3.77–6.59 µg/mL (≈ 13–23 µM) after a *multi-herb* extract, which looks implausibly high for the stated matrix and is unresolved `[VERIFY]`. Without it, the in-vitro Ki values in §6.1 cannot be related to any human exposure.
11. **Cheng 2001 serum values** (the newly corrected 11712783) — the identifier is verified, the **full text was not read**, so its reported serum concentrations are `[VERIFY]`.

**Screening gaps, named rather than implied**
12. **Not screened for CYP/P-gp/ROS this run:** resveratrol, fisetin, apigenin/luteolin, genistein, kaempferol, lycopene, dietary nitrate. **"No source found" is not "no interaction."**
13. **The UGT/glucuronidation axis was not screened for any compound** — despite Shoba 1998 itself describing piperine as an inhibitor of hepatic and intestinal glucuronidation, and despite etoposide and doxorubicin both being glucuronidated. This is a named, unexamined axis sitting directly under V1's flagship interaction.
14. **Topoisomerase-II-poison activity of EGCG, genistein and quercetin was flagged and stopped, not quantified** — against a backbone containing two Topo-II agents. Deliberate per the skill, but it is a gap.
15. **Thymoquinone's P-gp direction** — the sources searched contain directly conflicting statements; **not resolved**.
16. **Primary sources for CYP2B6-dominance of cyclophosphamide 4-hydroxylation and CBR1-dominance of doxorubicin reduction** — stated from reviews only, `[VERIFY]`.
17. **Whether the VDC/IE protocol in question gives etoposide IV** — assumed, `[VERIFY]`; oral-etoposide schedules exist and the route is **decisive** for the whole etoposide row in §6.2.

**The driver-side block**
18. **No DepMap or CRISPR analysis was run by any V1 specialist this session**, and **n = 0 of 3 CIC-DUX4 lines are in the DepMap CRISPR matrix** at all. **PRISM and CTRP are access blocks; Project Score/Sanger, BioGRID ORCS, GEO custom screens and bioRxiv were NOT searched.** This is a **block, not a zero** (ADR-0026) — it is not a claim that no public CIC-DUX4 screen exists, and the honest first step is a search of the named-unsearched sources.

**Sources not searched at all**
19. EMBASE, Web of Science, Scopus, Cochrane, DrugBank, PubChem, PharmGKB, the Flockhart/Indiana table, Natural Medicines, **EU CTIS, PMDA, Health Canada, jRCT**, EFSA beyond the 2018 catechin opinion, TGA, and **NIH ODS upper limits** (live fetch failed → the selenium RDA 55 µg / UL 400 µg and zinc UL 40 mg figures are `[VERIFY]`). **Every regulatory statement in this file is US-only.**
20. **Full text** was not read for anything. Every claim here is abstract-, registry- or label-endpoint-sourced, which under ADR-0020 §2 means **the `[VERIFY]` discipline still blocks promotion into a protocol version** regardless of the 2026-12-25 gate lift.

### 11.3 Red-team pass (ADR-0017)

1. **Load-bearing assumption.** That **achievable human concentration is the right variable** for judging V1's dietary track. Everything in §5 and the whole ranking turns on it. If the operative exposure is **gut-luminal**, **tumour-local after deconjugation** (Forward Hypothesis 6), or **membrane-compositional** (omega-3, which has no threshold at all), the concentration-mismatch frame is measuring the wrong thing and the ranking is wrong with it.
2. **Disconfirmation — searched as hard as for support.** The strongest published evidence *against* this run's leading claims: (a) against "piperine is a meaningful interaction risk" — an **8-subject randomized null** at high piperine exposure (22725836), a ~9% midazolam effect (24398010), and **quercetin behaving as an inducer in humans despite being an in-vitro inhibitor** (25988261, 24472704); (b) against "CDK4/6i is misdirected here" — the only retrievable abstract on palbociclib in mouse CDS says it **blocked** growth (28404587), which is why the Era-A "limited in vivo effect" claim was **withdrawn** rather than reused; (c) against "antioxidants antagonise chemotherapy in humans" — **two cohorts point the other way** (21177425 HR 0.78; LACE vitamin C/E ↓ recurrence) and the one leaning toward harm is **not significant (P = .06)**.
3. **Alternative hypothesis outside this lane.** The best explanation for any beneficial-looking human signal from this compound set is **not a V1 throttle mechanism** — it is **host biology plus healthy-user bias plus placebo/nocebo** (`host-biology-modifier-layer.md`, ADR-0005). That is a real mechanism and it sits outside V1 by design; it is flagged to the layer, not forced into this vector.
4. **Flip test.** If achievability is the wrong variable, does the conclusion survive? **Partly.** The *interaction* findings in §6 survive untouched — they are host-PK facts independent of tumour exposure. The *efficacy* ranking in §2 does **not** survive and would need re-deriving. Those entries are therefore tagged **achievability-assumption-contingent**, and Forward Hypotheses 2 and 6 are the two designs that would settle it.
5. **Steer audit.** The dispatch named two conclusions in advance — the citation defect and the CDK4 withdrawal — and asked me to carry them. I **tested rather than confirmed** them: I re-verified **eleven** replacement PMIDs live rather than trusting two agreeing agents, which **overturned one specialist's "not found"** (#1) and **exposed a disagreement the brief did not mention** (#12, curcumin P-gp), and I added a **thirteenth** defective identifier the brief did not include (17689184, with the consequence that the curcumin Topo-II claim is *retracted*, not corrected). On CDK4 I checked whether the withdrawal was being over-applied and found the opposite — it is *under*-stated in one respect, since the CIC-branch expression signature arguably predicts CDK4/6i **resistance** rather than mere ignorance (Forward Hypothesis 1) — and in another respect it is **partly offset**, since CDK2/CDK9 has CIC-rearranged patient-derived-model data the brief did not mention. Neither correction came with an evidence tier attached from the dispatcher, and none was granted one here.
6. **Largest residual risk.** Every number in this summary is **abstract-, registry- or label-sourced**, several ratios rest on a single study's Cmax, and the two most consequential corrections in §1 were established against **titles and abstracts**, not full texts. The citation *identifiers* are now sound; the *numbers attached to them* mostly are not yet.

---

## 12. Tooling, verification and red-team record

### 12.1 What this lead ran (2026-12-27), as distinct from the specialists (2026-12-26)

| Step | Result |
|---|---|
| `python scripts/dispatch.py check` | **Exit 0.** Run N = 6 confirmed; venv at `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`; openmed 1.5.2 imports; **NER grounding runnable offline, all weights cached.** |
| **Live PMID spot-re-verification** (`scripts/pubmed_fetch.py`, UID sweep) | **RAN, exit 0.** **25 identifiers re-fetched live and their titles compared against the claim each now carries.** Sweep 1 — the eleven candidate replacements plus the two harm trials: **11712783, 12376503, 9816216, 18505970, 20638827, 18950181, 21506134, 18480186, 21413691, 8127329, 8602180 — 11/11 resolve, titles match.** Sweep 2 — the fourteen load-bearing new claims: **42302177, 42972022, 42865994, 42303003, 29989011, 43009441, 42545685, 41197185, 27776366, 22725836, 27981349, 18829561, 40487425, 18708382 — 14/14 resolve, titles match.** **38910277 returned flagged `Retracted Publication`**, as expected. The brief asked for ≥ 3; all were checked. |
| **OpenMed NER grounding** (`scripts/openmed_ner.py --team v1-lead`) | **RAN, exit 0.** 68 entities across the three `v1-lead` models (`chemical_detection_pubmed`, `pharma_detection_superclinical`, `oncology_detection_superclinical`): **68/68 recognized**, 154 spans, labels CHEM (86), Simple_chemical (42), Gene_or_gene_product (23), Cancer (3); **confidence 0.791–0.971, no value below 0.79.** **Grounding confirms these are real biomedical terms. It is not fact-checking** — it cannot tell you a drug was withdrawn or a trial closed, and it verified no claim in this file. Entity list and TSV written to `/tmp` (`v1lead_entities.txt`, `v1lead_grounding2.tsv`), **not committed**, consistent with this dispatch's one-file limit. *Note on method:* the first run passed one entity per line and the TSV spans crossed newlines, making the output unparseable; re-running with comma-separated sentence chunks fixed it. Recorded because the artefact was in the tooling, not the data. |
| **Live registry / label verification** (ClinicalTrials.gov API v2, openFDA) | **RAN.** `NCT06414434` BTX-A51 **PHASE1 / ACTIVE_NOT_RECRUITING**, updated 2026-07-01, conditions include **"CIC-Rearranged Sarcoma"**. BETi × sarcoma: **NCT03936465 COMPLETED** (2024-10-02), **NCT02986919 WITHDRAWN**, `whyStopped` = **"Lack of enrollment."** CDK4/6i × sarcoma: **NCT04040205 RECRUITING**, **NCT05440786 (CAMPFIRE) ACTIVE_NOT_RECRUITING**, plus seven more. PF-07104091 (tagtociclib): **NCT04553133 ACTIVE_NOT_RECRUITING**; no sarcoma trial. Minnelide: five COMPLETED, one ACTIVE_NOT_RECRUITING, **NCT03760523 TERMINATED** and **NCT03347994 WITHDRAWN** (`whyStopped` **not retrieved** → no R-reason assigned rather than guessed); no sarcoma trial. openFDA: abemaciclib (Verzenio) **label effective 2026-09-18, HR+/HER2− breast cancer only, no sarcoma indication.** **EU CTIS, PMDA, Health Canada and jRCT were NOT searched — every regulatory statement here is US-only.** |
| `research_models.py` (rank / dedupe / entail) | **NOT RUN by this lead.** This was a reconciliation of three finished files, not a retrieval task: the candidate set was fixed, and dedupe was done by hand against compound identity because the merge decisions turned on *which analyte and which exposure duration* each study measured — distinctions a similarity score does not represent. **This is a choice, not an exit-3 failure.** The specialists ran `rank` and `entail` themselves (§12.2). |
| `sarcoma-contract`, `sarcoma-vector-context v1`, `sarcoma-output-schema v1-lead`, `sarcoma-chemo-interactions`, `sarcoma-pre-output-check` | **All loaded.** The pre-output audit was run before these closing sections were written and its Part-D red-team pass is recorded in §11.3. |

### 12.2 Research-assist boundary — three entailment failures the specialists caught by reading

Worth carrying to the orchestrator as evidence that the ADR-0024 boundary is holding in practice, not just stated:

1. **The Supplement specialist's `entail` call returned *entailment*** for "antioxidant supplement use during chemotherapy was associated with a **statistically significant** increase in recurrence" against the SWOG S0221 abstract. **The abstract reports P = .06 — not significant.** Caught by re-reading the abstract; the claim was rewritten.
2. **The Food specialist's `entail` call scored 0.75 entailment** for "dietary ginger delivers shogaol at Ewing-active concentrations" against an abstract that **makes no exposure argument of any kind**. Caught by reading; overridden.
3. A third, from the Synthetic-Lethality specialist via the handoff: `entail` scored 0.67 for "limited in vivo effect of palbociclib" against PMID 28404587, whose abstract says palbociclib **blocked** mouse CDS growth. Caught by re-reading; the June claim was **withdrawn**.

**Three false or inverted entailments in one run, all caught by a human-equivalent read.** **No score cleared any `[VERIFY]` anywhere in this vector, and none set a tier.**

### 12.3 `SCOPE.md` self-check over this file

Run by this lead over its own output, because that duty is the lead's and went unexercised in the aborted run:

- **Person-directed imperatives** (`you should`, `patient should`, `start taking`, `stop taking`, `recommend starting/stopping`, `discontinue` as an instruction): **none.** Every "discontinued"/"withdrawn"/"terminated" in this file refers to a **drug product's marketing status or a trial's status**, never to an instruction to a person.
- **`[PATIENT TAKING]` construct, "Patient Case Anchor", "Patient Regimen Assessment", "currently taking", "his/her regimen": absent.** All three specialists report these existed in the Era-A June files they superseded; per ADR-0025 §1 those files were **recorded, not edited**, and none of it is reproduced here.
- **Per-person helping / neutral / harmful verdicts: none.** No compound in this file is labelled for a person.
- **Dose columns: none.** Published trial doses appear only in prose, introduced as *what that trial administered*, with a citation. There is no column a reader can read down.
- **Timing / sequencing against a treatment window: none** — including in the Forward Hypotheses, where all six designs are laboratory or population designs. **No forward hypothesis sequences a compound against anyone's treatment.**
- **Routing statement present** — regimen questions go to the treating oncologist and hospital pharmacist, with the reason given (they hold the medication list, organ function, cycle timing and the authority to act).

### 12.4 Constraint compliance for this dispatch

- **No specialist was spawned and no specialist file was regenerated.** The three 2026-12-26 files and their live-verification record are intact.
- **This file is the only file written.** Not touched: `simulation-output/leads-register.md`, `findings-ranking.md`, `handoff/`, `CLAUDE.md`, `CASE-BASELINE.md`, any `protocol-v*.md`, anything under `sims/`, and **anything under `simulation-output/v3-hot-patching/`** (the V3 lead is working there).
- **No Era-A file was edited.** The thirteen defective identifiers are **recorded**, not fixed in place (ADR-0022, ADR-0025 §1).
- **No branch switch, no commit, no PR.** The orchestrator commits.
- **Nothing here is promoted and nothing reaches the owner.** Every entry is a candidate only; the multi-night independent-corroboration bar is unchanged and is not this file's to apply.
- **Written incrementally** — the file was created after the first specialist file was read and extended section by section, so no reconciliation was held unwritten.

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, not a protocol, not a second opinion, and not a testing or treatment recommendation. No individual's regimen was assessed. Regulatory and trial status is perishable: specialist verifications are stamped 2026-12-26 and this lead's own spot-checks 2026-12-27.*
