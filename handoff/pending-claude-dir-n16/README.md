# Pending `.claude/` changes from night 16 (2026-12-27) — APPLY THESE, AND **NOT** `pending-claude-dir-n15/`

> ## ⚠⚠ THIS DIRECTORY **SUPERSEDES** `handoff/pending-claude-dir-n15/`
>
> **Apply this one and delete BOTH.** `pending-claude-dir-n15/` was never applied — the owner had not
> copied it when night 16 started — so night 16 **started from the n15 files, not from the stale ones on
> disk**, and the copies here are *those* files plus night 16's corrections. **Applying both would apply
> n15's `v1-lead.md` twice and the second copy would be the older one.** One directory, three files, then
> delete both directories.

**These are COMPLETE REPLACEMENT FILES, not diffs.** Applying them is a copy. Nothing has to be
re-derived, and every correction they carry was verified live against a primary source on 2026-12-27.

## Why they are here instead of in place

Claude Code does not let `bypassPermissions` cover writes inside `.claude/`, so every edit to a file under
that directory raises a permission prompt that only a person can click. Night 16 ran while the owner was
away, and a prompt would have stalled the night. **The decision was taken at coordinator level before the
run: write the full intended content here, commit it, and defer only the copy.** The writing is the
expensive part and it is done; the copy is the cheap part and it is deferred.

## How to apply

```bash
cd <repo root>
cp handoff/pending-claude-dir-n16/v1-lead.md .claude/agents/v1-lead.md
cp handoff/pending-claude-dir-n16/v2-lead.md .claude/agents/v2-lead.md
cp handoff/pending-claude-dir-n16/v3-lead.md .claude/agents/v3-lead.md
```

Then **delete `handoff/pending-claude-dir-n15/` and `handoff/pending-claude-dir-n16/` in the same commit**,
so neither can be applied twice.

## What is in each file

| File here | Destination | What changed, and why |
|---|---|---|
| **`v2-lead.md`** | `.claude/agents/v2-lead.md` | **The big one — this file had never been corrected, and V2 was a lane on night 16 for the first time.** **(1) A FALSE, PERSON-DIRECTED case framing is removed.** Line 16 read *"alkylator-based treatment (ifosfamide) is imminent."* **Ifosfamide is not imminent — it was administered, and `CASE-BASELINE.md` line 50 records a complete radiographic resolution of relapsed lung nodules after four cycles of it.** The sentence was factually wrong *and* a statement about one person's treatment timeline, which `SCOPE.md` §4 puts out of scope. Night 14's audit found it; **only `v1-lead` and `v3-lead` were edited then, so it survived two more runs.** The replacement states the correction explicitly, so a future session cannot reconstruct it, and adds a standing warning that V2 is the vector where an honest sentence is one word from a timing instruction. **(2) The `SCOPE.md`-first block is added** — all five hard boundaries, verbatim in substance, with the no-waiver clause. **(3) The standing mandate items 3 and 4 are added**, including that the `direction` independence axis may only be claimed where a falsification was *achieved*, not merely attempted. **(4) `leads-register.md` and `protocol-v5.md` §0/§2 are added as required reading.** **(5) A full method-discipline block is added** — ADR-0029, ADR-0030 (with the pseudocount clarification and *do not lower a failed gate*), ADR-0031 (with `n = 0` on the CIC branch stated to apply to **every DNA-repair dependency in V2's scope**), **ADR-0032** (new tonight), ADR-0026, ADR-0025 §1, adequacy-gate-first, and night 16's disclosure NINETEEN. **(6) The Era-A citation warning is added** with the twenty-four-defect count, the new **species-and-route-stripped** defect class, and the instruction that a *low* V2 defect rate is equally informative. **(7) The mRNA gate no longer deadlocks a nightly lane** — it is explicitly waivable when the lead is dispatched alone, with the mandatory consequence that the mRNA input is recorded **`UNEXAMINED`, never "no relevant effect"**. **(8) The Era-B case paragraph is rewritten** around the real tension: the phenotype is repair-limited and has responded twice, so **quenching ROS or enhancing repair could blunt what is working — and that is sharper under Era B, not softer.** **(9) The cross-vector ROS collision with V1 is written in**, with `L-V1-POLYPHENOL-EXPOSURE-DROP` and its falsifier. **(10) `UNEXAMINED` vs `UNSUPPORTED` is made explicit**, and **(11) incremental writing is made mandatory.** |
| **`v1-lead.md`** | `.claude/agents/v1-lead.md` | **The n15 pending file plus two night-16 changes.** **(1) `ADR-0032` added** to the method-discipline block — name the labelling resource, cross-check any branch with `n ≤ 5` against a second resource by RRID, and carry the `CVCL_1754` DepMap-vs-Cellosaurus conflict as **unresolved**, with the DepMap fusion-call table named as the pre-stated discharge criterion. **(2) The CDK paragraph is corrected to match Sim 41**, which tested night 15's four expression facts and found **two of them do not hold as branch claims**: `CCND2`/`CCNE1` **strengthen** (complete separation, 0 of 24 Ewing lines reach even the lowest CIC `CCNE1` value) while **`CDK6`-at-the-floor is dead as a branch claim** (the *Ewing* median is itself below the expressed bar) and **`RB1`-lower is weak** (one of three lines, and it is the contested one). It also records that **Project Score/Sanger, GEO and bioRxiv are now SEARCHED and negative** while **BioGRID ORCS is BLOCKED with nothing concluded**, that **`IB120` is a fourth CIC-DUX4 line in neither DepMap nor Cell Model Passport**, that **`CDK2`/`CDK9` displaces `CDK4` but is a re-order inside a demoted leg**, and that **the row's own falsifier has now been unrunnable two nights running.** |
| **`v3-lead.md`** | `.claude/agents/v3-lead.md` | **Carried forward from `pending-claude-dir-n15/` UNCHANGED.** V3 was not a lane on night 16 and nothing tonight touched it. It is here only so the owner applies **one** directory instead of two. Its content is night 15's: the tazemetostat Federal Register correction (effective **2026-06-22**, doc 2026-12367, 91 FR 37120, with the four-event table and *"worldwide"* dropped), the EU record (**no marketing authorisation has ever existed**), PMID 42599162's class-level EZH2 argument, two retracted misattributions, and ADR-0031. |

## What is deliberately NOT here

- **`orchestrator.md`** — no change is pending for it. Nights 15 and 16 both found nothing in it needing correction. **Do not go looking for one.**
- **`v4-lead.md`** — V4 was a lane on night 15 and produced ten citation defects and `CONFLICT-1`, but **no change to its definition was proposed on either night.** It is **not** carried here, and that is a deliberate gap worth closing on a night when V4 is drawn again: its definition has not been audited against ADR-0029/0031/0032 the way `v1-lead` and `v3-lead` have.
- **`mrna-vaccine-lead.md`** — **three runs undispatched**, definition never audited. Same deliberate gap.
- **Any new agent file.** Nothing was added or removed; the five vector leads and the orchestrator are unchanged as a set.
- **The lane summaries.** `simulation-output/v1-rate-limiting/v1-summary-v6-addendum-n16.md` and
  `simulation-output/v2-compiler-protection/v2-summary-v6.md` are **outside** `.claude/`, were written in
  place tonight, and need nothing from this directory.

*Night 16, 2026-12-27. Research simulation only — not medical advice, not a diagnosis.*
