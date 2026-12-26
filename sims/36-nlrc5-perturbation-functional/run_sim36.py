#!/usr/bin/env python3
r"""
Sim 36 — THE *NLRC5* PERTURBATION THAT DOES EXIST.
Night 13 (2026-12-26). Research simulation / hypothesis generation only. NOT medical advice,
NOT a diagnosis, NOT a treatment or testing recommendation.

================================================================================================
WHY THIS RUN EXISTS
================================================================================================
`L-V34-NLRC5` has carried the same kill criterion since night 6 and it has NEVER been evaluated:

    "*NLRC5* is not required for the *TAP1*/*PSMB9* arm — STILL never tested."

Eleven nights, five to six concordant OBSERVATIONAL datasets, zero functional tests. Nights 10
and 11 moved the row DOWN twice (0.80 -> 0.70 -> 0.60) on observations alone. Night 12's handoff
made the functional test priority 1 and named the three registries never searched for it:
ENCODE/ReMap perturbation registries, Connectivity Map / LINCS shRNA and overexpression
libraries, and round-cell CRISPR deposits beyond DepMap.

They were searched tonight (Part A). LINCS has *NLRC5* CRISPR knockouts in ten human cancer cell
lines, and GEO has a 48-sample paired siRNA knockdown RNA-seq series. So the criterion is
runnable for the first time — OUTSIDE sarcoma.

================================================================================================
HARD BOUND, DECLARED BEFORE THE RUN AND NOT REMOVABLE BY ANY RESULT BELOW
================================================================================================
**There is no *NLRC5* perturbation in any sarcoma model in any of the searched resources.**
Every cell used tonight is non-sarcoma:
  * GSE202852 = EndoC-betaH1, an immortalised human pancreatic beta-cell line. Under
    docs/10's Directness ladder this is **P3 at best** (solid tissue with a named mechanism) and
    arguably **P4** (pathway-only) for a mesenchymal round-cell sarcoma.
  * The ten LINCS lines are melanoma / lung / gastric / HNSCC / ovarian / colon / breast /
    prostate / glioma / pancreatic carcinoma. **P3.**
So this run can test **whether the transactivator mechanism works at all**. It CANNOT establish
that it works in this tumour, and a positive result here must NOT raise the sarcoma-specific
claim beyond what an untested claim is worth. A NEGATIVE result here is the informative
direction: if the module does not follow *NLRC5* even in cells that have been engineered to lose
it, the sarcoma version of the hypothesis is much less likely and the row should fall.

================================================================================================
FREE CHOICES DECLARED BEFORE THE COMPUTATION (ADR-0030, and the night-11 pseudocount clause)
================================================================================================
PART B (GSE202852, paired siRNA knockdown)
  * Unit: TPM-like processed values as deposited (column `processed_data.tsv.gz`).
  * Contrast statistic, per gene per replicate:
        d = log2((siNLRC5 + 0.5) / (siCT + 0.5))
    The pseudocount is **+0.5** and is part of the statistic. It is NOT "log2 fold change".
  * Gene-level aggregation across the 6 biological replicates: **median**.
  * Panel-level aggregation across genes: **median** of the gene-level medians.
  * Significance: two-sided Wilcoxon signed-rank over the 6 paired replicates.
    ATTAINABLE p FLOOR AT n = 6 IS 2/64 = 0.03125 — a "p < 0.05" bar is reachable but only
    by complete sign agreement. This is printed per leg (the night-11 ADD-1 lesson).
  * Detection floor: **1.0 TPM**, applied to the siCT (control) arm median. A gene below the
    floor in the control arm cannot be shown to fall and is reported as BELOW FLOOR, never as
    "not suppressed". Same floor as night 11's Sim 34.
  * Threshold for "the module falls", CALIBRATED AGAINST ITS ANCHOR, computed in this order:
        1. housekeeping panel median |d| is computed FIRST  -> `hk_drift`
        2. T = max(0.20, 2 x hk_drift)
        3. the module is called DOWN only if module median d <= -T
    0.20 is the floor of the bar and is the same magnitude bar night 11 used for a module move;
    the 2x multiple exists because night 11's ADD-3 showed a module move is uninterpretable when
    housekeeping moves with it.
  * Empirical null: 10,000 random gene panels of the same size as the module, drawn without
    replacement from genes above the detection floor, seed **20261226**. Reported as the
    module's percentile in that null.

PART C (LINCS L1000 CRISPR-KO characteristic-direction signatures)
  * Unit: CD coefficient as deposited (12,328 genes per signature).
  * Replicate (well) aggregation within a cell line: **mean** of the two wells (H01, J21).
  * Panel aggregation across genes: **median**.
  * Line-matched null: the 15 pre-declared other-gene KO signatures per cell line (selection rule
    in `fetch_sim36.py`), each reduced to its own module median by the same estimator.
  * A line "supports" the mechanism if the NLRC5 module median is <= the **10th percentile** of
    that line's null. 10% is the declared tail and the bar is **>= 7 of 10 lines**
    (binomial P(X>=7 | n=10, p=0.1) = 9.1e-06).
  * KNOWN DETECTION LIMIT, DECLARED FIRST: ***NLRC5* IS NOT IN THE L1000 12,328-GENE SPACE**, so
    the self-knockout adequacy control CANNOT be run in Part C. Part C therefore cannot verify
    that the knockout worked; it can only ask what the deposited signature says. This is a
    limitation of the resource and is reported, not worked around.

================================================================================================
PRE-REGISTERED CRITERIA — every one of these was written before the computation ran
================================================================================================
K-36-A0  ADEQUACY, EVALUATED FIRST. The knockdown must work: *NLRC5* median d must be negative
         with a two-sided Wilcoxon p <= 0.05, in a condition where *NLRC5* clears the detection
         floor in the siCT arm. A condition failing this is NOT EVALUABLE and its module result
         is not used for any verdict.
K-36-A1  HOUSEKEEPING DRIFT CONTROL. hk_drift >= 0.10 in a condition => that condition's module
         reading is reported but flagged as drift-confounded, and T rises with it by construction.
K-36-B1  **THE KILL, as registered since night 6.** In an EVALUABLE condition, if the class-I
         module median d > -T — i.e. the module does NOT fall when *NLRC5* is knocked down —
         the transactivator mechanism FAILS its first functional test and `L-V34-NLRC5` drops.
K-36-C1  SPECIFICITY. If the MHC class-II panel falls as hard as the class-I panel
         (class-II median d <= class-I median d), the effect is not class-I-specific and the
         *NLRC5*-as-class-I-transactivator reading is not what is being measured.
K-36-D1  IFN CONTEXT. Pre-registered as INFORMATIVE EITHER WAY, not as a kill: if the module
         falls only under IFNa and not at baseline, the dependence is context-conditional, which
         matters because nothing establishes an IFN-high microenvironment in the index phenotype
         (K1, twelfth night).
K-36-E1  REVERSAL / FALSIFICATION. If a random size-matched gene panel falls as much as the
         class-I module (module percentile > 5th percentile of the 10,000-draw null), the module
         result is not specific to the module and B1's "does not fire" must not be read as support.
K-36-F0  PART C ADEQUACY. The 20 NLRC5 signatures and 150 null signatures must parse, cover the
         module genes, and yield a computable line-matched null. *NLRC5*'s own absence from the
         gene space is recorded here, not discovered later.
K-36-F1  PART C KILL. If fewer than 7/10 lines place the NLRC5 module median at or below their
         line-matched 10th percentile, the multi-line cancer-cell evidence does not support the
         mechanism.
K-36-G1  CROSS-PART CONSISTENCY. If Part B and Part C disagree in DIRECTION, the disagreement is
         reported as the result and neither is used to overturn the other.

================================================================================================
WHAT WOULD KILL THE LEAD (restated plainly)
================================================================================================
`L-V34-NLRC5` says *NLRC5* is the shared suppressed class-I node on the V3 and V4 threads. The
mechanistic premise under it is that the class-I module DEPENDS on *NLRC5*. If K-36-B1 fires in
an evaluable condition and K-36-F1 fires too, that premise has failed in eleven human cell
contexts and the row should be written down hard — the observational nights would then be
measuring a gene that happens to be low, not a gene that matters.
"""
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

