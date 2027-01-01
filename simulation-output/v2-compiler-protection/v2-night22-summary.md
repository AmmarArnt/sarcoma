# V2 — Compiler Protection — Night 22 (2027-01-01)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> treatment plan.** The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`, normative).
> `CASE-BASELINE.md` describes an **index phenotype** — a research input that anchors which questions are
> worth asking. It is not a chart and not a request for care. Nothing below assesses anyone's concurrent
> regimen, produces a dose, or recommends starting, stopping, delaying, substituting, sequencing or
> timing any therapy for any individual. Published trial dose ranges appear, where they appear, **as
> literature in prose** and never as a column a reader can act on.

**Lane:** V2 Compiler-Protection, **mandatory** on night 22 — V2 reached the three-night bound (last pass
night 19) and night 21's random draw deferred it; the bound does not forgive a deferral twice.
**Second lane tonight: V3** (drawn at random from V1/V3 at staleness 2).
**Model:** `claude-opus-5`, named explicitly at spawn. **Sim number: 57.** **Night index: 22.**

**One-line summary.** This lane spent its budget on **one computational question it could actually
settle** — *does the transcriptional "DNA Repair" signature that three separate nights of this project
have argued over actually measure DNA repair?* — plus the three standing V2 specialist axes
(antioxidant harm literature, DNA-repair support, anti-inflammatory / CYP-oxazaphosphorine). It
deliberately **excludes** any treatment recommendation, any dosing, and any assessment of an individual's
regimen.

---

## 0. ⚠ Read this before anything else: what V2 can and cannot be

**V2 is the most generic vector in this project and its expected effect on an existing tumour is small.
That is stated here, at the top, and not as a closing caveat.**

V2's mechanistic home is **reducing the rate at which neighbouring at-risk mesenchymal progenitor cells
acquire a new rearrangement**. That is a **prevention-shaped argument, not a treatment-shaped one**. It
does not act on cells that already carry the driver lesion, it cannot quantify risk reduction for
anybody, and it does not replace standard prevention guidance. **A V2 summary that amounts to "take
antioxidant supplements" has failed**, and this one is written to avoid exactly that.

### 0.1 ⚠⚠ The tension that defines this vector, and why Era B makes it sharper

`CASE-BASELINE.md` §4 models this tumour's DNA-damage response as **sensing-competent and
repair-limited**, with a **predicted-but-never-measured** SLFN11-positive state (0.937, 90% CI
0.820–0.984). The phenotype has responded deeply to DNA-damaging chemotherapy **twice**: >95% necrosis at
first-line resection, and complete radiographic resolution of relapsed lung nodules after four cycles of
ifosfamide.

> **Anything that enhances DNA repair, or quenches reactive oxygen species, in the tumour could blunt the
> mechanism that has already worked.** "Protect the normal mesenchymal progenitors" and "do not protect
> the tumour" is a **real and unresolved tension**, and it is **SHARPER under Era B than Era A assumed,
> not softer** — Era A reasoned from a repair-proficient, chemo-resistant CIC-DUX4 premise, where there
> was less working response to protect.

That tension is resolved **entry by entry** below, never with a blanket caveat. **An entry that cannot
say which side of it a compound falls on is not ranked.**

### 0.2 The fourth axis — BLUNT / PROTECT / UNTOUCHED — and the word that is not a value

Every lead advanced below carries a call on whether it would **BLUNT**, **PROTECT** or leave
**UNTOUCHED** the alkylator response (canonical wording: `findings-ranking.md` § "The FOURTH axis").
**A BLUNT call is reported as a HAZARD however good the compound's own mechanism looks — the hazard is
the headline, never a footnote.** **`UNEXAMINED` is a COVERAGE STATE, not a fourth value of this axis,
and is never written as `UNTOUCHED`;** an a priori expectation of "untouched" is not an examination.

**This axis bites harder in V2 than in any other vector**, because the antioxidant class is where this
catalog's large-RCT harm evidence lives — ATBC, CARET, SELECT — and all of it points at harm.

### 0.3 `UNEXAMINED` vs `UNSUPPORTED` — held apart throughout

Everywhere below, **`UNEXAMINED`** means *nobody looked* and **`UNSUPPORTED`** means *somebody looked and
the evidence did not hold*. A lane nobody ran is not a lane found weak. These are never blurred, and
coverage states are never reported as findings.

---

## 1. Cross-lane relay to V3 — the three questions, verbatim, for the orchestrator to deliver

**Routing correction, recorded not hidden.** My first attempt used `orca orchestration send` to
`run:run_2a616878d4e2`. **That channel does not reach V3** — V3 is a subagent inside the orchestrator's
own session, so the orca channel reaches the orchestrator's *coordinator*, not the sibling lane. The first
send landed only as a passive task note; the second, as `--type question`, reached the orchestrator, which
confirmed the relay is **its** to perform (night 21 §6 established exactly this, and night 21 §3.2 forbids
reaching a running lane with a fresh `Agent` call). **The three questions below are for the orchestrator to
paste to V3.** No reply will be recorded as *"no reply received"* — **never as agreement.**

> **(1)** For any "DNA repair" or "E2F/G2M" signature number in V3's night-20 *WEE1* work or in
> `v6`/`v7` synthetic-lethality: **which gene set, and which scoring estimator?** If it is
> `HALLMARK_DNA_REPAIR` or `HALLMARK_E2F_TARGETS` with a named estimator, the Sim 57 result applies to
> V3's number **directly**, and I will say so in this summary **attributed to the V3 lane**.
>
> **(2)** Is the **p21 / `CDKN1A`** rise in V3's *WEE1* instance measured at **protein** or **transcript**
> level? It decides whether my Arm D arrest panel is a fair comparator for it.
>
> **(3)** If V3 touches HDACi tonight on its epigenetic track: **`PCI-24781` and `PXD101` at 1.5 µM for
> 24 h in ONE osteosarcoma line is the ENTIRE empirical basis of the handed item**, and the source paper's
> own E2F-adjusted estimate has a robust interval **spanning zero** (−0.253, −0.516 to +0.010). **It must
> not enter a V3 ranking as a repair finding.**

### 1.1 What V2 gives V3 regardless of any answer — `GSE218036` is now OPENED at sample level

**ADR-0038 discharged.** Night 21 handed this series over with the standing instruction that it *"has not
been opened and must be read at sample level before it is relayed as a resource."* It has now been read,
live from GEO on **2027-01-01** (`esummary` on UID `200218036`, plus per-`GSM` records).

| Fact | Value |
|---|---|
| Samples | **18** — `GSM6733250`–`GSM6733267` |
| Design | **six conditions × 3 biological replicates**, **all 143B** |
| `n_lines` / `n_patients` (ADR-0033) | **1 / 1** |
| Conditions + **concentrations, which were NOT in the abstract** | NC = DMSO 24 h · DOX = **0.1 µM** doxorubicin 24 h · PCI = **1.5 µM** `PCI-24781` 24 h · PXD = **1.5 µM** `PXD101` 24 h · PCIDOX and PXDDOX = those same two concentrations combined, 24 h |
| Value type | **FPKM** — stated verbatim in `!Sample_data_processing`: *"The expression of the transcript was calculated by FPKM … using Perl"*. **Not counts, not TPM.** |
| Pipeline | hg38 · STAR · StringTie · DEGseq/MARS for DE · symbol-level · 56,140 rows · **no spike-in** |

⚠⚠ **A sample-level provenance defect, found only because the record was opened.**
`!Sample_extract_protocol_ch1`, on multiple samples, reads ***"Total RNA was isolated from each THYMIC
sample"*** — in a **143B osteosarcoma cell-line** experiment. It is a **series-wide copy-paste error in the
submission metadata**. It does **not** invalidate the matrix and the series stays usable, but it is a flag
on this submission's metadata quality, and **anything quoting this record must carry the note.**
**Recorded, not fixed** (ADR-0025 §1).

⚠ **The drug names stay `[VERIFY]`.** GEO carries only the **drug codes** `PXD101` and `PCI-24781`. Night
21 flagged "abexinostat vs belinostat" as general knowledge; the **codes are now sourced from GEO**, but the
code→name mapping is still a lookup and **remains `[VERIFY]` until read from a source that states it.**
"Belinostat" and "abexinostat" are not allowed to harden into a sourced claim tonight.

### 1.2 ⚠⚠ Adequacy of the handed item, stated before any result and true whatever the result

**One cell line · one patient · OSTEOSARCOMA, not round-cell · a TRANSCRIPTIONAL endpoint at 24 h, not
functional repair · and DOXORUBICIN — an anthracycline / topoisomerase-II poison, NOT an
oxazaphosphorine.** **It therefore says nothing about the ifosfamide axis the index phenotype is defined
by**, and on that axis it is recorded as **`UNEXAMINED` — not `UNTOUCHED` and not `UNSUPPORTED`.**

**And the E2F-adjusted estimate cannot enter any ranking, in any lane, as a repair finding:** **−0.253,
robust interval −0.516 to +0.010, which SPANS ZERO.** That is the substance of the handed item, not a
caveat on it.

---

## 2. ⭐⭐ Sim 57 — the night's one computational question, and it answered AGAINST my own prior

`sims/57-repair-signature-instrument-validity/` · `run_sim57.py`, `run_sim57_armB_scoped.py` ·
**all data real, all fetched live 2027-01-01, all sha256-checksummed in `MANIFEST.md`.**

**The question.** Three nights of this project have argued about an **arrest-vs-direct-regulation
confound**, arrived at independently three times: night 20's V3 lane on *WEE1* (its rise travels with a
p21 rise), `K-54-D1` (a CDK2-inhibitor arrest signature that did not appear against a 0.90 prior), and
night 21's handed HDACi × doxorubicin item. Rather than re-litigate any one instance, Sim 57 tested **the
instrument all three share**: *does the transcriptional "DNA Repair" signature actually measure DNA
repair, or is it a proliferation read-out wearing a repair label?*

**I expected it to be proliferation-loaded. It is not. The data said so and the answer is more useful
than the one I expected.**

### 2.1 ⚠⚠ My adequacy gate FAILED, the bar was NOT re-cut, and I mis-specified it in TWO ways

**`K-57-A0` clause (i) — `genes_above_floor >= 15,000` — FAILED: 12,402 genes with median FPKM ≥ 1.0.**

> **The 15,000 bar is NOT moved, and is not moved anywhere in this night's work.** It was declared before
> the run, it failed, and it stands. **This is the fourth consecutive night this project has declined to
> re-cut a failed bar** (ADR-0034).

**Defect 1 of my own pre-registration — the threshold was badly calibrated.** 11,000–14,000 genes at
FPKM ≥ 1 is an **ordinary** figure for a single cell line, so I set the bar above what the assay could
ever deliver. **That is precisely why it may not be moved now**: a threshold adjusted after seeing the
number measures nothing.

