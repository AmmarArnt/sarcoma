#!/usr/bin/env python
"""
Sim 57 - Is the transcriptional "DNA repair" signature a DNA-repair instrument?

V2 Compiler-Protection lane, night 22 (2027-01-01). Research simulation / hypothesis generation only.
NOT medical advice. The unit of analysis is a disease phenotype, not a person (SCOPE.md).

================================================================================================
WHY THIS SIM EXISTS
================================================================================================
This project has now arrived at the SAME arrest-vs-direct-regulation confound THREE times, from three
directions, on three different axes:

  (1) night 20, V3 lane, on WEE1        - its rise travels with a p21 rise
  (2) K-54-D1                           - a CDK2-inhibitor arrest signature did not appear vs a 0.90 prior
  (3) night 21, PMID 43253589 / GSE218036 - a Hallmark DNA Repair interaction difference between two
      HDAC inhibitors combined with doxorubicin, which the authors THEMSELVES deflate: after their own
      E2F-Targets adjustment the estimate is -0.253 with a robust interval SPANNING ZERO
      (-0.516 to +0.010), and they attribute the difference to "variation in proliferation or
      cell-cycle arrest at 24 h".

Rather than re-litigate any one instance, this sim tests the INSTRUMENT all three share. If a
transcriptional "DNA Repair" signature is substantially a proliferation read-out wearing a repair label,
then the confound is not three separate findings - it is one measurement-validity problem, and it
constrains every lane that has used such a signature.

================================================================================================
PRE-REGISTERED FREE CHOICES (ADR-0030) - DECLARED HERE, BEFORE THE RUN
================================================================================================
ESTIMATORS (by name, over what grouping):
  E1  per-gene standardisation : z_g,s = (x_g,s - mean_s(x_g,.)) / sd_s(x_g,.), where
      x_g,s = log2(FPKM_g,s + 1.0).  The PSEUDOCOUNT IS +1.0 AND IS PART OF THE STATISTIC.
      sd computed with ddof=1 over the 18 samples.
  E2  set score, primary  : SCORE_mean(set, s)   = arithmetic MEAN over set members of z_g,s
  E3  set score, secondary: SCORE_median(set, s) = MEDIAN over set members of z_g,s
      Both E2 and E3 are computed for every set-level number. Where they disagree on a verdict,
      THE DISAGREEMENT IS THE REPORTED RESULT and no verdict is claimed (the Sim 55 lesson:
      a verdict that flips between two defensible estimators is a non-result).
  E4  condition mean      : arithmetic mean of the 3 biological replicates' set scores
  E5  interaction contrast for HDAC inhibitor H:
          I(H) = [ mean(H+DOX) - mean(H) ] - [ mean(DOX) - mean(NC) ]      (on set scores, via E4)
      DIVERGENCE = I(PCI) - I(PXD).   This mirrors the SHAPE of the published quantity. It is NOT
      claimed to reproduce its VALUE: the published figure is a Hallmark enrichment-interaction
      estimate from a different pipeline, and this is a z-score set mean on FPKM.
  E6  GO descendant closure: transitive closure over `is_a` and `part_of` edges in go-basic.obo,
      excluding `regulates` (the standard closure for "annotated to this process or a sub-process").
  E7  Pearson product-moment correlation over the 18 samples, on set scores.

THRESHOLDS, each with its calibration anchor, all declared before the run:
  T1  = 0.40  Arm B firing bar: fraction of BP-annotated HALLMARK_DNA_REPAIR members carrying
              GO:0006281-or-descendant. Anchor: a gene set NAMED for a process should have a clear
              majority of its annotated members annotated to that process; 0.40 is set well BELOW a
              majority so that firing requires the set to be not merely imperfect but substantially
              mislabelled.
  T2  = 0.65  Arm B POSITIVE CONTROL bar (HALLMARK_G2M_CHECKPOINT vs GO:0000278 closure). Anchor:
              the same "clear majority" logic, relaxed for annotation incompleteness. If the positive
              control does NOT clear T2, GO coverage of Hallmark sets is inadequate as an instrument
              and THE ARM-B SPECIFIC CLAIM IS NOT MADE.
  T3  = 0.25  Arm B SEPARATION bar: the DNA-repair concordance must be at least 25 PERCENTAGE POINTS
              below the positive control's. Anchor: larger than plausible annotation-depth noise
              between two Hallmark sets of comparable size.
  T4  = 2.0   Arm B enrichment floor: fold-enrichment of GO:0006281 membership in
              HALLMARK_DNA_REPAIR over the genome-wide BP-annotated background.
  T5  = 0.80  Arm C firing bar: |Pearson r| between the DNA-Repair score and the E2F-Targets score.
              Anchor: 0.80 => r^2 = 0.64, i.e. a majority of one score's variance is shared with the
              other. Below this the scores are at least partly separable.
  T6  = 0.50  Arm D attenuation bar: |divergence on GO-verified repair subset| must be BELOW
              0.50 x |divergence on the full set| for the repair-specific reading to be refuted.
  T7  = 1.00  Arm D remainder bar: |divergence on the GO-UNVERIFIED remainder| must be AT OR ABOVE
              1.00 x |divergence on the full set| - i.e. the signal must actually live in the
              non-repair genes, not merely be absent from the repair ones.
  T8  = 0.50  Arm D ARREST-CONFOUNDER bar: if the arrest panel's divergence has the SAME SIGN and
              magnitude >= 0.50 x the full-set divergence, the repair reading is NOT CREDITED
              whatever the repair numbers do.

ASSAY DETECTION FLOOR, and what is done at or below it:
  The GSE218036 supplementary matrix is FPKM (stated verbatim in !Sample_data_processing: "The
  expression of the transcript was calculated by FPKM ... using Perl"). It is NOT counts and NOT TPM.
  FLOOR = median FPKM across all 18 samples < 1.0. Genes at or below the floor are EXCLUDED from every
  gene-set score, because a z-score over near-zero FPKM is dominated by quantification noise. The number
  excluded per set is REPORTED, not hidden. No value is imputed and nothing is floored to a constant.

ARREST PANEL, declared by name before the run (Arm D confounder):
  CDKN1A, CDKN1B, GADD45A, MDM2, RB1, E2F1 - canonical p53/arrest-axis transcripts. Chosen because the
  WEE1 instance of this confound is specifically a p21 (CDKN1A) co-movement, so the comparator must
  contain p21. NOT chosen by looking at the data.

================================================================================================
KILL CRITERIA - EVERY ONE NAMES (a) A MAGNITUDE AND (b) A CONFOUNDER IT MUST SURVIVE
================================================================================================
Both nightly lanes have now mis-specified criteria two nights running, in the SAME direction: EXISTENCE
bars where MAGNITUDE or SURVIVES-CONFOUNDING bars were needed (night 21 §9 item 6; the mRNA lane
convicted three of its own six). Given that the handed item IS a confounding problem, the fix is the
substance, not bureaucracy. Hence:

  K-57-A0  ADEQUACY GATE. Evaluated FIRST (ADR-0034). If it fails, NO CLAIM is made on Arms B/C/D and
           the bar IS NOT RE-CUT.
             (i)   GSE218036 parses: 18 samples x >= 15,000 genes above floor, 6 conditions recoverable
             (ii)  three Hallmark sets load with member counts within +-5 of published sizes
                   (DNA_REPAIR 150, E2F_TARGETS 200, G2M_CHECKPOINT 200)
             (iii) goa_human.gaf yields >= 12,000 distinct symbols with >= 1 non-NOT BP annotation
                   (so that ABSENCE of a repair annotation is informative, not a coverage artefact)
             (iv)  GO:0006281 closure has >= 50 descendant terms
             (v)   >= 80% of each Hallmark set's members match a symbol present in the FPKM matrix

  K-57-B1  "HALLMARK_DNA_REPAIR is a DNA-repair gene set in the sense its name implies."
           PRIOR 0.25 - declared BELOW 0.5 and DESIGNED TO FIRE.
           MAGNITUDE : fires if concordance < T1 (0.40).
           CONFOUNDER 1 (annotation-coverage bias) - MUST SURVIVE: positive control >= T2 (0.65) AND
                        separation >= T3 (0.25 pp). If the positive control misses T2, the result is
                        about GO-vs-Hallmark concordance GENERALLY and the specific claim is withheld.
           CONFOUNDER 2 (base rate / set size) - MUST SURVIVE: reported against genome-wide background
                        with fold-enrichment vs T4 (2.0). A set can be both enriched and mislabelled;
                        both numbers are reported either way.

  K-57-C1  "A Hallmark DNA Repair score is separable from a proliferation score in GSE218036."
           PRIOR 0.30.
           MAGNITUDE : fires (NOT separable) if |r| >= T5 (0.80).
           CONFOUNDER 1 (literal shared membership) - MUST SURVIVE: |r| must still be >= T5 after
                        removing EVERY gene shared between the two sets FROM BOTH. If it drops below
                        T5 on the disjoint sets, the criterion DOES NOT FIRE and the verdict is
                        "partly separable".
           CONFOUNDER 2 (estimator dependence) - MUST SURVIVE: must hold under BOTH E2 and E3. A flip
                        between them IS the result and no verdict is claimed.

  K-57-D1  "In GSE218036 the HDACi x doxorubicin DNA-repair divergence is a repair-SPECIFIC effect."
           PRIOR 0.20 (the figure handed over from night 21).
           MAGNITUDE : the repair-specific reading is REFUTED if
                        |div(GO-verified subset)| < T6 x |div(full set)|  AND
                        |div(GO-unverified remainder)| >= T7 x |div(full set)|
           CONFOUNDER (arrest) - MUST SURVIVE: if the declared arrest panel's divergence shares the
                        sign of the full-set divergence and |div(arrest)| >= T8 x |div(full set)|, the
                        repair reading is NOT CREDITED regardless of the repair numbers.

ADEQUACY LIMITS OF ARM C/D, STATED BEFORE THE RUN AND TRUE WHATEVER THE RESULT:
  ONE cell line (n_lines = 1, n_patients = 1). OSTEOSARCOMA, not round-cell. A TRANSCRIPTIONAL endpoint
  at 24 h, not functional repair. DOXORUBICIN - an anthracycline / topoisomerase-II poison, NOT an
  oxazaphosphorine - so Arms C and D CANNOT by themselves address the ifosfamide axis the index
  phenotype is defined by. Arm B, by contrast, is a property of the GENE SET and the GO graph and is
  independent of this cell line entirely - which is why Arm B is the load-bearing arm.
"""

