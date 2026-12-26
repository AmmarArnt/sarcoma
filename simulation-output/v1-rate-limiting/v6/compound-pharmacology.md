# V1 Rate Limiting — Compound Pharmacology (run N = 6, refresh, 2026-12-26)

**Role:** V1 Supplement Specialist · **Era B** (written against `CASE-BASELINE.md`; driver unresolved, D1 0.311 ≈ D4 0.306).
**Supersedes nothing.** `v3/supplement-protocol.md` stays as the Era-A record; this file *replaces its function* and deliberately
drops its form (see §0).

> **Research simulation / hypothesis generation only. Not medical advice. Not a protocol.** This is *published pharmacology at
> disease level*. It contains no dose for any individual, no assessment of anyone's concurrent regimen, no start/stop/delay/
> substitute/sequence instruction, and no timing tied to anyone's treatment window (`SCOPE.md` boundaries 1–5). Where a trial
> dose appears it is in prose, as *what that trial administered*, with its citation.

**Summary.** Evidence-and-pharmacology refresh of V1's compound track (curcumin ± piperine, ascorbate oral/liposomal vs IV,
thymoquinone, vitamin D3, selenium, zinc, EGCG, quercetin, sulforaphane, fisetin, apigenin/luteolin, genistein, berberine,
β-carotene, omega-3) against the VDC/IE backbone, last run 2026-06-14. **Excludes:** food-level intake and absorption-enhancement
PK (other V1 specialists), any V1 efficacy dosing, and any clinical/experimental-track ranking (V1 lead's).

**Confidence: medium for the pharmacology, low for any efficacy claim.** The CYP3A4/P-gp *mechanisms* are replicated and the
class-benchmark human data (ketoconazole/rifampin–ifosfamide, n=16) are real; but **no human study of any compound here with
ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin exists in what I retrieved**, and **no compound has CIC-DUX4
or round-cell-sarcoma efficacy data in humans**.

**Headline: for most compounds the honest result is "no change since June."** What is genuinely new is (i) a set of
**citation-integrity corrections to the Era-A v3 files** (§1), (ii) the human piperine PK evidence now being *verified* rather than
`[VERIFY]`, with the induction side of the picture added, (iii) five 2026 clinical results (SOLARIS, SELECT long-term, NCT03508726
results, selenium-toxicity meta-analysis, a thymoquinone bleeding case) and (iv) two live-registry status changes.

---

## 0. What this file is not (and what was removed on purpose)

`protocol-v5.md` §0 rows 2–4 record that v4's "Patient's Actual Self-Administered Regimen — Assessment" and its
"NAD+ precursors — DO NOT add during active chemo" row were **removed as out of scope**. I have **not** reintroduced either
construction. The v3 supplement file was organised around "the patient's self-administered compounds" and an "imminent
high-dose ifosfamide" flag; **that framing is not carried forward**, and no compound below is labelled helping, neutral or
harmful *for a person*. The pharmacology those v3 sections contained is carried forward at disease level where it survived
verification (§3–§4), and the parts that did not survive are listed in §1.

Every entry ends with the required sentence: a question about a regimen someone is actually taking belongs with their treating
oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing and authority to act.

---

## 1. Citation-integrity findings in the Era-A v3 files (act on these; I did not edit those files)

I resolved every PMID the v3 supplement file and v3 summary relied on by direct UID lookup against NCBI E-utilities on
2026-12-26. **Nine PMIDs resolve to unrelated papers.** Golden rule 1 in practice: these are *real* PMIDs attached to the *wrong*
paper, which is the harder failure to spot.

| v3 cited | v3 intended paper | What that PMID actually is | Correct PMID found this session |
|---|---|---|---|
| 18612170 | Lawenda 2008, antioxidants during chemo/RT | "Cotyledon organogenesis" (*J Exp Bot*) | **18505970** (*JNCI* 2008) ✓ |
| 10571244 | Roy, CYP3A4/2B6 N-dechloroethylation (stated 1999) | brazilin & GLUT4 in adipocytes | **10692561** (*Biochem Pharmacol* **2000**) ✓ |
| 11763884 | Cheng 2001, phase I curcumin | pharmacy postcards in Britain | **not found** in two queries — cite as `[VERIFY]`, no PMID |
| 8693961 | Ferry 1996, phase I quercetin | nocturnal penile tumescence | **9816216** (*Clin Cancer Res* 1996) ✓ |
| 12363453 | Anuchapreeda 2002, curcumin P-gp | paclitaxel-PLGA nanoparticles | nearest verified: **15476675** (*Biochem Pharmacol* 2004, curcumin I/II/III modulate P-gp) — not the same paper; cite by its own title only |
| 17689184 | Appiah-Opong 2007, "curcumin Topo II" | arsenate removal by zero-valent iron | **17433521** (*Toxicology* 2007) — **and its content is recombinant CYP inhibition by curcumin, not Topo II**. The v3 Topo-II attribution is therefore **unsourced** |
| 18539765 | Vermeulen 2008, sulforaphane cooked vs raw | palliative-care programme | **18950181** (*J Agric Food Chem* 2008) ✓ |
| 20674321 | Dyerberg 2010, n-3 formulations | IL-17 / Candida immunity | **20638827** (*PLEFA* 2010) ✓ |
| 21593198 | Clarke 2011, sulforaphane/erucin | ECG Tpeak-to-tend | **21816223** (*Pharmacol Res* 2011) ✓ |

Also: v3's Cuomo 2011 PMID 21413822 did not return a record; the paper is **21413691** (*J Nat Prod*). **v3's "Kasi PD et al.
oral curcumin activates hepatic CYP3A4 ex vivo" could not be sourced** (searched PubMed for human curcumin × CYP3A/midazolam/
ex vivo; no matching primary study retrieved) — **treat that claim as unsupported, not as an open contradiction.** v3's
"~4.9 µM serum curcuminoid in the Shoba piperine arm" is **not in the Shoba abstract** (9619120) and conflicts with my recollection
of the order of magnitude; I did not re-derive it — `[VERIFY]` before anyone reuses it.

**Verified correct as cited in v3:** 12130727 (Bhardwaj), 16012330 (itraconazole–vincristine case), 18397984 (berberine),
19066370 (SELECT), 22985909 (vit D–CYP3A4), 21506134 and 22512082 (curcumin–etoposide/tamoxifen, rat), 25848948 (Hoffer),
28349493 (Mousa), 30415629 (VITAL), 28346326 (CIC cohort), 15113710 (Manach), 24477002 (Sayin; note an earlier internal
recollection of a different number was wrong), 9619120 (Shoba).

**Withdrawn record — do not cite as support.** PMID **38910277** ("WITHDRAWN: Pharmacokinetic Drug Interactions of Piperine: A
Review of Pre-clinical and Clinical Studies", *Curr Drug Metab* 2024; PubMed publication type "Retracted Publication", abstract
is the withdrawal notice) — flagged by the V1 lead and **re-verified by me by UID lookup 2026-12-26**. It is the most obvious
review on this exact topic, which is why this file builds the piperine interaction case **from primary studies only**.

**Research-assist caution (a real miss, recorded):** `entail` returned *entailment* for "antioxidant supplement use during
chemotherapy was associated with a **statistically significant** increase in recurrence" against the SWOG S0221 abstract. The
abstract reports adjHR 1.41, 95% CI 0.98–2.04, **P = .06** — *not* significant. I rewrote the claim accordingly (§5). Scores are
reading-order only.

---

## 2. New since 2026-06-14 vs unchanged

