#!/usr/bin/env python3
"""
Sim 27 — ENPP1: is the CD38-independent route a lead, and WHICH substrate?
===========================================================================

Night 9 of the nightly research lane (2026-12-24). Lead under test:
`L-RC-ENPP1`, opened on night 8 at confidence 0.60 — *an adenosine-generating
ectoenzyme route IS assembled in this tumour and it is CD38-INDEPENDENT, running
ENPP1 (tumour) -> ENTPD1 (myeloid/stromal) -> NT5E (CAF/endothelium)*.

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not medical advice, not a
diagnosis, not a testing or treatment recommendation. The unit of analysis is a
disease phenotype, not a person (SCOPE.md, ADR-0028). Nothing here is a
statement about any individual's regimen, and no dose appears anywhere.

WHY THIS LANE
-------------
`L-RC-ENPP1` is the best new fusion-agnostic thread night 8 opened, and it came
out of CORRECTING a kill criterion rather than from a hypothesis. Night 8 named
the first move verbatim: *"is ENPP1 a dependency in round-cell lines (DepMap
gene effect)?"* and flagged that **ENPP1-inhibitor status is perishable and was
NOT verified**.

This sim does that, and three things night 8 did not ask:

1. **Lineage specificity.** Night 7 put *ENPP1* at the 82.7th pan-cancer
   percentile, which is not high. The check that was decisive for *KMO* on night
   8 — round-cell vs OTHER SARCOMA vs pan-cancer — has never been run for ENPP1.
2. **The receiver side.** An adenosine-generating route with no adenosine
   receptor on the infiltrate generates a signal nobody receives. This is the
   `K-25-D1` "no entry step" argument applied at the other end of the pathway.
3. **WHICH SUBSTRATE.** ENPP1's best-evidenced immuno-oncology role is not
   ATP->AMP at all: it is hydrolysis of extracellular 2'3'-cGAMP, blunting STING
   activation in the microenvironment. That reading requires the cGAS-STING
   machinery to be present and producing cGAMP. **The lead as written assumes
   the adenosine reading and never tested the alternative.** If the STING
   machinery is intact and the adenosine receivers are absent, the lead is RIGHT
   ABOUT THE ENZYME AND WRONG ABOUT THE MECHANISM — which is a different and
   more interesting outcome than either confirmation or a kill.

PRE-REGISTERED ASYMMETRY — stated before the run, because this lane keeps
writing criteria that can only fail in one direction and then reading them as
though they were two-sided (nights 5, 7 and 8 each recorded one).

    **K-27-C1 IS NOT A KILL CRITERION AND IS NOT WRITTEN AS ONE.** An ectoenzyme
    acting on extracellular substrate in the microenvironment has NO REASON to
    be a cell-autonomous dependency in a monoculture CRISPR screen. "Not a
    dependency" is the EXPECTED result and refutes nothing. It is recorded as a
    one-directional informativeness test: if ENPP1 IS a dependency that is
    surprising and strong; if it is not, nothing follows. Writing it as a kill
    would manufacture a refutation out of an experimental design.

PRE-REGISTERED KILL CRITERIA — fixed before first execution
============================================================
Evaluation order fixed; adequacy gates FIRST (the Sim 14 branch-order rule).

K-27-A0  ADEQUACY, FIRST (DepMap merge). The round-cell *KMO* median must
         reproduce Sim 25's 4.822 log2(TPM+1) to within 0.01, and the round-cell
         line count must be 27. If it does not, the merge is different and
         nothing downstream is comparable to nights 7-8.

K-27-A1  ADEQUACY, FIRST (single cell). Reproduce Sim 24's compartment counts
         and its *ENPP1* tumour detection fraction (63.8%) to within 0.5
         percentage points. Different numbers mean a different cell set.

K-27-B1  LINEAGE SPECIFICITY — the check that was decisive for *KMO*.
         *ENPP1* is NOT round-cell-specific: its round-cell median fails to
         exceed BOTH the other-sarcoma median and the pan-cancer median by at
         least 1.0 log2(TPM+1), OR the Mann-Whitney p against other sarcoma is
         >= 0.05. If it fires, the "assembled in THIS tumour" framing loses its
         lineage claim and becomes a statement about solid tumours generally.
         **Effect size AND p-value are both in the criterion** (night 8's lesson
         3: four badly-specified thresholds in four nights, two of them
         p-value-only or effect-size-only).

K-27-C1  (NOT A KILL — see the asymmetry above.) Is *ENPP1* a dependency?
         Informative only if round-cell mean gene effect <= -0.30 AND at least
         a third of lines fall below -0.5.

K-27-D1  THE RECEIVER SIDE — a genuine two-sided kill. The adenosine receptors
         *ADORA1*, *ADORA2A*, *ADORA2B*, *ADORA3* are absent from the
         tumour-infiltrating immune compartment: none reaches 5% detection in T
         or myeloid cells. If it fires, the route as written terminates in a
         signal with no receiver in this tissue and the adenosine reading is
         dead regardless of how well the enzymes assemble.
         **POWER DISCLOSURE WRITTEN IN ADVANCE (night 8's K-24-A1 lesson): the
         blood compartment of the same series is used as the sensitivity anchor,
         and it is computed BEFORE the criterion is read.** If a receptor is
         also undetected in blood monocytes, where it is certainly expressed,
         then this protocol cannot see it and the verdict is "below the
         detection floor", NOT "absent".

K-27-E1  THE ALTERNATIVE SUBSTRATE — also two-sided. The cGAS-STING machinery
         (*CGAS*, *STING1*, *IFI16*, *TBK1*, *IRF3*) is at floor in the tumour
         cells: fewer than 2 of the 5 reach 10% detection. If it fires, the
         cGAMP-hydrolase reading has no substrate-generating machinery either,
         and BOTH mechanisms for ENPP1 in this tumour are unsupported — i.e.
         the enzyme is present and does not have a demonstrable job.

K-27-F1  THE OBLIGATE-PARACRINE PROBLEM. *ENPP1* and *NT5E* are expressed in
         DIFFERENT compartments (night 8: ENPP1 63.8% tumour, NT5E 36.9%
         fibroblast / 13.2% endothelium, tumour low). F1 fires if fewer than 2%
         of cells of ANY single compartment co-detect *ENPP1* and *NT5E*,
         establishing that no single cell can complete ATP -> adenosine alone.
         **This is not a refutation of the route; it is a tractability
         statement** — an obligately paracrine, three-compartment chain is
         harder to interrupt and harder to assay than a cell-autonomous one, and
         the register should carry that rather than imply a clean axis.

WHAT THIS SIM CANNOT DO, STATED IN ADVANCE
------------------------------------------
* **No metabolite is measured anywhere.** No ATP, AMP, adenosine, NAD+, ADPR,
  cGAMP or kynurenine. Transcript, gene effect and drug response only — the same
  standing limitation as nights 7 and 8.
* Transcript is not surface protein and not enzyme activity. An ectoenzyme's
  function depends on surface localisation and on substrate availability,
  neither of which is observable here.
* Every tumour in GSE277083 and all but three lines in DepMap's round-cell set
  are **Ewing / EWSR1::ETS — P1, and this case has NO P0 anchor.**
* Dissociation-protocol bias in sarcoma single-cell data is published
  (`GSE200529`); compartment fractions inherit it.
* n = 7 patients. Seven is not a cohort.
"""

