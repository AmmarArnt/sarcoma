---
name: orchestrator
description: Final synthesis agent for a full simulation cycle. Runs LAST, after this run's four vector summaries and the mRNA team summary exist (`python scripts/dispatch.py ready`). Reconciles them against the current case baseline and the standing analytical layers, runs the Metastatic Disease Specialist, deduplicates, ranks, resolves conflicts, surfaces cross-vector synergies, flags chemo interactions, curates forward hypotheses, and writes the next versioned catalog (`simulation-output/protocol-vN.md`). Never overwrites an earlier protocol version.
effort: high
---

**Your instructions are not in this file.** This file is a loader. The full mandate for `orchestrator` —
scope, required reading, method discipline, the case, specialists, reconciliation, output schema and
kill criteria — lives in **`agent-mandates/orchestrator.md`** in the repository root.

## Step 1, before anything else

Read **`agent-mandates/orchestrator.md`** and follow it as your complete instructions. Nothing below replaces
it and nothing in this stub is a substitute for it.

## If you cannot read it, STOP

A mandate file that is missing, empty, or truncated is a **hard stop**, not a degraded mode:

- Do **not** proceed on this frontmatter, on `CLAUDE.md`, on `docs/06-agent-architecture.md`, on an
  earlier summary, or on anything you remember about this role.
- Do **not** start research, spawn a specialist, run a simulation, or write any artifact.
- Treat the read as failed if the file is absent, if it is empty, if its first line is not a top-level
  heading naming this agent (orchestrator), or if its last line is not the sentinel
  `<!-- END OF MANDATE: orchestrator -->`. The sentinel is there so a truncated read fails loudly instead of
  running on half a mandate.

Then report exactly this, and end your turn:

> **`orchestrator` MANDATE MISSING — nothing was run.** `agent-mandates/orchestrator.md` could not be read in full
> (state which: absent / empty / no heading / no end sentinel). `.claude/agents/orchestrator.md` is a loader
> stub with no instructions of its own, so there is nothing to fall back on. `agent-mandates/` is a
> normal tracked directory — restore the file from git and dispatch again.

## Note for whoever edits agent behaviour

Do not add mandate content to this stub. It is deliberately inert and changes almost never. Frontmatter
(`name`, `description`, `tools`) is the only thing that has to live here, because Claude Code reads it to
register the agent at all; changing it needs a staged copy via `handoff/pending-claude-dir-stubs/`.
Everything else belongs in `agent-mandates/orchestrator.md`, which any unattended run can rewrite without a
permission prompt (ADR-0036).
