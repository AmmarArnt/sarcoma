# `pending-claude-dir-stubs-skills/` — the one-time copy that ends skill staging forever

> ## ✅ STATUS, 2027-01-01 — the `cp` HAS BEEN RUN; this directory is KEPT, but only as a destination
>
> The eight stubs below were installed in `.claude/skills/` by **PR #79 (`81f46a2`)** and re-verified
> byte-identical the same afternoon (`diff -ru .claude/skills handoff/pending-claude-dir-stubs-skills/skills`
> → no differences). **Nothing in the "The copy" section below needs running again.**
>
> **This directory is kept deliberately**, as the "After applying" section says: it remains the destination
> for a future skill **frontmatter** change (`name`, `description`, `model`), because that has to live in
> the file Claude Code reads to register the skill at all. **Content changes never stage again** — edit
> `skill-mandates/<name>.md` directly.
>
> **`handoff/pending-claude-dir-n20/`, `-n22/` and `-stubs/` were DELETED on 2027-01-01**, on the owner's
> instruction, after each file in them was diffed against its live mandate and every staged correction was
> confirmed carried forward. **It is the only staging directory that still exists.**

**Eight files. One `cp` block. After it, no skill edit ever needs a staged copy again.**

This directory stages the **loader stubs** for every skill, so that `.claude/skills/` stops holding skill
*content* and holds only registration frontmatter. It is the skills half of the split ADR-0036 made for
agents; the decision is **ADR-0041**.

> ⚠ **Why this is staged rather than applied.** Writes inside `.claude/` are impossible unattended — no
> permission grant and no permission mode covers them (probed 2026-12-29, **ADR-0036**), and attempting one
> raises a prompt nobody is awake to click, which is how a night is lost. This change was prepared in a
> daytime worktree and **still did not write inside `.claude/`**, deliberately: the rule holds regardless of
> who is awake.

## Why this is worth doing once

`.claude/skills/*/SKILL.md` has been the project's standing correction hole. Four staging directories
queued skill fixes before this one, and **the three files staged on night 20 (2026-12-30) were still
unapplied two nights later** — verified by diff on 2027-01-01. `sarcoma-contract` is loaded by *every*
lead, *every* sub-agent and the orchestrator, so each unapplied night left every agent in the project
reading a retracted fact.

**After this copy, the failure mode is gone:** a night edits `skill-mandates/<name>.md` directly, like any
other repo file, and the correction is live the same night.

## What each staged file is

Every stub is inert: frontmatter (`name`, `description`, and `model` where one was pinned) plus an
instruction to read `skill-mandates/<name>.md` and a **hard-stop clause** if that file is missing, empty or
truncated. A skill can therefore never silently run on frontmatter alone — the frontmatter is a
registration record, not a guardrail.

| Staged file | Destination | Mandate it points to |
|---|---|---|
| `skills/github-issue-runner/SKILL.md` | `.claude/skills/github-issue-runner/SKILL.md` | `skill-mandates/github-issue-runner.md` |
| `skills/sarcoma-chemo-interactions/SKILL.md` | `.claude/skills/sarcoma-chemo-interactions/SKILL.md` | `skill-mandates/sarcoma-chemo-interactions.md` |
| `skills/sarcoma-contract/SKILL.md` | `.claude/skills/sarcoma-contract/SKILL.md` | `skill-mandates/sarcoma-contract.md` |
| `skills/sarcoma-orchestrator-intake/SKILL.md` | `.claude/skills/sarcoma-orchestrator-intake/SKILL.md` | `skill-mandates/sarcoma-orchestrator-intake.md` |
| `skills/sarcoma-output-schema/SKILL.md` | `.claude/skills/sarcoma-output-schema/SKILL.md` | `skill-mandates/sarcoma-output-schema.md` (keeps `model: haiku`) |
| `skills/sarcoma-pre-output-check/SKILL.md` | `.claude/skills/sarcoma-pre-output-check/SKILL.md` | `skill-mandates/sarcoma-pre-output-check.md` |
| `skills/sarcoma-vector-context/SKILL.md` | `.claude/skills/sarcoma-vector-context/SKILL.md` | `skill-mandates/sarcoma-vector-context.md` |
| `skills/README.md` | `.claude/skills/README.md` | pointer only → `skill-mandates/README.md` |

## The copy

```sh
cd /Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research

# Look before overwriting (optional — every destination is being replaced wholesale):
diff -ru .claude/skills handoff/pending-claude-dir-stubs-skills/skills

# Apply:
cp handoff/pending-claude-dir-stubs-skills/skills/github-issue-runner/SKILL.md         .claude/skills/github-issue-runner/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/sarcoma-chemo-interactions/SKILL.md  .claude/skills/sarcoma-chemo-interactions/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/sarcoma-contract/SKILL.md            .claude/skills/sarcoma-contract/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/sarcoma-orchestrator-intake/SKILL.md .claude/skills/sarcoma-orchestrator-intake/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/sarcoma-output-schema/SKILL.md       .claude/skills/sarcoma-output-schema/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/sarcoma-pre-output-check/SKILL.md    .claude/skills/sarcoma-pre-output-check/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/sarcoma-vector-context/SKILL.md      .claude/skills/sarcoma-vector-context/SKILL.md
cp handoff/pending-claude-dir-stubs-skills/skills/README.md                            .claude/skills/README.md
```

## How to check it worked

```sh
# Every stub should be ~40 lines and contain no skill content:
wc -l .claude/skills/*/SKILL.md

# Every skill should still register (names and descriptions unchanged):
head -3 .claude/skills/*/SKILL.md

# The four corrections should be live, via the mandates:
grep -n "2026-06-22" skill-mandates/sarcoma-{contract,vector-context,orchestrator-intake}.md
grep -n "14–43%"     skill-mandates/sarcoma-contract.md
grep -n "Le Gal 2015" skill-mandates/sarcoma-pre-output-check.md
```

Then invoke any skill once (`/sarcoma-contract` is the cheapest) and confirm the agent reports reading
`skill-mandates/sarcoma-contract.md`.

## After applying

`handoff/pending-claude-dir-n20/`, `handoff/pending-claude-dir-n22/` and
`handoff/pending-claude-dir-stubs/` are all **superseded by this change** and can be deleted — their
corrections are already carried forward into `skill-mandates/`, which is now the authoritative copy. The PR
body states the recommendation on when to remove them.

✅ **Done 2027-01-01, on the owner's instruction.** All three are deleted. The carried-forward claim was
verified first, file by file, before anything was removed:

- **`-n20/`** — its three staged skill files are byte-identical to `skill-mandates/sarcoma-contract.md`,
  `-vector-context.md` and `-orchestrator-intake.md` apart from the frontmatter→header swap and the
  `END OF MANDATE` sentinel. Tazemetostat **2026-06-22** and FISH **14–43%** confirmed live.
- **`-n22/`** — its one staged file is byte-identical to `skill-mandates/sarcoma-pre-output-check.md` on
  the same terms; item A6 reads **Le Gal 2015, PMID 26446958**.
- **`-stubs/`** — its six agent stubs are byte-identical to the installed `.claude/agents/*.md`; its four
  skill files match the mandates, with `-vector-context` and `-orchestrator-intake` differing **only** by
  the stale `2026-03-09` date that `-n20/` corrected, and `sarcoma-output-schema`'s `model: haiku` present
  in the live stub. Interaction class 9 is live as §9 of `skill-mandates/sarcoma-chemo-interactions.md`.

This directory itself can be deleted once the `cp` block above has run, **except** that it remains the
destination for any future *frontmatter* change (`name`, `description`, `model`). Content changes never
come here again.
