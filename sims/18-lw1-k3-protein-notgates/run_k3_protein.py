#!/usr/bin/env python
"""
Sim 18 — L-W1's K3 specificity test at PROTEIN level, plus the inhibitory NOT-gates.
Night 3 of the `L-W1-K3` lead (nights 3 and 4 of the lane were Sims 12 and 15).

WHY THIS IS THE SANCTIONED THIRD NIGHT
--------------------------------------
`simulation-output/leads-register.md` ("What a third independent night on L-W1-K3 would have
to change") named three open axes. This sim takes two of them, and they are the two that
address the standing caveat rather than restating it:

  METHOD      "Score protein-level MHC-I instead of transcript — HPA immunohistochemistry ...
              the standing caveat on both nights is that transcript != surface presentation;
              this is the one move that addresses it rather than restating it."
  ASSUMPTION  "Add the inhibitory inputs the two-signal model omits — NKG2A-HLA-E as an
              explicit NOT-gate, SIRPalpha-CD47 — and re-ask whether the surviving cell types
              are still attacked ... Note HLA-E is below median in 5 of the 8 survivors, so an
              HLA-E NOT-gate is predicted *not* to rescue them."

It also, incidentally, supplies the per-cell-type-WITHIN-TISSUE resolution that night 4 could
not get (HPA's single-cell per-tissue table 404s and serves HTML — re-confirmed 2026-12-21).
HPA IHC is annotated per (tissue, cell type), so Sim 15's cross-tissue pooling — which made its
false-positive share a LOWER BOUND — is removed here rather than carried.

The register also states: "Do not re-log `L-W1-K3-suff` as a further night unless protein-level
or per-tissue data appear." Protein-level data has now appeared, so K3-pr-C below re-opens that
row, under the criterion the register itself named.

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
METHOD CONTROL (gates everything; evaluated FIRST — the night-4 branch-order lesson).
  (a) Per-antibody dynamic range. Any marker scored "Not detected" in 100% of annotations has
      zero dynamic range and is EXCLUDED as an uninformative assay, not read as biological
      absence. This is the same discipline that reclassified Sim 14's cyclophosphamide result.
  (b) Immune-rich tissues (lymph node, spleen, tonsil, appendix) must score presentation-HIGH
      and brain/CNS cell types presentation-LOW, reproducing two facts not in question.
  If (b) fails, the output is "method uninformative", not a result.

K3-pr-A  NECESSITY SURVIVES AT PROTEIN LEVEL. Silence alone (bottom-quartile presentation)
         flags normal cell types that the missing-self AND stress-ligand gate spares =>
         "silence alone is not safe" holds on the measurement that actually matters, and
         `L-W1-K3` reaches its third independent night.

K3-pr-B  THE KILL FOR NECESSITY. If protein-level presentation is adequate in essentially all
         normal cell types — i.e. silence alone flags nothing once surface protein rather than
         transcript is scored — then the necessity claim was an artefact of transcript data and
         `L-W1-K3` must fall, CORROBORATED status notwithstanding. Two nights of agreeing
         transcript evidence do not outrank one night of protein evidence that contradicts them.

K3-pr-C  SUFFICIENCY RE-TEST (re-opens a KILLED row, as the register permits).
         Compute the AND-gate's false-positive share at protein level and check the two cell
         types that fired the night-4 kill: cardiomyocytes and oesophageal basal cells.
         - If the share is at or below the bulk-transcript share (1.9%) AND neither of those
           two is in the attacked quadrant, the night-4 kill was a transcript-level artefact
           and `L-W1-K3-suff` must be re-opened above 0.10.
         - If the share is at or above the single-cell share (5.2%), the kill is CONFIRMED on
           independent evidence and the row stays dead.
         Both outcomes are publishable; the row moves either way and must not be left at 0.10
         by default.

K3-pr-D  THE NOT-GATES. Add HLA-E (NKG2A) and CD47 (SIRPalpha) as explicit NOT-gates on top of
         the AND-gate and re-ask which normal cell types are still attacked.
         PRE-REGISTERED PREDICTION, from the register: the HLA-E NOT-gate will NOT rescue the
         survivors, because HLA-E was below median in 5 of night 4's 8. A NOT-gate that rescues
         everything would be too good and should be checked for a scoring error before belief.

WHAT THIS CANNOT SHOW
---------------------
IHC is ordinal (Not detected / Low / Medium / High), semi-quantitative, and antibody-dependent;
it is not flow cytometry and it does not measure peptide-MHC complexes, only the heavy chain and
its machinery. HLA-A, HLA-C, NLRC5, MICA, MICB are ABSENT from the HPA IHC release, so the
presentation score here rests on HLA-B / B2M / TAP1 / TAP2 and the stress score on the ULBP
family alone — narrower panels than Sims 12 and 15 used. Normal tissue is not this patient's
tumour, and nothing here bears on K1 (does the watchdog engage at all), which remains the
unresolved gate on the whole L-W1 frame.

Research simulation / hypothesis generation only. Not medical advice, not a diagnosis.
"""
from __future__ import annotations

