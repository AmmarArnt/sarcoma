#!/usr/bin/env python3
"""
Sim 27 ADDENDUM — two defects in my own criteria, and one unanticipated lead
============================================================================

Night 9 (2026-12-24). This file exists because the main run produced two results
that are properties of how I WROTE the criteria rather than of the tumour, plus
one finding nobody asked for. Following night 8's `K-24-B1` discipline: **both
evaluations are kept, the criterion is NOT silently widened.**

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not medical advice, not a
diagnosis, not a testing or treatment recommendation.

DEFECT 1 — K-27-E1's denominator contained a symbol the matrix does not carry.
    `STING1` returned NaN. GSE277083's matrix uses the OLD symbol **TMEM173**.
    So "2 of 5 components present" was computed over a 5-gene set in which the
    CENTRAL NODE was structurally unmeasurable. **This is the THIRD recurrence
    in this lane of the same class of bug** — Sim 15's NaN-in-a-control, night
    7's `"CNS/neural"` vs `["neural","CNS"]`, and now `STING1` vs `TMEM173`.
    The written-down fix was "fail loudly instead of yielding an empty subset";
    the main script warned on absent genes in the DepMap path and NOT in the
    single-cell path. Re-evaluated here with the correct symbol.

DEFECT 2 — K-27-D1's 5% threshold was never calibrated against its own anchor.
    The main script computed the blood sensitivity anchor FIRST, as
    pre-registered, and then compared tumour detection against a **5%** cut that
    was fixed without reference to it. Three of the four receptors sit at <=1%
    even in blood, which the power disclosure records. But **ADORA2A is the one
    receptor this assay demonstrably CAN see**, and its tumour T-cell detection
    (4.51%) is roughly 3.6x its own blood T-cell detection (1.25%) — i.e. the
    criterion FIRES while the only interpretable receptor moves in the OPPOSITE
    direction to the kill. A 5% absolute cut on a gene whose blood maximum is
    1.25% is a threshold that cannot be cleared. **Fifth badly-specified
    threshold in five nights, and a NEW variety: a cut fixed in absolute terms
    against an anchor measured in the same run and then not used.** Tested
    properly here, paired within patient.

UNANTICIPATED — *ENPP3*. The ectoenzyme panel was carried as context for ENPP1,
    exactly as Sim 14 carried its chromatin panel and Sim 25 its compound
    ranking. ***ENPP3* is the round-cell-specific one, and ENPP1 is not.**
    Round-cell median 2.310 vs other sarcoma 0.091 (p = 3.25e-09), **96.2nd
    pan-cancer percentile, 0 of 104 other-sarcoma lines above the round-cell
    median — complete separation, the same signature *KMO* showed on night 8.**
    Nothing in this repository has ever examined *ENPP3*. Profiled here.

PRE-REGISTERED CRITERIA FOR THIS ADDENDUM — fixed before it was run
===================================================================
K-27-E1b  RE-EVALUATION with the correct symbol. The cGAS-STING machinery is at
          floor in tumour cells: fewer than 2 of *CGAS*/*TMEM173*/*IFI16*/*TBK1*/
          *IRF3* reach 10% detection. Both the as-written and the corrected
          evaluation are recorded in the verdict.

K-27-D2   THE CALIBRATED RECEIVER TEST. *ADORA2A* is NOT enriched on
          tumour-infiltrating T cells relative to the same patients' circulating
          T cells: paired Wilcoxon p >= 0.05 across the patients with both
          compartments, or the direction is not consistent. This replaces an
          absolute cut with a within-patient contrast on the one receptor the
          assay can see. **n is 4 paired patients at most (Sim 24 found 4), so a
          paired Wilcoxon cannot reach p < 0.05 below n = 6 — the minimum
          attainable two-sided p at n = 4 is 0.125. THAT IS STATED BEFORE THE RUN:
          this test cannot produce significance and is reported as a DIRECTION
          with its exact-test floor, never as a p-value verdict.**

K-27-G1   *ENPP3* COMPARTMENT. *ENPP3* is not tumour-cell-restricted in primary
          tissue: it fails to reach 20% detection in tumour cells, or a
          non-tumour compartment exceeds the tumour compartment. If it fires,
          the cell-line specificity does not localise to the tumour cell and the
          new lead is a tissue-composition artefact.

K-27-G2   *ENPP3* LINEAGE SPECIFICITY AT COMPLETE SEPARATION. Fewer than 95% of
          the 104 other-sarcoma lines fall below the round-cell median — i.e.
          the separation is not clean. (Main run: 0/104 above, so this is
          recorded for the register rather than discovered here; it is written
          down as a criterion so the claim carries a stated bar.)
"""

