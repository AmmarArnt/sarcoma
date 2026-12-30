#!/usr/bin/env python
"""
Sim 49 -- Does the branch-level *POLE* elevation survive provenance discipline, and what
          does it mean for a tumour that responded twice to DNA-damaging chemotherapy?
          + the readout that actually exists for the HSP90 / ACSL4 / Nrf2-HO-1 axis

V2 (Compiler Protection) lane -- night 19 -- 2026-12-30.
Research simulation / hypothesis generation only.  Not medical advice, not a diagnosis, not
about any individual (SCOPE.md).

====================================================================================
EVERYTHING BELOW WAS DECLARED BEFORE ANY EXPRESSION OR RESPONSE VALUE WAS READ (ADR-0030).
The same text is mirrored in simulation-output/v2-compiler-protection/v2-night19-summary.md
sections 2 and 2a, which were written to disk before this script was first executed.
====================================================================================

WHAT WAS KNOWN BEFORE THE RUN (disclosed -- the pre-registration is blind to DATA, not to
LITERATURE):
  * Sim 47 (night 18): POLE +5.4183 (14 CIC-DUX4 vs 7 EWSR1-NFATc2 primary tumours,
    GSE60740 / GPL17811, difference of medians) and -4.9904 on CIC-DUX4 shRNA in IB120.
  * PMID 40760094 (Kosibaty 2025): reports CIC::DUX4 binding POLE intron 1 and fusion
    knockdown lowering POLE.  So K-49-C1 is a REPLICATION on an independent provider with
    a prior of ~0.90 that it fires -- not a blind test.
  * PMID 40542203 (Seligson 2025): its own exploratory GDSC read reports POLE-high tracking
    drug SENSITIVITY.  So the direction of K-49-D1 is anticipated too.

FREE CHOICES
  1. ESTIMATORS
     - Array (GSE60740 / GPL17811): `median` over group -> ARITHMETIC DIFFERENCE OF MEDIANS on
       the matrix's native log2 scale.  No pseudocount, no ratio.  (Sim 47's estimator.)
     - DepMap 24Q4 expression: difference of medians of log2(TPM+1); AND
       log2((med_A + 0.5)/(med_B + 0.5)) on back-transformed TPM (TPM = 2**x - 1).
     - RNA-seq counts (GSE248116, GSE165032, GSE279467): counts -> CPM (library total over all
       rows) -> log2((CPM_a + 1)/(CPM_b + 1)).  THE +1 ON THE CPM SCALE IS PART OF THE
       STATISTIC.  Group contrasts on GSE165032 use median CPM per group and are reported at
       pc = +1 AND pc = +0.5.
     - "Panel excess" = Delta(POLE) - median over the replication panel of Delta(gene).
     - Drug association: Spearman rho(POLE, LN_IC50) and PARTIAL Spearman rho controlling for
       (a) replication-panel score = median over panel genes of the per-gene z of log2(TPM+1)
       across the joined lines, and (b) general drug sensitivity = per-line MEDIAN over all
       drugs of the per-DRUG_ID z of LN_IC50 (mean centre, sd ddof=0 -- Sim 35's estimator).
       Partial rho = Pearson r of the residuals of rank(x) and rank(y) after OLS on the ranked
       covariates.  rho > 0 means higher POLE, HIGHER IC50, i.e. RESISTANCE.
  2. THRESHOLDS (each with its anchor)
     - "moves" |Delta| > 1.0 log2          (Sim 34 / 44 / 47)
     - "falls"  Delta  < -0.5 log2         (Sim 34 / 44 / 47 action-gate bar)
     - panel-excess bar  > +1.0 log2       (= the "moves" bar)
     - specificity-of-fall bar: POLE more negative than the panel median by > 0.5
     - RNA-seq expressed log2(TPM+1) >= 1.0; floor <= 0.1   (Sims 40 / 41 / 43)
     - array floor = 10th percentile of all probeset x sample values in the analysed cohort
       (Sim 44 free choice 4); K-49-S1 "at floor" = median <= floor + 1.0
     - CRISPR dependency: Chronos gene effect <= -0.5 (DepMap convention)
     - bridge: SUPPORTED iff median partial rho >= +0.10 AND >= 2/3 of adequate agents > 0;
       UNSUPPORTED iff median partial rho <= 0; otherwise INDETERMINATE
     - per-agent adequacy: frac(LN_IC50 > ln(MAX_CONC)) < 0.50      (Sim 35)
     - K-49-D0 gate: >= 300 lines with both assays AND >= 5 adequate agents
     - K-49-E1: ACSL4-competent on a branch iff median log2(TPM+1) >= 1.0 AND the branch
       median is NOT in the bottom pan-cancer quartile
  3. MULTIPLE TESTING: none applied.  MWU p and Cliff's delta are DESCRIPTIVE and enter no
     criterion.  n = 1 vs 1 contrasts carry no p-value at all.
  4. PANELS, FIXED HERE
     replication / S-phase panel (20): POLE2 POLE3 POLE4 POLD1 POLA1 PRIM1 PCNA MCM2 MCM3
       MCM4 MCM5 MCM6 MCM7 GINS2 CDC45 RFC4 MKI67 TOP2A RRM2 TYMS
     housekeeping (5): ACTB GAPDH TUBB RPL13A PPIA
     DDR / alkylator-determinant panel (DESCRIPTIVE, no criterion except SLFN11 -> K-49-S1)
     ferroptosis / HSP90 / NRF2 panel (DESCRIPTIVE except ACSL4 -> K-49-E1)
  5. GENE MAPPING: symbol -> Entrez is read from the DepMap 24Q4 expression HEADER
     ("SYMBOL (Entrez)"), a checksummed file, NOT typed by hand -- the D-47-1 defect class
     (a wrong hand-typed Entrez ID) is what K-49-G0(i) is written for.  ENSG -> symbol for
     GSE279467 is read from GSE248116's own row labels ("ENSG..._SYMBOL").
  6. DRUG SETS: every drug in the GDSC2 (arm D) / GDSC1 (arm D2) fitted-dose-response file
     whose PATHWAY_NAME is "DNA replication" or "Genome integrity".  CYCLOPHOSPHAMIDE IS
     EXCLUDED BY DECLARATION (an unactivated prodrug on a plate -- Sim 42).  Strata
     (descriptive): crosslinker/alkylator = Cisplatin, Oxaliplatin, Mitomycin-C, Temozolomide;
     TOP = Camptothecin, Irinotecan, SN-38, Topotecan, Etoposide, Teniposide, Doxorubicin,
     Epirubicin, Mitoxantrone, LMP744; antimetabolite = Gemcitabine, Methotrexate, Pemetrexed,
     Fludarabine, Nelarabine, Leflunomide; DDRi = all "Genome integrity".
     HSP90 inhibitors: Luminespib, Tanespimycin, SNX-2112, CCT-018159.
  7. COHORTS: DepMap 24Q4 Model.csv `OncotreeSubtype` == "Ewing Sarcoma" / "CIC-DUX4 Sarcoma"
     (the labelling resource, ADR-0032).  The three CIC-DUX4 lines are ALWAYS listed
     individually (ADR-0029) and n_lines AND n_patients are both reported (ADR-0033).
     The CIC-DUX4 branch has n = 0 in the CRISPR matrix, so every CRISPR number printed here
     is an EWING-PROXY P1 number (ADR-0031).

KILL CRITERIA -- see the summary file section 2 for the full text.
  K-49-G0  adequacy: (i) POLE probeset = Entrez 5426 and described as DNA polymerase epsilon
           catalytic subunit; (ii) reproduce +5.4183 / -4.9904 to 0.001; (iii) <= 1/5 HK move.
  K-49-A1  POLE-specific in tissue dies if panel excess <= +1.0.
  K-49-B1  branch-vs-EWING dies if Delta(median CIC - median Ewing) < +1.0 (DepMap lines);
           B2 repeats in GSE165032.
  K-49-C0  action gate: >= 3 of 4 contrasts with ETV4 AND ETV5 < -0.5.
  K-49-C1  driver-independence dies if POLE < -0.5 in >= 3 of 4 contrasts (GSE248116).
  K-49-S1  SLFN11 in tissue: "confirmed low" iff CIC median <= floor + 1.0.
  K-49-D0 / K-49-D1  the POLE -> resistance bridge (GDSC2 x DepMap).
  K-49-E1  ACSL4 competence by branch.
  ARM P (GSE279467, siPOLE): EXPLORATORY, NO CRITERION; gate = POLE falls > 1.0 in both reps.

A defect found during the run is recorded in RESULTS.md, not quietly fixed (ADR-0025 s1).
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu, rankdata, spearmanr

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
D47 = REPO / "sims" / "47-ccnd2-driver-independence" / "data"
D14 = REPO / "sims" / "14-ezh2-slfn11-chromatin-axis" / "data"
D49 = HERE / "data"

MATRIX = D47 / "GSE60740_series_matrix.txt.gz"
PLATFORM = D47 / "GPL17811_table.txt"
KD2_COUNTS = D47 / "GSE248116_All_samples_data_counts.tsv.gz"
PDX_COUNTS = D47 / "GSE165032_RAW_Counts.txt.gz"
MODEL_CSV = D47 / "Model.csv"
EXPR_CSV = D47 / "OmicsExpressionProteinCodingGenesTPMLogp1.csv"
CRISPR_CSV = D47 / "CRISPRGeneEffect.csv"
GDSC2_XLSX = D14 / "GDSC2_fitted_dose_response_27Oct23.xlsx"
GDSC1_XLSX = D14 / "GDSC1_fitted_dose_response_27Oct23.xlsx"
POLEKD_COUNTS = D49 / "GSE279467_gene_counts.txt.gz"
POLEKD_SOFT = D49 / "GSE279467_family.soft.gz"

FLOOR_PERCENTILE = 10.0
MOVE_BAR = 1.0
FALL_BAR = -0.5
EXCESS_BAR = 1.0
SPEC_FALL_BAR = 0.5
RNASEQ_FLOOR = 0.1
RNASEQ_EXPRESSED = 1.0
CRISPR_DEP_BAR = -0.5
BRIDGE_SUPPORT = 0.10
ADEQ_FRAC = 0.50
D0_MIN_LINES = 300
D0_MIN_AGENTS = 5

EWING_SUBTYPE = "Ewing Sarcoma"
CIC_SUBTYPE = "CIC-DUX4 Sarcoma"

REPL_PANEL = ["POLE2", "POLE3", "POLE4", "POLD1", "POLA1", "PRIM1", "PCNA", "MCM2", "MCM3",
              "MCM4", "MCM5", "MCM6", "MCM7", "GINS2", "CDC45", "RFC4", "MKI67", "TOP2A",
              "RRM2", "TYMS"]
HOUSEKEEPING = ["ACTB", "GAPDH", "TUBB", "RPL13A", "PPIA"]
DDR_PANEL = ["SLFN11", "ATM", "ATR", "CHEK1", "BRCA1", "BRCA2", "RAD51", "FANCA", "FANCD2",
             "PARP1", "MGMT", "XRCC5", "XRCC6", "PRKDC", "LIG4", "ERCC1", "XPA", "APEX1",
             "XRCC1", "POLB", "ALDH1A1", "ALDH3A1", "GSTP1", "GSTA1", "CCNE1", "CDKN1A",
             "TP53", "MDM2"]
FERRO_PANEL = ["ACSL4", "LPCAT3", "ACSL3", "SCD", "GPX4", "SLC7A11", "AIFM2", "NFE2L2",
               "KEAP1", "HMOX1", "NQO1", "GCLM", "HSP90AA1", "HSP90AB1", "TFRC", "FTH1",
               "TXNRD1"]
CIC_TARGETS = ["ETV4", "ETV5", "ETV1", "DUSP6", "SPRY4"]
ALL_GENES = sorted(set(["POLE"] + REPL_PANEL + HOUSEKEEPING + DDR_PANEL + FERRO_PANEL
                       + CIC_TARGETS))
CRISPR_GENES = ["POLE", "GPX4", "ACSL4", "ACSL3", "SLC7A11", "AIFM2", "NFE2L2", "KEAP1",
                "HSP90AA1", "HSP90AB1", "TXNRD1", "SLFN11", "POLR2B", "RPL13A", "SNRPD1"]

SIM47_POLE_TISSUE = 5.4183
SIM47_POLE_IB120 = -4.9904

DRUG_PATHWAYS = ["DNA replication", "Genome integrity"]
EXCLUDED_DRUGS = ["Cyclophosphamide"]
STRATA = {
    "crosslinker_alkylator": ["Cisplatin", "Oxaliplatin", "Mitomycin-C", "Temozolomide"],
    "topoisomerase": ["Camptothecin", "Irinotecan", "SN-38", "Topotecan", "Etoposide",
                      "Teniposide", "Doxorubicin", "Epirubicin", "Mitoxantrone", "LMP744"],
    "antimetabolite": ["Gemcitabine", "Methotrexate", "Pemetrexed", "Fludarabine",
                       "Nelarabine", "Leflunomide"],
}
HSP90I = ["Luminespib", "Tanespimycin", "SNX-2112", "CCT-018159"]
HEME_LINEAGES = {"Myeloid", "Lymphoid"}

LOG: list[str] = []


def say(line: str = "") -> None:
    print(line)
    LOG.append(line)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cliffs_delta(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    gt = sum(int(x > y) for x in a for y in b)
    lt = sum(int(x < y) for x in a for y in b)
    return (gt - lt) / (len(a) * len(b))


def partial_spearman(x, y, covs) -> float:
    """Pearson r of the residuals of rank(x), rank(y) after OLS on ranked covariates."""
    rx, ry = rankdata(x), rankdata(y)
    C = np.column_stack([np.ones(len(rx))] + [rankdata(c) for c in covs])
    bx, *_ = np.linalg.lstsq(C, rx, rcond=None)
    by, *_ = np.linalg.lstsq(C, ry, rcond=None)
    ex, ey = rx - C @ bx, ry - C @ by
    den = float(np.sqrt((ex ** 2).sum() * (ey ** 2).sum()))
    return float((ex * ey).sum() / den) if den > 0 else float("nan")


def main() -> int:
    verdict: dict = {"sim": 49, "night": 19, "date": "2026-12-30", "arms": {}}
    per_gene_rows: list[dict] = []

    say("=" * 96)
    say("Sim 49 -- does the branch-level POLE elevation survive provenance discipline?")
    say("V2 (Compiler Protection) lane -- night 19 -- 2026-12-30")
    say("Research simulation only.  Not medical advice, not a diagnosis, not about anyone.")
    say("=" * 96)

    say("\n## 0. Provenance -- sha256 RECOMPUTED FROM THE BYTES ON DISK THIS SESSION (ADR-0027)")
    files = [MATRIX, PLATFORM, KD2_COUNTS, PDX_COUNTS, MODEL_CSV, EXPR_CSV, CRISPR_CSV,
             GDSC2_XLSX, GDSC1_XLSX, POLEKD_COUNTS, POLEKD_SOFT]
    shas = {}
    for p in files:
        if not p.exists():
            say(f"  *** MISSING: {p} -- reported as a failure, nothing invented ***")
            return 2
        shas[p.name] = sha256(p)
        say(f"  {p.name:<52} {p.stat().st_size:>13,} B  sha256 {shas[p.name]}")
    verdict["sha256"] = shas

    # ------------------------------------------------------------------ gene mapping
    header = pd.read_csv(EXPR_CSV, nrows=0)
    first_col = header.columns[0]
    sym2col, sym2entrez = {}, {}
    for col in header.columns[1:]:
        sym = col.split(" (")[0]
        if sym in ALL_GENES and sym not in sym2col:
            sym2col[sym] = col
            sym2entrez[sym] = int(col.split("(")[1].rstrip(")"))
    missing = [g for g in ALL_GENES if g not in sym2col]
    say(f"\n  symbol -> Entrez resolved from the DepMap 24Q4 expression header: "
        f"{len(sym2col)}/{len(ALL_GENES)}; missing {missing or 'none'}")

    plat = pd.read_csv(PLATFORM, sep="\t", skiprows=6, comment="!",
                       dtype={"ENTREZ_GENE_ID": "str"},
                       usecols=["ID", "ENTREZ_GENE_ID", "Description"])
    plat = plat.dropna(subset=["ENTREZ_GENE_ID"])
    by_entrez: dict[int, tuple[str, str]] = {}
    for _, r in plat.iterrows():
        try:
            eid = int(float(r["ENTREZ_GENE_ID"]))
        except (TypeError, ValueError):
            continue
        by_entrez.setdefault(eid, (r["ID"], str(r["Description"])))

    titles, chars, accs = None, [], None
    with gzip.open(MATRIX, "rt") as fh:
        for line in fh:
            if line.startswith("!Sample_title"):
                titles = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_geo_accession"):
                accs = [t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
            elif line.startswith("!Sample_characteristics_ch1"):
                chars.append([t.strip('"') for t in line.rstrip("\n").split("\t")[1:]])
            elif line.startswith("!series_matrix_table_begin"):
                break
    n = len(accs)
    per_sample_chars = ["; ".join(c[i] for c in chars if i < len(c)) for i in range(n)]
    cic_primary, nfat_primary = [], []
    for i in range(n):
        blob = f"{titles[i]} || {per_sample_chars[i]}"
        if "growth medium:" in blob or "cell line" in titles[i]:
            continue
        if "CIC-DUX4 tumor" in blob:
            cic_primary.append(accs[i])
        elif "EWSR1-NFATc2 tumor" in blob:
            nfat_primary.append(accs[i])
    ib120_kd = [accs[i] for i in range(n) if "IB120" in titles[i] and "shRNA" in titles[i]]
    ib120_ev = [accs[i] for i in range(n) if "IB120" in titles[i] and "empty vector" in titles[i]]
    expr_geo = pd.read_csv(MATRIX, sep="\t", comment="!", index_col=0, compression="gzip")
    expr_geo.index = [str(i).strip('"') for i in expr_geo.index]
    expr_geo.columns = [str(c).strip('"') for c in expr_geo.columns]

    pool = expr_geo[cic_primary + nfat_primary].values.astype(float).ravel()
    FLOOR = float(np.nanpercentile(pool, FLOOR_PERCENTILE))
    pool_ib = expr_geo[ib120_kd + ib120_ev].values.astype(float).ravel()
    FLOOR_IB = float(np.nanpercentile(pool_ib, FLOOR_PERCENTILE))

    def geo(symbol, ga, gb, stats=True):
        e = sym2entrez.get(symbol)
        hit = by_entrez.get(e) if e is not None else None
        if hit is None or hit[0] not in expr_geo.index:
            return {"symbol": symbol, "entrez": e, "measurable": False}
        pid, desc = hit
        a = expr_geo.loc[pid, ga].astype(float).values
        b = expr_geo.loc[pid, gb].astype(float).values
        row = {"symbol": symbol, "entrez": e, "probeset": pid, "measurable": True,
               "desc": desc, "med_a": float(np.median(a)), "med_b": float(np.median(b)),
               "delta": float(np.median(a) - np.median(b)),
               "a_min": float(a.min()), "a_max": float(a.max()),
               "b_min": float(b.min()), "b_max": float(b.max()),
               "a_n": len(a), "b_n": len(b)}
        if stats and len(a) > 2 and len(b) > 2:
            row["cliff"] = cliffs_delta(a, b)
            try:
                row["mwu_p"] = float(mannwhitneyu(a, b, alternative="two-sided").pvalue)
            except ValueError:
                row["mwu_p"] = None
        return row

    # ================================================================== K-49-G0 FIRST
    say("\n" + "=" * 96)
    say("## 1. `K-49-G0` ADEQUACY GATE -- EVALUATED BEFORE ANYTHING IS INTERPRETED")
    say("=" * 96)
    say(f"  cohorts from GSE60740 sample STRINGS: CIC-DUX4 primary tumour n = {len(cic_primary)}; "
        f"EWSR1-NFATc2 primary tumour n = {len(nfat_primary)}; IB120 shRNA n = {len(ib120_kd)}; "
        f"IB120 empty vector n = {len(ib120_ev)}")
    say(f"  array floor (10th pct, tissue cohorts pooled) = {FLOOR:.4f}; IB120 arm = {FLOOR_IB:.4f}")
    pole_e = sym2entrez.get("POLE")
    pole_hit = by_entrez.get(pole_e)
    say(f"\n  (i) POLE Entrez from the DepMap header = {pole_e}; GPL17811 probeset = "
        f"{pole_hit[0] if pole_hit else None}")
    say(f"      GPL17811 description string, verbatim: \"{pole_hit[1] if pole_hit else None}\"")
    desc_l = (pole_hit[1] if pole_hit else "").lower()
    g0_i = bool(pole_e == 5426 and pole_hit and "polymerase" in desc_l and "epsilon" in desc_l
                and "subunit 2" not in desc_l and "subunit 3" not in desc_l
                and "subunit 4" not in desc_l and "accessory" not in desc_l)
    say(f"      -> Entrez == 5426 and description names DNA polymerase epsilon (not an accessory "
        f"subunit): {g0_i}")
    pole_t = geo("POLE", cic_primary, nfat_primary)
    pole_k = geo("POLE", ib120_kd, ib120_ev, stats=False)
    say(f"  (ii) reproduction: tissue {pole_t['delta']:+.4f} vs Sim 47 {SIM47_POLE_TISSUE:+.4f} "
        f"(|diff| {abs(pole_t['delta'] - SIM47_POLE_TISSUE):.4f}); IB120 {pole_k['delta']:+.4f} "
        f"vs {SIM47_POLE_IB120:+.4f} (|diff| {abs(pole_k['delta'] - SIM47_POLE_IB120):.4f})")
    g0_ii = (abs(pole_t["delta"] - SIM47_POLE_TISSUE) <= 0.001
             and abs(pole_k["delta"] - SIM47_POLE_IB120) <= 0.001)
    hk = [geo(g, cic_primary, nfat_primary) for g in HOUSEKEEPING]
    hk_movers = [r["symbol"] for r in hk if r["measurable"] and abs(r["delta"]) > MOVE_BAR]
    say("  (iii) housekeeping: " + ", ".join(
        f"{r['symbol']} {r['delta']:+.4f}" for r in hk if r["measurable"]))
    g0_iii = len(hk_movers) <= 1
    say(f"      movers > {MOVE_BAR}: {hk_movers} -> {'PASS' if g0_iii else 'FAIL'}")
    g0 = g0_i and g0_ii and g0_iii
    say(f"  **`K-49-G0` = {'PASS' if g0 else 'FAIL'}**  (i) {g0_i}  (ii) {g0_ii}  (iii) {g0_iii}")
    verdict["arms"]["G0"] = {"pass": bool(g0), "i_identity": g0_i, "ii_reproduction": g0_ii,
                             "iii_housekeeping": g0_iii, "pole_entrez": pole_e,
                             "pole_probeset": pole_hit[0] if pole_hit else None,
                             "pole_desc": pole_hit[1] if pole_hit else None,
                             "floor_tissue": FLOOR, "floor_ib120": FLOOR_IB,
                             "housekeeping": {r["symbol"]: round(r["delta"], 4) for r in hk
                                              if r["measurable"]}}
    if not g0_i:
        say("  *** (i) FAILED: the item is VOID.  Nothing below is reported as a POLE result. ***")
        _write(verdict, per_gene_rows)
        return 1

    # ================================================================== ARM A -- tissue
    say("\n" + "=" * 96)
    say("## 2. ARM A -- is the TISSUE elevation POLE-specific?  (`K-49-A1`)")
    say("   14 CIC-DUX4 primary tumours (14 patients) vs 7 EWSR1-NFATc2 primary tumours (7),")
    say("   GSE60740 / GPL17811 array.  Estimator: difference of medians, no pseudocount.")
    say("=" * 96)

    def table_geo(genes, ga, gb, label, stats=True):
        rows = []
        say(f"\n  {label}")
        say("  | gene | probeset | A median | B median | **Delta** | A min..max | B min..max | "
            "A at/below floor | Cliff d | MWU p |")
        say("  |---|---|---|---|---|---|---|---|---|---|")
        for g in genes:
            r = geo(g, ga, gb, stats)
            if not r["measurable"]:
                say(f"  | *{g}* | NO PROBESET ON GPL17811 -- not measurable, never zero |||||||||")
                rows.append(r)
                continue
            a = expr_geo.loc[r["probeset"], ga].astype(float).values
            r["a_at_floor"] = int((a <= FLOOR).sum())
            cl = f"{r['cliff']:+.4f}" if "cliff" in r else "n/a"
            mp = f"{r['mwu_p']:.3g}" if r.get("mwu_p") is not None else "n/a"
            say(f"  | *{g}* | `{r['probeset']}` | {r['med_a']:.4f} | {r['med_b']:.4f} | "
                f"**{r['delta']:+.4f}** | {r['a_min']:.4f}..{r['a_max']:.4f} | "
                f"{r['b_min']:.4f}..{r['b_max']:.4f} | {r['a_at_floor']}/{r['a_n']} | {cl} | {mp} |")
            rows.append(r)
            per_gene_rows.append({"arm": label[:40], "gene": g, "delta": round(r["delta"], 4),
                                  "med_a": round(r["med_a"], 4), "med_b": round(r["med_b"], 4)})
        return rows

    panel_t = table_geo(REPL_PANEL, cic_primary, nfat_primary,
                        "A(i) replication / S-phase panel, tissue (CIC-DUX4 vs EWSR1-NFATc2)")
    pm = [r["delta"] for r in panel_t if r["measurable"]]
    panel_med_t = float(np.median(pm))
    excess_t = pole_t["delta"] - panel_med_t
    n_panel_ge_pole = sum(1 for d in pm if d >= pole_t["delta"])
    say(f"\n  POLE Delta {pole_t['delta']:+.4f}; panel median Delta {panel_med_t:+.4f} "
        f"(n measurable = {len(pm)}/20; panel min {min(pm):+.4f}, max {max(pm):+.4f})")
    say(f"  **panel excess = {excess_t:+.4f}** (bar > +{EXCESS_BAR}); panel genes with Delta >= "
        f"POLE's: {n_panel_ge_pole} of {len(pm)}")
    a1 = "SURVIVES_pole_specific_beyond_programme" if excess_t > EXCESS_BAR else \
         "KILLED_programme_level_not_pole_specific"
    say(f"  **`K-49-A1` outcome = `{a1}`**")

    panel_k = table_geo(REPL_PANEL, ib120_kd, ib120_ev,
                        "A(ii) the same panel in the IB120 knockdown arm (shRNA vs empty vector) "
                        "-- NEW genes in this arm", stats=False)
    pk = [r["delta"] for r in panel_k if r["measurable"]]
    panel_med_k = float(np.median(pk))
    say(f"\n  IB120: POLE {pole_k['delta']:+.4f}; panel median {panel_med_k:+.4f}; POLE minus panel "
        f"= {pole_k['delta'] - panel_med_k:+.4f}  (1 line, 1 patient; carried POLE figure, new "
        f"panel read)")

    ddr_t = table_geo(DDR_PANEL, cic_primary, nfat_primary,
                      "A(iii) DDR / alkylator-determinant panel, tissue -- DESCRIPTIVE, no "
                      "criterion except SLFN11")
    ferro_t = table_geo(FERRO_PANEL, cic_primary, nfat_primary,
                        "A(iv) ferroptosis / HSP90 / NRF2 panel, tissue -- DESCRIPTIVE")
    ddr_k = table_geo(["SLFN11", "CCNE1", "CDKN1A", "MGMT", "ALDH1A1", "ALDH3A1", "ACSL4",
                       "GPX4", "HMOX1", "NFE2L2"], ib120_kd, ib120_ev,
                      "A(v) selected genes in the IB120 knockdown arm -- DESCRIPTIVE", stats=False)

    slfn = next(r for r in ddr_t if r["symbol"] == "SLFN11")
    if slfn["measurable"]:
        s1_low = slfn["med_a"] <= FLOOR + 1.0
        say(f"\n  `K-49-S1`: SLFN11 CIC median {slfn['med_a']:.4f}; floor {FLOOR:.4f}; floor + 1.0 = "
            f"{FLOOR + 1.0:.4f}; at/below floor in {slfn['a_at_floor']}/{slfn['a_n']} tumours; "
            f"comparator median {slfn['med_b']:.4f}")
        s1 = ("CONFIRMED_LOW_in_tissue" if s1_low else
              "NOT_CONFIRMED_above_floor_AMBIGUOUS_infiltrate_cannot_be_excluded")
    else:
        s1 = "NOT_MEASURABLE_no_probeset"
    say(f"  **`K-49-S1` outcome = `{s1}`**")
    verdict["arms"]["A"] = {
        "K-49-A1": a1, "pole_delta": round(pole_t["delta"], 4),
        "pole_cic_median": round(pole_t["med_a"], 4), "pole_cmp_median": round(pole_t["med_b"], 4),
        "panel_median_delta": round(panel_med_t, 4), "panel_excess": round(excess_t, 4),
        "panel_n": len(pm), "panel_min": round(min(pm), 4), "panel_max": round(max(pm), 4),
        "panel_genes_ge_pole": n_panel_ge_pole,
        "panel": {r["symbol"]: round(r["delta"], 4) for r in panel_t if r["measurable"]},
        "ib120_pole": round(pole_k["delta"], 4), "ib120_panel_median": round(panel_med_k, 4),
        "ib120_panel": {r["symbol"]: round(r["delta"], 4) for r in panel_k if r["measurable"]},
        "ddr_tissue": {r["symbol"]: round(r["delta"], 4) for r in ddr_t if r["measurable"]},
        "ferro_tissue": {r["symbol"]: round(r["delta"], 4) for r in ferro_t if r["measurable"]},
        "ib120_selected": {r["symbol"]: round(r["delta"], 4) for r in ddr_k if r["measurable"]},
        "K-49-S1": s1,
        "slfn11": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in slfn.items()
                   if k in ("med_a", "med_b", "delta", "a_min", "a_max", "a_at_floor", "a_n")},
        "n_cic": len(cic_primary), "n_cmp": len(nfat_primary)}

    # ================================================================== ARM B -- DepMap lines
    say("\n" + "=" * 96)
    say("## 3. ARM B -- change the comparator to EWING: DepMap 24Q4 EXPRESSION (`K-49-B1`)")
    say("=" * 96)
    model = pd.read_csv(MODEL_CSV)
    lab_ew = model.loc[model["OncotreeSubtype"] == EWING_SUBTYPE, "ModelID"].tolist()
    lab_cic = model.loc[model["OncotreeSubtype"] == CIC_SUBTYPE, "ModelID"].tolist()
    expr_dm = pd.read_csv(EXPR_CSV, usecols=[first_col] + list(sym2col.values()))
    expr_dm = expr_dm.rename(columns={first_col: "ModelID",
                                      **{v: k for k, v in sym2col.items()}}).set_index("ModelID")
    ew_x = [m for m in lab_ew if m in expr_dm.index]
    cic_x = [m for m in lab_cic if m in expr_dm.index]
    name_of = dict(zip(model["ModelID"], model["StrippedCellLineName"]))
    pat_of = dict(zip(model["ModelID"], model["PatientID"]))
    rrid_of = dict(zip(model["ModelID"], model["RRID"])) if "RRID" in model.columns else {}
    lineage_of = dict(zip(model["ModelID"], model["OncotreeLineage"]))
    chdr = pd.read_csv(CRISPR_CSV, nrows=0)
    cfirst = chdr.columns[0]
    csym2col = {}
    for col in chdr.columns[1:]:
        sym = col.split(" (")[0]
        if sym in CRISPR_GENES and sym not in csym2col:
            csym2col[sym] = col
    crispr = pd.read_csv(CRISPR_CSV, usecols=[cfirst] + list(csym2col.values()))
    crispr = crispr.rename(columns={cfirst: "ModelID",
                                    **{v: k for k, v in csym2col.items()}}).set_index("ModelID")
    ew_c = [m for m in lab_ew if m in crispr.index]
    cic_c = [m for m in lab_cic if m in crispr.index]
    say(f"  labelling resource (ADR-0032): DepMap 24Q4 Model.csv `OncotreeSubtype`")
    say("  | branch | labelled | in EXPRESSION | in CRISPR | n_both | n_patients (expression) |")
    say("  |---|---|---|---|---|---|")
    for nm, lab, xs, cs in ((EWING_SUBTYPE, lab_ew, ew_x, ew_c), (CIC_SUBTYPE, lab_cic, cic_x, cic_c)):
        say(f"  | `{nm}` | {len(lab)} | {len(xs)} | {len(cs)} | **{len(set(xs) & set(cs))}** | "
            f"**{len({pat_of.get(m) for m in xs})}** |")
    for m in cic_x:
        say(f"    {m}  {name_of.get(m, '?'):<14} RRID {rrid_of.get(m, '?')}  PatientID {pat_of.get(m)}")
    cic_names = [name_of.get(m, m) for m in cic_x]
    te = [m for m in cic_x if "TE441" in str(name_of.get(m, ""))]

    def dm(gene):
        if gene not in expr_dm.columns:
            return {"gene": gene, "measurable": False}
        allv = expr_dm[gene].dropna().astype(float)
        ev = expr_dm.loc[ew_x, gene].astype(float)
        cv = expr_dm.loc[cic_x, gene].astype(float)
        pct = lambda v: float((allv < v).mean() * 100.0)
        tpm = lambda x: 2.0 ** x - 1.0
        cv_nt = expr_dm.loc[[m for m in cic_x if m not in te], gene].astype(float)
        return {"gene": gene, "measurable": True, "ew_med": float(ev.median()),
                "ew_min": float(ev.min()), "ew_max": float(ev.max()), "ew_n": int(ev.size),
                "cic": {name_of.get(m, m): round(float(expr_dm.loc[m, gene]), 4) for m in cic_x},
                "cic_pct": {name_of.get(m, m): round(pct(float(expr_dm.loc[m, gene])), 1)
                            for m in cic_x},
                "cic_med": float(cv.median()), "delta": float(cv.median() - ev.median()),
                "ratio_pc05": float(np.log2((tpm(cv.median()) + 0.5) / (tpm(ev.median()) + 0.5))),
                "delta_drop_te441t": float(cv_nt.median() - ev.median()),
                "ew_med_pct": pct(float(ev.median())), "cic_med_pct": pct(float(cv.median())),
                "all_q25": float(allv.quantile(0.25)), "all_med": float(allv.median()),
                "n_all": int(allv.size),
                "n_cic_above_ew_med": int((cv > ev.median()).sum()),
                "n_cic_above_ew_max": int((cv > ev.max()).sum()),
                "ew_n_expressed": int((ev >= RNASEQ_EXPRESSED).sum()),
                "ew_n_floor": int((ev <= RNASEQ_FLOOR).sum())}

    def table_dm(genes, label):
        rows = []
        say(f"\n  {label}")
        say(f"  | gene | Ewing med (n={len(ew_x)}) | Ewing min..max | Ewing med pan-cancer pct | "
            f"**the {len(cic_x)} CIC values individually** ({' / '.join(cic_names)}) [pan-cancer pct] | "
            "CIC med | **Delta** | log2((medCIC+0.5)/(medEw+0.5)) on TPM | Delta dropping TE441T | "
            ">Ew med | >Ew MAX |")
        say("  |---|---|---|---|---|---|---|---|---|---|---|")
        for g in genes:
            r = dm(g)
            rows.append(r)
            if not r["measurable"]:
                say(f"  | *{g}* | NOT IN THE MATRIX -- not measurable ||||||||||")
                continue
            vals = " / ".join(f"**{v}** [{r['cic_pct'][k]}]" for k, v in r["cic"].items())
            say(f"  | *{g}* | {r['ew_med']:.4f} | {r['ew_min']:.4f}..{r['ew_max']:.4f} | "
                f"{r['ew_med_pct']:.1f} | {vals} | {r['cic_med']:.4f} | **{r['delta']:+.4f}** | "
                f"{r['ratio_pc05']:+.4f} | {r['delta_drop_te441t']:+.4f} | "
                f"{r['n_cic_above_ew_med']}/{len(cic_x)} | {r['n_cic_above_ew_max']}/{len(cic_x)} |")
            per_gene_rows.append({"arm": "B_depmap", "gene": g, "delta": round(r["delta"], 4),
                                  "med_a": round(r["cic_med"], 4), "med_b": round(r["ew_med"], 4)})
        return rows

    pole_dm = table_dm(["POLE"], "B(i) POLE -- log2(TPM+1), difference of medians")[0]
    panel_dm = table_dm(REPL_PANEL, "B(ii) replication / S-phase panel")
    pdm = [r["delta"] for r in panel_dm if r["measurable"]]
    panel_med_dm = float(np.median(pdm))
    excess_dm = pole_dm["delta"] - panel_med_dm
    say(f"\n  POLE Delta {pole_dm['delta']:+.4f}; panel median {panel_med_dm:+.4f}; "
        f"**panel excess {excess_dm:+.4f}**; POLE Delta dropping TE441T "
        f"{pole_dm['delta_drop_te441t']:+.4f}")
    b1 = ("SURVIVES_elevated_vs_ewing_in_lines" if pole_dm["delta"] >= MOVE_BAR else
          "KILLED_not_elevated_vs_ewing_in_lines")
    say(f"  **`K-49-B1` (DepMap lines) outcome = `{b1}`**  (bar: Delta >= +{MOVE_BAR})")
    hk_dm = table_dm(HOUSEKEEPING, "B(iii) housekeeping control")
    ddr_dm = table_dm(DDR_PANEL, "B(iv) DDR / alkylator-determinant panel -- DESCRIPTIVE")
    ferro_dm = table_dm(FERRO_PANEL, "B(v) ferroptosis / HSP90 / NRF2 panel -- DESCRIPTIVE "
                                     "except ACSL4 (`K-49-E1`)")

    say("\n  B(vi) CRISPR gene effect -- **EWING-PROXY P1; the CIC-DUX4 branch has n = "
        f"{len(cic_c)} in this matrix**")
    say(f"  | gene | median GE ({len(ew_c)} Ewing CRISPR lines, "
        f"{len({pat_of.get(m) for m in ew_c})} patients) | min..max | lines <= {CRISPR_DEP_BAR} | "
        "median GE all lines | n all |")
    say("  |---|---|---|---|---|---|")
    crispr_rows = {}
    for g in CRISPR_GENES:
        if g not in crispr.columns:
            say(f"  | *{g}* | NOT IN THE CRISPR MATRIX -- a resource gap, never a zero |||||")
            continue
        v = crispr.loc[ew_c, g].dropna().astype(float)
        allv = crispr[g].dropna().astype(float)
        crispr_rows[g] = {"ewing_median": round(float(v.median()), 4),
                          "ewing_min": round(float(v.min()), 4),
                          "ewing_max": round(float(v.max()), 4),
                          "ewing_n_dep": int((v <= CRISPR_DEP_BAR).sum()), "ewing_n": int(v.size),
                          "all_median": round(float(allv.median()), 4), "all_n": int(allv.size),
                          "all_frac_dep": round(float((allv <= CRISPR_DEP_BAR).mean()), 4)}
        c = crispr_rows[g]
        say(f"  | *{g}* | **{c['ewing_median']:+.4f}** | {c['ewing_min']:+.4f}..{c['ewing_max']:+.4f} "
            f"| **{c['ewing_n_dep']}/{c['ewing_n']}** | {c['all_median']:+.4f} "
            f"(frac dep {c['all_frac_dep']:.3f}) | {c['all_n']:,} |")

    acsl4 = next(r for r in ferro_dm if r["gene"] == "ACSL4")
    e1_ew = bool(acsl4["ew_med"] >= RNASEQ_EXPRESSED and acsl4["ew_med"] > acsl4["all_q25"])
    e1_cic = bool(acsl4["cic_med"] >= RNASEQ_EXPRESSED and acsl4["cic_med"] > acsl4["all_q25"])
    say(f"\n  `K-49-E1`: ACSL4 pan-cancer Q25 = {acsl4['all_q25']:.4f}, median {acsl4['all_med']:.4f} "
        f"(n = {acsl4['n_all']}).  Ewing median {acsl4['ew_med']:.4f} (pct {acsl4['ew_med_pct']:.1f}; "
        f"expressed in {acsl4['ew_n_expressed']}/{acsl4['ew_n']}); CIC median {acsl4['cic_med']:.4f} "
        f"(pct {acsl4['cic_med_pct']:.1f}); CIC individually {acsl4['cic']}")
    e1 = {"ewing": "SURVIVES_acsl4_transcript_competent" if e1_ew else "KILLED_acsl4_low",
          "cic": "SURVIVES_acsl4_transcript_competent" if e1_cic else "KILLED_acsl4_low"}
    say(f"  **`K-49-E1` outcome: Ewing branch = `{e1['ewing']}`; CIC-DUX4 branch (3 lines / 2 "
        f"patients -- a DIRECTION) = `{e1['cic']}`**")
    say("  *** A transcript being present is NOT ferroptosis sensitivity.  No number here may be")
    say("  quoted as one. ***")

    strip = lambda r: {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}
    verdict["arms"]["B"] = {
        "K-49-B1_lines": b1, "pole": strip(pole_dm), "panel_median_delta": round(panel_med_dm, 4),
        "panel_excess": round(excess_dm, 4),
        "panel": {r["gene"]: round(r["delta"], 4) for r in panel_dm if r["measurable"]},
        "housekeeping": {r["gene"]: round(r["delta"], 4) for r in hk_dm if r["measurable"]},
        "ddr": {r["gene"]: strip(r) for r in ddr_dm if r["measurable"]},
        "ferro": {r["gene"]: strip(r) for r in ferro_dm if r["measurable"]},
        "crispr_ewing_proxy": crispr_rows, "K-49-E1": e1,
        "n_ewing_expr": len(ew_x), "n_ewing_patients": len({pat_of.get(m) for m in ew_x}),
        "n_cic_expr": len(cic_x), "n_cic_patients": len({pat_of.get(m) for m in cic_x}),
        "n_cic_crispr": len(cic_c), "n_ewing_crispr": len(ew_c),
        "cic_lines": {m: {"name": name_of.get(m), "rrid": rrid_of.get(m),
                          "patient": pat_of.get(m)} for m in cic_x}}

    # ---------------------------------------------------------------- ARM B2 -- GSE165032
    say("\n## 3b. ARM B2 -- GSE165032: CIC-DUX4 vs Ewing patient-derived models, RNA-seq counts")
    pdx = pd.read_csv(PDX_COUNTS, sep="\t", index_col=0, compression="gzip")
    pdx.index = [str(i).strip('"') for i in pdx.index]
    cic_cols = [c for c in pdx.columns if "CIC-DUX4" in c]
    ew_cols = [c for c in pdx.columns if "Ewing" in c]
    cpm_pdx = pdx.divide(pdx.sum(axis=0), axis=1) * 1e6
    say(f"  {pdx.shape[0]:,} genes; CIC-DUX4 n = {len(cic_cols)}, Ewing n = {len(ew_cols)}; "
        "**n_patients NOT ESTABLISHED from this file**")

    def f_row(sym):
        if sym not in cpm_pdx.index:
            return None
        a = cpm_pdx.loc[sym, cic_cols].astype(float).values
        b = cpm_pdx.loc[sym, ew_cols].astype(float).values
        ma, mb = float(np.median(a)), float(np.median(b))
        return {"gene": sym, "cic_cpm": [round(float(x), 2) for x in a],
                "ew_cpm": [round(float(x), 2) for x in b],
                "pc1": float(np.log2((ma + 1.0) / (mb + 1.0))),
                "pc05": float(np.log2((ma + 0.5) / (mb + 0.5)))}

    say("  | gene | CIC CPM (4, individually) | Ewing CPM (4, individually) | "
        "**log2((medCIC+1)/(medEw+1))** | pc = +0.5 |")
    say("  |---|---|---|---|---|")
    b2_rows = {}
    for g in ["POLE"] + REPL_PANEL + HOUSEKEEPING + ["SLFN11", "CCNE1", "ACSL4", "GPX4", "ETV4"]:
        r = f_row(g)
        if r is None:
            say(f"  | *{g}* | NOT FOUND -- not measurable ||||")
            continue
        b2_rows[g] = r
        say(f"  | *{g}* | {r['cic_cpm']} | {r['ew_cpm']} | **{r['pc1']:+.4f}** | {r['pc05']:+.4f} |")
    b2_panel = [b2_rows[g]["pc1"] for g in REPL_PANEL if g in b2_rows]
    b2_panel_med = float(np.median(b2_panel))
    b2_pole = b2_rows["POLE"]["pc1"] if "POLE" in b2_rows else float("nan")
    b2 = ("SURVIVES_elevated_vs_ewing_in_models" if b2_pole >= MOVE_BAR else
          "KILLED_not_elevated_vs_ewing_in_models")
    say(f"\n  POLE {b2_pole:+.4f}; panel median {b2_panel_med:+.4f}; excess {b2_pole - b2_panel_med:+.4f}")
    say(f"  **`K-49-B1` (arm B2, GSE165032) outcome = `{b2}`**")
    both = {b1.split("_")[0], b2.split("_")[0]}
    b_overall = ("ELEVATED_VS_EWING_in_both_resources" if both == {"SURVIVES"} else
                 "DEAD_VS_EWING_in_both_resources_comparator_specific" if both == {"KILLED"} else
                 "SPLIT_between_resources")
    say(f"  **`K-49-B1` overall = `{b_overall}`**")
    verdict["arms"]["B2"] = {"K-49-B1_models": b2, "overall": b_overall,
                             "pole_pc1": round(b2_pole, 4), "panel_median_pc1": round(b2_panel_med, 4),
                             "per_gene": {g: {"pc1": round(r["pc1"], 4), "pc05": round(r["pc05"], 4),
                                              "cic_cpm": r["cic_cpm"], "ew_cpm": r["ew_cpm"]}
                                          for g, r in b2_rows.items()},
                             "n_cic": len(cic_cols), "n_ewing": len(ew_cols)}

    # ================================================================== ARM C -- GSE248116
    say("\n" + "=" * 96)
    say("## 4. ARM C -- driver-dependence on a SECOND knockdown provider, GSE248116 (`K-49-C1`)")
    say("   Estimator: log2((CPM_kd + 1)/(CPM_ctrl + 1)); n = 1 vs 1 per contrast; four contrasts")
    say("   listed individually.  ** Prior that K-49-C1 fires ~ 0.90 -- a replication test. **")
    say("=" * 96)
    kd2 = pd.read_csv(KD2_COUNTS, sep="\t", index_col=0, compression="gzip")
    kd2.columns = [c.strip('"').strip("\u201c").strip("\u201d") for c in kd2.columns]
    kd2.index = [str(i).strip('"') for i in kd2.index]
    sym_of = {i: i.split("_", 1)[1] if "_" in i else i for i in kd2.index}
    ensg_of = {i.split("_", 1)[0].split(".")[0]: sym_of[i] for i in kd2.index if "_" in i}
    cpm2 = kd2.divide(kd2.sum(axis=0), axis=1) * 1e6
    PAIRS = [("CDS1/KDQ", "L3_CDS1_CIC_DUX4_KDQ_Rep1", "L3_CDS1_CTRL_Rep1"),
             ("CDS1/KDS", "L3_CDS1_CIC_DUX4_KDS_Rep1", "L3_CDS1_CTRL_Rep1"),
             ("CDS2/KDQ", "L4_CDS2_CIC_DUX4_KDQ_Rep1", "L4_CDS2_CTRL_Rep1"),
             ("CDS2/KDS", "L4_CDS2_CIC_DUX4_KDS_Rep1", "L4_CDS2_CTRL_Rep1")]
    DEG = [("Exp_A", "CDS2_Degrader_Exp_A_100_mM", "CDS2_Degrader_Exp_A_control"),
           ("Exp_B", "CDS2_Degrader_Exp_B_100_mM", "CDS2_Degrader_Exp_B_control")]
    miss = [c for _, a, b in PAIRS + DEG for c in (a, b) if c not in cpm2.columns]
    say(f"  matrix {kd2.shape[0]:,} x {kd2.shape[1]}; columns missing: {miss or 'none'}")

    def e_contrast(symbol, a_col, b_col):
        ids = [i for i in kd2.index if sym_of[i] == symbol]
        if not ids:
            return None
        i = max(ids, key=lambda x: float(kd2.loc[x].sum()))
        ca, cb = float(cpm2.loc[i, a_col]), float(cpm2.loc[i, b_col])
        return {"cpm_a": ca, "cpm_b": cb, "d": float(np.log2((ca + 1.0) / (cb + 1.0)))}

    c_genes = CIC_TARGETS + ["POLE"] + REPL_PANEL + HOUSEKEEPING + ["CCNE1", "SLFN11", "CDKN1A",
                                                                   "ACSL4", "GPX4", "HMOX1"]
    say("\n  | gene | CDS1/KDQ | CDS1/KDS | CDS2/KDQ | CDS2/KDS | **median of 4** | n fell (<-0.5) | "
        "ctrl CPM CDS1 / CDS2 |")
    say("  |---|---|---|---|---|---|---|---|")
    c_table = {}
    for g in c_genes:
        cells = [e_contrast(g, a, b) for _, a, b in PAIRS] if not miss else [None]
        if any(c is None for c in cells):
            say(f"  | *{g}* | NOT FOUND IN GSE248116 -- not measurable, never zero |||||||")
            continue
        ds = [c["d"] for c in cells]
        c_table[g] = {"deltas": [round(x, 4) for x in ds], "median": round(float(np.median(ds)), 4),
                      "n_fell": int(sum(1 for x in ds if x < FALL_BAR)),
                      "ctrl_cpm": [round(cells[0]["cpm_b"], 2), round(cells[2]["cpm_b"], 2)]}
        say(f"  | *{g}* | {ds[0]:+.4f} | {ds[1]:+.4f} | {ds[2]:+.4f} | {ds[3]:+.4f} | "
            f"**{np.median(ds):+.4f}** | {c_table[g]['n_fell']}/4 | "
            f"{cells[0]['cpm_b']:.2f} / {cells[2]['cpm_b']:.2f} |")
    gate_contrasts = sum(1 for k in range(4)
                         if "ETV4" in c_table and "ETV5" in c_table
                         and c_table["ETV4"]["deltas"][k] < FALL_BAR
                         and c_table["ETV5"]["deltas"][k] < FALL_BAR)
    c0 = gate_contrasts >= 3
    say(f"\n  `K-49-C0` ACTION GATE (evaluated FIRST): contrasts with ETV4 AND ETV5 < {FALL_BAR}: "
        f"{gate_contrasts} of 4 -> **{'PASS' if c0 else 'FAIL'}**")
    panel_per_contrast = [float(np.median([c_table[g]["deltas"][k] for g in REPL_PANEL
                                           if g in c_table])) for k in range(4)]
    hk_per_contrast = [float(np.median([c_table[g]["deltas"][k] for g in HOUSEKEEPING
                                        if g in c_table])) for k in range(4)]
    say("  replication-panel median per contrast: " +
        " / ".join(f"{x:+.4f}" for x in panel_per_contrast))
    say("  housekeeping median per contrast:      " +
        " / ".join(f"{x:+.4f}" for x in hk_per_contrast))
    if not c0:
        c1, spec = "GATE_FAILED_no_verdict_either_way", "NOT_EVALUATED"
        pole_minus_panel = []
    elif "POLE" not in c_table:
        c1, spec = "POLE_NOT_MEASURABLE", "NOT_EVALUATED"
        pole_minus_panel = []
    else:
        pole_minus_panel = [c_table["POLE"]["deltas"][k] - panel_per_contrast[k] for k in range(4)]
        c1 = ("KILLED_pole_falls_on_fusion_knockdown_driver_contingent_readout"
              if c_table["POLE"]["n_fell"] >= 3 else "SURVIVES_driver_independence_not_excluded")
        n_spec = sum(1 for x in pole_minus_panel if x < -SPEC_FALL_BAR)
        spec = ("POLE_FALLS_BEYOND_THE_PANEL" if n_spec >= 3 else
                "INDISTINGUISHABLE_FROM_PROLIFERATION_ARREST_in_this_dataset")
        say(f"  POLE falls in **{c_table['POLE']['n_fell']} of 4** contrasts; POLE minus panel per "
            f"contrast: " + " / ".join(f"{x:+.4f}" for x in pole_minus_panel) +
            f"  ({n_spec}/4 beyond -{SPEC_FALL_BAR})")
    say(f"  **`K-49-C1` outcome = `{c1}`**")
    say(f"  **specificity leg = `{spec}`**")
    say("\n  p300 degrader arm (dGBP1, CDS2) -- EXPLORATORY, no criterion")
    say("  | gene | Exp_A | Exp_B | median |")
    say("  |---|---|---|---|")
    deg = {}
    for g in ["ETV4", "POLE", "CCNE1", "MCM2", "PCNA", "MKI67", "ACTB"]:
        cells = [e_contrast(g, a, b) for _, a, b in DEG] if not miss else [None]
        if any(c is None for c in cells):
            continue
        ds = [c["d"] for c in cells]
        deg[g] = [round(x, 4) for x in ds]
        say(f"  | *{g}* | {ds[0]:+.4f} | {ds[1]:+.4f} | **{np.median(ds):+.4f}** |")
    verdict["arms"]["C"] = {"K-49-C0": bool(c0), "gate_contrasts": gate_contrasts,
                            "K-49-C1": c1, "specificity_leg": spec, "per_gene": c_table,
                            "panel_median_per_contrast": [round(x, 4) for x in panel_per_contrast],
                            "housekeeping_median_per_contrast": [round(x, 4) for x in hk_per_contrast],
                            "pole_minus_panel": [round(x, 4) for x in pole_minus_panel],
                            "degrader_exploratory": deg, "n_lines": 2,
                            "n_patients": "NOT ESTABLISHED (GSE248116 carries no patient id)"}

    # ================================================================== ARM P -- GSE279467
    say("\n" + "=" * 96)
    say("## 5. ARM P -- GSE279467: siPOLE vs non-targeting siRNA in NCC-CDS1-X1-C1")
    say("   EXPLORATORY, UNDER NO CRITERION BY DECLARATION.  1 line, 1 patient, n = 2 vs 2.")
    say("   This is a POLE-perturbation series (PMID 40760094), NOT a fusion knockdown.")
    say("=" * 96)
    pk_ = pd.read_csv(POLEKD_COUNTS, sep="\t", index_col=0, compression="gzip")
    pk_.index = [str(i).split(".")[0] for i in pk_.index]
    cpm_p = pk_.divide(pk_.sum(axis=0), axis=1) * 1e6
    sym2ensg = {}
    for e, s in ensg_of.items():
        sym2ensg.setdefault(s, e)
    say(f"  matrix {pk_.shape[0]:,} x {pk_.shape[1]}; columns {list(pk_.columns)}")
    PP = [("rep1", "X1_siPOLE_1", "X1_control_1"), ("rep2", "X1_siPOLE_2", "X1_control_2")]
    p_genes = ["POLE"] + REPL_PANEL + HOUSEKEEPING + ["CDKN1A", "MDM2", "TP53", "CCNE1", "ETV4",
                                                      "ETV5", "SLFN11", "MGMT", "ALDH1A1",
                                                      "ALDH3A1", "ACSL4", "GPX4", "HMOX1",
                                                      "NFE2L2", "SLC7A11"]
    p_table = {}
    say("\n  | gene | ENSG (via GSE248116 row labels) | rep1 | rep2 | ctrl CPM rep1 / rep2 |")
    say("  |---|---|---|---|---|")
    for g in p_genes:
        e = sym2ensg.get(g)
        if e is None or e not in cpm_p.index:
            say(f"  | *{g}* | {e} | NOT MAPPED / NOT FOUND -- not measurable |||")
            continue
        ds = [float(np.log2((float(cpm_p.loc[e, a]) + 1.0) / (float(cpm_p.loc[e, b]) + 1.0)))
              for _, a, b in PP]
        p_table[g] = {"ensg": e, "deltas": [round(x, 4) for x in ds],
                      "ctrl_cpm": [round(float(cpm_p.loc[e, b]), 2) for _, a, b in PP]}
        say(f"  | *{g}* | {e} | {ds[0]:+.4f} | {ds[1]:+.4f} | "
            f"{p_table[g]['ctrl_cpm'][0]:.2f} / {p_table[g]['ctrl_cpm'][1]:.2f} |")
    p_gate = bool("POLE" in p_table and all(x < -1.0 for x in p_table["POLE"]["deltas"]))
    say(f"\n  positive-control gate (POLE falls > 1.0 in both replicates): "
        f"**{'PASS' if p_gate else 'FAIL -- the arm supports nothing'}**")
    if p_table:
        pp = [float(np.median([p_table[g]["deltas"][k] for g in REPL_PANEL if g in p_table]))
              for k in range(2)]
        say("  replication-panel median per replicate: " + " / ".join(f"{x:+.4f}" for x in pp))
    else:
        pp = []
    verdict["arms"]["P"] = {"gate_pass": p_gate, "per_gene": p_table,
                            "panel_median_per_rep": [round(x, 4) for x in pp],
                            "criterion": "NONE -- exploratory by declaration",
                            "n_lines": 1, "n_patients": 1}

    # ================================================================== ARM D -- the bridge
    def bridge(xlsx: Path, tag: str):
        say("\n" + "=" * 96)
        say(f"## ARM {tag} -- does POLE expression predict RESISTANCE to DNA-damaging agents?")
        say(f"   {xlsx.name} x DepMap 24Q4 expression.  rho > 0 = higher POLE, higher IC50.")
        say("=" * 96)
        g = pd.read_excel(xlsx)
        need = ["DRUG_ID", "DRUG_NAME", "PATHWAY_NAME", "SANGER_MODEL_ID", "LN_IC50", "MAX_CONC"]
        if any(c not in g.columns for c in need):
            say(f"  *** ADEQUACY FAILED: columns missing {[c for c in need if c not in g.columns]} ***")
            return {"gate": False}
        g = g[g["SANGER_MODEL_ID"].notna()].copy()
        grp = g.groupby("DRUG_ID")["LN_IC50"]
        g["z"] = (g["LN_IC50"] - grp.transform("mean")) / grp.transform(lambda s: s.std(ddof=0))
        gs = g.groupby("SANGER_MODEL_ID")["z"].median()
        xref = model[["ModelID", "SangerModelID", "OncotreeLineage", "OncotreeSubtype"]].dropna(
            subset=["SangerModelID"])
        xref = xref[xref["ModelID"].isin(expr_dm.index)].drop_duplicates("SangerModelID")
        xref = xref.set_index("SangerModelID")
        joined = [s for s in gs.index if s in xref.index]
        mids = [xref.loc[s, "ModelID"] for s in joined]
        ex = expr_dm.loc[mids]
        pz = (ex[REPL_PANEL] - ex[REPL_PANEL].mean()) / ex[REPL_PANEL].std(ddof=0)
        line = pd.DataFrame({"sanger": joined, "ModelID": mids,
                             "POLE": ex["POLE"].values, "panel": pz.median(axis=1).values,
                             "ACSL4": ex["ACSL4"].values, "GPX4": ex["GPX4"].values,
                             "gs": [float(gs[s]) for s in joined],
                             "lineage": [lineage_of.get(m) for m in mids],
                             "subtype": [xref.loc[s, "OncotreeSubtype"] for s in joined]}
                            ).set_index("sanger")
        n_ew = int((line["subtype"] == EWING_SUBTYPE).sum())
        n_cic = int((line["subtype"] == CIC_SUBTYPE).sum())
        say(f"  lines with BOTH assays (n_both): **{len(line)}**; of these Ewing {n_ew}, "
            f"CIC-DUX4 {n_cic}; heme {int(line['lineage'].isin(HEME_LINEAGES).sum())}")
        say(f"  rho(POLE, panel score) across joined lines = "
            f"{spearmanr(line['POLE'], line['panel']).statistic:+.4f}; rho(POLE, general "
            f"sensitivity) = {spearmanr(line['POLE'], line['gs']).statistic:+.4f}")
        sel = g[g["PATHWAY_NAME"].isin(DRUG_PATHWAYS) & ~g["DRUG_NAME"].isin(EXCLUDED_DRUGS)]
        rows = []
        for (did, dname, pw), sub in sel.groupby(["DRUG_ID", "DRUG_NAME", "PATHWAY_NAME"]):
            frac_above = float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean())
            sub = sub[sub["SANGER_MODEL_ID"].isin(line.index)].drop_duplicates("SANGER_MODEL_ID")
            if len(sub) < 50:
                continue
            L = line.loc[sub["SANGER_MODEL_ID"]]
            y = sub["LN_IC50"].values
            raw = float(spearmanr(L["POLE"].values, y).statistic)
            par = partial_spearman(L["POLE"].values, y, [L["panel"].values, L["gs"].values])
            solid = ~L["lineage"].isin(HEME_LINEAGES).values
            par_solid = (partial_spearman(L["POLE"].values[solid], y[solid],
                                          [L["panel"].values[solid], L["gs"].values[solid]])
                         if solid.sum() >= 50 else float("nan"))
            ewm = (L["subtype"] == EWING_SUBTYPE).values
            rho_ew = (float(spearmanr(L["POLE"].values[ewm], y[ewm]).statistic)
                      if ewm.sum() >= 8 else float("nan"))
            stratum = next((k for k, v in STRATA.items() if dname in v),
                           "ddr_inhibitor" if pw == "Genome integrity" else "other_dna_replication")
            rows.append({"drug_id": int(did), "drug": dname, "pathway": pw, "stratum": stratum,
                         "n": int(len(sub)), "frac_above_max": round(frac_above, 3),
                         "adequate": bool(frac_above < ADEQ_FRAC), "rho_raw": round(raw, 4),
                         "rho_partial": round(par, 4), "rho_partial_solid": round(par_solid, 4),
                         "n_ewing": int(ewm.sum()), "rho_within_ewing_raw": round(rho_ew, 4)})
        rows.sort(key=lambda r: (r["stratum"], r["drug"]))
        say("\n  | drug (DRUG_ID) | stratum | n_both | frac IC50 > max conc | adequate | rho raw | "
            "**rho partial** | rho partial, solid only | n Ewing | rho within Ewing (raw) |")
        say("  |---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            say(f"  | {r['drug']} ({r['drug_id']}) | {r['stratum']} | {r['n']} | "
                f"{r['frac_above_max']:.3f} | {'YES' if r['adequate'] else 'no'} | "
                f"{r['rho_raw']:+.4f} | **{r['rho_partial']:+.4f}** | "
                f"{r['rho_partial_solid']:+.4f} | {r['n_ewing']} | {r['rho_within_ewing_raw']:+.4f} |")
        adq = [r for r in rows if r["adequate"]]
        gate = len(line) >= D0_MIN_LINES and len(adq) >= D0_MIN_AGENTS
        say(f"\n  `K-49-D0` gate ({tag}): n_both {len(line)} >= {D0_MIN_LINES} and adequate agents "
            f"{len(adq)} >= {D0_MIN_AGENTS} -> **{'PASS' if gate else 'FAIL'}**")
        out = {"gate": bool(gate), "n_both": int(len(line)), "n_ewing": n_ew, "n_cic": n_cic,
               "agents": rows, "n_adequate": len(adq), "n_agents": len(rows)}
        if gate:
            vals = [r["rho_partial"] for r in adq]
            med = float(np.median(vals))
            fpos = float(np.mean([v > 0 for v in vals]))
            med_raw = float(np.median([r["rho_raw"] for r in adq]))
            med_solid = float(np.nanmedian([r["rho_partial_solid"] for r in adq]))
            if med >= BRIDGE_SUPPORT and fpos >= 2 / 3:
                d1 = "SUPPORTED_pole_high_predicts_resistance"
            elif med <= 0:
                d1 = "UNSUPPORTED_pole_high_does_not_predict_resistance"
            else:
                d1 = "INDETERMINATE"
            say(f"  adequate agents: median partial rho **{med:+.4f}** (raw {med_raw:+.4f}; "
                f"solid-only partial {med_solid:+.4f}); fraction > 0 = {fpos:.3f}")
            say("  strata (adequate agents, median partial rho): " + "; ".join(
                f"{k} {np.median([r['rho_partial'] for r in adq if r['stratum'] == k]):+.4f} "
                f"(n={sum(1 for r in adq if r['stratum'] == k)})"
                for k in sorted({r['stratum'] for r in adq})))
            say(f"  **bridge outcome ({tag}) = `{d1}`**")
            out.update({"outcome": d1, "median_partial": round(med, 4),
                        "median_raw": round(med_raw, 4), "median_partial_solid": round(med_solid, 4),
                        "frac_positive": round(fpos, 4)})
        else:
            out["outcome"] = "GATE_FAILED_no_verdict"
        # ---- HSP90 inhibitors: the readout that exists
        say(f"\n  HSP90 inhibitors in {xlsx.name} -- DESCRIPTIVE, no criterion.  z = per-drug z of "
            "LN_IC50 (negative = more sensitive than the average line).")
        say("  | drug (DRUG_ID) | n_both | frac > max conc | Ewing n | Ewing median z | all-line "
            "median z | CIC-DUX4 lines (z) | rho(ACSL4, LN_IC50) partial on general sensitivity | "
            "rho(GPX4, LN_IC50) partial |")
        say("  |---|---|---|---|---|---|---|---|---|")
        hrows = []
        for (did, dname), sub in g[g["DRUG_NAME"].isin(HSP90I)].groupby(["DRUG_ID", "DRUG_NAME"]):
            frac_above = float((sub["LN_IC50"] > np.log(sub["MAX_CONC"])).mean())
            sub = sub[sub["SANGER_MODEL_ID"].isin(line.index)].drop_duplicates("SANGER_MODEL_ID")
            if len(sub) < 50:
                continue
            L = line.loc[sub["SANGER_MODEL_ID"]]
            ewm = (L["subtype"] == EWING_SUBTYPE).values
            cim = (L["subtype"] == CIC_SUBTYPE).values
            z = sub["z"].values
            r_a = partial_spearman(L["ACSL4"].values, sub["LN_IC50"].values, [L["gs"].values])
            r_g = partial_spearman(L["GPX4"].values, sub["LN_IC50"].values, [L["gs"].values])
            cz = {name_of.get(m, m): round(float(zz), 3)
                  for m, zz in zip(L["ModelID"].values[cim], z[cim])}
            hr = {"drug_id": int(did), "drug": dname, "n": int(len(sub)),
                  "frac_above_max": round(frac_above, 3), "n_ewing": int(ewm.sum()),
                  "ewing_median_z": round(float(np.median(z[ewm])), 4) if ewm.sum() else None,
                  "all_median_z": round(float(np.median(z)), 4), "cic_z": cz,
                  "rho_acsl4_partial": round(r_a, 4), "rho_gpx4_partial": round(r_g, 4)}
            hrows.append(hr)
            say(f"  | {dname} ({hr['drug_id']}) | {hr['n']} | {hr['frac_above_max']:.3f} | "
                f"{hr['n_ewing']} | {hr['ewing_median_z']} | {hr['all_median_z']:+.4f} | "
                f"{cz or 'none screened'} | {hr['rho_acsl4_partial']:+.4f} | "
                f"{hr['rho_gpx4_partial']:+.4f} |")
        out["hsp90"] = hrows
        # ---- inventory of backbone agents by name
        names = sorted(set(g["DRUG_NAME"].dropna()))
        low = {x: x.lower() for x in names}
        inv = {kw: [x for x in names if kw in low[x]]
               for kw in ["doxorubicin", "etoposide", "ifosfamide", "cyclophosphamide",
                          "vincristine", "rsl3", "ml162", "ml210", "erastin", "fin56"]}
        say(f"\n  inventory in {xlsx.name} (names only): " +
            "; ".join(f"{k}: {v or 'ABSENT'}" for k, v in inv.items()))
        out["inventory"] = inv
        out["n_unique_drugs"] = int(g["DRUG_NAME"].nunique())
        return out

    verdict["arms"]["D"] = bridge(GDSC2_XLSX, "D (GDSC2 -- the pre-registered arm, K-49-D1)")
    verdict["arms"]["D2"] = bridge(GDSC1_XLSX, "D2 (GDSC1 -- SECONDARY, not part of K-49-D1)")

    _write(verdict, per_gene_rows)
    say("\n## VERDICTS")
    say(f"  K-49-G0 {'PASS' if g0 else 'FAIL'} | K-49-A1 {a1} | K-49-B1 lines {b1} / models {b2} / "
        f"overall {b_overall} | K-49-C0 {'PASS' if c0 else 'FAIL'} | K-49-C1 {c1} | spec {spec} | "
        f"K-49-S1 {s1} | K-49-D1 {verdict['arms']['D'].get('outcome')} | D2 "
        f"{verdict['arms']['D2'].get('outcome')} | K-49-E1 {e1}")
    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")
    return 0


def _write(verdict, per_gene_rows):
    (HERE / "sim49_verdict.json").write_text(json.dumps(verdict, indent=1, default=str) + "\n")
    if per_gene_rows:
        pd.DataFrame(per_gene_rows).to_csv(HERE / "sim49_per_gene.csv", index=False)
    (HERE / "run_log.txt").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    sys.exit(main())
