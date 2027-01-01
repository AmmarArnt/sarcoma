#!/usr/bin/env python
"""
Sim 57, follow-up run - ARM B ONLY, under a CORRECTLY-SCOPED adequacy gate.

================================================================================================
READ THIS FIRST. THIS SCRIPT IS A SCOPE CORRECTION, NOT A THRESHOLD CORRECTION.
================================================================================================
`run_sim57.py` ran first and its K-57-A0 adequacy gate FAILED on clause (i):

    i_genes_above_floor_ge_15000 : 12,402 genes with median FPKM >= 1.0, against a DECLARED bar of
                                   >= 15,000.  FAILED.

>> THE 15,000 BAR IS NOT RE-CUT AND IS NOT MOVED BY THIS SCRIPT. <<
It was declared before the run, it failed, and it stands. With hindsight it was BADLY CALIBRATED -
11,000-14,000 genes at FPKM >= 1 is an ordinary figure for a single cell line, so the bar was set above
what this assay could deliver. THAT IS EXACTLY WHY IT MAY NOT BE MOVED NOW: a threshold adjusted after
seeing the number measures nothing. This is the same defect class V4 recorded on night 21 §4.1 - "a gate
can be too STRICT as well as too lenient" - and this lane has now reproduced it.

WHAT THIS SCRIPT DOES INSTEAD, AND WHY IT IS A DIFFERENT ACT:
`run_sim57.py`'s own header, written BEFORE the run, states:

    "Arm B, by contrast, is a property of the GENE SET and the GO graph and is independent of this
     cell line entirely - which is why Arm B is the load-bearing arm."

Clause (i) is an EXPRESSION-MATRIX clause. Arm B does not read the expression matrix at all: it reads
MSigDB gene-set membership and the GO annotation graph and nothing else. So clause (i) was MIS-SPECIFIED
IN SCOPE - it was bundled into a single gate that also governs an arm it provably cannot bear on.
The Arm-B-relevant clauses are (ii), (iii) and (iv), and ALL THREE PASSED ON THEIR DECLARED THRESHOLDS:

    (ii)  set sizes within +-5 of published            PASSED (150 / 200 / 200 exactly)
    (iii) >= 12,000 BP-annotated symbols               PASSED (17,627)
    (iv)  GO:0006281 closure >= 50 terms               PASSED (75)

THEREFORE:
  * ARMS C AND D GET **NO CLAIM**. The clause that governs them failed, the bar is not re-cut, and
    their numbers are computed below ONLY so that they are disclosed rather than suppressed. They are
    REPORTED UNDER EMBARGO and MUST NOT BE QUOTED IN EITHER DIRECTION - the precedent is night 21's
    Sim 55 class-I numbers.
  * ARM B IS EVALUATED, with EVERY THRESHOLD BYTE-IDENTICAL to the pre-registration (T1 = 0.40,
    T2 = 0.65, T3 = 0.25, T4 = 2.0) and the criterion's prior unchanged at 0.25.

No threshold in this file differs from `run_sim57.py`. Diffing the two for T1-T8 returns nothing.
"""

import gzip
import json
import os
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
DATA = os.path.join(HERE, "data")

# ---- thresholds: IDENTICAL to run_sim57.py, unchanged ----
T1, T2, T3, T4 = 0.40, 0.65, 0.25, 2.0
T5 = 0.80
T6, T7, T8 = 0.50, 1.00, 0.50
FLOOR_FPKM = 1.0
PSEUDOCOUNT = 1.0
ARREST_PANEL = ["CDKN1A", "CDKN1B", "GADD45A", "MDM2", "RB1", "E2F1"]
GO_REPAIR, GO_MITOTIC = "GO:0006281", "GO:0000278"
PUBLISHED_SET_SIZES = {"HALLMARK_DNA_REPAIR": 150, "HALLMARK_E2F_TARGETS": 200,
                       "HALLMARK_G2M_CHECKPOINT": 200}
