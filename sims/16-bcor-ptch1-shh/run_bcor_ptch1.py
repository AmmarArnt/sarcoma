#!/usr/bin/env python
"""Sim 16 — separate the BCOR contribution from the PTCH1 confound on the SHH / vismodegib node.

Night 3's BCOR review (`simulation-output/bcor-altered-therapeutics-2026-12.md`) found the branch
prognostically informative and therapeutically quiet, with exactly one new node surviving:
**BCOR loss-of-function -> SHH activation -> SMO inhibition (vismodegib)**, from PMID 41419593
(chondrosarcoma organoids, n = 2, plus a xenograft). `findings-ranking.md` scored it **Low** and named
the reason: **PTCH1 loss-of-function is the canonical sufficient cause of SHH activation and co-occurs
in the same lines, so the BCOR contribution is not isolated.** It also named the separating falsifier
and called it cheap and decisive. This sim runs it.

PRE-REGISTERED KILL CRITERION (FH-BCOR.2), stated before the run:

  K-BP  The node dies if **BCOR-altered, PTCH1-wild-type** lines show (a) **no elevation of SHH
        target genes** relative to lines altered in neither, AND (b) **no vismodegib or cyclopamine
        sensitivity** relative to the same comparator.

  POSITIVE CONTROL, and it gates everything. Cell lines signal SHH poorly: canonical SHH is
  ligand-dependent and paracrine, and the stroma that supplies the ligand is absent in a monoculture.
  So a null result in the BCOR arm is only interpretable if the **PTCH1-altered arm does show** SHH
  target elevation. If PTCH1-altered lines are also flat, the cell-line system cannot test this
  question at all and the honest output is **"not testable in this model system"**, not a kill.

Real data only: DepMap 24Q4 Public + GDSC release 8.5.
Research simulation / hypothesis generation. Not medical advice, not a treatment recommendation.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
# DepMap/GDSC caches are shared with Sim 14 rather than re-downloaded (~1.1 GB). Both are gitignored.
SHARED = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"
LOCAL = HERE / "data"


def data_path(name: str) -> pathlib.Path:
    for d in (LOCAL, SHARED):
        p = d / name
        if p.exists():
            return p
    raise SystemExit(f"MISSING {name} in {LOCAL} or {SHARED} — download it first. "
                     "Not substituting data.")


# Canonical SHH transcriptional output. GLI1 and PTCH1 are the two classic direct readouts;
# PTCH1 is also the altered gene, so it is reported but excluded from the composite score.
SHH_TARGETS = ["GLI1", "GLI2", "HHIP", "PTCH2", "SFRP1", "BOC", "CCND1", "FOXM1"]
SHH_CORE = ["GLI1", "HHIP", "PTCH2"]       # the composite: least ambiguous direct targets
SHH_MACHINERY = ["SMO", "PTCH1", "SUFU", "GLI3", "SHH", "IHH", "DHH"]
SMO_DRUGS = ["Vismodegib", "Cyclopamine"]


def log(m: str = "") -> None:
    print(m, flush=True)


def strip_gene_cols(cols) -> dict:
    out = {}
    for c in cols:
        m = re.match(r"^(.+?) \(\d+\)$", str(c))
        if m:
            out[m.group(1)] = c
    return out


def load_matrix(fname: str, genes: list[str]) -> pd.DataFrame:
    path = data_path(fname)
    header = pd.read_csv(path, nrows=0)
    s2c = strip_gene_cols(header.columns)
    missing = [g for g in genes if g not in s2c]
    if missing:
        log(f"  [{fname}] symbols absent: {missing}")
    use = [header.columns[0]] + [s2c[g] for g in genes if g in s2c]
    df = pd.read_csv(path, usecols=use)
    df = df.rename(columns={df.columns[0]: "ModelID"})
    return df.rename(columns={v: k for k, v in s2c.items() if v in df.columns}).set_index("ModelID")


def main() -> int:
    log("Sim 16 — BCOR vs PTCH1 on the SHH / vismodegib node")
    log("DepMap 24Q4 Public + GDSC release 8.5. Caches shared with Sim 14.\n")

    models = pd.read_csv(data_path("Model.csv")).set_index("ModelID")
    genes = sorted(set(SHH_TARGETS + SHH_MACHINERY + ["BCOR", "BCORL1", "CCNB3"]))
    expr = load_matrix("OmicsExpressionProteinCodingGenesTPMLogp1.csv", genes)
    dam = load_matrix("OmicsSomaticMutationsMatrixDamaging.csv", ["BCOR", "PTCH1", "SUFU", "BCORL1"])

    log(f"  lines with expression: {len(expr)}   lines with damaging-mutation calls: {len(dam)}")

    # --- genotype groups ------------------------------------------------------------------
    common = expr.index.intersection(dam.index)
    g = dam.loc[common].copy()
    bcor = (g["BCOR"] > 0)
    ptch1 = (g["PTCH1"] > 0)
    sufu = (g["SUFU"] > 0) if "SUFU" in g.columns else pd.Series(False, index=g.index)
    group = pd.Series("neither", index=g.index)
    group[bcor & ~ptch1 & ~sufu] = "BCOR-alt / PTCH1-WT"
    group[~bcor & (ptch1 | sufu)] = "PTCH1(or SUFU)-alt / BCOR-WT"
    group[bcor & (ptch1 | sufu)] = "both altered"
    counts = group.value_counts().to_dict()
    log("\n[GROUPS] DepMap damaging-mutation calls (OmicsSomaticMutationsMatrixDamaging)")
    for k, v in counts.items():
        log(f"  {k:<32} n = {v}")

    e = expr.loc[common]
    # composite SHH output = geometric-ish mean on the log2(TPM+1) scale (arithmetic mean of logs)
    core = [x for x in SHH_CORE if x in e.columns]
    e = e.assign(SHH_core_score=e[core].mean(axis=1))

    log(f"\n[SHH OUTPUT] composite = mean log2(TPM+1) over {core} "
        "(PTCH1 excluded from the composite: it is the altered gene)")
    rows = []
    ref = e.loc[group[group == "neither"].index, "SHH_core_score"].dropna()
    for name in ["BCOR-alt / PTCH1-WT", "PTCH1(or SUFU)-alt / BCOR-WT", "both altered", "neither"]:
        idx = group[group == name].index
        v = e.loc[idx, "SHH_core_score"].dropna()
        if v.empty:
            continue
        u = stats.mannwhitneyu(v, ref, alternative="greater") if name != "neither" else None
        rows.append({
            "group": name, "n": int(v.size),
            "SHH_core_median": float(v.median()),
            "delta_vs_neither": float(v.median() - ref.median()),
            "mwu_p_greater_than_neither": float(u.pvalue) if u is not None else None,
        })
        log(f"  {name:<32} n={v.size:<4} SHH-core median {v.median():>6.2f}  "
            f"Δ vs neither {v.median()-ref.median():+.2f}"
            + (f"  one-sided p={u.pvalue:.3f}" if u is not None else ""))

    # per-gene view, so a composite cannot hide a single-gene effect
    log("\n  per-gene medians, log2(TPM+1):")
    per_gene = {}
    hdr = f"  {'gene':<10}" + "".join(f"{n[:16]:>18}" for n in
                                      ["BCOR-alt/P1-WT", "PTCH1-alt", "both", "neither"])
    log(hdr)
    for gene in [x for x in SHH_TARGETS + SHH_MACHINERY if x in e.columns]:
        vals = {}
        for name, lbl in [("BCOR-alt / PTCH1-WT", "BCOR-alt/P1-WT"),
                          ("PTCH1(or SUFU)-alt / BCOR-WT", "PTCH1-alt"),
                          ("both altered", "both"), ("neither", "neither")]:
            idx = group[group == name].index
            v = e.loc[idx, gene].dropna()
            vals[lbl] = float(v.median()) if not v.empty else np.nan
        per_gene[gene] = vals
        log(f"  {gene:<10}" + "".join(f"{vals[k]:>18.2f}" for k in
                                     ["BCOR-alt/P1-WT", "PTCH1-alt", "both", "neither"]))

    # --- SMO-inhibitor sensitivity -------------------------------------------------------
    log("\n[SMO INHIBITORS] GDSC vismodegib and cyclopamine")
    frames = []
    for f in ["GDSC1_fitted_dose_response_27Oct23.xlsx", "GDSC2_fitted_dose_response_27Oct23.xlsx"]:
        try:
            frames.append(pd.read_excel(data_path(f)))
        except SystemExit as exc:
            log(f"  {exc}")
    drug_rows = []
    if frames:
        gd = pd.concat(frames, ignore_index=True)
        gd = gd[gd["DRUG_NAME"].isin(SMO_DRUGS)]
        key = models.reset_index()[["ModelID", "SangerModelID"]].dropna()
        gd = gd.merge(key, left_on="SANGER_MODEL_ID", right_on="SangerModelID", how="inner")
        gd["group"] = gd["ModelID"].map(group)
        for (ds, drug), sub in gd.groupby(["DATASET", "DRUG_NAME"]):
            sub = sub.dropna(subset=["LN_IC50"])
            ref_d = sub[sub["group"] == "neither"]["LN_IC50"]
            frac_above = float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean())
            entry = {"dataset": ds, "drug": drug, "n_total": int(len(sub)),
                     "median_AUC": float(sub["AUC"].median()),
                     "frac_lines_IC50_above_max_conc": frac_above,
                     "max_conc_uM": float(sub["MAX_CONC"].median()), "by_group": {}}
            for name in ["BCOR-alt / PTCH1-WT", "PTCH1(or SUFU)-alt / BCOR-WT",
                         "both altered", "neither"]:
                v = sub[sub["group"] == name]["LN_IC50"]
                if v.empty:
                    continue
                res = {"n": int(v.size), "median_lnIC50": float(v.median())}
                if name != "neither" and len(ref_d) > 2 and v.size > 2:
                    u = stats.mannwhitneyu(v, ref_d, alternative="less")
                    res["mwu_p_more_sensitive_than_neither"] = float(u.pvalue)
                entry["by_group"][name] = res
            drug_rows.append(entry)
            log(f"  {ds} {drug}: n={len(sub)}  median AUC {sub['AUC'].median():.3f}  "
                f"IC50 above top dose in {100*frac_above:.0f}% of lines "
                f"(top dose {sub['MAX_CONC'].median():g} µM)")
            for name, res in entry["by_group"].items():
                log(f"      {name:<32} n={res['n']:<4} median ln IC50 {res['median_lnIC50']:+.2f}"
                    + (f"  one-sided p={res['mwu_p_more_sensitive_than_neither']:.3f}"
                       if "mwu_p_more_sensitive_than_neither" in res else ""))

    # --- verdict ---------------------------------------------------------------------------
    by_group = {r["group"]: r for r in rows}
    ptch_arm = by_group.get("PTCH1(or SUFU)-alt / BCOR-WT")
    bcor_arm = by_group.get("BCOR-alt / PTCH1-WT")
    control_ok = bool(ptch_arm and ptch_arm["delta_vs_neither"] > 0
                      and (ptch_arm["mwu_p_greater_than_neither"] or 1) < 0.05)
    bcor_shh = bool(bcor_arm and bcor_arm["delta_vs_neither"] > 0
                    and (bcor_arm["mwu_p_greater_than_neither"] or 1) < 0.05)
    smo_adequate = [d for d in drug_rows if d["frac_lines_IC50_above_max_conc"] < 0.5]
    bcor_smo = any(
        d["by_group"].get("BCOR-alt / PTCH1-WT", {}).get("mwu_p_more_sensitive_than_neither", 1) < 0.05
        for d in smo_adequate)

    verdict = {
        "positive_control_PTCH1_arm_shows_SHH_elevation": control_ok,
        "BCOR_PTCH1WT_arm_shows_SHH_elevation": bcor_shh,
        "smo_assays_with_adequate_dynamic_range": [f"{d['dataset']} {d['drug']}" for d in smo_adequate],
        "BCOR_PTCH1WT_arm_more_SMO_sensitive": bcor_smo,
    }
    log("\n[VERDICT]")
    if not control_ok:
        verdict["verdict"] = ("NOT TESTABLE in this model system — the PTCH1-altered positive control "
                              "does not show SHH target elevation either, so a flat BCOR arm carries "
                              "no information. Report as a model-system limit, NOT as a kill.")
    elif not bcor_shh and not bcor_smo:
        verdict["verdict"] = ("K-BP FIRES — the control works and BCOR-altered / PTCH1-wild-type lines "
                              "show neither SHH target elevation nor SMO-inhibitor sensitivity. "
                              "FH-BCOR.2 dies.")
    else:
        verdict["verdict"] = ("K-BP does not fire — the BCOR-altered / PTCH1-wild-type arm shows an "
                              "effect independent of PTCH1.")
    log("  " + verdict["verdict"])

    out = {
        "sim": 16,
        "title": "Separating BCOR from the PTCH1 confound on the SHH / vismodegib node",
        "depmap_release": "24Q4 Public (figshare 27993248)",
        "gdsc_release": "8.5",
        "group_counts": counts,
        "shh_composite_genes": core,
        "shh_by_group": rows,
        "shh_per_gene_medians": per_gene,
        "smo_inhibitors": drug_rows,
        "verdict": verdict,
    }
    (HERE / "results.json").write_text(json.dumps(out, indent=2, default=str))
    pd.DataFrame(rows).to_csv(HERE / "shh_output_by_genotype.csv", index=False)
    pd.DataFrame(per_gene).T.to_csv(HERE / "shh_per_gene_medians.csv")
    log("\nWrote results.json, shh_output_by_genotype.csv, shh_per_gene_medians.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
