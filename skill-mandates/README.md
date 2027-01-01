# `skill-mandates/` — the live skill content

**This is where every future edit to what a skill says goes.** One file per skill, holding the whole
content: rules, tables, checklists, worked examples, schemas.

This directory is the skills half of the split ADR-0036 introduced for agents; the decision to extend it
here is **ADR-0041**. `agent-mandates/` is the sibling directory and the pattern is deliberately
identical — if you know one, you know the other.

## The scheme, in four lines

- **`.claude/skills/<name>/SKILL.md` is a loader stub.** It carries only the frontmatter Claude Code
  needs to register the skill (`name`, `description`, and `model` where one was pinned) plus an
  instruction to read the mandate. It changes almost never.
- **`skill-mandates/<name>.md` is the live document.** It is an ordinary tracked repo file, so an
  unattended 1 AM run can rewrite it with no permission prompt. **Edit here.**
- **The stub fails loudly.** If the mandate is absent, empty, or truncated (it must open with its
  `# <name> — skill mandate` heading and end with `<!-- END OF MANDATE: <name> -->`), the invoking agent
  is instructed to stop and report, never to run on frontmatter alone. A skill's frontmatter is a
  registration record, not a guardrail: a skill that ran on it would be a guardrail silently switched off.
- **Why the split exists:** no settings grant and no permission mode lets an agent write inside
  `.claude/`. Rationale and probe evidence: **ADR-0036**; the extension to skills: **ADR-0041**.

## What still needs a human, and what no longer does

| Change | Who applies it |
|---|---|
| Anything in a skill's content — rules, corrections, tables, checklists, schemas, worked examples | **A night, directly in `skill-mandates/`.** No prompt, no staging, no owner step |
| Frontmatter: `name`, `description`, `model` | **Still a staged copy.** It must live in the file Claude Code reads to register the skill at all, so it goes to `handoff/pending-claude-dir-stubs-skills/` for the owner to `cp` |
| A **new** skill | Both: write `skill-mandates/<new>.md` directly, stage the stub |

A `description:` that has drifted from the mandate is a frontmatter change and needs the staged copy. It
is cosmetic for behaviour — `description` only steers when the skill is picked — so it can wait and be
batched; the mandate edit itself must not wait for it.

## The skills

| Skill | Mandate | Purpose | Who invokes it |
|---|---|---|---|
| `/sarcoma-contract` | `skill-mandates/sarcoma-contract.md` | Evidence tier vocabulary · three scoring axes (tier/confidence/feasibility) · citation + live-verification rules · avoid/include lists · hard refusals | Every agent (start of task) |
| `/sarcoma-vector-context [v1\|v2\|v3\|v4]` | `skill-mandates/sarcoma-vector-context.md` | Returns one vector's compound list, mechanism targets, food sources, and caveats | Vector lead + that vector's sub-agents |
| `/sarcoma-pre-output-check` | `skill-mandates/sarcoma-pre-output-check.md` | 9 failure-mode checklist + 9 mandatory-include items + red-team self-challenge | Every agent (before writing output) |
| `/sarcoma-chemo-interactions` | `skill-mandates/sarcoma-chemo-interactions.md` | Scaffolding for screening candidates against VDC/IE chemo (does not pre-encode interactions) | Any agent recommending a dietary or supplement compound |
| `/sarcoma-output-schema [role]` | `skill-mandates/sarcoma-output-schema.md` | Returns the exact output schema for one role (orchestrator, v1-lead, food-specialist, …) | Every agent |
| `/sarcoma-orchestrator-intake` | `skill-mandates/sarcoma-orchestrator-intake.md` | Intake algorithm · deduplication rule · ranking order · conflict resolution | Orchestrator only |
| `/github-issue-runner` | `skill-mandates/github-issue-runner.md` | Workflow: process the single oldest unclaimed GitHub issue end-to-end (label `running` → work in an isolated worktree → PR → reply → label `responded`), one per run | Maintainer, manually (see ADR-0002) |

`sarcoma-output-schema` is the one skill with a pinned `model: haiku` in its frontmatter — it is pure
formatting. The others carry no `model` line.

## Why these exist (the token math)

