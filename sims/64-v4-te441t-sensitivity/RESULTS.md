# RESULTS — Sim 64: V4's with-and-without-`TE441T` sensitivity pass

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis.**
> **Provenance, not statistics, and NOT a biological claim in any vector** (golden rule 8).

**Night 23, 2027-01-02. Orchestrator, main thread, `claude-opus-5`. Nothing fetched.**
Night 22 §9 **priority 1**, and it was named there as *"the cheapest open item in the repository"* —
**arithmetic on two committed CSVs**, which is what it turned out to be, and it **did not turn out to be
cheap in consequence.**

---

## 0. One-paragraph answer

**V4's DepMap CIC-branch LINE figures are MORE sensitive to the contested `TE441T` label than V3's were, and
the sensitivity lands on the antigen-presentation axis — which is the axis tonight's headline paper is
about.** `K-64-A1` **FIRES** on **3 distinct genes** (`B2M`, `CD276`, `PSMB9`), against V3's Sim 58 firing on
**1 of 91**. `K-64-B1` **FIRES** on **exactly one weakening verdict flip, and it is `NLRC5`** — the single
gene this night's scan made load-bearing, whose published *"expressed on the CIC branch"* call is carried
**entirely by the contested line** (median 1.2928 → **0.8629** across a 1.0 bar). `K-64-C1` **FIRES** at
**0.7903**, reproducing Sim 58's extreme-value pattern — but **only half of it**: `TE441T` is the *extreme*
line more often than chance, and is **NOT** predominantly the *high* line once duplicate rows are collapsed
(0.6522, **below** the 2/3 null, against Sim 58's 0.6923 above it). ⚠⚠ **Nothing here resolves the label,
retracts a figure or drops a line. It says which V4 numbers a reader must now quote with a qualifier.**

---

## 1. `K-64-G0` — the adequacy gate, evaluated FIRST, PASSES 4/4

| Clause | Result |
|---|---|
| **(a)+(b)** every row's published median reproduces as the median of its own stored values, at 4 dp, with exactly 3 values | ✅ **35/35** sim43 rows and **27/27** sim46 rows. **62/62, no defect** |
| **(c)** line order read from each sim's **own verdict JSON**, `TE441T` / `ACH-000772` at index 0 | ✅ **PASS** — `['TE441T','NCCCDS1X1C1','NCCCDS1X3C1']` and `['ACH-000772','ACH-002795','ACH-002796']`, **not guessed from column position** |
| **(d)** `NLRC5` cross-file anchor: two sims, two scripts, same night-18 run, must agree to 4 dp | ✅ **PASS** — sim43 `[1.4594, 0.4330, 1.2928]` / Ewing median `0.8196` **identical** to sim46's |

⭐ **Clause (d) is the only clause here that is not a self-check**, and it is why it was written: Sim 64 reads
two derived tables rather than the DepMap matrix, so the cheapest available independence is **one gene in
both tables, computed by different scripts.** It agrees exactly.

⚠ **The gate's confounder clause was declared and did not have to be invoked:** a disagreement at or below
the files' own printed precision would have been recorded as *"reproduces AT PRINTED PRECISION"* rather than
as a failure, because a differing precision is a different quantity and not a failed reproduction
(ADR-0030). **Nothing needed that escape; the agreement is exact at 4 dp.**

---

## 2. `K-64-A1` — **FIRES.** 5 rows / **3 distinct genes** move ≥ 0.50 attributably to `TE441T`

**Pre-registered:** magnitude **T1 = 0.50 d(log2TPM+1)**, taken deliberately from V3's `K-58-B1` so the two
passes are comparable. **Confounder:** an n = 3 → n = 2 median change is a **different estimator** and
guarantees movement on its own, so a gene counts as label-attributable **only** if `TE441T`'s
leave-one-out movement is both ≥ T1 **and the largest of the three LOO variants**.

| Source | Gene | Panel | The three CIC values (`TE441T` first) | Published median → without `TE441T` | Move | Published Δ vs Ewing → without |
|---|---|---|---|---|---|---|
| sim46 | **`PSMB9`** | `CLASSI_CONTEXT` | **1.6599** / 0.0286 / 1.6554 | 1.6554 → **0.8420** | **0.8134** | **+0.5277 → −0.2856** ⚠⚠ **the sign flips** |
| sim43 + sim46 | **`B2M`** | class-I context | **8.3930** / 8.5781 / 9.8791 | 8.5781 → **9.2286** | **0.6505** | −2.0227 → **−1.3721** |
| sim43 + sim46 | **`CD276`** | surface target / B7 context | **7.8779** / 6.2730 / 7.3598 | 7.3598 → **6.8164** | **0.5434** | +2.5767 → **+2.0332** |
| sim43 | `MCAM` | surface target | **6.7104** / 2.7570 / 1.7004 | 2.7570 → 2.2287 | 0.5283 | ⚠ **NOT attributable** — `NCCCDS1X3C1` is the larger mover |

**Rows scored: 62. Attributable rows: 5. Distinct genes: 46. Attributable distinct genes: 3 (6.5%).**
⚠ **Both denominators are given because the script's choice to score 16 genes ONCE PER FILE was declared
before the run and inflates both numerator and denominator.** `B2M` and `CD276` each appear twice; `PSMB9`
once, because Sim 43's panel does not contain it.

⚠ **One gene moves ≥ T1 under ALL THREE LOO variants** and is therefore an **estimator artefact by the
pre-registered confounder clause, not a label sensitivity**: `MCAM` (sim43), whose three values span
6.7104 → 1.7004.

### ⚠⚠ What this means next to V3's Sim 58, and the comparison is the point

| | V3's Sim 58 (night 22) | **V4's Sim 64 (tonight)** |
|---|---|---|
| Genes scored | 91 | 46 distinct (62 rows) |
| **Attributably moved at T1 = 0.50** | **1** (`DHRS3`) | **3** (`B2M`, `CD276`, `PSMB9`) |
| Rate | 1.1% | **6.5%** |
| Median \|LOO\| for `TE441T` | 0.1196 | **0.1762** |
| Median \|LOO\| for the other two lines | 0.2196 | **0.2447** |

⭐ **The direction of the reassuring headline reproduces: `TE441T` still moves the figures LESS than either
other line** (0.1762 vs 0.2447), for the reason Sim 58 gave — **it is usually the extreme value and a
3-median ignores extremes.** ⚠⚠ **But V4's attributable rate is ~6× V3's, and it is not explained by panel
size.** The plain reading is that **V4's panels contain more genes where one line carries the median**, which
is a property of a 3-line estimator on genes with one near-absent line, and `PSMB9` is the worked example:
**one line at 0.0286 — essentially at the 0.1 detection floor — so the published median is the mean of the
two survivors and drops by 0.81 when one of them is removed.**

---

## 3. `K-64-B1` — **FIRES**, on exactly one weakening flip, and it is tonight's gene

**Pre-registered:** a published **binary verdict cell** flips (sim43's `cic_expressed`, median ≥ 1.0, and
sim43's `branch_absent`, all CIC values below the Ewing median). **Confounder:** with n = 2 the *"all below"*
condition has one fewer chance to fail, so a `branch_absent` flip **toward True is mechanically easier** and
is **not** evidence about the label — **only a flip that WEAKENS a published claim is material.**

**70 verdict cells checked (35 genes × 2). 14 flips. 13 artefacts. 1 material.**

> ⚠⚠ **`NLRC5`, `cic_expressed`: True → False.** Median **1.2928 → 0.8629** against the **1.0** expressed
> bar. The three values are **`TE441T` 1.4594 / `NCCCDS1X1C1` 0.4330 / `NCCCDS1X3C1` 1.2928**. ⚠⚠ **So
> V4's published "NLRC5 is expressed on the CIC branch" line call rests on two lines, ONE OF WHICH IS THE
> CONTESTED ONE, and without it the median falls below the bar.**

**The 13 artefacts are listed in full in `run_log.txt` and are not reported as findings**: twelve are
`branch_absent` False → True (`B4GALNT1`, `ST3GAL5`, `ULBP1`, `MICA`, `PVR`, `MCAM`, `HLA-A`, `HLA-B`, `B2M`,
`TAP1`, `GAPDH`, `CD99`) — **exactly the direction the confounder clause pre-committed to calling an
artefact** — and one is `B3GALT4` `cic_expressed` False → True on a move of **0.0656** across the bar, i.e.
**marginal on both sides of it and meaningless in either direction.**

⭐ **The confounder clause did real work here.** Without it, this criterion would have reported **14 flips**
and read as *"V4's line verdicts collapse without `TE441T`"*. With it, the honest count is **one**.

---

## 4. `K-64-C1` — **FIRES at 0.7903**, but reproduces only half of Sim 58's pattern

**Pre-registered:** `TE441T` is the extreme (max or min) of the three in **> 2/3** of genes, with the bar set
**above** the n = 3 null rather than at it.

| Quantity | Rows (62) | **Distinct genes (46)** | Sim 58 (91 genes) |
|---|---|---|---|
| `TE441T` is the **extreme** | 49/62 = **0.7903** | 36/46 = **0.7826** | **0.8571** |
| `TE441T` is the **high** line | 39/62 = 0.6290 | 30/46 = **0.6522** | 63/91 = **0.6923** |

⚠⚠ **The halves separate, and this is a DISAGREEMENT with Sim 58 rather than a confirmation of it.** Sim 58
found `TE441T` **systematically the HIGH line** (0.6923, above the 2/3 null) and named **proliferation rate,
not disease label**, as the leading explanation. **On V4's panels `TE441T` is the extreme more often than
chance (0.78–0.79) but is NOT predominantly high (0.629–0.652, i.e. AT OR BELOW the 2/3 null).** Reported as
a disagreement rather than smoothed over.

⚠ **What it does NOT license.** It does not refute Sim 58 — different panels, and V4's panels are
deliberately weighted toward **immune-context genes whose expression in a cell line is low and noisy**
(`PSMB9` at 0.0286 in one line, `TAP1` at 0.9782, `NLRC5` at 0.4330), where Sim 58's 91 genes include
cell-cycle and VDR-axis genes on which `TE441T` was 9/11 and 6/6 high. **The two results are consistent with
the proliferation explanation applying to proliferation-linked panels and not to immune-context panels — but
that is a HYPOTHESIS this run does not test, and no proliferation measurement was made here.**

---

## 5. Unplanned observations — recorded, NOT under any criterion, and NOT scored

**ADR-0025 §1: recorded rather than fixed away. None of the following was pre-registered, so none of it is
a result.**

1. ⚠⚠ **`PSMB9` is the only gene whose Δ-vs-Ewing SIGN flips on a materially non-zero published delta**:
   **+0.5277 → −0.2856.** The other three sign flips are **housekeeping controls with published deltas of
   ±0.04** — `ACTB` (+0.0391 → −0.1989, twice, once per file) and `TBP` (+0.0478 → −0.1310). ⚠ **A sign flip
   on a quantity that is already indistinguishable from zero is not information, and is reported here only
   so nobody later counts four sign flips where there is one.** ⭐ **That is the same defect shape ADR-0040
   exists to prevent — a bare existence condition on a near-zero quantity almost always "fires".**
2. **Expressed-bar crossings across both files, of which only sim43's are under `K-64-B1`** (sim46's per-gene
   CSV carries no printed `cic_expressed` boolean): **`NLRC5` 1.2928 → 0.8629** (weakening, in both files),
   **`PSMB9` 1.6554 → 0.8420** (weakening, sim46 only — **so `PSMB9` crosses the expressed bar as well as
   flipping its delta sign, and it does so outside the criterion's scope purely because of which file it
   lives in**), and **`B3GALT4` 0.9928 → 1.0584** (marginal, toward expressed).
3. ⚠ **`PSMB8` — `PSMB9`'s immunoproteasome partner, in the same panel — does NOT behave the same way**:
   values 2.7970 / 1.1699 / 1.6599, published Δ **+0.5340 → +0.2889**, movement **0.2450**, below T1, and the
   largest mover is `ACH-002795`. **So the immunoproteasome pair splits: `PSMB9` is label-carried and
   `PSMB8` is not.** No explanation is offered; it is an observation.
4. **`HLA-B` moves 0.3577 and `TAP1` 0.4688 — both below T1 and neither counted.** Recorded because both sit
   on the class-I axis and a reader may otherwise assume they were not looked at.

---

## 6. Limitations — what this run does NOT establish

- ⚠⚠ **It does not resolve the `TE441T` label, and nothing here bears on it.** Label-error confidence stays
  **0.35**. ATCC and DSMZ were **not** queried by this run (night 22's four attempts failed and are recorded
  as a **failure report, not a nil**). **The only permitted wording remains *"not in these three
  resources"*, never *"not a real line"*.**
- ⚠⚠ **It does not verify either table against the original DepMap matrix.** Sim 43's `data/` is not
  committed. **Sim 64 verifies each table against itself and against the other; Sim 58 did the stronger check
  on a different panel set** (82/82 against the bytes, with both sha256 recomputed).
- ⚠ **It is expression only.** No protein, no surface protein, no CRISPR — **and no CRISPR was possible: the
  CIC branch has `n = 0` in the DepMap CRISPR matrix** (ADR-0031).
- ⚠⚠ **A cell line is not a tumour, and the LINE arm is not the TISSUE arm.** `NLRC5` is the sharpest case
  and is flagged in the run log itself: the **primary-tumour** arm of Sim 46 (GSE60740, 14 CIC-DUX4 vs 7
  comparator) gives `NLRC5` CIC median **3.6728** vs comparator **5.6331**, Cliff's δ **−0.8776**, p
  **0.000516** — **DOWN in tissue** — while the **line** arm is **+0.4732 UP** against Ewing. **Opposite
  directions in different material.** ⭐ **No cell line appears in the tissue arm at all, so V4's
  primary-tumour figures are label-independent BY CONSTRUCTION** — a structural fact, **not reassurance**.
- ⚠ **It does not test why `TE441T` is the extreme line.** Proliferation is Sim 58's leading explanation and
  **no proliferation measurement was made here.**
- ⚠ **Three lines and two patients remain three lines and two patients.** **A 3-line median of which one line
  may be a different disease is a weak estimator whatever its label sensitivity** — Sim 58's conclusion,
  adopted here rather than re-derived, and **it is the reason `K-64-A1`'s non-firing verdict was
  pre-committed to "not shown to depend" rather than "the label does not matter".** Two of the three criteria
  fired, so that pre-commitment did not have to be used — but it was written first.

---

## 7. Calibrated confidence, per arm

| Claim | Confidence | Why not higher, why not lower |
|---|---|---|
| The arithmetic is correct and reproduces both source tables | **0.98** | 62/62 exact at 4 dp, plus an independent cross-file anchor; the residual is that neither table was re-checked against the DepMap matrix |
| `B2M`, `CD276` and `PSMB9` are label-attributable at T1 = 0.50 | **0.95** | It is a deterministic computation on committed numbers; the 0.05 is the printed-precision and panel-duplication bookkeeping |
| **V4's published `NLRC5` line "expressed" call is carried by the contested line** | **0.95** | Same: a median crossing a declared bar. ⚠ **This is confidence in the ARITHMETIC, not in any biological reading of `NLRC5`** |
| V4's line panels are materially more label-sensitive than V3's | **0.80** | The rate difference is 6× and robust to either denominator, but the panels differ in composition and the comparison is not like-for-like |
| The immune-context vs proliferation-panel explanation of the `K-64-C1` split | **0.30** | A hypothesis generated by this run, tested by nothing in it |
| Any of this changes a therapeutic conclusion in V4 | **0.05** | ⚠⚠ **It changes which numbers need a qualifier, not which routes are viable.** `CD276`'s branch elevation survives in direction and loses ~21% of its magnitude; `B2M`'s depression survives in direction; `NLRC5`'s line call does not survive at all |

---

## 8. What a reader must now do differently

1. ⚠⚠ **Any future quotation of V4's line `NLRC5` figure must state that the "expressed" call does not
   survive leaving `TE441T` out.** This is the same standing-qualifier shape Sim 58 imposed on `SLFN11`
   (*"the published CIC median IS `TE441T`'s own value"*), and it arrives in the same week the scan made
   `NLRC5` load-bearing.
2. ⚠ **Any future quotation of `PSMB9` on this branch must state that its Δ-vs-Ewing sign is
   label-dependent** (+0.5277 with, −0.2856 without) **and that one of the three lines sits essentially at
   the detection floor (0.0286).**
3. ⚠ **`CD276` keeps its direction and loses a fifth of its magnitude.** That is a weaker qualifier than the
   two above but it is the same class, and **night 18 already had to demote a `CD276` claim** for a different
   reason.
4. ✅ **V4's PRIMARY-TUMOUR figures need no qualifier from this pass at all** — no cell line is in them.
