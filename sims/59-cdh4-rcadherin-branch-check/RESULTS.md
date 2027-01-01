# Sim 59 — CDH4 / R-cadherin: is there an antigen here at all?

**Night 22 · 2027-01-01 · `sims/59-cdh4-rcadherin-branch-check/`**
**Run by the ORCHESTRATOR in the main thread** — V4 owns the surface-antigen axis and **V4 is not a lane
tonight** (V2 + V3 are), so the orchestrator absorbed the check. Night 20's and night 21's precedent for a
carried item whose owning vector is not dispatched.
**Branch `AmmarArnt/nightly-research-n22`, cut from `origin/main` @ `7e5294a`.**
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis is a disease
> phenotype, never a person.*

---

## 1. Why this ran, and why it ran before anything expensive

Tonight's literature scan surfaced a new reagent paper and attached an explicit instruction to it: run **one
cheap check** of whether CDH4 / R-cadherin is expressed in CIC-rearranged or undifferentiated round-cell
sarcoma **before** anyone spends more on it — *and do that check before a simulation, not after*. This is that
check. It is deliberately small, it fetched nothing, and it took one script.

**The motivating source, verified live from NCBI this session:**

| Field | Value |
|---|---|
| **PMID** | **43262301** — resolves, **abstract present** |
| Title | *Ca4Mab-3: A Novel Anti-Human Cadherin-4/R-Cadherin Monoclonal Antibody* |
| Journal | *Monoclonal antibodies in immunodiagnosis and immunotherapy*, 2026-12-31 |
| DOI | `10.1177/21679436261519359` |
| PMC | **null** — no PMC copy; abstract only, full text not retrieved |

---

## 2. Adequacy gate `K-59-G0` — evaluated FIRST, before any CDH4 number was looked at (ADR-0034)

**PASS on all four clauses.** Had it failed, no claim would follow and **the bar would not have been re-cut** —
the fourth consecutive night this project has held that line.

| Clause | Check | Result |
|---|---|---|
| **(i)** | Both sha256 **recomputed from the bytes on disk this session** | **MATCH** — both equal the values Sims 19 / 44 / 56 recorded. A **fourth** independent recomputation, eleven nights after the first |
| **(ii)** | Group assignment from the **GEO submitter's own** sample characteristics (ADR-0032) | **14 CIC-DUX4 + 7 EWSR1-NFATc2** primary tumour biopsies, as expected |
| **(iii)** | Sim 56 anchors reproduce within ±0.10 | `PRAME` **10.6523** (exact to 4 dp), `MAGEA4` **2.6505** (exact to 4 dp), floor **2.1647** vs 2.1546 (Δ 0.0101, inside tolerance) |
| **(iv)** | `CDH4` measurable on this platform | **`1002_at` PRESENT.** Entrez id **confirmed from `GPL17811_table.txt` itself** — `1002_at  1002  cadherin 4, type 1, R-cadherin (retinal)` — **not from memory** |

**Free choices, declared in the script before the run (ADR-0030):** group median of submitter log2 values;
Cliff's δ + two-sided Mann-Whitney; **no pseudocount, no fold change, no transform**; and **two bars rather
than one** — background floor **2.1647** (10th pct) and **expressed bar 3.6732** (pooled median, **the
operative bar**).

> ⭐ **The two-bar design is a deliberate correction of a known defect, not a flourish.** The night-21 mRNA
> lane convicted its own `K-56-B1` of being too lenient for using a 10th-percentile floor alone: a gene can
> clear a **background** bar while sitting at the 36th percentile. **That defect is not repeated here** — the
> operative criterion is written against the expressed bar, and the percentile rank is reported alongside so
> the magnitude is legible without either bar.

---

## 3. Arm A — CDH4 against the two bars, in 14 CIC-DUX4 primary tumours (14 patients)

