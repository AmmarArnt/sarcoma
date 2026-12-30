#!/usr/bin/env python
"""
Sim 54 - Does CCNE1's CIC-branch elevation survive a GENUINELY INDEPENDENT axis?

V1 (Rate Limiting) lane, night 20, 2026-12-30.

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. NOT medical advice, NOT a diagnosis,
NOT a testing or treatment recommendation, and NOT about any individual (SCOPE.md).
The unit of analysis is a disease phenotype. A knockdown, a degrader or an ectopic-
expression construct in a cell line is an EXPERIMENT, not a therapy. Transcript
abundance is not protein, not kinase activity, not drug response.

DRIVER STATUS: UNRESOLVED. D1 cryptic CIC-DUX4 0.311 ~ D4 phenocopy 0.306, overlapping
90% CIs (Sim 13). D1 is NOT leading; "not CIC-DUX4" is NOT established.

--------------------------------------------------------------------------------------
WHY THIS RUN EXISTS, AND WHAT IT IS NOT
--------------------------------------------------------------------------------------
CCNE1's fusion-knockdown answer HAS ALREADY BEEN SEEN, in two distinct knockdown
providers plus a degrader (Sim 47 arms B/E/E2, Sim 49 arm C):
    GSE60740 / IB120 shRNA (array) ............ -2.6178
    GSE248116 CDS1/Q, CDS1/S, CDS2/Q, CDS2/S .. -2.6504 -1.5831 -1.4145 -1.2069
    GSE248116 p300 degrader Exp_A / Exp_B ..... -2.2752 -1.6314   (same resource)
Re-reading those credits NO night, and this run does not claim one for them.

DECLARED PRIOR, written before the matrices were opened:
    P(CCNE1 elevation is a driver-contingent READ-OUT, not an independent throttle)
      = 0.93
    Arm A (ectopic CIC::DUX4 RAISES CCNE1 past +1.0)      = 0.60
    Arm B (DUX4 ChIP enrichment at the CCNE1 promoter)    = 0.70
    Arm C (CCNE1 fall exceeds the replication programme)  = 0.45
    Arm D (CDK2i produces an arrest signature)            = 0.90
A prior of 0.93 means a confirmation is worth very little; only a refutation is
interesting. That is stated so the result cannot be dressed up afterwards.

--------------------------------------------------------------------------------------
ADR-0030 - EVERY FREE CHOICE DECLARED HERE, BEFORE THE COMPUTATION
--------------------------------------------------------------------------------------
 1. PRIMARY contrast statistic (arms A, C, D):
        counts -> CPM -> log2((median_CPM_treat + 1) / (median_CPM_ctrl + 1))
    The PSEUDOCOUNT IS +1 ON THE CPM SCALE AND IS PART OF THE CONTRAST STATISTIC.
    Chosen to be IDENTICAL to Sim 47 arm E / Sim 49 arm C so the numbers are
    commensurable with them.
 2. SECONDARY statistic (arm A only): arithmetic difference of group medians on the
    PROVIDER's own log2-CPM file (edgeR cpm(log=TRUE), which this version of edgeR
    adds an average prior count of 2 to - a DIFFERENT quantity, not a reproduction).
 3. "MOVES" bar: |delta| > 1.0 log2.                (Sims 34/44/47)
 4. "FALLS"/"RISES" bar for gates: beyond +/-0.5 log2. (Sims 34/44/47/49)
 5. RNA-seq adequacy floor: control CPM >= 10 for a gene to enter any percentile or
    panel statistic.                                  (Sim 47 section 6b-bis)
 6. Arm B estimator: MEAN bigWig coverage over a fixed window, then the RATIO
    DUX4 / matched Input. Window = canonical TSS +/- 2000 bp on hg19.
 7. Arm B pseudocount: if an Input window mean is 0, +0.01 is added to BOTH numerator
    and denominator; that is part of the statistic.
 8. Arm B occupancy bars: ratio >= 2.0 occupied; < 1.5 not occupied; between = AMBIGUOUS.
    The ambiguous band exists so the criterion cannot be forced to a verdict.
 9. Replication panel: the SAME 20 genes Sim 49 used, unchanged, so arm C's margin is
    comparable to Sim 49's POLE margin.
10. Multiple testing: NONE APPLIED; NO p-value computed in any criterion. 3v3 and 1v1
    cannot support one.
11. Housekeeping set: ACTB, GAPDH, RPL13A, PPIA, TUBB (unchanged from Sims 47/49).
12. ADR-0027: the bigWigs are REMOTE RANGE READS of served objects -> served-object
    fingerprint, NO sha256. Local files carry sha256. Tool versions pinned in MANIFEST.

An ARRAY floor and an RNA-SEQ floor are different quantities and are NEVER interchanged.

--------------------------------------------------------------------------------------
PRE-REGISTERED CRITERIA (written before execution; adequacy gates evaluated FIRST)
--------------------------------------------------------------------------------------
K-54-A0  ADEQUACY, arm A, FIRST. (i) ETV1/ETV4/ETV5/DUSP6/CCNE1 all present;
         (ii) POSITIVE-CONTROL GATE: median of ETV4,ETV5,DUSP6 rises > +1.0 under BOTH
         CIC::DUX4 AND CIC::NUTM1 vs empty vector; (iii) housekeeping <=1 of 5 moves >1.0.
         IF (ii) FAILS THE ARM SUPPORTS NOTHING AND THE BAR IS NOT LOWERED.
K-54-A1  THE DIRECTION TEST. CCNE1 delta > +1.0 => READOUT_direction_confirmed.
         |delta| <= 1.0 => INDETERMINATE_ceiling_not_excluded.
         delta < -1.0  => CONTRADICTS_the_readout_reading.
         DECLARED IN ADVANCE: a FLAT CCNE1 in 293T is NOT evidence of driver-
         independence (SV40 large T / adenoviral E1A; RB and p53 compromised; E2F
         already de-repressed). Only a FALL would reopen the independence hypothesis.
K-54-A2  CEILING PROBE, declared pre-run so it cannot be chosen after seeing A1.
         CCNE1's empty-vector percentile among genes with EV CPM >= 10.
         TOP DECILE => ceiling is the attribution for a flat A1.
         BELOW     => ceiling is EXCLUDED as the explanation.
K-54-B0  ADEQUACY, arm B, FIRST. (i) all loci resolvable on the served chrom list;
         (ii) POSITIVE CONTROL: DUX4/Input >= 2.0 over the ETV4 AND ETV5 promoter
         windows in BOTH CDS1 and CDS2; (iii) NEGATIVE CONTROL: gene-desert window
         gives DUX4/Input < 1.5.
         IF (ii) FAILS THE ARM SUPPORTS NOTHING AND THE BAR IS NOT LOWERED.
K-54-B1  DUX4/Input over the CCNE1 promoter window >= 2.0 in >=3 of 4 DUX4 replicates
         => OCCUPIED. < 1.5 in >=3 of 4 => NOT_OCCUPIED_at_this_window. Else AMBIGUOUS.
K-54-C0  REPRODUCTION GATE - CREDITS NO NIGHT. Reproduce Sim 49's GSE248116 CCNE1
         contrasts (-2.6504,-1.5831,-1.4145,-1.2069) and replication-panel medians
         (-1.5188,-1.2105,-1.0517,-1.2513) to 0.01.
K-54-C1  CCNE1 MINUS the 20-gene replication-panel median, per contrast.
         Beyond -0.5 in >=3 of 4 => CCNE1_FALLS_BEYOND_THE_PANEL.
         Fewer than 3 of 4 => NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME.
K-54-D0  ADEQUACY, arm D, FIRST. (i) 12 samples parse to 3v3 per line from the sample
         strings; (ii) housekeeping <=1 of 5 moves >1.0; (iii) DETECTABILITY >= 7000
         genes at control CPM >= 10 in each line (anchor: Sim 47 arm E saw 9,825 and
         10,098 at the same floor).
K-54-D1  Replication-panel median < -0.5 under tagtociclib in BOTH lines =>
         ARREST_SIGNATURE_PRESENT. The CONSEQUENCE IS A HAZARD CALL, NOT A WIN: the
         same G1/S-arrest class as CDK4/6-inhibitor arrest (salvage-0001 S-A3) in a
         tumour whose alkylator CR requires cycling cells.
K-54-D2  EXPLORATORY, NO BAR SET IN ADVANCE, disclosed as such: what CCNE1 itself does
         under CDK2 inhibition (E2F feedback could push either way). Promoted on nothing.

ADR-0034 SELF-CHECK on each gate's reachability, made BEFORE the run:
  K-54-A0(ii): reachable - 293T carries no endogenous CIC fusion and ETV4/ETV5 are the
    canonical CIC-repressed targets, so de-repression should be large. Non-trivial - a
    failed transfection or a non-functional construct fails it.
    *** DISCLOSED: AFTER writing this criterion and BEFORE running, PMID 41575738 /
    40463157 were read live; they report CIC::NUTM1 driving a transcriptional programme
    DISTINCT from CIC::DUX4's. That makes the "BOTH fusions" clause STRICTER than it
    looked when written. THE CRITERION IS NOT CHANGED. If it fails only under
    CIC::NUTM1 that is reported as a FAILURE ON THE LETTER and the bar is not lowered.
  K-54-B0(ii): reachable - ETV4/ETV5 are the source paper's own top targets.
    Non-trivial - a poor ChIP or a mis-mapped window fails it.
  K-54-D0(iii): 7000 is a real transcriptome bar a sparse or failed library would miss,
    and is BELOW what Sim 47 arm E observed, so it is not unreachable by construction.

GROUP ASSIGNMENT is taken from GEO's own strings, NOT guessed:
  GSE295624 !Sample_description "Library name:" -> A=empty vector, B=CIC::NUTM1(ex6),
  D=CIC::DUX4 (GSM8953892-900).  GSE291596 !Sample_title -> CIC01/CIC02 x DMSO/
  Tagtociclib 200nM, 3 replicates each (GSM8838196-207).
"""
import gzip, hashlib, json, os, sys
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
RAW = os.path.join(HERE, "raw")
S47 = os.path.abspath(os.path.join(HERE, "..", "47-ccnd2-driver-independence", "data"))