The simulation runs ~15 agents (1 orchestrator + 4 leads + 10 sub-agents). Each sub-agent would otherwise
load `00-README.md` (144 lines) and a vector slice of `05-attack-vectors.md` (often the whole 331-line
file) but only needs ~70–90 lines of it. The shared behavioral rules live in `06-agent-architecture.md`
(764 lines), most of which is sub-agent prompt definitions the sub-agents themselves don't need to see.

These skills surgically inject only the slice each agent needs:

- `/sarcoma-contract` replaces the ~200 lines of duplicated rule content every agent would re-load.
- `/sarcoma-vector-context` replaces a full 05 load (~250 unnecessary lines per sub-agent × 10 sub-agents).
- `/sarcoma-orchestrator-intake` replaces the orchestrator's full 06 load with the ~80 lines it actually uses.
- `/sarcoma-pre-output-check` and `/sarcoma-chemo-interactions` are quality skills — they catch fabrication
  and contraindication misses before the orchestrator has to.
- `/sarcoma-output-schema` lets each agent receive just its own schema instead of parsing all of 06.

**The split adds one file read per skill invocation.** That is the cost of the scheme, and it is accepted
deliberately: a stale guardrail is more expensive than a second read (ADR-0041).

## How agents should chain them

Typical sub-agent flow:

1. `/sarcoma-contract` (load rules)
2. `/sarcoma-vector-context v{N}` (load relevant compound context)
3. `/sarcoma-output-schema {role}` (load output schema)
4. Do the work.
5. For any dietary/supplement recommendation: `/sarcoma-chemo-interactions`.
6. `/sarcoma-pre-output-check` (self-audit).
7. Write output file.

Typical orchestrator flow:

1. `/sarcoma-contract`
2. `/sarcoma-vector-context` (no arg → cross-vector table)
3. `/sarcoma-orchestrator-intake`
4. `/sarcoma-output-schema orchestrator`
5. Synthesize.
6. `/sarcoma-pre-output-check`.
7. Write `simulation-output/protocol-vN.md`.

## Dispatcher

Before launching any agent, run `python scripts/dispatch.py check` to verify the venv, output tree, and
OpenMed grounding are ready. Then `python scripts/dispatch.py plan` prints the strict wave plan (Wave 1:
mRNA team + V1 + V3; Wave 2: V2 + V4 after the wave-1 gate clears; Orchestrator last). Use
`dispatch.py gate` / `dispatch.py ready` to verify the gate states between waves.

## Maintenance note

**Two different ownership models — keep them straight (ADR-0004):**

- **Large content slices** (`docs/05-attack-vectors.md`; the per-role prompts/schemas in
  `docs/06-agent-architecture.md`) → **doc is source-of-truth, skill is a redundant cache** for token
  efficiency. If the doc changes, mirror into `skill-mandates/sarcoma-vector-context.md` /
  `skill-mandates/sarcoma-output-schema.md`.
- **The behavioral contract** (evidence-tier vocabulary, the three scoring axes, citation +
  live-verification rules, failure modes, mandatory-include items, hard refusals) → **the skill is
  canonical** (`skill-mandates/sarcoma-contract.md`, `skill-mandates/sarcoma-pre-output-check.md`). This
  is the surface every agent loads to *produce output*, so it must be authoritative and
  contradiction-free. `docs/00-README.md` and `docs/06`'s constraint/failure-mode lists carry the
  **rationale + a one-line pointer**, not a copy — author contract changes in the mandate and do **not**
  restate them in the docs (single-sourcing avoids drift and keeps loaded context lean).

If new agent roles are added, add a TEAMS entry in `scripts/openmed_ner.py`, a mapping in
`docs/07-openmed-models.md`, a role schema in `skill-mandates/sarcoma-output-schema.md`, and (if relevant
to the orchestrator) a step in `skill-mandates/sarcoma-orchestrator-intake.md`.

## Scope

`SCOPE.md` binds these files exactly as it binds every other output: the unit of analysis is a disease
phenotype, never a person, and nothing person-directed belongs in a skill. Editing a mandate does not
waive a boundary, and a mandate cannot grant what `SCOPE.md` withholds.
