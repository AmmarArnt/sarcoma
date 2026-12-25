# Sim 29 — *ENPP3* is a EWING gene, not a round-cell gene

**Night 10 · 2026-12-25 · `sims/29-enpp3-driver-branch-primary/`**

> Research simulation and hypothesis generation only. **Not medical advice, not a diagnosis,
> not a testing or treatment recommendation.** The unit of analysis is a disease phenotype,
> not a person (`SCOPE.md`).

---

## Headline

**`L-RC-ENPP3` is settled as a driver-branch-restricted claim, and the branch it belongs to is
not this case's.** In **GSE165032**, where 4 CIC-DUX4 and 4 Ewing patient-derived models were
sequenced through **one pipeline**, *ENPP3* reads **0.28 / 0.00 / 0.18 / 0.31 CPM** on the
CIC-DUX4 side and **34.2 / 136.1 / 229.5 / 113.2 CPM** on the Ewing side. **0/4 vs 4/4 above
1 CPM. Complete separation.** The pre-registered kill criterion **K-29-B1 FIRES**, and the
pre-registered reversal **K-29-B2 does not**.

Counting tonight's two new sources with night 9's, *ENPP3* is now at or indistinguishable from
zero in **eight CIC-DUX4 samples from three independent providers** — 3 DepMap cell lines
(night 9), 4 patient-derived models (GSE165032), and 1 further cell line from a third
laboratory (GSE328405, Kitra-SRS: **0.000 / 0.000 CPM** untreated, with housekeeping normal).

**The second finding is methodological and it nearly cost the night its answer.** On
**GPL17811** — the array carrying the 14 CIC-DUX4 primary tumours the handoff named as the
cheapest high-value move — the *ENPP3* probe has a total range of **0.130 log₂ across all 31
samples** (2.297–2.427). It is **dead**. The pre-registered dead-probe guard caught it and the
gene is reported **NOT TESTABLE on that assay**. Without that guard Part A would have reported
"*ENPP3* absent in CIC-DUX4 primary tumours" — the right conclusion reached from an
uninterpretable measurement, which is the failure mode this lane has now logged five times.

