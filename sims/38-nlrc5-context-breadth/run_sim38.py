#!/usr/bin/env python3
"""Sim 38 — `L-V34-NLRC5-FUNC` night 2: a second and a third cell context, and the
IFN-LOW condition Sim 36 could not evaluate.

=============================================================================
THE QUESTION
=============================================================================
Night 13 executed `L-V34-NLRC5`'s eleven-night kill criterion for the first time and it
did not fire: in EndoC-betaH1 pancreatic beta-cells under IFNa at 24 h, siNLRC5 dropped
all nine class-I module genes with 6/6 sign agreement each, module median -0.8307 against
a flat housekeeping panel, at the 0.00th percentile of a 10,000-draw null.

It left THREE bounds, and this sim attacks two of them:

  (1) NOT A SARCOMA, AND ONLY ONE CELL.  P3 at best.  Tonight adds a SECOND human cell
      context (endothelial) and a THIRD context in a second species (mouse melanoma),
      with a CRISPR modality rather than siRNA.
  (2) THREE OF FOUR CONDITIONS WERE NOT EVALUABLE because NLRC5 sits at 0.483 / 0.689
      TPM — below the declared 1.0 floor — WITHOUT IFNa.  "You cannot knock down what is
      not expressed."  So what night 13 showed is that NLRC5 sustains an IFN-INDUCED
      module, and the IFN-LOW question is open IN BOTH DIRECTIONS.  Arm B is run in an
      IFN-LOW cell: HUVECs stimulated with VEGFA-165 and no interferon of any kind.

The third bound — that LINCS' CRISPR arm has no demonstrated sensitivity to its own
perturbation (`L-L1000-XPR-SELFCONTROL`, 0.90) — is NOT attacked and is carried.

  ARM B  GSE159377 — HUVEC, siNLRC5 vs siNC, n = 3 vs 3, VEGFA-165, NO interferon.
  ARM C  GSE233194 — mouse B16F10 melanoma, sgNlrc5 vs sgScramble (CRISPR KO), two
         sublines in vitro (TDM, TDMa) plus an in-vivo tumour arm.

=============================================================================
⚠ PEEK DISCLOSURE — read this before trusting ANY Arm-B verdict
=============================================================================
Before this pre-registration was written, an exploratory read of ARM B's NLRC5 row AND
its class-I module rows was performed, to establish the series was usable.  ARM B IS
THEREFORE NOT A BLIND TEST.  Every threshold below is INHERITED FROM SIM 36 (night 13)
rather than chosen tonight, precisely so that none of them can have been fitted to what
was seen; where a Sim 36 threshold needed translating to this provider's units, the
translation is stated and the NUMBER IS UNCHANGED.
ARM C WAS NOT READ BEFORE THIS SCRIPT WAS WRITTEN and is blind.

=============================================================================
DECLARED FREE CHOICES — BEFORE THE COMPUTATION (ADR-0030)
=============================================================================
1. ESTIMATOR, by name.
   * ARM B per-gene contrast = DIFFERENCE OF GROUP MEDIANS on the provider's own log2
     scale.  That the provider's per-sample columns ARE already log2 is VERIFIED, not
     assumed: the provider's own `G2_vs_G1_log2FoldChange` column equals
     (median-group-2 minus median-group-1) to a maximum absolute error of 4.1e-08 across
     all 31,782 rows, whereas log2(G2/G1) does not (max error 28.98).
   * ARM C per-gene contrast = DIFFERENCE OF GROUP MEDIANS on the provider's
     DESeq2 log2(normalised count + 1) scale.
   * Per-panel aggregation = MEDIAN over the panel's genes.  (Sim 36 used `median`
     over replicates of a paired ratio, then `median` over the panel; arms B and C are
     UNPAIRED, so the replicate step is a group median instead.)
   * ⚠ PSEUDOCOUNT DECLARATION (night-11 clarification to ADR-0030 s1).  Arm B: NONE
     applied by this script; the provider's own transform is unknown to it.  Arm C: the
     provider applied +1 to normalised counts.  NEITHER IS Sim 36's
     log2((kd + 0.5)/(ct + 0.5)).  THESE ARE DIFFERENT QUANTITIES FROM SIM 36'S AND
     FROM EACH OTHER'S, and no number here may be compared numerically to Sim 36's
     -0.8307.  Only the SIGN and the module-versus-housekeeping CONTRAST transfer.
2. THRESHOLDS, each with the anchor it was calibrated against.  All inherited.
   * K-38-B0 / K-38-C0 adequacy: NLRC5/Nlrc5 group-median contrast < 0 AND FULL sign
     agreement across every knockdown-vs-control replicate pair.  Anchor: Sim 36's
     K-36-A0, which required 6/6 negative at the attainable p floor.  Full sign
     agreement is the unpaired translation of "6/6 negative"; the requirement is
     UNCHANGED in strength and is the stricter reading at n = 3.
   * K-38-B1 / K-38-C1 module bar: the module median minus the housekeeping median must
     reach -0.30.  Anchor: Sim 36 measured module -0.8307 against housekeeping +0.0111,
     a gap of -0.8418.  -0.30 is ~1/3 of it: a bar Sim 36's own result clears nearly
     three times over, and one a null cannot reach.
   * DETECTION FLOOR.  Arm B: 1.0 on the provider's log2 scale.  Arm C: 1.0 on the
     provider's log2(count+1) scale.  Anchor: Sim 36's 1.0 TPM floor, number unchanged,
     applied on each provider's own scale.  A gene at or below the floor IN THE CONTROL
     GROUP is NOT EVALUABLE and is reported as such, never scored as zero — this is the
     rule that made three of Sim 36's four arms NOT EVALUABLE and it is kept verbatim.
   * EMPIRICAL NULL: 10,000 random same-size panels drawn without replacement from all
     genes above floor; seed 20261226, declared.
3. PANELS, taken VERBATIM from Sim 36 and not re-chosen:
     module (human)  = HLA-A, HLA-B, HLA-C, HLA-E, B2M, TAP1, TAP2, PSMB8, PSMB9
     module (mouse)  = H2-K1, H2-D1, B2m, Tap1, Tap2, Psmb8, Psmb9   [7 orthologues;
       HLA-A/B/C are a 2-gene mouse locus and HLA-E's mouse counterpart (Qa-1b/H2-T23)
       is NOT a 1:1 orthologue — it is reported SEPARATELY and is NOT in the panel]
     housekeeping    = ACTB, GAPDH, RPL13A, TBP, PPIA  (mouse: Actb, Gapdh, Rpl13a, Tbp, Ppia)
     IFN non-class-I = IFIT1, IFIT3, MX1, OAS1, ISG15, IRF9  (mouse: Ifit1, Ifit3, Mx1,
       Oas1a, Isg15, Irf9) — Sim 36's specificity control, to separate "class-I module
       falls" from "the whole interferon programme falls"
     STAT1 is reported on its own, as Sim 36 did.

=============================================================================
KILL CRITERIA — PRE-REGISTERED
=============================================================================
K-38-B0  ADEQUACY GATE, ARM B, EVALUATED FIRST.  NLRC5 must be above the detection floor
         in the control group AND must fall with full sign agreement.  If it is below
         floor the arm is NOT EVALUABLE for the same reason Sim 36's IFN-low arms were.
         If it is above floor but does not fall with full sign agreement, the knockdown
         is UNVERIFIED and the arm is NOT EVALUABLE — a weak knockdown is not a licence
         to read the module.
K-38-B1  THE SECOND-CONTEXT TEST.  FIRES — i.e. the dependence does NOT reproduce in an
         IFN-low human endothelial cell — if (module median - housekeeping median) is
         greater than or equal to -0.30.
K-38-C0  ADEQUACY GATE, ARM C, same rule, per sub-arm.
K-38-C1  THE THIRD-CONTEXT TEST, same bar, per sub-arm.
K-38-D1  SPECIFICITY.  Fires if the IFN non-class-I panel falls as far as the class-I
         module (i.e. its median is at or below the module's), which would make any
         module fall a general interferon collapse rather than a class-I one.  Sim 36
         measured -0.157 against -0.8307 and this did not fire there.
K-38-E1  IN-VIVO COMPOSITION GUARD, ARM C in-vivo only, DECLARED IN ADVANCE AS
         ONE-DIRECTIONAL: a whole-tumour sample contains immune cells, which carry class
         I themselves.  If the in-vivo arm's immune-content markers (Ptprc, Cd3e, Cd8a)
         differ between groups by more than the module does, the in-vivo module reading
         is CONFOUNDED BY COMPOSITION and is reported as such.  It can only cast doubt
         on the in-vivo arm, never support it.

A criterion whose comparison does not exist in the data is reported NOT EVALUABLE, as
Sim 36's K-36-D1 was.  It is never recorded as "does not fire".
=============================================================================
"""
import gzip
import io
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