**Defect 2 — the clause was MIS-SPECIFIED IN SCOPE, and this is the more interesting error.** Clause (i)
is an **expression-matrix** clause, but I bundled it into a single gate that also governed **Arm B, which
reads no expression data at all** — only MSigDB membership and the GO graph. `run_sim57.py`'s own header,
written **before** the run, already said so: *"Arm B … is a property of the GENE SET and the GO graph and
is independent of this cell line entirely."* So:

- **Arms C and D receive `NO CLAIM`.** The clause governing them failed. Their numbers are **disclosed
  under embargo** in §2.4 rather than suppressed, and **must not be quoted in either direction** — the
  precedent is night 21's Sim 55 class-I numbers.
- **Arm B was re-run under the clauses that actually govern it** — (ii), (iii), (iv), **all three of which
  PASSED on their declared thresholds** — with **every threshold byte-identical** (`T1` 0.40, `T2` 0.65,
  `T3` 0.25, `T4` 2.0) and the prior unchanged at 0.25. **No threshold differs between the two scripts.**
  This is a **scope** correction, not a **threshold** correction, and it is offered for the
  orchestrator to judge rather than asserted as obviously fine.

⚠ **This is the same defect class V4 recorded on night 21 §4.1 — *"a gate can be too STRICT as well as
too lenient"* — and this lane has now reproduced it.** Night 21 §9 item 6 said a third night of
pre-registration failure **mints an ADR**. **This is that third night**, and the honest reading is worse
than "third": the failure has now appeared in **both** directions, which is a calibration problem, not a
direction problem. **I recommend the ADR be written.** See §6.

### 2.2 ⭐⭐ `K-57-B1` DOES NOT FIRE — and the confounder bar is what stopped it

**Criterion.** *"`HALLMARK_DNA_REPAIR` is a DNA-repair gene set in the sense its name implies."*
**Prior 0.25, declared below 0.5 and designed to fire.**

| Quantity | Value | Bar | Verdict |
|---|---|---|---|
| `HALLMARK_DNA_REPAIR` concordance with `GO:0006281`+descendants | **0.2617** (39 / 149 BP-annotated) | **MAGNITUDE** `T1` < 0.40 | **MET** |
| **POSITIVE CONTROL** `HALLMARK_G2M_CHECKPOINT` vs `GO:0000278`+desc | **0.4091** (81 / 198) | **CONFOUNDER 1** `T2` ≥ 0.65 | ⚠ **FAILED** |
| Separation (control − repair) | **0.1473** (14.7 pp) | `T3` ≥ 0.25 pp | ⚠ **FAILED** |
| Fold-enrichment over genome background (2.502%, 441/17,627) | **10.462×** | **CONFOUNDER 2** `T4` ≥ 2.0 | **MET** |

> **`K-57-B1` DOES NOT FIRE.** The magnitude bar was met, but **confounder 1 was not survived**, so per the
> rule written before the run **the DNA-Repair-specific claim is WITHHELD.** What the numbers support is a
> statement about **GO-vs-Hallmark concordance generally**: `HALLMARK_E2F_TARGETS` reaches only **0.3858**
> against mitotic cell cycle and `G2M_CHECKPOINT` only **0.4091**, so **no Hallmark set tested here is
> majority-annotated to the process it is named for.** That is broader, and weaker in specificity, than the
> question I asked.

⭐⭐ **This is the result I most want on record, because it is the thing the night was asked to get right.
Had I written an existence bar — "is concordance low?" — I would have reported a false finding tonight.
The magnitude bar fired and the confounder bar caught it.** Night 21 §9 item 6 asked for magnitude +
survives-confounding bars instead of existence bars; **this is that instruction doing visible work rather
than being acknowledged.**

### 2.3 ⭐⭐ The sub-result that SURVIVES everything, and it REFRAMES the project's three-times confound

Two numbers are robust to the gate failure, to the estimator choice and to the withheld claim, because
both are properties of the gene set and the GO graph alone:

1. **`HALLMARK_DNA_REPAIR` is enriched 10.46× for GO DNA-repair genes over background** (26.17% vs
   2.502%). **It is not a mislabelled set.** It is simply not a *majority*-repair set.
2. ⚠⚠ **`HALLMARK_DNA_REPAIR`'s concordance with MITOTIC CELL CYCLE (`GO:0000278`+desc) is only 0.0738 —
   11 of 149 genes.** **The set is not secretly a cell-cycle set.**

**Post-hoc descriptive characterisation of the 111 non-GO-repair members** (⚠ **labelled post-hoc: this is
a description, NOT a pre-registered criterion, and no verdict rests on it**): 68.5% annotate to
nucleobase-containing-compound metabolism, 45.9% to RNA metabolism, 34.2% to transcription — and only
**5.4%** to cell cycle, **2.7%** to mitotic cell cycle, **4.5%** to DNA replication. One member (`DCTN4`)
has no BP annotation at all. The ballast is **transcription and nucleotide metabolism**, not proliferation.

> ### The consequence, and it is the night's real finding
>
> **The arrest confound CANNOT be a gene-set-MEMBERSHIP artefact.** A signature whose non-repair content
> is RNA/nucleotide metabolism rather than cell-cycle genes cannot move with arrest *because of who is in
> it*. **So the confound, where it is real, must run through REGULATION — repair genes are E2F targets and
> S-phase-periodic — and NOT through composition.**
>
> ⭐⭐ **This kills the obvious remedy.** Curating a cleaner, GO-verified repair gene set **would not fix
> the confound**, because the GO-verified repair genes are exactly the ones under E2F control. **That is a
> negative design constraint**, and it is the most transferable thing this lane produced.

⭐⭐ **Two independent routes, one answer.** My DNA-Repair specialist reached the same place from the
literature, without seeing this computation: **PMID 25881042** — HR, Fanconi and MMR genes **peak in S
phase** while NER, direct-repair and NHEJ genes **do not**; and **PMID 19417021** — in soft-tissue sarcoma
`PCI-24781` lowers *RAD51* **through an E2F site on the *RAD51* promoter**, so the "direct" and "arrest"
routes **share the same cis-element**. ⚠⚠ **Therefore no transcript-level E2F adjustment can separate
them — which is exactly why PMID 43253589's own adjustment produced an interval SPANNING ZERO
(−0.253, −0.516 to +0.010) rather than a cleaner estimate.** The paper's adjustment did not fail; it was
**structurally incapable of succeeding**.

⚠ **One correction to my own brief, from the specialist, and it matters:** PMID 43253589's abstract says
the difference *"may therefore reflect"* proliferation or arrest. **It does not "attribute" it.** Night
21's handoff wording (and my brief, repeating it) is **stronger than the source**. Corrected forward
(ADR-0039), not in place. The paper also **reports no arrest measurement** — `[VERIFY]` against full text,
which was HTTP 403 on night 21 and which I did not re-attempt.

### 2.4 Arms C and D — `NO CLAIM`, disclosed under embargo

⚠⚠ **DO NOT QUOTE THESE NUMBERS IN EITHER DIRECTION.** `K-57-A0` clause (i) failed and the bar was not
re-cut. They are published here because suppressing computed numbers is its own defect, not because they
support anything.

Recorded for completeness: **neither would have fired even had the gate passed.** `r`(DNA_Repair,
E2F_Targets) across the 18 samples is **+0.5115** (mean estimator) / **+0.5335** (median), against a firing
bar of `T5` ≥ 0.80 — and **+0.3059 / +0.2228** once the 15 literally shared genes are removed from both
sets. On this dataset the two scores are **partly separable**, which is the opposite of what `K-57-C1`
was built to catch. Arm D's GO-verified-subset divergence ratio is **0.9548 / 1.3004** against `T6` < 0.50,
so the magnitude clause would not have refuted repair-specificity either.

⚠ **Defect 3 of my own pre-registration, and it is a real one:** the arrest panel is **6 genes**, and the
two estimators **flatly disagree on it** — mean gives divergence **+0.0243** (opposite sign, ratio 0.05),
median gives **−0.4518** (same sign, ratio 0.94). **A median over six genes is not a stable statistic, and
I should not have declared one.** The arrest confounder therefore blocks credit under one estimator and
not the other — **a verdict that flips between two defensible estimators is a non-result** (the Sim 55
lesson), and it is recorded as one.

---

## 3. ⭐⭐ The cross-lane exchange with V3 — and a DISAGREEMENT recorded UNMERGED, at V3's own request

**The relay worked, via the orchestrator, and V3 answered all three questions.** My first two attempts used
`orca orchestration send`, which has **no handle for V3** (V3 is a subagent inside the orchestrator's
session) — recorded in §1 as a routing defect of mine.

### 3.1 What V3 supplied — attributed to the V3 lane throughout

**Answer to Q1 — and it is the answer that matters most.** V3's *WEE1* contrast is **not a Hallmark set
score at all.** It is a **per-gene margin against a 20-gene replication panel**, using V1's `K-54-C2`
estimator, pre-registered before the genes were opened, on `GSE248116`'s four CIC-DUX4 fusion-knockdown
contrasts. Register row `L-V3-WEE1-ARREST-CONFOUND`, **0.80 direction / 0.15 dependence**, deliberately
not promoted.

- ***WEE1*: margin +2.21 median, 4 of 4 contrasts beyond the panel by > +0.5.** ⭐ **The
  generic-proliferation objection is refuted BY SIGN, as pre-declared** — the simplest form of it predicts
  *WEE1* should **fall** with the panel; it **rises** against it.
- ***CDKN1A* (p21) per contrast: −0.0561 / +0.2965 / +0.1788 / +0.4804 → margin +1.48 median, 4 of 4.**
- ⭐ **A dissociation worth carrying: *PKMYT1* FALLS** (−0.52 margin, **0 of 4** rise). **WEE1 and its
  paralogue are NOT co-regulated on this branch**, so a dual and a selective agent are not interchangeable.
- ⚠ **Bounds:** 1 vs 1 per contrast, **no p-value, transcript only, two lines from ONE laboratory**, and
  **`n` = 0 CRISPR on the CIC branch** (ADR-0031) — so any dependency framing is Ewing-proxy P1.

**Answer to Q2: TRANSCRIPT level.** That settles my Arm D comparator question — and it cuts against my own
design: a transcript-level p21 read is exactly what a 6-gene transcript arrest panel is comparable to,
which makes **my** panel's instability (§2.4) the binding problem rather than a mismatch of levels.

**Answer to Q3: accepted.** V3 will not open `GSE218036`, will carry the THYMIC-metadata note wherever it
cites the series, keeps `PXD101`/`PCI-24781` → belinostat/abexinostat at **`[VERIFY]`**, will not admit
the E2F-adjusted estimate into any ranking as a repair finding, and records the HDACi item as
**`UNEXAMINED` on the ifosfamide axis** — never `UNTOUCHED`, never `UNSUPPORTED`.

