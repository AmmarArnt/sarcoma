# Sim 33 — data manifest

Night 11 · 2026-12-25. Research simulation only — **not medical advice, not a diagnosis, not a
testing or treatment recommendation.**

## No new download

This sim re-analyses **the exact bytes Sim 31 downloaded on 2026-12-25** and adds no data. That is
deliberate: the question — "is night 10's alkylator association an artefact of per-line general drug
sensitivity?" — is answerable only on the same inputs, and bringing in new data would confound the
method change with a data change.

| File read by this run | Source URL (fetched by Sim 31) | Release | Access date | sha256 — **re-computed this session, 2026-12-25** |
|---|---|---|---|---|
| `../31-slfn11-alkylator-nci60/data/output/DTP_NCI60_ZSCORE.xlsx` (9,207,502 B) | `https://discover.nci.nih.gov/cellminer/download/processeddataset/DTP_NCI60_ZSCORE.zip` | **CellMiner v2.16**, released 2026-10-28 | 2026-12-25 (by Sim 31) | `834337d8cab8c925d5815138e96b7e0045183c41c6acd125e0b6a0dcba8ffd2a` |
| `../31-slfn11-alkylator-nci60/data/output/RNA__RNA_seq_composite_expression.xls` (29,035,008 B) | `https://discover.nci.nih.gov/cellminer/download/processeddataset/nci60_RNA__RNA_seq_composite_expression.zip` | **CellMiner v2.16** | 2026-12-25 (by Sim 31) | `4a6defaa85eac4a54b0a78fe2fc56c5eb1c2bce7535bc95c184eb372f151c5ca` |

**Both hashes were computed in this session over the bytes this run actually read**, not copied from
Sim 31's manifest (ADR-0027: never assert a checksum this session did not compute). They **match**
the values Sim 31 recorded for the same two files, which is the point — the inputs are byte-identical,
so any difference between night 10's numbers and tonight's is a **method** difference and nothing else.

## What the inputs contain

- `DTP_NCI60_ZSCORE.xlsx`, sheet `all`, header row 9: **26,572 compounds × 62 line columns**, activity
  z scores (higher z = more sensitive), plus CellMiner's own `Mechanism of action c`,
  `Clinical status g`, `NSC # b` and `Drug name` fields. **The drug classes in this sim are
  CellMiner's MOA strings, not a hand-picked list** — which is the one thing that would otherwise make
  a positive result worthless.
- `RNA__RNA_seq_composite_expression.xls`, sheet `Results`, header row 11: **23,808 genes**,
  log₂(FPKM+1) per line. **60 lines are present in both tables** and only those 60 are used.

## Live queries made during this night's work (recorded for ADR-0026 stall provenance)

| Query | Endpoint | Date | Result |
|---|---|---|---|
| `SLFN11 AND melphalan` | PubMed esearch | 2026-12-25 | **0 records** |
| `SLFN11 AND bendamustine` | PubMed esearch | 2026-12-25 | **0 records** |
| `SLFN11 AND sarcoma` | PubMed esearch + efetch via `scripts/pubmed_fetch.py` | 2026-12-25 | **21 records**, all fetched with abstracts |
| `SLFN11 AND (xenograft OR PDX OR "in vivo")` | PubMed esearch + efetch | 2026-12-25 | **41 records with abstracts** |
| `SLFN11 AND (patient-derived xenograft OR PDX)` | PubMed esearch | 2026-12-25 | 14 records |

Every PMID quoted in `RESULTS.md` came from NCBI **this run** via `scripts/pubmed_fetch.py`
(golden rule 1). **Abstracts only — every literature claim is `[VERIFY]` and forward-lane
(ADR-0020).**

## Outputs

| File | Content |
|---|---|
| `run_log.txt` | full stdout, every number as printed |
| `sim33_verdict.json` | all criteria with statements, inputs and outcomes; the declared free choices; the pre-declared E1 partition |
| `slfn11_partial_rho_by_class.csv` | every compound × both estimators: raw rho, partial rho, OLS-residual rho, p, n |
| `RESULTS.md` | the write-up, with limitations |
| `entities.txt`, `grounding.tsv` | OpenMed NER grounding |

## Grounding

`scripts/openmed_ner.py --check` → exit 0, weights cached, Hub HTTP 200 (2026-12-25).
Grounding **RAN** with `--team v1-lead` (drugs + genes, the correct team for this panel); 19 spans (20 lines including the header).
Grounding confirms terms are recognised biomedical entities — **it is not fact-checking and not
evidence tiering**, and it cannot tell you that an agent was withdrawn or a trial closed.
