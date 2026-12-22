# Sim 22 — data manifest

**Access date: 2026-12-22** (night 6). Research simulation only — not medical advice.

## Source

| Source | Version | What was taken | Access |
|---|---|---|---|
| **CZI CELLxGENE Census**, `homo_sapiens` | **pinned to release `2025-11-08`** | `obs` for `is_primary_data == True and disease == 'normal' and suspension_type == 'cell'` → **36,841,000 cells · 753 cell types · 59 tissues**; then a per-cell expression slice of **15 genes** over **36,960 sampled cells** across **616 cell types** | 2026-12-22, `cellxgene_census` 1.18.0, HTTP 200 |

### Version pinning (ADR-0027)

The script passes **`census_version="2025-11-08"`**, never the moving `"stable"` alias. The library
itself warns that `"stable"` currently resolves to this release; **a sim recording `"stable"` would not
be reproducible.** Census schema 2.4.0, dataset schema 7.0.0, total cell count 217,768,036, unique
125,463,259 — read from `census_info/summary` and recorded here as the **served-object fingerprint**.

### No whole-file checksum, and why (ADR-0027)

The Census is a **remote TileDB-SOMA store read over S3**; **no file is downloaded**, so **no sha256 is
computed**. Provenance is the pinned version string plus the summary counts above, which together
identify the served object. **This absence is deliberate and is stated rather than omitted.**

## Selection and sampling

- `unknown` cell types **dropped**; cell types with **< 500 cells dropped** → 616 of 753 retained.
- Up to **`CAP = 60` cells sampled per cell type**, `random_state = SEED = 20261222`, and the resulting
  `soma_joinid`s are **sorted** before the read.
- **Recorded performance failure:** a first attempt used `CAP = 300` (~185,000 cells) with **unsorted**
  ids and **did not return in 85 minutes**. TileDB-SOMA reads by coordinate block, so scattered ids cost
  many random reads. The scoring rule is **identical** between the two attempts; only throughput changed.

## Normalisation

Census serves **raw counts**. Each cell is normalised to **CP10K then log1p**, so cell types sequenced at
different depth are comparable; per-cell-type values are the **mean over sampled cells**.
**Not corrected: batch effects across contributing studies, assays and donors** — Census pools many
laboratories, which is exactly the provider independence this sim was run for, and the price of it.

## Gene panel (15, all resolved)

Presentation: *HLA-A, HLA-B, HLA-C, B2M, TAP1* · Stress: *ULBP1, ULBP2, ULBP3, MICA, MICB, RAET1E* ·
NOT-gates: *HLA-E, CD47* · Proliferation context: *MKI67, TOP2A*.
**No gene had to be excluded for zero dynamic range** (contrast night 5, where *ULBP2* was excluded).

## Local cache (`data/`, gitignored)

| File | Contents |
|---|---|
| `census_celltype_profiles.csv` | 616 cell-type × gene profiles + presentation/stress scores + class + n |
| `sim22_verdict.json` | pre-registered criteria outcomes, sweep, flagged and attacked sets |

## Grounding

`grounding.tsv` — `scripts/openmed_ner.py --team v4-lead` (immune panel), exit 0, 48 spans over 33
entities, period-separated so each gets its own span. **All 33 recognized; none unrecognized.**
Grounding is name recognition, **not** fact-checking or evidence tiering.
