# Sim 40 — Data MANIFEST

**Access date: inputs were NOT re-downloaded this session.** They are the DepMap 24Q4 Public files
already cached by `sims/14-ezh2-slfn11-chromatin-axis/data/` (gitignored per `.gitignore:5`), read in
place. **Nothing was fetched from the network in this sim**, so there is no egress check to record and
no download that could have failed.

Interpreter: `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (worktrees have no venv of their own).

## 1. Inputs — DepMap 24Q4 Public, figshare article 27993248

**Every sha256 below was recomputed in THIS session from the bytes on disk** (`run_log.txt` prints
them), and **all three match `sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md` exactly**. Sim 14's
values in turn match `sims/02-dependency-mining/MANIFEST.md`, so this is the **third independent
recomputation across three nights**. **No checksum was copied from a landing page** (ADR-0027, golden
rule 1).

| File | bytes | sha256 (recomputed 2026-12-27) |
|---|---|---|
| `Model.csv` | 645,696 | `b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa` |
| `OmicsExpressionProteinCodingGenesTPMLogp1.csv` | 506,628,654 | `2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56` |
| `CRISPRGeneEffect.csv` | 428,678,699 | `3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b` |

Units: expression is **log2(TPM+1)**; CRISPR gene effect is **Chronos** (0 ≈ no effect, −1 ≈ median
common-essential). **This sim reads no CRISPR gene-effect value at all** — it reads only the matrix's
first column, to enumerate which cell lines are present (`K-40-E1`).

**Release currency, carried from Sim 14 and not re-checked tonight:** 24Q4 Public (2024-12-10) is the
newest release indexed on the public figshare API; `Chronos parameters (Public 26Q3)` (article
35199892) proves newer releases exist but is published on figshare+ and is unreachable from this
workspace. **24Q4 is the newest release obtainable here, not the newest that exists** — a limitation,
not worked around.

## 2. Cohort definition — taken verbatim, with no hand-curation

Membership is `Model.csv:OncotreeSubtype` read literally; join key `ModelID` against the first column
of each matrix. **The addendum's whole point is that this yields two different cohorts per subtype:**

| `OncotreeSubtype` | labelled | with expression | with CRISPR | with BOTH |
|---|---|---|---|---|
| `Ewing Sarcoma` | 51 | **24** | **27** | **17** |
| `CIC-DUX4 Sarcoma` | 3 | **3** (`TE441T`, `NCCCDS1X1C1`, `NCCCDS1X3C1`) | **0** | 0 |

## 3. Genes requested

52 requested, **51 present in the matrix**, **1 absent**: `RARRES3` — **reported as absent, not
substituted**. Panels and the five housekeeping controls are enumerated in `run_sim40.py`, declared
before the computation.

## 4. Outputs written by this sim

| File | What it is |
|---|---|
| `run_sim40.py` | the main run; five criteria and every free choice declared in the module docstring **before** the computation |
| `addendum_sim40_cohort_identity.py` | the cohort-identity census — **POST-HOC, labelled post-hoc in the script, the JSON and `RESULTS.md`** |
| `run_log.txt` | full stdout of the main run, including the in-session sha256 lines |
| `run_log_addendum.txt` | full stdout of the addendum |
| `sim40_verdict.json` | machine-readable verdict: declared choices, all five criteria, every per-gene row with the three CIC-DUX4 values individually (ADR-0029) |
| `sim40_addendum_verdict.json` | the census, with `"post_hoc": true, "pre_registered": false` |
| `RESULTS.md` | the write-up, with real numbers and honest limitations |
| `entities.txt` · `grounding.tsv` | §5 grounding |

## 5. Reproducibility

Byte-reproducible: the inputs are fixed files with recorded checksums, nothing is sampled, no random
seed is used, and no network call is made. Re-running either script on the same three files must
reproduce every number in `RESULTS.md` exactly — **provided the free choices in §1 of `RESULTS.md` are
unchanged. A different estimator or a different expressed bar is a DIFFERENT QUANTITY, not a failed
reproduction** (ADR-0030).

*Research simulation only. Not medical advice, not a diagnosis, not about any individual (`SCOPE.md`).*
