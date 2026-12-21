# Sim 17 — `L-V34-HLAB`, night 2: is *HLA-B* actually held down by PRC2, and does releasing it work?

**Run 2026-12-21 (night 5).** Script `run_hlab_ezh2i.py`; data provenance in `MANIFEST.md`;
kill criteria **K-H1 … K-H5** are in the script docstring and were fixed **before first execution**.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** Nothing here is a reason to start, stop or change any therapy.

---

## 0. One-paragraph answer

**The lead survived its second night and got stronger, but it is no longer the lead it was.** Night 4's
observation — H3K27me3 selectively over *HLA-B* in ENCODE A673 — **reproduces in an orthogonal assay from a
different lab** (CUT&RUN, GSE291134: promoter 0.672 / body 0.672, H3K4me3 0.046, H3K27ac 0.013, while
*HLA-A* carries no H3K27me3 at all). And the **functional consequence predicted by that mark holds**: in two
Ewing lines neither night 4 nor this repo had used before, tazemetostat raises *HLA-B* **+1.15 log2 (RDES,
p = 4.1 × 10⁻⁴)** and **+3.54 log2 (SKES1, p = 0.029)**, more than *HLA-A* (+0.16 ns / +0.47 ns) and more
than *HLA-C*. The drug-action control passed first, so this is an evaluable result rather than a hopeful one.
**But three things cut against the narrow framing.** (1) It is not HLA-B *alone*: *HLA-C* also rises
substantially, and the whole peptide-loading module (*TAP1*, *TAP2*, *PSMB8/9*, *NLRC5*) rises as much as
*HLA-B* does — **while carrying no H3K27me3 themselves**, so that part is indirect. (2) Low-baseline genes
rise more in general here (slope −0.145, r = −0.57, p = 8.5 × 10⁻⁶); *HLA-B* sits **above** that trend in both
lines but only decisively in SKES1 (residual z = +2.54) and marginally in RDES (+0.95). (3) In a **second
round-cell line**, SK-N-MC, *HLA-B* is the least-active class-I gene but **retains partial H3K4me3 (0.163)**,
so the clean binary "silenced locus" state did **not** reproduce. The honest headline is therefore
**"PRC2 restrains an MHC-I presentation program in Ewing lines, within which *HLA-B* is the most repressed
and most releasable member"** — a broader and better-supported claim than the allele-specific one, and a
weaker one than "HLA-B is uniquely silenced."

---

## 1. Why this counts as a second independent night

`leads-register.md` named the required move: *"a different data layer — primary-tumour H3K27me3 or an
EZH2i-treatment expression series showing HLA-B rising, rather than a second cell-line ChIP track."*
That is the move that was made.

| Axis | Night 4 (Sim 14) | Night 5 (Sim 17) | Differs? |
|---|---|---|---|
| **Data** | ENCODE A673 replicated peaks | GSE285015 (RDES, SKES1) + GSE291134 (CUT&RUN) | **yes** — three accessions not previously used |
| **Method** | ChIP-seq peak calls | perturbation RNA-seq; CUT&RUN/MACS2 | **yes** |
| **Assumption** | mark ⇒ repression, assumed | mark ⇒ **releasable** repression, tested | **yes** |
| **Direction** | observation (control panel) | **falsifiable functional prediction** | **yes** |