SEED = 20261226
DET_FLOOR = 1.0
T_FLOOR = 0.20
HK_FLAG = 0.10
PSEUDO = 0.5
NULL_DRAWS = 10000
NULL_TAIL_PCT = 10.0
LINES_REQUIRED = 7

MODULE = ["HLA-A", "HLA-B", "HLA-C", "HLA-E", "B2M", "TAP1", "TAP2", "PSMB8", "PSMB9"]
CLASS_II = ["HLA-DRA", "HLA-DRB1", "HLA-DPA1", "HLA-DPB1", "HLA-DMA", "CD74", "CIITA"]
HOUSEKEEPING = ["ACTB", "GAPDH", "TBP", "RPLP0", "PPIA", "HPRT1", "SDHA"]
IFN_NONCLASSI = ["MX1", "OAS1", "ISG15", "IFIT1", "STAT1", "IRF1"]

verdict = {"sim": 36, "night": 13, "date": "2026-12-26", "criteria": {}, "parts": {}}


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ PART B ------------------
def part_b():
    log("\n" + "=" * 92)
    log("PART B — GSE202852: siNLRC5 vs siCT in EndoC-betaH1, 6 paired replicates, +/- IFNa")
    log("=" * 92)
    path = os.path.join(DATA, "GSE202852_processed_data.tsv.gz")
    df = pd.read_csv(path, sep="\t", compression="gzip")
    log(f"loaded {df.shape[0]} genes x {df.shape[1]-3} samples")

    samples = [c for c in df.columns if c not in ("ensembl_ID", "gene_name", "gene_type")]
    reps = sorted({s.split("-")[-1] for s in samples})
    conds = sorted({"-".join(s.split("-")[:2]) for s in samples})
    log(f"replicates: {reps}")
    log(f"conditions: {conds}")

    # one row per gene symbol: sum of transcript rows is wrong for TPM-like data, so take the
    # row with the highest control-arm mean (declared: max-expressed row per symbol)
    ctrl_cols = [s for s in samples if "-siCT-" in s]
    df["_ctrl_mean"] = df[ctrl_cols].mean(axis=1)
    df = df.sort_values("_ctrl_mean", ascending=False).drop_duplicates("gene_name")
    df = df.set_index("gene_name")

    out = {}
    for cond in conds:
        pairs = []
        for r in reps:
            ct, kd = f"{cond}-siCT-{r}", f"{cond}-siNLRC5-{r}"
            if ct in df.columns and kd in df.columns:
                pairs.append((ct, kd))
        if len(pairs) < 3:
            log(f"\n[{cond}] only {len(pairs)} pairs — SKIPPED")
            continue
        log(f"\n--- condition {cond}  ({len(pairs)} paired replicates) ---")

        d = pd.DataFrame(
            {f"d{i}": np.log2((df[kd] + PSEUDO) / (df[ct] + PSEUDO)) for i, (ct, kd) in enumerate(pairs)}
        )
        ctrl_med = df[[ct for ct, _ in pairs]].median(axis=1)
        gene_med = d.median(axis=1)

        n = len(pairs)
        p_floor = 2.0 / (2 ** n)
        log(f"attainable two-sided Wilcoxon p floor at n={n}: {p_floor:.5f}")

        def gene_stat(g):
            if g not in d.index:
                return {"gene": g, "status": "ABSENT"}
            if ctrl_med[g] < DET_FLOOR:
                return {"gene": g, "status": "BELOW FLOOR", "ctrl_median_tpm": float(ctrl_med[g]),
                        "median_d": float(gene_med[g])}
            vals = d.loc[g].values.astype(float)
            try:
                p = float(stats.wilcoxon(vals, alternative="two-sided").pvalue)
            except Exception:                                   # noqa: BLE001
                p = float("nan")
            return {"gene": g, "status": "OK", "ctrl_median_tpm": float(ctrl_med[g]),
                    "median_d": float(gene_med[g]), "p": p, "n_neg": int((vals < 0).sum())}

        # ---- K-36-A0 adequacy FIRST
        nl = gene_stat("NLRC5")
        log(f"K-36-A0 adequacy  NLRC5: {nl}")
        evaluable = (nl["status"] == "OK" and nl["median_d"] < 0 and nl.get("p", 1) <= 0.05)
        log(f"K-36-A0 -> {'PASSES (condition EVALUABLE)' if evaluable else 'FAILS (condition NOT EVALUABLE)'}")

        # ---- K-36-A1 housekeeping drift, computed BEFORE the module (threshold anchor)
        hk = [gene_stat(g) for g in HOUSEKEEPING]
        hk_ok = [h["median_d"] for h in hk if h["status"] == "OK"]
        hk_drift = float(np.median(np.abs(hk_ok))) if hk_ok else float("nan")
        T = max(T_FLOOR, 2.0 * hk_drift)
        log(f"K-36-A1 housekeeping median |d| = {hk_drift:.4f} over {len(hk_ok)} genes "
            f"-> threshold T = {T:.4f}" + ("   [DRIFT-FLAGGED]" if hk_drift >= HK_FLAG else ""))

        # ---- the panels
        mod = [gene_stat(g) for g in MODULE]
        c2 = [gene_stat(g) for g in CLASS_II]
        ifn = [gene_stat(g) for g in IFN_NONCLASSI]
        for name, panel in (("class-I module", mod), ("class-II", c2), ("IFN non-class-I", ifn),
                            ("housekeeping", hk)):
            log(f"  {name}:")
            for g in panel:
                if g["status"] == "OK":
                    log(f"    {g['gene']:<9} d={g['median_d']:+.4f}  p={g['p']:.5f}  "
                        f"ctrl={g['ctrl_median_tpm']:.1f} TPM  neg {g['n_neg']}/{n}")
                else:
                    log(f"    {g['gene']:<9} {g['status']}"
                        + (f"  ctrl={g['ctrl_median_tpm']:.3f} TPM" if "ctrl_median_tpm" in g else ""))

        def panel_median(panel):
            v = [g["median_d"] for g in panel if g["status"] == "OK"]
            return (float(np.median(v)) if v else float("nan")), len(v)

        mod_med, mod_n = panel_median(mod)
        c2_med, c2_n = panel_median(c2)
        ifn_med, ifn_n = panel_median(ifn)
        log(f"  PANEL MEDIANS  class-I {mod_med:+.4f} (n={mod_n})   class-II {c2_med:+.4f} (n={c2_n})"
            f"   IFN-non-classI {ifn_med:+.4f} (n={ifn_n})   housekeeping {np.median(hk_ok):+.4f}")

        # ---- K-36-B1 the kill
        b1_fires = not (mod_med <= -T)
        log(f"K-36-B1 (module does NOT fall => FIRES): module {mod_med:+.4f} vs -T {-T:.4f} -> "
            f"{'FIRES' if b1_fires else 'does not fire'}"
            + ("   [verdict not used: condition NOT EVALUABLE]" if not evaluable else ""))

        # ---- K-36-C1 specificity
        c1_fires = (not np.isnan(c2_med)) and (c2_med <= mod_med)
        log(f"K-36-C1 (class-II falls as hard => FIRES): {'FIRES' if c1_fires else 'does not fire'}")

        # ---- K-36-E1 empirical null
        rng = np.random.default_rng(SEED)
        pool = [g for g in d.index if isinstance(g, str) and ctrl_med.get(g, 0) >= DET_FLOOR]
        pool_med = gene_med.loc[pool]
        draws = np.array([np.median(rng.choice(pool_med.values, size=mod_n, replace=False))
                          for _ in range(NULL_DRAWS)])
        pct = float((draws <= mod_med).mean() * 100)
        e1_fires = pct > 5.0
        log(f"K-36-E1 null: module median sits at the {pct:.2f}th percentile of {NULL_DRAWS} "
            f"random {mod_n}-gene panels (pool n={len(pool)}) -> {'FIRES' if e1_fires else 'does not fire'}")

        out[cond] = {
            "n_pairs": n, "p_floor": p_floor, "evaluable": bool(evaluable),
            "nlrc5": nl, "hk_drift": hk_drift, "threshold_T": T,
            "module_median_d": mod_med, "module_n": mod_n,
            "class_ii_median_d": c2_med, "ifn_nonclassI_median_d": ifn_med,
            "module_null_percentile": pct,
            "K-36-B1_fires": bool(b1_fires), "K-36-C1_fires": bool(c1_fires),
            "K-36-E1_fires": bool(e1_fires),
            "genes": {"module": mod, "class_ii": c2, "ifn": ifn, "housekeeping": hk},
        }

    # ---- K-36-D1 IFN context
    base = [c for c in out if c.startswith("NT-") and out[c]["evaluable"]]
    ifnc = [c for c in out if c.startswith("IFN-") and out[c]["evaluable"]]
    d1 = None
    if base and ifnc:
        bm = float(np.median([out[c]["module_median_d"] for c in base]))
        im = float(np.median([out[c]["module_median_d"] for c in ifnc]))
        d1 = {"baseline_module_median": bm, "ifn_module_median": im,
              "context_conditional": bool(im <= -T_FLOOR and bm > -T_FLOOR)}
        log(f"\nK-36-D1 IFN context: baseline module {bm:+.4f} vs IFNa module {im:+.4f} -> "
            f"{'CONTEXT-CONDITIONAL' if d1['context_conditional'] else 'not context-conditional'}")
    else:
        log(f"\nK-36-D1 NOT EVALUABLE (evaluable baseline conditions: {base}; IFNa: {ifnc})")
    verdict["parts"]["B"] = {"conditions": out, "K-36-D1": d1}
    return out


