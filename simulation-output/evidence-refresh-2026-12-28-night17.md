# Evidence refresh — 2026-12-28 (night 17)

**Window:** the last 24 hours, 2026-12-27 → 2026-12-28. **Four sources queried, all four answered.**
ADR-0020 lane. **Symmetric by design: this lane can refute as well as confirm.**

> Research and hypothesis generation only. Not medical advice, not a diagnosis, not a testing
> recommendation, and not about any individual (`SCOPE.md`).

---

## 0. Provenance of the scan itself — stated honestly

**The four source queries were run by the coordinator before dispatch, not by this lane**, which was
instructed not to spend budget re-running them. **This file records a coordinator result for the search
coverage, and an independent orchestrator verification for the identifiers.** A later night must read it
that way — the same convention night 16 used for its archive.org nil return.

**What this lane DID verify itself, live:** all three kept Europe PMC identifiers were re-fetched from
**NCBI E-utilities** via `scripts/pubmed_fetch.py` this session. **All three resolve, all three are real,
and all three returned abstracts.** No identifier in this file is taken on trust.

| Source | Result in window | How a silent nil was excluded |
|---|---|---|
| **Europe PMC** | **3 kept**, peer-reviewed; **0 preprints** | a dedicated `SRC:"PPR"` query over the window returned 0 — a **true nil, not an exclusion** |
| **ClinicalTrials.gov v2** | **nil** | the same query over 7 days returns **16** studies. **2026-12-27 was a Sunday and the registry does not post weekend updates** |
| **CTIS (EU)** | **nil** | 114 sarcoma records, both pages fetched at size 100, sorted on `lastUpdated` **client-side because CTIS accepts its `sort` parameter and then ignores it**; newest record **23/12/2026** (`2023-509500-15-00`, REGOMUNE, regorafenib + avelumab) |
| **archive.org** | **nil** | 40 items over 7 days, **every one** the bulk machine-written *"Second Medical Opinion (2027)"* / *"Segunda Opinión Médica"* series. **Tenth consecutive night with nothing usable. Spend no further budget here** |

**Conference abstracts: correctly not checked.** ASCO (late May/June), ESMO (September/October) and CTOS
(November) are all outside their windows in late December.

---

## 1. The one item with any bearing on this project — and it does not change anything

### PMID **43243094** — *Molecular Heterogeneity of Spindle Cell Sarcomas with Tyrosine Kinase Rearrangement*

*Laboratory Investigation*, 2026-12-27. **Identifier and abstract re-fetched live from NCBI this session.**

**What it is.** A retrospective cohort of **twelve fusion-POSITIVE spindle cell sarcomas** diagnosed
2002–2023, profiled with IHC, **RNA NGS**, a **methylation SNP array**, CNV, and **spatial transcriptomics
(Visium)**. Six *BRAF* rearrangement/mutation, three paediatric *NTRK1*, one *ALK*, one adult *RAF1*, one
paediatric MPNST with *EGFR* tyrosine-kinase-domain duplication. The authors report that **all** detected
rearrangements are potentially therapeutically targetable.

| Axis | Call |
|---|---|
| **Evidence tier** | `Clinical-Trial`-adjacent **observational** — a retrospective case series, **n = 12**. Not a trial |
| **Directness** (`docs/10`) | **P2 — sarcoma, with a named mechanism that is not this tumour's.** **Spindle cell**, not round cell; **fusion-POSITIVE**, which is the defining negation of the index phenotype. It is **not** P1: these are not round-cell-family entities |
| **Confidence that it transfers to the index phenotype** | **0.05** |
| **Alkylator call** (the night-17 fourth axis) | **UNTOUCHED** — nothing in it bears on VDC/IE pharmacology |
| **Changes anything in the catalog?** | **No.** No row, band, tier or posterior moves |
| **`[VERIFY]` status** | **Abstract-sourced.** Every claim above is `[VERIFY]` for any use beyond reading order; full text not read (ADR-0020 §2) |

**The one thing in it worth carrying, and it is methodological rather than biological.** This is a
contemporary demonstration that **a methylation SNP array resolves a morphologically-defined sarcoma group
into distinct molecular entities** — which is exactly the mechanism `CASE-BASELINE.md` §8 names as able to
change this project's baseline in either direction (*"methylation array returns CIC class"* → D4 collapses;
*"returns a non-CIC class"* → Era B hardens into a specific entity). **It adds no new information about the
index phenotype; it is corroboration that the §8 trigger is a real-world workflow and not a hypothetical
one.** That is worth one line and no more.

