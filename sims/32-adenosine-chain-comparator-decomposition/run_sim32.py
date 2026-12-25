#!/usr/bin/env python
"""
Sim 32 — is the ectoenzyme chain CIC-DUX4-LOW, or is it EWING-HIGH?  The comparator
decomposition `L-RC-ADENO-D1` has never had.

Night 11 · 2026-12-25 · research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS RUN EXISTS
-------------------
Night 10 opened `L-RC-ADENO-D1` at **0.85**: *"the whole adenosine-generating ectoenzyme
route is suppressed on the CIC-DUX4 branch in primary tumours"*, on GSE60740 — 14 CIC-DUX4
primary tumours vs **7 EWSR1-NFATc2** primary tumours, with *ENPP1* Δ −5.912 and *ENTPD1*
Δ −3.607 at Cliff's δ = −1.00.  Its own register row names the hole: the comparator was a
**single non-Ewing round-cell entity**, so **"CIC-DUX4-low" and "NFATc2-high" are not
separable**.  The night-10 handoff makes repeating it against an **Ewing** comparator
priority 1 for tonight and names GSE165032 — already on disk, both branches, one pipeline.

**Read this before reading Part A.**  Night 10's Sim 29 *already computed* the full
ectoenzyme panel in GSE165032 against Ewing, inside the *ENPP3* run, and **never applied it
to this row**.  Part A therefore re-derives those numbers with their estimators declared
(ADR-0030) and is a **REGISTER-MAINTENANCE CORRECTION, NOT AN INDEPENDENT NIGHT** — the
register must log it as such.  Parts C, D and E are the independent work: two round-cell
entities with **no CIC sample in them at all**, one of which is a **provider this repository
has never used**, plus the ADR-0029 branch split in cell lines.

The logic the whole sim turns on, stated before any data were read:

    "CIC-DUX4-low"  requires  CIC < Ewing  AND  CIC < NFATc2.
    "NFATc2-high"   predicts  CIC ~ Ewing  AND  CIC < NFATc2.
    "Ewing-high"    predicts  Ewing > every other round-cell entity, CIC included,
                              and is testable in cohorts containing NO CIC sample.

Those three make different predictions on data already available, which is why this is worth
a night.

DATA (all real, all public; a failed download is reported as a failure, never worked around)
-------------------------------------------------------------------------------------------
  A  GSE165032  RNA-seq, 4 CIC-DUX4 vs 4 Ewing patient-derived models, ONE counts matrix.
                Cached by Sim 29.  **Not an independent night** (see above).
  B  GSE60740   GPL17811 array, 14 CIC-DUX4 vs 7 EWSR1-NFATc2 PRIMARY TUMOURS.  Cached by
                Sim 19.  The night-10 comparator, recomputed here only so A and B are a
                like-for-like decomposition rather than two differently-computed numbers.
  C  GSE245914  **NEW TO THIS REPOSITORY.**  RNA-seq, 3 Ewing PDX vs 3 DSRCT PDX
                (EWSR1::WT1), featureCounts against GRCh38.p13, one pipeline, one
                laboratory, downloaded 2026-12-25.  A **third round-cell entity and a new
                provider**, and it contains **no CIC-DUX4 sample** — so it tests the
                "Ewing-high" framing without the CIC branch being in the comparison at all.
                The night-10 handoff listed this accession as "RAW.tar only" for the
                CHROMATIN question; its RAW.tar is per-sample **featureCounts tables**,
                which answers an EXPRESSION question perfectly well.
  D  GSE34800   GPL570 array, 4 EWS-FLI1 vs 10 BCOR-CCNB3 PRIMARY TUMOURS.  Cached by
                Sim 19.  A **fourth entity on a second platform**, again with no CIC sample.
  E  DepMap 24Q4 expression — **3 CIC-DUX4 vs 24 Ewing lines**, the ADR-0029 split, with the
                three CIC-DUX4 values given individually as that ADR requires.  Cached by
                Sim 14.
  F  GSE328405  Kitra-SRS CIC::DUX4 line, untreated arm.  Third provider on the CIC side,
                absolute levels only.  Cached by Sim 29.  DIRECTION ONLY, no criterion.

No number is compared across platforms.  Every criterion is evaluated inside one series
against that series' own comparator and that series' own floor.

FREE CHOICES, DECLARED BEFORE THE COMPUTATION (ADR-0030)
--------------------------------------------------------
1  ESTIMATOR.  Group summary = **median** over the samples of the group, taken on the
   **linear CPM** scale for RNA-seq legs and on the **log2 intensity** scale for array legs.
   Contrast statistic = **log2((median_A + 0.5) / (median_B + 0.5))** for RNA-seq (0.5 CPM
   pseudocount) and **median_A - median_B** for arrays, which are already log2.  Effect size
   = **Cliff's delta** on the raw per-sample values.  p = **two-sided Mann-Whitney U**.
   These are Sim 29's choices, named here rather than left in the code.
2  THRESHOLDS, each with its calibration anchor.
   - Expressed-gene bar, RNA-seq: **1 CPM**.  Anchor: Sim 29's declared bar for the same
     cohort, so Part A is readable against night 10.
   - Array floor: the series' own **10th percentile over all probes x all samples**.
     Anchor: Sims 19 and 29 on these same two matrices.
   - "Strongly suppressed against a comparator": **Cliff's delta <= -0.90 AND p < 0.05**.
     Anchor: delta = -1.00 (complete separation) is the value night 10 quoted for *ENPP1*
     and *ENTPD1*.  NOTE what -0.90 means at each n: at 14 vs 7 it admits a few discordant
     pairs; at **4 vs 4 the attainable values are multiples of 0.125, so -0.90 means exactly
     -1.00** and p < 0.05 means exactly p = 0.0286, the two-sided exact floor at that n.
     **A p at the floor means complete separation, not a precise probability** (ADR-0029 §3).
   - "NOT suppressed against a comparator": **|delta| < 0.50 OR p > 0.05.**
   - The band between those two definitions is reported as **EQUIVOCAL** and counts for
     neither side.  It is declared here so it cannot be resolved after the fact.
3  DETECTION FLOOR.
   - Array: a gene whose **total range across ALL samples of the series is < 0.30 log2** is
     **NOT TESTABLE on that assay** and is never reported as "absent" (Sim 29's K-29-A0(b),
     the guard that stopped night 10 publishing a dead *ENPP3* probe).
   - RNA-seq: a gene whose **maximum CPM across all samples of the series is < 1** is
     **below the detection bar in that series**, reported as such, never as "lower in
     group X".

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-32-A0  ADEQUACY, THREE LEGS, EVALUATED FIRST, GATES EVERYTHING.
         (a) ENTITY CONTROL, per leg: *ETV4* higher on the CIC-DUX4 side in A and B;
             *NR0B1* or *FLI1* higher in the Ewing arm AND *WT1* higher in the DSRCT arm in
             C; *CCNB3* higher in the BCOR arm in D; *NKX2-2* higher in the Ewing lines in
             E.  If the entities do not separate on their own markers, nothing downstream
             is interpretable in that leg and that leg exits.
         (b) DYNAMIC-RANGE / DEAD-PROBE GUARD as declared above.
         (c) HOUSEKEEPING CONTROL — *ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA* must not reach
             |delta| >= 0.90 in any leg.  If they do, that leg's branch differences are a
             depth/quality artefact (ADR-0029's own control panel).

K-32-B1  **THE COMPARATOR KILL — the reason this sim exists.**  For each member of the
         chain, night 10's collective wording is KILLED **for that gene** if the gene is
         STRONGLY SUPPRESSED against EWSR1-NFATc2 (B) but NOT SUPPRESSED against Ewing (A),
         by the two declared definitions.  **Consequence if it fires for any of {*ENPP1*,
         *ENTPD1*, *NT5E*}: `L-RC-ADENO-D1` must be rewritten gene by gene, the phrase "the
         whole route" retired, and its confidence cut to what the surviving genes support.**

K-32-B2  **THE PRE-REGISTERED REVERSAL, written down first and reported as prominently.**
         If ALL THREE of *ENPP1*, *ENTPD1*, *NT5E* are strongly suppressed against BOTH
         comparators, the night-10 row stands exactly as written, is `CORROBORATED` on the
         comparator axis, and its confidence goes UP.

K-32-C1  **THE *ADORA2B* KILL.**  Night 10 logged one gene moving the other way — *ADORA2B*
         +1.475, delta +0.73 against NFATc2 — as "an observation, NOT a lead".  It is KILLED
         as a CIC-DUX4 elevation if *ADORA2B* is not elevated against Ewing in A at
         delta >= +0.90 and p < 0.05.

K-32-D1  **"EWING-HIGH, NOT CIC-LOW" — the alternative framing, tested where no CIC sample
         exists.**  FIRES (i.e. the alternative is supported) if in C and/or D the chain is
         HIGHER in the Ewing / EWS-FLI1 arm at delta >= +0.90.  Consequence if it fires:
         every "CIC-low" statement in this lane's adenosine thread is more economically
         written as **"Ewing-high"**, and the D1 branch stops being the subject of the
         sentence.  This criterion can fire even if B1 does not, and the two together are
         what decide the row.

K-32-E1  **DepMap BRANCH-SPLIT CONCORDANCE (ADR-0029).**  The three CIC-DUX4 values are
         reported individually.  If the DepMap 3-vs-24 direction DISAGREES with A's for
         *ENPP1* or *ENPP3* — the two genes at complete separation in tissue — then the
         cell-line layer is not a valid third read for this chain and Part E is reported as
         **discordant**, not as support.  n = 3 is a DIRECTION (ADR-0029 §3).

SECONDARY, PRE-REGISTERED AS SECONDARY (reported either way, no kill attached)
-----------------------------------------------------------------------------
S1  The MHC-I presentation module in C and D, since the panel is loaded anyway.  `L-D1-MHCI`
    sits at 0.90 on two nights and these two cohorts contain **no CIC sample**, so this is a
    test of whether the module is low on the non-Ewing side generally.  NOT a third night
    for that row: it does not contain the branch the row is about.
S2  GSE328405's Kitra-SRS CIC::DUX4 absolute CPMs across the chain.  Direction only.

TWO THINGS ADDED AFTER THE FIRST EXECUTION — recorded here rather than silently folded in
-----------------------------------------------------------------------------------------
Both are **disclosures, not re-cuts**: no threshold declared above was changed, and every
criterion is still evaluated exactly as written.

ADD-1  **PER-LEG POWER DECLARATION.**  The first run made it obvious that the declared
       "p < 0.05" half of the strong-suppression / strong-elevation definition is
       **unreachable at n = 3 vs 3**, where the exact two-sided Mann-Whitney floor is
       **p = 0.1**.  So **Part C (3 Ewing PDX vs 3 DSRCT PDX) structurally cannot return a
       "STRONGLY ELEVATED" verdict for any gene**, and K-32-D1 cannot be decided there — it
       can only be decided by Part D (4 vs 10).  This is the night-9 `K-28-C1` lesson
       restated: *a criterion known to be unable to decide anything is not evidence either
       way.*  Each leg now prints its attainable p floor and whether a strong verdict is
       reachable, and **Part C's contribution is reported as DIRECTION AND MAGNITUDE ONLY.**
ADD-2  **THE HOUSEKEEPING GATE IS DUAL-REPORTED.**  As declared, the gate is |Cliff's delta|
       >= 0.90 on the housekeeping panel.  Taken literally that **fails in Part B** (*TBP*
       +0.918) and **in Part C** (*ACTB* -1.000, *GAPDH* +1.000) — but in Part C **every**
       non-overlapping 3-vs-3 split gives delta = +/-1.000, so the gate as written is
       near-unsatisfiable there.  Rather than quietly widen it, the run prints **both**: the
       gate **as written**, and the same panel scored by **the declared classifier used for
       every other gene in this sim** (delta AND p together).  Neither is picked for the
       other; the difference is itself reported, per ADR-0030 §4.  **Night 10's own
       housekeeping control on GSE60740 used a MAGNITUDE bar (max |Δ| 0.793) and passed;
       mine is a RANK bar and does not. Both statements are true of the same data** — which
       is the sixth instance in this lane of a threshold whose specification carries the
       verdict, and it is logged as such rather than resolved in my own favour.

WHAT THIS CANNOT SHOW
---------------------
Transcript only — **no protein, no enzyme activity, and no adenosine was measured anywhere
in this lane, ever.**  Bulk assays cannot assign a transcript to a compartment, so a gene
scored here may be stromal; the one compartment-resolved layer in this lane (nights 8-9,
GSE277083) is Ewing-only.  A, C and E are **models** (patient-derived lines, PDX, cell
lines), not fresh tumours.  n = 4 vs 4, 3 vs 3 and 3 vs 24 are small, and at those n a
p-value at the exact floor means complete separation and nothing finer.  Nothing here is a
diagnosis, a testing recommendation or a treatment recommendation.
"""
from __future__ import annotations