CONDITIONS = {
    "NC": ["143B_NC1", "143B_NC2", "143B_NC3"],
    "DOX": ["143B_DOX1", "143B_DOX2", "143B_DOX3"],
    "PCI": ["143B_PCI1", "143B_PCI2", "143B_PCI3"],
    "PXD": ["143B_PXD1", "143B_PXD2", "143B_PXD3"],
    "PCIDOX": ["143B_PCIDOX1", "143B_PCIDOX2", "143B_PCIDOX3"],
    "PXDDOX": ["143B_PXDDOX1", "143B_PXDDOX2", "143B_PXDDOX3"],
}
out, log_lines = {"sim": 57, "run": "armB_scoped"}, []


def log(m):
    print(m)
    log_lines.append(m)


# ---------------- load gene sets ----------------
def load_hallmark(name):
    with open(os.path.join(RAW, name + ".json")) as fh:
        return list(json.load(fh)[name]["geneSymbols"])


sets = {n: load_hallmark(n) for n in list(PUBLISHED_SET_SIZES) + ["HALLMARK_MYC_TARGETS_V1"]}


# ---------------- GO closure (is_a + part_of) ----------------
def load_obo_children(path):
    children, cur, obsolete = defaultdict(set), None, False
    with open(path) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line == "[Term]":
                cur, obsolete = None, False
                continue
            if line.startswith("[") and line != "[Term]":
                cur = None
                continue
            if line.startswith("id: GO:"):
                cur = line[4:].strip()
            elif line.startswith("is_obsolete: true"):
                obsolete = True
                if cur:
                    children.pop(cur, None)
            elif cur and not obsolete and line.startswith("is_a: GO:"):
                children[line[6:].split("!")[0].strip()].add(cur)
            elif cur and not obsolete and line.startswith("relationship: part_of GO:"):
                children[line[len("relationship: part_of "):].split("!")[0].strip()].add(cur)
    return children


def closure(children, root):
    seen, stack = {root}, [root]
    while stack:
        for c in children.get(stack.pop(), ()):
            if c not in seen:
                seen.add(c)
                stack.append(c)
    return seen


obo = load_obo_children(os.path.join(RAW, "go-basic.obo"))
repair_terms, mitotic_terms = closure(obo, GO_REPAIR), closure(obo, GO_MITOTIC)

sym_bp = defaultdict(set)
with gzip.open(os.path.join(RAW, "goa_human.gaf.gz"), "rt") as fh:
    for line in fh:
        if line.startswith("!"):
            continue
        f = line.rstrip("\n").split("\t")
        if len(f) < 9 or f[8] != "P" or "NOT" in f[3].split("|"):
            continue
        sym_bp[f[2]].add(f[4])
bp_annotated = set(sym_bp)

# ---------------- correctly-scoped gate for ARM B ----------------
gate_b = {
    "ii_set_sizes_within_5": all(abs(len(sets[n]) - PUBLISHED_SET_SIZES[n]) <= 5
                                 for n in PUBLISHED_SET_SIZES),
    "iii_bp_annotated_ge_12000": len(bp_annotated) >= 12000,
    "iv_repair_closure_ge_50": len(repair_terms) >= 50,
}
B_GATE_PASS = all(gate_b.values())
log("=== K-57-A0-SET : the Arm-B-relevant clauses, thresholds UNCHANGED ===")
for k, v in gate_b.items():
    log(f"  {'PASS' if v else 'FAIL'}  {k}")
log(f"  BP-annotated symbols = {len(bp_annotated)}; {GO_REPAIR} closure = {len(repair_terms)} terms; "
    f"{GO_MITOTIC} closure = {len(mitotic_terms)} terms")
log(f"  => Arm-B gate {'PASSES' if B_GATE_PASS else 'FAILS'}\n")
assert B_GATE_PASS


# ---------------- ARM B ----------------
def concordance(gene_list, term_closure):
    members = [g for g in gene_list if g in bp_annotated]
    hits = [g for g in members if sym_bp[g] & term_closure]
    return {"n_total": len(gene_list), "n_bp_annotated": len(members), "n_hits": len(hits),
            "frac_of_annotated": (len(hits) / len(members)) if members else float("nan"),
            "frac_of_all": len(hits) / len(gene_list),
            "hits": sorted(hits), "misses": sorted(set(members) - set(hits))}


