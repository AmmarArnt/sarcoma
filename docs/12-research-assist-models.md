# 12 — Research-Assist Models: Retrieval, Similarity and Entailment Triage

**Companion to `docs/07-openmed-models.md`.** That file covers **grounding** — "is this a real biomedical
term?" This file covers the **navigation** layer: which paper to read, whether two findings are the same
finding, how far a paper is from this tumour, and whether a source actually says what a draft claims.

**CLI:** `scripts/research_models.py` · **literature front end:** `scripts/pubmed_fetch.py`
**Validated by:** `sims/11-literature-triage-retrieval/` (ADR-0024)

---

## 0. The hard boundary — read this before using any number below

These models produce **similarity, relevance and entailment scores**. Those are **reading aids**. They sit
*outside* the three scoring axes and never enter them:

| A score is NOT | Where that actually comes from |
|---|---|
| an evidence tier | the agent, per `sarcoma-contract` (golden rule 2) |
| a citation | a real PMID / NCT / DOI from a live source (golden rule 1) |
| a verification | reading the live full source — `docs/09`, ADR-0020 |
| a confidence rating | `docs/08` (Directness / Achievability / Reproducibility) |
| a Directness rung (P0–P4) | mechanism, per `docs/10` — never text similarity |
| a feasibility band (F1–F5) | `translational-feasibility-layer.md`, re-verified live |

**A high entailment score never clears a `[VERIFY]` tag and a contradiction score never retracts a claim.**
Both mean only: *a human should read this pair next.* This layer is **tooling, not a fifth attack vector**
(golden rule 8), and like NER grounding it is blind to perishable facts — it cannot know a drug was
withdrawn or a trial closed.

When the models cannot run (weights absent **and** Hub unreachable) the CLI **exits 3**. Record the step as
**NOT RUN**, exactly as for NER grounding, and continue. Never invent a score.

---

## 1. Model registry

| Alias | Hugging Face ID | Params | Detects / produces | License |
|---|---|---|---|---|
| `biomed_embed` | `NeuML/pubmedbert-base-embeddings` | 109M | sentence-level biomedical similarity (mean-pooled) | apache-2.0 |
| `medcpt_query` | `ncbi/MedCPT-Query-Encoder` | 109M | query embedding for literature retrieval | NCBI terms (US Gov work) |
| `medcpt_article` | `ncbi/MedCPT-Article-Encoder` | 109M | title+abstract embedding | NCBI terms (US Gov work) |
| `medcpt_rerank` | `ncbi/MedCPT-Cross-Encoder` | 109M | precision relevance score for a (query, article) pair | NCBI terms (US Gov work) |
| `doc_transfer` | `allenai/specter2_base` | 110M | document-level topical proximity | apache-2.0 |
| `claim_nli` | `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` | 184M | entailment / neutral / contradiction | mit |

MedCPT is trained on 255M PubMed user click pairs, which is why it beats generic embedding models on
"which abstract answers this biomedical question". SPECTER2 is trained on citation graphs, which is why it
is used at *document* level and `biomed_embed` at *statement* level — they are not interchangeable.

Weights cache to `~/.cache/huggingface/hub/` (≈ 2.5 GB total) and **are not committed**. Warm them with
`python scripts/research_models.py prefetch` while the Hub is reachable.

### Evaluated and deliberately NOT included

| Model | Why not |
|---|---|
| `ctheodoris/Geneformer`, `tdc/scGPT` | In-silico perturbation is genuinely attractive (it would extend Sims 1–3), but it needs single-cell input this case does not have, plus the `geneformer` package. **The highest-value future addition — as its own sim, not as a CLI task.** |
| `DeepChem/ChemBERTa-77M-MTR` | Predicts normalized molecular property descriptors. De-normalized they look like real ADMET numbers and are not — a direct concentration-mismatch fabrication hazard (golden rule 6). Excluded until a validated predictor with published error bars is used instead. |
| `facebook/esm2_*` | Sim 9 already answered the DUX4 IDR question with metapredict + PLAAC and got a clean partial-negative. A protein LM would add cost, not an answer. Revisit only if a *new* structural question opens. |
| `MoritzLaurer/deberta-v3-large-zeroshot-v2.0` | Binary (entailment / not-entailment). The refresh lane is **symmetric** — it must be able to refute as well as confirm (ADR-0020) — so the 3-way MNLI model was chosen instead. |
| PathologyDetect, BloodCancerDetect | Already excluded for the NER layer — see `docs/07`. |

