# Sim 13 — RESULTS: Era-B driver posterior re-calibrated on verified anchors only

**Run date:** 2026-12-19 · **Era B** · **Tier: `Mechanistic`** (Bayesian decision model)
**Script:** `run_recalibration.py` · **Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** This is a belief-update model, not a measurement.

---

## The headline, stated as plainly as it deserves

**The kill criterion fired. `CASE-BASELINE.md` §3's headline — "most-likely driver is a phenocopy /
non-canonical entity (D4) rather than cryptic CIC-DUX4 (D1), 0.386 vs 0.264" — is no longer supportable.**

Once the only verified outcome anchor available is enforced and the false precision is removed from the
parameter that the retracted ~30% figure was propping up, **D1 and D4 become statistically
indistinguishable**:

| Driver | Sim 10 (2026-08-02) | **Sim 13 median** | 90% CI | Change |
|---|---|---|---|---|
| D1 — cryptic / false-negative **CIC-DUX4** | 0.264 | **0.311** | [0.133, 0.494] | **+0.047** |
| D2 — rare non-DUX4 CIC partner | 0.100 | 0.105 | [0.042, 0.209] | +0.005 |
| D3 — non-fusion CIC inactivation | 0.095 | 0.094 | [0.030, 0.201] | −0.001 |
| **D4 — phenocopy / misclassified** | 0.386 | **0.306** | [0.164, 0.476] | **−0.080** |
| D5 — orphan / epigenetic phenocopy | 0.156 | 0.156 | [0.063, 0.294] | +0.000 |

- **Margin D4 − D1: +0.122 → −0.006.** A tie, with D1 fractionally ahead.
- **D4 is the modal driver in 45.3% of accepted samples; D1 in 48.8%.** Sim 10's sweep reported D4 modal
  in 75.2%. (Arm A below reproduces that at 72.6% on a different RNG stream — the discrepancy is sampling
  noise, not a different model.)
- **The 90% CIs for D1 and D4 overlap almost completely.** Neither is "the leading hypothesis".

**What this does NOT say.** It does **not** say the driver is CIC-DUX4. D1 at 0.311 with a CI reaching
0.133 is not a finding either. The correct Era-B statement is now **"D1 and D4 are co-leading and
indistinguishable at ~0.31 each"** — the driver is *more* unresolved than the baseline claimed, in the
same direction the entropy result already pointed.

### The cell-state read survives intact

| | Sim 10 | **Sim 13** |
|---|---|---|
| P(S_hi) — SLFN11-high / sensing-competent, repair-limited | 0.94, 90% CI [0.83, 0.98] | **0.937, 90% CI [0.820, 0.984]** |

The secondary kill criterion (median S_hi < 0.80) **did not fire**. `CASE-BASELINE.md` §4 stands as
written. This is the asymmetry that matters: **the correction damages the driver claim and leaves the
therapeutically decisive claim untouched.** The cell-state read never depended on the retracted numbers —
it is driven by the response events themselves via `P(O|S)`, not by any population rate.

---

## What was corrected, and why

Night-1 verification (`simulation-output/era-b-citation-verification-2026-12.md`) found that **both**
numbers Sim 10 used as its "consistency check" calibration targets are unsupported:

| Retracted number | Where Sim 10 used it | What verification found |
|---|---|---|
| **"~30% of CIC patients respond well"** | calibration target for `P(O1\|D1)`; also `CASE-BASELINE.md` §1 | **Not in the cited source.** `efetch` on PMC9041083 (Connolly, PMID 35178869) returns **zero** occurrences of "30%" or "33%". The paper reports n=18, 7 advanced, **one** durable CR to VDC/IE, and **median duration of systemic treatment response 2.1 months**. The figure appears to be 1-of-3 (n=3 neoadjuvant-evaluable) restated as a population rate. |
| **"~53% good histologic response in Ewing"** | calibration target for `P(O1\|D4)` | **Unsourced.** The only "53%" in Connolly is CIC **2-year overall survival**. |

Because these were the targets the parameters were judged against, Sim 10's claim that its parameters
were *"NOT fitted to the outcome literature"* cannot stand for either arm: they were tuned to reproduce
two numbers that do not exist.

### The one verified anchor that replaces them — derived, not asserted

**Aiba et al. 2025, PMID 40526143** (*Eur J Orthop Surg Traumatol*), n=181 Ewing sarcoma patients
receiving **preoperative chemotherapy alone**: median histological response **90%**, **IQR 60–100%**; the
same paper uses **>95% histological response** as its own outcome threshold. Those published quartiles
*bound* the rate at that threshold without any further assumption:

- median 90% < 95% ⟹ **P(≥95%) ≤ 0.50**
- Q3 = 100% ⟹ **P(≥95%) ≥ 0.25**

> **P(O1 | Ewing-like) ∈ [0.25, 0.50]** — verified live against NCBI E-utilities 2026-12-19.

