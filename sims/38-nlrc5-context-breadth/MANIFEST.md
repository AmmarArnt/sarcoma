# Sim 38 — data manifest

**Night 14, 2026-12-26.** Real data only. Every file was downloaded in this session;
**every sha256 was computed in-session from the bytes received** and none was copied from
a landing page (ADR-0027, golden rule 1). Access date **2026-12-26**. Downloads cached
under this sim's gitignored `data/`.

## Files

| File | Bytes | sha256 (computed in session) |
|---|---|---|
| `GSE159377_gene_exp_with_symbol.xls.gz` | 3,975,931 | `961c3524d3df0761ff538475225d9f480ef2031c50aca18d6d820d642cc818c0` |
| `GSE159377_family.soft.gz` | 2,306 | `6fcb1405352061351104524b135f5429b161247a17f190704950ccf537e017b2` |
| `GSE233194_TDM_DESeq2_log2_plus1_normalized_count.csv.gz` | 396,123 | `a31f3d1af8fe1a223e883862f7818ccc87df9499b32d76df78a791aabde2d511` |
| `GSE233194_TDMa_DESeq2_log2_plus1_normalized_count.csv.gz` | 399,230 | `1fdf2e69cc13dc80c4e2bdb613bde922ac24d860ca4b469e73b6e39994b2a3f7` |
| `GSE233194_VIVO_DESeq2_log2_plus1_normalized_count.csv.gz` | 737,611 | `0184548c39c453c791000d50d423b2229feec078f9baec762dabd7758e0d30bb` |
| `GSE233194_family.soft.gz` | 3,205 | `329dd064999d62312e8c4baf1554827cb970d6ca673fabfc5630e342e0275545` |

**Download failures: none** (`provenance.json` records the empty failure list).

## Sources

| Accession / endpoint | What it is |
|---|---|
| **GSE159377** | *"The subcellular redistribution of NLRC5 promotes angiogenesis via interacting with STAT3 in endothelial cells."* **HUVEC**, siNLRC5 vs siNC (50 nM, 48 h), starved 12 h, then **VEGFA-165 50 ng/mL 12 h. NO interferon of any kind.** n = 3 vs 3. `GPL24676`. |
| **GSE233194** | *"**Targeted demethylation and activation of NLRC5** augments cancer immunogenicity through MHC class I."* **Mouse B16F10 melanoma**, sgScramble vs Nlrc5-targeting sgRNA; sublines **TDM** (2 v 2) and **TDMa** (2 v 2) in vitro, plus **VIVO** whole tumours (4 v 4). DESeq2 `log2(normalised count + 1)`. ⚠ **This is an ACTIVATION study, not a knockout — see `RESULTS.md` §4.** |
| **SigCom LINCS** `metadata-api/signatures/find` | Queried live. No file downloaded; every request's **HTTP status and wall-clock latency** is in `provenance.json`. |
| **GEO `acc.cgi`** (GSE203385, GSE203384, GSE203430) | Series records fetched live for the Part-D provenance correction. |

### GSE159377 unit verification — computed, not assumed

The provider's per-sample columns are **already log2**. This is verified in
`run_sim38.py` and recorded in `sim38_verdict.json`:

- if the columns are log2, the provider's own `G2_vs_G1_log2FoldChange` equals the
  difference of group means on them to a maximum absolute error of **4.1 × 10⁻⁸** over
  **31,782 rows**;
- if they were linear, the same comparison has a maximum absolute error of **28.98**.

### GSE233194 symbol indexing

The provider ships Ensembl IDs in `Row.names` with symbols in a separate `Gene_name`
column. The analysis re-indexes on the **symbol**; duplicate symbols are collapsed
**keep-first**, declared, with **no aggregation across duplicate rows** because the
values are already log-scale and summing them would be wrong.

## SigCom LINCS — what was asked and what came back (ADR-0026)

**The contested query was repeated four times in-script and 504'd every time.** Latency
60.3–60.4 s each. `provenance.json` → `part_a_lincs.contested_query_attempts`.

⚠ **Out-of-script observation, recorded because it matters and because the script did not
capture it:** earlier in the same session, ad-hoc probes of the **identical** query
(`A673 × CRISPR Knockout`, limit 5) returned **HTTP 200 with an empty array in under a
second**, twice. So the endpoint gave **two different outcomes to one request**. That is
why the night does not rest on any negative response — see `RESULTS.md` §2.

**Positive-side census (the thing that settles it):**

| | |
|---|---|
| Pages fetched | **44** (of a declared 120 cap) |
| Records sampled | **8,800** |
| Stopping rule | page 200, stop after 20 barren pages, cap 120 — **declared before the run** |
| Ended because | **SATURATED — 20 consecutive pages added no new cell line** |
| Distinct cell lines | **19 named**, plus one `<<missing cell_line field>>` bucket |
| **A673 present** | **False** |

The 19: `A375 · A549 · AGS · BICR6 · DANG · DLD1 · ES2 · HCC44 · HS944T · HT29 · HUH751 ·
IPC298 · LCLC103H · MCF7 · NPC · PC3 · SNU761 · U251MG · YAPC`. **Not one is a sarcoma.**

**Adequacy gate:** all **10/10** of the cell lines Sim 36 found *NLRC5* knockouts in
return records at **HTTP 200** under the **identical query shape** (5/5 each, capped).

**Per-line corroboration, fast-fail (20 s, 1 try):** `A673 × CRISPR Knockout` → **n = 0 at
HTTP 200**, in the same run as the passing gate. `A673` unfiltered → **25 records, all
`Chemical`**. `SKES1` (SK-ES-1, Ewing) → **25 records, all `Chemical`**. `U2OS`
(osteosarcoma) → **25 records, all `Overexpression`** — a sarcoma line *does* have an
overexpression arm in LINCS.

**28 of the 30 round-cell/sarcoma line names BLOCKED (timeout at 20 s) and are recorded
as blocks, never as zeroes.** The census is what carries the verdict; the per-line
queries only corroborate it.

**Out-of-script, same session:** `pert_name = NLRC5` unfiltered returns **21 signatures,
all `pert_type = CRISPR Knockout`** — so there is **no *NLRC5* overexpression and no
*NLRC5* shRNA signature**, established from the positive side. The combined
`NLRC5 × Overexpression` and `NLRC5 × shRNA` queries both **504/timed out**, which is
exactly why the unfiltered route was used. This corroborates night 13's finding by a
method that does not depend on a negative response.

## Not searched / blocked, named as such

- **ReMap 2022** `byTarget=NLRC5` — HTTP 500 on night 13; **not re-probed tonight.**
- **clue.io L1000 API** — account key required; **not attempted.**
- **DepMap PRISM** — JS bot gate; **not attempted** (tenth night).
- **ArrayExpress/BioStudies, SRA raw reads, ENCODE** — **not searched tonight** for
  *NLRC5* perturbation series. Night 13 searched ENCODE by name and found 0.
- **GSE203384 / GSE203430 supplementary files were NOT downloaded.** Their series records
  were read and both are **IFNα-exposure** designs with no *NLRC5* perturbation, so they
  cannot answer this question; downloading a 1.7 GB `.h5ad` to confirm a design already
  stated in its own metadata was judged unnecessary. Stated rather than implied.
