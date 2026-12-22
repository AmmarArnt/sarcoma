# ADR-0027 — Remote-range data access, and how provenance is recorded when a file is never downloaded

**Date:** 2026-12-22 (night 6)
**Status:** Accepted
**Supersedes:** nothing. **Amends:** CLAUDE.md §4 ("Conventions for a new sim") and §5b's tooling note.
**Related:** ADR-0024 (research-assist model layer), ADR-0026 (stall provenance), ADR-0009
(findings-ranking maintenance), ADR-0021 (branch-order discipline).

---

## Context

Three successive nights logged the same block. `L-V34-HLAB` was `CORROBORATED` on two nights that
changed the assay, the laboratory and the peak caller but **never the cell line** — both were A673 —
and the register named the reason as **tooling, not data**:

> "`GSE176400` holds 18 Ewing cell lines with histone marks but deposits **bigWig only**, and no
> `pyBigWig`/`deeptools` is installed. **Installing a bigWig reader is the single highest-value action
> available to this lane.**" — `leads-register.md`, night 5

A second row, `L-W1-K3`, carried a disclosed **source correlation** — nights 4 and 5 both drew on the
Human Protein Atlas — with the remedy likewise blocked on tooling: `cellxgene-census` was not installed.

Both were installed on night 6 (`pyBigWig` 0.3.30, `cellxgene-census` 1.18.0). Using them surfaced a
**convention problem the existing rules do not cover.**

### The problem

CLAUDE.md §4 requires, for every new sim:

> "**Real data only.** Cache raw downloads under the sim's own `data/` (gitignored) and write a
> `MANIFEST.md` with source URLs, accession IDs, access date, and **sha256**."

That rule assumes the file is downloaded. **bigWig is designed not to be.** `pyBigWig` opens a remote
bigWig over HTTPS and satisfies each query with **HTTP range requests** against the file's internal
R-tree index. Sim 20 read 54 bigWig files across two series and **transferred a few megabytes**; the
GSE176400 archive alone is **38,163,548,160 bytes**. Downloading it to compute a checksum would mean
moving 38 GB to produce a number, and the same applies to the CZI Census (217.7 M cells, TileDB-SOMA
over S3).

So a sim can now be **fully real-data, fully reproducible, and unable to produce the artifact the
convention asks for.** Worse, the tempting shortcut — writing a sha256 of a partially-fetched file, or
copying one from the series landing page — would be **a provenance claim the sim did not earn**, which
is precisely the failure class golden rule 1 exists to prevent.

---

## Decision

### 1. Remote-range access is a first-class data-access mode, and sims may use it

Reading a remote bigWig / TileDB-SOMA store by range request **counts as real data** under §4. It is not
a lesser mode. Prefer it when the alternative is downloading tens of gigabytes to query a handful of
loci.

### 2. When a file is never fully downloaded, the manifest records a **served-object fingerprint**, not a sha256 — and says which it is

The `MANIFEST.md` must carry, per remote object:

- the **exact per-sample URL** actually requested;
- the **container's own header as read from the remote object** — for bigWig: `version`, `nBasesCovered`,
  `sumData`, `minVal`, `maxVal`; for a SOMA store: the **census build date / version string** and the
  schema version;
- the **access date**;
- an explicit sentence stating **that no whole-file checksum was computed and why**.

**A manifest that silently omits sha256 is non-compliant. A manifest that explains its absence is
compliant.** The header quintuple is a fingerprint of the file as served: two different files will not
agree on `nBasesCovered` **and** `sumData` **and** `maxVal`.

### 3. Pinned versions are mandatory for versioned remote stores

Any resource that serves a moving `"stable"` or `"latest"` alias **must be pinned to the resolved
version in both the script and the manifest**. Sim 22 pins `census_version="2025-11-08"`, not `"stable"`.
A sim that records `"stable"` is not reproducible and does not satisfy §4.

### 4. Derived per-locus values are committed; raw ranges are not

The per-locus matrix a remote read produces (e.g. `sim20_raw_results.json`, including every header) is
the reproducible artifact and lives in the sim's gitignored `data/` with the numbers quoted in
`RESULTS.md`. **No attempt is made to cache the raw byte ranges.**

### 5. Normalisation must be declared when no input/control track exists

