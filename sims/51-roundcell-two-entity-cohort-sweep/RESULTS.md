# Sim 51 — the two-entity round-cell cohort sweep

**Night 19, 2026-12-30.** Run by the orchestrator in the main thread, so the two lanes could spend their
budget on reasoning (the night-16/17/18 arrangement). Interpreter-free: a `sh` script plus `curl` against
two public APIs.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.** This file
> records a **SEARCH**. It makes no biological claim in any vector, and nothing in it is a finding about
> the disease (golden rule 8 — V1 and V4 were not lanes tonight and this does not open their axes).

---

## 1. The question, and why it is the orchestrator's and not a lane's

Taken verbatim from `handoff/HANDOFF.md` night 18 §9 priority 4:

> *"The comparison BOTH lanes are now waiting on, and it is the same one: a CIC-DUX4 vs EWSR1::ETS EWING
> primary-tumour cohort on ONE platform."*

It would remove the four-way confound blocking **`L-V4-NKLIGAND-BRANCH-PRESENT`** and unblock
**`L-V1-CDK-BRANCHDIFF`**'s promotion — the row night 18 reached three nights on and **deliberately held**
at `CORROBORATED`, because its third night's comparator and assay changed together. Night 18 recorded:
*"Searched: GSE60740, GSE34800. NOT searched: a GEO/ArrayExpress sweep for a series carrying both entities,
ICGC/TARGET, any single-cell round-cell dataset. The next unsearched source is the GEO/ArrayExpress
sweep."*

**This is that sweep.** Neither V1 nor V4 is a lane tonight, so neither could run it, and it is the blocker
they share — which is exactly the kind of work the orchestrator should absorb rather than leave for a
night when the right vector happens to be drawn.

## 2. The criterion, pre-registered in `sweep.sh` before the run (ADR-0030)

**`K-51-A1` — the lift criterion.** The stall is lifted **only if** at least one series satisfies **all
three** clauses:

| | Clause | Why it is in the criterion |
|---|---|---|
| **(a)** | ≥ 1 CIC-rearranged / CIC-DUX4 sample **AND** ≥ 1 **EWSR1::ETS** Ewing sample | GSE60740's Ewing arm is **7 EWSR1-NFATc2 tumours**, and **NFATc2 is not an ETS factor** — which is precisely why night 17 refused that comparison and night 18 refused to promote off it. **A non-ETS Ewing arm does not satisfy (a).** |
| **(b)** | Both on a **single platform** | The confound being removed is partly a platform confound. Two arms on two GPLs reproduces it. |
| **(c)** | **Primary tumour tissue** — not cell lines, not PDX, not mouse | ⚠ **The whole point is to replace a cell-line contrast with a tissue one.** A series satisfying (a)+(b) on PDX or lines **does not answer the question — it reproduces the defect.** |

⚠ **Clause (c) was declared in the script and was NOT dropped when it became the clause that failed.**
Dropping it to make the criterion fire is the ADR-0034 failure mode — a gate made too easy to clear — and
night 18's `K-46-B1` clause (b) is this project's standing instance of it. **Recording that the temptation
arose and was declined is part of the result.**

**The sweep's own falsifier, also declared before the run:** GEO full-text search does not reliably index
sample-level characteristics, so **a qualifying series whose summary never says "CIC" would be missed.** A
nil here is a claim about **this search**, never about the world (ADR-0026).

## 3. What was searched — real numbers, from the saved responses

All reads are **remote API reads, not file downloads**, so under **ADR-0027** what is recorded is the
**served-object fingerprint** (HTTP status, content-type, byte count, access timestamp) and the query
string pinned verbatim — **not a sha256**, because there is no stable object to digest.
`raw/FINGERPRINTS.tsv` carries all ten reads; the raw JSON is in `raw/`.

### 3a. GEO DataSets (NCBI E-utilities `esearch`, `db=gds`), accessed 2026-12-30T00:20:30Z

