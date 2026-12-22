#!/usr/bin/env python
"""
Sim 21 — L-V34-NLRC5 night 1: knock NLRC5 down and see WHICH PART of the MHC-I program collapses.

NIGHT 6 (2026-12-22). Nightly research lane. Research simulation only — NOT medical advice,
NOT a diagnosis, NOT a testing or treatment recommendation.

----------------------------------------------------------------------------------------------
THE EXPERIMENT THE REGISTER NAMED, RUN
----------------------------------------------------------------------------------------------
`leads-register.md` (night 5) states the move verbatim:

    "Knock NLRC5 down and see whether the TAP1/PSMB9 arm collapses while HLA-B does not.
     The experiment is named and the prediction is directional ... separates the direct PRC2 arm
     from the indirect transactivator arm — the mechanism question Sim 17 opened and did not close."

Sim 17 found that tazemetostat raises HLA-B AND the whole peptide-loading module (TAP1, TAP2,
PSMB8/9, NLRC5), and inferred — from A673 peak calls showing no H3K27me3 on the machinery — that
the machinery arm must be INDIRECT, most likely via NLRC5, the class-I transactivator.

THE PREDICTION UNDER TEST: if the machinery arm is indirect via NLRC5, then removing NLRC5 should
collapse TAP1/PSMB9 while leaving HLA-B comparatively intact (HLA-B being additionally and
directly PRC2-controlled).

!! IMPORTANT, AND IT CHANGES THE PRIOR: Sim 20, run EARLIER TONIGHT on 18 Ewing lines, found that
TAP1 (3.30x), PSMB8 (3.14x) and PSMB9 (4.00x) DO carry H3K27me3 enrichment, including in A673
itself. Night 5's "the machinery carries no H3K27me3" rested on binary peak calls. So the
"indirect via NLRC5" inference is ALREADY WEAKENED before this sim runs, and that is recorded
here rather than discovered afterwards.

----------------------------------------------------------------------------------------------
TRANSFER DISTANCE — STATED UP FRONT, NOT BURIED
----------------------------------------------------------------------------------------------
No NLRC5 perturbation exists in any round-cell sarcoma model in GEO (searched: GEO DataSets for
NLRC5 + knockdown/knockout/siRNA/shRNA/CRISPR, Homo sapiens, gse — 4 series; and NLRC5 + Homo
sapiens + gse — 15 series; NONE is a sarcoma). The two usable human perturbations are:

  GSE202852 — EndoC-betaH1 human pancreatic beta-cells, siNLRC5 vs siCT, +/- IFNa, 8h/24h, n=48.
              LOSS of function. This is the primary dataset.
  GSE22064  — Jurkat T cells stably expressing GFP / NLRC5-WT / Walker A / Walker B / Walker AB.
              GAIN of function, with nucleotide-binding-dead mutants as the inactive comparators.
              OPPOSITE DIRECTION — a genuine independent axis.

Both are **P4 / pathway-only** on the docs/10 Directness ladder with respect to this case: the
claim being tested is about the WIRING of the MHC-I program (is TAP1 downstream of NLRC5?), which
is cell-type-general, NOT about sarcoma biology. A result here constrains the mechanism; it does
NOT establish anything about this tumour. Said once here and again in RESULTS.md.

----------------------------------------------------------------------------------------------
PRE-REGISTERED KILL CRITERIA — fixed BEFORE first execution, evaluated in this order
----------------------------------------------------------------------------------------------
K-R0  KNOCKDOWN CONTROL, EVALUATED FIRST. NLRC5 itself must be measurably reduced in siNLRC5 vs
      siCT (paired, median log2FC < -0.5 and p < 0.05). If the knockdown did not work, nothing
      downstream is interpretable and the sim is NOT TESTABLE. Branch order is deliberate
      (ADR-0021 discipline: assay adequacy outranks significance).

K-R1  THE SEPARATION TEST (the main event). The register's prediction requires that the machinery
      (TAP1, PSMB9, and the loading module) is MORE NLRC5-dependent than HLA-B.
      FIRES IF: HLA-B falls as much as, or more than, the machinery on NLRC5 knockdown.
      A fire means the "indirect via NLRC5" split does NOT separate the two arms — i.e. NLRC5
      sits upstream of the whole program including HLA-B, and the lead's framing is wrong.

K-R2  SPECIFICITY / GLOBAL-COLLAPSE CONTROL. If NLRC5 knockdown moves a matched set of unrelated
      housekeeping genes as much as the MHC-I module, the effect is not specific and nothing can
      be attributed to NLRC5 transactivation.
      FIRES IF: the MHC-I module's median |log2FC| is not greater than the housekeeping set's.

K-R3  DIRECTION-INDEPENDENCE. GSE22064 (gain of function) must agree with GSE202852 (loss of
      function) on WHICH genes are NLRC5-responsive. FIRES IF the two datasets disagree in
      direction on the class-I genes, which would mean one of them is not measuring NLRC5 biology.

K-R4  IFN CONFOUND. NLRC5 is itself interferon-inducible. If the NLRC5 dependence of the module is
      visible ONLY in the IFNa-treated arm and not at baseline, then what is being measured is the
      IFN response, not a constitutive NLRC5 requirement. Reported either way; it qualifies the
      claim rather than killing it.
"""
import gzip
import io
import json
import re
import tarfile
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(parents=True, exist_ok=True)
ACCESS_DATE = "2026-12-22"

