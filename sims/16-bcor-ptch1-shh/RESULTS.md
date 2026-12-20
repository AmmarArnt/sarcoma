# Sim 16 — Separating BCOR from the PTCH1 confound on the SHH / vismodegib node

**Run 2026-12-20 (night 4).** Two parts:
`run_bcor_ptch1.py` (cell lines) → `results.json`, and
`run_tumour_cohort.py` (primary tumours) → `results_tumour_cohort.json`. Provenance: `MANIFEST.md`.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.**

## The question, and why it was queued

Night 3's BCOR review found the branch prognostically informative and therapeutically quiet, with
exactly one new node surviving: **BCOR loss-of-function → SHH activation → SMO inhibition
(vismodegib)**, from **PMID 41419593** (chondrosarcoma organoids, n = 2, plus a xenograft).
`findings-ranking.md` scored it **Low** and named the reason —

> "**PTCH1 LOF is the canonical sufficient cause of SHH activation and co-occurs in the same lines, so
> the BCOR contribution is not isolated.** … **Separating falsifier is cheap and decisive:** BCOR-altered,
> **PTCH1-wild-type** lines showing no SHH-target elevation and no SMO-inhibitor sensitivity."

**That framing turns out to be wrong in one important respect, and the correction is this sim's main
output: the falsifier is cheap, but it is not decisive, because it has no working positive control in
any public dataset.**

## Kill criterion and control gate — stated before the run

| ID | Criterion |
|---|---|
| **K-BP** | BCOR-altered / PTCH1-wild-type samples show **no** SHH-target elevation vs samples altered in neither, **and no** vismodegib/cyclopamine sensitivity → **FH-BCOR.2 dies.** |
| **control gate** | Interpretable **only if** the PTCH1-altered / BCOR-wild-type arm **does** show SHH-target elevation. If the control arm is flat too, the honest output is **"not testable in this model system"**, not a kill. |

The gate was written in because canonical SHH is **ligand-dependent and paracrine**: a monoculture has
no stroma to supply the ligand, so a flat BCOR arm in cell lines would have been uninformative by
construction. That prediction is exactly what happened — and then it happened again in tumours, for a
different reason.

## Part 1 — cell lines (DepMap 24Q4 + GDSC 8.5): control fails

SHH-core composite = mean log2(TPM+1) over **GLI1, HHIP, PTCH2**.

| Group | n | SHH-core median | Δ vs "neither" | one-sided p |
|---|---|---|---|---|
| BCOR-alt / PTCH1-WT | 38 | 0.49 | **−0.05** | 0.438 |
| **PTCH1(or SUFU)-alt / BCOR-WT** *(the control)* | 39 | 0.72 | **+0.19** | **0.237** |
| both altered | 3 | 0.57 | +0.04 | 0.497 |
| neither | 1,517 | 0.53 | — | — |

**GLI1 sits at 0.71–1.04 log2(TPM+1) in every genotype group** — i.e. canonical SHH output is
effectively **off in all of them, including the PTCH1-altered lines**. The control does not fire.

**SMO inhibitors have no dynamic range either** — the same failure mode Sim 14 found for alkylators:

| Assay | n | median AUC | IC50 above the top tested dose in | top dose |
|---|---|---|---|---|
| GDSC2 vismodegib | 948 | 0.974 | **100 %** of lines | 10 µM |
| GDSC1 vismodegib | 935 | 0.976 | **99 %** | 10 µM |
| GDSC1 cyclopamine | 394 | 0.975 | **94 %** | 16 µM |

No group difference reaches significance in any of the three (best: GDSC1 vismodegib, BCOR arm n = 13,
p = 0.079 — and in an assay where 99 % of IC50s are extrapolated, which Sim 14's cyclophosphamide
control showed is enough to manufacture a q = 10⁻⁴ on its own).

**Part 1 verdict: NOT TESTABLE in cell lines** — as pre-registered, reported as a model-system limit
rather than a kill.

## Part 2 — primary tumours (10,071 samples, 32 TCGA studies): control fails again, differently

Primary tumours have the stroma cell lines lack, so the control had a real chance here. It did not take
it. mRNA z-scores, same composite.

| Group | n | median SHH-core z | Δ vs "neither" | one-sided p | Cliff's δ |
|---|---|---|---|---|---|
| BCOR-mut / PTCH1-WT | 256 | −0.139 | **−0.041** | 0.655 | −0.015 |
| **PTCH1(or SUFU)-mut / BCOR-WT** *(the control)* | 231 | −0.164 | **−0.066** | **0.883** | −0.046 |
| both altered | 73 | −0.109 | −0.011 | 0.812 | −0.060 |
| neither | 9,511 | −0.098 | — | — | — |

Per-gene medians are flat to three decimal places in both directions (GLI1: BCOR +0.010, PTCH1 +0.078,
neither −0.018). The per-study paired check — which exists so that a pan-cancer composition effect
cannot masquerade as a pathway effect — shows **no consistent direction in either arm**: across the 11
studies with ≥ 5 BCOR-mutant samples, the BCOR Δ is positive in 5 and negative in 6, ranging −0.747
(COADREAD) to +0.305 (UCEC); the PTCH1 Δ is just as scattered, −0.628 to +0.803.

