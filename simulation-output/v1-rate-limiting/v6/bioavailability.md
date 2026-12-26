# V1 Rate Limiting — Bioavailability (run N = 6, evidence & PK refresh, 2026-12-26)
# Sub-agent role: Bioavailability Specialist
# Output for: V1 Team Lead v6 reconciliation

Summary: Phenotype-level pharmacokinetic constraints on the V1 compound set (curcumin ± piperine, EGCG, quercetin, sulforaphane/glucoraphanin, fisetin, apigenin/luteolin, genistein, berberine, thymoquinone, resveratrol, lycopene, omega-3 EPA/DHA, ascorbate, vitamin D3, selenium, zinc, β-carotene): per-compound cell-active vs achievable-human concentration with explicit fold mismatch, what metabolites do to the mechanism claim, assay-floor caveats, and — as the priority interaction — published pharmacology of piperine (and curcuminoids) at CYP3A4/CYP2B6/P-gp against the five backbone agents of the Ewing-like VDC/IE regimen. Refreshes the track last run 2026-06-14. **Deliberately excludes:** any individual's regimen, any dose, any start/stop/sequence/timing statement (`SCOPE.md`), food sourcing and supplement safety (other specialists), and any CIC-DUX4-specific tissue-distribution claim (none exists).

Confidence: **Medium** for the human-PK anchors that were re-verified against live PubMed this run (curcumin, resveratrol, apigenin, ascorbate, EGCG-from-tea, vincristine/etoposide/ifosfamide interaction pharmacology); **Low** for berberine, genistein, lycopene, zinc, selenium/vitamin D/β-carotene plasma figures (numbers not retrievable or not re-verified this run — carried as `[VERIFY]`); **Low** for anything about tumour-tissue concentration (no data exist for any compound in any sarcoma). The human piperine–CYP3A evidence is **discordant** (one null probe study, one small positive probe study, one positive P-gp probe study) and no human co-administration study with any backbone agent was found.

Case framing: Era B (`CASE-BASELINE.md`). Driver unresolved: D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306 (overlapping 90% CIs) — a coin flip. **Every finding in this file is pharmacokinetic and fusion-agnostic**: whether a compound reaches a concentration is independent of which driver the tumour has. The *mechanism* claims the concentrations are compared against (BRD4 binding, ERK dampening, CDK4/CCND1) are CIC-DUX4-direct or Ewing-proxy at best and carry no P0 anchor for this phenotype (`CASE-BASELINE.md` §5a). Nothing here is medical advice; `SCOPE.md` is normative.

---

## 0. Scope boundary (binding)

This file is published pharmacology about a *disease phenotype's standard backbone*. It does **not** evaluate any person's medications, supplements or diet; contains no dose a reader can execute (trial doses appear only in prose as what a cited study administered); and gives no start/stop/delay/substitute/sequence instruction and no timing tied to anyone's treatment. A question about a regimen someone is actually taking requires the full medication list, organ function, cycle timing and authority to act, all of which sit with the treating oncologist and hospital pharmacist.

The Era-A V1 bioavailability files (`bioavailability.md`, `v2/`, `v3/`) were written around a named individual's self-administered regimen and carried a per-person "taking" label and per-person assessments. **That construction is not reproduced here** (`protocol-v5.md` §0 rows 2–4). Their *pharmacology* is re-derived at phenotype level below; their person-specific framing is dropped.

---

## 1. Headline findings (read first)

1. **Citation-integrity defect found in the Era-A V1 track (golden rule 1).** Twelve PMIDs carried in the v1/v2/v3 V1 files (and propagated into `protocol-v1/v3/v4`, `v1-summary*`, `supplement-protocol*`) do **not** resolve to the papers they are cited for when looked up in live PubMed today (2026-12-26): eleven resolve to *unrelated* papers (e.g. a "Cheng 2001 curcumin" PMID resolves to a history-of-pharmacy postcards article; "Lee 2002 EGCG" to a p53 paper; "Clarke 2011 sulforaphane" to an ECG paper) and one returns no record. Correct identifiers for the real papers were located and verified (§9). `protocol-v5.md` and `findings-ranking.md` do **not** contain any of the twelve (grep-checked). The numerical claims attached to these citations were therefore **not re-verifiable from the cited identifier** and are `[VERIFY]` wherever they reappear below.
2. **Piperine's "bioenhancer" effect is an enzyme/transporter-inhibition effect, and the human evidence for it is thinner and more discordant than the supplement literature implies.** It cannot be separated from the interaction question (§4) — but the *size* of the human CYP3A effect at supplement exposure is unsettled: a randomized crossover in 8 volunteers with a curcuminoid/piperine preparation found **no meaningful change in midazolam PK** (PMID 22725836), whereas a 20-volunteer study found a small (~9%) clearance reduction (PMID 24398010, methodologically weak) and a 12-volunteer study found a **+68% fexofenadine AUC** (P-gp probe; PMID 27981349).
3. **Curcumin's headline bioavailability problem is worse than previously written.** In the newest independent crossover (PMID 40487425, 2025) unconjugated curcumin stayed **< 2 nM in most arms; piperine added no benefit**; the best formulation reached 6.7–38 nM — still ~100× below in-vitro concentrations. This was missing from the June file.
4. **No human data, and no tumour-tissue data, exist for any V1 compound in sarcoma** (searches named in §13).
5. **Ascorbate is three different interventions** (oral / liposomal / IV-pharmacologic); the oral→IV gap re-verified from primary PK is ~60–100×, and liposomal adds only ~+21–27% (PMIDs 15068981, 39237620).
6. **Thymoquinone's "no human exposure" statement needs its assay floor attached:** the one human serum study is n = 2 with a method whose reliable range starts at 5–10 µg/mL (≈ 30–61 µM), so a non-detect excludes only supra-30-µM levels and says almost nothing about the 1–70 µM cell-active range (§5).

---

## 2. The Shoba 1998 caveat — reproduced verbatim (mandatory)

Source: `docs/05-attack-vectors.md`, "Bioavailability Caveats (Mandatory Reading)", first bullet (line 72). Checked character-for-character against the file before writing (§12).

> **Curcumin + piperine**: The widely-cited "~2000% bioavailability increase" comes from Shoba et al., *Planta Medica* 1998 — a single-dose pharmacokinetic study, n=10 healthy volunteers, 2 g curcumin + 20 mg piperine. The curcumin-only control arm produced serum levels below the assay's limit of detection, so the "20×" number is computed against a near-zero baseline. The directional finding (piperine increases curcumin absorption) is real and reproduced; the **specific 2000% figure should not be cited as a universal multiplier**.

Primary record exists in live PubMed: Shoba G et al., *Planta Med* 1998;64:353–6, **PMID 9619120** (confirmed 2026-12-26).

**What the evidence supports now — and an honest qualification of the caveat's own "reproduced" clause.** The caveat says the directional finding is "real and reproduced." The post-1998 human data are more mixed than that sentence suggests, and the lead should read it with the following alongside:

| Study (all human, healthy volunteers unless stated) | Finding on piperine + curcumin(oid) | PMID | Tier |
|---|---|---|---|
| Vareed 2008, CEBP, single very high oral curcumin doses (gram range), n=12 | Free curcumin detectable at any of 14 time points in **only 1 subject** (LOD 50 ng/mL); glucuronide/sulfate conjugates in all | 18559556 | Clinical-Trial |
| Cuomo 2011, J Nat Prod, randomized double-blind crossover | Phospholipid formulation ~**29×** total curcuminoid absorption vs unformulated, but **only phase-2 metabolites detectable**; plasma still well below concentrations needed for most in-vitro targets | 21413691 | Clinical-Trial |
| Frontiers Nutr 2023, n=47 people on their own supplements, HPLC-MS/MS | Curcuminoids 1.0–18.6 ng/mL; up to 25.4 ng/mL after β-glucuronidase; "~1000-fold" below an expected effective level; **piperine-containing products did not give higher concentrations** | 38099182 | Clinical-Trial (observational) |
| iScience 2025, n=9 males crossover, three formulations ± piperine | Unconjugated curcumin **< 2 nM in most cases incl. high-dose + piperine**; best formulation 6.7–38 nM at 30 min, ~100× below in-vitro; conjugates > 10 nM (≈100× higher with the best formulation); "**piperine addition provided no benefit**" | 40487425 | Clinical-Trial |
| Cureus 2025, n=14, single dose, three arms | 1% vs 10% piperine curcuminoid products: Cmax 10.9 vs 663.6 ng/mL — shows the *formulation/dose-form* dominates; sponsor-developed comparator, tiny arms (n=4–5) | 41426786 | Clinical-Trial (low weight) |
| Frontiers Nutr 2026 perspective (reviewing 22 human PK studies) | Reports that piperine-free-of-manufacturer-involvement trials "have not confirmed enhancement for curcumin or resveratrol at supplement doses"; abstract-sourced → `[VERIFY]` against full text | 42964084 | Mechanistic (narrative) |
| Resveratrol ± piperine, n=24, pilot RCT | Cmax 18.5 vs 29 vs 16 ng/mL (0/5/25 mg piperine); no significant dose relationship | 32868637 | Clinical-Trial |

