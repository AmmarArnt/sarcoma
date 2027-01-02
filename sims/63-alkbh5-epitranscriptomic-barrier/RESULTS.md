# Sim 63 — RESULTS

**ALKBH5: is the osteosarcoma epitranscriptomic barrier's upstream node even present on the CIC-DUX4 branch?**

**Night 23 · 2027-01-02 · `mrna-vaccine-lead` lane · branch `AmmarArnt/nightly-research-n23`**

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis is a disease
> phenotype, never a person. Nothing here is about anyone's vaccination, in either direction.*

---

## 0. One paragraph

A *Science Advances* paper published this week (**PMID 43265454**, abstract re-fetched live from NCBI
2027-01-02) reports that the RNA demethylase **ALKBH5** is a tumour-intrinsic epitranscriptomic suppressor of
antigen presentation in **osteosarcoma**, acting by **destabilizing `NLRC5`** and thereby blocking
`NLRC5`-dependent enhanceosome assembly at MHC-I promoters. `NLRC5` is this repository's longest-running
class-I node (`L-V34-NLRC5`, 0.78 over four datasets, **none of them causal**, *all perturbation evidence
non-sarcoma / P4*). This sim asks the cheapest possible question about the transfer: **is `ALKBH5` even
transcribed on the CIC-DUX4 branch?** It is — comfortably. The route is therefore **NOT CLOSED**, which is the
weakest possible positive and was pre-committed as such before the run. **The night's more consequential
result is not the measurement but a second paper found while checking it: PMID 42533115 reports `ALKBH5`
*suppressing* PD-L1, so the two literatures prescribe OPPOSITE interventions on the same gene — and the
strongest single number in this run is a confounder, not a finding.**

---

## 1. Adequacy gate `K-63-G0` — evaluated FIRST, all five clauses PASS

| Clause | Test | Result |
|---|---|---|
| (i) | both sha256 recompute from bytes on disk to the Sims 19/44/56/59 values | **PASS** — fifth independent recomputation |
| (ii) | group assignment reproduces 14 CIC-DUX4 + 7 EWSR1-NFATc2 primary biopsies from the GEO submitter's own characteristics | **PASS** |
| (iii) | Sim 56/59 anchors within ±0.10 — `PRAME` 10.6523, `MAGEA4` 2.6505, floor 2.1546 | **PASS** |
| (iv) | **NEW tonight** — Sim 46's `NLRC5` CIC median 3.6728 within ±0.10 | **PASS**, exact delta **+0.000024** |
| (v) | `54890_at` present on GPL17811 → `ALKBH5` measurable | **PASS** |

Clause (iv) is the one that mattered: tonight's entire reading rests on `NLRC5`'s already-measured position,
and it **reproduces to four decimal places under this script's own estimator**, so Sim 46 and Sim 63 are
demonstrably computing the same quantity (ADR-0030).

**Bars, computed on all 587,760 pooled probeset × sample log2 values:**

| Bar | Definition (choice 3) | Value |
|---|---|---|
| Background floor | 10th percentile | **2.1647** |
| **EXPRESSED BAR — THE OPERATIVE ONE** | pooled median (50th pct) | **3.6732** |

Both bars are **declared before the run and copied unchanged from Sim 59**, so tonight's numbers are
commensurable with night 22's on the same array. This two-bar design exists because **this lane's own
`K-56-B1` is the canonical ADR-0040 example of a criterion written against the wrong bar**: it asked whether
`MAGEA4` sat at or below a 10th-percentile *background* floor, and `MAGEA4` cleared it while sitting at the
**36.37th percentile, rank 11,857/18,960 — i.e. at background**. Not repeated here.

---

## 2. The target — `ALKBH5`, probeset `54890_at`

