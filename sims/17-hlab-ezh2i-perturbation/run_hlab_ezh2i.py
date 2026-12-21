#!/usr/bin/env python
"""
Sim 17 — L-V34-HLAB, night 2: does EZH2 inhibition de-repress HLA-B selectively?

CONTEXT
-------
Night 4 (Sim 14) found, unanticipated, that in ENCODE A673 replicated-peak data the
*HLA-B* locus carries H3K27me3 (promoter 0.588 / body 0.652) with zero H3K4me3 and zero
H3K27ac, while *HLA-A* and *HLA-C* carry active marks and no H3K27me3. That was ONE line,
ONE assay, ONE lab, and it was a control panel, not the experiment — hence confidence 0.60
and status EXPLORING. `simulation-output/leads-register.md` named the required second night:
a DIFFERENT DATA LAYER, specifically "primary-tumour H3K27me3 or an EZH2i-treatment
expression series showing HLA-B rising, rather than a second cell-line ChIP track."

This script runs that named move. It is independent of night 4 on:
  * DATA      — GSE285015 (RDES, SKES1) and GSE291134 (CUT&RUN), neither used on night 4
  * METHOD    — perturbation RNA-seq and CUT&RUN, vs ENCODE ChIP-seq peak calls
  * DIRECTION — a FUNCTIONAL PREDICTION that can fail. A chromatin mark is an observation;
                "removing the writer raises the transcript" is a falsifiable consequence.

KILL CRITERIA — PRE-REGISTERED, STATED BEFORE FIRST EXECUTION (mandate item 3)
-----------------------------------------------------------------------------
K-H1  ALLELE-SELECTIVITY — the central test, and the one that can kill the lead.
      The lead predicts HLA-B is held down by PRC2 while HLA-A and HLA-C are not.
      KILL if, under tazemetostat, HLA-B does NOT rise, OR rises no more than HLA-A and
      HLA-C (i.e. log2FC(HLA-B) <= max(log2FC(HLA-A), log2FC(HLA-C))) in BOTH cell lines.
      A pan-class-I rise is NOT support: it would mean an interferon-like global effect,
      not allele-selective de-repression, and the lead would be reduced to a generic
      "EZH2i raises MHC-I" claim the literature already carries.

K-H2  DRUG-ACTION CONTROL — ADEQUACY OUTRANKS SIGNIFICANCE (the night-4 branch-order lesson).
      Canonical PRC2/H3K27me3 target genes (HOX clusters, CDKN2A, and a curated PRC2 target
      set) must move under tazemetostat in the expected direction. If they do not, the
      experiment has no dynamic range and K-H1 CANNOT BE EVALUATED. In that case the result
      is reported as NOT TESTABLE, never as a negative. This branch is evaluated FIRST and
      its outcome gates K-H1.

K-H3  ORTHOGONAL-ASSAY REPLICATION — is the ENCODE call itself real?
      KILL if an independent lab's CUT&RUN H3K27me3 in A673 shows no signal over HLA-B
      while reproducing H3K27me3 at known positive loci. That would make the night-4
      observation a peak-calling artefact rather than a finding.

K-H4  LOCUS-LEVEL ARTEFACT (carried verbatim from the night-4 row).
      KILL if H3K27me3 is present over HLA-A, HLA-B and HLA-C equally in the orthogonal
      assay: that is an MHC-region mapping artefact, not allele-selective repression.

K-H5  PHARMACOLOGICAL SPECIFICITY.
      If entinostat (HDAC inhibitor, same experiment, same lines) raises HLA-B as much as
      tazemetostat does, the effect is not PRC2-specific and the V3->V4 bridge does not
      belong to the EZH2 node in particular. This WOUNDS rather than kills: it reassigns
      the mechanism, it does not refute the de-repressibility.

WHAT THIS CANNOT SHOW
---------------------
Transcript is not surface peptide-MHC. Nothing here measures presentation. Cell lines are
not this patient's tumour, and the CD44-high persister bias (PMID 42925917) applies to any
cell-line conclusion in this repo. RDES and SKES1 are EWSR1::FLI1 Ewing lines (P1 on the
docs/10 Directness ladder under Era-B weighting, NOT P0 — there is no P0 anchor).

Research simulation / hypothesis generation only. Not medical advice, not a diagnosis,
not a testing or treatment recommendation.
"""
from __future__ import annotations

