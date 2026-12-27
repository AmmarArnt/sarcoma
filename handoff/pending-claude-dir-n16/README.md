# Pending `.claude/` changes from night 16 (2026-12-27) — APPLY THESE, AND **NOT** `pending-claude-dir-n15/`

> ## ⚠⚠ THIS DIRECTORY **SUPERSEDES** `handoff/pending-claude-dir-n15/`
>
> **Apply this one and delete BOTH.** `pending-claude-dir-n15/` was never applied — the owner had not
> copied it when night 16 started — so night 16 **started from the n15 files, not from the stale ones on
> disk**, and the copies here are *those* files plus night 16's corrections. **Applying both would apply
> n15's `v1-lead.md` twice and the second copy would be the older one.** One directory, **seven files**,
> then delete both directories.
>
> ## ⚠ ONE OWNER DECISION IS NEEDED AND NO FILE HERE CAN SUBSTITUTE FOR IT
>
> **`mrna-vaccine-lead` has now gone THREE runs undispatched, and V2's definition gates V2 on its output.**
> Followed literally, `scripts/dispatch.py gate` exits 2 and **V2 can never run.** Night 16 waived the gate
> at orchestrator level for a single-lane pass and recorded the mRNA input as **`UNEXAMINED`, never "no
> relevant effect"** — the replacement `v2-lead.md` writes that waiver down so no future night has to
> improvise it. **But the waiver is a workaround, not a fix: the real question is whether
> `mrna-vaccine-lead` should be dispatched, retired, or folded into V2/V4, and that is a DISPATCH decision
> for the owner.** The V2 lane raised it; this directory cannot answer it.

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
cp handoff/pending-claude-dir-n16/skills/sarcoma-vector-context-SKILL.md      .claude/skills/sarcoma-vector-context/SKILL.md
cp handoff/pending-claude-dir-n16/skills/sarcoma-orchestrator-intake-SKILL.md .claude/skills/sarcoma-orchestrator-intake/SKILL.md
cp handoff/pending-claude-dir-n16/skills/sarcoma-output-schema-SKILL.md       .claude/skills/sarcoma-output-schema/SKILL.md
cp handoff/pending-claude-dir-n16/skills/sarcoma-chemo-interactions-SKILL.md  .claude/skills/sarcoma-chemo-interactions/SKILL.md
```

**The four skill copies were made with `cp` from the live files and then patched surgically — they are
byte-identical to what is on disk apart from the changes listed below.** Nothing was retyped, so nothing
could be lost in transcription.

Then **delete `handoff/pending-claude-dir-n15/` and `handoff/pending-claude-dir-n16/` in the same commit**,
so neither can be applied twice.

## What is in each file

| File here | Destination | What changed, and why |
|---|---|---|
| **`v2-lead.md`** | `.claude/agents/v2-lead.md` | **The big one — this file had never been corrected, and V2 was a lane on night 16 for the first time.** **(1) A FALSE, PERSON-DIRECTED case framing is removed.** Line 16 read *"alkylator-based treatment (ifosfamide) is imminent."* **Ifosfamide is not imminent — it was administered, and `CASE-BASELINE.md` line 50 records a complete radiographic resolution of relapsed lung nodules after four cycles of it.** The sentence was factually wrong *and* a statement about one person's treatment timeline, which `SCOPE.md` §4 puts out of scope. Night 14's audit found it; **only `v1-lead` and `v3-lead` were edited then, so it survived two more runs.** The replacement states the correction explicitly, so a future session cannot reconstruct it, and adds a standing warning that V2 is the vector where an honest sentence is one word from a timing instruction. **(2) The `SCOPE.md`-first block is added** — all five hard boundaries, verbatim in substance, with the no-waiver clause. **(3) The standing mandate items 3 and 4 are added**, including that the `direction` independence axis may only be claimed where a falsification was *achieved*, not merely attempted. **(4) `leads-register.md` and `protocol-v5.md` §0/§2 are added as required reading.** **(5) A full method-discipline block is added** — ADR-0029, ADR-0030 (with the pseudocount clarification and *do not lower a failed gate*), ADR-0031 (with `n = 0` on the CIC branch stated to apply to **every DNA-repair dependency in V2's scope**), **ADR-0032** (new tonight), ADR-0026, ADR-0025 §1, adequacy-gate-first, and night 16's disclosure NINETEEN. **(6) The Era-A citation warning is added** with the twenty-four-defect count, the new **species-and-route-stripped** defect class, and the instruction that a *low* V2 defect rate is equally informative. **(7) The mRNA gate no longer deadlocks a nightly lane** — it is explicitly waivable when the lead is dispatched alone, with the mandatory consequence that the mRNA input is recorded **`UNEXAMINED`, never "no relevant effect"**. **(8) The Era-B case paragraph is rewritten** around the real tension: the phenotype is repair-limited and has responded twice, so **quenching ROS or enhancing repair could blunt what is working — and that is sharper under Era B, not softer.** **(9) The cross-vector ROS collision with V1 is written in**, with `L-V1-POLYPHENOL-EXPOSURE-DROP` and its falsifier. **(10) `UNEXAMINED` vs `UNSUPPORTED` is made explicit**, and **(11) incremental writing is made mandatory.** |
| **`v1-lead.md`** | `.claude/agents/v1-lead.md` | **The n15 pending file plus two night-16 changes.** **(1) `ADR-0032` added** to the method-discipline block — name the labelling resource, cross-check any branch with `n ≤ 5` against a second resource by RRID, and carry the `CVCL_1754` DepMap-vs-Cellosaurus conflict as **unresolved**, with the DepMap fusion-call table named as the pre-stated discharge criterion. **(2) The CDK paragraph is corrected to match Sim 41**, which tested night 15's four expression facts and found **two of them do not hold as branch claims**: `CCND2`/`CCNE1` **strengthen** (complete separation, 0 of 24 Ewing lines reach even the lowest CIC `CCNE1` value) while **`CDK6`-at-the-floor is dead as a branch claim** (the *Ewing* median is itself below the expressed bar) and **`RB1`-lower is weak** (one of three lines, and it is the contested one). It also records that **Project Score/Sanger, GEO and bioRxiv are now SEARCHED and negative** while **BioGRID ORCS is BLOCKED with nothing concluded**, that **`IB120` is a fourth CIC-DUX4 line in neither DepMap nor Cell Model Passport**, that **`CDK2`/`CDK9` displaces `CDK4` but is a re-order inside a demoted leg**, and that **the row's own falsifier has now been unrunnable two nights running.** |
| **`v3-lead.md`** | `.claude/agents/v3-lead.md` | **Carried forward from `pending-claude-dir-n15/` UNCHANGED.** V3 was not a lane on night 16 and nothing tonight touched it. It is here only so the owner applies **one** directory instead of two. Its content is night 15's: the tazemetostat Federal Register correction (effective **2026-06-22**, doc 2026-12367, 91 FR 37120, with the four-event table and *"worldwide"* dropped), the EU record (**no marketing authorisation has ever existed**), PMID 42599162's class-level EZH2 argument, two retracted misattributions, and ADR-0031. |

### The four skill files — added late on night 16, after the V2 lane reported

| File here | Destination | What changed, and why |
|---|---|---|
| **`skills/sarcoma-vector-context-SKILL.md`** · **`skills/sarcoma-orchestrator-intake-SKILL.md`** · **`skills/sarcoma-output-schema-SKILL.md`** | the matching `.claude/skills/*/SKILL.md` | **⚠ A CITATION MISATTRIBUTION IN FILES EVERY AGENT LOADS — five lines across three files.** All three attributed **mouse-melanoma-METASTASIS** to **Sayin 2014**. **Both identifiers were read live from NCBI on 2026-12-27: Sayin 2014 is PMID 24477002, *"Antioxidants accelerate LUNG CANCER PROGRESSION in mice"* — not melanoma and not metastasis. The melanoma-metastasis paper is Le Gal 2015, PMID 26446958.** Two real papers had been conflated into one, so an agent loading any of these skills inherited a wrong endpoint *and* a wrong tumour type on a harm signal the V2 lead is **required** to address. Each line now carries both PMIDs with the right endpoint on each. **Found by the V2 lane; the matching errors in `docs/05-attack-vectors.md` and `docs/06-agent-architecture.md` are OUTSIDE `.claude/` and were corrected in place on the night.** |
| **`skills/sarcoma-chemo-interactions-SKILL.md`** | `.claude/skills/sarcoma-chemo-interactions/SKILL.md` | **A new interaction class 9 — the checklist had no axis for the exposure-LOWERING direction at all.** Classes 1–8 screen only whether a candidate *raises* drug exposure (CYP3A4, P-gp). **V1 and V2 found the gap independently on the same night.** Class 9 adds **intestinal uptake-transporter (OATP1A2/OATP2B1) inhibition** — anchored on **PMID 43009441**, green tea extract halving pazopanib exposure in humans, AUC₀₋t GMR 0.53 (90% CI 0.41–0.68) — and **direct chemical reactivity**, which no metabolic screen can see. **The declared bound travels with it**: the mechanism may be absorption-specific and four of five backbone agents are IV — **but "IV only, therefore irrelevant" is wrong, because oral etoposide IS used in relapsed Ewing sarcoma (PMID 39713774)**, which the V2 lane reported against its own hypothesis. Confidence **0.85** the class is real / **0.20** that it transfers to the IV backbone. |

## What is deliberately NOT here

- **`orchestrator.md`** — no change is pending for it. Nights 15 and 16 both found nothing in it needing correction. **Do not go looking for one.**
- **`v4-lead.md`** — V4 was a lane on night 15 and produced ten citation defects and `CONFLICT-1`, but **no change to its definition was proposed on either night.** It is **not** carried here, and that is a deliberate gap worth closing on a night when V4 is drawn again: its definition has not been audited against ADR-0029/0031/0032 the way `v1-lead` and `v3-lead` have.
- **`mrna-vaccine-lead.md`** — **three runs undispatched**, definition never audited. Same deliberate gap.
- **Any new agent file.** Nothing was added or removed; the five vector leads and the orchestrator are unchanged as a set.
- **The lane summaries.** `simulation-output/v1-rate-limiting/v1-summary-v6-addendum-n16.md` and
  `simulation-output/v2-compiler-protection/v2-summary-v6.md` are **outside** `.claude/`, were written in
  place tonight, and need nothing from this directory.

*Night 16, 2026-12-27. Research simulation only — not medical advice, not a diagnosis.*