| Quantity | Value |
|---|---|
| CIC-DUX4 median (n = 14) | **6.4356** |
| Percentile rank in the pooled distribution | **69.98** |
| EWSR1-NFATc2 median (n = 7) | 6.2194 |
| Δ (CIC − comparator) | **+0.2161** log2 units (≈ 1.16×) |
| Cliff's δ | **+0.5306** |
| Mann-Whitney two-sided p | **0.055624** |
| vs expressed bar 3.6732 | **at or above**, margin **+2.7624** |
| per-sample CIC values | 6.3938; 7.0875; 6.6402; 6.3713; 6.4166; 6.6093; 6.5949; 6.4407; 6.1209; 6.5234; 6.4122; 6.4518; 6.4305; 5.5968 |

Per-sample values are given because **an aggregate without its spread is not a reportable statistic**. The
spread here is tight (5.60–7.09) — `ALKBH5` is uniformly present across all 14 tumours, not driven by
outliers.

---

## 3. The four pre-registered criteria

| Criterion | Quantity | Bar | Observed | Prior | Verdict |
|---|---|---|---|---|---|
| **`K-63-A1`** route-closing | `ALKBH5` CIC group median | expressed bar **3.6732** | 6.4356 | 0.20 | **DOES NOT FIRE** |
| **`K-63-B1`** magnitude | `ALKBH5` Cliff's δ | **+0.50** | **+0.5306** | 0.25 | **FIRES** |
| **`K-63-B2`** separability | `ALKBH5` Mann-Whitney p | **0.05** | **0.055624** | 0.25 | **DOES NOT FIRE** |
| **`K-63-C1`** transfer | `ALKBH5` Cliff's δ vs the no-difference point, in the same samples where `NLRC5` δ = −0.8776 | **0.00** | +0.5306 | 0.55 | **DOES NOT FIRE** |

### 3a. ⭐ `K-63-B1` fires and `K-63-B2` does not — and that discordance is the methodological result

**Sim 59's `K-59-B1` bundled exactly these two tests into one compound clause** (`|δ| ≥ 0.50` **AND**
`p < 0.05`). Under the bundled form tonight's `ALKBH5` result would have returned a **single flat "does not
fire"**, and the fact that the *magnitude* bar was cleared while the *significance* bar was missed by
**0.0056** would have been invisible.

**ADR-0040 was minted last night and forbids compound criteria. Tonight is the first night it was applied,
and it earned its keep immediately.** The honest statement the split permits — and the bundled form would
have destroyed — is: ***`ALKBH5` clears a large-effect rank-dominance bar in this cohort but does not
separate statistically at n = 14 vs 7, and the p-value is a hair's breadth from the bar rather than far from
it.*** That is a weak, fragile, single-cohort positive. It is **not** "`ALKBH5` is overexpressed".

⚠ **`K-63-B2`'s pre-registered confounder is live and is not waived by the near-miss:** ten genes are read out
by this script and **no multiplicity correction is applied** (declared as choice 5 *before* the run). A
p-value of 0.0556 among ten reads is entirely consistent with chance. **The bar is not re-cut after seeing the
data** (ADR-0034) — and it is worth saying plainly that a 0.0556 is exactly the number that tempts a lane to
re-cut, which is why the refusal is recorded rather than assumed.

### 3b. `K-63-A1` does not fire → "the route is NOT CLOSED", and nothing more

Pre-committed before the run: a non-firing `A1` yields **"the `ALKBH5` route is NOT CLOSED"** — never
"`ALKBH5` is expressed by the tumour cells" and never "`ALKBH5` is overexpressed". **Bulk tissue cannot assign
a transcript to the tumour compartment and no deconvolution is run here.**

⚠⚠ **That confounder is not hypothetical, and tonight the literature credentialed it.** **PMID 42447266**
(*Cancer Res* 2026, abstract read live 2027-01-02) reports **`ALKBH5` in cancer-associated fibroblasts** —
stromal, not tumour-intrinsic — governing an m6A → HSF1 → LIF axis that drives pancreatic cancer metastasis,
with `ALKBH5`⁺HSF1⁺ CAF enrichment independently predicting poor prognosis. **There is a published,
functional, prognostic STROMAL `ALKBH5` programme.** A bulk-tissue `ALKBH5` signal in a sarcoma biopsy is
therefore *genuinely* ambiguous between tumour and stroma, and the pre-registered non-promotion of the
positive stands on stronger ground than when it was written. *(PDAC is P3 on the Directness ladder —
solid-tumour-with-named-mechanism. It credentials the confounder; it transfers nothing else.)*