import gzip
import json
import math
import os
import sys
import time
from collections import defaultdict

import numpy as np
import pandas as pd
import requests
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
ENSEMBL = "https://rest.ensembl.org"
UA = {"User-Agent": "research-client/1.0", "Content-Type": "application/json"}

# ---------------------------------------------------------------- gene panel
CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
# Antigen-presentation machinery, as the "is this a pathway effect or a locus effect" contrast
APM = ["B2M", "TAP1", "TAP2", "TAPBP", "NLRC5", "PSMB8", "PSMB9"]
NONCLASSICAL = ["HLA-E", "HLA-F", "HLA-G"]
NK_LIGANDS = ["ULBP1", "ULBP2", "ULBP3", "MICA", "MICB", "RAET1E", "PVR", "NECTIN2"]
# Canonical PRC2 / H3K27me3 targets -> the K-H2 drug-action control
PRC2_TARGETS = [
    "HOXA9", "HOXA10", "HOXA11", "HOXD10", "HOXD11", "HOXD13",
    "CDKN2A", "CDKN1C", "GATA4", "GATA6", "WT1", "PAX3", "MYT1", "NEUROD1",
]
# Interferon-response genes -> distinguishes viral-mimicry/IFN from direct de-repression
IFN = ["STAT1", "IRF1", "IFIT1", "ISG15", "MX1", "OAS1", "DDX58", "IFIH1", "CGAS", "TMEM173"]
HOUSEKEEPING = ["ACTB", "GAPDH", "TBP", "RPLP0", "PPIA"]
OTHER = ["SLFN11", "EZH2", "EED", "SUZ12", "CD99", "GPX4", "CDK4", "CCND1"]

PANEL = CLASS_I + APM + NONCLASSICAL + NK_LIGANDS + PRC2_TARGETS + IFN + HOUSEKEEPING + OTHER


def log(msg: str) -> None:
    print(msg, flush=True)


# ---------------------------------------------------------------- Ensembl map
def ensembl_transcripts(symbols: list[str]) -> dict[str, dict]:
    """symbol -> {gene_id, chrom, start, end, transcripts:[ENST...]} from the live
    Ensembl REST API. No local gene model is assumed or invented."""
    cache = os.path.join(DATA, "ensembl_symbol_transcripts.json")
    if os.path.exists(cache):
        return json.load(open(cache))
    out: dict[str, dict] = {}
    for sym in symbols:
        try:
            r = requests.get(
                f"{ENSEMBL}/lookup/symbol/homo_sapiens/{sym}",
                params={"expand": 1, "content-type": "application/json"},
                headers=UA, timeout=45,
            )
            if r.status_code != 200:
                log(f"  [ensembl] {sym}: HTTP {r.status_code} — SKIPPED (no value invented)")
                continue
            j = r.json()
            out[sym] = {
                "gene_id": j.get("id"),
                "chrom": str(j.get("seq_region_name")),
                "start": int(j.get("start")),
                "end": int(j.get("end")),
                "strand": int(j.get("strand", 1)),
                "biotype": j.get("biotype"),
                "transcripts": [t["id"] for t in j.get("Transcript", [])],
            }
        except Exception as e:  # pragma: no cover - network
            log(f"  [ensembl] {sym}: ERROR {str(e)[:80]} — SKIPPED")
        time.sleep(0.08)
    json.dump(out, open(cache, "w"), indent=1)
    return out


