# Sim 54 — MANIFEST

**V1 (Rate Limiting) lane · night 20 · 2026-12-30 · all fetches this session.**
**Real data only. Nothing here was invented, and every failed or absent fetch is recorded as a failure,
never as a zero.**

> Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not about any
> individual (`SCOPE.md`).

## Interpreter and tool versions (pinned, ADR-0027)

| Tool | Version |
|---|---|
| python | 3.13.18 (`/Users/ammararnautovic/code/sarcoma/.venv/bin/python`, run with `-I`) |
| numpy | 2.4.6 |
| pyBigWig | 0.3.30 |

Execution: `run_sim54.py`, **three invocations** — (1) crashed in arm C (**D-54-1**), (2) arm C's
reproduction gate FAILED (**D-54-2** detected), (3) final, exit 0, all gates PASS. **The run_log.txt in
this directory is invocation 3.** Both defects are recorded in `RESULTS.md` §5 and inline in the script,
**not quietly fixed** (ADR-0025 §1). **No criterion, bar or threshold was changed between invocations** —
D-54-1 widened a parse from `int` to `float`, D-54-2 replaced a gene list that FREE CHOICE 9 had
misdescribed with the list it claimed to be using.

## A. Local files — sha256 over the bytes received

| File | bytes | sha256 |
|---|---|---|
| `data/GSE295624_counts_April2023.txt.gz` | 650,837 | `dfb87d3835eb0938ca4b4b1751a07fc6f334964a5385cb71af223df400f3bce7` |
| `data/GSE295624_logcpm_April2023.txt.gz` | 1,112,398 | `b64bb2ddd8b3e327d54a1cb1c1396d2b72dd11027dd3ff28c8c51522556fe67a` |
| `data/GSM8838196_RNA-C1.counts.txt.gz` | 4,549,564 | `3ea2f2c08abda4bdad51c7a0a133fe6e8b3392022c5376d6d9a1b14b2c7ee3e0` |
| `data/GSM8838197_RNA-C2.counts.txt.gz` | 4,552,580 | `c088fd621326ad058676e77de41a6c9ee8936dbad42c8dd690657b1d265ff815` |
| `data/GSM8838198_RNA-C3.counts.txt.gz` | 4,551,221 | `2a7127969c5845eaa6635035c2078e6f033f0981ac22a7005397938602d89302` |
| `data/GSM8838199_RNA-C4.counts.txt.gz` | 4,550,095 | `12bcc449d6e003d22b50f7861e4a911e0a271de44b8ea05e8ab4280bebb36be7` |
| `data/GSM8838200_RNA-C5.counts.txt.gz` | 4,551,155 | `d0d44e2a21b4249942aafda01f8a895d6c923e69fe070fa4690ac7d9f444e16f` |
| `data/GSM8838201_RNA-C6.counts.txt.gz` | 4,551,381 | `4bd3127d1e68c6ee6e827f21960790cff41c7971f18bc70da4af80dcb8358a75` |
| `data/GSM8838202_RNA-C7.counts.txt.gz` | 4,548,056 | `aa5e6f6bd548c09fbeca73ecdfa3325b863f5f8bacdaf07eef2a53ee23ce4490` |
| `data/GSM8838203_RNA-C8.counts.txt.gz` | 4,548,624 | `21620112f359cce3c606a1fc4f35f5a1974215bd203b1766305f85b313fc2bf1` |
| `data/GSM8838204_RNA-C9.counts.txt.gz` | 4,548,766 | `6fb2127dd13e741929f768a06eec3b6e77f25174b587fa3e6914defbea9aee02` |
| `data/GSM8838205_RNA-C10.counts.txt.gz` | 4,551,126 | `893e40b01c87d635ed28142e605095d63d6f282e678b046a6163adfbd5960268` |
| `data/GSM8838206_RNA-C11.counts.txt.gz` | 4,548,852 | `a268519ac766bc6e41bc2eeba4df074b5ea309ca2af939b195bd651e2baa4ec5` |
| `data/GSM8838207_RNA-C12.counts.txt.gz` | 4,549,926 | `2995eeb89e6bfc1b16743cb86050f46e3a0dcb422b6c61fa3c6276ccd4c14a50` |

**Reused, NOT re-downloaded** (arm C, so the reproduction gate compares the same bytes Sims 47/49 read):

| File | bytes | sha256 |
|---|---|---|
| `../47-ccnd2-driver-independence/data/GSE248116_All_samples_data_counts.tsv.gz` | 1,036,245 | `c608c410d47d68251ce04cc0f66bdb4ad570c776f42c8a51460c8b7604db5380` |

⚠ **D-54-1: this file is named "counts" but is NOT an integer matrix — 81,453 of 578,200 values are
non-integer.** Recorded, because the filename misleads.

## B. Source URLs and accessions

