# Sim 14 — Does the EZH2/PRC2 → SLFN11 axis transfer to the round-cell sarcoma family?

**Run 2026-12-20 (night 4).** `.venv/bin/python sims/14-ezh2-slfn11-chromatin-axis/run_ezh2_slfn11.py`
→ `results.json` + five CSVs. Data provenance, hashes and recorded download failures: `MANIFEST.md`.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** Nothing here is an instruction to start, stop or change any
> therapy.

## Why this lead

`simulation-output/leads-register.md` named **EZH2/PRC2 → SLFN11** the best candidate for night 4's
main simulation, on the grounds that it is **the one Era-B mechanism spine that cleared the ADR-0020
verification gate** (Gardner EE et al., *Cancer Cell* 2017;31(2):286–299, **PMID 28196596**, re-verified
live 2026-12-20). The catalog uses it twice over: as V3's epigenetic lever and as the claim that *one
node serves V3 and V4 at once*.

**Every link in that chain was established in small-cell lung cancer.** The patient's tumour is a
small round-cell sarcoma with an unresolved driver. This sim tests the transfer with real data rather
than asserting it.

## Kill criteria — stated before the run

These are copied verbatim from the script's module docstring, which was written before the first
execution and is in the same commit as this file.

| ID | Criterion | Outcome |
|---|---|---|
| **K-A** | **Substrate.** Round-cell median SLFN11 at or below the pan-cancer 25th percentile → the axis has no substrate in this lineage. KILL. | **Does not fire** — but only because of a split the criterion did not anticipate (§1) |
| **K-B** | **Dependency.** PRC2 gene effect in round-cell indistinguishable from pan-cancer *and* no SLFN11-vs-PRC2 relationship → PRC2 is not a live node here. WOUNDS the mechanism. | **FIRES** (§2) |
| **K-C** | **Chromatin.** In a round-cell line that is SLFN11-**low**, no H3K27me3 over the SLFN11 promoter or body → the silencing is PRC2-**independent** and EZH2i would not restore SLFN11. KILL for the PRC2 route. If the available line is SLFN11-**high**, the test is uninformative about repression and must be reported as such, not as a pass. | **UNINFORMATIVE as designed** — and produced an unanticipated positive elsewhere in the panel (§3) |
| **K-D** | **Alkylator (FH-V.1).** No SLFN11 association with any alkylator, while the TOP1/PARP control replicates *and* the alkylator assays have adequate dynamic range → a real negative for this patient. If the assays have no dynamic range, report "not testable", not a negative. | **NOT TESTABLE** — and the reason is informative (§4) |
| *method control* | If SLFN11 → TOP1/PARP sensitivity fails to replicate in GDSC, the pipeline cannot test anything and the output is "method uninformative". | **Replicates strongly** — 5/5 TOP1 and 9/9 PARP drugs significant and in the right direction |

---

## 1 · Substrate — SLFN11 is not absent. It is split down the unresolved driver axis.

DepMap 24Q4, log2(TPM+1), n = 1,673 lines. Pan-cancer q25 = **0.14**, median = **2.44**, q75 = **4.70**.