**Sim 10's implied value was 0.562 — above the verified upper bound.** Sim 10 over-predicted Ewing
good-response by at least +0.062, which inflated the likelihood ratio favouring D4. This bound is now
enforced by **rejection sampling**: parameterisations implying a P(O1|D4) outside it are discarded
(acceptance 42.1% of 200,000 draws).

### The CIC arm gets no replacement anchor, because none exists

Searched PubMed 2026-12-19 for a population chemotherapy-response rate in CIC-rearranged sarcoma.
**None was found.** The three substantial cohorts report **survival only**:

| Source | PMID | What it reports | What it does *not* report |
|---|---|---|---|
| Antonescu 2017, n=115 (57 with follow-up) | **28346326** | CIC 5-yr OS **43%** vs matched Ewing **77%** (p=0.002) | any chemotherapy response rate |
| Brahmi 2023 (French Sarcoma Group), n=79 | **36537582** | median OS **18 months**; no difference EwS- vs STS-regimen | any response rate |
| Connolly 2022, n=18 | **35178869** | 1 durable CR; median response **duration** 2.1 months | a response *rate* |

So `P(S_hi | D1)` keeps its mechanistic point estimate (0.20) from the one verified mechanism source —
**Seligson et al. 2025, PMID 40542203**, POLE upregulation / repair-proficiency in CIC::DUX4 — but its
range is **widened from [0.08, 0.35] to [0.05, 0.50]** to reflect that it is calibrated against no
outcome at all, and that PMID 40542203 is pathway-expression evidence (n=39 Tempus cohort), not a
functional DDR assay. `P(S_hi | D4)` is widened downward [0.55, 0.90] → [0.45, 0.90] for symmetry.

---

## Attribution — the honest decomposition, and it matters

Two things changed at once. A 2×2 separates them:

| Arm | D4 top | D1 top | med D1 | med D4 | **margin** |
|---|---|---|---|---|---|
| **A** Sim-10 ranges, no constraint *(reproduces Sim 10)* | 72.6% | 23.0% | 0.253 | 0.371 | **+0.118** |
| **B** Sim-10 ranges + verified Ewing constraint | 66.3% | 27.9% | 0.262 | 0.349 | **+0.087** |
| **C** widened ranges, no constraint | 54.6% | 41.1% | 0.298 | 0.334 | **+0.035** |
| **D** widened ranges + constraint *(Sim 13 headline)* | 45.3% | 48.8% | 0.311 | 0.305 | **−0.006** |

> **Read this before quoting the headline.** Of the 0.124 margin collapse, the **verified calibration
> bound contributes ~0.031 (25%)** and **widening the uncertainty contributes ~0.083 (67%)**. The
> retraction works mainly by **removing false precision**, not by moving a point estimate. Anyone who
> wants to defend the old D4 lead has to defend the *narrow* `P(S_hi|D1)` range — and that range's
> narrowness was justified by the retracted ~30% figure.

This is also the main limitation. Widening a range is a **judgement**, not a measurement. A reviewer who
thought [0.08, 0.35] was still defensible on mechanism alone would land at arm **B** (+0.087) and keep a
D4 lean. I do not think that is defensible — the range was narrow *because* it had an outcome anchor, and
that anchor is gone — but the decomposition is published so the judgement is auditable rather than buried.

---

## Downstream — what the correction does to the catalog's intervention ranking

Sim 10's intervention definitions are imported **unchanged**, so all movement is the corrected belief alone.

| Intervention | Median payoff | % dropped from pursue-set | Class |
|---|---|---|---|
| `immune_MRD_window_NKfirst` | **1.688** | 0.0% | immune in MRD window (V4) |
| `SLFN11_maintenance_EZH2i_HDACi` | **1.598** | 0.0% | DDR-state maintenance (V3, doubles as V4 priming) |
| `CDK4_CCND1_i` | 1.486 | 0.0% | cell-cycle (V1) |
| `BRD4_BETi` | 1.484 | 0.0% | throttle (V1) |
| `GPX4_ferroptosis_persister` | 1.060 | 0.0% | persister-directed (V3, driver-agnostic) |
| `immune_NK_checkpt` | 0.960 | 0.0% | host/driver-agnostic (V4) |
| `p300_CBP_i` | 0.775 | 0.0% | writer (V1/V3/V4) |
| `EZH2i_MHCI_prime` | 0.693 | 0.0% | epigenetic bridge (V3→V4) |
| `ATR_CHK1i_synthlethal` | −0.161 | 96.1% | DDR synthetic-lethal (V3) |
| **`junction_ASO_vax`** | −0.397 | **76.3%** *(Sim 10: higher)* | junction-specific (contingent) |
| **`MCL1i_reArm_DUX4`** | −0.650 | **91.3%** *(Sim 10: 99.1%)* | DUX4-fragility (contingent) |

