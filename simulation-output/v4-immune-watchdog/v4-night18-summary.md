# V4 — Immune Watchdog · night 18 · 2026-12-29

> **Research and hypothesis generation only.** Not medical advice, not a diagnosis, not a testing or
> treatment recommendation. The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`,
> normative, ADR-0028). Nothing here assesses any individual's regimen, gives any dose, recommends
> starting/stopping/sequencing any therapy for anyone, or times anything to any person's treatment
> window. General claims about when a window opens or closes **in this disease** are in scope; telling
> anyone when to act is not.

> **Agent-file override.** `.claude/agents/v4-lead.md` has never been audited and was last exercised on
> night 1. Its `## Gate` section (`dispatch.py gate`) was **not run** — this is a staleness-driven
> single-lane night, there is no night-18 V3 or mRNA summary, and that gate can never exit 0. Its
> four-specialist wave was **not** spawned (budget). `v4-summary-v*.md` are prior-run baselines and were
> **not** touched.

**Sections, filled incrementally as they land:**

1. Pre-registered kill criteria (written before any computation)
2. Sim 46 — executed computation and result
3. The *NLRC5* → *HLA-B* dissociation: my answer, saturation addressed
4. Proposed `leads-register.md` rows (for the orchestrator to reconcile — I do not edit the register)
5. Registry verification (seven trials absent from the catalog)
6. UNEXAMINED vs UNSUPPORTED
7. Alkylator-response calls (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED)
8. Is V4 still the vector most likely to reach an immunotherapy?
9. What I could not establish

---

## 1. Pre-registered kill criteria — declared BEFORE the computation

**Record:** `sims/46-b7-family-branch-split/run_sim46.py`, written and saved **before the script was
executed once**. The docstring carries every free choice, every threshold with its calibration anchor,
the assay detection floor, and all four criteria. This section is a copy, not a reconstruction.

**The question.** Night 17 demoted `CD276`/B7-H3, and `vector-comparison.md` §7.4 named `CD276` as the
antigen V4's internal ADCC + NK pairing *"should be rebuilt on."* §7.4 therefore currently rests on a
demoted antigen. Tonight's scan surfaced **B7-H4 as a site-specific immunotherapy target in small bowel
GIST** (Front Immunol, `10.3389/fimmu.2026.2047418`) — **a lead source with a date and a DOI, not an
evidence tier, and a different entity.** The computable question it licenses: **is `VTCN1`/B7-H4
expressed in round-cell sarcoma, split by driver branch?**

| Criterion | Statement | Designed to fire? |
|---|---|---|
| **`K-46-A0`** | **Adequacy gate, evaluated FIRST**, four parts, reported **separately for the tissue half and the line half**: (i) coverage — `VTCN1` must resolve to a GPL17811 probeset *and* a DepMap column (absent = **coverage gap, never a zero**, ADR-0026); (ii) group assignment **by sample-title string, never by position** (must recover 14/7/2/4/4 and 3/24); (iii) housekeeping ≤ 1 of 5 movers at \|Δ\| > 1.0; (iv) **reproduction** — ≥ 6 of night 5's 8 `L-D1-MHCI` tissue Δ within 0.01, Sim 44's `CD276` tissue Δ +0.3165 within 0.01, the floor 2.1546 within 0.001, and Sim 43's line Δ for `CD276` (+2.58) and `STEAP1` (−7.38) within 0.05. | n/a — a gate |
| **`K-46-B1`** | **The primary criterion.** Claim: *`VTCN1`/B7-H4 is a viable replacement for `CD276` as the antigen the §7.4 pairing should be built on.* **FIRES (claim fails) if ANY of:** (a) CIC-DUX4 **tissue** median ≤ detection floor; (b) CIC-DUX4 **cell-line** median < expressed bar log2(TPM+1) ≥ 1.0; (c) **tissue Δ ≤ 0**. Clause (c) is **exactly the form `K-44-B1` took for `CD276`**, so the two antigens are held to one bar. | **YES.** Prior expectation recorded before the run: the lead source is small bowel GIST and `VTCN1` has a known restricted-but-real normal expression pattern, so **at least one clause was expected to fire.** |
| **`K-46-B2`** | **The stronger claim, declared separately so it can fail alone:** *`VTCN1` is branch-enriched with **complete separation** in **both** strata.* **PASSES only if** (a) all 3 CIC-DUX4 line values exceed the Ewing **maximum** AND (b) the CIC-DUX4 tissue median exceeds the comparator **maximum**. **This is the identical bar `CD276` cleared on lines and failed on tissue.** | **YES** |
| **`K-46-C0`** | **Arm C is EXPLORATORY. No criterion fires on it.** Declared *before* the run precisely so a striking Arm C number cannot be promoted after the fact. | n/a |

**Panel discipline.** `VTCN1` **alone** is under criterion. `CD276`, `CD274`, `PDCD1LG2`,
`NCR3LG1`(B7-H6), `HHLA2`(B7-H7), `VSIR`(VISTA), `ICOSLG`, the Sim 43/44 ligands and the class-I module
are **reported as context and are under no criterion** — declared in advance so no multiple-testing
laundering is possible.

**Arm C, and why it is worth a night.** Sim 44's enrichment loss is confounded across **four
simultaneous changes** (tissue↔line, array↔RNA-seq, provider, **comparator entity**). GSE60740 contains,
**on the same platform and from the same provider**, two empty-vector samples of `IB120`, a CIC-DUX4
line. Comparing those to the 14 CIC-DUX4 primary tumours holds platform, provider **and branch**
constant and varies **only the material axis**. It decomposes **one of the four axes** — it cannot
adjudicate the confound, and `n` = 2 on the line side is **a direction and nothing more**.

## 2. Sim 46 — executed; `K-46-B1` fired

**Full result: `sims/46-b7-family-branch-split/RESULTS.md`** (+ `MANIFEST.md`, `entities.txt`,
`grounding.tsv`, two scripts, two logs, two verdict JSONs, one per-gene CSV).

**Confidence: medium-high in the computation, low in anything it implies clinically.** The adequacy gate
passed 8 of 8 on the tissue reproduction and both line reproductions within 0.004, so the arithmetic is
not in question; everything below is transcript, and transcript is not surface protein.

### 2.1 The headline — the candidate was tested and it died

> **`K-46-B1` FIRES on two of three clauses. `VTCN1`/B7-H4 is NOT a viable replacement for the demoted
> `CD276` as the antigen `vector-comparison.md` §7.4 says V4's internal ADCC + NK pairing should be
> built on.**

| Stratum | CIC-DUX4 | Comparator | Δ |
|---|---|---|---|
| **14 CIC-DUX4 primary tumours / 14 patients** vs 7 EWSR1-NFATc2 | median **2.3595**, margin above floor **+0.2049**, 0/14 at floor | median 2.3665, max 2.3934 | **−0.0071**, Cliff's δ −0.041, **p = 0.913** |
| **3 CIC-DUX4 lines / 2 patients** vs 24 Ewing lines (DepMap 24Q4 **expression** matrix) | median **0.0000**, values **`0.1890 / 0.0000 / 0.0000`** | median 0.0426, max 0.5460 | −0.0426; **3/3 CIC *and* 24/24 Ewing below the expressed bar** |

**The strongest form of the negative is not a branch difference at all.** `VTCN1` is below the expressed
bar in **every** round-cell line of both branches and within +0.21 of the array floor in **both**
primary-tumour entities. **This describes round-cell sarcoma generally, not the CIC-DUX4 branch** —
the same shape as the night-16 `CDK6` lesson. `K-46-B2` (complete separation in both strata) fails on
both clauses.

**It is robust to the obvious objection.** A near-floor array value can mean a bad probe — as `MICA`
demonstrated on this very platform. But the **DepMap RNA-seq leg answers independently** on a different
platform, material and provider and gives the same answer. **Two platforms, two materials, one answer.**
What would overturn it: **IHC or flow for B7-H4 protein on CIC-rearranged tissue — not runnable in
silico, named as such.**

⚠ **The steer did not survive, and that is the honest outcome.** The lead source itself calls B7-H4
***site-specific*** — its central claim is anatomical restriction, which *predicts* absence outside the
gut. **So V4 has no replacement antigen from this source, and §7.4 should say it has none rather than
substitute one.**

### 2.2 Context panel — under NO criterion, declared in advance, hypothesis-generating only

