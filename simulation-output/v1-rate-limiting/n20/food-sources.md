# V1 Rate Limiting — Food Sources · Night 20 (run N=20) · G1/S axis (CCNE1 / CDK2 / WEE1 / CHK1)
## Sub-agent role: Food Specialist · Output for: V1 Lead reconciliation · Date: 2026-12-30

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation, and NOT about any individual.** The unit of analysis is a **disease
> phenotype** (`SCOPE.md`, normative). Nothing here assesses anyone's regimen, produces a dose, frames a
> food as helping / neutral / harmful **for a person**, or tells anyone to start, stop, delay, substitute,
> sequence or time anything. Documented interactions are cited as published pharmacology, never applied to a
> medication list. A question about a real regimen belongs with the treating oncologist and hospital
> pharmacist, who hold the medication list, organ function, cycle timing and authority to act.

**Summary.** Which **whole-food constituents** have a published, molecularly-resolved effect on the
cyclin E1 / CDK2 / G1-S axis or on WEE1 / CHK1, at what concentration and in what matrix, how far that sits
from a food-achievable plasma concentration, and — for each — whether it would BLUNT, PROTECT or leave
UNTOUCHED the alkylator response of a chemo-responsive round-cell sarcoma. **Excludes** supplement-form
dosing and formulation PK (Supplement / Bioavailability specialists), re-derivation of anything night 18
already holds (§3 phenotype lens, §3a `L-V1-POLYPHENOL-EXPOSURE-DROP`, §3c piperine per-enzyme, the
curcumin–cyclophosphamide row — **cited, not redone**), and any wet or in-silico computation (none was run).

**Confidence: medium that the picture is right; low on every individual number.** The central answer is an
*absence at food-achievable exposure* plus a *presence in cell lines at 10–1000× higher concentrations*;
every mechanism below was read **at abstract level** (open full text for two papers only), and for four
candidates the effect concentration is **not stated in the abstract** and is tagged `[VERIFY]`.

---

## 0. The answer, first

**Is there a food constituent with a real G1/S or WEE1/CHK1 mechanism at food-achievable exposure? Not
found.** Stated as a claim about the search (ADR-0026), not about the world: *no candidate surfaced in
PubMed (queries listed in §9) that combines (a) a molecularly-resolved effect on cyclin E1, CDK2, WEE1, CHK1,
ATR or ATM **and** (b) a documented human plasma or tissue concentration within ~10× of the effect
concentration. Not searched: ChEMBL/BindingDB binding data, DrugBank, Embase, bioRxiv/medRxiv, patents, any
food-composition database, and every primary full text that is paywalled.*

What **does** exist is more interesting than a flat zero, and the lead should have all three pieces:

1. **Real, molecularly-resolved cell-line mechanisms exist for seven food constituents** (§2) — but **all
   are at ≥ ~5–30 µM in cell culture**, against human plasma at **~0.1–3 µM total** (mostly conjugates).
   **The mismatch is the finding.** The best case is resveratrol at ~4× (single highest supplement-scale
   dose) — and its tissue data point the other way (§2, row B).
2. **The mechanism most specific to the axis is not carried by the molecule that reaches plasma.** Indole-3-
   carbinol (I3C) disrupts cyclin E processing by inhibiting neutrophil elastase (Ki ≈ 12 µM, PMID
   **19064917**) — and that paper shows its dimer **DIM does not**; in a human phase I trial **I3C was not
   detectable in plasma and only DIM was** (PMID **17164373**). **The active species is absent
   systemically.**
3. **For this phenotype the axis is a net HAZARD-prone direction, not an opportunity.** Most of the
   G1/S-active food constituents work by **imposing G1 or S-phase arrest** (I3C, curcumin, EGCG, sulforaphane,
   retinoids, 1,25-vitamin D). In a tumour whose chemo-response requires cycling cells (`CASE-BASELINE.md` §4;
   `L-SV-01`, PMID **32109375**) **that is the class of effect the lens exists to flag.** The only entry that
   goes the other direction — *abrogating* a checkpoint — is **caffeine** (§2, row F), and its alkylator
   behaviour is **UNEXAMINED**.

**Driver-contingency, stated once.** The *rationale* for targeting this axis is **driver-contingent**:
CIC::DUX4 → `CCNE1` → compromised G1/S → WEE1 dependence (PMID **35315355**, *JCI Insight* 2022, abstract
read live 2026-12-30; restated in PMID **40760094**) is a **CIC-DUX4 result**, live on D1 + D2 (~0.42) and
**unexplained under D4** (~0.31). `CCNE1`'s elevation was shown fusion-**dependent** on knockdown (`K-47-E1`,
night 18) — so it is **not** a fusion-agnostic node. **But the HAZARD is fusion-agnostic**: it follows from
the alkylator-CR phenotype itself, whichever driver is true. One datum cuts toward the index phenotype and
is **new to this file**: PMID **38703529** (*Ann Diagn Pathol* 2024, abstract read live) reports cyclin E1
IHC high in **80% of CIC-rearranged (n=5), 61.5% of *unclassified* EWSR1-/CIC- (n=13)** and **4.5% of Ewing
(n=22)** small round cell tumours. **n is tiny, but the unclassified arm is the closest published match to a
"fusion-negative, CIC-like" tumour and it is elevated** — flagged for the lead, not claimed.

---

## 1. Food-level table (schema)

Serving language is the **culinary unit in which the food is eaten — descriptive, not a recommendation, and
carrying no mg figure**. "Bioactive form" names what is actually present on the plate vs. what the cell
studies used. Where a food source is shared with an earlier night, the V1 context file and
`n18/`, `v6/food-sources.md` are authoritative.

