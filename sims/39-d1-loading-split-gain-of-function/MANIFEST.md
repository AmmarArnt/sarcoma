# Sim 39 — data manifest

**Night 14, 2026-12-26.** Real data only. Every file below was downloaded in this
session; **every sha256 was computed in-session from the bytes received** and none was
copied from a landing page (ADR-0027, golden rule 1).

Access date: **2026-12-26**. Downloads cached under this sim's gitignored `data/`.

## Files

| File | Bytes | sha256 (computed in session) |
|---|---|---|
| `GSE295623_logcpm_May2024.txt.gz` | 2,698,925 | `a3ce843642a6e4d85ada02f9eeb4447b19a935eadf814f3750dbfd1fea46304b` |
| `GSE295623_family.soft.gz` | 3,781 | `d0f92b394bcf6dcb765687417dea784ff8ede963491315599ea6db3befa12b9a` |
| `GSE295624_logcpm_April2023.txt.gz` | 1,112,398 | `b64bb2ddd8b3e327d54a1cb1c1396d2b72dd11027dd3ff28c8c51522556fe67a` |
| `GSE295624_family.soft.gz` | 3,057 | `bbda5f6879401882e21219d132d4f0801c49502407de4458e1631a8baff57302` |
| `GSE248116_All_samples_data_counts.tsv.gz` | 1,036,245 | `c608c410d47d68251ce04cc0f66bdb4ad570c776f42c8a51460c8b7604db5380` |
| `GSE248116_family.soft.gz` | 4,350 | `b15df35e6c321965cb784a8074ba0fbcb6635e834bd71238691ffa1b714d250f` |

**Download failures: none.** (`provenance.json` records the empty failure list.)

## Sources

| Accession | URL | What it is |
|---|---|---|
| **GSE295623** | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295623/` | *"First Generation Tools for the Modeling of Capicua-Family Fusion Oncoprotein-Driven Cancers (May 2024 Dataset)"*. 293T (human embryonic kidney), polyA bulk RNA-seq 48 h post-transfection, 21 samples across 7 constructs. Arms used: **A1–A3 empty vector** vs **B1–B3 HA-CIC::DUX4**. |
| **GSE295624** | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295624/` | The same study's **April-2023 Dataset**, 9 samples. Arms used: **A1–A3 empty vector** vs **D1–D3 HA-CIC::DUX4**. |
| **GSE248116** | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248116/` | *"CIC-DUX4 chromatin profiling reveals new epigenetic dependencies…"* — the **expression** half. Human CIC-DUX4 sarcoma lines CDS1/CDS2: shRNA CIC-DUX4 knockdown (KDQ, KDS) and a **p300 degrader** arm. Raw counts. |

**Column↔sample mapping for GSE295623/295624 is taken from each GSM's own
`!Sample_description = Library name: <Xn>` field in the series SOFT file**, not inferred
from column order. Recorded in `searches.json` context and verified in `run_log.txt`.

## Independence disclosures — read before counting this as a night

- **GSE295623 and GSE295624 are two batches of the same contrast from the same
  laboratory.** They are independent on **batch** and **correlated on provider and cell
  background**. They are *not* two independent nights.
- **GSE248116 is CORRELATED ON STUDY with GSE248040 / GSE248117**, which nights 6 and 9
  used for *chromatin*. The **expression** half has never been used in this repository,
  and the shRNA reagents are the same two (**Q** and **S**) night 9 read as H3K27ac.
  That makes arm C a **cross-assay comparison inside one study**, not an independent
  replication of it.
- **293T is human embryonic kidney — not a sarcoma and not mesenchymal. P4** on the
  `docs/10` Directness ladder.

## GEO sweep recorded for ADR-0026

`searches.json` holds **4 live GEO (gds) queries** run 2026-12-26 and the **27 series**
they enumerate, each tagged with whether this repository has used it. Counts: 20 / 18 /
12 / 11. **18 of the 27 had not been used before tonight.**

**The consequence, which is the provenance statement night 15 needs:** of those 18, the
**only human series with a CIC-DUX4 perturbation and an expression readout** are
**GSE295623, GSE295624, GSE295625 and GSE248116** — and tonight used three of the four
(GSE295625 is `ATXN1::DUX4`, a different fusion, not CIC::DUX4). The remaining untouched
CIC::DUX4 *perturbation* series — **GSE279546** (C2C12) and **GSE269295** (NIH/3T3), the
C1-domain pair, plus **GSE241369/241371**, **GSE328406/328407** and **GSE90978** — are
all **mouse**, so they carry no human *HLA* locus and cannot answer this question.
**GSE276299, GSE289017 and GSE289137 are methylation arrays**, not expression.

So: **tonight exhausted the human CIC-DUX4-perturbation expression series in GEO.**
Night 15 will not find another by searching GEO harder; the remaining routes are SRA
reprocessing of a mouse series (which still has no *HLA*), a non-GEO repository, or data
that has to be generated.

## Not searched

**ArrayExpress/BioStudies, SRA raw reads, ENCODE, and any non-GEO repository were NOT
searched tonight** for CIC-DUX4 perturbation series. That is a gap in this manifest's
coverage, stated rather than implied (ADR-0026).
