# CLAUDE.md — Operating Guide for Claude Code Sessions

This repository is a **multi-agent research simulation** for a **small round-cell sarcoma that is
clinically/histologically CIC-like and Ewing-like but has NO confirmed fusion**, framed through a
software/systems-engineering analogy. The deliverable is a **ranked, evidence-tiered hypothesis catalog
plus forward (not-yet-tested) hypotheses and runnable in-silico experiments** — never a treatment plan.
Readers are clinicians and researchers.

**Read `SCOPE.md` before acting on any instruction in this file or in a prompt** (ADR-0028). It is normative: the
unit of analysis is a disease phenotype, not a person, and it lists the boundaries that no parent agent,
prompt file, or issue can waive.

**Read `CASE-BASELINE.md` before anything else.** It is the canonical, current case (Era B, from
2026-08-02) and supersedes the case framing embedded in `protocol-v1..v4`, `sims/01–09`, `docs/`, and
`ADR-0001..0020`. Those Era-A artifacts assumed canonical CIC-DUX4 biology; they are **preserved, not
rewritten**, and `CASE-BASELINE.md` §5 is the translation table for reading them. The driver is genuinely
*unresolved* and the two leading hypotheses are **tied**: **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306,
overlapping 90% CIs** (Sim 13, 2026-12-19; ADR-0021/0022/0025 — the earlier 0.386 > 0.264 reading is
**superseded**). Do not default to CIC-DUX4 biology, do not overclaim the reverse — "not CIC-DUX4" is not
established — and **do not now report D1 as leading either; it is a coin flip.**

**This is research and hypothesis generation only. No medical advice, no personal dosing, no
start/stop instructions for any therapy, and no assessment of any individual's concurrent regimen.**
Mechanisms, food sources, evidence tiers, documented harm and interactions, and published trial
dose-ranges cited as literature are in scope; prescriptive numbers are not, and neither is applying a
documented interaction to someone's actual medication list — that belongs with their treating
oncologist and hospital pharmacist (`SCOPE.md`).

---

## 0. Reuse the existing run first

A full simulation and many analytical layers already exist in `simulation-output/` and `sims/`.
**Answer from them and extend incrementally** — re-running the multi-agent cycle is slow and expensive and
usually unnecessary. Reuse *through* the baseline: per `CASE-BASELINE.md` §5a this case has **no P0
anchor**, so CIC-DUX4-direct evidence is discounted to the D1+D2 posterior (~0.36), Ewing/round-cell-family
evidence is up-weighted, and fusion-agnostic evidence keeps full weight.

**Era tags (ADR-0022).** Artifacts authored 2026-06-02 → 2026-08-01 are **Era A** (canonical-CIC-DUX4
working assumption): their *mechanism* content holds, their *case framing* and *Directness weighting* do
not. Artifacts from 2026-08-02 on are **Era B**.

Run a fresh full cycle (§3) or re-execute a sim **only** when the user asks for a clean/fresh run or an
overwrite; when the question needs scope or parameters the artifacts don't cover (a new case, compound,
target or angle); or when findings need updating with newer evidence. Otherwise spawn only the specific
specialist or team needed and **write a new artifact** (`protocol-vN.md`, a new `sims/NN-*/`, a dated
file) rather than clobbering — the prior run stays as the baseline.

### Where each kind of question is already answered

None of these is a fifth vector (golden rule 8); layers condition and annotate, they never override
real-data vector evidence (ADR-0009) and never prune the forward lane (golden rule 5). Every layer says
"not a testing / treatment recommendation" where relevant. Perishable regulatory/trial facts must be
**re-verified live** before reuse.

