# Pending `.claude/` changes from night 15 (2026-12-27) — ⚠ **SUPERSEDED. DO NOT APPLY THIS DIRECTORY.**

> ## ⚠⚠ STOP — apply `handoff/pending-claude-dir-n16/` instead, and delete BOTH directories
>
> **Added 2026-12-27 (night 16).** This directory was **never applied** — the owner had not copied it
> when night 16 started. So night 16 read these files, treated them as the authoritative definitions
> in-session, and **wrote its own replacements on top of them**. `handoff/pending-claude-dir-n16/`
> therefore contains **these files plus night 16's corrections**, plus a `v2-lead.md` that has never
> existed before.
>
> **Applying both directories would copy this older `v1-lead.md` over the newer one.** Apply
> `pending-claude-dir-n16/` only, then delete both. Everything below is kept as the record of what
> night 15 intended and is still accurate about *why* the deferral exists.


**These are COMPLETE REPLACEMENT FILES, not diffs.** Applying them is a copy. Nothing has to be
re-derived, and the corrections they carry were verified live against primary sources on 2026-12-27.

## Why they are here instead of in place

Claude Code does not let `bypassPermissions` cover writes inside `.claude/`, so every edit to a file
under that directory raises a permission prompt that only a person can click. Night 15 ran
unattended at 01:00 with no one awake to click it, and retrying would have ended the night. **The
decision was taken at coordinator level during the run: write the full intended content here, commit
it, and defer only the copy.** The writing is the expensive part and it is done; the copy is the
cheap part and it is deferred.

**This is the first thing night 16 or a daytime session should do.**

## How to apply

```bash
cd <repo root>
cp handoff/pending-claude-dir-n15/v1-lead.md .claude/agents/v1-lead.md
cp handoff/pending-claude-dir-n15/v3-lead.md .claude/agents/v3-lead.md
```

Then delete this directory in the same commit, so it cannot be applied twice.

Each file was copied from the version on `origin/main` at `9ccd439` (which already carries the PR #58
audit edits) and then edited, so **it is that version plus the night-15 corrections and nothing else**.
Diff against `main` before copying if you want to see exactly what changed.

| File here | Destination | What changed, and why |
|---|---|---|
| `v1-lead.md` | `.claude/agents/v1-lead.md` | **Three changes.** (1) **`CDK4` "driver-robust" is withdrawn** — restated as **unmeasured on the CIC branch**, because none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix at all (`n = 0`), so every CRISPR number in this vector is an Ewing-proxy P1 number; the expression-side branch differences (`CCND2`/`CCNE1` above the Ewing maximum, `CDK6` at the assay floor, `RB1` lower) are given, and the gap is recorded as a **block, not a zero** with the unsearched sources named. The **throttle** leg keeps its driver-robust finding; only the **cell-cycle** leg loses it. (2) **ADR-0031 added** to the method-discipline block. (3) The `GPX4` "reservoir-disjoint" framing in the ADR-0021 layer is flagged as now carrying a `[VERIFY]` tag, with the instruction not to restate it unqualified. |
| `v3-lead.md` | `.claude/agents/v3-lead.md` | **Four changes.** (1) **The tazemetostat date is corrected** from `2026-03-09` to the **Federal Register effective date of 2026-06-22** (doc 2026-12367, 91 FR 37120), with a four-event table separating the 2026-03-06 company notification to FDA, the 2026-03-09 Ipsen market-withdrawal *announcement*, the 2026-04-30 withdrawal request and the 2026-06-22 effective date; **"worldwide" is dropped** (HUTCHMED and Eisai acted separately). The **openFDA-lags-the-Federal-Register method note is kept**, because an openFDA-only check misses this withdrawal entirely. (2) **The EU record is added** from the EU Community Register, read live: no EU marketing authorisation has ever existed, and of three orphan designations — none for any sarcoma — two were removed 2026-04-10 and `EU/3/18/2005` is still active. The EMA's own surfaces are recorded as a **named block**, not an absence. (3) **PMID 42599162's class-level EZH2 argument** is carried as `Mechanistic` and unresolved. (4) **Two misattributed citations** are recorded as retracted (PMC10814785 has zero mentions of BRD4/EZH2/CDK4; dCBP-1 was misattributed to PMC8511258). Plus **ADR-0031**. |

## What is deliberately NOT here

- **`orchestrator.md`** — no change is pending for it. Night 15 found nothing in it that needed
  correcting.
- **Any new agent file.** Nothing was added or removed; the five vector leads and the orchestrator
  are unchanged as a set.
- **The two lead summaries from tonight's reconciliation passes.** Those are
  `simulation-output/v1-rate-limiting/v1-summary-v6.md` and
  `simulation-output/v3-hot-patching/v3-summary-v6.md` — they are **outside** `.claude/`, were written
  in place tonight, and need nothing from this directory. (An early reading of the constraint treated
  them as `.claude/` files; they are not.)

*Night 15, 2026-12-27. Research simulation only — not medical advice.*
