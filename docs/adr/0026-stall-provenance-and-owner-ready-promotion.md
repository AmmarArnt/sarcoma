# ADR-0026 — Stall provenance, and what an `OWNER-READY` promotion must carry

- **Status:** Accepted
- **Date:** 2026-12-21 (night 5 of the nightly research lane)
- **Supersedes:** nothing. **Extends:** ADR-0025 (Era-B correction protocol + the standing nightly mandate)
  and ADR-0009 (`findings-ranking.md` as a standing deliverable with a maintenance rule).
- **Context artifacts:** `simulation-output/leads-register.md`, `sims/19-bcor-ccnb3-shh-premise/RESULTS.md`,
  `sims/18-lw1-k3-protein-notgates/RESULTS.md`

## Context

Night 5 produced two situations the existing rules did not cover, and both are framework-level rather than
findings-level.

**1. A `STALLED` row was wrong about the world, not about the method.** Night 4 logged `L-FH-BCOR2` as
*STALLED on data availability* with the explicit statement that "a *BCOR::CCNB3* fusion is not represented
in [any public genotype matrix] at all", and instructed future nights not to re-run the simulation. The
methodological finding behind it was sound. The availability claim was not: **GSE34800 — ten
fusion-annotated BCOR::CCNB3 primary tumour biopsies — has been public in GEO since 2012.** Night 4 had
searched genotype matrices (cBioPortal, DepMap) and had not searched GEO, and because the row recorded only
its *conclusion* and not its *search*, the next night had no way to see which door was still unopened.
Lifting the stall on night 5 produced one kill, one new lead, and the second dataset the register had been
waiting for on a third row.

A `STALLED` row is the one register state that makes a claim about the **absence** of something. Absence
claims are only as strong as the search behind them, and the register's existing columns capture the
kill criterion and the confidence but **not the search**.

**2. The register produced its first `OWNER-READY` row** (`L-W1-K3`, three independent nights, 0.90 → 0.92
→ 0.95). ADR-0025's mandate item 4 defines the gate — "a lead reaches the owner only after the same
simulation returns high confidence on several separate nights, independently" — and `leads-register.md`
defines the ladder. Neither says **what must accompany the row when it reaches the owner**. In this
instance the finding is a **negative result and a design constraint** ("any surveillance rule keyed on
MHC-I silence alone would fire on 21–44% of normal human cell types"), it is **not actionable**, and the
frame it sits inside is **still gated on an unresolved criterion (K1)**. Promoting that as though it were a
therapeutic lead would be a serious misrepresentation, and nothing in the current rules prevents it.

## Decision

### 1. A row `STALLED` on data or tool availability must name the search

Any `leads-register.md` row — or `RESULTS.md` conclusion — whose status rests on *"the data does not
exist"* or *"this cannot be obtained"* must record, in the row itself:

- **which sources were searched**, by name (e.g. "cBioPortal, DepMap; **GEO not searched**"), and
- **what would constitute the next unsearched source.**

**Phrase the conclusion as a statement about the search, not about the world**: write *"not found in
cBioPortal or DepMap; GEO, SRA and ArrayExpress not searched"*, never *"no public dataset contains it"*.
A stall whose search is unrecorded is to be treated by the next night as **unverified**, not as settled.

This applies symmetrically to **tooling** blocks, which must name the missing tool: night 5's
`L-V34-HLAB` block is recorded as *"`GSE176400` has 18 Ewing lines with histone marks but deposits bigWig
only; no `pyBigWig`/`deeptools` in this venv"* — which is actionable, where "no second line is available"
would not have been.

### 2. An `OWNER-READY` row travels with a mandatory three-part caveat block

Before any row may be reported to the owner, the register must carry, adjacent to it:

1. **What kind of claim it is** — in particular whether it is a **positive/actionable** finding or a
   **negative result or design constraint**. If it is not actionable, that must be stated in the first
   sentence, not implied.
2. **Any unresolved criterion that gates the frame the finding sits in** (here: K1), named explicitly,
   with the honest consequence if it resolves adversely.
3. **Any residual source correlation across the qualifying nights** that per-night independence auditing
   structurally cannot catch — here, that nights 4 and 5 both drew on the Human Protein Atlas: independent
   on assay, correlated on provider. The independence table records what *differed*; this records what
   did **not**.

`OWNER-READY` remains a statement that the **computation** has been reproduced independently. **It is never
by itself a clinical recommendation**, and the golden rules — no medical advice, no dosing, no start/stop
instructions — are unaffected by promotion.

### 3. Pre-registered cross-night predictions are to be recorded as such

Where one night's register entry states what a *later* night's result should be, and the later night tests
it, both the prediction and its outcome are to be called out explicitly. Night 4 predicted that an HLA-E
NOT-gate would not rescue the AND-gate's survivors; night 5 tested it and it did not (0/1). **A prediction
registered in advance and then borne out is stronger evidence than the same result found post hoc**, and
the register should make that visible rather than leaving it to be reconstructed.

## Consequences

- `leads-register.md`'s `STALLED` rows gain a search-provenance requirement. The two current `STALLED`
  rows comply: `L-V4-FHV1` names PRISM Repurposing and the `depmap.org` bot gate; `L-W1-B` names the
  synapse timescale as the boundary.
- The first `OWNER-READY` row carries its caveat block (register, night-5 section). **Nothing has been
  sent to the owner by the agent** — promotion makes a row *eligible*, and the owner decides.
- `CLAUDE.md` §0's leads-register line and the register's own "How to use this file" section are updated
  to match.
- **No change to the golden rules, the evidence tiers, the four vectors, or any agent's model.** This is a
  register-discipline ADR.

## Alternatives considered

- **Leave stall provenance to prose.** Rejected: night 4's prose *did* explain its reasoning, and the
  availability error still propagated into a register row and an instruction to future nights. The problem
  was not candour, it was that the row recorded a conclusion rather than a search.
- **Require exhaustive source enumeration before any stall.** Rejected as unaffordable per night, and it
  would convert a cheap honest "not found here" into an expensive one. Naming the searched and unsearched
  sources is the proportionate version.
- **Block `OWNER-READY` entirely for negative results.** Rejected — negative results are among this lane's
  most valuable outputs (ADR-0020 is symmetric). The fix is to label them accurately, not to suppress them.

---

*Research simulation / hypothesis generation only. Not medical advice.*
