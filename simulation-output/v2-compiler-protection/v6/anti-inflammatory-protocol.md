# V2 Anti-Inflammatory Specialist — Anti-Inflammatory Protocol (run 6, night 16, 2026-12-27, Era B)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or
> treatment recommendation.** The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`,
> normative). Nothing here assesses any individual's concurrent regimen, produces dosing, recommends
> starting / stopping / delaying / substituting / sequencing any therapy, or times anything to anyone's
> treatment window. Trial doses appear **in prose only, as what a cited trial administered**. Any question
> about a real person's medication list, diet or supplements belongs with their treating oncologist and
> hospital pharmacist, who hold the full list, organ function, cycle timing and the authority to act.

**Summary.** Maps what diet and nutrition can and cannot do to the IL-6/IL6R/STAT3, TNF/TNFRSF1A and
IL-1β/NLRP3 axes, macrophage state, omega-3 → specialized pro-resolving mediators (SPMs), polyphenols at
achievable concentrations, and the Mediterranean pattern versus isolated compounds — for the **small
round-cell sarcoma phenotype with no confirmed fusion**. Deliberately excludes: any person's regimen; the
Era-A "named individual" framing; any claim that an anti-inflammatory strategy treats an existing tumour.

**Confidence: LOW-to-MEDIUM overall (0.35 that any single dietary anti-inflammatory entry moves an
existing-tumour outcome in this phenotype; 0.85 that the biomarker-level effect sizes quoted are real).**
The human biomarker data are real but small and come from other populations. The V2 *prevention* premise
(inflammation → ROS → DSB → new translocation) has **no supporting evidence in sarcoma** that I could find
(§1). Directness: **no P0 anchor** — no entry has CIC-DUX4 or index-phenotype data; Ewing-specific evidence
(P1) is limited to cytokine/macrophage prognostic association and one cell-line mechanism.

**Case framing used (Era B, `CASE-BASELINE.md`).** Chemo-responsive, Ewing-like, driver-unresolved. Driver
posterior **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, 90% CIs overlapping — a coin flip, and not
reported as leading in either direction**. CIC-DUX4-direct evidence is discounted to the D1+D2 posterior
(~0.42), not excluded; Ewing/round-cell evidence is up-weighted; fusion-agnostic host biology keeps full
weight. DDR state: sensing-competent, repair-limited, **predicted** SLFN11-positive (0.937, 90% CI
0.820–0.984 — *never measured*). Three Era-A framings were **not** carried: "imminent high-dose
ifosfamide" (false — ifosfamide has been given and produced a complete radiographic response of relapsed
lung nodules), person-directed regimen grading, and "no persistent mRNA inflammatory signal" (§2).

---

## 1. What V2's premise does — and does not — license here

V2's stated mechanism: anti-inflammatory intervention → less macrophage NOX2/iNOS-derived ROS → fewer DSBs
in neighbouring at-risk mesenchymal progenitors → fewer new rearrangements. That is a **prevention** claim
about *cells that do not yet carry the lesion*.

- **For an established, chemo-responsive tumour it does not apply.** The tumour already exists.
- **I looked for evidence that inflammation-derived ROS generates oncogenic fusions in sarcoma** (PubMed
  query: inflammation / macrophage / ROS / TNF AND chromosomal translocation / DSB / gene fusion AND
  sarcoma / mesenchymal / EWSR1 / EWS-FLI1; 64 records, reranked). **Not found in PubMed; Embase, Cochrane,
  bioRxiv and Google Scholar not searched.** Retained tier: **`Mechanistic`** for the generic
  ROS → DSB link (well-established in cancer biology broadly), **`Theoretical`** for the sarcoma-specific
  translocation link. Confidence 0.30 that the link operates at a rate dietary change could move.
- **What survives for this phenotype** is not prevention but the three inflammation states of the ADR-0006
  lens (§3): tumour-promoting inflammation (state 1), anti-tumour immune activation (state 2), and
  treatment-related inflammatory toxicity (state 3). **The expected effect of any dietary entry on an
  existing tumour's outcome is small, and for several entries unmeasured.**

---

## 2. mRNA team inflammatory-context input — **`UNEXAMINED`**

The V2 lead's definition requires folding in the mRNA team's **Inflammatory Context** findings (NF-κB
modulation, persistent low-grade inflammation, cytokine profile).

- **No mRNA summary exists for run 6.** `mrna-vaccine-lead` has gone **three runs undispatched**; the
  orchestrator waived the V2 gate for tonight. (Older files `mrna-vaccine-summary.md` and
  `mrna-vaccine-summary-v2.md` exist on disk; they are **different runs' outputs**, were **not** re-read or
  re-verified tonight, and are not used.)
- **State recorded: `UNEXAMINED` — nobody looked in this run.** It is **not** "no relevant effect", it is
  **not** `UNSUPPORTED` (we looked and the evidence does not carry it), and it is not an absence. The two
  states are kept apart on purpose (register row `L-UNEXAMINED-VS-UNSUPPORTED`, confidence 1.00).
- **Explicitly not carried forward:** the Era-A statement that BNT162b2 leaves "no documented persistent
  NF-κB / cytokine signal". That was another run's input and I have not verified it.
- **Consequence:** every inflammatory-source statement below is conditional on an unexamined input. I make
  **no** claim about vaccine-attributable inflammation in either direction.

---

## 3. The central tension, applied per entry (ADR-0006 inflammation-state lens)

`CASE-BASELINE.md` §4's most plausible basis for two deep chemotherapy responses is a **sensing-competent,
repair-limited, predicted-SLFN11-positive** DDR state. "Reduce inflammation" is therefore not an
unconditional good: **lowering inflammation ≠ improving anti-tumour immunity.**

**The mechanistic reason the tension is real, not rhetorical (all verified in PubMed this session):**

| Finding | Source | Tier | Confidence | What it implies |
|---|---|---|---|---|
| Anthracycline efficacy in mice required **P2RX7 → NLRP3 → caspase-1 → IL-1β** in dendritic cells; an anthracycline-treated breast-cancer cohort carrying a *P2RX7* loss-of-function allele relapsed faster | **PMID 19767732** (*Nat Med* 2009) | `Preclinical-Animal` (+ human genetic association, breast) | 0.85 (mouse mechanism); 0.40 transfer to this phenotype | **IL-1β/NLRP3 is an efficacy arm of doxorubicin, not only a harm arm.** |
| Chemo/RT efficacy required **TLR4–MyD88** on DCs (HMGB1); TLR4 loss-of-function allele → faster relapse in breast cancer after chemo/RT | **PMID 17704786** (*Nat Med* 2007) | `Preclinical-Animal` (+ human association, breast) | 0.85 / 0.40 | **A second innate arm that broad NF-κB/MyD88 suppression could in principle blunt.** |
| **SLFN11 is an interferon-stimulated gene** and couples IFN-γ exposure to the DDR/apoptosis | **PMID 23570387** (IFN regulation of Schlafen family); **PMID 30753225** (SLFN11 couples IFN-γ to DDR, HAP1 screen); **PMID 40856812** (review) | `Preclinical-Cell` | 0.70 | The DDR state that explains the chemo response is **coupled to interferon signalling, not to the IL-6/NF-κB arm** a V2 intervention targets. No evidence that any dietary compound lowers tumour SLFN11 — **0 PubMed hits for SLFN11 AND (curcumin OR EGCG OR omega-3 OR resveratrol OR polyphenol OR fish oil OR dietary); no other source searched.** Status: **UNEXAMINED**, not UNSUPPORTED. |
| In the CIC-DUX4 branch the fusion **already blunts the IFN-γ/STAT1 arm**: DUX4 and CIC-DUX4 (in a sarcoma cell line) suppress IFN-γ induction of ISGs; CIC::DUX4/P300/CBP suppresses MHC-I in a mouse model | **PMID 37092726** (*eLife* 2023); **PMID 41299516** (*Mol Cancer* 2025) | `Preclinical-Cell` / `Preclinical-Animal`; **CIC-DUX4-direct → discounted to ~0.42** | 0.75 (measurement); 0.42 (applies to this tumour) | If D1/D2, state 2 is *already* partly suppressed by the lesion; anti-inflammatory dietary change would not be what restores it (p300/CBP inhibition is, per V3). **Driver-contingent.** |
| In Ewing cells **EWS-FLI1 impairs TNF-induced NF-κB-driven transcription** (physical p65 interaction) | **PMID 20691659** (*BBRC* 2010) | `Preclinical-Cell`; **Ewing-fusion-specific (P1)** | 0.65 | The *tumour-cell* NF-κB readout is fusion-dependent; the *macrophage/stromal* NF-κB readout is not. Applies only to an EWSR1::FLI1-class driver; **not claimed for D1–D5 generally.** |

### Per-entry lens (which of the three states each entry plausibly moves)

`↓` lowers, `?` unmeasured in humans, `—` no mechanism found. "Net" is a statement about direction of
uncertainty, never a recommendation.

| Entry | (1) tumour-promoting inflammation | (2) anti-tumour activation (ICD / IFN-γ / CD8-NK) | (3) treatment toxicity | Net — "plausibly lowers all three at once?" |
|---|---|---|---|---|
| **E1 Omega-3 EPA/DHA** (fish-level) | ↓ small: CRP/IL-6/TNF shifts in RCT meta-analyses (§5) | **? — no data found.** SPM biology is *pro-resolution*, which is not the same as suppressing productive danger signalling, but no study measured ICD/IFN-γ under omega-3 in a chemo-treated tumour | ↓ plausible: pooled adverse-event RR 0.72 (0.54–0.95) in omega-3 oral nutrition during chemo(radio)therapy (PMID 34606391; heterogeneous, supplement-level) | **Probably (1) and (3); (2) is the unmeasured one.** I could not name a specific state-2 risk path for omega-3 — that is `UNEXAMINED`, not "no risk". |
| **E2 Mediterranean pattern** | ↓ small (hs-CRP, IL-6; not TNF) | **?** — no study measured it | **?** — no chemo-setting trial retrieved | **Unknown for (2) and (3).** Pattern-level effect cannot be dissected to a mechanism. |
| **E3 Curcumin** (supplement-level) | ↓ biomarker shifts (CRP, IL-6, TNF; IL-1β null, §5); direct tissue NF-κB inhibition **not shown at human plasma levels** (§6) | **Possible risk, unverified:** TLR4–MyD88 is an efficacy arm (PMID 17704786); I did not retrieve a source on curcumin's effect on that arm → `Theoretical`. IL-1β null shift makes NLRP3-arm blunting unlikely at achievable exposure | ↓ in **tumour-free mice** (doxorubicin cardiac oxidative injury, PMID 39204450 — no tumour efficacy read-out) | **Plausibly lowers (1) and (3) while an unmeasured effect on (2) cannot be excluded — the exact worry.** |
| **E4 EGCG / green tea** | cell-line only, at concentrations ≳30-fold above measured plasma (§6) | **?** | **?** (hepatotoxicity concern at bolus extract exposure: PMID 43027674) | **The dominant problem is not the lens — it is the interaction class in §8** (exposure-lowering and direct chemical antagonism). |
| **E5 Quercetin** (food-level) | mismatch ≳190-fold (§6); plasma level *unchanged by diet* | — | — | No mechanism-level case at food intake. |
| **E8 Systemic-inflammation *modifier* (NLR / mGPS)** | a **marker**, not an intervention | ⚠ **not self-interpreting:** the same CRP/NLR rise can reflect (1), productive (2) or toxic (3) | ⚠ treatment-timed (e.g. cytopenia, G-CSF) shifts NLR without changing tumour biology | **Prognostic ≠ targetable** (§9). |

---

## 4. Cytokine axes — sources, and what diet does and does not shift

### 4.1 IL-6 / IL6R / STAT3

**Sources in this phenotype family (human / xenograft data, none CIC-DUX4-specific):**
- **Ewing stroma and serum.** IL-6 detected in **stroma** of Ewing tumour samples by IHC; IL6R/IL6ST on Ewing
  cells; rhIL-6 → STAT3 phosphorylation and protection from serum-starvation apoptosis in lines; **serum IL-6
  elevated in a subgroup of Ewing patients with poor prognosis** (PMID **26215971**, *BMC Cancer* 2015).
  `Preclinical-Cell` + small clinical association; Directness P1; confidence 0.55.
- **Macrophages.** In Ewing xenografts TAMs expressed higher IL-6 than normal monocytes; clodronate depletion
  of TAMs inhibited xenograft development; in 41 Ewing patients, higher CD68⁺ macrophage infiltration
  associated with poorer OS (PMID **21771572**, *Am J Pathol* 2011). **Conflicting later cohort:** in 74
  paediatric Ewing patients, CD68 and CD163 density showed **no significant OS/EFS correlation** (PMID
  **41896958**, *World J Surg Oncol* 2026). **Net: TAM-density prognostic value in Ewing is unresolved**
  (two small retrospective cohorts disagree). Confidence that TAM burden is prognostic: 0.40.
- **Soft-tissue sarcoma serum.** Serum IL-6 median **9.04 pg/mL** in STS vs **3.31 pg/mL** in benign
  soft-tissue tumours (n = 99 retrospective); IL-6 and grade independently predicted survival in the 59-patient
  STS subset (PMID **28851899**, *Sci Rep* 2017). `Clinical` (prognostic association), P2.
- **Reservoir-relevant state.** Sorted **CD44-high** Ewing populations are enriched for IL6/CXCL8/CCL2 and
  ferroptosis/glutathione pathways (PMID **42925917**, as recorded in `findings-ranking.md`; abstract
  read in an earlier night, record confirmed to resolve to *J Proteomics* tonight). `Preclinical-Cell`, two sorted populations
  from cultured lines. **This is the one place the IL-6 axis touches the persister reservoir** of
  `CASE-BASELINE.md` §4 — as a hypothesis, not a measurement in this phenotype.
- **Fusion-dependent vs agnostic.** Host/macrophage/stromal IL-6 is **fusion-agnostic**. The tumour-cell
  response differs by driver (§3, table rows 4–5). **No DepMap pooled-cohort claim is made in this document,
  so ADR-0029/0031 are not triggered; none of the above was computed on the 24 Ewing + 3 CIC-DUX4 pooled set.**

**What diet does (human RCT meta-analyses; all populations other than sarcoma; effect on circulating
biomarkers, not on tumour):**

| Intervention | Pooled effect on circulating IL-6 | Source | Tier | Rung / conf. |
|---|---|---|---|---|
| Mediterranean-pattern RCTs (17 trials, 2,300 subjects, ≥12 wk) | **−0.42 pg/mL** (95% CI −0.73 to −0.11; I² = 81%) | PMID **24787907** (*NMCD* 2014) | `Clinical-Trial` (biomarker) | P4 / 0.70 |
| Mediterranean-pattern RCTs (33 trials, 3,476 participants) | IL-6 and hs-CRP **significantly reduced**; **TNF-α, CRP, IL-10 not** | PMID **41211687** (*Nutr Rev* 2026) | `Clinical-Trial` (biomarker) | P4 / 0.70 |
| Omega-3 oral nutrition *during chemo(radio)therapy* (22 studies, 1,155 participants) | **−1.25 pg/mL** (−2.41 to −0.10) | PMID **34606391** (*Crit Rev Food Sci Nutr* 2023) | `Clinical-Trial` (pooled; supplement-level, heterogeneous) | **P3** (cancer patients on chemo, not sarcoma) / 0.55 |
| Low-n6/n3 PUFA supplementation (31 RCTs) | SMD **−0.153** (−0.260 to −0.045); CRP null | PMID **33232407** (*Food Funct* 2021) | `Clinical-Trial` (biomarker) | P4 / 0.60 |
| Curcumin/turmeric **supplements** (66 RCTs) | **−1.31 pg/mL** | PMID **36804260** (*Cytokine* 2023) | `Clinical-Trial` (biomarker); supplement, **not dietary** | P4 / 0.55 |

**Scale check (non-commensurable populations — an order-of-magnitude orientation, not an estimate):**
−0.42 to −1.31 pg/mL against an STS serum median of 9.04 pg/mL is ≈5–15% of that median. **No study links
such a shift to an existing-tumour outcome.**

**What diet does not do.** No dietary compound has a demonstrated route to tumour-cell **STAT3** inhibition
at human exposures; pharmacological IL-6/IL-6R blockade is a drug, outside this vector's dietary scope, and
its regulatory/trial status in sarcoma was **not examined** tonight (no perishable status claimed).

### 4.2 TNF / TNFRSF1A

Sources: TAMs/neutrophils/adipose-derived and tumour cells. TNF → NF-κB → *PTGS2*/COX-2 → PGE₂ → ROS is the
V2 pathway; for **state 2**, TNF/NF-κB is also part of productive innate activation. **Diet effect:** omega-3
oral nutrition TNF-α **−0.40 pg/mL** (−0.80 to −0.01; p = 0.05) (PMID 34606391); low-n6/n3 PUFA SMD **−0.270**
(−0.433 to −0.106) (PMID 33232407); curcumin supplements **−3.48 pg/mL** (PMID 36804260); Mediterranean
pattern **no significant TNF effect** in the 33-RCT pool (PMID 41211687). **EPA vs DHA:** pairwise comparison
found no significant difference on CRP, IL-6 or TNF-α (PMID **32790827**). Tier `Clinical-Trial` (biomarker),
P4, confidence 0.60. `Ewing-specific:` EWS-FLI1 impairs TNF-induced NF-κB transcription in Ewing cells
(PMID 20691659) → a **driver-contingent** tumour-cell effect.

### 4.3 IL-1β / NLRP3

- **Source/role.** NLRP3/ASC/caspase-1 output; in bone sarcomas IL-1 family members shape the TME, immune
  evasion, drug resistance and metastasis (review, PMID **38334625**, *Cells* 2024; `Mechanistic`/review).
- **The state-2 problem (§3):** IL-1β from DC NLRP3 is an *efficacy* arm of anthracycline therapy in mice
  (PMID 19767732).
- **What diet shifts:** curcumin supplements — **IL-1β not significantly changed** (WMD −0.46 pg/mL; 95% CI
  −1.18 to 0.27; PMID 36804260). The 20-RCT qualitative review reports Mediterranean-diet differences in
  IL-1α/β (PMID **35831971**, *Nutr Rev* 2022; **qualitative only, no pooled estimate**; confidence 0.35).
- **Clean negative worth stating:** because diet moves IL-1β weakly or not at all in pooled RCTs, dietary
  change is *unlikely* to be strong enough to threaten the NLRP3 efficacy arm — **and by the same token is
  unlikely to deliver a state-1 benefit through this axis.** Tier `Clinical-Trial` (biomarker) for the null;
  `Preclinical-Animal` for the efficacy arm. Confidence 0.50.
- **Concentration mismatch (cell-line NLRP3-inhibition claims for polyphenols):** the active
  concentrations quoted in the polyphenol literature are not matched to measured human plasma (§6); I did not
  retrieve a polyphenol-NLRP3 primary source, so none is cited. `[VERIFY]` for any polyphenol-NLRP3 claim.

### 4.4 NF-κB as the integration node

All three cytokines feed NF-κB, which in macrophages/stroma drives NOX2/iNOS/COX-2. **Dietary route to
suppress it at the tissue level is not demonstrated in humans** (§6). Tier `Mechanistic` for the node itself;
confidence 0.70 for its role in stromal inflammation; 0.25 that diet moves it at tumour-adjacent tissue.

---

## 5. Macrophage polarization — and why "M1/M2" is itself a simplification

- **The dichotomy has been superseded in the current literature.** A 2026 review organises macrophage
  diversity around recurring *functional programs* (immunosuppressive/regulatory, matrix-remodelling,
  hypoxia-metabolic, IFN-responsive/antigen-presenting, proliferative), reports *substantial coupling* among
  programs rather than independent axes, and notes that several proposed programs remain unconfirmed as
  distinct transcriptional modules (PMID **42982366**, *Life Sci* 2026; `Mechanistic`/review; most supporting
  evidence from non-sarcoma settings). Use "M1-like/M2-like" only as a **marker-based shorthand**.
- **Sarcoma-specific single-cell data are thin:** an undifferentiated pleiomorphic sarcoma mouse model shows
  distinct macrophage activation states shaped by **tumour-expressed MIF acting on CD74⁺ macrophages**; MIF
  knockdown shifts toward inflammatory/antigen-presenting profiles and reduces growth (PMID **35732118**,
  *Cell Rep* 2022; `Preclinical-Animal`, P2, confidence 0.50). Spatial profiling of primary Ewing sarcoma has
  proposed tumour-associated stroma and MIF as targets (PMID **40986513**, title only read; `[VERIFY]`).
  **No single-cell macrophage data on the index phenotype or on CIC-DUX4 were retrieved** (the CIC-rearranged
  query returned 9 records, none on macrophage states; `K1` immune-infiltrate data remain absent).
- **Diet and macrophage state:** *no human trial retrieved measured macrophage program shifts from a dietary
  intervention in a tumour.* Mechanistic proposals (omega-3 → SPM → pro-resolution; saturated-fat → TLR4) are
  `Mechanistic`; the first inherits the SPM measurement controversy below.
- **Tumour-driven signals dominate.** CSF1, IL-10, TGF-β and tumour MIF (above) set TAM state in the tumour
  core; this is the main reason dietary modulation is expected to be small there. `Mechanistic`, 0.60.

---

## 6. Omega-3 EPA/DHA → specialized pro-resolving mediators

**What is solid:** omega-3 supplementation shifts circulating CRP/IL-6/TNF a little (§4). That effect does
**not** require SPMs to be real mediators — it can be explained by membrane/eicosanoid substrate competition
and other mechanisms. Do not let the biomarker result be read as SPM evidence.

**What is contested — stated plainly:**

- **Critical review (2026):** assessment of lipoxygenase catalysis and of the proposed SPM receptors "raise
  serious doubt that SPMs are endogenous mediators of the resolution of inflammation"; many reported SPM
  detections rely on LC-MS/MS that does not meet community quality standards or on **ELISAs lacking
  selectivity**, and **autoxidation artefacts** can be misread as SPM formation (PMID **42665162**, *J Lipid
  Res* 2026). entail check on "SPM detection … is well established and uncontroversial": **contradiction
  0.9995** — consistent with my reading.
- **Validated-method counter-evidence (2026):** a UHPLC-MS/MS method (72 oxylipins, 19 SPMs; conservative
  LLOQ 10–100 pg/mL) found **no relevant SPM in stimulated whole blood or unstimulated cell models**, only
  trace formation in PBMC / M1-macrophage / neutrophil / platelet incubations, but **significant formation in
  stimulated M2a-macrophages and neutrophil–platelet co-incubations**; in healthy mice SPM formation was low
  and organ-specific (PMID **42264331**, *J Lipid Res* 2026). **So SPM formation is real but matrix- and
  stimulus-dependent, and absent from the matrix (whole blood) most human supplementation studies sample.**
- **Human supplementation studies** reporting raised plasma SPMs exist (e.g. PMIDs 22912397, 25187667,
  26561623, 30771686, 33316626 were surfaced; **I did not read their methods**). Because the 2026 critique
  targets exactly this class of measurement, **I do not carry "fish oil raises plasma SPMs" as established.**
  Status: `Mechanistic` with **contested measurement**; confidence 0.30 that human circulating SPMs are a
  valid pharmacodynamic readout of dietary omega-3.
- **Era-A claim not carried:** "resolvins reduce radiation-induced lung inflammation in murine models
  (Serhan; Haas)" — **not found** (§10, defect 5). The only radiation-lung hit was a **lipoxin A4**–FPR2
  paper (PMID 32811815), and lipoxin A4 is an arachidonic-acid mediator, **not** an EPA/DHA SPM.

**Omega-3 and the inflammation-state lens:** see E1 (§3). **Omega-3 and chemotherapy:** in cell lines n-3
PUFAs enhanced doxorubicin effect (e.g. PMIDs 38017288, 37049499; `Preclinical-Cell`, titles/abstract only,
concentrations not matched to human plasma — `[VERIFY]` before reuse). **No human study of omega-3 with any
VDC/IE backbone drug was found** (PubMed only). Class-level interaction lines in §8.

**Cross-lane lead (flag for V1 — GPX4 owner).** DHA-induced cytotoxicity in cancer cells is restrained by
GPX4: in six human cancer lines DHA lowered GPx-4 protein by at least 50%, and GPx-4 knockdown in an ovarian
line enhanced DHA cytotoxicity in a time- and concentration-dependent way — **reversed by vitamin E** (PMID
**17431126**, *Mol Cancer Ther* 2007; abstract read; `Preclinical-Cell`, non-sarcoma lines, DHA concentrations
not matched to human plasma, confidence 0.40). The reservoir state is **predicted GPX4-dependent**
(`CASE-BASELINE.md` §4); the vitamin-E reversal is also a reminder that antioxidant co-exposure can undo a
lipid-peroxidation mechanism. Whether
membrane n-3 enrichment shifts persister ferroptosis sensitivity is **Forward Hypothesis FH2**. **Every
CRISPR/GPX4 number in the repository is an Ewing-proxy P1 number (CIC-DUX4 n = 0)** — nothing here changes that.

---

## 7. Polyphenols with NF-κB activity at ACHIEVABLE concentrations — most fail

**Measured human exposure (verified abstracts) versus the cell-line side.** The cell-line concentrations
below (5–50 µM) are the figures asserted in the Era-A file **without a citation; I did not independently
verify them — `[VERIFY]`**. The plasma side is measured.

| Compound | Measured human exposure | Source | Gap to the unverified cell-line range | Verdict at food level |
|---|---|---|---|---|
| **Curcumin** | Phase-I trial in patients: mean peak serum curcumin **0.51 / 0.63 / 1.77 µM** after 4 / 6 / 8 g/day for 3 months (the doses that trial administered). **No curcumin detected in serum** in 24 healthy volunteers after single doses of 0.5–8 g; detected in 2 subjects at 10–12 g. At 10–12 g only 1 of 12 had *free* curcumin; **glucuronide/sulfate conjugates** dominated | PMID **11712783**; **16545122**; **18559556** | ≈3–100× if 5–50 µM | **Fails** at any food-level intake; even at multi-gram supplement exposure the parent compound is at the low end. |
| **EGCG** | After green tea (20 mg tea solids/kg): total EGCG **C_max 77.9 ng/mL (≈0.17 µM)**; free EGCG **≈145 nM** peak in 4 subjects. Fasting condition raised free-EGCG C_max **>3.5-fold** vs fed in a single-dose Polyphenon E study; the abstract itself states systemic catechin levels are "many fold less" than effective in-vitro concentrations | PMID **12376503**; **12184788**; **15958649** | ≈30–150× if 5–25 µM | **Fails.** (A 2026 review notes cell/animal toxicity concentrations exceed reported human peak plasma by ~one order of magnitude: PMID 43027674.) |
| **Quercetin** | Fasting plasma **52 nmol/L** on habitual diet and **unchanged** by a controlled high-vs-low fruit-and-vegetable diet (37 women); onion flavonol meal → **sub-micromolar** conjugate peaks, extensively phase-II metabolised | PMID **12209378**; **16869998** | ≈190–960× if 10–50 µM | **Fails**; diet does not even move the plasma level. |
| **Hesperetin** (citrus; contrast case) | Plasma rose **12.2 → 325 nmol/L** on a high-vegetable/citrus diet | PMID 12209378 | — | Diet *can* move plasma flavanones — to hundreds of nM, not micromolar. |
| Resveratrol · thymoquinone · 6-gingerol | **Human plasma PK not searched this run** | — | — | **UNEXAMINED** here (not "fails"). Era-A numbers for gingerol (50–100 µM) are unsourced. Thymoquinone's CYP2C9-vs-CYP3A4 attribution conflicts between Era-A V2 and V1's standing v6 correction — **`[VERIFY]`, V1's lane.** |

**Two honest readings, held together:**
1. The **direct** NF-κB-inhibition mechanism at human plasma exposure is **not supported** for curcumin,
   EGCG or quercetin (`Preclinical-Cell` at supra-physiological concentration; `Mechanistic` at dietary).
2. Yet **curcumin supplements do shift CRP/IL-6/TNF in 66 RCTs** (§4). The biomarker effect is real; its
   mechanism is *not* the one the cell-line literature proposes. The Era-A rescue explanation — gut-microbiome
   metabolites acting indirectly — is **unsourced (`Mechanistic`, confidence 0.30)**; gut-lumen NF-κB
   modulation (local concentrations far higher than plasma) is an equally open alternative.

---

## 8. Standard-of-care interaction screening — and the exposure-**DROP** question

### 8.1 Screening lines (sarcoma-chemo-interactions checklist; pharmacology as literature, not applied to anyone)

```
EPA/DHA (fish-level and supplement-level) — chemo screening:
  CYP3A4: none found in PubMed query (omega-3 × doxorubicin/cyclophosphamide/etoposide/ifosfamide, 60 records; DrugBank/FDA label NOT accessed)
  P-gp: none found (same query) | ROS-axis: not a radical scavenger; cell-line chemo-enhancement only (PMIDs 38017288, 37049499; [VERIFY])
  Other: anti-platelet/bleeding effect is class-documented [VERIFY — not re-sourced tonight; relevant to surgery]; state-2 effect UNEXAMINED
  Citation: no human VDC/IE study found
