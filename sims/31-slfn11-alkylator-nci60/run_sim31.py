#!/usr/bin/env python
"""
Sim 31 — FH-V.1 at last: does *SLFN11* predict sensitivity to the ALKYLATORS, in the one
public resource that actually screens the regimen's own alkylator?

Night 10 · 2026-12-25 · research simulation only.
NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.

WHY THIS RUN EXISTS
-------------------
`L-V4-FHV1` has been STALLED for SEVEN consecutive nights.  Night 1 found that **every** cited
SLFN11->sensitivity result in this repo's evidence spine is on the TOP1/PARP/platinum axis and
**never on alkylators**, which is the class this phenotype's clinical course actually responded
to, and logged it as FH-V.1.  Night 4 (Sim 14 part D) tried GDSC and returned NOT TESTABLE:
97-100% of lines never reach IC50 for any alkylator screened, two of the three are hepatic
prodrugs, and **ifosfamide is absent from GDSC entirely**.  Night 9 (Sim 28 K-28-F1) enumerated
GDSC completely for the class: 10 alkylating/crosslinking agents, 6 inadequate, 2 adequate and
round-cell-selective (mitomycin-C, cisplatin), ifosfamide still absent.  Its conclusion, and the
night-9 handoff's priority 4, is **"leave GDSC"**: try CTRP, NCI-60, or published PDX
pharmacology.

CTRP: the CTD2 Data Portal path `ctd2-data.nci.nih.gov/Public/Broad/...` now serves a
JavaScript single-page app rather than a directory listing (checked 2026-12-25) — recorded as a
named block, not as an absence.

**NCI-60 / CellMiner is open, and it screens ifosfamide (NSC 109724), melphalan (8806),
carmustine (409962) and bendamustine (138783) — the three agents the register names as the
PRISM-blocked targets, plus the regimen's own alkylator.**  This is the first dataset in this
lane's record that contains ifosfamide at all.

READ THE TWO HARD BOUNDS BEFORE READING ANY RESULT
-------------------------------------------------
B1  **NCI-60 CONTAINS NO ROUND-CELL SARCOMA LINE.**  It is 60 lines across 9 lineages, none of
    them Ewing, CIC-rearranged or any sarcoma.  This run therefore CANNOT test lineage
    selectivity and does not try to.  What it tests is FH-V.1 **as stated** — a gene-drug
    association: does *SLFN11* predict alkylator sensitivity at all?  On the Directness ladder
    that is **P3/P4**, and it stays there however the numbers come out.
B2  **SOURCE CORRELATION, disclosed before the run (night 1's finding, K-31-D1 below).**  The
    whole SLFN11 spine in this repo descends from one laboratory (Pommier) and one comparator
    disease (SCLC).  **CellMiner and NCI-60 are that laboratory's own resource.**  So this night
    is independent of the prior nights on DATA and METHOD and is **NOT independent on SOURCE**
    from the literature it is testing.  That is stated here, not discovered later.

DATA
----
CellMiner v2.16, released 2026-10-28, downloaded 2026-12-25:
  - `DTP_NCI60_ZSCORE.xlsx`  26,572 compounds x 60 lines, activity z scores (higher z = MORE
    sensitive), with CellMiner's own **`Mechanism of action`** annotation and **`Clinical
    status`** field.  The MOA field is what defines the drug classes here — the classes are
    **not** hand-picked by me, which is the one thing that would make a positive result
    worthless.
  - `RNA__RNA_seq_composite_expression.xls`  log2(FPKM+1) per gene per line.

KILL CRITERIA — PRE-REGISTERED, FIXED BEFORE FIRST EXECUTION
------------------------------------------------------------
K-31-A0  POSITIVE-CONTROL / ASSAY ADEQUACY, EVALUATED FIRST, GATES EVERYTHING.
         The established *SLFN11* association must reproduce in THIS dataset before any
         alkylator number is read.  PASS requires the **TOP1** class (CellMiner MOA == 'TOP1')
         to show a median Spearman rho with *SLFN11* of **> +0.30** across its FDA-approved and
         clinical-trial members, AND to exceed the negative-control class band.  If TOP1 does
         not reproduce, this harness cannot detect a true SLFN11 association and every
         downstream verdict is "method uninformative", not a result.
         Negative-control classes, fixed in advance: **TUBB** (tubulin) and **HDAC** — neither
         has a mechanistic route through SLFN11's replication-stress function.

K-31-A1  PRODRUG GUARD, EVALUATED BEFORE THE ALKYLATOR VERDICT.  **Cyclophosphamide (NSC 26271)
         and ifosfamide (NSC 109724) both require hepatic CYP activation and cannot act in a
         plate.**  Night 4 used cyclophosphamide as exactly this control in GDSC.  If either
         returns a *SLFN11* correlation of the same magnitude as the directly-acting alkylators,
         the analysis is detecting something other than alkylation, and BOTH prodrugs are
         reported as **uninterpretable** regardless of their numbers.
         ** Note the consequence for the stall: ifosfamide being PRESENT in NCI-60 does not by
         itself lift the stall for ifosfamide.  It lets the question be asked.  The answer may
         still be that a plate cannot see it — which is a different and far better-evidenced
         stall than "the drug is absent from every screen."**

K-31-B1  THE FH-V.1 KILL.  FH-V.1 is KILLED if, across the **directly-acting** alkylating agents
         (CellMiner MOA contains 'AlkAg', FDA-approved, prodrugs and platinums excluded),
         *SLFN11* shows no association with sensitivity: fewer than half the agents carry a
         positive rho, AND the class median rho is inside the negative-control band.
         Consequence if it fires: the §4 SLFN11 spine does **not** extend to the class this
         phenotype's clinical course responded to, and the catalog must say so in those words.

K-31-B2  THE DISCRIMINATION TEST — the sharper question, and the one FH-V.1 is really about.
         Even a nominally positive alkylator association is not a transfer if it is far weaker
         than the classes SLFN11 is established for.  Rank the class-median rho for AlkAg vs
         TOP1 vs TOP2 vs the negative controls.  FH-V.1's practical content FAILS if AlkAg sits
         at or below the negative-control band while TOP1 is high, **even if individual agents
         reach nominal significance.**

K-31-C1  PLATINUM SEPARATION.  CellMiner annotates cisplatin as 'A7|AlkAg'.  Platinum is
         ALREADY part of the established SLFN11 literature, so leaving it inside the "alkylator"
         class would import the known result and manufacture a positive.  Platinums are
         **excluded from the AlkAg class and reported separately.**  KILL the AlkAg reading as
         circular if the class verdict flips when platinums are put back in.

K-31-D1  SOURCE-CORRELATION DISCLOSURE — not a kill, a MANDATORY annotation (bound B2 above).
         Recorded in the verdict JSON so it travels with any quotation of this result.

SECONDARY, PRE-REGISTERED AS SECONDARY (reported either way, no kill)
--------------------------------------------------------------------
S1  Where the rest of the VDC/IE regimen sits: doxorubicin and etoposide (TOP2), vincristine
    (TUBB).  Reported as literature-adjacent context about the REGIMEN as a published protocol,
    never as anything about any individual's treatment (`SCOPE.md`).
S2  The *SLFN11* expression distribution across the 60 lines, so the correlation's dynamic range
    is visible rather than assumed.

WHAT THIS CANNOT SHOW
---------------------
No sarcoma line of any kind.  No round-cell line.  Correlation across 60 lines is not causation
and 60 lines is a small n for a rho.  Activity z scores summarise -log10(GI50) across screens,
not a single clean dose-response.  No protein, no DNA-damage readout, no in-vivo data.  And the
source correlation in B2 is structural and cannot be removed by any analysis performed here.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "data" / "output"

ACT = OUT / "DTP_NCI60_ZSCORE.xlsx"
EXPR = OUT / "RNA__RNA_seq_composite_expression.xls"

PRODRUGS = {26271: "Cyclophosphamide", 109724: "Ifosfamide"}
PLATINUMS = {"cisplatin", "carboplatin", "oxaliplatin", "nedaplatin", "satraplatin",
             "picoplatin", "tetraplatin", "iproplatin", "spiroplatin"}
NEG_CONTROL_MOA = ["TUBB", "HDAC"]
REGIMEN_CONTEXT = {141540: "Etoposide", 123127: "Doxorubicin hydrochloride",
                   67574: "Vincristine sulfate"}

verdict: dict = {"sim": 31, "night": 10, "date": "2026-12-25", "criteria": {},
                 "hard_bounds": {
                     "B1_no_round_cell_line": ("NCI-60 contains no Ewing, CIC-rearranged or "
                                               "any sarcoma line; lineage selectivity is NOT "
                                               "testable here and was not attempted. P3/P4 on "
                                               "the Directness ladder."),
                     "B2_source_correlation": ("CellMiner/NCI-60 is the Pommier laboratory's "
                                               "own resource and the whole SLFN11 spine in "
                                               "this repo descends from that laboratory. "
                                               "Independent on data and method; NOT "
                                               "independent on source.")}}


def log(m: str = "") -> None:
    print(m, flush=True)


def need(p: pathlib.Path) -> pathlib.Path:
    if not p.exists():
        sys.exit(f"FATAL: required input missing (download/unzip failed?): {p}")
    return p


def main() -> int:
    log("=" * 78)
    log("Sim 31 — FH-V.1: does SLFN11 predict ALKYLATOR sensitivity? (NCI-60/CellMiner)")
    log("=" * 78)
    log("HARD BOUND B1: NCI-60 has NO round-cell sarcoma line. Lineage selectivity is")
    log("               NOT testable here and is not attempted. This is a gene-drug test.")
    log("HARD BOUND B2: CellMiner is the laboratory the SLFN11 spine descends from.")
    log("               Independent on data and method; NOT independent on source.")
    log("K-31-A0 (positive control) is evaluated FIRST and gates everything.\n")

    act = pd.read_excel(need(ACT), sheet_name="all", header=8)
    act.columns = [str(c).strip() for c in act.columns]
    meta_cols = list(act.columns[:6])
    line_cols = list(act.columns[6:])
    log(f"[0] activity: {len(act)} compounds x {len(line_cols)} lines "
        f"(CellMiner v2.16, 2026-10-28)")
    log(f"    metadata columns: {meta_cols}")

    ex = pd.read_excel(need(EXPR), sheet_name="Results", header=10)
    ex.columns = [str(c).strip() for c in ex.columns]
    gene_col = ex.columns[0]
    ex_lines = [c for c in ex.columns[6:]]
    log(f"[0] expression: {len(ex)} genes x {len(ex_lines)} lines, log2(FPKM+1)")

    common = [c for c in line_cols if c in ex_lines]
    log(f"[0] lines common to both tables: {len(common)}")
    if len(common) < 50:
        sys.exit(f"FATAL: only {len(common)} lines align; refusing to proceed")

    srow = ex[ex[gene_col].astype(str).str.strip() == "SLFN11"]
    if srow.empty:
        sys.exit("FATAL: SLFN11 absent from the expression table")
    slfn = pd.to_numeric(srow.iloc[0][common], errors="coerce").astype(float)
    log(f"\n[S2] SLFN11 log2(FPKM+1) across {len(common)} lines: "
        f"min {slfn.min():.3f}  q1 {slfn.quantile(.25):.3f}  median "
        f"{slfn.median():.3f}  q3 {slfn.quantile(.75):.3f}  max {slfn.max():.3f}")
    log(f"     lines at/near zero (<0.5): {int((slfn < 0.5).sum())}/{len(common)}  "
        f"— real dynamic range, which the correlation depends on")
    verdict["slfn11_distribution"] = {
        "n_lines": int(len(common)), "min": round(float(slfn.min()), 3),
        "median": round(float(slfn.median()), 3), "max": round(float(slfn.max()), 3),
        "n_below_0.5": int((slfn < 0.5).sum())}

    # ------------------------------------------------------------------
    def rho_for(row) -> tuple[float, float, int]:
        v = pd.to_numeric(row[common], errors="coerce").astype(float)
        mask = v.notna() & slfn.notna()
        if mask.sum() < 30:
            return float("nan"), float("nan"), int(mask.sum())
        r, p = stats.spearmanr(slfn[mask], v[mask])
        return float(r), float(p), int(mask.sum())

    moa = act["Mechanism of action c"].astype(str)
    status = act["Clinical status g"].astype(str)
    nsc = pd.to_numeric(act["NSC # b"], errors="coerce")
    names = act["Drug name"].astype(str)

    def class_rows(mask, label):
        rows = []
        for _, r in act[mask].iterrows():
            rr, pp, n = rho_for(r)
            if rr != rr:
                continue
            rows.append({"nsc": (int(r["NSC # b"]) if pd.notna(r["NSC # b"]) else None),
                         "drug": str(r["Drug name"]),
                         "moa": str(r["Mechanism of action c"]),
                         "status": str(r["Clinical status g"]),
                         "rho": round(rr, 4), "p": float(f"{pp:.3g}"), "n_lines": n})
        rows.sort(key=lambda x: -x["rho"])
        med = float(np.median([x["rho"] for x in rows])) if rows else float("nan")
        log(f"\n  --- {label}: {len(rows)} compounds with usable data, "
            f"median rho = {med:+.4f}")
        for x in rows[:12]:
            log(f"      {x['drug'][:40]:40s} rho {x['rho']:+.4f}  p={x['p']:<10} "
                f"n={x['n_lines']}  [{x['status']}]")
        if len(rows) > 12:
            log(f"      ... and {len(rows)-12} more (full list in the verdict JSON)")
        return rows, med

    # ======================================================================
    log("\n" + "=" * 78)
    log("K-31-A0 — POSITIVE CONTROL: does the established SLFN11 association reproduce?")
    log("=" * 78)
    clinical = status.isin(["FDA approved", "Clinical trial"])
    top1_rows, top1_med = class_rows((moa == "TOP1") & clinical, "TOP1 (positive control)")
    top2_rows, top2_med = class_rows((moa == "TOP2") & clinical, "TOP2 (context)")
    neg_rows, neg_meds = {}, {}
    for m in NEG_CONTROL_MOA:
        r, md = class_rows(moa.str.startswith(m) & clinical, f"{m} (negative control)")
        neg_rows[m], neg_meds[m] = r, md
    neg_band = (min(neg_meds.values()), max(neg_meds.values()))
    a0 = bool(top1_med > 0.30 and top1_med > neg_band[1])
    log(f"\n  TOP1 median rho {top1_med:+.4f} · negative-control band "
        f"[{neg_band[0]:+.4f}, {neg_band[1]:+.4f}]")
    log(f"  >>> K-31-A0: {'PASSES' if a0 else 'FAILS'}")
    verdict["criteria"]["K-31-A0"] = {
        "statement": ("TOP1 class median Spearman rho with SLFN11 > +0.30 and above the "
                      "TUBB/HDAC negative-control band"),
        "top1_median_rho": round(top1_med, 4), "n_top1": len(top1_rows),
        "top2_median_rho": round(top2_med, 4),
        "negative_control_medians": {k: round(v, 4) for k, v in neg_meds.items()},
        "top1_rows": top1_rows, "negative_control_rows": neg_rows,
        "outcome": "PASSES" if a0 else "FAILS"}
    if not a0:
        log("\n  -> The harness cannot detect a known SLFN11 association. Everything")
        log("     downstream is METHOD UNINFORMATIVE, not a result. Stopping per branch order.")
        for k in ("K-31-A1", "K-31-B1", "K-31-B2", "K-31-C1"):
            verdict["criteria"][k] = {"outcome": "NOT TESTABLE (K-31-A0 failed)"}
        with open(HERE / "sim31_verdict.json", "w") as f:
            json.dump(verdict, f, indent=2)
        return 1

    # ======================================================================
    log("\n" + "=" * 78)
    log("K-31-A1 — PRODRUG GUARD (evaluated BEFORE the alkylator verdict)")
    log("=" * 78)
    pro_rows = []
    for n, nm in PRODRUGS.items():
        sel = act[nsc == n]
        for _, r in sel.iterrows():
            rr, pp, nn = rho_for(r)
            pro_rows.append({"nsc": n, "drug": nm, "rho": None if rr != rr else round(rr, 4),
                             "p": None if pp != pp else float(f"{pp:.3g}"),
                             "n_lines": nn})
            log(f"  NSC {n:<8} {nm:<20} rho "
                f"{'n/a' if rr != rr else f'{rr:+.4f}'}  "
                f"p={'n/a' if pp != pp else f'{pp:.3g}'}  n={nn}")
    verdict["criteria"]["K-31-A1"] = {
        "statement": ("cyclophosphamide and ifosfamide are hepatic prodrugs inert in a plate; "
                      "a correlation of the same magnitude as directly-acting alkylators "
                      "means the analysis is detecting something other than alkylation"),
        "rows": pro_rows}

    # ======================================================================
    log("\n" + "=" * 78)
    log("K-31-B1 / B2 / C1 — the alkylator verdict")
    log("=" * 78)
    is_alk = moa.str.contains("AlkAg", na=False)
    is_plat = names.str.lower().apply(lambda s: any(p in s for p in PLATINUMS))
    is_prodrug = nsc.isin(list(PRODRUGS))
    direct = is_alk & clinical & ~is_plat & ~is_prodrug
    alk_rows, alk_med = class_rows(direct, "AlkAg, DIRECTLY-ACTING "
                                           "(platinums and prodrugs excluded)")
    plat_rows, plat_med = class_rows(is_alk & clinical & is_plat,
                                     "platinums (reported separately, K-31-C1)")
    alk_all_rows, alk_all_med = class_rows(is_alk & clinical,
                                           "AlkAg with platinums and prodrugs PUT BACK "
                                           "(circularity check)")

    pos = [x for x in alk_rows if x["rho"] > 0]
    frac_pos = len(pos) / len(alk_rows) if alk_rows else float("nan")
    in_band = bool(neg_band[0] <= alk_med <= neg_band[1])
    b1 = bool(frac_pos < 0.5 and in_band)
    log(f"\n  directly-acting alkylators: {len(alk_rows)} compounds, "
        f"{len(pos)} with positive rho ({frac_pos:.0%}), class median "
        f"{alk_med:+.4f}")
    log(f"  negative-control band [{neg_band[0]:+.4f}, {neg_band[1]:+.4f}] — class median "
        f"{'INSIDE' if in_band else 'OUTSIDE'} it")
    log(f"\n  >>> K-31-B1 (FH-V.1 kill — no alkylator association at all): "
        f"{'FIRES' if b1 else 'does NOT fire'}")

    b2 = bool(alk_med <= neg_band[1] and top1_med > 0.30)
    log(f"  >>> K-31-B2 (discrimination — AlkAg at/below the negative band while TOP1 is "
        f"high, i.e. the TRANSFER fails): {'FIRES' if b2 else 'does NOT fire'}")
    log(f"      class medians  TOP1 {top1_med:+.4f} · TOP2 {top2_med:+.4f} · "
        f"AlkAg-direct {alk_med:+.4f} · platinum {plat_med:+.4f} · "
        + " · ".join(f"{k} {v:+.4f}" for k, v in neg_meds.items()))

    c1 = bool((alk_all_med > neg_band[1]) != (alk_med > neg_band[1]))
    log(f"  >>> K-31-C1 (the AlkAg verdict is circular — it flips when platinums/prodrugs "
        f"are put back): {'FIRES' if c1 else 'does NOT fire'}")
    log(f"      AlkAg-direct median {alk_med:+.4f} vs AlkAg-with-platinum-and-prodrug "
        f"{alk_all_med:+.4f}")

    verdict["criteria"]["K-31-B1"] = {
        "statement": ("fewer than half the directly-acting alkylators carry a positive rho "
                      "AND the class median is inside the negative-control band"),
        "n_compounds": len(alk_rows), "n_positive_rho": len(pos),
        "fraction_positive": round(frac_pos, 4) if frac_pos == frac_pos else None,
        "class_median_rho": round(alk_med, 4),
        "negative_control_band": [round(neg_band[0], 4), round(neg_band[1], 4)],
        "rows": alk_rows, "outcome": "FIRES" if b1 else "does not fire"}
    verdict["criteria"]["K-31-B2"] = {
        "statement": ("AlkAg class median at or below the negative-control band while TOP1 "
                      "is above +0.30 — the TRANSFER fails even if individual agents are "
                      "nominally significant"),
        "class_medians": {"TOP1": round(top1_med, 4), "TOP2": round(top2_med, 4),
                          "AlkAg_direct": round(alk_med, 4),
                          "platinum": round(plat_med, 4),
                          **{k: round(v, 4) for k, v in neg_meds.items()}},
        "outcome": "FIRES" if b2 else "does not fire"}
    verdict["criteria"]["K-31-C1"] = {
        "statement": "the AlkAg verdict flips when platinums and prodrugs are put back",
        "alkag_direct_median": round(alk_med, 4),
        "alkag_all_median": round(alk_all_med, 4),
        "platinum_rows": plat_rows,
        "outcome": "FIRES" if c1 else "does not fire"}
    verdict["criteria"]["K-31-D1"] = {
        "statement": ("MANDATORY ANNOTATION, not a kill: source correlation with the "
                      "literature being tested"),
        "detail": verdict["hard_bounds"]["B2_source_correlation"]}

    # ======================================================================
    log("\n" + "=" * 78)
    log("S1 — where the rest of the published VDC/IE protocol's agents sit")
    log("     (literature context about a published protocol; NOT about any individual)")
    log("=" * 78)
    reg_rows = []
    for n, nm in REGIMEN_CONTEXT.items():
        for _, r in act[nsc == n].iterrows():
            rr, pp, nn = rho_for(r)
            reg_rows.append({"nsc": n, "drug": nm,
                             "moa": str(r["Mechanism of action c"]),
                             "rho": None if rr != rr else round(rr, 4),
                             "p": None if pp != pp else float(f"{pp:.3g}"),
                             "n_lines": nn})
            log(f"  NSC {n:<8} {nm:<28} [{r['Mechanism of action c']}] rho "
                f"{'n/a' if rr != rr else f'{rr:+.4f}'}  "
                f"p={'n/a' if pp != pp else f'{pp:.3g}'}")
    verdict["secondary"] = {"S1_regimen_context": reg_rows}

    rows_out = []
    for lbl, rr in [("TOP1", top1_rows), ("TOP2", top2_rows),
                    ("AlkAg_direct", alk_rows), ("platinum", plat_rows)] + \
                   [(f"neg_{k}", v) for k, v in neg_rows.items()]:
        for x in rr:
            rows_out.append({"class": lbl, **x})
    pd.DataFrame(rows_out).to_csv(HERE / "slfn11_rho_by_class.csv", index=False)

    with open(HERE / "sim31_verdict.json", "w") as f:
        json.dump(verdict, f, indent=2)
    log("\nWrote sim31_verdict.json and slfn11_rho_by_class.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
