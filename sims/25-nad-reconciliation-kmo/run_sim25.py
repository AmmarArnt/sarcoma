#!/usr/bin/env python
"""
Sim 25 — The two NAD reconciliations night 7 left untested.

Night 8 (2026-12-24).  Research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.
Disease-level analysis only (SCOPE.md, ADR-0028).

WHY THIS RUN EXISTS
-------------------
Night 7 (Sim 23) produced two things it explicitly did not finish:

  1. `L-NAD-feed` — GDSC pharmacology says round-cell lines are selectively,
     dramatically sensitive to NAMPT inhibition (daporinad 2.14 nM vs 70.8 nM,
     p = 6.6e-6) while DepMap CRISPR says NAMPT dependency is NOT lineage-selective
     (p = 0.295).  The register recorded three candidate reconciliations —
     21-day adaptation, the NAPRT bypass, off-target activity — and tested NONE of
     them.  The cheapest and most dangerous one was never even named: that
     round-cell lines are simply MORE SENSITIVE TO EVERYTHING in GDSC, which would
     make the whole selectivity reading an artefact.  Part A tests that.

  2. `L-NAD-kmo` — KMO at the 99.5th pan-cancer percentile (q = 5.5e-13) in
     round-cell lines, meeting PMID 43161291's kynurenine->AHR->NK-suppression route.
     Night 7 called it "expression only" and asked for a FUNCTIONAL readout plus a
     check that the elevation is round-cell rather than pan-sarcoma.  Part B does
     both, to the limit of what in-silico data can reach, and says where that limit
     is: no kynurenine was measured, no NK co-culture was run, and neither is
     obtainable from public data in this lane.

PRE-REGISTERED KILL CRITERIA — fixed before the run
===================================================
Adequacy is evaluated FIRST in both parts (the Sim 14 branch-order rule).
Each criterion is written as a SINGLE TEST, not as a conjunction of a p-value and an
arbitrary effect-size cut — night 7's K-A2 missed its bar by 0.0024 on a quantity
with p = 0.295, and night 5 made the same class of error on K3-pr-C.

PART A — the pharmacology/CRISPR reconciliation for `L-NAD-feed`
----------------------------------------------------------------
K-25-A0  MERGE ADEQUACY, EVALUATED FIRST.  The GDSC1 round-cell daporinad median
         ln(IC50) must reproduce Sim 23's -6.146 to within 0.01.  FAILS -> Part A
         is NOT TESTABLE.

K-25-A1  THE SELECTIVITY IS A GENERAL-SENSITIVITY ARTEFACT.  For every line, compute
         its general sensitivity as the median across all drugs of that drug's
         z-scored ln(IC50).  Subtract it from the line's daporinad z-score.  Single
         test: Mann-Whitney on the RESIDUALISED daporinad z, round-cell vs the rest.
         FIRES if p > 0.05 — i.e. once each line's own baseline drug sensitivity is
         removed, daporinad is no longer selective and `L-NAD-feed` collapses to
         "these lines are sensitive to drugs in general".

K-25-A2  SELECTIVITY RANK (context, NOT a kill).  Where does daporinad rank among all
         screened compounds by round-cell selectivity, before and after
         residualisation?  Reported, never used to promote.

K-25-B1  THE NAPRT BYPASS DOES NOT BEHAVE AS PUBLISHED.  K-A3 fired on night 7 on
         the strength of NAPRT being intact (59.7th percentile, 0/27 at floor), and
         the inference rested on PMID 20515945's nicotinic-acid rescue.  Single test:
         Spearman of NAPRT expression against daporinad ln(IC50) across ALL lines
         with both.  Expected sign is POSITIVE (more NAPRT -> more resistant).
         FIRES if the correlation is not significantly positive (p > 0.05 one-sided),
         which would mean the bypass that K-A3's reasoning depends on is not visible
         in the very dataset the sensitivity claim comes from.

K-25-B2  NAPRT EXPLAINS THE ROUND-CELL EFFECT.  Is round-cell daporinad sensitivity
         still present after conditioning on NAPRT?  Reported as a partial effect.
         Not a kill: a surviving effect supports the lead, a vanishing one explains it.

PART B — `L-NAD-kmo`: specificity, pathway entry, and function
---------------------------------------------------------------
K-25-C0  MERGE ADEQUACY, EVALUATED FIRST.  KMO round-cell median expression must
         reproduce Sim 23's 4.822 log2(TPM+1) to within 0.01.  FAILS -> Part B is
         NOT TESTABLE.

K-25-C1  THE ELEVATION IS A PAN-SARCOMA ARTEFACT.  Single test: Mann-Whitney of KMO
         expression, round-cell lines vs OTHER (non-round-cell) bone and soft-tissue
         sarcoma lines.  FIRES if p > 0.05 — the elevation would then be a property
         of sarcoma, not of this lineage, and the convergence with PMID 43161291
         would be coincidental.  This is the check night 7 asked for by name.

K-25-D1  THE PATHWAY HAS NO ENTRY STEP.  Tryptophan enters the kynurenine route only
         through IDO1, IDO2 or TDO2.  FIRES if all three sit at the expression floor
         in round-cell lines, in which case these cells cannot generate kynurenine
         themselves and a TUMOUR-INTRINSIC kynurenine->AHR route is unsupported —
         KMO would at most be consuming kynurenine made elsewhere.  **This is the
         criterion most likely to fire and it is written down for that reason.**

K-25-E1  THE AXIS IS NOT FUNCTIONALLY ENGAGED.  Single test: Spearman of KMO against
         an AHR-target score (CYP1A1, CYP1B1, TIPARP, AHRR, NQO1) across all lines
         with expression.  FIRES if p > 0.05.  Control evaluated first: AHR itself
         must be expressed above floor in round-cell lines, else NOT TESTABLE.

K-25-F1  THE ELEVATION IS NOT LOAD-BEARING.  Single test: Mann-Whitney of KMO CRISPR
         gene effect, round-cell vs pan-cancer.  FIRES if p > 0.05.  Control
         evaluated first: KMO must be present in CRISPRGeneEffect with a non-trivial
         pan-cancer spread, else NOT TESTABLE.  This is the nearest thing to a
         functional readout that public data provides; it is NOT kynurenine, NOT an
         AHR reporter and NOT an NK assay, and the write-up says so.

K-25-G   THE TRYPTOPHAN->NAD DE-NOVO LINK (a cross-link between the two leads, and a
         forward observation rather than a kill).  KMO feeds 3-hydroxykynurenine
         toward quinolinate and QPRT converts quinolinate to NaMN — a de-novo NAD
         route independent of both NAMPT salvage and the NAPRT/nicotinic-acid bypass.
         If round-cell lines carry both KMO and QPRT, they have a THIRD route to
         NAD+, which would be a further reason the acute NAMPT-inhibition phenotype
         and the chronic CRISPR phenotype disagree.  Reported as a hypothesis with
         its falsifier, never as a finding.

HONEST PRE-REGISTRATION
-----------------------
I expect K-25-A1 NOT to fire (the night-7 effect is very large) but I consider it
the single most important thing to check, because if it DOES fire the lead collapses.
I expect K-25-D1 to FIRE: IDO1 was already 0.037 detection in Sim 24's tumour cells
and low in Sim 23's lines, and TDO2 is essentially absent from most cancer lines.
If D1 fires, `L-NAD-kmo` becomes a claim about a tumour that CONSUMES kynurenine
rather than one that makes it — a different and weaker claim than the register
currently carries, and the register must be corrected rather than defended.

DATA
----
DepMap Public 24Q4 and GDSC 8.5, reused from the Sim 14 cache (sha256 recomputed in
MANIFEST.md).  Real data only.  No value in this script is simulated.
"""

