#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sim 46 -- VTCN1 / B7-H4 and the rest of the B7 family, split by driver branch, in BOTH
          primary human tumour tissue and cell lines; plus a platform-matched decomposition
          of ONE of Sim 44's four confounded axes.

Night 18 (2026-12-29) -- V4 Immune Watchdog lane.

RESEARCH / HYPOTHESIS GENERATION ONLY.  Nothing here is a treatment, testing or dosing
recommendation and nothing here applies to any individual's regimen (SCOPE.md, normative).
The unit of analysis is a DISEASE PHENOTYPE, not a person.

====================================================================================
WHY THIS RUN EXISTS
====================================================================================
Night 17 (Sim 44) DEMOTED `CD276`/B7-H3.  `simulation-output/vector-comparison.md` s7.4
named `CD276` as the antigen V4's internal ADCC + NK pairing "should be rebuilt on",
on the strength of Sim 43's cell-line complete separation above the Ewing maximum
(delta +2.58).  On primary tissue Sim 44 got delta +0.3165, p = 0.11, and the CIC median
(6.8285) is NOT above the comparator maximum (7.3646) -- which is the form the claim took.
So s7.4 currently rests on a demoted antigen and V4 needs a replacement candidate or an
honest statement that it has none.

The 24-hour scan surfaced a lead source: "B7-H4 as a site-specific immunotherapy target
in small bowel GIST", Front Immunol, https://doi.org/10.3389/fimmu.2026.2047418.  That is a
LEAD SOURCE WITH A DATE AND A DOI, NOT AN EVIDENCE TIER, and small bowel GIST is a
DIFFERENT ENTITY.  The question it licenses is narrow and computable on data already on
disk: is `VTCN1`/B7-H4 expressed in round-cell sarcoma, split by driver branch?

====================================================================================
FREE CHOICES, DECLARED BEFORE THE RUN (ADR-0030 s1)
A different choice is A DIFFERENT QUANTITY, not a failed reproduction.
====================================================================================

ARM A -- PRIMARY TUMOUR TISSUE (GSE60740 / GPL17811, cached since 2026-12-21)
  * Estimator: `median` over the 14 CIC-DUX4 primary tumour biopsies, `median` over the
    7 EWSR1-NFATc2 primary tumour biopsies.  Grouping is by SAMPLE-TITLE STRING, never by
    column position.
  * Contrast statistic: `delta = median_CIC - median_cmp`, an ARITHMETIC DIFFERENCE OF
    MEDIANS on NATIVE log2 array intensity.  NO pseudocount.  NO fold change.  Chosen to
    match Sim 44 exactly, so the two runs compute the same quantity.
  * Rank statistic: Cliff's delta (CIC vs cmp) and a two-sided Mann-Whitney U.
  * DETECTION FLOOR: the 10th percentile of all probeset x sample values over the two
    PRIMARY-TUMOUR cohorts pooled (14 + 7 = 21 samples).  Sim 44 computed 2.1546 from the
    same definition; recomputing it is part of the adequacy gate below.  Values at or below
    the floor are reported verbatim, counted toward "at the floor", and excluded from no
    statistic (all statistics here are additive on the log scale).

ARM B -- CELL LINES (DepMap 24Q4 Public, OmicsExpressionProteinCodingGenesTPMLogp1.csv)
  * Estimator: `median` over the Ewing lines WITH AN EXPRESSION ROW, `median` over the
    CIC-DUX4 lines WITH AN EXPRESSION ROW.  Chosen to match Sims 40/41/43.
  * Contrast statistic: `delta = median_CIC - median_Ewing` on log2(TPM+1).  The matrix is
    ALREADY log-transformed, so NO pseudocount is added here either.
  * Rank statistic (ADR-0029 primitive): `n_CIC_below_Ewing_median` out of 3, plus the
    THREE CIC-DUX4 VALUES LISTED INDIVIDUALLY.  n = 3 IS A DIRECTION, NOT A PROBABILITY.
  * EXPRESSED bar: log2(TPM+1) >= 1.0 (i.e. >= 1 TPM).  Anchor: the same 1 TPM floor
    carried unchanged from Sims 40/41/43.
  * DepMap serves exact 0.0 for undetected; reported verbatim and counted at the floor.

ARM C -- MATERIAL-AXIS DECOMPOSITION, declared EXPLORATORY (see K-46-C0)
  * Sim 44's enrichment loss is confounded across FOUR SIMULTANEOUS CHANGES: tissue-vs-line,
    array-vs-RNA-seq, provider, and comparator entity.  GSE60740 contains, ON THE SAME
    PLATFORM AND FROM THE SAME PROVIDER, two empty-vector samples of `IB120`, a CIC-DUX4
    cell line.  Comparing those to the 14 CIC-DUX4 primary tumours holds PLATFORM, PROVIDER
    and BRANCH constant and varies ONLY the material axis.
  * Estimator: `median` over the 2 IB120 empty-vector samples, `median` over the 14 CIC-DUX4
    primary tumours; `delta_material = median_IB120_EV - median_CIC_tissue`.  Same floor.
  * n = 2 ON THE LINE SIDE.  This is A DIRECTION AND NOTHING MORE.  No MWU, no Cliff's delta,
    no p-value is computed or reported for Arm C.  It decomposes ONE of four axes and
    therefore CANNOT adjudicate Sim 44's confound; it can only describe one strand of it.