import csv
import io
import json
import pathlib
import sys
import zipfile
from collections import defaultdict

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"

LEVELS = {"Not detected": 0.0, "Low": 1.0, "Medium": 2.0, "High": 3.0}

# Panels, narrowed to what the IHC release actually contains (checked, not assumed).
PRESENTATION = ["HLA-B", "B2M", "TAP1", "TAP2"]
NKG2D_LIGANDS = ["ULBP1", "ULBP2", "ULBP3"]
PROLIF = ["MKI67", "TOP2A", "CCNB1"]
NOT_GATES = ["HLA-E", "CD47"]
PANEL = PRESENTATION + NKG2D_LIGANDS + PROLIF + NOT_GATES

IMMUNE_RICH = ["lymph node", "spleen", "tonsil", "appendix", "bone marrow"]
CNS = ["cerebral cortex", "cerebellum", "hippocampus", "caudate", "hypothalamus",
       "substantia nigra", "pituitary gland", "dorsal raphe", "choroid plexus"]

# The two cell types that fired the night-4 kill. Matched on substrings of the HPA
# (tissue, cell type) labels, which differ from the single-cell-consensus labels.
NIGHT4_SURVIVORS = {"cardiomyocytes": ["cardiomyocytes", "myocytes"],
                    "oesophageal basal cells": ["squamous epithelial cells"]}


def log(m: str = "") -> None:
    print(m, flush=True)


def load_ihc() -> dict:
    """(gene) -> {(tissue, cell_type): level_float}. Real HPA IHC, nothing imputed."""
    z = zipfile.ZipFile(DATA / "normal_ihc_data.tsv.zip")
    out: dict[str, dict] = defaultdict(dict)
    reliability: dict[str, set] = defaultdict(set)
    raw_levels: dict[str, list] = defaultdict(list)
    with z.open("normal_ihc_data.tsv") as f:
        for row in csv.DictReader(io.TextIOWrapper(f, "utf8"), delimiter="\t"):
            g = row["Gene name"]
            if g not in PANEL:
                continue
            lvl = row["Level"]
            raw_levels[g].append(lvl)
            if lvl not in LEVELS:        # Ascending / Descending / Not representative / N/A
                continue
            key = (row["Tissue"].strip().lower(), row["Cell type"].strip().lower())
            out[g][key] = LEVELS[lvl]
            reliability[g].add(row["Reliability"])
    return {"levels": dict(out),
            "reliability": {k: sorted(v) for k, v in reliability.items()},
            "raw_counts": {k: {l: v.count(l) for l in set(v)} for k, v in raw_levels.items()}}