| gene | probeset | CIC median | CIC min..max | n < expressed bar | n ≤ floor | pooled pct | rank | NFATc2 median | Δ | Cliff δ | MW p | under criterion? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CDH4** | `1002_at` | **9.8169** | 8.5223..11.3363 | **0/14** | 0/14 | **94.12** | **1011/18,960** | 6.4415 | **+3.3753** | **+0.9388** | **0.0001** | **YES** |
| CDH2 | `1000_at` | 7.3426 | 3.1899..9.2137 | 1/14 | 0/14 | 77.74 | 4,091/18,960 | 3.7709 | +3.5718 | +0.6939 | 0.0097 | context only |
| CDH11 | `1009_at` | 10.2738 | 8.5119..11.1174 | 0/14 | 0/14 | 95.67 | 727/18,960 | 8.8972 | +1.3766 | +0.7959 | 0.0023 | context only |
| CDH3 | `1001_at` | 2.2624 | 2.2156..4.1953 | 13/14 | 0/14 | 16.58 | 15,626/18,960 | 2.2684 | −0.0060 | −0.2041 | 0.4880 | context only |
| CDH1 | `999_at` | 2.2303 | 2.1767..2.2550 | 14/14 | 0/14 | 14.42 | 16,033/18,960 | 2.2410 | −0.0107 | −0.4082 | 0.1490 | context only |
| *PRAME* (anchor) | `23532_at` | 10.6523 | 5.3191..11.3953 | 0/14 | 0/14 | 96.69 | 561/18,960 | 9.3272 | +1.3251 | +0.2653 | 0.3509 | context only |
| *MAGEA4* (anchor) | `4103_at` | 2.6505 | 2.5290..4.6943 | 12/14 | 0/14 | 36.46 | 11,857/18,960 | 2.6424 | +0.0081 | +0.1224 | 0.6888 | context only |

### `K-59-A1` — **DOES NOT FIRE.** The route is **NOT CLOSED** on transcript

Prior declared before looking: **0.55 that it would fire.** CDH4's CIC-DUX4 median is **9.8169** against an
expressed bar of **3.6732** — **94.12nd percentile, rank 1,011 of 18,960, 0 of 14 samples below the expressed
bar and 0 of 14 at the background floor.**

> ⚠⚠ **Per the confounder clause written into the criterion before the run, a non-firing `K-59-A1` yields
> "NOT CLOSED" and NEVER "expressed on the tumour cells."** Bulk tissue cannot assign a transcript to the
> tumour compartment; **no deconvolution was run**; and CDH4 is a documented neural-development cadherin, so
> **vascular and neural stroma in a bulk biopsy is a live alternative explanation that this run does not
> exclude in either direction.**

---

## 4. Arm B — `K-59-B1` **FIRES**: CDH4 is **NOT driver-robust**, and that cuts both ways

Cliff's **δ = +0.9388** (bar 0.50) with **p = 0.0001** (bar 0.05), Δ **+3.3753** against the EWSR1-NFATc2
comparator. Both clauses of the magnitude bar are met, so the criterion fires.

⚠ **`CASE-BASELINE.md` §3 makes `EWSR1::non-ETS` a D4 SUB-ENTITY**, so Arm B tests **driver-robustness across
the 0.311 / 0.306 D1-vs-D4 coin flip**. ⚠⚠ **It CANNOT test "CIC vs Ewing" — EWSR1-NFATc2 is not Ewing
sarcoma**, which is the same refusal night 17 made of this comparator and Sim 51's clause (a) encodes.

**Both readings are recorded, because they point in opposite directions:**

| Reading | What it means |
|---|---|
| ⚠ **Against a therapeutic construct** | A non-driver-robust antigen is live on **only ~0.42 of the posterior (D1+D2 = 0.311 + 0.105 = 0.416, Sim 13)** and **silent on the rest**, in a case whose driver is a coin flip. This is the **exact inverse of PRAME's virtue** — night 21 found PRAME high on *both* sides, and called driver-robustness "exactly what a construct needs" |
| ⭐⭐ **For a diagnostic discriminator** | **A near-separating branch difference in PRIMARY TUMOURS is precisely what a discriminator needs** — and it arrives the same week night 21 **retired** `FH-19-2`, PRAME's discriminator claim, on **p = 0.3509**. **In the identical samples, on the identical platform, in the same run: CDH4 δ +0.9388 / p 0.0001 versus PRAME δ +0.2653 / p 0.3509.** That is a same-run, same-denominator comparison, not a transfer |

---

## 5. Addendum A — two things the headline table hides, computed in the same session

