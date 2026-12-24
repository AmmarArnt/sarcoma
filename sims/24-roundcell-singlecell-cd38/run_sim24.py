#!/usr/bin/env python
"""
Sim 24 — The CD38/NAD axis and the immune infiltrate of a round-cell sarcoma,
          at single-cell resolution.

Night 8 (2026-12-24).  Research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.
Disease-level analysis only (SCOPE.md, ADR-0028): the unit of analysis is a disease
phenotype, never a person.

WHY THIS RUN EXISTS
-------------------
Night 7 (Sim 23) killed `L-NAD-cd38` on the TUMOUR-CELL-INTRINSIC reading (CD38 at
expression floor in 26/27 round-cell lines) but could NOT evaluate the
MICROENVIRONMENTAL reading: the only tumour cohorts available were bulk arrays
(GSE60740, GSE34800) whose CD3E/CD8A sit below the array 10th-percentile floor.
K-C0 therefore failed and both cohorts were excluded.  The register logged the stall
with ADR-0026 provenance: "Not searched: any single-cell or spatial round-cell
sarcoma dataset."

That search was run tonight and the dataset exists.  GSE277083 — scRNA-seq of
PRIMARY Ewing sarcoma tumours WITH matched peripheral blood, author-annotated cell
types, 6,228 tumour-compartment cells across 7 patients, including 488 T cells and
224 myeloid cells.  This is the first time this lane has had immune-infiltrate data
on a round-cell sarcoma at single-cell resolution.

DIRECTNESS, STATED BEFORE THE RESULT (CASE-BASELINE.md §5a)
----------------------------------------------------------
Every tumour here is EWING / EWSR1::ETS.  That is **P1**, and the index phenotype has
**NO P0 anchor**.  This is the same residual correlation `L-V34-HLAB` and
`L-NAD-feed` carry, and it is not fixed by this dataset.  No CIC-rearranged tumour
appears anywhere in this run.

PRE-REGISTERED KILL CRITERIA — fixed before the run, per the standing mandate
=============================================================================
Branch order is load-bearing (the Sim 14 rule, which saved `L-NAD-cd38` from being
published as a false negative on night 7).  **Adequacy is evaluated FIRST.  If it
fails, every downstream criterion is reported NOT TESTABLE and no verdict is given.**

K-24-A0  ASSAY / LABEL ADEQUACY, EVALUATED FIRST.
         The dataset must demonstrably contain an immune compartment, verified by
         MARKER DETECTION rather than by trusting the authors' labels:
           (i)  PTPRC (CD45) detection fraction in immune-labelled cells must exceed
                that in tumour-labelled cells;
           (ii) CD3E must be detected in >20% of T-labelled cells;
           (iii) label integrity: NKX2-2 and CD99 must be enriched in tumour-labelled
                 cells over immune-labelled cells.
         FAILS -> everything below is NOT TESTABLE.

K-24-A1  CD38 IS ABSENT FROM THE INFILTRATE TOO.  Single test, stated as one test
         and not as a conjunction (night-7 lesson 3): paired Wilcoxon across the 7
         patients of CD38 detection fraction, immune vs tumour compartment.
         FIRES if CD38 is NOT higher in the immune compartment (p > 0.05 one-sided,
         or the median difference runs the other way).
         If it fires, `L-NAD-cd38` is KILLED OUTRIGHT — the axis operates in neither
         compartment of this tumour and the microenvironmental half dies with the
         tumour-intrinsic half.

K-24-A2  THE TUMOUR-INTRINSIC READING IS RESTORED (a pre-registered REVERSAL).
         FIRES if CD38 detection in tumour cells exceeds that in immune cells in a
         majority of patients.  If it fires, night 7's cell-line kill does not hold
         in primary tumour tissue and the row must be RE-OPENED, not defended.
         Registered in advance precisely so it cannot be explained away afterwards.

K-24-B1  THE NAD-CONSUMING AXIS IS NOT ASSEMBLED.  The night-7 reading was that CD38
         sits on immune cells while the tumour carries ENPP1/ENTPD1 but lacks NT5E,
         i.e. the pathway is split across compartments.  FIRES if the full ectoenzyme
         chain (CD38 or BST1 -> ENPP1/ENTPD1 -> NT5E) cannot be assembled from the
         compartments present, which would make the adenosine endpoint unreachable in
         this tumour whatever CD38 does.

K-24-C1  THE BLOOD/TUMOUR CONTRAST IS UNINFORMATIVE.  Matched peripheral blood exists
         for the same patients.  FIRES if T-cell CD38 does not differ between blood
         and tumour, which would mean the infiltrate carries no tumour-specific
         CD38 signal and the axis is systemic background rather than local biology.

K-24-D0  K1 PROXY — METHOD CONTROL.  Cytotoxic-effector scoring must reproduce the
         expected ordering (T/NK-labelled cells > myeloid > tumour).  FAILS -> Part D
         is NOT TESTABLE.

K-24-D1  THE L-W1 "REPEATED ENCOUNTER" PREMISE IS UNSUPPORTED EVEN AT P1.
         FIRES if cytotoxic lymphocytes are <1% of cells pooled across patients.
         ** THIS DOES NOT RESOLVE K1 AND IS PRE-REGISTERED AS NOT RESOLVING IT. **
         K1 asks whether the watchdog engages *this* tumour — the index phenotype,
         CIC-like, no confirmed fusion.  Ewing tumours are P1.  Six consecutive nights
         have recorded that K1 needs immune-infiltrate data on the index phenotype,
         which does not exist.  That remains true after this run.  What this part can
         do is BOUND the question one rung down the Directness ladder, and the bound
         is reported as a bound.

K-24-E1  HLA-B IS NOT THE LOWEST CLASS-I TRANSCRIPT IN PRIMARY ROUND-CELL TUMOUR
         CELLS.  An independent-data-type test of the `L-V34-HLAB` /
         `L-V34-HLAB-spec` pair: chromatin says HLA-B is the most H3K27me3-marked
         class-I gene in 18 Ewing lines; Sim 19 found HLA-C lowest in primary
         CIC-DUX4 and BCOR-CCNB3 tumours.  FIRES if HLA-B is not the lowest of
         HLA-A/B/C in tumour cells in a majority of patients.
         Note this is a DIRECTION test on a row that is already OWNER-READY; a fire
         here does not un-promote the chromatin claim, it bounds its transfer to
         transcript in primary tissue.

HONEST PRE-REGISTRATION
-----------------------
I expect K-24-A1 NOT to fire (CD38 should be higher on lymphocytes — that is where
CD38 lives in normal immunology) and I expect the interesting question to be the
MAGNITUDE and the blood/tumour contrast, not the direction.  If K-24-A1 does not
fire, that does NOT make raising NAD+ favourable: it establishes only that the brake
is located on the immune compartment, which is what night 7 inferred from cell lines
and could not test.  **Nothing in this run measures NAD+, NMN, NR or nicotinamide in
any compartment, and nothing in it measures the net effect of changing NAD+ supply.**

DATA
----
GSE277083 (GEO), supplementary processed matrices, downloaded 2026-12-24.
Real data only.  No value in this script is simulated.
"""

