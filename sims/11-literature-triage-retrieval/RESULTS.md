# Sim 11 — Does the research-assist retrieval layer actually find this project's evidence?

- **Executed:** 2026-12-18 (Era B)
- **Script:** `run_literature_triage.py`
- **Engine:** MedCPT bi-encoder retrieval + MedCPT cross-encoder rerank (`scripts/research_models.py`)
- **Real input:** live NCBI E-utilities PubMed queries, this run (`scripts/pubmed_fetch.py`)
- **Grounding:** `grounding.tsv` — RUN, 76 entity rows, `orchestrator` team models
- **Status:** tooling validation. **Not a clinical finding, not a new mechanism, not a treatment recommendation.**

---

## 1. The question

The live evidence-refresh lane (ADR-0020) is bottlenecked on **reading**: a PubMed query returns
dozens-to-hundreds of abstracts and an agent must decide which to open. PubMed's own default ordering is
not tuned to this project's questions.

**Can the retrieval layer put the paper that matters at the top?** And is it trustworthy enough to set a
reading queue — or does it just reshuffle noise?

## 2. Design — a held-out retrieval evaluation, not a demo

The repo has **already paid** the human/agent cost of deciding which papers are load-bearing:
`protocol-v4.md`'s Bibliography names them. Those PMIDs are the **gold set** (11 gold PMIDs across 9
questions; a 10th question is deliberately gold-free, see §5).

For each question: run a **topic-level** PubMed query → record where PubMed's own ordering put the gold
paper → rank the pool with the bi-encoder → rerank the top 40 with the cross-encoder → record where the
gold paper landed.

**The queries never contain the gold paper's title, its PMID, or any phrase unique to it.** They are
written at the level of the project's own question list (e.g. *"Does CIC::DUX4 suppress MHC class I, and
does p300/CBP inhibition restore it?"*).

**Two arms**, because the first execution showed the binding constraint is the **pool**, not the ranker:

| Arm | `retmax` | Represents |
|---|---|---|
| **narrow** | 60 | what a normal hand-run query returns |
| **wide** | 500 | fetch wide, let the ranker order |

## 3. Result

| Arm | Gold in pool | Retrieval top-1 | Retrieval top-5 | **Rerank top-1** | **Rerank top-5** | **Rerank top-10** |
|---|---|---|---|---|---|---|
| narrow (retmax 60) | **8 / 11** | 6 | 8 | 6 | 8 | 8 |
| **wide (retmax 500)** | **11 / 11** | 7 | 10 | **8** | **10** | **11** |

**Headline: in the wide arm every one of the 11 gold papers lands in the top 10, 10 of 11 in the top 5, and
8 of 11 at rank 1 — median rank 1.**

### 3a. The layer's value is largest exactly where PubMed's ordering fails

PubMed's own relevance position → position after rerank (wide arm):

| Gold PMID | Question | PubMed position | After rerank | Gain |
|---|---|---|---|---|
| **8127329** (ATBC) | β-carotene → lung cancer in smokers | **#385** | **#6** | **+379** |
| **34256014** (Wastyk) | fermented foods → microbiome/inflammation | **#124** | **#1** | **+123** |
| **28988646** (SARC028) | pembrolizumab in advanced STS | **#78** | **#1** | **+77** |
| **41299516** | CIC::DUX4 → MHC-I suppression via p300/CBP | #35 | **#1** | +34 |
| 37092726 | DUX4–STAT1 / ISG blockade | #12 | **#1** | +11 |
| 34642317 | CIC-DUX4 requires p300/CBP | #5 | **#1** | +4 |
| 40128305 | CIC::DUX4 dual-ICB case | #2 | **#1** | +1 |
| 34903601 | HMGA2/IGF1R axis | #2 | **#1** | +1 |
| 38275898 | CIC-DUX4 p300/CBP activator | #3 | #2 | +1 |

Three of the four papers PubMed buried deepest are **the anchors of whole caveats in this repo**: SARC028
is the basis of every "sarcoma checkpoint monotherapy is modest" statement, and ATBC is the basis of every
V2 antioxidant harm warning. A hand query with `retmax 60` **misses all three** — which is exactly the
narrow arm's 8/11.

### 3b. Blind re-derivation of protocol-v4's most load-bearing citation

Q1 was run as a broad, non-specific query (`(CIC-DUX4 OR "CIC::DUX4" OR "CIC rearranged") AND sarcoma`,
289 hits). From that undifferentiated pool the cross-encoder returned **PMID 41299516** at rank 1 with a
score of **+0.95 against ≈ −15 for every other candidate** — a decisive, not marginal, separation.

That paper (*Mol Cancer* 2025;24(1):299 — CIC::DUX4/p300/CBP-mediated MHC-I suppression) is the single
citation `protocol-v4.md` marks **"load-bearing for v4 #3a"**. The layer re-derived the project's own top
finding without being told what it was looking for.

## 4. Convergence with the rest of the repo

This is a **methods** result, so it does not add or move a biological finding. Its relevance to the three
axes is indirect: it changes **how fast and how completely the refresh lane can survey**, not what any
piece of evidence is worth. Per ADR-0009 it is recorded in `findings-ranking.md` under process/tooling and
is **not** ranked above any real-data vector finding.

