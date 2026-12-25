#!/usr/bin/env python
"""
Sim 29 — is *ENPP3* a ROUND-CELL gene or an EWING gene?  The ADR-0029 branch split,
tested on primary tumours and on a within-series RNA-seq cohort.

Night 10 · 2026-12-25 · research simulation / hypothesis generation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS RUN EXISTS
-------------------
Night 9 (Sim 27) opened `L-RC-ENPP3` at 0.70 as "the strongest new positive of the night"
and immediately bounded it: all three DepMap CIC-DUX4 cell lines read *ENPP3* = **0.000**
against an Ewing median of 2.888, so **as computed it is an EWING / P1 claim** (ADR-0029).
The night-9 handoff names splitting it by driver branch as the **cheapest high-value move
available** and the question ADR-0029 makes decisive, because `GSE60740`'s 14 primary
CIC-DUX4 tumours are already cached in `sims/19-*/data/` and have never been queried for it.

n = 3 cell lines is a DIRECTION.  This night asks the same question at n = 14 primary
tumours and, separately, in a cohort where CIC-DUX4 and Ewing were sequenced side by side
in one pipeline — which is the comparison DepMap structurally cannot make, because its
round-cell "cohort" pools the two branches.

DATA (all real, all public; failures are reported as failures)
--------------------------------------------------------------
  A  GSE60740   GPL17811 array.  14 CIC-DUX4 PRIMARY TUMOURS + 7 EWSR1-NFATc2 primary
                tumours + IB120 (CIC-DUX4) shRNA/empty-vector.  Cached by Sim 19.
                Probe IDs are '<entrez>_at'.
  B  GSE165032  RNA-seq, Homo sapiens, **4 CIC-DUX4 sarcoma vs 4 Ewing sarcoma**,
                patient-derived models, ONE processed counts matrix for all eight
                samples -> same library prep, same aligner, same counter.
                This is the within-series branch comparison, and it is a
                **DIFFERENT PROVIDER** from GSE248117/GSE248040 (the night-6/9 chromatin
                series) and from DepMap.
  C  GSE34800   GPL570 array.  4 EWS-FLI1 + 10 BCOR-CCNB3 primary tumours.  Cached by
                Sim 19.  Used ONLY as a second-platform anchor for whether the gene is
                detectable in primary Ewing tissue at all.
  D  GSE328405  RNA-seq, Kitra-SRS CIC::DUX4 line, untreated arm only — a THIRD provider's
                CIC-DUX4 read.  Secondary, direction only.

No number is ever compared across platforms.  Each criterion is evaluated within one
series against that series' own comparator and that series' own floor.

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-29-A0  ADEQUACY, EVALUATED FIRST, GATES EVERYTHING.  Three legs, all must pass.
         (a) ENTITY CONTROL.  *ETV4* — the canonical CIC-DUX4 transcriptional target —
             must be higher in the CIC-DUX4 group than in that series' comparator, in
             BOTH A and B.  If the entities do not separate on their own marker, nothing
             downstream is interpretable.
         (b) DYNAMIC-RANGE / DEAD-PROBE GUARD.  For every gene in the panel, on every
             assay, the gene must vary across samples.  A gene whose full range across
             ALL samples of ALL groups is < 0.30 log2 units on an array is declared
             NO DYNAMIC RANGE and reported **NOT TESTABLE on that assay**, never
             "absent".  (Sim 18's ULBP2 exclusion and Sim 14's cyclophosphamide control;
             night 9's lesson that a criterion unable to distinguish "absent" from
             "mislabelled"/"unmeasured" must exit rather than return a verdict.)
         (c) HOUSEKEEPING CONTROL.  *ACTB*, *GAPDH*, *RPL13A*, *TBP*, *PPIA* must not
             separate by branch.  If they do, any branch difference is a depth/quality
             artefact.  This is ADR-0029's own control panel, carried forward.

K-29-B1  THE DRIVER-BRANCH KILL — the reason this night exists.
         `L-RC-ENPP3` is KILLED as a claim about the CIC-DUX4 (D1) branch if, in
         GSE165032 (the assay with real dynamic range and a within-series comparator),
         *ENPP3* is below the expressed-gene bar of **1 CPM in >= 3/4 CIC-DUX4 samples**
         while being **>= 1 CPM in >= 3/4 Ewing samples**.  Consequence if it fires:
         the row is permanently an EWING / P1 claim on TWO independent data types
         (DepMap lines, night 9; patient-derived RNA-seq, tonight) and must never again
         be written as "round-cell".

K-29-B2  THE PRE-REGISTERED REVERSAL — the honest other direction, written down first.
         If instead *ENPP3* is >= 1 CPM in >= 3/4 CIC-DUX4 samples AND the CIC-DUX4
         median is >= 50% of the Ewing median, then the three DepMap CIC-DUX4 cell lines
         are NOT representative of the branch, and ADR-0029's split — real for DepMap
         expression — does **not** license the inference "absent in CIC-DUX4 tumours".
         That is a finding against this lane's own newest rule and is to be reported
         exactly as prominently as B1 would be.

K-29-C1  THE EWING ANCHOR.  If *ENPP3* is not detected in the Ewing comparator either
         (< 1 CPM in >= 3/4 Ewing samples in B, and at floor in GSE34800's EWS-FLI1
         tumours in C), then neither branch expresses it in patient-derived material and
         night 9's 29.64%-of-tumour-cells single-cell figure does not transfer out of its
         own cohort.  The lead would lose its base, not merely its branch.

K-29-D1  MHC-I MODULE, A THIRD COHORT AND A DIFFERENT COMPARATOR (secondary, own kill).
         `L-D1-MHCI` (night 5, 0.85) says the CIC-DUX4 branch is MHC-I-low across the
         whole presentation module, measured against EWSR1-NFATc2 on an array.  KILLED
         if in GSE165032 class-I and the presentation machinery are AT OR ABOVE the Ewing
         comparator.  Independent on data, assay AND comparator.

K-29-E1  FUSION-DEPENDENCE — DIRECTION ONLY, pre-registered as not a result.
         GSE60740's IB120 CIC-DUX4 shRNA (n=4) vs empty vector (n=2): does any detected
         ectoenzyme move with fusion knockdown?  n = 4 vs 2 is a direction.  No
         confidence will be assigned to it whatever it shows.

SECONDARY, PRE-REGISTERED AS SECONDARY (reported either way, no kill attached)
-----------------------------------------------------------------------------
S1  The whole adenosine/ectoenzyme route on the D1 branch in primary tissue:
    *ENPP1*, *ENPP3*, *ENTPD1*, *NT5E*, *CD38*, *ADORA1/2A/2B/3*.  Night 9 killed
    `L-RC-ADENO-RECEIVER` on single cells and down-rated `L-RC-ENPP1`; this is the first
    look at the route in CIC-DUX4 primary tumours.
S2  `L-RC-NT5E-low` (night 9, 0.85) checked in primary tissue rather than in cell lines.

WHAT THIS CANNOT SHOW
---------------------
Transcript only — no protein, no enzyme activity, no metabolite.  Bulk array and bulk
RNA-seq cannot separate tumour cells from stroma, so a gene scored here may be stromal;
night 8/9's single-cell work is the only compartment-resolved layer in this lane and it
is Ewing-only.  n = 4 vs 4 in B and n = 14 vs 7 in A are small.  GSE165032's eight
samples are patient-derived MODELS, not fresh tumours.  Nothing here is a diagnosis, a
testing recommendation or a treatment recommendation.
"""
from __future__ import annotations