> **The consequence that matters, and it cuts against the direction the baseline was drifting.**
> The whole S-gated top of the ranking is **untouched** — nothing above the line moved and nothing dropped
> in a single accepted sample. What moved is the bottom: **because D1 rose, the driver-contingent lines got
> *less* dead, not more.** MCL1 "re-arm" drop-out falls 99.1% → **91.3%**, and the junction ASO/vaccine line
> **re-enters the pursue-set in 23.7%** of accepted parameterisations.
>
> Both remain **held** under golden rule #9 — this patient has no confirmed fusion, and nothing here
> changes that. But the correction strengthens rather than weakens the case for **resolving the driver**
> (ADR-0008's top-EVSI action), which `CASE-BASELINE.md` §5b had *qualified* on the strength of the now-
> retracted D4 lean. **That qualification should be read as weaker than it was written.**

## Calibrated confidence

| Claim | Confidence | Basis |
|---|---|---|
| **"D4 is the leading driver hypothesis" is no longer supportable** | **0.85** | Holds in arm D and is directionally present in B and C; the only route back to a clear D4 lead is defending the retracted figure's precision. |
| **"D1 leads D4"** | **0.50** | A coin flip. 48.8% vs 45.3% modal, CIs overlapping. **Do not report D1 as leading.** |
| **The correct statement is "D1 ≈ D4 ≈ 0.31, indistinguishable"** | **0.80** | Direct read of the accepted posterior. |
| **The cell-state read (S_hi ≈ 0.94) survives the correction** | **0.88** | Unchanged across all four arms; never depended on a population rate. |
| **The S-gated top of the intervention ranking is unaffected** | **0.90** | Zero drop-outs across 84,201 accepted samples; those entries are gated on S, which did not move. |
| **The driver-contingent lines (MCL1, junction) get less dead** | **0.80** | Direct consequence of D1 rising; drop-out rates recomputed on Sim 10's unchanged intervention parameters. |
| **No verified CIC chemotherapy response rate exists in the literature** | **0.75** | Negative result from one night's PubMed search across three query formulations; a targeted search of the CIC case-report literature could still turn one up. |

**Confidence is in the computation, not the biology.** Every number here is conditional on a
hypothesis-space and parameter ranges that are themselves judgements. The tier stays `Mechanistic`.

---

## What I could not establish

- **Whether any CIC chemotherapy response rate exists.** Three PubMed query formulations returned no
  cohort reporting one. This is weak evidence of absence, not proof.
- **Whether `P(S_hi | D1)` = 0.20 is right at all.** It rests on one pathway-expression paper (n=39) with
  no functional DDR assay. The widening acknowledges this; it does not fix it.
- **Whether the Ewing anchor transfers.** PMID 40526143 is **histologic necrosis in localized skeletal
  Ewing sarcoma**. That is commensurable with **O1** (this patient's >95% necrosis at first-line
  resection) but **not** with **O2** (radiographic CR of relapsed lung nodules). O2 keeps its
  rEECur-anchored range and gained no new calibration — the non-commensurability that verification flagged
  against claim C8 is reduced, not eliminated.
- **Whether "D4 / phenocopy" is well-posed as a single hypothesis.** It bundles BCOR-altered,
  EWSR1::non-ETS and undifferentiated round-cell entities, and the Ewing anchor only speaks to the Ewing-
  like part of it. If the bundle is heterogeneous in chemo-sensitivity, a single `P(S_hi|D4)` is wrong in
  a way no widening fixes.
- **Nothing here measures anything in this tumour.** SLFN11 remains unmeasured; the driver remains
  unresolved. This is a re-derivation of a belief, not a result about the patient.

## Falsifiers

| If… | Then… |
|---|---|
| A verified CIC-rearranged-sarcoma cohort reporting an actual chemotherapy **response rate** is found | re-anchor `P(O1\|D1)` on it and re-run; the D1/D4 tie may break either way |
| PMID 40526143's cohort is judged non-transferable (bone/localized vs this patient's presentation) | the one verified constraint drops out and the result falls back to arm **C** (margin +0.035 — still a near-tie, so the headline survives weakly) |
| Long-read WGS+RNA-seq finds a canonical CIC::DUX4 junction | D1 confirmed; the whole posterior is moot |
| Methylation array returns a non-CIC class | D4 resolves into a *specific* entity and the bundle problem above dissolves |
| A functional DDR assay (not pathway expression) contradicts POLE-high repair-proficiency in CIC::DUX4 | `P(S_hi\|D1)` rises and D1 gains further — in the same direction as this correction |

## Grounding

`grounding.tsv` — OpenMed NER, `--team v1-lead` (drugs+genes), run 2026-12-19, **27 spans**. All 15
entities recognized across the three models; `CIC-rearranged sarcoma` (0.845) and `Ewing sarcoma` (0.965)
resolved as `Cancer`, `BCOR` at 0.642 (lowest). Entities were period-joined per the night-1 gotcha, so no
merged spans — one cosmetic artefact remains (`CIC. DUX4` read as one chemical span by
`pharma_detection_superclinical`), which does not affect any claim. Grounding is **not** fact-checking.

---

*Sim 13, 2026-12-19. Written under the owner's standing mandate (items 2 and 3). Research simulation
only — not medical advice, not a diagnosis.*
