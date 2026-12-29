#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sim 46 ADDENDUM -- the SXY enhanceosome, the IFN receiver, and a DIRECT measurement of the
                   saturation explanation for the NLRC5 -> HLA-B dissociation.

Night 18 (2026-12-29), V4 lane.  Written and saved BEFORE execution.
RESEARCH / HYPOTHESIS GENERATION ONLY (SCOPE.md).  Disease phenotype, not a person.

WHY: `L-D1-TRANSACTIVATOR-UNCOUPLED` (night 17) records that a 2.6050 log2 rise in `NLRC5`
delivered 0.0379 log2 in `HLA-B`, and names SATURATION as the unexcluded alternative a critic
should reach for first, on the grounds that "`HLA-B` starts at 10.3010 on an array whose
observed maximum is 14.6250".  That argument uses the MAXIMUM OF THE WHOLE ARRAY, taken over
all probesets.  The relevant quantity is the maximum attained BY THE `HLA-B` PROBESET ITSELF
WITHIN THE SAME SERIES.  That is measurable on data already on disk and is measured here.

The same arms also let the step BETWEEN the transactivator and the heavy chain be examined:
`NLRC5` is an obligate coactivator that acts through the SXY module and requires the
enhanceosome (RFX5/RFXAP/RFXANK, NFY, CREB1/ATF1).  And `L-V4-IFN-INPUT` (0.45) asserts the
driver blocks the IFN RECEIVER, which the receiver chain itself can be inspected against.

FREE CHOICES -- IDENTICAL to run_sim46.py and restated rather than re-derived (ADR-0030):
  * Estimator `median`/`median`; contrast = arithmetic difference of medians on native log2
    array intensity; NO pseudocount, NO fold change.
  * DETECTION FLOOR = 2.1546, the 10th percentile over the 21 pooled primary-tumour samples,
    recomputed in run_sim46.py this session and reproducing Sim 44 exactly.
  * Knockdown arm: `median` over 4 IB120 shRNA samples minus `median` over 2 IB120
    empty-vector samples.  n = 4 vs 2.
  * Mover bar |delta| > 1.0, anchor: Sim 44's declared housekeeping bar, unchanged.

CRITERIA, DECLARED BEFORE THE COMPUTATION
  K-46-D0  SATURATION TEST (a measurement, not a criterion -- it has no pass/fail, it
           REPLACES an assertion with a number).  Report the maximum value the `HLA-B`
           probeset `3106_at` attains ANYWHERE in the 31-sample series, and the headroom
           above IB120's empty-vector value.  Also report the same for `B2M` and `HLA-A`.
           Pre-registered reading, written before the number is seen:
             * headroom >= 2.0 log2  -> a HARD CEILING at 10.30 is EXCLUDED on this probeset;
               COMPRESSION (sub-linear response below the ceiling) remains UNEXCLUDED, and
               the distinction must be carried in the sentence.
             * headroom < 0.5 log2   -> saturation is the LEADING explanation and
               `L-D1-TRANSACTIVATOR-UNCOUPLED` should be driven DOWN, not up.
             * in between            -> indeterminate; say so.

  K-46-D1  ENHANCEOSOME SUFFICIENCY.  Claim under test: "the step limiting heavy-chain
           response to a rising transactivator is a MISSING SXY-ENHANCEOSOME COMPONENT."
           FIRES -- i.e. the claim FAILS -- if, in CIC-DUX4 PRIMARY TUMOURS, EVERY one of
           `RFX5`, `RFXAP`, `RFXANK`, `NFYA`, `NFYB`, `NFYC`, `CREB1`, `ATF1` is BOTH
             (i) above the detection floor, AND
             (ii) not lower than the comparator by more than the mover bar (delta > -1.0).
           i.e. if the enhanceosome looks INTACT in tissue, a missing component cannot be
           the explanation.  This criterion is designed to fire: the enhanceosome genes are
           broadly expressed housekeeping-like factors and the expectation recorded here,
           before the run, is that it FIRES.

  K-46-D2  IFN-RECEIVER INTEGRITY, bearing on `L-V4-IFN-INPUT` (0.45).  Report `IFNGR1`,
           `IFNGR2`, `JAK1`, `JAK2`, `STAT1`, `IRF1` in both arms.  NO criterion is attached:
           transcript abundance of a receptor cannot establish that signalling works, and
           PMID 37092726's mechanism is PROTEIN-INTERACTION-LEVEL (DUX4 binds STAT1 and
           reduces bound STAT1 at ISG promoters), which an expression table CANNOT see.
           Declared NO-CRITERION in advance so that an intact-looking receiver cannot be
           read as refuting that paper.

  K-46-D3  `CIITA` is reported as a CLASS-II SPECIFICITY CONTROL, under no criterion.
