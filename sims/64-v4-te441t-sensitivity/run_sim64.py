#!/usr/bin/env python
"""
Sim 64 -- V4's with-and-without-`TE441T` sensitivity pass, on the two committed per-gene CSVs.

NIGHT 23 (2027-01-02).  Run by the ORCHESTRATOR in the main thread, because V4 is not a lane
tonight and this is night 22 SS9 priority 1 -- "the cheapest open item in the repository".
V4's last pass was night 21 and it reaches the three-night bound on night 24.

THE QUESTION
------------
Do V4's published DepMap CIC-branch LINE figures depend on DepMap's contested `CIC_DUX4` label
for `TE441T` / `ACH-000772` -- which Cellosaurus (NCIt C3359) and Cell Model Passports both call
Rhabdomyosarcoma -- and which is the branch's ENTIRE SECOND PATIENT (ADR-0033:
`ACH-000772` = `PT-nDp3Xt`; `ACH-002795` and `ACH-002796` are BOTH `PT-5JIQX7`)?

V3 ran the equivalent pass for its own inventory on night 22 (Sim 58: 82/82 medians reproduced
exactly; `K-58-B1` fired on 1 of 91 genes, `DHRS3`).  V4's equivalent was explicitly left open,
and night 22 recorded WHY it is cheap: `sim43_per_gene.csv` carries a literal `cic_values`
column and `sim46_per_gene.csv` a `line_cic_values` column, both committed.  It is ARITHMETIC
ON A CSV, not a simulation of anything new.

WHAT THIS IS NOT
----------------
  * It is NOT a test of which label is right.  Label-error confidence stays 0.35 and nothing
    here moves it.  Per ADR-0032 the conflict is UNRESOLVED: this script does not write that
    `TE441T` is a CIC-DUX4 line and does not write that it is not.
  * It is NOT a biological claim in any vector (golden rule 8).  It is PROVENANCE.
  * It does NOT drop the line.  A leave-one-out is a sensitivity estimate, not a cohort change.
  * It touches ONLY the LINE arms.  V4's PRIMARY-TUMOUR TISSUE figures (`sim46` arm A, 14
    CIC-DUX4 vs 7 comparator in GSE60740, and Sim 44) contain no cell line at all and are
    therefore LABEL-INDEPENDENT BY CONSTRUCTION.  That is a structural fact and is reported as
    one -- NOT as reassurance.

ADR-0030 -- THE FREE CHOICES, DECLARED HERE BEFORE THE RUN
----------------------------------------------------------
  * Estimator: the published statistic is `median` over the CIC line values, and the contrast is
    `cic_median - ewing_median` in log2(TPM+1) units as DepMap 24Q4 ships them.  NO pseudocount
    is applied or needed -- DepMap's `OmicsExpressionProteinCodingGenesTPMLogp1` is ALREADY
    log2(TPM+1), so this script performs NO log transform and NO ratio.  Differences are
    differences of log2 values, i.e. log2 fold changes, and are written `d(log2TPM+1)`.
  * Leave-one-out variant: for each of the three lines L, `med_without_L` = median of the other
    TWO values.  With n = 2 the median is the MEAN of the two, which is a DIFFERENT ESTIMATOR
    from a 3-median.  That is the confounder clause below and it is why all three LOO variants
    are computed and not just the `TE441T` one.
  * Expressed bar: `EXPRESSED_BAR = 1.0` log2(TPM+1), the bar Sim 43 and Sim 46 both declared
    and published against.  It is NOT re-cut here (ADR-0034) and it is the bar that answers an
    expression question (ADR-0040) -- the detection floor, 0.1, is reported alongside but is
    never the operative bar for an expression verdict.
  * Detection floor: `DETECTION_FLOOR = 0.1`, as published.  Values at or below it are reported
    as at-floor and are NOT imputed, dropped or raised.
  * Materiality threshold: `T1 = 0.50` d(log2TPM+1), taken DELIBERATELY from V3's `K-58-B1` so
    the two passes are directly comparable.  It is declared before the data are read and is not
    tuned afterwards.
  * Precision: `sim43_per_gene.csv` stores `cic_values` at full float repr; `sim46_per_gene.csv`
    stores `line_cic_values` rounded to 4 dp.  So every sim46 LOO figure carries a printed-value
    quantisation of +/- 5e-5, which is three orders of magnitude below T1 and cannot change a
    verdict at this threshold.  Declared rather than discovered.

PRE-REGISTERED CRITERIA -- declared in this file BEFORE the run, ADR-0040 compliant
-----------------------------------------------------------------------------------
`K-64-G0`  ADEQUACY GATE, EVALUATED FIRST (ADR-0034).  Four checks, and if it fails NO arm
           reports a result and no bar is lowered:
             (a) every row's published `cic_median` reproduces as the median of that row's own
                 stored `cic_values`, to 4 dp, in 100% of rows -- MAGNITUDE: 100%, not "most";
             (b) every row carries exactly 3 CIC values -- the branch is 3 lines (ADR-0033);
             (c) the line ORDER is the order recorded in each sim's own verdict JSON, so that
                 value[0] IS `TE441T` / `ACH-000772` and not a guess;
             (d) `NLRC5` appears in BOTH files, and its sim46 line figures agree with its sim43
                 line figures to 4 dp -- an independent cross-file anchor, since the two sims
                 were written by different agents on different nights.
           CONFOUNDER it must survive: a disagreement at or below the files' own PRINTED
           precision is not a reproduction failure -- a differing precision is a different
           quantity, not a failed reproduction (ADR-0030).  PRE-COMMITTED VERDICT: if the
           medians agree at printed precision but not beyond, the gate is recorded as
           "reproduces AT PRINTED PRECISION" and the arms still run; only a disagreement ABOVE
           printed precision fails the gate.

`K-64-A1`  MAGNITUDE: a gene's CIC line median moves by >= T1 = 0.50 d(log2TPM+1) when `TE441T`
           is left out.
           CONFOUNDER it must survive: an n=3 -> n=2 median change is a DIFFERENT ESTIMATOR and
           guarantees some movement on its own, so movement alone attributes nothing to the
           label.  A gene counts as LABEL-ATTRIBUTABLE only if its `TE441T`-out movement is
           >= T1 AND is the LARGEST of the three leave-one-out variants.
           PRE-COMMITTED VERDICT IF IT DOES NOT FIRE: "V4's line figures are NOT SHOWN to depend
           on the `TE441T` label at T1 = 0.50" -- and NEVER "the label does not matter", because
           a 3-line median of which one line may be a different disease is a weak estimator
           whatever its label sensitivity (Sim 58's own finding, adopted here rather than
           re-derived).

`K-64-B1`  MAGNITUDE: a published BINARY verdict cell flips when `TE441T` is left out, where the
           cells are sim43's `cic_expressed` (median >= 1.0) and sim43's `branch_absent` (ALL
           CIC values below the Ewing median).  A flip is a change in the printed boolean, which
           is a magnitude of exactly one verdict.
           CONFOUNDER it must survive: with n = 2 the "ALL below" condition has one fewer chance
           to fail, so a `branch_absent` flip toward True is MECHANICALLY EASIER under the
           estimator change and is not evidence about the label.  Only a flip that WEAKENS a
           published claim -- `cic_expressed` True -> False, or `branch_absent` True -> False --
           is reported as material; a flip toward a stronger claim is reported as an estimator
           artefact.
           PRE-COMMITTED VERDICT IF IT DOES NOT FIRE: "no published V4 line verdict cell is
           overturned by leaving `TE441T` out" -- which is NOT "the published verdicts are
           robust", because they rest on 3 lines / 2 patients either way.

`K-64-C1`  MAGNITUDE: `TE441T` is the EXTREME value (max or min of the three) in > 2/3 of genes.
           This is Sim 58's `K-58-C1` re-run on V4's panels -- it fired there at 0.8571 with
           `TE441T` systematically the HIGH line (63/91), leading explanation PROLIFERATION RATE
           rather than disease label.
           CONFOUNDER it must survive: with n = 3, ANY line is the extreme in 2/3 of genes by
           chance alone, so 2/3 is the null and the bar is set ABOVE it, not at it.
           PRE-COMMITTED VERDICT IF IT DOES NOT FIRE: "V4's panels do not reproduce Sim 58's
           extreme-value pattern", which would make the two passes DISAGREE and is reported as
           a disagreement rather than smoothed over.

Nothing is fetched.  Both inputs are committed files in this repository and are read from disk.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import json
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent

SIM43_CSV = REPO / "sims/43-surfaceome-branch-split/sim43_per_gene.csv"
SIM43_JSON = REPO / "sims/43-surfaceome-branch-split/sim43_verdict.json"
SIM46_CSV = REPO / "sims/46-b7-family-branch-split/sim46_per_gene.csv"
SIM46_JSON = REPO / "sims/46-b7-family-branch-split/sim46_verdict.json"

EXPRESSED_BAR = 1.0          # log2(TPM+1), as Sims 43 and 46 both declared
DETECTION_FLOOR = 0.1        # log2(TPM+1), as published; reported, never operative
T1 = 0.50                    # d(log2TPM+1) materiality, taken from V3's K-58-B1
EXTREME_NULL = 2.0 / 3.0     # with n=3 any line is extreme in 2/3 of genes by chance

LOG: list[str] = []


def log(s: str = "") -> None:
    LOG.append(s)
    print(s)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    log("=" * 100)
    log("Sim 64 -- V4's with-and-without-TE441T sensitivity pass (arithmetic on two committed CSVs)")
    log("Night 23, 2027-01-02.  Orchestrator, main thread.  NOTHING FETCHED.")
    log("=" * 100)
    log("")
    log("DECLARED BEFORE THE RUN (ADR-0030):")
    log(f"  estimator              median over CIC line values; contrast cic_median - ewing_median")
    log(f"  units                  d(log2TPM+1); DepMap 24Q4 ships log2(TPM+1) -- NO pseudocount, NO log applied")
    log(f"  leave-one-out          med_without_L = median of the other two = their MEAN (a DIFFERENT estimator)")
    log(f"  EXPRESSED_BAR          {EXPRESSED_BAR}  (the operative bar for an expression verdict, ADR-0040)")
    log(f"  DETECTION_FLOOR        {DETECTION_FLOOR}  (reported alongside; never the operative bar)")
    log(f"  T1 materiality         {T1}  (taken from V3's K-58-B1 so the two passes are comparable)")
    log(f"  extreme-value null     {EXTREME_NULL:.4f}  (K-64-C1's bar is set ABOVE it, not at it)")
    log("")

    # ---------------------------------------------------------------- inputs, by checksum
    inputs = {}
    for name, p in [("sim43_per_gene.csv", SIM43_CSV), ("sim43_verdict.json", SIM43_JSON),
                    ("sim46_per_gene.csv", SIM46_CSV), ("sim46_verdict.json", SIM46_JSON)]:
        if not p.exists():
            log(f"  *** MISSING INPUT: {p} -- the run is NOT EVALUABLE and reports no arm. ***")
            return 1
        inputs[name] = {"path": str(p.relative_to(REPO)), "sha256": sha256(p),
                        "bytes": p.stat().st_size}
        log(f"  input {name:24s} sha256 {inputs[name]['sha256'][:16]}...  {inputs[name]['bytes']} B")
    log("")

    s43 = list(csv.DictReader(SIM43_CSV.open()))
    s46 = list(csv.DictReader(SIM46_CSV.open()))
    j43 = json.loads(SIM43_JSON.read_text())
    j46 = json.loads(SIM46_JSON.read_text())

    lines43 = j43["criteria"]["K-43-A0"]["cic_lines"]
    lines46 = j46["gates"]["ii_groups"]["depmap_cic_lines"]
    log(f"  sim43 CIC line order, from its OWN verdict JSON: {lines43}")
    log(f"  sim46 CIC line order, from its OWN verdict JSON: {lines46}")
    log("  ADR-0033 independent units: 3 lines / 2 PATIENTS -- ACH-000772 = PT-nDp3Xt is the")
    log("  branch's ENTIRE SECOND PATIENT; ACH-002795 and ACH-002796 are both PT-5JIQX7.")
    log("")

    # ---------------------------------------------------------------- K-64-G0, FIRST
    log("-" * 100)
    log("K-64-G0  ADEQUACY GATE -- evaluated FIRST (ADR-0034)")
    log("-" * 100)
    g0: dict[str, object] = {}

    # (a) + (b) sim43
    bad43, n43 = [], 0
    for r in s43:
        vals = ast.literal_eval(r["cic_values"])
        n43 += 1
        if len(vals) != 3:
            bad43.append((r["gene"], "n != 3"))
            continue
        if round(median(vals), 4) != round(float(r["cic_median"]), 4):
            bad43.append((r["gene"], f"{median(vals):.6f} vs {float(r['cic_median']):.6f}"))
    # (a) + (b) sim46  -- printed to 4 dp, so compare at 4 dp (declared above)
    bad46, n46 = [], 0
    for r in s46:
        raw = r["line_cic_values"]
        vals = [float(x) for x in raw.split(";")] if raw else []
        n46 += 1
        if len(vals) != 3:
            bad46.append((r["gene"], "n != 3"))
            continue
        if round(median(vals), 4) != round(float(r["line_cic_median"]), 4):
            bad46.append((r["gene"], f"{median(vals):.6f} vs {float(r['line_cic_median']):.6f}"))

    g0["a_b_sim43_rows"] = n43
    g0["a_b_sim43_defects"] = bad43
    g0["a_b_sim46_rows"] = n46
    g0["a_b_sim46_defects"] = bad46
    log(f"  (a)+(b) sim43: {n43 - len(bad43)}/{n43} rows reproduce their own published median at 4 dp, n=3 each")
    log(f"  (a)+(b) sim46: {n46 - len(bad46)}/{n46} rows reproduce their own published median at 4 dp, n=3 each")
    for g, why in bad43 + bad46:
        log(f"      DEFECT {g}: {why}")

    # (c) line order recorded, TE441T / ACH-000772 first
    c_ok = (lines43[0] == "TE441T") and (lines46[0] == "ACH-000772") \
        and len(lines43) == 3 and len(lines46) == 3
    g0["c_line_order_recorded_and_te441t_first"] = c_ok
    log(f"  (c) line order read from each verdict JSON, TE441T/ACH-000772 at index 0: "
        f"{'PASS' if c_ok else 'FAIL'}")

    # (d) NLRC5 cross-file anchor -- two sims, two agents, two nights
    nl43 = next((r for r in s43 if r["gene"] == "NLRC5"), None)
    nl46 = next((r for r in s46 if r["gene"] == "NLRC5"), None)
    d_ok = False
    d_detail = "NLRC5 absent from one of the two files"
    if nl43 and nl46:
        v43 = [round(v, 4) for v in ast.literal_eval(nl43["cic_values"])]
        v46 = [round(float(x), 4) for x in nl46["line_cic_values"].split(";")]
        e43 = round(float(nl43["ewing_median"]), 4)
        e46 = round(float(nl46["line_ewing_median"]), 4)
        d_ok = (v43 == v46) and (e43 == e46)
        d_detail = f"sim43 {v43} / ewing {e43}   vs   sim46 {v46} / ewing {e46}"
    g0["d_nlrc5_cross_file_anchor"] = d_ok
    g0["d_nlrc5_detail"] = d_detail
    log(f"  (d) NLRC5 cross-file anchor (sim43 night 18 vs sim46 night 18, different scripts): "
        f"{'PASS' if d_ok else 'FAIL'}")
    log(f"      {d_detail}")

    gate_pass = (not bad43) and (not bad46) and c_ok and d_ok
    log("")
    log(f"  => K-64-G0 {'PASSES 4/4' if gate_pass else 'FAILS'}")
    if not gate_pass:
        log("")
        log("  *** THE RUN IS NOT EVALUABLE.  No arm is reported as a result and NO BAR IS LOWERED")
        log("      (the Sim 35 / Sim 41 / Sim 57 precedent). ***")
        (HERE / "sim64_verdict.json").write_text(json.dumps(
            {"gate": g0, "gate_pass": False, "inputs": inputs}, indent=2))
        (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
        return 1
    log("")

    # ---------------------------------------------------------------- the LOO table
    def loo_rows(rows, vals_key, med_key, ew_med_key, ew_max_key, src, parse):
        out = []
        for r in rows:
            vals = parse(r[vals_key])
            pub = float(r[med_key])
            ew_med = float(r[ew_med_key])
            ew_max = float(r[ew_max_key])
            loo = {}
            for i, ln in enumerate(lines43 if src == "sim43" else lines46):
                rest = [v for k, v in enumerate(vals) if k != i]
                loo[ln] = median(rest)
            te = lines43[0] if src == "sim43" else lines46[0]
            movements = {ln: abs(m - pub) for ln, m in loo.items()}
            te_move = movements[te]
            largest = max(movements, key=lambda k: movements[k])
            out.append({
                "src": src, "gene": r["gene"],
                "panel": r.get("panel") or r.get("panel_role"),
                "cic_values": vals, "published_median": pub,
                "ewing_median": ew_med, "ewing_max": ew_max,
                "loo_medians": loo, "loo_abs_movement": movements,
                "te441t_movement": te_move,
                "largest_mover": largest,
                "te441t_is_largest": largest == te,
                "te441t_is_extreme": (vals[0] == max(vals)) or (vals[0] == min(vals)),
                "te441t_is_high": vals[0] == max(vals),
                "n_at_floor": sum(1 for v in vals if v <= DETECTION_FLOOR),
                "published_delta": pub - ew_med,
                "delta_without_te441t": loo[te] - ew_med,
            })
        return out

    t43 = loo_rows(s43, "cic_values", "cic_median", "ewing_median", "ewing_max",
                   "sim43", ast.literal_eval)
    t46 = loo_rows(s46, "line_cic_values", "line_cic_median", "line_ewing_median",
                   "line_ewing_max", "sim46", lambda s: [float(x) for x in s.split(";")])
    allrows = t43 + t46

    # ---------------------------------------------------------------- K-64-A1
    log("-" * 100)
    log("K-64-A1  does any gene's CIC line median move >= T1 = 0.50 ATTRIBUTABLY to TE441T?")
    log("-" * 100)
    moved = [r for r in allrows if r["te441t_movement"] >= T1]
    attributable = [r for r in moved if r["te441t_is_largest"]]
    estimator_only = [r for r in allrows
                      if all(m >= T1 for m in r["loo_abs_movement"].values())]
    log(f"  rows scored: {len(allrows)}  (sim43 {len(t43)} + sim46 {len(t46)}; NLRC5, CD276, PVR,")
    log(f"  NECTIN2, STEAP1, ULBP2, HLA-A/B/C/E, B2M, TAP1, ACTB, GAPDH, RPL13A, PPIA appear in BOTH,")
    log(f"  and are scored ONCE PER FILE deliberately -- two scripts, two nights, same question.)")
    log(f"  genes moving >= {T1} on TE441T-out at all           : {len(moved)}")
    log(f"  of those, ATTRIBUTABLE (TE441T's LOO the largest)   : {len(attributable)}")
    log(f"  moving >= {T1} under ALL THREE LOO variants          : {len(estimator_only)}"
        f"   <- estimator artefact by the confounder clause")
    log("")
    for r in sorted(moved, key=lambda x: -x["te441t_movement"]):
        tag = "ATTRIBUTABLE" if r["te441t_is_largest"] else "not attributable"
        log(f"    {r['src']} {r['gene']:10s} published {r['published_median']:8.4f} -> without TE441T "
            f"{r['loo_medians'][lines43[0] if r['src']=='sim43' else lines46[0]]:8.4f}  "
            f"move {r['te441t_movement']:7.4f}   largest mover {r['largest_mover']:12s} {tag}")
    a1_fires = len(attributable) > 0
    log("")
    log(f"  => K-64-A1 {'FIRES' if a1_fires else 'DOES NOT FIRE'} "
        f"({len(attributable)} attributable of {len(allrows)} rows)")
    if not a1_fires:
        log("     PRE-COMMITTED VERDICT: V4's line figures are NOT SHOWN to depend on the TE441T")
        log("     label at T1 = 0.50.  NOT 'the label does not matter' -- a 3-line median of which")
        log("     one line may be a different disease is a weak estimator whatever its label")
        log("     sensitivity (Sim 58's finding, adopted here).")
    log("")

    # ---------------------------------------------------------------- K-64-B1
    log("-" * 100)
    log("K-64-B1  does any published BINARY verdict cell flip?  (sim43 cic_expressed, branch_absent)")
    log("-" * 100)
    flips = []
    for r, src_row in zip(t43, s43):
        te_med = r["loo_medians"][lines43[0]]
        pub_expr = src_row["cic_expressed"] == "True"
        new_expr = te_med >= EXPRESSED_BAR
        pub_abs = src_row["branch_absent"] == "True"
        rest = [v for k, v in enumerate(r["cic_values"]) if k != 0]
        new_abs = all(v < r["ewing_median"] for v in rest)
        if pub_expr != new_expr:
            flips.append({"gene": r["gene"], "cell": "cic_expressed",
                          "published": pub_expr, "without_te441t": new_expr,
                          "weakens": pub_expr and not new_expr,
                          "detail": f"median {r['published_median']:.4f} -> {te_med:.4f} "
                                    f"against bar {EXPRESSED_BAR}"})
        if pub_abs != new_abs:
            flips.append({"gene": r["gene"], "cell": "branch_absent",
                          "published": pub_abs, "without_te441t": new_abs,
                          "weakens": pub_abs and not new_abs,
                          "detail": f"values {r['cic_values']} vs Ewing median {r['ewing_median']:.4f}"})
    weakening = [f for f in flips if f["weakens"]]
    artefact = [f for f in flips if not f["weakens"]]
    log(f"  sim43 verdict cells checked: {len(t43)} x 2 = {len(t43) * 2}")
    log(f"  flips of ANY kind                      : {len(flips)}")
    log(f"  flips that WEAKEN a published claim    : {len(weakening)}   <- the material ones")
    log(f"  flips toward a STRONGER claim          : {len(artefact)}   <- estimator artefact by the"
        f" confounder clause (with n=2, 'ALL below' has one fewer chance to fail)")
    for f in flips:
        log(f"    {f['gene']:10s} {f['cell']:16s} {f['published']} -> {f['without_te441t']}   "
            f"{'WEAKENS' if f['weakens'] else 'artefact'}   {f['detail']}")
    b1_fires = len(weakening) > 0
    log("")
    log(f"  => K-64-B1 {'FIRES' if b1_fires else 'DOES NOT FIRE'}")
    if not b1_fires:
        log("     PRE-COMMITTED VERDICT: no published V4 line verdict cell is overturned by leaving")
        log("     TE441T out.  NOT 'the published verdicts are robust' -- they rest on 3 lines /")
        log("     2 patients either way.")
    log("")

    # ---------------------------------------------------------------- K-64-C1
    log("-" * 100)
    log("K-64-C1  is TE441T the EXTREME value in > 2/3 of genes?  (Sim 58's K-58-C1, re-run on V4)")
    log("-" * 100)
    n_ext = sum(1 for r in allrows if r["te441t_is_extreme"])
    n_high = sum(1 for r in allrows if r["te441t_is_high"])
    frac_ext = n_ext / len(allrows)
    frac_high = n_high / len(allrows)
    med_te = median([r["te441t_movement"] for r in allrows])
    med_other = median([m for r in allrows
                        for ln, m in r["loo_abs_movement"].items()
                        if ln not in (lines43[0], lines46[0])])
    c1_fires = frac_ext > EXTREME_NULL
    log(f"  TE441T is the extreme (max or min) of the three in {n_ext}/{len(allrows)} = {frac_ext:.4f}")
    log(f"  of those, TE441T is the HIGH line in              {n_high}/{len(allrows)} = {frac_high:.4f}")
    log(f"  null for n=3 is {EXTREME_NULL:.4f}; the bar is set ABOVE it")
    log(f"  median |LOO movement|: TE441T {med_te:.4f}   vs   the other two lines {med_other:.4f}")
    log("")
    log(f"  => K-64-C1 {'FIRES' if c1_fires else 'DOES NOT FIRE'} ({frac_ext:.4f} vs {EXTREME_NULL:.4f})")
    log("     Sim 58's comparison, for reference and NOT as a target: 0.8571 extreme, 63/91 = 0.6923")
    log("     high, median |LOO| 0.1196 for TE441T vs 0.2196 for the other lines -- i.e. the contested")
    log("     line moved the figures LESS, because a 3-median ignores extremes.")
    log("")

    # ---------------------------------------------------------------- NLRC5, tonight's gene
    log("-" * 100)
    log("NLRC5 -- tonight's headline gene, reported because it is in BOTH files, NOT under a criterion")
    log("-" * 100)
    for r in allrows:
        if r["gene"] != "NLRC5":
            continue
        te = lines43[0] if r["src"] == "sim43" else lines46[0]
        log(f"  {r['src']}: CIC values {[round(v,4) for v in r['cic_values']]} "
            f"(order {lines43 if r['src']=='sim43' else lines46})")
        log(f"          published median {r['published_median']:.4f}, Ewing median "
            f"{r['ewing_median']:.4f}, delta {r['published_delta']:+.4f}")
        log(f"          without TE441T: median {r['loo_medians'][te]:.4f}, delta "
            f"{r['delta_without_te441t']:+.4f}, movement {r['te441t_movement']:.4f}")
        log(f"          expressed bar {EXPRESSED_BAR}: published {'ABOVE' if r['published_median'] >= EXPRESSED_BAR else 'BELOW'}"
            f", without TE441T {'ABOVE' if r['loo_medians'][te] >= EXPRESSED_BAR else 'BELOW'}")
    log("")
    log("  *** THE LINE ARM IS NOT THE TISSUE ARM AND MUST NOT BE READ AS ONE.  sim46's PRIMARY")
    log("      TUMOUR arm (GSE60740, 14 CIC-DUX4 vs 7 comparator) gives NLRC5 CIC median 3.6728 vs")
    log("      comparator 5.6331, Cliff's delta -0.8776, p 0.000516 -- DOWN in tissue -- while the")
    log("      LINE arm here is +0.4732 UP against Ewing.  Those are OPPOSITE DIRECTIONS in")
    log("      different material, and no cell line appears in the tissue arm at all, so NOTHING in")
    log("      this script touches the tissue figure. ***")
    log("")

    verdict = {
        "sim": 64,
        "night": 23,
        "date": "2027-01-02",
        "run_by": "orchestrator, main thread",
        "question": "Do V4's published DepMap CIC-branch LINE figures depend on the contested "
                    "TE441T / ACH-000772 label?",
        "declared_before_run": {
            "estimator": "median over CIC line values; contrast cic_median - ewing_median",
            "units": "d(log2TPM+1); DepMap 24Q4 is already log2(TPM+1); no pseudocount, no log applied",
            "loo": "median of the other two = their mean; a DIFFERENT estimator from a 3-median",
            "expressed_bar": EXPRESSED_BAR,
            "detection_floor": DETECTION_FLOOR,
            "T1": T1,
            "extreme_null": EXTREME_NULL,
            "precision_note": "sim46 line values are printed to 4 dp, quantisation +/-5e-5, "
                              "three orders of magnitude below T1",
        },
        "inputs": inputs,
        "cic_line_order": {"sim43": lines43, "sim46": lines46},
        "independent_units": {"lines": 3, "patients": 2,
                              "ACH-000772": "PT-nDp3Xt (the branch's entire second patient)",
                              "ACH-002795/ACH-002796": "both PT-5JIQX7"},
        "K-64-G0": {"checks": g0, "pass": True},
        "K-64-A1": {"threshold": T1, "rows_scored": len(allrows),
                    "moved_at_all": [r["gene"] for r in moved],
                    "attributable": [r["gene"] for r in attributable],
                    "estimator_only_all_three_move": [r["gene"] for r in estimator_only],
                    "fires": a1_fires},
        "K-64-B1": {"cells_checked": len(t43) * 2, "flips": flips,
                    "weakening": weakening, "artefact": artefact, "fires": b1_fires},
        "K-64-C1": {"n_extreme": n_ext, "n_rows": len(allrows), "fraction_extreme": frac_ext,
                    "n_high": n_high, "fraction_high": frac_high, "null": EXTREME_NULL,
                    "median_abs_loo_te441t": med_te, "median_abs_loo_other_lines": med_other,
                    "fires": c1_fires},
        "per_row": allrows,
        "scope": "PROVENANCE, not a biological claim in any vector (golden rule 8). Label-error "
                 "confidence stays 0.35. The line is NOT dropped and nothing is retracted. "
                 "V4's primary-tumour TISSUE figures contain no cell line and are "
                 "label-independent by construction.",
    }
    (HERE / "sim64_verdict.json").write_text(json.dumps(verdict, indent=2))

    with (HERE / "sim64_per_gene.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["src", "gene", "panel", "cic_values", "published_median", "ewing_median",
                    "published_delta", "median_without_TE441T", "delta_without_TE441T",
                    "abs_movement_TE441T", "largest_mover", "TE441T_is_largest",
                    "TE441T_is_extreme", "TE441T_is_high", "n_at_floor"])
        for r in allrows:
            te = lines43[0] if r["src"] == "sim43" else lines46[0]
            w.writerow([r["src"], r["gene"], r["panel"],
                        ";".join(f"{v:.4f}" for v in r["cic_values"]),
                        f"{r['published_median']:.4f}", f"{r['ewing_median']:.4f}",
                        f"{r['published_delta']:+.4f}", f"{r['loo_medians'][te]:.4f}",
                        f"{r['delta_without_te441t']:+.4f}", f"{r['te441t_movement']:.4f}",
                        r["largest_mover"], r["te441t_is_largest"], r["te441t_is_extreme"],
                        r["te441t_is_high"], r["n_at_floor"]])

    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
    log("Wrote sim64_verdict.json, sim64_per_gene.csv, run_log.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
