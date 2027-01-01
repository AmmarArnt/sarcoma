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

<!-- N22-V2-PENDING: specialist reconciliation and register rows land below -->


