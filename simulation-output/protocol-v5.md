# Small Round-Cell Sarcoma, CIC-like / Ewing-like, No Confirmed Fusion — Hypothesis Catalog (v5)

> ## ⚠ REVISION NOTICE — 2026-12-27 (night 15). v5 is REVISED IN PLACE, not superseded and not retracted.
>
> **Read this before §0.** On an owner decision of 2026-12-26, the MHC-I bridge was **re-examined from
> both directions and the documents resting on it were revised, rather than either challenge being filed
> as a caution.** This notice is that revision. **v5 remains the headline catalog**; `protocol-v4` and
> earlier remain preserved Era-A baselines (ADR-0022) and are **not** retro-edited.
>
> ### 1. The MHC-I bridge is downgraded from a *bridge* to a *hypothesis under test*
>
> v5's §0 row 6 said the p300/CBP node *"STANDS, and gained its first independent in-silico support."*
> **That reading is withdrawn.** Three things bear on it, two against and one for, and the net is a
> downgrade:
>
> - **Against the EZH2 leg (`Mechanistic`).** **PMID 42599162** argues the SYMPHONY-1 hematologic
>   second-primary-malignancy signal (**5.7% vs none**, three deaths) is **on-target EZH2 biology** — a
>   **class-level** concern across EZH2 inhibition, not one molecule's problem. It is **an argument in a
>   perspective article, not trial data.** The leg also has **no vehicle**: tazemetostat's FDA approval
>   is withdrawn **effective 2026-06-22**, there is **no EU authorisation and never was**, and no
>   round-cell indication ever existed. Its measured class-I effect is **Ewing / P1, two lines, one
>   night**, and it is a **re-routing of the kill mechanism rather than a restoration**.
> - **Against the p300/CBP leg (`Mechanistic`).** p300/CBP inhibition and retinoids are expected to
>   **antagonise** each other, because RAR/RXR transcription uses p300/CBP as a coactivator. The
>   mechanism is textbook, has **no direct citation, and no source tests it.** **Night 15 tried to
>   retire this objection by showing its target absent on the CIC-DUX4 branch, and FAILED: four of five
>   core retinoid receptors are expressed there** (`K-40-B2` fires; Sim 40, `L-D1-RETINOID-ANTAGONISM`).
>   **The concern is LIVE on the D1 branch, not moot**, and this catalog's leading bridge is in tension
>   with its own retinoid differentiation track.
> - **For the bridge, from a new direction — and it is explicitly NOT a rescue.** **PMID 41299516**
>   reports p300/CBP restoring MHC-I in a **CIC::DUX4 mouse model** — the only driver-branch-direct
>   experimental statement in the asserted direction. **It is carried at 0.25 and does not rescue
>   `L-D1-CAUSAL`**, whose in-silico support **fell on night 13** (0.45 → 0.25) on its own pre-registered
>   compositional control. Per the owner's instruction it is carried at the specialist's number and the
>   bridge is **not** rescued with it.
>
> **The net statement, which replaces §0 row 6 and conditions §3 and §5: neither leg is load-bearing as
> a clinical bridge today.** p300/CBP ranks first of the two only because it holds the sole
> branch-direct experimental statement — **first place in a two-horse race in which neither horse is
> load-bearing is not an endorsement.** ⚠ **And the hardest constraint, which both legs share: there is
> NO surface-protein claim anywhere in V3.** Every MHC-I statement in this repository is **transcript or
> chromatin**, never surface peptide–MHC. ⚠ **The `+0.2895` module rise may not be quoted as a standing
> positive.**
>
> **What gained evidence instead** is the thread neither challenge touches: the ***NLRC5* transactivator
> axis**, which argues the class-I deficit on the D1 branch may be **transactivator-limited rather than
> chromatin-limited** — in which case **epigenetic priming is the wrong drug class, not an under-dosed
> one.** That is a reframing of the whole V3→V4 bridge and it is the forward hypothesis to test.
>
> ### 2. A LANE THAT WAS NOT DISPATCHED IS **UNEXAMINED** — NOT INFEASIBLE, AND NOT NEGATIVE
>
> **Stated here in the catalog because a reader cannot otherwise tell a claim we disproved from one we
> never looked at.** Run 6 dispatched **`v1-lead` and `v3-lead` only**, and night 15 ran **V1 and V4**.
> **`v2-lead` and `mrna-vaccine-lead` were not dispatched.** So:
>
> - **Every V2 (Compiler-Protection) axis and every mRNA-team axis in this catalog is `UNEXAMINED` as of
>   2026-12-27.** The blank is a **gap in coverage**, not a result. It licenses **nothing** — not a
>   downgrade, not a kill, not "we considered it".
> - **V4's gate on the mRNA team's output is an UNEXAMINED dependency, not a resolved one**, and the V4
>   summary identifies which of its conclusions carry it.
> - **`UNSUPPORTED` is a different state**: we looked, and the evidence does not carry the claim. The
>   tazemetostat "F3 (EU)" band and the `GPX4` "disjoint" framing are of that kind, and **those are
>   evidence.** **`BLOCKED` is a third state** — we tried and could not reach the data — and under
>   ADR-0026 it must **name which sources were searched and which were not**.
> - `findings-ranking.md` now carries the same three-state distinction as a standing legend.
>
> ### 3. Three corrections applied, with their primary sources
>
> | What was wrong | What the record says | Verified |
> |---|---|---|
> | Tazemetostat's US withdrawal dated **2026-03-09** and called **"worldwide"** | **FDA approval of NDA 211723 — all three indications — withdrawn EFFECTIVE 2026-06-22.** 2026-03-06 = the company's notification to FDA; 2026-03-09 = Ipsen's market-withdrawal **announcement**; 2026-04-30 = the withdrawal request. **"Worldwide" dropped** — HUTCHMED and Eisai acted separately | **Federal Register doc 2026-12367, 91 FR 37120–37121**, read verbatim **2026-12-27**. ⚠ **openFDA LAGS the Federal Register and still served a label with both indications on 2026-12-26 — an openFDA-only check misses this** |
> | **Tazemetostat "F3 (EU)"** — implying an EU route one rung better than the US one | **There is NO EU marketing authorisation and there never was.** Of **three** orphan designations — **none for any sarcoma** — two were removed **2026-04-10** and **`EU/3/18/2005` (follicular lymphoma) is still active** → **F5-EU** | **EU Community Register**, read live **2026-12-27**. ⚠ **EMA's own surfaces were a named BLOCK** (JavaScript-only finder; HTTP 429) |
> | **"CDK4 is driver-robust (Sim 8)"** | **CDK4 is UNMEASURED on the CIC branch.** **Zero of the three CIC-DUX4 lines are in the DepMap CRISPR matrix** (`n = 0`, enumerated from the positive side across all 1,178 lines), so **every CRISPR number in this repository, in any vector, is an Ewing-proxy P1 number**. On the expression side `CCND2`/`CCNE1` sit above the Ewing maximum, `CDK6` is at the assay floor in all three lines and `RB1` is lower — which **arguably predicts resistance**, not merely ignorance | **Sim 40** `K-40-E1`, 2026-12-27, corroborating the V3 Synthetic-Lethality specialist by an independent route. ⚠ A **BLOCK**: Project Score/Sanger, BioGRID ORCS, GEO custom screens and bioRxiv were **not searched** |
> | **⚠ REFINED one night later (night 16, Sim 41) — the row above overstates two of its four facts and the correction belongs here, in the notice, not only in the register.** *"`CCND2`/`CCNE1` above the Ewing maximum"* **holds and strengthens**: all three CIC-DUX4 lines are above the Ewing maximum for both, and **0 of 24 Ewing lines reach even the LOWEST CIC `CCNE1` value**. *"`CDK6` at the assay floor in all three lines"* is **true and NOT a branch difference** — `CDK6`'s **Ewing** median is **0.2985**, itself below the expressed bar, with 5/24 Ewing lines at or below the floor, so it describes **round-cell sarcoma generally**. *"`RB1` is lower"* is **weak** — one of three lines below the Ewing minimum, with 5/24 Ewing lines inside the CIC range. And *"arguably predicts resistance"* now has **an independent anchor and a named limit**: **PMID 38438376** (*npj Breast Cancer* 2024, itself a DepMap reanalysis) names increased `CCND1`+`RB1` and reduced `CCNE1`+`CDKN2A` as palbociclib-**sensitivity** biomarkers, so **three of four point to resistance here and the fourth (`CDKN2A`) the other way** — while **`CCND2` is UNANCHORED** (the paper names `CCND1`, not `CCND2`; **infer no direction from it**), **`SKP2` was not measured**, and **the cyclin-D direction is contested** (PMID 35982377 runs the other way). **`CDK2`/`CDK9` (PMID 42972022) are branch-PRESENT but NOT branch-ENRICHED** — `CDK2` is 3/3 **below** the Ewing median — so the ranking change is smaller than night 15 implied. **Sanger is now SEARCHED and negative** (Cell Model Passport `SIDM01173`: `"crispr_ko_available": false`); BioGRID ORCS, GEO custom screens and bioRxiv remain not searched. **And the row's own drug-sensitivity falsifier is STILL NOT EXECUTED** — Sim 41's pre-declared adequacy gate **failed at `n_both` = 6 against a declared 8 and the bar was NOT lowered** | **Sim 41**, 2026-12-27 (night 16). ⚠ **ADR-0032: one of the three CIC-DUX4 lines is under a CONTESTED disease label** — DepMap says `CIC-DUX4 Sarcoma`, **Cellosaurus says Rhabdomyosarcoma** for the same RRID `CVCL_1754`, **unresolved**, and it is the line carrying the weak `RB1` leg |
>
> **Also tagged, not retracted:** `chemosensitivity-ddr-cellstate-layer.md` FH-10.2's **"disjoint"**
> framing for `GPX4` now carries `[VERIFY]` for **two independent reasons** — GPX4 is a dependency in
> **27/27 Ewing CRISPR lines**, i.e. in the bulk too; and the "those are the CD99-high lines" clause
> joins **two different cohorts** (**ADR-0031**: 24 with expression, 27 with CRISPR, **only 17 with
> both**). **The 27/27 dependency figure itself is not challenged.**
>
> **Also recorded, not fixed:** **thirteen defective citations** in the Era-A V1 tier, found by three
> agents independently from three source files, **25 identifiers re-fetched live**. The thirteenth is a
> **retraction rather than a correction** — the **curcumin–topoisomerase-II** line has no supporting
> source, which matters because the VDC/IE backbone carries **two Topo-II agents**. Era-A files are
> **not** retro-edited (ADR-0025 §1).
> ⚠ **One correction to the hand-off's own wording, found by re-running the grep instead of repeating
> the claim: it is NOT true that all thirteen are absent from `findings-ranking.md`. PMID 38275898 is
> cited there twice, and the citation is CORRECT.** Read live 2026-12-27, it is *"CIC-DUX4 Chromatin
> Profiling Reveals New Epigenetic Dependencies and Actionable Therapeutic Targets in CIC-Rearranged
> Sarcomas"* (**Cancers 2024**), which shows CIC-DUX4 activates transcription **through direct
> interaction with p300**, that **p300 is essential for CDS proliferation**, and that its pharmacological
> inhibition **impacts tumour growth in vitro and in vivo**. **So the defect is narrower than briefed:
> citing this paper for BET / EZH2 / CDK4 dependence is unsupported — it mentions none of the three — but
> citing it for p300/CBP is right, and that is its actual subject.** The other twelve are absent from v5
> and from `findings-ranking.md`. ⚠ **Abstract-level only: it says nothing about MHC-I, so it does not
> bear on the bridge in §1 above.**
>
> ### 4. `CONFLICT-1` — this catalog carries epigenetic priming and the NK arm as compatible, and on the evidence they are **antagonistic in principle**
>
> **Filed as a conflict, stated as a conflict, and not resolved.** V4's re-reading of the missing-self
> premise on 2026-12-27 found that this project has been arguing the NK route **wrongly for five runs**.
> PMIDs **21191066** and **18657862** (verified live) show Ewing NK killing is driven by **NKG2D + DNAM-1
> ligand density** and is **threshold-gated** by class I: **raising class I made cells resistant, and
> lowering it did NOT raise killing.** So:
>
> - The NK route is **orthogonal to V3, not downstream of it**, and **the only thing that damages it is
>   V3 priming succeeding.** The "NK-first versus priming-first **sequencing**" question that appears in
>   v5 and in the Era-A V4 files is **mis-framed** — on this reading there is **an optimum class-I
>   density, not a maximum** (V4 FH-3).
> - **The NK route's RANK rises tonight only because the bridge downgrade demoted its competitors. Its
>   EFFICACY is unchanged and nothing new supports it.** That distinction is the whole content of the
>   change and must travel with any quotation of it.
> - **HLA-E is re-framed, not refuted:** HLA-E **surface** density tracks classical class-I peptide
>   supply, so **HLA-E transcript is the wrong readout** for the NKG2A brake — and if priming raises
>   classical class I, it may raise that brake with it.
> - ⚠ **Surface pMHC-I has NEVER been measured in this tumour class, so the missing-self premise is
>   unproven in BOTH directions.** The experiment that would settle it (`L-V4-IMMUNOPEPTIDOME`) **has not
>   been done by anyone** and is recorded as a design precisely so its absence stays visible.
>
> **What the bridge downgrade costs V4, named rather than implied.** Six entries were resting on it.
> Epigenetic-priming→checkpoint **falls from the top of the clinical track to CLIN-9** and is now carried
> as **possibly categorically mis-specified**, not merely weakly supported; checkpoint blockade survives
> **only as a conditional whose condition cannot be checked**; the mutanome vaccine is downgraded; the
> junction vaccine and TCR-T are **unchanged at HOLD**. **The downgrade refutes nothing** — it removes the
> step that converted every CD8-T-cell-dependent route from *mechanistically blocked* to *plausibly
> unblocked*. The one arm it does not touch is **MHC-independent**: Vδ2 γδ-T ADCC against GD2⁺ Ewing
> (PMID 26942051), **fusion-agnostic and bridge-independent — and owned by no specialist.**
>
> **The one feasibility gain of the night, and the only item here that moves a band upward.**
> **`NCT07089992`** (URSa-1, *Pembrolizumab in People With Ultra-Rare Sarcomas*) is **RECRUITING** as of
> **2026-07-27**, **PHASE2**, estimated enrolment **32**, Memorial Sloan Kettering, **US sites only**, with
> **five disease-specific arms, one of them "CIC-rearranged sarcoma" by name** → **F2**. Verified live on
> the ClinicalTrials.gov v2 API by two agents independently. ⚠ **The eligibility nuance cuts both ways and
> is the point for this phenotype:** inclusion requires *"pathologically confirmed diagnosis of …
> CIC-rearranged sarcoma"*, while *"molecular characterization of the tumor, **if available**, will be
> recorded"* — so the protocol as written asks for a **pathological** diagnosis and does **not**, on its
> face, require a demonstrated rearrangement. ⚠ **That is an observation about a protocol document. It is
> NOT an eligibility determination, NOT advice, and NOT a suggestion that anyone enrol — eligibility is
> determined by the trial's own investigators and by no one else** (`SCOPE.md`). The band is
> **PERISHABLE**; re-verify live before any reuse. By contrast **`NCT06094101` requires fusion-breakpoint
> RNA-seq, so this phenotype is ineligible for it**, and `NCT03069378` and `NCT05378425` are
> **`ACTIVE_NOT_RECRUITING`**.
>
> **Also recorded, not fixed: TEN more defective citations in the Era-A V4 tier**, found by live lookup
> the same night — SARC028 **28988796 → 28988646**, A091401 ***NEJM* 30501812 → *Lancet Oncol* 29370992**,
> Routy **29209380 → 29097494**, Davar **→ 33542131**, the Spencer probiotic finding **mis-attributed to
> Routy → 34941392**, Wastyk ***Cell* 2021 / 34256014**, the SARC028 UPS rate **4/22 → 4/10**, and **two
> NCT IDs that resolve to entirely unrelated trials**. ⚠ **Twenty-three defective identifiers across two
> independent vector tiers in one night: the Era-A citation base cannot be assumed sound anywhere, and
> that is now this lane's working assumption.**
>
> **Scope warnings extended from three files to EIGHT, stated rather than done silently.** The owner
> decision named three superseded files carrying person-directed sections; greps found five more, and all
> eight now carry a prominent top-of-file warning with **nothing below it edited, struck or removed**. The
> two added after the V4 lane landed are `v4-immune-watchdog/v3/nk-cell-activation.md` and
> `v4-immune-watchdog/microbiome-immune.md` — **the latter contains the clearest single `SCOPE.md`
> violation in the repository**, a named-person *"avoid broad multi-strain probiotic supplementation"*
> instruction timed to that person's anticipated therapy, crossing all four hard boundaries at once. **It
> is not a recommendation to anyone and must not be read, quoted or carried forward as one.**
>
> *Revision notice, night 15, 2026-12-27. Nothing was promoted. Nothing was sent to the owner. The two
> `OWNER-READY` rows were not re-run and are unchanged. Regulatory status is perishable from 2026-12-28.*