# ---------------------------------------------------------------- part A
def part_a_ezh2i_rnaseq(tmap: dict[str, dict]) -> dict:
    """GSE285015: RDES + SKES1, DMSO / entinostat / tazemetostat / both, 3 reps each.
    Transcript-level counts -> gene level by summing the gene's Ensembl transcripts."""
    path = os.path.join(DATA, "GSE285015_isoform_counts.txt.gz")
    df = pd.read_csv(path, sep="\t")
    df["tx"] = df["Transcript"].astype(str).str.split(".").str[0]
    df = df.set_index("tx").drop(columns=["Transcript"])
    log(f"  counts: {df.shape[0]} transcripts x {df.shape[1]} samples")

    tx2gene: dict[str, str] = {}
    for sym, meta in tmap.items():
        for t in meta["transcripts"]:
            tx2gene[t.split(".")[0]] = sym

    # --- library-size normalisation on the FULL matrix (CPM), before subsetting
    lib = df.sum(axis=0)
    cpm = df.divide(lib, axis=1) * 1e6
    log("  library sizes (counts, millions): "
        + ", ".join(f"{c.split('_RNA')[0]}={lib[c]/1e6:.2f}" for c in list(df.columns)[:4]) + " ...")

    present = {s: [t for t in m["transcripts"] if t.split(".")[0] in cpm.index]
               for s, m in tmap.items()}
    gene_cpm = pd.DataFrame(
        {s: cpm.loc[[t.split(".")[0] for t in txs]].sum(axis=0)
         for s, txs in present.items() if txs}
    ).T
    missing = [s for s, txs in present.items() if not txs]
    if missing:
        log(f"  [!] no transcript of these symbols is in the matrix: {missing}")

    conds = {"DMSO": "DMSO", "Ent": "entinostat", "Taz": "tazemetostat", "TE": "taz+ent"}
    lines = ["RDES", "SKES1"]
    rows = []
    for line in lines:
        ctrl_cols = [c for c in gene_cpm.columns if c.startswith(f"{line}_DMSO_")]
        for cond in ["Ent", "Taz", "TE"]:
            tr_cols = [c for c in gene_cpm.columns if c.startswith(f"{line}_{cond}_")]
            for g in gene_cpm.index:
                a = gene_cpm.loc[g, ctrl_cols].astype(float).values
                b = gene_cpm.loc[g, tr_cols].astype(float).values
                l2 = math.log2((b.mean() + 1.0) / (a.mean() + 1.0))
                try:
                    t, p = stats.ttest_ind(b, a, equal_var=False)
                except Exception:
                    t, p = float("nan"), float("nan")
                rows.append({
                    "line": line, "treatment": conds[cond], "gene": g,
                    "cpm_ctrl": round(float(a.mean()), 3), "cpm_treated": round(float(b.mean()), 3),
                    "log2FC": round(l2, 4),
                    "p_welch": float(p) if p == p else None,
                    "n_ctrl": len(a), "n_treated": len(b),
                })
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(HERE, "ezh2i_panel_log2fc.csv"), index=False)

    # ---- K-H2 FIRST: did the drug do anything to canonical PRC2 targets?
    prc2 = res[(res.treatment == "tazemetostat") & (res.gene.isin(PRC2_TARGETS))]
    adequacy = {}
    for line in lines:
        sub = prc2[prc2.line == line]
        up = sub[sub.log2FC > 0.5]
        expressed = sub[(sub.cpm_ctrl > 1) | (sub.cpm_treated > 1)]
        adequacy[line] = {
            "prc2_targets_tested": int(len(sub)),
            "prc2_targets_expressed_either_arm": int(len(expressed)),
            "prc2_targets_up_gt_0.5_log2": int(len(up)),
            "prc2_targets_up_names": sorted(up.gene.tolist()),
            "median_log2FC_prc2_targets": round(float(sub.log2FC.median()), 4),
            "median_log2FC_housekeeping": round(float(
                res[(res.treatment == "tazemetostat") & (res.line == line)
                    & (res.gene.isin(HOUSEKEEPING))].log2FC.median()), 4),
        }
    k_h2_pass = all(a["prc2_targets_up_gt_0.5_log2"] >= 2 for a in adequacy.values())

    # ---- K-H1: allele selectivity (only meaningful if K-H2 passed)
    sel = {}
    for line in lines:
        for cond in ["tazemetostat", "taz+ent", "entinostat"]:
            sub = res[(res.line == line) & (res.treatment == cond) & (res.gene.isin(CLASS_I))]
            d = {r.gene: {"log2FC": r.log2FC, "cpm_ctrl": r.cpm_ctrl,
                          "cpm_treated": r.cpm_treated, "p": r.p_welch}
                 for r in sub.itertuples()}
            if len(d) == 3:
                b = d["HLA-B"]["log2FC"]
                ac = max(d["HLA-A"]["log2FC"], d["HLA-C"]["log2FC"])
                d["_HLA-B_selective"] = bool(b > ac and b > 0)
                d["_margin_B_minus_maxAC"] = round(b - ac, 4)
            sel[f"{line}|{cond}"] = d

    taz_keys = [f"{l}|tazemetostat" for l in lines]
    k_h1_fires = all(not sel[k].get("_HLA-B_selective", False) for k in taz_keys)

    return {
        "dataset": "GSE285015",
        "design": "RDES + SKES1 Ewing lines x {DMSO, entinostat, tazemetostat, taz+ent} x 3 reps",
        "n_transcripts": int(df.shape[0]), "n_samples": int(df.shape[1]),
        "K_H2_drug_action_control": adequacy,
        "K_H2_pass": bool(k_h2_pass),
        "class_I_selectivity": sel,
        "K_H1_fires": bool(k_h1_fires) if k_h2_pass else None,
        "K_H1_evaluable": bool(k_h2_pass),
        "genes_missing_from_matrix": missing,
    }


