# Sim 36 — the *NLRC5* perturbation that does exist

**Night 13 · 2026-12-26 · `sims/36-nlrc5-perturbation-functional/`**

> Research simulation and hypothesis generation only. **Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** The unit of analysis is a disease phenotype, not a person
> (`SCOPE.md`, ADR-0028).

---

## 0. The one thing to read

**`L-V34-NLRC5` has carried the same kill criterion since night 6 — *"NLRC5 is not required for the
TAP1/PSMB9 arm"* — and for eleven nights the register recorded it as "STILL never tested". Tonight
it was tested. It did not fire.**

In the one dataset where the perturbation is verifiable — **48-sample, 6-paired-replicate siRNA
knockdown, GSE202852** — knocking *NLRC5* down takes **all nine** class-I module genes down with
**complete sign agreement in 6/6 replicates each**, module median **−0.8307 log₂**, while the
housekeeping panel moves **0.0111** and the module sits at the **0.00th percentile** of 10,000 random
nine-gene panels. *TAP1* **−0.922** and *PSMB9* **−1.038** — literally the two genes the register's
kill criterion names.

**And three things bound it, none of them optional:**

1. **It is not a sarcoma cell, and no *NLRC5* perturbation in a sarcoma model exists in any registry
   searched tonight.** EndoC-βH1 is a pancreatic β-cell line — **P3 at best, arguably P4**. The
   sarcoma-specific claim remains untested; a positive result here does not make it tested.
2. **Only 1 of 4 conditions was evaluable, and the two baseline conditions failed for a reason that
   is itself the finding:** without IFNα, *NLRC5* sits at **0.48–0.69 TPM, below the 1.0 detection
   floor**. You cannot knock down what is not expressed. So what was shown is that *NLRC5* is
   required to **sustain an IFN-induced** class-I module. **`K-36-D1` is NOT EVALUABLE in both
   directions** and the IFN-context question is open.
3. **The ten-line CRISPR arm does not reproduce it and its pre-registered kill `K-36-F1` FIRED
   (1/10 lines).** A post-hoc control (Part D) then found that **an L1000 CRISPR-KO signature does
   not register its own knocked-out gene** — median self-percentile **49.7** across 133 signatures
   and 80 genes, where 50 is what zero sensitivity looks like. **`K-36-F1` stays fired as declared**;
   what it fired on is an arm that cannot verify its own perturbation.

---

## 1. Part A — the search, as a claim about the search (ADR-0026)

Night 12 named three registries never searched for an *NLRC5* perturbation in a sarcoma model. All
three were searched. **31 queries with their exact strings and counts are in
`partA_searches.json`.** Summary:

| Registry | Query | Result |
|---|---|---|
| **ENCODE** | `type=Experiment&target.label=NLRC5` | **total 0** |
| **ENCODE** | `type=Experiment&searchTerm=NLRC5` | **total 0** |
| **ENCODE** | `type=Target&searchTerm=NLRC5` | **total 0** — *NLRC5* is not a registered ENCODE target |
| **ENCODE** | all `shRNA RNA-seq` / all `CRISPR RNA-seq` experiments | **668** / **470** exist — so the absence is of *NLRC5*, not of the assay |
| **ENCODE** | `searchTerm=Ewing` / `searchTerm=sarcoma` | 38 / 34 experiments exist, none an *NLRC5* perturbation |
| **ReMap 2022** | `byTarget/target=NLRC5&taxid=9606` | **HTTP 500**, while the *RFX5* control query returns a full record → **recorded as NOT FOUND BY THIS ENDPOINT, not as a verified absence** |
| **SigCom LINCS (L1000)** | `meta.pert_name = "NLRC5"` | **21 signatures FOUND** — 20 per-well CRISPR-KO CD signatures over **10 cell lines** + 1 mean signature. **No shRNA-knockdown and no overexpression/ORF signature for *NLRC5* was returned.** |
| **SigCom LINCS** | sarcoma lines by name | **A673 present** (200 records returned, **all `Chemical`**) · **U2OS present** · SKNMC, RDES, TC71, SJCRH30, RD, SAOS2, HT1080 **absent**. A combined `A673 × CRISPR Knockout` query returned **HTTP 504** → **named block, not an absence** |
| **GEO (gds)** | `NLRC5 AND (knockdown OR knockout OR siRNA OR shRNA OR overexpression)` | **58** |
| **GEO (gds)** | `NLRC5 AND sarcoma` | **0** |
| **GEO (gds)** | `NLRC5 AND (Ewing OR CIC-DUX4 OR CIC-rearranged OR round cell)` | **0** |
| **GEO (gds)** | `(CRISPR screen) AND (Ewing sarcoma)` / `AND (CIC-DUX4 OR CIC-rearranged)` | **28** / **0** — and a fitness screen cannot test a transcriptional module, which is why these do not answer the question |
| **PubMed** | `NLRC5 AND sarcoma` | **4** · `NLRC5 AND (Ewing OR CIC-DUX4)` → **0** |
| **clue.io** | L1000 level-5 CRISPR (`xpr`) via the clue.io API | **NAMED BLOCK** — account key required; SigCom served the same signatures openly |

