# ADR-0037 — Night numbering is the HANDOFF run index, and only an executed night consumes a number

**Status:** Accepted
**Date:** 2026-12-29 (daytime session, between night 18 and night 19)
**Origin:** owner request — reconcile the `simulation-output/leads-register.md` / `handoff/HANDOFF.md`
night-numbering divergence recorded on nights 17 and 18 and carried, unresolved, since 2026-12-27.
**Supersedes:** nothing. **Extends:** ADR-0025 (a defect in earlier work is recorded, not quietly fixed).

> Research and hypothesis generation only. Nothing in this ADR is a treatment, testing or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`). It is a bookkeeping rule.

---

## 1. Context — the divergence, and what it cost

`simulation-output/leads-register.md`'s `Night` column and `handoff/HANDOFF.md`'s `## Night N` section
headings **disagreed by exactly one from 2026-12-27 onward.** Both files recorded the disagreement
(register night-17 §heading note and the night-18 section preamble; HANDOFF night-17 §8 and night-18 §7),
both declined to resolve it unattended on the correct grounds that renumbering would rewrite the
promotion history of every row, and **neither established which sequence was right.** Every night from
2026-12-27 to 2026-12-29 therefore wrote into a catalog whose spine was ambiguous, and the register —
the file the **multi-night promotion ladder is counted from**, and therefore the file that decides what
may reach the owner — was the one carrying the inflated count.

**Neither file was authoritative, which is why this was resolved from `origin/main` instead.**

## 2. The evidence — derived from git, not from either file

Every nightly run since night 6 opened its own pull request from a branch named
`AmmarArnt/nightly-research-n<N>`, and the PR title names the night. That branch name and that PR title
are **independent of both files** and were written at the start of each run from `origin/main`. Nights
1–3 predate the per-night-PR convention and landed together in PR #44.

### 2a. Canonical reconciliation table

Dates are the run date as the HANDOFF section records it; merge times are CET, from
`git log --first-parent origin/main` cross-checked against `gh pr list --state merged`.

| Night | Run date | PR | Branch | Merge commit | Merged (CET) |
|---|---|---|---|---|---|
| **1** | 2026-12-18 | #44 | `AmmarArnt/nightly-research` | `91358b1` | 2026-12-19 06:50 |
| **2** | 2026-12-19 | #44 | `AmmarArnt/nightly-research` | `91358b1` | 2026-12-19 06:50 |
| **3** | 2026-12-19 | #44 | `AmmarArnt/nightly-research` | `91358b1` | 2026-12-19 06:50 |
| **4** | 2026-12-20 | #45 | `AmmarArnt/nightly-research` | `6f20a9b` | 2026-12-20 15:32 |
| **5** | 2026-12-21 | #46 | `AmmarArnt/nightly-research` | `61a58cc` | 2026-12-21 01:51 |
| **6** | 2026-12-22 | #47 | `…-n6` | `ac14d64` | 2026-12-22 02:36 |
| **7** | 2026-12-23 | #50 | `…-n7` | `c8d3968` | 2026-12-23 09:11 |
| **8** | 2026-12-24 | #51 | `…-n8` | `465e42b` | 2026-12-24 08:36 |
| **9** | 2026-12-24 | #52 | `…-n9` | `2192eac` | 2026-12-24 21:42 |
| **10** | 2026-12-25 | #53 | `…-n10` | `da57a35` | 2026-12-25 01:42 |
| **11** | 2026-12-25 | #54 | `…-n11` | `327c327` | 2026-12-25 14:27 |
| **12** | 2026-12-25 (evening) | #55 | `…-n12` | `e4a3b5a` | 2026-12-25 22:13 |
| **13** | 2026-12-26 | #56 | `…-n13` | `f39f6c9` | 2026-12-26 01:53 |
| **14** | 2026-12-26 | #59 | `…-n14` | `bda2532` | 2026-12-26 18:22 |
| **15** | 2026-12-27 | #61 | `…-n15` | `8088ece` | 2026-12-27 01:50 |
| **16** | 2026-12-27 | #62 | `…-n16` | `03492c6` | 2026-12-27 13:05 |
| **17** | 2026-12-28 | #64 | `…-n17` | `c8e5f8d` | 2026-12-28 01:52 |
| **18** | 2026-12-29 | #66 | `…-n18` | `9679624` | 2026-12-29 06:22 |

