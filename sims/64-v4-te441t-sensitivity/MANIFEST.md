# MANIFEST — Sim 64, V4's with-and-without-`TE441T` sensitivity pass

**Night 23, 2027-01-02. Run by the orchestrator in the main thread.** V4 is not a lane tonight and this is
night 22 §9 **priority 1** — *"the cheapest open item in the repository"*.

## ⚠ NOTHING WAS FETCHED

**Every input is a file already committed to this repository.** No network call was made, no dataset was
downloaded, no accession was queried. **This is arithmetic on two committed CSVs plus the two verdict JSONs
that record their line ordering** — exactly what night 22 said it would be.

Consequently there is **no access date, no source URL and no served-object fingerprint** in this manifest:
ADR-0027 governs *remote range reads*, and nothing here is one. What there is instead is a **sha256 of every
input, recomputed from the bytes on disk in this run**.

| Input | Repo path | sha256 (recomputed this run) | Bytes |
|---|---|---|---|
| Sim 43 per-gene table | `sims/43-surfaceome-branch-split/sim43_per_gene.csv` | `817e06f5275f1852…` | 6,842 |
| Sim 43 verdict | `sims/43-surfaceome-branch-split/sim43_verdict.json` | `c80661f4d1e6f25a…` | 6,076 |
| Sim 46 per-gene table | `sims/46-b7-family-branch-split/sim46_per_gene.csv` | `265676d8eb29c17e…` | 7,680 |
| Sim 46 verdict | `sims/46-b7-family-branch-split/sim46_verdict.json` | `a2f2b6c941fb2e60…` | 38,561 |

Full 64-character digests are in `sim64_verdict.json` → `inputs`.

## Provenance of the underlying measurements (NOT re-derived here)

Both per-gene tables were computed from **DepMap 24Q4** `OmicsExpressionProteinCodingGenesTPMLogp1.csv` and
`Model.csv` by **Sim 43** and **Sim 46**, both on **night 18**, by **different agents running different
scripts**. Sim 64 reads their outputs and never re-reads the DepMap matrix — which is why
**`K-64-G0` clause (d) exists**: `NLRC5` appears in both tables and its values must agree, which is an
independent cross-file anchor rather than a self-check.

⚠ **Sim 43's `data/` directory is not committed** (the DepMap matrix is large and gitignored), so its raw
matrix could not be re-read even if this run had wanted to. **That is a limitation of this pass and it is
stated rather than hidden: Sim 64 verifies each table against ITSELF and against the OTHER table, never
against the original matrix.** Sim 58 (night 22) did verify Sim 14's figures against the bytes of the matrix
itself and found 82/82 exact, which is the stronger form of the same check on a different panel set.

## Cohort identity, named rather than assumed

- **Labelling resource (ADR-0032):** DepMap 24Q4 `Model.csv`, field `OncotreeSubtype`, value
  `CIC-DUX4 Sarcoma`. ⚠⚠ **Cellosaurus (NCIt C3359) and Cell Model Passports both label `ACH-000772` /
  RRID `CVCL_1754` Rhabdomyosarcoma. The conflict is UNRESOLVED; label-error confidence is 0.35 and nothing
  in this run moves it. This manifest does not state that `TE441T` is a CIC-DUX4 line and does not state
  that it is not.**
- **Assay (ADR-0031):** expression only — `OmicsExpressionProteinCodingGenesTPMLogp1`, i.e. already
  log2(TPM+1). ⚠ **No CRISPR number appears anywhere in this sim, and none could: the CIC branch has
  `n = 0` in the DepMap CRISPR matrix.**
- **Independent units (ADR-0033):** **3 lines / 2 patients.** `ACH-000772` = `PT-nDp3Xt`; `ACH-002795` and
  `ACH-002796` are **both** `PT-5JIQX7`. **So `TE441T` is the branch's entire second patient**, which is the
  reason this pass is worth running at all.
- **Line order** was read from each sim's **own verdict JSON** (`K-43-A0.cic_lines` =
  `['TE441T','NCCCDS1X1C1','NCCCDS1X3C1']`; `gates.ii_groups.depmap_cic_lines` =
  `['ACH-000772','ACH-002795','ACH-002796']`) and **not guessed from column position** — clause (c) of the
  adequacy gate exists for exactly that reason.
- **The Ewing comparator is 24 lines in the expression matrix** (ADR-0029: the DepMap round-cell set is
  24 Ewing + 3 CIC-DUX4 **pooled**; here it is **split**, and the three CIC values are given individually in
  every row of `sim64_per_gene.csv`).

## Outputs

| File | What it is |
|---|---|
| `run_sim64.py` | The script. **Every free choice and all four criteria are declared in its docstring, before the code** (ADR-0030, ADR-0040) |
| `run_log.txt` | The full run log, gate first (ADR-0034) |
| `sim64_verdict.json` | Criteria, verdicts, per-row table, declared choices, input digests |
| `sim64_per_gene.csv` | 62 rows (46 distinct genes; 16 appear in both source files and are scored once per file, deliberately) |
| `RESULTS.md` | Real numbers and honest limitations |
| `entities.txt` / `grounding.tsv` | Grounding, per `CLAUDE.md` §5 |

## Scope

**Provenance, not statistics, and not a biological claim in any vector** (golden rule 8). The line is **not
dropped**, nothing is retracted, and **V4's primary-tumour tissue figures contain no cell line at all and are
therefore label-independent by construction** — a structural fact, reported as one and not as reassurance.
