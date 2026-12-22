# Sim 20 — `L-V34-HLAB` night 3: the *HLA-B* H3K27me3 mark across 18 Ewing cell lines

**Run 2026-12-22 (night 6).** Research simulation / hypothesis generation only.
**Not medical advice, not a diagnosis, not a testing or treatment recommendation.**

**Script:** `run_sim20.py` (kill criteria pre-registered in its docstring before first execution)
**Part B:** `part_b_cicdux4.py` — GSE248040, the CIC-DUX4 branch (own pre-registered criteria)
**Post-hoc sensitivity:** `sensitivity.py` — labelled post-hoc throughout, never used to revise a verdict
**Data:** `MANIFEST.md` · **Grounding:** `grounding.tsv` · **Entities:** `entities.txt`

---

## One-paragraph summary

**The axis that had never moved, moved — and the lead held.** `L-V34-HLAB` was `CORROBORATED` over two
nights that changed the assay, the laboratory and the peak caller but **never the cell line**: both were
A673. The block was named as tooling rather than data — `GSE176400` carries 18 Ewing cell lines with
histone marks and deposits bigWig only. **pyBigWig 0.3.30 was installed tonight and this is its first
use.** Across **18 Ewing lines**, *HLA-B* is the most H3K27me3-marked classical class-I gene in
**16/18** lines at the gene body and **17/18** at the promoter (paired Wilcoxon **p = 3.8 × 10⁻⁵** against
both *HLA-A* and *HLA-C*). **No pre-registered criterion fired.** A pre-registered cross-night prediction
was **borne out**: SKES1 carries more than twice RDES's *HLA-B* mark (5.80x vs 2.70x), matching Sim 17's
+3.54 vs +1.15 log2 tazemetostat response. **But two post-hoc findings cut against night 5's mechanism
story and are the more important part of this file** — *HLA-B* is **bivalent, not silenced**, and the
peptide-loading machinery **does** carry H3K27me3, which night 5 said it did not.

---

## Why this sim, and what makes it a genuinely independent third night

| Night | Data | Assay | Lab | Peak caller | **Cell line** |
|---|---|---|---|---|---|
| 4 (Sim 14) | ENCODE A673 | ChIP-seq | ENCODE | ENCODE pipeline | **A673** |
| 5 (Sim 17) | GSE291134 | CUT&RUN | independent | MACS2 | **A673** |
| **6 (Sim 20)** | **GSE176400** | **ChIP-seq** | **independent** | **none — continuous signal** | **18 lines** |

The independence axis claimed here is **biological sample** — the one the register named as never having
changed. Night 6 also differs on **method** in a second way that matters: it uses **continuous
fold-enrichment over each file's own genome-wide mean**, not peak calls. That turns out to be the
difference that produced the two corrections below.

### Method note — no 38 GB download

`pyBigWig` reads bigWig over HTTPS by **range request**, so `GSE176400_RAW.tar` (38,163,548,160 bytes)
was **never downloaded**. Only the byte ranges spanning the queried loci were fetched. `MANIFEST.md`
records per-file URLs and bigWig headers instead of whole-file sha256, **and says so explicitly** —
a whole-file checksum would be a claim this sim did not earn.

---

## Pre-registered kill criteria and outcomes

| Criterion | What it tested | Outcome |
|---|---|---|
| **K-M0** pipeline/method control, **evaluated first** | HOX cluster must carry H3K27me3 > 1.5x; *ACTB*/*GAPDH*/*RPL13A* must be H3K27me3 ≤ 1.0x **and** H3K4me3 > 2x | **PASSES** — positive control in **12/18** lines, negative control in **17/18**. Gate opened. **See the honest limitation below: 12/18 is a weak pass and the fault is my choice of control.** |
| **K-M1** the replication kill | *HLA-B* must be the most-marked class-I gene in ≥ 10/18 lines | **Does NOT fire** — **16/18** lines |
| **K-M2** locus artefact | all three class-I genes statistically indistinguishable → region-level, not allele-selective | **Does NOT fire** — **p = 3.81 × 10⁻⁵** for *HLA-B* vs *HLA-A* **and** vs *HLA-C* |
| **K-M3** mappability/polymorphism confound (**new tonight**) | *HLA-B* lowest total coverage **and** its advantage vanishing as a fraction of its own signal | **Does NOT fire** — *HLA-B* has lowest total coverage in only **4/18**, and remains highest as a **fraction of its own total signal in 16/18** |
| **K-M4** pre-registered cross-night prediction | SKES1 should carry more *HLA-B* mark than RDES, per Sim 17's drug response | **BORNE OUT** — SKES1 **5.804x** vs RDES **2.695x** |

