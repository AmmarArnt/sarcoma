#!/usr/bin/env python3
"""Sim 11 - Does the research-assist retrieval layer actually find this project's evidence?

QUESTION
    The evidence-refresh lane (ADR-0020) is bottlenecked on reading. Given a project
    question and a pile of PubMed hits, can `scripts/research_models.py rank` put the
    paper that matters at the top - or does it just reshuffle noise?

METHOD (a held-out retrieval evaluation, not a demo)
    The repo has already paid the human/agent cost of deciding which papers are
    load-bearing: protocol-v4's bibliography names them explicitly. Those PMIDs are the
    GOLD set. For each question we:
      1. run a topic-level PubMed query via E-utilities (real, live, this run);
      2. check the gold PMID is even in the returned pool (the recall CEILING - a
         retrieval model cannot rank what the query never returned);
      3. rank the pool with MedCPT bi-encoder (retrieval) and then with the MedCPT
         cross-encoder (rerank);
      4. record where the gold PMID landed under each.

    The queries are written at topic level from the project's own question list. They
    never contain the gold paper's title, its PMID, or a phrase unique to it.

    TWO ARMS, because the first run showed the binding constraint is the POOL, not the
    ranker. PubMed's own default ordering buried SARC028 at hit 78 of 81.
      - narrow (retmax 60): what a normal hand-run query returns.
      - wide   (retmax 500): fetch wide, let the ranker order.
    Comparing the arms is the point: it tells the refresh lane which knob matters.

WHAT THIS CAN AND CANNOT SHOW
    CAN:  whether the layer re-finds evidence this project already judged load-bearing,
          i.e. whether it is safe to use it to order a reading queue.
    CANNOT: whether it discovers evidence the project has never seen. Gold here is the
          repo's own prior selection, so this measures agreement with past judgment,
          not novelty. A high score means "trustworthy as a triage aid", not "can
          replace the refresh lane".
    A rank is not an evidence tier and not a verification (ADR-0020 still governs).

Run: .venv/bin/python sims/11-literature-triage-retrieval/run_literature_triage.py
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import date
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parent
ROOT = SIM_DIR.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import pubmed_fetch  # noqa: E402
import research_models as rm  # noqa: E402

DATA = SIM_DIR / "data"
#: (arm name, retmax). narrow = a typical hand query; wide = fetch-wide/rank-deep.
ARMS: list[tuple[str, int]] = [("narrow", 60), ("wide", 500)]
RERANK_TOP = 40      # how many the cross-encoder re-scores (its cost is per-pair)

# Each gold PMID is quoted from protocol-v4's Bibliography / findings-ranking.md, where
# the project already declared it load-bearing. `why` records that provenance.
QUESTIONS: list[dict] = [
    {
        "id": "Q1-mhc1-p300",
        "question": "Does CIC::DUX4 suppress MHC class I, and does p300/CBP inhibition restore it?",
        "pubmed_query": '(CIC-DUX4 OR "CIC::DUX4" OR "CIC rearranged") AND sarcoma',
        "gold": ["41299516"],
        "why": "protocol-v4 Bibliography: 'load-bearing for v4 #3a'",
    },
    {
        "id": "Q2-p300-requirement",
        "question": "Is the CIC-DUX4 fusion transcriptionally dependent on p300/CBP co-activators?",
        "pubmed_query": '("CIC-DUX4" OR "CIC::DUX4") AND (p300 OR CBP OR acetylation OR coactivator)',
        "gold": ["34642317", "38275898"],
        "why": "protocol-v4: CIC-DUX4 requires p300/CBP; iP300w/A-485 reverse acetylation",
    },
    {
        "id": "Q3-dux4-stat1-isg",
        "question": "Does DUX4 antagonise STAT1 and block interferon-stimulated gene / MHC-I induction?",
        "pubmed_query": "DUX4 AND (STAT1 OR interferon OR ISG OR immune evasion)",
        "gold": ["37092726"],
        "why": "protocol-v4: DUX4-STAT1 blocks IFN-gamma MHC-I induction",
    },
    {
        "id": "Q4-mcl1-tumoroid",
        "question": "Is MCL1 a dependency in CIC::DUX4 round-cell tumour models?",
        "pubmed_query": '("CIC::DUX4" OR "CIC-DUX4" OR "round cell sarcoma") AND (MCL1 OR "MCL-1" OR tumoroid OR organoid)',
        "gold": ["40841513", "40841360"],
        "why": "protocol-v4: CIC::DUX4 tumoroids identify MCL1 as a target",
    },
    {
        "id": "Q5-hmga2-igf1r",
        "question": "Is there an HMGA2 / IGF2BP / IGF1R-AKT-mTOR axis in CIC-DUX4 sarcoma?",
        "pubmed_query": '("CIC-DUX4" OR "CIC::DUX4") AND (HMGA2 OR IGF1R OR IGF2BP OR mTOR OR trabectedin)',
        "gold": ["34903601"],
        "why": "protocol-v4: HMGA2/IGF2BP/IGF2/IGF1R/AKT-mTOR axis in CDS PDX",
    },
    {
        "id": "Q6-sarc028",
        "question": "What was the response rate to pembrolizumab monotherapy in advanced soft-tissue sarcoma?",
        "pubmed_query": "pembrolizumab AND sarcoma AND (phase 2 OR multicentre OR multicenter)",
        "gold": ["28988646"],
        "why": "protocol-v4 / v4 summary: SARC028, the anchor for sarcoma checkpoint reality",
    },
    {
        "id": "Q7-dual-icb-case",
        "question": "Has combined checkpoint blockade been reported in a CIC::DUX4 sarcoma patient?",
        "pubmed_query": '("CIC::DUX4" OR "CIC-DUX4") AND (nivolumab OR relatlimab OR immunotherapy OR checkpoint)',
        "gold": ["40128305"],
        "why": "protocol-v4: CIC::DUX4 dual-ICB case, npj Precis Oncol 2025",
    },
    {
        "id": "Q8-atbc-harm",
        "question": "Did beta-carotene supplementation increase lung cancer incidence in smokers?",
        "pubmed_query": "beta carotene AND (lung cancer) AND (supplementation OR prevention trial)",
        "gold": ["8127329"],
        "why": "V2 harm signal: the ATBC trial, cited in every antioxidant caveat",
    },
    {
        "id": "Q9-fermented-foods",
        "question": "Do fermented foods lower inflammatory markers and raise microbiome diversity?",
        "pubmed_query": "fermented food diet AND (microbiome OR microbiota) AND inflammation",
        "gold": ["34256014"],
        "why": "V4 microbiome: Wastyk 2021 (a prior run cited a WRONG PMID here - corrected in v3)",
    },
    {
        "id": "Q10-hyperthermia-sts",
        "question": "Does adding regional hyperthermia to chemotherapy improve outcomes in soft-tissue sarcoma?",
        "pubmed_query": "regional hyperthermia AND soft tissue sarcoma AND (randomised OR randomized OR chemotherapy)",
        "gold": [],  # intentionally open: protocol-v4 tags this one `[PMID VERIFY]`
        "why": "M7 modality: EORTC 62961-ESHO 95 - protocol-v4 carries it as [PMID VERIFY], "
               "so this question tests the pipeline where the repo has NO confirmed PMID",
    },
]


def rank_pool(question: str, records: list[dict]) -> tuple[list[dict], list[dict]]:
    """Return (retrieval_ranked, rerank_ranked) copies of `records`."""
    import torch

    articles = [(r["title"], r["abstract"]) for r in records]
    q = rm._encode("medcpt_query", [question], 1)
    a = rm._encode("medcpt_article", articles, 8)
    scores = (q @ a.T)[0]
    order = scores.argsort(descending=True).tolist()
    retrieval = [
        {**records[j], "retrieval_score": round(float(scores[j]), 4), "retrieval_rank": n + 1}
        for n, j in enumerate(order)
    ]

    head = retrieval[:RERANK_TOP]
    tok, model = rm._load("medcpt_rerank")
    pairs = [[question, f"{r['title']} {r['abstract']}"] for r in head]
    logits = []
    for i in range(0, len(pairs), 8):
        enc = tok(pairs[i : i + 8], truncation=True, padding=True,
                  max_length=512, return_tensors="pt")
        logits.extend(model(**enc).logits.squeeze(-1).tolist())
    for r, s in zip(head, logits):
        r["rerank_score"] = round(float(s), 4)
    reranked = sorted(head, key=lambda r: -r["rerank_score"])
    for n, r in enumerate(reranked, 1):
        r["rerank_rank"] = n
    del torch
    return retrieval, reranked


def arm_summary(rows: list[dict], arm: str) -> dict:
    a = [r for r in rows if r["arm"] == arm and r["gold_pmid"].isdigit()]
    in_pool = [r for r in a if r["in_pool"] is True]
    def at(k: int, field: str) -> int:
        return sum(1 for r in in_pool if isinstance(r[field], int) and r[field] <= k)
    return {
        "arm": arm,
        "gold_total": len(a),
        "gold_in_pool": len(in_pool),
        "retrieval_top1": at(1, "retrieval_rank"),
        "retrieval_top5": at(5, "retrieval_rank"),
        "rerank_top1": at(1, "rerank_rank"),
        "rerank_top5": at(5, "rerank_rank"),
        "rerank_top10": at(10, "rerank_rank"),
    }


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    rows: list[dict] = []
    pool_meta: list[dict] = []

    for arm, retmax in ARMS:
        sys.stderr.write(f"\n########## ARM: {arm} (retmax={retmax}) ##########\n")
        for q in QUESTIONS:
            sys.stderr.write(f"\n=== {arm} / {q['id']} ===\n")
            pmids = pubmed_fetch.esearch(q["pubmed_query"], retmax, None, None)
            records = [r for r in pubmed_fetch.efetch(pmids) if r["has_abstract"]]
            (DATA / f"{arm}_{q['id']}.jsonl").write_text(
                "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
                encoding="utf-8",
            )
            # Where PubMed's OWN relevance ordering put each gold paper - the baseline
            # the neural layer has to beat.
            esearch_pos = {g: (pmids.index(g) + 1 if g in pmids else None) for g in q["gold"]}
            sys.stderr.write(f"pool: {len(pmids)} pmids, {len(records)} with abstracts\n")
            pool_meta.append({
                "arm": arm, "retmax": retmax, "question_id": q["id"],
                "pubmed_query": q["pubmed_query"], "pmids_returned": len(pmids),
                "with_abstract": len(records), "esearch_position": esearch_pos,
                "accessed": today,
            })
            if len(records) < 2:
                sys.stderr.write("pool too small to rank - recorded, skipped\n")
                continue

            retrieval, reranked = rank_pool(q["question"], records)
            rr = {r["pmid"]: r["retrieval_rank"] for r in retrieval}
            xr = {r["pmid"]: r["rerank_rank"] for r in reranked}

            targets = q["gold"] or ["(none - repo has no confirmed PMID)"]
            for gold in targets:
                rows.append({
                    "arm": arm,
                    "retmax": retmax,
                    "question_id": q["id"],
                    "gold_pmid": gold,
                    "in_pool": (gold in rr) if q["gold"] else "",
                    "pool_size": len(records),
                    "pubmed_esearch_position": esearch_pos.get(gold, "") or "",
                    "retrieval_rank": rr.get(gold, ""),
                    "rerank_rank": xr.get(gold, ""),
                    "reranked_pool": min(len(retrieval), RERANK_TOP),
                    "top1_pmid_after_rerank": reranked[0]["pmid"],
                    "top1_title_after_rerank": reranked[0]["title"][:160],
                    "why_gold": q["why"],
                })
                sys.stderr.write(
                    f"gold {gold}: pubmed_pos={esearch_pos.get(gold, '-')} "
                    f"retrieval={rr.get(gold, '-')} rerank={xr.get(gold, '-')}\n"
                )

            with (SIM_DIR / f"ranking_{arm}_{q['id']}.csv").open(
                "w", newline="", encoding="utf-8"
            ) as fh:
                w = csv.writer(fh)
                w.writerow(["rerank_rank", "rerank_score", "retrieval_rank", "retrieval_score",
                            "pmid", "year", "journal", "title"])
                for r in reranked:
                    w.writerow([r["rerank_rank"], r["rerank_score"], r["retrieval_rank"],
                                r["retrieval_score"], r["pmid"], r["year"], r["journal"],
                                r["title"]])

    with (SIM_DIR / "gold_recovery.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    summaries = [arm_summary(rows, arm) for arm, _ in ARMS]
    (SIM_DIR / "summary.json").write_text(
        json.dumps({"accessed": today, "arms": dict(ARMS), "rerank_top": RERANK_TOP,
                    "results": summaries}, indent=2), encoding="utf-8")
    (SIM_DIR / "pool_manifest.json").write_text(
        json.dumps({"accessed": today, "rerank_top": RERANK_TOP, "pools": pool_meta},
                   indent=2), encoding="utf-8")

    sys.stderr.write("\n=== SUMMARY ===\n")
    for s in summaries:
        sys.stderr.write(
            f"{s['arm']:<7} retmax={dict(ARMS)[s['arm']]:<4} "
            f"gold_in_pool={s['gold_in_pool']}/{s['gold_total']}  "
            f"retrieval top1={s['retrieval_top1']} top5={s['retrieval_top5']}  "
            f"rerank top1={s['rerank_top1']} top5={s['rerank_top5']} "
            f"top10={s['rerank_top10']}\n"
        )
    sys.stderr.write("wrote gold_recovery.csv, summary.json, pool_manifest.json, "
                     "per-question ranking_*.csv\n")


if __name__ == "__main__":
    main()