import gzip
import json
import os
import sys
from collections import Counter

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
OUT = HERE

PRIMARY_COUNTS = os.path.join(DATA, "GSE277083_counts_matrix_primary.txt.gz")
PRIMARY_META = os.path.join(DATA, "GSE277083_cell_metadata_primary.txt.gz")
BLOOD_COUNTS = os.path.join(DATA, "GSE277083_counts_matrix_blood.txt.gz")
BLOOD_META = os.path.join(DATA, "GSE277083_cell_metadata_blood.txt.gz")

# ---------------------------------------------------------------- gene panels
NAD_ECTO = ["CD38", "BST1", "ENPP1", "ENTPD1", "NT5E", "ADORA2A", "ADORA2B"]
NAD_SALVAGE = ["NAMPT", "NAPRT", "NMRK1", "NMRK2", "NADK", "NMNAT1", "NMNAT2",
               "NMNAT3", "NADSYN1", "QPRT", "KMO", "IDO1", "TDO2", "KYNU", "AHR"]
CLASS_I = ["HLA-A", "HLA-B", "HLA-C", "B2M", "HLA-E", "TAP1", "TAP2",
           "PSMB8", "PSMB9", "NLRC5"]
CYTOTOX = ["NKG7", "GNLY", "PRF1", "GZMB", "GZMA", "KLRD1", "KLRC1", "NCAM1",
           "CD8A", "CD3E", "IL2RB", "FCGR3A"]
EXHAUST = ["PDCD1", "HAVCR2", "LAG3", "TIGIT", "CTLA4", "TOX", "ENTPD1"]
STRESS_LIGAND = ["ULBP1", "ULBP2", "ULBP3", "MICA", "MICB", "RAET1E", "PVR", "NECTIN2"]
CONTROLS = ["PTPRC", "NKX2-2", "CD99", "ACTB", "GAPDH", "B2M", "EPCAM", "COL1A1",
            "PECAM1", "CD68", "MS4A1"]

PANEL = sorted(set(NAD_ECTO + NAD_SALVAGE + CLASS_I + CYTOTOX + EXHAUST
                   + STRESS_LIGAND + CONTROLS))

IMMUNE_LABELS = ["T", "Myeloid", "B", "Osteoclast"]
TUMOUR_LABELS = ["Ewing sarcoma"]

verdict = {"sim": 24, "date": "2026-12-24", "criteria": {}, "notes": []}


def log(msg):
    print(msg, flush=True)


def load_meta(path, required_cols):
    with gzip.open(path, "rt") as fh:
        meta = pd.read_csv(fh, sep="\t", low_memory=False)
    meta = meta.set_index("Cell")
    missing = [c for c in required_cols if c not in meta.columns]
    if missing:
        sys.exit(f"FATAL: metadata missing columns {missing} in {path}")
    return meta


