# Sim 28 — *SLFN11* explains about a quarter of the PARP/TOP1 selectivity, not the convergence night 8 claimed

**Night 9 · 2026-12-24 · lane: nightly research · Era B**

> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a
> testing or treatment recommendation, and NOT a statement about what any person should receive.** The
> unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`, ADR-0028). No dose appears
> anywhere in this directory. Everything below is cell lines in plates.

**Lead under test:** `L-RC-PARP-TOP1` (night 8, 0.70) — *PARP and TOP1 inhibitors, not NAMPT inhibition,
are the most round-cell-selective compound classes in GDSC*, with the claim that the ranking
*"independently recovers Sim 14's SLFN11-high finding ... with no knowledge of SLFN11 used in the
ranking."*

**Scripts:** `sim28_slfn11_mediation.py` (main), `sim28_addendum.py` (the TE441T confound).
**Data:** GDSC 8.5 + DepMap 24Q4, both cached in `sims/14-*/data/`.
**Verdicts:** `data/sim28_verdict.json`, `data/sim28_addendum_verdict.json`.

---

## The three-sentence version

**Night 8's convergence is real in direction and overstated in strength.** *SLFN11* absorbs a
**minority** of the round-cell PARP/TOP1 selectivity — the lineage coefficient retains a **median 75.4%**
of its magnitude after *SLFN11* is added and stays significant in 7 of 8 compound-arms (K-28-D1 **does
not fire**, but only just, and in the deflationary direction) — so roughly **three quarters of the
effect is unexplained by the mechanism the register attributes it to**. **The pre-registered
driver-branch prediction was borne out 5/5 and survived the confound it was most vulnerable to**: the one
CIC-DUX4 line is less PARP/TOP1-sensitive than the Ewing median, it is **not** a globally resistant line
(36th–48th percentile), and its residual resistance survives night 8's own general-sensitivity
residualisation in 5/5 arms. **And K-28-A0 FAILED: my independent reimplementation does not reproduce
night 8's selectivity magnitudes from the same cached files** — same direction, same order, different
numbers — so nothing here may be presented as replicating night 8's figures.

---

## Pre-registered criteria and outcomes

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-28-A0** | merge reproduces night 8's deltas (±0.02) and Sim 14's *SLFN11* median (±0.05) | **FAILS** — see §1 |
| **K-28-B0** | *SLFN11* predicts pan-cancer sensitivity for ≥3/5 index compounds | **PASSES** — 7 hits, **0/8** negative controls |
| **K-28-C1** | *SLFN11* does not predict **within** round-cell lines | **FIRES — and it is a statement about n, as pre-registered** |
| **K-28-D1** | lineage coefficient retains ≥80% after adjusting for *SLFN11*, in a majority | **does NOT fire** — 2/8, median **75.4%** retained |
| **K-28-E1** | CIC-DUX4 lines are **NOT** less PARP/TOP1-sensitive | **does NOT fire — prediction borne out 5/5** |
| **K-28-E3** | TE441T is globally resistant (>90th pct) — *the confound test, evaluated first* | **does NOT fire** — 48.1st / 36.4th percentile |
| **K-28-E2** | TE441T's resistance does not survive residualisation | **does NOT fire** — survives **5/5** |
| **K-28-E4** | TE441T is more resistant than *SLFN11* alone predicts | **does NOT fire** — **0/5**; it is *more* sensitive than the SLFN11-null median |
| **K-28-F1** | alkylators still fail adequacy | **FIRES** — 6/10 inadequate |

---

## 1. ⚠ K-28-A0 FAILED — night 8's exact numbers do not reproduce

This is reported first because it bounds everything else.

| Arm / compound | This run | Night 8 | |
|---|---|---|---|
| GDSC1 talazoparib | **−1.5135** (n_rc = 22) | −1.893 | MISMATCH |
| GDSC2 talazoparib | **−1.4798** (n_rc = 24) | −1.500 | MISMATCH (0.02 bar) |
| GDSC1 olaparib | **−1.1837** (n_rc = 44) | −1.310 | MISMATCH |
| GDSC2 olaparib | **−1.3942** (n_rc = 24) | −1.468 | MISMATCH |
| round-cell *SLFN11* median | **6.4578** (n = 11 with a Sanger ID) | 6.51 (n = 27 with expression) | MISMATCH |

**All four deltas are the same sign, the same order of magnitude and the same rank order as night 8's —
but none is within the 0.02 bar.** The *SLFN11* mismatch is explained: 6.51 is the median over the 27
lines with DepMap expression, 6.4578 over the 11 that also carry a Sanger model ID and so survive the
GDSC join. The selectivity mismatch is **not** explained; the likely cause is a difference in how the
per-line general-sensitivity term is computed, and I could not reconcile it against night 8's script
without re-deriving its internals.

**Consequences, applied rather than noted:**
- **Nothing below is a replication of night 8's figures.** It is an independent reimplementation that
  agrees on direction and disagrees on magnitude.
- **Night 8's register row quotes exact deltas (−1.893 / −1.500 etc.).** Those numbers should be read as
  implementation-specific, not as the selectivity of these compounds.
- **K-28-B0, D1, E1–E4 do not depend on reproducing night 8** — they are internally self-contained
  tests on the same cached files — so they stand on their own. **K-28-A0's failure does not invalidate
  them; it invalidates any claim that they confirm night 8's arithmetic.**

## 2. The method control passes emphatically (K-28-B0)

| Arm | Compound | rho | p | n | |
|---|---|---|---|---|---|
| GDSC1 | talazoparib | **−0.3036** | 1.9 × 10⁻¹⁵ | 656 | HIT |
| GDSC1 | olaparib | −0.1444 | 1.2 × 10⁻⁷ | 1,330 | — |
| GDSC1 | SN-38 | **−0.3846** | 9.1 × 10⁻⁴⁹ | 1,348 | HIT |
| GDSC2 | talazoparib | **−0.4037** | 1.1 × 10⁻²⁸ | 696 | HIT |
| GDSC2 | olaparib | **−0.2816** | 2.6 × 10⁻¹⁴ | 705 | HIT |
| GDSC2 | niraparib | **−0.2365** | 9.4 × 10⁻¹⁰ | 653 | HIT |
| GDSC2 | irinotecan | **−0.4961** | 5.1 × 10⁻⁴⁵ | 704 | HIT |
| GDSC2 | SN-38 | **−0.4096** | 1.4 × 10⁻²⁹ | 697 | HIT |

**Negative control: 0/8.** *SLFN11* is **positively** correlated with MEK-inhibitor ln(IC50) (trametinib
+0.146/+0.176, selumetinib +0.126/+0.140, PD0325901 +0.137/+0.146) and flat for nutlin-3a
(+0.040 / +0.0001, both ns). **The readout is not a general-sensitivity artefact** — it is specific to
the DNA-damage classes, in the right direction, as the Pommier literature requires. Niraparib and
irinotecan are absent from GDSC1, which is why only 8 of 10 arm-compound pairs are evaluable.

## 3. K-28-C1 fires, and that was pre-registered as uninterpretable

Only **2 of 10** arm-compound pairs had ≥8 round-cell lines with both *SLFN11* and a response value, at
**n = 12**: olaparib rho **+0.0707** (p = 0.827) and SN-38 **+0.2262** (p = 0.480).

**At n = 12, rho = −0.25 corresponds to p ≈ 0.433 two-sided — the criterion's own two thresholds are
mutually near-infeasible.** The docstring said so before the run. **A "FIRES" here is a statement about
sample size and is reported as nothing more.** The informative test is §4.

## 4. The mediation test — the night's answer to the convergence question (K-28-D1)

OLS of ln(IC50) on round-cell status, then with *SLFN11* added:

| Arm | Compound | Lineage coef, unadjusted | Adjusted for *SLFN11* | Retained | *SLFN11* coef | p (adjusted lineage) | n |
|---|---|---|---|---|---|---|---|
| GDSC1 | talazoparib | −4.0889 | −3.0598 | 74.8% | −0.2918 | 1.3 × 10⁻⁵ | 662 |
| GDSC1 | olaparib | −1.5677 | −1.1909 | 76.0% | −0.1068 | 3.4 × 10⁻⁵ | 1,342 |
| GDSC1 | SN-38 | −1.9922 | **−0.7667** | **38.5%** | −0.3476 | **0.134** | 1,360 |
| GDSC2 | talazoparib | −4.4362 | −3.3881 | 76.4% | −0.3885 | 9.8 × 10⁻⁶ | 703 |
| GDSC2 | olaparib | −2.3536 | −1.8931 | **80.4%** | −0.1711 | 4.8 × 10⁻⁵ | 712 |
| GDSC2 | niraparib | −2.6424 | −2.1439 | **81.1%** | −0.1865 | 8.0 × 10⁻⁵ | 660 |
| GDSC2 | irinotecan | −2.8333 | −1.8289 | 64.6% | −0.3725 | 5.0 × 10⁻³ | 711 |
| GDSC2 | SN-38 | −2.9111 | −1.9454 | 66.8% | −0.3626 | 4.6 × 10⁻³ | 704 |

**Median retained: 75.4%. The criterion did not fire (2/8 ≥ 80%), so *SLFN11* is not merely coincidental
— it genuinely carries part of the signal. But it carries about a QUARTER of it, and the adjusted
lineage effect stays significant in 7 of 8 arms.**

**The honest rewrite of night 8's claim:** *SLFN11* status is **a minority contributor** to round-cell
PARP/TOP1 selectivity in GDSC, not its explanation. The one arm where *SLFN11* substantially does
explain it is **GDSC1 SN-38** (38.5% retained, adjusted lineage p = 0.134 — the lineage effect becomes
non-significant), which is also the arm with the strongest pan-cancer *SLFN11* correlation. The TOP1
end of the axis is more *SLFN11*-explained than the PARP end.

⚠ **Observational cross-sectional mediation is not causal mediation.** A lineage indicator and an
expression level are collinear with a great deal else. This says whether *SLFN11* **carries** the
lineage signal, not whether it causes the response.

## 5. The driver-branch prediction, borne out and then stress-tested (K-28-E1 → E2/E3/E4)

Sim 14 established the three CIC-DUX4 lines are *SLFN11*-null. **If *SLFN11* drives response, the D1
branch should be PARP/TOP1-resistant.** That direction was registered in the docstring before the run.
**Only one CIC-DUX4 line (TE441T, *SLFN11* 0.275) carries GDSC pharmacology**, and only in GDSC2.

| Compound | TE441T ln(IC50) | Ewing median (n = 22–23) | |
|---|---|---|---|
| talazoparib | **+1.252** | −1.388 | less sensitive, as predicted |
| olaparib | **+3.288** | +1.782 | less sensitive, as predicted |
| niraparib | **+2.796** | +1.632 | less sensitive, as predicted |
| irinotecan | **+0.880** | −0.320 | less sensitive, as predicted |
| SN-38 | **−4.419** | −6.249 | less sensitive, as predicted |

**5/5 in the predicted direction.** That is also exactly what a generally resistant line would produce,
and night 8 recorded TE441T as the least NAMPT-inhibitor-sensitive line in its arm — **a line that is
least sensitive to two unrelated mechanisms is a line to check before it is a finding.** So it was
checked, with the confound test evaluated first:

- **K-28-E3 — is TE441T globally resistant? NO.** General drug-sensitivity z = **−0.0179** across 177
  GDSC1 compounds (**48.1st percentile** of 970 lines) and **−0.2176** across 180 GDSC2 compounds
  (**36.4th percentile** of 969). **It is marginally MORE sensitive than the median line overall.** This
  also retires the same worry about night 7's and night 8's TE441T readings.
- **K-28-E2 — does the resistance survive night 8's own residualisation? YES, 5/5.** Talazoparib
  residualised z **−0.468** vs Ewing median **−1.410**; olaparib −0.506 vs −1.477; niraparib −0.653 vs
  −1.329; irinotecan −0.615 vs −1.112; SN-38 −0.274 vs −1.101.
- **K-28-E4 — is it more resistant than *SLFN11* alone predicts? NO, 0/5 — and this is the calibrating
  result.** TE441T's residualised z (−0.468 for talazoparib) is still **well below the median of ~294
  other *SLFN11*-null lines (+0.346)**. **TE441T is less sensitive than Ewing lines and MORE sensitive
  than a typical *SLFN11*-null line.** Its position is intermediate — precisely what §4's
  partial-mediation model predicts, arrived at from a completely different direction.

**Two independent tests therefore agree on a partial model: *SLFN11* explains some of this, lineage
explains more of it, and the one D1 line sits between the two populations.**

⚠ **n = 1 line. Everything in §5 is a property of TE441T, NOT of CIC-DUX4 sarcoma.** It is recorded as a
**direction**, as pre-registered, and that reading was fixed whichever way it fell.

## 6. The alkylator objection is unchanged — but two crosslinkers are newly quotable (K-28-F1)

`L-V4-FHV1` asks whether *SLFN11* predicts sensitivity to the **alkylators**, which is the class this
phenotype's clinical course responded to. Night 4 found GDSC structurally cannot answer it.
**Rank and adequacy are reported together, per the pre-registration; a rank without its adequacy flag is
not reportable output.**

| Arm | Compound | Median AUC | frac AUC ≥ 0.95 | Selectivity delta | Adequate? |
|---|---|---|---|---|---|
| GDSC2 | cyclophosphamide | 0.9794 | 0.974 | −0.0830 | **NO — rank not quotable** |
| GDSC1/2 | temozolomide | 0.9776 / 0.9791 | 0.892 / 0.892 | +0.3750 / +0.1969 | **NO** |
| GDSC2 | dacarbazine | 0.9725 | 0.891 | −0.1670 | **NO** |
| GDSC2 | bleomycin | 0.9620 | 0.636 | −0.4281 | **NO** |
| GDSC2 | oxaliplatin | 0.9514 | 0.513 | +0.0043 | **NO** |
| GDSC1 | bleomycin | 0.5046 | 0.051 | −0.0387 | yes |
| **GDSC1** | **mitomycin-C** | **0.3933** | **0.001** | **−0.4711** | **yes** |
| **GDSC1/2** | **cisplatin** | **0.9114 / 0.9389** | 0.281 / 0.419 | **−0.5973 / −0.8413** | **yes** |

**6/10 inadequate → K-28-F1 FIRES → `L-V4-FHV1` stays `STALLED`, now for a sixth consecutive night, and
no alkylator rank from this scan may be quoted.** Cyclophosphamide's 97.4% above-top-dose rate
reproduces night 4's control exactly.

**What is new, and it is modest:** **mitomycin-C and cisplatin do have dynamic range, and both show
round-cell selectivity** (−0.471; −0.597/−0.841). Those are **crosslinkers, not classical alkylators** —
a mechanistically adjacent but distinct class. It is the first positive signal on a DNA-crosslinking
agent in this lineage with an adequate assay behind it. **It does not resolve FH-V.1**: ifosfamide is
**absent from GDSC entirely**, and ifosfamide is the drug the objection is about.

---

## What I could not establish

- **Why K-28-A0 failed.** The direction and ordering reproduce; the magnitudes do not, from the same
  cached files. Until that is reconciled, night 8's exact deltas and this sim's should both be treated
  as implementation-specific.
- **Anything about the D1 branch.** **One** CIC-DUX4 line has pharmacology in GDSC, in one arm.
- **Whether *SLFN11* protein or function tracks transcript.** Nothing here measured either, and Sim 10
  found SLFN11 IHC / BH3 profiling carry ≈ 0 EVSI for this phenotype.
- **What the remaining ~75% of the lineage effect is.** The mediation says *SLFN11* is not it; it says
  nothing about what is. *SLFN11* is one of many things that differ between these lines.
- **Whether any of this transfers out of a plate.** Cell lines, monoculture, no stroma, no immune
  compartment, no pharmacokinetics. **Nothing here is clinical activity.**
- **The CD44-high persister bias** (PMID 42925917) applies to every number above.
- **Ifosfamide.** Absent from GDSC. The alkylator question cannot be asked here at all.

## Perishable feasibility, verified live 2026-12-24

Night 8 recorded that **no PARP or TOP1 inhibitor status was verified** and that none may be quoted as
feasibility without live re-verification. Verified now (ClinicalTrials.gov API v2; full record in
`handoff/perishable-2026-12-24-night9.json`):

| Trial | Agents | Setting | Status | Phase | Last update |
|---|---|---|---|---|---|
| `NCT04901702` | **Onivyde + talazoparib or temozolomide** | children, recurrent solid tumours **and Ewing sarcoma** | **RECRUITING** | 1/2 | 2026-05-19 |
| `NCT06827717` | **irinotecan liposome (II) + temozolomide + fluzoparib** | **recurrent Ewing sarcoma** | **RECRUITING** | 2 | 2025-05-31 |
| `NCT02116777` | talazoparib + temozolomide | younger patients, refractory/recurrent | COMPLETED | 1/2 | 2021-03-26 |
| `NCT02392793` | talazoparib + irinotecan ± temozolomide | children, refractory/recurrent | COMPLETED | 1 | 2021-02-09 |
| `NCT01858168` | olaparib + temozolomide (+ irinotecan) | **Ewing sarcoma**, rhabdomyosarcoma | COMPLETED | 1 | 2025-12-19 |
| `NCT02787642` | olaparib + concomitant radiotherapy | soft-tissue sarcoma | COMPLETED | 1 | 2026-02-25 |
| `NCT06116578` | pembrolizumab ± olaparib | resectable STS | **WITHDRAWN** | 2 | 2025-12-01 |

**So the PARP + TOP1 combination is a real, actively recruiting clinical strategy in Ewing sarcoma** —
materially better feasibility than night 8 could state. ⚠ **And zero trials in CIC-rearranged sarcoma: a
`PARP AND CIC-rearranged sarcoma` query returned 0 rows.** ⚠ **These are perishable and must be
re-verified before any reuse.** ⚠ The searches used `pageSize=25` without `countTotal`, so they
establish presence, not exhaustive absence — except the 0-row CIC query.

## Red-team pass (ADR-0017)

- **Disconfirm:** the strongest case against §4's reading is that `is_round_cell` and *SLFN11* are
  collinear by construction — round-cell lines are *SLFN11*-high *because* they are round-cell — so
  "75% retained" may understate *SLFN11*'s role by attributing shared variance to lineage. **The
  `K-28-E4` result is the independent check on this and it points the same way**, but the objection is
  real and is why no confidence above 0.70 is offered on the mediation.
- **Alternative:** the round-cell PARP/TOP1 sensitivity may be driven by something *SLFN11* merely
  co-varies with — replication stress from the fusion's transcriptional program, *EWSR1*'s own role in
  R-loop and DNA-damage handling, or simple proliferation rate. **Not tested.**
- **Flip-test:** had TE441T been globally resistant (K-28-E3 firing), I would have retracted the 5/5 as
  an artefact in this file. The confound test was written and evaluated **before** E2, in that order.
- **Steer-audit:** night 8 asked whether the ranking agrees with *SLFN11* "line by line". Taken
  literally that is `K-28-C1`, which is uninterpretable at this n. **The question as asked could not be
  answered; the question it was reaching for could.** That substitution is declared rather than
  presented as the original.
