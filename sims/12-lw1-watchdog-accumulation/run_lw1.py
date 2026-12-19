#!/usr/bin/env python3
"""Sim 12 — L-W1: does anything accumulate across repeated non-signalling encounters?

The owner's question (verbatim in `simulation-output/leads-register.md`): if the tumour is in an
infinite loop of not raising a signal, and the watchdog leaves and comes back to the same radio
silence, can the watchdog keep track — "three strikes you are out"? And the owner's second thought:
maybe it does not count at all, but instead **waits long enough**.

This sits INSIDE V4 "Immune Watchdog" (a fixed vector, golden rule #8). Not a fifth vector.

TWO ARMS, RUN AGAINST EACH OTHER (not in isolation):
  Arm A  discrete counting   — n separate non-signalling encounters; needs a counter that SURVIVES
                               disengagement and re-encounter.
  Arm B  dwell time          — one continuous or cumulative period of silence is itself the trigger;
                               needs no counter, only an integrator.
            B-local   : integrator resets completely on disengagement (single-contact only)
            B-target  : integrator lives on the TARGET, so dwell accumulates across effector cells

K3 (SPECIFICITY) IS EVALUATED FIRST, BEFORE ANY PER-ARM CONCLUSION, per the brief. If silence cannot
be distinguished from benign quiescence, BOTH arms fail together and that is the result, not a caveat.

SECTION ORDER
  [K3] real-data specificity test on GTEx v8 normal tissue (54 sites) — can an AND-gate discriminate?
  [1]  Arm A vs Arm B under the two discriminating conditions the brief names
  [2]  where the state would have to live, and whether anything could hold it
  [3]  kill criteria K0-K3 evaluated
  [4]  calibrated confidence PER ARM

TIER: `Mechanistic` for the GTEx analysis (real data, real expression), `Theoretical` for the
encounter-dynamics model (the contact statistics are literature-informed ranges, not measurements).
NOT a diagnosis, NOT medical advice, NOT a treatment recommendation.
"""
from __future__ import annotations
import os, json, csv
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
RNG = np.random.default_rng(20261219)

PRESENTATION = ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"]
NKG2D_LIGANDS = ["MICA", "MICB", "ULBP1", "ULBP2", "ULBP3", "RAET1E", "RAET1G"]
DNAM1_LIGANDS = ["PVR", "NECTIN2"]
PROLIF = ["MKI67", "TOP2A", "CCNB1"]

# Tissues the owner named explicitly as the specificity worry, mapped to GTEx site ids.
OWNER_WORRY = {
    "hepatocytes": ["Liver"],
    "neurons": [t for t in [] ],          # filled at run time from the brain sites
    "immune-privileged": ["Testis", "Brain_Cortex", "Brain_Cerebellum"],
    "memory lymphocytes": ["Whole_Blood", "Spleen"],
    "stem-cell niches": ["Colon_Transverse", "Small_Intestine_Terminal_Ileum", "Skin_Sun_Exposed_Lower_leg"],
}


def geo(vals):
    v = np.asarray([x for x in vals if x is not None and x > 0], dtype=float)
    return float(np.exp(np.log(v).mean())) if len(v) else np.nan


def load():
    p = os.path.join(DATA, "gtex_v8_lw1_panel.json")
    if not os.path.exists(p):
        raise SystemExit(f"MISSING {p} — run fetch_gtex.py first. Not substituting data.")
    with open(p) as fh:
        blob = json.load(fh)
    panel = blob["panel"]
    tissues = sorted(set.intersection(*[set(panel[g]["medians"]) for g in panel]))
    return panel, tissues, blob.get("failures", [])


