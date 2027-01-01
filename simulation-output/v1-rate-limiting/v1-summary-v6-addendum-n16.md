# V1 (Rate Limiting) — Addendum to `v1-summary-v6.md`, night 16 (2026-12-27)

**Summary:** Works the two threads night 15 left open in Vector 1 — (a) the **consequences** of withdrawing
*"CDK4 is driver-robust"*, listing every claim in this repository still resting on the withdrawn framing
and writing out the corrected sentence for each Era-B file; (b) the **`n = 0` CIC-branch CRISPR
constraint**, by actually searching the four sources night 15 named as unsearched; plus a focused citation
pass that **resolves the standing berberine `[VERIFY]`** and **discharges the register's "resolve the
Minnelide identity first" assignment**. **Deliberately excludes:** any individual's regimen, any dose a
reader could execute, any start / stop / delay / substitute / sequence or timing instruction, any claim
that V1 can address the driver lesion (it cannot — §7.4), any re-run of the Food / Supplement /
Bioavailability specialist tier (current, not re-run), and any re-run or re-cut of Sim 40 or Sim 41.

**Confidence: medium overall, and unevenly distributed — read the per-item numbers, not this line.**
**High (0.95–0.99)** for the two set-membership results, which have no estimator and no threshold: the
Project Score `0 of 3` and the citation/identity resolutions, all from primary sources read live tonight.
**Medium (0.6–0.8)** for the branch-signature *observation* and for the ranking re-order, which rest on
expression data at `n = 3` with one line's subtype label contested. **Low (≈0.4)** for the
resistance-*direction* inference, whose own pre-registered falsifier **has now been unrunnable for two
consecutive nights** — the single most important caveat in this file.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person**
> (`SCOPE.md`, normative). Nothing here assesses any individual's concurrent regimen, produces dosing,
> recommends starting / stopping / delaying / substituting / sequencing any therapy, times anything to
> anyone's treatment window, or serves as a second opinion.

> **Written incrementally, section by section, as each thread landed** (the owner's mandated mitigation
> for two-lane nights). **All ten sections were reached and completed before the night closed; no section
> is left as a placeholder.**

---

## 0. What this addendum is, what it supersedes, and what still stands

**This is an ADDENDUM, not an overwrite.** `simulation-output/v1-rate-limiting/v1-summary-v6.md`
(night 15, 753 lines) **remains the V1 baseline** and is not edited by this file. Nothing in v6 is
retro-edited (ADR-0025 §1): defects found tonight are **recorded here**, not fixed there.

**What night 16 was dispatched to do** — the two threads night 15 left open:

1. **The consequences of the CDK4 restatement.** Night 15 withdrew *"CDK4 is driver-robust"* and
   restated it as **unmeasured on the CIC branch**. The restatement is done; this addendum works out
   which claims in the repository still rest on the withdrawn framing, and what the corrected sentences
   should be.
2. **The Ewing-proxy `n = 0` CRISPR constraint** (`L-D1-CRISPR-N0`, 0.99) — night 15 recorded it as a
   **block, not a zero**, and named four unsearched sources. Tonight those sources are **actually
   searched**, and the result is reported per source as a claim about the search (ADR-0026).
3. **The citation thread** — one focused attempt at the berberine `[VERIFY]`, live spot-checks of any
   replacement PMID reused, and a fourteenth defect if one appears.

**What in `v1-summary-v6.md` this addendum changes** (each item is argued in the section named):

| v6 content | Status after night 16 | Section |
|---|---|---|
| §1.2 / FH-1 — *"`CDK6` is at the assay floor in all three CIC-DUX4 lines"* as a **branch** difference | **WITHDRAWN as a branch claim.** `CDK6`'s **Ewing median (0.2985) is itself below the expressed bar** — the statement describes round-cell sarcoma generally. **Recorded, not fixed in v6** | §4.2 |
| §1.2 / FH-1 — *"`RB1` is lower"* | **WEAKENED to a median statement one line carries as an extreme** — and that line is TE441T, whose label is contested | §4.2, §2.6 |
| §1.2 / FH-1 — `CCNE1` and `CCND2` above the Ewing maximum | **CONSOLIDATED** — complete separation on both, housekeeping 0/5 | §4.2 |
| §7 — CDK4/6i as V1's cell-cycle entry | **DEMOTED below CDK2/CDK9** on Directness, tier and named-disease feasibility. **A ranking change, not a kill** | §4.4 |
| §4.5 / §7 — the Minnelide *"safe in clinical trials"* vs *"serious toxicity"* **tension**, `[VERIFY]` | **RESOLVED by a live primary read** (PMID 38169017): the two were never in conflict. `[VERIFY]` **cleared** | §4.3 |
| §5 — berberine *"oral bioavailability ~1%"*, `[VERIFY]` | **RESOLVED and corrected: 0.68% in RATS** (PMID 21637946). The rounded human-sounding form is **retired as written** | §3.1 |
| §1.2 — `L-D1-CRISPR-N0` recorded with four sources *"not searched"* | **Three of the four now SEARCHED** (Project Score, GEO, bioRxiv); **the fourth (BioGRID ORCS) is BLOCKED.** `n = 0` confirmed on a **second independent resource** | §2 |
| **Nothing in the dietary / supplement / bioavailability track** | **UNCHANGED — no specialist re-run, all three files current** | — |

**What in `v1-summary-v6.md` still stands, unchanged:** the thirteen-defect citation record; the live
F-bands (CDK4/6i **F2**, BETi **F4 / R5-not-R1**, BTX-A51 **F3**); the thymoquinone CYP2C9-not-CYP3A4
correction; the Shoba 1998 caveat and the piperine CYP3A4 / P-gp documentation; and the standing finding
that **after six runs there is still no human study of any V1 compound with any of the five VDC/IE
backbone agents**.

**Standing constraints restated so nothing below can be read without them:**

- **`L-D1-CRISPR-N0`** — zero of the three CIC-DUX4 lines (`TE441T`, `NCCCDS1X1C1`, `NCCCDS1X3C1`) are in
  the DepMap 24Q4 CRISPR matrix. **Every CRISPR number in this repository, in any vector, is an
  Ewing-proxy P1 number.**
- **ADR-0029** — the DepMap round-cell set is **24 Ewing + 3 CIC-DUX4 pooled**; unsplit, a claim is an
  **Ewing / P1** claim. n = 3 is a **direction**, not a probability.
- **ADR-0031** — name the assay that measured the cohort. Expression Ewing cohort **24 lines**, CRISPR
  Ewing cohort **27 lines**, sharing only **17**; 17 of the 51 labelled lines have neither. Any
  *"depends on X **and** is high in Y"* sentence must give **`n_both`**.
- **`GPX4` "reservoir-disjoint" carries `[VERIFY]` for two independent reasons** (2026-12-27). The
  unqualified disjoint framing is not restated anywhere below.
- **K1 is unresolved for a FOURTEENTH consecutive night.** Immune-infiltrate data on the index phenotype
  **does not exist**. It is stated, not modelled around. No conclusion in this addendum needs it
  resolved.
- **V1 cannot fix the driver lesion.** Every throttle and cell-cycle candidate below reduces *rate*, not
  *cause*.

---

## 1. Thread 1 — consequences of the CDK4 restatement

**Night 15 restated the claim. Tonight works out what still rests on the withdrawn version, and what the
corrected sentences should be.** Per the dispatch, **Era-B files are named here with the correction
written out; I do not edit them** — the coordinator writes `protocol-v5.md`, `findings-ranking.md` and the
layers, so two lanes cannot collide. **Era-A files are recorded and NOT touched** (ADR-0025 §1).

### 1.1 The worst of it: `protocol-v5.md` contradicts its own revision notice

**`protocol-v5.md` §0 row 9 (line 211) still reads:**

> | 9 | Top-Level Finding **#5**: CDK4 is the driver-robust cell-cycle dependency | **Unchanged — and the standing caveat is now central**: CDK4/6i targets the **cycling bulk**… |

**while the revision notice at the top of the same file (line 73) already says the opposite** — *"CDK4 is
UNMEASURED on the CIC branch… every CRISPR number in this repository, in any vector, is an Ewing-proxy P1
number."*

**This is the highest-severity item in the thread, for a reason that is about readers rather than about
correctness.** §0 is the section the catalog itself introduces with *"read this table or read nothing"*. A
reader who follows that instruction gets the **withdrawn** framing, verbatim, with the word
**"Unchanged"** attached to it. The correction exists upstream in the same document, which makes this an
internal contradiction rather than mere staleness — and `protocol-v5.md` is **Era B**, so §5a offers no
cover.

**Proposed corrected row 9** (for the coordinator to write):

> | 9 | Top-Level Finding **#5**: CDK4 is the driver-robust cell-cycle dependency | **WITHDRAWN AS WRITTEN — see the revision notice §3.** CDK4 is **UNMEASURED on the CIC branch**: `n = 0` of the 3 CIC-DUX4 lines are in the DepMap 24Q4 CRISPR matrix, confirmed on a second resource (Sanger Cell Model Passports) on night 16, so **every CRISPR number behind this row is an Ewing-proxy P1 number**. Write *"driver-robustness is unmeasured on the CIC branch"*, never *"driver-robust"*. The ADR-0021 compartment caveat **also** still stands and is independent of this: CDK4/6i targets the **cycling bulk**, which chemotherapy has already handled twice. **And CDK4 is no longer V1's best-evidenced cell-cycle node** — see §4. | revision notice §3 · `L-D1-CRISPR-N0` · Sim 40 `K-40-E1` · Sim 41 · night 16 §2.1 |

### 1.2 `findings-ranking.md` — three rows, in descending severity

| # | Line | What it says now | What is wrong | Proposed correction |
|---|---|---|---|---|
| **D-16-A** | **157** | *"**CDK4 (not CDK6) is the selective cell-cycle dependency** \| Sims 1+2; **Sim 8 (driver-robust)** \| Preclinical-Cell \| **High (convergent)** \| **F1** (CDK4/6i approved, breast)"* | **Three defects in one row.** (1) It cites **Sim 8 as the authority for "driver-robust"** — the exact attribution night 15 withdrew. (2) Confidence **"High (convergent)"** — the convergence is across **Sims 1, 2 and 8, all of which read the same DepMap CRISPR matrix**, in which the CIC branch has `n = 0`. Three sims agreeing on Ewing-proxy data is **one** piece of evidence read three times, not convergence across branches. (3) **`F1`** is the breast-cancer band; v1-summary-v6 §7 established **F1 for breast only, F2 for this phenotype**. | *"**CDK4 (not CDK6) is the selective cell-cycle dependency IN THE DepMap 24Q4 CRISPR MATRIX, which contains 27 Ewing lines and `n = 0` CIC-DUX4 lines — an EWING-PROXY P1 claim** \| Sims 1+2; **Sim 8's driver-robustness attribution is WITHDRAWN** (night 15) \| Preclinical-Cell \| **Medium — not convergent across branches**: Sims 1, 2 and 8 read the same matrix, so this is one line of evidence read three times \| **F1 breast only; F2 for this phenotype** (`NCT04040205` RECRUITING, re-verified live 2026-12-27)"* |
| **D-16-B** | **156** | *"**WEE1 + ifosfamide is the only combination that robustly collapses viability** \| Sims 2+3 \| Preclinical-Cell **(CRISPR + dynamical)** \| **Medium-High**"* | **A CRISPR number with neither the assay nor the branch named** (ADR-0031 · `L-D1-CRISPR-N0`). This is **the repository's flagship combination** and it has a clinician-facing brief (`forward-simulation/WEE1-ifosfamide-oncologist-brief.md`). **Nobody has worked the `n = 0` consequence through to it.** Its CRISPR leg is an **Ewing-proxy P1** number exactly as CDK4's is, and the row does not say so. ⚠ **It intersects the backbone the index phenotype actually received**, which is what makes an unlabelled proxy here worse than elsewhere. | Add the assay and the branch: *"(CRISPR **in the DepMap 24Q4 matrix — 27 Ewing lines, `n = 0` CIC-DUX4 — an Ewing-proxy P1 number** + dynamical)"*, and carry the same sentence into the oncologist brief's limitations. **The result is not challenged; the provenance label is missing.** |
| **D-16-C** | **155, 140** | *"EZH2 is not a survival dependency … (Sim 2, **real DepMap CRISPR**) \| **High** (3 convergent methods)"* | Assay named only as *"DepMap CRISPR"* — **no release version and no branch**. Same `n = 0` consequence. **Lower severity**, because this row's conclusion is a **negative** (EZH2 is *not* a dependency) and the `n = 0` gap cannot manufacture a false negative in the direction that matters. | *"(Sim 2, DepMap **24Q4** CRISPR — **27 Ewing lines, `n = 0` CIC-DUX4; Ewing-proxy P1**)"*. **The conclusion stands.** |

### 1.3 `translational-feasibility-layer.md` — one unqualified band