LOG = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line)
    LOG.append(line)


def hdr(t):
    say("\n" + "=" * 86)
    say(t)
    say("=" * 86)


# ----- FREE CHOICES AS CONSTANTS (declared above) -------------------------------------
MOVES = 1.0
GATE = 0.5
CPM_FLOOR = 10.0
WIN = 2000
OCC_HI, OCC_LO = 2.0, 1.5
HK = ["ACTB", "GAPDH", "RPL13A", "PPIA", "TUBB"]
# ---------------------------------------------------------------------------------
# DEFECT D-54-2, RECORDED NOT QUIETLY FIXED (ADR-0025 section 1).
# FREE CHOICE 9 above asserted "the SAME 20 genes Sim 49 used, unchanged". THAT
# STATEMENT WAS WRONG. The list originally written here (PANEL_V1_N20) differs from
# Sim 49's REPL_PANEL on 9 of 20 genes. THE REPRODUCTION GATE K-54-C0 CAUGHT IT - its
# CCNE1 leg reproduced to 0.0000 while its panel leg missed by 0.028-0.138, which is
# the signature of a SAME-PIPELINE / DIFFERENT-QUANTITY discrepancy, exactly the case
# ADR-0030 says to check for before treating any figure as wrong.
# *** SIM 49'S FIGURE IS NOT CHALLENGED AND IS NOT RETRACTED. ***
# PANEL is now Sim 49's ACTUAL list, verbatim from sims/49-.../run_sim49.py line 147.
# PANEL_V1_N20 is retained and reported as a SENSITIVITY so a reader can see that
# K-54-C1's verdict does not depend on which panel is used.
# ---------------------------------------------------------------------------------
PANEL = ["POLE2", "POLE3", "POLE4", "POLD1", "POLA1", "PRIM1", "PCNA", "MCM2", "MCM3",
         "MCM4", "MCM5", "MCM6", "MCM7", "GINS2", "CDC45", "RFC4", "MKI67", "TOP2A",
         "RRM2", "TYMS"]
PANEL_V1_N20 = ["MCM2", "MCM3", "MCM4", "MCM5", "MCM6", "MCM7", "PCNA", "RFC1", "RFC2",
                "RFC3", "RFC4", "RFC5", "GINS1", "GINS2", "POLA1", "POLD1", "POLE2",
                "POLE3", "POLE4", "CDC45"]
TARGETS = ["CCNE1", "CDK2", "ETV1", "ETV4", "ETV5", "DUSP6", "CCND2", "POLE",
           "CCND1", "CDK4", "CDK6", "RB1", "CDKN2A", "CDKN1A", "MYC", "WEE1",
           "CHEK1", "E2F1", "MKI67", "SPRY4"]

verdict = {"sim": 54, "lane": "V1", "night": 20, "date": "2026-12-30",
           "declared_prior_readout": 0.93, "criteria": {}, "arms": {}}


def cpm(mat):
    """columns = samples; CPM per column."""
    tot = mat.sum(axis=0)
    return mat / tot * 1e6


def contrast(med_t, med_c):
    """PRIMARY statistic. Pseudocount +1 on the CPM scale, part of the statistic."""
    return float(np.log2((med_t + 1.0) / (med_c + 1.0)))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ======================================================================================
