# Sim 18 — `L-W1-K3` night 3: the specificity test at **protein** level, with the NOT-gates added

**Run 2026-12-21 (night 5).** Script `run_k3_protein.py`; provenance in `MANIFEST.md`; kill criteria
**K3-pr-A … K3-pr-D** and the method control are in the script docstring, fixed before first execution.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.**

---

## 0. One-paragraph answer

**The necessity result survives its third independent night and gets stronger; the sufficiency kill does
not reverse — it hardens, and the cell type it now implicates is worse.** Scored on *protein* rather than
transcript, silence alone flags **17 of 50 (34%)** normal (tissue, cell type) pairs — more than either
transcript night (26% bulk, 25% single-cell) — and it stays in the **21–44%** band across all nine settings
of a two-parameter sensitivity sweep. So `L-W1-K3` ("silence alone is not safe") now holds on bulk
transcript, single-cell transcript, and protein. **On sufficiency the news is bad in a new way.** The two
cell types that fired night 4's kill do **not** replicate: cardiomyocytes are silent but **stress-ligand-
negative** at protein level, and oesophageal squamous cells are **not silent** at the matched cut. But a
substitute appeared, and it is the owner's first-named worry: **neurons are in the attacked quadrant at
every sweep setting where anything is attacked at all** — caudate neuronal cells at the tightest cut,
hippocampal neuronal cells from the matched cut up. **And the pre-registered prediction about the NOT-gates
was confirmed: neither HLA-E (NKG2A) nor CD47 (SIRPα) rescues them** — both read `Not detected` on the
attacked neurons. The architecture does not become safe by adding inhibitory inputs.

---

## 1. Why this is a genuinely independent third night

The register named three open axes for a third night. This sim takes **two**, and a third fell out of the
data source incidentally.

| Axis | Night 3 (Sim 12) | Night 4 (Sim 15) | **Night 5 (Sim 18)** | Differs? |
|---|---|---|---|---|
| **Data** | GTEx v8 bulk, 54 sites | HPA single-cell consensus, 155 cell types | **HPA IHC, 179 (tissue, cell type) annotations** | yes — different release, different assay |
| **Method** | transcript | transcript | **protein (immunohistochemistry)** | **yes — the named move** |
| **Assumption** | 2-signal AND-gate | same | **AND-gate + two explicit NOT-gates** | **yes — a different null model** |
| **Direction** | reproduce | falsify | **attempt to RESCUE a killed row** | yes — third distinct direction |
| **Resolution** | tissue | cell type, **pooled across organs** | **cell type *within* tissue** | yes — removes night 4's pooling caveat |

