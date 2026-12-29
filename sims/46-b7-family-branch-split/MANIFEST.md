# Sim 46 — Data Manifest

**Access date / run date:** 2026-12-29 (night 18) · **Era B** · V4 Immune Watchdog lane.
All checksums were **computed in this session from the bytes on disk** (ADR-0027). **No checksum was
copied from any landing page.** No new download was performed: every input was already cached in this
repository, and that is stated deliberately — `L-METHOD-CACHED-RESOURCE-BLINDSPOT` (night 17) recorded
that this lane re-searches for resources it already holds. **The cached-file inventory was enumerated
before any search was considered.**

---

## 1. Inputs — all read from existing repository caches

| File | Source | Accession / file ID | Bytes | sha256 (computed this session) | Cached since |
|---|---|---|---|---|---|
| `GSE60740_series_matrix.txt.gz` | NCBI GEO | **GSE60740** (31 human samples) | 3,292,549 | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` | 2026-12-21 (`sims/19-*/data/`), re-cached 2026-12-28 (`sims/44-*/data/`) |
| `GPL17811_table.txt` | NCBI GEO | platform **GPL17811** | 1,014,879 | `b68b1518cb2e3f13753a9adf3990ff222d6cee014c00203f217d32ab7c257191` | 2026-12-21 / 2026-12-28 |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap 24Q4 Public, figshare | article `27993248`, file `51065489` | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` | 2026-12-20 (`sims/14-*/data/`) |
| `Model.csv` | DepMap 24Q4 Public, figshare | article `27993248`, file `51065297` | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` | 2026-12-20 (`sims/14-*/data/`) |

**Checksum concordance.** The two DepMap checksums match the values independently recorded in
`sims/43/MANIFEST.md`, `sims/41/MANIFEST.md`, `sims/40/MANIFEST.md`, `sims/14/MANIFEST.md` and
`sims/02/MANIFEST.md` — for `Model.csv` this is now the **sixth independent recomputation across six
separate nights**, each from bytes received or held in that session. The two GEO checksums match
`sims/44/MANIFEST.md`.

**No remote range reads, no served-object fingerprints, no network access of any kind was required
for the computation.** The ADR-0027 fingerprint provision therefore does not apply here: every input
is a whole file on disk with a real whole-file sha256.

---

## 2. Assay coverage (ADR-0031) — one row per subtype, columns per assay

**Name the assay that measured the cohort.** This run joins **two assays on two different materials**
and never pools them into one number.

| Group | Resource + field that assigned the label | `n_lines` | `n_patients` (ADR-0033) | **Expression by ARRAY** (GPL17811) | **Expression by RNA-seq** (DepMap 24Q4 matrix) | **CRISPR** (DepMap 24Q4 matrix) | **`n_both` expr+CRISPR** |
|---|---|---|---|---|---|---|---|
| CIC-DUX4 **primary tumours** | GEO `GSE60740` `!Sample_title` / `!Sample_characteristics_ch1` string `CIC-DUX4 tumor biopsy` | — (14 tumours) | **14 patients, no engineered derivatives** | **14** | 0 | 0 | **0** |
| EWSR1-NFATc2 **primary tumours** (comparator) | same, string `EWSR1-NFATc2 tumor` | — (7 tumours) | 7 (assumed; GEO gives no `PatientID`) | **7** | 0 | 0 | **0** |
| `IB120` **cell line** (CIC-DUX4) | GEO `GSE60740` submitter annotation **only** | 1 line (2 EV + 4 shRNA samples) | 1 | **6** | 0 | 0 | **0** |
| `hMSC` **cell line** (not used in any arm) | same | 1 | 1 | 4 | 0 | 0 | 0 |
| CIC-DUX4 **cell lines** | DepMap 24Q4 `Model.csv`, field `OncotreeSubtype` = `CIC-DUX4 Sarcoma` | **3** | **2 patients** | 0 | **3** | **0** | **0** |
| Ewing **cell lines** (comparator) | DepMap 24Q4 `Model.csv`, field `OncotreeSubtype` = `Ewing Sarcoma` | **51 labelled** | **45 patients** | 0 | **24** | 27 (Sim 40 — **not read this run**) | 17 (Sim 40 — **not read this run**) |

> ⚠ **The CIC-DUX4 branch has `n = 0` in the CRISPR matrix.** No dependency claim of any kind is made
> in this sim. Nothing here is a dependency result.
>
> ⚠ **`n_both` is 0 for every cross-assay pairing in this run**, because no line or tumour was measured
> on both the array and the DepMap matrix. **The two strata are therefore reported side by side and are
> never combined into a single statistic** — a criterion requiring both (`K-46-B1`, `K-46-B2`) is
> satisfied or fired per-stratum, never on a pooled number.

### ADR-0033 — independent units, enumerated

| `ModelID` | Name | RRID | `PatientID` | Sex / Age |
|---|---|---|---|---|
| `ACH-000772` | TE441T | `CVCL_1754` | `PT-nDp3Xt` | Female / 14 |
| `ACH-002795` | NCCCDS1X1C1 | `CVCL_YL54` | **`PT-5JIQX7`** | Female / 29 |
| `ACH-002796` | NCCCDS1X3C1 | `CVCL_YL55` | **`PT-5JIQX7`** | Female / 29 |

**`ACH-002795` and `ACH-002796` share `PatientID` `PT-5JIQX7`** — two xenograft passages of one case.
So **"3 of 3 CIC-DUX4 lines" is biologically "2 of 2 patients"**, and because the third line is
`TE441T`, **any "survives dropping the contested line" verdict is really "survives reducing to a single
patient."** The Ewing comparator has the same defect in a sharper form: 51 labelled lines, **45
patients**, with `PT-IAac7b` contributing five rows (A673 plus four engineered isogenic derivatives of
it). **This is provenance, not statistics** — it challenges no result here and requires no re-weighting.

### ADR-0032 — the label is an annotation with a provider, and the providers disagree

The permitted sentence, used verbatim wherever this branch is named in `RESULTS.md`:

> *the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, one of which Cellosaurus labels
> Rhabdomyosarcoma under the same RRID, and for which DepMap's own fusion table carries a `CIC--DUX4`
> junction call.*

- **Cross-check searched this run:** none. The three-line RRID cross-check against Cellosaurus was
  **run live by Sim 43 on 2026-12-27** and is **carried, not re-run** — a repeat lookup in the same
  resource on a later night is a status refresh, not a night.
- **`ACH-000772` / `CVCL_1754`:** DepMap `OncotreeSubtype` = `CIC-DUX4 Sarcoma`; **Cellosaurus =
  Rhabdomyosarcoma**; DepMap `OmicsFusionFiltered.csv` carries `CIC--DUX4` (9 junction reads, 20
  spanning fragments; Sim 41 addendum 3). **Discharged in DepMap's favour, NOT resolved** — the check
  sits inside the disputed resource and is not independent of it, and Cellosaurus has not been shown
  wrong. **This sim does not write that `TE441T` is a CIC-DUX4 line and does not write that it is not.**
- ⚠ **The fusion-call criterion is never run in reverse.** The same table carries **no** CIC fusion call
  for `ACH-002795`, which PMID 31898195 founds as a patient-derived CIC-DUX4 line (PMID 24950227: short-
  read callers fail on CIC::DUX4). **A positive call is support; an absent one is very nearly nothing.**

### `IB120` — label provenance, stated as a limitation

`IB120`'s CIC-DUX4 status rests on **one provider: the GEO submitter's own sample titles.** Cellosaurus
and Cell Model Passport were **NOT SEARCHED** this run (ADR-0026: the stall names its search). No claim
is made that `IB120` is absent from those resources.

---

## 3. Free choices, thresholds and the detection floor (ADR-0030)

Declared **in the script docstrings before execution** — `run_sim46.py` and
`addendum_enhanceosome.py` were each written and saved before being run once. Summarised:

| Choice | Value | Calibration anchor |
|---|---|---|
| Estimator, array arm | `median` over 14 CIC-DUX4 tumours, `median` over 7 EWSR1-NFATc2 tumours | Sim 44, unchanged |
| Contrast statistic, array arm | `delta = median_CIC − median_cmp`, **arithmetic difference of medians on native log2 array intensity. NO pseudocount. NO fold change.** | Sim 44, unchanged |
| Estimator, line arm | `median` over 24 Ewing lines with an expression row, `median` over 3 CIC-DUX4 lines | Sims 40/41/43, unchanged |
| Contrast statistic, line arm | `delta = median_CIC − median_Ewing` on log2(TPM+1); matrix already log-transformed, **no pseudocount added** | Sims 40/41/43 |
| **Assay detection floor (array)** | **2.1546** = 10th percentile of all probeset × sample values over the 21 pooled **primary-tumour** samples. **Recomputed this run and reproduces Sim 44 to 4 dp.** Values at or below it are reported verbatim, counted toward "at the floor", and excluded from no statistic (all statistics are additive on the log scale). | Sim 44 |
| **Expressed bar (RNA-seq)** | log2(TPM+1) ≥ 1.0 (≥ 1 TPM). DepMap serves exact `0.0` for undetected; reported verbatim and counted at the floor. | Sims 40/41/43 |
| Rank statistics | Cliff's δ + two-sided Mann-Whitney U (array arms, n permitting); **`n_CIC_below_Ewing_median` out of 3 with the three values listed individually** (line arm, ADR-0029). **n = 3 is a direction, not a probability.** | ADR-0029 |
| Housekeeping mover bar | \|Δ\| > 1.0, at most 1 of 5 (`ACTB`, `GAPDH`, `TUBB`, `RPL13A`, `PPIA`) | Sim 44, unchanged |
| Reproduction tolerance | 0.01 (tissue), 0.05 (lines — looser because Sim 43's figures are published to 2 dp) | declared |
| Arm C estimator | `median` over 2 `IB120` empty-vector samples − `median` over 14 CIC-DUX4 tumours. **No p-value and no Cliff's δ is computed for Arm C.** | declared EXPLORATORY, `K-46-C0` |

---

## 4. Grounding (ADR-0005 / §5)

`python scripts/openmed_ner.py --team v4-lead --text-file entities.txt --format tsv` → **exit 0, RAN**,
output in `grounding.tsv` (39 spans). Recorded limitations:

- The v4-lead models **merge spans across whitespace and newlines**, so a span frequently covers a whole
  line of the entity file. Entity-level confidence is therefore coarse. The gene under criterion,
  **`VTCN1`, was recognised as `Gene_or_gene_product` at 0.898.**
- ⚠ **Night 17 recorded that the class-I line returned NO SPAN from the v4 team's models. That did NOT
  recur tonight** — the class-I line returned `Gene_or_gene_product` at 0.891. The night-17 coverage gap
  therefore appears to be layout-dependent rather than a standing model gap; **recorded, not resolved.**
- **Misassignments, recorded as NER artefacts and not as biology:** `MICB` → `Organism` (0.473);
  `NFYC` → `Organism` (0.173). Several gene lines are additionally tagged `Anatomy` by
  `anatomy_detection_electramed`.
- **Grounding is name-recognition only.** It is not fact-checking, not evidence tiering, and it cannot
  tell you a drug was withdrawn or a trial closed.

---

## 5. Outputs

| File | Contents |
|---|---|
| `run_sim46.py` | main script; all free choices and `K-46-A0/B1/B2/C0` in the docstring, written before execution |
| `addendum_enhanceosome.py` | addendum; `K-46-D0/D1/D2/D3` in the docstring, written before execution |
| `run_log.txt`, `addendum_log.txt` | full console transcripts |
| `sim46_verdict.json`, `sim46_addendum_verdict.json` | machine-readable verdicts |
| `sim46_per_gene.csv` | per-gene table, both strata, with the panel role of each gene |
| `entities.txt`, `grounding.tsv`, `grounding.err` | grounding input and output |

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a
testing or treatment recommendation. The unit of analysis is a disease phenotype, not a person
(`SCOPE.md`).*