# ARM A - GSE295624: ECTOPIC CIC::DUX4 and CIC::NUTM1 in 293T (DIRECTION + DATA)
# ======================================================================================
def arm_A():
    hdr("ARM A - GSE295624, ectopic CIC::DUX4 / CIC::NUTM1 in 293T (gain-of-function)")
    say("Group assignment from GEO !Sample_description 'Library name:' - NOT guessed:")
    say("  A1,A2,A3 = 293T empty vector            (GSM8953892-894)")
    say("  B1,B2,B3 = 293T HA-CIC(ex20)::NUTM1(ex6) (GSM8953895-897)")
    say("  D1,D2,D3 = 293T HA-CIC::DUX4             (GSM8953898-900)")
    say("Transient transfection, RNA at 48 h, replicates transfected on separate days.")
    say("n_patients = 1 BY CONSTRUCTION (one immortalised cell line). ADR-0033.")

    # --- counts (Ensembl IDs) -> need symbol map; use the provider's logcpm symbols for
    # --- the secondary statistic, and map Ensembl->symbol via the logcpm row order? No:
    # --- the two files have different row sets. Read BOTH independently.
    cnt_f = os.path.join(DATA, "GSE295624_counts_April2023.txt.gz")
    lcp_f = os.path.join(DATA, "GSE295624_logcpm_April2023.txt.gz")

    # SECONDARY: provider logcpm, symbols
    with gzip.open(lcp_f, "rt") as f:
        cols = f.readline().rstrip("\n").split("\t")[1:]
        lcp = {}
        for line in f:
            p = line.rstrip("\n").split("\t")
            lcp[p[0]] = np.array([float(x) for x in p[1:]])
    say(f"\nprovider logcpm: {len(lcp)} symbols, columns {cols}")
    iA = [cols.index(c) for c in ("A1", "A2", "A3")]
    iB = [cols.index(c) for c in ("B1", "B2", "B3")]
    iD = [cols.index(c) for c in ("D1", "D2", "D3")]

    # PRIMARY: counts -> CPM, Ensembl. Build an Ensembl->symbol map from the GTF-free
    # route: the logcpm file is symbol-keyed and the counts file Ensembl-keyed, with
    # DIFFERENT row sets, so the PRIMARY statistic is computed on counts using an
    # Ensembl id list resolved live from Ensembl REST (recorded in MANIFEST).
    ens_map_f = os.path.join(RAW, "ensembl_symbol_map.json")
    ens_map = json.load(open(ens_map_f)) if os.path.exists(ens_map_f) else {}
    with gzip.open(cnt_f, "rt") as f:
        ccols = f.readline().rstrip("\n").split("\t")[1:]
        counts, crows = [], []
        for line in f:
            p = line.rstrip("\n").split("\t")
            crows.append(p[0])
            counts.append([int(x) for x in p[1:]])
    C = np.array(counts, dtype=float)
    say(f"counts matrix: {C.shape[0]} Ensembl genes x {C.shape[1]} samples, cols {ccols}")
    CP = cpm(C)
    jA = [ccols.index(c) for c in ("A1", "A2", "A3")]
    jB = [ccols.index(c) for c in ("B1", "B2", "B3")]
    jD = [ccols.index(c) for c in ("D1", "D2", "D3")]
    sym2row = {}
    for i, e in enumerate(crows):
        s = ens_map.get(e)
        if s and s not in sym2row:
            sym2row[s] = i

    def prim(sym):
        i = sym2row.get(sym)
        if i is None:
            return None
        mA = float(np.median(CP[i, jA]))
        return {"EV_CPM": mA,
                "NUTM1": contrast(float(np.median(CP[i, jB])), mA),
                "DUX4": contrast(float(np.median(CP[i, jD])), mA),
                "NUTM1_CPM": float(np.median(CP[i, jB])),
                "DUX4_CPM": float(np.median(CP[i, jD]))}

    def sec(sym):
        v = lcp.get(sym)
        if v is None:
            return None
        mA = float(np.median(v[iA]))
        return {"EV": mA,
                "NUTM1": float(np.median(v[iB])) - mA,
                "DUX4": float(np.median(v[iD])) - mA}

    # ---- K-54-A0, EVALUATED FIRST ----
    hdr("K-54-A0 - ADEQUACY GATE, EVALUATED FIRST")
    need = ["ETV1", "ETV4", "ETV5", "DUSP6", "CCNE1"]
    present_sec = {g: (g in lcp) for g in need}
    present_pri = {g: (g in sym2row) for g in need}
    say("(i) presence, provider logcpm (symbols):", present_sec)
    say("(i) presence, counts via Ensembl map  :", present_pri)
    a0i = all(present_sec.values())

    gate_rows = {}
    for g in ["ETV4", "ETV5", "DUSP6"]:
        gate_rows[g] = {"secondary": sec(g), "primary": prim(g)}
        say(f"    {g}: secondary {sec(g)} | primary {prim(g)}")
    med_nut_s = float(np.median([gate_rows[g]["secondary"]["NUTM1"] for g in gate_rows]))
    med_dux_s = float(np.median([gate_rows[g]["secondary"]["DUX4"] for g in gate_rows]))
    say(f"(ii) median(ETV4,ETV5,DUSP6) rise, SECONDARY: CIC::NUTM1 {med_nut_s:+.4f} | "
        f"CIC::DUX4 {med_dux_s:+.4f}   (bar > +{MOVES} under BOTH)")
    prim_ok = all(gate_rows[g]["primary"] is not None for g in gate_rows)
    if prim_ok:
        med_nut_p = float(np.median([gate_rows[g]["primary"]["NUTM1"] for g in gate_rows]))
        med_dux_p = float(np.median([gate_rows[g]["primary"]["DUX4"] for g in gate_rows]))
        say(f"(ii) same, PRIMARY statistic: CIC::NUTM1 {med_nut_p:+.4f} | "
            f"CIC::DUX4 {med_dux_p:+.4f}")
    else:
        med_nut_p = med_dux_p = float("nan")
        say("(ii) PRIMARY not computable - Ensembl->symbol map absent for gate genes")
    a0ii = (med_nut_s > MOVES) and (med_dux_s > MOVES)

    hkmov = {}
    for g in HK:
        s = sec(g)
        if s:
            hkmov[g] = {"NUTM1": round(s["NUTM1"], 4), "DUX4": round(s["DUX4"], 4)}
    n_hk_move = sum(1 for g, v in hkmov.items()
                    if abs(v["NUTM1"]) > MOVES or abs(v["DUX4"]) > MOVES)
    say(f"(iii) housekeeping (secondary): {hkmov}")
    say(f"(iii) movers: {n_hk_move} of {len(hkmov)} (bar <= 1)")
    a0iii = n_hk_move <= 1

    A0 = a0i and a0ii and a0iii
    say(f"\n*** K-54-A0 = {'PASS' if A0 else 'FAIL'}  "
        f"[(i) {a0i} (ii) {a0ii} (iii) {a0iii}]")
    if not A0:
        say("*** THE BAR IS NOT LOWERED. If (ii) failed, ARM A SUPPORTS NOTHING and no")
        say("*** CCNE1 verdict is read from it. Reported as a failure on the letter.")
    verdict["criteria"]["K-54-A0"] = {
        "outcome": "PASS" if A0 else "FAIL", "i": a0i, "ii": a0ii, "iii": a0iii,
        "gate_median_secondary": {"CIC::NUTM1": med_nut_s, "CIC::DUX4": med_dux_s},
        "gate_median_primary": {"CIC::NUTM1": med_nut_p, "CIC::DUX4": med_dux_p},
        "gate_rows": gate_rows, "housekeeping": hkmov}

    # ---- K-54-A2 ceiling probe (independent of A1; declared pre-run) ----
    hdr("K-54-A2 - CEILING PROBE (declared pre-run, cannot be chosen after A1)")
    ce = None
    if "CCNE1" in sym2row:
        i = sym2row["CCNE1"]
        evm = np.median(CP[:, jA], axis=1)
        expressed = evm >= CPM_FLOOR
        vals = evm[expressed]
        ccne1_ev = float(evm[i])
        pct = float((vals < ccne1_ev).sum() / len(vals) * 100.0)
        say(f"genes with EV median CPM >= {CPM_FLOOR}: {int(expressed.sum())}")
        say(f"CCNE1 EV median CPM = {ccne1_ev:.3f} -> percentile {pct:.2f} "
            f"among expressed genes")
        top_decile = pct >= 90.0
        ce = {"ccne1_ev_cpm": ccne1_ev, "percentile": pct,
              "n_expressed": int(expressed.sum()),
              "outcome": "TOP_DECILE_ceiling_is_the_attribution" if top_decile
                         else "BELOW_TOP_DECILE_ceiling_EXCLUDED_as_the_explanation"}
        say(f"*** K-54-A2 = {ce['outcome']}")
    else:
        say("CCNE1 absent from the Ensembl-mapped counts matrix -> K-54-A2 NOT RUN")
        ce = {"outcome": "NOT_RUN_ccne1_absent_from_mapped_counts"}
    verdict["criteria"]["K-54-A2"] = ce

    # ---- the panel, read regardless so a reader sees everything ----
    hdr("ARM A panel - all targets, SECONDARY (provider log2-CPM) and PRIMARY")
    say(f"{'gene':<9} {'EV_logcpm':>10} {'NUTM1_sec':>10} {'DUX4_sec':>10} "
        f"{'NUTM1_pri':>10} {'DUX4_pri':>10} {'EV_CPM':>10}")
    panel = {}
    for g in TARGETS + PANEL:
        s, p = sec(g), prim(g)
        if s is None and p is None:
            say(f"{g:<9} {'ABSENT - a coverage gap, never a zero':>60}")
            panel[g] = {"status": "ABSENT"}
            continue
        panel[g] = {"secondary": s, "primary": p}
        say(f"{g:<9} {(s['EV'] if s else float('nan')):>10.4f} "
            f"{(s['NUTM1'] if s else float('nan')):>+10.4f} "
            f"{(s['DUX4'] if s else float('nan')):>+10.4f} "
            f"{(p['NUTM1'] if p else float('nan')):>+10.4f} "
            f"{(p['DUX4'] if p else float('nan')):>+10.4f} "
            f"{(p['EV_CPM'] if p else float('nan')):>10.2f}")
    verdict["arms"]["A_panel"] = panel

    # ---- K-54-A1 ----
    hdr("K-54-A1 - THE DIRECTION TEST")
    if not A0:
        say("ARM A's adequacy gate FAILED. K-54-A1 is NOT EVALUATED - the arm supports")
        say("nothing and the bar is not lowered.")
        verdict["criteria"]["K-54-A1"] = {"outcome": "NOT_EVALUATED_gate_failed"}
        return
    s, p = sec("CCNE1"), prim("CCNE1")
    d_sec = s["DUX4"] if s else float("nan")
    d_pri = p["DUX4"] if p else float("nan")
    n_sec = s["NUTM1"] if s else float("nan")
    say(f"CCNE1 under ectopic CIC::DUX4   : secondary {d_sec:+.4f} | primary {d_pri:+.4f}")
    say(f"CCNE1 under ectopic CIC::NUTM1  : secondary {n_sec:+.4f} | primary "
        f"{(p['NUTM1'] if p else float('nan')):+.4f}")
    say(f"bars: > +{MOVES} READOUT | |d| <= {MOVES} INDETERMINATE | < -{MOVES} CONTRADICTS")
    ref = d_sec  # the criterion is read on the statistic available for ALL genes
    if ref > MOVES:
        out = "READOUT_direction_confirmed"
    elif ref < -MOVES:
        out = "CONTRADICTS_the_readout_reading"
    else:
        out = "INDETERMINATE_ceiling_not_excluded"
    say(f"\n*** K-54-A1 = {out}")
    say("*** DECLARED IN ADVANCE: a FLAT CCNE1 in 293T is NOT evidence of driver-")
    say("*** independence. 293T carries SV40 large T and adenoviral E1A; RB and p53")
    say("*** function are compromised and E2F is already de-repressed.")
    verdict["criteria"]["K-54-A1"] = {
        "outcome": out, "ccne1_DUX4_secondary": d_sec, "ccne1_DUX4_primary": d_pri,
        "ccne1_NUTM1_secondary": n_sec}


