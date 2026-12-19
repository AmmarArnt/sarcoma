# Sim 11 — Data MANIFEST

**Access date: 2026-12-18.** Everything below was fetched live in that run. No dataset, PMID, abstract or
score here was authored by an agent. If a fetch fails the script exits 3 and writes nothing, so a partial
pool is never silently reused.

## Primary source — NCBI PubMed via E-utilities

| | |
|---|---|
| Base URL | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` |
| Endpoints | `esearch.fcgi` (query → PMID list, relevance order), `efetch.fcgi` (PMID → XML record, POST) |
| Client | `scripts/pubmed_fetch.py` — tool id `sarcoma-research-sim`, no contact address sent |
| Rate limit | 3 req/s unauthenticated (throttled in-client); set `NCBI_API_KEY` for 10 req/s |
| Terms | NCBI E-utilities usage policy — https://www.ncbi.nlm.nih.gov/books/NBK25497/ |
| Fields kept | `pmid, title, abstract, journal, year, doi, pmc, publication_types, flags` |

Queries, per-question pool sizes, and the PubMed relevance position of each gold PMID are recorded in
`pool_manifest.json` (machine-readable, both arms).

## Models (Hugging Face, weights cached locally)

| Alias | Repo | Role | License |
|---|---|---|---|
| `medcpt_query` | `ncbi/MedCPT-Query-Encoder` | encodes the question | NCBI terms (US Gov work) |
| `medcpt_article` | `ncbi/MedCPT-Article-Encoder` | encodes title+abstract | NCBI terms (US Gov work) |
| `medcpt_rerank` | `ncbi/MedCPT-Cross-Encoder` | reranks the top 40 | NCBI terms (US Gov work) |

Registry + per-team mapping: `docs/12-research-assist-models.md`. No model was fine-tuned, and no weights
are committed to this repo.

## Gold set

The 11 gold PMIDs are quoted from `simulation-output/protocol-v4.md` § Bibliography, where the project had
already declared them load-bearing. They are **not** a new curation made for this sim. Each row's `why`
column in `gold_recovery.csv` records that provenance verbatim.

## Cached pools (`data/`, gitignored)

One JSONL per arm per question; `<records>` = records retained (abstract present).

| File | Records | sha256 (first 24) | Size |
|---|---|---|---|
| `narrow_Q1-mhc1-p300.jsonl` | 60 | `4a23691a36a29a74d26fe751` | 110 KB |
| `narrow_Q10-hyperthermia-sts.jsonl` | 55 | `3628b00ae1d312b8dc30d8e7` | 118 KB |
| `narrow_Q2-p300-requirement.jsonl` | 6 | `697b5acceb8d0b102c2faa4c` | 10 KB |
| `narrow_Q3-dux4-stat1-isg.jsonl` | 14 | `955c43a8fe6040a12e1f4167` | 22 KB |
| `narrow_Q4-mcl1-tumoroid.jsonl` | 3 | `912d3be9e9ee973d1a2da2e8` | 5 KB |
| `narrow_Q5-hmga2-igf1r.jsonl` | 5 | `a1f7e25ee0391626dcf20178` | 8 KB |
| `narrow_Q6-sarc028.jsonl` | 60 | `ca3e7de57d46d57ab8221211` | 148 KB |
| `narrow_Q7-dual-icb-case.jsonl` | 4 | `7a9e75339dc4de52211a7737` | 7 KB |
| `narrow_Q8-atbc-harm.jsonl` | 58 | `a1cd3b486d1f2d1a8f98e638` | 146 KB |
| `narrow_Q9-fermented-foods.jsonl` | 60 | `d70b6ad19fbbcf970cb7fed5` | 130 KB |
| `wide_Q1-mhc1-p300.jsonl` | 266 | `3e207c660111de77b63b8817` | 497 KB |
| `wide_Q10-hyperthermia-sts.jsonl` | 291 | `02681735a5b3cc919a7fd28b` | 569 KB |
| `wide_Q2-p300-requirement.jsonl` | 6 | `697b5acceb8d0b102c2faa4c` | 10 KB |
| `wide_Q3-dux4-stat1-isg.jsonl` | 14 | `955c43a8fe6040a12e1f4167` | 22 KB |
| `wide_Q4-mcl1-tumoroid.jsonl` | 3 | `912d3be9e9ee973d1a2da2e8` | 5 KB |
| `wide_Q5-hmga2-igf1r.jsonl` | 5 | `a1f7e25ee0391626dcf20178` | 8 KB |
| `wide_Q6-sarc028.jsonl` | 80 | `854dea30c15ad50d93cdd17f` | 201 KB |
| `wide_Q7-dual-icb-case.jsonl` | 4 | `7a9e75339dc4de52211a7737` | 7 KB |
| `wide_Q8-atbc-harm.jsonl` | 395 | `03a1754a27431c2a0c31739f` | 841 KB |
| `wide_Q9-fermented-foods.jsonl` | 172 | `48ded52e04decc1aff1b3dc7` | 356 KB |

Identical hashes across arms mean the query returned fewer records than `retmax` in both arms, so the two
arms fetched the same pool — expected for the narrow CIC-DUX4 queries (Q2, Q3, Q4, Q5, Q7).

## Committed outputs

`RESULTS.md` · `summary.json` · `gold_recovery.csv` · `pool_manifest.json` ·
`ranking_<arm>_<question>.csv` (20 files) · `entities.txt` · `grounding.tsv`

## Grounding

`grounding.tsv` — **RUN** 2026-12-18, 76 entity rows, `openmed_ner.py --team orchestrator`
(oncology + pharma + disease SuperClinical models). Grounding confirms the named entities are recognised
biomedical terms; it is not fact-checking and not evidence tiering (CLAUDE.md §5).
