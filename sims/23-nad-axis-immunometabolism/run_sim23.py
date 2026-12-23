#!/usr/bin/env python
"""
Sim 23 - The NAD+ axis in small round-cell sarcoma: does precursor supply feed the
tumour, feed the immune compartment, or neither?

Night 7 of the nightly research lane (2026-12-23). Owner-originated lead, asked
2026-12-22: "check the effect of NAD+ supplements."

=======================================================================================
SCOPE NOTE - READ FIRST (SCOPE.md, ADR-0028)
=======================================================================================
`SCOPE.md` is normative and forbids assessing any individual's concurrent regimen,
framing a compound as "helping / neutral / harmful" FOR A PERSON, or producing
anything a reader could execute. The owner's question is therefore taken at the
DISEASE level and only at the disease level:

  NOT asked here: "should anyone take nicotinamide riboside / nicotinamide
                   mononucleotide / niacinamide?"
  Asked here:     "in this disease phenotype, is NAD+ biosynthesis a tumour-cell
                   dependency, is the CD38-NAD+ axis operating in its
                   microenvironment, and does NAD+ status add or remove
                   discrimination in the L-W1 surveillance frame?"

The answer this file produces is a mechanism map with evidence tiers, not advice.
"This feeds the tumour" and "no effect" are both acceptable and useful outputs; the
lead is NOT to be forced toward promise.

=======================================================================================
PRE-REGISTERED KILL CRITERIA - fixed before first execution, per the standing mandate
=======================================================================================
Lead rows opened in `simulation-output/leads-register.md` for this night:

  L-NAD-feed    NAD+ precursor supply is relevant to the tumour because NAD+
                biosynthesis (salvage) is a dependency / selective vulnerability in
                the round-cell family.
  L-NAD-cd38    The CD38-NAD+ axis operates tumour-intrinsically in this phenotype,
                so precursor supply would be consumed toward ADPR/adenosine and
                against the immune compartment.
  L-NAD-timeout NAD+ decline in slow-cycling cells adds discrimination to the L-W1
                "silence alone is not safe" frame - i.e. an NAD/quiescence term
                could separate a silent tumour cell from a silent normal cell.

PART A - NAD+ biosynthesis dependency (DepMap 24Q4 CRISPR Chronos gene effect).
  K-A1  ADEQUACY / POSITIVE CONTROL, EVALUATED FIRST (the Sim 14 branch-order lesson:
        assay adequacy outranks significance, always). NAMPT must be a real dependency
        somewhere in DepMap - pan-cancer mean gene effect < -0.30. If it is not, the
        gene mapping or the matrix is wrong and PART A IS NOT TESTABLE. Report as a
        tooling failure, never as a negative.
  K-A2  LINEAGE-SPECIFICITY KILL. `L-NAD-feed` dies AS A LINEAGE CLAIM if round-cell
        NAMPT/salvage dependency is indistinguishable from pan-cancer (Mann-Whitney
        p > 0.05 AND |median difference| < 0.10). Note carefully: this does NOT kill
        the general claim. If NAMPT is a pan-cancer dependency that round-cell lines
        share, "the tumour needs NAD+" is TRUE and UNREMARKABLE, and that is itself
        the answer to the owner's question.
  K-A3  PREISS-HANDLER ESCAPE. If round-cell lines are NAPRT-HIGH (median above the
        pan-cancer median), they can bypass NAMPT via nicotinic acid, which weakens
        both the NAMPT-inhibitor rationale and any claim that salvage-substrate supply
        is rate-limiting for them.

PART B - pharmacological probe (GDSC1+GDSC2, daporinad / FK866 / APO866, NAMPT inhibitor).
  K-B0  ASSAY ADEQUACY GATE, EVALUATED FIRST. Daporinad must reach IC50 within the
        screened concentration range in >= 50% of lines, and its ln(IC50) spread must
        not sit in the bottom decile of all screened drugs. If not, PART B IS NOT
        TESTABLE and is reported as a data gap - the Sim 14 cyclophosphamide lesson
        (a prodrug inert in a plate still returned q = 1.7e-4).
  K-B1  If the adequacy gate passes and round-cell lines are NOT more sensitive to
        daporinad than the pan-cancer distribution, the "NAD-addiction" reading of
        Part A gets no pharmacological support.

PART C - the CD38 axis, tumour-intrinsic vs microenvironmental.
  K-C0  CONTROL. In the two primary-tumour cohorts, the immune positive control
        (PTPRC/CD45, CD3E) must be detectable above the array floor. If an immune
        compartment is invisible in the data, the TME question cannot be asked there
        and Part C's tumour-tissue half is NOT TESTABLE.
  K-C1  If CD38 sits at expression floor in round-cell tumour LINES *and* is not
        elevated in the primary tumours, the tumour-intrinsic CD38 -> ADPR ->
        adenosine route is not operating in this phenotype and that half of
        `L-NAD-cd38` is KILLED. The NAD+-consumption question then belongs entirely
        to the infiltrating immune compartment, which is a different claim.

PART D - the L-W1 interaction (CZI CELLxGENE Census, release pinned 2025-11-08).
  K-D0  METHOD CONTROL. The NAD-pathway score must separate compartments in a
        direction the literature already fixes: immune / proliferative cell types
        NAMPT-higher than post-mitotic neural types. No separation => Part D is NOT
        TESTABLE.
  K-D1  THE REAL TEST. `L-NAD-timeout` dies if NAD-pathway expression does not
        separate the silence-flagged normal cell types from the unflagged ones, i.e.
        if an NAD/quiescence term adds no discrimination to the AND-gate.
  PRE-REGISTERED DIRECTION, STATED IN ADVANCE: I expect K-D1 to FIRE, and I expect
        the failure to be WORSE than neutral - NAD-pathway expression should be LOWER
        in exactly the neural/post-mitotic types the silence rule already over-flags
        (Sim 22: neural types 3.72x over-represented among the flagged). If so, an
        NAD-keyed surveillance term COMPOUNDS the specificity problem rather than
        fixing it. Recording the direction before the run is the point; if it comes
        out the other way that is a stronger result than a confirmation.

=======================================================================================
DATA - real only, cached under this sim's data/ or reused from an earlier sim's cache
=======================================================================================
  DepMap 24Q4 Public  CRISPRGeneEffect.csv, OmicsExpressionProteinCodingGenesTPMLogp1.csv,
                      Model.csv                       (cached by Sim 14, sha256 in its MANIFEST)
  GDSC release 8.5    GDSC1/GDSC2 fitted dose response, screened_compounds_rel_8.5.csv
                                                      (cached by Sim 14)
  GSE60740            14 CIC-DUX4 vs 7 EWSR1-NFATc2 primary tumours  (cached by Sim 19)
  GSE34800            10 BCOR-CCNB3 vs 4 EWS-FLI1 primary tumours    (cached by Sim 19)
  CZI CELLxGENE Census release 2025-11-08, pinned (ADR-0027) - remote TileDB-SOMA
                      range access; no whole file downloaded, so no sha256 exists.
                      Served-object fingerprint recorded in MANIFEST.md instead.

Run:  .venv/bin/python sims/23-nad-axis-immunometabolism/run_sim23.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
OUT = HERE
SIM14 = HERE.parent / "14-ezh2-slfn11-chromatin-axis" / "data"
SIM19 = HERE.parent / "19-bcor-ccnb3-shh-premise" / "data"
DATA.mkdir(exist_ok=True)

ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]

# NAD+ biosynthesis, consumption and sensing. Grouped so the write-up can speak about
# routes rather than gene lists.
NAD_SALVAGE = ["NAMPT", "NMNAT1", "NMNAT2", "NMNAT3", "NADK", "NADK2"]
NAD_PRECURSOR_KINASES = ["NMRK1", "NMRK2"]          # NR -> NMN (the NR/NMN entry point)
NAD_DENOVO = ["IDO1", "IDO2", "TDO2", "KMO", "KYNU", "HAADH", "QPRT", "NADSYN1"]
NAD_PREISS_HANDLER = ["NAPRT", "NADSYN1"]
NAD_CONSUMERS = ["CD38", "BST1", "PARP1", "PARP2", "SARM1"]
SIRTUINS = ["SIRT1", "SIRT2", "SIRT3", "SIRT4", "SIRT5", "SIRT6", "SIRT7"]
ADENOSINE_AXIS = ["CD38", "ENPP1", "NT5E", "ADORA2A", "ADORA2B", "ENTPD1"]
IMMUNE_CONTROL = ["PTPRC", "CD3E", "CD8A", "NCAM1", "KLRD1"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A", "TBP"]

NAD_ALL = sorted(set(NAD_SALVAGE + NAD_PRECURSOR_KINASES + NAD_DENOVO
                     + NAD_PREISS_HANDLER + NAD_CONSUMERS + SIRTUINS + ADENOSINE_AXIS))

VERDICT: dict = {"sim": 23, "date": "2026-12-23", "parts": {}}


def log(msg: str = "") -> None:
    print(msg, flush=True)


def _strip(cols) -> dict:
    """DepMap column headers are 'SYMBOL (ENTREZ)'. Map symbol -> column."""
    out = {}
    for c in cols:
        sym = c.split(" (")[0].strip()
        out.setdefault(sym, c)
    return out


def _bh(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    n = len(p)
    if n == 0:
        return p
    order = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for rank, i in enumerate(order[::-1]):
        k = n - rank
        prev = min(prev, p[i] * n / k)
        q[i] = prev
    return q


# --------------------------------------------------------------------------------------
# Part A - is NAD+ biosynthesis a dependency, and is it lineage-selective?
# --------------------------------------------------------------------------------------
def part_a() -> dict:
    log("\n=== PART A - NAD+ biosynthesis dependency (DepMap 24Q4 Chronos) ===")
    ge_p = SIM14 / "CRISPRGeneEffect.csv"
    ex_p = SIM14 / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
    mo_p = SIM14 / "Model.csv"
    for p in (ge_p, ex_p, mo_p):
        if not p.exists():
            log(f"  MISSING {p} - reported as a failure, not worked around")
            return {"status": "NOT RUN", "reason": f"missing {p.name}"}

    models = pd.read_csv(mo_p).set_index("ModelID")
    ge = pd.read_csv(ge_p, index_col=0)
    sym2col = _strip(ge.columns)
    log(f"  gene-effect matrix: {ge.shape[0]} lines x {ge.shape[1]} genes")

    g = ge.join(models[["OncotreeSubtype", "StrippedCellLineName"]], how="inner")
    rc_mask = g["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
    n_rc = int(rc_mask.sum())
    log(f"  round-cell lines with CRISPR data: {n_rc} "
        f"({', '.join(sorted(g.loc[rc_mask, 'StrippedCellLineName'].astype(str)))})")

    # ---- K-A1: adequacy / positive control, FIRST -------------------------------------
    nampt_col = sym2col.get("NAMPT")
    if nampt_col is None:
        return {"status": "NOT TESTABLE", "K_A1": "NAMPT absent from the matrix",
                "verdict": "PART A NOT TESTABLE - gene mapping failure, not a negative"}
    pan_nampt = float(g[nampt_col].mean())
    k_a1_pass = pan_nampt < -0.30
    log(f"  >>> K-A1 adequacy: NAMPT pan-cancer mean gene effect = {pan_nampt:+.4f} "
        f"(bar: < -0.30) -> {'PASS' if k_a1_pass else 'FAIL'}")
    if not k_a1_pass:
        return {"status": "NOT TESTABLE", "nampt_pan_mean": pan_nampt,
                "K_A1": "FAILED - NAMPT is not a dependency anywhere; matrix or mapping wrong",
                "verdict": "PART A NOT TESTABLE"}

    rows = []
    for sym in NAD_ALL + HOUSEKEEPING:
        col = sym2col.get(sym)
        if col is None:
            rows.append({"gene": sym, "in_matrix": False})
            continue
        rc = g.loc[rc_mask, col].dropna()
        pan = g.loc[~rc_mask, col].dropna()
        if len(rc) < 5:
            rows.append({"gene": sym, "in_matrix": True, "n_roundcell": int(len(rc))})
            continue
        u, p = stats.mannwhitneyu(rc, pan, alternative="two-sided")
        rows.append({
            "gene": sym, "in_matrix": True,
            "n_roundcell": int(len(rc)), "n_pan": int(len(pan)),
            "roundcell_mean": float(rc.mean()), "roundcell_median": float(rc.median()),
            "pan_mean": float(pan.mean()), "pan_median": float(pan.median()),
            "delta_median": float(rc.median() - pan.median()),
            "p": float(p),
            "n_rc_dependent_lt_minus05": int((rc < -0.5).sum()),
            "frac_rc_dependent_lt_minus05": float((rc < -0.5).mean()),
        })
    tab = pd.DataFrame(rows)
    scored = tab[tab.get("p").notna()] if "p" in tab else pd.DataFrame()
    if not scored.empty:
        tab.loc[scored.index, "q"] = _bh(scored["p"].values)
    tab.to_csv(OUT / "partA_nad_dependency.csv", index=False)

    show = tab[tab["in_matrix"] & tab.get("p").notna()].sort_values("roundcell_mean")
    log("\n  gene effect (negative = dependency). round-cell vs the rest of DepMap:")
    log(show[["gene", "n_roundcell", "roundcell_mean", "pan_mean", "delta_median",
              "p", "q", "frac_rc_dependent_lt_minus05"]].to_string(index=False))

    # ---- K-A2: lineage-specificity -----------------------------------------------------
    nr = tab[tab["gene"] == "NAMPT"].iloc[0]
    k_a2_fires = bool(nr["p"] > 0.05 and abs(nr["delta_median"]) < 0.10)
    log(f"\n  >>> K-A2 lineage specificity: NAMPT round-cell median "
        f"{nr['roundcell_median']:+.4f} vs pan {nr['pan_median']:+.4f} "
        f"(delta {nr['delta_median']:+.4f}, p = {nr['p']:.3g}) -> "
        f"{'FIRES' if k_a2_fires else 'does not fire'}")

    # ---- K-A3: Preiss-Handler escape (NAPRT expression) --------------------------------
    expr = pd.read_csv(ex_p, index_col=0)
    esym = _strip(expr.columns)
    e = expr.join(models[["OncotreeSubtype", "StrippedCellLineName"]], how="inner")
    rc_e = e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
    expr_rows = []
    for sym in NAD_ALL + IMMUNE_CONTROL + HOUSEKEEPING:
        col = esym.get(sym)
        if col is None:
            continue
        rc = e.loc[rc_e, col].dropna()
        pan = e.loc[~rc_e, col].dropna()
        if len(rc) < 5:
            continue
        u, p = stats.mannwhitneyu(rc, pan, alternative="two-sided")
        expr_rows.append({
            "gene": sym, "n_roundcell": int(len(rc)),
            "roundcell_median_log2tpm1": float(rc.median()),
            "pan_median_log2tpm1": float(pan.median()),
            "delta": float(rc.median() - pan.median()),
            "pan_percentile_of_rc_median": float(stats.percentileofscore(pan, rc.median())),
            "p": float(p),
            "frac_rc_at_floor_lt_0p5": float((rc < 0.5).mean()),
        })
    etab = pd.DataFrame(expr_rows)
    etab["q"] = _bh(etab["p"].values)
    etab.to_csv(OUT / "partA_nad_expression.csv", index=False)
    log("\n  expression log2(TPM+1), round-cell vs the rest:")
    log(etab.sort_values("pan_percentile_of_rc_median")[
        ["gene", "n_roundcell", "roundcell_median_log2tpm1", "pan_median_log2tpm1",
         "delta", "pan_percentile_of_rc_median", "q", "frac_rc_at_floor_lt_0p5"]
    ].to_string(index=False))

    naprt = etab[etab["gene"] == "NAPRT"]
    k_a3_fires = bool(not naprt.empty and naprt.iloc[0]["delta"] > 0)
    if not naprt.empty:
        log(f"\n  >>> K-A3 Preiss-Handler escape: NAPRT round-cell median "
            f"{naprt.iloc[0]['roundcell_median_log2tpm1']:.3f} vs pan "
            f"{naprt.iloc[0]['pan_median_log2tpm1']:.3f} "
            f"(pan percentile {naprt.iloc[0]['pan_percentile_of_rc_median']:.1f}) -> "
            f"{'FIRES - they can bypass NAMPT' if k_a3_fires else 'does not fire - NAPRT-low, NAMPT-reliant'}")

    return {
        "status": "RUN",
        "n_roundcell_lines_crispr": n_rc,
        "K_A1": {"pass": k_a1_pass, "nampt_pan_mean": pan_nampt},
        "K_A2": {"fires": k_a2_fires,
                 "nampt_roundcell_median": float(nr["roundcell_median"]),
                 "nampt_pan_median": float(nr["pan_median"]),
                 "delta": float(nr["delta_median"]), "p": float(nr["p"]),
                 "frac_roundcell_dependent": float(nr["frac_rc_dependent_lt_minus05"])},
        "K_A3": {"fires": k_a3_fires,
                 "naprt": (naprt.iloc[0].to_dict() if not naprt.empty else None)},
        "dependency_table": "partA_nad_dependency.csv",
        "expression_table": "partA_nad_expression.csv",
    }


# --------------------------------------------------------------------------------------
# Part B - pharmacological probe: daporinad (FK866), a NAMPT inhibitor, in GDSC
# --------------------------------------------------------------------------------------
def part_b() -> dict:
    log("\n=== PART B - daporinad (FK866, NAMPT inhibitor) in GDSC 8.5 ===")
    frames = []
    for f in ["GDSC1_fitted_dose_response_27Oct23.xlsx", "GDSC2_fitted_dose_response_27Oct23.xlsx"]:
        p = SIM14 / f
        if not p.exists():
            log(f"  MISSING {f}")
            continue
        frames.append(pd.read_excel(p))
    if not frames:
        return {"status": "NOT RUN", "reason": "no GDSC files"}
    gd = pd.concat(frames, ignore_index=True)
    log(f"  GDSC rows {len(gd):,}, drugs {gd['DRUG_NAME'].nunique()}, "
        f"lines {gd['SANGER_MODEL_ID'].nunique()}")

    models = pd.read_csv(SIM14 / "Model.csv")
    key = models[["ModelID", "SangerModelID", "OncotreeSubtype",
                  "StrippedCellLineName"]].dropna(subset=["SangerModelID"])
    gd = gd.merge(key, left_on="SANGER_MODEL_ID", right_on="SangerModelID", how="inner")

    # all-drug ln(IC50) spread, for the adequacy percentile
    spreads = (gd.dropna(subset=["LN_IC50"]).groupby(["DATASET", "DRUG_NAME"])["LN_IC50"]
                 .agg(["std", "count"]))
    spreads = spreads[spreads["count"] >= 100]["std"]

    out = {"status": "RUN", "arms": []}
    for dataset in sorted(gd["DATASET"].dropna().unique()):
        sub = gd[(gd["DATASET"] == dataset) & (gd["DRUG_NAME"] == "Daporinad")]
        sub = sub.dropna(subset=["LN_IC50"])
        if sub.empty:
            continue
        frac_above = float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean())
        sd = float(sub["LN_IC50"].std())
        pct = float(stats.percentileofscore(spreads, sd))
        # ---- K-B0: adequacy gate, FIRST -----------------------------------------------
        adequate = bool(frac_above < 0.50 and pct > 10)
        log(f"\n  [{dataset}] n = {len(sub)} lines; median AUC {sub['AUC'].median():.3f}; "
            f"max tested {sub['MAX_CONC'].median():g} uM; "
            f"fraction never reaching IC50 = {frac_above:.1%}; "
            f"ln(IC50) sd = {sd:.3f} ({pct:.0f}th pct of all drugs)")
        log(f"  >>> K-B0 adequacy: {'PASS' if adequate else 'FAIL - NOT TESTABLE'}")

        rc = sub[sub["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
        pan = sub[~sub["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
        arm = {"dataset": dataset, "n_lines": int(len(sub)),
               "frac_never_reaching_IC50": frac_above, "sd_lnIC50": sd,
               "sd_percentile_vs_all_drugs": pct, "K_B0_adequate": adequate,
               "max_conc_uM": float(sub["MAX_CONC"].median()),
               "median_AUC_all": float(sub["AUC"].median()),
               "n_roundcell": int(len(rc))}
        if len(rc) >= 5:
            u, p = stats.mannwhitneyu(rc["LN_IC50"], pan["LN_IC50"], alternative="two-sided")
            arm.update({
                "roundcell_median_lnIC50": float(rc["LN_IC50"].median()),
                "pan_median_lnIC50": float(pan["LN_IC50"].median()),
                "roundcell_median_AUC": float(rc["AUC"].median()),
                "pan_median_AUC": float(pan["AUC"].median()),
                "p_lnIC50": float(p),
                "roundcell_pct_of_pan_lnIC50": float(
                    stats.percentileofscore(pan["LN_IC50"], rc["LN_IC50"].median())),
                "lines": rc[["StrippedCellLineName", "OncotreeSubtype", "LN_IC50", "AUC"]]
                           .sort_values("LN_IC50").to_dict("records"),
            })
            log(f"  round-cell (n={len(rc)}) median ln(IC50) {rc['LN_IC50'].median():+.3f} vs "
                f"pan {pan['LN_IC50'].median():+.3f}  (p = {p:.3g}); "
                f"AUC {rc['AUC'].median():.3f} vs {pan['AUC'].median():.3f}")
            if adequate:
                more_sensitive = bool(rc["LN_IC50"].median() < pan["LN_IC50"].median() and p < 0.05)
                arm["K_B1_fires"] = not more_sensitive
                log(f"  >>> K-B1: {'does not fire - round-cell lines ARE more sensitive' if more_sensitive else 'FIRES - no selective sensitivity'}")
            else:
                arm["K_B1_fires"] = None
                log("  >>> K-B1: not evaluated - adequacy gate failed (reported as a data gap)")
        else:
            log(f"  round-cell lines in this arm: {len(rc)} - too few to test")
        out["arms"].append(arm)

    # sirtuin / PARP comparators, reported for context only
    comp = []
    for drug in ["Selisistat", "Tenovin-6", "Niraparib"]:
        sub = gd[gd["DRUG_NAME"] == drug].dropna(subset=["LN_IC50"])
        if sub.empty:
            continue
        rc = sub[sub["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
        pan = sub[~sub["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
        if len(rc) < 5:
            continue
        u, p = stats.mannwhitneyu(rc["LN_IC50"], pan["LN_IC50"], alternative="two-sided")
        comp.append({"drug": drug, "n_roundcell": int(len(rc)), "n_all": int(len(sub)),
                     "frac_never_reaching_IC50": float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean()),
                     "roundcell_median_lnIC50": float(rc["LN_IC50"].median()),
                     "pan_median_lnIC50": float(pan["LN_IC50"].median()), "p": float(p)})
    if comp:
        log("\n  context comparators (NOT part of any kill criterion):")
        log(pd.DataFrame(comp).to_string(index=False))
    out["comparators"] = comp
    return out


# --------------------------------------------------------------------------------------
# Part C - the CD38 axis: tumour-intrinsic, or microenvironmental?
# --------------------------------------------------------------------------------------
def _load_series_matrix(path: Path) -> pd.DataFrame:
    import gzip
    rows, header, in_tab = [], None, False
    with gzip.open(path, "rt", errors="replace") as fh:
        for line in fh:
            if line.startswith("!series_matrix_table_begin"):
                in_tab = True
                continue
            if line.startswith("!series_matrix_table_end"):
                break
            if in_tab:
                parts = [p.strip().strip('"') for p in line.rstrip("\n").split("\t")]
                if header is None:
                    header = parts
                else:
                    rows.append(parts)
    df = pd.DataFrame(rows, columns=header).set_index(header[0])
    return df.apply(pd.to_numeric, errors="coerce")


def _gpl570_maps(path: Path) -> tuple[dict[str, str], dict[str, str]]:
    """probe -> symbol and symbol -> entrez, read from the GPL570 annotation table.

    GPL17811 (the platform GSE60740 actually uses) carries NO gene-symbol column at
    all - its probe IDs are literally '<entrez>_at'. So GPL570 supplies the
    symbol->entrez bridge for it. Same approach Sim 19 used on the same two files.
    """
    probe2sym: dict[str, str] = {}
    sym2entrez: dict[str, str] = {}
    in_tab = False
    i_id = i_sym = i_ez = None
    with open(path, "r", errors="replace") as fh:
        for line in fh:
            if line.startswith("!platform_table_begin"):
                in_tab = True
                continue
            if line.startswith("!platform_table_end"):
                break
            if not in_tab:
                continue
            parts = line.rstrip("\n").split("\t")
            if i_id is None:
                cols = [p.strip() for p in parts]
                i_id = 0
                i_sym = cols.index("Gene Symbol") if "Gene Symbol" in cols else None
                i_ez = cols.index("ENTREZ_GENE_ID") if "ENTREZ_GENE_ID" in cols else None
                continue
            if i_sym is None or len(parts) <= max(i_sym, i_ez or 0):
                continue
            syms = [s.strip() for s in parts[i_sym].split("///") if s.strip()]
            if not syms:
                continue
            probe2sym[parts[i_id].strip()] = syms[0]
            if i_ez is not None:
                ezs = [e.strip() for e in parts[i_ez].split("///") if e.strip()]
                if ezs:
                    sym2entrez.setdefault(syms[0], ezs[0])
    return probe2sym, sym2entrez


def part_c(part_a_expr_done: bool = True) -> dict:
    log("\n=== PART C - the CD38 / adenosine axis: tumour-intrinsic or microenvironmental? ===")
    res: dict = {"status": "RUN"}

    # --- C(i) tumour cell lines: is CD38 expressed at all? ------------------------------
    expr = pd.read_csv(SIM14 / "OmicsExpressionProteinCodingGenesTPMLogp1.csv", index_col=0)
    models = pd.read_csv(SIM14 / "Model.csv").set_index("ModelID")
    esym = _strip(expr.columns)
    e = expr.join(models[["OncotreeSubtype", "StrippedCellLineName"]], how="inner")
    rc = e[e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
    panel = []
    for sym in ADENOSINE_AXIS + ["BST1"] + HOUSEKEEPING:
        col = esym.get(sym)
        if col is None:
            continue
        v = rc[col].dropna()
        pan = e.loc[~e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES), col].dropna()
        panel.append({"gene": sym, "n_roundcell": int(len(v)),
                      "roundcell_median_log2tpm1": float(v.median()),
                      "roundcell_max_log2tpm1": float(v.max()),
                      "frac_roundcell_at_floor_lt_0p5": float((v < 0.5).mean()),
                      "pan_median_log2tpm1": float(pan.median()),
                      "pan_percentile": float(stats.percentileofscore(pan, v.median()))})
    ptab = pd.DataFrame(panel)
    ptab.to_csv(OUT / "partC_adenosine_axis_lines.csv", index=False)
    log("\n  (i) round-cell cell LINES - the adenosine/ectoenzyme axis:")
    log(ptab.to_string(index=False))
    cd38_line = ptab[ptab["gene"] == "CD38"].iloc[0]
    cd38_line_floor = bool(cd38_line["roundcell_median_log2tpm1"] < 0.5)
    res["lines"] = {"cd38_median_log2tpm1": float(cd38_line["roundcell_median_log2tpm1"]),
                    "cd38_frac_at_floor": float(cd38_line["frac_roundcell_at_floor_lt_0p5"]),
                    "cd38_at_floor": cd38_line_floor,
                    "table": "partC_adenosine_axis_lines.csv"}

    # --- C(ii) primary tumours ----------------------------------------------------------
    # NOTE the platform assignment, which is the opposite of the intuitive one and was
    # got wrong on the first pass: GSE60740 is on GPL17811 (probe IDs '<entrez>_at'),
    # GSE34800 is on GPL570 (Affymetrix probe IDs). Verified from each series matrix's
    # own !Series_platform_id line.
    probe2sym, sym2entrez = _gpl570_maps(SIM19 / "GPL570_table.txt")
    log(f"  GPL570 annotation: {len(probe2sym):,} probe->symbol, "
        f"{len(sym2entrez):,} symbol->entrez")
    genes = sorted(set(ADENOSINE_AXIS + NAD_SALVAGE + NAD_PRECURSOR_KINASES
                       + NAD_PREISS_HANDLER + NAD_CONSUMERS + SIRTUINS
                       + IMMUNE_CONTROL + HOUSEKEEPING))
    cohorts = [("GSE60740", SIM19 / "GSE60740_series_matrix.txt.gz", "GPL17811"),
               ("GSE34800", SIM19 / "GSE34800_series_matrix.txt.gz", "GPL570")]
    res["primary_tumours"] = {}
    k_c0_pass_any = False
    for name, mat_p, platform in cohorts:
        if not mat_p.exists():
            log(f"  {name}: cache missing - reported, not worked around")
            res["primary_tumours"][name] = {"status": "NOT RUN", "reason": "cache missing"}
            continue
        mat = _load_series_matrix(mat_p)
        vals = {}
        if platform == "GPL570":
            idx = pd.Series({p: probe2sym.get(p) for p in mat.index})
            for sym in genes:
                probes = [p for p, s in idx.items() if s == sym]
                if probes:
                    vals[sym] = mat.loc[probes].max(axis=0)
        else:                                       # GPL17811: '<entrez>_at'
            for sym in genes:
                ez = sym2entrez.get(sym)
                if ez is None:
                    continue
                probes = [p for p in (f"{ez}_at", ez) if p in mat.index]
                if probes:
                    vals[sym] = mat.loc[probes].max(axis=0)
        gm = pd.DataFrame(vals)
        missing = [g for g in genes if g not in gm.columns]
        if missing:
            log(f"  {name}: genes with no probe on {platform}: {', '.join(missing)}")
        if gm.empty:
            res["primary_tumours"][name] = {"status": "NOT RUN", "reason": "no probes matched"}
            continue
        # array-wide floor reference: the 10th percentile over ALL probes, all samples
        floor = float(np.nanpercentile(mat.values.astype(float), 10))
        med = float(np.nanpercentile(mat.values.astype(float), 50))
        summary = {g: {"median": float(gm[g].median()),
                       "min": float(gm[g].min()), "max": float(gm[g].max()),
                       "above_array_floor": bool(gm[g].median() > floor),
                       "above_array_median": bool(gm[g].median() > med)}
                   for g in sorted(gm.columns)}
        # ---- K-C0 control -------------------------------------------------------------
        ctrl = [g for g in ("PTPRC", "CD3E") if g in summary]
        k_c0 = bool(ctrl) and all(summary[g]["above_array_floor"] for g in ctrl)
        k_c0_pass_any = k_c0_pass_any or k_c0
        log(f"\n  (ii) {name}: {mat.shape[1]} samples, {mat.shape[0]} probes; "
            f"array 10th pct {floor:.3f}, median {med:.3f}")
        log(f"      >>> K-C0 immune control ({', '.join(ctrl) or 'none found'}): "
            f"{'PASS - an immune compartment is visible' if k_c0 else 'FAIL - no immune signal; TME question not askable here'}")
        tl = pd.DataFrame(summary).T.sort_values("median")
        log(tl.to_string())
        tl.to_csv(OUT / f"partC_{name}_genes.csv")
        res["primary_tumours"][name] = {"status": "RUN", "platform": platform,
                                        "n_samples": int(mat.shape[1]),
                                        "n_probes": int(mat.shape[0]),
                                        "array_floor_p10": floor, "array_median": med,
                                        "K_C0_pass": k_c0, "genes": summary,
                                        "genes_without_probe": missing}

    # ---- K-C1, with the branch order pre-registered ------------------------------------
    # The Sim 14 lesson, applied: CONTROL ADEQUACY OUTRANKS THE RESULT. A cohort whose
    # immune positive control fails cannot contribute a "CD38 is not elevated" reading,
    # because an array that cannot see CD45 cannot see CD38 on an infiltrating cell
    # either. Such a cohort is excluded from K-C1, not counted as evidence of absence.
    usable, excluded, cd38_tumour_elevated = [], [], []
    for name, d in res["primary_tumours"].items():
        if d.get("status") != "RUN" or "CD38" not in d.get("genes", {}):
            excluded.append(f"{name} (no CD38 probe)")
            continue
        if not d["K_C0_pass"]:
            excluded.append(f"{name} (K-C0 immune control failed)")
            continue
        usable.append(name)
        cd38_tumour_elevated.append(d["genes"]["CD38"]["above_array_median"])
    res["K_C0_any_pass"] = k_c0_pass_any
    if not usable:
        k_c1 = {"fires": None,
                "verdict": ("NOT TESTABLE in the tumour cohorts - no cohort passed the "
                            "immune control, so 'CD38 not elevated' there is uninterpretable. "
                            "The cell-line half stands on its own and is reported separately."),
                "excluded_cohorts": excluded,
                "cd38_at_floor_in_lines": cd38_line_floor}
    else:
        fires = bool(cd38_line_floor and not any(cd38_tumour_elevated))
        k_c1 = {"fires": fires,
                "verdict": ("FIRES - CD38 is not a tumour-cell-intrinsic route in this "
                            "phenotype" if fires else "does not fire"),
                "usable_cohorts": usable, "excluded_cohorts": excluded,
                "cd38_at_floor_in_lines": cd38_line_floor,
                "cd38_above_array_median_in_tumours": cd38_tumour_elevated}
    res["K_C1"] = k_c1
    log(f"\n  >>> K-C1 tumour-intrinsic CD38: {k_c1['verdict']}")
    if excluded:
        log(f"      cohorts excluded from K-C1: {'; '.join(excluded)}")
    return res


# --------------------------------------------------------------------------------------
# Part D - the L-W1 interaction, on Sim 22's own 616 cell types
# --------------------------------------------------------------------------------------
CENSUS_VERSION = "2025-11-08"
# Sim 22's sampling constants, copied verbatim so Part D scores NAD metabolism on the
# same cells Sim 22 scored presentation on.
SIM22_MIN_CELLS = 500
SIM22_CAP = 60
SIM22_SEED = 20261222
PART_D_GENES = ["NAMPT", "NMNAT1", "NMNAT2", "NMRK1", "NAPRT", "NADK", "QPRT",
                "CD38", "BST1", "PARP1", "SARM1", "SIRT1", "SIRT3", "SIRT6",
                "NT5E", "ENPP1", "ACTB", "GAPDH"]


def part_d() -> dict:
    log("\n=== PART D - does NAD+ status add discrimination to the L-W1 silence rule? ===")
    prof_p = HERE.parent / "22-lw1-k3-census" / "data" / "census_celltype_profiles.csv"
    if not prof_p.exists():
        return {"status": "NOT RUN", "reason": "Sim 22 cell-type profile cache missing"}
    prof = pd.read_csv(prof_p)
    log(f"  Sim 22 profile table: {len(prof)} cell types, reused UNCHANGED")

    cache = DATA / "census_nad_profiles.csv"
    if cache.exists():
        nad = pd.read_csv(cache)
        log(f"  reusing cached Census NAD pull: {len(nad)} cell types")
    else:
        try:
            import cellxgene_census
        except ImportError:
            return {"status": "NOT RUN", "reason": "cellxgene-census not installed"}
        # PERFORMANCE NOTE, recorded rather than hidden: the first version of this
        # function asked Census for every matching cell. It did not return. Sim 22 had
        # already written down why - TileDB-SOMA reads by coordinate block, so an
        # unbounded or scattered read costs an unbounded number of random reads - and
        # this function now uses Sim 22's EXACT obs filter, MIN_CELLS, CAP and SEED.
        # That is deliberate beyond performance: identical sampling means Part D scores
        # NAD metabolism on the SAME CELLS Sim 22 scored presentation on, so the merge
        # is exact and the comparison is like-for-like rather than approximately so.
        log(f"  opening Census release {CENSUS_VERSION} (PINNED, never 'stable' - ADR-0027)")
        with cellxgene_census.open_soma(census_version=CENSUS_VERSION) as census:
            h = census["census_data"]["homo_sapiens"]
            obs = h.obs.read(
                value_filter=("is_primary_data == True and disease == 'normal' "
                              "and suspension_type == 'cell'"),
                column_names=["soma_joinid", "cell_type"],
            ).concat().to_pandas()
            obs = obs[obs.cell_type != "unknown"]
            vc = obs.cell_type.value_counts()
            obs = obs[obs.cell_type.isin(vc[vc >= SIM22_MIN_CELLS].index)]
            picks = (obs.groupby("cell_type", group_keys=False, observed=True)
                        [["soma_joinid", "cell_type"]]
                        .apply(lambda g: g.sample(min(len(g), SIM22_CAP),
                                                  random_state=SIM22_SEED)))
            ids = np.sort(picks.soma_joinid.to_numpy())
            log(f"  {obs.cell_type.nunique()} cell types >= {SIM22_MIN_CELLS} cells; "
                f"sampled up to {SIM22_CAP} each -> {len(ids):,} cells (sorted joinids)")
            adata = cellxgene_census.get_anndata(
                census=census, organism="Homo sapiens", obs_coords=ids,
                var_value_filter=f"feature_name in {PART_D_GENES!r}",
                obs_column_names=["soma_joinid", "cell_type"],
                var_column_names=["feature_name"],
            )
        log(f"  anndata {adata.shape}; genes {list(adata.var.feature_name)}")
        X = adata.X
        try:
            X = X.toarray()
        except AttributeError:
            X = np.asarray(X)
        # Same normalisation as Sim 22: raw counts -> CP10K -> log1p, so cell types of
        # different sequencing depth are comparable. Changing it would make the merge
        # dishonest.
        tot = X.sum(axis=1, keepdims=True)
        tot[tot == 0] = 1
        df = pd.DataFrame(np.log1p(X / tot * 1e4), columns=list(adata.var.feature_name))
        df["cell_type"] = adata.obs.cell_type.to_numpy()
        nad = df.groupby("cell_type").mean(numeric_only=True).reset_index()
        nad = nad.merge(df.cell_type.value_counts().rename("n_cells_nad").reset_index()
                          .rename(columns={"index": "cell_type"}), on="cell_type")
        nad.to_csv(cache, index=False)
        log(f"  wrote {cache}")
        missing = [g for g in PART_D_GENES if g not in nad.columns]
        if missing:
            log(f"  NOT PRESENT in census var: {missing} - recorded, not substituted")

    m = prof.merge(nad, on="cell_type", how="inner", suffixes=("", "_nad"))
    log(f"  merged on cell_type: {len(m)} types carry both the Sim 22 score and the NAD panel")
    if len(m) < 50:
        return {"status": "NOT TESTABLE", "reason": f"only {len(m)} cell types matched"}

    present = [g for g in PART_D_GENES if g in m.columns]
    for g in present:
        m[g] = pd.to_numeric(m[g], errors="coerce")

    # NAD-capacity score: the salvage/biosynthesis arm, mean of available members
    cap_genes = [g for g in ["NAMPT", "NMNAT1", "NMRK1", "NAPRT", "NADK", "QPRT"] if g in present]
    m["nad_capacity"] = m[cap_genes].mean(axis=1)
    cons_genes = [g for g in ["CD38", "BST1", "PARP1", "SARM1"] if g in present]
    m["nad_consumption"] = m[cons_genes].mean(axis=1)
    hk = [g for g in HOUSEKEEPING if g in present]
    m["housekeeping"] = m[hk].mean(axis=1) if hk else np.nan

    # ---- K-D0 method control ------------------------------------------------------------
    # DISCLOSED BUG, FIXED: the first run matched klass against ["neural", "CNS"], but
    # Sim 22's classifier emits the single label "CNS/neural". The neural subset was
    # therefore EMPTY, its median was NaN, and `imm > neural` evaluated False - so K-D0
    # reported FAIL / NOT TESTABLE for a label-string mismatch rather than for anything
    # in the data. This is the same NaN-propagating-into-a-control failure mode night 4
    # recorded in Sim 15, and it is recorded here for the same reason: a kill criterion
    # that can fail for a reason unrelated to the biology is worse than none.
    is_neural = m["klass"].astype(str).str.contains("neural|CNS", case=False, regex=True)
    imm = m[m["klass"].astype(str).str.contains("immune", case=False)]
    neural = m[is_neural]
    other = m[~is_neural & ~m["klass"].astype(str).str.contains("immune", case=False)]
    log(f"\n  classes present: {m['klass'].value_counts().to_dict()}")
    k_d0 = bool(len(imm) >= 5 and len(neural) >= 5
                and np.isfinite(imm["NAMPT"].median())
                and np.isfinite(neural["NAMPT"].median())
                and imm["NAMPT"].median() > neural["NAMPT"].median())
    log(f"  >>> K-D0 method control: NAMPT immune {imm['NAMPT'].median():.3f} vs "
        f"neural {neural['NAMPT'].median():.3f} vs other {other['NAMPT'].median():.3f} -> "
        f"{'PASS' if k_d0 else 'FAIL - NOT TESTABLE'}")
    if not k_d0:
        return {"status": "NOT TESTABLE", "K_D0": False,
                "reason": "NAD score does not separate compartments in the fixed direction"}

    # ---- the silence rule, scoring copied from Sim 22's columns -------------------------
    # Sim 22's own cut: 'presentation' below the cohort's matched percentile.
    results = {}
    for cut in (20, 25, 33):
        thr = np.percentile(m["presentation"], cut)
        flagged = m["presentation"] <= thr
        u_cap, p_cap = stats.mannwhitneyu(m.loc[flagged, "nad_capacity"].dropna(),
                                          m.loc[~flagged, "nad_capacity"].dropna(),
                                          alternative="two-sided")
        u_hk, p_hk = stats.mannwhitneyu(m.loc[flagged, "housekeeping"].dropna(),
                                        m.loc[~flagged, "housekeeping"].dropna(),
                                        alternative="two-sided")
        d_cap = float(m.loc[flagged, "nad_capacity"].median()
                      - m.loc[~flagged, "nad_capacity"].median())
        d_hk = float(m.loc[flagged, "housekeeping"].median()
                     - m.loc[~flagged, "housekeeping"].median())
        # direction that would HELP: flagged-normal types NAD-HIGH (so an NAD-low term
        # would exclude them). direction that HURTS: flagged types NAD-LOW.
        helps = d_cap > 0 and p_cap < 0.05
        hurts = d_cap < 0 and p_cap < 0.05
        results[f"cut_p{cut}"] = {
            "n_flagged": int(flagged.sum()), "n_total": int(len(m)),
            "presentation_threshold": float(thr),
            "nad_capacity_flagged_median": float(m.loc[flagged, "nad_capacity"].median()),
            "nad_capacity_unflagged_median": float(m.loc[~flagged, "nad_capacity"].median()),
            "delta_nad_capacity": d_cap, "p_nad_capacity": float(p_cap),
            "delta_housekeeping": d_hk, "p_housekeeping": float(p_hk),
            "nad_consumption_flagged_median": float(m.loc[flagged, "nad_consumption"].median()),
            "nad_consumption_unflagged_median": float(m.loc[~flagged, "nad_consumption"].median()),
            "adds_discrimination": bool(helps),
            "compounds_the_problem": bool(hurts),
        }
        log(f"\n  cut p{cut}: {int(flagged.sum())}/{len(m)} flagged on silence alone")
        log(f"    NAD capacity  flagged {m.loc[flagged,'nad_capacity'].median():.3f} vs "
            f"unflagged {m.loc[~flagged,'nad_capacity'].median():.3f}  "
            f"(delta {d_cap:+.3f}, p = {p_cap:.3g})")
        log(f"    housekeeping  delta {d_hk:+.3f} (p = {p_hk:.3g})  <- the depth confound")
        log(f"    NAD consumption flagged {m.loc[flagged,'nad_consumption'].median():.3f} vs "
            f"{m.loc[~flagged,'nad_consumption'].median():.3f}")

    # per-gene detail at the matched cut
    thr = np.percentile(m["presentation"], 25)
    flagged = m["presentation"] <= thr
    gene_rows = []
    for g in present:
        a, b = m.loc[flagged, g].dropna(), m.loc[~flagged, g].dropna()
        if len(a) < 5 or len(b) < 5:
            continue
        u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
        gene_rows.append({"gene": g, "flagged_median": float(a.median()),
                          "unflagged_median": float(b.median()),
                          "delta": float(a.median() - b.median()), "p": float(p)})
    gt = pd.DataFrame(gene_rows)
    if not gt.empty:
        gt["q"] = _bh(gt["p"].values)
        gt = gt.sort_values("delta")
        gt.to_csv(OUT / "partD_nad_genes_by_flag.csv", index=False)
        log("\n  per-gene, at the matched p25 cut (negative delta = LOWER in the flagged types):")
        log(gt.to_string(index=False))

    # neural subset, the pre-registered worry
    neural_flag = m[flagged & is_neural]
    log(f"\n  flagged neural/CNS types: {len(neural_flag)}; their NAD capacity median "
        f"{neural_flag['nad_capacity'].median():.3f} vs cohort {m['nad_capacity'].median():.3f}")

    any_helps = any(v["adds_discrimination"] for v in results.values())
    any_hurts = any(v["compounds_the_problem"] for v in results.values())
    k_d1_fires = not any_helps
    log(f"\n  >>> K-D1: {'FIRES - NAD status adds no discrimination' if k_d1_fires else 'does not fire - NAD status separates flagged from unflagged in the helpful direction'}")
    if k_d1_fires and any_hurts:
        log("      and it fires in the WORSE direction, exactly as pre-registered: "
            "the flagged normal cell types are NAD-LOWER, so an NAD-keyed term would "
            "select FOR them.")
    m.to_csv(OUT / "partD_merged_celltypes.csv", index=False)
    return {"status": "RUN", "census_version": CENSUS_VERSION,
            "n_celltypes_merged": int(len(m)), "capacity_genes": cap_genes,
            "consumption_genes": cons_genes,
            "K_D0": True, "K_D1": {"fires": k_d1_fires, "any_helps": any_helps,
                                   "any_hurts": any_hurts},
            "by_cut": results,
            "n_flagged_neural_at_p25": int(len(neural_flag)),
            "neural_flagged_nad_capacity_median": float(neural_flag["nad_capacity"].median())
            if len(neural_flag) else None}


def main() -> int:
    log(__doc__.split("Run:")[0])
    VERDICT["parts"]["A"] = part_a()
    VERDICT["parts"]["B"] = part_b()
    VERDICT["parts"]["C"] = part_c()
    VERDICT["parts"]["D"] = part_d()
    (OUT / "sim23_verdict.json").write_text(json.dumps(VERDICT, indent=2, default=str))
    log("\n\n=== VERDICT SUMMARY ===")
    log(json.dumps({k: (v.get("status") if isinstance(v, dict) else v)
                    for k, v in VERDICT["parts"].items()}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
