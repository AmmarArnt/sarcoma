# Sim 57 — RESULTS

*Is the transcriptional "DNA repair" signature a DNA-repair instrument?*
V2 Compiler-Protection lane, night 22 (**2027-01-01**), `claude-opus-5`. Sources and checksums:
`MANIFEST.md`. Pre-registration of record: the header of `run_sim57.py`.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis.** The unit of
> analysis is a **disease phenotype, not a person** (`SCOPE.md`, normative). Nothing here recommends,
> times, doses or sequences anything for anybody.

---

## Why this sim exists

This project has arrived at the **same arrest-vs-direct-regulation confound three times, independently**:
night 20's V3 lane on *WEE1* (its rise travels with a p21 rise); `K-54-D1` (a CDK2-inhibitor arrest
signature that did not appear against a 0.90 prior); and night 21's handed HDACi × doxorubicin item
(PMID 43253589, a reanalysis of `GSE218036`), whose authors say the difference *"may therefore reflect
variation in proliferation or cell-cycle arrest at 24 h"* and whose **own E2F-adjusted estimate is −0.253
with a robust interval SPANNING ZERO (−0.516 to +0.010)**.

Rather than re-litigate any one instance, Sim 57 tested **the instrument all three share**.

**Going in, the prior was that `HALLMARK_DNA_REPAIR` would prove proliferation-loaded. It did not. The
result runs against the hypothesis that motivated the sim, and is more useful than the expected one.**

---

## 1. ⚠⚠ The adequacy gate FAILED, was honoured, and was mis-specified in two ways

**`K-57-A0` clause (i), `genes_above_floor >= 15,000`: FAILED at 12,402** genes with median FPKM ≥ 1.0.

> **The 15,000 bar is NOT re-cut, here or anywhere in this night's work.** Fourth consecutive night this
> project has declined to re-cut a failed bar (ADR-0034).

| Clause | Result | Value |
|---|---|---|
| (i) ≥ 15,000 genes above FPKM floor | ⚠ **FAIL** | **12,402** of 56,140 |
| (i) 18 samples, 6 conditions recoverable | PASS | 18 / 18, all six |
| (ii) Hallmark set sizes within ±5 of published | PASS | 150 / 200 / 200, **exact** |
| (iii) ≥ 12,000 BP-annotated symbols | PASS | **17,627** |
| (iv) `GO:0006281` closure ≥ 50 terms | PASS | **75** terms (`GO:0000278`: 121) |
| (v) ≥ 80% set symbols present in matrix | PASS | 0.9867 / 0.9850 / 0.9650 |

**Defect 1 — badly calibrated threshold.** 11,000–14,000 genes at FPKM ≥ 1 is an **ordinary** figure for
one cell line. The bar was set above what the assay could deliver. **That is exactly why it may not be
moved after seeing the number** — a threshold adjusted post hoc measures nothing.

**Defect 2 — mis-specified SCOPE, the more interesting error.** Clause (i) is an **expression-matrix**
clause, yet it gated **Arm B, which reads no expression data at all**. `run_sim57.py`'s header said so
*before* the run: *"Arm B … is a property of the GENE SET and the GO graph and is independent of this cell
line entirely."* Consequently:

- **Arms C and D: `NO CLAIM`.** Numbers disclosed under embargo in §4, **not to be quoted in either
  direction** (precedent: night 21's Sim 55 class-I numbers).
- **Arm B re-run in `run_sim57_armB_scoped.py` under clauses (ii)/(iii)/(iv) only — all three passed on
  their declared thresholds — with every threshold byte-identical.** A **scope** correction, not a
  **threshold** correction. Offered for review, not asserted as self-evidently fine.

⚠ **Same defect class as V4's night-21 clause (v): *"a gate can be too STRICT as well as too lenient."*
Night 21 §9 item 6 said a third night mints an ADR. This is that third night, and the failure has now
appeared in BOTH directions — a calibration problem, not a direction problem.**

---

## 2. `K-57-B1` — DOES NOT FIRE. The confounder bar stopped it.

**Criterion:** *"`HALLMARK_DNA_REPAIR` is a DNA-repair gene set in the sense its name implies."*
**Prior 0.25** — declared **below 0.5** and **designed to fire.**

| Quantity | Value | Bar | Verdict |
|---|---|---|---|
| `HALLMARK_DNA_REPAIR` × `GO:0006281`+desc | **0.2617** (39/149) | **MAGNITUDE** `T1` < 0.40 | **MET** |
| **POSITIVE CONTROL** `G2M_CHECKPOINT` × `GO:0000278`+desc | **0.4091** (81/198) | **CONFOUNDER 1** `T2` ≥ 0.65 | ⚠ **FAILED** |
| Separation (control − repair) | **0.1473** | `T3` ≥ 0.25 | ⚠ **FAILED** |
| `E2F_TARGETS` × `GO:0000278`+desc (reference) | **0.3858** (76/197) | — | — |
| Fold-enrichment vs background (2.502%, 441/17,627) | **10.462×** | **CONFOUNDER 2** `T4` ≥ 2.0 | **MET** |

> **VERDICT: `K-57-B1` DOES NOT FIRE.** Magnitude met; **confounder 1 not survived**. Per the rule written
> before the run, **the DNA-Repair-SPECIFIC claim is WITHHELD.** What the numbers support is the broader,
> weaker statement that **no Hallmark set tested is majority-annotated to the process it is named for**
> (0.26 / 0.39 / 0.41).

⭐⭐ **Had this been written as an existence bar — "is concordance low?" — a false finding would have been
reported tonight.** The magnitude bar fired and the confounder bar caught it. This is night 21 §9 item 6's
instruction doing visible work.

---

## 3. ⭐⭐ What SURVIVES — and it reframes the confound

Two numbers are robust to the gate failure, the estimator choice and the withheld claim, because both are
properties of gene-set membership and the GO graph alone:

1. **`HALLMARK_DNA_REPAIR` is enriched 10.46× for GO DNA-repair genes over background.** **It is not a
   mislabelled set** — just not a *majority*-repair one.
2. ⚠⚠ **Its concordance with MITOTIC CELL CYCLE (`GO:0000278`+desc) is only 0.0738 — 11 of 149 genes.**
   **The set is not secretly a cell-cycle set.**

**Post-hoc descriptive characterisation of the 111 non-GO-repair members** — ⚠ **post-hoc, a DESCRIPTION
and NOT a pre-registered criterion; no verdict rests on it:**

| Annotation (closure) | n / 111 | fraction |
|---|---|---|
| nucleobase-containing compound metabolic (`GO:0006139`) | 76 | 0.685 |
| RNA metabolic (`GO:0016070`) | 51 | 0.459 |
| transcription, DNA-templated (`GO:0006351`) | 38 | 0.342 |
| nucleotide metabolic (`GO:0009117`) | 23 | 0.207 |
| **cell cycle (`GO:0007049`)** | **6** | **0.054** |
| DNA replication (`GO:0006260`) | 5 | 0.045 |
| **mitotic cell cycle (`GO:0000278`)** | **3** | **0.027** |
| no BP annotation at all | 1 (`DCTN4`) | 0.009 |

### The finding

> **The arrest confound CANNOT be a gene-set-MEMBERSHIP artefact.** A signature whose non-repair content
> is RNA/nucleotide metabolism and transcription — not cell-cycle genes — cannot move with arrest
> *because of who is in it*. **Where the confound is real it must run through REGULATION — repair genes
> are E2F targets and S-phase-periodic — and not through composition.**
>
> ⭐⭐ **This kills the obvious remedy: curating a cleaner, GO-verified repair gene set would NOT fix the
> confound, because the GO-verified repair genes are precisely the ones under E2F control.** A **negative
> design constraint**, and the most transferable output of this sim.

⭐⭐ **Independent corroboration, reached from the literature without seeing this computation** (V2's
DNA-Repair specialist, same night, `v22/dna-repair-support.md`): **PMID 25881042** — HR, Fanconi and MMR
genes **peak in S phase**, while NER, direct-repair and NHEJ genes **do not**; **PMID 19417021** — in
soft-tissue sarcoma `PCI-24781` lowers *RAD51* **through an E2F site on the *RAD51* promoter**, so the
"direct" and "arrest" routes **share the same cis-element**. ⚠⚠ **Hence no transcript-level E2F adjustment
can separate them — which is why PMID 43253589's own adjustment yielded an interval spanning zero rather
than a cleaner estimate. That adjustment did not fail; it was structurally incapable of succeeding.**

⚠ **Source-wording correction, carried FORWARD (ADR-0039), not fixed in place:** PMID 43253589's abstract
says the difference *"may therefore reflect"* proliferation or arrest. **It does not "attribute" it.**
Night 21's handoff wording is **stronger than the source**. The paper also **reports no arrest
measurement** — `[VERIFY]` against full text, which was HTTP 403 on night 21 and was **not re-attempted**
here.

---

## 4. Arms C and D — `NO CLAIM`, disclosed under embargo

⚠⚠ **DO NOT QUOTE THESE IN EITHER DIRECTION.** `K-57-A0` clause (i) failed; the bar was not re-cut. They
are published because suppressing computed numbers is itself a defect.

For completeness: **neither would have fired even had the gate passed.**

| Quantity | mean estimator | median estimator | Bar |
|---|---|---|---|
| `r`(DNA_Repair, E2F_Targets), 18 samples | **+0.5115** | **+0.5335** | `T5` ≥ 0.80 — not met |
| `r` on disjoint sets (15 shared genes removed from both) | +0.3059 | +0.2228 | `T5` ≥ 0.80 — not met |
| `r`(DNA_Repair, G2M_Checkpoint) | +0.4821 | +0.4810 | — |
| `r`(DNA_Repair, MYC_Targets_V1) | +0.1701 | +0.1997 | — |
| Arm D divergence, full set | −0.4860 | −0.4785 | — |
| Arm D verified/full ratio | 0.9548 | 1.3004 | `T6` < 0.50 — not met |
| Arm D arrest/full ratio | 0.0501 (opposite sign) | 0.9443 (same sign) | `T8` ≥ 0.50 |

The 15 literally shared genes: `DUT`, `LIG1`, `NME1`, `NUDT21`, `PCNA`, `POLA2`, `POLD1`, `POLD3`,
`POLE4`, `RFC2`, `RFC3`, `RPA2`, `RPA3`, `SSRP1`, `TP53`.

⚠ **Defect 3 of the pre-registration:** the arrest panel is **6 genes** and **the two estimators flatly
disagree on it** (+0.0243 vs −0.4518, opposite signs). **A median over six genes is not a stable
statistic and should not have been declared.** The arrest confounder therefore blocks credit under one
estimator and not the other — **a verdict that flips between two defensible estimators is a non-result**
(the Sim 55 lesson), recorded as one.

---

## 5. Honest limitations

- **Arms C/D:** one cell line, one patient (ADR-0033), **osteosarcoma not round-cell**, transcript not
  function, 24 h, and **doxorubicin — an anthracycline / topo-II poison, NOT an oxazaphosphorine.** They
  **cannot** address the ifosfamide axis the index phenotype is defined by; on that axis the handed item
  is **`UNEXAMINED`, not `UNTOUCHED` and not `UNSUPPORTED`.**
- **Arm B** is cell-line-independent, which is why it is the only arm claimed on — but it is a claim about
  **annotation**, not about biology. **GO is an incomplete, curation-driven resource**; low concordance is
  partly a statement about curation depth. That is exactly what confounder 1 was for, and **confounder 1
  failed**, which is why the specific claim is withheld.
- **`GO:0006281` closure used `is_a` + `part_of` and excluded `regulates`** (declared). A `regulates`-
  inclusive closure would raise every concordance; this was fixed before the run and not tuned.
- **Only PubMed/GEO/MSigDB/GO/EBI were used.** Per ADR-0026 every nil is *"not found in these sources"*,
  never a statement about the world. **Unsearched:** Reactome, KEGG, a `regulates`-inclusive closure, any
  spike-in-normalised dataset, and PMID 43253589's full text (HTTP 403 on night 21, not re-attempted).
- **No CRISPR data were used**, so ADR-0031's Ewing-proxy caveat does not bite here; equally, **nothing in
  this sim is evidence about the CIC branch, which has `n` = 0 CRISPR and 3 lines / 2 patients.**
- **`TE441T` is not used anywhere in this sim**, so its unresolved DepMap-vs-Cellosaurus/CMP label
  conflict (ADR-0032) does not propagate into these numbers.

## 6. Grounding (§5 of `docs/14`)

`python scripts/openmed_ner.py --team v2-lead --text-file entities.txt --format tsv > grounding.tsv` —
**exit 0**, **33 rows** from 40 input lines. ⚠ The tool **merges adjacent input lines into multi-line
spans**, so row count is below line count and some rows carry several entities; one span scored **0.725**,
below the 0.80 floor. **Reported as returned. No score was invented.**