| Compound | Best food source | Realistic serving | Preparation note | Bioactive form |
|---|---|---|---|---|
| **Indole-3-carbinol (I3C) / DIM** | Cabbage, Brussels sprouts, broccoli, kale, cauliflower (as glucobrassicin) | A side-dish portion of raw or lightly-cooked cruciferous vegetable | **Needs myrosinase** (chop/chew; boiling inactivates it and leaches glucosinolates into the water). In stomach acid I3C self-condenses to **DIM** and oligomers | Plate: **glucobrassicin**. Cell studies: **I3C itself**. **Plasma: DIM only** (PMID 17164373). The elastase mechanism is I3C-specific, **not DIM** (PMID 19064917) |
| **Sulforaphane (SFN) / PEITC** | Broccoli sprouts (SFN, from glucoraphanin); watercress (PEITC, from gluconasturtiin) | A garnish-to-small-salad portion of sprouts; a bunch of watercress | Chop and **let stand** so myrosinase acts **before** heat; heat first = little conversion | Plate: glucosinolate. Cell studies: **free SFN / PEITC**. Plasma: isothiocyanate-**GSH/NAC conjugates** (PEITC-NAC is the form fed to mice in PMID 15016658) |
| **Resveratrol** | Grape skin, red wine, peanuts (skin-on), some berries | A handful of grapes or peanuts | Skin-on; stability falls with light/oxidation. *(Wine is alcohol — see §6 interaction screen; not a "food source" in the sense this file endorses.)* | Plate: trans-resveratrol + piceid (glucoside). **Plasma/tissue: mono-sulfates and glucuronides, parent undetectable in human prostate tissue** (PMID 33675348) |
| **Curcumin** *(DONE n18 — cited, not redone)* | Turmeric root/powder | Culinary spice quantity | Fat-soluble; see `n18/bioavailability.md` for the Shoba 1998 caveat | Plate: curcuminoids; free curcumin ≥ ~500× below the in-vitro effect concentration (night 18 §3c) |
| **EGCG** | Green tea / matcha | A cup of brewed tea | Hot-water steep; catechins degrade with prolonged high heat | Plate: EGCG. **Plasma total ~0.17 µM** after tea (PMID 12376503, carried from n18) |
| **Quercetin** | Capers, red onion (outer layers), kale | Onion/caper as a condiment-to-side quantity | Glycosides in onion are better absorbed than aglycone supplements; cooking leaches into liquid | Plate: **quercetin glycosides**. **Plasma: glucuronides only; free aglycone not detected** (PMID 11361045, carried from v6) |
| **Caffeine** | Coffee, tea, cacao | Cups of coffee/tea | — | Methylxanthine, the same species in plate and plasma (the only candidate here for which that holds) |
| **Genistein** | Soy (tofu, tempeh, edamame, miso) | A serving of soy food | Fermented forms shift glycoside→aglycone | Plate: genistin (glycoside) → genistein; **plasma mainly glucuronide/sulfate conjugates, limited free aglycone** (PMID 42922451, review) |
| **Vitamin D → 1,25(OH)₂D** | Fatty fish, egg yolk, fortified foods, sun | — | **Food supplies 25(OH)D precursor; calcitriol is made endogenously** | Cell studies use **1,25D₃** at nM; circulating 1,25D is pM `[VERIFY — carried from v6, no source retrieved]` |
| **Retinoids (vitamin A)** | Liver, egg yolk (retinol); carrot, sweet potato, leafy greens (β-carotene) | — | **Preformed vitamin A has an upper intake limit — liver in particular can exceed it; β-carotene as a supplement raised lung-cancer incidence in smokers (ATBC PMID 8127329; CARET PMID 8602180)** | Cell studies use all-trans-RA at µM; RA is a minor metabolite of dietary retinol |
| **Orientin** *(weak — see §5)* | Passion-flower leaf, buckwheat, millet (C-glycosyl flavone) | — | — | Cell studies: orientin; no human PK retrieved |

---

## 2. Candidates — mechanism, concentration, mismatch, lens

**Lens definitions** (as used night 18): **BLUNT** = reduces the alkylator (CP/IFO) response; **PROTECT**
= preserves or enhances tumour kill; **UNTOUCHED** = a searched, tested null; **UNEXAMINED** = the axis was
never tested — a coverage state, **kept strictly apart from UNSUPPORTED** (a claim someone examined and
found wanting). **Normal-tissue protection is never counted as PROTECT.** Every call below is
**mechanism-predicted or cell-level, not measured in this tumour**, whose NRF2 / ALDH / CYP3A5 / SLFN11 / CCNE1
state is unmeasured. Every row is **Evidence in CIC-DUX4 specifically: None direct**, **Directness P3–P4**
(solid-tumour-with-named-mechanism or pathway-only) unless stated.

### A. Indole-3-carbinol (I3C) — cyclin E1 processing and the CDK2 complex

- **Mechanism (molecular).** I3C is a **non-competitive inhibitor of human neutrophil elastase, Ki ≈ 12 µM**,
  in a cell-free kinetic assay; in MDA-MB-231 it shifts cyclin E from the hyperactive **35 kDa low-molecular-
  weight form** to the **50 kDa full-length form**, and elastase siRNA mimics both the processing shift and the
  G1 arrest (PMID **19064917**, *PNAS* 2008). In MCF-7 it moves CDK2 from an active ~90 kDa complex to an
  inactive ~200 kDa complex containing 50/75 kDa cyclin E, **without changing p21/p27 or the inhibitory
  phosphorylation of CDK2** (PMID **15611077**, *J Biol Chem* 2005). **Tier: `Preclinical-Cell`.**
- **Concentration and matrix.** Ki ≈ 12 µM, cell-free. Cell-culture treatment concentrations are **not in the
  abstracts** → `[VERIFY]`. Matrix: human breast cancer lines only.
- **Concentration mismatch — blunt.** **Not computable as a fold, and that is the finding:** in a human
  phase I trial of 400–1,200 mg I3C, *"I3C itself was not detectable in plasma. The only detectable I3C-derived
  product was DIM,"* Cmax 61–607 ng/mL (≈ 0.25–2.5 µM; MW 246.3, my arithmetic), **and PMID 19064917 states
  DIM does not disrupt cyclin E processing.** Any food-level I3C exposure is therefore **luminal /
  gastric-acid-limited**, not systemic. (The trial used supplement-scale I3C — it is an upper bound on what a
  vegetable portion yields.)
- **Does the mechanism fit this tumour?** **Not shown.** Elastase-driven LMW-cyclin-E is a breast-cancer
  finding; whether CIC::DUX4-high `CCNE1` is processed to LMW forms, or whether sarcoma cells carry the
  elastase, is **unmeasured**.
