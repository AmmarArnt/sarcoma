# `pending-claude-dir-stubs/` — the LAST manual copy into `.claude/agents/`

**Written 2026-12-29.** Applying this is a **copy**, not a judgment call. Nothing scientific changes:
every word of mandate content in this change already existed in the pending directories this replaces,
and it has been moved to `agent-mandates/`, byte-for-byte.

> ## ⚠ Do this ONCE, after this change is on `main` — then agent definitions never need you again
>
> The six files under `agents/` are **loader stubs**. Each one carries frontmatter plus an instruction to
> read `agent-mandates/<name>.md` and follow it as its full instructions. After they are installed, **an
> unattended night can edit any agent's behaviour by editing a normal repo file**, with no permission
> prompt and nothing staged for you. The only thing that still needs a copy is a change to the
> frontmatter itself (`name`, `description`, `tools`) — see `agent-mandates/README.md`.
>
> **Order matters: `agent-mandates/` must exist before the stubs are installed.** Merge this change
> first, then run the copy from the repo root. A stub without its mandate stops the agent and reports
> the mandate missing — it does not run on frontmatter alone — so the failure would be loud, not silent,
> but it would still cost you a night.

## 1. The stubs — the one-time step

```bash
cp handoff/pending-claude-dir-stubs/agents/v1-lead.md            .claude/agents/v1-lead.md
cp handoff/pending-claude-dir-stubs/agents/v2-lead.md            .claude/agents/v2-lead.md
cp handoff/pending-claude-dir-stubs/agents/v3-lead.md            .claude/agents/v3-lead.md
cp handoff/pending-claude-dir-stubs/agents/v4-lead.md            .claude/agents/v4-lead.md
cp handoff/pending-claude-dir-stubs/agents/mrna-vaccine-lead.md  .claude/agents/mrna-vaccine-lead.md
cp handoff/pending-claude-dir-stubs/agents/orchestrator.md       .claude/agents/orchestrator.md
```

What each stub changes versus the file it overwrites:

| Stub | Destination | What happens |
|---|---|---|
| `agents/v1-lead.md` | `.claude/agents/v1-lead.md` | Body replaced by the loader. Mandate body now lives in `agent-mandates/v1-lead.md`, carrying the **whole backlog** (n15 → n16 → n17 → `-models/` → n18) |
| `agents/v2-lead.md` | `.claude/agents/v2-lead.md` | same — `agent-mandates/v2-lead.md` |
| `agents/v3-lead.md` | `.claude/agents/v3-lead.md` | same — `agent-mandates/v3-lead.md` |
| `agents/v4-lead.md` | `.claude/agents/v4-lead.md` | same — `agent-mandates/v4-lead.md` (the night-18 rewrite, never applied) |
| `agents/mrna-vaccine-lead.md` | `.claude/agents/mrna-vaccine-lead.md` | same — `agent-mandates/mrna-vaccine-lead.md` |
| `agents/orchestrator.md` | `.claude/agents/orchestrator.md` | same — `agent-mandates/orchestrator.md` |

**Frontmatter in the stubs:** `name`, `description` and `effort: high` are carried verbatim from the
night-18 files. **`model:` is deliberately absent** — the night passes the model explicitly at spawn.
`agent-mandates/README.md` records which model each agent was pinned to, so nothing is lost; without an
explicit `model` argument a spawned agent otherwise inherits the session model.

## 2. The skill files — the pre-existing backlog, carried forward unchanged

These four are **not** part of the new scheme. They are the same unapplied skill updates that sat in
`-n16/`, `-n17/`, `-models/` and `-n18/`, copied here verbatim so that deleting those directories does not
lose them. `.claude/skills/` still needs a human copy for every edit; giving skills the same loader
treatment is named as follow-up work in ADR-0036.

```bash
cp handoff/pending-claude-dir-stubs/skills/sarcoma-output-schema-SKILL.md        .claude/skills/sarcoma-output-schema/SKILL.md
cp handoff/pending-claude-dir-stubs/skills/sarcoma-vector-context-SKILL.md       .claude/skills/sarcoma-vector-context/SKILL.md
cp handoff/pending-claude-dir-stubs/skills/sarcoma-orchestrator-intake-SKILL.md  .claude/skills/sarcoma-orchestrator-intake/SKILL.md
cp handoff/pending-claude-dir-stubs/skills/sarcoma-chemo-interactions-SKILL.md   .claude/skills/sarcoma-chemo-interactions/SKILL.md
```

They carry n16's two real fixes (the **Sayin 2014 → Le Gal 2015** misattribution on five lines across
three files every agent loads, and **interaction class 9**, the exposure-lowering axis) and
`-models/`'s `model: haiku` line on `sarcoma-output-schema`. The `-models/` README's caution still
applies: if `sarcoma-output-schema` starts returning a summary instead of the role's full schema, delete
that one frontmatter line and keep everything else.

## 3. Then delete this directory

```bash
rm -rf handoff/pending-claude-dir-stubs
```

The stubs are also tracked in git, so they can be recovered if a frontmatter change is ever needed again;
re-staging one is a new directory, not a resurrection of this one.

## What this replaces

`-n15/`, `-n16/`, `-n17/`, `-models/` and `-n18/` are **deleted in this change**. None of them was ever
applied. Their agent content is in `agent-mandates/` (newest intended version winning, which was n18's
for all six files — the chain was strictly cumulative and was verified file-by-file, not assumed); their
skill content is in `skills/` here. There is nothing left to apply from any of them.