**Line 118** carries *"**CDK4/6 inhibitors** (palbociclib/ribociclib/abemaciclib) (V1/V3) \| **F1** \| FDA + EMA
approved HR+ breast…"* — **`F1` with no phenotype qualifier.** F1 means *accessible now*, and it is
accessible now **for HR+/HER2− breast cancer**, not for this phenotype. **Proposed:** *"**F1 (HR+/HER2−
breast only) · F2 for this phenotype**"*, with the live note that the only CDK-pathway sarcoma trial,
`NCT04040205`, **requires a CDK-pathway alteration that has never been measured in this phenotype**, and
CAMPFIRE (`NCT05440786`) is **Ewing-only and ACTIVE_NOT_RECRUITING**. All four statuses **re-verified live
2026-12-27** — see §4.2; none changed.

⚠ **Not a defect, recorded so a later night does not "find" it again:** the same file's lines 152 / 252 /
255 carry the old **2026-03-09** tazemetostat date, and lines **390–454 of that same file are the
correction block** that already supersedes them in place. **That is the ADR-0025 §1 pattern working as
designed, not an error.** Do not "fix" the earlier lines.

### 1.4 Era-A files — RECORDED, NOT TOUCHED (ADR-0025 §1)

These carry the withdrawn framing in its strongest form. **They are historical records of what was
concluded under what assumption and must not be retro-edited** (`CASE-BASELINE.md` §6).

| File · line | Wording |
|---|---|
| `protocol-v4.md` 234 | *"**Fusion-agnostic, fully driver-robust (D1–D5).** Safest entry to discuss regardless of driver."* — the strongest statement of the withdrawn claim anywhere |
| `protocol-v4.md` 237 | BETi *"Fusion-agnostic, driver-robust"* |
| `protocol-v3.md` 100–101 | *"**CDK4 (not CDK6) is the selective, driver-ROBUST cell-cycle dependency** — applicable regardless of which driver (D1–D5) is present"* |
| `protocol-v3.md` 190 | *"Fusion-agnostic, fully driver-robust (D1–D5)"* |
| `protocol-v2.md` 29 | CDK4/CCND1 listed under *"`fusion-agnostic` … still potentially applicable"* |
| `feasibility-attrition-reason-extension.md` 144 | *"cell-cycle CDK4"* in a driver-robust list |

**Read all six through `CASE-BASELINE.md` §5a and this addendum.** `protocol-v5.md`'s revision notice §3 is
the operative statement.

### 1.5 One Era-B file outside the named set, found by widening the grep

**`simulation-output/bcor-altered-therapeutics-2026-12.md` (dated 2026-12-19, Era B), lines 51–63**, rests
on the withdrawn framing twice:

> *"The catalog's V1 **CDK4/CCND1** node (`CDK4_CCND1_i`, one of the consistently top-ranked **driver-robust**
> interventions in Sims 8/10/11)…"* and *"**FH-BCOR.1** … the CDK4/CCND1 node is not merely *driver-robust*
> (**its current justification — it scores well under every driver hypothesis**)…"*

**The second is the sharper problem**, because it states the withdrawn claim *as the node's justification*.
**Proposed:** replace *"driver-robust"* with *"driver-robustness unmeasured on the CIC branch (`n = 0`
CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix)"* in both places, and note that FH-BCOR.1's logic is
**unaffected** — it argues from Cyclin D1 IHC positivity in BCOR::CCNB3, which is a **D4-branch** argument
and does not depend on CDK4 being driver-robust across D1–D5.

⚠ **And a point in that file's favour that should survive the correction, because it is the correct
instinct and tonight's data reinforces it:** its own closing line — *"A stronger rationale for an
intervention aimed at the wrong compartment is not a therapeutic advance."* **That sentence governs all of
§4 below**, and it applies to CDK2/CDK9 exactly as it applies to CDK4.

### 1.6 `metastatic-disease-considerations.md` — fusion-agnosticism asserted, not checked

Line 18: *"The BRD4/ETS/CDK4–CCND1 amplification machinery V1 targets is a cell-intrinsic property expected
to persist in metastatic clones, so **V1's mechanistic rationale transfers without requiring fusion
confirmation (fusion-agnostic)**."* **That is exactly the "fusion-agnostic by assumption" construction
ADR-0029 forbids** — fusion-agnosticism is **checked, not assumed**. Low operational severity (the
paragraph's conclusion is that V1 is *weaker* in the metastatic lung context, not stronger, so the
assumption is not load-bearing for its verdict), but the phrasing should be **"fusion-agnostic for the
BRD4/ETS leg; UNMEASURED on the CIC branch for the CDK4/CCND1 leg."**

### 1.7 The one distinction that must not blur: the throttle leg keeps its finding

**Only the cell-cycle leg lost driver-robustness. The throttle leg did not, and tonight does not touch it.**

| V1 leg | Status |
|---|---|
| **A — upstream RAS/ERK dampening** | **Driver-robust finding stands (Sim 8).** Not re-examined tonight and not disturbed. |
| **B — BRD4 / super-enhancer throttling** | **Driver-robust finding stands (Sim 8)** — ⚠ *as a statement about the pathway*. Separately, its **CIC-DUX4 citation is unsupported**: `PMC10814785` / PMID `38275898` contains **zero mentions of BRD4** by full-text grep, and that is V1's own standing defect. **BETi remains F4 / R5-not-R1** (`NCT02986919` `whyStopped` = *"Lack of enrollment"* — **no negative biology about BRD4**). |
| **C — downstream CDK4 / CCND1 cell-cycle execution** | **DRIVER-ROBUSTNESS WITHDRAWN. Unmeasured on the CIC branch.** This leg, and only this leg, is what §1.1–§1.6 are about. |

**Do not let a reader generalise §1 into "V1 lost its driver-robust finding."** It lost it for **leg C**.

## 2. Thread 2 — the `n = 0` CRISPR constraint: the named-unsearched sources, now searched

**Headline: `L-D1-CRISPR-N0` gains a second, independent resource — and the independence axis is `data`.**
Night 15 established `n = 0` by enumerating the DepMap 24Q4 CRISPR matrix. Tonight the same question was
put to the **Sanger Cell Model Passports / Project Score** resource, which is a different consortium, a
different screening pipeline and a different cell-model registry. **It returns the same answer, and its
adequacy gate passes** — so the absence is informative rather than vacuous.

⚠ **This is a claim about these searches, never about the world** (ADR-0026). Phrasing throughout is
*"not found in X; Y not searched"*.

### 2.0 Criteria, declared before the computation (ADR-0030)

The Project Score probe is a **set-membership enumeration**, so most of ADR-0030 has nothing to bind:
**there is no estimator, no contrast statistic, no pseudocount, no threshold and no detection floor,
because nothing is aggregated and nothing is compared.** What *does* need declaring is the stopping rule
and the adequacy gate, and both were written into the script docstring before it ran
(`/tmp/n16scripts/cmp_enum.py`, `/tmp/n16scripts/cmp_check.py`):