# ------------------------------------------------------------------ PART C ------------------
def part_c():
    log("\n" + "=" * 92)
    log("PART C — LINCS L1000 CRISPR-KO CD signatures for NLRC5, 10 human cancer lines")
    log("=" * 92)
    prov = json.load(open(os.path.join(DATA, "provenance.json")))

    def read_sig(path):
        s = pd.read_csv(path, sep="\t", index_col=0)
        return s.iloc[:, 0]

    # ---- K-36-F0 adequacy
    first = read_sig(os.path.join(DATA, "lincs", sorted(os.listdir(os.path.join(DATA, "lincs")))[0]))
    nlrc5_in_space = "NLRC5" in first.index
    mod_present = [g for g in MODULE if g in first.index]
    log(f"K-36-F0 adequacy: gene space {len(first)} genes; NLRC5 present in gene space: "
        f"{nlrc5_in_space}; module genes present {len(mod_present)}/{len(MODULE)}: {mod_present}")
    log("  -> the self-knockout adequacy control CANNOT be run in Part C (declared in the docstring)"
        if not nlrc5_in_space else "")

    by_line = {}
    for lid, meta in prov["lincs_nlrc5"].items():
        by_line.setdefault(meta["cell_line"], []).append(lid)

    per_line, support = {}, 0
    for cell in sorted(by_line):
        sigs = [read_sig(os.path.join(DATA, "lincs", f"{l}.tsv")) for l in sorted(by_line[cell])]
        mean_sig = pd.concat(sigs, axis=1).mean(axis=1)           # declared: mean over wells
        mod_med = float(np.median([mean_sig[g] for g in mod_present]))
        hk_med = float(np.median([mean_sig[g] for g in HOUSEKEEPING if g in mean_sig.index]))

        nulls = []
        for rec in prov["lincs_null"].get(cell, []):
            p = os.path.join(DATA, "lincs_null", f"{rec['local_id']}.tsv")
            if not os.path.exists(p):
                continue
            ns = read_sig(p)
            nulls.append(float(np.median([ns[g] for g in mod_present if g in ns.index])))
        nulls = np.array(nulls)
        q10 = float(np.percentile(nulls, NULL_TAIL_PCT)) if len(nulls) else float("nan")
        pct = float((nulls <= mod_med).mean() * 100) if len(nulls) else float("nan")
        hit = bool(len(nulls) and mod_med <= q10)
        support += int(hit)
        per_line[cell] = {"n_wells": len(sigs), "module_median_cd": mod_med,
                          "housekeeping_median_cd": hk_med, "n_null": int(len(nulls)),
                          "null_p10": q10, "percentile_in_null": pct, "supports": hit,
                          "disease": prov["lincs_nlrc5"][sorted(by_line[cell])[0]]["disease"]}
        log(f"  {cell:<8} ({per_line[cell]['disease'][:22]:<22}) module CD median {mod_med:+.5f}  "
            f"hk {hk_med:+.5f}  null p10 {q10:+.5f} (n={len(nulls)})  "
            f"pctile {pct:5.1f}  {'SUPPORTS' if hit else '--'}")

    f1_fires = support < LINES_REQUIRED
    log(f"\nK-36-F1 (fewer than {LINES_REQUIRED}/10 lines support => FIRES): {support}/10 support -> "
        f"{'FIRES' if f1_fires else 'does not fire'}")

    # sign test across lines on the module median itself, as a second read
    meds = np.array([v["module_median_cd"] for v in per_line.values()])
    n_neg = int((meds < 0).sum())
    sign_p = float(stats.binomtest(n_neg, len(meds), 0.5).pvalue)
    log(f"  secondary read: module median is negative in {n_neg}/{len(meds)} lines, "
        f"two-sided sign test p = {sign_p:.4f} (median across lines {np.median(meds):+.5f})")

    verdict["parts"]["C"] = {"nlrc5_in_l1000_gene_space": bool(nlrc5_in_space),
                             "module_genes_present": mod_present,
                             "per_line": per_line, "n_support": support,
                             "K-36-F1_fires": bool(f1_fires),
                             "sign_test_n_negative": n_neg, "sign_test_p": sign_p,
                             "median_across_lines": float(np.median(meds))}
    return per_line


def main():
    b = part_b()
    c = part_c()

    # ---- K-36-G1 cross-part consistency
    ev = [v for v in b.values() if v["evaluable"]]
    b_dir = np.sign(np.median([v["module_median_d"] for v in ev])) if ev else float("nan")
    c_dir = np.sign(verdict["parts"]["C"]["median_across_lines"])
    g1 = bool(ev) and (b_dir != c_dir)
    log(f"\nK-36-G1 cross-part direction: Part B {b_dir:+.0f} vs Part C {c_dir:+.0f} -> "
        f"{'FIRES (parts disagree)' if g1 else 'does not fire'}")
    verdict["criteria"]["K-36-G1_fires"] = g1

    with open(os.path.join(HERE, "sim36_verdict.json"), "w") as f:
        json.dump(verdict, f, indent=1, default=str)
    log("\nwrote sim36_verdict.json")


if __name__ == "__main__":
    sys.exit(main())
