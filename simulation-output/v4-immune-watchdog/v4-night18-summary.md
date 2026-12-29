# V4 — Immune Watchdog · night 18 · 2026-12-29

> **Research and hypothesis generation only.** Not medical advice, not a diagnosis, not a testing or
> treatment recommendation. The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`,
> normative, ADR-0028). Nothing here assesses any individual's regimen, gives any dose, recommends
> starting/stopping/sequencing any therapy for anyone, or times anything to any person's treatment
> window. General claims about when a window opens or closes **in this disease** are in scope; telling
> anyone when to act is not.

> **Agent-file override.** `.claude/agents/v4-lead.md` has never been audited and was last exercised on
> night 1. Its `## Gate` section (`dispatch.py gate`) was **not run** — this is a staleness-driven
> single-lane night, there is no night-18 V3 or mRNA summary, and that gate can never exit 0. Its
> four-specialist wave was **not** spawned (budget). `v4-summary-v*.md` are prior-run baselines and were
> **not** touched.

**Sections, filled incrementally as they land:**

1. Pre-registered kill criteria (written before any computation)
2. Sim 46 — executed computation and result
3. The *NLRC5* → *HLA-B* dissociation: my answer, saturation addressed
4. Proposed `leads-register.md` rows (for the orchestrator to reconcile — I do not edit the register)
5. Registry verification (seven trials absent from the catalog)
6. UNEXAMINED vs UNSUPPORTED
7. Alkylator-response calls (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED)
8. Is V4 still the vector most likely to reach an immunotherapy?
9. What I could not establish

---

## 1. Pre-registered kill criteria — declared BEFORE the computation

**Record:** `sims/46-b7-family-branch-split/run_sim46.py`, written and saved **before the script was
executed once**. The docstring carries every free choice, every threshold with its calibration anchor,
the assay detection floor, and all four criteria. This section is a copy, not a reconstruction.

**The question.** Night 17 demoted `CD276`/B7-H3, and `vector-comparison.md` §7.4 named `CD276` as the
antigen V4's internal ADCC + NK pairing *"should be rebuilt on."* §7.4 therefore currently rests on a
demoted antigen. Tonight's scan surfaced **B7-H4 as a site-specific immunotherapy target in small bowel
GIST** (Front Immunol, `10.3389/fimmu.2026.2047418`) — **a lead source with a date and a DOI, not an
evidence tier, and a different entity.** The computable question it licenses: **is `VTCN1`/B7-H4
expressed in round-cell sarcoma, split by driver branch?**

| Criterion | Statement | Designed to fire? |
|---|---|---|
| **`K-46-A0`** | **Adequacy gate, evaluated FIRST**, four parts, reported **separately for the tissue half and the line half**: (i) coverage — `VTCN1` must resolve to a GPL17811 probeset *and* a DepMap column (absent = **coverage gap, never a zero**, ADR-0026); (ii) group assignment **by sample-title string, never by position** (must recover 14/7/2/4/4 and 3/24); (iii) housekeeping ≤ 1 of 5 movers at \|Δ\| > 1.0; (iv) **reproduction** — ≥ 6 of night 5's 8 `L-D1-MHCI` tissue Δ within 0.01, Sim 44's `CD276` tissue Δ +0.3165 within 0.01, the floor 2.1546 within 0.001, and Sim 43's line Δ for `CD276` (+2.58) and `STEAP1` (−7.38) within 0.05. | n/a — a gate |
| **`K-46-B1`** | **The primary criterion.** Claim: *`VTCN1`/B7-H4 is a viable replacement for `CD276` as the antigen the §7.4 pairing should be built on.* **FIRES (claim fails) if ANY of:** (a) CIC-DUX4 **tissue** median ≤ detection floor; (b) CIC-DUX4 **cell-line** median < expressed bar log2(TPM+1) ≥ 1.0; (c) **tissue Δ ≤ 0**. Clause (c) is **exactly the form `K-44-B1` took for `CD276`**, so the two antigens are held to one bar. | **YES.** Prior expectation recorded before the run: the lead source is small bowel GIST and `VTCN1` has a known restricted-but-real normal expression pattern, so **at least one clause was expected to fire.** |
| **`K-46-B2`** | **The stronger claim, declared separately so it can fail alone:** *`VTCN1` is branch-enriched with **complete separation** in **both** strata.* **PASSES only if** (a) all 3 CIC-DUX4 line values exceed the Ewing **maximum** AND (b) the CIC-DUX4 tissue median exceeds the comparator **maximum**. **This is the identical bar `CD276` cleared on lines and failed on tissue.** | **YES** |
| **`K-46-C0`** | **Arm C is EXPLORATORY. No criterion fires on it.** Declared *before* the run precisely so a striking Arm C number cannot be promoted after the fact. | n/a |

**Panel discipline.** `VTCN1` **alone** is under criterion. `CD276`, `CD274`, `PDCD1LG2`,
`NCR3LG1`(B7-H6), `HHLA2`(B7-H7), `VSIR`(VISTA), `ICOSLG`, the Sim 43/44 ligands and the class-I module
are **reported as context and are under no criterion** — declared in advance so no multiple-testing
laundering is possible.

**Arm C, and why it is worth a night.** Sim 44's enrichment loss is confounded across **four
simultaneous changes** (tissue↔line, array↔RNA-seq, provider, **comparator entity**). GSE60740 contains,
**on the same platform and from the same provider**, two empty-vector samples of `IB120`, a CIC-DUX4
line. Comparing those to the 14 CIC-DUX4 primary tumours holds platform, provider **and branch**
constant and varies **only the material axis**. It decomposes **one of the four axes** — it cannot
adjudicate the confound, and `n` = 2 on the line side is **a direction and nothing more**.

## 2. Sim 46

*(pending)*

## 3. The *NLRC5* → *HLA-B* dissociation

*(pending)*

## 4. Proposed leads-register rows

*(pending)*

## 5. Registry verification

*(pending)*

## 6. UNEXAMINED vs UNSUPPORTED

*(pending)*

## 7. Alkylator-response calls

*(pending)*

## 8. Is V4 still the top vector?

*(pending)*

## 9. What I could not establish

*(pending)*
