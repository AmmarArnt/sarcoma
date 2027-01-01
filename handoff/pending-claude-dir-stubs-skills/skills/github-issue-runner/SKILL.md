---
name: github-issue-runner
description: Manually-invoked workflow that processes exactly ONE GitHub issue end-to-end for the CIC-rearranged sarcoma repo. Picks up the oldest issue labeled `needs attention` (an author follow-up on something Claude already answered), or — if none — the oldest open issue not labeled `running`, `responded`, or `needs attention`. Labels it `running`, does the analysis/research/simulation the issue (and its full thread) asks for (reusing existing artifacts and the sarcoma-* skills, spawning a team only when warranted), opens a PR with the artifacts assigned to the maintainer, posts the findings as an issue comment, then relabels the issue `responded`. Runs one issue per invocation and stops, so the user can drive the queue in sequence. All file work happens in an isolated git worktree off the latest `main`. Invoke when the user asks to "process / pick up / work the next GitHub issue."
---

**The content of this skill is not in this file.** This file is a loader. The full `github-issue-runner` skill —
every rule, table, checklist and worked example it carries — lives in **`skill-mandates/github-issue-runner.md`**
in the repository root.

## Step 1, before anything else

Read **`skill-mandates/github-issue-runner.md`** and treat it as the complete content of this skill. Nothing below
replaces it, and nothing in this stub is a substitute for it.

## If you cannot read it, STOP

A mandate file that is missing, empty, or truncated is a **hard stop**, not a degraded mode:

- Do **not** proceed on this frontmatter, on `CLAUDE.md`, on `docs/`, on an earlier summary, or on
  anything you remember about this skill. A skill must never run on its frontmatter alone — the
  frontmatter is a registration record, not a guardrail.
- Do **not** start research, spawn a specialist, run a simulation, or write any artifact.
- Treat the read as failed if the file is absent, if it is empty, if its first line is not a top-level
  heading naming this skill (github-issue-runner), or if its last line is not the sentinel
  `<!-- END OF MANDATE: github-issue-runner -->`. The sentinel is there so a truncated read fails loudly instead of
  running on half a mandate.

Then report exactly this, and end your turn:

> **`github-issue-runner` SKILL MANDATE MISSING — nothing was run.** `skill-mandates/github-issue-runner.md` could not be read in
> full (state which: absent / empty / no heading / no end sentinel). `.claude/skills/github-issue-runner/SKILL.md` is
> a loader stub with no content of its own, so there is nothing to fall back on. `skill-mandates/` is a
> normal tracked directory — restore the file from git and invoke again.

## Note for whoever edits skill content

Do not add skill content to this stub. It is deliberately inert and changes almost never. Frontmatter
(`name`, `description`, `model` where present) is the only thing that has to live here, because Claude
Code reads it to register the skill at all; changing it needs a staged copy via
`handoff/pending-claude-dir-stubs-skills/`. Everything else belongs in `skill-mandates/github-issue-runner.md`,
which any unattended run can rewrite without a permission prompt (ADR-0041).