| Compound | Status | What changed (or "nothing") |
|---|---|---|
| **Piperine** | **NEW (evidence quality)** | June's human fexofenadine "+68%" was `[VERIFY]`; **now verified** (PMID 27981349: AUC 3403.7→5724.7 ng·h/mL, ×1.68, n=12, piperine 20 mg/day × 10 d). Added **human CYP3A4-substrate** data (carbamazepine AUC +47.9%, PMID 27776366) and the **opposing PXR-induction** mechanism (23707768, cell/mouse). 2026 *Front Nutr* perspective (42964084) on piperine's label risk. Withdrawn-review trap noted (§1). |
| **Curcumin** | **NEW** | Three trials with chemo co-administration located: pediatric-ALL **vincristine** RCT (40000988, n=141), **docetaxel** futility (39286738), nano-curcumin vs **doxorubicin** cardiotoxicity (39223927). PBPK (33733472). Turmeric/piperine DILI cases 2025–2026. v3 CYP3A4-"activation" claim **unsourced** (§1). |
| **Ascorbate** | **NEW** | `NCT03508726` (preop IV ascorbate + RT, soft-tissue sarcoma) **COMPLETED, results posted** (last update 2026-06-18, four days after the baseline). Gemcitabine–ascorbate sarcoma trials mostly closed. IV ascorbic acid label confirmed **scurvy-only** (FDA label effective 2026-11-17). 2026 murine sarcoma-180 antagonism study. |
| **Thymoquinone** | **NEW** | 2026: possible-ADR **bleeding case** with *N. sativa* oil during FOLFOX + DAPT (42682876); CYP2C8 inhibition (42555833); human urinary TQ detection pilot (42744850). Primary CYP microsome paper now located (29989011). |
| **Vitamin D3** | **NEW** | **SOLARIS** (JAMA 2026, n=455, mCRC): high-dose vs standard D3 added to chemo — **null** (42545685). UKB re-analysis (43014140). In-vitro bone-tumour D3 paper (42598195). |
| **Selenium** | **NEW** | **SELECT long-term follow-up 2026** (42581651) signals; selenium-toxicity meta-analysis (42909097); **2026 Ewing DepMap finding of selenium-metabolism/GPX4 dependency** (42865994) — cuts the other way from any "supplement" reading (§4.6, FH-1). |
| **β-carotene** | UNCHANGED | ATBC/CARET verified (8127329, 8602180); nothing new that changes them. |
| **Omega-3** | UNCHANGED (+1 SR) | PIFA literature unchanged; 2026 SR (42588106) finds heterogeneous/small trials. |
| **EGCG** | UNCHANGED | EFSA 2018 + Minnesota trial ALT signal re-verified; no new interaction trial retrieved. |
| **Zinc, quercetin, sulforaphane, fisetin, apigenin/luteolin, genistein, berberine** | **UNCHANGED** | No new human interaction or sarcoma-efficacy study retrieved. Fisetin trial *statuses* moved (below). |

---

## 3. The VDC/IE pharmacology baseline (Established — general oncology pharmacology, not CIC-specific)

**Ifosfamide / cyclophosphamide are prodrugs with two CYP branches.** 4-Hydroxylation → 4-hydroxy-metabolite →
mustard (active). N-dechloroethylation → inactive, neurotoxic chloroacetaldehyde. Roy et al. (PMID **10692561**, human liver
microsomes + recombinant P450): CYP3A4 catalysed **≥95%** of cyclophosphamide and **~70% (range 40–90%)** of ifosfamide
N-dechloroethylation, with **CYP2B6** supplying the balance for ifosfamide (10–70% depending on hepatic CYP2B6 content). For activation, the Kerbusch 2001
abstract (PMID **11503007**, §below) states that "activation is mediated by CYP3A4 and deactivation by CYP3A4 and CYP2B6" for
ifosfamide; the cyclophosphamide 4-hydroxylation enzyme assignment (CYP2B6 prominent) was **not** retrieved this session —
`[VERIFY]` against the label. Tier: Established (enzymology), Preclinical-Cell (system used).

**The only human data on modulating this branch point are class benchmarks with *potent* modulators — not dietary compounds.**
Kerbusch et al., *Clin Pharmacol Ther* 2001 (PMID **11503007**), randomized 2-way crossover, **16 patients**, ifosfamide IV:
- **Ketoconazole** (potent CYP3A4 inhibitor): **4-hydroxyifosfamide fraction metabolised and exposure were reduced; the
  dechloroethylated metabolites were not affected.**
- **Rifampin** (CYP3A4/2B6 inducer): clearance of ifosfamide **+102%** at start of therapy; fraction going to dechloroethylated
  metabolites **increased**; 4-hydroxyifosfamide fraction/exposure **not significantly changed**.
- Authors' conclusion: neither combination produced PK changes "that may result in an increased benefit."

*What this does to the v3 "bidirectional / ratio-shift" speculation:* in humans with a potent **inhibitor**, the measured
direction was **less activation, no increase in the toxic branch** — i.e. an efficacy-side concern, not a toxicity-side one.
With a potent **inducer**, the shift was **toward the toxic branch with activation not rescued**. That is Clinical-Trial tier
(n=16, ifosfamide-treated), and it is *about ketoconazole and rifampin*. It does not establish any dietary compound's behaviour.

**A moderate CYP3A inhibitor with an ifosfamide encephalopathy signal showed no PK effect:** aprepitant, 42 soft-tissue-sarcoma
patients, population PK (PMID **36882147**) — *no* change in ifosfamide, 2-dechloro- or 3-dechloro-ifosfamide (4-hydroxy-IFO and
chloroacetaldehyde were **not** measured). Lesson for this file: a pharmacodynamic signal can exist without a measured PK change,
and a CYP3A "inhibitor" label does not by itself predict an ifosfamide PK shift.

**Vincristine (CYP3A4/CYP3A5 substrate, P-gp substrate, narrow therapeutic index).** Human case-level evidence for severe
neurotoxicity with potent azole inhibitors: itraconazole case + review (PMID **16012330**). New 2026 quantification:
PBPK (Simcyp) predicts vincristine AUC ratios in **CYP3A5 poor metabolizers** of **~2.0–2.25× (isavuconazole), ~5.0–5.2×
(posaconazole), ~1.4–1.5× (voriconazole)**, versus **~1.05–1.38× in CYP3A5 extensive metabolizers** (PMID **42484904**, 2026);
and posaconazole Ki 1.62 µM (CYP3A4) / 1.35 µM (CYP3A5) and P-gp IC50 7.72 µM, predicted ~halving of clearance (PMID
**43006227**, 2026, in-vitro + PBPK, "pending confirmation in prospective studies"). **Tier: Mechanistic (model-based); the
CYP3A5 genotype dependence is the new fact.** None of this involves a dietary compound.

**Etoposide (CYP3A4 + P-gp substrate), doxorubicin (P-gp substrate; ROS component to mechanism):** substrate status is general
pharmacology per `sarcoma-chemo-interactions`; **I did not retrieve a primary citation for either this session —
`[VERIFY]` against current labels.** Etoposide is *also* conjugated (glucuronidation); Shoba 1998 itself frames piperine as "a
known inhibitor of hepatic and intestinal glucuronidation," so a UGT axis exists — **no UGT-specific etoposide/doxorubicin
interaction citation retrieved; not screened further.**

**Framework papers (2026, reading-order only):** 43047311 (*Front Pharmacol*) — narrative review: most reported
drug–supplement interactions "remain theoretical, derive from non-clinical data, or lack product verification";
35716539 — scoping review: most real-world herb–drug interaction outcomes "did not lead to negative clinical consequences."
These are why this file keeps *magnitude* and *tier* visible on every line.

---

## 4. Compound entries

Format per entry: forms · what trials administered (prose) · mechanism (V1) · CIC-DUX4 evidence · tier · concentration ·
chemo screening line · documented harm/antagonism · driver applicability · F-band/R-reason where clinical · NEW/UNCHANGED.
**Driver applicability (ADR-0029):** host-PK/ROS-axis interactions are properties of the *drug pair and the host*, independent of
tumour driver by construction. **Tumour-directed V1 mechanisms were not checked against the DepMap 24-Ewing / 3-CIC-DUX4
split in this run — any Ewing-line claim below is an EWING / P1 claim, not a CIC-DUX4 claim.** No compound here has CIC-DUX4
data except as stated.

### 4.1 Piperine — NEW (evidence quality)

- **Forms:** isolated alkaloid; co-formulated in curcumin products as "black pepper extract."
- **Human PK, as administered in the trials (healthy volunteers/patients with other diseases — not oncology):**
  - Fexofenadine (P-gp substrate), n=12, piperine **20 mg once daily × 10 days**, fexofenadine 120 mg single dose: Cmax 406.9→767
    ng/mL; **AUC 3403.7→5724.7 ng·h/mL (×1.68)**; apparent clearance 35.4→20.7 L/h (PMID **27981349**). Tier: Clinical-Trial
    (healthy-volunteer PK). *This verifies the "68%" that v3 carried as `[VERIFY]`.*
  - Carbamazepine (CYP3A4 substrate), n=12, same piperine regimen: **Cmax +68.7%, AUC +47.9%, t½ +43.2%**, CBZ-epoxide/CBZ
    ratio down (PMID **27776366**).
  - Nevirapine, n=8, crossover: AUC∞ **+~170%**, Cmax **+~120%** (PMID **17963429**, pilot). Phenytoin steady state raised
    in epilepsy patients (PMID **16767797**). Propranolol/theophylline (PMID **1815977**, 1991).
- **In vitro, human systems:** P-gp (Caco-2) IC50 **15.5 µM** (digoxin) / **74.1 µM** (cyclosporine); CYP3A4 (human liver
  microsomes, verapamil metabolites) mixed inhibition, Ki **36–77 µM** (PMID **12130727**). Piperine also **displaces plasma-protein
  binding** in vitro (PMID 28948673).
