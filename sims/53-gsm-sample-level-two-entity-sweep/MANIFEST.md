# MANIFEST — Sim 53, GEO sample-level (gsm) sweep for the two-entity round-cell cohort

**Accessed 2026-12-30T05:25:21Z → 05:26:24Z.** Night 20. Run by the orchestrator in the main thread.

## 1. No sha256, by design (ADR-0027)

Every read is a **remote API read against a live query endpoint** (NCBI E-utilities `db=gds`, GEO
`acc.cgi`). There is no stable object to digest. Recorded instead, one row per read **including any failed
or rate-limited attempt**, in `raw/FINGERPRINTS.tsv`: UTC timestamp, verbatim URL/query, HTTP status,
content-type, byte count, saved path. **23 reads, 23 × HTTP 200, no 429 and no retry this run.** Raw
responses are saved under `raw/`; `RESULTS.md` is adjudicated from those bytes, not from a re-fetch.

## 2. Sources

| # | Resource | Endpoint | Query (verbatim) | Saved |
|---|---|---|---|---|
| 1–10 | NCBI GEO DataSets, **sample level** | `esearch.fcgi` `db=gds` `retmax=5000` | `<term> AND gsm[Entry Type]` for the ten terms in `sweep.py::GSM_TERMS` | `raw/gsm_q0..9.json` |
| 11–12 | " | `esummary.fcgi` `db=gds` | the 152 de-duplicated GSM UIDs | `raw/gsm_summ_0..1.json` |
| 13–16 | NCBI GEO DataSets, **series level, un-truncated** | `esearch.fcgi` `db=gds` `retmax=5000` | Sim 51's four terms verbatim, `AND gse[Entry Type]` | `raw/gse_q0..3.json` |
| 17 | " | `esummary.fcgi` | the 31 series UIDs | `raw/gse_summ_0.json` |
| 18–19 | " | `esearch`/`esummary` | accession lookup for series reached only through samples | `raw/newgse_*.json` |
| 20–23 | GEO `acc.cgi` `targ=gsm&form=text&view=brief` | — | `GSE320108`, `GSE223546`, `GSE295624`, `GSE295625` | `raw/GSE*_samples.txt` |

One further read, **not saved and not fingerprinted** (a deviation, recorded): the series record of
`GSE295624` (`targ=self`) was read to the terminal for its `Series_pubmed_id`, `overall_design` and
supplementary-file lines. It is re-issuable from the URL in `RESULTS.md` §4.

## 3. Derived files

`series_from_gsm.json` (series → CIC-term-matching samples) · `candidates_new.json` (the 9 series new
relative to Sim 51, with summaries) · `run_log.txt` (stdout of the run) · `entities.txt`, `grounding.tsv`.

## 4. Versions

Python from the main checkout's venv (`/Users/ammararnautovic/code/sarcoma/.venv/bin/python`), standard
library only; `curl` for every network read. No expression matrix was downloaded and no number in this sim
is a measurement — it is an enumeration of search responses.
