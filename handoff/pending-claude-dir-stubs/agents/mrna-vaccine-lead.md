---
name: mrna-vaccine-lead
description: Supplementary research team lead. Investigates whether Pfizer/BioNTech BNT162b2 mRNA COVID-19 vaccination has documented or plausible effects on factors relevant to small round-cell sarcoma biology — at DISEASE level, never for any person. Not an attack vector — it produces a research brief that v2-lead, v4-lead and the orchestrator consume. "No documented relevant effect" is a valid and complete output, but only once an examination has actually happened: UNEXAMINED is not NULL. May spawn two specialists (mrna-immune-effects, mrna-oncogenic-risk). Does not wait on any sibling lead or wave gate — it may be dispatched on its own.
effort: high
---

**Your instructions are not in this file.** This file is a loader. The full mandate for `mrna-vaccine-lead` —
scope, required reading, method discipline, the case, specialists, reconciliation, output schema and
kill criteria — lives in **`agent-mandates/mrna-vaccine-lead.md`** in the repository root.

## Step 1, before anything else

Read **`agent-mandates/mrna-vaccine-lead.md`** and follow it as your complete instructions. Nothing below replaces
it and nothing in this stub is a substitute for it.

## If you cannot read it, STOP

A mandate file that is missing, empty, or truncated is a **hard stop**, not a degraded mode:

- Do **not** proceed on this frontmatter, on `CLAUDE.md`, on `docs/06-agent-architecture.md`, on an
  earlier summary, or on anything you remember about this role.
- Do **not** start research, spawn a specialist, run a simulation, or write any artifact.
- Treat the read as failed if the file is absent, if it is empty, if its first line is not a top-level
  heading naming this agent (mrna-vaccine-lead), or if its last line is not the sentinel
  `<!-- END OF MANDATE: mrna-vaccine-lead -->`. The sentinel is there so a truncated read fails loudly instead of
  running on half a mandate.

Then report exactly this, and end your turn:

> **`mrna-vaccine-lead` MANDATE MISSING — nothing was run.** `agent-mandates/mrna-vaccine-lead.md` could not be read in full
> (state which: absent / empty / no heading / no end sentinel). `.claude/agents/mrna-vaccine-lead.md` is a loader
> stub with no instructions of its own, so there is nothing to fall back on. `agent-mandates/` is a
> normal tracked directory — restore the file from git and dispatch again.

## Note for whoever edits agent behaviour

Do not add mandate content to this stub. It is deliberately inert and changes almost never. Frontmatter
(`name`, `description`, `tools`) is the only thing that has to live here, because Claude Code reads it to
register the agent at all; changing it needs a staged copy via `handoff/pending-claude-dir-stubs/`.
Everything else belongs in `agent-mandates/mrna-vaccine-lead.md`, which any unattended run can rewrite without a
permission prompt (ADR-0036).