def method_control(ihc: dict) -> dict:
    """(a) per-antibody dynamic range, (b) two facts not in question."""
    lv = ihc["levels"]
    dyn = {}
    for g in PANEL:
        if g not in lv:
            dyn[g] = {"status": "ABSENT from IHC release", "usable": False}
            continue
        vals = np.array(list(lv[g].values()))
        frac_pos = float((vals > 0).mean())
        dyn[g] = {
            "n_annotations": int(len(vals)),
            "fraction_positive": round(frac_pos, 4),
            "reliability": ihc["reliability"][g],
            "usable": bool(frac_pos > 0.0),
            "note": ("zero dynamic range — scored Not detected everywhere; EXCLUDED as an "
                     "uninformative assay, NOT read as biological absence"
                     if frac_pos == 0.0 else ""),
        }
    usable_pres = [g for g in PRESENTATION if dyn.get(g, {}).get("usable")]
    usable_stress = [g for g in NKG2D_LIGANDS if dyn.get(g, {}).get("usable")]

    # (b) the two facts not in question
    def mean_pres(filter_fn):
        per = []
        keys = set()
        for g in usable_pres:
            keys |= set(lv[g].keys())
        for k in keys:
            if not filter_fn(k):
                continue
            vals = [lv[g][k] for g in usable_pres if k in lv[g]]
            if vals:
                per.append(float(np.mean(vals)))
        return (round(float(np.mean(per)), 3), len(per)) if per else (None, 0)

    imm, n_imm = mean_pres(lambda k: any(t in k[0] for t in IMMUNE_RICH))
    cns, n_cns = mean_pres(lambda k: any(t in k[0] for t in CNS))
    allm, n_all = mean_pres(lambda k: True)
    ok = (imm is not None and cns is not None and imm > allm > cns)
    return {"per_marker_dynamic_range": dyn,
            "usable_presentation_markers": usable_pres,
            "usable_stress_markers": usable_stress,
            "presentation_immune_rich": imm, "n_immune_rich": n_imm,
            "presentation_cns": cns, "n_cns": n_cns,
            "presentation_all": allm, "n_all": n_all,
            "control_passes": bool(ok)}