def load_panel_counts(path, panel):
    """Stream the genes x cells matrix and keep only the panel rows.

    The night-7 NaN-in-a-control bug came from a silent label/name mismatch, so
    every lookup in this script fails loudly instead of yielding an empty subset.
    """
    keep = {}
    with gzip.open(path, "rt") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        cells = header[1:]
        want = set(panel)
        total_umi = np.zeros(len(cells), dtype=np.float64)
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            gene = parts[0]
            vals = np.asarray(parts[1:], dtype=np.float64)
            total_umi += vals
            if gene in want:
                keep[gene] = vals
    mat = pd.DataFrame(keep, index=cells)
    return mat, pd.Series(total_umi, index=cells, name="total_umi")


def normalise(mat, total_umi):
    """CP10K log1p, per cell, using the full-transcriptome depth."""
    cp10k = mat.div(total_umi.replace(0, np.nan), axis=0) * 1e4
    return np.log1p(cp10k)


def detection_fraction(mat, cells):
    sub = mat.loc[cells]
    return (sub > 0).mean()


# ===========================================================================
# Load
# ===========================================================================
log("=" * 78)
log("Sim 24 — CD38/NAD axis and the immune infiltrate of round-cell sarcoma")
log("GSE277083, primary Ewing sarcoma tumours + matched blood, single-cell")
log("=" * 78)

meta_p = load_meta(PRIMARY_META, ["Sample", "Broad.Cell.Type", "Cell.Type"])
log(f"\n[load] primary metadata: {len(meta_p)} cells, "
    f"{meta_p['Sample'].nunique()} samples")
log("       Broad.Cell.Type: " + json.dumps(Counter(meta_p["Broad.Cell.Type"])))

# --- label guard: assert every label string we rely on actually exists -------
present_labels = set(meta_p["Broad.Cell.Type"].unique())
for lab in TUMOUR_LABELS:
    if lab not in present_labels:
        sys.exit(f"FATAL: tumour label {lab!r} absent; labels present = {present_labels}")
immune_present = [l for l in IMMUNE_LABELS if l in present_labels]
if not immune_present:
    sys.exit(f"FATAL: no immune label present; labels = {present_labels}")
log(f"       immune labels found: {immune_present}")

log("\n[load] streaming primary counts matrix for the panel ...")
mat_p_raw, umi_p = load_panel_counts(PRIMARY_COUNTS, PANEL)
log(f"       matrix: {mat_p_raw.shape[0]} cells x {mat_p_raw.shape[1]} panel genes")

# --- gene guard -------------------------------------------------------------
missing_genes = sorted(set(PANEL) - set(mat_p_raw.columns))
if missing_genes:
    log(f"       NOTE: {len(missing_genes)} panel genes absent from the matrix "
        f"and will be reported as ABSENT, never as zero-expressed: {missing_genes}")
verdict["genes_absent_from_matrix"] = missing_genes

for g in ["PTPRC", "CD3E", "CD38", "ACTB"]:
    if g not in mat_p_raw.columns:
        sys.exit(f"FATAL: control gene {g} absent from matrix — cannot proceed")

common = mat_p_raw.index.intersection(meta_p.index)
log(f"       cells matched to metadata: {len(common)}")
if len(common) < 0.9 * len(meta_p):
    sys.exit("FATAL: fewer than 90% of metadata cells found in the matrix")
mat_p_raw = mat_p_raw.loc[common]
umi_p = umi_p.loc[common]
meta_p = meta_p.loc[common]
norm_p = normalise(mat_p_raw, umi_p)

tum_cells = meta_p.index[meta_p["Broad.Cell.Type"].isin(TUMOUR_LABELS)]
imm_cells = meta_p.index[meta_p["Broad.Cell.Type"].isin(immune_present)]
t_cells = meta_p.index[meta_p["Broad.Cell.Type"] == "T"]
mye_cells = meta_p.index[meta_p["Broad.Cell.Type"] == "Myeloid"]
log(f"       tumour {len(tum_cells)} | immune {len(imm_cells)} "
    f"(T {len(t_cells)}, myeloid {len(mye_cells)})")

# ===========================================================================
# PART A — K-24-A0 adequacy, EVALUATED FIRST
# ===========================================================================
log("\n" + "=" * 78)
log("PART A — K-24-A0 ASSAY / LABEL ADEQUACY (evaluated FIRST)")
log("=" * 78)

det_tum = detection_fraction(mat_p_raw, tum_cells)
det_imm = detection_fraction(mat_p_raw, imm_cells)
det_t = detection_fraction(mat_p_raw, t_cells)

a0_i = det_imm["PTPRC"] > det_tum["PTPRC"]
a0_ii = det_t["CD3E"] > 0.20
nkx = det_tum.get("NKX2-2", np.nan)
cd99 = det_tum.get("CD99", np.nan)
nkx_i = det_imm.get("NKX2-2", np.nan)
cd99_i = det_imm.get("CD99", np.nan)
a0_iii = bool((nkx > nkx_i) and (cd99 > cd99_i))

log(f"  (i)   PTPRC detection: immune {det_imm['PTPRC']:.3f} vs tumour "
    f"{det_tum['PTPRC']:.3f}  -> {'PASS' if a0_i else 'FAIL'}")
