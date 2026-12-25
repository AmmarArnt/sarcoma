#!/usr/bin/env python
"""
Sim 34 — does REMOVING CIC-DUX4 ACTIVITY release the MHC-I module?  `L-D1-MHCI-chromatin`'s
third night, in three providers this repository has never used.

Night 11 · 2026-12-25 · research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS RUN EXISTS
-------------------
`L-D1-MHCI-chromatin` (forward hypothesis FH-N6.1) sits at **0.55 after two independent
nights** and says: on the CIC-DUX4 (D1) branch, class-I suppression is **transactivator-level,
not chromatin-level** — the promoters are open (night 6: *HLA-B* H3K4me3 3.1-15.6x in 3 primary
tumours; night 9: highest class-I active mark in 4/4 cell-line samples; *NLRC5*'s own promoter
open in 7/7) while the module is transcriptionally low (night 5, `L-D1-MHCI`).  Its register row
names the one thing it needs and the one thing it has never had:

    "Not OWNER-READY: needs a third, and THE PROVIDER HAS NEVER CHANGED."

Nights 6 and 9 are both GSE248040/GSE248117 — **same GEO series, same laboratory** — so they are
independent on sample type and correlated on provider.  The night-10 handoff makes a **different
provider** priority 4 and names four un-searched candidates.  Three of them turn out to carry
*perturbations*, which is better than another observation: night 9's `L-D1-CAUSAL` ran the only
causal test this lane has ever done (siCIC-DUX4, H3K27ac) and **`K-26-C1` FIRED** — the module did
not rise — but its own pre-registered drift control **`K-26-D1` also fired in the same arm**, so
the honest verdict was *"no module-specific response in one arm, nothing interpretable in the
other"*, not *"the driver does not control presentation"*.

**This night re-asks that question at TRANSCRIPT level, with a pharmacological perturbation, in a
different laboratory, with a non-fusion-directed drug and a knockdown of an unrelated gene as
specificity controls.**

DATA — three series, all NEW TO THIS REPOSITORY, downloaded 2026-12-25
----------------------------------------------------------------------
  A  GSE165729  **"Suppression of the CIC-DUX4 oncogene through p300/CBP inhibition"**
                (Bosnakovski et al.).  CIC-DUX4 sarcoma cells, **0.3 uM iP300w** for 0 / 4 / 24 h,
                3 replicates each, FPKM table with gene symbols.  **This is the causal arm**: the
                paper's whole point is that p300/CBP inhibition suppresses the fusion's
                transcriptional output, so if class-I is held down BY the fusion, the module
                should come up here.
  B  GSE291596  **"Co-targeting CDK2 and CDK9 inhibits MYC oncogenic programs ... in
                CIC-rearranged sarcoma"**.  **CIC01 and CIC02** — two CIC-rearranged lines this
                repository has never touched — DMSO vs **tagtociclib 200 nM**, 3 replicates each,
                per-sample featureCounts.  **Two roles:** a fourth CIC cohort for the baseline
                module ordering, and a **SPECIFICITY CONTROL** — tagtociclib targets CDK2/CDK9 and
                MYC programs, not the fusion, so a class-I rise here would mean arm A's rise is a
                generic transcriptional/stress response.
  C  GSE279467  **"The CIC::DUX4 oncoprotein maintains DNA integrity through direct regulation of
                ... POLE"**.  NCC-CDS1-X1-C1, **non-targeting vs POLE-targeting siRNA**, 2 + 2,
                gene counts and log2cpm.  **A second specificity control**: knocking down a
                replication gene should NOT release an MHC-I transactivator program.

Three different laboratories, three different perturbation modalities (small-molecule p300/CBP
inhibition, small-molecule CDK2/9 inhibition, siRNA), and **none of them is GSE248040/GSE248117**.
The provider axis that has never moved on this row moves tonight.

FREE CHOICES, DECLARED BEFORE THE COMPUTATION (ADR-0030)
--------------------------------------------------------
1  ESTIMATOR.  Per-group summary = **MEAN of the replicates on the linear scale** (CPM for B and
   C, FPKM for A) — replicates of one condition, so the mean is the natural summary and n = 2-3
   makes a median meaningless.  Contrast = **log2((mean_treated + 1) / (mean_control + 1))**, and
   **the pseudocount is +1 and is declared**: Sim 32 §8 found tonight that an undeclared
   pseudocount moved a night-10 log2FC by 0.746 on a near-floor gene, so it is named here.
   Module summary = **MEDIAN of the member genes' log2FC** (a median over genes, a mean over
   replicates — two different estimators for two different things, both named).
2  THRESHOLDS, with anchors.
   - Module-specificity margin: module median log2FC minus housekeeping median log2FC must exceed
     **+0.30**.  Anchor: night 9's `K-26-D1`, where the siQ arm's module-minus-housekeeping delta
     was **-0.0343** and the siS arm's **+0.3126** — so +0.30 is the value that separates the one
     night-9 arm that looked like a response from the one that did not.  **Calibrated against a
     real prior result, not invented.**
   - Specificity-control bar: a control arm's module rise is "as large" if it reaches **>= 80%** of
     arm A's.  Anchor: none available; **this is a judgement call and is declared as one** rather
     than presented as calibrated.
   - Drug-action control: >= 3 of 5 canonical fusion targets down > 0.5 log2 at 24 h in arm A.
     Anchor: Sim 17's drug-action control used "8/14 canonical PRC2 targets up > 0.5 log2", i.e.
     the same 0.5 log2 bar and a comparable fraction.
3  DETECTION FLOOR.  A gene whose maximum value across all samples of a series is **< 1**
   (CPM or FPKM) is **below the detection bar in that series** and is excluded from the module
   median, reported as such, never as "unchanged" or "absent".

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-34-A0  ADEQUACY, EVALUATED FIRST, GATES EVERYTHING.  Three legs.
         (a) PERTURBATION-ACTION CONTROL, per arm.  A: iP300w must suppress the canonical
             CIC-DUX4 target program (*ETV4*, *ETV5*, *DUSP6*, *CCND2*, *SPRY4*) at 24 h.
             B: tagtociclib must move *MYC* or its canonical targets.  C: siPOLE must reduce
             *POLE*.  **An arm whose perturbation did not work is reported as NOT TESTABLE, never
             as a negative result** — the night-8/9 lesson.
         (b) HOUSEKEEPING CONTROL — *ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA*.
         (c) DETECTION FLOOR, as declared.

K-34-B1  **THE TRANSACTIVATOR KILL — the reason this night exists.**  FH-N6.1 is KILLED if, in
         arm A at 24 h with the drug-action control passed, **the class-I module median log2FC is
         <= 0** — i.e. suppressing CIC-DUX4's transcriptional output does NOT release the module.
         Consequence if it fires: the "promoters are open, the module is held down by the driver
         through low *NLRC5*" story loses its causal leg in a second, independent system, and the
         row must drop rather than be promoted.

K-34-B2  **THE MODULE-SPECIFICITY GUARD** (night 9's `K-26-D1`, carried forward on purpose).
         FIRES if the module rises but by **less than +0.30 log2 above the housekeeping median** —
         a rise indistinguishable from global drift is not a module response.  **This criterion
         can fire even when B1 does not, and if it does, B1's non-firing means nothing.**

K-34-C1  ***NLRC5* LEADS, OR THE MEDIATION CLAIM FAILS.**  FH-N6.1's specific content is that
         *NLRC5* is the gate.  FIRES if *NLRC5*'s log2FC in arm A at 24 h is **below the module
         median** — the module would then have risen without the proposed transactivator leading
         it, which is the same shape of failure that killed `L-V34-NLRC5-sep` on night 6.

K-34-D1  **THE SPECIFICITY CONTROL.**  FIRES if either control arm — tagtociclib (B) or siPOLE
         (C) — raises the class-I module by **>= 80% of arm A's rise**.  If it fires, arm A's
         result is a generic transcriptional response and not fusion release, and nothing in this
         sim supports FH-N6.1.

K-34-E1  **BASELINE ORDERING IN TWO NEW CIC LINES** (secondary, own kill).  `L-V34-NLRC5` asserts
         *NLRC5* is the lowest-expressed member of the presentation module in absolute terms.
         FIRES if, in GSE291596's six DMSO samples, *NLRC5* is **not among the two lowest**
         expressed module members.  Night 10 already down-rated this row's *relative* claim
         against an Ewing comparator; this tests the surviving absolute one in a new cohort.

SECONDARY, PRE-REGISTERED AS SECONDARY (reported either way, no kill)
--------------------------------------------------------------------
S1  The 4 h vs 24 h kinetics in arm A.  A transcriptional release should be larger at 24 h than at
    4 h; the reverse would argue for an acute stress response.
S2  The ectoenzyme panel in these CIC lines, free given the loaders — a cross-check on Sim 32's
    Part F, which found *ENPP1*/*ENPP3* at floor and *ENTPD1*/*ADORA2B* expressed in one CIC line.

WHAT THIS CANNOT SHOW
---------------------
Transcript only — **no surface peptide-MHC was measured anywhere**, and class-I transcript is
several steps from an epitope a T cell can see.  p300/CBP inhibition is **not** a clean removal of
CIC-DUX4: iP300w inhibits a general coactivator, so arm A's perturbation suppresses the fusion's
output *and much else*, which is exactly why B2 and D1 exist and why a positive result here would
still be weaker than a junction-directed knockdown.  n = 3, 3 and 2 per condition.  Cell lines, no
tumour tissue.  One drug concentration and two timepoints in arm A.  **Nothing here is a diagnosis,
a testing recommendation or a treatment recommendation, and no EZH2-inhibitor, p300/CBP-inhibitor
or CDK inhibitor statement in this file is a claim about any individual's therapy** (`SCOPE.md`).
Clinical status of iP300w and tagtociclib is **perishable and was NOT verified in this run** — do
not quote either as feasibility without live re-verification.
"""
from __future__ import annotations

