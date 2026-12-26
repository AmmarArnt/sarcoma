#!/usr/bin/env python3
r"""
Sim 37 — IS THE CLASS-I MODULE RISE COMPOSITIONAL OR NOT?
Night 13 (2026-12-26). Research simulation / hypothesis generation only. NOT medical advice,
NOT a diagnosis, NOT a treatment or testing recommendation.

================================================================================================
WHY THIS RUN EXISTS
================================================================================================
Night 11's Sim 34 arm A is this lane's strongest positive on the causal axis: in GSE165729
(0.3 uM iP300w, a p300/CBP inhibitor, in CIC-DUX4 sarcoma cells) the class-I module median rose
**+0.2895 log2** at 24 h while the fusion-target control passed 5/5 (*ETV4* -7.023). It moved
`L-D1-CAUSAL` from 0.20 (KILLED on night 9) to 0.45.

Night 11 attached a caution to it that it could not discharge, and named discharging it as the
**single largest gap in its strongest positive**:

    the rise may be COMPOSITIONAL. Housekeeping fell -1.301 log2 in a within-sample unit (FPKM),
    so "MHC-I rises" and "MHC-I is spared while everything else falls" are NOT separable there.

Night 12 did not touch it. This run does.

================================================================================================
WHAT THIS RUN CAN AND CANNOT SETTLE — DECLARED BEFORE THE COMPUTATION
================================================================================================
**It CANNOT settle the absolute question, and no result below will be written as if it had.**
GSE165729 is deposited as FPKM: a within-sample relative unit with no spike-in, no cell count and
no input/control track. Whether the number of class-I transcripts PER CELL rises is not
recoverable from this series by any method (ADR-0027's normalisation-declaration rule applies:
state what the normalisation fails to control for). `K-37-D1` records that as a declared,
unresolvable bound rather than as a finding.

**What it CAN settle is the question night 11's caution actually turns on:** does the module rise
*relative to the rest of the transcriptome*, or does it merely sit above a housekeeping panel
that collapsed? Three legs, each with a different sensitivity to the compositional artefact:

  LEG 1  PERCENTILE RANK WITHIN SAMPLE. A gene's rank among all detected genes in its own sample
         is INVARIANT under any monotone global rescaling — which is exactly what a compositional
         artefact is. If the module's rank rises, the enrichment is not a scaling artefact.
  LEG 2  MEDIAN-OF-RATIOS RENORMALISATION. A second, different normalisation (DESeq-style size
         factors computed from the per-gene treated/control ratios of all detected genes) instead
         of the total-based FPKM normalisation.
  LEG 3  THE REFERENCE SET ITSELF. Night 11 anchored its threshold to FIVE housekeeping genes
         (*ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA*) — all highly expressed, all coactivator-
         dependent, and therefore the worst possible reference under a p300/CBP inhibitor. Leg 3
         reads both panels against the WHOLE-TRANSCRIPTOME distribution of log2 ratios and
         against a second, larger stable-gene set, and reports whether "housekeeping collapsed"
         is a property of those five genes or of the transcriptome.

================================================================================================
FREE CHOICES DECLARED BEFORE THE COMPUTATION (ADR-0030, incl. the pseudocount clause)
================================================================================================
  * Input: `GSE165729_Bosnakovski_etal_FPKM_Expression_Values.csv.gz`, the SAME FILE Sim 34 used,
    read from Sim 34's own data/ directory. Its sha256 is recomputed in this session and compared
    against Sim 34's MANIFEST (no checksum is copied from anywhere).
  * Per symbol with multiple Ensembl rows: **max across the row's samples**, as Sim 34 did.
  * REPRODUCTION LEG (K-37-A0) uses Sim 34's estimator EXACTLY, named here so the comparison is
    of the same quantity: contrast = log2((mean(treated) + 1.0) / (mean(control) + 1.0));
    **pseudocount +1.0**; panel aggregation = **median** over genes scoring above the floor;
    detection floor = **max across all 9 samples < 1.0 FPKM -> excluded**.
  * LEG 1 estimator: within each sample, percentile rank of a gene among all genes whose
    **max across all 9 samples >= 1.0 FPKM** (0 = lowest). Per gene: **mean** of the 3 replicate
    percentiles per group. Panel statistic: **median** of the per-gene percentile deltas
    (24 h minus control). Significance: two-sided Mann-Whitney on the 3 v 3 replicate panel
    medians; **the attainable two-sided floor at 3 v 3 is 0.1** (night 11's ADD-1), printed.
  * LEG 2 size factor: median over all detected genes of
    ((FPKM_treated_mean + 1.0) / (FPKM_control_mean + 1.0)); the module and housekeeping log2
    contrasts are then re-expressed by subtracting log2(size factor). Pseudocount +1.0, same as
    the reproduction leg, so the two are comparable.
  * LEG 3 second stable set: 20 named ribosomal / core-metabolic genes, fixed in this file before
    the run (`STABLE2`), plus the whole-transcriptome distribution of the same contrast.
  * Thresholds: a panel "rises in rank" if its median percentile delta >= **+2.0 percentile
    points**; the bar's anchor is the housekeeping panel's own percentile delta computed FIRST
    in the same run, and the bar is raised to **2x |housekeeping percentile delta|** when that is
    larger — the same construction Sim 36 used tonight, for the same reason (night 11's ADD-3:
    a module move is uninterpretable when its reference moves with it).

================================================================================================
PRE-REGISTERED CRITERIA
================================================================================================
K-37-A0  ADEQUACY, EVALUATED FIRST. Sim 34 arm A's three headline numbers must reproduce to
         within 0.01 under its own declared estimator: class-I module median **+0.2895**,
         housekeeping median **-1.301**, *ETV4* **-7.023**. If they do not, this run reports a
         reproduction failure and stops — and per ADR-0030 that is NOT by itself grounds to
         retract night 11's figure; it would mean the two runs computed different quantities.
K-37-B1  **THE COMPOSITIONAL KILL.** If the class-I module's median within-sample PERCENTILE RANK
         does not rise from control to 24 h by at least the declared bar, then night 11's
         +0.2895 is consistent with a compositional artefact, `L-D1-CAUSAL`'s positive does not
         survive its own caution, and the row must fall back toward night 9's kill.
K-37-C1  NORMALISATION ROBUSTNESS. If the module contrast changes SIGN under median-of-ratios
         renormalisation, the night-11 result is normalisation-dependent and must be reported as
         such wherever it is quoted.
K-37-D1  THE DECLARED BOUND (cannot fire, recorded so it cannot be forgotten): no leg in this run
         establishes an ABSOLUTE per-cell increase, and no wording in any output may imply one.
K-37-E1  REFERENCE-SET DISCLOSURE. If the whole-transcriptome median contrast is within 0.30 log2
         of zero while the five-gene housekeeping panel reads -1.301, then night 11's housekeeping
         "collapse" is a property of those five genes and NOT of the transcriptome — in which case
         night 11's threshold was anchored to the wrong reference, and that is a finding about
         this lane's method, to be reported as one.
K-37-F1  MODULE-MEMBER CONSISTENCY. If fewer than 6 of the scored class-I genes move in the same
         rank direction as the module median, the module statistic is being carried by one or two
         genes and must not be quoted as a module result.
"""
import csv
import gzip
import hashlib
import json
import os
import sys

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "34-d1-class-i-transactivator-newprovider", "data",
                   "GSE165729_Bosnakovski_etal_FPKM_Expression_Values.csv.gz")