**The one axis that did NOT change, stated plainly: the cell line in Part B is A673 again.** ENCODE has no
H3K27me3 for any other round-cell line (night 4's finding, re-confirmed), and every candidate replacement
(`GSE176400` — 18 Ewing lines with histone marks — plus `GSE61953`, `GSE61944`, `GSE176339`, `GSE267223`)
deposits **bigWig only**, which this venv cannot read. Part B is therefore an independent *assay and lab* on
the *same biological sample*. Part A is independent on everything, including the cells.

---

## 2. Results against each pre-registered kill criterion

| Criterion | Verdict | The number that decides it |
|---|---|---|
| **K-H2 — drug-action control** (evaluated **first**, per the night-4 branch-order lesson) | **PASSES — K-H1 is evaluable** | 8 of 14 canonical PRC2 targets up > 0.5 log2 in **both** lines; median log2FC of PRC2 targets **+1.06 (RDES)** / **+0.68 (SKES1)** vs housekeeping **−0.27 / +0.00** |
| **K-H1 — allele-selectivity** | **does NOT fire** | log2FC(*HLA-B*) − max(log2FC *HLA-A*, *HLA-C*) = **+0.44 (RDES)**, **+1.01 (SKES1)**. Positive in both lines and in all three treatment arms |
| **K-H3 — orthogonal-assay replication** | **does NOT fire** | H3K27me3 **is** over *HLA-B* in independent-lab CUT&RUN (0.672 / 0.672) while *HOXA9* positive control reads 1.000 / 0.836 and *ACTB*/*GAPDH*/*B2M* read 0.000 |
| **K-H4 — locus-level artefact** | **does NOT fire** | the three classical class-I genes are **not** equal: *HLA-B* 0.672 body, *HLA-A* **0.000**, *HLA-C* **0.000** (promoter 0.086). Allele-selective, not MHC-region-wide |
| **K-H5 — pharmacological specificity** | **does not fire; partially wounds** | entinostat alone raises *HLA-B* **+0.37 / +0.83** vs tazemetostat **+1.15 / +3.54**, and the combination is highest (**+1.46 / +4.59**). Predominantly PRC2-driven, with an HDAC component |

**No kill criterion fired.** That is the first time this lane has had a night where the pre-registered
criteria all failed to fire on the main lead, and it should be read with the matching suspicion — §4 is the
red-team pass, and it finds real problems.

---

## 3. The results themselves

### 3a. Part A — tazemetostat in RDES and SKES1 (GSE285015, posted 2026-12-18)

Design read from the deposited column names: **2 Ewing lines × {DMSO, entinostat, tazemetostat,
tazemetostat+entinostat} × 3 replicates**, 252,930 transcripts, 24 samples, library sizes 44–46 M.
Transcript counts summed to gene level over the gene's Ensembl transcript set (live REST, 56/58 symbols
resolved; `DDX58` and `TMEM173` return HTTP 400 as retired symbols and were **skipped, not substituted**).

| | *HLA-A* | *HLA-B* | *HLA-C* |
|---|---|---|---|
| **RDES** baseline CPM | 156.25 | **23.64** | 10.69 |
| **RDES** tazemetostat log2FC | +0.158 (p = 0.095) | **+1.152 (p = 4.1 × 10⁻⁴)** | +0.712 (p = 1.5 × 10⁻⁴) |
| **SKES1** baseline CPM | 50.64 | **1.93** | 4.81 |
| **SKES1** tazemetostat log2FC | +0.465 (p = 0.12) | **+3.542 (p = 0.029)** | +2.534 (p = 0.020) |

Two things worth noticing beyond the kill criterion. First, **the night-4 expression observation replicates
independently**: *HLA-B* is the lowest classical class-I transcript in both lines, 2.7–4.7 log2 below
*HLA-A*, exactly as it was in A673 (35.6th percentile vs 66.2 / 58.9). Second, **SKES1 starts at 1.93 CPM —
effectively off — and reaches 33.1 CPM**, i.e. the locus is not damaged, it is held closed.

### 3b. Part B — orthogonal CUT&RUN in A673 (GSE291134, PMID 41484205)

14 A673/A2.2 peak files, marks assigned from the series' own `sample_metadata.tsv`, not from filenames.
Mean promoter coverage (±2 kb of TSS):

| Gene | H3K27me3 | H3K4me3 | H3K27ac | Reads as |
|---|---|---|---|---|
| ***HLA-B*** | **0.672** | 0.046 | 0.013 | **repressed** |
| *HLA-A* | 0.000 | 0.226 | 0.090 | active |
| *HLA-C* | 0.086 | 0.284 | 0.238 | active |
| *HOXA9* (positive control) | 1.000 | 0.000 | 0.112 | repressed ✔ |
| *ACTB* / *GAPDH* / *B2M* (negative controls) | 0.000 | 0.42 / 0.60 / 0.73 | 0.32 / 0.89 / 0.52 | active ✔ |
| *ULBP1* | **0.514** | 0.112 | 0.096 | repressed |
| *CDKN2A* | 0.000 | 0.000 | 0.000 | **deleted in A673** — see §4d |

