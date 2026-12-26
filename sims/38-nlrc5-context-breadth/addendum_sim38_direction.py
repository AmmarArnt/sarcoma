#!/usr/bin/env python3
"""Sim 38 ADDENDUM — I pre-registered the WRONG PERTURBATION DIRECTION for arm C, the
adequacy gate caught it, and what the data actually contains is better than what I asked
for.  Recorded, not quietly fixed (mandate item 5).

=============================================================================
THE DEFECT, STATED BEFORE ANY RESULT
=============================================================================
`run_sim38.py` describes GSE233194 as *"mouse B16F10 melanoma, sgNlrc5 vs sgScramble
CRISPR KO"* and gates arm C on *Nlrc5* FALLING.  That came from reading the series'
one-line overall_design — *"transduced with scramble sgRNA or Nlrc5 targeting sgRNA"* —
and taking "targeting sgRNA" to mean knockout.  **The series TITLE says what it actually
is: "Targeted demethylation and ACTIVATION of NLRC5 augments cancer immunogenicity
through MHC class I."**  An "Nlrc5-targeting sgRNA" in a targeted-demethylation study is
an ACTIVATION reagent.

The data says so unambiguously and the gate caught it: *Nlrc5* rises **+1.911 (TDM),
+3.662 (TDMa) and +2.691 (VIVO)** log2 units, with FULL sign agreement in all three.
`K-38-C0` therefore FAILS in every arm — "the gene does not fall" — and all three arms
are `NOT EVALUABLE` against the criteria as written.  **That verdict stands in
`sim38_verdict.json` and is not overwritten.  The adequacy gate did its job: a
mis-specified perturbation direction was caught by the gate rather than by a reader.**

⚠ AND ONE DOWNSTREAM CRITERION IS DIRECTION-BLIND BECAUSE OF THE SAME ERROR.
`K-38-D1` fires when the IFN non-class-I panel sits at or below the class-I module.  For
a KNOCKDOWN, that is the right specificity test: if everything falls together it is an
interferon collapse.  For a GAIN of function it means the OPPOSITE — an IFN panel below
a rising module is exactly what specificity looks like.  **`K-38-D1` is reported as FIRED
in all three arms, as declared and NOT re-cut, and its firing there means the reverse of
what it was built to mean.**  That is said here rather than left for a reader to notice.

=============================================================================
WHAT THIS ADDENDUM DOES, AND WHAT IT IS NOT
=============================================================================
It re-evaluates arm C as the GAIN-of-function experiment it is.  Every criterion below
is **POST-HOC and NOT PRE-REGISTERED**: the direction was wrong in the pre-registration,
so nothing here can be claimed as a blind test.  It is written as `"post_hoc": true,
"pre_registered": false` in the verdict JSON and must be read that way everywhere.

It does NOT:
  * rescue arm C's pre-registered verdict — that stays NOT EVALUABLE;
  * re-cut any threshold — the module bar keeps its magnitude 0.30 and only its SIGN is
    flipped to match the perturbation direction, which is the minimum change that makes
    the comparison mean anything;
  * count as a night on `L-V34-NLRC5-FUNC` in its own right.  A post-hoc re-reading of a
    mis-specified arm is not an independent night and will not be claimed as one.

POST-HOC CRITERIA (direction-corrected, magnitudes unchanged):
  G-38-C0'  The ACTIVATION must be verified: Nlrc5 group-median contrast > 0 with full
            sign agreement.
  G-38-C1'  The module must RISE relative to housekeeping by at least +0.30 — the mirror
            of K-38-C1's -0.30, same magnitude.
  G-38-D1'  SPECIFICITY, direction-corrected: fires if the IFN non-class-I panel rises AS
            MUCH AS the class-I module (which would make the module rise an interferon
            bystander effect).  Does not fire if the module rises more, and is STRONGEST
            when the IFN panel moves the other way.
  G-38-E1   The in-vivo composition guard from the pre-registration is kept VERBATIM and
            is one-directional: it already FIRED (immune +2.4815 vs module +2.2392), so
            the in-vivo arm is CONFOUNDED BY COMPOSITION and is excluded from any claim.

ESTIMATOR AND FLOOR ARE UNCHANGED from `run_sim38.py`: per-gene contrast = difference of
group medians on the provider's DESeq2 log2(normalised count + 1) scale; per-panel
aggregation = median; floor 1.0 on that scale applied to the control group; empirical
null 10,000 draws, seed 20261226.  ⚠ The provider's +1 pseudocount is on NORMALISED
COUNTS and is a DIFFERENT QUANTITY from Sim 36's log2((kd+0.5)/(ct+0.5)); no number here
may be compared numerically to Sim 36's -0.8307.
"""
import gzip
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

MODULE_M = ["H2-K1", "H2-D1", "B2m", "Tap1", "Tap2", "Psmb8", "Psmb9"]
HK_M = ["Actb", "Gapdh", "Rpl13a", "Tbp", "Ppia"]
IFN_M = ["Ifit1", "Ifit3", "Mx1", "Oas1a", "Isg15", "Irf9"]
EXTRA_M = ["Stat1", "Nlrc5", "Ciita", "Cd74", "H2-T23"]
IMMUNE_M = ["Ptprc", "Cd3e", "Cd8a"]
FLOOR = 1.0
BAR = 0.30            # magnitude unchanged from K-38-C1; SIGN flipped to match direction
N_NULL = 10000
SEED = 20261226


