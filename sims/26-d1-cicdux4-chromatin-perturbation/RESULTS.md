# Sim 26 — the D1 branch gets cell lines and a causal arm: the promoters are open, and the fusion is not what holds the module down

**Night 9 · 2026-12-24 · lane: nightly research · Era B**

> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a
> testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person**
> (`SCOPE.md`, ADR-0028). CIC-DUX4 material is the **D1 branch**, not the index phenotype, which has no
> confirmed fusion.

**Lead under test:** `L-D1-MHCI-chromatin` / **FH-N6.1** (night 6, 0.35) — *on the CIC-DUX4 (D1) branch,
class-I suppression is **transactivator-level, not chromatin-level***.

**Script:** `sim26_d1_chromatin.py` · **Data:** GSE248117, read by HTTP range request (ADR-0027) ·
**Verdict:** `data/sim26_verdict.json` · **Fingerprints:**
`data/sim26_served_object_fingerprints.json`

---

## The three-sentence version

**Night 6's result holds, in a second sample type, and now with a causal arm behind it.** *HLA-B* is the
least-active class-I gene in **0 of 4** CIC-DUX4 cell-line samples — in fact it is the **most**
H3K4me3-marked of the three in all four (K-26-B1 **does not fire; the prediction registered before the
run was borne out**) — and ***NLRC5*'s own promoter is strongly active in 7/7 CIC-DUX4 samples**
(4.5–26.9× vs silent controls at 0.25–1.87), which is what FH-N6.1's reconciliation requires. **But the
causal arm kills the fusion-driven reading**: on siCIC-DUX4 knockdown with two independent siRNAs the
presentation module's H3K27ac **does not rise** (K-26-C1 **FIRES**, medians −0.27 and −0.09), and in one
of the two siRNAs **nothing module-specific happened at all** (K-26-D1 **FIRES**: module −0.270 vs
housekeeping −0.236). **So the module's promoters are chromatin-competent on this branch, and removing
the fusion does not open them further.**

---

## Pre-registered criteria and outcomes

Order fixed in the script docstring before first execution. Both adequacy gates evaluated **first**.

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-26-A1** | dead-assay exclusion: housekeeping promoter median fold < 1.5 | **ALL 24 non-Input TRACKS PASS** (2.1–71.9) |
| **K-26-B1** | *HLA-B* is the least-active class-I gene in a majority of CIC-DUX4 **cell lines** | **does NOT fire — 0/4. Prediction BORNE OUT** |
| **K-26-C0** | siCIC-DUX4 must strip H3K27ac from fusion target loci | **PASSES** (−0.40 / −0.78 raw; −0.47 / −0.39 input-normalised) |
| **K-26-C1** | the presentation module's H3K27ac does **not** rise on knockdown | **FIRES** |
| **K-26-D1** | any module change is not separable from global drift | **FIRES in siQ**, does not fire in siS |
| **K-26-E1** | *NLRC5*'s own promoter is repressed in CIC-DUX4 material | **does NOT fire — 0/7** |

**34 tracks read, 0 failures.** 3 primary tumours (CIC2/3/4) × 4 marks · 2 cell lines (CDS1, CDS2) × 2
replicates × 4 marks · the 3-arm siCIC-DUX4 series (siCTRL / siQ / siS) × 2 marks.

---

## 1. The sample type changed, and night 6's result replicated (K-26-B1)

Night 6 had **three primary tumours and no replicates**. Tonight adds **two cell lines with two
replicates each**, from the superseries night 8 found.

**H3K4me3 promoter fold over each file's own genome mean:**

| Sample | *HLA-A* | *HLA-B* | *HLA-C* | Lowest |
|---|---|---|---|---|
| **CDS1_r1** (cell line) | 3.329 | **5.701** | 2.375 | *HLA-C* |
| **CDS1_r2** (cell line) | 0.058 | **1.295** | 0.800 | *HLA-A* |
| **CDS2_r1** (cell line) | 0.000 | **1.057** | 0.127 | *HLA-A* |
| **CDS2_r2** (cell line) | 0.030 | **1.333** | 0.534 | *HLA-A* |
| CIC2 (tumour, night 6) | 2.698 | 3.177 | 3.726 | *HLA-A* |
| CIC3 (tumour, night 6) | 9.350 | 7.131 | 1.431 | *HLA-C* |
| CIC4 (tumour, night 6) | 8.293 | 13.035 | 18.319 | *HLA-A* |

***HLA-B* is the lowest in 0/4 cell lines and 0/3 tumours — and it is the HIGHEST of the three in all
four cell-line samples.** On the D1 branch, *HLA-B*'s promoter is not the repressed one; **it is the least
repressed one.** This is the exact opposite of the Ewing-line chromatin picture that `L-V34-HLAB` is
`OWNER-READY` on, and it is now seen in **two sample types across seven CIC-DUX4 samples**.