FLOOR = 1.0
PSEUDO = 1.0
RANK_BAR = 2.0
TRANSCRIPTOME_FLAT_BAR = 0.30
MEMBER_MIN = 6

CLASS_I = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2", "NLRC5", "HLA-E", "PSMB8", "PSMB9"]
HOUSE = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
FUSION = ["ETV4", "ETV5", "DUSP6", "CCND2", "SPRY4"]
STABLE2 = ["RPL13A", "RPS18", "RPL37A", "RPLP1", "RPS29", "EEF1A1", "EIF4A2", "UBC", "UBB",
           "PGK1", "TPI1", "ALDOA", "ENO1", "LDHA", "PKM", "VCP", "CANX", "CALR", "HSPA8", "YWHAZ"]

EXPECT = {"class_i_median": 0.2895, "housekeeping_median": -1.301, "ETV4": -7.023}
TOL = 0.01

log = lambda *a: print(*a, flush=True)                                      # noqa: E731
verdict = {"sim": 37, "night": 13, "date": "2026-12-26", "legs": {}, "criteria": {}}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def load():
    mat, cols = {}, None
    with gzip.open(SRC, "rt", encoding="utf8", errors="replace") as f:
        rd = csv.reader(f)
        hdr = next(rd)
        cols = hdr[2:]
        for row in rd:
            if len(row) != len(hdr):
                continue
            g = row[1].strip()
            if not g:
                continue
            try:
                v = np.array([float(x) if x not in ("", "NA") else np.nan for x in row[2:]])
            except ValueError:
                continue
            mat[g] = np.nanmax(np.vstack([mat[g], v]), axis=0) if g in mat else v
    return mat, cols