- **The opposing mechanism (new this refresh):** piperine **activates human PXR** and induces **CYP3A4 and MDR1** expression in
  hepatocytes, intestinal cells and a mouse model; authors call the induction/inhibition dichotomy a challenge to its use as a
  bioavailability enhancer (PMID **23707768**). Tier: Preclinical-Cell/Animal. **Net direction therefore depends on
  exposure duration and tissue; in the two 10-day human studies the net was inhibition for the substrates tested.** Whether
  longer exposure flips it is **unmeasured** (FH-2).
- **Chemo-relevant primary evidence, with limits:** a piperine **analogue** (PA-1) gave a **2.32-fold** increase in absolute
  bioavailability of co-dosed **oral** etoposide in **mice**; gut-sac/in-situ perfusion/microsome data implicate P-gp efflux
  inhibition and CYP3A4-type disposition (PMID **21333639**, *Chem Biol Interact* 2011; supplied by the V1 lead, read by me).
  **Limits (all three):** analogue not piperine; rodent not human; **oral** etoposide. *My inference, not a finding:* the VDC/IE
  backbone gives etoposide IV, which removes the intestinal first-pass component that dominates this effect — but the same
  abstract reports reduced *total plasma clearance* in perfusion, so a systemic effect is **not excluded**. Tier:
  Preclinical-Animal.
- **No study retrieved of piperine with ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin in any species
  other than the PA-1/etoposide rodent work.**
- **Mechanism (V1):** none direct; piperine's V1 role is PK enhancement of curcumin (§4.2). **Evidence in CIC-DUX4: None.**
- **Safety:** turmeric + black-pepper supplement DILI case reports 2025 (41281037, 41255460); 2026 *Front Nutr* perspective
  (42964084) summarises 22 human PK studies, argues enhancement for curcumin/resveratrol is not confirmed outside
  manufacturer-affiliated studies while interaction studies repeatedly show altered drug exposure (a perspective, not a trial).
- **Chemo screening line:** CYP3A4: inhibitor (human, n=12, CBZ) *and* PXR inducer (cell/mouse) | P-gp: inhibitor (human,
  n=12, fexofenadine) + inducer (cell/mouse) | ROS-axis: none documented | UGT: inhibition of glucuronidation reported by Shoba
  1998 | Citation: 27981349, 27776366, 23707768, 12130727, 21333639, 9619120. Sources checked: PubMed (this session).
- **Driver:** host-PK; driver-independent. **F/R:** supplement ingredient, no drug approval (openFDA drugsfda: no application
  for piperine, 2026-12-26) — access F1-by-OTC, not a clinical-track entry.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented interactions with CYP3A4/P-gp substrates (vincristine, etoposide, doxorubicin) and the CYP-activated prodrugs
  (ifosfamide, cyclophosphamide).

### 4.2 Curcumin (± piperine) — NEW

- **Forms:** unformulated curcuminoid extract; phospholipid complex (Meriva); nano-/liposomal; piperine co-formulations.
- **What trials administered:** pediatric ALL RCT — **3 mg/kg oral curcumin twice daily × 3 months** alongside weekly vincristine
  1.5 mg/m², n=141: **VIPN 39.4% vs 70.0% placebo (P<0.001)**, NCS/EMG-confirmed (PMID **40000988**, *BMC Cancer* 2025; Iranian
  registry; single-region; **vincristine PK not measured**; `[VERIFY]` full text). Docetaxel + curcumin vs docetaxel, advanced
  breast cancer, n=37 interim: **ORR 55.6% vs 73.7% (p=0.25)**, stopped for futility, safe (PMID **39286738**). Nano-curcumin
  vs placebo with doxorubicin regimens, n=46: LVEF fell in controls but not in the curcumin arm (PMID **39223927**; small,
  echo-based, *cardioprotection endpoint, not antitumour efficacy*).
- **PK:** Shoba 1998 (PMID **9619120**): n=10 healthy volunteers, **single** 2 g curcumin ± 20 mg piperine; curcumin alone
  "undetectable or very low," so the reported **+2000%** is computed against a near-zero baseline — **directional, not a
  universal multiplier** (mandatory caveat). Meriva (PMID **21413691**, randomized crossover): total curcuminoid absorption
  **~29×** unformulated, but **only phase-2 metabolites detected and plasma levels "still significantly lower than those
  required for the inhibition of most anti-inflammatory targets."**
- **Mechanism (V1-B):** reported BRD4-chromatin disruption / H3K27ac modulation — **Preclinical-Cell; I did not retrieve a primary
  citation this session** → `[no direct citation; mechanism inferred from curcumin/BRD4 cell-line literature broadly]`.
  Concentration: cell-active 5–20 µM carried from Era-A **`[VERIFY]`**; human plasma *parent* curcumin is near/below assay
  limits and circulating species are conjugates (21413691) → **mismatch real, ratio not re-derived.**
- **CIC-DUX4 evidence: None.** Round-cell-family: curcumin cell-cycle/p53-radiosensitivity papers in Ewing/SK-NEP-1 lines
  (19859844, 21036715, 2010) — **cell lines, EWING/P1-type**, concentrations not re-read.
- **CYP/P-gp:** recombinant human CYPs inhibited by curcumin and its decomposition products (PMID **17433521**); P-gp modulated
  by curcumin I/II/III (PMID **15476675**, cells); rat PK: oral curcumin altered **oral and IV** etoposide PK, "possible role of
  intestinal CYP3A and P-gp inhibition" (PMID **21506134**), and tamoxifen (**22512082**) — Preclinical-Animal. PBPK modelling
  (PMID **33733472**) reproduced known curcumin interactions and predicted **<1.5-fold** exposure changes for osimertinib/
  olaparib (one 1.57-fold prediction, acalabrutinib) — **model-based, other drugs.** *Human net in-vivo CYP3A4 direction for oral
  curcumin: unresolved; the v3 "ex-vivo activation" claim is unsourced (§1).*
- **Harm/antagonism:** hepatotoxicity — 2026 comprehensive review of rare turmeric/curcuminoid DILI (42364655) and 2025–2026
  case reports (40880678, 41255460, 41281037, 42160492); topoisomerase-II effects **unsourced** after the v3 mis-citation (§1).
  ROS-axis: antioxidant in cell assays; **no human antagonism signal retrieved** — and the one doxorubicin-regimen RCT found
  (39223927) reported cardioprotection, not loss of efficacy (efficacy not its endpoint).
- **Tier:** V1 mechanism Preclinical-Cell; chemo co-administration Clinical-Trial (supportive-care endpoints; one efficacy
  trial negative). **Driver:** host-PK fusion-agnostic; tumour mechanism unchecked against the CIC-DUX4 branch.
- **F/R:** supplement — F1 on access; **no approved drug** (openFDA, 2026-12-26). Sarcoma-specific: `NCT00689195` (curcumin +
  ashwagandha, osteosarcoma pilot, 2008) **status UNKNOWN, last update 2011** — stale, not an access route. `NCT06080841`
  (curcumin ± piperine, cervical cancer) listed RECRUITING while its registered completion is 2026-03 — **stale registry status;
  treat as unverified.**
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented interactions with vincristine, etoposide, doxorubicin (P-gp/CYP3A) and the prodrugs ifosfamide/cyclophosphamide.

### 4.3 Ascorbate — oral/liposomal vs IV-pharmacologic are **different interventions** — NEW

- **IV-pharmacologic:** reaches plasma levels oral intake cannot (low-millimolar). Phase Ib in metastatic pancreatic cancer
  escalated IV ascorbate to **25, 37.5, 56.25 g/m² twice weekly** with nab-paclitaxel/cisplatin/gemcitabine: no MTD, **peak
  plasma >20 mM in 57% at the top dose**, grade ≥3 thrombocytopenia 82.4% (confounded by the chemo), **no improvement over
  historical controls** (PMID **41197185**). Hoffer phase I–II with mixed chemo: safe/tolerable, **not designed to detect an
  efficacy interaction** (PMID **25848948**).
- **Sarcoma-specific (new):** `NCT03508726` — single-arm phase Ib/II, **IV ascorbate + preoperative radiation, resectable
  high-grade soft-tissue sarcoma**, **COMPLETED, results posted** (first posted 2023-06-06; **last update 2026-06-18**).
  Phase Ib n=6, **0 DLTs**; phase II n=19. **Pathologic necrosis ≥95%: 2/6 and 1/19 (3/25 overall)**; ORR 0 and 2; 2-year EFS
  100% (n=6) / 46% (n=19), OS 100%/74%. **Radiation, not chemotherapy; no control arm; the registry arm label states "75 mg IV"
  (internally inconsistent with an IV-pharmacologic design) — I did not use the dose, `[VERIFY]`.** Tier: Clinical-Trial
  (single-arm, n=25). Gemcitabine + ascorbate in sarcoma: `NCT03468075` **TERMINATED** ("Stopping rules met", n=10, results
  posted — I did not read them); `NCT04634227` pilot **ACTIVE_NOT_RECRUITING** (last update 2026-05-22); `NCT04877587`
  **WITHDRAWN** ("Unable to enroll"); `NCT01125449` **WITHDRAWN** (supply/FDA status of the parenteral product).
