# V2 DNA Repair Specialist — Cofactor Support, Re-read Against a Repair-Limited Tumour (Run 6, night 16, 2026-12-27)

**Summary:** Five DNA-repair cofactor entries (zinc, magnesium, folate/B12/B6, selenium, NAD⁺ precursors), each under the three-scenario framework (documented deficiency / replete supplementation / high dose), **each resolved — or explicitly not resolved — against the Era-B fact that the index phenotype's chemo-sensitivity is modelled as *repair-limited*, so that a vector whose goal is to improve repair fidelity may be improving the tumour's repair too.** It excludes: any statement about a named or implied individual, any dose/start/stop/timing, any junction- or fusion-dependent intervention, and anything tumour-directed.

**Confidence: Low–medium overall.** The deficiency-correction mechanisms are well-grounded biochemistry; the *net* effect of a systemic cofactor on a repair-limited tumour is, for most entries, **not resolvable at the level of a systemic nutrient** — and that is the finding, not a gap to be papered over.

> **Research simulation / hypothesis generation only. NOT medical advice. Not a testing or treatment recommendation. SCOPE.md is normative and overrides this file.** Nothing here is specific to any person; the unit of analysis is the disease phenotype and published pharmacology. Published trial doses appear only in prose as what a trial administered, with its citation.

---

## 0. Framing corrections and what this file is (and is not) a continuation of

**Tier convention used here.** The contract defines `Clinical-Trial` around sarcoma / fusion-driven cancers. RCTs cited below (SELECT, folic-acid, nicotinamide) are **non-sarcoma, Directness P4** trials; they are tagged `Clinical-Trial` for the *kind* of evidence and the Directness caveat carries the transfer discount. Tier never promotes confidence.