import gzip
import json
import os
import re
import sys
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
DATA = os.path.join(HERE, "data")

# ----- declared constants (see header) -----
T1, T2, T3, T4 = 0.40, 0.65, 0.25, 2.0
T5 = 0.80
T6, T7, T8 = 0.50, 1.00, 0.50
FLOOR_FPKM = 1.0
PSEUDOCOUNT = 1.0
ARREST_PANEL = ["CDKN1A", "CDKN1B", "GADD45A", "MDM2", "RB1", "E2F1"]
PUBLISHED_SET_SIZES = {
    "HALLMARK_DNA_REPAIR": 150,
    "HALLMARK_E2F_TARGETS": 200,
    "HALLMARK_G2M_CHECKPOINT": 200,
}
GO_REPAIR = "GO:0006281"      # DNA repair
GO_MITOTIC = "GO:0000278"     # mitotic cell cycle

CONDITIONS = {
    "NC": ["143B_NC1", "143B_NC2", "143B_NC3"],
    "DOX": ["143B_DOX1", "143B_DOX2", "143B_DOX3"],
    "PCI": ["143B_PCI1", "143B_PCI2", "143B_PCI3"],
    "PXD": ["143B_PXD1", "143B_PXD2", "143B_PXD3"],
    "PCIDOX": ["143B_PCIDOX1", "143B_PCIDOX2", "143B_PCIDOX3"],
    "PXDDOX": ["143B_PXDDOX1", "143B_PXDDOX2", "143B_PXDDOX3"],
}

