# Sim 37 — data manifest

Night 13, **2026-12-26**. **No new download.** This run re-analyses a file already on disk from
night 11 and computes its checksum again, in this session, from the bytes on disk.

Interpreter: `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (pandas 2.3.3, numpy 2.4.6,
scipy 1.17.1, Python 3.13.18).

| Input | Path | sha256 (computed in THIS session) |
|---|---|---|
| **GSE165729** FPKM table, Bosnakovski et al., *"Suppression of the CIC-DUX4 oncogene through p300/CBP inhibition"* | `sims/34-d1-class-i-transactivator-newprovider/data/GSE165729_Bosnakovski_etal_FPKM_Expression_Values.csv.gz` | `2268256ced4553b9dc100f9f98438971e0da80c337c804ae28846f486f380d33` |

**Why it is read from Sim 34's directory rather than re-downloaded:** this run's entire purpose is to
re-read *the same bytes night 11 read* under different normalisations. Re-downloading would introduce
the possibility that a differently-served object explains a difference, which is the one thing this
run must exclude. The checksum above was recomputed here and **matches the value recorded in
`sims/34-d1-class-i-transactivator-newprovider/MANIFEST.md`** — a second independent recomputation
across two nights.

**Design as deposited:** 11 columns — `Ensembl Gene ID`, `Gene Symbol`, and 9 FPKM columns:
`Control Rep1-3`, `4hr Rep1-3`, `24hr Rep1-3`. **0.3 µM iP300w (a p300/CBP inhibitor) in CIC-DUX4
sarcoma cells**, 3 replicates per time point. 31,621 symbols; **22,091** clear the declared detection
floor (max across all 9 samples ≥ 1.0 FPKM).

## Normalisation declaration (ADR-0027)

The deposit is **FPKM** — a **within-sample relative unit**. There is **no spike-in, no cell count and
no input/control track** in this series. FPKM's own normalisation forces the per-gene
treated/control ratio distribution to centre on 1, which is directly visible in this run: the
median-of-ratios size factor computes to **1.00000** and the whole-transcriptome median log₂ contrast
to **+0.0000**. **What this normalisation fails to control for is exactly the quantity night 11's
caution was about — absolute transcript abundance per cell — and no leg in this run recovers it.**
That is recorded as `K-37-D1`, a declared bound that cannot fire.

## Grounding

`scripts/openmed_ner.py --check` → **exit 0**. `--team v4-lead`, `--team v3-synthetic-lethality` and
`--team v1-lead` run over `entities.txt` (47 `". "`-joined entities) → **exit 0** each, **236 spans**
in the union. **45/47 recognised**; the two misses are *"peptide loading complex"* and
*"p300 CBP inhibitor"*, both multi-word process/compound-class phrases rather than named entities.
No score was invented.
