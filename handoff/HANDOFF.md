# HANDOFF — nightly research lane

> **Read this file first, then that night's new archive.org input.** Then read
> `CASE-BASELINE.md` (the canonical Era-B case) before doing anything else.
>
> Companion file: **`handoff/input-triage.md`** — the running log of which external inputs were
> ingested, excluded, and why. Check it before researching a new input so a rejection is not
> re-litigated.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**

**Workspace:** `/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research` (git worktree)
**Branch:** `AmmarArnt/nightly-research` · commit to this branch, **do not push or open PRs** unless the owner asks.
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (worktrees have no venv of their own)

---

## Status as of night of 2026-12-18 (night 1)

### The headline for whoever reads this next

**Network egress is open in this workspace.** Verified 2026-12-18:
`eutils.ncbi.nlm.nih.gov`, `clinicaltrials.gov/api/v2`, `rest.uniprot.org`, `huggingface.co` → all **HTTP 200**.

This matters more than any single finding. The entire **Era-B evidence spine has been stuck behind the
ADR-0020 verification gate since 2026-08-02**, when PubMed/PMC/nature.com/EuropePMC/Crossref all returned
403 and every Era-B citation was stamped `[VERIFY]` (`CASE-BASELINE.md` §7). That gate blocks Era B from
entering any `protocol-vN.md`. **Tonight is the first session that can clear it.** Re-check egress at the
start of every night — it has varied between sessions — with:

```bash
/Users/ammararnautovic/code/sarcoma/.venv/bin/python -I - <<'PY'
import requests
for u in ["https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi",
          "https://clinicaltrials.gov/api/v2/studies?query.term=CIC-DUX4&pageSize=1",
          "https://rest.uniprot.org/uniprotkb/P35637.fasta",
          "https://huggingface.co/api/models?limit=1"]:
    try: print(requests.get(u,timeout=25).status_code, u)
    except Exception as e: print("ERR", u, str(e)[:80])
PY
```

### Done tonight

| # | Work | State |
|---|---|---|
| 1 | **Triaged the night's archive.org input** — histiocytic sarcoma / T-cell lymphoma case report | **Done** → `handoff/input-triage.md`. **EXCLUDED** from the evidence base (wrong entity/lineage, no DOI or PMID, diagnosis rests on CD68 alone with no molecular testing, publisher self-upload). One NOTE-ONLY methodological observation kept; changes nothing in the catalog. |
| 2 | **Sim 10 OpenMed NER grounding** — was recorded `NOT RUN` since 2026-08-02 (HuggingFace blocked) | **Done** → `sims/10-chemoresponse-cellstate/grounding.tsv` rewritten with a real run. 37/39 entities recognized. All four previously-ungrounded entities (**SLFN11, POLE, KDM5A/B, GPX4**) confirmed. `ferroptosis` and `drug-tolerant persister` returned no span — process terms outside the NER label sets, recorded honestly, no score invented. |

**A reusable gotcha found in (2), worth knowing before you run grounding again:** feeding
`entities.txt` straight to `scripts/openmed_ner.py` (one entity per line) makes the models read the list
as running text and **merge adjacent entities into one span** — e.g. a single span covering
"SLFN11 EZH2 H3K27me3 PRC2 POLE EWSR1 FLI1" at 0.926. That is not per-entity grounding. Join the entities
with `". "` instead so each gets its own span. Prior sims' `grounding.tsv` files may contain merged spans
from this same cause — **worth auditing** (see Next steps).

### Running now — two subagents, both reachable through the orchestrator

| Lane | Task | Writes | State |
|---|---|---|---|
| **A** | **Full-text-verify the Era-B citation spine** — C1–C10: POLE/CIC-DUX4 DDR (npj Precis Oncol 2025), Connolly CIC ~30% response (PMC9041083), Tang SLFN11/EWS-FLI1 (CCR 2015), Gardner EZH2→SLFN11 (Cancer Cell 2017), Murai HDACi/5-aza→SLFN11 (CCR 2018), Hangauer GPX4 persisters (PMID 29088702), homeostatic proliferation (Cancer Res 2005;65(20):9547), Ewing ~53% response (uncited), NK-before-T reconstitution (uncited), CIC FISH 14–46% false-negative rate (uncited but load-bearing for the ~26% D1 guardrail) | `simulation-output/era-b-citation-verification-2026-12.md` | **In flight** |
| **B** | **Evidence refresh 2026-12** — last refresh was 2026-06, so ~6 months stale. Part 1: re-verify perishable statuses live (tazemetostat withdrawal, valemetostat, entinostat/romidepsin, p300/CBP inobrodib + TT125-802, N-803, nivo+relatlimab, REGOBONE NCT02389244 CIC cohort, NTX1088, T-VEC NCT03069378, RP1). Part 2: literature delta since June, Era-B-weighted. Part 3: protocol-v5 recommendation (**user-gated — recommend, never promote**) | `simulation-output/evidence-refresh-2026-12.md` | **In flight** |

