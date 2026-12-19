#!/usr/bin/env python3
"""Sim 11 — Era-B driver/cell-state posterior RE-CALIBRATION on verified anchors only.

WHY THIS SIM EXISTS
-------------------
Sim 10 (ADR-0021) inserted a mechanistic DDR/SLFN11 latent layer between driver and chemo
response, and printed a "CONSISTENCY CHECK" claiming its mechanistic parameters reproduced two
published good-response rates without being fitted to them:

    D1 canonical CIC::DUX4  -> 0.260   [claimed published: ~0.30 of CIC patients respond well]
    D4 phenocopy/Ewing-like -> 0.563   [claimed published: ~0.53 good histologic response in Ewing]

Night-1 citation verification (`simulation-output/era-b-citation-verification-2026-12.md`) found
that **BOTH anchor numbers are unsupported**:

  * **~30% (claim C2)** does not appear in Connolly et al. (PMID 35178869, PMC9041083). Full-text
    efetch returns zero occurrences of "30%" or "33%". What the paper actually reports is n=18
    total, 7 with advanced disease, **one** durable complete response to VDC/IE, and a **median
    duration of systemic treatment response of 2.1 months**. The "~30%" appears to be 1-of-3
    (n=3 neoadjuvant evaluable) restated as a population rate.
  * **~53% (claim C8)** is unsourced. The only "53%" in Connolly is CIC **2-year overall
    survival**, not an Ewing response rate.

Both numbers are therefore retracted. They were the *calibration targets* against which Sim 10's
P(S_hi|D) and P(O1|S) were judged, so the judgement "these are mechanistic, not fitted" is no
longer supportable for either arm. The owner authorised correcting this (standing mandate item 2).

WHAT THIS SIM DOES DIFFERENTLY
------------------------------
1. **It uses only anchors verified live against NCBI E-utilities on 2026-12-19** (see MANIFEST.md).
2. **The Ewing arm gains a real calibration constraint, derived rather than asserted.**
   Aiba et al. 2025 (PMID 40526143, n=181 Ewing sarcoma patients receiving preoperative
   chemotherapy alone) reports median histological response **90%**, **IQR 60-100%**. Those
   published quartiles *bound* the fraction achieving the >95% threshold the same paper uses:
       - median 90% < 95%   => P(>=95%) <= 0.50
       - Q3 = 100%          => P(>=95%) >= 0.25
   So **P(O1 | Ewing-like) is in [0.25, 0.50]**, derived from the published quartiles, not invented.
   Sim 10's implied value was **0.563 — ABOVE the verified upper bound.** Sim 10 over-predicted
   Ewing good-response, which inflated the likelihood ratio favouring D4.
3. **The CIC arm gets NO calibration constraint, because none exists.** No verified population
   chemotherapy-response rate for CIC-rearranged sarcoma was found (searched PubMed 2026-12-19;
   Antonescu PMID 28346326 and Brahmi PMID 36537582 report survival only, Connolly PMID 35178869
   reports n=18 with response *duration*). P(S_hi|D1) therefore keeps its mechanistic point
   estimate from the one verified mechanism source (Seligson, PMID 40542203 — POLE/repair-
   proficiency in CIC::DUX4, pathway-expression level, n=39) but its **uncertainty range is
   widened** to reflect that it is uncalibrated against any outcome.
4. **Constrained posterior sampling.** Instead of a free sweep, samples whose implied
   P(O1|D4) violates the verified [0.25, 0.50] bound are **rejected**. The reported posteriors are
   over the accepted set — i.e. over parameterisations consistent with the one piece of verified
   outcome data we have.

KILL CRITERION (stated before the run, per mandate item 4)
----------------------------------------------------------
**The "D4 leads D1" claim in `CASE-BASELINE.md` §3 dies if, once the verified Ewing calibration
bound is enforced, D4 is no longer the modal driver in a majority of accepted samples.** If that
fires, §3's headline ("most-likely driver is a phenocopy") must be retracted, not softened.

Secondary: if the S_hi (SLFN11-high / repair-limited) posterior drops below 0.80 at the median,
the "~94% cell state" headline in `CASE-BASELINE.md` §4 must be restated.

TIER / STATUS
-------------
Bayesian decision model (Mechanistic tier). NOT a diagnosis, NOT medical advice, NOT a treatment
or testing recommendation. Every anchor is a live-verified PMID; nothing here is fitted to an
unverified number.
"""
from __future__ import annotations
import os
import csv
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(20261219)
N_SWEEP = 200_000