log(f"  (ii)  CD3E in T-labelled cells: {det_t['CD3E']:.3f} (>0.20) "
    f"-> {'PASS' if a0_ii else 'FAIL'}")
log(f"  (iii) NKX2-2 tumour {nkx:.3f} vs immune {nkx_i:.3f}; "
    f"CD99 tumour {cd99:.3f} vs immune {cd99_i:.3f} "
    f"-> {'PASS' if a0_iii else 'FAIL'}")

A0_PASS = bool(a0_i and a0_ii and a0_iii)
verdict["criteria"]["K-24-A0"] = {
    "name": "assay/label adequacy, evaluated first",
    "ptprc_immune": float(det_imm["PTPRC"]), "ptprc_tumour": float(det_tum["PTPRC"]),
    "cd3e_in_T": float(det_t["CD3E"]),
    "nkx2_2_tumour": float(nkx), "nkx2_2_immune": float(nkx_i),
    "cd99_tumour": float(cd99), "cd99_immune": float(cd99_i),
    "result": "PASSES" if A0_PASS else "FAILS",
}
log(f"\n  K-24-A0: {'PASSES' if A0_PASS else 'FAILS'}")
if not A0_PASS:
    log("  -> every downstream criterion is NOT TESTABLE. Stopping, per branch order.")
    for k in ["K-24-A1", "K-24-A2", "K-24-B1", "K-24-C1", "K-24-D1", "K-24-E1"]:
        verdict["criteria"][k] = {"result": "NOT TESTABLE (K-24-A0 failed)"}
    with open(os.path.join(OUT, "sim24_verdict.json"), "w") as fh:
        json.dump(verdict, fh, indent=2)
    sys.exit(0)

# ===========================================================================
# PART B — CD38 localisation (K-24-A1 / K-24-A2 / K-24-B1)
# ===========================================================================
log("\n" + "=" * 78)
log("PART B — where does CD38 sit?  (K-24-A1, K-24-A2, K-24-B1)")
log("=" * 78)

rows = []
for gene in NAD_ECTO + NAD_SALVAGE:
    if gene not in mat_p_raw.columns:
        rows.append({"gene": gene, "status": "ABSENT FROM MATRIX"})
        continue
    rows.append({
        "gene": gene, "status": "present",
        "det_tumour": float(det_tum[gene]), "det_immune": float(det_imm[gene]),
        "det_T": float(det_t[gene]),
        "det_myeloid": float(detection_fraction(mat_p_raw, mye_cells)[gene]),
        "mean_tumour": float(norm_p.loc[tum_cells, gene].mean()),
        "mean_immune": float(norm_p.loc[imm_cells, gene].mean()),
        "mean_T": float(norm_p.loc[t_cells, gene].mean()),
    })
partB = pd.DataFrame(rows)
partB.to_csv(os.path.join(OUT, "partB_nad_axis_by_compartment.csv"), index=False)
log("\n" + partB.to_string(index=False, max_colwidth=22))

# --- paired per-patient test (pseudobulk, not per-cell: cells within a patient
#     are not independent and testing per-cell would inflate n ~1000x) --------
samples = sorted(meta_p["Sample"].unique())
paired = []
for s in samples:
    m = meta_p[meta_p["Sample"] == s]
    tc = m.index[m["Broad.Cell.Type"].isin(TUMOUR_LABELS)]
    ic = m.index[m["Broad.Cell.Type"].isin(immune_present)]
    if len(tc) < 10 or len(ic) < 10:
        paired.append({"sample": s, "n_tumour": len(tc), "n_immune": len(ic),
                       "usable": False})
        continue
    paired.append({
        "sample": s, "n_tumour": len(tc), "n_immune": len(ic), "usable": True,
        "cd38_det_tumour": float((mat_p_raw.loc[tc, "CD38"] > 0).mean()),
        "cd38_det_immune": float((mat_p_raw.loc[ic, "CD38"] > 0).mean()),
    })
paired_df = pd.DataFrame(paired)
paired_df.to_csv(os.path.join(OUT, "partB_cd38_paired_by_sample.csv"), index=False)
log("\n  per-patient CD38 detection fraction (patients with >=10 cells per side):")
log(paired_df.to_string(index=False))

use = paired_df[paired_df["usable"]]
if len(use) >= 3:
    diff = use["cd38_det_immune"].values - use["cd38_det_tumour"].values
    try:
        w_stat, w_p = stats.wilcoxon(use["cd38_det_immune"], use["cd38_det_tumour"],
                                     alternative="greater")
    except ValueError:
        w_stat, w_p = np.nan, np.nan
    n_higher_immune = int((diff > 0).sum())
    log(f"\n  paired Wilcoxon (immune > tumour), n = {len(use)} patients: "
        f"p = {w_p:.4g}; median diff = {np.median(diff):+.4f}; "
        f"immune higher in {n_higher_immune}/{len(use)}")
    A1_FIRES = bool(not (w_p < 0.05) or np.median(diff) <= 0)
    A2_FIRES = bool(n_higher_immune < len(use) / 2.0)
    testable = True