# ---------------------------------------------------------------- part B
def _bed_coverage(intervals, chrom, start, end):
    """bp of `intervals` (list of (chrom,s,e[,score])) overlapping [start,end]."""
    tot = 0
    for c, s, e in intervals:
        if c != chrom:
            continue
        lo, hi = max(s, start), min(e, end)
        if hi > lo:
            tot += hi - lo
    return tot


def part_b_orthogonal_cutrun(tmap: dict[str, dict]) -> dict:
    """GSE291134 — A673 H3K27me3/H3K4me3/H3K27ac CUT&RUN (MACS2 peaks), independent lab and
    assay. K-H3 (does HLA-B carry the mark at all) and K-H4 (is it locus-level)."""
    import tarfile

    tar_path = os.path.join(DATA, "GSE291134_macs2_peak_files.tar.gz")
    if not os.path.exists(tar_path):
        return {"status": "NOT RUN", "reason": "peak archive not downloaded"}

    want_marks = ("H3K27me3", "H3K4me3", "H3K27ac", "IgG")
    per_sample: dict[str, list] = defaultdict(list)
    with tarfile.open(tar_path, "r:gz") as tf:
        names = [n for n in tf.getnames() if n.endswith((".narrowPeak", ".broadPeak", ".bed"))]
        log(f"  archive holds {len(names)} peak files")
        keep = [n for n in names if any(m in n for m in want_marks)
                and ("A673" in n or "A2.2" in n)]
        log(f"  using {len(keep)} A673/A2.2 peak files")
        for n in keep:
            f = tf.extractfile(n)
            if f is None:
                continue
            for line in f.read().decode("utf8", "replace").splitlines():
                if not line or line.startswith(("#", "track")):
                    continue
                p = line.split("\t")
                try:
                    per_sample[os.path.basename(n)].append(
                        (p[0].replace("chr", ""), int(p[1]), int(p[2])))
                except (ValueError, IndexError):
                    continue

    # Score the FULL expression panel, not a 12-gene subset: C3's stratification test is
    # otherwise underpowered by construction (3 marked vs 6 unmarked hits the floor of the
    # Mann-Whitney null at p = 0.0119 before any data is seen).
    panel = PANEL
    rows = []
    for samp, iv in per_sample.items():
        mark = next((m for m in want_marks if m in samp), "?")
        for g in panel:
            if g not in tmap:
                continue
            m = tmap[g]
            glen = m["end"] - m["start"]
            tss = m["start"] if m["strand"] == 1 else m["end"]
            prom = _bed_coverage(iv, m["chrom"], tss - 2000, tss + 2000) / 4000.0
            body = _bed_coverage(iv, m["chrom"], m["start"], m["end"]) / max(glen, 1)
            rows.append({"sample": samp, "mark": mark, "gene": g,
                         "promoter_frac": round(prom, 4), "body_frac": round(body, 4),
                         "n_peaks_in_sample": len(iv)})
    if not rows:
        return {"status": "NOT RUN", "reason": "no A673/A2.2 peak files matched"}
    bed = pd.DataFrame(rows)
    bed.to_csv(os.path.join(HERE, "cutrun_a673_peak_coverage.csv"), index=False)

    k27 = bed[bed["mark"] == "H3K27me3"]
    summary = (k27.groupby("gene")[["promoter_frac", "body_frac"]]
               .agg(["mean", "max", "count"]).round(4))
    classI = {g: {"promoter_mean": float(k27[k27.gene == g].promoter_frac.mean()),
                  "body_mean": float(k27[k27.gene == g].body_frac.mean()),
                  "n_samples": int((k27.gene == g).sum())}
              for g in CLASS_I if (k27.gene == g).any()}

    k_h3 = k_h4 = None
    if len(classI) == 3:
        b = classI["HLA-B"]["body_mean"]
        a, c = classI["HLA-A"]["body_mean"], classI["HLA-C"]["body_mean"]
        pos_ok = float(k27[k27.gene.isin(["HOXD13", "HOXA9", "CDKN2A"])].body_frac.max() or 0) > 0
        k_h3 = bool(b <= 0.0 and pos_ok)           # no mark over HLA-B while controls work
        k_h4 = bool(min(a, b, c) > 0 and (max(a, b, c) - min(a, b, c)) < 0.1)  # all equal
    return {
        "dataset": "GSE291134",
        "assay": "CUT&RUN (MACS2 peaks), independent lab, same line as ENCODE A673",
        "samples_used": sorted(per_sample.keys()),
        "class_I_H3K27me3": classI,
        "per_gene_summary": json.loads(summary.to_json()),
        "K_H3_fires": k_h3, "K_H4_fires": k_h4,
    }