out = {"sim": 57, "criteria": {}, "adequacy": {}, "arms": {}}
log_lines = []


def log(msg):
    print(msg)
    log_lines.append(msg)


# ======================================================================================
# LOAD: Hallmark gene sets
# ======================================================================================
def load_hallmark(name):
    with open(os.path.join(RAW, name + ".json")) as fh:
        obj = json.load(fh)
    return list(obj[name]["geneSymbols"])


sets = {n: load_hallmark(n) for n in list(PUBLISHED_SET_SIZES) + ["HALLMARK_MYC_TARGETS_V1"]}
for n, g in sets.items():
    log(f"[load] {n}: {len(g)} symbols")


# ======================================================================================
# LOAD: GO ontology -> descendant closure (E6: is_a + part_of, excluding regulates)
# ======================================================================================
def load_obo_children(path):
    """child -> parents via is_a and part_of; return parent -> set(children)."""
    children = defaultdict(set)
    cur = None
    obsolete = False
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
                parent = line[6:].split("!")[0].strip()
                children[parent].add(cur)
            elif cur and not obsolete and line.startswith("relationship: part_of GO:"):
                parent = line[len("relationship: part_of "):].split("!")[0].strip()
                children[parent].add(cur)
    return children


def closure(children, root):
    seen, stack = {root}, [root]
    while stack:
        node = stack.pop()
        for c in children.get(node, ()):
            if c not in seen:
                seen.add(c)
                stack.append(c)
    return seen