Mediterranean pattern (food-level) — chemo screening:
  none found in PubMed (no chemo-setting RCT retrieved); polyphenol/OATP juice class applies to ORAL co-medications (§8.2)
Curcumin (+ piperine) — chemo screening:
  CYP3A4/P-gp: V1's standing finding applies — NO human study of any V1-lane compound with any of the five backbone agents after six runs
  (my polyphenol × backbone query returned only rodent cardioprotection and nanocarrier papers); ROS-axis: tumour-free-mouse doxorubicin
  cardioprotection (PMID 39204450) — tumour-efficacy read-out absent; Other: hepatic/renal load at multi-gram supplement exposure not re-assessed
EGCG / green tea — chemo screening:
  Transporter (OATP) and absorption-lowering: DOCUMENTED for oral drugs (§8.2); direct chemical antagonism: DOCUMENTED for boronic-acid
  proteasome inhibitors only (PMID 19190249; not a backbone chemistry); hepatotoxicity at bolus extract exposure: PMID 43027674; backbone agents: NOT STUDIED
Quercetin (food-level) — chemo screening:
  no human interaction study with the backbone found; plasma level unchanged by diet (PMID 12209378)
```

### 8.2 Does V2's interaction map share the polyphenol exposure-drop blind spot? — **YES**

Register row `L-V1-POLYPHENOL-EXPOSURE-DROP` (0.85), PMID **43009441**, *Clin Pharmacol Ther* 2026, was read
in full and **re-read at source tonight**: open-label, single-dose, fixed-sequence; 15 enrolled / 14
completed; pazopanib 200 mg on Day 1 and Day 15 against 833 mg green-tea-extract tablet daily on Days 10–18;
**GMR AUC₀₋t 0.53 (90% CI 0.41–0.68), AUC₀₋∞ 0.57 (0.44–0.74), C_max 0.44 (0.30–0.64), t½ 1.12 (1.05–1.20)**;
median T_max 4.0 h vs 4.5 h (P < 0.01). `Clinical-Trial` (human PK, healthy participants), confidence 0.85.
entail: "lowered" → **entailment 0.996**; the reversed claim "raised" → **contradiction 0.998**.

**Answer: yes, V2's map has the same blind spot, in three ways:**

1. **Direction.** Every polyphenol entry in the Era-A V2 file is screened only for **CYP3A4/P-gp inhibition →
   raised exposure** (or, for ifosfamide, reduced *activation*). There is no slot for **reduced absorption**.
   The Era-A file even classes brewed-tea EGCG as "not a clinical concern" on a CYP3A4 argument alone.
2. **Mechanism class.** The `sarcoma-chemo-interactions` checklist (8 axes) has **no axis for intestinal
   uptake-transporter (OATP) inhibition** and **none for direct chemical reactivity**. The blind spot is in
   the *tool*, not only in one file. (I cannot edit `.claude/`; flagged to the parent.)
3. **It is not a one-off.** The pazopanib result sits in an existing human literature this repository did not
   consult: green tea extract lowered exposure of **raloxifene** (AUC₀₋₉₆ₕ ratio ≈ 0.60, n = 16; half-life
   unchanged, UGT inhibition *not* the explanation; an EGCG-normalised extract inhibited 10 of 16 transporters
   tested, IC₅₀ 0.37–12 µM — PMID **37639334**), **lisinopril** (AUC GMR 0.337, 90% CI 0.269–0.405; C_max 0.289;
   renal clearance unchanged; n = 10 — PMID **33048477**), **atorvastatin** (AUC −24% / −22% at two extract
   amounts, not dose-dependent, n = 12 — PMID **31997084**), and is referenced for **nadolol**, an
   OATP1A2/P-gp probe (primary paper not retrieved; PMID 39551720 describes it as an interaction probe).
   **Fruit juice** does the same: orange and apple juice cut **aliskiren** AUC by 62–63% and C_max by 80–84%,
   elimination half-life and renal clearance unchanged, attributed to intestinal **OATP2B1** inhibition (PMID
   **21204914**, n = 12); fruit-juice OATP inhibition of fexofenadine was described in 2002 (PMID 11823753) and
   naringin/narirutin are identified OATP1A2 inhibitors (PMIDs 17301733, 33210911). All `Clinical-Trial`
   (healthy-volunteer PK), P4, confidence 0.85 that the direction is real for **oral** drugs.

**Bound on transfer to the five VDC/IE backbone agents (my own analysis, extending the register row's bound):**

| Mechanism | Transfers to IV backbone? | Reasoning / source | Tier / conf. |
|---|---|---|---|
| **Intestinal OATP1A2/2B1 absorption inhibition** | **No for IV dosing** — the mechanism requires an oral dose | t½ ratios ≈ 1.0–1.12 across studies point to absorption, not clearance (PMIDs 43009441, 31997084, 33048477, 21204914) | `Clinical-Trial` (PK) / 0.80 |
| …**but oral formulations exist in sarcoma practice** | **Not excluded for oral etoposide / oral cyclophosphamide** | Oral etoposide has been used in relapsed/refractory Ewing sarcoma (33 adults, PFS 3.6 months; PMID **39713774**). **Whether etoposide or cyclophosphamide are OATP1A2/2B1 substrates was not established** — `UNEXAMINED` (my transporter query found doxorubicin and vincristine data only) | `Theoretical` / 0.25 |
| **Hepatic OATP1B uptake** (an IV-relevant site) | Direction would be **opposite** — inhibition lowers hepatic uptake and **raises** plasma exposure | Doxorubicin: OATP1A/1B contribute to hepatic uptake; plasma AUC **1.7×** higher in *Slco1a/1b*⁻/⁻ mice (PMID **27777271**). Vincristine: OATP-mediated uptake ≈ **10%** of human-hepatocyte uptake (PMID **28828541**). Systemic plasma EGCG (~0.15 µM) sits below the 0.37–12 µM transporter IC₅₀ range (PMID 37639334) | `Preclinical-Animal` + `Preclinical-Cell` / 0.30 |
| **Direct chemical antagonism** (catechol–boronic acid) | **No** — no backbone agent is a boronic acid | EGCG and other 1,2-benzenediol polyphenols reacted with **bortezomib** and blocked its action in vitro/in vivo (PMID **19190249**, *Blood* 2009; confirmed by PMIDs 19500098, 25669488). **Doxorubicin–polyphenol direct chemistry: not found / UNEXAMINED** | `Preclinical-Animal` (bortezomib) / 0.85 for bortezomib; transfer 0.05 |
| **Biliary / enterohepatic handling of IV drugs** | Unexamined | Raloxifene study speculated gut-microbe reabsorption interruption but identified no mechanism (PMID 37639334) | `Theoretical` / 0.15 |

**Net: the register row's bound mostly holds for IV VDC/IE — but not completely.** It leaves two
specific holes: **oral etoposide/cyclophosphamide formulations** and the **opposite-direction hepatic**
path. **After six runs there is still no human study of any dietary compound with any of the five backbone
agents** — every claim in this map for the backbone is class-benchmark data, a non-chemotherapy probe, or
rodent data. This is a **clean positive on the blind spot and a clean "unexamined" on the backbone.**
For any person, whether an oral co-medication is exposed to this class is a question for their pharmacist.

---

## 9. Mediterranean pattern vs isolated compounds — kept strictly apart

### 9.1 Pattern-level: epidemiology (association) and biomarker RCTs (mechanism-adjacent) are different claims

| Claim | Evidence | Magnitude | Tier | Caveat |
|---|---|---|---|---|
| Higher adherence ↔ lower cancer **mortality** (cohorts) | 83 studies, ~2.13 M subjects | RR **0.86** (0.81–0.91), I² 82% (n = 14 cohorts) — PMID **28954418** | `Dietary-Observational` | Residual confounding; healthy-adherer effect |
| Among **cancer survivors**: mortality/recurrence | Same meta-analysis | **Not statistically significant** (PMID 28954418). A 2026 update of post-diagnosis cohorts (6 cohorts, n = 6,697): recurrence/cancer-specific mortality HR **0.83** (0.70–0.99), I² 49% (PMID **41829977**) — the **two meta-analyses disagree** | `Dietary-Observational` | Reverse causation (sicker patients eat less well) |
| Overall mortality in cancer patients | 17 studies | RR **0.96** (0.94–0.98) — PMID **41579434** (*Nutrition* 2026) | `Dietary-Observational` | An effect of this size is statistically significant and clinically marginal |
| Breast-cancer incidence | PREDIMED secondary endpoint, 4,152 women, **35 cases** | HR **0.32** (0.13–0.79) (olive-oil arm) — PMID **26365989** | `Clinical-Trial` (secondary endpoint, tiny event count) | Primary prevention, breast, not sarcoma |
| Biomarkers (hs-CRP, IL-6) | RCT meta-analyses | hs-CRP −0.98 mg/L (I² 91%); IL-6 −0.42 pg/mL (I² 81%) — PMID 24787907; 33 RCTs — PMID 41211687 | `Clinical-Trial` (biomarker) | Heterogeneity high; **not linked to tumour outcome** |

**Every row above is outside sarcoma.** *No trial or cohort in the sarcoma or Ewing-family setting was found*
(PubMed query on sarcoma/Ewing × diet/nutrition/omega-3/curcumin/green tea/polyphenol returned nutrition
*status* and prehabilitation papers only; ClinicalTrials.gov, Embase, Cochrane CENTRAL **not searched**).
**Effect sizes on existing-tumour outcomes are small** (HR 0.83–0.96, observational) **and an association is not
a mechanism**: the biomarker RCTs show that the pattern lowers CRP/IL-6; they do not show that doing so
changes tumour behaviour. Pattern-level benefit cannot be attributed to any single compound.

### 9.2 Isolated compounds

Isolated-compound evidence (§4–§8) is separate and **weaker for tumour outcomes**: supplement-level RCTs move
biomarkers; mechanisms at human exposure are unproven; interactions are documented for polyphenol-rich
products. **The epidemiological pattern benefit does not transfer to a supplement.** The ATBC/CARET/SELECT
precedents (high-dose isolated antioxidants *increased* harm) remain the warning against that inference;
they are owned by the V2 lead's Harms section.

**Note on PREDIMED citations:** the original 2013 NEJM publication (PMID 23432189) is flagged *Retracted
Publication* in PubMed; the corrected, republished analysis is PMID **29897866** (NEJM 2018; cardiovascular
endpoint). The cancer result above is the separate 2015 JAMA IM paper.

---

## 10. Systemic-inflammation modifier (NLR / mGPS) — carried as `host-biology-modifier-layer.md` states it

**Role (layer, ADR-0005):** a cross-cutting **conditioning/annotation** layer that attenuates or amplifies
V2/V4 and SOC tolerability. **Not a fifth vector. It never overrides real-data vector evidence.** It is one of
the three host factors with Clinical-grade evidence usable for stratification in sarcoma.

| Evidence | Result | Source | Tier / Rung |
|---|---|---|---|
| STS NLR meta-analysis (14 cohorts, 2,820 pts) | elevated NLR → OS HR **1.59** (1.28–1.97); DFS/PFS HR **1.28** (1.12–1.47) | PMID **30200120** (*Medicine* 2018; **resolves to PMC6133428 — closes the layer's open `[VERIFY]` on that item**) | `Clinical` (prognostic), P2 |
| mGPS in localized STS (n = 493, 6 hospitals) | mGPS best stratifier; 41% had evidence of systemic inflammation | PMID **34969280** | `Clinical` (prognostic), P2 |
| **Ewing-specific** (n = 122) | CRP/albumin HR 2.41, GPS 2.27, NLR 2.07, PLR 1.85 for poor prognosis; only CRP/Alb independent in multivariate | PMID **29033609** | `Clinical` (prognostic), **P1** |
| **Adult Ewing** (n = 133, 10 centres) | each GPS level: OS HR **2.67** (1.95–3.65), EFS HR **2.31** (1.44–3.69); association **strongest within 24 months, attenuating later** | PMID **42820668** (*Jpn J Clin Oncol* 2026) | `Clinical` (prognostic), **P1** |

**How the lens limits it.** NLR/CRP are **not self-interpreting**: the same rise reflects tumour-promoting
inflammation (1), productive activation (2) or treatment toxicity (3); NLR also moves with cytopenia and
supportive therapy independent of tumour biology. **Prognostic ≠ targetable** — a dietary change that lowers
CRP is not shown to change the prognosis the CRP predicted. **No NLR/CRP data on the index phenotype exist in
the repository.** Carried as stratifier and tolerability annotation only.

---

## 11. Era-A `anti-inflammatory-protocol.md` — defect record (recorded, **not fixed**)

File audited: `simulation-output/v2-compiler-protection/anti-inflammatory-protocol.md` (Era A; not edited —
ADR-0025 §1). Every identifier checked against NCBI E-utilities (`scripts/pubmed_fetch.py`) on 2026-12-27.

**Count: 6 defective identifiers/citation attributions; 1 identifier verified clean; 0 fabricated PMIDs.**

| # | What the file says | Live result | Defect |
|---|---|---|---|
| 1 | "Orlowski and Baldwin, *Science* 2002 — NF-κB review" | Real paper is **Orlowski & Baldwin, *Trends Mol Med* 2002, PMID 12127724** ("NF-kappaB as a therapeutic target in cancer") | **Wrong journal** |
| 2 | "PREDIMED (Estruch et al., NEJM 2013; corrected analysis 2018 …)" | 2013 original **PMID 23432189 is flagged *Retracted Publication***; file cites it as a live source (it does mention "corrected analysis 2018") | **Retracted original cited without a retraction notice** |
| 3 | The same sentence says PREDIMED "suggested reduced cancer incidence in MDP adherents" | The NEJM paper's endpoint is cardiovascular; the cancer result is the **breast-only** JAMA IM 2015 paper, **PMID 26365989** (35 cases) | **Misattribution** of the cancer finding |
| 4 | "Serhan CN, *Nature Reviews Immunology* — multiple landmark papers" | No identifier given (the file itself says "no specific PMID fabricated") | **Unresolvable citation slot** |
| 5 | "Resolvins have been shown to reduce radiation-induced lung inflammation in murine models (Serhan et al., multiple publications; **Haas et al.**, radiobiology literature)" | PubMed `Haas[au] AND (resolvin OR pro-resolving OR omega-3) AND radiation` → **0 records**; resolvin/protectin/maresin × radiation-lung query → **1 irrelevant hit (lipoxin A4, PMID 32811815)** | **Unresolvable author citation; the underlying claim not found** |
| 6 | "[no documented interaction with ifosfamide; DrugBank; FDA omega-3 monograph …]" | Source names without any record ID; the checklist requires *which sources were checked* | **Non-identifying source citation** |
| ✓ | **PMID 29897866** | Resolves: *NEJM* 2018, "Primary Prevention of Cardiovascular Disease with a Mediterranean Diet Supplemented with Extra-Virgin Olive Oil or Nuts", *Corrected and Republished Article* | **Clean** (but see #3) |

**Also recorded (not counted above):**
- **11 unsourced quantitative claims:** IKKβ IC₅₀ ~12–30 µM; curcumin 5–50 µM; EGCG 5–25 µM; quercetin
  10–50 µM; 6-gingerol 50–100 µM; plasma curcumin ~0.1–1 µM; EGCG ~0.1–1 µM; quercetin 0.01–0.5 µM; MDP
  relative risk "0.8–0.9"; "2–3 fish servings/week produce measurable SPM precursors"; ALA→EPA "~5–10%".
  The plasma figures happen to be broadly consistent with tonight's verified values (EGCG ≈0.15–0.17 µM;
  quercetin 0.052 µM; curcumin 0.51–1.77 µM only at multi-gram exposure, otherwise undetectable) and the
  MDP range with RR 0.86 — **consistency is not citation.**
- **Stale cross-reference:** §6 of that file imports another run's mRNA finding ("no documented persistent
  NF-κB / cytokine signal"). Not valid for run 6 (§2).
- **SCOPE violations (not reproduced, not restated):** person-directed regimen grading and verdicts, the
  "imminent ifosfamide" premise, and a whole-lung-irradiation argument built around a named individual — all
  inconsistent with `SCOPE.md` boundaries 1–4.
- **Era-A mechanism content that holds:** the cytokine → NF-κB → NOX2/iNOS/COX-2 pathway description, and
  the concentration-mismatch *direction* for polyphenols.

**Cross-lane defects found while verifying the layers I was told to use (not in the Era-A V2 file):**
- **`host-biology-modifier-layer.md`: Routy *et al.* *Science* 2018 is cited as PMID 29209380 — that PMID
  resolves to *Psychiatry Investigation* 2017, "Health Care Utilization and Expenditures of Patients with
  Diabetes Comorbid with Depression Disorder".** Correct PMID: **29097494** ("Gut microbiome influences
  efficacy of PD-1-based immunotherapy against epithelial tumors", *Science* 2018). Gopalakrishnan (PMID
  29097493) is correct. Also verified clean: PMIDs 34969280, 39921759, 34318390, 28490464, 31592179, and
  PMC6133428 (= PMID 30200120).
- **`findings-ranking.md` line 196** carries an Era-A row "Omega-3 … it's absent from the regimen" — a
  **person-directed** residue (SCOPE boundary 1). Flagged for the orchestrator; not edited.

**Retracted records seen and *not cited*:** PMIDs 35069780, 32775413, 28379605 (IL-6/sarcoma query);
32464231 (EGCG PK); 26393898 (quercetin PK); 36075939, 29843156, 23451189 (NF-κB concentration query).

---

## 12. Forward Hypotheses (not yet in the literature)

**[Forward Hypothesis FH1] Anti-inflammatory selectivity: state-1 suppression can be dissociated from the
DC-NLRP3/TLR4 efficacy arm of anthracycline therapy.**
- *Statement:* a dietary or pharmacological intervention that lowers macrophage/stromal NF-κB-IL-6 output
  (state 1) does **not** reduce doxorubicin-induced DC IL-1β/HMGB1-TLR4 priming (state 2) in a model with an
  intact immune system.
- *Basis:* PMIDs 19767732 and 17704786 establish the efficacy arm; diet barely moves IL-1β (PMID 36804260),
  suggesting dissociation is plausible but untested. `Theoretical`, confidence 0.30.
- *Test:* immunocompetent **imChCDS** CIC::DUX4 mouse model (PMID 41299516) ± omega-3-enriched or
  curcumin-containing diet × doxorubicin; read-outs: tumour regression, DC IL-1β, CD8 IFN-γ priming, macrophage
  programs by scRNA/spatial. **Falsifier:** reduced regression or reduced CD8 priming under the diet arm.
  Fusion-contingent in model choice (D1-type), so repeat in a non-fusion phenocopy model.

**[Forward Hypothesis FH2] Membrane n-3 enrichment as a persister-reservoir sensitiser (cross-lane with V1).**
- *Statement:* DHA/EPA loading of CD44-high / persister-like Ewing-proxy cells shifts GPX4-inhibitor
  sensitivity toward ferroptosis; the effect is absent in the chemo-sensitive CD99-high bulk.
- *Basis:* DHA cytotoxicity is GPX4-restrained (PMID 17431126, abstract read); persister state
  predicted GPX4-dependent (`CASE-BASELINE.md` §4); CD44-high Ewing state is ferroptosis/GSH-enriched
  (PMID 42925917). `Theoretical`, confidence 0.20.
- *Test:* sorted CD44-high vs CD99-high Ewing lines ± DHA × a GPX4 inhibitor ± ferrostatin-1; lipidomics for
  PUFA-PL incorporation. **Falsifier:** no IC₅₀ shift, or protection by ferrostatin absent. **All CRISPR/GPX4
  evidence is Ewing-proxy (CIC n = 0).**

**[Forward Hypothesis FH3] Inflammation-state classification as the missing interpreter of CRP/NLR.**
- *Statement:* the prognostic value of CRP/NLR/GPS in Ewing-family disease is concentrated in patients with a
  **low IFN-γ/CXCL9-CXCL10 signature**, because high CRP in IFN-high patients reflects productive state 2
  rather than state 1.
- *Basis:* the lens (ADR-0006); GPS prognostic in Ewing (PMIDs 29033609, 42820668); IFN-stimulated SLFN11 link
  (PMIDs 23570387, 30753225). `Theoretical`, confidence 0.30.
- *Test:* retrospective Ewing-family biobank with banked serum/FFPE: interaction term (GPS × CXCL9/10 or an IFN
  score) on OS/EFS. **Falsifier:** no interaction. Fusion-contingent readout (DUX4 blunts the IFN-γ arm:
  PMID 37092726), so stratify by fusion status where known.

**[Forward Hypothesis FH4] A transporter-substrate screen closes the oral-formulation hole in §8.2.**
- *Statement:* etoposide and/or cyclophosphamide are **not** OATP1A2/2B1 substrates (the dull answer) — or
  they are, and green tea catechins or naringin-class flavanones lower their oral exposure.
- *Basis:* PMIDs 43009441, 21204914, 17301733; oral etoposide in relapsed Ewing (PMID 39713774); no substrate
  data retrieved. `Theoretical`, confidence 0.25 that either is a substrate.
- *Test:* OATP1A2/OATP2B1-transfected cell uptake of etoposide / 4-hydroxycyclophosphamide ± EGCG/naringin
  (no human dosing needed). **Falsifier:** not substrates, or no inhibition at IC₅₀-range concentrations.

---

## 13. Atypical-case / driver-contingency notes (golden rule 9 — checked, not assumed)

| Claim class | Driver dependence |
|---|---|
| Host/macrophage/stromal inflammation; diet effects on circulating CRP/IL-6/TNF; omega-3; Mediterranean pattern; NLR/mGPS | **Fusion-agnostic** (act on the host system). Full weight. |
| Tumour-cell NF-κB readout | **Driver-contingent:** EWS-FLI1 impairs TNF-induced NF-κB transcription (PMID 20691659) — a statement about an EWSR1::FLI1 driver, **not** established for D1–D5. |
| Tumour-cell IFN-γ/STAT1/ISG and MHC-I | **Driver-contingent (D1/D2):** DUX4 CTD-containing fusions blunt them (PMIDs 37092726, 41299516). |
| SLFN11–IFN coupling | Driver-agnostic as a mechanism; **SLFN11 expression in this tumour is unmeasured** (and no SLFN11 data exist in CIC-DUX4 at all). |
| Any DepMap-derived expression or CRISPR claim | **None made here.** (If one were: report the 24 Ewing and 3 CIC-DUX4 lines separately; CRISPR is Ewing-proxy P1, CIC-DUX4 n = 0.) |

---

## 14. What I could not establish

1. **The mRNA inflammatory-context input — `UNEXAMINED`** (no run-6 summary; gate waived). Not "no effect".
2. **Any immune-infiltrate, macrophage-state, cytokine, CRP or NLR data on the index phenotype** (`K1`
   unresolved for a fourteenth consecutive night). Everything is transferred from Ewing, STS or non-sarcoma
   populations.
3. **Whether any dietary entry changes an existing sarcoma's outcome.** Not found in PubMed for sarcoma/Ewing
   × diet/nutrition/omega-3/curcumin/green tea/polyphenol; **ClinicalTrials.gov, Embase, Cochrane CENTRAL and
   bioRxiv not searched.**
4. **Whether a dietary compound alters tumour SLFN11.** 0 PubMed hits for the specific query; no other source
   searched. `UNEXAMINED`.
5. **Human validity of circulating SPMs as a readout of dietary omega-3** — contested (§6); I did not read the
   individual supplementation papers' methods.
6. **Any human PK/efficacy study of a dietary compound with vincristine, doxorubicin, cyclophosphamide,
   ifosfamide or etoposide** — none found. Whether etoposide/cyclophosphamide are OATP substrates —
   `UNEXAMINED`. The nadolol primary paper was not retrieved.
7. **The cell-line NF-κB concentrations** (5–50 µM etc.) — unsourced in Era-A and not re-sourced; carried
   `[VERIFY]`. Resveratrol, thymoquinone and 6-gingerol human PK not searched.
8. **Anti-platelet/bleeding effect of omega-3** and **NSAID–ifosfamide nephrotoxicity** — both carried from the
   layers/Era-A as class statements `[VERIFY]`; my NSAID × ifosfamide query returned no on-point primary source.
9. **Perishable regulatory/trial status:** none claimed; none verified (IL-6/IL-6R agents not examined).
10. **Entailment scores are reading-order triage only.** Two flagged results were re-read: the "TAM density
    predicts survival in Ewing" claim scored *contradiction* (0.88) against PMID 41896958, which is correct for
    that cohort but **conflicts with PMID 21771572** — reported as unresolved; the "survivors: not
    significant" claim scored *contradiction* (0.65) against PMID 28954418 although the abstract says exactly
    that (NLI negation weakness; reading governs); the curcumin "detectable up to 8 g" claim scored
    *contradiction* (0.99) — my claim was wrong and the abstract says none was detected.
11. **Grounding:** `scripts/openmed_ner.py --team v2-anti-inflammatory` ran (exit 0; 33 hits). It recognised
    29 of the 30 chemicals submitted (**not "maresin 1"**) and *Ewing sarcoma*/*soft tissue sarcoma*; **it did not recognise any gene or
    cytokine entity (IL6, STAT3, TNF, NLRP3, SLFN11, …) because this team has no gene model**, and "small
    round-cell sarcoma" resolved only to *sarcoma* (0.628). Grounding is not fact-checking.

---

## 15. Bibliography (every PMID below returned from NCBI E-utilities this session)

11712783 · 16545122 · 18559556 · 12376503 · 12184788 · 15958649 · 12209378 · 16869998 · 43027674 · 43009441 ·
37639334 · 33048477 · 31997084 · 39551720 · 21204914 · 11823753 · 17301733 · 33210911 · 27777271 · 28828541 ·
19190249 · 19500098 · 25669488 · 39713774 · 19767732 · 17704786 · 23570387 · 30753225 · 40856812 · 37092726 ·
41299516 · 20691659 · 26215971 · 21771572 · 41896958 · 28851899 · 42925917 · 38334625 · 35732118 · 40986513 ·
42982366 · 24787907 · 41211687 · 35831971 · 34606391 · 33232407 · 32790827 · 36804260 · 42665162 · 42264331 ·
28954418 · 41829977 · 41579434 · 26365989 · 29897866 · 23432189 (retracted) · 12127724 · 32811815 · 17431126 ·
38017288 · 37049499 · 39204450 · 30200120 · 34969280 · 29033609 · 42820668 · 29097494 · 29097493.
Scratch retrievals: `/tmp/v2n16-ai/` (not part of the repository). Grounding:
`simulation-output/v2-compiler-protection/v6/grounding-anti-inflammatory.tsv`; entities in
`entities-anti-inflammatory.txt` (same folder).

*Research-simulation note, not medical advice. This document describes published pharmacology and the
framework's weighting of evidence; it is not a recommendation to start, stop, modify, time or substitute any
food, supplement, drug or treatment for anyone.*