**The third finding is the one nobody asked for, and it is larger than the first.** The *whole*
adenosine-generating ectoenzyme route is suppressed on the CIC-DUX4 branch in **primary human
tumours**: against 7 EWSR1-NFATc2 primary tumours, *ENPP1* Δ **−5.91**, *ENTPD1* Δ **−3.61**
(both **Cliff's δ = −1.00**, complete separation, p = 2.0 × 10⁻⁵) and *NT5E* Δ **−3.23**
(δ −0.92). GSE165032 agrees from a different assay and a different comparator (*ENPP1*
log₂FC −5.00, p = 0.029). **The route this lane has spent two nights assembling is an
Ewing-branch route.**

---

## Pre-registered criteria and what each returned

All criteria were fixed in the script docstring **before first execution**
(`run_sim29.py`, lines 40–100).

| Criterion | Pre-registered statement | Outcome |
|---|---|---|
| **K-29-A0(a)** entity control, **FIRST** | *ETV4* higher on the CIC-DUX4 side in both A and B | **PASSES** — GSE165032 1410 vs 0.20 CPM; GSE60740 10.65 vs 7.53. Supporting markers behave: *NR0B1* 115.6 vs 0.08 CPM Ewing-side, *NKX2-2* 58.7 vs 8.1 Ewing-side, *ETV5* +3.64 and *CCND2* +1.10 CIC-side |
| **K-29-A0(b)** dead-probe / dynamic-range guard | a gene whose range across **all** samples is < 0.30 log₂ on an array is **NOT TESTABLE**, never "absent" | **FIRES for *ENPP3* on GPL17811** (range **0.130**). Also borderline for *TAP2* (0.321 — it clears the pre-registered bar by 0.021 and is reported, flagged, not re-thresholded). All other panel genes 2.58–8.47 |
| **K-29-A0(c)** housekeeping control | *ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA* must not separate by branch | **PASSES** in both — max \|log₂FC\| 0.642 (GSE165032), max \|Δ\| 0.793 (GSE60740) |
| **K-29-B1** the driver-branch kill | *ENPP3* < 1 CPM in ≥3/4 CIC-DUX4 **while** ≥1 CPM in ≥3/4 Ewing | **FIRES — 4/4 vs 4/4**, log₂FC **−6.673** |
| **K-29-B2** the pre-registered **reversal** | *ENPP3* ≥1 CPM in ≥3/4 CIC-DUX4 **and** CIC median ≥ 50% of Ewing median → the DepMap lines would be unrepresentative | **does NOT fire.** The DepMap reading is confirmed, not an artefact of three lines |
| **K-29-C1** the Ewing anchor | *ENPP3* undetected in the Ewing comparator too → the lead loses its base, not its branch | **does NOT fire.** Ewing 4/4 ≥1 CPM, median 124.6; and on a **second platform in primary tissue** (GSE34800, GPL570) EWS-FLI1 tumours read 9.401 with the probe demonstrably alive (range 6.959) |
| **K-29-D1** MHC-I module, third cohort, **different comparator** | class-I + machinery **at or above** the Ewing comparator → `L-D1-MHCI` killed | **does NOT fire — 10/10 module genes lower in CIC-DUX4** |
| **K-29-E1** fusion dependence | IB120 CIC-DUX4 knockdown moves a detected ectoenzyme — **direction only, pre-registered as not a result** | knockdown works (*ETV4* −3.97); *NT5E* **+2.43**, *NLRC5* **+2.61**, *TAP1* +1.62 rise. **n = 4 vs 2. See the independence note below — this is not a new night** |

---

## Part B — GSE165032, the decisive cohort

4 CIC-DUX4 vs 4 Ewing patient-derived models, one counts matrix, CPM.

### The ectoenzyme / adenosine route

| Gene | CIC-DUX4 median | ≥1 CPM | Ewing median | ≥1 CPM | log₂FC | p |
|---|---|---|---|---|---|---|
| ***ENPP3*** | **0.23** | **0/4** | **124.61** | **4/4** | **−6.673** | 0.029 |
| *ENPP1* | 14.29 | 4/4 | 489.67 | 4/4 | −5.004 | 0.029 |
| *ENTPD1* | 11.78 | 4/4 | 32.02 | 4/4 | −1.369 | 0.486 |
| *NT5E* | 13.23 | 4/4 | 25.40 | 4/4 | −0.891 | 0.486 |
| *CD38* | 1.11 | 2/4 | 0.72 | 1/4 | +0.291 | 0.486 |
| *ADORA1* | 9.83 | 4/4 | 1.02 | 2/4 | **+2.425** | 0.114 |
| *ADORA2A* | 5.56 | 4/4 | 3.13 | 4/4 | +0.667 | 0.029 |
| *ADORA2B* | 5.67 | 4/4 | 3.23 | 3/4 | +0.656 | 0.343 |
| *ADORA3* | 0.99 | 2/4 | 6.65 | 3/4 | −1.940 | 0.200 |

**p = 0.0286 is the exact two-sided Mann–Whitney floor at n = 4 vs 4.** It means complete
separation, not a precise probability — the same discipline night 9 applied to p = 3.4 × 10⁻⁴.
Do not quote it as a probability.

### MHC-I and the presentation machinery (K-29-D1)

| Gene | CIC-DUX4 | Ewing | log₂FC | p |
|---|---|---|---|---|
| *HLA-A* | 40.96 | 587.15 | **−3.809** | 0.029 |
| *B2M* | 171.07 | 1390.05 | **−3.015** | 0.029 |
| *PSMB9* | 1.10 | 12.59 | −2.692 | 0.057 |
| *HLA-B* | 87.97 | 521.64 | −2.554 | 0.200 |
| *TAP1* | 7.87 | 48.43 | −2.478 | 0.029 |
| *HLA-C* | 50.37 | 280.31 | −2.453 | 0.200 |
| *PSMB8* | 6.21 | 31.87 | −2.190 | 0.029 |
| *HLA-E* | 176.05 | 351.90 | −0.995 | 0.029 |
| *TAP2* | 36.38 | 40.48 | −0.150 | 0.886 |
| ***NLRC5*** | **19.89** | **21.02** | **−0.075** | **1.000** |

**`L-D1-MHCI` reproduces on a third cohort, a different assay and a different comparator** — and
in doing so it **disconfirms one sub-claim of `L-V34-NLRC5`.** Night 5 (GSE60740, array, vs
EWSR1-NFATc2) found *NLRC5* **−1.96**; here, against **Ewing**, *NLRC5* is **flat**. Both can be
true and the most economical reading is that **Ewing is itself *NLRC5*-low**, which night 8
independently observed (*NLRC5* detected in 3.1% of tumour cells, the lowest of the whole module,
GSE277083). **The consequence is specific and must be carried: "*NLRC5* is the most suppressed
presentation node" is a claim relative to a non-Ewing comparator. Against Ewing it is not
suppressed at all.** This does not touch the parent observation that *NLRC5* is low in absolute
terms; it removes one of the comparisons the row has been quoting.

---

## Part A — GSE60740, 14 CIC-DUX4 primary tumours vs 7 EWSR1-NFATc2

Array units, testable genes only.

| Gene | CIC-DUX4 median | EWSR1-NFATc2 median | Δ | Cliff's δ | p |
|---|---|---|---|---|---|
| *ENPP1* | 2.514 | 8.426 | **−5.912** | **−1.00** | 2.0 × 10⁻⁵ |
| *ENTPD1* | 2.407 | 6.014 | **−3.607** | **−1.00** | 2.0 × 10⁻⁵ |
| *NT5E* | 3.036 | 6.260 | −3.225 | −0.92 | 2.1 × 10⁻⁴ |
| *ADORA3* | 2.166 (7/14 > floor) | 5.020 | −2.855 | −0.84 | 1.1 × 10⁻³ |
| *ADORA1* | 2.562 | 3.620 | −1.058 | −0.88 | 5.2 × 10⁻⁴ |
| ***ADORA2B*** | **4.288** | 2.813 | **+1.475** | **+0.73** | 5.6 × 10⁻³ |
| *CD38* | 2.187 | 2.200 | −0.013 | −0.41 | 0.149 |
| ***ENPP3*** | — | — | — | — | **NOT TESTABLE — dead probe** |

Class-I in the same cohort reproduces night 5's `L-D1-MHCI` numbers exactly (*HLA-A* −2.82,
*HLA-B* −2.53, *HLA-C* −2.68, *B2M* −1.17, *TAP1* −2.61, *NLRC5* −1.96, *PSMB9* −4.51,
*HLA-E* −0.99) — this is a **re-derivation of the same run on the same data and is NOT a second
night** for that row. It is reported because it demonstrates the Part A pipeline reproduces Sim
19, which is what makes the *new* Part A numbers (the ectoenzyme panel) trustworthy.

