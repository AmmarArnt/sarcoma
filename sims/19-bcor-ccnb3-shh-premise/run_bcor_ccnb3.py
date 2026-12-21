#!/usr/bin/env python
"""
Sim 19 — the BCOR::CCNB3 data night 4 concluded did not exist, and what it says about FH-BCOR.2.

WHY THIS RUN EXISTS
-------------------
Night 4 (Sim 16) tried to separate the BCOR contribution from the PTCH1 confound on the
SHH/vismodegib node and could not: the positive control never opened in either model system,
and the write-up concluded that "a BCOR::CCNB3 fusion is not represented in [any public genotype
matrix] at all", logging `L-FH-BCOR2` as **STALLED on data availability, not refuted**, with the
instruction "do not re-run Sim 16 against TCGA expecting a different answer — the limitation is
the cohort, not the method."

That instruction is correct and is being followed: this is **not** a re-run against TCGA. A GEO
sweep this night found that fusion-annotated primary-tumour expression data **does** exist —

  GSE34800  10 x BCOR-CCNB3 + 4 x EWS-FLI1 frozen primary tumour biopsies (GPL570)
  GSE60740  14 x CIC-DUX4 + 7 x EWSR1-NFATc2 primary tumours, plus an IB120 CIC-DUX4
            cell line with CIC-DUX4 shRNA knockdown vs empty vector (GPL17811)

so the stall is a **search failure, not a data absence**, and it can be lifted. Night 4's
conclusion is corrected here on the availability point; its methodological finding (the SHH
control gate does not open in PTCH1-genotype datasets) stands untouched.

Note what this changes about the test. Night 4 asked an indirect question — can BCOR be separated
from PTCH1 — because it had no BCOR::CCNB3 samples. With the fusion-positive tumours in hand the
**premise itself** can be tested directly, which is a better experiment: does BCOR::CCNB3 actually
activate SHH output at all?

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-BC1  ENTITY CONTROL — evaluated FIRST, gates everything (the night-4 branch-order lesson).
       The arrays must distinguish the two entities on their own established markers:
       BCOR-CCNB3 tumours CCNB3-high vs EWS-FLI1 tumours, and EWS-FLI1 tumours NKX2-2-high.
       If the known entity markers do not separate, nothing downstream is interpretable and the
       output is "method uninformative", not a result.

K-BC2  THE PREMISE KILL for FH-BCOR.2. The hypothesis is BCOR loss-of-function -> SHH activation
       -> SMO inhibition is rational. KILL if BCOR::CCNB3 primary tumours show **no elevation of
       canonical SHH transcriptional output** (GLI1, PTCH1, PTCH2, HHIP — the pathway's own
       feedback targets, which is how SHH activity is read) relative to the EWS-FLI1 comparator.
       This is the test night 4 wanted and could not run.

K-BC3  DYNAMIC-RANGE GUARD. If GLI1 and the other SHH targets sit at the array's detection floor
       in **every** sample of **both** groups, the comparison carries no information: report
       NOT TESTABLE, never "no difference". Same discipline as Sim 14's cyclophosphamide control
       and Sim 18's ULBP2 exclusion.

SECONDARY, PRE-REGISTERED AS SECONDARY (no kill criterion attached, reported either way)
---------------------------------------------------------------------------------------
S1  Class-I in PRIMARY TUMOURS. Sim 17 (same night) found HLA-B selectively PRC2-marked and
    selectively low in Ewing cell lines. These cohorts are **primary human tumours of the two
    fusion-defined entities most relevant to this case's D1/D4 hypotheses**. Is HLA-B the lowest
    classical class-I transcript there too, or is that a cell-line phenomenon?

S2  Is class-I FUSION-REGULATED on the D1 branch? GSE60740 contains IB120 (CIC-DUX4) with
    CIC-DUX4 shRNA vs empty vector. If knocking the fusion down raises class-I, the fusion is
    holding presentation down directly. n = 2 shRNAs x 2 replicates — **a direction, not a result.**

WHAT THIS CANNOT SHOW
---------------------
Microarray, not RNA-seq; two different platforms that are NOT cross-comparable, so no number is
ever compared across the two series. Small n (10 and 14). No chromatin, no protein, no drug
response. BCOR::CCNB3 is a *different entity* from this patient's tumour — it is relevant because
D4 "phenocopy" includes BCOR-altered biology, not because the patient has this fusion.
**Nothing here is a diagnosis or a treatment recommendation.**
"""
from __future__ import annotations