import gzip
import json
import os
import sys
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DEPMAP = os.path.join(os.path.dirname(HERE), "14-ezh2-slfn11-chromatin-axis", "data")
SC = os.path.join(os.path.dirname(HERE), "24-roundcell-singlecell-cd38", "data")

PANEL = ["ENPP1", "ENPP3", "NT5E", "ENTPD1", "CD38", "ADORA2A", "ADORA2B",
         "CGAS", "TMEM173", "IFI16", "TBK1", "IRF3", "ISG15", "IFIT1",
         "PTPRC", "CD3E", "NKX2-2", "ACTB", "COL1A1"]
STING_AXIS = ["CGAS", "TMEM173", "IFI16", "TBK1", "IRF3"]

add = {"sim": "27-addendum", "date": "2026-12-24", "criteria": {}}


def log(m):
    print(m, flush=True)


def need(p):
    if not os.path.exists(p):
        sys.exit(f"FATAL: missing {p}")
    return p


def load_meta(path):
    with gzip.open(path, "rt") as fh:
        return pd.read_csv(fh, sep="\t", low_memory=False).set_index("Cell")


def load_panel_counts(path, panel):
    keep = {}
    with gzip.open(path, "rt") as fh:
        cells = fh.readline().rstrip("\n").split("\t")[1:]
        want = set(panel)
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if parts[0] in want:
                keep[parts[0]] = np.asarray(parts[1:], dtype=np.float64)
    mat = pd.DataFrame(keep, index=cells)
    absent = sorted(want - set(mat.columns))
    if absent:
        log(f"  *** GENES ABSENT FROM THIS MATRIX (loud, per the night-7 fix): "
            f"{absent}")
    return mat, absent


log("=" * 78)
log("Sim 27 ADDENDUM — two criterion defects and the *ENPP3* finding")
log("=" * 78)

meta_p = load_meta(need(os.path.join(SC, "GSE277083_cell_metadata_primary.txt.gz")))
mat_p, absent_p = load_panel_counts(
    need(os.path.join(SC, "GSE277083_counts_matrix_primary.txt.gz")), PANEL)
meta_p = meta_p.loc[meta_p.index.intersection(mat_p.index)]
mat_p = mat_p.loc[meta_p.index]
meta_b = load_meta(need(os.path.join(SC, "GSE277083_cell_metadata_blood.txt.gz")))
mat_b, absent_b = load_panel_counts(
    need(os.path.join(SC, "GSE277083_counts_matrix_blood.txt.gz")), PANEL)
meta_b = meta_b.loc[meta_b.index.intersection(mat_b.index)]
mat_b = mat_b.loc[meta_b.index]
add["genes_absent_from_matrix"] = {"primary": absent_p, "blood": absent_b}
log(f"  primary {len(meta_p)} cells | blood {len(meta_b)} cells")


def det(mat, meta, compartment, gene, col="Broad.Cell.Type"):
    if gene not in mat.columns:
        return float("nan"), 0
    cells = meta.index[meta[col] == compartment]
    if len(cells) == 0:
        return float("nan"), 0
    return float((mat.loc[cells, gene] > 0).mean() * 100), int(len(cells))


# ===========================================================================
# K-27-E1b — re-evaluation with the correct symbol
# ===========================================================================
log("\n" + "=" * 78)
log("K-27-E1b  cGAS-STING, RE-EVALUATED with TMEM173 (the symbol the matrix uses)")
log("=" * 78)
sting = {}
for g in STING_AXIS + ["ISG15", "IFIT1"]:
    v, _ = det(mat_p, meta_p, "Ewing sarcoma", g)
    vb, _ = det(mat_b, meta_b, "Monocyte", g)
    sting[g] = {"tumour_pct": None if v != v else round(v, 3),
                "blood_monocyte_anchor_pct": None if vb != vb else round(vb, 3)}
    log(f"  {g:10s} tumour {('nan' if v != v else f'{v:6.2f}')}%   "
        f"blood-monocyte anchor {('nan' if vb != vb else f'{vb:6.2f}')}%")
