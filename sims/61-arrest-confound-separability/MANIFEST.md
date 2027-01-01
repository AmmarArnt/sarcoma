# Sim 61 (+61b/61c/61d) — MANIFEST   *(number PROVISIONAL — the lead assigns the final one)*

**Run:** 2027-01-01 (night 22), V3 Synthetic-Lethality lane. **Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`
**Scripts:** `sim61_arrest.py` (main) · `sim61b_cic_cdk2i.py` · `sim61c_ccne1_cn_cdkn2a.py` · `sim61d_p300_degrader_arm.py`.
Logs `run_log*.txt`; machine-readable `sim61*_results.json`. All free choices are declared in each script's docstring **before** the first data file is opened (ADR-0030).
> Real data only. Nothing invented. Research simulation / hypothesis generation only — not medical advice.

## 1. Fetched THIS SESSION (sha256 computed from the bytes received; data dirs are gitignored)

| File | Source URL | Accession | Access (UTC) | Bytes | sha256 |
|---|---|---|---|---|---|
| `data/GSE279738/GSE279738_RAW.tar` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE279nnn/GSE279738/suppl/GSE279738_RAW.tar` | GSE279738 (PMID 42314514) | 2027-01-01T00:17Z | 16,046,080 | `d2ec2521c5a9adfe2d3f0c26f96a87e297c5837cfc5eb70b5b46ee57cdd931b2` |
| `data/GSE295260/GSE295260_Normalized_by_DESeq2_RNA_counts_matrix.csv.gz` | `…/GSE295nnn/GSE295260/suppl/…` | GSE295260 (PMID 42425764) | 00:17Z | 3,501,763 | `d052236619628720675ad5b634a95b5224db70d35aef8e03edb6970c4d4c2ec1` |
| `data/GSE295260/GSE295260_MCF7_RNA_counts_Cycling.vs.FulvPalbo.clean.txt.gz` | same dir | GSE295260 | 00:17Z | 547,651 | `a547791a5087234344a76a8297de9de49d010426ce7e92b636f5d79b97a3393a` |
| `data/GSE291596/GSE291596_RAW.tar` | `…/GSE291nnn/GSE291596/suppl/GSE291596_RAW.tar` | GSE291596 | 00:28Z | 54,620,160 (= served Content-Length; first attempt timed out at 50,142,449 and was **resumed with `curl -C -`**, then size-checked) | `1ae618c99b0da290547ced3ba96f0d3c5814b545d246a2e733d35002c6fc8223` |
| `data/depmap/OmicsAbsoluteCNGene.csv` | `https://ndownloader.figshare.com/files/51065303` | DepMap 24Q4 Public, figshare article 27993248, file 51065303 | 00:27Z | 238,808,692 | `5f530c797bf12bce68cccc3e763b29491c368bbbced8971733bed807a13b8c13` (MD5 `16afffb33230de2fd13e15e753e28a9b` **= figshare's listed MD5**) |
| `data/msigdb/h.all.v2023.2.Hs.symbols.gmt` | `https://data.broadinstitute.org/gsea-msigdb/msigdb/release/2023.2.Hs/h.all.v2023.2.Hs.symbols.gmt` | MSigDB Hallmark 2023.2.Hs | 00:19Z | 48,690 | `8ff1f036f0988c99d42cf9e5ea24d355f10b8ece5e0d4f6edf26a0458f480780` |
| `data/GSE279738_family.soft.gz` / `GSE295260_…` / `GSE291596_…` | GEO `series/<GSEnnn>/<GSE>/soft/` | | 00:15–00:30Z | — | `8c265b89…d3fa` / `72f8bbba…7f91` / `a4e8123c…2594` |

## 2. Read from the repository's existing cache (NOT re-fetched; cached by Sim 47 on 2026-12-29)
`sims/47-ccnd2-driver-independence/data/`: `GSE248116_All_samples_data_counts.tsv.gz`, `GSE60740_series_matrix.txt.gz`, `GPL17811_table.txt`, `Model.csv`, `OmicsExpressionProteinCodingGenesTPMLogp1.csv` (DepMap 24Q4). ⚠ A night re-verifying freshness must re-fetch.

## 3. Live API reads (ADR-0027: a query response is not a stable object — served-object fingerprint, NO sha256)
NCBI E-utilities `esearch/esummary db=gds` (12 queries, retmax 20 each, 2027-01-01 ~00:10–00:20Z, HTTP 200) · `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE92nnn/GSE92742/suppl/` (listing only, HTTP 200) · `https://api.figshare.com/v2/articles/27993248/files` (HTTP 200) · `scripts/pubmed_fetch.py` on 13 PMIDs (all resolve; abstract-level).
⚠ **Not opened:** `GSE218036` (the V2 lane's item). **Not run:** Sim 58 (the lead's).

## 4. Cohort assay coverage (ADR-0031/32/33)
| group | assay | n_lines | n_patients |
|---|---|---|---|
| CIC-DUX4 fusion-loss arm | RNA-seq CDS1/CDS2 (GSE248116) + array IB120 (GSE60740) | 3 | **NOT ESTABLISHED** (series carry no patient id) |
| CIC-branch CDK2i arm | RNA-seq CIC01/CIC02 (GSE291596) | 2 | NOT ESTABLISHED; partner (DUX4 vs NUTM1) **not established** (Sim 54 §4.4) |
| Ewing CDK4/6i arm | RNA-seq A673/EW8/TC32 (GSE279738); labels: DepMap 24Q4 `OncotreeSubtype` = Ewing Sarcoma | 3 | 3 (PT-IAac7b, PT-m8xCzo, PT-eQaQl0) |
| Liposarcoma CDK4/6i arm | RNA-seq LS8817 (GSE295260) | 1 (4 timepoints, **not independent**) | 1 (`LS8817` absent from Model.csv — coverage gap) |
| CN (cell-line) | DepMap `OmicsAbsoluteCNGene` | CIC-labelled 3/3 present; Ewing-labelled 40 of 51 present | CIC 2 (PT-5JIQX7 ×2 + PT-nDp3Xt); Ewing 39 |
**No CRISPR number appears in this sim (ADR-0031).** `TE441T` (`ACH-000772`) is reported individually and never pooled (ADR-0032); the CN verdict is identical with and without it (every gene CN = 2 in all three lines).
