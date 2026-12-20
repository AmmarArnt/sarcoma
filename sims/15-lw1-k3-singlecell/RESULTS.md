# Sim 15 — L-W1's K3 specificity test, re-run at single-cell-type resolution

**Run 2026-12-20 (night 4).** `.venv/bin/python sims/15-lw1-k3-singlecell/run_k3_singlecell.py`
→ `results.json`, `singlecell_presentation_panel.csv`. Provenance: `MANIFEST.md`.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.**

## Why this run, and what makes it independent

`simulation-output/leads-register.md` logged `L-W1-K3-suff` — *the AND-gate is **sufficient** for
safety* — at **0.25**, and named exactly one thing that could move it:

> "Re-run the K3 specificity test at **single-cell** resolution instead of GTEx bulk. This is the only
> thing that can move `L-W1-K3-suff` off 0.25 — bulk data structurally cannot see an MHC-I-low
> sub-population inside an MHC-I-adequate tissue, which is the owner's stem-cell-niche worry."

**Independence (register rule): two axes differ.**
- **Data** — Human Protein Atlas single-cell-type consensus, **155 cell types**, instead of GTEx v8
  bulk, 54 tissue sites. Different source, different assay, different resolution.
- **Direction** — this run is written as a **falsification attempt**: it searches explicitly for a
  normal cell type that is presentation-low *and* stress-ligand-high, i.e. one the gate would attack.

**The rule itself is unchanged**, copied from `run_lw1.py:k3_specificity`. Changing the rule as well
as the data would have made the two nights incomparable.

## Kill criteria — stated before the run

| ID | Criterion | Outcome |
|---|---|---|
| **K3-sc-A** | AND-gate false-positive share no worse than ~2× the bulk share **and** no irreplaceable cell type survives the gate → sufficiency survives and `L-W1-K3-suff` may rise above 0.25 | does not hold |
| **K3-sc-B** | Share rises materially **or** any irreplaceable cell type (neurons, cardiomyocytes, hepatocytes, stem/progenitor, memory lymphocytes) is presentation-low **and** stress-ligand-high → **K3 fires at single-cell resolution** and both L-W1 arms fail on discrimination | **FIRES — on both halves** |
| *method control* | HPA must reproduce three facts not in question: neural cell types MHC-I-low, immune cell types MHC-I-high, progenitors MKI67-high | **passes** — neural presentation median **8.9** vs cohort **22.6**; immune **65.9**; progenitor proliferation **99.1** vs cohort **3.3** |

*A first run of this script reported the control as failed. That was a NaN-propagation bug — cell types
where all three proliferation genes read zero returned an undefined geometric mean, which poisoned the
cohort median. Fixed with `nanmedian`/`nanquantile`; the fix also unblocked the R3 column, which had
been stuck at 0 for the same reason. No K3 number changed.*

## The result

| | bulk (Sim 12, GTEx v8) | **single-cell (this run, HPA)** |
|---|---|---|
| units | 54 tissue sites | **155 cell types** |
| silence alone (bottom-quartile presentation) | 14 / 54 = 25.9 % | 39 / 155 = 25.2 % |
| **AND-gate survivors** | **1 / 54 = 1.9 %** | **8 / 155 = 5.2 %** |
| ratio | — | **2.79 ×** |
| the survivor(s) | Testis (whole organ) | see below |

**The AND-gate's false-positive burden is ~2.8× worse once the tissue average is removed**, and the
sweep shows this is not an artefact of the cut: at every stringency from q=0.15 to q=0.50 the
single-cell R2 share exceeds the bulk 1.9 % (1.9 % → 3.2 % → 5.2 % → 7.1 % → 11.0 % → 16.8 %).

### The eight cell types the gate would attack

| Cell type | presentation (× cohort median) | stress ligand (× median) | HLA-E | owner category |
|---|---|---|---|---|
| early spermatids | 0.14 | 1.40 | **0.2 — below median** | immune-privileged |
| differentiating spermatogonia | 0.20 | 1.28 | **0.2 — below median** | immune-privileged |
| **cardiomyocytes** | **0.27** | **1.42** | **6.0 — below median** | **cardiomyocytes / muscle** |
| prostatic hillock cells | 0.28 | 1.77 | 13.3 | — |
| pancreatic acinar cells | 0.32 | 3.12 | 35.0 | — |
| **esophageal basal cells** | **0.37** | **3.58** | **9.3 — below median** | **stem / progenitor** |
| alveolar cells type 2 | 0.38 | 1.23 | 7.4 — below median | — |
| esophageal apical cells | 0.40 | 8.95 | 34.7 | — |

**Cardiomyocytes are the result.** They are presentation-low, carry an above-median NKG2D ligand, and
have **below-median HLA-E** — the "unmitigated" combination Sim 12 flagged for testis. They are also
the canonical non-regenerating cell type. **Bulk GTEx could not see this**: the heart tissue median
averages cardiomyocytes with the MHC-I-high endothelial, immune and fibroblast populations that share
the organ, and the composite clears the presentation cut.

