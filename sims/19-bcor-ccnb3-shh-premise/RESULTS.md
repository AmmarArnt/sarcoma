# Sim 19 — `L-FH-BCOR2` unstalled: the BCOR::CCNB3 data exists, and it kills the vismodegib node

**Run 2026-12-21 (night 5).** Script `run_bcor_ccnb3.py`; provenance in `MANIFEST.md`; kill criteria
**K-BC1 … K-BC3** are in the script docstring, fixed before first execution.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** BCOR::CCNB3 is a **different entity** from this patient's tumour; it is
> in scope only because D4 "phenocopy" includes BCOR-altered biology.

---

## 0. One-paragraph answer

**Night 4 was wrong about availability and right about the biology.** It logged `L-FH-BCOR2` as *STALLED*
on the grounds that "a BCOR::CCNB3 fusion is not represented in [any public genotype matrix] at all". A GEO
sweep this night found **GSE34800: ten BCOR-CCNB3 and four EWS-FLI1 frozen primary tumour biopsies,
fusion-annotated**, deposited in 2012 — so the stall was a **search failure, not a data absence**, and it is
lifted here. With the right samples the *premise* can be tested directly instead of through night 4's
PTCH1 proxy, and the answer is a clean split: **SHH-pathway transcripts are genuinely elevated in
BCOR::CCNB3 tumours — *PTCH1* +3.65, *GLI2* +3.16, *GLI3* +3.51 log2, all with complete separation — but
the pattern is not that of ligand-driven SHH signalling and is indistinguishable from generic Polycomb
de-repression.** *GLI1*, the most specific canonical output, is **not** significant (+1.53, p = 0.11); the
**ligands and *SMO* — the only nodes vismodegib acts on — are flat** (*SHH* +0.26, *IHH* −0.01, *DHH* −0.01,
*SMO* +0.36, none significant); and **8 of 24 Polycomb targets with nothing to do with SHH rise just as
hard** (*LHX2* +7.15, *DLX1* +7.74, *HOXA10* +6.88, *GATA6* +6.21), with effect sizes statistically
indistinguishable from the SHH set (p = 0.60). Since **BCOR is a core component of non-canonical PRC1.1**,
and *GLI2*, *GLI3* and *PTCH1* are themselves Polycomb-target transcription factors, the parsimonious
reading is that breaking BCOR de-represses its target genes — among which the GLI factors happen to sit —
**without activating the pathway at the receptor**. **`L-FH-BCOR2` therefore moves STALLED → KILLED on the
vismodegib/SMO node specifically**, which is where night 3 had already heavily discounted it. What replaces
it is better: a real, large, directly-measured **PRC1.1 de-repression signature** in this entity.

---

## 1. K-BC1 — entity control, evaluated first

The arrays must separate the two entities on their own established markers before anything else is read.
They do, decisively:

| Marker | BCOR-CCNB3 (n=10) | EWS-FLI1 (n=4) | Δ median | Cliff's δ |
|---|---|---|---|---|
| ***CCNB3*** | 12.04 | 2.26 | **+9.78** | **+1.00** |
| *BCOR* | 11.31 | 7.17 | +4.14 | **+1.00** |
| ***NKX2-2*** | 2.48 | 11.73 | **−9.25** | **−1.00** |
| *NR0B1* | 2.45 | 9.03 | −6.58 | **−1.00** |
| *NFATC2* | 7.37 | 3.06 | +4.31 | +1.00 |

