# V1 (Rate Limiting) — Addendum to `v1-summary-v6.md`, night 16 (2026-12-27)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person**
> (`SCOPE.md`, normative). Nothing here assesses any individual's concurrent regimen, produces dosing,
> recommends starting / stopping / delaying / substituting / sequencing any therapy, times anything to
> anyone's treatment window, or serves as a second opinion.

> **Written incrementally, section by section, as each thread landed** (the owner's mandated mitigation
> for two-lane nights). A section marked `IN PROGRESS` was not reached before the night closed.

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
| *(to be filled as each thread lands — this table is written last within each thread, never at the end of the night)* | | |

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

## 4. Ranked candidates (V1, after night 16)

`IN PROGRESS`

## 5. Cross-Vector Flags

`IN PROGRESS`

## 6. Forward Hypotheses

`IN PROGRESS`

## 7. What I could not establish

`IN PROGRESS`
