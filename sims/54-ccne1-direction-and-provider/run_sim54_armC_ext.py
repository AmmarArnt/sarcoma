"""
Sim 54, ARM C EXTENSION (K-54-C2) - at the V3 lane's request, relayed by the orchestrator.

METHOD EXTENSION ON ALREADY-READ DATA. CREDITS NO NIGHT. Declared before computing.

QUESTION: does WEE1 (and PKMYT1 if present) move BEYOND the 20-gene replication-panel
median on the same four GSE248116 fusion-knockdown contrasts - the test CCNE1 just
failed (K-54-C1, 1 of 4)?

PRE-REGISTERED READING, written BEFORE the matrix was opened for these two genes:
  - The SIMPLE generic-proliferation objection to V3's WEE1 result predicts WEE1
    FALLS WITH the panel, i.e. margin near zero or negative.
  - A RISE against the panel REFUTES that simple form.
  - A rise does NOT refute a growth-arrest-RESPONSE explanation (WEE1/checkpoint genes
    can rise as a consequence of the arrest the knockdown induces), and that
    alternative is NOT distinguished by this test. Stated in advance so a rise cannot
    be over-read.
  - PKMYT1 is reported only if present; absence is a COVERAGE GAP, never a zero.

ESTIMATOR / FREE CHOICES: identical to arm C - counts -> CPM ->
log2((med_CPM_kd + 1)/(med_CPM_ctrl + 1)), pseudocount +1 on the CPM scale and part of
the statistic; panel = Sim 49's REPL_PANEL verbatim; bar beyond -0.5 / +0.5. No
p-value, no multiple testing. Same bytes as Sims 47/49 (sha256 in MANIFEST.md).

NOT medical advice, not about any individual (SCOPE.md).
"""
import gzip, json
import numpy as np
F = "/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research/sims/47-ccnd2-driver-independence/data/GSE248116_All_samples_data_counts.tsv.gz"
PANEL = ["POLE2","POLE3","POLE4","POLD1","POLA1","PRIM1","PCNA","MCM2","MCM3","MCM4",
         "MCM5","MCM6","MCM7","GINS2","CDC45","RFC4","MKI67","TOP2A","RRM2","TYMS"]
TEST = ["WEE1", "PKMYT1", "CCNE1", "POLE", "CHEK1", "CDKN1A"]
with gzip.open(F, "rt") as fh:
    cols = [c.strip().strip('"').strip("\u201c").strip("\u201d")
            for c in fh.readline().rstrip("\n").split("\t")][1:]
    rows, mat = [], []
    for line in fh:
        p = line.rstrip("\n").split("\t")
        rows.append(p[0].strip('"'))
        mat.append([float(x) for x in p[1:]])
M = np.array(mat, float)
CP = M / M.sum(axis=0) * 1e6
sym = {}
for i, r in enumerate(rows):
    s = r.split("_", 1)[1] if "_" in r else r
    sym.setdefault(s, i)
pairs = [("CDS1/Q","L3_CDS1_CIC_DUX4_KDQ_Rep1","L3_CDS1_CTRL_Rep1"),
         ("CDS1/S","L3_CDS1_CIC_DUX4_KDS_Rep1","L3_CDS1_CTRL_Rep1"),
         ("CDS2/Q","L4_CDS2_CIC_DUX4_KDQ_Rep1","L4_CDS2_CTRL_Rep1"),
         ("CDS2/S","L4_CDS2_CIC_DUX4_KDS_Rep1","L4_CDS2_CTRL_Rep1")]
def c(g, t, k):
    i = sym.get(g)
    if i is None: return None
    return float(np.log2((CP[i, cols.index(t)] + 1) / (CP[i, cols.index(k)] + 1)))
print("PKMYT1 present in matrix:", "PKMYT1" in sym)
pm = {}
for nm, t, k in pairs:
    v = [c(g, t, k) for g in PANEL]
    pm[nm] = float(np.median([x for x in v if x is not None]))
print(f"{'contrast':<9} {'panel med':>10} " + " ".join(f"{g:>9}" for g in TEST))
for nm, t, k in pairs:
    print(f"{nm:<9} {pm[nm]:>+10.4f} " + " ".join(
        f"{(c(g,t,k) if c(g,t,k) is not None else float('nan')):>+9.4f}" for g in TEST))
print()
print(f"{'MARGIN vs panel':<17} " + " ".join(f"{g:>9}" for g in TEST))
out = {}
for nm, t, k in pairs:
    m = {g: (c(g,t,k) - pm[nm]) if c(g,t,k) is not None else None for g in TEST}
    out[nm] = m
    print(f"{nm:<17} " + " ".join(
        f"{(m[g] if m[g] is not None else float('nan')):>+9.4f}" for g in TEST))
print()
for g in TEST:
    vals = [out[nm][g] for nm, _, _ in pairs if out[nm][g] is not None]
    if not vals:
        print(f"  {g}: ABSENT - a coverage gap, never a zero"); continue
    up = sum(1 for v in vals if v > 0.5); dn = sum(1 for v in vals if v < -0.5)
    print(f"  {g}: {up} of {len(vals)} contrasts RISE >+0.5 vs panel; "
          f"{dn} FALL <-0.5; median margin {np.median(vals):+.4f}")
json.dump({"panel_median": pm, "margins": out}, open("sim54_armC_ext.json","w"), indent=2)