| gene | CIC min..median..max | NFATc2 min..median..max | CIC min > NFATc2 max? | Cliff δ | p |
|---|---|---|---|---|---|
| **CDH4** | 8.5223 .. **9.8169** .. 11.3363 | 5.2172 .. 6.4415 .. **8.8986** | **no** | +0.9388 | 0.0001 |
| CDH2 | 3.1899 .. 7.3426 .. 9.2137 | 3.0308 .. 3.7709 .. 7.3080 | **no** | +0.6939 | 0.0097 |
| CDH11 | 8.5119 .. 10.2738 .. 11.1174 | 8.0585 .. 8.8972 .. 10.1164 | **no** | +0.7959 | 0.0023 |
| CDH3 | 2.2156 .. 2.2624 .. 4.1953 | 2.2460 .. 2.2684 .. 2.2778 | **no** | −0.2041 | 0.4880 |
| CDH1 | 2.1767 .. 2.2303 .. 2.2550 | 2.2180 .. 2.2410 .. 2.2558 | **no** | −0.4082 | 0.1490 |
| *PRAME* | 5.3191 .. 10.6523 .. 11.3953 | 7.7221 .. 9.3272 .. 11.9633 | **no** | +0.2653 | 0.3509 |

**A1. It is NOT complete separation, and it must not be written as one.** One EWSR1-NFATc2 sample reads
**8.8986**, above the CIC-DUX4 **minimum of 8.5223**. δ = **0.9388, not 1.000.** ⚠ This matters because
**complete separation is the exact claim shape night 18 had to demote for `CD276`** when it failed to replicate
in primary tissue. Here the material is *already* primary tissue and the separation is *already* incomplete —
so the honest form is **"near-separating, one overlapping comparator sample"**, and no stronger form is
available from these bytes.

**A2. ⚠ The confound: CDH4 is the LARGEST cadherin difference here, but it is not the ONLY one.**
**CDH11 (δ +0.7959, p = 0.0023) and CDH2 (δ +0.6939, p = 0.0097) move the same way.** So what Arm B detects
may be a **cadherin-PROGRAM difference between the two entities rather than a CDH4-specific one**. CDH4 is the
largest member of that pattern, not a lone signal. ⚠ **CDH1 and CDH3 are at background in BOTH entities**
(14/14 and 13/14 below the expressed bar) — consistent with both being mesenchymal, and therefore **not
informative as negative controls**, so they do not rescue the specificity argument either.

> ⭐ **One thing does partly rescue it, and it comes from the reagent rather than the transcript:** the
> motivating paper reports **Ca4Mab-3 shows no detectable cross-reactivity with 21 other cadherins, including
> both type I and type II** (abstract, read live). **A transcript-level program confound does not defeat a
> reagent that is itself CDH4-selective** — the confound bears on what the *biology* means, not on whether the
> *antibody* would bind the right protein.

**A3. A correction to this script's own inline gloss, recorded rather than edited away (ADR-0025 §1).**
`run_sim59.py`'s comments describe the moving cadherins as a *"type-II/neural"* pattern. **That is wrong and
the platform file says so**: `GPL17811_table.txt` annotates CDH1, CDH2, CDH3 **and CDH4** as *type 1* and
**CDH11** as *type 2* — and the motivating abstract independently calls CDH4 *"a type I cadherin."* **The
pattern is not a cadherin-type pattern at all.** The script's numbers are unaffected; only its gloss was wrong.

---

## 6. What the motivating paper does and does not supply

**Read live, abstract only — no PMC copy exists and full text was not retrieved.**

| ⭐ What it supplies | ⚠ What it does not |
|---|---|
| A **flow-cytometry-capable** anti-CDH4 mAb (**IgG1, κ**) — the abstract's own stated gap is that prior anti-CDH4 mAbs suited **western blotting** only | **Any sarcoma round-cell datum.** CIC, DUX4, Ewing and round-cell appear nowhere |
| **Specificity: no detectable cross-reactivity with 21 other CDHs**, type I and type II | **Any therapeutic result.** It is a **reagent paper**. Its closing *"may have potential applications in the development of therapeutic strategies for CDH4-positive tumors"* is **the authors' own speculative line and is not upgraded here** |
| **Apparent KD ≈ 1.4 × 10⁻⁹ M** (CHO/CDH4) and **1.1 × 10⁻⁹ M** (U2OS) | **Any in-vivo, efficacy, payload or safety data.** None |
| ⭐ **Endogenous CDH4 detected in U2OS — an OSTEOSARCOMA line.** The nearest thing to protein-level evidence that CDH4 protein is present and surface-detectable on a **sarcoma** cell | ⚠ **U2OS is osteosarcoma, not round-cell** — a different family. `n_lines` 1, `n_patients` 1, and **no round-cell line was tested** |

---

## 7. Calibrated confidence, per arm