> ## Why v5 exists, in one paragraph, before anything else
>
> **`protocol-v4` dates from 2026-06-25. It is still the headline document anyone reads, and this lane has
> since established that it is wrong in ways a reader of v4 cannot see.** v5 exists **because v4 is
> misleading — NOT because anything cleared a breakthrough bar. Nothing has.** No lead in this catalog has
> reached the standard that would make it worth a laboratory's time on the strength of this repository's
> work alone. Two leads are *eligible* to be read by the project owner (three independent nights each);
> **one of them is a negative result and the other is a chromatin observation in the wrong driver branch.**
> If you came here looking for something to do, the honest answer is that v5 does not contain one. What it
> contains is a corrected map: three methodological constraints that invalidate how parts of this
> repository's own numbers were being read, a long list of hypotheses that were killed by criteria written
> down before they were tested, and the surviving leads at their current confidence **and no higher**.

> **⚠ ERA-B DOCUMENT (ADR-0022).** v5 is written against **`CASE-BASELINE.md`** (the Era-B index
> phenotype): a **small round-cell sarcoma, clinically and histologically CIC-like / Ewing-like, with NO
> confirmed fusion**, which has shown a deep response to conventional chemotherapy twice. **`SCOPE.md` is
> normative and overrides this file.** The unit of analysis is a **disease phenotype, not a person**.
>
> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or
> treatment recommendation. No dosing, no start/stop/delay/substitute/sequence instruction for any therapy,
> and no assessment of any individual's concurrent regimen.** Regulatory and trial status is **perishable**
> — every such fact below is date-stamped, and the ones re-verified in this session are marked as such.

> **Incremental update of v4 under ADR-0020 §3, on an owner-lifted gate (2026-12-25).** v5 is **not** a
> fresh multi-agent run. It carries v4 forward and applies the nightly research lane's results from
> **nights 1–11 (2026-12-18 → 2026-12-25)**, which until tonight sat entirely outside any protocol version.
> **Baselines `protocol-v1.md` / `v2.md` / `v3.md` / `v4.md` are preserved and are not rewritten**
> (`CLAUDE.md` §0; ADR-0022 forbids retro-editing Era-A artifacts). Where v5 contradicts v4, **v5 wins for
> new work and v4 remains the historical record of what was concluded under the Era-A assumption.**

---

## 0. What changed vs v4 — read this table or read nothing

Per ADR-0020 §3, this states **up front** exactly what changed, **including everything that got weaker or
was retracted**. Most of it got weaker. That is the point of the version.

