# Sim 31 — data manifest

**Run date / access date:** 2026-12-25 (night 10)

Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
recommendation.

## Downloaded this run

| File | Source URL | Bytes | sha256 |
|---|---|---|---|
| `data/DTP_NCI60_ZSCORE.zip` | `https://discover.nci.nih.gov/cellminer/download/processeddataset/DTP_NCI60_ZSCORE.zip` | 8,982,317 | `cdd96b749f34e3b0d981b9b77f95887589aeaa2b6621eb558c011c0c27dd7dc6` |
| `data/nci60_RNA__RNA_seq_composite_expression.zip` | `https://discover.nci.nih.gov/cellminer/download/processeddataset/nci60_RNA__RNA_seq_composite_expression.zip` | 12,227,495 | `47712a4d9149fcb9b8650952e1c0a4a322eb7ee258784197f7d8766cf59e871e` |

Extracted and read:

| File | Bytes | sha256 |
|---|---|---|
| `data/output/DTP_NCI60_ZSCORE.xlsx` | 9,207,502 | `834337d8cab8c925d5815138e96b7e0045183c41c6acd125e0b6a0dcba8ffd2a` |
| `data/output/RNA__RNA_seq_composite_expression.xls` | 29,035,008 | `4a6defaa85eac4a54b0a78fe2fc56c5eb1c2bce7535bc95c184eb372f151c5ca` |

All checksums were computed on the bytes this session received, not copied from a landing page
(ADR-0027).

## Dataset identity, as the files themselves declare it

- **CellMiner database version 2.16**, human genome HG-19, file date **2026-10-28** (both files
  carry these fields in their own headers; they are read from the file, not assumed).
- Activity table: **26,572 compounds × 62 columns**, of which **60 align** with the expression
  table's cell lines. **Activity z scores: higher z = MORE sensitive.**
- Expression table: **23,808 genes × 60 lines**, **log₂(FPKM + 1)**, "RNA-seq composite
  expression".
- Drug classes are taken from CellMiner's own **`Mechanism of action`** field and its
  **`Clinical status`** field (`FDA approved` / `Clinical trial`). **The classes are not
  hand-picked** — that is the one thing that would make a positive result worthless.

## Toolchain change made this session, and its re-verification (ADR-0027)

`RNA__RNA_seq_composite_expression.xls` is a legacy OLE2 `.xls`, which pandas cannot read without
`xlrd`. **`xlrd 2.0.2` was installed into the shared venv** (`/Users/ammararnautovic/code/sarcoma/.venv`).

Per CLAUDE.md §4 / ADR-0027, both entry points were re-verified **in the same session**:

| Check | Result |
|---|---|
| `scripts/openmed_ner.py --check` | **exit 0** — "grounding runnable offline (all weights cached)" |
| `scripts/research_models.py check` | **exit 0** — "runnable offline (all weights cached)" |
| `pandas` / `numpy` / `scipy` after install | **2.3.3 / 2.4.6 / 1.17.1 — unchanged** (`xlrd` has no dependencies) |

## Sources searched and not searched (ADR-0026)

| Source | State |
|---|---|
| **CellMiner / NCI-60** | **searched, open, used** |
| **CTRP** via `ctd2-data.nci.nih.gov/Public/Broad/CTRPv2.0_2015_ctd2_ExpandedDataset/` | **searched 2026-12-25 — returns HTTP 200 but serves a JavaScript single-page application, not a directory listing.** A **named block**, not an absence |
| **PRISM Repurposing** | still behind `depmap.org`'s JS bot verification — **seventh night** |
| DTP bulk-data pages (`dtp.cancer.gov/databases_tools/bulk_data.htm`) | searched; no direct GI50/z-score file link exposed. CellMiner supersedes it for this question |
| **NCI-ALMANAC combination data** | **not searched** (available at the same CellMiner endpoint: `DTP_NCI60_ALMANAC_COMBO_SCORE.zip`) |
| **Published PDX pharmacology for melphalan / bendamustine / carmustine / ifosfamide** | **not searched** — a PubMed query, not a repository one |

## Hard bounds recorded in the verdict JSON

- **B1** — NCI-60 contains **no round-cell sarcoma line and no sarcoma line of any kind**;
  lineage selectivity is not testable here and was not attempted. P3/P4 on the Directness ladder.
- **B2** — CellMiner/NCI-60 is the laboratory this repo's whole *SLFN11* spine descends from
  (night 1's source-correlation finding). Independent on data and method; **not** independent on
  source.

## Grounding

`grounding.tsv` — OpenMed NER, union of four teams, 2026-12-25. **49/50 entities recognised.**
The one miss, *DNA interstrand crosslink*, is a lesion/process term outside the NER label sets,
recorded honestly rather than scored. `entities.txt` is period-separated (night-1 gotcha).