CLASS_I = ["HLA-A", "HLA-B", "HLA-C"]
MACHINERY = ["TAP1", "TAP2", "PSMB8", "PSMB9", "B2M", "TAPBP"]
MODULE = CLASS_I + MACHINERY + ["HLA-E", "NLRC5"]
HOUSEKEEPING = ["ACTB", "GAPDH", "RPL13A", "TBP", "PPIA", "HPRT1", "B4GALT1", "UBC",
                "SDHA", "YWHAZ"]
IFN_GENES = ["IFIT1", "IFIT3", "MX1", "OAS1", "ISG15", "STAT1", "IRF1"]


def load_gse202852():
    f = DATA / "GSE202852_processed_data.tsv.gz"
    if not f.exists():
        url = ("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE202nnn/GSE202852/suppl/"
               "GSE202852_processed_data.tsv.gz")
        print(f"  downloading {url}")
        r = requests.get(url, timeout=300)
        r.raise_for_status()
        f.write_bytes(r.content)
    with gzip.open(f, "rt") as fh:
        df = pd.read_csv(fh, sep="\t")
    df = df[df["gene_type"] == "protein_coding"]
    df = df.set_index("gene_name")
    return df


def main():
    print("=" * 94)
    print("Sim 21 — L-V34-NLRC5: which part of the MHC-I program needs NLRC5?")
    print(f"access date {ACCESS_DATE} · GSE202852 (loss) + GSE22064 (gain)")
    print("TRANSFER: both datasets are NON-SARCOMA. P4 pathway-only w.r.t. this case. The claim")
    print("under test is the WIRING of the MHC-I program, not sarcoma biology.")
    print("Research simulation only — not medical advice, not a diagnosis.")
    print("=" * 94)

    print("\n[1] GSE202852 — EndoC-betaH1, siNLRC5 vs siCT, +/- IFNa")
    df = load_gse202852()
    cols = [c for c in df.columns if re.match(r"^(NT|IFN)-\d+h-si(CT|NLRC5)-exp\d+$", c)]
    print(f"    {df.shape[0]} protein-coding genes · {len(cols)} perturbation columns")

    pairs = []
    for c in cols:
        m = re.match(r"^(NT|IFN)-(\d+h)-si(CT|NLRC5)-(exp\d+)$", c)
        if m and m.group(3) == "NLRC5":
            ctl = f"{m.group(1)}-{m.group(2)}-siCT-{m.group(4)}"
            if ctl in df.columns:
                pairs.append({"kd": c, "ct": ctl, "ifn": m.group(1), "time": m.group(2),
                              "exp": m.group(4)})
    print(f"    {len(pairs)} matched siNLRC5/siCT pairs "
          f"({sum(1 for p in pairs if p['ifn'] == 'IFN')} IFN, "
          f"{sum(1 for p in pairs if p['ifn'] == 'NT')} untreated)")

    PSEUDO = 1.0

    def lfc(gene, subset=None):
        if gene not in df.index:
            return None
        row = df.loc[gene]
        if isinstance(row, pd.DataFrame):
            row = row.iloc[0]
        vals = []
        for p in pairs:
            if subset and p["ifn"] != subset:
                continue
            a, b = float(row[p["kd"]]), float(row[p["ct"]])
            vals.append(np.log2((a + PSEUDO) / (b + PSEUDO)))
        return np.array(vals) if vals else None

    # ===================================================== K-R0 knockdown control
    print("\n" + "=" * 94)
    print("[K-R0] KNOCKDOWN CONTROL — evaluated FIRST, gates everything below")
    print("=" * 94)
    n5 = lfc("NLRC5")
    if n5 is None:
        print("  NLRC5 not in matrix — NOT TESTABLE")
        return
    p0 = stats.wilcoxon(n5).pvalue
    med0 = float(np.median(n5))
    k_r0 = (med0 < -0.5) and (p0 < 0.05)
    print(f"  NLRC5 log2FC (siNLRC5/siCT), n = {len(n5)} pairs: median {med0:+.3f}, "
          f"Wilcoxon p = {p0:.3g}")
    print(f"  per-condition: IFN median {np.median(lfc('NLRC5','IFN')):+.3f} · "
          f"NT median {np.median(lfc('NLRC5','NT')):+.3f}")
    print(f"  ==> K-R0 {'PASSES — knockdown is real' if k_r0 else 'FAILS — NOT TESTABLE'}")
    if not k_r0:
        (DATA / "sim21_verdict.json").write_text(json.dumps(
            {"K-R0": "FAIL", "verdict": "NOT TESTABLE", "nlrc5_median_lfc": med0}, indent=1))
        return

    # ===================================================== the module response
    print("\n" + "=" * 94)
    print("[MAIN] NLRC5-dependence of each module member (all pairs, and split by IFN)")
    print("=" * 94)
    print(f"  {'gene':8s} {'all':>9s} {'IFN':>9s} {'NT':>9s} {'p(all)':>10s}  interpretation")
    table = {}
    for g in MODULE:
        v = lfc(g)
        if v is None:
            print(f"  {g:8s} {'absent':>9s}")
            continue
        vi, vn = lfc(g, "IFN"), lfc(g, "NT")
        p = stats.wilcoxon(v).pvalue
        table[g] = {"all": float(np.median(v)), "IFN": float(np.median(vi)),
                    "NT": float(np.median(vn)), "p": float(p), "n": int(len(v))}
        tag = "DOWN on KD" if np.median(v) < -0.3 else ("up" if np.median(v) > 0.3 else "flat")
        print(f"  {g:8s} {np.median(v):+9.3f} {np.median(vi):+9.3f} {np.median(vn):+9.3f} "
              f"{p:10.3g}  {tag}")

    print(f"\n  {'housekeeping':8s}")
    hk_med = []
    for g in HOUSEKEEPING:
        v = lfc(g)
        if v is None:
            continue
        hk_med.append(float(np.median(v)))
        print(f"  {g:8s} {np.median(v):+9.3f}")

    # ===================================================== K-R1 the separation test
    print("\n" + "=" * 94)
    print("[K-R1] THE SEPARATION TEST — is the MACHINERY more NLRC5-dependent than HLA-B?")
    print("=" * 94)
    hlab = table.get("HLA-B", {}).get("all")
    mach = [table[g]["all"] for g in MACHINERY if g in table]
    mach_med = float(np.median(mach)) if mach else float("nan")
    ci = [table[g]["all"] for g in CLASS_I if g in table]
    print(f"  HLA-B               log2FC {hlab:+.3f}")
    print(f"  machinery median    log2FC {mach_med:+.3f}  "
          f"({', '.join(f'{g} {table[g]['all']:+.2f}' for g in MACHINERY if g in table)})")
    print(f"  class-I median      log2FC {np.median(ci):+.3f}")
    # the prediction: machinery falls MORE (more negative) than HLA-B
    k_r1 = not (mach_med < hlab - 0.1)
    print(f"\n  PREDICTION: machinery should fall MORE than HLA-B "
          f"(machinery {mach_med:+.3f} < HLA-B {hlab:+.3f} - 0.1?)")
    print(f"  ==> K-R1 {'FIRES — the two arms do NOT separate this way' if k_r1 else 'does NOT fire'}")

    # ===================================================== K-R2 specificity
    print("\n" + "=" * 94)
    print("[K-R2] SPECIFICITY / GLOBAL-COLLAPSE CONTROL")
    print("=" * 94)
    mod_abs = float(np.median([abs(table[g]["all"]) for g in MODULE if g in table]))
    hk_abs = float(np.median([abs(x) for x in hk_med])) if hk_med else float("nan")
    print(f"  MHC-I module median |log2FC|  {mod_abs:.3f}")
    print(f"  housekeeping  median |log2FC|  {hk_abs:.3f}")
    k_r2 = not (mod_abs > hk_abs)
    print(f"  ==> K-R2 {'FIRES — effect is not module-specific' if k_r2 else 'does NOT fire'}")

    # ===================================================== K-R4 IFN confound
    print("\n" + "=" * 94)
    print("[K-R4] IFN CONFOUND — is NLRC5-dependence constitutive, or only under IFNa?")
    print("=" * 94)
    print(f"  {'gene':8s} {'IFN arm':>10s} {'NT arm':>10s}   constitutive?")
    const = []
    for g in CLASS_I + ["TAP1", "PSMB9", "B2M"]:
        if g not in table:
            continue
        isc = table[g]["NT"] < -0.3
        const.append(isc)
        print(f"  {g:8s} {table[g]['IFN']:+10.3f} {table[g]['NT']:+10.3f}   "
              f"{'YES' if isc else 'no — IFN-dependent'}")
    k_r4_ifn_only = (sum(const) == 0)
    print(f"  ==> {'IFN-ONLY: the dependence is NOT constitutive' if k_r4_ifn_only else 'constitutive dependence present in the untreated arm'}")

    # ===================================================== K-R3 gain of function
    print("\n" + "=" * 94)
    print("[K-R3] DIRECTION-INDEPENDENCE — GSE22064, NLRC5 GAIN of function (Jurkat)")
    print("=" * 94)
    g22 = run_gse22064()
    k_r3 = None
    if g22:
        print(f"  {'gene':8s} {'active-inactive log2':>22s}")
        for g in CLASS_I + ["TAP1", "PSMB9", "B2M", "NLRC5"]:
            if g in g22:
                print(f"  {g:8s} {g22[g]:+22.3f}")
        ci_gain = [g22[g] for g in CLASS_I if g in g22]
        ci_loss = [table[g]["all"] for g in CLASS_I if g in table]
        agree = (np.median(ci_gain) > 0) and (np.median(ci_loss) < 0)
        k_r3 = not agree
        print(f"\n  class-I: gain-of-function median {np.median(ci_gain):+.3f} (expect > 0), "
              f"loss-of-function median {np.median(ci_loss):+.3f} (expect < 0)")
        print(f"  ==> K-R3 {'FIRES — the two directions DISAGREE' if k_r3 else 'does NOT fire — both directions agree'}")
    else:
        print("  GSE22064 could not be processed — K-R3 NOT EVALUABLE (recorded, not guessed)")

    verdict = {
        "access_date": ACCESS_DATE,
        "datasets": {"loss": "GSE202852 (EndoC-betaH1, n=48)",
                     "gain": "GSE22064 (Jurkat, n=5)"},
        "transfer": "P4 pathway-only w.r.t. this case; neither dataset is a sarcoma",
        "K-R0_knockdown_control": {"passed": True, "nlrc5_median_lfc": med0, "p": float(p0)},
        "K-R1_separation": {"fired": bool(k_r1), "hla_b": hlab, "machinery_median": mach_med},
        "K-R2_specificity": {"fired": bool(k_r2), "module_abs": mod_abs, "housekeeping_abs": hk_abs},
        "K-R3_direction": (None if k_r3 is None else bool(k_r3)),
        "K-R4_ifn_only": bool(k_r4_ifn_only),
        "module_table": table,
        "gse22064": g22,
    }
    (DATA / "sim21_verdict.json").write_text(json.dumps(verdict, indent=1))

    print("\n" + "=" * 94)
    print("SUMMARY")
    print("=" * 94)
    print(f"  K-R0 knockdown control .. PASS")
    print(f"  K-R1 separation ......... {'FIRED' if k_r1 else 'did not fire'}")
    print(f"  K-R2 specificity ........ {'FIRED' if k_r2 else 'did not fire'}")
    print(f"  K-R3 direction .......... {k_r3}")
    print(f"  K-R4 IFN-only ........... {k_r4_ifn_only}")
    print("\n  Research simulation / hypothesis generation only. Not medical advice.")