### 3c. `K-63-C1` does not fire — the direction is reproduced, weakly, against one comparator

The published mechanism requires `ALKBH5` **high** driving `NLRC5` **low**. In the same 14 vs 7 samples, on
the same array, under the same estimator — a same-denominator comparison and **not** a transfer:

| Gene | CIC median | Comparator median | Cliff's δ | p |
|---|---|---|---|---|
| `ALKBH5` | 6.4356 | 6.2194 | **+0.5306** | 0.0556 |
| `NLRC5` | **3.6728** | 5.6331 | **−0.8776** | 0.000516 |

So the directions are **as the osteosarcoma paper predicts**. `K-63-C1` was written to fire if `ALKBH5` were
flat or lower; it was given a **0.55 prior** (this lane expected it to fire) and **it did not**.

⚠ **Pre-registered confounder, unresolved:** the mechanism is **post-transcriptional**, and this is a
**transcript array**. `ALKBH5` mRNA level is not `ALKBH5` enzymatic activity, protein abundance, localization
or substrate availability — **`n` protein = 0 and `n` m6A = 0 for this branch in every public dataset**. A
non-firing `C1` is *consistent with* the mechanism; it cannot support it.

⚠ **And the comparator confound is not resolved either.** `EWSR1-NFATc2` is a **D4 sub-entity**
(`CASE-BASELINE.md` §3) — **not Ewing sarcoma**. A positive δ is equally consistent with the comparator being
low as with CIC being high. This is the identical confound that `L-D1-MHCI` needed an actual comparator
**change** (night 10, against Ewing) to address.

---

## 4. ⚠⚠ THE STRONGEST NUMBERS IN THIS RUN ARE A CONFOUNDER, NOT A FINDING

Context panel, **no criterion attaches to any row** (choice 5, declared before the run):

| Gene | Role | CIC median | Comp. median | Δ | Cliff's δ | p | pct rank | ≥ expressed bar? |
|---|---|---|---|---|---|---|---|---|
| `MYC` | arm PMID 43265454 reports `ALKBH5` sustaining | 11.2221 | 8.0758 | **+3.1463** | **+1.0000** | 0.000017 | 97.83 | YES |
| `ETV4` | canonical direct CIC-DUX4 target (declared context) | 10.6508 | 7.5316 | +3.1191 | **+1.0000** | 0.000017 | 96.68 | YES |
| `METTL3` | m6A writer | 9.2015 | 8.0165 | +1.1850 | +0.9796 | 0.000034 | 91.23 | YES |
| `YTHDF1` | m6A reader | 9.6167 | 9.0483 | +0.5684 | +0.7347 | 0.005642 | 93.27 | YES |
| `YTHDF2` | m6A reader | 9.9070 | 9.5898 | +0.3173 | +0.5102 | 0.066684 | 94.47 | YES |
| `YTHDF3` | m6A reader | 7.5654 | 7.8603 | −0.2949 | −0.3265 | 0.254524 | 79.59 | YES |
| `METTL14` | m6A writer | 7.8540 | 8.4412 | −0.5872 | −0.6531 | 0.015858 | 81.95 | YES |
| `FTO` | the other m6A eraser | 7.9216 | 8.3097 | −0.3881 | −0.5714 | 0.037874 | 82.47 | YES |
| `NLRC5` | class-I transactivator | **3.6728** | 5.6331 | −1.9603 | −0.8776 | 0.000516 | 50.00 | **no** |
| `CCL5` | immune-permissive hub PMID 43265454 reports | **3.0614** | 7.1457 | **−4.0842** | **−0.9796** | 0.000034 | 44.48 | **no** |

### 4a′. `NLRC5` against the operative bar, to six decimal places