def k3_specificity(panel, tissues):
    """Can an AND-gate separate a silent tumour cell from silent/quiescent normal tissue?

    Tested at TISSUE resolution on real GTEx v8 medians. The necessary condition for ANY
    silence-keyed rule to be safe is that the (low-presentation AND high-stress-ligand) quadrant
    is sparsely occupied by normal tissue. That is what this measures.
    """
    rows = []
    for t in tissues:
        pres = geo([panel[g]["medians"][t] for g in PRESENTATION])
        stress = max(panel[g]["medians"][t] for g in NKG2D_LIGANDS)   # NKG2D binds ANY of them
        dnam = max(panel[g]["medians"][t] for g in DNAM1_LIGANDS)
        prol = geo([panel[g]["medians"][t] for g in PROLIF])
        rows.append(dict(tissue=t, presentation=pres, stress_max=stress,
                         dnam1_max=dnam, proliferation=prol,
                         hla_e=panel["HLA-E"]["medians"][t]))
    pres_v = np.array([r["presentation"] for r in rows])
    stress_v = np.array([r["stress_max"] for r in rows])
    p_med, s_med = float(np.median(pres_v)), float(np.median(stress_v))
    for r in rows:
        r["pres_rel_median"] = round(r["presentation"] / p_med, 3)
        r["stress_rel_median"] = round(r["stress_max"] / s_med, 3)
    rows.sort(key=lambda r: r["presentation"])

    print("=" * 84)
    print("[K3] SPECIFICITY — evaluated FIRST, on real GTEx v8 data (54 normal tissue sites)")
    print("=" * 84)
    print("\n  The 10 LOWEST-presentation normal tissues — i.e. the normal tissue that most looks")
    print("  like 'radio silence' to a missing-self rule:")
    print(f"  {'tissue':<36}{'presentation':>13}{'xmedian':>9}{'stress':>9}{'xmed':>7}{'prolif':>8}")
    for r in rows[:10]:
        print(f"  {r['tissue']:<36}{r['presentation']:>13.1f}{r['pres_rel_median']:>9.2f}"
              f"{r['stress_max']:>9.1f}{r['stress_rel_median']:>7.2f}{r['proliferation']:>8.1f}")

    # --- the quadrant test, swept over stringency rather than fixed at one arbitrary cut ---
    print("\n  QUADRANT TEST — how many of the 54 normal tissues satisfy each rule?")
    print(f"  {'stringency (presentation cut)':<34}{'R1 silence':>12}{'R2 AND-gate':>13}{'R3 +prolif':>12}")
    sweep = []
    for q in [0.10, 0.15, 0.20, 0.25, 0.33, 0.50]:
        pcut = float(np.quantile(pres_v, q))
        r1 = [r for r in rows if r["presentation"] <= pcut]
        r2 = [r for r in r1 if r["stress_max"] > s_med]
        prol_med = float(np.median([r["proliferation"] for r in rows]))
        r3 = [r for r in r2 if r["proliferation"] > prol_med]
        print(f"  {'bottom ' + str(int(q*100)) + '% (TPM<=' + f'{pcut:.0f}' + ')':<34}"
              f"{len(r1):>12}{len(r2):>13}{len(r3):>12}")
        sweep.append(dict(quantile=q, presentation_cut=round(pcut, 2), n_R1_silence=len(r1),
                          n_R2_and_gate=len(r2), n_R3_and_prolif=len(r3),
                          R2_tissues=";".join(r["tissue"] for r in r2)))
    print("\n  R1 = presentation below cut (silence alone)")
    print("  R2 = R1 AND NKG2D-ligand above the across-tissue median (the AND-gate)")
    print("  R3 = R2 AND proliferation above median (silence + stress + cycling)")

    pcut25 = float(np.quantile(pres_v, 0.25))
    r1_25 = [r for r in rows if r["presentation"] <= pcut25]
    r2_25 = [r for r in r1_25 if r["stress_max"] > s_med]
    he_v = np.array([r["hla_e"] for r in rows])
    he_med = float(np.median(he_v))
    print(f"\n  At the bottom-quartile cut, the AND-gate's surviving false positives are:")
    for r in r2_25:
        he_rank = int((he_v > r["hla_e"]).sum()) + 1
        print(f"    {r['tissue']:<30} presentation {r['pres_rel_median']:.2f}x median, "
              f"stress {r['stress_rel_median']:.2f}x median,")
        print(f"    {'':<30} HLA-E {r['hla_e']:.1f} = {r['hla_e']/he_med:.2f}x median, "
              f"rank {he_rank}/{len(rows)}")
        if r["hla_e"] < he_med:
            print(f"    {'':<30} >> NO compensating NKG2A/HLA-E brake. This false positive is")
            print(f"    {'':<30}    UNMITIGATED: low classical MHC-I, stress ligand present,")
            print(f"    {'':<30}    AND low HLA-E. The worst possible combination.")
    if not r2_25:
        print("    (none)")

    print("\n  The owner's named worry-tissues, checked individually:")
    brain = [t for t in tissues if t.startswith("Brain")]
    named = {"Liver (hepatocytes)": ["Liver"],
             "Brain (neurons)": brain[:4],
             "Testis (immune-privileged)": ["Testis"],
             "Whole blood / spleen (memory lymphocytes)": ["Whole_Blood", "Spleen"]}
    bytis = {r["tissue"]: r for r in rows}
    for label, ts in named.items():
        for t in ts:
            if t in bytis:
                r = bytis[t]
                silent = r["presentation"] <= pcut25
                gated = silent and r["stress_max"] > s_med
                print(f"    {label[:28]:<30}{t:<28} silent={'YES' if silent else 'no ':<4} "
                      f"AND-gate fires={'YES' if gated else 'no'}")
    return rows, sweep, pcut25, s_med


