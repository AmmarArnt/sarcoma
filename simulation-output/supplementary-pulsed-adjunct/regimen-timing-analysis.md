# Timed CYP3A4 Inhibition and Alkylator Prodrug Activation in Round-Cell Sarcoma Regimens

**Scope of this document:** a **disease-level** pharmacology question — *in the standard chemotherapy
regimens used for this phenotype, which contain two CYP-activated oxazaphosphorine prodrugs, what does the
published pharmacology say about how a CYP3A4 inhibitor's timing relative to an infusion changes prodrug
activation, and over what interval does that effect decay?*

**Role:** Supplementary analysis (a supplementary team, not a fifth attack vector). It feeds the catalog
and does not modify the four-vector rankings.

> ## ⚠ REVISION NOTICE — 2026-12-25 (night 12), on an explicit owner decision
>
> **This document was rewritten from the disease level up.** Its previous version (2026-06, Era A)
> evaluated **a named individual's actual supplement behaviour** against **that individual's imminent
> chemotherapy course**, rating components and landing on a washout interval for them. That crosses
> **`SCOPE.md` boundary 1** (no assessment of any individual's concurrent regimen, including framing a
> compound as *helping / neutral / harmful* **for a person**) and **boundary 4** (no timing an intervention
> to a particular person's treatment window), both normative under **ADR-0028**.
>
> **The owner was offered retraction and chose revision**, having been told that revision costs a night's
> work and that the compliant version may end up thin. **It is thinner. That is stated plainly below rather
> than padded, and the document is kept because the pharmacology in it is real and in scope.**
>
> **What was kept:** the ifosfamide activation pathway; the reversible-versus-mechanism-based inhibitor
> distinction; the enzyme-resynthesis arithmetic; the IV-versus-oral ascorbate split; the documented-harm
> record; and every honest flag the old version carried, including the two named in §5.
> **What was removed, not softened:** every reference to an individual, every verdict on a person's
> components, the n=1 outcome reasoning, and the "steelman" framing of a specific person's behaviour.
>
> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis. No dosing. No
> start / stop / delay / substitute / sequence instruction. No assessment of any individual's concurrent
> regimen. Not a second opinion.** A drug-interaction question about a regimen a real person is actually
> receiving requires their full medication list, renal and hepatic function, the current cycle and its
> timing, and the authority to act — the treating oncologist and hospital pharmacist have all four, and
> this repository has none of them (`SCOPE.md`).

---

## One-line summary

In the regimens standard for this phenotype (**VDC/IE** — vincristine, doxorubicin, **cyclophosphamide**,
**ifosfamide**, etoposide), **two of the five agents are prodrugs that require hepatic CYP-mediated
activation**, so CYP3A4 inhibition is not a peripheral concern but sits **on the activation path itself**.
The published pharmacology supports three general statements and refuses a fourth: (1) CYP3A4 sits at a
**branch point** where inhibition's net direction on efficacy-versus-toxicity **cannot be predicted from
first principles**; (2) the decay of an inhibitor's effect follows **its own elimination** if the inhibition
is reversible and **enzyme resynthesis** if it is mechanism-based, and those are different clocks; (3) on
published CYP3A4 turnover estimates the enzyme-resynthesis clock runs on the order of **1–3 days**. The
fourth statement — what any of this does in *this* disease — **has no data at all.**

**Confidence: medium on the pharmacology, zero on the disease-specific consequence.** The CYP branch-point
mechanism is `Established`; the washout arithmetic is `Mechanistic` built on `Established` turnover
pharmacology; and there is **no evidence of any tier, in any direction, in CIC-rearranged or Ewing-like
round-cell sarcoma** for any of the compounds discussed.

---

## 1. Why this question belongs to the disease rather than to a person

The regimen is the disease-level object here. **VDC/IE contains two oxazaphosphorines** —
cyclophosphamide and ifosfamide — and both are **inactive as administered**:

- **Ifosfamide** is 4-hydroxylated chiefly by **CYP3A4**, with **CYP2B6** contributing, to
  4-hydroxy-ifosfamide, which tautomerises to aldoifosfamide and yields **isophosphoramide mustard** (the
  active alkylator) plus acrolein. A **competing, CYP3A4-heavy N-dechloroethylation** yields
  **chloroacetaldehyde**, the metabolite associated with the neurotoxicity and nephrotoxicity
  characteristic of the agent. **Tier: `Established`** (textbook pharmacology; the FDA label).
- **Cyclophosphamide** shares the oxazaphosphorine chemistry and the same requirement for hepatic
  activation.

**The consequence that makes the question real rather than hypothetical:** because the *same* enzyme sits
at the branch point between **activation** (efficacy) and **toxification** (chloroacetaldehyde), a standing
CYP3A4 inhibitor at infusion time shifts **both** arms, and **the net direction is not predictable from
first principles.** Less activation means less alkylator; less N-dechloroethylation means less
chloroacetaldehyde. Which dominates depends on the relative contribution of each route in a given liver,
and that is not knowable from mechanism alone. **Any document that confidently predicts the direction is
overclaiming** — and the previous version of this file was careful about exactly that, which is why that
part is kept verbatim in substance.

**A second, independent axis in the same regimen:** **vincristine is a P-gp substrate with a narrow
therapeutic index**, and several of the compounds in §2 are P-gp inhibitors. Severe-neurotoxicity case
reports exist for vincristine combined with *strong* CYP3A4/P-gp inhibitors (itraconazole, PMID 16012330;
posaconazole, PMC6213623). **Equivalence between those azoles and a dietary polyphenol is not claimed and
would be wrong** — the agents named below are far weaker. **The direction of the documented effect is the
same; the magnitude is not, and no magnitude is asserted here.** **Tier: `Clinical` (case reports, for the
azoles only) / `Mechanistic` (the direction for weaker inhibitors).**

### 1.1 An empirical corroboration this lane produced by accident

The pharmacology above is not only textbook — it has a measurable consequence inside this repository's own
in-silico work, found while trying to do something else.

In **NCI-60/CellMiner** (nights 10–11), across 60 cell lines, **cyclophosphamide shows essentially no
association with *SLFN11* expression** (Spearman **+0.0268, p = 0.858**) while the directly-acting
alkylators in the same table show a clear positive class association (median **+0.2954**, rising to
**+0.3620** on residualisation). **The reason is the pharmacology of this section: cyclophosphamide cannot
be activated in a plate.** Culture has no hepatic CYP system, so the compound is screened as an inert
prodrug and reads correctly null.

**And the same reasoning bounds the lane permanently on the agent that matters most here:** ifosfamide's
*SLFN11* association is **not answerable in any cell-panel resource**, for eight consecutive nights of
trying, and **not because the data has not been found — because no plate can perform the activation step.**
It needs a system with hepatic metabolism. (`simulation-output/leads-register.md`, `L-V4-FHV1` (c).)
**Tier: `Preclinical-Cell` for the measurement; `Established` for the explanation.**

This is the one place where the pharmacology in this document has bought something concrete: it explains a
negative result that would otherwise look like a failed hypothesis, and it tells the lane to stop searching
repositories for it.

---

## 2. The compounds, as pharmacology

These are the CYP3A4- and P-gp-active compounds most often discussed in the dietary/supplement literature
around sarcoma chemotherapy. **Listed here as published pharmacology — mechanism, direction, tier and
citation.** Nothing in this section is a verdict on anyone's use of anything, and no intake is described.

| Compound | CYP3A4 | Other CYP | P-gp | ROS axis | Tier · citation |
|---|---|---|---|---|---|
| **Piperine** | Inhibitor; **a mechanism-based component is reported alongside competitive inhibition** (Ki ≈ 36–77 µM in vitro) | — | Inhibitor (IC50 ≈ 15.5 µM); one human datapoint (+68% fexofenadine AUC) `[VERIFY]` | Not a primary antioxidant at culinary exposure | `Preclinical-Cell` + one human PK signal · Bhardwaj 2002 **PMID 12130727** |
| **Curcumin** | In-vitro inhibitor (IC50 ≈ 2.7 µM) `[VERIFY]`; **a reported in-vivo *activation* finding points the opposite way — net direction unresolved** | — | Inhibitor (**PMID 12363453**); alters etoposide and tamoxifen PK in rat (**PMID 21506134**, **PMID 22512082**) | Pleiotropic; oral systemic exposure is the dominant limiter | `Preclinical-Cell` / `Preclinical-Animal` |
| **Thymoquinone** (*Nigella sativa* constituent) | Inhibitor in vitro / animal (IC50 ≈ 25 µM); whole extract shows **time-dependent** CYP3A4/2C19/2C9 inhibition `[VERIFY]` | **CYP2C9 is the most sensitive** (IC50 ≈ 0.5 µM) | Modulation reported; literature conflicting and unresolved | Context-dependent — antioxidant at low exposure, pro-oxidant at high in some cell models | `Preclinical-Cell` / `Preclinical-Animal`. ⚠ **No human CYP-PK citation found** (§5) |
| **Ascorbate** | None clinically meaningful found | — | None meaningful found | **The route determines the pharmacology — see §3** | `Established` for the oral ceiling · Padayatty 2004 **PMID 15068981** |
| **Quercetin** (isolated, supplement form) | Inhibitor (IC50 ≈ 1.97 µM) | — | Modulator; raises etoposide and doxorubicin bioavailability in rat PK (**PMID 21544726**, **PMID 19414395**) | — | `Preclinical-Cell` / `Preclinical-Animal`. The glycoside in fruit is far weaker than an isolated bolus |
| **Vitamin D3** | **Intestinal** CYP3A4 **induction**, low magnitude (PMC9262690) | — | — | — | `Mechanistic`. Intestinal first-pass is of limited relevance to an **intravenous** agent |

> ### ⚠ The Shoba 1998 caveat — reproduced because it is the most-misquoted number in this literature
>
> The canonical human datum for piperine's effect on curcumin exposure is **Shoba et al., *Planta Medica*
> 1998 (PMID 9619120)**: **n = 10, single dose, 2 g curcumin ± 20 mg piperine, with the curcumin-only
> control BELOW the assay limit of detection.** The widely-quoted **"~2000% increase"** is therefore
> **computed against a near-zero baseline and is NOT a universal multiplier.** The *direction* is real and
> has been reproduced; **the specific figure must never be cited as a general factor.**

---

## 3. The washout arithmetic — two clocks, not one

This is the analytical core of the document and it generalises cleanly to the disease level, because it is
a statement about **enzyme kinetics**, not about anyone's schedule.

**The distinction that decides the interval:**

| Inhibition type | What recovery tracks | Consequence |
|---|---|---|
| **Reversible / competitive** | **The inhibitor's own elimination.** Enzyme function returns as the inhibitor clears; ~**4–5 elimination half-lives** gives effectively complete washout | The relevant clock is the compound's plasma half-life |
| **Mechanism-based** (irreversible / quasi-irreversible) | **Enzyme resynthesis.** The enzyme is inactivated, so recovery requires new protein regardless of how fast the inhibitor clears | **Recovery can lag the inhibitor's clearance substantially** |

**The quantitative anchor:** hepatic CYP3A4 turnover/recovery is estimated at **t½ ≈ 26–140 h across
published estimates — on the order of 1–3 days.** Taking 4–5 half-lives of the *enzyme* as the conservative
bound puts full CYP3A4 recovery from a mechanism-based inhibitor in the **several-days-to-about-a-week**
range. **Tier: `Mechanistic` (the arithmetic) on `Established` CYP3A4 turnover pharmacology.**

**Applied to the two compounds for which the question is live:**

- **Piperine** has reported mechanism-based components, so the **conservative** model is the
  enzyme-resynthesis clock rather than piperine's plasma half-life. On the published turnover numbers, a
  **multi-day interval sits inside the resynthesis window**, and an interval of a week or more is
  comfortably outside it.
- **Thymoquinone**: if the inhibition is competitive/reversible — which is what the in-vitro signal
  suggests — recovery follows its elimination half-life and a several-day interval is more than sufficient;
  if it has mechanism-based components, the same 1–3-day resynthesis logic applies. ⚠ **Either way, the
  human half-life underpinning this is not directly cited (§5).**

> **What this section establishes, and what it refuses to establish.**
>
> **It establishes, as general pharmacology:** that an interval of several days to a week between a
> CYP3A4-active exposure and an oxazaphosphorine infusion is, *on published enzyme-turnover kinetics*,
> long enough for CYP3A4 activity to return toward baseline, **whichever of the two inhibition mechanisms
> is operating.** That is a mechanistic statement about **when a window of altered activation closes in this
> class of regimen**, which `SCOPE.md` explicitly places in scope.
>
> **It refuses to establish:** any interval **for any person**, any instruction to stop, start, delay or
> separate anything, and any claim that a given interval is adequate in a given liver. **Inter-individual
> CYP3A4 expression varies several-fold**, the mechanism-based component of piperine's inhibition is
> reported rather than quantified, and there is no human thymoquinone CYP-PK study at all. **Telling anyone
> when to act is out of scope and is the treating oncologist's and hospital pharmacist's question**
> (`SCOPE.md`).

---

## 4. The two pharmacology distinctions that are most often conflated

### 4.1 IV versus oral ascorbate — load-bearing, and misused in both directions

- **High-dose IV pharmacologic ascorbate** reaches **millimolar plasma** concentrations and acts as a
  **pro-oxidant**, generating extracellular H₂O₂ (ascorbate radical / Fenton chemistry) with downstream
  redox and KEAP1–NRF2-axis effects. This is the rationale in registered trials in other cancers.
  **Tier: `Clinical-Trial` (other cancers); none in this disease.** Pharmacology: Chen et al., *PNAS* 2005
  (**PMID 16157892**); plasma-ceiling PK: Padayatty et al., *Ann Intern Med* 2004 (**PMID 15068981**).
- **Oral vitamin C, including "liposomal",** is capped by intestinal absorption and the renal threshold at
  **low-micromolar to a few hundred µM** plasma. Liposomal formulations raise absorption modestly and **do
  not reach the millimolar pro-oxidant window.** **Tier: `Established` (the oral ceiling) — PMID 15068981.**

**Both halves of the correction matter.** An oral formulation **cannot** be credited with the IV
pro-oxidant anti-tumour mechanism — that mechanism requires the IV route. **And symmetrically**, because
oral ascorbate stays in the **antioxidant** range, the concern that attaches to it is the
antioxidant-around-cytotoxic-therapy question and the §4.2 caveat, **not** the pro-oxidant trial mechanism.
**Assuming oral liposomal C "does what IV vitamin C does in trials" is the single most common error in this
literature.**

### 4.2 Antioxidant exposure during a tumour-bearing interval — the caveat timing does not touch

**Sayin et al., *Sci Transl Med* 2014 (PMID 24477002):** antioxidants (NAC, vitamin E) **accelerated
progression and metastasis** in mouse lung-cancer and melanoma models; the mechanistic reading is that
relieving oxidative stress on disseminating or residual tumour cells lowers a barrier to metastatic
outgrowth. **Tier: `Preclinical-Animal`.** Reinforced by the human supplement-harm record this project is
required to cite: **β-carotene increased lung cancer in smokers (ATBC, PMID 8127329; CARET, PMID 8602180)**
and **vitamin E increased prostate cancer (SELECT, PMID 19066370)**. **"Natural" is not "safe", and these
counter-examples are load-bearing rather than boilerplate** (`SCOPE.md`).

**Why it is logically distinct from everything in §3.** The §3 washout argument addresses **concurrent
exposure** — inhibitor and cytotoxic drug acting in the same tissue at the same time. The Sayin-type
concern is about **antioxidant exposure during a tumour-bearing interval**, which is a different window
entirely. **Separating an antioxidant exposure in time from a cytotoxic infusion does not address it at
all**; if anything the between-cycle interval is exactly the window the model warns about.

**Honest magnitude, stated at the same volume as the concern:** the Sayin signal is **mouse,
supraphysiologic NAC and vitamin E, not ascorbate, not this disease, and not this clinical setting.** It is
a **mechanistic red flag, not a demonstrated effect** for any compound in §2 in round-cell sarcoma. It
tempers; it does not veto. **It is reported here because it is the part of the question that the timing
argument cannot reach, and a document that discussed only the CYP axis would be misleading by omission.**

---

## 5. What could not be established

1. **A human CYP3A4 inhibition half-life for thymoquinone.** The entire thymoquinone arm of §3 rests on
   in-vitro and animal data. **[No direct citation; no human PK study quantifying it was found.]** The
   washout argument for it therefore borrows the general reversible-versus-mechanism-based framework rather
   than a measured value. **This flag was in the previous version and is deliberately carried forward.**
2. **Any disease-specific evidence.** For curcumin, piperine, thymoquinone or ascorbate there is **no
   evidence of any tier, in either direction, in CIC-rearranged sarcoma or in Ewing-like round-cell
   sarcoma.** Not weak evidence — **none**.
3. **The net direction of CYP3A4 inhibition on oxazaphosphorine outcome.** Mechanism gives the branch point
   and refuses the sign (§1). No study resolves it for either oxazaphosphorine.
4. **Any magnitude for the weaker inhibitors.** The azole case reports establish direction for *strong*
   inhibitors only; the dietary compounds in §2 are far weaker and **no equivalence is claimed** (§1).
5. **Whether a mechanism-based component dominates piperine's CYP3A4 inhibition in humans.** Reported, not
   quantified — which is why §3 uses it as the conservative model rather than the measured one.

---

## 6. Forward hypotheses — disease-level designs, not recommendations

> None of these is a recommendation, a dose, or a schedule instruction. Each names what would test it and
> why it has not been tested.

### FH-T.1 — CYP3A4 phenotyping as the direct measurement of the washout assumption

- **Statement.** The enzyme-resynthesis arithmetic of §3 is an **inference** from published turnover
  estimates and has never been measured against an actual dietary CYP3A4 exposure. It is **directly
  measurable**.
- **Design.** CYP3A4 phenotyping with a standard probe (midazolam clearance, or the 4β-hydroxycholesterol
  endogenous marker) in healthy volunteers, before and at intervals after a defined exposure to a
  CYP3A4-active dietary compound, with recovery to baseline as the endpoint. **No cancer patient and no
  chemotherapy is required to answer it.**
- **Why not done.** The probe-PK design is standard and inexpensive, which is exactly what makes it a clean
  forward test; nobody has formalised the dietary-compound version of it. **Tier: `Mechanistic`
  (directly testable).**

### FH-T.2 — Does an antioxidant-loaded between-cycle interval change metastatic outgrowth in a round-cell model?

- **Statement.** If the §4.2 concern applies to this disease family, then antioxidant exposure confined to
  **chemotherapy-free intervals** — the tumour-bearing window — would increase metastatic outgrowth, and
  the hypothesis is testable in the direction that most published work avoids: **does the exposure make it
  worse?**
- **Design.** A round-cell-sarcoma lung-colonisation model ± physiologic-range antioxidant exposure during
  the intervals between cytotoxic cycles; endpoints metastatic burden and colony count, with intratumoral
  ROS and NRF2/BACH1-axis readouts as mechanism.
- **Why not done.** *"Does the popular supplement hurt?"* is systematically under-incentivised, and the
  mouse work is feasible but unfunded in a disease this rare. **Tier: `Theoretical` for this disease;
  `Preclinical-Animal`-supported for the direction.**

### FH-T.3 — Cycle re-entry as a mechanistic window, with clinical-grade agents

- **Statement.** Cells surviving a cytotoxic cycle and re-entering the cell cycle during recovery
  transiently maximise the proliferative, BRD4-amplified ETV4/ETV5 → CCND1/MYC output; a rate-limiting
  intervention delivered into that window would impose maximum friction with minimum overlap toxicity.
  **Explicitly a clinical-grade BET or CDK4/6 modulator, not a dietary polyphenol** — the dietary versions
  fail the concentration test by one to three orders of magnitude.
- **Design.** A round-cell model with alternating cytotoxic / BET-or-CDK4/6-inhibitor scheduling versus
  continuous versus concurrent; endpoints residual viable fraction, ETV4/ETV5 and CCND1/MYC transcript,
  EdU re-entry kinetics across the interval; H3K27ac ChIP at ETS super-enhancers as the mechanism readout.
- **Why not done.** Scheduling-interaction studies are expensive and this entity is ultra-rare.
  ⚠ **Driver-contingent (golden rule 9):** the super-enhancer rationale requires a fusion, and **this
  phenotype has no confirmed fusion** — so this hypothesis may not apply at all. ⚠ And the standing caveat:
  **CDK4/6 inhibition targets the cycling bulk, not the persister reservoir** (`CASE-BASELINE.md` §4).
  **Tier: `Theoretical`.**

---

## 7. Calibrated bottom line — including the part where it is thin

**The disease-level question has a partial answer and no disease-specific one.**

1. **CYP3A4 inhibition is on the activation path of two of the five agents in the standard regimen, and the
   net direction of that inhibition on outcome cannot be predicted from mechanism.** `Established`
   mechanism, no resolving study.
2. **The decay of a CYP3A4 inhibitor's effect runs on one of two clocks, and the slower one —
   enzyme resynthesis, t½ ≈ 26–140 h — bounds the interval.** On those numbers a separation of several days
   to a week is long enough for activity to return toward baseline under either mechanism. `Mechanistic`
   on `Established` turnover pharmacology. **A statement about the class of regimen; not an interval for
   anyone.**
3. **Separating an exposure in time addresses the concurrent-exposure axis only.** The antioxidant-during-a-
   tumour-bearing-interval concern (§4.2) is **untouched by timing** and points at the between-cycle window
   itself. `Preclinical-Animal`, mouse, different compounds, different disease.
4. **There is no evidence of any tier, in either direction, for any of these compounds in this disease.**

> ### ⚠ This document is thin, and that is the result rather than a gap in the work
>
> Once the individual-level content is removed, what remains is **general pharmacology that was never
> specific to this disease in the first place** — the CYP branch point, two kinetic clocks, an oral/IV
> ceiling, and a mouse antioxidant signal. The sharpness the previous version had came entirely from
> applying that pharmacology to one person's actual behaviour, **which is the part `SCOPE.md` forbids.**
>
> **It is kept rather than retracted because three things in it are genuinely useful at the disease level:**
> the branch-point argument, which stops anyone predicting the sign of a CYP3A4 interaction in this class of regimen;
> the two-clocks distinction, which is the correct way to reason about when a window closes in this drug
> class and is routinely got wrong; and **§1.1, which explains a real negative result in this repository's
> own in-silico work and tells the lane to stop searching repositories for the ifosfamide association.**
>
> **What would make it less thin is a measurement, not more writing:** FH-T.1 is cheap, standard, and
> requires no patient.

---

*Revised 2026-12-25 (night 12) from disease level up, on an explicit owner decision to revise rather than
retract, under `SCOPE.md` / ADR-0028. The Era-A version this replaces evaluated an individual's regimen and
is not preserved in place — the decision, the reasoning and the removals are recorded here, in
`handoff/HANDOFF.md` (night 12) and in the commit history. Research simulation and hypothesis generation
only: not medical advice, not a diagnosis, no dosing, and no start / stop / delay / substitute / sequence
instruction for any therapy.*