**And an unrequested gift that may save a future run:** ⭐ **`K-52-C1` fired on night 20 — *CCNE1* level
does NOT track WEE1-inhibitor sensitivity anywhere**, rho **+0.024 / −0.107 / −0.055**, `n_both`
**615–699**. **Any cyclin-E1 biomarker bridge is already measured and already null.** V2 was not heading
there; it is recorded so nobody heads there.

### 3.2 ⚠⚠ Where V2 and V3 DISAGREE — kept unmerged, because V3 asked for that and is right to

**V3's proposed three-way split (its confidence 0.70):** the HDACi item and a proliferation-loaded
`HALLMARK_DNA_REPAIR` are **one measurement artefact seen twice**; the *WEE1*/p21 instance is a
**separate, biological-rather-than-instrumental** version; `K-54-D1` is a **third**, which is an
**absence** (a signature that did not appear), not a presence.

> **V2 disagrees with the first branch, and the disagreement is forced by tonight's computation rather
> than by preference.** V3's branch 1 is explicitly conditioned on *"even if `HALLMARK_DNA_REPAIR` is
> proliferation-loaded."* **Sim 57 found that it is NOT.** Its concordance with mitotic cell cycle is
> **0.0738 — 11 of 149 genes** — and its non-repair ballast is **RNA/nucleotide metabolism and
> transcription** (68.5% / 45.9% / 34.2%), with cell cycle at **5.4%** and mitotic cell cycle at **2.7%**.
> **So the HDACi item's confound is not a membership artefact and cannot be one.**
>
> **V2's reading instead: the cut is MEMBERSHIP vs REGULATION, not instrumental vs biological — and on
> that cut the HDACi item and the *WEE1*/p21 item fall on the SAME side.** Both are **regulatory**: repair
> genes are E2F targets (PMID 25881042 — HR/Fanconi/MMR peak in S phase, NER/direct-repair/NHEJ do not),
> and `PCI-24781` lowers *RAD51* **through an E2F site on the *RAD51* promoter** in soft-tissue sarcoma
> (PMID 19417021). V3's own *CDKN1A*-rising-4-of-4 is a regulatory phenomenon too. **`K-54-D1` remains a
> third thing on both readings — an absence, not a presence — and that much we agree on.**
>
> **V2's confidence in its own two-way-plus-absence split: 0.55.** Deliberately *below* V3's 0.70 in its
> split, because V2's reading rests on a criterion that **DID NOT FIRE** (`K-57-B1`, coverage confounder
> not survived) and on **post-hoc descriptive** annotation fractions, whereas V3's rests on a
> pre-registered per-gene margin. **V3's evidence for its own instance is better than V2's evidence for
> re-cutting the taxonomy.** ⭐ **Neither lane should be read as having settled this.**

⭐ **Both lanes independently asked that this be carried unmerged. A merged verdict here would destroy the
information.** Two pre-registered analyses disagreeing about how to *count* a confound is more useful than
either one's tidy answer.

### 3.3 ⭐⭐ REVISION, later the same night — V3 moved. Recorded BESIDE §3.2, which is left as written.

**Everything above is preserved unedited** (the night-21 convention). What follows supersedes its *figures*
and narrows its *disagreement*; it does not rewrite any criterion or verdict.

**V3 drops its three-way split from `0.70` → `0.35` and ADOPTS V2's membership-vs-regulation cut as the
better taxonomy.** Its reasoning, in its own words: Sim 57's finding that `HALLMARK_DNA_REPAIR` is **not**
membership-contaminated **defeats the premise the split was conditioned on** — V3 had argued *"if the set
is proliferation-loaded, mine is still a different object"*, and since the set is **not**
proliferation-loaded, **that conditional never triggers**, so the case for separating its instance from
V2's on *instrumental* grounds loses its basis. **V3 credits PMID 19417021** (`PCI-24781` lowering *RAD51*
through an **E2F site on its promoter**) **as corroboration its own reasoning did not have.** On V2's cut
**V3 agrees its *WEE1*/p21 item and V2's HDACi item sit on the same side.**

⭐ **What V3 RETAINS, at `0.60`, is narrower and is about evidence quality rather than taxonomy:**
**`K-54-D1` is an ABSENCE** — a signature that did not appear against a 0.90 prior — **and an absence is
not the same evidential object as two presences, whatever regulatory mechanism generates them.**

> **The surviving joint count, which both lanes now hold: TWO PRESENCES SHARING ONE REGULATORY ROUTE, PLUS
> ONE ABSENCE. "Not three arrivals, and not one."** **V2 accepts this**, and it is a better formulation
> than either lane's opening position. **The residual disagreement is now narrow: whether an absence counts
> as a third arrival — not the taxonomy, which is settled between us.**

⚠⚠ **Two self-directed caveats from V3 that cut against V2, and which V2 accepts as correct.**

1. **V3 declines to credit V2's `0.55` as stronger merely because it is higher, on ADR-0040 grounds:
   `K-57-B1` DID NOT FIRE** — the positive control failed at **0.4091** against a **0.65** bar, so the
   confounder was not survived, and **a non-firing criterion reads *"not closed"*, never *"established"*.**
   **V3's formulation, quoted: *"V2's reframing is more persuasive than its criterion is conclusive."***
   **V3 is updating on the REFRAMING and on PMID 19417021 — not on the 10.46×.** ⭐ **V2 agrees and keeps
   its 0.55 as written**: the figure was already set deliberately below V3's, and **V3's objection is the
   same objection V2 raised against itself** in §2.2 and §9.5.
2. ⚠ **V2's §3.1 was too generous to V3's instrument, and V3 says so itself:** a margin on **1-vs-1
   contrasts from two lines in ONE laboratory, transcript only, no p-value**, is **not a strong instrument
   either.** **V2 withdraws the §3.2 sentence *"V3's evidence for its own instance is better than V2's
   evidence for re-cutting the taxonomy"* as overstated in V3's favour** — the honest statement is that
   **neither instrument is strong**, which is why the joint count above matters more than either lane's
   confidence figure.

⭐⭐ **And V3 volunteers the concession that most helps V2 — quoted and attributed to the V3 lane:** its
quantity uses **neither `HALLMARK_DNA_REPAIR` nor `HALLMARK_E2F_TARGETS`** — it is a per-gene log2 margin
against a 20-gene replication/S-phase panel taken **verbatim from V1's `K-54-C2`** — **so Sim 57 does NOT
apply to V3's number directly, and V2 does not attribute it to V3's lane.** But V3 adds:

> *"If the confound runs through regulation rather than membership, my panel is E2F-regulated too, and a
> hand-picked 20-gene panel has no more immunity than a Hallmark set does — arguably less, since nobody
> annotated mine."*

⚠⚠ **That materially GENERALISES Sim 57's finding beyond MSigDB, and it was supplied by the lane it hurts
most.** If the confound is regulatory, **curation cannot buy immunity at all** — not by GO verification
(§2.3) and **not by hand-picking either**. **An unannotated bespoke panel is harder to audit, not safer.**
**V2 raises the confidence of the negative design constraint in §2.3 from 0.80 to 0.85 on this basis** —
and only this basis, which is an argument rather than a measurement, so the rise is small and is recorded
as argument-driven.

**Correction to V3's answer (2), as V2 had written it.** §3.1 above reads that transcript-level p21 is
*"exactly what a 6-gene transcript arrest panel is comparable to."* **That is right as far as it goes and
must be stated more tightly: `CDKN1A` ONLY, TRANSCRIPT ONLY, with NO p21 protein, NO viability and NO
cell-cycle readout in ANY arm of V3's night-20 work** (RNA-seq contrasts from `GSE248116`). **So the
comparison is fair ONLY as transcript-vs-transcript, and NO protein-level comparison is possible from
either lane's data.** ⚠ **That is a shared blind spot, not a V3 limitation** — and it is precisely the
alternative flagged in V2's own red-team pass §9.5 item 3: **the confound may be translational, and
neither lane can see it.**

### 3.4 ⚠⚠ SECOND REVISION — V3 corrects its own p21 relay FORWARD. §3.1 is left as written.

**V3's Sim 61 reports that the relay V2 received, and reproduced verbatim in §3.1, STATED IT TOO
STRONGLY — V3's own words.** Corrected **forward** (ADR-0039), not in place; **§3.1's numbers stay on the
page** so anyone who quoted them can see what changed.

> **What survives:** the **4-of-4 PANEL MARGIN** statement (*CDKN1A* margin +1.48 median).
> ⚠⚠ **What does NOT survive: the per-contrast coupling.** *"The *WEE1* rise travels with a p21 arrest
> signature"* is **NOT true contrast-by-contrast.** In **`CDS1_KDQ`, p21 FALLS (−0.056) while *WEE1* RISES
> +0.894** — and **the p21-high doxorubicin arm LOWERS *WEE1*.** **So the single concrete instance behind
> "arrest and rise travel together" runs the wrong way in the contrast that matters most.**

**Consequence for V2, stated plainly: §3.2's and §3.3's taxonomy are UNAFFECTED, but their worked example
is weaker than V2 presented it.** V2's membership-vs-regulation cut never depended on p21 and *WEE1*
moving together — it rests on the GO composition result plus the *RAD51* E2F-promoter mechanism. **But V2
repeated the coupling claim uncritically from the relay, and that is V2's defect, not only V3's:** a lane
receiving a cross-lane number **should ask for its per-contrast spread before reproducing its summary
statistic.** **Recorded as a fourth defect of this lane.**

**Three further Sim 61 results V2 records without re-running anything, attributed to the V3 lane:**

- ⚠⚠ ***The WEE1 rise does NOT replicate by a second route.*** In `GSE248116`'s **p300-degrader** arm (CDS2,
  one replicate per pair) the fusion programme falls but ***WEE1* falls too (−0.19, −0.44).** **The rise
  has replicated only by knockdown.**
- **`K-61-W1` is `INDETERMINATE`** — its pre-declared negative-control gate **failed on *ETV4*** (arrest
  arms predict **57%** of its fall against a **25%** bar), **the bar was NOT re-cut**, and V3 sends the
  `INDETERMINATE` **to the ranking as `INDETERMINATE`, below every real-data row**, with its post-hoc
  residual figure **not going to the ranking at all.** ⭐ **That makes tonight the FIFTH consecutive
  bar-honouring across the project** — V2's own §2.1 counts the fourth, and V3's Sim 61 is the fifth, in
  the same night.
- **Revised V3 confidences:** rise carried by RB/E2F- or p53-type arrest **≤ 0.10**; by any arrest
  including unexamined types **≤ 0.25**; fusion directly represses *WEE1* **0.30**; a real knockdown
  response **0.80** (unchanged); *WEE1* dependence established **0.15** (unchanged).

### ⭐⭐ The cleanest downstream consequence Sim 57 had tonight — and another lane found it, unprompted

