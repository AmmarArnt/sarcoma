# Sim 61 — RESULTS (compact; the narrative is in `simulation-output/v3-hot-patching/v22/synthetic-lethality.md`)
Night 22, 2027-01-01. Research simulation only. Number provisional.

**Declared verdict `K-61-W1` (WEE1 arrest-subtraction): `INDETERMINATE` — the pre-declared negative-control gate FAILED on *ETV4*** (arrest-predicted −0.81 vs observed −1.43; the bar was |pred| < 0.25·|obs|). **Not re-cut (ADR-0034).**

| Gate | Bar (declared before the run) | Result |
|---|---|---|
| G0a fusion arm is itself an arrest | module Δ < 0 in ≥ 4 of 5 contrasts | **PASS 5/5** (−0.731 … −1.208) |
| G0b arrest-arm adequacy | module Δ ≤ 0.5 × weakest fusion fall = −0.3654 | **7 eligible unrelated-route arms** (3 Ewing ribociclib + 4 LS8817 palbociclib timepoints = **4 independent lines**); MCF7 FP **fails** (+0.284); LS8817 doxorubicin is a related route (not pooled) |
| G1 sign agreement of *WEE1* across eligible arms | ≥ 75 % and ≥ 3 arms | **PASS — 7/7 negative** (−1.196 … −3.194) vs fusion arm **5/5 positive** (+0.759 … +1.038) |
| NC negative control | fusion read-outs left alone | **FAIL on *ETV4*** (ETV5, SPRY4, DUSP6 pass) |

Descriptive (no verdict): per-arm slope d(WEE1)/d(module) 0.724 … 2.148 (×3 heterogeneity); post-hoc all 35 arm×contrast pairs give residual +1.288 … +3.509, **0 of 35 below the +0.60 bar**; *WEE1* is the top-ranked member of the E2F module by Δ in the CDS fusion contrasts (99.5–100th of 188) and 8–18th in the three Ewing ribociclib arms.
**61b** (CIC-branch CDK2i, GSE291596): module Δ **+0.019 (CIC01) / +0.095 (CIC02)** → **not adequate** by G0b; *WEE1* −0.062 / +0.073. **61c** (CN): CCNE1 absolute CN **2 / 2 / 2** in the three CIC-labelled lines; 0 Ewing lines at the 99th-percentile bar (12.6); CDKN2A CN 2 in all three CIC lines vs 13 of 40 Ewing lines homdel; CDKN2A detected above the array floor in **14/14** CIC-DUX4 biopsies. **61d** (p300 degrader, CDS2, single replicate per pair): module Δ −0.746 / −0.167; *WEE1* **−0.19 / −0.44** (the WEE1-up direction did NOT replicate).
Grounding: `openmed_ner.py --team v3-synthetic-lethality` exit 0, 79 rows (`grounding.tsv`); mis-typed: ETV5 → Organism 0.392, tagtociclib → GENE/PROTEIN 0.719 in the genome model (Simple_chemical 0.975 in the oncology model). Not fact-checking, not tiering.