| ID | Declared before the run | Outcome |
|---|---|---|
| **K-16-S1(a)** — saturation | The enumeration must be **complete**, not a truncated page walk. An unsaturated enumeration supports **no** absence claim. | **PASSES** via the canonical complete model list (see the block note below) |
| **K-16-S1(b)** — positive control, **evaluated before K-16-S2 is read** | At least one **Ewing-annotated** model in the resource must carry CRISPR-KO data. If none does, Project Score does not cover this lineage at all and a CIC-DUX4 absence from it is **uninformative** — the gate failing would mean K-16-S2 **supports no verdict** (`protocol-v5.md` §6.1, the Sim 35 pattern). | **PASSES — 10 Ewing-annotated models carry CRISPR-KO data** |
| **K-16-S2** — the primary question, asked **from the positive side** (night 14's lesson: an absence must be established, not inferred from a failed lookup) | Enumerate every model whose name or synonym matches a CIC-DUX4 alias, **and** every model whose annotation string contains `CIC`. Report `crispr_ko_data` for each. **The consequential finding would be any CIC-DUX4 model with `crispr_ko_data = True`.** | **No such model.** See below |

⚠ **A block inside this thread, recorded rather than smoothed over.** The first route — paginating
`api.cellmodelpassports.sanger.ac.uk/models` at `page[size]=500` — **returned HTTP 500 on page 4** after
1,500 records. Under the stopping rule declared above that enumeration is **UNSATURATED and supports no
absence claim**, and it is *not* the basis of anything below. The result rests instead on the **canonical
complete model list**, `https://cog.sanger.ac.uk/cmp/download/model_list_latest.csv.gz`, downloaded this
session, **sha256 `333affaa690c9f7e517467a6f78b00ffb418cb8449e2eb1cc5d93d85f7b0862e`**, computed from the
bytes this session actually received and **not copied from any landing page** (ADR-0027). **1,984 models.**

### 2.1 Project Score / Sanger — **SEARCHED · REACHABLE · informative negative**

**Of the three CIC-DUX4 lines this repository's CIC branch rests on:**

| Line | In Cell Model Passports? | `expression_data` | `crispr_ko_data` |
|---|---|---|---|
| **TE-441-T** (`SIDM01173`, BROAD `ACH-000772`) | **YES** | `True` | **`False`** |
| **NCCCDS1X1C1** | **ABSENT from the resource entirely** | — | — |
| **NCCCDS1X3C1** | **ABSENT from the resource entirely** | — | — |

**Models in all 1,984 whose annotation contains `CIC`: 0.**

**So: `0 of 3` CIC-DUX4 lines carry CRISPR-KO data in Project Score / Cell Model Passports, by the same
count as DepMap 24Q4 — reached through a different resource, a different file and a different script.**

**Why the gate matters here.** The resource is **not** blind to this lineage: **10 Ewing-annotated models
carry CRISPR-KO data** — `EW-22` (`ACH-002116`), `EW-16` (`ACH-002114`), `EW-7` (`ACH-002119`), `EW-1`
(`ACH-002110`), `ES8` (`ACH-002109`), `ES5` (`ACH-002106`), `ES4` (`ACH-002105`), `MHH-ES-1`
(`ACH-000391`), `TC-71` (`ACH-000424`), `MC-IXC` (`ACH-002160`). Across all 151 sarcoma-annotated models,
**16 carry CRISPR-KO data** (10 Ewing, 2 osteosarcoma, 2 "Other Sarcomas", 2 glioblastoma-annotated), and
**0 of them is a CIC-rearranged model.** The lineage is covered; the branch is not.

⚠ **ADR-0031 applies to this new cohort too, and it is a different cohort from both of the two already
named.** Write **"the 10 Ewing-annotated models flagged `crispr_ko_data` in the Sanger Cell Model
Passports model list"**, never "the 10 Ewing lines". It is **not** the DepMap 24Q4 CRISPR cohort of 27 and
**not** the DepMap expression cohort of 24. ⚠ **And a limit on this number that must travel with it:** the
model-list flag does not state *which* underlying screen it refers to — Cell Model Passports exposes both
a **"Sanger Cell Lines CRISPR"** dataset and a **"Merged Cell Lines CRISPR" (Sanger and Broad)** dataset
(`/datasets` ids 8 and 12, read live). **Which of the two the boolean reflects was not established
tonight**, so `10` is "flagged in the model list", not "screened by Project Score". That does not touch
the `0 of 3` result, which is a *zero under either reading*.

### 2.2 GEO custom CRISPR screens — **SEARCHED · REACHABLE · no screen found**

Query, against GEO DataSets (`db=gds`) via NCBI E-utilities, run live 2026-12-27:

```
("CIC-DUX4" OR "CIC::DUX4" OR "CIC-rearranged" OR "CIC DUX4") AND ("CRISPR" OR "shRNA" OR "screen")
```

**8 records. Every one was resolved by `esummary` and read; none is a CRISPR screen.**

| Record | What it actually is |
|---|---|
| **GSE328407 / GSE328406 / GSE328405** | Three sub-series of **one** study — *"Targeting CIC::DUX4 sarcoma with Minnelide in a dual recombinase-initiated genetically engineered mouse model"* (snRNA-seq, bulk RNA-seq, bulk RNA-seq time-course; 2 / 10 / 16 samples). **They match the query on "recombinase", not on CRISPR.** Mouse, expression. |
| **GSE60740** | *"Expression profiles of Ewing family of tumors authenticate distinct molecular entities"* — already known to this repository. Expression, not a screen. |
| **GSM1486558–61** | Four samples: ***IB120* cell line expressing CIC-DUX4 shRNA_1 / shRNA_2**, two replicates each (Affymetrix, GPL17811, Tirode / Institut Curie, public 2015-06-30). A **targeted single-gene knockdown with an expression readout — not a genome-wide screen.** |

**Two things worth carrying forward from that table, and neither is a CRISPR screen.**

1. **The functional block is specifically a *genetic-dependency* block, not a total functional-data block.**
   A CIC-DUX4 line **has** been perturbed functionally and had the result deposited publicly — `IB120`,
   shRNA against the fusion itself. `L-D1-CRISPR-N0` should therefore be read as *"no CRISPR dependency
   data on the CIC branch in the resources searched"*, not as *"no functional data on the CIC branch"*.
   That is a narrowing of the constraint, and it is a **correction to how I was reading it at the start of
   the night.**
2. ***IB120* is a fourth CIC-DUX4 cell line, and it is in none of this repository's cohorts.** It is not in
   DepMap, and it is not in Cell Model Passports (0 `CIC`-annotated models there). So the repository's
   "three CIC-DUX4 lines" is **three lines in DepMap**, not three lines in existence — a cohort-identity
   point of exactly the ADR-0031 kind. **No claim is made about IB120's own data; it was not retrieved.**

### 2.3 bioRxiv preprint screens — **SEARCHED · REACHABLE · no screen found**

Searched through the **Europe PMC** REST API restricted to the preprint source (`SRC:"PPR"`, which indexes
bioRxiv and medRxiv), live 2026-12-27:

| Query | Hits | What they were |
|---|---|---|
| `("CIC-DUX4" OR "CIC::DUX4") AND ("CRISPR screen")` | **0** | — |
| `("CIC-DUX4" OR "CIC::DUX4") AND CRISPR` | **1** | `PPR884899` — a **EWSR1::WT1 / desmoplastic** super-enhancer paper; CIC-DUX4 appears as a comparator, not a subject |
| `"CIC-DUX4" AND dependency` | **1** | `PPR1016398` — *"Modeling CIC::DUX4 sarcoma reveals oncogene-mediated MHCI-dependent immune evasion"*. **Relevant to the V3→V4 MHC-I bridge, not to V1's CRISPR question**, and flagged here only so the other lane sees it. Not read tonight; **no claim is made about its contents.** |

**No genome-wide CRISPR screen in any CIC-rearranged model was found in the preprint index.**

### 2.4 BioGRID ORCS — **PARTLY REACHABLE · the cell-line dimension is BLOCKED, and it is recorded as a block, not a zero**

| Route | Result |
|---|---|
| `orcsws.thebiogrid.org/screens/?format=json` (web service) | **HTTP 401** — *"Your Access Key is Not Validly Formatted, or Does Not Exist. It must be a 32 character alphanumeric string…"*. **No registered key is available to an unattended run**; obtaining one is a person-action. |
| `orcs.thebiogrid.org/Gene/1019` (CDK4, Entrez 1019) | **HTTP 200.** ORCS **2.0.19**. Reports **386 hits / 1,862 screens** for CDK4. **But the per-screen table — which carries the `Cell Line` column that would answer the question — is loaded client-side**, so a plain fetch returns the page furniture and not the data. |
| `orcs.thebiogrid.org/Download?type=gene&id=1019` (the page's own export link) | **HTTP 403, Cloudflare *"Just a moment…"* bot-verification interstitial** — **the same class of block already recorded against `depmap.org/portal/api`.** |
| `downloads.thebiogrid.org/BioGRID-ORCS` | **HTTP 200** but a **JavaScript file browser**; three guessed release paths all returned **HTTP 404**. The real archive path was **not** established. |

**So BioGRID ORCS is NOT searched on the dimension that matters, and nothing below rests on it.** The
**next unsearched step is named**: register an ORCS access key (person-action) and query
`orcsws.thebiogrid.org/screens/` with a `Cell Line` filter, or reach the release archive through the
JavaScript file browser.

⚠ **One bounding inference, labelled as an inference and not as a search.** ORCS **curates published
screens**. Tonight's PubMed, GEO and preprint searches found **no published genome-wide CRISPR screen in
any CIC-rearranged model**. That bounds what ORCS could contain **from the publication side** — but it is
**reasoning about ORCS's curation scope, not a search of ORCS**, and it must not be written down as one.

### 2.5 What Thread 2 adds up to

| Source | State | Outcome |
|---|---|---|
| DepMap 24Q4 CRISPR | searched night 15 | `0 of 3` |
| **Project Score / Sanger CMP** | **searched tonight, reachable, adequacy gate PASSES** | **`0 of 3`** — TE-441-T present with expression but `crispr_ko_data = False`; the two NCC lines absent from the resource; 0 `CIC`-annotated models |
| **GEO** | **searched tonight, reachable** | **no CRISPR screen**; one shRNA knockdown in a fourth CIC-DUX4 line (`IB120`) |
| **bioRxiv / medRxiv** (via Europe PMC `SRC:"PPR"`) | **searched tonight, reachable** | **no CRISPR screen** |
| **BioGRID ORCS** | **BLOCKED** (401 key · 403 Cloudflare · JS browser) | **nothing concluded** |
| DepMap PRISM · CTRP · `depmap.org/portal/api` | access blocks, carried from night 15 | nothing concluded |
| **ArrayExpress / BioStudies · SRA · Project Achilles legacy deposits · Chinese and Japanese registry screens** | **NOT SEARCHED, named as such** | — |

**The honest sentence, which replaces the softer one:** *no CRISPR dependency data on any CIC-rearranged
cell line was found in DepMap 24Q4, Project Score / Cell Model Passports, GEO, or the bioRxiv/medRxiv
preprint index; BioGRID ORCS is blocked on the cell-line dimension and ArrayExpress, SRA and the Asian
registries were not searched.* **Every CRISPR number in this repository, in any vector, remains an
Ewing-proxy P1 number, and tonight that is established on two independent resources rather than one.**

⚠ **It stays a BLOCK, not a biological kill.** Nothing tonight says CDK4, GPX4 or anything else *is not* a
dependency on the CIC branch. It says **nobody has measured it in the resources reachable from here.**

### 2.6 ⚠⚠ UNPLANNED FINDING — the Project Score probe surfaced a *provenance* problem with one of the three CIC-DUX4 lines, and it is the one that carries the pharmacology

**This was not what the probe was looking for.** It fell out of the Cell Model Passports record and was
then chased down deliberately, including a serious attempt to falsify it.

**`TE441T` is annotated `CIC-DUX4 Sarcoma` by DepMap, and `Rhabdomyosarcoma` by every other resource
searched tonight.**

| Resource | Label for TE 441.T / TE-441-T / TE441T | Read |
|---|---|---|
| **DepMap 24Q4 `Model.csv`, `OncotreeSubtype`** | **`CIC-DUX4 Sarcoma`** | this repository's own `sims/14-.../MANIFEST.md` (sha256 `b7a0c138…`), which is how all three lines enter the CIC branch |
| **Sanger Cell Model Passports** `SIDM01173` | **`Rhabdomyosarcoma`** | live, 2026-12-27 |
| **Cellosaurus `CVCL_1754`** — the authoritative cell-line nomenclature registry | **`Rhabdomyosarcoma`** (NCIt **C3359**, Orphanet **780**). **No CIC, no DUX4 and no fusion annotation anywhere in the record.** Derived from *"In situ; Connective tissue"*; ATCC `CRL-7767`; NBL collection, transferred to ATCC in **1982** | live, 2026-12-27, full `txt` record |

**The repository is using DepMap's label faithfully** — `run_sim40.py` selects on
`OncotreeSubtype == "CIC-DUX4 Sarcoma"`, which is the right thing to do. **This is a discrepancy between
resources, not a defect in this repository's code.**

**I then tried to kill the finding, and it survived.**

- **PubMed, all three spellings (`"TE-441-T" OR "TE441T" OR "TE441-T"`): 0 records.** No paper names this
  line in a title or abstract at all.
- **Europe PMC full-text search**, which does index body text, returns **7 distinct papers** across the
  three spellings — and **not one characterises it as CIC-DUX4.** Where the context is identifiable it is
  used as a **rhabdomyosarcoma** line: PMID **21437217** *"Targeting the insulin-like growth factor pathway
  in **rhabdomyosarcomas**"*, PMID **34359977** *"HER Tyrosine Kinase Family and **Rhabdomyosarcoma**"*,
  PMID **30704460** (paediatric sarcoma CNV/chemo-response), PMID **30598078** (adult soft-tissue sarcoma
  characterization), PMID **38503288** (a fusion-search *methods* paper), PMID **40814001** (single-cell
  target discovery), PMID **40498965** (a congress abstract book).
- **`"CVCL_1754"` in PubMed: 0 records.**

**By contrast, the other two lines are properly founded, and that asymmetry is the point.** PMID
**31898195** (*Hum Cell* 2020;33(2):427–436, Yoshimatsu / Kondo, National Cancer Center Research Institute,
Tokyo — read live tonight) establishes `NCC-CDS2-C1` and states in its own abstract that it compared the
new line against *"the two previously reported patient-derived CDS cell lines, **NCC-CDS1-X1-C1** and
**NCC-CDS1-X3-C1**"* — which are this repository's `NCCCDS1X1C1` and `NCCCDS1X3C1`. **Those two are
published, patient-derived, fusion-confirmed CIC-DUX4 lines with a traceable primary source. TE441T is
not, among the sources searched.**

#### What this does and does not establish

⚠ **It does NOT establish that TE441T is not a CIC-DUX4 line, and that reading must not be taken from
here.** CIC-DUX4 sarcoma was not a recognised entity until 2006, and tumours of this morphology were
routinely signed out as rhabdomyosarcoma or undifferentiated round-cell sarcoma before then. TE441T was
banked in the **NBL collection and transferred to ATCC in 1982**. **Molecular reclassification of a legacy
line from its own RNA-seq is legitimate and is very likely more current than a registry's historical
designation** — that is plausibly exactly what DepMap did.

**What is established, phrased as a claim about the search (ADR-0026):** *the primary basis for the
CIC-DUX4 assignment of TE441T was not found in Cellosaurus `CVCL_1754`, in Sanger Cell Model Passports
`SIDM01173`, in PubMed under any of its three spellings, or in Europe PMC full-text search. DepMap's own
fusion-call table (`OmicsFusionFiltered.csv`) and the DepMap portal model page for `ACH-000772` were **NOT
searched** — the sim data directories are gitignored and absent from this worktree, and
`depmap.org/portal/api` is a standing bot-verification block.*

**Kill criterion, stated before any further work:** **if DepMap's `OmicsFusionFiltered.csv` carries a
CIC–DUX4 fusion call for `ACH-000772`, or any source gives a primary characterization of TE441T as
CIC-DUX4, this concern is discharged and the line's branch membership is corroborated rather than
single-source.** That table is **the single cheapest next check in this whole thread** and it is named as
the next step.

#### Why it matters more than an annotation footnote — and it cuts both ways

**TE441T is the only one of the three CIC-DUX4 lines with GDSC pharmacology.** So the branch's entire
*pharmacological* leg is `n = 1`, and that one line's branch membership is single-source among the
resources searched. Rows resting on it, named so the dependency is visible rather than implied:

- **`L-NAD-feed-naprt-cic`** — *"the one CIC-DUX4 line with GDSC pharmacology is less sensitive than the
  Ewing median in 5/5 arm compounds"*, held estimator-robust by `K-30-D1`.
- **`K-28-E1` / `K-30-D1`** — the TE441T PARP/TOP1 resistance direction.
- **`L-NAD-feed`** caution 2 — *"the single CIC-DUX4 line (TE441T) is the LEAST sensitive in its arm"*.

And on the expression side it is **1 of 3**, so it carries a third of every branch-split result in this
repository, **including Sim 40's retinoid/VDR split and the CDK-axis split running tonight.**

**Both directions stated, because only one of them is bad for this repository and I should not pick the
convenient one:**

- **If TE441T *is* genuinely CIC-DUX4** — the likelier reading on priors — then this is a **stale registry
  annotation and nothing more**, and the only correct action is a provenance footnote.
- **If it is not**, then the "three CIC-DUX4 lines" is really **two**, every `0/3` and `3/3` branch count
  in this repository becomes `0/2` and `2/2`, **the GDSC pharmacology leg has zero CIC-DUX4 lines rather
  than one**, and `L-NAD-feed-naprt-cic` loses its only observation. **n = 3 was already "a direction, not
  a probability" (ADR-0029); n = 2 is weaker still.**

⚠ **URGENT AND TIME-SENSITIVE FOR THE OTHER LANE: Sim 41 (`sims/41-cdk-axis-branch-split/`) is being run
by the coordinator tonight on these exact three lines.** This finding does **not** invalidate it and is
**not** a reason to stop or re-cut it — ADR-0029 already requires the three CIC-DUX4 values to be reported
individually, which is precisely what makes a per-line provenance caveat attachable **without touching a
single number**. It is reported to the coordinator as soon as it was established, for that reason.

⚠ **Not a retrofit.** Per ADR-0031, existing artifacts are **not** retro-edited for a provenance rule, and
nothing above asks for that. **No number anywhere is retracted by this section.**

## 3. Thread 3 — citations

**Night 15's twenty-five re-fetched identifiers were NOT re-checked** — that budget is spent and a repeat
would not be an independent night. Tonight did the three things the dispatch asked instead.

### 3.1 The berberine `[VERIFY]` — RESOLVED, and the repository's figure is wrong in a way that matters

**This was the one standing `[VERIFY]` with no verified replacement. It now has one.**

**PMID `21637946`** — Chen W, Miao YQ, Fan DJ, Yang SS, Lin X, Meng LK, Tang X. *"Bioavailability study of
berberine and the enhancing effects of TPGS on intestinal absorption in rats."* ***AAPS PharmSciTech***
**2011 Jun;12(2):705–11**, doi `10.1208/s12249-011-9632-z`, **PMCID PMC3134654**. Shenyang Pharmaceutical
University. **Abstract read live 2026-12-27.**

The abstract states the figure **twice**, verbatim: *"BBR had a very low **absolute bioavailability of
0.68%**"* and *"absolute bioavailability of BBR was **0.68% in rats**"*. Design: berberine chloride,
**IV 1.0 mg/kg** via femoral vein versus **oral gavage 100 mg/kg**, **in rats**.

**So the repository's "oral bioavailability ~1%" is sourceable — but it is a rounded restatement of a RAT
figure, given with neither the species nor the route.** That is precisely the defect class this thread
exists to catch, and in **this** vector it is the dominant failure mode: **concentration mismatch**.

**Proposed replacement wording** (literature, not a dose, not an intake instruction):

> Berberine's **absolute oral bioavailability is reported as 0.68% in rats** (PMID `21637946`, *AAPS
> PharmSciTech* 2011; IV 1.0 mg/kg vs oral gavage 100 mg/kg). **No human absolute-bioavailability figure
> for berberine was found** in the four PubMed queries run on 2026-12-27 (`berberine AND "absolute
> bioavailability"` → 5 records; three further relevance-sorted queries → the same paper recurring in
> 3 of 4). **The "~1%" figure is retired as written** — not because 0.68% is far from 1%, but because the
> rounded form drops the **species** and the **route**, and a rodent oral-gavage number may not be
> restated as a human oral bioavailability.

⚠ **This is defect #14 by class, and per the dispatch it is a register UPDATE to `L-V1-CITATION-DEFECT`,
not a new row.** It differs in kind from the first thirteen: those were **wrong identifiers**; this is a
**correct-but-unattributed figure stripped of its species and route**. Worth distinguishing in the row.

⚠ **Mechanistically adjacent and relevant to V1's own P-gp thread, carried as the paper's own finding:**
the same study reports **TPGS** (a P-glycoprotein-modulating excipient) raising berberine **Cmax 2.9×** and
**AUC₀–₃₆ 1.9×** in rats, attributed by the authors to reduced P-gp-mediated efflux. **That is the same
efflux axis as the piperine entry, in a second compound, in rodent oral-route data the IV backbone does
not use** — it does not transfer to the five backbone agents and is **not** an interaction claim.

### 3.2 Replacement PMIDs spot-checked live, individually

The dispatch required that **any replacement PMID I intend to reuse** be spot-checked live and
individually — *"two agents agreeing is evidence, not verification."* **I reused exactly one claim resting
on a night-15 replacement, and the rest of this addendum's load-bearing citations are new.** Every
identifier below was fetched individually from live NCBI E-utilities on **2026-12-27** and its **title read
against the claim it is carrying here**:

| PMID | Resolves to | Carrying what, here |
|---|---|---|
| **42972022** | *Co-targeting CDK2 and CDK9 inhibits MYC oncogenic programs and has anti-tumor effects in CIC-rearranged sarcoma* — *Commun Med (Lond)* 2026;6(1):572, PMCID PMC13728178 | **§4** — the full abstract was re-read, not taken from the register's summary |
| **42302177** | *Targeting CIC::DUX4 sarcoma with Minnelide in a dual recombinase-initiated genetically engineered mouse model* — *J Clin Invest* 2026;136(14):e202218, PMCID PMC13367964 | **§4.3**, the Minnelide identity resolution |
| **41279843** | the **bioRxiv preprint** of the same work, `10.1101/2025.11.06.687065`, linked by PubMed as *"Update in: J Clin Invest"* | **§4.3** — establishes the preprint/journal pairing |
| **31898195** | *Establishment and characterization of NCC-CDS2-C1: a novel patient-derived cell line of CIC-DUX4 sarcoma* — *Hum Cell* 2020;33(2):427–36 | **§2.6** — the provenance of `NCCCDS1X1C1` / `NCCCDS1X3C1` |
| **21637946** | *Bioavailability study of berberine and the enhancing effects of TPGS…* — *AAPS PharmSciTech* 2011;12(2):705–11, PMCID PMC3134654 | **§3.1** |
| **38438376** | *The search for CDK4/6 inhibitor biomarkers has been hampered by inappropriate proliferation assays* — *npj Breast Cancer* 2024 | **§4.2**, supplied by the coordinator and **re-read here before use** |

⚠ **One claim I decline to carry.** The register's summary of PMID **42972022** was **not** relied on; the
abstract was re-read, and §4.1 reports what the abstract actually says, including **what it does not
say**.

### 3.3 A small internal inconsistency in night 15's own output — recorded, not inflated

`v3-summary-v6.md` line 485 dates `NCT04553133` (tagtociclib) **`2026-05-04`**; `v3-hot-patching/v6/synthetic-lethality.md`
line 503 dates the same record **`2026-05-06`**. **Live check tonight: `lastUpdatePostDate` is `2026-05-06`.**
So the summary line is off by two days against its own specialist file. **A transcription slip in a V3
file, not a V1 defect, not a thirteen-class defect, and not worth a register row** — logged here only so it
is not re-discovered as something larger.

## 4. Ranked candidates — what moved in V1's clinical / experimental track

**Nothing in the dietary and supplement track moved tonight; no specialist was re-run and those files are
current.** What moved is **leg C**, the cell-cycle leg, and one adjacent node.

### 4.1 PMID 42972022 re-read live — what it actually shows, and what it does not

*Commun Med (Lond)* **2026 Oct 7;6(1):572**, doi `10.1038/s43856-026-01956-1`, **PMCID PMC13728178**.
Odom-Lewis Q, …, Schaefer IM. Brigham and Women's / Dana-Farber / Broad. **Abstract read in full, live,
2026-12-27 — not taken from the register's summary.**

**Design, as stated:** patient-derived **cell lines and matching xenograft models** established from
tumours harbouring **CIC::DUX4 *and* CIC::NUTM1** fusions; xenograft studies in **7-week-old female NSG
mice**; CDK2 inhibition alone and with CDK9 inhibition, assessed by *"molecular, functional, and
transcriptomic analyses in vitro and in vivo."*

**What it shows:** CIC-rearranged sarcoma **depends on MYC** and is **vulnerable to CDK2 inhibition**; the
CDK2 inhibitor **tagtociclib** suppresses MYC-regulated gene expression, inhibits proliferation and reduces
tumour growth; **CDK2 + CDK9 co-inhibition is synergistic**, further suppressing MYC-driven transcription,
enhancing apoptotic death and improving tumour control. The authors note *"previous studies have identified
molecular dependence on CDK2"* — **so CDK2 in this disease is not original to this paper.**

**What it does NOT show — stated because the ranking must not borrow from it:**

- **No n anywhere in the abstract.** How many patient-derived lines, how many mice per arm, and how many
  independent tumours — **not stated**. Full text not retrieved tonight. **Any "n = …" for this paper would
  be invented; none is given.**
- **No head-to-head against CDK4/6 inhibition.** The claim that CDK2/CDK9 beats CDK4 in this disease is
  **not** in the paper; it is an inference from Directness and tier, made here, and labelled as such.
- **The CDK9 inhibitor is not named** in the abstract.
- **NSG mice are immunodeficient**, so the result says nothing about immune contribution and **cannot be
  carried into the V3→V4 bridge** in either direction.
- It is **one group, one paper, abstract-level**. Not independently replicated.

**Driver applicability — and this is the most useful thing in the whole thread.** The models are
**CIC-fusion-POSITIVE**, so under `CASE-BASELINE.md` §5a this is **CIC-class-direct evidence, discounted to
the D1+D2 posterior (~0.42)** — **not fusion-agnostic.** And because it spans **CIC::DUX4 *and*
CIC::NUTM1** it genuinely covers **both D1 and D2**, which very few results in this repository do.

> **The symmetry worth seeing: V1's two cell-cycle candidates have OPPOSITE and COMPLEMENTARY driver
> coverage, and neither covers the posterior.** CDK4's dependency evidence is **DepMap Ewing-proxy P1**
> (`n = 0` CIC lines) — it speaks to the D4-ish, Ewing-like side. CDK2/CDK9's evidence is
> **CIC-class-direct** (D1 + D2) — it speaks to the CIC side. **The driver is a coin flip (D1 0.311 ≈ D4
> 0.306), so neither node is evidenced across the thing we cannot resolve.** That is a *structural*
> statement about V1's cell-cycle leg, and it does not go away by picking a winner.

### 4.2 Sim 41 folded in — the branch signature, with two of night 15's four legs corrected

**Run by the coordinator, not by me; I did not re-run or re-cut any of it.** DepMap 24Q4 expression,
estimator **`median`/`median`**, contrast = **arithmetic difference of medians on native `log2(TPM+1)`,
no pseudocount and no fold change computed**, three CIC values given individually (ADR-0029). Adequacy gate
**`K-41-A0` passed**; housekeeping **`K-41-D1` does not fire, 0/5**.

| Leg | Night 15 said | Sim 41 says | Net |
|---|---|---|---|
| **`CCNE1`** | above the Ewing maximum | **confirmed, complete separation** — Ewing max **4.5466** vs CIC **4.9160 / 5.4002 / 5.8649** | **CONSOLIDATES** |
| **`CCND2`** | above the Ewing maximum | **confirmed, complete separation** — Ewing max **4.8565** vs CIC **5.0605 / 7.3003 / 7.3907** | **CONSOLIDATES** — ⚠ but **unanchored to any published CDK4/6i biomarker in either direction**; PMID 38438376 names `CCND1`, **not** `CCND2`. **No resistance direction may be inferred from it, and no sensitivity direction either.** |
| **`CDK6`** | *"at the assay floor in all three CIC-DUX4 lines"* | **WITHDRAWN AS A BRANCH CLAIM.** `CDK6`'s **Ewing median is 0.2985 — itself below the expressed bar of 1.0** — and 5 of 24 Ewing lines are at or below the detection floor. The statement describes **round-cell sarcoma generally, not the CIC branch.** | **DEAD as a branch difference.** ⚠ This is **the same defect class as night 15's own threshold disclosure EIGHTEEN** (`K-40-D1`): a branch-absence claim sited on a gene that does not clear the expressed bar in the **comparator** branch. **Night 15 recorded the rule and then violated it in the same night's prose.** Recorded, not fixed. |
| **`RB1`** | *"lower"* | **WEAK.** Only **TE441T (1.9855)** is below the Ewing minimum (2.1408); the other two (**3.2555 / 3.3660**) sit **inside** the Ewing range, and 5 of 24 Ewing lines are at or below the highest CIC value. | **A median statement that ONE line carries as an extreme** — ⚠ **and that one line is TE441T, whose branch label is contested (§2.6).** The two findings compound. |
| **`CDK4`, `CCND1`** *(new)* | — | **`CDK4` 3/3 below the Ewing median (−0.6083); `CCND1` 3/3 below (−1.3605).** | **NEW and it supports the direction** — the canonical cyclin-D1/CDK4 axis is **lower** on the CIC branch while cyclin E1 is above the Ewing maximum |
| **`CDK2`, `CDK9`** *(new)* | — | **Branch-PRESENT but NOT branch-enriched.** `K-41-C1` does not fire, `K-41-C2` fires: both clear the expressed bar in all three CIC lines individually — but **`CDK2` is 3/3 BELOW the Ewing median (−0.9884**, CIC 4.7570 / 5.2098 / 5.5729) and **`CDK9` is essentially equal (−0.1250)**. | **"Branch-present, not branch-enriched."** ⚠ **There is NO selectivity argument for CDK2/CDK9 from expression.** Its case rests on the PDX paper, not on this data. And **it is still not a dependency claim**: `n = 0` CIC lines in the CRISPR matrix. |

**The literature anchor, re-read before use.** **PMID 38438376**, *npj Breast Cancer* 2024, *"The search for
CDK4/6 inhibitor biomarkers has been hampered by inappropriate proliferation assays"* — **a DepMap
reanalysis**, which makes it methodologically close to our own data. Its stated biomarkers of
palbociclib-**sensitive** cells are *"increased expression of **CCND1** and **RB1**, and reduced expression
of **CCNE1** and **CDKN2A**."* Mapped onto the CIC branch:

| Marker | Sensitivity direction (38438376) | CIC branch | Points |
|---|---|---|---|
| `CCND1` | **high** = sensitive | **3/3 below median** | **away from sensitivity** |
| `RB1` | **high** = sensitive | **below median** (one line as an extreme) | **away** — weakly |
| `CCNE1` | **low** = sensitive | **above the Ewing maximum** | **away** — strongly |
| `CDKN2A` | **low** = sensitive | **2/3 below median** | **TOWARD sensitivity** |

**Three of four point away; the fourth points toward, and it is stated rather than dropped.** **`SKP2` was
not measured — recorded as a gap and NOT filled post hoc.**

⚠ **The direction is CONTESTED in the literature and both sides are cited, not one.** **PMID 35982377**
(*Sci China Life Sci* 2023) reports the **opposite** for the cyclin-D arm — overexpressed cyclin D1 and
CDK4 protein driving **acquired** palbociclib resistance. **The two are not commensurable** (de-novo
sensitivity across lineages vs acquired resistance in one lineage) and neither supersedes the other.

⚠ **THE ROW'S OWN FALSIFIER IS STILL UNEXECUTED, FOR A SECOND CONSECUTIVE NIGHT, AND THIS IS THE SINGLE
MOST IMPORTANT LINE IN §4.** Sim 41 pre-declared a GDSC2 route with an adequacy gate of **`n_both ≥ 8`**.
**The gate FAILED: `n_both = 6`** — the GDSC2 palbociclib set covers 968 models but intersects this
project's standing 24-line DepMap expression Ewing cohort in only **six** (A673, SK-ES-1, CADO-ES1,
MHH-ES-1, SK-PN-DW, TC-71). **`K-41-E1/E2/E3` are NOT EVALUABLE, and the bar was NOT lowered.** So the
hypothesis *"the CIC signature predicts CDK4/6i resistance"* has now **survived two nights without its
falsifier ever being runnable.** ⚠ **One raw datum is visible in Sim 41's log and binds nothing:**
TE-441-T palbociclib `LN_IC50` **+4.2259**, `AUC` **0.9767**, panel `Z_SCORE` **+0.5004**. **No criterion is
evaluated on it, it is `n = 1`, and that line's subtype label is contested — it is not used here in either
direction.** ⚠ **A third ADR-0031 cohort intersection, new tonight: DepMap-expression ∩ GDSC2-palbociclib
= 6 of 24.** The running set is now **expression 24 · CRISPR 27 · both 17 · GDSC2-palbociclib ∩ expression 6.**

