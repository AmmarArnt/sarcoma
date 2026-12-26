#!/usr/bin/env python3
"""Sim 39 ADDENDUM — a criterion I wrote wrong, reported as written and then amended.

=============================================================================
WHAT HAPPENED, STATED BEFORE ANY RESULT (mandate item 5: record, do not quietly fix)
=============================================================================
`run_sim39.py` pre-registered ONE detection floor and applied it to the CONTROL group
for every panel, including the CIC-DUX4 TARGET panel that forms the adequacy gate
K-39-A0.  In a LOSS-of-function design that is correct: the question is whether a gene
that IS expressed moves.  In a GAIN-of-function design it is structurally wrong, because
the canonical CIC-DUX4 targets are SUPPOSED to be absent from an empty-vector cell —
ETV4's empty-vector median in 293T is -1.261 logCPM, i.e. below the declared 1.0 floor —
so the gate could not see the very thing it exists to verify.

K-39-A0 therefore returned `NOT EVALUABLE (no scored targets)` for arms A and B.  That
verdict is a property of MY CRITERION, not of the data, and it is kept in
`sim39_verdict.json` rather than overwritten.  This is the same failure mode as night
8's K-24-B1, which scanned three compartments when the enzyme in question lives in a
fourth; both evaluations were kept then and both are kept now.

THE AMENDMENT, declared here before it is run:

  K-39-A0'  For a GAIN-of-function arm only, the action gate applies the detection floor
            to the group in which the gene is EXPECTED to be expressed — the TREATED
            group — while the module panels keep the floor on the CONTROL group,
            unchanged.  The bar (>= 2.0 log2 units median, full sign agreement) and
            every downstream threshold are UNCHANGED.  Nothing is re-cut after seeing a
            result; one mis-sited floor is moved to the side of the contrast where the
            gate's own logic puts it.

ARM C IS NOT RESCUED BY THIS AMENDMENT AND IS NOT RE-CUT.  Arms C1/C2/C3 failed K-39-A0
on its merits: the shRNA and degrader arms move the canonical target panel by -1.328,
-1.473 and -0.641 log2 units against a declared bar of -2.000.  The bar STAYS at 2.0.
Arm C is reported below as an explicitly POST-HOC, EXPLICITLY NOT-EVALUABLE descriptive
addendum, so that a later night can see what it would have said, and it is not counted
as a night on any lead.

=============================================================================
AND ONE OBSERVATION THAT IS ITSELF WORTH THE RUN
=============================================================================
Arm C3 is a p300 DEGRADER in CDS2.  Nights 11 and 13 used the p300/CBP CATALYTIC
INHIBITOR iP300w in GSE165729, where the same canonical target panel moved ETV4 by
-7.023 log2 (night 11; reproduced by night 13 to -7.0228).  Tonight's degrader moves
ETV4 by the amount printed below.  Both numbers are computed on different providers,
different cell lines and different units, so they are NOT a controlled comparison — but
if they differ by an order of magnitude, the night-11/13 axis rests on one modality.
"""
import gzip
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