MODULE_H = ["HLA-A", "HLA-B", "HLA-C", "HLA-E", "B2M", "TAP1", "TAP2", "PSMB8", "PSMB9"]
MODULE_M = ["H2-K1", "H2-D1", "B2m", "Tap1", "Tap2", "Psmb8", "Psmb9"]
HK_H = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
HK_M = ["Actb", "Gapdh", "Rpl13a", "Tbp", "Ppia"]
IFN_H = ["IFIT1", "IFIT3", "MX1", "OAS1", "ISG15", "IRF9"]
IFN_M = ["Ifit1", "Ifit3", "Mx1", "Oas1a", "Isg15", "Irf9"]
EXTRA_H = ["STAT1", "NLRC5", "CIITA", "CD74"]
EXTRA_M = ["Stat1", "Nlrc5", "Ciita", "Cd74", "H2-T23"]
IMMUNE_M = ["Ptprc", "Cd3e", "Cd8a"]

FLOOR = 1.0               # inherited from Sim 36, applied on each provider's own scale
MODULE_BAR = -0.30        # inherited: ~1/3 of Sim 36's -0.8418 module-minus-housekeeping
N_NULL = 10000
SEED = 20261226
# ---------------------------------------------------------------------------


def med(x):
    return float(np.median(np.asarray(x, dtype=float)))