### 4.3 Minnelide — the register's "resolve the identity first" assignment, DISCHARGED

`leads-register.md` candidate item **10** declined the Minnelide row on night 15 with: *"**Resolve the
identity first, then open it.**"* **That is a V1 assignment and it is discharged tonight.** Two live reads
settle both halves.

**(a) The identity — three distinct entities, and the risk is a reader collapsing them.**

| Entity | What it is |
|---|---|
| ***Tripterygium wilfordii*** (thunder god vine) | A **herbal medicine** with an extensive documented toxicity literature (`Tripterygium wilfordii AND (hepatotoxicity OR toxicity OR poisoning)` → **665 PubMed records**, 2026-12-27) |
| **Triptolide** | The isolated **diterpene triepoxide** — the active moiety. A **global RNA Pol II inhibitor acting through XPB/ERCC3** |
| **Minnelide** | A **synthetic water-soluble phosphate PRODRUG of triptolide**, given **parenterally** in trials. *"Minnelide is a water-soluble prodrug of triptolide"* — **verbatim, PMID 38169017** |

**Verdict: Minnelide is an investigational parenteral drug. It is NOT a botanical, NOT a dietary candidate
and NOT a supplement**, and it belongs in V1's **clinical / experimental** track — which is where
`v1-summary-v6.md` line 512 already correctly puts it (**F3–F4**). **Triptolide's natural-product origin
confers no safety margin.**

