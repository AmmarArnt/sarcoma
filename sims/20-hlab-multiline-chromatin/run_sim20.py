#!/usr/bin/env python
"""
Sim 20 — L-V34-HLAB night 3: does the HLA-B H3K27me3 mark hold in cell lines OTHER than A673?

NIGHT 6 (2026-12-22). Nightly research lane. Research simulation only — NOT medical advice,
NOT a diagnosis, NOT a testing or treatment recommendation.

----------------------------------------------------------------------------------------------
WHY THIS SIM EXISTS
----------------------------------------------------------------------------------------------
`L-V34-HLAB` is CORROBORATED over two nights (n4 ENCODE A673 ChIP-seq, 0.60; n5 GSE291134 A673
CUT&RUN, 0.85). Both nights changed the assay, the lab and the peak caller. Neither changed
THE CELL LINE. The register names this as the one axis that has never moved, and named the
block as tooling rather than data: GSE176400 holds 18 Ewing cell lines with histone marks and
deposits bigWig only.

A bigWig reader (pyBigWig 0.3.30) was installed on night 6. This sim is the first use of it.

KEY METHOD NOTE: pyBigWig reads bigWig over HTTP by range request, so the 38 GB GSE176400_RAW.tar
is NEVER downloaded. Only the byte ranges covering the queried loci are fetched. The MANIFEST
records per-file URLs and headers rather than sha256 of whole files, and says so.

----------------------------------------------------------------------------------------------
PRE-REGISTERED KILL CRITERIA — fixed BEFORE first execution, evaluated in this order
----------------------------------------------------------------------------------------------
K-M0  PIPELINE / METHOD CONTROL, EVALUATED FIRST. The remote-bigWig pipeline must reproduce known
      chromatin biology at control loci before any class-I number is interpreted:
        (a) positive control: the HOXD cluster (canonical PRC2 target) must carry H3K27me3
            enrichment > 1.5x genome mean in a majority of lines;
        (b) negative control: ACTB and GAPDH must carry H3K27me3 <= 1.0x genome mean AND
            H3K4me3 > 2x genome mean in a majority of lines.
      IF K-M0 FAILS THE WHOLE SIM IS **NOT TESTABLE** and no K-M1..K-M4 result may be reported.
      (This is the ADR-0021 branch-order discipline: assay adequacy outranks significance.)

K-M1  THE REPLICATION KILL (the main event). The A673 finding generalises only if HLA-B carries
      more H3K27me3 than BOTH HLA-A and HLA-C in a MAJORITY (>=10/18) of lines.
      FIRES IF: HLA-B is not the most-marked class-I gene in a majority of lines.
      A fire does not merely fail to confirm — it means the two A673 nights were a line-specific
      observation, and `L-V34-HLAB` must drop hard.

K-M2  LOCUS-ARTEFACT KILL. If all three classical class-I genes carry statistically
      indistinguishable H3K27me3 (paired test p > 0.05 for BOTH HLA-B vs HLA-A and HLA-B vs
      HLA-C), the signal is a region-level property of the MHC, not allele-selective.

K-M3  MAPPABILITY / POLYMORPHISM CONFOUND. The classical class-I genes are the most polymorphic
      loci in the genome and reads from a non-reference haplotype mismap. If HLA-B shows
      systematically LOWER total coverage (H3K27me3 + H3K4me3 + H3K27ac summed) than HLA-A and
      HLA-C, then "more H3K27me3" could be a coverage artefact rather than biology.
      FIRES IF: HLA-B total mark coverage is the lowest of the three in a majority of lines
      AND its H3K27me3 fraction advantage disappears when expressed as a fraction of that
      line+locus total.
      NOTE: this criterion is NEW on night 6 and was not applied on nights 4 or 5. It is the
      sharpest available self-challenge to the lead and is deliberately included.

K-M4  BRIDGE TEST (directional prediction, registered here in advance). Sim 17 showed tazemetostat
      raises HLA-B by +1.15 log2 in RDES and +3.54 in SKES1 — a 3x difference the night-5 write-up
      attributed to baseline headroom. PREDICTION: if the H3K27me3 mark is what the drug removes,
      SKES1 should carry MORE HLA-B H3K27me3 than RDES. This is a pre-registered cross-night
      prediction (ADR-0026) and may be recorded as borne out ONLY if the direction matches.
      It does not kill the lead either way — it is a mechanism consistency check.

----------------------------------------------------------------------------------------------
DATA — all real, all fetched live
----------------------------------------------------------------------------------------------
GSE176400  18 Ewing sarcoma cell lines x {H3K27me3, H3K4me3, H3K27ac, FLI1/ERG}, hg19, bigWig.
           Read remotely over HTTPS by range request.
Ensembl GRCh37 REST  gene coordinates, fetched live (never hardcoded from memory).

Normalisation: every locus mean is divided by that FILE's genome-wide mean
(header sumData / nBasesCovered), giving a fold-enrichment that is comparable across files of
different sequencing depth. No input track exists in this series — stated as a limitation.
"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pyBigWig
import requests
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(parents=True, exist_ok=True)
ACCESS_DATE = "2026-12-22"

# ---------------------------------------------------------------- gene coordinates (live)
GENES = [
    # classical class I — the three the lead is about
    "HLA-A", "HLA-B", "HLA-C",
    # non-classical / machinery — context, and the Sim 17 "module" question
    "HLA-E", "B2M", "TAP1", "TAP2", "NLRC5", "PSMB8", "PSMB9",
    # positive controls for PRC2
    "HOXD10", "HOXD11", "HOXA9", "HOXA10",
    # negative controls (housekeeping, must be active)
    "ACTB", "GAPDH", "RPL13A",
    # incidental loci carried by earlier sims
    "CDKN2A", "SLFN11", "ULBP1", "GPX4",
]


def fetch_coords():
    """Gene coordinates from the Ensembl GRCh37 REST endpoint. Live, never hardcoded."""
    cache = DATA / "ensembl_grch37_coords.json"
    if cache.exists():
        return json.loads(cache.read_text())
    out = {}
    for g in GENES:
        url = f"https://grch37.rest.ensembl.org/lookup/symbol/homo_sapiens/{g}"
        try:
            r = requests.get(url, params={"content-type": "application/json"}, timeout=40)
            if r.status_code != 200:
                print(f"  [coord] {g}: HTTP {r.status_code} — SKIPPED")
                continue
            j = r.json()
            if j.get("seq_region_name") is None:
                print(f"  [coord] {g}: no region — SKIPPED")
                continue
            out[g] = {
                "chrom": "chr" + str(j["seq_region_name"]),
                "start": int(j["start"]),
                "end": int(j["end"]),
                "strand": int(j.get("strand", 1)),
                "ensembl_id": j.get("id"),
                "assembly": j.get("assembly_name"),
            }
            print(f"  [coord] {g}: {out[g]['chrom']}:{out[g]['start']}-{out[g]['end']} "
                  f"({out[g]['assembly']})")
        except Exception as e:
            print(f"  [coord] {g}: ERROR {type(e).__name__} {str(e)[:60]} — SKIPPED")
        time.sleep(0.12)
    cache.write_text(json.dumps(out, indent=1))
    return out


def promoter(c):
    """2 kb upstream .. 500 bp downstream of the TSS, strand-aware."""
    if c["strand"] == 1:
        return max(0, c["start"] - 2000), c["start"] + 500
    return max(0, c["end"] - 500), c["end"] + 2000


# ---------------------------------------------------------------- bigWig access
GSM_URL = ("https://ftp.ncbi.nlm.nih.gov/geo/samples/{pre}nnn/{gsm}/suppl/"
           "{gsm}_{cell}_{mark}_ChIPSeq.bw")


def gsm_url(gsm, cell, mark):
    return GSM_URL.format(pre=gsm[:-3], gsm=gsm, cell=cell, mark=mark)


def region_mean(bw, chrom, start, end):
    try:
        v = bw.stats(chrom, int(start), int(end), type="mean")[0]
        return float(v) if v is not None else 0.0
    except Exception:
        return None


def main():
    print("=" * 94)
    print("Sim 20 — L-V34-HLAB night 3: the HLA-B H3K27me3 mark in 18 Ewing lines (not just A673)")
    print(f"access date {ACCESS_DATE} · GSE176400 · hg19 · remote bigWig via pyBigWig "
          f"{getattr(pyBigWig, '__version__', '?')}")
    print("Research simulation only — not medical advice, not a diagnosis.")
    print("=" * 94)

    print("\n[1] Gene coordinates from Ensembl GRCh37 REST (live)")
    coords = fetch_coords()
    for g in ("HLA-A", "HLA-B", "HLA-C"):
        if g not in coords:
            print(f"FATAL: {g} coordinates unavailable — cannot run. Reporting failure, not a guess.")
            sys.exit(2)

    samples = json.loads((DATA / "GSE176400_samples.json").read_text())
    cells = sorted(samples.keys())
    print(f"\n[2] GSE176400: {len(cells)} Ewing cell lines — {', '.join(cells)}")

    marks = ["H3K27me3", "H3K4me3", "H3K27ac"]
    # results[cell][mark][gene] = {"prom": fold, "body": fold}
    results = {}
    headers = {}

    for ci, cell in enumerate(cells, 1):
        results[cell] = {}
        for mark in marks:
            gsm = samples[cell].get(mark)
            if gsm is None:
                print(f"  [{ci}/{len(cells)}] {cell} {mark}: NO SAMPLE")
                continue
            url = gsm_url(gsm, cell, mark)
            try:
                bw = pyBigWig.open(url)
            except Exception as e:
                print(f"  [{ci}/{len(cells)}] {cell} {mark}: OPEN FAILED {str(e)[:60]}")
                continue
            h = bw.header()
            gmean = h["sumData"] / h["nBasesCovered"] if h["nBasesCovered"] else None
            headers[f"{cell}_{mark}"] = {"gsm": gsm, "url": url, **h,
                                         "genome_mean": gmean}
            if not gmean:
                print(f"  [{ci}/{len(cells)}] {cell} {mark}: no genome mean — SKIPPED")
                bw.close()
                continue
            per_gene = {}
            for g, c in coords.items():
                ps, pe = promoter(c)
                pm = region_mean(bw, c["chrom"], ps, pe)
                bm = region_mean(bw, c["chrom"], c["start"], c["end"])
                if pm is None or bm is None:
                    continue
                per_gene[g] = {"prom": pm / gmean, "body": bm / gmean,
                               "prom_raw": pm, "body_raw": bm}
            results[cell][mark] = per_gene
            bw.close()
            print(f"  [{ci}/{len(cells)}] {cell} {mark}: {len(per_gene)} loci "
                  f"(genome mean {gmean:.4f})")

    (DATA / "sim20_raw_results.json").write_text(json.dumps(
        {"results": results, "headers": headers, "coords": coords}, indent=1))

    # ============================================================ K-M0 pipeline control FIRST
    print("\n" + "=" * 94)
    print("[K-M0] PIPELINE / METHOD CONTROL — evaluated FIRST, gates everything below")
    print("=" * 94)

    hox_ok, hk_ok = [], []
    for cell in cells:
        k27 = results.get(cell, {}).get("H3K27me3", {})
        k4 = results.get(cell, {}).get("H3K4me3", {})
        if not k27 or not k4:
            continue
        hox = [k27[g]["body"] for g in ("HOXD10", "HOXD11", "HOXA9", "HOXA10") if g in k27]
        hox_pass = bool(hox) and float(np.median(hox)) > 1.5
        hk27 = [k27[g]["prom"] for g in ("ACTB", "GAPDH", "RPL13A") if g in k27]
        hk4 = [k4[g]["prom"] for g in ("ACTB", "GAPDH", "RPL13A") if g in k4]
        hk_pass = bool(hk27) and bool(hk4) and float(np.median(hk27)) <= 1.0 \
            and float(np.median(hk4)) > 2.0
        hox_ok.append(hox_pass)
        hk_ok.append(hk_pass)
        print(f"  {cell:8s} HOX H3K27me3 median {np.median(hox):6.2f}x {'PASS' if hox_pass else 'fail'}"
              f" | housekeeping H3K27me3 {np.median(hk27):5.2f}x H3K4me3 {np.median(hk4):6.2f}x "
              f"{'PASS' if hk_pass else 'fail'}")

    k_m0 = (sum(hox_ok) > len(hox_ok) / 2) and (sum(hk_ok) > len(hk_ok) / 2)
    print(f"\n  positive control passes in {sum(hox_ok)}/{len(hox_ok)} lines")
    print(f"  negative control passes in {sum(hk_ok)}/{len(hk_ok)} lines")
    print(f"  ==> K-M0 {'PASSES — results below are interpretable' if k_m0 else 'FAILS'}")
    if not k_m0:
        print("\n  K-M0 FAILED. The remote-bigWig pipeline does not reproduce known chromatin")
        print("  biology at control loci. Per the pre-registration the sim is NOT TESTABLE and")
        print("  NO class-I result is reported. This is an assay-adequacy failure, not a negative.")
        (DATA / "sim20_verdict.json").write_text(json.dumps(
            {"K-M0": "FAIL", "verdict": "NOT TESTABLE"}, indent=1))
        return

    # ============================================================ K-M1 the replication kill
    print("\n" + "=" * 94)
    print("[K-M1] THE REPLICATION KILL — is HLA-B the most H3K27me3-marked class-I gene?")
    print("=" * 94)
    print(f"  {'line':9s} {'HLA-A':>8s} {'HLA-B':>8s} {'HLA-C':>8s}   winner   B>A&B>C")
    rows, wins = [], []
    for cell in cells:
        k27 = results.get(cell, {}).get("H3K27me3", {})
        if not all(g in k27 for g in ("HLA-A", "HLA-B", "HLA-C")):
            continue
        a, b, c = (k27["HLA-A"]["body"], k27["HLA-B"]["body"], k27["HLA-C"]["body"])
        win = max([("HLA-A", a), ("HLA-B", b), ("HLA-C", c)], key=lambda t: t[1])[0]
        ok = (b > a) and (b > c)
        wins.append(ok)
        rows.append((cell, a, b, c, ok))
        print(f"  {cell:9s} {a:8.3f} {b:8.3f} {c:8.3f}   {win:7s}  {'YES' if ok else 'no'}")

    n = len(rows)
    nb = sum(wins)
    k_m1 = not (nb >= max(10, (n // 2) + 1))
    print(f"\n  HLA-B is the most-marked class-I gene in {nb}/{n} lines")
    print(f"  ==> K-M1 {'FIRES — the A673 finding does NOT generalise' if k_m1 else 'does NOT fire'}")

    A = np.array([r[1] for r in rows]); B = np.array([r[2] for r in rows])
    C = np.array([r[3] for r in rows])

    # ============================================================ K-M2 locus artefact
    print("\n" + "=" * 94)
    print("[K-M2] LOCUS-ARTEFACT KILL — are the three class-I genes indistinguishable?")
    print("=" * 94)
    try:
        wba = stats.wilcoxon(B, A); wbc = stats.wilcoxon(B, C)
        p_ba, p_bc = wba.pvalue, wbc.pvalue
    except Exception as e:
        p_ba = p_bc = float("nan")
        print("  wilcoxon failed:", str(e)[:80])
    print(f"  HLA-B vs HLA-A  median {np.median(B):.3f} vs {np.median(A):.3f}  "
          f"paired Wilcoxon p = {p_ba:.3g}")
    print(f"  HLA-B vs HLA-C  median {np.median(B):.3f} vs {np.median(C):.3f}  "
          f"paired Wilcoxon p = {p_bc:.3g}")
    k_m2 = (p_ba > 0.05) and (p_bc > 0.05)
    print(f"  ==> K-M2 {'FIRES — region-level, not allele-selective' if k_m2 else 'does NOT fire'}")

    # ============================================================ K-M3 mappability confound
    print("\n" + "=" * 94)
    print("[K-M3] MAPPABILITY / POLYMORPHISM CONFOUND — new on night 6, the sharpest self-challenge")
    print("=" * 94)
    print(f"  {'line':9s} {'totA':>8s} {'totB':>8s} {'totC':>8s} | {'fracA':>7s} {'fracB':>7s} {'fracC':>7s}")
    low_cov, frac_rows = [], []
    for cell in cells:
        rr = results.get(cell, {})
        if not all(m in rr for m in marks):
            continue
        if not all(g in rr["H3K27me3"] for g in ("HLA-A", "HLA-B", "HLA-C")):
            continue
        tot, frac = {}, {}
        for g in ("HLA-A", "HLA-B", "HLA-C"):
            t = sum(rr[m][g]["body_raw"] for m in marks if g in rr[m])
            tot[g] = t
            frac[g] = (rr["H3K27me3"][g]["body_raw"] / t) if t > 0 else float("nan")
        low_cov.append(tot["HLA-B"] == min(tot.values()))
        frac_rows.append((cell, frac["HLA-A"], frac["HLA-B"], frac["HLA-C"]))
        print(f"  {cell:9s} {tot['HLA-A']:8.2f} {tot['HLA-B']:8.2f} {tot['HLA-C']:8.2f} | "
              f"{frac['HLA-A']:7.3f} {frac['HLA-B']:7.3f} {frac['HLA-C']:7.3f}")

    fB = np.array([r[2] for r in frac_rows]); fA = np.array([r[1] for r in frac_rows])
    fC = np.array([r[3] for r in frac_rows])
    frac_wins = int(np.sum((fB > fA) & (fB > fC)))
    b_lowest = sum(low_cov)
    print(f"\n  HLA-B has the LOWEST total mark coverage in {b_lowest}/{len(low_cov)} lines")
    print(f"  After expressing H3K27me3 as a FRACTION of that gene's own total signal,")
    print(f"  HLA-B is still highest in {frac_wins}/{len(frac_rows)} lines")
    k_m3 = (b_lowest > len(low_cov) / 2) and (frac_wins <= len(frac_rows) / 2)
    print(f"  ==> K-M3 {'FIRES — coverage artefact not excluded' if k_m3 else 'does NOT fire'}")

    # ============================================================ K-M4 bridge to Sim 17
    print("\n" + "=" * 94)
    print("[K-M4] PRE-REGISTERED CROSS-NIGHT PREDICTION — SKES1 should carry MORE mark than RDES")
    print("=" * 94)
    k_m4 = None
    r27 = results.get("RDES", {}).get("H3K27me3", {})
    s27 = results.get("SKES1", {}).get("H3K27me3", {})
    if "HLA-B" in r27 and "HLA-B" in s27:
        rv, sv = r27["HLA-B"]["body"], s27["HLA-B"]["body"]
        print(f"  Sim 17 tazemetostat HLA-B response: RDES +1.15 log2 · SKES1 +3.54 log2")
        print(f"  Sim 20 HLA-B H3K27me3 (fold over genome mean): RDES {rv:.3f} · SKES1 {sv:.3f}")
        k_m4 = sv > rv
        print(f"  ==> prediction {'BORNE OUT' if k_m4 else 'NOT borne out'} "
              f"(SKES1 {'>' if k_m4 else '<='} RDES)")
    else:
        print("  RDES or SKES1 H3K27me3 unavailable — prediction NOT EVALUABLE")

    # ============================================================ module context (Sim 17 follow-up)
    print("\n" + "=" * 94)
    print("[CONTEXT] Is the presentation MACHINERY PRC2-marked? (Sim 17 said it is NOT, in A673)")
    print("=" * 94)
    mod = {}
    for g in ("TAP1", "TAP2", "NLRC5", "PSMB8", "PSMB9", "B2M", "HLA-E", "HLA-B"):
        vals = [results[c]["H3K27me3"][g]["body"] for c in cells
                if g in results.get(c, {}).get("H3K27me3", {})]
        if vals:
            mod[g] = (float(np.median(vals)), len(vals))
            print(f"  {g:7s} median H3K27me3 {np.median(vals):6.3f}x over {len(vals)} lines")

    verdict = {
        "access_date": ACCESS_DATE, "series": "GSE176400", "build": "hg19",
        "n_lines": n,
        "K-M0_pipeline_control": "PASS",
        "K-M1_replication": {"fired": bool(k_m1), "hla_b_wins": nb, "n": n},
        "K-M2_locus_artefact": {"fired": bool(k_m2), "p_B_vs_A": float(p_ba),
                                 "p_B_vs_C": float(p_bc)},
        "K-M3_mappability": {"fired": bool(k_m3), "b_lowest_coverage": int(b_lowest),
                             "frac_wins": int(frac_wins), "n": len(frac_rows)},
        "K-M4_crossnight_prediction": (None if k_m4 is None else bool(k_m4)),
        "medians": {"HLA-A": float(np.median(A)), "HLA-B": float(np.median(B)),
                    "HLA-C": float(np.median(C))},
        "module_medians": mod,
        "per_line": [{"cell": r[0], "HLA-A": r[1], "HLA-B": r[2], "HLA-C": r[3],
                      "B_highest": bool(r[4])} for r in rows],
    }
    (DATA / "sim20_verdict.json").write_text(json.dumps(verdict, indent=1))

    print("\n" + "=" * 94)
    print("SUMMARY")
    print("=" * 94)
    print(f"  K-M0 pipeline control ... PASS (gate opened)")
    print(f"  K-M1 replication ........ {'FIRED' if k_m1 else 'did not fire'} ({nb}/{n} lines)")
    print(f"  K-M2 locus artefact ..... {'FIRED' if k_m2 else 'did not fire'}")
    print(f"  K-M3 mappability ........ {'FIRED' if k_m3 else 'did not fire'}")
    print(f"  K-M4 cross-night ........ {k_m4}")
    print("\n  Research simulation / hypothesis generation only. Not medical advice.")


if __name__ == "__main__":
    main()
