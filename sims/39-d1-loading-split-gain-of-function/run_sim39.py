#!/usr/bin/env python3
"""Sim 39 — `L-D1-LOADING-SPLIT`, night 2: the falsifier night 13 wrote down, executed
in CIC-DUX4 perturbation series nights 11-13 did not touch, and in the OPPOSITE
DIRECTION.

=============================================================================
THE QUESTION
=============================================================================
Night 13 opened `L-D1-LOADING-SPLIT` at 0.50, explicitly "a DIRECTION, not a result":
within expression-matched classes, suppressing CIC-DUX4 activity with a p300/CBP
inhibitor moved the peptide-loading / immunoproteasome arm (TAP1, TAP2, PSMB8, PSMB9,
B2M, HLA-E; median within-decile percentile 81.6) far above the classical heavy chains
(HLA-A, HLA-B, HLA-C; 35.0) — a +46.5 percentile-point separation.  Neither panel
cleared the declared >= 90 bar; only PSMB9 (94.39) did individually, and TAP1 missed by
0.94 (89.06) and was FLAGGED, not re-thresholded.

Night 13 pre-registered the falsifier verbatim:

    "if a second CIC-DUX4 perturbation series with an expression readout shows the
     heavy chains moving with the loading genes, the split is noise"

and recorded that GSE165729, GSE291596 and GSE279467 are SPENT.

=============================================================================
WHAT IS NEW TONIGHT, AND WHY IT IS A HARDER TEST
=============================================================================
Arms A and B run the perturbation BACKWARDS.  Every night that has touched this axis
SUPPRESSED the fusion (siRNA on night 9, a p300/CBP inhibitor on nights 11 and 13).
Here the fusion is INTRODUCED into a naive human cell.  If the split is a real property
of CIC::DUX4 activity, then introducing the fusion must SUPPRESS the loading arm
preferentially — the mirror image.  A split that appears under suppression but not
under induction is a property of the drug, not of the driver.

  ARM A  GSE295623, 293T, empty vector (A1-A3) vs HA-CIC::DUX4 (B1-B3), May-2024 batch
  ARM B  GSE295624, 293T, empty vector (A1-A3) vs HA-CIC::DUX4 (D1-D3), April-2023 batch
  ARM C  GSE248116, human CIC-DUX4 SARCOMA lines CDS1/CDS2 — shRNA CIC-DUX4 knockdown
         (KDQ, KDS) and a p300 DEGRADER arm.  Same direction as nights 11/13, different
         cell line, degrader rather than catalytic inhibitor.

=============================================================================
DECLARED FREE CHOICES — BEFORE THE COMPUTATION (ADR-0030)
=============================================================================
1. ESTIMATOR, by name.
   * Per-gene contrast = DIFFERENCE OF GROUP MEDIANS on the provider's log2 scale.
     Arms A/B: the provider's own logCPM (already log2; no pseudocount applied here).
     Arm C: log2(CPM + 1), CPM computed from the provider's raw counts by this script.
   * PSEUDOCOUNT DECLARATION (night-11 clarification to ADR-0030 s1): arms A/B carry
     NO pseudocount applied by this script — the provider applied its own and this
     script does not know its value.  Arm C carries +1 ON THE CPM SCALE.  Both are
     DIFFERENT QUANTITIES from Sim 32's +0.5 and from Sim 36's
     log2((kd + 0.5)/(ct + 0.5)) and MUST NOT be compared numerically to either.
   * Per-panel aggregation = MEDIAN over the panel's genes.
   * Rank statistic = WITHIN-EXPRESSION-DECILE PERCENTILE RANK of a gene's contrast,
     among all detected genes in the same decile.  10 equal-count deciles, assigned by
     the CONTROL-GROUP MEDIAN expression.  This is Sim 37's Leg 3 statistic, copied,
     not re-derived.
2. THRESHOLDS, with the anchor each was calibrated against.
   * K-39-A0 action bar: |median contrast| >= 2.0 log2 units on the canonical CIC-DUX4
     target panel, with full sign agreement.  Anchor: night 11's own action control
     reached ETV4 -7.023, and night 13 reproduced it at -7.0228.  2.0 is well inside it.
     ⚠ DISCLOSURE, see s"PEEK" below — this bar is NOT blind for arms A/B.
   * K-39-B1 separation bar: 20.0 percentile points, SIGNED in the direction the
     hypothesis predicts for that arm.  Anchor: night 13 measured +46.5 under
     suppression; 20.0 is less than half of it, i.e. a bar night 13's own data clears
     twice over.  Chosen as half-of-half so that a real effect of night 13's size
     cannot miss it and a null cannot reach it.
   * K-39-D1 drift bar: |housekeeping panel median| > 1.0 log2 units.  Anchor: night
     11's iP300w housekeeping median was -1.301, which is exactly what made night 13's
     correction necessary.  1.0 sits just below the value that broke the earlier night.
3. ASSAY DETECTION FLOOR, and what is done at it.
   * Arms A/B: 1.0 on the provider's logCPM scale, applied to the CONTROL-group median.
     The provider's logCPM goes negative (observed minimum well below 0), so a floor on
     the log scale is the right place for it.  Genes at or below the floor in the
     control group are EXCLUDED from the decile construction and from any panel; a panel
     left with fewer than 2 genes is reported NOT EVALUABLE, never silently shrunk.
   * Arm C: 1.0 CPM on the control-group median, same handling.
4. Panels are taken VERBATIM from Sim 37 (night 13) and are not re-chosen tonight:
     loading = TAP1, TAP2, PSMB8, PSMB9, B2M, HLA-E
     heavy   = HLA-A, HLA-B, HLA-C
     housekeeping = ACTB, GAPDH, RPL13A, TBP, PPIA

=============================================================================
PEEK DISCLOSURE — read this before trusting K-39-A0 (ADR-0030, mandate item 5)
=============================================================================
Before this pre-registration was written, an exploratory read of the CIC-DUX4 TARGET
panel (ETV4, ETV5, DUSP6, SPRY4, CCND2) in arms A and B was performed, to establish
that the system works at all before committing a night to it.  ETV4 read +9.162 (arm A)
and +8.209 (arm B).  The K-39-A0 bar of 2.0 was therefore set KNOWING the answer and is
not a blind threshold.
THE CLASS-I MODULE, THE HOUSEKEEPING PANEL AND ARM C WERE NOT READ BEFORE THIS SCRIPT
WAS WRITTEN.  K-39-B1, K-39-C1, K-39-D1 and K-39-E1 are blind.

=============================================================================
KILL CRITERIA — PRE-REGISTERED
=============================================================================
K-39-A0  ADEQUACY GATE, EVALUATED FIRST.  The perturbation must have worked: the
         canonical target panel must move by >= 2.0 log2 units with full sign
         agreement, in the direction the arm's design implies (UP for the
         gain-of-function arms A/B, DOWN for the loss-of-function arm C).  If it does
         not, the arm is NOT EVALUABLE and nothing downstream in that arm is reported
         as a result.
K-39-B1  THE HEADLINE FALSIFIER (night 13's, operationalised).  FIRES — and the split
         is noise — if the signed loading-minus-heavy separation in within-decile
         percentile points fails to reach 20.0 in the direction the arm predicts.
         For arms A/B (fusion INTRODUCED) the predicted sign is NEGATIVE: loading
         should be suppressed relative to heavy chains.  For arm C (fusion REMOVED) the
         predicted sign is POSITIVE, as on night 13.
K-39-C1  SIGN-CONSISTENCY GUARD.  Fires if the raw group-median difference and the
         within-decile percentile rank disagree in SIGN for either panel in an arm.
         A firing here makes the arm AMBIGUOUS rather than resolved; it does not by
         itself support or refute the lead.
K-39-D1  HOUSEKEEPING DRIFT.  Fires if |housekeeping panel median contrast| > 1.0 log2
         units.  If it fires, the RAW-difference leg of that arm is declared unusable
         and only the rank leg is read.  (This is the control that night 11 could not
         pass and night 13 had to work around.)
K-39-E1  CROSS-BATCH REPRODUCTION.  Fires if arms A and B disagree in SIGN on the
         loading-minus-heavy separation — which would make the gain-of-function result
         a batch effect rather than a property of the fusion.

A criterion whose comparison does not exist in the data is reported NOT EVALUABLE, as
Sim 36's K-36-D1 was; it is never recorded as "does not fire".
=============================================================================
"""
import gzip
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

