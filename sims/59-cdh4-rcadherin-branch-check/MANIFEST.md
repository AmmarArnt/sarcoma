# Sim 59 — data manifest

**Night 22 · 2027-01-01 · `sims/59-cdh4-rcadherin-branch-check/`**
**Run by:** the **orchestrator**, main thread (V4 owns the surface-antigen axis and was not a lane tonight)
**Branch** `AmmarArnt/nightly-research-n22`, cut from `origin/main` @ `7e5294a`
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis is a disease
> phenotype, never a person.*

## 1. Files

| File | Source URL | Accession | Bytes | sha256 (**recomputed from the bytes on disk, this session**) |
|---|---|---|---|---|
| `data/GSE60740_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/GSE60740_series_matrix.txt.gz` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `data/GPL17811_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |

### 1a. Download provenance — stated honestly rather than implied

**Neither file was downloaded in this session, and `run_sim59.py` performs NO network fetch whatsoever.**
Both were downloaded by **Sim 19 on 2026-12-21** from the URLs above and have been cached in this repository
since. They were copied into this sim's own `data/` from
`sims/56-cta-construct-antigen-primary-tumour/data/`, and **both sha256 values were RECOMPUTED FROM THE BYTES
ON DISK IN THIS SESSION** by the script itself, as a gate clause rather than as a note. Both **match
`sims/19-*/`, `sims/44-*/` and `sims/56-*/MANIFEST.md` exactly.** No checksum here is copied from a landing
page (ADR-0027).

This is therefore a **fourth independent recomputation** of these two objects' checksums, eleven nights after
the first.

⚠ *The access date for the network fetch is **2026-12-21** (Sim 19's session), not 2027-01-01. **This manifest
does not assert that GEO still serves identical bytes today.** A future night re-verifying freshness against
GEO must re-fetch.*

## 2. The series

**GSE60740**, platform **GPL17811**, **31 samples**, *"Expression profiles of Ewing family of tumors
authenticate distinct molecular entities"* — **expression profiling BY ARRAY** (Affymetrix HG-U133 Plus 2.0
re-annotated to an Entrez-ID custom CDF; every probeset ID is literally `<entrez>_at`, and
`GPL17811_table.txt` carries `ENTREZ_GENE_ID` and `Description` only). Submitter-supplied values are already
log2-scaled; this script applies **no further transform, no pseudocount and computes no fold change**.
Matrix: **18,960 probesets × 31 samples**.

**Groups used (ADR-0032 — assigned from the GEO submitter's own sample characteristics, not from DepMap,
Cellosaurus or Cell Model Passports):**

| Group | `n_samples` | `n_patients` | Material | Used? |
|---|---|---|---|---|
| CIC-DUX4 primary tumour biopsy | **14** | **14** | primary tissue | **yes** |
| EWSR1-NFATc2 primary tumour biopsy | **7** | **7** | primary tissue | **yes — as the comparator** |
| cell line / knockdown samples | 10 | n/a | cultured | **no — deliberately not used** (see `RESULTS.md` §8) |

⚠ **ADR-0033: one biopsy per patient, no shared-patient derivatives.** This is why the resource is stronger
for a presence question than the DepMap CIC branch (3 lines / **2 patients**, and one of those labels is the
contested `TE441T`).
⚠ **ADR-0031: `n` CRISPR = 0 and `n` protein = 0.** There is no functional and no protein measurement anywhere
in this run.
⚠⚠ **The comparator is `EWSR1-NFATc2`, which `CASE-BASELINE.md` §3 makes a D4 SUB-ENTITY. IT IS NOT EWING
SARCOMA**, and no clause here tests a CIC-vs-Ewing contrast.

## 3. The live source read this session

| Identifier | How read | Result |
|---|---|---|
| **PMID 43262301** | `scripts/pubmed_fetch.py --query "43262301[uid]" --summary`, live against NCBI E-utilities, **2027-01-01** | **Resolves. Abstract present. `pmc: null`** — no PMC copy, **full text NOT retrieved**. DOI `10.1177/21679436261519359`, *Monoclon Antib Immunodiagn Immunother* 2026 |

**Nothing else was fetched.** No ClinicalTrials.gov, no DepMap, no Cellosaurus, no UCSC call was made by this
sim.

## 4. Outputs

| File | What it is |
|---|---|
| `run_sim59.py` | The script. Free choices, adequacy gate and both kill criteria are declared **in it, before the run** (ADR-0030) |
| `run_log.txt` | Full console transcript of the run |
| `sim59_verdict.json` | Machine-readable gate result, free choices, cohort provenance, per-gene values and both verdicts |
| `RESULTS.md` | Real numbers, both readings of the firing criterion, and an honest limitations section |
| `entities.txt` | 27 entities named in this sim |
| `grounding.tsv` | `scripts/openmed_ner.py --team orchestrator`, **exit 0, 43 rows**. ⚠ Grounding is **not** fact-checking and **not** tiering |

## 5. Reproduce

```sh
cd /Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research
/Users/ammararnautovic/code/sarcoma/.venv/bin/python sims/59-cdh4-rcadherin-branch-check/run_sim59.py
```

Deterministic — no sampling, no seed, no network. The adequacy gate re-verifies both checksums and both
Sim 56 anchors on every run, so a silent data change cannot pass unnoticed.