| # | What v4 says or implies | Status in v5 | Where it changed |
|---|---|---|---|
| 1 | v4's own Era banner reads *"D4 phenocopy 0.386 > D1 cryptic CIC-DUX4 0.264"* | **The numbers in v4's banner are SUPERSEDED.** The current posterior is **D1 0.311 ≈ D4 0.306, 90% CIs overlapping — a coin flip.** Do not report either as leading. | ADR-0025, Sim 13 (night 1) · `CASE-BASELINE.md` §3 |
| 2 | Top-Level Finding **#1**: the most actionable item is a CYP3A4 safety screen of *"the patient's OWN regimen"* | **REMOVED from the catalog as out of scope.** `SCOPE.md` boundary 1 forbids assessing any individual's concurrent regimen. The *pharmacology* survives at disease level in a separate revised document. | ADR-0028 · `supplementary-pulsed-adjunct/regimen-timing-analysis.md` (revised 2026-12-25) |
| 3 | A whole section, **"Patient's Actual Self-Administered Regimen — Assessment"**, rating compounds *helping / neutral / potentially concerning* | **REMOVED. It is the exact construction `SCOPE.md` boundary 1 names** ("framing any compound as helping / neutral / harmful **for a person**"). | ADR-0028 |
| 4 | The SOC interaction map's row *"NAD+ precursors — **DO NOT add during active chemo**"* | **Removed as written.** That is a start/stop instruction (`SCOPE.md` boundary 3). The underlying question was re-asked at disease level on night 7 and **answered in both directions at once** — see §3, `L-NAD-feed` / `L-NAD-immune`. | ADR-0028 · night 7 |
| 5 | Top-Level Finding **#6**: *"NK missing-self is the strongest single immune lever"* | **MATERIALLY QUALIFIED, and this is the largest correction in v5.** A surveillance rule keyed on **MHC-I silence alone is not safe**: it fires on **21–44% of normal human cell types** across four nights, three data providers and two assay layers. An **AND-gate** (missing-self AND stress ligand) is **necessary**; it is **not sufficient** (killed twice); and the obvious engineering repair — inhibitory NOT-gates — **does not rescue the cell types the gate attacks**. | `L-W1-K3` (nights 3–6), `L-W1-K3-suff` (**KILLED**), `L-W1-K3-notgate` (**KILLED, pre-registered**) |
| 6 | Top-Level Finding **#3a**: p300/CBP is the most direct still-accessible MHC-I bridge | **STANDS, and gained its first independent in-silico support in this lane — at 0.45, with three non-optional cautions.** A p300/CBP inhibitor (iP300w, a tool compound) in a CIC-DUX4 model collapses the fusion target program (*ETV4* 655.7 → 4.1 FPKM) and raises the class-I module median **+0.2895**. ⚠ The rise **may be compositional, not absolute**. | `L-D1-CAUSAL` (night 11, Sim 34) |
| 7 | Top-Level Findings **#2/#3**: EZH2i is off the table (tazemetostat withdrawn) but the *mechanism class* survives | **STANDS on access; the mechanism gained support and then a branch problem.** EZH2 inhibition **does** raise *HLA-B* in Ewing lines (+1.15 / +3.54 log₂) — but the marked set is **{*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}**, not *HLA-B* alone, and on the **CIC-DUX4 branch the class-I promoters look competent**, which would make an EZH2 inhibitor the **wrong tool** there. | `L-V34-HLAB-fn`, `L-V34-HLAB-spec` (**KILLED**), `L-D1-MHCI-chromatin` |
| 8 | Top-Level Finding **#4**: MCL1 is the highest-ceiling novel target, driver-contingent and on HOLD | **Still HOLD, and marginally less dead.** D1 rose in the corrected posterior, so the MCL1 line's drop-out rate across sweeps fell 99.1% → 91.3%. Still cardio-gated, still fusion-contingent. | Sim 13 (night 1) |
| 9 | Top-Level Finding **#5**: CDK4 is the driver-robust cell-cycle dependency | **⚠ NO LONGER "unchanged" — corrected 2026-12-27 and this row contradicted the revision notice above until night 16 fixed it.** **"Driver-robust" is WITHDRAWN for the cell-cycle leg: `CDK4` is UNMEASURED on the CIC branch** (`n = 0` CIC-DUX4 lines in the DepMap CRISPR matrix; confirmed in a second resource on night 16 — Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false`). **Do not write "CDK4/6i is driver-robust"; write "driver-robustness is unmeasured on the CIC branch."** The **throttle** leg keeps its Sim 8 driver-robust finding; only the **cell-cycle** leg loses it. The standing caveat also still stands and is still central: CDK4/6i targets the **cycling bulk**, which chemotherapy has already handled twice, and does not reach the persister reservoir. **And `CDK4` is no longer this leg's best-evidenced node** — `CDK2`/`CDK9` (PMID 42972022, CIC::DUX4 **and** CIC::NUTM1 patient-derived models) has closer Directness, though on night 16's branch split it is **present, not enriched**. See the §0 revision notice for the full refinement. | `CASE-BASELINE.md` §4 / ADR-0021 · **Sim 40** (night 15) · **Sim 41** (night 16) |
| 10 | v4's modality claim (carried in `therapeutic-modality-layer.md` and `CLAUDE.md`) that **M7 regional hyperthermia has "a positive phase-3 STS RCT"** | **KILLED as the unqualified claim.** Positive in the **localized high-risk neoadjuvant** setting; **negative** in advanced pretreated disease (HyperTET, PMID 41962307, PFS 3.0 vs 3.5 months, HR 0.86, p = 0.459), and the original trial's extremity subgroup re-analysis is **not significant** (PMID 42035475, HR 0.67, p = 0.081). **Setting is the whole story.** | `L-M7-HYPERTHERMIA` (night 6) |
| 11 | *Nothing at all* about chemo-sensitivity, *SLFN11* and the alkylator class | **ADDED. This thread appears in no prior protocol version** and is one of the two reasons v5 was authorized. See §6. | nights 4, 8–11 |
| 12 | *Nothing at all* about the pooled-cohort driver-branch problem, estimator declaration, or pseudocounts | **ADDED as §1. These are constraints on how every expression and selectivity number in this repository must be read**, including numbers in v4's own supporting sims. | ADR-0029, ADR-0030 (+ the night-11 clarification) |
| 13 | v4's trial/regulatory statuses, dated 2026-06-25 | **Ten NCTs re-verified live 2026-12-25 (§7). One changed:** TT125-802 (`NCT06403436`) is now **COMPLETED**, where v4 recorded ACTIVE-NOT-RECRUITING. | §7 |

**What did NOT change.** The four attack vectors (golden rule 8). The ten golden rules. The analytical
layers. v4's dietary track, its concentration-mismatch honesty, its documented-harm citations
(ATBC/CARET/SELECT), and its "What This Catalog Cannot Tell You" section — all carried forward unaltered
and not reproduced here. **v5 is a delta document; v4 remains the body of the catalog for everything v5
does not touch.**

---

## 1. The three method corrections — first, because they are what make v4 wrong

These are not biological findings. They are constraints on **how the numbers in this repository may be
read**, and two of them change the meaning of rows that were already in print.

### 1.1 The pooled "round-cell" cohort is 24 Ewing + 3 CIC-DUX4, and the branches do not agree (ADR-0029)

Every DepMap-derived expression statement this repository has made about "round-cell sarcoma" was computed
against a **pooled** cohort of **24 Ewing + 3 CIC-DUX4** cell lines. On night 9 that pooling was tested as a
general pattern, with a housekeeping control panel written in advance:

> **7 / 7** lane-claimed "round-cell-elevated" genes place **all three CIC-DUX4 lines below the Ewing
> median** — *KMO* (0.345 / 0.642 / 0.227 vs Ewing median 5.138), *QPRT* (0.696 / 0.043 / 0.163 vs 5.424),
> *ENPP3* (0.000 / 0.000 / 0.000 vs 2.888), *ENPP1* (0.275 / 0.070 / 0.903 vs 3.205), *ENTPD1*
> (0.669 / 0.585 / 0.903 vs 1.731), *SLFN11* (0.275 / 0.903 / 0.029 vs 6.512), *ALPL*
> (0.856 / 0.111 / 0.322 vs 2.869) — while **0 / 5 housekeeping controls** do (*ACTB*, *GAPDH*, *RPL13A*,
> *TBP*, *PPIA*). A depth or QC artefact would move the housekeeping genes.

**Consequence, applied to this catalog:** any claim computed against that pooled cohort and **not** split by
branch is an **EWING / P1** claim, not a round-cell-family one — and this phenotype has **no P0 anchor**
(`CASE-BASELINE.md` §5a). Where a claim is split, the **three CIC-DUX4 values must be given individually.**

⚠ **The honest size of this evidence: n = 3 is a DIRECTION.** p = 3.4 × 10⁻⁴ is the *attainable floor* at
24-vs-3 — it means complete separation, not a precise probability. Confidence that the split is real and
general: **0.85**, capped there by n = 3. Existing artifacts are **not** retrofitted; the rule applies to
new work and to how old work is read. [`Preclinical-Cell` · ADR-0029 · `L-RC-BRANCH-SPLIT`]

### 1.2 A reproducible quantity must declare its free choices — and night 8's figures STAND (ADR-0030)

Night 9 could not reproduce four drug-selectivity magnitudes night 8 had quoted, and annotated them
*"implementation-specific"*. Night 10 enumerated the eight possible estimator combinations on identical
cached inputs:

> **`median` general-sensitivity + `median` group contrast reproduces all four of night 8's deltas**
> (−1.8851 / −1.4980 / −1.3078 / −1.4650 vs −1.893 / −1.500 / −1.310 / −1.468, **max error 0.008**), while
> `mean`/`mean` matches **0 / 4**.

**Both nights were right and they had computed different quantities. Night 8's figures were never retracted
and must not be read as unstable** — they are reproducible to four significant figures under the estimator
night 8 used. Neither night wrote down which summary it had chosen; that omission, not the arithmetic, was
the error.

**The rule:** any number a later night is expected to reproduce must state, **before** the computation,
(1) the **estimator** — every aggregation and contrast statistic *by name*, over what grouping; (2) **every
threshold** with its calibration anchor; (3) the **assay detection floor** and what is done with values at
or below it. And: **a failed reproduction gate is not by itself grounds to retract a figure** — first check
that the two runs computed the same thing. Declaring is **provenance, not robustness**: where the choice
moves a conclusion, that is its own finding. [ADR-0030 · `L-RC-SELECTIVITY-ESTIMATOR`, confidence 0.95]

### 1.3 A pseudocount is part of the contrast statistic (clarification, night 11)