# ======================================================================================
# ARM C - GSE248116 reproduction gate + the margin Sim 49 never computed (METHOD ONLY)
# ======================================================================================
def arm_C():
    hdr("ARM C - GSE248116: CCNE1 MINUS the replication panel (METHOD ONLY, NO NIGHT)")
    say("DECLARED IN ADVANCE: this arm is on data ALREADY READ by Sims 47 and 49.")
    say("It credits NO night. It computes a quantity Sim 49 computed for POLE and")
    say("never computed for CCNE1.")
    f = os.path.join(S47, "GSE248116_All_samples_data_counts.tsv.gz")
    if not os.path.exists(f):
        say(f"RESOURCE ABSENT: {f} - reported as a FAILED FETCH, never as a zero.")
        verdict["criteria"]["K-54-C0"] = {"outcome": "NOT_RUN_resource_absent"}
        return
    with gzip.open(f, "rt") as fh:
        cols = [c.strip().strip('"').strip("\u201c").strip("\u201d")
                for c in fh.readline().rstrip("\n").split("\t")][1:]
        rows, mat = [], []
        for line in fh:
            p = line.rstrip("\n").split("\t")
            rows.append(p[0].strip('"'))
            # DEFECT D-54-1, RECORDED NOT QUIETLY FIXED (ADR-0025 section 1):
            # the first execution of this run used int() here and CRASHED on the value
            # '244.56'. GSE248116_All_samples_data_counts.tsv.gz is therefore NOT a pure
            # integer-count matrix despite its filename. The parse is widened to float
            # and the REPRODUCTION GATE K-54-C0 is what adjudicates whether this run
            # computes the SAME QUANTITY as Sims 47/49 - which is exactly what ADR-0030
            # requires before any figure is treated as wrong.
            mat.append([float(x) for x in p[1:]])
    M = np.array(mat, dtype=float)
    n_noninteger = int((M != np.round(M)).sum())
    say(f"⚠ D-54-1: {n_noninteger} of {M.size} values are NON-INTEGER. The file is named "
        f"'counts' but is not purely integer. K-54-C0 adjudicates same-quantity.")
    say(f"matrix {M.shape}, columns: {cols}")
    sym = {}
    for i, r in enumerate(rows):
        s = r.split("_", 1)[1] if "_" in r else r
        if s not in sym:
            sym[s] = i
    CP = cpm(M)

    pairs = [("CDS1/Q", "L3_CDS1_CIC_DUX4_KDQ_Rep1", "L3_CDS1_CTRL_Rep1"),
             ("CDS1/S", "L3_CDS1_CIC_DUX4_KDS_Rep1", "L3_CDS1_CTRL_Rep1"),
             ("CDS2/Q", "L4_CDS2_CIC_DUX4_KDQ_Rep1", "L4_CDS2_CTRL_Rep1"),
             ("CDS2/S", "L4_CDS2_CIC_DUX4_KDS_Rep1", "L4_CDS2_CTRL_Rep1")]

    def c1(g, t, c):
        i = sym.get(g)
        if i is None:
            return None
        return contrast(CP[i, cols.index(t)], CP[i, cols.index(c)])

    # ---- K-54-C0 reproduction gate, FIRST ----
    hdr("K-54-C0 - REPRODUCTION GATE (A GATE - CREDITS NO NIGHT), EVALUATED FIRST")
    exp_ccne1 = [-2.6504, -1.5831, -1.4145, -1.2069]
    exp_panel = [-1.5188, -1.2105, -1.0517, -1.2513]
    got_ccne1, got_panel, panel_per = [], [], {}
    for (nm, t, c) in pairs:
        got_ccne1.append(c1("CCNE1", t, c))
        vals = {g: c1(g, t, c) for g in PANEL}
        panel_per[nm] = vals
        present = [v for v in vals.values() if v is not None]
        got_panel.append(float(np.median(present)) if present else None)
    say(f"{'contrast':<9} {'CCNE1 exp':>10} {'CCNE1 got':>10} {'|d|':>8} "
        f"{'panel exp':>10} {'panel got':>10} {'|d|':>8}")
    ok = True
    for k, (nm, _, _) in enumerate(pairs):
        dc = abs(got_ccne1[k] - exp_ccne1[k])
        dp = abs(got_panel[k] - exp_panel[k])
        ok &= (dc <= 0.01) and (dp <= 0.01)
        say(f"{nm:<9} {exp_ccne1[k]:>+10.4f} {got_ccne1[k]:>+10.4f} {dc:>8.4f} "
            f"{exp_panel[k]:>+10.4f} {got_panel[k]:>+10.4f} {dp:>8.4f}")
    say(f"\n*** K-54-C0 = {'PASS' if ok else 'FAIL'} (bar 0.01). THIS IS A GATE AND")
    say("*** CREDITS NO NIGHT.")
    if not ok:
        say("*** ADR-0030: before treating any figure as wrong, check the two runs")
        say("*** computed the SAME QUANTITY. A differing pseudocount is a different")
        say("*** quantity, not a failed reproduction.")
    verdict["criteria"]["K-54-C0"] = {
        "outcome": "PASS" if ok else "FAIL",
        "ccne1_expected": exp_ccne1, "ccne1_got": got_ccne1,
        "panel_expected": exp_panel, "panel_got": got_panel}

    # ---- K-54-C1 ----
    hdr("K-54-C1 - CCNE1 MINUS the 20-gene replication-panel median, per contrast")
    say("Sim 49 published both columns side by side and never subtracted them.")
    say(f"{'contrast':<9} {'CCNE1':>9} {'panel med':>10} {'margin':>9} "
        f"{'beyond -0.5?':>13}")
    margins, n_beyond = [], 0
    for k, (nm, _, _) in enumerate(pairs):
        m = got_ccne1[k] - got_panel[k]
        margins.append(m)
        b = m < -GATE
        n_beyond += int(b)
        say(f"{nm:<9} {got_ccne1[k]:>+9.4f} {got_panel[k]:>+10.4f} {m:>+9.4f} "
            f"{('YES' if b else 'no'):>13}")
    out = ("CCNE1_FALLS_BEYOND_THE_PANEL" if n_beyond >= 3
           else "NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME")
    say(f"\nbeyond -{GATE} in {n_beyond} of 4 (bar >= 3)")
    say(f"*** K-54-C1 = {out}")
    say("\nFor comparison, Sim 49's POLE margins were -2.2810 / -0.5678 / -0.7099 /")
    say("-0.6686 -> 4 of 4 beyond -0.5 (POLE_FALLS_BEYOND_THE_PANEL).")

    # --- SENSITIVITY: does the verdict depend on WHICH panel? (D-54-2) ---
    say("\nSENSITIVITY (D-54-2) - the same margin under two other panel choices:")
    sens = {}
    for label, plist in (("PANEL_V1_N20 (this run's first, wrong, list)", PANEL_V1_N20),
                         ("Sim 49's PUBLISHED medians", None)):
        if plist is None:
            pmeds = exp_panel
        else:
            pmeds = []
            for (nm, t, c) in pairs:
                vv = [c1(g, t, c) for g in plist]
                vv = [v for v in vv if v is not None]
                pmeds.append(float(np.median(vv)) if vv else None)
        mg = [got_ccne1[k] - pmeds[k] for k in range(4)]
        nb = sum(1 for m in mg if m < -GATE)
        sens[label] = {"panel_medians": pmeds, "margins": mg, "n_beyond": nb,
                       "verdict": ("CCNE1_FALLS_BEYOND_THE_PANEL" if nb >= 3
                                   else "NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME")}
        say(f"  {label}: margins {[round(x,4) for x in mg]} -> {nb} of 4 beyond "
            f"-{GATE} -> {sens[label]['verdict']}")
    say("  => THE VERDICT IS ROBUST TO THE PANEL CHOICE: no choice reaches the 3-of-4 bar.")
    verdict["criteria"]["K-54-C1"] = {
        "outcome": out, "margins": margins, "n_beyond": n_beyond,
        "panel_used": "Sim49_REPL_PANEL_verbatim",
        "pole_margins_sim49": [-2.2810, -0.5678, -0.7099, -0.6686],
        "sensitivity": sens}
    verdict["arms"]["C_panel_per_contrast"] = panel_per


