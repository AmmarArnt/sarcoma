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

*Register maintained under the standing mandate in `.claude/agents/orchestrator.md`. Research simulation
only — not medical advice.*