ADR-0030 §1 already required the contrast statistic to be named, and a pseudocount sits inside it — but this
lane did not read it that way. Night 10 used **+1**; night 11 declared **+0.5**. The same *ENPP3* comparison
therefore reads **−6.673 vs −7.419** (0.746 apart), while *ENPP1* reads −5.004 vs −5.050 (0.046 apart).

**The divergence is largest exactly where this lane makes its branch-*absence* claims**, because it scales
with how close the suppressed group sits to zero. So write `log2((med_A + 0.5)/(med_B + 0.5))`, never
"log₂ fold change" — and **a differing pseudocount is a different quantity, not a failed reproduction.**
**No night-10 figure is retracted.** [`L-RC-PSEUDOCOUNT`, confidence 0.95 · handled as a clarification to
`leads-register.md` §0 and `CLAUDE.md` §4, deliberately **not** a new ADR]

---

## 2. The kills — what died, and what killed it

Every row below had its **kill criterion stated before the simulation ran**. A fired criterion is the most
valuable entry this lane produces, and these are kept deliberately. Grouped by what they cost the catalog.

### 2.1 Kills that change v4's immune strategy

| Hypothesis | What killed it | Consequence for the catalog |
|---|---|---|
| **An AND-gate is SUFFICIENT for safety** (`L-W1-K3-suff`, 0.12) | **Killed twice, on two different bases.** Single-cell: cardiomyocytes and oesophageal basal cells sit in the attacked quadrant. Protein IHC: that basis **did not replicate**, and a worse substitute appeared — **neurons are in the attacked quadrant at every sweep setting where anything is attacked.** | A missing-self + stress-ligand rule is necessary but **does not** make a watchdog design safe. |
| **Inhibitory NOT-gates (NKG2A–HLA-E, SIRPα–CD47) repair the specificity problem** (`L-W1-K3-notgate`, 0.10) | **Pre-registered and borne out.** Night 4 predicted HLA-E would not rescue; at the matched cut HLA-E rescues **0/1** and CD47 **0/1**, and on a fourth night HLA-E rescues **0/21** attacked neural types. | **The obvious engineering fix does not work.** ⚠ The *CD47* half was partially re-opened (16/21 at transcript level, `L-W1-K3-notgate-cd47`, 0.35) — transcript is not surface CD47 available to engage SIRPα, and neither night measured that. |
| ***HLA-B*-specific MHC-I release** (`L-V34-HLAB-spec`, 0.10) | Killed on expression (the whole module rises under EZH2i), then its **chromatin premise removed too**: *TAP1*, *PSMB8* and *PSMB9* **do** carry H3K27me3 — including in A673, where binary peak calls had reported none. | The releasable set is **{*HLA-B*, *TAP1*, *PSMB8*, *PSMB9*}**; the unmarked set **{*HLA-A*, *HLA-C*, *B2M*, *HLA-E*, *NLRC5*}**. Selectivity is real; it does not fall where it was drawn. |
| **The direct/indirect split: *HLA-B* direct-PRC2, machinery *NLRC5*-mediated** (`L-V34-NLRC5-sep`, 0.15) | The register pre-registered the direction and **the direction was wrong**: across 1,673 lines *HLA-B* is the **most** *NLRC5*-coupled module member (partial ρ 0.607), not the least. | PRC2 and *NLRC5* act on an **overlapping, not partitioned** set. Does not change *whether* EZH2i raises class-I — only why. |
| **The chromatin *HLA-B* preference transfers to transcript in primary tissue** (`L-V34-HLAB-tissue`, 0.15) | In 7 primary Ewing tumours *HLA-B* is the lowest class-I transcript in **2/7**; ***HLA-C* is lowest in 5/7** — reproducing the same result in a third cohort, third assay and third driver branch. | Makes caution 1 on the `L-V34-HLAB` promotion **quantitative**: chromatin is not surface peptide–MHC. |

### 2.2 Kills that close the adenosine / NAD thread

| Hypothesis | What killed it |
|---|---|
| **The CD38 → ADPR → adenosine route is tumour-intrinsic** (`L-NAD-cd38`, 0.05) | *CD38* at expression floor in **26/27** lines, then **0.08% of tumour cells** across 7 primary tumours with the pre-registered reversal criterion not firing. ⚠ Read as *"no detectable enrichment"*, **not** "no CD38 protein" — the transcript sits near the detection floor even in blood. |
| **…or operates on the infiltrate instead** (`L-NAD-cd38-tme`, 0.15) | Paired across 7 patients, immune-vs-tumour *CD38* p = 0.156, immune higher in only 4/7; **14 positive cells in 6,228**. |
| **Adenosine has a receiver on tumour-infiltrating immune cells** (`L-RC-ADENO-RECEIVER`, 0.10) | Fired **twice**, the second time against a within-donor blood anchor: *ADORA2A* is **lower** in tumour than in the same donor's own blood (0.52% vs 1.29%). |
| ***ADORA2B* is higher on the CIC-DUX4 branch** (`L-RC-ADENO-RECEPTOR-OBS`, 0.15) | Does not replicate against a Ewing comparator (δ +0.500, p = 0.343). **No new lead opened for *ADORA2A*** — two assays disagree on which receptor is even present. |
| **The *whole* adenosine-generating route is D1-suppressed** (`L-RC-ADENO-D1` (b), 0.15) | Night 10 measured it against **one** comparator; night 11 used **five**. *ENPP1* holds (−5.050, δ −1.000); ***ENTPD1* (δ −0.375, p = 0.486) and *NT5E* (δ −0.375, p = 0.486) do not separate at all.** **The phrase "the whole adenosine-generating route is suppressed" is retired.** |
| **The kynurenine → AHR → NK-suppression mechanism** (`L-NAD-kmo` (b), 0.10) | *IDO1*, *IDO2*, *TDO2* **all at floor** — these cells cannot make kynurenine; *AHR* itself is **lower** in round-cell lines; *KMO* is **not a dependency** (0/27). Tier downgraded `Mechanistic` → `Theoretical`: **the mechanistic bridge is what failed.** |
| **…but the route is inducible by loss of fusion activity** (`L-NAD-kmo-state`, 0.20) | Pre-registered and fired: in an EWS::FLI1 degron titration ***KMO* collapses with fusion loss** (ρ −0.435, p = 5.2 × 10⁻⁴). **Fusion-high: enzyme, no substrate. Fusion-low: substrate, no enzyme. The pathway is never complete in either state.** |
| **An NAD/quiescence term adds discrimination to the AND-gate** (`L-NAD-timeout`, 0.10) | Pre-registered **against** the lead and fired in the worse-than-neutral direction: silence-flagged normal cell types are NAD-capacity **lower** at every cut, so the term would select **for** the 53 neural types the silence rule already over-flags. ⚠ Housekeeping falls too — the *direction* survives the confound, the *magnitude* does not. |

### 2.3 Kills elsewhere