| Accession | What it is | URL | Access |
|---|---|---|---|
| **`GSE295624`** | 293T empty vector ×3 / HA-CIC(ex20)::NUTM1(ex6) ×3 / HA-CIC::DUX4 ×3, polyA bulk RNA-seq, GPL24676, **GRCh38**, STAR 2.7.10b + edgeR 3.40.2. `GSM8953892`–`GSM8953900` | `ftp.ncbi.nlm.nih.gov/geo/series/GSE295nnn/GSE295624/suppl/` | 2026-12-30 |
| **`GSE291596`** | tagtociclib 200 nM vs DMSO, `CIC01` and `CIC02`, 3 replicates each, GPL15433. `GSM8838196`–`GSM8838207` | `ftp.ncbi.nlm.nih.gov/geo/samples/GSM8838nnn/<GSM>/suppl/` | 2026-12-30 |
| **`GSE248040`** | DUX4 and p300 ChIP-seq + histone marks, `CDS1`/`CDS2` + 3 primary tumours, **GRCh37/hg19**, CPM-normalised bigWigs from `bamCoverage`, MACS2 2.2.6. `GSM7905083/84/85/86` (CDS1 DUX4+Input), `GSM7905095/96/97/98` (CDS2 DUX4+Input) | `ftp.ncbi.nlm.nih.gov/geo/samples/GSM7905nnn/<GSM>/suppl/<GSM>_*.bw` | 2026-12-30 |
| `GSE248116` | second-provider knockdown RNA-seq (arm C) — **SubSeries of `GSE248117`** | reused from Sim 47 | — |
| `GSE248117` | **SuperSeries** = `GSE248040` (44) + `GSE248116` (10) = **54** | GEO `targ=gsm` | 2026-12-30 |

**GEO metadata reads** (`raw/`, saved verbatim): `acc.cgi?acc=<GSE>&targ={self,gsm}&form=text&view={brief,full}`
for `GSE248117`, `GSE248040`, `GSE291596`, `GSE295624`; `eutils esearch`/`esummary` db=gds.

**Group assignment was READ FROM THE RECORD, never guessed:**
- `GSE295624` `!Sample_description` = *"Library name: A1…D3"* ⇒ **A = empty vector, B = CIC::NUTM1,
  D = CIC::DUX4**.
- `GSE291596` `!Sample_title` ⇒ `CIC01`/`CIC02` × DMSO/Tagtociclib 200 nM × 3 replicates.

## C. ADR-0027 — remote range reads: served-object fingerprints, **NO sha256**

The eight bigWigs were read over HTTPS by `pyBigWig` without local download. **Fingerprint = the served
object's own bigWig header**, recorded in `sim54_verdict.json` → `arms.B_fingerprints`:

| track | GSM | nBasesCovered | sumData | maxVal | chroms |
|---|---|---|---|---|---|
| `CDS1_MN_DUX4_1` | GSM7905083 | 3,234,834,689 | 308,974,548 | 346 | 297 |
| `CDS1_MN_DUX4_2` | GSM7905084 | 3,234,834,689 | 308,977,456 | 307 | 297 |
| `CDS1_MN_Input_1` | GSM7905085 | 3,234,834,689 | 308,973,817 | 386 | 297 |
| `CDS1_MN_Input_2` | GSM7905086 | 3,234,834,689 | 308,974,645 | 358 | 297 |
| `CDS2_MN_DUX4_1` | GSM7905095 | 3,234,834,689 | 308,984,002 | 117 | 297 |
| `CDS2_MN_DUX4_2` | GSM7905096 | 3,234,834,689 | 308,983,064 | 139 | 297 |
| `CDS2_MN_Input_1` | GSM7905097 | 3,234,834,689 | 308,981,094 | 198 | 297 |
| `CDS2_MN_Input_2` | GSM7905098 | 3,234,834,689 | 308,981,350 | 196 | 297 |

All eight opened and all seven windows resolved on all eight chromosome lists — **0 fetch failures,
0 chromosome failures**.

## D. Coordinates — fetched LIVE, never from memory

`api.genome.ucsc.edu`, genome **hg19**, track **`ncbiRefSeqCurated`**, accessed 2026-12-30. Saved as
`raw/ucsc_track_<GENE>.json` and distilled to `raw/hg19_tss.json`. TSS = `txStart` on `+`, `txEnd` on
`−`, taken from the **longest** transcript carrying that `name2`; all annotated TSS recorded.

| gene | chrom | strand | TSS used | transcript | n transcripts | all annotated TSS |
|---|---|---|---|---|---|---|
| `CCNE1` | chr19 | + | 30,302,897 | NM_001322262.2 | 4 | 30302897 |
| `ETV4` | chr17 | − | 41,623,708 | NM_001079675.5 | 8 | 41607803 · 41623267 · 41623708 |
| `ETV5` | chr3 | − | 185,826,878 | NM_004454.3 | 1 | 185826878 |
| `DUSP6` | chr12 | − | 89,746,278 | NM_001946.4 | 2 | 89746278 |
| `CCND2` | chr12 | + | 4,382,927 | NM_001759.4 | 1 | 4382927 |
| `POLE` | chr12 | − | 133,263,928 | NM_006231.4 | 1 | 133263928 |

⚠ **`ETV4` has three annotated TSS and the longest-transcript rule selects one of them.** Recorded
because the window choice is a free choice.

