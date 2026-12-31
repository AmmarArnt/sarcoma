# Sim 55 — MANIFEST

**V4 (Immune Watchdog) lane · night 21 · 2026-12-31 · model `claude-opus-5`. All fetches this session.**
**Real data only. Nothing here was invented, and every failed, absent or mis-specified read is recorded
as such, never as a zero.**

> Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not about any
> individual (`SCOPE.md`, normative).

## Interpreter and tool versions (pinned, ADR-0027)

| Tool | Version |
|---|---|
| python | 3.13.18 (`/Users/ammararnautovic/code/sarcoma/.venv/bin/python`, run with `-I`) |
| numpy | 2.4.6 |
| pyBigWig | 0.3.30 |

**Execution: `run_sim55.py`, ONE invocation, exit 0.** No criterion, bar, threshold, pseudocount, window
or panel was changed at any point — the script's docstring is the version that ran. A **post-hoc**
secondary read (`secondary_log.txt`, `sim55_secondary_posthoc.json`) was written **after** the numbers
were seen, is labelled as such in its own header, and **has no criterion attached**; it exists to measure
the size of a gate failure, not to rescue anything.

## A. ADR-0027 — remote range reads. Served-object fingerprints, **NO sha256**

No whole file was downloaded. `pyBigWig` read these six objects over HTTPS by range request, so **there
is no whole-file checksum to give and none is claimed**. The fingerprint is the served object's own
bigWig header, recorded verbatim in `sim55_verdict.json` → `fingerprints_adr0027`. **No checksum was
copied from any landing page.**

| track | GSM | nBasesCovered | sumData | maxVal | chroms |
|---|---|---|---|---|---|
| `CDS1_siCTRL_H3K27ac` | GSM7905067 | 3,234,834,689 | 308,993,057 | 102 | 297 |
| `CDS1_siCTRL_Input` | GSM7905068 | 3,234,834,689 | 308,963,945 | 274 | 297 |
| `CDS1_siQ_H3K27ac` | GSM7905069 | 3,234,834,689 | 308,990,750 | 73 | 297 |
| `CDS1_siQ_Input` | GSM7905070 | 3,234,834,689 | 308,963,295 | 273 | 297 |
| `CDS1_siS_H3K27ac` | GSM7905071 | 3,234,834,689 | 308,991,690 | 64 | 297 |
| `CDS1_siS_Input` | GSM7905072 | 3,234,834,689 | 308,962,829 | 284 | 297 |

**All six opened. 0 fetch failures. 0 chromosome failures. 0 window failures. 22 of 22 windows resolved
on all six chromosome lists.**

⚠⚠ **Read the `maxVal` column before reusing these tracks.** The three H3K27ac tracks are
**102 / 73 / 64** while `sumData` is equal to within 0.01% across all six. That is the signature of the
defect this sim's gate caught — see `RESULTS.md` §3.

### ⚠ A correction to the night-20 handoff, recorded not fixed away (ADR-0025 §1)

`handoff/HANDOFF.md` night 20 §8 item 4 and the night-21 brief both state that the bigWigs for this read
"are already listed with fingerprints in `sims/54-ccne1-direction-and-provider/MANIFEST.md`". **They are
not the same eight objects.** Sim 54 fingerprinted `GSM7905083/84/85/86` and `GSM7905095/96/97/98` — the
`CDS1_MN_DUX4` / `CDS2_MN_DUX4` **DUX4 ChIP and Input** tracks. The **H3K27ac siCTRL / siQ / siS arm is
`GSM7905067`–`GSM7905072`** and had never been fetched or fingerprinted by any prior sim in this
repository. **This run is therefore a NEW remote fetch under ADR-0027, not a computation on bytes already
fingerprinted.** The handoff sentence is wrong about which objects, not about the series.

## B. Source accessions and URLs

