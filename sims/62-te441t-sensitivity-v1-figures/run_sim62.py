#!/usr/bin/env python
"""
Sim 62 -- the with-and-without-`TE441T` sensitivity pass over V1's DepMap CIC-branch
figure inventory, INCLUDING the three per-LINE resistance ROUTES that a median-only pass
structurally cannot reach.

V1 Rate-Limiting lane | night 23 | 2027-01-02 | claude-opus-5
Run with: /Users/ammararnautovic/code/sarcoma/.venv/bin/python -I run_sim62.py

Research simulation / hypothesis generation only. NOT medical advice. Nothing here is
about any individual, and nothing here is a diagnosis (SCOPE.md).

================================================================================
=== PRE-REGISTRATION -- everything below this banner was written, and the file
=== saved, BEFORE any datum was read. ADR-0030 requires the free choices be
=== declared before the computation; ADR-0034 forbids re-cutting any bar after
=== seeing the data. Five consecutive nights have declined to re-cut. This one
=== does not either.
================================================================================

0. WHY THIS RUN EXISTS, AND WHY IT IS NOT A REPEAT OF SIM 58
----------------------------------------------------------------------------
`TE441T` / `ACH-000772` / `SIDM01173` / `CVCL_1754` is labelled `CIC-DUX4 Sarcoma` in
DepMap 24Q4 `Model.csv` `OncotreeSubtype`, and Rhabdomyosarcoma by BOTH Cellosaurus
(NCIt C3359) and Cell Model Passports, under the same RRID. The conflict is
UNRESOLVED. This script does NOT write that `TE441T` is a CIC-DUX4 line and does NOT
write that it is not (ADR-0032; `agent-mandates/v1-lead.md`). Confidence that DepMap
holds the wrong label is 0.35 and nothing in this run moves it, because nothing in
this run is about the label -- it is about what V1's published numbers would be if the
line were removed.

`TE441T` carries `PatientID` `PT-nDp3Xt`; `ACH-002795` and `ACH-002796` BOTH carry
`PT-5JIQX7`. So `TE441T` is the branch's ENTIRE SECOND PATIENT, dropping it would leave
2 lines from 1 patient, and that is why this is a SENSITIVITY pass and not a deletion.
Nothing is dropped from any published figure by this run.

Night 22's Sim 58 ran this pass over the V3 half of the inventory and explicitly left
V1's half for the V1 lane. This is that run. It is NOT a copy, because V1's figure
inventory differs from V3's in kind and not only in membership:

  * V3's CIC-branch figures are BRANCH MEDIANS. A leave-one-out on a median is the
    whole question there.
  * V1's headline claim -- `L-V1-CDK-BRANCH-RESISTANCE`, via Sim 41's `K-41-B1`,
    `K-41-B2` and `K-41-B3` -- rests on THREE PER-LINE RESISTANCE ROUTES that Sim 41
    evaluated on INDIVIDUAL CELL LINES and never on a median. A median LOO says
    NOTHING about a per-line route verdict. Arm R below is therefore new work, and it
    is the arm where the contested line can actually matter, because a route fired by
    exactly one line lives or dies with that line.

Sim 58's headline is reused as a PRIOR, not re-derived: `TE441T` moved V3's figures
LESS than either other line (median |LOO| 0.1196 vs 0.2196) BECAUSE it is the extreme
value in 85.7% of genes and a 3-median ignores extremes. That mechanism is estimator
arithmetic, not biology, and it transfers to Arm M here. It does NOT transfer to Arm R,
where extremeness is exactly what makes a route fire.

1. DATA -- NOTHING IS FETCHED
----------------------------------------------------------------------------
Both inputs are already on disk, cached by Sim 14 (night 5). No network access of any
kind is made by this simulation. Both sha256 values are RECOMPUTED FROM THE BYTES in
this run and compared against the values Sim 14's and Sim 58's MANIFESTs record; they
are not inherited. If either differs, `K-62-G0` fails and no criterion below is
reported.

  sims/14-ezh2-slfn11-chromatin-axis/data/Model.csv
  sims/14-ezh2-slfn11-chromatin-axis/data/OmicsExpressionProteinCodingGenesTPMLogp1.csv

2. ASSAY (ADR-0031)
----------------------------------------------------------------------------
EXPRESSION ONLY. `OmicsExpressionProteinCodingGenesTPMLogp1` is log2(TPM + 1). NO
CRISPR, NO mutation, NO copy-number and NO fusion number is computed anywhere in this
run. The CIC-DUX4 branch has n = 0 CRISPR lines, so no dependency figure could have
been produced here even if it had been wanted, and every Ewing figure below is an
Ewing-proxy P1 figure.

3. COHORTS AND INDEPENDENT UNITS (ADR-0029, ADR-0033)
----------------------------------------------------------------------------
CIC branch: the 3 models `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`
  = 3 LINES / 2 PATIENTS.
Ewing comparator: the models labelled `Ewing Sarcoma` that HAVE an expression row
  = expected 24 LINES / 23 PATIENTS (gate clause, checked, not assumed).
The 24 + 3 set is NOT pooled anywhere in this run; it is split by branch throughout.

4. THE FREE CHOICES, DECLARED (ADR-0030)
----------------------------------------------------------------------------
E1  group estimator      : MEDIAN over the models of a branch that have an expression
                           row. Reproduces Sim 41 and Sim 58 exactly. Not re-invented.
E2  contrast statistic   : arithmetic DIFFERENCE OF MEDIANS on native log2(TPM+1),
                           delta = CIC median - Ewing median.
PSEUDOCOUNT              : NONE, BY CONSTRUCTION, and this is the honest answer rather
                           than an omission. The matrix is ALREADY log2(TPM+1), so a
                           difference of medians of logged values is not
                           log2((a+c)/(b+c)) and a pseudocount here would be a category
                           error. No fold change is computed anywhere in this run.
E3  LOO estimator        : loo(line) = median(all 3) - median(the remaining 2), computed
                           FOR EACH OF THE THREE LINES IN TURN, never for `TE441T`
                           alone. Scoring against `TE441T` alone would be scoring an
                           n=3 median against an n=2 median -- A DIFFERENT ESTIMATOR --
                           which guarantees movement on its own. Sim 58 records that an
                           existence bar would have misreported its 1 gene as 8.
E4  attributable excess  : A(g) = |loo(TE441T)| - median(|loo(other1)|, |loo(other2)|).
                           ONE scalar per gene, so `K-62-M1` sites ONE threshold on ONE
                           quantity and is not a compound criterion (ADR-0040).
T1  materiality          : 0.50 log2(TPM+1) (~1.41-fold). REUSED, NOT RE-INVENTED --
                           Sim 58's T1, itself reused from V1's `K-54-C2` panel test
                           (+/-0.5) and Sim 55's housekeeping clause.
T3  reproduction bar     : +/- 0.01 log2(TPM+1), the precision at which Sim 41 printed
                           its figures.
B1  EXPRESSED bar        : 1.0 log2(TPM+1) -- Sim 41's own. Used in route E, which is an
                           EXPRESSION question, so the EXPRESSED bar is the bar that
                           answers it and the detection floor would be the wrong bar
                           (ADR-0040).
F1  DETECTION floor      : 0.1 log2(TPM+1) -- Sim 41's own, NOT Sim 58's 0.0. This run
                           reproduces Sim 41's figures, so it must use Sim 41's floor;
                           using Sim 58's would compute a different quantity and then
                           report it as a failed reproduction. The difference is
                           declared here rather than discovered later.
floor handling           : values at or below F1 are flagged AT-FLOOR, the delta is
                           still computed and reported, and the verdict is reported as
                           FLOOR-LIMITED. Nothing is imputed, substituted or dropped.
p-values                 : NONE computed anywhere. n = 3 on the CIC branch does not
                           support one, and Sim 41 computed none either.

5. THE ROUTE RULES -- QUOTED FROM `run_sim41.py`, NOT RESTATED FROM MEMORY
----------------------------------------------------------------------------
Each is evaluated on an INDIVIDUAL LINE, never on a median:

  E_cyclinE_bypass : CCNE1 >= 1.0 AND CCNE1 > ewing_max(CCNE1)
  R_rb1_loss       : RB1 <= 0.1 OR RB1 < ewing_min(RB1)
  6_cdk6_absent    : CDK6 <= 0.1

`ewing_max` / `ewing_min` are over the 24-line Ewing EXPRESSION branch.

  !! ADR-0040 OBSERVATION, RECORDED AND NOT FIXED AWAY (ADR-0025 section 1):
     `R_rb1_loss` AS SIM 41 DEFINED IT IS A COMPOUND CRITERION (an OR of two
     different quantities -- an absolute floor and a relative below-minimum). ADR-0040,
     minted night 22, forbids that and requires the legs be split. Sim 41 predates
     ADR-0040 and is NOT retrofitted (ADR-0030 / the mandate: existing artifacts are
     not retrofitted). This run therefore evaluates route R BOTH WAYS and reports both:
     (a) AS PUBLISHED, the OR, so the reproduction is a true reproduction; and
     (b) SPLIT into R-floor and R-belowmin, reported as an ADR-0040 OBSERVATION ON SIM
     41's DESIGN and explicitly NOT as a re-cut of Sim 41's bar and NOT as a new
     verdict. No criterion below is sited on the split legs.

6. KILL CRITERIA -- each with a MAGNITUDE and a CONFOUNDER, none compound (ADR-0040)
----------------------------------------------------------------------------
`K-62-G0`  ADEQUACY GATE, EVALUATED FIRST, BEFORE EVERY STATISTIC IT QUALIFIES.
  Clause (i)  both sha256 match the recorded values.
  Clause (ii) exactly 3 CIC-labelled models, all 3 with an expression row.
  Clause (iii) the Ewing expression cohort is exactly 24 lines / 23 patients.
  Clause (iv) MAGNITUDE: >= 0.90 of V1's recomputable published figures reproduce
              within +/- 0.01 log2(TPM+1).
  CONFOUNDER it must survive: a figure that differs because this run computed a
  DIFFERENT QUANTITY (a different floor, estimator or pseudocount) is NOT a failed
  reproduction (ADR-0030, explicit). Any non-reproducing figure is therefore checked
  against the estimator before it is called a defect.
  VERDICT ITS NON-FIRING PRE-COMMITS: if clause (iv) fails, NO criterion below is
  reported and the verdict is "NOT EVALUABLE", never "V1's figures are wrong".

`K-62-M1`  MEDIAN ARM, PRIMARY. Prior that it does NOT fire on any gene: 0.80 -- higher
  than Sim 58's 0.55 prior BECAUSE Sim 58 already established the mechanism (a 3-median
  ignores extremes and `TE441T` is usually the extreme). STATED BEFORE THE RUN so the
  result is read as the replication it is and not as a blind test.
  MAGNITUDE: fires on gene g if A(g) > 0.50 log2(TPM+1), where A is E4 above.
  CONFOUNDER it must survive: a median over 3 values and a median over 2 values are
  DIFFERENT ESTIMATORS (n=3 -> the middle value; n=2 -> the mean of both), so SOME
  movement is arithmetically guaranteed and is not evidence about the disease label.
  This is why the criterion is sited on A and not on |loo(TE441T)|. The existence
  reading (|loo(TE441T)| > T1) is ALSO reported, labelled as the reading that
  overstates.
  VERDICT ITS NON-FIRING PRE-COMMITS: "V1's median figures are NOT CLOSED against the
  label conflict -- they are INSENSITIVE TO IT BY CONSTRUCTION OF THE ESTIMATOR."
  NOT "the label conflict is established harmless", and NOT "robust".

`K-62-R1`  ROUTE ARM, PRIMARY, and the arm that can actually fire.
  MAGNITUDE: fires if removing `TE441T` reduces the count of routes fired by >= 1
  remaining CIC line by >= 1, from the published 3, AND -- see the confounder, which is
  part of the ESTIMATOR and not a second clause -- that loss is strictly larger than the
  loss from removing either other line. One quantity: `n_routes_lost_under_LOO`,
  compared across the three lines.
  CONFOUNDER it must survive, NAMED IN ADVANCE: with only 2 lines remaining, ANY route
  fired by exactly one line is lost whenever that line is the one removed. A route loss
  under leave-one-out is therefore EXPECTED FOR ANY SINGLETON-FIRED ROUTE and is not
  specific to `TE441T`. The criterion is consequently evaluated over the LOO TRIPLE --
  each of the three lines removed in turn -- exactly as Arm M is.
  VERDICT ITS NON-FIRING PRE-COMMITS: "the route inventory is NOT CLOSED", never
  "the route inventory is robust".

`K-62-R2`  ROUTE ARM, the `K-41-B3` reversal.
  MAGNITUDE: fires if, with `TE441T` removed, fewer than 2 of the 2 remaining CIC lines
  fire >= 2 routes each (the published finding was 3 of 3 firing >= 2).
  CONFOUNDER it must survive: route `6_cdk6_absent` is DEFINED ON the detection floor,
  so a line fires it by MEASUREMENT ABSENCE rather than by a measured difference. Any
  K-62-R2 verdict that depends on route 6 is reported FLOOR-LIMITED.
  VERDICT ITS NON-FIRING PRE-COMMITS: "not closed", never "established".

`K-62-S1`  The `SLFN11` provenance clause handed to this lane by Sim 58.
  Sim 58 found that the published CIC `SLFN11` median IS `TE441T`'s OWN VALUE (0.2750)
  and that without that line it is 0.4658. `SLFN11`-maintenance is Sim 10's single
  biggest mover (+1.145), so this bears on V1's most-cited mover.
  MAGNITUDE: this clause RETRACTS NOTHING and has no kill threshold. It records both
  values to 4 dp, recomputed from the bytes, so that any future `SLFN11` claim on this
  branch STATES WHICH VALUE IT USES AND WHY. Recorded as a REPORTING REQUIREMENT, not
  as a result.

7. WHAT THIS RUN CANNOT DO -- stated before it is run
----------------------------------------------------------------------------
  * It CANNOT resolve the label conflict. It is not evidence about what the line is.
  * REPRODUCING V1's OWN ARITHMETIC IS HYGIENE, NOT EVIDENCE. Sim 58 proposed its
    82/82 reproduction as crediting NO NIGHT and the same standard applies here: no
    night is proposed for the reproduction.
  * It computes nothing about drug response, and nothing about the index phenotype's
    alkylator response. The phenotype lens is applied in the summary, where the leads
    are, not here.
  * n = 3 is a DIRECTION, not a precise probability (ADR-0029).

================================================================================
=== RUN ===
================================================================================
"""