def med(x):
    return float(np.median(np.asarray(x, dtype=float)))


def load(fn):
    with gzip.open(os.path.join(DATA, fn), "rt", encoding="utf-8-sig") as f:
        t = pd.read_csv(f)
    t = t.set_index(t["Gene_name"].astype(str).str.strip())
    t = t.drop(columns=[c for c in ("Row.names", "Gene_name", "NCBI_ID") if c in t.columns])
    t = t.apply(pd.to_numeric, errors="coerce")
    return t[~t.index.duplicated(keep="first")]


def rows_for(df, ctrl, treat, genes):
    out = []
    for g in genes:
        if g not in df.index:
            out.append({"gene": g, "status": "ABSENT FROM TABLE"})
            continue
        cv = list(np.asarray(df.loc[g, ctrl], dtype=float))
        tv = list(np.asarray(df.loc[g, treat], dtype=float))
        c, t = med(cv), med(tv)
        pairs = [a - b for a in tv for b in cv]
        agree = sum(1 for p in pairs if p * (t - c) > 0)
        out.append({"gene": g, "ctrl_median": round(c, 4), "treat_median": round(t, 4),
                    "contrast": round(t - c, 4),
                    "status": "scored" if c > FLOOR else
                    "NOT EVALUABLE (control median at/below floor)",
                    "sign_agreement": agree, "n_pairs": len(pairs),
                    "full_sign_agreement": agree == len(pairs)})
    return out


def pmed(rows):
    s = [r for r in rows if r.get("status") == "scored"]
    return (round(med([r["contrast"] for r in s]), 4) if s else None), len(s), s


