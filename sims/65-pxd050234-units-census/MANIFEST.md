# MANIFEST — Sim 65, independent-units census of PRIDE `PXD050234`

**Night 23, 2027-01-02. Orchestrator, main thread.** `K1`'s fourth-night item, and
`L-V4-EWS-PROTEOME-HLA-PROGNOSIS`'s named-but-unopened resource. **V4 is not a lane for the third night
running and this is V4's axis.**

## The resource

| | |
|---|---|
| Accession | **`PXD050234`** (ProteomeXchange / PRIDE) |
| Title | *Proteomic landscapes of Ewing sarcoma unravel immunological regulation of tumor progression* |
| Submitted | **2024-02-29** · Public since **2025-12-30** (read live from the PRIDE API, 2027-01-02) |
| Submission type | **`PARTIAL`** |
| Organism | *Homo sapiens* (NEWT:9606) |
| Instrument | Orbitrap Exploris 480 (MS:1003028) · **DIA** |
| Search software | **DIA-NN** (MS:1003253) |
| Keywords as submitted | Ms-based proteomics · Neutrophils · Therapy · **Ewing sarcoma** · Pediatric cancers · Ferroptosis · Immune |

## What was downloaded — one file, 255,582 bytes

| Field | Value |
|---|---|
| File | `PXD050234_community_annotated.sdrf.tsv` |
| URL | `https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/12/PXD050234/PXD050234_community_annotated.sdrf.tsv` |
| Access date | **2027-01-02** |
| Bytes on disk | **255,582** |
| `Content-Length` from a **separate HEAD** request | **255,582** — the two agree, which is `K-65-G0` |
| **sha256** (recomputed from the bytes on disk) | `86e6a0ae38620f0c5ff76200ab14b838e43ba4c1af5dc4392fc7f331f6970dbd` |

⚠ **The file is gitignored by repository convention** (`sims/.gitignore` → `data/`). The sha256 above is what
lets anyone re-fetch and verify it.

## ⚠⚠ What was NOT downloaded, and it is half the result

| File | Size | Status |
|---|---|---|
| **`search_output.7z`** — the processed DIA-NN search output | **3,220,172,683 bytes ≈ 3.22 GB**, last modified Wed 31 Dec 2025 06:11:24 GMT (from a HEAD request) | ⚠⚠ **IDENTIFIED, NOT DOWNLOADED.** 3.22 GB in a 7z archive |
| `samples_runs_stages.xlsx` | 16,695 bytes | Identified, not downloaded |
| 332 `.raw` instrument files | not summed | Identified, not downloaded — not useful without reprocessing |

**The handoff has called this item *"concrete and cheap"* for FOUR NIGHTS. It is concrete. It is not cheap,
and that mis-scoping is a better explanation of why four nights passed than any lane's budget.**

## ⚠ The fetch record, including two failures — reported, never rendered as a nil (ADR-0026)

| Attempt | Endpoint | Result |
|---|---|---|
| 1 | PRIDE v2 `projects/PXD050234` | ✅ **HTTP 200, 6,901 B** — project metadata, the table above |
| 2 | PRIDE v2 `files/byProject?accession=…&filter=…` | ⚠ **HTTP 200 with ZERO BYTES** |
| 3 | PRIDE v2 `files/byProject?accession=…` (no filter) | ⚠⚠ **HTTP 200 with ZERO BYTES again — so it is the endpoint, not the filter** |
| 4 | PRIDE **v3** `projects/PXD050234/files?pageSize=100` | ✅ **HTTP 200, 114,959 B** — 99 RAW + 1 OTHER on page 1 |
| 5 | `https://ftp.pride.ebi.ac.uk/.../PXD050234/` directory listing | ✅ **HTTP 200, 86,071 B** — this is where the three non-RAW files were found; **the v3 API's first page does not show them** |
| 6–8 | HEAD + GET on the SDRF | ⚠ **Two transient failures first** — `curl (7) Failed to connect … port 443` and `curl (52) Empty reply from server` — then ✅ **HTTP 200, 255,582 B** on the third attempt with `--retry-all-errors` |

⚠⚠ **Two HTTP 200s carrying zero bytes is exactly the confounder `K-65-G0` was written for, and it was live
in this very session.** Night 22 recorded a 200 carrying 51,713 B of catalogue default and a 200 carrying a
JavaScript shell. **A 200 is not an answer.** ⭐ **And the routing lesson for the next agent: the processed
files are NOT on the v3 API's first page and ARE in the plain directory listing — so a "no processed results"
conclusion from the API alone would have been wrong.**

## Cohort identity (ADR-0029 / 0032 / 0033)

- ⚠⚠ **It is an EWING cohort.** Anything derived from it is an **Ewing / P1 proxy** and **never** a
  CIC-branch number. The index phenotype is **driver-unresolved**, so this is a transfer class, not a match.
- ⚠⚠ **The labelling resource matters and this is the finding: the COMMUNITY-ANNOTATED SDRF carries
  `characteristics[disease] = "not available"` on all 332 rows.** The disease is named in the **project
  title and keywords**, which are a different artifact from the annotation layer.
- **Independent units are reported at three levels and must be quoted together: 332 runs / 179 collapsed
  samples / 74 inferred donor prefixes.** ⚠ **The donor level is an INFERENCE from file-name structure and
  is `[VERIFY]` — the SDRF carries no patient, donor, subject or individual column at all.**

## Outputs

`run_sim65.py` (all choices and all four criteria declared in its docstring, before the code) ·
`run_log.txt` (gate first) · `sim65_verdict.json` · `RESULTS.md` · `entities.txt` · `grounding.tsv`.

## Scope

**Provenance, not a biological claim in any vector** (golden rule 8). ⚠⚠ **NO PROTEIN ABUNDANCE IS READ
ANYWHERE IN THIS SIM**, and the `HLA-A/B/C` · `B2M` · `TAP1` · `PSMB8/9` · `NLRC5` · `PRAME` coverage
question `K1` actually asks **remains a COVERAGE GAP, not a null.**
