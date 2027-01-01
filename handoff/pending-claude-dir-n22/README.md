# Pending `.claude/` change — night 22 (2027-01-01)

**One file. One line. A citation conflation sitting inside the guardrail that exists to prevent citation
conflations.**

> ⚠ **Why this is staged rather than applied.** Writes inside `.claude/` are impossible unattended — no
> permission grant and no permission mode covers them (probed 2026-12-29, **ADR-0036**), and attempting one
> raises a prompt nobody is awake to click, which is how a night is lost. **A change to a skill definition
> therefore goes here, with a ready-to-paste `cp`.** Agent *behaviour* does not come here — that lives in
> `agent-mandates/` and is edited normally.

## What is wrong

`.claude/skills/sarcoma-pre-output-check/SKILL.md`, **Part A item 6**, currently reads:

> `· NAC accelerated metastasis in Sayin 2014 mouse melanoma model.`

**Two real papers have been conflated into one:**

| | Paper | PMID | Tumour | Endpoint |
|---|---|---|---|---|
| **The melanoma / metastasis result** | **Le Gal 2015** | **26446958** | **melanoma** | **metastasis** |
| **Sayin 2014** | a different paper | **24477002** | **LUNG cancer** | **progression** |

The line attaches Sayin's author-year to Le Gal's tumour and endpoint. **Both papers are real; the hybrid is
not.**

## Why it matters more than an ordinary citation defect

⚠⚠ **This is the file every agent runs immediately before writing its output, specifically to catch this
class of error** — and it has carried the error itself. The same conflation was found and corrected across
**five lines in three files** on an earlier night, and `findings-ranking.md` already records it against the
V2 antioxidant harm signal, **which is one of the harm signals this very item tells agents to flag.** So the
guardrail has been instructing agents in the defect it was written to prevent.

**Found by the night-22 V2 lane**, while re-verifying 281 carried identifiers (result: **zero identifier
defects** in V2's own files — the Era-A problem was vector-specific, not project-wide). ⭐ **Note what kind of
instrument found it: not an identifier grep.** Every identifier in the line resolves; the defect is that the
author-year and the tumour belong to different papers. **This is the defect class that cannot be automated.**

## The corrected line

```
· **NAC accelerated METASTASIS in a mouse MELANOMA model — Le Gal 2015, PMID 26446958.** ⚠⚠ **NOT Sayin 2014: that is PMID 24477002 and it is LUNG CANCER PROGRESSION, a different paper, a different tumour and a different endpoint.** Two real papers have been conflated into one across this repository; cite whichever one you actually mean and never the hybrid.
```

**Nothing else in the file is changed** — the staged copy is byte-identical to the live one apart from this
single line. Diff it before pasting if you want to confirm that.

## Destination paths, and the ready-to-paste `cp`

| Staged file | Destination |
|---|---|
| `handoff/pending-claude-dir-n22/skills/sarcoma-pre-output-check/SKILL.md` | `.claude/skills/sarcoma-pre-output-check/SKILL.md` |

```sh
cd /Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research

# Look before overwriting:
diff -u .claude/skills/sarcoma-pre-output-check/SKILL.md \
        handoff/pending-claude-dir-n22/skills/sarcoma-pre-output-check/SKILL.md

# Apply:
cp handoff/pending-claude-dir-n22/skills/sarcoma-pre-output-check/SKILL.md \
   .claude/skills/sarcoma-pre-output-check/SKILL.md
```

## After applying

Delete `handoff/pending-claude-dir-n22/` in the same commit, so a stale staged copy cannot drift from the
live skill and be pasted over a later correction.

⚠ **Two earlier pending directories are still present and may or may not have been applied —
`handoff/pending-claude-dir-n20/` and `handoff/pending-claude-dir-stubs/`. Night 22 did not check, apply or
delete either, and makes no claim about their state.**
