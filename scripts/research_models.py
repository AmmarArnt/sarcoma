#!/usr/bin/env python3
"""Research-assist model layer: biomedical retrieval, similarity and entailment triage.

Companion to `scripts/openmed_ner.py`. That script answers "is this a real biomedical
term?" (grounding). This one answers four *navigation* questions the project asks
constantly and currently answers by hand:

    dedupe    Are these two findings the same finding?        (orchestrator intake, ADR-0009)
    rank      Which of these abstracts is worth reading?      (evidence-refresh lane, ADR-0020)
    transfer  How far is this paper from THIS tumour?         (Directness ladder, docs/10)
    entail    Does this source text support / refute a claim? (the [VERIFY] gate, ADR-0020)

WHAT THIS LAYER IS NOT (read before using any number it prints):
  - A cosine similarity is NOT an evidence tier. A relevance score is NOT a citation.
    An entailment probability is NOT a verification. Tier, citation and verification
    still come from the agent reading a real source (docs/09), exactly as before.
  - `entail` is a TRIAGE aid: it ranks which claim/source pairs a human should read
    first. A high entailment score never promotes a `[VERIFY]` claim; only reading the
    live source does (ADR-0020).
  - `transfer` outputs a topical-similarity PRIOR, not a Directness rung. Rungs P0-P4
    are assigned by mechanism, not by text similarity (docs/10).
  - None of these models knows that a drug was withdrawn or a trial closed. Perishable
    status is re-verified live, every session (golden rule 1).
  - This is not a fifth attack vector (golden rule 8). It is tooling.

Examples:
    # Which findings across the vector summaries are the same finding?
    python scripts/research_models.py dedupe \
        --input simulation-output/v3-hot-patching/v3-lead-summary-v4.md --threshold 0.82

    # Rank PubMed hits for the refresh lane (candidates: JSONL with title/abstract).
    python scripts/research_models.py rank \
        --query "EZH2 inhibition restores MHC-I in fusion-driven round cell sarcoma" \
        --candidates /tmp/pubmed_hits.jsonl --rerank --top 15

    # Is this snippet really saying what the draft claims?
    python scripts/research_models.py entail \
        --claim "Tazemetostat upregulates MHC-I in Ewing sarcoma models." \
        --premise-file /tmp/abstract.txt

    python scripts/research_models.py check      # venv, cache, Hub - is this runnable?
    python scripts/research_models.py prefetch   # warm every model while the Hub is up

Runtime behaviour matches openmed_ner.py: finds the project venv from a git worktree
(override with SARCOMA_VENV), is offline-first when weights are cached, and exits with
code 3 when weights are missing AND the Hub is unreachable. On exit 3 the caller records
the step as NOT RUN and continues - it never invents scores.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Iterable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _model_env import (  # noqa: E402
    EXIT_UNAVAILABLE,
    UNAVAILABLE_HINT,
    ensure_interpreter,
    go_offline_if_complete,
    hf_cache_dir,
    hub_reachable,
    is_cached,
)

# --------------------------------------------------------------------------- registry

# alias -> model card. `pooling` and `max_length` follow each model card's own stated
# usage; getting these wrong silently degrades the scores, so they are not guesses.
MODELS: dict[str, dict[str, Any]] = {
    "biomed_embed": {
        "repo": "NeuML/pubmedbert-base-embeddings",
        "kind": "encoder",
        "pooling": "mean",
        "max_length": 512,
        "license": "apache-2.0",
        "use": "sentence/statement-level biomedical similarity -> dedupe, clustering",
    },
    "medcpt_query": {
        "repo": "ncbi/MedCPT-Query-Encoder",
        "kind": "encoder",
        "pooling": "cls",
        "max_length": 64,
        "license": "NCBI terms (US Gov work) - research use; check before redistributing",
        "use": "encodes a literature QUERY for MedCPT retrieval",
    },
    "medcpt_article": {
        "repo": "ncbi/MedCPT-Article-Encoder",
        "kind": "encoder",
        "pooling": "cls",
        "max_length": 512,
        "license": "NCBI terms (US Gov work) - research use; check before redistributing",
        "use": "encodes a title+abstract ARTICLE for MedCPT retrieval",
    },
    "medcpt_rerank": {
        "repo": "ncbi/MedCPT-Cross-Encoder",
        "kind": "cross-encoder",
        "max_length": 512,
        "license": "NCBI terms (US Gov work) - research use; check before redistributing",
        "use": "precision re-ranking of the top-k from medcpt_query/article",
    },
    "doc_transfer": {
        "repo": "allenai/specter2_base",
        "kind": "encoder",
        "pooling": "cls",
        "max_length": 512,
        "license": "apache-2.0",
        "use": "document-level topical proximity -> transfer-distance prior (docs/10)",
    },
    "claim_nli": {
        "repo": "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli",
        "kind": "nli",
        "max_length": 512,
        "license": "mit",
        "use": "3-way entailment/neutral/contradiction -> support-vs-refute triage",
    },
}

#: Which models each task needs, so `check`/`prefetch` and the offline decision are exact.
TASK_MODELS: dict[str, list[str]] = {
    "dedupe": ["biomed_embed"],
    "similar": ["biomed_embed"],
    "rank": ["medcpt_query", "medcpt_article"],
    "rank-rerank": ["medcpt_query", "medcpt_article", "medcpt_rerank"],
    "transfer": ["doc_transfer"],
    "entail": ["claim_nli"],
}

#: Per agent team: the tasks that team is expected to reach for. Mirrors docs/12.
TEAM_TASKS: dict[str, list[str]] = {
    "orchestrator": ["dedupe", "similar", "transfer", "entail"],
    "v1-lead": ["dedupe", "rank"],
    "v2-lead": ["dedupe", "rank"],
    "v3-lead": ["dedupe", "rank", "transfer"],
    "v4-lead": ["dedupe", "rank", "transfer"],
    "mrna-vaccine-lead": ["rank", "entail"],
    "metastatic-specialist": ["dedupe", "transfer"],
    "evidence-refresh": ["rank", "rank-rerank", "entail", "transfer"],
}


def _repo(alias: str) -> str:
    if alias in MODELS:
        return str(MODELS[alias]["repo"])
    if "/" in alias:
        return alias
    sys.exit(f"error: unknown model alias {alias!r}; run `list-models`")


# --------------------------------------------------------------------------- loading


_CACHE: dict[str, Any] = {}


def _load(alias: str):
    """Load (tokenizer, model) for an alias, or exit 3 if the weights cannot be had."""
    if alias in _CACHE:
        return _CACHE[alias]
    import torch
    from transformers import AutoModel, AutoModelForSequenceClassification, AutoTokenizer

    repo = _repo(alias)
    kind = MODELS.get(alias, {}).get("kind", "encoder")
    loader = AutoModel if kind == "encoder" else AutoModelForSequenceClassification
    try:
        tok = AutoTokenizer.from_pretrained(repo)
        model = loader.from_pretrained(repo)
    except Exception as e:  # noqa: BLE001 - classify, then report honestly
        if is_cached(repo):
            raise
        sys.stderr.write(
            f"MODEL UNAVAILABLE: weights for {alias!r} ({repo}) are not cached and could not "
            f"be downloaded ({type(e).__name__}: {str(e)[:200]}).\n"
            f"Hub check: {hub_reachable(repo)}\n{UNAVAILABLE_HINT}\n"
        )
        sys.exit(EXIT_UNAVAILABLE)
    model.eval()
    torch.set_grad_enabled(False)
    _CACHE[alias] = (tok, model)
    return _CACHE[alias]


def _encode(alias: str, texts: Sequence[Any], batch_size: int = 16):
    """Embed texts with the pooling the model card specifies. L2-normalized.

    `texts` items are either a string or a (title, abstract) pair; pairs are passed to
    the tokenizer as a sentence pair, which is how MedCPT and SPECTER2 expect articles.
    """
    import torch

    tok, model = _load(alias)
    card = MODELS.get(alias, {})
    pooling = card.get("pooling", "mean")
    max_length = int(card.get("max_length", 512))

    out = []
    for i in range(0, len(texts), batch_size):
        chunk = list(texts[i : i + batch_size])
        if chunk and isinstance(chunk[0], (tuple, list)):
            enc = tok(
                [list(c) for c in chunk],
                truncation=True, padding=True, max_length=max_length, return_tensors="pt",
            )
        else:
            enc = tok(
                [str(c) for c in chunk],
                truncation=True, padding=True, max_length=max_length, return_tensors="pt",
            )
        hidden = model(**enc).last_hidden_state
        if pooling == "cls":
            vec = hidden[:, 0, :]
        else:
            mask = enc["attention_mask"].unsqueeze(-1).to(hidden.dtype)
            vec = (hidden * mask).sum(1) / mask.sum(1).clamp(min=1e-9)
        out.append(torch.nn.functional.normalize(vec, p=2, dim=1))
    return torch.cat(out) if out else torch.empty(0)


# --------------------------------------------------------------------------- input


def load_records(path: str, min_words: int = 4) -> list[dict]:
    """Read candidate statements/documents from .jsonl, .tsv or plain text/markdown.

    - .jsonl : one object per line; keys id / text (or title + abstract).
    - .tsv   : `id<TAB>text`.
    - other  : one statement per line. Markdown list markers, headings and table pipes
               are stripped so a lead's summary file can be fed in directly. Lines
               shorter than `min_words` words are dropped as structure, not content.
    """
    p = Path(path)
    if not p.exists():
        sys.exit(f"error: no such file: {path}")
    raw = p.read_text(encoding="utf-8")
    recs: list[dict] = []

    if p.suffix == ".jsonl":
        for n, line in enumerate(raw.splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            text = obj.get("text") or " ".join(
                x for x in (obj.get("title"), obj.get("abstract")) if x
            )
            recs.append({
                "id": str(obj.get("id", f"{p.name}:{n}")),
                "text": text.strip(),
                "title": obj.get("title"),
                "abstract": obj.get("abstract"),
                "source": p.name,
            })
        return [r for r in recs if r["text"]]

    for n, line in enumerate(raw.splitlines(), 1):
        if p.suffix == ".tsv" and "\t" in line:
            rid, _, text = line.partition("\t")
            recs.append({"id": rid.strip(), "text": text.strip(), "source": p.name})
            continue
        text = line.strip()
        if not text or text.startswith(("#", ">", "---", "```", "|---", "<!--")):
            continue
        # strip markdown list/emphasis/table scaffolding
        text = text.lstrip("-*+ \t").strip()
        if text.startswith("|"):
            cells = [c.strip() for c in text.strip("|").split("|")]
            text = " - ".join(c for c in cells if c)
        text = text.replace("**", "").replace("`", "").strip()
        if len(text.split()) < min_words:
            continue
        recs.append({"id": f"{p.name}:{n}", "text": text, "source": p.name})
    return recs


def load_many(paths: Iterable[str], min_words: int = 4) -> list[dict]:
    recs: list[dict] = []
    for pth in paths:
        recs.extend(load_records(pth, min_words=min_words))
    return recs


def _emit(payload: Any, fmt: str) -> None:
    if fmt == "json":
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:  # jsonl
        rows = payload if isinstance(payload, list) else [payload]
        for r in rows:
            sys.stdout.write(json.dumps(r, ensure_ascii=False) + "\n")


# --------------------------------------------------------------------------- tasks


def cmd_dedupe(args) -> int:
    """Cluster near-duplicate statements (connected components over cosine >= threshold)."""
    recs = load_many(args.input, min_words=args.min_words)
    if len(recs) < 2:
        _emit({"note": "fewer than 2 statements parsed - nothing to cluster",
               "parsed": len(recs)}, args.format)
        return 0
    import torch

    emb = _encode("biomed_embed", [r["text"] for r in recs], args.batch_size)
    sim = (emb @ emb.T).fill_diagonal_(0)

    # union-find over the thresholded similarity graph
    parent = list(range(len(recs)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    pairs = (sim >= args.threshold).nonzero().tolist()
    for i, j in pairs:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[max(ri, rj)] = min(ri, rj)

    groups: dict[int, list[int]] = {}
    for i in range(len(recs)):
        groups.setdefault(find(i), []).append(i)

    clusters = []
    for members in groups.values():
        if len(members) < 2:
            continue
        sub = sim[members][:, members]
        clusters.append({
            "size": len(members),
            "max_similarity": round(float(sub.max()), 3),
            "cross_source": len({recs[m]["source"] for m in members}) > 1,
            "members": [
                {"id": recs[m]["id"], "source": recs[m]["source"], "text": recs[m]["text"]}
                for m in members
            ],
        })
    clusters.sort(key=lambda c: (-c["size"], -c["max_similarity"]))
    _emit({
        "task": "dedupe",
        "model": MODELS["biomed_embed"]["repo"],
        "threshold": args.threshold,
        "statements_parsed": len(recs),
        "clusters": len(clusters),
        "statements_clustered": sum(c["size"] for c in clusters),
        "caveat": "Textual similarity, not evidence equivalence. A human merges, keeping "
                  "the strongest evidence tier (sarcoma-orchestrator-intake).",
        "results": clusters[: args.top] if args.top else clusters,
    }, args.format)
    del torch
    return 0


def cmd_similar(args) -> int:
    """Score every --input statement against every --against statement (coverage check)."""
    left = load_many(args.input, min_words=args.min_words)
    right = load_many(args.against, min_words=args.min_words)
    if not left or not right:
        sys.exit("error: both --input and --against must parse at least one statement")
    el = _encode("biomed_embed", [r["text"] for r in left], args.batch_size)
    er = _encode("biomed_embed", [r["text"] for r in right], args.batch_size)
    sim = el @ er.T
    rows = []
    for i, rec in enumerate(left):
        order = sim[i].argsort(descending=True)[: args.top or 3].tolist()
        best = float(sim[i][order[0]])
        rows.append({
            "id": rec["id"],
            "text": rec["text"],
            "best_similarity": round(best, 3),
            "covered": best >= args.threshold,
            "nearest": [
                {"id": right[j]["id"], "source": right[j]["source"],
                 "similarity": round(float(sim[i][j]), 3), "text": right[j]["text"]}
                for j in order
            ],
        })
    rows.sort(key=lambda r: r["best_similarity"])
    vals = sorted(r["best_similarity"] for r in rows)

    def pct(q: float) -> float:
        return round(vals[min(len(vals) - 1, int(q * len(vals)))], 3)

    _emit({
        "task": "similar",
        "model": MODELS["biomed_embed"]["repo"],
        "threshold": args.threshold,
        "uncovered": sum(1 for r in rows if not r["covered"]),
        # Thresholds are corpus-dependent. Calibrate against this before believing 'covered':
        # if the median sits below the threshold, the threshold is wrong, not the corpus.
        "similarity_distribution": {"min": pct(0.0), "p25": pct(0.25), "median": pct(0.5),
                                    "p75": pct(0.75), "p95": pct(0.95), "max": vals[-1]},
        "caveat": "'covered' means a textually similar statement exists in --against; it "
                  "does not mean the finding is registered, tiered or verified. Check "
                  "similarity_distribution - a threshold above the median flags everything.",
        "results": rows,
    }, args.format)
    return 0


def cmd_rank(args) -> int:
    """MedCPT relevance ranking of candidate articles against a literature query."""
    cands = load_many(args.candidates, min_words=args.min_words)
    if not cands:
        sys.exit("error: --candidates parsed no records")
    articles = [
        (c["title"], c["abstract"]) if c.get("title") and c.get("abstract") else c["text"]
        for c in cands
    ]
    q = _encode("medcpt_query", [args.query], 1)
    a = _encode("medcpt_article", articles, args.batch_size)
    scores = (q @ a.T)[0]
    order = scores.argsort(descending=True).tolist()
    top_n = args.top or len(order)
    order = order[:top_n]

    rows = [{
        "rank": n + 1,
        "id": cands[j]["id"],
        "retrieval_score": round(float(scores[j]), 4),
        "title": cands[j].get("title"),
        "text": cands[j]["text"][:400],
    } for n, j in enumerate(order)]

    if args.rerank:
        import torch

        tok, model = _load("medcpt_rerank")
        pairs = [[args.query, cands[j]["text"]] for j in order]
        enc = tok(pairs, truncation=True, padding=True, max_length=512, return_tensors="pt")
        logits = model(**enc).logits.squeeze(-1)
        for row, s in zip(rows, logits.tolist()):
            row["rerank_score"] = round(float(s), 4)
        rows.sort(key=lambda r: -r["rerank_score"])
        for n, row in enumerate(rows, 1):
            row["rank"] = n
        del torch

    _emit({
        "task": "rank",
        "models": [MODELS["medcpt_query"]["repo"], MODELS["medcpt_article"]["repo"]]
                  + ([MODELS["medcpt_rerank"]["repo"]] if args.rerank else []),
        "query": args.query,
        "candidates": len(cands),
        "caveat": "Reading order only. A high score is not evidence, not a tier, and not a "
                  "verified citation - open the source (docs/09) before citing it.",
        "results": rows,
    }, args.format)
    return 0


def cmd_transfer(args) -> int:
    """SPECTER2 document proximity between a reference case description and candidates."""
    ref = args.reference if args.reference else Path(args.reference_file).read_text(encoding="utf-8")
    cands = load_many(args.candidates, min_words=args.min_words)
    if not cands:
        sys.exit("error: --candidates parsed no records")
    r = _encode("doc_transfer", [ref], 1)
    c = _encode("doc_transfer", [x["text"] for x in cands], args.batch_size)
    sim = (r @ c.T)[0]
    ranked = sim.argsort(descending=True).tolist()
    lo, hi = float(sim.min()), float(sim.max())
    n_all = len(ranked)
    order = ranked[: args.top or n_all]
    _emit({
        "task": "transfer",
        "model": MODELS["doc_transfer"]["repo"],
        "reference": ref[:300],
        # SPECTER2 CLS cosines sit in a narrow high band, so the absolute number is not
        # interpretable - only the ordering is. Report the band so nobody reads 0.95 as
        # "95% relevant", and give a within-pool percentile as the usable signal.
        "proximity_band": {"min": round(lo, 3), "max": round(hi, 3), "spread": round(hi - lo, 3)},
        "caveat": "A topical-proximity PRIOR for reading order. ONLY THE RANK IS MEANINGFUL - "
                  "raw cosines from this model are compressed into a narrow high band "
                  "(see proximity_band), so absolute values must not be read as percentages "
                  "or thresholded. Directness rungs P0-P4 are assigned by mechanism, not text "
                  "similarity (docs/10). Era B: this case has no P0 anchor (CASE-BASELINE.md 5a).",
        "results": [{
            "rank": n + 1,
            "id": cands[j]["id"],
            "proximity": round(float(sim[j]), 3),
            "percentile": round(100 * (n_all - ranked.index(j)) / n_all, 1),
            "text": cands[j]["text"][:400],
        } for n, j in enumerate(order)],
    }, args.format)
    return 0


def cmd_entail(args) -> int:
    """3-way NLI triage: does a premise support, not address, or contradict a claim?"""
    import torch

    tok, model = _load("claim_nli")
    id2label = {int(k): v for k, v in model.config.id2label.items()}

    if args.premise_file:
        premises = [{"id": Path(args.premise_file).name,
                     "text": Path(args.premise_file).read_text(encoding="utf-8").strip()}]
    elif args.premises:
        premises = load_many(args.premises, min_words=args.min_words)
    else:
        sys.exit("error: one of --premise, --premise-file or --premises is required")
    if args.premise:
        premises = [{"id": "premise", "text": args.premise}]
    if not premises:
        sys.exit("error: no premise text parsed")

    pairs = [[p["text"], args.claim] for p in premises]  # (premise, hypothesis)
    rows = []
    for i in range(0, len(pairs), args.batch_size):
        chunk = pairs[i : i + args.batch_size]
        enc = tok(chunk, truncation=True, padding=True, max_length=512, return_tensors="pt")
        probs = torch.softmax(model(**enc).logits, dim=-1)
        for p, row in zip(premises[i : i + args.batch_size], probs.tolist()):
            scored = {id2label[k].lower(): round(v, 4) for k, v in enumerate(row)}
            verdict = max(scored, key=scored.get)
            rows.append({
                "premise_id": p["id"],
                "verdict": verdict,
                "scores": scored,
                "premise": p["text"][:400],
            })
    rows.sort(key=lambda r: -r["scores"].get("contradiction", 0))
    _emit({
        "task": "entail",
        "model": MODELS["claim_nli"]["repo"],
        "claim": args.claim,
        "caveat": "TRIAGE ONLY. 'entailment' does NOT verify a claim and does not clear a "
                  "[VERIFY] tag (ADR-0020); 'contradiction' does NOT retract one. Both mean "
                  "'a human should read this pair next'. The model was trained on general "
                  "NLI, not on oncology evidence appraisal.",
        "results": rows,
    }, args.format)
    return 0


# --------------------------------------------------------------------------- meta


def _selected_models(args) -> list[str]:
    if getattr(args, "model", None):
        return list(args.model)
    if getattr(args, "team", None):
        tasks = TEAM_TASKS.get(args.team)
        if tasks is None:
            sys.exit(f"error: unknown team {args.team!r}; run `list-models`")
        picked: list[str] = []
        for t in tasks:
            for m in TASK_MODELS[t]:
                if m not in picked:
                    picked.append(m)
        return picked
    if getattr(args, "task", None):
        return list(TASK_MODELS[args.task])
    return list(MODELS)


def cmd_check(args) -> int:
    aliases = _selected_models(args)
    print(f"interpreter : {sys.executable}  (prefix {sys.prefix})")
    print(f"HF cache    : {hf_cache_dir()}")
    try:
        import torch, transformers  # noqa: F401
        print(f"torch       : {torch.__version__}")
        print(f"transformers: {transformers.__version__}")
    except Exception as e:  # noqa: BLE001
        print(f"torch/transformers: MISSING ({type(e).__name__})")
    missing = []
    for a in aliases:
        repo = _repo(a)
        ok = is_cached(repo)
        if not ok:
            missing.append(a)
        print(f"  {'cached ' if ok else 'MISSING'}  {a:<16} -> {repo}")
    hub = hub_reachable(_repo(aliases[0]))
    print(f"Hub         : {hub}")
    if missing and not hub.startswith("ok"):
        print(f"\nRESULT: research-assist models UNAVAILABLE for {len(missing)} model(s)."
              f"\n{UNAVAILABLE_HINT}")
        return EXIT_UNAVAILABLE
    print("\nRESULT: runnable" + (" offline (all weights cached)." if not missing
                                  else f" (will download {len(missing)} model(s))."))
    return 0


def cmd_prefetch(args) -> int:
    aliases = _selected_models(args)
    for a in aliases:
        kind = MODELS.get(a, {}).get("kind", "encoder")
        if kind == "encoder":
            _encode(a, ["EZH2 inhibition depletes H3K27me3."], 1)
        elif kind == "cross-encoder":
            tok, model = _load(a)
            model(**tok([["q", "d"]], return_tensors="pt", truncation=True, padding=True))
        else:
            tok, model = _load(a)
            model(**tok([["p", "h"]], return_tensors="pt", truncation=True, padding=True))
        print(f"prefetched  {a:<16} -> {_repo(a)}")
    print(f"\n{len(aliases)} model(s) warmed into {hf_cache_dir()}")
    return 0


def cmd_list_models(args) -> int:
    print("MODELS (alias -> repo)")
    for a, c in MODELS.items():
        print(f"  {a:<16} {c['repo']}")
        print(f"  {'':<16} use: {c['use']}")
        print(f"  {'':<16} license: {c['license']}")
    print("\nTASKS (task -> models)")
    for t, ms in TASK_MODELS.items():
        print(f"  {t:<14} {', '.join(ms)}")
    print("\nTEAMS (team -> tasks)")
    for t, ts in TEAM_TASKS.items():
        print(f"  {t:<22} {', '.join(ts)}")
    return 0


# --------------------------------------------------------------------------- main


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd", required=True)

    def shared(p, batch_default: int = 16):
        p.add_argument("--format", choices=("json", "jsonl"), default="json")
        p.add_argument("--batch-size", type=int, default=batch_default)
        p.add_argument("--min-words", type=int, default=4,
                       help="Drop parsed lines shorter than this (markdown scaffolding).")
        p.add_argument("--top", type=int, default=0, help="Limit results (0 = all).")

    p = sub.add_parser("dedupe", help="Cluster near-duplicate findings/hypotheses.")
    p.add_argument("--input", nargs="+", required=True, help="Statement file(s).")
    p.add_argument("--threshold", type=float, default=0.85)
    shared(p)
    p.set_defaults(func=cmd_dedupe)

    p = sub.add_parser("similar", help="Score --input statements against an --against corpus.")
    p.add_argument("--input", nargs="+", required=True)
    p.add_argument("--against", nargs="+", required=True)
    # Lower than dedupe's 0.85 on purpose: comparing free-text summary prose against dense
    # register rows peaks around 0.6-0.8, so 0.85 would mark everything "uncovered".
    # Always read `similarity_distribution` in the output before trusting `covered`.
    p.add_argument("--threshold", type=float, default=0.65)
    shared(p, batch_default=32)
    p.set_defaults(func=cmd_similar)

    p = sub.add_parser("rank", help="MedCPT relevance ranking of candidate articles.")
    p.add_argument("--query", required=True)
    p.add_argument("--candidates", nargs="+", required=True)
    p.add_argument("--rerank", action="store_true", help="Add the cross-encoder pass.")
    shared(p, batch_default=8)
    p.set_defaults(func=cmd_rank)

    p = sub.add_parser("transfer", help="Topical proximity to the case (Directness prior).")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--reference", help="Reference text (e.g. the case description).")
    g.add_argument("--reference-file")
    p.add_argument("--candidates", nargs="+", required=True)
    shared(p)
    p.set_defaults(func=cmd_transfer)

    p = sub.add_parser("entail", help="Support / neutral / contradict triage for a claim.")
    p.add_argument("--claim", required=True)
    p.add_argument("--premise", help="A single premise string.")
    p.add_argument("--premise-file", help="A file whose whole content is one premise.")
    p.add_argument("--premises", nargs="+", help="File(s) parsed one premise per line.")
    shared(p, batch_default=8)
    p.set_defaults(func=cmd_entail)

    for name, fn, helptext in (
        ("check", cmd_check, "Report venv, cache and Hub status."),
        ("prefetch", cmd_prefetch, "Download/warm models while the Hub is reachable."),
    ):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--model", action="append", help="Alias or full HF id. Repeatable.")
        p.add_argument("--team", help="Limit to one team's models (see list-models).")
        p.add_argument("--task", choices=sorted(TASK_MODELS), help="Limit to one task's models.")
        p.set_defaults(func=fn)

    p = sub.add_parser("list-models", help="Print the model / task / team maps and exit.")
    p.set_defaults(func=cmd_list_models)

    return ap


def main() -> None:
    args = build_parser().parse_args()

    if args.cmd == "list-models":
        sys.exit(cmd_list_models(args))

    ensure_interpreter("transformers", Path(__file__), "_RESEARCH_MODELS_REEXEC")

    if args.cmd in ("check", "prefetch"):
        needed = [_repo(a) for a in _selected_models(args)]
    elif args.cmd == "rank":
        needed = [_repo(a) for a in TASK_MODELS["rank-rerank" if args.rerank else "rank"]]
    else:
        needed = [_repo(a) for a in TASK_MODELS[args.cmd]]
    if args.cmd != "prefetch":
        go_offline_if_complete(needed)

    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
