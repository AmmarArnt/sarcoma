# `pending-claude-dir-n17/` — files destined for `.claude/`, which an unattended run cannot write

**Written night 17, 2026-12-28.** Applying this is a **copy**, not a judgment call.

> ## ⚠⚠ APPLY **THIS** DIRECTORY ONLY, THEN DELETE **ALL THREE**
>
> **`pending-claude-dir-n17/` SUPERSEDES BOTH `-n15/` AND `-n16/`.**
>
> Neither of those was ever applied. Night 17 read them, treated their files as the authoritative
> definitions in-session, and wrote its replacements **on top of n16's**. **Applying more than one
> directory would copy an older `v1-lead.md` over a newer one** — which is exactly the trap the n16 README
> warned about for n15, now one generation deeper.
>
> ```
> cp handoff/pending-claude-dir-n17/v1-lead.md            .claude/agents/v1-lead.md
> cp handoff/pending-claude-dir-n17/v2-lead.md            .claude/agents/v2-lead.md
> cp handoff/pending-claude-dir-n17/v3-lead.md            .claude/agents/v3-lead.md
> cp handoff/pending-claude-dir-n17/mrna-vaccine-lead.md  .claude/agents/mrna-vaccine-lead.md
> cp handoff/pending-claude-dir-n17/skills/sarcoma-vector-context-SKILL.md       .claude/skills/sarcoma-vector-context/SKILL.md
> cp handoff/pending-claude-dir-n17/skills/sarcoma-orchestrator-intake-SKILL.md  .claude/skills/sarcoma-orchestrator-intake/SKILL.md
> cp handoff/pending-claude-dir-n17/skills/sarcoma-output-schema-SKILL.md        .claude/skills/sarcoma-output-schema/SKILL.md
> cp handoff/pending-claude-dir-n17/skills/sarcoma-chemo-interactions-SKILL.md   .claude/skills/sarcoma-chemo-interactions/SKILL.md
> rm -rf handoff/pending-claude-dir-n15 handoff/pending-claude-dir-n16 handoff/pending-claude-dir-n17
> ```

## Why these files are here at all

`bypassPermissions` **never covers writes inside `.claude/` itself**. Editing an agent or skill definition
raises a prompt only a person can click, and at 1 AM nobody is there — so the write would stall the night.
Agent-definition work is therefore done **last**, written here, and applied later as a copy. **Root
`CLAUDE.md` is outside `.claude/` and was edited normally tonight** (ADR-0033 wired into golden rule 9).

## What is in here

| File | Destination | Status tonight |
|---|---|---|
| **`mrna-vaccine-lead.md`** | `.claude/agents/mrna-vaccine-lead.md` | ⚠⚠ **THE SUBSTANTIAL ONE. This file had NEVER been audited and the team had NEVER been exercised — four runs undispatched.** Rewritten. See below |
| **`v3-lead.md`** | `.claude/agents/v3-lead.md` | **the n16 file plus five additions**, patched surgically — see below. V3 was a lane tonight |
| `v1-lead.md` | `.claude/agents/v1-lead.md` | **carried forward from n16 UNCHANGED** — `cp`'d verbatim, `diff` clean. V1 was not a lane tonight; it is here only so **one** directory is applied instead of three |
| `v2-lead.md` | `.claude/agents/v2-lead.md` | **carried forward from n16 UNCHANGED** — same reason |
| `skills/*.md` (4 files) | the matching `.claude/skills/*/SKILL.md` | **carried forward from n16 UNCHANGED.** These still carry n16's two real fixes: the **Sayin 2014 misattribution** on five lines across three files every agent loads (Sayin 2014 = **PMID 24477002, LUNG CANCER PROGRESSION**; the melanoma-metastasis paper is **Le Gal 2015, PMID 26446958** — two real papers conflated into one, on a harm signal `v2-lead` is *required* to address), and **interaction class 9** in `sarcoma-chemo-interactions` (the exposure-**LOWERING** axis the checklist had no slot for: intestinal OATP1A2/OATP2B1 uptake inhibition, anchor **PMID 43009441**, plus direct chemical reactivity and the oral-etoposide counter-example **PMID 39713774**) |

**Eight files. Four of them are byte-identical to n16's and are included only so that applying one
directory is correct and applying several is not.**

## `mrna-vaccine-lead.md` — what changed, and why it needed a rewrite rather than a patch

The old file was 45 lines and **carried none of the framework that every other lead carries.** It is the
only agent definition in the project that had never been through an audit, and the team it defines had
**never produced an Era-B output**, so nothing had ever exercised it. The additions:

1. **A `SCOPE.md`-first block** — the old file had **none at all**, and this team's subject matter is the
   **single highest-risk one in the project** for crossing the boundary, because the index phenotype is a
   real person who received real vaccinations. Every question here has a person-shaped version one word
   away. The block names all five boundaries and adds the specific prohibition: **no sentence about
   whether any individual's vaccination affected their tumour, in either direction.**
2. **The worked example of that failure, named in the file** — `findings-ranking.md` §D carried
   *"mRNA COVID-19 vaccination is a null finding for **this patient's current biology**"* for months,
   warned twice and **retracted in place on night 17**. A definition that had carried the boundary would
   not have produced it.
3. **The standing mandate** (items 3 and 4): bolder in silico, kill criteria stated **before** looking,
   calibrated confidence per claim, multi-night corroboration, and **propose register rows — do not write
   the registers.**