The Era-A file (`../dna-repair-support.md`, authored under the canonical-CIC-DUX4, person-directed framing) is **preserved, not edited**. This file does not reproduce, restate or update its person-directed content (header, the "Patient assessment" paragraphs, §6 patient synthesis, §7 regimen walk-through, and Forward Hypothesis A's treatment-window timing — all out of scope under `SCOPE.md` boundaries 1–4). Three corrections to the Era-A framing, per `CASE-BASELINE.md`:

1. Ifosfamide is not "imminent". It has been **given** (4 cycles) with a complete radiographic response of relapsed lung nodules (`CASE-BASELINE.md` §2). Era-A's "imminent high-dose ifosfamide" is false and is not carried.
2. **No P0 anchor.** CIC-DUX4-direct evidence is discounted to the D1+D2 posterior (~0.42); Ewing/round-cell evidence up-weighted but D4 is *tied* with D1 (**D1 0.311 ≈ D4 0.306, overlapping 90% CIs — a coin flip**); fusion-agnostic evidence keeps full weight. Era-A's "Atypical-Case Note" (§9: "all cofactor recommendations are fusion-agnostic") was **assumed, not checked** (golden rule 9 / ADR-0029) — checked per entry below.
3. Era-A's goal statement ("support repair in at-risk neighbouring progenitors") never confronted the fact that the tumour's chemo-sensitivity is a **repair deficit**. That confrontation is this file's purpose.

**Era-A mechanism content that survives** (cofactor roles in replication/repair enzymes) is re-sourced below; **three Era-A identifiers and one claim fail live verification** — see §9.

---

## 1. The central problem, stated precisely

`CASE-BASELINE.md` §4 reads the DDR state as **sensing-competent, repair-limited, predicted SLFN11-positive (0.937, 90% CI 0.820–0.984 — *predicted, never measured*)**. That read is the best explanation for two deep responses. V2's stated goal is the opposite lever: *improve repair fidelity*. Three distinctions do the work, because "repair-limited" can mean two different things:

| Kind of repair limitation | Example | Does a systemic cofactor relieve it? |
|---|---|---|
| **A. Imposed by a brake/lesion** — a protein or gene defect, not a substrate shortage | SLFN11 binding stressed forks and "impair[ing] DNA repair by binding to and functionally inhibiting DNA repair complexes" (PMID **41620417**, Ewing PDX models; `Preclinical-Cell`); an HR/ARID1A lesion | **Mechanistically unlikely** — the cofactor is not what is missing. `Mechanistic`, confidence 0.55. *Testable (FH-V2.1).* |
| **B. Substrate-limited deficiency** — a real nutritional shortage of Zn/Mg/folate/Se/NAD⁺ | Zinc depletion raises strand breaks and blunts p53 DNA binding (PMID **12481036**, **19515738**) | **Yes, in every cell that is deficient, tumour included** — correction is **non-selective**. |
| **C. Supply-dependent backup repair** — the brake is intact, but residual repair routes burn a cofactor | PARP1-dependent repair consuming NAD⁺; dNTP supply under replication stress | **Possibly — this is the route by which supplementation could protect the tumour**, and it is the branch that becomes dominant if SLFN11 is negative (§5). |

**Consequences used throughout:** (i) correcting a *documented deficiency* restores substrate everywhere and is **a different intervention in direction as well as magnitude** from supplementing a replete system; (ii) a systemic nutrient **cannot be compartment-selective** unless a transporter/enzyme difference between progenitor and tumour has been *demonstrated* — I found no such demonstration for any entry in the round-cell family; (iii) where a published tumour-side effect points **the opposite way** from the normal-tissue rationale, that is stated as a conflict, not averaged.

**What I do not claim:** that a cofactor *would* rescue the tumour's repair. A1 is a reason to expect it would not in an SLFN11-positive tumour; that expectation rests on one mechanistic reading and is **assumption-contingent** (§5).

---

## 2. Summary table (ranked by defensibility as a V2 entry *after* the tension is applied)

No dose column, by design. "Compartment-selective?" means demonstrated progenitor-vs-tumour selectivity.

| Rank | Entry | Tier of strongest *supportive* claim | Confidence (supportive claim transfers & nets favourable here) | Compartment-selective? | Deficiency vs replete — same direction? | Tension status | Flips if SLFN11 IHC negative? |
|---|---|---|---|---|---|---|---|
| 1 | **Magnesium** | Established (cofactor biochemistry); Mechanistic (V2 benefit) | 0.40 that V2 adds anything beyond existing electrolyte care | **No** | Deficiency correction restores; replete = no demonstrated gain; review-level signal that Mg *promotes established tumours* (PMID 11295157) | **Admitted non-resolution** — non-selective; V2 adds no lever beyond clinical electrolyte care | **No** |
| 2 | **Folate / B12 / B6** | Mechanistic (human uracil data, PMID 9096386) | 0.30 | **No** | **Opposite directions**: deficiency → uracil misincorporation & chromosome breaks; excess/folic-acid → neoplasia signals in RCTs | **Partly resolved** (deficiency ≠ excess); tumour-side net **unresolvable** | **Strengthens adverse read** (dNTP buffering of replication stress) |
| 3 | **Zinc** | Mechanistic | 0.30 | **No** — and tumour-side effects point **both ways** (p53 sensitisation *and* PARP1 support) | Deficiency restores p53/PARP function everywhere; excess → copper deficiency | **Unresolvable at systemic level** (depends on unmeasured tumour *TP53* status) | Partly (PARP1-support arm grows) |
| 4 | **Selenium** | Mechanistic | 0.20 | **No** — and the only tumour-selectivity data cut toward the **tumour/reservoir** (GPX4) | Biphasic; SELECT null; harm at high baseline status (PMID 24563519) | **Unresolvable**; rank-lowering; **cross-lane flag to V1/V3** | Partly (TXNRD1→RNR dNTP arm grows) |
| 5 | **NAD⁺ precursors** | Mechanistic / Preclinical-Animal (immune & neuropathy arms elsewhere) | 0.15 | **No** — registered **conflict** with `L-NAD-feed` (§4) | Replete supplementation has **no** trial in any sarcoma; deficiency in the clinical sense (frank niacin deficiency) is a different entity | **Conflict, stated not resolved** | **Yes — strengthens the adverse read most** |

Ranks reflect the tension, not raw mechanism: Mg ranks first because nothing about it is contested *and* nothing about it is a V2 lever; NAD⁺ ranks last because it is the only entry where a registered tumour-side finding points directly against the entry.

---

## 3. Entries

### 3.1 Zinc

**Mechanism.** Zinc is a structural cofactor of the **p53 DNA-binding domain** (metal ions, most probably zinc, stabilise the wild-type conformation; chelation drives the mutant conformation, reversibly — Hainaut & Milner 1993, PMID **8467489**; cell-based protein biochemistry, tagged `Mechanistic`, confidence 0.85) and of **PARP1's zinc-finger damage-sensing domains** (three zinc fingers, the first with unusually low zinc affinity; zinc depletion by TPEN impaired H₂O₂-induced PARylation and raised strand breaks, while zinc overload *increased* the PARylation response, HeLa S3 — PMID **33645215**; `Preclinical-Cell`).
**Deficiency state.** Low intracellular zinc → oxidative DNA damage, loss of p53/NF-κB/AP1 DNA binding, restored by repletion (rat glioma C6, PMID **12481036**; `Preclinical-Cell`); in healthy men, 6 weeks of dietary zinc restriction raised strand breaks in blood cells and repletion reversed it (n = 9, PMID **19515738**; human physiological study — tagged `Mechanistic`, small and unblinded design, confidence 0.6).
**Replete supplementation.** No benefit documented for repair [no direct citation; absence of evidence — none found in PubMed, 296-record pool, 2026-12-27].
**High dose.** Zinc-induced copper deficiency is documented — anaemia/cytopenia and neurological presentations (PMID **3335323**; review PMID **37070154**, *Br J Clin Pharmacol* 2023; case report e.g. PMID **40700102**; titles/abstract-level — label/ODS not checked). `Mechanistic` (documented clinically, not label-verified), 0.85. Cytopenia from copper deficiency is clinically confusable with marrow suppression — a pharmacology statement, not applied to anyone.
**Unsupported Era-A claim.** "Ku70/Ku80 (XRCC6/XRCC5) zinc-binding domains required for stability" — **no source found** in three PubMed queries (Ku70/Ku80 × zinc; Ku structure; zinc × NHEJ); the *titles* of the retrieved Ku structural papers (e.g. PMIDs 37256950, 43155058) give no indication of a Ku zinc domain (abstracts not read), and the zinc-finger protein ZNF384 (PMID 34772923) is a Ku *adaptor*, which is a different claim. Ku is not a canonical zinc-finger protein [mechanism inferred from structure literature; not a positive proof of absence]. **Dropped as a V2 mechanism.** The supportable zinc→repair routes are p53 and PARP1.

**Tension resolution (entry-level).** *Not compartment-selective, and the tumour-side literature runs both ways:*
- **Arm 1 (zinc sensitises):** adding ZnCl₂ to low-dose doxorubicin activated wild-type p53 and increased effect in **p53-WT** colorectal cancer cells *and* xenografts (Garufi 2015, PMID **26297485**; `Preclinical-Animal`, P3 transfer). In a p53-competent tumour this is a *pro*-kill direction.
- **Arm 2 (zinc supports repair):** the PARP1 data above — support for repair backup.
- **Which arm dominates depends on tumour *TP53* status, which is unmeasured.** Ewing sarcoma carries TP53 mutation in ~7% (WGS, n = 112, Tirode 2014, PMID **25223734**; co-occurring with STAG2 and poor outcome); **I found no TP53 series for CIC-rearranged sarcoma** (PubMed query "CIC-DUX4 sarcoma TP53 genomic profiling" → 0 records, 2026-12-27; GEO/cBioPortal not searched).
- **Verdict: unresolvable at the level of a systemic nutrient.** The nutritional-deficiency repair defect (Kind B) is distinct from the SLFN11 brake (Kind A); correcting B does not touch A. **That is why zinc ranks 3, not 1.**

**Chemo screening — zinc:** CYP3A4: none found in PubMed (5-query sweep, 2026-12-27; DrugBank/NCCN **not** checked this session) | P-gp: none found, same source | ROS-axis: no supplement-level concern identified; not screened for ifosfamide specifically | Other: **copper displacement at excess (PMID 37070154)**; anaemia confound | Citation: PMIDs above.
**Evidence in CIC-DUX4 specifically?** None direct. **Fusion-agnostic as a mechanism; tumour-side direction is p53-status-contingent, not fusion-contingent.** Directness: P4 (pathway-only) for the tumour side; P3 for Garufi.

---

### 3.2 Magnesium

**Mechanism.** Mg²⁺ is an essential cofactor "in almost all enzymatic systems involved in DNA processing", specific to replication fidelity and required in nucleotide-excision, base-excision and mismatch repair (Hartwig 2001, PMID **11295157**; review-level, tagged `Mechanistic`, 0.8). The same review states magnesium "appears to be protective at early stages but **promotes the growth of existing tumors**" — a two-directional statement of exactly the type the tension predicts, but review-level and 25 years old (confidence 0.35).
**Deficiency.** Platinum-induced renal Mg wasting is classic: hypomagnesaemia in 23/44 evaluable cisplatin patients with inappropriate renal Mg loss documented (Schilsky 1979, PMID **375794**; human observational series — no vocabulary tier fits cleanly, tagged `Mechanistic`; class pharmacology, label not re-verified this session). **Correction to the framing I was given: the ifosfamide–magnesium link is much thinner than the cisplatin one.** In a long-term paediatric series *without* platinum, hypomagnesaemia was seen in **1.2%** (Oberlin 2009, PMID **19826134**); ifosfamide toxicity is characteristically a **proximal tubulopathy/Fanconi pattern**, and a paediatric series states that cisplatin's Mg loss "clearly differs from IFO-mediated tubulopathy" (PMID **8486147**). A nursing-oncology review lists ifosfamide among agents that cause hypomagnesaemia (PMID **35604734**) but that is a weak source for a magnitude. **Net: cisplatin → well documented; ifosfamide → reported, uncommon in the long-term series I retrieved, magnitude not established here.** Cisplatin is not part of VDC/IE.
**Replete / high dose.** No repair benefit documented [no direct citation]; hypermagnesaemia risk rises with reduced renal function (standard pharmacology; not independently re-sourced this session).

**Tension resolution.** **Admitted non-resolution, and a reason the entry ranks as it does:** Mg²⁺ is non-selective, rarely rate-limiting outside true depletion, and the tumour's repair limit (Kind A) is not a Mg shortage. Where magnesium *is* depleted, correction is an **electrolyte matter managed under standard supportive care**; V2 adds a rationale (polymerase fidelity) but **no additional lever, and no demonstrated V2 benefit**. The Hartwig "promotes existing tumours" signal is the only tumour-side arrow and it is weak. *Rank 1 only in the sense that nothing here is contested.*

**Chemo screening — magnesium:** CYP3A4: none found in PubMed sweep (not DrugBank-checked) | P-gp: same | ROS-axis: none | Other: **renal handling — platinum-induced wasting (PMID 375794); ifosfamide tubulopathy (PMIDs 19826134, 8486147)**; oral Mg can chelate some co-administered drugs (class pharmacology; not re-sourced) | Citation above.
**Evidence in CIC-DUX4?** None direct. Fusion-agnostic. Directness P4.

---

### 3.3 Folate / B12 / B6

**Mechanism (deficiency).** Folate deficiency impairs dUMP→dTMP methylation (thymidylate synthase), so **uracil is misincorporated into DNA**; in the human study of record this was ~4 million uracils per cell with **chromosome breaks that reversed on folate** (Blount 1997, PMID **9096386**; human DNA, abstract-level; tagged `Mechanistic`, 0.7). Related in-vitro work: Duthie 1998, human lymphocytes (PMID **9806758**). **B12** enters through methionine synthase (the "methyl-folate trap"); **B6** through SHMT [no direct citation; textbook one-carbon biochemistry — not re-sourced this session, `Mechanistic`]. B6 sensory neuropathy at supplement-level intake is established toxicology [no direct citation this session].
**The other direction — folic acid/excess.** All of the following are **prevention-setting** data, none in an established sarcoma, so the "excess in established neoplasia" literature is **thinner than its reputation**:
- **RCT:** folic acid for people with a prior adenoma did not reduce adenoma risk; second-interval advanced-lesion RR **1.67 (1.00–2.80, P = .05)** (first interval 1.32, NS), more ≥3-adenoma and **non-colorectal cancers** (Cole 2007, PMID **17551129**, NCT00272324; the trial administered 1 mg/d). `Clinical-Trial`.
- **Same trial, prostate:** HR 2.63 (1.23–5.65) for folic-acid vs placebo; the authors flag *folic-acid supplements vs natural folate* as possibly different (Figueiredo 2009, PMID **19276452**). `Clinical-Trial`.
- **Pooled trials:** 13 RCTs, 49,621 participants, overall cancer RR **1.06 (0.99–1.13, p = 0.10)** — *not* significant (Vollset 2013, PMID **23352552**); homocysteine-lowering meta-analysis, cancer RR 1.05 (0.98–1.13) (Clarke 2010, PMID **20937919**). **So the signal is real in two trials and not confirmed in the pooled analyses** — stated as such, confidence 0.4 that excess folic acid promotes neoplasia in humans.
- **Timing in a mouse model:** early dietary folate suppressed ileal polyps, and later "folate supplementation appears to have an opposite effect" (Song 2000, *apc*Min, PMID **11034085**; `Preclinical-Animal`) — the closest published statement of a deficiency-vs-established-neoplasia split.

**Tension resolution.** **Partly resolved: direction differs by state.** Deficiency correction restores thymidylate supply in every cell (non-selective — the tumour, which is cycling with high proliferative fraction per `CASE-BASELINE.md` §4, is the *higher*-demand compartment); folic-acid excess in the replete is where the neoplasia signals sit. **Tumour-side net is unresolvable here**: I found no folate-status study in Ewing/CIC and cannot say whether nucleotide-pool sufficiency would *buffer* the replication stress that ifosfamide crosslinks exploit — that route is `Theoretical` (0.2). Dietary folate vs folic acid should not be pooled (Figueiredo's own caveat).

**Chemo screening — folate/B12/B6:** CYP3A4: none found (PubMed sweep; DrugBank not checked) | P-gp: none found | ROS-axis: none | Other: **antifolate interaction applies to methotrexate-containing regimens, which are *not* VDC/IE** (class pharmacology; not re-sourced); folate as rescue is established practice for antifolates | Citation: PMIDs above.
**Evidence in CIC-DUX4?** None direct. Fusion-agnostic. Directness P4 (tumour side), P3 for the adenoma data.

---

### 3.4 Selenium

**Mechanism.** Selenocysteine in selenoproteins — **TXNRD1/2** (reduce thioredoxin → ribonucleotide reductase reducing equivalents, and the Ref-1/APE1 redox axis) and **GPX1/GPX4**. The TXNRD1→RNR/Ref-1 links are textbook [no direct citation this session; `Mechanistic`, 0.6]. Selenium as a modulator of cancer-cell growth is "strictly concentration-dependent" — lower for survival, higher growth-inhibitory — and **TrxR is induced in tumour cells and is a component of the resistant phenotype** (Selenius 2010 review, PMID **19769465**; `Mechanistic`).
**Narrow window / biphasic.**
- SELECT: 35,533 men, selenium 200 µg/d as L-selenomethionine → prostate-cancer HR **1.04** (99% CI 0.87–1.24) — null (Lippman 2009, PMID **19066370**; `Clinical-Trial`). **Era-A cited the wrong paper for this** (§9).
- Conditional on baseline status: supplementation "had no effect among men with low selenium status … but **increased the risk of high-grade PCa among men with higher selenium status by 91% (P = .007)**" (Kristal 2014, PMID **24563519**; `Clinical-Trial` secondary analysis). **So even in lower-status men there is no demonstrated cancer benefit, and in higher-status men there is harm** — the empirical shape of the U.
- Supportive-care trials are inconsistent and the 2026 meta-analysis' primary analysis (4 studies, 188 participants) was "inconclusive" (Chang 2026, PMID **42909097**; older Cochrane review PMID 16856073).
**Where the tumour comes in — and why selenium ranks 4.**
- **GPX4 needs selenocysteine to resist peroxide-induced ferroptosis** (Ingold 2018, PMID **29290465**; `Preclinical-Animal`), and a **paediatric solid-tumour model is selenium-*supply* limited**: MYCN-amplified neuroblastoma depends on LRP8-mediated selenocysteine uptake to translate GPX4 (Alborzinia 2023, PMID **37435859**; orthotopic xenografts; `Preclinical-Animal`, P3). If a round-cell tumour — or its slow-cycling reservoir — is similarly supply-limited, selenium supply relieves the limitation **in the tumour compartment, the opposite of V2's intent**.
- **Cross-lane link (flag to V1/V3):** the V3 layer holds `GPX4` as a dependency in **27/27 Ewing lines (DepMap 24Q4 CRISPR; CIC-DUX4 n = 0 — unmeasured, not refuted)** and persister GPX4 dependence (Hangauer 2017, PMID **29088702**), with the bulk-vs-reservoir selectivity claim `[VERIFY]`-tagged (`chemosensitivity-ddr-cellstate-layer.md` FH-10.2). Selenium is the **supply side of that same node**; whether selenium supply is limiting in either compartment is **unmeasured** (LRP8/SELENOP in round-cell lines: not searched).
**Tension resolution.** **Unresolvable, and rank-lowering.** The only compartment-selectivity data I found point toward the **tumour** (high-affinity selenium uptake in malignant drug-resistant cells per Selenius 2010; LRP8-limited GPX4 in neuroblastoma), the clinical record shows harm at high status, and benefit claims for repair rest on biochemistry alone. ROS-axis: no published evidence that selenium blunts ifosfamide (alkylation-primary) was found; supplement-level antioxidant interference with ROS-dependent chemotherapy is the standard class concern [`sarcoma-chemo-interactions` §4] and is **not** adjudicated here.

**Chemo screening — selenium:** CYP3A4: none found (PubMed sweep; DrugBank not checked) | P-gp: none found | ROS-axis: **class concern at supplement level, mechanistic only; no ifosfamide-specific data found** | Other: narrow window (PMID 24563519) | Citation above.
**Evidence in CIC-DUX4?** None direct. **Fusion-agnostic as a mechanism; the GPX4-dependence half is an Ewing-proxy P1 number (CRISPR n = 0 on the CIC branch, ADR-0029/0031).**

---

### 3.5 NAD⁺ precursors (nicotinamide, NR, NMN) — thin evidence and a registered conflict

**Mechanism.** NAD⁺ is the ADP-ribose donor for PARP1/2 and substrate for SIRT1/SIRT6 and CD38/SARM1 chemistry. `Established` biochemistry; transfer to a *benefit* is `Mechanistic`.
**Clinical evidence is very thin, and I could not find any in the relevant setting.**
- **ClinicalTrials.gov API, 2026-12-27:** `nicotinamide riboside sarcoma` → 0 studies; `nicotinamide mononucleotide sarcoma` → 0; `nicotinamide riboside chemotherapy` → 4, of which the relevant two are **NCT03642990 (TERMINATED)** and **NCT04112641 (ACTIVE_NOT_RECRUITING)**, both **chemotherapy-induced neuropathy** studies, not tumour-outcome studies. *Not searched:* EU CTIS, ISRCTN, ChiCTR, supplement-trial grey literature. (Registry status is perishable — dated.)
- The one large RCT of an NAD⁺ precursor against a cancer endpoint is **nicotinamide for skin-cancer chemoprevention** — 386 participants, 500 mg twice daily for 12 months, 23% fewer new non-melanoma skin cancers (95% CI 4–38) (Chen 2015, PMID **26488693**; `Clinical-Trial`). It concerns UV-damage prevention in a high-risk population, **not treatment of an established round-cell sarcoma**, and does not transfer (Directness P4, confidence 0.1).
**Three scenarios.** *Documented deficiency:* the clinically documentable state is frank niacin deficiency, an `Established` nutritional entity; "NAD⁺ insufficiency" as a measured clinical state does not exist as an accepted diagnosis [no direct citation]. *Replete supplementation:* **no sarcoma trial exists** (above). *High dose:* nicotinamide is a product inhibitor of PARP/sirtuin enzymes at high concentration [no direct citation this session; mechanism inferred from product-inhibition biochemistry] — i.e. "more precursor = more repair" is **not even monotone in the normal-tissue direction**.

---

## 4. The NAD⁺ conflict with `L-NAD-feed` — stated as a conflict, **not resolved**

**This entry's premise (V2 normal-tissue rationale):** raising NAD⁺-precursor supply supports PARP/sirtuin-dependent repair in at-risk normal cells.
**The registered finding it collides with** (`simulation-output/leads-register.md`, row `L-NAD-feed`): *"NAD⁺ salvage is load-bearing in the round-cell family, so raising precursor supply is the wrong direction for the tumour arm."*

| | Night 7 (2026-12-23) | **Night 8 (2026-12-24) — current** |
|---|---|---|
| Confidence | **0.80** (that NAD⁺ salvage is a selective pharmacological vulnerability) | **0.65**, *down from 0.80* — "survives the hardest test available and is cut down to size by it" |
| Status | `EXPLORING` | `EXPLORING` |
| Basis | GDSC 8.5 daporinad/FK866: round-cell median IC50 **2.14 nM vs 70.8 nM** pan-cancer (GDSC1; p = 6.6×10⁻⁶), **2.63 vs 20.1 nM** (GDSC2; p = 5.5×10⁻⁵); two independently screened arms; **adequacy gate (K-B0) passed first** | **~40% of the effect is general drug-sensitivity of round-cell lines** (z −1.164 → −0.697; −0.923 → −0.556, GDSC2 p = 0.047 at the edge); daporinad ranks **27/375 and 48/286** by round-cell selectivity — top decile, **2–3× less selective than talazoparib/olaparib/niraparib/irinotecan/SN-38** |

(The task brief quoted the night-7 value; the register's latest row for this lead is night 8, and **both are reported** — the lead has not been `KILLED` or `STALLED`.)

**Bounds that travel with it (all from the register, not recomputed here):**
1. **Fusion-contingent.** PMID 28160567 (Mutz 2017) shows **EWS-FLI1 knockdown reduces FK866 sensitivity** (IC50 mostly <1 nM in EWS-ETS-positive lines; `Preclinical-Cell`). 21/21 GDSC1 and 15/16 GDSC2 round-cell lines are Ewing; **the one CIC-DUX4 line with GDSC pharmacology (TE441T) is the *least* sensitive in its arm — n = 1, a direction only.** A registered tension (`L-NAD-feed-naprt-cic`): CIC-DUX4 lines are *NAPRT*-LOW (3.786/0.888/1.251 vs Ewing median 4.991, DepMap 24Q4 expression; three values given individually, line-to-value order not re-verified), which predicts **more** sensitivity — yet TE441T is **less** sensitive, and this survived 8 estimator combinations. It is still **one cell line**.
2. **The two halves of the register's own evidence disagree.** DepMap 24Q4 **CRISPR** *NAMPT* gene effect in round-cell lines is **indistinguishable from pan-cancer** (−0.394 vs −0.292, p = 0.295; only **8/27** below −0.5). The 27 are the **Ewing CRISPR cohort (ADR-0031); CIC-DUX4 n = 0, so this is an Ewing-proxy P1 number**. Pharmacology says selective; CRISPR says not; the reconciliations (21-day adaptation, NAPRT bypass, off-target) were not tested.
3. **The register's own caution 1:** it is an observation about a **NAMPT-inhibitor drug in cell culture, not a statement about a supplement**. The row's *headline* extrapolates from "these cells depend on salvage under acute pharmacological blockade" to "raising precursor supply is the wrong direction." **That extrapolation is the conflicting claim; the experiment behind it is a NAMPT-inhibitor sensitivity screen.** Nothing registered measures what raising precursor supply does to either compartment.

**Why this is a conflict and not a footnote, tier by tier:**
- **Against the V2 NAD⁺ entry (tumour side):** (a) round-cell/Ewing lines are NAMPT-inhibitor-sensitive and EWS-FLI1 maintains *PARP1* expression (Brenner 2012, PMID **22287547**; `Preclinical-Animal`), so NAD⁺ consumption and salvage are plausibly high in the Ewing branch; (b) in a **PDAC mouse model, nicotinamide and NMN conferred chemotherapy resistance and supported tumour growth** (PMID **41724424**, *Cancer Lett* 2026; `Preclinical-Animal`, P3); (c) **NAD⁺ restriction boosted melphalan — an alkylator — in myeloma** (PMID **39661983**, *Blood Adv* 2025; `Preclinical-Cell`, P3); (d) a nicotinamide catabolite reduced cyclophosphamide effect in a murine breast model (PMID 39795893; metabolite, not precursor — mechanism only).
- **For it (normal-tissue and immune side), and it is genuinely mixed:** NR protected against paclitaxel neuropathy **and enhanced paclitaxel's anticancer activity** in the same mouse study (PMID **39128506**) — a direct counter-example to "precursors protect the tumour"; and `L-NAD-immune` (night 7, 0.55 *that the mechanism is real in other tumour types*, **no transfer claim**, explicitly "NOT actionable", *argued in the opposite direction in the same literature*) holds that NAD⁺ supports effector T/NK persistence. **`L-NAD-feed` and `L-NAD-immune` point in opposite directions and nothing registered adjudicates; the register states "that is the finding."**
- **Killed/stalled rows — not used as live:** `L-NAD-cd38` (tumour-intrinsic CD38→adenosine route; **KILLED**, two independent nights), `L-NAD-timeout` (an NAD/quiescence term; **KILLED, pre-registered**), `L-NAD-kmo` (b) kynurenine→AHR→NK mechanism (effectively **killed**). None is cited as support for or against this entry.

**Disposition.** I carry the NAD⁺ entry at **rank 5, tier Mechanistic, confidence 0.15, "HOLD — registered conflict."** I do **not** resolve it. Era-A's Forward Hypothesis A (post-ifosfamide NAD⁺ repletion in a specific treatment window) **is not carried forward**: it times an intervention to a treatment window (`SCOPE.md` boundary 4), it is unsourced on its quantitative claims, and it collides with this row.

**Chemo screening — NAD⁺ precursors:** CYP3A4: none found in PubMed sweep (DrugBank not checked); a nicotinamide catabolite shifted hepatic CYP2C9/CYP3A4 protein in mice (PMID 39795893; metabolite, murine) | P-gp: none found | ROS-axis: PARP/DNA-damage-signalling effect is the concern, not ROS per se | Other: **mechanistic opposition to DNA-damaging chemotherapy via supported repair/proliferation (PMID 41724424)**, but see PMID 39128506 | Citation above.
**Evidence in CIC-DUX4 specifically?** None direct for any NAD⁺ claim. **Fusion-contingent half (Ewing/EWS-FLI1) must not be read as a CIC-DUX4 claim; the CIC branch is pharmacologically distinct in the one line tested.**

---

## 5. The unmeasured variable: what changes if SLFN11 IHC is negative

`CASE-BASELINE.md` §8: *"SLFN11 IHC is negative → the §4 DDR read fails; chemo-sensitivity runs through another route (e.g. HR/ARID1A) and the ATR/CHK1i branch opens."* This section is a **conditional analysis, not a testing recommendation**.

**Why the negative branch is live and not a tail:** SLFN11 is `predicted` (0.937), never measured. Independently, in DepMap 24Q4 **expression**, all three CIC-DUX4 lines sit below the Ewing median for *SLFN11* — **0.275 / 0.903 / 0.029 vs Ewing 6.512 (24-line expression cohort)** — carried from `L-RC-BRANCH-SPLIT` (7/7 lane genes split, 0/5 housekeeping controls do); line-to-value order not re-verified here. n = 3 is a **direction**; **p = 3.4×10⁻⁴ is the attainable floor and means complete separation, not a precise probability.** The register's own phrasing is that SLFN11 is "off" on the CIC-DUX4 branch. With **D1 at 0.311**, a negative result is far from negligible. (Also: SLFN11 in sarcoma is **not** a clean predictor in humans — PMID 34413129: expressed in 69% of paediatric sarcomas incl. 90% of Ewing by IHC, with **no association with outcome** in the retrospective cohort; PDOX from a recurrent Ewing sarcoma was high-SLFN11 and non-responsive.)

| Entry | If SLFN11 **positive** (Kind A brake) | If SLFN11 **negative** (repair limit via another route → Kind C backup repair matters) | Flips? |
|---|---|---|---|
| **Magnesium** | non-selective electrolyte hygiene; no V2 lever | unchanged | **No** |
| **Zinc** — deficiency correction | restores p53/PARP in all cells; tumour net ambiguous | unchanged | **No** (sign remains ambiguous either way) |
| **Zinc** — PARP1-support arm | weak (brake is upstream of repair backup) | **grows**: PARP1-dependent backup repair is a more likely load-bearing route | **Strengthens adverse read** |
| **Folate/B12/B6** | tumour-side effect mainly via proliferation support | **grows**: dNTP pool sufficiency buffers replication stress, the vulnerability the ATR/CHK1i branch targets | **Strengthens adverse read** |
| **Selenium** (TXNRD1→RNR arm) | weak | **grows** (same dNTP logic) | **Strengthens adverse read** |
| **Selenium** (GPX4/persister arm) | independent of SLFN11 | independent of SLFN11 | **No** |
| **NAD⁺ precursors** | adverse arm = salvage dependence + `L-NAD-feed` | **adverse arm grows most**: PARP-dependent repair under an HR/ARID1A lesion is the canonical backup route, and substrate supply bears on it | **Yes — strongest flip** |

**If D1 (cryptic CIC-DUX4) is true with SLFN11-null**, the repair-limited premise itself weakens: canonical CIC-DUX4 is **repair-proficient** on the one pathway-expression series (POLE up; PMID 40542203, n = 39, not a functional assay), so extra cofactors add little to an already-proficient repair system — and the chemo response needs a different explanation, which I cannot supply. **Under D1 the entries' tumour-side effects become less predictable, not safer.** TE441T (the single CIC-DUX4 line with pharmacology) sits *between* the SLFN11-null reference class and the Ewing line class in GDSC (register: K-28-E4), which is what a partial-mediation model predicts — one line.

**What does not change under either branch:** the Kind-B deficiency-correction logic (restoring substrate is non-selective), the Mg conclusion, the selenium–GPX4 cross-lane flag, and the Era-A defect register (§9).

---

## 6. Standard-of-care interaction map for V2 DNA-repair cofactors (pharmacology, not application)

Sources checked this session: PubMed E-utilities (five CYP3A4/P-gp sweeps, 2026-12-27), ClinicalTrials.gov API v2 (2026-12-27). **Not checked: DrugBank, NCCN, FDA/EMA labels, NIH ODS fact sheets.** "None found" therefore means *none found in those two sources*, not "no interaction". Whether any of this applies to any person's regimen belongs with that person's treating oncologist and hospital pharmacist, who hold the medication list, organ function, cycle timing and authority to act (`SCOPE.md`).

| Cofactor | CYP3A4/CYP2B6 | P-gp | ROS-axis (ifosfamide / doxorubicin) | Documented harm / antagonism |
|---|---|---|---|---|
| Zinc | none found | none found | no supplement-level concern identified | **copper deficiency → anaemia/cytopenia/neurological** (PMID 37070154, 3335323) |
| Magnesium | none found | none found | none | platinum renal Mg wasting (PMID 375794); ifosfamide tubulopathy (PMIDs 19826134, 8486147) |
| Folate/B12/B6 | none found | none found | none | RCT neoplasia signals at folic-acid-supplement level (PMIDs 17551129, 19276452; not confirmed pooled, PMID 23352552); B6 neuropathy at supplement level [no direct citation] |
| Selenium | none found | none found | **class concern; mechanistic only** | **SELECT null (PMID 19066370); harm at high baseline status (PMID 24563519)** |
| NAD⁺ precursors | none found (murine catabolite signal, PMID 39795893) | none found | PARP/DNA-damage signalling, not ROS | **PDAC chemoresistance (PMID 41724424); alkylator context PMID 39661983** — but PMID 39128506 points the other way |

---

## 7. Forward Hypotheses (not yet in the literature)

**[Forward Hypothesis] FH-V2.1 — "Brake, not substrate": in an SLFN11-positive round-cell tumour, repair limitation is imposed by SLFN11 and is therefore insensitive to cofactor repletion; the same manipulations shift sensitivity in the SLFN11-null state.**
*Mechanistic basis:* SLFN11 binds stressed forks, enforces irreversible arrest, and "functionally inhibit[s] DNA repair complexes" (PMID 41620417); EWS-FLI1 transactivates *SLFN11* (Tang 2015, PMID **25779942**). *Study design:* isogenic **SLFN11-wild-type vs SLFN11-knockout** Ewing lines (knockout models exist, PMID 34413129), medium zinc/magnesium/folate/selenium/nicotinamide-riboside manipulated in the physiological range, challenged with an **in-vitro-active ifosfamide analogue** (ifosfamide itself needs hepatic activation), readouts γH2AX resolution, comet-assay strand-break clearance, and clonogenic survival. *Prediction that would support it:* IC50 shifts appear in KO lines and not in parental. *Falsifier:* cofactor repletion shifts sensitivity in SLFN11-high parental lines. *Why untested:* the nutrient × SLFN11 interaction has not been examined; SLFN11 work has been TOP1/PARP/platinum (never alkylators — the layer's "alkylator-axis gap", and `L-V4-FHV1` remains `EXPLORING`, not raised).

**[Forward Hypothesis] FH-V2.2 — A compartment-selective NAD⁺ route might exist where the tumour's NAPRT is low — *this would resolve the tension in principle and is the only entry where it could*.**
*Mechanistic basis:* nicotinic acid rescues normal tissue from NAMPT inhibition in mice and protects only NAPRT-expressing cancer lines, NAPRT being the selective biomarker (Olesen 2010, PMID **20515945**); the three CIC-DUX4 DepMap lines are *NAPRT*-low vs Ewing (see §4). *Test:* in CIC-DUX4 vs Ewing models, measure NAD⁺ (LC-MS) under nicotinic-acid vs nicotinamide-riboside supply, with a tumour-bearing mouse arm. *Falsifier:* tumour NAD⁺ rises equally under both precursors, or TE441T-type lines are not NAPRT-low at protein level. *Honest bound:* the register's `L-NAD-feed-naprt-cic` tension (NAPRT-low line is *less* NAMPT-inhibitor-sensitive) already points the wrong way, n = 1; and **K-A3 found Ewing lines NAPRT-adequate**, so the idea is **branch-contingent (D1-leaning)** and not fusion-agnostic. Hypothesis space only; not a recommendation.

**[Forward Hypothesis] FH-V2.3 — Selenium supply as the unmeasured upstream of the persister GPX4 dependency.**
*Mechanistic basis:* Sec-containing GPX4 prevents peroxide-induced ferroptosis (PMID 29290465); neuroblastoma is LRP8/SELENOP-supply-limited (PMID 37435859); persisters depend on GPX4 (PMID 29088702); the V3 layer holds the bulk-vs-reservoir selectivity as `[VERIFY]`. *Test:* LRP8, SELENOP and system Xc⁻ (*SLC7A11*) expression in the **three CIC-DUX4 and the Ewing lines, reported separately (ADR-0029)**, then a persister-vs-bulk comparison under selenium-restricted vs replete media **within one model** (the layer's own named missing experiment). *Falsifier:* GPX4 protein and ferroptosis sensitivity are insensitive to selenium supply in both compartments. *Why untested:* no round-cell persister model exists; LRP8/SELENOP in round-cell lines was not searched.

---

## 8. Atypical-case note (golden rule 9, checked entry by entry)

| Entry | Fusion-agnostic? | Evidence for that answer |
|---|---|---|
| Zinc (deficiency biochemistry) | **Yes** | structural cofactor roles; p53 branch is *TP53-status*-contingent, not fusion-contingent |
| Magnesium | **Yes** | non-selective electrolyte biology |
| Folate/B12/B6 | **Yes** (mechanism); tumour-side unmeasured | no Ewing/CIC folate-status data found |
| Selenium | Mechanism **yes**; the GPX4-dependence half is **Ewing-proxy (CRISPR, CIC n = 0)** | register/V3 layer; ADR-0031 |
| NAD⁺ | **No — fusion-contingent**: EWS-FLI1 drives NAMPT-inhibitor sensitivity (PMID 28160567) and *PARP1* expression (PMID 22287547); CIC-DUX4 line is pharmacologically distinct (n = 1) | `L-NAD-feed`, `L-NAD-feed-naprt-cic` |

The Era-A claim that *all* cofactor entries are fusion-agnostic is **not carried**: it was assumed, and one entry (NAD⁺) fails the check.

---

## 9. Defect register — Era-A `dna-repair-support.md` (recorded, **not silently fixed**; the Era-A file is untouched)

All identifiers were resolved against NCBI E-utilities (`efetch`/`esearch`) on 2026-12-27. **Count: 5 defective or unresolvable identifier-bearing items — 4 defective + 1 incomplete — out of 7 citation-bearing items; 2 further source mentions were not checked.**

| # | Era-A location | Identifier as written | Finding |
|---|---|---|---|
| 1 | §1, line 27 | "Hainaut & Milner, Cancer Res 1993, **PMID 8422923**" | **Defective — wrong PMID.** 8422923 resolves to Kubo et al. 1993 *FEBS Lett*, "Genomic DNA structure of a gene encoding cytosolic ascorbate peroxidase from *Arabidopsis thaliana*." The Hainaut & Milner paper is **PMID 8467489**. |
| 2 | §4, line 110 | "Klein et al., JAMA 2011, **PMID 21990298**" cited for *"SELECT showed no benefit from selenium … 200 µg/day as selenomethionine"* | **Defective — misattributed.** 21990298 is a real paper but it is the **vitamin E** SELECT update ("Vitamin E and the risk of prostate cancer"). The selenium result is Lippman 2009, **PMID 19066370**. |
| 3 | §3, line 80 | "Giovannucci & Chan, JAMA 2007 [no specific PMID fabricated]" | **Defective — unresolvable attribution.** A PubMed query returns 0 records. The finding it is attached to (1 mg/d folic acid, advanced-lesion/adenoma signal) is **Cole et al. 2007, PMID 17551129 (NCT00272324)**. |
| 4 | §3, line 80 | "the **WORLD trial**" | **Defective — no such trial found** (PubMed "WORLD trial folic acid colorectal adenoma" → no trial of that name; the nearest string-match is the journal *World J Gastroenterol*, e.g. PMID 18680228, which reports the **opposite** direction — *speculation* that this is the source of the name; not asserted). The trial described is the Aspirin/Folate Polyp Prevention Study. |
| 5 | §3, line 72 | "Duthie et al., folate-DNA repair literature" | **Incomplete — bare author name, no year/journal/PMID**; ≥4 distinct Duthie papers match (e.g. PMIDs 9806758, 11142099, 12163709, 10746348). Not resolvable to one source. |
| — | §1, line 37 | "NIH Office of Dietary Supplements zinc fact sheet; UL = 40 mg/day" | **Not checked** (no live fetch of ODS). Numeric UL not re-sourced here and **not carried**. |
| — | §1/§5, chemo-screen lines | "DrugBank zinc entry"; "check DrugBank" | **Not checked**; "no documented interaction" statements are therefore unsupported as written. |

**Non-identifier defects (claims), recorded for completeness:** (a) "Ku70/Ku80 zinc-binding domains required for stability" — **no source found** (§3.1). (b) "PARP1 consumes 100–200 molecules of NAD⁺ per molecule of DNA damage sensed" (Forward Hypothesis A) — unsourced number. (c) "NAD⁺ depletion post-alkylator exposure is documented in animal models" — no citation; the retrieved PARP-hyperactivation work (e.g. PMID 15750180) is a mitochondrial-dysfunction mechanism paper, not that claim. (d) "Ifosfamide is associated with renal magnesium wasting (Fanconi syndrome/nephrotoxicity)" stated as established — **overstated**: Fanconi/tubulopathy is established, Mg wasting is much better documented for cisplatin (§3.2). (e) The §9 blanket "all recommendations are fusion-agnostic" — assumed, fails for NAD⁺.

**Scope-category defect (not counted above):** the Era-A file is person-directed throughout (header, "Patient assessment", §6, §7, §10, Forward Hypotheses A and B). Not reproduced.

---

## 10. What I Could Not Establish

1. **Whether SLFN11 is expressed in this tumour.** Everything in §5 is conditional on an unmeasured variable; the model's 0.937 is a prediction.
2. **Whether any cofactor is compartment-selective in the round-cell family.** I found no demonstration of a progenitor-vs-tumour transporter/enzyme difference for any entry. Not searched: DepMap/CCLE expression of zinc (*SLC39A*/*SLC30A*), magnesium (*TRPM7*/*CNNM*), folate (*FOLR1*/*SLC19A1*), selenium (*LRP8*/*SELENOP*) transporters in the 24 Ewing + 3 CIC-DUX4 lines — **no new computation was run this night**, so no expression claim here is ADR-0029-compliant new data.
3. **Any tumour-side data for folate in Ewing/CIC**, and the TP53 status of CIC-rearranged sarcoma (PubMed 0 hits; cBioPortal/GEO not searched).
4. **Whether Mg wasting after ifosfamide is clinically meaningful** — the long-term paediatric series says 1.2%; acute-phase data not retrieved.
5. **Full text for any cited paper.** Every claim above is **abstract-level**; `[VERIFY]` against full text before any protocol promotion (ADR-0020).
6. **Whether supplement-level NAD⁺ precursors reach tumour NAD⁺** — PMID 40117359 (cited in the register) reports enterohepatic re-processing of NR/NMN; not re-read here.
7. **Search disclosure (ADR-0026):** searched — PubMed (E-utilities; ~10 wide pools of 21–300 records plus ~35 targeted queries, 2026-12-27) and ClinicalTrials.gov API v2. **Not searched:** Embase, EU CTIS, ISRCTN, DrugBank, NCCN/FDA/EMA labels, GEO, DepMap (no new analysis), BioGRID ORCS.
8. **Tooling honesty.** `research_models.py entail` was used on 14 load-bearing claims against the cited abstracts. **It failed on one test I ran deliberately inverted** — the claim "zinc supplementation *reduces* chemotherapy sensitivity" scored `entailment 0.93` against PMID 26297485, whose abstract says the *opposite*; reading governs, the score is reading-order only and never clears `[VERIFY]`. One genuine `contradiction` hit was re-read (PMID 17551129: my claim matched the abstract; the score reflected wording, not content). OpenMed NER: the `v2-dna-repair` team recognises gene/DNA/protein spans only (35 distinct); **chemicals/diseases (28 entities) were not covered by that team and were grounded with `--team v2-lead`** — all entities recognised across the two passes (`grounding-dna-repair.tsv`, `grounding-dna-repair-chem-disease.tsv`). Grounding is not fact-checking.

### Red-team self-challenge (ADR-0017, one pass)

- **Load-bearing assumption:** that the repair limitation is a *brake/lesion* (Kind A) rather than a substrate limit. If it is substrate-limited, **every** non-selective entry becomes tumour-protective *and* the "correct documented deficiency" rationale becomes a tumour-fuelling one. **Flip test:** the Mg and Zn-deficiency conclusions survive (they were already non-selective); the NAD⁺/folate/selenium conclusions harden toward adverse. Entries tagged **assumption-contingent (SLFN11 status)**: NAD⁺, folate, selenium-TXNRD1, zinc-PARP1 arm.
- **Disconfirmation searched for:** (i) zinc as tumour-sensitising (found, Garufi); (ii) NR enhancing chemo anticancer activity (found, PMID 39128506); (iii) folate pooled RCT null (found); (iv) Mg dosing evidence beyond cisplatin (thin). I searched as hard for opposing evidence as for supporting; for ifosfamide–Mg the opposing evidence *changed the entry*.
- **Alternative outside V1–V4:** the chemo response is **setting, not state** (burden/perfusion/dose intensity; `chemosensitivity-ddr-cellstate-layer.md` §8), in which case the whole tension is moot — and the response through an HR/ARID1A lesion would put the relevant intervention into **ATR/CHK1i-class pharmacology**, not nutrition. Not a new vector; noted for the orchestrator.
- **Steer audit:** the brief framed the tension as *the* problem. I tested rather than confirmed it: for **magnesium** I found no evidence that the tension bites at all, and for **zinc** the evidence is two-directional.

---

## 11. Cross-lane flags

**For V1 (tonight's other lane):**
1. **Sign conflict on shared compounds.** The V2 vector context lists **zinc and selenium** as repair support (V2-B); the V1 context lists the *same* two under "downstream cell-cycle friction" (zinc: DNA repair + cell-cycle modulation; selenium: apoptosis threshold). V1 treats them as pressure on the tumour, V2 as support for normal cells. **The data do not support either direction being compartment-selective**; neither lane should count the same compound as a win for both.
2. **Selenium ↔ GPX4 (persister reservoir).** Selenium is the supply side of the GPX4 node that the V1/V3 reservoir hypotheses (FH-10.2) rest on; raising supply could support the persister dependency. Bulk-vs-reservoir selectivity of GPX4 is `[VERIFY]`; 27/27 Ewing CRISPR dependency is an **Ewing-proxy P1 number (CIC n = 0)**.
3. **One-carbon / folate** sits on the V1 cell-cycle/dNTP side too; antifolate logic is not VDC/IE.
4. **NAMPT inhibition vs NAD⁺ support** — any V1 entry that throttles NAD⁺ salvage collides with any V2 entry that feeds it; the register holds both and adjudicates neither.

**For the orchestrator:** register `L-NAD-feed` (night 8, 0.65, `EXPLORING`) is in direct tension with the V2 NAD⁺ entry; the dedupe/conflict protocol should keep both visible. The Era-A V2 defect register (§9) bears on any `protocol-v4` text that cites PMID 8422923 or 21990298.

---

## Bibliography (every PMID/NCT resolved against NCBI E-utilities or the ClinicalTrials.gov API on 2026-12-27; abstract-level)

8467489 Hainaut 1993 *Cancer Res* · 12481036 Ho 2002 *PNAS* · 19515738 Song 2009 *Am J Clin Nutr* · 33645215 Wedler 2021 *Chem Res Toxicol* · 26297485 Garufi 2015 *JECCR* · 25223734 Tirode 2014 *Cancer Discov* · 3335323 Hoffman 1988 *Gastroenterology* · 37070154 Duncan 2023 *Br J Clin Pharmacol* · 40700102 Chun 2025 *Hematol Rep* · 11295157 Hartwig 2001 *Mutat Res* · 375794 Schilsky 1979 *Ann Intern Med* · 19826134 Oberlin 2009 *J Clin Oncol* · 8486147 *Eur J Clin Pharmacol* 1993 · 35604734 *Clin J Oncol Nurs* 2022 · 9096386 Blount 1997 *PNAS* · 9806758 Duthie 1998 *FASEB J* · 17551129 Cole 2007 *JAMA* (NCT00272324) · 19276452 Figueiredo 2009 *JNCI* · 23352552 Vollset 2013 *Lancet* · 20937919 Clarke 2010 *Arch Intern Med* · 11034085 Song 2000 *Cancer Res* · 19066370 Lippman 2009 *JAMA* · 24563519 Kristal 2014 *JNCI* · 42909097 Chang 2026 *Front Nutr* · 16856073 Dennert 2006 *Cochrane* · 19769465 Selenius 2010 *Antioxid Redox Signal* · 29290465 Ingold 2018 *Cell* · 37435859 Alborzinia 2023 *EMBO Mol Med* · 29088702 Hangauer 2017 *Nature* · 26488693 Chen 2015 *NEJM* · 28160567 Mutz 2017 *Oncotarget* · 22287547 Brenner 2012 *Cancer Res* · 25374341 Choy 2014 *BMC Cancer* (olaparib Ewing phase II, 12 participants, no objective responses) · 20515945 Olesen 2010 *Mol Cancer Ther* · 41724424 *Cancer Lett* 2026 · 39661983 *Blood Adv* 2025 · 39128506 *Toxicol Appl Pharmacol* 2024 · 39795893 *Int J Mol Sci* 2024 · 25779942 Tang 2015 *Clin Cancer Res* · 41620417 *Cell Death Dis* 2026 · 34413129 *Mol Cancer Ther* 2021 · 40542203 Seligson 2025 *npj Precis Oncol* (from `CASE-BASELINE.md`, not re-fetched) · NCT03642990, NCT04112641 (ClinicalTrials.gov API, status as of 2026-12-27) · Era-A defect checks: 8422923 (Kubo 1993), 21990298 (Klein 2011), 18680228, 11142099, 12163709, 10746348.

*Internal artifacts used:* `CASE-BASELINE.md` · `SCOPE.md` · `simulation-output/chemosensitivity-ddr-cellstate-layer.md` · `simulation-output/leads-register.md` rows `L-NAD-feed` (n7, n8), `L-NAD-feed-naprt-cic`, `L-NAD-immune`, `L-RC-BRANCH-SPLIT`, `L-V4-FHV1`. **Register-sourced numbers were not recomputed this night.**
