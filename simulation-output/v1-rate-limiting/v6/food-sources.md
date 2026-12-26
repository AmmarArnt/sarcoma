# V1 Rate Limiting — Food Sources (run 6, evidence refresh)
## Sub-agent role: Food Specialist · Output for: V1 Team Lead reconciliation (v6) · Date: 2026-12-26

**Summary.** Evidence/literature refresh of the V1 dietary track against PubMed records dated
**2026-06-14 → 2026-12-26** (the previous dietary run was 2026-06-14), plus a re-check of the
previous run's citations. Covers the 14-compound standard V1 list, the bioactives in the v3
food table, and one new candidate (ginger-derived **shogaol**, added by the V1 lead). Deliberately
excludes supplement dosing and formulation PK (Supplement / Bioavailability specialists), V2–V4
mechanisms except as cross-flags, and — per `SCOPE.md` — any assessment of any individual's regimen.

**Confidence: Medium-low.** Every mechanism entry is still `None direct` for CIC-DUX4; one new
entry (shogaol) is in the Ewing family at Preclinical-Animal tier but was read **at abstract level
only** and has no exposure argument; most concentration-mismatch cell-line numbers carried from v3
were **uncited** and are still `[VERIFY]`; and the citation re-check below found that **6 of 13
PMIDs in the previous V1 summary resolve to unrelated papers**.

**Framing (SCOPE.md / CASE-BASELINE.md).** The unit of analysis is the *disease phenotype*: a small
round-cell sarcoma, CIC-like / Ewing-like, no confirmed fusion; driver unresolved (D1 cryptic
CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping CIs — a coin flip). There is **no P0 anchor** in
this file. Nothing here is medical advice, a dose, a start/stop/sequence instruction, or an
assessment of anyone's concurrent regimen. **Out-of-scope carry-over:** the v3 food file contained a
"Patient Case Anchor", `[PATIENT TAKING]` tags and a forward hypothesis about sequencing
compounds against a treatment window. Those are out of scope under `SCOPE.md` boundaries 1, 3, 4 and
are **not reproduced**; everything below is stated at disease/phenotype level. A question about a
regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist,
who hold the medication list, organ function, cycle timing and authority to act.

---

## 1. Headline results

1. **One genuinely new candidate — shogaol (ginger-derived), PMID 42303003.** Preclinical-Animal
   (SK-N-MC subcutaneous xenograft), Ewing family (P1, up-weighted under CASE-BASELINE §5a), mechanism
   lands on V1-A (MAPK suppression) and on ferroptosis/GPX4 (§4 persister thread). It is also a
   **dietary-plausibility trap**: no exposure argument, free shogaol/gingerols were *undetectable* in
   human plasma in the one human PK study retrieved (PMID 18708382). See §5.
2. **Citation-integrity finding on the prior run (§2).** 6 PMIDs in `v1-summary-v3.md` were fetched
   live and resolve to **unrelated papers** (an ECG paper, a palliative-care paper, a Candida paper,
   a pharmacy-postcards paper, …). Correct PMIDs found for all 6. This is a golden-rule-1 event and
   the V1 lead should correct the summary in place.
3. **Everything else is "no mechanistic change since June"**: no new CIC-DUX4, no new
   BRD4/bromodomain evidence for any dietary compound (**0 of 2,641** unique window records mention
   BRD4 or bromodomain in title/abstract — a statement about *my query pools*, not about the world),
   no new human efficacy data for any V1 candidate in sarcoma. New material is almost all (a) safety /
   interaction pharmacology and (b) reviews.
4. **Three new interaction-relevant human or case datapoints:** green tea extract cut pazopanib
   exposure ~40–50% in healthy volunteers (43009441); a 2026 perspective characterises piperine's
   "enhancement" as mostly CYP3A4/CYP2C9/P-gp inhibition (42964084); a case report of a large
   haematoma on *N. sativa* oil during chemotherapy (42682876).
5. **A selenium–ferroptosis tension specific to the Ewing family** (42865994 + shogaol paper): see §10 FH1.
6. **A retracted/withdrawn record the lead flagged is confirmed:** PMID 38910277 carries PubMed type
   "Retracted Publication" and the title begins "WITHDRAWN:". **Not cited as support for anything here.**

---

## 2. Citation-integrity audit of the previous V1 run (golden rule 1)

Method: `scripts/pubmed_fetch.py --query '<pmid>[uid] OR …'` run 2026-12-26; titles compared with
what `v1-summary-v3.md` claimed. Source = live NCBI E-utilities this session.

| PMID cited in v1-summary-v3 | Claimed as | What PubMed returns for that PMID | Verdict | Correct PMID (verified this session) |
|---|---|---|---|---|
| 21593198 | Clarke 2011, plasma sulforaphane | Tpeak-to-tend ECG interval & sudden cardiac death (Circ Arrhythm Electrophysiol 2011) | **WRONG** | **21816223** (Clarke, Pharmacol Res 2011, sprouts vs supplement) |
| 18539765 | Vermeulen 2008, preparation effect | Developing and financing a palliative care program (Am J Hosp Palliat Care 2008) | **WRONG** | **18950181** (Vermeulen, J Agric Food Chem 2008, cooked vs raw broccoli) |
| 20674321 | Dyerberg 2010, omega-3 bioavailability | Inborn errors of immunity to *Candida albicans* (Curr Opin Immunol 2010) | **WRONG** | **20638827** (Prostaglandins Leukot Essent Fatty Acids 2010) |
| 11763884 | Cheng 2001, curcumin phase I safety | Postcards advertising pharmacy products in Britain (Pharm Hist) | **WRONG** | **11712783** (Anticancer Res 2001) |
| 8693961 | Ferry 1996, IV quercetin phase I | Nocturnal penile tumescence monitoring (Hinyokika Kiyo 1996) | **WRONG** | **9816216** (Clin Cancer Res 1996) |
| 18612170 | Lawenda 2008, antioxidants during chemo | Cotyledon organogenesis (J Exp Bot 2008) | **WRONG** | **18505970** (J Natl Cancer Inst 2008) |
| 9619120 | Shoba 1998 | Influence of piperine on the PK of curcumin (Planta Med 1998) | ✔ correct | — |
| 15113710 | Manach 2004 | Polyphenols: food sources and bioavailability (AJCN 2004) | ✔ correct | — |
| 18397984 | Zhang 2008 berberine | Berberine in T2D/dyslipidaemia (JCEM 2008) | ✔ correct | — |
| 19066370 | SELECT | Selenium/vitamin E & prostate cancer (JAMA 2009) | ✔ correct | — |
| 30415629 | VITAL | Vitamin D supplements & cancer/CVD (NEJM 2019) | ✔ correct | — |
| 28349493 | Mousa 2017 | *N. sativa* & febrile neutropenia (Childs Nerv Syst 2017) | ✔ correct | — |
| 25848948 | Hoffer 2015 | High-dose IV vitamin C + chemo (PLoS One 2015) | ✔ correct | — |