import gzip
import json
import os
import sys
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)
DEPMAP = os.path.join(os.path.dirname(HERE), "14-ezh2-slfn11-chromatin-axis", "data")
SC = os.path.join(os.path.dirname(HERE), "24-roundcell-singlecell-cd38", "data")

ROUND_CELL_SUBTYPES = ["Ewing Sarcoma", "CIC-DUX4 Sarcoma"]
SARCOMA_LINEAGES = ["Soft Tissue", "Bone"]
FLOOR = 1.0  # log2(TPM+1), the convention nights 7-8 used

ECTO = ["ENPP1", "ENTPD1", "NT5E", "CD38", "BST1", "ENPP3", "ALPL"]
ADORA = ["ADORA1", "ADORA2A", "ADORA2B", "ADORA3"]
STING_AXIS = ["CGAS", "STING1", "IFI16", "TBK1", "IRF3"]
IFN_READOUT = ["IFIT1", "ISG15", "MX1", "CXCL10", "IFNB1"]
CONTROLS = ["PTPRC", "NKX2-2", "ACTB", "GAPDH", "COL1A1", "PECAM1", "CD68",
            "CD3E", "LYZ", "EPCAM"]
PANEL = sorted(set(ECTO + ADORA + STING_AXIS + IFN_READOUT + CONTROLS + ["KMO"]))