# ---- declared before the computation ---------------------------------------
LOADING = ["TAP1", "TAP2", "PSMB8", "PSMB9", "B2M", "HLA-E"]
HEAVY = ["HLA-A", "HLA-B", "HLA-C"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
TARGETS = ["ETV4", "ETV5", "DUSP6", "SPRY4"]

FLOOR_LOG2 = 1.0          # arms A/B, provider logCPM scale, control-group median
FLOOR_CPM = 1.0           # arm C, CPM scale, control-group median
ACTION_BAR = 2.0          # K-39-A0
SEPARATION_BAR = 20.0     # K-39-B1, percentile points, signed
DRIFT_BAR = 1.0           # K-39-D1
N_DECILES = 10
MIN_PANEL_GENES = 2
# ----------------------------------------------------------------------------


def med(x):
    return float(np.median(np.asarray(x, dtype=float)))


def load_logcpm(fname):
    with gzip.open(os.path.join(DATA, fname), "rt") as f:
        df = pd.read_csv(f, sep="\t", index_col=0)
    df.index = [str(i).strip().strip('"') for i in df.index]
    return df


def load_counts_to_log2cpm(fname):
    """Arm C: provider raw counts -> CPM -> log2(CPM + 1). Pseudocount +1, declared."""
    with gzip.open(os.path.join(DATA, fname), "rt") as f:
        df = pd.read_csv(f, sep="\t", index_col=0)
    df.columns = [str(c).strip().strip('"').strip('\u201c').strip('\u201d') for c in df.columns]
    # index looks like ENSG00000000003_TSPAN6
    sym = [str(i).strip().strip('"').split("_", 1)[-1] for i in df.index]
    df.index = sym
    df = df.apply(pd.to_numeric, errors="coerce").dropna(how="all")
    df = df.groupby(level=0).sum()                 # collapse duplicate symbols by sum of counts
    cpm = df / df.sum(axis=0) * 1e6
    return np.log2(cpm + 1.0)


def panel_report(df, ctrl, treat, genes, floor, label):
    """Per-gene contrast (difference of group medians) for a named panel."""
    rows = []
    for g in genes:
        if g not in df.index:
            rows.append({"gene": g, "status": "ABSENT FROM TABLE"})
            continue
        c = med(df.loc[g, ctrl]); t = med(df.loc[g, treat])
        rows.append({"gene": g, "ctrl_median": round(c, 4), "treat_median": round(t, 4),
                     "contrast": round(t - c, 4),
                     "status": "below floor" if c <= floor else "scored",
                     "sign_agreement": int(sum(
                         1 for a in df.loc[g, treat] for b in df.loc[g, ctrl]
                         if (a - b) * (t - c) > 0)),
                     "n_pairs": len(treat) * len(ctrl)})
    scored = [r for r in rows if r.get("status") == "scored"]
    out = {"panel": label, "genes": rows, "n_scored": len(scored)}
    out["median_contrast"] = round(med([r["contrast"] for r in scored]), 4) if scored else None
    if len(scored) < MIN_PANEL_GENES:
        out["verdict"] = "NOT EVALUABLE (fewer than %d genes above floor)" % MIN_PANEL_GENES
    return out


def decile_percentiles(df, ctrl, treat, floor, panels):
    """Within-expression-decile percentile rank of each gene's contrast.

    Deciles assigned by CONTROL-GROUP MEDIAN expression over all genes above floor.
    """
    ctrl_med = df[ctrl].median(axis=1)
    keep = ctrl_med > floor
    sub = df[keep]
    cm = ctrl_med[keep]
    contrast = sub[treat].median(axis=1) - cm
    dec = pd.qcut(cm.rank(method="first"), N_DECILES, labels=False)
    pct = pd.Series(index=sub.index, dtype=float)
    for d in range(N_DECILES):
        m = dec == d
        pct[m] = contrast[m].rank(pct=True) * 100.0
    res = {"n_genes_above_floor": int(keep.sum()), "panels": {}}
    for label, genes in panels.items():
        vals, per_gene = [], {}
        for g in genes:
            if g in pct.index and not np.isnan(pct[g]):
                per_gene[g] = {"within_decile_percentile": round(float(pct[g]), 2),
                               "decile": int(dec[g]),
                               "ctrl_median": round(float(cm[g]), 4),
                               "contrast": round(float(contrast[g]), 4)}
                vals.append(float(pct[g]))
            else:
                per_gene[g] = {"within_decile_percentile": None,
                               "note": "absent or at/below detection floor"}
        res["panels"][label] = {
            "per_gene": per_gene, "n_scored": len(vals),
            "median_within_decile_percentile": round(med(vals), 2) if vals else None,
            "verdict": None if len(vals) >= MIN_PANEL_GENES
            else "NOT EVALUABLE (fewer than %d genes above floor)" % MIN_PANEL_GENES,
        }
    return res


def run_arm(name, df, ctrl, treat, floor, predicted_sign, direction_word, notes):
    print(f"\n{'='*78}\nARM {name}  ({direction_word})  ctrl={ctrl}  treat={treat}\n{'='*78}")
    arm = {"arm": name, "direction": direction_word, "ctrl_columns": ctrl,
           "treat_columns": treat, "detection_floor": floor,
           "predicted_separation_sign": predicted_sign, "notes": notes}

    # ---------------- K-39-A0 : adequacy gate, FIRST -------------------------
    tgt = panel_report(df, ctrl, treat, TARGETS, floor, "CIC-DUX4 canonical targets")
    want_up = predicted_sign < 0          # fusion introduced -> targets up
    scored = [r for r in tgt["genes"] if r.get("status") == "scored"]
    passes, detail = False, {}
    if scored:
        m = tgt["median_contrast"]
        full_sign = all(r["sign_agreement"] == r["n_pairs"] for r in scored)
        right_dir = (m >= ACTION_BAR) if want_up else (m <= -ACTION_BAR)
        passes = bool(right_dir and full_sign)
        detail = {"median_contrast": m, "bar": ACTION_BAR,
                  "expected_direction": "UP" if want_up else "DOWN",
                  "full_sign_agreement": full_sign}
    arm["K-39-A0"] = {"gate": "action/adequacy control", "target_panel": tgt,
                      "detail": detail,
                      "result": "PASSES" if passes else
                      ("FAILS -> ARM NOT EVALUABLE" if scored else "NOT EVALUABLE (no scored targets)")}
    print(f"  K-39-A0 {arm['K-39-A0']['result']}   targets median="
          f"{tgt['median_contrast']}  (bar {'+' if want_up else '-'}{ACTION_BAR})")
    for r in tgt["genes"]:
        print(f"      {r['gene']:7s} {r.get('contrast', 'n/a')!s:>9s}  {r['status']}")
    if not passes:
        arm["verdict"] = "ARM NOT EVALUABLE — adequacy gate did not pass"
        return arm

    # ---------------- panels, raw ------------------------------------------
    arm["raw"] = {
        "loading": panel_report(df, ctrl, treat, LOADING, floor, "loading/immunoproteasome"),
        "heavy": panel_report(df, ctrl, treat, HEAVY, floor, "classical heavy chains"),
        "housekeeping": panel_report(df, ctrl, treat, HOUSEKEEPING, floor, "housekeeping"),
    }
    for k in ("loading", "heavy", "housekeeping"):
        p = arm["raw"][k]
        print(f"  raw {k:14s} median={p['median_contrast']}  n_scored={p['n_scored']}"
              f"{'  ' + p['verdict'] if p.get('verdict') else ''}")
        for r in p["genes"]:
            print(f"      {r['gene']:7s} ctrl={r.get('ctrl_median','-')!s:>9s} "
                  f"treat={r.get('treat_median','-')!s:>9s} d={r.get('contrast','-')!s:>9s} "
                  f"{r['status']}")

    # ---------------- K-39-D1 : housekeeping drift --------------------------
    hk = arm["raw"]["housekeeping"]["median_contrast"]
    d1 = hk is not None and abs(hk) > DRIFT_BAR
    arm["K-39-D1"] = {"housekeeping_median": hk, "bar": DRIFT_BAR,
                      "result": "FIRES — raw-difference leg declared UNUSABLE in this arm"
                      if d1 else "does not fire"}
    print(f"  K-39-D1 {arm['K-39-D1']['result']} (hk median {hk})")

    # ---------------- rank leg ---------------------------------------------
    rk = decile_percentiles(df, ctrl, treat, floor,
                            {"loading": LOADING, "heavy": HEAVY,
                             "housekeeping": HOUSEKEEPING})
    arm["rank"] = rk
    print(f"  rank leg: {rk['n_genes_above_floor']} genes above floor")
    for label in ("loading", "heavy", "housekeeping"):
        p = rk["panels"][label]
        print(f"    {label:14s} median within-decile pct = "
              f"{p['median_within_decile_percentile']}  (n={p['n_scored']})"
              f"{'  ' + p['verdict'] if p.get('verdict') else ''}")
        for g, v in p["per_gene"].items():
            print(f"        {g:7s} {v}")

    # ---------------- K-39-B1 : the headline falsifier ----------------------
    lp = rk["panels"]["loading"]["median_within_decile_percentile"]
    hp = rk["panels"]["heavy"]["median_within_decile_percentile"]
    if lp is None or hp is None:
        arm["K-39-B1"] = {"result": "NOT EVALUABLE — a panel has too few genes above floor",
                          "loading_pct": lp, "heavy_pct": hp}
    else:
        sep = lp - hp
        reached = (sep <= -SEPARATION_BAR) if predicted_sign < 0 else (sep >= SEPARATION_BAR)
        arm["K-39-B1"] = {
            "loading_pct": lp, "heavy_pct": hp, "separation": round(sep, 2),
            "bar": SEPARATION_BAR, "predicted_sign": predicted_sign,
            "result": "does not fire — the predicted separation is reached"
            if reached else "FIRES — the split is not reproduced in this arm"}
    print(f"  K-39-B1 {arm['K-39-B1']['result']}  "
          f"(separation {arm['K-39-B1'].get('separation')} vs bar {SEPARATION_BAR}, "
          f"predicted sign {predicted_sign:+d})")

    # ---------------- K-39-C1 : sign consistency ----------------------------
    incon = []
    for label in ("loading", "heavy"):
        raw = arm["raw"][label]["median_contrast"]
        pc = rk["panels"][label]["median_within_decile_percentile"]
        if raw is None or pc is None:
            continue
        # rank leg is centred on 50: above 50 means "rose relative to its class"
        if np.sign(raw) != 0 and np.sign(pc - 50.0) != 0 and np.sign(raw) != np.sign(pc - 50.0):
            incon.append({"panel": label, "raw_median": raw, "rank_median": pc})
    arm["K-39-C1"] = {"inconsistent_panels": incon,
                      "result": "FIRES — arm is AMBIGUOUS, raw and rank disagree in sign"
                      if incon else "does not fire"}
    print(f"  K-39-C1 {arm['K-39-C1']['result']} {incon if incon else ''}")
    return arm


def main():
    out = {"sim": 39, "night": 14, "date": "2026-12-26",
           "question": "L-D1-LOADING-SPLIT night 2 — night 13's falsifier, run in "
                       "untouched series and in the opposite perturbation direction",
           "declared_before_run": {
               "estimator": "per-gene contrast = difference of GROUP MEDIANS on the "
                            "provider log2 scale; per-panel aggregation = MEDIAN; rank "
                            "statistic = within-expression-decile percentile rank "
                            "(10 equal-count deciles by control-group median)",
               "pseudocount": "arms A/B: NONE applied by this script (provider logCPM, "
                              "provider's own pseudocount unknown). arm C: +1 on the CPM "
                              "scale, i.e. log2(CPM+1). BOTH ARE DIFFERENT QUANTITIES "
                              "from Sim 32's +0.5 and Sim 36's log2((kd+0.5)/(ct+0.5)) "
                              "and must not be compared numerically to either",
               "detection_floor": {"arms_A_B_logCPM": FLOOR_LOG2, "arm_C_CPM": FLOOR_CPM,
                                   "applied_to": "control-group median",
                                   "handling": "excluded from deciles and from panels; a "
                                               "panel with <2 scored genes is NOT EVALUABLE"},
               "thresholds": {"K-39-A0 action bar": ACTION_BAR,
                              "K-39-B1 separation bar (signed, percentile points)": SEPARATION_BAR,
                              "K-39-D1 housekeeping drift bar": DRIFT_BAR},
               "panels": {"loading": LOADING, "heavy": HEAVY,
                          "housekeeping": HOUSEKEEPING, "targets": TARGETS},
               "peek_disclosure": "The CIC-DUX4 TARGET panel in arms A/B was read before "
                                  "this pre-registration was written (ETV4 +9.162 / +8.209); "
                                  "the K-39-A0 bar is therefore NOT blind. The class-I "
                                  "module, the housekeeping panel and all of arm C were "
                                  "not read beforehand; K-39-B1/C1/D1/E1 are blind.",
           },
           "arms": {}}

    a = load_logcpm("GSE295623_logcpm_May2024.txt.gz")
    b = load_logcpm("GSE295624_logcpm_April2023.txt.gz")
    c = load_counts_to_log2cpm("GSE248116_All_samples_data_counts.tsv.gz")
    print(f"loaded: GSE295623 {a.shape}, GSE295624 {b.shape}, GSE248116 {c.shape}")
    print(f"GSE248116 columns: {list(c.columns)}")

    out["arms"]["A"] = run_arm(
        "A (GSE295623, 293T, May-2024 batch)", a, ["A1", "A2", "A3"], ["B1", "B2", "B3"],
        FLOOR_LOG2, -1, "CIC::DUX4 INTRODUCED (gain of function)",
        ["293T = human embryonic kidney, NOT a sarcoma cell: P4 on the Directness ladder.",
         "Provider logCPM; the provider's own pseudocount is unknown to this script."])

    out["arms"]["B"] = run_arm(
        "B (GSE295624, 293T, April-2023 batch)", b, ["A1", "A2", "A3"], ["D1", "D2", "D3"],
        FLOOR_LOG2, -1, "CIC::DUX4 INTRODUCED (gain of function)",
        ["Independent BATCH of the same contrast from the same laboratory: independent on "
         "batch, CORRELATED on provider and cell background."])

    # Arm C: two sub-arms. Columns come from the provider header, printed above.
    cdefs = [
        ("C1 (GSE248116, CDS1 sarcoma line, shRNA CIC-DUX4 KD)",
         ["L3_CDS1_CTRL_Rep1"], ["L3_CDS1_CIC_DUX4_KDQ_Rep1", "L3_CDS1_CIC_DUX4_KDS_Rep1"],
         +1, "CIC-DUX4 REMOVED (shRNA, loss of function)",
         ["n = 1 control vs 2 shRNAs: a DIRECTION at best, no replicate-level statistic "
          "is reachable and none is offered.",
          "CORRELATED ON STUDY with GSE248040/GSE248117, used for chromatin on nights 6 and 9."]),
        ("C2 (GSE248116, CDS2 sarcoma line, shRNA CIC-DUX4 KD)",
         ["L4_CDS2_CTRL_Rep1"], ["L4_CDS2_CIC_DUX4_KDQ_Rep1", "L4_CDS2_CIC_DUX4_KDS_Rep1"],
         +1, "CIC-DUX4 REMOVED (shRNA, loss of function)",
         ["n = 1 control vs 2 shRNAs — direction only."]),
        ("C3 (GSE248116, CDS2, p300 DEGRADER)",
         ["CDS2_Degrader_Exp_A_control", "CDS2_Degrader_Exp_B_control"],
         ["CDS2_Degrader_Exp_A_100_mM", "CDS2_Degrader_Exp_B_100_mM"],
         +1, "CIC-DUX4 activity removed (p300 DEGRADER, loss of function)",
         ["A DEGRADER, where nights 11 and 13 used the catalytic inhibitor iP300w — a "
          "different modality on the same node, in a different cell line.",
          "n = 2 vs 2."]),
    ]
    for nm, ctrl, treat, sign, word, notes in cdefs:
        have = [x for x in ctrl + treat if x in c.columns]
        if len(have) != len(ctrl + treat):
            out["arms"][nm.split()[0]] = {
                "arm": nm, "verdict": "NOT EVALUABLE — expected columns absent",
                "expected": ctrl + treat, "found": list(c.columns)}
            print(f"\nARM {nm}: NOT EVALUABLE — columns missing")
            continue
        out["arms"][nm.split()[0]] = run_arm(nm, c, ctrl, treat, FLOOR_CPM, sign, word, notes)

    # ---------------- K-39-E1 : cross-batch reproduction --------------------
    sa = out["arms"]["A"].get("K-39-B1", {}).get("separation")
    sb = out["arms"]["B"].get("K-39-B1", {}).get("separation")
    if sa is None or sb is None:
        out["K-39-E1"] = {"result": "NOT EVALUABLE — a gain-of-function arm did not reach "
                                    "the separation statistic", "A": sa, "B": sb}
    else:
        agree = np.sign(sa) == np.sign(sb)
        out["K-39-E1"] = {"A_separation": sa, "B_separation": sb,
                          "result": "does not fire — the two batches agree in sign"
                          if agree else "FIRES — the gain-of-function result is a batch effect"}
    print(f"\nK-39-E1 {out['K-39-E1']['result']}  (A={sa}, B={sb})")

    with open(os.path.join(HERE, "sim39_verdict.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote sim39_verdict.json")


if __name__ == "__main__":
    main()