Additional: ATBC and CARET were cited in v3 by name with no PMID; verified now — **8127329**
(ATBC, NEJM 1994) and **8602180** (CARET, NEJM 1996). PMID 22985909 (vitamin D–CYP3A4, 2013) resolves
correctly.
**Not re-checked (outside the food track):** the PMC-only identifiers (PMC11519160, PMC7908977,
PMC10671713, PMC9262690, PMC4629881), "Carr AC 2025", "Igbinoba 2016", the "2025 crossover study" on carrot
juice. Treat them as unverified. Note that the wrong PMIDs sit in `v1-summary-v3.md`, not in the v3
`food-sources.md` (which cited almost no PMIDs).

---

## 3. NEW since 2026-06-14 vs UNCHANGED — per compound

"Searched" = PubMed via `pubmed_fetch.py`, publication-date window 2026/06/14–2026/12/26, query
text in §14. **Pools were capped at 200 records for 8 of the topics, ranked with `--rerank`, and only
the top 10–12 per topic were read at title level plus selected abstracts; the remainder were not
individually read.** "No new X found" always means "not found in the ranked/grepped pool", never "no
such study exists".

| Compound | Status vs 2026-06-14 | What is new (PMID) | Tier change? |
|---|---|---|---|
| **6-Shogaol / ginger** | **NEW (candidate added)** | Shogaol → apoptosis + ferroptosis in Ewing cells, SK-N-MC xenograft, PLK1→NPM1(Thr199)→TRIM28 ubiquitination→MAPK↓ (**42303003**); ginger compounds 10-gingerol and 6-paradol inhibit VKOR, mice (**41512386**); review incl. ferroptosis (43093515); CINV meta-analysis null overall (42959837); OS/Ewing supportive-care SR: single studies suggest add-on ginger for acute vomiting, very low certainty (43101922) | Gingerol→shogaol entry upgraded from Preclinical-Cell to **Preclinical-Animal** (xenograft); dietary delivery stays **Theoretical** |
| **Sulforaphane** | UNCHANGED mechanism; new reviews | SR of 118 studies incl. 17 trials, PRMT5–MEP50 angle (42614280); microbiome × diet drives interindividual SFN metabolite/SFN-nitrile variation, n=38, exploratory (42564592) | No |
| **Omega-3 EPA/DHA** | UNCHANGED; new trial syntheses, none sarcoma | Interventional-trial SR of EPA/DHA during breast-cancer chemo: 10 trials, heterogeneous, no EPA-only trial (42588106); lung-cancer EPA/DHA SR (43104835); cachexia review (43030093). **No RAS/lipid-raft sarcoma data found** | No |
| **Curcumin (± piperine)** | UNCHANGED mechanism; **stronger caveats** | 2026 perspective: piperine acts mainly by inhibiting CYP3A4/CYP2C9/P-gp, enhancement claims largely from manufacturer-affiliated studies, turmeric-piperine liver-injury reports (42964084 — *perspective article, author's synthesis*); turmeric × immunosuppressant nephrotoxicity reports (42047771); small pilot RCT curcumin + omega-3, chemoprevention, n=19 (42649879). **No BRD4/CIC/sarcoma curcumin data found** | No |
| **Quercetin** | UNCHANGED | Systematic review: clinically significant PK interactions shown for only a few substrates (CYP2C9, CYP2E1, P-gp); many predicted interactions did not translate in humans (42827146); further reviews (43236548, 43176043) | No |
| **EGCG / green tea** | UNCHANGED mechanism; **new interaction + safety data** | Green tea extract lowered pazopanib Cmax/AUC in healthy volunteers (43009441); fasting raises EGCG exposure from concentrated preparations, hepatotoxicity concentrated in bolus extracts not brewed tea (43027674) | No |
| **Fisetin** | UNCHANGED (human data thin) | Review of 34 registered trials; 4 completed with results; "limited and heterogeneous" (42796982); osteosarcoma cells/organoids/in vivo: ROS/FOXO3→autophagy→ferroptosis (42093580) | No (osteosarcoma = P2, not round-cell) |
| **Apigenin / Luteolin** | UNCHANGED; one new sarcoma cell-line paper | Luteolin in 3 soft-tissue sarcoma lines (SW982, RD, SW872): apoptosis ~12–26% **at 100 µM** (43108890) | No — raises, not lowers, the concentration gap |
| **Thymoquinone / *N. sativa*** | UNCHANGED mechanism; **v3 `[VERIFY]` resolved at abstract level; new interaction data** | HLM CYP inhibition IC50s incl. CYP3A4 25.2 µM and CYP2C9 0.5 µM (**29989011**, 2018 — pre-window, found this session); CYP2C8 inhibition (42555833); n=8 RCT: TQ/TQ-H2 only *qualitatively* detected in urine (42744850); haematoma case report (42682876) | No |
| **Selenium** | UNCHANGED; **new harm + disease-specific signal** | SELECT 2026 secondary analysis: higher risk of Hodgkin lymphoma, myeloma, ALS in the selenium arms, few cases (42581651); supportive-care SR: primary outcome inconclusive, very low certainty (42909097); phase Ib high-dose Se, n=9, no DLT (42589275); **Ewing lines selectively dependent on selenium-metabolism genes and GPX4** (42865994) | No tier change; **disease-specific caution added** |
| **Genistein / soy** | UNCHANGED | PK-constraints review (42922451); nothing in sarcoma | No |
| **Berberine** | UNCHANGED (supplement-only) | Interaction review: CYP3A4 inhibition *and* induction, CYP2D6/2C9, P-gp/OCT/MATE (42653808); ferroptosis review (42517086); canine osteosarcoma cells (42792132); toxicity review (42731298) | No |
| **Lycopene** | UNCHANGED | In-vitro bone-matrix/osteoclast study (43136751); tomato RCTs are cardiometabolic. ERK evidence still prostate-derived | No |
| **Kaempferol** | UNCHANGED (still weakest) | CRC phase-II-metabolism paper (42743329); ESCC CDK2 docking (43219176). **No BRD4/MYC data** | No |
| **Zinc** | UNCHANGED | Nothing sarcoma/chemo-relevant in the ranked pool (deficiency-correction trials in other populations only) | No |
| **β-Carotene** | UNCHANGED | NHANES: low serum carotenoids associated with higher mortality in cancer survivors — observational, confounded, not a supplement trial (43112948). ATBC/CARET verified (8127329, 8602180) | No |
| **Dietary nitrate** | UNCHANGED, not a V1 mechanism | Swedish cohort: nitrate not associated with CRC; nitrite associated in men (42554802) | No |
| **Vitamin D** (not a V1 food compound; cross-flag) | New in vitro | 1,25D3: no significant viability change in the Ewing line RD-ES; modest effect in MG-63 osteosarcoma (42598195) | — |

**CIC-DUX4-specific dietary evidence:** query `CIC-DUX4 OR "CIC-rearranged" OR "CIC::DUX4" OR "CIC fusion"` returned 18 records,
**none dietary**. Non-dietary pointers for the lead only (titles read, abstracts not): 42302177 (Minnelide,
GEMM), 42972022 (CDK2/CDK9 co-targeting), 42600063 (ecubectedin/PM54, STS PDX).

---

## 4. Food-source table (food-specialist schema)

Composition figures (mg per serving) in v3 were **uncited and not re-verified; they are not reproduced**.
"Realistic serving" is a culinary unit, not an intake target. Where a food could exceed a reference upper limit it is flagged.
Tier = strongest tier for the *V1-relevant mechanistic claim*. Driver column per ADR-0029 (checked, not assumed — see §9).

| Compound | Best food source | Realistic serving (culinary) | Preparation note | Bioactive form | Tier | Driver applicability |
|---|---|---|---|---|---|---|
| **6-Gingerol → 6-shogaol** *(new emphasis)* | Fresh ginger rhizome (gingerols); dried/heated ginger (shogaols) | Culinary spice/tea amounts | Shogaols are dehydration products of gingerols (abstract of 43093515 states the chemistry; that heat/drying drives it is v3 text, uncited `[VERIFY]`); fresh vs dried vs cooked ginger therefore differ in profile. **Human plasma held conjugates only, no free analyte at doses up to 2 g ginger** (18708382) | Gingerol/shogaol glucuronides circulate; free aglycone undetectable in that study | **Preclinical-Animal** (shogaol, Ewing xenograft) / **Theoretical** (food delivers active exposure) | Ewing-lineage evidence → **EWING/P1 claim; CIC-DUX4 branch untested** |
| **Sulforaphane** (from glucoraphanin) | Broccoli sprouts (≫ mature florets by glucoraphanin density — order-of-magnitude, v3, uncited `[VERIFY]`); raw broccoli | Small sprout portions, chewed/chopped | **Raw broccoli: 37% vs cooked 3.4% sulforaphane bioavailability** (18950181); myrosinase-free supplements gave dramatically lower SFN/erucin metabolite exposure than fresh sprouts (21816223); gut-microbiome-dependent variation and SFN-nitrile diversion exist (42564592). The "stand ~40 min before heating" figure is from project docs, **not supported by the abstracts read** `[VERIFY]` | Sulforaphane (isothiocyanate) ← glucoraphanin via myrosinase; ESP diverts to nitrile (v3 mechanism, uncited `[VERIFY]`) | Preclinical-Cell (HDAC); PK in humans = Clinical-Trial (healthy volunteers) | Fusion-agnostic *mechanism claim*; no sarcoma data |
| **Omega-3 EPA/DHA** | Mackerel, sardines, salmon, herring, oysters | Oily-fish portions as in cardiovascular dietary patterns | Minimal heat; canned-in-water vs oil-packed note (v3, uncited `[VERIFY]`). Re-esterified triglyceride > fish oil > ethyl ester for EPA+DHA uptake in a 72-volunteer trial (20638827). ALA→EPA ~5–10% (docs; not a substitute) | EPA, DHA incorporated into phospholipids | Dietary-Observational + Mechanistic | Fusion-agnostic (membrane/raft); no sarcoma data |
| **Curcumin** | Turmeric rhizome/powder | Culinary spice amounts | Fat-soluble; oil co-cooking is traditional. Piperine co-ingestion: see §7 — mechanism is metabolic inhibition and it carries a documented interaction class | Curcuminoid mixture | Preclinical-Cell | Fusion-agnostic claim (BRD4 interaction not re-verified: 0 hits) |
| **Quercetin** | Capers, raw red onion, kale, apple skin | Culinary garnish / one apple with skin | Glycosides need gut deglycosylation (Manach 2004, 15113710); heat/oxidation lability (v3, uncited) | Quercetin glycosides → conjugated metabolites | Preclinical-Cell | Fusion-agnostic claim |
| **EGCG** | Matcha, brewed green tea | A cup of tea | 70–80 °C brewing, no milk (v3/docs, uncited `[VERIFY]`). **Brewed tea ≠ concentrated extract**: hepatic adverse events cluster in catechin-rich bolus preparations, and fasting raises EGCG exposure from them (43027674) | EGCG; glucuronide/sulfate/methylated metabolites | Preclinical-Cell | Fusion-agnostic claim (BRD4 binding not re-verified) |
| **Fisetin** | Strawberries (dominant food source; mango, apple skin, persimmon minor) | A serving of strawberries | Stable to freeze/thaw (v3, uncited) | Fisetin aglycone → geraldol | Preclinical-Cell; Preclinical-Animal in osteosarcoma (P2) | Fusion-agnostic claim |
| **Apigenin / Luteolin** | Parsley, celery leaves, chamomile; luteolin: thyme, green pepper | Herb/leaf amounts | Leaves > stalks (v3, uncited) | Flavone glycosides → aglycone | Preclinical-Cell (STS lines, P2) | Fusion-agnostic claim |
| **Thymoquinone** | *Nigella sativa* seeds; cold-pressed seed oil is a concentrated extract, not a culinary portion | Culinary seed use only | Oil products vary by standardisation (not assessed) | Thymoquinone / TQ-H2 | Preclinical-Cell | Fusion-agnostic claim |
| **Selenium** | Brazil nuts, sardines, eggs | **Brazil nuts: 1–2 nuts/day meets the adult RDA** | **UL FLAG:** the adult tolerable upper intake level is a few-fold above the RDA (v3: RDA 55 µg, UL 400 µg/day; standard IOM values, not re-fetched `[VERIFY]`); nut content is highly variable, and "more is better" is explicitly unsupported (SELECT 19066370; 42581651) | Selenomethionine (nut); selenocysteine in selenoproteins | Mechanistic (V1); Clinical-Trial for the harm/null signal | **Disease-specific caution — see §10 FH1** |
| **Zinc** | Oysters, beef, pumpkin seeds | Oysters are an occasional food | **UL FLAG:** oysters can exceed the daily RDA in one serving; excess zinc displaces copper (v3; UL 40 mg/day, IOM, not re-fetched `[VERIFY]`). Phytate lowers plant-zinc absorption | Zn²⁺ | Preclinical (deficiency-correction strongest) | Fusion-agnostic |
| **Genistein** | Soy foods | Standard soy-food portions | Fermentation shifts glycoside→aglycone (v3, uncited). ERβ estrogenic activity is a separate real mechanism | Genistin / genistein | Preclinical-Cell | Fusion-agnostic claim |
| **Lycopene** | Cooked/processed tomato, watermelon | Tomato-paste/sauce amounts | Heat and fat *increase* absorption (cis-isomers); older human data: 15309458, 15309451 (titles read only) | cis-/all-trans-lycopene | Dietary-Observational | Fusion-agnostic |
| **Kaempferol** | Capers, kale, leeks, dill | Greens | Flavonol; leaches into cooking water (v3) | Glycosides | Mechanistic (weakest) | Fusion-agnostic claim, unverified |
| **Berberine** | **No realistic food source** (trace in barberry; botanical/supplement) | — | — | Isoquinoline alkaloid; oral bioavailability ~0.68% in rats, low ng/mL in humans (42653808) | Preclinical-Cell | Fusion-agnostic claim |
| **β-Carotene** | Carrots, sweet potato, leafy greens | Whole-food portions | Fat co-ingestion raises absorption. **ATBC/CARET harm signal is for isolated supplements in smokers/asbestos-exposed** (8127329, 8602180), not whole foods | β-carotene → retinol via BCMO1 | Dietary-Observational | V3-primary; not a V1 mechanism |
| **Dietary nitrate** | Beetroot, spinach, arugula | Vegetable portions | Oral-bacteria reduction to nitrite (v3 mechanism, uncited) | NO₃⁻→NO₂⁻→NO | Dietary-Observational + Mechanistic | Not a V1 mechanism → host-biology layer |

---

## 5. New candidate in detail — shogaol (PMID 42303003)

**What I read:** the PubMed abstract only, fetched live this session. Full text is **not** open access and not
in PMC (Europe PMC: `isOpenAccess N`, `inPMC N`), so everything below is **`[VERIFY]` — abstract-level**.

- **Claim as stated (Free Radic Biol Med 2026;254:281–293, DOI 10.1016/j.freeradbiomed.2026.06.026):** shogaol inhibited
  proliferation and induced apoptosis *and* ferroptosis in Ewing sarcoma cells (↑ lipid ROS, MDA, Fe²⁺; altered
  BAX, BCL2, GPX4, SLC3A2); inhibited growth of a **subcutaneous SK-N-MC xenograft**; transcriptome + proteomics
  → PLK1↓ → reduced NPM1 Thr199 phosphorylation → ↑ TRIM28–NPM1 interaction → NPM1 ubiquitination/degradation →
  MAPK signalling inhibited; validated by CETSA, isothermal dose-response fingerprinting, co-IP, ubiquitination assays.
- **Entailment check:** the abstract entails the claim above (score 0.99). It does **not** entail
  "dietary ginger delivers shogaol at active concentrations" — but the NLI model scored that second claim 0.75
  "entailment", which is a **false positive** I overrode by reading the abstract (it makes no exposure argument at all). See §12.
- **Tier:** Preclinical-Animal for the xenograft claim. Dietary delivery: **Theoretical**.
- **Directness:** P1 (Ewing family). **Driver applicability:** the lines are Ewing-lineage; CIC-DUX4 lines were not
  reported in the abstract. Under ADR-0029 this is an **EWING / P1 claim, not a "fusion-agnostic" one** until the CIC-DUX4 branch is
  tested. With D1 ≈ D4, it carries roughly the D4-leaning share of the posterior, not all of it.
- **Abstract says "shogaol", not "6-shogaol".** The chain length (6-) is the lead's reading; full text needed `[VERIFY]`.
- **What the abstract does not give:** active concentration (µM), in vivo dose/route/schedule, number of Ewing lines, effect size,
  toxicity data. So **no concentration ratio can be computed**.
- **Concentration mismatch (qualitative, binding):** in the human ginger PK study (18708382; ginger doses 100 mg–2.0 g, n=27) **no
  participant had detectable free 6-gingerol, 8-gingerol, 10-gingerol or 6-shogaol**; only glucuronide (and some sulfate)
  conjugates were found. At the 2.0 g dose, mean Cmax of the conjugate pools was 0.85 ± 0.43 µg/mL (6-gingerol) and 0.15 ± 0.12 µg/mL (6-shogaol)
  — roughly 2.9 µM and 0.5 µM by my molar conversion (conversion is mine, not the paper's); half-lives < 2 h; SEs ≈ means, i.e. very high
  inter-individual variance. Free, cell-active aglycone exposure from food is therefore unmeasured and plausibly very low.
  Oral shogaol bioavailability is described as poor by the V1 lead (not re-sourced here `[VERIFY]`).
- **Mechanistic reach:** MAPK suppression = V1-A. Ferroptosis/GPX4 = the "persister reservoir" axis in CASE-BASELINE §4 (GPX4-dependent).
  Mechanistic cross-reference only; no timing, no use instruction.
- **Safety/interaction side (same plant):** 10-gingerol and 6-paradol inhibit vitamin K epoxide reductase and prolonged bleeding time in mice
  (41512386, Preclinical-Animal). Bleeding interactions are relevant to any surgical/thrombocytopenic setting — pharmacology only.
- **What would upgrade it:** full-text read; a CIC-DUX4 line result; free-tumour-shogaol measurement in vivo after oral dosing.

---

## 6. Ranked candidates (V1 dietary track) — evidence ordering, **not** a recommendation

Ordered by (tier of the V1-relevant claim) × (Directness rung) with achievability **kept as a separate column** (never averaged, per the contract).
v3's "patient regimen" column is dropped (SCOPE.md).

| Rank | Compound | Layer | Tier of V1 claim | Directness (Era B) | Achievable in vivo from food? | vs 2026-06-14 |
|---|---|---|---|---|---|---|
| 1 | **Shogaol (ginger)** | A (MAPK) + ferroptosis | Preclinical-Animal | P1 (Ewing) | **No evidence; free aglycone undetectable in human plasma** | **NEW** |
| 2 | Sulforaphane | B (HDAC; V3/V4 bridge) | Preclinical-Cell; human PK = Clinical-Trial | P4 pathway-only | **Yes, if myrosinase-active (raw sprouts/broccoli)**; ~10× lower if cooked | Unchanged |
| 3 | Omega-3 EPA/DHA | A (raft/RAS) | Dietary-Observational + Mechanistic | P4 | Yes (membrane incorporation is diet-achievable) | Unchanged |
| 4 | Curcumin | B | Preclinical-Cell | P4 | Poor (low-µM peak at gram-scale trial doses; not measured at culinary levels) | Unchanged (caveats ↑) |
| 5 | Quercetin | A | Preclinical-Cell | P4 | Poor (glycoside/conjugate-limited) | Unchanged |
| 6 | Fisetin | C | Preclinical-Cell; Preclinical-Animal (osteosarcoma) | P2 | Poor (unformulated 1,000 mg → ~0.035 µM peak, 36304817) | Unchanged |
| 7 | Luteolin / apigenin | B/C | Preclinical-Cell (STS lines) | P2 | Poor | Unchanged |
| 8 | EGCG | B | Preclinical-Cell | P4 | Poor | Unchanged (safety data ↑) |
| 9 | Thymoquinone | B/A | Preclinical-Cell | P4 | Unestablished (urinary detection only) | Unchanged (interaction data ↑) |
| 10 | Genistein | C | Preclinical-Cell | P4 | Poor | Unchanged |
| 11 | Berberine | A | Preclinical-Cell | P4 | Not a food | Unchanged |
| 12 | Kaempferol | B | Mechanistic | P4 | Unestablished | Unchanged |
| 13 | Lycopene | A | Dietary-Observational | P4 | Yes | Unchanged |
| 14 | Selenium | C | Mechanistic (V1); harm/null signal Clinical-Trial | P1 *disease-specific tension* | Yes (RDA-range foods) | Unchanged + caution |
| 15 | Zinc | C | Preclinical | P4 | Yes | Unchanged |
| — | β-Carotene, nitrate | not V1 mechanisms | see §4 | — | — | Unchanged |

---

## 7. Concentration mismatch (cell-line-active vs diet-achievable)

**Provenance rule for this table:** a number is sourced only where a PMID is given. The rest are **carried from v3 uncited and remain
`[VERIFY]`**; I could not re-source them from abstracts. Ratios are arithmetic on the stated ranges.

| Compound | Cell-line-active range | Human exposure | Ratio | Source status |
|---|---|---|---|---|
| Curcumin | 5–20 µM (v3) | Peak serum 0.51 / 0.63 / 1.77 µM after 4 / 6 / 8 g/day for the trial's duration (Cheng 2001, **11712783**); 2 g single dose alone → undetectable-to-very-low serum (Shoba, **9619120**). *No culinary-level human measurement retrieved.* | **≈3–39×** even at gram-scale trial dosing; culinary level larger, not computable | Human side sourced; cell range `[VERIFY]` |
| Quercetin | 10–50 µM (v3) | 0.1–1 µM after a quercetin-rich meal (v3) | ≈10–500× | Both `[VERIFY]`; PK review 15113710 read at abstract level, no numbers |
| EGCG | 10–50 µM (v3) | 0.1–0.5 µM (v3) | ≈20–500× | Both `[VERIFY]`. A 2026 review puts *hepatotoxicity-model* concentrations ~1 order of magnitude above human peak plasma (43027674) — a different question |
| Apigenin / luteolin | 10–40 µM (v3); **luteolin 100 µM in STS lines (43108890)** | 0.03–0.34 µM (v1-summary-v3, uncited) | ≈30–1,300× generally; **≈300–3,300×** for the 100 µM sarcoma result | Cell side sourced for luteolin; human side `[VERIFY]` |
| 6-Gingerol / shogaol | 10–100 µM (v3); **shogaol-Ewing concentrations not in abstract** | Free analyte **undetectable**; conjugate-pool Cmax ≈2.9 µM (6-gingerol) / ≈0.5 µM (6-shogaol) at 2.0 g ginger (18708382) | **Not computable** (free-drug ratio undefined) | Human side sourced; cell side unknown |
| Fisetin | not re-sourced | Unformulated 1,000 mg → Cmax 9.97 ng/mL ≈ 0.035 µM; a 192 mg-fisetin hydrogel formulation reached 238 ng/mL (36304817, n=15, 2022) | Cell side unknown | Human side sourced |
| Thymoquinone | HLM IC50: CYP2C9 0.5 µM, CYP3A4 25.2 µM, CYP1A2 26.5 µM (29989011) | Urinary TQ/TQ-H2 *qualitatively* detected after capsules, n=8 (42744850); serum values not retrieved | **Not computable** | Cell side sourced; v3's "serum non-detect" citation (PMC10671713) unverified |
| Sulforaphane | not re-sourced | Raw broccoli 37% vs cooked 3.4% bioavailability (18950181); supplements without myrosinase ≪ sprouts (21816223); absolute plasma values not in abstracts | Not computable | Directional only |
| Berberine | not re-sourced | Oral bioavailability 0.68% (rat); low ng/mL plasma in humans (42653808) | Not computable | Human side sourced (review abstract) |
| Omega-3 | not re-sourced | ~3.3 g/day EPA+DHA for 2 weeks raised serum lipid fractions; bioavailability varies by formulation (20638827) | n/a — incorporation is diet-achievable | Exposure sourced; raft-effect concentration not retrieved |
| Genistein, kaempferol, lycopene, zinc, selenium (V1 claim) | not re-sourced | No PK numbers retrieved from the abstracts read | Not established | — |

**v3 conflict to note:** v3 asserted that unenhanced oral curcumin gives "low-nanomolar" plasma levels. The phase I data show
**sub-µM to low-µM peaks at 4–8 g/day** (11712783). The nanomolar statement may hold for culinary intake but is an extrapolation with no
citation; it is carried only as `[VERIFY]`.

---

## 8. Chemo-interaction screening (VDC/IE: vincristine, doxorubicin, cyclophosphamide, ifosfamide, etoposide)

Per `sarcoma-chemo-interactions`. **Sources checked:** PubMed abstracts retrieved with `pubmed_fetch.py` this session (PMIDs cited
per line). **Sources NOT searched:** DrugBank, PubChem, FDA/EMA labels, NCCN, Flockhart table, Natural Medicines database. So
"none found" below means "none found in the PubMed pool read", never "no interaction". **No study retrieved examined any of these compounds
against any of the five backbone drugs directly**; every statement below is class-level pharmacology. Backbone metabolic context used:
vincristine, doxorubicin, etoposide — CYP3A4 and/or P-gp substrates; cyclophosphamide, ifosfamide — prodrugs activated by CYP enzymes
(for ifosfamide, human P450 data in PMID 25934575 implicate CYP3A5 and CYP2C19 as the most efficient hydroxylators, with CYP2B6 and CYP2C9 polymorphisms
also affecting catalysis, and *multiple* P450s responsible). Direction and magnitude for the five drugs: **not established**.

```
Piperine (in black pepper; paired with curcumin in many products) — chemo screening:
  CYP3A4: inhibitor | CYP2C9: inhibitor | P-gp: inhibitor — 42964084 (2026 perspective; its structured summary of 22 human PK studies reports that
    interaction studies with prescription drugs "repeatedly demonstrate altered drug exposure", incl. narrow-therapeutic-index drugs)
  Backbone relevance (theoretical): ↑ exposure of vincristine/doxorubicin/etoposide (substrates); ↓ activation of cyclophosphamide/ifosfamide (prodrugs) — no direct study.
  ROS-axis: not a primary concern | Other: turmeric–piperine-associated liver injury reports (42964084)
  CITATION HAZARD: PMID 38910277 "Pharmacokinetic Drug Interactions of Piperine…" (Curr Drug Metab 2024) is WITHDRAWN and typed "Retracted Publication".
    NOT cited as support for anything.
Curcumin — chemo screening:
  CYP3A4/P-gp: a curcumin-specific CYP3A4/P-gp query returned no usable abstract in the window pool → not established this session (no citation).
  ROS-axis: antioxidant class concern is for supplement-level antioxidants during cytotoxic therapy (18505970, review conclusion: discouraged because of possible
    tumour protection; the journal also carries "Re:" letters I did not read). Culinary-level not assessed.
  Other: high-dose turmeric + immunosuppressants → nephrotoxicity in one systematic review (42047771) — a different drug class; no curcumin–ifosfamide study retrieved.
EGCG / green tea — chemo screening:
  Transporter/absorption: green tea extract lowered pazopanib Cmax (GMR 0.44, 90% CI 0.30–0.64) and AUC0-∞ (GMR 0.57, 0.44–0.74) in 14 healthy participants (43009441;
    fixed-sequence, extract tablet on days 10–18). Pazopanib is not in VDC/IE; this shows interaction *capacity*, mechanism not stated in the abstract.
  CYP3A4/P-gp vs backbone: not established this session | Other: hepatic adverse events cluster in concentrated bolus extracts; HLA-B*35:01-associated idiosyncratic injury; fasting ↑ exposure (43027674)
Quercetin — chemo screening:
  Clinically demonstrated PK interactions only for a few substrates, mainly CYP2C9, CYP2E1, P-gp; many predicted interactions did not translate (42827146). P-gp is relevant to
    vincristine/doxorubicin/etoposide — no direct study. IV quercetin (not dietary) was dose-limited by nephrotoxicity in a phase I (9816216) — different route.
Thymoquinone / N. sativa — chemo screening:
  HLM IC50: CYP2C9 0.5 µM, CYP3A4 25.2 µM, CYP1A2 26.5 µM, CYP2D6 >500 µM (29989011); CYP2C8 inhibition in HLM and altered repaglinide exposure in rats (42555833).
  Backbone relevance (theoretical): CYP3A/2C inhibition could reduce prodrug activation of cyclophosphamide/ifosfamide; human relevance depends on hepatic exposure, which is unestablished (42744850: urine detection only).
  Bleeding: case report of a large haematoma on N. sativa oil during oxaliplatin-based chemo with dual antiplatelet therapy and thrombocytopenia; Naranjo 4 = "possible" (42682876).
  ROS-axis: both pro- and antioxidant reports; not screened in depth.
Ginger (gingerol/shogaol/paradol) — chemo screening:
  Bleeding: 10-gingerol and 6-paradol inhibit VKOR; prolonged prothrombin/bleeding time in mice (41512386). CYP3A4/P-gp: ginger-specific query returned no usable abstract → not established.
  ROS-axis: shogaol's *mechanism* is pro-oxidant in tumour cells (lipid ROS, Fe²⁺ ↑; 42303003) — the opposite of the antioxidant-interference concern, but whether this adds to or interferes with
    doxorubicin/ifosfamide oxidative mechanisms is unstudied | Other: ginger for CINV — meta-analysis null overall (42959837).
Sulforaphane — chemo screening: Nrf2/phase-II induction is the class mechanism (no abstract in my pool tested it against any backbone drug) → ROS-axis (doxorubicin) and conjugation effects are
  THEORETICAL, `[no direct citation; mechanism inferred from Nrf2 biology]`.
Selenium — chemo screening: selenoprotein/GPx antioxidant axis theoretical vs doxorubicin; trial literature in 42909097 concerns toxicity prevention (very low certainty), not VDC/IE efficacy.
  Documented harm: SELECT 19066370 (null, stopped for futility/adverse concerns) and 42581651 (long-term signals). Narrow safety window.
Omega-3 — chemo screening: bleeding/antiplatelet interaction with surgery: a PubMed query returned nothing usable → not established. Trial synthesis during chemo is heterogeneous (42588106).
Berberine (supplement-only) — 42653808: CYP3A4 inhibition and induction, quasi-irreversible CYP2D6/2C9 inhibition, P-gp/OCT/MATE modulation.
β-Carotene — ATBC 8127329 / CARET 8602180: supplement-level harm in smokers; no VDC/IE interaction retrieved.
Genistein, kaempferol, lycopene, apigenin/luteolin, fisetin, zinc, nitrate — none found in the PubMed pool read; NOT screened against DrugBank/labels.
  (Luteolin cisplatin-toxicity rat paper 42671218 exists; cisplatin is not in the backbone.)
General framework paper: 43047311 (2026) stresses interaction risk is agent-specific, not class-uniform, and that TKI/oral-chemotherapy vulnerability varies — supports not generalising any line above.
```

A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist — documented interaction
classes above involve CYP3A4/2C9/2B6, P-gp, VKOR/bleeding and the antioxidant–ROS axis against vincristine, doxorubicin, cyclophosphamide, ifosfamide and etoposide.

---

## 9. Driver applicability (ADR-0029 — checked, not assumed)

- **No entry is junction-dependent**; none needs a fusion transcript.
- But **"fusion-agnostic" is not established for the shogaol entry or for anything leaning on Ewing-lineage data.** The DepMap round-cell set is
  24 Ewing + 3 CIC-DUX4 lines pooled; the shogaol paper and the GPX4/FSP1 paper (42865994, which cites DepMap) are Ewing-lineage claims. **I ran no DepMap analysis this session;
  the CIC-DUX4 branch (3 lines, individual values) is untested for these nodes. Read both as EWING / P1 claims.**
- Weighting across the driver posterior (CASE-BASELINE §3, §5a): CIC-DUX4-direct evidence ≈ D1+D2 (~0.42) → there is **none** for any dietary compound; Ewing-family evidence is up-weighted but
  not ahead of the CIC-class anchor (D1 ≈ D4). Fusion-agnostic *host/pathway* mechanisms keep full weight but are, for V1 compounds, almost all Preclinical-Cell.

---

## 10. Forward Hypotheses (`Theoretical`; not evidence; falsifiers stated)

**[Forward Hypothesis 1] — Selenium supply gates the ferroptosis response to shogaol in Ewing-lineage cells, and CIC-DUX4 lines may differ.**
*Basis:* GPX4 is a selenoprotein (established selenoprotein biochemistry, `[no direct citation this session]`); Ewing lines are selectively dependent on selenium-metabolism genes and on GPX4 (42865994, abstract);
shogaol lowers GPX4 expression and induces lipid-ROS ferroptosis (42303003, abstract). If shogaol's cytotoxicity is partly ferroptotic, then selenium availability should modulate it, so dietary selenium is **not**
a neutral "apoptosis-threshold" nutrient in this lineage — the direction (more GPX4 capacity) opposes the shogaol mechanism. *Test:* Se-depleted vs Se-repleted media in ≥2 Ewing lines and, separately, ≥2–3 CIC::DUX4 lines
(report each CIC-DUX4 line individually per ADR-0029); shogaol dose–response ± ferrostatin-1/liproxstatin-1; GPX4 activity, lipid-peroxidation (C11-BODIPY). *Falsifier:* shogaol IC50 unchanged by Se status and not rescued by
ferroptosis inhibitors → ferroptosis is not the operative arm, and the selenium tension disappears. Phenotype-level mechanism only; not a statement about any person's selenium intake.

**[Forward Hypothesis 2] — Tumour-local deconjugation, not plasma free-drug, determines whether dietary-derived shogaol/gingerols ever reach an active concentration.**
*Basis:* human plasma carries gingerol/shogaol glucuronides with no detectable free analyte (18708382); tumour microenvironments can have raised β-glucuronidase activity (`[no direct citation; mechanism inferred from glucuronide-deconjugation biology]`).
*Test:* oral shogaol/ginger-extract dosing in SK-N-MC xenograft-bearing mice with LC-MS/MS of tumour free vs conjugated shogaol, ± a β-glucuronidase inhibitor; compare with the in-vitro EC50 from the original paper.
*Falsifier:* tumour free-shogaol stays >10× below the in-vitro EC50 at any tolerated oral dose → the dietary route is closed regardless of in-vitro potency.

**[Forward Hypothesis 3] — A "physiological-concentration kill screen" for the whole V1 dietary track.**
*Basis:* §7 shows almost every V1 candidate is cell-active only 10–1,000× above human exposure; v3–v6 have never tested any candidate at its human-achievable (total-metabolite) concentration in a fusion-negative or CIC-DUX4 round-cell line.
*Test:* pre-register a panel (Ewing lines; CIC::DUX4 lines individually; fusion-negative controls) treated with each compound, and its principal human conjugate metabolite, at ≤1 µM for ≥72 h; read proliferation, MAPK (pERK), and cell-cycle readouts.
*Falsifier / kill criterion:* if none shows a pre-specified effect at ≤1 µM, the V1 dietary-mechanism lane (as opposed to nutrition/host-biology) should be recorded as closed on achievability grounds — a negative result the catalog currently lacks.

---

## 11. Atypical-case notes

All entries are pathway-level and none depends on a CIC-DUX4 junction, so they remain *mechanistically* applicable to a fusion-unconfirmed case. The corollary (§9) is that
none has CIC-DUX4 support either, and the Ewing-lineage entries (shogaol, GPX4/selenium) are untested on the CIC-DUX4 branch. Junction-specific ASO/vaccine/CAR-T concepts are outside this file.

---

## 12. Tooling status — what ran and what did not

| Step | Status | Detail |
|---|---|---|
| `pubmed_fetch.py` (live NCBI) | **RAN** | 23 topic pulls (window 2026/06/14–2026/12/26, `--require-abstract`), plus uid-lookups for citation verification. Final sweep: 64 of the PMIDs cited in this file re-fetched together by uid — **64/64 resolve, titles match the claims here; 1 flagged (38910277, Retracted Publication; cited only as withdrawn)**. Five minor references (43176043, 43236548, 15309458, 15309451, 42671218) were emitted by `pubmed_fetch.py` in earlier pulls this session (title seen, abstract not read) but were not in the final uid sweep. Window pool: 2,641 unique records. Flags on cited records otherwise none. |
| `research_models.py check` | **RAN** — exit 0 (all weights cached, Hub reachable) | |
| `research_models.py rank --rerank` | **RAN** on 17 topic pools | Reading order only. One rank run exceeded a foreground timeout and completed in background; outputs recovered in full. |
| `research_models.py entail` | **RAN** on 9 load-bearing claims | Results: shogaol-anti-Ewing claim 0.99 ent.; piperine-via-metabolic-inhibition 0.997; Shoba 2000% 0.88; green-tea/pazopanib 0.99; GPX4-dependence 0.998; raw-vs-cooked SFN 0.92; gingerol-free-undetectable 0.58 ent./0.32 contr. (I read the abstract: free analytes undetectable — claim true); thymoquinone-CYP3A4-IC50 scored *neutral* 0.91 (abstract does state 25.2 ± 3.1 µM — **I read it; the model missed it**); **"dietary ginger delivers shogaol at Ewing-active concentrations" scored 0.75 entailment against an abstract that says nothing of the kind — a false positive.** Scores did not clear or set any `[VERIFY]`. |
| OpenMed grounding `--team v1-food` | **RAN**, exit 0 | The `v1-food` team uses only `chemical_detection_pubmed`. It recognised all 30 compound/drug names (quercetin … pazopanib incl. 6-shogaol, 6-gingerol, glucoraphanin, selenomethionine) and, **by design of that team, none of the genes, species or diseases**. |
| OpenMed grounding, substitution `--team v1-lead` | **RAN**, exit 0 | Substituted to cover gene/pathway/species/disease entities (chemical + pharma + oncology models): additionally recognised myrosinase, *Nigella sativa*, *Zingiber officinale*, *Curcuma longa*, CYP3A4/2C9/2B6, P-glycoprotein, GPX4, PLK1, NPM1, TRIM28, BRD4, CDK4, ERK, MAPK, EZH2, HDAC, Ewing sarcoma, CIC-DUX4 sarcoma. Grounding ≠ verification. Entity list and TSVs were written to `/tmp` (not the repo; no `grounding.tsv` committed by this run). |
| `sarcoma-pre-output-check` / red-team | **RAN** (below) | |

**Red-team pass (disconfirm / alternative / flip-test / steer-audit).** *Disconfirm:* the strongest case against ranking shogaol #1 is that it rests on one abstract-level paper, one xenograft model, and zero exposure data — so rank 1 is an *evidence-tier* ordering only, and I kept achievability as its own column.
*Alternative:* the Ewing result could be line-specific (SK-N-MC) and fail in CIC-DUX4 lines; stated in §5/§9. *Flip-test:* had the shogaol paper been in a non-sarcoma line, it would sit near luteolin/fisetin (P2/P4) — the lead's steer toward including it is legitimate on Directness grounds, but the lead's "higher than almost anything else" framing is true only for tier, not for relevance to what food delivers. *Steer-audit:* the lead's brief asked for the entry as "mandatory"; I included it, but it did not change any other entry's tier.

---

## 13. What I could not establish

1. **Full text of the shogaol paper**: concentrations, in vivo dose/route, line count, authentication, effect sizes, "6-" vs other chain length.
2. **Any human exposure of free shogaol/gingerols from food.** Only the 2008 PK study (n=27, conjugates only) was found; detection limits not in the abstract.
3. **Cell-line-active concentration ranges for 11 of the 14 standard compounds** — v3's numbers are uncited and my abstract-level reads did not carry them. Only luteolin (100 µM, 43108890) and thymoquinone-CYP IC50s (29989011) were newly sourced.
4. **Human plasma numbers for EGCG, quercetin, apigenin/luteolin, genistein, kaempferol, lycopene, sulforaphane** (abstracts read carried none).
5. **Any BRD4/bromodomain evidence for curcumin, EGCG, kaempferol** — 0 hits in 2,641 window records, so the Layer-B mechanism for those three remains whatever the older literature (not re-checked) says.
6. **Whether piperine "enhancement" is largely manufacturer-sponsored** — taken from a single perspective article (42964084) that summarises 22 studies; I did not verify the individual studies. It does not overturn Shoba 1998 (9619120), whose abstract directly reports the 2000% figure with an undetectable-to-very-low control.
7. **Direct curcumin–CYP3A4/P-gp, ginger–CYP3A4/P-gp, omega-3–bleeding, sulforaphane–Nrf2–doxorubicin sources** — queries returned no usable abstract; NOT searched: EMBASE, Scopus, Cochrane, DrugBank/PubChem, FDA/EMA labels, ClinicalTrials.gov, Natural Medicines.
8. **Whether pools capped at 200 hid relevant records**: 8 topics hit the cap; only top 10–12 read by rank.
9. **Perishable regulatory/trial status**: none was load-bearing in this food refresh; no approval/trial claim is made. Fisetin trial counts come only from review 42796982's abstract.
10. **Studies published before 2026-06-14 but missed by earlier runs** were only incidentally retrieved (PK anchors); no systematic back-search was done.
11. **Quantitative composition (mg/serving) of any food** — v3's figures are uncited and withheld.
12. **The 12-month sulforaphane phase II result (95 µmol/day, bronchial Ki-67 −20% vs placebo +65%)** comes from the abstract of systematic review 42614280, not the primary paper — `[VERIFY]` and not a V1/sarcoma result.

---

## 14. `[VERIFY]` register (claims not confirmed against full text / a live primary source)

- Everything attributed to PMID **42303003** beyond the abstract (concentrations, "6-" chain, dose, authentication); "oral 6-shogaol bioavailability is poor" (lead's statement).
- v3 carried-over **uncited** numbers: all cell-line-active ranges (curcumin 5–20 µM, quercetin 10–50, EGCG 10–50, apigenin 10–40, gingerol 10–100); human plasma 0.1–1 µM (quercetin), 0.1–0.5 µM (EGCG), 0.03–0.34 µM (apigenin/luteolin); "10–100×" sprout glucoraphanin density; ESP/nitrile diversion; "stand ~40 min"; heat/drying converts gingerol→shogaol; RDA 55 µg / UL 400 µg selenium, UL 40 mg zinc; lycopene/β-carotene fat-and-heat effects; strawberry fisetin content.
- Fisetin trial figures (34 registered / 4 completed) — review abstract only (42796982).
- Sulforaphane phase II result (secondhand, 42614280).
- Interaction directions for the five backbone drugs — class-level inference throughout §8.
- All PMC-only and unnumbered references listed unchecked in §2.

---

## 15. Search log (for reproducibility; PubMed only, window 2026/06/14–2026/12/26 unless stated)

Topic → boolean core → `found/parsed` (cap 200): curcumin-chemo (curcumin/curcuminoid × CYP3A4/P-gp/doxorubicin/ifosfamide/cyclophosphamide/etoposide/vincristine/bioavailability/PK) 200/199 · curcumin-trial 101/101 ·
piperine 50/50 · EGCG/green tea × cancer/BRD4/hepatotox/chemo/PK 200/198 · sulforaphane/glucoraphanin/sprouts/myrosinase 95/94 · quercetin 200/200 · omega-3/EPA/DHA/fish oil × cancer/chemo/raft/RAS 189/187 ·
fisetin 55/54 · apigenin/luteolin 200/199 · gingerol/shogaol/ginger 129/128 · β-carotene/carotenoid/carrot juice 200/200 · thymoquinone/*N. sativa* 110/108 · selenium 200/200 · zinc 189/189 ·
genistein/isoflavone/soy 200/200 · lycopene 82/81 · berberine 200/199 · kaempferol 118/118 · nitrate/beetroot 103/101 · Ewing/CIC/round-cell × diet terms 8/8 · herb-drug × backbone drugs 9/9 ·
sarcoma-family × 22 compound names 22/20 · `CIC-DUX4 OR CIC-rearranged OR CIC::DUX4 OR CIC fusion` 18/18. Unrestricted-date lookups used only for PK anchors and citation repair (uid or title queries).
Keyword grep across the 2,641-record pool: "BRD4" 0, "bromodomain" 0, "ifosfamide" 0, vincristine 3, etoposide 2, cyclophosphamide 18 (none a dietary-vs-backbone interaction study except the framework review 43047311).
Date filter is PubMed publication date; some records carry 2027 issue dates. Abstracts are not full text.

---

*Research simulation / hypothesis generation only — not medical advice, not a dosing or sequencing recommendation, and not an assessment of any individual's regimen or diet.*