verdict = {"sim": 27, "date": "2026-12-24", "criteria": {}, "notes": []}


def log(m):
    print(m, flush=True)


def need(p):
    if not os.path.exists(p):
        sys.exit(f"FATAL: required input missing: {p}")
    return p


def load_meta(path):
    with gzip.open(path, "rt") as fh:
        meta = pd.read_csv(fh, sep="\t", low_memory=False)
    return meta.set_index("Cell")


def load_panel_counts(path, panel):
    keep = {}
    with gzip.open(path, "rt") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        cells = header[1:]
        want = set(panel)
        total = np.zeros(len(cells), dtype=np.float64)
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            vals = np.asarray(parts[1:], dtype=np.float64)
            total += vals
            if parts[0] in want:
                keep[parts[0]] = vals
    return pd.DataFrame(keep, index=cells), pd.Series(total, index=cells)


log("=" * 78)
log("Sim 27 — ENPP1 in round-cell sarcoma: dependency, specificity, substrate")
log("=" * 78)

# ===========================================================================
# PART A — adequacy gates, BOTH evaluated first
# ===========================================================================
log("\n" + "=" * 78)
log("PART A — ADEQUACY GATES (evaluated FIRST, both data layers)")
log("=" * 78)

models = pd.read_csv(need(os.path.join(DEPMAP, "Model.csv")), low_memory=False)
expr = pd.read_csv(need(os.path.join(
    DEPMAP, "OmicsExpressionProteinCodingGenesTPMLogp1.csv")), index_col=0)
expr.columns = [c.split(" (")[0] for c in expr.columns]
mod = models.set_index("ModelID")
e = expr.join(mod[["OncotreeSubtype", "OncotreeLineage", "StrippedCellLineName"]],
              how="inner")