**Esophageal basal cells** make the same point for the owner's stem-cell-niche worry specifically — a
basal/progenitor compartment inside an epithelium whose differentiated layers are not flagged.

### Where the gate *works* — reported as prominently, because it is half the answer

| Owner's named worry | cell types in data | flagged by silence alone | **survive the AND-gate** |
|---|---|---|---|
| **neurons** | 9 | **8** | **0** |
| glia / CNS support | 8 | 1 | **0** |
| **hepatocytes** | 2 | 1 | **0** |
| **memory lymphocytes** | 6 | **0** | **0** |
| cardiomyocytes / muscle | 3 | 2 | **1** — cardiomyocytes |
| stem / progenitor | 14 | 4 | **1** — esophageal basal cells |
| immune-privileged | 12 | 6 | **2** — early spermatids, differentiating spermatogonia |

**The AND-gate is doing real work.** It rescues 8 of 8 silence-flagged neural cell types, the flagged
hepatocyte population, and all of the memory-lymphocyte compartment — the three worries the owner
raised first. **It is the necessity result from night 3 that survives, and it survives at higher
resolution, which strengthens it.** What does not survive is the claim that necessity is enough.

## Verdict

> **K3-sc-B FIRES.** At single-cell resolution the missing-self + stress-ligand AND-gate attacks
> **cardiomyocytes** and a **stem/progenitor compartment**, with the HLA-E brake low in both. Silence
> plus one stress signal does **not** separate a silent tumour cell from a silent normal cell.
> **Both L-W1 arms fail on discrimination** — exactly as the night-3 brief pre-registered that they
> would if K3 ever fired, "regardless of how elegantly either counts or waits."

This is the second night in a row on which an L-W1 component has been refuted rather than advanced,
and the refutation this time came from the move the register itself named. That is the register
working.

**What it does *not* say.** It does not say NK missing-self surveillance is unsafe in general — real
NK cells carry inhibitory inputs this two-signal model omits entirely (KIR–HLA allotype matching,
NKG2A–HLA-E, SIRPα–CD47, and tissue-residency programmes). It says that **the specific two-signal rule
the L-W1 lead proposed** does not discriminate, and that any engineered version would need a third
requirement. Three candidates the data point at, none tested here: an HLA-E/NKG2A brake as an explicit
NOT-gate (it is low in 5 of the 8 survivors, so it would not rescue them), a proliferation
coincidence requirement (R3 drops 8 → 4 at the same cut), and tissue-restricted licensing.

## What I could not establish

- **Whether the surviving cell types are false positives at the protein level.** All of this is
  transcript. MHC-I surface density is post-transcriptionally regulated, and cardiomyocyte MHC-I in
  particular is known to be inducible — a resting transcript level is not the level the cell would
  present under inflammation.
- **Cell type within tissue.** The per-tissue single-cell table 404'd (`MANIFEST.md`), so this is cell
  type pooled across organs. The analysis is therefore **still optimistic**, and the true
  false-positive share is a lower bound, not an estimate.
- **Whether dropout explains any individual low call.** The bias runs toward *more* false positives,
  which cuts against the kill, so the kill is reported with that stated rather than adjusted for.
- **K1 — does the watchdog engage this tumour at all?** Unchanged and still unresolved. It needs
  immune-infiltrate data on this tumour, which does not exist. Not advanceable in silico, and it still
  gates the whole L-W1 frame.
- **Anything about this patient.** Normal-tissue reference data only.

## Confidence

| Claim | Confidence | Basis |
|---|---|---|
| The AND-gate's false-positive share is materially worse at single-cell than at bulk resolution | **0.85** | 2.79× at the matched cut, monotone across the whole stringency sweep, method control passes; bias from dropout runs the same way |
| Cardiomyocytes sit in the attacked quadrant | **0.70** | unambiguous in this dataset and mechanistically expected (post-mitotic, low constitutive MHC-I), but one dataset, transcript-level, pooled across tissues |
| The AND-gate **rescues** neurons, hepatocytes and memory lymphocytes | **0.80** | 8/8, 1/1 and 6/6 respectively; the direction is strong and agrees with Sim 12's CNS finding from different data |
| **AND-gate sufficiency** (`L-W1-K3-suff`) | **0.10**, down from 0.25 | the one test that could raise it was run and it lowered it; the residual 0.10 is for the possibility that protein-level or per-tissue data reverse the cardiomyocyte call |
| AND-gate **necessity** (`L-W1-K3`) | **0.92**, up from 0.90 | reproduced on independent data at higher resolution — silence alone flags 39/155 cell types including 8/9 neural types |

**Grounding:** `grounding.tsv` — `v4-nk` team, **29/30 entities recognized**, no merged spans.
`missing-self recognition` returned no span (a process term outside the NER label sets, same class of
miss as `ferroptosis` in Sim 10 — recorded, no score invented).

**Evidence tier:** `Mechanistic` — real human expression data on normal cell types, used to bound a
specificity question. Not `Preclinical-Animal`, not `Clinical-Trial`.