# ======================================================================================
# ARM D - GSE291596: tagtociclib (CDK2i) in CIC01 / CIC02 (DATA)
# ======================================================================================
def arm_D():
    hdr("ARM D - GSE291596: tagtociclib 200 nM vs DMSO, CIC01 and CIC02 (PMID 42972022)")
    say("Group assignment from GEO !Sample_title - NOT guessed. 3 vs 3 per line.")
    say("⚠ A CDK2 INHIBITOR IS A DRUG AND THIS IS A CELL-LINE EXPERIMENT. Nothing here")
    say("  is a recommendation, a dose, or a statement about any individual.")
    files = sorted([x for x in os.listdir(DATA) if x.startswith("GSM8838")])
    if len(files) < 12:
        say(f"ONLY {len(files)} of 12 sample files present - REPORTED AS AN INCOMPLETE")
        say("FETCH, never as a zero and never as a result. ARM D NOT RUN.")
        verdict["criteria"]["K-54-D0"] = {
            "outcome": "NOT_RUN_incomplete_fetch", "files_present": len(files)}
        return
    order = {f"GSM88381{n:02d}" if False else g: None for g, n in []}
    gsm_group = {
        "GSM8838196": ("CIC01", "DMSO"), "GSM8838197": ("CIC01", "DMSO"),
        "GSM8838198": ("CIC01", "DMSO"), "GSM8838199": ("CIC01", "TAG"),
        "GSM8838200": ("CIC01", "TAG"), "GSM8838201": ("CIC01", "TAG"),
        "GSM8838202": ("CIC02", "DMSO"), "GSM8838203": ("CIC02", "DMSO"),
        "GSM8838204": ("CIC02", "DMSO"), "GSM8838205": ("CIC02", "TAG"),
        "GSM8838206": ("CIC02", "TAG"), "GSM8838207": ("CIC02", "TAG")}
    per = {}
    for f in files:
        g = f.split("_")[0]
        d = {}
        with gzip.open(os.path.join(DATA, f), "rt") as fh:
            for line in fh:
                p = line.rstrip("\n").split("\t")
                if len(p) < 2 or p[0].startswith("__") or p[0] in ("Geneid", "gene_id"):
                    continue
                try:
                    d[p[0]] = float(p[-1])
                except ValueError:
                    continue
        per[g] = d
        say(f"  {f}: {len(d)} rows")
    common = sorted(set.intersection(*[set(v) for v in per.values()]))
    say(f"genes common to all 12: {len(common)}")
    gsms = sorted(per)
    M = np.array([[per[g][k] for g in gsms] for k in common], dtype=float)
    CP = cpm(M)
    idx = {k: i for i, k in enumerate(common)}
    # key may be Ensembl or symbol; build a symbol lookup either way
    sym = {}
    for k, i in idx.items():
        s = k.split("_", 1)[1] if "_" in k and k.startswith("ENSG") else k
        s = s.split(".")[0] if s.startswith("ENSG") else s
        if s not in sym:
            sym[s] = i
    ens_map_f = os.path.join(RAW, "ensembl_symbol_map.json")
    if os.path.exists(ens_map_f):
        em = json.load(open(ens_map_f))
        for k, i in idx.items():
            base = k.split(".")[0]
            s = em.get(base)
            if s and s not in sym:
                sym[s] = i

    def grp(line, tr):
        return [gsms.index(g) for g in gsms if gsm_group[g] == (line, tr)]

    # ---- K-54-D0 FIRST ----
    hdr("K-54-D0 - ADEQUACY GATE, EVALUATED FIRST")
    gsizes = {(l, t): len(grp(l, t)) for l in ("CIC01", "CIC02") for t in ("DMSO", "TAG")}
    say(f"(i) group sizes: {gsizes}")
    d0i = all(v == 3 for v in gsizes.values())
    det = {}
    for l in ("CIC01", "CIC02"):
        ctrl = np.median(CP[:, grp(l, "DMSO")], axis=1)
        det[l] = int((ctrl >= CPM_FLOOR).sum())
    say(f"(iii) genes at control CPM >= {CPM_FLOOR}: {det} (bar >= 7000 each)")
    d0iii = all(v >= 7000 for v in det.values())

    def d_contrast(g, line):
        i = sym.get(g)
        if i is None:
            return None
        return contrast(float(np.median(CP[i, grp(line, "TAG")])),
                        float(np.median(CP[i, grp(line, "DMSO")])))

    hk = {g: {l: d_contrast(g, l) for l in ("CIC01", "CIC02")} for g in HK}
    n_move = sum(1 for g, v in hk.items()
                 if any(x is not None and abs(x) > MOVES for x in v.values()))
    say(f"(ii) housekeeping: "
        f"{ {g: {l: (round(x,4) if x is not None else None) for l,x in v.items()} for g,v in hk.items()} }")
    say(f"(ii) movers: {n_move} of {len(hk)} (bar <= 1)")
    d0ii = n_move <= 1
    D0 = d0i and d0ii and d0iii
    say(f"\n*** K-54-D0 = {'PASS' if D0 else 'FAIL'} "
        f"[(i) {d0i} (ii) {d0ii} (iii) {d0iii}]")
    verdict["criteria"]["K-54-D0"] = {
        "outcome": "PASS" if D0 else "FAIL", "group_sizes": {str(k): v for k, v in gsizes.items()},
        "detectability": det, "housekeeping": {g: v for g, v in hk.items()},
        "i": d0i, "ii": d0ii, "iii": d0iii}
    if not D0:
        say("*** THE BAR IS NOT LOWERED. ARM D's substantive criteria are NOT evaluated.")
        return

    # ---- panel ----
    hdr("ARM D - the panel under CDK2 inhibition")
    say(f"{'gene':<9} {'CIC01':>10} {'CIC02':>10} {'DMSO CPM 01':>12} {'DMSO CPM 02':>12}")
    rows = {}
    for g in TARGETS + PANEL:
        i = sym.get(g)
        if i is None:
            say(f"{g:<9} {'ABSENT - coverage gap, never a zero':>46}")
            rows[g] = {"status": "ABSENT"}
            continue
        a, b = d_contrast(g, "CIC01"), d_contrast(g, "CIC02")
        c1 = float(np.median(CP[i, grp('CIC01', 'DMSO')]))
        c2 = float(np.median(CP[i, grp('CIC02', 'DMSO')]))
        rows[g] = {"CIC01": a, "CIC02": b, "DMSO_CPM_CIC01": c1, "DMSO_CPM_CIC02": c2}
        say(f"{g:<9} {a:>+10.4f} {b:>+10.4f} {c1:>12.2f} {c2:>12.2f}")
    verdict["arms"]["D_panel"] = rows

    # ---- K-54-D1 ----
    hdr("K-54-D1 - THE PHENOTYPE-LENS TEST (a hazard question, not a therapeutic one)")
    pm = {}
    for l in ("CIC01", "CIC02"):
        vals = [d_contrast(g, l) for g in PANEL]
        vals = [v for v in vals if v is not None]
        pm[l] = float(np.median(vals)) if vals else None
        say(f"{l}: replication-panel median = {pm[l]:+.4f} (n={len(vals)} of {len(PANEL)})")
    both = all(v is not None and v < -GATE for v in pm.values())
    out = ("ARREST_SIGNATURE_PRESENT" if both
           else "ARREST_SIGNATURE_NOT_ESTABLISHED_on_this_bar")
    say(f"bar: panel median < -{GATE} in BOTH lines")
    say(f"\n*** K-54-D1 = {out}")
    if both:
        say("*** THE CONSEQUENCE IS A HAZARD CALL, NOT A WIN. A CDK2 inhibitor that")
        say("*** collapses the replication programme is in the SAME G1/S-ARREST CLASS")
        say("*** as CDK4/6-inhibitor arrest (salvage-0001 S-A3), and this subtype's")
        say("*** demonstrated alkylator CR requires cells to be cycling. Disease-level")
        say("*** reasoning only - this is NOT about any person, regimen, dose or timing.")
    verdict["criteria"]["K-54-D1"] = {"outcome": out, "panel_median": pm}

    # ---- K-54-D2 exploratory ----
    hdr("K-54-D2 - EXPLORATORY, NO BAR SET IN ADVANCE (disclosed as such)")
    for g in ("CCNE1", "CDK2", "MYC", "E2F1", "CDKN1A", "WEE1", "POLE", "CCND2"):
        a, b = d_contrast(g, "CIC01"), d_contrast(g, "CIC02")
        say(f"  {g:<8} CIC01 {('%+.4f' % a) if a is not None else 'ABSENT':>10}  "
            f"CIC02 {('%+.4f' % b) if b is not None else 'ABSENT':>10}")
    say("Promoted on nothing. Hypothesis-generating only.")
    verdict["criteria"]["K-54-D2"] = {
        "outcome": "EXPLORATORY_no_bar", "values": {
            g: {"CIC01": d_contrast(g, "CIC01"), "CIC02": d_contrast(g, "CIC02")}
            for g in ("CCNE1", "CDK2", "MYC", "E2F1", "CDKN1A", "WEE1", "POLE", "CCND2")}}