| Cohort | n | median SLFN11 | pan-cancer percentile |
|---|---|---|---|
| **Ewing sarcoma** | 24 | **6.51** | **97.7** |
| Small-cell lung cancer *(Gardner's own comparator)* | 59 | 4.15 | 65.7 |
| pan-cancer | 1,673 | 2.44 | 50 |
| **CIC-DUX4 sarcoma** | **3** | **0.28** | below q25 |

Per-line CIC-DUX4 values: `TE441T` 0.275, `NCCCDS1X3C1` 0.903, `NCCCDS1X1C1` 0.029 — i.e. **all three
are effectively SLFN11-null**, while Ewing lines sit at the 98th pan-cancer percentile, *above* the
disease the axis was discovered in. Mann-Whitney Ewing vs all non-round-cell lines p = 6.8 × 10⁻¹⁰ for
gene effect (§2) and the expression split is the largest single contrast in the sim.

**This is the night's most consequential observation and it was not what the lead was looking for.**
`CASE-BASELINE.md` §3 puts **D1 (cryptic CIC-DUX4) at 0.311 and D4 (phenocopy) at 0.306, tied with
overlapping CIs** (Sim 13). The SLFN11 spine's applicability therefore **flips on precisely the
variable the case cannot resolve**:

- **If D1 (CIC-DUX4-like):** SLFN11 is off → there is something to de-repress, and the chemo-sensitivity
  argument runs through restoring it.
- **If D4 (Ewing-like phenocopy):** SLFN11 is already at the ceiling → **there is nothing for an EZH2
  inhibitor to de-repress at this locus**, and the §4 argument loses its stated mechanism even though
  its conclusion (this tumour is chemo-sensitive) is unaffected.

A **corroborating cross-check, not a result**: CRISPR knockout of *SLFN11* gives round-cell lines a
small **fitness gain** (mean gene effect **+0.170** vs **−0.024** pan-cancer, MWU **p = 6.8 × 10⁻¹⁰**,
n = 27). A pro-apoptotic gene whose loss helps is a gene that is functionally **on** — independent
evidence that Ewing-line SLFN11 is not merely transcribed but active.

⚠ **n = 3.** Three cell lines is a direction, not a rate. **Do not quote "CIC-DUX4 sarcomas are
SLFN11-negative" as a frequency**, and note that two of the three (`NCCCDS1X1C1`, `NCCCDS1X3C1`) are
from the same institutional series and may not be independent.

## 2 · Dependency — K-B fires. PRC2 is not a live node in this lineage.

Chronos gene effect, 27 round-cell lines vs 1,076 others.

| Gene | round-cell mean | pan mean | Δ | MWU p | fraction of round-cell lines dependent (< −0.5) |
|---|---|---|---|---|---|
| **EZH2** | **+0.010** | −0.088 | +0.098 | 0.057 | **0 / 27** |
| EED | −0.168 | −0.189 | +0.021 | 0.798 | 5 / 27 |
| SUZ12 | −0.418 | −0.485 | +0.067 | 0.262 | 10 / 27 |
| EZH1 | −0.104 | −0.136 | +0.032 | 0.057 | 0 / 27 |
| RNF2 (PRC1) | −0.094 | −0.042 | −0.052 | 0.025 | 0 / 27 |
| BMI1 (PRC1) | +0.204 | +0.106 | +0.098 | 0.0016 | 0 / 27 |
| RBBP4 | −1.304 | −1.183 | −0.121 | 0.049 | 27 / 27 — **pan-essential, uninformative** |

**No round-cell line is EZH2-dependent for viability**, and EZH2 gene effect is if anything *less*
negative than pan-cancer. Across all 1,103 lines with both measurements, PRC2 dependency and SLFN11
expression are unrelated: Spearman ρ = **+0.041** (EZH2, p = 0.18), **+0.046** (EED, p = 0.13),
**+0.015** (SUZ12, p = 0.61).

**What this does and does not show.** It does **not** show that EZH2 inhibition has no transcriptional
effect in these cells — a viability screen and a differentiation effect are different questions, and
this is the honest limit of a Chronos read. It **does** remove the simplest version of the catalog's
claim: there is no PRC2 *dependency* to exploit in the round-cell family, so an EZH2i rationale here
has to be a de-repression rationale, which §3 then tests directly.

## 3 · Chromatin — K-C is uninformative by construction, and the panel returned something else

**A673 is the only round-cell sarcoma line in ENCODE with H3K27me3** (SK-N-MC has H3K4me3 and H3K27ac
only — recorded failure, `data/encode_failures.json`). A673's own SLFN11 is **6.37 log2(TPM+1), 96.6th
pan-cancer percentile** — i.e. the one line with the needed assay is on the **wrong side** of the split
in §1. **K-C is therefore uninformative and is reported as uninformative, not as a pass.**

At *SLFN11* in A673 (promoter = TSS ± 2 kb, replicated peaks):

| Mark | promoter peaks | promoter coverage | max signal |
|---|---|---|---|
| H3K4me3 | 1 | **0.865** | 49.7 |
| H3K27ac | 1 | **0.663** | 35.2 |
| **H3K27me3** | **0** | **0.000** | — |

So in Ewing-like chromatin *SLFN11* is a **fully active, PRC2-free locus** — consistent with §1 and
with the fitness result, and consistent with there being nothing to de-repress on that branch.

### The unanticipated positive: H3K27me3 selectively marks *HLA-B*, and *TAP1* and *ULBP1* are bivalent

The same panel carried the V3 → V4 bridge genes, and they are the ones that moved.

| Gene | H3K27me3 prom / body | H3K4me3 prom | H3K27ac prom | A673 expression (pan pct) | Read |
|---|---|---|---|---|---|
| **HLA-B** | **0.588 / 0.652** (sig 9.31) | **0.000** | **0.000** | 6.90 (**35.6**) | **PRC2-marked, active marks absent** |
| HLA-A | 0.000 / 0.000 | 0.377 | 0.326 | 9.14 (66.2) | active |
| HLA-C | 0.000 / 0.000 | 0.523 | 0.200 | 8.08 (58.9) | active |
| **TAP1** | **0.538** (sig 3.61) | 0.730 | 0.287 | 4.70 (39.5) | **bivalent**, weak H3K27me3 |
| **ULBP1** | **0.432** (sig 7.78) | 0.605 | 0.246 | 1.74 (69.5) | **bivalent** |
| B2M · TAP2 · NLRC5 · MICA · MICB | 0.000 | 0.39–0.73 | 0.26–0.65 | mid | active |

**Stated precisely, because the temptation is to overstate it:** HLA-B is **not silent** at 6.90
log2(TPM+1). What the data show is that **H3K27me3 lands selectively on the lowest-expressed of the
three classical class-I genes, and only on that one**, while the active marks that cover HLA-A and
HLA-C are absent from it. This is an **allele-selective, relative** epigenetic configuration, not an
on/off silencing. It is nevertheless **the first direct chromatin evidence in this repository** for the
catalog's "epigenetic MHC-I priming" bridge (`v3-summary-v3.md`'s `MHC-I Upregulation Candidates` →
`immune-watchdog-expansion.md`), which until now rested on transfer from other tumour types.