- **Lens.** Alkylator limb **UNEXAMINED** (no I3C–cyclophosphamide/ifosfamide study found). **Imposes G1
  arrest** (the effect size reported is a "robust inhibition of CDK2 kinase activity as part of a G1 cell
  cycle arrest") ⇒ **HAZARD-by-mechanism** under the rule in the brief, **confidence 0.50** that a G1
  arrest *if imposed at the tumour* would blunt an alkylator response; **≤ 0.05** that a food-level intake
  imposes it, because the active molecule is not systemic.
- **Chemo screening (published pharmacology, not applied to anyone):** CYP3A4: not screened tonight · P-gp:
  not screened tonight · ROS-axis: not screened tonight · Other: I3C/DIM are AhR agonists (class knowledge,
  `[no direct citation; mechanism inferred from AhR-ligand literature]`) · Citation: none found in the PubMed
  queries of §9; **I3C × backbone was not searched**.

### B. Resveratrol — replication stress via nucleotide-pool depletion; and the one **direct Ewing-cell BLUNT datum**

- **Mechanism (molecular).** Genome-wide CRISPR screens place resveratrol's genetic-interaction profile **with
  hydroxyurea, a ribonucleotide-reductase inhibitor**: resveratrol and pterostilbene **deplete nucleotide
  pools, slow replication-fork progression and induce replicative stress**, independently of SIRT1 (PMID
  **32755594**, *Mol Cell* 2020). In U2OS and A549, S-phase arrest/senescence is **rescued by exogenous
  nucleosides** (PMID **28303009**, *Sci Rep* 2017, open full text read). **Tier: `Preclinical-Cell`.**
  **Why this matters for this axis:** a CCNE1-high / WEE1-dependent state is a **replication-stress-loaded**
  state (PMID 35315355); a second, independent source of low-level replicative stress is a mechanism-level
  *interaction candidate* — in either direction (§7, FH-20.1).
- **Concentration and matrix.** S-phase arrest/senescence in U2OS **only at ≥ 10 µM**; at **5 µM no effect in
  A549 or normal human fibroblasts**; 25–50 µM used for most readouts (PMID 28303009, full text).
  Mol Cell 2020 concentrations **not in the abstract** → `[VERIFY]`.
- **Concentration mismatch.** Meta-analysis of 84 human oral administrations (25–5,000 mg): **mean free
  resveratrol Cmax 31.07 ng/mL ≈ 0.14 µM** (MW 228.2, my arithmetic) vs ≥ 10 µM → **≈ 73×** (PMID
  **39557444**). The best published single-dose figure in this repository is **parent 2.4 µM at the highest
  dose tested** (PMID 17548692, carried from v6) → **~4× below 10 µM — at a supplement-scale acute peak with
  fast clearance, not a dietary level.** **Tissue is worse:** after a **dietary-achievable (5 mg)** dose,
  total [¹⁴C]-resveratrol species in human prostate were **0.08 pmol/mg**, **parent undetectable (sulfate and
  glucuronide dominated)**, and the authors conclude ≥10 µM *"exceeded the plasma maximum concentration"*
  and that doses ≤ 1 g *"may not have direct effects"* (PMID **33675348**).
- **Lens — and the strongest phenotype-relevant datum in this file.** In **three Ewing-sarcoma lines (WE-68,
  SK-ES-1, SK-N-MC)**, the SIRT1-activating compound SRT1720 **enhanced** etoposide- and vincristine-induced
  death while **resveratrol *inhibited* it**, validated by combination-index analysis; the authors write that
  *"dietary intake of the natural STAC resveratrol may be detrimental during chemotherapy of ES"* (PMID
  **26055805**, *J Cancer Res Clin Oncol* 2016; **abstract only — concentrations not stated, full text not
  retrievable (PMC copy is publisher-blocked) → `[VERIFY]`**). **Ewing family = P1, up-weighted under Era-B.**
  Tier `Preclinical-Cell`.
  - **Etoposide / vincristine limbs: BLUNT (candidate), confidence 0.55** that the in-cell effect is real
    (single paper, three lines, abstract-level); **≤ 0.10** that it transfers to a food-level exposure given
    the tissue data above. **Doxorubicin: indirect** — resveratrol with didox *sensitised* colorectal cells to
    doxorubicin and reduced P-gp activity (PMID 27841296, title-level only). **Alkylator limb (CP/IFO):
    UNEXAMINED** — no resveratrol–oxazaphosphorine study found.
  - **S-phase arrest is *not* the same hazard as G1 arrest** — cells held in S are *in* the phase the alkylator
    needs, but nucleotide-starved forks may alter how cross-link damage is processed. **Direction on an
    alkylator is genuinely unknown; I do not call it either way.**
- **Chemo screening:** CYP3A4: not screened · P-gp: reported to reduce P-gp activity with doxorubicin in CRC
  cells (PMID 27841296, title-level; **direction for tumour vs. normal-tissue exposure not worked out**) · ROS-
  axis: resveratrol acts as a pro-oxidant *and* antioxidant depending on context (PMID 28303009) — **not
  resolvable here** · Other: piperine did not significantly raise resveratrol Cmax (PMID 32868637, carried
  from v6) · Citation: as given.

### C. Sulforaphane (± PEITC) — CDK2 down, S-phase / mitotic arrest, **Nrf2**

- **Mechanism (molecular).** SFN raised p53 and p21 and **decreased CDK2 expression** with **S-phase arrest**
  in gastric cancer lines (PMID **33510228**, *Sci Rep* 2021, open full text read). In LNCaP, SFN causes a
  **mitotic** arrest and **induced p21 *protects* against it** (PMID 17513615). In a mouse PC-3 xenograft the
  PEITC-N-acetylcysteine conjugate **in the diet** raised p21/p27 and **reduced cyclins D and E**, lowered
  phospho-Rb and delayed G1→S (PMID **15016658**, *Carcinogenesis* 2004). **Tiers: `Preclinical-Cell`
  (gastric, LNCaP); `Preclinical-Animal` (PEITC-NAC, PC-3 xenograft).**
- **Concentration and matrix.** **5–10 µM, 48 h** for the p53/p21/CDK2 readouts in BGC-823 and MGC-803;
  **IC50 14.4 / 18.7 µM** — and **20.1 µM in the *non-malignant* gastric line GES-1**, i.e. **barely any
  selectivity window** (PMC7843980, PMID 33510228). PEITC-NAC mouse diet **8 µmol/g** (PMID 15016658).
- **Concentration mismatch.** In a human trial, oral broccoli sprout extract raised median plasma sulforaphane
  by **120 / 206 / 655 ng/mL** at three escalating daily amounts (50 / 100 / 200 µmol) — **≈ 0.7–3.7 µM** (MW
  177.3, my arithmetic) — with **skin 0.0 / 3.1 / 34.1 ng/g** (PMID **29691233**); **the abstract does not say
  whether "sulforaphane" is free or total metabolites → `[VERIFY]`**, and these are **supplement-scale
  extract amounts, not a portion of sprouts**. Best case vs the 5–10 µM effect: **~1.4–14× below, at the
  highest tested amount, total-metabolite basis.** A second human study found **sprouts delivered ~3×
  the metabolites of the extract** and **no dose response in HO-1, HDAC activity or p21** in that sample (PMID
  **25522265**) — i.e. the *human* pharmacodynamic readouts did not move.
- **Lens.** **Alkylator limb: BLUNT (candidate), mechanism-only, confidence 0.30** — via Nrf2/ALDH3A1, **carried
  from night 18 §3 and not re-derived**. **Doxorubicin: PROTECT (candidate)** from two rodent breast models
  (night 18). **The cell-cycle component specifically is UNEXAMINED** against an alkylator. SFN imposes an
  **S/G2-M** (not G1) arrest in the cited lines, so the pure "G1 hold" hazard does not apply as written —
  **but the low selectivity (GES-1 vs tumour) and p21-dependent arrest recovery mean an arrest of normal and
  tumour cells alike, which this lens does not credit.** The class mechanism and compound data conflict
  (night 18 §3) and that conflict stands.
- **Chemo screening:** CYP3A4: not screened tonight · P-gp: not screened tonight · ROS-axis: **Nrf2 activator —
  class concern at pharmacological exposure; whole-food level not established** · Other: see night 18 · Citation:
  night 18 §3.

### D. Curcumin — cyclin E proteasomal degradation (**DONE n18; one new G1/S line only**)

- **Mechanism.** Curcumin down-regulates cyclin E **through a ubiquitin-dependent proteasomal route** (reversed
  by lactacystin and ALLN), up-regulates p21/p27/p53, lowers Rb, and accumulates cells in G1, across prostate,
  breast, leukaemia/lymphoma, head-and-neck and lung lines (PMID **17240359**, *Biochem Pharmacol* 2007).
  `Preclinical-Cell`. Effect concentrations not in the abstract → `[VERIFY]`. In an **Ewing-family-labelled**
  line (SK-NEP-1; note this line is historically Wilms-derived and was later re-identified — **line identity
  `[VERIFY]`**), curcumin caused cell-cycle arrest/apoptosis at **IC50 ≈ 4 µM** (PMID 19859844).
- **Mismatch and lens: NOT redone — see night 18 §3 and §3c.** The salient fact to carry: **PMID 12097302 —
  dietary curcumin inhibited cyclophosphamide-induced tumour regression in vivo** (`Preclinical-Animal`,
  human breast-cancer xenograft; the 1 µM in-vitro blunting concentration is documented as reached in Phase I
  chemoprevention trials per that abstract, yet night 18 puts free curcumin ≥ ~500× lower). **This is the
  *only* in-vivo alkylator datum in the V1 tier and it sits on the same G1/S-relevant molecule** — so for the
  CCNE1 axis, curcumin is a **BLUNT (alkylator, in vivo)** entry on **two independent routes** (ROS/JNK blockade;
  cyclin-E degradation with G1 accumulation). **Confidence 0.60 for the hazard in the animal; ≤ 0.10 at a
  food-level (spice) exposure.**

### E. EGCG — cell-free CDK2/CDK4 inhibition and G1 arrest

- **Mechanism.** In MCF-7, **30 µM EGCG** arrested cells in G1, shifted Rb to the hypophosphorylated form,
  reduced cyclin D1/E "slightly", **inhibited CDK2 and CDK4 kinase activity in a cell-free immunocomplex assay
  in a dose-dependent manner**, and induced p21 (with p53) and p27 (PMID **10462699**, *J Cell Biochem* 1999).
  `Preclinical-Cell`.
- **Mismatch.** **30 µM vs plasma total EGCG ≈ 0.17 µM** after green tea (PMID 12376503: Cmax 77.9 ng/mL,
  MW 458.4, my arithmetic) → **≈ 176×**, and plasma "total" includes conjugates.
- **Lens.** **Imposes G1 arrest ⇒ HAZARD-by-mechanism**, but at ~176× above achievable exposure the hazard is
  a statement about a cell plate. Night 18 §3 already records **EGCG: UNTOUCHED\* on the alkylator limb, a
  BLUNT (candidate) arm via NRF2, and a human, absorption-side BLUNT (`L-V1-POLYPHENOL-EXPOSURE-DROP`, PMID
  43009441)** — **not redone; transfer ≤ ~0.10 to the IV backbone.** The 1999 paper adds no alkylator datum:
  **UNEXAMINED** for the G1/S mechanism specifically.

### F. Caffeine — **ATM/ATR kinase inhibition; the only candidate that goes the other way**

- **Mechanism (molecular).** Caffeine **inhibits the catalytic activity of both ATM and ATR** in kinase assays
  "at drug concentrations similar to those that induce radiosensitization"; caffeine-treated A549 cells
  irradiated in G2 **fail to arrest and enter mitosis**; **hChk1 itself was "only marginally suppressed"**
  (inhibited potently by UCN-01) (PMID **10485486**, *Cancer Res* 1999). So its route to the G2/M checkpoint is
  **upstream (ATR/ATM), not WEE1 and not CHK1 directly.** `Preclinical-Cell`. A 2025 narrative review repeats
  the "ATR–Chk1 pathway inhibition" framing (PMID 40650030, abstract-level; **not independent evidence**).
- **Concentration and matrix.** **The abstract gives no number**; the IC50s are recalled to be in the
  **millimolar** range but **I could not retrieve them → `[VERIFY]`**. Human plasma after coffee: **no PK
  anchor was retrieved tonight → `[VERIFY]`** (my two PubMed attempts returned sports-science and CYP-probe
  papers). **I will not state a fold-mismatch for want of two numbers; I state that it is the *only* entry
  whose plate species equals its plasma species and whose mismatch is therefore purely a concentration one.**
- **What the sarcoma literature actually is — and is not.** "Caffeine-potentiated chemotherapy" is a
  Japanese orthopaedic-oncology practice using **intravenous/intra-arterial caffeine with cisplatin ± doxorubicin**:
  clear-cell sarcoma, n=5 (PMID 22041928); a **desmoplastic small round cell tumour** single case report,
  complete disappearance (PMID **20944167**); a high-grade soft-tissue sarcoma series (PMID 17972506, title-level).
  **All uncontrolled, unregistered, with a pharmacological route and a platinum/anthracycline backbone — not an
  alkylator, not oral dietary intake.** I assign **no tier above `Mechanistic`** to any transfer from them.
  Caffeine citrate + cisplatin was synergistic in osteosarcoma/fibrosarcoma lines and mice, **with G0/G1
  arrest reported for the combination** (PMID 31307409) — i.e. **the same compound is reported to both
  abrogate a checkpoint and impose a G0/G1 arrest, depending on matrix**.
- **Lens.** **Alkylator limb: UNEXAMINED** — my one search for caffeine × cyclophosphamide/ifosfamide/
  4-hydroperoxycyclophosphamide returned nothing relevant (§9). On mechanism alone (ATR/ATM abrogation
  *removes* a brake rather than imposing one), the predicted direction is **PROTECT (candidate), confidence
  0.25**, **assumption-contingent on the tumour actually being checkpoint-dependent** — which is exactly the
  PMID 35315355 claim, itself a CIC-DUX4 result. **A hazard flag nonetheless:** ATM/ATR inhibition would also
  impair the cell's own response to crosslink damage in the *tumour*, which is the intended direction, **and in
  normal proliferative tissue, which is not credited.**
- **Chemo screening:** CYP3A4: **caffeine is a CYP1A2 substrate, not a backbone-enzyme issue** `[no direct
  citation; class knowledge — not looked up tonight]` · P-gp: not screened · ROS-axis: not screened · Other:
  **the DSRCT and clear-cell reports used IV caffeine with cisplatin/doxorubicin — not the VDC/IE backbone** ·
  Citation: as given. **Caffeine × ifosfamide/cyclophosphamide: no source found — say so, don't extrapolate.**

### G. Quercetin — **the only food constituent with a published WEE1 effect, and it is an *expression* effect in the wrong tumour**

- **Mechanism (molecular).** In radioresistant NSCLC cells, WEE1 is up and **miR-16-5p is down**; quercetin
  **raises miR-16-5p and lowers WEE1**, a dual-luciferase assay confirms miR-16-5p **directly targets WEE1**,
  and WEE1 over-expression or a miR-16-5p inhibitor **reverses** the radiosensitisation (PMID **32027086**,
  *IUBMB Life* 2020). `Preclinical-Cell`. **This is the only WEE1 link to a dietary compound I found, and it
  is an indirect, transcript-level, microRNA-mediated one, not enzyme inhibition.**
- **Concentration and matrix.** Quercetin concentrations are **not in the abstract** → `[VERIFY]`. Matrix:
  NSCLC lines; radiation (not an alkylator).
- **Mismatch.** **Free aglycone is not detectable in human plasma after oral intake — only glucuronides** (PMID
  11361045, carried from v6). In **Ewing-family cells the anti-proliferative IC50 was 85.5 ± 53.1 µM** (vs
  6.9 µM neuroblastoma) with a "moderate" doxorubicin-sensitising effect (PMID **17680992**) — **the Ewing
  line is the *less* sensitive of the two.** Fold-mismatch **not computable (no detectable free species)**.
- **Lens.** Lowering WEE1 expression is *WEE1-inhibitor-like*; in a **WEE1-dependent** tumour (PMID 35315355)
  that predicts **sensitisation**, i.e. **PROTECT (candidate), confidence 0.20**, **doubly contingent** (on the
  tumour's WEE1 dependence, which is a CIC-DUX4 result, and on a transcript effect surviving at achievable
  exposure). **Alkylator limb: UNEXAMINED.** Doxorubicin: moderate sensitisation in Ewing cells (cell-level).
  **A WEE1-lowering agent in a tissue that needs WEE1 for tolerability is also a normal-tissue question this
  lens does not credit.**
- **Chemo screening:** CYP3A4/P-gp: rat data in v6 (oral etoposide AUC +43–53%, PMID 19414395, **oral not IV**);
  a 2026 systematic review (PMID 42827146, abstract) finds clinically significant interactions **only for a
  limited set of substrates — CYP2C9, CYP2E1, P-gp** · ROS-axis: not screened tonight · Other: Topo II activity
  in cell-free assays is a class flag (checklist §6) — **flag and stop** · Citation: as given.

### H. Genistein — **activates, rather than removes, the G2/M checkpoint**

- **Mechanism.** In HO-8910 ovarian cells genistein caused DNA damage, **activated ATM/ATR → Chk1/Chk2 → inactivated
  Cdc25C/Cdc25A → inactivated Cdc2**, producing G2/M arrest (PMID **19732843**, *Cell Biol Int* 2009).
  `Preclinical-Cell`. **Concentration not in the abstract → `[VERIFY]`.** Plasma isoflavones are mostly
  conjugates with limited free aglycone (PMID 42922451).
- **Why it belongs here.** This is the **mirror image of WEE1/CHK1 inhibition**: it *engages* the checkpoint a
  WEE1-dependent tumour needs. **I flag it as an arrest-imposing entry (G2/M) — the same family of effect as
  the G1 hazards above — and as directionally opposite to the WEE1 hypothesis.** In Ewing xenografts genistein
  + fenretinide increased apoptosis (PMID 21822457; no cell-cycle or alkylator data).
- **Lens.** **UNEXAMINED** on the alkylator limb; **imposes an arrest** ⇒ hazard flag, confidence 0.35
  (mechanism-level; **genistein is also a cell-free Topo II poison per the checklist, §6 — flag and stop**).

### I. Hormonal / vitamin entries — **vitamin D (1,25D₃) and retinoids — direct round-cell data, and both are sobering**

- **1,25(OH)₂D₃ in primary bone tumours (PMID 42598195, 2026).** Across osteosarcoma (MG-63, SaOS-2),
  chondrosarcoma and **Ewing (RD-ES)** lines, **all expressed VDR and showed VDR nuclear translocation; RD-ES
  viability did not change; only MG-63 accumulated in G1 — and 1,25D₃ *reduced* the apoptotic fraction in the
  osteosarcoma lines by 18–30%.** Concentration **not in the abstract → `[VERIFY]`**; v6 carries 50–200 nM
  calcitriol vs circulating pM (**~500–2,000×, `[VERIFY]`**). `Preclinical-Cell`. **A negative in the one
  Ewing line tested, with an *anti-apoptotic* signal elsewhere. Lens: G1 accumulation + reduced apoptosis ⇒
  BLUNT (candidate, mechanism-only), confidence 0.25; alkylator UNEXAMINED.** Night 18 already lists vitamin D
  as `UNTOUCHED*`; **this datum is a reason that label is a coverage state, not a clearance.**
- **Retinoic acid in Ewing SK-ES-1 (PMID 38785514, 2024):** RA raised **p21 / CDKN1A**, lowered SOX2, reduced
  viability and tumour-sphere formation; **RA in this cell line is a p21-induction / G1-axis effect.**
  Concentration `[VERIFY]` (µM-range typical; **not stated in the abstract**). **Lens: UNEXAMINED on the
  alkylator; imposes a p21-mediated hold ⇒ hazard flag, 0.30.**
  **Harm counter-example, load-bearing:** supplemental β-carotene raised lung-cancer incidence in smokers
  (ATBC 8127329; CARET 8602180, RR 1.28, 1.04–1.57) — **"natural" is not "safe", and a retinoid pathway is
  not a food recommendation.**

---

## 3. WEE1 and CHK1 — the direct question, answered on its own

| Target | What I found | What it is not |
|---|---|---|
| **WEE1** | **Quercetin → miR-16-5p → WEE1 expression ↓ (PMID 32027086)** — NSCLC, radiation. A **WEE1 inhibitor's food effect** is published (adavosertib exposure −6% AUC / −16% Cmax with a high-fat meal, *"can be administered without regard to meals"*, PMID 32556602) — **drug pharmacology, not a dietary effect on WEE1.** | **No dietary compound with a documented direct WEE1 enzyme-inhibition result.** Curcumin ± the WEE1 inhibitor MK-1775 in oropharyngeal lines (PMID 38677772) is an *additive-effect* observation in cells, **not a WEE1 mechanism of curcumin** |
| **CHK1** | **Caffeine: CHK1 only marginally inhibited; ATM/ATR potently (PMID 10485486).** **Genistein *activates* CHK1/CHK2 (PMID 19732843).** | **A docking-predicted food flavonoid CHK1 inhibitor did not survive its own assay:** *amentoflavone and ochnaflavone, top docking hits against CHK1 (GNINA −12.0 / −12.2 kcal/mol, better than ATP), had **IC50 > 30 µM** and no ATP-site poses once nucleotide was present* (PMID **43191504**, 2026; not a staple-food compound). **Docking is not binding**, and the same caution applies to orientin (§5) |
| **CCNE1 / cyclin E1** | I3C (processing, PMID 19064917), curcumin (degradation, 17240359), PEITC-NAC in mouse (reduced cyclin E, 15016658), EGCG (slight reduction, 10462699), orientin (docking + expression, 42303079) | All **at µM concentrations in cell lines**; **none** tested in a CIC-DUX4, Ewing or CCNE1-amplified-and-WEE1-dependent background |

---

## 4. Phenotype-lens summary (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED), one row per candidate

| Candidate | Alkylator limb (CP / IFO) | Other limbs | Arrest imposed? | Call confidence | Basis |
|---|---|---|---|---|---|
| **I3C / DIM** | **UNEXAMINED** | not screened | **G1** | hazard-by-mechanism **0.50**; food-level **≤ 0.05** | 15611077, 19064917, 17164373 |
| **Resveratrol** | **UNEXAMINED** (direction unknown; S-phase slowing) | **VCR / ETO: BLUNT (cand.)** in 3 Ewing lines | S | in-cell **0.55**; food-level **≤ 0.10** | **26055805** (abstract), 32755594, 33675348 |
| **Sulforaphane / PEITC** | **BLUNT (cand.), mechanism-only** (night 18) | DOX **PROTECT (cand.)** (night 18) | S / M | **0.30** | 33510228, 29691233; night 18 §3 |
| **Curcumin** | **BLUNT — in vivo** (12097302) | DOX BLUNT (cell) | G1 | **0.60** (animal); food-level **≤ 0.10** | night 18 §3; 17240359 |
| **EGCG** | **UNTOUCHED\*** + NRF2 BLUNT (cand.) arm (night 18) | VCR PROTECT (cand.) (night 18) | G1 | exposure-hazard (human, absorption) carried | 10462699; 43009441 (night 18 §3a) |
| **Caffeine** | **UNEXAMINED** | cisplatin/DOX: PROTECT in IV sarcoma reports (uncontrolled) | **none — abrogates**; G0/G1 reported with cisplatin (31307409) | **0.25** (PROTECT cand.), **assumption-contingent** | 10485486, 20944167, 31307409 |
| **Quercetin** | **UNEXAMINED** | DOX: moderate sensitisation in Ewing cells | not shown | **0.20** (PROTECT cand.), **doubly contingent** | 32027086, 17680992 |
| **Genistein** | **UNEXAMINED** | not screened | **G2/M (checkpoint-engaging)** | hazard flag **0.35** | 19732843, 21822457 |
| **1,25-vitamin D** | **UNEXAMINED** (night 18: `UNTOUCHED*`) | — | **G1** (MG-63), none in Ewing RD-ES | **0.25** | 42598195 |
| **Retinoic acid / retinoids** | **UNEXAMINED** | — | **p21-mediated** | **0.30** | 38785514 |
| **Orientin / fisetin / lycopene / DADS-DATS** | **UNEXAMINED** (not UNSUPPORTED) | — | G0/G1 (orientin), G2/M-mitotic (DATS) | not called | §5 |

**Hazard statement, stated plainly.** *Any food constituent that **imposes** G1 arrest in a tumour whose
alkylator response requires S-phase entry is a HAZARD however good its cyclin-E/CDK2 mechanism looks. Tonight
that describes I3C, curcumin, EGCG, 1,25D₃ and retinoids **in vitro**; it does not describe them **at
food-achievable exposure**, where the mismatch (§2) means the arrest is not expected to occur. The symmetry
night 18 recorded for curcumin (the blunting risk and the efficacy rationale fail the same exposure test —
FH-18.2) applies to every row here, and is why neither the benefit nor the hazard should be quoted without its
fold-mismatch.*

---

## 5. Found, read, and deliberately not carried as candidates

- **Orientin** (PMID 42303079, 2026): docked to CDK2/CCNA2/CCNE1/CCNE2 (−9.1 / −7.5 / −7.2 / −8.3 kcal/mol),
  IC50 **24.3 / 39.3 µM** in two gastric lines, G0/G1 arrest, **down-regulated CDK2, CCNE1, CCNE2 expression**,
  senescence markers, and a mouse xenograft effect. **Docking energies are predictions; PMID 43191504 shows
  the docking→assay failure rate on this exact axis.** No human PK retrieved. Tier `Preclinical-Cell` /
  `Preclinical-Animal`; **not ranked.**
- **Fisetin:** the only CDK2 hit was **synthetic fisetin analogs** (PMID 33450548) with docking-guided design;
  **no fisetin-itself G1/S mechanism and no human PK were retrieved.** `UNEXAMINED`, not `UNSUPPORTED`.
- **Diallyl trisulfide / disulfide (garlic):** G2/M and mitotic arrest, ROS-mediated, in several lines (e.g.
  PMIDs 31617531, 38254868 — titles only). **No WEE1/CHK1/CDC25 molecular readout in the ten records returned.**
- **Lycopene:** one hit touches Skp2 down-regulation with other agents (PMID 21598989, title-level); **no
  cyclin E1 / CDK2 mechanism retrieved.**
- **Butyrate, omega-3, selenium, zinc, berberine, apigenin, luteolin, kaempferol:** **not searched for G1/S or
  WEE1 tonight** — absence of a finding here is **not** an absence of a literature. (Kaempferol × Ewing exists —
  PMID 41102786, title-level, via miR-26b-5p/FAM98A — and is **not** a G1/S mechanism.)
- **Dietary patterns (fasting, fasting-mimicking, caloric restriction):** outside the constituent question;
  recorded as **UNEXAMINED** here. (Titles only: PMIDs 43061887, 36863257 — the latter reports FMD
  *synergising* with ferroptosis against quiescent chemo-resistant cells, an item for the persister-reservoir
  thread, not this one.)

---

## 6. Chemo-interaction screen — summary line per candidate (published pharmacology, not applied to anyone)

```
I3C/DIM       — chemo screening: CYP3A4: not screened | P-gp: not screened | ROS: not screened | Other: AhR ligand [no direct citation; class knowledge] | Citation: none retrieved; I3C × backbone NOT SEARCHED
Resveratrol   — chemo screening: CYP3A4: not screened | P-gp: reduced P-gp activity w/ DOX in CRC cells (27841296, title) | ROS: pro-/antioxidant context-dependent (28303009) | Other: ETO/VCR BLUNT in Ewing cells (26055805, abstract) | Citation: as given
Sulforaphane  — chemo screening: CYP3A4: not screened tonight | P-gp: not screened tonight | ROS: Nrf2 activator (class concern, night 18) | Other: DOX PROTECT cand. in 2 rodent models (night 18) | Citation: night 18 §3
Curcumin      — chemo screening: see night 18 §3, §3c (CP BLUNT in vivo 12097302; CYP2B6 IC50 24.5 µM; P-gp) | Citation: night 18
EGCG          — chemo screening: OATP1A2/2B1 uptake inhibition lowers ORAL drug exposure in humans (43009441, 29480324); IV backbone transfer ≤ ~0.10 (night 18 §3a) | Citation: night 18
Quercetin     — chemo screening: P-gp/CYP3A inhibition rat, oral ETO AUC +43–53% not IV (19414395, carried) | CYP2C9/2E1/P-gp clinically significant for a limited set (42827146, abstract) | ROS: not screened | Other: cell-free Topo II class flag — flag and stop | Citation: as given
Caffeine      — chemo screening: CYP1A2 substrate [no direct citation; class knowledge] | ATM/ATR inhibitor (10485486) | Other: IV-caffeine sarcoma reports used cisplatin/DOX, not the backbone (22041928, 20944167) | Caffeine × IFO/CP: none found in PubMed query of §9
Genistein     — chemo screening: Topo II poison class flag (checklist §6, flag and stop) | ATM/ATR→CHK activation (19732843) | other axes: not screened tonight
```

**"Not screened" is not "no interaction."** The sources checked were the PubMed queries of §9 only. **Not
searched: DrugBank, PubChem, FDA/EMA labels, NCCN.** Axis 9 (exposure-lowering, OATP) is carried from night
18 for EGCG only; **it was not screened for the other candidates tonight**, and the declared bound travels
with it (**0.85 real; 0.20 → ≤ ~0.10 for transfer to the IV backbone; oral etoposide in relapsed Ewing — PMID
39713774 — keeps one cell open**).

---

## 7. Forward Hypotheses

### `[Forward Hypothesis] FH-20.1 — resveratrol-type replicative stress and CCNE1-driven replication stress are *additive-to-synergistic or antagonistic* depending on whether nucleotide supply or origin firing is limiting; the Ewing-cell BLUNT datum (PMID 26055805) is the antagonistic arm`

**Statement.** In a CCNE1-high, WEE1-dependent background (PMID 35315355), an **independent source of
low-level replicative stress** (nucleotide-pool depletion by the resveratrol class, PMID 32755594) should
change the cell's dependence on the G2/M checkpoint — either **raising** it (more under-replicated DNA reaching
G2, more WEE1/CHK1 reliance) or **lowering** the cytotoxicity of etoposide/vincristine-class agents (as in
PMID 26055805) through slowed S-phase transit. **The two readouts are separable.**