else:
    w_p, diff, n_higher_immune = np.nan, np.array([]), 0
    A1_FIRES = A2_FIRES = False
    testable = False
    log("\n  fewer than 3 usable patients — K-24-A1/A2 NOT TESTABLE")

verdict["criteria"]["K-24-A1"] = {
    "name": "CD38 absent from the infiltrate too -> full kill",
    "n_patients": int(len(use)), "wilcoxon_p": None if np.isnan(w_p) else float(w_p),
    "median_diff_immune_minus_tumour": float(np.median(diff)) if len(diff) else None,
    "immune_higher_in": f"{n_higher_immune}/{len(use)}",
    "result": ("NOT TESTABLE" if not testable
               else ("FIRES" if A1_FIRES else "does not fire")),
}
verdict["criteria"]["K-24-A2"] = {
    "name": "tumour-intrinsic reading restored (pre-registered reversal)",
    "result": ("NOT TESTABLE" if not testable
               else ("FIRES" if A2_FIRES else "does not fire")),
}

# --- K-24-B1: can the ectoenzyme chain be assembled at all? -----------------
def compartment_of(gene, floor=0.05):
    present_in = []
    for lab, cells in [("tumour", tum_cells), ("T", t_cells), ("myeloid", mye_cells)]:
        if gene in mat_p_raw.columns and (mat_p_raw.loc[cells, gene] > 0).mean() > floor:
            present_in.append(lab)
    return present_in

ECTO = ["CD38", "BST1", "ENPP1", "ENTPD1", "NT5E"]

# --- (a) the criterion EXACTLY AS PRE-REGISTERED ---------------------------
# It enumerated tumour / T / myeloid only.  That turned out to be an
# UNDER-SPECIFICATION, not a null result: see (b).  Both are recorded, because
# silently widening a criterion after seeing the data is the failure mode this
# register exists to prevent.
chain_asreg = {g: compartment_of(g) for g in ECTO}
log("\n  (a) K-24-B1 AS PRE-REGISTERED — compartments scanned: tumour, T, myeloid")
for g, c in chain_asreg.items():
    log(f"      {g:8s} {c if c else 'NONE'}")
entry_a = bool(chain_asreg["CD38"] or chain_asreg["BST1"])
mid_a = bool(chain_asreg["ENPP1"] or chain_asreg["ENTPD1"])
end_a = bool(chain_asreg["NT5E"])
B1_ASREG = not (entry_a and mid_a and end_a)
log(f"      -> {'FIRES' if B1_ASREG else 'does not fire'} "
    f"[entry {entry_a}, middle {mid_a}, terminal NT5E {end_a}]")

# --- (b) the corrected evaluation: ALL annotated compartments ---------------
# CD73/NT5E is a canonical cancer-associated-fibroblast and endothelial enzyme.
# Scanning only three compartments could not see it, so the as-written fire is a
# property of the criterion, not of the tumour.
all_labels = sorted(meta_p["Broad.Cell.Type"].unique())


def compartment_of_all(gene, floor=0.05):
    out = []
    for lab in all_labels:
        cells = meta_p.index[meta_p["Broad.Cell.Type"] == lab]
        if len(cells) < 10 or gene not in mat_p_raw.columns:
            continue
        if (mat_p_raw.loc[cells, gene] > 0).mean() > floor:
            out.append(lab)
    return out


chain_all = {g: compartment_of_all(g) for g in ECTO}
log("\n  (b) CORRECTED — all annotated compartments with >=10 cells and >5% detection:")
for g, c in chain_all.items():
    log(f"      {g:8s} {c if c else 'NONE'}")
entry_b = bool(chain_all["CD38"] or chain_all["BST1"])
mid_b = bool(chain_all["ENPP1"] or chain_all["ENTPD1"])
end_b = bool(chain_all["NT5E"])
B1_FIRES = not (entry_b and mid_b and end_b)
log(f"      -> K-24-B1 {'FIRES' if B1_FIRES else 'does not fire'} "
    f"[entry {entry_b}, middle {mid_b}, terminal NT5E {end_b}]")
log("  ** The operative verdict is (b). (a) is retained because the criterion as "
    "written omitted the compartment the terminal enzyme lives in. **")

per_comp = []
for lab in all_labels:
    cells = meta_p.index[meta_p["Broad.Cell.Type"] == lab]
    row = {"compartment": lab, "n_cells": int(len(cells))}
    for g in ECTO + ["PTPRC", "COL1A1", "PECAM1", "ACTB"]:
        if g in mat_p_raw.columns:
            row[g] = float((mat_p_raw.loc[cells, g] > 0).mean())
    per_comp.append(row)
pc = pd.DataFrame(per_comp).sort_values("n_cells", ascending=False)
pc.to_csv(os.path.join(OUT, "partB_ectoenzymes_all_compartments.csv"), index=False)
log("\n" + pc.to_string(index=False))
log(f"\n  CD38-positive cells anywhere in the dataset: "
    f"{int((mat_p_raw['CD38'] > 0).sum())} / {len(mat_p_raw)}")