import csv
import gzip
import json
import pathlib
import sys
from collections import defaultdict

import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"

SHH_OUTPUT = ["GLI1", "PTCH1", "PTCH2", "HHIP"]          # the pathway's own feedback targets
SHH_OTHER = ["GLI2", "GLI3", "SMO", "SUFU", "SHH", "IHH", "DHH", "BOC", "CDON", "GAS1"]
ENTITY = ["CCNB3", "BCOR", "NKX2-2", "NR0B1", "FLI1", "EWSR1", "CIC", "ETV4", "DUX4", "NFATC2"]
CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
IMMUNE = ["B2M", "TAP1", "TAP2", "NLRC5", "HLA-E", "PSMB9"]
OTHER = ["EZH2", "SLFN11", "CDKN2A", "CDK4", "CCND1", "PTPRC"]
PANEL = SHH_OUTPUT + SHH_OTHER + ENTITY + CLASS_I + IMMUNE + OTHER


def log(m: str = "") -> None:
    print(m, flush=True)


def load_gpl570_maps() -> tuple[dict, dict]:
    """probe -> symbol, and symbol -> entrez, both from the live-downloaded GPL570 table."""
    probe2sym: dict[str, list[str]] = defaultdict(list)
    sym2entrez: dict[str, str] = {}
    with open(DATA / "GPL570_table.txt", encoding="utf8", errors="replace") as f:
        started = False
        cols = None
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
            if len(syms) == 1:          # ignore multi-mapping probes entirely
                probe2sym[p[i_id]].append(syms[0])
                if len(ezs) == 1:
                    sym2entrez.setdefault(syms[0], ezs[0])
    return {k: v[0] for k, v in probe2sym.items() if len(v) == 1}, sym2entrez


def read_series_matrix(path: pathlib.Path) -> tuple[list[str], dict[str, np.ndarray]]:
    """-> (sample ids in column order, probe -> value row). Values as deposited."""
    samples: list[str] = []
    table: dict[str, np.ndarray] = {}
    with gzip.open(path, "rt", encoding="utf8", errors="replace") as f:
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
                    [float(x.strip('"')) if x.strip('"') not in ("", "null", "NA") else np.nan
                     for x in p[1:]])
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
    """Collapse probes to genes by MAX across probes — the standard choice for Affy panels
    where some probes target non-expressed isoforms. Stated, not silent."""
    per: dict[str, list] = defaultdict(list)
    for probe, vals in table.items():
        g = probe2gene.get(probe)
        if g in panel:
            per[g].append(vals)
    return {g: np.nanmax(np.vstack(v), axis=0) for g, v in per.items()}


