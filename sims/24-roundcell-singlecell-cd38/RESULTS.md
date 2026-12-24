# Sim 24 — The CD38/NAD axis and the immune infiltrate of a round-cell sarcoma, at single-cell resolution

**Night 8 of the nightly research lane · 2026-12-24 · branch `AmmarArnt/nightly-research-n8`**

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** Disease-level analysis only — the unit of analysis is a disease
> phenotype, never a person (`SCOPE.md`, ADR-0028).

**Data:** `MANIFEST.md` · **Grounding:** `grounding.tsv` (71/71 entities recognised) · **Entities:**
`entities.txt` · **Pre-registration:** the docstring of `run_sim24.py`, committed before first execution
· **Raw log:** `run_log.txt` · **Machine verdict:** `sim24_verdict.json`

---

## 0. The one paragraph that matters

Night 7 killed `L-NAD-cd38` on the tumour-cell-intrinsic reading and recorded that the
**microenvironmental reading was untested, not refuted**, because the only tumour cohorts in reach were
bulk arrays that cannot see a T cell. The register logged the stall with ADR-0026 provenance: *"Not
searched: any single-cell or spatial round-cell sarcoma dataset."* **That search was run tonight and the
dataset exists.** GSE277083 — 7 primary Ewing sarcoma tumours with matched peripheral blood, 6,228
tumour-compartment cells, author-annotated, including 488 T cells and 224 myeloid cells. **This is the
first time this lane has had immune-infiltrate data on a round-cell sarcoma at single-cell resolution.**

The answer is **narrower and more specific than either side of night 7 expected**:

- **CD38 is near this assay's floor in every compartment** — 14 CD38-positive cells out of 6,228. The
  tumour-intrinsic kill from night 7 **replicates in primary tissue** (a second independent night, new
  data and new assay). The microenvironmental half shows **no detectable enrichment** either.
- **But the adenosine axis itself IS assembled — and it is CD38-independent.** `ENPP1` is strongly
  tumour-expressed (63.8% of tumour cells), `ENTPD1`/CD39 sits on myeloid, endothelial and fibroblast
  cells, and **`NT5E`/CD73, the terminal step, sits on cancer-associated fibroblasts (36.9%) and
  endothelium (13.2%)** — a compartment night 7's cell lines structurally could not contain. **If an
  adenosine brake operates in this tumour family it runs ENPP1 → CD39 → CD73 across tumour and stroma,
  not through CD38.** That is a sharper mechanistic statement than the register has carried, and it is
  new tonight.

**It does not make raising NAD⁺ favourable, and nothing here measured NAD⁺, NMN, NR or nicotinamide in
any compartment.**

---

## 1. Directness, stated before the results (`CASE-BASELINE.md` §5a)

**Every tumour in this dataset is Ewing / EWSR1::ETS.** That is **P1**, and the index phenotype has **no
P0 anchor**. This is the same residual correlation `L-V34-HLAB` and `L-NAD-feed` carry and it is not
fixed by this dataset. **No CIC-rearranged tumour appears anywhere in this run.**

---

## 2. Pre-registered kill criteria and what they did

Branch order is load-bearing: **adequacy is evaluated first** (the Sim 14 rule, which stopped
`L-NAD-cd38` being published as a false negative on night 7).

| Criterion | Pre-registered statement | Outcome |
|---|---|---|
| **K-24-A0** | assay/label adequacy, **evaluated FIRST** | **PASSES on all three legs.** `PTPRC` detected in **71.7%** of immune-labelled vs **1.0%** of tumour-labelled cells; `CD3E` in **69.3%** of T-labelled cells; `NKX2-2` **64.7%** tumour vs **2.1%** immune and `CD99` **94.1%** vs **60.1%**. Labels verified by marker detection, not trusted. |
| **K-24-A1** | CD38 absent from the infiltrate too → **full kill** | **FIRES.** Paired Wilcoxon across 7 patients, immune > tumour: **p = 0.156**, median difference **+0.0027**, immune higher in only **4/7**. ⚠ **Read with the power disclosure in §4.** |
| **K-24-A2** | tumour-intrinsic reading restored (pre-registered **reversal**) | **Does not fire.** CD38 detected in **0.08%** of tumour cells, **zero** in 5/7 patients. Night 7's cell-line kill **holds in primary tumour tissue.** |
| **K-24-B1** | the NAD-consuming ectoenzyme chain is not assemblable | **As written: FIRES. Corrected: does NOT fire.** See §3 — the criterion enumerated three compartments and the terminal enzyme lives in a fourth. **Both evaluations are recorded; the operative verdict is the corrected one.** |
| **K-24-C1** | the blood/tumour contrast is uninformative | **FIRES.** n = 4 patients with ≥10 T cells on both sides; paired Wilcoxon **p = 0.125**. Direction: tumour-infiltrating T cells are CD38-**lower** than the same patient's circulating T cells in **4/4** (median −0.0121). Direction consistent, test underpowered. |
| **K-24-D0** | cytotoxic-scoring method control | **PASSES.** T **0.348** > myeloid **0.014** > tumour **0.009**. |
| **K-24-D1** | the L-W1 repeated-encounter premise is unsupported **even at P1** | **Does not fire.** Cytotoxic-effector-positive lymphocytes are **3.34%** of the tumour compartment (208/6,228) and present in **7/7** patients (0.76%–5.79%). ⚠ **Pre-registered as NOT resolving K1 — see §5.** |
| **K-24-E1** | *HLA-B* is **not** the lowest class-I transcript in primary tumour cells | **FIRES.** *HLA-B* lowest in **2/7** patients; ***HLA-C* lowest in 5/7.** See §6. |