| Observation | Numbers | Why it matters | Honest limit |
|---|---|---|---|
| ⭐ **`CD274`/PD-L1 is at array background in CIC-DUX4 primary tumours — and driver knockdown induces it hardest of anything in the arm** | Tissue: median **2.2966**, margin **+0.1420**, Δ **−1.0403**, **Cliff's δ = −1.000**, **p = 1.72 × 10⁻⁵**. Lines: 3/3 below the expressed bar. Knockdown: **+3.8777, the largest mover in the whole arm, above `NLRC5` (+2.6050)** | The ligand PD-1/PD-L1 blockade depends on is **at background on this branch in primary tissue, with complete separation downward** — a *mechanistic reason* for the ICI numbers in §5. And it **unifies four facts into one**: `CD274` is an **ISG**, so low PD-L1 + low class I + low `PSMB9` + low `TAP1` is **one IFN-axis deficit, not four observations** | n = 4 vs 2, one line, one lab, no p-value, transcript, array, **shRNA is a perturbation not a dependency screen** — it bounds `L-D1-CRISPR-N0`, does not close it. `IB120`'s label rests on **one provider** (GEO submitter); Cellosaurus and Cell Model Passport **NOT SEARCHED** |
| **`PDCD1LG2`/PD-L2 and `VSIR`/VISTA point the same way** | PD-L2 δ −0.857, p = 7.74 × 10⁻⁴, margin +0.0956, 3/3 lines at exactly 0.0000 · VISTA Δ **−2.2885**, δ −0.898, **p = 3.27 × 10⁻⁴** | Three inhibitory B7 ligands low together on this branch | transcript; same cohort |
| **`ICOSLG` — the only panel gene above the comparator maximum in *both* strata** | Lines: **3/3 above the Ewing max**, Δ **+5.3770** (larger than `CD276`'s +2.5767). Tissue: Δ +0.5824, δ **+0.878**, **p = 5.16 × 10⁻⁴** | A genuinely branch-discriminating surface molecule, found unplanned | ⚠⚠ **The tissue median exceeds the comparator maximum by 0.0066 log₂ (3.1095 vs 3.1029). That is a TIE and is written as one** — calling it a complete separation is exactly the over-reading night 17 corrected. ⚠ **And it does NOT fill the §7.4 slot:** ICOSLG is **co-stimulatory**, ICOS is high on **regulatory T cells**, so tumour ICOSLG is as plausibly Treg-expanding as stimulatory. **Sign unresolved. Not an ADCC target.** |
| **`NCR3LG1`/B7-H6 — an *activating* NK ligand — is DOWN on this branch** | Lines: CIC `1.5509 / 0.6960 / 0.4222`, **3/3 below the Ewing median** (1.6200), Δ **−0.9240** | The NKp30 ligand, never examined before tonight; bears directly on the NK route | ⚠ **NO probeset on GPL17811 → not measurable in tissue. A COVERAGE GAP, never a zero** (ADR-0026, as `MICA`). One stratum, 3 lines / 2 patients. A direction |
| **Refinement to `L-D1-MHCI`, recorded not fixed (ADR-0025)** | `PSMB9` in CIC tumours is 2.2605 with **7 of 14 AT OR BELOW the floor** — the only panel gene with samples at floor | The register's published `PSMB9` **−4.5053**, the largest class-I-module deficit, is **half a floor effect** | **Retracts nothing** — direction unchanged, estimator identical. Quote it as *"at or below array background in 7 of 14 CIC-DUX4 tumours"*, not as a clean magnitude |

### 2.2a ⚠ ADR-0034 self-check — applied to my own criteria the night the ADR landed

**ADR-0034 (committed tonight by the orchestrator): a pre-registered criterion must be checked against
the defect it was written for — a gate can be too easy to clear, as well as impossible.** Declaring a
criterion before the run does not make it the *right* criterion. Run against `K-46-B1`:

| Clause | Does it catch the defect it was written for? |
|---|---|
| (a) tissue median ≤ floor | **Yes.** It tests branch-absence in the material that matters |
| (c) tissue Δ ≤ 0 | **Yes**, and deliberately — it is the identical form `K-44-B1` took for `CD276`, so the two antigens face one bar |
| ⚠ **(b) line median < expressed bar** | ⚠ **NO — it is TOO EASY TO FIRE.** It would also fire for a gene that is **high in primary tissue and simply absent from cell culture**, which is a real phenotype for surface immune ligands and would be a **FALSE KILL**. **Tonight it happened to be right only because the tissue arm independently agreed** (median 2.3595, margin +0.2049, p = 0.913, and the comparator at background too) |

**Consequence, recorded rather than quietly fixed (ADR-0025):** the `VTCN1` verdict does **not** rest on
clause (b) and would stand on clauses (a)+(c) and on the tissue arm alone. **But `K-46-B1` as written
should not be reused for another antigen without replacing clause (b)** with a two-stratum conjunction
(*below the bar in lines **AND** at background in tissue*) rather than a disjunction. **Flagged as a
defect in my own pre-registration, found by applying tonight's new ADR to tonight's own work.**

### 2.3 Reproduction — what it is and is not

The pipeline reproduced night 5's eight `L-D1-MHCI` tissue deltas **8 of 8 within 0.006**, Sim 44's
`CD276` tissue Δ **+0.3165 exactly**, the detection floor **2.1546 exactly to 4 dp**, and Sim 43's line
deltas for `CD276` (**+2.5767** vs +2.58) and `STEAP1` (**−7.3823** vs −7.38) within 0.004.

> ⚠ **This is NOT a new night for `L-D1-MHCI`, `L-RC-ADENO-D1`, `L-V4-CD276-BRANCH` or
> `L-V4-SURFACEOME-SPLIT`, and none is credited one.** A second read of the same dataset with the same
> estimator is not a second night. What it buys is narrower: **where this run disagrees with anything,
> the disagreement is about the data and not the arithmetic** (ADR-0030) — and it is the first time one
> script has reproduced this project's **array and RNA-seq** published figures in a single run.

## 3. The *NLRC5* → *HLA-B* dissociation — my answer

Night 17 named this the most interesting open V3→V4 bridge question and left it unreconciled: **in
tissue `HLA-B` (−2.5253) and `NLRC5` (−1.9603) fall together; in the knockdown they come apart**
(`NLRC5` **+2.6050**, `HLA-B` **+0.0379**). `L-D1-TRANSACTIVATOR-UNCOUPLED` capped at 0.50 because
saturation was unexcluded.

### 3.1 Saturation — addressed by measurement, not waved at

Night 17's argument used **the maximum of the whole array over all probesets (14.6250)**. That is the
wrong quantity. **The right one is the maximum the `HLA-B` probeset itself attains in this same series,
and it is measurable on cached data:**

| probeset | `IB120`-EV | **max for THIS probeset in the 31 samples** | sample | **headroom** |
|---|---|---|---|---|
| **`HLA-B` `3106_at`** | **10.3010** | **13.6676** | `GSM1486552` | **+3.3667 log₂** |
| `HLA-A` `3105_at` | 6.9091 | 14.0085 | `GSM1486548` | +7.0994 |
| `B2M` `567_at` | 13.5185 | 14.5960 | `GSM1486552` | +1.0776 |
| `NLRC5` `84166_at` | 3.6222 | **7.0954** | **`GSM1486559` — an `IB120` shRNA sample** | +3.4732 |

> **Per the rule declared before the number was seen (headroom ≥ 2.0 log₂): a HARD CEILING at 10.30 is
> EXCLUDED on this probeset. COMPRESSION — sub-linear response below the ceiling — remains UNEXCLUDED,
> and that distinction travels in every sentence that quotes this.** The measurement **bounds** the
> explanation; it does not eliminate it.

And the sharpest form of the dissociation falls out of the same table: **the series-wide `NLRC5` maximum
is itself an `IB120` shRNA sample.** The knockdown pushed `NLRC5` to the top of its own demonstrated
range while **`HLA-B` used 1.1% of its demonstrated 3.3667 log₂ of headroom.**

### 3.2 Two more explanations eliminated, by criteria declared in advance

| Explanation | Status |
|---|---|
| Saturation as a **hard ceiling** | **EXCLUDED** on this probeset (`K-46-D0`) |
| A **missing SXY-enhanceosome component** | **EXCLUDED — `K-46-D1` fired as designed.** All 8 of `RFX5`/`RFXAP`/`RFXANK`/`NFYA`/`NFYB`/`NFYC`/`CREB1`/`ATF1` above floor in CIC tumours; **two are HIGHER on the CIC branch** — `RFXAP` **+1.0822** (p = 1.7 × 10⁻⁵), `RFXANK` **+1.3974** (p = 7.7 × 10⁻⁴) |
| A **generic transactivator artefact** | **EXCLUDED — `CIITA` is flat at background everywhere**: CIC tumours **2.0094**, *below* the floor (margin −0.1452); tissue Δ −0.0170; knockdown Δ −0.0060, while `NLRC5` moves +2.6050. **The effect is class-I-specific.** This is the specificity control night 17 did not have |

### 3.3 The answer

`HLA-B` in `IB120` is **10.3010**; the CIC-DUX4 **tumour** median is **10.3265** — a difference of
**0.0256**. **The line is already at the branch level.** Removing the driver leaves it there (+0.0379)
while `TAP1` +1.6170, `NLRC5` +2.6050, `IRF1` +1.8610, `CD274` +3.8777, `PSMB9` +0.6167 and `ULBP2`
+1.1518 all move.

> **On this one line, `HLA-B` suppression is NOT maintained by ongoing CIC-DUX4 activity, whereas the
> peptide-loading machinery and the IFN effector tier ARE.**
>
> **So the tissue co-suppression is a CORRELATION INSIDE A TUMOUR-TYPE CONTRAST, not a demonstrated
> causal chain** — two things both lower in CIC-DUX4 tumours than in EWSR1-NFATc2 tumours, without
> `NLRC5` being shown to be what holds `HLA-B` down. That is a real demotion of a causal reading this
> project has been carrying.

**Four explanations remain live and this run does not separate them:** (a) **kinetics** — one harvest,
and a transcript with a large basal pool shows a smaller fractional change than one near the floor;
(b) **compression**, explicitly left unexcluded; (c) **an irreversibly set state**, fixed upstream of or
parallel to the driver and not reverting in the experiment's window; (d) **`HLA-B` is simply not
`NLRC5`-limited in this line** — a locus-level, possibly haplotype-level matter. **Separating (a) from
(c) needs a dose- or time-resolved CIC-DUX4 perturbation, which is the second-night criterion the row
already declared and which no cached resource provides.**

### 3.4 The consequence for V3's bridge, and it cuts where nobody designed for

A lever raising `NLRC5` on this branch would — on this one line — raise `TAP1`, `PSMB9`, `IRF1` and
**`ULBP2` (+1.1518, an activating NKG2D ligand)** while leaving the **inhibitory** heavy chain `HLA-B`
flat (+0.0379) and `HLA-E`, the NKG2A brake, up only **+0.2648**.

> **For the T-cell route that is a failure — no heavy chain, no surface pMHC-I, and the loading
> machinery has nothing to load onto. For the NK route the activating-to-inhibitory ratio moves the
> RIGHT way.**
>
> **The bridge V3 was built to deliver fails for the route it was built for, and incidentally favours
> the route the architecture did not intend it for.**

⚠ One line, n = 4 vs 2, no p-value, transcript. And `CONFLICT-1`'s own primary sources (PMID 21191066,
PMID 18657862) already found that **ligand density — not class I — was what moved killing**, so this is
**consistent with them rather than independent of them.** It is a second instance of
`L-V3-CONFLICT1-TRIARM`'s fourth strand from a different lever, not a new argument.

