#!/usr/bin/env python
"""
Sim 25 Part C — Is the kynurenine entry step INDUCIBLE by loss of fusion activity?

Night 8 (2026-12-24).  Research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS PART EXISTS — and why it was written only after Part B ran
-------------------------------------------------------------------
Part B's K-25-D1 FIRED exactly as pre-registered: IDO1, IDO2 and TDO2 are all at the
expression floor in all 27 round-cell DepMap lines, so those cells cannot make
kynurenine from tryptophan.  Read naively that refutes the transfer of
PMID 43161291 (Carreño-Gonzalez et al., Signal Transduct Target Ther 2026;11:543)
to this lane.

Reading the abstract live shows that naive reading is WRONG, and the correction is
the point of this part.  The paper's mechanism is explicitly STATE-DEPENDENT:
"Low EWSR1::ETS states foster tryptophan catabolism and accumulation of the
endogenous AHR agonist kynurenine".  DepMap lines are grown in standard culture in
the fusion-HIGH, proliferative state.  A floor-level IDO1/TDO2 in that state is what
the paper predicts, not evidence against it.

So Part B's result does not adjudicate the paper at all — it only characterises the
baseline state.  The question that DOES adjudicate it is: **does the entry step rise
when fusion activity falls?**  That is testable tonight, on a dataset built for
exactly this axis.

PRE-REGISTERED KILL CRITERIA — fixed before this script was run
================================================================
K-25-H0  FUSION-ACTIVITY ADEQUACY, EVALUATED FIRST.  The titration must demonstrably
         lower EWS::FLI1 activity: the canonical direct targets NR0B1 and NKX2-2
         must FALL in the highest-dose / longest-treatment arm relative to the
         0 nM control, and housekeeping (ACTB, GAPDH, RPL13A) must not.
         FAILS -> Part C is NOT TESTABLE and no verdict is given.

K-25-H1  THE ENTRY STEP IS NOT INDUCIBLE — the criterion that decides the lead.
         Single test: for each of IDO1, IDO2 and TDO2, Spearman of normalised
         expression against dTAG dose across the treated samples (fusion activity
         falls as dose rises), so a POSITIVE rho means induction on fusion loss.
         FIRES if NONE of the three is significantly positively correlated
         (p > 0.05 for all three).
         If it fires, `L-NAD-kmo` loses its mechanism in both fusion states and
         becomes an unexplained expression observation.
         If it does NOT fire, the axis is state-inducible, the paper's mechanism
         transfers at P1, and the register gains a mechanism it did not have.

K-25-H2  KMO ITSELF COLLAPSES WITH FUSION LOSS.  FIRES if KMO is significantly
         NEGATIVELY correlated with dose, i.e. the high baseline KMO is a
         fusion-HIGH property that disappears in precisely the state that would
         supply its substrate — which would mean the pathway can never be assembled
         in either state and the lead dies from the other end.

K-25-H3  THE AHR OUTPUT DOES NOT FOLLOW.  FIRES if the AHR-target score
         (CYP1A1, CYP1B1, TIPARP, AHRR, NQO1) is not positively correlated with
         dose.  The paper's readout is AHR pathway ACTIVATION; if the targets do
         not move, whatever happens to the enzymes is not reaching the receptor.
         Reported alongside AHR itself.

RESIDUAL SOURCE CORRELATION — disclosed in advance (ADR-0026)
--------------------------------------------------------------
GSE291060 shares TWO authors with PMID 43161291: Florencia Cidre-Aranaz and
Thomas G. Grünewald.  This is therefore NOT a fully independent source.  It is a
different experiment (degron titration for a plasticity study, PMID 41484205) in
which the kynurenine axis was not the question, which is why it is usable — but the
shared-laboratory correlation is real and is written down rather than discovered
later.  A second correlation: the clones are A673-derived (A2.2, B3.1), and A2.2 is
the same clone behind GSE291134, which night 5 used for `L-V34-HLAB`.  **The cell
background in this lane has still never left A673 on this axis.**

DATA
----
GEO GSE291060, salmon merged gene counts (164 samples) + sample metadata,
downloaded 2026-12-24.  Ensembl gene IDs resolved live against the Ensembl REST
API — no symbol-to-ID mapping is hardcoded or guessed.
Real data only.  No value in this script is simulated.
"""

import gzip
import json
import os
import sys
import time
import urllib.request

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
COUNTS = os.path.join(DATA, "GSE291060_salmon.merged.gene_counts.tsv.gz")
META = os.path.join(DATA, "GSE291060_sample_metadata.tsv.gz")