obo_children = load_obo_children(os.path.join(RAW, "go-basic.obo"))
repair_terms = closure(obo_children, GO_REPAIR)
mitotic_terms = closure(obo_children, GO_MITOTIC)
log(f"[go] {GO_REPAIR} closure: {len(repair_terms)} terms (incl. root)")
log(f"[go] {GO_MITOTIC} closure: {len(mitotic_terms)} terms (incl. root)")


# ======================================================================================
# LOAD: GOA human annotations (symbol -> set of BP GO terms, NOT-qualifiers excluded)
# ======================================================================================
sym_bp = defaultdict(set)
with gzip.open(os.path.join(RAW, "goa_human.gaf.gz"), "rt") as fh:
    for line in fh:
        if line.startswith("!"):
            continue
        f = line.rstrip("\n").split("\t")
        if len(f) < 9 or f[8] != "P":          # aspect P = Biological Process
            continue
        if "NOT" in f[3].split("|"):           # exclude explicit NOT annotations
            continue
        sym_bp[f[2]].add(f[4])

bp_annotated = set(sym_bp)
log(f"[goa] symbols with >=1 non-NOT BP annotation: {len(bp_annotated)}")


# ======================================================================================
# LOAD: GSE218036 FPKM matrix (per-sample symbol/value files from the RAW tar)
# ======================================================================================
expr = {}
for fn in sorted(os.listdir(DATA)):
    if not fn.endswith(".txt.gz"):
        continue
    sample = fn.split("_", 1)[1][: -len(".txt.gz")]
    vals = {}
    with gzip.open(os.path.join(DATA, fn), "rt") as fh:
        header = fh.readline()
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 2 or parts[1] == "":
                continue
            try:
                v = float(parts[1])
            except ValueError:
                continue
            # duplicate symbols: keep the MAXIMUM (declared; StringTie emits per-symbol duplicates)
            s = parts[0]
            if s in vals:
                vals[s] = max(vals[s], v)
            else:
                vals[s] = v
    expr[sample] = vals
    log(f"[expr] {sample}: {len(vals)} symbols")

samples = [s for c in CONDITIONS for s in CONDITIONS[c]]
missing_samples = [s for s in samples if s not in expr]
common_symbols = sorted(set.intersection(*[set(expr[s]) for s in samples])) if not missing_samples else []
log(f"[expr] samples loaded {len(expr)}; symbols common to all: {len(common_symbols)}")

# Matrix + floor
if common_symbols:
    M = np.array([[expr[s][g] for s in samples] for g in common_symbols], dtype=float)
    med = np.median(M, axis=1)
    above = med >= FLOOR_FPKM
    sym_idx = {g: i for i, g in enumerate(common_symbols)}
    n_above = int(above.sum())
else:
    M, med, above, sym_idx, n_above = None, None, None, {}, 0
log(f"[floor] genes with median FPKM >= {FLOOR_FPKM}: {n_above} of {len(common_symbols)}")