**The answer to the eleven-night question, stated as the search supports it:** *NLRC5* has been
perturbed with a transcriptional readout in **eleven human cell contexts** and **none of them is a
sarcoma**. In GEO the string pair "*NLRC5*" and "sarcoma" co-occurs in **zero** series.

One literature pointer worth the next night's attention, `[VERIFY]` (abstract not yet read against a
live full source, ADR-0020): **PMID 41383594**, *"Epigenetic control of antigen presentation failure
in osteosarcoma: from single-cell chromatin maps to therapeutic strategies"* — a **sarcoma** antigen-
presentation paper indexed against *NLRC5*; and **PMID 40820374**, *"Essential Role of NLRC5 in Cancer
Immune Surveillance and Cancer Immunoediting"*. Both PMIDs came back from a live
`scripts/pubmed_fetch.py` query this session (4 PMIDs found, 4 parsed, 0 without abstract).

---

## 2. Part B — GSE202852: the test the register has been waiting for

**EndoC-βH1, siNLRC5 vs siCT, 6 paired biological replicates, 2 × 2 design.** Estimator, pseudocount
(+0.5), detection floor (1.0 TPM) and the threshold's calibration anchor are declared in the script
docstring before the computation (ADR-0030). **Attainable two-sided Wilcoxon p floor at n = 6 is
0.03125** and is printed per leg — a `p < 0.05` bar is reachable here, but only by complete sign
agreement, and every `p = 0.03125` below means exactly that and **not** a precise probability.

### 2.1 The evaluable condition — IFNα, 24 h

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-36-A0** adequacy, **FIRST** | the knockdown must work | **PASSES** — *NLRC5* 26.56 TPM in siCT, **d = −0.5418, p = 0.03125, 6/6 negative** |
| **K-36-A1** housekeeping drift | drift ≥ 0.10 flags the condition | housekeeping median \|d\| = **0.0111** over 7 genes → **T = 0.2000**, no flag |
| **K-36-B1** **THE KILL** | module does **not** fall → FIRES | **DOES NOT FIRE** — module median **−0.8307** vs −T = −0.2000 |
| **K-36-C1** specificity | class-II falls as hard → FIRES | **does not fire** |
| **K-36-E1** reversal | a random panel falls as much → FIRES | **does not fire** — module at the **0.00th percentile** of 10,000 random 9-gene panels (pool n = 15,312) |

**Every class-I gene, every one at the attainable p floor with 6/6 sign agreement:**

| Gene | median d | p | siCT median |
|---|---|---|---|
| *HLA-B* | **−1.3352** | 0.03125 | 1266.1 TPM |
| *PSMB9* | **−1.0383** | 0.03125 | 197.7 |
| *HLA-E* | **−1.0425** | 0.03125 | 819.6 |
| *TAP1* | **−0.9220** | 0.03125 | 345.1 |
| *PSMB8* | **−0.8307** | 0.03125 | 324.3 |
| *HLA-A* | **−0.7882** | 0.03125 | 4759.7 |
| *HLA-C* | **−0.7137** | 0.03125 | 2177.0 |
| *TAP2* | **−0.6107** | 0.03125 | 115.3 |
| *B2M* | **−0.4803** | 0.03125 | 14825.7 |

**It is not a general collapse of the interferon programme.** The IFN non-class-I panel moves
**−0.157** against the module's −0.831: *MX1* −0.131, *OAS1* −0.193, *IFIT1* −0.079, *IRF1* −0.183,
*ISG15* −0.239 (p = 0.4375), and ***STAT1* −0.0118, flat**. The housekeeping panel: *ACTB* **+0.074**,
*GAPDH* −0.049, *TBP* −0.010, *RPLP0* −0.011, *PPIA* −0.008, *HPRT1* +0.012, *SDHA* −0.009.

⚠ **Class-II specificity could barely be tested.** EndoC-βH1 expresses essentially no class II:
*HLA-DRA*, *HLA-DRB1*, *HLA-DPA1*, *HLA-DPB1* at **0.000 TPM**, *HLA-DMA* 0.236, *CIITA* 0.355 — all
below the floor. **Only *CD74* (−0.367) was scorable**, so `K-36-C1` rests on one gene and is a weak
"does not fire", written as one.

### 2.2 The three conditions that are NOT EVALUABLE, and why that is the second finding

