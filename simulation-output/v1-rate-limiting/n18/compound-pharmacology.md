# V1 Supplement / Literature-Verification Specialist — Night 18 (2026-12-29)

**Summary:** four live verifications for the V1 lane — (1) the Minnelide / triptolide CIC::DUX4-selectivity claim (PMID 42302177) that underpins `L-V1-POLII-THROTTLE`; (2) the UBE3A coactivator paper; (3) the HSP90 → ACSL4 → Nrf2/HO-1 GIST paper read through the alkylator-responsive phenotype lens; (4) one paragraph on a gut-microbiota/osteosarcoma review. **Excludes:** any dosing, any assessment of any individual's regimen, any start/stop/sequence statement (`SCOPE.md`). This is a literature-verification file; no supplement is recommended.

**Confidence:** medium for what was read verbatim (full text of PMIDs 42302177 and 43246215 and most of 43247758 was retrieved this session via PubMed/PMC); low-to-medium for every extrapolation to the index phenotype, because none of the three papers tests an alkylator.

**Sources used this session (all fetched live, 2026-12-29):** `scripts/pubmed_fetch.py` (NCBI E-utilities) for PMID existence/titles/abstracts; PubMed/PMC full-text retrieval for PMC13367964, PMC13911213, PMC13912775; `web-fetch` agents for the Frontiers publisher pages (used only to establish article type; their un-verbatim "summary" portions were NOT relied on); ClinicalTrials.gov registry for two NCT IDs. Supplementary figures/files were **not** readable — see "could not establish".

**Case framing used:** driver unresolved (D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping CIs — a coin flip); no P0 anchor (`CASE-BASELINE.md` §5a). Phenotype: chemo-responsive, repair-limited/SLFN11-competent, intact apoptotic priming.

**Reading of the call vocabulary (stated so nobody misreads it):** *BLUNT* = predicted to reduce alkylator-induced tumour kill; *PROTECT* = predicted to preserve or enhance it (the response is protected/sensitised); *UNTOUCHED* = no mechanistic path found. Each call is a **mechanism-predicted direction, tier-labelled**, and the **coverage state** (what data actually exist) is reported separately — for all three papers the coverage state of the alkylator question is **UNEXAMINED** (no paper tested ifosfamide, cyclophosphamide or any mustard).

---

## (1) PMID 42302177 — Minnelide / triptolide and CIC::DUX4 selectivity — VERDICT

**The record is real and the claim is in it — but the selectivity claim is narrower than the abstract's word "selective" suggests. It survives live reading, weakly. It does not justify raising `L-V1-POLII-THROTTLE` above its 0.30.**

**Identity (verified):** PMID **42302177**; *Targeting CIC::DUX4 sarcoma with Minnelide in a dual recombinase-initiated genetically engineered mouse model*; *J Clin Invest* 2026 (136(14):e202218); DOI 10.1172/JCI202218; PMCID PMC13367964. Resolves in NCBI E-utilities this session; full text retrieved.