# ======================================================================================
# ARM A - ADEQUACY GATE, EVALUATED FIRST (ADR-0034)
# ======================================================================================
a = {}
a["i_samples_18"] = (len(expr) == 18 and not missing_samples)
a["i_genes_above_floor_ge_15000"] = n_above >= 15000
a["ii_set_sizes_within_5"] = all(
    abs(len(sets[n]) - PUBLISHED_SET_SIZES[n]) <= 5 for n in PUBLISHED_SET_SIZES
)
a["iii_bp_annotated_ge_12000"] = len(bp_annotated) >= 12000
a["iv_repair_closure_ge_50"] = len(repair_terms) >= 50

match_rates = {}
for n in PUBLISHED_SET_SIZES:
    present = sum(1 for g in sets[n] if g in sym_idx)
    match_rates[n] = present / len(sets[n])
a["v_set_symbol_match_ge_0.80"] = all(v >= 0.80 for v in match_rates.values())

A0_PASS = all(a.values())
out["adequacy"] = {"clauses": a, "match_rates": match_rates,
                   "n_genes_above_floor": n_above, "n_bp_annotated": len(bp_annotated),
                   "n_repair_terms": len(repair_terms), "n_mitotic_terms": len(mitotic_terms)}
log("\n=== K-57-A0 ADEQUACY GATE (evaluated FIRST) ===")
for k, v in a.items():
    log(f"  {'PASS' if v else 'FAIL'}  {k}")
for n, v in match_rates.items():
    log(f"        symbol match {n}: {v:.4f}")
log(f"  => K-57-A0 {'PASSES' if A0_PASS else 'FAILS'}")
out["criteria"]["K-57-A0"] = {"pass": bool(A0_PASS)}