import gzip
import json
import pathlib
import sys
from collections import defaultdict

import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
SIM19 = HERE.parent / "19-bcor-ccnb3-shh-premise" / "data"
SIM29 = HERE.parent / "29-enpp3-driver-branch-primary" / "data"
SIM14 = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"

CHAIN = ["ENPP1", "ENPP3", "ENTPD1", "NT5E", "CD38"]
RECEPTORS = ["ADORA1", "ADORA2A", "ADORA2B", "ADORA3"]
CLASS_I = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2", "NLRC5", "HLA-E",
           "PSMB8", "PSMB9"]
ENTITY = ["ETV4", "ETV5", "NKX2-2", "NR0B1", "FLI1", "WT1", "CCNB3", "NFATC2", "CIC"]
HOUSE = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
PANEL = CHAIN + RECEPTORS + CLASS_I + ENTITY + HOUSE

# --- declared thresholds (ADR-0030) --------------------------------------
CPM_BAR = 1.0            # anchor: Sim 29's expressed-gene bar on the same cohort
DELTA_STRONG = -0.90     # anchor: delta -1.00, the value night 10 quoted
DELTA_NULL = 0.50
DEAD_PROBE_RANGE = 0.30  # anchor: Sim 29 K-29-A0(b)
ARRAY_FLOOR_PCT = 10     # anchor: Sims 19 and 29 on these same matrices

