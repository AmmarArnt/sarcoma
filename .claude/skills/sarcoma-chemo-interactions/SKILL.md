---
name: sarcoma-chemo-interactions
description: Scaffolding checklist for checking dietary or supplement candidates against the standard-of-care chemotherapy regimen for CIC-rearranged sarcoma (VDC/IE — vincristine, doxorubicin, cyclophosphamide, ifosfamide, etoposide). Lists the drugs, their metabolic axes, and the well-documented interaction classes that any candidate compound must be screened against. This skill does NOT pre-encode specific compound-by-compound interactions to avoid fabrication risk — the agent looks them up in real sources. Invoke whenever a vector lead or sub-agent is about to recommend any dietary, supplement, or polyphenol intervention.
---

**The content of this skill is not in this file.** This file is a loader. The full `sarcoma-chemo-interactions` skill —
every rule, table, checklist and worked example it carries — lives in **`skill-mandates/sarcoma-chemo-interactions.md`**
in the repository root.

## Step 1, before anything else

Read **`skill-mandates/sarcoma-chemo-interactions.md`** and treat it as the complete content of this skill. Nothing below
replaces it, and nothing in this stub is a substitute for it.

## If you cannot read it, STOP

A mandate file that is missing, empty, or truncated is a **hard stop**, not a degraded mode:

- Do **not** proceed on this frontmatter, on `CLAUDE.md`, on `docs/`, on an earlier summary, or on
  anything you remember about this skill. A skill must never run on its frontmatter alone — the
  frontmatter is a registration record, not a guardrail.
- Do **not** start research, spawn a specialist, run a simulation, or write any artifact.
- Treat the read as failed if the file is absent, if it is empty, if its first line is not a top-level
  heading naming this skill (sarcoma-chemo-interactions), or if its last line is not the sentinel
  `<!-- END OF MANDATE: sarcoma-chemo-interactions -->`. The sentinel is there so a truncated read fails loudly instead of
  running on half a mandate.

Then report exactly this, and end your turn:

> **`sarcoma-chemo-interactions` SKILL MANDATE MISSING — nothing was run.** `skill-mandates/sarcoma-chemo-interactions.md` could not be read in
> full (state which: absent / empty / no heading / no end sentinel). `.claude/skills/sarcoma-chemo-interactions/SKILL.md` is
> a loader stub with no content of its own, so there is nothing to fall back on. `skill-mandates/` is a
> normal tracked directory — restore the file from git and invoke again.

## Note for whoever edits skill content

Do not add skill content to this stub. It is deliberately inert and changes almost never. Frontmatter
(`name`, `description`, `model` where present) is the only thing that has to live here, because Claude
Code reads it to register the skill at all; changing it needs a staged copy via
`handoff/pending-claude-dir-stubs-skills/`. Everything else belongs in `skill-mandates/sarcoma-chemo-interactions.md`,
which any unattended run can rewrite without a permission prompt (ADR-0041).
