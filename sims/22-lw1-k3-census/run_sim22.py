#!/usr/bin/env python
"""
Sim 22 — L-W1-K3 night 4: the AND-gate necessity test on a NON-HPA provider.

NIGHT 6 (2026-12-22). Research simulation only — NOT medical advice, NOT a diagnosis,
NOT a testing or treatment recommendation.

----------------------------------------------------------------------------------------------
WHY THIS SIM EXISTS, AND WHAT IT IS AND IS NOT
----------------------------------------------------------------------------------------------
`L-W1-K3` is the register's only OWNER-READY row (3 nights: GTEx bulk -> HPA single-cell transcript
-> HPA immunohistochemistry; 0.90 -> 0.92 -> 0.95). Caution 3 attached to that promotion is a
SOURCE CORRELATION the independence table structurally cannot catch:

    "nights 4 and 5 both draw on the Human Protein Atlas - different release, different assay,
     different antibodies, but the same curating organisation. A fourth night should use a
     non-HPA source."

The register named the move and named the block: CZI CELLxGENE Census, `cellxgene-census` not
installed. **It was installed tonight.** This sim is that fourth night.

**WHAT THIS ROW IS: a NEGATIVE RESULT and a DESIGN CONSTRAINT.** The claim is that any surveillance
rule keyed on MHC-I silence ALONE would fire on a large fraction of normal human cell types. There
is NOTHING HERE TO ACT ON and nothing to recommend. It constrains how a watchdog-targeting idea
could ever be designed; it does not propose one. This paragraph travels with the row (ADR-0026).

**K1 STILL GATES THE WHOLE L-W1 FRAME** - does the watchdog engage on this tumour at all, or never
engage? Fourth consecutive night of recording that this needs immune-infiltrate data on THIS
tumour, which does not exist, and is therefore not advanceable in silico. If K1 resolves the wrong
way, a well-characterised AND-gate answers a misapplied question.

----------------------------------------------------------------------------------------------
THE SCORING RULE IS COPIED UNCHANGED so that only the DATA LAYER differs
----------------------------------------------------------------------------------------------
PERFORMANCE NOTE (recorded, not hidden): a first attempt used CAP=300 (~185,000 cells) with
UNSORTED soma_joinids and did not return in 85 minutes. TileDB-SOMA reads by coordinate block, so
scattered ids cost many random reads. This version sorts the ids and uses CAP=60. The scoring rule
below is UNCHANGED either way.

Presentation score = mean of HLA-A, HLA-B, HLA-C, B2M, TAP1
Stress score       = mean of ULBP1, ULBP2, ULBP3, MICA, MICB, RAET1E
NOT-gates          = HLA-E (NKG2A), CD47 (SIRPalpha)
"Silence-flagged"  = presentation below the cut percentile of the cohort
"Attacked"         = silence-flagged AND stress above the cohort median (the AND-gate)

----------------------------------------------------------------------------------------------
PRE-REGISTERED KILL CRITERIA - fixed BEFORE first execution, evaluated in this order
----------------------------------------------------------------------------------------------
K4-A  METHOD CONTROL, EVALUATED FIRST. Immune cell types must rank ABOVE the cohort mean on the
      presentation score and CNS cell types BELOW it. If a 36-million-cell atlas cannot reproduce
      that, the scoring is not measuring antigen presentation and nothing below is interpretable
      -> NOT TESTABLE. (Same control as nights 3, 4 and 5.)

K4-B  THE NECESSITY KILL. The claim under test is that silence ALONE is unsafe. It dies if silence
      alone flags only a small minority of normal cell types.
      FIRES IF: silence alone flags < 10% of cell types at the matched cut.
      Nights 3/4/5 gave 26% (bulk), 25% (single-cell transcript), 34% (protein).

K4-C  CROSS-NIGHT PREDICTION, REGISTERED IN ADVANCE (ADR-0026). Night 5 found neurons in the
      attacked quadrant at every sweep setting where anything was attacked, and night 4 found 8/9
      neural types silence-flagged. PREDICTION: a non-HPA atlas should ALSO place neural cell types
      in the silence-flagged set. Recorded as borne out ONLY if neural types are over-represented
      among the flagged relative to their cohort share.

K4-D  PROVIDER-INDEPENDENCE. The point of the night. If the flagged fraction falls OUTSIDE the
      21-44% band that nights 3-5 produced, the earlier estimate was provider-specific.
      This does not kill the row either way - it calibrates it.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(parents=True, exist_ok=True)
ACCESS_DATE = "2026-12-22"
CENSUS_VERSION = "2025-11-08"

PRESENT = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1"]
STRESS = ["ULBP1", "ULBP2", "ULBP3", "MICA", "MICB", "RAET1E"]
NOTGATE = ["HLA-E", "CD47"]
PROLIF = ["MKI67", "TOP2A"]          # method-control context, as in nights 4-5
GENES = PRESENT + STRESS + NOTGATE + PROLIF

MIN_CELLS = 500        # a cell type must have at least this many cells to enter
CAP = 60               # cells sampled per cell type (see PERFORMANCE NOTE in the docstring)
SEED = 20261222

IMMUNE_KEY = ["t cell", "b cell", "monocyte", "macrophage", "natural killer", "dendritic",
              "neutrophil", "plasma cell", "lymphocyte", "thymocyte", "mast cell",
              "megakaryocyte", "granulocyte", "myeloid"]
CNS_KEY = ["neuron", "glia", "astrocyte", "oligodendrocyte", "microglia", "purkinje",
           "neuroblast", "interneuron", "neural", "bergmann", "ependymal"]
NEURAL_KEY = CNS_KEY


def classify(ct):
    c = ct.lower()
    if any(k in c for k in CNS_KEY):
        return "CNS/neural"
    if any(k in c for k in IMMUNE_KEY):
        return "immune"
    return "other"


def main():
    import cellxgene_census as cc

    print("=" * 94)
    print("Sim 22 — L-W1-K3 night 4: AND-gate necessity on a NON-HPA provider (CZI CELLxGENE)")
    print(f"access date {ACCESS_DATE} · census {CENSUS_VERSION}")
    print("THIS ROW IS A NEGATIVE RESULT AND A DESIGN CONSTRAINT — nothing here is actionable.")
    print("K1 still gates the whole L-W1 frame (4th consecutive night of recording this).")
    print("Research simulation only — not medical advice, not a diagnosis.")
    print("=" * 94)

    with cc.open_soma(census_version=CENSUS_VERSION) as census:
        h = census["census_data"]["homo_sapiens"]

        print("\n[1] obs for normal, primary, single-cell human data")
        obs = h.obs.read(
            value_filter=("is_primary_data == True and disease == 'normal' "
                          "and suspension_type == 'cell'"),
            column_names=["soma_joinid", "cell_type", "tissue_general", "assay"],
        ).concat().to_pandas()
        print(f"    {len(obs):,} cells · {obs.cell_type.nunique()} cell types · "
              f"{obs.tissue_general.nunique()} tissues")

        obs = obs[obs.cell_type != "unknown"]
        vc = obs.cell_type.value_counts()
        keep = vc[vc >= MIN_CELLS].index.tolist()
        obs = obs[obs.cell_type.isin(keep)]
        print(f"    {len(keep)} cell types with >= {MIN_CELLS} cells")

        picks = (obs.groupby("cell_type", group_keys=False, observed=True)[
                     ["soma_joinid", "cell_type"]]
                    .apply(lambda g: g.sample(min(len(g), CAP), random_state=SEED)))
        # SORTED coords: TileDB-SOMA reads by coordinate block, so scattered joinids cost many
        # random reads. A first attempt with CAP=300 and unsorted ids did not return in 85 min;
        # recorded in RESULTS.md rather than silently retried.
        ids = np.sort(picks.soma_joinid.to_numpy())
        print(f"    sampled up to {CAP}/cell type -> {len(ids):,} cells (sorted joinids)")

        print("\n[2] expression slice for the gene panel")
        ad = cc.get_anndata(
            census=census, organism="Homo sapiens",
            obs_coords=ids,
            var_value_filter=f"feature_name in {GENES}",
            obs_column_names=["soma_joinid", "cell_type", "tissue_general"],
            var_column_names=["feature_name"],
        )
        print(f"    anndata {ad.shape} · genes {list(ad.var.feature_name)}")

    X = ad.X
    try:
        X = X.toarray()
    except AttributeError:
        X = np.asarray(X)
    # Census raw counts -> CP10K then log1p, so cell types of different depth are comparable
    tot = X.sum(axis=1, keepdims=True)
    tot[tot == 0] = 1
    Xn = np.log1p(X / tot * 1e4)
    E = pd.DataFrame(Xn, columns=list(ad.var.feature_name))
    E["cell_type"] = ad.obs.cell_type.to_numpy()

    prof = E.groupby("cell_type").mean(numeric_only=True)
    n_per = E.cell_type.value_counts()
    print(f"    per-cell-type profiles: {prof.shape[0]} cell types")

    have = lambda gs: [g for g in gs if g in prof.columns]
    missing = [g for g in GENES if g not in prof.columns]
    if missing:
        print(f"    NOT PRESENT in census var: {missing} — recorded, not substituted")

    prof["presentation"] = prof[have(PRESENT)].mean(axis=1)
    prof["stress"] = prof[have(STRESS)].mean(axis=1)
    prof["klass"] = [classify(c) for c in prof.index]
    prof["n_cells"] = [int(n_per[c]) for c in prof.index]

    # ============================================== K4-A method control FIRST
    print("\n" + "=" * 94)
    print("[K4-A] METHOD CONTROL — evaluated FIRST, gates everything below")
    print("=" * 94)
    overall = prof.presentation.mean()
    imm = prof[prof.klass == "immune"].presentation.mean()
    cns = prof[prof.klass == "CNS/neural"].presentation.mean()
    print(f"    presentation score — immune {imm:.3f} · all {overall:.3f} · CNS/neural {cns:.3f}")
    print(f"    (n: immune {int((prof.klass=='immune').sum())}, "
          f"CNS/neural {int((prof.klass=='CNS/neural').sum())}, "
          f"other {int((prof.klass=='other').sum())})")
    k4a = not (imm > overall > cns)
    print(f"    ==> K4-A {'FAILS — NOT TESTABLE' if k4a else 'PASSES'}")
    if k4a:
        (DATA / "sim22_verdict.json").write_text(json.dumps(
            {"K4-A": "FAIL", "verdict": "NOT TESTABLE"}, indent=1))
        return

    # ============================================== the sweep
    print("\n" + "=" * 94)
    print("[SWEEP] silence-alone vs AND-gate across cut percentiles")
    print("=" * 94)
    stress_med = prof.stress.median()
    print(f"  {'cut pct':>8s} {'silence alone':>16s} {'AND-gate':>14s} {'neural flagged':>16s}")
    sweep = {}
    for cut in (10, 15, 20, 25, 30, 33, 40):
        thr = np.percentile(prof.presentation, cut)
        silent = prof[prof.presentation <= thr]
        attacked = silent[silent.stress > stress_med]
        neural_flagged = int((silent.klass == "CNS/neural").sum())
        sweep[cut] = {"silence_n": int(len(silent)), "silence_pct": 100 * len(silent) / len(prof),
                      "and_n": int(len(attacked)), "and_pct": 100 * len(attacked) / len(prof),
                      "neural_flagged": neural_flagged}
        print(f"  {cut:7d}% {len(silent):6d} ({100*len(silent)/len(prof):5.1f}%) "
              f"{len(attacked):6d} ({100*len(attacked)/len(prof):4.1f}%) "
              f"{neural_flagged:10d}")

    MATCHED = 25
    thr = np.percentile(prof.presentation, MATCHED)
    silent = prof[prof.presentation <= thr]
    attacked = silent[silent.stress > stress_med]
    sil_pct = 100 * len(silent) / len(prof)

    # ============================================== K4-B necessity kill
    print("\n" + "=" * 94)
    print(f"[K4-B] THE NECESSITY KILL — silence alone at the matched {MATCHED}th-percentile cut")
    print("=" * 94)
    print(f"    silence alone flags {len(silent)}/{len(prof)} = {sil_pct:.1f}% of normal cell types")
    print(f"    nights 3/4/5 for comparison: 26% bulk · 25% single-cell transcript · 34% protein")
    k4b = sil_pct < 10
    print(f"    ==> K4-B {'FIRES — silence alone is reasonably safe' if k4b else 'does NOT fire'}")

    # ============================================== K4-C cross-night prediction
    print("\n" + "=" * 94)
    print("[K4-C] CROSS-NIGHT PREDICTION — are neural cell types over-represented among flagged?")
    print("=" * 94)
    neur_cohort = (prof.klass == "CNS/neural").sum()
    neur_flag = (silent.klass == "CNS/neural").sum()
    share_cohort = 100 * neur_cohort / len(prof)
    share_flag = 100 * neur_flag / len(silent) if len(silent) else 0
    print(f"    neural share of the cohort  {neur_cohort}/{len(prof)} = {share_cohort:.1f}%")
    print(f"    neural share of the flagged {neur_flag}/{len(silent)} = {share_flag:.1f}%")
    print(f"    enrichment {share_flag/share_cohort:.2f}x" if share_cohort else "")
    k4c = share_flag > share_cohort
    print(f"    ==> prediction {'BORNE OUT' if k4c else 'NOT borne out'}")
    print(f"\n    neural cell types in the flagged set:")
    for c in silent[silent.klass == "CNS/neural"].index[:25]:
        print(f"      · {c}")

    # ============================================== K4-D provider independence
    print("\n" + "=" * 94)
    print("[K4-D] PROVIDER-INDEPENDENCE — is the flagged fraction inside the 21-44% band?")
    print("=" * 94)
    band = [min(v["silence_pct"] for v in sweep.values()),
            max(v["silence_pct"] for v in sweep.values())]
    print(f"    this night's sweep band: {band[0]:.1f}% - {band[1]:.1f}%")
    print(f"    nights 3-5 band:         21% - 44%")
    inside = 21 <= sil_pct <= 44
    print(f"    matched-cut value {sil_pct:.1f}% is "
          f"{'INSIDE' if inside else 'OUTSIDE'} the earlier band")

    # ============================================== NOT-gates
    print("\n" + "=" * 94)
    print("[NOT-GATES] do HLA-E / CD47 rescue the attacked set? (killed on night 5 — re-asked here)")
    print("=" * 94)
    if len(attacked):
        for g in have(NOTGATE):
            med = prof[g].median()
            resc = int((attacked[g] > med).sum())
            print(f"    {g}: rescues {resc}/{len(attacked)} attacked cell types "
                  f"(above cohort median {med:.3f})")
    else:
        print("    attacked set is empty at the matched cut")

    print("\n  Attacked (silence-flagged AND stress-high) at the matched cut:")
    for c in attacked.index[:25]:
        print(f"      · {c}  [{attacked.loc[c,'klass']}]")

    prof.to_csv(DATA / "census_celltype_profiles.csv")
    (DATA / "sim22_verdict.json").write_text(json.dumps({
        "access_date": ACCESS_DATE, "census_version": CENSUS_VERSION,
        "n_cells_sampled": int(len(ids)), "n_cell_types": int(len(prof)),
        "genes_missing": missing,
        "K4-A": "PASS", "K4-B_fired": bool(k4b),
        "K4-C_prediction_borne_out": bool(k4c),
        "K4-D_inside_earlier_band": bool(inside),
        "matched_cut_silence_pct": float(sil_pct),
        "sweep": sweep,
        "neural_share_cohort": float(share_cohort), "neural_share_flagged": float(share_flag),
        "attacked": list(attacked.index), "flagged_neural": list(
            silent[silent.klass == "CNS/neural"].index),
    }, indent=1))

    print("\n" + "=" * 94)
    print("SUMMARY")
    print("=" * 94)
    print(f"  K4-A method control ..... PASS")
    print(f"  K4-B necessity kill ..... {'FIRED' if k4b else 'did not fire'} ({sil_pct:.1f}%)")
    print(f"  K4-C cross-night pred ... {'BORNE OUT' if k4c else 'not borne out'}")
    print(f"  K4-D inside 21-44% band . {inside}")
    print("\n  NEGATIVE RESULT / DESIGN CONSTRAINT. Nothing actionable. K1 still gates the frame.")
    print("  Research simulation / hypothesis generation only. Not medical advice.")


if __name__ == "__main__":
    main()
