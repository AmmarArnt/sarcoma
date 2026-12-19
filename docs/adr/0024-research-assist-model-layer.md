# ADR-0024: Research-assist model layer (retrieval / similarity / entailment triage) + live PubMed fetcher

- **Status:** Accepted
- **Date:** 2026-12-18
- **Origin:** Maintainer request — "find useful Hugging Face models that help the research teams run
  simulations better, make them available to the agents, and add scripts that use them"
- **Deciders:** Maintainer + Claude (Opus 5.5)
- **Era:** B (`CASE-BASELINE.md`)

## Context

Until now the repo used exactly one class of model: OpenMed NER, for **grounding** (`docs/07`, ADR-0023) —
"is this a real biomedical term?" Everything downstream of that was unaided prose work. Three bottlenecks
had become visible:

1. **Reading order.** The evidence-refresh lane (ADR-0020) is limited by how many abstracts an agent can
   open. PubMed's default relevance ordering is not tuned to this project's questions, and nothing recorded
   *which* papers a sweep considered — so a literature sweep could not show its work.
2. **Manual dedupe.** The orchestrator's intake rule (`sarcoma-orchestrator-intake`) and the
   `findings-ranking.md` maintenance rule (ADR-0009) both depend on spotting that two vectors reported one
   finding. That was done by eye across thousands of lines.
3. **Citation integrity.** Golden rule 1 names fabricated citations as the project's worst failure mode,
   and the history bears it out: a WEE1 retraction caught in 2026-06, a wrong Wastyk PMID, a wrong
   journal attribution for D'Angelo 2018. Verification was manual and therefore partial.

A fourth, smaller problem: `scripts/openmed_ner.py` had accumulated venv-discovery, offline-first and
cache-check logic that any second model CLI would need to duplicate.

## Decision

Add a **research-assist model layer** — explicitly *tooling*, not a fifth attack vector (golden rule 8) and
not a new evidence source.

**New artifacts**

| Artifact | Tier | Role |
|---|---|---|
| `scripts/research_models.py` | 4 (documented entry point) | CLI for 5 tasks: `dedupe`, `similar`, `rank`, `transfer`, `entail`, plus `check` / `prefetch` / `list-models` |
| `scripts/pubmed_fetch.py` | 4 (documented entry point) | live NCBI E-utilities client → JSONL of real PMIDs/titles/abstracts; the front end for `rank` |
| `scripts/_model_env.py` | 4 | venv-discovery / offline-first / cache-check plumbing for the new CLIs. **`openmed_ner.py` was deliberately left untouched** — see trade-offs |
| `docs/12-research-assist-models.md` | 3 | registry, per-team task mapping, and the hard boundary on what a score is not |
| `sims/11-literature-triage-retrieval/` | 3 | the validation experiment |