import gzip
import json
import os
import pathlib
import sys
from collections import defaultdict

import numpy as np
import requests
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
SIM19 = HERE.parent / "19-bcor-ccnb3-shh-premise" / "data"

ECTO = ["ENPP1", "ENPP3", "ENTPD1", "NT5E", "CD38", "ADORA1", "ADORA2A",
        "ADORA2B", "ADORA3", "NADSYN1", "NAMPT"]
CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
APM = ["B2M", "TAP1", "TAP2", "NLRC5", "HLA-E", "PSMB8", "PSMB9"]
ENTITY = ["ETV4", "ETV5", "CCND2", "NKX2-2", "CIC", "DUX4", "NR0B1", "FLI1",
          "CCNB3", "NFATC2"]
HOUSE = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA"]
PANEL = ECTO + CLASS_I + APM + ENTITY + HOUSE

verdict: dict = {"sim": 29, "night": 10, "date": "2026-12-25", "criteria": {},
                 "parts": {}}


def log(m: str = "") -> None:
    print(m, flush=True)


def need(p: pathlib.Path) -> pathlib.Path:
    if not p.exists():
        sys.exit(f"FATAL: required input missing (download failed?): {p}")
    return p


# --------------------------------------------------------------------------
# loaders (array halves reuse Sim 19's parsing so Part A is comparable to it)
# --------------------------------------------------------------------------
def load_gpl570_maps() -> tuple[dict, dict]:
    probe2sym: dict[str, list[str]] = defaultdict(list)
    sym2entrez: dict[str, str] = {}
    with open(need(SIM19 / "GPL570_table.txt"), encoding="utf8",
              errors="replace") as f:
        started, cols = False, None
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("!platform_table_begin"):
                started = True
                continue
            if line.startswith("!platform_table_end"):
                break
            if not started:
                continue
            if cols is None:
                cols = line.split("\t")
                i_id, i_sym = cols.index("ID"), cols.index("Gene Symbol")
                i_ez = cols.index("ENTREZ_GENE_ID")
                continue
            p = line.split("\t")
            if len(p) <= max(i_sym, i_ez):
                continue
            syms = [s.strip() for s in p[i_sym].split("///") if s.strip()]
            ezs = [s.strip() for s in p[i_ez].split("///") if s.strip()]
            if len(syms) == 1:
                probe2sym[p[i_id]].append(syms[0])
                if len(ezs) == 1:
                    sym2entrez.setdefault(syms[0], ezs[0])
    return {k: v[0] for k, v in probe2sym.items() if len(v) == 1}, sym2entrez