**The direction that is not shared:** the generating enzymes are all down on the CIC-DUX4 branch
while ***ADORA2B*, a receptor, is up** — the only ectoenzyme-axis gene that moves the other way,
and it does so at complete-ish separation. GSE165032 agrees in sign (+0.656) from an independent
assay. Logged as an observation, **not** as a lead: nothing here measures adenosine, and a
receptor without a local source is not an axis.

---

## Part C — GSE34800: the Ewing anchor on a second platform, in primary tissue

| Gene | EWS-FLI1 (n=4) | BCOR-CCNB3 (n=10) | probe range |
|---|---|---|---|
| ***ENPP3*** | **9.401** (4/4 > floor) | **2.981** (floor ≈ 2.212) | 6.959 — probe alive |
| *ENPP1* | 7.851 | 6.385 | 3.895 |
| *NT5E* | 3.126 | 3.195 | 3.628 |
| *ENTPD1* | 3.357 | 5.145 | 4.686 |

Two things follow. First, the GPL17811 *ENPP3* probe is dead, not the gene — GPL570's is alive
and separates. Second, and unanticipated: **BCOR-CCNB3 primary tumours are also *ENPP3*-low.**
So *ENPP3* is not merely "not CIC-DUX4" — it is **Ewing-restricted within the round-cell family**,
across two non-Ewing entities (CIC-DUX4, BCOR-CCNB3) and n = 14 non-Ewing primary tumours plus
8 non-Ewing models/lines.