**Six models**, chosen for a named project workflow each (full table + licenses in `docs/12`):
`NeuML/pubmedbert-base-embeddings` (statement similarity → dedupe), `ncbi/MedCPT-{Query,Article}-Encoder`
+ `ncbi/MedCPT-Cross-Encoder` (literature relevance → refresh lane),
`allenai/specter2_base` (document proximity → transfer-distance prior),
`MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (3-way entailment → `[VERIFY]` and refutation triage).

**The hard boundary**, stated in `docs/12` §0 and repeated in every CLI output as a `caveat` field:
a similarity/relevance/entailment score is **not** an evidence tier, **not** a citation, **not** a
verification, **not** a confidence rating, and **not** a Directness rung. A high entailment score does not
clear a `[VERIFY]` tag; only reading the live source does (ADR-0020). The layer is blind to perishable
facts, exactly as NER grounding is.

**Operational rules**
- Same availability discipline as grounding: weights absent **and** Hub unreachable → **exit 3** → the
  caller records the step **NOT RUN** and continues. Never invent a score.
- `pubmed_fetch.py` exits 3 and writes nothing on an E-utilities failure, so a partial pool is never
  silently reused as if complete.
- NCBI is addressed with a generic tool id (`sarcoma-research-sim`) and **no contact address** — the
  maintainer's email is never sent to an external service.
- **Fetch wide, rank deep** is now the refresh lane's default (Sim 11 §7).

## Consequences

**Validated, not asserted.** Sim 11 scored the layer against 11 gold PMIDs that `protocol-v4.md` had
already declared load-bearing, using topic-level queries that never name the target paper. Fetching wide
(`retmax 500`) + cross-encoder rerank puts **11/11 in the top 10, 10/11 in the top 5, 8/11 at rank 1**.
The gains are largest exactly where PubMed's own ordering fails: SARC028 **#78 → #1**, Wastyk 2021
**#124 → #1**, ATBC **#385 → #6**. A narrow `retmax 60` query misses all three.

**It paid for itself on first run.** Q10 was deliberately gold-free because `protocol-v4.md` carried the
EORTC 62961-ESHO 95 hyperthermia trial as `[PMID VERIFY]`. The pipeline returned **PMID 29450452**
(*JAMA Oncol* 2018) at rank 1 and **PMID 20434400** (*Lancet Oncol* 2010) at rank 3, both matching the
repo's own journal/year/volume-page description, both Phase III RCTs with no retraction flag. That tag is
resolved — at the level of **bibliographic identity only**; claims about the trial's *results* still need
full text under the ADR-0020 gate.

**Changed files:** `CLAUDE.md` (§0 table row, §4, new §5b, §6, §7), `docs/07` (cross-link),
`docs/12` (new), `.claude/agents/*.md` (five leads + orchestrator get their task list),
`sims/00-INDEX.md`, `simulation-output/findings-ranking.md` (one process row),
`simulation-output/protocol-v4.md` (one-line `[PMID VERIFY]` correction, dated, per ADR-0020's
correct-in-place rule), `.gitignore` (sim data).

**New obligations**
- `docs/12`'s registry and the `MODELS` dict in `research_models.py` must stay in step; `list-models`
  prints the live truth.
- A sweep that uses `rank` should commit its `ranking_*.csv` when the result feeds an artifact, so the
  reading order is auditable.
- Model weights (≈ 2.5 GB) are cached, never committed. A network-restricted session records NOT RUN.

**Honest trade-offs / what this explicitly does NOT do**
- **It measures agreement, not discovery.** Gold was the repo's own prior selection. Nothing here shows the
  layer finds evidence the project has never seen.
- **It does not shorten the verification chain.** Every claim still needs a real source read live. The
  layer changes *reading order*, not *evidentiary standard*.
- **It does not touch the four vectors, the tier vocabulary, the three axes, or the Directness ladder.**
- **Query formulation is still human**, and it remains the recall ceiling — in Sim 11's narrow arm the
  ceiling, not the model, caused every miss.
- **Small n** (11 gold PMIDs). One- or two-position differences are noise.
- **The env plumbing is duplicated.** `openmed_ner.py` keeps its own copy of the venv-discovery /
  offline-first / cache-check logic rather than importing `_model_env.py`. Deliberate: grounding is on
  the critical path for every agent, the script works, and refactoring it buys tidiness at the cost of
  regression risk. Consolidate if a third model CLI appears.

## Alternatives considered

- **A general-purpose embedding model** (`BAAI/bge-*`, OpenAI embeddings) instead of MedCPT. Rejected:
  MedCPT is trained on 255M PubMed click pairs for exactly this question type, runs locally, and sends no
  project text to a third party — which also keeps case details off external services.
- **Geneformer / scGPT in-silico perturbation.** Genuinely attractive and the strongest future addition,
  but it needs single-cell input this case does not have, and it belongs in its own sim rather than a CLI
  task. Deferred with reasons in `docs/12` §1.
- **ChemBERTa for V1 bioavailability.** Rejected: its normalized property outputs look like real ADMET
  numbers once de-normalized — a direct concentration-mismatch fabrication hazard (golden rule 6).
- **A binary zero-shot NLI model** (`deberta-v3-large-zeroshot-v2.0`). Rejected: ADR-0020 requires the
  refresh lane to refute as well as confirm, which needs the 3-way contradiction label.
- **Folding this into `openmed_ner.py`.** Rejected: grounding and navigation are different questions with
  different failure modes, and conflating them would blur the "grounding is not fact-checking" boundary
  that `docs/07` works to keep sharp. Only the environment plumbing was shared (`_model_env.py`).
- **Doing nothing / keeping the work manual.** Rejected on the evidence above: the manual path had already
  shipped a wrong PMID, a wrong journal, and a `[PMID VERIFY]` that sat unresolved for six months.