**Mechanistic basis.** CCNE1 over-expression fires origins prematurely and exhausts nucleotide pools; RNR
inhibition (hydroxyurea; resveratrol by genetic-profile similarity) lowers dNTPs and slows forks. Both converge
on ATR–CHK1–WEE1-restrained mitotic entry. Nucleosides rescue the resveratrol phenotype (PMID 28303009), so
**dNTP supply is the switch** — a food-level *variable* (nucleoside availability) not a food-level *effect*.

**Design that would test it.** In round-cell lines reported **individually** (ADR-0029/0033; the CIC-DUX4 branch
is 3 lines / 2 patients), matched for CCNE1 expression: **RNR inhibition by hydroxyurea (a pharmacological
control, not a food) ± WEE1 inhibitor ± 4-hydroperoxycyclophosphamide/mafosfamide**, with **EdU-based S-phase
transit, γH2AX and a nucleoside-rescue arm** — **the resveratrol arm only at concentrations reached in a
cell plate, never presented as an intake.** **Falsifier, stated before any run: if hydroxyurea-matched
replicative stress does not change WEE1-inhibitor or oxazaphosphorine sensitivity in CCNE1-high lines
relative to CCNE1-low lines, the "shared replication-stress node" model fails and the 26055805 effect is a
non-replicative (e.g. SIRT1/NRF2) one.** Tier `Theoretical`/`Mechanistic`. **Why untested:** no public series
pairs an RNR perturbation with a WEE1 or oxazaphosphorine readout in a CCNE1-high round-cell background.
⚠ **A hypothesis about a cell plate; carries no dose and says nothing about anyone's intake.**