**(b) The "safe in clinical trials" tension — RESOLVED, and it resolves AGAINST the CIC paper's gloss.**

PMID 42302177's own abstract asserts Minnelide *"has already been demonstrated to be safe in clinical
trials."* **The first-in-human study says otherwise. PMID `38169017`** — Borazanci E, …, Greeno E.
*"First-in-Human Phase I Study of Minnelide in Patients With Advanced Gastrointestinal Cancers."*
***Oncologist*** **2024 Feb 2;29(2):132–141**, doi `10.1093/oncolo/oyad278`, **PMCID PMC10836316**.
**Abstract read live 2026-12-27.** Verbatim from it:

- **45 enrolled** (23 pancreatic, 10 colorectal, 9 other GI); **42 received ≥ 1 dose**; 3 + 3 escalation.
- **Grade ≥ 3 toxicities in 69% of patients**, most commonly **neutropenia (38%)**.
- ***"2 patients with severe cerebellar toxicity who had a 2-fold higher triptolide concentration than
  other participants."***
- **Two dosing schedules had to be evaluated *because of* neutropenia toxicity.**
- **ORR 4%**; disease control rate **54% (15/28)**.

> **The resolution, which replaces the `[VERIFY]` tension rather than picking a side:** *"safe in clinical
> trials"* is true **only in the narrow phase-1 sense that an RP2D was establishable**. It is **not** a
> low-toxicity claim: grade ≥ 3 events in **69%**, neutropenia in **38%**, and **two concentration-linked
> severe cerebellar toxicities**. **Both statements in `v1-summary-v6.md` §4.5 were right, and they were
> never actually in conflict — they are about a tolerability *ceiling* and a toxicity *profile*.** Any
> clinician-facing text must carry the 69% / 38% / cerebellar figures alongside the word "safe", and the
> `[VERIFY]` on the toxicity record is **cleared by a live primary read**.

**So the Minnelide row can now be opened** — identity resolved, toxicity sourced, warning intact. Proposed
as `L-V1-POLII-THROTTLE` in §8.

### 4.4 The ranking verdict

**CDK2/CDK9 displaces CDK4 as V1's best-evidenced cell-cycle node — and the whole leg stays demoted.**

**Why CDK2/CDK9 ranks above CDK4:**

1. **Directness.** CIC-fusion-positive patient-derived lines **and** matched xenografts, spanning **D1 and
   D2**. CDK4's dependency evidence is **DepMap Ewing-proxy P1 with `n = 0` on the CIC branch**, now
   confirmed on a second resource (§2.1).
2. **Tier.** CDK2/CDK9 = **`Preclinical-Animal`** (PDX). CDK4's CIC-branch rationale is
   **`Preclinical-Cell`, expression only**, and its dependency claim is a proxy.
3. **Feasibility, all re-verified live 2026-12-27 — and this is the sharpest single discriminator.**
   **`NCT06414434` (BTX-A51, a CDK9/CDK7/CK1α inhibitor) lists "CIC-Rearranged Sarcoma" BY NAME among its
   conditions** — `PHASE1`, `ACTIVE_NOT_RECRUITING`, last update **2026-07-01** → **F3**. No CDK4/6i trial
   names this disease: `NCT04040205` is `RECRUITING` but **requires a CDK-pathway alteration never measured
   in this phenotype** (conditions: Chondrosarcoma, Osteosarcoma, Soft Tissue Sarcoma), and CAMPFIRE
   `NCT05440786` is **Ewing-only** and `ACTIVE_NOT_RECRUITING`.
4. **Mechanistic fit with V1's actual thesis.** **CDK9 is a transcriptional CDK** (Pol II CTD Ser2
   elongation). V1 is the **rate-limiting / throttle** vector. CDK9 is a throttle node in the strict sense;
   CDK4 is a cell-cycle-gate node.

**Four things that must travel with the promotion, or it is overstated:**

- ⚠ **CDK2 itself has no sarcoma vehicle.** Tagtociclib `NCT04553133` is `PHASE2`,
  `ACTIVE_NOT_RECRUITING`, last update **2026-05-06**, conditions **Small Cell Lung Cancer / Ovarian /
  Breast — no sarcoma**. **F4 for this phenotype.** The *CDK9* half carries the feasibility, not CDK2.
- ⚠ **No selectivity argument from expression** — `CDK2` is **3/3 below** the Ewing median (§4.2).
- ⚠ **`n = 0` CRISPR on the CIC branch applies to CDK2 and CDK9 exactly as it does to CDK4.** The PDX
  paper is the only functional evidence, from one group, read at abstract level.
- ⚠⚠ **The ADR-0021 compartment caveat applies to the whole leg, equally.** `CASE-BASELINE.md` §4:
  cell-cycle-directed agents hit the **cycling chemo-sensitive bulk**, which chemotherapy has already
  cleared **twice**. The unsolved problem is the **persister reservoir**. **Promoting CDK2/CDK9 over CDK4
  is a re-ordering inside a leg aimed at the compartment that is already being handled.** As
  `bcor-altered-therapeutics-2026-12.md` puts it: *"A stronger rationale for an intervention aimed at the
  wrong compartment is not a therapeutic advance."* **That is the correct summary of this entire section.**

⚠ **Not restated:** the `GPX4` "reservoir-disjoint" framing, which carries `[VERIFY]` for two independent
reasons. **Nothing above asserts that the reservoir and the bulk are disjoint arms.**

### 4.5 A convergence — proposed PER NODE, never as a family

**Three independent lines now point at transcriptional / Pol II dependence in CIC-rearranged sarcoma:**

1. **PMID 42302177** — Minnelide / **Pol II via XPB-ERCC3 → RPB1 degradation → apoptosis**; found by an
   **unbiased screen of a transcription-modulating compound library in human CDS lines**; efficacy in a
   **CIC::DUX4 GEMM (immunocompetent) and human CDS xenografts**.
2. **PMID 42972022** — **CDK9** (with CDK2) suppressing **MYC-driven transcription** in CIC::DUX4 **and**
   CIC::NUTM1 patient-derived models.
3. **`NCT06414434`** — **BTX-A51** (CDK9/CDK7/CK1α) in a phase-1 trial that **names CIC-rearranged
   sarcoma**, verified live.

⚠ **`leads-register.md` candidate item 1 DECLINED "the transcription-machinery family" as too broad to
carry a kill criterion, and directed: "Re-propose per node, never as a family." That direction is followed
here.** §8 proposes **two separate nodes with separate falsifiers** — `CDK9` and `Pol II / XPB` — and
**does not propose a family.**

---

## 5. Cross-Vector Flags

**Tonight's guild lane is V2 (Compiler Protection), whose first Era-B examination this is.** Flags are
written for the coordinator to relay.

### 5.1 ⚠ THE ROS COLLISION — V1's enhancement machinery is V2's harm mechanism, stated at lead level

**This is the sharpest cross-lane collision available tonight and V1 states it plainly.**

- **V2's goal** is to **quench ROS** and improve repair fidelity in mesenchymal progenitors.
- **The Era-B case is repair-limited / predicted SLFN11-positive** (`CASE-BASELINE.md` §4, ~0.94 posterior,
  **predicted, never measured**), with **intact mitochondrial apoptotic priming**. The backbone's effect
  **depends on damage converting to death**.
- **V1's entire bioavailability thread is about RAISING compound exposure** — piperine at CYP3A4/P-gp,
  TPGS at P-gp (§3.1), formulation work generally.

> **So the two vectors' machinery runs in opposite directions on the same axis.** Every tool V1 documents
> for *raising* the systemic exposure of a polyphenol or antioxidant is, on V2's own mechanism, a tool for
> raising the exposure of a compound whose proposed action is to **reduce the damage-to-death conversion
> the backbone depends on**. **V1's enhancement machinery is V2's harm mechanism.** Neither vector is wrong
> about its own mechanism; the collision is real and belongs in the catalog as a conflict, not as a caveat
> on one side.

⚠ **Three bounds on that statement, so it is not over-read:**
(1) **SLFN11 has never been measured in this tumour** — it is a *prediction*, and `CASE-BASELINE.md` §8
lists a negative SLFN11 IHC as a baseline-changing result. (2) The documented-harm precedents V2 must
confront are about **isolated high-dose supplements** (ATBC/CARET `8127329`/`8602180`, SELECT), **not**
whole-food intake, and the epidemiology runs the other way for the latter. (3) **This is a
disease-mechanism statement. It is NOT an assessment of anyone's regimen and NOT a start/stop instruction**
(`SCOPE.md` boundaries 1 and 3).

### 5.2 `L-V1-POLYPHENOL-EXPOSURE-DROP` — V1's finding with V2's compounds, with its falsifier attached

**PMID `43009441`**, *Clin Pharmacol Ther* 2026 — green tea extract **halved pazopanib exposure in humans**.
Open-label, single-dose, fixed-sequence, **15 enrolled / 14 completed**; 200 mg pazopanib on Day 1 and
Day 15 against 833 mg GTE daily on Days 10–18. **GMRs (GTE/control): AUC₀₋t 0.53 (90% CI 0.41–0.68),
AUC₀₋∞ 0.57 (0.44–0.74), Cmax 0.44 (0.30–0.64), t½ 1.12 (1.05–1.20).**