import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.path.dirname(HERE), "14-ezh2-slfn11-chromatin-axis", "data")
OUT = HERE

ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]
SARCOMA_LINEAGES = ["Soft Tissue", "Bone"]
DAPORINAD = ["Daporinad", "FK866", "APO866"]

AHR_TARGETS = ["CYP1A1", "CYP1B1", "TIPARP", "AHRR", "NQO1"]
KYN_ENTRY = ["IDO1", "IDO2", "TDO2"]
KYN_PATH = ["AFMID", "KYNU", "KMO", "HAAO", "QPRT", "ACMSD", "KYAT1", "KYAT3"]

FLOOR = 1.0  # log2(TPM+1); the convention Sim 23 used for "at floor"

verdict = {"sim": 25, "date": "2026-12-24", "criteria": {}}


def log(m):
    print(m, flush=True)


def need(path):
    if not os.path.exists(path):
        sys.exit(f"FATAL: required input missing: {path}")
    return path


log("=" * 78)
log("Sim 25 — the two NAD reconciliations night 7 left untested")
log("=" * 78)

models = pd.read_csv(need(os.path.join(CACHE, "Model.csv")), low_memory=False)
expr = pd.read_csv(need(os.path.join(CACHE,
                  "OmicsExpressionProteinCodingGenesTPMLogp1.csv")), index_col=0)