def arms(n_eff_grid, lam_grid, horizon_days=30.0, n_sim=4000,
         strikes=3, contact_min_mean=20.0, T_B_min=90.0, tau_A_days=7.0):
    """Arm A (per-effector counter) vs Arm B (dwell integrator) on the discriminating conditions.

    Contact statistics: NK-target conjugates are minutes-to-tens-of-minutes events (single-cell
    imaging, PMID 26320254 — NK subsets differ in migration and contact dynamics). We model contact
    duration as exponential with mean `contact_min_mean` and encounters as Poisson at rate `lam`
    per day per target. These are literature-INFORMED ranges, not measurements -> `Theoretical`.

    Arm A: each effector carries its own counter; fires when one effector reaches `strikes` on the
           same target. Counter decays with half-life `tau_A_days`.
    Arm B-local: fires if any SINGLE contact exceeds `T_B_min`.
    Arm B-target: fires when CUMULATIVE dwell on the target (summed over all effectors) exceeds
           `T_B_min`; state lives on the target, not the effector.
    """
    res = []
    for n_eff in n_eff_grid:
        for lam in lam_grid:
            fa = fbl = fbt = 0
            for _ in range(n_sim):
                # encounter times over the horizon
                k = RNG.poisson(lam * horizon_days)
                if k == 0:
                    continue
                times = np.sort(RNG.uniform(0, horizon_days, k))
                durs = RNG.exponential(contact_min_mean, k)
                who = RNG.integers(0, n_eff, k)       # which effector cell each contact is with
                # Arm B-local: any single contact long enough
                if durs.max() > T_B_min:
                    fbl += 1
                # Arm B-target: cumulative dwell on the target
                if durs.sum() > T_B_min:
                    fbt += 1
                # Arm A: per-effector decaying counter
                hit = False
                for e in np.unique(who):
                    ts = times[who == e]
                    c = 0.0; last = ts[0]
                    for t in ts:
                        c *= 0.5 ** ((t - last) / tau_A_days)
                        c += 1.0
                        last = t
                        if c >= strikes:
                            hit = True; break
                    if hit:
                        break
                if hit:
                    fa += 1
            res.append(dict(n_effectors=n_eff, encounters_per_day=lam,
                            P_armA_counter=round(fa / n_sim, 4),
                            P_armB_local=round(fbl / n_sim, 4),
                            P_armB_target=round(fbt / n_sim, 4)))
    return res


