# Sim 21 — `L-V34-NLRC5` night 1: which part of the MHC-I program actually needs *NLRC5*?

**Run 2026-12-22 (night 6).** Research simulation / hypothesis generation only.
**Not medical advice, not a diagnosis, not a testing or treatment recommendation.**

**Scripts:** `run_sim21.py` (Part A, kill criteria pre-registered in its docstring) ·
`part_bcd.py` (Parts B/C/D, Part D's criteria pre-registered in its docstring before Part D first ran)
**Data:** `MANIFEST.md` · **Grounding:** `grounding.tsv` · **Entities:** `entities.txt`

---

## One-paragraph summary

**The register named this experiment and pre-registered its direction. The direction is wrong.**
Night 5 inferred — from A673 peak calls showing no H3K27me3 on the peptide-loading machinery — that
tazemetostat raises *HLA-B* **directly** (PRC2) and raises *TAP1*/*PSMB9* **indirectly** via *NLRC5*, and
named the test: *"knock NLRC5 down and see whether the TAP1/PSMB9 arm collapses while HLA-B does not."*
**Three independent lines of evidence, in two directions, all say *HLA-B* is the MOST *NLRC5*-coupled
member of the module, not the least.** In DepMap across **1,673 cell lines**, with global interferon tone
partialled out, *HLA-B* has the **highest** partial correlation with *NLRC5* of any module gene
(**ρ = 0.607**) — above *PSMB8* 0.554, *PSMB9* 0.544, *TAP1* 0.473. **K-D1 fires.** Separately,
**Part A's own knockdown control K-R0 fired** and GSE202852 is reported as **not adequate** for the
decisive test on either the original or a repaired specification. **The *NLRC5* node itself is not
killed and is strengthened** — what is killed is the direct-vs-indirect *split* the lead was built on.

---

## The claim under test, and why its prior had already moved before this sim ran

Sim 20 ran **earlier the same night** on 18 Ewing lines and found that *TAP1* (3.30x), *PSMB8* (3.14x)
and *PSMB9* (4.00x) **do** carry H3K27me3 — including in A673 itself (6.58x / 4.05x / 6.53x), where
night 5's peak calls had reported none. **So the chromatin half of the direct/indirect split was already
weakened before Sim 21 executed, and that is recorded in `run_sim21.py`'s docstring rather than
discovered afterwards.** Sim 21 tests the expression half, independently.

## Transfer distance — stated up front

A GEO search for *NLRC5* perturbation in human cells returned **4 series** with knockdown/knockout/
siRNA/shRNA/CRISPR and **15** overall. **None is a sarcoma.** Sources searched: **GEO DataSets (`gds`)
via NCBI E-utilities**, queries recorded in `MANIFEST.md`. **Not searched: SRA, ArrayExpress, ENCODE
perturbation, Expression Atlas.** Per ADR-0026 this is a statement about the search, not about the world.

| Part | Dataset | Direction | Transfer |
|---|---|---|---|
| A, B | **GSE202852** EndoC-βH1 pancreatic β-cells, siNLRC5 vs siCT ± IFNα, n = 48 | **loss** | **P4 pathway-only** — not a sarcoma |
| C | **GSE22064** Jurkat T cells, NLRC5-WT/Walker B vs GFP/Walker A/AB | **gain** | **P4 pathway-only** — not a sarcoma |
| **D** | **DepMap 24Q4** `OmicsExpressionProteinCodingGenesTPMLogp1`, 1,673 lines | correlational | **includes a 27-line round-cell subset** |

Parts A–C test the **wiring** of the MHC-I program, which is cell-type-general. **They say nothing about
sarcoma biology.** Part D is the only part with round-cell lines in it.

---

## Part A — the pre-registered knockdown test. **K-R0 FIRED.**

| Criterion | Outcome |
|---|---|
| **K-R0** knockdown control, **evaluated first** | **FIRES** — *NLRC5* median log2FC **−0.322** against a −0.5 bar (p = 2.8 × 10⁻⁴). **Sim declared NOT TESTABLE as specified.** |

### Why it failed, diagnosed rather than hidden

***NLRC5* is interferon-inducible**, and the pre-registration did not account for it:

| Condition | Arm | *NLRC5* median expression |
|---|---|---|
| untreated | siCT | **0.508** |
| untreated | siNLRC5 | 0.503 |
| IFNα | siCT | **51.652** |
| IFNα | siNLRC5 | 40.312 |

**At baseline there is nothing to deplete** — a ~100× induction separates the two conditions. Averaging
across both was **a specification error on my part**, the same class of error as night 5's K3-pr-C
threshold, and it is recorded as such.

**But the repaired criterion does not rescue it.** Restricted to the IFN arm, where the target is
expressed, the knockdown is a median **27.2%** (log2FC **−0.447**, p = 9.8 × 10⁻⁴) — **still short of
−0.5**. Untreated arm: −0.055, p = 0.27.

> **A 27% depletion of a transcriptional transactivator cannot decide which downstream genes depend on
> it.** GSE202852 is therefore reported as **NOT ADEQUATE for the decisive test on either
> specification** — not as a negative result. Part B runs it anyway, labelled exploratory.

---

## Part B — GSE202852, IFN arm only. **EXPLORATORY AND DIRECTIONAL ONLY.**

12 matched pairs. log2FC siNLRC5 / siCT:

| Gene | median log2FC | p |
|---|---|---|
| ***HLA-B*** | **−0.839** | 4.9 × 10⁻⁴ |
| *HLA-E* | −0.627 | 4.9 × 10⁻⁴ |
| *PSMB9* | −0.513 | 4.9 × 10⁻⁴ |
| *PSMB8* | −0.456 | 4.9 × 10⁻⁴ |
| *B2M* | −0.358 | 4.9 × 10⁻³ |
| *TAPBP* | −0.121 | 1.6 × 10⁻² |
| **machinery median** | **−0.407** | — |
| **housekeeping median** | **+0.006** | — |

**Directional read: *HLA-B* falls roughly twice as far as the machinery median (−0.839 vs −0.407), with
housekeeping flat.** That is the **opposite** of the register's prediction. Weak knockdown, one cell
type, exploratory — but the direction is unambiguous and the housekeeping control is clean.

## Part C — GSE22064, *NLRC5* **gain** of function. Opposite direction, and it agrees.

Active (NLRC5-WT, Walker B) minus inactive (GFP, Walker A, Walker AB), log2:

| Gene | active − inactive |
|---|---|
| ***HLA-B*** | **+2.180** |
| *HLA-C* | +1.888 |
| *PSMB9* | +1.812 |
| *HLA-A* | +1.780 |
| *TAP1* | +1.279 |
| *B2M* | +0.998 |
| *PSMB8* | +0.750 |
| *TAP2* | +0.291 |
| *TAPBP* | +0.113 |
| **housekeeping median** | **−0.009** |

***HLA-B* rises the most of any gene in the panel**, with housekeeping flat. **Second direction, same
answer.**

**Two bugs in my own first pass, both caught and both recorded:**
1. The grouping chain tested `"gfp"` **before** `"wt"`, and because every construct is GFP-tagged this
   misassigned `gfp-nlrc5-wt` to *inactive* — leaving 1 active vs 4 inactive. Fixed to 2 vs 3, with the
   ordering requirement commented in the script.
2. The GEO `VALUE` column on this platform is **linear intensity, not log2**. The first pass assumed
   log2 and produced nonsense (`HLA-B +4704 log2`). The scale is now **detected at runtime** and logged.

**Severe limitation: n = 2 vs 3, with no within-group replicates** — the study uses the mutant classes
*as* replicates. **No p-value is computed and none should be.** Directional only.
***NLRC5* itself reads −0.968**, which is wrong for an overexpression experiment and most likely reflects
probes against endogenous sequence absent from the transgene. **So the construct is not independently
confirmed by the array, and the grouping rests on the authors' annotation.**

---

## Part D — the real test: DepMap 24Q4, 1,673 lines, with interferon tone partialled out

This is better than the knockdown on every axis that matters: large n, includes round-cell lines, and —
critically — **controls the one confound that makes naive MHC-I co-expression uninformative**, namely
that everything in the module co-varies with interferon tone. The IFN covariate is the mean of
*IFIT1, IFIT3, MX1, OAS1, ISG15, STAT1, STAT2, IRF9, IRF1, OASL*; partial Spearman via rank residuals.

| Criterion | Outcome |
|---|---|
| **K-D0** control, **first** | **PASSES** — housekeeping median \|ρ\| **0.081** vs module **0.618** |
| **K-D1** the separation test | **FIRES** — machinery median partial ρ **0.480** vs *HLA-B* **0.607**. *HLA-B* is **more** *NLRC5*-coupled, not less. |
| **K-D2** IFN-bystander kill | Does **not** fire — module median \|partial ρ\| **0.473** (raw 0.618). **The coupling survives.** |

### All 1,673 lines

| Gene | ρ(*NLRC5*) | partial ρ | partial p |
|---|---|---|---|
| ***HLA-B*** | **0.728** | **0.607** | 6 × 10⁻¹⁶⁹ |
| *PSMB8* | 0.691 | 0.554 | 2.5 × 10⁻¹³⁵ |
| *PSMB9* | 0.688 | 0.544 | 3.2 × 10⁻¹²⁹ |
| *B2M* | 0.618 | 0.487 | 1.5 × 10⁻¹⁰⁰ |
| *TAP1* | 0.632 | 0.473 | 6.1 × 10⁻⁹⁴ |
| *HLA-A* | 0.575 | 0.443 | 1.5 × 10⁻⁸¹ |
| *HLA-C* | 0.592 | 0.436 | 2.1 × 10⁻⁷⁸ |
| *HLA-E* | 0.543 | 0.379 | 2.7 × 10⁻⁵⁸ |
| *TAP2* | 0.499 | 0.368 | 7.2 × 10⁻⁵⁵ |
| *TAPBP* | 0.375 | 0.150 | 7.7 × 10⁻¹⁰ |
| housekeeping (median) | **0.081** | — | — |

### The round-cell subset (n = 27) — and it points the OTHER way

| Gene | ρ(*NLRC5*) | partial ρ | partial p |
|---|---|---|---|
| *PSMB8* | 0.767 | **0.729** | 1.6 × 10⁻⁵ |
| *HLA-E* | 0.698 | 0.651 | 2.4 × 10⁻⁴ |
| *PSMB9* | 0.741 | 0.603 | 8.7 × 10⁻⁴ |
| *TAP1* | 0.686 | 0.514 | 6.1 × 10⁻³ |
| ***HLA-B*** | 0.533 | **0.483** | 1.1 × 10⁻² |
| *TAP2* | 0.542 | 0.346 | 0.077 |
| *HLA-A* | 0.501 | 0.332 | 0.091 |
| *HLA-C* | 0.502 | 0.230 | 0.25 |
| *B2M* | 0.243 | 0.151 | 0.45 |

**In the 27 round-cell lines the ordering reverses toward the register's prediction** — *PSMB8* (0.729),
*PSMB9* (0.603) and *TAP1* (0.514) all exceed *HLA-B* (0.483). **This is the subset that matters for this
case, and it is n = 27 with wide and overlapping confidence.** It is reported because reporting only the
all-lines result would hide the one subset relevant to the patient, and reporting only the subset would
be cherry-picking the smaller n. **The pre-registered K-D1 was computed on all lines and it fired there.
The subset is a signal worth a second night, not a result.**

---

## Verdict on the lead

| Row | Before | After | Why |
|---|---|---|---|
| **`L-V34-NLRC5`** — *NLRC5* is the shared suppressed node on the V3/V4 threads | 0.55 | **0.75** | Strengthened on data the lead did not have: coupling to the whole module across 1,673 lines **survives IFN-tone partialling** (0.473 median), housekeeping flat at 0.081, and **both** perturbation directions move class-I with *NLRC5*. |
| **`L-V34-NLRC5-sep`** — the machinery arm is *NLRC5*-mediated while *HLA-B* is direct-PRC2 | (implied 0.55) | **0.15, KILLED** | **K-D1 fired on 1,673 lines**, and Parts B and C agree in two directions: *HLA-B* is the **most** *NLRC5*-coupled module member. Sim 20 independently removed the chromatin premise by showing *TAP1*/*PSMB8*/*PSMB9* **do** carry H3K27me3. |

**What this does to the V3 → V4 bridge.** Night 5's mechanism — "EZH2i raises *HLA-B* directly and the
machinery indirectly" — **does not survive the night.** The replacement, supported by both of tonight's
sims, is less tidy and better evidenced:

> *PRC2 and *NLRC5* act on an **overlapping**, not a partitioned, set of presentation genes. *HLA-B*,
> *TAP1*, *PSMB8* and *PSMB9* are each **both** H3K27me3-marked (Sim 20, 18 lines) **and**
> *NLRC5*-coupled (Sim 21, 1,673 lines). There is no clean direct/indirect decomposition to exploit.*

**This is a mechanism correction, not a therapeutic conclusion.** It does not change whether EZH2
inhibition raises class-I — Sim 17's result stands — only *why*, and it removes a decomposition the
catalog should not have carried.

---

## Honest limitations

- **Part D is correlational.** Co-expression across cell lines is not causation, and partialling out an
  IFN signature built from 10 genes does not remove every shared driver. A line with high *NLRC5* and
  high class-I may share an upstream regulator rather than a causal edge.
- **Parts A–C are all non-sarcoma (P4).** The wiring question is cell-type-general, but the *magnitudes*
  are not transferable and no magnitude from Parts A–C is quoted as applying to this tumour.
- **Part A's knockdown is inadequate and Part C has n = 2 vs 3.** Neither is a result on its own. Their
  value is that they are **two directions** and they **agree with the large-n analysis**.
- **The round-cell subset is n = 27** and defined by an Oncotree substring match
  (`Ewing|Desmoplastic|Round Cell|CIC`) on DepMap's `OncotreeSubtype`. It almost certainly contains
  **no confirmed CIC-DUX4 line with a CIC-DUX4 label** — DepMap's round-cell representation is
  overwhelmingly Ewing. **It is a family-level subset, P1 at best.**
- **The CD44-high persister bias applies** (PMID 42925917, annotated centrally in
  `findings-ranking.md`): every DepMap-derived statement here describes the CD99-high bulk, not the
  persister compartment.
- **No protein, no surface peptide–MHC, anywhere in this sim.**
- **DepMap 24Q4 remains the newest public release** reachable via the figshare API (night 4's finding,
  unchanged).

## What I could not establish

- Whether *NLRC5* is **required** for class-I in any round-cell sarcoma cell. No such perturbation exists
  in the sources searched (GEO DataSets; **SRA, ArrayExpress, ENCODE perturbation and Expression Atlas
  not searched**).
- Whether *NLRC5* restoration would **raise** class-I in a CIC-DUX4 model — the question Sim 20 Part B's
  FH-N6.1 turns on.
- Whether the round-cell reversal in Part D is real or an n = 27 artefact. **This is the single named
  move for a second night on this lead.**
- Any causal direction at all. Everything here is perturbation-in-another-lineage plus correlation.

## Red-team pass

- **Disconfirm:** the strongest attack on the surviving *NLRC5* node is that it is an interferon
  bystander. **K-D2 was written for exactly that and did not fire** — the coupling retains ρ ≈ 0.47 after
  partialling a 10-gene IFN signature, while housekeeping sits at 0.081.
- **Alternative:** *NLRC5* could be downstream of class-I rather than upstream. Part C (gain of function)
  is the only directional evidence against this and it is n = 2 vs 3 with an unconfirmed construct.
  **Held as a genuine open weakness, not resolved.**
- **Flip test:** had the prediction been "*HLA-B* is the least *NLRC5*-coupled", the data would reject it
  at p ≈ 10⁻¹⁶⁹. The analysis can clearly separate module members.
- **Steer audit:** the register pre-registered a direction and I ran the experiment it named. **The
  result contradicts it, and the contradiction is the headline rather than a caveat.** The subset that
  partially rescues the original prediction is reported in full and explicitly *not* used to rescue it.

---

*Sim 21, night 6, 2026-12-22. Research simulation only — not medical advice, not a diagnosis.*