**What this does and does not do to `L-V34-HLAB`:** it does **not** un-promote it. That row's three
qualifying nights are H3K27me3 (repressive) in Ewing lines; this is H3K4me3 (active) in CIC-DUX4
material, so they are not the same measurement. **What it does is make caution 2 on that promotion
concrete for a second time:** the row's biology does not appear to transfer to the branch carrying one of
the two joint-highest posteriors, and this is now the second independent line of evidence saying so
(night 6's tumours; tonight's cell lines).

## 2. *NLRC5*'s own promoter is open — FH-N6.1's requirement is met (K-26-E1)

FH-N6.1's most economical reconciliation was *"the promoters are open and the module is held down by low
NLRC5."* **That requires the transactivator's own promoter to be competent**, which night 6 never checked.

| Sample | *NLRC5* promoter | Silent-control median (*MYOD1*, *ALB*) | Housekeeping median |
|---|---|---|---|
| CIC2 | 5.939 | 0.814 | 45.278 |
| CIC3 | 18.924 | 0.572 | 64.880 |
| CIC4 | 18.350 | 1.868 | 59.113 |
| CDS1_r1 | **26.878** | 0.374 | 71.885 |
| CDS1_r2 | 12.985 | 0.393 | 40.299 |
| CDS2_r1 | 4.485 | 0.453 | 19.429 |
| CDS2_r2 | 6.205 | 0.250 | 37.077 |

**0/7 below the silent controls; every sample is 7–72× above them.** *NLRC5*'s promoter is
chromatin-active on the D1 branch while night 5 found the transcript **−1.96** in CIC-DUX4 primary
tumours and night 8 found it the **lowest** node of the whole module in primary Ewing tumour cells
(3.1% of cells). **An open promoter with a low transcript is exactly the shape FH-N6.1 predicted:
regulation above the chromatin layer.**

## 3. ⚠ The causal arm, and it is the kill (K-26-C1 FIRES)

Nobody in this lane has had a **perturbation** on the D1 branch. GSE248117 supplies one: CDS1 with two
independent siCIC-DUX4 constructs (siQ, siS) against siCTRL, H3K27ac.

**The adequacy gate passed first.** siCIC-DUX4 strips H3K27ac from the fusion's target loci — median
log2 **−0.4035** (siQ) and **−0.7764** (siS) raw, **−0.4660** and **−0.3927** input-normalised, with
*MUC5AC* falling hardest (−1.640 / −1.728) and *ETV5*, *DUSP6*, *CCND2* all down. ⚠ ***ETV4* goes UP in
both** (+0.667 / +1.350), against expectation; the gate passes on the median but the target set is not
uniform, and that is reported rather than smoothed.

**Then the falsifier fired:**

| Gene | siQ log2 | siS log2 |
|---|---|---|
| *HLA-A* | −0.295 | **−1.570** |
| ***HLA-B*** | **+0.289** | **+0.790** |
| *HLA-C* | −0.027 | −0.084 |
| *HLA-E* | −0.128 | −0.038 |
| ***B2M*** | **+0.272** | +0.089 |
| *TAP1* | −0.345 | −0.248 |
| *TAP2* | −0.527 | −0.747 |
| *PSMB8* | −0.499 | −0.232 |
| *PSMB9* | −0.483 | −0.213 |
| ***NLRC5*** | **+0.202** | **+0.155** |
| *CIITA* | −0.388 | +0.874 |
| *IRF1* | −0.245 | −0.090 |
| **MEDIAN** | **−0.270** | **−0.087** |

**Both medians are ≤ 0, so K-26-C1 fires as written: removing the fusion does not de-repress the
presentation module's chromatin.**

⚠ **And K-26-D1 makes even that reading weak, as the pre-registration said it would.** In **siQ** the
module's −0.270 sits against a housekeeping median of **−0.236** — a delta of **−0.034**. **Nothing
module-specific happened in that arm; the whole panel drifted down together** (the Polycomb controls fell
further still, −0.406). In **siS** the module held up *better* than housekeeping (−0.087 vs −0.400,
delta +0.313). **The criterion was written to say that D1 firing wounds C1 regardless of C1's own
arithmetic, and it does: the honest statement is that this arm has weak discriminating power in both
directions.**

**One post-hoc observation, labelled as post-hoc and not pre-registered.** Against that declining
background, **three genes rise in BOTH siRNAs: *HLA-B* (+0.289 / +0.790), *NLRC5* (+0.202 / +0.155) and
*B2M* (+0.272 / +0.089)** — and they are the only three that do. If anything survives this arm it is a
narrow *HLA-B* / *NLRC5* / *B2M* signal rather than a module-wide one. **n = 1 cell line, 1 replicate per
arm, no statistics possible. This is a direction to test, not a result**, and it is recorded here so a
later night cannot claim it post hoc.

## 4. ⚠ The pattern in the context table that I will NOT lean on

