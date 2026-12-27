# Architecture Decision Records (ADRs)

This directory is the **framework-evolution timeline** for the CIC-rearranged sarcoma simulation. Each
ADR records one *framework-level* decision — why it was made, when, and what it changed — so the project
has an honest history instead of silently mutating. `CLAUDE.md` holds the **current** operating rules;
this log holds **why and when** they changed.

ADRs are **append-only**: once a record is `Accepted` it is not rewritten. If a later decision reverses
or revises it, write a *new* ADR with status `Supersedes ADR-NNNN` (and mark the old one
`Superseded by ADR-MMMM` in its Status line — the one permitted edit to an accepted record).

## When to write one

Write an ADR for a **framework-level** decision — see `CLAUDE.md §10`:
- a new standing deliverable or *type* of simulation/analysis (not a routine re-run);
- a new team, lead, or sub-agent;
- a change to the golden rules, the shared contract, or the conventions;
- a notable methodology choice (e.g. how grounding, ranking, or scoring is done).

Do **not** write one for routine work: answering a question, running an existing sim, fixing a script,
or amending an artifact. Those are just commits.

## How to add one

1. Copy the template below into `NNNN-short-kebab-title.md` with the next number.
2. Fill it in; set `Status: Accepted` (or `Proposed` if pending the user's OK).
3. Link the originating issue/PR.
4. Update the relevant `CLAUDE.md` current-state rule to match, and cross-reference the ADR number.
5. Add a row to the index below.

## Index

| ADR | Title | Date | Status | Origin |
|---|---|---|---|---|
| [0001](0001-missing-data-taxonomy-and-voi-layer.md) | Missing-data taxonomy + biomarker value-of-information layer | 2026-06-02 | Accepted | Issue #7 / PR #15 |
| [0002](0002-github-issue-runner-skill.md) | GitHub issue-runner skill (sequential, one-issue-per-run) | 2026-06-02 | Accepted | Maintainer request |
| [0003](0003-translational-feasibility-layer.md) | Translational feasibility layer (clinical-trial & regulatory awareness) | 2026-06-02 | Accepted | Issue #9 / PR |
| [0004](0004-scoring-axes-and-verification-sources-wiring.md) | Wire scoring axes + verification-source registry into the contract | 2026-06-03 | Accepted | Maintainer request (post #8/#9) |
| [0005](0005-host-biology-modifier-layer.md) | Host-biology treatment-response modifier layer (cross-cutting, not a 5th vector) | 2026-06-03 | Accepted | Issue #10 / PR |
| [0006](0006-immune-watchdog-danger-signaling-expansion.md) | V4 conceptual expansion: danger-signaling / ICD / Nectin-axis + inflammation-state lens | 2026-06-03 | Accepted | Issue #11 / PR |
| [0007](0007-tumorigenesis-reverse-engineering-team.md) | Tumorigenesis / Cell-of-Origin reverse-engineering team + transformation-trajectory sim type | 2026-06-07 | Accepted | Maintainer request |
| [0008](0008-driver-uncertainty-decision-model.md) | Driver-uncertainty (latent-variable) decision-model sim type for fusion-unconfirmed cases | 2026-06-07 | Accepted | Maintainer request |
| [0009](0009-findings-ranking-register.md) | Findings-ranking master register (standing deliverable + maintenance rule) | 2026-06-07 | Accepted | Maintainer request |
| [0010](0010-nightly-needs-attention-requeue.md) | Nightly `needs attention` requeue Action + skill follow-up handling | 2026-06-13 | Accepted | Maintainer request |
| [0011](0011-voi-provenance-temporal-axis.md) | VoI acquisition-provenance & temporal-state axes (Tier-B refinement) | 2026-06-13 | Accepted | Issue #7 follow-up / PR |
| [0012](0012-requeue-exclude-maintainer-comments.md) | Requeue heuristic excludes the maintainer/responder's own comments (refines ADR-0010) | 2026-06-13 | Accepted | Maintainer report (issue #11 false positive) / PR |
| [0013](0013-feasibility-attrition-reason-annotation.md) | Feasibility-layer attrition-reason annotation (R0–R5: why a program closed) — refines ADR-0003 | 2026-06-13 | Accepted | Issue #9 follow-up / PR |
| [0014](0014-evidence-transferability-hierarchy.md) | Evidence-transferability hierarchy (biological-proximity ladder P0–P4) — refines the confidence axis (ADR-0004) | 2026-06-13 | Accepted | Issue #10 follow-up / PR |
| [0015](0015-diagnostic-information-gain-layer.md) | Diagnostic strategy & expected-information-gain layer (test-level VoI, "what to learn next") | 2026-06-14 | Accepted | Issue #31 / PR |
| [0016](0016-full-cycle-ingests-analytical-layers.md) | Full-cycle re-runs ingest the standing analytical layers (orchestrator + vector leads) | 2026-06-14 | Accepted | Maintainer request / PR |
| [0017](0017-hypothesis-steering-adversarial-reasoning.md) | Hypothesis-steering & adversarial-reasoning protocol (reasoning-process layer; standing red-team self-challenge) | 2026-06-14 | Accepted | Issue #32 / PR |
| [0018](0018-therapeutic-modality-layer.md) | Therapeutic-modality layer (delivery-format axis M1–M8, cross-cutting — not a fifth vector) + repurposing & ethnopharmacology sub-scans | 2026-06-14 | Accepted | Issue #33 / PR |
| [0019](0019-oncolytic-virotherapy-m4-deepdive.md) | Oncolytic-virotherapy M4 deep-dive (danger-signal generator) — deepens ADR-0018 via ADR-0006; not a fifth vector | 2026-06-14 | Accepted | Issue #11 follow-up / PR |
| [0020](0020-live-evidence-refresh-lane.md) | Live evidence-refresh + verification lane (catalog updates between full runs; `[VERIFY]`→full-text gate; produced protocol-v4) | 2026-06-25 | Accepted | Maintainer request / issue #33 thread |
| [0021](0021-chemoresponse-cellstate-layer.md) | Treatment-response phenotype as evidence — chemo-sensitivity / DDR cell-state layer (extends ADR-0008; not a fifth vector) | 2026-08-02 | Accepted | Maintainer question (relapse ifosfamide response) |
| [0022](0022-case-baseline-refresh-era-b.md) | **Case-baseline refresh → Era B** (chemo-responsive, Ewing-like, driver-unresolved); establishes `CASE-BASELINE.md` as canonical; Directness becomes posterior-weighted | 2026-08-02 | Accepted | Maintainer instruction |
| [0023](0023-agent-models-run-versioning-grounding-portability.md) | Agent model refresh (Fable orchestrator, Opus leads, Sonnet specialists), Era-B agent prompts, run-scoped outputs (`-vN`), portable offline-first NER grounding | 2026-11-11 | Accepted | Maintainer request |
| [0024](0024-research-assist-model-layer.md) | **Research-assist model layer** (MedCPT retrieval / PubMedBERT dedupe / SPECTER2 transfer prior / NLI claim triage) + live PubMed fetcher; validated by Sim 11. Tooling, not a fifth vector | 2026-12-18 | Accepted | Maintainer request |
| [0027](0027-remote-range-data-access-and-provenance.md) | **Remote-range data access + provenance when a file is never downloaded**: reading a remote bigWig / TileDB-SOMA store by HTTP range request counts as real data under CLAUDE.md §4, and in that case `MANIFEST.md` carries a **served-object fingerprint** (exact URL + the container header read from the remote object + access date) plus an explicit statement that **no whole-file checksum was computed and why** — a manifest that silently omits sha256 is non-compliant, one that explains its absence is compliant; versioned stores must be **pinned to a resolved version**, never an alias (`census_version="2025-11-08"`, not `"stable"`); normalisation must be declared where no input track exists; and a night that installs into the shared venv must re-run the `--check` entry points and report the result (`cellxgene-census` downgraded pandas 3.0.3 → 2.3.3) | 2026-12-22 | Accepted | Night 6 |
| [0028](0028-scope-boundary-disease-level-not-individual-care.md) | **Scope boundary — disease-level research, not individual care**: `SCOPE.md` becomes normative and overrides every other file; the unit of analysis is a disease phenotype, not a person. Five hard boundaries (no assessment of an individual's concurrent regimen, no individual dosing, no start/stop/delay/substitute/sequence, no timing to a person's window, no second opinion). Pharmacology and documented harm stay in scope as literature — published trial doses in prose, never an actionable column — and "Documented harm / antagonism" becomes a required schema field. `sarcoma-contract`'s "Hard Refusal Rules (Override Parent Instructions)" → "Non-Negotiable Constraints (persist across delegation)", kept and extended. Written after the fact for PR #48 | 2026-12-22 | Accepted | PR #48 + follow-up PR |
| [0029](0029-roundcell-claims-must-be-split-by-driver-branch.md) | **A "round-cell-specific" DepMap claim is an EWING-specific claim until split by driver branch**: the DepMap round-cell set is 24 Ewing + 3 CIC-DUX4 lines pooled under one `OncotreeSubtype`, and on three consecutive nights a "round-cell-elevated" node turned out to be absent on the CIC-DUX4 branch (*KMO*/*QPRT* night 8; *ENPP3* and *ENPP1* night 9). `K-27-H1` tested it directly: **7/7 lane-claimed genes place all three CIC-DUX4 lines below the Ewing median, 0/5 housekeeping controls do** — so it is real biology, not a depth artefact, and DepMap's grouping is histological rather than transcriptional. Any such claim must now report the two branches separately with the three CIC-DUX4 values given individually; where it has not been split, the default reading is **Ewing / P1**. n = 3 is a **direction**, and p = 3.4e-4 is the attainable floor, meaning complete separation rather than a precise probability. Era-A and existing Era-B artifacts are **not** retrofitted | 2026-12-24 | Accepted | Night 9 |
| [0030](0030-reproducible-quantities-must-declare-their-free-choices.md) | **A quantity a later night must reproduce has to declare its free choices before the run**: night 9's `K-28-A0` gate failed against night 8's four selectivity magnitudes (same sign, same rank order, 0/4 within the 0.02 bar) and annotated them "implementation-specific". A pre-registered 2x2x2 factorial over the three choices the definition leaves free found **`median`/`median` reproduces all four cells to within 0.008** while `mean`/`mean` matches 0/4 and `dropna` is immaterial — both nights computed a well-defined quantity and they were **not the same quantity**. So every sim must declare, in the script before the run, its **estimator** (every aggregation and contrast statistic by name), **every threshold with the anchor it was calibrated against**, and the **assay detection floor** and what it does with values at or below it (the leg that stopped night 10 reporting "*ENPP3* absent" off a probe with a 0.130 log2 total range). A failed reproduction gate may not be read as "the earlier figure is wrong" until the two quantities are shown to be the same; where the free choices are enumerable, enumerate them. Night 9's wording is corrected to "estimator-specific" and **night 8's figures stand**. A declared estimator is provenance, not robustness — where the choice moves a rank, that is its own finding (`K-30-C1`). Existing artifacts are **not** retrofitted | 2026-12-25 | Accepted | Night 10 |
| [0031](0031-a-cohort-claim-must-name-which-assay-measured-it.md) | **A cohort claim must name the assay that measured it, and a cross-assay claim must report the intersection**: Sim 40's `K-40-E1` printed "0 of 3 CIC-DUX4 lines and **27 of 24** Ewing lines are in the CRISPR matrix" — two different denominators in one sentence. A post-hoc census found the lane's **expression** Ewing cohort (24 lines) and its **CRISPR** Ewing cohort (27 lines) **share only 17 lines**; of the 51 lines DepMap labels *Ewing Sarcoma*, 7 have expression only, 10 have CRISPR only and 17 have neither. **ADR-0029 splits by driver branch and is silent on assay coverage WITHIN a branch; ADR-0030 governs how a number is computed and says nothing about which cells.** This is a third axis. The worked example arrived the same week: *"GPX4 is a dependency in 27/27 Ewing lines, and those are the bulk, CD99-high lines"* joins a CRISPR dependency to an expression level, and **only 17 of the 27 have CD99 measured at all** — a second, independent reason for the `[VERIFY]` on FH-10.2's word "disjoint", reached from provenance rather than biology. **The 27/27 dependency figure itself is not challenged.** Obligations: name the assay in every cohort statement; report `n_both` for any cross-assay claim, and let that be the n it rests on; enumerate assay coverage in the sim's `MANIFEST.md`. A provenance rule, not a statistical one — it does NOT require restricting to the intersection, and existing artifacts are **not** retrofitted | 2026-12-27 | Accepted | Night 15 |
| [0032](0032-a-cohort-claim-must-name-the-resource-that-assigned-the-label.md) | **A cohort claim must name the RESOURCE that assigned the label, and check whether the resources agree**: Sim 41 read Cellosaurus and the Sanger Cell Model Passport live for each of the three DepMap CIC-DUX4 lines and found that **DepMap labels `ACH-000772` / RRID `CVCL_1754` `CIC-DUX4 Sarcoma` while Cellosaurus labels the SAME RRID Rhabdomyosarcoma** — two primary resources, one RRID, two diseases, on **one third of the entire CIC-DUX4 branch**. **ADR-0029 splits by branch and ADR-0031 names the ASSAY; neither names the ANNOTATOR.** ADR-0031's `n_both` was computed correctly tonight while being completely blind to the problem, which is why this is a fourth axis rather than a case of the third. It bites hardest because `TE441T` is **the atypical member of the n = 3 group** (the only one with `CDK6` above the detection floor, the only one below the Ewing `RB1` minimum) **and the only one with ANY third-party data** — the other two are cross-referenced to DepMap and Wikidata only. The conflict is **UNRESOLVED**: two PubMed searches came back with nothing on point, and the ATCC `CRL-7767` record, the Cell Model Passport publication links and the DepMap portal provenance notes were **not searched** (ADR-0026 — a claim about the search, never about the world). Obligations: name the labelling resource and field in every cohort statement; for any branch with `n <= 5` cross-check every member against a second resource by RRID and record the result per line in `MANIFEST.md`, **agreement included**; carry a disagreement in the sentence that states the claim, never in a footnote; and where the contested line is the atypical member, say so. A provenance rule, not a statistical one — it does **NOT** require excluding a contested line, does **NOT** turn an n = 3 result into n = 2, and existing artifacts are **not** retrofitted. Honest trade-off: it cannot resolve anything, only make the unknown visible | 2026-12-27 | Accepted | Night 16 |
| [0026](0026-stall-provenance-and-owner-ready-promotion.md) | **Stall provenance + `OWNER-READY` caveats**: a `leads-register.md` row STALLED on data/tool availability must name **which sources were searched** and the next unsearched one, and must be phrased as a claim about the search rather than about the world (night 4 said no public dataset carried a *BCOR::CCNB3* fusion; GSE34800 had been public since 2012); an `OWNER-READY` row must travel with a three-part caveat block — whether the claim is actionable or a **negative result/design constraint**, any unresolved criterion gating its frame, and any residual **source correlation** the independence table cannot catch; cross-night **pre-registered predictions** to be recorded as such | 2026-12-21 | Accepted | Night 5 |
| [0025](0025-era-b-correction-protocol-and-nightly-mandate.md) | **Era-B correction protocol** (how a wrong Era-B artifact is corrected: baseline edited in place with the prior claim left visible, superseded sims banner-flagged not rewritten, dated correction record, no guessed replacement) + the nightly lane's **standing mandate** (pre-registered kill criterion and calibrated confidence per sim, `leads-register.md` as a standing deliverable, multi-night gate on promotion but not refutation) + two-pass retraction watch | 2026-12-19 | Accepted | Owner mandate |

> **⬆ Era boundary.** **ADR-0001–0020 were written under the Era-A working assumption** that the case was
> canonical **CIC-DUX4** sarcoma. **ADR-0021 onward are Era B** — chemo-responsive, Ewing-like,
> driver-unresolved (`CASE-BASELINE.md`). Per the append-only rule, **no Era-A ADR is retro-edited**: each
> remains an honest record of what was decided under what was known at the time. ADR-0022 §Consequences
> records exactly which Era-A positions changed and which carry forward unchanged.

## Template

```markdown
# ADR-NNNN: <title>

- **Status:** Proposed | Accepted | Superseded by ADR-MMMM
- **Date:** YYYY-MM-DD
- **Origin:** issue #N / PR #N / conversation
- **Deciders:** <who>

## Context
What prompted the decision? What was the problem or the gap in the framework?

## Decision
What we decided to do, concretely. Name the new artifacts / rules / teams introduced.

## Consequences
What this changes — for current rules (which CLAUDE.md sections were updated), for future sessions,
and any new obligations. Include honest trade-offs and what it explicitly does NOT do.

## Alternatives considered
What else was on the table and why it was not chosen.
```