### `[Forward Hypothesis] FH-20.2 — the I3C → elastase → LMW-cyclin-E axis is untestable in sarcoma as stated, because the molecule that carries it (I3C) is not systemic and the enzyme it inhibits (neutrophil elastase) may be a microenvironment, not tumour-cell, variable`

**Statement.** If CIC::DUX4-high `CCNE1` is post-translationally processed to hyperactive low-molecular-weight
forms, the dominant processing protease in tumour tissue is **neutrophil elastase from infiltrating myeloid
cells**, not a tumour-cell-autonomous activity — which would make this a **V4/host-biology** variable and put
the dietary question (I3C is luminal only) out of reach of the compound.

**Mechanistic basis.** PMID 19064917 shows elastase siRNA in MDA-MB-231 mimics I3C, but that line is a
breast carcinoma with a known elastase-high phenotype; **sarcomas are not characterised for it.**

**Design.** Western blot for the 35 vs 50 kDa cyclin E forms in CIC-DUX4 / Ewing patient-derived lines and in
tissue, with an **elastase-activity assay and a cell-free elastase inhibitor (e.g. sivelestat as a
pharmacological control)**; and **IHC for neutrophil elastase vs cyclin E1** on the TMA cohort of PMID 38703529.
**Falsifier: no LMW cyclin E, or no elastase activity, in CIC-DUX4 and unclassified tumours ⇒ the I3C
mechanism has no substrate here and the entry is closed as a mechanism, not just as an exposure problem.**
Tier `Theoretical`. **Why untested:** requires sarcoma tissue and a cyclin-E isoform blot; the TMA of 38703529
used IHC only. **Possible supplementary-team flag:** the elastase question belongs to host-biology / V4
(myeloid) rather than V1.