n_present = sum(1 for g in STING_AXIS if (sting[g]["tumour_pct"] or 0) >= 10.0)
measurable = [g for g in STING_AXIS if sting[g]["tumour_pct"] is not None]
e1b_fires = n_present < 2
log(f"\n  measurable components: {len(measurable)}/5 ({measurable})")
log(f"  components >= 10% detection in tumour cells: {n_present}/5")
log(f"  K-27-E1b: {'FIRES' if e1b_fires else 'does NOT fire'}")
log(f"  AS WRITTEN in the main run (STING1, a symbol this matrix lacks): "
    f"2/5 present, does NOT fire")
log(f"  CORRECTED: {n_present}/5 present, "
    f"{'FIRES' if e1b_fires else 'does NOT fire'}")
log(f"  -> the verdict is {'UNCHANGED' if e1b_fires is False else 'CHANGED'} "
    f"by the correction; the DENOMINATOR was wrong either way.")
add["criteria"]["K-27-E1b"] = {
    "statement": ("fewer than 2 of CGAS/TMEM173/IFI16/TBK1/IRF3 reach 10% "
                  "detection in tumour cells"),
    "detection": sting, "n_present": n_present,
    "measurable_components": measurable,
    "as_written_main_run": {"gene_set_used": ["CGAS", "STING1", "IFI16", "TBK1",
                                              "IRF3"],
                            "STING1_status": "ABSENT from the matrix (NaN)",
                            "n_present": 2, "outcome": "does NOT fire"},
    "outcome": "FIRES" if e1b_fires else "does NOT fire",
    "defect_recorded": ("the main run's denominator included STING1, which "
                        "GSE277083 carries as TMEM173; third recurrence in this "
                        "lane of a silent symbol/label mismatch in a control")}

# ===========================================================================
# K-27-D2 — the calibrated receiver test
# ===========================================================================
log("\n" + "=" * 78)
log("K-27-D2  *ADORA2A* on tumour-infiltrating vs CIRCULATING T cells, paired")
log("=" * 78)
# DEFECT 3, recorded rather than quietly fixed: the first version of this file
# preferred the `Sample2` column, whose values are `Primary_001` / `CTC_001`, so
# splitting on "_" yields "Primary" and "CTC" and NOTHING ever matches. It
# reported `0 shared patients` and NOT EVALUABLE. Sim 24 used `Sample`
# (`001_Primary` / `001_CTC`), which yields `001`. **FOURTH recurrence in this
# lane of a silent label/symbol mismatch inside a control or a join** (Sim 15
# NaN, night 7 "CNS/neural", STING1/TMEM173 above, and this). The join is now
# asserted rather than assumed.
pt_col = "Sample"


def pid(x):
    return str(x).split("_")[0]


meta_p = meta_p.assign(_pid=meta_p[pt_col].map(pid))
meta_b = meta_b.assign(_pid=meta_b[pt_col].map(pid))
shared = sorted(set(meta_p["_pid"]) & set(meta_b["_pid"]))
if not shared:
    sys.exit("FATAL: the blood/tumour patient join produced 0 pairs. Sim 24 found "
             "4. Refusing to report NOT EVALUABLE off a failed join.")
log(f"  patients with BOTH tumour and blood: {len(shared)} -> {shared}")
log(f"  *** EXACT-TEST FLOOR, stated before the run: at n = {len(shared)} the")
log(f"      minimum attainable two-sided Wilcoxon p is "
    f"{(2.0 / (2 ** len(shared))) if shared else float('nan'):.4f}. This test")
log(f"      CANNOT reach p < 0.05 at this n and is reported as a DIRECTION.")

rows, tu_v, bl_v = [], [], []
for p in shared:
    tc = meta_p.index[(meta_p["_pid"] == p) & (meta_p["Broad.Cell.Type"] == "T")]
    bc = meta_b.index[(meta_b["_pid"] == p) & (meta_b["Broad.Cell.Type"] == "T")]
    if len(tc) < 10 or len(bc) < 10 or "ADORA2A" not in mat_p.columns:
        log(f"  {p}: too few T cells (tumour {len(tc)}, blood {len(bc)}) — skipped")
        continue
    t = float((mat_p.loc[tc, "ADORA2A"] > 0).mean() * 100)
    b = float((mat_b.loc[bc, "ADORA2A"] > 0).mean() * 100)
    rows.append({"patient": p, "tumour_T_pct": round(t, 3),
                 "blood_T_pct": round(b, 3), "n_tumour_T": int(len(tc)),
                 "n_blood_T": int(len(bc)), "higher_in_tumour": bool(t > b)})
    tu_v.append(t)
    bl_v.append(b)
    log(f"  {p:10s} tumour-T {t:6.2f}% (n={len(tc):4d}) vs blood-T {b:6.2f}% "
        f"(n={len(bc):4d})  -> {'HIGHER in tumour' if t > b else 'not higher'}")
