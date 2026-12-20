#!/usr/bin/env python
"""Sim 15 — L-W1's K3 specificity test, re-run at SINGLE-CELL-TYPE resolution.

Night 3 (Sim 12) ran K3 on **GTEx v8 bulk tissue**, 54 sites, and it did not fire: silence alone
flagged 14/54 normal tissues, the missing-self AND stress-ligand gate reduced that to 1/54 (testis).
`simulation-output/leads-register.md` logged `L-W1-K3-suff` at **0.25** and recorded *why*: bulk
medians average over cell types, so they **structurally cannot see an MHC-I-low sub-population inside
an MHC-I-adequate tissue** — which is exactly the owner's stem-cell-niche worry. The register names
this re-run as the only move that can shift that number, on the **data** independence axis, and names
a second move on the **direction** axis: try to *falsify* the AND-gate rather than reproduce it.

This sim does both, with the IDENTICAL rule from Sim 12 (`run_lw1.py:k3_specificity`) so the two are
comparable: geometric-mean presentation score, max NKG2D-ligand as the stress signal (NKG2D binds any
one of them), bottom-quartile presentation cut, across-cohort median stress cut.

KILL CRITERIA, stated before the run:

  K3-sc-A  SUFFICIENCY SURVIVES. The AND-gate's false-positive share at single-cell resolution is
           no worse than ~2x the bulk share AND no long-lived / irreplaceable cell type survives the
           gate => the resolution upgrade did not break it and `L-W1-K3-suff` may rise above 0.25.

  K3-sc-B  K3 FIRES AT SINGLE-CELL RESOLUTION (the kill). The false-positive share rises materially
           OR any irreplaceable cell type (neurons, cardiomyocytes, hepatocytes, stem/progenitor
           cells, memory lymphocytes) is presentation-low AND stress-ligand-high => silence plus one
           stress signal does NOT separate a silent tumour cell from a silent normal cell, and
           BOTH L-W1 arms fail on discrimination regardless of how either counts or waits.

  METHOD CONTROL. HPA single-cell must reproduce three facts that are not in question: brain/neural
           cell types are MHC-I-low, immune cell types are MHC-I-high, and proliferative progenitor
           types are MKI67-high. If it does not, the dataset or its normalisation is unusable here
           and the output is "method uninformative", not a result.

Real data only: Human Protein Atlas single-cell-type consensus (nCPM), 155 cell types.
Research simulation / hypothesis generation. Not medical advice, not a treatment recommendation.
"""
from __future__ import annotations

import csv
import io
import json
import pathlib
import sys
import zipfile

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"

# Identical panel to Sim 12.
PRESENTATION = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"]
NKG2D_LIGANDS = ["MICA", "MICB", "ULBP1", "ULBP2", "ULBP3", "RAET1E", "RAET1G"]
DNAM1_LIGANDS = ["PVR", "NECTIN2"]
PROLIF = ["MKI67", "TOP2A", "CCNB1"]
BRAKE = ["HLA-E"]
PANEL = PRESENTATION + NKG2D_LIGANDS + DNAM1_LIGANDS + PROLIF + BRAKE + ["NLRC5"]

# The owner named these as the specificity worry. Mapped onto HPA cell-type labels, which is only
# possible at single-cell resolution - that is the point of this re-run.
IRREPLACEABLE = {
    "neurons": ["brain excitatory neurons", "brain inhibitory neurons", "other brain neurons",
                "retinal ganglion cells", "retinal amacrine cells", "retinal bipolar cells",
                "retinal horizontal cells", "rod photoreceptor cells", "cone photoreceptor cells"],
    "glia / CNS support": ["astrocytes", "oligodendrocytes", "oligodendrocyte progenitor cells",
                           "microglia", "bergmann glia", "ependymal cells", "müller glia",
                           "schwann cells"],
    "hepatocytes": ["hepatocytes", "cholangiocytes"],
    "cardiomyocytes / muscle": ["cardiomyocytes", "myonuclei", "myosatellite cells"],
    "stem / progenitor": ["hematopoietic stem cells", "bone marrow mscs", "enteric stem cells",
                          "pituitary stem cells", "gastric progenitor cells",
                          "undifferentiated spermatogonia", "respiratory basal cells",
                          "basal keratinocytes", "esophageal basal cells", "basal prostatic cells",
                          "salivary basal cells", "epididymal basal cells",
                          "fibro-adipogenic progenitors", "oocytes"],
    "memory lymphocytes": ["t-cells", "b-cells", "plasma cells", "nk-cells",
                           "innate lymphoid cells", "thymocytes"],
    "immune-privileged": ["sertoli cells", "leydig cells", "peritubular myoid cells",
                          "early primary spermatocytes", "late primary spermatocytes",
                          "early spermatids", "late spermatids", "differentiating spermatogonia",
                          "retinal pigment epithelial cells", "syncytiotrophoblasts",
                          "cytotrophoblasts", "extravillous trophoblasts"],
}
NEURAL = set(IRREPLACEABLE["neurons"]) | set(IRREPLACEABLE["glia / CNS support"])
IMMUNE = {"t-cells", "b-cells", "nk-cells", "monocytes", "macrophages", "cdcs", "pdcs",
          "plasma cells", "neutrophils", "mast cells", "basophils", "microglia", "kupffer cells"}