Net: the *direction* (piperine can raise exposure of some co-ingested compounds) is established for several drugs (§4), but for **curcumin specifically** the post-2008 independent data do not reproduce a meaningful gain in the species that matters (free, unconjugated curcumin). The "2000%" figure is not a stable quantity and, on current evidence, the sign of the effect on *free* curcumin is itself uncertain. Tier for any V1 BRD4/ERK claim at achievable curcumin exposure: **Preclinical-Cell, Theoretical-at-achievable-exposure**.

---

## 3. Per-compound concentration-mismatch table (the core deliverable)

**How to read it.** Cell-active = a concentration at which a cited cell/enzyme study reports the V1-relevant effect. Achievable = a *human* concentration from a real PK study (route stated). Fold mismatch = cell-active ÷ achievable, computed with the arithmetic shown. Where either number could not be retrieved this run, the ratio is **not computed** and the row says why. Plasma concentrations are of the species named (parent vs total incl. conjugates). Molar conversions use MW: curcumin 368.4, EGCG 458.4, apigenin 270.2, thymoquinone 164.2. **No CIC-DUX4 or sarcoma cell line is among the sources**; every cell-active figure is from a non-sarcoma line unless stated, so the *Directness* of every row is P4 (pathway-only) at best.

| Compound (V1 layer) | Cell-active concentration (source) | Achievable human concentration, route (source) | Fold mismatch | Species caveat / tier |
|---|---|---|---|---|
| **Curcumin** (B: BRD4/super-enhancer, polypharmacology) | "~µM" in vitro; the V1 files' 5–20 µM is **unsourced** `[VERIFY]`; independent human papers say achievable levels are ~100× (iScience 2025) to ~1000× (Front Nutr 2023) below in-vitro concentrations | Oral, **unconjugated**: < 2 nM typical; 6.7–38 nM best formulation at 30 min (PMID 40487425). Conjugates ≥ 10 nM, ~1 µM with best formulation | Using 5–20 µM: **best case 5 µM ÷ 0.038 µM ≈ 130×; typical 20 µM ÷ 0.002 µM ≈ 10,000×** → **~130 – 10,000×** on the free species | Conjugates dominate; free species is what binds targets. Preclinical-Cell; Theoretical at achievable exposure |
| **EGCG** (B) | 63.5 µM (ME180) and 81.5 µM (SiHa) in a synergy assay with myricetin (PMID 40976903); the V1 files' 10–50 µM is **unsourced** `[VERIFY]` | Brewed-tea ingestion: Cmax **77.9 ng/mL ≈ 0.17 µM** *total* EGCG (free + conjugated) (PMID 12376503). Purified-EGCG Cmax not extracted; Chow 2003 shows AUC rises >60% after 4 weeks of once-daily 800 mg (PMID 12960117) | **63.5 ÷ 0.17 ≈ 370×; 81.5 ÷ 0.17 ≈ 480×** (tea, total EGCG); with the unsourced 10–50 µM: ~59–290× | Free EGCG < total. Fasting raises exposure (PMID 43027674). Preclinical-Cell |
| **Quercetin** (A/B) | Met IC50 **12 µM**, HGF-induced Akt IC50 **2.5 µM** (medulloblastoma line; PMID 19244381); IC50 **28.7 µM** (MDA-MB-231; PMID 39760839) | Oral: **only quercetin glucuronides, no free quercetin** detectable in plasma (PMID 11361045). IV: plasma levels inhibited lymphocyte tyrosine-kinase activity at doses causing dose-limiting nephrotoxicity (PMID 9816216) | **Not expressible** for free aglycone (below detection; floor not stated in abstract). The 2009 authors themselves call the 2.5–12 µM effects achievable through diet — this **conflicts** with the plasma data and is `[VERIFY]` | IV route ≠ oral. Preclinical-Cell |
| **Sulforaphane** (B/V3: HDAC) | **10–30 µM** (oral SCC line; G2/M at 10 µM; PMID 39071758) | Bioavailability by urinary excretion: sprout-derived-SFN beverage **~70%** vs glucoraphanin-rich beverage **~5%** (PMID 21372038); raw broccoli **37%** vs cooked **3.4%** (PMID 18950181); supplement vs sprouts "dramatically lower" (PMID 21816223). **Plasma µM not in the abstracts read** | **Not computed.** The V1 files' "0.5–2 µM ⇒ 3–10×" cited an invalid PMID → `[VERIFY]`; if 0.5–2 µM is right, 10–30 µM gives **5–60×** | Absorption is excellent *if* converted; activation (myrosinase) is the variable. Still the best ratio in the track *conditionally*. Preclinical-Cell |
| **Fisetin** (C: ETS/CDK4) | DYRK1B **enzyme** IC50 1.2 µM (PMID 43005627, NEW, cell-free kinase assay — not a cell-based V1 mechanism) | **No human PK found** (query in §13). A 2026 review identifies 34 registered trials, 4 completed with results; PK not stated (PMID 42796982) | **Not expressible** | Preclinical-Cell; Theoretical |
| **Apigenin / luteolin** (B/C) | Apigenin IC50 **70.1–84.1 µM** (K562, DOHH2; PMID 42278191) | Apigenin after a parsley bolus (65.8 µmol/kg apigenin equivalent): **Cmax 127 ± 81 nmol/L**, LOD 2.3 nmol/L (PMID 16407641). Luteolin: no human PK retrieved | **70.1 ÷ 0.127 ≈ 550×; 84.1 ÷ 0.127 ≈ 660×**; using mean+SD (0.208 µM): 340–400× → **~340–660×** | Bolus is large (per kg body weight); realistic food intake lower. Preclinical-Cell |
| **Genistein** (C) | Not extracted this run | Isoflavone serum PK exists (PMID 12672914) but concentrations were not in the extracted abstract | **Not computed** `[VERIFY]` | Estrogenic activity is a documented pharmacological property; Preclinical-Cell |
| **Berberine** (A) | 20 µM induces AMPK phosphorylation (hepatoma Huh7; PMID 36079851) — *metabolic*, not oncologic | Plasma assay validated to 0.02 ng/mL (PMID 17531424) — an LOQ, not a measured level. "~1% oral bioavailability" cited an invalid PMID → `[VERIFY]` | **Not computed** | Preclinical-Cell |
| **Thymoquinone** (B/A) | IC50 **1.38–4.8 µM** (24–72 h, one line; PMID 43141849) to **23.4–69.5 µM** (lung lines; PMIDs 42327874, 39004062) — 50-fold spread across lines | Serum: **not detectable** in n = 2 after oil ingestion; the method's reliable range starts at **5–10 µg/mL ≈ 30–61 µM** (PMID 38003621, 2023). NEW: urine TQ/TQ-H₂ **qualitatively** detected after repeated oil intake, n = 4 treated; "does not permit PK conclusions" (PMID 42744850) | **Indeterminate — not a real zero.** The assay floor (~30 µM) sits *above* most of the cell-active range, so non-detect cannot exclude 1–10 µM exposure | Preclinical-Cell; **Theoretical-at-achievable-exposure** |
| **Resveratrol** | Chemopreventive effects in vitro require "at least 5 µM" (stated in PMID 17548692) | Parent **2.4 µM** at the highest dose tested (single dose); monoglucuronides/sulfate **3–8×** higher (PMID 17548692). Piperine did not significantly raise it (PMID 32868637) | **5 ÷ 2.4 ≈ 2×** at the highest single dose, best case (parent) — the **most favourable ratio in the track** but it is a peak after a large acute dose, with rapid clearance (77% of urinary species within 4 h at lowest dose) | Peak ≠ sustained exposure. Clinical-Trial (PK); Preclinical-Cell (effect) |
| **Lycopene** (A) | Not extracted | Not extracted (RCT queries returned microRNA/inflammation endpoints, not PK) | **Not computed** | Dietary-Observational (prostate); no V1 mechanism value established here |
| **Omega-3 EPA/DHA** (A) | Membrane-compositional mechanism: **no plasma threshold applies**. The RAS-nanocluster/raft claim itself: `[no direct citation; mechanism inferred from general lipid-raft biology]` — my PubMed query returned only KRAS-pancreatic-cell and breast-cancer EPA papers | Relative bioavailability of EPA+DHA: re-esterified TG **124%**, free fatty acid **91%**, ethyl ester **73%** vs natural fish oil (PMID 20638827) | **Not applicable** (no concentration threshold) | Dietary-Observational + Mechanistic |
| **Ascorbate** — three interventions | Pro-oxidant/H₂O₂ effect in vitro at ~mM (the V1 files' "≥ 1 mM" is **unsourced here** `[VERIFY]`) | **Oral** 1.25 g → peak **134.8 µM**; maximum tolerated oral regimen predicted **220 µM**; **IV** 50 g predicted **13,400 µM** (Padayatty 2004, PMID 15068981). **Liposomal oral**: plasma Cmax **+27%**, AUC0–24 **+21%** vs plain (PMID 39237620; 2025 scoping review of 10 PK studies PMID 40506693) | Oral ceiling vs ~1 mM: **≥ 4.5×** (1000 ÷ 220); liposomal (+27%) ≈ 280 µM: **≥ 3.6×**. **IV ÷ oral-ceiling = 13,400 ÷ 220 ≈ 61×; IV ÷ 1.25-g oral = 13,400 ÷ 134.8 ≈ 99×** → **~60–100×** (June file said 100–150× from an unverified 25–30 mM figure — **revised downward** on primary data, model-predicted) | Oral/liposomal sits in the antioxidant regime; IV is a different intervention. Antioxidant-during-chemo caution: PMID 18505970. Mechanistic (oral); Clinical-Trial (IV) |
| **Vitamin D3** | Calcitriol **50–200 nM** (osteosarcoma Saos-2, PMID 32955002); 10–100 nM "physiological" in a combination study (PMID 34083285) | Circulating 1,25(OH)₂D is typically picomolar `[VERIFY — no source retrieved]` | If ~100 pM: **50–200 nM ÷ 0.1 nM ≈ 500–2,000×** `[VERIFY]` — but tumour-cell intracrine conversion of 25(OH)D complicates the comparison | Cancer-incidence endpoint null in VITAL (PMID 30415629). Mechanistic |
| **Selenium** | Selenite IC50 **2.7–11.3 µM**; methylselenocysteine **79.5–322.6 µM** (PMID 32656599); selenite 4.9 µM (HeLa, PMID 41674943) | Plasma selenium ~1–1.5 µM typical `[VERIFY — no source retrieved]` | Not computed; chemical-form dependence (selenite vs organic) is **> 10×** | Narrow safety window; SELECT null/possible harm (PMID 19066370) |
| **Zinc** | Query returned only ZnO nanoparticle papers; **no usable cell-line figure** | Not retrieved | **Not computed** | Excess displaces copper; Mechanistic (cofactor) |
| **β-carotene** | No V1 A/B/C mechanism threshold defined | Plasma figures from the June file were not re-verified `[VERIFY]` | **Not applicable** | **Harm signal:** isolated supplementation raised lung-cancer incidence in smokers (ATBC PMID 8127329; CARET PMID 8602180) |

**Molecular mechanism claim each row is tested against, and CIC-DUX4 evidence (per-entry fields).** *Evidence in CIC-DUX4 specifically: **None direct** for every compound in this file* (no CIC-DUX4 or sarcoma PK, tissue-concentration or cell-line figure was retrieved; Directness P4, pathway-only, at best). Mechanisms: curcumin — reported disruption of BRD4–acetylated-chromatin binding and broad kinase/NF-κB polypharmacology (primary BRD4 source **not found**, §13 item 5); EGCG — reported BRD4 BD1 binding and DNMT/EZH2 modulation (BRD4 primary **not found**); quercetin — Met and Akt kinase inhibition (PMID 19244381); sulforaphane — class-I HDAC inhibition via metabolites (PMID 39071758, cell-level); fisetin — DYRK1B enzyme inhibition (PMID 43005627) and reported CDK4/ETS suppression (primary not retrieved); apigenin/luteolin and genistein — cell-cycle arrest/CDK modulation (cell-line only); berberine — AMPK activation upstream of MAPK (PMID 36079851); thymoquinone — pleiotropic cytotoxicity (PMIDs 43141849, 42327874) and CYP2C8 inhibition (42555833); resveratrol — SIRT1/kinase modulation (not re-sourced); omega-3 — membrane/raft composition shifts (no primary found); ascorbate — H₂O₂ generation via extracellular Fe/Cu redox at pharmacologic concentration (IV regime) vs antioxidant at oral; vitamin D3 — VDR transcriptional programme (PMIDs 32955002, 34083285); selenium — selenoprotein/thioredoxin-reductase redox axis (PMID 32656599); zinc — enzyme/zinc-finger cofactor; β-carotene — retinoid precursor (harm signal only). Feasibility band (F1–F5): not applicable — no clinical/experimental-track entry; all rows are dietary/supplement-level pharmacology.

**Reading across the table (re-verified rows only):** free-species ratios run from ~2× (resveratrol, best case) to ≥ 10,000× (curcumin, typical). The conclusion of the June file survives — dietary V1 polyphenol mechanisms are not reproduced at achievable concentrations — but three of its specific numbers (sulforaphane 3–10×, EGCG supplement 0.5–2 µM, ascorbate 100–150×) were attached to defective citations and have been replaced or flagged here.

---

## 4. Priority interaction: piperine (and curcuminoids) at CYP3A4 / CYP2B6 / P-gp against the VDC/IE backbone

**Framing.** Published pharmacology at disease level. Not applied to any individual (`SCOPE.md`). Evidence tiers are per statement. **Search disclosure (ADR-0026):** PubMed (via `scripts/pubmed_fetch.py`, queries in §13). **Not searched:** EMBASE, Web of Science, Cochrane, DrugBank, PharmGKB, FDA/EMA labels, Flockhart/Indiana table, CTIS/ClinicalTrials.gov. No human co-administration study of piperine or curcumin with ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin was **found** by the PubMed queries run — that is a statement about those queries, not about the literature.

**Withdrawn-review hazard (checked).** The obvious review for this topic, *"WITHDRAWN: Pharmacokinetic Drug Interactions of Piperine: A Review of Pre-clinical and Clinical Studies"* (PMID **38910277**, Curr Drug Metab 2024-06-19), carries PubMed publication type "Retracted Publication"; its abstract is the withdrawal notice (re-checked live 2026-12-26 after the V1 lead raised it). **It is not cited for any claim below.** This is why the case is built from primary studies.

### 4.1 Piperine's enzyme/transporter inhibition — the primary data

| Parameter | Value | System | PMID | Tier |
|---|---|---|---|---|
| P-gp inhibition (digoxin transport) | IC50 **15.5 µM** | Caco-2 | 12130727 | Preclinical-Cell |
| P-gp inhibition (cyclosporine A transport) | IC50 **74.1 µM** | Caco-2 | 12130727 | Preclinical-Cell |
| CYP3A4 inhibition (verapamil metabolites) | Ki **36–77 µM** (mixed) | Human liver microsomes | 12130727 | Preclinical-Cell |
| CYP3A inhibition | IC50 **5.5 µM**, Ki 5.4 µM (non-competitive); other CYPs IC50 > 29 µM | Human liver microsomes/recombinant | 18480186 | Preclinical-Cell |
| CYP3A4 inhibition | IC50 **2.12 µM** (curcumin 11.9 µM; capsaicin 1.84 µM) | Recombinant CYP3A4 | 27821437 | Preclinical-Cell |
| CYP3A mechanism-based inactivation | K_I **30.7 µM**, k_inact 0.041 min⁻¹ | Human liver microsomes | 31748224 | Preclinical-Cell |
| CYP3A4 vs CYP3A5 | Inhibition by piperine **~5–7× stronger for CYP3A4 than CYP3A5** (K_I ~1/7, k_inact ~1/2 of CYP3A5's) | Recombinant | 18480186; 36043771 | Preclinical-Cell |
| **Chronic exposure: induction** | 2-week piperine pretreatment **induced intestinal P-gp** via PXR activation (reporter activity increased in human hepatoma cells) and *lowered* oral diltiazem exposure 36–48% | Rat + human hepatoma cells | 22927137 | Preclinical-Animal |

**Estimator caution (ADR-0030):** CYP3A4 potency for piperine spans **2.1 – 77 µM** across the five assays above — a ~36-fold spread from different substrates, enzyme sources and statistics (IC50 vs Ki vs K_I). These are **not the same quantity**; do not average them and do not read the spread as irreproducibility. Free plasma piperine at supplement doses is unknown to me: one human study reports piperine Cmax of 3.77–6.59 µg/mL (≈ 13–23 µM) after 100–200 mg of a *multi-herb extract* (PMID 33628282), a number that seems high and is `[VERIFY]` (unit/matrix not confirmed from the abstract); gut-wall concentrations on first pass are higher than plasma.

### 4.2 Human evidence that piperine (± curcuminoids) alters co-administered drug exposure

| Probe/context | Result | n | PMID | Reading |
|---|---|---|---|---|
| Fexofenadine (P-gp substrate), repeated-piperine pretreatment (10 days) | AUC 3,404 → 5,725 ng·h/mL (**+68%**), Cmax 407 → 767 ng/mL, CL/F 35.4 → 20.7 L/h | 12 | 27981349 | Positive; P-gp (oral probe) |
| Midazolam (CYP3A probe), 3-day piperine pretreatment | Half-life 1.71 → 1.88 h, clearance 37.1 → 33.6 mL/min (**~9% lower**); only 3 samples, one-compartment fit, implausibly small SDs | 20 | 24398010 | Weak positive; methodology limits |
| Midazolam, flurbiprofen, paracetamol; **curcuminoid/piperine preparation** (four doses over two days) vs placebo | **No meaningful change** in Cmax, AUC, clearance, half-life or metabolites of any probe | 8 (6-way crossover) | 22725836 | **Null** for CYP3A, CYP2C9, UGT/SULT at that exposure; CYP2B6 and P-gp not probed |
| Chlorzoxazone (CYP2E1), repeated-piperine pretreatment (10 days) | CL/F 24.8 → 13.7 L/h; metabolite formation decreased | 12 | 27670974 | Positive; CYP2E1 |
| Tamoxifen (prodrug) with curcumin ± piperine, three-times-daily co-administration, in patients | Endoxifen AUC0–24h **−7.7%** (p = 0.07) with curcumin, **−12.4%** (p = 0.02) with curcumin + piperine | patients | 30909366 | Direction is **decrease of active metabolite** — a human *prodrug-activation* precedent for the supplement pair, mediated by phase II effects per the authors, not demonstrated CYP3A inhibition |
| PBPK prediction for a modelled 7-day daily piperine exposure | AUC ratios > 1.25 for six CYP3A4 substrates: ritonavir +31%, nifedipine +34%, cyclosporine +35%, triazolam +36%, alfentanil +39%, simvastatin +59% (**no chemotherapy agent modelled**) | model | 39456737 | Model-derived, Mechanistic |

*What the trials administered (prose, as literature; not a dose to act on):* the fexofenadine and chlorzoxazone studies gave piperine 20 mg/day for 10 days; the midazolam study (24398010) gave 15 mg for 3 days; the null probe study (22725836) gave 4 g curcuminoids with 24 mg piperine over four doses; the tamoxifen study gave curcumin 1,200 mg and piperine 10 mg three times daily; the PBPK scenario modelled 20 mg/day for 7 days.

**Summary of the human data:** P-gp-dependent exposure is raised by piperine (one positive probe); CYP3A effects range from null (n = 8, higher piperine exposure than the positive study) to ~9% (n = 20); a human prodrug-activation precedent (tamoxifen) went in the *decreasing* direction. Dose-response across studies is not monotone — the null study used the *largest* piperine exposure. Chronic dosing may induce rather than inhibit (rat, PMID 22927137). **None of these studies includes a backbone chemotherapy agent.**

### 4.3 Backbone agent by agent

Route and mechanism matter and are stated for each. The standard Ewing-family VDC/IE regimens give vincristine, doxorubicin, cyclophosphamide and ifosfamide intravenously and etoposide intravenously `[VERIFY against the specific protocol; oral-etoposide schedules exist]`. Intestinal CYP3A/P-gp inhibition mainly changes **oral** drugs' first pass; for IV drugs only hepatic/renal/biliary handling is available to a systemic inhibitor, which at supplement exposure is the unresolved question.

#### Ifosfamide — prodrug: an **activation** question *and* a toxicity-pathway question
- **Enzymes.** Activation (4-hydroxylation) by CYP3A4/3A5 (R-enantiomer preferred) and CYP2B6 (S-enantiomer preferred); deactivation/N-dechloroethylation (releasing neurotoxic/nephrotoxic chloroacetaldehyde) by CYP3A4 (~70% of liver-microsomal N-dechloroethylation; range 40–90%) and CYP2B6 (10–70%) (PMIDs 10534317, 10692561); CYP3A5 genotype modifies N-dechloroethylation (PMID 15821045); CYP3A5 and CYP2C19 were also the most efficient hydroxylators in a 2015 panel (PMID 25934575). **Established** (primary biochemistry), in vitro.
- **Human modulation data (the closest thing to a ceiling on what CYP3A inhibition does).** In a randomized two-way crossover of 16 patients receiving ifosfamide 3 g/m²/24 h, **ketoconazole** (potent CYP3A4 inhibitor) did **not** change dechloroethylated-metabolite fraction/exposure and **reduced** both the fraction metabolized to and the exposure to **4-hydroxyifosfamide**; **rifampin** (inducer) raised ifosfamide clearance ~102% and shifted metabolism toward dechloroethylation (PMID 11503007; entail-triage 0.93, read manually). So: **strong inhibition reduced activation without reducing the dechloroethylation pathway** — the direction is *less active drug*, not the intuitive "more toxic" — and the authors conclude no benefit from either modulation.
- **Moderate inhibition:** aprepitant (moderate CYP3A4 inhibitor) with ifosfamide + doxorubicin in a randomized trial of 108 sarcoma patients (PK in 10): **no significant change** in ifosfamide Cmax, AUC or clearance (PMID 30607545); a 2022 systematic review found a non-significant positive trend between aprepitant and ifosfamide neurotoxicity (PMID 35635561).
- **Piperine/curcumin-specific:** none found in humans. In-vitro, piperine is a CYP3A-selective inhibitor (PMID 18480186) and so would act on the CYP3A limb of activation *and* of N-dechloroethylation; the **curcuminoid extract** additionally inhibited CYP2C19 (IC50 ~0.99–25 µM range overall; Ki 7.8 µM for 2C19) and CYP2B6 in microsomes (PMID 18480186) — a distinct concern from piperine's. **Tier: Preclinical-Cell for piperine/curcuminoid enzymology; Clinical-Trial for the ketoconazole/aprepitant bounds.** Whether supplement-level exposure reaches the relevant hepatic concentration is unestablished; the 8-volunteer null (PMID 22725836) argues it may not at CYP3A.

#### Cyclophosphamide — prodrug: an **activation** question (CYP2B6-dominant)
- **Enzymes.** 4-hydroxylation to the active mustard is CYP2B6-principal in humans (stated in PMID 33992954; primary hydroxylation-kinetics paper not separately retrieved → `[VERIFY primary]`); N-dechloroethylation is ≥ 95% CYP3A4 for cyclophosphamide (PMID 10692561). **Established** in vitro.
- **Inhibitor precedent.** Voriconazole inhibits CYP2B6; in mice it reduced active-metabolite formation and suppressed cyclophosphamide leukopenia/alopecia by ~50% with *higher* parent concentrations; pharmacovigilance disproportionality analyses (JADER, FAERS) showed reduced reporting of neutropenia, haemorrhagic cystitis and alopecia with azoles (PMID 33992954) — hypothesis-generating, not a clinical trial. **Preclinical-Animal + pharmacovigilance.**
- **Piperine/curcumin-specific:** piperine is a *selective* CYP3A inhibitor (other CYPs IC50 > 29 µM; PMID 18480186), so a direct piperine effect on CYP2B6 activation is **not supported in vitro**; the curcuminoid extract's CYP2B6 inhibition is the in-vitro concern. No human data. A 2026 narrative review notes that cyclophosphamide interactions depend on CYP-mediated activation but that many reported supplement interactions "remain theoretical" (PMID 43047311, abstract-level → `[VERIFY]`).

#### Vincristine — substrate: a **clearance and exposure** question, strongly genotype-dependent
- **Enzymes/transporters.** Metabolized by CYP3A4 and **CYP3A5 (9–14× higher intrinsic clearance for CYP3A5 than 3A4)** to the M1 metabolite (PMID 16679390); P-gp substrate (MDR1 polymorphisms associated with PK variation, PMID 15371983). **Established**.
- **Human inhibitor/inducer data.** CYP-inducing antiepileptics (carbamazepine/phenytoin) **raised vincristine clearance 63%** (n = 15; PMID 10613614). Azole inhibitors: retrospective fluconazole association with 4.5× odds of neuropathy, not significant (n = 31; PMID 22304011); case reports (posaconazole PMID 19346885; itraconazole PMID 16012330). **NEW since June 2026 (§10):** paediatric PBPK models predict vincristine AUC ratios in **CYP3A5 poor metabolizers of 2.0–2.3× (isavuconazole), 5.0–5.2× (posaconazole) and 1.4–1.5× (voriconazole), but only 1.05–1.38× in CYP3A5 extensive metabolizers** (PMID 42484904, AAC, 2026-09-02); a second PBPK/in-vitro study found posaconazole inhibits CYP3A4/3A5 (Ki 1.6/1.4 µM) and P-gp (IC50 7.7 µM) and predicted > 2× AUC (PMID 43006227, 2026-11-10). These are **models in children with potent azoles**, not data on a dietary compound.
- **Piperine/curcumin-specific:** no human study found. A *computational* paper designs piperine-inspired P-gp inhibitors for vincristine resistance (PMID 32633857) — it is about analogues in silico, not an interaction study. Piperine's CYP3A4 > CYP3A5 selectivity implies, mechanistically, that the effect on vincristine would depend on CYP3A5 genotype `Theoretical`. **Tier: Mechanistic/Theoretical for the supplement; Established for the enzymology; Clinical-Trial/model for azoles.**

#### Etoposide — substrate: **clearance and exposure**; route is decisive
- **Enzymes/transporters.** 3'-demethylation mainly CYP3A4 (PMID 9732391); catechol formation by CYP3A4 (Km 78 µM) and CYP3A5 (Km 14 µM; likely relevant at therapeutic free concentrations; PMID 15319341); P-gp substrate. **Established**.
- **Human data.** Ketoconazole raised **oral** etoposide AUC by a **median 20%** (n = 32; PMID 17308893); aprepitant did **not** change IV-era etoposide exposure (geometric-mean AUC ratio 1.03, 90% CI 0.96–1.10; n = 12 testicular-cancer patients; PMID 37867292); cyclosporine (P-gp/CYP3A) cut etoposide clearance 71% in children, offset by an empiric 40% dose reduction (n = 38; PMID 11986955).
- **Curcumin/piperine-analogue data (rodent only).** Oral **curcumin** raised *oral* etoposide bioavailability in rats (2 and 8 mg/kg) and had **no effect on IV etoposide** (PMID 21506134); oral **quercetin** raised oral etoposide AUC by 43–53% in rats and not IV (PMID 19414395); a **piperine analogue** (PA-1, *not piperine*) gave **2.32×** oral-etoposide bioavailability in mice, mechanistically via P-gp efflux inhibition and CYP3A4-type disposition in gut-sac/in-situ perfusion/microsomal assays (PMID 21333639). **Three limits travel with the PA-1 result:** it is an analogue, it is rodent, and it concerns **oral** etoposide whose intestinal first pass drives the effect — the rat curcumin and quercetin studies show the effect vanishes after IV dosing. **Tier: Preclinical-Animal; not transferable to IV etoposide by these data.**
- No human piperine/curcumin–etoposide study found.

#### Doxorubicin — substrate: **clearance and tissue-distribution** question; ROS axis is separate
- **Transporters/enzymes.** P-gp substrate; hepatic metabolism via aldo-keto/carbonyl reductases (CBR1) with minor CYP3A involvement; **Established**. (Primary CBR1 source not retrieved this run → `[VERIFY]`.)
- **What potent P-gp inhibition does in humans (class-level ceiling).** Valspodar (PSC-833) cut doxorubicin clearance from 49.0 to 24.3 L/h/m² (n = 31, phase I, PMID 11223552) and in a phase III with VAD required dose reductions of vincristine and doxorubicin, with grade ≥ 3 toxicity 89% vs 58% and no outcome benefit (PMID 16419071). That is a *potent, pharmaceutical-grade* inhibitor at high serum concentration — not a dietary exposure.
- **Piperine-specific (rodent, injected).** Intraperitoneal piperine pretreatment left plasma doxorubicin unchanged but **raised doxorubicin tissue-to-plasma partitioning in liver and kidney** in mice (PMID 29414892). A retrospective cohort of 171 AC-treated patients found no excess doxorubicin toxicity with moderate/strong CYP3A4 inhibitors (n = 15) but more dose reductions with CYP2D6 inhibitors (PMID 38196322). No human piperine/curcumin–doxorubicin study found.
- **Separate axis:** doxorubicin's mechanism includes ROS generation; antioxidant supplement concerns (not CYP/P-gp) are addressed under ascorbate in §3 and by the V2 antioxidant specialist.

### 4.4 Synthesis, with the direction of the uncertainty stated

| Backbone agent | Role of inhibition | Best human anchor | Piperine/curcumin human data | Net |
|---|---|---|---|---|
| Ifosfamide | Activation **and** toxic-metabolite pathway (CYP3A4/5, 2B6) | Ketoconazole ↓4-OH-ifosfamide, no change in dechloroethylation (11503007); aprepitant no PK change (30607545) | None found | Direction of *activation* effect = decrease if CYP3A inhibition is strong; magnitude at supplement exposure unestablished |
| Cyclophosphamide | Activation (CYP2B6-dominant) | Azole/CYP2B6 mouse + pharmacovigilance (33992954) | None found; piperine in vitro CYP3A-selective, curcuminoid extract inhibits 2B6/2C19 | Piperine → weak direct reason to expect an activation effect; curcuminoids → in-vitro reason, no human data |
| Vincristine | Clearance (CYP3A5 ≫ 3A4; P-gp) | Inducers ↑ clearance 63% (10613614); azole PBPK, CYP3A5-genotype dependent (42484904) | None found | Genotype-dependent; piperine CYP3A4>3A5 selectivity makes this a testable hypothesis |
| Etoposide | Clearance (CYP3A4/5; P-gp), **route-dependent** | Ketoconazole +20% oral AUC (17308893); aprepitant null (37867292) | None in humans; rodent oral-only effects | **IV-route use removes the intestinal component that explains the rodent effects** |
| Doxorubicin | Clearance + tissue distribution (P-gp) | Valspodar halves clearance (11223552) | None found; mouse IP piperine ↑ liver/kidney Kp (29414892) | Tissue-distribution, not plasma, is where a piperine signal appeared |

**What this section can and cannot say.** It can say: piperine inhibits CYP3A4/P-gp in vitro at µM concentrations; human probe studies are mixed; potent inhibitors measurably change vincristine, etoposide, ifosfamide and doxorubicin exposure; and the route and CYP3A5/CYP2B6 genotype matter. It **cannot** say how large any supplement-level effect on these agents is, and it **does not** apply any of this to any person's regimen.

> A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist — documented interactions are with ifosfamide, cyclophosphamide, vincristine, etoposide and doxorubicin as set out above.

---

## 5. Assay-floor and detection-limit register

| Compound | Floor / issue | Consequence |
|---|---|---|
| Curcumin | LOD 50 ng/mL (≈ 136 nM) in Vareed 2008 (PMID 18559556) vs 2 nM-class LC-MS/MS in 2025 (PMID 40487425) | Older "below LOD" results (incl. Shoba's control arm) mean "< ~100 nM", not "zero" — the 2000% denominator is uninformative in both directions |
| Thymoquinone | Reliable range 5–10 µg/mL ≈ **30–61 µM** (PMID 38003621); n = 2 | A non-detect excludes only > ~30 µM; **cannot** exclude exposure in the 1–10 µM cell-active window. The June file's "no confirmed exposure at all" is correct but should read "assay cannot see the relevant range" |
| Apigenin | LOD 2.3 nmol/L (PMID 16407641) | Adequate; Cmax 127 nmol/L is ~55× the LOD |
| Quercetin | Free aglycone "not detected" (floor not stated in abstract; PMID 11361045) | Do not read as zero |
| Berberine | Method LLOQ 0.02 ng/mL (PMID 17531424) | Quantifiable at very low levels, but an LOQ is not a result |

---

## 6. What metabolites do to the mechanism claim

Cell-line V1 mechanism claims (BRD4 binding, ERK dampening, CDK4 suppression, HDAC inhibition) are almost always generated with the **parent** compound. Humans circulate mostly **conjugates and microbial catabolites**:

- **Curcumin:** glucuronide and sulfate conjugates in all subjects while free curcumin was detectable in 1 of 12 (PMID 18559556); with the phospholipid formulation "only phase-2 metabolites could be detected" and the major curcuminoid became demethoxycurcumin, not curcumin (PMID 21413691). The 2025 authors state bioavailability claims "should be based on unconjugated curcumin and not on its poorly membrane permeable conjugates" (PMID 40487425).
- **Quercetin:** only glucuronides in plasma (PMID 11361045). Whether the conjugates retain Met/Akt-inhibitory activity is not tested in the cited cell studies.
- **EGCG:** methylated and ring-fission metabolites; 4'-O-methyl-EGC exceeded EGC in urine and plasma (PMID 12376503) — the "BRD4-binding" claim for EGCG could not be traced to a primary source in PubMed (query in §13) and so is `[no direct citation]`.
- **Resveratrol:** monoglucuronides and sulfate are 3–8× higher than parent (PMID 17548692).
- **Sulforaphane:** conjugated through the mercapturic-acid pathway; plasma/urinary metabolites are the PK readout (PMIDs 21372038, 25522265). Whether SFN-NAC/SFN-Cys retain HDAC inhibition is rarely tested.
- **Possible reactivation:** gut microbial β-glucuronidase can regenerate aglycones from biliary glucuronides and sustain systemic re-exposure (shown for a mycotoxin, PMID 43120693 — **mechanism precedent only; not shown for any V1 compound** → Mechanistic/Theoretical).

Net: "conjugate present" is not "mechanism absent", and "parent absent" is not "no biology" — but the burden of proof sits with whoever claims the conjugate acts at the cited target. **Tier: Mechanistic.**

---

## 7. Per-compound absorption, first-pass and tissue distribution (schema fields)

| Compound | Fat/water; meal timing | First-pass | Known PK-enhancing combination (real effect size) | Distribution to mesenchymal tumour |
|---|---|---|---|---|
| Curcumin ± piperine | Lipophilic; fat co-ingestion assumed necessary `[no direct citation in this run]` | Extensive conjugation; free < 2 nM typical (40487425) | Piperine: unreliable (§2). Phospholipid complex ~29× total curcuminoids, mostly metabolites (21413691). | **None found** in any sarcoma |
| EGCG | Water-soluble; fasting raises exposure (43027674); dairy casein binding `[VERIFY]` | Moderate; conjugated/methylated forms | None with robust human data found | **None found** |
| Quercetin | Glycoside vs aglycone differ in route | Very extensive; glucuronides only (11361045) | Bromelain: no human PK found | **None found** |
| Sulforaphane/glucoraphanin | Absorbed efficiently once formed; **conversion** is the variable: 70% vs 5% (21372038), 37% vs 3.4% (18950181) | Mercapturic-acid pathway | Myrosinase-active preparation is the "enhancer" | **None found in tumour**; rodent multi-tissue data not re-retrieved |
| Fisetin | Not established | Not established | None | **None found** |
| Apigenin/luteolin | Plasma peak ~7 h after bolus; urinary recovery 0.22% of dose (16407641) | Extensive | None | **None found** |
| Genistein | Isoflavone PK curvilinear in dose (12672914) | Conjugation | None | **None found** |
| Berberine | Not re-verified | "~1%" `[VERIFY]` | None | **None found** |
| Thymoquinone | Lipophilic; oil vehicle | Unknown | None | **None found** |
| Resveratrol | Rapid absorption/clearance (17548692) | Extensive | Piperine: no significant effect (32868637) | **None found** |
| Omega-3 | Needs fat; TG forms ≥ EE (20638827) | Minimal vs polyphenols | Re-esterified TG 124% vs fish oil | Membrane incorporation systemic; **tumour incorporation not shown** |
| Ascorbate | Water-soluble; saturable absorption; renal excretion | n/a | Liposomal +21–27% (39237620) | Leukocytes concentrate ascorbate ≥ 14× plasma (8623000); **tumour: none found** |

---

## 8. Chemo-interaction screening lines (`sarcoma-chemo-interactions`)

Format per skill. "Sources checked" = PubMed queries run this session (§13) unless stated; DrugBank/PubChem/FDA labels/NCCN were **not** searched, so a "none found" is never "no interaction".

- **Piperine** — CYP3A4: **inhibitor, in vitro Ki 5–77 µM, mechanism-based; human probe data mixed** (12130727, 18480186, 31748224, 22725836, 24398010) | P-gp: **inhibitor** (12130727; human fexofenadine +68%, 27981349) | CYP2B6: not a selective inhibitor in vitro (18480186) | ROS-axis: n/a | Other: chronic dosing may induce P-gp via PXR (rat, 22927137); no human data with any backbone agent | Citation: above.
- **Curcumin / curcuminoids** — CYP3A4 Ki 11 µM; CYP2B6, CYP2C9, CYP2C19, UGT, SULT inhibited in vitro (18480186); P-gp inhibitor in cells (21506134, MCF-7/ADR) | Human: no meaningful change in midazolam/flurbiprofen/paracetamol (22725836); endoxifen AUC −7.7% (−12.4% with piperine) in patients (30909366) | ROS-axis: not assessed here | Other: rodent oral-etoposide ↑ only (21506134) | Antiplatelet/bleeding axis: not screened.
- **EGCG** — screened only for PK/safety: fasting increases systemic exposure; hepatotoxicity signal is idiosyncratic in humans and associated with HLA-B*35:01, not established as dose- or fasting-caused (43027674, abstract-level `[VERIFY]`) | CYP3A4/P-gp/Topo II: **not screened this run — out of scope for this output**.
- **Quercetin** — P-gp/CYP3A inhibitor in rats: oral etoposide AUC +43–53% (19414395); IV-route quercetin at high dose caused nephrotoxicity in a phase I (9816216) | CYP2B6/ROS: not screened.
- **Sulforaphane** — CYP/P-gp: **none found in sources checked** (PubMed queries named in §13; no query targeted CYP modulation) → *not screened for CYP*; a 2026 in-vitro/in-vivo study reports sulforaphane inhibits pregnane X receptor (42939709, title-level) `[VERIFY]` — relevant to CYP3A induction biology.
- **Thymoquinone** — CYP2C8 inhibition in human liver microsomes and increased repaglinide exposure in rats (42555833, **NEW**); CYP3A4/CYP2C9 inhibition in microsomes was carried from the June file without a retrievable primary PMID → `[VERIFY]`. P-gp: June file recorded directly conflicting statements; not resolved.
- **Resveratrol, berberine, fisetin, apigenin/luteolin, genistein, lycopene** — **not screened this run — out of scope for this output** (PK refresh focused on piperine/curcumin interactions); the V1 supplement specialist owns these screens.
- **Ascorbate** — ROS-axis: supplemental antioxidants during chemo should be discouraged on review of randomized trials (18505970); IV-vitamin-C + chemotherapy phase I–II (25848948); oral/liposomal vs IV are different intervention classes.
- **Omega-3** — antiplatelet/bleeding at high intake around surgery: not screened.
- **Vitamin D3, selenium, zinc, β-carotene** — see §3 harm/null signals (VITAL 30415629; SELECT 19066370; ATBC 8127329; CARET 8602180). CYP: not screened.

---

## 9. Citation-integrity audit of the Era-A V1 track (re-verified 2026-12-26 via NCBI E-utilities)

| Identifier carried in v1/v2/v3 files | Cited as | What live PubMed returns | Correct identifier found |
|---|---|---|---|
| 21413822 | Cuomo 2011 J Nat Prod (Meriva ~29×) | **no record** | **21413691** ✔ |
| 11763884 | Cheng 2001 curcumin phase I | Pharm Hist (Lond) — pharmacy postcards | **11712783** ✔ |
| 12086865 | Lee MJ 2002 EGCG PK | Cancer Cell — p53 in vivo | **12376503** ✔ |
| 8693961 | Ferry 1996 quercetin IV phase I | Hinyokika Kiyo — penile tumescence | **9816216** ✔ |
| 12421854 | Ye L 2002 sulforaphane (J Nutr, "~80%") | J Nutr — honey and rats | **11750273** (Clin Chim Acta; the "~80%" figure **not** confirmed) |
| 21593198 | Clarke 2011 sulforaphane plasma | Circ Arrhythm Electrophysiol — ECG | **21816223** (Pharmacol Res) / 21928849 |
| 18539765 | Vermeulen 2008 SFN cooked vs raw | Am J Hosp Palliat Care — palliative-care financing | **18950181** ✔ |
| 27917113 | Tan HL 2016 berberine ~1% | Front Integr Neurosci — neuroscience commentary | not found; berberine "~1%" `[VERIFY]` |
| 20674321 | Dyerberg 2010 omega-3 TG vs EE | Curr Opin Immunol — Candida IL-17 | **20638827** ✔ (Prostaglandins Leukot Essent Fatty Acids) |
| 18612170 | Lawenda 2008 antioxidants & chemo | J Exp Bot — cotyledon organogenesis | **18505970** ✔ (JNCI) |
| 10571244 | Cyclophosphamide/ifosfamide baseline pharmacology | Biochem Pharmacol — brazilin & GLUT4 | not recovered; replaced by 10692561, 10534317 |
| 12363453 | Anuchapreeda curcumin P-gp inhibitor | J Control Release — paclitaxel PLGA nanoparticles | not recovered; replaced by 21506134, 18480186 |

Identifiers that **did** verify: 9619120 (Shoba), 15113710 (Manach 2004 *Polyphenols: food sources and bioavailability*), 18397984 (berberine in T2D RCT — a clinical, not a PK, paper), 25848948 (Hoffer 2015), 30415629 (VITAL), 19066370 (SELECT), 12130727 (Bhardwaj 2002), 16012330 (itraconazole–vincristine case; description matches), 22512082 (curcumin–tamoxifen in rats — the June summary described it as an etoposide/tamoxifen study; it is a tamoxifen study).

**Recommended follow-up (for the V1 lead / orchestrator; I have not edited those files):** the defective identifiers also appear in `protocol-v1/v3/v4.md`, `v1-summary.md`, `v1-summary-v2.md`, `v1-summary-v3.md`, `supplement-protocol*.md` and `v2/`, `v3/`. Era-A artifacts are preserved, not rewritten, but a dated correction record (as done for ADR-0025) is warranted. A listing of exact files per identifier was generated by grep and can be re-run.

---

## 10. New since 2026-06-14 vs unchanged

**Definition.** *NEW* = published (PubMed sort date) on or after 2026-06-14. *NEWLY ADDED* = published earlier but absent from the June files. *UNCHANGED* = no new evidence found by the queries named in §13. A "no change" verdict means **my PubMed queries with `--mindate 2026/06/14` returned no relevant primary study** — not that none exists.

| Compound / topic | Status | What changed |
|---|---|---|
| **Piperine → drug interactions (human)** | **NEW** (narrative) + **NEWLY ADDED** (primary) | NEW: Front Nutr perspective of 22 human PK studies, 2026-10-16 (42964084); NEW: Front Pharmacol drug–supplement oncology framework, 2026-11-03 (43047311). NEWLY ADDED primary human studies absent in June: 22725836 (null CYP3A/2C9/UGT probes), 24398010, 27981349, 27670974, 30909366 — and the withdrawn-review hazard (38910277). **No new primary human piperine–chemotherapy study found.** |
| **Curcumin ± piperine PK** | NEWLY ADDED + **NEW** | NEWLY ADDED: 40487425 (piperine no benefit; free < 2 nM), 38099182, 18559556, 21413691 (correct PMID). NEW: critical review "The curcumin paradox" 2026-12-12 (43180157: unconjugated plasma concentrations "generally low"; many mechanisms studied at nominal µM, "considerably higher than" human plasma). The Shoba caveat itself is **unchanged**; its "reproduced" clause is qualified (§2). |
| **Vincristine–CYP3A/P-gp** | **NEW** | PBPK vincristine + isavuconazole/posaconazole/voriconazole in children, CYP3A5-stratified (42484904, 2026-09-02); BJCP mechanistic PBPK (43006227, 2026-11-10). Raises the weight of *genotype dependence*; **no dietary compound studied**. |
| **Thymoquinone** | **NEW** | Qualitative human urinary TQ/TQ-H₂ detection after repeated oil intake, n = 4 (42744850, 2026-09-15; NCT07450807 registered retrospectively 2026-03-04); TQ inhibits CYP2C8 in HLM and raises repaglinide exposure in rats (42555833, 2026-08-14). Serum PK still unquantified. |
| **EGCG** | **NEW** | Fasting-state exposure/hepatotoxicity appraisal (43027674, 2026-10-22); n = 14 pilot of EGCG + vitamin C in frail cancer survivors, 12 weeks, predominantly grade-1 AEs, one grade-3 (43050827, 2026-11-18; feasibility only); PK-barrier review (43176753, 2026-11-26). No new human Cmax data. |
| **Fisetin** | **NEW** | Clinical-translation review: 34 registered trials, 4 completed with results, evidence "limited and heterogeneous" (42796982, 2026-09-14); DYRK1B enzyme inhibitor IC50 1.2 µM (43005627, 2026-11-05). No human PK retrieved. |
| **Quercetin** | **NEW** (review only) | PK review of six flavonoids (43236548, 2026-12-23). No new primary human PK. |
| **Sulforaphane/glucoraphanin** | **UNCHANGED** (primary) | Only reviews and a short exercise-biomarker crossover (42654196) with no PK in the retrieved abstract. The correct PMIDs (21372038, 18950181, 21816223, 25522265) are *newly added* — not new evidence. |
| **Resveratrol, genistein, apigenin/luteolin, berberine, lycopene** | **UNCHANGED** | No new relevant primary PK found by the `--mindate` queries; resveratrol/apigenin/genistein anchors are NEWLY ADDED from earlier literature. |
| **Omega-3, vitamin D3, selenium, zinc, β-carotene** | **UNCHANGED** | Not searched with `--mindate` for new primary PK beyond the queries in §13; ATBC/CARET/SELECT/VITAL remain the load-bearing harm/null anchors. |
| **Ascorbate** | **UNCHANGED** (evidence) / **REVISED** (numbers) | Liposomal +27%/+21% and the 2025 scoping review (40506693) predate June; the oral-vs-IV gap is revised from 100–150× to ~60–100× because the June 25–30 mM figure could not be re-verified. |
| **Concentration-mismatch conclusion (dietary polyphenols ≪ cell-active)** | **UNCHANGED** | Reinforced, not overturned. |

---

## 11. Forward Hypotheses

**[Forward Hypothesis 1] — CYP3A5 genotype stratifies any piperine–vincristine interaction.** *Statement:* because piperine inhibits CYP3A4 ~5–7× more potently than CYP3A5 (PMIDs 18480186, 36043771), and vincristine is cleared 9–14× more efficiently by CYP3A5 than CYP3A4 (PMID 16679390), a CYP3A4-selective inhibitor should raise vincristine exposure mainly in CYP3A5 *non-expressers* and little in expressers — mirroring the azole PBPK pattern (2–5× vs ~1.1–1.4×; PMID 42484904). *Mechanistic basis:* isoform-selective inhibition × isoform-selective clearance. *Test:* ex-vivo vincristine M1-formation assay in genotyped human liver microsomes (CYP3A5\*1 vs \*3/\*3) with piperine at 1–50 µM; falsified if piperine's inhibition of M1 formation is genotype-independent or absent below ~10 µM. `Theoretical`.

**[Forward Hypothesis 2] — Route-resolved etoposide interaction: the intestinal component is the whole effect.** *Statement:* the rodent enhancement of etoposide exposure by curcumin, quercetin and a piperine analogue is an intestinal first-pass phenomenon and will be absent for IV etoposide (rat IV data already show no effect for curcumin and quercetin, PMIDs 21506134, 19414395). *Test:* a crossover in a PK-tractable preclinical model (or healthy-volunteer microdose with IV and oral etoposide arms) with piperine ± curcumin, readout etoposide AUC by route; falsified if IV AUC rises > the oral-route variability. `Mechanistic`.

**[Forward Hypothesis 3] — Free-curcumin is the wrong exposure variable; a conjugate-reactivation mechanism could rescue some activity without raising plasma free drug.** *Statement:* if tumour or inflamed tissue expresses β-glucuronidase, curcumin/quercetin/EGCG glucuronides (present at 10²-fold higher concentration than parent) could be deconjugated locally. *Basis:* tissue β-glucuronidase and microbial enterohepatic recycling are established for other xenobiotics (PMID 43120693); tumour deconjugation of V1 compounds has not been tested. *Test:* incubate patient-independent sarcoma cell lines (Ewing-proxy and CIC-DUX4 lines) with authentic glucuronide standards ± a β-glucuronidase inhibitor and measure intracellular aglycone and a pharmacodynamic readout; falsified if intracellular aglycone stays below the assay floor. `Theoretical`.

**[Forward Hypothesis 4] — Chronic-dosing induction reverses acute inhibition.** *Statement:* piperine induced intestinal P-gp and lowered oral diltiazem exposure after two weeks in rats via PXR (PMID 22927137), so single-dose probe studies (the human data in §4.2) may overstate inhibition relevant to repeated cycles. *Test:* repeated-dose piperine in a PXR-humanized mouse with serial probe-substrate exposure; falsified if exposure stays elevated throughout. `Preclinical-Animal` basis.

---

## 12. Atypical-case notes and verification of the Shoba block

**Atypical case (golden rule 9).** Every pharmacokinetic statement above is fusion-agnostic. Whether the *mechanism* targets (BRD4, ERK, CDK4) matter for this phenotype depends on the unresolved driver (D1 ≈ D4) and is for the V1 lead and the driver-uncertainty framework (ADR-0008); this file does not adjudicate it. Ewing-family evidence is up-weighted under Era B, but none of the cell-active concentrations in §3 come from a CIC-DUX4 line.

**Shoba verbatim check.** Performed programmatically after writing: the blockquote in §2 was compared to the bullet text of `docs/05-attack-vectors.md` line 72 (bullet marker stripped); result recorded at the end of this file.

---

## 13. What I could not establish, and the search log (ADR-0026)

**Searched (PubMed via `scripts/pubmed_fetch.py`, live 2026-12-26; all abstract-required unless stated).** Piperine × (CYP3A4 | P-gp | cytochrome P450); piperine × (ifosfamide | cyclophosphamide | vincristine | etoposide | doxorubicin); piperine × (human | volunteers) × (pharmacokinetic | interaction); piperine × plasma-concentration terms; curcumin × the same five agents; ifosfamide × (CYP3A4 | CYP2B6 | ketoconazole | aprepitant | itraconazole); cyclophosphamide × (CYP2B6 | azole | 4-hydroxy); vincristine × (CYP3A5 | azole | P-gp); etoposide × (CYP3A4 | P-gp | cyclosporine | ketoconazole); doxorubicin × (P-gp | valspodar | verapamil); compound-specific human-PK queries for EGCG, quercetin, sulforaphane/glucoraphanin, fisetin, apigenin/luteolin, genistein, berberine, thymoquinone/*Nigella*, resveratrol, lycopene, omega-3, ascorbate; cell-concentration queries for the same set; `--mindate 2026/06/14` sweeps for piperine, curcumin, EGCG, thymoquinone, sulforaphane, fisetin, quercetin.

**Not searched:** EMBASE, Web of Science, Scopus, Cochrane, ClinicalTrials.gov/CTIS, DrugBank, PharmGKB, PubChem, FDA/EMA product labels, NCCN, bioRxiv/medRxiv, full-text PMC (all claims are **abstract-sourced** unless stated) — so every number below is `[VERIFY]` against full text before entering a protocol version.

**Could not establish:**
1. **Any human study of piperine or curcumin with ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin.** Not found in the PubMed queries above; sources not searched listed above.
2. **Magnitude of a supplement-level CYP3A/P-gp effect on any backbone agent.** Human probe data are discordant (null vs +68% for P-gp vs ~9% CYP3A).
3. **Free plasma piperine at supplement doses** — one study's 3.77–6.59 µg/mL looks implausibly high for the stated matrix; not resolved.
4. **CIC-DUX4 or any sarcoma tumour-tissue concentration of any compound.** None found.
5. **Primary source for the "EGCG binds BRD4 BD1" and "curcumin disrupts BRD4–chromatin" claims** that V1's mechanism table rests on. PubMed queries (`curcumin[Title] AND (BRD4 OR bromodomain)`; `EGCG/epigallocatechin AND (BRD4 OR bromodomain)`) returned no direct primary paper; the concentration at which the claim holds is therefore unsourced. `[no direct citation; mechanism inferred from the V1 mechanism table in docs/05]`.
6. **Human plasma concentrations** for sulforaphane (µM), purified EGCG (Cmax), genistein, berberine, fisetin, luteolin, lycopene, zinc, selenium, vitamin D (1,25-OH₂D), β-carotene — not extracted or not re-verified.
7. **Cell-line figures for any V1 compound in Ewing, CIC-DUX4 or other round-cell lines.** Not retrieved; every row of §3 is a non-sarcoma line.
8. **Primary source for CYP2B6-dominance of cyclophosphamide 4-hydroxylation and CBR1 dominance of doxorubicin reduction** — stated from review/secondary abstracts.
9. **Whether the oral-etoposide-only rodent signals have any IV counterpart** — IV rat data show none for curcumin and quercetin; piperine itself was never tested with etoposide in the studies found (only the analogue).

**Items carrying `[VERIFY]` in this file:** (a) the V1 files' cell-active ranges for curcumin (5–20 µM), EGCG (10–50 µM), quercetin, sulforaphane plasma 0.5–2 µM, ascorbate pro-oxidant ~1 mM; (b) berberine ~1% bioavailability; (c) Front Nutr 2026 perspective claims (42964084), EGCG fasting review claims (43027674), drug–supplement framework (43047311), curcumin-paradox review (43180157) — abstract-sourced; (d) piperine plasma 3.77–6.59 µg/mL (33628282); (e) vitamin D and selenium circulating concentrations; (f) CYP2B6/CBR1 primaries; (g) thymoquinone CYP3A4/CYP2C9 microsomal values carried from June; (h) IV-etoposide statement for the standard backbone; (i) Cheng 2001 serum values (full text not read); (j) quercetin "achievable through diet" statement in PMID 19244381; (k) all trial-status or regulatory statements: **none were made** — no perishable regulatory fact load-bears in this file, so nothing was date-stamped beyond PubMed publication dates and the 2026-12-26 verification of identifiers.

---

## 14. Tooling record (grounding and research-assist)

| Step | Result |
|---|---|
| **OpenMed grounding** (`--team v1-bioavailability`, models `pharma_detection_superclinical`, `chemical_detection_pubmed`) | **Ran, exit 0.** 31 of 39 entities recognized, all CHEM, confidence 0.90–0.95 (no value < 0.90). The 8 not recognized by this team's chemical-only models — CYP3A4, CYP2B6, CYP3A5, P-glycoprotein, ABCB1, BRD4, CDK4, sarcoma — are genes/proteins/disease, outside that team's models. **Substitution, named:** re-run with `--team v3-synthetic-lethality`; all 7 gene/protein terms recognized (0.935–0.954); "sarcoma" recognized as Cancer at 0.793. Grounding confirms terms are real biomedical entities; it does not verify any claim. |
| **`research_models.py rank --rerank`** | **Ran** (380 candidates incl. duplicates from overlapping pools; exit 0). Top-ranked by reranker: 32633857 (piperine-inspired P-gp inhibitors, computational), 41053306, **21333639** (PA-1/etoposide), 27288758, 21796656 (piperine + docetaxel, mouse xenograft, CYP3A4), **12130727**. Rank 12 (22927137) surfaced the PXR-induction finding I would otherwise have missed. Reading order only. |
| **`research_models.py entail`** | **Ran** on six load-bearing claims against their own abstracts (triage only; every pair then read manually): piperine gives no benefit to unconjugated curcumin (40487425) 0.995; curcuminoid + piperine no midazolam change (22725836) 0.997; ketoconazole lowers 4-OH-ifosfamide (11503007) 0.929; piperine raises fexofenadine exposure (27981349) 0.989; aprepitant no ifosfamide PK change (30607545) 0.656; thymoquinone detectable in serum (38003621) → *contradiction* 0.983 (correct: it was not detected). No entailment score cleared any `[VERIFY]`. |
| **`pubmed_fetch.py`** | Ran; every PMID in this file was returned by NCBI this session or checked by `esummary` (titles/dates compared). The withdrawn-review flag (38910277) surfaced via PubMed publication type. |

---

## 15. Red-team self-challenge (one pass)

1. **Disconfirm.** *Claim at risk:* "piperine is a clinically meaningful CYP3A4/P-gp interaction risk for the backbone." I searched for the opposite: the human data include an 8-subject randomized null at a high piperine exposure (22725836) and a ~9% effect (24398010); aprepitant and ketoconazole studies show moderate/strong CYP3A inhibition produced small-to-moderate changes for ifosfamide/etoposide. The honest conclusion is **"plausible, unmeasured, probably modest for CYP3A at supplement exposure, possibly larger for P-gp substrates"**, which is what §4 says.
2. **Alternative.** The V1 concentration-mismatch could be the wrong frame if gut-luminal exposure, conjugate reactivation, or chronic adaptation drive biology (Forward Hypotheses 3–4; June Forward Hypotheses 1–2 stand). Absence of plasma exposure ≠ absence of effect — I say so.
3. **Flip test.** If the 2025 iScience result were wrong (piperine *does* raise free curcumin), would the interaction conclusion change? No — the interaction rests on enzyme/transporter inhibition, which is independent of curcumin PK; but the "PK benefit and interaction risk are inseparable" sentence in the June file is *weakened*: if piperine adds no curcumin benefit, there is no benefit to trade against the interaction.
4. **Steer audit.** The parent called the piperine interaction "the priority" and "non-negotiable." I tried not to inflate it: I reported the null study, reported that no backbone-agent human study exists, and reported that the closest human prodrug precedent (tamoxifen) went in the *decreasing-active-metabolite* direction without demonstrated CYP3A inhibition. I also declined to cite a withdrawn review that would have made the case look stronger.
5. **Largest residual risk.** All numbers are abstract-sourced; several rows carry ratios computed from a single study's Cmax. Full-text verification is required before any promotion.

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a testing or treatment recommendation. No individual's regimen was assessed.*

---

## Appendix — verification record (written 2026-12-26 after the file was saved)

- **Shoba verbatim check:** the blockquote in §2 was compared programmatically with `docs/05-attack-vectors.md` line 72 (leading "- " stripped): **identical, character for character** (True/True).
- **Forbidden-construct scan:** no Era-A "taking"-label construct and no dose column; trial doses appear only in the prose paragraph in §4.2 and in rodent/PK result cells.
- **Spot re-verification of four specifics** against live PubMed abstracts: 8623000 (leukocyte ≥14× plasma ✔), 41426786 (Cmax 10.94 vs 663.60 ng/mL ✔; 10% vs 1% piperine arms, n = 4–5, sponsor-affiliated), 43050827 (n = 14 randomized; intervention 23 Grade 1, 2 Grade 2, 1 Grade 3 ✔), 42744850 (n = 4 treated; NCT07450807 retrospectively registered 2026-03-04 ✔).
- **Pre-output audit** (`sarcoma-pre-output-check`) was run after the first save, not before; the two gaps it exposed (per-entry mechanism/CIC-DUX4 fields; doses in tables) were fixed in place.
