# Sim 57 — MANIFEST

**Sim:** 57 — *Is the transcriptional "DNA repair" signature a DNA-repair instrument?*
**Lane:** V2 Compiler-Protection, night 22 (**2027-01-01**). **Model:** `claude-opus-5`.
**Access date for every object below: 2027-01-01.** Interpreter: `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`.

> Research simulation / hypothesis generation only. **NOT medical advice.** The unit of analysis is a
> disease phenotype, not a person (`SCOPE.md`).

## Real data — every object whole-file-downloaded, so every row carries a real sha256

| Object | Source URL | sha256 | Bytes |
|---|---|---|---|
| `GSE218036_RAW.tar` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE218nnn/GSE218036/suppl/GSE218036_RAW.tar` | `bb8082fac0fa6dfba4594f9bb0051466c05624810030287ecd7736c9286780c9` | 6,717,440 |
| `HALLMARK_DNA_REPAIR.json` | `https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/HALLMARK_DNA_REPAIR.json` | `e56f512bf53f83232ac11f6d27833ef8e029af0f65fc7c89e10757a90f6cb469` | 1,477 |
| `HALLMARK_E2F_TARGETS.json` | `https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/HALLMARK_E2F_TARGETS.json` | `1727c427ae43864afcb6d1045bc5611cdaf6d3aa2222d187918307a23c7a5b9f` | 1,868 |
| `HALLMARK_G2M_CHECKPOINT.json` | `https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/HALLMARK_G2M_CHECKPOINT.json` | `4e979e1bd7679436356897b6204708499973a71f26a96b0df30e0173c2a2d9c6` | 1,874 |
| `HALLMARK_MYC_TARGETS_V1.json` | `https://www.gsea-msigdb.org/gsea/msigdb/human/geneset/HALLMARK_MYC_TARGETS_V1.json` | `445c9cde22413cb1695127198ab21a73ed075488dd60b78414095d1253c4103c` | 1,890 |
| `goa_human.gaf.gz` | `https://ftp.ebi.ac.uk/pub/databases/GO/goa/HUMAN/goa_human.gaf.gz` | `f89605b89a8692e9d5afd20cd12323f646666636ab3e72b314e253fce552f5fe` | 11,094,299 |
| `go-basic.obo` | `https://current.geneontology.org/ontology/go-basic.obo` | `b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc` | 32,227,785 |

**Server-reported freshness** (recorded because GO and GOA are versioned rolling releases and the
identifier alone does not pin a version): `goa_human.gaf.gz` `Last-Modified` **Wed, 02 Dec 2026 03:06:00
GMT**; `go-basic.obo` `Last-Modified` **Sat, 08 Aug 2026 22:27:06 GMT**; `GSE218036_RAW.tar`
`Last-Modified` **Wed, 31 Dec 2025 05:42:26 GMT**. **No remote range reads were used, so ADR-0027's
served-object-fingerprint mechanism does not apply here** — every object is a whole file with a real
sha256 computed from the bytes received.

## `GSE218036` — read at SAMPLE level (ADR-0038 discharged)

Night 21 handed this series over with the standing instruction that it *"has not been opened and must be
read at sample level before it is relayed as a resource."* **It has now been opened.** Source: NCBI GEO
`esummary` on UID `200218036`, plus per-`GSM` records via
`https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=<GSM>&targ=self&form=text&view=brief`.

- **18 samples, `GSM6733250`–`GSM6733267`; six conditions × 3 biological replicates; ALL 143B.**
- **ADR-0033: `n_lines` = 1, `n_patients` = 1.** Replicates of ONE line, not independent models.
- **ADR-0031: the assay is bulk RNA-seq**, hg38 / STAR / StringTie, symbol-level, **56,140 rows**.
- **Condition map and concentrations, which are NOT in the paper's abstract:**