def main() -> None:
    out = lambda n: os.path.join(HERE, n)
    panel, tissues, failures = load()
    if failures:
        print("NOTE: these genes failed to download and are excluded (not substituted):", failures)
    print(f"GTEx v8 panel loaded: {len(panel)} genes x {len(tissues)} tissue sites\n")

    rows, sweep, pcut25, s_med = k3_specificity(panel, tissues)
    with open(out("k3_tissue_scores.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(out("k3_quadrant_sweep.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(sweep[0])); w.writeheader(); w.writerows(sweep)

    # ------------------------------------------------------------------ #
    print("\n" + "=" * 84)
    print("[1] ARM A vs ARM B on the two discriminating conditions named in the brief")
    print("=" * 84)
    print("  Condition (a) SPARSE ENCOUNTERS: low contact rate.")
    print("  Condition (b) EFFECTOR TURNOVER: the same silent target met by DIFFERENT effectors.")
    print("  Fixed: 30-day horizon, mean contact 20 min, threshold 3 strikes / 90 min dwell,")
    print("         counter half-life 7 d. Literature-INFORMED ranges, not measurements.\n")
    grid = arms(n_eff_grid=[1, 3, 10, 50, 300], lam_grid=[0.2, 1.0, 5.0, 20.0])
    print(f"  {'n_effectors':>12}{'enc/day':>9}{'Arm A':>9}{'Arm B-local':>13}{'Arm B-target':>14}")
    for r in grid:
        print(f"  {r['n_effectors']:>12}{r['encounters_per_day']:>9.1f}"
              f"{r['P_armA_counter']:>9.3f}{r['P_armB_local']:>13.3f}{r['P_armB_target']:>14.3f}")
    with open(out("arm_discrimination_grid.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(grid[0])); w.writeheader(); w.writerows(grid)

    def at(n, l, key):
        return [r for r in grid if r["n_effectors"] == n and r["encounters_per_day"] == l][0][key]
    print("\n  THE DISCRIMINATION, read off the grid:")
    print(f"   (b) effector turnover at 5 enc/day: Arm A {at(1,5.0,'P_armA_counter'):.3f} (1 effector)"
          f" -> {at(300,5.0,'P_armA_counter'):.3f} (300 effectors).")
    print(f"       Arm B-target is unchanged at {at(300,5.0,'P_armB_target'):.3f} — it does not care who")
    print("       the effector is, because the state is on the TARGET.")
    print(f"   (a) sparse encounters at 0.2/day: Arm A {at(1,0.2,'P_armA_counter'):.3f} (1 effector), "
          f"Arm B-local {at(1,0.2,'P_armB_local'):.3f}, Arm B-target {at(1,0.2,'P_armB_target'):.3f}.")
    print("       >> THIS CORRECTS THE BRIEF. The brief predicted that sparse encounters separate the")
    print("       arms — 'a timer keyed on continuous exposure never fires if contacts are brief and")
    print("       widely spaced, whereas a counter still accumulates'. That holds only against")
    print("       Arm B-LOCAL. Arm B-TARGET is CUMULATIVE, not continuous, so it fires as readily as")
    print("       the counter under sparseness. The brief conflated 'continuous' with 'cumulative'.")
    print("       Sparseness is therefore NOT a discriminating condition between Arm A and the viable")
    print("       form of Arm B. Effector turnover (b) is the ONLY one that separates them — and it")
    print("       separates them decisively, in Arm B's favour.")

    # ------------------------------------------------------------------ #
    print("\n" + "=" * 84)
    print("[2] WHERE WOULD THE STATE LIVE? (the engineering half of K0)")
    print("=" * 84)
    for sub, verdict in [
        ("effector-intrinsic counter (epigenetic / transcriptional)",
         "Exists as a CLASS but not as a counter of non-signalling encounters. Adaptive NKG2C+ NK "
         "cells (PMID 15304389, 21825173) and cytokine-induced memory-like NK cells are real "
         "persistent states — but both are induced by STRONG signals (HCMV, IL-12/15/18), i.e. they "
         "remember ENGAGEMENT, never its absence."),
        ("receptor set-point (NK education / licensing)",
         "Real and quantitative (PMID 16079848) — but it calibrates responsiveness against SELF-MHC "
         "at a developmental set-point. It is NOT a tally over target encounters. The 'three strikes' "
         "analogy DISSOLVES on contact with the actual mechanism, exactly as the brief predicted."),
        ("desensitization by sustained ligand (the inverse)",
         "Real, and it runs the WRONG WAY (PMID 16116470): sustained NKG2D-ligand exposure IMPAIRS "
         "NK surveillance. Persistent engagement produces hyporesponsiveness, not escalation. Any "
         "engineered accumulator must fight this, not exploit it."),
        ("state held on the TARGET / in the niche",
         "The only substrate the dynamics favour (Arm B-target above). But nothing known marks a "
         "target cell as 'has been inspected N times', and engineering one means writing durable "
         "state onto a tumour cell you do not control — the hardest delivery problem in the set."),
        ("synthetic circuit in an engineered cell product",
         "The most tractable branch: a recombinase/CRISPRa-style counter in a CAR-NK is a known "
         "synthetic-biology primitive. But it inherits the specificity problem whole — see K3."),
    ]:
        print(f"\n  - {sub}\n      {verdict}")

    # ------------------------------------------------------------------ #
    pres_v = np.array([r["presentation"] for r in rows])
    r1_25 = [r for r in rows if r["presentation"] <= pcut25]
    r2_25 = [r for r in r1_25 if r["stress_max"] > s_med]
    print("\n" + "=" * 84)
    print("[3] KILL CRITERIA")
    print("=" * 84)
    print(f"\n  K3 (specificity — kills BOTH arms at once):")
    print(f"      Silence alone flags {len(r1_25)}/{len(rows)} normal tissues at the bottom-quartile cut.")
    print(f"      The AND-gate reduces that to {len(r2_25)}/{len(rows)}.")
    k3_fires = len(r2_25) >= max(3, 0.10 * len(rows))
    print(f"      -> K3 {'*** FIRES ***' if k3_fires else 'does NOT fire at tissue resolution'}")
    print("      BUT READ THE LIMITATION IN [4]: GTEx is BULK tissue. It cannot see an MHC-I-low")
    print("      stem-cell niche inside an MHC-I-high tissue, which is precisely the owner's worry.")
    print("      This test can RULE IN a specificity problem; it is weak at ruling one OUT.")
    print("\n  K0 (Arm A, natural mechanism + substrate):")
    print("      (a) natural-mechanism half: FIRES. No described mechanism counts non-signalling")
    print("          encounters. Licensing is a developmental set-point against self-MHC; NK memory")
    print("          is memory of strong engagement; sustained ligand causes desensitization, not")
    print("          escalation. The 'three strikes' mechanism is not known to exist.")
    print("      (b) engineering half: does NOT fire. A synthetic counter in a cell product is a")
    print("          standard primitive. So Arm A survives ONLY as an engineered branch.")
    print("\n  K1 (misapplied premise):")
    print("      NOT RESOLVED — and it is the sharpest objection. The frame assumes engage-then-")
    print("      disengage. If MHC-I-low tumour cells are instead never productively engaged, or")
    print("      the limiting step is NK infiltration rather than NK decision, counting is")
    print("      irrelevant however good the biology. This sim CANNOT settle it: it has no data on")
    print("      this tumour's immune infiltrate. Flagged as the top gap.")
    print("\n  K2 (Arm B, integrator above the synapse timescale):")
    print("      PARTIALLY FIRES. Dwell-time sensing is real at the synapse (seconds-minutes) but")
    print("      resets on disengagement; nothing described integrates silence over hours-to-days.")
    print("      Arm B-local is therefore real-but-useless at the owner's timescale; Arm B-target")
    print("      is the only dynamically viable form and has no known substrate.")

    # ------------------------------------------------------------------ #
    print("\n" + "=" * 84)
    print("[4] CALIBRATED CONFIDENCE, PER ARM")
    print("=" * 84)
    for claim, conf, basis in [
        ("Arm A as NATURAL biology does not exist as described", 0.85,
         "licensing is developmental, not a tally (PMID 16079848); NK memory is of engagement "
         "(15304389, 21825173); sustained ligand desensitizes (16116470). Three independent lines, "
         "all pointing the same way."),
        ("Arm A as an ENGINEERED circuit is constructible", 0.60,
         "synthetic counters are a known primitive, but no NK/CAR-NK implementation was located "
         "this night; not verified against a specific construct."),
        ("Arm B exists at the synapse timescale", 0.80,
         "serial engagement and contact-duration heterogeneity are established (PMID 26320254)."),
        ("Arm B integrates over hours-to-days", 0.20,
         "no described mechanism; Arm B-local resets on disengagement."),
        ("Arm B-target dominates Arm A under effector turnover", 0.75,
         "direct model result; robust across the grid, but the contact statistics are "
         "literature-informed ranges, not measurements."),
        ("An AND-gate is NECESSARY (silence alone is not safe)", 0.90,
         f"{len(r1_25)}/{len(rows)} normal tissues are flagged by silence alone on real GTEx data."),
        ("An AND-gate is SUFFICIENT for safety", 0.25,
         "bulk-tissue resolution cannot exclude MHC-I-low sub-populations; the test is "
         "structurally optimistic."),
    ]:
        print(f"\n  [{conf:.2f}] {claim}\n        {basis}")

    with open(out("confidence_per_arm.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["claim", "confidence", "basis"])
        w.writerow(["ArmA_natural_exists_as_described", 0.15, "inverted: 0.85 that it does NOT"])
        w.writerow(["ArmA_engineerable", 0.60, "synthetic counter primitive, no NK construct located"])
        w.writerow(["ArmB_synapse_timescale", 0.80, "PMID 26320254"])
        w.writerow(["ArmB_integrates_hours_to_days", 0.20, "no described mechanism"])
        w.writerow(["ArmB_target_beats_ArmA_under_turnover", 0.75, "model result, see grid"])
        w.writerow(["ANDgate_necessary", 0.90, "GTEx: silence alone flags many normal tissues"])
        w.writerow(["ANDgate_sufficient", 0.25, "bulk resolution; optimistic by construction"])

    with open(out("entities.txt"), "w") as fh:
        fh.write(". ".join(PRESENTATION + NKG2D_LIGANDS + DNAM1_LIGANDS + PROLIF +
                           ["HLA-E", "NKG2A", "NKG2D", "NKG2C", "KIR", "DNAM-1", "TIGIT",
                            "natural killer cell", "Ewing sarcoma", "CIC-rearranged sarcoma"]) + ".\n")
    print("\nWrote: k3_tissue_scores.csv, k3_quadrant_sweep.csv, arm_discrimination_grid.csv,")
    print("       confidence_per_arm.csv, entities.txt")
    print("\nResearch simulation — NOT a diagnosis, NOT medical advice.")


if __name__ == "__main__":
    main()