| Query | `count` | returned | of which GSE series |
|---|---|---|---|
| `CIC-DUX4` | **136** | 60 | 20 |
| `CIC-rearranged` | **31** | 31 | 12 |
| `CIC::DUX4` | **167** | 60 | 23 |
| `undifferentiated round cell sarcoma` | **13** | 13 | 10 |

**26 distinct GSE series** were de-duplicated out of those four result sets and pulled at series level
(`esummary`). ⚠ **The first `esummary` call returned HTTP 429 — rate-limited, not empty.** It was re-issued
after a pause and returned **HTTP 200, 254,909 B, 26 series**. **Both attempts are in
`raw/FINGERPRINTS.tsv`**; the 429 is recorded rather than silently overwritten, because a 429 read as a nil
is how a sweep invents an absence.

### 3b. ArrayExpress (EBI BioStudies API, `collection=arrayexpress`), same timestamp

| Query | `totalHits` | Top hit |
|---|---|---|
| `CIC-DUX4` (unquoted) | **1** | **`E-GEOD-60740`** |
| `"CIC-DUX4"` (quoted) | **1** | **`E-GEOD-60740`** |
| `CIC-rearranged sarcoma` | 370 | `E-GEOD-73166` (*Expression profile of Ewing sarcoma and osteosarcoma*) |

⚠⚠ **ArrayExpress adds NOTHING on this axis. Its single CIC-DUX4 hit, under both the quoted and the
unquoted form, is `E-GEOD-60740` — which IS `GSE60740`, the series night 18 already recorded as searched
and already rejected.** The 370-hit query is full-text matching on *"sarcoma"*: its results are Ewing,
synovial, osteosarcoma and clear-cell series with **no CIC-rearranged entity among them** (the only
round-cell-adjacent accession in the page is `E-GEOD-34800`, which is `GSE34800`, also already searched).
**ArrayExpress is substantially a GEO mirror for this entity, and the half of night 18's named source that
is not GEO is now closed.** This is a **genuine nil**, not a broken query — both query forms returned HTTP
200 with parseable JSON.

## 4. THE RESULT — `K-51-A1` DOES NOT FIRE. THE STALL IS **NOT** LIFTED.

**No series among the 26 satisfies all three clauses.** The adjudication, with the clause each fails:

| Series | n | Platform | Fails | Why |
|---|---|---|---|---|
| **`GSE245914`** — *RNA-sequencing of PDX from small round cell sarcomas* | **6** | **GPL20301, one platform** | **(c)**, and (a) in part | ⚠ **THE NEAR-MISS, and the most informative row here.** Sample-level census, read tonight: **1 × "CIC-DUX4 sarcoma", 2 × "Ewing sarcoma", 3 × "desmoplastic small round cell tumor", and 6 of 6 `tissue: Patient-derived xenograft`.** Both entities **are** present on **one** platform — and it is **PDX, not primary tumour**, so clause (c) fails outright. **Clause (a) also fails in part: the Ewing arm is labelled "Ewing sarcoma" with NO fusion stated at sample level**, so whether it is EWSR1::ETS is **an annotation without a junction** (ADR-0032 — name the resource that assigned the label; here the resource is the GEO submitter, and it did not say). |
| `GSE289017` — Preclinical Pediatric MATCH | 570 | GPL23976, one platform | **(c)**, wrong assay | **Methylation** profiling, and **"preclinical models"** by its own summary — not primary tissue. The assay cannot answer an **expression** question. See §6 for why it is nonetheless worth a future night. |
| `GSE289137` — crossNN | 687 | **GPL33022 + GPL23976** | **(b)** | **Two platforms by construction** — cross-platform classification *is* its subject. Methylation. |
| `GSE276299` — CNS methylation classifier comparison | 950 | GPL21145 | **(a)** | Central-nervous-system tumours. |
| `GSE60740` | 31 | GPL17811 | **(a)** | **Already searched and already rejected.** Its Ewing arm is EWSR1-NFATc2 — **non-ETS**. |
| `GSE248117` / `GSE248040` / `GSE248116` | 54 / 44 / 10 | GPL16791 | **(a)** | CIC-DUX4 **only** — chromatin and RNA arms of one study. No Ewing comparator. |
| `GSE328405/6/7`, `GSE241369/70/71`, `GSE90978` | 16/10/2, 10/6/16, 20 | various | **(a)**, **(c)** | **Mouse** models (transgenic / dual-recombinase GEMM). |
| `GSE279467`, `GSE279546`, `GSE269295`, `GSE295623`, `GSE165032`, `GSE165729` | 4, 6, 6, 21, 8, 9 | various | **(a)**, **(c)** | CIC-only: knockdown, C1-domain mutants, patient-derived **models**, overexpression tools. |
| `GSE272957` | 16 | GPL16791 | **(a)** | **EWSR1/FLI1 only** — the mirror-image failure: an ETS arm with no CIC arm. |
| `GSE206039`, `GSE217874`, `GSE221131`, `GSE291596` | 45, 17, 12, 12 | various | **(a)** | VGLL2-NCOA2; CIC-**NUTM2A** myeloid sarcoma; synovial sarcoma lines; CIC-only CDK study. |

