#!/usr/bin/env python
"""
Sim 61 (PROVISIONAL NUMBER — the lead assigns the final one) — is the ARREST confound on the
night-20 WEE1 result SEPARABLE with public data?   Night 22 (2027-01-01), V3 Synthetic-Lethality.

Research simulation / hypothesis generation only. Not medical advice. Unit of analysis: a disease
phenotype (SCOPE.md). Nothing here concerns any individual's regimen.

QUESTION. Night 20 (Sim 52 §5d): WEE1 mRNA RISES on CIC-DUX4 knockdown (+0.909 median, 4/4
contrasts of GSE248116; +0.914 in IB120/GSE60740) while the execution module FALLS. A knockdown of a
proliferative driver is also an ARREST, so "the fusion directly suppresses WEE1" and "WEE1 rises
because cells arrest" predict the same sign. Can an arrest imposed by a route UNRELATED to WEE1 /
the checkpoint / the fusion be used to subtract the arrest-attributable component?

DESIGN (stated before any number is read).
  fusion arm  : GSE248116 (CDS1, CDS2; 4 siRNA contrasts, 1 replicate each) and GSE60740 / IB120
                (1 shRNA contrast, array).  Read exactly as Sim 52 read them.
  arrest arms : GSE279738 (A673, EW8, TC32 = three Ewing lines, ribociclib vs DMSO, 48-h IC50,
                RSEM TPM);  GSE295260 (LS8817 liposarcoma, palbociclib vs cycling, days 3-28,
                DESeq2-normalised counts; and MCF7 fulvestrant+palbociclib vs cycling, raw counts).
                CDK4/6 inhibition acts upstream of RB; it does not touch WEE1, CDK1 Y15 or the
                fusion. The LS8817 DOXORUBICIN arm is a DNA-DAMAGE route — it loads the very
                checkpoint under test — and is reported as a NEGATIVE CONTROL for "unrelated",
                never as an unrelated arm.
  SUBTRACTION : pred_c(g) = slope_arm(g) * modDelta_c ;  slope_arm(g) = delta_arm(g)/modDelta_arm.
                residual_c(g) = obs_c(g) - pred_c(g). Assumes ADDITIVITY (arrest and direct effect
                do not interact) and ROUTE/BACKGROUND INVARIANCE of the arrest transcriptome —
                BOTH are assumptions, and the sim reports the evidence bearing on the second.

===============================  SECTION 0 — DECLARATIONS  ====================================
All free choices are fixed here, before the first data file is opened (ADR-0030).

ESTIMATORS (a pseudocount is part of the statistic)
  E1  RSEM TPM (GSE279738):       x = log2(TPM + 1).          delta = mean_treated(x) - mean_ctrl(x)
  E2  GSE248116 counts -> CPM:    x = log2(CPM + 1), CPM = 1e6*count/library_size, duplicate symbols
                                  summed at COUNT level (as Sim 52). delta = x_KD - x_CTRL (1 rep).
  E3  GSE295260 DESeq2-normalised counts (LS8817):  x = log2(norm + 1).  delta = mean_t - mean_c.
  E4  GSE295260 MCF7 raw counts:  x = log2(CPM + 1).                       delta = mean_t - mean_c.
  E5  GSE60740 / IB120 array (already log2): delta = shRNA - empty vector (1 contrast), Entrez-mapped
                                  exactly as Sim 52 (symbol -> Entrez from the DepMap column header).
  All deltas are log2 units on an ADDITIVE scale. Pseudocount +1 everywhere, in the unit of that
  matrix (TPM / CPM / normalised count); it is not comparable across matrices for genes near the floor.

ARREST MODULE (the magnitude-matching axis)
  MOD  = MSigDB Hallmark E2F_TARGETS (release 2023.2.Hs, file sha256 printed below) MINUS EXCL.
  MOD2 = Hallmark G2M_CHECKPOINT minus EXCL (sensitivity only).
  EXCL = every gene under test or known/claimed fusion-direct, so the module cannot be circular:
         WEE1 PKMYT1 CDK1 CDK2 CCNE1 CCNE2 CDC25A CDC25B CDC25C CHEK1 ATR CDKN1A POLE POLE2
         (WEE1 IS a member of Hallmark E2F_TARGETS; CCNE1, CDK1, CDC25A/B, CHEK1, CDKN1A, POLE too.)
  modDelta = MEDIAN over module genes passing the detection floor of the per-gene delta.
  DETECTION FLOOR DET = mean linear-unit expression over the contrast's samples >= 1.0
         (1 TPM / 1 CPM / 1 normalised count; the conventional "expressed" line, NOT calibrated on
          these data). For the array: mean(x_KD, x_ctrl) >= 2.1546 (F3 = Sim 52's array floor,
          IMPORTED not recomputed). Sensitivity reruns at 0.5 and 2.0 are printed.
  MIN_MODULE_GENES = 50 passing genes. Anchor: the module has ~190 members after EXCL; <25% passing
         means the contrast cannot support a median. Below it, the contrast is VOID, not adjusted.

ADEQUACY GATES — evaluated FIRST, in this order, and a failed bar is NOT re-cut (ADR-0034)
  G0a  The fusion arm is itself an arrest: modDelta < 0 in >= 4 of the 5 fusion contrasts
       (4 GSE248116 + IB120). If not, the premise of the confound is absent in these data.
  G0b  Each arrest arm is ADEQUATE iff  modDelta_arm <= 0.5 * max_c(modDelta_c)  (both negative,
       max_c = the WEAKEST fusion-contrast fall) — i.e. the arrest arm falls at least HALF as far as
       the weakest fusion contrast. Anchor: the fusion arm's own measured fall. An arm that fell
       less than half would force a >2x linear extrapolation; declared inadmissible.
  G0c  The arm's module has >= MIN_MODULE_GENES passing genes.
  G1   SIGN AGREEMENT: the delta(WEE1) of the ADEQUATE arrest arms agrees in sign in >= 75% of arms
       and the number of adequate arms is >= 3. If not, the arrest component is NOT TRANSFERABLE
       across route/background and the subtraction is NOT IDENTIFIED — a result, not a failure.
  NEGATIVE-CONTROL GATE NC: the subtraction applied to the fusion read-outs ETV4, ETV5, SPRY4,
       DUSP6 must leave them (|predicted| < 0.25 * |observed|). A method that subtracts everything
       is a method that separates nothing.

DECISION CATEGORIES for WEE1 (anchored on Sim 52's published GSE248116 spread: four contrasts
  +0.7586 .. +1.0380, range 0.2794, median +0.9090):
  EXPLAINED-BY-ARREST : |median residual| <= 0.28   (= the contrast-to-contrast range itself)
  SURVIVES-SUBTRACTION: median residual >= +0.60    (= two-thirds of the observed median)
  PARTIAL             : anything between;  INDETERMINATE: a gate failed.
  These are MAGNITUDE-and-SURVIVES-CONFOUNDING bars, not existence bars: a residual that is merely
  "above zero" does not count.

DESCRIPTIVE ONLY (no bar, reported): CDKN1A (p21) delta in every arm; genome-wide Spearman between the
  GSE248116 median fusion delta and each arrest arm's delta; WEE1's percentile rank in each.

n_lines / n_patients (ADR-0033) and labelling resource (ADR-0032) are printed from DepMap 24Q4
  Model.csv (OncotreeSubtype, PatientID). ADR-0031: this sim contains NO CRISPR number. The CIC
  branch contributes EXPRESSION only (CDS1, CDS2, IB120); no CIC-branch arrest arm exists in any
  dataset this sim read.
===============================================================================================
"""
import gzip, os, re, sys, json, io, hashlib, tarfile
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
D61 = os.path.join(HERE, "data")
D47 = os.path.join(os.path.dirname(HERE), "47-ccnd2-driver-independence", "data")
PSEUDO = 1.0
DET = 1.0
F3_ARRAY = 2.1546
MIN_MOD = 50
EXCL = set("WEE1 PKMYT1 CDK1 CDK2 CCNE1 CCNE2 CDC25A CDC25B CDC25C CHEK1 ATR CDKN1A POLE POLE2".split())
AXIS = ["WEE1", "PKMYT1", "CDK1", "CCNE1", "CCNE2", "CDC25A", "CDC25C", "CDK2", "CHEK1", "CDC25B", "ATR", "CDKN1A"]
CTRL = ["ETV4", "ETV5", "SPRY4", "DUSP6"]
OUT = {}