rc_mask = e["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
n_rc = int(rc_mask.sum())
kmo_med = float(e.loc[rc_mask, "KMO"].median())
a0_pass = abs(kmo_med - 4.822) < 0.01 and n_rc == 27
log(f"  DepMap expression: {e.shape[0]} lines; round-cell lines = {n_rc}")
log(f"  round-cell KMO median = {kmo_med:.4f} (Sim 25: 4.822)")
log(f"  K-27-A0: {'PASSES' if a0_pass else 'FAILS'}")
verdict["criteria"]["K-27-A0"] = {
    "statement": "DepMap merge reproduces Sim 25 (round-cell KMO 4.822, n=27)",
    "kmo_median": round(kmo_med, 4), "n_round_cell": n_rc,
    "outcome": "PASSES" if a0_pass else "FAILS"}
if not a0_pass:
    sys.exit("FATAL: DepMap merge does not reproduce Sim 25 — "
             "nothing downstream is comparable. Stopping per branch order.")

meta_p = load_meta(need(os.path.join(SC, "GSE277083_cell_metadata_primary.txt.gz")))
mat_p, tot_p = load_panel_counts(
    need(os.path.join(SC, "GSE277083_counts_matrix_primary.txt.gz")), PANEL)
meta_p = meta_p.loc[meta_p.index.intersection(mat_p.index)]
mat_p = mat_p.loc[meta_p.index]
comp_counts = meta_p["Broad.Cell.Type"].value_counts().to_dict()
tum_cells = meta_p.index[meta_p["Broad.Cell.Type"] == "Ewing sarcoma"]
enpp1_tum = float((mat_p.loc[tum_cells, "ENPP1"] > 0).mean() * 100)
a1_pass = (len(meta_p) == 6228 and abs(enpp1_tum - 63.8) <= 0.5)
log(f"\n  GSE277083 primary: {len(meta_p)} cells (Sim 24: 6228)")
log(f"  compartments: {comp_counts}")
log(f"  ENPP1 detection in tumour cells = {enpp1_tum:.2f}% (Sim 24: 63.8%)")
log(f"  K-27-A1: {'PASSES' if a1_pass else 'FAILS'}")
verdict["criteria"]["K-27-A1"] = {
    "statement": ("single-cell merge reproduces Sim 24 (6228 cells, ENPP1 tumour "
                  "detection 63.8% +/- 0.5pp)"),
    "n_cells": int(len(meta_p)), "enpp1_tumour_pct": round(enpp1_tum, 3),
    "compartments": comp_counts,
    "outcome": "PASSES" if a1_pass else "FAILS"}
if not a1_pass:
    sys.exit("FATAL: single-cell merge does not reproduce Sim 24. Stopping.")

# ===========================================================================
# PART B — lineage specificity, the check that was decisive for KMO
# ===========================================================================
log("\n" + "=" * 78)
log("PART B — K-27-B1  is *ENPP1* ROUND-CELL-specific, or just a solid-tumour gene?")
log("=" * 78)
other_sarc = e["OncotreeLineage"].isin(SARCOMA_LINEAGES) & ~rc_mask
non_sarc = ~e["OncotreeLineage"].isin(SARCOMA_LINEAGES)
log(f"  cohorts: round-cell {int(rc_mask.sum())} | other sarcoma "
    f"{int(other_sarc.sum())} | non-sarcoma {int(non_sarc.sum())}")

partB = {}
for g in ECTO + ["KMO"]:
    if g not in e.columns:
        log(f"  [warn] {g} absent from DepMap expression")
        continue
    rc_v = e.loc[rc_mask, g].dropna()
    os_v = e.loc[other_sarc, g].dropna()
    ns_v = e.loc[non_sarc, g].dropna()
    u_os = stats.mannwhitneyu(rc_v, os_v, alternative="two-sided")
    u_ns = stats.mannwhitneyu(rc_v, ns_v, alternative="two-sided")
    pct = float(stats.percentileofscore(e[g].dropna(), rc_v.median()))
    partB[g] = {"roundcell_median": round(float(rc_v.median()), 4),
                "other_sarcoma_median": round(float(os_v.median()), 4),
                "nonsarcoma_median": round(float(ns_v.median()), 4),
                "p_vs_other_sarcoma": float(u_os.pvalue),
                "p_vs_nonsarcoma": float(u_ns.pvalue),
                "pan_percentile_of_rc_median": round(pct, 2),
                "n_rc_above_other_sarc_median": int(
                    (rc_v > float(os_v.median())).sum()),
                "n_other_sarc_above_rc_median": int(
                    (os_v > float(rc_v.median())).sum()),
                "n_other_sarc": int(len(os_v))}
    log(f"  {g:8s} RC {partB[g]['roundcell_median']:7.3f} | otherSarc "
        f"{partB[g]['other_sarcoma_median']:7.3f} (p={u_os.pvalue:.2e}) | nonSarc "
        f"{partB[g]['nonsarcoma_median']:7.3f} (p={u_ns.pvalue:.2e}) | pan pct "
        f"{pct:5.1f} | otherSarc lines above RC median: "
        f"{partB[g]['n_other_sarc_above_rc_median']}/{partB[g]['n_other_sarc']}")

b = partB["ENPP1"]
delta_os = b["roundcell_median"] - b["other_sarcoma_median"]
delta_ns = b["roundcell_median"] - b["nonsarcoma_median"]
b1_fires = not (delta_os >= 1.0 and delta_ns >= 1.0
                and b["p_vs_other_sarcoma"] < 0.05)
log(f"\n  ENPP1 delta vs other sarcoma = {delta_os:+.4f}, vs non-sarcoma = "
    f"{delta_ns:+.4f}, p(other sarcoma) = {b['p_vs_other_sarcoma']:.4g}")
log(f"  (criterion needs BOTH deltas >= 1.0 log2 AND p < 0.05 to NOT fire)")
log(f"  K-27-B1: {'FIRES' if b1_fires else 'does NOT fire'}")
verdict["criteria"]["K-27-B1"] = {
    "statement": ("ENPP1 is not round-cell-specific: round-cell median fails to "
                  "exceed BOTH comparators by >= 1.0 log2 OR p vs other sarcoma "
                  ">= 0.05"),
    "per_gene": partB,
    "enpp1_delta_vs_other_sarcoma": round(delta_os, 4),
    "enpp1_delta_vs_nonsarcoma": round(delta_ns, 4),
    "outcome": "FIRES" if b1_fires else "does NOT fire"}

# ===========================================================================
# PART C — dependency. NOT a kill criterion. See the asymmetry note above.
# ===========================================================================
log("\n" + "=" * 78)
log("PART C — K-27-C1  is *ENPP1* a DEPENDENCY?  (NOT A KILL CRITERION)")
log("=" * 78)
ge = pd.read_csv(need(os.path.join(DEPMAP, "CRISPRGeneEffect.csv")), index_col=0)
ge.columns = [c.split(" (")[0] for c in ge.columns]
g2 = ge.join(mod[["OncotreeSubtype", "OncotreeLineage"]], how="inner")
rc_g = g2["OncotreeSubtype"].isin(ROUND_CELL_SUBTYPES)
log(f"  CRISPRGeneEffect: {g2.shape[0]} lines; round-cell = {int(rc_g.sum())}")

# method control first: a pan-essential must be strongly negative, a known
# non-expressed olfactory receptor must sit at ~0.
for ctrl, expect in (("RPL13A", "strongly negative"), ("POLR2A", "strongly negative"),
                     ("OR2T1", "~0")):
    if ctrl in g2.columns:
        log(f"  [method control] {ctrl:8s} pan mean {g2[ctrl].mean():+7.4f} "
            f"(expected {expect})")

partC = {}
for g in ECTO + ADORA:
    if g not in g2.columns:
        log(f"  [warn] {g} absent from CRISPRGeneEffect")
        continue
    rv = g2.loc[rc_g, g].dropna()
    pv = g2.loc[~rc_g, g].dropna()
    u = stats.mannwhitneyu(rv, pv, alternative="two-sided")
    below = int((rv < -0.5).sum())
    partC[g] = {"roundcell_mean": round(float(rv.mean()), 4),
                "pan_mean": round(float(pv.mean()), 4),
                "p": float(u.pvalue), "n_below_minus_0_5": below,
                "n_roundcell": int(len(rv))}
    log(f"  {g:8s} round-cell mean gene effect {rv.mean():+7.4f} | pan "
        f"{pv.mean():+7.4f} | p = {u.pvalue:.4g} | lines < -0.5: {below}/{len(rv)}")

c = partC.get("ENPP1", {})
c1_informative = bool(c and c["roundcell_mean"] <= -0.30
                      and c["n_below_minus_0_5"] >= c["n_roundcell"] / 3)
log(f"\n  K-27-C1: {'INFORMATIVE (ENPP1 IS a dependency — surprising)' if c1_informative else 'NOT INFORMATIVE — ENPP1 is not a dependency, which is the EXPECTED result for an extracellular ectoenzyme in monoculture and refutes NOTHING'}")
verdict["criteria"]["K-27-C1"] = {
    "statement": ("one-directional informativeness test, NOT a kill: ENPP1 is a "
                  "dependency if round-cell mean <= -0.30 and >= 1/3 of lines < -0.5"),
    "asymmetry_declared_before_run": ("'not a dependency' is the EXPECTED result "
                                      "for an extracellular ectoenzyme in a "
                                      "monoculture CRISPR screen and refutes nothing"),
    "per_gene": partC,
    "outcome": ("INFORMATIVE — ENPP1 is a dependency" if c1_informative
                else "NOT INFORMATIVE — no dependency, as expected; refutes nothing")}

# ===========================================================================
# PART D — the receiver side, with the power anchor computed FIRST
# ===========================================================================
log("\n" + "=" * 78)
log("PART D — K-27-D1  is there an ADENOSINE RECEIVER in the infiltrate?")
log("=" * 78)
log("  POWER ANCHOR COMPUTED FIRST (night 8's K-24-A1 lesson), from the matched")
log("  blood compartment of the same series, before the criterion is read.")

meta_b = load_meta(need(os.path.join(SC, "GSE277083_cell_metadata_blood.txt.gz")))
mat_b, tot_b = load_panel_counts(
    need(os.path.join(SC, "GSE277083_counts_matrix_blood.txt.gz")), PANEL)
meta_b = meta_b.loc[meta_b.index.intersection(mat_b.index)]
mat_b = mat_b.loc[meta_b.index]
log(f"  blood: {len(meta_b)} cells, compartments "
    f"{meta_b['Broad.Cell.Type'].value_counts().to_dict()}")


def det(mat, meta, compartment, gene):
    cells = meta.index[meta["Broad.Cell.Type"] == compartment]
    if len(cells) == 0 or gene not in mat.columns:
        return float("nan"), 0
    return float((mat.loc[cells, gene] > 0).mean() * 100), int(len(cells))


anchor = {}
log("\n  --- blood sensitivity anchor (detection %, matched patients) ---")
for g in ADORA + ["ENPP1", "NT5E", "ENTPD1", "CD38"]:
    row = {}
    for cmpt in ["Monocyte", "T", "B", "Dendritic"]:
        v, n = det(mat_b, meta_b, cmpt, g)
        row[cmpt] = None if v != v else round(v, 3)
    anchor[g] = row
    log(f"  {g:9s} " + "  ".join(
        f"{k} {('nan' if row[k] is None else f'{row[k]:6.2f}')}" for k in row))

log("\n  --- tumour-infiltrating compartments (detection %) ---")
tumour_side = {}
for g in ADORA + ["ENPP1", "NT5E", "ENTPD1", "CD38"]:
    row = {}
    for cmpt in ["Ewing sarcoma", "T", "Myeloid", "Fibroblast", "Endothelial",
                 "B", "Osteoclast"]:
        v, n = det(mat_p, meta_p, cmpt, g)
        row[cmpt] = None if v != v else round(v, 3)
    tumour_side[g] = row
    log(f"  {g:9s} " + "  ".join(
        f"{k[:5]} {('nan' if row[k] is None else f'{row[k]:6.2f}')}" for k in row))

adora_hit = {g: max([v for v in (tumour_side[g].get("T"),
                                 tumour_side[g].get("Myeloid")) if v is not None]
                    or [0.0]) for g in ADORA}
d1_fires = all(v < 5.0 for v in adora_hit.values())
# power disclosure, evaluated and printed regardless of the verdict
blind = [g for g in ADORA
         if (anchor[g].get("Monocyte") or 0) < 1.0 and (anchor[g].get("T") or 0) < 1.0]
log(f"\n  best immune-compartment detection per receptor: "
    + ", ".join(f"{g} {adora_hit[g]:.2f}%" for g in ADORA))
log(f"  K-27-D1: {'FIRES' if d1_fires else 'does NOT fire'}")
if blind:
    log(f"  *** POWER DISCLOSURE: {blind} are ALSO at/below 1% in blood monocytes")
    log(f"      and blood T cells, where they are certainly expressed. For those")
    log(f"      genes this protocol CANNOT distinguish absence from insensitivity.")
    log(f"      Read the verdict as 'below the detection floor', NOT 'absent'.")
verdict["criteria"]["K-27-D1"] = {
    "statement": ("no adenosine receptor (ADORA1/2A/2B/3) reaches 5% detection in "
                  "tumour-infiltrating T or myeloid cells"),
    "blood_sensitivity_anchor_computed_first": anchor,
    "tumour_compartment_detection": tumour_side,
    "best_immune_detection_pct": {g: round(v, 3) for g, v in adora_hit.items()},
    "outcome": "FIRES" if d1_fires else "does NOT fire",
    "power_disclosure": (f"{blind} are also <1% in blood monocytes and blood T "
                         f"cells; for these genes the protocol cannot distinguish "
                         f"absence from insensitivity" if blind
                         else "all four receptors detectable somewhere in blood; "
                              "the assay can see them")}

# ===========================================================================
# PART E — the alternative substrate: cGAS-STING
# ===========================================================================
log("\n" + "=" * 78)
log("PART E — K-27-E1  is the cGAS-STING machinery present in the tumour cells?")
log("=" * 78)
sting = {}
for g in STING_AXIS + IFN_READOUT:
    v, n = det(mat_p, meta_p, "Ewing sarcoma", g)
    vb, _ = det(mat_b, meta_b, "Monocyte", g)
    sting[g] = {"tumour_pct": None if v != v else round(v, 3),
                "blood_monocyte_pct": None if vb != vb else round(vb, 3)}
    log(f"  {g:9s} tumour {('nan' if v != v else f'{v:6.2f}')}%   "
        f"blood-monocyte anchor {('nan' if vb != vb else f'{vb:6.2f}')}%")
n_present = sum(1 for g in STING_AXIS
                if (sting[g]["tumour_pct"] or 0) >= 10.0)
e1_fires = n_present < 2
log(f"\n  cGAS-STING components >= 10% detection in tumour cells: "
    f"{n_present}/{len(STING_AXIS)}")
log(f"  K-27-E1: {'FIRES' if e1_fires else 'does NOT fire'}")
verdict["criteria"]["K-27-E1"] = {
    "statement": ("cGAS-STING machinery is at floor in tumour cells: fewer than 2 "
                  "of CGAS/STING1/IFI16/TBK1/IRF3 reach 10% detection"),
    "detection": sting, "n_present": n_present,
    "outcome": "FIRES" if e1_fires else "does NOT fire"}

# ===========================================================================
# PART F — the obligate-paracrine problem
# ===========================================================================
log("\n" + "=" * 78)
log("PART F — K-27-F1  can ANY single cell complete ATP -> adenosine on its own?")
log("=" * 78)
cooc = {}
for cmpt in ["Ewing sarcoma", "T", "Myeloid", "Fibroblast", "Endothelial"]:
    cells = meta_p.index[meta_p["Broad.Cell.Type"] == cmpt]
    if len(cells) == 0:
        continue
    sub = mat_p.loc[cells]
    both = float(((sub["ENPP1"] > 0) & (sub["NT5E"] > 0)).mean() * 100)
    triple = float(((sub["ENPP1"] > 0) & (sub["NT5E"] > 0)
                    & (sub["ENTPD1"] > 0)).mean() * 100)
    cooc[cmpt] = {"n_cells": int(len(cells)),
                  "ENPP1_and_NT5E_pct": round(both, 3),
                  "ENPP1_and_NT5E_and_ENTPD1_pct": round(triple, 3),
                  "ENPP1_pct": round(float((sub["ENPP1"] > 0).mean() * 100), 3),
                  "NT5E_pct": round(float((sub["NT5E"] > 0).mean() * 100), 3)}
    log(f"  {cmpt:14s} n={len(cells):5d}  ENPP1 {cooc[cmpt]['ENPP1_pct']:6.2f}%  "
        f"NT5E {cooc[cmpt]['NT5E_pct']:6.2f}%  BOTH {both:6.2f}%  "
        f"ALL THREE {triple:6.2f}%")
best = max((v["ENPP1_and_NT5E_pct"] for v in cooc.values()), default=0.0)
f1_fires = best < 2.0
log(f"\n  highest single-compartment ENPP1+NT5E co-detection = {best:.2f}%")
log(f"  K-27-F1: {'FIRES' if f1_fires else 'does NOT fire'}")
verdict["criteria"]["K-27-F1"] = {
    "statement": ("fewer than 2% of cells in ANY single compartment co-detect "
                  "ENPP1 and NT5E, i.e. no single cell can complete "
                  "ATP -> adenosine alone"),
    "per_compartment": cooc, "best_codetection_pct": round(best, 3),
    "outcome": "FIRES" if f1_fires else "does NOT fire",
    "note": ("this is a TRACTABILITY statement, not a refutation of the route: an "
             "obligately paracrine three-compartment chain is harder to interrupt "
             "and harder to assay than a cell-autonomous one")}

with open(os.path.join(DATA, "sim27_verdict.json"), "w") as fh:
    json.dump(verdict, fh, indent=1)

log("\n" + "=" * 78)
log("SUMMARY OF PRE-REGISTERED CRITERIA")
log("=" * 78)
for k, v in verdict["criteria"].items():
    log(f"  {k}: {v['outcome']}")
log("\n  wrote data/sim27_verdict.json")
log("  Research simulation only. Not medical advice, not a diagnosis.")