- **Oral/liposomal:** the 2025 systematic review of alternative oral forms in *healthy adults* (PMID **39861409**) finds
  higher leukocyte/plasma levels for some forms vs ascorbic acid; **no oncology PK**. The v3 figures (liposomal +27% Cmax/+20%
  AUC; ~0.2–0.25 mM oral ceiling vs ~25–30 mM IV) were sourced to PMC IDs I did **not** re-open → **`[VERIFY]`; the ~100–150×
  oral–IV gap is directionally consistent with the verified 41197185 plasma levels but not re-derived.**
- **ROS-axis, the mechanistic argument.** Doxorubicin has a redox-cycling component; the *antagonism* argument is that
  antioxidants blunt it. What is actually shown: **Heaney 2008 (PMID 18829561)** — pretreatment with the oxidised, transported
  form (dehydroascorbate) attenuated cytotoxicity of **doxorubicin, cisplatin, vincristine, methotrexate, imatinib** in K562/RL
  lines; **"vitamin C given before doxorubicin led to a substantial reduction of therapeutic efficacy" in a lymphoma xenograft**;
  authors found only *modest* ROS effects and attributed it to **preserved mitochondrial membrane potential** — i.e. the
  mechanism is *not simply ROS scavenging.* Tier: Preclinical-Cell + Preclinical-Animal (haematopoietic models, not sarcoma).
  2026 murine **sarcoma-180** study: low-dose ascorbate reduced the tumour-reducing effect of **cisplatin and 5-FU** (not VDC/IE
  agents) (PMID **41974524**) — Preclinical-Animal, tumour-bearing mice.
- **What human evidence does and does not show** (details §5): observational, discordant, no randomized antioxidant-vs-placebo
  trial with an *efficacy* endpoint on an anthracycline/ifosfamide regimen retrieved. Lawenda 2008 (PMID **18505970**, review)
  concluded supplemental antioxidants during chemo/RT "should be discouraged because of the possibility of tumor protection."
- **FDA status (re-verified 2026-12-26, openFDA label endpoint):** ascorbic acid injection (ANDA and brand **Ascor**, label
  effective 2025-12-17 / **2026-11-17**) is indicated for **short-term (≤1 week) treatment of scurvy** when oral administration
  is not possible — **not for cancer.** EMA/other jurisdictions: **not searched.**
- **CIC-DUX4 evidence: None.** **Driver:** host/ROS-axis; fusion-agnostic. **F-band:** product F1 (scurvy label) but
  **oncologic use F3** — no open sarcoma ascorbate trial found 2026-12-26 (ClinicalTrials.gov `ascorbate AND sarcoma`, 4 studies;
  `ascorbic acid AND sarcoma`, 5). **R-reasons:** NCT03468075 stopping rules (R2/unclear — results not read), NCT04877587
  logistics (R5), NCT01125449 supply/regulatory (R4); none is negative biology on its own.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented ROS-axis concern with doxorubicin, vincristine and etoposide-class cytotoxics; IV use needs G6PD and renal screening
  per trial reports.

### 4.4 Thymoquinone / *Nigella sativa* — NEW

- **Forms:** cold-pressed seed oil, TQ-standardised extracts, whole seed.
- **Human data:** pediatric brain-tumour chemo, n=80, **5 g/day whole seed** for 3–9 months: fewer febrile-neutropenia episodes
  (8/372 vs 63/327) — supportive-care endpoint; **no CYP/PK measured; chemo agents not confirmed in the abstract** (PMID
  **28349493**, v3-verified). **2026 pilot, n=8 healthy adults** (NCT07450807, COMPLETED): TQ/TQ-H₂ **qualitatively detected in
  urine**, "does not permit pharmacokinetic conclusions" (PMID **42744850**). So: **no human plasma PK for TQ exists in what
  I retrieved.** v3's "non-detect in serum (PMC10671713)" was not re-opened → `[VERIFY]`.
- **CYP (human liver microsomes, TQ at 1/10/100 µM, PMID 29989011):** IC50 **CYP2C9 0.5 ± 0.4 µM**, CYP3A4 **25.2 ± 3.1 µM**,
  CYP1A2 26.5 µM, CYP2D6 >500 µM (tier Preclinical-Cell, ex-vivo human tissue). **2026:** TQ inhibits **CYP2C8** in HLM and
  raised repaglinide exposure in rats (PMID 42555833). **P-gp direction: conflicting statements in the literature I searched;
  not resolved.**
- **NEW harm signal (2026, case-level):** subcutaneous haematoma with **thrombocytopenia (52×10³/µL)** in a patient on *N. sativa*
  oil (dose-escalated to 2000 mg/day) with FOLFOX + cetuximab + dual antiplatelet therapy; Naranjo **4 = "possible"**, multiple
  confounders, resolved on interruption (PMID **42682876**). Tier: case report — **a bleeding/platelet flag relevant to any
  myelosuppressive regimen; causality unestablished.**
- **Mechanism (V1):** NF-κB/MAPK modulation, Preclinical-Cell (cell-active 10–50 µM from v3 `[VERIFY]`); **achievable human
  exposure indeterminate.** **CIC-DUX4 evidence: None.** 2026 *in-vitro/in-vivo* TQ-oil + ketogenic-condition doxorubicin
  resistance work (43030238) is **breast, mouse** — not transferable.
- **Chemo screening line:** CYP3A4: inhibitor ex vivo (IC50 25 µM) | CYP2C9: potent inhibitor ex vivo | P-gp: unresolved |
  ROS-axis: antioxidant; no human signal | Other: bleeding case (2026) | Sources checked: PubMed, ClinicalTrials.gov.
