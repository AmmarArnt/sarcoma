# Leads Register — per-night confidence history

> **Created 2026-12-19** under the owner's standing mandate (item 4). **Purpose: make repetition visible
> and auditable.** A lead is worth a real lab only when **the same simulation returns high confidence on
> several separate nights, independently** — not one run repeated. **Nothing in this register goes to the
> owner off a single night.**
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.**

---

## How to use this file

**One row per lead per night.** Never overwrite a previous night's confidence — append. The history *is*
the deliverable; a lead that was 0.8 on one night and 0.3 on the next is a more honest and more useful
record than either number alone, and silently replacing the first with the second destroys the signal this
register exists to capture.

### Independence — the rule that makes this register mean anything

Re-running the same script on the same data on a second night is **not** a second night of evidence; it is
the same result with a new date, and logging it as independent corroboration would be self-deception.
For a night to count as independent, **at least one of these must differ**:

| Axis | What a genuinely independent repeat changes |
|---|---|
| **Data** | a different cohort, dataset, accession or assay |
| **Method** | a different algorithm, model, statistic or tool |
| **Assumption** | a different parameterisation, prior or null model |
| **Direction** | an attempt to *falsify* rather than reproduce |

Record which axis differed in the `Independent of prior night?` column. If nothing differed, write
**`NO — same run`** and do not count it toward the multi-night threshold.

### Confidence

Calibrated, 0.0–1.0, with the basis named. Not a vibe: say what it is conditioned on. **Confidence is not
evidence tier** — a `Theoretical` lead can carry high confidence that the *computation* is right while the
*biology* remains unproven. Keep the two columns separate and never let a high confidence silently promote
a tier.

### Kill criterion

**Mandatory — a row without one is not a lead, it is a hope.** State the result that would end the lead
before running the simulation, not after. If a night's work cannot name what would kill the lead, that
itself is the finding to record.

### Promotion status

| Status | Meaning |
|---|---|
| `EXPLORING` | fewer than 2 independent nights |
| `CORROBORATED` | ≥2 independent nights, same direction, high confidence |
| `OWNER-READY` | ≥3 independent nights; the only status that may reach the owner |
| `KILLED` | the kill criterion fired — **keep the row**, it is the most valuable kind of entry |
| `STALLED` | cannot be advanced in silico; say what is blocking |

---

## Register

| Lead ID | Lead (one line) | Night | Confidence + basis | Evidence tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| — | *No leads logged yet. The register was created on 2026-12-19 under a wrap-up signal, with no simulation run that night.* | — | — | — | — | — | — |

**Do not backfill this table from earlier nights' artifacts.** Nights 1 (2026-12-18) and 2 (2026-12-19)
were verification, triage and governance work — they ran no in-silico simulation and produced no lead with
a per-night confidence, so there is nothing to enter that would not be invented. The first real rows come
from the first night that actually runs a bolder-in-silico simulation under mandate item 3.

---

## Candidate leads awaiting their first simulation

Named here so the next night has a starting queue, **not** as entries in the register above — none has a
confidence yet, and none may be reported to the owner.

| Candidate | Why it is a candidate | What the first in-silico attack would be | What would kill it |
|---|---|---|---|
| **p300/CBP catalytic vs bromodomain** | protocol-v4's headline multi-vector node may rest on a pharmacology conflation: the CIC-direct evidence is for **catalytic HAT** inhibition while every clinical-stage asset is a **bromodomain** inhibitor | Separate the two pharmacologies against the CIC-direct data; structural/binding work on the two site classes | If the catalytic and bromodomain routes converge on the same downstream transcriptional effect, the conflation is harmless and the node survives intact |
| **EZH2/PRC2 → SLFN11 → chemo-sensitivity maintenance** | the one Era-B mechanism spine that **cleared** the ADR-0020 gate (Gardner, PMID 28196596) | Chromatin/expression reanalysis for H3K27me3 over *SLFN11* in round-cell sarcoma data; test whether the SCLC axis transfers | SLFN11 not expressed, or no H3K27me3 gain over the locus in available sarcoma data |
| **Persister / GPX4 ferroptosis** | now has its first **lineage-proximate** support (GPX4/FSP1 in Ewing) rather than SCLC-only transfer | Dependency and expression mining in Ewing/round-cell lines; FSP1 as the bypass axis | Ewing/round-cell lines show no GPX4 dependency above background |
| **BCOR-altered sarcoma therapeutics** | **D4 (phenocopy/misclassified) is the leading driver hypothesis at 0.386** and this is the largest unexamined branch under it | Literature + dependency mining for the BCOR-altered branch specifically | BCOR-altered biology offers no therapeutic node distinct from what the catalog already carries |
| **SLFN11 alkylator-axis gap** | **every** cited SLFN11→sensitivity result is TOP1/PARP/platinum — **never alkylators**, which is what actually worked in this patient (FH-V.1) | Reanalyse public SLFN11-vs-drug-response data restricted to the alkylator class | SLFN11 shows no association with alkylator sensitivity — which would undercut the whole §4 spine for *this* patient |
| **L-W1 — "three strikes" / does anything accumulate across repeated non-signalling encounters?** (owner-originated, 2026-12-19) | See the dedicated brief below — the catalog has missing-self as its V4 Rank-1 framing but **nothing on accumulation across encounters** | Below | Below |