if not A0_PASS:
    log("\n!! ADEQUACY GATE FAILED. Per the rule written BEFORE the run, NO CLAIM is made on Arms B/C/D")
    log("!! and THE BAR IS NOT RE-CUT.")
    with open(os.path.join(HERE, "sim57_verdict.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    with open(os.path.join(HERE, "run_log.txt"), "w") as fh:
        fh.write("\n".join(log_lines) + "\n")
    sys.exit(0)


# ======================================================================================
# ARM B - K-57-B1: does HALLMARK_DNA_REPAIR annotate to DNA repair?
# ======================================================================================
def concordance(gene_list, term_closure):
    members = [g for g in gene_list if g in bp_annotated]
    hits = [g for g in members if sym_bp[g] & term_closure]
    return {
        "n_total": len(gene_list),
        "n_bp_annotated": len(members),
        "n_hits": len(hits),
        "frac_of_annotated": (len(hits) / len(members)) if members else float("nan"),
        "frac_of_all": len(hits) / len(gene_list),
        "hits": sorted(hits),
        "misses": sorted(set(members) - set(hits)),
    }


rep_conc = concordance(sets["HALLMARK_DNA_REPAIR"], repair_terms)
pc_conc = concordance(sets["HALLMARK_G2M_CHECKPOINT"], mitotic_terms)
e2f_conc = concordance(sets["HALLMARK_E2F_TARGETS"], mitotic_terms)

# background base rate (confounder 2)
bg_hits = sum(1 for g in bp_annotated if sym_bp[g] & repair_terms)
bg_rate = bg_hits / len(bp_annotated)
fold = rep_conc["frac_of_annotated"] / bg_rate if bg_rate else float("nan")

# cross-check: how much of DNA_REPAIR annotates to MITOTIC CELL CYCLE instead
rep_vs_mitotic = concordance(sets["HALLMARK_DNA_REPAIR"], mitotic_terms)

separation = pc_conc["frac_of_annotated"] - rep_conc["frac_of_annotated"]
B1_magnitude = rep_conc["frac_of_annotated"] < T1
B1_conf1 = (pc_conc["frac_of_annotated"] >= T2) and (separation >= T3)
B1_conf2_enriched = fold >= T4
B1_FIRES = bool(B1_magnitude and B1_conf1)

log("\n=== ARM B - K-57-B1 (prior 0.25, designed to fire) ===")
log(f"  HALLMARK_DNA_REPAIR vs {GO_REPAIR} closure:")
log(f"    members {rep_conc['n_total']}, BP-annotated {rep_conc['n_bp_annotated']}, "
    f"hits {rep_conc['n_hits']}")
log(f"    concordance (of annotated) = {rep_conc['frac_of_annotated']:.4f}   bar T1 = {T1}")
log(f"    concordance (of all members) = {rep_conc['frac_of_all']:.4f}")
log(f"  POSITIVE CONTROL HALLMARK_G2M_CHECKPOINT vs {GO_MITOTIC} closure:")
log(f"    concordance = {pc_conc['frac_of_annotated']:.4f}   bar T2 = {T2}")
log(f"    separation = {separation:.4f}   bar T3 = {T3}")
log(f"  HALLMARK_E2F_TARGETS vs {GO_MITOTIC}: {e2f_conc['frac_of_annotated']:.4f}")
log(f"  CROSS-CHECK HALLMARK_DNA_REPAIR vs {GO_MITOTIC}: {rep_vs_mitotic['frac_of_annotated']:.4f}")
log(f"  BACKGROUND base rate of {GO_REPAIR} among BP-annotated symbols = {bg_rate:.5f} "
    f"({bg_hits}/{len(bp_annotated)})")
log(f"  FOLD-ENRICHMENT = {fold:.3f}   floor T4 = {T4}")
log(f"  magnitude {B1_magnitude} | confounder1(coverage) {B1_conf1} | "
    f"confounder2(enriched>=2x) {B1_conf2_enriched}")
log(f"  => K-57-B1 {'FIRES' if B1_FIRES else 'DOES NOT FIRE'}")
if B1_magnitude and not B1_conf1:
    log("  !! magnitude met but the coverage confounder was NOT survived: the result is about "
        "GO-vs-Hallmark concordance GENERALLY, and the DNA-Repair-SPECIFIC claim is WITHHELD.")

out["arms"]["B"] = {
    "dna_repair_vs_GO0006281": {k: v for k, v in rep_conc.items() if k not in ("hits", "misses")},
    "g2m_vs_GO0000278": {k: v for k, v in pc_conc.items() if k not in ("hits", "misses")},
    "e2f_vs_GO0000278": {k: v for k, v in e2f_conc.items() if k not in ("hits", "misses")},
    "dna_repair_vs_GO0000278": {k: v for k, v in rep_vs_mitotic.items()
                                if k not in ("hits", "misses")},
    "background_rate": bg_rate, "fold_enrichment": fold, "separation_pp": separation,
}
out["criteria"]["K-57-B1"] = {
    "prior": 0.25, "fires": B1_FIRES, "magnitude_met": bool(B1_magnitude),
    "confounder_coverage_survived": bool(B1_conf1),
    "confounder_enrichment_met": bool(B1_conf2_enriched),
}
with open(os.path.join(HERE, "sim57_armB_members.json"), "w") as fh:
    json.dump({"dna_repair_GO_hits": rep_conc["hits"], "dna_repair_GO_misses": rep_conc["misses"]},
              fh, indent=2)


# ======================================================================================
# Scoring machinery (E1/E2/E3/E4)
# ======================================================================================
Z = np.full(M.shape, np.nan)
sd = M.std(axis=1, ddof=1)
x = np.log2(M + PSEUDOCOUNT)
xsd = x.std(axis=1, ddof=1)
xmu = x.mean(axis=1, keepdims=True)
ok = (xsd > 0) & above
Z[ok] = (x[ok] - xmu[ok]) / xsd[ok][:, None]


def set_scores(gene_list, estimator):
    idx = [sym_idx[g] for g in gene_list if g in sym_idx and ok[sym_idx[g]]]
    if len(idx) < 5:
        return None, len(idx)
    sub = Z[idx, :]
    agg = np.nanmean(sub, axis=0) if estimator == "mean" else np.nanmedian(sub, axis=0)
    return {s: float(agg[i]) for i, s in enumerate(samples)}, len(idx)


def cond_mean(scores, cond):
    return float(np.mean([scores[s] for s in CONDITIONS[cond]]))


def interaction(scores):
    i_pci = (cond_mean(scores, "PCIDOX") - cond_mean(scores, "PCI")) - \
            (cond_mean(scores, "DOX") - cond_mean(scores, "NC"))
    i_pxd = (cond_mean(scores, "PXDDOX") - cond_mean(scores, "PXD")) - \
            (cond_mean(scores, "DOX") - cond_mean(scores, "NC"))
    return i_pci, i_pxd, i_pci - i_pxd


# ======================================================================================
# ARM C - K-57-C1: is the repair score separable from the proliferation score?
# ======================================================================================
rep_set = sets["HALLMARK_DNA_REPAIR"]
e2f_set = sets["HALLMARK_E2F_TARGETS"]
shared = sorted(set(rep_set) & set(e2f_set))
rep_disj = [g for g in rep_set if g not in set(e2f_set)]
e2f_disj = [g for g in e2f_set if g not in set(rep_set)]
log(f"\n=== ARM C - K-57-C1 (prior 0.30) ===")
log(f"  literal shared membership DNA_REPAIR ^ E2F_TARGETS: {len(shared)} genes -> {shared}")

armC = {"shared_genes": shared, "n_shared": len(shared)}
C1_by_est = {}
for est in ("mean", "median"):
    sr, n_r = set_scores(rep_set, est)
    se, n_e = set_scores(e2f_set, est)
    sg, n_g = set_scores(sets["HALLMARK_G2M_CHECKPOINT"], est)
    sm, n_m = set_scores(sets["HALLMARK_MYC_TARGETS_V1"], est)
    srd, n_rd = set_scores(rep_disj, est)
    sed, n_ed = set_scores(e2f_disj, est)
    v = lambda d: np.array([d[s] for s in samples])
    r_full = float(np.corrcoef(v(sr), v(se))[0, 1])
    r_disj = float(np.corrcoef(v(srd), v(sed))[0, 1])
    r_g2m = float(np.corrcoef(v(sr), v(sg))[0, 1])
    r_myc = float(np.corrcoef(v(sr), v(sm))[0, 1])
    fires = (abs(r_full) >= T5) and (abs(r_disj) >= T5)
    C1_by_est[est] = {"r_full": r_full, "r_disjoint": r_disj, "r_vs_G2M": r_g2m,
                      "r_vs_MYC_V1": r_myc, "fires": bool(fires),
                      "n_genes_scored": {"repair": n_r, "e2f": n_e, "repair_disjoint": n_rd,
                                         "e2f_disjoint": n_ed}}
    log(f"  [{est}] r(DNA_REPAIR, E2F_TARGETS) = {r_full:+.4f}   bar T5 = {T5}")
    log(f"  [{est}] r on DISJOINT sets (shared genes removed from BOTH) = {r_disj:+.4f}")
    log(f"  [{est}] r(DNA_REPAIR, G2M_CHECKPOINT) = {r_g2m:+.4f}; "
        f"r(DNA_REPAIR, MYC_TARGETS_V1) = {r_myc:+.4f}")
    log(f"  [{est}] genes scored after floor: repair {n_r}/{len(rep_set)}, e2f {n_e}/{len(e2f_set)}")
    log(f"  [{est}] => {'FIRES' if fires else 'does not fire'}")

estimators_agree = C1_by_est["mean"]["fires"] == C1_by_est["median"]["fires"]
C1_FIRES = bool(estimators_agree and C1_by_est["mean"]["fires"])
log(f"  estimators agree: {estimators_agree}")
log(f"  => K-57-C1 {'FIRES' if C1_FIRES else 'DOES NOT FIRE'}"
    f"{'' if estimators_agree else '  !! ESTIMATOR DISAGREEMENT IS THE RESULT; no verdict claimed'}")
armC["by_estimator"] = C1_by_est
out["arms"]["C"] = armC
out["criteria"]["K-57-C1"] = {"prior": 0.30, "fires": C1_FIRES,
                              "estimators_agree": bool(estimators_agree)}


# ======================================================================================
# ARM D - K-57-D1: is the handed divergence repair-SPECIFIC?
# ======================================================================================
go_verified = [g for g in rep_set if g in bp_annotated and (sym_bp[g] & repair_terms)]
go_remainder = [g for g in rep_set if g not in set(go_verified)]
log(f"\n=== ARM D - K-57-D1 (prior 0.20, the figure handed from night 21) ===")
log(f"  GO-verified repair subset: {len(go_verified)} genes; remainder: {len(go_remainder)}")

armD = {"n_go_verified": len(go_verified), "n_remainder": len(go_remainder),
        "go_verified_genes": go_verified}
D1_by_est = {}
for est in ("mean", "median"):
    s_full, n_f = set_scores(rep_set, est)
    s_ver, n_v = set_scores(go_verified, est)
    s_rem, n_rm = set_scores(go_remainder, est)
    s_arr, n_a = set_scores(ARREST_PANEL, est)
    res = {}
    for label, sc, nn in (("full", s_full, n_f), ("go_verified", s_ver, n_v),
                          ("remainder", s_rem, n_rm), ("arrest_panel", s_arr, n_a)):
        if sc is None:
            res[label] = {"n_genes": nn, "unavailable": True}
            continue
        i_pci, i_pxd, div = interaction(sc)
        res[label] = {"n_genes": nn, "I_PCI": i_pci, "I_PXD": i_pxd, "divergence": div,
                      "cond_means": {c: cond_mean(sc, c) for c in CONDITIONS}}
        log(f"  [{est}] {label:13s} n={nn:3d}  I(PCI)={i_pci:+.4f}  I(PXD)={i_pxd:+.4f}  "
            f"divergence={div:+.4f}")
    dfull = abs(res["full"]["divergence"])
    dver = abs(res["go_verified"].get("divergence", float("nan")))
    drem = abs(res["remainder"].get("divergence", float("nan")))
    darr = abs(res["arrest_panel"].get("divergence", float("nan")))
    same_sign = (np.sign(res["arrest_panel"].get("divergence", 0.0)) ==
                 np.sign(res["full"]["divergence"]))
    mag = (dver < T6 * dfull) and (drem >= T7 * dfull)
    arrest_blocks = bool(same_sign and darr >= T8 * dfull)
    res["magnitude_refutes_repair_specific"] = bool(mag)
    res["arrest_confounder_blocks_credit"] = arrest_blocks
    res["ratios"] = {"verified_over_full": dver / dfull if dfull else float("nan"),
                     "remainder_over_full": drem / dfull if dfull else float("nan"),
                     "arrest_over_full": darr / dfull if dfull else float("nan")}
    log(f"  [{est}] ratios  verified/full={res['ratios']['verified_over_full']:.4f} (bar <{T6}), "
        f"remainder/full={res['ratios']['remainder_over_full']:.4f} (bar >={T7}), "
        f"arrest/full={res['ratios']['arrest_over_full']:.4f} (bar >={T8}, same-sign={bool(same_sign)})")
    log(f"  [{est}] magnitude-refutes={mag}  arrest-confounder-blocks-credit={arrest_blocks}")
    D1_by_est[est] = res

d_agree = (D1_by_est["mean"]["magnitude_refutes_repair_specific"] ==
           D1_by_est["median"]["magnitude_refutes_repair_specific"])
D1_FIRES = bool(d_agree and D1_by_est["mean"]["magnitude_refutes_repair_specific"])
arrest_blocks_any = any(D1_by_est[e]["arrest_confounder_blocks_credit"] for e in D1_by_est)
log(f"  estimators agree on the magnitude clause: {d_agree}")
log(f"  => K-57-D1 {'FIRES (repair-specific reading REFUTED)' if D1_FIRES else 'DOES NOT FIRE'}")
log(f"  => arrest confounder blocks crediting a repair reading under at least one estimator: "
    f"{arrest_blocks_any}")
armD["by_estimator"] = D1_by_est
out["arms"]["D"] = armD
out["criteria"]["K-57-D1"] = {"prior": 0.20, "fires": D1_FIRES, "estimators_agree": bool(d_agree),
                              "arrest_confounder_blocks_credit": bool(arrest_blocks_any)}

with open(os.path.join(HERE, "sim57_verdict.json"), "w") as fh:
    json.dump(out, fh, indent=2, default=str)
with open(os.path.join(HERE, "run_log.txt"), "w") as fh:
    fh.write("\n".join(log_lines) + "\n")
log("\n[done] wrote sim57_verdict.json, sim57_armB_members.json, run_log.txt")