**The residual correlation, stated plainly: nights 4 and 5 both come from the Human Protein Atlas.**
Different release, different assay, different antibodies, different underlying experiments — but the same
curating organisation, and therefore the same annotation vocabulary and the same institutional conventions.
This is the same class of weakness night 1 flagged for the SLFN11 spine ("one laboratory, one comparator
disease"), and per-night independence auditing structurally cannot catch it. **It is recorded here rather
than claimed away.** A fourth night should use a non-HPA source.

---

## 2. Method control — evaluated first, and it gates everything

Per the night-4 branch-order lesson (a kill criterion whose branch order is wrong is worse than none),
adequacy was evaluated **before** any K3 branch.

**(a) Per-antibody dynamic range.** ***ULBP2* is scored `Not detected` in 76 of 76 annotations — zero
dynamic range.** It is **excluded as an uninformative assay, not read as biological absence.** Reading
76/76 negatives as "ULBP2 is absent from normal tissue" would have been the single easiest way to
manufacture a false rescue of the AND-gate, and it is exactly the error the cyclophosphamide control caught
in Sim 14. *ULBP1* (10.4% positive) and *ULBP3* (25.6%) do stain and are retained.

**(b) Two facts not in question.** Presentation score, immune-rich tissues **2.234** (n=16) > all tissues
**1.483** (n=155) > CNS **0.894** (n=11). **Control passes.**

---

## 3. K3-pr-A / K3-pr-B — necessity, at protein level

**Silence alone flags 17 of 50 pairs = 34.0%.** K3-pr-B (the kill) does **not** fire — it would have
required protein-level presentation to be adequate essentially everywhere, and it is not.

The flagged set is dominated by precisely the compartments the owner named:

| Flagged (bottom-quartile presentation) | score |
|---|---|
| breast adipocytes | 0.25 |
| cerebral cortex **glial cells** | 0.50 |
| caudate glial cells · cerebellum granular & molecular layer · cortex neuropil · **cardiomyocytes** · hippocampus glial cells · ovarian stroma · pancreas exocrine · **skeletal myocytes** · smooth muscle | 0.75 |
| cerebellum **Purkinje cells** · cortex **neuronal cells** · hippocampus **neuronal cells** · **hepatocytes** · peripheral nerve | 1.00 |

Neurons, glia, Purkinje cells, hepatocytes, cardiomyocytes, muscle, peripheral nerve — **the owner's
specificity worry is not hypothetical, and it is larger at protein level than transcript data suggested.**

---

## 4. K3-pr-C — the sufficiency re-test, and K3-pr-D — the NOT-gates

### 4a. What the AND-gate does at the matched cut

**1 of 50 pairs = 2.00% attacked** — one cell type, as in Sim 12's bulk run (1/54 = 1.9%), and well below
Sim 15's single-cell share (8/155 = 5.2%).

**And the two night-4 survivors do not replicate:**

| Night-4 kill-firing type | Protein-level result |
|---|---|
| **cardiomyocytes** | presentation 0.75 → **silent**, but stress_max **0.0** → **NOT attacked** (same for skeletal myocytes) |
| **oesophageal basal cells** | presentation 1.25 (oesophagus) / 1.50 (oral mucosa) / 2.25 (tonsil) / 1.25 (vagina) → **not even silent** at the matched cut |

### 4b. But the row does not get rescued, because of what replaced them

**The one attacked cell type at the matched cut is `hippocampus / neuronal cells`** (presentation 1.00,
*ULBP* stress 1.0 = `Low`). Across the sweep:

| min markers | cut | n pairs | silence alone | AND-gate | attacked cell types |
|---|---|---|---|---|---|
| ≥2 | p15 | 116 | 26 (22.4%) | 1 (0.86%) | **caudate neurons** |
| ≥2 | p25 | 116 | 33 (28.4%) | 3 (2.59%) | **caudate neurons**, **hippocampal neurons**, ovarian follicle cells |
| ≥2 | p35 | 116 | 49 (42.2%) | 6 (5.17%) | + oesophageal & vaginal squamous, Leydig cells |
| ≥3 | p15 | 61 | 13 (21.3%) | 1 (1.64%) | **caudate neurons** |
| ≥3 | p25 | 61 | 18 (29.5%) | 2 (3.28%) | **caudate + hippocampal neurons** |
| ≥3 | p35 | 61 | 23 (37.7%) | 4 (6.56%) | + oesophageal & vaginal squamous |
| ≥4 | p15 | 50 | 12 (24.0%) | 0 (0.00%) | — |
| **≥4** | **p25** | **50** | **17 (34.0%)** | **1 (2.00%)** | **hippocampal neurons** |
| ≥4 | p35 | 50 | 22 (44.0%) | 3 (6.00%) | + oesophageal & vaginal squamous |

**A neuron is in the attacked set at every single setting where the set is non-empty.** The night-4
oesophageal finding also returns at the loosest cut, so it was not wrong — it was cut-sensitive.

### 4c. K3-pr-D — the NOT-gates fail, exactly as pre-registered

The register predicted this: *"HLA-E is below median in 5 of the 8 survivors, so an HLA-E NOT-gate is
predicted not to rescue them."*

- **HLA-E (NKG2A) rescues 0 of 1.** The attacked hippocampal neurons read HLA-E `Not detected`.
- **CD47 (SIRPα) rescues 0 of 1.** Also `Not detected`.
- **Survives both NOT-gates: `hippocampus / neuronal cells`.**
- At looser cuts the gates rescue **1 of 3** (p25, markers≥2) and **2–3 of 4–6** (p35) — so they do real
  work on the *periphery* of the attacked set, and **never on the neurons.**

**A prediction that was registered in advance and then came true is the most load-bearing thing in this
file.** It also means the obvious engineering fix — bolt an inhibitory NOT-gate onto the AND-gate — does
not solve the specificity problem for the cell type that matters most.

### 4d. Honest accounting of my own criterion

K3-pr-C was pre-registered as: *"if the share is at or below the bulk-transcript share (1.9%) AND neither
of those two is in the attacked quadrant, the night-4 kill was a transcript-level artefact."*

**The second condition is met cleanly. The first is met in substance but not literally: 1/50 = 2.00% is
0.1 percentage points ABOVE the stated 1.9% threshold**, because 1.9% was 1/54 and the denominators differ.
**That threshold was badly specified by me** — comparing shares across different denominators when both
reduce to "one cell type" is a false precision, and the criterion should have been written on counts.
Recording it rather than rounding into compliance. The substantive verdict does not turn on the 0.1pp:
it turns on §4b, where the attacked cell type is a neuron.

**Verdict: `L-W1-K3-suff` is re-opened as the register permitted, and closes again at a similar place.**
0.10 → **0.12**. The *reason* for the kill changes — not cardiomyocytes, but neurons — and the
NOT-gate escape route is now closed too, which is new information that makes the kill more robust rather
than less.

---

## 5. What I could not establish

- ***HLA-A*, *HLA-C*, *NLRC5*, *MICA* and *MICB* are absent from the HPA IHC release.** The presentation
  score rests on *HLA-B*/*B2M*/*TAP1*/*TAP2* and the stress score on *ULBP1*/*ULBP3* alone. Narrower panels
  than Sims 12 and 15. Note the awkward interaction with Sim 17 run the same night: *HLA-B* is the one
  classical class-I gene that **is** in this release, and it is also the one Sim 17 identifies as
  PRC2-repressed — so the protein-level "silence" measured here leans on the allele most likely to be
  epigenetically variable. That cuts both ways and is not resolved.
- **IHC is ordinal, semi-quantitative and antibody-dependent.** Four levels, no quantitation, and
  `Not detected` means "below this antibody's detection threshold", not zero. It measures heavy chain and
  machinery, **never peptide-MHC complexes** — so "surface presentation" is still not directly measured,
  only brought one step closer.
- **n is small where it is cleanest.** 50 pairs at the four-marker setting; the single attacked cell type
  rests on one `Low` *ULBP* call.
- **K1 remains unresolved and still gates the entire L-W1 frame** — does the watchdog engage at all on
  this tumour? It needs immune-infiltrate data that does not exist, so it is **not advanceable in silico**,
  and that is now the third consecutive night saying so. No amount of K3 work substitutes for it.
- **Nothing here concerns this patient's tumour.** Every cell type scored is normal tissue.

---

## 6. Calibrated confidence

| Claim | Night 3 | Night 4 | **Night 5** | Basis |
|---|---|---|---|---|
| `L-W1-K3` — an AND-gate is **NECESSARY**; silence alone is not safe | 0.90 | 0.92 | **0.95** | third independent night, now on **protein** and at cell-type-within-tissue resolution; 21–44% silence-flagged across all nine sweep settings; method control passes |
| `L-W1-K3-suff` — the AND-gate is **SUFFICIENT** for safety | 0.25 | 0.10 (KILLED) | **0.12** | re-opened on protein data as the register permitted, and it closes again: the cardiomyocyte basis does not replicate, but **neurons** are attacked at every non-empty setting and **neither NOT-gate rescues them** |
| Inhibitory NOT-gates (HLA-E, CD47) repair the specificity problem | — | — | **0.10** | 0/1 rescued at the matched cut; they rescue only the periphery of the attacked set, never the neurons — **a pre-registered prediction that came true** |

Confidence is in the computation, not in the biology of this patient's tumour. Evidence tier:
**`Mechanistic`** (real human protein-expression data on normal tissue), unchanged from nights 3–4.

---

## 7. Consequence for the register

`L-W1-K3` now has **three independent nights in the same direction at rising confidence** (0.90 → 0.92 →
0.95), which is the stated bar for **`OWNER-READY`**. Two cautions travel with it and must not be dropped:

1. **What would reach the owner is a NEGATIVE result and a design constraint** — "any rule keyed on silence
   alone would fire on 21–44% of normal human cell types, neurons and hepatocytes among them" — **not a
   therapeutic lead and not something to act on.**
2. **K1 still gates the frame.** If the watchdog never engages on this tumour, the whole
   repeated-encounter premise is misapplied however well-characterised the AND-gate is.

---

*Sim 18, night 5 of the nightly research lane, 2026-12-21. Research simulation only — not medical advice.*