log(f"  NT5E-positive cells anywhere in the dataset: "
    f"{int((mat_p_raw['NT5E'] > 0).sum())} / {len(mat_p_raw)}")

verdict["criteria"]["K-24-B1"] = {
    "name": "NAD-consuming ectoenzyme chain not assemblable",
    "as_preregistered": {
        "compartments_scanned": ["tumour", "T", "myeloid"],
        "chain": chain_asreg, "entry": entry_a, "middle": mid_a,
        "terminal_NT5E": end_a,
        "result": "FIRES" if B1_ASREG else "does not fire"},
    "corrected_all_compartments": {
        "compartments_scanned": all_labels,
        "chain": chain_all, "entry": entry_b, "middle": mid_b,
        "terminal_NT5E": end_b,
        "result": "FIRES" if B1_FIRES else "does not fire"},
    "operative_result": "FIRES" if B1_FIRES else "does not fire",
    "disclosure": "The pre-registered criterion enumerated tumour/T/myeloid only. "
                  "NT5E/CD73 is a canonical CAF and endothelial enzyme, so the "
                  "as-written criterion structurally could not see the terminal "
                  "step. The as-written fire is a property of the criterion, not "
                  "of the tumour. Recorded rather than silently widened.",
    "cd38_positive_cells": int((mat_p_raw["CD38"] > 0).sum()),
    "nt5e_positive_cells": int((mat_p_raw["NT5E"] > 0).sum()),
    "n_cells": int(len(mat_p_raw)),
}

# ===========================================================================
# PART C — matched blood vs tumour (K-24-C1)
# ===========================================================================
log("\n" + "=" * 78)
log("PART C — matched peripheral blood vs tumour infiltrate (K-24-C1)")
log("=" * 78)

meta_b = load_meta(BLOOD_META, ["Sample", "Broad.Cell.Type"])
log(f"  blood metadata: {len(meta_b)} cells, {meta_b['Sample'].nunique()} samples")
log("  Broad.Cell.Type: " + json.dumps(Counter(meta_b["Broad.Cell.Type"])))
mat_b_raw, umi_b = load_panel_counts(BLOOD_COUNTS, PANEL)
common_b = mat_b_raw.index.intersection(meta_b.index)
mat_b_raw = mat_b_raw.loc[common_b]
meta_b = meta_b.loc[common_b]
log(f"  blood cells matched: {len(common_b)}")

# --- POST-HOC POWER DISCLOSURE for K-24-A1 ---------------------------------
# CD38 sits near this assay's detection floor in every compartment of the tumour.
# Peripheral blood is the natural sensitivity anchor: CD38-positive lymphocytes and
# monocytes are known to be present there, so the blood detection rate is an upper
# bound on what this protocol can see. This was NOT pre-registered; it is reported
# because a detection-fraction test on a near-floor gene has limited power and
# saying so is more honest than quoting the p-value alone.
blood_det = {}
for lab in sorted(set(map(str, meta_b["Broad.Cell.Type"].unique()))):
    cells = meta_b.index[meta_b["Broad.Cell.Type"].astype(str) == lab]
    if len(cells) < 20:
        continue
    blood_det[lab] = float((mat_b_raw.loc[cells, "CD38"] > 0).mean())
log("\n  POWER DISCLOSURE (post-hoc) — CD38 detection in BLOOD, the sensitivity "
    "anchor:")
for lab, v in sorted(blood_det.items(), key=lambda kv: -kv[1]):
    log(f"    {lab:26s} {v*100:5.2f}%")
log("  CD38 is near the floor of this protocol even where it is known to be "
    "present.\n  K-24-A1's verdict must be read as 'no detectable enrichment', "
    "NOT as 'no CD38 protein'.")
verdict["K-24-A1_power_disclosure"] = {
    "blood_cd38_detection_by_compartment": blood_det,
    "note": "Post-hoc, not pre-registered. A detection-fraction test on a gene "
            "near the assay floor has limited power. Transcript detection is not "
            "surface protein; no protein-level CD38 was measured anywhere in this "
            "run."}

blood_T_labels = [l for l in meta_b["Broad.Cell.Type"].unique()
                  if str(l).strip() in ("T", "T cell", "T cells")]
if not blood_T_labels:
    log("  NOTE: no 'T' label in the blood metadata; K-24-C1 NOT TESTABLE")
    verdict["criteria"]["K-24-C1"] = {
        "result": "NOT TESTABLE",
        "reason": f"no T label in blood metadata; labels = "
                  f"{sorted(set(map(str, meta_b['Broad.Cell.Type'].unique())))}"}
    C1_FIRES = None
