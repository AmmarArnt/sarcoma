# `pending-claude-dir-n20/` — three skill files, four strings, staged for the owner to copy

**Written 2026-12-30, night 20.** Writes under `.claude/` are impossible from an unattended run (ADR-0036),
and skill definitions are the one category that still needs a staged copy. **This is a copy, not a judgment
call:** each staged file is byte-identical to the live skill except for the strings below.

## Why

The V3 lane recorded on **night 17** (defect D5, register row `L-V3-CITATION-INFRA-STALE`) and again
tonight that two **retracted** values are still live in skill files **every agent in the project loads**:

| Retracted string | Correct | Authority |
|---|---|---|
| tazemetostat US indications "withdrawn **2026-03-09**" | approval withdrawn **effective 2026-06-22**, NDA 211723, all three indications | **91 FR 37120**, FR doc 2026-12367, `DATES:` line re-read verbatim 2026-12-30 05:29Z by the V3 lane; `L-TAZ-WITHDRAWAL-RECORD` |
| CIC break-apart FISH "**14–46%**" false-negative | **14–43%** | `CASE-BASELINE.md` §2, correction of 2026-12-19 |

Tonight's leads briefed every specialist with the corrections by hand, which is a mitigation, not a fix.
**The defect has survived three V3 passes because nothing staged it; the previous staging directory
(`pending-claude-dir-stubs/`) was applied with the stale date still inside two of its files.**

## What changes, exactly

| Staged file | Destination | Lines changed |
|---|---|---|
| `skills/sarcoma-vector-context-SKILL.md` | `.claude/skills/sarcoma-vector-context/SKILL.md` | 1 (row 3c, the tazemetostat date) |
| `skills/sarcoma-orchestrator-intake-SKILL.md` | `.claude/skills/sarcoma-orchestrator-intake/SKILL.md` | 1 (the FDA/EMA worked example) |
| `skills/sarcoma-contract-SKILL.md` | `.claude/skills/sarcoma-contract/SKILL.md` | 2 (the FISH range; the perishable-status example) |

Check with `diff .claude/skills/<name>/SKILL.md handoff/pending-claude-dir-n20/skills/<name>-SKILL.md`
before copying — each diff should show only those lines.

## The copy

```bash
cp handoff/pending-claude-dir-n20/skills/sarcoma-vector-context-SKILL.md       .claude/skills/sarcoma-vector-context/SKILL.md
cp handoff/pending-claude-dir-n20/skills/sarcoma-orchestrator-intake-SKILL.md  .claude/skills/sarcoma-orchestrator-intake/SKILL.md
cp handoff/pending-claude-dir-n20/skills/sarcoma-contract-SKILL.md             .claude/skills/sarcoma-contract/SKILL.md
```

After copying, this directory can be deleted. `handoff/pending-claude-dir-stubs/` is already fully applied
(all six stubs and all four skill files are byte-identical to their destinations as of 2026-12-30) and can
be deleted too; its two skill copies that carry the stale date are superseded by the files here.

**Not staged, deliberately:** the frontmatter `description` drift, and any wording change beyond the four
strings. One night's staging is not a licence to rewrite a skill.