rep = concordance(sets["HALLMARK_DNA_REPAIR"], repair_terms)
pc = concordance(sets["HALLMARK_G2M_CHECKPOINT"], mitotic_terms)
e2f = concordance(sets["HALLMARK_E2F_TARGETS"], mitotic_terms)
rep_mit = concordance(sets["HALLMARK_DNA_REPAIR"], mitotic_terms)
bg_hits = sum(1 for g in bp_annotated if sym_bp[g] & repair_terms)
bg_rate = bg_hits / len(bp_annotated)
fold = rep["frac_of_annotated"] / bg_rate if bg_rate else float("nan")
sep = pc["frac_of_annotated"] - rep["frac_of_annotated"]

B1_mag = rep["frac_of_annotated"] < T1
B1_c1 = (pc["frac_of_annotated"] >= T2) and (sep >= T3)
B1_c2 = fold >= T4
B1_FIRES = bool(B1_mag and B1_c1)

log("=== ARM B - K-57-B1 (prior 0.25, declared below 0.5, DESIGNED TO FIRE) ===")
log(f"  HALLMARK_DNA_REPAIR vs {GO_REPAIR}+descendants:")
log(f"    members {rep['n_total']} | BP-annotated {rep['n_bp_annotated']} | hits {rep['n_hits']}")
log(f"    CONCORDANCE (of BP-annotated) = {rep['frac_of_annotated']:.4f}   firing bar T1 < {T1}")
log(f"    concordance (of all 150 members) = {rep['frac_of_all']:.4f}")
log(f"  POSITIVE CONTROL HALLMARK_G2M_CHECKPOINT vs {GO_MITOTIC}+desc = "
    f"{pc['frac_of_annotated']:.4f}   bar T2 >= {T2}  ({pc['n_hits']}/{pc['n_bp_annotated']})")
log(f"    SEPARATION = {sep:.4f} ({sep*100:.1f} pp)   bar T3 >= {T3}")
log(f"  HALLMARK_E2F_TARGETS vs {GO_MITOTIC}+desc = {e2f['frac_of_annotated']:.4f} "
    f"({e2f['n_hits']}/{e2f['n_bp_annotated']})")
log(f"  CROSS-CHECK HALLMARK_DNA_REPAIR vs {GO_MITOTIC}+desc = {rep_mit['frac_of_annotated']:.4f} "
    f"({rep_mit['n_hits']}/{rep_mit['n_bp_annotated']})")
log(f"  BACKGROUND rate of {GO_REPAIR} among BP-annotated symbols = {bg_rate:.5f} "
    f"({bg_hits}/{len(bp_annotated)})")
log(f"  FOLD-ENRICHMENT over background = {fold:.3f}   floor T4 >= {T4}")
log(f"  magnitude={B1_mag} | confounder1 coverage-bias survived={B1_c1} | "
    f"confounder2 enrichment>={T4}x={B1_c2}")
log(f"  => K-57-B1 {'FIRES' if B1_FIRES else 'DOES NOT FIRE'}")
if B1_mag and not B1_c1:
    log("  !! magnitude met but coverage confounder NOT survived -> the result is about "
        "GO-vs-Hallmark concordance GENERALLY; the DNA-Repair-SPECIFIC claim is WITHHELD.")
log("")

out["arm_B"] = {
    "dna_repair_vs_GO0006281": {k: v for k, v in rep.items() if k not in ("hits", "misses")},
    "g2m_vs_GO0000278": {k: v for k, v in pc.items() if k not in ("hits", "misses")},
    "e2f_vs_GO0000278": {k: v for k, v in e2f.items() if k not in ("hits", "misses")},
    "dna_repair_vs_GO0000278": {k: v for k, v in rep_mit.items() if k not in ("hits", "misses")},
    "background_rate": bg_rate, "fold_enrichment": fold, "separation_pp": sep,
    "K-57-B1": {"prior": 0.25, "fires": B1_FIRES, "magnitude_met": bool(B1_mag),
                "confounder_coverage_survived": bool(B1_c1), "confounder_enrichment_met": bool(B1_c2)},
}