PANEL, DECLARED BEFORE THE RUN
  * UNDER CRITERION: `VTCN1` only.
  * REPORTED AS CONTEXT, NOT UNDER ANY CRITERION (so that no multiple-testing laundering
    can occur): the other B7-family members `CD276`, `CD274`, `PDCD1LG2`, `NCR3LG1`(B7-H6),
    `HHLA2`(B7-H7), `VSIR`(VISTA), `ICOSLG`; the Sim 43/44 ligand panel members `PVR`,
    `NECTIN2`, `ULBP2`, `STEAP1`; and the class-I module `HLA-A/B/C/E`, `B2M`, `TAP1`,
    `TAP2`, `PSMB8`, `PSMB9`, `NLRC5`.
  * HOUSEKEEPING: `ACTB`, `GAPDH`, `TUBB`, `RPL13A`, `PPIA`.

THRESHOLDS WITH THEIR CALIBRATION ANCHORS
  * EXPRESSED bar (lines) log2(TPM+1) >= 1.0 -- anchor: Sims 40/41/43, unchanged.
  * DETECTION FLOOR (array) 10th percentile pooled -- anchor: Sim 44, recomputed here.
  * HOUSEKEEPING mover bar |delta| > 1.0, at most 1 of 5 movers -- anchor: Sim 44's
    declared bar, unchanged.  Applies to ARM A only (see K-46-A0 iii).
  * REPRODUCTION tolerances: 0.01 on tissue deltas, 0.05 on line deltas.  The looser line
    tolerance is declared because Sim 43's published figures are quoted to 2 dp.

====================================================================================
KILL CRITERIA, DECLARED BEFORE ANY COMPUTATION
====================================================================================

K-46-A0  ADEQUACY GATE.  EVALUATED FIRST, BEFORE ANY STATISTIC IT QUALIFIES.  Four parts,
         reported SEPARATELY for the tissue half and the line half.
  (i)   COVERAGE.  `VTCN1` must resolve to a probeset on GPL17811 and to a column in the
        DepMap 24Q4 expression matrix.  (Probeset `79679_at`, Entrez 79679, "V-set domain
        containing T cell activation inhibitor 1", and DepMap column `VTCN1 (79679)`, were
        both confirmed to exist BEFORE this script was written -- stated here rather than
        concealed, because probe PRESENCE is not a result.  An ABSENT probe is a COVERAGE
        GAP, never a zero and never branch absence, ADR-0026; cf. `MICA` on GPL17811.)
  (ii)  GROUP ASSIGNMENT from sample strings.  Must recover 14 CIC-DUX4 primary tumours,
        7 EWSR1-NFATc2 primary tumours, 2 IB120 empty-vector, 4 IB120 shRNA, 4 hMSC.
        Must recover 3 CIC-DUX4 and 24 Ewing lines with expression rows.
  (iii) HOUSEKEEPING (Arm A only): at most 1 of 5 with |delta| > 1.0.
  (iv)  REPRODUCTION.  This pipeline must reproduce quantities the register already
        publishes:
          TISSUE: at least 6 of night 5's 8 `L-D1-MHCI` deltas within 0.01
                  (HLA-A -2.82, HLA-B -2.53, HLA-C -2.68, B2M -1.17, TAP1 -2.61,
                   NLRC5 -1.96, PSMB9 -4.51, HLA-E -0.99), AND Sim 44's `CD276`
                  tissue delta +0.3165 within 0.01, AND the floor 2.1546 within 0.001.
          LINES:  Sim 43's `CD276` delta +2.58 and `STEAP1` delta -7.38, both within 0.05.
        If the TISSUE half fails, arms A and C are UNINTERPRETABLE.  If the LINE half
        fails, arm B is UNINTERPRETABLE.  Reported separately; a failure in one does not
        void the other.

K-46-B1  THE PRIMARY CRITERION, and it is designed so it CAN fire.
         CLAIM UNDER TEST: "`VTCN1`/B7-H4 is a viable replacement for `CD276` as the
         antigen V4's internal ADCC + NK pairing (vector-comparison s7.4) should be
         built on."
         K-46-B1 FIRES -- i.e. the claim FAILS -- if ANY ONE of:
           (a) the CIC-DUX4 TISSUE median is at or below the DETECTION FLOOR
               (branch-absent in primary tissue); OR
           (b) the CIC-DUX4 CELL-LINE median is below the EXPRESSED bar; OR
           (c) the TISSUE delta <= 0.
         Clause (c) is EXACTLY the form `K-44-B1` took for `CD276`, chosen so the two
         antigens are held to the same bar rather than to bars of convenience.
         PRIOR EXPECTATION, recorded before the run: the lead source is small bowel GIST,
         a different entity, and `VTCN1` is a gene with a well-known restricted-but-real
         normal-tissue expression pattern; the expectation is that at least one clause
         fires.  This criterion was NOT written to be survivable.

K-46-B2  THE STRONGER CLAIM, declared SEPARATELY so that it can fail on its own without
         dragging K-46-B1 with it.
         CLAIM: "`VTCN1` is branch-enriched with COMPLETE SEPARATION in BOTH strata."
         PASSES only if BOTH:
           (a) all 3 CIC-DUX4 line values exceed the Ewing MAXIMUM; AND
           (b) the CIC-DUX4 tissue median exceeds the comparator MAXIMUM.
         This is precisely the bar `CD276` CLEARED on lines and FAILED on tissue.  It is
         stated so B7-H4 is held to the identical bar.