### 3.5 The IFN receiver (`K-46-D2`, no criterion attached, declared in advance)

**Receptor-proximal tier intact; transducer/effector tier suppressed, and both released on knockdown.**
`IFNGR1` −0.1702 (p = 0.32) and `JAK1` +0.2088 (p = 0.29) are indistinguishable from the comparator,
while **`STAT1` −1.5422 (p = 1.7 × 10⁻⁵)** and **`IRF1` −2.0603 (p = 5.6 × 10⁻³)** are suppressed; on
knockdown `IRF1` **+1.8610** and `STAT1` +0.5436 rise. **Convergent with PMID 37092726 from a wholly
different data source, reached by measurement rather than citation — and still only convergence.**

⚠ **No criterion was attached and deliberately so:** `STAT1` and `IRF1` are **themselves ISGs**, so low
transcript is as plausibly the *consequence* of blunted IFN signalling as its cause; and PMID 37092726's
mechanism is **protein-interaction-level** (DUX4 binds STAT1, reducing bound STAT1 and Pol-II at ISG
promoters), which an expression table **cannot see**. **An intact-looking `IFNGR1`/`JAK1` does NOT
refute that paper, and this table does NOT locate the block in the chain.**

## 4. Proposed `leads-register.md` rows

**I did not edit the register.** These are proposals for the orchestrator to reconcile and dedupe.

> ⚠⚠ **NIGHT-NUMBER DISCREPANCY — flagged, not silently resolved.** My brief calls tonight **night 18,
> 2026-12-29**, but `leads-register.md` already carries a block of rows labelled **night 18
> (2026-12-28)**. The register's `L-V4-NKLIGAND-BRANCH-PRESENT` row is simultaneously called its
> *"SECOND NIGHT"* while an earlier row for the same lead is labelled night 17 (2026-12-27). **I have
> left the `Night` cell below as `(2026-12-29)` with the number for the orchestrator to assign.** This
> is exactly the double-counting night 17 found, and renumbering unattended would silently rewrite the
> promotion history of every row (ADR-0025).