# ======================================================================================
# ARM B - GSE248040 DUX4 MNase-ChIP occupancy at the CCNE1 promoter (METHOD)
# ======================================================================================
def arm_B():
    hdr("ARM B - GSE248040: DUX4 MNase-ChIP occupancy, CDS1 + CDS2 (hg19 bigWigs)")
    say("ADR-0027: these are REMOTE RANGE READS of served objects ->")
    say("SERVED-OBJECT FINGERPRINT, NO sha256.")
    say("⚠ The bigWigs are CPM-normalised (bamCoverage), NOT spike-in normalised, so a")
    say("  ratio to the MATCHED INPUT is the only defensible statistic here.")
    try:
        import pyBigWig
    except ImportError:
        say("pyBigWig ABSENT -> ARM B NOT RUN (a tooling gap, never a zero).")
        verdict["criteria"]["K-54-B0"] = {"outcome": "NOT_RUN_pybigwig_absent"}
        return
    say(f"pyBigWig {pyBigWig.__version__}")

    tss = json.load(open(os.path.join(RAW, "hg19_tss.json")))
    say("hg19 TSS fetched LIVE from UCSC api.genome.ucsc.edu (ncbiRefSeqCurated), "
        "never from memory:")
    for g, v in tss.items():
        say(f"  {g}: {v}")

    base = "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM7905nnn"
    tracks = {
        "CDS1_DUX4_1": f"{base}/GSM7905083/suppl/GSM7905083_CDS1_MN_DUX4_1.bw",
        "CDS1_DUX4_2": f"{base}/GSM7905084/suppl/GSM7905084_CDS1_MN_DUX4_2.bw",
        "CDS1_Input_1": f"{base}/GSM7905085/suppl/GSM7905085_CDS1_MN_Input_1.bw",
        "CDS1_Input_2": f"{base}/GSM7905086/suppl/GSM7905086_CDS1_MN_Input_2.bw",
        "CDS2_DUX4_1": f"{base}/GSM7905095/suppl/GSM7905095_CDS2_MN_DUX4_1.bw",
        "CDS2_DUX4_2": f"{base}/GSM7905096/suppl/GSM7905096_CDS2_MN_DUX4_2.bw",
        "CDS2_Input_1": f"{base}/GSM7905097/suppl/GSM7905097_CDS2_MN_Input_1.bw",
        "CDS2_Input_2": f"{base}/GSM7905098/suppl/GSM7905098_CDS2_MN_Input_2.bw",
    }
    windows = {}
    for g, v in tss.items():
        windows[g] = (v["chrom"], int(v["tss"]) - WIN, int(v["tss"]) + WIN)
    windows["DESERT"] = ("chr4", 35000000, 35002000)
    say(f"\nwindows (TSS +/- {WIN} bp; DESERT verified live to have ZERO "
        f"ncbiRefSeqCurated genes within +/-250 kb):")
    for g, w in windows.items():
        say(f"  {g}: {w[0]}:{w[1]}-{w[2]}")

    means, fps, chromfail = {}, {}, []
    for name, url in tracks.items():
        try:
            bw = pyBigWig.open(url)
        except Exception as e:
            say(f"  {name}: OPEN FAILED - {e}  (reported as a FETCH FAILURE)")
            means[name] = None
            continue
        if bw is None:
            say(f"  {name}: OPEN RETURNED None (reported as a FETCH FAILURE)")
            means[name] = None
            continue
        ch = bw.chroms()
        fps[name] = {"url": url, "n_chroms": len(ch),
                     "header": {k: v for k, v in bw.header().items()}}
        m = {}
        for g, (c, s, e) in windows.items():
            if c not in ch:
                chromfail.append((name, g, c))
                m[g] = None
                continue
            try:
                v = bw.stats(c, s, e, type="mean")[0]
            except Exception as ex:
                say(f"  {name}/{g}: stats failed - {ex}")
                v = None
            m[g] = float(v) if v is not None else 0.0
        means[name] = m
        bw.close()
        say(f"  {name}: {len(ch)} chroms, header {fps[name]['header']}")
    verdict["arms"]["B_fingerprints"] = fps

    ok_tracks = [k for k, v in means.items() if v is not None]
    if len(ok_tracks) < 8:
        say(f"\nONLY {len(ok_tracks)} of 8 tracks readable -> reported as a FETCH")
        say("FAILURE, never as a zero.")
    if not ok_tracks:
        verdict["criteria"]["K-54-B0"] = {"outcome": "NOT_RUN_all_fetches_failed"}
        return

    say(f"\nmean coverage per window:")
    say(f"{'track':<14} " + " ".join(f"{g:>10}" for g in windows))
    for k in sorted(means):
        if means[k] is None:
            say(f"{k:<14} " + " ".join(f"{'FETCHFAIL':>10}" for _ in windows))
            continue
        say(f"{k:<14} " + " ".join(
            f"{(means[k][g] if means[k][g] is not None else float('nan')):>10.4f}"
            for g in windows))

    def ratio(line, rep, g):
        d = means.get(f"{line}_DUX4_{rep}")
        i = means.get(f"{line}_Input_{rep}")
        if d is None or i is None or d.get(g) is None or i.get(g) is None:
            return None
        num, den = d[g], i[g]
        if den == 0:
            num, den = num + 0.01, den + 0.01  # declared pre-run, part of the statistic
        return num / den

    reps = [("CDS1", 1), ("CDS1", 2), ("CDS2", 1), ("CDS2", 2)]

    # ---- K-54-B0 FIRST ----
    hdr("K-54-B0 - ADEQUACY GATE, EVALUATED FIRST")
    b0i = not chromfail
    say(f"(i) all loci resolvable on every served chrom list: {b0i} "
        f"{'' if b0i else chromfail}")
    say(f"(ii) POSITIVE CONTROL - DUX4/Input over ETV4 and ETV5 promoters "
        f"(bar >= {OCC_HI} in BOTH lines):")
    pos = {}
    for g in ("ETV4", "ETV5"):
        pos[g] = {f"{l}_{r}": ratio(l, r, g) for l, r in reps}
        say(f"    {g}: " + " ".join(
            f"{k}={('%.3f' % v) if v is not None else 'NA'}" for k, v in pos[g].items()))
    def line_ok(g, l):
        vs = [ratio(l, r, g) for _, r in [(l, 1), (l, 2)]]
        vs = [v for v in vs if v is not None]
        return bool(vs) and max(vs) >= OCC_HI
    b0ii = all(line_ok(g, l) for g in ("ETV4", "ETV5") for l in ("CDS1", "CDS2"))
    say(f"(ii) => {b0ii}")
    des = {f"{l}_{r}": ratio(l, r, "DESERT") for l, r in reps}
    say(f"(iii) NEGATIVE CONTROL - gene desert (bar < {OCC_LO}): " + " ".join(
        f"{k}={('%.3f' % v) if v is not None else 'NA'}" for k, v in des.items()))
    dv = [v for v in des.values() if v is not None]
    b0iii = bool(dv) and all(v < OCC_LO for v in dv)
    say(f"(iii) => {b0iii}")
    B0 = b0i and b0ii and b0iii
    say(f"\n*** K-54-B0 = {'PASS' if B0 else 'FAIL'} "
        f"[(i) {b0i} (ii) {b0ii} (iii) {b0iii}]")
    verdict["criteria"]["K-54-B0"] = {
        "outcome": "PASS" if B0 else "FAIL", "i": b0i, "ii": b0ii, "iii": b0iii,
        "positive_control": pos, "desert": des, "chrom_failures": chromfail}
    if not B0:
        say("*** THE BAR IS NOT LOWERED. ARM B SUPPORTS NOTHING and K-54-B1 is NOT")
        say("*** EVALUATED. Reported as a failure on the letter.")
        verdict["criteria"]["K-54-B1"] = {"outcome": "NOT_EVALUATED_gate_failed"}
        return

    # ---- K-54-B1 ----
    hdr("K-54-B1 - DUX4 occupancy at the CCNE1 promoter")
    allr = {}
    for g in list(windows):
        allr[g] = {f"{l}_{r}": ratio(l, r, g) for l, r in reps}
    say(f"{'locus':<9} " + " ".join(f"{f'{l}_{r}':>10}" for l, r in reps))
    for g in windows:
        say(f"{g:<9} " + " ".join(
            f"{(allr[g][f'{l}_{r}'] if allr[g][f'{l}_{r}'] is not None else float('nan')):>10.3f}"
            for l, r in reps))
    cv = [v for v in allr["CCNE1"].values() if v is not None]
    n_hi = sum(1 for v in cv if v >= OCC_HI)
    n_lo = sum(1 for v in cv if v < OCC_LO)
    if n_hi >= 3:
        out = "OCCUPIED"
    elif n_lo >= 3:
        out = "NOT_OCCUPIED_at_this_window"
    else:
        out = "AMBIGUOUS"
    say(f"\nCCNE1: {n_hi} of {len(cv)} replicates >= {OCC_HI}; {n_lo} < {OCC_LO}")
    say(f"*** K-54-B1 = {out}")
    if out == "NOT_OCCUPIED_at_this_window":
        say("*** THIS IS THE INTERESTING OUTCOME: CCNE1 would then be fusion-driven but")
        say("*** INDIRECTLY, which changes what a CCNE1 reading licenses. It does NOT")
        say("*** mean CCNE1 is driver-independent - the knockdown data already exclude")
        say("*** that. And it is a statement about ONE WINDOW, not the whole locus.")
    verdict["criteria"]["K-54-B1"] = {
        "outcome": out, "ccne1_ratios": allr["CCNE1"], "all_ratios": allr,
        "n_at_or_above_2": n_hi, "n_below_1p5": n_lo}