This is a direct, orthogonal replication of the night-4 ENCODE call (0.588 / 0.652), from a different lab,
a different assay chemistry and a different peak caller.

### 3c. Part C3 — the test that links the two parts, and the night's strongest single number

**Does A673 chromatin state predict the tazemetostat response of the same gene in two *different* lines?**
Genes were classed from Part B as MARKED (H3K27me3 > 0.2 promoter or body, n = 15), unmarked (≤ 0.05 on
both, n = 34) or intermediate, and their Part A responses compared.

| Line | MARKED median log2FC | unmarked median log2FC | Mann–Whitney, one-sided |
|---|---|---|---|
| **RDES** | **+1.372** (n = 15) | +0.087 (n = 34) | U = 456, **p = 6.8 × 10⁻⁶** |
| **SKES1** | **+1.094** (n = 15) | +0.070 (n = 34) | U = 434, **p = 5.4 × 10⁻⁵** |

*HLA-B* is in the MARKED set and is among its largest responders. *HLA-A*, *B2M*, *TAP2*, *PSMB8*, *NLRC5*,
*SLFN11*, *GPX4*, *CDK4* and all five housekeeping genes are unmarked.

**This was deliberately re-run after a first pass used only a 12-gene panel**, where 3 marked vs 6 unmarked
genes hit the floor of the Mann–Whitney null at p = 0.0119 *before any data was seen* — an underpowered test
dressed as a significant one. The full 49-gene version is the reported result. Recording this because the
first version would have looked fine in a write-up.

### 3d. Part D — generality, and where it is thinner than §3a–c

**D1, a second round-cell line (SK-N-MC).** ENCODE has no H3K27me3 for it, so only the active marks can be
read, and they are only partly consistent. *HLA-B* promoter H3K4me3 **0.163** vs *HLA-A* 0.345 and *HLA-C*
0.455 — the least active of the three, directionally right. But the pre-registered pattern (**depleted of
both** active marks) is **FALSE**: *HLA-B* keeps partial H3K4me3, and H3K27ac is 0.000 at *all three*
class-I genes in this line while *GAPDH* reads 1.000, so the H3K27ac layer carries no information for
class-I here. **Reported as a partial, directional, non-replication.**

**D2, DepMap 24Q4 — generality only, NOT independent data** (same accession as night 4 and Sim 02).

| Ewing lines, n = 24 | median log2(TPM+1) | pan-cancer percentile |
|---|---|---|
| *HLA-A* | 7.810 | 31.9 |
| ***HLA-B*** | **4.546** | **14.0** |
| *HLA-C* | 4.816 | 9.1 |
| *NLRC5* | 0.820 | **10.3** |
| *EZH2* | 6.409 | **91.5** |

*HLA-B* is the lowest classical class-I gene in **13 / 24 = 54.2%** of Ewing lines, against a pan-cancer
base rate of **37.9%** (n = 1,673). That is an enrichment, but **a weak one** — the per-line claim "*HLA-B*
is always the lowest" is **not** supported; the median-level claim is. In percentile terms *HLA-C* is
actually lower than *HLA-B*. The rhabdoid/ATRT lines the subtype filter also caught (n = 18) were split out
and reported separately rather than pooled, because rhabdoid tumours are *the* EZH2i-sensitive entity and
pooling them would have flattered the result: there *HLA-B* is lowest in only 8/18 = 44.4%.

---

## 4. Red-team pass — what argues against this result

### 4a. It is not allele-specific; it is module-wide, and part of the module is indirect