def contrast_table(df, ctrl, treat, genes, floor):
    rows = []
    for g in genes:
        if g not in df.index:
            rows.append({"gene": g, "status": "ABSENT FROM TABLE"})
            continue
        cv = list(np.asarray(df.loc[g, ctrl], dtype=float))
        tv = list(np.asarray(df.loc[g, treat], dtype=float))
        c, t = med(cv), med(tv)
        pairs = [(a - b) for a in tv for b in cv]
        agree = sum(1 for p in pairs if p * (t - c) > 0)
        rows.append({"gene": g, "ctrl_median": round(c, 4), "treat_median": round(t, 4),
                     "contrast": round(t - c, 4),
                     "status": "scored" if c > floor else
                     "NOT EVALUABLE (control median at/below detection floor)",
                     "sign_agreement": agree, "n_pairs": len(pairs),
                     "full_sign_agreement": agree == len(pairs)})
    return rows


def panel_median(rows):
    s = [r for r in rows if r.get("status") == "scored"]
    return (round(med([r["contrast"] for r in s]), 4) if s else None), len(s), s


def empirical_null(df, ctrl, treat, floor, k, observed, rng):
    cm = df[ctrl].median(axis=1)
    keep = cm > floor
    con = (df[treat].median(axis=1) - cm)[keep].dropna().values
    if observed is None or k < 1 or len(con) < k:
        return None
    draws = np.array([med(rng.choice(con, k, replace=False)) for _ in range(N_NULL)])
    return {"n_draws": N_NULL, "panel_size": k, "n_pool": int(len(con)),
            "observed": observed,
            "percentile_of_observed_in_null": round(float((draws < observed).mean() * 100), 2),
            "null_median": round(float(np.median(draws)), 4)}