import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(REPO, "sims", "14-ezh2-slfn11-chromatin-axis", "data")

MODEL_CSV = os.path.join(DATA, "Model.csv")
EXPR_CSV = os.path.join(DATA, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")

# sha256 values as recorded by Sim 14's and Sim 58's MANIFESTs. Recomputed below.
EXPECTED_SHA = {
    "Model.csv": "b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa",
    "OmicsExpressionProteinCodingGenesTPMLogp1.csv":
        "2a71dc94110efcc0221eae821bb93a9f03b54bea16f005818911a09d33383d56",
}

# --- declared constants (section 4) -------------------------------------------------
T1_MATERIALITY = 0.50
T3_REPRO = 0.01
EXPRESSED_BAR = 1.0
DETECTION_FLOOR = 0.1
REPRO_FRACTION_BAR = 0.90

CIC_SUBTYPE = "CIC-DUX4 Sarcoma"
EWING_SUBTYPE = "Ewing Sarcoma"
CONTESTED = "TE441T"

# --- V1's published CIC-branch figure inventory, from sims/41/sim41_verdict.json -----
# Arm names are Sim 41's own. `SLFN11` is appended as the Sim 58 cross-reference
# (K-62-S1) and is NOT a Sim 41 figure; it is flagged as such in the output.
V1_ARMS = {
    "core_cell_cycle": ["CDK4", "CDK6", "CCND1", "CCND2", "CCND3", "RB1", "RBL1",
                        "RBL2", "E2F1", "CDKN2A", "CDKN2B"],
    "resistance_partners": ["CCNE1", "CCNE2", "CDK2", "CDKN1A", "CDKN1B", "AURKA",
                            "MYC", "FGFR1"],
    "alt_node_cdk2_cdk9": ["CDK2", "CDK9", "CCNT1", "CCNT2", "CDK7", "CCNH", "MNAT1",
                           "CDK12", "CDK13"],
    "lineage_controls": ["DUX4", "ETV4", "CD99", "NKX2-2"],
    "housekeeping": ["ACTB", "GAPDH", "TBP", "RPL13A", "PPIA"],
    "sim58_crossref": ["SLFN11"],
}
GENES = sorted({g for v in V1_ARMS.values() for g in v})

LOG_LINES = []


def log(msg=""):
    print(msg)
    LOG_LINES.append(str(msg))


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def fire_routes(ccne1, rb1, cdk6, ew_max_ccne1, ew_min_rb1):
    """Per-LINE route firing, quoted from run_sim41.py. Never on a median."""
    r = {}
    r["E_cyclinE_bypass"] = bool(ccne1 >= EXPRESSED_BAR and ccne1 > ew_max_ccne1)
    r["R_rb1_loss"] = bool(rb1 <= DETECTION_FLOOR or rb1 < ew_min_rb1)
    r["6_cdk6_absent"] = bool(cdk6 <= DETECTION_FLOOR)
    # ADR-0040 observation only -- no criterion is sited on these two legs.
    r["_R_split_floor"] = bool(rb1 <= DETECTION_FLOOR)
    r["_R_split_belowmin"] = bool(rb1 < ew_min_rb1)
    r["n_routes"] = int(sum(1 for k in ("E_cyclinE_bypass", "R_rb1_loss",
                                        "6_cdk6_absent") if r[k]))
    return r


ROUTE_KEYS = ["E_cyclinE_bypass", "R_rb1_loss", "6_cdk6_absent"]

verdict = {
    "sim": 62,
    "night": 23,
    "date": "2027-01-02",
    "lane": "V1 Rate-Limiting",
    "model": "claude-opus-5",
    "question": ("Does V1's DepMap CIC-branch figure inventory -- 36 gene medians AND the "
                 "three per-LINE resistance ROUTES that carry L-V1-CDK-BRANCH-RESISTANCE -- "
                 "survive a with-and-without-TE441T sensitivity pass scored against the "
                 "leave-one-out triple over all three lines?"),
    "fetched_anything": False,
    "assay": "DepMap 24Q4 expression only, log2(TPM+1). No CRISPR/mutation/CN/fusion.",
    "declared_choices": {
        "group_estimator": "median over branch models with an expression row",
        "contrast_statistic": ("arithmetic difference of medians on native log2(TPM+1); "
                               "NO pseudocount and NO fold change anywhere"),
        "pseudocount": "NONE by construction -- matrix is already log2(TPM+1)",
        "loo_estimator": "median(all 3) - median(remaining 2), for each of 3 lines in turn",
        "attributable_excess": "A = |loo(TE441T)| - median(|loo(other1)|,|loo(other2)|)",
        "T1_materiality_log2tpm1": T1_MATERIALITY,
        "T3_reproduction_log2tpm1": T3_REPRO,
        "expressed_bar_log2tpm1": EXPRESSED_BAR,
        "detection_floor_log2tpm1": DETECTION_FLOOR,
        "floor_note": ("Sim 41's floor 0.1, NOT Sim 58's 0.0 -- this run reproduces Sim 41's "
                       "figures so it must use Sim 41's floor"),
        "floor_handling": ("flagged AT-FLOOR, delta still computed, verdict reported "
                           "FLOOR-LIMITED; nothing imputed/substituted/dropped"),
        "p_values": "none computed anywhere; n=3 does not support one",
    },
    "priors_declared_before_run": {
        "K-62-M1_does_not_fire_on_any_gene": 0.80,
        "why": ("Sim 58 already established the mechanism -- a 3-median ignores extremes and "
                "TE441T is usually the extreme. This is a replication with a stated prior, "
                "not a blind test."),
    },
    "criteria": {},
    "arms": {},
    "mandatory_cautions": [
        "This run does NOT write that TE441T is a CIC-DUX4 line and does NOT write that it "
        "is not. The label conflict is UNRESOLVED; label-error confidence 0.35, unmoved.",
        "TE441T is the branch's ENTIRE SECOND PATIENT (PT-nDp3Xt). Nothing is dropped.",
        "Reproducing V1's own arithmetic is HYGIENE, NOT EVIDENCE. No night is proposed for it.",
        "Every Ewing figure is an Ewing-proxy P1 figure; the CIC branch has n=0 CRISPR.",
        "n=3 is a DIRECTION, not a precise probability (ADR-0029).",
        "Nothing here is a diagnosis, a treatment recommendation, or about any individual.",
    ],
}

log("=" * 78)
log("Sim 62 -- TE441T sensitivity pass over V1's DepMap CIC-branch figure inventory")
log("V1 lane | night 23 | 2027-01-02 | claude-opus-5 | NOTHING FETCHED")
log("=" * 78)

# ============================================================ K-62-G0, clauses i-iii
log("\n--- K-62-G0 ADEQUACY GATE, evaluated FIRST " + "-" * 34)

sha_now = {os.path.basename(MODEL_CSV): sha256_of(MODEL_CSV),
           os.path.basename(EXPR_CSV): sha256_of(EXPR_CSV)}
sha_match = {k: (sha_now[k] == EXPECTED_SHA[k]) for k in sha_now}
for k in sha_now:
    log(f"  sha256 {k}: {sha_now[k]}  match={sha_match[k]}")

model = pd.read_csv(MODEL_CSV, low_memory=False)
cic_models = model[model["OncotreeSubtype"] == CIC_SUBTYPE].copy()
ewing_models = model[model["OncotreeSubtype"] == EWING_SUBTYPE].copy()
log(f"  labelled rows: CIC={len(cic_models)}  Ewing={len(ewing_models)}")

log("  reading the expression matrix (506,628,654 B) ...")
expr = pd.read_csv(EXPR_CSV, index_col=0, low_memory=False)
# DepMap column headers are "SYMBOL (ENTREZ)" -- map to bare symbol.
sym2col = {}
for c in expr.columns:
    s = c.split(" (")[0]
    sym2col.setdefault(s, c)
log(f"  matrix: {expr.shape[0]} models x {expr.shape[1]} genes")

cic_ids = [m for m in cic_models["ModelID"] if m in expr.index]
ewing_ids = [m for m in ewing_models["ModelID"] if m in expr.index]
id2name = dict(zip(model["ModelID"], model["StrippedCellLineName"]))
id2pat = dict(zip(model["ModelID"], model["PatientID"]))

cic_names = [id2name[m] for m in cic_ids]
n_cic_patients = len({id2pat[m] for m in cic_ids})
n_ewing_patients = len({id2pat[m] for m in ewing_ids})
log(f"  CIC with expression: {len(cic_ids)} lines / {n_cic_patients} patients -> {cic_names}")
for m in cic_ids:
    log(f"      {m}  {id2name[m]}  {id2pat[m]}")
log(f"  Ewing with expression: {len(ewing_ids)} lines / {n_ewing_patients} patients")

missing = [g for g in GENES if g not in sym2col]
log(f"  requested genes: {len(GENES)}  absent from matrix: {missing or 'NONE'}")

verdict["cohorts"] = {
    "cic_lines": len(cic_ids), "cic_patients": n_cic_patients,
    "cic_members": [{"ModelID": m, "name": id2name[m], "PatientID": id2pat[m]}
                    for m in cic_ids],
    "ewing_lines": len(ewing_ids), "ewing_patients": n_ewing_patients,
    "genes_requested": len(GENES), "genes_absent": missing,
}

# ============================================================ per-gene computation
rows = []
for g in GENES:
    if g not in sym2col:
        continue
    col = sym2col[g]
    cic_vals = {id2name[m]: float(expr.at[m, col]) for m in cic_ids}
    ew = np.array([float(expr.at[m, col]) for m in ewing_ids], dtype=float)

    cic_arr = np.array(list(cic_vals.values()), dtype=float)
    med_cic = float(np.median(cic_arr))
    med_ew = float(np.median(ew))

    loo = {}
    for name in cic_vals:
        rest = [v for k, v in cic_vals.items() if k != name]
        loo[name] = med_cic - float(np.median(rest))

    others = [abs(loo[n]) for n in loo if n != CONTESTED]
    A = abs(loo[CONTESTED]) - float(np.median(others))

    # extremeness: is the contested line the min or the max of the three?
    extreme = bool(cic_vals[CONTESTED] == max(cic_arr) or
                   cic_vals[CONTESTED] == min(cic_arr))

    arms_of_g = [a for a, gl in V1_ARMS.items() if g in gl]
    rows.append({
        "gene": g,
        "arms": "|".join(arms_of_g),
        "median_cic_all3": round(med_cic, 4),
        "median_ewing": round(med_ew, 4),
        "delta_cic_minus_ewing": round(med_cic - med_ew, 4),
        "median_cic_without_TE441T": round(float(np.median(
            [v for k, v in cic_vals.items() if k != CONTESTED])), 4),
        **{f"val_{k}": round(v, 4) for k, v in cic_vals.items()},
        **{f"loo_{k}": round(v, 4) for k, v in loo.items()},
        "abs_loo_TE441T": round(abs(loo[CONTESTED]), 4),
        "attributable_excess_A": round(A, 4),
        "A_exceeds_T1": bool(A > T1_MATERIALITY),
        "existence_reading_abs_loo_gt_T1": bool(abs(loo[CONTESTED]) > T1_MATERIALITY),
        "TE441T_is_extreme_of_three": extreme,
        "cic_median_at_or_below_floor": bool(med_cic <= DETECTION_FLOOR),
        "any_cic_line_at_or_below_floor": bool(cic_arr.min() <= DETECTION_FLOOR),
        "ewing_max": round(float(ew.max()), 4),
        "ewing_min": round(float(ew.min()), 4),
    })

per_gene = pd.DataFrame(rows).sort_values("gene").reset_index(drop=True)
per_gene.to_csv(os.path.join(HERE, "sim62_per_gene.csv"), index=False)
log(f"\n  wrote sim62_per_gene.csv  ({len(per_gene)} genes)")

# ============================================================ K-62-G0 clause iv
log("\n--- K-62-G0 clause (iv): reproduction of Sim 41's published figures " + "-" * 8)
s41 = json.load(open(os.path.join(REPO, "sims", "41-cdk-axis-branch-split",
                                  "sim41_verdict.json")))
repro = []
for arm, entries in s41["arms"].items():
    if arm in ("cic_per_line_routes", "ewing_route_counts", "ewing_per_line_routes"):
        continue
    if not isinstance(entries, list):
        continue
    for e in entries:
        if not isinstance(e, dict) or "gene" not in e:
            continue
        g = e["gene"]
        hit = per_gene[per_gene["gene"] == g]
        if hit.empty:
            continue
        r = hit.iloc[0]
        for label, pub, now in (
            (f"{arm}:{g}:median_cic", e.get("median_cic"), r["median_cic_all3"]),
            (f"{arm}:{g}:median_ewing", e.get("median_ewing"), r["median_ewing"]),
            (f"{arm}:{g}:delta", e.get("delta_cic_minus_ewing"),
             r["delta_cic_minus_ewing"]),
        ):
            if pub is None:
                continue
            repro.append({"figure": label, "published": pub, "recomputed": now,
                          "abs_diff": round(abs(float(pub) - float(now)), 6),
                          "reproduces": bool(abs(float(pub) - float(now)) <= T3_REPRO)})
        for ln, pv in (e.get("cic_values_individually") or {}).items():
            now = r.get(f"val_{ln}")
            if now is None:
                continue
            repro.append({"figure": f"{arm}:{g}:line:{ln}", "published": pv,
                          "recomputed": now,
                          "abs_diff": round(abs(float(pv) - float(now)), 6),
                          "reproduces": bool(abs(float(pv) - float(now)) <= T3_REPRO)})

repro_df = pd.DataFrame(repro)
repro_df.to_csv(os.path.join(HERE, "sim62_reproduction_check.csv"), index=False)
n_rep = len(repro_df)
n_ok = int(repro_df["reproduces"].sum()) if n_rep else 0
frac = (n_ok / n_rep) if n_rep else 0.0
log(f"  reproduced {n_ok} / {n_rep} = {frac:.4f} within +/-{T3_REPRO}")
if n_rep and n_ok < n_rep:
    log("  NON-REPRODUCING FIGURES (checked against the estimator before being called defects):")
    for _, q in repro_df[~repro_df["reproduces"]].iterrows():
        log(f"    {q['figure']}: published {q['published']} vs recomputed "
            f"{q['recomputed']} (|diff| {q['abs_diff']})")

g0 = {
    "description": "adequacy gate, evaluated FIRST",
    "clause_i_sha256_match": sha_match,
    "clause_ii_cic_models_with_expression": len(cic_ids),
    "clause_ii_pass": len(cic_ids) == 3 and len(cic_models) == 3,
    "clause_iii_ewing_lines": len(ewing_ids),
    "clause_iii_ewing_patients": n_ewing_patients,
    "clause_iii_pass": len(ewing_ids) == 24 and n_ewing_patients == 23,
    "clause_iv_n_figures": n_rep,
    "clause_iv_n_reproduced": n_ok,
    "clause_iv_fraction": round(frac, 4),
    "clause_iv_bar": REPRO_FRACTION_BAR,
    "clause_iv_pass": bool(frac >= REPRO_FRACTION_BAR),
}
g0["pass"] = bool(all(sha_match.values()) and g0["clause_ii_pass"]
                  and g0["clause_iii_pass"] and g0["clause_iv_pass"])
verdict["criteria"]["K-62-G0"] = g0
log(f"  K-62-G0 PASS = {g0['pass']}")

if not g0["pass"]:
    log("\n!! ADEQUACY GATE FAILED -- no criterion is reported. Verdict: NOT EVALUABLE.")
    verdict["verdict"] = "NOT EVALUABLE -- K-62-G0 failed; the bar was NOT lowered (ADR-0034)."
    json.dump(verdict, open(os.path.join(HERE, "sim62_verdict.json"), "w"), indent=1)
    open(os.path.join(HERE, "run_log.txt"), "w").write("\n".join(LOG_LINES) + "\n")
    sys.exit(0)

# ============================================================ K-62-M1
log("\n--- K-62-M1 MEDIAN ARM (prior 0.80 that it does NOT fire) " + "-" * 18)
fired_A = per_gene[per_gene["A_exceeds_T1"]]["gene"].tolist()
fired_exist = per_gene[per_gene["existence_reading_abs_loo_gt_T1"]]["gene"].tolist()
n_extreme = int(per_gene["TE441T_is_extreme_of_three"].sum())

med_abs_loo = {}
for name in cic_names:
    c = f"loo_{name}"
    if c in per_gene.columns:
        med_abs_loo[name] = round(float(per_gene[c].abs().median()), 4)

log(f"  genes where |loo(TE441T)| > {T1_MATERIALITY}  (EXISTENCE reading, OVERSTATES): "
    f"{len(fired_exist)} of {len(per_gene)} -> {fired_exist or 'NONE'}")
log(f"  genes where A > {T1_MATERIALITY}  (PRE-REGISTERED reading): "
    f"{len(fired_A)} of {len(per_gene)} -> {fired_A or 'NONE'}")
log(f"  TE441T is the extreme of the three in {n_extreme} / {len(per_gene)} genes "
    f"({n_extreme/len(per_gene):.1%})")
log(f"  median |LOO| per line: {med_abs_loo}")

verdict["criteria"]["K-62-M1"] = {
    "description": "median arm: fires if A(g) > T1 for any V1-owned gene",
    "magnitude": f"A > {T1_MATERIALITY} log2(TPM+1)",
    "prior_it_does_not_fire": 0.80,
    "n_genes_tested": len(per_gene),
    "fired_genes_pre_registered_reading": fired_A,
    "fired_genes_existence_reading_overstates": fired_exist,
    "te441t_extreme_of_three_count": n_extreme,
    "te441t_extreme_of_three_fraction": round(n_extreme / len(per_gene), 4),
    "median_abs_loo_by_line": med_abs_loo,
    "fires": bool(fired_A),
    "verdict_if_not_fired": ("V1's median figures are NOT CLOSED against the label conflict -- "
                            "they are INSENSITIVE TO IT BY CONSTRUCTION OF THE ESTIMATOR. "
                            "NOT 'established harmless' and NOT 'robust'."),
}

# ============================================================ ROUTE ARM
log("\n--- ROUTE ARM: per-LINE routes, with and without each CIC line " + "-" * 13)
ew_max_ccne1 = float(per_gene.loc[per_gene["gene"] == "CCNE1", "ewing_max"].iloc[0])
ew_min_rb1 = float(per_gene.loc[per_gene["gene"] == "RB1", "ewing_min"].iloc[0])
log(f"  ewing_max(CCNE1) = {ew_max_ccne1}   ewing_min(RB1) = {ew_min_rb1}")

cic_routes = {}
for m in cic_ids:
    n = id2name[m]
    cic_routes[n] = fire_routes(
        float(expr.at[m, sym2col["CCNE1"]]),
        float(expr.at[m, sym2col["RB1"]]),
        float(expr.at[m, sym2col["CDK6"]]),
        ew_max_ccne1, ew_min_rb1)
    r = cic_routes[n]
    log(f"  {n:14s} E={r['E_cyclinE_bypass']!s:5s} R={r['R_rb1_loss']!s:5s} "
        f"6={r['6_cdk6_absent']!s:5s} n_routes={r['n_routes']}   "
        f"[R split: floor={r['_R_split_floor']} belowmin={r['_R_split_belowmin']}]")

# Ewing per-line firing counts, for the specificity bar (reproduces K-41-B1).
ewing_fires = {k: 0 for k in ROUTE_KEYS}
for m in ewing_ids:
    rest = [x for x in ewing_ids if x != m]
    lmax = float(max(float(expr.at[x, sym2col["CCNE1"]]) for x in rest))
    lmin = float(min(float(expr.at[x, sym2col["RB1"]]) for x in rest))
    r = fire_routes(float(expr.at[m, sym2col["CCNE1"]]),
                    float(expr.at[m, sym2col["RB1"]]),
                    float(expr.at[m, sym2col["CDK6"]]), lmax, lmin)
    for k in ROUTE_KEYS:
        ewing_fires[k] += int(r[k])
log(f"  Ewing lines firing each route, of 24: {ewing_fires}")

SPECIFICITY_MAX_EWING = 11
routes_all3 = [k for k in ROUTE_KEYS if any(cic_routes[n][k] for n in cic_routes)]
log(f"  routes fired by >=1 CIC line, ALL THREE present: {routes_all3} "
    f"(count {len(routes_all3)})")

loo_routes = {}
for drop in cic_names:
    remaining = [n for n in cic_names if n != drop]
    fired = [k for k in ROUTE_KEYS if any(cic_routes[n][k] for n in remaining)]
    informative = [k for k in fired if ewing_fires[k] <= SPECIFICITY_MAX_EWING]
    lost = [k for k in routes_all3 if k not in fired]
    loo_routes[drop] = {
        "remaining_lines": remaining,
        "routes_fired": fired,
        "branch_informative_routes": informative,
        "routes_lost": lost,
        "n_routes_lost": len(lost),
        "n_remaining_lines_firing_two_or_more": sum(
            1 for n in remaining if cic_routes[n]["n_routes"] >= 2),
    }
    log(f"  drop {drop:14s} -> fired {fired}  lost {lost or 'NONE'}  "
        f"(n_lost={len(lost)}, lines firing >=2: "
        f"{loo_routes[drop]['n_remaining_lines_firing_two_or_more']}/2)")

verdict["arms"]["cic_per_line_routes_all3"] = cic_routes
verdict["arms"]["ewing_route_counts_of_24"] = ewing_fires
verdict["arms"]["leave_one_out_routes"] = loo_routes

# ============================================================ K-62-R1
n_lost_contested = loo_routes[CONTESTED]["n_routes_lost"]
n_lost_others = [loo_routes[n]["n_routes_lost"] for n in cic_names if n != CONTESTED]
r1_fires = bool(n_lost_contested >= 1 and n_lost_contested > max(n_lost_others))
log("\n--- K-62-R1 " + "-" * 62)
log(f"  routes lost by dropping {CONTESTED}: {n_lost_contested} "
    f"({loo_routes[CONTESTED]['routes_lost'] or 'NONE'})")
log(f"  routes lost by dropping each other line: {n_lost_others}")
log(f"  K-62-R1 FIRES = {r1_fires}")
verdict["criteria"]["K-62-R1"] = {
    "description": ("route arm: fires if dropping TE441T loses >=1 of the 3 published "
                    "routes AND loses strictly more than dropping either other line"),
    "magnitude": "n_routes_lost >= 1, out of 3 published routes, and strictly > both others",
    "n_routes_lost_TE441T": n_lost_contested,
    "routes_lost_TE441T": loo_routes[CONTESTED]["routes_lost"],
    "n_routes_lost_other_lines": dict(zip([n for n in cic_names if n != CONTESTED],
                                          n_lost_others)),
    "branch_informative_routes_without_TE441T":
        loo_routes[CONTESTED]["branch_informative_routes"],
    "fires": r1_fires,
    "verdict_if_not_fired": "the route inventory is NOT CLOSED -- never 'robust'",
}

# ============================================================ K-62-R2
n2 = loo_routes[CONTESTED]["n_remaining_lines_firing_two_or_more"]
r2_fires = bool(n2 < 2)
floor_limited = any(cic_routes[n]["6_cdk6_absent"]
                    for n in loo_routes[CONTESTED]["remaining_lines"])
log("\n--- K-62-R2 " + "-" * 62)
log(f"  remaining lines firing >=2 routes: {n2} / 2   K-62-R2 FIRES = {r2_fires}")
log(f"  floor-limited (route 6 contributes): {floor_limited}")
verdict["criteria"]["K-62-R2"] = {
    "description": "K-41-B3 reversal survives on the remaining 2 lines",
    "magnitude": "fewer than 2 of 2 remaining CIC lines fire >=2 routes each",
    "n_remaining_firing_two_or_more": n2,
    "fires": r2_fires,
    "floor_limited": floor_limited,
    "floor_limited_note": ("route 6_cdk6_absent is DEFINED ON the 0.1 detection floor, so a "
                           "line fires it by measurement absence, not by a measured "
                           "difference"),
    "verdict_if_not_fired": "not closed -- never 'established'",
}

# ============================================================ K-62-S1
log("\n--- K-62-S1 SLFN11 provenance clause (no kill threshold) " + "-" * 18)
s = per_gene[per_gene["gene"] == "SLFN11"]
if not s.empty:
    r = s.iloc[0]
    s1 = {
        "description": ("records both SLFN11 CIC medians so any future claim on this branch "
                        "STATES WHICH VALUE IT USES AND WHY. Retracts nothing."),
        "cic_median_all3": float(r["median_cic_all3"]),
        "cic_median_without_TE441T": float(r["median_cic_without_TE441T"]),
        "TE441T_own_value": float(r["val_TE441T"]),
        "median_is_TE441T_own_value": bool(
            abs(float(r["median_cic_all3"]) - float(r["val_TE441T"])) <= T3_REPRO),
        "ewing_median": float(r["median_ewing"]),
        "per_line": {k.replace("val_", ""): float(r[k])
                     for k in per_gene.columns if k.startswith("val_")},
        "is_a_sim41_figure": False,
        "source_of_the_question": "Sim 58 (night 22, V3 lane)",
    }
    for k, v in s1.items():
        log(f"  {k}: {v}")
    verdict["criteria"]["K-62-S1"] = s1

verdict["verdict"] = {
    "K-62-G0": "PASS" if g0["pass"] else "FAIL",
    "K-62-M1_fires": verdict["criteria"]["K-62-M1"]["fires"],
    "K-62-R1_fires": r1_fires,
    "K-62-R2_fires": r2_fires,
}

json.dump(verdict, open(os.path.join(HERE, "sim62_verdict.json"), "w"), indent=1)
open(os.path.join(HERE, "run_log.txt"), "w").write("\n".join(LOG_LINES) + "\n")
log("\nwrote sim62_verdict.json, sim62_per_gene.csv, sim62_reproduction_check.csv, run_log.txt")