K-46-C0  ARM C IS EXPLORATORY.  NO CRITERION FIRES ON IT.  n = 2 on the line side; it is a
         direction, it decomposes one of four confounded axes, and it cannot adjudicate
         Sim 44's confound.  Declared before the run precisely so that a striking Arm C
         number cannot be promoted after the fact.

WHAT THIS RUN CANNOT DO, declared in advance
  * It is TRANSCRIPT, in both strata.  It cannot make any of this SURFACE PROTEIN.
    `L-V4-IMMUNOPEPTIDOME` stays NOT RUN and surface pMHC-I stays unmeasured in this class.
  * Arm A shares Sim 44's comparator (EWSR1-NFATc2), so the comparator axis is NOT
    independent of night 17.  Any Arm A direction loss reads "not replicated against a
    DIFFERENT comparator", NEVER "refuted in tissue".
  * It says NOTHING about whether any effector kills anything.  K1 -- direct observation of
    immune engagement in the index phenotype -- is untouched by this run, as it has been
    for sixteen nights.
"""

import csv
import gzip
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TISSUE_DIR = os.path.join(REPO, "sims", "44-primary-tumour-ligand-replication", "data")
LINE_DIR = os.path.join(REPO, "sims", "14-ezh2-slfn11-chromatin-axis", "data")

SERIES = os.path.join(TISSUE_DIR, "GSE60740_series_matrix.txt.gz")
PLATFORM = os.path.join(TISSUE_DIR, "GPL17811_table.txt")
EXPR = os.path.join(LINE_DIR, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")
MODEL = os.path.join(LINE_DIR, "Model.csv")

LOG_PATH = os.path.join(HERE, "run_log.txt")
_log_fh = open(LOG_PATH, "w")


def log(msg=""):
    print(msg)
    _log_fh.write(str(msg) + "\n")
    _log_fh.flush()


# ---- declared constants -------------------------------------------------------
EXPRESSED_BAR = 1.0          # log2(TPM+1); anchor Sims 40/41/43
FLOOR_PCTL = 10              # 10th percentile; anchor Sim 44
HK_MOVER_BAR = 1.0
HK_MAX_MOVERS = 1
REPRO_TOL_TISSUE = 0.01
REPRO_TOL_LINE = 0.05

# panel: symbol -> Entrez (GPL17811 is keyed by Entrez gene ID)
UNDER_CRITERION = {"VTCN1": 79679}
B7_CONTEXT = {
    "CD276": 80381, "CD274": 29126, "PDCD1LG2": 80380, "NCR3LG1": 374383,
    "HHLA2": 11148, "VSIR": 64115, "ICOSLG": 23308,
}
LIGAND_CONTEXT = {"PVR": 5817, "NECTIN2": 5819, "ULBP2": 80328, "STEAP1": 26872}
CLASSI_CONTEXT = {
    "HLA-A": 3105, "HLA-B": 3106, "HLA-C": 3107, "HLA-E": 3133, "B2M": 567,
    "TAP1": 6890, "TAP2": 6891, "PSMB8": 5696, "PSMB9": 5698, "NLRC5": 84166,
}
HOUSEKEEPING = {"ACTB": 60, "GAPDH": 2597, "TUBB": 203068, "RPL13A": 23521, "PPIA": 5478}

PANEL = {}
for d in (UNDER_CRITERION, B7_CONTEXT, LIGAND_CONTEXT, CLASSI_CONTEXT, HOUSEKEEPING):
    PANEL.update(d)

# register-published quantities this pipeline must reproduce (K-46-A0 iv)
REPRO_TISSUE_MHCI = {
    "HLA-A": -2.82, "HLA-B": -2.53, "HLA-C": -2.68, "B2M": -1.17,
    "TAP1": -2.61, "NLRC5": -1.96, "PSMB9": -4.51, "HLA-E": -0.99,
}
REPRO_TISSUE_CD276 = 0.3165      # Sim 44
REPRO_TISSUE_FLOOR = 2.1546      # Sim 44
REPRO_LINE = {"CD276": 2.58, "STEAP1": -7.38}   # Sim 43

verdict = {
    "sim": 46, "night": 18, "date": "2026-12-29", "lane": "V4 Immune Watchdog",
    "free_choices_declared_before_run": True,
    "gates": {}, "criteria": {}, "arms": {},
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cliffs_delta(a, b):
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    gt = sum((x > y) for x in a for y in b)
    lt = sum((x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


# ==============================================================================
# K-46-A0 (i) COVERAGE -- platform probeset resolution
# ==============================================================================
log("=" * 88)
log("SIM 46 -- B7-family branch split; night 18 (2026-12-29); V4 lane")
log("=" * 88)
log("\n[K-46-A0] ADEQUACY GATE -- EVALUATED FIRST, BEFORE ANY STATISTIC IT QUALIFIES\n")

log("--- (i) COVERAGE: GPL17811 probeset resolution, by Entrez gene ID ---")
entrez_to_probe = {}
probe_desc = {}
with open(PLATFORM, "r", errors="replace") as f:
    rdr = csv.reader(f, delimiter="\t")
    header = None
    for row in rdr:
        if not row or row[0].startswith("^") or row[0].startswith("!") or row[0].startswith("#"):
            continue
        if header is None:
            header = row
            continue
        if len(row) < 2:
            continue
        try:
            eg = int(row[1])
        except ValueError:
            continue
        entrez_to_probe.setdefault(eg, row[0])
        probe_desc[row[0]] = row[2] if len(row) > 2 else ""

cov_tissue = {}
for sym, eg in PANEL.items():
    pr = entrez_to_probe.get(eg)
    cov_tissue[sym] = pr
    if pr is None:
        log(f"  {sym:10s} Entrez {eg:<8d} NO PROBESET -- COVERAGE GAP, never a zero (ADR-0026)")
    else:
        log(f"  {sym:10s} Entrez {eg:<8d} {pr:<14s} {probe_desc.get(pr,'')[:62]}")

vtcn1_probe = cov_tissue.get("VTCN1")
log(f"\n  UNDER CRITERION -> VTCN1 probeset = {vtcn1_probe}")

# DepMap column resolution
with open(EXPR) as f:
    expr_header = next(csv.reader([f.readline()]))
sym_to_col = {}
for c in expr_header[1:]:
    sym_to_col.setdefault(c.split(" (")[0], c)
cov_line = {s: sym_to_col.get(s) for s in PANEL}
log("  DepMap 24Q4 expression column for VTCN1 = " + str(cov_line.get("VTCN1")))
missing_line = [s for s, c in cov_line.items() if c is None]
log("  DepMap panel columns ABSENT: " + (", ".join(missing_line) if missing_line else "none"))

gate_i = (vtcn1_probe is not None) and (cov_line.get("VTCN1") is not None)
log(f"  (i) COVERAGE for the gene UNDER CRITERION: {'PASS' if gate_i else 'FAIL'}")
verdict["gates"]["i_coverage"] = {
    "pass": bool(gate_i), "vtcn1_probeset": vtcn1_probe,
    "vtcn1_depmap_column": cov_line.get("VTCN1"),
    "panel_probesets": cov_tissue, "depmap_absent": missing_line,
}

# ==============================================================================
# K-46-A0 (ii) GROUP ASSIGNMENT -- by sample string, never by position
# ==============================================================================
log("\n--- (ii) GROUP ASSIGNMENT: by SAMPLE TITLE STRING, never by column position ---")
titles, accs = None, None
with gzip.open(SERIES, "rt", errors="replace") as f:
    for line in f:
        if line.startswith("!Sample_title"):
            titles = [x.strip('"') for x in line.rstrip("\n").split("\t")][1:]
        elif line.startswith("!Sample_geo_accession"):
            accs = [x.strip('"') for x in line.rstrip("\n").split("\t")][1:]
        elif line.startswith("!series_matrix_table_begin"):
            break

groups = {"cic_tissue": [], "cmp_tissue": [], "ib120_ev": [], "ib120_sh": [], "hmsc": []}
for a, t in zip(accs, titles):
    tl = t.lower()
    if "cic-dux4 tumor biopsy" in tl:
        groups["cic_tissue"].append(a)
    elif "ewsr1-nfatc2 tumor" in tl:
        groups["cmp_tissue"].append(a)
    elif "ib120" in tl and "empty vector" in tl:
        groups["ib120_ev"].append(a)
    elif "ib120" in tl and "shrna" in tl:
        groups["ib120_sh"].append(a)
    elif "hmsc" in tl:
        groups["hmsc"].append(a)
for k, v in groups.items():
    log(f"  {k:12s} n = {len(v):2d}  {v}")

expected = {"cic_tissue": 14, "cmp_tissue": 7, "ib120_ev": 2, "ib120_sh": 4, "hmsc": 4}
gate_ii_tissue = all(len(groups[k]) == n for k, n in expected.items())
log(f"  tissue/series group assignment: {'PASS' if gate_ii_tissue else 'FAIL'} "
    f"(expected {expected})")

# DepMap branch assignment, ADR-0032: name the resource AND the field
models = pd.read_csv(MODEL, low_memory=False)
cic_models = models[models["OncotreeSubtype"] == "CIC-DUX4 Sarcoma"]
ewing_models = models[models["OncotreeSubtype"] == "Ewing Sarcoma"]
log(f"\n  DepMap 24Q4 `Model.csv`, field `OncotreeSubtype`:")
log(f"    labelled `CIC-DUX4 Sarcoma`: {len(cic_models)} lines")
log(f"    labelled `Ewing Sarcoma`   : {len(ewing_models)} lines")
# ADR-0033: independent units
for _, r in cic_models.iterrows():
    log(f"      {r['ModelID']}  {r.get('StrippedCellLineName','')}  RRID={r.get('RRID','')}  "
        f"PatientID={r.get('PatientID','')}  {r.get('Sex','')}/{r.get('Age','')}")
n_cic_patients = cic_models["PatientID"].nunique()
n_ew_patients = ewing_models["PatientID"].nunique()
log(f"    ADR-0033 independent units: CIC-DUX4 {len(cic_models)} lines / {n_cic_patients} PATIENTS; "
    f"Ewing {len(ewing_models)} lines / {n_ew_patients} patients")

verdict["gates"]["ii_groups"] = {
    "pass_tissue": bool(gate_ii_tissue),
    "groups": {k: v for k, v in groups.items()},
    "depmap_cic_lines": cic_models["ModelID"].tolist(),
    "depmap_cic_patients": int(n_cic_patients),
    "depmap_ewing_lines_labelled": int(len(ewing_models)),
    "depmap_ewing_patients_labelled": int(n_ew_patients),
}

# ==============================================================================
# load the tissue matrix
# ==============================================================================
log("\n--- loading GSE60740 series matrix ---")
rows = {}
with gzip.open(SERIES, "rt", errors="replace") as f:
    in_tbl = False
    cols = None
    for line in f:
        if line.startswith("!series_matrix_table_begin"):
            in_tbl = True
            continue
        if line.startswith("!series_matrix_table_end"):
            break
        if not in_tbl:
            continue
        parts = [x.strip('"') for x in line.rstrip("\n").split("\t")]
        if cols is None:
            cols = parts[1:]
            continue
        try:
            rows[parts[0]] = [float(x) if x not in ("", "NA", "null") else np.nan
                              for x in parts[1:]]
        except ValueError:
            continue
tiss = pd.DataFrame.from_dict(rows, orient="index", columns=cols)
log(f"  matrix: {tiss.shape[0]} probesets x {tiss.shape[1]} samples")

# DETECTION FLOOR -- 10th percentile over the two PRIMARY-TUMOUR cohorts pooled
pool_cols = groups["cic_tissue"] + groups["cmp_tissue"]
floor = float(np.nanpercentile(tiss[pool_cols].values.astype(float), FLOOR_PCTL))
log(f"  DETECTION FLOOR ({FLOOR_PCTL}th pctl, {len(pool_cols)} primary-tumour samples pooled) "
    f"= {floor:.4f}   [Sim 44: {REPRO_TISSUE_FLOOR}]")

# ==============================================================================
# per-gene tissue statistics
# ==============================================================================
def tissue_stats(sym):
    pr = cov_tissue.get(sym)
    if pr is None or pr not in tiss.index:
        return None
    cic = tiss.loc[pr, groups["cic_tissue"]].astype(float).values
    cmp_ = tiss.loc[pr, groups["cmp_tissue"]].astype(float).values
    ev = tiss.loc[pr, groups["ib120_ev"]].astype(float).values
    sh = tiss.loc[pr, groups["ib120_sh"]].astype(float).values
    mc, mo = float(np.median(cic)), float(np.median(cmp_))
    try:
        p = float(mannwhitneyu(cic, cmp_, alternative="two-sided").pvalue)
    except ValueError:
        p = float("nan")
    return {
        "probeset": pr, "cic_median": mc, "cmp_median": mo, "delta": mc - mo,
        "cic_min": float(np.min(cic)), "cic_max": float(np.max(cic)),
        "cmp_min": float(np.min(cmp_)), "cmp_max": float(np.max(cmp_)),
        "cic_n_at_floor": int(np.sum(cic <= floor)),
        "cmp_n_at_floor": int(np.sum(cmp_ <= floor)),
        "margin_above_floor": mc - floor,
        "cliffs_delta": cliffs_delta(cic, cmp_), "mwu_p": p,
        "cic_above_cmp_max": bool(mc > float(np.max(cmp_))),
        "ib120_ev_median": float(np.median(ev)),
        "ib120_sh_median": float(np.median(sh)),
        "delta_material_ev_minus_tissue": float(np.median(ev)) - mc,
        "delta_knockdown_sh_minus_ev": float(np.median(sh)) - float(np.median(ev)),
    }


T = {s: tissue_stats(s) for s in PANEL}

# ---- (iii) HOUSEKEEPING ----
log("\n--- (iii) HOUSEKEEPING (Arm A), declared bar |delta| > 1.0, at most 1 of 5 ---")
hk_movers = []
for s in HOUSEKEEPING:
    r = T.get(s)
    if r is None:
        log(f"  {s:10s} NO PROBESET")
        continue
    mv = abs(r["delta"]) > HK_MOVER_BAR
    if mv:
        hk_movers.append(s)
    log(f"  {s:10s} delta {r['delta']:+.4f}{'  <-- mover' if mv else ''}")
gate_iii = len(hk_movers) <= HK_MAX_MOVERS
log(f"  (iii) {'PASS' if gate_iii else 'FAIL'} -- {len(hk_movers)} mover(s): {hk_movers}")

# ---- (iv) REPRODUCTION ----
log("\n--- (iv) REPRODUCTION GATE ---")
log("  TISSUE half -- night 5 `L-D1-MHCI` deltas (tolerance 0.01):")
repro_hits = 0
repro_detail = {}
for s, pub in REPRO_TISSUE_MHCI.items():
    r = T.get(s)
    got = r["delta"] if r else float("nan")
    ok = abs(got - pub) <= REPRO_TOL_TISSUE
    repro_hits += int(ok)
    repro_detail[s] = {"this_run": got, "published": pub, "ok": bool(ok)}
    log(f"    {s:8s} this run {got:+.4f}  published {pub:+.2f}  diff {got-pub:+.4f}  "
        f"{'OK' if ok else 'MISS'}")
cd276_t = T["CD276"]["delta"] if T.get("CD276") else float("nan")
cd276_ok = abs(cd276_t - REPRO_TISSUE_CD276) <= REPRO_TOL_TISSUE
floor_ok = abs(floor - REPRO_TISSUE_FLOOR) <= 0.001
log(f"    CD276    this run {cd276_t:+.4f}  Sim 44 {REPRO_TISSUE_CD276:+.4f}  "
    f"{'OK' if cd276_ok else 'MISS'}")
log(f"    FLOOR    this run {floor:.4f}  Sim 44 {REPRO_TISSUE_FLOOR:.4f}  "
    f"{'OK' if floor_ok else 'MISS'}")
gate_iv_tissue = (repro_hits >= 6) and cd276_ok and floor_ok
log(f"  TISSUE half: {'PASS' if gate_iv_tissue else 'FAIL'} "
    f"({repro_hits}/8 MHC-I within tol, CD276 {cd276_ok}, floor {floor_ok})")

# ==============================================================================
# ARM B -- DepMap lines (loaded only now, after the tissue gate)
# ==============================================================================
log("\n--- loading DepMap 24Q4 expression for the panel columns (streamed) ---")
want_cols = {c for c in cov_line.values() if c}
# the DepMap matrix's index-column header is the EMPTY STRING, so columns are selected
# BY POSITION rather than by name (a pandas-API detail, not a free choice).
usecols_idx = [0] + [i for i, c in enumerate(expr_header) if i > 0 and c in want_cols]
expr = pd.read_csv(EXPR, usecols=usecols_idx, index_col=0)
expr.index = expr.index.astype(str)
cic_ids = [m for m in cic_models["ModelID"] if m in expr.index]
ew_ids = [m for m in ewing_models["ModelID"] if m in expr.index]
log(f"  CIC-DUX4 lines WITH AN EXPRESSION ROW (ADR-0031, assay named): {len(cic_ids)} -> {cic_ids}")
log(f"  Ewing lines WITH AN EXPRESSION ROW in the 24Q4 EXPRESSION matrix: {len(ew_ids)}")
gate_ii_lines = (len(cic_ids) == 3) and (len(ew_ids) == 24)
log(f"  (ii) line group assignment: {'PASS' if gate_ii_lines else 'FAIL'}")


def line_stats(sym):
    c = cov_line.get(sym)
    if c is None:
        return None
    cv = [float(expr.at[m, c]) for m in cic_ids]
    ev = expr.loc[ew_ids, c].astype(float)
    em = float(ev.median())
    return {
        "column": c, "cic_values": cv, "cic_median": float(np.median(cv)),
        "ewing_median": em, "ewing_min": float(ev.min()), "ewing_max": float(ev.max()),
        "delta": float(np.median(cv)) - em,
        "n_cic_below_ewing_median": int(sum(v < em for v in cv)),
        "n_cic_above_ewing_max": int(sum(v > float(ev.max()) for v in cv)),
        "cic_n_below_expressed_bar": int(sum(v < EXPRESSED_BAR for v in cv)),
        "ewing_n_below_expressed_bar": int((ev < EXPRESSED_BAR).sum()),
    }


L = {s: line_stats(s) for s in PANEL}

log("\n  LINE half reproduction (tolerance 0.05):")
line_repro_ok = True
for s, pub in REPRO_LINE.items():
    got = L[s]["delta"] if L.get(s) else float("nan")
    ok = abs(got - pub) <= REPRO_TOL_LINE
    line_repro_ok &= ok
    log(f"    {s:8s} this run {got:+.4f}  Sim 43 {pub:+.2f}  diff {got-pub:+.4f}  "
        f"{'OK' if ok else 'MISS'}")
gate_iv_lines = bool(line_repro_ok and gate_ii_lines)
log(f"  LINE half: {'PASS' if gate_iv_lines else 'FAIL'}")

verdict["gates"]["iii_housekeeping"] = {"pass": bool(gate_iii), "movers": hk_movers}
verdict["gates"]["iv_reproduction"] = {
    "tissue_pass": bool(gate_iv_tissue), "tissue_mhci_hits": repro_hits,
    "tissue_mhci_detail": repro_detail, "tissue_cd276": cd276_t,
    "floor_this_run": floor, "lines_pass": bool(gate_iv_lines),
    "line_detail": {s: (L[s]["delta"] if L.get(s) else None) for s in REPRO_LINE},
}
ARM_A_OK = gate_i and gate_ii_tissue and gate_iii and gate_iv_tissue
ARM_B_OK = gate_i and gate_iv_lines
log(f"\n>>> ARM A (tissue) INTERPRETABLE: {ARM_A_OK}")
log(f">>> ARM B (lines)  INTERPRETABLE: {ARM_B_OK}")
log(">>> ARM C is EXPLORATORY by declaration (K-46-C0) regardless of the above")
verdict["gates"]["arm_a_interpretable"] = bool(ARM_A_OK)
verdict["gates"]["arm_b_interpretable"] = bool(ARM_B_OK)

# ==============================================================================
# RESULTS
# ==============================================================================
log("\n" + "=" * 88)
log("ARM A -- PRIMARY TUMOUR TISSUE: 14 CIC-DUX4 / 14 patients vs 7 EWSR1-NFATc2")
log("estimator median/median, arithmetic difference, native log2 array intensity,")
log(f"no pseudocount, no fold change; DETECTION FLOOR {floor:.4f}")
log("=" * 88)
hdr = (f"{'gene':10s} {'CICmed':>8s} {'cmpmed':>8s} {'delta':>9s} {'cmpMAX':>8s} "
       f"{'>cmpMAX':>8s} {'floorMgn':>9s} {'at/below':>9s} {'cliff':>7s} {'MWUp':>9s}")
for label, panel in (("UNDER CRITERION", UNDER_CRITERION), ("B7 FAMILY (context)", B7_CONTEXT),
                     ("SIM43/44 LIGANDS (context)", LIGAND_CONTEXT),
                     ("CLASS-I MODULE (context)", CLASSI_CONTEXT)):
    log(f"\n-- {label} --")
    log(hdr)
    for s in panel:
        r = T.get(s)
        if r is None:
            log(f"{s:10s} NO PROBESET -- COVERAGE GAP, never a zero (ADR-0026)")
            continue
        log(f"{s:10s} {r['cic_median']:8.4f} {r['cmp_median']:8.4f} {r['delta']:+9.4f} "
            f"{r['cmp_max']:8.4f} {str(r['cic_above_cmp_max']):>8s} "
            f"{r['margin_above_floor']:+9.4f} {r['cic_n_at_floor']:3d}/14    "
            f"{r['cliffs_delta']:+7.3f} {r['mwu_p']:9.2e}")

log("\n" + "=" * 88)
log("ARM B -- CELL LINES, DepMap 24Q4 expression matrix")
log("the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`,")
log("one of which Cellosaurus labels Rhabdomyosarcoma under the same RRID, and for which")
log("DepMap's own fusion table carries a `CIC--DUX4` junction call (ADR-0032);")
log("3 lines / 2 PATIENTS (ADR-0033).  n = 3 IS A DIRECTION, NOT A PROBABILITY.")
log("CRISPR coverage on this branch is n = 0 -- no dependency claim is made here.")
log("=" * 88)
hdr2 = (f"{'gene':10s} {'EWmed':>8s} {'EWmin':>8s} {'EWmax':>8s} {'CICmed':>8s} "
        f"{'delta':>9s} {'<EWmed':>7s} {'>EWmax':>7s}   CIC values (individually, ADR-0029)")
for label, panel in (("UNDER CRITERION", UNDER_CRITERION), ("B7 FAMILY (context)", B7_CONTEXT),
                     ("SIM43/44 LIGANDS (context)", LIGAND_CONTEXT),
                     ("CLASS-I MODULE (context)", CLASSI_CONTEXT)):
    log(f"\n-- {label} --")
    log(hdr2)
    for s in panel:
        r = L.get(s)
        if r is None:
            log(f"{s:10s} ABSENT from the DepMap matrix -- COVERAGE GAP, never a zero")
            continue
        vals = ", ".join(f"{v:.4f}" for v in r["cic_values"])
        log(f"{s:10s} {r['ewing_median']:8.4f} {r['ewing_min']:8.4f} {r['ewing_max']:8.4f} "
            f"{r['cic_median']:8.4f} {r['delta']:+9.4f} {r['n_cic_below_ewing_median']:3d}/3  "
            f"{r['n_cic_above_ewing_max']:3d}/3    [{vals}]")

log("\n" + "=" * 88)
log("ARM C -- MATERIAL-AXIS DECOMPOSITION (EXPLORATORY, K-46-C0; NO CRITERION FIRES)")
log("same platform (GPL17811), same provider, same BRANCH; ONLY the material axis varies.")
log("IB120 empty-vector CELL LINE n = 2  vs  CIC-DUX4 PRIMARY TUMOURS n = 14.")
log("n = 2 IS A DIRECTION AND NOTHING MORE.  No p-value and no Cliff's delta is computed.")
log("It decomposes ONE of Sim 44's FOUR confounded axes and CANNOT adjudicate the confound.")
log("=" * 88)
log(f"{'gene':10s} {'IB120_EV':>9s} {'CICtissue':>10s} {'delta_mat':>10s} {'IB120_sh':>9s} "
    f"{'delta_KD':>9s}")
for s in list(UNDER_CRITERION) + list(B7_CONTEXT) + list(LIGAND_CONTEXT) + list(CLASSI_CONTEXT):
    r = T.get(s)
    if r is None:
        continue
    log(f"{s:10s} {r['ib120_ev_median']:9.4f} {r['cic_median']:10.4f} "
        f"{r['delta_material_ev_minus_tissue']:+10.4f} {r['ib120_sh_median']:9.4f} "
        f"{r['delta_knockdown_sh_minus_ev']:+9.4f}")
mat_deltas = [T[s]["delta_material_ev_minus_tissue"] for s in PANEL
              if T.get(s) and s not in HOUSEKEEPING]
log(f"\n  MEDIAN |material delta| over the non-housekeeping panel: "
    f"{float(np.median([abs(x) for x in mat_deltas])):.4f}  (n = {len(mat_deltas)} genes)")
log("  Read this as: how much the SAME GENES move when ONLY the material changes, on one")
log("  platform.  It is a magnitude for comparison with Sim 44's enrichment losses, not a")
log("  claim about any gene.")

# ==============================================================================
# CRITERIA
# ==============================================================================
log("\n" + "=" * 88)
log("CRITERIA -- evaluated exactly as declared in the docstring above")
log("=" * 88)

tv, lv = T.get("VTCN1"), L.get("VTCN1")
b1_a = (tv is not None) and (tv["cic_median"] <= floor)
b1_b = (lv is not None) and (lv["cic_median"] < EXPRESSED_BAR)
b1_c = (tv is not None) and (tv["delta"] <= 0)
b1 = bool(b1_a or b1_b or b1_c)
log("\n[K-46-B1] -- `VTCN1`/B7-H4 as a viable CD276 replacement for the s7.4 pairing")
log(f"  (a) CIC-DUX4 TISSUE median <= floor?            "
    f"{tv['cic_median']:.4f} vs {floor:.4f}  -> {b1_a}")
log(f"  (b) CIC-DUX4 LINE median < EXPRESSED bar (1.0)? "
    f"{lv['cic_median']:.4f}  -> {b1_b}")
log(f"  (c) TISSUE delta <= 0?                          "
    f"{tv['delta']:+.4f}  -> {b1_c}")
log(f"  >>> K-46-B1 {'FIRES -- the claim FAILS' if b1 else 'DOES NOT FIRE'}")

b2_a = (lv is not None) and (lv["n_cic_above_ewing_max"] == 3)
b2_b = (tv is not None) and tv["cic_above_cmp_max"]
b2 = bool(b2_a and b2_b)
log("\n[K-46-B2] -- the STRONGER claim: complete separation in BOTH strata")
log(f"  (a) all 3 CIC line values > Ewing MAX?   "
    f"{lv['n_cic_above_ewing_max']}/3 (Ewing max {lv['ewing_max']:.4f})  -> {b2_a}")
log(f"  (b) CIC tissue median > comparator MAX?  "
    f"{tv['cic_median']:.4f} vs {tv['cmp_max']:.4f}  -> {b2_b}")
log(f"  >>> K-46-B2 {'PASSES' if b2 else 'DOES NOT PASS'}")

log("\n[K-46-C0] Arm C EXPLORATORY -- NO CRITERION EVALUATED. As declared.")

verdict["criteria"] = {
    "K-46-B1": {"fires": b1, "clause_a_tissue_at_floor": bool(b1_a),
                "clause_b_line_below_expressed": bool(b1_b),
                "clause_c_tissue_delta_le_0": bool(b1_c)},
    "K-46-B2": {"passes": b2, "clause_a_lines_above_ewing_max": bool(b2_a),
                "clause_b_tissue_above_cmp_max": bool(b2_b)},
    "K-46-C0": "exploratory -- no criterion evaluated",
}
verdict["arms"] = {
    "A_tissue": {s: T[s] for s in PANEL if T.get(s)},
    "B_lines": {s: L[s] for s in PANEL if L.get(s)},
    "detection_floor": floor, "expressed_bar": EXPRESSED_BAR,
}

# ==============================================================================
# per-gene CSV + checksums
# ==============================================================================
with open(os.path.join(HERE, "sim46_per_gene.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["gene", "panel_role", "probeset", "tissue_cic_median", "tissue_cmp_median",
                "tissue_delta", "tissue_cmp_max", "tissue_cic_above_cmp_max",
                "tissue_margin_above_floor", "tissue_cliffs_delta", "tissue_mwu_p",
                "line_ewing_median", "line_ewing_max", "line_cic_median", "line_delta",
                "line_n_cic_below_ewing_median", "line_n_cic_above_ewing_max",
                "line_cic_values", "armC_ib120ev_median", "armC_delta_material"])
    roles = {**{k: "UNDER_CRITERION" for k in UNDER_CRITERION},
             **{k: "B7_CONTEXT" for k in B7_CONTEXT},
             **{k: "LIGAND_CONTEXT" for k in LIGAND_CONTEXT},
             **{k: "CLASSI_CONTEXT" for k in CLASSI_CONTEXT},
             **{k: "HOUSEKEEPING" for k in HOUSEKEEPING}}
    for s in PANEL:
        t, l = T.get(s), L.get(s)
        w.writerow([
            s, roles[s], (t or {}).get("probeset"),
            (t or {}).get("cic_median"), (t or {}).get("cmp_median"), (t or {}).get("delta"),
            (t or {}).get("cmp_max"), (t or {}).get("cic_above_cmp_max"),
            (t or {}).get("margin_above_floor"), (t or {}).get("cliffs_delta"),
            (t or {}).get("mwu_p"),
            (l or {}).get("ewing_median"), (l or {}).get("ewing_max"), (l or {}).get("cic_median"),
            (l or {}).get("delta"), (l or {}).get("n_cic_below_ewing_median"),
            (l or {}).get("n_cic_above_ewing_max"),
            ";".join(f"{v:.4f}" for v in (l or {}).get("cic_values", [])),
            (t or {}).get("ib120_ev_median"), (t or {}).get("delta_material_ev_minus_tissue"),
        ])

log("\n--- input checksums, computed THIS SESSION from the bytes on disk (ADR-0027) ---")
sums = {}
for p in (SERIES, PLATFORM, EXPR, MODEL):
    h = sha256(p)
    sums[os.path.basename(p)] = {"bytes": os.path.getsize(p), "sha256": h, "path": p}
    log(f"  {os.path.basename(p):52s} {os.path.getsize(p):>12d} B  {h}")
verdict["input_checksums"] = sums

with open(os.path.join(HERE, "sim46_verdict.json"), "w") as f:
    json.dump(verdict, f, indent=2, default=str)
log("\nwrote sim46_verdict.json, sim46_per_gene.csv, run_log.txt")
log("DONE")
_log_fh.close()
