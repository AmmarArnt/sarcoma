# Sim 34 — Data Manifest

**Sim:** 34 — `34-d1-class-i-transactivator-newprovider`
**Night:** 11 (2026-12-25)
**Question:** does *removing CIC-DUX4 activity* release the MHC-I module, and does *NLRC5* lead it?
**Lead under test:** `L-D1-MHCI-chromatin` — third night, **different provider**.

All three series are **new to this repository**. None is GSE248040 / GSE248117, the series nights 6
and 9 both used. This is what moves the provider axis tonight; see `RESULTS.md` §1.

---

## 1. Downloaded files

Downloaded 2026-12-25 to `sims/34-d1-class-i-transactivator-newprovider/data/` (gitignored).
**All four sha256 values were computed in this session** with `shasum -a 256` over the bytes actually
received — none is copied from a landing page (ADR-0027).

| File | Bytes | sha256 (computed 2026-12-25) |
|---|---|---|
| `GSE165729_Bosnakovski_etal_FPKM_Expression_Values.csv.gz` | 1,949,184 | `2268256ced4553b9dc100f9f98438971e0da80c337c804ae28846f486f380d33` |
| `GSE291596_RAW.tar` | 54,620,160 | `1ae618c99b0da290547ced3ba96f0d3c5814b545d246a2e733d35002c6fc8223` |
| `GSE279467_gene_counts.txt.gz` | 400,820 | `105ed13569c291fb1b72e9b3bf7ed81050e7d1f12df738877304fafc84c2d4a3` |
| `GSE279467_log2cpm.txt.gz` | 426,148 | `ffd0701ff41e5108b034ad6e3079445e82bdd2ccc63c02d0f9f00d1f4becda82` |

`GSE279467_log2cpm.txt.gz` was downloaded and verified to be a symbol-indexed log2-CPM matrix but is
**not read by `run_sim34.py`** — the sim recomputes CPM from the raw counts so that the normalisation
is the script's own declared choice rather than the submitter's. It is listed because it was fetched.

`GSE291596_RAW.tar` was extracted to `data/gse291596/`, giving 12 per-sample featureCounts files
`GSM8838196_RNA-C1.counts.txt.gz` … `GSM8838207_RNA-C12.counts.txt.gz`. Each has the header
`Geneid  Chr  Start  End  Strand  Length  RNA-C<n>`; only the Ensembl `Geneid` column and the single
count column are read.

## 2. Sources

| Arm | Accession | URL | What it is |
|---|---|---|---|
| A (causal) | **GSE165729** | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE165nnn/GSE165729/suppl/` | 0.3 µM **iP300w** (p300/CBP bromodomain inhibitor) in a CIC-DUX4 sarcoma model; 3 untreated / 3 at 4 h / 3 at 24 h; submitter FPKM with gene symbols |
| B (specificity + baseline) | **GSE291596** | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE291nnn/GSE291596/suppl/` | **tagtociclib 200 nM** (CDK2/CDK9) vs DMSO in **CIC01** and **CIC02**, 3+3 per line; per-sample featureCounts |
| C (specificity) | **GSE279467** | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE279nnn/GSE279467/suppl/` | **siPOLE** vs non-targeting siRNA in **NCC-CDS1-X1-C1** (CIC::DUX4+ patient-derived), 2+2; gene counts |

## 3. Group assignment — derived from each series' own metadata, fetched live 2026-12-25

No group label was guessed. Each series matrix was read over HTTP from
`https://ftp.ncbi.nlm.nih.gov/geo/series/<prefix>/<acc>/matrix/<acc>_series_matrix.txt.gz` and the
relevant lines quoted into the script.

- **GSE291596** `!Sample_title` → `CIC01-DMSO R1..R3`, `CIC01-Tagtociclib 200nM R1..R3`,
  `CIC02-DMSO R1..R3`, `CIC02-Tagtociclib 200nM R1..R3`. The sample→(line, treatment) map is
  hardcoded in `run_sim34.py`'s `titles` dict with a comment recording that provenance.
- **GSE165729** `!Sample_title` → `Untreated cells rep1-3`, `cells treated for 4 hrs with iP300w
  rep1-3`, `cells treated for 24 hrs with iP300w rep1-3`; characteristics `treatment: 0.3 uM iP300w`.
  The supplementary CSV's own column names (`Control Rep1 FPKM` … `24hr Rep3 FPKM`) agree.
  **Recorded ambiguity, not resolved:** `!Sample_source_name` labels the nine samples
  `NCC-CDS-X1`…`NCC-CDS-X9`, which reads as nine distinct lines, while `!Sample_title` reads as three
  conditions × three replicates of one experiment. The sim follows the titles and the CSV column
  names. If the source-name reading is the correct one, arm A is a 3-vs-3 comparison of *different
  lines*, not of replicates, and every arm-A p-value is uninterpretable. This is stated again in
  `RESULTS.md` §9.