---

## The numbers

### Per-line H3K27me3 over the classical class-I genes (fold over each file's genome-wide mean)

| Line | *HLA-A* | *HLA-B* | *HLA-C* | *HLA-B* highest? |
|---|---|---|---|---|
| A673 | 0.034 | **1.879** | 0.132 | YES |
| CHLA10 | 0.018 | **1.147** | 0.547 | YES |
| CHLA25 | 0.045 | **1.555** | 0.204 | YES |
| EW1 | 0.077 | **4.123** | 0.037 | YES |
| EW22 | 0.028 | **5.366** | 2.551 | YES |
| EW24 | 0.003 | 0.003 | 0.003 | **no** |
| EW3 | 0.083 | **5.573** | 2.712 | YES |
| EW7 | 0.000 | **0.514** | 0.066 | YES |
| MHHES1 | 0.098 | **1.123** | 0.013 | YES |
| MIC | −0.000 | **2.770** | 0.256 | YES |
| POE | 0.163 | **3.040** | 0.670 | YES |
| RDES | 0.054 | **2.695** | 1.098 | YES |
| RH1 | 0.006 | 0.005 | 0.028 | **no** |
| SKES1 | 0.375 | **5.804** | 2.348 | YES |
| SKNMC | 0.017 | **2.241** | 0.517 | YES |
| TC106 | 0.029 | **3.066** | 0.436 | YES |
| TC32 | 0.016 | **0.441** | 0.134 | YES |
| TC71 | −0.000 | **3.836** | 0.125 | YES |
| **median** | **0.028** | **2.468** | **0.230** | **16/18** |

### The two "no" lines are dead assays, not counter-examples — but this is a post-hoc judgement

| Line | HOX control | Whole-panel max fold | Class-I A/B/C | Reading |
|---|---|---|---|---|
| EW24 | 1.844x (pass) | **4.648x** | 0.0031 / 0.0031 / 0.0031 | identical to three decimal places across all three genes — no dynamic range at the locus |
| RH1 | **0.016x (FAIL)** | **0.364x** | 0.0056 / 0.0054 / 0.0276 | **no locus in the 22-gene panel is enriched at all** |

Neither line shows *HLA-A* or *HLA-C* above *HLA-B* on real signal; both show **no signal**. **The
pre-registered count stays 16/18** — this table explains the two, it does not remove them.

---

## The two findings that cut against night 5 — the most important part of this file

### 1. *HLA-B* is **BIVALENT**, not silenced

Promoter medians over 18 lines:

| Gene | H3K4me3 | H3K27ac | H3K27me3 | State |
|---|---|---|---|---|
| *HLA-A* | 0.562x | 0.924x | 0.024x | low for everything — **see caveat** |
| *HLA-B* | **10.684x** | 0.710x | **3.634x** | **BIVALENT — active and repressive marks together** |
| *HLA-C* | 16.141x | 2.123x | 0.461x | unambiguously **ACTIVE** |

Nights 4 and 5 described *HLA-B* as carrying H3K27me3 "with zero H3K4me3 and zero H3K27ac" — true of
**A673 peak calls**, but on continuous signal across 18 lines *HLA-B* carries **10.7x H3K4me3 alongside
3.6x H3K27me3**. That is a textbook **bivalent/poised promoter**.