---

## 3. The criterion I got wrong, and the finding that came out of correcting it

**K-24-B1 as pre-registered scanned `tumour`, `T` and `myeloid` only.** On those three compartments
`NT5E`/CD73 is absent (<1% everywhere) and the criterion fired: *"the adenosine endpoint is unreachable
in this tumour."*

**That verdict is a property of the criterion, not of the tumour.** CD73 is a canonical
cancer-associated-fibroblast and endothelial enzyme. The dataset annotates both compartments and the
criterion could not see either.

Re-evaluated across **all seven annotated compartments**:

| Compartment | n cells | CD38 | BST1 | ENPP1 | ENTPD1 | **NT5E** | PTPRC | COL1A1 | PECAM1 |
|---|---|---|---|---|---|---|---|---|---|
| Ewing sarcoma | 5,253 | 0.001 | 0.021 | **0.638** | 0.013 | 0.008 | 0.010 | 0.041 | 0.005 |
| T | 488 | 0.004 | 0.002 | 0.023 | 0.037 | 0.008 | **0.811** | 0.023 | 0.064 |
| Myeloid | 224 | 0.022 | **0.103** | 0.013 | **0.179** | 0.004 | 0.563 | 0.138 | 0.241 |
| Fibroblast | 141 | 0.021 | **0.163** | 0.085 | **0.248** | **0.369** | 0.007 | **0.894** | 0.043 |
| Endothelial | 68 | 0.000 | 0.029 | 0.000 | **0.368** | **0.132** | 0.000 | 0.147 | **0.603** |
| B | 34 | 0.000 | 0.000 | 0.029 | 0.118 | 0.000 | 0.500 | 0.088 | 0.029 |
| Osteoclast | 20 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 |

*(detection fraction = share of cells with ≥1 count; lineage controls `PTPRC`/`COL1A1`/`PECAM1` fall
where they should, which is what licenses reading the rest of the table)*

**The chain is assemblable: entry (BST1, myeloid/fibroblast) → middle (ENPP1 tumour; ENTPD1 myeloid,
endothelial, fibroblast, B) → terminal (NT5E, fibroblast and endothelium).** Of the 108 NT5E-positive
cells, **52 are CAFs** (44 Matrix CAF, 8 Inflammatory CAF), 41 are tumour cells, 9 endothelial.

**So `L-NAD-cd38` resolves into two separate claims that the register conflated:**

1. **CD38 as the NAD-consuming entry step: not supported in any compartment.** Killed tumour-intrinsically
   on two independent nights; no detectable enrichment on immune cells either.
2. **An adenosine-generating ectoenzyme route: present, and CD38-independent.** `ENPP1` on the tumour
   cell is the striking value in this table — **63.8% detection and a mean 70× above any other
   compartment** — and it converges with night 7's independent finding that `ENPP1` sits at the **82.7th
   pan-cancer percentile** in round-cell lines. **ENPP1 hydrolyses NAD⁺ as well as ATP**, so the
   NAD-consuming step in this tumour may be ENPP1 rather than CD38.

**This is recorded as a disclosure, not smoothed over.** Widening a criterion after seeing the data is
the failure mode this register exists to prevent; the as-written evaluation stays in
`sim24_verdict.json` beside the corrected one. The lesson is the one the night-8 brief warned about:
**check that a control can fire before trusting a kill criterion's verdict.**

---

## 4. The power disclosure that qualifies K-24-A1 (post-hoc, not pre-registered)

CD38 sits near this protocol's detection floor. **Peripheral blood is the natural sensitivity anchor** —
CD38-positive lymphocytes and monocytes are certainly present there:

| Blood compartment | CD38 detection |
|---|---|
| B | 3.92% |
| Plasmacytoid dendritic | 3.45% |
| Dendritic | 1.79% |
| T | 1.59% |
| Monocyte | 1.11% |

**CD38 is near the floor of this assay even where it is known to be present.** K-24-A1's verdict must
therefore be read as **"no detectable enrichment"**, not as "no CD38 protein". **Transcript detection is
not surface protein and no protein-level CD38 was measured anywhere in this run.**

This is the fourth instance in four nights of a threshold problem in this lane, and it is a *new* variety
worth naming: **nights 5 and 7 wrote criteria whose arithmetic was badly specified; tonight wrote a
criterion whose statistical power was never checked.** A detection-fraction test on a near-floor gene
cannot distinguish absence from insensitivity, and that should have been computed before the criterion
was fixed, not after it fired.

---

## 5. The K1 bound — what it is, and emphatically what it is not

**K1 is unresolved and this run does not resolve it.** Six consecutive nights have recorded that K1 —
*does the watchdog engage this tumour at all, or never engage?* — needs immune-infiltrate data on the
**index phenotype**, CIC-like with no confirmed fusion. That data does not exist. **It still does not
exist after tonight.** This was pre-registered as not resolving K1, in the script docstring, before the
run.

What tonight supplies is a **bound one rung down the Directness ladder**, and it is the first quantitative
one this lane has had:

| Patient | cells | T cells | cytotoxic-effector⁺ | % of compartment |
|---|---|---|---|---|
| 001 | 388 | 41 | 17 | 4.38% |
| 005 | 1,580 | 25 | 12 | 0.76% |
| 010 | 929 | 21 | 8 | 0.86% |
| 038 | 794 | 97 | 36 | 4.53% |
| 051 | 56 | 2 | 2 | 3.57% |
| 061 | 2,143 | 286 | 124 | 5.79% |
| 066 | 338 | 16 | 9 | 2.66% |

**Cytotoxic lymphocytes are present in 7/7 round-cell sarcoma tumours**, at 0.76–5.79% of cells. At P1,
therefore, the "repeated encounter" premise is **not vacuous**: effectors are in the tissue. **Presence
is not engagement** — a cytotoxic cell in a tumour may never have formed a synapse with a tumour cell, and
nothing here measures that. The bound rules out one failure mode of the L-W1 frame (no effectors at all)
and leaves the frame's actual premise untested.

**The T compartment carries inhibitory receptors**, reported descriptively and not pre-registered:
`TIGIT` **12.7%**, `TOX` **10.0%**, `CTLA4` **8.0%**, `PDCD1` **6.6%**, `LAG3` **4.3%**, `HAVCR2` 1.6%.
And the **TIGIT/DNAM-1 ligands are on the tumour cell** — `NECTIN2` **16.9%**, `PVR` **11.4%**. That is
an independent convergence with `v4-immune-watchdog/immune-watchdog-expansion.md` Module C
(Nectin–TIGIT–DNAM-1), which until tonight rested on no data from this disease family at all. **It is one
dataset and transcript-level; it is not a recommendation about TIGIT agents, whose phase-3 programs
failed (ADR-0006).**

---

## 6. An adverse bound on the OWNER-READY chromatin row — and a second convergence

**K-24-E1 fired.** In tumour cells of 7 primary Ewing tumours, *HLA-B* is the lowest classical class-I
transcript in **2/7** patients; ***HLA-C* is lowest in 5/7.**

| Patient | HLA-A | HLA-B | HLA-C | lowest |
|---|---|---|---|---|
| 001 | 1.139 | 0.736 | 0.742 | HLA-B |
| 005 | 0.952 | 0.583 | 0.328 | HLA-C |
| 010 | 1.353 | 0.590 | 0.732 | HLA-B |
| 038 | 0.956 | 0.318 | 0.235 | HLA-C |
| 051 | 0.988 | 0.661 | 0.398 | HLA-C |
| 061 | 1.361 | 0.920 | 0.908 | HLA-C |
| 066 | 1.203 | 0.720 | 0.414 | HLA-C |

**This reproduces Sim 19's primary-tumour result in a third cohort, a third assay and a third driver
branch.** Sim 19 found *HLA-C* lowest in 8/14 CIC-DUX4 and 5/10 BCOR-CCNB3 primary tumours; tonight adds
5/7 Ewing. **Chromatin in cell lines says *HLA-B*; transcript in primary tumours says *HLA-C*, now across
three branches and 31 tumours.**

