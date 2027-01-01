#!/usr/bin/env python
"""
Sim 61b (PROVISIONAL NUMBER) — EXTENSION: the ONLY arrest arm inside the CIC branch, GSE291596
(tagtociclib = CDK2 inhibitor, 200 nM, CIC01 and CIC02, 3 replicates each, RNA-seq counts), put through
the SAME instrument and the SAME pre-declared gate G0b as sim61_arrest.py. Night 22.

DECLARED BEFORE THE RUN (ADR-0030; identical to sim61_arrest.py §0 — nothing is re-cut):
  estimator   x = log2(CPM + 1), CPM = 1e6*count/library size (ENSG ids mapped to symbols through
              GSE248116's 'ENSG_symbol' index, version suffix stripped; duplicates summed at count level)
              delta = mean_treated(x) - mean_DMSO(x)          (pseudocount +1 is part of the statistic)
  module      Hallmark E2F_TARGETS (release 2023.2.Hs) minus EXCL; detection floor mean CPM >= 1.0 over
              the contrast's samples; >= 50 genes passing.
  gate G0b    an arrest arm is ADEQUATE iff modDelta <= 0.5 * (weakest fusion-contrast fall), the
              weakest being read from sim61_results.json (E2F module, the five fusion contrasts).
  Because CDK2 sits on the CCNE1-CDK2 axis that carries the documented WEE1 dependency, this is a
  RELATED-route arm by construction. It is reported as such and is NEVER pooled with the unrelated arms.
  n_lines 2 (CIC01, CIC02); n_patients NOT ESTABLISHED; WHICH PARTNER (DUX4 / NUTM1) each line carries is
  NOT ESTABLISHED (Sim 54 §4.4).
"""
import gzip, os, re, json, tarfile
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "data")
EXCL = set("WEE1 PKMYT1 CDK1 CDK2 CCNE1 CCNE2 CDC25A CDC25B CDC25C CHEK1 ATR CDKN1A POLE POLE2".split())
sets = {l.split("\t")[0]: set(l.rstrip("\n").split("\t")[2:]) for l in open(os.path.join(D, "msigdb", "h.all.v2023.2.Hs.symbols.gmt"))}
MOD = sorted(sets["HALLMARK_E2F_TARGETS"] - EXCL)
R = json.load(open(os.path.join(HERE, "sim61_results.json")))
fm = [float(f["modDelta"]) for f in R["fusion"]]
weakest = max(fm); bar = 0.5 * weakest
print("weakest fusion fall", round(weakest, 4), " G0b bar", round(bar, 4))
# ENSG -> symbol
cnt = pd.read_csv(os.path.join(HERE, "..", "47-ccnd2-driver-independence", "data", "GSE248116_All_samples_data_counts.tsv.gz"), sep="\t", index_col=0, usecols=[0, 1])
e2s = {re.sub(r"\..*", "", str(i).rsplit("_", 1)[0]): str(i).rsplit("_", 1)[-1] for i in cnt.index}
soft = gzip.open(os.path.join(D, "GSE291596_family.soft.gz"), "rt").read()
blocks = soft.split("^SAMPLE = ")[1:]
meta = {}
for b in blocks:
    gsm = b.split("\n")[0].strip()
    t = re.search(r"!Sample_title = (.*)", b).group(1).strip()
    meta[gsm] = t
print(meta)
x = os.path.join(D, "GSE291596", "x")
cols = {}
for fn in sorted(os.listdir(x)):
    gsm = fn.split("_")[0]
    df = pd.read_csv(os.path.join(x, fn), sep="\t", usecols=[0, 6]).set_index("Geneid")
    s = df.iloc[:, 0]
    s.index = [e2s.get(re.sub(r"\..*", "", i)) for i in s.index]
    s = s[s.index.notna()].groupby(level=0).sum()
    cols[meta[gsm]] = s
C = pd.DataFrame(cols)
print("samples:", list(C.columns), "genes:", C.shape[0])
cpm = C / C.sum(axis=0) * 1e6
X = np.log2(cpm + 1.0)
out = {}
for line in ["CIC01", "CIC02"]:
    tc = [c for c in C.columns if c.startswith(line) and "Tagtociclib" in c]
    cc = [c for c in C.columns if c.startswith(line) and "DMSO" in c]
    d = X[tc].mean(axis=1) - X[cc].mean(axis=1)
    lin = (cpm[tc].mean(axis=1) + cpm[cc].mean(axis=1)) / 2
    g = [m for m in MOD if m in d.index and lin[m] >= 1.0]
    md = float(np.median(d.loc[g]))
    row = dict(n_t=len(tc), n_c=len(cc), modDelta=round(md, 4), n_mod=len(g),
               G0b_adequate=bool(md <= bar), G0c=len(g) >= 50)
    for gene in ["WEE1", "CDKN1A", "CCNE1", "CDK1", "PKMYT1", "MYC", "ETV4", "ETV5"]:
        row[gene] = round(float(d.get(gene, np.nan)), 3)
    out[line] = row
print(pd.DataFrame(out).T.to_string())
print("\nVERDICT (declared gate G0b): " + "; ".join(f"{k} {'ADEQUATE' if v['G0b_adequate'] else 'NOT ADEQUATE — no arrest by this instrument'}" for k, v in out.items()))
json.dump(out, open(os.path.join(HERE, "sim61b_results.json"), "w"), indent=1)