bigWig series frequently ship without input/IgG. Where that is so, the manifest states the
normalisation used (Sim 20: each locus mean divided by **that file's own** genome-wide mean, from the
header) **and names what it does not control for** — ChIP efficiency and copy number. A fold-enrichment
without a declared denominator is not reportable.

### 6. Dependency changes that alter the shared environment are recorded in the night's handoff

`cellxgene-census` pulled a **downgrade of pandas 3.0.3 → 2.3.3** plus ~50 transitive packages into the
shared venv. The existing toolchain was re-verified immediately afterwards —
`scripts/openmed_ner.py --check` exit 0 (all nine model weights cached),
`scripts/research_models.py check` exit 0, `GEOparse`, `numpy` 2.4.6, `scipy` 1.17.1 all import — and
that verification is recorded. **Installing into the shared venv obliges the installing night to
re-run the `--check` entry points and report the result.** A silent downgrade that breaks grounding two
nights later is a worse outcome than the blocked lane it was meant to fix.

---

## Consequences

**Positive.**
- Five Ewing chromatin series (`GSE176400`, `GSE61953`, `GSE61944`, `GSE176339`, `GSE267223`) are
  readable. The first use moved `L-V34-HLAB` from one cell line to eighteen on the same night.
- CZI CELLxGENE Census is reachable, which is the only move that breaks `L-W1-K3`'s HPA provider
  correlation.
- `GSE248040` went from "unmined resource" to **a verified absence** (no H3K27me3 track in any of its
  45 files) — exactly the ADR-0026 discipline, applied to a tool-blocked lane.

**Negative / accepted costs.**
- A served-object fingerprint is **weaker than a sha256**. A server could in principle re-serve different
  bytes under the same URL with a coincidentally matching header. Accepted: the alternative is either
  no data or a fabricated checksum.
- Remote reads are **slow and network-dependent**, and a failed read mid-sim leaves a partial matrix.
  Sims must therefore report per-file open/read failures explicitly rather than dropping them
  (Sim 20 prints `OPEN FAILED` per file and counts loci per file).
- The shared venv is now heavier and `pandas` is pinned lower than it was.

**Neutral.**
- This is **tooling, not a fifth vector** (golden rule 8), and a header fingerprint is **not** an evidence
  tier, a citation or a verification. It records *which bytes were read*, nothing about whether the
  claim built on them is true.

---

## Compliance note for future sims

A sim using remote-range access is compliant when its `MANIFEST.md` answers all five:

1. Which exact URLs were requested?
2. What header/version did each remote object return?
3. Was any whole file downloaded — and if not, **is that stated**?
4. Is every versioned store **pinned to a resolved version**, not an alias?
5. What is the normalisation, and what does it fail to control for?

*Research simulation only — not medical advice, not a diagnosis.*

---

## Alternatives considered

| Alternative | Why not chosen |
|---|---|
| **Download the archives and keep the sha256 rule unchanged** | 38 GB for GSE176400 alone, to read ~22 loci; four further Ewing chromatin series carry the same cost, and the Census is larger still. The rule would be satisfied and the lane would stay blocked in practice. |
| **Install `deeptools` instead of `pyBigWig`** | `deeptools` is a CLI over the same `pyBigWig` bindings and adds a heavier dependency tree for functionality this lane does not need (it computes matrices and plots; the sims need per-interval means). `pyBigWig` is the smaller change to the shared venv — which, given the `pandas` downgrade that arrived with `cellxgene-census`, was the right instinct. |
| **Record the sha256 published on the GEO landing page** | **Rejected as a fabricated provenance claim.** It would assert that this session verified bytes it never received. Exactly the failure class golden rule 1 names. |
| **Compute a sha256 over the fetched byte ranges only** | Not reproducible: the ranges fetched depend on the query, the R-tree layout and the HTTP client's read-ahead, so the same analysis would produce different digests on different runs. Worse than useless — it would look authoritative and not be. |
| **Keep remote reads out of the sims and report the lane as permanently blocked** | The register had already recorded the block for three consecutive nights. Treating a solvable tooling gap as a data absence is the error ADR-0026 was written to prevent, one layer up. |
| **A separate "remote data" sim category with its own conventions** | Over-engineering. The existing §4 conventions hold; only the provenance artifact changes, so an amendment is the proportionate response. |

*Research simulation only — not medical advice, not a diagnosis.*
