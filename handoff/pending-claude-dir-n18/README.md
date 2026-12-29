# `pending-claude-dir-n18/` — files destined for `.claude/`, which no unattended run can write

**Written night 18, 2026-12-29.** Applying this is a **copy**, not a judgment call.

> ## ⚠⚠ APPLY **THIS** DIRECTORY ONLY, THEN DELETE **ALL FIVE**
>
> **`pending-claude-dir-n18/` SUPERSEDES `-n15/`, `-n16/`, `-n17/` AND `-models/`.**
>
> None of those was ever applied. This directory was built **on top of `-models/`** — which was itself
> built on top of `-n17/` — by copying all nine of its files first and then replacing **one**.
> **Applying more than one directory would copy an older file over a newer one.**
>
> ```
> cp handoff/pending-claude-dir-n18/v1-lead.md            .claude/agents/v1-lead.md
> cp handoff/pending-claude-dir-n18/v2-lead.md            .claude/agents/v2-lead.md
> cp handoff/pending-claude-dir-n18/v3-lead.md            .claude/agents/v3-lead.md
> cp handoff/pending-claude-dir-n18/v4-lead.md            .claude/agents/v4-lead.md
> cp handoff/pending-claude-dir-n18/mrna-vaccine-lead.md  .claude/agents/mrna-vaccine-lead.md
> cp handoff/pending-claude-dir-n18/orchestrator.md       .claude/agents/orchestrator.md
> cp handoff/pending-claude-dir-n18/skills/sarcoma-output-schema-SKILL.md        .claude/skills/sarcoma-output-schema/SKILL.md
> cp handoff/pending-claude-dir-n18/skills/sarcoma-vector-context-SKILL.md       .claude/skills/sarcoma-vector-context/SKILL.md
> cp handoff/pending-claude-dir-n18/skills/sarcoma-orchestrator-intake-SKILL.md  .claude/skills/sarcoma-orchestrator-intake/SKILL.md
> cp handoff/pending-claude-dir-n18/skills/sarcoma-chemo-interactions-SKILL.md   .claude/skills/sarcoma-chemo-interactions/SKILL.md
> rm -rf handoff/pending-claude-dir-n15 handoff/pending-claude-dir-n16 handoff/pending-claude-dir-n17 handoff/pending-claude-dir-models handoff/pending-claude-dir-n18
> ```

## Why these files are here at all

`bypassPermissions` **never covers writes inside `.claude/` itself**, and Orca has a deny verb but no
allow verb. Editing an agent or skill definition raises a prompt only a person can click, so at 1 AM
the write would stall the night. Definition work is therefore written here and applied later as a copy.
Root `CLAUDE.md` is outside `.claude/` and is unaffected.

## Every file, and what changed

| File | Destination | Change vs `-models/` |
|---|---|---|
| **`v4-lead.md`** | `.claude/agents/v4-lead.md` | ⚠⚠ **THE ONLY SUBSTANTIAL CHANGE. Rewritten — it had NEVER been audited and had not been exercised since night 1.** See below |
| `v1-lead.md` · `v2-lead.md` · `v3-lead.md` · `mrna-vaccine-lead.md` · `orchestrator.md` · `skills/*.md` (4) | as in `-models/`'s README | **carried forward UNCHANGED — `cp`'d verbatim, `diff -q` clean.** They still carry n16's two real fixes (the **Sayin 2014 → Le Gal 2015** misattribution on five lines across three files every agent loads, and **interaction class 9**, the exposure-LOWERING axis), n17's `mrna-vaccine-lead` and `v3-lead` rewrites, and `-models/`'s cost-discipline paragraphs and the `model: haiku` line on `sarcoma-output-schema` |

**Ten files. Nine are byte-identical to `-models/`'s and are included only so that applying one
directory is correct and applying several is not.**

## The `v4-lead.md` audit — what was wrong, in order of severity

Night 17 recorded that *"`v4-lead.md` has STILL never been audited"* and made auditing it night 18's
mandatory item. The audit was done in-session on night 18 and found **eleven** things. The first three
are defects, not omissions.