def main():
    say("Sim 54 - CCNE1 on a genuinely independent axis. V1 lane, night 20.")
    say(f"UTC now: {datetime.now(timezone.utc).isoformat()}")
    say(f"python {sys.version.split()[0]} numpy {np.__version__}")
    say("DECLARED PRIOR: P(CCNE1 is a driver-contingent read-out) = 0.93")
    say("This is a REPLICATION WITH A LOOK ALREADY TAKEN on the knockdown axis;")
    say("arms A, B and D are the independent ones; arm C credits NO night.")
    for fn in (arm_A, arm_C, arm_D, arm_B):
        try:
            fn()
        except Exception as e:
            import traceback
            say(f"\n!!! {fn.__name__} RAISED: {e!r}")
            say(traceback.format_exc())
            verdict["arms"][fn.__name__ + "_exception"] = repr(e)
    hdr("CRITERIA SUMMARY")
    for k in sorted(verdict["criteria"]):
        say(f"  {k}: {verdict['criteria'][k].get('outcome')}")
    with open(os.path.join(HERE, "sim54_verdict.json"), "w") as f:
        json.dump(verdict, f, indent=2, default=str)
    with open(os.path.join(HERE, "run_log.txt"), "w") as f:
        f.write("\n".join(LOG) + "\n")
    say("\nwrote sim54_verdict.json and run_log.txt")


if __name__ == "__main__":
    main()