> ⚠ **And the honest contrast, which is the opposite of an encouraging reading.** The paper's headline —
> *all detected rearrangements are potentially targetable* — is **a selection effect of studying
> fusion-positive cases.** Every one of those twelve patients had a fusion to find. **The index phenotype
> is, by definition, in the complement of that set:** no confirmed fusion on genome sequencing, the ~5%
> genomically-uncharacterized subgroup. So the paper is best read here as **a precise description of what
> this subgroup is excluded from** — a targetable-lesion route that opens only once a fusion is
> identified — rather than as a route this phenotype could take. **It is a reason the driver question
> matters, not progress on it.**
>
> ⚠ **It must NOT be read as "fusion-negative means untargetable."** `CASE-BASELINE.md` §2 records that a
> fusion-negative report is **weak** evidence of fusion absence (FISH false-negative 14–43%; short-read
> callers documented to fail on CIC::DUX4, PMID 24950227), and night 16 demonstrated that on checksummed
> data — DepMap's own filtered fusion table carries **no CIC call** for `ACH-002795`, a line published as
> CIC-DUX4. **Cryptic CIC-DUX4 (D1) still holds ~0.311.**

### The two items kept as real subtype research with no bearing here

- **PMID 43241658** — *Beyond the Midline: imaging clues to differentiate skull base chordoma (subtypes)
  from chondrosarcoma*, *Eur J Radiol*, 2026-12-27. A **narrative review** of CT/MR features; a different
  anatomic site and two different entities. **Directness P3 at best; no bearing. `[VERIFY]`.**
- **PMID 43241940** — *Rectovaginal gastrointestinal stromal tumour presenting as a posterior vaginal
  mass*, *BMJ Case Rep*, 2026-12-27. A single **GIST** case report. **Directness P3; no bearing.
  `[VERIFY]`.**

### Dropped (1)

**PMID 43243040** — *Orthoplastic service model implementation … microvascular extremity reconstruction*
(*Injury*). Sarcoma appears only in passing in a reconstruction series. **Not subtype research.**

---

## 2. Perishable facts re-verified live tonight

| Fact | Checked | Result |
|---|---|---|
| **`NCT05378425`** (NTX-1088, anti-PVR) | ClinicalTrials.gov v2, 2026-12-28 | **`ACTIVE_NOT_RECRUITING`**, `lastUpdatePostDate` **2026-04-30 (ACTUAL)**. **Unchanged across three verifications and two nights. Still perishable.** |
| **Whether `immune-watchdog-expansion.md` is stale on that trial** | the file itself + `git log` | **⚠ IT IS NOT, and the claim that it was is the thing that was wrong.** `vector-comparison.md` §4 and §9 item 8 assert the file *"is STALE and still says recruiting"*; it was corrected in **night 15's PR #61 (`8088ece`)**, which landed on `main` **before** the comparison was merged (#63, `d0d6842`). **Both claims withdrawn in place tonight.** The defect class: **a statement about the repository asserted without checking the repository** |
| **Tazemetostat** (the V3 feasibility ceiling) | **NOT re-verified tonight** | Carried from the night-16 record: **FDA approval of NDA 211723, all three indications, withdrawn effective 2026-06-22** (Federal Register doc 2026-12367, 91 FR 37120). **⚠ openFDA LAGS the Federal Register and an openFDA-only check misses it entirely.** The V3 lane was instructed to re-verify it live before writing any feasibility band |

---

## 3. What this refresh could not establish

1. **Whether PMID 43243094's methylation findings would place the index phenotype anywhere** — the paper's
   cohort contains no round-cell entity and no CIC-rearranged case. **Abstract only; full text not read.**
2. **Whether any of the three kept papers reports anything beyond its abstract that bears on this
   subtype.** All three remain `[VERIFY]`.
3. **Whether the four-source window missed anything** — three of the four nils were verified with a wider
   control query **by the coordinator, not by this lane** (§0).
4. **Nothing in this refresh touches `K1`** — whether any immune effector engages this tumour at all.
   **Fifteen consecutive nights.**

**No `protocol-vN` promotion follows from this refresh. Nothing in it reaches a breakthrough bar, and
nothing in it moves a row in `findings-ranking.md`.**
