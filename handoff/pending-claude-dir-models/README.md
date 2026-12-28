# `pending-claude-dir-models/` — files destined for `.claude/`, which no unattended run can write

**Written 2026-12-28 (cost-reduction pass).** Applying this is a **copy**, not a judgment call.
**Nothing scientific changes here** — the mandate, the catalog and the research are untouched. The only
edits are (a) one paragraph per agent telling it which model to spawn mechanical helpers on, and (b) one
line of frontmatter on one skill.

> ## ⚠⚠ APPLY **THIS** DIRECTORY ONLY, THEN DELETE **ALL FOUR**
>
> **`pending-claude-dir-models/` SUPERSEDES `-n15/`, `-n16/` AND `-n17/`.**
>
> None of those was ever applied. This directory was built **on top of n17's files** — the four agent
> definitions and all four skills were copied from `-n17/` first, and the edits below were made on those
> copies. **Applying more than one directory would copy an older `v1-lead.md` over a newer one.**
>
> ```
> cp handoff/pending-claude-dir-models/v1-lead.md            .claude/agents/v1-lead.md
> cp handoff/pending-claude-dir-models/v2-lead.md            .claude/agents/v2-lead.md
> cp handoff/pending-claude-dir-models/v3-lead.md            .claude/agents/v3-lead.md
> cp handoff/pending-claude-dir-models/v4-lead.md            .claude/agents/v4-lead.md
> cp handoff/pending-claude-dir-models/mrna-vaccine-lead.md  .claude/agents/mrna-vaccine-lead.md
> cp handoff/pending-claude-dir-models/orchestrator.md       .claude/agents/orchestrator.md
> cp handoff/pending-claude-dir-models/skills/sarcoma-output-schema-SKILL.md        .claude/skills/sarcoma-output-schema/SKILL.md
> cp handoff/pending-claude-dir-models/skills/sarcoma-vector-context-SKILL.md       .claude/skills/sarcoma-vector-context/SKILL.md
> cp handoff/pending-claude-dir-models/skills/sarcoma-orchestrator-intake-SKILL.md  .claude/skills/sarcoma-orchestrator-intake/SKILL.md
> cp handoff/pending-claude-dir-models/skills/sarcoma-chemo-interactions-SKILL.md   .claude/skills/sarcoma-chemo-interactions/SKILL.md
> rm -rf handoff/pending-claude-dir-n15 handoff/pending-claude-dir-n16 handoff/pending-claude-dir-n17 handoff/pending-claude-dir-models
> ```

## Why these files are here at all

`bypassPermissions` **never covers writes inside `.claude/` itself**, and Orca has a deny verb but no
allow verb. Editing an agent or skill definition raises a prompt only a person can click, so the write
would stall. Definition work is therefore written here and applied later as a copy. Root `CLAUDE.md` is
outside `.claude/` and **was edited directly** in the same pull request.

## Every file, its destination, and what changed

| File | Destination | Change |
|---|---|---|
| `v1-lead.md` | `.claude/agents/v1-lead.md` | n17's file **+ one paragraph** ("Model selection when you spawn"). `model: opus` frontmatter **unchanged** |
| `v2-lead.md` | `.claude/agents/v2-lead.md` | same — n17's file + the same paragraph. `model: opus` **unchanged** |
| `v3-lead.md` | `.claude/agents/v3-lead.md` | same — n17's file + the same paragraph. `model: opus` **unchanged** |
| `v4-lead.md` | `.claude/agents/v4-lead.md` | the **current `.claude/` file** (n17 did not carry v4) + the same paragraph. `model: opus` **unchanged** |
| `mrna-vaccine-lead.md` | `.claude/agents/mrna-vaccine-lead.md` | n17's file + the same paragraph. `model: sonnet` **unchanged** — see "what was left alone" |
| `orchestrator.md` | `.claude/agents/orchestrator.md` | the **current `.claude/` file** (n17 did not carry it) + a paragraph that **pins the Metastatic Disease Specialist to `model: opus`** and sends only clerical helpers down. `model: fable` **unchanged** |
| `skills/sarcoma-output-schema-SKILL.md` | `.claude/skills/sarcoma-output-schema/SKILL.md` | n17's file **+ one frontmatter line: `model: haiku`**. Body byte-identical |
| `skills/sarcoma-vector-context-SKILL.md` | `.claude/skills/sarcoma-vector-context/SKILL.md` | **carried forward from n17, byte-identical** |
| `skills/sarcoma-orchestrator-intake-SKILL.md` | `.claude/skills/sarcoma-orchestrator-intake/SKILL.md` | **carried forward from n17, byte-identical** |
| `skills/sarcoma-chemo-interactions-SKILL.md` | `.claude/skills/sarcoma-chemo-interactions/SKILL.md` | **carried forward from n17, byte-identical** |