| Claim | Confidence | Basis |
|---|---|---|
| `CDH4` transcript is well above the expressed bar in CIC-DUX4 primary tumours | **0.90** | 14 independent patients, 0/14 below the bar, 94.12nd percentile; pipeline anchored 2/2 exact to 4 dp |
| The CDH4 **antibody route is not closed** on transcript for the CIC branch | **0.85** | The above, minus the possibility that the signal is wholly non-tumour |
| The signal is **tumour-cell** rather than stromal/vascular/neural | **0.35** | ⚠ **Bulk tissue, no deconvolution, and CDH4 is a neural-development cadherin.** This is the binding uncertainty and it is not resolved here |
| `CDH4` distinguishes CIC-DUX4 from **EWSR1-NFATc2** | **0.80** | δ +0.9388, p = 0.0001, 14 vs 7 patients — but **near-separating, not separating** |
| `CDH4` distinguishes **D1 from D4 generally** | **0.25** | ⚠⚠ **One D4 sub-entity was measured. BCOR-altered and undifferentiated round-cell are `UNEXAMINED`, not unsupported** |
| The branch difference is **CDH4-specific** rather than a cadherin-program effect | **0.30** | ⚠ CDH11 and CDH2 move the same way (§5 A2) |
| A CDH4-directed agent would produce tumour control in this phenotype | **0.05** | Link 1 of 5 only; no protein here, no round-cell protein anywhere, no efficacy datum in any entity |

**Alkylator axis — `UNEXAMINED`.** No CDH4-directed agent has been screened against the VDC/IE backbone in
this catalog or, as far as this run searched, anywhere. ⚠ **It is NOT `UNTOUCHED`**: an *a priori* expectation
that an antibody carries no oxazaphosphorine PK/PD interaction **is not an examination** and may not be
recorded as one.

---

## 8. What I could not establish

- **Protein, in this disease.** Link 1 of 5 (transcript → protein → surface protein → accessible epitope →
  tumour-restricted enough to spare normal tissue). Links 2–5 are untouched.
- **Compartment.** Bulk biopsy, no deconvolution. The single most important open question about this result.
- **The undifferentiated round-cell stratum** — half of what the scan actually asked. GSE60740 carries
  CIC-DUX4 and EWSR1-NFATc2 only. **`UNEXAMINED`, a coverage state, never a null** (ADR-0026).
- **BCOR-altered D4**, likewise `UNEXAMINED`.
- **Normal-tissue sparing / therapeutic window.** CDH4 is a neural-development cadherin; this run says nothing
  about on-target off-tumour risk, and nothing here should be read as implying a window exists.
- **Whether CDH4 is fusion-dependent.** The GSE60740 knockdown samples exist in this series and **were not
  used** — the Arm-D-style perturbation test that Sim 56 ran for PRAME was **not run here**. `UNEXAMINED`,
  and the cheapest remaining follow-on.
- **Ca4Mab-3's full text**, its reactivity beyond the abstract, and any sarcoma testing.
- **DepMap.** No cell-line arm was run, and therefore **no `TE441T` with-and-without pair exists for CDH4** —
  deliberately, because the V3 lane is running that pass tonight on its own figures and a second agent
  computing it would collide.

---

## 9. Provenance obligations

| ADR | Observed how |
|---|---|
| **0026** | Nils and absences reported as coverage gaps; undifferentiated round-cell recorded `UNEXAMINED`, never "negative" |
| **0029** | The CIC branch is reported on its own, never pooled into a "round-cell" figure |
| **0030** | Estimator, both thresholds, detection floor and pseudocount (**none**) declared **in the script before the run**; criteria carry a **magnitude and a confounder**, not an existence condition |
| **0031** | Assay named: **expression BY ARRAY** (Affymetrix HG-U133 Plus 2.0, Entrez custom CDF). **`n` CRISPR = 0, `n` protein = 0 — there is no functional number anywhere in this run** |
| **0032** | Labelling resource named: the **GEO submitter's own sample characteristics** — not DepMap, not Cellosaurus, not Cell Model Passports |
| **0033** | **`n_samples` AND `n_patients`: 14 / 14 and 7 / 7.** One biopsy per patient, **no shared-patient derivatives** — which is exactly why this resource is stronger for a presence question than the 3-line / 2-patient DepMap CIC branch |
| **0034** | Adequacy gate evaluated **first**; it passed, and the rule that it would not be re-cut was written before the run |

---

*Sim 59, night 22, 2027-01-01. Research simulation / hypothesis generation only — not medical advice, not a
diagnosis, not a testing recommendation, and not about any individual.*
