# Sim 29 — data manifest

**Run date:** 2026-12-25 (night 10) · **Access date for new downloads:** 2026-12-25

Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
recommendation.

## Downloaded this run

| File | Source URL | Accession | Bytes | sha256 |
|---|---|---|---|---|
| `data/GSE165032_RAW_Counts.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE165nnn/GSE165032/suppl/GSE165032_RAW_Counts.txt.gz` | **GSE165032** | 350,881 | `13eb2457b3e5cb27684048c853261f08fe8f5d315c6e771e3cc7fbe52a91983e` |
| `data/GSE328405_counts.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE328nnn/GSE328405/suppl/GSE328405_counts.txt.gz` | **GSE328405** | 5,992,648 | `80846cfa5d557ce77014a38cd91de8b517449198c41f33c02228558c2e658def` |

Both checksums were computed on the bytes this session received (`shasum -a 256`), not copied
from a landing page (ADR-0027).

## Reused from Sim 19's cache (not re-downloaded; checksums carried from `sims/19-*/MANIFEST.md`)

| File | Accession | sha256 |
|---|---|---|
| `../19-bcor-ccnb3-shh-premise/data/GSE60740_series_matrix.txt.gz` | **GSE60740** | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `../19-bcor-ccnb3-shh-premise/data/GSE34800_series_matrix.txt.gz` | **GSE34800** | `75df8633692240601358f34e6841934065de3b4ee1d33323bc41133931e98580` |
| `../19-bcor-ccnb3-shh-premise/data/GPL570_table.txt` | **GPL570** | `ebb6df22d8e0b00a5029151329e5ba37f4dbad54a1866c7469b22b2c9dd3394b` |
| `../19-bcor-ccnb3-shh-premise/data/GPL17811_table.txt` | **GPL17811** | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |

## Live API call made during the run (no file downloaded)

| Endpoint | Purpose | Result |
|---|---|---|
| `POST https://rest.ensembl.org/lookup/symbol/homo_sapiens` | resolve HGNC symbol → Ensembl stable ID for Part D, so that **no Ensembl accession is hardcoded** | HTTP 200, 10/10 symbols resolved, 2026-12-25 |

## Cohorts

**GSE165032** — *Integrated molecular characterization of patient-derived models reveals
therapeutic strategies for treating CIC-DUX4 sarcoma* (PDAT 2022-01-12). Bulk RNA-seq,
**one processed counts matrix for all 8 samples**: `CIC-DUX4_sarcoma_1..4` and
`Ewing_sarcoma_1..4`. Human, HGNC gene symbols, 23,710 genes. Library sizes 3.23–17.96 M
assigned reads. Same library prep, same aligner, same counter for both branches — which is
why this series, and not DepMap, can answer the ADR-0029 question.

**GSE328405** — *Targeting CIC::DUX4 sarcoma with Minnelide in a dual recombinase-initiated
genetically engineered mouse model [MinnTimecourse_BulkRNAseq]* (PDAT 2026-05-20). Human arm:
Kitra-SRS, a CIC::DUX4 sarcoma cell line, Minnelide time course. **Only the two untreated
(`Kitra-NT-R1/R2`) columns are used.** featureCounts output, Ensembl GRCh38.108 IDs.

**GSE60740** — 14 CIC-DUX4 primary tumour biopsies, 7 EWSR1-NFATc2 primary tumours, IB120
(CIC-DUX4) with CIC-DUX4 shRNA ×2 ×2 replicates and empty vector ×2, plus hMSC arms not used
here. GPL17811, probe IDs `<entrez>_at`.

**GSE34800** — 4 EWS-FLI1 and 10 BCOR-CCNB3 frozen primary tumour biopsies, GPL570.

## Normalisation and comparability

- RNA-seq cohorts are expressed as **CPM** (counts ÷ column total × 10⁶) computed from the
  deposited counts. No TMM/DESeq normalisation was applied; the housekeeping control
  (K-29-A0(c)) is what guards against a depth artefact, and it passed.
- Array cohorts are used **as deposited** (log₂ scale), as Sim 19 did. Probes are collapsed to
  genes by **max across probes**, Sim 19's stated choice, kept unchanged so Part A stays
  comparable with it.
- **GPL570 and GPL17811 are different platforms and no number is compared across them.**
  Likewise no array value is compared with a CPM. Every criterion is evaluated inside one
  series against that series' own comparator and that series' own floor.
- Array floor = the 10th percentile of **all probes on that array**, not of the panel.

## Grounding

`grounding.tsv` — OpenMed NER, union of three teams (`v3-synthetic-lethality`, `v4-lead`,
`v1-lead`), run 2026-12-25. **45/46 entities recognised.** The one miss, *antigen presentation*,
is a process term outside the NER label sets, recorded honestly rather than scored.
`entities.txt` is period-separated (the night-1 gotcha: newline-separated input makes the models
read the list as running text and merge spans).