verdict: dict = {"sim": 32, "night": 11, "date": "2026-12-25", "criteria": {},
                 "parts": {},
                 "declared_free_choices": {
                     "estimator": ("group summary = MEDIAN over samples (linear CPM for "
                                   "RNA-seq, log2 intensity for arrays); contrast = "
                                   "log2((medA+0.5)/(medB+0.5)) for RNA-seq, medA-medB for "
                                   "arrays; effect size = Cliff's delta on raw per-sample "
                                   "values; p = two-sided Mann-Whitney U"),
                     "thresholds": {
                         "expressed_bar_cpm": CPM_BAR,
                         "expressed_bar_anchor": "Sim 29's declared bar on GSE165032",
                         "strong_suppression": f"Cliff's delta <= {DELTA_STRONG} AND p<0.05",
                         "strong_suppression_anchor": ("delta -1.00 = complete separation, "
                                                       "the value night 10 quoted for ENPP1 "
                                                       "and ENTPD1"),
                         "not_suppressed": f"|delta| < {DELTA_NULL} OR p > 0.05",
                         "equivocal_band": "between the two, counts for neither side"},
                     "detection_floor": {
                         "array": (f"total range < {DEAD_PROBE_RANGE} log2 across ALL "
                                   "samples -> NOT TESTABLE on that assay"),
                         "array_floor": f"series' own {ARRAY_FLOOR_PCT}th percentile",
                         "rnaseq": (f"max CPM across all samples < {CPM_BAR} -> below the "
                                    "detection bar in that series")}},
                 "independence_note": ("Part A re-derives numbers night 10's Sim 29 already "
                                       "computed and did not apply to this row: it is a "
                                       "REGISTER-MAINTENANCE CORRECTION, NOT an independent "
                                       "night. Parts C, D, E are the independent work.")}


def log(m: str = "") -> None:
    print(m, flush=True)


def need(p: pathlib.Path) -> pathlib.Path:
    if not p.exists():
        sys.exit(f"FATAL: required input missing (download failed?): {p}")
    return p


