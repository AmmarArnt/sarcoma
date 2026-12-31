# Sim 56 — RESULTS

**Cancer-testis construct-antigen availability in CIC-DUX4 PRIMARY TUMOURS (14 patients), plus the
first test of whether `PRAME` expression is FUSION-DRIVEN.**

**Night 21 · 2026-12-31 · `mrna-vaccine-research` lane · branch `AmmarArnt/nightly-research-n21` @ `1799b0c`**

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis
> is a disease phenotype, never a person.*

> ⚠⚠ **TRANSCRIPT ONLY. This run measures the FIRST of five links in the chain a vaccine antigen must
> traverse — transcript → protein → proteasomal processing → TAP transport → pMHC-I on the surface. A
> positive result here is NECESSARY and NOWHERE NEAR SUFFICIENT.** `L-V4-IMMUNOPEPTIDOME` stays
> `NOT RUN` and surface pMHC-I is still unmeasured in this tumour class.
>
> ⚠⚠ **V4 OWNS THE PRESENTATION AXIS ON NIGHT 21 AND THIS RUN DOES NOT COMPUTE IT.** The class-I /
> `TAP1` / `PSMB9` module appears here in exactly one role — as the **pipeline reproduction gate**. It
> is **not** a presentation finding and **not** a second night for `L-V4-IFN-INPUT`.

---

## 1. One-line result