**What the abstract actually says (verbatim):** the drug screen "on human-derived CDS cell lines using a library of compounds that modulate transcription … identified Minnelide, an inhibitor of RNA polymerase II-mediated transcription, as a selective inhibitor of CDS." **The abstract names no comparator and no concentration.** (Also: "As Minnelide has already been demonstrated to be safe in clinical trials" — an authors' statement; see tox caveat below.)

**What the full text supports (Methods/Results read verbatim):**

| Element | What the paper did | Reading |
|---|---|---|
| The 160-compound screen | Run on **3 human CDS lines only** (Kitra-SRS, CDS#2, X1C1), 4 concentrations (1, 10, 100, 1,000 nM), 72 h, CellTiter-Glo | **The screen contained no non-CDS comparator.** "Selective" is not a screen result; it is a follow-up result. Triptolide sensitivity "starting in the 10 nM range". |
| The selectivity comparison | CellTiter-Glo, **0–200 nM Minnelide, 48 h**: human CDS lines Kitra-SRS, ECD1, CDS#2, X1C1 + mouse CDS line TOPCDS "exhibited reduced viability compared with" **Ewing sarcoma A-673, fusion-positive rhabdomyosarcoma Rh-4, and WT mouse embryonic fibroblasts** (Fig 3B) | **n = 3 comparators, of which exactly one is Ewing (A-673)** and one is a rodent fibroblast. No normal human cell type, no haematopoietic cell, no other round-cell line. **The text gives no IC50 and no fold-selectivity** — it is in Fig 3B, which I could not read. |
| Line heterogeneity | **X1C1 was less sensitive** than the other CDS lines (stated twice); 25 nM used for mechanism in three lines, **70 nM for X1C1** | The selectivity window is line-dependent. |
| Mechanism | XPB (TFIIH) → altered RPB1 phosphorylation → RPB1 degradation → apoptosis; 25 nM (70 nM X1C1), 48 h; γH2AX/replication-stress increase also reported | Authors state **no major shift in nascent transcription at 24 h** and that death onset tracked RPB1 loss — i.e. possibly **not** simple global transcription shutdown. |
| In vivo | Human CDS xenografts: 0.21 and 0.27 mg/kg i.p. daily × 21 d (mouse), tumour control; dFLEx GEMM: 0.27 and 0.42 mg/kg daily × 21 d vs doxorubicin 3 mg/kg weekly — "marked response" **9/23 (≈39%) and 11/21 (≈52%)** vs doxorubicin **3/13 (≈23%)**; **split responder/non-responder pattern in the GEMM** | Single-agent arms; "without any appreciable toxicity" in mice. **No combination with any VDC/IE component was tested.** |

**Evidence tier:** `Preclinical-Cell` (selectivity, mechanism) + `Preclinical-Animal` (xenograft, GEMM, n per arm 13–23 in the GEMM). **Concentration flag:** 10–70 nM in vitro for 48–72 h; whether that free exposure is reachable in a human is **not addressed in the paper** and I did not find it → `[no direct citation; plasma exposure not established here]`.

**Evidence in CIC-DUX4 specifically?** **Yes — direct (P0 if D1).** This is real CIC::DUX4-line data. **Directness weighting:** tested only on CIC::DUX4 lines → it carries **D1 (0.311), not D1+D2**; CIC::NUTM1/FOXO4 (D2) were not tested. Under D4 (phenocopy) the paper's own comparator (A-673, Ewing) was the **less** sensitive line → **driver-contingent, not inapplicable.**

**Weak points that bear on the register row's kill criterion** ("if the effect is indistinguishable across lineages, the row dies"): that criterion is **not fired by the paper's own data** — CDS lines were reported more sensitive than A-673/Rh-4/WT-MEF. But the test that was run is thin (3 comparators, 1 Ewing, one timepoint, no human normal cells). **Net: the criterion is untested at adequate power, not passed.** ADR-0033 flag: CDS "n = 4–5 lines" in this paper are not shown to be independent patients (not verified); A-673 is one line (DepMap carries four engineered derivatives of it, irrelevant here but a reason not to read "Ewing" as more than n = 1).

**Tox caveat carried, not re-verified tonight:** the register records a human phase-1 profile of grade ≥ 3 in 69%, neutropenia 38% and two concentration-linked severe cerebellar toxicities (PMID 38169017, read on night 16, **not re-read tonight → `[VERIFY]`**). That sits uneasily with the abstract's "demonstrated to be safe." Mouse "no appreciable toxicity" does not transfer.

**Registry status (live, 2026-12-29, ClinicalTrials.gov):** the paper cites two Minnelide trials as ongoing. **NCT05566834** (gastric, phase 1) is registered **COMPLETED** (completion 2024-11-15) — the paper's "ongoing" is out of date. **NCT05166616** (EGFR-mutant NSCLC + osimertinib, phase 1b, City of Hope) is **ACTIVE_NOT_RECRUITING** (verified date 2026-03; 8 enrolled). **No sarcoma Minnelide trial was searched for** (not searched). Feasibility F3–F4 per the register stands, `[VERIFY]` on any sarcoma access claim.

**Alkylator-response lens (BLUNT / PROTECT / UNTOUCHED): UNTOUCHED-to-PROTECT, low confidence, `Theoretical`.** No path to *blunting* identified: XPB/TFIIH also participates in nucleotide-excision repair, so inhibition would be expected to impair, not rescue, crosslink repair — but this is a mechanism-only prediction. **Coverage: UNEXAMINED.** Overlap concern is toxicity (marrow/neutropenia), not efficacy, and is a population-level observation, not a statement about anyone.

**Consult oncologist before starting — n/a: not a supplement, not dietary, not a botanical triptolide extract (identity resolved night 16: a prodrug of an investigational diterpenoid). Not an actionable item.**

---

## (2) PMID 43246215 — UBE3A as a CIC::DUX4 coactivator

**Identity (verified):** PMID **43246215**; *UBE3A functions as a transcriptional coactivator essential for CIC::DUX4 sarcoma biology*; *Front Oncol* 2026;16:1985680; DOI 10.3389/fonc.2026.1985680; PMCID PMC13911213; e-published 2026-12-11; **Brief Research Report** (primary data, not a review). Authors Bruce … Kondo, Su (Jacksonville State Univ.; NCC Tokyo). Full text read verbatim.

**(a) Fusion-dependent or fusion-independent?** **Not established either way — and the title's "essential" is stronger than the data.**
- *Association with the fusion:* co-IP (reciprocal) + proximity-ligation + IP-mass-spec in **NCC-CDS1-X1-C1** (CIC IP, ≥3 of 4 replicate IPs, 10 candidates, UBE3A chosen), confirmed by co-IP in **NCC-CDS2-C1**. **Specificity controls:** no CIC–UBE3A co-IP in **A673, U2OS, Yamato-SS, MCF-7** (all wild-type CIC). This supports *association is fusion-context-specific*; it does **not** show the **dependency** requires the fusion (no CIC::DUX4 knockdown/rescue experiment on UBE3A recruitment was run).
- *Function:* UBE3A siRNA → ↓ CCNE1, ETV4 (mRNA and protein), ↓ CIC::DUX4 and p300 occupancy, ↓ H3K27ac at those two promoters, ↓ alamarBlue signal, ↓ migration, ↓ 3D spheroid size — in **both CDS lines**.
- *Specificity of dependency:* the Discussion says DepMap CRISPR across "multiple common sarcoma types" shows no pronounced UBE3A sensitivity (Suppl. S11A) and that UBE3A siRNA had "minimal or no effect" on **Ewing and synovial sarcoma cells** (S11B). **Supplement not readable by me — line identities, n and knockdown efficiency unknown.** **ADR-0031 caveat (project-internal):** the DepMap CRISPR matrix contains **n = 0** CIC-DUX4 lines, so that DepMap panel cannot speak to CDS at all; "selectively required in CDS" rests on the two siRNA lines vs an unread Ewing/synovial panel.
- *Fusion-negative / CIC-like contexts:* **never tested** (no such model exists in the paper).

**(b) Models and assays:** two patient-derived human CDS lines (NCC-CDS1-X1-C1 — the line the project's census maps to `ACH-002795`; NCC-CDS2-C1 — not mapped, and **patient independence of the two lines not verified**). Assays: co-IP, IP-MS, PLA, ChIP-qPCR (CCNE1, ETV4 promoters; GAPDH negative control), EpiQuik accessibility (preliminary), **a single siRNA reagent (Dharmacon L-005137-00-0005) at 10 nM, 48 h**, alamarBlue read after 4 h, Transwell, hanging-drop spheroids; public GSE60740/GSE165032/GSE248040 re-analysed. **No CRISPR KO, no shRNA, no degrader, no rescue, no xenograft/GEMM, no second siRNA sequence** (off-target effects not excluded). Statistics: two-tailed t-tests, 3 independent experiments. The stated "essential" rests on a **metabolic dye-reduction readout** after transient knockdown.

**(c) Pharmacological handle:** **None in the paper** (siRNA only; MG132 appears in a supplement as a mechanistic probe — not a UBE3A-selective agent). One PubMed query for UBE3A/E6AP inhibitors/degraders in cancer returned HPV-E6-directed covalent inhibitors (which target viral E6, not UBE3A catalysis) and no UBE3A inhibitor. **Searched: PubMed, one query. Not searched: ChEMBL, patents, bioRxiv.** Treat as **genetic-only; F5 concept-only.** (Biological caution, `Mechanistic`: UBE3A loss-of-function is the cause of Angelman syndrome — a systemic inhibitor would hit a neuronal gene-dosage-sensitive protein; `[no direct citation read this session; well-established biology — VERIFY]`.)

**(d) Concentration/exposure:** siRNA 10 nM (transfection reagent, not a drug exposure). **No exposure figures exist; none applicable.**

**Tier:** `Preclinical-Cell`. **Directness:** **P0 if D1**; **driver-contingent on D1 (0.311)**; D2 untested; under D4 the authors' own Ewing/synovial siRNA data predict **no effect** — i.e. **driver-contingent, not inapplicable, and not a fusion-agnostic node** (ADR-0029: fusion-agnosticism is checked here and fails — dependency shown only in CIC::DUX4 lines). Relation to the catalog: it sits on the **p300/CBP–CIC::DUX4 transactivation** node already in V1/V3, adding a candidate cofactor; it is **not a fifth vector**.

**Alkylator lens: UNTOUCHED (mechanism-predicted), `Theoretical`; coverage UNEXAMINED.** No path from UBE3A–CIC::DUX4 transactivation to ifosfamide chemistry or repair identified; UBE3A substrates named in the Discussion (p53, pRb, p27, PML) imply an indirect, unexamined route only.

---

## (3) PMID 43247758 — HSP90 silencing → ACSL4 stability → lipid peroxidation → imatinib sensitivity in GIST (Nrf2/HO-1)

**Identity (verified):** PMID **43247758**; *Front Pharmacol* 2026;17:2012309; DOI 10.3389/fphar.2026.2012309; PMCID PMC13912775; Li, Yao, Fei (Chinese PLA General Hospital); e-published 2026-12-11. Results, Discussion and Limitations read verbatim from PMC full text.

**What it shows (and its own hedges):**
- Models: human GIST-T1 and GIST-882 (882 **not** STR-authenticated — stated), in-vitro-derived imatinib-resistant sublines T1R/882R (chronic 0.01 µM imatinib), HEK293T for exogenous co-IP, 30 paired GIST/normal tissues for HSP90 expression, **subcutaneous T1 xenograft, nude mice, n = 6 per group**, HSP90-shRNA vs control (35-day).
- Tools: two shRNAs (sh2# used for most assays), **AT13387 (onalespib) 100 nM, 48 h**, Fer-1 1 µM, **ML385 10 µM, 24 h**, cycloheximide chase. **No CRISPR; one HSP90 inhibitor.**
- **Direction (verbatim logic):** HSP90 knockdown → ACSL4 ↑ (reduced SUMO2/3 modification, longer half-life; ACSL4 mRNA also ↑), **Nrf2 and HO-1 ↓** (rescued by ACSL4 silencing; ML385 mimics/reinforces; Nrf2 overexpression partially rescues viability and GPX4), **GPX4 and SLC7A11 ↓, TFR1 ↑**, Fe²⁺/MDA/lipid-ROS ↑, GSH ↓, all reversed by ferrostatin-1. **Sensitivity to imatinib goes UP when Nrf2/HO-1 goes DOWN.** **Also:** HSP90 knockdown or AT13387 **lowered MRP-1, P-gp and ABCG2** in resistant cells (authors: HSP90 stabilises efflux transporters), and ACSL4 overexpression lowered MRP-1/P-gp.
- **The authors' own caveats:** "whether this enhanced imatinib response is strictly ferroptosis-dependent remains to be formally established"; the Discussion states the axis may be "a predictive biomarker" rather than a drug target and awaits "clinically relevant dosing"; Fer-1 rescue was shown for HSP90-knockdown cytotoxicity, **not** demonstrated to abolish the imatinib sensitisation.

**Tier:** `Preclinical-Cell` (core) + `Preclinical-Animal` (one xenograft, n = 6/arm, shRNA not drug). **Evidence in CIC-DUX4 specifically:** **None direct.** **Concentration flag:** AT13387 100 nM and ML385 10 µM are tool concentrations; clinical achievability of either at tumour was **not addressed** → `[no direct citation; not established here]`; HSP90-inhibitor clinical/regulatory status **not verified tonight → `[VERIFY]`** (my one trial-registry query for it did not execute successfully).

### What transfers and what does not

| Dimension | Paper | Index phenotype | Transfer |
|---|---|---|---|
| Tumour | GIST — KIT-driven mesenchymal tumour | Small round-cell sarcoma, driver unresolved | Same broad rung (**P2 sarcoma**), but the *driver biology* (KIT dependence, efflux-mediated TKI resistance) is absent here |
| Drug class | **Imatinib — non-DNA-damaging TKI** | **Alkylators (ifosfamide, cyclophosphamide) + anthracycline + vinca + etoposide** | **The load-bearing mismatch.** No DNA-damaging agent was tested in the paper. For the alkylator question the claim sits at **P4 (pathway-inferred)**. |
| Resistance state | Acquired, efflux-transporter-high lines | Chemo-*sensitive*, apoptosis-primed | The **resensitisation** half of the paper is a rescue of a resistant phenotype the index phenotype does not display |
| Ferroptosis node | HSP90 → ACSL4/GPX4/SLC7A11 | Persister reservoir described as GPX4-dependent (`CASE-BASELINE` §4) | **Conceptual alignment only**; per ADR-0029/0031 every GPX4 CRISPR figure in this repository is Ewing-proxy (CIC n = 0), so "ferroptotic vulnerability" is **unchecked on the CIC branch**. Hence **driver-contingent for the persister claim**, fusion-agnosticism *assumed, not verified*. |
| Efflux axis | ↓ P-gp/MRP1/ABCG2 | Vincristine, doxorubicin, etoposide are P-gp substrates (per `sarcoma-chemo-interactions`) | **A mechanistic bridge exists**, in both directions: ↑ tumour exposure and ↑ off-target (normal-tissue/barrier) exposure of the same agents. `Mechanistic`, P4. |

### Phenotype lens — alkylator response (the hard question)

The phenotype's **>95% necrosis and the complete ifosfamide response** are carried by DNA-crosslink lethality in a **repair-limited, SLFN11-competent, apoptosis-primed** cell. So:

| Modulation | Predicted effect on alkylator response | Call | Basis / tier |
|---|---|---|---|
| **Nrf2/HO-1 ↑** (genetic gain, or electrophilic/pharmacological Nrf2 activators — incl. the dietary-electrophile class V1 lists, e.g. sulforaphane, curcumin, EGCG, quercetin at supplement-level exposure) | ↑ GSH synthesis and glutathione-S-transferase conjugation, ↑ efflux → **less mustard/acrolein-driven tumour kill** | **BLUNT — HAZARD at the pathway level** | `Mechanistic`, P3–P4. Nrf2/GSH-dependent resistance to **temozolomide and cisplatin** (PMID 42762415, NSCLC/GBM cells; abstract read) and to **cisplatin** in rhabdoid-tumour cells, where **NAC protected and ML385/BSO sensitised** (PMID 37079050; abstract read); an osteosarcoma review frames NRF2 as the redox-adaptation hub of doxorubicin/cisplatin resistance (PMID 43091926; review, abstract read). **None of these studies tests ifosfamide or cyclophosphamide** — the alkylator bridge is by class (DNA-damaging electrophile), not by drug. Class membership of the dietary compounds as Nrf2 activators: `[no direct citation read this session; widely reported — VERIFY]`. All abstract-level → `[VERIFY]`. |
| **Nrf2/HO-1 ↓ / HSP90 inhibition or silencing** (this paper's direction) | ↓ GSH, ↓ GPX4, ↓ efflux, and (separate literature) HSP90 inhibition depletes **CHK1 and RAD51** and sensitises glioma stem cells to **temozolomide + radiation** (PMID 35140124, onalespib; abstract read) | **PROTECT-direction (sensitising), not BLUNT** — but with a **ceiling/redundancy caveat**: the index tumour is *already* repair-limited and apoptosis-primed, so the *incremental* gain is unknown and may be nil (effectively UNTOUCHED). | `Mechanistic`, P4 for alkylators; `Preclinical-Cell`/`Animal` in the cited glioma work (P3). **Coverage: UNEXAMINED.** |
| Host side of the same pathway | Nrf2/HO-1 also protects normal tissue from oxidative/electrophilic injury; suppressing it is not cost-free | **Not an efficacy statement** — a toxicity-overlap flag for any HSP90-axis agent | `Mechanistic`; no direct data in this paper. |

**Bottom line for the lead:** the mechanism does **not** identify a BLUNT path in the *HSP90-silencing* direction; it **does** flag a BLUNT path in the *opposite* direction — and V1's own candidate list contains Nrf2-activating dietary compounds. That reverse direction is the finding that matters for the catalog: a pathway-level **HAZARD tag for Nrf2-activating candidates**, independent of this paper. It is a class-level literature statement, not an evaluation of any person's intake.

**Chemo-interaction screening line (class level; no compound is recommended):**
Nrf2-activating polyphenols/electrophiles — chemo screening: CYP3A4: documented class activity, not screened per-compound tonight | P-gp: documented class activity, not screened per-compound tonight | ROS-axis: **concern at supplement dose** (antioxidant/GSH-raising effect on ROS- and electrophile-dependent killing; PMIDs 42762415, 37079050, abstracts) | Other: not ifosfamide-specific | Citation: abstract-level only `[VERIFY]`. *Consult oncologist before starting — possible interactions with doxorubicin, ifosfamide, cyclophosphamide, etoposide, vincristine.*

---

## (4) PMID 43246299 — Gut microbiota–bone immune microenvironment axis in osteosarcoma

**One paragraph.** PMID **43246299**, *Front Microbiol* 2026;17:2056566, DOI 10.3389/fmicb.2026.2056566, PMC13911305, Jin J-Y (single author, Ningbo): a **Mini Review** — **no primary data**; it summarises gut-microbiota effects on the bone immune niche (Th17/Treg, M1/M2 macrophages, RANKL/OPG, SCFAs, bile acids) and lists probiotics/prebiotics/FMT/dietary modulation as candidate strategies, while acknowledging the preclinical and clinical evidence is limited. Rung **P2 at best** (osteosarcoma, not a round-cell sarcoma); it **does not mention Ewing, round-cell or CIC sarcoma** and, in the portion read verbatim (~40k of ~138k characters), does not examine chemotherapy interaction. It touches **V4/host-biology** (SCFA, microbiome) rather than **V1** — V1 exposure-level relevance is only the generic "dietary modulation" label, with no compound-level pharmacology — so I am **excluding it from the V1 candidate list** and routing it to the host-biology/V4 lane as a reading pointer only. `Mechanistic`/`Dietary-Observational`; no evidence in CIC-DUX4.

---

## Forward Hypotheses

**[Forward Hypothesis] FH-1 — The Nrf2/GSH axis sets an alkylator-response ceiling in Ewing-proxy lines, and the sign of the HSP90/Nrf2 effect can be tested in silico before any wet-lab step.** *Basis:* PMIDs 42762415/37079050 (Nrf2/GSH-dependent resistance to DNA-damaging electrophiles) + the GIST paper's Nrf2 ↓ → sensitivity ↑. *Test (runnable, real data only):* in the DepMap/PRISM-type drug-response data, correlate a pre-declared Nrf2-target expression score (`HMOX1`, `NQO1`, `GCLM`, `SLC7A11`) with mustard/alkylator sensitivity **within the Ewing-labelled lines, reporting n_both (expression × drug) and patient-level n (ADR-0031/0033), with estimator and pseudocount declared in the script before computation (ADR-0030)**, and state explicitly that the 3 CIC-DUX4 lines cannot be tested for lack of CRISPR/likely drug data. *Falsifier:* no correlation or the opposite sign (ρ ≥ 0) kills the BLUNT-direction claim for this branch. Not yet tested here; no sim in `sims/00-INDEX.md` covers it.

**[Forward Hypothesis] FH-2 — UBE3A dependency is fusion-dependent iff it is lost when CIC::DUX4 is acutely degraded and is E3-ligase-activity-dependent iff a catalytic-dead rescue fails.** *Basis:* PMID 43246215 shows association and siRNA effects but no fusion-depletion arm and no rescue. *Test:* in the two NCC lines, acute CIC::DUX4 degradation (degron/CRISPR) ± UBE3A re-expression of wild-type vs active-site-mutant protein; second independent siRNA/CRISPR; ChIP for UBE3A occupancy before/after fusion loss. *Falsifier:* UBE3A promoter occupancy persisting after fusion loss, or rescue by catalytic-dead UBE3A, would mean it is neither purely fusion-dependent nor ligase-targetable (which would make a small-molecule E3 inhibitor irrelevant).

**[Forward Hypothesis] FH-3 — Minnelide's CDS "selectivity" is a transcription-addiction (CIC::DUX4-driven transcriptional load) effect and should scale with fusion-target expression across a wider panel.** *Basis:* PMID 42302177's CDS-vs-3-comparator curves; X1C1 least sensitive. *Test:* triptolide/Minnelide 48-h dose–response across all available CIC::DUX4 lines + ≥ 10 non-CDS human round-cell, sarcoma and normal cell types, **reporting IC50 with the estimator named**, then correlating with CIC::DUX4 target-gene (ETV4/CCNE1) expression. *Falsifier:* no correlation, or non-CDS lines inside the CDS IC50 range, kills the selectivity claim and the `L-V1-POLII-THROTTLE` row.

---

## Atypical-case notes (fusion-contingency, ADR-0029 — checked, not assumed)

- **Minnelide selectivity (42302177):** established only against CIC::DUX4 lines; **driver-contingent on D1**; for the ~5% / D3–D5 branches the CDS-specific rationale **does not apply** and only a generic Pol II-poison rationale remains.
- **UBE3A (43246215):** **fusion-contingent**; the authors' own Ewing/synovial data predict inertness in a phenocopy. Not a fusion-agnostic node.
- **HSP90/ACSL4/Nrf2 (43247758):** no fusion in the model at all; **fusion-agnostic by absence of any fusion variable, but unverified on the CIC branch** (no CIC lines; the GPX4/ferroptosis CRISPR data repository-wide are Ewing-proxy).

## What I Could Not Establish

1. **The actual Minnelide selectivity magnitude** — Fig 3B (IC50 / fold-window), the supplemental screen figures, and any hematopoietic or normal human cell data. The text gives direction, not size. The register's kill criterion is therefore **untested at power, not passed**.
2. **Independence of the CDS lines** (patients vs derivatives) in either paper; I did not map NCC-CDS2-C1 or the Minnelide lines (Kitra-SRS, ECD1, CDS#2, TOPCDS) to DepMap or Cellosaurus.
3. **Whether X1C1 (Minnelide paper) is the same line as NCC-CDS1-X1-C1 (UBE3A paper)** — the names match; I did not verify (flagged as inference).
4. **UBE3A supplementary figures S8–S11** (Ewing/synovial siRNA, DepMap panel, p300 co-IP, MG132) — not readable; the "selectively required" claim rests on them.
5. **Any alkylator data for any of the three mechanisms.** All BLUNT/PROTECT/UNTOUCHED calls are `Mechanistic`/`Theoretical`; **coverage UNEXAMINED** throughout. The Nrf2 resistance literature I read is abstract-level, covers temozolomide/cisplatin, and **none is ifosfamide or cyclophosphamide**.
6. **Clinical/regulatory status of HSP90 inhibitors (AT13387/onalespib)** and of Minnelide in sarcoma — not verified (`[VERIFY]`); Minnelide NCT status verified only for two non-sarcoma trials.
7. **The 38169017 toxicity figures** — carried from the register, not re-read tonight.
8. **Red-team record.** *Load-bearing assumption:* that CDS-vs-A-673/Rh-4/MEF viability at 48 h reflects dependency rather than proliferation-rate or transporter differences — a confound the paper does not address. *Disconfirmation searched:* looked for non-selectivity statements inside the paper (none; also "no major shift in nascent transcription at 24 h," which complicates the Pol II-poison framing); I did **not** search the literature for triptolide pan-cancer sensitivity (not searched). *Alternative outside V1:* the MYC-axis/Pol II transcription line is already flagged by two V3 specialists as a possible supplementary-team candidate — **concur, not a fifth vector.** *Flip test:* if the selectivity window collapses with proper comparators, `L-V1-POLII-THROTTLE` loses its CIC-specific rationale (as the register already says). *Steer audit:* the brief asked me to test, not confirm, the 42302177 claim; I did, and the outcome is "weakly supported".

## Grounding (OpenMed NER)

`scripts/openmed_ner.py --team v1-supplement --text-file /tmp/n18_entities.txt --format tsv` → **exit 0 (ran)**. The output grouped several entities into merged spans (e.g. "Minnelide / triptolide", "XPB / ERCC3 / UBE3A / p300 / CCNE1 / ETV4") with confidences 0.81–0.96, i.e. **recognised as biomedical terms, with merged-span artefacts**; no per-entity failure to recognise. Grounding is name recognition only — not fact-checking, not evidence tiering. Raw output not committed (scratch, `/tmp`).

## Citation register (every identifier fetched this session)

42302177 (full text, PMC13367964) · 43246215 (full text, PMC13911213) · 43247758 (full text, PMC13912775) · 43246299 (metadata/abstract, review) · 42762415 · 37079050 · 43091926 · 35140124 (abstracts) · NCT05566834 · NCT05166616 (registry). Carried, **not** re-read: 38169017.
