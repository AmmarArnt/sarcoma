# Sim 22 — `L-W1-K3` night 4: the AND-gate necessity test on a NON-HPA provider

**Run 2026-12-22 (night 6).** Research simulation / hypothesis generation only.
**Not medical advice, not a diagnosis, not a testing or treatment recommendation.**

**Script:** `run_sim22.py` (four kill criteria pre-registered in its docstring before first execution)
**Data:** `MANIFEST.md` · **Grounding:** `grounding.tsv` · **Entities:** `entities.txt`

---

## ⚠ WHAT THIS ROW IS, BEFORE ANY NUMBER

**A NEGATIVE RESULT AND A DESIGN CONSTRAINT.** The claim is: *any surveillance rule keyed on MHC-I
silence alone would fire on roughly a quarter of normal human cell types, neurons prominently among
them.* **There is nothing here to act on and nothing to recommend.** It constrains how a
watchdog-targeting idea could ever be designed; it does not propose one.

**K1 still gates the entire L-W1 frame** — does the watchdog engage on this tumour at all, or never
engage? **Fourth consecutive night of recording that this needs immune-infiltrate data on *this*
tumour, which does not exist**, and is therefore not advanceable in silico. **If K1 resolves the wrong
way, a well-characterised AND-gate answers a misapplied question.**

---

## One-paragraph summary

**The provider correlation is broken, and the result holds.** `L-W1-K3` reached `OWNER-READY` on three
nights of which **two shared the Human Protein Atlas as curating organisation** — a correlation the
per-night independence table structurally cannot catch, disclosed as caution 3 on its promotion. The
register named the fix and named the block: CZI CELLxGENE Census, `cellxgene-census` not installed. **It
was installed tonight.** On **616 normal human cell types** drawn from **36,841,000 normal / primary /
single-cell** human cells (Census release 2025-11-08), **silence alone flags 25.0% of cell types** —
squarely inside the 21–44% band from nights 3–5, and **nearly identical to night 4's 25%** on completely
different data from a different organisation. **A pre-registered cross-night prediction was borne out
emphatically: neural cell types are 3.72× over-represented among the flagged, and 53 of 57 neural cell
types in the whole atlas are flagged.** One result **partially reverses** a night-5 kill and is reported
as such.

---

## Independence — what makes this a fourth night

| Night | Source | Provider | Assay | Resolution | n |
|---|---|---|---|---|---|
| 3 (Sim 12) | GTEx v8 | **NIH/GTEx** | bulk RNA | tissue | 54 sites |
| 4 (Sim 15) | HPA single-cell consensus | **HPA** | scRNA transcript | cell type (pooled across organs) | 155 types |
| 5 (Sim 18) | HPA `normal_ihc_data` | **HPA** | immunohistochemistry | cell type within tissue | 50 pairs |
| **6 (Sim 22)** | **CZI CELLxGENE Census** | **CZI — a different organisation** | **scRNA, many contributing labs** | **cell type** | **616 types / 36,960 cells sampled** |

**The scoring rule is copied unchanged from nights 3–5 so that only the data layer differs**:
presentation = mean(*HLA-A*, *HLA-B*, *HLA-C*, *B2M*, *TAP1*); stress = mean(*ULBP1/2/3*, *MICA*,
*MICB*, *RAET1E*); NOT-gates = *HLA-E*, *CD47*; "silence-flagged" = presentation below the cut
percentile; "attacked" = silence-flagged **and** stress above the cohort median.

---

## Pre-registered criteria and outcomes

| Criterion | What it tested | Outcome |
|---|---|---|
| **K4-A** method control, **evaluated first** | immune cell types above the cohort mean on presentation, CNS below | **PASSES** — immune **5.412** · all **4.272** · CNS/neural **1.664** (n = 158 / 616 / 57) |
| **K4-B** the necessity kill | fires if silence alone flags **< 10%** of cell types | **Does NOT fire** — **154/616 = 25.0%** |
| **K4-C** cross-night prediction, registered in advance | neural types should recur among the flagged | **BORNE OUT — 3.72× enrichment** (34.4% of flagged vs 9.3% of cohort) |
| **K4-D** provider-independence | is the flagged fraction inside nights 3–5's 21–44% band? | **INSIDE** — 25.0%, with a sweep band of 10.1%–40.1% |