def cliffs_delta(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    gt = sum((x > y) for x in a for y in b)
    lt = sum((x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


def compare(gm, idx_a, idx_b, label_a, label_b, genes, floor=None):
    rows = []
    for g in genes:
        if g not in gm:
            rows.append({"gene": g, "status": "no unique probe on platform"})
            continue
        a, b = gm[g][idx_a], gm[g][idx_b]
        a, b = a[~np.isnan(a)], b[~np.isnan(b)]
        if len(a) < 2 or len(b) < 2:
            rows.append({"gene": g, "status": "too few samples"})
            continue
        try:
            U, p = stats.mannwhitneyu(a, b, alternative="two-sided")
        except ValueError:
            U, p = float("nan"), float("nan")
        rows.append({
            "gene": g,
            f"median_{label_a}": round(float(np.median(a)), 3),
            f"median_{label_b}": round(float(np.median(b)), 3),
            "delta_median": round(float(np.median(a) - np.median(b)), 3),
            "cliffs_delta": round(cliffs_delta(a, b), 3),
            "p_mannwhitney": float(p),
            f"n_{label_a}": int(len(a)), f"n_{label_b}": int(len(b)),
            "at_floor_both_groups": (bool(np.nanmax(np.concatenate([a, b])) <= floor)
                                    if floor is not None else None),
        })
    return rows


def main() -> int:
    log("Sim 19 — BCOR::CCNB3 primary tumours and the FH-BCOR.2 premise.")
    log("K-BC1 (entity control) is evaluated FIRST and gates K-BC2.\n")
    out: dict = {"sim": 19, "night": 5, "date": "2026-12-21"}

    probe2sym, sym2entrez = load_gpl570_maps()
    log(f"[0] GPL570: {len(probe2sym)} uniquely-mapping probes, "
        f"{len(sym2entrez)} symbol->entrez pairs")

    # ================= GSE34800 : BCOR-CCNB3 vs EWS-FLI1 primary tumours =================
    p34 = DATA / "GSE34800_series_matrix.txt.gz"
    samples, table = read_series_matrix(p34)
    fusion = [c.split(": ", 1)[1] if ": " in c else c
              for c in series_meta(p34, "!Sample_characteristics_ch1")]
    log(f"\n[A] GSE34800 — {len(samples)} samples; fusion labels: "
        f"{sorted(set(fusion))}")
    idx_bcor = [i for i, f in enumerate(fusion) if "BCOR" in f]
    idx_ews = [i for i, f in enumerate(fusion) if "EWS" in f]
    log(f"    BCOR-CCNB3 n={len(idx_bcor)} · EWS-FLI1 n={len(idx_ews)}")
    gm = gene_matrix(table, probe2sym, set(PANEL))
    allv = np.concatenate([v[~np.isnan(v)] for v in gm.values()])
    floor = float(np.percentile(allv, 2))
    log(f"    panel genes with a unique probe: {len(gm)}/{len(PANEL)}; "
        f"array 2nd-percentile floor = {floor:.3f}")

    log("\n    K-BC1 — ENTITY CONTROL (must pass before K-BC2 is read)")
    ent = compare(gm, idx_bcor, idx_ews, "BCOR", "EWS", ENTITY, floor)
    for r in ent:
        if "status" in r:
            log(f"      {r['gene']:<8} {r['status']}")
        else:
            log(f"      {r['gene']:<8} BCOR {r['median_BCOR']:8.3f}  EWS {r['median_EWS']:8.3f}  "
                f"delta {r['delta_median']:+7.3f}  cliff {r['cliffs_delta']:+.2f}  p={r['p_mannwhitney']:.4f}")
    def getr(rows, g):
        return next((r for r in rows if r["gene"] == g and "status" not in r), None)
    ccnb3, nkx = getr(ent, "CCNB3"), getr(ent, "NKX2-2")
    k_bc1_pass = bool(ccnb3 and ccnb3["delta_median"] > 0 and ccnb3["cliffs_delta"] > 0.5
                      and nkx and nkx["delta_median"] < 0)
    log(f"      K-BC1 PASSES: {k_bc1_pass}")

    shh = compare(gm, idx_bcor, idx_ews, "BCOR", "EWS", SHH_OUTPUT + SHH_OTHER, floor)
    log("\n    K-BC2/K-BC3 — SHH transcriptional output in BCOR::CCNB3 vs EWS-FLI1")
    for r in shh:
        if "status" in r:
            log(f"      {r['gene']:<8} {r['status']}")
        else:
            log(f"      {r['gene']:<8} BCOR {r['median_BCOR']:8.3f}  EWS {r['median_EWS']:8.3f}  "
                f"delta {r['delta_median']:+7.3f}  cliff {r['cliffs_delta']:+.2f}  "
                f"p={r['p_mannwhitney']:.4f}  floor_both={r['at_floor_both_groups']}")
    core = [r for r in shh if r["gene"] in SHH_OUTPUT and "status" not in r]
    k_bc3_fires = bool(core) and all(r["at_floor_both_groups"] for r in core)
    k_bc2_fires = (None if k_bc3_fires or not k_bc1_pass
                   else not any(r["delta_median"] > 0 and r["p_mannwhitney"] < 0.05
                                for r in core))
    log(f"\n      K-BC3 (no dynamic range) fires: {k_bc3_fires}")
    log(f"      K-BC2 (premise kill) fires: {k_bc2_fires}"
        f"{'  [not evaluable]' if k_bc2_fires is None else ''}")

    classI_34 = compare(gm, idx_bcor, idx_ews, "BCOR", "EWS", CLASS_I + IMMUNE, floor)
    log("\n    S1 — class-I in BCOR::CCNB3 vs EWS-FLI1 primary tumours")
    for r in classI_34:
        if "status" not in r:
            log(f"      {r['gene']:<8} BCOR {r['median_BCOR']:8.3f}  EWS {r['median_EWS']:8.3f}  "
                f"delta {r['delta_median']:+7.3f}")

    out["part_A_GSE34800"] = {
        "accession": "GSE34800", "platform": "GPL570",
        "n_bcor_ccnb3": len(idx_bcor), "n_ews_fli1": len(idx_ews),
        "array_floor_p2": round(floor, 4),
        "K_BC1_entity_control": ent, "K_BC1_pass": k_bc1_pass,
        "K_BC2_shh_output": shh, "K_BC2_fires": k_bc2_fires, "K_BC3_fires": k_bc3_fires,
        "S1_class_I": classI_34,
    }

    # ================= GSE60740 : CIC-DUX4 primary tumours + shRNA knockdown =================
    p60 = DATA / "GSE60740_series_matrix.txt.gz"
    s60, t60 = read_series_matrix(p60)
    src = series_meta(p60, "!Sample_source_name_ch1")
    log(f"\n[B] GSE60740 — {len(s60)} samples on GPL17811 "
        f"(ID = '<entrez>_at'; mapped via GPL570 symbol->entrez)")
    ez2probe = {}
    for sym, ez in sym2entrez.items():
        ez2probe[f"{ez}_at"] = sym
    gm60 = gene_matrix(t60, ez2probe, set(PANEL))
    log(f"    panel genes resolved on GPL17811: {len(gm60)}/{len(PANEL)}")

    i_cic = [i for i, s in enumerate(src) if s.startswith("CIC-DUX4 tumor")]
    i_nfat = [i for i, s in enumerate(src) if s.startswith("EWSR1-NFATc2 tumor")]
    i_kd = [i for i, s in enumerate(src) if "shRNA" in s]
    i_ev = [i for i, s in enumerate(src) if "IB120" in s and "empty vector" in s]
    log(f"    CIC-DUX4 primary n={len(i_cic)} · EWSR1-NFATc2 primary n={len(i_nfat)} · "
        f"IB120 shRNA n={len(i_kd)} · IB120 empty-vector n={len(i_ev)}")

    s1b = compare(gm60, i_cic, i_nfat, "CICDUX4", "NFATc2", CLASS_I + IMMUNE + ENTITY, None)
    log("\n    S1 — class-I in CIC-DUX4 vs EWSR1-NFATc2 primary tumours")
    for r in s1b:
        if "status" not in r and r["gene"] in CLASS_I + IMMUNE:
            log(f"      {r['gene']:<8} CIC-DUX4 {r['median_CICDUX4']:8.3f}  "
                f"NFATc2 {r['median_NFATc2']:8.3f}  delta {r['delta_median']:+7.3f}  "
                f"p={r['p_mannwhitney']:.4f}")
    # within-cohort class-I ranking: is HLA-B the lowest, per tumour?
    rank = {}
    for name, idx in [("CIC-DUX4 primary", i_cic), ("BCOR-CCNB3 primary", None)]:
        if idx is None:
            continue
        have = [g for g in CLASS_I if g in gm60]
        if len(have) == 3:
            mat = np.vstack([gm60[g][idx] for g in have])
            lowest = [have[int(j)] for j in np.nanargmin(mat, axis=0)]
            rank[name] = {g: lowest.count(g) for g in have}
    if len(set(CLASS_I) & set(gm)) == 3:
        mat = np.vstack([gm[g][idx_bcor] for g in CLASS_I])
        lowest = [CLASS_I[int(j)] for j in np.nanargmin(mat, axis=0)]
        rank["BCOR-CCNB3 primary"] = {g: lowest.count(g) for g in CLASS_I}
    log(f"\n    which classical class-I gene is LOWEST per tumour: {rank}")

    s2 = compare(gm60, i_kd, i_ev, "shRNA", "emptyvec", CLASS_I + IMMUNE + ["CIC", "ETV4"], None)
    log("\n    S2 — IB120: CIC-DUX4 shRNA knockdown vs empty vector (direction only, n=4 vs 2)")
    for r in s2:
        if "status" not in r:
            log(f"      {r['gene']:<8} shRNA {r['median_shRNA']:8.3f}  "
                f"EV {r['median_emptyvec']:8.3f}  delta {r['delta_median']:+7.3f}")

    out["part_B_GSE60740"] = {
        "accession": "GSE60740", "platform": "GPL17811",
        "n_cic_dux4_primary": len(i_cic), "n_nfatc2_primary": len(i_nfat),
        "n_ib120_shrna": len(i_kd), "n_ib120_empty_vector": len(i_ev),
        "panel_genes_resolved": len(gm60),
        "S1_class_I_cic_vs_nfatc2": s1b,
        "lowest_class_I_per_tumour": rank,
        "S2_cicdux4_knockdown": s2,
    }

    # ================= Part C : the competing explanation =================
    # BCOR is a core component of non-canonical PRC1.1. GLI2, GLI3 and PTCH1 are themselves
    # classic Polycomb-target transcription factors. So "SHH output is up" and "Polycomb
    # targets are up because BCOR is broken" predict the SAME elevation of those three genes.
    # They come apart on three things, all testable here:
    #   (i)   a WIDE panel of canonical PRC targets unrelated to SHH should rise too, if it is
    #         generic de-repression;
    #   (ii)  ligand-driven SHH needs the LIGANDS and SMO, which are the pathway's only
    #         vismodegib-relevant nodes;
    #   (iii) GLI1 is the most specific canonical SHH output. Night 4's node was specifically
    #         "SMO inhibition (vismodegib)", which acts UPSTREAM of GLI — so if GLI elevation is
    #         SMO-independent, the therapeutic conclusion fails even if the premise holds.
    PRC_TARGETS_NONSHH = [
        "HOXA9", "HOXA10", "HOXA11", "HOXD10", "HOXD11", "HOXD13", "CDKN2A", "CDKN1C",
        "GATA4", "GATA6", "WT1", "PAX3", "MYT1", "NEUROD1", "SOX2", "FOXG1", "LHX2",
        "NKX2-5", "TBX5", "EN1", "EN2", "MSX1", "MSX2", "DLX1", "DLX2",
    ]
    gmC = gene_matrix(table, probe2sym, set(PRC_TARGETS_NONSHH) | set(PANEL))
    prc_rows = compare(gmC, idx_bcor, idx_ews, "BCOR", "EWS", PRC_TARGETS_NONSHH, floor)
    ok = [r for r in prc_rows if "status" not in r]
    prc_up = [r for r in ok if r["delta_median"] > 1.0 and r["p_mannwhitney"] < 0.05]
    shh_core_ok = [r for r in shh if "status" not in r and r["gene"] in SHH_OUTPUT]
    shh_up = [r for r in shh_core_ok if r["delta_median"] > 1.0 and r["p_mannwhitney"] < 0.05]
    # size-matched comparison of effect magnitudes
    prc_deltas = [r["delta_median"] for r in ok]
    shh_deltas = [r["delta_median"] for r in shh_core_ok]
    try:
        U_c, p_c = stats.mannwhitneyu(shh_deltas, prc_deltas, alternative="two-sided")
    except ValueError:
        U_c, p_c = float("nan"), float("nan")
    log("\n[C] COMPETING EXPLANATION — generic PRC1.1 de-repression vs SHH-specific activation")
    for r in sorted(ok, key=lambda r: -r["delta_median"]):
        log(f"      {r['gene']:<8} BCOR {r['median_BCOR']:8.3f}  EWS {r['median_EWS']:8.3f}  "
            f"delta {r['delta_median']:+7.3f}  cliff {r['cliffs_delta']:+.2f}  p={r['p_mannwhitney']:.4f}")
    log(f"\n      non-SHH PRC targets up >1 log2 and p<0.05: {len(prc_up)}/{len(ok)} "
        f"-> {[r['gene'] for r in prc_up]}")
    log(f"      SHH-output genes up >1 log2 and p<0.05:     {len(shh_up)}/{len(shh_core_ok)} "
        f"-> {[r['gene'] for r in shh_up]}")
    log(f"      median delta: SHH output {np.median(shh_deltas):+.3f} vs "
        f"non-SHH PRC targets {np.median(prc_deltas):+.3f}  (Mann-Whitney p={p_c:.4f})")
    log(f"      LIGANDS + SMO (the only vismodegib-relevant nodes): "
        + ", ".join(f"{g} {getr(shh, g)['delta_median']:+.2f}"
                    f"{'*' if getr(shh, g)['p_mannwhitney'] < 0.05 else ''}"
                    for g in ["SHH", "IHH", "DHH", "SMO"] if getr(shh, g)))
    out["part_C_competing_explanation"] = {
        "rationale": ("BCOR is a core non-canonical PRC1.1 component; GLI2, GLI3 and PTCH1 are "
                      "themselves Polycomb-target transcription factors, so generic de-repression "
                      "and SHH activation predict the same elevation of those three genes."),
        "prc_nonshh_rows": prc_rows,
        "n_prc_nonshh_up": len(prc_up), "n_prc_nonshh_tested": len(ok),
        "prc_nonshh_up_genes": [r["gene"] for r in prc_up],
        "n_shh_output_up": len(shh_up), "shh_output_up_genes": [r["gene"] for r in shh_up],
        "median_delta_shh_output": round(float(np.median(shh_deltas)), 3),
        "median_delta_prc_nonshh": round(float(np.median(prc_deltas)), 3),
        "p_shh_vs_prc_effect_sizes": float(p_c),
        "ligand_and_smo_deltas": {g: getr(shh, g)["delta_median"]
                                  for g in ["SHH", "IHH", "DHH", "SMO"] if getr(shh, g)},
        "GLI1_delta": getr(shh, "GLI1")["delta_median"] if getr(shh, "GLI1") else None,
        "GLI1_p": getr(shh, "GLI1")["p_mannwhitney"] if getr(shh, "GLI1") else None,
    }

    json.dump(out, open(HERE / "results.json", "w"), indent=1)
    for name, rows in [("gse34800_shh_and_entity.csv", ent + shh + classI_34),
                       ("gse60740_classI_and_knockdown.csv", s1b + s2)]:
        keys = sorted({k for r in rows for k in r})
        with open(HERE / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)
    log("\nwrote results.json + 2 CSVs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