**Expressed bar 3.673157 · `NLRC5` CIC median 3.672800 · margin −0.000357 · percentile rank 50.00.**
`NLRC5` falls **below** the operative bar by ~3 ten-thousandths of a log2 unit, and clears the background
floor (2.164710) by 1.5182. ⚠ **A margin that small is far below any plausible array measurement error, so
the "below the bar" call is NOMINAL and must not be leaned on in either direction.** The defensible statement
is **"`NLRC5` sits at the median of this array"** — which the percentile rank says without needing either
bar, and which makes it **MARGINAL on this branch: neither clearly expressed nor clearly absent.** By
contrast `CCL5` is **−0.611757** below the bar and `ALKBH5` **+2.762443** above it; **those two margins are
real.**

### 4a. The compartment confounder, stated as the dominant reading

⚠⚠ **`NLRC5` and `CCL5` are both substantially IMMUNE-CELL-EXPRESSED and both interferon-inducible. So is
`CD274`, which Sim 46 measured in these same 14 tumours: CIC median 2.2966, comparator 3.3369, δ −1.0000,
p 1.72e-05 — sitting 0.1420 above the background floor and FAR BELOW the expressed bar.** So are `HLA-A/B/C`,
`TAP1` and `PSMB9`, every one of which `L-D1-MHCI` reports low in this same cohort.

**A tumour biopsy with little immune infiltrate and no interferon tone would produce exactly this pattern
across every one of those genes at once.** That is **one explanation, not eight findings**, and these are
**NOT independent observations**. No deconvolution and no interferon-signature scoring has been run on this
cohort by this repository.

**Consequence for the night's headline, stated against rather than for it:** `CCL5` being below the expressed
bar is *consistent with* PMID 43265454's "the immune-permissive programme is absent" reading — and **equally
consistent with "these biopsies contain few lymphocytes"**, which is the more parsimonious explanation of all
eight genes simultaneously. **This sim cannot separate them and does not claim to.**

### 4b. ⚠ A confounder this lane is recording against a 0.90-confidence row, not quietly fixing

The same argument touches **`L-D1-MHCI`** (0.90, `CORROBORATED`, two nights). The register credits its
night-5 **GSE60740 tissue** arm as *stronger* than the DepMap arms — *"Primary tissue, so not subject to the
CD44-high persister bias that qualifies every DepMap statement in this repo"* — and records a composition
caveat only for the night-10 **model** arm (*"`B2M` is expressed by every cell type"*). **The
infiltrate / interferon-tone confounder on the night-5 TISSUE arm does not appear to be recorded anywhere.**

**This is RECORDED, not fixed** (ADR-0025 §1). It does **not** overturn `L-D1-MHCI`: the single-cell evidence
behind `L-V34-NLRC5` — `B2M` detected in **99.4%** of tumour cells while `NLRC5` sits at **3.1%** — is
exactly the observation a pure-infiltrate explanation cannot produce, and it is the reason the row survives
this caution. But the **bulk tissue arm alone cannot carry the tumour-intrinsic reading**, and the cheap test
that would separate them is named in §6.

### 4c. `MYC`, and why its perfect separation is the least informative number here

`MYC` δ **+1.0000**, Δ **+3.1463**, 97.83rd percentile — complete rank separation. PMID 43265454 reports
`ALKBH5` sustaining `MYC`. **But `ETV4` — a canonical *direct* CIC-DUX4 target, nothing to do with m6A —
shows δ +1.0000 and Δ +3.1191 in the same samples.** CIC-DUX4 is a transcriptional activator with a broad
neomorphic target programme, so "a proliferation/amplifier gene is high on the CIC branch" is **exactly what
the driver predicts without any epitranscriptomic story at all**. `MYC` is reported here as context and
**attributed to nothing**.

### 4d. The m6A machinery is broadly dysregulated, and that argues *against* a simple story

Both writers move (**`METTL3` +0.98, `METTL14` −0.65 — in opposite directions**), both erasers move
(**`ALKBH5` +0.53, `FTO` −0.57 — in opposite directions**), and the readers split (`YTHDF1` +0.73,
`YTHDF2` +0.51, `YTHDF3` −0.33). **A writer and an eraser both rising is not a coherent "net
hypomethylation" signature**, and no m6A measurement exists to adjudicate. Hypothesis-generating only; under
no criterion; **grep-verified absent from every per-gene CSV on disk before tonight**, so none of these is a
repeat.

