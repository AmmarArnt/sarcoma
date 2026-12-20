#!/usr/bin/env python
"""Sim 14 — does the EZH2/PRC2 -> SLFN11 axis transfer to the round-cell sarcoma family?

The one Era-B mechanism spine that cleared the ADR-0020 verification gate is
Gardner EE et al., Cancer Cell 2017 (PMID 28196596): in SMALL-CELL LUNG CANCER, EZH2/PRC2
silences SLFN11 at relapse and EZH2 inhibition preserves chemo-sensitivity. The catalog
uses it to argue one epigenetic node serves V3 and V4 at once. Every link in that chain was
established in SCLC. This sim asks whether it transfers to Ewing / round-cell sarcoma.

FOUR PRE-REGISTERED KILL CRITERIA (stated before the run; see RESULTS.md):

  K-A  SUBSTRATE.    Ewing/round-cell median SLFN11 at or below the pan-cancer 25th
                     percentile => the axis has no substrate in this lineage. KILL.
  K-B  DEPENDENCY.   PRC2 (EZH2/EED/SUZ12) gene effect in Ewing indistinguishable from
                     pan-cancer AND no SLFN11-vs-PRC2 relationship => no evidence PRC2 is
                     a live node in this lineage. WOUNDS the mechanism.
  K-C  CHROMATIN.    In a round-cell line that is SLFN11-LOW, no H3K27me3 over the SLFN11
                     promoter or gene body => the silencing is PRC2-INDEPENDENT here and
                     EZH2i would not restore SLFN11. KILL for the PRC2 route specifically.
                     (If the available line is SLFN11-HIGH the test is uninformative about
                     repression and must be reported as such, not as a pass.)
  K-D  ALKYLATOR.    (FH-V.1) If SLFN11 shows no association with any alkylating agent while
                     the TOP1/PARP positive control replicates AND the alkylator assays have
                     adequate dynamic range => the alkylator-axis gap is a real negative for
                     THIS patient, whose response was to an alkylator-containing regimen.
                     If the alkylator assays have NO dynamic range, the correct report is
                     "not testable in this data", not a negative.

  Method control: if the SLFN11 -> TOP1/PARP sensitivity association (the single most
  reproduced SLFN11 result in the literature) fails to replicate in GDSC, the pipeline is
  not sensitive enough to test anything and the night's output is "method uninformative".

Real data only. DepMap 24Q4 Public (figshare 27993248), GDSC release 8.5, ENCODE.
Research simulation / hypothesis generation. Not medical advice, not a treatment recommendation.
"""
from __future__ import annotations

import gzip
import json
import pathlib
import re
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
OUT = HERE

ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]
PRC2 = ["EZH2", "EED", "SUZ12", "EZH1", "RBBP4", "RBBP7"]
PRC1 = ["RNF2", "BMI1", "RING1"]

# TSS +/- this many bp defines the promoter window for the chromatin test.
PROMOTER_PAD = 2000


def log(msg: str) -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------------------
# loading
# --------------------------------------------------------------------------------------
def strip_gene_cols(cols) -> dict:
    """DepMap columns look like 'SLFN11 (91607)'. Map symbol -> column name."""
    out = {}
    for c in cols:
        m = re.match(r"^(.+?) \(\d+\)$", str(c))
        if m:
            out[m.group(1)] = c
    return out


def load_expression(genes: list[str]) -> pd.DataFrame:
    path = DATA / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
    header = pd.read_csv(path, nrows=0)
    sym2col = strip_gene_cols(header.columns)
    missing = [g for g in genes if g not in sym2col]
    if missing:
        log(f"  [expression] symbols absent from DepMap matrix: {missing}")
    usecols = [header.columns[0]] + [sym2col[g] for g in genes if g in sym2col]
    df = pd.read_csv(path, usecols=usecols)
    df = df.rename(columns={df.columns[0]: "ModelID"})
    df = df.rename(columns={v: k for k, v in sym2col.items() if v in df.columns})
    return df.set_index("ModelID")


