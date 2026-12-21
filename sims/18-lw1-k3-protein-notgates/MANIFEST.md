# Sim 18 — data manifest

**Access date: 2026-12-21.** Raw download cached under `data/` (gitignored).

| File | Source URL | Bytes | sha256 |
|---|---|---|---|
| `normal_ihc_data.tsv.zip` | `https://www.proteinatlas.org/download/tsv/normal_ihc_data.tsv.zip` | 5,617,166 | `d53cc1d677892359489528fd9ac733656a23f19106b0c975bd84b61b56d99846` |

**Human Protein Atlas normal-tissue immunohistochemistry.** Columns: `Gene`, `Gene name`,
`Tissue`, `IHC tissue name`, `Cell type`, `Level`, `Reliability`. `Level` is **ordinal**
(`Not detected` / `Low` / `Medium` / `High`), mapped 0/1/2/3 in the script. Four other level
values exist in the release (`Ascending`, `Descending`, `Not representative`, `N/A`, 290 rows
total across the whole file) and are **dropped, not coerced to a number**.

## Why this file and not the ones night 4 wanted

| Wanted (register, night-4 §"third independent night") | Status 2026-12-21 |
|---|---|
| HPA single-cell **per-tissue** table | **404, serves HTML** — re-confirmed this run, same failure night 4 recorded. The cached `rna_single_cell_type_tissue.tsv.zip` in `sims/15-.../data/` is **not a valid zip** (it is that HTML error page); verified, not assumed. |
| CZI **CELLxGENE Census** | API answered **HTTP 200** this run (it read-timed-out earlier in the same session), but `cellxgene-census` is **not installed** in this venv and the H5AD route was not attempted. **Still open as a future data axis.** |
| **Protein-level** MHC-I | **obtained** — this file. |

## Panel coverage — checked against the release, not assumed

| Marker | In IHC release? | Reliability | Fraction of annotations positive |
|---|---|---|---|
| *HLA-B* | yes | Enhanced | 0.577 |
| *B2M* | yes | Enhanced | 0.867 |
| *TAP1* | yes | Approved | 0.986 |
| *TAP2* | yes | Approved | 0.507 |
| *HLA-E* | yes | Enhanced | 0.571 |
| *CD47* | yes | Approved | 0.505 |
| *ULBP1* | yes | Enhanced | 0.104 |
| *ULBP3* | yes | Approved | 0.256 |
| *ULBP2* | yes | Approved | **0.000 — EXCLUDED, zero dynamic range** |
| *HLA-A*, *HLA-C*, *NLRC5*, *MICA*, *MICB*, *RAET1E*, *RAET1G* | **ABSENT** | — | — |

The absences are a real narrowing of the panel relative to Sims 12 and 15 and are carried into
`RESULTS.md` §5 as a limitation, not glossed. *ULBP2*'s exclusion applies the same discipline that
reclassified Sim 14's cyclophosphamide result: **an assay with no dynamic range is uninformative,
not negative.**

## Derived outputs

| File | Contents |
|---|---|
| `results.json` | every number, with the method-control and kill-criterion verdicts and the full sweep |
| `protein_presentation_panel.csv` | the 50 (tissue, cell type) pairs with all four presentation markers annotated |

Research simulation / hypothesis generation only. Not medical advice, not a diagnosis.

## Grounding (OpenMed NER, `--team v4-lead`, run 2026-12-21)

`grounding.tsv`, 61 spans over 46 entities. **Four entities returned no span:**
`missing-self recognition`, `MHC class I`, `immunohistochemistry`, `immune privilege` — process,
method and concept terms outside the v4 model set's label vocabulary. Recorded honestly; **no score was
invented for them**. (`MHC class I` *is* recognised by the `v3-synthetic-lethality` team used in Sim 17,
so the miss is a team/label-set artefact rather than an unrecognised term — worth knowing before
re-running grounding with a different `--team`.) Entities were period-separated, per the night-1 gotcha
about merged spans.
