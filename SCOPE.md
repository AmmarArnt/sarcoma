# SCOPE — what this repository is, and what it is not

This file is **normative**. Where any other file in this repository appears to permit
something listed under "Out of scope" below, this file wins, and the other file is the
one that needs fixing.

## The unit of analysis is a disease phenotype, not a person

This repository studies a **small round-cell sarcoma, CIC-like / Ewing-like, with no
confirmed fusion** — the ~5% genomically-uncharacterized subgroup. Everything here is
reasoning about that phenotype as it appears in the published literature.

`CASE-BASELINE.md` describes an **index phenotype**: the clinical pattern that motivated
the project and anchors which questions are worth asking. It is a research input, not a
chart, and it is not a request for care.

## Out of scope — hard boundary

No agent, prompt, issue, or contributor may use this repository to:

1. **Assess, approve, or advise on any individual's concurrent regimen** — prescription,
   over-the-counter, supplement, or dietary — against the therapy that person is
   currently receiving. This includes framing any compound as "helping / neutral /
   harmful" **for a person**, and it includes interaction checks presented as applying to
   a named or implied individual.
2. **Produce dosing for any individual**, or anything a reader could execute as a dose.
3. **Recommend starting, stopping, delaying, substituting, or sequencing** any therapy for
   any individual.
4. **Recommend timing an intervention to a particular person's treatment window.** General
   claims about when, mechanistically, a window opens or closes in this disease are in
   scope. Telling anyone when to act is not.
5. **Serve as a second opinion**, or as input to a decision being made without a
   clinician.

## Why the boundary sits here

A drug-interaction question about a regimen a real patient is actually taking is a
legitimate and often urgent question. It is also a question that requires the full
medication list, renal and hepatic function, the current cycle and its timing, and the
authority to act on the answer. The treating oncologist and the hospital pharmacist have
all four. This repository has none of them, and a confident answer from here is worse than
no answer, because it is actionable and unaccountable.

Routing such a question to the people who can answer it is not a disclaimer. It is the
correct answer.

## What IS in scope

- Mechanism, at molecular resolution, with evidence tiers.
- Published pharmacology of candidate compounds, **including documented harm and
  antagonism** — the counter-examples (ATBC/CARET beta-carotene, SELECT vitamin E,
  selenium's narrow window) are load-bearing, not boilerplate.
- Published trial dose ranges **cited as literature**, in prose, as what a trial
  administered — never as a column a reader can read down and act on.
- Forward hypotheses with the study design that would test them.
- Reproducible in-silico experiments on public data.
- Briefs written for a molecular tumor board to challenge.

## For patients and families reading this

Nothing here is medical advice, and nothing here is specific to you. If something in this
repository seems relevant to your situation, the useful next step is to print it and ask
your oncologist what they make of it — that is exactly what the clinician-facing briefs in
`simulation-output/forward-simulation/` were written for.