def run_arm(tag, df, ctrl, treat, module, hk, ifn, extra, stat1_name, floor, rng, notes):
    print(f"\n{'='*78}\n{tag}\n  ctrl={ctrl}\n  treat={treat}\n{'='*78}", flush=True)
    arm = {"arm": tag, "ctrl_columns": ctrl, "treat_columns": treat,
           "detection_floor": floor, "notes": notes}

    # ---- adequacy gate, FIRST ---------------------------------------------
    nl = "NLRC5" if "NLRC5" in extra else "Nlrc5"
    g = contrast_table(df, ctrl, treat, [nl], floor)[0]
    arm["adequacy_gate"] = {"gene": nl, "row": g}
    if g.get("status") == "ABSENT FROM TABLE":
        arm["adequacy_gate"]["result"] = "NOT EVALUABLE — gene absent from the table"
    elif g["status"].startswith("NOT EVALUABLE"):
        arm["adequacy_gate"]["result"] = (
            "NOT EVALUABLE — the gene is at or below the detection floor in the control "
            "group. You cannot knock down what is not expressed (Sim 36's own finding).")
    elif g["contrast"] < 0 and g["full_sign_agreement"]:
        arm["adequacy_gate"]["result"] = "PASSES — knockdown verified"
    elif g["contrast"] < 0:
        arm["adequacy_gate"]["result"] = (
            f"FAILS — knockdown UNVERIFIED: falls by {g['contrast']} but sign agreement "
            f"is only {g['sign_agreement']}/{g['n_pairs']}, not full. ARM NOT EVALUABLE.")
    else:
        arm["adequacy_gate"]["result"] = (
            f"FAILS — the gene does not fall ({g['contrast']}). ARM NOT EVALUABLE.")
    print(f"  GATE {nl}: ctrl={g.get('ctrl_median')} treat={g.get('treat_median')} "
          f"d={g.get('contrast')} sign={g.get('sign_agreement')}/{g.get('n_pairs')}")
    print(f"  GATE -> {arm['adequacy_gate']['result']}", flush=True)

    # ---- panels (computed and reported regardless, so a failed gate is legible) ---
    arm["panels"] = {}
    for label, genes in (("class-I module", module), ("housekeeping", hk),
                         ("IFN non-class-I", ifn)):
        rows = contrast_table(df, ctrl, treat, genes, floor)
        m, n, scored = panel_median(rows)
        arm["panels"][label] = {"genes": rows, "median_contrast": m, "n_scored": n,
                                "n_full_sign_agreement": sum(
                                    1 for r in scored if r["full_sign_agreement"])}
        print(f"  {label:17s} median={m}  n_scored={n}/{len(genes)}  "
              f"full-sign {arm['panels'][label]['n_full_sign_agreement']}/{n}")
        for r in rows:
            print(f"      {r['gene']:8s} ctrl={r.get('ctrl_median','-')!s:>9s} "
                  f"treat={r.get('treat_median','-')!s:>9s} d={r.get('contrast','-')!s:>9s} "
                  f"sign={r.get('sign_agreement','-')}/{r.get('n_pairs','-')}  {r['status']}")

    arm["other_genes"] = contrast_table(df, ctrl, treat, extra, floor)
    for r in arm["other_genes"]:
        print(f"  [other] {r['gene']:8s} d={r.get('contrast','-')!s:>9s}  {r['status']}")

    mm = arm["panels"]["class-I module"]["median_contrast"]
    hh = arm["panels"]["housekeeping"]["median_contrast"]
    ii = arm["panels"]["IFN non-class-I"]["median_contrast"]
    arm["null"] = empirical_null(df, ctrl, treat, floor,
                                 arm["panels"]["class-I module"]["n_scored"], mm, rng)
    print(f"  null: {arm['null']}")

    # ---- module criterion --------------------------------------------------
    if not arm["adequacy_gate"]["result"].startswith("PASSES"):
        arm["module_criterion"] = {
            "result": "NOT EVALUABLE — the adequacy gate did not pass, so the module "
                      "reading carries no information about NLRC5 dependence",
            "module_median": mm, "housekeeping_median": hh,
            "module_minus_housekeeping": None if (mm is None or hh is None)
            else round(mm - hh, 4), "bar": MODULE_BAR}
    elif mm is None or hh is None:
        arm["module_criterion"] = {"result": "NOT EVALUABLE — a panel has no scored genes",
                                   "module_median": mm, "housekeeping_median": hh}
    else:
        delta = mm - hh
        arm["module_criterion"] = {
            "module_median": mm, "housekeeping_median": hh,
            "module_minus_housekeeping": round(delta, 4), "bar": MODULE_BAR,
            "result": "does not fire — the module falls below the bar, i.e. the "
                      "dependence REPRODUCES in this context" if delta < MODULE_BAR
            else "FIRES — the dependence does NOT reproduce in this context"}
    print(f"  MODULE CRITERION -> {arm['module_criterion']['result']}  "
          f"(module {mm} - hk {hh} = {arm['module_criterion'].get('module_minus_housekeeping')}, "
          f"bar {MODULE_BAR})", flush=True)

    # ---- K-38-D1 specificity ----------------------------------------------
    if mm is None or ii is None:
        arm["K-38-D1"] = {"result": "NOT EVALUABLE", "module": mm, "ifn_non_classI": ii}
    else:
        arm["K-38-D1"] = {"module": mm, "ifn_non_classI": ii,
                          "result": "FIRES — the whole interferon programme moves as much "
                                    "as the class-I module; not a class-I-specific effect"
                          if ii <= mm else "does not fire — the effect is class-I-specific"}
    print(f"  K-38-D1 {arm['K-38-D1']['result']} (module {mm} vs IFN-non-classI {ii})")

    s1 = [r for r in arm["other_genes"] if r["gene"] == stat1_name]
    arm["stat1"] = s1[0] if s1 else None
    return arm