---

## 2. Tasks

### `dedupe` — are these the same finding?

Clusters near-duplicate statements (connected components over cosine ≥ threshold).

```bash
python scripts/research_models.py dedupe \
    --input simulation-output/v3-hot-patching/v3-summary-v4.md \
            simulation-output/v4-immune-watchdog/v4-summary-v4.md \
    --threshold 0.85 --min-words 8
```

Reports `cross_source: true` when a cluster spans files — i.e. two vectors reporting one finding, which is
exactly what the orchestrator's dedupe rule exists to catch. **The agent still merges by hand, keeping the
strongest evidence tier** (`sarcoma-orchestrator-intake`) — textual similarity is not evidence equivalence.

### `similar` — is this finding already registered?

Scores each `--input` statement against an `--against` corpus. Its use is the ADR-0009 maintenance rule:
point `--input` at a new summary and `--against` at `findings-ranking.md` to list findings with **no close
match in the register**, sorted by how unregistered they look.

```bash
python scripts/research_models.py similar \
    --input simulation-output/v3-hot-patching/v3-summary-v4.md \
    --against simulation-output/findings-ranking.md --threshold 0.80
```

`covered: false` means "no textually similar row exists" — a prompt to check the register, **not** proof a
finding is missing or novel.

**Calibrate the threshold before trusting `covered`.** Thresholds are corpus-dependent, and the default
differs by task for a measured reason: comparing free-text summary prose against dense register rows
peaks around 0.6–0.8 (observed median 0.53, p95 0.70), so `similar` defaults to **0.65**, while `dedupe`
— comparing like with like — defaults to **0.85**. Every `similar` run prints a
`similarity_distribution`; if the median sits below your threshold, the threshold is wrong, not the corpus.

### `rank` — which abstract do I read first?

The evidence-refresh lane's workhorse. Pair it with `pubmed_fetch.py`:

```bash
python scripts/pubmed_fetch.py --query '("CIC::DUX4" OR "CIC-DUX4") AND (p300 OR CBP)' \
    --retmax 500 --require-abstract --out /tmp/hits.jsonl

python scripts/research_models.py rank \
    --query "Does p300/CBP inhibition restore MHC class I in CIC::DUX4 sarcoma?" \
    --candidates /tmp/hits.jsonl --rerank --top 20
```

**Use `--rerank`, and fetch wide.** Sim 11 established both: bi-encoder scores across a topical pool are
nearly flat, the cross-encoder is what separates, and a narrow `retmax` silently loses anchor papers
(SARC028 sat at PubMed position #78 of 81). Reranking the top 40 is sufficient.

### `transfer` — how far is this from THIS tumour?

Document-level proximity between the case description and candidate papers, as a **reading-order prior**
for the Directness ladder.

```bash
python scripts/research_models.py transfer \
    --reference-file CASE-BASELINE.md --candidates /tmp/hits.jsonl --top 20
```

**Only the rank is meaningful.** SPECTER2's raw cosines sit in a narrow high band (observed 0.892–0.953,
spread 0.061 over 40 CIC-DUX4 abstracts), so an absolute value must never be read as a percentage or
thresholded — 0.95 does not mean "95% relevant". Each run reports `proximity_band` and a within-pool
`percentile`; use those, not the raw number.

**Rungs P0–P4 are assigned by mechanism, not by this score** (`docs/10`). Era B: this case has **no P0
anchor** (`CASE-BASELINE.md` §5a), so a high proximity score to CIC-DUX4-direct work does **not** restore
one — the posterior discount still applies.

### `entail` — does the source actually say this?

Three-way NLI triage over (premise = source text, hypothesis = the draft claim).

```bash
python scripts/research_models.py entail \
    --claim "EZH2 inhibition upregulates MHC class I in Ewing sarcoma models." \
    --premises /tmp/abstract_sentences.txt
```