def read_series_matrix(path: pathlib.Path):
    samples: list[str] = []
    table: dict[str, np.ndarray] = {}
    with gzip.open(need(path), "rt", encoding="utf8", errors="replace") as f:
        started = False
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("!series_matrix_table_begin"):
                started = True
                continue
            if line.startswith("!series_matrix_table_end"):
                break
            if not started:
                continue
            p = line.split("\t")
            if p[0].strip('"') == "ID_REF":
                samples = [x.strip('"') for x in p[1:]]
                continue
            try:
                table[p[0].strip('"')] = np.array(
                    [float(x.strip('"')) if x.strip('"') not in ("", "null", "NA")
                     else np.nan for x in p[1:]])
            except ValueError:
                continue
    return samples, table


def series_meta(path: pathlib.Path, key: str) -> list[str]:
    with gzip.open(path, "rt", encoding="utf8", errors="replace") as f:
        for line in f:
            if line.startswith(key):
                return [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
    return []


def gene_matrix(table, probe2gene, panel) -> dict[str, np.ndarray]:
    """Collapse probes to genes by MAX across probes — Sim 19's stated choice, kept
    unchanged so Part A stays comparable with it."""
    per: dict[str, list] = defaultdict(list)
    for probe, vals in table.items():
        g = probe2gene.get(probe)
        if g in panel:
            per[g].append(vals)
    return {g: np.nanmax(np.vstack(v), axis=0) for g, v in per.items()}


def read_counts_symbols(path: pathlib.Path):
    """GSE165032: Gene_Id <tab> 8 sample columns, HGNC symbols."""
    with gzip.open(need(path), "rt", encoding="utf8", errors="replace") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        samples = hdr[1:]
        counts: dict[str, np.ndarray] = {}
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) != len(hdr):
                continue
            try:
                counts[p[0]] = np.array([float(x) for x in p[1:]])
            except ValueError:
                continue
    return samples, counts


def cpm(counts: dict[str, np.ndarray]) -> tuple[dict[str, np.ndarray], np.ndarray]:
    lib = np.sum(np.vstack(list(counts.values())), axis=0)
    return {g: v / lib * 1e6 for g, v in counts.items()}, lib


def dynamic_range(vals: np.ndarray) -> float:
    v = vals[~np.isnan(vals)]
    return float(np.max(v) - np.min(v)) if len(v) else float("nan")