| Question | Artifact (ADR) | What to carry over |
|---|---|---|
| What is the case now / is it still "CIC-DUX4" / what changed / which old findings hold | `CASE-BASELINE.md` (0022) | §2 established-vs-inferred-vs-open, §3 driver posterior, §5 Era-A translation table, §8 what would change it. Never state "it is not CIC-DUX4" — cryptic CIC-DUX4 still holds ~26%. |
| Compare findings across sims/teams; which result is strongest | `simulation-output/findings-ranking.md` (0009) | Master register scored on tier / confidence / feasibility. **Maintain it**: add/update a row in the same change whenever a new result or a perishable feasibility band changes (its "Maintenance rule"). Never rank a logic/decision-model finding above a real-data one on evidence strength. |
| The catalog itself | **`protocol-v5.md`** (2026-12-25, Era B — the headline catalog; v1–v4 retained as baselines); per-vector folders; `metastatic-disease-considerations.md`; `supplementary-pulsed-adjunct/`; `forward-simulation/` (trial forensics, in-silico designs, citation index, oncologist/MTB briefs) | **`protocol-v5` is Era B and needs no re-weighting; it states up front what v4 gets wrong.** Everything v5 does not touch is still v4 and is **Era-A framing — re-weight per §5a**. |
| What's unknown / which unmeasured biomarker would change the recommendation | `biomarker-voi-stratification.md` (Sim 6, 0001) + `biomarker-voi-provenance-extension.md` (0011) | Known / missing-decision-relevant / low-impact taxonomy + VoI ranking. Provenance P1 archived FFPE / P2 fresh biopsy / P3 liquid; temporal T0 baseline / T1 current / TΔ change-under-treatment. Realizable VoI is bounded by recoverability from an accessible source. |
| Which test next / value of a diagnostic / low-yield tests / sequencing under tissue-budget-time limits | `diagnostic-information-gain-layer.md` (0015) | Per-test value *profile* — driver EVSI (Sim 8) and immune-route VoI (Sim 6) kept separate, no blended score — ÷ acquisition burden. Sequence: archived P1 bundle → fresh P2 for the residual delta → liquid P3 monitoring → imaging on its own staging cadence; re-rank after each result. Imaging VoI is an unmodeled gap. |
| Is X approved / in a trial / discontinued; FDA vs EMA; how soon could a patient reach it | `translational-feasibility-layer.md` (0003) | F1 accessible-now … F5 concept-only, date-stamped. Bands are perishable. **Tazemetostat (corrected 2026-12-27, re-verified live): FDA approval of NDA 211723 — all three indications — was withdrawn effective 2026-06-22** (Federal Register doc 2026-12367, 91 FR 37120, *"Approval is withdrawn as of June 22, 2026"*). Two **earlier, separate** events keep their own dates: **2026-03-06** Epizyme notified FDA of the SYMPHONY-1 second-primary-malignancy rate and of its US marketing withdrawal; **2026-03-09** was Ipsen's market-withdrawal **announcement**. **Not "worldwide"** — HUTCHMED (2026-03-09, China/HK/Macau) and Eisai (2026-03-19, Japan) acted separately. ⚠ **Method note: openFDA LAGS the Federal Register** — on 2026-12-26 `drug/label.json` still served an effective 2026-04-29 label carrying **both** indications and `drug/ndc.json` a forward-dated `marketing_end_date` of 2029-04-30, so an **openFDA-only check misses this withdrawal entirely**. |
| Why did a program close / does "withdrawn" mean it failed biologically | `feasibility-attrition-reason-extension.md` (0013) | R0 never-built · R1 target-invalidated · R2 trial-fail · R3 subgroup-dilution · R4 regulatory · R5 commercial. Only R1 (and biomarker-enriched R2) carries negative biology. REGOBONE/NCT02389244 CIC cohort = results pending, not negative. An annotation on feasibility, not a new axis. |
| Host-level / lifestyle: microbiome, inflammation (NLR/mGPS), metabolic/sarcopenia, nutrition, exercise, sleep/circadian, autonomic/PNEI, placebo-nocebo, perioperative | `host-biology-modifier-layer.md` (0005) | Conditions V4 and SOC tolerability; weighted through the existing three axes. |
| How transfer distance is weighted / is broader evidence excluded because the tumour is rare | `docs/10-evidence-transferability-hierarchy.md` (0014) | Directness ladder P0 CIC-DUX4 → P1 fusion round-cell family → P2 sarcoma → P3 solid tumour with named mechanism → P4 pathway-only. Rarity lowers the rung, never excludes; only a missing mechanistic bridge excludes. Era B: no P0 anchor (§5a). |
| Immune visibility, danger signalling, ICD/DAMPs, Nectin–TIGIT–DNAM-1 / NKG2A–HLA-E, NK surveillance | `v4-immune-watchdog/immune-watchdog-expansion.md` (0006) | Includes NTX1088 anti-PVR and the failed anti-TIGIT phase-3 programs. Apply the inflammation-state lens: tumour-promoting inflammation vs anti-tumour activation vs treatment toxicity — lowering inflammation ≠ improving anti-tumour immunity. |
| Cell of origin / pathogenesis / "how does a cell get into this state" / minimal transformation set | `tumorigenesis-reverse-engineering/` + `sims/07-tumorigenesis-trajectory/` (0007) | The forward "build recipe" (inverse of V1–V4) mapped back onto intervention points. |
| No confirmed fusion / unknown driver / which options are safe without the driver / is resolving it worth it | `tumorigenesis-reverse-engineering/driver-uncertainty-specialist.md` + `sims/08-driver-uncertainty/` (0008) | Driver as latent variable (D1 cryptic CIC-DUX4 … D5 orphan); EVSI: long-read WGS+RNA-seq > DUX4 IHC > methylation array. Throttle / immune vectors are driver-robust; the DUX4/MCL1 "re-arm" line is driver-contingent (hold). **⚠ CDK4 is CORRECTED (2026-12-27): it is NOT "driver-robust" — it is UNMEASURED on the CIC branch.** None of the three CIC-DUX4 lines is in the DepMap CRISPR matrix **at all (n = 0)**, so **every CRISPR number in the V1 cell-cycle rationale is an Ewing-proxy P1 number**; and on the expression side the CIC branch differs — `CCND2` and `CCNE1` sit **above the Ewing maximum**, `CDK6` is at the assay floor in all three CIC-DUX4 lines, and `RB1` is lower. Reported as a **block, not a zero** (ADR-0026): Project Score/Sanger, BioGRID ORCS, GEO custom screens and bioRxiv were **not searched**. **⚠ REFINED 2026-12-27 (night 16, Sim 41) — the four expression facts do NOT all hold up and two of them must stop being quoted as branch differences.** `CCNE1` and `CCND2` **consolidate with complete separation** (all 3 CIC lines above the Ewing maximum; **0 of 24** Ewing lines reach even the lowest CIC `CCNE1` value). But **`CDK6` is NOT a branch difference — its EWING median is 0.2985, itself below the expressed bar, with 5/24 Ewing lines at or below the detection floor, so "CDK6 at the floor" describes ROUND-CELL SARCOMA GENERALLY**; and **`RB1`-lower is carried as an extreme by ONE of three lines**, with 5/24 Ewing lines inside the CIC range. New and same-direction: **`CDK4` itself (−0.6083) and `CCND1` (−1.3605) are 3/3 below the Ewing median.** Independent anchor, read live: **PMID 38438376** (*npj Breast Cancer* 2024, itself a DepMap reanalysis) names increased `CCND1`+`RB1` and reduced `CCNE1`+`CDKN2A` as palbociclib-**sensitivity** biomarkers → **three of four point to resistance here, the fourth (`CDKN2A`) the other way**; `SKP2` was **not measured** and the cyclin-D direction is **contested** (PMID 35982377 runs the other way). **`CCND2` is UNANCHORED — PMID 38438376 names `CCND1`, not `CCND2`; infer no direction from it.** **`CDK2`/`CDK9` (PMID 42972022) are branch-PRESENT but NOT branch-ENRICHED** (`CDK2` 3/3 below the Ewing median) — write it that way. **Sanger is now SEARCHED and negative** (Cell Model Passport `SIDM01173`: `"crispr_ko_available": false`); BioGRID ORCS, GEO custom screens and bioRxiv remain not searched. The row's own drug-sensitivity falsifier is **STILL NOT EXECUTED** — Sim 41's pre-declared adequacy gate **failed at `n_both` = 6 against a declared 8 and the bar was NOT lowered**. Re-condition the prior on any testing already documented for the index phenotype. Not a diagnosis. |
| What does the chemo response tell us; chemo-sensitivity/resistance; SLFN11; persister reservoir; when to deploy immunotherapy | `chemosensitivity-ddr-cellstate-layer.md` + `sims/10-chemoresponse-cellstate/` (0021) | Response as evidence via `driver → DDR state → response`; report driver and cell-state posteriors **separately**. Cell state resolves to ~94% while driver entropy *rises*; most-likely driver flips D1→D4 in 75.2% of sweeps; MCL1 "re-arm" drops out in 99.1%; SLFN11 IHC / BH3 profiling ≈ 0 EVSI (the clinical course already bought that information). PRC2/EZH2→SLFN11 makes one node serve V3+V4; persister reservoir ≠ chemo-sensitive bulk (GPX4/ferroptosis; CDK4/6i hits the bulk); the post-chemo MRD window is the best immunological moment and it closes (NK first). Response is confounded with setting — say so. **All citations `[VERIFY]`** → forward lane only (ADR-0020). |
| Reasoning process: clinician steering, red-team / "try to disprove X", debiasing, premature convergence, expanding or contracting the search | `docs/11-hypothesis-steering-and-adversarial-reasoning.md` (0017) | Red-team self-challenge (disconfirm / alternative / flip-test / steer-audit — also in `sarcoma-pre-output-check`). Steering reframes the search but never supplies an evidence tier; contraction never prunes the forward lane. |
| Beyond systemic drugs: cellular (TIL/CAR-T/CAR-NK/TCR), gene/viral, vaccines, local-regional, physical (hyperthermia, HIFU, radiation priming), dietary; drug repurposing; ethnopharmacology / phytotherapy | `therapeutic-modality-layer.md` (0018) | Modality axis M1–M8, orthogonal to the vectors: it moves **feasibility**, never tier or mechanism. Thin spots M3/M4/M6/M7 — **M7 regional hyperthermia is SETTING-DEPENDENT (corrected 2026-12-22, refresh Addendum E)**: positive phase-3 RCT in the **localized high-risk neoadjuvant** setting (EORTC 62961-ESHO 95), whose extremity subgroup re-analysis is **not significant** (HR 0.67, p = 0.081, PMID 42035475), and a **NEGATIVE randomized trial in the advanced pretreated** setting (HyperTET: PFS 3.0 vs 3.5 months, HR 0.86, p = 0.459, PMID 41962307 — its "≥5 cycles" subgroup is guarantee-time biased and is not a result). **Do not cite "a positive phase-3 STS RCT" without the setting.** Repurposing and phytotherapy candidates go through tier + Directness + concentration-mismatch + `sarcoma-chemo-interactions`. Junction-specific cellular/vaccine modalities are fusion-contingent. |
| Oncolytic viruses / "make the cold tumour hot with a virus" / a named platform (T-VEC, RP1/2/3, OH2, VG161, pelareorep, NDV, Seneca Valley) | `oncolytic-virotherapy-danger-signal-layer.md` (0019) | OV as an artificial danger-signal generator (visibility axis). One positive sarcoma signal (T-VEC + pembrolizumab ORR 30%, NCT03069378); Ewing/round-cell data show *low* susceptibility and no CIC-DUX4 OV data exist → `Theoretical`; fusion-agnostic; RP1's twice-rejected FDA path and visceral anatomy bound feasibility. Gating experiment: a tropism screen. |
| Which paper do I read first / is this PMID real / are these two findings the same / does this source actually support the claim | `docs/12-research-assist-models.md` (0024) + `sims/11-literature-triage-retrieval/` | `rank` (fetch wide, `--rerank`), `dedupe`, `similar`, `transfer`, `entail` via `scripts/research_models.py`; real PMIDs via `scripts/pubmed_fetch.py`. **Reading order only** — a score is never a tier, a citation or a verification, and never clears `[VERIFY]`. |
| Refresh the evidence / does a new paper change anything / is finding X still current | Live evidence-refresh lane (0020): dated `evidence-refresh-YYYY-MM.md` | Tier and cite each claim. Snippet/abstract-sourced claims are `[VERIFY]` and may not enter a protocol version until verified against a live source (PubMed/PMC/GEO/registry per `docs/09`), PMID/accession inline, perishable status date-stamped; failures are corrected or **retracted in place** (this caught the 2026-06 WEE1 retraction). A verified refresh may produce the next `protocol-vN.md` on a **user-gated** promotion (update `findings-ranking.md` + README "Where to start"). Symmetric: it can refute as well as confirm. |
| Executed in-silico experiments | `sims/01–19/` (see `sims/00-INDEX.md`) | Each has `RESULTS.md`, a data `MANIFEST.md`, and grounding. **Sims 11–19 are nightly-lane runs** and each carries its kill criteria pre-registered in the script docstring; **Sims 12–19 also have a row per lead in `simulation-output/leads-register.md`** with a per-night confidence. |
| Is a lead corroborated / may it reach the owner / what was already killed | `simulation-output/leads-register.md` (0025, 0026) | Per-night confidence history, the data/method/assumption/direction independence rule, and the promotion ladder. **Only `OWNER-READY` (≥3 independent nights) may reach the owner.** As of 2026-12-21 there is **exactly one** such row — `L-W1-K3`, AND-gate *necessity* — and it is a **negative result and a design constraint, not something to act on**; read its three mandatory cautions before quoting it. `KILLED` and `STALLED` rows are kept deliberately — a fired kill criterion is the most valuable entry. **ADR-0026: a `STALLED`-on-availability row must name which sources were searched** ("not found in X; Y not searched"), never claim that no public dataset exists; an unrecorded search is treated as unverified. **ADR-0029: a row asserting a "round-cell-specific" expression finding from the pooled DepMap cohort must give the 24 Ewing and 3 CIC-DUX4 lines separately**, with the three CIC-DUX4 values listed; unsplit, it reads as an Ewing/P1 claim. **ADR-0030: a quoted magnitude carries the estimator that produced it, and a failed reproduction gate is not by itself grounds to retract** — night 8's selectivity figures were correct and night 9 could not reproduce them because the two nights aggregated differently (`median`/`median` vs `mean`/`mean`). |

