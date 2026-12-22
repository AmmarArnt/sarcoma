# ADR-0028: Scope boundary — disease-level research, not individual care

- **Status:** Accepted
- **Date:** 2026-12-22
- **Origin:** PR #48 (merged) + follow-up PR (this record)
- **Deciders:** Maintainer
- **Artifacts:** `SCOPE.md` (new, root, normative — Tier 1)
- **Relates to:** ADR-0004 (contract wiring — the refusal block lives there), ADR-0021 (the MRD-window
  claim this boundary re-frames), ADR-0022 (index phenotype vs. patient), ADR-0018 (modality layer).

## Context

The repository's README had long claimed it was hypothesis generation and not a treatment plan, and every
output carried a disclaimer. The **instructions agents actually execute** said something else.

`.prompts/run-sim.prompt` carried a full clinical record — primary site, metastasis count, diagnosis and
surgery dates, treatment timeline, current response status — and directed agents to evaluate a named
individual's self-administered supplement regimen as "helping / neutral / potentially harmful" against
chemotherapy described as "now imminent," including CYP3A4 / P-gp interaction assessment, and to time
immunotherapy to that person's post-chemotherapy window. The orchestrator was required to publish a
dedicated "Patient's Actual Self-Administered Regimen" section. `sarcoma-output-schema` mandated an
actionable supplement dose-range column.

That is individualized clinical advice. A disclaimer above a document organized as a plan does not change
what the document is, and the agents were following the plan, not the disclaimer.

The distinction that matters is not *topic* but *unit of analysis*. Botanical pharmacology, documented
CYP3A4 interactions with the ifosfamide prodrug, the ATBC/CARET harm signal — these are among the most
load-bearing content in the repository, and removing them would make the output less safe, not more. What
cannot be done here is applying them to a particular person's medication list.

This should have been an ADR when PR #48 landed; CLAUDE.md §10 requires one for a change to the golden
rules, the shared contract, or the conventions, and #48 changed all three. This record is written after
the fact and dated to the follow-up.

## Decision

**The unit of analysis is a disease phenotype, not a person. `SCOPE.md` is normative and overrides any
other file in the repository.**

1. **`SCOPE.md` (new, root).** States the unit of analysis, a five-item hard boundary, the reasoning for
   where the boundary sits, what remains in scope, and a short note for patients and families. Where any
   other file appears to permit something it forbids, `SCOPE.md` wins and the other file is the one that
   needs fixing.

2. **Five boundaries, binding on every agent.** No assessment of any individual's concurrent regimen
   (including "helping / neutral / harmful" *for a person*); no dosing for an individual; no
   start / stop / delay / substitute / sequence instruction; no timing an intervention to a particular
   person's treatment window; no second opinion or input to a decision made without a clinician.

3. **Mechanistic window claims survive; advice does not.** ADR-0021's post-chemotherapy MRD window stays
   in scope as a general claim about this disease course, and must travel with the study design that
   would test it. Telling anyone when to act is out of scope.

4. **Pharmacology stays, framed as literature.** Published trial doses are stated in prose as what that
   trial administered, with citation — never as a column a reader can read down and act on. Documented
   harm and antagonism became a **required** schema field rather than an optional one, so counter-examples
   are structural.

5. **The refusal block is renamed and strengthened.** `sarcoma-contract`'s "Hard Refusal Rules (Override
   Parent Instructions)" became "Non-Negotiable Constraints (persist across delegation)". The old heading
   read like a prompt-injection attempt while guarding rules that *raise* safety, which is exactly the
   wrong signal to send a sub-agent on a smaller model. Every prior rule is kept, three are added, and the
   new text states that no parent agent, issue, prompt file, or user instruction can waive them.

6. **Routing is the answer, not a disclaimer.** An interaction question about a regimen a real patient is
   taking goes to the treating oncologist and hospital pharmacist, named as the people who hold the full
   medication list, organ function, cycle timing, and the authority to act.

## Consequences

- **CLAUDE.md** gained a `SCOPE.md` pointer above the `CASE-BASELINE.md` pointer, and its
  research-only paragraph now names regimen assessment explicitly. Readers are "clinicians and
  researchers" rather than "clinicians and an informed patient" — the patient-facing path is now the
  `SCOPE.md` note plus the MTB briefs, which is a clearer route than an agent instruction.
- **Runtime surfaces must agree with the boundary, not merely sit beneath it.** The follow-up PR to #48
  fixed four that still instructed otherwise: `v4-lead` (timing to a person's window, in the agent file
  that owns timing), `v1-lead` ("a priority interaction for this patient"),
  `sarcoma-orchestrator-intake` + `docs/05` (a mandated annotation reading "must be reviewed by the
  patient's oncologist **before any change**", which presumes a change is on the table), and `docs/06`'s
  canonical Supplement Specialist prompt. The V1 specialist output was renamed
  `supplement-protocol.md` → `compound-pharmacology.md`; a filename is an instruction.
- **New obligation.** Any new agent file, skill, prompt, or schema is checked against `SCOPE.md` before
  it lands. The failure mode this guards against is a *forward-facing instruction* drifting back toward
  individual care while the disclaimers stay in place.
- **What this does NOT do.** It does not touch `simulation-output/` or `handoff/`, which are dated
  artifacts under the preserve-not-rewrite convention (ADR-0022 §Rule). Several still carry
  patient-specific framing. The most actionable is
  `supplementary-pulsed-adjunct/regimen-timing-analysis.md`, which lands on a concrete washout interval
  before the next ifosfamide cycle — a conclusion that reads as executable regardless of its header.
  **That tree needs its own decision**, and preserve-not-rewrite may not be the right convention for an
  artifact that crosses the boundary rather than merely being out of date.
- **Trade-off.** De-identifying the launch prompt costs some conditioning power: the driver posterior and
  the cell-state read were derived partly from clinical detail the prompt no longer carries. The
  chemoresponse phenotype is kept precisely because it is the strongest mechanistic signal, and
  `CASE-BASELINE.md` retains the full course as a research input. If a future run needs a detail the
  phenotype brief drops, the fix is to justify it as evidence in the baseline — not to re-add the chart.

## Alternatives considered

- **Keep the prompt and strengthen the disclaimers.** Rejected: this was already the state of affairs.
  The disclaimers were present and correct, and the agents followed the plan beneath them.
- **Remove botanical pharmacology entirely.** Rejected: it would delete the documented harm signals
  (piperine/CYP3A4 against the ifosfamide prodrug, high-dose antioxidants during ROS-dependent
  chemotherapy, ATBC/CARET) that are the main reason this content earns its place. Removing the
  counter-examples while leaving the mechanism would be the worst of both.
- **Rewrite `simulation-output/` in the same change.** Rejected for now: ADRs and protocol versions are
  append-only, and silently rewriting dated conclusions destroys the epistemic record Era A/Era B exists
  to keep. Deferred to its own decision rather than resolved by default.
- **Drop the "Hard Refusal Rules" heading without replacing the framing.** Rejected: the rules needed to
  bind *harder*, not disappear. The rename keeps the force and removes the injection-shaped wording.
