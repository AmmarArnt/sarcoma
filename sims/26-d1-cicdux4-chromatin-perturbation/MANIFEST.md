# Sim 26 — data manifest

**Access date: 2026-12-24** (night 9). **Assembly: GRCh37/hg19**, confirmed from every served header
(`chr1 = 249,250,621`; `nBasesCovered = 3,234,834,689`).

## ⚠ No whole-file checksum exists for this sim, and here is why (ADR-0027)

Every one of the **34 chromatin tracks** was read by **HTTP range request directly from the served
bigWig**. **No whole file was downloaded, so no sha256 was computed.** Per ADR-0027 a **served-object
fingerprint** is recorded instead — the exact per-sample URL, the container header read from the remote
object (`version`, `nLevels`, `nBasesCovered`, `minVal`, `maxVal`, `sumData`, `sumSquared`), the
genome-wide mean derived from it, and the access date. The complete per-track record is in
**`data/sim26_served_object_fingerprints.json`** (34 entries, `failures: []`).

**No checksum was copied from a landing page.** Doing so would assert bytes this session never received.

## Source

**GEO `GSE248117`** — the superseries of `GSE248040`. CIC-DUX4 sarcoma: primary tumours and cell lines,
ChIP-seq, bigWig only. Identified by night 8's source sweep (`handoff/source-sweep-2026-12-24.md`) as
holding CIC-DUX4 material night 6 did not analyse. File list retrieved from
`https://ftp.ncbi.nlm.nih.gov/geo/series/GSE248nnn/GSE248117/suppl/filelist.txt`.

URL pattern: `https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM7905nnn/<GSM>/suppl/<file>.bw`

| Group | Samples | Marks | GSMs |
|---|---|---|---|
| **Primary tumours** (night 6's samples, re-read) | CIC2, CIC3, CIC4 | H3K27ac, H3K4me1, H3K4me3, Input | GSM7905055–GSM7905066 |
| **Cell lines** (NEW this night) | CDS1 ×2 reps, CDS2 ×2 reps | H3K27ac, H3K4me1, H3K4me3, Input | GSM7905075–GSM7905082, GSM7905087–GSM7905094 |
| **siCIC-DUX4 arm** (NEW, the causal leg) | CDS1_siCTRL, CDS1_siQ, CDS1_siS | H3K27ac, Input | GSM7905067–GSM7905072 |

⚠ **There is NO H3K27me3 (or any repressive-mark) track anywhere in GSE248117.** Night 8 verified across
GEO, SRA, ArrayExpress/BioStudies and ENCODE that **no repressive-mark chromatin data exists for any
CIC-DUX4 model**. That is a **verified absence, not a search gap.**

## Gene coordinates

- 21 genes from `sims/20-hlab-multiline-chromatin/data/ensembl_grch37_coords.json` (cached, Sim 20).
- 12 genes fetched **live** from `grch37.rest.ensembl.org/lookup/symbol/homo_sapiens/` on 2026-12-24
  (`CIITA`, `IRF1`, `ETV4`, `ETV5`, `DUSP6`, `CCND2`, `MUC5AC`, `MYOD1`, `ALB`, `NR0B1`, `PSMB5`,
  `HLA-DRA`) → `data/ensembl_grch37_extra.json`. Every record returned `assembly_name: GRCh37`.
  **Nothing is hardcoded.**

## Normalisation, declared

`mean(interval) / (sumData / nBasesCovered)` per served file — **fold enrichment over that file's own
genome-wide mean**, the identical method Sim 20 used. Where a matched Input exists the
**input-normalised** value `fold(ChIP)/fold(Input)` is also computed, and **both** are reported for
`K-26-C0`.

**Promoters = TSS ± 2 kb and are read EXACT.** **Gene bodies are read from the bigWig zoom levels
(`exact=False`)** because several bodies in this panel are 50–95 kb on 300–400 MB served files, and an
exact read of those made the first attempt unmonitorably slow (it was stopped and restarted; the change
is declared in the script, not silent). **Only promoter values enter any pre-registered criterion**;
body values are context and are zoom-level estimates.

**What this normalisation fails to control for:** copy-number state (a deletion reads as an unmarked
locus — Sim 17's *CDKN2A* lesson; no CNV screen was run for CDS1, CDS2 or the three tumours),
**mappability across the MHC**, and the **HLA polymorphism confound** that Sim 20 addressed with `K-M3`
and **this sim did not re-run** — see `RESULTS.md` §4, which declines to use the one comparison that
confound would invalidate.

## Outputs

| File | Contents |
|---|---|
| `data/sim26_verdict.json` | all six pre-registered criteria with their per-sample evidence |
| `data/sim26_signal.json` | per-track, per-gene promoter and body fold enrichment |
| `data/sim26_served_object_fingerprints.json` | the 34 served-object fingerprints (ADR-0027) |

`sims/*/data/` is gitignored; nothing above is committed.

## Grounding

`grounding.tsv` — OpenMed NER, **38/38 entities recognised**, union of teams
`v3-synthetic-lethality`, `v3-epigenetic`, `v4-lead`, entities joined by `". "` per the night-1 gotcha
(`docs/07`). Grounding is **not** fact-checking.
