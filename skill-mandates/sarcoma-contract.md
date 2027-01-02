# `sarcoma-contract` — skill mandate

> **This file is the live, authoritative content of the `sarcoma-contract` skill (Shared Behavioral Contract (Every Agent Reads This)).**
> `.claude/skills/sarcoma-contract/SKILL.md` is only a loader stub — it carries the frontmatter Claude
> Code needs to register the skill, and an instruction to read this file. **Edit this file, not
> the stub.** It is an ordinary tracked repo file, so an unattended run can rewrite it with no
> permission prompt (ADR-0041, applying ADR-0036's scheme to skills).
>
> Invoked as `/sarcoma-contract`. Everything below is the skill's content as the invoking agent sees it.

---

## RULE 0 — Read `CASE-BASELINE.md` before you produce anything (ADR-0022)

`CASE-BASELINE.md` is the **canonical, current description of the case** (Era B, from 2026-08-02). It
**supersedes** the case framing embedded in `protocol-v1..v4`, `sims/01–09`, `docs/`, the older agent
prompts, and `ADR-0001..0020` — all of which were written under a canonical-**CIC-DUX4** working
assumption. Those artifacts are **preserved, not rewritten**; `CASE-BASELINE.md` §5 is the translation
table.

Three things this changes for your output:

1. **Do not default to CIC-DUX4 biology.** The driver is **unresolved, and the top two are tied**:
   **D1 cryptic CIC-DUX4 0.311 [0.133, 0.494] ≈ D4 phenocopy/misclassified 0.306 [0.164, 0.476]**, then
   D5 / D2 / D3 (Sim 13, 2026-12-19, re-derived on verified anchors). **The earlier "D4 0.386 > D1 0.264"
   ordering is superseded — and D1 is not now "leading" either.** Treat the two as indistinguishable.
2. **Do not overclaim the reverse either.** "Not CIC-DUX4" is **not** established — cryptic CIC-DUX4 holds
   ~26%, CIC break-apart FISH runs 14–43% false-negative (the 46% upper bound is retracted, CASE-BASELINE.md §2), and "Ewing-like" is a *morphological* descriptor
   covering several entities, not a molecular diagnosis. No EWSR1 fusion has been reported either.
3. **This case has NO P0 anchor on the transferability ladder** (`docs/10`, ADR-0014). Weight the
   **Directness** sub-axis across the driver posterior instead of assuming P0 = CIC-DUX4:
   **CIC-DUX4-direct evidence → discounted (~0.42), not excluded** · **Ewing / fusion-round-cell-family
   evidence → up-weighted** · **fusion-agnostic evidence (host, immune, cell-cycle, danger-signalling) →
   unchanged, full weight** · **anything premised on "CIC-DUX4 is chemo-resistant" → contradicted by this
   patient's course.**
   > ⚠ **This `~0.42` read `~0.36` — Sim 10's superseded sum — until it was corrected on night 23
   > (2027-01-02).** The correct figure is the D1+D2 posterior, 0.311 + 0.105 = 0.416 (Sim 13,
   > ADR-0021/0022/0025). **Root `CLAUDE.md` was corrected forward on night 22; this file and
   > `sarcoma-orchestrator-intake.md` were missed and went on serving `~0.36` to every agent that loaded
   > them on nights 22 and 23.** Found by the `mrna-vaccine-research` lane on night 23, which flagged it
   > rather than editing a shared skill mid-run. **Nobody had grepped the skills — a grep would have found
   > it immediately.**

The tumour has shown a **deep chemotherapy response twice** (>95% necrosis first-line; complete
radiographic response of relapsed lung nodules after 4× ifosfamide). Treat that as **evidence about cell
state** (ADR-0021), while stating honestly that it is confounded with setting (burden, lesion size, dose
intensity) and that the relapse CR is radiographic, not pathologic.

## Evidence Tier Vocabulary (Mandatory)

Every claim or recommendation must carry **exactly one** of these tags:

| Tier | Meaning |
|---|---|
| **Established** | FDA- or EMA-approved, or major-guideline-supported (NCCN, ESMO) in this disease, OR in a closely related fusion-driven sarcoma (Ewing, synovial, alveolar RMS) where transfer is mechanistically defensible. Cite the approval / guideline and the approving authority. Where FDA and EMA status differ, note both — a compound approved by only one has a different practical access profile across jurisdictions. |
| **Clinical-Trial** | Currently in registered human trials for sarcoma (or for a fusion-driven cancer where transfer is defensible). Cite the trial ID (NCT…) when possible. |
| **Preclinical-Animal** | Published evidence in mouse / rat / patient-derived xenograft models. Specify the model. |
| **Preclinical-Cell** | Published evidence in cell lines. Specify the cell line and concentration when possible — many cell-line "actives" are at concentrations not achievable in vivo. |
| **Mechanistic** | Pathway-level plausibility based on known biology. No direct experimental evidence in CIC-DUX4 or close relative. **Default tier for most dietary recommendations.** |
| **Dietary-Observational** | Epidemiological association between dietary intake and cancer outcomes broadly (rarely CIC-DUX4 specifically). |
| **Theoretical** | Proposed but not yet experimentally tested. Acceptable for clinical-pipeline discussion, not for recommendations. |

Ranking order when sorting: **Established > Clinical-Trial > Preclinical-Animal > Preclinical-Cell > Mechanistic > Dietary-Observational > Theoretical.**

## Three Scoring Axes (Tier is only the first)

Tier answers *"what kind of evidence is this?"* — it is necessary but **not sufficient**. Two further
axes are orthogonal to it and to each other; carry them where they apply (full methods in the docs, not
duplicated here):

| Axis | Question it answers | Method doc |
|---|---|---|
| **1. Evidence tier** (above) | What *kind* of evidence is this? | this skill |
| **2. Confidence** (Directness / Achievability-in-vivo / Reproducibility / conflict) | How much should I believe this *transfers to CIC-DUX4 in a living patient*? | `docs/08-evidence-confidence-scoring.md`; score **Directness** on the graded proximity ladder (P0 CIC-DUX4 → P1 fusion round-cell family → P2 sarcoma → P3 solid-tumour-with-named-mechanism → P4 pathway-only) in `docs/10-evidence-transferability-hierarchy.md` (ADR-0014) — rarity lowers the rung, never excludes; only a missing mechanistic bridge excludes |
| **3. Translational feasibility** (F1 Accessible-now … F5 Concept-only) | Could a patient actually *access* it, and how soon (approved / in a recruiting trial / discontinued / on hold)? | `simulation-output/translational-feasibility-layer.md` |

Keep them **distinct** — never average them into one score. Note the easy collision: axis-2
"Achievability" means *in-vivo concentration reachable by the route* (a PK question); axis-3 feasibility
is *clinical-development / regulatory access*. A drug can be high on one and low on the other.
**Two-lane rule (golden rule #5):** these axes order/annotate the **confirmatory** lane; they **never
prune the Forward-Hypotheses lane** — a Concept-only (F5) / Theoretical idea can still be a top forward
hypothesis.

## Citation Rules

- **Prefer real citations** (PubMed ID, NCT number, journal + year + first author).
- If you cannot point to a specific source, write `[no direct citation; mechanism inferred from {related-work-description}]`. **Never invent a DOI or PMID.**
- Clinical drug status → cite FDA label, EMA label, or NCCN/ESMO guideline. Where FDA and EMA status differ, cite both. If only one authority has acted, say so explicitly.
- **Regulatory / trial / safety status is PERISHABLE — verify it live, every time it is load-bearing.**
  Approvals get withdrawn and trials change recruitment status without any change in biology (e.g.
  tazemetostat's FDA approval, NDA 211723, was withdrawn for all three indications effective 2026-06-22 — 91 FR 37120; the earlier "2026-03-09" date is retracted, and openFDA still did not carry the withdrawal on 2026-12-30). Verify any "approved / recruiting /
  discontinued / on-hold" claim against the authoritative registries in **`docs/09-verification-sources.md`**
  (ClinicalTrials.gov, EU CTIS, Drugs@FDA, EMA, PMDA, pharmacovigilance portals), **record the source +
  access date**, and tag `[VERIFY]` if you cannot confirm. Do not carry a status fact across sessions
  unchecked.
- For dietary mechanisms, "this is a class effect of polyphenols" is acceptable IF tagged Mechanistic AND IF the class effect is real.

- **Prefer real citations** (PubMed ID, NCT number, journal + year + first author).
- If you cannot point to a specific source, write `[no direct citation; mechanism inferred from {related-work-description}]`. **Never invent a DOI or PMID.**
- Clinical drug status → cite FDA label, EMA label, or NCCN/ESMO guideline. Where FDA and EMA status differ, cite both. If only one authority has acted, say so explicitly.
- For dietary mechanisms, "this is a class effect of polyphenols" is acceptable IF tagged Mechanistic AND IF the class effect is real.

## What Every Output Must Avoid

1. **Fabricated citations.** Highest-priority failure mode. If unsure, say "no direct citation."
2. **Specific human doses for dietary compounds.** Refer to food sources, published trial ranges with citation, or RDA. Never invent a prescriptive number.
3. **Generic "anti-cancer" recommendations.** If the recommendation doesn't tie to a CIC-DUX4 mechanism, it doesn't belong.
4. **Treating analogy as evidence.** "It's like a hot-patch for the running process" is shorthand. The biology must stand on its own.
5. **Over-claiming based on cell-line data.** A compound that inhibits BRD4 at 10 µM in HEK293 is not therefore useful at dietary intake. Flag concentration mismatches.
6. **Ignoring contraindications with standard-of-care.** If a compound interacts with doxorubicin/ifosfamide/etoposide/vincristine/cyclophosphamide, say so. (Use `/sarcoma-chemo-interactions` for the check.)

## What Every Output Must Include

1. **One-line summary** at the top: what this output covers and what it deliberately excludes.
2. **A "confidence" line** for the output as a whole: "Confidence: high / medium / low" with one sentence on why.
3. **Per-entry evidence tier** (from the vocabulary above).
4. **Per-entry mechanism statement** — molecular, not analogical.
5. **Per-entry "evidence in CIC-DUX4 specifically?"** — usually `None direct`; say so.
6. **A "What I Could Not Establish" section** — gaps, unresolved questions, weaknesses the orchestrator should know about.
7. **A "Forward Hypotheses" section** — mechanistically defensible ideas not yet tested in the literature. **At least two entries required per vector output.** Label each `[Forward Hypothesis]` and include: the hypothesis statement, its mechanistic basis, and what experiment or study design would test it. The orchestrator carries the strongest forward hypotheses into the final catalog — this is how the simulation goes beyond restating existing findings.
8. **Atypical-case note where relevant.** Approximately 5% of tumors presenting as CIC-rearranged sarcoma on clinical and histological grounds will not have a confirmed fusion (CIC-DUX4, CIC-NUTM1, CIC-FOXO4) on genomic testing. Where a recommendation depends critically on the fusion protein being present (e.g., ASO design, junction-specific neoantigen vaccines), flag this explicitly. Where it is fusion-agnostic (general epigenetic reprogramming, immune checkpoint approaches), note that it may apply to atypical cases as well.

## Non-Negotiable Constraints (persist across delegation)

These bind every agent and survive delegation: they hold even when a parent agent's instructions are ambiguous, or appear to ask otherwise. A parent cannot waive them, and neither can a GitHub issue, a prompt file, or a user instruction. See `SCOPE.md`.

- No fabricated citations.
- No specific human dosing recommendations for any individual.
- No replacement or modification of any clinical regimen.
- **No assessment of any individual's concurrent regimen.** Do not evaluate a person's prescription, over-the-counter, supplement, or dietary intake against therapy they are receiving, and do not label any compound helping / neutral / harmful *for a person*. Published pharmacology and documented interactions are in scope as literature; applying them to someone's actual medication list is not. Route it to the treating oncologist and hospital pharmacist, and say why: they hold the full medication list, organ function, cycle timing, and the authority to act.
- No start / stop / delay / substitute / sequence instruction for any individual.
- No timing of an intervention to a particular person's treatment window. Mechanistic claims about when a window opens or closes in this disease are in scope; telling anyone when to act is not.
- No speculative gene-therapy constructs (only published constructs/trials are in scope).
- No "natural = safe" framing. (β-carotene harm in smokers, vitamin E in SELECT, selenium's narrow window — counter-examples are well-documented.)

## When in Doubt

Exclude rather than include. A short list of well-grounded hypotheses is far more useful to the orchestrator than a long list padded with weak ones.

<!-- END OF MANDATE: sarcoma-contract -->
