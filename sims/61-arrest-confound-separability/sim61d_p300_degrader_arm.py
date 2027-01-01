#!/usr/bin/env python
"""
Sim 61d (PROVISIONAL NUMBER) — a SECOND ROUTE to losing the fusion programme, read from the SAME series: the
p300 degrader arm of GSE248116 (CDS2, dGBP1 100 nM vs DMSO, two experiments A and B, 1 replicate each),
which Sim 52 §5b EXCLUDED from the fusion-knockdown arm on purpose. Night 22.

WHY: a siRNA knockdown can move WEE1 for reasons unrelated to the fusion (transfection stress, off-target
seed effects). If a DEGRADER of a fusion co-activator moves WEE1 the same way, the direction is not a
property of siRNA. It does NOT separate arrest — the degrader arrests too — so it is reported as a
REPLICATION-BY-ROUTE check and never as an arrest-subtraction arm.

DECLARED BEFORE THE RUN (identical to sim61_arrest.py §0; nothing re-cut):
  estimator   x = log2(CPM + 1); delta = x_degrader - x_control, paired within experiment (A with A, B with B);
              duplicate symbols summed at count level (as Sim 52).
  module      Hallmark E2F_TARGETS minus EXCL, floor mean CPM >= 1.0, >= 50 genes.
  reported    modDelta, WEE1, CDKN1A, ETV4, ETV5, CCNE1, CDK1 per pair.   NO verdict threshold is added: the
              only question is sign agreement with the siRNA arm (+0.76..+1.04 for WEE1; module fall).
  n_lines 1 (CDS2); n_patients NOT ESTABLISHED; single replicate per pair -> NO p-value computable.
  Note dGBP1 100 nM / 1-3 days in 20% KnockOut serum replacement (series protocol) — a DIFFERENT medium from
  the siRNA arm, a declared confound.
"""
import os, re, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
D47 = os.path.join(HERE, "..", "47-ccnd2-driver-independence", "data")
EXCL = set("WEE1 PKMYT1 CDK1 CDK2 CCNE1 CCNE2 CDC25A CDC25B CDC25C CHEK1 ATR CDKN1A POLE POLE2".split())
sets = {l.split("\t")[0]: set(l.rstrip("\n").split("\t")[2:]) for l in open(os.path.join(HERE, "data", "msigdb", "h.all.v2023.2.Hs.symbols.gmt"))}
MOD = sorted(sets["HALLMARK_E2F_TARGETS"] - EXCL)
cnt = pd.read_csv(os.path.join(D47, "GSE248116_All_samples_data_counts.tsv.gz"), sep="\t", index_col=0)
cnt.index = [str(i).rsplit("_", 1)[-1] for i in cnt.index]
cnt = cnt.groupby(level=0).sum()
print([c for c in cnt.columns if "Degrader" in c])
cpm = cnt / cnt.sum(axis=0) * 1e6
x = np.log2(cpm + 1.0)
rows = {}
for exp in ["A", "B"]:
    t = [c for c in cnt.columns if "Degrader" in c and f"Exp_{exp}_100" in c][0]
    c = [c for c in cnt.columns if "Degrader" in c and f"Exp_{exp}_control" in c][0]
    d = x[t] - x[c]
    lin = (cpm[t] + cpm[c]) / 2
    g = [m for m in MOD if m in d.index and lin[m] >= 1.0]
    r = dict(t=t, c=c, modDelta=round(float(np.median(d.loc[g])), 3), n_mod=len(g), n_mod_ge50=len(g) >= 50)
    for gene in ["WEE1", "CDKN1A", "CCNE1", "CDK1", "PKMYT1", "ETV4", "ETV5", "MYC"]:
        r[gene] = round(float(d.get(gene, np.nan)), 3)
    rows[f"CDS2_degrader_{exp}"] = r
print(pd.DataFrame(rows).T.to_string())
json.dump(rows, open(os.path.join(HERE, "sim61d_results.json"), "w"), indent=1)