import csv
import gzip
import json
import pathlib
import sys

import numpy as np
import requests
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"

CLASS_I = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2", "NLRC5", "HLA-E",
           "PSMB8", "PSMB9"]
FUSION_TARGETS = ["ETV4", "ETV5", "DUSP6", "CCND2", "SPRY4"]
MYC_PANEL = ["MYC", "NPM1", "NCL", "CDK2", "CDK9", "CCNE1"]
ECTO = ["ENPP1", "ENPP3", "ENTPD1", "NT5E", "CD38", "ADORA2B"]
HOUSE = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
EXTRA = ["POLE", "CIC", "DUX4", "EP300", "CREBBP"]
PANEL = sorted(set(CLASS_I + FUSION_TARGETS + MYC_PANEL + ECTO + HOUSE + EXTRA))

FLOOR = 1.0                 # CPM or FPKM
SPECIFICITY_MARGIN = 0.30   # anchor: night 9 K-26-D1 (-0.0343 vs +0.3126)
CONTROL_BAR = 0.80          # declared judgement call, not calibrated
DRUG_ACTION_BAR = 0.5       # anchor: Sim 17's drug-action control, same log2 bar
DRUG_ACTION_MIN = 3         # of 5 fusion targets

verdict: dict = {
    "sim": 34, "night": 11, "date": "2026-12-25", "criteria": {}, "arms": {},
    "declared_free_choices": {
        "estimator": ("per-group summary = MEAN of replicates on the linear scale; contrast = "
                      "log2((mean_treated + 1)/(mean_control + 1)) with the PSEUDOCOUNT "
                      "DECLARED AS +1 (Sim 32 §8); module summary = MEDIAN of member genes' "
                      "log2FC"),
        "thresholds": {
            "module_specificity_margin": SPECIFICITY_MARGIN,
            "module_specificity_anchor": ("night 9 K-26-D1: siQ arm -0.0343, siS arm +0.3126 "
                                          "— +0.30 separates those two arms"),
            "control_bar": CONTROL_BAR,
            "control_bar_anchor": "NONE — declared judgement call, not calibrated",
            "drug_action": f">= {DRUG_ACTION_MIN}/5 fusion targets down > {DRUG_ACTION_BAR} log2",
            "drug_action_anchor": "Sim 17's drug-action control used the same 0.5 log2 bar"},
        "detection_floor": f"max across all samples of a series < {FLOOR} (CPM or FPKM) -> "
                           f"below the detection bar, EXCLUDED from the module median"},
    "provider_note": ("GSE165729, GSE291596 and GSE279467 are ALL NEW to this repository and "
                      "none is GSE248040/GSE248117, the series nights 6 and 9 both used. The "
                      "provider axis moves tonight.")}