4. **Required reading**: `leads-register.md`, `findings-ranking.md`, `protocol-v5.md`, and
   **`vector-comparison.md` §5 and §6.2**, which *is* the brief this team is answering.
5. **An explicit UNEXAMINED-vs-NULL section.** *"No documented relevant effect"* stays a valid and
   complete output — **but only once an examination has happened**, and **an *a priori* expectation may
   never be recorded as one.**
6. **The method-discipline block** — ADR-0025/0026/0029/0030/0031/0032/**0033** — which the file lacked
   entirely.
7. **The Era-A citation warning**: 41 defects across three audits, the classes, the fact that a
   grep-based audit is blind to most of them, and that **this team's own Era-A artifact
   (`mrna-vaccine-summary-v2.md`) has never been audited** and must be before anything is reused from it.
8. **The phenotype lens** with the BLUNT/PROTECT/UNTOUCHED requirement — **and the concrete reason the
   expected "untouched" is not safe to assume here: inflammation-driven CYP3A4/CYP2B6 downregulation is a
   documented phenomenon, and cyclophosphamide and ifosfamide are BOTH CYP-activated oxazaphosphorine
   prodrugs.** Plus n16's interaction class 9, carried in text in case the skill file is not applied first.
9. **The goal, and where to spend effort against it.** The completed goal is *an immunotherapy for this
   subtype*, which means this team's highest-value area is **not** pharmacovigilance but **LNP
   immunogenicity and pre-existing platform immunity as a feasibility constraint on a future mRNA
   neoantigen vaccine** — V4's `CLIN-10` dependency `C-1`. Two concrete, answerable questions are named
   (a verified CIC TMB figure; anti-PEG/anti-LNP constraint on later LNP dosing).
10. **The deadlocking gate removed.** The old line 45 read *"Wave 2 is blocked until this file exists"* —
    which, followed literally, made `scripts/dispatch.py gate` exit 2 and **V2 unrunnable for three runs**.
    The replacement states plainly that **nothing waits on this team and it waits on nothing**, and tells
    it not to pad the output to unblock anything.
11. **Mandatory incremental writing**, and **never overwrite `mrna-vaccine-summary-v2.md`.**
12. **Era-B case framing** — the old file's case paragraph was right in outline but had no `§5a`
    no-P0-anchor note, which matters unusually much here: **platform immunology and LNP pharmacology are
    fusion-agnostic by construction and therefore keep FULL weight**, which is favourable to this team and
    nothing in the file said so.
13. **`sarcoma-pre-output-check`**, specialist briefing requirements, the "every PMID from NCBI this
    session" rule, and a **`BREAKTHROUGH CANDIDATES:`** closing line with `none` named as the expected and
    respectable answer.

⚠ **One thing a replacement file cannot settle, and it is still the owner's.** Whether
`mrna-vaccine-research` should be **dispatched on a rotation, retired, or folded into V2/V4** is a
**dispatch decision.** Night 16 raised it; night 17 dispatched the team once, which answers the immediate
coverage gap and **not** the structural question. `scripts/dispatch.py` still gates Wave 2 on this team's
output in a full-cycle run, and the waiver written into `v2-lead.md` is a workaround, not a fix.

## `v3-lead.md` — the five additions, patched surgically

Made with `cp` from `pending-claude-dir-n16/v3-lead.md` and then patched; **a diff against that file shows
two inserted bullets, one rewritten paragraph and one inserted block, and nothing else. Nothing was
retyped.**

1. **ADR-0032** (label provider; the permitted `TE441T` sentence; **never run the fusion criterion in
   reverse**) and **ADR-0033** (independent units — *and the fact that it binds V3 through its own best
   row*, because `A673`, which `L-V34-HLAB`'s first night rests on, sits under a `PatientID` carrying
   **five** rows, four of them engineered derivatives).
2. **The Output section is REVERSED.** It said *"write **once, after reconciliation**"*; it now says
   **write incrementally, section by section**, with the operational reason stated: a run can stop at any
   moment on a spending signal and **a wrap-up at the budget ceiling erases the reconciliation.**
3. **The phenotype lens** with the BLUNT/PROTECT/UNTOUCHED requirement, V3's standing *leave-untouched +
   one PROTECT exception* call, and **both** reasons not to bank the SLFN11 exception.
4. **`CONFLICT-1` and `CONFLICT-2` as a named section V3 owes an answer to** — including the observation
   nobody had written down, that EZH2i moves **three** NK-relevant ligand classes at once in different
   directions, so *"raises class I, therefore antagonises NK"* is too simple in **both** directions.
5. **Sim 44** — `IB120`, the knockdown arm, the 1–1 contest with Sim 34's `K-34-C1`, the
   transactivator/heavy-chain dissociation, **and the unexcluded saturation explanation.**

Plus the **UNEXAMINED-vs-UNSUPPORTED** distinction and the **41-defect citation warning**, neither of which
the n16 file carried.

## ⚠ Still NOT audited, named rather than hidden

**`v4-lead.md` has never been audited** against ADR-0029/0031/0032/0033, and it is **not** in this
directory. V4 was a lane on night 15 and produced ten citation defects and `CONFLICT-1` without any
definition change being proposed; it is the stalest unaudited definition in the project. **Night 18 must
include V4** (staleness: last pass night 15), so **night 18 should audit it in-session and ship a
`pending-claude-dir-n18/v4-lead.md`.** `orchestrator.md` has also never been audited, though it carries
the standing mandate verbatim and is the least likely to mislead.