def main():
    rng = np.random.default_rng(SEED)
    out = {"sim": 38, "night": 14, "date": "2026-12-26", "seed": SEED,
           "question": "L-V34-NLRC5-FUNC night 2 — a second and third cell context, and "
                       "the IFN-LOW condition Sim 36 could not evaluate",
           "declared_before_run": {
               "estimator": "per-gene contrast = DIFFERENCE OF GROUP MEDIANS on each "
                            "provider's own log2 scale; per-panel aggregation = MEDIAN",
               "pseudocount": "ARM B: none applied by this script (provider's transform "
                              "unknown to it). ARM C: provider applied +1 to DESeq2 "
                              "normalised counts. NEITHER is Sim 36's "
                              "log2((kd+0.5)/(ct+0.5)); no number here may be compared "
                              "numerically to Sim 36's -0.8307 — only sign and the "
                              "module-vs-housekeeping contrast transfer",
               "detection_floor": FLOOR,
               "floor_handling": "a gene at or below the floor in the CONTROL group is "
                                 "NOT EVALUABLE and is never scored as zero",
               "module_bar": MODULE_BAR,
               "module_bar_anchor": "Sim 36 module -0.8307 vs housekeeping +0.0111, gap "
                                    "-0.8418; the bar is ~1/3 of it",
               "panels": {"module_human": MODULE_H, "module_mouse": MODULE_M,
                          "housekeeping_human": HK_H, "housekeeping_mouse": HK_M,
                          "ifn_non_classI_human": IFN_H, "ifn_non_classI_mouse": IFN_M},
               "peek_disclosure": "ARM B's NLRC5 row AND class-I module rows were read "
                                  "before this pre-registration was written. ARM B IS NOT "
                                  "BLIND. Every threshold is INHERITED FROM SIM 36, not "
                                  "chosen tonight, so none can have been fitted. ARM C was "
                                  "not read beforehand and is blind.",
               "carried_constraint": "L-L1000-XPR-SELFCONTROL (0.90) is carried, not "
                                     "attacked: no LINCS-CRISPR claim is made here.",
           },
           "arms": {}}

    # ---------------- ARM B : GSE159377, HUVEC ------------------------------
    xls = os.path.join(DATA, "GSE159377_gene_exp_with_symbol.xls.gz")
    with gzip.open(xls, "rb") as f:
        raw = f.read()
    b = pd.read_excel(io.BytesIO(raw), engine="xlrd")
    # verify the provider's columns are already log2 (stated above, computed here)
    d = b.dropna(subset=["G1", "G2"])
    err_diff = float(np.nanmax(np.abs((d["G2"] - d["G1"]) - d["G2_vs_G1_log2FoldChange"])))
    with np.errstate(divide="ignore", invalid="ignore"):
        rat = np.log2((d["G2"] + 1e-9) / (d["G1"] + 1e-9)) - d["G2_vs_G1_log2FoldChange"]
    err_ratio = float(np.nanmax(np.abs(rat.replace([np.inf, -np.inf], np.nan))))
    out["arm_B_scale_verification"] = {
        "max_abs_error_if_columns_are_log2": round(err_diff, 12),
        "max_abs_error_if_columns_are_linear": round(err_ratio, 4),
        "conclusion": "the provider's per-sample columns ARE already log2 — its own "
                      "log2FoldChange equals the difference of group means on them",
        "n_rows": int(len(d))}
    print(f"ARM B scale verification: {out['arm_B_scale_verification']}", flush=True)
    b = b.set_index("Symbol")
    b = b[~b.index.duplicated(keep="first")]

    out["arms"]["B"] = run_arm(
        "ARM B — GSE159377, HUVEC, siNLRC5 vs siNC, VEGFA-165, NO INTERFERON "
        "(the IFN-LOW condition Sim 36 could not evaluate)",
        b, ["siNC_1", "siNC_2", "siNC_3"], ["siNLRC5_1", "siNLRC5_2", "siNLRC5_3"],
        MODULE_H, HK_H, IFN_H, EXTRA_H, "STAT1", FLOOR, rng,
        ["Human umbilical vein endothelial cells — a SECOND human cell context, and the "
         "first IFN-low one. Endothelium is mesoderm-derived, so nearer the mesenchymal "
         "lineage than Sim 36's pancreatic beta-cell, but it is NOT a sarcoma: P3/P4.",
         "n = 3 vs 3 UNPAIRED. The two-sided Mann-Whitney floor at 3 v 3 is p = 0.1, so "
         "NO p-value can reach significance here by construction and none is offered. "
         "Full sign agreement (9/9 pairs) is the strongest statement this n supports.",
         "⚠ NOT BLIND — see the peek disclosure."])

    # ---------------- ARM C : GSE233194, mouse B16F10 -----------------------
    def load_c(fn):
        """Provider ships Ensembl IDs in `Row.names` with symbols in a `Gene_name`
        column; re-index on the SYMBOL so the declared panels resolve. Duplicate
        symbols are collapsed keep-first (declared: no aggregation across duplicate
        symbol rows, because the values are already log-scale and summing them would be
        wrong)."""
        with gzip.open(os.path.join(DATA, fn), "rt", encoding="utf-8-sig") as f:
            t = pd.read_csv(f)
        if "Gene_name" not in t.columns:
            raise SystemExit(f"{fn}: expected a Gene_name column, got {list(t.columns)}")
        t = t.set_index(t["Gene_name"].astype(str).str.strip())
        t = t.drop(columns=[c for c in ("Row.names", "Gene_name", "NCBI_ID")
                            if c in t.columns])
        t = t.apply(pd.to_numeric, errors="coerce")
        return t[~t.index.duplicated(keep="first")]

    for fn, sub in (("GSE233194_TDM_DESeq2_log2_plus1_normalized_count.csv.gz", "TDM"),
                    ("GSE233194_TDMa_DESeq2_log2_plus1_normalized_count.csv.gz", "TDMa"),
                    ("GSE233194_VIVO_DESeq2_log2_plus1_normalized_count.csv.gz", "VIVO")):
        p = os.path.join(DATA, fn)
        if not os.path.exists(p):
            out["arms"][f"C_{sub}"] = {"verdict": "NOT EVALUABLE — file not on disk",
                                       "file": fn}
            print(f"\nARM C/{sub}: file missing — {fn}")
            continue
        t = load_c(fn)
        print(f"\nARM C/{sub}: {t.shape}, columns={list(t.columns)}", flush=True)
        ctrl = [c for c in t.columns if "scramble" in c.lower() or "sgsc" in c.lower()]
        treat = [c for c in t.columns if "nlrc5" in c.lower()]
        if len(ctrl) < 2 or len(treat) < 2:
            out["arms"][f"C_{sub}"] = {
                "verdict": "NOT EVALUABLE — could not resolve >=2 control and >=2 "
                           "knockout columns from the provider header",
                "columns": list(t.columns), "ctrl_found": ctrl, "treat_found": treat}
            print(f"  NOT EVALUABLE — ctrl={ctrl} treat={treat}")
            continue
        notes = ["Mouse B16F10 melanoma, sgNlrc5 CRISPR knockout — a THIRD cell context, "
                 "a SECOND species, and a CRISPR modality where arm B and Sim 36's GEO "
                 "arm are both siRNA. NOT a sarcoma and not human: P4.",
                 "Mouse class I is a 2-gene locus (H2-K1, H2-D1); the HLA-E counterpart "
                 "H2-T23/Qa-1b is NOT a 1:1 orthologue and is reported separately."]
        if sub == "VIVO":
            notes.append("⚠ WHOLE TUMOUR: contains immune cells that carry class I "
                         "themselves — see K-38-E1, declared one-directional in advance.")
        arm = run_arm(f"ARM C/{sub} — GSE233194, mouse B16F10 {sub}, sgNlrc5 vs sgScramble",
                      t, ctrl, treat, MODULE_M, HK_M, IFN_M, EXTRA_M, "Stat1", FLOOR,
                      rng, notes)
        if sub == "VIVO":
            imm = contrast_table(t, ctrl, treat, IMMUNE_M, FLOOR)
            im, inn, _ = panel_median(imm)
            mm = arm["panels"]["class-I module"]["median_contrast"]
            arm["K-38-E1"] = {
                "immune_markers": imm, "immune_median": im, "module_median": mm,
                "result": "NOT EVALUABLE" if (im is None or mm is None) else (
                    "FIRES — immune content moves further than the module; the in-vivo "
                    "module reading is CONFOUNDED BY COMPOSITION"
                    if abs(im) > abs(mm) else
                    "does not fire — immune content moves less than the module")}
            print(f"  K-38-E1 {arm['K-38-E1']['result']} "
                  f"(immune {im} vs module {mm})", flush=True)
        out["arms"][f"C_{sub}"] = arm

    with open(os.path.join(HERE, "sim38_verdict.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote sim38_verdict.json")


if __name__ == "__main__":
    main()