## 5. What this produced beyond validation — a resolved `[PMID VERIFY]`

Q10 was given **no gold PMID on purpose**: `protocol-v4.md` carries the regional-hyperthermia trial as
*"EORTC 62961-ESHO 95 (Issels, Lancet Oncol 2010;11:561-570; JAMA Oncol 2018) NCT00003052 `[PMID VERIFY]`"*
— i.e. the repo had the trial but **not** its PMIDs. The wide-arm ranking returned, from 291 candidates:

| Rank | PMID | Record (fetched live from E-utilities, 2026-12-18) |
|---|---|---|
| **1** | **29450452** | *JAMA Oncol* 2018 — "Effect of Neoadjuvant Chemotherapy Plus Regional Hyperthermia on Long-term Outcomes Among Patients With Localized High-Risk Soft Tissue Sarcoma: **The EORTC 62961-ESHO 95 Randomized Clinical Trial**". DOI 10.1001/jamaoncol.2017.4996, PMC5885262. Types: *Phase III / RCT / Multicenter*. No retraction or erratum flag. |
| **3** | **20434400** | *Lancet Oncol* 2010 — "Neo-adjuvant chemotherapy alone or with regional hyperthermia for localised high-risk soft-tissue sarcoma: a randomised phase 3 multicentre study". DOI 10.1016/S1470-2045(10)70071-1, PMC3517819. Types: *Phase III / RCT / Multicenter*. No flag. |

Both match `protocol-v4`'s own description (journal, year, volume-page) exactly. **The `[PMID VERIFY]` tag
on this citation is resolved** — the identifiers are confirmed against the live registry per `docs/09`.

**Scope of that resolution, precisely:** what is verified is the **bibliographic identity** of the two
papers (PMID / journal / year / DOI / publication type / no retraction flag), retrieved live this session.
It is **not** verification of any claim about the trial's *results*. Any statement about effect size,
endpoints or magnitude still requires full text and stays under the ADR-0020 gate.

## 6. Honest limitations

- **Agreement, not discovery.** Gold here is the repo's *own prior selection*. This measures whether the
  layer re-finds what the project already judged load-bearing. It says nothing about whether it surfaces
  evidence the project has never seen. A high score licenses "trust it to order a reading queue", **not**
  "it can replace the refresh lane".
- **Small n.** 11 gold PMIDs over 10 questions. Differences of one or two positions are noise; the +77 /
  +123 / +379 recoveries are not.
- **Query formulation is still human.** The recall ceiling is set by the PubMed query, and in the narrow
  arm the ceiling — not the model — caused every miss. The layer cannot rank what the query never returned.
  **This is the actionable finding** (§7).
- **Abstracts only.** The pipeline ranks title+abstract. It cannot see full text, so it cannot judge
  methodology, and a claim sourced from it remains `[VERIFY]` until the live source is read.
- **Blind to perishability.** Nothing here knows a drug was withdrawn or a trial closed. `flags` only
  reports PubMed's own retraction/erratum publication types — a prompt to look, never a clearance.
- **One miss is arguably not a miss.** In Q8 the rank-1 result was *"Beta-Carotene and Lung Cancer: A
  Review of Randomized Clinical Trials"* (PMID 11551327) rather than the ATBC primary (#6). For "did
  β-carotene increase lung cancer in smokers?" a review of the RCTs is a defensible top hit; the metric
  scores it as a 5-position miss. The gold set rewards the *specific paper the repo chose*, not the best
  possible answer.
- **Not an evidence instrument.** A rerank score is a reading order. It is not a tier, not a confidence,
  not a Directness rung, and not a citation.

## 7. What changes as a result

1. **The refresh lane should fetch wide and rank deep, not query narrow.** `retmax 60` loses the ATBC,
   SARC028 and Wastyk anchors; `retmax 500` + rerank recovers all three into the top 6. Cost is a few
   minutes of local compute, no API cost beyond E-utilities.
2. **Use the cross-encoder, not just the bi-encoder, for the final order.** Bi-encoder scores across a
   topical pool are nearly flat (0.49–0.54 in Q1); the cross-encoder is what separates (+0.95 vs ≈ −15).
   Reranking the top 40 is enough — every gold paper that was in-pool was inside the bi-encoder's top 40.
3. **Reading order is now reproducible and auditable.** Each `ranking_*.csv` is a dated record of what was
   considered and in what order — which is the part of a literature sweep this repo could not previously
   show its work for.

## 8. Reproducing

```bash
.venv/bin/python sims/11-literature-triage-retrieval/run_literature_triage.py
```

Needs live E-utilities access and the six research-assist models cached
(`python scripts/research_models.py check`). Both arms, 10 questions ≈ 20 PubMed sweeps. Set
`NCBI_API_KEY` to raise the rate limit. If E-utilities is unreachable the script **exits 3 and writes
nothing** — record the step as NOT RUN rather than reusing stale pools.

Outputs: `gold_recovery.csv` (per-gold ranks, both arms), `summary.json` (the §3 table),
`pool_manifest.json` (query → pool sizes → PubMed positions), `ranking_<arm>_<question>.csv` (full ordered
candidate list per question), `data/*.jsonl` (the fetched records; gitignored).