**Why V2 must have it: these are V2's compounds** (green tea catechins / EGCG sit in V2's §A "dietary
polyphenols broadly"), and **every interaction model in this repository has assumed polyphenols RAISE
exposure.** This runs the other way, **in humans**.

⚠ **Its falsifier must travel with it and is restated here verbatim in substance:** *the mechanism may be
**absorption-specific** — the **t½ ratio of 1.12 is close to unity**, which points at **reduced absorption**
rather than induced clearance, and **an absorption mechanism is the LEAST likely of the candidates to
transfer to five IV agents**. If the mechanism proves pazopanib-specific and touches none of the five
backbone agents, the lead stops being relevant to this phenotype.* **Pazopanib is indicated in advanced
soft-tissue sarcoma — a sarcoma agent — but it is NOT a VDC/IE agent.** Not an instruction about anyone's
intake.

### 5.3 The standing "no human study" finding — does it hold for V2's candidates too?

**Asked, and the answer is YES, it holds, with one clarification that makes it sharper rather than weaker.**

V1's standing finding after six runs: **there is NO human study of any V1 compound with ANY of the five
VDC/IE backbone agents** (vincristine, doxorubicin, cyclophosphamide, ifosfamide, etoposide) — every entry
in V1's interaction map is class-benchmark data, a non-chemotherapy probe, or rodent oral-route data the IV
backbone does not use.

**For V2's candidate set the same gap holds, and V2's set is largely a subset of V1's** — ascorbate, vitamin
E, NAC, selenium, zinc, folate/B12, omega-3, and "dietary polyphenols broadly" overlap V1's compounds or
sit in the same evidence class. **Two clarifications V2 should not be allowed to miss:**

1. **The nearest-thing-to-an-exception is not an exception.** `43009441` is a **human** study of a V1/V2
   compound with an **anticancer** drug — but **pazopanib is not one of the five**, and the interaction
   runs through **oral absorption**, a route **none of the five IV agents uses**.
2. **High-dose IV ascorbate is the one V2-adjacent compound with genuine human oncology trial data**, and
   that data is **not with this backbone**. V2 should state the gap rather than borrow across it.
   **Not verified tonight — flagged for V2 to verify live, not asserted here.**

### 5.4 Compounds serving both vectors — cross-vector preference

Carried **unchanged** from `v1-summary-v6.md` §8; **no specialist was re-run and no tier moved.** Flagged
for downstream preference: **curcumin · EGCG / green tea catechins · quercetin · omega-3 EPA/DHA ·
selenium · zinc · thymoquinone · ascorbate · vitamin D**.

⚠ **Two corrections from night 15 that must travel with these and are easy to lose:**
(a) **Thymoquinone's CYP inhibition is a CYP2C9 story (IC50 0.5 µM), NOT a CYP3A4 one (25.2 µM)** —
a ~50× difference the Era-A files had **backwards** (PMID `29989011`).
(b) **The curcumin–topoisomerase-II line is RETRACTED, not corrected** — `17689184`'s replacement
(`17433521`) is about CYP inhibition and **does not support the claim**. **It matters here because the
backbone carries two Topo-II agents**, so a retracted Topo-II interaction is a gap in the map, not a
cleared risk.

### 5.5 Flags to V3

- **CDK2/CDK9 and BTX-A51 are a shared V1/V3 node** (V3's synthetic-lethality specialist holds
  `NCT04553133` and `NCT06414434`). **The ranking argument in §4.4 is V1's; the agents are shared.**
- **Minnelide / Pol II is a shared V1/V3 node** and the **botanical-confusion warning must travel with
  every mention in either vector** — now with the 69% / 38% / cerebellar figures attached (§4.3).
- **The TE441T label conflict (§2.6) touches every V3 branch-split result too**, not only V1's.

## 6. Per-entry tier, mechanism, driver applicability

**Every entry this addendum touches, with the three axes kept separate** (`sarcoma-contract`). *"Evidence in
CIC-DUX4 specifically"* is answered for each, because for most of V1 the honest answer is `None direct`.

| Entry | Tier | Mechanism (molecular) | Evidence in CIC-DUX4 specifically? | Confidence / Directness | Feasibility |
|---|---|---|---|---|---|
| **CDK2 + CDK9 co-inhibition** (tagtociclib + an unnamed CDK9i) | **Preclinical-Animal** | CDK2 drives G1/S via cyclin E–Rb; **CDK9 phosphorylates Pol II CTD Ser2 for productive elongation**; both sustain **MYC-driven transcription**, whose suppression reduces proliferation and raises apoptosis | **YES — direct.** Patient-derived lines + matched xenografts from **CIC::DUX4 AND CIC::NUTM1** tumours (PMID 42972022) | **Directness high for a CIC-class driver (spans D1 + D2 ≈ 0.42); NOT fusion-agnostic.** One group, one paper, abstract-level, **n not stated**, no head-to-head vs CDK4/6i | **CDK9 leg F3** (`NCT06414434` BTX-A51, PHASE1, ACTIVE_NOT_RECRUITING, **"CIC-Rearranged Sarcoma" named**, verified live 2026-12-27). **CDK2 leg F4** (`NCT04553133` SCLC/ovarian/breast, **no sarcoma**) |
| **CDK4/6 inhibition** (palbociclib, ribociclib, abemaciclib) | **Established** (HR+/HER2− breast) / **Clinical-Trial** (sarcoma) / **Preclinical-Cell** (the branch-expression rationale) | ATP-competitive CDK4/6 inhibition → Rb hypophosphorylation → E2F restraint → G1 arrest. **Cytostatic, not cytotoxic** | **NO.** `n = 0` of 3 CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix — **confirmed on a second resource tonight.** Every dependency number is **Ewing-proxy P1** | **Driver-robustness UNMEASURED on the CIC branch** — not refuted. **Demoted below CDK2/CDK9** (§4.4) | **F1 HR+/HER2− breast ONLY; F2 this phenotype.** `NCT04040205` RECRUITING but **requires a CDK-pathway alteration never measured here**; CAMPFIRE `NCT05440786` **Ewing-only, ACTIVE_NOT_RECRUITING** |
| **Minnelide** (water-soluble phosphate prodrug of triptolide) | **Preclinical-Animal** for the CDS result · **Clinical-Trial** for the human safety profile | Inhibits **RNA Pol II–mediated transcription via XPB/ERCC3**, altering **RPB1 (POLR2A)** phosphorylation → **RPB1 degradation → apoptosis** | **YES — direct.** Selective for CDS in human-derived CDS lines, with efficacy in an **immunocompetent CIC::DUX4 dFLEx GEMM** and human CDS xenografts (PMID 42302177) | **The strongest CIC-DUX4-direct preclinical result in V1's scope** — and found by an **unbiased** transcription-library screen, not a candidate guess | **F3–F4.** No approval anywhere. ⚠ **NOT a botanical, NOT dietary, NOT a supplement** (§4.3) |
| **The CIC-branch cyclin/CDK expression signature** | **Preclinical-Cell** (expression only) | `CCNE1` + `CCND2` above the Ewing maximum (cyclin-E1/CDK2 bypass of the cyclin-D–CDK4/6 node); `CCND1`, `CDK4`, `CDK2` 3/3 below the Ewing median; `RB1` low | **Computed on the 3 CIC-DUX4 lines in the DepMap 24Q4 EXPRESSION matrix** — so yes for expression, **no for dependency** | **0.80** the split is correctly measured; **≈0.40** that it predicts CDK4/6i resistance. `n = 3` is a **direction**, p-floor 3.4 × 10⁻⁴ = complete separation, **not a probability** | N/A (expression) |
| **Berberine oral bioavailability** | **Preclinical-Animal** (rat PK) | Extensive first-pass metabolism plus **P-glycoprotein-mediated intestinal efflux**; TPGS raises exposure by modulating P-gp | `None direct` | **0.95** the figure is correctly sourced. ⚠ **0.68% in RATS** (PMID 21637946), **not "~1%" and not human** | N/A |
| **Minnelide human toxicity** | **Clinical-Trial** | — | `None direct` (GI cancers) | **0.95.** Grade ≥ 3 in **69%**, neutropenia **38%**, **2 concentration-linked severe cerebellar toxicities**, ORR 4% (PMID 38169017) | — |

### 6.1 Atypical-case / driver-applicability note (golden rule 9 — checked, not assumed)

| Node | Driver applicability |
|---|---|
| **CDK2 / CDK9** | **DRIVER-CONTINGENT toward the CIC class.** Its evidence is in **fusion-positive** models (CIC::DUX4 + CIC::NUTM1) → **D1 + D2 ≈ 0.42.** If the driver is **D4 (phenocopy, ~0.306)** this evidence **may not apply** — and D4 is tied with D1. The *target* (MYC-driven transcription) is plausibly fusion-agnostic; **the evidence is not.** |
| **CDK4 / CCND1** | **UNMEASURED on the CIC branch** — `n = 0` CRISPR. The dependency evidence is **Ewing-proxy P1**, i.e. it speaks to the D4/Ewing-like side. **Not "driver-robust"; not "refuted" either.** |
| **Minnelide / Pol II–XPB** | **Evidence is CIC-DUX4-direct (D1-branch).** The *mechanism* — global Pol II dependence of a fusion-driven super-enhancer program — is plausibly fusion-agnostic, **but that is a mechanistic argument, not a measurement.** |
| **Throttle legs A (RAS/ERK) and B (BRD4)** | **Driver-robust finding STANDS (Sim 8)**, untouched tonight. ⚠ Leg B's **CIC-DUX4 citation is separately unsupported** (`38275898` contains zero mentions of BRD4). |
| **All dietary / supplement entries** | **Fusion-agnostic**, and limited by **concentration mismatch**, not by driver. Unchanged. |

⚠ **The ~5% note, stated because it is this case.** Roughly 5% of tumours presenting as CIC-rearranged
sarcoma on clinical and histological grounds carry **no confirmed fusion** on genomic testing — **this index
phenotype is in that subgroup.** Every entry above whose evidence comes from **fusion-positive** models
(CDK2/CDK9, Minnelide) is therefore flagged **possibly inapplicable**: its models have a fusion this tumour
has not been shown to have. **Fusion-agnostic entries (the dietary track, legs A and B) may apply
regardless.**

---

## 7. Forward Hypotheses

**Proposed PER NODE, not as a family** — `leads-register.md` candidate item 1 declined *"the
transcription-machinery family"* as too broad to carry a kill criterion and directed *"re-propose per node,
never as a family."* Both entries below are single nodes with their own falsifiers.

> **Two-lane rule (golden rule 5):** these are the **forward** lane. The confidence and feasibility axes
> annotate them; they do **not** prune them. Both are `Theoretical`/`Mechanistic` and neither is dressed as
> evidence.

### [Forward Hypothesis N16-1] — The CIC branch's cyclin/CDK signature is a *CDK2-dependence* signature, and the right experiment is a **within-branch contrast**, not another branch split

**Tier: `Mechanistic`.** *(Builds on `L-V1-CDK-BRANCH-RESISTANCE` and reframes its experiment.)*

**Statement.** The CIC-branch signature — `CCNE1` and `CCND2` **above the Ewing maximum** with `CCND1`,
`CDK4` and `CDK2` **below the Ewing median** — is better read as **a cell cycle that enters S-phase through
cyclin E1–CDK2 rather than through cyclin D1–CDK4/6** than as a general "resistance signature". If so, the
**ratio** `CCNE1 / CCND1` is the discriminating quantity, not any single gene, and it should **predict the
relative potency of a CDK2 inhibitor versus a CDK4/6 inhibitor within a single lineage.**

**Mechanistic basis.** Cyclin E1–CDK2 phosphorylates Rb at sites overlapping cyclin D–CDK4/6 and can
license S-phase entry independently of the D–CDK4/6 node; this is the canonical CDK4/6i-bypass route.
PMID **38438376** (a **DepMap reanalysis**) reports that palbociclib-**resistant** lines are instead
*"sensitive to Cyclin E1, CDK2 and SKP2 knockout/knockdown"* — which is the **positive** form of the same
claim and makes CDK2-dependence, not merely CDK4/6-resistance, the testable prediction. It also supplies
the independent reason to expect PMID 42972022's CDK2 result in this disease.

**Why this is not what night 15 proposed.** Night 15's falsifier was a **between-branch** palbociclib
comparison (3 CIC lines vs the Ewing IQR). **That design has now failed its adequacy gate twice**, most
recently on `n_both = 6 < 8` (§4.2), and it will keep failing because the CIC branch has **at most one
line with any pharmacology** and that line's label is contested. **A design that cannot reach its own
adequacy bar is not a falsifier.** The within-lineage ratio contrast does not need the CIC branch at all.