ENTRY = ["IDO1", "IDO2", "TDO2"]
PATH = ["KMO", "KYNU", "HAAO", "QPRT", "AFMID", "ACMSD"]
AHR_T = ["CYP1A1", "CYP1B1", "TIPARP", "AHRR", "NQO1"]
FUSION_TARGETS = ["NR0B1", "NKX2-2", "GLI1", "CAV1", "LOX", "CCND1"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A"]
EXTRA = ["AHR", "FLI1", "EWSR1", "NAMPT", "NAPRT", "CD38", "SLC7A5", "SLC7A11"]

WANT = ENTRY + PATH + AHR_T + FUSION_TARGETS + HOUSEKEEPING + EXTRA

verdict = {"sim": "25C", "date": "2026-12-24", "criteria": {},
           "disclosures": {
               "shared_authors_with_PMID_43161291":
                   ["Florencia Cidre-Aranaz", "Thomas G. Grunewald"],
               "cell_background": "A673-derived dTAG clones A2.2 and B3.1; A2.2 is "
                                  "the same clone as GSE291134 used on night 5",
               "note": "NOT a fully independent source; disclosed before the run."}}


def log(m):
    print(m, flush=True)


# ---------------------------------------------------------------- Ensembl IDs
def resolve_symbols(symbols):
    """Resolve HGNC symbols to Ensembl stable IDs via the Ensembl REST API.

    Nothing is hardcoded: if the API cannot be reached the run FAILS rather than
    falling back on a remembered identifier (golden rule 1).
    """
    out, failed = {}, []
    for s in symbols:
        url = ("https://rest.ensembl.org/xrefs/symbol/homo_sapiens/"
               f"{s}?content-type=application/json&object_type=gene")
        try:
            req = urllib.request.Request(url, headers={"User-Agent":
                                                       "research-client/1.0"})
            with urllib.request.urlopen(req, timeout=30) as fh:
                js = json.load(fh)
            ids = [x["id"] for x in js if str(x.get("id", "")).startswith("ENSG")]
            if ids:
                out[s] = ids[0]
            else:
                failed.append(s)
        except Exception as exc:  # noqa: BLE001
            failed.append(f"{s} ({exc})")
        time.sleep(0.12)
    return out, failed


log("=" * 78)
log("Sim 25 Part C — is the kynurenine ENTRY step inducible by fusion loss?")
log("GSE291060, EWS::FLI1 degron titration, 164 samples")
log("=" * 78)

log("\n[ids] resolving symbols against the Ensembl REST API (nothing hardcoded) ...")
sym2id, failed = resolve_symbols(WANT)
log(f"      resolved {len(sym2id)}/{len(WANT)}")
if failed:
    log(f"      UNRESOLVED (reported, never guessed): {failed}")
verdict["unresolved_symbols"] = failed
for g in ["NR0B1", "NKX2-2", "IDO1", "TDO2", "KMO", "ACTB"]:
    if g not in sym2id:
        sys.exit(f"FATAL: could not resolve {g} — cannot run the controls")

# ---------------------------------------------------------------- load
with gzip.open(META, "rt") as fh:
    meta = pd.read_csv(fh, sep="\t")
meta = meta.set_index("title")
log(f"\n[load] metadata: {len(meta)} samples")

with gzip.open(COUNTS, "rt") as fh:
    counts = pd.read_csv(fh, sep="\t", index_col=0)
log(f"[load] counts: {counts.shape[0]} genes x {counts.shape[1]} samples")

counts.index = [str(i).split(".")[0] for i in counts.index]
id2sym = {v: k for k, v in sym2id.items()}
present = [i for i in counts.index if i in id2sym]
log(f"[load] panel genes found in the matrix: {len(present)}/{len(sym2id)}")
absent = sorted(set(sym2id.values()) - set(present))
if absent:
    log(f"       ABSENT from matrix (reported, not zero-filled): "
        f"{[id2sym[a] for a in absent]}")
verdict["panel_genes_absent_from_matrix"] = [id2sym[a] for a in absent]

# CPM log1p on the full library, then subset
lib = counts.sum(axis=0)
cpm = np.log1p(counts.loc[present].div(lib, axis=1) * 1e6)
cpm.index = [id2sym[i] for i in cpm.index]
cpm = cpm.T  # samples x genes

shared = cpm.index.intersection(meta.index)
log(f"[load] samples matched to metadata: {len(shared)}")
if len(shared) < 0.9 * len(meta):
    sys.exit("FATAL: fewer than 90% of metadata samples found in the counts matrix")
cpm = cpm.loc[shared]
meta = meta.loc[shared]

treated = meta[meta["sample_group"].isin(["short_treatment", "long_treatment"])].copy()
treated["dose"] = pd.to_numeric(treated["dTAG_conc"], errors="coerce")
treated["days"] = pd.to_numeric(treated["days_treated"], errors="coerce")
treated["washout"] = pd.to_numeric(treated["days_washout"], errors="coerce")
treated = treated.dropna(subset=["dose"])
# Washout restores fusion activity, so it is NOT a fusion-low condition.
on_treatment = treated[treated["washout"] == 0]
log(f"[load] treated samples with dose: {len(treated)}; "
    f"on-treatment (no washout): {len(on_treatment)}")
log("       dose levels: "
    + json.dumps(on_treatment["dose"].value_counts().sort_index().to_dict()))

# ===========================================================================
# K-25-H0 — fusion-activity adequacy, EVALUATED FIRST
# ===========================================================================
log("\n" + "=" * 78)
log("K-25-H0 — FUSION-ACTIVITY ADEQUACY (evaluated FIRST)")
log("=" * 78)

top = on_treatment[(on_treatment["dose"] == on_treatment["dose"].max())
                   & (on_treatment["days"] == on_treatment["days"].max())]
ctl = on_treatment[on_treatment["dose"] == 0]
log(f"  highest-dose/longest arm: n = {len(top)} "
    f"({on_treatment['dose'].max():g} nM, {on_treatment['days'].max():g} d)")
log(f"  0 nM control arm:         n = {len(ctl)}")
if len(top) < 2 or len(ctl) < 2:
    sys.exit("FATAL: too few samples in the adequacy arms")

h0_rows = []
for g in FUSION_TARGETS + HOUSEKEEPING:
    if g not in cpm.columns:
        continue
    d = float(cpm.loc[top.index, g].mean() - cpm.loc[ctl.index, g].mean())
    h0_rows.append({"gene": g, "delta_log1pCPM": d,
                    "class": "fusion target" if g in FUSION_TARGETS
                             else "housekeeping"})
h0 = pd.DataFrame(h0_rows)
log("\n" + h0.to_string(index=False))
nr0b1 = float(h0.loc[h0["gene"] == "NR0B1", "delta_log1pCPM"].iloc[0])
nkx = float(h0.loc[h0["gene"] == "NKX2-2", "delta_log1pCPM"].iloc[0])
hk_max = float(h0.loc[h0["class"] == "housekeeping", "delta_log1pCPM"].abs().max())
H0_PASS = bool(nr0b1 < 0 and nkx < 0 and abs(nr0b1) > hk_max and abs(nkx) > hk_max)
log(f"\n  NR0B1 {nr0b1:+.3f}, NKX2-2 {nkx:+.3f}, max |housekeeping| {hk_max:.3f}")
log(f"  K-25-H0: {'PASSES' if H0_PASS else 'FAILS'}")
verdict["criteria"]["K-25-H0"] = {
    "name": "fusion-activity adequacy, evaluated first",
    "delta_NR0B1": nr0b1, "delta_NKX2_2": nkx, "max_abs_housekeeping": hk_max,
    "n_top_arm": int(len(top)), "n_control_arm": int(len(ctl)),
    "result": "PASSES" if H0_PASS else "FAILS"}

if not H0_PASS:
    log("  -> Part C NOT TESTABLE. Stopping per branch order.")
    for k in ["K-25-H1", "K-25-H2", "K-25-H3"]:
        verdict["criteria"][k] = {"result": "NOT TESTABLE (K-25-H0 failed)"}
    with open(os.path.join(HERE, "sim25C_verdict.json"), "w") as fh:
        json.dump(verdict, fh, indent=2, default=str)
    sys.exit(0)

# ===========================================================================
# K-25-H1 / H2 / H3 — dose-response of the kynurenine axis
# ===========================================================================
log("\n" + "=" * 78)
log("K-25-H1 / H2 / H3 — does the kynurenine axis respond to fusion loss?")
log("=" * 78)
log("  (positive rho = rises as dTAG dose rises = rises as fusion activity falls)")

rows = []
for g in ENTRY + PATH + AHR_T + ["AHR", "NAMPT", "NAPRT", "CD38",
                                 "SLC7A5", "SLC7A11"] + HOUSEKEEPING:
    if g not in cpm.columns:
        rows.append({"gene": g, "status": "ABSENT FROM MATRIX"})
        continue
    v = cpm.loc[on_treatment.index, g]
    rho, pv = stats.spearmanr(on_treatment["dose"], v)
    d_top = float(cpm.loc[top.index, g].mean() - cpm.loc[ctl.index, g].mean())
    rows.append({"gene": g, "status": "present",
                 "mean_ctl": float(cpm.loc[ctl.index, g].mean()),
                 "mean_top": float(cpm.loc[top.index, g].mean()),
                 "delta_top_vs_ctl": d_top,
                 "spearman_rho_vs_dose": float(rho), "p": float(pv)})
res = pd.DataFrame(rows)
res.to_csv(os.path.join(HERE, "partC_dose_response.csv"), index=False)
log("\n" + res.to_string(index=False))

# --- K-25-H1 ---------------------------------------------------------------
entry_hits = []
for g in ENTRY:
    r = res[res["gene"] == g]
    if r.empty or r.iloc[0].get("status") != "present":
        continue
    rr = r.iloc[0]
    if rr["p"] < 0.05 and rr["spearman_rho_vs_dose"] > 0:
        entry_hits.append((g, float(rr["spearman_rho_vs_dose"]), float(rr["p"]),
                           float(rr["delta_top_vs_ctl"])))
H1_FIRES = len(entry_hits) == 0
log(f"\n  >>> K-25-H1 (entry step not inducible): "
    f"{'FIRES' if H1_FIRES else 'does not fire'}")
for g, rho, pv, d in entry_hits:
    log(f"      {g}: rho {rho:+.3f}, p {pv:.3g}, top-vs-control {d:+.3f} log1pCPM")
verdict["criteria"]["K-25-H1"] = {
    "name": "the kynurenine entry step is not inducible by fusion loss",
    "inducible_entry_genes": [{"gene": g, "rho": rho, "p": pv, "delta": d}
                              for g, rho, pv, d in entry_hits],
    "result": "FIRES" if H1_FIRES else "does not fire"}

# --- K-25-H2 ---------------------------------------------------------------
kr = res[res["gene"] == "KMO"].iloc[0]
H2_FIRES = bool(kr["p"] < 0.05 and kr["spearman_rho_vs_dose"] < 0)
log(f"\n  >>> K-25-H2 (KMO collapses with fusion loss): "
    f"{'FIRES' if H2_FIRES else 'does not fire'} "
    f"[rho {kr['spearman_rho_vs_dose']:+.3f}, p {kr['p']:.3g}, "
    f"delta {kr['delta_top_vs_ctl']:+.3f}]")
verdict["criteria"]["K-25-H2"] = {
    "name": "KMO itself collapses with fusion loss",
    "rho": float(kr["spearman_rho_vs_dose"]), "p": float(kr["p"]),
    "delta_top_vs_ctl": float(kr["delta_top_vs_ctl"]),
    "result": "FIRES" if H2_FIRES else "does not fire"}

# --- K-25-H3 ---------------------------------------------------------------
tg = [g for g in AHR_T if g in cpm.columns]
score = cpm.loc[on_treatment.index, tg].mean(axis=1)
rho_a, p_a = stats.spearmanr(on_treatment["dose"], score)
H3_FIRES = bool(not (p_a < 0.05 and rho_a > 0))
log(f"\n  >>> K-25-H3 (AHR output does not follow): "
    f"{'FIRES' if H3_FIRES else 'does not fire'} "
    f"[AHR-target score vs dose: rho {rho_a:+.3f}, p {p_a:.3g}]")
log(f"      score: control {score[ctl.index].mean():.3f} -> "
    f"top arm {score[top.index].mean():.3f}")
verdict["criteria"]["K-25-H3"] = {
    "name": "the AHR transcriptional output does not follow",
    "targets": tg, "rho": float(rho_a), "p": float(p_a),
    "score_control": float(score[ctl.index].mean()),
    "score_top_arm": float(score[top.index].mean()),
    "result": "FIRES" if H3_FIRES else "does not fire"}

# --- per-arm detail, for the write-up --------------------------------------
log("\n  per-dose means (on-treatment samples only):")
detail = []
for dose, g in on_treatment.groupby("dose"):
    row = {"dose_nM": dose, "n": len(g)}
    for gene in ["NR0B1", "NKX2-2"] + ENTRY + ["KMO", "QPRT", "AHR"] + tg:
        if gene in cpm.columns:
            row[gene] = round(float(cpm.loc[g.index, gene].mean()), 3)
    detail.append(row)
dd = pd.DataFrame(detail)
dd.to_csv(os.path.join(HERE, "partC_per_dose.csv"), index=False)
log("\n" + dd.to_string(index=False))

with open(os.path.join(HERE, "sim25C_verdict.json"), "w") as fh:
    json.dump(verdict, fh, indent=2, default=str)
log("\n[done] verdict written to sim25C_verdict.json")