**In 14 CIC-DUX4 primary tumour biopsies from 14 patients, `PRAME` transcript sits at the 96.9th
percentile of the whole array distribution (rank 561 of 18,960 probesets), with 0 of 14 samples at or
below the detection floor — while `MAGEA4` sits at the 36.4th percentile (rank 11,857 of 18,960), and
NY-ESO-1 is NOT MEASURABLE on this platform. `PRAME` expression does NOT fall when CIC-DUX4 is knocked
down in a line where the fusion's canonical targets collapse — so the antigen behaves as
FUSION-INDEPENDENT. But `PRAME` is ALSO high in the EWSR1-NFATc2 comparator (median 9.33, Δ +1.33,
Cliff's δ 0.27, Mann-Whitney p = 0.35, NOT significant), and EWSR1::non-ETS is a D4 sub-entity — so the
antigen's AVAILABILITY is strengthened while its value as a CIC-vs-D4 DISCRIMINATOR is largely killed.**

**Confidence: medium-high on the availability result, medium on the fusion-independence direction, and
the discriminator claim is actively disconfirmed.** The pipeline reproduced two previously published
figures from this same dataset at **9 / 9 within ± 0.10**, including `ENPP1` to four decimal places.

---

## 2. Gates, in the order they were evaluated (ADR-0034 — adequacy FIRST)

### K-56-A0(i) Probe coverage — ⚠ three antigens NOT MEASURABLE

| Antigen | Entrez | Probeset | Platform's own `Description` |
|---|---|---|---|
| `PRAME` | 23532 | `23532_at` | *preferentially expressed antigen in melanoma* |
| `MAGEA4` | 4103 | `4103_at` | *melanoma antigen family A, 4* |
| `MAGEA1` | 4100 | `4100_at` | *melanoma antigen family A, 1* |
| `CTAG2` | 30848 | `30848_at` | *cancer/testis antigen 2* |
| **`CTAG1B` / NY-ESO-1** | **1485** | ⚠ **NONE** | — |
| `MAGEA3` | 4102 | ⚠ **NONE** | — |
| `MAGEA2` | 4101 | ⚠ **NONE** | — |

**Measurable: 4 of 7.** ⚠⚠ **This run CANNOT test NY-ESO-1 in either direction. Its absence from every
statistic below is a PLATFORM COVERAGE GAP, not a negative result about NY-ESO-1 (ADR-0026), and must
never be quoted as one.** The three missing antigens were deliberately kept in the panel so the run
*prints them as not measurable* rather than silently dropping them.

### K-56-A0(ii) Group assignment — **PASS**
CIC-DUX4 primary **n = 14** (expected 14); EWSR1-NFATc2 primary **n = 7** (expected 7). Assigned from
`!Sample_title` / `!Sample_characteristics_ch1` strings, never by column position.

### K-56-A0(iii) Housekeeping — **PASS (1 of 5, bar ≤ 1)**
`ACTB` +0.1542 · `GAPDH` −0.2451 · **`TUBB` +1.6153 ← mover** · `RPL13A` +0.4220 · `PPIA` +0.6033.
One mover at the bar. Recorded rather than smoothed: `TUBB` moving +1.62 means the contrast is not
perfectly normalisation-neutral, and any Δ of that order elsewhere should be read with that in mind.
**No CTA result in this run is of that order except `PRAME`'s Arm B Δ of +1.33 — which is why the Arm B
contrast is reported as NOT significant and is not leaned on.**

### K-56-A0(iv) Reproduction gate — **9 / 9 within ± 0.10**

`HLA-A` −2.8186 vs −2.82 · `HLA-B` −2.5253 vs −2.53 · `HLA-C` −2.6747 vs −2.68 · `B2M` −1.1682 vs
−1.17 · `TAP1` −2.6120 vs −2.61 · `NLRC5` −1.9603 vs −1.96 · `PSMB9` −4.5053 vs −4.51 · `HLA-E`
−0.9856 vs −0.99 (all night 5, `L-D1-MHCI`) · **`ENPP1` −5.9120 vs −5.912 (night 10), |diff| 0.0000.**

**This is the reason the rest of the run can be trusted: the pipeline demonstrably computes the same
quantity this repository already computed from this dataset, twice, on two different nights.**
⚠ **Pipeline check only. Not a presentation finding. Not a second night for `L-V4-IFN-INPUT`.**

**Array detection floor (declared before the run) = 2.1546** log2 intensity units = the 10th percentile
of all **398,160** probeset × sample values in the two primary-tumour cohorts pooled. **A group median
at or below this means "not distinguishable from background", NOT "absent".**

---

## 3. Arm A / Arm B — the CTA panel in CIC-DUX4 primary tumours

| Gene | CIC median | CIC min..max | n at/below floor | median at/below floor? | NFATc2 median | Δ median | Cliff's δ | MW *p* |
|---|---|---|---|---|---|---|---|---|
| **`PRAME`** | **10.6523** | 5.3191..11.3953 | **0/14** | **no** | 9.3272 | **+1.3251** | 0.2653 | **0.3509** |
| `MAGEA4` | 2.6505 | 2.5290..4.6943 | 0/14 | no | 2.6424 | +0.0081 | 0.1224 | 0.6888 |
| `MAGEA1` | 2.2634 | 2.2176..2.2840 | 0/14 | no | 2.2934 | −0.0300 | −0.8776 | **0.000516** |
| `CTAG2` | 2.5476 | 2.4558..2.5923 | 0/14 | no | 2.5676 | −0.0200 | −0.3265 | 0.2545 |
| **`CTAG1B`/NY-ESO-1** | **NOT MEASURABLE** | — | — | — | — | — | — | — |
| `MAGEA3` | **NOT MEASURABLE** | — | — | — | — | — | — | — |
| `MAGEA2` | **NOT MEASURABLE** | — | — | — | — | — | — | — |

Per-sample `PRAME` values across the 14 CIC-DUX4 tumours:
`11.0738, 5.3191, 11.3953, 9.8640, 6.6916, 8.0773, 9.8640, 10.0002, 10.6094, 10.9834, 11.1003, 10.8627, 11.0323, 10.6953`

### 3a. Where these values actually sit — POST-HOC descriptive context, labelled as such

The pooled distribution's percentiles (10th **2.1546** · 25th 2.3827 · **50th 3.7949** · 75th 6.9917 ·
90th 8.9144 · 95th 9.9832 · 99th 12.0851) place each CIC-DUX4 group median as follows:

| Gene | CIC median | percentile of pooled distribution | rank among 18,960 probesets by CIC median |
|---|---|---|---|
| **`PRAME`** | 10.6523 | **96.85th** | **561 of 18,960** |
| `MAGEA4` | 2.6505 | 36.37th | **11,857 of 18,960** |
| `CTAG2` | 2.5476 | 32.87th | — |
| `MAGEA1` | 2.2634 | 17.39th | — |

⚠ **This table is POST-HOC. It was not pre-registered and no criterion rests on it.** It is reported
because it is the honest description of a result that a pre-registered bar mis-handled — see § 5.

### 3b. ⚠ `MAGEA1` is a worked example of significance without effect size