# ---------------------------------------------------------------- part C
def part_c_alternative_explanations(tmap: dict[str, dict]) -> dict:
    """The red-team pass. Part A's HLA-B rise is only interesting if it is not explained by
    something duller. Three alternatives are tested, each of which would demote the lead:

      C1  BASELINE HEADROOM — a gene starting near zero has more log2 room to move. If
          log2FC across the panel is predicted by baseline CPM, and HLA-B sits ON that
          trend, the "selectivity" is an artefact of where HLA-B starts, not of chromatin.
      C2  INTERFERON MEDIATION — EZH2 inhibition is known to trigger viral mimicry. If the
          IFN module rises, class-I induction may be an indirect, IFN-driven pathway effect
          and not de-repression of the HLA-B locus. Class-I genes are IFN targets.
      C3  CHROMATIN-STATE STRATIFICATION — the one test that *links* Part B to Part A:
          does A673 H3K27me3 status predict the tazemetostat response of the same gene in
          two DIFFERENT lines? If marked and unmarked genes respond alike, Part B explains
          nothing about Part A.
    """
    res = pd.read_csv(os.path.join(HERE, "ezh2i_panel_log2fc.csv"))
    cov = pd.read_csv(os.path.join(HERE, "cutrun_a673_peak_coverage.csv"))
    out: dict = {}

    # ---- C1 baseline headroom
    c1 = {}
    for line in ["RDES", "SKES1"]:
        sub = res[(res.line == line) & (res.treatment == "tazemetostat")].copy()
        sub = sub[(sub.cpm_ctrl > 0.1) | (sub.cpm_treated > 0.1)]
        x = np.log2(sub.cpm_ctrl.values + 1.0)
        y = sub.log2FC.values
        sl, ic, r, p, se = stats.linregress(x, y)
        pred = ic + sl * np.log2(sub.set_index("gene").loc["HLA-B", "cpm_ctrl"] + 1.0)
        obs = float(sub.set_index("gene").loc["HLA-B", "log2FC"])
        resid = y - (ic + sl * x)
        sd = float(resid.std(ddof=2))
        c1[line] = {
            "n_genes": int(len(sub)),
            "slope_log2FC_vs_log2_baseline": round(float(sl), 4),
            "r": round(float(r), 4), "p": float(p),
            "HLA-B_predicted_log2FC_from_baseline": round(float(pred), 4),
            "HLA-B_observed_log2FC": round(obs, 4),
            "HLA-B_residual_z": round((obs - float(pred)) / sd, 3) if sd > 0 else None,
            "residual_sd": round(sd, 4),
            "HLA-B_residual_rank_of_n": int(
                (resid > (obs - float(pred))).sum() + 1),
        }
    out["C1_baseline_headroom"] = c1

    # ---- C2 interferon mediation
    c2 = {}
    for line in ["RDES", "SKES1"]:
        sub = res[(res.line == line) & (res.treatment == "tazemetostat")].set_index("gene")
        ifn_present = [g for g in IFN if g in sub.index]
        apm_present = [g for g in APM if g in sub.index]
        c2[line] = {
            "ifn_genes": {g: float(sub.loc[g, "log2FC"]) for g in ifn_present},
            "median_log2FC_IFN": round(float(sub.loc[ifn_present, "log2FC"].median()), 4),
            "n_IFN_up_gt_0.5": int((sub.loc[ifn_present, "log2FC"] > 0.5).sum()),
            "apm_genes": {g: float(sub.loc[g, "log2FC"]) for g in apm_present},
            "median_log2FC_APM": round(float(sub.loc[apm_present, "log2FC"].median()), 4),
            "median_log2FC_housekeeping": round(float(
                sub.loc[[g for g in HOUSEKEEPING if g in sub.index], "log2FC"].median()), 4),
            "HLA-B_log2FC": float(sub.loc["HLA-B", "log2FC"]),
            "nonclassical": {g: float(sub.loc[g, "log2FC"])
                             for g in NONCLASSICAL if g in sub.index},
            "nk_ligands": {g: float(sub.loc[g, "log2FC"])
                           for g in NK_LIGANDS if g in sub.index},
        }
    out["C2_interferon_mediation"] = c2

    # ---- C3 chromatin-state stratification (links Part B to Part A)
    k27 = (cov[cov["mark"] == "H3K27me3"].groupby("gene")[["promoter_frac", "body_frac"]]
           .mean())
    marked = k27[(k27.promoter_frac > 0.2) | (k27.body_frac > 0.2)].index.tolist()
    unmarked = k27[(k27.promoter_frac <= 0.05) & (k27.body_frac <= 0.05)].index.tolist()
    c3 = {"marked_genes_A673": marked, "unmarked_genes_A673": unmarked}
    for line in ["RDES", "SKES1"]:
        sub = res[(res.line == line) & (res.treatment == "tazemetostat")].set_index("gene")
        m = [g for g in marked if g in sub.index]
        u = [g for g in unmarked if g in sub.index]
        mv = sub.loc[m, "log2FC"].astype(float).values
        uv = sub.loc[u, "log2FC"].astype(float).values
        try:
            U, p = stats.mannwhitneyu(mv, uv, alternative="greater")
        except Exception:
            U, p = float("nan"), float("nan")
        c3[line] = {
            "marked_n": len(m), "marked_median_log2FC": round(float(np.median(mv)), 4),
            "marked_values": {g: float(sub.loc[g, "log2FC"]) for g in m},
            "unmarked_n": len(u), "unmarked_median_log2FC": round(float(np.median(uv)), 4),
            "unmarked_values": {g: float(sub.loc[g, "log2FC"]) for g in u},
            "mannwhitney_U": float(U), "p_one_sided_marked_greater": float(p),
        }
    out["C3_chromatin_state_stratification"] = c3
    return out