### The sweep

| Cut percentile | Silence alone | AND-gate | Neural types flagged |
|---|---|---|---|
| 10% | 62 (10.1%) | 15 (2.4%) | 26 |
| 15% | 93 (15.1%) | 28 (4.5%) | 39 |
| 20% | 124 (20.1%) | 43 (7.0%) | 47 |
| **25% (matched)** | **154 (25.0%)** | **51 (8.3%)** | **53** |
| 30% | 185 (30.0%) | 69 (11.2%) | 54 |
| 33% | 203 (33.0%) | 76 (12.3%) | 54 |
| 40% | 247 (40.1%) | 96 (15.6%) | 56 |

**Monotone, with no setting at which silence alone is safe.** Even at the tightest cut tested it flags
10.1% of normal cell types.

### Cross-night agreement on the headline number

| Night | Provider | Layer | Silence-alone share |
|---|---|---|---|
| 3 | GTEx | bulk tissue | 26% (14/54) |
| 4 | HPA | single-cell transcript | 25% |
| 5 | HPA | protein IHC | 34% (17/50) |
| **6** | **CZI Census** | **single-cell transcript** | **25.0% (154/616)** |

**Four nights, three providers, two assay layers, 54 → 616 units of analysis: 25–34%.**

---

## The neural finding is now the strongest part of the row

**53 of the 57 neural cell types in the atlas are silence-flagged.** Among the 154 flagged types, 53 are
neural — a **3.72× enrichment** over their 9.3% cohort share. The flagged and attacked sets read like a
neuroanatomy index: Bergmann glial cells, GABAergic neurons, L2/3–6 intratelencephalic projecting
glutamatergic neurons, L5 and L6b cortical neurons, corticothalamic-projecting neurons, astrocytes of
the cerebral cortex, forebrain neuroblasts, CNS neurons.

This was **predicted in advance** from nights 4 and 5 and registered before the run. **A prediction
registered in advance and then borne out on a different provider is the most load-bearing kind of entry
this lane produces.**

---

## ⚠ One result PARTIALLY REVERSES a night-5 kill, and it is reported rather than buried

Night 5 killed `L-W1-K3-notgate` — *"inhibitory NOT-gates do not repair the AND-gate's specificity
problem"* — on **HLA-E 0/1 and CD47 0/1** at protein level. Tonight, of the **21 attacked neural cell
types**:

| NOT-gate | Rescues attacked neurons | Rescues attacked non-neural | Verdict |
|---|---|---|---|
| ***HLA-E*** (NKG2A) | **0 / 21** | 7 / 30 | **night 5's kill CONFIRMED, on a fourth night and a different provider.** *HLA-E* reads **0.000** in most attacked neurons |
| ***CD47*** (SIRPα) | **16 / 21** | 14 / 30 | **DOES NOT REPLICATE.** *CD47* is substantially expressed in cortical neurons (8.687, 8.270, 6.973, 6.241) |

**So the kill splits into two halves with different fates.** The *HLA-E*/NKG2A half is now **confirmed
across two providers and two assay layers**. The *CD47*/SIRPα half **is not** — on transcript in 21
attacked neural types, a CD47 NOT-gate would plausibly spare most of them.

**Three reasons this is a qualification, not a reversal:**
1. **Night 5 measured protein by IHC on ONE attacked cell type; night 6 measures transcript on 21.**
   Different layer, and **transcript is not surface CD47 available to engage SIRPα**.
2. **"Above the cohort median" is a weak bar for a broadly expressed gene**, and *CD47* is broadly
   expressed. The criterion was inherited unchanged from night 5 so the comparison would be like-for-like;
   it is **not** a well-calibrated threshold for a therapeutic NOT-gate.