def load_gene_effect(genes: list[str]) -> pd.DataFrame:
    path = DATA / "CRISPRGeneEffect.csv"
    header = pd.read_csv(path, nrows=0)
    sym2col = strip_gene_cols(header.columns)
    missing = [g for g in genes if g not in sym2col]
    if missing:
        log(f"  [gene effect] symbols absent from CRISPR matrix: {missing}")
    usecols = [header.columns[0]] + [sym2col[g] for g in genes if g in sym2col]
    df = pd.read_csv(path, usecols=usecols)
    df = df.rename(columns={df.columns[0]: "ModelID"})
    df = df.rename(columns={v: k for k, v in sym2col.items() if v in df.columns})
    return df.set_index("ModelID")


# --------------------------------------------------------------------------------------
# Part A - substrate
# --------------------------------------------------------------------------------------
def part_a(models: pd.DataFrame, expr: pd.DataFrame) -> dict:
    log("\n=== PART A - substrate: is SLFN11 expressed in the round-cell family? ===")
    e = expr.join(models[["OncotreeSubtype", "OncotreeLineage", "StrippedCellLineName"]], how="inner")
    e = e.dropna(subset=["SLFN11"])
    pan = e["SLFN11"]
    rc = e[e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
    ewing = e[e["OncotreeSubtype"] == "Ewing Sarcoma"]
    cic = e[e["OncotreeSubtype"] == "CIC-DUX4 Sarcoma"]
    sclc = e[e["OncotreeSubtype"] == "Small Cell Lung Cancer"]

    q25, q50, q75 = pan.quantile([0.25, 0.50, 0.75])
    res = {
        "n_lines_pan": int(pan.size),
        "pan_q25": float(q25), "pan_median": float(q50), "pan_q75": float(q75),
        "n_ewing": int(ewing.shape[0]),
        "ewing_median": float(ewing["SLFN11"].median()) if len(ewing) else None,
        "n_cic_dux4": int(cic.shape[0]),
        "cic_dux4_values": {r.StrippedCellLineName: float(r.SLFN11) for r in cic.itertuples()},
        "n_sclc": int(sclc.shape[0]),
        "sclc_median": float(sclc["SLFN11"].median()) if len(sclc) else None,
        "n_roundcell": int(rc.shape[0]),
        "roundcell_median": float(rc["SLFN11"].median()) if len(rc) else None,
    }
    res["ewing_median_pct_of_pan"] = float(stats.percentileofscore(pan, ewing["SLFN11"].median()))
    res["sclc_median_pct_of_pan"] = float(stats.percentileofscore(pan, sclc["SLFN11"].median())) if len(sclc) else None
    u = stats.mannwhitneyu(ewing["SLFN11"], e[~e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]["SLFN11"],
                           alternative="two-sided")
    res["ewing_vs_rest_mwu_p"] = float(u.pvalue)
    # fraction of round-cell lines below the pan-cancer 25th percentile
    res["frac_roundcell_below_pan_q25"] = float((rc["SLFN11"] < q25).mean())
    res["K_A_fires"] = bool(res["roundcell_median"] is not None and res["roundcell_median"] <= q25)

    log(f"  pan-cancer n={res['n_lines_pan']}  q25={q25:.2f}  median={q50:.2f}  q75={q75:.2f} (log2 TPM+1)")
    log(f"  Ewing n={res['n_ewing']}  median={res['ewing_median']:.2f}  "
        f"= pan-cancer percentile {res['ewing_median_pct_of_pan']:.1f}")
    log(f"  SCLC  n={res['n_sclc']}  median={res['sclc_median']:.2f}  "
        f"= pan-cancer percentile {res['sclc_median_pct_of_pan']:.1f}   (Gardner's comparator disease)")
    log(f"  CIC-DUX4 lines: {res['cic_dux4_values']}")
    log(f"  fraction of round-cell lines below pan q25: {res['frac_roundcell_below_pan_q25']:.2f}")
    log(f"  >>> K-A (no substrate) fires: {res['K_A_fires']}")

    # per-line table for the artifact
    rc_tab = rc[["StrippedCellLineName", "OncotreeSubtype", "SLFN11"]].copy()
    rc_tab["pan_percentile"] = [stats.percentileofscore(pan, v) for v in rc_tab["SLFN11"]]
    rc_tab = rc_tab.sort_values("SLFN11")
    rc_tab.to_csv(OUT / "roundcell_slfn11_expression.csv", index=True)
    return res


# --------------------------------------------------------------------------------------
# Part B - PRC2 dependency
# --------------------------------------------------------------------------------------
def part_b(models: pd.DataFrame, expr: pd.DataFrame, ge: pd.DataFrame) -> dict:
    log("\n=== PART B - is PRC2 a live dependency node in the round-cell family? ===")
    g = ge.join(models[["OncotreeSubtype", "StrippedCellLineName"]], how="inner")
    rc_mask = g["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
    rows = []
    for gene in PRC2 + PRC1 + ["SLFN11"]:
        if gene not in g.columns:
            continue
        a = g.loc[rc_mask, gene].dropna()
        b = g.loc[~rc_mask, gene].dropna()
        if len(a) < 5:
            continue
        u = stats.mannwhitneyu(a, b, alternative="two-sided")
        rows.append({
            "gene": gene, "n_roundcell": len(a),
            "roundcell_mean_ge": float(a.mean()), "pan_mean_ge": float(b.mean()),
            "delta": float(a.mean() - b.mean()), "mwu_p": float(u.pvalue),
            "frac_roundcell_dependent_lt_-0.5": float((a < -0.5).mean()),
        })
    tab = pd.DataFrame(rows).sort_values("delta")
    tab.to_csv(OUT / "prc2_dependency_roundcell_vs_pan.csv", index=False)
    log(tab.to_string(index=False))

    # Relationship between PRC2 dependency and SLFN11 expression (indirect, stated as such).
    joined = ge.join(expr[["SLFN11"]].rename(columns={"SLFN11": "SLFN11_expr"}),
                     how="inner").dropna(subset=["SLFN11_expr"])
    corrs = {}
    for gene in ["EZH2", "EED", "SUZ12"]:
        if gene not in joined.columns:
            continue
        sub = joined[[gene, "SLFN11_expr"]].dropna()
        rho, p = stats.spearmanr(sub[gene], sub["SLFN11_expr"])
        corrs[gene] = {"n": int(len(sub)), "spearman_rho": float(rho), "p": float(p)}
        log(f"  Spearman({gene} gene effect, SLFN11 expression) pan-cancer: "
            f"rho={rho:+.3f} p={p:.2e} n={len(sub)}")

    ezh2_row = tab[tab["gene"] == "EZH2"]
    k_b = bool(
        (not ezh2_row.empty and ezh2_row["mwu_p"].iloc[0] > 0.05)
        and all(abs(v["spearman_rho"]) < 0.10 for v in corrs.values())
    )
    log(f"  >>> K-B (PRC2 not a live node) fires: {k_b}")
    return {"table": rows, "ge_vs_slfn11_expression": corrs, "K_B_fires": k_b}


# --------------------------------------------------------------------------------------
# Part C - chromatin
# --------------------------------------------------------------------------------------
def gene_coords(symbols: list[str]) -> dict:
    import requests
    hdr = {"Content-Type": "application/json", "User-Agent": "research-client/1.0"}
    out = {}
    for i in range(0, len(symbols), 40):
        chunk = symbols[i:i + 40]
        r = requests.post("https://rest.ensembl.org/lookup/symbol/homo_sapiens",
                          headers=hdr, json={"symbols": chunk}, timeout=120)
        r.raise_for_status()
        for sym, v in r.json().items():
            out[sym] = {
                "chrom": "chr" + str(v["seq_region_name"]),
                "start": int(v["start"]), "end": int(v["end"]),
                "strand": int(v["strand"]), "assembly": v.get("assembly_name"),
            }
    missing = [s for s in symbols if s not in out]
    if missing:
        log(f"  [ensembl] no GRCh38 lookup for: {missing}")
    return out


def read_peaks(path: pathlib.Path) -> pd.DataFrame:
    opener = gzip.open if path.suffix == ".gz" else open
    rows = []
    with opener(path, "rt") as fh:
        for line in fh:
            if not line.strip() or line.startswith(("#", "track")):
                continue
            f = line.rstrip("\n").split("\t")
            rows.append((f[0], int(f[1]), int(f[2]),
                         float(f[6]) if len(f) > 6 and f[6] not in ("", ".") else np.nan))
    return pd.DataFrame(rows, columns=["chrom", "start", "end", "signalValue"])


def overlap(peaks: pd.DataFrame, chrom: str, lo: int, hi: int) -> dict:
    p = peaks[(peaks["chrom"] == chrom) & (peaks["end"] > lo) & (peaks["start"] < hi)]
    if p.empty:
        return {"n_peaks": 0, "bp_covered": 0, "frac_covered": 0.0, "max_signal": None}
    iv = sorted(zip(p["start"], p["end"]))
    merged = []
    for s, e in iv:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    bp = sum(min(e, hi) - max(s, lo) for s, e in merged if min(e, hi) > max(s, lo))
    return {"n_peaks": int(p.shape[0]), "bp_covered": int(bp),
            "frac_covered": float(bp / (hi - lo)), "max_signal": float(p["signalValue"].max())}


def part_c(models: pd.DataFrame, expr_full: pd.DataFrame) -> dict:
    log("\n=== PART C - chromatin: is SLFN11 a PRC2 target in a round-cell sarcoma line? ===")
    man = json.loads((DATA / "encode_manifest.json").read_text())
    if not man:
        log("  ENCODE manifest empty - Part C NOT RUN")
        return {"status": "NOT RUN", "reason": "no ENCODE peak files"}

    panel = [
        # the hypothesis
        "SLFN11",
        # locus neighbours - distinguishes a gene-level from a locus-level call
        "SLFN5", "SLFN12", "SLFN13", "SLFN14",
        # V3 -> V4 bridge: epigenetic MHC-I priming
        "HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2", "NLRC5",
        # V4 AND-gate second signal
        "MICA", "MICB", "ULBP1", "ULBP2", "ULBP3",
        # positive PRC2 controls
        "HOXD10", "HOXA9", "CDKN2A", "MYT1", "GATA4",
        # active controls
        "GAPDH", "ACTB", "EZH2", "CCND1", "CD99",
        # other catalog nodes
        "MGMT", "PTCH1", "GLI1", "HHIP", "BCOR", "GPX4", "EP300", "CREBBP",
    ]
    coords = gene_coords(panel)

    # the line(s) with H3K27me3 data, and their own SLFN11 expression
    lines_with_k27me3 = sorted({m["biosample"] for m in man if m["mark"] == "H3K27me3"})
    line_expr = {}
    for bs in lines_with_k27me3:
        key = re.sub(r"[^A-Z0-9]", "", bs.upper())
        hit = models[models["StrippedCellLineName"].astype(str).str.upper().str.replace(
            r"[^A-Z0-9]", "", regex=True) == key]
        if not hit.empty:
            mid = hit.index[0]
            if mid in expr_full.index:
                pan = expr_full["SLFN11"].dropna()
                line_expr[bs] = {
                    "ModelID": mid,
                    "SLFN11_log2tpm1": float(expr_full.loc[mid, "SLFN11"]),
                    "pan_percentile": float(stats.percentileofscore(pan, expr_full.loc[mid, "SLFN11"])),
                    "OncotreeSubtype": hit["OncotreeSubtype"].iloc[0],
                }
    log(f"  lines with H3K27me3 peaks: {lines_with_k27me3}")
    for bs, v in line_expr.items():
        log(f"    {bs}: SLFN11 = {v['SLFN11_log2tpm1']:.2f} log2(TPM+1) "
            f"(pan-cancer percentile {v['pan_percentile']:.1f}) [{v['OncotreeSubtype']}]")

    rows = []
    for m in man:
        peaks = read_peaks(DATA / m["path"])
        for sym, c in coords.items():
            tss = c["end"] if c["strand"] == -1 else c["start"]
            prom = overlap(peaks, c["chrom"], tss - PROMOTER_PAD, tss + PROMOTER_PAD)
            body = overlap(peaks, c["chrom"], c["start"], c["end"])
            rows.append({
                "biosample": m["biosample"], "mark": m["mark"], "experiment": m["experiment"],
                "file": m["file"], "gene": sym, "chrom": c["chrom"], "tss": tss,
                "prom_peaks": prom["n_peaks"], "prom_frac": round(prom["frac_covered"], 3),
                "prom_max_signal": prom["max_signal"],
                "body_peaks": body["n_peaks"], "body_frac": round(body["frac_covered"], 3),
                "body_max_signal": body["max_signal"],
            })
    tab = pd.DataFrame(rows)
    tab.to_csv(OUT / "encode_chromatin_panel.csv", index=False)

    piv = tab.pivot_table(index="gene", columns=["biosample", "mark"],
                          values="prom_frac", aggfunc="first")
    log("\n  promoter (TSS +/- 2 kb) fraction covered by replicated peaks:")
    log(piv.to_string())

    verdict = {}
    for bs in lines_with_k27me3:
        s = tab[(tab["biosample"] == bs) & (tab["gene"] == "SLFN11")]
        k27 = s[s["mark"] == "H3K27me3"]
        k4 = s[s["mark"] == "H3K4me3"]
        k27ac = s[s["mark"] == "H3K27ac"]
        has_k27_prom = bool(not k27.empty and k27["prom_peaks"].iloc[0] > 0)
        has_k27_body = bool(not k27.empty and k27["body_peaks"].iloc[0] > 0)
        has_k4 = bool(not k4.empty and k4["prom_peaks"].iloc[0] > 0)
        has_k27ac = bool(not k27ac.empty and k27ac["prom_peaks"].iloc[0] > 0)
        pct = line_expr.get(bs, {}).get("pan_percentile")
        slfn11_low = pct is not None and pct < 25.0
        verdict[bs] = {
            "slfn11_pan_percentile": pct,
            "slfn11_low": slfn11_low,
            "H3K27me3_promoter": has_k27_prom,
            "H3K27me3_gene_body": has_k27_body,
            "H3K4me3_promoter": has_k4,
            "H3K27ac_promoter": has_k27ac,
            "bivalent": bool(has_k27_prom and has_k4),
        }
        if slfn11_low and not (has_k27_prom or has_k27_body):
            verdict[bs]["K_C"] = "FIRES - SLFN11-low with no H3K27me3: silencing is PRC2-independent here"
        elif slfn11_low and (has_k27_prom or has_k27_body):
            verdict[bs]["K_C"] = "does not fire - SLFN11-low WITH H3K27me3: consistent with PRC2 repression"
        else:
            verdict[bs]["K_C"] = ("UNINFORMATIVE - line is not SLFN11-low, so absence of H3K27me3 "
                                  "says nothing about whether PRC2 can repress the locus")
        log(f"  >>> K-C in {bs}: {verdict[bs]['K_C']}")

    return {"status": "RUN", "lines_with_H3K27me3": lines_with_k27me3,
            "line_slfn11_expression": line_expr, "verdict": verdict,
            "promoter_pad_bp": PROMOTER_PAD}


# --------------------------------------------------------------------------------------
# Part D - functional / alkylator axis
# --------------------------------------------------------------------------------------
DRUG_CLASS = {
    "Camptothecin": "TOP1", "Irinotecan": "TOP1", "SN-38": "TOP1", "Topotecan": "TOP1",
    "Olaparib": "PARP", "Veliparib": "PARP", "Rucaparib": "PARP", "Niraparib": "PARP",
    "Talazoparib": "PARP",
    "Cisplatin": "platinum/crosslinker", "Carboplatin": "platinum/crosslinker",
    "Oxaliplatin": "platinum/crosslinker", "Mitomycin-C": "platinum/crosslinker",
    "Temozolomide": "alkylator (direct-acting)",
    "Cyclophosphamide": "alkylator (hepatic prodrug)",
    "Dacarbazine": "alkylator (hepatic prodrug)",
    "Doxorubicin": "TOP2/anthracycline", "Etoposide": "TOP2/anthracycline",
    "Vincristine": "antimitotic", "Vinblastine": "antimitotic", "Vinorelbine": "antimitotic",
    "Docetaxel": "antimitotic", "Paclitaxel": "antimitotic",
    "Gemcitabine": "antimetabolite", "Cytarabine": "antimetabolite",
    "5-Fluorouracil": "antimetabolite", "Methotrexate": "antimetabolite",
}


def part_d(models: pd.DataFrame, expr: pd.DataFrame) -> dict:
    log("\n=== PART D - functional: does SLFN11 predict sensitivity, and to WHICH class? ===")
    frames = []
    for f in ["GDSC1_fitted_dose_response_27Oct23.xlsx", "GDSC2_fitted_dose_response_27Oct23.xlsx"]:
        p = DATA / f
        if not p.exists():
            log(f"  MISSING {f} - reported as a failure, not worked around")
            continue
        d = pd.read_excel(p)
        frames.append(d)
    if not frames:
        return {"status": "NOT RUN", "reason": "no GDSC files"}
    gd = pd.concat(frames, ignore_index=True)
    log(f"  GDSC rows: {len(gd):,}  drugs: {gd['DRUG_NAME'].nunique()}  "
        f"cell lines: {gd['SANGER_MODEL_ID'].nunique()}")

    key = models.reset_index()[["ModelID", "SangerModelID", "OncotreeSubtype",
                               "StrippedCellLineName"]].dropna(subset=["SangerModelID"])
    e = expr[["SLFN11"]].reset_index()
    key = key.merge(e, on="ModelID", how="inner").dropna(subset=["SLFN11"])
    gd = gd.merge(key, left_on="SANGER_MODEL_ID", right_on="SangerModelID", how="inner")
    log(f"  after join to DepMap SLFN11 expression: {len(gd):,} measurements, "
        f"{gd['ModelID'].nunique()} lines")

    rows = []
    for (dataset, drug), sub in gd.groupby(["DATASET", "DRUG_NAME"]):
        sub = sub.dropna(subset=["LN_IC50", "SLFN11"])
        if len(sub) < 100:
            continue
        rho_ic, p_ic = stats.spearmanr(sub["SLFN11"], sub["LN_IC50"])
        rho_auc, p_auc = stats.spearmanr(sub["SLFN11"], sub["AUC"])
        frac_above_max = float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean())
        rows.append({
            "dataset": dataset, "drug": drug,
            "class": DRUG_CLASS.get(drug, sub["PATHWAY_NAME"].mode().iloc[0]
                                    if not sub["PATHWAY_NAME"].mode().empty else "other"),
            "n": len(sub),
            "rho_SLFN11_vs_lnIC50": float(rho_ic), "p_lnIC50": float(p_ic),
            "rho_SLFN11_vs_AUC": float(rho_auc), "p_AUC": float(p_auc),
            "sd_lnIC50": float(sub["LN_IC50"].std()),
            "median_AUC": float(sub["AUC"].median()),
            "frac_lines_IC50_above_max_conc": frac_above_max,
            "max_conc_uM": float(sub["MAX_CONC"].median()),
        })
    tab = pd.DataFrame(rows)
    tab["q_lnIC50"] = _bh(tab["p_lnIC50"].values)
    tab = tab.sort_values("rho_SLFN11_vs_lnIC50")
    tab.to_csv(OUT / "gdsc_slfn11_drug_associations.csv", index=False)

    focus = tab[tab["drug"].isin(DRUG_CLASS)].sort_values(["class", "rho_SLFN11_vs_lnIC50"])
    log("\n  SLFN11 expression vs ln(IC50) - negative rho = SLFN11-high lines are MORE sensitive")
    log(focus[["dataset", "drug", "class", "n", "rho_SLFN11_vs_lnIC50", "q_lnIC50",
               "sd_lnIC50", "median_AUC", "frac_lines_IC50_above_max_conc"]].to_string(index=False))

    def cls_summary(c: str) -> dict | None:
        s = tab[tab["class"] == c]
        if s.empty:
            return None
        return {"n_drugs": int(len(s)),
                "median_rho": float(s["rho_SLFN11_vs_lnIC50"].median()),
                "n_sig_negative_q05": int(((s["rho_SLFN11_vs_lnIC50"] < 0) & (s["q_lnIC50"] < 0.05)).sum())}

    summary = {c: cls_summary(c) for c in sorted(set(DRUG_CLASS.values()))}
    log("\n  by class: " + json.dumps(summary, indent=2))

    top1 = summary.get("TOP1") or {}
    parp = summary.get("PARP") or {}
    control_ok = bool((top1.get("n_sig_negative_q05", 0) > 0) or (parp.get("n_sig_negative_q05", 0) > 0))
    log(f"  >>> method control (SLFN11 -> TOP1/PARP replicates): {control_ok}")

    alk = tab[tab["class"].str.startswith("alkylator")]
    alk_detail = alk[["dataset", "drug", "class", "n", "rho_SLFN11_vs_lnIC50", "q_lnIC50",
                      "rho_SLFN11_vs_AUC", "p_AUC", "median_AUC", "sd_lnIC50",
                      "frac_lines_IC50_above_max_conc", "max_conc_uM"]].to_dict("records")
    # dynamic range: compare each alkylator's ln(IC50) spread to the all-drug distribution
    all_sd = tab["sd_lnIC50"]
    for r in alk_detail:
        r["sd_percentile_vs_all_drugs"] = float(stats.percentileofscore(all_sd, r["sd_lnIC50"]))
    any_alk_sig = bool(((alk["rho_SLFN11_vs_lnIC50"] < 0) & (alk["q_lnIC50"] < 0.05)).any())
    # "adequate dynamic range" = spread not in the bottom decile AND most lines reach IC50 in range
    adequate = [r for r in alk_detail
                if r["sd_percentile_vs_all_drugs"] > 10 and r["frac_lines_IC50_above_max_conc"] < 0.5]
    k_d = {
        "control_replicates": control_ok,
        "any_alkylator_significant_negative": any_alk_sig,
        "alkylators": alk_detail,
        "alkylators_with_adequate_dynamic_range": [r["drug"] for r in adequate],
    }
    # Decision order matters and is pre-registered: assay adequacy gates significance.
    # A "significant" rho computed from IC50s that were extrapolated beyond the top tested
    # concentration is an artefact of curve fitting, not a functional result.
    adequate_sig = [r for r in adequate if r["rho_SLFN11_vs_lnIC50"] < 0 and r["q_lnIC50"] < 0.05]
    if not control_ok:
        k_d["verdict"] = "METHOD UNINFORMATIVE - the positive control failed; no claim either way"
    elif not adequate:
        k_d["verdict"] = ("NOT TESTABLE in this data - no alkylator in the panel has adequate "
                          "dynamic range; report as a data gap, NOT as a negative. Any nominally "
                          "significant alkylator rho here is extrapolation artefact.")
    elif adequate_sig:
        k_d["verdict"] = ("K-D does not fire - an alkylator with adequate dynamic range shows "
                          "the association: " + ", ".join(r["drug"] for r in adequate_sig))
    else:
        k_d["verdict"] = ("K-D FIRES - control replicates, at least one alkylator assay has "
                          "dynamic range, and no alkylator association exists")
    k_d["nominally_significant_alkylators_ignoring_adequacy"] = any_alk_sig
    log(f"  >>> K-D: {k_d['verdict']}")

    # lineage-restricted view (small n - reported with n, not as a result)
    rc = gd[gd["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)]
    lineage = []
    for (dataset, drug), sub in rc.groupby(["DATASET", "DRUG_NAME"]):
        sub = sub.dropna(subset=["LN_IC50", "SLFN11"])
        if len(sub) < 8 or drug not in DRUG_CLASS:
            continue
        rho, p = stats.spearmanr(sub["SLFN11"], sub["LN_IC50"])
        lineage.append({"dataset": dataset, "drug": drug, "class": DRUG_CLASS[drug],
                        "n_roundcell_lines": int(len(sub)), "rho": float(rho), "p": float(p)})
    if lineage:
        lt = pd.DataFrame(lineage).sort_values("rho")
        lt.to_csv(OUT / "gdsc_slfn11_roundcell_only.csv", index=False)
        log("\n  round-cell lines only (UNDERPOWERED - read n, not p):")
        log(lt.to_string(index=False))

    return {"status": "RUN", "by_class": summary, "K_D": k_d,
            "n_measurements": int(len(gd)), "n_lines": int(gd["ModelID"].nunique()),
            "roundcell_only": lineage}


# --------------------------------------------------------------------------------------
# Part E - driver contingency (the split Part A exposed), and the alternative explanation
# --------------------------------------------------------------------------------------
IFN_PANEL = ["STAT1", "STAT2", "IRF1", "IRF9", "B2M", "HLA-A", "NLRC5", "IFI27", "ISG15", "MX1"]


def part_e(models: pd.DataFrame, expr: pd.DataFrame) -> dict:
    log("\n=== PART E - is the SLFN11 axis DRIVER-CONTINGENT inside the round-cell family? ===")
    e = expr.join(models[["OncotreeSubtype", "StrippedCellLineName"]], how="inner")
    ewing = e[e["OncotreeSubtype"] == "Ewing Sarcoma"]
    cic = e[e["OncotreeSubtype"] == "CIC-DUX4 Sarcoma"]
    if cic.empty or ewing.empty:
        return {"status": "NOT RUN", "reason": "missing one of the two subtypes"}

    rows = []
    for gene in ["SLFN11", "SLFN5", "SLFN12"] + IFN_PANEL:
        if gene not in e.columns:
            continue
        a, b = cic[gene].dropna(), ewing[gene].dropna()
        if a.empty or b.empty:
            continue
        u = stats.mannwhitneyu(a, b, alternative="two-sided")
        rows.append({
            "gene": gene, "n_cic_dux4": len(a), "cic_dux4_median": float(a.median()),
            "n_ewing": len(b), "ewing_median": float(b.median()),
            "delta_cic_minus_ewing": float(a.median() - b.median()),
            "mwu_p_UNDERPOWERED": float(u.pvalue),
        })
    tab = pd.DataFrame(rows)
    tab.to_csv(OUT / "cic_dux4_vs_ewing_slfn_ifn_panel.csv", index=False)
    log("  CIC-DUX4 lines (n=3) vs Ewing lines - p values are UNDERPOWERED by construction, read the medians:")
    log(tab.to_string(index=False))

    slfn_rows = {r["gene"]: r for r in rows if r["gene"].startswith("SLFN")}
    ifn_rows = {r["gene"]: r for r in rows if r["gene"] in IFN_PANEL}
    ifn_deltas = [r["delta_cic_minus_ewing"] for r in ifn_rows.values()]
    slfn11_delta = slfn_rows.get("SLFN11", {}).get("delta_cic_minus_ewing")

    # Red-team alternative: SLFN11 is interferon-inducible. If the CIC-DUX4 lines are globally
    # IFN-low, the SLFN11 difference is downstream of IFN signalling, not evidence of PRC2.
    alt = {
        "slfn11_delta": slfn11_delta,
        "median_ifn_panel_delta": float(np.median(ifn_deltas)) if ifn_deltas else None,
        "slfn_cluster_also_down": {g: slfn_rows[g]["delta_cic_minus_ewing"]
                                   for g in ["SLFN5", "SLFN12"] if g in slfn_rows},
    }
    if alt["median_ifn_panel_delta"] is not None and slfn11_delta is not None:
        alt["slfn11_drop_exceeds_ifn_drop_by"] = float(slfn11_delta - alt["median_ifn_panel_delta"])
        alt["interpretation"] = (
            "SLFN11 falls further than the IFN panel -> the drop is not merely a global "
            "interferon-tone difference"
            if slfn11_delta < alt["median_ifn_panel_delta"]
            else "SLFN11 falls no further than the IFN panel -> a global interferon-tone "
                 "difference is a sufficient alternative explanation and must not be discounted")
        log(f"  >>> alternative-explanation check: {alt['interpretation']}")
    log("  NOTE n=3 CIC-DUX4 lines. This is a direction, not a rate. Do not quote it as a frequency.")
    return {"status": "RUN", "table": rows, "alternative_explanation_check": alt,
            "n_cic_dux4_lines": int(len(cic)), "n_ewing_lines": int(len(ewing))}


def _bh(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    n = p.size
    order = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for rank, idx in enumerate(order[::-1]):
        k = n - rank
        prev = min(prev, p[idx] * n / k)
        q[idx] = prev
    return q


# --------------------------------------------------------------------------------------
def main() -> int:
    log("Sim 14 - EZH2/PRC2 -> SLFN11 axis transfer to round-cell sarcoma")
    log("DepMap 24Q4 Public (figshare 27993248) | GDSC release 8.5 | ENCODE GRCh38")

    models = pd.read_csv(DATA / "Model.csv").set_index("ModelID")
    genes = sorted(set(PRC2 + PRC1 + ["SLFN11", "SLFN5", "SLFN12", "MGMT", "EP300", "CREBBP",
                                      "GPX4", "CD99"] + IFN_PANEL))
    expr = load_expression(genes)
    ge = load_gene_effect(sorted(set(PRC2 + PRC1 + ["SLFN11", "EP300", "CREBBP", "GPX4"])))

    results = {
        "sim": 14,
        "title": "EZH2/PRC2 -> SLFN11 axis transfer to the round-cell sarcoma family",
        "depmap_release": "24Q4 Public (figshare 27993248)",
        "gdsc_release": "8.5 (27Oct23 fitted dose response)",
        "part_a_substrate": part_a(models, expr),
        "part_b_dependency": part_b(models, expr, ge),
        "part_c_chromatin": part_c(models, expr),
        "part_d_functional": part_d(models, expr),
        "part_e_driver_contingency": part_e(models, expr),
    }
    (OUT / "results.json").write_text(json.dumps(results, indent=2, default=str))
    log("\nWrote results.json and the per-part CSVs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