**`handoff/HANDOFF.md`'s section headings match this table at every row. The register's `Night` column
matches it through night 16 and is `+1` from there on.** So the HANDOFF sequence is correct and the
register's is the one that needs correcting — a conclusion that rests on the branch names and PR titles,
not on either file's own account of itself.

### 2b. PRs merged in the same window that are NOT nights

| PR | Merge commit | Merged (CET) | What it was |
|---|---|---|---|
| #48, #49 | `904099c`, `116912b` | 2026-12-22 21:20 / 21:29 | `SCOPE.md` boundary + ADR-0028 (from outside the lane) |
| #57, #58 | `48c9057`, `613f653` | 2026-12-26 17:28 / 17:44 | Audit 0001 and its applied edits |
| #60 | `9ccd439` | 2026-12-26 19:06 | **Run 6 (partial)** — a `dispatch.py` cycle, stopped on usage limit |
| **#63** | **`d0d6842`** | **2026-12-27 22:44** | **Cross-vector comparison / Sim 43 — the PR the register mis-credited as "night 17"** |
| #65 | `3dfc2df` | 2026-12-28 22:06 | Daytime cost-reduction pass |
| #67, #68 | `c447f3b`, `0ea5a59` | 2026-12-29 07:16 / 07:30 | Salvage 0001 |
| #69, #70, #71 | `70f8854`, `dfa5177`, `ad5ac59` | 2026-12-29 13:05–13:58 | Agent-mandate inversion and the salvage register rows |

## 3. The cause — a single off-by-one, and the file that found it said so itself

**PR #63 (`AmmarArnt/vector-comparison`, Sim 43, merged 2026-12-27 22:44 CET) was a daytime cross-vector
comparison lane, not a 1 AM nightly run.** The register files its rows under a section headed
`## Cross-vector comparison lane — Sim 43 (2026-12-27)` whose own first words are **"Not a nightly-lane
run."** — and then puts **`17`** in all six of those rows' `Night` cells.

The section's next sentence explains how: *"Every row below is **ONE NIGHT**."* That sentence is about the
**promotion ladder** — each row has accrued one night of independent evidence and none is
`CORROBORATED` — and whoever filled the column read it as a **night index**. The `Night` column carries
both meanings and distinguishes them nowhere. One cell, six times, and every subsequent night inherited
the `+1`.

Two further facts make the single-cause reading safe rather than merely tidy:

- **The register's own section *headings* never diverged.** Line 1577 reads `## Night 17 (2026-12-28)`
  while every row beneath it says `18`. The headings tracked HANDOFF and the column tracked itself, so the
  divergence was **internal to the register** before it was a divergence between two files.
- **The register's night-16 section and `Night` cells both read `16` at 2026-12-27**, matching HANDOFF
  and PR #62. The drift begins at Sim 43 and nowhere earlier.

### 3a. Two hypotheses tested and REFUTED

Both were plausible and neither survives the git evidence. Recorded because a refuted mechanism is worth
as much here as the confirmed one.

1. **"A lost or restarted run consumed a night number in one file and not the other" — REFUTED.** No night
   number is unaccounted for: nights 1–18 map to 16 merged PRs with no gap and no duplicate. The
   permission-prompt failure the hypothesis describes is **real but belongs to night 15, not night 18, and
   it lost nothing**: HANDOFF night-15 §1 records that `bypassPermissions` does not cover writes inside
   `.claude/`, so *"at 1 AM nobody was awake and the coordinator had no allow verb"* — and the two agent
   definition edits were **deferred to `handoff/pending-claude-dir-n15/` as complete replacement files**
   while the run itself completed and merged as PR #61. A deferral, not a loss. *(That directory was
   applied and deleted in the ADR-0036 change on 2026-12-29; its content lives in `agent-mandates/`, and
   no `handoff/pending-claude-dir-n15/` exists today — the deferral itself is the point being made here.)*
