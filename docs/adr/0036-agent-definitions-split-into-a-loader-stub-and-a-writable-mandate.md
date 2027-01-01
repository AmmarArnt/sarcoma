# ADR-0036 — Agent definitions are split into a loader stub and a writable mandate

**Status:** Accepted
**Date:** 2026-12-29
**Origin:** Owner instruction, 2026-12-29 — *"settle this for good"*, after five consecutive pending
`.claude/` handoff directories went unapplied and a worker task ("Apply the audit edits to v1-lead and
v3-lead", 2026-12-26) failed on the same obstacle.
**Deciders:** Owner (decision), this change (implementation).
**Extends:** ADR-0023 (model and effort per agent, leads pass `model` when spawning).
**Supersedes:** nothing. It changes **where** an agent definition lives, not what any definition says.

> Infrastructure only. Nothing in this ADR is a scientific claim, a treatment, testing, dietary or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`).

> ✅ **Amendment, 2027-01-01 (owner instruction) — the staging directories this ADR names are GONE.**
> `handoff/pending-claude-dir-stubs/`, where §3 stages the stubs once and §4 parks the four skill files,
> was **deleted** after its six agent stubs were verified byte-identical to the installed
> `.claude/agents/*.md` and its four skill files were verified carried into `skill-mandates/`. `-n20/` and
> `-n22/` went with it; the five this ADR lists as consumed (`-n15/`, `-n16/`, `-n17/`, `-models/`,
> `-n18/`) were already gone. **The only staging directory that still exists is
> `handoff/pending-claude-dir-stubs-skills/`** (skill frontmatter; ADR-0041). Everything §3's `cp` list
> pointed at is installed. **An agent frontmatter change now needs a newly created directory** — the six
> installed stubs still name `-stubs/`, and writes inside `.claude/` cannot correct them, so
> `agent-mandates/README.md` carries that caveat instead. The decision below is unchanged.

---

## 1. The decision

> **An agent definition is two files. `.claude/agents/<name>.md` is a loader stub carrying only the
> frontmatter Claude Code needs to register the agent, plus an instruction to read its mandate and fail
> loudly if it cannot. `agent-mandates/<name>.md` is a normal tracked repo file holding the entire
> mandate, and is where every future edit goes.**

The dependency is inverted on purpose: the file an unattended run **cannot** write is the one that
almost never changes, and the file that changes constantly is one it can write freely.

## 2. Context — why the old arrangement could not work

Claude Code refuses writes inside `.claude/` and raises a permission prompt only a person can click. A
night running at 01:00 has nobody to click it, so an agent-definition edit ends the lane.

**This was probed directly on 2026-12-29 and it is structural, not a configuration mistake.** In a
scratch project carrying **both** `"Edit(.claude/**)"` in `permissions.allow` **and**
`"defaultMode": "bypassPermissions"`, an edit to `.claude/agents/probe-lead.md` still failed with
*"Claude requested permissions to write … but you haven't granted it yet"* and the file was unchanged,
while an edit to a file one directory up succeeded in the same session. **No allow rule and no
permission mode makes it work.**

The workaround — staging intended-final files in `handoff/pending-claude-dir-*/` for the owner to copy —
did not close the loop. At the time of this decision **five** such directories were outstanding
(`-n15/`, `-n16/`, `-n17/`, `-models/`, `-n18/`), none ever applied, and the consequence was not
cosmetic: **the five vector lead agents had not actually run from a current definition since night 1.**
Every audit finding those nights produced — the missing `SCOPE.md` block in `mrna-vaccine-lead` and
`v4-lead`, the deadlocking `dispatch.py gate` line, the Sayin 2014 → Le Gal 2015 misattribution, the
whole ADR-0029…0033 method-discipline block — was written, committed, and never reached a running agent.
A staging step whose backlog grows monotonically is not a workaround; it is a queue nobody drains.

## 3. What this change does, concretely

- Creates **`agent-mandates/`** (top level) with one mandate per agent: `v1-lead`, `v2-lead`, `v3-lead`,
  `v4-lead`, `mrna-vaccine-lead`, `orchestrator`, plus a `README.md` describing the scheme.
- **Applies the whole backlog.** The five pending directories formed a strictly cumulative chain
  (n15 → n16 → n17 → `-models/` → n18), verified file-by-file rather than assumed; n18 was the newest
  intended version of all six agent files and is what the mandates carry, byte-for-byte below their
  three-line meta header. The consumed directories are deleted.
- **The stub fails loudly.** It instructs the agent to stop and report if the mandate is absent, empty,
  or truncated — judged by a required opening heading and a closing
  `<!-- END OF MANDATE: <name> -->` sentinel — and forbids reconstructing the mandate from `CLAUDE.md`,
  `docs/06-agent-architecture.md`, an earlier summary, or memory. *A lead running on an empty mandate
  without complaining is the one new failure mode this design introduces, and the stub is where it is
  closed.*
- **No `model:` in the stub.** The night passes `model` explicitly at spawn (ADR-0023). The value each
  agent was pinned to is recorded in `agent-mandates/README.md` so the information is not lost;
  `effort: high` stays in the frontmatter.
- Stubs are staged **once** in `handoff/pending-claude-dir-stubs/` with an exact `cp` line per file.

## 4. Consequences

**What changes for a night:** editing an agent's behaviour is now an ordinary file edit. No prompt, no
staging directory, no owner step, no lost lane. `CLAUDE.md` §8 is updated to match, and §4 now points at
`agent-mandates/` for mandate content.

**Tiering (`CLAUDE.md` §8).** `agent-mandates/` is **Tier 3** — contributor/LLM-facing, not a reader
deliverable — and the convention would normally put Tier 3 under `docs/` or `sims/`. It sits at the top
level by owner instruction, because the path is referenced from inside `.claude/` by a file that cannot
be edited unattended: a short, stable path is the point of the design, and moving it later costs a
staged copy of all six stubs. This ADR is its `docs/adr/` row.

**The two honest trade-offs:**

1. **One extra level of indirection.** Reading what an agent does now takes two files instead of one, and
   a stub whose mandate is missing is an agent that cannot run at all. The loud-failure requirement is
   the mitigation, not a cure: it converts a silent wrong answer into a reported stop, which is strictly
   better but still a lost dispatch.
2. **A frontmatter change still needs a human.** `name`, `description` and `tools` must live in the file
   Claude Code reads to register the agent, so changing any of them is still a staged copy. This is
   narrow — `description` only steers agent selection, never behaviour — but it is real, and it means
   "agent definitions never need a human again" is true of mandates and not quite true of frontmatter.

**What it explicitly does NOT do:**

- **It does not touch skills.** `.claude/skills/*/SKILL.md` has the identical problem and still needs a
  staged copy per edit; the four unapplied skill files are carried forward into
  `handoff/pending-claude-dir-stubs/skills/`. The same split would work there and is deliberate
  follow-up work, not part of this change.
- **It does not judge any mandate's content.** Text was moved, not rewritten. Stale framing inside a
  mandate stays stale and is a lane's job on a later night; `orchestrator.md` in particular remains the
  one definition that has never been audited (night 18's note).
- It creates no vector, no team, no axis, and no new deliverable; it re-weights nothing and retrofits no
  existing artifact.

## 5. Alternatives considered

- **A settings grant or `bypassPermissions`.** Probed on 2026-12-29 and both failed; see §2. This is
  what forces a structural answer rather than a configuration one.
- **Keep staging, but make the queue visible** (a nightly reminder, a CI check that fails while a
  pending directory exists). Does not remove the human step; it only makes a lane louder about being
  blocked, and the backlog was already loud.
- **Have the night ask for the write at 1 AM.** The prompt has no one to answer it. This is the status
  quo that lost the lane.
- **A symlink from `.claude/agents/<name>.md` to the mandate.** Rejected: the frontmatter must be in the
  file Claude Code reads, a symlink's target would still carry YAML the mandate should not, and
  symlink-following inside `.claude/` is an assumption about the harness rather than a property of it.
- **A pre-run script that copies mandates into `.claude/`.** It would be a write into `.claude/` by
  another name — the same prompt, from a less obvious place — and `CLAUDE.md` §7 forbids improvising new
  scheduled automation.