PROLIFERATIVE = {"hematopoietic stem cells", "enteric transient amplifying cells",
                 "erythrocyte progenitors", "neutrophil progenitors", "monocyte progenitors",
                 "megakaryocyte progenitors", "megakaryocyte-erythroid progenitors",
                 "differentiating spermatogonia", "undifferentiated spermatogonia",
                 "gastric progenitor cells", "thymocytes"}

# Bulk reference from Sim 12, for the comparison this sim exists to make.
BULK = {"n_sites": 54, "n_R1_silence": 14, "n_R2_andgate": 1, "r2_survivor": "Testis"}


def log(m: str = "") -> None:
    print(m, flush=True)


def geo(vals) -> float:
    v = np.asarray([x for x in vals if x is not None and x > 0], dtype=float)
    return float(np.exp(np.log(v).mean())) if v.size else np.nan


def load_hpa() -> tuple[dict, list[str]]:
    zp = DATA / "rna_single_cell_type.tsv.zip"
    if not zp.exists():
        raise SystemExit(f"MISSING {zp} — download it first. Not substituting data.")
    want = set(PANEL)
    vals: dict[str, dict[str, float]] = {g: {} for g in PANEL}
    with zipfile.ZipFile(zp) as z:
        name = z.namelist()[0]
        with z.open(name) as fh:
            r = csv.DictReader(io.TextIOWrapper(fh), delimiter="\t")
            for row in r:
                g = row["Gene name"]
                if g in want:
                    vals[g][row["Cell type"]] = float(row["nCPM"])
    present = [g for g in PANEL if vals[g]]
    absent = [g for g in PANEL if not vals[g]]
    if absent:
        log(f"  [HPA] panel genes with NO single-cell record: {absent}")
    cells = sorted(set.intersection(*[set(vals[g]) for g in present]))
    return {g: vals[g] for g in present}, cells


def method_control(panel: dict, cells: list[str], rows: list[dict]) -> dict:
    by = {r["cell_type"]: r for r in rows}
    pres_med = float(np.nanmedian([r["presentation"] for r in rows]))
    neural = [by[c]["presentation"] for c in cells if c in NEURAL]
    immune = [by[c]["presentation"] for c in cells if c in IMMUNE]
    prolif_hi = [by[c]["proliferation"] for c in cells if c in PROLIFERATIVE]
    prolif_all = [r["proliferation"] for r in rows]
    out = {
        "neural_median_presentation": float(np.nanmedian(neural)),
        "immune_median_presentation": float(np.nanmedian(immune)),
        "cohort_median_presentation": pres_med,
        "proliferative_median_MKI67axis": float(np.nanmedian(prolif_hi)),
        "cohort_median_MKI67axis": float(np.nanmedian(prolif_all)),
        "n_cell_types_with_undefined_proliferation": int(np.sum(np.isnan(prolif_all))),
    }
    out["neural_below_cohort"] = bool(out["neural_median_presentation"] < pres_med)
    out["immune_above_cohort"] = bool(out["immune_median_presentation"] > pres_med)
    out["proliferative_above_cohort"] = bool(
        out["proliferative_median_MKI67axis"] > out["cohort_median_MKI67axis"])
    out["passes"] = bool(out["neural_below_cohort"] and out["immune_above_cohort"]
                         and out["proliferative_above_cohort"])
    log("\n[CONTROL] three facts that are not in question:")
    log(f"  neural presentation median      {out['neural_median_presentation']:>9.1f}  "
        f"(cohort {pres_med:.1f})  below cohort: {out['neural_below_cohort']}")
    log(f"  immune presentation median      {out['immune_median_presentation']:>9.1f}  "
        f"above cohort: {out['immune_above_cohort']}")
    log(f"  progenitor proliferation median {out['proliferative_median_MKI67axis']:>9.1f}  "
        f"(cohort {out['cohort_median_MKI67axis']:.1f})  above cohort: "
        f"{out['proliferative_above_cohort']}")
    log(f"  >>> method control passes: {out['passes']}")
    return out