| Condition | *NLRC5* in siCT | K-36-A0 | Module median d (reported, **not used for any verdict**) |
|---|---|---|---|
| IFNα 8 h | 81.62 TPM | **FAILS** — d = −0.3403, **p = 0.0625**, 5/6 negative | −0.1690 |
| NT 24 h | **0.483 TPM — BELOW FLOOR** | **FAILS** | −0.2034 |
| NT 8 h | **0.689 TPM — BELOW FLOOR** | **FAILS** | −0.1808 |

**In this cell type *NLRC5* is an interferon-induced gene** (0.5–0.7 TPM at baseline → 26.6–81.6 TPM
under IFNα, a 40–120× induction). **So the baseline arms cannot test the hypothesis at all**: there is
no *NLRC5* to remove. `K-36-D1` is therefore **NOT EVALUABLE** and the question *"is the class-I
module NLRC5-dependent in an IFN-LOW state?"* — which is the state relevant to a tumour with no
established IFN-high microenvironment (**K1, twelfth consecutive night**) — **is not answered tonight
in either direction.**

⚠ The IFNα-8 h failure is a **one-replicate** failure (5/6 instead of 6/6) with a module median that
is clearly negative and gene-level p values at the floor. **It was NOT re-cut** (the declared bar is
p ≤ 0.05 and 0.0625 > 0.05) and the condition is reported as not evaluable, exactly as declared.

---

## 3. Part C — the ten-line CRISPR arm, which fired and then turned out not to be sensitive

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-36-F0** adequacy | signatures parse, module covered, null computable | **PASSES** — 12,327-gene space, **9/9 module genes present**, 15-signature null per line. **And it records up front that *NLRC5* IS ABSENT from the L1000 gene space**, so the self-knockout control cannot be run |
| **K-36-F1** kill | < 7/10 lines below their line-matched 10th percentile | **FIRES — 1/10** |
| **K-36-G1** cross-part | the two parts disagree in direction | **FIRES** |

| Line | disease | module CD median | housekeeping | null p10 (n = 15) | percentile in null |
|---|---|---|---|---|---|
| A375 | melanoma | **−0.00398** | −0.00105 | −0.00397 | 13.3 → **supports** |
| A549 | lung cancer | −0.00511 | −0.00046 | −0.00802 | 20.0 |
| AGS | gastric adenocarcinoma | −0.00300 | −0.00370 | −0.00406 | 20.0 |
| BICR6 | carcinoma | **+0.00654** | −0.00023 | −0.00017 | 80.0 |
| ES2 | ovarian carcinoma | −0.00183 | +0.00139 | −0.00768 | 46.7 |
| HT29 | colon adenocarcinoma | **+0.01135** | −0.00247 | −0.01170 | 80.0 |
| MCF7 | breast adenocarcinoma | +0.00239 | −0.00099 | −0.00457 | 46.7 |
| PC3 | prostate adenocarcinoma | +0.00184 | −0.00075 | −0.00782 | 73.3 |
| U251MG | astrocytoma | −0.00164 | +0.00196 | −0.00330 | 26.7 |
| YAPC | pancreatic carcinoma | +0.00258 | +0.00139 | −0.00789 | 60.0 |

Module median negative in **5/10** lines, two-sided sign test **p = 1.0000**, median across lines
**+0.00010**.

### 3.1 Part D — POST-HOC, NOT PRE-REGISTERED: does an L1000 CRISPR-KO signature register its own knockout?

Part C could not ask this of *NLRC5* (absent from the gene space), but **133 of the 150 line-matched
null signatures knock out a gene that IS in the space, covering 80 distinct genes** — each a free
self-control. Estimator and bars declared in `addendum_sim36_partD.py` before it ran.

* **median self-percentile = 49.7** (50 is what *zero* sensitivity looks like)
* **fraction in the bottom decile = 0.128 (17/133)**, 0.10 expected, one-sided binomial **p = 0.1757**
* **Wilcoxon (self-percentile < 50) p = 0.504**

**An L1000 CRISPR-KO characteristic-direction signature does not detectably place its own knocked-out
gene low in its own distribution.** Two readings, and both are given: (a) the biological one — CRISPR
frameshifts need not reduce the transcript, so a flat self-signal is partly expected; (b) the
methodological one — whichever the cause, **this arm has no demonstrated sensitivity to the
perturbation it is built on**, its module effect sizes (±0.005) sit at the resolution floor of the CD
statistic, and **a negative verdict from it cannot carry weight against a verified knockdown.**

**`K-36-F1` is reported as FIRED, as declared. It is not re-cut and not withdrawn** — the night-12
discipline. What changes is how much it is allowed to mean.

---

## 4. Calibrated confidence