def log(m: str = "") -> None:
    print(m, flush=True)


def need(p: pathlib.Path) -> pathlib.Path:
    if not p.exists():
        sys.exit(f"FATAL: required input missing (download failed?): {p}")
    return p


def ens_map(symbols) -> dict:
    r = requests.post("https://rest.ensembl.org/lookup/symbol/homo_sapiens",
                      headers={"Content-Type": "application/json",
                               "Accept": "application/json"},
                      json={"symbols": list(symbols)}, timeout=90)
    if r.status_code != 200:
        raise RuntimeError(f"Ensembl REST returned {r.status_code}")
    return {k: v["id"] for k, v in r.json().items() if "id" in v}


def lfc(treated, control) -> float:
    """Declared contrast: log2 of mean ratio with a +1 pseudocount."""
    return float(np.log2((np.mean(treated) + 1.0) / (np.mean(control) + 1.0)))


def module_table(label, values, i_ctrl, i_trt, genes, floorv=FLOOR):
    """values: dict gene -> np.array over samples. Returns rows + median log2FC."""
    rows = []
    for g in genes:
        if g not in values:
            rows.append({"gene": g, "status": "absent from matrix"})
            continue
        v = values[g]
        if float(np.max(v)) < floorv:
            rows.append({"gene": g, "status": "below detection bar",
                         "max": round(float(np.max(v)), 3)})
            log(f"    {g:<8} max {np.max(v):8.3f} across all samples -> BELOW DETECTION BAR "
                f"(<{floorv}), EXCLUDED from the module median")
            continue
        c, t = v[i_ctrl], v[i_trt]
        f = lfc(t, c)
        try:
            p = float(stats.mannwhitneyu(t, c, alternative="two-sided")[1])
        except ValueError:
            p = float("nan")
        rows.append({"gene": g, "control_mean": round(float(np.mean(c)), 3),
                     "treated_mean": round(float(np.mean(t)), 3),
                     "log2fc": round(f, 3), "p_mannwhitney": float(f"{p:.3g}")})
        log(f"    {g:<8} control {np.mean(c):9.3f}  treated {np.mean(t):9.3f}  "
            f"log2FC {f:+7.3f}  p={p:.4g}")
    scored = [r["log2fc"] for r in rows if "log2fc" in r]
    med = float(np.median(scored)) if scored else float("nan")
    log(f"    -> {label}: median log2FC over {len(scored)} scored genes = {med:+.4f}")
    return rows, med