| Lead ID | Claim (one line) | Night | Confidence + basis | Tier | Independence axis vs prior night | Kill criterion | Alkylator call | Sources searched / NOT searched | Status |
|---|---|---|---|---|---|---|---|---|---|
| **`L-V4-B7H4-ABSENT`** | **NEW, and a clean negative: `VTCN1`/B7-H4 is NOT a replacement antigen for the demoted `CD276` — it is below the expressed bar in ALL round-cell lines of BOTH branches and within +0.21 of the array floor in BOTH primary-tumour entities** | **(2026-12-29)** | **0.85 that B7-H4 is not a usable branch-discriminating target in this family; 0.15 that a protein-level measurement reverses it.** `K-46-B1`, declared before the run and **designed to fire**, **FIRES on 2 of 3 clauses**: line median **0.0000** (`0.1890/0.0000/0.0000`, 3/3 below bar, and **24/24 Ewing lines also below it**); tissue Δ **−0.0071, p = 0.913**, margin **+0.2049**. `K-46-B2` fails both clauses. **Robust to the probe objection: two platforms, two materials, one answer.** | `Mechanistic` (primary human tumour array) + `Preclinical-Cell` (RNA-seq) — **report the strata separately; `n_both` = 0** | **n/a — first night of this lead.** It is not a second night for anything | **IHC or flow finding B7-H4 PROTEIN on CIC-rearranged tumour tissue. NOT runnable in silico — named as such** | **UNTOUCHED** — a negative expression finding on a target nobody is administering touches no pharmacology | **Searched:** GSE60740/GPL17811, DepMap 24Q4 expression. **NOT searched:** any literature on B7-H4 in round-cell sarcoma; protein/IHC resources; Human Protein Atlas. ⚠ **The negative rests on data; the absence of a contrary publication was NOT checked** | **`EXPLORING` (1 night).** ⚠ **Read it as: round-cell sarcoma GENERALLY, not a CIC-DUX4 branch property** — the night-16 `CDK6` shape. ⚠ **Concordant with its own lead source**, which calls B7-H4 *site-specific* |
| **`L-V4-CD276-BRANCH`** | **No new data; one consequence recorded — §7.4's replacement question is ANSWERED NEGATIVELY** | **(2026-12-29)** | **0.45 on direction, UNCHANGED.** No new measurement; `CD276` tissue Δ **+0.3165 reproduced exactly** as a gate, **not as a night** | `Mechanistic` | **`NO — SAME RUN`** on the `CD276` statistic itself | unchanged | **UNTOUCHED** | as night 17 | **`EXPLORING` (2 nights), DEMOTED — count unchanged.** ⚠ **What IS new: the search for a substitute ran and failed.** `vector-comparison.md` §7.4 should now read *"V4 has no validated replacement antigen"*, not *"rebuild on X"* |
| ⭐ **`L-V4-PDL1-BRANCH-LOW-TISSUE`** | **NEW — `CD274`/PD-L1 is at array background in CIC-DUX4 primary tumours with COMPLETE SEPARATION DOWNWARD, and driver knockdown induces it harder than anything else in the arm** | **(2026-12-29)** | **0.80 that the tissue measurement is right; 0.55 that the knockdown induction is real; 0.00 that either changes any clinical outcome.** Tissue Δ **−1.0403**, **Cliff's δ = −1.000**, **p = 1.72 × 10⁻⁵**, CIC median 2.2966 (margin **+0.1420**), 14 tumours / 14 patients. Knockdown **+3.8777**, the largest mover in the arm, from 2.3204 (just above floor) to 6.1981 | `Mechanistic` (tissue) + `Preclinical-Cell` (knockdown) | **n/a — first night.** ⚠ Not a second night for anything; `CD274` was not in Sim 43's or Sim 44's panel | **`CD274` is not low on the CIC branch in any independent CIC-DUX4 cohort, OR a PD-L1 IHC/flow measurement on CIC-rearranged tissue finds protein at comparable density.** Declared now | ⚠ **UNEXAMINED, and it is a real gap.** The combination this suggests (driver suppression + PD-1/PD-L1 blockade) involves **steroid-containing IO toxicity management**, which touches CYP3A4/CYP2B6 and therefore alkylator prodrug activation. **Not examined tonight — do not read UNTOUCHED into this** | **Searched:** GSE60740. **NOT searched:** any PD-L1 IHC series in CIC-rearranged sarcoma; TCGA/TARGET; cBioPortal | **`EXPLORING` (1 night).** ⚠⚠ **Quote both halves together.** ⚠ **It does NOT stand alone as a fifth fact:** `CD274` is an **ISG**, so low PD-L1 + low class I + low `PSMB9` + low `TAP1` is **ONE IFN-axis deficit**. ⚠ **A hazard note as much as a lever:** the same driver-directed intervention that releases the loading machinery induces the dominant T-cell checkpoint ligand. **Fusion-contingent** — requires a driver to suppress |
| **`L-V4-ICOSLG-BRANCH`** | **NEW — `ICOSLG` is the only panel gene above the comparator maximum in BOTH strata, and the tissue margin is a TIE** | **(2026-12-29)** | **0.70 on the cell-line separation; 0.25 that the tissue claim survives any restatement; 0.00 on the SIGN of its immunological effect.** Lines: **3/3 above the Ewing max** (1.5410), values `5.8883/5.1018/5.6398`, Δ **+5.3770**. Tissue: Δ +0.5824, δ +0.878, p = 5.16 × 10⁻⁴ — but the CIC median **exceeds the comparator max by 0.0066 log₂** (3.1095 vs 3.1029) | `Preclinical-Cell` (lines) + `Mechanistic` (tissue) | **n/a — first night** | **Declared now, as the row's OWN next-night criterion: `ICOSLG` fails to exceed the comparator MEDIAN in an independent CIC-DUX4 cohort, OR any functional readout shows tumour ICOSLG expands Tregs rather than effector T cells.** It was **under NO criterion tonight** and may not be promoted on tonight's data | **UNEXAMINED** | **Searched:** GSE60740, DepMap 24Q4. **NOT searched:** ICOSLG literature in sarcoma; protein data | **`EXPLORING` (1 night), and capped deliberately.** ⚠⚠ **0.0066 log₂ is a TIE, written as a tie.** ⚠ **It does NOT fill the §7.4 slot: ICOSLG is co-stimulatory, ICOS is high on Tregs, so the sign is unresolved and it is not an ADCC target.** ⚠ **It was context, not under criterion — a striking context number may not be promoted after the fact** |
| **`L-V4-B7H6-BRANCH-LOW`** | **NEW — `NCR3LG1`/B7-H6, the NKp30 activating ligand, is lower on the CIC-DUX4 branch in lines; NOT MEASURABLE in tissue** | **(2026-12-29)** | **0.40 — one stratum, 3 lines / 2 patients, a direction.** Δ **−0.9240**, 3/3 below the Ewing median (1.6200), values `1.5509/0.6960/0.4222` | `Preclinical-Cell` | **n/a — first night** | **A tissue or protein measurement finding B7-H6 at comparable density on the CIC branch** | **UNTOUCHED** | **Searched:** DepMap 24Q4, GPL17811. ⚠ **`NCR3LG1` has NO probeset on GPL17811 — a COVERAGE GAP, never a zero** (ADR-0026, as `MICA`). **NOT searched:** any other platform | **`EXPLORING` (1 night).** ⚠ **An ACTIVATING NK input reading LOW on this branch — it cuts AGAINST the missing-self argument, not for it, and is recorded for that reason** |
| **`L-D1-TRANSACTIVATOR-UNCOUPLED`** | **SATURATION IS NO LONGER THE UNEXCLUDED ALTERNATIVE — a hard ceiling is excluded BY MEASUREMENT, and two further explanations are eliminated** | **(2026-12-29)** | **0.50 → 0.65.** `K-46-D0`: the **`HLA-B` probeset `3106_at` reaches 13.6676 in the same 31-sample series** → **headroom +3.3667 log₂** over `IB120`'s 10.3010. Night 17's figure (14.6250) was the whole-array maximum over all probesets — **the wrong quantity.** `K-46-D1` **fired**: all 8 SXY-enhanceosome components above floor, `RFXAP` **+1.0822** and `RFXANK` **+1.3974** *higher* on the CIC branch. `K-46-D3`: **`CIITA` flat at background** (CIC 2.0094, *below* floor; knockdown Δ −0.0060) → **class-I-specific, not a generic transactivator artefact** | `Mechanistic` | **YES — method.** A **different statistic on the same cached data**: per-probeset within-series headroom, and two eliminations by pre-declared criteria. **NOT independent on data or provider** | **Unchanged and still unmet: a dose- or time-resolved CIC-DUX4 perturbation in which the heavy chains DO follow.** No cached resource provides one | **UNTOUCHED** | **Searched:** GSE60740 (all 31 samples, per-probeset maxima). **NOT searched:** GEO for a time-course CIC-DUX4 perturbation; protein-level class-I series | **`EXPLORING` (2 nights).** ⚠ **The raise is +0.15 and no more, because COMPRESSION remains UNEXCLUDED** — a hard ceiling is gone, sub-linear response below it is not. ⚠ **Carry that distinction in the sentence** |
| ⭐ **`L-D1-NLRC5-HLAB-NOT-CAUSAL`** | **NEW, and it DEMOTES a causal reading this project has been carrying: the tissue co-suppression of `HLA-B` and `NLRC5` is a CORRELATION INSIDE A TUMOUR-TYPE CONTRAST, not a demonstrated causal chain** | **(2026-12-29)** | **0.60.** `HLA-B` in `IB120` = **10.3010**; CIC-DUX4 **tumour** median = **10.3265** — **a difference of 0.0256. The line is already AT the branch level, and driver removal leaves it there (+0.0379)** while `TAP1` +1.6170, `NLRC5` +2.6050, `IRF1` +1.8610, `CD274` +3.8777, `PSMB9` +0.6167, `ULBP2` +1.1518 all move | `Preclinical-Cell` / `Mechanistic` | **YES — method + direction.** Generated as a reconciliation of a tension night 17 recorded, and run as an attempt to **eliminate** the explanations rather than confirm one | **A dose- or time-resolved CIC-DUX4 perturbation in which `HLA-B` follows `NLRC5` would kill this row outright** | **UNTOUCHED** | **Searched:** GSE60740. **NOT searched:** a time-resolved perturbation series; any protein-level class-I measurement | **`EXPLORING` (1 night).** ⚠ **Four explanations remain live and are NOT separated: kinetics · compression · an irreversibly-set state · `HLA-B` not being `NLRC5`-limited in this line.** ⚠ **One line, n = 4 vs 2, no p-value, transcript.** ⚠ **It constrains V3's bridge as much as V4's reading of it** |
| ⭐ **`L-V34-NKRATIO-FAVOURED`** | **NEW — on this branch a transactivator lever moves the ACTIVATING/INHIBITORY ratio the RIGHT way for NK and the WRONG way for T cells** | **(2026-12-29)** | **0.50 on the ratio direction; 0.00 that it changes any killing.** Same arm: **`ULBP2` +1.1518** (activating NKG2D ligand) and **`HLA-B` +0.0379** (inhibitory) with **`HLA-E` +0.2648** (the NKG2A brake) | `Preclinical-Cell` | **YES — data + method** (a different lever from night 11's small-molecule proxy); ⚠ **NOT independent of `CONFLICT-1`'s sources** | **A functional NK-cytotoxicity readout against a CIC-DUX4 model showing killing does NOT track ligand density. NOT runnable in silico — no such assay exists in any source read** | **UNTOUCHED** | **Searched:** GSE60740. **NOT searched:** any NK-cytotoxicity assay on a CIC-DUX4 line (none found in any source read across 18 nights) | **`EXPLORING` (1 night).** ⚠⚠ **It is CONSISTENT with `CONFLICT-1`, not independent of it** — PMID 21191066 and PMID 18657862 already found **ligand density, not class I**, moved killing. **The bridge V3 was built to deliver fails for the route it was built for and incidentally favours the route the architecture did not intend it for** — a second instance of `L-V3-CONFLICT1-TRIARM`'s fourth strand from a different lever |
| **`L-V4-IFN-INPUT`** | **The receptor-proximal tier is intact and the transducer/effector tier is suppressed — convergent with PMID 37092726 from a different data source** | **(2026-12-29)** | **0.45 → 0.55, a deliberately small raise.** `IFNGR1` −0.1702 (p = 0.32) and `JAK1` +0.2088 (p = 0.29) indistinguishable; **`STAT1` −1.5422 (p = 1.7 × 10⁻⁵)**, **`IRF1` −2.0603 (p = 5.6 × 10⁻³)**; on knockdown `IRF1` **+1.8610**, `STAT1` +0.5436 | `Mechanistic` (tissue) + `Preclinical-Cell` (knockdown) | **YES — data.** Human primary-tumour expression, where night 17's update was a published cell-line paper | **A CIC-DUX4 model in which IFN-γ alone raises surface class I without driver suppression.** ⚠ PMID 41299516 is **not** that | **UNEXAMINED** — an IFN-γ-containing route was not examined against alkylator pharmacology | **Searched:** GSE60740. **NOT searched:** phospho-STAT1 or any protein-level series; ISG panels beyond these six | **`EXPLORING`.** ⚠⚠ **`K-46-D2` carried NO CRITERION BY DECLARATION and that is load-bearing: `STAT1` and `IRF1` are THEMSELVES ISGs, so low transcript is as plausibly the CONSEQUENCE of blunted signalling as its cause, and PMID 37092726's mechanism is protein-interaction-level, which an expression table CANNOT see. An intact-looking receiver does NOT refute that paper and this table does NOT locate the block** |
| **`L-D1-MHCI`** | ⚠ **REFINEMENT, recorded not fixed (ADR-0025): the largest class-I-module deficit is half a floor effect** | **(2026-12-29)** | **1.00 on the observation.** `PSMB9` in CIC tumours = 2.2605 with **7 of 14 AT OR BELOW the floor (2.1546)** — the only panel gene with samples at floor | — (a measurement-provenance fact, **no tier**) | **`NO — SAME RUN`.** Same dataset, same estimator; the reproduction was a **gate**, not a night | n/a | **UNTOUCHED** | **Searched:** GSE60740 | **`OBSERVATION`. RETRACTS NOTHING** — direction unchanged, estimator identical. **Quote `PSMB9` as *"at or below array background in 7 of 14 CIC-DUX4 tumours"*, not as a clean −4.5053** |
| **`L-METHOD-MATERIAL-AXIS-SMALL`** | **NEW — a platform-matched, provider-matched, branch-matched decomposition of ONE of Sim 44's four confounded axes: the material axis is the SMALLEST candidate** | **(2026-12-29)** | **0.35 — deliberately low, and the ceiling is the design, not the noise.** Median \|material Δ\| over 21 non-housekeeping panel genes = **0.2289**, against Sim 44's losses of ≈2.26 (`CD276`), ≈1.98 (`ULBP3`), ≈1.83 (`NECTIN2`), ≈1.65 (`MICB`) | `Mechanistic` — ⚠ a **methods** result; **never ranked above a real-data finding** (ADR-0009) | **YES — method.** No prior night isolated any single axis of the four | **A second CIC-DUX4 line with both line and tissue measurement on one platform showing a material Δ of the same magnitude as Sim 44's losses** | **UNTOUCHED** | **Searched:** GSE60740 (the only series in this repo with same-platform CIC-DUX4 line *and* tissue). **NOT searched:** GEO for another such series | **`EXPLORING` (1 night), EXPLORATORY by declaration (`K-46-C0`).** ⚠⚠ **Four reasons it is a direction only, all declared BEFORE the run: n = 2 on the line side · `IB120` is NOT one of Sim 43's three lines · the contrast mixes line-vs-tissue with between-patient variation across 14 tumours · it decomposes ONE of four axes and CANNOT adjudicate the confound.** ⚠ **And the median UNDERSTATES per-gene risk: `PSMB9` +3.4926 and `PSMB8` +3.2481 against `HLA-A` −3.8388 and `HLA-E` −1.2419 — BOTH DIRECTIONS, so no single infiltrate story is asserted.** **It points at the COMPARATOR change as the dominant candidate; it does not establish it** |
| **`L-V4-K1-UNRESOLVED`** | ⚠ **SEVENTEENTH CONSECUTIVE NIGHT: immune-infiltrate data on the index phenotype does not exist, and the one preprint that looked like an answer is NOT one** | **(2026-12-29)** | **0.00 that K1 is resolved.** The *Tumor Immune Microenvironment of Undifferentiated Spindle and Small Round Cell Sarcomas* preprint (`10.20944/preprints202612.2830.v1`, Europe PMC **PPR1403244**, posted 2026-12-25) **is a LITERATURE REVIEW. Its abstract has no methods section, describes no cohort, no assay and no original data** — verbatim: *"In this review, we aim to explore and characterize the role of the TIME in USSRCS by providing an overview of the available literature."* | **NONE — a review is not a tier** | **`NO`** — nothing new was measured | **Any direct observation of immune engagement, or its absence, in the index phenotype** | **UNTOUCHED** | **Searched live 2026-12-29:** Crossref, Europe PMC, the DOI landing page. ⚠ **Full text NOT retrieved** — the publisher served an Akamai bot page and Europe PMC full text returned **HTTP 500**; the block was not circumvented. **So the count of CIC-rearranged cases it cites is NOT VERIFIED.** **NOT searched:** the full text by any other route | **`STALLED`, seventeenth night.** ⚠ **`L-W1-K1-bound` remains the only P1 bound and was PRE-REGISTERED AS NOT RESOLVING K1, because presence is not engagement. Saying it again.** ⚠ **It is still the closest thing to a K1 answer in seventeen nights and it is a review — which is itself the finding** |
| **`L-V4-THREEGENE-NO-COLLISION`** | **A pre-declared collision check that came back NEGATIVE — the osteosarcoma three-gene antigen-presentation score does NOT overlap the `NLRC5`/`TAP1`/`HLA-B` module** | **(2026-12-29)** | **0.95 on the non-overlap.** The three genes, read live and quoted verbatim from the abstract, are **`LYZ`, `HLA-DRA`, `CTSS`** (`10.21203/rs.3.rs-12062547/v1`, Research Square, posted 2026-12-28, Europe PMC **PPR1403732**). **Zero overlap with the class-I module.** ⚠ **And the preprint's own abstract says the three genes *"were expressed by macrophages rather than tumour cells"* — so it is a MACROPHAGE-CONTENT score, and `HLA-DRA` is class II, not class I** | **NONE — preprint, NOT peer reviewed, a lead source only** | **n/a** | n/a — a check, not a claim | **UNEXAMINED** | **Searched live 2026-12-29:** Crossref, Europe PMC, abstract. **NOT searched:** full text; whether the score transfers to round-cell sarcoma | **`OBSERVATION`. The declared collision did NOT occur, and that is the useful result** — it stops a cross-dataset narrative before it starts. ⚠ **It belongs to the TME/macrophage axis (ADR-0005 host-biology layer) and tonight's `SPP1` scan item, NOT to V4's NK/T axis. Flagged rather than forced into V4** (golden rule 8) |
| **`L-V4-ICI-BONE-SARCOMA-PRIOR`** | **A pooled ICI prior for bone sarcomas now exists and should be the number any V4 checkpoint arm is ranked against** | **(2026-12-29)** | **0.80 that the pooled figures are correctly transcribed; 0.30 that they transfer to this phenotype.** PMID **43247089** (*Front Immunol*, 2026-12-11, PROSPERO CRD420251125681, search to 2026-02-07), **31 studies / 717 patients**: **pooled ORR 11.7% (95% CI 8.0–16.1)**, DCR 48.7%, **mPFS 3.78 mo**, **mOS 10.41 mo**, grade 3–5 TRAE **30.7%** (13 studies, 453 pts). By histology: chordoma 19.4% · chondrosarcoma 17.8% · osteosarcoma 9.4% · **Ewing 5.9%**. ICI+TIL 35.9%, ICI+TKI 17.6% | `Clinical-Trial` (systematic review / meta-analysis of trial data) | **YES — data.** A pooled source new to this lane | n/a — a calibration input, not a hypothesis | ⚠ **UNEXAMINED.** ICI toxicity management is steroid-containing and therefore touches CYP3A4/CYP2B6 and alkylator prodrug activation. **Not examined** | **Searched live 2026-12-29:** Crossref, PubMed. **NOT searched:** the full text, the forest plots, the included-study list | **`OBSERVATION`, a CALIBRATION PRIOR and not a result.** ⚠⚠ **It does NOT transfer cleanly: these are BONE sarcomas and the index phenotype is a soft-tissue-presenting round-cell sarcoma with no confirmed fusion; and the authors themselves call the regimen and histology breakdowns exploratory, from *"uncontrolled between-study comparisons and very-low-certainty evidence."*** ⚠ **The Ewing 5.9% is the closest rung and it is P1, not P0** |
| **`L-V4-CELLTHERAPY-ROUNDCELL-ATTRITION`** | **A second negative OPERATIONAL datum on cell therapy in a round-cell sarcoma — and the posted result and the stated reason must not be conflated** | **(2026-12-29)** | **0.95 on the registry facts.** `NCT05120271` (BOXR1030, GPC3 CAR-T, Sotio Biotech; conditions include **myxoid/round cell liposarcoma**) is **TERMINATED**, `lastUpdatePostDate` **2026-12-28 ACTUAL**, enrolment **9 ACTUAL** across four dose levels, terminated before dose expansion. **`whyStopped` verbatim: *"Strategic decision in line with portfolio reprioritization."*** Posted results: **objective response 0 of 8** (SD 2, PD 6), **2 DLTs**, MTD and RP2D both "NA" | — (a feasibility fact, **no tier**) | **YES — data.** First read of this NCT in this lane | A future registry read returning a reinstated or successor GPC3 study enrolling a round-cell sarcoma | **UNTOUCHED** | **Searched live 2026-12-29:** ClinicalTrials.gov API v2, HTTP 200. **NOT searched:** sponsor press releases, conference abstracts | **`OBSERVATION`, perishable — re-verify before any reuse.** ⚠⚠ **ADR-0013 attrition reason: R5 (commercial/operational). The stated reason cites NO biological, target, safety or enrolment failure, so R1 is NOT supported.** ⚠ **The 0-of-8 response rate is a FACT IN THE POSTED RESULTS and is NOT given as the reason for stopping. Do not read it either way about the target, and do not merge the two** |
| **`L-V4-REGISTRY-N18`** | **Six further trials verified live and absent from the catalog** | **(2026-12-29)** | **0.95.** All HTTP 200, all `lastUpdatePostDate` **2026-12-28 ACTUAL** — see §5 | — (feasibility facts, no tier) | **YES — data** | n/a | **UNEXAMINED** | **Searched live 2026-12-29:** ClinicalTrials.gov API v2 | **`OBSERVATION`, perishable.** ⚠ **None of these is an access route for anyone. Eligibility is determined by those trials' investigators and by no one else** (`SCOPE.md`) |
| **`L-V4-MICROBIOME-PMIDS-RESOLVED`** | **The three microbiome citations this lane's agent file carries WITHOUT PMIDs are real, and none includes a sarcoma patient** | **(2026-12-29)** | **0.95 on the identifiers.** **Routy 2018 = PMID 29097494** (*Science*; NSCLC/RCC/urothelial; **n = 249** — ⚠ **the count is from secondary open-access sources, NOT the primary text, which was behind a bot check: NOT VERIFIED**). **Gopalakrishnan 2018 = PMID 29097493** (*Science*; melanoma; 112 enrolled, 89 eligible, 43 faecal, 25 metagenomes). **Davar 2021 = PMID 33542131** (*Science*; PD-1-refractory melanoma; 16 enrolled, 15 evaluable, 3/15 objective responses) | `Clinical-Trial` / `Preclinical-Animal` mixed — **but see the status column** | **YES — data** (identifiers resolved live where the agent file carried none) | n/a | **UNEXAMINED** | **Searched live 2026-12-29:** PubMed E-utilities, PMC. **NOT searched:** supplementary materials of Gopalakrishnan and Davar; Routy's primary full text | **`OBSERVATION`, and it closes a citation-integrity gap: `.claude/agents/v4-lead.md` names all three with NO PMIDs.** ⚠⚠ **"sarcoma" does not appear in the PMC text of either melanoma paper, and none of the three tumour types in Routy is a sarcoma. The microbiome→checkpoint evidence is melanoma and NSCLC/RCC/urothelial and DOES NOT TRANSFER CLEANLY to this phenotype** — and the index phenotype's route is NK/missing-self, where no microbiome evidence of any kind was found |

## 5. Registry verification — seven trials, read live 2026-12-29

All seven returned **HTTP 200** from `clinicaltrials.gov/api/v2`; **every record shows
`lastUpdatePostDate` 2026-12-28, type ACTUAL**; `whyStopped` is **null** for all but `NCT05120271`.

> ⚠⚠ **None of these is an access route for anyone. They are registry facts. Eligibility is determined
> by those trials' investigators and by no one else** (`SCOPE.md`). `NCT07089992` (URSa-1) and
> `NCT06820957` were **not** re-read — already in the catalog with correct status.

| NCT | Title (verbatim) | Status | Phase | Enrolment | Relevance to this phenotype |
|---|---|---|---|---|---|
| `NCT07741877` | *"A Study of Lifileucel (Tumor-infiltrating Lymphocytes) in Adults With Advanced Soft Tissue Sarcoma"* | **RECRUITING** | 2 | 80 est. | Conditions are **UPS and DDLPS** — **not** round-cell. A TIL platform reaching STS at all is the signal; the histologies are not this one |
| `NCT07988799` | *"CaTeVac in Patients With Skin Melanoma and Soft Tissue Sarcomas"* | ACTIVE_NOT_RECRUITING | 2 | 295 **ACTUAL** | Cancer-testis-antigen vaccine, **STS excluding GIST**. **Fusion-agnostic** — CT antigens need no junction. The largest enrolled sarcoma-inclusive vaccine study found this run |
| `NCT05269381` | *"Personalized Neoantigen Peptide-Based Vaccine in Combination With Pembrolizumab for Treatment of Advanced Solid Tumors"* | RECRUITING | 1/2 | 138 est. | ⚠ **Over 100 conditions, and NO sarcoma entry** except uterine *"Carcinoma or Carcinosarcoma"*. **Not a sarcoma study.** Also includes cyclophosphamide and sargramostim |
| `NCT05488366` | *"Immunotherapy Combined With Radiotherapy for Metastatic Sarcoma"* | ACTIVE_NOT_RECRUITING | **EARLY_PHASE_1** | **8 ACTUAL** | Pembrolizumab + radiation, *Sarcoma, Soft Tissue*. **n = 8 — read it as a feasibility signal, not an efficacy one** |
| `NCT06333314` | *"Dostarlimab for Locally Advanced or Metastatic Cancer (Non-colorectal/Non-endometrial) With Tumor dMMR/MSI"* | RECRUITING | 2 | 120 est. | Includes *Soft Tissue Sarcoma*, but **gated on dMMR/MSI**, which is rare in round-cell sarcoma and **unmeasured in the index phenotype** |
| `NCT06066138` | *"A Study of Therapeutic Drug Monitoring-Based Atezolizumab Dosing"* | RECRUITING | 1 | 30 est. | Sarcoma entry is **alveolar soft part sarcoma** only. A **dosing-methodology** study |
| ⚠ `NCT05120271` | *"BOXR1030 T Cells in Subjects With Advanced GPC3-Positive Solid Tumors"* | **TERMINATED** | 1/2 | **9 ACTUAL** | Conditions include **myxoid/round cell liposarcoma** — see the dedicated row in §4 |

**Also verified live:** PMID **43249733** (B7-H4 / small bowel GIST, the lead source for Sim 46) ·
PMID **43247089** (the ICI bone-sarcoma meta-analysis, §4) · Europe PMC **PPR1403244** and
**PPR1403732** (the two preprints) · PMIDs **29097494 / 29097493 / 33542131** (Routy / Gopalakrishnan /
Davar — which this lane's agent file names with **no PMIDs at all**).

## 6. UNEXAMINED vs UNSUPPORTED

**A reader must be able to tell a V4 claim we disproved from one we never looked at. These are different
epistemic states and this lane has conflated them before.**

### 6.1 UNSUPPORTED — looked at, and the evidence came back against

| Claim | What killed it | How hard |
|---|---|---|
| **`VTCN1`/B7-H4 as a branch-discriminating target in round-cell sarcoma** | `K-46-B1` fired on 2 of 3 clauses; below the expressed bar in **24/24 Ewing and 3/3 CIC lines**, within +0.21 of the array floor in **both** tumour entities; **two platforms, two materials, one answer** | **Strong for transcript.** Overturnable only by protein |
| **`CD276`/B7-H3 as a *complete-separation* branch target** | Night 17: Δ +2.58 → +0.3165, p = 0.11, **not above the comparator maximum** — the form the claim took | Strong. **The direction survives at 0.45; the separation form does not** |
| **`STEAP1`-CAR route** | Night 17: near-background in **both** entities in tissue. **This run reproduced it exactly (−7.3823 on lines) as a gate.** The route stays closed; the *kind* of claim closing it changed | Strong, but ⚠ **confounded with the comparator change** |
| **Saturation as a hard ceiling for `HLA-B`** | `K-46-D0`: the probeset reaches **13.6676 in the same series**, headroom **+3.3667** | **Measured.** ⚠ **Compression remains UNEXCLUDED** |
| **A missing SXY-enhanceosome component** | `K-46-D1` **fired**; two components *higher* on the CIC branch | Strong for transcript |
| **A generic transactivator artefact** | `CIITA` flat and **below floor** everywhere while `NLRC5` moves +2.6050 | Strong — the control night 17 lacked |
| **`NLRC5` as the demonstrated cause of `HLA-B` suppression** | Driver removal moves `NLRC5` +2.6050 and `HLA-B` +0.0379; the line already sits **at** the branch tissue level (10.3010 vs 10.3265) | **Moderate** — one line, four alternatives unseparated |
| **"Three strikes" / a counter over non-signalling NK encounters** | `L-W1-A` **KILLED** — three independent adverse literature lines | Strong |
| **Silence alone as a safe NK trigger** | `L-W1-K3` **`OWNER-READY`** — an AND-gate is *necessary*. ⚠ **A negative result and a design constraint, not something to act on**, and its first night rests on **A673, one of five rows under `PatientID` `PT-IAac7b`, four of them engineered isogenic derivatives of it** — a **labelling/provenance consequence, not a challenge to the finding** (ADR-0033) | Strong |
| **Junction-specific vaccine / CAR-T / TCR-T** | **Fusion-contingent and held.** D1+D2 ≈ 0.42, and on D1 the fusion is **cryptic, so no breakpoint peptide can be designed** | Strong as a *feasibility* block; **no negative biology implied** |
| **`[FH-N17.1]` — IFN-γ/JAK–STAT1 as the druggable layer above a non-druggable transactivator** | `L-V3-FH-N17.1-KILLED` — PMID **37092726**: the fusion's own CTD inhibits IFN-γ induction of ISGs *in a sarcoma cell line*, so the proposed layer is the layer the driver already occupies | Strong |

### 6.2 UNEXAMINED — never looked at, or looked at and **blocked**

| Gap | State | What is blocking |
|---|---|---|
| ⚠⚠ **`K1` — any direct observation of immune engagement, or its absence, in the index phenotype** | **UNEXAMINED, SEVENTEENTH CONSECUTIVE NIGHT** | **No such data exists in any source read.** The one preprint that looked like an answer **is a literature review with no cohort, no assay and no original data.** `L-W1-K1-bound` is P1 and was **pre-registered as NOT resolving it, because presence is not engagement** |
| **Surface protein, anywhere in V4** | **UNEXAMINED** | Everything in this vector is transcript. **`L-V4-IMMUNOPEPTIDOME` is `NOT RUN` and is not runnable at all.** Surface pMHC-I is unmeasured in this tumour class |
| **Whether any effector kills a CIC-DUX4 cell** | **UNEXAMINED** | **No NK-cytotoxicity assay against a CIC-DUX4 line exists in any source read across 18 nights.** It would resolve `CLIN-1` directly where no amount of expression data can |
| **B7-H4 / B7-H6 / ICOSLG at protein level** | **UNEXAMINED** | IHC/flow — **not runnable in silico**, named as such |
| **`NCR3LG1`/B7-H6 in primary tissue** | **UNEXAMINED — a COVERAGE GAP** | No probeset on GPL17811. **Never a zero, never branch absence** (ADR-0026) |
| **CIC-DUX4 branch gene dependency** | **BLOCKED** | **`n = 0` in the DepMap CRISPR matrix**; Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false`. **BioGRID ORCS, GEO custom screens and bioRxiv NOT searched.** **Every CRISPR number anywhere in this repo is an Ewing-proxy P1 number** |
| **Whether the material axis explains Sim 44's loss** | **PARTLY EXAMINED tonight — one of four axes** | Arm C decomposes material only, at n = 2, with a line that is not one of Sim 43's three. **The comparator axis — the dominant candidate — remains unexamined** |
| **PD-L1 protein / IHC in CIC-rearranged sarcoma** | **UNEXAMINED** | Not searched. The tonight finding is transcript |
| **Whether a dose- or time-resolved CIC-DUX4 perturbation exists** | **NOT SEARCHED** | GEO was not searched for one this run. **No claim that none exists** (ADR-0026) |
| **Microbiome → NK / missing-self** | **UNEXAMINED, and the gap is structural** | All three anchor papers (29097494, 29097493, 33542131) are **checkpoint-response** studies in **melanoma and NSCLC/RCC/urothelial**. **No microbiome evidence of any kind bears on the NK/missing-self route**, which is this vector's strongest lever |
| **Every mRNA-dependency in V4** | **UNEXAMINED** | **`CLIN-10` carries mRNA dependency `C-1` as UNEXAMINED.** There is **no night-18 mRNA summary** (this is a single-lane night). **No resource block stands in the way — only dispatch** |
| **The `V2 × V4` reservoir pair** | **BLOCKED** | Sim 42: **0 of 7** ferroptosis agents in GDSC2 8.5 from 286 drugs. Blocked: `cancerrxgene.org/api` HTTP 410, PharmacoDB, PRISM/CTRP. **NOT searched: LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID ORCS, GEO custom screens, bioRxiv.** **The next action is a SEARCH, not a computation** |
| **ICI toxicity management vs alkylator pharmacology** | **UNEXAMINED, and I am flagging it as the lane's biggest unexamined axis** | Steroid-containing IO toxicity management touches CYP3A4/CYP2B6, and cyclophosphamide and ifosfamide are both **CYP-activated prodrugs**. **No V4 entry has ever been examined on this axis** |

## 7. Alkylator-response calls — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED

The phenotype's defining course is **>95% necrosis to first-line VDC/IE** and **complete radiographic
response of relapsed lung nodules to four cycles of ifosfamide**, reading as **repair-proficient**.
**That response is the thing being studied, so it is also the thing not to break.** `UNEXAMINED` is a
coverage state, not a fourth value.

| V4 route | Call | Reasoning |
|---|---|---|
| Surface-antigen expression findings (`VTCN1`, `CD276`, `ICOSLG`, `NCR3LG1`, `STEAP1`) | **UNTOUCHED** | Expression measurements on targets nobody is administering touch no pharmacology |
| The class-I / transactivator / IFN-receiver measurements | **UNTOUCHED** | Same |
| **Allogeneic NK or CAR-NK** | ⚠ **UNEXAMINED — and this is the lane's most consequential gap** | **Lymphodepletion-conditioned cell therapy is typically cyclophosphamide-based.** Cyclophosphamide is a CYP-activated prodrug, and inflammation-driven CYP3A4/CYP2B6 downregulation sits on the same axis. **Whether conditioning competes with, or re-primes, the alkylator response in a phenotype defined by that response has never been examined in this project** |
| **Autologous T-cell / TIL** (`NCT07741877`) | ⚠ **UNEXAMINED** | Same lymphodepletion axis |
| **Checkpoint blockade (PD-1/PD-L1/CTLA-4)** | ⚠ **UNEXAMINED** | Not the ICI itself — **its toxicity management.** Steroids touch CYP3A4/CYP2B6 |
| **IL-15 superagonist** | ⚠ **UNEXAMINED** | No alkylator-axis examination exists |
| **Oncolytic virus** | ⚠ **UNEXAMINED** | Fusion-agnostic and `Theoretical`; **Ewing/round-cell data show *low* susceptibility and no CIC-DUX4 OV data exist.** Alkylator axis never examined |
| **Driver suppression + PD-1/PD-L1 blockade** (tonight's `CD274` finding) | ⚠ **UNEXAMINED, and explicitly so** | Both legs are unexamined on this axis. **Do not read `UNTOUCHED` into it because the underlying measurement is untouched** |
| **Anti-inflammatory conditioning of the TME** | ⚠ **HAZARD-SHAPED and UNEXAMINED** | Per ADR-0006's inflammation-state lens, **lowering inflammation is not the same as improving anti-tumour immunity**; and inflammation-driven CYP downregulation means *raising* CYP activity could alter prodrug activation in either direction. **Direction unknown** |

> **No route in V4 is currently called BLUNT, and no route is currently called PROTECT.** That is not a
> clean bill of health — **it is because the cell-therapy, checkpoint-toxicity and IL-15 legs have never
> been examined on this axis at all.** A lane that reported only `UNTOUCHED` here would be misreporting.

### 7.1 Dietary track — **EMPTY tonight, with the reason**

**No dietary or supplement candidate was generated or advanced this run**, so `sarcoma-chemo-interactions`
had nothing to screen and was not run vacuously. Tonight's work is entirely expression-level and
registry-level. **The dietary track is empty by outcome, not by omission** — and the microbiome leg,
which is where V4's dietary content would come from, is the one whose anchor evidence (§4,
`L-V4-MICROBIOME-PMIDS-RESOLVED`) **does not transfer cleanly and says nothing about the NK route.**

### 7.2 Clinical / experimental track — tagged, with driver applicability

| Route | Driver applicability | Status |
|---|---|---|
| Allogeneic NK / CAR-NK (non-junction target) | **fusion-agnostic** | `Theoretical` / `Preclinical-Cell`; ⚠ `CLIN-5` carries a direct negative — **GD2-CAR-NK FAILED to clear Ewing xenografts (PMID 28197367)** |
| IL-15 superagonist | **fusion-agnostic** | `Clinical-Trial` in other diseases; no round-cell data |
| Checkpoint blockade | **fusion-agnostic** | `Clinical-Trial`. **Prior: pooled ORR 11.7%, Ewing 5.9%** (PMID 43247089); SARC028 **Ewing 0/13** |
| Antibody/ADCC against a surface antigen | **fusion-agnostic** | ⚠ **No validated antigen as of tonight** — `CD276` demoted, `VTCN1` dead, `STEAP1` closed, GD2 unresolved in both directions, `ICOSLG` sign unresolved |
| Oncolytic virus | **fusion-agnostic** | `Theoretical`. Gating experiment is a **tropism screen** |
| Cancer-testis-antigen vaccine (`NCT07988799`) | **fusion-agnostic** | `Clinical-Trial`; CT antigens need no junction |
| **Junction-specific vaccine / CAR-T / TCR-T / junction ASO** | ⚠ **`fusion-confirmed only` — HELD** | Needs both a real fusion **and** a resolved junction. **D1+D2 ≈ 0.42, and on D1 the fusion is cryptic, so no breakpoint peptide can be designed** |
| **Driver suppression + PD-1/PD-L1 blockade** (tonight) | ⚠ **`fusion-confirmed only`** — requires a driver to suppress | `[Forward Hypothesis]`, below |

### 7.3 `[Forward Hypothesis]` entries

**`[FH-N18.1]` — The IFN-axis deficit on this branch is one lesion, and relieving it induces its own
brake.**
*Statement.* On the CIC-DUX4 branch, low surface class I, low immunoproteasome, low `TAP1` and low PD-L1
are **a single IFN-axis deficit downstream of driver-mediated STAT1 antagonism**, not four independent
properties — and any intervention that relieves it will **co-induce `CD274`/PD-L1**, converting an
immune-cold tumour into a PD-L1-positive one rather than into a cleared one.
*Mechanistic basis.* `CD274`, `PSMB9`, `TAP1`, `STAT1` and `IRF1` are all ISGs. Tonight: all five are
low in CIC-DUX4 primary tumours (`CD274` δ = −1.000, p = 1.7 × 10⁻⁵; `STAT1` p = 1.7 × 10⁻⁵; `IRF1`
p = 5.6 × 10⁻³) while the receptor-proximal tier is intact; and on CIC-DUX4 knockdown `CD274` rises
**+3.8777** — more than `NLRC5` — with `IRF1` **+1.8610**. PMID **37092726** supplies the protein-level
mechanism.
*Study design that would test it.* A **dose- and time-resolved** CIC-DUX4 perturbation in a CIC-DUX4
model, reading surface class I, surface PD-L1 and the ISG core **by flow at matched timepoints**, with a
pre-registered prediction that **surface PD-L1 rises before or with surface class I**. The clean
falsifier: **surface class I rises without PD-L1.**
*Falsifier.* Any CIC-DUX4 model in which driver suppression raises class I while PD-L1 stays at
background. ⚠ **Tagged `fusion-confirmed only`** — it requires a driver to suppress. Tier
`Mechanistic`/`Preclinical-Cell`. **Why not yet tested:** no time-resolved CIC-DUX4 perturbation series
was found in any cached resource, and GEO was **not searched** for one this run.

**`[FH-N18.2]` — The architecture's bridge is pointed at the wrong effector, and the evidence for that
is now internal.**
*Statement.* On this branch a transactivator-level lever produces an **NK-favourable and T-cell-useless**
ligand shift: activating NKG2D ligand up, inhibitory heavy chain flat, NKG2A brake barely moved.
Therefore **"V3 enables V4" should be re-specified as "V3 enables V4's NK leg, not its T-cell leg."**
*Mechanistic basis.* Same arm: `ULBP2` **+1.1518**, `HLA-B` **+0.0379**, `HLA-E` **+0.2648**, with
`TAP1` +1.6170 and `PSMB9` +0.6167 — loading machinery up, heavy chain not. Converges with
`CONFLICT-1`'s primary sources, where **ligand density, not class I, moved killing** (PMID 21191066,
PMID 18657862).
*Study design that would test it.* A CIC-DUX4 model under a transactivator-raising lever, assayed in
**parallel** for (i) NK-mediated lysis with and without NKG2D blockade and (ii) antigen-specific CD8
killing, with the pre-registered prediction that **the NK arm gains and the CD8 arm does not.**
*Falsifier.* A transactivator lever that raises **surface** class-I heavy chain, or an NK assay where
blocking NKG2D does not abolish the gain. **Fusion-agnostic** on the effector side; the *lever* is
fusion-contingent. Tier `Theoretical`/`Preclinical-Cell`. **Why not yet tested:** **no NK-cytotoxicity
assay against any CIC-DUX4 model exists in any source read** — the seventeen-night `K1` gap in another
form.

**`[FH-N18.3]` — The comparator, not the material, is what collapsed Sim 43.**
*Statement.* Sim 44's enrichment loss is **predominantly attributable to the comparator change** (24
Ewing lines → 7 EWSR1-NFATc2 tumours) rather than to tissue-vs-line, array-vs-RNA-seq or provider.
*Mechanistic basis.* Arm C: holding platform, provider **and branch** constant and varying only the
material gives a median \|Δ\| of **0.2289** across 21 panel genes, against Sim 44's losses of ≈1.65–2.26.
*Study design that would test it.* Exactly the computation `L-V4-NKLIGAND-BRANCH-PRESENT` already
declared for its third night: **the panel in a CIC-DUX4 cohort against an EWSR1::ETS Ewing comparator on
one platform.** If the enrichment returns against a Ewing comparator, the comparator was the cause.
*Falsifier.* The enrichment fails against a Ewing comparator too. **Fusion-agnostic.** Tier
`Mechanistic`. ⚠ **It is a methods hypothesis and must never be ranked above a real-data finding**
(ADR-0009). **Why not yet tested:** no such cohort was searched for this run.

## 8. Is V4 still the vector most likely to reach an immunotherapy?

**For `vector-comparison.md`. My reading: YES — narrowly, and for a reason that has changed.**

> **Coordination note, checked at write time.** A concurrent orchestrator session committed
> `35e69b1` tonight, which **withdraws the stale `CD276` complete-separation claim in place in four
> places in `vector-comparison.md`** and re-marks §7.4's antigen question **"REOPENED, not answered."**
> **Sim 46 answers that reopened question negatively for the one candidate tonight's scan proposed.**
> My §8 is written against the post-`35e69b1` text, not the text I first read. **I committed nothing;
> that session swept my sim files into its commits.**

**What tonight takes away.** §7.4's recommendation is now hollow at its centre. It named `CD276` as the
antigen V4's internal pairing *"should be rebuilt on"*; `CD276` is demoted and the claim is now
withdrawn in place, **and the search for a substitute ran tonight and failed.** `VTCN1` is dead, `STEAP1` is closed, GD2 is unresolved in both
directions, `NCR3LG1`/B7-H6 reads **low**, and `ICOSLG` has an unresolved sign and a 0.0066 log₂ tissue
margin. **V4's strongest named structure — ADCC + NK effector — currently has no validated antigen.**
That is a real subtraction and §7.4 must say so.

**What tonight adds, and it is not small.** The `CD274` result supplies, for the first time in this
project, a **mechanistic reason** for the checkpoint failure rather than a restatement of it: the ligand
PD-1/PD-L1 blockade depends on is **at array background in CIC-DUX4 primary tumours with complete
separation downward**, and it sits inside **one coherent IFN-axis deficit** with class I, `PSMB9`,
`TAP1`, `STAT1` and `IRF1`. That converges with the independently-verified pooled prior (**ORR 11.7%,
Ewing 5.9%**, PMID 43247089) and with SARC028's **Ewing 0/13**. **A vector that can explain its own
negative results is in better shape than one that merely records them.** And the NK-ratio finding
sharpens where the remaining room is.

**Why it still ranks first, stated as the comparison rather than as advocacy.** The ranking was never
*"V4 has a validated antigen."* It is relational, and the comparators have not improved:

- **V3** is the vector whose entire architectural purpose is to enable V4, and tonight **constrains it
  further on its own terms** — the bridge's loading machinery responds and its heavy chain does not. Its
  flagship p300/CBP route is **F4** with no open solid-tumour trial, and its EZH2 arm carries a
  **myeloid second-primary-malignancy hazard on an axis the alkylator frame does not even capture**.
- **V1** reads toward CDK4/6 **resistance** on this branch (3 of 4 PMID 38438376 biomarkers), **acts on
  the bulk the chemotherapy already handles twice**, and carries an exposure-lowering PK hazard.
- **V2** is the most generic vector and its best pair-level idea is **blocked in four named resources and
  unsearched in six**.
- **mRNA** is **unexamined** and there is no night-18 summary to consume.
- **V4's substrate premise survived its hardest test**: presence replicated in **14 primary tumours / 14
  patients** (`K-44-A1` did not fire), and **the loss was on enrichment, against a different comparator**
  — which tonight's Arm C suggests is the dominant confound. **"Enrichment not replicated against a
  DIFFERENT comparator", never "refuted in tissue."**

**So: V4 stays first, but the one-sentence answer changes.** It is no longer *"V4, because Sim 43 found
the substrate for the NK/ADCC routes present."* It is:

> **V4 stays first because it is the only vector whose central premise has been tested in primary human
> tumours from 14 patients and survived, and because it is now the only vector that can explain its own
> clinical failures mechanistically — not because it has a target. It has no validated antigen tonight,
> and §7.4 should say "V4 has no validated replacement antigen" rather than name one.**

⚠ **And the thing that would unseat it is unchanged and unmoved: `K1`.** Seventeen consecutive nights.
Tonight's candidate answer turned out to be **a literature review**.

## 9. What I could not establish

1. **Anything at protein level.** Every number tonight is transcript, on two platforms. **No V4 claim
   has ever been surface-verified in this tumour class**, and `L-V4-IMMUNOPEPTIDOME` is not merely `NOT
   RUN` — it is **not runnable**.
2. **`K1`, for a seventeenth night.** And the preprint that looked like it might be an answer **has no
   methods section, no cohort and no original data**. ⚠ Its **full text was NOT retrieved** — the
   publisher served an Akamai bot page and Europe PMC returned **HTTP 500**, and I did not circumvent
   the block. **So the number of CIC-rearranged cases it discusses is NOT VERIFIED.**
3. **Whether `IB120` is a CIC-DUX4 line by any provider other than the GEO submitter.** Cellosaurus and
   Cell Model Passport were **NOT SEARCHED** this run. No claim that it is absent from them.
4. **Whether compression (as distinct from a hard ceiling) explains the `HLA-B` flatness.** `K-46-D0`
   excluded the ceiling by measurement and **explicitly left compression open**, per the rule declared
   before the number was seen.
5. **Which of four explanations accounts for the `NLRC5` → `HLA-B` dissociation.** Kinetics, compression,
   an irreversibly-set state, and `HLA-B` simply not being `NLRC5`-limited in this line are **not
   separated**, and separating the first from the third needs a time-resolved perturbation **that I did
   not search GEO for**.
6. **Whether B7-H4 has been reported in round-cell sarcoma in the literature.** The negative rests on
   data; **the absence of a contrary publication was not checked.** ADR-0026: **not searched**, never
   "does not exist."
7. **Routy 2018's cohort size from its primary source.** 249 comes from secondary open-access articles;
   the primary text was behind a bot check. **NOT VERIFIED.**
8. **Whether the comparator axis really is what collapsed Sim 43.** Arm C decomposes **one of four**
   axes, at **n = 2**, with a line that is **not one of Sim 43's three**, mixing material with
   between-patient variation across 14 tumours. It **points**; it does not establish.
9. **Any alkylator-axis assessment of V4's cell-therapy, checkpoint-toxicity or IL-15 legs.** §7 reports
   these as `UNEXAMINED` and that is the honest state — **not `UNTOUCHED`**.
10. **Anything about this run's night number.** §4 flags the register discrepancy; **I did not resolve
    it**, because renumbering unattended would silently rewrite every row's promotion history.

### Red-team pass (ADR-0017), recorded

- **Load-bearing assumption.** That a near-floor array intensity means "not expressed." **Flip test
  survived:** the DepMap RNA-seq leg answers independently on a different platform, material and
  provider and gives the same answer, so the B7-H4 negative does not depend on it.
- **Disconfirmation.** I searched the *data* for the opposite and not the *literature* — recorded at
  §9.6. The lead source's own framing (*site-specific*) **predicts** the negative, so the result is
  concordant with it rather than in tension, which is the weaker kind of confirmation.
- **Alternative outside this lane.** The `CD274` induction is **as much a V3 finding as a V4 one** (it is
  a consequence of a V3-style lever). And the `LYZ`/`HLA-DRA`/`CTSS` score is a **macrophage-content**
  score — host-biology / TME axis (ADR-0005) and tonight's `SPP1`/macrophage scan item, **not** V4's
  NK/T axis. **Flagged for a possible supplementary team rather than forced into a vector** (golden
  rule 8).
- **Steer audit.** The brief named B7-H4 as *"a natural replacement candidate"*. **I tested it rather
  than confirmed it, with a criterion written to kill it, and it died.** The brief also named the
  three-gene overlap as *"a cross-dataset collision worth a kill criterion"* — **the collision did not
  occur**, and the three genes are class-II/macrophage, not class-I. Both steers reframed the search;
  **neither supplied an evidence tier**, and neither survived as proposed.
- **Over-hedging check.** One pass, then stop. The two findings I am most confident in are a **negative**
  (`VTCN1`) and a **measurement that eliminated three explanations** — both of which are harder to be
  wrong about than any positive claim in this summary, and both are stated without hedging.

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a
testing or treatment recommendation. Nothing here is an access route for any person, and nothing here
applies to any individual's regimen (`SCOPE.md`, normative).*