# ---------------------------------------------------------------- part D
def part_d_generality(tmap: dict[str, dict]) -> dict:
    """Two generality checks. NEITHER is a third independent night; they test whether the
    night-4 + Part-A/B picture is peculiar to one line.

      D1  SECOND ROUND-CELL LINE, ACTIVE MARKS. ENCODE has no H3K27me3 for SK-N-MC (night 4
          established A673 is the only round-cell line with it), but it does have H3K4me3
          and H3K27ac. A repressed locus should be depleted of BOTH. This cannot show
          H3K27me3 and is not claimed to; it tests the *silenced-state* half in a second line.
      D2  CROSS-LINE EXPRESSION PHENOTYPE. Is HLA-B the lowest-expressed classical class-I
          gene across round-cell lines generally, or only in A673? Uses DepMap 24Q4, the
          SAME accession as night 4 and Sim 02 -> explicitly NOT independent data; it is a
          generality check only, and it inherits the CD44-high persister bias (PMID 42925917)
          that applies to every DepMap-derived statement in this repo.
    """
    out: dict = {}
    n4 = os.path.join(os.path.dirname(HERE), "14-ezh2-slfn11-chromatin-axis", "data")

    # ---- D1 SK-N-MC active marks
    d1: dict = {}
    import gzip as _gz
    for mark, fn in [("H3K27ac", "SK-N-MC_H3K27ac_ENCFF490ICV.bed.gz"),
                     ("H3K4me3", "SK-N-MC_H3K4me3_ENCFF163LYZ.bed.gz")]:
        p = os.path.join(n4, fn)
        if not os.path.exists(p):
            d1[mark] = {"status": "NOT RUN", "reason": f"{fn} not cached"}
            continue
        iv = []
        with _gz.open(p, "rt") as f:
            for line in f:
                q = line.split("\t")
                try:
                    iv.append((q[0].replace("chr", ""), int(q[1]), int(q[2])))
                except (ValueError, IndexError):
                    continue
        per = {}
        for g in CLASS_I + ["HLA-E", "B2M", "TAP1", "ULBP1", "ACTB", "GAPDH"]:
            if g not in tmap:
                continue
            m = tmap[g]
            tss = m["start"] if m["strand"] == 1 else m["end"]
            per[g] = round(_bed_coverage(iv, m["chrom"], tss - 2000, tss + 2000) / 4000.0, 4)
        d1[mark] = {"n_peaks": len(iv), "promoter_frac": per}
    if all(isinstance(v, dict) and "promoter_frac" in v for v in d1.values()):
        k4 = d1["H3K4me3"]["promoter_frac"]
        k27ac = d1["H3K27ac"]["promoter_frac"]
        d1["_verdict"] = {
            "HLA-B_depleted_of_both": bool(k4.get("HLA-B", 1) < 0.05 and k27ac.get("HLA-B", 1) < 0.05),
            "HLA-A_active": bool(k4.get("HLA-A", 0) > 0.05 or k27ac.get("HLA-A", 0) > 0.05),
            "HLA-C_active": bool(k4.get("HLA-C", 0) > 0.05 or k27ac.get("HLA-C", 0) > 0.05),
            "positive_controls_active": bool(k4.get("ACTB", 0) > 0.05 and k4.get("GAPDH", 0) > 0.05),
        }
    out["D1_sknmc_active_marks"] = d1

    # ---- D2 DepMap cross-line class-I expression
    expr_p = os.path.join(n4, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")
    model_p = os.path.join(n4, "Model.csv")
    if not (os.path.exists(expr_p) and os.path.exists(model_p)):
        out["D2_depmap_classI"] = {"status": "NOT RUN", "reason": "DepMap not cached"}
        return out
    model = pd.read_csv(model_p, low_memory=False)
    sub = model[model["OncotreeSubtype"].astype(str).str.contains(
        "Ewing|Round Cell|Desmoplastic|Rhabdoid", case=False, na=False)]
    round_ids = set(sub["ModelID"])
    hdr = pd.read_csv(expr_p, nrows=0).columns.tolist()
    cols = {}
    for g in CLASS_I + ["HLA-E", "B2M", "NLRC5", "TAP1"]:
        hit = [c for c in hdr if c.split(" (")[0] == g]
        if hit:
            cols[g] = hit[0]
    expr = pd.read_csv(expr_p, usecols=[hdr[0]] + list(cols.values()), low_memory=False)
    expr = expr.rename(columns={hdr[0]: "ModelID", **{v: k for k, v in cols.items()}})
    expr = expr.set_index("ModelID")
    rc = expr[expr.index.isin(round_ids)].dropna(how="all")
    pan = expr.dropna(how="all")
    res = {"n_round_cell_lines": int(len(rc)), "n_pan_cancer_lines": int(len(pan)),
           "round_cell_subtypes": sorted(set(sub["OncotreeSubtype"].astype(str)))}
    for g in cols:
        res[g] = {
            "round_cell_median_log2TPM1": round(float(rc[g].median()), 3),
            "pan_cancer_median_log2TPM1": round(float(pan[g].median()), 3),
            "round_cell_pct_of_pan_distribution": round(
                float(stats.percentileofscore(pan[g].dropna(), rc[g].median())), 1),
        }
    lowest = rc[CLASS_I].idxmin(axis=1).value_counts().to_dict()
    res["lowest_classical_classI_per_line_counts"] = {k: int(v) for k, v in lowest.items()}
    res["fraction_of_lines_where_HLA-B_is_lowest"] = round(
        float(lowest.get("HLA-B", 0)) / max(len(rc), 1), 3)
    # pan-cancer comparator for the same statistic
    lowest_pan = pan[CLASS_I].dropna().idxmin(axis=1).value_counts().to_dict()
    res["pan_cancer_lowest_classI_counts"] = {k: int(v) for k, v in lowest_pan.items()}
    res["pan_cancer_fraction_HLA-B_lowest"] = round(
        float(lowest_pan.get("HLA-B", 0)) / max(sum(lowest_pan.values()), 1), 3)
    out["D2_depmap_classI"] = res
    return out


def main() -> int:
    log("Sim 17 — L-V34-HLAB night 2. Kill criteria K-H1..K-H5 are in this file's docstring,")
    log("fixed before first execution. K-H2 (assay adequacy) is evaluated BEFORE K-H1.\n")

    log("[0] Ensembl gene models (live REST)")
    tmap = ensembl_transcripts(PANEL)
    log(f"  resolved {len(tmap)}/{len(PANEL)} symbols\n")

    log("[A] GSE285015 — tazemetostat / entinostat in RDES + SKES1")
    a = part_a_ezh2i_rnaseq(tmap)

    log("\n[B] GSE291134 — orthogonal CUT&RUN H3K27me3 in A673")
    b = part_b_orthogonal_cutrun(tmap)

    log("\n[C] Alternative explanations (red-team pass)")
    c = part_c_alternative_explanations(tmap)

    log("\n[D] Generality checks (NOT a third independent night)")
    d = part_d_generality(tmap)

    out = {"sim": 17, "lead": "L-V34-HLAB", "night": 5, "date": "2026-12-21",
           "part_A_ezh2i_rnaseq": a, "part_B_orthogonal_cutrun": b,
           "part_C_alternative_explanations": c,
           "part_D_generality": d}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    log("\nwrote results.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