### `[Forward Hypothesis] FH-20.3 — fusion-negative, cyclin E1-high tumours (the "unclassified" arm of PMID 38703529) are the test of whether the WEE1 dependence is a property of the fusion or of the cyclin E1 state`

**Statement.** If WEE1 dependence in CIC-DUX4 sarcoma (PMID 35315355) is a **consequence of cyclin E1-driven
replication stress** rather than of the fusion itself, cyclin E1-high **fusion-negative** round-cell tumours
should show the same WEE1 dependence — making the axis **fusion-agnostic in effect, though fusion-contingent in
origin**, which is the distinction `K-47-E1` could not draw.

**Mechanistic basis.** PMID 38703529: cyclin E1 IHC high in 61.5% of unclassified EWSR1-/CIC- tumours (n=13)
vs 4.5% of Ewing. The 35315355 abstract itself says *CCNE1* up-regulation "compromises the G1/S transition to
confer a dependence on the G2/M cell cycle checkpoint."

**Design.** WEE1 inhibitor sensitivity in **fusion-negative, cyclin E1-high** round-cell models (patient-derived
where available) against CIC-DUX4 and Ewing lines, with **CCNE1 knockdown and over-expression rescue arms** and
`n_lines` **and** `n_patients` reported (ADR-0033). **Falsifier: if CCNE1 level does not predict WEE1-inhibitor
sensitivity across fusion-negative lines, the dependence is fusion-specific and this axis is closed for D4.**
Tier `Mechanistic`. **Why untested:** no WEE1-sensitivity data exist for fusion-negative CIC-like tumours; the
IHC cohort is n=13 and unlinked to any functional assay.