### What this means, stated carefully

**Before tonight the honest statement was *"not searched."* It is now *"searched, and GEO and ArrayExpress
do not contain it."*** That is a real narrowing and it closes the source night 18 named — but **it is a
statement about two repositories, not about the world** (ADR-0026). The remaining unsearched sources are
unchanged and are named in §6.

⚠ **The sharper form of the negative, and the part a reader would otherwise get wrong:** GEO **does** hold a
one-platform series carrying both entities. **It is `GSE245914`, and it would make the comparison WORSE,
not better** — **n = 1 on the CIC side** against DepMap's 3 lines / 2 patients, **PDX rather than primary
tissue**, and an **Ewing arm with no stated fusion**. So the blocker is not *"nobody has profiled both
entities together"*; it is that **every series that does is smaller, further from tissue, or less
molecularly specified than the comparison it would replace.** A lane that reads "n=6, both entities, one
platform" off a search result and runs with it would be **substituting a worse confound for a known one.**

**Calibrated confidence.** **0.97** that `K-51-A1` does not fire **on these two repositories as queried
tonight** — it is an enumeration of saved responses, not an inference. **0.55** that no qualifying series
exists in GEO at all, because of the sweep's declared falsifier: GEO full-text search does not index
sample-level characteristics, and a qualifying series whose summary never says "CIC" is invisible to every
query run here. **0.00** in any statement that no such cohort exists anywhere.

## 5. By-products — four, and one of them mattered the same night

These fell out of the sweep rather than being sought. **None is a biological claim; each is an accession
and a title read off GEO tonight, with the paper UNREAD.**

1. ⚠⚠ **`GSE279467` — *"The CIC::DUX4 oncoprotein maintains DNA integrity through direct regulation of the
   catalytic subunit of DNA polymerase epsilon (POLE)."*** n = 4, GPL24676. **This is the gene night 18
   handed the V2 lane** (*POLE* +5.4183, Cliff's δ = 1.0, complete separation in CIC-DUX4 primary tissue —
   the gene night 16 had excluded for want of a measurement). **It was relayed to the V2 lane mid-flight**,
   with the direction spelled out and nothing concluded for it: if the fusion **directly drives** *POLE*,
   then a branch-level POLE elevation is a **fusion-driven read-out and therefore driver-contingent** —
   structurally the same result night 18's V1 lane got when `CCND2` fell in 4 of 4 contrasts on a second
   knockdown provider. **That is a live way for the V2 arm to die, and it was handed over as such.**
2. **`GSE248117` (n = 54) and `GSE248040` (n = 44)** — the **ChIP-seq and full arms of the very study whose
   RNA-seq arm (`GSE248116`, n = 10) night 18 named as priority 5, *"mine the rest of GSE248116"*.** **The
   rest is 98 further samples under two sibling accessions**, not a few extra columns of the same series.
