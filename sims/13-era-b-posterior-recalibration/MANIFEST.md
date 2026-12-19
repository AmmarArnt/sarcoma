# Sim 13 — Data MANIFEST

**Run date / access date: 2026-12-19.** Interpreter `/Users/ammararnautovic/code/sarcoma/.venv/bin/python`.

## Data provenance

This sim downloads **no dataset**. It is a Bayesian decision model whose inputs are (a) the driver prior
carried unchanged from Sim 8/ADR-0008 and (b) literature-derived parameter ranges. There is therefore no
`data/` directory and no sha256 to record. What *is* recorded below is the live verification of every
identifier the parameters rest on, because that is this sim's actual evidentiary input.

## Live verification (NCBI E-utilities, 2026-12-19)

Egress checked at session start: `eutils.ncbi.nlm.nih.gov`, `clinicaltrials.gov/api/v2`,
`rest.uniprot.org`, `huggingface.co` → all **HTTP 200**.

| PMID | Source | Retrieved | What it supplies | Status |
|---|---|---|---|---|
| **40526143** | Aiba H et al., *Eur J Orthop Surg Traumatol* 2025;35(1):251. DOI 10.1007/s00590-025-04378-2 | `efetch` abstract, 2026-12-19 | n=181 Ewing, preop chemo alone: median histological response **90%**, **IQR 60–100%**; paper's own threshold **>95%**. → the derived bound **P(O1\|Ewing-like) ∈ [0.25, 0.50]** | **VERIFIED — the sim's only outcome constraint** |
| **35178869** | Connolly EA et al., *Cancer Med* 2022;11(8):1805–1816. PMC9041083. DOI 10.1002/cam4.4580 | `efetch` abstract, 2026-12-19 | n=18; 7 advanced; **one** durable CR to VDC/IE; median duration of systemic treatment response **2.1 months** | **VERIFIED — and it does NOT contain the "~30%" attributed to it** |
| **28346326** | Antonescu CR et al., *Am J Surg Pathol* 2017;41(7):941–949. PMC5468475 | `efetch` abstract, 2026-12-19 | n=115 (57 followed): CIC 5-yr OS **43%** vs matched Ewing **77%** (p=0.002); CIC-DUX4 in 57% | **VERIFIED — survival only, no response rate** |
| **36537582** | Brahmi M et al., *Cancer Med* 2023;12(7):7801–7807. PMC10134374 | `efetch` abstract, 2026-12-19 | n=79 French Sarcoma Group: median OS **18 months**, no EwS-vs-STS regimen difference (p=0.9) | **VERIFIED — survival only, no response rate** |
| **40542203** | Seligson ND et al., *npj Precis Oncol* 2025;9(1):199 | verified night 1 (2026-12-18) against live NCBI; carried forward | POLE upregulation / repair-proficiency in CIC::DUX4, n=39 Tempus cohort — the mechanistic basis for `P(S_hi\|D1)` = 0.20 | **VERIFIED (night 1)** — pathway-expression, **not** a functional DDR assay |
| **42478587** | Kowalchuk RO et al., *Pediatr Blood Cancer* 2026;73(9):e70420 | `efetch` abstract, 2026-12-19 | n=126 Ewing: validates the >5%-viable histologic threshold for older regimens **but not** for modern interval-compressed VDC/IE | **VERIFIED — consulted, not used as a parameter** (reports survival by response stratum, not a response rate) |

### Negative result recorded as data

PubMed searched 2026-12-19 with three formulations — `CIC-rearranged sarcoma chemotherapy response rate`,
`CIC-DUX4 sarcoma objective response chemotherapy`, `CIC rearranged sarcoma outcomes cohort`. **No cohort
reporting a population chemotherapy-response rate for CIC-rearranged sarcoma was found.** The first two
queries returned **zero** records. This absence is the reason the CIC arm carries no calibration
constraint, and it is reported as a finding rather than filled with a substitute number.

## Retracted inputs (do not reintroduce)

| Number | Former role | Disposition |
|---|---|---|
| "~30% of CIC patients respond well" | Sim 10 calibration target for the D1 arm; `CASE-BASELINE.md` §1 | **RETRACTED** — absent from PMID 35178869 / PMC9041083 (full-text `efetch`, zero occurrences of "30%"/"33%"); appears to be 1-of-3 restated as a population rate |
| "~53% good histologic response in Ewing" | Sim 10 calibration target for the D4 arm | **RETRACTED** — unsourced; the only "53%" in the cited paper is CIC **2-year overall survival** |

## Outputs

| File | Contents |
|---|---|
| `driver_posterior_recalibrated.csv` | per-driver Sim 10 value, Sim 13 median, 90% CI, change |
| `state_posterior_recalibrated.csv` | P(S_hi): Sim 10 vs Sim 13 median + 90% CI |
| `calibration_audit.csv` | Sim 10's implied P(O1\|D4) vs the verified bound; both retracted numbers with their status; acceptance rate |
| `attribution_2x2.csv` | the 2×2 separating the verified-constraint effect from the range-widening effect |
| `intervention_reranking_corrected.csv` | Sim 10's intervention definitions (imported unchanged) re-scored on the corrected posterior |
| `entities.txt` · `grounding.tsv` | OpenMed NER grounding (`--team v1-lead`), 27 spans, 2026-12-19 |
| `RESULTS.md` | the write-up, with the fired kill criterion, calibrated confidence and falsifiers |

Deterministic: `np.random.default_rng(20261219)` for the main sampler, `default_rng(777)` for the
attribution arms. 200,000 draws per arm.

---

*Research simulation only — not medical advice, not a diagnosis.*