---

## 8. What I Could Not Establish

1. **No food-level exposure reaches any effect concentration (not found) — and the negative is itself bounded.** My
   fold-mismatch numbers are **order-of-magnitude, computed from abstract-level Cmax figures** with the MW
   arithmetic shown; **free vs total** is unresolved for sulforaphane and resveratrol-meta-analysis;
   **no human PK anchor was retrieved for caffeine, quercetin (beyond "glucuronides only"), genistein, fisetin
   or 1,25D₃** — tagged `[VERIFY]`.
2. **Effect concentrations are not stated in the abstracts for:** the resveratrol–Ewing paper (26055805), the
   resveratrol Mol Cell screens (32755594), the I3C cyclin-E papers, curcumin–cyclin E (17240359), quercetin–WEE1
   (32027086), genistein–checkpoint (19732843), 1,25D₃ and RA in bone tumours. **Only two papers (33510228,
   28303009) were read in open full text.** Everything else is abstract-level.
3. **No candidate was examined in CIC-DUX4, in a CCNE1-high, or in a WEE1-dependent background**, and
   **no alkylator (CP/IFO/mafosfamide) experiment was found for I3C, resveratrol, caffeine, quercetin,
   genistein, vitamin D or retinoids.** Those cells in §4 are **UNEXAMINED**, **not UNSUPPORTED**.