def main():
    rng = np.random.default_rng(SEED)
    out = {"sim": 38, "addendum": "arm C re-evaluated in its true (GAIN-of-function) "
                                  "direction", "night": 14, "date": "2026-12-26",
           "seed": SEED, "post_hoc": True, "pre_registered": False,
           "defect_recorded": (
               "run_sim38.py pre-registered GSE233194 as a CRISPR KNOCKOUT and gated arm "
               "C on Nlrc5 FALLING. The series is 'Targeted demethylation and ACTIVATION "
               "of NLRC5'. Nlrc5 RISES +1.911 / +3.662 / +2.691 with full sign agreement "
               "and K-38-C0 FAILED in all three arms. That verdict stands in "
               "sim38_verdict.json and is not overwritten. K-38-D1 is direction-blind for "
               "the same reason and its FIRED verdict in these arms means the reverse of "
               "what it was built to mean; it was NOT re-cut."),
           "arms": {}}

    for fn, sub in (("GSE233194_TDM_DESeq2_log2_plus1_normalized_count.csv.gz", "TDM"),
                    ("GSE233194_TDMa_DESeq2_log2_plus1_normalized_count.csv.gz", "TDMa"),
                    ("GSE233194_VIVO_DESeq2_log2_plus1_normalized_count.csv.gz", "VIVO")):
        t = load(fn)
        ctrl = [c for c in t.columns if "scramble" in c.lower()]
        treat = [c for c in t.columns if "nlrc5" in c.lower()]
        print(f"\n{'='*78}\nARM C/{sub} re-read as GAIN of function  (POST-HOC)\n"
              f"  ctrl={ctrl}\n  treat={treat}\n{'='*78}", flush=True)
        arm = {"arm": f"C/{sub}", "ctrl": ctrl, "treat": treat, "post_hoc": True}

        nl = rows_for(t, ctrl, treat, ["Nlrc5"])[0]
        arm["G-38-C0'"] = {
            "row": nl,
            "result": "PASSES — activation verified" if (
                nl.get("status") == "scored" and nl["contrast"] > 0
                and nl["full_sign_agreement"]) else "FAILS"}
        print(f"  G-38-C0' {arm[chr(71)+'-38-C0'+chr(39)]['result']}  Nlrc5 "
              f"{nl.get('ctrl_median')} -> {nl.get('treat_median')} "
              f"(d={nl.get('contrast')}, sign {nl.get('sign_agreement')}/{nl.get('n_pairs')})")

        arm["panels"] = {}
        for label, genes in (("class-I module", MODULE_M), ("housekeeping", HK_M),
                             ("IFN non-class-I", IFN_M)):
            rr = rows_for(t, ctrl, treat, genes)
            m, n, s = pmed(rr)
            arm["panels"][label] = {"genes": rr, "median_contrast": m, "n_scored": n,
                                    "n_full_sign": sum(1 for r in s
                                                       if r["full_sign_agreement"])}
            print(f"  {label:17s} median={m} n={n}/{len(genes)} "
                  f"full-sign={arm['panels'][label]['n_full_sign']}/{n}")
            for r in rr:
                print(f"      {r['gene']:7s} d={r.get('contrast','-')!s:>9s} "
                      f"sign={r.get('sign_agreement','-')}/{r.get('n_pairs','-')} {r['status']}")
        arm["other"] = rows_for(t, ctrl, treat, EXTRA_M)

        mm = arm["panels"]["class-I module"]["median_contrast"]
        hh = arm["panels"]["housekeeping"]["median_contrast"]
        ii = arm["panels"]["IFN non-class-I"]["median_contrast"]

        cm = t[ctrl].median(axis=1)
        keep = cm > FLOOR
        pool = (t[treat].median(axis=1) - cm)[keep].dropna().values
        k = arm["panels"]["class-I module"]["n_scored"]
        if mm is not None and k and len(pool) >= k:
            draws = np.array([med(rng.choice(pool, k, replace=False)) for _ in range(N_NULL)])
            arm["null"] = {"n_draws": N_NULL, "panel_size": k, "n_pool": int(len(pool)),
                           "observed": mm,
                           "percentile_of_observed_in_null":
                               round(float((draws < mm).mean() * 100), 2),
                           "null_median": round(float(np.median(draws)), 4)}
        else:
            arm["null"] = None
        print(f"  null: {arm['null']}")

        if not arm["G-38-C0'"]["result"].startswith("PASSES"):
            arm["G-38-C1'"] = {"result": "NOT EVALUABLE — activation not verified"}
        elif mm is None or hh is None:
            arm["G-38-C1'"] = {"result": "NOT EVALUABLE — a panel has no scored genes"}
        else:
            d = mm - hh
            arm["G-38-C1'"] = {
                "module_median": mm, "housekeeping_median": hh,
                "module_minus_housekeeping": round(d, 4), "bar": BAR,
                "result": "does not fire — the module rises above the bar, i.e. NLRC5 is "
                          "SUFFICIENT to raise the class-I module in this context"
                if d > BAR else "FIRES — the module does not rise in this context"}
        print(f"  G-38-C1' {arm[chr(71)+'-38-C1'+chr(39)]['result']}  "
              f"(module {mm} - hk {hh} = "
              f"{arm[chr(71)+'-38-C1'+chr(39)].get('module_minus_housekeeping')}, bar +{BAR})")

        if mm is None or ii is None:
            arm["G-38-D1'"] = {"result": "NOT EVALUABLE"}
        else:
            arm["G-38-D1'"] = {
                "module": mm, "ifn_non_classI": ii,
                "result": "FIRES — the IFN programme rises as much as the module; the "
                          "module rise may be an interferon bystander effect"
                if ii >= mm else
                ("does not fire, AND IN THE STRONGEST FORM — the IFN programme moves the "
                 "OPPOSITE WAY while the class-I module rises; this cannot be an "
                 "interferon bystander effect" if ii < 0 else
                 "does not fire — the module rises further than the IFN programme")}
        print(f"  G-38-D1' {arm[chr(71)+'-38-D1'+chr(39)]['result']}  "
              f"(module {mm} vs IFN {ii})")

        if sub == "VIVO":
            imm = rows_for(t, ctrl, treat, IMMUNE_M)
            im, _, _ = pmed(imm)
            arm["G-38-E1"] = {
                "immune_markers": imm, "immune_median": im, "module_median": mm,
                "note": "criterion kept VERBATIM from the pre-registration; it is "
                        "one-directional by construction",
                "result": "FIRES — immune content moves further than the module; this arm "
                          "is CONFOUNDED BY COMPOSITION and is excluded from any claim"
                if (im is not None and mm is not None and abs(im) > abs(mm))
                else "does not fire"}
            print(f"  G-38-E1 {arm['G-38-E1']['result']} (immune {im} vs module {mm})")
        out["arms"][sub] = arm

    # ---- the cross-arm summary that is the point of the addendum -----------
    ev = {k: {"Nlrc5": v["G-38-C0'"]["row"].get("contrast"),
              "module": v["panels"]["class-I module"]["median_contrast"],
              "housekeeping": v["panels"]["housekeeping"]["median_contrast"],
              "ifn_non_classI": v["panels"]["IFN non-class-I"]["median_contrast"],
              "module_null_percentile": (v["null"] or {}).get(
                  "percentile_of_observed_in_null"),
              "G-38-C1'": v["G-38-C1'"]["result"][:60],
              "G-38-D1'": v["G-38-D1'"]["result"][:60]}
          for k, v in out["arms"].items()}
    out["summary"] = ev
    out["reading"] = (
        "POST-HOC. Sim 36 (night 13) showed the class-I module FALLS when NLRC5 is "
        "knocked down in an IFN-induced human beta-cell. These three arms show the "
        "module RISES when Nlrc5 is activated in a mouse melanoma. Together that is "
        "necessity and sufficiency in two directions, two species and three cell "
        "contexts — but the sufficiency half is POST-HOC here, the in-vivo arm is "
        "composition-confounded (G-38-E1 fired), and NONE of it is a sarcoma cell.")
    print(f"\nSUMMARY\n{json.dumps(ev, indent=1)}")
    print(f"\n{out['reading']}")

    with open(os.path.join(HERE, "sim38_addendum_verdict.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote sim38_addendum_verdict.json")


if __name__ == "__main__":
    main()