Under tazemetostat the peptide-loading and proteasome machinery rises as much as *HLA-B*:
*TAP1* **+1.16 / +3.96**, *TAP2* +0.65 / +3.50, *PSMB8* +1.34 / +2.11, *PSMB9* +1.95 / +1.54, *NLRC5*
**+1.02 / +0.77**, *HLA-F* +1.38 / +2.31 (median APM log2FC +1.02 / +1.54). **None of these carries
H3K27me3 in A673** — *TAP1* is intermediate (0.117), the rest are unmarked. So their induction cannot be
direct de-repression. The parsimonious model is **two-step**: PRC2 directly holds *HLA-B*, *HLA-F* and the
*ULBP* cluster; *NLRC5* — the class-I transactivator, and the single most suppressed node in the panel at
the 10.3rd pan-cancer percentile — comes up with them and carries the rest of the regulon. **That is a
different mechanism from the one the lead was written around**, and it is testable: knock down *NLRC5* and
the *TAP1/PSMB9* arm should collapse while *HLA-B* should not.

*B2M* is the control that makes this coherent: it is the one presentation gene that **does not move**
(+0.06 / +0.07), and it is unmarked and already at 500 / 371 CPM. A generic "everything goes up" artefact
would have moved it.

### 4b. Baseline headroom explains part of the effect — and in RDES, much of it

Across 53 expressed panel genes, log2FC regresses on log2 baseline CPM with slope **−0.145 (r = −0.570,
p = 8.5 × 10⁻⁶)** in RDES and **−0.154 (r = −0.503, p = 1.2 × 10⁻⁴)** in SKES1: low-expressed genes rise
more, full stop. *HLA-B* sits above that line in both, but unevenly —

| | predicted log2FC from baseline alone | observed | residual z | rank of 53 |
|---|---|---|---|---|
| RDES | +0.52 | +1.15 | **+0.95** | 5th |
| SKES1 | +1.09 | +3.54 | **+2.54** | 2nd |

**A residual z of +0.95 is not a significant excess.** The honest reading is that SKES1 carries this result
and RDES is consistent with it rather than independently establishing it. Anyone quoting "*HLA-B* rises
2.2-fold under tazemetostat in RDES" without the headroom slope is quoting a half-truth.

### 4c. It is not interferon — this alternative was tested and rejected

EZH2 inhibition is known to trigger viral mimicry, which would make any class-I rise an indirect IFN effect.
It isn't, here: median IFN-module log2FC **+0.08 / +0.18**, only **1 of 8** IFN genes up > 0.5 in either
line, and *IFIT1* **falls** (−1.60 / −0.54) while *STAT1* is +0.37 / −0.06. The class-I induction in this
experiment is **not** downstream of an interferon response.

### 4d. Cross-line chromatin transfer is an assumption, and one gene shows it failing

Part C3 scores A673 chromatin against RDES/SKES1 response. *CDKN2A* is the proof that this can mislead: it
reads 0.000 for **all three** marks in A673 because the locus is **deleted** there (night 4's method
control), so it is classed "unmarked" for a reason that has nothing to do with chromatin — while in
RDES/SKES1 it is expressed at 58–64 CPM. **A deletion masquerades as an unmarked locus.** One such gene in
49 does not overturn p = 10⁻⁵, but the class assignment is only as good as the copy-number state of the line
it came from, and that was not screened for.

### 4e. Everything here is transcript, in cell lines

No surface peptide–MHC was measured anywhere in this sim. **Transcript is not presentation**, and an
*HLA-B* mRNA that rises 12-fold off a near-zero base may still not produce a surveillable surface complex.
Both lines are **EWSR1::FLI1 Ewing** — **P1** on the `docs/10` ladder under Era-B weighting, not P0; this
case has **no P0 anchor** and the driver is unresolved (D1 0.311 ≈ D4 0.306). And the **CD44-high persister
bias (PMID 42925917, night-4 Lane B; now annotated centrally in `findings-ranking.md` §F)** applies: DepMap
and these cultures are CD99-high bulk populations, systematically not the persister compartment.

### 4f. The one that actually cuts at the therapeutic logic

