#!/usr/bin/env python
"""Sim 16, part 2 — the same BCOR-vs-PTCH1 contrast in PRIMARY TUMOURS, not cell lines.

Part 1 (`run_bcor_ptch1.py`) returned **NOT TESTABLE**: in DepMap the PTCH1-altered positive control
shows no SHH target elevation either (+0.19, p = 0.237) and GLI1 sits at ~0.7-1.0 log2(TPM+1) in every
genotype group, i.e. canonical SHH is effectively off in all of them. That is the predicted monoculture
limitation — canonical SHH is **ligand-dependent and paracrine**, and the stroma that supplies the
ligand is absent from a cell line.

Primary tumours have that stroma. This part therefore re-runs the identical three-arm contrast on
**TCGA PanCancer Atlas** (32 studies, cBioPortal public API), where the positive control has a chance
of working.

SAME PRE-REGISTERED KILL CRITERION (FH-BCOR.2) and the SAME CONTROL GATE:

  K-BP   BCOR-mutant / PTCH1-wild-type tumours show no elevation of SHH target genes relative to
         tumours mutant in neither => the BCOR -> SHH -> SMO-inhibitor node dies.

  CONTROL GATE  interpretable only if the PTCH1-mutant / BCOR-wild-type arm DOES show SHH target
         elevation. If it does not here either, the conclusion is that this contrast cannot be made
         with available public data at all — which is a finding about the lead's testability, not
         about BCOR.

Real data only: cBioPortal public API, live. Writes nothing on failure.
Research simulation / hypothesis generation. Not medical advice, not a treatment recommendation.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np
import pandas as pd
import requests
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(exist_ok=True)

BASE = "https://www.cbioportal.org/api"
HDR = {"User-Agent": "research-client/1.0", "accept": "application/json",
       "Content-Type": "application/json"}

ALTERED = ["BCOR", "PTCH1", "SUFU"]
READOUT = ["GLI1", "HHIP", "PTCH2", "GLI2", "SMO", "PTCH1"]
SHH_CORE = ["GLI1", "HHIP", "PTCH2"]   # composite; PTCH1 reported separately (it is also altered)


def log(m: str = "") -> None:
    print(m, flush=True)


def get(path: str, **kw):
    r = requests.get(BASE + path, headers=HDR, timeout=180, **kw)
    r.raise_for_status()
    return r.json()


def post(path: str, payload, **kw):
    r = requests.post(BASE + path, headers=HDR, json=payload, timeout=300, **kw)
    r.raise_for_status()
    return r.json()


def main() -> int:
    log("Sim 16 part 2 — BCOR vs PTCH1 on SHH output, in PRIMARY TUMOURS (TCGA PanCancer Atlas)")

    cache = DATA / "cbioportal_shh_panel.json"
    if cache.exists():
        blob = json.loads(cache.read_text())
        log(f"  using cache {cache.name} (retrieved {blob['retrieved']})")
    else:
        genes = {g["hugoGeneSymbol"]: g["entrezGeneId"]
                 for g in post("/genes/fetch?geneIdType=HUGO_GENE_SYMBOL",
                               sorted(set(ALTERED + READOUT)))}
        missing = [g for g in set(ALTERED + READOUT) if g not in genes]
        if missing:
            raise SystemExit(f"cBioPortal did not resolve: {missing}. Not substituting data.")
        log(f"  resolved entrez ids: {genes}")

        studies = sorted(s["studyId"] for s in get("/studies?pageSize=1000")
                         if s["studyId"].endswith("_tcga_pan_can_atlas_2018"))
        log(f"  TCGA PanCancer Atlas studies: {len(studies)}")

        records, failures = [], []
        for i, st in enumerate(studies, 1):
            try:
                profiles = {p["molecularProfileId"] for p in get(f"/studies/{st}/molecular-profiles")}
                mut_prof = f"{st}_mutations"
                z_prof = next((p for p in [
                    f"{st}_rna_seq_v2_mrna_median_all_sample_Zscores",
                    f"{st}_rna_seq_v2_mrna_median_Zscores"] if p in profiles), None)
                if mut_prof not in profiles or z_prof is None:
                    failures.append(f"{st}: missing mutation or mRNA z-score profile")
                    continue
                muts = post(f"/molecular-profiles/{mut_prof}/mutations/fetch?projection=ID",
                            {"sampleListId": f"{st}_all",
                             "entrezGeneIds": [genes[g] for g in ALTERED]})
                zs = post(f"/molecular-profiles/{z_prof}/molecular-data/fetch",
                          {"sampleListId": f"{st}_all",
                           "entrezGeneIds": [genes[g] for g in READOUT]})
                records.append({"study": st, "z_profile": z_prof,
                                "mutations": [{"sampleId": m["sampleId"],
                                               "entrezGeneId": m["entrezGeneId"]} for m in muts],
                                "zscores": [{"sampleId": d["sampleId"],
                                             "entrezGeneId": d["entrezGeneId"],
                                             "value": d.get("value")} for d in zs]})
                log(f"  [{i:2d}/{len(studies)}] {st:<42} muts={len(muts):<5} z={len(zs)}")
            except Exception as exc:
                failures.append(f"{st}: {type(exc).__name__}: {exc}")
                log(f"  [{i:2d}/{len(studies)}] {st:<42} FAILED: {exc}")
            time.sleep(0.2)
        if not records:
            raise SystemExit("No study returned data — reporting the failure, not substituting data.")
        blob = {"retrieved": time.strftime("%Y-%m-%d"), "genes": genes,
                "records": records, "failures": failures}
        cache.write_text(json.dumps(blob))
        log(f"  cached -> {cache.name}; failures: {len(failures)}")

    genes = blob["genes"]
    id2sym = {v: k for k, v in genes.items()}

    rows = []
    for rec in blob["records"]:
        mut_by_sample: dict[str, set] = {}
        for m in rec["mutations"]:
            mut_by_sample.setdefault(m["sampleId"], set()).add(id2sym.get(m["entrezGeneId"]))
        z_by_sample: dict[str, dict] = {}
        for d in rec["zscores"]:
            if d["value"] is None:
                continue
            z_by_sample.setdefault(d["sampleId"], {})[id2sym.get(d["entrezGeneId"])] = d["value"]
        for s, z in z_by_sample.items():
            muts = mut_by_sample.get(s, set())
            bcor = "BCOR" in muts
            hh = ("PTCH1" in muts) or ("SUFU" in muts)
            grp = ("both altered" if bcor and hh else
                   "BCOR-mut / PTCH1-WT" if bcor else
                   "PTCH1(or SUFU)-mut / BCOR-WT" if hh else "neither")
            core = [z[g] for g in SHH_CORE if g in z]
            rows.append({"study": rec["study"], "sample": s, "group": grp,
                         "SHH_core_z": float(np.mean(core)) if core else np.nan,
                         **{f"z_{g}": z.get(g, np.nan) for g in READOUT}})
    df = pd.DataFrame(rows).dropna(subset=["SHH_core_z"])
    log(f"\n  samples with SHH z-scores: {len(df):,} across {df['study'].nunique()} studies")
    log(f"  group sizes: {df['group'].value_counts().to_dict()}")

    ref = df[df["group"] == "neither"]["SHH_core_z"]
    summary = []
    log(f"\n[SHH OUTPUT] composite = mean mRNA z-score over {SHH_CORE} (PTCH1 reported separately)")
    for name in ["BCOR-mut / PTCH1-WT", "PTCH1(or SUFU)-mut / BCOR-WT", "both altered", "neither"]:
        v = df[df["group"] == name]["SHH_core_z"]
        if v.empty:
            continue
        ent = {"group": name, "n": int(v.size), "median_SHH_core_z": float(v.median()),
               "mean_SHH_core_z": float(v.mean()),
               "delta_median_vs_neither": float(v.median() - ref.median())}
        if name != "neither":
            u = stats.mannwhitneyu(v, ref, alternative="greater")
            ent["mwu_p_greater_than_neither"] = float(u.pvalue)
            ent["cliffs_delta_vs_neither"] = float(
                2 * u.statistic / (v.size * ref.size) - 1)
        summary.append(ent)
        log(f"  {name:<32} n={v.size:<6} median z {v.median():+.3f}  "
            f"Δ {ent['delta_median_vs_neither']:+.3f}"
            + (f"  one-sided p={ent['mwu_p_greater_than_neither']:.2e}"
               f"  Cliff's δ={ent['cliffs_delta_vs_neither']:+.3f}" if name != "neither" else ""))

    log("\n  per-gene median z by group:")
    log(f"  {'gene':<8}" + "".join(f"{n[:14]:>16}" for n in
                                   ["BCOR-mut", "PTCH1-mut", "both", "neither"]))
    per_gene = {}
    for g in READOUT:
        vals = {}
        for name, lbl in [("BCOR-mut / PTCH1-WT", "BCOR-mut"),
                          ("PTCH1(or SUFU)-mut / BCOR-WT", "PTCH1-mut"),
                          ("both altered", "both"), ("neither", "neither")]:
            v = df[df["group"] == name][f"z_{g}"].dropna()
            vals[lbl] = float(v.median()) if not v.empty else np.nan
        per_gene[g] = vals
        log(f"  {g:<8}" + "".join(f"{vals[k]:>16.3f}" for k in
                                  ["BCOR-mut", "PTCH1-mut", "both", "neither"]))

    # Mutation burden is the obvious confounder: BCOR and PTCH1 mutations both concentrate in
    # hypermutated tumours, which differ in expression for unrelated reasons. Report the per-study
    # paired view so a pan-cancer composition effect cannot masquerade as a pathway effect.
    log("\n  per-study check (studies with >= 5 BCOR-mut samples) — "
        "Δ median SHH-core z vs that study's own 'neither':")
    per_study = []
    for st, sub in df.groupby("study"):
        b = sub[sub["group"] == "BCOR-mut / PTCH1-WT"]["SHH_core_z"]
        p = sub[sub["group"] == "PTCH1(or SUFU)-mut / BCOR-WT"]["SHH_core_z"]
        n = sub[sub["group"] == "neither"]["SHH_core_z"]
        if b.size < 5 or n.size < 20:
            continue
        per_study.append({"study": st, "n_bcor": int(b.size), "n_ptch1": int(p.size),
                          "n_neither": int(n.size),
                          "delta_bcor": float(b.median() - n.median()),
                          "delta_ptch1": float(p.median() - n.median()) if p.size else np.nan})
        log(f"    {st:<42} BCOR n={b.size:<4} Δ={b.median()-n.median():+.3f}   "
            f"PTCH1 n={p.size:<4} Δ="
            + (f"{p.median()-n.median():+.3f}" if p.size else "  n/a"))

    by = {s["group"]: s for s in summary}
    ctrl = by.get("PTCH1(or SUFU)-mut / BCOR-WT", {})
    bcor = by.get("BCOR-mut / PTCH1-WT", {})
    control_ok = bool(ctrl.get("delta_median_vs_neither", 0) > 0
                      and ctrl.get("mwu_p_greater_than_neither", 1) < 0.05)
    bcor_pos = bool(bcor.get("delta_median_vs_neither", 0) > 0
                    and bcor.get("mwu_p_greater_than_neither", 1) < 0.05)
    n_studies_bcor_up = sum(1 for r in per_study if r["delta_bcor"] > 0)

    verdict = {
        "control_PTCH1_arm_elevated": control_ok,
        "BCOR_arm_elevated": bcor_pos,
        "n_studies_with_bcor_up": n_studies_bcor_up,
        "n_studies_tested": len(per_study),
    }
    if not control_ok:
        verdict["verdict"] = ("NOT TESTABLE even in primary tumours — the PTCH1-mutant positive "
                              "control does not raise SHH output either. The contrast cannot be made "
                              "with available public data; this is a finding about the lead's "
                              "TESTABILITY, not about BCOR.")
    elif not bcor_pos:
        verdict["verdict"] = ("K-BP FIRES — the control works in primary tumours and BCOR-mutant / "
                              "PTCH1-wild-type tumours show no SHH target elevation. FH-BCOR.2 dies.")
    else:
        verdict["verdict"] = ("K-BP does not fire — BCOR-mutant / PTCH1-wild-type tumours do show "
                              "elevated SHH output independent of PTCH1.")
    log("\n[VERDICT]\n  " + verdict["verdict"])

    out = {"sim": 16, "part": 2, "source": "cBioPortal public API, TCGA PanCancer Atlas",
           "retrieved": blob["retrieved"], "study_failures": blob["failures"],
           "n_samples": int(len(df)), "n_studies": int(df["study"].nunique()),
           "shh_core_genes": SHH_CORE, "summary": summary, "per_gene_median_z": per_gene,
           "per_study": per_study, "verdict": verdict}
    (HERE / "results_tumour_cohort.json").write_text(json.dumps(out, indent=2, default=str))
    df.to_csv(HERE / "tcga_shh_by_genotype_samples.csv.gz", index=False, compression="gzip")
    pd.DataFrame(summary).to_csv(HERE / "tcga_shh_output_by_genotype.csv", index=False)
    log("\nWrote results_tumour_cohort.json + two CSVs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