`MAGEA1` returns **Mann-Whitney p = 0.000516** and **Cliff's δ = −0.8776** — the most "significant"
result in the whole panel — on a **Δ of −0.03 log2 units**, inside a per-sample range of **2.2176 to
2.2840**, at the **17th percentile** of the distribution. **This is two groups of background readings
being cleanly separated at background.** It is recorded here as a caution, not a finding: *a p-value
computed on probes sitting in the array's noise band measures the noise band's reproducibility, not
biology.*

---

## 4. Arm D — is `PRAME` expression FUSION-DRIVEN? (golden rule 9: CHECKED, not assumed)

### K-56-D0 perturbation-action gate — **PASS (4 of 5, bar ≥ 3)**

`IB120` + CIC-DUX4 shRNA (n = 4) vs empty vector (n = 2). **ONE LINE, ONE PATIENT. No p-value computed.**

| Canonical CIC-DUX4 target | shRNA | empty vector | Δ | fell > 0.5? |
|---|---|---|---|---|
| `ETV4` | 5.3623 | 9.3275 | **−3.9652** | **FELL** |
| `ETV5` | 8.7371 | 11.3076 | **−2.5704** | **FELL** |
| `SPRY4` | 4.6360 | 7.4333 | **−2.7973** | **FELL** |
| `DUSP6` | 9.7250 | 11.1058 | **−1.3808** | **FELL** |
| `CCND2` | 7.8603 | 7.7677 | +0.0926 | no |

**The knockdown worked, and worked hard** — the fusion's canonical output collapses by 1.4 to 4.0 log2
units. That matters for reading the next table: **this experiment demonstrably had the dynamic range to
detect a large fall.**

### K-56-D1 — EXPLORATORY. **NO CRITERION FIRES.** Direction only.

| Gene | shRNA | empty vector | Δ | moves (bar 1.0)? |
|---|---|---|---|---|
| **`PRAME`** | 9.7745 | 10.0751 | **−0.3006** | **does not move** |
| `MAGEA4` | 2.7576 | 2.7274 | +0.0302 | does not move |

> **DIRECTION: `PRAME` does NOT fall when CIC-DUX4 is removed, in a line where `ETV4` falls 3.97.**
> Read as: **`PRAME` expression behaves as FUSION-INDEPENDENT.** Pre-stated both ways before the run —
> a fall would have made the antigen driver-contingent in the strong sense, live on only ~0.42 of the
> posterior and silent on the rest, and that was named as *"the result that would hurt the lead"*.
> It did not happen.

⚠ **ONE LINE, ONE PATIENT, ONE LABORATORY, n = 4 vs 2, NO p-value, and a NEGATIVE (a non-move).** A
non-move is weaker evidence than a move. **This is a DIRECTION, not a result, and it cannot carry a
register row on its own.** What legitimately strengthens it is only the positive control: the same
comparison moved four other genes by 1.4–4.0 log2.

---

## 5. ⚠ SELF-AUDIT OF MY OWN PRE-REGISTRATION — `K-56-B1` WAS TOO LENIENT

**`K-56-B1` did NOT fire as written, and the criterion as written was mis-specified.** It asked whether
`MAGEA4`'s CIC median was *at or below the 10th-percentile floor*. `MAGEA4` is at **2.6505** against a
floor of **2.1546** — it clears that bar by 0.50 log2 and the criterion does not fire.

**But a 10th-percentile floor is a BACKGROUND bar, not an EXPRESSED bar.** `MAGEA4` sits at the
**36th percentile**, **rank 11,857 of 18,960** — in the bottom two-thirds of the transcriptome, in a
band (2.26–2.65) shared with `MAGEA1` and `CTAG2`, while `PRAME` sits at 10.65. **The honest
description is that `MAGEA4`, `MAGEA1` and `CTAG2` are at background and `PRAME` is not.**

Applying ADR-0034 to myself: **the corrected form of the criterion is *"fires if the CIC-DUX4 group
median is below the pooled MEDIAN (50th percentile = 3.7949)"*, and on that corrected form it FIRES.**