The full panel shows classical class-I (*HLA-A/B/C*) at **0.00–5.70** H3K4me3 and **0.00–3.82** H3K27ac
in these samples, while *B2M* reads **42–89**, *TAP1* **10–82**, *HLA-E* **13–47** and *NLRC5* **4–27**.
Read naively that says *the classical heavy chains are the closed part of an otherwise open module* —
which would be a sharper and more interesting claim than FH-N6.1's.

**I am not making that claim, because the most likely explanation is an artefact.** The classical class-I
loci are the **most polymorphic in the genome** and are exactly where reference-based mapping fails;
*HLA-E* is non-classical and far less polymorphic, and it reads high. **"Classical class-I near zero,
HLA-E high" is the signature mappability bias produces.** Sim 20 added `K-M3` for precisely this
confound and **this sim did not re-run it.** The within-sample comparison *among* *HLA-A*/*B*/*C*
(K-26-B1) is partly protected because all three are polymorphic; **the comparison between classical
class-I and *B2M*/*TAP1* is not protected and must not be used.**

---

## What I could not establish

- **Anything about repressive marks on the D1 branch.** GSE248117 has **no H3K27me3 track in any file**,
  and night 8 verified that no repressive-mark chromatin data exists for **any** CIC-DUX4 model in GEO,
  SRA, ArrayExpress/BioStudies or ENCODE. **This is a verified absence, not a search gap — stop listing
  next sources for it.** So the direct comparison with `L-V34-HLAB` remains impossible in principle today.
- **Whether the causal arm means anything.** One cell line, one replicate per arm, no statistics, and a
  drift control that fires in one of the two siRNAs.
- **Transcript or protein.** Everything here is chromatin. Chromatin competence is not expression, and
  neither is surface peptide–MHC — the standing caveat on nights 4–9.
- **Copy number.** A deletion reads as an unmarked locus (Sim 17's *CDKN2A* lesson) and no CNV state was
  screened for CDS1, CDS2 or the three tumours.
- **Mappability at the MHC**, as above — `K-M3` was not re-run.
- **n = 2 cell lines, 3 tumours.** Neither is a cohort.

## Independence and source correlation, disclosed before the run

| Axis | Status vs night 6 |
|---|---|
| **Sample type** | **CHANGED** — cell lines (CDS1, CDS2, with replicates) vs 3 primary tumours |
| **Direction** | **CHANGED** — a perturbation arm, run to falsify the fusion-driven reading |
| **Provider / laboratory** | **NOT changed.** GSE248117 is the **superseries of GSE248040**. Same depositor, same lab |
| **Assay** | **NOT changed** — ChIP-seq, active marks, bigWig |

## ADR-0027 compliance

All 34 tracks were read by **HTTP range request from the served bigWig; no whole file was downloaded, so
no sha256 was computed.** Each track's **served-object fingerprint** — exact per-sample URL, the header
read from the remote object (version, nLevels, nBasesCovered, sumData, sumSquared, min/max) and the
access date — is in `data/sim26_served_object_fingerprints.json`. **No checksum was copied from a landing
page.** Assembly is **GRCh37/hg19**, confirmed from every served header (`chr1 = 249,250,621`,
nBasesCovered 3,234,834,689).

**Normalisation declared:** `mean(interval) / (sumData / nBasesCovered)` per file — fold enrichment over
that file's own genome-wide mean, the method Sim 20 used. Where a matched Input exists, the
**input-normalised** ratio is also computed and both are reported for K-26-C0. **Promoters (TSS ± 2 kb)
are read EXACT; gene bodies are read from the bigWig zoom levels** because several bodies here are
50–95 kb on 300–400 MB served files and exact reads of those made the first attempt unmonitorably slow.
**Only promoter values enter any pre-registered criterion**; bodies are context and are labelled as
zoom-level estimates. **What the normalisation fails to control for:** copy number, MHC mappability, and
the HLA polymorphism confound of §4.

## Red-team pass (ADR-0017)

- **Disconfirm:** the strongest case against §1 is §4 — if mappability depresses the classical class-I
  loci unevenly, the *within*-class-I ranking could be an artefact of which allele each line carries
  rather than of chromatin. **That cannot be excluded without allele-aware mapping**, which is not
  possible from processed bigWigs.
- **Alternative:** the whole D1 picture could reflect these being **cultured lines and bulk tumours of
  different cellularity** rather than a branch difference. The tumours and cell lines agree, which is
  reassuring but is also what shared-laboratory processing would produce.
- **Flip-test:** had *HLA-B* been the lowest in 3/4 cell lines, I would have reported FH-N6.1 as
  sample-type-specific and the Ewing row as transferring. The prediction was written down first, which is
  the only reason that counterfactual is checkable.
- **Steer-audit:** night 8 named this resource and said "active-mark only, same series and laboratory —
  independent on sample type and correlated on provider." That is exactly what it turned out to be, and
  the write-up says so rather than quietly claiming three clean axes.