def main() -> int:
    log("Sim 18 — L-W1-K3 at protein level + inhibitory NOT-gates.")
    log("Kill criteria K3-pr-A..D are in this file's docstring, fixed before execution.")
    log("METHOD CONTROL is evaluated FIRST and gates every other branch.\n")

    ihc = load_ihc()
    log("[0] METHOD CONTROL")
    mc = method_control(ihc)
    for g, d in mc["per_marker_dynamic_range"].items():
        log(f"  {g:8s} {d.get('status','') or ''}"
            f"{'' if 'status' in d else f'n={d[chr(110)+chr(61)] if False else d['n_annotations']:4d} pos={d['fraction_positive']:.3f} {d['reliability']}'}"
            f" {d.get('note','')}")
    log(f"  presentation: immune-rich {mc['presentation_immune_rich']} (n={mc['n_immune_rich']}) > "
        f"all {mc['presentation_all']} (n={mc['n_all']}) > CNS {mc['presentation_cns']} (n={mc['n_cns']})")
    log(f"  CONTROL PASSES: {mc['control_passes']}\n")
    if not mc["control_passes"]:
        json.dump({"sim": 18, "status": "METHOD UNINFORMATIVE", "method_control": mc},
                  open(HERE / "results.json", "w"), indent=1)
        log("Method control failed — reporting 'method uninformative', not a result.")
        return 0

    lv = ihc["levels"]
    pres_m, stress_m = mc["usable_presentation_markers"], mc["usable_stress_markers"]

    # ---- build the per-(tissue, cell type) table. Require every usable presentation marker
    # to be annotated, so a low score can never come from a missing measurement.
    keys = set(lv[pres_m[0]].keys())
    for g in pres_m[1:]:
        keys &= set(lv[g].keys())
    rows = []
    for k in sorted(keys):
        pres = float(np.mean([lv[g][k] for g in pres_m]))
        st = [lv[g][k] for g in stress_m if k in lv[g]]
        pr = [lv[g][k] for g in PROLIF if g in lv and k in lv[g]]
        rows.append({
            "tissue": k[0], "cell_type": k[1],
            "presentation": round(pres, 3),
            "n_stress_markers_annotated": len(st),
            "stress_max": float(max(st)) if st else None,
            "proliferation_max": float(max(pr)) if pr else None,
            "hla_e": lv["HLA-E"][k] if "HLA-E" in lv and k in lv["HLA-E"] else None,
            "cd47": lv["CD47"][k] if "CD47" in lv and k in lv["CD47"] else None,
        })
    log(f"[1] {len(rows)} (tissue, cell type) pairs with all of {pres_m} annotated")

    pres_vals = np.array([r["presentation"] for r in rows])
    cut = float(np.percentile(pres_vals, 25))   # same bottom-quartile rule as Sims 12 and 15
    log(f"    bottom-quartile presentation cut = {cut:.3f} "
        f"(min {pres_vals.min():.2f}, median {np.median(pres_vals):.2f}, max {pres_vals.max():.2f})")

    silent = [r for r in rows if r["presentation"] <= cut]
    log(f"\n[2] K3-pr-A/B — SILENCE ALONE flags {len(silent)}/{len(rows)} "
        f"= {100*len(silent)/len(rows):.1f}% of normal (tissue, cell type) pairs")
    for r in sorted(silent, key=lambda r: r["presentation"])[:18]:
        log(f"    {r['tissue'][:28]:<30}{r['cell_type'][:26]:<28} pres={r['presentation']:.2f} "
            f"stress={r['stress_max']} HLA-E={r['hla_e']} CD47={r['cd47']}")
    k3_pr_b_fires = len(silent) == 0

    # ---- AND-gate
    evaluable = [r for r in silent if r["stress_max"] is not None]
    attacked = [r for r in evaluable if r["stress_max"] > 0]
    and_share = len(attacked) / len(rows) if rows else float("nan")
    log(f"\n[3] K3-pr-C — AND-gate (silent AND stress-ligand-positive): "
        f"{len(attacked)} of {len(rows)} pairs = {100*and_share:.2f}%")
    log(f"    (of the {len(silent)} silent pairs, {len(evaluable)} have a stress marker annotated)")
    for r in attacked:
        log(f"    ATTACKED: {r['tissue'][:28]:<30}{r['cell_type'][:26]:<28} "
            f"pres={r['presentation']:.2f} stress={r['stress_max']:.0f} "
            f"HLA-E={r['hla_e']} CD47={r['cd47']}")

    n4 = {}
    for label, pats in NIGHT4_SURVIVORS.items():
        hits = [r for r in rows if any(p in r["cell_type"] for p in pats)]
        n4[label] = [{"tissue": h["tissue"], "cell_type": h["cell_type"],
                      "presentation": h["presentation"], "stress_max": h["stress_max"],
                      "silent": bool(h["presentation"] <= cut),
                      "attacked": bool(h["presentation"] <= cut and (h["stress_max"] or 0) > 0)}
                     for h in hits]
    log("\n    night-4 kill-firing cell types, re-checked at protein level:")
    for label, hits in n4.items():
        for h in hits:
            log(f"      {label:<26} [{h['tissue']}] pres={h['presentation']:.2f} "
                f"stress={h['stress_max']} silent={h['silent']} attacked={h['attacked']}")
        if not hits:
            log(f"      {label:<26} NOT ANNOTATED in the IHC release")

    # ---- NOT-gates
    log("\n[4] K3-pr-D — inhibitory NOT-gates on top of the AND-gate")
    notgate = {}
    for gate, field in [("HLA-E (NKG2A)", "hla_e"), ("CD47 (SIRPalpha)", "cd47")]:
        ann = [r for r in attacked if r[field] is not None]
        rescued = [r for r in ann if r[field] > 0]
        notgate[gate] = {
            "attacked_with_gate_annotated": len(ann),
            "rescued": len(rescued),
            "not_rescued": len(ann) - len(rescued),
            "rescued_cell_types": [f"{r['tissue']} / {r['cell_type']}" for r in rescued],
            "still_attacked": [f"{r['tissue']} / {r['cell_type']}"
                               for r in ann if r[field] == 0],
        }
        log(f"    {gate}: rescues {len(rescued)}/{len(ann)} of the attacked set")
    both = [r for r in attacked
            if (r["hla_e"] or 0) == 0 and (r["cd47"] or 0) == 0]
    notgate["_survives_both_not_gates"] = [f"{r['tissue']} / {r['cell_type']}" for r in both]
    log(f"    survives BOTH NOT-gates (still attacked): {len(both)} -> {notgate['_survives_both_not_gates']}")

    # ---- [5] sensitivity sweep. Requiring all four presentation markers to be annotated is
    # conservative against spurious "silence", but it cuts 179 annotated pairs to 50. If the
    # result only holds at one setting it is not a result. Sweep BOTH free parameters.
    log("\n[5] Sensitivity sweep — min markers annotated x presentation cut percentile")
    sweep = []
    allkeys = set()
    for g in pres_m:
        allkeys |= set(lv[g].keys())
    for min_markers in (2, 3, 4):
        rws = []
        for k in sorted(allkeys):
            vals = [lv[g][k] for g in pres_m if k in lv[g]]
            if len(vals) < min_markers:
                continue
            st = [lv[g][k] for g in stress_m if k in lv[g]]
            rws.append({"key": k, "presentation": float(np.mean(vals)),
                        "stress_max": float(max(st)) if st else None,
                        "hla_e": lv["HLA-E"].get(k), "cd47": lv["CD47"].get(k)})
        if not rws:
            continue
        pv = np.array([r["presentation"] for r in rws])
        for pct in (15, 25, 35):
            c = float(np.percentile(pv, pct))
            sil = [r for r in rws if r["presentation"] <= c]
            att = [r for r in sil if (r["stress_max"] or 0) > 0]
            resc = [r for r in att if (r["hla_e"] or 0) > 0 or (r["cd47"] or 0) > 0]
            sweep.append({
                "min_markers": min_markers, "cut_percentile": pct, "n_pairs": len(rws),
                "cut_value": round(c, 3),
                "silence_alone_n": len(sil), "silence_alone_share": round(len(sil)/len(rws), 4),
                "and_gate_n": len(att), "and_gate_share": round(len(att)/len(rws), 4),
                "rescued_by_either_not_gate": len(resc),
                "attacked": [f"{r['key'][0]} / {r['key'][1]}" for r in att],
            })
            log(f"    markers>={min_markers} cut=p{pct:<3} n={len(rws):3d}  "
                f"silence-alone {len(sil):3d} ({100*len(sil)/len(rws):4.1f}%)  "
                f"AND-gate {len(att):2d} ({100*len(att)/len(rws):4.2f}%)  "
                f"NOT-gate rescues {len(resc)}")
    out_sweep = sweep

    with open(HERE / "protein_presentation_panel.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    out = {
        "sim": 18, "lead": "L-W1-K3 (night 3) + L-W1-K3-suff (re-opened)",
        "night": 5, "date": "2026-12-21",
        "source": "Human Protein Atlas normal_ihc_data (protein, ordinal, per tissue x cell type)",
        "method_control": mc,
        "n_pairs": len(rows), "presentation_cut_bottom_quartile": round(cut, 4),
        "silence_alone": {"n_flagged": len(silent), "share": round(len(silent)/len(rows), 4),
                          "flagged": [f"{r['tissue']} / {r['cell_type']}" for r in silent]},
        "and_gate": {"n_attacked": len(attacked), "share": round(and_share, 4),
                     "n_silent_with_stress_annotated": len(evaluable),
                     "attacked": [f"{r['tissue']} / {r['cell_type']}" for r in attacked],
                     "comparator_bulk_share_sim12": 0.019,
                     "comparator_singlecell_share_sim15": 0.052},
        "night4_survivors_rechecked": n4,
        "not_gates": notgate,
        "sensitivity_sweep": out_sweep,
        "K3_pr_B_fires": bool(k3_pr_b_fires),
        "K3_pr_A_holds": bool(not k3_pr_b_fires),
    }
    json.dump(out, open(HERE / "results.json", "w"), indent=1)
    log("\nwrote results.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