**Design that would test it.** In the **24 Ewing lines in the DepMap 24Q4 expression matrix**, rank by
`CCNE1 − CCND1` (arithmetic difference of medians on native `log2(TPM+1)`, no pseudocount, declared before
the run), then test whether that rank predicts the **within-line difference** between CDK2-arm and
CDK4/6-arm sensitivity in GDSC2. **Pre-register `n_both` first** (§4.2's lesson): **the gate is `n_both ≥ 8`
for BOTH arms**, and if GDSC2 lacks a CDK2-arm compound in ≥ 8 of the 24, the design is **declared not
evaluable and the bar is not lowered.** The CRISPR version — does `CCNE1 − CCND1` rank predict
`CDK2` minus `CDK4` gene effect across the **27 Ewing lines in the DepMap 24Q4 CRISPR matrix** — has a
**larger** `n` and should be run first; `n_both` for expression ∩ CRISPR is **17** and must be reported as
the n the claim rests on (ADR-0031).

**Falsifier, stated before the work.** **If `CCNE1 − CCND1` rank does NOT correlate with the CDK2-minus-CDK4
dependency differential across the Ewing CRISPR lines, the hypothesis fails** — the signature is then a
lineage or proliferation-rate correlate, not a CDK-routing signature, and `L-V1-CDK-BRANCH-RESISTANCE`
should be **downgraded rather than carried**. It also fails if the correlation is driven by overall
proliferation rate, which **must be included as a covariate** — that is the specific confound PMID 38438376
exists to warn about (*"inappropriate proliferation assays"*), and failing to control for it would repeat
the error the anchor paper is about.

**Why it has not been tested.** No one has needed a CIC-vs-Ewing CDK-routing distinction before; and this
repository reached for a between-branch design because ADR-0029 trained it to split by branch. **Splitting
by branch is the right default and the wrong tool here** — the branch has `n = 3` expression lines, `n = 0`
CRISPR lines and `n ≤ 1` pharmacology lines, so **the within-lineage contrast is the only adequately
powered route available.**

### [Forward Hypothesis N16-2] — If the CIC-branch dependency is on **global Pol II throughput** rather than on any one CDK, then CDK9, CDK7 and Pol II–XPB inhibition should be **mutually substitutable**, and that is directly falsifiable

**Tier: `Theoretical`.** *(Original to this reconciliation; built on the §4.5 convergence.)*

**Statement.** Three independent results now point at transcriptional dependence in CIC-rearranged sarcoma:
Minnelide via **XPB/ERCC3 → RPB1 degradation** (PMID 42302177), **CDK9** with CDK2 via **MYC-driven
transcription** (PMID 42972022), and **BTX-A51** (CDK9/CDK7/CK1α) in a phase-1 trial that **names the
disease** (`NCT06414434`). **If the underlying dependency is on total Pol II throughput at
super-enhancer-driven loci, these should be substitutable** — different entry points into one rate-limiting
step. **If instead each works through a distinct non-overlapping mechanism, they should be additive or
synergistic, and the "throttle" framing is wrong.** **The two predictions are opposite, which is what makes
this worth running rather than asserting.**

**Mechanistic basis.** A fusion-driven super-enhancer program is disproportionately dependent on **elongation
and re-initiation**, not on steady-state Pol II abundance: CDK9 licenses productive elongation (CTD Ser2),
CDK7 licenses initiation and CDK9 activation (CTD Ser5 + CAK), and XPB is the TFIIH translocase required
for promoter opening. **All three act on one pathway at different steps**, which predicts epistasis rather
than additivity if throughput is the limiting quantity.

**Design that would test it.** A **pairwise combination matrix** (Bliss or Loewe, declared before the run)
of a CDK9 inhibitor, a CDK7 inhibitor and triptolide across the available **human CIC::DUX4 lines** — and,
critically, **`IB120` should be included**, the fourth CIC-DUX4 line surfaced tonight (§2.2) and absent from
both DepMap and Cell Model Passports. **Adequacy gate declared first:** each single agent must produce a
measurable effect in each line, or the combination cell is uninterpretable — **the Sim 35 pattern, where a
positive control failed on a bar unreachable by construction.** **This is a wet experiment; it is not
runnable in silico in this resource**, and it is recorded as a design so its absence stays visible.

**Falsifier, stated before the work.** **If the pairwise combinations are additive or synergistic rather
than epistatic, the "one rate-limiting step, three entry points" hypothesis fails** and the three agents
must be carried as three separate mechanisms with three separate rationales. It **also** fails, in the
other direction, if **triptolide's effect is indistinguishable across all lineages** — global Pol II
inhibition that is not CDS-selective would make the Minnelide result a potency artefact of the screen
rather than a dependency, and PMID 42302177's own selectivity claim is the thing to check first.

⚠ **Both hypotheses inherit the compartment caveat and it is not optional.** Every node here acts on
**transcription in cycling cells**. `CASE-BASELINE.md` §4 places that in the **chemo-sensitive bulk**, which
has been cleared twice. **Neither hypothesis addresses the persister reservoir, and neither should be
read as doing so.** ⚠ **The `GPX4` "reservoir-disjoint" framing is NOT restated** — it carries `[VERIFY]`
for two independent reasons, so "the reservoir is a separate arm" is not available as a premise here.

---

## 8. What I could not establish

### 8.1 The central gaps, stated first

1. **Whether TE441T is a CIC-DUX4 line.** §2.6. Two primary resources, same RRID, two disease labels.
   **Not resolved in either direction, and deliberately not asserted.** The cheapest next check — DepMap's
   `OmicsFusionFiltered.csv` for a CIC–DUX4 call on `ACH-000772` — was **not run**: the sim data
   directories are gitignored and absent from this worktree, and `depmap.org/portal/api` is a standing
   bot-verification block.
2. **Whether the CIC signature predicts CDK4/6i resistance.** The row's own falsifier has been
   **unrunnable for two consecutive nights** (`n_both = 6 < 8`). **Two nights of survival without a
   runnable falsifier is not two nights of corroboration**, and FH-N16-1 exists because of it.
3. **Whether CDK2 or CDK9 is a *dependency* on the CIC branch.** `n = 0` CRISPR lines. PMID 42972022's
   xenograft result is the only functional evidence, **from one group, read at abstract level, with no `n`
   stated anywhere in the abstract.**
4. **`n` for PMID 42972022** — number of patient-derived lines, mice per arm, independent tumours. **Full
   text not retrieved.** No number was invented.
5. **`SKP2` expression on the CIC branch** — named by PMID 38438376 as a resistance-arm marker,
   **not measured in Sim 41**. Recorded as a gap and **not filled post hoc.**
6. **A human absolute-bioavailability figure for berberine.** Not found in four PubMed queries; the
   sourced figure is **rat**.
7. **Which underlying screen the Cell Model Passports `crispr_ko_data` flag refers to** (Sanger-only vs
   Sanger+Broad merged). Does not affect the `0 of 3`, which is zero under either reading.
8. **BioGRID ORCS on the cell-line dimension.** 401 (key) · 403 (Cloudflare) · JS file browser. **Blocked,
   not searched; nothing concluded from it.**
9. ***IB120*'s own data.** Surfaced as a fourth CIC-DUX4 line (§2.2) but **not retrieved**. No claim is
   made about it.
10. **`K1` — immune-infiltrate data on the index phenotype — is UNRESOLVED for a FOURTEENTH consecutive
    night.** It **does not exist**. **Stated, not modelled around: no conclusion in this addendum needs it
    resolved, and nothing here models around it.**

### 8.2 Named as NOT SEARCHED (ADR-0026 — a claim about the search, never about the world)

ArrayExpress / BioStudies · SRA · Project Achilles legacy deposits · Chinese and Japanese registry screens ·
EU CTIS, PMDA, Health Canada, jRCT (**every regulatory statement in this addendum is US-only**) · DepMap's
own fusion-call table · the DepMap portal model page for `ACH-000772` · PMID 42972022 full text · PMID
38438376 full text (abstract only) · the 665 *Tripterygium* toxicity records beyond counting them.

### 8.3 Red-team pass (ADR-0017, Part D)

1. **Load-bearing assumption.** That **DepMap's `OncotreeSubtype` correctly identifies the 3 CIC-DUX4
   lines.** Everything branch-related in this repository, in every vector, rests on it — and tonight found
   that **one of the three is labelled differently by two other primary resources.**
2. **Disconfirmation — searched as hard as for support, and it partly worked.** I tried to kill §2.6 with
   **PubMed (0 records), Europe PMC full text (7 papers, none characterising TE441T as CIC-DUX4), and
   `"CVCL_1754"` (0 records)** — the finding survived. In the **other** direction, the strongest evidence
   *against* my own ranking promotion is that **CDK2 is 3/3 BELOW the Ewing median** (no selectivity
   argument) and that **PMID 35982377 reports the opposite direction** for the cyclin-D arm; both are
   reported in §4, not buried.
3. **Alternative outside my lane.** If the real dependency is **MYC level** rather than any CDK, then CDK2,
   CDK9, CDK7 and Pol II are all **interchangeable proxies** and the node is "MYC output", which belongs to
   **no single vector**. It is mechanistically real and fits the same data. **Flagged as a possible
   supplementary team, NOT forced into V1** (golden rule 8).
4. **Flip test.** If TE441T is **not** CIC-DUX4: the branch is `n = 2`, the GDSC pharmacology leg has **zero**
   CIC lines, `L-NAD-feed-naprt-cic` loses its only observation, and the **`RB1` leg of the CDK signature
   disappears entirely** (only TE441T was below the Ewing minimum). **`CCNE1` and `CCND2` survive** — both
   are complete separations carried by all three lines, so 2/2 still separates. **The branch-difference
   half survives the flip; the `RB1` leg does not.** Entries tagged accordingly.
5. **Steer audit.** The dispatch told me PMID 42972022 is *"closer Directness than anything behind CDK4"*
   and invited a ranking change. **I tested it rather than confirmed it**: I re-read the abstract live,
   recorded four things it does **not** show (§4.1), found that **the expression data gives CDK2 no
   selectivity advantage at all**, and concluded the promotion holds **only on Directness, tier and
   named-disease feasibility** — while the **whole leg stays demoted** on the ADR-0021 compartment caveat.
   **A steer reframes the search; it supplied no tier here.** I also **disagree with the coordinator's
   own reading** in one respect and say so in §9.2.

---

## 9. Proposed register rows and ranking changes — FOR THE COORDINATOR, not written by me

**I do not write `leads-register.md` or `findings-ranking.md`.** These are proposals. Each carries the
independence axis and a kill criterion **stated before the work**, per the mandate.

### 9.1 Proposed updates to existing rows

| Row | Night | Proposed confidence + basis | Independence axis | Kill criterion | Status |
|---|---|---|---|---|---|
| **`L-D1-CRISPR-N0`** | **16 — night 2** | **0.99, unchanged in value but materially stronger in basis.** Confirmed in a **second independent resource**: Sanger Cell Model Passports, canonical complete model list (1,984 models, sha256 `333affaa…` computed in session). **`0 of 3`** — TE-441-T present with `expression_data: true` / `crispr_ko_data: false`; the two NCC lines **absent from the resource entirely**; **0 `CIC`-annotated models in all 1,984**. **Adequacy gate `K-16-S1(b)` PASSES — 10 Ewing-annotated models DO carry CRISPR there**, so the absence is informative, not vacuous | **YES — data** (different consortium, different registry, different file, different script) | — (a constraint, not a lead) | `CORROBORATED`, **3 routes across 2 resources.** ⚠ Still a **BLOCK, not a biological kill.** **Searched tonight:** Project Score / CMP, GEO, bioRxiv/medRxiv via Europe PMC. **BLOCKED:** BioGRID ORCS (401 key · 403 Cloudflare · JS browser). **NOT SEARCHED, named:** ArrayExpress/BioStudies, SRA, Asian registries |
| **`L-V1-CDK-BRANCH-RESISTANCE`** | **16 — night 2** | **PROPOSE SPLITTING THE ROW** — see §9.2. **(a) branch-difference: 0.80**, up from 0.45. **(b) resistance-direction: 0.40**, from 0.45 | **YES — data** (a new gene panel: `CDK2`, `CDK9`, `CCND1`, `CDK4`, `CDKN2A` were not in night 15's panel). ⚠ **The `direction` axis was ATTEMPTED and NOT ACHIEVED** — `K-41-E1/E2/E3` were not evaluable, so **no direction-axis night may be claimed** | **(a)** fails if housekeeping fires or the separation does not survive a second panel — **did not fire, 0/5**. **(b)** unchanged and **STILL UNEXECUTED**: if the CIC lines sit inside the Ewing IQR for palbociclib sensitivity it fails | `EXPLORING`. ⚠ **Two of night 15's four facts are withdrawn or weakened** (`CDK6` dead as a branch claim; `RB1` weak). ⚠ **The falsifier has been unrunnable for two consecutive nights** |
| **`L-V1-CITATION-DEFECT`** | **16 — update, not a new row** | **0.95 unchanged.** **Defect #14 by class, and it is a NEW class:** the berberine *"~1%"* figure is **sourceable (PMID 21637946, 0.68%) but was carried stripped of its species and route** — a rat oral-gavage number restated as a bare percentage. The first thirteen were **wrong identifiers**; this is a **correct figure with its provenance removed.** **The `[VERIFY]` is CLEARED and the "~1%" wording is RETIRED** | **YES — data** (a compound and a defect class neither of the three prior agents touched) | — (a defect record) | **Recorded, NOT retro-fixed in the Era-A files** (ADR-0025 §1). Also clears the **Minnelide toxicity `[VERIFY]`** via PMID 38169017 |

### 9.2 Why `L-V1-CDK-BRANCH-RESISTANCE` should SPLIT — and where I disagree with the coordinator

**The coordinator's reading:** the branch-difference half is strengthened; the resistance-direction half now
rests on `CCNE1` plus PMID 38438376 alone, with two of night 1's four facts weakened or withdrawn — **so a
modest raise, not a large one.** **I agree with the direction and disagree with the shape.**

**Where I disagree — the resistance half gained more than "CCNE1 alone".** `CCND1` is **3/3 below the Ewing
median (−1.3605)** and PMID 38438376 names **`CCND1` explicitly** as a sensitivity marker. So the anchored
marker count went from effectively **one** to **two**, and the second is new tonight. The coordinator's
summary understates that.

**Where I think restraint is nonetheless right, for reasons the coordinator did not name:**

1. **Two markers, ONE anchor.** `CCNE1` and `CCND1` are both anchored to **the same single publication**.
   That is one source read twice, **not two independent lines** — the identical error §1.2 D-16-A flags in
   `findings-ranking.md` ("High (convergent)" across three sims reading one matrix). **I will not make it
   here.**
2. **`CDKN2A` opposes**, 2/3 below the median — stated, not dropped.
3. **The anchor's direction is contested** (PMID 35982377), and the two papers are not commensurable.
4. **An expression-for-knockout transfer gap.** PMID 38438376's biomarkers are grounded in
   **knockout/knockdown** sensitivity — **the exact assay this branch has `n = 0` of.** Transferring a
   CRISPR-anchored rule to a branch with no CRISPR data, via expression as proxy, is a real inferential
   step and it is unmeasured.
5. **The falsifier is unexecuted for a second night.** **This is decisive for me.** A hypothesis that has
   survived two nights *because its test could not be run* has not been tested twice.

**So: split, rather than one blended number** — the precedent is `L-NAD-kmo`, where the register split an
expression observation that strengthened from a mechanism that failed, rather than averaging them.

- **(a) "The CIC branch has a distinct cyclin/CDK expression signature" → `0.80`.** Complete separation on
  two genes, 3/3 on three more, housekeeping 0/5, two independent panels. **Capped at 0.80 by `n = 3`** and
  by one contested label.
- **(b) "That signature predicts CDK4/6i resistance" → `0.40`.** Down slightly, because **withdrawing the
  `CDK6` leg and weakening `RB1` costs more than adding `CCND1` gains** when `CCND1` shares `CCNE1`'s only
  anchor.

**A single blended number would hide that the two halves moved in opposite directions**, which is the exact
signal the register exists to preserve.

### 9.3 Proposed NEW row

| Row | Claim | Night | Confidence + basis | Tier | Independence axis | Kill criterion (**stated before the work**) | Status |
|---|---|---|---|---|---|---|---|
| **`L-V1-TE441T-LABEL`** | **A label conflict sits on one third of the CIC-DUX4 branch, and it is the line that carries the branch's only pharmacology** | **16** | **0.90 that the CONFLICT is real and correctly documented. NO confidence in either resolution, and none is asserted.** DepMap `Model.csv` labels `ACH-000772` / RRID `CVCL_1754` **`CIC-DUX4 Sarcoma`**; **Cellosaurus `CVCL_1754` and Sanger CMP `SIDM01173` both label it `Rhabdomyosarcoma`**. **PubMed: 0 records** under any of three spellings; **Europe PMC full text: 7 papers, NONE characterising it as CIC-DUX4** and those with identifiable context using it as a **rhabdomyosarcoma** line (21437217, 34359977, 30704460). By contrast the other two lines **are** properly founded — PMID **31898195** names *"the two previously reported patient-derived CDS cell lines, NCC-CDS1-X1-C1 and NCC-CDS1-X3-C1"* | — (a **provenance** constraint; no evidence tier, and not a finding about biology) | **YES — data AND method.** Reached **independently by two agents on two routes in one night**: the coordinator from Cellosaurus RRID cross-references, this lane from the CMP canonical model list plus a **Europe PMC full-text** search neither had run | **If DepMap's `OmicsFusionFiltered.csv` carries a CIC–DUX4 fusion call for `ACH-000772`, or any source gives a primary characterization of TE441T as CIC-DUX4, the concern is DISCHARGED** and the line's membership is corroborated rather than single-source | `EXPLORING`, night 1. ⚠ **DO NOT assert that TE441T is or is not a CIC-DUX4 line.** ⚠ **Not a retrofit** — ADR-0031 says existing artifacts are not retro-edited and **no number anywhere is retracted by this row.** ⚠ The named next check (**the DepMap fusion table**) is the **cheapest open item in this lane** |

⚠ **One double-counting guard, stated so a later night cannot inflate it.** The coordinator queried CMP
`/models/SIDM01173` and this lane enumerated the **whole CMP model list**. **Those are two routes into ONE
resource on ONE night, and they are ONE data-axis night for `L-D1-CRISPR-N0`, not two.** The *label*
finding is the one with genuinely independent routes, because the Europe PMC full-text leg and the
`31898195` asymmetry were reached only here.

### 9.4 Proposed row DEFERRED, not opened — and why

| Candidate | Proposal |
|---|---|
| **`L-V1-POLII-THROTTLE`** — Minnelide / Pol II–XPB as a V1 node | **Register item 10's precondition is now MET** (identity resolved, toxicity sourced, warning intact — §4.3), so it **may be opened**. **But I propose opening it at `0.30` and as a PER-NODE row only**, never as part of a "transcription family" (candidate item 1's direction). Its kill criterion, **stated before the work**: *if triptolide's anti-proliferative effect is indistinguishable across lineages — i.e. not CDS-selective — the node is a global-cytotoxicity artefact of the screen rather than a dependency, and the row dies.* **PMID 42302177's own selectivity claim is the thing to check, and I did not check it tonight** (full text not retrieved). **I therefore recommend the coordinator open it at 0.30 or hold it one more night, rather than taking my 0.30 as examined.** |

### 9.5 Proposed `findings-ranking.md` changes

1. **Correct the three rows in §1.2** (lines 157, 156, 155/140) with the wording given there.
2. **Add** the Project Score second-resource confirmation to the `L-D1-CRISPR-N0` row (line 538), replacing
   *"NOT searched, named: Project Score/Sanger, BioGRID ORCS, GEO custom screens, bioRxiv"* with the
   **searched/blocked/not-searched** table from §2.5 — **three of those four are now searched.**
3. **Add** `L-V1-TE441T-LABEL` as a provenance row in the same group as `L-METHOD-COHORT-IDENTITY`
   (ADR-0031 family), **not** as a biology row.
4. **Add** the third cohort intersection to the ADR-0031 running set: **DepMap-expression ∩
   GDSC2-palbociclib = 6 of 24**, alongside expression 24 / CRISPR 27 / both 17.
5. **Re-order** V1's cell-cycle leg: **CDK2/CDK9 above CDK4** — with the ADR-0021 compartment caveat
   applied to **both**, and with the note that **neither node is evidenced across the driver posterior**
   (§4.1).

---

## 10. Tooling, verification and compliance record (2026-12-27)

| Step | Result |
|---|---|
| `scripts/dispatch.py check` | **exit 0** — run v6; `openmed` 1.5.2; all five output dirs present; grounding runnable offline |
| **OpenMed NER grounding** (`--team v1-lead`) | **RAN, exit 0.** 43 entities submitted, **83 rows** returned (`chemical_detection_pubmed` + gene/disease models). **NOT a fact-check** — it confirms the names are recognised biomedical terms and nothing more |
| **Live PMID reads** (NCBI E-utilities, this session) | **42972022** (full abstract, re-read rather than taken from the register) · **42302177** · **41279843** · **31898195** · **21637946** · **38169017** · **38438376**. **7 identifiers, all resolve, all titles read against the claim each carries here.** |
| **Live registry verification** (ClinicalTrials.gov API **v2**) | **`NCT04553133`** PHASE2 / ACTIVE_NOT_RECRUITING / updated **2026-05-06** / SCLC + ovarian + breast, **no sarcoma** · **`NCT06414434`** PHASE1 / ACTIVE_NOT_RECRUITING / **2026-07-01** / conditions include **"CIC-Rearranged Sarcoma"** · **`NCT04040205`** RECRUITING / PHASE2 / **2026-07-28** / chondrosarcoma + osteosarcoma + soft-tissue sarcoma, intervention abemaciclib · **`NCT05440786`** CAMPFIRE ACTIVE_NOT_RECRUITING / PHASE2 / **2026-10-20** / **Ewing only**. **None changed vs night 15.** ⚠ **EU CTIS, PMDA, Health Canada and jRCT NOT searched — every regulatory statement here is US-only.** |
| **Data** | Sanger CMP canonical model list, **sha256 `333affaa690c9f7e517467a6f78b00ffb418cb8449e2eb1cc5d93d85f7b0862e`**, computed in session from the bytes received, **not copied from a landing page** (ADR-0027). CMP `/datasets` read live. **No DepMap file was downloaded or re-split by this lane** |
| **Blocks, named as blocks** | `api.cellmodelpassports.sanger.ac.uk/models` **HTTP 500** at page 4 (enumeration declared UNSATURATED and discarded) · `orcsws.thebiogrid.org` **HTTP 401**, 32-char key required · `orcs.thebiogrid.org/Download` **HTTP 403** Cloudflare interstitial · `downloads.thebiogrid.org` JS file browser, 3 guessed paths **404** · `depmap.org/portal/api` bot gate (carried) |
| `research_models.py` | **NOT RUN — a deliberate choice, not an exit-3 failure.** Tonight's literature was six targeted identifier reads and one full-text index query, not a wide survey needing a reranker. **No score is reported anywhere in this file.** |
| **Sims** | **None run by this lane.** Sim 40 **not re-run** and the retinoid/VDR panel **not re-split**. Sim 41 was run by the coordinator; **I did not run, re-run, re-cut or write anything under `sims/41-*`.** |
| **`.claude/` writes** | **NONE.** `handoff/pending-claude-dir-n15/v1-lead.md` was read and used as the authoritative definition **in-session** and was **not copied into `.claude/`**. *(Path note, 2027-01-01: that directory was applied and deleted on 2026-12-29 under ADR-0036; the same definition is now `agent-mandates/v1-lead.md`.)* |

### 10.1 `SCOPE.md` self-check over this file

| Boundary | Check |
|---|---|
| 1 — no assessment of any individual's regimen | **PASS.** No compound is framed helping / neutral / harmful for a person. §5.1's ROS collision is written as a **disease-mechanism conflict between two vectors**, not as advice. |
| 2 — no dosing | **PASS.** Every number is **what a published study administered**, in prose, with its citation: 200 mg pazopanib / 833 mg GTE (PMID 43009441); rat IV 1.0 mg/kg vs oral gavage 100 mg/kg (PMID 21637946). **No column a reader can read down and act on.** |
| 3 — no start / stop / delay / substitute / sequence | **PASS.** §4.4's re-ordering is a **ranking of evidence quality**, explicitly inside a leg that stays demoted. |
| 4 — no timing to anyone's window | **PASS.** No treatment-window claim is made. |
| 5 — not a second opinion | **PASS.** `NCT06414434` and `NCT04040205` are reported as **registry facts and observations about protocol documents**; eligibility is determined by those trials' investigators and by no one else. |

### 10.2 Constraint compliance for this dispatch

Specialists **not** re-run (files current) · **no** PR, **no** commit, **no** email, **no** contact with the
owner · `leads-register.md` and `findings-ranking.md` **not written** — proposed to the coordinator in §9 ·
Sim 40 **not re-run** · `sims/41-*` **not touched** · night 15's 25 identifiers **not re-verified** ·
night-15 candidate-register triage **not re-done** · the `GPX4` unqualified disjoint framing **not
restated** · **K1 stated, not modelled around** (§8.1 item 10) · written **incrementally**, section by
section, as each thread landed.

*Night 16, 2026-12-27. Addendum to `v1-summary-v6.md`, which remains the V1 baseline and is not edited by
this file. Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not
a testing or treatment recommendation.*
