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

### The two arms — test them AGAINST EACH OTHER, not in isolation (owner addition, 2026-12-19)

The owner's second thought: the watchdog **may not count occurrences at all, but instead wait long
enough**. L-W1 therefore has **two competing arms**, and the night's job is to discriminate between them —
not to confirm either.

| | **Arm A — discrete counting** | **Arm B — dwell time / persistence** |
|---|---|---|
| **Rule** | *n* separate non-signalling encounters ("three strikes") | one continuous or cumulative period of silence past some duration is *itself* the trigger |
| **State required** | a counter that **survives disengagement and re-encounter** — the hard requirement | **no counter**: only continuous or integrated exposure |
| **Where state lives** | must persist in the effector cell (or the niche) between encounters | can be purely kinetic, within a single engagement |
| **Engineering cost** | higher — needs durable, resettable memory | lower — a timer/integrator is a simpler circuit |

**Why this is genuinely useful rather than a restatement: the arms come apart, and in named conditions.**
They make **different predictions** exactly when (a) **encounters are sparse** — a timer keyed on
continuous exposure never fires if contacts are brief and widely spaced, whereas a counter still
accumulates; and (b) **the same silent cell is met by different effector cells** — a per-cell counter never
reaches threshold because each effector starts at zero, whereas cumulative dwell time across the population
does accumulate on the *target*. **These are the discriminating experiments. Design the simulation around
them.**

**Where to start, and why it may already be solved at a shorter timescale than the owner's framing
assumes:** established timing behaviour in immune surveillance — **kinetic proofreading**, **serial
engagement and dwell times**, **NK immune-synapse duration**. Arm B may already exist as real biology at
the seconds-to-minutes scale, in which case the open question is not "does a timer exist" but "can its
threshold be retuned, and does anything integrate it over hours-to-days". **Establish the native timescale
before assuming a new mechanism is needed.**

### The specificity problem — FIRST-CLASS, not an appendix (owner addition, 2026-12-19)

The owner raises this himself and it is to be treated as a **co-equal part of the lead**. **Any rule keyed
on silence or slowness fires on quiescent and slow-cycling normal tissue.** Healthy cells that naturally
divide slowly meet the same criterion, and we do not want them killed:

- **stem-cell niches** · **hepatocytes** · **neurons** · **memory lymphocytes**
- normal tissue that is **legitimately MHC-low**, including **immune-privileged sites**

So the question is **not only whether the mechanism can exist, but whether it can discriminate at all.**
A perfectly functioning three-strikes or timeout rule that cannot tell a silent tumour from a silent
hepatocyte is not a therapeutic lead — it is a description of autoimmunity.

**What the night must produce on this, concretely:**
1. **The second signal / coincidence requirement** that separates a silent tumour from a silent healthy
   cell. Candidates to assess (not a conclusion): stress-ligand co-presentation (MICA/B, ULBP) as an
   AND-gate on top of missing-self; proliferation or metabolic markers; neoantigen or DAMP context;
   tissue-restricted licensing; a local-niche permission signal. **An AND-gate is the shape of the answer
   if there is one** — silence alone is necessary but must not be sufficient.
2. **The expected false-positive burden on normal tissue**, stated explicitly — which tissues, roughly what
   magnitude, and whether it is survivable. A number or a range with its basis, not "there may be toxicity".
3. **An honest verdict.** "No discriminator exists" is a **publishable finding and a legitimate output.**

> **Note this is a kill criterion in its own right, for BOTH arms simultaneously** — not a caveat attached
> to one of them. If silence cannot be distinguished from benign quiescence, then Arm A and Arm B both fail
> together regardless of how elegantly either counts or waits, and regardless of what the licensing
> literature says. **Report it as the result, not as a limitation paragraph at the end.**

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
4. **Run the two arms against each other** on the discriminating conditions named above — sparse encounters,
   and the same silent target met by *different* effector cells. Ask the two questions the owner poses
   explicitly: **which, if either, does the biology actually implement**, and **which is more tractable to
   engineer**? These can have different answers, and that would itself be the finding.
5. **Settle the specificity question (K3) before — not after — concluding anything about either arm.** If
   K3 fires, steps 1–4 are moot and the honest report is "both arms fail on discrimination". Do not
   sequence this last, where it becomes a limitations paragraph.
6. **Then** push the in-silico work as far as computation allows under mandate item 3, with a calibrated
   confidence **per arm** rather than one figure for the lead as a whole.

### Kill criterion — stated before the run, per mandate

**K0 — primary (unchanged, applies to Arm A).** The lead dies if (a) the literature shows NK/T surveillance
decisions are **memoryless with respect to non-signalling encounters** — each encounter evaluated
independently with no persistent state — AND (b) no engineered substrate could plausibly hold such a count
in a deliverable cell product. **Either half alone wounds it:** (a) alone kills the *natural-mechanism*
claim and leaves only the engineered branch; (b) alone kills the *engineering* claim and leaves a
descriptive biology finding with no intervention.

**K1 — the misapplied-premise path (unchanged).** If the tumour's evasion is dominated by a mechanism where
counting is irrelevant — e.g. the watchdog **never engages at all** rather than engaging-and-disengaging —
then the "repeated encounter" premise is wrong and the whole frame is misapplied, however good the counting
biology turns out to be.

**K2 — Arm B specific (new).** Arm B dies if no integrator over silence exists *or can exist* above the
synapse timescale — i.e. if dwell-time sensing is real but strictly **local and non-persisting** (resets
completely on disengagement, integrating nothing beyond a single contact), and no engineered circuit could
extend it. Note the asymmetry worth testing for: **K2 firing does not kill Arm A, and K0 firing does not
kill Arm B.** That is the point of running them against each other.

**K3 — the specificity path, and it kills BOTH arms at once (new, co-equal).** If **silence or slowness
cannot be distinguished from benign quiescence** — if no second signal or coincidence requirement separates
a silent tumour cell from a silent hepatocyte, neuron, stem cell or memory lymphocyte, or from legitimately
MHC-low immune-privileged tissue — then **Arm A and Arm B both fail together**, regardless of how elegantly
either counts or waits, and regardless of what the licensing literature says. **This is a kill criterion,
not a caveat: report it as the result.**

**Neither arm reaches `OWNER-READY` on one night**, however clean the discrimination looks.

### Honest pre-registration
It is entirely possible this resolves to **"the mechanism is known not to exist in the form described, and
cannot be engineered usefully"**. That is an acceptable and valuable outcome and must be reported as such —
**not softened into a forward hypothesis to keep the lead alive.** It is also possible the answer is
"untestable in silico", in which case say that rather than running a simulation that cannot bear on it.
**Do not promote to `OWNER-READY` on one night** regardless of how clean the result looks.

*Register maintained under the standing mandate in `.claude/agents/orchestrator.md`. Research simulation
only — not medical advice.*