> **I report `K-56-B1` as NOT FIRED, because that is what I pre-registered.** The corrected form is
> stated so a later night can use the better bar, **not to retrofit tonight's verdict.** No gate was
> lowered and no verdict was rewritten. This is the second night running that this lane has caught its
> own criterion being too easy (night 19's `K-19-A`), and **the pattern in both cases is the same: I
> wrote an EXISTENCE bar where I should have written a MAGNITUDE or SURVIVES-CONFOUNDING bar.**

---

## 6. Reconciliation with Sim 43 — and a bookkeeping defect, RECORDED not fixed

**Night 19 pre-registered a falsifier whose first clause this project had ALREADY COMPUTED two nights
earlier.** `FH-19-1`'s clause 1 asked whether `PRAME` is elevated in CIC-DUX4 vs Ewing in DepMap with
the branches split. **Sim 43 (night 17, the V4 lane) computed exactly that**, in
`sims/43-surfaceome-branch-split/sim43_per_gene.csv`:

| | value |
|---|---|
| Ewing, **24 lines** | median 5.5519, range 0.0566–8.4122, **6 of 24 below the expressed bar**, 1 at floor |
| CIC, **3 lines / 2 PATIENTS** (ADR-0033) | median 6.4484, values 3.0618 / 7.0178 / 6.4484 |
| Δ median | **+0.8965 log2** → `branch_absent` False, `cic_expressed` True |

**Recorded as a bookkeeping defect, not quietly fixed (ADR-0025 §1).** The DepMap clause was **not
re-run tonight** — it would be `NO — same run` on data, method and assumption.

**And the honest reading of Sim 43, which night 19 did not have in front of it: +0.8965 log2 is LESS
THAN TWO-FOLD.** The DepMap transcript contrast does **not** reproduce the magnitude of the IHC
contrast (8/8 vs 2/10). The CIC values are heterogeneous, the low one (3.0618) is **`TE441T`, the
contested-label line** — so ADR-0032 bites hardest on exactly the row that matters — and **6 of 24
Ewing lines are also below the expressed bar, i.e. `PRAME` is heterogeneous in BOTH branches.**

No number here is subtracted from, divided by or pooled with a Sim 43 number. The two are compared as
**direction** and **present/absent** only (declared as FREE CHOICE 3 before the run).

---

## 7. ⭐ The finding neither night 17 nor night 19 could have had: the comparator is a **D4 sub-entity**

`CASE-BASELINE.md` §3 defines **D4 — phenocopy / misclassified** as *"BCOR-altered, **EWSR1::non-ETS**,
undifferentiated"*. **`EWSR1-NFATc2` IS an EWSR1::non-ETS fusion** — NFATC2 is not an ETS-family
transcription factor. **Arm B's comparator is therefore a D4 SUB-ENTITY, with 7 patients.**

Night 19's §13 listed, as `UNEXAMINED` item 2: *"PRAME expression in the D4 phenocopy sub-entities
other than BCOR (EWSR1::non-ETS, undifferentiated round-cell)."* **Sim 56 measured exactly that.**

**Result: `PRAME` is high in the D4 sub-entity too (median 9.3272), and the CIC-vs-D4 contrast is NOT
significant — Δ +1.3251, Cliff's δ 0.2653, Mann-Whitney p = 0.3509.**

**That single result cuts in two opposite directions and BOTH are stated:**

1. ✅ **GOOD for the construct side.** Night 19 worried that PRAME positivity is *"driver-contingent in
   expectation"* — *"on D4 (0.306) it is a coin flip or worse."* **In the one D4 sub-entity that is
   measurable, PRAME is also high.** Taken with Arm D's fusion-independence, **the antigen appears
   robust to the driver coin flip**, which is precisely the property a construct needs when D1 ≈ D4.
2. 🔴 **BAD for the diagnostic-discriminator claim, and it largely kills `FH-19-2`.** That forward
   hypothesis proposed PRAME IHC as *"a cheap class-level discriminator between the CIC class and the
   Ewing-like class"* that would *"move the driver posterior more per dollar than any sequencing."*
   **A marker that is high in both D1 and a D4 sub-entity carries little likelihood-ratio information
   about D1-vs-D4.** `FH-19-2`'s own pre-stated falsifier included *"fails if PRAME proves equally
   frequent across undifferentiated mesenchymal tumours generally"* — and night 19's own red-team had
   already flagged this as the leading alternative hypothesis, citing the source paper's 11/11 myxoid
   liposarcoma, 11/11 synovial, 7/7 embryonal RMS and 5/5 SMARCA4-deficient results. **Tonight's data
   support the alternative.**

⚠ **The precise limit of this, stated so it is not over-read:** EWSR1-NFATc2 is **not** the Ewing
comparator of PMID 37477762 (which reported 2/10 in EWSR1::ETS Ewing sarcoma), and this is
**transcript, not protein**. So this does **not** contradict the IHC 8/8-vs-2/10 contrast directly. What
it does show is that **`PRAME` is not CIC-restricted among round-cell sarcomas**, and the entity it is
*not* restricted against happens to sit inside D4.

---

## 8. What this run cannot do — stated again, because the headline invites over-reading

- **Transcript, not protein, not peptide, not presentation.** First of five links. Not a therapeutic claim.
- **Bulk tissue cannot assign a transcript to a compartment.** A biopsy contains tumour, stroma and
  infiltrate. ⚠ *A partial mitigation, stated as reasoning and not as data:* `PRAME` is a
  germline/testis-restricted antigen rather than an immune-lineage gene, so tumour-infiltrating
  lymphocytes are a less plausible source than they were for `SLFN11` in `K-49-S1` — **but stroma
  cannot be formally excluded and no deconvolution was run.** Tagged `Mechanistic`, not demonstrated.
- **Arm B's comparator is not Ewing sarcoma.** It cannot test the CIC-vs-Ewing clause and does not.
- **NY-ESO-1 is not tested.** Platform coverage gap, not a null.
- **Arm D is one line from one patient**, n = 4 vs 2, no p-value, and its informative result is a
  **non-move**, which is the weaker direction of evidence.
- **It cannot test dependency or drug sensitivity.** The CIC branch has **n = 0 CRISPR** (ADR-0031) and
  an shRNA perturbation does not close that.
- **It says nothing about any vaccine, any vaccination, or any person.**
- **One array, one series, one submitting laboratory, one label provider** (ADR-0032) — recorded as a
  single provider, never as agreement.

---

## 9. Verdict table

| Criterion | Pre-registered prior | Outcome |
|---|---|---|
| **K-56-A0(i)** probe coverage | — | ⚠ **4 of 7 measurable**; NY-ESO-1, MAGEA3, MAGEA2 **NOT MEASURABLE** — coverage gap, not a null |
| **K-56-A0(ii)** group assignment | — | **PASS** (14 + 7) |
| **K-56-A0(iii)** housekeeping | — | **PASS** (1 of 5; `TUBB` +1.6153) |
| **K-56-A0(iv)** reproduction | — | **9 / 9 within ± 0.10**; `ENPP1` exact to 4 dp |
| **K-56-A1** PRAME at/below floor | 0.60 above floor | **DOES NOT FIRE** — 96.85th percentile, rank 561/18,960, 0/14 at floor |
| **K-56-B1** MAGEA4 at/below floor | 0.55 at/below | **DOES NOT FIRE as written** — ⚠ **but the criterion was TOO LENIENT; on its corrected form (below the pooled median) it FIRES.** See § 5 |
| **K-56-D0** knockdown action | — | **PASS** (4 of 5) |
| **K-56-D1** PRAME fusion-driven? | 0.35 that it falls | **DOES NOT FALL** (−0.3006) → **FUSION-INDEPENDENT** direction, exploratory |

---

## 10. Calibrated confidences (orthogonal to tier — tier is `Mechanistic`, human tissue expression)

| Claim | Confidence |
|---|---|
| `PRAME` transcript is strongly present in CIC-DUX4 primary tumours (14 patients) | **0.90** — 0/14 at floor, 96.9th percentile, pipeline validated 9/9 |
| `PRAME` expression is **fusion-independent** | **0.55** — right direction, strong positive control, but one line / one patient and a non-move |
| `PRAME` is **differentially** higher than other round-cell entities | **0.25 — DOWN from night 19's 0.55.** p = 0.35 vs a D4 sub-entity; DepMap Δ +0.90 (<2-fold), heterogeneous in both branches |
| `MAGEA4` is a viable construct antigen for this class | **0.08** — 36th percentile, rank 11,857/18,960, Δ +0.008 |
| A `PRAME`-directed construct would produce **tumour control** in this class | **0.10 — UNCHANGED.** Nothing here touches presentation, and presentation is the binding constraint |

---

## 11. Entities and grounding

See `entities.txt` and `grounding.tsv`. **Grounding is not fact-checking, not tiering and not
verification of any claim** — it confirms only that the named strings are recognised biomedical
entities.

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a
testing or treatment recommendation.*
