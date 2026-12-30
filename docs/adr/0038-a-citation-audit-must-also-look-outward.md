# ADR-0038 — A citation audit must also look OUTWARD: the literature's own false negatives

**Status:** Accepted
**Date:** 2026-12-30 (night 19)
**Supersedes:** nothing. **Extends:** golden rule 1 (no fabricated citations; `[VERIFY]` discipline) and
the five inward citation audits recorded as `L-V2-CITATION-DEFECT-MODE`, `L-MRNA-V2-CITATION-DEFECT` and
their V1, V3 and V4 counterparts.
**Raised by:** the `mrna-vaccine-research` lane on night 19, from a defect it found **outside** this
repository while verifying its own single positive result.

> Research and hypothesis generation only. Nothing in this ADR is a treatment, testing or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`).

---

## 1. The decision

> **Every citation audit this project has run has looked INWARD — at whether OUR files cite the right
> paper. That instrument cannot see a different and equally consequential defect: a PUBLISHED PAPER
> ASSERTING A NEGATIVE THAT ANOTHER PUBLISHED PAPER ALREADY REFUTES.**
>
> **So: when a cited source asserts that something "has not been reported", "is the first", "is novel", or
> "no prior case exists", that claim is treated as a CHECKABLE CLAIM, not as background — and it is
> checked before any weight is placed on the novelty.**

Concretely, from night 19 onward:

1. **A novelty claim is a claim.** *"Has not been reported in X"*, *"the first case of"*, *"no prior
   description"* — each is an assertion about the literature, and the literature is searchable. **Verify
   it the way any other load-bearing claim is verified, by reading a source**, not by inheriting the
   author's confidence.
2. **Where a novelty claim is false, record BOTH sides.** Name the paper that asserted the negative **and**
   the earlier paper that refutes it, with both identifiers read live. **Do not quietly drop the newer
   paper** — it may still be sound on everything except its novelty framing, and that distinction is the
   useful part.
3. **A false novelty claim does not by itself discredit the paper carrying it.** State precisely what it
   damages: usually the paper's *framing* and its *priority*, rarely its observation. Night 19's instance
   is exactly this shape — the case report's **observation stands**, its **novelty claim does not**.
4. **It cuts the other way too, and that is the more dangerous direction.** A novelty claim this project
   *accepts* can make a well-replicated finding look like an n-of-1 — so an unchecked *"first report"* can
   cause this project to **under**-weight evidence just as easily as over-weight it.
5. **A grep cannot find this class.** It is not a wrong identifier, not a missing identifier, not a
   species or route stripped from a correct one, and not an endpoint mismatch. **Every identifier involved
   resolves correctly and every citation points at the paper the author meant.** The defect is in what one
   of those papers *says about the state of the literature*. **Tool-assisted identifier auditing is
   structurally blind to it**, so it has to be a reading habit rather than a check that can be automated.

## 2. Context — the worked instance

While verifying the night's single positive result — **PRAME expression as a junction-agnostic antigen
candidate** — the `mrna-vaccine-research` lane read two sources live from NCBI:

| Identifier | What it is | Verified |
|---|---|---|
| **PMID 37477762** | *Virchows Arch* **2023** Aug — *"PRAME immunohistochemistry in soft tissue tumors and mimics: a study of 350 cases highlighting its imperfect specificity but potentially useful diagnostic applications."* Reports PRAME in **8/8 CIC-rearranged sarcomas**, 4 of them diffuse, clone QR005, whole tissue sections | read live by the lane; **re-verified independently by the orchestrator** 2026-12-30 |
| **PMID 40599504** | *Cureus* **2025** May — *"CIC::DUX4 Sarcoma With Preferentially Expressed Antigen in Melanoma (PRAME) Immunopositivity"*, `Case Reports` | read live by the lane; **re-verified independently by the orchestrator** 2026-12-30 |

⚠ **The 2025 case report states TWICE that PRAME "has not been reported" in CIC-rearranged sarcoma — two
years after the 2023 paper reported 8 of 8.**

**Why this is the right instance to hang a rule on:** the lane was not auditing anything. It was verifying
a result it *wanted* to be true, and the verification turned up a defect in the supporting literature
rather than in this repository. **Had the lane accepted the novelty framing, it would have recorded PRAME
in CIC-rearranged sarcoma as a single case report** — an n-of-1, `EXPLORING` at best, probably not worth a
second night — **instead of 8/8 plus a confirmatory case across two independent providers.** The false
novelty claim would have caused this project to **under-weight a replicated finding by roughly an order of
magnitude in n.**

## 3. What this does NOT change

- **The inward audits stand and are not superseded.** Five vector spines have been audited and all five
  came back defective; **that base rate remains the finding**, and nothing here reduces the obligation to
  verify our own identifiers.
- **It is not a licence to re-litigate a cited paper's science.** The rule covers **claims about the state
  of the literature**, which are checkable by search. It does not invite re-adjudicating a paper's
  experimental conclusions, and a disagreement with a result is not a defect class.
- **It adds no new tier, axis or vector** (golden rule 8). It is a reading habit attached to golden rule 1.
- **It does not clear any `[VERIFY]`.** Confirming that a novelty claim is false is itself a claim
  requiring a live read of both sides, and an entailment score never substitutes for one (ADR-0024).

## 4. Consequences

- **Cost: low, and it is paid only where it matters.** The habit triggers on a specific and uncommon
  phrase pattern — *"has not been reported"*, *"first case"*, *"novel"* — and only where that phrase is
  load-bearing for how this project weights the finding.
- **It gives this project a fifth defect class to name**, alongside the four already recorded: a wrong
  identifier, a missing identifier, a **correct identifier stripped of its species and route** (night 16),
  and an **endpoint mismatch** (night 19, the `RELAY TO V2` note on PMID 39800264). ⚠ **The last three are
  all invisible to a grep, and this is now the third of them.** The trend across the five is that **the
  defects the project can automate finding are the ones it has already found.**
- **No artifact is retrofitted.** Existing audits are not re-run against this rule (ADR-0025 §1); it binds
  new work.
- ⚠ **A caution recorded with the rule: this project is itself capable of the defect.** Any sentence of the
  form *"no public dataset contains X"* or *"this has never been examined"* in our own artifacts is the
  same class of claim — which is why **ADR-0026 already requires an absence to be phrased as a claim about
  the search.** This ADR is that rule, pointed outward.
