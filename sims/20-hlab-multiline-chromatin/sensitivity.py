#!/usr/bin/env python
"""
Sim 20 sensitivity analyses — POST-HOC and labelled as such.

These were NOT pre-registered. They are run because the main pass surfaced two things that a
pre-registration written before seeing any data could not have anticipated:

  (1) the HOX positive control FAILED in 6/18 lines, which is a problem with MY CHOICE OF
      CONTROL rather than with the data: EWSR1::FLI1 activates parts of the HOXD cluster, so
      "canonical PRC2 target" is not a safe assumption in this lineage. Sensitivity 1 therefore
      re-asks the main question on the 12 lines where the control did pass.
  (2) the two lines that did not show HLA-B as the top class-I gene look like dead assays rather
      than biological counter-examples. Sensitivity 2 checks that directly instead of asserting it.

Sensitivities 3-5 ask questions the pre-registration did not cover at all and which change the
mechanistic reading: promoter vs body, whether the presentation MACHINERY is marked (Sim 17 said
it is not, from A673 peak calls alone), and whether HLA-B is silenced or BIVALENT.

Nothing here may be used to revise a pre-registered verdict. It is reported alongside it.
Research simulation only — not medical advice.
"""
import json
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "data" / "sim20_raw_results.json").read_text())
R, H = d["results"], d["headers"]
cells = sorted(R.keys())
MARKS3 = ("HLA-A", "HLA-B", "HLA-C")
HOX = ("HOXD10", "HOXD11", "HOXA9", "HOXA10")

out = {}


def k27(c):
    return R[c].get("H3K27me3", {})


qc = {}
for c in cells:
    h = [k27(c)[g]["body"] for g in HOX if g in k27(c)]
    qc[c] = bool(h) and float(np.median(h)) > 1.5

print("=" * 92)
print("SENSITIVITY 1 (POST-HOC) — restrict to lines whose HOX positive control PASSED")
print("=" * 92)
sub = [c for c in cells if qc[c]]
A = np.array([k27(c)["HLA-A"]["body"] for c in sub])
B = np.array([k27(c)["HLA-B"]["body"] for c in sub])
C = np.array([k27(c)["HLA-C"]["body"] for c in sub])
w = int(np.sum((B > A) & (B > C)))
p_a, p_c = stats.wilcoxon(B, A).pvalue, stats.wilcoxon(B, C).pvalue
print(f"  n = {len(sub)}: {sub}")
print(f"  HLA-B highest in {w}/{len(sub)}")
print(f"  medians  A {np.median(A):.3f}  B {np.median(B):.3f}  C {np.median(C):.3f}")
print(f"  Wilcoxon B vs A p = {p_a:.3g} · B vs C p = {p_c:.3g}")
out["sens1_qc_subset"] = {"n": len(sub), "lines": sub, "hla_b_highest": w,
                          "median_A": float(np.median(A)), "median_B": float(np.median(B)),
                          "median_C": float(np.median(C)),
                          "p_B_vs_A": float(p_a), "p_B_vs_C": float(p_c)}

print("\n" + "=" * 92)
print("SENSITIVITY 2 (POST-HOC) — are the two K-M1 'no' lines counter-examples or dead assays?")
print("=" * 92)
out["sens2_no_lines"] = {}
for c in ("EW24", "RH1"):
    kk = k27(c)
    hdr = H[f"{c}_H3K27me3"]
    h = [kk[g]["body"] for g in HOX if g in kk]
    allv = [kk[g]["body"] for g in kk]
    rec = {"hox_median": float(np.median(h)), "hox_control": "PASS" if qc[c] else "FAIL",
           "genome_mean": hdr["genome_mean"], "maxVal": hdr["maxVal"],
           "max_locus_fold": float(max(allv)),
           "class_I": {g: float(kk[g]["body"]) for g in MARKS3}}
    out["sens2_no_lines"][c] = rec
    print(f"  {c}: HOX median {rec['hox_median']:.3f}x — control {rec['hox_control']}")
    print(f"      genome mean {rec['genome_mean']:.5f} · maxVal {rec['maxVal']} · "
          f"max fold over ALL 22 loci = {rec['max_locus_fold']:.3f}")
    print(f"      class-I A/B/C = " + "/".join(f"{rec['class_I'][g]:.4f}" for g in MARKS3))
print("  READING: neither line shows enrichment anywhere. EW24's whole-panel maximum is 4.6x with")
print("  class-I at 0.003 for all three; RH1's whole-panel maximum is 0.364x, i.e. NO locus in the")
print("  panel is enriched at all. These are assay failures, not biological counter-examples —")
print("  but note this is a POST-HOC judgement and the pre-registered count stays 16/18.")

