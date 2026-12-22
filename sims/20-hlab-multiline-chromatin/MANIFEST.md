# Sim 20 — data manifest

**Access date: 2026-12-22** (night 6). Research simulation only — not medical advice.

## IMPORTANT: no whole-file checksums, and why

`pyBigWig` reads bigWig over HTTPS by **HTTP range request**. The 72 bigWig files of GSE176400
(`GSE176400_RAW.tar` = **38,163,548,160 bytes**) and the 45 of GSE248040 were **never downloaded in
full** — only the byte ranges spanning the queried loci were fetched. **A sha256 of a whole file would
therefore be a claim this sim did not earn.** Provenance is recorded instead as: the exact per-sample
URL, and the **bigWig header** read from each file (`version`, `nBasesCovered`, `sumData`, `minVal`,
`maxVal`), which is a fingerprint of the file as served. Headers for all 54 reads are in
`data/sim20_raw_results.json` and `data/sim20_partB_cicdux4.json`.

## Sources

| Source | Accession / endpoint | What was taken | Access |
|---|---|---|---|
| NCBI GEO | **GSE176400** | 18 Ewing sarcoma cell lines x {H3K27me3, H3K4me3, H3K27ac, FLI1/ERG}, hg19 bigWig. 54 of the 72 files read (the three histone marks; the TF tracks were not used). | 2026-12-22, HTTP 200 |
| NCBI GEO | **GSE248040** | CIC-DUX4 chromatin: `CIC2`/`CIC3`/`CIC4` **primary tumours** x {H3K27ac, H3K4me1, H3K4me3, Input}, hg19 bigWig. 12 files read. | 2026-12-22, HTTP 200 |
| Ensembl REST | `grch37.rest.ensembl.org/lookup/symbol/homo_sapiens/<gene>` | GRCh37 coordinates for 22 genes, **fetched live, never hardcoded** | 2026-12-22, HTTP 200 |
| NCBI GEO | both series' `filelist.txt` | complete file enumeration, used for the verified-absence claim | 2026-12-22, HTTP 200 |

### Cell lines read from GSE176400 (18)

A673 · CHLA10 · CHLA25 · EW1 · EW22 · EW24 · EW3 · EW7 · MHHES1 · MIC · POE · RDES · RH1 · SKES1 ·
SKNMC · TC106 · TC32 · TC71

### Local cache (`data/`, gitignored)

| File | Bytes | sha256 |
|---|---|---|
| `GSE176400_filelist.txt` | 5,328 | text manifest fetched from GEO; enumerated in `GSE176400_samples.json` |
| `GSE248040_filelist.txt` | 3,018 | text manifest fetched from GEO |
| `ensembl_grch37_coords.json` | — | derived, live Ensembl GRCh37 |
| `sim20_raw_results.json` | — | derived: all locus means + all 54 bigWig headers |
| `sim20_sensitivity.json` | — | derived, post-hoc analyses |
| `sim20_partB_cicdux4.json` | — | derived, Part B |
| `sim20_verdict.json` | — | derived, pre-registered criteria outcomes |

## Verified absence (ADR-0026)

**GSE248040 contains no H3K27me3 track.** Established by enumerating **all 45 files** in the series
`filelist.txt` and matching assay tokens; present assays are H3K27ac, H3K4me1, H3K4me3, Input, p300 and
DUX4 (MNase). **Sources searched: GEO series supplementary file listing for GSE248040. Not searched:
SRA raw reads for the same BioProject, which could in principle contain unposted marks.**

## Normalisation

Every locus mean is divided by that **file's own** genome-wide mean (`sumData / nBasesCovered` from the
bigWig header), giving a fold-enrichment comparable across files of different depth.
**No input/IgG track exists in GSE176400** — a named limitation in `RESULTS.md`. GSE248040 **does** have
Input, and Part B uses it as a control.

## Grounding

`grounding.tsv` — `scripts/openmed_ner.py --team v3-synthetic-lethality`, exit 0, 99 spans over 37
entities. Entities were period-separated so each receives its own span (the night-1 merge gotcha).
**Not recognized: `antigen presentation`** — a process term outside the NER label sets, recorded rather
than scored. Grounding is name recognition, **not** fact-checking or evidence tiering.