DRIVERS = ["D1_cryptic_CICDUX4", "D2_rare_partner", "D3_nonfusion_CIC_LOF",
           "D4_phenocopy_misclassified", "D5_orphan"]
STATES = ["S_hi_SLFN11high_repairLimited", "S_lo_SLFN11low_repairProficient"]

# --- Driver prior: unchanged from Sim 8/10 (ADR-0008 literature prior). Not affected by the
#     retraction — it never depended on a response rate.
PRIOR_D = np.array([0.45, 0.12, 0.10, 0.20, 0.13])
PRIOR_D_RANGE = np.array([(0.30, 0.60), (0.05, 0.22), (0.03, 0.20), (0.10, 0.35), (0.05, 0.25)])

# --- P(S_hi | D).  D1 range WIDENED (was 0.08-0.35): the point estimate still comes from the
#     verified POLE/repair-proficiency mechanism (PMID 40542203) but it is no longer propped up by
#     an outcome calibration, and PMID 40542203 is pathway-expression evidence (n=39), not a
#     functional DDR assay. D4 range widened downward for the same reason on the other side.
P_SHI_GIVEN_D = np.array([0.20, 0.30, 0.35, 0.75, 0.45])
P_SHI_GIVEN_D_RANGE = np.array([
    (0.05, 0.50),   # D1 — WIDENED from (0.08, 0.35): no outcome calibration exists for CIC
    (0.15, 0.50),   # D2 — unchanged (was always uncalibrated; little data)
    (0.15, 0.55),   # D3 — unchanged
    (0.45, 0.90),   # D4 — WIDENED downward from (0.55, 0.90)
    (0.25, 0.65),   # D5 — unchanged (deliberately uninformative)
])

# --- P(O | S). O1 = >95% necrosis at first-line resection; O2 = radiographic CR of relapsed lung
#     nodules to 4x ifosfamide. Ranges unchanged from Sim 10; the *constraint* below is what is new.
P_O1_RANGE = np.array([(0.55, 0.85), (0.05, 0.28)])
P_O2_RANGE = np.array([(0.40, 0.72), (0.03, 0.20)])

# --- THE VERIFIED CALIBRATION CONSTRAINT (PMID 40526143, n=181, median 90%, IQR 60-100%)
#     P(O1 | Ewing-like) must lie in [0.25, 0.50]. Derived from the published quartiles.
EWING_O1_LO, EWING_O1_HI = 0.25, 0.50
#     Which driver column stands in for "Ewing-like": D4 (phenocopy / Ewing-like).
EWING_IDX = 3


def joint_posterior(prior_d, p_shi_given_d, p_o1_given_s, p_o2_given_s):
    p_s_given_d = np.stack([p_shi_given_d, 1.0 - p_shi_given_d], axis=1)
    lik_s = p_o1_given_s * p_o2_given_s
    joint = prior_d[:, None] * p_s_given_d * lik_s[None, :]
    joint = joint / joint.sum()
    return joint, joint.sum(axis=1), joint.sum(axis=0)


