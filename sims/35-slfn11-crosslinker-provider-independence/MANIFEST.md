# Sim 35 — data manifest

**Access date: 2026-12-25 (night 12).** **Nothing was downloaded in this session.** All inputs are
**re-used from `sims/14-ezh2-slfn11-chromatin-axis/data/`** (originally retrieved 2026-12-20, night 4).

**Every sha256 below was computed in this session** from the actual bytes on disk — none was copied from a
landing page and none was carried forward from another manifest without recomputation (ADR-0027).

`sims/*/data/` is gitignored; the files are not committed.

## Inputs

| File | Source | Provider | sha256 (computed 2026-12-25) |
|---|---|---|---|
| `Model.csv` | DepMap Public 24Q4 | Broad Institute | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | DepMap Public 24Q4 | Broad Institute | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `GDSC1_fitted_dose_response_27Oct23.xlsx` | GDSC release 8.5 (`cog.sanger.ac.uk`) | Sanger / MGH | `837b0686500fde75179e490de08f034abd9f882d8b0253d637bafe83e156dafd` |
| `GDSC2_fitted_dose_response_27Oct23.xlsx` | GDSC release 8.5 | Sanger / MGH | `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` |
| `screened_compounds_rel_8.5.csv` | GDSC release 8.5 | Sanger / MGH | `d3cbb8b595980b36bf92d54af1da1dd995d2e2ce624c7cc70aacf2a754dce782` |

**Independent provenance cross-check:** the first four values **match the values Sim 28 recorded on night 9
exactly**, and Sim 28's in turn matched Sim 14's. Three independent recomputations across three nights
agree. `screened_compounds_rel_8.5.csv` is new to the written record and its checksum is first recorded
here.

## The independence claim, which is the whole point of this sim

| Axis | Nights 10–11 (`L-V4-FHV1`) | This run |
|---|---|---|
| Drug-response provider | **CellMiner / NCI-60 — NCI DTP, the Pommier laboratory's own resource** | **GDSC release 8.5 — Sanger / MGH** |
| Expression provider | CellMiner RNA-seq composite (NCI) | **DepMap Public 24Q4 (Broad)** |
| Panel size | 60 lines | **888 lines with both a Sanger model ID and a *SLFN11* value** |
| Sarcoma lines | **ZERO — the lead's hard bound** | **35 sarcoma-lineage (Soft Tissue \| Bone); 25–28 screened per compound** |
| Round-cell lines | zero | **11 (10 Ewing + 1 CIC-DUX4)** |
| Statistic | gene–drug Spearman, class median | **deliberately the SAME**, so a difference is a difference in source, not in method |

**What did NOT change, and is therefore not fixed by this run:** both are **cell-line monolayer viability
screens**. Neither can activate ifosfamide or cyclophosphamide. Arm (c) of `L-V4-FHV1` stays stalled.

## Cohort as resolved this run

- **GDSC1**: 333,161 fitted curves, **402 compounds**, 970 lines; 713 lines with a *SLFN11* value.
- **GDSC2**: 242,036 fitted curves, **295 compounds**, 969 lines; 714 lines with a *SLFN11* value.
- **DepMap**: 1,673 models carry a *SLFN11* value; **112 are at the 0.0 log2(TPM+1) detection floor and
  were KEPT**, as declared.
- **Compounds present in GDSC 8.5 that are relevant to the index class:** Mitomycin-C (GDSC1 only),
  Cisplatin (both), Oxaliplatin (GDSC2), Temozolomide (both), Dacarbazine (GDSC2), Cyclophosphamide
  (GDSC2). **Melphalan, bendamustine, chlorambucil, carmustine, thiotepa, mechlorethamine and uracil
  mustard are ABSENT from GDSC 8.5 entirely** — which is why NCI-60 was used in the first place.
  **Ifosfamide is absent from both arms**, reproducing night 4 and night 9.

## Derived quantities — declared before the run (ADR-0030)

The full declaration is in the script docstring and is reproduced in `RESULTS.md` §1. In brief:

- `z_within_drug` = per-`DRUG_ID` z-score of `LN_IC50`; **centre = mean, scale = sd(ddof=0)**.
- **Sign convention:** `sensitivity = −z_within_drug`, so **positive rho = *SLFN11*-high is more sensitive**
  (the same convention nights 10–11 used on CellMiner).
- `gen_sens(line)` = aggregation of that line's `z_within_drug` over every compound it was screened
  against — **computed BOTH as `mean` and as `median`, both reported.**
- `sens_resid` = `−(z_within_drug − gen_sens)`.
- Contrast statistic: **Spearman rank correlation**; class summary: **median of per-compound rho** (mean
  also printed).
- **No pseudocount is used anywhere** — there is no ratio and no log of a count in this script. Stated
  explicitly because of the night-11 pseudocount clarification.
- **Adequacy bar:** `frac(LN_IC50 > ln(MAX_CONC)) < 0.50`, anchored on night 4's observed 0.97–1.00 for the
  regimen alkylators. **The exact fraction is printed for every compound.**
- **Minimum n per correlation: 15 lines** (at n = 15, rho = 0.52 is needed for p < 0.05).
- **Significance: p < 0.05, two-sided, uncorrected. No multiple-testing correction applied or
  pre-registered** — the same disclosure nights 10–11 carried.

## Post-hoc additions, labelled as such

**Part G** — `Spearman(SLFN11, per-line general drug sensitivity)` — was **added after the first
execution** and is **NOT pre-registered**. It was added because the negative-control classes moved from
+0.12 (raw) to ≈ −0.01 (residualised), which is the opposite of what night 11 observed in NCI-60. It is
the direct analogue of night 11's `K-33-A0` on the new source, and it is labelled post-hoc everywhere it
appears.

## Grounding (ADR-0023 / `docs/07`)

`scripts/openmed_ner.py --check` → **exit 0** (all weights cached, Hub HTTP 200).
`--team v1-lead` (drugs + genes) over `entities.txt` → **123 spans**, written to `grounding.tsv`.
**Every named entity was recognised** — *SLFN11*, *MGMT*, *TOP1*, *PARP1*, CYP3A4, CYP2B6, mitomycin-C,
cisplatin, temozolomide, dacarbazine, cyclophosphamide, ifosfamide, camptothecin, talazoparib, olaparib,
vorinostat, romidepsin, Ewing sarcoma and CIC-DUX4 sarcoma. **No entity went unrecognised.**
Grounding confirms the names are recognised biomedical terms; **it is not fact-checking and not evidence
tiering.**

## Live verification performed in this session

None required by this sim — it uses cached public data only and makes **no perishable regulatory or trial
claim**. The night's live checks (ten NCTs on `clinicaltrials.gov/api/v2`, four PMIDs on NCBI
E-utilities) are recorded in `simulation-output/protocol-v5.md` §7 and §7.1.

---

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation.*
