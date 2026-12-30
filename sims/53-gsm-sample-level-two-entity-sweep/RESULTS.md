# Sim 53 — GEO sample-level sweep for the two-entity round-cell cohort (night 20, 2026-12-30)

> Research simulation / hypothesis generation only. **Not medical advice.** This is a **search**, not a
> biological claim in any vector (golden rule 8). It executes night 19's handoff §10 priority 6 and closes
> the two holes Sim 51 declared in itself: series-level search is blind to sample-level labels, and two of
> its queries were truncated at `retmax=60`.

## 1. Pre-registration (in `sweep.py`, before the run)

- **`K-53-A1`** — the lift criterion, **identical to `K-51-A1`**: a series with (a) ≥1 CIC-rearranged and ≥1
  **EWSR1::ETS** Ewing sample, (b) on one platform, (c) **primary tumour tissue**. Clause (c) not droppable.
  A one-sample CIC arm is declared **not estimable** in advance (night 19's two lane leads).
- **`K-53-G0`** — adequacy gate, evaluated first: the sample-level query must recover a series already known
  to hold CIC-labelled samples.

## 2. Result

| | |
|---|---|
| **`K-53-G0`** | **PASS** — the sample-level query recovers `GSE245914`, `GSE248116` and `GSE60740`, 3 of 3. |
| Sample-level records | **152** de-duplicated GSM records across ten terms (`"CIC-DUX4"` 116, `"CIC::DUX4"` 116, `"CIC-rearranged"` 19, `"CIC rearranged"` 19, `"CIC-fused"` 3, `"CIC fusion"` 13, `"Ewing-like sarcoma"` 1; `"CIC-NUTM1"`, `"CIC::NUTM1"`, `"undifferentiated round cell sarcoma"` **0** at sample level). No query failed. |
| Series reachable from those samples | **19** |
| Series from the un-truncated series-level re-issue | **31** (counts 20 / 12 / 23 / 10 — **none truncated**; Sim 51's counts of 136 and 167 were mixed-entry-type counts, which is why `retmax=60` bit) |
| Distinct series, both routes | **35**, of which **9 are new relative to Sim 51's 26** |
| **`K-53-A1`** | ⚠ **DOES NOT FIRE. The stall on `L-V14-TWOENTITY-COHORT` is NOT lifted.** |

### The nine new series, adjudicated from the saved responses

| Series | n | What it is (as read) | Fails |
|---|---|---|---|
| `GSE39262` | 51 | Human sarcoma **cell lines** and untransformed cells, GPL96 | (c); (a) not shown |
| `GSE51334` | 993 | DNA replication-timing atlas, multi-platform, human + mouse | (a), (b), (c) |
| `GSE56900` | 2 | RUNX3 in Ewing sarcoma **cells** | (a), (c) |
| `GSE223546` | 13 | **13 CIC-fusion-positive pediatric CNS high-grade neuroepithelial tumours**, DNA-methylation arrays, primary tissue (10 FFPE, 3 frozen) — read at sample level | (a): **no Ewing arm**; and it is CNS, not sarcoma, and methylation, not expression |
| `GSE257294`, `GSE257679` | 2, 1 | *Drosophila* capicua ChIP-seq (ENCODE) — matched on the gene name | all |
| `GSE295624` | 9 | **293T** ectopic expression: empty vector ×3, HA-CIC::NUTM1 ×3, HA-CIC::DUX4 ×3 — read at sample level | (a), (c) — a cell model |
| `GSE295625` | 6 | 293T: empty vector ×2, HA-ATXN1::DUX4 ×2, HA-ATXN1::DUX4 delAXH ×2 — **no CIC fusion** | all |
| `GSE320108` | 20 | Nanopore methylation/CNV/fusion diagnostic series, **20 fresh-frozen tumours on one platform** — read at sample level | (a) as labelled — see below |

⚠ **`GSE320108` is the near-miss, and it is recorded so that nobody runs with it.** It is the first series
found that is primary tissue, one platform, and round-cell-adjacent. But: its sample titles are **referral
diagnoses** (*"Suspicion of Ewing's sarcoma"*, *"Ewing's sarcoma"*, *"Mesenchymal chondrosarcoma or Ewing
like tumor"*, *"Poorly differentiated tumor with small, round, blue cells"*), **no sample carries a CIC
label or any fusion at sample level** (it matched on the words "Ewing like", not on CIC), the assay is
**methylation, not expression**, and at most one or two samples per entity could exist. The final molecular
diagnoses are presumably in the paper, which was **not read**. Under ADR-0032 a label needs a provider that
states it; here the provider did not. **Not estimable, not a comparator.**

## 3. Confidence

- **0.97** that `K-53-A1` does not fire on GEO `db=gds` as queried tonight at both sample and series level
  (an enumeration of saved responses).
- **0.70** that no qualifying *expression* series exists in GEO at all — up from Sim 51's 0.55, because the
  hole Sim 51 named as its own falsifier (sample-level labels) is now searched and the gate shows the query
  is not blind. Not higher: a CIC sample labelled only "sarcoma" or "SRCS" is still invisible.
- **0.00** in any claim that none exists anywhere.

**Stall provenance (ADR-0026):** not found in GEO at series level (Sim 51), GEO at sample level (this sim),
or ArrayExpress (Sim 51). **Not searched: SRA run-level metadata, EGA, dbGaP, cBioPortal, ICGC/TARGET, any
single-cell round-cell atlas.** The next source is controlled-access (EGA/dbGaP), where the search can be
run but the data cannot be opened from an unattended lane — that is a resource boundary, and it should be
said as such rather than as "no dataset exists".

## 4. By-products — relayed, after a sample-level read (ADR-0038)

- ⭐ **`GSE295624` is a GAIN-OF-FUNCTION resource this project had not seen**: ectopic HA-CIC::DUX4 and
  HA-CIC::NUTM1 against empty vector, 3 vs 3 vs 3, polyA RNA-seq at 48 h, with count and logCPM matrices
  attached to the series (`…/geo/series/GSE295nnn/GSE295624/suppl/`). PMIDs on the record: 40463157,
  41575738 — **unread by the orchestrator**, `[VERIFY]`. It offers the **opposite direction** to the
  knockdown tests that converted *CCND2* and *POLE* into read-outs, and the **only D2-partner arm**
  (CIC::NUTM1) in any resource this lane has used. **Relayed to V1 (for *CCNE1*) and V3 (for the WEE1 axis)
  at 05:27Z, with its limits stated before either opened it:** 293T carries SV40 large T and adenoviral E1A,
  so RB/p53 are compromised and E2F targets may be at ceiling — **a flat *CCNE1* there is not evidence of
  independence**; n_patients = 1 by construction; transient, 48 h; a positive-control gate (ETV1/4/5, DUSP6)
  is required before any other gene is read.
- `GSE223546` — the only primary-tissue CIC-fusion **methylation** series found. CNS, not sarcoma; no
  comparator in-series. Logged, relayed to V3 as a pointer, **not opened**.

## 5. What this sim could not establish

- Whether `GSE320108`'s paper assigns a CIC-rearranged and an EWSR1::ETS diagnosis to any of its 20 samples.
- Anything about SRA, EGA, dbGaP, cBioPortal or ICGC/TARGET.
- Whether the ten sample-level terms are exhaustive of how submitters label CIC tumours; they were fixed
  before the run and not extended after it.

## 6. Grounding

`scripts/openmed_ner.py --team orchestrator`, **exit 0, 29 rows** (`grounding.tsv`). Coverage gap, the
fourth consecutive night one is recorded: **5 of 18 entities returned no span as written** — the four
double-colon fusion names (`CIC::DUX4`, `CIC::NUTM1`, `ATXN1::DUX4`, `EWSR1::ETS`; the hyphenated `CIC-DUX4`
grounded) and `DNA methylation`. No score was invented. Grounding is not fact-checking and not tiering.
