# Sim 63 — data manifest

**Night 23 · 2027-01-02 · `sims/63-alkbh5-epitranscriptomic-barrier/`**
**Run by:** the **`mrna-vaccine-lead`** lane (drawn at random against V4 at equal staleness 2)
**Branch** `AmmarArnt/nightly-research-n23`, cut from `origin/main` @ `f424ea3`
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`
**Sim number:** 63, **reserved for this lane by tonight's dispatch** (62 → V1, 64 → orchestrator).
`sims/00-INDEX.md` is the authority.

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis is a disease
> phenotype, never a person.*

## 1. Files

| File | Source URL | Accession | Bytes | sha256 (**recomputed from the bytes on disk, this session**) |
|---|---|---|---|---|
| `data/GSE60740_series_matrix.txt.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE60nnn/GSE60740/matrix/GSE60740_series_matrix.txt.gz` | **GSE60740** | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `data/GPL17811_table.txt` | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL17811&targ=self&view=data&form=text` | **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` |

### 1a. Download provenance — stated honestly rather than implied

**Neither file was downloaded in this session, and `run_sim63.py` performs NO network fetch whatsoever.**
Both were downloaded by **Sim 19 on 2026-12-21** from the URLs above and have been cached in this repository
since; they were copied into this sim's own `data/` from `sims/59-cdh4-rcadherin-branch-check/data/`. **Both
sha256 values were RECOMPUTED FROM THE BYTES ON DISK IN THIS SESSION** by the script itself, as gate clause
(i) rather than as a note. Both match `sims/19-*/`, `sims/44-*/`, `sims/56-*/` and `sims/59-*/MANIFEST.md`
exactly. No checksum here is copied from a landing page (ADR-0027).

This is a **fifth independent recomputation** of these two objects' checksums, twelve nights after the first.

⚠ *The access date for the network fetch is **2026-12-21**, not 2027-01-02. **This manifest does not assert
that GEO still serves identical bytes today.** A future night re-verifying freshness against GEO must
re-fetch.*

## 2. The series

**GSE60740**, platform **GPL17811**, **31 samples**, *"Expression profiles of Ewing family of tumors
authenticate distinct molecular entities"* — **expression profiling BY ARRAY** (Affymetrix HG-U133 Plus 2.0
re-annotated to an Entrez-ID custom CDF; every probeset ID is literally `<entrez>_at`, and
`GPL17811_table.txt` carries `ENTREZ_GENE_ID` and `Description` only). Submitter-supplied values are already
log2-scaled; this script applies **no further transform, no pseudocount, and computes no fold change**.
Matrix: **18,960 probesets × 31 samples** (587,760 pooled probeset × sample values).

**Groups used (ADR-0032 — assigned from the GEO submitter's own sample characteristics, not from DepMap,
Cellosaurus or Cell Model Passports):**

| Group | `n_samples` | `n_patients` | Material | Used? |
|---|---|---|---|---|
| CIC-DUX4 primary tumour biopsy | **14** | **14** | primary tissue | **yes** |
| EWSR1-NFATc2 primary tumour biopsy | **7** | **7** | primary tissue | **yes — as the comparator** |
| cell line / knockdown samples | 10 | n/a | cultured | **no — deliberately not used** (see `RESULTS.md` §7) |

⚠ **ADR-0033: one biopsy per patient, no shared-patient derivatives.** This is why the resource is stronger
for a presence question than the DepMap CIC branch (3 lines / **2 patients**, one label contested).
⚠ **ADR-0031: `n` CRISPR = 0 · `n` protein = 0 · `n` m6A = 0 · `n` deconvolution = 0.** There is **no
functional and no protein measurement anywhere in this run**, and **no m6A measurement of any kind exists for
the CIC branch in any public dataset** — a **coverage gap** (ADR-0026), never a null.
⚠⚠ **The comparator is `EWSR1-NFATc2`, which `CASE-BASELINE.md` §3 makes a D4 SUB-ENTITY. IT IS NOT EWING
SARCOMA**, and no clause here tests a CIC-vs-Ewing contrast.

### 2a. A platform-annotation method note worth carrying forward

`ALKBH5` **does not appear by symbol anywhere in `GPL17811_table.txt`.** The annotation predates the symbol
and reads `54890_at   54890   alkB, alkylation repair homolog 5 (E. coli)`. **A lane that had grepped the
symbol and stopped would have recorded a false COVERAGE GAP and closed the thread for the wrong reason.** The
Entrez id used here was read out of the platform file itself, not from memory — the same practice night 22
used to read `CDH4`'s id. Every Entrez id in the context panel was read the same way.

## 3. The live sources read this session

| Identifier | How read | Result |
|---|---|---|
| **PMID 43265454** | `scripts/pubmed_fetch.py --query "43265454[uid]"`, live against NCBI E-utilities, **2027-01-02** | **Resolves. Abstract present. `pmc: null`** — no PMC copy, **full text NOT retrieved.** *Sci Adv* 2027, doi `10.1126/sciadv.aej2660` |
| **PMID 42533115** | `scripts/pubmed_fetch.py`, live, **2027-01-02**, via a targeted ALKBH5 × alkylator/chemosensitivity query | **Resolves. Abstract read in full.** *Oncogene* 2026, doi `10.1038/s41388-026-03923-5` |
| **PMID 42447266** | same query, live, **2027-01-02** | **Resolves. Abstract read in full.** *Cancer Res* 2026, doi `10.1158/0008-5472.CAN-25-2950` |

**Nothing else was fetched by this sim.** No ClinicalTrials.gov, no DepMap, no Cellosaurus, no UCSC, no
openFDA call was made. Tonight's trial sweep was performed upstream of this lane and is a verified nil;
it was **not re-run here**.

## 4. Outputs

| File | What it is |
|---|---|
| `run_sim63.py` | The script. Free choices, the five-clause adequacy gate and all four kill criteria are declared **in it, before the run** (ADR-0030) |
| `run_log.txt` | Full console transcript of the run |
| `sim63_verdict.json` | Machine-readable gate result, free choices, declared priors, cohort provenance, per-gene values and all four verdicts |
| `RESULTS.md` | Real numbers, all four readings, the confounder that dominates them, and an honest limitations section |
| `entities.txt` | 45 entities named in this sim |
| `grounding.tsv` | `scripts/openmed_ner.py --team mrna-vaccine-lead`, **exit 0, 60 rows — but recorded as WEAK, not clean** (§5) |

## 5. Grounding — exit 0, and still recorded as WEAK

`scripts/openmed_ner.py --team mrna-vaccine-lead --text-file entities.txt --format tsv` returned **exit code
0** and **60 rows**. It is nonetheless recorded as **WEAK**, because **the known reproducible defect
reproduced exactly**: a newline-separated entity list produces **merged spans and mis-typings**. Observed in
this run:

- `round-cell sarcoma\nEwing sarcoma` merged into **one** `DISEASE` span (conf 0.824) — two distinct entities;
- `ifosfamide\ncyclophosphamide\ndoxorubicin\nvincristine\netoposide` merged into **one** `CHEM` span (0.889) — five distinct drugs;
- `ALKBH5\nNLRC5\nMETTL3\nMETTL14\nFTO\nYTHDF1…` merged into **one** `Gene_or_gene_product` span;
- `cancer-associated fibroblast` **truncated to** `cancer-associated` and **mis-typed as `DISEASE`** (0.953).

**No score here was invented and none is treated as validation.** Grounding is **not** fact-checking, **not**
tiering, and cannot tell this lane that a status changed.

## 6. Reproduce

```sh
cd /Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research
/Users/ammararnautovic/code/sarcoma/.venv/bin/python sims/63-alkbh5-epitranscriptomic-barrier/run_sim63.py
```

Deterministic — no sampling, no seed, no network. The adequacy gate re-verifies both checksums, the group
assignment, the three Sim 56/59 anchors **and Sim 46's `NLRC5` anchor** on every run, so a silent data change
cannot pass unnoticed.
