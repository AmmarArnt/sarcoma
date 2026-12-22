# Sim 21 — data manifest

**Access date: 2026-12-22** (night 6). Research simulation only — not medical advice.

## Sources

| Source | Accession | What was taken | Access |
|---|---|---|---|
| NCBI GEO | **GSE202852** | EndoC-betaH1 human pancreatic beta-cells, siNLRC5 vs siCT, +/- IFNalpha, 8h/24h, 6 experiments. 19,900 protein-coding genes x 48 perturbation columns; **24 matched siNLRC5/siCT pairs** (12 IFN, 12 untreated). | 2026-12-22, HTTP 200 |
| NCBI GEO | **GSE22064** | Jurkat T cells expressing GFP / GFP-NLRC5-WT / Walker A / Walker B / Walker AB (GPL6244 Gene ST). **n = 2 active vs 3 inactive, no within-group replicates.** | 2026-12-22, via GEOparse |
| DepMap 24Q4 | `OmicsExpressionProteinCodingGenesTPMLogp1.csv`, `Model.csv` | **1,673 cell lines** x 29 genes after dropna; 27-line round-cell subset by `OncotreeSubtype` substring `Ewing\|Desmoplastic\|Round Cell\|CIC` | **re-used from `sims/14-ezh2-slfn11-chromatin-axis/data/`** (downloaded 2026-12-20; sha256 reproduced Sim 02's manifest exactly — see Sim 14 MANIFEST) |

### Local cache (`data/`, gitignored)

| File | Bytes | sha256 |
|---|---|---|
| `GSE202852_processed_data.tsv.gz` | 6,226,765 | `096e90c3fbdeb941ec11b13ffd2dd46dc672ef58347c4825d18868ca5d1bda0a` |
| `GSE22064_family.soft.gz` + parsed tables | — | fetched by GEOparse 2026-12-22 |
| `sim21_verdict.json` | — | derived, Part A |
| `sim21_parts_bcd.json` | — | derived, Parts B/C/D |

DepMap files are **not** re-downloaded or re-hashed here; they are read in place from Sim 14's cache.
Their provenance is Sim 14's manifest, not this one.

## Search record (ADR-0026) — why no sarcoma dataset is used

GEO DataSets (`gds`) via NCBI E-utilities, 2026-12-22:

1. `(NLRC5[All Fields]) AND (knockdown OR knockout OR siRNA OR shRNA OR CRISPR) AND "Homo sapiens"[Organism] AND (gse[Entry Type])` -> **4 series**
2. `(NLRC5[All Fields]) AND "Homo sapiens"[Organism] AND gse[Entry Type]` -> **15 series**

**None of the 15 is a sarcoma of any kind.** Phrased as a claim about the search:
***not found in GEO DataSets; SRA, ArrayExpress, ENCODE perturbation and Expression Atlas NOT
searched.*** The next unsearched source would be ArrayExpress/BioStudies.

## Interferon covariate

Part D's partial correlation controls for the mean of **IFIT1, IFIT3, MX1, OAS1, ISG15, STAT1, STAT2,
IRF9, IRF1, OASL** (all 10 resolved in the DepMap matrix), via Spearman on rank residuals.

## Recorded bugs, both fixed and both disclosed in RESULTS.md

1. **Part C group assignment** tested `"gfp"` before `"wt"`; since every construct is GFP-tagged this
   misassigned `gfp-nlrc5-wt` to *inactive* (1 vs 4 instead of 2 vs 3).
2. **Part C value scale**: GEO `VALUE` on GPL6244 here is **linear intensity, not log2**. The first pass
   assumed log2 and produced `HLA-B +4704 log2`. Scale is now detected at runtime and logged.

## Grounding

`grounding.tsv` — `scripts/openmed_ner.py --team v3-synthetic-lethality`, exit 0, 106 spans over 40
entities, period-separated. **Not recognized: `antigen presentation`** (process term outside the label
sets), recorded rather than scored. Grounding is name recognition, **not** fact-checking.