"""

import gzip
import json
import os

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SERIES = os.path.join(REPO, "sims", "44-primary-tumour-ligand-replication", "data",
                      "GSE60740_series_matrix.txt.gz")
PLATFORM = os.path.join(REPO, "sims", "44-primary-tumour-ligand-replication", "data",
                        "GPL17811_table.txt")

FLOOR = 2.1546
MOVER_BAR = 1.0

ENHANCEOSOME = {"RFX5": 5993, "RFXAP": 5994, "RFXANK": 8625, "NFYA": 4800,
                "NFYB": 4801, "NFYC": 4802, "CREB1": 1385, "ATF1": 466}
RECEIVER = {"IFNGR1": 3459, "IFNGR2": 3460, "JAK1": 3716, "JAK2": 3717,
            "STAT1": 6772, "IRF1": 3659}
CONTROL = {"CIITA": 4261, "NLRC5": 84166, "HLA-B": 3106, "HLA-A": 3105, "B2M": 567,
           "TAP1": 6890, "PSMB9": 5698}
ALL = {**ENHANCEOSOME, **RECEIVER, **CONTROL}

out = open(os.path.join(HERE, "addendum_log.txt"), "w")


def log(m=""):
    print(m)
    out.write(str(m) + "\n")
    out.flush()


# probeset map
e2p = {}
with open(PLATFORM, errors="replace") as f:
    for i, line in enumerate(f):
        if line.startswith(("^", "!", "#")):
            continue
        p = line.rstrip("\n").split("\t")
        if len(p) < 2:
            continue
        try:
            e2p.setdefault(int(p[1]), p[0])
        except ValueError:
            continue

# series
titles = accs = None
with gzip.open(SERIES, "rt", errors="replace") as f:
    for line in f:
        if line.startswith("!Sample_title"):
            titles = [x.strip('"') for x in line.rstrip("\n").split("\t")][1:]
        elif line.startswith("!Sample_geo_accession"):
            accs = [x.strip('"') for x in line.rstrip("\n").split("\t")][1:]
        elif line.startswith("!series_matrix_table_begin"):
            break
G = {"cic": [], "cmp": [], "ev": [], "sh": [], "hmsc": []}
for a, t in zip(accs, titles):
    tl = t.lower()
    if "cic-dux4 tumor biopsy" in tl:
        G["cic"].append(a)
    elif "ewsr1-nfatc2 tumor" in tl:
        G["cmp"].append(a)
    elif "ib120" in tl and "empty vector" in tl:
        G["ev"].append(a)
    elif "ib120" in tl and "shrna" in tl:
        G["sh"].append(a)
    elif "hmsc" in tl:
        G["hmsc"].append(a)

rows, cols = {}, None
with gzip.open(SERIES, "rt", errors="replace") as f:
    intbl = False
    for line in f:
        if line.startswith("!series_matrix_table_begin"):
            intbl = True
            continue
        if line.startswith("!series_matrix_table_end"):
            break
        if not intbl:
            continue
        p = [x.strip('"') for x in line.rstrip("\n").split("\t")]
        if cols is None:
            cols = p[1:]
            continue
        try:
            rows[p[0]] = [float(x) if x not in ("", "NA", "null") else np.nan for x in p[1:]]
        except ValueError:
            continue
M = pd.DataFrame.from_dict(rows, orient="index", columns=cols)

log("=" * 88)
log("SIM 46 ADDENDUM -- enhanceosome / IFN receiver / saturation measurement")
log("night 18 (2026-12-29) -- criteria declared in the docstring BEFORE this run")
log("=" * 88)
log(f"groups: CIC tissue {len(G['cic'])} | cmp tissue {len(G['cmp'])} | "
    f"IB120 EV {len(G['ev'])} | IB120 shRNA {len(G['sh'])} | hMSC {len(G['hmsc'])}")
log(f"DETECTION FLOOR carried from run_sim46.py: {FLOOR}")

res = {}

# ---------------- K-46-D0 : SATURATION, MEASURED ----------------
log("\n" + "=" * 88)
log("[K-46-D0] SATURATION -- a MEASUREMENT that replaces an assertion with a number")
log("The night-17 argument used the maximum of the WHOLE ARRAY over all probesets (14.6250).")
log("The relevant quantity is the maximum attained BY THAT PROBESET within THIS series.")
log("=" * 88)
sat = {}
for g in ("HLA-B", "HLA-A", "B2M", "NLRC5"):
    pr = e2p[ALL[g]]
    v = M.loc[pr].astype(float)
    ev = float(np.median(M.loc[pr, G["ev"]].astype(float)))
    gmax = float(v.max())
    argmax = v.idxmax()
    headroom = gmax - ev
    sat[g] = {"probeset": pr, "ib120_ev": ev, "probeset_max_in_series": gmax,
              "argmax_sample": argmax, "headroom_log2": headroom,
              "series_wide_max_all_probesets": float(M.max().max())}
    log(f"  {g:7s} probeset {pr:>10s}  IB120-EV {ev:7.4f}  "
        f"MAX for this probeset anywhere in the 31 samples {gmax:7.4f} ({argmax})  "
        f"HEADROOM {headroom:+7.4f} log2")
log(f"\n  (for reference, the series-wide maximum over ALL probesets is "
    f"{float(M.max().max()):.4f} -- the figure night 17 used)")
hb = sat["HLA-B"]["headroom_log2"]
if hb >= 2.0:
    d0 = ("HARD CEILING EXCLUDED on this probeset; COMPRESSION remains UNEXCLUDED "
          "and must be carried in the sentence")
elif hb < 0.5:
    d0 = "SATURATION IS THE LEADING EXPLANATION -- drive the row DOWN"
else:
    d0 = "INDETERMINATE"
log(f"\n  >>> K-46-D0 reading, per the rule declared before the number was seen: {d0}")
res["K-46-D0"] = {"saturation": sat, "reading": d0, "hla_b_headroom": hb}


def stats(g):
    pr = e2p.get(ALL[g])
    if pr is None or pr not in M.index:
        return None
    cic = M.loc[pr, G["cic"]].astype(float).values
    cmp_ = M.loc[pr, G["cmp"]].astype(float).values
    ev = M.loc[pr, G["ev"]].astype(float).values
    sh = M.loc[pr, G["sh"]].astype(float).values
    try:
        p = float(mannwhitneyu(cic, cmp_, alternative="two-sided").pvalue)
    except ValueError:
        p = float("nan")
    return {"probeset": pr, "cic_med": float(np.median(cic)), "cmp_med": float(np.median(cmp_)),
            "delta_tissue": float(np.median(cic)) - float(np.median(cmp_)),
            "cic_above_floor": bool(float(np.median(cic)) > FLOOR),
            "margin_above_floor": float(np.median(cic)) - FLOOR, "mwu_p": p,
            "ev_med": float(np.median(ev)), "sh_med": float(np.median(sh)),
            "delta_kd": float(np.median(sh)) - float(np.median(ev))}


S = {g: stats(g) for g in ALL}

# ---------------- K-46-D1 : ENHANCEOSOME ----------------
log("\n" + "=" * 88)
log("[K-46-D1] SXY ENHANCEOSOME SUFFICIENCY -- designed to fire")
log("=" * 88)
log(f"{'gene':8s} {'CICmed':>8s} {'cmpmed':>8s} {'dTISSUE':>9s} {'>floor':>7s} "
    f"{'margin':>8s} {'MWUp':>9s} {'IB120EV':>8s} {'IB120sh':>8s} {'dKD':>8s}")
intact = []
for g in ENHANCEOSOME:
    r = S[g]
    if r is None:
        log(f"{g:8s} NO PROBESET -- COVERAGE GAP, never a zero (ADR-0026)")
        intact.append(None)
        continue
    ok = r["cic_above_floor"] and (r["delta_tissue"] > -MOVER_BAR)
    intact.append(ok)
    log(f"{g:8s} {r['cic_med']:8.4f} {r['cmp_med']:8.4f} {r['delta_tissue']:+9.4f} "
        f"{str(r['cic_above_floor']):>7s} {r['margin_above_floor']:+8.4f} {r['mwu_p']:9.2e} "
        f"{r['ev_med']:8.4f} {r['sh_med']:8.4f} {r['delta_kd']:+8.4f}"
        f"{'' if ok else '   <-- NOT intact by the declared test'}")
d1_fires = all(x is True for x in intact)
log(f"\n  >>> K-46-D1 {'FIRES -- a missing enhanceosome component CANNOT be the explanation'
                      if d1_fires else 'DOES NOT FIRE -- at least one component fails the test'}")
res["K-46-D1"] = {"fires": bool(d1_fires),
                  "per_gene": {g: S[g] for g in ENHANCEOSOME}}

# ---------------- K-46-D2 : IFN RECEIVER (NO CRITERION) ----------------
log("\n" + "=" * 88)
log("[K-46-D2] IFN RECEIVER -- REPORTED, NO CRITERION ATTACHED (declared in advance).")
log("Transcript abundance of a receptor CANNOT establish that signalling works, and PMID")
log("37092726's mechanism is protein-interaction-level (DUX4 binds STAT1, reducing bound")
log("STAT1 and Pol-II at ISG promoters) -- an expression table CANNOT see it.  An")
log("intact-looking receiver here does NOT refute that paper.")
log("=" * 88)
log(f"{'gene':8s} {'CICmed':>8s} {'cmpmed':>8s} {'dTISSUE':>9s} {'margin':>8s} "
    f"{'MWUp':>9s} {'IB120EV':>8s} {'IB120sh':>8s} {'dKD':>8s}")
for g in RECEIVER:
    r = S[g]
    if r is None:
        log(f"{g:8s} NO PROBESET -- COVERAGE GAP")
        continue
    log(f"{g:8s} {r['cic_med']:8.4f} {r['cmp_med']:8.4f} {r['delta_tissue']:+9.4f} "
        f"{r['margin_above_floor']:+8.4f} {r['mwu_p']:9.2e} {r['ev_med']:8.4f} "
        f"{r['sh_med']:8.4f} {r['delta_kd']:+8.4f}")
res["K-46-D2"] = {"no_criterion": True, "per_gene": {g: S[g] for g in RECEIVER}}

# ---------------- K-46-D3 : controls ----------------
log("\n" + "=" * 88)
log("[K-46-D3] CONTROLS -- `CIITA` class-II specificity control + the contested nodes")
log("=" * 88)
log(f"{'gene':8s} {'CICmed':>8s} {'cmpmed':>8s} {'dTISSUE':>9s} {'margin':>8s} "
    f"{'IB120EV':>8s} {'IB120sh':>8s} {'dKD':>8s}")
for g in CONTROL:
    r = S[g]
    if r is None:
        log(f"{g:8s} NO PROBESET -- COVERAGE GAP")
        continue
    log(f"{g:8s} {r['cic_med']:8.4f} {r['cmp_med']:8.4f} {r['delta_tissue']:+9.4f} "
        f"{r['margin_above_floor']:+8.4f} {r['ev_med']:8.4f} {r['sh_med']:8.4f} "
        f"{r['delta_kd']:+8.4f}")
res["K-46-D3"] = {"per_gene": {g: S[g] for g in CONTROL}}

with open(os.path.join(HERE, "sim46_addendum_verdict.json"), "w") as f:
    json.dump(res, f, indent=2, default=str)
log("\nwrote sim46_addendum_verdict.json, addendum_log.txt")
log("DONE")
out.close()