| Claim | Confidence | Conditioned on |
|---|---|---|
| The class-I module depends on *NLRC5* **in an IFN-induced human epithelial/endocrine cell** | **0.85** | one series, one cell line, 6 paired replicates, adequacy gate passed, 9/9 genes at the attainable p floor, 0.00th-percentile null, housekeeping flat |
| The same dependence holds **in a round-cell sarcoma cell** | **no confidence assignable** | **P3/P4 transfer with no sarcoma datapoint of any kind.** Not "likely"; **untested** |
| The dependence holds **in an IFN-LOW state** | **no confidence assignable** | the baseline arms are structurally unable to test it (*NLRC5* below floor) |
| The ten-line CRISPR arm refutes the dependence | **0.10** | `K-36-F1` fired, but Part D shows the arm has no demonstrated sensitivity to its own perturbation |
| **L1000 CRISPR-KO CD signatures do not register their own knocked-out gene** (a constraint on this lane's future use of LINCS) | **0.90** | 133 signatures, 80 genes, median self-percentile 49.7, binomial p = 0.18, Wilcoxon p = 0.50 |

---

## 5. What I could not establish

* **Anything about a sarcoma cell.** No *NLRC5* perturbation in a sarcoma model exists in ENCODE,
  LINCS or GEO as searched tonight. This is the twelfth night in which the sarcoma-specific version of
  an immune claim could not be tested on sarcoma data.
* **Whether the dependence exists without interferon.** *NLRC5* is below the detection floor at
  baseline in EndoC-βH1, so the question cannot be asked in this series.
* **Protein or surface MHC-I.** Everything in Part B is transcript; nothing measures peptide–MHC at
  the cell surface, and the register's claims about immune *visibility* are surface claims.
* **Class-II specificity properly** — one scorable gene (*CD74*).
* **Whether the L1000 null is representative.** The 15-per-line null is a declared first-15 draw in
  API order, not a random sample of the plate.
* **Direction of causation inside the module.** A knockdown shows dependence; it does not show that
  *NLRC5* is the *rate-limiting* node, and nothing here tests whether raising *NLRC5* raises the
  module.
* **The unit of the GSE202852 deposit** is TPM-like but not stated in the supplementary file.

---

## 6. Red-team pass (`sarcoma-pre-output-check`, ADR-0017)

* **Disconfirm.** The strongest disconfirming fact tonight is Part C's `K-36-F1` firing at 1/10, and
  it is reported in the headline rather than in a footnote. The second is that **three of four
  conditions in the arm that did work were NOT EVALUABLE**.
* **Alternative explanation for Part B.** siRNA off-target effects, or a general transcriptional
  effect of transfection, could in principle move a module. Against that: the housekeeping panel moves
  0.011, the IFN non-class-I panel moves 0.157 against the module's 0.831, *STAT1* is flat, and the
  module is at the 0.00th percentile of a 10,000-draw null. It is not a global effect. It remains
  **one cell line and one siRNA pool**, which is the honest residual.
* **Flip test.** If the result had come out the other way — module flat under a verified knockdown —
  this write-up would have reported `L-V34-NLRC5` as mechanistically dead. The criterion was written
  to allow that and the direction was not chosen after seeing the data.
* **Steer audit.** The night's lane was set by night 12's handoff (priority 1), not by a preference
  for a positive result. The one choice that could flatter the lead — reading the non-evaluable
  conditions' negative module medians as support — was declined, and the raise to the parent row was
  deliberately kept small for the reasons in §4.

---

## 7. Threshold and method disclosures from this run

* **The lane's eleventh-nineteenth disclosures continue here.** `K-36-D1` is a criterion that
  **cannot run when the gene it is about is only expressed in one of the two states being compared**
  — a new variety: not a mis-set bar, but a bar whose comparison does not exist in the data.
* **`K-36-C1` rests on a single scorable gene** because the cell type does not express class II. It
  is reported as a weak "does not fire", not as a specificity result.
* **Part D is post-hoc and is labelled post-hoc everywhere it is quoted** — in this file, in
  `sim36_partD_verdict.json` (`"post_hoc": true, "pre_registered": false`) and in the register row.
* **No declared threshold was moved anywhere in this run.**

---

## 8. Files

`fetch_sim36.py` · `partA_search_provenance.py` · `run_sim36.py` ·
`addendum_sim36_partD.py` · `RESULTS.md` · `MANIFEST.md` · `entities.txt` · `grounding.tsv` ·
`run_log.txt` · `run_log_partA.txt` · `run_log_partD.txt` · `partA_searches.json` ·
`sim36_verdict.json` · `sim36_partD_verdict.json` · `provenance.json` (committed copy of the gitignored `data/provenance.json`) · `data/` (gitignored).
