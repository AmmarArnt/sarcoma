#!/usr/bin/env python3
r"""
Sim 37 LEG 4 — POST-HOC, NOT PRE-REGISTERED. Declared as post-hoc in RESULTS.md and in the
register row, as night 12's Sim 35 Part G and tonight's Sim 36 Part D were.

WHY IT EXISTS. Leg 1's pre-registered kill `K-37-B1` FIRED (module percentile delta +1.403 vs a
+2.000 bar, 3 v 3 p = 1.0000), but the per-gene table underneath it is strongly split:

    *PSMB9* +18.85, *TAP1* +14.37, *PSMB8* +9.27, *HLA-E* +5.20 percentile points UP
    *NLRC5* -3.71, *HLA-C* -3.60, *HLA-B* -2.34 percentile points DOWN

Before that split is written down as "the peptide-loading arm rises", one alternative has to be
excluded. **A percentile rank is invariant under a global monotone RESCALING, which is what a
pure compositional artefact is — but it is NOT invariant under a shape change.** If p300/CBP
inhibition preferentially collapses the HIGHLY EXPRESSED, enhancer-driven end of the
transcriptome, then every LOWLY expressed gene gains rank for free. *TAP1* (1.53 FPKM),
*PSMB9* (0.65) and *PSMB8* (2.12) are exactly such genes at baseline, and *HLA-B* (85.2),
*HLA-C* (6.37) and *ACTB* (1449) are at the other end.

THE TEST: an EXPRESSION-MATCHED null. For each module gene, compare its percentile delta against
the percentile deltas of all other detected genes in the same baseline-expression decile.

ESTIMATOR AND THRESHOLDS, DECLARED BEFORE THIS COMPUTATION
  * Baseline expression = mean FPKM over the three control replicates.
  * Deciles: 10 equal-count bins over the 22,091 detected symbols, by baseline expression.
  * For each module gene: its percentile-delta's own percentile within its decile's distribution
    of percentile deltas (0 = most negative). A gene "rises above its expression class" if that
    within-decile percentile is >= **90**; it "falls below" at <= **10**.
  * Panel statistic: median within-decile percentile across the scored module genes; the panel
    rises above its expression class if that median is >= 90, is indistinguishable from it in
    [10, 90], and falls below at <= 10. Under the null of no module-specific effect the expected
    median is 50.
  * The same statistic is computed for the five-gene housekeeping panel and the 20-gene second
    stable set, as controls, and for the pre-declared SPLIT: a LOADING sub-panel
    (*TAP1*, *TAP2*, *PSMB8*, *PSMB9*, *B2M*, *HLA-E*) and a HEAVY-CHAIN sub-panel
    (*HLA-A*, *HLA-B*, *HLA-C*). That split is taken from this lane's OWN prior nights
    (Sim 17's module-wide-vs-allele-specific finding and night 6's *HLA-B* bivalency result), not
    from tonight's per-gene table, and is stated here before the numbers are read.
  * NO threshold in `run_sim37.py` is changed by this file. `K-37-B1` stays FIRED as declared.
"""
import csv
import gzip
import json
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "34-d1-class-i-transactivator-newprovider", "data",
                   "GSE165729_Bosnakovski_etal_FPKM_Expression_Values.csv.gz")
FLOOR, NDEC, HI, LO = 1.0, 10, 90.0, 10.0

CLASS_I = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2", "NLRC5", "HLA-E", "PSMB8", "PSMB9"]
LOADING = ["TAP1", "TAP2", "PSMB8", "PSMB9", "B2M", "HLA-E"]
HEAVY = ["HLA-A", "HLA-B", "HLA-C"]
HOUSE = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
STABLE2 = ["RPL13A", "RPS18", "RPL37A", "RPLP1", "RPS29", "EEF1A1", "EIF4A2", "UBC", "UBB",
           "PGK1", "TPI1", "ALDOA", "ENO1", "LDHA", "PKM", "VCP", "CANX", "CALR", "HSPA8", "YWHAZ"]