| Hypothesis | What killed it |
|---|---|
| **BCOR loss → SHH activation → SMO inhibition (vismodegib)** (`L-FH-BCOR2`, 0.08) | SHH transcripts *are* up in BCOR-CCNB3 primary tumours — but **not in a ligand-driven pattern**: *GLI1* ns, ligands and *SMO* flat, and **8/24 non-hedgehog Polycomb targets rise just as hard** (indistinguishable, p = 0.60). BCOR is a **PRC1.1** subunit; **vismodegib acts at SMO, upstream of everything that moved.** |
| **The EZH2/PRC2 → *SLFN11* spine transfers as a therapeutic lever** (`L-V3-SLFN11`, 0.20 on the Ewing branch) | Ewing lines are *SLFN11*-**high** (97.7th pan-cancer percentile, above SCLC's 65.7); the locus carries **zero H3K27me3** in A673; and *SLFN11* knockout gives round-cell lines a **fitness gain**. **There is nothing at this locus for an EZH2 inhibitor to de-repress.** Open on the CIC-DUX4 branch. |
| **PRC2 is a survival dependency in round-cell sarcoma** (`L-V3-PRC2dep`, 0.10) | **0/27** lines EZH2-dependent (mean gene effect +0.010 vs pan-cancer −0.088); EED and EZH1 likewise. Does **not** kill a de-repression rationale, which is a different question. |
| **"Three strikes": a natural NK counter over repeated non-signalling encounters** (`L-W1-A`, 0.15) | Three independent literature lines, each failing for a different reason — licensing is a developmental set-point; NK memory is of strong engagement, never of absence; sustained ligand **desensitizes**. |
| **PARP/TOP1 round-cell selectivity is *SLFN11*-MEDIATED** (`L-RC-SLFN11-MED`, full mediation 0.25) | Adding *SLFN11* leaves a median **75.4%** of the lineage coefficient standing; only 2/8 assays reach the mediation bar. **Killed as a full-mediation claim; the partial reading survives and is this lane's position.** |
| ***ENPP3* transfers to the CIC-DUX4 branch** (`L-RC-ENPP3` (b), 0.05) | **Eight CIC-DUX4 samples, three providers, all at or indistinguishable from zero** (0.278 / 0.000 / 0.184 / 0.309 CPM; 0.000 / 0.000; 0.000 FPKM), with the pre-registered reversal not firing. **Write "Ewing-selective", never "round-cell-selective".** |
| **M7 regional hyperthermia, as the unqualified claim** (`L-M7-HYPERTHERMIA`) | See §0 row 10. The qualified, setting-specific claim survives. |

---

## 3. The live leads — at current confidence and no higher

**Nothing in this table is a recommendation, and no row here has met the multi-night bar that makes a lead
eligible to reach the project owner.** Confidence is calibrated to *the computation*, never to the biology;
a `Theoretical` row can carry high confidence that the arithmetic is right while the biology stays unproven.
Status vocabulary: `EXPLORING` < 2 independent nights · `CORROBORATED` ≥ 2 · `OWNER-READY` ≥ 3 (§4).

| Lead | Claim, as it may now be written | Tier | Conf. | Status / nights | The caution that travels with it |
|---|---|---|---|---|---|
| `L-D1-MHCI` | **The CIC-DUX4 (D1) branch is MHC-I-low across the whole presentation module** — 10/10 module genes lower against a Ewing comparator (*HLA-A* −3.809, *B2M* −3.015), and against EWSR1-NFATc2 before that | `Preclinical-Cell` + `Mechanistic` | **0.90** | `CORROBORATED`, 2 nights (5, 10) | Both branches in the second cohort are **patient-derived models**; *B2M* is expressed by every cell type, so a 10-fold bulk difference carries a composition caveat. **No protein, no surface peptide–MHC.** Needs a third night |
| `L-RC-ADENO-D1` (a) | ***ENPP1* is suppressed on the D1 branch** — log₂FC −5.050, Cliff's δ −1.000, p = 0.0286 (the attainable floor at 4v4), holding against two different comparators | `Preclinical-Cell` + `Mechanistic` | **0.90** | `CORROBORATED`, 2 nights (10, 11) | **All three comparators are within the round-cell family**, so "D1-low" and "mesenchymal-low" are not yet separable. ⚠ **DepMap and primary tissue give opposite answers for *ENTPD1*** in the same panel — reported, not resolved |
| `L-RC-ENPP3` (a) | ***ENPP3* is the EWING-branch ectoenzyme** — tumour-restricted (29.6% of tumour cells vs ≤2.1% elsewhere), 104/104 other sarcoma lines below the round-cell median, +6.420 (δ +0.950) vs BCOR-CCNB3 primary tumours | `Preclinical-Cell` | **0.85** | `CORROBORATED` and **deliberately NOT promoted**, nights 9–11 | **Three nights have looked at it, but night 11's strongest leg re-uses night 10's series — that is not three independent nights and is not counted as one.** It is **Ewing-restricted within the round-cell family** and points **away** from the D1 branch |
| `L-NAD-kmo` (a) | ***KMO* sits at the top of the pan-cancer distribution in Ewing lines** — 4.822 vs 0.084 in 104 other bone/soft-tissue sarcoma lines, p = 4.6 × 10⁻¹⁴, **0/104** above the round-cell median | `Preclinical-Cell` | **0.85** | `EXPLORING`, 2 nights (7, 8) | ⚠ **The most fusion-contingent result in this catalog: all three CIC-DUX4 lines are *KMO*-NULL** (0.345 / 0.642 / 0.227 vs Ewing median 5.138), complete separation. **The mechanism it was opened for is dead (§2.2).** Expression only |
| `L-RC-NT5E-low` | ***NT5E*/CD73 is round-cell-LOW rather than merely absent** — 0.287 vs 5.154, p = 1.1 × 10⁻⁸, 15.8th pan-cancer percentile | `Preclinical-Cell` | **0.85** | `EXPLORING`, 1 night (9) | **A deflationary result for this lane's own adenosine thread**, not a lead to pursue. The terminal 5′-nucleotidase step is the one the tumour compartment most clearly cannot perform |
| `L-BCOR-PRC11` | **BCOR::CCNB3 tumours carry a broad, directly-measured PRC1.1-target de-repression signature** — 8/24 canonical Polycomb targets up >1 log₂ at p < 0.05, several at complete separation | `Mechanistic` | **0.85** that the signature is real; **no confidence offered that it is actionable** | `EXPLORING`, 1 night (5) | **There is no BCOR-restoring agent, and PRC1.1 is not PRC2** — the EZH2i result explicitly does not transfer. Relevant only if the driver resolves to the BCOR branch (part of D4) |
| `L-V4-FHV1` (a) | ***SLFN11* predicts sensitivity to DIRECTLY-ACTING alkylators** — 18/21 agents positive, class median **+0.2954**, rising to **+0.3620** once per-line general drug sensitivity is residualised away; melphalan **+0.5942**, bendamustine **+0.4283** | `Preclinical-Cell` | **0.80** | `EXPLORING` — **one independent night**, see caution | ⚠ **NCI-60 contains NO sarcoma line of any kind — P3/P4, a pan-cancer gene–drug association.** ⚠ **Nights 10 and 11 share a source**: CellMiner/NCI-60 is the Pommier laboratory's own resource and this repository's whole *SLFN11* spine descends from it, so the second night is **not independent on source**. No multiple-testing correction across the 21 agents on either night |
| `L-V34-HLAB-fn` | **The *HLA-B* mark is RELEASABLE** — tazemetostat raises *HLA-B* +1.15 log₂ (RDES, p = 4.1 × 10⁻⁴) and +3.54 (SKES1, p = 0.029) vs *HLA-A* +0.16 / +0.47, both ns, with the drug-action control passing first and interferon mediation tested and rejected | `Preclinical-Cell` | **0.80** | `EXPLORING`, 1 night (5), **blocked** | **Two Ewing lines on one night**, and SKES1 carries the result. ⚠ **A V3→V4 trade-off, not a win:** raising *HLA-B* removes a missing-self signal while *ULBP1/2/3* and *HLA-E* rise too, shifting the kill route from NK missing-self toward CD8/NKG2D. The named unblocking move (a CIC-DUX4 EZH2i series) is **a verified dead end** |
| `L-V34-HLAB-bivalent` | **The *HLA-B* promoter is BIVALENT and poised, not silenced** — H3K4me3 10.684x alongside H3K27me3 3.634x across 18 lines | `Mechanistic` | **0.80** | `EXPLORING`, 1 night (6), post-hoc | A **correction to the parent row's wording**, not independent of it (same data, same night). It fits the EZH2i response better than "silenced" did |
| `L-W1-K1-bound` | **Cytotoxic lymphocytes ARE present in round-cell sarcoma tumours** — 208/6,228 tumour-compartment cells, 7/7 patients | `Preclinical-Cell` | **0.80** presence / **0.00 that it resolves K1** | `EXPLORING`, 1 night (8) | **Pre-registered as NOT resolving K1.** These are Ewing tumours (P1). **Presence is not engagement** — nothing here measures whether a synapse ever formed |
| `L-W1-K3-rescue` | **The AND-gate does rescue the three first-named normal-tissue worries** — 8/8 neural types, 1/1 hepatocyte population, 6/6 memory-lymphocyte types spared at the matched cut | `Mechanistic` | **0.80** | `EXPLORING`, 1 night (4) | The **positive half of a night that killed the headline**. It does not make the gate sufficient (§2.1) |
| `L-W1-B-vs-A` | **A dwell-time integrator beats a counter under effector turnover** — at 5 encounters/day the counter falls 1.000 → 0.037 as effectors go 1 → 300, the integrator is unchanged | `Theoretical` | **0.75** | `EXPLORING`, 1 night (3) | **Direction only.** Contact statistics are literature-*informed* ranges, not measurements, and the integrator has **no known substrate** above the synapse timescale |
| `L-RC-PARP-TOP1` | **PARP and TOP1 inhibitors are the most round-cell-selective compound CLASSES in GDSC** — talazoparib rank 1 in both arms under all eight estimators | `Preclinical-Cell` + `Preclinical-Animal` | **0.70**, down from 0.75 | `EXPLORING`, 3 nights on the arithmetic (8–10), down-rated on literature (11) | ⚠ **Write it as a CLASS claim.** The named compound list is estimator-dependent below rank three. ⚠ **A paper, not a computation, moved it down:** PMID **34413129** finds *SLFN11* IHC positive in 90% of Ewing and 100% of DSRCT — **and reports no association with outcome, plus a high-*SLFN11* recurrent-Ewing PDOX from a patient who failed talazoparib + irinotecan.** A positive biomarker that does not predict benefit in the relapsed setting |
| `L-NAD-feed` | **NAD⁺ salvage is load-bearing in Ewing-like lines, so raising precursor supply is the wrong direction for the tumour arm** — daporinad round-cell median IC50 **2.14 nM vs 70.8 nM** pan-cancer, replicated in a second screening arm | `Preclinical-Cell` / `Mechanistic` | **0.65**, down from 0.80 | `EXPLORING`, 2 nights (7, 8) | **"Selectively, dramatically sensitive" must become "selectively sensitive, top decile, behind the PARP and TOP1 inhibitors."** Residualising general sensitivity removes ~40% of the effect. ⚠ **Fusion-contingent**: 21/21 lines are Ewing and the **one CIC-DUX4 line is the LEAST sensitive**. ⚠ A nicotinic-acid-free plate probably overstates the window |
| `L-V34-NLRC5` | ***NLRC5*, the class-I transactivator, is LOW in this family — not lowest** | `Preclinical-Cell` / `Mechanistic` | **0.60**, down from 0.80 across two consecutive backwards nights | `EXPLORING`, 5 datasets, **none causal** | ⚠ **Two wordings retired.** "Most suppressed presentation node" is **relative to a non-Ewing comparator** — against Ewing it is **flat** (log₂FC −0.075, p = 1.000). And on absolute level, in two CIC-rearranged lines *PSMB9* (0.749) and *PSMB8* (1.360) are both **lower** than *NLRC5* (2.483 CPM). **Tenth night with no *NLRC5* perturbation in a sarcoma model** — that is still the only move that would promote it, and it is **not retired** |
| `L-W1-A-eng` | **The "three strikes" counter is CONSTRUCTIBLE as an engineered circuit**, even though it is not natural biology | `Theoretical` | **0.60** | `EXPLORING`, 1 night (3) | Confidence in the **primitive** (recombinase/CRISPRa counters are standard synthetic biology), **not** in a demonstrated construct — **no NK or CAR-NK implementation was located** |
| `L-D1-MHCI-chromatin` (FH-N6.1) | **On the CIC-DUX4 branch, class-I suppression is transactivator-level, not chromatin-level** — *HLA-B*'s promoter carries H3K4me3 in 0/3 primary tumours and 0/4 cell-line samples as the least-active gene, and *NLRC5*'s own promoter is **open** in 7/7 | `Mechanistic` | **0.55, unchanged** | `CORROBORATED`, explicitly **NOT promoted**, nights 6, 9 | ⚠ **This row may be structurally un-promotable on current public data.** A third night needs CIC-DUX4 **repressive-mark** chromatin outside one GEO series, and **night 8 verified it does not exist.** That is a real absence, not a search failure — **stop listing repositories for it.** The provider has never changed |
| `L-NAD-immune` | **NAD⁺ availability supports effector T/NK persistence, and the CD38 brake sits on the immune compartment** | `Preclinical-Animal` / `Mechanistic` | **0.55** that the mechanism is real **in other tumour types**; **no confidence that it transfers, and none that the net direction is favourable** | `EXPLORING`, 1 night (7) | ⚠ **Explicitly not actionable.** There is **no round-cell-sarcoma immune evidence at any tier** — every claim is P3/P4. ⚠ **The same axis is argued in the OPPOSITE direction in the same literature** (depleting NAD⁺ to potentiate anti-CD38). ⚠ **No NAD⁺ concentration was measured anywhere.** `L-NAD-feed` and this row point in opposite directions and **nothing adjudicates between them — that is the finding** |
| `L-D1-CAUSAL` | **Removing CIC-DUX4 activity releases the MHC-I presentation module** — class-I module median **+0.2895** at 24 h under 0.3 µM iP300w, with the fusion-target control passing 5/5 (*ETV4* **655.7 → 4.1 FPKM**, −7.023 log₂) and neither control arm reproducing it | `Preclinical-Cell` | **0.45**, up from 0.20 — **this partially reverses night 9's kill** | `EXPLORING`, re-opened | **Three cautions, none optional.** ⚠ (1) The rise **may be compositional**: FPKM is a within-sample unit and four of five housekeeping genes fall > 1 log₂ (median −1.301), so "MHC-I rises" and "MHC-I is spared while everything else falls" are **not separable here**. ⚠ (2) The drift control **cannot fire** when its reference collapses. ⚠ (3) **iP300w is not a clean fusion removal** — p300/CBP inhibition is pleiotropic and the housekeeping collapse is the proof. **Night 9's `KILLED` row is kept verbatim and the conflict is named, not smoothed** |
| `L-V34-NECTIN-TIGIT` | **The Nectin–TIGIT–DNAM-1 module has ligand and receptor present in this disease family** — tumour *NECTIN2* 16.9% / *PVR* 11.4%; T-cell *TIGIT* 12.7% | `Preclinical-Cell` | **0.45** that both sides are present as transcript; **no confidence that it is tractable** | `EXPLORING`, 1 night (8), post-hoc | ADR-0006's Module C rested on **no data from this disease family** until night 8. ⚠ One dataset, transcript level, post-hoc. ⚠ **Not a recommendation about TIGIT agents — the anti-TIGIT phase-3 programs FAILED** |
| `L-W1-K3-notgate-cd47` | **A *CD47*/SIRPα NOT-gate rescues 16/21 attacked neural cell types** | `Preclinical-Cell` | **0.35**, re-opened from 0.10 | `EXPLORING`, re-opened on the *CD47* half only | 16/21 ≠ 21/21 — five attacked neural types are rescued by **neither** gate. **Transcript ≠ surface CD47 available to engage SIRPα.** **It does NOT rescue `L-W1-K3-suff`.** The *HLA-E* half stays killed |
| `L-RC-ALKYLATOR-CROSSLINK` (FH-N10.1) | ***SLFN11* sensitisation within the alkylating class tracks INTERSTRAND-CROSSLINKING capacity, not alkylation per se** — bifunctional crosslinkers at the top (uracil mustard +0.675, thiotepa +0.657, chlorambucil +0.656), nitrosoureas and monofunctional methylators at the bottom, all ns | `Mechanistic` / `Theoretical` | **0.30** | `EXPLORING`, **forward lane only** | **Post-hoc, and labelled so.** ⚠ The pre-registered falsifier ran and **decided nothing by 0.0037** (*SLFN11*'s separation 0.2925 vs *MGMT*'s 0.2888), which makes crosslinking and MGMT **complementary, not competing**. ⚠ **A counter-example inside its own table: mechlorethamine is bifunctional and reads lowest of the bifunctionals.** ⚠ No multiple-testing correction |
| `L-RC-ENPP1` | **An adenosine-generating ectoenzyme route is assembled and CD38-independent** | `Preclinical-Cell` / `Mechanistic` | **0.25**, down from 0.60 over four nights | `EXPLORING` | **Four nights have each removed one of this row's claims and none has added one.** Presence established (night 8), selectivity removed (night 9), D1 branch removed (nights 10–11). What is left is *"ENPP1 is present on Ewing tumour cells"*, which is where it started |
| `L-NAD-feed-naprt-cic` | **The CIC-DUX4 branch is pharmacologically distinct from the Ewing branch, OPPOSITE to the direction its *NAPRT* status predicts** | `Preclinical-Cell` | **no single confidence — a registered TENSION** | `EXPLORING`, registered in advance so a later night cannot resolve it post hoc | ⚠ **The bound, stated every time it is quoted: only ONE CIC-DUX4 line carries GDSC pharmacology at all.** Five compounds, three confound controls and eight estimators agreeing on one cell line is **still one cell line** |
| `L-CONDENSATE` | **Fusion-oncoprotein biomolecular condensates as a target** | `Mechanistic` (mechanism) / `Theoretical` (transfer) | **0.85** that the mechanism is real; **0.10** that it is actionable here | `STALLED` — concept-only (F5) | **Driver-contingent in the strongest sense (golden rule 9): every mechanism requires a fusion oncoprotein with a prion-like domain, and this phenotype has no confirmed fusion.** A 2025 survey concludes cancer-driving LLPS scaffolds lack targeting options by current approved drugs |
| `L-W1-B` | **An integrator over silence, above the synapse timescale** | `Preclinical-Cell` (synapse) / `Theoretical` (above it) | **0.80** at the synapse; **0.20** above it | `STALLED` | Real and useless at the timescale the question was asked about; the only viable form has **no known substrate** |
| `L-V4-FHV1` (c) | **Ifosfamide specifically** | — (no tier: no claim made) | **no confidence assignable** | `STALLED`, eighth night | ⚠ **This stall is NOT a search failure and will not be fixed by searching harder: no plate can activate ifosfamide.** It needs a system with hepatic metabolism. **Same category as the absent CIC-DUX4 repressive-mark chromatin — stop listing repositories for it.** |

### 3.1 The one thing that has not moved in eleven nights

**K1 — does the immune watchdog engage this phenotype at all?** For the **eleventh consecutive night**:
**immune-infiltrate data on the index phenotype does not exist.** Not "has not been found" — does not exist.
**Nothing has been modelled around it, and nothing should be.** The most that can be said is
`L-W1-K1-bound`: cytotoxic lymphocytes are present in the round-cell family, one rung down the Directness
ladder, which **bounds** K1 rather than resolving it. **If K1 resolves the wrong way, a well-characterised
AND-gate answers a misapplied question.**

---

## 4. The two `OWNER-READY` rows — and what they are not

`OWNER-READY` means **≥3 independent nights**. It makes a row **eligible to be read**; it is **never by
itself a clinical recommendation**, and the golden rules are unaffected by it. **Both rows below are
unchanged in v5 — neither was re-run on nights 7–11.**

### 4.1 `L-W1-K3` — an AND-gate is NECESSARY (confidence 0.96)

**Four nights, three data providers, two assay layers, 54 → 616 units of analysis, 25–34% throughout.**
GTEx bulk tissue (54 sites) → HPA single-cell transcript (155 cell types) → HPA immunohistochemistry at
protein level (50 tissue × cell-type pairs) → CZI CELLxGENE Census, release 2025-11-08 pinned, 36.8M cells
and 616 cell types. A method control passed on every night, and the pre-registered cross-night prediction
was borne out: **neural types are 3.72× over-represented among the flagged, 53 of 57 neural types flagged.**

> **⚠ THREE CAUTIONS. NONE MAY BE DROPPED.**
>
> 1. **THIS IS A NEGATIVE RESULT AND A DESIGN CONSTRAINT, NOT A THERAPEUTIC LEAD — and that belongs in the
>    first sentence of any mention of it.** The claim is: *any surveillance rule keyed on MHC-I silence
>    alone would fire on 21–44% of normal human cell types — neurons, glia, hepatocytes, cardiomyocytes and
>    muscle among them.* **There is nothing here to act on and nothing to recommend.** It constrains how a
>    watchdog-targeting idea could ever be designed; it does not propose one.
> 2. **K1 gates the entire frame this row sits in** (§3.1). If the watchdog never engages this phenotype, a
>    well-characterised AND-gate answers a misapplied question.
> 3. **The AND-gate is necessary and NOT sufficient** — `L-W1-K3-suff` is killed twice and the NOT-gate
>    repair does not work (§2.1). Necessity is the whole of what is established.

### 4.2 `L-V34-HLAB` — H3K27me3 preferentially marks *HLA-B* (confidence 0.90)

**Three nights:** ENCODE A673 ChIP-seq (0.60) → GSE291134 A673 CUT&RUN, independent lab and peak caller
(0.85) → GSE176400, **eighteen** Ewing cell lines read by remote bigWig (0.90), where *HLA-B* is the most
H3K27me3-marked class-I gene in **16/18** lines at the body and **17/18** at the promoter, paired Wilcoxon
**p = 3.81 × 10⁻⁵** against both comparators. A mappability/polymorphism confound control was added on the
third night and did not fire.

> **⚠ THREE CAUTIONS. NONE MAY BE DROPPED.**
>
> 1. **It is a mechanistic/chromatin observation, NOT a therapeutic lead. There is nothing here to act on.**
>    **Chromatin is not surface peptide–MHC**, and none of the three nights measured the latter. The
>    adjacent functional claim (`L-V34-HLAB-fn`) rests on **two cell lines on one night**.
> 2. **The residual correlation is the DRIVER BRANCH.** All 18 lines are **Ewing / EWSR1::ETS — P1, and
>    this phenotype has no P0 anchor. No CIC-DUX4 line or tumour appears anywhere in the three qualifying
>    nights**, and the one named route to fix that is a **verified dead end**. Worse: the one piece of
>    CIC-DUX4 chromatin evidence obtained points **away** from this row transferring to the D1 branch
>    (`L-D1-MHCI-chromatin`), which carries one of the two joint-highest posteriors.
> 3. **Two sentences that used to travel with this row are wrong.** "Silenced, with zero active marks" →
>    **bivalent and poised**. "Allele-specific, machinery unmarked and therefore indirect" → ***TAP1*,
>    *PSMB8* and *PSMB9* are themselves H3K27me3-marked.** Night 5's reading rested on binary peak calls
>    that missed six-fold continuous enrichment. **The row survives; those two sentences do not.**

**The honest covering sentence for this row:** *a well-replicated chromatin observation in the wrong driver
branch, whose functional half is one night old.*

---

## 5. What a reader of v4 would get wrong about the immune strategy

v4's immune case rests on Top-Level Findings #6 (NK missing-self as the strongest single lever), #7 (the
post-chemotherapy reconstitution window) and #3a/#8 (MHC-I priming then checkpoint). After eleven nights,
the corrected version is:

