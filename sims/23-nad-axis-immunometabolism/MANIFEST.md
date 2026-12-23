# Sim 23 — data manifest

**Access date: 2026-12-23** (night 7). Research simulation only — not medical advice, not a testing or
treatment recommendation, and **not an assessment of any individual's supplement use** (`SCOPE.md`).

## Sources

| Source | Version / accession | What was taken | Access |
|---|---|---|---|
| **DepMap** Public | **24Q4** | `CRISPRGeneEffect.csv` (1,178 lines × 17,916 genes), `OmicsExpressionProteinCodingGenesTPMLogp1.csv`, `Model.csv` | **reused from Sim 14's cache**, not re-downloaded |
| **GDSC** | release **8.5** (`27Oct23`) | `GDSC1`/`GDSC2` fitted dose response, `screened_compounds_rel_8.5.csv` | reused from Sim 14's cache |
| **GEO GSE60740** | platform **GPL17811** | 31 samples — 14 CIC-DUX4 and 7 EWSR1-NFATc2 primary tumours plus the IB120 knockdown arm | reused from Sim 19's cache |
| **GEO GSE34800** | platform **GPL570** | 14 samples — 10 BCOR-CCNB3 vs 4 EWS-FLI1 primary tumours | reused from Sim 19's cache |
| **GEO GPL570** annotation table | — | probe→symbol (45,782) and symbol→Entrez (21,364) | reused from Sim 19's cache |
| **CZI CELLxGENE Census**, `homo_sapiens` | **pinned to release `2025-11-08`** | `obs` for `is_primary_data == True and disease == 'normal' and suspension_type == 'cell'`; then an expression slice of **18 NAD-pathway genes** over **36,960 sampled cells** across **616 cell types** | 2026-12-23, `cellxgene_census` 1.18.0 |

### sha256 of the reused files

Recomputed in this session rather than copied from the earlier manifests, so this file asserts bytes
this run actually read.

| File | sha256 |
|---|---|
| `CRISPRGeneEffect.csv` | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `Model.csv` | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | `837b0686500fde75179e490de08f034abd9f882d8b0253d637bafe83e156dafd` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| `screened_compounds_rel_8.5.csv` | `d3cbb8b595980b36bf92d54af1da1dd995d2e2ce624c7cc70aacf2a754dce782` |
| `GSE60740_series_matrix.txt.gz` | `710f7a3edc9e0cc0dde55a364d340d1812b8a5ac193da354bff350223957594a` |
| `GSE34800_series_matrix.txt.gz` | `75df8633692240601358f34e6841934065de3b4ee1d33323bc41133931e98580` |
| `GPL570_table.txt` | `ebb6df22d8e0b00a5029151329e5ba37f4dbad54a1866c7469b22b2c9dd3394b` |

The three DepMap checksums **reproduce Sim 14's manifest exactly** — an independent provenance
cross-check, the same one night 4 recorded against Sim 02.

### No whole-file checksum for the Census, and why (ADR-0027)

The Census is a **remote TileDB-SOMA store read over S3; no file is downloaded, so no sha256 exists.**
Provenance is the **pinned version string `2025-11-08`** — never the moving `"stable"` alias — plus the
sampling parameters below, which together identify the served object. **This absence is deliberate and
stated rather than omitted.** No checksum was copied from any landing page.

## Platform assignment — a trap that was hit and corrected

The first pass paired the two GEO cohorts with the wrong annotation tables and silently mapped only
*ACTB* and *GAPDH*, which would have produced a **false negative** on CD38. Verified from each series
matrix's own `!Series_platform_id` line:

- **GSE60740 is on GPL17811**, whose probe IDs are literally `<entrez>_at` and which carries **no gene
  symbol column at all**. It is mapped through GPL570's symbol→Entrez bridge (the same route Sim 19 used).
- **GSE34800 is on GPL570**, mapped probe→symbol directly.

After the fix, **36 of 36 panel genes resolve in both cohorts**.

## Census selection and sampling

Copied **verbatim** from Sim 22 — `MIN_CELLS = 500`, `CAP = 60`, `SEED = 20261222`, `soma_joinid`s
**sorted** before the read — so Part D scores NAD metabolism on **the same 36,960 cells** Sim 22 scored
presentation on. The merge is therefore exact rather than approximate, and the comparison like-for-like.

**Recorded performance failure (ADR-0027 discipline, and the same one Sim 22 recorded):** the first
version of Part D asked Census for *every* matching cell with no cap. It did not return and was stopped.
TileDB-SOMA reads by coordinate block; an unbounded or scattered read costs an unbounded number of
random reads. **The scoring rule did not change between the two attempts — only the sampling.**

Normalisation: Census serves **raw counts**; each cell is normalised **CP10K → log1p**, identical to
Sim 22, so cell types sequenced at different depth are comparable. **Not corrected: batch effects across
contributing laboratories, assays and donors.**

## Gene panels

- **Part A/B (DepMap/GDSC), 41 genes:** salvage (*NAMPT, NMNAT1/2/3, NADK, NADK2*) · precursor kinases
  (*NMRK1, NMRK2*) · Preiss–Handler (*NAPRT, NADSYN1*) · de novo / kynurenine (*IDO1, IDO2, TDO2, KMO,
  KYNU, QPRT*) · consumers (*CD38, BST1, PARP1, PARP2, SARM1*) · sirtuins (*SIRT1–7*) · adenosine axis
  (*CD38, ENPP1, NT5E, ENTPD1, ADORA2A, ADORA2B*) · immune controls (*PTPRC, CD3E, CD8A, NCAM1, KLRD1*) ·
  housekeeping (*ACTB, GAPDH, RPL13A, TBP*).
- **Part D (Census), 18 genes:** *NAMPT, NMNAT1, NMNAT2, NMRK1, NAPRT, NADK, QPRT, CD38, BST1, PARP1,
  SARM1, SIRT1, SIRT3, SIRT6, NT5E, ENPP1, ACTB, GAPDH*.

## Drugs

`Daporinad` (GDSC `DRUG_ID` 1248; synonyms **APO866, FK866**; target **NAMPT**; pathway Metabolism) is
the only NAMPT inhibitor in GDSC 8.5. Context comparators, **not part of any kill criterion**:
`Selisistat` (EX-527, SIRT1), `Tenovin-6` (SIRT), `Niraparib` (PARP1/2).

## Local cache (`data/`, gitignored)

| File | Contents |
|---|---|
| `census_nad_profiles.csv` | 616 cell-type × 18-gene mean profiles from the Census pull |

Everything else in Part A–C reads from Sim 14's and Sim 19's caches; **nothing was re-downloaded**, and
no new bulk file was written.

## Grounding

`grounding.tsv` — `scripts/openmed_ner.py --team v1-lead` (drugs + genes, the right team for a panel
that is half compounds), exit 0. **108 entities fed period-separated so each gets its own span; 110
spans returned; 107 of 108 recognized.** The one unrecognized entity is **`trained immunity`** — a
process term outside the NER label sets, exactly as `ferroptosis` was in Sim 10. **No score was invented
for it.** Grounding is name recognition, **not** fact-checking and **not** evidence tiering.

The panel was extended and grounding **re-run** after §9b was added, so the VDC/IE agents, gemcitabine,
mechlorethamine, poly(ADP-ribose) and *SIRT3* are grounded too rather than appearing ungrounded in the
text.