- **Registry:** 26 hits for TQ/*N. sativa* × cancer/chemo/neoplasm on 2026-12-26; of the 15 displayed, **none is a sarcoma trial**
  (I did not page past 15). **F1 on access (OTC); no oncology F-band applies.**
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented interactions with CYP2C9/3A4 substrates and a bleeding signal with myelosuppressive chemotherapy.

### 4.5 Vitamin D3 — NEW

- **What trials administered:** **SOLARIS** (Alliance A021703; JAMA 2026; PMID **42545685**), double-blind phase 3, n=455
  untreated mCRC on chemo + bevacizumab: **high-dose D3 (8000 IU/day × 14 d loading, then 4000 IU/day) vs standard 400 IU/day**;
  median PFS **11.8 vs 10.3 months (1-sided P=.25)**, ORR 51% vs 44% (P=.12), OS 25.6 vs 27.0 months — **no benefit; "no clinically meaningful differences" in common grade ≥3 AEs.** VITAL (PMID **30415629**): cancer-incidence primary endpoint null. UK Biobank re-analysis (PMID **43014140**):
  lower cancer mortality associated with 25(OH)D increments **only among insufficient/deficient individuals** (HR 0.87,
  0.77–0.97 in the deficient VITAL-type cohort) — **observational, emulation design.**
- **Sarcoma-adjacent:** 2026 in-vitro paper (PMID **42598195**): 1,25D3 on osteosarcoma, chondrosarcoma and **Ewing (RD-ES)**
  lines — viability −23% (MG-63), −10% (SW-1353), **no significant change in SaOS-2 or RD-ES**; and **"reduced the proportion of
  apoptotic osteosarcoma cells by 18–30%."** Preclinical-Cell, **an Ewing line is EWING/P1 evidence and showed no effect.**
- **CYP:** VDR activation induces intestinal CYP3A4 (PMID **22985909**), "generally not considered clinically significant" at
  supplemental doses. Tier: Mechanistic, low magnitude. Published tolerable upper intake 4,000 IU/day (NIH ODS — **live fetch
  failed this session → `[VERIFY]`**).
- **Mechanism (V1):** minimal; relevance is V3/V4 and deficiency correction. **CIC-DUX4: None.** **Driver:** fusion-agnostic.
  **F:** F1 (OTC; cholecalciferol also in approved Rx combination products — openFDA 2026-12-26). **Established** for
  deficiency/bone health only.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  low-magnitude CYP3A4 induction documented; calcium/renal considerations with ifosfamide-class nephrotoxicity.

### 4.6 Selenium — NEW (and cuts both ways)

- **Trials:** SELECT (PMID **19066370**): selenomethionine **200 µg/day**, 34,887 men — null, stopped for futility and adverse
  concerns; **vitamin E arm** PMID **21990298** (prostate cancer risk ↑). **Cochrane 2018 (PMID 29376219):** RCTs with low risk of
  bias, any-cancer RR **1.01 (0.93–1.10)**, high-certainty — *no preventive effect.* **NEW 2026:** SELECT long-term follow-up
  (PMID **42581651**) — higher risk for Hodgkin lymphoma, multiple myeloma and ALS "based on few cases," "possibly indicating
  long-term adverse effects of this organic selenium compound" (hypothesis-level, post-hoc, few cases). **NEW 2026 SR/MA of
  selenium for therapy toxicity (PMID 42909097):** primary analysis inconclusive (RR 0.89, 0.50–1.56; 188 patients; very low
  certainty); exploratory pooled RR 0.60 with substantial heterogeneity; 8 of 17 groups high risk of bias.
- **Narrow window:** published RDA 55 µg/day, UL 400 µg/day (NIH ODS — **`[VERIFY]`, live fetch failed**). Food-level
  (Brazil-nut) intake is a food-track question.
- **The 2026 Ewing finding that complicates any "supplement" reading (PMID 42865994, *Front Oncol*):** DepMap analysis shows
  **Ewing sarcoma lines are selectively sensitive to loss of selenium-metabolism genes and to GPX4 loss/inhibition** (GPX4 is a
  selenoprotein), with FSP1 modulating the response. Tier: Preclinical-Cell, **EWING/P1 — the CIC-DUX4 lines were not
  separated in the abstract (ADR-0029) and I did not re-run DepMap.** `CASE-BASELINE.md` §4 names the relapse reservoir as
  **GPX4-dependent**. Mechanistically, a GPX4-dependent population is *supported* by selenium sufficiency; this is a reason
  **selenium supplementation above sufficiency cannot be assumed neutral** in this disease family — **Theoretical**, FH-1.
- **ROS-axis:** selenoproteins (GPX, TrxR) are endogenous antioxidant machinery; supplement-level antioxidant-vs-chemo concern is
  Mechanistic. **CYP/P-gp:** none documented at RDA–UL (v3; not re-verified). **CIC-DUX4: None.** **Driver:** the GPX4 point is
  **Ewing/P1 and assumption-contingent**.
- **F:** F1 (OTC); approved IV selenious acid exists as parenteral-nutrition trace element (openFDA, 2026-12-26) — not oncologic.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented narrow safety window and a theoretical ROS-axis overlap with doxorubicin/ifosfamide.

### 4.7 Zinc — UNCHANGED

- No oncology-efficacy trial retrieved; no new human interaction study. Cofactor for Ku/p53 zinc-finger proteins (Mechanistic);
  deficiency correction is the only well-supported use; chronic excess → copper deficiency/cytopenias (published UL 40 mg/day,
  NIH ODS — `[VERIFY]`, fetch failed) — a confound for chemotherapy-toxicity reading. 2026 SR of *preclinical* zinc interventions
  for platinum toxicity (43027692) is not relevant to VDC/IE. **CYP/P-gp: none documented at RDA–UL (not re-verified).**
  **Tier:** Preclinical/Mechanistic. **CIC-DUX4: None.** Parenteral zinc sulfate approved (openFDA) for nutrition.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  copper-depletion cytopenias overlapping chemotherapy myelosuppression.

### 4.8 EGCG / green-tea catechins — UNCHANGED

- **Trials:** Minnesota Green Tea Trial (PMID **26051348**, n=1,075 postmenopausal women, **843 mg EGCG/day × 1 year**): AEs
  similar overall; **ALT elevation 6.7% vs 0.7% (P<0.001)**, 1.3% ALT-related serious AEs. EFSA 2018 opinion (PMID **32625874**):
  traditional infusions generally safe; evidence of **liver injury with high-dose supplement-type catechin intake**; supplements
  provide 5–1,000 mg EGCG/day in the EU. USP review (PMID 32140423). ReFOCUS1 pilot (PMID 43050827, 2026): 800 mg EGCG + 250 mg
  vitamin C × 12 weeks in frail cancer survivors, feasibility only. `NCT00917735` **COMPLETED**, results posted (checked 2026-12-26).
- **Drug-antagonism precedent (different drug class, same compound):** EGCG and other 1,2-benzenediol polyphenols **block
  bortezomib** by direct chemical reaction with the boronic acid, in vitro and in vivo (PMID **19190249**) — a documented case
  that a *polyphenol can nullify a cytotoxic by chemistry rather than by ROS or CYP.* **No equivalent retrieved for VDC/IE.**
- **Mechanism (V1-B):** reported BRD4 BD1 binding, active at 10–50 µM `[VERIFY]`; plasma EGCG after extract is sub-µM
  (population nutrikinetics PMID 29466429, not re-read) → mismatch `[VERIFY]` ratio. **CIC-DUX4: None.** CYP3A4: docking-level 2026
  only (43016103); *in-vitro* inhibition `[VERIFY]`. Topo-II poison activity: cell-free, unquantified here. **Tier:**
  Preclinical-Cell (mechanism); Clinical-Trial (hepatic safety). **F:** F1 (OTC); topical sinecatechins approved (Veregen).
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented hepatotoxicity signal at supplement exposure, relevant to hepatically loaded regimens.

### 4.9 Quercetin — UNCHANGED (with real human interaction data)

- **Trials:** phase I **IV** quercetin with in-vivo tyrosine-kinase-inhibition signal (PMID **9816216**) — IV, not oral. Healthy
  volunteers, n=10: **1500 mg single dose and 1 week of 1500 mg/day** — midazolam AUC GMR **0.82 (0.61–1.10)** after repeated
  intake (i.e., *induction-direction trend*; "opposite" with IV midazolam) (PMID **25988261**); talinolol (P-gp substrate) AUC
  **fell** rather than rose (3186→2468 ng·h/mL, ns), "clinically relevant interaction cannot be ruled out" (PMID **24472704**).
  Oral PK of polyphenols (PMID **15113710**, Manach): poor, conjugated. `NCT02195232` isoquercetin CATIQ **COMPLETED**, results
  posted (thrombosis endpoint, not V1).
- **Reading:** the *in-vitro* CYP3A4/P-gp inhibition story does **not** predict the human direction here — a caution for every
  other polyphenol in this file. **CIC-DUX4: None.** Ewing: quercetin sensitised Ewing/neuroblastoma cells to doxorubicin via
  HSP inhibition (PMID 17680992, 2007, cell lines, **EWING/P1**, concentrations not re-read). **Tier:** Preclinical-Cell
  (mechanism); Clinical-Trial (healthy-volunteer PK). **F:** F1 (OTC).
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented variable CYP3A/P-gp effects on co-administered drugs.

### 4.10 Sulforaphane — UNCHANGED

- **Preparation dominates exposure:** n=8 men, 200 g broccoli: **bioavailability 37% raw vs 3.4% cooked** (PMID **18950181**);
  sprouts vs supplement cross-over (PMID **21816223**). So "sulforaphane" claims must state myrosinase status. A 2026 preclinical
  + clinical NSCLC PD-1 synergy paper exists (41930330) — **not read**. **Mechanism:** weak class-I HDAC inhibition, Nrf2
  activation, Preclinical-Cell. **CIC-DUX4: None.** **Chemo screening:** **not screened beyond PubMed** — no verified human
  interaction study with the VDC/IE agents. **F:** F1 (food/OTC).
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  not screened for CYP/P-gp beyond the sources named.

### 4.11 Fisetin — UNCHANGED biology, **status changed**

- No human PK or interaction study retrieved. Trials are healthy-volunteer/ageing: `NCT06431932` (pilot, healthy volunteers
  and older multimorbid patients) is now **RECRUITING**, start 2026-03-24, n=60; `NCT07195318` (healthy ageing, n=128) is
  **COMPLETED** (primary completion 2026-12-18, **no results posted**) — both checked 2026-12-26. **Not oncology trials.**
  Mechanism: ETS-factor/CDK4 suppression, Preclinical-Cell; **CIC-DUX4: None.** **CYP/P-gp/ROS: not screened — no source
  found.** **F:** F1 (OTC); no approved drug.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  no interaction data exist, which is not the same as no interaction.

### 4.12 Apigenin / luteolin — UNCHANGED

- Cell-line only; Ewing: apigenin efficacy limited by β3-adrenoreceptor activity (PMID 31052299, 2019, **EWING/P1**). No human
  PK/interaction study retrieved (my queries returned noise). Concentration mismatch (30–1800×) carried from Era-A `[VERIFY]`.
  **Tier:** Preclinical-Cell. **CIC-DUX4: None.** **Not screened** for CYP/P-gp/ROS beyond PubMed.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist.

### 4.13 Genistein — UNCHANGED

- Ewing xenograft work with fenretinide (PMID 21822457, 2011, **EWING/P1**, mouse). Estrogenic activity is a separate real
  mechanism. No human interaction study with VDC/IE agents retrieved. **Tier:** Preclinical-Animal. **CIC-DUX4: None.**
  **Not screened** beyond PubMed.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist.

### 4.14 Berberine — UNCHANGED

- **Human (two separate groups of 6 healthy men, different designs):** (i) berberine **0.3 g twice daily × 10 days**, cyclosporine
  (CsA) 6 mg/kg before/after: **no significant PK change**; (ii) a **single** 0.3 g berberine dose with CsA 3 mg/kg: CsA AUC
  **+19.2%** (P<0.05), authors speculate hepatic/gut-wall CYP3A4 inhibition and slower gastric emptying (PMID **16541194**,
  speculation not tested there); rats: dose-dependent oral digoxin/CsA AUC rise via
  intestinal **P-gp** inhibition, **no significant CYP3A change** (PMID **19370549**). Metabolic-syndrome trial (PMID **18397984**):
  oral bioavailability ~1%. **No oncology trial.** **Mechanism (V1-A):** AMPK→MAPK, Preclinical-Cell. **CIC-DUX4: None.**
  **Tier:** Clinical-Trial (non-oncology PK); Preclinical for mechanism. **F:** F1 (OTC); no approved drug (openFDA).
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  documented P-gp inhibition with variable CYP3A findings.

### 4.15 β-carotene — UNCHANGED (harm record load-bearing)

- **ATBC** (PMID **8127329**; 29,133 male smokers, β-carotene ± α-tocopherol): β-carotene **increased** lung-cancer incidence;
  confirmed regardless of tar/nicotine (PMID **29889248**; HRs ~1.2–1.3). **CARET** (PMID **8602180**): 30 mg β-carotene + 25,000 IU
  retinol, n=18,314, RR lung cancer **1.28 (1.04–1.57)**, all-cause death RR **1.17 (1.03–1.33)**, stopped 21 months early.
  **Bairati 2005** (PMID **15812073**, radiotherapy for stage I–II head-and-neck cancer, n=540): α-tocopherol 400 IU/day plus
  β-carotene 30 mg/day (β-carotene arm discontinued after 156 patients "because of ethical concerns"; the rest received
  α-tocopherol or placebo). The abstract's **HR 2.88 (1.56–5.31) for second primary cancers during supplementation is for the
  α-tocopherol comparison vs placebo**, and it reversed after supplementation stopped (HR 0.41, 0.16–1.03); I did not extract the
  β-carotene-specific estimate. **LACE** (PMID **21953120**): combination carotenoids associated with ↑ breast-cancer death (HR 2.07).
  **Mechanism of harm is not established** (proposed pro-oxidant/RAR-signalling effects); do not state one as fact.
- **Smoking status of the population differs** from sarcoma cohorts — transfer is limited, and **the Bairati radiotherapy-setting
  signal (an α-tocopherol finding, above) is the closest treatment-setting analogue, not a chemotherapy trial**. Whole-food carotenoid intake is a different exposure (food track).
- **Tier for harm:** Clinical-Trial (randomized, stopped early). **CIC-DUX4: None.** **F:** F1; Solatene approved-then-
  discontinued (openFDA). **No V1 mechanism claimed.**
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist.

### 4.16 Omega-3 EPA/DHA — UNCHANGED

- **Mechanism (V1-A):** membrane lipid-raft composition → RAS clustering; Mechanistic + Dietary-Observational. **No CIC-DUX4
  data.** **Bioavailability by formulation:** PMID 20638827.
- **Documented concern:** **platinum-induced fatty acids (PIFAs)** — 16:4(n-3) induces broad chemo-resistance in mice (Roodhart
  2011, PMID **21907927**); fish oils contain it (0.2–5.7 µM) and **fish-oil intake raised 16:4(n-3) plasma levels in healthy
  volunteers; fish oil neutralised cisplatin activity in mice** (PMID **26181186**, *JAMA Oncol* 2015). **VDC/IE contains no
  platinum; the mouse neutralisation experiment used cisplatin — applicability to non-platinum regimens is not established** and
  I found no confirmatory human outcome study. 2026 SR (PMID 42588106): 10 prospective trials in breast-cancer chemo,
  heterogeneous, mostly small/exploratory. Omega-3 has a bleeding-risk class concern (`sarcoma-chemo-interactions` §7) —
  **no retrieved citation**. Approved Rx omega-3 products exist for hypertriglyceridemia (openFDA) — not oncology.
- A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist —
  platinum-regimen resistance signal; bleeding-risk class concern with myelosuppressive chemotherapy and surgery.

---

## 5. Documented harm / antagonism (required field, load-bearing)

| Item | What was shown | Tier / limits |
|---|---|---|
| **ATBC** (8127329; 29889248) | β-carotene ↑ lung cancer in male smokers, irrespective of tar/nicotine | Clinical-Trial; smokers — not a sarcoma population |
| **CARET** (8602180) | β-carotene + retinol: lung-cancer RR 1.28, all-cause death RR 1.17; stopped early | Clinical-Trial; smokers/asbestos-exposed |
| **SELECT** (19066370; 21990298; **42581651**) | selenium null; **vitamin E ↑ prostate cancer**; 2026 long-term signals (HL, MM, ALS) from few cases | Clinical-Trial; 2026 analysis post-hoc, hypothesis-level |
| **Selenium window** (29376219; 42909097) | no cancer-prevention effect (Cochrane RR 1.01); toxicity-prevention evidence very low certainty | Clinical-Trial/SR; **plus** Ewing GPX4 dependency (42865994) — see FH-1 |
| **Bairati** (15812073) | α-tocopherol (± β-carotene, arm stopped early) during RT: α-tocopherol vs placebo HR 2.88 for second primaries *during* supplementation, reversed after | Clinical-Trial; RT, head-and-neck |
| **NAC / vitamin E → tumour progression** (Sayin 24477002) | antioxidants ↑ lung-tumour progression in B-RAF/K-RAS mice via the **ROS–p53 axis**; abolished when p53 inactivated | Preclinical-Animal |
| **NAC / Trolox → metastasis** (Le Gal 26446958; Piskounova 26466563) | NAC ↑ lymph-node metastasis in melanoma mice; oxidative stress *limits* metastasis in human melanoma xenografts | Preclinical-Animal |
| **Antioxidant→BACH1** (Lignitto 31257023; **2026** 42265088) | Nrf2 stabilises BACH1 → metastasis (lung); **GSH/NAC stabilise BACH1 → HCC metastasis (2026)** | Preclinical; lung/HCC, not sarcoma |
| **Vitamin C vs cytotoxics** (Heaney 18829561; 41974524) | ↓ cytotoxicity of doxorubicin/vincristine etc.; ↓ efficacy in lymphoma xenograft; 2026 sarcoma-180 mouse: ↓ CDDP/5-FU effect | Preclinical-Cell/Animal; mechanism mitochondrial potential, not simply ROS |
| **Human antioxidant-during-chemo, discordant** | **S0221** (31855498; n=1,134, cyclophosphamide/doxorubicin/paclitaxel): any antioxidant adjHR recurrence **1.41 (0.98–2.04), P=.06**, death 1.40 (0.90–2.18) — **not significant**; B12 and iron signals significant; multivitamin none. **Shanghai** (21177425; n=4,877): antioxidant users HR recurrence **0.78 (0.63–0.95)**, regardless of concurrency with chemo. **LACE** (21953120): vit C/E ↓ recurrence; carotenoids ↑ death. | Dietary-Observational; confounded, self-reported; **no RCT with an efficacy endpoint retrieved; the sign of the human effect is unresolved** |
| **EGCG–bortezomib** (19190249) | direct chemical neutralisation of a cytotoxic by a polyphenol | Preclinical; different drug class |
| **PIFAs / fish oil** (21907927; 26181186) | chemo-resistance mediator present in fish oil | Preclinical-Animal + healthy-volunteer PK; platinum context |
| **Turmeric/piperine DILI** (42364655 + cases) | idiosyncratic liver injury | Case reports/review |
| **EGCG hepatotoxicity** (26051348; 32625874) | ALT ↑ 6.7% vs 0.7% at 843 mg EGCG/day × 1 y | Clinical-Trial |
| ***N. sativa* bleeding case** (42682876) | haematoma + thrombocytopenia, possible ADR | Case report |

**Net statement the evidence supports:** the *mechanistic* antagonism argument (ROS/mitochondrial protection) is real in
preclinical systems; the *human* record is **discordant and observational** — S0221 leans toward harm without significance,
two cohorts lean toward benefit — so **"antioxidants are proven to antagonise anthracyclines" is not supported, and neither is
"proven safe."** Oncology guidance is cautionary (Lawenda 18505970). That is a statement about literature, not about anyone's
supplement use.

---

## 6. Items that look adjacent but are **not** supplement candidates

- **Minnelide / triptolide** (PMID **42302177**, *J Clin Invest* 2026): Minnelide, a water-soluble **prodrug of triptolide
  (*Tripterygium wilfordii*)**, inhibits RNA polymerase II via XPB/ERCC3 and is selective for CIC::DUX4 sarcoma cells in a
  dual-recombinase GEMM and human xenografts. **IT IS NOT A DIETARY OR SUPPLEMENT CANDIDATE.** Triptolide is a potent global
  Pol II transcription inhibitor with serious documented toxicity (the V1 lead's statement; **I did not independently verify
  the toxicity record — `[VERIFY]`**; the paper's abstract itself says Minnelide "has already been demonstrated to be safe in
  clinical trials," so the two statements are in tension and a clinician-facing brief must resolve them). The tested
  preparation is a synthetic parenteral prodrug in mice, **not a botanical intake**. Any mention of *Tripterygium*, thunder god
  vine or triptolide in any downstream file must carry this warning.
- **Tagtociclib (CDK2) + CDK9 co-targeting** of MYC in **CIC::DUX4 and CIC::NUTM1** patient-derived models (PMID **42972022**,
  *Commun Med* 2026) — clinical/experimental track, V1 lead to rank. It does not make any dietary CDK modulator (fisetin,
  genistein, luteolin) a substitute; those have no CDK2/9-specific evidence.

---

## 7. Perishable-status block (all stamped 2026-12-26)

| Item | Status | Source | Searched? |
|---|---|---|---|
| IV ascorbic acid (ANDA and Ascor) | Rx, **scurvy only**; label effective 2025-12-17 / 2026-11-17 | openFDA `drug/label` | FDA only. **EMA/PMDA not searched** |
| Piperine, curcumin, thymoquinone, berberine, quercetin, genistein | **no FDA drug application** | openFDA `drugsfda` (404 = no match) | FDA only |
| Selenious acid, zinc sulfate, ascorbic acid, cholecalciferol-containing, omega-3 Rx | approved **nutrition/deficiency/lipid** products, not oncology | openFDA `drugsfda` | FDA only |
| Sinecatechins (Veregen, topical); β-carotene (Solatene) | approved topical / **discontinued** | openFDA `drugsfda` | FDA only |
| `NCT03508726` | **COMPLETED**, results posted; last update 2026-06-18 | ClinicalTrials.gov API v2 | — |
| `NCT03468075` / `NCT04634227` / `NCT04877587` / `NCT01125449` | TERMINATED / ACTIVE_NOT_RECRUITING / WITHDRAWN / WITHDRAWN | API v2 | — |
| `NCT06431932` / `NCT07195318` / `NCT07450807` | RECRUITING / COMPLETED / COMPLETED | API v2 | — |
| `NCT02195232`; `NCT00917735`; `NCT00689195`; `NCT06080841` | COMPLETED; COMPLETED; UNKNOWN (2011); RECRUITING (stale) | API v2 | — |
| EFSA green-tea catechins (2018) | opinion stands as published | PubMed 32625874 | **EFSA site not re-checked for newer opinions; EFSA curcumin, TGA, Health Canada, EMA herbal monographs not searched** |
| NIH ODS upper limits (D, Se, Zn, C) | **not verified** — fetch returned unparseable pages | ods.od.nih.gov | **NOT VERIFIED → `[VERIFY]`** |
| EU CTIS, PMDA, Drugs@FDA web UI | **not searched** | — | per ADR-0026: "not found in ClinicalTrials.gov/openFDA; EU CTIS and PMDA not searched" |

No registry search found an **open** sarcoma trial of any compound in this file. That is a *registry-scoped* statement, not a
claim that none exists.

---

## 8. Concentration-mismatch table (verified vs carried)

| Compound | Active in vitro (assay) | Achievable human exposure | Ratio / status |
|---|---|---|---|
| Piperine | P-gp IC50 15.5–74.1 µM (Caco-2); CYP3A4 Ki 36–77 µM (HLM) — **verified 12130727** | human plasma not retrieved | **cannot compute; yet in-vivo human effect exists at 20 mg/day (27981349, 27776366)** → in-vitro Ki is a poor predictor (enterocyte/lumen exposure) |
| Thymoquinone | CYP2C9 0.5 µM, CYP3A4 25.2 µM — **verified 29989011** | no human plasma PK; urinary detection only (42744850) | **indeterminate** |
| Curcumin | BRD4/cell effects 5–20 µM — `[VERIFY]` (Era-A) | conjugates only; "significantly lower than required for most targets" (**verified 21413691**) | **>100× `[VERIFY]` — direction verified, ratio not** |
| EGCG | 10–50 µM `[VERIFY]` | sub-µM `[VERIFY]` | 20–500× `[VERIFY]` |
| Sulforaphane | 5–20 µM `[VERIFY]` | bioavailability 37% raw vs 3.4% cooked (**verified 18950181**) | preparation-dependent |
| Ascorbate | IV-pharmacologic ~mM (**>20 mM peak in 57% at top dose, verified 41197185**) | oral/liposomal ceiling ~0.2–0.25 mM (**v3, `[VERIFY]`**) | ~100× gap directionally supported |
| Quercetin, apigenin/luteolin, fisetin, genistein, berberine | Era-A figures | oral PK poor, conjugated (**15113710**; berberine ~1% **18397984**) | `[VERIFY]` each |

---

## 9. Forward Hypotheses (`Theoretical`/`Mechanistic`; not evidence; never prune from the forward lane)

**[Forward Hypothesis 1] — Selenium sufficiency is a *dependency support*, not a neutral nutrient, for a GPX4-dependent
persister reservoir.**
*Basis:* GPX4 is a selenoprotein; Ewing lines are selectively sensitive to selenium-metabolism-gene and GPX4 loss (42865994);
`CASE-BASELINE.md` §4 places the relapse-seeding compartment as GPX4-dependent. If so, selenium *repletion above sufficiency* can
only support, never weaken, that dependency, and selenium *restriction* might sensitise to GPX4 inhibition.
*Test:* selenium-defined media and diets × GPX4 inhibitor/degrader in Ewing lines **and the three CIC-DUX4 lines reported
individually** (ADR-0029); xenografts on defined-selenium chow; readout lipid-peroxide accumulation and persister regrowth.
*Falsifier:* no change in ferroptosis sensitivity across selenium states.
*Why untested:* the dependency was only described in 2026; no selenium-manipulation experiment in round-cell sarcoma found.

**[Forward Hypothesis 2] — Piperine's net effect on CYP3A4/P-gp is time-dependent: acute inhibition (observed at 10 days),
PXR-mediated induction emerging with longer exposure.**
*Basis:* human 10-day studies show net inhibition (27981349, 27776366) while PXR activation and CYP3A4/MDR1 induction occur in
hepatocytes/mouse (23707768); induction needs transcription and typically takes longer.
*Test:* healthy-volunteer probe study — midazolam (CYP3A4) and a P-gp probe — at day 1, day 10 and a later time point under a
fixed piperine exposure, with intestinal vs hepatic separation (oral vs IV midazolam, as in 25988261).
*Falsifier:* AUC ratios stay in one direction across time.
*Why untested:* piperine studies are short, single-substrate, small; no time-course exists.

**[Forward Hypothesis 3] — Chemo-sensitivity in this phenotype depends on intact mitochondrial apoptotic priming; ascorbate/
dehydroascorbate-type "mitochondrial-potential protection" (Heaney) is the specific antagonism route to test, not ROS
scavenging.**
*Basis:* `CASE-BASELINE.md` §4 reads priming as intact (damage converts to death); Heaney attributes antagonism to preserved
mitochondrial membrane potential with only modest ROS change (18829561).
*Test:* Ewing/CIC-DUX4 lines (separately) ± dehydroascorbate loading × doxorubicin and activated ifosfamide metabolite (4-hydroperoxy-
ifosfamide); BH3 profiling and ΔΨm readouts; compare an unrelated antioxidant (NAC) to separate ROS from potential effects.
*Falsifier:* no attenuation of cytotoxicity, or attenuation fully explained by ROS.
*Why untested:* the original work used haematopoietic lines and doxorubicin only.

**[Forward Hypothesis 4] — The "which direction" question for ifosfamide is answerable with the potent-modulator template
(Kerbusch 2001) applied once to a *dietary* perpetrator in an ifosfamide-treated *population*, measuring 4-hydroxy-IFO and
chloroacetaldehyde (which aprepitant's PK study did not).** *Basis:* 11503007, 36882147. *Test:* nested PK sub-study in a
sarcoma trial. *Falsifier:* no change in 4-OH-IFO/CAA exposure. *Why untested:* n-of-few and no sponsor interest. (Population
design; not an individual instruction.)

---

## 10. Driver applicability / atypical-case note

- **Host-PK and ROS-axis entries** (§3, §4.1–4.4, §5) are driver-independent: they concern drug handling by the patient,
  not the tumour.
- **Tumour-directed V1 mechanisms** (BRD4, RAS/ERK, CDK4 modulation) have **no CIC-DUX4 data for any compound**; "fusion-
  agnostic" here means *the target is not the fusion junction*, **not** that it was checked in the CIC-DUX4 branch. Any Ewing
  line result cited (curcumin, apigenin, genistein, quercetin, vitamin D, selenium/GPX4) is an **EWING / P1 claim**; the DepMap
  24-Ewing/3-CIC-DUX4 split was **not run** in this refresh.
- Nothing here depends on a fusion junction (no ASO/vaccine/CAR-T content); **none** is inapplicable to the ~5% fusion-
  unconfirmed group. Era-B Directness: no P0 anchor; all entries sit at P2–P4 at best.

---

## 11. What I could not establish (incl. red-team pass)

1. **Any human PK of any compound here with ifosfamide, cyclophosphamide, vincristine, etoposide or doxorubicin.** Only
   class-benchmark data (ketoconazole/rifampin/aprepitant) and one rodent piperine-analogue/oral-etoposide study.
2. **Piperine's net chronic effect** (induction vs inhibition) beyond 10 days — unmeasured (FH-2).
3. **Human net CYP3A4 effect of oral curcumin** — the v3 claim of ex-vivo activation is unsourced; no primary study found.
4. **Thymoquinone human plasma exposure and P-gp direction.**
5. **Whether antioxidant supplementation during anthracycline/ifosfamide chemo changes outcomes** — only confounded
   observational data, discordant in sign; no efficacy-endpoint RCT retrieved.
6. **Oral/liposomal ascorbate plasma levels in oncology patients** and any anthracycline–ascorbate human data.
7. **Cheng 2001 curcumin phase I** correct PMID; **Anuchapreeda 2002**; **Kerbusch 2001 review** — not retrieved.
8. **Compound screening gaps:** sulforaphane, fisetin, apigenin/luteolin, genistein — *not screened* for CYP/P-gp/ROS beyond
   PubMed (no source found ≠ no interaction). UGT axis not screened for any compound.
9. **NIH ODS upper limits** — live fetch failed; carried as `[VERIFY]`. **EMA, EU CTIS, PMDA, EFSA-curcumin, TGA** not searched.
10. **Full text:** every claim is from abstracts (+ registry JSON). Full text of 40000988, 42682876, 42581651, 42545685 not read.
11. **Sarcoma-specific:** no human study of any compound in round-cell sarcoma; DepMap CIC-DUX4 split not run.
12. **NCT03468075 results** (terminated, results posted) not read.

**Red-team (one pass).** *Load-bearing assumption:* that healthy-volunteer piperine/berberine/quercetin PK transfers to a
patient on IV chemotherapy with altered hepatic function — if not, §4.1 magnitudes do not transfer. *Disconfirmation:* the
strongest published evidence against a *large* effect is the quercetin–midazolam/talinolol data (in-vitro inhibitor produced
induction-direction trends), the aprepitant PK null, the curcumin PBPK (<1.5×) and the curcumin–vincristine RCT (no excess
neurotoxicity, fewer VIPN) — I searched for these as hard as for the supporting data and they are reported. *Alternative
outside V1:* the best explanation for any beneficial-looking human signal from these compounds is host-biology/placebo-nocebo
and healthy-user bias (host-biology layer, ADR-0005), not a V1 mechanism. *Flip test:* if piperine's chronic effect is
induction, the *direction* of §4.1 flips for prodrug activation — the entry is tagged **exposure-duration-contingent.** *Steer
audit:* the brief and the V1 lead's message steered toward piperine/CYP3A4 against the prodrugs; I treated it as a hypothesis —
the human data support a moderate P-gp/CYP3A4 effect for *other* substrates, and **do not** support any specific claim about
ifosfamide or cyclophosphamide.

---

## 12. Tooling record

- **Grounding (OpenMed NER): RAN**, team `v1-supplement` (valid; `pharma_detection_superclinical` + `chemical_detection_pubmed`;
  weights cached, exit 0; 57 entities; confidence 0.69–0.96). All **compound and drug names** were recognised (lowest: *Nigella
  sativa* 0.69). **Not recognised by this team's chemical/pharma models:** CYP3A4, CYP2B6, CYP2C9, CYP2C8, P-glycoprotein, PXR,
  GPX4, BACH1, NRF2, SLFN11 (genes/proteins) and Ewing sarcoma, CIC-DUX4 sarcoma, small round cell sarcoma, soft-tissue
  sarcoma, osteosarcoma (diseases) — a model-scope gap, **not** evidence these are non-standard terms. Entity file and TSV:
  `/tmp/v1supp_entities.txt`, `/tmp/v1supp_grounding.tsv` (not written to the repo, per the one-file rule).
- **Research-assist `entail`: RAN** (12 claim–abstract pairs, DeBERTa-v3 NLI). 8 entailment, 2 contradiction (both on
  deliberately false claims: curcumin→vincristine neurotoxicity; curcumin→docetaxel ORR improvement), 2 neutral (CARET, TQ
  CYP2C9). **I re-read all of them against the abstracts:** the two contradictions and two neutrals are explained by my claim
  wording or the model; the **S0221 "statistically significant" entailment was wrong** (§1). No `[VERIFY]` was cleared by a score.
- **`rank`: NOT RUN** — retrieval was targeted (`pubmed_fetch`, ~40 queries, all real NCBI records; the Era-A wrong PMIDs were
  found by UID lookup); reading order was set by hand. This is a choice, not an exit-3 failure.
- **`pubmed_fetch`: RAN, exit 0.** Registries: ClinicalTrials.gov API v2 and openFDA, 2026-12-26.

---

## 13. `[VERIFY]` register (claims that must not enter a protocol version as written)

Etoposide/doxorubicin substrate status labels · cyclophosphamide/ifosfamide 4-hydroxylation enzyme assignment · curcumin
cell-active 5–20 µM and EGCG 10–50 µM figures · EGCG/quercetin/apigenin/luteolin/fisetin/genistein mismatch ratios · v3's
"~4.9 µM" Shoba serum figure · liposomal-ascorbate Cmax/AUC and oral ceiling (v3 sources not reopened) · TQ
serum non-detect (PMC10671713) · NIH ODS upper limits (D, Se, Zn, C) · 40000988 full text · NCT03508726 registry dose label ·
Minnelide/triptolide toxicity statement · NCT03468075 results · NCT06080841 current status · any EMA/EU status.

---

## 14. Verified citation index (PMIDs resolved against NCBI 2026-12-26; abstract read unless noted)

**Interaction/PK:** 27981349 · 27776366 · 17963429 · 16767797 · 1815977(title only) · 12130727 · 23707768 · 28948673 · 21333639 ·
9619120 · 21413691 · 17433521(title) · 15476675(title) · 21506134(title) · 22512082(title) · 33733472 · 29989011 · 42555833 ·
42744850 · 25988261 · 24472704 · 16541194 · 19370549 · 18950181 · 21816223 · 22985909(title) · 10692561 · 11503007 · 36882147 ·
16012330(title) · 42484904 · 43006227 · 42964084 · 43047311 · 35716539.
**Trials/clinical:** 40000988 · 39286738 · 39223927 · 28349493(title) · 42682876 · 42545685 · 43014140 · 30415629(title) · 41197185 ·
25848948(title) · 39861409 · 26051348 · 32625874 · 43050827 · 9816216(title) · 8127329(title) · 8602180 · 29889248 · 15812073 ·
19066370 · 21990298(title) · 42581651 · 29376219 · 42909097 · 31855498 · 21177425 · 21953120 · 18505970 · 18623084(title).
**Preclinical/mechanism:** 18829561 · 41974524 · 24477002 · 26446958 · 26466563(title) · 31257023 · 42265088 · 19190249 · 21907927 ·
26181186 · 42865994 · 42598195 · 42302177 · 42972022.
**Withdrawn — do not cite for support:** 38910277.
**Registry (ClinicalTrials.gov API v2 / openFDA, 2026-12-26):** NCT03508726 · NCT03468075 · NCT04634227 · NCT04877587 ·
NCT01125449 · NCT06431932 · NCT07195318 · NCT07450807 · NCT02195232 · NCT00917735 · NCT00689195 · NCT06080841 · FDA ascorbic acid
injection label.

*Research simulation only. Not medical advice, not a protocol, not a second opinion. Perishable statuses are stamped
2026-12-26 and must be re-verified before external use.*