---

## L-W1 — the watchdog "three strikes" question (owner-originated, queued for night 3)

**Status: QUEUED — not yet run. No confidence, no register row.** Raised by the owner 2026-12-19; the
wrap-up signal was already in force, so only the catalog-placement question below was answered. **The
owner's framing is a hypothesis to test, not a finding.**

### The owner's question, verbatim
> "if sarcoma is in the infinite loop of not raising a signal back to the watchdog, and the watchdog
> theoretically goes away and comes back again to the radio silence, can we perhaps in the watchdog vector
> try to find means how the watchdog keeps track of this? Like 3 strikes you are out kind of thing"

### Where it belongs in the catalog — ANSWERED (this part was done 2026-12-19)

**The watchdog vector already exists: it is V4 "Immune Watchdog", one of the four fixed attack vectors
(golden rule #8).** This lead works **inside V4** — it is explicitly **not** a fifth vector and not a
parallel structure. Specifically it extends:
- `simulation-output/v4-immune-watchdog/immune-watchdog-expansion.md` (ADR-0006), **Module C — "NK
  surveillance, exhaustion, and stress-ligand evasion"**, and its **Forward Hypothesis 1**, "NK-first
  missing-self + ligand-side de-repression in MHC-I-low".
- `v4-summary-v3.md`, where **"NK missing-self exploitation" is already the Rank-1 V4 candidate** — a
  framing/sequencing priority rather than a new agent.

**What the catalog already has:** missing-self/KIR/NKG2A/NKG2D-ligand logic is well developed and is V4's
top-ranked framing; the post-chemo MRD window and NK-first sequencing are established (Sims 4+5, ADR-0021).

**What it does NOT have — the actual gap, and it is a real one.** A targeted search of the V4 files and
`docs/` found **no treatment anywhere in the repo of accumulation across repeated encounters**: nothing on
**NK education/licensing thresholds**, nothing on **hysteresis or integration over encounters**, and
nothing framing surveillance as anything other than a **single-encounter decision**. "Memory-like NKG2C+"
appears exactly once (`v4-summary-v3.md`), and only as a *cell-product option* (alongside cord-blood NK),
**never as a counting or memory mechanism**. So the owner has identified a genuine blind spot in V4's
framing, independent of whether the mechanism turns out to exist.

### The reading to test
The tumour never raises the signal the watchdog expects (antigen presentation / MHC-I loss — the "radio
silence"); the surveilling cell disengages; it later re-encounters the same silence; **nothing accumulates
across those encounters**, so the loop never terminates. The question: does a counting or memory mechanism
across repeated non-signalling encounters **exist**, or could one be **engineered**?

### What night 3 must establish, in order
1. **Is this already answered in the literature?** Say so plainly if it is, and **say whether the answer
   kills the lead.** The prior is that parts are well-studied and must not be re-derived: **NK education /
   licensing** (self-MHC calibration of responsiveness) and **adaptive/memory NKG2C⁺ NK cells after HCMV**
   are established fields. **Note the likely trap:** classical licensing calibrates responsiveness against
   *self*-MHC at a developmental set-point — it is **not** a counter over repeated target encounters, so a
   superficial match to "three strikes" may dissolve on contact with the actual mechanism. Establish that
   before building on it.
2. **Single-encounter vs integrating decision** — is there real evidence for hysteresis, thresholding or
   integration over serial encounters (serial-killing capacity, repeated-stimulation hyporesponsiveness,
   NK "memory" of non-engagement rather than of antigen)?
3. **Where would the state live?** An engineered three-strikes rule needs a physical substrate for the
   count. Candidates to assess: epigenetic marks in the NK/T cell, a surface-receptor set-point, a
   transcriptional circuit in an engineered cell product, or state held *outside* the cell in the niche.
   **If no substrate can hold the count, the engineering half fails regardless of the biology half.**
4. **Then and only then**, the in-silico work: push it as far as computation allows under mandate item 3.

### Kill criterion — stated before the run, per mandate
**The lead dies if** (a) the literature shows NK/T surveillance decisions are **memoryless with respect to
non-signalling encounters** — i.e. each encounter is evaluated independently with no persistent state — AND
(b) no engineered substrate could plausibly hold such a count in a deliverable cell product. **Either half
alone wounds it:** (a) alone kills the *natural-mechanism* claim and leaves only the engineered branch;
(b) alone kills the *engineering* claim and leaves a descriptive biology finding with no intervention.

**A second, independent kill path:** if the tumour's evasion is dominated by a mechanism where counting is
irrelevant — e.g. the watchdog never engages at all rather than engaging-and-disengaging — then the
"repeated encounter" premise is wrong and the whole frame is misapplied, however good the counting biology.

### Honest pre-registration
It is entirely possible this resolves to **"the mechanism is known not to exist in the form described, and
cannot be engineered usefully"**. That is an acceptable and valuable outcome and must be reported as such —
**not softened into a forward hypothesis to keep the lead alive.** It is also possible the answer is
"untestable in silico", in which case say that rather than running a simulation that cannot bear on it.
**Do not promote to `OWNER-READY` on one night** regardless of how clean the result looks.

*Register maintained under the standing mandate in `.claude/agents/orchestrator.md`. Research simulation
only — not medical advice.*
