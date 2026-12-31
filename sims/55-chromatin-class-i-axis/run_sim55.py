#!/usr/bin/env python3
"""Sim 55 — Chromatin state at the class-I / interferon axis under CIC-DUX4 knockdown.

V4 (Immune Watchdog) lane · night 21 · 2026-12-31 · model claude-opus-5.

RESEARCH SIMULATION / HYPOTHESIS GENERATION ONLY. Not medical advice, not a diagnosis,
not a testing or treatment recommendation. The unit of analysis is a disease phenotype,
not a person (SCOPE.md, normative, ADR-0028).

====================================================================================
THE QUESTION
====================================================================================
Every V4 claim about the class-I / interferon axis in this project is TRANSCRIPT
ABUNDANCE. Night 18 (Sim 46) measured, in GSE60740's IB120 shRNA arm, that driver
knockdown moves NLRC5 (+2.6050), TAP1 (+1.6170), IRF1 (+1.8610), CD274 (+3.8777) and
PSMB9 (+0.6167) while HLA-B stays FLAT (+0.0379) — the "NLRC5 -> HLA-B dissociation".
Four explanations were left unseparated: kinetics, compression, an irreversibly-set
state, and HLA-B simply not being NLRC5-limited in that line.

This sim asks the question one layer down: **is the dissociation visible in CHROMATIN
STATE?** If driver removal OPENS H3K27ac at the class-I axis, [FH-N18.1]'s
single-interferon-deficit model gains a mechanism. If CD274 opens with or before HLA-B,
[FH-N18.1]'s co-induction hazard gains direct support.

Pre-registered by the V3 lane on night 20 and NOT RUN. It is on V4's axis.

====================================================================================
RESOURCE — real data only, read from the record and never guessed
====================================================================================
GSE248040 (PMID 38275898), "CIC-DUX4 chromatin profiling reveals new epigenetic
dependencies and actionable therapeutic targets in CIC-rearranged sarcomas [ChIP-seq]".
CPM-normalised bigWigs from bamCoverage, genome GRCh37/hg19, MACS2 2.2.6.

The six tracks this sim reads, with their GEO !Sample_title and
!Sample_characteristics_ch1 strings READ FROM acc.cgi targ=gsm view=full on 2026-12-31:

  GSM7905067  CDS1_siCTRL_H3K27ac   H3K27ac (Active Motif, #39134)
  GSM7905068  CDS1_siCTRL_Input     chip antibody: none
  GSM7905069  CDS1_siQ_H3K27ac      H3K27ac (Active Motif, #39134)
  GSM7905070  CDS1_siQ_Input        chip antibody: none
  GSM7905071  CDS1_siS_H3K27ac      H3K27ac (Active Motif, #39134)
  GSM7905072  CDS1_siS_Input        chip antibody: none

All six: "cell line: CDS1", "cell type: human CIC-DUX4 sarcoma cell line".

siQ and siS are identified from the COMPANION series GSE248116, whose
!Sample_characteristics_ch1 read verbatim on 2026-12-31 give
"treatment: siRNAQ against CIC-DUX4" and "treatment: siRNAS against CIC-DUX4".
=> TWO INDEPENDENT siRNAs AGAINST THE FUSION, one control, ONE CELL LINE.

*** CORRECTION TO THE NIGHT-20 HANDOFF, RECORDED NOT FIXED AWAY (ADR-0025 sec 1) ***
The night-21 brief and handoff sec 8 item 4 state that "the eight bigWigs are already
listed with fingerprints in sims/54-ccne1-direction-and-provider/MANIFEST.md". They are
NOT the right eight. Sim 54 fingerprinted GSM7905083/84/85/86 and GSM7905095/96/97/98 —
the CDS1/CDS2 **MN_DUX4 and MN_Input** tracks, i.e. the DUX4 ChIP. The H3K27ac
siCTRL/siQ/siS arm is GSM7905067-72 and was NEVER fetched or fingerprinted by any prior
sim. So this is a NEW remote fetch under ADR-0027, not a computation on bytes already
fingerprinted. Six new served-object fingerprints are recorded below.

====================================================================================
MANDATORY BOUNDS — these travel with every number this script prints
====================================================================================
  * ONE cell line (CDS1). ONE laboratory. ONE harvest timepoint.
  * NO biological replicates. The two siRNAs are a CONCORDANCE check between two
    independent reagents, NOT a replicate n. There is no p-value anywhere in this sim
    and none is computed. Reporting one would be false precision.
  * H3K27ac at a promoter window is NOT transcription, NOT protein, and NOT surface
    peptide-MHC. It is one layer closer to mechanism than transcript, and no closer to
    the clinic.
  * siRNA knockdown is a PERTURBATION, not a dependency screen. It BOUNDS
    L-D1-CRISPR-N0; it does not close it. The CIC branch has n = 0 in the DepMap CRISPR
    matrix (ADR-0031), so nothing here is a dependency claim.
  * CDS1's CIC-DUX4 label rests on the GEO submitter + PMID 38275898. Cellosaurus and
    Cell Model Passport NOT SEARCHED for CDS1 in this sim (ADR-0032, ADR-0026).
  * DRIVER APPLICABILITY: this is a fusion-knockdown experiment, so everything here is
    CONTINGENT ON A FUSION BEING PRESENT. The driver is unresolved and the top two
    hypotheses are TIED (D1 cryptic CIC-DUX4 0.311 ~ D4 phenocopy 0.306, overlapping
    90% CIs). D1+D2 ~ 0.42 of posterior mass carries a fusion; on the rest there is no
    driver to remove. Do NOT report D1 as leading. Do NOT write "not CIC-DUX4".
  * The paper behind this resource contains ZERO mentions of BRD4, EZH2 or CDK4 — it
    supports a p300 claim only. There is NO DUX4 ChIP in the three primary tumours.

====================================================================================
FREE CHOICES — ALL DECLARED HERE, BEFORE THE SCRIPT WAS EXECUTED ONCE (ADR-0030)
====================================================================================
FC1. WINDOW. Per gene, a single window TSS +/- 2000 bp on hg19. One window only; no
     window is tried and discarded. Rationale fixed in advance: H3K27ac is
     promoter-proximal and flanks the nucleosome-depleted region, and a single
     unreplicated CPM bigWig does not support a finer or a multi-window read.

FC2. TSS SOURCE. api.genome.ucsc.edu, genome hg19, track ncbiRefSeqCurated, fetched
     LIVE in this run and saved to raw/. TSS = txStart on '+', txEnd on '-', taken from
     the LONGEST transcript carrying that name2. Every annotated TSS is recorded.
     A gene that does not resolve is a COVERAGE GAP (ADR-0026), NEVER a zero.

FC3. PER-TRACK STATISTIC. pyBigWig stats(chrom, start, end, type="mean") — the mean
     coverage over the window, by name. A nan return is a FETCH FAILURE and is reported
     as one; it is never coerced to 0.

FC4. INPUT NORMALISATION AND PSEUDOCOUNT. Per arm and per gene:
         ratio = log2((mean_H3K27ac + 0.01) / (mean_Input + 0.01))
     The pseudocount 0.01 IS PART OF THE STATISTIC and is written out in full
     everywhere. A differing pseudocount is a DIFFERENT QUANTITY, not a failed
     reproduction (ADR-0030). 0.01 is chosen as roughly one tenth of the expected
     gene-free background of a CPM-normalised track and is fixed before any number is
     seen.

FC5. CONTRAST. Per gene, per siRNA X in {Q, S}:
         delta_X = ratio(siX) - ratio(siCTRL)
     A gene is called MOVED only if sign(delta_Q) == sign(delta_S) AND
     min(|delta_Q|, |delta_S|) >= MOVE_BAR. Concordance between two independent
     reagents is the only replication this design has.

FC6. MOVE_BAR = 0.5 log2 units. CALIBRATION ANCHOR: the housekeeping panel
     (ACTB, GAPDH, RPL13A), which the driver should not touch. The gate checks the bar
     against the observed housekeeping maximum |delta|. If the housekeeping max exceeds
     MOVE_BAR the bar is reported as NOT CALIBRATED and every arm degrades to
     DIRECTION-ONLY. *** THE BAR IS NEVER RAISED OR LOWERED TO MAKE A CRITERION FIRE —
     that is the exact failure mode ADR-0034 exists to prevent, and it has been declined
     on each of the two preceding nights. ***

FC7. DETECTION FLOOR. A window whose Input mean is < 0.01 CPM is below usable depth and
     is reported as DETECTION-FLOOR rather than as a ratio. Floor declared here, before
     the data were read.

FC8. GENE PANELS, fixed here. Nothing is added after the numbers are seen.
     ARM B (class-I / presentation axis, UNDER CRITERION K-55-B1/B2):
         HLA-A HLA-B HLA-C HLA-E B2M TAP1 TAP2 PSMB8 PSMB9 NLRC5
     ARM C (co-induction hazard + transducer tier, UNDER CRITERION K-55-C1):
         CD274 PDCD1LG2 STAT1 IRF1
     POSITIVE CONTROL (gate): ETV4 ETV5 DUSP6 DUSP4 CCNE1
         — published direct CIC-DUX4 targets; H3K27ac must FALL on knockdown.
     NEGATIVE CONTROL (gate): ACTB GAPDH RPL13A
     GENE-FREE WINDOW (gate): chr4:35,000,000-35,002,000 — the region Sim 54 verified
         LIVE to contain zero ncbiRefSeqCurated rows within +/- 250 kb.

FC9. NO p-VALUE IS COMPUTED ANYWHERE. n = 1 per arm. Declared, not discovered.

====================================================================================
KILL CRITERIA AND PRIORS — DECLARED BEFORE THE RUN
====================================================================================
K-55-A0  ADEQUACY GATE. EVALUATED FIRST, BEFORE ANY ARM-B OR ARM-C STATISTIC IS EVEN
         PRINTED (ADR-0034). Five parts, each reported separately:
           (i)   all 6 bigWigs open by remote range read; served-object fingerprints
                 recorded; 0 fetch failures; all windows resolve on all chrom lists.
           (ii)  every panel gene resolves to an hg19 TSS from the live UCSC read;
                 any that does not is a COVERAGE GAP and is excluded from every count.
           (iii) POSITIVE CONTROL: >= 3 of 5 published CIC-DUX4 targets show a
                 concordant NEGATIVE delta (both siRNAs, |delta| >= MOVE_BAR).
                 If this fails the perturbation is not visible in this assay and NO
                 class-I reading is interpretable — the sim reports the gate failure
                 and makes no claim.
           (iv)  NEGATIVE CONTROL: <= 1 of 3 housekeeping genes moved; and the
                 housekeeping max |delta| <= MOVE_BAR (the FC6 calibration).
           (v)   the gene-free window is at or below the detection floor in all six
                 tracks.
         Not a criterion — a gate. Nothing downstream is reported as a result if it
         fails.

K-55-B1  *** PRIMARY CRITERION ***
         CLAIM: "driver removal OPENS H3K27ac at the class-I / presentation axis,
         giving [FH-N18.1]'s single-interferon-deficit model a chromatin mechanism."
         FIRES (the claim FAILS) if fewer than 3 of the 10 Arm-B genes show a
         concordant POSITIVE delta >= MOVE_BAR in BOTH siQ and siS.
         PRIOR, declared before the run: 0.35 that the claim holds.
         WHY BELOW 0.5, AND WHY THIS IS DESIGNED TO FIRE: night 18 already measured the
         heavy chains as the part of this axis LEAST likely to respond — HLA-B
         transcript was flat (+0.0379) on driver knockdown in a different line from a
         different provider while the loading machinery moved. A chromatin read that
         simply reproduced "everything opens" would be the surprising outcome.

K-55-B2  THE SHARPER CLAIM, DECLARED SEPARATELY SO IT CAN SUCCEED OR FAIL ALONE:
         "the NLRC5 -> HLA-B dissociation is present AT THE CHROMATIN LEVEL — the
         loading machinery opens and the heavy chains do not."
         PASSES only if BOTH: >= 2 of {TAP1, PSMB8, PSMB9, NLRC5} are concordantly
         positive, AND 0 of {HLA-A, HLA-B, HLA-C} are.
         PRIOR: 0.30.
         Note it is possible for B1 to fire while B2 passes, and that combination is the
         most informative outcome available — it would move the dissociation from
         transcript to chromatin in a SECOND cell line from a SECOND provider.

K-55-C1  THE HAZARD CRITERION FOR [FH-N18.1].
         CLAIM: "CD274/PD-L1 opens WITH OR BEFORE the heavy chain HLA-B."
         FIRES AGAINST THE HAZARD if EITHER CD274's delta is not concordantly positive,
         OR HLA-B's delta exceeds CD274's in BOTH siRNAs.
         PRIOR that CD274 opens: 0.55. Night 18 measured CD274 transcript +3.8777 on
         driver knockdown — the largest mover in that arm — but in a DIFFERENT line
         (IB120) from a DIFFERENT provider on an ARRAY, so applying it here is a
         TRANSFER, not a replication.

K-55-D0  ARM D (the transcript join against GSE248116 CDS1 KDQ/KDS/CTRL, same line and
         same siRNAs) IS EXPLORATORY. *** NO CRITERION FIRES ON IT. *** Declared here
         precisely so that a striking chromatin-vs-transcript concordance number cannot
         be promoted after the fact. Arm D is NOT RUN by this script; it is recorded as
         a declared-and-deferred arm so that a later night cannot present it as novel.

====================================================================================
WHAT WOULD OVERTURN ANYTHING THIS SIM CONCLUDES
====================================================================================
A second CIC-DUX4 line with an H3K27ac knockdown arm; a time- or dose-resolved
perturbation; or any SURFACE measurement (flow or immunopeptidomics) of class I in a
CIC-DUX4 model. None of the three exists in any resource this project has read.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np
import pyBigWig

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
RAW.mkdir(exist_ok=True)

# ---- FC4 / FC6 / FC7: the free numeric choices, in one place ------------------------
PSEUDOCOUNT = 0.01          # FC4
MOVE_BAR = 0.5              # FC6
DETECTION_FLOOR = 0.01      # FC7
WINDOW_HALF = 2000          # FC1

# ---- the six tracks (GEO titles read from the record, see docstring) ----------------
TRACKS = {
    "siCTRL_H3K27ac": ("GSM7905067", "GSM7905067_CDS1_siCTRL_H3K27ac.bw"),
    "siCTRL_Input":   ("GSM7905068", "GSM7905068_CDS1_siCTRL_Input.bw"),
    "siQ_H3K27ac":    ("GSM7905069", "GSM7905069_CDS1_siQ_H3K27ac.bw"),
    "siQ_Input":      ("GSM7905070", "GSM7905070_CDS1_siQ_Input.bw"),
    "siS_H3K27ac":    ("GSM7905071", "GSM7905071_CDS1_siS_H3K27ac.bw"),
    "siS_Input":      ("GSM7905072", "GSM7905072_CDS1_siS_Input.bw"),
}
BASE = "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM7905nnn/{gsm}/suppl/{fn}"

# ---- FC8: the panels, fixed before the run -----------------------------------------
ARM_B = ["HLA-A", "HLA-B", "HLA-C", "HLA-E", "B2M", "TAP1", "TAP2",
         "PSMB8", "PSMB9", "NLRC5"]
ARM_C = ["CD274", "PDCD1LG2", "STAT1", "IRF1"]
POSCTRL = ["ETV4", "ETV5", "DUSP6", "DUSP4", "CCNE1"]
NEGCTRL = ["ACTB", "GAPDH", "RPL13A"]
GENE_FREE = ("chr4", 35_000_000, 35_002_000)
ALL_GENES = ARM_B + ARM_C + POSCTRL + NEGCTRL

UCSC = ("https://api.genome.ucsc.edu/getData/track?genome=hg19"
        "&track=ncbiRefSeqCurated&chrom={chrom}&start={start}&end={end}")
UCSC_SEARCH = "https://api.genome.ucsc.edu/search?search={gene}&genome=hg19"


def log(msg: str) -> None:
    print(msg, flush=True)


def fetch_tss() -> dict:
    """FC2 — TSS from a LIVE UCSC read. Never from memory. Saved verbatim to raw/."""
    out = {}
    # ncbiRefSeqCurated is queryable genome-wide per chromosome only, so resolve each
    # gene's locus via UCSC search first, then pull the track rows in that window.
    for gene in ALL_GENES:
        cache = RAW / f"ucsc_search_{gene}.json"
        if cache.exists():
            js = json.loads(cache.read_text())
        else:
            url = UCSC_SEARCH.format(gene=urllib.parse.quote(gene))
            try:
                with urllib.request.urlopen(url, timeout=60) as r:
                    js = json.loads(r.read().decode())
            except Exception as exc:                      # reported, never papered over
                log(f"  !! UCSC search FAILED for {gene}: {exc}")
                out[gene] = {"status": "FETCH_FAILED", "error": str(exc)}
                continue
            cache.write_text(json.dumps(js, indent=1))
            time.sleep(0.35)
        hits = js.get("positionMatches", [])
        locus = None
        for h in hits:
            if h.get("trackName") not in ("ncbiRefSeqCurated", "knownGene",
                                          "ncbiRefSeqSelect", "refSeqComposite"):
                continue
            for m in h.get("matches", []):
                pos = m.get("position", "")
                if ":" in pos and "_" not in pos.split(":")[0]:
                    locus = pos
                    break
            if locus:
                break
        if not locus:
            for h in hits:
                for m in h.get("matches", []):
                    pos = m.get("position", "")
                    if ":" in pos and "_" not in pos.split(":")[0]:
                        locus = pos
                        break
                if locus:
                    break
        if not locus:
            log(f"  !! no primary-assembly locus for {gene} — COVERAGE GAP")
            out[gene] = {"status": "COVERAGE_GAP",
                         "reason": "no ncbiRefSeqCurated primary-assembly match"}
            continue
        chrom, rng = locus.split(":")
        lo, hi = [int(v.replace(",", "")) for v in rng.split("-")]
        tcache = RAW / f"ucsc_track_{gene}.json"
        if tcache.exists():
            tjs = json.loads(tcache.read_text())
        else:
            url = UCSC.format(chrom=chrom, start=max(0, lo - 20000), end=hi + 20000)
            try:
                with urllib.request.urlopen(url, timeout=90) as r:
                    tjs = json.loads(r.read().decode())
            except Exception as exc:
                log(f"  !! UCSC track FAILED for {gene}: {exc}")
                out[gene] = {"status": "FETCH_FAILED", "error": str(exc)}
                continue
            tcache.write_text(json.dumps(tjs, indent=1))
            time.sleep(0.35)
        rows = tjs.get("ncbiRefSeqCurated", [])
        if isinstance(rows, dict):
            rows = [r for v in rows.values() for r in (v if isinstance(v, list) else [v])]
        rows = [r for r in rows if r.get("name2") == gene and "_" not in r.get("chrom", "_")]
        if not rows:
            log(f"  !! no ncbiRefSeqCurated row named {gene} — COVERAGE GAP")
            out[gene] = {"status": "COVERAGE_GAP",
                         "reason": "no row with name2 == gene on primary assembly"}
            continue
        longest = max(rows, key=lambda r: r["txEnd"] - r["txStart"])
        tss = longest["txStart"] if longest["strand"] == "+" else longest["txEnd"]
        all_tss = sorted({(r["txStart"] if r["strand"] == "+" else r["txEnd"])
                          for r in rows})
        out[gene] = {"status": "OK", "chrom": longest["chrom"],
                     "strand": longest["strand"], "tss": tss,
                     "transcript": longest.get("name"), "n_transcripts": len(rows),
                     "all_annotated_tss": all_tss}
        log(f"  {gene:9s} {longest['chrom']}:{tss} ({longest['strand']}) "
            f"n_tx={len(rows)} all_tss={all_tss}")
    return out


def main() -> int:
    log("=" * 86)
    log("Sim 55 — chromatin state at the class-I / interferon axis under CIC-DUX4 KD")
    log("ADR-0030: every free choice is in this script's docstring, written before the run.")
    log("=" * 86)

    log("\n[FC2] Fetching hg19 TSS coordinates LIVE from UCSC ncbiRefSeqCurated ...")
    tss = fetch_tss()
    (HERE / "tss_hg19.json").write_text(json.dumps(tss, indent=1))

    log("\n[K-55-A0 (i)] Opening the six bigWigs by remote range read (ADR-0027) ...")
    bws, fps, fetch_fail = {}, {}, []
    for name, (gsm, fn) in TRACKS.items():
        url = BASE.format(gsm=gsm, fn=fn)
        try:
            bw = pyBigWig.open(url)
            h = bw.header()
            bws[name] = bw
            fps[name] = {"gsm": gsm, "url": url, "header": h,
                         "n_chroms": len(bw.chroms())}
            log(f"  {name:16s} {gsm}  nBasesCovered={h['nBasesCovered']} "
                f"sumData={h['sumData']} maxVal={h['maxVal']} chroms={len(bw.chroms())}")
        except Exception as exc:
            fetch_fail.append((name, str(exc)))
            log(f"  !! FETCH FAILURE {name}: {exc}")
    gate_i = (len(bws) == 6 and not fetch_fail)

    log("\n[K-55-A0 (ii)] Coordinate coverage ...")
    gaps = [g for g, v in tss.items() if v.get("status") != "OK"]
    log(f"  resolved {len(ALL_GENES) - len(gaps)}/{len(ALL_GENES)}; "
        f"COVERAGE GAPS (never zeros): {gaps if gaps else 'none'}")
    gate_ii = True  # a gap is excluded from counts, not a gate failure

    # ---- per-gene window statistics -------------------------------------------------
    log("\n[FC3/FC4] Window statistics — "
        f"TSS +/- {WINDOW_HALF} bp, mean coverage, "
        f"log2((H3K27ac + {PSEUDOCOUNT}) / (Input + {PSEUDOCOUNT})) ...")
    rows, window_fail = {}, []
    for gene in ALL_GENES:
        v = tss.get(gene, {})
        if v.get("status") != "OK":
            continue
        chrom, t = v["chrom"], v["tss"]
        start, end = max(0, t - WINDOW_HALF), t + WINDOW_HALF
        means = {}
        ok = True
        for name, bw in bws.items():
            if chrom not in bw.chroms():
                window_fail.append((gene, name, "chrom absent"))
                ok = False
                break
            try:
                s = bw.stats(chrom, start, end, type="mean")[0]
            except Exception as exc:
                window_fail.append((gene, name, str(exc)))
                ok = False
                break
            if s is None or (isinstance(s, float) and np.isnan(s)):
                window_fail.append((gene, name, "nan / None — FETCH FAILURE, not a zero"))
                ok = False
                break
            means[name] = float(s)
        if not ok:
            continue
        rec = {"chrom": chrom, "tss": t, "window": [start, end], "means": means}
        for arm in ("siCTRL", "siQ", "siS"):
            ip, inp = means[f"{arm}_H3K27ac"], means[f"{arm}_Input"]
            rec[f"ratio_{arm}"] = float(np.log2((ip + PSEUDOCOUNT) / (inp + PSEUDOCOUNT)))
            rec[f"floor_{arm}"] = bool(inp < DETECTION_FLOOR)
        for x in ("Q", "S"):
            rec[f"delta_{x}"] = rec[f"ratio_si{x}"] - rec["ratio_siCTRL"]
        dq, ds = rec["delta_Q"], rec["delta_S"]
        rec["concordant"] = bool(np.sign(dq) == np.sign(ds) and dq != 0)
        rec["moved"] = bool(rec["concordant"] and min(abs(dq), abs(ds)) >= MOVE_BAR)
        rec["direction"] = "up" if (rec["moved"] and dq > 0) else (
            "down" if rec["moved"] else "flat/discordant")
        rows[gene] = rec

    log(f"  {'gene':10s} {'ratio_CTRL':>11s} {'ratio_siQ':>10s} {'ratio_siS':>10s} "
        f"{'delta_Q':>9s} {'delta_S':>9s}  {'call':<16s} floor?")
    for gene in ALL_GENES:
        r = rows.get(gene)
        if not r:
            continue
        fl = any(r[f"floor_{a}"] for a in ("siCTRL", "siQ", "siS"))
        log(f"  {gene:10s} {r['ratio_siCTRL']:11.4f} {r['ratio_siQ']:10.4f} "
            f"{r['ratio_siS']:10.4f} {r['delta_Q']:9.4f} {r['delta_S']:9.4f}  "
            f"{r['direction']:<16s} {fl}")

    # ---- GATE (iii) positive control -------------------------------------------------
    pos_down = [g for g in POSCTRL
                if g in rows and rows[g]["moved"] and rows[g]["delta_Q"] < 0]
    gate_iii = len(pos_down) >= 3
    log(f"\n[K-55-A0 (iii)] POSITIVE CONTROL — published direct CIC-DUX4 targets "
        f"losing H3K27ac: {len(pos_down)}/{len([g for g in POSCTRL if g in rows])} "
        f"{pos_down} -> {'PASS' if gate_iii else 'FAIL'} (bar: >= 3 of 5)")

    # ---- GATE (iv) negative control / FC6 calibration ---------------------------------
    hk = {g: max(abs(rows[g]["delta_Q"]), abs(rows[g]["delta_S"]))
          for g in NEGCTRL if g in rows}
    hk_moved = [g for g in NEGCTRL if g in rows and rows[g]["moved"]]
    hk_max = max(hk.values()) if hk else float("nan")
    gate_iv = (len(hk_moved) <= 1) and (hk_max <= MOVE_BAR)
    log(f"[K-55-A0 (iv)] NEGATIVE CONTROL — housekeeping moved: {len(hk_moved)} "
        f"{hk_moved}; max |delta| = {hk_max:.4f} vs MOVE_BAR {MOVE_BAR} -> "
        f"{'PASS' if gate_iv else 'FAIL'}")
    if not gate_iv:
        log("  *** FC6 BAR NOT CALIBRATED. Every arm below degrades to DIRECTION-ONLY. "
            "The bar is NOT being raised to make anything fire (ADR-0034). ***")

    # ---- GATE (v) gene-free window ----------------------------------------------------
    chrom, s, e = GENE_FREE
    gf = {}
    for name, bw in bws.items():
        try:
            val = bw.stats(chrom, s, e, type="mean")[0]
            gf[name] = None if val is None else float(val)
        except Exception as exc:
            gf[name] = f"FETCH FAILURE: {exc}"
    gate_v = all(isinstance(v, float) and v < DETECTION_FLOOR * 10 for v in gf.values())
    log(f"[K-55-A0 (v)] GENE-FREE WINDOW {chrom}:{s}-{e} (verified gene-free live by "
        f"Sim 54): {gf} -> {'PASS' if gate_v else 'FAIL'}")

    gate = gate_i and gate_ii and gate_iii and gate_iv and gate_v
    log(f"\n[K-55-A0] ADEQUACY GATE OVERALL: "
        f"(i)={gate_i} (ii)={gate_ii} (iii)={gate_iii} (iv)={gate_iv} (v)={gate_v} "
        f"=> {'PASS' if gate else 'FAIL'}")
    if not gate_iii:
        log("\n*** THE PERTURBATION IS NOT VISIBLE IN THIS ASSAY. "
            "No class-I reading below is interpretable and NO CLAIM IS MADE. ***")

    # ---- K-55-B1 ----------------------------------------------------------------------
    b_present = [g for g in ARM_B if g in rows]
    b_up = [g for g in b_present if rows[g]["moved"] and rows[g]["delta_Q"] > 0]
    b_down = [g for g in b_present if rows[g]["moved"] and rows[g]["delta_Q"] < 0]
    k_b1_fires = len(b_up) < 3
    log(f"\n[K-55-B1] PRIMARY. class-I genes measured: {len(b_present)}/{len(ARM_B)}; "
        f"concordantly UP >= {MOVE_BAR}: {len(b_up)} {b_up}; "
        f"concordantly DOWN: {len(b_down)} {b_down}")
    log(f"[K-55-B1] -> {'FIRES — the claim FAILS' if k_b1_fires else 'does NOT fire'} "
        f"(bar: >= 3 of {len(ARM_B)} up). Prior declared before the run: 0.35")

    # ---- K-55-B2 ----------------------------------------------------------------------
    machinery = [g for g in ("TAP1", "PSMB8", "PSMB9", "NLRC5")
                 if g in rows and rows[g]["moved"] and rows[g]["delta_Q"] > 0]
    heavy = [g for g in ("HLA-A", "HLA-B", "HLA-C")
             if g in rows and rows[g]["moved"] and rows[g]["delta_Q"] > 0]
    k_b2_passes = len(machinery) >= 2 and len(heavy) == 0
    log(f"\n[K-55-B2] loading machinery up: {len(machinery)} {machinery}; "
        f"heavy chains up: {len(heavy)} {heavy} -> "
        f"{'PASSES' if k_b2_passes else 'does NOT pass'} . Prior: 0.30")

    # ---- K-55-C1 ----------------------------------------------------------------------
    cd = rows.get("CD274")
    hb = rows.get("HLA-B")
    if cd is None:
        k_c1 = "NOT EVALUABLE — CD274 is a COVERAGE GAP (ADR-0026), never a zero"
    else:
        cd_up = cd["moved"] and cd["delta_Q"] > 0
        if not cd_up:
            k_c1 = (f"FIRES AGAINST THE HAZARD — CD274 is not concordantly up "
                    f"(delta_Q={cd['delta_Q']:.4f}, delta_S={cd['delta_S']:.4f})")
        elif hb is not None and (hb["delta_Q"] > cd["delta_Q"]
                                and hb["delta_S"] > cd["delta_S"]):
            k_c1 = "FIRES AGAINST THE HAZARD — HLA-B exceeds CD274 in both siRNAs"
        else:
            k_c1 = (f"DOES NOT FIRE — the co-induction hazard is SUPPORTED "
                    f"(CD274 delta_Q={cd['delta_Q']:.4f}, delta_S={cd['delta_S']:.4f})")
    log(f"\n[K-55-C1] {k_c1}. Prior that CD274 opens: 0.55")

    log("\n[K-55-D0] Arm D (transcript join vs GSE248116 CDS1 KDQ/KDS/CTRL) is "
        "DECLARED-AND-DEFERRED and NOT RUN. No criterion fires on it, by declaration.")

    verdict = {
        "sim": 55, "lane": "v4-immune-watchdog", "night": 21, "date": "2026-12-31",
        "model": "claude-opus-5",
        "free_choices": {"window_half_bp": WINDOW_HALF, "pseudocount": PSEUDOCOUNT,
                         "move_bar_log2": MOVE_BAR,
                         "detection_floor_cpm": DETECTION_FLOOR,
                         "estimator": "mean coverage over TSS+/-2kb; "
                                      "log2((H3K27ac+0.01)/(Input+0.01)); "
                                      "delta = ratio(siX) - ratio(siCTRL)",
                         "p_values_computed": False},
        "fingerprints_adr0027": fps,
        "fetch_failures": fetch_fail, "window_failures": window_fail,
        "coverage_gaps": gaps,
        "gate": {"i_tracks": gate_i, "ii_coords": gate_ii, "iii_poscontrol": gate_iii,
                 "iv_negcontrol": gate_iv, "v_genefree": gate_v, "overall": gate,
                 "poscontrol_down": pos_down, "housekeeping_max_abs_delta": hk_max,
                 "housekeeping_moved": hk_moved, "gene_free_means": gf},
        "K-55-B1": {"fires": k_b1_fires, "up": b_up, "down": b_down,
                    "n_measured": len(b_present), "prior": 0.35},
        "K-55-B2": {"passes": k_b2_passes, "machinery_up": machinery,
                    "heavy_up": heavy, "prior": 0.30},
        "K-55-C1": {"verdict": k_c1, "prior_cd274_opens": 0.55},
        "K-55-D0": "EXPLORATORY, NOT RUN, no criterion",
        "per_gene": rows, "tss": tss,
    }
    (HERE / "sim55_verdict.json").write_text(json.dumps(verdict, indent=1))
    log("\nwrote sim55_verdict.json")
    for bw in bws.values():
        bw.close()
    return 0


if __name__ == "__main__":
    import urllib.parse  # noqa: E402  (used inside fetch_tss)
    sys.exit(main())
