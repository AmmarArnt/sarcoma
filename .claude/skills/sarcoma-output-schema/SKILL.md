---
name: sarcoma-output-schema
description: Returns the output-file schema for a specific agent role in the CIC-rearranged sarcoma simulation. Invoke with one of the role arguments (v1-lead, v2-lead, v3-lead, v4-lead, food-specialist, supplement-specialist, bioavailability-specialist, antioxidant-specialist, dna-repair-specialist, anti-inflammatory-specialist, epigenetic-therapy-specialist, differentiation-therapy-specialist, protac-aso-specialist, synthetic-lethality-specialist, checkpoint-tcell-specialist, nk-cell-specialist, microbiome-immune-specialist, neoantigen-vaccine-specialist, mrna-vaccine-lead, mrna-immune-effects, mrna-oncogenic-risk, metastatic-specialist, orchestrator). Source: docs/06-agent-architecture.md.
model: haiku
---

**The content of this skill is not in this file.** This file is a loader. The full `sarcoma-output-schema` skill —
every rule, table, checklist and worked example it carries — lives in **`skill-mandates/sarcoma-output-schema.md`**
in the repository root.

## Step 1, before anything else

Read **`skill-mandates/sarcoma-output-schema.md`** and treat it as the complete content of this skill. Nothing below
replaces it, and nothing in this stub is a substitute for it.

This skill takes one role argument (`v1-lead`, `orchestrator`, `food-specialist`, …). Read the mandate first, then apply the argument to the content it defines.

## If you cannot read it, STOP

A mandate file that is missing, empty, or truncated is a **hard stop**, not a degraded mode:

- Do **not** proceed on this frontmatter, on `CLAUDE.md`, on `docs/`, on an earlier summary, or on
  anything you remember about this skill. A skill must never run on its frontmatter alone — the
  frontmatter is a registration record, not a guardrail.
- Do **not** start research, spawn a specialist, run a simulation, or write any artifact.
- Treat the read as failed if the file is absent, if it is empty, if its first line is not a top-level
  heading naming this skill (sarcoma-output-schema), or if its last line is not the sentinel
  `<!-- END OF MANDATE: sarcoma-output-schema -->`. The sentinel is there so a truncated read fails loudly instead of
  running on half a mandate.

Then report exactly this, and end your turn:

> **`sarcoma-output-schema` SKILL MANDATE MISSING — nothing was run.** `skill-mandates/sarcoma-output-schema.md` could not be read in
> full (state which: absent / empty / no heading / no end sentinel). `.claude/skills/sarcoma-output-schema/SKILL.md` is
> a loader stub with no content of its own, so there is nothing to fall back on. `skill-mandates/` is a
> normal tracked directory — restore the file from git and invoke again.

## Note for whoever edits skill content

Do not add skill content to this stub. It is deliberately inert and changes almost never. Frontmatter
(`name`, `description`, `model` where present) is the only thing that has to live here, because Claude
Code reads it to register the skill at all; changing it needs a staged copy via
`handoff/pending-claude-dir-stubs-skills/`. Everything else belongs in `skill-mandates/sarcoma-output-schema.md`,
which any unattended run can rewrite without a permission prompt (ADR-0041).