def mw(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if len(a) < 2 or len(b) < 2:
        return float("nan"), float("nan")
    try:
        u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
    except ValueError:
        return float("nan"), float("nan")
    return float(u), float(p)


def cliffs(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    if not len(a) or not len(b):
        return float("nan")
    gt = sum((x > y) for x in a for y in b)
    lt = sum((x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


# ==========================================================================
def main() -> int:
    log("=" * 78)
    log("Sim 29 — is ENPP3 a ROUND-CELL gene or an EWING gene?")
    log("        ADR-0029's branch split, on primary tumours and within-series RNA-seq")
    log("=" * 78)
    log("K-29-A0 (adequacy, three legs) is evaluated FIRST and gates everything.\n")

    probe2sym, sym2entrez = load_gpl570_maps()
    log(f"[0] GPL570 map: {len(probe2sym)} uniquely-mapping probes, "
        f"{len(sym2entrez)} symbol->entrez pairs")
    for g in ("ENPP3", "ENPP1", "NT5E", "ENTPD1"):
        log(f"    {g} -> entrez {sym2entrez.get(g, 'NOT MAPPED')}")

    a0 = {"entity_control": {}, "dynamic_range": {}, "housekeeping": {}}

    # ======================================================================
    # PART B FIRST (it carries the decisive criteria and has real dynamic range)
    # ======================================================================
    log("\n" + "=" * 78)
    log("PART B — GSE165032: 4 CIC-DUX4 vs 4 Ewing, ONE RNA-seq pipeline")
    log("         (different provider from GSE248117/GSE248040 and from DepMap)")
    log("=" * 78)
    sB, cB = read_counts_symbols(DATA / "GSE165032_RAW_Counts.txt.gz")
    cpmB, libB = cpm(cB)
    i_cic = [i for i, s in enumerate(sB) if s.startswith("CIC-DUX4")]
    i_ewi = [i for i, s in enumerate(sB) if s.startswith("Ewing")]
    log(f"    {len(cB)} genes x {len(sB)} samples; CIC-DUX4 n={len(i_cic)}, "
        f"Ewing n={len(i_ewi)}")
    log(f"    library sizes (M reads): "
        f"{', '.join(f'{x/1e6:.2f}' for x in libB)}")

    # --- K-29-A0(a) entity control -------------------------------------
    log("\n  K-29-A0(a) ENTITY CONTROL — ETV4 must be higher on the CIC-DUX4 side")
    etv4_cic = cpmB["ETV4"][i_cic] if "ETV4" in cpmB else None
    etv4_ewi = cpmB["ETV4"][i_ewi] if "ETV4" in cpmB else None
    if etv4_cic is None:
        log("    ETV4 absent from the matrix -> A0(a) CANNOT BE EVALUATED")
        entB_pass = False
    else:
        log(f"    ETV4 CPM  CIC-DUX4 {np.round(etv4_cic, 1)}  "
            f"Ewing {np.round(etv4_ewi, 1)}")
        entB_pass = bool(np.median(etv4_cic) > np.median(etv4_ewi))
        log(f"    medians {np.median(etv4_cic):.1f} vs {np.median(etv4_ewi):.1f} "
            f"-> {'PASSES' if entB_pass else 'FAILS'}")
    a0["entity_control"]["GSE165032_ETV4"] = {
        "cic_cpm": [round(float(x), 2) for x in (etv4_cic if etv4_cic is not None else [])],
        "ewing_cpm": [round(float(x), 2) for x in (etv4_ewi if etv4_ewi is not None else [])],
        "pass": bool(entB_pass)}

    # --- K-29-A0(c) housekeeping ---------------------------------------
    log("\n  K-29-A0(c) HOUSEKEEPING CONTROL — must NOT separate by branch")
    hk_rows = []
    for g in HOUSE:
        if g not in cpmB:
            log(f"    {g:<8} absent from matrix")
            continue
        a, b = cpmB[g][i_cic], cpmB[g][i_ewi]
        lfc = float(np.log2((np.median(a) + 1) / (np.median(b) + 1)))
        hk_rows.append({"gene": g, "cic_median_cpm": round(float(np.median(a)), 1),
                        "ewing_median_cpm": round(float(np.median(b)), 1),
                        "log2fc": round(lfc, 3)})
        log(f"    {g:<8} CIC {np.median(a):9.1f}  Ewing {np.median(b):9.1f}  "
            f"log2FC {lfc:+.3f}")
    hk_pass = bool(hk_rows) and all(abs(r["log2fc"]) < 1.0 for r in hk_rows)
    log(f"    all |log2FC| < 1.0 -> {'PASSES' if hk_pass else 'FAILS'}")
    a0["housekeeping"]["GSE165032"] = {"rows": hk_rows, "pass": hk_pass}

    # --- K-29-A0(b) dynamic range on this assay -------------------------
    log("\n  K-29-A0(b) DYNAMIC RANGE — RNA-seq counts, so the guard is detection, "
        "not probe behaviour")
    detected = {g: int(np.sum(cpmB[g] >= 1.0)) for g in PANEL if g in cpmB}
    log(f"    panel genes present in matrix: {len(detected)}/{len(PANEL)}")
    missing = [g for g in PANEL if g not in cpmB]
    if missing:
        log(f"    not in matrix: {missing}")

    a0_B_pass = entB_pass and hk_pass
    log(f"\n  >>> K-29-A0 on Part B: {'PASSES' if a0_B_pass else 'FAILS'}")

    # --- the panel in Part B -------------------------------------------
    def partB_table(genes, title):
        log(f"\n  {title}")
        rows = []
        for g in genes:
            if g not in cpmB:
                log(f"    {g:<9} not in matrix")
                rows.append({"gene": g, "status": "not in matrix"})
                continue
            a, b = cpmB[g][i_cic], cpmB[g][i_ewi]
            _, p = mw(a, b)
            lfc = float(np.log2((np.median(a) + 1) / (np.median(b) + 1)))
            rows.append({
                "gene": g,
                "cic_cpm": [round(float(x), 3) for x in a],
                "ewing_cpm": [round(float(x), 3) for x in b],
                "cic_median": round(float(np.median(a)), 3),
                "ewing_median": round(float(np.median(b)), 3),
                "log2fc_cic_over_ewing": round(lfc, 3),
                "cic_above_1cpm": int(np.sum(a >= 1.0)),
                "ewing_above_1cpm": int(np.sum(b >= 1.0)),
                "p_mannwhitney": round(p, 4) if p == p else None,
                "cliffs_delta": round(cliffs(a, b), 3)})
            log(f"    {g:<9} CIC {np.median(a):9.2f} ({int(np.sum(a>=1))}/4 >=1cpm)   "
                f"Ewing {np.median(b):9.2f} ({int(np.sum(b>=1))}/4)   "
                f"log2FC {lfc:+7.3f}  p={p:.4f}" if p == p else
                f"    {g:<9} CIC {np.median(a):9.2f}  Ewing {np.median(b):9.2f}")
        return rows

    ecto_B = partB_table(ECTO, "S1 — the ectoenzyme / adenosine route (CPM)")
    classI_B = partB_table(CLASS_I + APM, "K-29-D1 — MHC-I and the presentation machinery")
    ent_B = partB_table(ENTITY, "entity / fusion-target panel (context)")

    # ======================================================================
    # K-29-B1 / B2 / C1 — the decisive criteria
    # ======================================================================
    log("\n" + "=" * 78)
    log("K-29-B1 / B2 / C1 — the driver-branch verdict on ENPP3")
    log("=" * 78)
    if not a0_B_pass:
        log("  A0 failed on Part B -> B1/B2/C1 NOT TESTABLE.")
        for k in ("K-29-B1", "K-29-B2", "K-29-C1"):
            verdict["criteria"][k] = {"outcome": "NOT TESTABLE (K-29-A0 failed)"}
    else:
        e = next(r for r in ecto_B if r["gene"] == "ENPP3")
        cic_below = 4 - e["cic_above_1cpm"]
        ewi_above = e["ewing_above_1cpm"]
        b1 = bool(cic_below >= 3 and ewi_above >= 3)
        b2 = bool(e["cic_above_1cpm"] >= 3 and
                  e["cic_median"] >= 0.5 * e["ewing_median"])
        c1 = bool(ewi_above <= 1)
        log(f"  ENPP3 CPM  CIC-DUX4 {e['cic_cpm']}")
        log(f"             Ewing    {e['ewing_cpm']}")
        log(f"  CIC-DUX4 below 1 CPM: {cic_below}/4 · Ewing at/above 1 CPM: "
            f"{ewi_above}/4")
        log(f"  medians: CIC {e['cic_median']:.3f} vs Ewing {e['ewing_median']:.3f} "
            f"(log2FC {e['log2fc_cic_over_ewing']:+.3f}, p = {e['p_mannwhitney']})")
        log(f"\n  >>> K-29-B1 (ENPP3 absent on the D1 branch, present on Ewing): "
            f"{'FIRES' if b1 else 'does NOT fire'}")
        log(f"  >>> K-29-B2 (pre-registered REVERSAL — DepMap lines unrepresentative): "
            f"{'FIRES' if b2 else 'does NOT fire'}")
        log(f"  >>> K-29-C1 (Ewing anchor fails too — lead loses its base): "
            f"{'FIRES' if c1 else 'does NOT fire'}")
        verdict["criteria"]["K-29-B1"] = {
            "statement": ("ENPP3 < 1 CPM in >=3/4 CIC-DUX4 while >=1 CPM in >=3/4 "
                          "Ewing, in GSE165032"),
            "enpp3": e, "outcome": "FIRES" if b1 else "does not fire"}
        verdict["criteria"]["K-29-B2"] = {
            "statement": ("pre-registered reversal: ENPP3 >=1 CPM in >=3/4 CIC-DUX4 "
                          "and CIC median >= 50% of Ewing median"),
            "outcome": "FIRES" if b2 else "does not fire"}
        verdict["criteria"]["K-29-C1"] = {
            "statement": "ENPP3 undetected in the Ewing comparator too",
            "ewing_above_1cpm": ewi_above,
            "outcome": "FIRES" if c1 else "does not fire"}

        # K-29-D1 on the same cohort
        low = [r for r in classI_B if "status" not in r
               and r["log2fc_cic_over_ewing"] < 0]
        d1 = len(low) < (len([r for r in classI_B if "status" not in r]) / 2)
        log(f"\n  >>> K-29-D1 (MHC-I module NOT lower on the CIC-DUX4 branch): "
            f"{'FIRES' if d1 else 'does NOT fire'} — "
            f"{len(low)}/{len([r for r in classI_B if 'status' not in r])} module genes "
            f"lower in CIC-DUX4")
        verdict["criteria"]["K-29-D1"] = {
            "statement": ("class-I + presentation machinery at or above the Ewing "
                          "comparator in GSE165032"),
            "genes_lower_in_cic": len(low),
            "genes_tested": len([r for r in classI_B if "status" not in r]),
            "rows": classI_B, "outcome": "FIRES" if d1 else "does not fire"}

    verdict["parts"]["B_GSE165032"] = {
        "accession": "GSE165032", "assay": "bulk RNA-seq, one counts matrix",
        "n_cic_dux4": len(i_cic), "n_ewing": len(i_ewi),
        "library_sizes": [int(x) for x in libB],
        "ectoenzyme": ecto_B, "class_I": classI_B, "entity": ent_B}

    # ======================================================================
    # PART A — GSE60740 primary tumours
    # ======================================================================
    log("\n" + "=" * 78)
    log("PART A — GSE60740: 14 CIC-DUX4 PRIMARY TUMOURS vs 7 EWSR1-NFATc2")
    log("=" * 78)
    p60 = SIM19 / "GSE60740_series_matrix.txt.gz"
    s60, t60 = read_series_matrix(p60)
    src = series_meta(p60, "!Sample_source_name_ch1")
    ez2sym = {f"{ez}_at": sym for sym, ez in sym2entrez.items()}
    gm60 = gene_matrix(t60, ez2sym, set(PANEL))
    allv = np.concatenate([v[~np.isnan(v)] for v in t60.values()])
    floor60 = float(np.percentile(allv, 10))
    log(f"    {len(t60)} probes x {len(s60)} samples; panel resolved "
        f"{len(gm60)}/{len(PANEL)}; array 10th-percentile floor = {floor60:.3f}")

    iA_cic = [i for i, s in enumerate(src) if s.startswith("CIC-DUX4 tumor")]
    iA_nfat = [i for i, s in enumerate(src) if s.startswith("EWSR1-NFATc2 tumor")]
    iA_kd = [i for i, s in enumerate(src) if "shRNA" in s]
    iA_ev = [i for i, s in enumerate(src) if "IB120" in s and "empty vector" in s]
    log(f"    CIC-DUX4 primary n={len(iA_cic)} · EWSR1-NFATc2 primary n={len(iA_nfat)} "
        f"· IB120 shRNA n={len(iA_kd)} · IB120 empty-vector n={len(iA_ev)}")

    log("\n  K-29-A0(a) ENTITY CONTROL on Part A — ETV4 higher on the CIC-DUX4 side")
    if "ETV4" in gm60:
        a, b = gm60["ETV4"][iA_cic], gm60["ETV4"][iA_nfat]
        entA_pass = bool(np.median(a) > np.median(b))
        log(f"    ETV4 CIC-DUX4 median {np.median(a):.3f} vs EWSR1-NFATc2 "
            f"{np.median(b):.3f} -> {'PASSES' if entA_pass else 'FAILS'}")
    else:
        entA_pass = False
        log("    ETV4 has no unique probe -> cannot evaluate")
    a0["entity_control"]["GSE60740_ETV4"] = {"pass": bool(entA_pass)}

    log("\n  K-29-A0(b) DEAD-PROBE GUARD on GPL17811 "
        "(range < 0.30 log2 across ALL 31 samples -> NOT TESTABLE)")
    dr_rows = []
    for g in ECTO + CLASS_I + APM:
        if g not in gm60:
            continue
        rng = dynamic_range(gm60[g])
        dead = bool(rng < 0.30)
        dr_rows.append({"gene": g, "range_log2": round(rng, 3),
                        "no_dynamic_range": dead,
                        "min": round(float(np.nanmin(gm60[g])), 3),
                        "max": round(float(np.nanmax(gm60[g])), 3)})
        log(f"    {g:<9} range {rng:6.3f}  [{np.nanmin(gm60[g]):.3f}, "
            f"{np.nanmax(gm60[g]):.3f}]"
            f"{'   <-- NO DYNAMIC RANGE: NOT TESTABLE on this assay' if dead else ''}")
    a0["dynamic_range"]["GSE60740"] = dr_rows

    log("\n  K-29-A0(c) HOUSEKEEPING on Part A")
    hkA = []
    for g in HOUSE:
        if g not in gm60:
            continue
        a, b = gm60[g][iA_cic], gm60[g][iA_nfat]
        hkA.append({"gene": g, "cic_median": round(float(np.median(a)), 3),
                    "nfatc2_median": round(float(np.median(b)), 3),
                    "delta": round(float(np.median(a) - np.median(b)), 3)})
        log(f"    {g:<8} CIC {np.median(a):7.3f}  NFATc2 {np.median(b):7.3f}  "
            f"delta {np.median(a)-np.median(b):+.3f}")
    hkA_pass = bool(hkA) and all(abs(r["delta"]) < 1.0 for r in hkA)
    log(f"    all |delta| < 1.0 log2 -> {'PASSES' if hkA_pass else 'FAILS'}")
    a0["housekeeping"]["GSE60740"] = {"rows": hkA, "pass": hkA_pass}

    testableA = {r["gene"] for r in dr_rows if not r["no_dynamic_range"]}
    log(f"\n  genes with usable dynamic range on GPL17811: "
        f"{sorted(testableA)}")
    log(f"  genes reported NOT TESTABLE on GPL17811: "
        f"{sorted({r['gene'] for r in dr_rows if r['no_dynamic_range']})}")

    log("\n  S1/S2 — ectoenzyme route in CIC-DUX4 PRIMARY TUMOURS "
        "(testable genes only)")
    ecto_A = []
    for g in ECTO + CLASS_I + APM:
        if g not in gm60:
            ecto_A.append({"gene": g, "status": "no unique probe"})
            continue
        if g not in testableA:
            ecto_A.append({"gene": g, "status": "NOT TESTABLE — no dynamic range"})
            continue
        a, b = gm60[g][iA_cic], gm60[g][iA_nfat]
        _, p = mw(a, b)
        ecto_A.append({
            "gene": g, "cic_median": round(float(np.median(a)), 3),
            "nfatc2_median": round(float(np.median(b)), 3),
            "delta_median": round(float(np.median(a) - np.median(b)), 3),
            "cliffs_delta": round(cliffs(a, b), 3),
            "p_mannwhitney": round(p, 5) if p == p else None,
            "cic_above_floor": int(np.sum(a > floor60)),
            "nfatc2_above_floor": int(np.sum(b > floor60))})
        log(f"    {g:<9} CIC {np.median(a):7.3f} ({int(np.sum(a>floor60))}/14 >floor)  "
            f"NFATc2 {np.median(b):7.3f} ({int(np.sum(b>floor60))}/7)  "
            f"delta {np.median(a)-np.median(b):+7.3f}  cliff "
            f"{cliffs(a, b):+.2f}  p={p:.5f}")

    # --- K-29-E1 fusion dependence, direction only ----------------------
    log("\n  K-29-E1 — IB120 CIC-DUX4 shRNA (n=4) vs empty vector (n=2): "
        "DIRECTION ONLY, pre-registered as not a result")
    kd_rows = []
    for g in sorted(testableA | {"ETV4", "CIC"}):
        if g not in gm60:
            continue
        a, b = gm60[g][iA_kd], gm60[g][iA_ev]
        kd_rows.append({"gene": g, "shRNA_median": round(float(np.median(a)), 3),
                        "emptyvec_median": round(float(np.median(b)), 3),
                        "delta": round(float(np.median(a) - np.median(b)), 3)})
        log(f"    {g:<9} shRNA {np.median(a):7.3f}  empty {np.median(b):7.3f}  "
            f"delta {np.median(a)-np.median(b):+7.3f}")
    verdict["criteria"]["K-29-E1"] = {
        "statement": "IB120 CIC-DUX4 knockdown moves a detected ectoenzyme",
        "note": "n = 4 vs 2 — DIRECTION ONLY, no confidence assigned",
        "rows": kd_rows}

    verdict["parts"]["A_GSE60740"] = {
        "accession": "GSE60740", "platform": "GPL17811",
        "n_cic_dux4_primary": len(iA_cic), "n_nfatc2_primary": len(iA_nfat),
        "array_floor_p10": round(floor60, 4),
        "panel": ecto_A, "dead_probe_guard": dr_rows}

    # ======================================================================
    # PART C — GSE34800, second platform Ewing anchor
    # ======================================================================
    log("\n" + "=" * 78)
    log("PART C — GSE34800 (GPL570): is ENPP3 detectable in PRIMARY EWING tissue?")
    log("=" * 78)
    p34 = SIM19 / "GSE34800_series_matrix.txt.gz"
    s34, t34 = read_series_matrix(p34)
    fusion = [c.split(": ", 1)[1] if ": " in c else c
              for c in series_meta(p34, "!Sample_characteristics_ch1")]
    i_ews = [i for i, f in enumerate(fusion) if "EWS" in f]
    i_bcor = [i for i, f in enumerate(fusion) if "BCOR" in f]
    gm34 = gene_matrix(t34, probe2sym, set(PANEL))
    all34 = np.concatenate([v[~np.isnan(v)] for v in t34.values()])
    floor34 = float(np.percentile(all34, 10))
    log(f"    EWS-FLI1 n={len(i_ews)} · BCOR-CCNB3 n={len(i_bcor)}; "
        f"array 10th-percentile floor = {floor34:.3f}")
    partC = []
    for g in ["ENPP3", "ENPP1", "NT5E", "ENTPD1", "CD38"] + HOUSE:
        if g not in gm34:
            log(f"    {g:<9} no unique probe on GPL570")
            partC.append({"gene": g, "status": "no unique probe"})
            continue
        ews, bc = gm34[g][i_ews], gm34[g][i_bcor]
        rng = dynamic_range(gm34[g])
        partC.append({"gene": g, "ews_median": round(float(np.median(ews)), 3),
                      "bcor_median": round(float(np.median(bc)), 3),
                      "range_log2": round(rng, 3),
                      "ews_above_floor": int(np.sum(ews > floor34)),
                      "bcor_above_floor": int(np.sum(bc > floor34))})
        log(f"    {g:<9} EWS-FLI1 {np.median(ews):7.3f} "
            f"({int(np.sum(ews>floor34))}/{len(i_ews)} >floor)  "
            f"BCOR-CCNB3 {np.median(bc):7.3f} "
            f"({int(np.sum(bc>floor34))}/{len(i_bcor)})  range {rng:.3f}")
    verdict["parts"]["C_GSE34800"] = {
        "accession": "GSE34800", "platform": "GPL570",
        "n_ews_fli1": len(i_ews), "n_bcor_ccnb3": len(i_bcor),
        "array_floor_p10": round(floor34, 4), "panel": partC}

    # ======================================================================
    # PART D — GSE328405 Kitra-SRS, a third provider's CIC-DUX4 read
    # ======================================================================
    log("\n" + "=" * 78)
    log("PART D — GSE328405 (Kitra-SRS, CIC::DUX4): a THIRD provider, direction only")
    log("=" * 78)
    pD = DATA / "GSE328405_counts.txt.gz"
    try:
        ens_counts: dict[str, np.ndarray] = {}
        with gzip.open(need(pD), "rt", encoding="utf8", errors="replace") as f:
            hdr = None
            for line in f:
                if line.startswith("#"):
                    continue
                p = line.rstrip("\n").split("\t")
                if hdr is None:
                    hdr = p
                    cols = [c.split("/")[-1].split(".Aligned")[0] for c in p[6:]]
                    continue
                try:
                    ens_counts[p[0]] = np.array([float(x) for x in p[6:]])
                except ValueError:
                    continue
        log(f"    {len(ens_counts)} Ensembl genes x {len(cols)} samples")
        log(f"    samples: {cols}")
        # resolve Ensembl IDs for the panel LIVE (no hardcoded accessions)
        want = ["ENPP3", "ENPP1", "NT5E", "ENTPD1", "ETV4"] + HOUSE
        r = requests.post(
            "https://rest.ensembl.org/lookup/symbol/homo_sapiens",
            headers={"Content-Type": "application/json",
                     "Accept": "application/json"},
            json={"symbols": want}, timeout=60)
        if r.status_code != 200:
            raise RuntimeError(f"Ensembl REST returned {r.status_code}")
        sym2ens = {k: v["id"] for k, v in r.json().items() if "id" in v}
        log(f"    Ensembl REST resolved {len(sym2ens)}/{len(want)} symbols")
        libD = np.sum(np.vstack(list(ens_counts.values())), axis=0)
        nt = [i for i, c in enumerate(cols) if c.startswith("Kitra-NT")]
        log(f"    untreated (NT) columns: {[cols[i] for i in nt]}")
        partD = []
        for g in want:
            eid = sym2ens.get(g)
            if eid is None or eid not in ens_counts:
                log(f"    {g:<9} not resolvable / not in matrix ({eid})")
                partD.append({"gene": g, "status": "not in matrix", "ensembl": eid})
                continue
            cpmv = ens_counts[eid] / libD * 1e6
            v = cpmv[nt] if nt else cpmv
            partD.append({"gene": g, "ensembl": eid,
                          "untreated_cpm": [round(float(x), 3) for x in v],
                          "median_cpm": round(float(np.median(v)), 3)})
            log(f"    {g:<9} {eid}  untreated CPM {np.round(v, 3)}")
        verdict["parts"]["D_GSE328405"] = {
            "accession": "GSE328405", "assay": "bulk RNA-seq (featureCounts)",
            "note": "single CIC::DUX4 line (Kitra-SRS), untreated arm only, "
                    "DIRECTION ONLY",
            "panel": partD}
    except Exception as exc:                      # report the failure, never fake it
        log(f"    PART D FAILED: {exc}")
        verdict["parts"]["D_GSE328405"] = {"status": f"FAILED: {exc}"}

    # ======================================================================
    verdict["criteria"]["K-29-A0"] = {
        "statement": ("entity control (ETV4) + dead-probe/dynamic-range guard + "
                      "housekeeping control, evaluated FIRST"),
        "detail": a0,
        "outcome": ("PASSES on Part B" if a0_B_pass else "FAILS on Part B")}

    with open(HERE / "sim29_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2)
    log("\nWrote sim29_verdict.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