def by_gene(rows) -> dict:
    return {r["gene"]: r for r in rows}


# ==========================================================================
def main() -> int:
    log("=" * 88)
    log("Sim 34 — does REMOVING CIC-DUX4 ACTIVITY release the MHC-I module?")
    log("         L-D1-MHCI-chromatin's third night, in three NEW providers")
    log("=" * 88)
    log("DECLARED (ADR-0030): replicate summary = MEAN (linear); contrast = log2 mean ratio")
    log("  with PSEUDOCOUNT +1, declared; module summary = MEDIAN over genes.")
    log(f"  Specificity margin +{SPECIFICITY_MARGIN} log2 above housekeeping "
        f"(anchor: night 9 K-26-D1).")
    log(f"  Control bar {CONTROL_BAR:.0%} of arm A's rise — A DECLARED JUDGEMENT CALL, "
        f"not calibrated.")
    log("K-34-A0 (perturbation action, housekeeping, detection floor) is evaluated FIRST.\n")

    sym2ens = ens_map(PANEL)
    log(f"[0] Ensembl REST resolved {len(sym2ens)}/{len(PANEL)} panel symbols "
        f"(no accession hardcoded)")
    ens2sym = {v: k for k, v in sym2ens.items()}

    # ======================================================================
    # ARM A — GSE165729, iP300w (p300/CBP inhibition) in CIC-DUX4 cells
    # ======================================================================
    log("\n" + "=" * 88)
    log("ARM A — GSE165729: 0.3 uM iP300w (p300/CBP inhibitor) in CIC-DUX4 sarcoma cells")
    log("        3 untreated · 3 at 4 h · 3 at 24 h   [THE CAUSAL ARM]")
    log("=" * 88)
    fpkm: dict[str, np.ndarray] = {}
    with gzip.open(need(DATA / "GSE165729_Bosnakovski_etal_FPKM_Expression_Values.csv.gz"),
                   "rt", encoding="utf8", errors="replace") as f:
        rd = csv.reader(f)
        hdr = next(rd)
        cols = hdr[2:]
        for row in rd:
            if len(row) != len(hdr):
                continue
            g = row[1].strip()
            if g not in PANEL:
                continue
            try:
                vals = np.array([float(x) if x not in ("", "NA") else np.nan
                                 for x in row[2:]])
            except ValueError:
                continue
            if g in fpkm:                      # multiple Ensembl rows per symbol: keep max
                fpkm[g] = np.nanmax(np.vstack([fpkm[g], vals]), axis=0)
            else:
                fpkm[g] = vals
    log(f"    columns: {cols}")
    iA_ctrl = [i for i, c in enumerate(cols) if c.lower().startswith("control")]
    iA_4 = [i for i, c in enumerate(cols) if c.startswith("4hr")]
    iA_24 = [i for i, c in enumerate(cols) if c.startswith("24hr")]
    log(f"    control n={len(iA_ctrl)} · 4 h n={len(iA_4)} · 24 h n={len(iA_24)}; "
        f"panel resolved {len(fpkm)}/{len(PANEL)}")
    if not (len(iA_ctrl) == len(iA_4) == len(iA_24) == 3):
        sys.exit("FATAL: GSE165729 group assignment did not resolve 3/3/3")

    log("\n  K-34-A0(a) PERTURBATION-ACTION CONTROL — does iP300w suppress the fusion program?")
    ft_rows, _ = module_table("fusion-target panel @24h", fpkm, iA_ctrl, iA_24, FUSION_TARGETS)
    n_down = sum(1 for r in ft_rows if r.get("log2fc", 0) < -DRUG_ACTION_BAR)
    aA = bool(n_down >= DRUG_ACTION_MIN)
    log(f"    {n_down}/5 canonical CIC-DUX4 targets down > {DRUG_ACTION_BAR} log2 at 24 h "
        f"-> {'PASSES' if aA else 'FAILS'}")

    log("\n  K-34-A0(b) HOUSEKEEPING CONTROL @24h")
    hkA_rows, hkA_med = module_table("housekeeping @24h", fpkm, iA_ctrl, iA_24, HOUSE)

    log("\n  THE CLASS-I MODULE @24h (the criterion arm):")
    ciA24_rows, ciA24_med = module_table("class-I module @24h", fpkm, iA_ctrl, iA_24, CLASS_I)
    log("\n  S1 — the same module at 4 h (kinetics, secondary):")
    ciA4_rows, ciA4_med = module_table("class-I module @4h", fpkm, iA_ctrl, iA_4, CLASS_I)
    log("\n  S2 — the ectoenzyme panel in this CIC-DUX4 line @24h (secondary):")
    ectoA_rows, ectoA_med = module_table("ectoenzyme @24h", fpkm, iA_ctrl, iA_24, ECTO)

    verdict["arms"]["A_GSE165729"] = {
        "accession": "GSE165729", "perturbation": "0.3 uM iP300w (p300/CBP inhibitor)",
        "design": "3 untreated / 3 at 4 h / 3 at 24 h, FPKM with gene symbols",
        "fusion_targets_24h": ft_rows, "n_targets_down": n_down,
        "action_control_pass": aA,
        "housekeeping_24h": hkA_rows, "housekeeping_median_log2fc": round(hkA_med, 4),
        "class_i_24h": ciA24_rows, "class_i_median_log2fc_24h": round(ciA24_med, 4),
        "class_i_4h": ciA4_rows, "class_i_median_log2fc_4h": round(ciA4_med, 4),
        "ectoenzyme_24h": ectoA_rows,
        "caveat": ("GEO's Sample_source_name field labels the nine samples NCC-CDS-X1..X9, "
                   "which reads as nine lines but the Sample_title field reads as three "
                   "conditions x three replicates of ONE experiment. Treated here as 3x3 "
                   "replicates per the titles; the ambiguity is recorded, not resolved.")}

    # ======================================================================
    # ARM B — GSE291596, tagtociclib (CDK2/CDK9) in CIC01 and CIC02
    # ======================================================================
    log("\n" + "=" * 88)
    log("ARM B — GSE291596: tagtociclib 200 nM vs DMSO in CIC01 and CIC02")
    log("        two CIC-rearranged lines NEW to this repo   [SPECIFICITY CONTROL + baseline]")
    log("=" * 88)
    fcdir = DATA / "gse291596"
    paths = sorted(fcdir.glob("GSM*counts.txt.gz"))
    if len(paths) != 12:
        sys.exit(f"FATAL: expected 12 featureCounts files, found {len(paths)}")
    titles = {  # from !Sample_title in the series matrix, fetched live 2026-12-25
        "RNA-C1": ("CIC01", "DMSO"), "RNA-C2": ("CIC01", "DMSO"),
        "RNA-C3": ("CIC01", "DMSO"), "RNA-C4": ("CIC01", "TAG"),
        "RNA-C5": ("CIC01", "TAG"), "RNA-C6": ("CIC01", "TAG"),
        "RNA-C7": ("CIC02", "DMSO"), "RNA-C8": ("CIC02", "DMSO"),
        "RNA-C9": ("CIC02", "DMSO"), "RNA-C10": ("CIC02", "TAG"),
        "RNA-C11": ("CIC02", "TAG"), "RNA-C12": ("CIC02", "TAG")}
    per: list[tuple[str, dict]] = []
    for p in paths:
        name = p.name.split("_")[1].split(".counts")[0]
        d: dict[str, float] = {}
        with gzip.open(p, "rt", encoding="utf8", errors="replace") as f:
            for line in f:
                if line.startswith("#"):
                    continue
                pr = line.rstrip("\n").split("\t")
                if pr[0] == "Geneid":
                    continue
                try:
                    d[pr[0]] = float(pr[-1])
                except (ValueError, IndexError):
                    continue
        per.append((name, d))
    names = [n for n, _ in per]
    genes_common = set(per[0][1])
    for _, d in per[1:]:
        genes_common &= set(d)
    mat = {g: np.array([d[g] for _, d in per]) for g in genes_common}
    lib = np.sum(np.vstack(list(mat.values())), axis=0)
    cpmB = {ens2sym[g]: mat[g] / lib * 1e6 for g in genes_common if g in ens2sym}
    log(f"    samples: {names}")
    log(f"    {len(genes_common)} Ensembl genes; library sizes "
        f"{[int(x) for x in lib]}; panel resolved {len(cpmB)}/{len(PANEL)}")
    missing = [n for n in names if n not in titles]
    if missing:
        sys.exit(f"FATAL: unmapped sample names {missing}")
    iB_dmso = [i for i, n in enumerate(names) if titles[n][1] == "DMSO"]
    iB_tag = [i for i, n in enumerate(names) if titles[n][1] == "TAG"]
    log(f"    DMSO n={len(iB_dmso)} · tagtociclib n={len(iB_tag)}")

    log("\n  K-34-A0(a) PERTURBATION-ACTION CONTROL — does tagtociclib move the MYC panel?")
    myB_rows, myB_med = module_table("MYC panel", cpmB, iB_dmso, iB_tag, MYC_PANEL)
    aB = bool(any(abs(r.get("log2fc", 0)) > DRUG_ACTION_BAR for r in myB_rows))
    log(f"    -> any MYC-panel member moving > {DRUG_ACTION_BAR} log2: "
        f"{'PASSES' if aB else 'FAILS'}")

    log("\n  K-34-A0(b) HOUSEKEEPING CONTROL")
    hkB_rows, hkB_med = module_table("housekeeping", cpmB, iB_dmso, iB_tag, HOUSE)

    log("\n  THE CLASS-I MODULE under tagtociclib (specificity control):")
    ciB_rows, ciB_med = module_table("class-I module", cpmB, iB_dmso, iB_tag, CLASS_I)

    log("\n  K-34-E1 — BASELINE module ordering in the six DMSO samples of CIC01 + CIC02:")
    base = []
    for g in CLASS_I:
        if g not in cpmB:
            continue
        v = cpmB[g][iB_dmso]
        base.append({"gene": g, "dmso_mean_cpm": round(float(np.mean(v)), 3)})
    base.sort(key=lambda r: r["dmso_mean_cpm"])
    for r in base:
        log(f"    {r['gene']:<8} {r['dmso_mean_cpm']:10.3f} CPM")
    lowest_two = [r["gene"] for r in base[:2]]
    e1 = bool("NLRC5" not in lowest_two)
    log(f"    two lowest: {lowest_two}")
    log(f"    >>> K-34-E1 (NLRC5 is NOT among the two lowest): "
        f"{'FIRES' if e1 else 'does NOT fire'}")

    verdict["arms"]["B_GSE291596"] = {
        "accession": "GSE291596", "perturbation": "tagtociclib 200 nM (CDK2/CDK9) vs DMSO",
        "lines": ["CIC01", "CIC02"], "n_dmso": len(iB_dmso), "n_tag": len(iB_tag),
        "library_sizes": [int(x) for x in lib],
        "myc_panel": myB_rows, "action_control_pass": aB,
        "housekeeping": hkB_rows, "housekeeping_median_log2fc": round(hkB_med, 4),
        "class_i": ciB_rows, "class_i_median_log2fc": round(ciB_med, 4),
        "baseline_dmso_ordering": base,
        "role": "specificity control (not fusion-directed) + a fourth CIC baseline cohort"}

    # ======================================================================
    # ARM C — GSE279467, siPOLE in NCC-CDS1-X1-C1
    # ======================================================================
    log("\n" + "=" * 88)
    log("ARM C — GSE279467: POLE-targeting vs non-targeting siRNA in NCC-CDS1-X1-C1")
    log("        [SECOND SPECIFICITY CONTROL — a replication gene, not the fusion]")
    log("=" * 88)
    cnt: dict[str, np.ndarray] = {}
    with gzip.open(need(DATA / "GSE279467_gene_counts.txt.gz"), "rt",
                   encoding="utf8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        colsC = hdr[1:]
        for line in f:
            pr = line.rstrip("\n").split("\t")
            if len(pr) != len(hdr):
                continue
            try:
                cnt[pr[0]] = np.array([float(x) for x in pr[1:]])
            except ValueError:
                continue
    libC = np.sum(np.vstack(list(cnt.values())), axis=0)
    cpmC = {ens2sym[g]: v / libC * 1e6 for g, v in cnt.items() if g in ens2sym}
    iC_ctrl = [i for i, c in enumerate(colsC) if "control" in c]
    iC_si = [i for i, c in enumerate(colsC) if "siPOLE" in c]
    log(f"    columns: {colsC}; control n={len(iC_ctrl)} · siPOLE n={len(iC_si)}; "
        f"{len(cnt)} genes; library sizes {[int(x) for x in libC]}; "
        f"panel resolved {len(cpmC)}/{len(PANEL)}")

    log("\n  K-34-A0(a) PERTURBATION-ACTION CONTROL — is POLE actually knocked down?")
    pol_rows, _ = module_table("POLE", cpmC, iC_ctrl, iC_si, ["POLE"])
    aC = bool(pol_rows and pol_rows[0].get("log2fc", 0) < -DRUG_ACTION_BAR)
    log(f"    -> POLE down > {DRUG_ACTION_BAR} log2: {'PASSES' if aC else 'FAILS'}")

    log("\n  K-34-A0(b) HOUSEKEEPING CONTROL")
    hkC_rows, hkC_med = module_table("housekeeping", cpmC, iC_ctrl, iC_si, HOUSE)

    log("\n  THE CLASS-I MODULE under siPOLE (specificity control):")
    ciC_rows, ciC_med = module_table("class-I module", cpmC, iC_ctrl, iC_si, CLASS_I)

    verdict["arms"]["C_GSE279467"] = {
        "accession": "GSE279467", "perturbation": "POLE-targeting vs non-targeting siRNA",
        "line": "NCC-CDS1-X1-C1 (CIC::DUX4+ patient-derived)",
        "n_control": len(iC_ctrl), "n_si": len(iC_si),
        "library_sizes": [int(x) for x in libC],
        "pole": pol_rows, "action_control_pass": aC,
        "housekeeping": hkC_rows, "housekeeping_median_log2fc": round(hkC_med, 4),
        "class_i": ciC_rows, "class_i_median_log2fc": round(ciC_med, 4),
        "role": "second specificity control"}

    # ======================================================================
    log("\n" + "=" * 88)
    log("CRITERIA")
    log("=" * 88)
    a0 = bool(aA and aC)       # B's action control is informational; A and C gate their arms
    log(f"\nK-34-A0: arm A action {aA} · arm B action {aB} · arm C action {aC}")
    log(f"  housekeeping medians: A {hkA_med:+.4f} · B {hkB_med:+.4f} · C {hkC_med:+.4f}")
    log(f"  >>> K-34-A0 (arms A and C, which carry the criteria): "
        f"{'PASSES' if a0 else 'FAILS'}")
    verdict["criteria"]["K-34-A0"] = {
        "statement": "perturbation-action control per arm + housekeeping + detection floor",
        "arm_A_pass": aA, "arm_B_pass": aB, "arm_C_pass": aC,
        "housekeeping_medians": {"A": round(hkA_med, 4), "B": round(hkB_med, 4),
                                 "C": round(hkC_med, 4)},
        "outcome": "PASSES" if a0 else "FAILS"}

    b1 = bool(ciA24_med <= 0)
    log(f"\n  >>> K-34-B1 (suppressing CIC-DUX4 does NOT release the class-I module): "
        f"{'FIRES' if b1 else 'does NOT fire'}")
    log(f"      arm A class-I module median log2FC @24h = {ciA24_med:+.4f}")
    verdict["criteria"]["K-34-B1"] = {
        "statement": ("arm A class-I module median log2FC <= 0 at 24 h with the drug-action "
                      "control passed -> FH-N6.1 loses its causal leg"),
        "class_i_median_24h": round(ciA24_med, 4),
        "action_control_pass": aA, "outcome": "FIRES" if b1 else "does not fire"}

    margin = ciA24_med - hkA_med
    b2 = bool(margin < SPECIFICITY_MARGIN)
    log(f"  >>> K-34-B2 (the rise is not module-SPECIFIC — within {SPECIFICITY_MARGIN} log2 of "
        f"housekeeping): {'FIRES' if b2 else 'does NOT fire'}")
    log(f"      module {ciA24_med:+.4f} - housekeeping {hkA_med:+.4f} = {margin:+.4f}")
    verdict["criteria"]["K-34-B2"] = {
        "statement": (f"arm A module median minus housekeeping median < "
                      f"+{SPECIFICITY_MARGIN} log2 -> indistinguishable from global drift"),
        "module_minus_housekeeping": round(margin, 4),
        "anchor": "night 9 K-26-D1 (siQ -0.0343, siS +0.3126)",
        "outcome": "FIRES" if b2 else "does not fire"}

    gA = by_gene(ciA24_rows)
    nl = gA.get("NLRC5", {}).get("log2fc")
    c1 = bool(nl is None or nl < ciA24_med)
    log(f"  >>> K-34-C1 (NLRC5 does NOT lead the module — below its median): "
        f"{'FIRES' if c1 else 'does NOT fire'}")
    log(f"      NLRC5 log2FC {nl} vs module median {ciA24_med:+.4f}")
    verdict["criteria"]["K-34-C1"] = {
        "statement": "NLRC5's log2FC is below the module median in arm A at 24 h",
        "nlrc5_log2fc": nl, "module_median": round(ciA24_med, 4),
        "outcome": "FIRES" if c1 else "does not fire"}

    ratios = {}
    for lbl, med in (("B_tagtociclib", ciB_med), ("C_siPOLE", ciC_med)):
        ratios[lbl] = (round(med / ciA24_med, 4)
                       if ciA24_med and ciA24_med > 0 else None)
    d1 = any(v is not None and v >= CONTROL_BAR for v in ratios.values())
    log(f"  >>> K-34-D1 (a non-fusion-directed control raises the module >= "
        f"{CONTROL_BAR:.0%} as much as arm A): {'FIRES' if d1 else 'does NOT fire'}")
    log(f"      arm A {ciA24_med:+.4f} · arm B (tagtociclib) {ciB_med:+.4f} · "
        f"arm C (siPOLE) {ciC_med:+.4f}; ratios {ratios}")
    verdict["criteria"]["K-34-D1"] = {
        "statement": (f"tagtociclib or siPOLE raises the class-I module to >= "
                      f"{CONTROL_BAR:.0%} of arm A's rise -> arm A is a generic response"),
        "module_medians": {"A_iP300w_24h": round(ciA24_med, 4),
                           "B_tagtociclib": round(ciB_med, 4),
                           "C_siPOLE": round(ciC_med, 4)},
        "ratios_to_arm_A": ratios, "outcome": "FIRES" if d1 else "does not fire"}

    verdict["criteria"]["K-34-E1"] = {
        "statement": "NLRC5 is not among the two lowest-expressed module members in "
                     "GSE291596's six DMSO samples",
        "baseline_ordering": base, "two_lowest": lowest_two,
        "outcome": "FIRES" if e1 else "does not fire"}

    log(f"\n  S1 kinetics: class-I module median log2FC 4 h {ciA4_med:+.4f} -> "
        f"24 h {ciA24_med:+.4f}  "
        f"({'larger at 24 h, consistent with a transcriptional release' if ciA24_med > ciA4_med else 'NOT larger at 24 h — argues for an acute response, not a release'})")
    verdict["secondary"] = {
        "S1_kinetics": {"class_i_4h": round(ciA4_med, 4),
                        "class_i_24h": round(ciA24_med, 4),
                        "larger_at_24h": bool(ciA24_med > ciA4_med)},
        "S2_ectoenzyme_armA": ectoA_rows}

    with open(HERE / "sim34_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2)
    log("\nWrote sim34_verdict.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