2. **"One file counts calendar nights and the other counts executed runs" — REFUTED.** Both count executed
   runs, and both always did. 2026-12-25 carries **three** nights (10, 11, 12) in both files; 2026-12-24,
   2026-12-26 and 2026-12-27 carry two each. Night 2 is governance-only with no research run and still
   holds a number in both. Neither file ever indexed by calendar date.

**On night 18 specifically, the owner's note that it "never reached worker-start" is literally true and is
not evidence of a loss.** HANDOFF night-18 §7 records the decision: the two lanes **ran as Agent-tool
subagents with the orchestrator relaying**, and *"starting them as Orca workers"* was **rejected as the
less reliable path unattended, as on nights 16 and 17.** Night 18 ran V4 + V1, produced Sims 45–47,
ADR-0034 and PR #66, and merged at 06:22 CET on 2026-12-29. Those two notes are **both true and not in
conflict** — one describes the dispatch mechanism, the other the outcome.

## 4. The decision

> **1. The night index is the ordinal of the `## Night N` section in `handoff/HANDOFF.md`, and it is
> anchored to the nightly pull request on `origin/main` (`AmmarArnt/nightly-research-n<N>`). The canonical
> sequence is §2a's table.**
>
> **2. A number is consumed when, and only when, a run writes a `## Night N` section into
> `handoff/HANDOFF.md`.**
>
> **3. `handoff/HANDOFF.md` is authoritative for the night index. `simulation-output/leads-register.md`
> is authoritative for how many independent nights a LEAD has accrued. Neither is authoritative for the
> other's quantity, and on any future disagreement the index is settled from `origin/main`, not by
> preferring a file.**
>
> **4. The DATE stays on every register row and remains authoritative where the index and the date
> conflict** — the one rule both nights got right while carrying the divergence.

### 4a. What happens to the number when a run is lost, restarted, or run twice in one day

| Case | Does it consume a night number? | Why |
|---|---|---|
| **Run completes and writes a HANDOFF section** | **Yes** | The normal case. |
| **Run is LOST** — dies before it writes a HANDOFF section (permission prompt at step 1, crash, usage limit before any artifact) | **NO. The next run takes the number the lost one would have had.** | Nothing was produced to index, and a gap in the sequence is a worse record than no entry. ⚠ **The loss is still recorded** — in the next night's HANDOFF section, as a dated line naming what failed. A lost night is a fact about the lane; it is just not a *number*. |
| **Run is RESTARTED** after a failure, same date, same lanes | **One number, not two.** The restart continues the night it restarted. | One HANDOFF section, one number. |
| **Run executes TWICE in one calendar day** (a second hand-started run, or a catch-up) | **TWO numbers.** | Already the established practice and the correct one: 2026-12-25 holds nights 10, 11 and 12. Night numbers count **runs**, never calendar nights, and the HANDOFF heading says which it was (*"second run of the day"*, *"started by hand, not by the 1 AM automation"*). |
| **A run produces NO research** (governance, wrap-up signal before any lane) but writes a HANDOFF section | **Yes** — night 2 is the standing precedent. | The section is the unit. |
| **A DAYTIME or non-nightly lane** (cross-vector comparison, salvage, audit, cost reduction, a `dispatch.py` run-`N` cycle, an issue-runner pass) | **NO — never.** | **This is the defect this ADR exists to prevent.** Its rows go under a titled non-night section and their `Night` cells read **`NOT A NIGHT INDEX`**, which is a different statement from how many nights of evidence the lead has. |

### 4b. The register's `Night` column: one quantity, stated once

