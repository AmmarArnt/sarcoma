# Sim 12 — Data MANIFEST

**Access date: 2026-12-19.** Interpreter `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`.
Egress verified at session start: `eutils.ncbi.nlm.nih.gov`, `clinicaltrials.gov/api/v2`,
`rest.uniprot.org`, `huggingface.co`, `gtexportal.org` → HTTP 200.

## Primary dataset — GTEx v8 median gene expression

| | |
|---|---|
| **Source** | GTEx Portal API v2 — `https://gtexportal.org/api/v2/expression/medianGeneExpression` |
| **Dataset id** | `gtex_v8` (`gtex_v10` returns empty for this endpoint — checked and recorded) |
| **Gene resolution** | `https://gtexportal.org/api/v2/reference/gene` (symbol → GENCODE id, v26) |
| **Retrieved** | 2026-12-19 by `fetch_gtex.py` |
| **Scope** | **20 / 20 genes requested**, **54 tissue sites** each. No failed downloads. |
| **Unit** | TPM (median per tissue site) |
| **Cache** | `data/gtex_v8_lw1_panel.json` (gitignored) |
| **sha256** | `c53b7a6ad91e9204b45fd940f3423e0c68ceea263263596d65effdbdd6ebce55` |

### Panel and GENCODE ids (as returned by the API, not assumed)

| Axis | Genes |
|---|---|
| Presentation ("radio silence") | HLA-A `ENSG00000206503.12` · HLA-B `ENSG00000234745.10` · HLA-C `ENSG00000204525.16` · B2M `ENSG00000166710.17` · TAP1 `ENSG00000168394.10` · TAP2 `ENSG00000204267.13` · NLRC5 `ENSG00000140853.15` |
| Non-classical inhibitory | HLA-E `ENSG00000204592.8` |
| NKG2D ligands (AND-gate candidate) | MICA `ENSG00000204520.12` · MICB `ENSG00000204516.9` · ULBP1 `ENSG00000111981.4` · ULBP2 `ENSG00000131015.4` · ULBP3 `ENSG00000131019.10` · RAET1E `ENSG00000164520.11` · RAET1G `ENSG00000203722.7` |
| DNAM-1 ligands | PVR `ENSG00000073008.14` · NECTIN2 `ENSG00000130202.9` |
| Proliferation | MKI67 `ENSG00000148773.13` · TOP2A `ENSG00000131747.14` · CCNB1 `ENSG00000134057.14` |

**Known limitation of this dataset for this question, stated up front:** GTEx is **bulk tissue**. Medians
average over cell types and include MHC-I-high infiltrating immune cells, so the data **cannot resolve an
MHC-I-low sub-population inside an MHC-I-adequate tissue**. The K3 test is therefore **structurally
optimistic about specificity** and can rule a problem *in* but not *out*. All values are **transcript**
level; MHC-I surface presentation is post-transcriptionally regulated.

## Literature anchors — verified live against NCBI E-utilities, 2026-12-19

| PMID | Source | Role |
|---|---|---|
| **16079848** | Kim S et al., *Nature* 2005 — "Licensing of natural killer cells by host major histocompatibility complex class I molecules" | NK education/licensing is a developmental set-point, **not** a tally |
| **15304389** | Gumá M et al., *Blood* 2004 — "Imprint of human cytomegalovirus infection on the NK cell receptor repertoire" | adaptive NKG2C⁺ NK — memory of **engagement** |
| **21825173** | Lopez-Vergès S et al., *PNAS* 2011 — "Expansion of a unique CD57⁺NKG2Chi natural killer cell subset during acute human cytomegalovirus infection" | same |
| **19136945** | Sun JC et al., *Nature* 2009 — "Adaptive immune features of natural killer cells" | NK recall is of a signal |
| **26320254** | Forslund E et al., *J Immunol* 2015 — microchip single-cell imaging, CD56dimCD57−KIR−NKG2A⁺ NK migration/contact dynamics | **Arm B's real substrate** — synapse-timescale dwell |
| **16116470** | Oppenheim DE et al., *Nat Immunol* 2005 — "Sustained localized expression of ligand for the activating NKG2D receptor impairs natural cytotoxicity…" | sustained ligand **desensitizes** — the biology runs the wrong way |
| **10426993** | Bauer S et al., *Science* 1999 — "Activation of NK cells and T cells by NKG2D, a receptor for stress-inducible MICA" | the AND-gate's second signal |
| **12150888** | Jamieson AM et al., *Immunity* 2002 — "The role of the NKG2D immunoreceptor in immune cell activation and natural killing" | NKG2D biology |
| **26878797** | Sagiv A et al., *Aging* 2016 — "NKG2D ligands mediate immunosurveillance of senescent cells" | stress-ligand surveillance of non-dividing cells — directly relevant to the quiescence worry |

### Verification discipline note

Nine further PMIDs recalled from memory for this topic were checked by `esummary` and **resolved to
unrelated papers** (e.g. 19179465 → a paroxysmal-nocturnal-haemoglobinuria paper, not NK education;
15821737 → intestinal immune homeostasis, not the Oppenheim NKG2D paper). **They were discarded, not
cited.** Every PMID in this sim and in `RESULTS.md` was confirmed by live `esummary` title match.
Several papers I wanted (a quantitative NK "rheostat"/tuning reference; a named synthetic NK encounter-
counter construct) **could not be located** and are reported as gaps rather than approximated.

## Outputs

| File | Contents |
|---|---|
| `k3_tissue_scores.csv` | per-tissue presentation / stress / DNAM-1 / proliferation / HLA-E scores, 54 sites |
| `k3_quadrant_sweep.csv` | normal-tissue false-positive counts for R1/R2/R3 across six stringency cuts |
| `arm_discrimination_grid.csv` | P(fire) for Arm A, Arm B-local, Arm B-target over effector count × encounter rate |
| `confidence_per_arm.csv` | the per-arm calibrated confidences and their bases |
| `entities.txt` · `grounding.tsv` | OpenMed NER (`--team v4-lead`), 33 spans, 2026-12-19, all entities recognized |

Deterministic: `np.random.default_rng(20261219)`, 4,000 simulations per grid cell.

---

*Research simulation only — not medical advice, not a diagnosis.*