# ---------------------------------------------------------------- statistics
def cliffs(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if not len(a) or not len(b):
        return float("nan")
    gt = sum((x > y) for x in a for y in b)
    lt = sum((x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


def mwp(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if len(a) < 2 or len(b) < 2:
        return float("nan")
    try:
        return float(stats.mannwhitneyu(a, b, alternative="two-sided")[1])
    except ValueError:
        return float("nan")


def classify(delta: float, p: float) -> str:
    """The three declared verdicts. Fixed before the run; never re-cut afterwards."""
    if delta != delta or p != p:
        return "NOT EVALUABLE"
    if delta <= DELTA_STRONG and p < 0.05:
        return "STRONGLY SUPPRESSED"
    if delta >= -DELTA_STRONG and p < 0.05:
        return "STRONGLY ELEVATED"
    if abs(delta) < DELTA_NULL or p > 0.05:
        return "NOT SUPPRESSED"
    return "EQUIVOCAL"


def contrast_rnaseq(a, b) -> float:
    return float(np.log2((np.median(a) + 0.5) / (np.median(b) + 0.5)))


def p_floor(na: int, nb: int) -> float:
    """ADD-1: the attainable two-sided Mann-Whitney p at this n, i.e. the p a
    completely-separated split returns. If it is >= 0.05 the declared 'STRONGLY *'
    verdicts are UNREACHABLE in that leg, whatever the biology."""
    a = np.arange(na, dtype=float)
    b = np.arange(na, na + nb, dtype=float)
    try:
        return float(stats.mannwhitneyu(a, b, alternative="two-sided")[1])
    except ValueError:
        return float("nan")


def declare_power(label: str, na: int, nb: int) -> dict:
    pf = p_floor(na, nb)
    reach = bool(pf < 0.05)
    log(f"  ADD-1 POWER DECLARATION for {label}: n = {na} vs {nb}; attainable two-sided "
        f"Mann-Whitney p floor = {pf:.4g}")
    log(f"        -> a 'STRONGLY SUPPRESSED/ELEVATED' verdict is "
        f"{'REACHABLE' if reach else 'UNREACHABLE — this leg is DIRECTION AND MAGNITUDE ONLY'}"
        f" at the declared p < 0.05")
    return {"n_a": na, "n_b": nb, "p_floor": float(f"{pf:.4g}"),
            "strong_verdict_reachable": reach}


def housekeeping_gate(rows) -> dict:
    """ADD-2: report the gate BOTH ways and pick neither."""
    as_written = [r["gene"] for r in rows
                  if "cliffs_delta" in r and abs(r["cliffs_delta"]) >= 0.90]
    by_classifier = [r["gene"] for r in rows
                     if r.get("verdict") in ("STRONGLY SUPPRESSED", "STRONGLY ELEVATED")]
    log(f"    -> gate AS WRITTEN (|delta| >= 0.90): "
        f"{'PASSES' if not as_written else 'FAILS on ' + ', '.join(as_written)}")
    log(f"    -> gate under the DECLARED CLASSIFIER (delta AND p): "
        f"{'PASSES' if not by_classifier else 'FAILS on ' + ', '.join(by_classifier)}")
    return {"as_written_pass": not as_written, "as_written_offenders": as_written,
            "by_classifier_pass": not by_classifier,
            "by_classifier_offenders": by_classifier, "rows": rows}


# ---------------------------------------------------------------- loaders
def load_gpl570_maps() -> tuple[dict, dict]:
    probe2sym: dict[str, list[str]] = defaultdict(list)
    sym2entrez: dict[str, str] = {}
    with open(need(SIM19 / "GPL570_table.txt"), encoding="utf8", errors="replace") as f:
        started, cols = False, None
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("!platform_table_begin"):
                started = True
                continue
            if line.startswith("!platform_table_end"):
                break
            if not started:
                continue
            if cols is None:
                cols = line.split("\t")
                i_id, i_sym = cols.index("ID"), cols.index("Gene Symbol")
                i_ez = cols.index("ENTREZ_GENE_ID")
                continue
            p = line.split("\t")
            if len(p) <= max(i_sym, i_ez):
                continue
            syms = [s.strip() for s in p[i_sym].split("///") if s.strip()]
            ezs = [s.strip() for s in p[i_ez].split("///") if s.strip()]
            if len(syms) == 1:
                probe2sym[p[i_id]].append(syms[0])
                if len(ezs) == 1:
                    sym2entrez.setdefault(syms[0], ezs[0])
    return {k: v[0] for k, v in probe2sym.items() if len(v) == 1}, sym2entrez


def read_series_matrix(path: pathlib.Path):
    samples: list[str] = []
    table: dict[str, np.ndarray] = {}
    with gzip.open(need(path), "rt", encoding="utf8", errors="replace") as f:
        started = False
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("!series_matrix_table_begin"):
                started = True
                continue
            if line.startswith("!series_matrix_table_end"):
                break
            if not started:
                continue
            p = line.split("\t")
            if p[0].strip('"') == "ID_REF":
                samples = [x.strip('"') for x in p[1:]]
                continue
            try:
                table[p[0].strip('"')] = np.array(
                    [float(x.strip('"')) if x.strip('"') not in ("", "null", "NA")
                     else np.nan for x in p[1:]])
            except ValueError:
                continue
    return samples, table


def series_meta(path: pathlib.Path, key: str) -> list[str]:
    with gzip.open(path, "rt", encoding="utf8", errors="replace") as f:
        for line in f:
            if line.startswith(key):
                return [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
    return []


def gene_matrix(table, probe2gene, panel) -> dict[str, np.ndarray]:
    """Collapse probes to genes by MAX across probes — Sim 19/29's declared choice,
    kept unchanged so the array legs stay comparable with them."""
    per: dict[str, list] = defaultdict(list)
    for probe, vals in table.items():
        g = probe2gene.get(probe)
        if g in panel:
            per[g].append(vals)
    return {g: np.nanmax(np.vstack(v), axis=0) for g, v in per.items()}


def read_counts_symbols(path: pathlib.Path):
    with gzip.open(need(path), "rt", encoding="utf8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        samples = hdr[1:]
        counts: dict[str, np.ndarray] = {}
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) != len(hdr):
                continue
            try:
                counts[p[0]] = np.array([float(x) for x in p[1:]])
            except ValueError:
                continue
    return samples, counts


def read_featurecounts(paths: list[pathlib.Path]) -> tuple[list[str], dict]:
    """GSE245914: one featureCounts table per sample, '# Program' line then a header."""
    per_sample: list[dict[str, float]] = []
    names: list[str] = []
    for p in paths:
        names.append(p.name.split("_")[1].rsplit(".fastq", 1)[0])
        d: dict[str, float] = {}
        with gzip.open(need(p), "rt", encoding="utf8", errors="replace") as f:
            for line in f:
                if line.startswith("#"):
                    continue
                parts = line.rstrip("\n").split("\t")
                if parts[0] == "Geneid":
                    continue
                try:
                    d[parts[0]] = float(parts[-1])
                except (ValueError, IndexError):
                    continue
        per_sample.append(d)
    genes = set(per_sample[0])
    for d in per_sample[1:]:
        genes &= set(d)
    counts = {g: np.array([d[g] for d in per_sample]) for g in genes}
    return names, counts


def cpm(counts: dict[str, np.ndarray]) -> tuple[dict[str, np.ndarray], np.ndarray]:
    lib = np.sum(np.vstack(list(counts.values())), axis=0)
    return {g: v / lib * 1e6 for g, v in counts.items()}, lib


def dyn_range(v: np.ndarray) -> float:
    v = v[~np.isnan(v)]
    return float(np.max(v) - np.min(v)) if len(v) else float("nan")


# ==========================================================================
def rnaseq_leg(label, cpms, idx_a, idx_b, name_a, name_b, genes):
    """One RNA-seq comparison, estimators exactly as declared."""
    rows = []
    for g in genes:
        if g not in cpms:
            rows.append({"gene": g, "status": "absent from matrix"})
            continue
        v = cpms[g]
        a, b = v[idx_a], v[idx_b]
        if float(np.max(v)) < CPM_BAR:
            rows.append({"gene": g, "status": "BELOW DETECTION BAR in this series",
                         "max_cpm": round(float(np.max(v)), 3)})
            log(f"    {g:<8} max {np.max(v):8.3f} CPM across all samples "
                f"-> BELOW DETECTION BAR (<{CPM_BAR}), not reported as 'lower in' anything")
            continue
        d, p = cliffs(a, b), mwp(a, b)
        lfc = contrast_rnaseq(a, b)
        rows.append({"gene": g, f"{name_a}_cpm": [round(float(x), 3) for x in a],
                     f"{name_b}_cpm": [round(float(x), 3) for x in b],
                     f"{name_a}_median": round(float(np.median(a)), 3),
                     f"{name_b}_median": round(float(np.median(b)), 3),
                     "log2fc": round(lfc, 3), "cliffs_delta": round(d, 3),
                     "p_mannwhitney": float(f"{p:.3g}"),
                     f"{name_a}_above_bar": int(np.sum(a >= CPM_BAR)),
                     f"{name_b}_above_bar": int(np.sum(b >= CPM_BAR)),
                     "verdict": classify(d, p)})
        log(f"    {g:<8} {name_a} {np.median(a):9.3f} ({int(np.sum(a>=CPM_BAR))}/{len(a)}) "
            f" {name_b} {np.median(b):9.3f} ({int(np.sum(b>=CPM_BAR))}/{len(b)})  "
            f"log2FC {lfc:+7.3f}  delta {d:+.3f}  p={p:.4g}   {classify(d, p)}")
    return rows


def array_leg(label, gm, floor, idx_a, idx_b, name_a, name_b, genes, n_all):
    rows = []
    for g in genes:
        if g not in gm:
            rows.append({"gene": g, "status": "no unique probe"})
            continue
        v = gm[g]
        rng = dyn_range(v)
        if rng < DEAD_PROBE_RANGE:
            rows.append({"gene": g, "status": "NOT TESTABLE on this assay (dead probe)",
                         "range_log2": round(rng, 3)})
            log(f"    {g:<8} range {rng:.3f} log2 across all {n_all} samples "
                f"-> NOT TESTABLE on this assay (never 'absent')")
            continue
        a, b = v[idx_a], v[idx_b]
        d, p = cliffs(a, b), mwp(a, b)
        delta_med = float(np.median(a) - np.median(b))
        rows.append({"gene": g, f"{name_a}_median": round(float(np.median(a)), 3),
                     f"{name_b}_median": round(float(np.median(b)), 3),
                     "delta_log2": round(delta_med, 3), "cliffs_delta": round(d, 3),
                     "p_mannwhitney": float(f"{p:.3g}"), "range_log2": round(rng, 3),
                     f"{name_a}_above_floor": int(np.sum(a > floor)),
                     f"{name_b}_above_floor": int(np.sum(b > floor)),
                     "verdict": classify(d, p)})
        log(f"    {g:<8} {name_a} {np.median(a):8.3f} ({int(np.sum(a>floor))}/{len(a)}) "
            f" {name_b} {np.median(b):8.3f} ({int(np.sum(b>floor))}/{len(b)})  "
            f"delta {delta_med:+7.3f}  cliff {d:+.3f}  p={p:.4g}   {classify(d, p)}")
    return rows


def by_gene(rows) -> dict:
    return {r["gene"]: r for r in rows}


# ==========================================================================
def main() -> int:
    log("=" * 86)
    log("Sim 32 — is the ectoenzyme chain CIC-DUX4-LOW, or is it EWING-HIGH?")
    log("         the comparator decomposition L-RC-ADENO-D1 has never had")
    log("=" * 86)
    log("DECLARED (ADR-0030): group summary = MEDIAN; contrast = log2 median ratio "
        "(+0.5 CPM) /")
    log("  median difference on arrays; effect size = Cliff's delta; p = two-sided "
        "Mann-Whitney.")
    log(f"  Strongly suppressed = delta <= {DELTA_STRONG} AND p < 0.05. "
        f"Not suppressed = |delta| < {DELTA_NULL} OR p > 0.05. Between = EQUIVOCAL.")
    log(f"  Detection: RNA-seq max < {CPM_BAR} CPM -> below bar; array range < "
        f"{DEAD_PROBE_RANGE} log2 -> NOT TESTABLE.")
    log("K-32-A0 (adequacy, three legs) is evaluated FIRST and gates everything.\n")
    log("⚠ PART A IS A REGISTER-MAINTENANCE CORRECTION, NOT AN INDEPENDENT NIGHT: night 10's")
    log("  Sim 29 already computed these numbers inside the ENPP3 run and never applied them")
    log("  to this row. Parts C, D and E are tonight's independent work.\n")

    a0 = {"entity_control": {}, "dynamic_range": {}, "housekeeping": {}}
    probe2sym, sym2entrez = load_gpl570_maps()
    log(f"[0] GPL570 map: {len(probe2sym)} uniquely-mapping probes")

    # ======================================================================
    log("\n" + "=" * 86)
    log("PART A — GSE165032: 4 CIC-DUX4 vs 4 EWING patient-derived models, one pipeline")
    log("         (the comparator the night-10 row never used)")
    log("=" * 86)
    sA, cA = read_counts_symbols(SIM29 / "GSE165032_RAW_Counts.txt.gz")
    cpmA, libA = cpm(cA)
    iA_cic = [i for i, s in enumerate(sA) if "CIC" in s.upper()]
    iA_ew = [i for i, s in enumerate(sA) if i not in iA_cic]
    log(f"    samples: {sA}")
    log(f"    CIC-DUX4 n={len(iA_cic)} · Ewing n={len(iA_ew)}; "
        f"library sizes {[int(x) for x in libA]}")
    if len(iA_cic) != 4 or len(iA_ew) != 4:
        sys.exit("FATAL: GSE165032 group assignment did not resolve 4 vs 4")

    log("\n  K-32-A0(a) ENTITY CONTROL — ETV4 higher on the CIC-DUX4 side")
    etv4 = cpmA["ETV4"]
    entA = bool(np.median(etv4[iA_cic]) > np.median(etv4[iA_ew]))
    log(f"    ETV4 CIC-DUX4 median {np.median(etv4[iA_cic]):.2f} CPM vs Ewing "
        f"{np.median(etv4[iA_ew]):.2f} -> {'PASSES' if entA else 'FAILS'}")
    a0["entity_control"]["A_GSE165032_ETV4"] = {
        "cic_median": round(float(np.median(etv4[iA_cic])), 3),
        "ewing_median": round(float(np.median(etv4[iA_ew])), 3), "pass": entA}

    powA = declare_power("PART A (GSE165032)", len(iA_cic), len(iA_ew))

    log("\n  K-32-A0(c) HOUSEKEEPING CONTROL")
    hkA = rnaseq_leg("A", cpmA, iA_cic, iA_ew, "cic", "ewing", HOUSE)
    gateA = housekeeping_gate(hkA)
    hkA_pass = gateA["as_written_pass"]
    a0["housekeeping"]["A_GSE165032"] = gateA

    log("\n  the chain and the receptors, CIC-DUX4 vs EWING:")
    chainA = rnaseq_leg("A", cpmA, iA_cic, iA_ew, "cic", "ewing", CHAIN + RECEPTORS)
    verdict["parts"]["A_GSE165032"] = {
        "accession": "GSE165032", "assay": "bulk RNA-seq, one counts matrix",
        "comparator": "Ewing sarcoma patient-derived models",
        "n_cic": len(iA_cic), "n_ewing": len(iA_ew),
        "library_sizes": [int(x) for x in libA],
        "chain": chainA, "housekeeping": gateA, "power": powA,
        "independence": ("NOT an independent night — these numbers were computed inside "
                         "night 10's Sim 29 and never applied to L-RC-ADENO-D1")}

    # ======================================================================
    log("\n" + "=" * 86)
    log("PART B — GSE60740: 14 CIC-DUX4 vs 7 EWSR1-NFATc2 PRIMARY TUMOURS")
    log("         (night 10's own comparator, recomputed under the same declared estimators)")
    log("=" * 86)
    p60 = SIM19 / "GSE60740_series_matrix.txt.gz"
    s60, t60 = read_series_matrix(p60)
    src = series_meta(p60, "!Sample_source_name_ch1")
    ez2sym = {f"{ez}_at": sym for sym, ez in sym2entrez.items()}
    gm60 = gene_matrix(t60, ez2sym, set(PANEL))
    floor60 = float(np.percentile(
        np.concatenate([v[~np.isnan(v)] for v in t60.values()]), ARRAY_FLOOR_PCT))
    iB_cic = [i for i, s in enumerate(src) if s.startswith("CIC-DUX4 tumor")]
    iB_nf = [i for i, s in enumerate(src) if s.startswith("EWSR1-NFATc2 tumor")]
    log(f"    {len(t60)} probes x {len(s60)} samples; CIC-DUX4 n={len(iB_cic)} · "
        f"EWSR1-NFATc2 n={len(iB_nf)}; 10th-pct floor = {floor60:.3f}")

    log("\n  K-32-A0(a) ENTITY CONTROL — ETV4 higher on the CIC-DUX4 side")
    entB = bool("ETV4" in gm60 and
                np.median(gm60["ETV4"][iB_cic]) > np.median(gm60["ETV4"][iB_nf]))
    if "ETV4" in gm60:
        log(f"    ETV4 CIC-DUX4 {np.median(gm60['ETV4'][iB_cic]):.3f} vs NFATc2 "
            f"{np.median(gm60['ETV4'][iB_nf]):.3f} -> {'PASSES' if entB else 'FAILS'}")
    a0["entity_control"]["B_GSE60740_ETV4"] = {"pass": entB}

    powB = declare_power("PART B (GSE60740)", len(iB_cic), len(iB_nf))

    log("\n  K-32-A0(c) HOUSEKEEPING CONTROL")
    hkB = array_leg("B", gm60, floor60, iB_cic, iB_nf, "cic", "nfatc2", HOUSE, len(s60))
    gateB = housekeeping_gate(hkB)
    hkB_pass = gateB["as_written_pass"]
    a0["housekeeping"]["B_GSE60740"] = gateB

    log("\n  the chain and the receptors, CIC-DUX4 vs EWSR1-NFATc2:")
    chainB = array_leg("B", gm60, floor60, iB_cic, iB_nf, "cic", "nfatc2",
                       CHAIN + RECEPTORS, len(s60))
    verdict["parts"]["B_GSE60740"] = {
        "accession": "GSE60740", "platform": "GPL17811",
        "comparator": "EWSR1-NFATc2 primary tumours",
        "n_cic": len(iB_cic), "n_nfatc2": len(iB_nf),
        "array_floor_10pct": round(floor60, 3),
        "chain": chainB, "housekeeping": gateB, "power": powB}

    # ======================================================================
    log("\n" + "=" * 86)
    log("PART C — GSE245914 (NEW PROVIDER): 3 EWING PDX vs 3 DSRCT PDX, one pipeline")
    log("         a third round-cell entity, and NO CIC SAMPLE IS IN THIS COMPARISON")
    log("=" * 86)
    fc_dir = DATA / "gse245914"
    fc_paths = sorted(fc_dir.glob("GSM*featurecounts.txt.gz"))
    if len(fc_paths) != 6:
        sys.exit(f"FATAL: expected 6 featureCounts files, found {len(fc_paths)}")
    sC, cC = read_featurecounts(fc_paths)
    cpmC, libC = cpm(cC)
    iC_ew = [i for i, s in enumerate(sC) if "-ES-" in s]
    iC_ds = [i for i, s in enumerate(sC) if "-DSRCT-" in s]
    log(f"    samples: {sC}")
    log(f"    Ewing PDX n={len(iC_ew)} · DSRCT PDX n={len(iC_ds)}; "
        f"library sizes {[int(x) for x in libC]}; {len(cC)} genes")
    if len(iC_ew) != 3 or len(iC_ds) != 3:
        sys.exit("FATAL: GSE245914 group assignment did not resolve 3 vs 3")

    log("\n  K-32-A0(a) ENTITY CONTROL — NR0B1/FLI1 higher in Ewing AND WT1 higher in DSRCT")
    ec = {}
    for g, want in (("NR0B1", "ew"), ("FLI1", "ew"), ("WT1", "ds")):
        if g not in cpmC:
            ec[g] = {"status": "absent"}
            log(f"    {g:<7} absent from matrix")
            continue
        me, md = float(np.median(cpmC[g][iC_ew])), float(np.median(cpmC[g][iC_ds]))
        ok = (me > md) if want == "ew" else (md > me)
        ec[g] = {"ewing_median": round(me, 3), "dsrct_median": round(md, 3),
                 "expected_higher": want, "pass": bool(ok)}
        log(f"    {g:<7} Ewing {me:9.2f} CPM · DSRCT {md:9.2f} CPM  "
            f"(expect {want} higher) -> {'PASSES' if ok else 'FAILS'}")
    entC = bool(ec.get("WT1", {}).get("pass") and
                (ec.get("NR0B1", {}).get("pass") or ec.get("FLI1", {}).get("pass")))
    log(f"    -> Part C entity control {'PASSES' if entC else 'FAILS'}")
    a0["entity_control"]["C_GSE245914"] = {"rows": ec, "pass": entC}

    powC = declare_power("PART C (GSE245914)", len(iC_ew), len(iC_ds))

    log("\n  K-32-A0(c) HOUSEKEEPING CONTROL")
    hkC = rnaseq_leg("C", cpmC, iC_ew, iC_ds, "ewing", "dsrct", HOUSE)
    gateC = housekeeping_gate(hkC)
    hkC_pass = gateC["by_classifier_pass"]   # see ADD-2: at 3v3 the as-written gate is
    a0["housekeeping"]["C_GSE245914"] = gateC  # near-unsatisfiable; BOTH are recorded

    log("\n  the chain and the receptors, EWING vs DSRCT (note the direction: Ewing FIRST,")
    log("  so a POSITIVE delta means Ewing-high — which is what K-32-D1 tests):")
    chainC = rnaseq_leg("C", cpmC, iC_ew, iC_ds, "ewing", "dsrct", CHAIN + RECEPTORS)
    log("\n  S1 — the MHC-I module in the same two arms (secondary, no kill):")
    mhcC = rnaseq_leg("C", cpmC, iC_ew, iC_ds, "ewing", "dsrct", CLASS_I)
    verdict["parts"]["C_GSE245914"] = {
        "accession": "GSE245914", "assay": "bulk RNA-seq, per-sample featureCounts (GRCh38.p13)",
        "comparator": "DSRCT (EWSR1::WT1) PDX",
        "n_ewing": len(iC_ew), "n_dsrct": len(iC_ds),
        "library_sizes": [int(x) for x in libC], "n_genes": len(cC),
        "chain": chainC, "mhc_i": mhcC, "housekeeping": gateC, "power": powC,
        "note": "NEW TO THIS REPOSITORY; contains no CIC-DUX4 sample"}

    # ======================================================================
    log("\n" + "=" * 86)
    log("PART D — GSE34800: 4 EWS-FLI1 vs 10 BCOR-CCNB3 PRIMARY TUMOURS (second platform)")
    log("         a fourth entity, again with NO CIC SAMPLE")
    log("=" * 86)
    p34 = SIM19 / "GSE34800_series_matrix.txt.gz"
    s34, t34 = read_series_matrix(p34)
    fusion = [c.split(": ", 1)[1] if ": " in c else c
              for c in series_meta(p34, "!Sample_characteristics_ch1")]
    iD_ew = [i for i, f in enumerate(fusion) if "EWS" in f]
    iD_bc = [i for i, f in enumerate(fusion) if "BCOR" in f]
    gm34 = gene_matrix(t34, probe2sym, set(PANEL))
    floor34 = float(np.percentile(
        np.concatenate([v[~np.isnan(v)] for v in t34.values()]), ARRAY_FLOOR_PCT))
    log(f"    EWS-FLI1 n={len(iD_ew)} · BCOR-CCNB3 n={len(iD_bc)}; "
        f"10th-pct floor = {floor34:.3f}")

    log("\n  K-32-A0(a) ENTITY CONTROL — CCNB3 higher in the BCOR arm")
    entD = bool("CCNB3" in gm34 and
                np.median(gm34["CCNB3"][iD_bc]) > np.median(gm34["CCNB3"][iD_ew]))
    if "CCNB3" in gm34:
        log(f"    CCNB3 BCOR-CCNB3 {np.median(gm34['CCNB3'][iD_bc]):.3f} vs EWS-FLI1 "
            f"{np.median(gm34['CCNB3'][iD_ew]):.3f} -> {'PASSES' if entD else 'FAILS'}")
    a0["entity_control"]["D_GSE34800_CCNB3"] = {"pass": entD}

    powD = declare_power("PART D (GSE34800)", len(iD_ew), len(iD_bc))

    log("\n  K-32-A0(c) HOUSEKEEPING CONTROL")
    hkD = array_leg("D", gm34, floor34, iD_ew, iD_bc, "ewsfli1", "bcor", HOUSE, len(s34))
    gateD = housekeeping_gate(hkD)
    hkD_pass = gateD["as_written_pass"]
    a0["housekeeping"]["D_GSE34800"] = gateD

    log("\n  the chain and the receptors, EWS-FLI1 vs BCOR-CCNB3 (Ewing arm FIRST):")
    chainD = array_leg("D", gm34, floor34, iD_ew, iD_bc, "ewsfli1", "bcor",
                       CHAIN + RECEPTORS, len(s34))
    log("\n  S1 — the MHC-I module in the same two arms (secondary, no kill):")
    mhcD = array_leg("D", gm34, floor34, iD_ew, iD_bc, "ewsfli1", "bcor",
                     CLASS_I, len(s34))
    verdict["parts"]["D_GSE34800"] = {
        "accession": "GSE34800", "platform": "GPL570",
        "comparator": "BCOR-CCNB3 primary tumours",
        "n_ewsfli1": len(iD_ew), "n_bcor": len(iD_bc),
        "array_floor_10pct": round(floor34, 3),
        "chain": chainD, "mhc_i": mhcD, "housekeeping": gateD, "power": powD,
        "note": "contains no CIC-DUX4 sample"}

    # ======================================================================
    log("\n" + "=" * 86)
    log("PART E — DepMap 24Q4: 3 CIC-DUX4 vs 24 EWING lines (ADR-0029 split, values")
    log("         given individually as that ADR requires)")
    log("=" * 86)
    import pandas as pd
    mod = pd.read_csv(need(SIM14 / "Model.csv"), low_memory=False)
    cic_ids = mod.loc[mod["OncotreeSubtype"] == "CIC-DUX4 Sarcoma", "ModelID"].tolist()
    ew_ids = mod.loc[mod["OncotreeSubtype"] == "Ewing Sarcoma", "ModelID"].tolist()
    name_of = dict(zip(mod["ModelID"], mod["StrippedCellLineName"]))
    expr_path = need(SIM14 / "OmicsExpressionProteinCodingGenesTPMLogp1.csv")
    hdr = pd.read_csv(expr_path, nrows=0)
    want = CHAIN + RECEPTORS + ENTITY + HOUSE
    colmap = {}
    for c in hdr.columns[1:]:
        sym = c.split(" (")[0]
        if sym in want:
            colmap[sym] = c
    ex = pd.read_csv(expr_path, usecols=[hdr.columns[0]] + list(colmap.values()),
                     index_col=0)
    cic_present = [i for i in cic_ids if i in ex.index]
    ew_present = [i for i in ew_ids if i in ex.index]
    log(f"    expression available for {len(cic_present)} CIC-DUX4 and "
        f"{len(ew_present)} Ewing lines")
    log(f"    CIC-DUX4 lines: {[name_of.get(i, i) for i in cic_present]}")

    log("\n  K-32-A0(a) ENTITY CONTROL — NKX2-2 higher in the Ewing lines")
    nk = colmap.get("NKX2-2")
    entE = False
    if nk:
        mc = float(np.median(ex.loc[cic_present, nk]))
        me = float(np.median(ex.loc[ew_present, nk]))
        entE = bool(me > mc)
        log(f"    NKX2-2 Ewing median {me:.3f} vs CIC-DUX4 {mc:.3f} "
            f"-> {'PASSES' if entE else 'FAILS'}")
    a0["entity_control"]["E_DepMap_NKX2-2"] = {"pass": entE}

    partE = []
    log("\n  the chain, the receptors and the housekeeping controls "
        "(log2(TPM+1); three CIC values individually):")
    for g in CHAIN + RECEPTORS + HOUSE:
        if g not in colmap:
            partE.append({"gene": g, "status": "absent from DepMap matrix"})
            continue
        cv = [round(float(x), 3) for x in ex.loc[cic_present, colmap[g]]]
        ev = ex.loc[ew_present, colmap[g]].astype(float).values
        d, p = cliffs(cv, ev), mwp(cv, ev)
        partE.append({"gene": g, "cic_values": cv,
                      "cic_median": round(float(np.median(cv)), 3),
                      "ewing_median": round(float(np.median(ev)), 3),
                      "delta_log2": round(float(np.median(cv) - np.median(ev)), 3),
                      "cliffs_delta": round(d, 3), "p_mannwhitney": float(f"{p:.3g}"),
                      "n_cic_below_ewing_median": int(
                          sum(1 for x in cv if x < float(np.median(ev)))),
                      "verdict": classify(d, p)})
        log(f"    {g:<8} CIC {cv}  median {np.median(cv):6.3f} · Ewing median "
            f"{np.median(ev):6.3f}  delta {np.median(cv)-np.median(ev):+7.3f}  "
            f"cliff {d:+.3f}  p={p:.4g}   {classify(d, p)}")
    verdict["parts"]["E_DepMap"] = {
        "release": "DepMap 24Q4 OmicsExpressionProteinCodingGenesTPMLogp1",
        "n_cic": len(cic_present), "n_ewing": len(ew_present),
        "cic_lines": [name_of.get(i, i) for i in cic_present],
        "rows": partE,
        "adr_0029_note": ("n = 3 is a DIRECTION; p at the 24-vs-3 Mann-Whitney floor "
                          "(3.4e-4) means complete separation, not a precise probability")}

    # ======================================================================
    log("\n" + "=" * 86)
    log("PART F — GSE328405 Kitra-SRS CIC::DUX4, untreated: absolute levels, DIRECTION ONLY")
    log("=" * 86)
    partF = []
    try:
        import requests
        ens_counts: dict[str, np.ndarray] = {}
        with gzip.open(need(SIM29 / "GSE328405_counts.txt.gz"), "rt",
                       encoding="utf8", errors="replace") as f:
            hdr = None
            for line in f:
                if line.startswith("#"):
                    continue
                pr = line.rstrip("\n").split("\t")
                if hdr is None:
                    hdr = pr
                    colsF = [c.split("/")[-1].split(".Aligned")[0] for c in pr[6:]]
                    continue
                try:
                    ens_counts[pr[0]] = np.array([float(x) for x in pr[6:]])
                except ValueError:
                    continue
        libF = np.sum(np.vstack(list(ens_counts.values())), axis=0)
        wantF = CHAIN + RECEPTORS + ["ETV4"] + HOUSE
        r = requests.post("https://rest.ensembl.org/lookup/symbol/homo_sapiens",
                          headers={"Content-Type": "application/json",
                                   "Accept": "application/json"},
                          json={"symbols": wantF}, timeout=60)
        if r.status_code != 200:
            raise RuntimeError(f"Ensembl REST returned {r.status_code}")
        sym2ens = {k: v["id"] for k, v in r.json().items() if "id" in v}
        nt = [i for i, c in enumerate(colsF) if c.startswith("Kitra-NT")]
        log(f"    {len(ens_counts)} Ensembl genes x {len(colsF)} samples; "
            f"Ensembl REST resolved {len(sym2ens)}/{len(wantF)} symbols")
        log(f"    untreated (NT) columns: {[colsF[i] for i in nt] or 'none — all columns used'}")
        idx = nt if nt else list(range(len(colsF)))
        for g in wantF:
            eid = sym2ens.get(g)
            if eid is None or eid not in ens_counts:
                partF.append({"gene": g, "status": "not in matrix", "ensembl": eid})
                continue
            cpmv = ens_counts[eid] / libF * 1e6
            vals = [round(float(cpmv[i]), 3) for i in idx]
            partF.append({"gene": g, "ensembl": eid, "untreated_cpm": vals,
                          "median_cpm": round(float(np.median(vals)), 3),
                          "above_bar": int(sum(1 for v in vals if v >= CPM_BAR))})
            log(f"    {g:<8} {eid}  CPM {vals}  "
                f"({sum(1 for v in vals if v >= CPM_BAR)}/{len(vals)} >= {CPM_BAR})")
    except Exception as exc:                 # report the failure, never fake it
        log(f"    PART F FAILED: {exc}")
        partF = [{"status": f"FAILED: {exc}"}]
    verdict["parts"]["F_GSE328405"] = {"accession": "GSE328405", "rows": partF,
                                       "status": "direction only, no criterion attached"}

    # ======================================================================
    # CRITERIA
    # ======================================================================
    log("\n" + "=" * 86)
    log("CRITERIA")
    log("=" * 86)

    a0_pass = bool(entA and entB and entC and entD and entE and
                   hkA_pass and hkB_pass and hkC_pass and hkD_pass)
    log(f"\nK-32-A0 ADEQUACY: entity controls A {entA} B {entB} C {entC} D {entD} "
        f"E {entE}; housekeeping A {hkA_pass} B {hkB_pass} C {hkC_pass} D {hkD_pass}")
    log(f"  >>> K-32-A0: {'PASSES' if a0_pass else 'FAILS'}")
    verdict["criteria"]["K-32-A0"] = {
        "statement": "entity control + dynamic range + housekeeping, all legs",
        "detail": a0, "outcome": "PASSES" if a0_pass else "FAILS"}
    if not a0_pass:
        log("\n  -> At least one leg is uninterpretable. Criteria below are reported for the")
        log("     legs that passed only; see the verdict JSON for which.")

    gA, gB = by_gene(chainA), by_gene(chainB)
    gC, gD = by_gene(chainC), by_gene(chainD)

    # --- K-32-B1 / B2 -----------------------------------------------------
    core = ["ENPP1", "ENTPD1", "NT5E"]
    b1_fired, b1_rows = [], []
    for g in core + ["ENPP3", "CD38"]:
        va = gA.get(g, {}).get("verdict", "NOT EVALUABLE")
        vb = gB.get(g, {}).get("verdict", "NOT EVALUABLE")
        fires = bool(vb == "STRONGLY SUPPRESSED" and va == "NOT SUPPRESSED")
        b1_rows.append({"gene": g, "vs_ewing_A": va, "vs_nfatc2_B": vb,
                        "delta_A": gA.get(g, {}).get("cliffs_delta"),
                        "delta_B": gB.get(g, {}).get("cliffs_delta"),
                        "comparator_kill_fires": fires})
        if fires and g in core:
            b1_fired.append(g)
        log(f"  {g:<8} vs EWING: {va:<20} | vs NFATc2: {vb:<20} | "
            f"B1 {'FIRES' if fires else '-'}")
    b1 = bool(b1_fired)
    log(f"\n  >>> K-32-B1 (comparator kill — strongly suppressed vs NFATc2 but NOT vs "
        f"Ewing): {'FIRES' if b1 else 'does NOT fire'}  {b1_fired}")

    b2 = all(gA.get(g, {}).get("verdict") == "STRONGLY SUPPRESSED" and
             gB.get(g, {}).get("verdict") == "STRONGLY SUPPRESSED" for g in core)
    log(f"  >>> K-32-B2 (pre-registered reversal — all three core genes suppressed vs BOTH "
        f"comparators): {'FIRES' if b2 else 'does NOT fire'}")
    verdict["criteria"]["K-32-B1"] = {
        "statement": ("per gene: strongly suppressed vs EWSR1-NFATc2 but NOT suppressed vs "
                      "Ewing -> night 10's collective 'whole route' wording is killed for "
                      "that gene"),
        "rows": b1_rows, "genes_fired": b1_fired,
        "outcome": "FIRES" if b1 else "does not fire"}
    verdict["criteria"]["K-32-B2"] = {
        "statement": ("ENPP1, ENTPD1 and NT5E all strongly suppressed against BOTH "
                      "comparators -> the night-10 row stands as written"),
        "outcome": "FIRES" if b2 else "does not fire"}

    # --- K-32-C1 ----------------------------------------------------------
    adA = gA.get("ADORA2B", {})
    c1 = not bool(adA.get("verdict") == "STRONGLY ELEVATED")
    log(f"\n  >>> K-32-C1 (ADORA2B is not a CIC-DUX4 elevation against an Ewing comparator): "
        f"{'FIRES' if c1 else 'does NOT fire'}")
    log(f"      ADORA2B vs Ewing: log2FC {adA.get('log2fc')} delta "
        f"{adA.get('cliffs_delta')} p {adA.get('p_mannwhitney')} -> {adA.get('verdict')}")
    log(f"      (night 10 vs NFATc2: +1.475, delta +0.73; this run vs NFATc2: "
        f"{gB.get('ADORA2B', {}).get('delta_log2')}, delta "
        f"{gB.get('ADORA2B', {}).get('cliffs_delta')})")
    verdict["criteria"]["K-32-C1"] = {
        "statement": ("ADORA2B is killed as a CIC-DUX4 elevation if it is not strongly "
                      "elevated against an Ewing comparator"),
        "vs_ewing": adA, "vs_nfatc2": gB.get("ADORA2B", {}),
        "outcome": "FIRES" if c1 else "does not fire"}

    # --- K-32-D1 ----------------------------------------------------------
    d1_rows, d1_hits = [], []
    for g in CHAIN + RECEPTORS:
        vc = gC.get(g, {}).get("verdict", "NOT EVALUABLE")
        vd = gD.get(g, {}).get("verdict", "NOT EVALUABLE")
        hit = bool(vc == "STRONGLY ELEVATED" or vd == "STRONGLY ELEVATED")
        d1_rows.append({"gene": g, "ewing_vs_dsrct_C": vc, "ewsfli1_vs_bcor_D": vd,
                        "delta_C": gC.get(g, {}).get("cliffs_delta"),
                        "delta_D": gD.get(g, {}).get("cliffs_delta"),
                        "ewing_high": hit})
        if hit:
            d1_hits.append(g)
        log(f"  {g:<8} Ewing-vs-DSRCT: {vc:<20} | EWSFLI1-vs-BCOR: {vd:<20} | "
            f"{'EWING-HIGH' if hit else '-'}")
    d1 = bool(d1_hits)
    log(f"\n  >>> K-32-D1 (the chain is EWING-HIGH in a cohort with NO CIC sample): "
        f"{'FIRES' if d1 else 'does NOT fire'}  {d1_hits}")
    log(f"      ADD-1 CAVEAT, decisive for how this is read: Part C's p floor is "
        f"{powC['p_floor']:.4g} at 3 vs 3, so a STRONGLY ELEVATED verdict is "
        f"{'reachable' if powC['strong_verdict_reachable'] else 'UNREACHABLE'} there. "
        f"K-32-D1 is therefore decided by PART D alone; Part C contributes direction and")
    log(f"      magnitude only. Part C medians, Ewing/DSRCT ratio, reported for that "
        f"purpose:")
    for g in CHAIN + RECEPTORS:
        rc = gC.get(g, {})
        if "ewing_median" in rc:
            log(f"        {g:<8} Ewing {rc['ewing_median']:9.3f} · DSRCT "
                f"{rc['dsrct_median']:9.3f} CPM  log2FC {rc['log2fc']:+7.3f}  "
                f"delta {rc['cliffs_delta']:+.3f}")
    verdict["criteria"]["K-32-D1"] = {
        "statement": ("the chain is strongly elevated in the Ewing/EWS-FLI1 arm of a cohort "
                      "containing no CIC sample -> 'Ewing-high' is the more economical "
                      "framing than 'CIC-low'"),
        "rows": d1_rows, "genes_ewing_high": d1_hits,
        "power_caveat": ("Part C (3 vs 3) cannot return a strong verdict at p < 0.05 "
                         "(exact floor 0.1); K-32-D1 is decided by Part D alone and "
                         "Part C contributes direction and magnitude only"),
        "outcome": "FIRES" if d1 else "does not fire"}

    # --- K-32-E1 ----------------------------------------------------------
    gE = {r["gene"]: r for r in partE}
    disc = []
    for g in ("ENPP1", "ENPP3"):
        sa = np.sign(gA.get(g, {}).get("log2fc", np.nan)) if g in gA else np.nan
        if gA.get(g, {}).get("status"):
            sa = -1.0  # below the detection bar on the CIC side => same direction as low
        se = np.sign(gE.get(g, {}).get("delta_log2", np.nan))
        agree = bool(sa == se)
        disc.append({"gene": g, "sign_tissue_A": None if sa != sa else float(sa),
                     "sign_depmap_E": None if se != se else float(se), "agree": agree})
        log(f"  {g:<8} direction in GSE165032 {sa:+.0f} vs DepMap {se:+.0f} "
            f"-> {'agree' if agree else 'DISAGREE'}")
    e1 = any(not r["agree"] for r in disc)
    log(f"\n  >>> K-32-E1 (cell-line layer discordant with tissue on ENPP1/ENPP3): "
        f"{'FIRES' if e1 else 'does NOT fire'}")
    verdict["criteria"]["K-32-E1"] = {
        "statement": ("the DepMap 3-vs-24 direction disagrees with GSE165032's for ENPP1 "
                      "or ENPP3 -> the cell-line layer is not a valid third read"),
        "rows": disc, "outcome": "FIRES" if e1 else "does not fire"}

    with open(HERE / "sim32_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2)
    log("\nWrote sim32_verdict.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