LOADING = ["TAP1", "TAP2", "PSMB8", "PSMB9", "B2M", "HLA-E"]
HEAVY = ["HLA-A", "HLA-B", "HLA-C"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
TARGETS = ["ETV4", "ETV5", "DUSP6", "SPRY4"]

FLOOR_LOG2 = 1.0
FLOOR_CPM = 1.0
ACTION_BAR = 2.0
SEPARATION_BAR = 20.0
DRIFT_BAR = 1.0
N_DECILES = 10
MIN_PANEL_GENES = 2
N_NULL_DRAWS = 10000
SEED = 20261226          # declared before the run


def med(x):
    return float(np.median(np.asarray(x, dtype=float)))


def load_logcpm(fname):
    with gzip.open(os.path.join(DATA, fname), "rt") as f:
        df = pd.read_csv(f, sep="\t", index_col=0)
    df.index = [str(i).strip().strip('"') for i in df.index]
    return df


def load_counts_to_log2cpm(fname):
    with gzip.open(os.path.join(DATA, fname), "rt") as f:
        df = pd.read_csv(f, sep="\t", index_col=0)
    df.columns = [str(c).strip().strip('"').strip("\u201c").strip("\u201d") for c in df.columns]
    df.index = [str(i).strip().strip('"').split("_", 1)[-1] for i in df.index]
    df = df.apply(pd.to_numeric, errors="coerce").dropna(how="all")
    df = df.groupby(level=0).sum()
    return np.log2(df / df.sum(axis=0) * 1e6 + 1.0)


def contrasts(df, ctrl, treat, genes, floor, floor_group):
    rows = []
    for g in genes:
        if g not in df.index:
            rows.append({"gene": g, "status": "ABSENT FROM TABLE"})
            continue
        c, t = med(df.loc[g, ctrl]), med(df.loc[g, treat])
        anchor = c if floor_group == "control" else t
        agree = sum(1 for a in df.loc[g, treat] for b in df.loc[g, ctrl]
                    if (a - b) * (t - c) > 0)
        rows.append({"gene": g, "ctrl_median": round(c, 4), "treat_median": round(t, 4),
                     "contrast": round(t - c, 4),
                     "floor_anchor_group": floor_group, "floor_anchor_value": round(anchor, 4),
                     "status": "scored" if anchor > floor else "below floor",
                     "sign_agreement": agree, "n_pairs": len(treat) * len(ctrl)})
    return rows


def panel_median(rows):
    s = [r for r in rows if r.get("status") == "scored"]
    return (round(med([r["contrast"] for r in s]), 4) if s else None), len(s)


def decile_table(df, ctrl, treat, floor):
    cm = df[ctrl].median(axis=1)
    keep = cm > floor
    sub, cmk = df[keep], cm[keep]
    con = sub[treat].median(axis=1) - cmk
    dec = pd.qcut(cmk.rank(method="first"), N_DECILES, labels=False)
    pct = pd.Series(index=sub.index, dtype=float)
    for d in range(N_DECILES):
        m = dec == d
        pct[m] = con[m].rank(pct=True) * 100.0
    return pct, dec, cmk, con, int(keep.sum())


def panel_pct(pct, dec, cmk, con, genes):
    per, vals = {}, []
    for g in genes:
        if g in pct.index and not np.isnan(pct[g]):
            per[g] = {"within_decile_percentile": round(float(pct[g]), 2),
                      "decile": int(dec[g]), "ctrl_median": round(float(cmk[g]), 4),
                      "contrast": round(float(con[g]), 4)}
            vals.append(float(pct[g]))
        else:
            per[g] = {"within_decile_percentile": None,
                      "note": "absent or at/below detection floor"}
    return {"per_gene": per, "n_scored": len(vals),
            "median_within_decile_percentile": round(med(vals), 2) if vals else None}


def empirical_null(pct, n_genes, observed, rng):
    """Expression-blind null: random panels of the same size from the scored pool."""
    pool = pct.dropna().values
    if len(pool) < n_genes or observed is None:
        return None
    draws = np.array([med(rng.choice(pool, n_genes, replace=False))
                      for _ in range(N_NULL_DRAWS)])
    return {"n_draws": N_NULL_DRAWS, "panel_size": n_genes,
            "observed": observed,
            "percentile_of_observed_in_null": round(float((draws < observed).mean() * 100), 2),
            "null_median": round(float(np.median(draws)), 2)}


def full_arm(name, df, ctrl, treat, floor, predicted_sign, word, gain, notes, rng):
    print(f"\n{'='*78}\n{name}\n  {word}   ctrl={ctrl}  treat={treat}\n{'='*78}")
    arm = {"arm": name, "direction": word, "ctrl_columns": ctrl, "treat_columns": treat,
           "detection_floor": floor, "predicted_separation_sign": predicted_sign,
           "notes": notes}

    # --- K-39-A0 as written (floor on control) : kept, not overwritten ------
    rows_asw = contrasts(df, ctrl, treat, TARGETS, floor, "control")
    m_asw, n_asw = panel_median(rows_asw)
    arm["K-39-A0_as_written"] = {
        "floor_applied_to": "control group",
        "targets": rows_asw, "median_contrast": m_asw, "n_scored": n_asw,
        "result": "NOT EVALUABLE BY CONSTRUCTION in a gain-of-function arm"
        if (gain and n_asw == 0) else ("PASSES" if m_asw is not None and (
            (m_asw >= ACTION_BAR) if gain else (m_asw <= -ACTION_BAR)) else "FAILS")}
    print(f"  K-39-A0 (as written, floor on control) -> {arm['K-39-A0_as_written']['result']}"
          f"  median={m_asw} n_scored={n_asw}")

    # --- K-39-A0' amended (gain-of-function: floor on treated) --------------
    fg = "treated" if gain else "control"
    rows = contrasts(df, ctrl, treat, TARGETS, floor, fg)
    m, n = panel_median(rows)
    scored = [r for r in rows if r.get("status") == "scored"]
    full_sign = bool(scored) and all(r["sign_agreement"] == r["n_pairs"] for r in scored)
    right = m is not None and ((m >= ACTION_BAR) if gain else (m <= -ACTION_BAR))
    passes = bool(right and full_sign)
    arm["K-39-A0_amended"] = {
        "floor_applied_to": f"{fg} group", "bar": ACTION_BAR,
        "expected_direction": "UP" if gain else "DOWN",
        "targets": rows, "median_contrast": m, "n_scored": n,
        "full_sign_agreement": full_sign,
        "result": "PASSES" if passes else "FAILS -> ARM NOT EVALUABLE"}
    print(f"  K-39-A0' (amended, floor on {fg}) -> {arm['K-39-A0_amended']['result']}"
          f"  median={m}  full_sign={full_sign}")
    for r in rows:
        print(f"      {r['gene']:7s} ctrl={r.get('ctrl_median','-')!s:>9s} "
              f"treat={r.get('treat_median','-')!s:>9s} d={r.get('contrast','-')!s:>9s} "
              f"{r['status']}")
    if not passes:
        arm["verdict"] = "ARM NOT EVALUABLE — amended adequacy gate did not pass either"
        return arm

    # --- raw panels (floor on control, UNCHANGED) ---------------------------
    arm["raw"] = {}
    for label, genes in (("loading", LOADING), ("heavy", HEAVY),
                         ("housekeeping", HOUSEKEEPING)):
        rr = contrasts(df, ctrl, treat, genes, floor, "control")
        mm, nn = panel_median(rr)
        arm["raw"][label] = {"genes": rr, "median_contrast": mm, "n_scored": nn,
                             "verdict": None if nn >= MIN_PANEL_GENES
                             else f"NOT EVALUABLE (<{MIN_PANEL_GENES} scored)"}
        print(f"  raw {label:14s} median={mm} n_scored={nn}"
              f"{'  ' + arm['raw'][label]['verdict'] if arm['raw'][label]['verdict'] else ''}")
        for r in rr:
            print(f"      {r['gene']:7s} ctrl={r.get('ctrl_median','-')!s:>9s} "
                  f"treat={r.get('treat_median','-')!s:>9s} d={r.get('contrast','-')!s:>9s} "
                  f"{r['status']}")

    # --- K-39-D1 ------------------------------------------------------------
    hk = arm["raw"]["housekeeping"]["median_contrast"]
    d1 = hk is not None and abs(hk) > DRIFT_BAR
    arm["K-39-D1"] = {"housekeeping_median": hk, "bar": DRIFT_BAR,
                      "result": "FIRES — raw-difference leg UNUSABLE in this arm" if d1
                      else "does not fire"}
    print(f"  K-39-D1 {arm['K-39-D1']['result']}  (hk median {hk})")

    # --- rank leg -----------------------------------------------------------
    pct, dec, cmk, con, nabove = decile_table(df, ctrl, treat, floor)
    arm["rank"] = {"n_genes_above_floor": nabove, "panels": {}}
    for label, genes in (("loading", LOADING), ("heavy", HEAVY),
                         ("housekeeping", HOUSEKEEPING)):
        p = panel_pct(pct, dec, cmk, con, genes)
        p["verdict"] = (None if p["n_scored"] >= MIN_PANEL_GENES
                        else f"NOT EVALUABLE (<{MIN_PANEL_GENES} scored)")
        arm["rank"]["panels"][label] = p
        print(f"    {label:14s} median within-decile pct = "
              f"{p['median_within_decile_percentile']} (n={p['n_scored']})"
              f"{'  ' + p['verdict'] if p['verdict'] else ''}")
        for g, v in p["per_gene"].items():
            print(f"        {g:7s} {v}")

    # --- empirical nulls ----------------------------------------------------
    arm["rank"]["null"] = {}
    for label in ("loading", "heavy"):
        p = arm["rank"]["panels"][label]
        arm["rank"]["null"][label] = empirical_null(
            pct, max(p["n_scored"], 1), p["median_within_decile_percentile"], rng)
        print(f"    null({label}) {arm['rank']['null'][label]}")

    # --- K-39-B1 ------------------------------------------------------------
    lp = arm["rank"]["panels"]["loading"]["median_within_decile_percentile"]
    hp = arm["rank"]["panels"]["heavy"]["median_within_decile_percentile"]
    if lp is None or hp is None:
        arm["K-39-B1"] = {"result": "NOT EVALUABLE — a panel has too few genes above floor",
                          "loading_pct": lp, "heavy_pct": hp}
    else:
        sep = lp - hp
        reached = (sep <= -SEPARATION_BAR) if predicted_sign < 0 else (sep >= SEPARATION_BAR)
        arm["K-39-B1"] = {"loading_pct": lp, "heavy_pct": hp, "separation": round(sep, 2),
                          "bar": SEPARATION_BAR, "predicted_sign": predicted_sign,
                          "result": "does not fire — predicted separation reached" if reached
                          else "FIRES — the split is not reproduced in this arm"}
    print(f"  K-39-B1 {arm['K-39-B1']['result']}  "
          f"(separation {arm['K-39-B1'].get('separation')}, bar {SEPARATION_BAR}, "
          f"predicted sign {predicted_sign:+d})")

    # --- K-39-C1 ------------------------------------------------------------
    incon = []
    for label in ("loading", "heavy"):
        raw = arm["raw"][label]["median_contrast"]
        pc = arm["rank"]["panels"][label]["median_within_decile_percentile"]
        if raw is None or pc is None:
            continue
        if np.sign(raw) and np.sign(pc - 50.0) and np.sign(raw) != np.sign(pc - 50.0):
            incon.append({"panel": label, "raw_median": raw, "rank_median": pc})
    arm["K-39-C1"] = {"inconsistent_panels": incon,
                      "result": "FIRES — arm AMBIGUOUS, raw and rank disagree in sign"
                      if incon else "does not fire"}
    print(f"  K-39-C1 {arm['K-39-C1']['result']} {incon if incon else ''}")
    return arm


def descriptive_only(name, df, ctrl, treat, floor, notes):
    """Arm C: NOT EVALUABLE at the declared bar. Printed post-hoc, never as a result."""
    print(f"\n{'-'*78}\nPOST-HOC DESCRIPTIVE — {name}\n"
          f"  NOT EVALUABLE at the declared K-39-A0 bar; the bar was NOT re-cut.\n{'-'*78}")
    out = {"arm": name, "status": "NOT EVALUABLE at the declared bar — POST-HOC "
                                  "DESCRIPTIVE ONLY, not a result, not a night on any lead",
           "post_hoc": True, "pre_registered": False, "notes": notes, "panels": {}}
    for label, genes in (("targets", TARGETS), ("loading", LOADING), ("heavy", HEAVY),
                         ("housekeeping", HOUSEKEEPING)):
        rr = contrasts(df, ctrl, treat, genes, floor, "control")
        mm, nn = panel_median(rr)
        out["panels"][label] = {"genes": rr, "median_contrast": mm, "n_scored": nn}
        print(f"  {label:14s} median={mm} (n={nn})")
        for r in rr:
            print(f"      {r['gene']:7s} d={r.get('contrast','-')!s:>9s}  {r['status']}")
    pct, dec, cmk, con, nabove = decile_table(df, ctrl, treat, floor)
    out["rank"] = {"n_genes_above_floor": nabove, "panels": {}}
    for label, genes in (("loading", LOADING), ("heavy", HEAVY)):
        p = panel_pct(pct, dec, cmk, con, genes)
        out["rank"]["panels"][label] = p
        print(f"    {label:14s} within-decile pct = {p['median_within_decile_percentile']}"
              f" (n={p['n_scored']})")
    lp = out["rank"]["panels"]["loading"]["median_within_decile_percentile"]
    hp = out["rank"]["panels"]["heavy"]["median_within_decile_percentile"]
    out["separation_if_it_had_been_evaluable"] = (
        round(lp - hp, 2) if (lp is not None and hp is not None) else None)
    print(f"    separation (NOT a result) = {out['separation_if_it_had_been_evaluable']}")
    return out


def main():
    rng = np.random.default_rng(SEED)
    out = {"sim": 39, "addendum": "amended adequacy gate + post-hoc arm-C description",
           "night": 14, "date": "2026-12-26", "seed": SEED,
           "amendment_declared_before_run": (
               "K-39-A0 as written applied the detection floor to the CONTROL group for "
               "the CIC-DUX4 target panel, which in a GAIN-of-function arm is the group "
               "where those genes are supposed to be absent. The as-written verdict is "
               "kept. K-39-A0' applies the floor to the TREATED group for gain-of-function "
               "arms only; bar and all downstream thresholds UNCHANGED. Arm C is NOT "
               "rescued and its bar was NOT re-cut."),
           "arms": {}}

    a = load_logcpm("GSE295623_logcpm_May2024.txt.gz")
    b = load_logcpm("GSE295624_logcpm_April2023.txt.gz")
    c = load_counts_to_log2cpm("GSE248116_All_samples_data_counts.tsv.gz")

    out["arms"]["A"] = full_arm(
        "ARM A — GSE295623, 293T, May-2024 batch", a, ["A1", "A2", "A3"], ["B1", "B2", "B3"],
        FLOOR_LOG2, -1, "CIC::DUX4 INTRODUCED (gain of function)", True,
        ["293T = human embryonic kidney, NOT a sarcoma cell: P4 on the Directness ladder.",
         "Provider logCPM; the provider's own pseudocount is unknown to this script."], rng)
    out["arms"]["B"] = full_arm(
        "ARM B — GSE295624, 293T, April-2023 batch", b, ["A1", "A2", "A3"], ["D1", "D2", "D3"],
        FLOOR_LOG2, -1, "CIC::DUX4 INTRODUCED (gain of function)", True,
        ["Independent BATCH, same laboratory: independent on batch, CORRELATED on provider "
         "and cell background."], rng)

    for nm, ctrl, treat, notes in [
        ("ARM C1 — GSE248116, CDS1, shRNA CIC-DUX4 KD",
         ["L3_CDS1_CTRL_Rep1"],
         ["L3_CDS1_CIC_DUX4_KDQ_Rep1", "L3_CDS1_CIC_DUX4_KDS_Rep1"],
         ["n = 1 control vs 2 shRNAs; no replicate-level statistic is reachable.",
          "CORRELATED ON STUDY with GSE248040/GSE248117 (nights 6, 9 — chromatin)."]),
        ("ARM C2 — GSE248116, CDS2, shRNA CIC-DUX4 KD",
         ["L4_CDS2_CTRL_Rep1"],
         ["L4_CDS2_CIC_DUX4_KDQ_Rep1", "L4_CDS2_CIC_DUX4_KDS_Rep1"],
         ["n = 1 control vs 2 shRNAs."]),
        ("ARM C3 — GSE248116, CDS2, p300 DEGRADER",
         ["CDS2_Degrader_Exp_A_control", "CDS2_Degrader_Exp_B_control"],
         ["CDS2_Degrader_Exp_A_100_mM", "CDS2_Degrader_Exp_B_100_mM"],
         ["A DEGRADER; nights 11/13 used the catalytic inhibitor iP300w. n = 2 vs 2."]),
    ]:
        out["arms"][nm.split()[1]] = descriptive_only(nm, c, ctrl, treat, FLOOR_CPM, notes)

    # --- K-39-E1 ------------------------------------------------------------
    sa = out["arms"]["A"].get("K-39-B1", {}).get("separation")
    sb = out["arms"]["B"].get("K-39-B1", {}).get("separation")
    if sa is None or sb is None:
        out["K-39-E1"] = {"A": sa, "B": sb,
                          "result": "NOT EVALUABLE — a gain-of-function arm did not reach "
                                    "the separation statistic"}
    else:
        out["K-39-E1"] = {"A_separation": sa, "B_separation": sb,
                          "result": "does not fire — the two batches agree in sign"
                          if np.sign(sa) == np.sign(sb)
                          else "FIRES — the gain-of-function result is a batch effect"}
    print(f"\nK-39-E1 {out['K-39-E1']['result']}  (A={sa}, B={sb})")

    # --- target-engagement comparison against nights 11/13 ------------------
    eng = {}
    for k in ("A", "B"):
        g = [r for r in out["arms"][k]["K-39-A0_amended"]["targets"] if r["gene"] == "ETV4"]
        eng[k] = g[0]["contrast"] if g else None
    for k in ("C1", "C2", "C3"):
        g = [r for r in out["arms"][k]["panels"]["targets"]["genes"] if r["gene"] == "ETV4"]
        eng[k] = g[0].get("contrast") if g else None
    out["etv4_engagement_across_modalities"] = {
        "tonight": eng,
        "night_11_and_13_iP300w_GSE165729": -7.0228,
        "caveat": "DIFFERENT providers, cell lines and units — NOT a controlled comparison. "
                  "Reported because an order-of-magnitude gap would mean the night-11/13 "
                  "axis rests on a single modality.",
    }
    print(f"\nETV4 engagement: {out['etv4_engagement_across_modalities']}")

    with open(os.path.join(HERE, "sim39_addendum_verdict.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote sim39_addendum_verdict.json")


if __name__ == "__main__":
    main()