Raising *HLA-B* **removes** a missing-self signal. The *ULBP* cluster is also PRC2-marked
(*ULBP1* 0.514) and also rises (+0.71 / +0.50, *ULBP2* +1.03, *ULBP3* +0.36 / +1.18), and *HLA-E* — the
NKG2A brake — rises too in RDES (+0.65). So EZH2 inhibition does not simply "make the tumour visible": it
**shifts the kill route**, from NK missing-self toward CD8/NKG2D, while partly arming the NKG2A brake.
Whether that is a net gain depends on which effector arm is actually available, which nothing in this sim
measures. **This belongs in the V3→V4 bridge as a trade-off, not as an unqualified win.**

---

## 5. Reconciling with night 4 — the two results are NOT in conflict

Night 4 killed `L-V3-PRC2dep` (PRC2 as a **fitness dependency**: 0/27 round-cell lines EZH2-dependent, mean
gene effect +0.010). Tonight PRC2 inhibition produces large, reproducible transcriptional consequences in the
same lineage. Both are true, and the distinction matters enough to state explicitly so the next session does
not read night 4 as "EZH2i does nothing here":

- **Dependency ≠ substrate.** A gene can be dispensable for proliferation in culture and still hold a
  repressive program. Night 4 measured whether cells die without EZH2; tonight measured what they transcribe
  without its catalysis.
- *EZH2* is at the **91.5th pan-cancer expression percentile** in Ewing lines (Part D2) — high expression,
  no fitness dependency, and a releasable target set. That is the coherent picture.
- So the surviving V3 claim is **de-repression, not cytotoxicity**: EZH2 inhibition is a candidate
  **immune-visibility modifier**, which is a V3→V4 bridge role, and explicitly **not** a candidate
  single-agent anti-proliferative in this lineage. Night 4 is what rules the latter out.

---

## 6. What I could not establish

- **H3K27me3 in a second round-cell cell line.** The decisive generalisation, and it is blocked on tooling,
  not on data: `GSE176400` has 18 Ewing lines with histone marks but deposits bigWig only, and no bigWig
  reader is installed. **This is the single most valuable next move for this lead.**
- **Any primary-tumour chromatin.** Nothing in this run touches patient tissue.
- **Whether *HLA-B* protein reaches the surface.** Not measured, not inferable.
- **Anything about the CIC-DUX4 branch.** Both lines are EWSR1::FLI1. Night 4's blocker stands verbatim:
  **no CIC-DUX4 line has histone ChIP-seq in ENCODE**, and `GSE248040` remains unmined.
- **Whether *NLRC5* mediates the indirect arm.** §4a names the experiment; it was not run.
- **CELLxGENE Census** read-timed-out this session (HTTP 200 on night 4). Recorded, not worked around.

---

## 7. Calibrated confidence

| Claim | Night 4 | **Night 5** | Basis for the move |
|---|---|---|---|
| H3K27me3 selectively marks *HLA-B* vs *HLA-A*/*HLA-C* in A673 | 0.60 | **0.85** | orthogonal assay, independent lab, independent peak caller, positive and negative controls both behave (§3b) |
| The mark is **releasable** — EZH2i raises *HLA-B* transcript | — (not asked) | **0.80** | two new lines, drug-action control passed first, above the headroom trend in both, IFN excluded (§3a, §4b, §4c) |
| The effect is ***HLA-B*-specific** rather than module-wide | implied 0.60 | **0.20** | *HLA-C* and the whole APM rise comparably; §4a |
| A673 chromatin state predicts EZH2i response generally | — | **0.75** | p = 6.8 × 10⁻⁶ / 5.4 × 10⁻⁵ on 49 genes, with one demonstrated failure mode (§4d) |
| *HLA-B* is the lowest class-I gene in round-cell lines **as a rule** | — | **0.35** | 54.2% of Ewing lines vs 37.9% pan-cancer base rate (§3d) |

Confidence is in the **computation and its reproducibility**, not in the biology of this patient's tumour.
Evidence tier for all of the above: **`Preclinical-Cell`** (chromatin and perturbation data in cell lines),
with the mechanistic model in §4a tagged **`Mechanistic`** and untested.

---

*Sim 17, night 5 of the nightly research lane, 2026-12-21. Run under the standing mandate in
`.claude/agents/orchestrator.md`. Research simulation only — not medical advice, not a diagnosis.*