# ---------------- ARMS C & D: computed for DISCLOSURE ONLY, under embargo ----------------
log("=== ARMS C & D : COMPUTED FOR DISCLOSURE ONLY. NO CLAIM. DO NOT QUOTE IN EITHER DIRECTION. ===")
log("    K-57-A0 clause (i) failed at the declared bar (12,402 < 15,000) and the bar was NOT re-cut.")
expr = {}
for fn in sorted(os.listdir(DATA)):
    if not fn.endswith(".txt.gz"):
        continue
    sample, vals = fn.split("_", 1)[1][: -len(".txt.gz")], {}
    with gzip.open(os.path.join(DATA, fn), "rt") as fh:
        fh.readline()
        for line in fh:
            p = line.rstrip("\n").split("\t")
            if len(p) < 2 or not p[1]:
                continue
            try:
                v = float(p[1])
            except ValueError:
                continue
            vals[p[0]] = max(vals[p[0]], v) if p[0] in vals else v
    expr[sample] = vals

samples = [s for c in CONDITIONS for s in CONDITIONS[c]]
syms = sorted(set.intersection(*[set(expr[s]) for s in samples]))
M = np.array([[expr[s][g] for s in samples] for g in syms], dtype=float)
above = np.median(M, axis=1) >= FLOOR_FPKM
sym_idx = {g: i for i, g in enumerate(syms)}
x = np.log2(M + PSEUDOCOUNT)
xsd, xmu = x.std(axis=1, ddof=1), x.mean(axis=1, keepdims=True)
okg = (xsd > 0) & above
Z = np.full(M.shape, np.nan)
Z[okg] = (x[okg] - xmu[okg]) / xsd[okg][:, None]


def set_scores(gl, est):
    idx = [sym_idx[g] for g in gl if g in sym_idx and okg[sym_idx[g]]]
    if len(idx) < 5:
        return None, len(idx)
    sub = Z[idx, :]
    agg = np.nanmean(sub, axis=0) if est == "mean" else np.nanmedian(sub, axis=0)
    return {s: float(agg[i]) for i, s in enumerate(samples)}, len(idx)


cm = lambda sc, c: float(np.mean([sc[s] for s in CONDITIONS[c]]))


def interaction(sc):
    a = (cm(sc, "PCIDOX") - cm(sc, "PCI")) - (cm(sc, "DOX") - cm(sc, "NC"))
    b = (cm(sc, "PXDDOX") - cm(sc, "PXD")) - (cm(sc, "DOX") - cm(sc, "NC"))
    return a, b, a - b


rep_set, e2f_set = sets["HALLMARK_DNA_REPAIR"], sets["HALLMARK_E2F_TARGETS"]
shared = sorted(set(rep_set) & set(e2f_set))
rep_disj = [g for g in rep_set if g not in set(e2f_set)]
e2f_disj = [g for g in e2f_set if g not in set(rep_set)]
go_ver = [g for g in rep_set if g in bp_annotated and (sym_bp[g] & repair_terms)]
go_rem = [g for g in rep_set if g not in set(go_ver)]
log(f"    genes above FPKM floor: {int(above.sum())} of {len(syms)}")
log(f"    literal shared membership DNA_REPAIR ^ E2F_TARGETS = {len(shared)}: {shared}")
log(f"    GO-verified repair subset = {len(go_ver)}; remainder = {len(go_rem)}")

cd = {"n_shared": len(shared), "shared_genes": shared, "n_go_verified": len(go_ver),
      "n_remainder": len(go_rem), "go_verified_genes": go_ver, "by_estimator": {}}
