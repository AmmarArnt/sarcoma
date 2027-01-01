#!/usr/bin/env python
"""
Sim 61c (PROVISIONAL NUMBER) — the two cell-cycle items owned by no vector:
   (i)  CCNE1 COPY NUMBER (never searched before tonight), with CDKN2A / RB1 / CDK4 copy number as the
        context an arrest arm depends on;
   (ii) per-TUMOUR CDKN2A expression against the assay detection floor (GSE60740 array biopsies).
Night 22. Research simulation only. NOT a statement about any individual.

DECLARED BEFORE THE RUN (ADR-0030/31/32/33):
  Assay (i)   DepMap 24Q4 Public `OmicsAbsoluteCNGene.csv` (figshare article 27993248, file 51065303;
              ABSOLUTE-scaled integer-ish copy number, gene level). Label resource: DepMap Model.csv
              `OncotreeSubtype` (ADR-0032). This is a CELL-LINE assay; it says nothing about primary tumours.
  AMPLIFIED   CCNE1 absolute CN >= the 99th percentile of CCNE1 over ALL lines in the file.
              Anchor: the file's own distribution (a data-dependent bar, declared as a rule before the
              value is read). Reported beside it: the raw integer CN.
  HOMDEL      gene absolute CN <= 0.5 (anchor: half a copy, below the one-copy heterozygous level).
  CIC branch  the three DepMap-labelled lines are reported ONE BY ONE and NEVER pooled; TE441T /
              ACH-000772 is labelled CIC_DUX4 by DepMap and Rhabdomyosarcoma by Cellosaurus and Cell Model
              Passports (ADR-0032). ANY aggregate over the CIC branch NEEDS THE WITH-AND-WITHOUT PAIR;
              this script prints none. n_lines 3, n_patients 2 (ACH-002795 and ACH-002796 share
              PatientID PT-5JIQX7, ADR-0033).
  Ewing       all lines whose OncotreeSubtype contains 'Ewing' and that are present in the CN file;
              n_lines and n_patients printed; PT-IAac7b contributes A673 + four engineered derivatives.
  Expression  log2(TPM+1) from the cached DepMap expression matrix (pseudocount is DepMap's own).
  Assay (ii)  GSE60740 / GPL17811 array (already log2). Detection floor F3 = 2.1546 (IMPORTED from
              Sim 52, not recomputed). A probe 'at or below floor' is NOT DETECTED, never a zero.
              Tumour biopsy columns are read by title ('CIC-DUX4 tumor biopsy' n = 14;
              'EWSR1-NFATc2 tumor' n = 7, reported separately, a DIFFERENT fusion). The array has no
              patient identifier; n_patients NOT ESTABLISHED (presumptively = n biopsies).
  No statistical test is run; no threshold is used beyond the three above.
"""
import gzip, io, os, re
import numpy as np, pandas as pd
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__))
D47 = os.path.join(HERE, "..", "47-ccnd2-driver-independence", "data")
CN = os.path.join(HERE, "data", "depmap", "OmicsAbsoluteCNGene.csv")
GENES = ["CCNE1 (898)", "CCNE2 (9134)", "CDKN2A (1029)", "CDKN2B (1030)", "RB1 (5925)", "CDK4 (1019)",
         "CDK6 (1021)", "WEE1 (7465)", "PKMYT1 (9088)", "CDK2 (1017)", "TP53 (7157)"]