def say(*a):
    print(*a, flush=True)


def head(t):
    say("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# --------------------------------------------------------------------------- provenance
head("SECTION 1 — PROVENANCE (ADR-0031/32/33), built before any arm is read")
gmt_path = os.path.join(D61, "msigdb", "h.all.v2023.2.Hs.symbols.gmt")
say("Hallmark GMT sha256:", sha(gmt_path))
sets = {}
for ln in open(gmt_path):
    p = ln.rstrip("\n").split("\t")
    sets[p[0]] = set(p[2:])
MOD = sorted(sets["HALLMARK_E2F_TARGETS"] - EXCL)
MOD2 = sorted(sets["HALLMARK_G2M_CHECKPOINT"] - EXCL)
say(f"E2F_TARGETS raw {len(sets['HALLMARK_E2F_TARGETS'])} -> MOD {len(MOD)} after EXCL; "
    f"G2M_CHECKPOINT raw {len(sets['HALLMARK_G2M_CHECKPOINT'])} -> MOD2 {len(MOD2)}")
say("EXCL members that ARE in E2F_TARGETS:", sorted(EXCL & sets["HALLMARK_E2F_TARGETS"]))

model = pd.read_csv(os.path.join(D47, "Model.csv"),
                    usecols=["ModelID", "StrippedCellLineName", "OncotreeSubtype", "PatientID"])
for nm in ["A673", "EW8", "TC32", "LS8817", "MCF7"]:
    r = model[model.StrippedCellLineName == nm]
    say(f"DepMap 24Q4 Model.csv  {nm:7s}: " + (
        "; ".join(f"{x.ModelID} {x.OncotreeSubtype} {x.PatientID}" for x in r.itertuples())
        if len(r) else "NOT IN Model.csv (a coverage gap, not a disagreement)"))
OUT["provenance"] = dict(
    fusion_arm="GSE248116 CDS1,CDS2 (n_lines 2, n_patients NOT ESTABLISHED) + GSE60740 IB120 (n_lines 1)",
    arrest_ewing="GSE279738 A673/EW8/TC32: n_lines 3; n_patients 3 (PT-IAac7b, PT-m8xCzo, PT-eQaQl0)",
    arrest_lipo="GSE295260 LS8817: n_lines 1, n_patients 1 (patient-derived)",
    arrest_breast="GSE295260 MCF7: n_lines 1")

# --------------------------------------------------------------------------- helpers
def mean_delta(X, t_cols, c_cols):
    return X[t_cols].mean(axis=1) - X[c_cols].mean(axis=1)


def passing(lin_mean, floor=DET):
    return lin_mean >= floor


def mod_delta(delta, passmask, genes):
    g = [x for x in genes if x in delta.index and bool(passmask.get(x, False))]
    return (float(np.median(delta.loc[g])) if len(g) else float("nan")), len(g)


def contrast(name, delta, passmask, source, extra=None):
    md, n = mod_delta(delta, passmask, MOD)
    md2, n2 = mod_delta(delta, passmask, MOD2)
    row = dict(name=name, source=source, modDelta=md, n_mod=n, modDelta2=md2, n_mod2=n2)
    for g in AXIS + CTRL:
        row[g] = float(delta.get(g, np.nan)) if g in delta.index else np.nan
        row[g + "_pass"] = bool(passmask.get(g, False)) if g in delta.index else False
    if extra:
        row.update(extra)
    return row


# --------------------------------------------------------------------------- FUSION ARM
head("SECTION 2 — FUSION ARM (read as Sim 52 read it; the numbers must reproduce Sim 52 §5b/§5c)")
cnt = pd.read_csv(os.path.join(D47, "GSE248116_All_samples_data_counts.tsv.gz"), sep="\t", index_col=0)
ens2sym = {re.sub(r"\..*", "", str(i).rsplit("_", 1)[0]): str(i).rsplit("_", 1)[-1] for i in cnt.index}
cnt.index = [str(i).rsplit("_", 1)[-1] for i in cnt.index]
cnt = cnt.groupby(level=0).sum()
cpm = cnt / cnt.sum(axis=0) * 1e6
xcpm = np.log2(cpm + PSEUDO)


def fcol(cols, *needles):
    for c in cols:
        if all(n.upper() in c.upper() for n in needles):
            return c


fusion = []
fusion_vecs = []
for line in ["CDS1", "CDS2"]:
    c = fcol(cnt.columns, line, "CTRL")
    for kd in ["KDQ", "KDS"]:
        k = fcol(cnt.columns, line, kd)
        d = xcpm[k] - xcpm[c]
        pm = ((cpm[k] + cpm[c]) / 2) >= DET
        fusion.append(contrast(f"{line}_{kd}", d, pm, "GSE248116 E2"))
        fusion_vecs.append(d)
say("fusion contrasts built:", [f["name"] for f in fusion])

# IB120 array, mapped via Entrez taken from the DepMap header (as Sim 52 DEFECT-3 fix)
hdr = pd.read_csv(os.path.join(D47, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"), nrows=0).columns[1:]
sym2ent = {}
for h in hdr:
    m = re.match(r"^(.+) \((\d+)\)$", h)
    if m:
        sym2ent[m.group(1)] = m.group(2)
lines_ = gzip.open(os.path.join(D47, "GSE60740_series_matrix.txt.gz"), "rt", errors="replace").readlines()
tl = [l for l in lines_ if l.startswith("!Sample_title")][0]
stitles = [t.strip('"\n ') for t in tl.split("\t")[1:]]
start = next(i for i, l in enumerate(lines_) if l.startswith("!series_matrix_table_begin"))
end = next(i for i, l in enumerate(lines_) if l.startswith("!series_matrix_table_end"))
mat = pd.read_csv(os.path.join(D47, "GSE60740_series_matrix.txt.gz"), sep="\t", skiprows=start + 1,
                  nrows=end - start - 2, index_col=0)
gstart = next(i for i, l in enumerate(open(os.path.join(D47, "GPL17811_table.txt"), errors="replace").readlines())
              if l.startswith("!platform_table_begin"))
gpl = pd.read_csv(os.path.join(D47, "GPL17811_table.txt"), sep="\t", low_memory=False, skiprows=gstart + 1)
gpl["ENTREZ_GENE_ID"] = gpl["ENTREZ_GENE_ID"].astype(str).str.split(".").str[0]
ib = [i for i, s_ in enumerate(stitles) if "IB120" in s_.upper()]
kd_i = [i for i in ib if "SH" in stitles[i].upper()]
ev_i = [i for i in ib if i not in kd_i]
say("IB120 knockdown cols:", [stitles[i] for i in kd_i], "| empty-vector cols:", [stitles[i] for i in ev_i])
ent2probes = {}
for p, e in zip(gpl["ID"].astype(str), gpl["ENTREZ_GENE_ID"]):
    if p in mat.index:
        ent2probes.setdefault(e, []).append(p)
dv, mm = {}, {}
for sym, e in sym2ent.items():
    pr = ent2probes.get(e)
    if not pr:
        continue
    k = float(np.median(mat.loc[pr, mat.columns[kd_i]].values))
    v = float(np.median(mat.loc[pr, mat.columns[ev_i]].values))
    dv[sym] = k - v
    mm[sym] = (k + v) / 2
dv, mm = pd.Series(dv), pd.Series(mm)
IB = contrast("IB120_shRNA", dv, mm >= F3_ARRAY, "GSE60740 E5")
fusion.append(IB)
say(f"IB120 WEE1 delta = {IB['WEE1']:.4f} (Sim 52 §5c: +0.9143);  ETV4 {IB['ETV4']:.4f} (Sim 52: -3.9652)")

# --------------------------------------------------------------------------- ARREST ARMS
head("SECTION 3 — ARREST ARMS (sample-level read first, ADR-0038)")
arrest = []
arrest_vecs = {}

# 3a GSE279738 ribociclib, Ewing
rs = os.path.join(D61, "GSE279738", "rsem")
tpm = {}
for fn in sorted(os.listdir(rs)):
    m = re.match(r"(GSM\d+)_EWS_(\w+?)_(DMSO|Ribo|Copan|Combo)_(\d+)_PE", fn)
    if not m:
        continue
    df = pd.read_csv(os.path.join(rs, fn), sep="\t", usecols=["gene_id", "TPM"])
    s = df.groupby("gene_id")["TPM"].sum()
    tpm[(m.group(2), m.group(3), m.group(4))] = s
say("GSE279738 sample-level inventory (line, arm, rep):", sorted(tpm.keys()))
TP = pd.DataFrame({k: v for k, v in tpm.items()})
for line in ["A673", "EW8", "TC32"]:
    cc = [k for k in TP.columns if k[0] == line and k[1] == "DMSO"]
    tc = [k for k in TP.columns if k[0] == line and k[1] == "Ribo"]
    X = np.log2(TP + PSEUDO)
    d = mean_delta(X, tc, cc)
    lin = (TP[tc].mean(axis=1) + TP[cc].mean(axis=1)) / 2
    r = contrast(f"{line}_ribociclib", d, passing(lin), "GSE279738 E1",
                 dict(n_t=len(tc), n_c=len(cc), route="CDK4/6i (unrelated)"))
    arrest.append(r)
    arrest_vecs[r["name"]] = d
# also the copanlisib single-agent arms are reported as DESCRIPTIVE controls (PI3K route, not an arrest arm)
for line in ["A673", "EW8", "TC32"]:
    cc = [k for k in TP.columns if k[0] == line and k[1] == "DMSO"]
    tc = [k for k in TP.columns if k[0] == line and k[1] == "Copan"]
    X = np.log2(TP + PSEUDO)
    d = mean_delta(X, tc, cc)
    lin = (TP[tc].mean(axis=1) + TP[cc].mean(axis=1)) / 2
    r = contrast(f"{line}_copanlisib", d, passing(lin), "GSE279738 E1",
                 dict(n_t=len(tc), n_c=len(cc), route="PI3K inhibitor (not an arrest arm; descriptive)"))
    arrest.append(r)

# 3b GSE295260 LS8817
nm = pd.read_csv(os.path.join(D61, "GSE295260", "GSE295260_Normalized_by_DESeq2_RNA_counts_matrix.csv.gz"),
                 index_col=0)
nm.index = [ens2sym.get(re.sub(r"\..*", "", i), None) for i in nm.index]
nm = nm[nm.index.notna()]
nm = nm.groupby(level=0).sum()
say(f"LS8817 normalised matrix mapped to symbols via GSE248116's ENSG_symbol index: {nm.shape}")
say("LS8817 columns:", list(nm.columns))
XL = np.log2(nm + PSEUDO)
cyc = [c for c in nm.columns if "Cycling" in c]
for arm, tag, route in [("Palbo", "palbociclib", "CDK4/6i (unrelated)"),
                        ("Doxo", "doxorubicin", "DNA damage (NOT unrelated — loads the checkpoint; negative control)")]:
    for day in ["day3", "day14", "day21"]:
        tc = [c for c in nm.columns if arm in c and c.endswith(day)]
        if not tc:
            continue
        d = mean_delta(XL, tc, cyc)
        lin = (nm[tc].mean(axis=1) + nm[cyc].mean(axis=1)) / 2
        r = contrast(f"LS8817_{tag}_{day}", d, passing(lin), "GSE295260 E3",
                     dict(n_t=len(tc), n_c=len(cyc), route=route))
        arrest.append(r)
        arrest_vecs[r["name"]] = d
    if arm == "Palbo":
        tc = [c for c in nm.columns if arm in c and c.endswith("day28")]
        d = mean_delta(XL, tc, cyc)
        lin = (nm[tc].mean(axis=1) + nm[cyc].mean(axis=1)) / 2
        r = contrast("LS8817_palbociclib_day28", d, passing(lin), "GSE295260 E3",
                     dict(n_t=len(tc), n_c=len(cyc), route=route))
        arrest.append(r)
        arrest_vecs[r["name"]] = d

# 3c MCF7 fulvestrant + palbociclib
mc = pd.read_csv(os.path.join(D61, "GSE295260", "GSE295260_MCF7_RNA_counts_Cycling.vs.FulvPalbo.clean.txt.gz"),
                 sep="\t", index_col=0)
mc.index = [ens2sym.get(re.sub(r"\..*", "", i), None) for i in mc.index]
mc = mc[mc.index.notna()].groupby(level=0).sum()
mcpm = mc / mc.sum(axis=0) * 1e6
say("MCF7 columns:", [c.split("_Aligned")[0] for c in mc.columns])
fp = [c for c in mc.columns if "FP" in c and not c.startswith("001Day1")]
cy = [c for c in mc.columns if "Cycling" in c]
XM = np.log2(mcpm + PSEUDO)
d = mean_delta(XM, fp, cy)
lin = (mcpm[fp].mean(axis=1) + mcpm[cy].mean(axis=1)) / 2
r = contrast("MCF7_fulv+palbo_dayGE3", d, passing(lin), "GSE295260 E4",
             dict(n_t=len(fp), n_c=len(cy), route="CDK4/6i + fulvestrant (unrelated to WEE1/fusion; ER arm confound)"))
arrest.append(r)
arrest_vecs[r["name"]] = d

# --------------------------------------------------------------------------- GATES
head("SECTION 4 — ADEQUACY GATES, evaluated BEFORE the subtraction statistic (ADR-0034)")
fm = [f["modDelta"] for f in fusion]
say("fusion modDelta (E2F module minus EXCL):", {f["name"]: round(f["modDelta"], 4) for f in fusion},
    "n_mod:", {f["name"]: f["n_mod"] for f in fusion})
g0a_n = sum(1 for v in fm if v < 0)
G0a = g0a_n >= 4 and len(fm) == 5
say(f"G0a fusion arm is itself an arrest: modDelta<0 in {g0a_n}/{len(fm)} -> {'PASS' if G0a else 'FAIL'}")
weakest = max(fm)  # least negative
say(f"weakest fusion-contrast fall = {weakest:.4f}; G0b bar: arrest-arm modDelta <= {0.5*weakest:.4f}")
rows = []
for r in arrest:
    unrelated = "unrelated" in r["route"] and "NOT unrelated" not in r["route"] and "not an arrest" not in r["route"]
    r["G0b"] = bool(r["modDelta"] <= 0.5 * weakest) if np.isfinite(r["modDelta"]) else False
    r["G0c"] = r["n_mod"] >= MIN_MOD
    r["eligible"] = bool(unrelated and r["G0b"] and r["G0c"] and G0a)
    rows.append((r["name"], round(r["modDelta"], 4), r["n_mod"], r["G0b"], r["G0c"], r["eligible"], r["route"][:38]))
say(pd.DataFrame(rows, columns=["arm", "modDelta", "n_mod", "G0b", "G0c", "ELIGIBLE", "route"]).to_string(index=False))
elig = [r for r in arrest if r["eligible"]]
say(f"eligible unrelated-route arrest arms: {len(elig)}")
sgn = [np.sign(r["WEE1"]) for r in elig]
G1 = len(elig) >= 3 and (max(sgn.count(1.0), sgn.count(-1.0)) / max(len(sgn), 1) >= 0.75)
say(f"G1 sign agreement of WEE1 delta across eligible arms: {sgn} -> {'PASS' if G1 else 'FAIL (subtraction NOT IDENTIFIED)'}")

# --------------------------------------------------------------------------- RESULTS
head("SECTION 5 — WHAT EVERY ARREST ARM DID TO WEE1 and p21 (descriptive, all arms incl. non-eligible)")
tab = pd.DataFrame([{k: (round(r[k], 3) if isinstance(r[k], float) else r[k])
                     for k in ["name", "modDelta", "n_mod", "WEE1", "CDKN1A", "CCNE1", "CDK1", "PKMYT1", "eligible"]}
                    for r in arrest])
say(tab.to_string(index=False))
say("\nFusion contrasts, same columns:")
say(pd.DataFrame([{k: (round(r[k], 3) if isinstance(r[k], float) else r[k])
                   for k in ["name", "modDelta", "n_mod", "WEE1", "CDKN1A", "CCNE1", "CDK1", "PKMYT1"]}
                  for r in fusion]).to_string(index=False))

head("SECTION 6 — SUBTRACTION (only if G0a, >=1 eligible arm; decision only if G1 passes)")
res = {}
if G0a and elig:
    fus = {f["name"]: f for f in fusion}
    for g in ["WEE1"] + [x for x in AXIS if x != "WEE1"] + CTRL:
        preds = {}
        for f in fusion:
            ps = []
            for a in elig:
                s = a[g] / a["modDelta"] if np.isfinite(a[g]) else np.nan
                ps.append(s * f["modDelta"])
            preds[f["name"]] = float(np.nanmedian(ps))
        obs = {f["name"]: f[g] for f in fusion}
        resid = {k: obs[k] - preds[k] for k in obs}
        res[g] = dict(obs_median=float(np.nanmedian(list(obs.values()))),
                      pred_median=float(np.nanmedian(list(preds.values()))),
                      resid_median=float(np.nanmedian(list(resid.values()))),
                      per_contrast={k: dict(obs=round(obs[k], 3), pred=round(preds[k], 3), resid=round(resid[k], 3))
                                    for k in obs})
    say(pd.DataFrame({g: {"obs_median": round(v["obs_median"], 3), "arrest_pred": round(v["pred_median"], 3),
                          "residual": round(v["resid_median"], 3)} for g, v in res.items()}).T.to_string())
    nc = {g: abs(res[g]["pred_median"]) < 0.25 * abs(res[g]["obs_median"]) for g in CTRL if g in res}
    say("NEGATIVE-CONTROL GATE (fusion read-outs must be left alone):", nc, "->",
        "PASS" if all(nc.values()) else "FAIL")
    w = res["WEE1"]
    say("\nper-contrast WEE1:", w["per_contrast"])
    if not G1:
        verdict = "INDETERMINATE (G1 failed — arrest component not transferable across route/background)"
    elif not all(nc.values()):
        verdict = "INDETERMINATE (negative-control gate failed)"
    elif abs(w["resid_median"]) <= 0.28:
        verdict = "EXPLAINED-BY-ARREST"
    elif w["resid_median"] >= 0.60:
        verdict = "SURVIVES-SUBTRACTION"
    else:
        verdict = "PARTIAL"
    say(f"\n*** K-61-W1 verdict for WEE1: {verdict}  (obs {w['obs_median']:+.3f}, arrest-predicted "
        f"{w['pred_median']:+.3f}, residual {w['resid_median']:+.3f}) ***")
    # slope heterogeneity
    sl = {a["name"]: a["WEE1"] / a["modDelta"] for a in elig}
    say("per-arm slope d(WEE1)/d(module):", {k: round(v, 3) for k, v in sl.items()})
    lo, hi = min(sl.values()), max(sl.values())
    say(f"slope range {lo:.3f} .. {hi:.3f}")
    OUT["verdict"] = verdict
else:
    say("NO ELIGIBLE ARM or G0a failed -> subtraction not performed. The bar is NOT re-cut.")
    OUT["verdict"] = "NOT PERFORMED"
OUT["res"] = res

# --------------------------------------------------------------------------- sensitivities
head("SECTION 7 — SENSITIVITIES (reported, none re-cuts a gate)")
# 7a module choice: G2M sensitivity on modDelta2
say("modDelta2 (G2M_CHECKPOINT minus EXCL):",
    {r["name"]: (round(r["modDelta2"], 3), r["n_mod2"]) for r in fusion + arrest})
# 7b detection-floor sensitivity on the E2F module for GSE248116 + GSE279738 ribociclib
for fl in (0.5, 2.0):
    out = {}
    for line in ["A673", "EW8", "TC32"]:
        cc = [k for k in TP.columns if k[0] == line and k[1] == "DMSO"]
        tc = [k for k in TP.columns if k[0] == line and k[1] == "Ribo"]
        d = mean_delta(np.log2(TP + PSEUDO), tc, cc)
        lin = (TP[tc].mean(axis=1) + TP[cc].mean(axis=1)) / 2
        out[line] = tuple(round(x, 3) if isinstance(x, float) else x for x in mod_delta(d, lin >= fl, MOD))
    fo = {}
    for f, dvec in zip(fusion[:4], fusion_vecs):
        k = f["name"]
        line, kd = k.split("_")
        c = fcol(cnt.columns, line, "CTRL")
        kk = fcol(cnt.columns, line, kd)
        pm = ((cpm[kk] + cpm[c]) / 2) >= fl
        fo[k] = tuple(round(x, 3) if isinstance(x, float) else x for x in mod_delta(dvec, pm, MOD))
    say(f"floor {fl}: ribociclib modDelta,n = {out} | fusion modDelta,n = {fo}")

# 7c genome-wide similarity (descriptive)
head("SECTION 8 — GENOME-WIDE SIMILARITY of the fusion delta to each arrest delta (descriptive)")
fmed = pd.concat(fusion_vecs, axis=1).median(axis=1)
sim = {}
for k, v in arrest_vecs.items():
    j = pd.concat([fmed, v], axis=1, join="inner").dropna()
    j = j[(cpm.reindex(j.index).mean(axis=1) >= DET)]
    rho = spearmanr(j.iloc[:, 0], j.iloc[:, 1])
    pr = lambda s: float((s.rank(pct=True)).get("WEE1", np.nan)) * 100
    sim[k] = dict(n_genes=len(j), rho=round(float(rho.statistic), 3), wee1_pctile_in_arm=round(pr(j.iloc[:, 1]), 1),
                  wee1_pctile_in_fusion=round(pr(j.iloc[:, 0]), 1))
say(pd.DataFrame(sim).T.to_string())
OUT["genomewide"] = sim

head("SECTION 9 — POST-HOC (written AFTER Sections 4-8 were read; NOT pre-declared; NO verdict is drawn from it)")
say("Why it exists: the declared NEGATIVE-CONTROL gate FAILED on ETV4, so the declared verdict is INDETERMINATE and is")
say("NOT re-cut. This section only tabulates raw per-arm deltas so a reader can see what failed and why.")
ctl_rows = []
for r in arrest:
    ctl_rows.append({"arm": r["name"], "modDelta": round(r["modDelta"], 3), "WEE1": round(r["WEE1"], 3),
                     "ETV4": round(r["ETV4"], 3), "ETV5": round(r["ETV5"], 3), "SPRY4": round(r["SPRY4"], 3),
                     "DUSP6": round(r["DUSP6"], 3), "CDKN1A": round(r["CDKN1A"], 3), "eligible": r["eligible"]})
say(pd.DataFrame(ctl_rows).to_string(index=False))
say("\nFusion contrasts: WEE1 vs CDKN1A (p21) vs module, per contrast:")
say(pd.DataFrame([{"contrast": f["name"], "modDelta": round(f["modDelta"], 3), "WEE1": round(f["WEE1"], 3),
                   "CDKN1A": round(f["CDKN1A"], 3), "ETV4": round(f["ETV4"], 3)} for f in fusion]).to_string(index=False))
say("\nWEE1's rank AMONG the E2F-module members (MOD + WEE1 itself), by delta, percentile 0=most-down..100=most-up")
def rank_in_e2f(dvec, pm):
    g = [x for x in MOD if x in dvec.index and bool(pm.get(x, False))] + ["WEE1"]
    sub = dvec.loc[g]
    return round(float(sub.rank(pct=True)["WEE1"]) * 100, 1), len(g)
rk = {}
for f, dvec in zip(fusion[:4], fusion_vecs):
    line, kd = f["name"].split("_")
    c = fcol(cnt.columns, line, "CTRL"); kk = fcol(cnt.columns, line, kd)
    pm = ((cpm[kk] + cpm[c]) / 2) >= DET
    rk[f["name"]] = rank_in_e2f(dvec, pm)
for k, v in arrest_vecs.items():
    if k in ("A673_ribociclib", "EW8_ribociclib", "TC32_ribociclib", "LS8817_palbociclib_day3",
             "LS8817_palbociclib_day28", "LS8817_doxorubicin_day21"):
        a = [x for x in arrest if x["name"] == k][0]
        pm = pd.Series({g: True for g in v.index})
        rk[k] = rank_in_e2f(v, pm)
say(rk)
OUT["posthoc_rank_in_e2f"] = rk

head("SECTION 10 — POST-HOC (NOT pre-declared; NO verdict): residual WEE1 for EVERY eligible-arm x fusion-contrast pair")
pairs = []
for a in elig:
    for f in fusion:
        sl = a["WEE1"] / a["modDelta"]
        pairs.append((a["name"], f["name"], round(sl * f["modDelta"], 3), round(f["WEE1"] - sl * f["modDelta"], 3)))
pp = pd.DataFrame(pairs, columns=["arm", "contrast", "arrest_pred", "residual"])
say(f"n pairs {len(pp)}; arrest_pred range {pp.arrest_pred.min()}..{pp.arrest_pred.max()}; "
    f"residual range {pp.residual.min()}..{pp.residual.max()}; pairs with residual < +0.60: {int((pp.residual < 0.60).sum())}")
say("This is descriptive arithmetic under the ADDITIVITY assumption and a LINEAR slope; the declared verdict above")
say("(INDETERMINATE, negative-control gate failed) is NOT changed by it.")

json.dump(dict(fusion=fusion, arrest=arrest, out=OUT), open(os.path.join(HERE, "sim61_results.json"), "w"),
          default=lambda o: None if (isinstance(o, float) and not np.isfinite(o)) else str(o), indent=1)
say("\nDONE")