**Internal controls, including the two that failed.**

- **Pass:** HOXA9 (H3K27me3 0.931, expression 31.7th pct), MYT1 (0.759, 45.8th), GATA4 (0.580, 27.9th),
  HHIP (0.584) — classical PRC2 targets, marked and low. GAPDH, ACTB, CCND1, EZH2 — H3K4me3/H3K27ac
  positive, H3K27me3 zero.
- **Correctly negative:** HOXD10 was pre-listed as a PRC2 control and is **wrong for this lineage** —
  in A673 it is strongly active (H3K4me3 1.000, H3K27ac 0.951) and expressed at the 99.5th percentile.
  Chromatin and expression agree, so this is the panel validating itself rather than an error, but it
  is a reminder that pan-tissue "PRC2 control" lists do not transfer to a fusion-driven sarcoma.
- **Control failure 1 — CDKN2A: zero peaks for all three marks**, expression 0.40 (23rd pct). A673 is a
  known CDKN2A-deleted line; absence of signal over a deleted locus is the expected result and is a
  *positive* method validation.
- **Control failure 2 — CD99: zero peaks for all three marks** despite expression at the **99.9th
  percentile**. CD99 lies in pseudoautosomal region PAR1 (chrX/chrY), where multi-mapping and blacklist
  filtering remove signal. **Every negative call in a PAR region in this panel is uninterpretable** —
  this is a real limitation of the method, recorded rather than hidden.

## 4 · Function — K-D is "not testable", and the reason is the finding

GDSC 1+2, 425,826 measurements, 717 lines, drugs with n ≥ 100. Negative ρ = SLFN11-high lines are more
sensitive. BH-adjusted q over all 1,000+ drug-dataset pairs.

**Method control replicates emphatically** — this is the most-reproduced SLFN11 result in the
literature and the pipeline recovers it:

| Class | drugs | median ρ (SLFN11 vs ln IC50) | significant & negative at q < 0.05 |
|---|---|---|---|
| **TOP1** | 5 | **−0.448** | **5 / 5** |
| **PARP** | 9 | **−0.230** | **9 / 9** |
| platinum / crosslinker | 4 | −0.285 | 4 / 4 |
| TOP2 / anthracycline | 2 | −0.230 | 2 / 2 |
| antimetabolite | 8 | −0.164 | 8 / 8 |
| antimitotic | 8 | −0.114 | 5 / 8 |

Strongest single associations: topotecan ρ = −0.511 (q = 1.0 × 10⁻³⁵), camptothecin −0.485
(q = 7.2 × 10⁻⁴¹), talazoparib −0.405 (q = 2.5 × 10⁻²⁷).

### The alkylator question (FH-V.1) — and why GDSC cannot answer it

The sharpest standing objection to the §4 spine *for this patient* is that **every cited
SLFN11→sensitivity result is on the TOP1/PARP/platinum axis and none is on an alkylator**, while
alkylators (cyclophosphamide, ifosfamide) are what actually worked here.