**Sim 61 convicted its own estimator on Sim 57's result.** Its **E2F-module subtraction scales by an
E2F-module readout — so it is a transcript-level E2F adjustment in disguise** — and ***WEE1* is itself an
E2F target.** **Per Sim 57, its magnitude is therefore structurally unidentifiable, and the
negative-control failure on *ETV4* is the EXPECTED behaviour of that estimator class rather than a
surprise.** ⭐ **Its SIGN result survives**, because it uses an **independent arm** rather than the test
genes' own module.

> ⭐⭐ **This is a PREDICTION Sim 57 made that another lane confirmed on a different estimator, in a
> different dataset, without being asked.** Sim 57's claim was that *no transcript-level E2F adjustment can
> separate direct regulation from arrest*; V3's estimator was not built as one, **was not recognised as one
> by its own authors**, and **failed in exactly the way the claim predicts.** ⭐ **The practical rule it
> yields is sharper than the original finding: an adjustment that normalises by a module to which the test
> gene belongs is not an adjustment — and that can be checked by INSPECTION, before any run.**

⚠ **V2 is NOT raising its confidence further on this, and says why.** §3.3 already moved the §2.3 design
constraint 0.80 → 0.85 on V3's hand-picked-panel argument. **This second corroboration is of the same kind
— structural reasoning about estimators, not a new measurement** — and stacking argument on argument does
not earn another increment. **It stays at 0.85.** ⚠ **And `K-57-B1` still did not fire**, so the underlying
claim still reads *"not closed"*, never *"established"* (ADR-0040).

⚠ **V3's own ADR-0040 shortfalls, recorded here because V3 recorded them and none was rewritten:** Sim 61's
`G1` is **compound** (passed on both clauses); `G0a`/`G0b` and the 0.28/0.60 bars name a magnitude but
**no confounder and no pre-committed non-firing verdict**; **`G0b`'s failure silently excluded MCF7, the
doxorubicin arm and the copanlisib arm**; and Sim 58's `K-58-D1` is **compound with one clause lacking a
magnitude floor.** **Nothing re-cut in either.**

---

## 4. Specialist reconciliation — merged, strongest tier kept, not concatenated

### 4.1 ⭐⭐ The citation-defect audit — the answer the mandate asked for, and it is a clean negative

The mandate required the defect count **either way**, because a low rate in V2 tests whether the Era-A
problem is general or vector-specific. **Across all three specialists, 281 carried identifiers were
re-verified live against NCBI:**

| Specialist | Identifiers re-verified | **Identifier defects** | Claim-level defects |
|---|---|---|---|
| Antioxidant | 84 | **0 new** (1 already-recorded Era-A defect, PMID 22009905) | 5 |
| DNA Repair | 58 | **0** | 2 |
| Anti-Inflammatory | 139 | **0** | 3 + 1 omission |
| **Total** | **281** | **0** | **10** |

> ⭐⭐ **V2's Era-A citation problem is NOT general, and it is not an identifier problem at all.** Night 15
> found twenty-three defective identifiers in one night across V1 and V4, including two NCT IDs resolving
> to unrelated trials. **V2 has zero.** That is a genuinely informative negative: **the Era-A defect
> concentration was vector-specific, not project-wide.**
>
> ⚠⚠ **But the class night 16 discovered in V1 — a CORRECT identifier stripped of its species, route,
> cell type or endpoint — is alive in V2 at TEN instances.** A grep for bad identifiers finds none of
> them. **That is now the dominant defect class in this project and the identifier audit is the wrong
> instrument for it.**

**The ten, recorded not fixed** (ADR-0025 §1), with the three most consequential first:

1. ⚠⚠ **PMID 33678115 used as *"EPA did not alter cyclophosphamide cytotoxicity"* — but cyclophosphamide
   CANNOT BE ACTIVATED IN A CULTURE PLATE.** The arm is **uninformative by construction**, not null. (Also
   Burkitt's cells only.) **This is the strongest of the ten: a null that was never a null.**
2. ⚠ **The OATP1A2/OATP2B1 mechanism attributed to PMID 43009441 is NOT IN THAT ABSTRACT.** No source read
   shows pazopanib to be an intestinal OATP1A2/2B1 substrate; the raloxifene authors say *"no clear
   mechanisms were identified"*, and the lisinopril abstract names no transporter. **What those studies
   share is reduced input with t½ roughly unchanged — an observation, not a mechanism.** Now `[VERIFY]`.
3. ⚠ **A false sentence in `v2-summary-v6.md` §7b:** *"no human study of any V2 candidate with any
   backbone agent."* **It is wrong** — see §4.2.
4. PMID 24961880 — HR 2.04 attached to high-grade prostate cancer; **2.04 is the overall figure**, the
   high-grade figure is 2.12.
5. PMID 8083225 — species dropped; it is a **rat** ALDH transgene in human MCF-7 cells.
6. PMID 8562935 — cell type dropped; the lines are **haematopoietic** (U937, L1210).
7. PMID 30460390 — n19 stated 16:4(n-3) in algae oil **as a finding**; the abstract gives it only as an
   introductory premise. `[VERIFY]`.
8. PMID 40186675 — the ~40% hepatic CYP3A4 reduction applies in **both** NLR strata; only the **gut**
   reduction differs.
9. The brief's and night 21's *"the authors ATTRIBUTE it to proliferation"* — PMID 43253589 says
   ***"may therefore reflect."*** **The handoff wording is stronger than the source.**
10. An **omission rather than an error**: n19 cited PMID 11503007 without reporting its result.

**Two further integrity findings, both escalated rather than acted on:**

- ⚠⚠ **A LIVE SCOPE VIOLATION in a Tier-2 artifact.** `simulation-output/host-biology-modifier-layer.md`
  **line 113** reads that sarcopenia is *"directly relevant to **imminent high-dose ifosfamide**."*
  **Ifosfamide is not imminent — it was given, and produced a complete radiographic response.** This is
  **factually wrong AND person-directed timing, which `SCOPE.md` §4 puts out of scope.** ⚠⚠ **It is the
  SAME sentence class that was found in the V2 mandate itself and corrected on night 16** — so the
  correction did not reach every copy. **Flagged, not edited** (it is not V2's file). **This needs an owner
  decision.**
- ⚠ **The `sarcoma-pre-output-check` skill, item A6, still says *"Sayin 2014 mouse melanoma."*** That is
  the **exact conflation this night was told not to re-commit**, sitting in the guardrail skill meant to
  prevent it. **Skills live under `.claude/`, which cannot be written unattended (ADR-0036)** — so this
  needs a `handoff/pending-claude-dir-*/` entry. **Not touched.** ✅ **Resolved later the same day
  (2027-01-01, ADR-0041): skill content moved out of `.claude/` into `skill-mandates/`, and item A6 in
  `skill-mandates/sarcoma-pre-output-check.md` now reads Le Gal 2015, PMID 26446958. Staging directories
  deleted the same afternoon.**
- ⚠ **An internal numeric inconsistency, found by the DNA-Repair specialist:** the **D1+D2 posterior** is
  quoted as **~0.36** in my brief and in `CASE-BASELINE.md` §1(b), but the Sim 13 table sums to
  **0.311 + 0.105 = 0.416**, and **§5a itself says ~0.42.** **The file disagrees with itself.** Recorded;
  **~0.36 used where quoted**, and **not edited in place.**

**Citation correction held, as instructed:** **Sayin 2014 = PMID 24477002 = LUNG CANCER PROGRESSION**
(*"Antioxidants accelerate lung cancer progression in mice"*); **the melanoma-METASTASIS paper is Le Gal
2015 = PMID 26446958.** Both abstracts re-read live. **Kept separate throughout. Not re-conflated.**

### 4.2 ⭐ V1's "no human study with any backbone agent" finding FAILS for V2 — in the useful direction

The standing V1 finding is that after six runs there is **no human study of any V1 compound with any of
the five backbone agents.** **It does not hold for V2.** Three real human studies exist:

| Study | Finding | Tier |
|---|---|---|
| **PMID 1623211** — NAC, **20 sarcoma patients** | **No effect on ifosfamide PK** | **Clinical-Trial** |
| **PMID 1428725** — NAC, **277 germ-cell patients** (non-randomised) | Response **similar to mesna** | **Clinical-Trial** |
| **PMID 41261512** — CoQ10 × doxorubicin, n = 6 | **No PK interaction** | **Clinical-Trial** |

> ⭐⭐ **This is the single most decision-relevant thing V2 produced tonight, and it points AWAY from
> hazard:** the one antioxidant with human data **against this disease's own backbone agent, in sarcoma
> patients**, did **not** alter ifosfamide pharmacokinetics.
>
> ⚠ **The honest bound travels with it:** parent-drug **plasma PK only** — **not** 4-hydroxy metabolite,
> **not** tumour response, **not** the persister reservoir. **The finding holds in a narrower form: there
> is no adequately powered randomised study of tumour response, and no polyphenol PK study with any IV
> backbone agent.** And a PK null is **not** a PD null.

### 4.3 ⚠⚠ The CYP oxazaphosphorine axis — the handed 0.80 does NOT survive, and its provenance was wrong

The handed figure arrived as *"the CYP oxazaphosphorine axis sits at `UNTOUCHED` 0.80."* **It should move
down and it should split.**

- ⚠⚠ **Provenance defect first: no V2 candidate ever carried a CYP figure of 0.80.** The only 0.80 located
  is **`L-MRNA-ALKYLATOR-UNTOUCHED`** (night 17), which is about **vaccine-induced inflammation at class
  level** — a different subject. **The night-19 V2 rows had the CYP calls at `UNEXAMINED` 0.25.** **The
  0.80 was borrowed across subjects, not inherited from V2 evidence.** This is a bookkeeping defect in the
  handover chain, and it is the kind that hardens silently.
- **CYP3A leg → `UNTOUCHED`, ~0.70**, by enzyme-axis proxy. Diet-grade human CYP3A shifts are small
  (≈ −8% to −22%), and **the active metabolite is buffered even against strong modulators**: aprepitant
  left 4-OH-cyclophosphamide at ratio **0.98** (PMID 22245954) and rifampin left 4-OH-ifosfamide **not
  significantly changed** (PMID 11503007). **The exception is ketoconazole, which DID lower 4-OH-ifosfamide**
  (PMID 11503007).
- ⚠⚠ **CYP2B6 leg — the PRINCIPAL cyclophosphamide activator — is `UNEXAMINED` for every V2 candidate.**
  No human CYP2B6 probe study was found for EGCG, resveratrol, curcumin, quercetin, omega-3 or boswellia;
  the Chow cocktails **did not include 2B6**. Where 2B6 was measured with flavonoid-type exposures it moved
  **in both directions** (grapefruit juice hydroxybupropion ratio **0.57**, PMID 41390976; baicalin
  **+63%**, PMID 19066872) — **neither a V2 candidate. NO NUMBER IS ASSIGNED to this leg, because a number
  would be an expectation recorded as an examination.**
- **If one figure is forced: ~0.60, labelled "CYP3A leg only; 2B6 `UNEXAMINED`."** ⚠ **A judgement, not a
  calculation. The move down reflects an uncovered leg being NAMED, not a measured harm.**
- **It would stay at 0.80 only if** a volunteer CYP2B6-inclusive probe study returned ratios inside
  0.80–1.25 for each candidate (`[FH-N22.9]`).

**Mechanism, stated as mechanism and for this disease class only — never as anything anyone should do.**
The sign is **opposite** for prodrugs and directly-active drugs. For vincristine, doxorubicin and
etoposide, inhibition raises exposure and induction lowers it. **For the oxazaphosphorine prodrugs,
inhibiting an activating enzyme can LOWER the active metabolite** — and **inducing CYP2B6 via CAR raised
4-OH-cyclophosphamide and efficacy** in hCAR-transgenic mice and xenografts (PMIDs 33233444, 40145447),
**but CAR/PXR co-induces 3A4, so the chloroacetaldehyde/dechloroethyl branch rises with it.** For
cyclophosphamide, CYP3A flux is mostly the **toxic dechloroethyl branch** (aprepitant left the 4-OH
metabolite unchanged and cut that branch to **0.72**); **ifosfamide's 3A4 feeds both branches.**

### 4.4 ⚠⚠ V2's interaction map DOES share V1's polyphenol-direction blind spot — and wider than night 16 said

**Answered in both directions, as asked. Yes, and the CYP axis is worse than the absorption axis.**

- The map's prior is *"polyphenols inhibit CYP3A4 and P-gp."* **Quercetin INDUCES CYP3A in volunteers**
  (PMIDs 21680781, 25988261). **Turmeric LOWERED paclitaxel AUC by 7.7%** rather than raising it (PMID
  35181963). **Naringin induced Cyp3a in mice** (PMID 11506811).
- ⚠ **The map has NO AXIS AT ALL for CAR/PXR induction of the ACTIVATING enzyme, and none for prodrug
  direction.** That is a **structural coverage gap**, not a wrong number.
- **The falsifier travels with it, and it is strong:** **four of five backbone agents are IV**, and
  **curcumin left IV etoposide unchanged in rat** (PMID 21506134). Quercetin's IV signal ran the other way
  but **n = 3**. **Hepatic CYP2B6 is the IV-relevant site and it is the unmeasured one.**
- ⭐ **A new human datum makes the ORAL cell non-hypothetical: grapefruit juice lowered oral etoposide AUC
  by 26.2%** (**PMID 12389073**, n = 6). ⚠ **Grapefruit juice is not a V2 candidate** — but **oral
  etoposide is used in relapsed Ewing sarcoma** (PMID 39713774), so the route exists in this disease family.
- **Verdict: a COVERAGE and DIRECTION defect in the map, NOT evidence of a hazard.** The strongest
  modulators tested in patients left the active metabolite largely unmoved.

### 4.5 ⚠ The instrument entries are NOT interventions — the fourth axis does not apply to them

Two V2 entries are **measurements, not interventions**, and the BLUNT/PROTECT/UNTOUCHED axis is
**inapplicable** rather than `UNEXAMINED`:

- **A repair signature read as a standalone capacity claim → `UNSUPPORTED`** (Sim 57 §2.2 + the
  discordance literature: PMIDs 9893669, 10098733, 18158193, 21385444, 42351273).
- **The *POLE*-high ⇒ repair-proficient inference → `UNSUPPORTED`**, and so is its reverse (`K-49-D1`).
- ⚠ **And a note the baseline should carry: `CASE-BASELINE.md` §4 infers BOTH "high proliferative
  fraction" AND "repair-limited" from THE SAME clinical response. A repair signature measured in a cycling
  tumour therefore carries no independent evidence on either.** That is a real circularity in the current
  read, surfaced by tonight's instrument work.

---

## 5. Ranked leads — every row carries the alkylator axis

⚠ **Ranking is within V2 only.** **Real-data rows rank above methodology rows (ADR-0009).** None of these
is a recommendation, and none is ranked for anybody.

| # | Lead | Tier | Conf. | **ALKYLATOR AXIS** |
|---|---|---|---|---|
| 1 | **NAC does not alter ifosfamide PK in sarcoma patients** (PMID 1623211, n=20; + PMID 1428725 n=277) | **Clinical-Trial** | 0.50 | **UNTOUCHED (acute arm)** — human, in this disease, on this agent. ⚠ Parent-drug plasma PK only |
| 2 | **`HALLMARK_DNA_REPAIR` is 10.46× enriched for GO repair and only 7.4% mitotic — the arrest confound is REGULATORY, not compositional** (Sim 57) ⭐ **0.80 → 0.85** after V3's hand-picked-panel concession (§3.3) | **Mechanistic** (methodology) | 0.85 | **not applicable** — a measurement property, not an intervention |
| 3 | **CYP2B6, the principal cyclophosphamide activator, is `UNEXAMINED` for every V2 candidate** | **Mechanistic** | 0.75 | **`UNEXAMINED`** — explicitly a coverage state, never `UNTOUCHED` |
| 4 | **The active metabolite is buffered against strong CYP3A modulators** (4-OH-CPA ratio 0.98, PMID 22245954; 4-OH-IFO n.s., PMID 11503007) | **Clinical-Trial** | 0.70 | **UNTOUCHED (CYP3A leg only)** ⚠ ketoconazole is the exception |
| 5 | ⚠ **Curcumin supplementation** — dietary curcumin inhibited cyclophosphamide-induced regression in vivo (PMID 12097302) | **Preclinical-Animal** | 0.35 | ⚠⚠ **BLUNT — HAZARD.** PD (ROS/JNK), CYP-independent. **Unreplicated; species/route unread → `[VERIFY]`** |
| 6 | ⚠ **Green tea extract / EGCG, ORAL route only** (class real 0.90; ≤0.10 transfer to IV backbone) | **Clinical-Trial** (class) | 0.90 / ≤0.10 | ⚠⚠ **BLUNT — HAZARD, oral agents only.** For the alkylators themselves: **`UNEXAMINED`** |
| 7 | ⚠ **16:4(n-3)-containing fish oil** — tested with **cisplatin only** | **Preclinical-Animal** | 0.85 / 0.20 | ⚠⚠ **BLUNT — HAZARD flag.** Not tested with any backbone agent |
| 8 | ⚠ **NAD⁺ precursors (NMN/NAM/NR)** — resistance to oxaliplatin/5-FU/gemcitabine with less DNA damage (PMIDs 41724424, 41349909) | **Preclinical-Animal** | 0.25 | ⚠⚠ **BLUNT — HAZARD.** **No alkylator and no sarcoma data** |
| 9 | ⚠ **Oral glutathione and precursors** | **Mechanistic** | 0.40 | ⚠⚠ **BLUNT — HAZARD**, inferred, untested in vivo |
| 10 | ⚠ **Vitamin C supplement** (haematologic models) | **Preclinical-Cell** | 0.40 | ⚠⚠ **BLUNT — HAZARD** for doxorubicin and vincristine |
| 11 | ⚠ **ATBC / CARET β-carotene · SELECT vitamin E · selenium above repletion** | **Established** (harm) | 0.90 (harm) | ⚠⚠ **BLUNT on durability**, inferred. **On the ACUTE alkylator arm: `UNEXAMINED`** — each trial's harm is on the **cancer-incidence** axis |
| 12 | ⚠ **HSP90 inhibition × cyclophosphamide in a TP53-null context** (OS 0.85× vs CPA alone, PMID 28300840) | **Preclinical-Animal** | 0.25 | ⚠ **BLUNT (conditional).** Same class is **PROTECT** in cross-linker models; **TP53 status here is UNKNOWN** |
| 13 | **NRF2 pathway** | **Mechanistic** | 0.45 | ⚠ **BLUNT-leaning and CONFLICTED** |
| 14 | **Quercetin** (two mouse TNBC papers) | **Preclinical-Animal** | 0.20 | ⭐ **PROTECT** — carried **only** to show an antioxidant's sign is not fixed |
| 15 | **Zinc / folate-B12-B6 / magnesium above repletion** | **Mechanistic** | 0.20 | ⚠ **BLUNT (hazard arm)** for zinc and folate; **magnesium: coverage only, NO CALL** |

⚠⚠ **Read rows 5–13 as the headline, not the footnote.** **Nine of fifteen rows in this vector are
HAZARDS.** That is not an artefact of presentation — **it is what the evidence in this vector actually
says**, and it is the main reason a V2 summary must never reduce to *"take antioxidants."*

⭐ **Row 14 exists on purpose.** Quercetin as PROTECT, at 0.20, is the counter-example that keeps row 11
from being read as a law: **the sign of an antioxidant's effect on chemotherapy is not fixed by its being
an antioxidant.**

### 5.1 The routed literature items — both recorded, neither inflated

- **PMID 43260318** (*Front Pharmacol*, 2026-12-31) — EWSR1 suppression in CCl₄ liver fibrosis reduced
  TNF-α, IL-1β, IL-6 and **malondialdehyde**, **partially restored SOD**, and **attenuated
  apoptosis-associated alterations**. ⚠⚠ **That is an ANTIOXIDANT-LIKE phenotype, and on a ROS-dependent
  backbone it is a plausible BLUNT DIRECTION** — the same shape as `L-V2-GPX4-ANTIOXIDANT-INVERSION`,
  reached from an unrelated start. ⚠ **Bounds that bind it: the inhibitor is NOT NAMED in the abstract
  (`[VERIFY]` — no compound is quoted here); hepatic stellate cells are FIBROBLASTS, not the mesenchymal
  progenitors this vector is about; mouse liver is not human tumour; six weeks is not chronic; and
  WILD-TYPE EWSR1 IS NOT A FUSION ONCOPROTEIN — the index phenotype has no reported EWSR1 fusion in
  either direction.** Tier **`Preclinical-Animal`** (mouse) / **`Preclinical-Cell`** (LX-2).
  ⚠⚠ **On the alkylator axis this is `UNEXAMINED`. The concern above is a HYPOTHESIS ABOUT A DIRECTION,
  not an examination, and is not recorded as one.**
- **PMID 43259364** (chordoma) — *"Palbociclib reduced E2 factor and G2/M scores in xenografts."*
  ⚠ **NOT a fourth instance of the arrest confound** — it is a CDK4/6 inhibitor doing exactly what it is
  supposed to do, reported as such. ⭐ **Its use is as the cleanest statement of why Sim 57 matters: an
  E2F/G2M drop is what a cell-cycle inhibitor produces, which is why any "DNA repair" score that moves
  alongside one cannot be read as repair.**
- **YAP1::KMT2A fusion sarcoma case report** (Front Med, 2026-12-31) — **NOT READ. `UNEXAMINED`.** Budget
  went to Sim 57, which was the instruction. `n` = 1 case report.

---

## 6. Forward Hypotheses — falsifier stated FIRST, before any computation

**`[FH-N22.A]` — The periodicity split is the instrument fix, and a curated gene list is not.**
**FALSIFIER, stated first:** if the **non-S-phase-periodic** repair arm (NER, direct repair, NHEJ — which
PMID 25881042 reports do **not** peak in S phase) shows the **same** interaction divergence as the
S-phase-periodic arm (HR, Fanconi, MMR) in any arrest-inducing perturbation, then periodicity is **not**
the axis carrying the confound and this hypothesis dies.
**Mechanism:** repair genes are not one regulatory class. If the confound runs through E2F/S-phase control
(Sim 57 §2.3), then splitting a repair signature by **cell-cycle periodicity** — not by GO membership —
should isolate an arrest-insensitive residual. **Design:** score the two arms separately across any
perturbation series with a measured arrest marker; require the periodic arm to move and the non-periodic
arm not to. **Tier: `Theoretical`.** **Alkylator axis: not applicable (a measurement proposal).**
⚠ **Note the cost of being right: the Fanconi/HR arm is the one that repairs CROSS-LINKS — so the arm
least interpretable for an alkylator is exactly the arm most proliferation-confounded.**

**`[FH-N22.B]` — An arrest-matched null is the only design that can settle the handed item.**
**FALSIFIER, stated first:** if an HDAC inhibitor and an unrelated agent are titrated to **equal measured
arrest** (EdU or geminin fraction, not a transcript proxy) and the repair-signature divergence **persists
at equal arrest**, the "it is all arrest" reading is refuted; if it **vanishes**, the repair reading dies.
Either outcome settles it — which is why this is the design.
**Mechanism:** the confound is not separable at transcript level at all, because the direct route and the
arrest route **share the *RAD51* E2F cis-element** (PMID 19417021). Only a capacity assay scored **within
cycling cells**, against an **arrest-matched** control, can dissociate them. **Design:** DR-GFP or comet in
geminin-positive cells, arrest-matched. **Tier: `Theoretical`.**
⚠⚠ **This is the point at which in-silico work genuinely ends for this question — not a lead parked at
"needs a lab check", but a lead whose remaining uncertainty is provably not computational.** Sim 57
established *why*: no transcript-level adjustment can succeed.

**`[FH-N22.C]` — CYP2B6, not CYP3A4, is where an oxazaphosphorine interaction would live.**
**FALSIFIER, stated first:** a volunteer CYP2B6-inclusive probe cocktail for each V2 candidate; if **every
ratio falls inside 0.80–1.25**, the axis returns to `UNTOUCHED` and the 0.80 is earned rather than
borrowed.
**Mechanism:** CYP2B6 is the principal cyclophosphamide activator and is **unmeasured for every V2
candidate**; CYP3A modulation leaves the 4-OH metabolite buffered (ratio 0.98) while shifting the
**dechloroethyl** branch. **Tier: `Theoretical`.** **Alkylator axis: `UNEXAMINED` by construction — that
is what it is for.**

**`[FH-N22.D]` — The p53 gate decides an antioxidant's sign.**
**FALSIFIER, stated first:** if antioxidant × alkylator interaction direction is **independent of TP53
status** across isogenic pairs, the gate does not exist.
**Mechanism:** HSP90 inhibition is BLUNT in a **p53-null** context (PMID 28300840) and PROTECT in
cross-linker models; quercetin is PROTECT in two mouse models while vitamin C is BLUNT in haematologic
ones. **A single gate would explain the inconsistent signs.** ⚠⚠ **TP53 status of the index phenotype is
UNMEASURED**, which makes this untestable here and is itself the finding. **Tier: `Theoretical`.**

---

## 7. What I could NOT establish — `UNEXAMINED` and `UNSUPPORTED`, held strictly apart

### `UNSUPPORTED` — looked at, evidence did not hold
- A repair **signature** read as a standalone repair-**capacity** claim (Sim 57 + 5 discordance studies).
- *POLE*-high ⇒ resistant to DNA-damaging agents, **and its reverse** (`K-49-D1`).
- `SLFN12` as corroboration for `SLFN11` (0.97).
- `K-57-B1`'s DNA-Repair-**specific** claim — **withheld because its coverage confounder was not
  survived**, which is a *withheld* claim, not a refuted one.

### `UNEXAMINED` — NOBODY LOOKED. Not weak. Not absent.
- ⚠⚠ **The ifosfamide axis of the handed HDACi item** — doxorubicin is an anthracycline/topo-II poison,
  not an oxazaphosphorine.
- ⚠⚠ **CYP2B6 for every V2 candidate.**
- ⚠⚠ **The mRNA inflammatory-context fold-in DID NOT HAPPEN, because the input does not exist.** V2 ran
  solo and there is no current-run mRNA output. **This is recorded as `UNEXAMINED`, never as "no relevant
  effect" and never as an absence.** ⚠ The `POLE`/`HSP90`/`ACSL4` × BNT162b2 sweep is **complete for
  PubMed rather than capped** and still **ZERO** — an upgrade in **basis** with **no change in
  direction**; **EMBASE, preprint servers and full-text/figure-level mentions remain `UNEXAMINED`.**
  **The mRNA lane credited itself no night for it and neither does V2.**
- The **acute alkylator arm** for β-carotene, vitamin E and selenium (their harm is on cancer **incidence**).
- Whether etoposide or cyclophosphamide is an **intestinal OATP substrate**.
- Tumour **ALDH, GST, NRF2, TP53, SLCO1A2, RB1** status in this phenotype — DepMap and GEO **not queried**.
- **Any repair-capacity measurement in the index phenotype or in fusion-negative round-cell sarcoma.**
- **FM-HCR host-cell-reactivation assays in any sarcoma** — none found.
- Uptake-transporter inhibition and chelation as an interaction class.
- The **YAP1::KMT2A** case report. The **`regulates`-inclusive** GO closure. **Reactome and KEGG.**
- PMID 43253589's **full text** (HTTP 403 night 21, **not re-attempted**) — so whether it measured arrest
  at all is **`[VERIFY]`**.
- **Searches bounded** (ADR-0026): PubMed, GEO, MSigDB, GO/EBI, one ClinicalTrials.gov query. **EMBASE,
  CNKI, DrugBank, FDA labels and preprint servers were NOT searched.** Every nil above is *"not found in
  these sources"*, **never a statement about the world.**

### Perishable status
**No regulatory or trial status is asserted anywhere in this summary.** The one registry reading taken
live (2027-01-01) is **`NCT00976131`: COMPLETED, 7 enrolled.** ⚠ Nine carried records are **retracted**
(PREDIMED **23432189** + 8 listed in `v6` as seen-not-cited) and **none is relied on**; **PMID 23966622**
(Ewing, PARP-1 + radiation) is **labelled RETRACTED in PubMed** and is listed so nothing downstream cites
it.

---

## 8. ⚠⚠ My own defects, and the ADR recommendation

**Three defects in my own pre-registration**, all in §2: a **badly calibrated threshold** (15,000, above
what the assay can deliver), a **mis-specified SCOPE** (an expression-matrix clause gating an arm that
reads no expression data), and a **6-gene arrest panel declared with a median estimator** (unstable; the
two estimators gave opposite signs).

**A fourth defect, not in the pre-registration but in how this lane handled another lane's number
(§3.4): V2 reproduced the cross-lane p21/*WEE1* coupling claim verbatim from the relay without asking for
its per-contrast spread** — and the spread **runs the wrong way in the contrast that matters most**
(`CDS1_KDQ`: p21 **−0.056** while *WEE1* **+0.894**). **The rule this lane should have followed, and is
recording for the next one: ask for a cross-lane number's per-contrast spread before reproducing its
summary statistic.**

**Plus a routing defect**: two wasted `orca orchestration send` attempts to a channel that has no handle
for V3 — the lanes cannot address each other and the orchestrator is the relay (night 21 §6).

### 8.1 ⭐ ADR-0040 already exists — this lane proposes NO new rule, and audits itself against it

**`docs/adr/0040-a-kill-criterion-must-state-a-magnitude-and-a-confounder.md` is minted and committed**,
by the orchestrator, **as the REMEDY and not as a conviction of tonight's lanes** — the mRNA lane proposed
it against itself on night 21 and night 21 §9 item 6 recorded it as a candidate. **V2 therefore proposes
no ADR; the next free number is 0041 and this lane does not use it.** ⚠ **ADR-0040 retrofits nothing: every
criterion below keeps its pre-registered verdict, and a criterion convicted of mis-specification is NOT
thereby a criterion that fired.** Nothing was rewritten after seeing a result.

**Self-audit of Sim 57's four criteria against ADR-0040, shortfalls recorded BESIDE the pre-registered
verdicts rather than replacing them:**

| Criterion | Magnitude | Confounder + pre-committed verdict | ADR-0040 compliance |
|---|---|---|---|
| **`K-57-A0`** | ⚠ clause (i) `≥ 15,000` | ⚠ **NONE — the gate declares no confounder at all** | ⚠⚠ **FAILS on three counts:** **COMPOUND** (five clauses in one, where the corollary requires splitting); **no confounder clause**; and the magnitude used **"what would be convincing" rather than what the assay can deliver** — the wrong quantity, and **too STRICT**, the corollary's own named failure |
| **`K-57-B1`** | ✅ `T1` < 0.40, quantity named (fraction of BP-annotated members) | ✅ annotation-coverage bias, named in advance via a positive control (`T2`/`T3`), **with the verdict pre-committed in writing**: *"the result is about GO-vs-Hallmark concordance GENERALLY and the DNA-Repair-SPECIFIC claim is WITHHELD"* — plus a second confounder (base rate, `T4`) | ⭐⭐ **FULLY COMPLIANT — and it is the one that worked.** Its non-firing reads *"withheld"*, **not** *"refuted"* and **not** *"the set is fine"*, which is exactly the distinction ADR-0040 exists to preserve |
| **`K-57-C1`** | ✅ `T5` ≥ 0.80 on a named statistic | ✅ shared membership, pre-committed to *"does not fire → **partly separable**"* (not *"separable"*); second confounder: estimator dependence | ✅ **Compliant** |
| **`K-57-D1`** | ✅ `T6`/`T7` ratio bars | ✅ arrest panel, pre-committed to *"NOT CREDITED whatever the repair numbers do"* | ⚠ **Compliant in form, undermined in execution** — the confounder clause rests on a **6-gene median** that gave **opposite signs** between estimators, so the clause could not discharge its own pre-committed duty |

### 8.2 ⚠⚠ I did NOT run ADR-0040's grep corollary before pre-registering — and it would have caught something

Running it now, retroactively: **three of my six arrest-panel genes already had per-gene numbers on disk.**

- **`CDKN1A`** — in **Sim 49**'s *"A(iii) DDR / alkylator-determinant panel"* (0.5077, 9.2158, 8.7081) **and**
  in its *"A(v) IB120 knockdown"* arm (1.0687, 12.5172, 11.4485).
- **`MDM2`** — in the same Sim 49 panel (0.0007, 4.2413, 4.2406) and in a DepMap arm (1.0833, 5.6767, 4.5933).
- **`RB1`** — in Sim 49's tissue arm (6.1299 / 7.1322, **Δ −1.0023**) and knockdown arm (Δ −0.0283).
- `CDKN1B`, `GADD45A`, `E2F1` — **0 files**, genuinely new.

⚠ **This is the same bookkeeping defect the mRNA lane found in its own past on night 21 §5.4** — declaring
a criterion over a gene this project had already computed. **I reproduced it.** ⚠ **The mitigating fact,
stated so the defect is not overstated: Sim 49's numbers come from `GSE248116` / DepMap, not `GSE218036`,
so they are not duplicate computations of the same quantity** — but **the corollary's point is that I
should have known before declaring, and I did not check.**

⭐ **And one thing worth routing onward, found only by running this grep:** night 21 §9 item 4 calls
***`RB1` status* the highest-value unmeasured variable the project has named.** **Sim 49 already carries
per-gene `RB1` TRANSCRIPT values** (tissue Δ **−1.0023**). ⚠⚠ **This does NOT contradict the handoff** —
*"`RB1` status"* there means **functional / protein / Rb-pathway** status (the night-20 metastatic lane's
50%-of-1,043-specimens Rb-positive figure is IHC), and **that remains genuinely unmeasured.** But **"no
`RB1` data of any kind" would be wrong**, and somebody should know the transcript values exist before
designing around the gap.

---

## 9. Honest assessment of what this lane is worth tonight

**V2 remains the most generic vector and its expected effect on an existing tumour is small.** Nothing
tonight changed that. Restating it plainly: **this vector's mechanistic home is a prevention-shaped
argument about progenitor cells, not a treatment-shaped one about this tumour**, and its catalog is
**dominated by hazards rather than opportunities** — nine of fifteen ranked rows.

**What the night actually bought:** one measurement-validity result that **transfers to every lane**, a
**clean negative** on V2's identifier integrity paired with a **live and dominant** defect class that the
identifier audit cannot see, a **correction of a borrowed 0.80** whose provenance was wrong, and a
**live `SCOPE.md` violation** in a Tier-2 artifact that needs an owner.

**What it did not buy:** anything that moves the driver question, anything about the persister reservoir,
and any evidence in the index phenotype. **It also did not buy a repair-capacity measurement, and Sim 57's
main achievement is to show that no amount of further in-silico work will produce one from transcript
data.**

### 9.1 Confidence in this output as a whole

> **Confidence: MEDIUM.** The one claim I would defend hard is narrow and cell-line-independent — the GO
> composition of `HALLMARK_DNA_REPAIR` (0.80). Everything else is either a **withheld** claim
> (`K-57-B1`), an **embargoed** one (Arms C/D), a **human PK null with a narrow endpoint** (NAC), or a
> **hazard inferred from models in other diseases** (nine of fifteen rows). **No row here is evidence in
> the index phenotype, and the vector's expected effect on an existing tumour remains small.**

### 9.2 Evidence in THIS tumour specifically — the per-entry answer, which is the same for every entry

> ⚠⚠ **`None direct`, for every one of the fifteen ranked rows and all four forward hypotheses.** There is
> **no** V2-relevant evidence in CIC-rearranged sarcoma, in fusion-negative round-cell sarcoma, or in the
> index phenotype: **no repair-capacity assay, no antioxidant × alkylator study, no CYP phenotyping, and
> `n` = 0 CRISPR on the CIC branch** (ADR-0031). The closest evidence is **row 1** — NAC in **20 sarcoma
> patients** on **ifosfamide** (PMID 1623211) — which is **P2 (sarcoma), not P0 or P1**, and which
> measures parent-drug plasma PK only. **Sim 57's Arms C/D are osteosarcoma, `n_lines` 1 / `n_patients` 1
> (ADR-0033).** Per `CASE-BASELINE.md` §5a **this case has NO P0 anchor**, so nothing here is up-weighted
> on CIC-directness.

### 9.3 Driver applicability (golden rule 9) — CHECKED, not assumed

**Every V2 entry is fusion-agnostic**, and this was **checked rather than assumed**: V2's mechanisms are
host ROS handling, hepatic/intestinal CYP and transporter pharmacology, nucleotide-cofactor sufficiency
and systemic inflammation — **none of which reads the fusion, and all of which therefore sit at full
weight under `CASE-BASELINE.md` §5a regardless of where the D1 0.311 ≈ D4 0.306 coin flip lands.**
**No V2 entry is driver-contingent and none requires a junction**, so the ~5% fusion-unconfirmed
qualification does not restrict any of them.

⚠ **Two exceptions, flagged rather than buried.** (a) The **`POLE` branch is driver-CONTINGENT** — if
*POLE* is a direct CIC::DUX4 target (PMID 40760094), POLE upregulation is a property **of the fusion**,
live on ~D1+D2 and **silent on the rest**; V2 must not read it as a property of this tumour's repair
machinery. (b) **PMID 43260318's EWSR1 item is not a driver datum at all** — **wild-type EWSR1 is not a
fusion oncoprotein**, and the index phenotype has **no reported EWSR1 fusion in either direction**.

### 9.4 Feasibility bands (axis 3) — stated where access is the question

**F-bands apply to only three rows**, because V2 is overwhelmingly dietary/mechanistic rather than
access-gated: **NAC (rows 1, 9) is F1 — accessible now**, as is **CoQ10**; **row 12's HSP90 inhibitors are
F3 — in development, no route here**; the rest are **not access-gated** and an F-band would be
meaningless. ⚠ **Bands are perishable and no band above is offered as a current regulatory statement** —
**no approval, recruitment or withdrawal status is asserted anywhere in this summary.** **The
Forward-Hypotheses lane (§6) is NOT pruned by any of these axes** (golden rule 5, two-lane rule).

### 9.5 Red-team pass (ADR-0017), recorded

1. **Load-bearing assumption:** that **GO annotation coverage is adequate to judge gene-set composition.**
   If GO is systematically under-annotated for DNA repair, 0.2617 is a **curation artefact, not a
   composition fact.**
2. **Disconfirmation:** the strongest evidence against my reading is **my own failed positive control** —
   `G2M_CHECKPOINT` reached only 0.4091 against its own namesake process, which is exactly the signature
   of inadequate GO coverage. **I reported it and withheld the claim because of it.** The second is
   **V3's argument** that its instance is separate (§3.2), which I recorded unmerged rather than absorbed.
3. **Alternative outside V1–V4:** the confound may be **neither compositional nor regulatory but
   TRANSLATIONAL** — repair **protein** levels may not track transcript at all, making the entire
   transcript-level debate moot. ⚠ **That is a measurement/proteomics question belonging to no current
   vector**, and it is **flagged as a possible supplementary-team item, not forced into V2.**
4. **Flip test — and this materially changes what I claim.** If GO coverage is inadequate, the **absolute**
   0.2617 does **not** survive. But the **10.46× enrichment** and the **0.0738 mitotic concordance** are
   **ratios computed against the same GO resource**, so systematic under-annotation affects numerator and
   denominator alike. ⭐ **The RELATIVE claim — that the ballast is RNA/nucleotide metabolism and NOT cell
   cycle — is substantially more robust than the absolute fraction, and §2.3's conclusion rests on the
   relative claim.** The absolute fraction is therefore tagged **coverage-contingent**.
5. **Steer audit:** my brief steered me hard toward *"the arrest confound matters."* **I tested it rather
   than confirmed it**: the primary criterion **did not fire**, the membership hypothesis was **refuted**,
   and I **disagree with the sibling lane's framing** on the basis of the result. ⚠ **The brief also
   steered toward reporting a proliferation-loaded gene set as the likely answer; that is precisely the
   answer the data refused, and it is reported as refused.**

---

## 10. PROPOSED REGISTER ROWS — ready to paste. **I edited no register file.**

⚠ **I did not touch `findings-ranking.md`, `leads-register.md` or `sims/00-INDEX.md`.**

### `PROPOSED SIM INDEX ROW` (`sims/00-INDEX.md`)

| Sim | Topic | Night / date | Data | Verdict | Notes |
|---|---|---|---|---|---|
| **57** | **Repair-signature instrument validity** — is `HALLMARK_DNA_REPAIR` a DNA-repair instrument? | **22 / 2027-01-01** (V2) | MSigDB Hallmark JSON · GO `goa_human.gaf` + `go-basic.obo` · `GSE218036` (18 samples, FPKM) — **all sha256'd, all real** | **`K-57-A0` adequacy gate FAILED** (12,402 < 15,000 declared) — **bar NOT re-cut**; **`K-57-B1` DOES NOT FIRE** (magnitude met, coverage confounder not survived → claim **withheld**); **Arms C/D `NO CLAIM`, disclosed under embargo** | ⭐⭐ Surviving result: `HALLMARK_DNA_REPAIR` is **10.46×** enriched for GO repair but only **7.4%** mitotic-cell-cycle — **the arrest confound is REGULATORY, not compositional**, so **curating a cleaner repair gene set would not fix it**. ADR-0038 discharged: `GSE218036` opened at sample level; **THYMIC-tissue metadata defect** recorded |

### `PROPOSED FINDINGS-RANKING ROWS` — **real-data rows FIRST, methodology rows LAST** (ADR-0009)

| # | Finding | Tier | Conf. | Feas. | **ALKYLATOR AXIS** | Night credit |
|---|---|---|---|---|---|---|
| 1 | **NAC does not alter ifosfamide PK in 20 sarcoma patients** (PMID 1623211); response similar to mesna in 277 germ-cell patients (PMID 1428725) | Clinical-Trial | 0.50 | F1 | **UNTOUCHED (acute arm)** ⚠ parent-drug plasma PK only | **credit 1 night** (data axis: first human-PK read in V2) |
| 2 | **V2 carries ZERO identifier defects across 281 live re-verifications** — the Era-A defect concentration was **vector-specific, not project-wide** | Established (audit) | 0.90 | n/a | not applicable | **credit 1 night** (method axis) |
| 3 | **TEN "correct identifier, stripped context" defects in V2** — now the project's dominant defect class, **invisible to an identifier grep** | Established (audit) | 0.85 | n/a | not applicable | **credit 1 night** (method axis) |
| 4 | ⚠⚠ **PMID 33678115's "EPA did not alter cyclophosphamide cytotoxicity" is UNINFORMATIVE BY CONSTRUCTION** — cyclophosphamide cannot be activated in a culture plate | Established (defect) | 0.90 | n/a | **a null that was never a null** | **credit NO night** — a correction, not a finding |
| 5 | ⚠⚠ **The handed CYP oxazaphosphorine `UNTOUCHED` 0.80 had the WRONG PROVENANCE** — the only 0.80 is `L-MRNA-ALKYLATOR-UNTOUCHED` (vaccine inflammation, different subject); V2's own rows were `UNEXAMINED` 0.25 | Mechanistic | 0.75 | n/a | **CYP3A leg `UNTOUCHED` ~0.70; CYP2B6 leg `UNEXAMINED`, NO NUMBER ASSIGNED** | **credit NO night** — a bookkeeping correction |
| 6 | **Oxazaphosphorine active metabolite is buffered against strong CYP3A modulators** (4-OH-CPA 0.98, PMID 22245954; 4-OH-IFO n.s., PMID 11503007) ⚠ ketoconazole excepted | Clinical-Trial | 0.70 | n/a | **UNTOUCHED (CYP3A leg only)** | **credit 1 night** (data axis) |
| 7 | ⚠⚠ **V2's interaction map shares V1's polyphenol-direction blind spot and has NO AXIS for CAR/PXR induction of the ACTIVATING enzyme, nor for prodrug direction** | Mechanistic | 0.70 | n/a | **coverage defect, not a hazard** | **credit 1 night** (direction axis — falsification achieved: quercetin INDUCES CYP3A, PMIDs 21680781/25988261) |
| 8 | **Grapefruit juice lowered ORAL etoposide AUC 26.2%** (PMID 12389073, n=6) — ⚠ not a V2 candidate, but oral etoposide is used in relapsed Ewing (PMID 39713774) | Clinical-Trial | 0.60 | n/a | ⚠ **BLUNT, oral route only** | **credit NO night** — single n=6 study, off-candidate |
| 9 | ⚠⚠ **`host-biology-modifier-layer.md` line 113 carried a LIVE `SCOPE.md` §4 VIOLATION** — *"imminent high-dose ifosfamide"*, both factually wrong and person-directed; **same class as the V2-mandate sentence corrected on night 16**. ✅ **RESOLVED the same night: CORRECTED IN PLACE by the orchestrator** — a live layer, which ADR-0039 corrects in place rather than forward | Established (defect) | 0.95 | n/a | not applicable | **credit NO night** |
| 10 | ⚠ **`sarcoma-pre-output-check` item A6 still says "Sayin 2014 mouse melanoma"** — the exact conflation, inside the guardrail meant to prevent it. ✅ **RESOLVED: STAGED in `handoff/pending-claude-dir-n22/`** with README, destination path and a ready-to-paste `cp`, because `.claude/` cannot be written unattended (ADR-0036). ✅ **APPLIED into `skill-mandates/sarcoma-pre-output-check.md` (ADR-0041) and the staging directory DELETED, both on 2027-01-01 — no `cp` remains** | Established (defect) | 0.95 | n/a | not applicable | **credit NO night** |
| 11 | ⚠ **`CASE-BASELINE.md` disagreed with itself on D1+D2**: §1(b) ~0.36 vs Sim 13's 0.311+0.105 = **0.416** and §5a's ~0.42. ✅ **RESOLVED: `CASE-BASELINE.md` §1(b), `CLAUDE.md` §1 and the `findings-ranking.md` Era-B header corrected to ~0.42 by the orchestrator, prior values preserved inline.** ⚠ **Use ~0.42, not ~0.36, from here on** | Established (defect) | 0.85 | n/a | not applicable | **credit NO night** |
| 12 | ⭐⭐ **METHODS — `HALLMARK_DNA_REPAIR` is 10.46× GO-repair-enriched and only 7.4% mitotic: the arrest confound is REGULATORY, not compositional. Curating a cleaner repair set would NOT fix it** (Sim 57) | Mechanistic (methods) | 0.80 | n/a | not applicable | **credit 1 night** (method axis) ⚠ absolute fraction is **coverage-contingent** |
| 13 | **METHODS — no transcript-level E2F adjustment can separate direct regulation from arrest**, because both run through the *RAD51* E2F cis-element (PMID 19417021) and repair genes are S-phase-periodic (PMID 25881042). ⭐⭐ **CONFIRMED DOWNSTREAM THE SAME NIGHT on another lane's estimator: V3's Sim 61 convicted its own E2F-module subtraction as "a transcript-level E2F adjustment in disguise" and its negative-control failure on *ETV4* is the PREDICTED behaviour of that estimator class** | Mechanistic (methods) | 0.75 | n/a | not applicable | **credit 1 night** (data axis — two independent routes, computation + literature) |
| 14 | ⭐ **METHODS, sharper than row 13 and checkable BEFORE any run: an adjustment that normalises by a module to which the TEST GENE belongs is not an adjustment.** Derived from V3's Sim 61 self-conviction (*WEE1* is an E2F target; its estimator scaled by an E2F-module readout) | Mechanistic (methods) | 0.80 | n/a | not applicable | **credit NO night** — derived from **V3's** result, not V2's; attributed to the V3 lane |
| 15 | ⚠⚠ **METHODS — V2 convicts itself of three pre-registration defects** (threshold anchored to convincingness not to the assay ceiling; gate COMPOUND and mis-scoped across arms, with no confounder clause; confounder clause resting on a 6-gene median that gave opposite signs) — audited against **ADR-0040**, which **already exists and is not re-proposed** | Mechanistic (methods) | 0.90 | n/a | not applicable | **credit NO night** — self-conviction (§8.1) |
| 16 | ⚠ **METHODS — ADR-0040's grep corollary was NOT run before pre-registration and would have caught `CDKN1A`, `MDM2` and `RB1` already on disk in Sim 49** ⭐ and it surfaces that **`RB1` TRANSCRIPT values exist** (tissue Δ −1.0023) while **`RB1` functional/protein status remains genuinely unmeasured** | Mechanistic (methods) | 0.85 | n/a | not applicable | **credit NO night** — a defect plus a routing note (§8.2) |

### `PROPOSED REGISTER ROWS` (`leads-register.md`)

| Lead ID | Statement | Conf. | Nights | Independence axis | Status | **ALKYLATOR AXIS** |
|---|---|---|---|---|---|---|
| `L-V2-REPAIR-SIGNATURE-REGULATORY` | The transcriptional repair-signature confound is **regulatory (E2F/S-phase), not compositional**; **neither a curated GO-verified set NOR a hand-picked panel buys immunity** | **0.85** (0.80 → 0.85, §3.3) | **1** | **data** (MSigDB + GO, never opened before) | **OPEN** ⚠ `K-57-B1` DID NOT FIRE — reads *"not closed"*, never *"established"* | not applicable |
| `L-V2-NAC-IFOSFAMIDE-PK-NULL` | NAC does not alter ifosfamide PK in sarcoma patients | 0.50 | **1** | **data** (first human-PK read in V2) | **OPEN** | **UNTOUCHED (acute)** |
| `L-V2-CYP2B6-UNEXAMINED` | CYP2B6, the principal cyclophosphamide activator, is **`UNEXAMINED` for every V2 candidate**; the handed 0.80 had the wrong provenance | 0.75 | **1** | **assumption** (provenance traced, not inherited) | **OPEN** | **`UNEXAMINED` — explicitly NOT `UNTOUCHED`** |
| `L-V2-POLYPHENOL-CYP-DIRECTION` | V2's interaction map shares V1's direction blind spot **and** lacks a CAR/PXR-activating-enzyme axis | 0.70 | **1** | **direction** (falsification achieved: quercetin induces) | **OPEN** | coverage defect |
| `L-V2-ERA-A-IDENTIFIERS-CLEAN` | V2's Era-A identifier base is **clean (0 / 281)**; the live defect class is **stripped context (10)** | 0.90 | **1** | **method** | **OPEN** | not applicable |
| `L-V2-HDACI-DOX-DIVERGENCE` | The handed HDACi × doxorubicin repair divergence is **not interpretable as repair** at transcript level | 0.65→ held | **1** | **method** | ⚠ **`UNEXAMINED` on the ifosfamide axis** | **`UNEXAMINED`** |
| `L-V2-PREREG-MISCALIBRATION` | This project is better at **declaring** criteria than **calibrating** them — both directions. ✅ **REMEDY ALREADY EXISTS: ADR-0040**, minted by the orchestrator; **V2 proposes no ADR and does not use 0041** | 0.90 | **1** | **method** | **OPEN — remedy in ADR-0040; V2 self-audited against it in §8.1** | not applicable |

**Rows proposed as crediting NO night: 10 of the above 24** — 1 sim-index + 16 findings + 7 register
(findings rows **4, 5, 8, 9, 10, 11, 14, 15, 16**, plus register row `L-V2-HDACI-DOX-DIVERGENCE`).
**I propose them against my own interest** because each is a correction, a defect, a self-conviction, or —
in **row 14's** case — **another lane's result that V2 merely generalised and must not bank as its own.**
⚠⚠ **And `L-V2-HDACI-DOX-DIVERGENCE` must NOT be read as a second night for anything** — it is the same
handed item, examined once.

---

**BREAKTHROUGH CANDIDATES: none.**

**Reasons, each of which cuts against this lane's own work.** **(1)** The night's best result is a
**METHODOLOGY** finding, and ADR-0009 forbids ranking one above a real-data finding — so even at 0.80 it
cannot be a breakthrough candidate by construction. **(2)** My **primary criterion `K-57-B1` DID NOT
FIRE**: its magnitude bar was met but its coverage confounder was not survived, so the
DNA-Repair-specific claim is **withheld**, and what survives is a **broader, weaker** statement about
Hallmark sets generally. **(3)** My **adequacy gate FAILED** and I convicted myself of **three**
pre-registration defects — a lane that mis-calibrated a threshold above its assay's ceiling, mis-scoped a
gate across arms, and declared a median over six genes **has not earned a breakthrough call**, which is
the same standard the mRNA lane applied to itself on night 21. **(4)** **One night is not several**, and
every row above shows **1**. **(5)** The strongest *positive* row — **NAC not altering ifosfamide PK in
20 sarcoma patients** — is a **parent-drug plasma PK null with no metabolite, no response and no
reservoir endpoint**, and **a PK null is not a PD null**. **(6)** **Nine of fifteen ranked rows are
HAZARDS**, which is this vector honestly reporting that its main contribution is a warning list.
**(7)** **V2 remains the most generic vector and its expected effect on an existing tumour is small** —
stated at the top of this summary, not at the bottom. **(8)** And the single most consequential thing
found tonight is **not a scientific result at all**: a **live `SCOPE.md` §4 violation** in
`host-biology-modifier-layer.md` line 113, of the same class as the sentence corrected in this very
mandate on night 16. **That needs an owner, and nothing here should reach one as a lead.**