cn = pd.read_csv(CN, usecols=["Unnamed: 0"] + GENES).rename(columns={"Unnamed: 0": "ModelID"}).set_index("ModelID")
mod = pd.read_csv(os.path.join(D47, "Model.csv"), usecols=["ModelID", "StrippedCellLineName", "OncotreeSubtype", "PatientID"]).set_index("ModelID")
print("CN file lines:", cn.shape[0])
amp = float(np.percentile(cn["CCNE1 (898)"].dropna(), 99))
print(f"CCNE1 absolute CN pan-line percentiles: 50th {np.percentile(cn['CCNE1 (898)'].dropna(),50):.1f} | 90th {np.percentile(cn['CCNE1 (898)'].dropna(),90):.1f} | 99th (AMP bar) {amp:.1f} | max {cn['CCNE1 (898)'].max():.1f}")
print(f"lines at/above AMP bar: {int((cn['CCNE1 (898)']>=amp).sum())} of {cn['CCNE1 (898)'].notna().sum()}")
ex_head = pd.read_csv(os.path.join(D47, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"), nrows=0).columns
cols = ["CCNE1 (898)", "CDKN2A (1029)", "RB1 (5925)", "CDK4 (1019)"]
ex = pd.read_csv(os.path.join(D47, "OmicsExpressionProteinCodingGenesTPMLogp1.csv"), usecols=[ex_head[0]] + cols).set_index(ex_head[0])
ex.columns = ["expr_" + c.split(" ")[0] for c in ex.columns]

CIC = ["ACH-000772", "ACH-002795", "ACH-002796"]
sel_cic = mod.loc[[m for m in CIC if m in mod.index]]
print("\n--- CIC-labelled lines, ONE BY ONE (ADR-0032/33; no aggregate printed) ---")
t = cn.reindex(CIC).join(mod[["StrippedCellLineName", "OncotreeSubtype", "PatientID"]]).join(ex)
t.columns = [c.split(" ")[0] if " (" in c else c for c in t.columns]
print(t.round(2).to_string())
print("in CN file:", {m: (m in cn.index) for m in CIC}, "| in expression file:", {m: (m in ex.index) for m in CIC})

ew_ids = [m for m in mod.index if "Ewing" in str(mod.loc[m, "OncotreeSubtype"])]
ew_cn = [m for m in ew_ids if m in cn.index]
print(f"\n--- Ewing-labelled (OncotreeSubtype contains 'Ewing'): {len(ew_ids)} labelled, {len(ew_cn)} in CN file; "
      f"n_patients among those = {mod.loc[ew_cn,'PatientID'].nunique()} ---")
E = cn.loc[ew_cn].join(mod[["StrippedCellLineName", "PatientID"]]).join(ex)
E.columns = [c.split(" ")[0] if " (" in c else c for c in E.columns]
print("CCNE1 CN distribution in Ewing lines (count of lines at each integer CN):",
      E["CCNE1"].round().value_counts().sort_index().to_dict())
print("Ewing lines at/above AMP bar:", E.index[E["CCNE1"] >= amp].tolist())
print("Ewing lines with CDKN2A homdel (<=0.5):", E["StrippedCellLineName"][E["CDKN2A"] <= 0.5].tolist(), "of", E["CDKN2A"].notna().sum())
print("Ewing lines with RB1 homdel (<=0.5):", E["StrippedCellLineName"][E["RB1"] <= 0.5].tolist())
b = E[["CCNE1", "expr_CCNE1"]].dropna()
r = spearmanr(b["CCNE1"], b["expr_CCNE1"])
print(f"Ewing CCNE1 CN vs CCNE1 log2(TPM+1): n_both {len(b)} Spearman {r.statistic:.3f} p {r.pvalue:.3g}  (descriptive)")

print("\n--- the three ARREST-ARM Ewing lines (context for sim61_arrest: is CDK4/6i arrest possible?) ---")
for nm in ["A673", "EW8", "TC32"]:
    m = mod.index[mod.StrippedCellLineName == nm][0]
    print(nm, m, "CN CCNE1", cn.loc[m, "CCNE1 (898)"], "CDKN2A", cn.loc[m, "CDKN2A (1029)"], "RB1", cn.loc[m, "RB1 (5925)"],
          "CDK4", cn.loc[m, "CDK4 (1019)"], "TP53", cn.loc[m, "TP53 (7157)"])

print("\n=========== (ii) per-TUMOUR CDKN2A against the array detection floor ===========")
lines = gzip.open(os.path.join(D47, "GSE60740_series_matrix.txt.gz"), "rt", errors="replace").readlines()
titles = [t.strip('"\n ') for t in [l for l in lines if l.startswith("!Sample_title")][0].split("\t")[1:]]
s0 = next(i for i, l in enumerate(lines) if l.startswith("!series_matrix_table_begin"))
s1 = next(i for i, l in enumerate(lines) if l.startswith("!series_matrix_table_end"))
mat = pd.read_csv(os.path.join(D47, "GSE60740_series_matrix.txt.gz"), sep="\t", skiprows=s0 + 1, nrows=s1 - s0 - 2, index_col=0)
F3 = 2.1546
gs = next(i for i, l in enumerate(open(os.path.join(D47, "GPL17811_table.txt"), errors="replace").readlines()) if l.startswith("!platform_table_begin"))
gpl = pd.read_csv(os.path.join(D47, "GPL17811_table.txt"), sep="\t", low_memory=False, skiprows=gs + 1)
gpl["ENTREZ_GENE_ID"] = gpl["ENTREZ_GENE_ID"].astype(str).str.split(".").str[0]
ent = {"CDKN2A": "1029", "CDKN2B": "1030", "CCNE1": "898", "RB1": "5925", "CDK4": "1019", "WEE1": "7465", "CDKN1A": "1026", "MKI67": "4288"}
cic_i = [i for i, t in enumerate(titles) if t.startswith("CIC-DUX4 tumor biopsy")]
nfat_i = [i for i, t in enumerate(titles) if t.startswith("EWSR1-NFATc2 tumor")]
print(f"floor F3 = {F3}; CIC-DUX4 biopsies n = {len(cic_i)}; EWSR1-NFATc2 tumours n = {len(nfat_i)}; n_patients NOT ESTABLISHED")
for g, e in ent.items():
    pr = [p for p in gpl.loc[gpl["ENTREZ_GENE_ID"] == e, "ID"].astype(str) if p in mat.index]
    if not pr:
        print(f"{g}: NO PROBESET on GPL17811 — a coverage gap, not a zero"); continue
    v = mat.loc[pr, mat.columns[cic_i]].median(axis=0)
    w = mat.loc[pr, mat.columns[nfat_i]].median(axis=0)
    print(f"{g:7s} probes {pr} | CIC-DUX4 biopsies: median {v.median():.2f} range {v.min():.2f}..{v.max():.2f}; "
          f"at/below floor {int((v<=F3).sum())}/{len(v)} | EWSR1-NFATc2: median {w.median():.2f} at/below floor {int((w<=F3).sum())}/{len(w)}")
    if g == "CDKN2A":
        print("   per-biopsy CDKN2A:", [round(float(x), 2) for x in v.values])