| Drug | class | n | ρ vs ln IC50 | q | ρ vs **AUC** | p(AUC) | median AUC | **fraction of lines whose IC50 is above the top tested concentration** |
|---|---|---|---|---|---|---|---|---|
| Temozolomide (GDSC1) | direct-acting | 657 | −0.281 | 6.0 × 10⁻¹² | −0.104 | 0.007 | 0.978 | **0.985** |
| Temozolomide (GDSC2) | direct-acting | 711 | −0.232 | 8.4 × 10⁻⁹ | −0.145 | 1.0 × 10⁻⁴ | 0.980 | **0.968** |
| Cyclophosphamide (GDSC2) | **hepatic prodrug** | 705 | −0.159 | 1.7 × 10⁻⁴ | **+0.071** | 0.059 | 0.979 | **1.000** |
| Dacarbazine (GDSC2) | **hepatic prodrug** | 552 | −0.044 | 0.351 | **+0.189** | 7.6 × 10⁻⁶ | 0.972 | **0.996** |

**Read the last column before the ρ column.** In every one of these assays **97–100 % of cell lines
never reach their IC50 inside the tested concentration range** (top dose 10–30 µM) and the median AUC
is **≥ 0.97**, i.e. essentially no killing. The reported IC50s are extrapolations beyond the data.

**The decisive internal control is cyclophosphamide.** It is a prodrug that requires hepatic CYP2B6 /
CYP3A4 activation and **cannot kill cells in a plate**; 100 % of its IC50s are extrapolated; and it
*still* returns a "significant" SLFN11 association at q = 1.7 × 10⁻⁴ — **with the opposite sign on
AUC.** Dacarbazine does the same, more starkly (ln IC50 −0.044, AUC **+0.189**). **That calibrates
exactly how much the temozolomide result is worth: the alkylator ρ values in this table are artefacts
of curve fitting, not pharmacology.** A pre-registered decision rule that had let statistical
significance outrank assay adequacy would have reported "the alkylator axis is confirmed" tonight. It
does not; the rule puts adequacy first, and the honest verdict is:

> **K-D: NOT TESTABLE in this data.** No alkylator in GDSC has adequate dynamic range. **FH-V.1 stays
> open** — and it now has a *reason* rather than a gap: public cell-line pharmacology cannot address
> the SLFN11-alkylator question for the drugs that matter here, because two of the three alkylators
> screened are hepatically activated prodrugs, all three are tested below their active range, and
> **ifosfamide is not in GDSC at all.**

The named route out is **PRISM Repurposing**, which contains melphalan, bendamustine and carmustine —
direct-acting alkylators. **It could not be downloaded tonight**: `depmap.org/portal/api/*` serves a
JS bot-verification interstitial and the dataset is not on the public figshare API (`MANIFEST.md` §4).

**Round-cell lines alone are not a test of anything here** and are reported only so nobody re-derives
them: 12–13 lines per drug, no alkylator among them, and the one "significant" hit (docetaxel
ρ = −0.727, p = 0.007, n = 12) is one small sample among seven. `gdsc_slfn11_roundcell_only.csv`.

## 5 · Driver contingency — and the alternative explanation, tested rather than asserted

CIC-DUX4 (n = 3) vs Ewing (n = 24) medians, log2(TPM+1). **p values are underpowered by construction;
read the medians.**

| Gene | CIC-DUX4 | Ewing | Δ | Note |
|---|---|---|---|---|
| **SLFN11** | 0.28 | 6.51 | **−6.24** | the split |
| SLFN5 | 2.07 | 1.36 | +0.70 | unchanged |
| **SLFN12** | **4.49** | 0.34 | **+4.15** | **higher in CIC-DUX4** |
| STAT1 / STAT2 / IRF1 / IRF9 / ISG15 / MX1 | — | — | −0.33 … +0.99 | **flat** |
| HLA-A | 2.76 | 7.81 | −5.05 | |
| B2M | 8.58 | 10.60 | −2.02 | |

**Red-team alternative, pre-named and rejected.** SLFN11 is an interferon-stimulated gene, so a global
difference in interferon tone would explain the split without any chromatin mechanism. It does not:
the IFN panel is flat (median Δ ≈ 0) while SLFN11 falls 6.2 log2 units. **And the SLFN cluster is not
silenced as a block** — SLFN12, 60 kb away, is *higher* in the CIC-DUX4 lines. Whatever silences
SLFN11 in these lines is **gene-specific and not an interferon-tone artefact**, which is the
configuration a PRC2 or DNA-methylation mechanism would produce — *and which this sim cannot
distinguish between*, because no CIC-DUX4 line has chromatin data.