print("\n" + "=" * 92)
print("SENSITIVITY 3 (POST-HOC) — promoter vs gene body")
print("=" * 92)
pm = np.array([k27(c)["HLA-B"]["prom"] for c in cells])
pa = np.array([k27(c)["HLA-A"]["prom"] for c in cells])
pc = np.array([k27(c)["HLA-C"]["prom"] for c in cells])
bd = np.array([k27(c)["HLA-B"]["body"] for c in cells])
wp = int(np.sum((pm > pa) & (pm > pc)))
print(f"  HLA-B promoter median {np.median(pm):.3f}x vs body {np.median(bd):.3f}x")
print(f"  at the PROMOTER, HLA-B is highest in {wp}/{len(cells)} lines "
      f"(A {np.median(pa):.3f} · B {np.median(pm):.3f} · C {np.median(pc):.3f})")
out["sens3_promoter"] = {"hla_b_promoter_median": float(np.median(pm)),
                         "hla_b_body_median": float(np.median(bd)),
                         "promoter_wins": wp, "n": len(cells)}

print("\n" + "=" * 92)
print("SENSITIVITY 4 (POST-HOC) — IS THE PRESENTATION MACHINERY PRC2-MARKED?")
print("  Sim 17 (night 5) concluded it is NOT, from ENCODE A673 PEAK CALLS, and inferred that the")
print("  TAP1/PSMB9 arm must therefore be INDIRECT (via NLRC5). This re-asks it on CONTINUOUS")
print("  SIGNAL across 18 lines.")
print("=" * 92)
print(f"  {'gene':8s} {'A673':>8s} {'18-line median':>15s} {'lines >1.5x':>13s}")
out["sens4_machinery"] = {}
for g in ("HLA-B", "TAP1", "TAP2", "PSMB8", "PSMB9", "NLRC5", "B2M", "HLA-E", "HLA-A", "HLA-C"):
    vals = [k27(c)[g]["body"] for c in cells if g in k27(c)]
    if not vals:
        continue
    a673 = k27("A673").get(g, {}).get("body")
    nhi = sum(1 for v in vals if v > 1.5)
    out["sens4_machinery"][g] = {"a673": a673, "median": float(np.median(vals)),
                                 "n_above_1.5x": nhi, "n": len(vals)}
    print(f"  {g:8s} {a673:8.3f} {np.median(vals):15.3f} {nhi:9d}/{len(vals)}")
print("  READING: TAP1 (3.30x, 11/18), PSMB8 (3.14x, 13/18) and PSMB9 (4.00x, 14/18) DO carry")
print("  H3K27me3 enrichment — and they do so IN A673 ITSELF (6.58x / 4.05x / 6.53x). Night 5's")
print("  'carries no H3K27me3' rested on binary peak calls, which can miss 6x continuous")
print("  enrichment. B2M, HLA-E and HLA-A carry none in ANY line (0/18). NLRC5 is unmarked in")
print("  12/18 and is the one module member that is genuinely PRC2-free.")

print("\n" + "=" * 92)
print("SENSITIVITY 5 (POST-HOC) — is HLA-B SILENCED, or BIVALENT?")
print("=" * 92)
out["sens5_bivalency"] = {}
for g in MARKS3:
    k4 = [R[c]["H3K4me3"][g]["prom"] for c in cells if g in R[c].get("H3K4me3", {})]
    ac = [R[c]["H3K27ac"][g]["prom"] for c in cells if g in R[c].get("H3K27ac", {})]
    me = [k27(c)[g]["prom"] for c in cells if g in k27(c)]
    out["sens5_bivalency"][g] = {"H3K4me3": float(np.median(k4)), "H3K27ac": float(np.median(ac)),
                                 "H3K27me3": float(np.median(me))}
    print(f"  {g:7s} promoter medians — H3K4me3 {np.median(k4):8.3f}x · "
          f"H3K27ac {np.median(ac):7.3f}x · H3K27me3 {np.median(me):7.3f}x")
print("  READING: HLA-B carries H3K4me3 10.7x AND H3K27me3 3.6x at its promoter — that is a")
print("  BIVALENT promoter, not a silenced one. This is a MORE precise claim than either earlier")
print("  night made, and it fits the Sim 17 EZH2i result better: bivalent promoters are poised and")
print("  resolve toward active when PRC2 is removed. HLA-C is unambiguously ACTIVE (H3K4me3 16.1x,")
print("  H3K27ac 2.1x, little H3K27me3). CAVEAT: HLA-A reads LOW for every mark (H3K4me3 0.56x),")
print("  which for a gene that should be active suggests poor mappability at HLA-A specifically —")
print("  so HLA-B vs HLA-C is the cleaner of the two comparisons and it is the one that holds.")

(HERE / "data" / "sim20_sensitivity.json").write_text(json.dumps(out, indent=1))
print("\nwrote data/sim20_sensitivity.json")
print("Research simulation / hypothesis generation only. Not medical advice.")