mat = {}
with gzip.open(SRC, "rt", encoding="utf8", errors="replace") as f:
    rd = csv.reader(f)
    hdr = next(rd)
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

ic, i24 = [0, 1, 2], [6, 7, 8]
det = [g for g, v in mat.items() if float(np.nanmax(v)) >= FLOOR]
sub = np.vstack([mat[g] for g in det])
idx = {g: k for k, g in enumerate(det)}
pct = np.zeros_like(sub)
for s in range(sub.shape[1]):
    pct[:, s] = stats.rankdata(sub[:, s], method="average") / sub.shape[0] * 100.0
delta = pct[:, i24].mean(axis=1) - pct[:, ic].mean(axis=1)
base = sub[:, ic].mean(axis=1)

dec = np.digitize(base, np.percentile(base, np.arange(10, 100, 10)))
print(f"detected {len(det)} symbols; decile sizes {np.bincount(dec).tolist()}")
print("decile baseline-FPKM ranges:")
for d in range(NDEC):
    b = base[dec == d]
    print(f"  decile {d}: n={len(b):5d}  FPKM {b.min():10.4f} .. {b.max():10.4f}  "
          f"median percentile-delta {np.median(delta[dec == d]):+7.3f}")


def within_decile(g):
    k = idx[g]
    d = dec[k]
    pool = delta[dec == d]
    return float((pool < delta[k]).mean() * 100), int(d), float(delta[k]), float(base[k])


def panel(name, genes):
    rows = []
    for g in genes:
        if g not in idx:
            rows.append({"gene": g, "status": "below floor"})
            continue
        wp, d, dl, b = within_decile(g)
        rows.append({"gene": g, "decile": d, "baseline_fpkm": b, "percentile_delta": dl,
                     "within_decile_percentile": wp,
                     "verdict": "ABOVE its expression class" if wp >= HI else
                                ("BELOW its expression class" if wp <= LO else "indistinguishable")})
    sc = [r["within_decile_percentile"] for r in rows if "within_decile_percentile" in r]
    med = float(np.median(sc)) if sc else float("nan")
    print(f"\n{name}  (n scored {len(sc)}) -> median within-decile percentile {med:.1f} "
          f"[50 expected under the null; >=90 rises above its class, <=10 falls below]")
    for r in rows:
        if "within_decile_percentile" in r:
            print(f"    {r['gene']:<7} baseline {r['baseline_fpkm']:9.3f} (decile {r['decile']})  "
                  f"delta {r['percentile_delta']:+7.3f}  within-decile pct "
                  f"{r['within_decile_percentile']:6.2f}  {r['verdict']}")
        else:
            print(f"    {r['gene']:<7} {r['status']}")
    return {"median_within_decile_percentile": med, "genes": rows}


out = {"post_hoc": True, "pre_registered": False, "panels": {}}
for nm, gs in [("CLASS-I MODULE (all 10)", CLASS_I), ("LOADING sub-panel", LOADING),
               ("HEAVY-CHAIN sub-panel", HEAVY), ("HOUSEKEEPING (night 11's anchor)", HOUSE),
               ("SECOND STABLE SET (20)", STABLE2)]:
    out["panels"][nm] = panel(nm, gs)

ld = out["panels"]["LOADING sub-panel"]["median_within_decile_percentile"]
hv = out["panels"]["HEAVY-CHAIN sub-panel"]["median_within_decile_percentile"]
print(f"\nSPLIT READ: loading {ld:.1f} vs heavy-chain {hv:.1f} "
      f"(difference {ld - hv:+.1f} percentile points within matched expression classes)")
out["split"] = {"loading_median": ld, "heavy_median": hv, "difference": ld - hv}

with open(os.path.join(HERE, "sim37_leg4_verdict.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\nwrote sim37_leg4_verdict.json")