def main() -> int:
    log("Sim 15 — L-W1 K3 specificity at SINGLE-CELL-TYPE resolution")
    log("Human Protein Atlas single-cell consensus (nCPM). Identical rule to Sim 12.\n")

    panel, cells = load_hpa()
    log(f"  cell types: {len(cells)}   panel genes resolved: {len(panel)}")

    rows = []
    for c in cells:
        pres = geo([panel[g][c] for g in PRESENTATION if g in panel])
        stress = max(panel[g][c] for g in NKG2D_LIGANDS if g in panel)
        dnam = max(panel[g][c] for g in DNAM1_LIGANDS if g in panel)
        prol = geo([panel[g][c] for g in PROLIF if g in panel])
        rows.append({
            "cell_type": c, "presentation": pres, "stress_max": stress,
            "dnam1_max": dnam, "proliferation": prol,
            "hla_e": panel["HLA-E"][c] if "HLA-E" in panel else np.nan,
            "nlrc5": panel["NLRC5"][c] if "NLRC5" in panel else np.nan,
        })

    ctrl = method_control(panel, cells, rows)

    pres_v = np.array([r["presentation"] for r in rows])
    stress_v = np.array([r["stress_max"] for r in rows])
    hlae_v = np.array([r["hla_e"] for r in rows])
    p_med, s_med = float(np.nanmedian(pres_v)), float(np.nanmedian(stress_v))
    hlae_med = float(np.nanmedian(hlae_v))
    for r in rows:
        r["pres_rel_median"] = round(r["presentation"] / p_med, 3)
        r["stress_rel_median"] = round(r["stress_max"] / s_med, 3)
    rows.sort(key=lambda r: r["presentation"])

    log("\n[K3-sc] the 15 LOWEST-presentation normal CELL TYPES")
    log(f"  {'cell type':<42}{'present':>9}{'xmed':>7}{'stress':>8}{'xmed':>7}{'HLA-E':>8}{'prolif':>8}")
    for r in rows[:15]:
        log(f"  {r['cell_type']:<42}{r['presentation']:>9.1f}{r['pres_rel_median']:>7.2f}"
            f"{r['stress_max']:>8.1f}{r['stress_rel_median']:>7.2f}{r['hla_e']:>8.1f}"
            f"{r['proliferation']:>8.1f}")

    log("\n[K3-sc] stringency sweep — R1 silence alone / R2 AND-gate / R3 + proliferation")
    log(f"  {'presentation cut (quantile)':<32}{'R1':>7}{'R2':>7}{'R3':>7}{'R1 %':>8}{'R2 %':>8}")
    sweep = []
    for q in (0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50):
        pcut = float(np.nanquantile(pres_v, q))
        r1 = [r for r in rows if r["presentation"] <= pcut]
        r2 = [r for r in r1 if r["stress_max"] > s_med]
        prol_med = float(np.nanmedian([x["proliferation"] for x in rows]))
        r3 = [r for r in r2 if np.isfinite(r["proliferation"]) and r["proliferation"] > prol_med]
        sweep.append({"quantile": q, "presentation_cut": round(pcut, 2),
                      "n_R1_silence": len(r1), "n_R2_andgate": len(r2), "n_R3_plus_prolif": len(r3),
                      "pct_R1": round(100 * len(r1) / len(rows), 1),
                      "pct_R2": round(100 * len(r2) / len(rows), 1)})
        log(f"  q={q:<30.2f}{len(r1):>7}{len(r2):>7}{len(r3):>7}"
            f"{100*len(r1)/len(rows):>7.1f}%{100*len(r2)/len(rows):>7.1f}%")

    # The comparison this sim exists to make, at the SAME bottom-quartile cut as Sim 12.
    pcut25 = float(np.nanquantile(pres_v, 0.25))
    r1_25 = [r for r in rows if r["presentation"] <= pcut25]
    r2_25 = [r for r in r1_25 if r["stress_max"] > s_med]
    sc_share = len(r2_25) / len(rows)
    bulk_share = BULK["n_R2_andgate"] / BULK["n_sites"]
    log(f"\n[K3-sc] AT THE BOTTOM-QUARTILE CUT, the same cut Sim 12 used:")
    log(f"  bulk  (GTEx v8, 54 tissue sites): silence alone {BULK['n_R1_silence']}/{BULK['n_sites']}"
        f"  -> AND-gate {BULK['n_R2_andgate']}/{BULK['n_sites']} = {100*bulk_share:.1f}%")
    log(f"  single-cell (HPA, {len(rows)} cell types): silence alone {len(r1_25)}/{len(rows)}"
        f"  -> AND-gate {len(r2_25)}/{len(rows)} = {100*sc_share:.1f}%")
    log(f"  ratio single-cell / bulk false-positive share: {sc_share/bulk_share:.2f}x")

    log("\n  cell types that SURVIVE the AND-gate (presentation-low AND stress-ligand-high):")
    survivors = []
    for r in sorted(r2_25, key=lambda x: x["presentation"]):
        cats = [k for k, v in IRREPLACEABLE.items() if r["cell_type"] in v]
        unmitigated = bool(r["hla_e"] < hlae_med)
        survivors.append({**{k: r[k] for k in ("cell_type", "presentation", "pres_rel_median",
                                              "stress_max", "stress_rel_median", "hla_e",
                                              "proliferation")},
                          "owner_categories": cats, "hla_e_below_median": unmitigated})
        log(f"    {r['cell_type']:<40} pres {r['pres_rel_median']:.2f}x  "
            f"stress {r['stress_rel_median']:.2f}x  HLA-E {r['hla_e']:.1f}"
            f"{'  [HLA-E BELOW MEDIAN - unmitigated]' if unmitigated else ''}"
            f"{('  <- ' + ', '.join(cats)) if cats else ''}")

    # Direction axis: the explicit falsification attempt.
    log("\n[FALSIFY] the owner's named worries, by category — "
        "does ANY irreplaceable cell type sit in the attacked quadrant?")
    worry_report = {}
    by = {r["cell_type"]: r for r in rows}
    for cat, members in IRREPLACEABLE.items():
        present_members = [m for m in members if m in by]
        flagged_r1 = [m for m in present_members if by[m]["presentation"] <= pcut25]
        flagged_r2 = [m for m in flagged_r1 if by[m]["stress_max"] > s_med]
        worry_report[cat] = {
            "n_cell_types_in_data": len(present_members),
            "n_silence_alone": len(flagged_r1),
            "n_survive_AND_gate": len(flagged_r2),
            "silence_alone": flagged_r1,
            "survive_AND_gate": flagged_r2,
            "median_presentation_rel": round(float(np.median(
                [by[m]["pres_rel_median"] for m in present_members])), 3) if present_members else None,
        }
        log(f"  {cat:<26} n={len(present_members):<3} silence-alone {len(flagged_r1):<3} "
            f"survive AND-gate {len(flagged_r2):<3} {flagged_r2 if flagged_r2 else ''}")

    irreplaceable_survivors = sorted({m for v in worry_report.values() for m in v["survive_AND_gate"]})

    k3_fires = bool(sc_share > 2 * bulk_share or irreplaceable_survivors)
    verdict = {
        "method_control_passes": ctrl["passes"],
        "bulk_andgate_share": round(bulk_share, 4),
        "singlecell_andgate_share": round(sc_share, 4),
        "ratio": round(sc_share / bulk_share, 3),
        "irreplaceable_cell_types_surviving_andgate": irreplaceable_survivors,
        "K3_sc_fires": k3_fires,
    }
    log("\n[VERDICT]")
    if not ctrl["passes"]:
        log("  METHOD UNINFORMATIVE — the control failed; no claim about K3 either way.")
        verdict["verdict"] = "METHOD UNINFORMATIVE"
    elif k3_fires:
        log("  *** K3-sc-B FIRES *** — the AND-gate does NOT separate a silent tumour cell from a")
        log("      silent normal cell once resolution is raised. Both L-W1 arms fail on")
        log("      discrimination, as the night-3 brief pre-registered.")
        verdict["verdict"] = "K3-sc-B FIRES"
    else:
        log("  K3-sc-A — sufficiency survives the resolution upgrade.")
        verdict["verdict"] = "K3-sc-A - sufficiency survives"

    with (HERE / "singlecell_presentation_panel.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    (HERE / "results.json").write_text(json.dumps({
        "sim": 15,
        "title": "L-W1 K3 specificity at single-cell-type resolution",
        "source": "Human Protein Atlas single-cell-type consensus nCPM",
        "n_cell_types": len(rows),
        "method_control": ctrl,
        "sweep": sweep,
        "bottom_quartile": {"presentation_cut": pcut25,
                            "stress_cut_median": s_med,
                            "n_R1_silence": len(r1_25),
                            "n_R2_andgate": len(r2_25),
                            "survivors": survivors},
        "owner_worry_categories": worry_report,
        "verdict": verdict,
        "bulk_reference_sim12": BULK,
    }, indent=2, default=str))
    log("\nWrote singlecell_presentation_panel.csv and results.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