**Negative control** `chr4:35,000,000-35,002,000` — **verified live** to contain **zero**
`ncbiRefSeqCurated` rows within ±250 kb. Two rejected candidates are recorded rather than hidden:
`chr2:21,500,000` (3 rows — `APOB`, `TDRD15`, `LOC100507562`) and `chr13:40,000,000` (5 rows — `COG6`,
`LHFPL6`, `MIR4305`).

**Ensembl → symbol map** (`raw/ensembl_symbol_map.json`): `rest.ensembl.org/lookup/symbol/homo_sapiens`,
POST, accessed 2026-12-30. **45 of 45 symbols resolved; 0 unresolved; 45 of 45 present in the
`GSE295624` counts matrix.** No identifier was invented.

## E. Live literature and registry reads this session

**PubMed, via `scripts/pubmed_fetch.py` (NCBI E-utilities), abstract level, 2026-12-30:**
`40760094` · `42972022` · `40463157` · `41575738` · `38703529` · `26055805` · `31329165` · `35315355` ·
`27324022`. **All nine resolve to the titles cited.** Series PMID `38275898` read as a GEO record field
only, **not** re-fetched.

**ClinicalTrials.gov API v2, 2026-12-30T05:36:00Z:**

| NCT | Status as served | Note |
|---|---|---|
| `NCT05252416` | **TERMINATED**, `whyStopped` = **null** | BLU-222 (VELA), phase 1, 50 actual, last update 2026-12-20. **The registry gives NO stop reason — none is inferred.** Conditions include *CCNE1 Amplification* but **NOT** CIC-rearranged or round-cell sarcoma |
| `NCT06414434` | **ACTIVE_NOT_RECRUITING** | BTX-A51 in liposarcoma **or CIC-rearranged sarcoma**, phase 1, 24 estimated, last update 2026-06-29 |
| query `intr=tagtociclib` | **0 studies returned** | a claim about this query on this date, not about the world |
| query `cond=sarcoma`+`intr=CDK2` | 2 studies: `NCT05905341` **WITHDRAWN** (PF-07224826), `NCT05252416` **TERMINATED** | — |

⚠ **Trial eligibility text was read only to state which disease a trial enrols. `search_by_eligibility`
was never called.**

## F. Grounding

`scripts/openmed_ner.py --team v1-lead --text-file entities.txt --format tsv` → **exit 0, 122 rows** in
`grounding.tsv`. Recognised: `CCNE1`/`ETV4` → `Gene_or_gene_product`, `CIC-rearranged sarcoma` /
`undifferentiated round cell sarcoma` → `Cancer`, `tagtociclib` → `CHEM`, `293T`/`HEK293T` → `Cell`.

⚠ **Two artefacts recorded rather than cleaned.** (1) **Merged-span / column-shift artefacts** where the
newline-delimited input was read as continuous text — the same artefact Sim 47 recorded. (2) **The
bare-gene-symbol coverage gap recurs for a FOURTH consecutive night**: `CDK2`, `POLE`, `WEE1`, `MYC`,
`RB1`, `CCND2` returned **no clean span** while spelled-out forms and every chemical grounded.
**Grounding is not fact-checking and is not an evidence tier. No score was invented.**

`scripts/research_models.py` was **NOT RUN** in this sim. Reason recorded: night 19 saw it fail in both
directions in one night, and every load-bearing abstract here was read directly from NCBI instead.

## G. Resource gaps and things NOT established — never zeros

1. **`GSE291596` states no treatment DURATION**, no `!Sample_treatment_protocol` and no
   `!Sample_growth_protocol`. **NOT ESTABLISHED.**
2. **Which of `CIC01` / `CIC02` carries CIC::DUX4 vs CIC::NUTM1 is NOT ESTABLISHED** from the GEO record.
3. **`n_patients`**: `GSE295624` = **1 by construction** (one immortalised line). `GSE291596` carries no
   patient id — **NOT ESTABLISHED**. `GSE248116` carries no patient id (ADR-0033); the V3 lane relayed
   that Cellosaurus has `NCC-CDS2-C1` = `CVCL_YL70` (CIC-DUX4, cited to PMID 31898195, not in DepMap), so
   `CDS1`/`CDS2` are **presumptively two patients — inferred from line provenance, NOT established** —
   and both come from **one laboratory's panel**.
4. **`IB120` returns `numFound` 0 in Cellosaurus** (V3 relay) — **a coverage gap, not a disagreement.**
5. **`GSE248040` has NO DUX4 ChIP in the primary tumours** — occupancy exists only in `CDS1`/`CDS2`.
6. **Raw fastq for 12 primary-tumour samples of the `GSE248117` study is at `zenodo.org/records/10141898`
   and was NOT retrieved.**
7. **No peak BED file is served** for `GSE248040` at sample level — only bigWigs. MACS2 peaks exist per
   the processing text but are not in the served supplementary files.
8. **Not searched:** full text of PMIDs 42972022, 38703529, 27324022, 31329165, 35315355 (all
   abstract-level only); ENCODE/ChIP-Atlas for an independent CIC or DUX4 peak set; SRA.