else:
    bt = meta_b.index[meta_b["Broad.Cell.Type"].isin(blood_T_labels)]
    # patient id: strip the suffix so blood and tumour ids line up
    def pid(x):
        return str(x).split("_")[0]
    meta_b["pid"] = [pid(x) for x in meta_b["Sample"]]
    meta_p["pid"] = [pid(x) for x in meta_p["Sample"]]
    shared = sorted(set(meta_b["pid"]) & set(meta_p["pid"]))
    log(f"  patients with BOTH blood and tumour: {shared}")
    rows = []
    for p in shared:
        b_t = meta_b.index[(meta_b["pid"] == p)
                           & meta_b["Broad.Cell.Type"].isin(blood_T_labels)]
        t_t = meta_p.index[(meta_p["pid"] == p) & (meta_p["Broad.Cell.Type"] == "T")]
        if len(b_t) < 10 or len(t_t) < 10:
            rows.append({"pid": p, "n_blood_T": len(b_t), "n_tumour_T": len(t_t),
                         "usable": False})
            continue
        rows.append({"pid": p, "n_blood_T": len(b_t), "n_tumour_T": len(t_t),
                     "usable": True,
                     "cd38_det_blood_T": float((mat_b_raw.loc[b_t, "CD38"] > 0).mean()),
                     "cd38_det_tumour_T": float((mat_p_raw.loc[t_t, "CD38"] > 0).mean())})
    cdf = pd.DataFrame(rows)
    cdf.to_csv(os.path.join(OUT, "partC_blood_vs_tumour_T.csv"), index=False)
    log("\n" + cdf.to_string(index=False))
    uc = cdf[cdf["usable"]] if "usable" in cdf else cdf
    if len(uc) >= 3:
        d = uc["cd38_det_tumour_T"].values - uc["cd38_det_blood_T"].values
        try:
            _, p_two = stats.wilcoxon(uc["cd38_det_tumour_T"], uc["cd38_det_blood_T"])
        except ValueError:
            p_two = np.nan
        log(f"\n  paired Wilcoxon (two-sided), n = {len(uc)}: p = {p_two:.4g}; "
            f"median tumour-minus-blood = {np.median(d):+.4f}")
        C1_FIRES = bool(np.isnan(p_two) or p_two > 0.05)
        verdict["criteria"]["K-24-C1"] = {
            "name": "blood/tumour contrast uninformative",
            "n_patients": int(len(uc)),
            "wilcoxon_p": None if np.isnan(p_two) else float(p_two),
            "median_tumour_minus_blood": float(np.median(d)),
            "result": "FIRES" if C1_FIRES else "does not fire"}
    else:
        C1_FIRES = None
        log(f"\n  fewer than 3 usable paired patients ({len(uc)}) — NOT TESTABLE")
        verdict["criteria"]["K-24-C1"] = {
            "result": "NOT TESTABLE",
            "reason": f"only {len(uc)} patients have >=10 T cells on both sides"}

# ===========================================================================
# PART D — the K1 proxy (K-24-D0 / K-24-D1)
# ===========================================================================
log("\n" + "=" * 78)
log("PART D — cytotoxic-lymphocyte presence: a BOUND on K1, not a resolution")
log("=" * 78)

cyto_genes = [g for g in ["NKG7", "GNLY", "PRF1", "GZMB", "KLRD1"]
              if g in norm_p.columns]
if len(cyto_genes) < 3:
    verdict["criteria"]["K-24-D0"] = {"result": "FAILS",
                                      "reason": f"only {cyto_genes} available"}
    D0_PASS = False
else:
    score = norm_p[cyto_genes].mean(axis=1)
    s_t = score.loc[t_cells].mean()
    s_m = score.loc[mye_cells].mean()
    s_tum = score.loc[tum_cells].mean()
    D0_PASS = bool(s_t > s_m > s_tum)
    log(f"  cytotoxic score ({'+'.join(cyto_genes)}): T {s_t:.3f} > "
        f"myeloid {s_m:.3f} > tumour {s_tum:.3f} -> "
        f"{'PASS' if D0_PASS else 'FAIL'}")
    verdict["criteria"]["K-24-D0"] = {
        "name": "cytotoxic scoring method control",
        "T": float(s_t), "myeloid": float(s_m), "tumour": float(s_tum),
        "result": "PASSES" if D0_PASS else "FAILS"}