| Condition | Samples | Treatment (from `!Sample_characteristics_ch1`) |
|---|---|---|
| NC | `GSM6733253`–`55` | DMSO, 24 h |
| DOX | `GSM6733250`–`52` | **0.1 µM** doxorubicin, 24 h |
| PCI | `GSM6733256`–`58` | **1.5 µM `PCI-24781`**, 24 h |
| PXD | `GSM6733262`–`64` | **1.5 µM `PXD101`**, 24 h |
| PCIDOX | `GSM6733259`–`61` | 0.1 µM DOX + 1.5 µM `PCI-24781`, 24 h |
| PXDDOX | `GSM6733265`–`67` | 0.1 µM DOX + 1.5 µM `PXD101`, 24 h |

- **Value type: FPKM**, stated verbatim in `!Sample_data_processing`: *"The expression of the transcript
  was calculated by FPKM (Fragments Per Kilobase of exon model per Million mapped reads) using Perl."*
  **Not counts, not TPM. There is no spike-in control in the series.**
- ⚠ **ADR-0032 / provider naming: GEO carries the compounds only as the DRUG CODES `PXD101` and
  `PCI-24781`.** The code→name mapping to belinostat / abexinostat is **not read from any source in this
  sim and remains `[VERIFY]`.** It is not treated as sourced anywhere in this night's output.
- ⚠⚠ **A SAMPLE-LEVEL PROVENANCE DEFECT, found only because the record was opened.**
  `!Sample_extract_protocol_ch1`, on multiple samples (`GSM6733253`, `GSM6733256`, `GSM6733262`
  confirmed individually), reads ***"Total RNA was isolated from each THYMIC sample"*** — in a 143B
  **osteosarcoma cell-line** experiment. A **series-wide copy-paste error in the submission metadata.**
  It does **not** invalidate the matrix and the series remains usable. **Recorded, not fixed**
  (ADR-0025 §1). **Anything quoting this record must carry the note.**
- **No fetch failed.** Nothing here is inferred, and no accession, value or compound was invented.

## Declared free choices (ADR-0030) — all in `run_sim57.py`'s header, BEFORE the run

Estimators `E1`–`E7`, thresholds `T1`–`T8` each with a calibration anchor, the FPKM detection floor and
what is done at or below it, the **pseudocount as part of the statistic** (`log2(FPKM + 1.0)`, written
out, never "log fold change"), the duplicate-symbol rule (keep maximum), and the arrest panel named by
gene **before** the run. See the script header; it is the pre-registration of record.

## Outputs

| File | Contents |
|---|---|
| `run_sim57.py` | Pre-registration of record + the first run. **Its `K-57-A0` gate FAILED on clause (i).** |
| `run_log.txt` | That run's log, ending at the gate failure. |
| `run_sim57_armB_scoped.py` | **Scope correction, not a threshold correction.** Arm B under the clauses that govern it; Arms C/D computed for disclosure under embargo. |
| `run_log_armB.txt`, `sim57_armB_verdict.json`, `sim57_armB_members.json` | Arm B results, the embargoed C/D numbers, and the GO-verified / GO-miss member lists. |
| `RESULTS.md` | Real numbers and honest limitations. |
| `entities.txt`, `grounding.tsv` | NER grounding (§5 of `docs/14`). |

## Honest limitations carried into every downstream row

**ONE cell line · ONE patient · OSTEOSARCOMA, not round-cell · a TRANSCRIPTIONAL endpoint at 24 h, not
functional repair · and DOXORUBICIN — an anthracycline / topoisomerase-II poison, NOT an
oxazaphosphorine.** **Arms C and D therefore cannot address the ifosfamide axis the index phenotype is
defined by, and on that axis the handed item is `UNEXAMINED` — not `UNTOUCHED`, not `UNSUPPORTED`.**
**Arm B, the load-bearing arm, is independent of the cell line entirely** — it is a property of MSigDB
membership and the GO graph — which is why it is the only arm a claim is made on.
