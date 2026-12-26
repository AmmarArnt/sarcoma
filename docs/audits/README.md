# `docs/audits/` — audits of the repository's own machinery

**Tier 3** (contributor / LLM-facing, `CLAUDE.md` §9). Audience: developers and agents.

An **audit** here is a read-and-report document about this repository's *machinery* — agent files, prompts,
skills, gates, conventions — not about the disease. It asks whether an instruction surface still matches the
current mandate, and it reports what it finds without changing it. The owner decides what is edited.

## What belongs here, and what does not

| Belongs here | Goes elsewhere |
|---|---|
| "These agent files assume a structure the lane has moved away from" | A research finding → `simulation-output/` |
| "This gate can no longer be satisfied" | An executed experiment → `sims/NN-*/` |
| "This surface predates `SCOPE.md`" | A **decision** that changes a rule → `docs/adr/` |
| "This claim in an instruction file was killed on night N" | A correction to an Era-B artifact → the correction record (ADR-0025) |

**An audit is not an ADR.** An ADR records a decision and changes the rules; an audit records a condition and
changes nothing. An audit may *propose* edits — it does not make them, and it does not carry authority.
Where an audit's recommendation is adopted and it is framework-level, that adoption gets its own ADR
(`CLAUDE.md` §10).

**An audit is not a research output.** It carries no evidence tier, cites no PMID as support for a
biological claim, and is never a step in the forward lane. The golden rules still bind it for the one thing
it does assert: **a factual claim about the repository is verified against the repository**, and anything
taken on trust says so (see audit 0001 §8).

## Conventions

- Filename `NNNN-short-slug.md`, numbered in order, never renumbered.
- Header states the date, the files audited, what they were audited against, the base commit, and that it is
  read-and-report.
- Lead with the recommendation. A reader who stops after the first screen should have the verdict.
- Name the file and the line for every finding. "Somewhere in v3-lead" is not a finding.
- Record judgment calls in the document rather than escalating routine ones.
- Perishable facts (trial status, regulatory status) are **not** re-verified in an audit — quote them with
  their source document's date and say they are perishable. Verifying them live is the evidence-refresh
  lane's job (ADR-0020), not an audit's.
- Add a row below in the same change.

## Index

| # | Audit | Subject | Verdict in one line |
|---|---|---|---|
| [0001](0001-vector-agent-files-vs-current-mandate.md) | 2026-12-26 | The five vector-team agent files (`v1`–`v4`, `mrna-vaccine-lead`) vs. `SCOPE.md`, the standing mandate, `CASE-BASELINE.md` and `protocol-v5.md` | Dispatch `v1-lead` and `v3-lead` only, after listed edits; `v2-lead`/`v4-lead` are gate-blocked today and `v4-lead` would re-import a claim four nights have constrained. |