expr.columns = [c.split(" (")[0] for c in expr.columns]
log(f"[load] DepMap expression {expr.shape[0]} lines x {expr.shape[1]} genes")

mod = models.set_index("ModelID")
e = expr.join(mod[["OncotreeSubtype", "OncotreeLineage", "StrippedCellLineName"]],
              how="inner")
rc_mask_e = e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
log(f"       round-cell lines with expression: {int(rc_mask_e.sum())}")
if int(rc_mask_e.sum()) == 0:
    sys.exit("FATAL: no round-cell lines matched — subtype labels changed?")

# ===========================================================================
# PART A — the pharmacology / CRISPR reconciliation
# ===========================================================================
log("\n" + "=" * 78)
log("PART A — is the daporinad selectivity a general-sensitivity artefact?")
log("=" * 78)

comp = pd.read_csv(need(os.path.join(CACHE, "screened_compounds_rel_8.5.csv")))
key = models[["ModelID", "SangerModelID", "OncotreeSubtype", "OncotreeLineage",
              "StrippedCellLineName"]].dropna(subset=["SangerModelID"])

partA_rows = []
for arm, fn in [("GDSC1", "GDSC1_fitted_dose_response_27Oct23.xlsx"),
                ("GDSC2", "GDSC2_fitted_dose_response_27Oct23.xlsx")]:
    log(f"\n--- {arm} ---")
    df = pd.read_excel(need(os.path.join(CACHE, fn)))
    df.columns = [str(c).strip() for c in df.columns]
    df = df.merge(key, left_on="SANGER_MODEL_ID", right_on="SangerModelID",
                  how="left")
    dap = df[df["DRUG_NAME"].astype(str).str.strip().isin(DAPORINAD)]
    if dap.empty:
        log(f"  daporinad ABSENT from {arm} — skipping this arm")
        continue

    # ---- K-25-A0 merge adequacy, FIRST -----------------------------------
    rc = dap[dap["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
    rc_med = float(rc["LN_IC50"].median())
    log(f"  round-cell n = {len(rc)}, median ln(IC50) = {rc_med:.3f}")
    if arm == "GDSC1":
        A0_PASS = abs(rc_med - (-6.146)) < 0.01
        log(f"  K-25-A0 merge adequacy (expect -6.146): "
            f"{'PASSES' if A0_PASS else 'FAILS'}")
        verdict["criteria"]["K-25-A0"] = {
            "name": "merge adequacy vs Sim 23, evaluated first",
            "gdsc1_roundcell_median_lnIC50": rc_med, "sim23_value": -6.146,
            "result": "PASSES" if A0_PASS else "FAILS"}
        if not A0_PASS:
            log("  -> Part A NOT TESTABLE. Stopping Part A per branch order.")
            for k in ["K-25-A1", "K-25-A2", "K-25-B1", "K-25-B2"]:
                verdict["criteria"][k] = {"result": "NOT TESTABLE (K-25-A0 failed)"}
            break

    # ---- per-drug z-scores, then per-line general sensitivity -------------
    sub = df.dropna(subset=["LN_IC50", "SangerModelID"])
    z = sub.groupby("DRUG_NAME")["LN_IC50"].transform(
        lambda x: (x - x.mean()) / x.std(ddof=0) if x.std(ddof=0) > 0 else np.nan)
    sub = sub.assign(z=z).dropna(subset=["z"])
    gen = sub.groupby("SangerModelID")["z"].median().rename("general_sens")
    n_drugs = sub.groupby("SangerModelID")["DRUG_NAME"].nunique().rename("n_drugs")
    log(f"  general-sensitivity baseline from {sub['DRUG_NAME'].nunique()} drugs "
        f"x {sub['SangerModelID'].nunique()} lines "
        f"(median {int(n_drugs.median())} drugs per line)")

    dz = sub[sub["DRUG_NAME"].astype(str).str.strip().isin(DAPORINAD)].copy()
    dz = dz.merge(gen, left_on="SangerModelID", right_index=True)
    dz = dz.merge(n_drugs, left_on="SangerModelID", right_index=True)
    dz["z_resid"] = dz["z"] - dz["general_sens"]
    dz["is_round_cell"] = dz["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)

    rcz = dz[dz["is_round_cell"]]
    panz = dz[~dz["is_round_cell"]]
    u_raw, p_raw = stats.mannwhitneyu(rcz["z"], panz["z"], alternative="less")
    u_res, p_res = stats.mannwhitneyu(rcz["z_resid"], panz["z_resid"],
                                      alternative="less")
    log(f"  RAW       daporinad z: round-cell {rcz['z'].median():+.3f} vs "
        f"pan {panz['z'].median():+.3f}   p = {p_raw:.3g}")
    log(f"  RESIDUAL  (minus each line's own general sensitivity): "
        f"round-cell {rcz['z_resid'].median():+.3f} vs "
        f"pan {panz['z_resid'].median():+.3f}   p = {p_res:.3g}")
    log(f"  general sensitivity itself: round-cell "
        f"{rcz['general_sens'].median():+.3f} vs pan "
        f"{panz['general_sens'].median():+.3f}")

    # ---- K-25-A2 selectivity rank among all compounds --------------------
    sel = []
    for drug, g in sub.groupby("DRUG_NAME"):
        g2 = g.assign(rc=g["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES))
        if g2["rc"].sum() < 5 or (~g2["rc"]).sum() < 50:
            continue
        g2 = g2.merge(gen, left_on="SangerModelID", right_index=True)
        g2["z_resid"] = g2["z"] - g2["general_sens"]
        sel.append({"drug": drug,
                    "n_rc": int(g2["rc"].sum()),
                    "delta_raw": float(g2.loc[g2["rc"], "z"].median()
                                       - g2.loc[~g2["rc"], "z"].median()),
                    "delta_resid": float(g2.loc[g2["rc"], "z_resid"].median()
                                         - g2.loc[~g2["rc"], "z_resid"].median())})
    seldf = pd.DataFrame(sel).sort_values("delta_resid")
    seldf.to_csv(os.path.join(OUT, f"partA_{arm}_selectivity_ranks.csv"), index=False)
    dap_name = rcz["DRUG_NAME"].iloc[0]
    rank_raw = int(seldf.sort_values("delta_raw")
                   .reset_index(drop=True).query("drug == @dap_name").index[0]) + 1
    rank_res = int(seldf.reset_index(drop=True)
                   .query("drug == @dap_name").index[0]) + 1
    log(f"  K-25-A2 rank of {dap_name} among {len(seldf)} eligible compounds: "
        f"raw {rank_raw}/{len(seldf)}, residualised {rank_res}/{len(seldf)} "
        f"(1 = most round-cell-selective)")
    log("  top 8 residualised-selective compounds in this arm:")
    for _, r in seldf.head(8).iterrows():
        log(f"      {r['drug'][:34]:34s} delta_resid {r['delta_resid']:+.3f} "
            f"(raw {r['delta_raw']:+.3f}, n_rc {int(r['n_rc'])})")

    partA_rows.append({
        "arm": arm, "n_round_cell": len(rcz), "n_pan": len(panz),
        "median_z_rc": float(rcz["z"].median()),
        "median_z_pan": float(panz["z"].median()), "p_raw": float(p_raw),
        "median_zresid_rc": float(rcz["z_resid"].median()),
        "median_zresid_pan": float(panz["z_resid"].median()),
        "p_residual": float(p_res),
        "general_sens_rc": float(rcz["general_sens"].median()),
        "general_sens_pan": float(panz["general_sens"].median()),
        "rank_raw": rank_raw, "rank_residual": rank_res,
        "n_compounds_ranked": int(len(seldf)),
        "drug_name": dap_name})

    # ---- K-25-B1 / B2 : the NAPRT bypass ---------------------------------
    if arm == "GDSC2" or len(partA_rows) == 1:
        ex = e.reset_index().rename(columns={"index": "ModelID"})
        ex = ex[["ModelID", "NAPRT", "NAMPT", "KMO", "QPRT",
                 "OncotreeSubtype"]].merge(
            key[["ModelID", "SangerModelID"]], on="ModelID", how="inner")
        mg = dz.merge(ex, on="SangerModelID", how="inner", suffixes=("", "_x"))
        if len(mg) >= 20:
            rho, pv = stats.spearmanr(mg["NAPRT"], mg["LN_IC50"])
            p_one = pv / 2 if rho > 0 else 1 - pv / 2
            log(f"\n  K-25-B1 NAPRT vs daporinad ln(IC50), n = {len(mg)}: "
                f"Spearman rho = {rho:+.3f}, one-sided p = {p_one:.3g} "
                f"(expected sign: POSITIVE)")
            B1_FIRES = bool(not (p_one < 0.05 and rho > 0))
            log(f"          -> {'FIRES' if B1_FIRES else 'does not fire'}")
            # B2: round-cell effect conditional on NAPRT
            mg["rc"] = mg["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
            lo = mg[mg["NAPRT"] <= mg["NAPRT"].median()]
            hi = mg[mg["NAPRT"] > mg["NAPRT"].median()]
            strat = []
            for lab, g in [("NAPRT-low", lo), ("NAPRT-high", hi)]:
                if g["rc"].sum() >= 3 and (~g["rc"]).sum() >= 20:
                    _, pp = stats.mannwhitneyu(g.loc[g["rc"], "LN_IC50"],
                                               g.loc[~g["rc"], "LN_IC50"],
                                               alternative="less")
                    strat.append({"stratum": lab, "n_rc": int(g["rc"].sum()),
                                  "median_rc": float(g.loc[g["rc"], "LN_IC50"].median()),
                                  "median_pan": float(g.loc[~g["rc"], "LN_IC50"].median()),
                                  "p": float(pp)})
            for s in strat:
                log(f"  K-25-B2 {s['stratum']:11s} n_rc {s['n_rc']:3d}  "
                    f"rc {s['median_rc']:+.3f} vs pan {s['median_pan']:+.3f}  "
                    f"p = {s['p']:.3g}")
            naprt_rc = float(mg.loc[mg["rc"], "NAPRT"].median())
            naprt_pan = float(mg.loc[~mg["rc"], "NAPRT"].median())
            log(f"  NAPRT expression: round-cell {naprt_rc:.3f} vs "
                f"pan {naprt_pan:.3f} log2(TPM+1)")
            verdict["criteria"]["K-25-B1"] = {
                "name": "NAPRT bypass does not behave as published",
                "arm": arm, "n": int(len(mg)), "spearman_rho": float(rho),
                "p_one_sided": float(p_one),
                "result": "FIRES" if B1_FIRES else "does not fire"}
            verdict["criteria"]["K-25-B2"] = {
                "name": "NAPRT explains the round-cell effect",
                "strata": strat, "naprt_roundcell": naprt_rc,
                "naprt_pan": naprt_pan,
                "result": "reported, not a kill"}
        else:
            log("\n  K-25-B1/B2 NOT TESTABLE — too few lines with both readouts")
            verdict["criteria"]["K-25-B1"] = {"result": "NOT TESTABLE"}

if partA_rows:
    pa = pd.DataFrame(partA_rows)
    pa.to_csv(os.path.join(OUT, "partA_general_sensitivity.csv"), index=False)
    fires = [r for r in partA_rows if not (r["p_residual"] < 0.05)]
    A1_FIRES = len(fires) == len(partA_rows)
    log(f"\n  >>> K-25-A1 (selectivity is a general-sensitivity artefact): "
        f"{'FIRES' if A1_FIRES else 'does not fire'} "
        f"— survives residualisation in "
        f"{len(partA_rows) - len(fires)}/{len(partA_rows)} arms")
    verdict["criteria"]["K-25-A1"] = {
        "name": "daporinad selectivity is a general-sensitivity artefact",
        "arms": partA_rows,
        "result": "FIRES" if A1_FIRES else "does not fire"}
    verdict["criteria"]["K-25-A2"] = {
        "name": "selectivity rank among all compounds (context only)",
        "arms": [{k: r[k] for k in ("arm", "drug_name", "rank_raw",
                                    "rank_residual", "n_compounds_ranked")}
                 for r in partA_rows]}

# ===========================================================================
# PART B — L-NAD-kmo: specificity, pathway entry, function
# ===========================================================================
log("\n" + "=" * 78)
log("PART B — L-NAD-kmo: is the KMO elevation specific, entered, engaged, needed?")
log("=" * 78)

# ---- K-25-C0 merge adequacy, FIRST --------------------------------------
kmo_rc_med = float(e.loc[rc_mask_e, "KMO"].median())
C0_PASS = abs(kmo_rc_med - 4.822) < 0.01
log(f"  KMO round-cell median = {kmo_rc_med:.3f} log2(TPM+1) "
    f"(Sim 23: 4.822) -> {'PASSES' if C0_PASS else 'FAILS'}")
verdict["criteria"]["K-25-C0"] = {
    "name": "merge adequacy vs Sim 23, evaluated first",
    "kmo_roundcell_median": kmo_rc_med, "sim23_value": 4.822,
    "result": "PASSES" if C0_PASS else "FAILS"}

if not C0_PASS:
    log("  -> Part B NOT TESTABLE. Stopping per branch order.")
    for k in ["K-25-C1", "K-25-D1", "K-25-E1", "K-25-F1", "K-25-G"]:
        verdict["criteria"][k] = {"result": "NOT TESTABLE (K-25-C0 failed)"}
else:
    # ---- K-25-C1 round-cell vs OTHER sarcoma ----------------------------
    other_sarc = e[(e["OncotreeLineage"].isin(SARCOMA_LINEAGES)) & (~rc_mask_e)]
    rc_e = e[rc_mask_e]
    pan_e = e[~e["OncotreeLineage"].isin(SARCOMA_LINEAGES)]
    log(f"\n  cohorts: round-cell {len(rc_e)} | other bone/soft-tissue sarcoma "
        f"{len(other_sarc)} | non-sarcoma {len(pan_e)}")
    u, p_sarc = stats.mannwhitneyu(rc_e["KMO"], other_sarc["KMO"],
                                   alternative="greater")
    _, p_pan = stats.mannwhitneyu(rc_e["KMO"], pan_e["KMO"], alternative="greater")
    log(f"  KMO medians: round-cell {rc_e['KMO'].median():.3f} | "
        f"other sarcoma {other_sarc['KMO'].median():.3f} | "
        f"non-sarcoma {pan_e['KMO'].median():.3f}")
    log(f"  K-25-C1 round-cell vs OTHER SARCOMA: p = {p_sarc:.3g}")
    log(f"          (for reference, round-cell vs non-sarcoma: p = {p_pan:.3g})")
    C1_FIRES = bool(not (p_sarc < 0.05))
    log(f"          -> {'FIRES' if C1_FIRES else 'does not fire'}")
    # how many other-sarcoma lines are above the round-cell median?
    above = int((other_sarc["KMO"] > rc_e["KMO"].median()).sum())
    log(f"          other-sarcoma lines above the round-cell median: "
        f"{above}/{len(other_sarc)}")
    verdict["criteria"]["K-25-C1"] = {
        "name": "KMO elevation is a pan-sarcoma artefact",
        "median_roundcell": float(rc_e["KMO"].median()),
        "median_other_sarcoma": float(other_sarc["KMO"].median()),
        "median_non_sarcoma": float(pan_e["KMO"].median()),
        "n_roundcell": int(len(rc_e)), "n_other_sarcoma": int(len(other_sarc)),
        "p_vs_other_sarcoma": float(p_sarc), "p_vs_non_sarcoma": float(p_pan),
        "other_sarcoma_above_roundcell_median": f"{above}/{len(other_sarc)}",
        "result": "FIRES" if C1_FIRES else "does not fire"}

    # ---- K-25-D1 pathway entry -----------------------------------------
    log("\n  kynurenine pathway, round-cell vs other sarcoma vs non-sarcoma "
        "(median log2(TPM+1)):")
    path_rows = []
    for g in KYN_ENTRY + KYN_PATH + ["AHR"]:
        if g not in e.columns:
            path_rows.append({"gene": g, "status": "ABSENT FROM MATRIX"})
            log(f"    {g:8s} ABSENT FROM MATRIX")
            continue
        m_rc = float(rc_e[g].median())
        m_os = float(other_sarc[g].median())
        m_pan = float(pan_e[g].median())
        at_floor = int((rc_e[g] < FLOOR).sum())
        path_rows.append({"gene": g, "status": "present", "median_roundcell": m_rc,
                          "median_other_sarcoma": m_os, "median_non_sarcoma": m_pan,
                          "roundcell_lines_below_floor": at_floor,
                          "n_roundcell": int(len(rc_e))})
        log(f"    {g:8s} rc {m_rc:6.3f} | other-sarc {m_os:6.3f} | "
            f"non-sarc {m_pan:6.3f} | {at_floor}/{len(rc_e)} rc lines < {FLOOR}")
    pd.DataFrame(path_rows).to_csv(
        os.path.join(OUT, "partB_kynurenine_pathway.csv"), index=False)

    entry_present = []
    for g in KYN_ENTRY:
        if g in e.columns and float(rc_e[g].median()) >= FLOOR:
            entry_present.append(g)
    D1_FIRES = len(entry_present) == 0
    log(f"\n  K-25-D1 pathway entry (IDO1/IDO2/TDO2 all at floor): "
        f"{'FIRES' if D1_FIRES else 'does not fire'} "
        f"— above floor: {entry_present if entry_present else 'NONE'}")
    verdict["criteria"]["K-25-D1"] = {
        "name": "the kynurenine pathway has no entry step in these cells",
        "entry_genes_above_floor": entry_present, "floor": FLOOR,
        "result": "FIRES" if D1_FIRES else "does not fire"}

    # ---- K-25-E1 AHR engagement ----------------------------------------
    ahr_rc = float(rc_e["AHR"].median()) if "AHR" in e.columns else np.nan
    E_control = bool(ahr_rc >= FLOOR)
    log(f"\n  control: AHR round-cell median {ahr_rc:.3f} -> "
        f"{'PASS' if E_control else 'FAIL'}")
    tg = [g for g in AHR_TARGETS if g in e.columns]
    if not E_control or len(tg) < 3:
        log("  K-25-E1 NOT TESTABLE")
        verdict["criteria"]["K-25-E1"] = {"result": "NOT TESTABLE",
                                          "ahr_median_roundcell": ahr_rc,
                                          "targets_available": tg}
    else:
        score = e[tg].mean(axis=1)
        rho, pv = stats.spearmanr(e["KMO"], score)
        log(f"  AHR-target score ({'+'.join(tg)}) vs KMO across {len(e)} lines: "
            f"Spearman rho = {rho:+.3f}, p = {pv:.3g}")
        log(f"  AHR-target score: round-cell {score[rc_mask_e].median():.3f} vs "
            f"other-sarcoma {score[e.index.isin(other_sarc.index)].median():.3f} vs "
            f"non-sarcoma {score[e.index.isin(pan_e.index)].median():.3f}")
        # within round-cell only, which is the claim that matters
        rho_rc, pv_rc = stats.spearmanr(e.loc[rc_mask_e, "KMO"], score[rc_mask_e])
        log(f"  within round-cell lines only (n = {int(rc_mask_e.sum())}): "
            f"rho = {rho_rc:+.3f}, p = {pv_rc:.3g}")
        E1_FIRES = bool(not (pv < 0.05))
        log(f"  K-25-E1 -> {'FIRES' if E1_FIRES else 'does not fire'}")
        verdict["criteria"]["K-25-E1"] = {
            "name": "the kynurenine-AHR axis is not functionally engaged",
            "targets": tg, "spearman_rho_all_lines": float(rho),
            "p_all_lines": float(pv),
            "spearman_rho_roundcell_only": float(rho_rc),
            "p_roundcell_only": float(pv_rc),
            "ahr_target_score_roundcell": float(score[rc_mask_e].median()),
            "ahr_target_score_other_sarcoma":
                float(score[e.index.isin(other_sarc.index)].median()),
            "ahr_target_score_non_sarcoma":
                float(score[e.index.isin(pan_e.index)].median()),
            "result": "FIRES" if E1_FIRES else "does not fire"}

    # ---- K-25-F1 dependency --------------------------------------------
    ge = pd.read_csv(need(os.path.join(CACHE, "CRISPRGeneEffect.csv")), index_col=0)
    ge.columns = [c.split(" (")[0] for c in ge.columns]
    g = ge.join(mod[["OncotreeSubtype", "OncotreeLineage"]], how="inner")
    rc_g = g["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
    log(f"\n  CRISPR: {g.shape[0]} lines, round-cell {int(rc_g.sum())}")
    dep_rows = []
    for gene in ["KMO", "QPRT", "IDO1", "TDO2", "AHR", "KYNU", "HAAO", "NAMPT",
                 "NAPRT", "NADSYN1"]:
        if gene not in g.columns:
            dep_rows.append({"gene": gene, "status": "ABSENT FROM CRISPR MATRIX"})
            continue
        vals = g[gene].dropna()
        rcv = g.loc[rc_g, gene].dropna()
        if len(rcv) < 5:
            dep_rows.append({"gene": gene, "status": "too few round-cell lines"})
            continue
        _, pp = stats.mannwhitneyu(rcv, g.loc[~rc_g, gene].dropna(),
                                   alternative="less")
        dep_rows.append({"gene": gene, "status": "present",
                         "pan_mean": float(vals.mean()), "pan_sd": float(vals.std()),
                         "roundcell_mean": float(rcv.mean()),
                         "roundcell_median": float(rcv.median()),
                         "n_roundcell": int(len(rcv)),
                         "rc_below_minus_0.5": int((rcv < -0.5).sum()),
                         "p_rc_more_dependent": float(pp)})
    dep = pd.DataFrame(dep_rows)
    dep.to_csv(os.path.join(OUT, "partB_dependency.csv"), index=False)
    log("\n" + dep.to_string(index=False))

    kmo_row = dep[dep["gene"] == "KMO"]
    if kmo_row.empty or kmo_row.iloc[0].get("status") != "present":
        log("\n  K-25-F1 NOT TESTABLE — KMO absent from the CRISPR matrix")
        verdict["criteria"]["K-25-F1"] = {"result": "NOT TESTABLE"}
    else:
        r = kmo_row.iloc[0]
        F_control = bool(abs(r["pan_sd"]) > 0.05)
        log(f"\n  control: KMO pan-cancer spread sd = {r['pan_sd']:.4f} -> "
            f"{'PASS' if F_control else 'FAIL'}")
        if not F_control:
            verdict["criteria"]["K-25-F1"] = {"result": "NOT TESTABLE",
                                             "reason": "no pan-cancer spread"}
        else:
            F1_FIRES = bool(not (r["p_rc_more_dependent"] < 0.05))
            log(f"  KMO gene effect: round-cell mean {r['roundcell_mean']:+.4f} vs "
                f"pan-cancer {r['pan_mean']:+.4f}, p = "
                f"{r['p_rc_more_dependent']:.3g}; "
                f"{int(r['rc_below_minus_0.5'])}/{int(r['n_roundcell'])} "
                f"round-cell lines below -0.5")
            log(f"  K-25-F1 -> {'FIRES' if F1_FIRES else 'does not fire'}")
            verdict["criteria"]["K-25-F1"] = {
                "name": "the KMO elevation is not load-bearing",
                **{k: (float(v) if isinstance(v, (int, float, np.floating)) else v)
                   for k, v in r.items() if k != "status"},
                "result": "FIRES" if F1_FIRES else "does not fire"}

    # ---- K-25-G the tryptophan->NAD de-novo cross-link ------------------
    log("\n  K-25-G — the tryptophan->NAD de-novo route (forward observation):")
    for gene in ["KMO", "HAAO", "QPRT", "KYNU", "ACMSD"]:
        if gene in e.columns:
            log(f"    {gene:7s} round-cell median {float(rc_e[gene].median()):6.3f}, "
                f"{int((rc_e[gene] < FLOOR).sum())}/{len(rc_e)} lines below floor")
    route_genes = [x for x in ["KMO", "HAAO", "QPRT"] if x in e.columns]
    route_ok = all(float(rc_e[x].median()) >= FLOOR for x in route_genes)
    log(f"    de-novo route (KMO -> HAAO -> QPRT) above floor in the round-cell "
        f"median: {route_ok}")
    log("    NOTE: expression is not flux. No quinolinate, no NAD+ and no isotope "
        "tracing was measured. This is a hypothesis with a falsifier, not a result.")
    verdict["criteria"]["K-25-G"] = {
        "name": "tryptophan->NAD de-novo route as a third bypass",
        "route_genes": route_genes, "route_above_floor_at_median": bool(route_ok),
        "falsifier": "tracer or metabolomic data showing no quinolinate flux to "
                     "NAD+ in round-cell lines, or QPRT knockout having no effect "
                     "on NAD+ under NAMPT blockade",
        "result": "forward observation, not a finding"}

with open(os.path.join(OUT, "sim25_verdict.json"), "w") as fh:
    json.dump(verdict, fh, indent=2, default=str)
log("\n[done] verdict written to sim25_verdict.json")