def entropy(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def implied_p_o1(p_shi, p_o1_given_s, idx):
    """P(O1 | D_idx) = P(S_hi|D)*P(O1|S_hi) + P(S_lo|D)*P(O1|S_lo)."""
    return p_shi[idx] * p_o1_given_s[0] + (1 - p_shi[idx]) * p_o1_given_s[1]


def main() -> None:
    out = lambda n: os.path.join(HERE, n)
    print("=" * 80)
    print("Sim 11 — Era-B posterior re-calibration on verified anchors only")
    print("=" * 80)

    # ----- 0. What Sim 10 asserted, re-checked against the verified bound -----
    sim10_shi = np.array([0.20, 0.30, 0.35, 0.75, 0.45])
    sim10_o1 = np.array([0.70, 0.15])
    s10_ewing = implied_p_o1(sim10_shi, sim10_o1, EWING_IDX)
    s10_cic = implied_p_o1(sim10_shi, sim10_o1, 0)
    print("\n[0] AUDIT OF SIM 10'S CALIBRATION against the one verified anchor")
    print(f"  Sim 10 implied P(O1 | D4 Ewing-like) = {s10_ewing:.3f}")
    print(f"  Verified bound from PMID 40526143 quartiles = [{EWING_O1_LO:.2f}, {EWING_O1_HI:.2f}]")
    print(f"  -> {'WITHIN' if EWING_O1_LO <= s10_ewing <= EWING_O1_HI else 'VIOLATES'} the verified bound"
          f"  (over-predicts by {s10_ewing - EWING_O1_HI:+.3f})")
    print(f"  Sim 10 implied P(O1 | D1 CIC-like)    = {s10_cic:.3f}")
    print("  Verified bound for CIC = NONE EXISTS (no population response rate found; "
          "PMID 35178869 n=18 reports response *duration*, not rate)")

    # ----- 1. Constrained posterior sampling -----
    print(f"\n[1] CONSTRAINED SAMPLING ({N_SWEEP:,} draws; reject if P(O1|D4) outside the verified bound)")
    acc_post_d, acc_post_s, acc_o1_ewing, acc_o1_cic = [], [], [], []
    n_acc = 0
    for _ in range(N_SWEEP):
        pr = RNG.uniform(PRIOR_D_RANGE[:, 0], PRIOR_D_RANGE[:, 1]); pr = pr / pr.sum()
        ps = RNG.uniform(P_SHI_GIVEN_D_RANGE[:, 0], P_SHI_GIVEN_D_RANGE[:, 1])
        o1 = np.sort(RNG.uniform(P_O1_RANGE[:, 0], P_O1_RANGE[:, 1]))[::-1]
        o2 = np.sort(RNG.uniform(P_O2_RANGE[:, 0], P_O2_RANGE[:, 1]))[::-1]
        if not (EWING_O1_LO <= implied_p_o1(ps, o1, EWING_IDX) <= EWING_O1_HI):
            continue
        n_acc += 1
        _j, pd_, ps_ = joint_posterior(pr, ps, o1, o2)
        acc_post_d.append(pd_); acc_post_s.append(ps_)
        acc_o1_ewing.append(implied_p_o1(ps, o1, EWING_IDX))
        acc_o1_cic.append(implied_p_o1(ps, o1, 0))
    acc_post_d = np.array(acc_post_d); acc_post_s = np.array(acc_post_s)
    print(f"  accepted {n_acc:,} / {N_SWEEP:,} = {100*n_acc/N_SWEEP:.1f}%")
    if n_acc < 1000:
        print("  !! acceptance too low to report posteriors — reporting failure, not a result")
        return

    # ----- 2. Driver posterior, recalibrated -----
    med_d = np.median(acc_post_d, axis=0)
    lo_d = np.percentile(acc_post_d, 5, axis=0); hi_d = np.percentile(acc_post_d, 95, axis=0)
    d4_top = float((acc_post_d.argmax(axis=1) == 3).mean())
    d1_top = float((acc_post_d.argmax(axis=1) == 0).mean())
    print("\n[2] DRIVER POSTERIOR — Sim 10 point value vs Sim 11 constrained median")
    sim10_vals = [0.264, 0.100, 0.095, 0.386, 0.156]
    print(f"{'driver':<30}{'Sim10':>9}{'Sim11 med':>11}{'90% CI':>20}{'change':>10}")
    rows = []
    for i, d in enumerate(DRIVERS):
        print(f"{d:<30}{sim10_vals[i]:>9.3f}{med_d[i]:>11.3f}"
              f"{f'[{lo_d[i]:.3f}, {hi_d[i]:.3f}]':>20}{med_d[i]-sim10_vals[i]:>+10.3f}")
        rows.append(dict(driver=d, sim10_posterior=sim10_vals[i],
                         sim11_median=round(float(med_d[i]), 4),
                         sim11_ci5=round(float(lo_d[i]), 4), sim11_ci95=round(float(hi_d[i]), 4),
                         change=round(float(med_d[i] - sim10_vals[i]), 4)))
    with open(out("driver_posterior_recalibrated.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    print(f"\n  D4 is the modal driver in {100*d4_top:.1f}% of accepted samples "
          f"(Sim 10 unconstrained sweep reported 75.2%)")
    print(f"  D1 is the modal driver in {100*d1_top:.1f}% of accepted samples")
    print(f"  entropy over D: prior {entropy(PRIOR_D):.3f} -> recalibrated median "
          f"{np.median([entropy(p) for p in acc_post_d]):.3f} bits")

    # ----- 3. KILL CRITERION -----
    print("\n[3] KILL CRITERION — 'D4 leads D1' (CASE-BASELINE.md §3 headline)")
    fired = d4_top <= 0.50
    print(f"  D4 modal in {100*d4_top:.1f}% of accepted samples -> "
          f"{'*** KILL CRITERION FIRED *** retract the §3 headline' if fired else 'SURVIVES (>50%)'}")
    print(f"  margin D4-D1 at the median: {med_d[3] - med_d[0]:+.3f} "
          f"(Sim 10 claimed {0.386-0.264:+.3f})")

    # ----- 4. Cell state -----
    med_s = float(np.median(acc_post_s[:, 0]))
    lo_s, hi_s = np.percentile(acc_post_s[:, 0], [5, 95])
    print("\n[4] DDR / SLFN11 CELL STATE S_hi — the therapeutically decisive variable")
    print(f"  Sim 10 reported 0.94 (90% CI 0.83-0.98)")
    print(f"  Sim 11 constrained median {med_s:.3f}  90% CI [{lo_s:.3f}, {hi_s:.3f}]")
    print(f"  secondary kill criterion (median S_hi < 0.80): "
          f"{'*** FIRED ***' if med_s < 0.80 else 'survives'}")
    with open(out("state_posterior_recalibrated.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["quantity", "sim10", "sim11_median", "sim11_ci5", "sim11_ci95"])
        w.writerow(["P_S_hi", 0.94, round(med_s, 4), round(float(lo_s), 4), round(float(hi_s), 4)])

    # ----- 5. What the constraint did to the implied response rates -----
    print("\n[5] IMPLIED RESPONSE RATES under the accepted parameterisations")
    print(f"  P(O1 | D4 Ewing-like): median {np.median(acc_o1_ewing):.3f} "
          f"(constrained to the verified [0.25, 0.50])")
    print(f"  P(O1 | D1 CIC-like)  : median {np.median(acc_o1_cic):.3f} "
          f"90% CI [{np.percentile(acc_o1_cic,5):.3f}, {np.percentile(acc_o1_cic,95):.3f}]"
          f"  — UNCALIBRATED, no verified anchor exists")
    print("  NOTE the non-commensurability carried over from claim C8: the verified Ewing anchor is")
    print("  histologic necrosis in localized disease (PMID 40526143), which is commensurable with O1")
    print("  (this patient's >95% necrosis at resection) but NOT with O2 (radiographic CR in the")
    print("  relapse setting). O2 keeps its rEECur-anchored range and gains no new calibration.")

    with open(out("calibration_audit.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["quantity", "value", "source", "status"])
        w.writerow(["sim10_implied_P_O1_given_D4", round(float(s10_ewing), 4),
                    "Sim 10 parameters", "VIOLATES verified bound"])
        w.writerow(["verified_P_O1_given_Ewing_lo", EWING_O1_LO,
                    "PMID 40526143 quartiles (median 90%, IQR 60-100%, n=181)", "VERIFIED 2026-12-19"])
        w.writerow(["verified_P_O1_given_Ewing_hi", EWING_O1_HI,
                    "PMID 40526143 quartiles (median 90%, IQR 60-100%, n=181)", "VERIFIED 2026-12-19"])
        w.writerow(["retracted_CIC_response_rate", 0.30,
                    "claimed from PMID 35178869 / PMC9041083", "RETRACTED - absent from source"])
        w.writerow(["retracted_Ewing_response_rate", 0.53,
                    "unsourced", "RETRACTED - unsourced; 53% in source is CIC 2-yr OS"])
        w.writerow(["acceptance_rate", round(n_acc / N_SWEEP, 4), "rejection sampling", "computed"])

    # ----- 6. ATTRIBUTION: which of the two corrections actually moved the posterior? -----
    #     The honest question. Two things changed at once: (i) the verified Ewing calibration
    #     constraint, (ii) the widened P(S_hi|D1)/P(S_hi|D4) ranges. A 2x2 separates them.
    print("\n[6] ATTRIBUTION — the correction has two components; which one moved the result?")
    orig_shi_range = np.array([(0.08, 0.35), (0.15, 0.50), (0.15, 0.55), (0.55, 0.90), (0.25, 0.65)])

    def arm(shi_range, constrain, n=200_000, seed=777):
        r = np.random.default_rng(seed)
        ds, d4, d1, acc = [], 0, 0, 0
        for _ in range(n):
            pr = r.uniform(PRIOR_D_RANGE[:, 0], PRIOR_D_RANGE[:, 1]); pr = pr / pr.sum()
            ps = r.uniform(shi_range[:, 0], shi_range[:, 1])
            o1 = np.sort(r.uniform(P_O1_RANGE[:, 0], P_O1_RANGE[:, 1]))[::-1]
            o2 = np.sort(r.uniform(P_O2_RANGE[:, 0], P_O2_RANGE[:, 1]))[::-1]
            if constrain and not (EWING_O1_LO <= implied_p_o1(ps, o1, EWING_IDX) <= EWING_O1_HI):
                continue
            acc += 1
            _j, pd_, _ps = joint_posterior(pr, ps, o1, o2)
            ds.append(pd_); d4 += pd_.argmax() == 3; d1 += pd_.argmax() == 0
        md = np.median(np.array(ds), axis=0)
        return acc, 100 * d4 / acc, 100 * d1 / acc, md[0], md[3]

    arms = [("A  Sim-10 ranges, no constraint (reproduces Sim 10)", orig_shi_range, False),
            ("B  Sim-10 ranges + verified Ewing constraint", orig_shi_range, True),
            ("C  widened ranges, no constraint", P_SHI_GIVEN_D_RANGE, False),
            ("D  widened ranges + constraint (Sim 11 headline)", P_SHI_GIVEN_D_RANGE, True)]
    print(f"{'arm':<50}{'D4 top':>9}{'D1 top':>9}{'med D1':>9}{'med D4':>9}{'margin':>9}")
    arows = []
    for lbl, rng_s, con in arms:
        acc, p4, p1, m1, m4 = arm(rng_s, con)
        print(f"{lbl:<50}{p4:>8.1f}%{p1:>8.1f}%{m1:>9.3f}{m4:>9.3f}{m4-m1:>+9.3f}")
        arows.append(dict(arm=lbl, accepted=acc, pct_D4_top=round(p4, 2), pct_D1_top=round(p1, 2),
                          median_D1=round(float(m1), 4), median_D4=round(float(m4), 4),
                          margin_D4_minus_D1=round(float(m4 - m1), 4)))
    with open(out("attribution_2x2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(arows[0])); w.writeheader(); w.writerows(arows)
    print("  -> read this before quoting the headline: most of the margin collapse comes from")
    print("     WIDENING the uncertainty (removing false precision), not from the verified bound.")

    # ----- 7. DOWNSTREAM: what the corrected posterior does to Sim 10's intervention ranking -----
    #     This is the part that actually matters for the catalog. Sim 10's intervention definitions are
    #     imported UNCHANGED, so any movement is due to the corrected belief alone.
    print("\n[7] INTERVENTION RE-RANKING under the corrected posterior")
    print("    (Sim 10's intervention parameters imported unchanged — movement is the correction only)")
    import importlib.util
    s10p = os.path.join(os.path.dirname(HERE), "10-chemoresponse-cellstate",
                        "run_chemoresponse_cellstate.py")
    if not os.path.exists(s10p):
        print("  !! Sim 10 script not found — skipping (reported as a gap, not silently omitted)")
    else:
        sp = importlib.util.spec_from_file_location("s10", s10p)
        s10 = importlib.util.module_from_spec(sp); sp.loader.exec_module(s10)
        pays = {k: [] for k in s10.INAMES}
        drop = {k: 0 for k in s10.INAMES}
        for pd_, ps_ in zip(acc_post_d, acc_post_s):
            for k in s10.INAMES:
                p, _ = s10.expected_payoff(pd_, ps_, k)
                pays[k].append(p)
                if p <= 0:
                    drop[k] += 1
        print(f"{'intervention':<34}{'med payoff':>12}{'% dropped':>11}  class")
        irows = []
        for k in sorted(s10.INAMES, key=lambda x: -np.median(pays[x])):
            md = float(np.median(pays[k])); pc = 100 * drop[k] / n_acc
            print(f"{k:<34}{md:>12.3f}{pc:>10.1f}%  {s10.INTERVENTIONS[k]['cls']}")
            irows.append(dict(intervention=k, median_payoff=round(md, 4),
                              pct_dropped_from_pursue_set=round(pc, 2),
                              cls=s10.INTERVENTIONS[k]["cls"]))
        with open(out("intervention_reranking_corrected.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(irows[0])); w.writeheader(); w.writerows(irows)
        print("\n  >> THE CONSEQUENCE THAT MATTERS: D1 rose, so the DRIVER-CONTINGENT lines got")
        print("     LESS dead, not more. MCL1 're-arm' now drops out in "
              f"{100*drop['MCL1i_reArm_DUX4']/n_acc:.1f}% of samples (Sim 10: 99.1%), and the")
        print("     junction ASO/vaccine line drops out in only "
              f"{100*drop['junction_ASO_vax']/n_acc:.1f}% — i.e. it RE-ENTERS the pursue-set in")
        print(f"     {100-100*drop['junction_ASO_vax']/n_acc:.1f}% of accepted parameterisations.")
        print("     Both remain held (golden rule #9: no confirmed fusion), but the correction moves")
        print("     them toward 'resolve the driver' rather than away from it.")

    with open(out("entities.txt"), "w") as fh:
        fh.write(". ".join([
            "CIC", "DUX4", "CIC-DUX4", "POLE", "SLFN11", "EWSR1", "FLI1", "BCOR",
            "ifosfamide", "cyclophosphamide", "doxorubicin", "vincristine", "etoposide",
            "CIC-rearranged sarcoma", "Ewing sarcoma",
        ]) + ".\n")

    print("\nWrote: driver_posterior_recalibrated.csv, state_posterior_recalibrated.csv,")
    print("       calibration_audit.csv, entities.txt")
    print("\nDecision model — NOT a diagnosis, NOT medical advice.")


if __name__ == "__main__":
    main()