---

## Part D — GSE328405 (Kitra-SRS, CIC::DUX4): a third provider

Untreated arm only, CPM, Ensembl IDs resolved **live** from the Ensembl REST API so that no
accession is hardcoded.

*ENPP3* **0.000 / 0.000** · *ENPP1* 0.596 / 0.389 · *NT5E* 0.921 / 0.833 · *ENTPD1* 4.766 / 4.943
· *ETV4* 1044 / 1089 (fusion active) · *ACTB* 2818 / 3081, *GAPDH* 1736 / 1765, *RPL13A* 1750 /
1832 (library healthy).

n = 1 line, 2 replicates. **Direction only.** Its value is that it is a **third laboratory**.

---

## What I could not establish

- **No protein, no enzyme activity, no metabolite.** Nothing here measures ENPP3 protein on a
  cell surface, ATP/NAD⁺ hydrolysis, or adenosine. The entire night is transcript.
- **Bulk assays cannot assign a transcript to a compartment.** Night 9's *ENPP3* figure (29.64%
  of tumour cells) came from single cells; tonight's Ewing anchor is bulk and could in principle
  be stromal. The direction agrees across resolutions, which is the most that can be said.
- **n = 4 vs 4 in the decisive cohort**, and three of the four CIC-DUX4 samples are
  patient-derived **models**, not fresh tumours. The 14 primary tumours in Part A could not
  answer the *ENPP3* question at all, because of the dead probe. **The claim rests on models and
  lines on the CIC-DUX4 side; only the Ewing side has primary-tissue confirmation.**
- **One GSE165032 library is small** (3.23 M assigned reads, `CIC-DUX4_sarcoma_4`). It is *not*
  the sample driving the result — it reads *ENPP3* 0.309 CPM while the 11.96 M library reads
  0.000 — but it is a weakness of the cohort and is stated rather than buried.
- **The *HLA-A*/*B2M* gap between branches could partly reflect model composition.** Both arms are
  patient-derived, so the comparison is symmetric, but *B2M* is expressed by every cell type and a
  10-fold difference in a bulk assay deserves the caveat.
- **No CNV screen.** Sim 17's *CDKN2A* lesson: a deletion masquerades as an unexpressed locus, and
  nothing here rules out a focal *ENPP3* loss in the CIC-DUX4 models specifically.
- ***TAP2* clears the dead-probe bar by 0.021 log₂.** It is reported with that flag rather than
  re-thresholded after seeing the data. Its Part A reading (Δ −0.015, p = 0.0097) should be
  treated as uninterpretable regardless of the p-value — this is exactly the "statistical
  significance on an assay with no dynamic range" trap Sim 14's cyclophosphamide control caught.
- **Nothing here is a therapeutic claim.** `NCT06178614` (JNJ-87890387, an ENPP3×CD3 bispecific)
  was verified live on night 9; **its status was NOT re-verified tonight and may not be quoted as
  feasibility without live re-verification.** Independently of status, tonight's result moves it
  **away** from the branch carrying one of the two joint-highest driver posteriors.

## Red-team pass

- **Disconfirm.** The strongest attack on K-29-B1 is that the four CIC-DUX4 "samples" are models
  selected for growth, and *ENPP3* is a differentiation-associated ectoenzyme that culture could
  extinguish. Against that: the Ewing arm of the **same series** is also patient-derived models
  and expresses it at 124 CPM median, and the night-9 DepMap lines (a different selection
  process) and GSE328405 (a third) agree. Culture adaptation would have to act on one branch only.
- **Alternative explanation.** A *ENPP3* mapping or annotation difference between branches — ruled
  out by construction: one matrix, one annotation, one counter.
- **Flip test.** If the result had come out the other way (K-29-B2 firing), ADR-0029 would have
  taken a serious hit, and the write-up was prepared to say so. It did not.
- **Steer audit.** The handoff named this as the night's priority-1 move and predicted it would be
  "decisive". It was decisive **against** the lead, which is the direction a steered analysis is
  least likely to produce — but the pre-registration is what makes that claim checkable, not my
  say-so.