---

## 5. ⚠⚠ THE NIGHT'S MOST CONSEQUENTIAL RESULT: TWO LITERATURES PRESCRIBE OPPOSITE INTERVENTIONS

Found by running one cheap targeted query (`ALKBH5` × alkylating/oxazaphosphorine/chemosensitivity, 40
records, all live from NCBI 2027-01-02) **before** building anything on the headline paper.

| Source | Direction | Proposed intervention |
|---|---|---|
| **PMID 43265454** *Sci Adv* 2027, osteosarcoma | `ALKBH5` **destabilizes `NLRC5`** → blocks MHC-I enhanceosome → **depletion restores MHC-I and causes regression** (syngeneic + humanized mouse) | **DEPLETE `ALKBH5`** |
| **PMID 42533115** *Oncogene* 2026, mut-p53 tumours | mut-p53 **inhibits `ALKBH5`** → m6A-`YTHDF3`-mediated **upregulation of PD-L1** → immune evasion; **exogenous `ALKBH5` suppresses PD-L1 and enhances CTL killing** | **RESTORE `ALKBH5`** |

**Both papers are about immune evasion. Both are `Preclinical-Animal`. They require opposite manipulations of
the same gene.** One raises the antigen-presentation arm; the other lowers the checkpoint arm.

**Why this lands on this lane's standing caution rather than contradicting it.** This lane's mandate already
requires an MHC-I route to be reported as a **trade-off, not a win**, because night 21's Sim 55 found
**`CD274` moving over `HLA-B`** on this axis. **PMID 42533115 now supplies a named molecular mechanism for
exactly that trade-off**: depleting `ALKBH5` is mechanistically what mut-p53 does, and it raises PD-L1 via
`YTHDF3`. **So the WARNING half of the V3 → V4 bridge gains a second, independent line of support, from a
completely different literature (p53/CTL biology) than the one that produced it (this repository's own
expression data).**

⚠ **And the apparatus is in place on this branch while the substrate is not.** `YTHDF3` is expressed here
(7.5654, 79.59th percentile, above the expressed bar) — the reader that executes the PD-L1 upregulation is
present. `CD274` itself sits at **background** (2.2966, Sim 46). **Both readings must be given:** there is
little PD-L1 to lose at baseline, *and* the machinery to manufacture it is intact. **This sim measured
neither PD-L1 protein nor any perturbation and settles nothing.**

### 5a. The alkylator axis — `UNSUPPORTED` by a named search, and explicitly NOT `UNTOUCHED`

**The gene family's name is "alkB, alkylation repair homolog".** `ALKBH2` and `ALKBH3` *are* DNA
alkylation-damage reversal enzymes. **Cyclophosphamide and ifosfamide are alkylating agents, and a complete
radiographic response to four cycles of ifosfamide is the best-evidenced functional property of this
phenotype** (`CASE-BASELINE.md` §2). It would be negligent not to examine it.

**Search run, named:** PubMed via `scripts/pubmed_fetch.py`, `(ALKBH5) AND (alkylating OR cyclophosphamide OR
ifosfamide OR "alkylation repair" OR chemosensitivity OR chemoresistance)`, `--retmax 40 --require-abstract`,
live 2027-01-02. **40 records returned; not one concerns alkylating-agent or oxazaphosphorine sensitivity.**
The nearest hits are sorafenib adaptation in HCC (PMID 42691501) and AML therapy resistance reviews
(PMID 43051605) — **different drug classes**.

**Verdict: `UNSUPPORTED` for "`ALKBH5` modulates alkylating-agent sensitivity" — searched, named, nothing
found — and explicitly NOT `UNTOUCHED`.** What would have had to exist for this search to find one: any
report of oxazaphosphorine or nitrogen-mustard sensitivity shifting under `ALKBH5` perturbation, in any
model. **Next unsearched sources:** Europe PMC full-text search, and the `ALKBH2`/`ALKBH3` off-target
literature for any small-molecule `ALKBH5` inhibitor — **the family-level selectivity question is the real
hazard here and it was not searched tonight.**