| Accession | What it is | URL | Access |
|---|---|---|---|
| **`GSE248040`** | *"CIC-DUX4 chromatin profiling reveals new epigenetic dependencies and actionable therpaeutic targets in CIC-rearranged sarcomas [ChIP-seq]"* (title verbatim, typo included). H3K27ac / H3K4me1 / H3K4me3 / DUX4 / p300 ChIP-seq in `CDS1`, `CDS2` and primary tumours `CIC2`/`CIC3`/`CIC4`. **44 samples.** GRCh37/hg19, CPM-normalised bigWigs from `bamCoverage`, MACS2 2.2.6. Paper **PMID 38275898** | `ftp.ncbi.nlm.nih.gov/geo/samples/GSM7905nnn/<GSM>/suppl/<GSM>_*.bw` over **HTTPS** | 2026-12-31 |
| **`GSE248116`** | Companion knockdown RNA-seq. **Read at sample level this run for ARM ASSIGNMENT ONLY — no expression value was computed from it.** ⚠ **10 samples, of which 4 are the `dGBP1` p300-DEGRADER arm**, so the knockdown design is **4 contrasts over 2 lines**; "GSE248116, n = 10" over-counts a knockdown result by more than half | GEO `acc.cgi?acc=GSE248116&targ=gsm&form=text&view=full` | 2026-12-31 |
| `GSE248117` | **SuperSeries** = `GSE248040` (44) + `GSE248116` (10) = 54. ⚠ **There are no "98 further samples"** — that figure double-counts a parent against its own children | — (not fetched this run; stated from the night-20 record) | — |

**GEO metadata saved verbatim** to `/tmp/n21_fetch/` during the verification phase and the
arm-identifying strings are quoted in `run_sim55.py`'s docstring.

### Arm assignment was READ FROM THE RECORD, never guessed, never inferred from position

`GSE248040` `!Sample_title` + `!Sample_characteristics_ch1`, read 2026-12-31:

- `GSM7905067` `CDS1_siCTRL_H3K27ac` — `chip antibody: H3K27ac (Active Motif, #39134)`
- `GSM7905069` `CDS1_siQ_H3K27ac` — same antibody
- `GSM7905071` `CDS1_siS_H3K27ac` — same antibody
- `GSM7905068/70/72` — the matched Inputs, `chip antibody: none`
- all six — `cell line: CDS1`, `cell type: human CIC-DUX4 sarcoma cell line`

**What `siQ` and `siS` are** is not stated anywhere in `GSE248040`. It was resolved from the **companion
series** `GSE248116`, whose `!Sample_characteristics_ch1` read verbatim 2026-12-31 give
**`treatment: siRNAQ against CIC-DUX4`** and **`treatment: siRNAS against CIC-DUX4`**.
⇒ **two independent siRNAs against the fusion, one control, ONE cell line.**

## C. Coordinates — fetched LIVE, never from memory (FC2)

`api.genome.ucsc.edu`, genome **hg19**, track **`ncbiRefSeqCurated`**, accessed **2026-12-31**. Raw JSON
saved per gene to `raw/ucsc_search_<GENE>.json` and `raw/ucsc_track_<GENE>.json`; distilled to
`tss_hg19.json`. TSS = `txStart` on `+`, `txEnd` on `−`, from the **longest** transcript carrying that
`name2`. **All annotated TSS are recorded per gene.**

**22 of 22 panel genes resolved. 0 coverage gaps.** Genes with more than one annotated TSS, recorded
because the window choice is a free choice: **`ETV4` (3: 41,607,803 · 41,623,267 · 41,623,708)**,
`TAP1` (2), `PSMB8` (2), `GAPDH` (2), `DUSP4` (2). The longest-transcript rule selects one of them.

**Negative control window `chr4:35,000,000–35,002,000`** — **reused from Sim 54, which verified it LIVE
against `ncbiRefSeqCurated` to contain zero rows within ±250 kb. It was NOT re-verified this run**; the
provenance is Sim 54's, named as such.

## D. Independent units (ADR-0033) and labelling provenance (ADR-0032)

| | |
|---|---|
| `n_lines` | **1** (`CDS1`) |
| `n_patients` | **1** — and **unverified**: no patient identifier is published for `CDS1` in the GEO record. The line is a single derivation; `n_patients` is at most 1 and cannot be above it |
| biological replicates | **0.** `siQ` and `siS` are two **independent reagents**, which is a concordance check, **not** a replicate n |
| engineered derivatives | none in the six tracks |
| **p-values** | **NONE COMPUTED ANYWHERE, by declaration (FC9).** With n = 1 per arm a p-value would be false precision |