**This is a better fit to the lead, not a worse one.** Bivalent promoters are poised and resolve toward
active when PRC2 is removed — which is precisely what Sim 17 observed when tazemetostat raised *HLA-B*
by +1.15/+3.54 log2. A fully silenced promoter would not be expected to respond that fast. **The
mechanism claim should now read "poised/bivalent and releasable", not "silenced".**

**Caveat, stated rather than buried:** *HLA-A* reads low for **every** mark, which for a gene that should
be active points to poor mappability at *HLA-A* specifically in these samples. **So *HLA-B* vs *HLA-C* is
the cleaner of the two comparisons — and it is the one that holds.** K-M3's fraction-of-own-signal test
was designed for exactly this and did not fire.

### 2. The peptide-loading machinery **does** carry H3K27me3 — contradicting night 5's inference

| Gene | A673 | 18-line median | Lines > 1.5x |
|---|---|---|---|
| *HLA-B* | 1.879 | **2.468** | 12/18 |
| *TAP1* | **6.584** | **3.299** | 11/18 |
| *PSMB8* | **4.049** | **3.143** | 13/18 |
| *PSMB9* | **6.534** | **4.000** | 14/18 |
| *TAP2* | 1.174 | 1.212 | 8/18 |
| *NLRC5* | 3.372 | **1.055** | **6/18** |
| *B2M* | 0.383 | 0.385 | **0/18** |
| *HLA-E* | 0.348 | 0.307 | **0/18** |
| *HLA-A* | 0.034 | 0.028 | **0/18** |
| *HLA-C* | 0.132 | 0.230 | 3/18 |