1. **"MHC-I-low cells are NK-susceptible" is true of tumour cells and also of a fifth to a third of normal
   human cell types.** Silence alone cannot be the discriminator. This is the most robust result in the
   whole repository and it is a **constraint**, not an opportunity (§4.1).
2. **The second signal that makes the gate work is necessary but insufficient**, and the two obvious
   inhibitory repairs do not rescue the cell types the gate attacks (§2.1).
3. **Raising MHC-I is a trade-off, not a win.** The EZH2i route raises *HLA-B* — and *ULBP1/2/3* and
   *HLA-E* with it — which **removes** a missing-self signal while adding CD8/NKG2D routes. v4 presents
   MHC-I restoration as unambiguously good; it is a re-routing of the kill mechanism.
4. **The branch matters and v4 cannot see it.** On the CIC-DUX4 branch, class-I promoters look **competent**
   while the module is transcriptionally **low** — which, if it holds, makes an EZH2 inhibitor the **wrong
   tool** on the branch carrying one of the two joint-highest posteriors.
5. **The p300/CBP node (v4 #3a) is the one that gained support rather than losing it** — see §3,
   `L-D1-CAUSAL`, at 0.45 with three cautions.
6. **And the frame's own premise is untested** (§3.1).

---

## 6. The chemo-sensitivity / alkylator thread — absent from every prior protocol version

This is the second reason v5 was authorized. `CASE-BASELINE.md` §4 reads the DNA-damage-response state as
**sensing-competent, repair-limited → predicted *SLFN11*-positive** at ~94% posterior — **predicted, never
measured**. No protocol version mentions what eight nights of work did with that.

**What was established.** *SLFN11* predicts sensitivity to **directly-acting alkylators** across NCI-60
(18/21 agents positive, class median **+0.2954**, rising to **+0.3620** after residualisation), and
**melphalan (+0.5942) and bendamustine (+0.4283)** — two of the three agents that had been blocked for seven
nights — now have an answer. The class ordering **TOP1 (+0.6515) > platinum (+0.5370) > TOP2 (+0.4448) >
directly-acting alkylators (+0.3620)** is preserved exactly under both estimators, with negative controls
flat. The confound that night 10 named as the single most valuable thing to check — that *SLFN11*-high lines
might simply be more drug-sensitive — **was measured before removal and does not exist** (Spearman −0.0073,
p = 0.956).

**What this does NOT establish, stated at the same volume.**

- ⚠ **NCI-60 contains no sarcoma line of any kind.** This is a **pan-cancer gene–drug association, P3/P4**,
  and cannot be written as anything else.
- ⚠ **Nights 10 and 11 are not independent on source.** CellMiner/NCI-60 is the Pommier laboratory's own
  resource and this repository's entire *SLFN11* spine descends from it. **Changing the source is the single
  thing standing between this lead and a second genuine night.** It was attempted on night 12 — see the
  addendum below, which is the honest version of what that attempt produced.
- ⚠ **`SLFN11 AND melphalan` and `SLFN11 AND bendamustine` each return ZERO PubMed records.** Independent
  replication for those two **cannot be found by searching harder; it has to be generated.**
- ⚠ **Ifosfamide — the agent this phenotype actually responded to — remains unanswerable in a plate**
  (§3, `L-V4-FHV1` (c)).
- ⚠ **A positive biomarker is not a predictive one.** PMID **34413129** (abstract-verified live 2026-12-25)
  finds *SLFN11* in 69% of 220 paediatric sarcomas — 90% of Ewing, 100% of DSRCT — with knockout losing
  talazoparib/irinotecan sensitivity in vitro and in vivo, **and reports no association with outcome**, plus
  a high-*SLFN11* patient-derived orthotopic xenograft from a patient who **failed** talazoparib +
  irinotecan. **This is the strongest P1 support this lane has seen for the class and it carries its own
  caution.**

**None of the above is a statement about any regimen, any person, or any sequencing decision. It is a
gene–drug association in cell panels and one published biomarker cohort.**

---

### §6.1 Addendum, same night (2026-12-25): the source WAS changed, and it answered a different question than the one asked

Written after §6, in the same session, once **Sim 35** (`sims/35-slfn11-crosslinker-provider-independence/`)
had run. It is placed here rather than rewritten into §6 so that the order in which the two things were
known stays visible.

Sim 35 moved the analysis onto **GDSC release 8.5 (Sanger Institute / MGH)** cross-referenced to **DepMap
24Q4 expression (Broad)** — 888 models with both identifiers, **independent of CellMiner/NCI-60 on provider,
panel, assay and expression source simultaneously**. Six criteria were pre-registered in the script
docstring before the computation, including an adequacy gate evaluated **first**, and the estimator,
thresholds and detection floor were declared per ADR-0030.

**It did three useful things and failed at the one it was designed for.**

1. **The positive control replicates emphatically, on a different provider.** TOP1 class median
   rho = **+0.4852**, 3/3 adequate compounds significant (camptothecin +0.4852, p = 2.2 × 10⁻⁴³;
   topotecan +0.5111; LMP744 +0.4411). `Preclinical-Cell`.
2. **The "no sarcoma line of any kind" bound is addressed for the first time — and the association is
   STRONGER in sarcoma.** Restricted to 25–28 sarcoma-lineage lines, the TOP1 class median is **+0.7838**
   (camptothecin **+0.8254**, p = 6.5 × 10⁻⁸). ⚠ But this is a **subset of the same screen**, not a
   replication cohort, was not pre-specified as one, is **mostly osteosarcoma / rhabdomyosarcoma /
   liposarcoma (P2 at best)**, and contains **exactly one CIC-DUX4 line**, which under ADR-0029 cannot be
   split out. What it retires is the sentence *"never measured in a sarcoma line"* — nothing more.
3. **A night-11 headline is inverted.** The general-drug-sensitivity confound that night 11 reported **does
   not exist** reads **+0.1688 / +0.1560, p ≈ 10⁻⁵** in GDSC1/GDSC2 (n = 713/714). **Its absence is a
   property of NCI-60, not of *SLFN11*.** This **does not refute the association** — which survives
   residualisation in both panels, GDSC2's TOP1 class actually *rising* +0.4852 → +0.5302 — but night 11's
   framing of it must not be quoted again. ⚠ This part was **post-hoc, not pre-registered**.

**And the failure, stated plainly.** The index claim of `L-V4-FHV1` is **directly-acting alkylators**, and
**GDSC 8.5 contains exactly ONE adequately-screened interstrand crosslinker** (mitomycin-C) — melphalan,
bendamustine, chlorambucil, carmustine, lomustine, thiotepa, mechlorethamine, uracil mustard **and
ifosfamide are all absent from the resource entirely**. That one compound sits in the arm (GDSC1) whose
positive-control gate **failed on a bar that was unreachable by construction** (only 2 adequate TOP1
compounds exist there against a declared `≥ 3` requirement — **threshold disclosure eight**, reported as
declared and **not re-cut**). Its numbers (+0.3128 raw / +0.2345 residualised, p = 2.9 × 10⁻¹⁶) are
therefore **reported under a gate caveat and support no verdict**.

**So arm (a) of `L-V4-FHV1` stays at 0.80 on ONE independent night and was deliberately NOT raised.** One
compound is not a class. The route to a second night is **published compound-activity data outside the two
large panels** — PDX pharmacology, or generated data — not another panel query.

Two further results belong with it. **`FH-N10.1`'s falsifier cannot be run in GDSC either**: temozolomide
(0.966–0.984) and dacarbazine (0.997) are above max concentration in essentially every line, so the
monofunctional-versus-crosslinker partition is **NOT EVALUABLE in both arms** — two resources, two different
reasons, still no answer, and it stays at 0.30. And the run's most instructive control: **cyclophosphamide,
which 100% of lines never reach IC50 against because no plate has hepatic CYP activation, still returns
rho +0.1593 at p = 2.2 × 10⁻⁵** over 705 lines. That is what a single significant rho in these panels is
worth without an adequacy gate in front of it, and it converges from the other direction with the revised
`supplementary-pulsed-adjunct/regimen-timing-analysis.md` §1.1.

Three coding defects in Sim 35's first execution — two of which produced **false "does not fire — replicates
on an independent source" verdicts from empty compound classes** — are recorded in that sim's `RESULTS.md`
§5 rather than quietly corrected. **No declared threshold was moved in any fix.**

---

## 7. Perishable status — re-verified live in this session (2026-12-25)

Ten NCT identifiers were queried against `clinicaltrials.gov/api/v2` in this session. **Status and
last-update date as returned by that API on 2026-12-25; perishable from 2026-12-26.**

| NCT | Agent / setting | Status | Last update submitted | Band |
|---|---|---|---|---|
| `NCT06178614` | JNJ-87890387, ENPP3 × CD3 bispecific, advanced solid tumours | **RECRUITING** | 2026-12-17 | F3 — **zero sarcoma studies** |
| `NCT06063681` | SR-8541A, ENPP1 inhibitor | **RECRUITING** | 2025-06-04 | F3 — zero sarcoma studies |
| `NCT04901702` | Onivyde + talazoparib or temozolomide, recurrent paediatric solid tumours | **RECRUITING** | 2026-05-18 | F2 |
| `NCT06827717` | Irinotecan liposome + temozolomide + fluzoparib, recurrent Ewing | **RECRUITING** | 2025-05-27 | F2 |
| `NCT07830667` | CBX-12 (pHLIP–exatecan, TOP1 payload), paediatric solid tumours incl. recurrent Ewing | **NOT_YET_RECRUITING** | 2026-09-18 | F3 — **the first protocol in this lane's record with *SLFN11* and Ewing sarcoma in one trial**, as a pre-specified outcome |
| `NCT04068597` | Inobrodib / CCS1477, p300/CBP inhibitor, haematological | **RECRUITING** | 2026-06-19 | F3 |
| `NCT03568656` | CCS1477, advanced solid tumours | **COMPLETED** | 2026-09-01 | F3 |
| `NCT06403436` | TT125-802, p300/CBP, solid tumours | **COMPLETED** | 2026-07-06 | ⚠ **CHANGED since v4**, which recorded ACTIVE-NOT-RECRUITING |
| `NCT05886634` | Etrumadenant + zimberelimab, dedifferentiated liposarcoma | **ACTIVE_NOT_RECRUITING** | 2026-10-19 | P2 — a different sarcoma lineage |
| `NCT03880019` | Olaparib + temozolomide, uterine leiomyosarcoma (*SLFN11* IHC pre-specified) | **ACTIVE_NOT_RECRUITING** | 2026-11-06 | P2 — a different sarcoma lineage |

**Not re-verified tonight, and carried with its original date:** the **tazemetostat worldwide withdrawal
from all indications, 2026-03-09** (v4 Top-Level Finding #2). It is a regulatory fact, not a registry
record, and no live check was run on it in this session. **Treat it as perishable from 2026-03-09 and
re-verify before any external use.** Similarly, the ENPP1/CD73/A2A statuses verified on nights 9–10 that do
not appear in the table above are **not** re-verified here.

### 7.1 `[VERIFY]` clearance performed for this version

ADR-0020 §2 forbids a `[VERIFY]` item from entering a protocol version unverified. Night 11 left four
abstract-sourced PMIDs. **All four were fetched live from NCBI E-utilities in this session (2026-12-25) via
`scripts/pubmed_fetch.py`; all four resolve, none carries a retraction publication type, and in each case
the claim attributed to it is present in the abstract.** Two attribution corrections fell out of doing so:

| PMID | Journal / year | What it says | Correction owed |
|---|---|---|---|
| **34413129** | *Mol Cancer Ther* 2021 | *SLFN11* IHC in 220 children's solid tumours: 69% overall, **90% Ewing, 100% DSRCT**; KO loses TAL/IRN sensitivity in vitro and in vivo; **no association with outcome**; a high-*SLFN11* recurrent-Ewing PDOX from a patient who failed TAL + IRN | ⚠ **Night 11 wrote that the PDOX was "rescued by BCL-xL inhibition".** The abstract states BCL-xL inhibition increased TAL + IRN sensitivity **in *SLFN11*-positive resistant tumour cells** — it does not state the PDOX itself was rescued. **Corrected here.** |
| **41883956** | *Front Oncol* 2026 | *SLFN11* IHC in 242 STS; neoadjuvant cohort (n = 33) regression correlation **rho = 0.73, p = 0.016**; independent OS/DFS association in resected disease | ⚠ **Night 11 wrote "agents not named in the abstract".** Partly wrong: **trabectedin is named** for the salvage sub-cohort (n = 22). The *neoadjuvant* agents are not named. **Corrected here.** |
| **41620417** | *Cell Death Dis* 2026 | *SLFN11* loss → **GPD2** down → glycerophospholipid biosynthesis up; **FSG67 restores SN-38 sensitivity** in an *SLFN11*-deficient Ewing model | None — as reported. P1 |
| **40560936** | *Clin Cancer Res* 2025 | Lurbinectedin + ATR inhibition (VE-822/berzosertib) synergistic in 14 STS cell lines and a UPS PDX; **low *SLFN11* reduces the synergy** | None — as reported. P2, a different sarcoma lineage |

**What this clearance does and does not do.** It verifies, against a live source, that the identifiers exist,
that they are the papers claimed, and that the attributed content is in the abstract. **Full text was not
read.** Per ADR-0020 §2 that is sufficient for claims **wholly contained in the abstract**, which all four
above are. **Any claim that would need a figure, a methods detail or a supplementary table from these papers
remains `[VERIFY]` and has not been made here.**

---

## 8. What v5 deliberately does NOT contain

`SCOPE.md` is normative and overrides every other file (ADR-0028). Where v4 appears to permit something
`SCOPE.md` forbids, **`SCOPE.md` wins and v4 is the file that needed fixing** — which, since Era-A artifacts
are preserved rather than rewritten, is done by **not carrying those sections into v5**:

- **No assessment of any individual's concurrent regimen.** v4's "Patient's Actual Self-Administered Regimen
  — Assessment" section, which rates each compound *helping / neutral / potentially concerning*, is
  **exactly the construction boundary 1 names** and is not carried forward in any form.
- **No "patient case" anchor.** v4 opens with a dated clinical narrative. v5 is anchored on
  `CASE-BASELINE.md`'s **index phenotype**, which is a research input, not a chart.
- **No dosing, and nothing a reader could execute as a dose.** Published trial dose ranges appear, where
  they appear at all, in prose, as what a trial administered.
- **No start / stop / delay / substitute / sequence instruction.** v4's `DO NOT add during active chemo` row
  is removed as written.
- **No timing anything to a particular person's treatment window.** General claims about when,
  mechanistically, a window opens or closes in this disease stay in scope; v4 Top-Level Finding #7 is
  carried as a **mechanistic timing observation about the disease**, not as a cue to act.
- **No second opinion**, and nothing here is input to a decision being made without a clinician.

**For patients and families reading this:** nothing here is medical advice and nothing here is specific to
you. If something seems relevant, the useful next step is to print it and ask an oncologist what they make
of it.

---

## 9. What this version could not establish

1. **Which driver this phenotype has.** D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs
   overlapping. Eleven nights of work did not narrow it, and the one result that bears on it most directly —
   the branch split of §1.1 — **widened** the gap between what the two branches imply. **Do not read this
   catalog as a CIC-DUX4 catalog, and do not read it as a Ewing catalog.**
2. **Whether *SLFN11* is expressed in this phenotype.** It is **predicted at ~94%** from the clinical
   course and **has never been measured**. Everything in §6 is conditional on it.
3. **Whether the immune watchdog engages this phenotype at all** (K1, §3.1) — **eleven nights, and the data
   does not exist.**
4. **Whether the strongest positive of night 11 is real or compositional.** The class-I module rise under
   p300/CBP inhibition cannot be separated from a general transcriptional collapse in a within-sample unit.
5. **Anything about surface peptide–MHC.** Every MHC-I statement in this catalog is transcript or chromatin.
6. **Anything at protein level for CD38, CD47 or ENPP3.** All three are transcript-level detections near or
   at an assay floor.
7. **Whether any of this transfers out of a plate.** Every drug-sensitivity number in §6 and §3 is a cell
   panel, and the standing CD44-persister caveat applies to all of them: established round-cell lines are
   **CD99-high**, i.e. the chemo-sensitive bulk, **systematically biased away from the persister reservoir**
   that `CASE-BASELINE.md` §4 identifies as the compartment that actually matters.

---

## 10. Forward hypotheses carried into v5

Golden rule 5: known research is the floor, not the ceiling, and the forward lane is never pruned. These are
**bold in hypothesis space and are not dressed up as evidence.** Each has an explicit falsifier.

- **FH-N6.1 — the D1 branch is transactivator-limited, not chromatin-limited.** If class-I promoters are
  competent on the CIC-DUX4 branch while the module is transcriptionally low, then **PRC2 inhibition is the
  wrong tool there** and the lever is whatever holds the transactivator down. **Falsifier:** CIC-DUX4
  material shows H3K27me3 over *HLA-B* comparable to the Ewing lines, or restoring the transactivator fails
  to raise class-I in a CIC-DUX4 model. ⚠ **The first half may be structurally untestable on current public
  data** (§3). [`Mechanistic`, 0.55]
- **FH-N10.1 — *SLFN11* sensitisation tracks interstrand-crosslinking capacity, not alkylation per se.**
  **Falsifier:** monofunctional methylators show the same association as bifunctional crosslinkers in an
  independent compound-activity resource, or MGMT status explains more variance than functionality does.
  The falsifier **ran and decided nothing by 0.0037** (§3). [`Theoretical`, 0.30]
- **FH-V.1 — *SLFN11* predicts alkylator sensitivity** (§6). **Falsifier:** no association while the assays
  have adequate dynamic range. The adequacy condition passed for the first time on night 10 and the
  criterion did not fire; the open question is **source independence**, not the statistic. [`Preclinical-Cell`, 0.80 (a)]
- **The named functional experiment that would settle `L-V34-NLRC5` either way:** a ***NLRC5* perturbation in
  a sarcoma model.** Ten nights, five concordant observational datasets, **not one functional test**.
  Searched and not found; **not retired.** Unsearched at the time of writing: ENCODE/ReMap perturbation
  registries, Connectivity Map / LINCS shRNA and overexpression libraries, and Ewing/round-cell CRISPR
  deposits beyond DepMap.

---

## 11. Where to go from here

| Question | Read |
|---|---|
| The normative boundary — what this repository is and is not | **`SCOPE.md`** |
| The index phenotype, driver posterior, cell-state read, Era-A translation table | **`CASE-BASELINE.md`** |
| Per-night confidence history, independence rule, kill criteria, promotion ladder | **`simulation-output/leads-register.md`** |
| Every finding scored on the three axes | `simulation-output/findings-ranking.md` |
| Everything v5 does not touch — the dietary track, the vector detail, the bibliography | `simulation-output/protocol-v4.md` (Era A; read via `CASE-BASELINE.md` §5) |
| What the chemotherapy response implies about cell state | `simulation-output/chemosensitivity-ddr-cellstate-layer.md` |
| The executed in-silico experiments behind every number above | `sims/00-INDEX.md` (sims 01–34) |

---

*Catalog version 5, written 2026-12-25 under an owner-lifted ADR-0020 gate. Incremental over `protocol-v4.md`
(2026-06-25); baselines v1–v4 preserved and not rewritten. Era-B document (ADR-0022). **v5 exists because v4
is misleading, not because anything cleared a breakthrough bar — nothing has.** Research simulation and
hypothesis generation only: not medical advice, not a diagnosis, not a testing or treatment recommendation.
Trial and regulatory status is perishable; §7 states what was re-verified in this session and what was not.*