⚠ **So the alkylator call on the `ALKBH5` lead is `HAZARD — UNEXAMINED at the family-selectivity level`,
not `UNTOUCHED`.** An *a priori* expectation that an RNA demethylase carries no alkylator interaction **is
not an examination** — the same standard night 22's Sim 59 applied to an antibody, and a sharper case here
because two of this enzyme's closest paralogues repair precisely the lesion class the backbone regimen
creates.

---

## 6. What would move this — the named next steps, cheapest first

1. **Deconvolution / interferon-signature scoring of the 14 GSE60740 CIC biopsies.** The single highest-value
   cheap test in this file: it is the one thing that separates "tumour-intrinsic class-I suppression" from
   "low immune infiltrate" on the arm `L-D1-MHCI` treats as its stronger one. **No new data needed.**
2. **The Arm-D-style fusion-dependence test.** The GSE60740 knockdown samples exist and were **deliberately
   not used here** (Sim 59's precedent). Is `ALKBH5` — or `NLRC5` — fusion-dependent? This lane **invented
   that estimator** for `PRAME` on Sim 56.
3. **Full text of PMID 43265454.** `pmc: null`; the abstract does **not** state whether `NLRC5` itself was
   perturbed, so *"`NLRC5`-dependent enhanceosome assembly"* may be their result or cited background. **The
   claim that the `NLRC5` knockdown has now been run in a sarcoma model is `[VERIFY]` and is NOT asserted
   here.**
4. **Any m6A measurement on any CIC-rearranged material.** Currently `n` = 0 — a coverage gap, not a null.

---

## 7. Honest limitations

- **Transcript only.** `n` CRISPR = 0 · `n` protein = 0 · `n` m6A = 0 · `n` deconvolution = 0. The published
  mechanism is post-transcriptional and nothing here measures it.
- **One cohort, one array, one comparator, and the comparator is a D4 sub-entity — not Ewing.** No
  CIC-vs-Ewing contrast is tested.
- **n = 14 vs 7.** `K-63-B2` missed its bar by 0.0056 and **no multiplicity correction was applied** across
  ten genes (declared in advance).
- **Bulk tissue.** The compartment confounder (§4a) dominates the three immune-expressed genes and is
  credentialed by PMID 42447266.
- **Osteosarcoma is not this subtype** — P2, sarcoma, **not round-cell, not P0, not P1**. "Amplified and
  overexpressed" is an osteosarcoma copy-number statement and is not transferred. The regression result is a
  **genetic depletion in mouse models, not a drug.** The immunopeptidomics antigens are **its** antigens and
  **none is established in any round-cell tumour.**
- **GEO freshness not re-verified.** Bytes cached 2026-12-21; this sim asserts only that the bytes on disk are
  unchanged, not that GEO still serves them.
- **Driver unresolved.** D1 0.311 ≈ D4 0.306, overlapping 90% CIs; D1+D2 = **0.416 ≈ ~0.42**. Everything
  computed on the CIC arm is discounted accordingly, and "not CIC-DUX4" is **not** claimed either (~26%
  holds).
- **Grounding WEAK** — exit 0, 60 rows, merged spans and one mis-typing reproduced (`MANIFEST.md` §5).

---

## 8. Verdicts in one line each

- **`K-63-A1` does not fire** → the `ALKBH5` route is **NOT CLOSED** on the CIC branch. *Not* "expressed by
  tumour cells"; *not* "overexpressed".
- **`K-63-B1` fires, `K-63-B2` does not** → large-effect rank separation **without** statistical separation at
  n = 14 vs 7, p = 0.0556, no multiplicity correction. **ADR-0040's no-compound-criteria rule made this
  legible on the first night it was applied.**
- **`K-63-C1` does not fire** → the osteosarcoma mechanism's direction is **reproduced, weakly, against one
  comparator**, in the same samples, under the same estimator. Prior was 0.55 that it would fire.
- **The dominant reading of this file is §4a's compartment confounder**, and the night's most decision-relevant
  output is **§5's opposite-direction conflict**, which is a **WARNING about an MHC-I route, not a lead.**