4. **Red-team pass (one, Part D).** *Load-bearing assumption:* that cyclin E1/CDK2-axis effects seen in breast,
   gastric, prostate and NSCLC lines transfer to a CIC-like round-cell tumour — **if the CIC branch's `CCNE1`
   is a downstream read-out (FH-18.1) rather than a functional node, the axis rationale collapses, and the
   hazard survives only as the generic G1-arrest-vs-alkylator rule.** *Disconfirmation searched:* I looked for
   the opposite for the hazard side — evidence that G1/S-arresting foods **sensitise** — and found it (sulforaphane
   + doxorubicin in two rodent models; quercetin + doxorubicin in Ewing cells; caffeine + cisplatin; SRT1720's
   enhancement of ETO/VCR in the very same Ewing lines where resveratrol blunted) — **so the honest posture is
   "constituent-specific, direction not predictable from the cell-cycle label."** *Alternative outside V1:*
   the strongest alternative explanation for the elastase/cyclin-E and Nrf2 readouts is a **myeloid / host-
   biology** effect (V4 / the host-biology layer), flagged for a possible supplementary team, not forced into V1.
   *Flip test:* if the exposure assumption is wrong (food-level reaches µM in tumour), **the BLUNT calls get
   stronger, not weaker** — they are *assumption-contingent* on exposure, and **driver-contingent** on the WEE1
   dependence for the PROTECT calls. *Steer audit:* the brief invited an honest zero; I **tested** that against a
   list of seven positive mechanisms and report both.
5. **The primary WEE1 paper (35315355) and 40760094 were read at abstract level only**; the WEE1 vulnerability
   rests on patient-derived specimens whose n is not stated in the abstract. **`n_lines` / `n_patients` not
   established.**
6. **Not searched at all:** ChEMBL/BindingDB binding data for any food constituent against CDK2, WEE1 or CHK1;
   DrugBank/PubChem interaction lookups; any food-composition database; bioRxiv/medRxiv; non-English
   literature. **The statement "no food constituent has a direct WEE1 enzyme-inhibition result" is a claim
   about the PubMed queries in §9 only.**
7. **No dosing or intake guidance is given or implied.** Trial amounts (sprout-extract µmol, I3C mg) are
   cited only as what each study administered and appear in prose because the exposure comparison cannot be
   read without them.
8. **Regulatory/trial status** is carried only where stated: adavosertib's published food-effect study is a
   2020 phase I; I did **not** verify whether any WEE1-inhibitor programme is active or withdrawn (`[VERIFY]` —
   perishable, ClinicalTrials.gov not queried tonight).

---

## 9. Searches run, and grounding

**PubMed, live 2026-12-30, via `scripts/pubmed_fetch.py` and direct E-utilities (`esummary`/`efetch`).** Every
PMID in this file was **re-resolved in a single `esummary` call (37 of 37 resolved)** and all but the entries
labelled "carried" were read at abstract level tonight.

Queries (condensed): WEE1 × {dietary, polyphenol, flavonoid, phytochemical, isothiocyanate, sulforaphane,
curcumin, genistein, resveratrol, EGCG, quercetin, apigenin}; CHK1 × {same + diallyl, I3C, fisetin, luteolin,
kaempferol}; {sulforaphane, PEITC, AITC, I3C, DIM} × {cyclin E, CDK2}; {flavonoid/flavone/flavonol/polyphenol}
× CDK2 × {IC50, kinase assay, crystal structure}; {fisetin, quercetin, luteolin, apigenin, kaempferol, myricetin}
× {cyclin E, CDK2}; {resveratrol, pterostilbene, piceatannol} × {cyclin E, CDK2, S phase, ribonucleotide
reductase}; {cyclin E / CCNE1} × {amplified, overexpressed} × {dietary compounds}; Ewing × 17 dietary
constituents; caffeine × {ATM, ATR, CHK1, G2 checkpoint}; caffeine × {sarcoma, osteosarcoma, Ewing} ×
chemotherapy; caffeine × {cyclophosphamide, ifosfamide, 4-hydroperoxycyclophosphamide, mafosfamide}; EGCG ×
{cyclin E, CDK2, CDK4}; fisetin × CDK; lycopene × {cyclin E, CDK2}; {DADS, DATS, allicin, garlic} × {CDC25,
CHK1, WEE1}; genistein × {CDC25C, WEE1, CHK2}; PK queries for resveratrol, sulforaphane, EGCG, I3C/DIM,
genistein, quercetin, caffeine; CIC-DUX4 × {WEE1, CCNE1, replication stress}.

**Grounding.** `scripts/openmed_ner.py --team v1-food --text-file <entities> --format tsv` → **exit 0 (ran)**.
The team's chemical model recognised **24 of the chemical/food-compound entities** (confidences 0.72–0.95;
lowest, "ribonucleotide", 0.726 — a partial span for "ribonucleotide reductase"). **It did not return the
gene/protein entities (CCNE1, CDK2, WEE1, CHK1, ATR, ATM, CDC25C, RB1, p21, p27, HSF1, miR-16-5p)** — this team
is configured with a chemical-detection model only, so their absence is **a coverage property of the model, not
a finding about the entities.** Grounding is name recognition only — **not fact-checking, not tiering.**
Raw output not committed (scratch, `/tmp`).

**Navigation tool.** `scripts/research_models.py` was **not used** tonight; no score appears in this file.

---

## 10. Cross-vector flags (for the lead)

| Flag | To | Why |
|---|---|---|
| **Cyclin E1 IHC high in 61.5% of *unclassified* EWSR1-/CIC- small round cell tumours (n=13), PMID 38703529** | **V1 lead; orchestrator; `CASE-BASELINE.md` §1 pointer on WEE1** | The closest published match to the index phenotype; **n tiny, IHC only, unlinked to any WEE1 assay.** Bears on whether the axis is fusion-agnostic *in effect* (FH-20.3) |
| **Resveratrol BLUNTs etoposide/vincristine in three Ewing lines (26055805)** | **V1 lead; V2** | Ewing family = P1; **a dietary compound with direct, in-family, on-backbone BLUNT data** — in cells, abstract-level, concentrations unretrieved. The alkylator limb is the open cell |
| **I3C's elastase mechanism is a myeloid/host-biology variable (FH-20.2)** | **V4 / host-biology layer** | Possible supplementary-team flag; not forced into V1 |
| **Caffeine ATR/ATM abrogation is the only candidate whose *direction* favours sensitisation** | **V1 lead; clinical/experimental track** | Gated on a checkpoint-dependence that is a CIC-DUX4 result; sarcoma use is IV, platinum/anthracycline-based, uncontrolled |
| **Docking→assay failure on this exact axis (43191504; compare orientin 42303079)** | **orchestrator** | A standing caution for any docking-derived "dietary CDK2/CHK1 inhibitor" claim |
| **Atypical-case note** | all | The WEE1/CCNE1 *rationale* is fusion-contingent (D1+D2 ≈ 0.42); the *G1-arrest-vs-alkylator hazard* is fusion-agnostic. Neither is established for a fusion-negative tumour by tonight's evidence |

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a testing or
treatment recommendation. Nothing in this file applies to any individual's regimen. Revisit when: a CIC-DUX4 or
fusion-negative round-cell line is tested with a WEE1 inhibitor and an oxazaphosphorine together (FH-20.3), when
the resveratrol–Ewing paper's full text is read for concentrations, or when a human tissue concentration of any
candidate in any sarcoma is published.*