*CCNB3* high in the fusion group and *NKX2-2*/*NR0B1* high in the EWS-FLI1 group are exactly the
established entity markers. **K-BC1 passes.** (*FLI1* itself is flat, as expected — the fusion changes
*where* FLI1's DNA-binding domain acts, not total *FLI1* transcript.)

---

## 2. K-BC2 / K-BC3 — SHH output in the entity that actually carries the fusion

**K-BC3 does not fire** — the SHH genes are not all at the array floor (2nd-percentile floor = 2.15), so
the comparison carries information. **K-BC2 does not fire either, as literally written**: at least one
canonical SHH-output gene is significantly elevated.

| Gene | BCOR-CCNB3 | EWS-FLI1 | Δ | Cliff's δ | p |
|---|---|---|---|---|---|
| ***PTCH1*** | 12.22 | 8.57 | **+3.65** | **+1.00** | 0.0020 |
| *GLI2* | 8.45 | 5.29 | +3.16 | **+1.00** | 0.0020 |
| *GLI3* | 8.53 | 5.02 | +3.51 | **+1.00** | 0.0020 |
| ***GLI1*** | 6.06 | 4.53 | +1.53 | +0.60 | **0.1059 — ns** |
| *HHIP* | 5.57 | 3.34 | +2.23 | +0.45 | 0.2398 — ns |
| *BOC* | 8.30 | 6.10 | +2.20 | +0.70 | 0.0539 |
| *GAS1* | 9.83 | 13.11 | **−3.28** | **−1.00** | 0.0020 |
| *SHH* / *IHH* / *DHH* / *SMO* | — | — | **+0.26 / −0.01 / −0.01 / +0.36** | — | all ns |

**But "K-BC2 did not fire" is the least interesting true statement available about this table**, and §3 is
why. Three features of it are wrong for ligand-driven SHH activation: *GLI1* — the pathway's most specific
transcriptional output — is not significant; the ligands and *SMO* are flat; and *GAS1*, a hedgehog
co-receptor, moves **down** with complete separation.

---

## 3. The competing explanation, and it wins

**BCOR is a core subunit of non-canonical PRC1.1.** *GLI2*, *GLI3* and *PTCH1* are themselves classic
Polycomb-target transcription factors. So "SHH output is up" and "Polycomb targets are up because BCOR is
broken" **predict the same three elevations**. They were separated on a panel of 24 canonical PRC targets
with no relationship to hedgehog signalling:

| | up > 1 log2 at p < 0.05 | median Δ |
|---|---|---|
| **Non-SHH Polycomb targets** | **8 / 24** — *HOXA10* (+6.88), *HOXA11* (+4.37), *CDKN1C* (+2.59), *GATA6* (+6.21), *LHX2* (+7.15), *EN2* (+4.46), *MSX1* (+2.36), *DLX1* (+7.74) | +0.81 |
| **Canonical SHH output** | **1 / 4** — *PTCH1* only | +1.88 |

**Effect sizes are statistically indistinguishable (Mann–Whitney p = 0.60)**, and the largest effects in the
whole experiment belong to the *non*-SHH Polycomb genes, not the SHH ones. Several reach complete
separation (δ = +1.00) on genes — *LHX2*, *GATA6*, *HOXA10*, *EN2* — that no hedgehog model predicts.

**The therapeutic consequence is the point.** Night 3's node was specifically *"BCOR loss → SHH activation →
**SMO inhibition (vismodegib)**"*. **Vismodegib acts at SMO, upstream of GLI.** A *GLI2*/*GLI3*/*PTCH1*
elevation driven by loss of Polycomb repression at those loci is **downstream and SMO-independent** —
nothing for an SMO inhibitor to bind. Combined with flat ligands and flat *SMO*, there is no evidence of
the receptor-level activation the drug requires.

**Verdict: `L-FH-BCOR2` STALLED → `KILLED` on the vismodegib/SMO node.** Night 3 discounted it on a PTCH1
confound and was right; night 4 could not test it and said so; tonight names the actual mechanism. The
**BCOR → PRC1.1-target de-repression signature itself is real, large and directly measured**, and is a
better lead than the one it replaces — but it is a *different* lead and it is not about vismodegib.

### What this does NOT establish

Elevated transcript is not pathway flux; no GLI reporter, no protein, no drug response is measured here.
*PTCH1* being up is formally consistent with both models — PRC1.1 de-repression **and** SHH feedback — and
nothing here excludes a *contribution* from genuine signalling. What is excluded is the claim that the SHH
elevation is **specific**, and specificity is what the vismodegib rationale needed.

---

## 4. Secondary, pre-registered as secondary — class-I in primary tumours of both entities

### 4a. The CIC-DUX4 branch is MHC-I-low in primary human tumours, not just in cell lines

GSE60740, **14 CIC-DUX4 primary tumour biopsies vs 7 EWSR1-NFATc2** (within-series comparison only):

| | CIC-DUX4 | EWSR1-NFATc2 | Δ | p |
|---|---|---|---|---|
| *HLA-A* | 10.75 | 13.57 | **−2.82** | < 0.0001 |
| *HLA-B* | 10.33 | 12.85 | **−2.53** | < 0.0001 |
| *HLA-C* | 10.40 | 13.08 | **−2.68** | < 0.0001 |
| *B2M* | 13.26 | 14.43 | −1.17 | < 0.0001 |
| *TAP1* | 5.68 | 8.30 | −2.61 | < 0.0001 |
| *NLRC5* | 3.67 | 5.63 | −1.96 | 0.0005 |
| *PSMB9* | 2.26 | 6.77 | **−4.51** | < 0.0001 |
| *HLA-E* | 9.46 | 10.45 | −0.99 | 0.0042 |

**This is the second dataset the register asked for.** Night 4 logged, as a candidate not yet a row:
*"both round-cell branches are MHC-I-reduced relative to pan-cancer, graded by driver … worth a row once a
second dataset confirms it; n = 3 CIC-DUX4 lines is not enough."* **Fourteen primary human tumours now
confirm it on the D1 branch**, across the whole presentation module including the *NLRC5* transactivator —
and in primary tissue rather than culture, which is the more relevant layer and the one not subject to the
CD44-high persister bias. That strengthens **V4's missing-self framing on the branch where this case's
posterior is highest-or-joint-highest**.

### 4b. But it also contradicts tonight's other sim on the allele-selectivity half

Sim 17 (run the same night) found *HLA-B* selectively PRC2-marked and selectively lowest in Ewing **cell
lines**. In **primary tumours that does not hold**:

| Cohort | *HLA-A* lowest | *HLA-B* lowest | *HLA-C* lowest |
|---|---|---|---|
| CIC-DUX4 primary (n=14) | 1 | 5 | **8** |
| BCOR-CCNB3 primary (n=10) | 0 | **5** | **5** |

***HLA-C* is at least as often the lowest classical class-I transcript as *HLA-B* in primary tumours of both
entities.** Sim 17 had already down-rated "HLA-B is the lowest class-I gene in round-cell lines as a rule"
to **0.35** on DepMap evidence; this pushes it lower. **The two sims from the same night disagree on this
sub-claim, and the primary-tumour data should win.** What survives of Sim 17 is the *chromatin* finding
(allele-selective H3K27me3 at *HLA-B*, replicated in two assays) and its *functional* consequence
(tazemetostat raises *HLA-B* most) — both of which can be true while "*HLA-B* is the selectively low
transcript" is a cell-line phenomenon. Recorded here rather than left for a later session to notice.

Note also that in **BCOR-CCNB3** tumours class-I is **lower** than in EWS-FLI1 (*HLA-A* −1.16, *HLA-B* −1.13,
*HLA-C* −0.99, *TAP1* −2.15, *PSMB9* −1.97) — i.e. breaking PRC1.1 de-represses its own targets massively
(§3) **without** raising class-I. That is a coherent and useful dissociation: **class-I tracks with PRC2
(H3K27me3), not with PRC1.1/BCOR.** Two Polycomb complexes, two target sets.

### 4c. S2 — is class-I fusion-regulated on the D1 branch? Direction only

IB120 (CIC-DUX4) + CIC-DUX4 shRNA (n=4) vs empty vector (n=2) — **n is far too small for a result, and this
is reported as a direction**:

*NLRC5* **+2.61**, *TAP1* **+1.62**, *B2M* +0.52, *HLA-A* +0.56 — but *HLA-B* **+0.04** and *HLA-C* +0.06,
i.e. flat.

**The convergence is what makes this worth recording:** two completely unrelated perturbations in two
different systems — tazemetostat in Ewing lines (Sim 17) and CIC-DUX4 knockdown in a CIC-DUX4 line (here) —
both move ***NLRC5* and *TAP1* as a module**. *NLRC5* is the class-I transactivator and is the single most
suppressed presentation node in both this cohort and Sim 17's DepMap panel (10.3rd pan-cancer percentile).
**`NLRC5` is now the node both of tonight's V3/V4 threads point at**, and nothing in the repo has examined
it. That is the clearest new candidate lead of the night.

---

## 5. What I could not establish

- **No pathway flux, protein, or drug-response data.** Everything above is microarray transcript.
- **n = 4 in the EWS-FLI1 comparator**, and n = 2 empty-vector samples in S2. With n = 10 vs 4 the minimum
  attainable Mann–Whitney p is **0.002**, which is also what every complete separation returns — so
  "p = 0.0020" means "complete separation", not a precise probability. **No multiple-testing correction
  was applied** across ~64 tests; see `MANIFEST.md`. The conclusions rest on effect size and separation.
- **Microarray, two non-comparable platforms.** No number is compared across GSE34800 and GSE60740.
- **Whether the PRC1.1 signature is therapeutically actionable** — not asked, not answered. There is no
  BCOR-restoring agent, and PRC1.1 is not PRC2, so Sim 17's EZH2i result does **not** transfer to it.
- **Nothing about this patient.** BCOR::CCNB3 is a different entity; CIC-DUX4 primary tumours are the
  closest tissue in this run to the D1 hypothesis and are still not this tumour.

---

## 6. Calibrated confidence

| Claim | Prior | **Night 5** | Basis |
|---|---|---|---|
| `L-FH-BCOR2` — BCOR loss → SHH → **SMO inhibition (vismodegib)** is a rational node | no confidence assignable (STALLED, n4) | **0.08 — KILLED** | ligands and *SMO* flat; *GLI1* ns; 8/24 unrelated Polycomb targets rise as hard, effect sizes indistinguishable (p = 0.60); vismodegib acts upstream of the only nodes that moved |
| BCOR::CCNB3 tumours carry a broad **PRC1.1-target de-repression** signature | — | **0.85** | 8/24 canonical PRC targets up > 1 log2, several at complete separation, in the entity that carries the fusion |
| **The CIC-DUX4 branch is MHC-I-low** across the whole presentation module | implied, cell lines only | **0.85** | 14 primary human tumours, every presentation gene down at p < 0.005, independent of DepMap and of culture |
| ***HLA-B* is the selectively lowest class-I transcript** in round-cell tumours | 0.35 (Sim 17, same night) | **0.20** | *HLA-C* lowest in 8/14 CIC-DUX4 and 5/10 BCOR-CCNB3 primary tumours |
| ***NLRC5* is a shared suppressed node** on both V3 and V4 threads | — | **0.55** | converges from two unrelated perturbations, but S2 is n = 4 vs 2 and is a direction only |

Evidence tier: **`Preclinical-Cell`** for the knockdown arm; **`Mechanistic`** for the primary-tumour
cohort comparisons (real human tumour expression, fusion-annotated, but observational and small).

---

## 7. Correction to the night-4 record

`sims/16-bcor-ptch1-shh/RESULTS.md` and the `L-FH-BCOR2` register row state that BCOR::CCNB3-fusion
expression data is not available in this repo's reach. **That is now known to be wrong** — GSE34800 has
been public since 2012. The night-4 *method* finding stands entirely (no PTCH1-genotype dataset provides a
working SHH positive control), and night 4's own files are **not retro-edited**; this section is the dated
correction, and the register row carries the pointer. **The lesson for the lane: "no public dataset
contains X" is a claim about a search, and it needs the search recorded before it is believed.** Night 4
searched genotype matrices (cBioPortal, DepMap); it did not search GEO.

---

*Sim 19, night 5 of the nightly research lane, 2026-12-21. Research simulation only — not medical advice.*
