#!/usr/bin/env python3
r"""
Sim 36 PART D — POST-HOC, NOT PRE-REGISTERED. Declared as post-hoc in RESULTS.md and in the
register row, exactly as night 12's Sim 35 Part G was.

WHY IT EXISTS. Part C's pre-registered kill `K-36-F1` FIRED (1/10 lines) while Part B's
pre-registered kill `K-36-B1` did NOT fire, and `K-36-G1` (cross-part direction) fired. Before
either result is quoted, one question decides how much weight Part C can carry at all:

    **Does an L1000 CRISPR-KO characteristic-direction signature register ITS OWN
    knocked-out gene as down?**

Part C could not ask this of *NLRC5* because *NLRC5* is absent from the 12,327-gene L1000 space
(`K-36-F0`). But many of the 150 line-matched null signatures knock out genes that ARE in that
space, and each of those is a free self-control: if a gene's own KO signature does not place that
gene low in its own distribution, the assay's sensitivity to the perturbed transcript is at or
near zero, and `K-36-F1`'s firing is a statement about L1000, not about the biology.

ESTIMATOR AND THRESHOLDS, DECLARED BEFORE THIS COMPUTATION
  * Per signature, for the knocked-out gene g: its CD coefficient, and its PERCENTILE RANK among
    all genes in that same signature (0 = most negative). Aggregation across signatures:
    **median** of the percentile ranks.
  * A self-control "works" if the gene sits at or below the **10th percentile** of its own
    signature — the same tail Part C uses for its line-matched null, so the two are comparable.
  * Expectation under no sensitivity: the median self-percentile is ~50 and the fraction below
    the 10th percentile is ~0.10.
  * NO threshold from Part A-C is changed by this file. Nothing here re-cuts `K-36-F1`.
"""
import json
import os

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
TAIL = 10.0

prov = json.load(open(os.path.join(DATA, "provenance.json")))
space = pd.read_csv(os.path.join(DATA, "lincs", sorted(os.listdir(os.path.join(DATA, "lincs")))[0]),
                    sep="\t", index_col=0).index

rows = []
for cell, recs in prov["lincs_null"].items():
    for rec in recs:
        g = rec["pert_name"]
        if g not in space:
            rows.append({"cell": cell, "gene": g, "in_space": False})
            continue
        s = pd.read_csv(os.path.join(DATA, "lincs_null", f"{rec['local_id']}.tsv"),
                        sep="\t", index_col=0).iloc[:, 0]
        pct = float((s < s[g]).mean() * 100)
        rows.append({"cell": cell, "gene": g, "in_space": True,
                     "cd": float(s[g]), "self_percentile": pct,
                     "works": bool(pct <= TAIL)})

df = pd.DataFrame(rows)
ins = df[df.in_space]
print(f"null signatures: {len(df)};  knocked-out gene present in L1000 space: {len(ins)}")
print(f"distinct genes with a self-control: {ins.gene.nunique()}")
print(ins[["cell", "gene", "cd", "self_percentile", "works"]].to_string(index=False))

med = float(ins.self_percentile.median())
frac = float(ins.works.mean())
# one-sided binomial: are more than the expected 10% of self-controls in the bottom decile?
bt = stats.binomtest(int(ins.works.sum()), len(ins), 0.10, alternative="greater")
# and is the median self-percentile below the 50 expected under zero sensitivity?
wx = stats.wilcoxon(ins.self_percentile.values - 50.0, alternative="less")

print(f"\nmedian self-percentile          = {med:.1f}   (50 expected under zero sensitivity)")
print(f"fraction in the bottom decile    = {frac:.3f} ({int(ins.works.sum())}/{len(ins)})  "
      f"0.10 expected;  binomial one-sided p = {bt.pvalue:.4g}")
print(f"Wilcoxon(self-percentile < 50)   p = {wx.pvalue:.4g}")

out = {"post_hoc": True, "pre_registered": False,
       "n_null_signatures": int(len(df)), "n_with_self_control": int(len(ins)),
       "n_distinct_genes": int(ins.gene.nunique()),
       "median_self_percentile": med, "fraction_in_bottom_decile": frac,
       "binomial_p_greater_than_0.10": float(bt.pvalue),
       "wilcoxon_p_median_below_50": float(wx.pvalue),
       "per_signature": rows}
with open(os.path.join(HERE, "sim36_partD_verdict.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\nwrote sim36_partD_verdict.json")