Night 5 (Sim 17, and the `L-V34-HLAB-spec` row) concluded that *TAP1*/*TAP2*/*PSMB8/9*/*NLRC5* "rise as
much while carrying **no H3K27me3**, so that arm is **indirect**" — most likely via *NLRC5*.

**On continuous signal that is not what the data show, and not even in A673 itself:** *TAP1* reads
**6.584x** and *PSMB9* **6.534x** in A673, *higher* than *HLA-B*'s 1.879x. Night 5's reading rested on
**binary peak calls**, which can and here evidently do miss six-fold continuous enrichment.

**Consequence, stated plainly: the "direct PRC2 arm vs indirect transactivator arm" split that
`L-V34-NLRC5` was built on is not supported by the chromatin data.** Sim 21, run the same night,
tests the other half of that split independently and reaches the same conclusion from expression.

**What survives and is now better supported:** *B2M*, *HLA-E* and *HLA-A* carry **no** H3K27me3 in **any**
of the 18 lines, and *HLA-C* in only 3. So the selectivity *within* the presentation program is real and
sharp — it simply does not fall where night 5 drew the line. **The marked set is
{*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}; the unmarked set is {*HLA-A*, *HLA-C*, *B2M*, *HLA-E*, *NLRC5*}.**

---

---

## Part B — the CIC-DUX4 branch (GSE248040), and it is a NEGATIVE

Three handoffs and `sims/00-INDEX.md` have named `GSE248040` as "the CIC-DUX4 ChIP-seq resource, still
unmined". **It is mined now, and the first result is a verified absence.**

### Finding B0 — GSE248040 contains NO H3K27me3 track. Verified across all 45 files.

Assays present: **H3K27ac · H3K4me1 · H3K4me3 · Input · p300 · DUX4 (MNase)**, plus siCTRL/siQ/siS
H3K27ac. Enumerated from the complete `filelist.txt`, cached as `data/GSE248040_filelist.txt`.

Per **ADR-0026** this is phrased as a claim about a completed search, not about the world: *the series
was fetched and every file enumerated; it carries no repressive-mark track.* **GSE248040 therefore
cannot test whether PRC2 marks *HLA-B* in CIC-DUX4, and should stop being carried as the resource that
would.** The `L-V34-HLAB-fn` block is now **named and verified** rather than open.

### Finding B1 — but it carries active marks on three CIC-DUX4 **primary tumours**, and *HLA-B* is active in all three

`CIC2`, `CIC3`, `CIC4` are **primary tumours** (`tissue: CICn Primary tumor`, `cell type: soft tissue
sarcoma`), not cell lines — verified from sample metadata. `CDS1`/`CDS2` are CIC-DUX4 cell lines.

| Criterion | Outcome |
|---|---|
| **K-C0** active-mark pipeline control, **first** | **PASSES** — housekeeping H3K4me3 22.1x / 29.1x / 34.6x vs HOX 0.50x / 0.46x / 1.44x in CIC2/3/4 |
| **K-C1** the active-mark test | **FIRES** — *HLA-B* is the least-active class-I gene in **0/3** samples, on **all three** assays |
| **K-C2** Input artefact control | Does **not** fire *for HLA-B* — but see the correction below |

H3K4me3 at the promoter, fold over genome mean:

| Sample | *HLA-A* | *HLA-B* | *HLA-C* | Lowest |
|---|---|---|---|---|
| CIC2 | 0.253 | **3.115** | 3.584 | *HLA-A* |
| CIC3 | 0.128 | **6.444** | 1.304 | *HLA-A* |
| CIC4 | 0.373 | **15.569** | 20.411 | *HLA-A* |

**K-C1 fires: *HLA-B* carries robust active chromatin in all three CIC-DUX4 primary tumours.** On this
branch *HLA-B* is **not** the selectively repressed class-I gene — it is active, and comparable to
*HLA-C*. **The Ewing/EWSR1::FLI1 finding does not transfer to the CIC-DUX4 branch on this evidence.**

### A correction to my own K-C2, caught by inspection

K-C2 was written to ask whether **HLA-B** is also lowest in Input. It is not — so as written the
criterion does not fire. **But the finding that actually emerged is about *HLA-A*, and *HLA-A* IS lowest
in Input in 2/3 samples** (CIC3 0.406, CIC4 0.197). So the control as specified tests the wrong gene for
the result that appeared, and **no conclusion about *HLA-A* may be drawn from Part B.** Recorded rather
than re-specified after the fact.

This converges with the main sim's caveat from a completely independent series: ***HLA-A* reads low for
every mark, Input included, in both GSE176400 and GSE248040.** Two series, two tumour types, two
laboratories. The honest conclusion is that ***HLA-A* has a mappability problem in these data and
nothing about *HLA-A* should be concluded from either part.** Every *HLA-A* comparison in nights 4, 5
and 6 inherits this caveat.

### What Part B means when read against `L-D1-MHCI`

Night 5 found CIC-DUX4 primary tumours **MHC-I-low across the whole module** (`L-D1-MHCI`, GSE60740,
*HLA-A* −2.82, *HLA-B* −2.53, *HLA-C* −2.68, *NLRC5* −1.96, all p < 0.005). Part B finds *HLA-B*'s
**chromatin** active in CIC-DUX4 primary tumours. Those are not contradictory — they are measured at
different layers — and the most economical reconciliation is a **forward hypothesis**, tagged
`Theoretical`:

> **FH-N6.1** — On the CIC-DUX4 branch, class-I suppression is **transactivator-level rather than
> chromatin-level**: the promoters remain competent (active marks present) while the module is held
> down by low *NLRC5*. On the Ewing branch it is **chromatin-level** at *HLA-B*.
> **Falsifier:** CIC-DUX4 material showing H3K27me3 over *HLA-B* comparable to the Ewing lines, or
> *NLRC5* restoration failing to raise class-I in a CIC-DUX4 model.
> **Consequence if true:** an EZH2 inhibitor would be the wrong tool on the D1 branch, and that branch
> carries one of the two joint-highest posteriors.

This is a hypothesis generated tonight, on one night, from n = 3 tumours and three assays. **It is not
a finding and must not be reported as one.**

---

## Honest limitations

- **Part B rests on n = 3 primary tumours with no replicates and no CIC-DUX4-negative comparator
  within the series.** The comparison is *between genes within a sample*, which is the only comparison
  the design supports — it cannot say whether class-I as a whole is low in these tumours.
- **K-M0 passed at 12/18, and the six failures are my fault, not the data's.** I chose HOXA9/HOXA10/
  HOXD10/HOXD11 as "canonical PRC2 targets" — but **EWSR1::FLI1 activates parts of the HOXD cluster**,
  so that assumption is unsafe *in this specific lineage*. A control chosen with the lineage in mind
  would have been better. **Sensitivity 1 re-asks the main question on only the 12 lines that passed:
  *HLA-B* highest in 11/12, p = 9.8 × 10⁻⁴ against both comparators** — so the conclusion does not depend
  on the weak lines. Recorded rather than quietly re-specified.
- **No input/IgG track exists in GSE176400.** Normalisation is to each file's own genome-wide mean,
  which controls for sequencing depth but **not** for ChIP efficiency or copy number. A locus in a
  copy-number-amplified region would read high for every mark. **This was not screened** — the same
  weakness night 5 recorded for *CDKN2A* in A673.
- **The MHC is the most polymorphic region in the genome.** Reads from non-reference haplotypes mismap.
  K-M3 was written specifically to test whether this explains the result and it did not fire, but it is
  a *test*, not an elimination — true haplotype-aware mapping would need the raw reads.
- **Everything here is chromatin.** No transcript, no protein, no surface peptide–MHC. The functional
  half is Sim 17's and it is in two EWSR1::FLI1 lines only.
- **All 18 lines are Ewing (EWSR1::ETS).** On the `docs/10` ladder that is **P1 — fusion round-cell
  family**, and this case has **no P0 anchor** (`CASE-BASELINE.md` §5a). **No CIC-DUX4 line appears
  anywhere in this sim.** `GSE248040`, the CIC-DUX4 chromatin series, was examined tonight and
  **carries no H3K27me3 track at all** (H3K27ac / H3K4me1 / H3K4me3 / Input / p300 / DUX4 only) — so it
  cannot close this gap. That is now a named, verified block rather than an unmined resource.
- **Two lines contributed no usable signal** (EW24, RH1), so the effective n is 16, and 12 under the
  stricter QC.
- **No multiple-testing correction** across the 22-locus panel. The two headline p-values are
  3.81 × 10⁻⁵ from a paired Wilcoxon at n = 18, where **3.81 × 10⁻⁵ is near the test's floor** — it means
  near-complete separation, not a precise probability.

## What I could not establish

- Whether *HLA-B* is bivalent in a **CIC-DUX4** cell or tumour. No H3K27me3 data exist for that branch in
  any series located tonight.
- Whether the mark is **functional** in any of these 16 lines. Only RDES and SKES1 have an EZH2i
  expression series (Sim 17), and only those two support the chromatin → response link.
- Whether the *TAP1*/*PSMB8*/*PSMB9* H3K27me3 is at the **promoter** in a way that would control
  transcription, or incidental gene-body signal. Promoter values were computed but the machinery genes
  were not examined promoter-by-promoter with the care the class-I genes received.
- Anything about **copy number** in these 18 lines.

## Red-team pass

- **Disconfirm:** the sharpest disconfirming reading is that *HLA-B* sits in a sub-region of the MHC with
  systematically different mappability. K-M3 was built for it and did not fire; *HLA-C*, 85 kb away and
  comparably polymorphic, is clearly **active** on the same tracks, which a region-wide artefact would not
  produce.
- **Alternative:** the mark could be a passenger of *HLA-B* being lowly expressed rather than a cause.
  Sim 17's EZH2i result is the only thing that argues direction, and it is two lines.
- **Flip test:** if the claim were reversed — "H3K27me3 marks *HLA-A*" — the data would reject it at
  0/18. The assay can clearly distinguish the three genes.
- **Steer audit:** I came in wanting the two A673 nights to replicate and they did, which is when
  overstatement is most likely. The two findings that cut *against* the previous night's mechanism were
  surfaced by post-hoc analyses I chose to run anyway, and they are given more space than the
  confirmation. **K-M3 was added tonight specifically to give the lead a way to fail that nights 4 and 5
  never applied.**

---

*Sim 20, night 6, 2026-12-22. Research simulation only — not medical advice, not a diagnosis.*