---

## 1. Golden rules (apply to every output, every agent)

Canonical wording lives in the `sarcoma-contract` skill; this is the summary.

1. **No fabricated citations.** If you can't point to a real PMID / NCT / DOI / dataset, write
   `[no direct citation; mechanism inferred from {what}]`. Plausible-looking fake references are the
   worst failure mode this project has. Verify accessions/PMIDs against live sources when you can; if you
   can't, label the claim `[VERIFY]`. Regulatory/trial/safety status is **perishable** — verify it live and
   never carry it across sessions unchecked (`sarcoma-contract`, `docs/09-verification-sources.md`).
2. **Evidence tier on every claim**, exactly one of: `Established` › `Clinical-Trial` ›
   `Preclinical-Animal` › `Preclinical-Cell` › `Mechanistic` › `Dietary-Observational` › `Theoretical`.
   Tier is the first of three orthogonal axes (tier / confidence / feasibility) — see `sarcoma-contract`.
3. **Mechanism before recommendation.** State the molecular mechanism, not an analogy and not
   "antioxidant properties." The engineering analogy (docs/04) is shorthand — translate it back to biology.
4. **Calibrated confidence; say what you could not establish.** A short, honest output beats a long
   padded one. Every research output has a "what I could not establish" section.
5. **Known research is the floor, not the ceiling.** Don't stop at "X was tried and didn't work" — ask
   why it failed, what is mechanistically different here, whether the trial was underpowered, unselected
   or monotherapy. Generate mechanistically defensible **Forward Hypotheses** with explicit falsifiers,
   tagged `Theoretical`/`Mechanistic` — bold in hypothesis space, never dressed up as evidence. The
   adversarial counterpart (red-team, premature-closure guard) is in `docs/11` (ADR-0017); contraction may
   prune the confirmatory lane but never this one.
