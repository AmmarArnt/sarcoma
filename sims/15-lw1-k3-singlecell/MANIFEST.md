# Sim 15 — Data MANIFEST

**Access date: 2026-12-20.** Interpreter `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`.
Egress verified at session start (see `sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md` for the full
probe list). Raw downloads cached under this sim's own `data/` (gitignored per `.gitignore:5`).

## Primary dataset — Human Protein Atlas, single-cell-type consensus

| | |
|---|---|
| **Source** | `https://www.proteinatlas.org/download/tsv/rna_single_cell_type.tsv.zip` |
| **Retrieved** | 2026-12-20 |
| **bytes** | 16,426,358 |
| **sha256** | `2fdc5094f0182400e6a611ddf66b1251a4c703e45ae0ef72196fae62452160de` |
| **Contents** | `rna_single_cell_type.tsv` — `Gene`, `Gene name`, `Cell type`, `nCPM` |
| **Scope** | **20,151 genes × 155 cell types**; HPA's consensus aggregation of published single-cell RNA-seq, pseudo-bulked per cell type |
| **Unit** | nCPM (normalized counts per million) |
| **Panel resolved** | **20 / 20** genes requested. No panel gene missing, no failed lookup. |

**Recorded download failure (not worked around):**
`https://www.proteinatlas.org/download/tsv/rna_single_cell_type_tissue.tsv.zip` → **404** (returns an
HTML error page, confirmed with `file`). The tissue-stratified variant of the same table is therefore
**not** part of this run, so the analysis is on **cell type pooled across tissues**, not cell type
within tissue. Consequence: a cell type that is MHC-I-low in one organ and adequate in another is
averaged, which makes this analysis **still somewhat optimistic about specificity** — less so than
GTEx bulk, more so than a per-tissue single-cell analysis would be. Stated here rather than claimed
as full resolution.

## Panel — identical to Sim 12, so the two are comparable

| Axis | Genes |
|---|---|
| Presentation ("radio silence") | HLA-A · HLA-B · HLA-C · B2M · TAP1 · TAP2 *(+ NLRC5 carried, not scored)* |
| Non-classical inhibitory brake | HLA-E |
| NKG2D ligands (the AND-gate's second signal) | MICA · MICB · ULBP1 · ULBP2 · ULBP3 · RAET1E · RAET1G |
| DNAM-1 ligands | PVR · NECTIN2 |
| Proliferation | MKI67 · TOP2A · CCNB1 |

**Scoring rule copied from `sims/12-lw1-watchdog-accumulation/run_lw1.py:k3_specificity`** and not
re-tuned: presentation = geometric mean over the six presentation genes; stress = **max** over the
seven NKG2D ligands (NKG2D binds any one of them); cuts = bottom-quartile presentation, across-cohort
median stress. Changing the rule as well as the data would have made the two nights incomparable,
which is the whole point of the register's independence axes.

## Bulk reference carried over for the comparison

`BULK = {n_sites: 54, n_R1_silence: 14, n_R2_andgate: 1, r2_survivor: "Testis"}` — from
`sims/12-lw1-watchdog-accumulation/RESULTS.md` (GTEx v8, access date 2026-12-19,
sha256 `c53b7a6ad91e9204b45fd940f3423e0c68ceea263263596d65effdbdd6ebce55`). No GTEx file was
re-downloaded in this sim; the four numbers above are the only thing carried.

## Known limitations of this dataset for this question

1. **Dropout.** scRNA-seq under-detects lowly expressed transcripts, so a "presentation-low" call can
   be technical rather than biological. Pseudo-bulking per cell type mitigates but does not remove it.
   The direction of this bias is toward **more** false positives, i.e. it inflates the number this sim
   reports — which matters because the result is a kill.
2. **Transcript, not surface protein.** MHC-I surface presentation is post-transcriptionally
   regulated. Same caveat as Sim 12.
3. **Pooled across tissues** (see the 404 above).
4. **155 cell types is not every cell type.** Absence from the list is not evidence of safety.
5. HPA's consensus aggregates **multiple published studies**; per-study batch effects are not
   modelled here and HPA's own normalisation is taken as given.

## Literature anchors

None is load-bearing: this sim is a measurement on the dataset above. The mechanism anchors for the
AND-gate (NKG2D/MICA, licensing, senescent-cell surveillance) are in
`sims/12-lw1-watchdog-accumulation/MANIFEST.md`, all verified live 2026-12-19 and not re-litigated here.

---
*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing
or treatment recommendation.*
