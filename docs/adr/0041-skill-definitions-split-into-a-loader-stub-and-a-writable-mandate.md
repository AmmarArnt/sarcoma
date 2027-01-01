# ADR-0041 — Skill definitions are split into a loader stub and a writable mandate

**Status:** Accepted
**Date:** 2027-01-01
**Origin:** Owner instruction, 2027-01-01 — approved in two answers: stage it as a branch and a pull
request, and *"yes, move skill content out of `.claude/` so the staging queue stops recurring."* Prompted
by night 22's finding that the three skill files staged on night 20 (2026-12-30) were **still unapplied
two nights later**, verified by diff on 2027-01-01.
**Deciders:** Owner (decision), this change (implementation).
**Extends:** **ADR-0036** (the identical split for agent definitions). This ADR is the follow-up ADR-0036
§4 named as "deliberate follow-up work, not part of this change."
**Supersedes:** nothing. It changes **where** a skill's content lives, not what any skill says — except
for four verified string corrections carried forward (§4).

> Infrastructure only. Nothing in this ADR is a scientific claim, a treatment, testing, dietary or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`).

> ✅ **Amendment, later the same day (2027-01-01, owner instruction) — the superseded staging directories are DELETED.**
> `handoff/pending-claude-dir-n20/` (§2, the three skill files still unapplied on 2027-01-01),
> `handoff/pending-claude-dir-n22/` and `handoff/pending-claude-dir-stubs/` were removed after each file in
> them was diffed against the live mandate: **all four corrections in §4 are present in
> `skill-mandates/`**, and `-stubs/`'s six agent stubs are byte-identical to the installed
> `.claude/agents/*.md`. **`handoff/pending-claude-dir-stubs-skills/` (§3, §5) is KEPT** — it is still the
> destination for a skill *frontmatter* change, and its one-time `cp` has been run (PR #79). The decision
> below is unchanged.

---

## 1. The decision

> **A skill definition is two files. `.claude/skills/<name>/SKILL.md` is a loader stub carrying only the
> frontmatter Claude Code needs to register the skill, plus an instruction to read its mandate and fail
> loudly if it cannot. `skill-mandates/<name>.md` is a normal tracked repo file holding the entire skill
> content, and is where every future edit goes.**

The dependency is inverted on purpose, exactly as in ADR-0036: the file an unattended run **cannot** write
is the one that almost never changes, and the file that changes constantly is one it can write freely.

## 2. Context — the queue ADR-0036 left open

ADR-0036 fixed agents and explicitly did not fix skills. The consequence was predictable and it arrived:

- Writes inside `.claude/` remain impossible unattended — no permission grant and no permission mode
  covers them (probed 2026-12-29, ADR-0036 §2). A 1 AM lane has nobody to click the prompt.
- Four staging directories queued skill fixes before this change. **The night-20 staging
  (`pending-claude-dir-n20/`, three skill files) was still unapplied on 2027-01-01** — two nights and two
  merged PRs later.
- Worse, the night-20 README records that *the previous staging directory was applied with the stale
  tazemetostat date still inside two of its files.* Staging did not merely delay the fix; it propagated a
  retracted fact while appearing to resolve it.

**Why this mattered more for skills than for agents.** `sarcoma-contract` is loaded by *every* lead,
*every* sub-agent and the orchestrator; `sarcoma-vector-context` by all four vectors;
`sarcoma-pre-output-check` by every agent immediately before it writes. An unapplied skill correction is
therefore handed to the whole project on every run, not to one lane. Three independent lanes (V3 night 17,
the mRNA lane night 17, V2 night 16) each reported stale content in the same skills —
`simulation-output/leads-register.md` row `L-V3-CITATION-INFRA-STALE` records that **the recurrence is
itself the finding.**

## 3. What this change does, concretely

- Creates **`skill-mandates/`** (top level) with one mandate per skill — `github-issue-runner`,
  `sarcoma-chemo-interactions`, `sarcoma-contract`, `sarcoma-orchestrator-intake`,
  `sarcoma-output-schema`, `sarcoma-pre-output-check`, `sarcoma-vector-context` — plus a `README.md`
  carrying the scheme, the skill catalog, the token math, the chaining order and the ADR-0004 ownership
  rules that `.claude/skills/README.md` used to hold.
- **Content was moved, not rewritten.** Each mandate is the skill's body verbatim below a generated
  four-line provenance header, with the body's own H1 folded into the mandate heading. Verified
  mechanically: every non-empty source line appears in its mandate.
- **The stub fails loudly.** It instructs the invoking agent to stop and report if the mandate is absent,
  empty, or truncated — judged by a required opening `# <name> — skill mandate` heading and a closing
  `<!-- END OF MANDATE: <name> -->` sentinel — and forbids reconstructing the skill from `CLAUDE.md`,
  `docs/`, an earlier summary, or memory. *A guardrail skill that runs on frontmatter alone is a
  guardrail silently switched off; the frontmatter is a registration record, not a guardrail.* This is the
  one new failure mode the design introduces and the stub is where it is closed.
- **Frontmatter is preserved exactly**, including `model: haiku` on `sarcoma-output-schema`, the one skill
  with a pinned model.
- `.claude/skills/README.md` becomes a pointer to `skill-mandates/README.md`.
- Stubs are staged **once** in `handoff/pending-claude-dir-stubs-skills/` with an exact `cp` line per
  file. **This change did not write inside `.claude/`** — the rule holds in a daytime worktree too.

## 4. The four corrections carried forward

This change is the occasion to clear the staged backlog at its destination rather than restage it. Each
string was **re-verified against its primary authority**, not taken from the staged summary:

| Correction | Was | Now | Verified against |
|---|---|---|---|
| Tazemetostat withdrawal (3 skills) | "US indications withdrawn **2026-03-09**" | FDA approval of **NDA 211723, all three indications, withdrawn effective 2026-06-22** | **Federal Register doc 2026-12367, 91 FR 37120**, fetched live 2027-01-01; `DATES:` reads verbatim *"Approval is withdrawn as of June 22, 2026."* |
| CIC break-apart FISH false-negative (`sarcoma-contract`) | **14–46%** | **14–43%** | `CASE-BASELINE.md` §2 (correction of 2026-12-19), backed by PMIDs 28493604 / 39985394 / 39921488 |
| NAC / melanoma / metastasis (`sarcoma-pre-output-check` Part A item 6) | "NAC accelerated metastasis in **Sayin 2014 mouse melanoma** model" | **Le Gal 2015, PMID 26446958** — *"Antioxidants can increase melanoma metastasis in mice"* | NCBI esummary, fetched live 2027-01-01 |
| …and the paper it was conflated with | (same line) | **Sayin 2014, PMID 24477002** — *"Antioxidants accelerate lung cancer progression in mice"*: **lung**, **progression** | NCBI esummary, fetched live 2027-01-01 |

**None was rejected.** The third and fourth are one line: a hybrid of two real papers, sitting in the file
every agent reads immediately before writing output, specifically to catch citation defects of that class.
The other six skills already carried the corrected NAC attribution; `sarcoma-pre-output-check` was the
last one with the hybrid.

⚠ The tazemetostat correction is **perishable and stays perishable.** It is not cleared by being written
here: `2026-06-22` is the FDA *approval-withdrawal* date, distinct from Ipsen's 2026-03-09 market-withdrawal
announcement and from HUTCHMED's and Eisai's separate regional actions (`agent-mandates/v3-lead.md` holds
the full three-event table). **openFDA lags the Federal Register** — for a withdrawal of approval, read the
Register.

## 5. Consequences

**What changes for a night:** editing a skill's content is now an ordinary file edit. No prompt, no
staging directory, no owner step, no lost lane, no correction shipped stale because a queue was not
drained. `CLAUDE.md` §6 and §8 are updated to match.

**Tiering (`CLAUDE.md` §8).** `skill-mandates/` is **Tier 3** — contributor/LLM-facing, not a reader
deliverable. It sits at the top level for the same reason `agent-mandates/` does: the path is referenced
from inside `.claude/` by a file that cannot be edited unattended, so a short, stable path is the point of
the design, and moving it later costs a staged copy of all eight stubs. This ADR is its `docs/adr/` row.

**The honest trade-offs:**

1. **One extra file read per skill invocation.** Skills exist to keep loaded context lean, and this adds a
   read to every one of them. Accepted deliberately: a stale guardrail costs more than a second read, and
   the read is of the same bytes the stub used to hold.
2. **One extra level of indirection.** Reading what a skill says now takes two files, and a stub whose
   mandate is missing is a skill that cannot run. The loud-failure clause converts a silent wrong answer
   into a reported stop — strictly better, still a lost invocation.
3. **A frontmatter change still needs a human.** `name`, `description` and `model` must live in the file
   Claude Code reads to register the skill, so changing any of them is still a staged copy via
   `handoff/pending-claude-dir-stubs-skills/`. Narrow — `description` only steers when a skill is picked,
   never what it says — but real.
4. **The one-time copy is still a human step, and until it runs nothing improves.** This ADR does not
   eliminate the owner step; it makes it the *last* one.

**What it explicitly does NOT do:**

- **It does not judge any skill's content** beyond the four verified corrections in §4. Text was moved.
  Stale framing inside a mandate stays stale and is a lane's job on a later night.
- It does not touch nightly research state — no night section in `handoff/HANDOFF.md`, no row in
  `simulation-output/leads-register.md` or `findings-ranking.md`.
- It creates no vector, no team, no axis, and no new deliverable; it re-weights nothing and retrofits no
  existing artifact.

## 6. Alternatives considered

- **Restage the four corrections again** (a fifth pending directory). This is the status quo whose failure
  rate is now measured at four for four. Rejected on evidence.
- **A settings grant or `bypassPermissions`.** Probed 2026-12-29 (ADR-0036 §2); both failed. Unchanged.
- **Apply the `cp` from this task.** Refused by construction: an attempt to write inside `.claude/` is how
  a night is lost, and the rule does not weaken because a human happens to be awake.
- **A symlink, or a pre-run script that copies mandates into `.claude/`.** Rejected for the reasons
  ADR-0036 gives: the frontmatter must be in the file Claude Code reads, and a copy step is a write into
  `.claude/` by another name — plus `CLAUDE.md` §7 forbids improvising scheduled automation.
- **Put skill content in `docs/` and have the stub point there.** Workable, but it would split the
  loader-stub convention across two directory names for no gain; `skill-mandates/` next to
  `agent-mandates/` means one pattern to learn, not two.