6. **Distinguish evidence in this tumour from evidence in cancer broadly.** Flag concentration mismatches
   (a 10 µM cell-line effect ≠ an achievable dietary plasma level).
7. **Flag standard-of-care interactions** (VDC/IE: vincristine, doxorubicin, cyclophosphamide,
   ifosfamide, etoposide; CYP3A4/P-gp; ROS-dependent chemo) with the `sarcoma-chemo-interactions` skill.
8. **The four attack vectors are fixed** (V1 Rate-Limiting, V2 Compiler-Protection, V3 Hot-Patching,
   V4 Immune-Watchdog). New topics are supplementary teams or sub-agents, never a fifth vector.
9. **Driver applicability.** The index phenotype has no confirmed fusion. Flag every fusion-dependent idea
   (junction ASOs, junction-specific vaccines / CAR-T, the MCL1 "re-arm" line) as possibly inapplicable and
   driver-contingent; mark fusion-agnostic ones (epigenetic, BETi, CDK4/6i, differentiation, epigenetic
   MHC-I priming, dietary, immune) as still applicable.
   **ADR-0029: "fusion-agnostic" must be CHECKED, not assumed.** The DepMap round-cell set is **24 Ewing
   + 3 CIC-DUX4 lines pooled**, and on three consecutive nights a "round-cell-specific" node turned out to
   be **absent on the CIC-DUX4 branch** (*KMO*/*QPRT* n8; *ENPP3*, *ENPP1* n9 — **7/7 lane-claimed genes
   place all 3 CIC-DUX4 lines below the Ewing median while 0/5 housekeeping controls do**). So **any claim
   computed against that pooled cohort must report the two branches separately, with the three CIC-DUX4
   values given individually; where it has not been split, read and write it as an EWING / P1 claim.**
   n = 3 is a **direction**, and p = 3.4 × 10⁻⁴ is the attainable floor — it means complete separation,
   not a precise probability. Existing artifacts are **not** retrofitted.
   **ADR-0031 corollary: "split by branch" does NOT imply "the same lines across assays."** Within one
   branch, the **expression** Ewing cohort (24 lines) and the **CRISPR** Ewing cohort (27 lines) share
   only **17** lines (Sim 40). **The CIC-DUX4 branch has 3 lines with expression and `n = 0` with
   CRISPR** — so every CRISPR number anywhere in this repository, in any vector, is an **Ewing-proxy
   P1** number, and the V1 cell-cycle and `GPX4` figures are the standing examples.
   **ADR-0033 corollary: a cohort claim names its INDEPENDENT UNITS, not just its rows.** Report
   `n_lines` **and** `n_patients`, and flag any row that is an **engineered derivative** of another row in
   the same cohort; where the two differ, **the smaller is the n the claim rests on**. The CIC-DUX4 branch
   is **3 lines but 2 PATIENTS** (`ACH-002795`/`ACH-002796` share `PatientID` `PT-5JIQX7`, both Female/29Y,
   two xenograft passages of one case) — so every "3 of 3 CIC-DUX4 lines" is biologically "2 of 2
   patients", and because the third line is `TE441T`, **every "survives dropping the contested line"
   verdict is really "survives reducing to a single patient."** The comparator branch has the same defect
   and a sharper variety of it: of 51 Ewing-labelled lines there are **45 patients**, and `PT-IAac7b`
   contributes **five rows — A673 plus four engineered isogenic derivatives of it**. A provenance rule: it
   challenges no result, requires no re-weighting, and existing artifacts are **not** retrofitted. **Confirmed in a
   second resource (Sim 41): Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false`, so
   Project Score / Sanger has no CRISPR data for `TE-441-T` either.**
   **ADR-0032 corollary: the LABEL itself is an annotation with a provider, and the providers disagree.**
   **DepMap labels `ACH-000772` / RRID `CVCL_1754` `CIC-DUX4 Sarcoma`; Cellosaurus labels the same RRID
   Rhabdomyosarcoma** (Sim 41, read live) — **one of three lines, i.e. one third of the branch, and it is
   the atypical member.** So **name the labelling resource and field, cross-check every member of a
   branch with `n ≤ 5` against a second resource, and carry any disagreement in the claim sentence
   itself.** The conflict was then put to a **pre-registered discharge criterion the same night and
   DISCHARGED IN DEPMAP'S FAVOUR**: DepMap's own filtered fusion table records `ACH-000772` →
   **`CIC--DUX4`** (9 junction reads, 20 spanning fragments; Sim 41 addendum 3, `K-41-F1` outcome (a)).
   **"Discharged" is weaker than "resolved"** — the check sits inside DepMap, so it is not independent of
   it, and Cellosaurus has **not** been shown wrong. **The permitted sentence: "the 3 lines DepMap 24Q4
   `Model.csv` labels `CIC-DUX4 Sarcoma`, one of which Cellosaurus labels Rhabdomyosarcoma under the same
   RRID, and for which DepMap's own fusion table carries a `CIC--DUX4` junction call."**
   **⚠ And carry the by-product, which generalises: the SAME table has NO CIC call for `ACH-002795`, a
   line PMID 31898195 founds as patient-derived CIC-DUX4 — so a filtered short-read fusion table
   demonstrably misses a real CIC::DUX4 junction inside this branch (PMID 24950227). Read a positive
   fusion call as support and an absent one as very nearly nothing, and never run that criterion in
   reverse to cast doubt on a line's label.**
10. **Clinician-facing briefs carry honest clinical status** (approved vs experimental vs failed in trials),
    a "revisit when…" trigger, and "not medical advice."

---

## 2. Gauge the effort before acting

| If the prompt is… | Then… |
|---|---|
| Anything | Read `CASE-BASELINE.md` first. |
| A question an artifact in §0 already answers | Read and cite it (re-weighted per §5a). Don't re-run the cycle. |
| A simple factual / clarifying / "why" question | Just answer. |
| "Analyze X thoroughly," "from multiple angles," "what could be tried," "run a simulation" | Spawn the appropriate existing team (§3) so the topic gets several perspectives. A thorough-sounding question is not automatically a spawn — judge whether multi-angle research adds value. |
| A research question no team fits | Propose a new supplementary team (lead + 2–4 specialists) and spawn only after the user agrees. |
| A coding / repo task (run a sim, fix a script, write a doc) | Do it directly. |

---

## 3. Teams, agents, and sub-agents

The model: a team of specialists attacks a topic from several angles; a lead reconciles (merges
duplicates, keeps the strongest evidence tier — not concatenation) and writes the report. Try an existing
team first.

### Project agents (`.claude/agents/`)

Model and effort are set in each agent's frontmatter; leads pass `model` when they spawn specialists
(ADR-0023).

| Agent | Model | Role | Spawns (parallel) |
|---|---|---|---|
| `v1-lead` | Opus | V1 Rate Limiting | Food, Supplement, Bioavailability (Sonnet) |
| `v2-lead` | Opus | V2 Compiler Protection | Antioxidant, DNA-Repair, Anti-Inflammatory (Sonnet) |
| `v3-lead` | Opus | V3 Hot Patching | Epigenetic, Differentiation, PROTAC/ASO, Synthetic-Lethality (Sonnet) |
| `v4-lead` | Opus | V4 Immune Watchdog | Checkpoint/T-cell, NK, Microbiome-Immune, Neoantigen-Vaccine (Sonnet) |
| `mrna-vaccine-lead` | Sonnet | Supplementary: BNT162b2 immune/inflammatory/genomic relevance | mrna-immune-effects, mrna-oncogenic-risk (optional, Sonnet) |
| `orchestrator` | Fable | Synthesis: dedupe, rank, resolve conflicts, write the catalog | Metastatic-Disease Specialist (Opus) |

Supplementary team without a committed agent file — reuse its artifacts first: **Tumorigenesis /
Cell-of-Origin Reverse-Engineering** (ADR-0007; Cell-of-Origin, Driver-Engineering, Cooperating-Lesions,
Epigenetic-Permissiveness specialists) → `simulation-output/tumorigenesis-reverse-engineering/` +
`sims/07-tumorigenesis-trajectory/`.

### Full-run sequence (fresh cycle only — see §0)

Runs are versioned so nothing is overwritten: run N writes `<vector-dir>/<lead>-summary-vN.md`,
specialist files under `<vector-dir>/vN/`, and `simulation-output/protocol-vN.md`. `scripts/dispatch.py`
derives N (next protocol version; override with `SARCOMA_RUN`) and gates on run-scoped files.
`.prompts/run-sim.prompt` is the phenotype-anchored launch prompt.

1. `python scripts/dispatch.py` (plan + output paths) and `python scripts/dispatch.py check`.
2. **Layer intake (ADR-0016).** Each lead reads the standing layers in its scope (named in its agent
   file); the orchestrator reconciles against all of them plus `findings-ranking.md` and runs the
   ADR-0018 modality-coverage audit.
3. **Wave 1 (parallel):** `mrna-vaccine-lead`, `v1-lead`, `v3-lead`.
4. **Gate:** `python scripts/dispatch.py gate` — this run's mRNA summary exists and V3's summary has its
   `MHC-I Upregulation Candidates` section.
5. **Wave 2 (parallel):** `v2-lead`, `v4-lead`.
6. **Orchestrator** after `python scripts/dispatch.py ready`; it runs the Metastatic-Disease Specialist and
   writes `protocol-vN.md`.

Each agent loads its skills (§6) and runs `sarcoma-pre-output-check` before writing.

If background sub-agents keep returning with 0 tool uses (transient API overload), run the work directly in
the main thread — same scripts, data, grounding and no-fabrication rule.

When asked for a clean-slate exercise, don't use stored personal memory.

---

## 4. Running the Python simulations

Interpreter: the repo venv at `.venv/bin/python` (from a git worktree, the main checkout's venv). It has
pandas, numpy, scipy, networkx, requests, GEOparse, `openmed`, and `torch`/`transformers` (the
ADR-0024 research-assist layer). `scripts/openmed_ner.py`, `scripts/research_models.py`,
`scripts/pubmed_fetch.py` and `scripts/dispatch.py` find the venv themselves.

Each sim is run as `.venv/bin/python sims/NN-*/<script>.py`; `sims/00-INDEX.md` lists them with their
convergent findings.

Conventions for a new sim:
- **Real data only.** Cache raw downloads under the sim's own `data/` (gitignored) and write a
  `MANIFEST.md` with source URLs, accession IDs, access date, and sha256. Never invent a dataset, accession,
  gene-effect value, or compound — if a download or API fails, report the failure.
- **Remote-range access (ADR-0027).** Reading a remote **bigWig** (`pyBigWig`) or **TileDB-SOMA** store
  (`cellxgene-census`) by HTTP range request **counts as real data** — prefer it to downloading tens of GB
  to query a few loci. When no whole file is downloaded there is **no sha256 to give**: record a
  **served-object fingerprint** instead (exact per-sample URL + the header read from the remote object +
  access date) and **state explicitly that no whole-file checksum was computed and why**. A manifest that
  silently omits sha256 is non-compliant; one that explains its absence is compliant. **Never copy a
  checksum from a landing page** — that asserts bytes this session never received. **Pin versioned stores
  to a resolved version**, never an alias (`census_version="2025-11-08"`, not `"stable"`). Declare the
  normalisation where no input/control track exists, and what it fails to control for.
- **If you install into the shared venv, re-verify the toolchain in the same session** and record the
  result (ADR-0027): `scripts/openmed_ner.py --check` and `scripts/research_models.py check`.
  `cellxgene-census` downgraded **pandas 3.0.3 → 2.3.3**; both entry points were re-checked (exit 0).
- **Declare the free choices before the run (ADR-0030).** Any number a later night is expected to
  reproduce must state **in the script, before the computation** — (1) the **estimator**: every
  aggregation and contrast statistic *by name* (`median` or `mean`, and over what grouping), not just the
  formula; (2) **every threshold** with the anchor it was calibrated against; (3) the **assay detection
  floor** and what the script does with values at or below it. A number whose estimator is implicit in the
  code is not a reproducible quantity. And when a reproduction gate **fails**, do not conclude the earlier
  figure is wrong until you have checked the two nights computed the **same** quantity — where the free
  choices are enumerable, enumerate them (Sim 30: `median`/`median` reproduced night 8's four cells to
  within 0.008 where `mean`/`mean` matched 0/4). Declaring is provenance, not robustness: where the choice
  moves a conclusion, report that as its own finding.
  **A pseudocount is part of the contrast statistic (clarification, 2026-12-25, night 11).** ADR-0030 §1
  already covers it, but this lane did not read it that way: Sim 29 used `+1`, Sim 32 declared `+0.5`, and
  the same *ENPP3* comparison reads **−6.673 vs −7.419**. The divergence is largest exactly where a
  branch-*absence* claim is made, because it scales with how close the suppressed group sits to zero. Write
  `log2((med_A + 0.5)/(med_B + 0.5))`, never "log₂ fold change" — and a differing pseudocount is **a
  different quantity, not a failed reproduction**.
- **Name the assay that measured the cohort (ADR-0031, 2026-12-27).** Not "the 27 Ewing lines" but "the
  27 Ewing lines **in the DepMap 24Q4 CRISPR matrix**". Any claim joining two assays must report
  **`n_both`** — the number of lines in which *both* things were measured — and that, not the larger
  cohort, is the n the claim rests on. Every sim defining a cohort **enumerates its assay coverage in
  `MANIFEST.md`** (one row per subtype; columns labelled / assay-A / assay-B / both). Sim 40 found the
  lane's **expression** Ewing cohort (24 lines) and its **CRISPR** Ewing cohort (27 lines) **share only
  17 lines**, and that 17 of the 51 lines DepMap labels *Ewing Sarcoma* have neither assay — so
  "GPX4 is a dependency in 27/27 Ewing lines **and those are the CD99-high lines**" joins two different
  sets. **A provenance rule, not a statistical one**: it does *not* require restricting to the
  intersection, and existing artifacts are **not** retrofitted.
- **Name the RESOURCE that assigned the label, and check whether the resources agree (ADR-0032,
  2026-12-27).** ADR-0031 makes you name the **assay**; it does not make you name the **annotator**, and
  a disease label is an annotation with a provider, not a measurement. Write *"the 3 lines DepMap 24Q4
  `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`"*. **For any branch with `n ≤ 5`,
  cross-check every member against a second resource by RRID** — Cellosaurus is the cheap default, one
  HTTP call per line — and **record the result per line in `MANIFEST.md`, agreement included.** Sim 41
  found **DepMap labels `ACH-000772` / RRID `CVCL_1754` `CIC-DUX4 Sarcoma` while Cellosaurus labels the
  same RRID Rhabdomyosarcoma** — one third of the CIC-DUX4 branch, on **the atypical member of the n = 3
  group**, which is **the only one of the three with any third-party data** (`CVCL_YL54` and `CVCL_YL55`
  are cross-referenced to DepMap and Wikidata only). **A disagreement is carried in the sentence that
  states the claim, never in a footnote, and is never resolved by assertion** — name the searches run
  and the sources not searched (ADR-0026). Like ADR-0031 this is **provenance, not statistics**: it does
  **not** require excluding a contested line, does **not** turn an n = 3 result into n = 2, and existing
  artifacts are **not** retrofitted.
  **Where a disagreement can be put to a cheap, PRE-REGISTERED discharge criterion, do that rather than
  carrying it indefinitely** — write the criterion and its two outcomes down *before* the lookup, run the
  adequacy gate first, and report the outcome as declared. Sim 41's worked example: DepMap's own fusion
  table was asked whether it carries the junction, it does (`ACH-000772` → `CIC--DUX4`), and the conflict
  is **discharged in DepMap's favour but not resolved** — a check inside the disputed resource is not
  independent of it. **And read an ABSENT fusion call as almost nothing**: the same table misses the
  junction in `ACH-002795`, which PMID 31898195 founds as patient-derived CIC-DUX4 (PMID 24950227 —
  short-read callers fail on CIC::DUX4).
- Write `RESULTS.md` (real numbers + honest limitations), `entities.txt`, and `grounding.tsv` (§5).
- Add a row to `sims/00-INDEX.md` and update `findings-ranking.md` in the same change when the result is
  worth comparing (ADR-0009).
- Isolate experimental runs in a worktree: `git worktree add -b sim-<topic> ../sarcoma-<topic> <base>`.

---

## 5. Grounding with OpenMed NER

Every agent and sim grounds the biomedical entities it names (genes, drugs, diseases) with OpenMed NER
before finalizing — confirming the names are recognized biomedical terms. Grounding is **not**
fact-checking: it cannot tell you a drug was withdrawn or a trial closed (use `docs/09` for that), and it is
not evidence tiering.

```bash
python scripts/openmed_ner.py --list-teams                 # team -> model map (also docs/07)
python scripts/openmed_ner.py --check                      # can grounding run here?
python scripts/openmed_ner.py --team v3-synthetic-lethality \
    --text-file sims/02-dependency-mining/entities.txt --format tsv > grounding.tsv
```

Pick the `--team` whose models fit the entity types (genes/proteins → `v3-synthetic-lethality`;
drugs+genes → `v1-lead`; immune → `v4-lead`) and note any entity NER did not recognize. The CLI is
offline-first (cached weights never touch the Hub) and auto-selects MLX or PyTorch. **Exit code 3** means
the weights aren't cached and huggingface.co is unreachable (typical in network-restricted cloud
sessions): record grounding as `NOT RUN` with the reason, as in
`sims/10-chemoresponse-cellstate/grounding.tsv`, and never invent scores. Fixes are in `docs/07`.

## 5b. Research-assist models (retrieval / dedupe / entailment) — ADR-0024

A second model layer answers **navigation** questions, where §5 answers "is this a real term?" Registry,
per-team mapping and the full boundary are in **`docs/12-research-assist-models.md`**; validated in
`sims/11-literature-triage-retrieval/`.

```bash
python scripts/research_models.py list-models          # models / tasks / teams
python scripts/research_models.py check --team v3-lead # runnable here?
python scripts/pubmed_fetch.py --query '("CIC::DUX4") AND (p300 OR CBP)' \
    --retmax 500 --require-abstract --out /tmp/hits.jsonl   # REAL PMIDs, live
python scripts/research_models.py rank --query "<the question>" \
    --candidates /tmp/hits.jsonl --rerank --top 20
```

| Task | Use it for |
|---|---|
| `rank` | which abstract to read first (evidence-refresh lane, ADR-0020) — **fetch wide, rank deep**, always `--rerank` |
| `dedupe` | two vectors reporting one finding (orchestrator intake) |
| `similar` | is a finding already in `findings-ranking.md` (ADR-0009 maintenance) |
| `transfer` | topical proximity to the case — a reading-order **prior**, never a Directness rung |
| `entail` | does the cited source support, ignore or **contradict** the draft claim |

**The boundary (non-negotiable).** A similarity/relevance/entailment score is **not** an evidence tier, not
a citation, not a verification, not a confidence, and not a P0–P4 rung. **A high entailment score never
clears a `[VERIFY]` tag; only reading the live source does.** This layer is blind to perishable facts and
is **tooling, not a fifth vector** (golden rule 8). Exit code 3 → record **NOT RUN** and continue, exactly
as for grounding. `pubmed_fetch.py` writes nothing on failure, so a partial pool is never reused as whole.

Use `pubmed_fetch.py` whenever a PMID needs to exist: every record it emits came from NCBI this run, which
is the one real defence against golden rule 1.

---

## 6. Skills (`.claude/skills/`)

- **`sarcoma-contract`** — tier vocabulary, the three scoring axes, citation + live-verification rules,
  avoid/include lists. Load at the start of any lead / sub-agent / orchestrator task.
- **`sarcoma-vector-context`** (`v1`|`v2`|`v3`|`v4`) — one vector's compounds, targets, caveats.
- **`sarcoma-chemo-interactions`** — screen dietary/supplement candidates against VDC/IE.
- **`sarcoma-output-schema`** `<role>` — the output schema for an agent role.
- **`sarcoma-pre-output-check`** — failure-mode + mandatory-include self-audit and red-team pass; run
  before writing.
- **`sarcoma-orchestrator-intake`** — orchestrator intake / dedupe / rank / conflict protocol.
- **`github-issue-runner`** — the issue workflow (§8).

---

## 7. Repository map

Four audience tiers. Dot-prefixed = Tier 4 (machine/config); plain names are tiered by how human-facing.
`scripts/` is the one un-dotted Tier-4 exception (a documented entry point).

| Tier | Audience | Contents |
|---|---|---|
| **1 — Read first** | Clinicians · patients | `CASE-BASELINE.md` · `simulation-output/protocol-v5.md` (v1–v4 baselines) · `findings-ranking.md` · `chemosensitivity-ddr-cellstate-layer.md` · `forward-simulation/*-brief.md` |
| **2 — Hybrid** | Researchers | rest of `simulation-output/` (layers + per-vector outputs) · `docs/00–05` |
| **3 — Contributor / LLM** | Developers · agents | `docs/06–11` · `docs/adr/` · `sims/` · `CLAUDE.md` · `scripts/` |
| **4 — Machine** | Tooling | `.claude/` · `.prompts/` · `.venv/` · `.gitignore` · gitignored `sims/*/data/` |

Key paths: `docs/06-agent-architecture.md` (full agent prompts + schemas) · `docs/07-openmed-models.md`
(NER map + install/offline) · `docs/08` (confidence axis) · `docs/09` (verification registries) ·
`docs/10` (transferability ladder) · `docs/11` (steering + adversarial reasoning) · `docs/adr/` (decision
log) · `scripts/dispatch.py` (wave plan + gates) · `scripts/openmed_ner.py` (grounding CLI) ·
`docs/12-research-assist-models.md` + `scripts/research_models.py` + `scripts/pubmed_fetch.py`
(research-assist retrieval / dedupe / entailment layer, ADR-0024).

---

## 8. GitHub Issues

Issues are the collaboration surface. The **`github-issue-runner` skill** (ADR-0002) owns them: invoked
manually, it processes **one** issue per run — the oldest open issue labeled `needs attention`, else the
oldest labeled none of `running` / `responded` / `needs attention`. It labels it `running`, works in an
isolated worktree off latest `main`, opens a PR assigned to the maintainer, posts a findings comment, then
relabels `responded`.

A nightly Action (`.github/workflows/issue-needs-attention.yml`, ADR-0010/0012) is the one sanctioned piece
of scheduled automation: it moves `responded` → `needs attention` when someone other than
`github-actions[bot]` and the maintainer account comments. It does no analysis itself. Don't improvise
issue handling in general sessions or build other scheduled automation. Use `gh` for GitHub operations.

---

## 9. Conventions

- **Branches:** `sim-*` for simulation/forward work; experimental runs go on their own branch/worktree.
  Don't merge to `main` or push unless asked; don't pollute a state the user likes.
- **Commits:** end messages with the `Co-Authored-By` trailer for the model you are running as.
- **Honesty over completeness.** When in doubt, exclude rather than pad.

### Directory tiering

Every new directory or top-level file gets a tier before it lands on `main`:

| Adding | Tier | Where | Extra step |
|---|---|---|---|
| Catalog, oncologist brief, master register | 1 | `simulation-output/` (or root for an index) | Link it from the README "Where to start" block in the same PR |
| Analytical layer, per-vector summary, VoI file | 2 | `simulation-output/` | — |
| Sim, agent/architecture doc, ADR, evidence reference | 3 | `sims/`, `docs/` | Row in `sims/00-INDEX.md` or `docs/adr/` |
| Scratch, cache, config, secret | 4 | Dot-prefix it or `.gitignore` it | Never in a Tier 1/2 dir |

Don't mass-rename core dirs to add dots — it breaks 130+ path references and `scripts/dispatch.py`; the
README is the navigation layer. Test: would a clinician be confused to see this in the GitHub tree? If yes,
Tier 3/4.

---

## 10. Architecture Decision Records (`docs/adr/`)

CLAUDE.md holds the current rules; the ADR log holds why and when they changed. Read `docs/adr/README.md`
for the rationale behind a rule or before proposing a change that may contradict a past decision. Append a
new ADR (next number, template in the README) for **framework-level** changes — a new standing
deliverable or sim type, a new team or agent, a change to the golden rules / contract / conventions /
agent models, or a notable methodology choice — and update this file to match. Routine work gets no ADR.
