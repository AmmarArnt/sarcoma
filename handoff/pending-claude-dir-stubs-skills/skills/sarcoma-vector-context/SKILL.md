---
name: sarcoma-vector-context
description: Loads the compound list, mechanism targets, and caveats for one attack vector (V1 Rate Limiting, V2 Compiler Protection, V3 Hot Patching, V4 Immune Watchdog). Invoke with argument `v1`, `v2`, `v3`, or `v4`. Use instead of loading all of 05-attack-vectors.md when an agent only needs one vector's content. Source: docs/05-attack-vectors.md.
---

**The content of this skill is not in this file.** This file is a loader. The full `sarcoma-vector-context` skill —
every rule, table, checklist and worked example it carries — lives in **`skill-mandates/sarcoma-vector-context.md`**
in the repository root.

## Step 1, before anything else

Read **`skill-mandates/sarcoma-vector-context.md`** and treat it as the complete content of this skill. Nothing below
replaces it, and nothing in this stub is a substitute for it.

This skill takes one vector argument (`v1`, `v2`, `v3` or `v4`; no argument → the cross-vector table). Read the mandate first, then apply the argument to the content it defines.

## If you cannot read it, STOP

A mandate file that is missing, empty, or truncated is a **hard stop**, not a degraded mode:

- Do **not** proceed on this frontmatter, on `CLAUDE.md`, on `docs/`, on an earlier summary, or on
  anything you remember about this skill. A skill must never run on its frontmatter alone — the
  frontmatter is a registration record, not a guardrail.
- Do **not** start research, spawn a specialist, run a simulation, or write any artifact.
- Treat the read as failed if the file is absent, if it is empty, if its first line is not a top-level
  heading naming this skill (sarcoma-vector-context), or if its last line is not the sentinel
  `<!-- END OF MANDATE: sarcoma-vector-context -->`. The sentinel is there so a truncated read fails loudly instead of
  running on half a mandate.

Then report exactly this, and end your turn:

> **`sarcoma-vector-context` SKILL MANDATE MISSING — nothing was run.** `skill-mandates/sarcoma-vector-context.md` could not be read in
> full (state which: absent / empty / no heading / no end sentinel). `.claude/skills/sarcoma-vector-context/SKILL.md` is
> a loader stub with no content of its own, so there is nothing to fall back on. `skill-mandates/` is a
> normal tracked directory — restore the file from git and invoke again.

## Note for whoever edits skill content

Do not add skill content to this stub. It is deliberately inert and changes almost never. Frontmatter
(`name`, `description`, `model` where present) is the only thing that has to live here, because Claude
Code reads it to register the skill at all; changing it needs a staged copy via
`handoff/pending-claude-dir-stubs-skills/`. Everything else belongs in `skill-mandates/sarcoma-vector-context.md`,
which any unattended run can rewrite without a permission prompt (ADR-0041).
