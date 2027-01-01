# `agent-mandates/` — the live agent instruction sets

**This is where every future edit to what an agent does goes.** One file per agent, holding the whole
mandate: scope block, required reading, method discipline, the case, specialists, reconciliation, output
schema, kill criteria.

## The scheme, in four lines

- **`.claude/agents/<name>.md` is a loader stub.** It carries only the frontmatter Claude Code needs to
  register the agent (`name`, `description`, `tools` if any) plus an instruction to read the mandate. It
  changes almost never.
- **`agent-mandates/<name>.md` is the live document.** It is an ordinary tracked repo file, so an
  unattended 1 AM run can rewrite it with no permission prompt. **Edit here.**
- **The stub fails loudly.** If the mandate is absent, empty, or truncated (it must open with its
  `# <name> — agent mandate` heading and end with `<!-- END OF MANDATE: <name> -->`), the agent is
  instructed to stop and report, never to run on frontmatter alone.
- **Why the split exists:** no settings grant and no permission mode lets an agent write inside
  `.claude/`. Rationale and probe evidence: **ADR-0036**.

## What still needs a human, and what no longer does

| Change | Who applies it |
|---|---|
| Anything in the mandate — mechanism, corrections, method discipline, specialists, output, kill criteria | **A night, directly in `agent-mandates/`.** No prompt, no staging, no owner step |
| Frontmatter: `name`, `description`, `tools` | **Still a staged copy.** It must live in the file Claude Code reads to register the agent at all, so it goes to a staging directory for the owner to `cp`. ⚠ **`handoff/pending-claude-dir-stubs/` — named here and in the six `.claude/agents/*.md` stubs themselves — was DELETED on 2027-01-02**, its stubs having been installed and verified byte-identical. **Create a new directory for the next agent frontmatter change, or add an `agents/` tree to `handoff/pending-claude-dir-stubs-skills/`**; do not resurrect `-stubs/` |
| A **new** agent | Both: write `agent-mandates/<new>.md` directly, stage the stub |

A `description:` that has drifted from the mandate is a frontmatter change and needs the staged copy. It
is cosmetic for behaviour — `description` only steers when the agent is picked — so it can wait and be
batched; the mandate edit itself must not wait for it.

## The agents, and the model each was pinned to

The stubs deliberately carry **no `model:` line** — the night passes `model` explicitly at spawn
(ADR-0023, ADR-0036). These are the values the definitions carried before the split; pass them unless a
later ADR changes them. `effort: high` is kept in the stub frontmatter for all six.

| Agent | Mandate | Model to pass at spawn |
|---|---|---|
| `v1-lead` | `agent-mandates/v1-lead.md` | `opus` |
| `v2-lead` | `agent-mandates/v2-lead.md` | `opus` |
| `v3-lead` | `agent-mandates/v3-lead.md` | `opus` |
| `v4-lead` | `agent-mandates/v4-lead.md` | `opus` |
| `mrna-vaccine-lead` | `agent-mandates/mrna-vaccine-lead.md` | `sonnet` |
| `orchestrator` | `agent-mandates/orchestrator.md` | `fable` |

Mechanical helpers (schema, formatting, intake, bookkeeping, link checking) stay on `sonnet`, or `haiku`
for pure formatting — the mandates say so individually.

## Scope

`SCOPE.md` binds these files exactly as it binds every other output: the unit of analysis is a disease
phenotype, never a person, and nothing person-directed belongs in a mandate. Editing a mandate does not
waive a boundary, and a mandate cannot grant what `SCOPE.md` withholds.

## The sibling directory

`skill-mandates/` is the same scheme applied to `.claude/skills/*/SKILL.md` (**ADR-0041**), closing the
follow-up ADR-0036 "Consequences" named. The pattern is deliberately identical — loader stub with
frontmatter only, mandate file holding the content, hard stop if the mandate cannot be read — so if you
know one directory you know the other. Skill content is edited in `skill-mandates/<name>.md`; see
`skill-mandates/README.md`.
