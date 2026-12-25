# Sim 32 — data manifest

Night 11 · 2026-12-25. Research simulation only — **not medical advice, not a diagnosis, not a
testing or treatment recommendation.**

All inputs are real, public and checksummed. Nothing here was generated, imputed or hand-edited.

## Downloaded this run

| File | Source URL | Accession | Access date | sha256 |
|---|---|---|---|---|
| `data/GSE245914_RAW.tar` (25,958,400 B) | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE245nnn/GSE245914/suppl/GSE245914_RAW.tar` | **GSE245914** | 2026-12-25 | `38a8a0cc5c6f4853c8c5f2bd6ec6e62998c02c76ad1d87b69deee11469f24763` |

`GSE245914_RAW.tar` extracts to `data/gse245914/` as **six per-sample featureCounts tables**
(`GSM7850949`–`GSM7850954`): `1-ES-PDX-1`, `2-ES-PDX-2`, `3-ES-PDX-3`, `4-DSRCT-PDX-1`,
`5-DSRCT-PDX-2`, `6-DSRCT-PDX-3`. Header of each file records
`featureCounts v1.6.3 -T 28 -s 2 -a GCF_000001405.39_GRCh38.p13_genomic.gtf`, i.e. one pipeline
and one annotation for all six samples. **New to this repository** — the night-10 handoff listed
this accession as "PDX, RAW.tar only" for the *chromatin* question; its RAW.tar holds expression
counts, which is what Sim 32 needs.

## Reused from earlier sims' caches (checksummed here so this manifest stands alone)

| File | Accession / release | Cached by | sha256 |
|---|---|---|---|
| `../29-enpp3-driver-branch-primary/data/GSE165032_RAW_Counts.txt.gz` | **GSE165032** | Sim 29 (night 10) | `13eb2457b3e5cb27684048c853261f08fe8f5d315c6e771e3cc7fbe52a91983e` |
| `../29-enpp3-driver-branch-primary/data/GSE328405_counts.txt.gz` | **GSE328405** | Sim 29 (night 10) | `80846cfa5d557ce77014a38cd91de8b517449198c41f33c02228558c2e658def` |
| `../19-bcor-ccnb3-shh-premise/data/GSE60740_series_matrix.txt.gz` | **GSE60740** (GPL17811) | Sim 19 (night 5) | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `../19-bcor-ccnb3-shh-premise/data/GSE34800_series_matrix.txt.gz` | **GSE34800** (GPL570) | Sim 19 (night 5) | `75df8633692240601358f34e6841934065de3b4ee1d33323bc41133931e98580` |
| `../19-bcor-ccnb3-shh-premise/data/GPL570_table.txt` | GPL570 platform table | Sim 19 | (platform annotation, not a measurement) |
| `../14-ezh2-slfn11-chromatin-axis/data/OmicsExpressionProteinCodingGenesTPMLogp1.csv` | **DepMap 24Q4** | Sim 14 (night 4) | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `../14-ezh2-slfn11-chromatin-axis/data/Model.csv` | **DepMap 24Q4** | Sim 14 (night 4) | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |

## Live API call made during the run

| Endpoint | Purpose | Date | Note |
|---|---|---|---|
| `POST https://rest.ensembl.org/lookup/symbol/homo_sapiens` | resolve 15 HGNC symbols → Ensembl gene IDs for Part F, which is an Ensembl-ID matrix | 2026-12-25 | **No accession is hardcoded anywhere in the script.** 15/15 symbols resolved. This is an identifier lookup, not a measurement, so there is no checksum to give. |

## Group assignment — derived from each series' own metadata, never from a hand-written list

| Part | Accession | Groups | Source of the assignment |
|---|---|---|---|
| A | GSE165032 | 4 CIC-DUX4 vs 4 Ewing | counts-matrix column names (`CIC-DUX4_sarcoma_1..4`, `Ewing_sarcoma_1..4`) |
| B | GSE60740 | 14 CIC-DUX4 vs 7 EWSR1-NFATc2 primary tumours | `!Sample_source_name_ch1` |
| C | GSE245914 | 3 Ewing PDX vs 3 DSRCT PDX | GSM file names (`-ES-` / `-DSRCT-`), confirmed by the entity control (*NR0B1* 165.87 vs 0.07 CPM; *WT1* 0.33 vs 75.01 CPM) |
| D | GSE34800 | 4 EWS-FLI1 vs 10 BCOR-CCNB3 primary tumours | `!Sample_characteristics_ch1` |
| E | DepMap 24Q4 | 3 CIC-DUX4 vs 24 Ewing lines with expression | `Model.csv` `OncotreeSubtype` |
| F | GSE328405 | Kitra-SRS CIC::DUX4, 2 untreated replicates | BAM column names (`Kitra-NT-R1/R2`) |

## Outputs

| File | Content |
|---|---|
| `run_log.txt` | full stdout of the run, every number as printed |
| `sim32_verdict.json` | every criterion with its statement, inputs, per-gene rows and outcome; the declared free choices; the per-leg power declaration |
| `RESULTS.md` | the write-up, with limitations |
| `entities.txt`, `grounding.tsv` | OpenMed NER grounding of the named biomedical entities |

## Grounding

`scripts/openmed_ner.py --check` → exit 0, all weights cached, Hub HTTP 200 (2026-12-25).
Grounding **RAN** with `--team v3-synthetic-lethality`; 23 spans in `grounding.tsv` (24 lines including the header).
**One miss worth recording:** `oncology_detection_superclinical` labelled the span `ETV4 ETV5` as
**`Organism`** rather than `Gene_or_gene_product`, and split `NKX2-2` into `NKX2` + `2 NR0B1 …`.
The `genome_detection_bioclinical` model got both right. Grounding confirms terms are recognised
biomedical entities; **it is not fact-checking and not evidence tiering.**