1. ⚠⚠ **It carried NO `SCOPE.md` BLOCK AT ALL** — on the vector whose central mechanism is a
   **treatment-window** claim. The ADR-0021 MRD-window material is one word away from a person-shaped
   instruction in every direction. The same defect was found in `mrna-vaccine-lead.md` on night 17 and
   the row retracted that night is the worked example of what it costs. A full five-boundary block is
   now first in the file, with that reason stated explicitly.
2. ⚠⚠ **A DEADLOCKING GATE.** The file opened with *"Run `python scripts/dispatch.py gate`. If it does
   not exit 0, stop."* On a staleness-driven single-lane night there is no same-night V3 or mRNA
   summary, so the gate **can never exit 0** and obeying it ends the lane with nothing written. The
   identical line was removed from `mrna-vaccine-lead.md` on night 17. **Replaced with a gate section
   that distinguishes a full cycle from a solo dispatch** rather than deleted, because in a full cycle
   the gate is real.
3. ⚠ **NO METHOD-DISCIPLINE BLOCK.** `v1-lead.md` carries ADR-0025/0026/0029/0030/0031/0032; `v4-lead.md`
   carried none of them, so dispatching it would re-import unsplit pooled-cohort claims. Added, plus
   **ADR-0027** (remote-range provenance) and **ADR-0033**, which no lead file carried.
4. **NO STANDING MANDATE and no required reading** — no `leads-register.md`, no `protocol-v5.md` §0/§2
   kill list, no `vector-comparison.md`. Added.
5. **NO PHENOTYPE LENS.** Added as an axis, **with the concrete reason "untouched" is not safe to assume
   in V4**: cyclophosphamide and ifosfamide are CYP-activated prodrugs and inflammation downregulates
   CYP3A4/CYP2B6, so lymphodepleting conditioning, steroid-containing toxicity management and
   anti-inflammatory conditioning all touch alkylator pharmacology.
6. ⚠ **ERA-A FRAMING ON V4's OWN LEADS.** The file predates Sims 43 and 44 entirely. Dispatching it as
   written would have re-imported the **`CD276` complete-separation** claim (**demoted**: Δ +0.3165,
   p = 0.11, not above the comparator maximum) and the **ligand-enrichment** claim (**not replicated
   against a different comparator**: 4 of 7 → 1 of 6, `PVR` reversing with complete separation
   downward). Both corrections are now in the file, **with the four-simultaneous-changes caveat that
   forbids writing "refuted in tissue."**
7. **The `NLRC5` → `HLA-B` dissociation** — the live V3→V4 bridge question — was absent. Added with the
   saturation caveat and the unreconciled tissue-vs-knockdown tension.
8. **K1 was absent.** Sixteen nights unresolved, and the file gave no instruction to say so.
9. **NO UNEXAMINED-vs-UNSUPPORTED section**, on the vector that has more genuinely unexamined ground
   than any other because the disease is too rare for dedicated trials.
10. ⚠ **The microbiome paragraph names *Routy 2018*, *Gopalakrishnan 2018* and *Davar 2021* with NO
    PMIDs**, in a project where V1 checked twelve Era-A PMIDs in its own scope and **eleven resolve to
    unrelated papers**. Now flagged as unverified until fetched live.
11. **"Write the summary" was a single terminal step.** Reversed to **write INCREMENTALLY**, the same
    change n17 made to `v3-lead.md`, for the same reason: a budgeted night can end at any point and
    reconciliation saved for the end is reconciliation lost. Also added: **do not spawn the full
    four-specialist wave on a short night, and record an unspawned specialist as UNEXAMINED rather than
    as a null.**

## What was deliberately left alone

- **`orchestrator.md` has still never been audited.** It was not touched tonight and the night-18 lane
  did not have the budget to do it properly. ⚠ **It should be night 19's or a daytime session's item**,
  and it is the last unaudited definition.
- `model: opus` frontmatter on `v4-lead` is **unchanged** — it is a reasoning lane.
- No scientific content anywhere else changed. The mandate, the catalog and the research are untouched.