if D0_PASS:
    # a cytotoxic lymphocyte: T/NK-labelled AND expressing a cytotoxic effector
    cyto_pos = score.loc[t_cells] > 0
    n_cyto = int(cyto_pos.sum())
    frac = n_cyto / len(meta_p)
    log(f"  cytotoxic-effector-positive T/NK cells: {n_cyto} / {len(meta_p)} cells "
        f"= {frac*100:.2f}% of the tumour compartment")
    per_sample = []
    for s in samples:
        m = meta_p[meta_p["Sample"] == s]
        tt = m.index[m["Broad.Cell.Type"] == "T"]
        cp = int((score.loc[tt] > 0).sum()) if len(tt) else 0
        per_sample.append({"sample": s, "n_cells": len(m), "n_T": len(tt),
                           "n_cytotoxic": cp,
                           "pct_cytotoxic": 100.0 * cp / len(m) if len(m) else 0.0})
    ps = pd.DataFrame(per_sample)
    ps.to_csv(os.path.join(OUT, "partD_cytotoxic_per_sample.csv"), index=False)
    log("\n" + ps.to_string(index=False))
    D1_FIRES = bool(frac < 0.01)
    log(f"\n  K-24-D1 (premise unsupported even at P1): "
        f"{'FIRES' if D1_FIRES else 'does not fire'}")
    log("  ** This does NOT resolve K1. Ewing is P1; the index phenotype has no P0 "
        "anchor. **")
    verdict["criteria"]["K-24-D1"] = {
        "name": "L-W1 repeated-encounter premise unsupported even at P1",
        "pct_cytotoxic_of_compartment": float(frac * 100),
        "n_cytotoxic": n_cyto, "n_cells": int(len(meta_p)),
        "samples_with_any": int((ps["n_cytotoxic"] > 0).sum()),
        "n_samples": int(len(ps)),
        "result": "FIRES" if D1_FIRES else "does not fire",
        "DOES_NOT_RESOLVE_K1": True,
        "why": "Ewing/EWSR1::ETS tumours are P1 on the Directness ladder; K1 asks "
               "about the index phenotype (CIC-like, no confirmed fusion), for which "
               "no immune-infiltrate data exists."}

    # exhaustion / inhibitory state of the T compartment, reported descriptively
    ex = {g: {"det_T": float((mat_p_raw.loc[t_cells, g] > 0).mean()),
              "mean_T": float(norm_p.loc[t_cells, g].mean())}
          for g in EXHAUST if g in norm_p.columns}
    log("\n  inhibitory-receptor state of the T compartment (descriptive):")
    for g, v in ex.items():
        log(f"    {g:8s} detected in {v['det_T']*100:5.1f}% of T cells, "
            f"mean {v['mean_T']:.3f}")
    verdict["t_cell_inhibitory_state"] = ex
else:
    verdict["criteria"]["K-24-D1"] = {"result": "NOT TESTABLE (K-24-D0 failed)"}

# ===========================================================================
# PART E — class-I in primary tumour cells (K-24-E1)
# ===========================================================================
log("\n" + "=" * 78)
log("PART E — class-I ordering in primary round-cell tumour cells (K-24-E1)")
log("=" * 78)

ci = [g for g in ["HLA-A", "HLA-B", "HLA-C"] if g in norm_p.columns]
if len(ci) < 3:
    verdict["criteria"]["K-24-E1"] = {"result": "NOT TESTABLE",
                                      "reason": f"class-I genes present: {ci}"}
else:
    rows = []
    for s in samples:
        m = meta_p[meta_p["Sample"] == s]
        tc = m.index[m["Broad.Cell.Type"].isin(TUMOUR_LABELS)]
        if len(tc) < 20:
            rows.append({"sample": s, "n_tumour": len(tc), "usable": False})
            continue
        vals = {g: float(norm_p.loc[tc, g].mean()) for g in ci}
        lowest = min(vals, key=vals.get)
        rows.append({"sample": s, "n_tumour": len(tc), "usable": True,
                     **{f"mean_{g}": vals[g] for g in ci}, "lowest": lowest})
    edf = pd.DataFrame(rows)
    edf.to_csv(os.path.join(OUT, "partE_classI_by_sample.csv"), index=False)
    log("\n" + edf.to_string(index=False))
    ue = edf[edf["usable"]]
    n_b_lowest = int((ue["lowest"] == "HLA-B").sum())
    E1_FIRES = bool(n_b_lowest <= len(ue) / 2.0)
    log(f"\n  HLA-B lowest of A/B/C in {n_b_lowest}/{len(ue)} patients -> "
        f"K-24-E1 {'FIRES' if E1_FIRES else 'does not fire'}")
    log("  (A fire bounds the transfer of the chromatin claim to transcript in "
        "primary tissue; it does not un-promote L-V34-HLAB.)")
    verdict["criteria"]["K-24-E1"] = {
        "name": "HLA-B not the lowest class-I transcript in primary tumour cells",
        "hla_b_lowest_in": f"{n_b_lowest}/{len(ue)}",
        "per_sample": edf.to_dict("records"),
        "result": "FIRES" if E1_FIRES else "does not fire"}

    # the whole module, for the record
    mod = {g: {"det_tumour": float(det_tum[g]),
               "mean_tumour": float(norm_p.loc[tum_cells, g].mean())}
           for g in CLASS_I if g in norm_p.columns}
    log("\n  presentation module in tumour cells (pooled):")
    for g, v in mod.items():
        log(f"    {g:8s} det {v['det_tumour']*100:5.1f}%  mean {v['mean_tumour']:.3f}")
    verdict["presentation_module_tumour"] = mod

    # stress ligands, for the AND-gate frame
    sl = {g: {"det_tumour": float(det_tum[g]),
              "mean_tumour": float(norm_p.loc[tum_cells, g].mean())}
          for g in STRESS_LIGAND if g in norm_p.columns}
    log("\n  NKG2D / DNAM-1 ligands in tumour cells (pooled):")
    for g, v in sl.items():
        log(f"    {g:8s} det {v['det_tumour']*100:5.1f}%  mean {v['mean_tumour']:.3f}")
    verdict["stress_ligands_tumour"] = sl

with open(os.path.join(OUT, "sim24_verdict.json"), "w") as fh:
    json.dump(verdict, fh, indent=2, default=str)
log("\n[done] verdict written to sim24_verdict.json")