### Why the control fails here, which is the actual finding

**The public cohorts that contain BCOR mutations are not the cohorts that contain SHH-driven biology,
and a mutation call cannot tell a driver from a passenger.** The BCOR and PTCH1 mutation counts
concentrate exactly where mutation burden is highest — UCEC 245, STAD 77, SKCM 75, COADREAD 66 — i.e.
in MSI, POLE and UV-hypermutated tumours, where a *PTCH1* missense call is overwhelmingly likely to be
a passenger. The entities where PTCH1 loss really does drive SHH — **basal cell carcinoma and SHH-group
medulloblastoma** — are **not in TCGA PanCancer Atlas at all**.

**And they cannot be substituted in.** Every SHH-driven study on cBioPortal was checked and **none has
an mRNA profile**: `bcc_unige_2016` (n = 293), `mbl_dkfz_2017` (n = 491), `mbl_broad_2012`, `mbl_icgc`,
`mbl_pcgp`, `mbl_sickkids_2016` — mutations only. The cohorts with the biology have no expression; the
cohorts with expression have no biology.

## Verdict

> **FH-BCOR.2 is NOT ADVANCEABLE IN SILICO**, in either model system, and the reason is a missing
> positive control rather than a negative result. **K-BP could not be evaluated.** The node is neither
> confirmed nor killed — it stays exactly where night 3 left it, at **Low / `EXPLORING`**, and the
> correct status change is to **stop calling the separating falsifier "cheap and decisive in silico."**

**The correction to the register (this is the part to carry forward).** `findings-ranking.md` called
this experiment cheap and decisive. It is cheap — the whole thing ran in minutes on public APIs — but
it is not decisive, because deciding it needs a system in which PTCH1 loss demonstrably raises GLI1,
and no public dataset that contains BCOR status provides one.

**What would actually decide it**, in order of how far each is from available data:

1. **An isogenic BCOR-knockout line carrying a GLI-luciferase reporter, with and without SHH ligand.**
   This is a wet-lab experiment. Under the standing mandate the instruction is to push in silico until
   computation runs out — on this lead, computation has run out, and saying so is the honest report.
2. A cohort of **SHH-group medulloblastoma or BCC with paired expression and BCOR status**. It would
   answer the question immediately; it does not exist on cBioPortal and would need assembling from GEO
   plus separate mutation calls, which is a different and much larger piece of work.
3. **BCOR knockdown/knockout perturbation expression data** (LINCS or GEO) scored on an SHH signature —
   intermediate in cost, and the cheapest of the three that remains computational. **Not attempted
   tonight.**

## What I could not establish

- **Whether BCOR loss activates SHH.** Nothing here speaks to that either way. PMID 41419593's n = 2
  organoid result stands as it was, `[VERIFY]`, neither corroborated nor refuted.
- **Whether vismodegib would do anything in a BCOR-altered sarcoma.** The GDSC assays cannot address it.
- **Whether the DepMap damaging-mutation calls capture BCOR loss well.** BCOR is X-linked and large;
  truncating alterations, structural variants and the *BCOR::CCNB3* fusion are not all represented in a
  damaging-SNV matrix. A fusion-driven BCOR alteration — which is what the case's D4 branch would
  involve — is **not** in this genotype definition at all. That is a real limitation on transferring
  any of this to the case.
- **Anything about this patient.** Cell lines and other tumour types only.

## Confidence

| Claim | Confidence | Basis |
|---|---|---|
| Canonical SHH output is off in cancer cell lines regardless of PTCH1 status | **0.85** | GLI1 ≈ 0.7–1.0 log2(TPM+1) in all four genotype groups, n = 1,597; mechanistically expected for a paracrine pathway in monoculture |
| PTCH1 mutation does not mark raised SHH output in TCGA PanCancer Atlas | **0.80** | n = 231 vs 9,511, Δ −0.066, p = 0.88, Cliff's δ −0.046, and no consistent per-study direction |
| The failure is passenger-mutation dilution plus cohort composition, not an absence of SHH biology in general | **0.70** | the mutation counts track hypermutation (UCEC/STAD/SKCM/COADREAD) and the SHH-driven entities are absent from the cohort set — a strong inference, but an inference |
| **FH-BCOR.2 is not advanceable in silico with public data** | **0.85** | two independent model systems, both with a failed positive control, plus a direct check that every SHH-driven cBioPortal study lacks expression |
| BCOR-altered / PTCH1-WT samples show no SHH elevation | **no confidence assignable** | the control gate failed; the comparison carries no information |

**Grounding:** `grounding.tsv` — `v3-synthetic-lethality` team, **26/26 entities recognized**, no merged
spans.

**Evidence tier:** `Preclinical-Cell` (part 1) and `Mechanistic` (part 2, human tumour expression). The
headline output is a **testability** finding, which carries no biological tier at all — and is recorded
that way rather than being dressed up as a negative result.