- **GSE279467** `!Sample_title` → `NCC_CDS1_X1_C1, control/siPOLE, rep1/rep2`; characteristics
  `cell type: CIC::DUX4+ patient derived`. The counts matrix' columns
  (`X1_control_1`, `X1_control_2`, `X1_siPOLE_1`, `X1_siPOLE_2`) agree.

## 4. Identifier resolution (no checksum — not a dataset)

The 37-symbol panel was resolved to Ensembl gene IDs live via
`POST https://rest.ensembl.org/lookup/symbol/homo_sapiens` on 2026-12-25 — **37/37 resolved**. This is
an identifier lookup, not a data source: **no checksum is given because no file was downloaded**
(ADR-0027). No accession is hardcoded in the script; a failure of this call aborts the arms that need
Ensembl IDs rather than falling back to a stored map.

## 5. Normalisation and what it does not control for

- **Arms B and C:** CPM computed by the script from raw counts
  (`1e6 × count / library total`). Library totals are printed in `run_log.txt` and stored in
  `sim34_verdict.json`.
- **Arm A:** the submitter's **FPKM** is used as given; the script does not renormalise.
- **What this fails to control for:** both CPM and FPKM are *within-sample compositional* units. A
  genuine global transcriptional shutdown cannot appear as a global decrease in either unit. In arm A
  four of five housekeeping genes fall by more than 1 log₂ (median −1.301), which under a compositional
  unit means **something else is taking up library share**, so arm A's class-I reading is a *relative
  share* result, not a demonstrated absolute increase. Spike-in-normalised or
  cell-number-normalised data would be needed to separate the two. This is the single largest
  limitation of this sim and is carried into `RESULTS.md` §2 and the register row.
- No input/control track applies (these are RNA-seq expression matrices, not ChIP).

## 6. Statistical floors

Two-sided exact Mann-Whitney attainable p floors at these group sizes:
**arm A 3 vs 3 → 0.1** · **arm B 6 vs 6 → 0.0022** · **arm C 2 vs 2 → 0.333**.
So **no arm-A or arm-C result can reach p < 0.05 regardless of effect size**. Arms A and C are read
as direction and magnitude only; `run_sim34.py` prints the raw p anyway and the criteria never
reference a significance threshold (the Sim 32 ADD-1 lesson, carried forward).

## 7. Grounding

`python scripts/openmed_ner.py --check` → **exit 0** (weights cached, Hub reachable) earlier this
session. Grounding run for this sim with `--team v3-synthetic-lethality` over `entities.txt` → **exit 0**,
58 spans in `grounding.tsv`. Grounding confirms the names are recognised biomedical terms; it is **not**
fact-checking and **not** evidence tiering.

Misses worth recording:
- `oncology_detection_superclinical` again labels the span **`ETV4 ETV5` as `Organism`** (0.923) and
  splits a stray `6` out of `DUSP6` as `Organism` — the identical miss Sim 32 recorded. Both are
  correctly typed as `GENE/PROTEIN` by `genome_detection_bioclinical` in the same run.
- **`iP300w`** types as `Simple_chemical` (0.934) in the oncology model and as `GENE/PROTEIN` (0.950)
  in the genome model — the latter is wrong; it is a tool compound, not a gene product.
- **`Tagtociclib`** is recognised as a `Simple_chemical` (0.964), which is the one entity here that is
  new enough to have been a fabrication risk. Recognition is **not** verification of its status; it is
  used in this sim only as the named perturbation of GSE291596, with no claim about its development
  stage.

## 8. Reproduction

```
.venv/bin/python sims/34-d1-class-i-transactivator-newprovider/run_sim34.py
```

Free choices are declared in the script docstring *before* the computation, per ADR-0030: the
estimator (per-group **mean** on the linear scale; contrast `log2((mean_treated+1)/(mean_control+1))`
with the **pseudocount declared as +1**; module summary = **median** over member genes), every
threshold with its calibration anchor (and `CONTROL_BAR = 0.80` declared explicitly as an
**uncalibrated judgement call**), and the detection floor (max across all samples < 1.0 CPM/FPKM →
excluded from the module median and reported as excluded).