Results sort **contradictions first** — the point is to surface the pair most likely to embarrass a draft.
On a domain-realistic sanity triple it separated support (0.99 entailment), refutation (0.94 contradiction)
and an irrelevant abstract (0.96 neutral) correctly.

Two standing uses:
1. **Pre-output self-check** — run a draft's load-bearing claims against the abstracts they cite; anything
   returning `contradiction` or `neutral` goes back for a re-read before `sarcoma-pre-output-check` passes.
2. **Refresh-lane symmetry** — ADR-0020 requires the lane to be able to refute. This ranks refutation
   candidates instead of waiting to stumble on them.

It is a general-NLI model, not an oncology evidence appraiser. It does not understand study design,
population, or dose.

---

## 3. Team → task mapping

`python scripts/research_models.py list-models` prints this live. `check` and `prefetch` accept
`--team` / `--task` so an agent warms only what it needs.

| Team | Tasks | Why |
|---|---|---|
| `orchestrator` | `dedupe`, `similar`, `transfer`, `entail` | intake dedupe, register maintenance, conflict detection |
| `v1-lead` | `dedupe`, `rank` | compound/PK literature volume is high |
| `v2-lead` | `dedupe`, `rank` | the ATBC/CARET/SELECT harm literature is large and old — exactly where narrow queries fail |
| `v3-lead` | `dedupe`, `rank`, `transfer` | most clinically loaded; transfer distance matters most here |
| `v4-lead` | `dedupe`, `rank`, `transfer` | sarcoma immunotherapy evidence is mostly non-sarcoma transfer |
| `mrna-vaccine-lead` | `rank`, `entail` | pharmacovigilance claims need refutation checks |
| `metastatic-specialist` | `dedupe`, `transfer` | multi-organ transfer reasoning |
| `evidence-refresh` | `rank`, `rank-rerank`, `entail`, `transfer` | the full lane |

---

## 4. How this fits the agent workflow

Slots into the existing sequence without changing it:

1. **Draft** — the agent writes candidates and mechanisms in its own words (unchanged).
2. **Survey** — `pubmed_fetch` wide → `rank --rerank` → read the top of the queue, **not** the top of
   PubMed's ordering. Save the `ranking_*.csv` so the sweep is auditable.
3. **Ground** — `openmed_ner.py --team <team>` as before (`docs/07`).
4. **Self-check** — `entail` the load-bearing claims against their own cited abstracts; investigate every
   `contradiction` / `neutral` before writing.
5. **Hand off** — the lead or orchestrator runs `dedupe` across the summaries and `similar` against
   `findings-ranking.md`, then merges and registers by hand.
6. **`sarcoma-pre-output-check`**, then write (unchanged).

Steps 2 and 4 are new; 1, 3, 5 and 6 already existed. Nothing here removes a human/agent judgment — it
reorders what gets looked at first.

---

## 5. Failure modes this layer does NOT catch

Everything in `docs/07` §"Failure modes the NER step does NOT catch" still applies, plus:

- **A fabricated citation that is topically perfect.** Ranking cannot tell you a PMID is real. Only
  `pubmed_fetch.py` (or a live registry per `docs/09`) can — and that is the reason it exists.
- **Retraction and perishable status.** `pubmed_fetch` surfaces PubMed's own retraction / erratum /
  expression-of-concern publication types in a `flags` field. That is a prompt to look, never a clearance,
  and it says nothing about regulatory or trial status.
- **A confidently wrong rank-1.** Sim 11 §6 has a worked example: for the β-carotene harm question the
  model's rank-1 was a review of the RCTs, not the ATBC primary the repo cites. Reasonable — but if an
  agent cites rank-1 without reading, it cites the wrong paper.
- **Full-text-only problems.** Methodology, population, dose and endpoint definitions are not in abstracts.
  Claims sourced from this pipeline stay `[VERIFY]` until the live source is read (ADR-0020).
- **Agreement ≠ discovery.** Sim 11 validated that the layer re-finds evidence the project already judged
  load-bearing. It is not evidence that it surfaces things the project has never seen.
