# Sim 17 — data manifest

**Access date: 2026-12-21.** All raw downloads are cached under `data/` (gitignored). Every number in
`RESULTS.md` traces to one of these. Nothing here was generated, imputed or simulated.

## Primary sources downloaded this run

| File | Source URL | Accession | Bytes | sha256 |
|---|---|---|---|---|
| `GSE285015_isoform_counts.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE285nnn/GSE285015/suppl/GSE285015_EWS_RDES_SKES1_tazemetostat_entinostat_treated_RNA_isoform_counts.txt.gz` | **GSE285015** | 9,207,644 | `01fce08b6bfbc5a1819ae1f4b091cf35d26a078c8b871f05379aa2b82cba6ce6` |
| `GSE285015_DESeq2.xlsx` | `.../GSE285015_EWS_RDES_SKES1_tazemetostat_entinostat_treated_RNA_DESeq2_results_diff_0.05.xlsx` | **GSE285015** | 36,804,247 | `c9c7ff7685d4fb931c11e4da107babfb245e54e3173e6b61281ba836de6836e2` |
| `GSE291134_macs2_peak_files.tar.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE291nnn/GSE291134/suppl/GSE291134_macs2_peak_files.tar.gz` | **GSE291134** | 41,097,554 | `6df31b2c24faa5ee398e26d9c429fb52298af36188f917934756f42fce0e00b0` |
| `ensembl_symbol_transcripts.json` | `https://rest.ensembl.org/lookup/symbol/homo_sapiens/{SYMBOL}?expand=1` | Ensembl REST, live | — | derived; one HTTP call per symbol, 56/58 resolved |

### Provenance of the two GEO series

- **GSE285015** — *"Induction of GD2 expression by combination chromatin-directed inhibitors enhances
  targeting of Ewing sarcoma and osteosarcoma by CAR-T cells"*, posted **2026-12-18** (three days before
  this run). **No linked PubMed ID as of 2026-12-21** — `esummary` returns an empty `pubmedids` list.
  It is therefore cited here **as a dataset accession, not as a paper**; no author, journal or claim is
  attributed to it beyond what the deposited matrix itself contains. The experimental design is read from
  the deposited column names, not from an abstract.
- **GSE291134** — *"Dynamic modelling of EWS::FLI1 fluctuations …  [CUT&RUN]"*, linked to
  **PMID 41484205**, *EMBO Mol Med* 2026 Feb;18, doi `10.1038/s44321-025-00364-7` — resolved live against
  NCBI `esummary` this run. Sample-to-mark mapping taken from the series' own
  `GSE291134_sample_metadata.tsv.gz`, not inferred from file names alone.

## Re-used, NOT re-downloaded (and therefore NOT independent data)

| File | Origin | Used for | Independence note |
|---|---|---|---|
| `../14-ezh2-slfn11-chromatin-axis/data/OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public (figshare), manifest in Sim 14 / Sim 02 | Part D2 | **Same accession as night 4.** Explicitly a generality check, never counted as an independent night. |
| `../14-ezh2-slfn11-chromatin-axis/data/Model.csv` | DepMap 24Q4 Public | Part D2 line annotation | as above |
| `../14-ezh2-slfn11-chromatin-axis/data/SK-N-MC_H3K27ac_ENCFF490ICV.bed.gz` | ENCODE `ENCFF490ICV` | Part D1 | ENCODE, same portal as night 4, different line |
| `../14-ezh2-slfn11-chromatin-axis/data/SK-N-MC_H3K4me3_ENCFF163LYZ.bed.gz` | ENCODE `ENCFF163LYZ` | Part D1 | as above |

## Derived outputs written by `run_hlab_ezh2i.py`

| File | Contents |
|---|---|
| `results.json` | every computed number, with the kill-criterion verdicts |
| `ezh2i_panel_log2fc.csv` | 56-gene panel × 2 lines × 3 treatments, CPM + log2FC + Welch p |
| `cutrun_a673_peak_coverage.csv` | per-sample peak coverage over each panel gene's promoter and body |
| `chromatin_state_vs_ezh2i_response.csv` | the joint table: A673 chromatin class × tazemetostat response |
| `depmap_classI_by_subtype.json` | Part D2 split by Ewing vs rhabdoid/ATRT |

## What was looked for and could NOT be obtained

- **H3K27me3 in a second round-cell cell line.** `GSE176400` (the Ewing Sarcoma Cell Line Atlas, 18 lines
  with histone marks) deposits **bigWig only**, and no `pyBigWig`/`deeptools` is installed in this venv, so
  its signal could not be quantified without writing a bigWig reader. `GSE61953`, `GSE61944`, `GSE176339`
  and `GSE267223` are likewise bigWig-only. This is the single biggest remaining gap for this lead and the
  reason Part B is independent on **method and accession but not on cell line**.
- **CELLxGENE Census** — `api.cellxgene.cziscience.com` **read-timed-out** in this session's egress probe
  (it answered HTTP 200 on night 4). Recorded, not worked around.

Research simulation / hypothesis generation only. Not medical advice, not a diagnosis.