The column's ambiguity is the proximate cause and is closed here. **The `Night` cell holds the night
INDEX — the number from §2a's table — or the literal string `NOT A NIGHT INDEX` where the work was not a
night.** How many independent nights a lead has accrued belongs in the **`Status`** cell, where it was
already being written (`EXPLORING` (2 nights)), and nowhere else.

### 4c. Three counters, not one

The repository runs three independent sequences and conflating any two reproduces this bug in a new
place. Named here so nobody has to rediscover them:

- **Night index** — HANDOFF `## Night N`. Governs the promotion ladder.
- **Run number `N`** — `scripts/dispatch.py`, the full-cycle counter (`…-summary-vN.md`, `protocol-vN.md`).
  **Run 6 is not night 6**; run 6 landed as PR #60 between nights 14 and 15.
- **Sim number** — `sims/00-INDEX.md`, monotonic across both. Taken from `origin/main`, never from a
  stale branch.

## 5. Consequences

- **`simulation-output/leads-register.md` is corrected, visibly.** 60 `Night` cells change; every one
  keeps its prior value inline as `⟨was `N`⟩`, and the file gains a **Night-numbering reconciliation**
  section carrying §2a's table. **No row's evidence, confidence, tier, kill criterion or status is
  touched** — only the index, and only where the index was wrong. The promotion ladder's *counts* were
  never affected: `L-V1-CDK-BRANCHDIFF` had three nights before this correction and has three after.
- **The register's two unresolved-divergence blockquotes are removed** and replaced with a dated
  `RESOLVED` note that quotes what they said. **Removal was conditional on resolution and nothing else.**
- **`handoff/HANDOFF.md` gains a canonical-numbering block** below the standing mandate, where night 19
  reads it. **Its night-17 §8 and night-18 §7 divergence records are left standing** — they are an honest
  account of a decision taken under uncertainty and are annotated, not rewritten (ADR-0025 §1).
- **No other file needed changing, and this was checked rather than assumed.** `findings-ranking.md`
  (including §T, *"Night 18 (2026-12-29)"*), `simulation-output/vector-comparison.md` and
  `agent-mandates/v4-lead.md` all already use the HANDOFF sequence and are therefore already canonical.
- **Nothing is retrofitted.** Era-A artifacts, `protocol-v1..v5` and every executed sim are untouched;
  this is a correction to one column of one file plus a rule, exactly as ADR-0025 requires.
- **Trade-off, stated:** the `⟨was `N`⟩` markers make 60 rows noisier to read. Accepted — a reader who
  quoted `night 19` from this register between 2026-12-27 and today must be able to find what they
  quoted, and a clean renumber would have silently stranded them.

## 6. What this ADR does NOT do

- It does **not** change how many nights any lead has accrued, promote or demote any row, or alter any
  `OWNER-READY` / `CORROBORATED` / `EXPLORING` call.
- It does **not** retro-edit any HANDOFF night section's own narrative.
- It does **not** establish that the nightly automation is reliable, or that a lost night has never
  happened — only that **no night number was lost or duplicated between 2026-12-18 and 2026-12-29**, which
  is the narrower claim the git evidence supports.
- It does **not** touch `.claude/` (writes there are impossible unattended, ADR-0036) and needed nothing
  from it.

## 7. Alternatives considered

| Alternative | Why not |
|---|---|
| **Adopt the register's sequence and renumber HANDOFF** | The register's sequence is the one the git evidence contradicts. It would also mean editing 18 HANDOFF section headings and their hundreds of internal cross-references, against the one file whose headings were right all along. |
| **Leave both and declare the DATE the only identifier** | The promotion ladder counts nights, the mandate gates the owner on *"several separate nights"*, and three nights share 2026-12-25 — a date cannot carry that. It also leaves the ambiguity that caused the bug. |
| **Renumber cleanly, with no `⟨was `N`⟩` markers** | Exactly the silent edit ADR-0025 forbids, and it would strand every outside reference to *"night 19"* written in the last three days. |
| **Record the table and defer the rule** | The owner named the rule as the durable deliverable and is right: a table alone leaves the next daytime lane free to take a number again. |