Both were told: do not edit existing files; the orchestrator updates `findings-ranking.md` and the
registers. Lane B was told to stay off Lane A's ten citations and its file.

### Open threads / not yet started

- **`findings-ranking.md` + `sims/00-INDEX.md` not yet updated** for tonight's work. ADR-0009's maintenance
  rule requires a row add/update in the **same change** as a new result or a changed perishable band.
  **This is the first thing to do once Lanes A and B land.** Grounding alone (item 2) does not need a row —
  it is not a finding — but the Lane A/B outputs will.
- **No ADR written tonight.** Probably none is needed: verification and refresh are *existing* lanes
  (ADR-0020), not framework changes. If Lane B's result turns out to justify a protocol-v5, that promotion
  is user-gated and may want an ADR — ask the owner, do not append one unilaterally.
- **Nothing committed yet** tonight.

---

## Next steps, in priority order

1. **Reconcile Lanes A and B** when they land: update `simulation-output/findings-ranking.md` (tier /
   confidence / feasibility, per-item), add any new perishable feasibility bands with the 2026-12-18 date
   stamp, and correct in place anything the verification pass refuted. ADR-0020 is **symmetric** — a
   refutation is a more valuable result than a confirmation and must be recorded as prominently.
2. **Decide the ADR-0020 gate question explicitly**: after Lane A, state per-item which Era-B claims are
   promotable into a protocol version and which stay forward-lane. Write the answer down rather than
   leaving it implicit — this is the thing that has blocked Era B for four months.
3. **Surface the protocol-v5 question to the owner** if Lane B recommends it. Promotion is **user-gated**
   (ADR-0020). Do not write a v5 unprompted; `protocol-v4.md` and v1–v3 are retained baselines and are
   never overwritten.
4. **Audit prior sims' `grounding.tsv` for merged spans** (the gotcha above). Cheap, and it would quietly
   invalidate per-entity grounding claims across several sims if widespread. Not urgent, not yet started.
5. **Re-verify `CASE-BASELINE.md` §7** once Lane A lands. If the Era-B spine verifies, §7's "snippet/
   abstract-level only" statement becomes **out of date** — but note the Era-A/Era-B rule: Era-A artifacts
   are never retro-edited. `CASE-BASELINE.md` is itself an **Era-B** document, so it *may* be updated —
   confirm with the owner before editing the canonical baseline.

## Inputs still to process

- None outstanding. Both of tonight's items are triaged in `handoff/input-triage.md` (one excluded as
  off-entity, one excluded as bulk spam per Carol's pre-filter).
- **Standing note:** *extraosseous Ewing sarcoma* is on-topic under Era-B weighting (§5a up-weights the
  Ewing/round-cell family). Tonight's spam batch included that keyword but is still excluded as bulk
  AI-generated content with no verifiable identifier. Genuine extraosseous-Ewing literature in a future
  scan **should** be ingested — don't pattern-match it to tonight's exclusion.

## Standing reminders for any night

- `CASE-BASELINE.md` first. The driver is **genuinely unresolved** (D4 phenocopy 0.386 > D1 cryptic
  CIC-DUX4 0.264). Never default to CIC-DUX4 biology; equally, **never state "it is not CIC-DUX4"** —
  cryptic CIC-DUX4 still holds ~26%, and CIC break-apart FISH has a documented high false-negative rate.
- Reuse existing artifacts before spawning anything (`CLAUDE.md` §0 has the question → artifact table).
  Re-running the full multi-agent cycle is slow, expensive and almost never what the question needs.
- Era-A artifacts (2026-06-02 → 2026-08-01) are **preserved, not rewritten**; `CASE-BASELINE.md` §5 is the
  translation table. Write a *new* dated artifact rather than clobbering.
- No fabricated citations, ever. Tier every claim. Perishable regulatory/trial status must be re-verified
  live and date-stamped — never carried across sessions unchecked.
- Four attack vectors are fixed (V1–V4). New topics are supplementary teams, never a fifth vector.