**What this does and does not do to `L-V34-HLAB`.** It does **not** un-promote it: the chromatin
observation (H3K27me3 preferentially marks *HLA-B* in 18 Ewing lines) stands on its own three nights and
tonight's data contains no chromatin. What it does is **bound the transfer** — the mark's preference does
not determine which class-I transcript is lowest in tissue. **Caution 1 on that row's promotion already
says chromatin is not surface peptide–MHC; tonight makes it quantitative, and `L-V34-HLAB-spec` stays
killed for a third reason.**

**And a second convergence, unasked for:** ***NLRC5* is detected in 3.1% of tumour cells** — the lowest of
the whole presentation module (`TAP2` 11.4%, `PSMB9` 18.1%, `TAP1` 18.5%, `PSMB8` 41.7%, *HLA-C* 63.7%,
*HLA-B* 66.6%, *HLA-A* 87.0%, *HLA-E* 87.5%, `B2M` **99.4%**). `L-V34-NLRC5` now has the class-I
transactivator as the most-suppressed presentation node in **a fourth dataset**, this one primary human
tumour tissue at single-cell resolution. **`B2M` being near-universal while the loading machinery is low
matters**: it points at a transactivator-level rather than a structural defect, which is the same
direction `L-D1-MHCI-chromatin` (FH-N6.1) proposed from CIC-DUX4 chromatin.

**One finding that cuts against the L-W1 AND-gate, reported because it is unfavourable:** the stress
ligands the AND-gate needs as its second signal are **weak on the tumour cell** — `ULBP1` 1.3%, `ULBP2`
4.1%, `ULBP3` 0.1%, `MICB` 3.5%, `MICA` 18.2%. **A coincidence rule needs both inputs, and at transcript
level in primary tissue the second input is sparse.** This is post-hoc, single-dataset, and transcript
rather than surface protein — but it is the kind of observation that should be chased rather than
buried, and it is named in §8 as a move for a future night.

---

## 7. What I could not establish

- **Nothing here measured NAD⁺, NMN, NR, nicotinamide, adenosine, ADPR or any metabolite.** Every
  statement is transcript detection in single cells.
- **Transcript is not surface protein**, and CD38, CD73 and CD39 are all enzymes whose activity is a
  surface phenomenon. Soluble CD38 and CD73 and exosomal CD73 exist and are invisible here.
- **CD38's detection floor limits the headline criterion** (§4). A CITE-seq or flow dataset would settle
  it; `GSE236284` (CITE-seq of Ewing sarcoma lines) was found in tonight's search but is **cell lines, not
  tumours**, so it cannot answer the microenvironmental question.
- **No CIC-rearranged sample is in this dataset**, so nothing here transfers to the D1 branch except by
  P1 inference.
- **7 patients, 6,228 cells, one dissociation protocol.** `GSE200529` — found in tonight's search —
  exists precisely because *"dissociation protocols used for sarcoma tissues bias the transcriptome
  observed in single-cell and single-nucleus RNA-seq"*. **Immune and stromal recovery in dissociated
  sarcoma is protocol-dependent, and that is a named, published confound on every compartment fraction in
  this file.**
- **The cell-type labels are the authors'.** They were verified against markers (K-24-A0) but not
  re-derived.
- **Part C is n = 4** and every paired test in this run has 4–7 units. Directions are more trustworthy
  than p-values throughout.

---

## 8. What a further independent night would have to change

| Row | The specific open move | Why it is not a repeat |
|---|---|---|
| `L-NAD-cd38` | **Protein-level CD38** — CITE-seq or flow on a round-cell *tumour*, not a line. `GSE236284` is CITE-seq but cell lines only | the only axis that can separate "absent" from "below the detection floor" |
| **NEW — `L-RC-ENPP1`** | Is `ENPP1` a **dependency** in round-cell lines, and does it hydrolyse NAD⁺ at a rate that matters? DepMap gene effect is the cheap first pass; ENPP1 inhibitors are in early clinical development and their status is perishable | the adenosine route found tonight runs through ENPP1, and nothing in the repo has examined it |
| `L-W1-K3` / K1 | **Still blocked on the index phenotype.** The P1 bound is now measured; K1 itself needs CIC-rearranged immune-infiltrate data, which does not exist | say so; do not model around it |
| AND-gate second signal | NKG2D-ligand **surface protein** on round-cell tumour cells | tonight says the ligands are transcriptionally sparse in primary tissue; the AND-gate's own premise deserves the measurement |
| `L-V34-NLRC5` | A *NLRC5* perturbation in a **sarcoma** model — all perturbation evidence remains P4 | four datasets now agree on the observation and none of them is causal |

---

*Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
recommendation.*
