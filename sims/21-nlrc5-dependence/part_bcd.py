#!/usr/bin/env python
"""
Sim 21 parts B, C and D — after K-R0 fired on part A.

NIGHT 6 (2026-12-22). Research simulation only — NOT medical advice, NOT a diagnosis.

----------------------------------------------------------------------------------------------
WHY THESE PARTS EXIST
----------------------------------------------------------------------------------------------
Part A's pre-registered knockdown control K-R0 FIRED: in GSE202852 the siNLRC5 median log2FC is
-0.322 against a -0.5 bar. Diagnosis of the failure (reported, not hidden):

  NLRC5 is INTERFERON-INDUCIBLE. In EndoC-betaH1 at baseline it sits at 0.508 (effectively off) and
  rises to 51.652 under IFNa — a ~100x induction. There is nothing to deplete in the untreated arm,
  so averaging the two conditions was A SPECIFICATION ERROR ON MY PART, the same class of error as
  night 5's K3-pr-C threshold.

  BUT THE REPAIRED CRITERION DOES NOT RESCUE IT EITHER: restricted to the IFN arm, where the target
  is expressed, the knockdown is a median 27.2% (log2FC -0.447, p = 9.8e-4) — still short of -0.5.
  A 27% depletion of a transactivator cannot decide which downstream genes depend on it.

  So GSE202852 is reported as NOT ADEQUATE for the decisive test, on both specifications. Part B
  runs it anyway as EXPLORATORY and DIRECTIONAL ONLY, clearly labelled, because a weak knockdown
  can still show direction.

Part C is the OPPOSITE DIRECTION (GSE22064, NLRC5 gain of function in Jurkat).

Part D is the real attack, and it is better than the knockdown on every axis that matters here:
DepMap 24Q4 co-expression across ~1,400 cell lines, WITH A PARTIAL CORRELATION CONTROLLING FOR
GLOBAL INTERFERON TONE — which is the confound that makes naive MHC-I co-expression uninformative.
It also has a round-cell sarcoma subset, so unlike parts A-C it is not P4-pathway-only.

----------------------------------------------------------------------------------------------
PRE-REGISTERED FOR PART D — fixed before Part D was first executed
----------------------------------------------------------------------------------------------
K-D0  CONTROL, FIRST. Housekeeping genes must show |rho| < 0.2 with NLRC5 while the class-I
      module shows higher. If housekeeping correlates as strongly, the matrix carries a global
      covariate and nothing is attributable. NOT TESTABLE if it fails.

K-D1  THE SEPARATION TEST. The register's claim requires TAP1/PSMB9 to be MORE NLRC5-coupled than
      HLA-B. FIRES IF HLA-B's partial correlation with NLRC5 is >= the machinery's.

K-D2  IFN-TONE CONFOUND. If controlling for a global IFN signature abolishes the NLRC5-module
      correlation entirely (all partial |rho| < 0.15), then NLRC5 is a bystander marker of IFN
      tone rather than a transactivator, and the whole NLRC5 lead collapses.
"""
import gzip
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DEP = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"
ACCESS_DATE = "2026-12-22"

CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
MACHINERY = ["TAP1", "TAP2", "PSMB8", "PSMB9", "B2M", "TAPBP"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA", "HPRT1", "SDHA", "YWHAZ"]
# a global IFN signature used as the covariate to partial out
IFN_SIG = ["IFIT1", "IFIT3", "MX1", "OAS1", "ISG15", "STAT1", "STAT2", "IRF9", "IRF1", "OASL"]

out = {"access_date": ACCESS_DATE}

# =============================================================== PART B
print("=" * 94)
print("PART B — GSE202852 IFN-arm only. EXPLORATORY / DIRECTIONAL ONLY.")
print("  K-R0 fired; the knockdown is 27%. Nothing here may be quoted as a decisive result.")
print("=" * 94)
with gzip.open(DATA / "GSE202852_processed_data.tsv.gz", "rt") as fh:
    df = pd.read_csv(fh, sep="\t")
df = df[df["gene_type"] == "protein_coding"].set_index("gene_name")
cols = [c for c in df.columns if re.match(r"^(NT|IFN)-\d+h-si(CT|NLRC5)-exp\d+$", c)]
pairs = []
for c in cols:
    m = re.match(r"^(IFN)-(\d+h)-siNLRC5-(exp\d+)$", c)
    if m:
        ctl = f"IFN-{m.group(2)}-siCT-{m.group(3)}"
        if ctl in df.columns:
            pairs.append((c, ctl))
print(f"  {len(pairs)} IFN-arm siNLRC5/siCT pairs")


def lfc_ifn(g):
    if g not in df.index:
        return None
    row = df.loc[g]
    if isinstance(row, pd.DataFrame):
        row = row.iloc[0]
    return np.array([np.log2((float(row[k]) + 1) / (float(row[c]) + 1)) for k, c in pairs])


partB = {}
print(f"  {'gene':8s} {'median log2FC':>14s} {'p':>10s}")
for g in ["NLRC5"] + CLASS_I + MACHINERY + ["HLA-E"]:
    v = lfc_ifn(g)
    if v is None:
        continue
    p = stats.wilcoxon(v).pvalue
    partB[g] = {"median_lfc": float(np.median(v)), "p": float(p)}
    print(f"  {g:8s} {np.median(v):+14.3f} {p:10.3g}")
hk_b = [float(np.median(lfc_ifn(g))) for g in HOUSEKEEPING if lfc_ifn(g) is not None]
print(f"  {'HK median':8s} {np.median(hk_b):+14.3f}")
mach_b = float(np.median([partB[g]["median_lfc"] for g in MACHINERY if g in partB]))
print(f"\n  DIRECTIONAL READ: HLA-B {partB.get('HLA-B',{}).get('median_lfc',float('nan')):+.3f} vs "
      f"machinery median {mach_b:+.3f} vs housekeeping {np.median(hk_b):+.3f}")
out["partB_exploratory"] = {"n_pairs": len(pairs), "genes": partB,
                            "housekeeping_median": float(np.median(hk_b)),
                            "machinery_median": mach_b,
                            "status": "EXPLORATORY ONLY — K-R0 fired, knockdown 27%"}

# =============================================================== PART C
print("\n" + "=" * 94)
print("PART C — GSE22064, NLRC5 GAIN of function (Jurkat). Opposite direction.")
print("=" * 94)
partC = None
try:
    import GEOparse
    gse = GEOparse.get_GEO(geo="GSE22064", destdir=str(DATA), silent=True, include_data=True)
    # GROUPING per the series' own overall_design: WT and Walker B are the FUNCTIONALLY ACTIVE
    # forms; GFP, Walker A and Walker AB are the functionally INACTIVE comparators.
    # ORDER MATTERS: 'gfp' appears in EVERY title (the constructs are GFP-tagged), so the Walker
    # and WT tests must be made BEFORE any 'gfp' test. An earlier version of this script got that
    # wrong and misassigned gfp-nlrc5-wt to 'inactive'; the bug and its fix are recorded here.
    active, inactive = [], []
    for gsm, s in gse.gsms.items():
        t = " ".join(s.metadata.get("title", [])).lower()
        if "walker ab" in t:
            grp = "inactive"          # nucleotide binding AND hydrolysis dead
        elif "walker a" in t:
            grp = "inactive"          # binding dead
        elif "walker b" in t:
            grp = "active"            # hydrolysis dead but functionally active per the authors
        elif "wt" in t or "wild" in t:
            grp = "active"            # must precede the bare-GFP test
        elif "gfp" in t:
            grp = "inactive"          # bare GFP control
        else:
            grp = None
        print(f"    {gsm}: '{t[:55]}' -> {grp}")
        if grp == "active":
            active.append(gsm)
        elif grp == "inactive":
            inactive.append(gsm)
    pl = gse.gpls[list(gse.gpls.keys())[0]].table
    print(f"    platform columns: {list(pl.columns)[:6]}")
    symcol = next((c for c in pl.columns if "gene_assignment" in c.lower()
                   or c.lower() in ("gene symbol", "symbol")), None)

    def sym(x):
        if not isinstance(x, str):
            return None
        if symcol and "assignment" in symcol.lower():
            p = x.split("//")
            return p[1].strip() if len(p) > 1 else None
        return x.strip()

    mapping = dict(zip(pl[pl.columns[0]].astype(str), pl[symcol].map(sym)))

    # The GEO VALUE column on this series is LINEAR intensity, not log2 (an earlier version of
    # this script assumed log2 and produced nonsense like "+4314 log2"). Detected, not assumed:
    probe_scale = None

    def vec(gsms):
        global probe_scale
        acc = {}
        for gsm in gsms:
            t = gse.gsms[gsm].table
            if t is None or t.empty:
                continue
            vals = t["VALUE"].astype(float)
            if probe_scale is None:
                probe_scale = "linear" if float(vals.max()) > 100 else "log2"
                print(f"    VALUE scale detected: {probe_scale} (max {vals.max():.1f})")
            for pid, val in zip(t["ID_REF"].astype(str), vals):
                s = mapping.get(pid)
                if s:
                    acc.setdefault(s, []).append(float(val))
        # collapse probes per gene, then put on log2 so the result is a fold change
        return {k: float(np.log2(np.mean(v) + 1)) if probe_scale == "linear"
                else float(np.mean(v)) for k, v in acc.items()}

    va, vi = vec(active), vec(inactive)
    partC = {g: va[g] - vi[g] for g in CLASS_I + MACHINERY + ["NLRC5", "HLA-E"]
             if g in va and g in vi}
    print(f"\n  {len(active)} active vs {len(inactive)} inactive — n = 2 vs 3, NO within-group")
    print(f"  replicates. DIRECTIONAL ONLY; no p-value is computed and none should be.")
    print(f"  {'gene':8s} {'active - inactive (log2)':>26s}")
    for g in ["NLRC5"] + CLASS_I + MACHINERY:
        if g in partC:
            print(f"  {g:8s} {partC[g]:+26.3f}")
    hk_c = [va[g] - vi[g] for g in HOUSEKEEPING if g in va and g in vi]
    if hk_c:
        print(f"  {'HK median':8s} {np.median(hk_c):+26.3f}")
        partC["_housekeeping_median"] = float(np.median(hk_c))
        partC["_scale"] = probe_scale
        partC["_n_active"] = len(active)
        partC["_n_inactive"] = len(inactive)
except Exception as e:
    print(f"  GSE22064 FAILED: {type(e).__name__} {str(e)[:120]}")
    print("  Recorded as NOT EVALUABLE — no value invented.")
out["partC_gain_of_function"] = partC

# =============================================================== PART D
print("\n" + "=" * 94)
print("PART D — DepMap 24Q4 co-expression, ~1,400 lines, WITH IFN-TONE PARTIAL CORRELATION")
print("=" * 94)
expr_f = DEP / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
model_f = DEP / "Model.csv"
if not expr_f.exists():
    print(f"  {expr_f} missing — PART D NOT RUN")
else:
    want = set(["NLRC5"] + CLASS_I + MACHINERY + HOUSEKEEPING + IFN_SIG + ["HLA-E"])
    hdr = pd.read_csv(expr_f, nrows=0)
    colmap = {}
    for c in hdr.columns[1:]:
        g = c.split(" (")[0]
        if g in want:
            colmap[c] = g
    print(f"  resolved {len(colmap)}/{len(want)} genes in the matrix")
    E = pd.read_csv(expr_f, usecols=[hdr.columns[0]] + list(colmap.keys()))
    E = E.rename(columns={hdr.columns[0]: "ModelID"}).rename(columns=colmap).set_index("ModelID")
    E = E.dropna()
    print(f"  {E.shape[0]} cell lines x {E.shape[1]} genes after dropna")

    M = pd.read_csv(model_f)
    idc = "ModelID" if "ModelID" in M.columns else M.columns[0]
    subtype_col = next((c for c in ("OncotreeSubtype", "Subtype", "OncotreePrimaryDisease")
                        if c in M.columns), None)
    M = M.set_index(idc)
    rc_mask = M[subtype_col].astype(str).str.contains(
        "Ewing|Desmoplastic|Round Cell|CIC", case=False, na=False) if subtype_col else None
    rc_lines = [i for i in E.index if rc_mask is not None and i in rc_mask.index and rc_mask[i]]
    print(f"  round-cell subset: {len(rc_lines)} lines "
          f"({subtype_col})")

    ifn_cols = [g for g in IFN_SIG if g in E.columns]
    E["_IFN"] = E[ifn_cols].mean(axis=1)
    print(f"  IFN tone signature from {len(ifn_cols)} genes: {ifn_cols}")

    def partial_spearman(x, y, z):
        """Spearman of x,y controlling for z, via rank residuals."""
        rx, ry, rz = (stats.rankdata(x), stats.rankdata(y), stats.rankdata(z))
        bx = np.polyfit(rz, rx, 1); by = np.polyfit(rz, ry, 1)
        ex = rx - np.polyval(bx, rz); ey = ry - np.polyval(by, rz)
        return stats.spearmanr(ex, ey)

    def analyse(idx, label):
        sub = E.loc[idx]
        rows = {}
        print(f"\n  --- {label} (n = {len(sub)}) ---")
        print(f"  {'gene':9s} {'rho(NLRC5)':>11s} {'p':>10s} {'partial rho':>12s} {'p':>10s}")
        for g in CLASS_I + MACHINERY + ["HLA-E"] + HOUSEKEEPING:
            if g not in sub.columns:
                continue
            r = stats.spearmanr(sub["NLRC5"], sub[g])
            pr = partial_spearman(sub["NLRC5"].values, sub[g].values, sub["_IFN"].values)
            rows[g] = {"rho": float(r.statistic), "p": float(r.pvalue),
                       "partial_rho": float(pr.statistic), "partial_p": float(pr.pvalue)}
            print(f"  {g:9s} {r.statistic:11.3f} {r.pvalue:10.2g} "
                  f"{pr.statistic:12.3f} {pr.pvalue:10.2g}")
        return rows

    all_rows = analyse(E.index, "ALL LINES")
    rc_rows = analyse(rc_lines, "ROUND-CELL SUBSET") if len(rc_lines) >= 10 else None

    # ---- K-D0 control
    print("\n  [K-D0] CONTROL — housekeeping must not correlate as strongly as the module")
    hk_r = np.median([abs(all_rows[g]["rho"]) for g in HOUSEKEEPING if g in all_rows])
    mod_r = np.median([abs(all_rows[g]["rho"]) for g in CLASS_I + MACHINERY if g in all_rows])
    k_d0 = not (mod_r > hk_r and hk_r < 0.2)
    print(f"    housekeeping median |rho| {hk_r:.3f} · module median |rho| {mod_r:.3f}")
    print(f"    ==> K-D0 {'FAILS — NOT TESTABLE' if k_d0 else 'PASSES'}")

    if not k_d0:
        # ---- K-D1 separation
        print("\n  [K-D1] THE SEPARATION TEST — machinery vs HLA-B, on PARTIAL correlation")
        hb = all_rows["HLA-B"]["partial_rho"]
        mach_pr = [all_rows[g]["partial_rho"] for g in MACHINERY if g in all_rows]
        mm = float(np.median(mach_pr))
        print(f"    HLA-B partial rho      {hb:.3f}")
        print(f"    machinery median       {mm:.3f}  "
              f"({', '.join(f'{g} {all_rows[g]['partial_rho']:.2f}' for g in MACHINERY if g in all_rows)})")
        print(f"    HLA-A {all_rows['HLA-A']['partial_rho']:.3f} · "
              f"HLA-C {all_rows['HLA-C']['partial_rho']:.3f}")
        k_d1 = not (mm > hb + 0.05)
        print(f"    PREDICTION: machinery MORE NLRC5-coupled than HLA-B")
        print(f"    ==> K-D1 {'FIRES — does not separate as predicted' if k_d1 else 'does NOT fire'}")

        # ---- K-D2 IFN confound
        print("\n  [K-D2] IFN-TONE CONFOUND — does partialling out IFN abolish the coupling?")
        mod_pr = np.median([abs(all_rows[g]["partial_rho"]) for g in CLASS_I + MACHINERY
                            if g in all_rows])
        k_d2 = mod_pr < 0.15
        print(f"    module median |partial rho| {mod_pr:.3f} (raw was {mod_r:.3f})")
        print(f"    ==> K-D2 {'FIRES — NLRC5 is an IFN bystander' if k_d2 else 'does NOT fire — coupling survives'}")

        out["partD"] = {"n_lines": int(E.shape[0]), "n_roundcell": len(rc_lines),
                        "ifn_signature": ifn_cols,
                        "K-D0": "PASS", "K-D1_fired": bool(k_d1), "K-D2_fired": bool(k_d2),
                        "hla_b_partial": hb, "machinery_median_partial": mm,
                        "all_lines": all_rows, "round_cell": rc_rows}
    else:
        out["partD"] = {"K-D0": "FAIL", "verdict": "NOT TESTABLE", "all_lines": all_rows}

(DATA / "sim21_parts_bcd.json").write_text(json.dumps(out, indent=1, default=str))
print("\nwrote data/sim21_parts_bcd.json")
print("Research simulation / hypothesis generation only. Not medical advice.")