**ADR-0032 — the resource that assigned the label.** `CDS1`'s `CIC-DUX4 sarcoma` label rests on
**ONE provider**: the GEO submitter's `!Sample_characteristics_ch1` string, plus PMID 38275898.
**Cellosaurus, Cell Model Passport, ATCC and DSMZ were NOT SEARCHED for `CDS1` in this run** — this is a
recorded non-search (ADR-0026), **not** a claim that the line is absent from them. Night 20 separately
found that **Cellosaurus does not carry `IB120`**, a different line, and that `TE441T` remains unresolved
between Cellosaurus and DepMap; neither bears on `CDS1`.

**ADR-0031 — the assay.** Every number in this sim came from **CPM-normalised H3K27ac and Input ChIP-seq
bigWig coverage in `GSE248040`**. No DepMap matrix, no CRISPR screen and no drug-response table was
touched. **The CIC branch has `n = 0` in the DepMap CRISPR matrix, so nothing here is a dependency claim**
and this sim makes none.

## E. Live reads this session, outside the sim

**PubMed via `scripts/pubmed_fetch.py` (NCBI E-utilities), abstract level, 2026-12-31:**
`32109375` · `22751436` · `22733811` · `41813675`.
**PMC full text via E-utilities `efetch db=pmc`, 2026-12-31:** `PMC13111610` (PMID 41813675), 195,492 B
as served.
**PMC ID conversion, 2026-12-31:** `pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/` — confirmed
**`32109375` and `33049208` have NO PMC copy** (`"Identifier not found in PMC"`), consistent with the
night-18/19 record.
**ClinicalTrials.gov API v2, 2026-12-31, all HTTP 200:** `NCT07089992` · `NCT06414434` · `NCT02389244`.

⚠ **A failed fetch, reported as a failure:** the two supplementary workbooks of PMID 41813675
(`41467_2026_70449_MOESM4_ESM.xlsx`, `MOESM6_ESM.xlsx`) were requested from
`pmc.ncbi.nlm.nih.gov/articles/instance/13111610/bin/` and **the server returned HTML of 1,816 and 1,817
bytes, not spreadsheets** (`file` reports *"HTML document text"*). **The processed protein matrix was
therefore NOT obtained and its gene coverage is NOT ESTABLISHED.** See `RESULTS.md` §4.

## F. Grounding (`scripts/openmed_ner.py --team v4-lead`)

**Exit 0. 55 entity rows** over `entities.txt` → `grounding.tsv`. **No score was invented.**
⚠ Two recorded behaviours, neither a result: **bare gene symbols remain a coverage gap for a fifth
consecutive night** — the panel is written out in spelled-out form for exactly that reason — and several
returned spans **merge across newlines** in `entities.txt`, so a span's `start`/`end` can cover more than
one named entity. **Grounding is not fact-checking and not tiering** (ADR: it is a naming check only).

## G. `research_models.py`

**NOT RUN.** Night 19 saw it fail in both directions in a single night, and every load-bearing abstract
this run was read directly from NCBI instead. **A score is not a tier, a citation, a verification or a
confidence, and a high entailment score never clears a `[VERIFY]`.**

## H. Files in this directory

| File | What it is |
|---|---|
| `run_sim55.py` | the script, with **every free choice and all four kill criteria in its docstring, written before it was executed once** |
| `run_log.txt` | stdout of the single invocation |
| `sim55_verdict.json` | fingerprints, gate parts, per-gene statistics, criteria verdicts, TSS provenance |
| `secondary_log.txt`, `sim55_secondary_posthoc.json` | ⚠ the **POST-HOC** normalisation check, **no criterion attached**, written after the numbers were seen |
| `tss_hg19.json`, `raw/` | live UCSC coordinate provenance |
| `entities.txt`, `grounding.tsv`, `grounding_stderr.txt` | grounding inputs and output |
| `RESULTS.md` | real numbers and honest limitations |