**Ten files. Three are byte-identical to n17's and are included only so that applying one directory is
correct and applying several is not.** n17's two real fixes (the Sayin 2014 / Le Gal 2015 misattribution,
and interaction class 9 in `sarcoma-chemo-interactions`) ride along intact.

## The classification this implements

`/usage` on 2026-12-28 flagged two subagent lines — `sarcoma-output-schema` (11% of the week) and
`general-purpose` (23% of the last 24 hours) — with "check which model these subagents use".

**REASONING — keeps its expensive model, no frontmatter change:**

- `v1-lead`, `v2-lead`, `v3-lead`, `v4-lead` — `opus`. Each weighs evidence tiers, resolves the
  protect-the-progenitor / don't-protect-the-tumour kind of tension, and decides what is driver-contingent.
- `orchestrator` — `fable`. Dedupe, ranking and conflict resolution across five summaries.
- `mrna-vaccine-lead` — **already `sonnet`**, left there (see below).
- Metastatic Disease Specialist (spawned by the orchestrator) — `opus`, **pinned explicitly** so a later
  cost pass does not take it by mistake. Genuinely borderline, so it stays expensive.

**MECHANICAL — moved down:**

- `sarcoma-output-schema` → **`haiku`**. It returns one role's output-file schema. Pure lookup and
  formatting, no judgment, and it is the line `/usage` actually named. `model` is supported skill
  frontmatter in Claude Code 2.1.358.
- Every helper a lead or the orchestrator spawns for context assembly, formatting, bookkeeping or link
  checking → **`sonnet`**, or `haiku` for pure formatting. This is the added paragraph, and it closes the
  `general-purpose` gap: the four vector leads and the mRNA lead already pass `model: sonnet` for their
  named specialists, so the Opus `general-purpose` spend is coming from **ad-hoc helpers spawned with no
  `model` argument at all**, which inherit the session model.

## What was deliberately left alone, and why

- **`mrna-vaccine-lead` was NOT raised to Opus.** The task sheet lists it among the reasoning leads that
  "keep `claude-opus-5`", but it is already on `sonnet` (set in n17). Raising it would be a **cost
  increase inside a cost-reduction change**. Left on `sonnet`; worth a decision if its briefs read thin.
- **`orchestrator` was NOT moved off `fable`.** Fable is the most expensive model here, but which model
  does the final synthesis is a research-quality decision (ADR-0023), not a clerical one.
- **`sarcoma-contract`, `sarcoma-pre-output-check`, `sarcoma-vector-context`,
  `sarcoma-orchestrator-intake`, `sarcoma-chemo-interactions`, `github-issue-runner` got no `model:`
  line.** These load rules, caveats and checklists **into the calling agent's context** — that is their
  whole purpose. If `model:` routes a skill through a subagent, putting one on a rules-loading skill would
  turn loaded rules into a returned summary and quietly weaken the contract every agent runs under. The
  saving is not worth that risk.

## Two things to check after applying

1. **`model: haiku` on `sarcoma-output-schema`.** If the skill stops returning the role's schema in full —
   a summary instead of the schema, or a missing section — **delete that one frontmatter line and keep
   everything else.** Nothing else in this directory depends on it.
2. **The global default subagent model is still unset.** `~/.claude/settings.json` carries `"model":
   "opus"` and `"effortLevel": "high"` and no default for subagents, so any agent spawned without an
   explicit `model` inherits Opus. Claude Code supports a configured default subagent model; it is set
   from the `/model` picker in an **interactive** session. This session could not set it — writing to
   `~/.claude/settings.json` is a write inside a `.claude/` directory, and the key name was not verified
   against documentation, so guessing it here would have been a silent no-op. **Setting it to Sonnet in an
   interactive session is the single highest-leverage remaining change**, and it would make the added
   paragraphs a belt-and-braces backstop rather than the only defence.

## One finding this pass did not act on

`sarcoma-output-schema/SKILL.md` is **20,595 characters (~4.2k tokens)** and contains the schema for
**all 23 roles**, but every caller needs exactly one. The same is true in kind of
`sarcoma-orchestrator-intake` (17,672) and `sarcoma-vector-context` (14,179). Moving the per-role sections
into `references/` files the skill points to would cut most of that load, and is probably a larger saving
than the model change on the same skill. It is a restructure rather than a model change, so it was left
for the owner to schedule.