def run_gse22064():
    """NLRC5 gain of function in Jurkat: active (WT, Walker B) vs inactive (GFP, Walker A, AB)."""
    tar = DATA / "GSE22064_RAW.tar"
    if not tar.exists():
        url = ("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE22nnn/GSE22064/suppl/"
               "GSE22064_RAW.tar")
        try:
            print(f"  downloading {url}")
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            tar.write_bytes(r.content)
        except Exception as e:
            print(f"  GSE22064 download failed: {type(e).__name__} {str(e)[:70]}")
            return None
    # GPL6244 = Affy Gene ST. The RAW tar holds CEL files, which need a normaliser we do not have.
    # Use the GEO sample value tables instead (esummary-driven), which are already normalised.
    try:
        import GEOparse
    except Exception:
        print("  GEOparse unavailable")
        return None
    try:
        gse = GEOparse.get_GEO(geo="GSE22064", destdir=str(DATA), silent=True,
                               include_data=True)
    except Exception as e:
        print(f"  GEOparse failed: {type(e).__name__} {str(e)[:90]}")
        return None
    groups = {"GFP": "inactive", "Walker A": "inactive", "Walker AB": "inactive",
              "wild-type": "active", "Walker B": "active"}
    active, inactive = [], []
    for gsm, s in gse.gsms.items():
        title = " ".join(s.metadata.get("title", [])).lower()
        grp = None
        if "walker ab" in title or "walkerab" in title:
            grp = "inactive"
        elif "walker a" in title:
            grp = "inactive"
        elif "walker b" in title:
            grp = "active"
        elif "gfp" in title and "nlrc5" not in title:
            grp = "inactive"
        elif "wt" in title or "wild" in title:
            grp = "active"
        if grp == "active":
            active.append(gsm)
        elif grp == "inactive":
            inactive.append(gsm)
        print(f"    {gsm}: {title[:60]} -> {grp}")
    if not active or not inactive:
        print("  could not assign active/inactive groups")
        return None
    # platform annotation for probe -> symbol
    pl = gse.gpls[list(gse.gpls.keys())[0]].table
    symcol = next((c for c in pl.columns if c.lower() in
                   ("gene_assignment", "gene symbol", "symbol", "gene_symbol")), None)
    if symcol is None:
        print(f"  no symbol column in platform ({list(pl.columns)[:8]})")
        return None

    def sym(x):
        if not isinstance(x, str):
            return None
        if symcol.lower() == "gene_assignment":
            parts = x.split("//")
            return parts[1].strip() if len(parts) > 1 else None
        return x.strip()

    pl = pl.copy()
    pl["sym"] = pl[symcol].map(sym)
    idcol = pl.columns[0]
    mapping = dict(zip(pl[idcol].astype(str), pl["sym"]))

    def vec(gsms):
        out = {}
        for gsm in gsms:
            t = gse.gsms[gsm].table
            if t is None or t.empty:
                continue
            for pid, val in zip(t["ID_REF"].astype(str), t["VALUE"]):
                s = mapping.get(pid)
                if s:
                    out.setdefault(s, []).append(float(val))
        return {k: float(np.mean(v)) for k, v in out.items()}

    va, vi = vec(active), vec(inactive)
    res = {}
    for g in CLASS_I + MACHINERY + ["NLRC5", "HLA-E"]:
        if g in va and g in vi:
            res[g] = va[g] - vi[g]   # VALUE is already log2 on Gene ST
    print(f"  GSE22064: {len(active)} active vs {len(inactive)} inactive samples, "
          f"{len(res)} module genes mapped")
    return res


if __name__ == "__main__":
    main()