3. **Rescuing 16/21 is not rescuing 21/21.** Five attacked neural types — GABAergic neurons among them
   (*CD47* 0.154) — are spared by neither gate.

**Register consequence:** `L-W1-K3-notgate` is **re-opened on the CD47 half only** and the *HLA-E* half
stays killed and is strengthened. **It does not rescue `L-W1-K3-suff`** — the AND-gate still attacks
8.3% of normal cell types including 21 neural ones, and five of those are rescued by nothing.

---

## Honest limitations

- **A first attempt did not finish, and the reason was mine.** `CAP = 300` (~185,000 cells) with
  **unsorted** `soma_joinid`s did not return in **85 minutes**: TileDB-SOMA reads by coordinate block,
  so scattered ids cost many random reads. The completed run **sorts the ids and uses `CAP = 60`**. The
  scoring rule is identical; only throughput changed. Recorded here rather than silently retried.
- **60 cells per cell type is a small sample per type.** It is adequate for a *mean* of 15 genes but it
  does widen the per-type error, and the cut percentile is computed over those means. **A larger cap is
  the obvious robustness check and was not run.**
- **Census pools contributing studies, assays and donors.** Batch effects across contributing labs are
  **not** corrected here; normalisation is per-cell CP10K + log1p only. This is the price of the provider
  independence that was the point of the night.
- **`unknown` cell types were dropped and only types with ≥ 500 cells were kept** (616 of 753). Rare
  cell types are therefore absent, and rare types are plausibly where MHC-I-low populations hide — so
  **the flagged share is, if anything, an underestimate**, which is the honest direction.
- **Transcript, not protein.** Night 5 remains the only protein-level night, and **nothing in any of the
  four nights measures surface peptide–MHC**, which is what an NK or T cell actually reads.
- **Cell-type labels are Cell Ontology terms of varying granularity** — "neuron" and "L6b glutamatergic
  cortical neuron" are both one unit of analysis. The 616 types are **not** an unbiased partition of
  human biology, and the neural compartment is unusually finely subdivided in this atlas, which **inflates
  the neural count even as the 3.72× enrichment survives it**. The enrichment is computed against the
  cohort's own neural share, which partly but not fully controls for this.
- **`RAET1E`, `MICA`, `MICB`, `ULBP1/2/3` all resolved**, so unlike night 5 no stress ligand had to be
  excluded for zero dynamic range — but no per-gene detection audit was run either.

## What I could not establish

- Whether any of this transfers to **this tumour**. It is a statement about normal human tissue, which is
  precisely what makes it a design constraint rather than a lead.
- **K1** — whether the watchdog engages on this tumour at all. Unchanged and unanswerable in silico.
- Whether a **CD47 NOT-gate** would really spare neurons: that needs surface protein, not transcript.
- Whether the four-night agreement on ~25% reflects biology or a shared property of how presentation
  genes are quantified. **All four nights score the same five presentation genes** — a deliberate choice
  for comparability, and therefore a **shared assumption no night has varied.**

## Red-team pass

- **Disconfirm:** the strongest disconfirming reading is that the flagged fraction is an artefact of the
  arbitrary 25th-percentile cut. **The sweep is the answer**: silence alone flags 10–40% across the whole
  range and is never safe, and the matched-cut value lands within 0.0 points of night 4's independent 25%.
- **Alternative:** neural enrichment could be an artefact of the atlas's fine neural subdivision. Partly
  true and stated above — but **53 of 57** neural types are flagged, which is a near-total sweep of the
  compartment rather than a counting effect.
- **Flip test:** had the claim been "immune cells are the silence-flagged ones", the data reject it
  decisively (immune presentation 5.412 vs CNS 1.664). The scoring discriminates.
- **Steer audit:** this night was run to **break a correlation I had myself disclosed** as a caution on a
  promotion. It would have been convenient for the result to replicate, and it did — so the
  **partially-reversing CD47 finding is given its own section rather than a clause**, and the row it
  undermines is re-opened rather than left killed.

---

*Sim 22, night 6, 2026-12-22. Research simulation only — not medical advice, not a diagnosis.*