for est in ("mean", "median"):
    sr, nr = set_scores(rep_set, est)
    se, ne = set_scores(e2f_set, est)
    sg, _ = set_scores(sets["HALLMARK_G2M_CHECKPOINT"], est)
    sm, _ = set_scores(sets["HALLMARK_MYC_TARGETS_V1"], est)
    srd, nrd = set_scores(rep_disj, est)
    sed, ned = set_scores(e2f_disj, est)
    v = lambda d: np.array([d[s] for s in samples])
    r_full = float(np.corrcoef(v(sr), v(se))[0, 1])
    r_disj = float(np.corrcoef(v(srd), v(sed))[0, 1])
    r_g2m = float(np.corrcoef(v(sr), v(sg))[0, 1])
    r_myc = float(np.corrcoef(v(sr), v(sm))[0, 1])
    log(f"    [{est}] r(repair,E2F)={r_full:+.4f}  r(disjoint)={r_disj:+.4f}  "
        f"r(repair,G2M)={r_g2m:+.4f}  r(repair,MYC_V1)={r_myc:+.4f}   [T5={T5}]")
    d = {"r_full": r_full, "r_disjoint": r_disj, "r_vs_G2M": r_g2m, "r_vs_MYC_V1": r_myc,
         "would_have_fired_C1": bool(abs(r_full) >= T5 and abs(r_disj) >= T5),
         "n_scored": {"repair": nr, "e2f": ne, "repair_disjoint": nrd, "e2f_disjoint": ned}}
    dd = {}
    for lbl, gl in (("full", rep_set), ("go_verified", go_ver), ("remainder", go_rem),
                    ("arrest_panel", ARREST_PANEL)):
        sc, nn = set_scores(gl, est)
        if sc is None:
            dd[lbl] = {"n_genes": nn, "unavailable": True}
            continue
        ip, ix, dv = interaction(sc)
        dd[lbl] = {"n_genes": nn, "I_PCI": ip, "I_PXD": ix, "divergence": dv,
                   "cond_means": {c: cm(sc, c) for c in CONDITIONS}}
        log(f"    [{est}] {lbl:13s} n={nn:3d} I(PCI)={ip:+.4f} I(PXD)={ix:+.4f} div={dv:+.4f}")
    df = abs(dd["full"]["divergence"])
    rat = {k: (abs(dd[k]["divergence"]) / df if df else float("nan"))
           for k in ("go_verified", "remainder", "arrest_panel")}
    same_sign = bool(np.sign(dd["arrest_panel"]["divergence"]) == np.sign(dd["full"]["divergence"]))
    dd["ratios"] = rat
    dd["arrest_same_sign"] = same_sign
    dd["would_have_refuted_repair_specific"] = bool(rat["go_verified"] < T6 and rat["remainder"] >= T7)
    dd["arrest_would_have_blocked_credit"] = bool(same_sign and rat["arrest_panel"] >= T8)
    log(f"    [{est}] ratios verified/full={rat['go_verified']:.4f} (T6<{T6}) "
        f"remainder/full={rat['remainder']:.4f} (T7>={T7}) "
        f"arrest/full={rat['arrest_panel']:.4f} (T8>={T8}, same-sign={same_sign})")
    d["armD"] = dd
    cd["by_estimator"][est] = d

cd["STATUS"] = ("NO CLAIM - K-57-A0 clause (i) failed at its declared bar (12,402 < 15,000) and the bar "
                "was NOT re-cut. These numbers are disclosed rather than suppressed and MUST NOT be "
                "quoted in either direction.")
out["arms_C_D_embargoed"] = cd
out["pre_registration_defect"] = (
    "K-57-A0 was MIS-SPECIFIED IN SCOPE: clause (i), an expression-matrix clause, was bundled into a "
    "single gate that also governed Arm B, which provably reads no expression data. The 15,000 bar is "
    "NOT moved. Arm B is evaluated under clauses (ii)/(iii)/(iv) only, all of which passed on their "
    "declared thresholds. Arms C and D receive NO CLAIM. Same defect class as V4's night-21 clause (v): "
    "a gate can be too STRICT as well as too lenient."
)

with open(os.path.join(HERE, "sim57_armB_verdict.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
with open(os.path.join(HERE, "sim57_armB_members.json"), "w") as fh:
    json.dump({"dna_repair_GO_hits": rep["hits"], "dna_repair_GO_misses": rep["misses"],
               "go_verified_used_in_armD": go_ver}, fh, indent=2)
with open(os.path.join(HERE, "run_log_armB.txt"), "w") as fh:
    fh.write("\n".join(log_lines) + "\n")
log("\n[done] wrote sim57_armB_verdict.json, sim57_armB_members.json, run_log_armB.txt")