3. **`GSE291596`** — *"Co-targeting CDK2 and CDK9 inhibits MYC oncogenic programs and has anti-tumor
   effects in CIC-rearranged sarcoma"*, n = 12. ⚠ **It collides with tonight's scan: `NCT05252416` (VELA,
   BLU-222, a CDK2 inhibitor) is TERMINATED**, and `L-V1-CDK-BRANCHDIFF` is the lead night 18 held. **V1 is
   not a lane tonight — logged, NOT opened** (golden rule 8).
4. **`GSE328405/6/7`** — a **dual-recombinase GEMM** of CIC::DUX4 sarcoma with a **Minnelide** arm,
   including **single-nucleus** RNA-seq (`GSE328407`). Mouse, so it answers no tissue question here, but it
   is the first **genetically engineered mouse model with a therapeutic arm** this project has encountered
   on this entity.

## 6. What this sweep did NOT search — named, per ADR-0026

- **ICGC / TARGET** — named as unsearched by night 18 and **still unsearched.**
- **Any single-cell round-cell dataset** — **still unsearched** (`GSE328407` is single-nucleus but mouse).
- **cBioPortal, SRA, EGA, dbGaP** — not searched on this axis tonight.
- **GEO sample-level search** (`db=gsm` rather than `db=gds`) — **not run, and it is the specific gap the
  sweep's own falsifier names.** A series whose *summary* never says "CIC" but whose *samples* are labelled
  CIC would be missed by every query above. ⚠ **This, not ICGC/TARGET, is now the cheapest next source**,
  and it is the one a future night should run first.
- **`GSE289017` (Pediatric MATCH, 570 samples, one platform, methylation)** — ⚠ **not pursued tonight and
  worth a future night for a DIFFERENT question than the one that found it.** `CASE-BASELINE.md` §8 lists
  *"methylation array returns CIC class"* and *"methylation array returns a non-CIC class"* as **two of the
  things that would change the baseline.** A 570-sample pediatric methylation cohort on one platform is a
  classification resource, not an expression comparator. **Recorded as a pointer, not as a result** — its
  sample composition is **unread**, and "preclinical models" in its own summary may mean it carries no
  primary tissue at all.

## 7. Limitations — honestly

- **Titles and summaries only.** Of the 26 series, **sample-level characteristics were read for exactly
  one** (`GSE245914`). The other 25 are adjudicated on their series summary, which is **weaker evidence
  than a sample census** and is the sweep's main soft spot alongside its declared falsifier.
- **No paper was read.** Every accession in §5 is a title, not a finding. `GSE279467`'s PMID was **not
  retrieved**; whether its 4 samples are human, which are knockdown and which control, is **unread**. The
  platform string says human; **that was not confirmed at sample level.**
- **`retmax=60`** on the GEO queries. The `CIC-DUX4` and `CIC::DUX4` queries have counts of **136** and
  **167** against 60 returned, so **the result sets are TRUNCATED.** The untruncated tail is mostly
  individual GSM/GPL records rather than series (20 and 23 of the 60 returned were series), but **this was
  not verified** and a qualifying series could sit in the tail. ⚠ **This is a second, independent way the
  sweep could be wrong, and it is cheaper to close than the sample-level gap: re-run with a higher
  `retmax`.**
- **`n_patients` is unestablished for every series here** (ADR-0033), `GSE245914` included — 2 Ewing PDX
  may be 2 patients or fewer.
- **A 429 occurred.** One read was rate-limited and re-issued. Nothing in §3–§4 rests on the 429'd
  response; the 200 that replaced it is what was parsed.

## 8. Reproducing it

`sh sweep.sh` from this directory. It re-issues all ten reads and rewrites `raw/`. ⚠ **It is a live API
sweep, so it is NOT byte-reproducible**: `count` and `totalHits` rise as GEO and ArrayExpress accession new
series, and **a future run returning MORE is the expected behaviour, not a discrepancy** (ADR-0030 —
declared here so the next night does not read growth as a defect). The **served-object fingerprints** in
`raw/FINGERPRINTS.tsv` are what pins tonight's read.