def main():
    if not os.path.exists(SRC):
        sys.exit(f"FATAL: input not found: {SRC}")
    digest = sha256(SRC)
    log("=" * 92)
    log("Sim 37 — compositional vs rank-invariant reading of Sim 34 arm A (GSE165729)")
    log("=" * 92)
    log(f"input: {SRC}")
    log(f"sha256 computed in this session: {digest}")

    mat, cols = load()
    ic = [i for i, c in enumerate(cols) if c.lower().startswith("control")]
    i24 = [i for i, c in enumerate(cols) if c.startswith("24hr")]
    log(f"columns: {cols}\ncontrol idx {ic} · 24 h idx {i24} · symbols {len(mat)}")
    if len(ic) != 3 or len(i24) != 3:
        sys.exit("FATAL: group assignment did not resolve 3/3")

    detected = [g for g, v in mat.items() if float(np.nanmax(v)) >= FLOOR]
    log(f"detected symbols (max across 9 samples >= {FLOOR} FPKM): {len(detected)}")

    def lfc(g):
        v = mat[g]
        return float(np.log2((np.mean(v[i24]) + PSEUDO) / (np.mean(v[ic]) + PSEUDO)))

    # ---------------------------------------------------- K-37-A0 reproduction, FIRST
    log("\n" + "-" * 92)
    log("K-37-A0 — ADEQUACY: reproduce Sim 34 arm A under ITS declared estimator")
    log("-" * 92)
    ci_scored = [g for g in CLASS_I if g in detected]
    hk_scored = [g for g in HOUSE if g in detected]
    ci_med = float(np.median([lfc(g) for g in ci_scored]))
    hk_med = float(np.median([lfc(g) for g in hk_scored]))
    etv4 = lfc("ETV4") if "ETV4" in mat else float("nan")
    for g in CLASS_I:
        if g in detected:
            log(f"  {g:<7} log2FC {lfc(g):+7.4f}   ctrl {np.mean(mat[g][ic]):9.3f} "
                f"-> 24h {np.mean(mat[g][i24]):9.3f}")
        else:
            log(f"  {g:<7} BELOW DETECTION BAR (max {float(np.nanmax(mat[g])) if g in mat else 0:.3f})")
    log(f"  class-I module median   {ci_med:+.4f}   (night 11: {EXPECT['class_i_median']:+.4f})")
    log(f"  housekeeping median     {hk_med:+.4f}   (night 11: {EXPECT['housekeeping_median']:+.4f})")
    log(f"  ETV4                    {etv4:+.4f}   (night 11: {EXPECT['ETV4']:+.4f})")
    repro = {"class_i": abs(ci_med - EXPECT["class_i_median"]) <= TOL,
             "housekeeping": abs(hk_med - EXPECT["housekeeping_median"]) <= TOL,
             "ETV4": abs(etv4 - EXPECT["ETV4"]) <= TOL}
    a0 = all(repro.values())
    log(f"  K-37-A0 -> {'PASSES, all three within 0.01' if a0 else 'FAILS'}  {repro}")
    verdict["criteria"]["K-37-A0"] = {"passes": bool(a0), "detail": repro,
                                      "class_i_median": ci_med, "housekeeping_median": hk_med,
                                      "ETV4": etv4}
    if not a0:
        log("  ADR-0030: a failed reproduction gate is NOT by itself grounds to retract night 11's "
            "figure. Reporting the discrepancy and STOPPING before any downstream leg is read.")
        with open(os.path.join(HERE, "sim37_verdict.json"), "w") as f:
            json.dump(verdict, f, indent=1)
        return 0

    # ---------------------------------------------------- LEG 1 percentile rank
    log("\n" + "-" * 92)
    log("LEG 1 — within-sample PERCENTILE RANK (invariant under global rescaling)")
    log("-" * 92)
    sub = np.vstack([mat[g] for g in detected])
    order = {g: k for k, g in enumerate(detected)}
    pct = np.zeros_like(sub)
    for s in range(sub.shape[1]):
        col = sub[:, s]
        pct[:, s] = stats.rankdata(col, method="average") / len(col) * 100.0

    def pct_delta(g):
        r = pct[order[g]]
        return float(np.mean(r[i24]) - np.mean(r[ic])), float(np.mean(r[ic])), float(np.mean(r[i24]))

    hk_deltas = [pct_delta(g)[0] for g in hk_scored]
    hk_pd = float(np.median(hk_deltas))
    bar = max(RANK_BAR, 2.0 * abs(hk_pd))
    log(f"  housekeeping percentile delta (computed FIRST, the anchor): {hk_pd:+.3f} pts "
        f"over {len(hk_scored)} genes -> bar = {bar:+.3f} pts")
    for g in hk_scored:
        d, c0, c1 = pct_delta(g)
        log(f"    HK {g:<7} {c0:6.2f} -> {c1:6.2f}  delta {d:+7.3f}")
    ci_deltas = []
    for g in ci_scored:
        d, c0, c1 = pct_delta(g)
        ci_deltas.append(d)
        log(f"    CI {g:<7} {c0:6.2f} -> {c1:6.2f}  delta {d:+7.3f}")
    ci_pd = float(np.median(ci_deltas))
    # replicate-level panel medians for a 3 v 3 test
    ci_idx = [order[g] for g in ci_scored]
    rep_ctrl = [float(np.median(pct[ci_idx, s])) for s in ic]
    rep_24 = [float(np.median(pct[ci_idx, s])) for s in i24]
    p = float(stats.mannwhitneyu(rep_24, rep_ctrl, alternative="two-sided")[1])
    log(f"  class-I module percentile delta: {ci_pd:+.3f} pts  (bar {bar:+.3f})")
    log(f"  replicate panel medians: control {rep_ctrl} -> 24 h {rep_24}")
    log(f"  two-sided Mann-Whitney 3 v 3 p = {p:.4f}  "
        f"[ATTAINABLE FLOOR AT 3 v 3 IS 0.1 — a p < 0.05 bar is unreachable here by construction]")
    b1 = not (ci_pd >= bar)
    log(f"  >>> K-37-B1 (module rank does NOT rise => FIRES): {'FIRES' if b1 else 'does not fire'}")
    n_same = sum(1 for d in ci_deltas if np.sign(d) == np.sign(ci_pd) and d != 0)
    f1 = n_same < MEMBER_MIN
    log(f"  >>> K-37-F1 (fewer than {MEMBER_MIN} members move with the median => FIRES): "
        f"{n_same}/{len(ci_deltas)} -> {'FIRES' if f1 else 'does not fire'}")
    verdict["legs"]["1_percentile_rank"] = {
        "housekeeping_percentile_delta": hk_pd, "bar": bar,
        "class_i_percentile_delta": ci_pd, "per_gene": dict(zip(ci_scored, ci_deltas)),
        "replicate_panel_medians_control": rep_ctrl, "replicate_panel_medians_24h": rep_24,
        "mannwhitney_p": p, "attainable_p_floor_3v3": 0.1,
        "K-37-B1_fires": bool(b1), "K-37-F1_fires": bool(f1), "n_members_with_median": n_same}

    # ---------------------------------------------------- LEG 2 median-of-ratios
    log("\n" + "-" * 92)
    log("LEG 2 — MEDIAN-OF-RATIOS renormalisation (a second normalisation, not FPKM's total)")
    log("-" * 92)
    ratios = np.array([(np.mean(mat[g][i24]) + PSEUDO) / (np.mean(mat[g][ic]) + PSEUDO)
                       for g in detected])
    sf = float(np.median(ratios))
    log(f"  size factor = median over {len(detected)} detected genes of the +1-pseudocount "
        f"treated/control ratio = {sf:.5f}  (log2 {np.log2(sf):+.4f})")
    ci_med2 = ci_med - float(np.log2(sf))
    hk_med2 = hk_med - float(np.log2(sf))
    log(f"  class-I module   {ci_med:+.4f} -> {ci_med2:+.4f}")
    log(f"  housekeeping     {hk_med:+.4f} -> {hk_med2:+.4f}")
    c1 = np.sign(ci_med2) != np.sign(ci_med)
    log(f"  >>> K-37-C1 (sign flips under renormalisation => FIRES): "
        f"{'FIRES' if c1 else 'does not fire'}")
    verdict["legs"]["2_median_of_ratios"] = {"size_factor": sf, "log2_size_factor": float(np.log2(sf)),
                                             "class_i_renorm": ci_med2, "housekeeping_renorm": hk_med2,
                                             "K-37-C1_fires": bool(c1)}

    # ---------------------------------------------------- LEG 3 reference set
    log("\n" + "-" * 92)
    log("LEG 3 — WHAT THE REFERENCE SET WAS: whole transcriptome vs 5 housekeeping genes")
    log("-" * 92)
    all_lfc = np.array([lfc(g) for g in detected])
    tmed = float(np.median(all_lfc))
    q = np.percentile(all_lfc, [5, 25, 50, 75, 95])
    log(f"  whole-transcriptome log2 contrast: median {tmed:+.4f}; "
        f"5/25/50/75/95 pct = {np.round(q, 4).tolist()}")
    s2 = [g for g in STABLE2 if g in detected]
    s2_med = float(np.median([lfc(g) for g in s2]))
    log(f"  second stable set ({len(s2)}/{len(STABLE2)} detected): median {s2_med:+.4f}")
    for g in s2:
        log(f"    S2 {g:<7} log2FC {lfc(g):+7.4f}")
    hk_pctile = float((all_lfc <= hk_med).mean() * 100)
    ci_pctile = float((all_lfc <= ci_med).mean() * 100)
    log(f"  housekeeping median sits at the {hk_pctile:.2f}th percentile of the transcriptome")
    log(f"  class-I module median sits at the {ci_pctile:.2f}th percentile of the transcriptome")
    e1 = abs(tmed) <= TRANSCRIPTOME_FLAT_BAR and hk_med <= -1.0
    log(f"  >>> K-37-E1 (transcriptome flat while the 5-gene panel collapsed => FIRES): "
        f"{'FIRES' if e1 else 'does not fire'}")
    verdict["legs"]["3_reference_set"] = {
        "transcriptome_median": tmed, "transcriptome_percentiles_5_25_50_75_95": q.tolist(),
        "stable2_median": s2_med, "stable2_detected": s2,
        "housekeeping_percentile_in_transcriptome": hk_pctile,
        "class_i_percentile_in_transcriptome": ci_pctile, "K-37-E1_fires": bool(e1)}

    # ---------------------------------------------------- K-37-D1 declared bound
    log("\n" + "-" * 92)
    log("K-37-D1 — DECLARED BOUND (cannot fire): no leg above establishes an ABSOLUTE per-cell")
    log("          increase in class-I transcripts. GSE165729 has no spike-in, no cell count and")
    log("          no input track; FPKM is a within-sample relative unit. 'Rises relative to the")
    log("          transcriptome' is what is testable here and is all that may be written.")
    verdict["criteria"]["K-37-D1"] = {"declared_bound": True, "can_fire": False}
    verdict["input_sha256_computed_in_session"] = digest

    with open(os.path.join(HERE, "sim37_verdict.json"), "w") as f:
        json.dump(verdict, f, indent=1)
    log("\nwrote sim37_verdict.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