if len(tu_v) >= 3:
    w = stats.wilcoxon(tu_v, bl_v)
    n_higher = sum(1 for a, b in zip(tu_v, bl_v) if a > b)
    consistent = n_higher == len(tu_v)
    d2_fires = not (consistent and w.pvalue < 0.05)
    log(f"\n  paired Wilcoxon p = {w.pvalue:.4f}; higher in tumour in "
        f"{n_higher}/{len(tu_v)} patients")
    log(f"  medians: tumour-T {np.median(tu_v):.2f}% vs blood-T "
        f"{np.median(bl_v):.2f}%  (ratio "
        f"{(np.median(tu_v) / np.median(bl_v) if np.median(bl_v) > 0 else float('inf')):.2f}x)")
    log(f"  K-27-D2: {'FIRES' if d2_fires else 'does NOT fire'}")
    log(f"  HONEST READING: the criterion fires on the p-value, which it could not")
    log(f"  have cleared at this n. The DIRECTION is {n_higher}/{len(tu_v)}"
        f"{' consistent' if consistent else ' inconsistent'}, and it runs")
    log(f"  OPPOSITE to K-27-D1's absolute-cut kill.")
    add["criteria"]["K-27-D2"] = {
        "statement": ("ADORA2A is not enriched on tumour-infiltrating T cells vs "
                      "the same patients' circulating T cells: paired Wilcoxon "
                      "p >= 0.05 or inconsistent direction"),
        "rows": rows, "p": float(w.pvalue), "n_pairs": len(tu_v),
        "higher_in_tumour": f"{n_higher}/{len(tu_v)}",
        "exact_test_floor_two_sided": round(2.0 / (2 ** len(tu_v)), 4),
        "tumour_T_median_pct": round(float(np.median(tu_v)), 3),
        "blood_T_median_pct": round(float(np.median(bl_v)), 3),
        "outcome": "FIRES" if d2_fires else "does NOT fire",
        "defect_recorded": ("K-27-D1's 5% absolute cut was fixed without "
                            "reference to its own blood anchor, whose ADORA2A "
                            "maximum is 1.25% — a cut that could not be cleared. "
                            "Both evaluations are kept.")}
else:
    log("  NOT EVALUABLE — fewer than 3 usable pairs.")
    add["criteria"]["K-27-D2"] = {"outcome": "NOT EVALUABLE (<3 pairs)",
                                  "rows": rows}

# ===========================================================================
# K-27-G1 / G2 — the ENPP3 finding
# ===========================================================================
log("\n" + "=" * 78)
log("K-27-G1  *ENPP3* — is the round-cell-specific ectoenzyme on the TUMOUR cell?")
log("=" * 78)
comps = ["Ewing sarcoma", "T", "Myeloid", "Fibroblast", "Endothelial", "B",
         "Osteoclast"]
g1_rows = {}
for g in ["ENPP3", "ENPP1", "NT5E", "ENTPD1"]:
    row = {}
    for c in comps:
        v, n = det(mat_p, meta_p, c, g)
        row[c] = None if v != v else round(v, 3)
    g1_rows[g] = row
    log(f"  {g:8s} " + "  ".join(
        f"{c[:5]} {('nan' if row[c] is None else f'{row[c]:6.2f}')}" for c in comps))
e3_tum = g1_rows["ENPP3"].get("Ewing sarcoma") or 0.0
e3_other_max = max([v for c, v in g1_rows["ENPP3"].items()
                    if c != "Ewing sarcoma" and v is not None] or [0.0])
g1_fires = (e3_tum < 20.0) or (e3_other_max > e3_tum)
log(f"\n  ENPP3 tumour {e3_tum:.2f}% | highest non-tumour compartment "
    f"{e3_other_max:.2f}%")
log(f"  K-27-G1: {'FIRES' if g1_fires else 'does NOT fire'}")
add["criteria"]["K-27-G1"] = {
    "statement": ("ENPP3 fails to reach 20% detection in tumour cells, or a "
                  "non-tumour compartment exceeds it"),
    "per_compartment": g1_rows, "enpp3_tumour_pct": round(e3_tum, 3),
    "enpp3_highest_nontumour_pct": round(e3_other_max, 3),
    "outcome": "FIRES" if g1_fires else "does NOT fire"}