**A correction to how the repo frames MHC-I in this family.** Against the pan-cancer medians, **both
branches are MHC-I-reduced, with severity graded by driver** — Ewing: HLA-A 7.81 / HLA-B 4.55 /
HLA-C 4.82 / TAP1 3.45 against pan-cancer 8.57 / 7.80 / 7.76 / 5.01; CIC-DUX4 lower still at
2.76 / 2.78 / 0.30 / 2.51. It would be wrong to read §1 as "Ewing-like means MHC-I-high". **V4's
missing-self framing is supported across the whole family and is more, not less, apt on the
CIC-DUX4 branch.**

---

## What this changes in the catalog

1. **The §4 "one epigenetic node serves V3 + V4" argument survives, but not by the stated mechanism.**
   Its SLFN11 leg is **driver-contingent** and, on the Ewing-like branch, **absent** — SLFN11 is already
   at the 98th percentile with open chromatin and no PRC2 mark. Its MHC-I leg gains **direct chromatin
   support for the first time**, at HLA-B specifically, which is not the gene the catalog names.
2. **Mark the SLFN11 spine `fusion-contingent` (golden rule 9).** The repo currently treats it as
   fusion-agnostic. On this data it is not.
3. **K-B fires:** drop any claim that PRC2 is a *dependency* node in round-cell sarcoma. 0/27 lines.
4. **FH-V.1 is not closed and is not refuted** — it is **not testable in GDSC**, for a specific and
   reportable reason. Any future "no alkylator association" claim built on GDSC should be rejected on
   the cyclophosphamide control alone.

## What I could not establish

- **Whether SLFN11 is PRC2-repressed in CIC-DUX4 cells** — the only question that would settle the
  lead. No CIC-DUX4 line has H3K27me3 (or any) histone ChIP-seq in ENCODE. The alternative mechanism
  (promoter DNA methylation) was equally untestable: DepMap 24Q4 Public carries no methylation matrix.
- **Whether EZH2 inhibition raises SLFN11 in any round-cell line.** That needs perturbation expression
  data (LINCS/GEO EZH2i series), which was not attempted tonight.
- **Whether SLFN11 predicts sensitivity to a direct-acting alkylator** (§4) — blocked on PRISM access.
- **Anything about this patient's tumour.** Every number here is from cell lines and normal references.
  Cell lines are not the patient, 24Q4 is not the newest DepMap release available to the world, and
  transcript level is not protein level.
- **Protein-level MHC-I.** All expression here is transcript; surface class-I is post-transcriptionally
  regulated, which is exactly where the catalog's B2M/TAP axis would act.

## Confidence

Calibrated per claim, basis named. **Confidence that the computation is right ≠ confidence in the
biology** — see `leads-register.md`.

| Claim | Confidence | Basis |
|---|---|---|
| Ewing lines are SLFN11-high; A673's SLFN11 locus carries H3K4me3/H3K27ac and no H3K27me3 | **0.90** | two independent datasets agreeing (DepMap expression, ENCODE peaks) plus a third orthogonal signal (CRISPR fitness gain, p = 6.8 × 10⁻¹⁰); controls behave |
| PRC2 is not a viability dependency in round-cell lines | **0.85** | 0/27 lines, consistent across EZH2/EED/EZH1; limited to what a Chronos screen can see |
| CIC-DUX4 lines are SLFN11-null | **0.45** | direction is unambiguous in all three lines and survives the IFN-tone alternative, but **n = 3** and two may share provenance |
| H3K27me3 selectively marks HLA-B in A673 | **0.60** | one line, one experiment, replicated peaks; corroborated by HLA-B being that line's lowest class-I transcript, but a single biosample cannot carry more |
| The GDSC alkylator associations are extrapolation artefacts | **0.92** | the cyclophosphamide control is decisive — a prodrug that cannot act in vitro returns q = 1.7 × 10⁻⁴ with an opposite-signed AUC correlation |
| The SLFN11 spine is driver-contingent | **0.55** | follows from §1 and §5, inherits the n = 3 weakness; the *direction* is better supported than the magnitude |

**Grounding:** `grounding.tsv` — `v3-epigenetic` team (oncology / pharma / protein detectors),
**48/48 entities recognized, no merged spans** (entities joined with `". "` per the night-1 gotcha).
Grounding confirms the names are biomedical terms; it is not fact-checking and not evidence tiering.

**Evidence tier of the sim's own output:** `Preclinical-Cell` for the cell-line measurements,
`Mechanistic` for the chromatin configuration, `Theoretical` for the driver-contingency inference.
No claim here is `Clinical-Trial` or `Established`.