log("\n" + "=" * 78)
log("K-27-G2  *ENPP3* lineage separation against 104 other sarcoma lines")
log("=" * 78)
models = pd.read_csv(need(os.path.join(DEPMAP, "Model.csv")), low_memory=False)
expr = pd.read_csv(need(os.path.join(
    DEPMAP, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")), index_col=0)
expr.columns = [c.split(" (")[0] for c in expr.columns]
e = expr.join(models.set_index("ModelID")[
    ["OncotreeSubtype", "OncotreeLineage", "StrippedCellLineName"]], how="inner")
rc = e["OncotreeSubtype"].isin(["Ewing Sarcoma", "CIC-DUX4 Sarcoma"])
osarc = e["OncotreeLineage"].isin(["Soft Tissue", "Bone"]) & ~rc
g2_detail = {}
for g in ["ENPP3", "ENPP1", "NT5E"]:
    rcv, osv = e.loc[rc, g].dropna(), e.loc[osarc, g].dropna()
    below = int((osv < float(rcv.median())).sum())
    frac = below / len(osv)
    g2_detail[g] = {"roundcell_median": round(float(rcv.median()), 4),
                    "other_sarcoma_median": round(float(osv.median()), 4),
                    "other_sarcoma_below_rc_median": f"{below}/{len(osv)}",
                    "fraction_below": round(frac, 4),
                    "p": float(stats.mannwhitneyu(rcv, osv).pvalue)}
    log(f"  {g:8s} RC median {rcv.median():7.3f} | otherSarc median "
        f"{osv.median():7.3f} | otherSarc lines BELOW the RC median "
        f"{below}/{len(osv)} ({frac*100:.1f}%) | p = "
        f"{g2_detail[g]['p']:.3e}")
    # CIC-DUX4 branch, explicitly (golden rule 9)
    cicv = e.loc[e["OncotreeSubtype"] == "CIC-DUX4 Sarcoma", [g, "StrippedCellLineName"]]
    log(f"           CIC-DUX4 lines: " + ", ".join(
        f"{r.StrippedCellLineName} {getattr(r, g):.3f}"
        for r in cicv.itertuples()))
    ewv = e.loc[e["OncotreeSubtype"] == "Ewing Sarcoma", g].dropna()
    g2_detail[g]["cic_dux4_values"] = {
        r.StrippedCellLineName: round(float(getattr(r, g)), 4)
        for r in cicv.itertuples()}
    g2_detail[g]["ewing_median"] = round(float(ewv.median()), 4)
    log(f"           Ewing median {ewv.median():.3f}")
e3 = g2_detail["ENPP3"]
g2_fires = e3["fraction_below"] < 0.95
log(f"\n  K-27-G2: {'FIRES' if g2_fires else 'does NOT fire'}")
add["criteria"]["K-27-G2"] = {
    "statement": ("fewer than 95% of the other-sarcoma lines fall below the "
                  "round-cell median for ENPP3, i.e. the separation is not clean"),
    "detail": g2_detail,
    "outcome": "FIRES" if g2_fires else "does NOT fire"}

# ===========================================================================
# K-27-H1 — THE DRIVER-BRANCH PATTERN. Pre-registered in this addendum before
# it was run, after the main run showed ENPP3 and ENPP1 both near zero in the
# three CIC-DUX4 lines.
#
# Night 8 found *KMO* and *QPRT* separating completely: 0/3 CIC-DUX4 above
# floor, 23/24 Ewing above. Night 9's main run shows the same shape for *ENPP3*
# and, unexpectedly, for *ENPP1* itself. If this is a RECURRING property of the
# DepMap round-cell set rather than a property of these particular genes, then
# **every "round-cell-specific" expression claim this lane has made or will make
# is an EWING-specific claim until it is split by branch** — which is a
# framework rule, not a result about one gene.
#
# K-27-H1 FIRES if the pattern is NOT general: if a panel of genes the lane has
# called "round-cell-elevated" does NOT show CIC-DUX4 values systematically
# below the Ewing median. The honest alternative hypothesis it tests is that
# CIC-DUX4 lines are simply LOWER ACROSS THE BOARD (a depth/quality artefact),
# which is why a matched set of HOUSEKEEPING and of genuinely
# round-cell-elevated-and-fusion-agnostic genes is scored alongside.
# ===========================================================================
log("\n" + "=" * 78)
log("K-27-H1  Is 'round-cell-specific' systematically meaning 'EWING-specific'?")
log("=" * 78)
LANE_CLAIMED = ["KMO", "QPRT", "ENPP3", "ENPP1", "ENTPD1", "SLFN11", "ALPL"]
HOUSEKEEPING_CTRL = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
LINEAGE_CTRL = ["CD99", "NKX2-2", "PAX7", "VRK1"]
cic = e[e["OncotreeSubtype"] == "CIC-DUX4 Sarcoma"]
ew = e[e["OncotreeSubtype"] == "Ewing Sarcoma"]
log(f"  CIC-DUX4 lines n = {len(cic)} | Ewing lines n = {len(ew)}")

h1_rows, below_claimed, tot_claimed = {}, 0, 0
for group, genes in (("lane-claimed round-cell-elevated", LANE_CLAIMED),
                     ("housekeeping control", HOUSEKEEPING_CTRL),
                     ("lineage marker control", LINEAGE_CTRL)):
    log(f"\n  --- {group} ---")
    for g in genes:
        if g not in e.columns:
            log(f"  {g:9s} ABSENT from DepMap expression")
            continue
        cv = cic[g].dropna()
        ev = ew[g].dropna()
        if len(cv) == 0 or len(ev) == 0:
            continue
        em = float(ev.median())
        n_below = int((cv < em).sum())
        sep = bool(len(cv) and len(ev) and cv.max() < ev.min())
        try:
            p = float(stats.mannwhitneyu(cv, ev).pvalue)
        except ValueError:
            p = float("nan")
        h1_rows[g] = {"group": group,
                      "cic_values": [round(float(x), 4) for x in cv],
                      "ewing_median": round(em, 4),
                      "cic_below_ewing_median": f"{n_below}/{len(cv)}",
                      "complete_separation": sep, "p": p}
        if group.startswith("lane-claimed"):
            below_claimed += int(n_below == len(cv))
            tot_claimed += 1
        log(f"  {g:9s} CIC-DUX4 [" + ", ".join(f"{x:6.3f}" for x in cv)
            + f"]  Ewing median {em:7.3f}  below: {n_below}/{len(cv)}"
            + ("  COMPLETE SEPARATION" if sep else "")
            + f"  p = {p:.3g}")

h1_fires = not (tot_claimed > 0 and below_claimed >= tot_claimed * 0.7)
hk_all_below = sum(1 for g, v in h1_rows.items()
                   if v["group"] == "housekeeping control"
                   and v["cic_below_ewing_median"].split("/")[0]
                   == v["cic_below_ewing_median"].split("/")[1])
hk_tot = sum(1 for v in h1_rows.values() if v["group"] == "housekeeping control")
log(f"\n  lane-claimed genes where ALL CIC-DUX4 lines sit below the Ewing "
    f"median: {below_claimed}/{tot_claimed}")
log(f"  housekeeping controls with the same pattern: {hk_all_below}/{hk_tot}"
    f"   <- if this is also high, the pattern is a DEPTH/QUALITY artefact")
log(f"  K-27-H1: {'FIRES' if h1_fires else 'does NOT fire'}")
add["criteria"]["K-27-H1"] = {
    "statement": ("the driver-branch pattern is NOT general: lane-claimed "
                  "round-cell-elevated genes do not systematically place all "
                  "CIC-DUX4 lines below the Ewing median (bar: >= 70% of them do)"),
    "rows": h1_rows,
    "lane_claimed_all_below": f"{below_claimed}/{tot_claimed}",
    "housekeeping_all_below": f"{hk_all_below}/{hk_tot}",
    "outcome": "FIRES" if h1_fires else "does NOT fire",
    "consequence": ("if it does not fire, every 'round-cell-specific' expression "
                    "claim from the DepMap round-cell set is an EWING-specific "
                    "claim until split by branch — a framework rule, not a result "
                    "about one gene"),
    "power": ("n = 3 CIC-DUX4 lines; p = 3.4e-04 is the attainable floor at this "
              "n, so every such p means complete separation, not a precise "
              "probability (the Sim 19 lesson)")}

with open(os.path.join(DATA, "sim27_addendum_verdict.json"), "w") as fh:
    json.dump(add, fh, indent=1)

log("\n" + "=" * 78)
log("ADDENDUM SUMMARY")
log("=" * 78)
for k, v in add["criteria"].items():
    log(f"  {k}: {v['outcome']}")
log("\n  wrote data/sim27_addendum_verdict.json")
log("  Research simulation only. Not medical advice, not a diagnosis.")
