# Translational Feasibility Layer — Clinical-Trial & Regulatory Awareness

**In response to GitHub issue #9** — *"Translational Feasibility Layer: Clinical Trial and Regulatory
Awareness"* (@Cerimagic).

**Status:** framework-enhancement proposal + applied result for the current catalog
(`protocol-v1.md`). Research-simulation output, **not medical advice**, **not a recommendation to seek,
start, stop, or enroll in any therapy or trial**. The goal, exactly as the issue framed it, is to
**clearly distinguish biological plausibility from practical feasibility** — *not* to exclude
early-stage or experimental ideas (doing so would violate golden rule #5, "known research is the floor,
not the ceiling").

**Confidence:** medium-high for the regulatory/trial facts (each verified against a live source this
run and dated; see Provenance), lower for the few items flagged `[VERIFY]`. The *scoring scheme* is a
transparency aid, not a validated instrument.

---

## 1. The question, restated

The issue asks whether therapeutic hypotheses should be evaluated through a **translational feasibility
layer** that captures real-world accessibility and development maturity, so that two biologically
equivalent hypotheses are distinguished when one is in an actively recruiting Phase 3 trial, one is
preclinical, one's drug was discontinued, one is under regulatory hold, and one is approved elsewhere
and repurposable. Proposed dimensions: development stage, regulatory status, trial availability,
geographic accessibility, repurposing potential, and major translational barriers.

**Short answer: yes — and it is a distinct, third axis the framework was not tracking explicitly.** It
is also the axis most likely to *change without any new biology*, because regulatory and commercial
status move on their own timeline. This run already surfaced one such change that materially affects the
existing catalog (§5, the tazemetostat withdrawal). We add a standing feasibility-banding scheme (§3),
apply it to `protocol-v1.md` (§4), and record the headline divergences between plausibility and
feasibility (§5).

---

## 2. Where this sits — three orthogonal axes (composition, not duplication)

The framework now reasons on **three independent axes**. Conflating them is the gap each contributor
issue has identified in turn:

| Axis | Question it answers | Where it lives |
|---|---|---|
| **1. Evidence tier** (7-tier) | *What kind of evidence is this?* | `sarcoma-contract` (established) |
| **2. Confidence** (Directness / Achievability / Reproducibility / conflict) | *How much should I believe this works in CIC-DUX4 in vivo?* | `docs/08-evidence-confidence-scoring.md` — **in-flight in PR #16 / issue #8, not yet merged** |
| **3. Translational feasibility** *(this layer)* | *Could a patient actually access it, and how soon?* | this document (issue #9) |

**Critical delineation vs. the issue-#8 axis.** The issue-#8 confidence rubric contains an
**"Achievability"** sub-axis — but there it means *can the active molecular concentration be reached in
vivo by the proposed route* (a pharmacokinetic/biological question; the canonical dietary
concentration-mismatch failure). **This layer's "feasibility" is different and complementary**: it is
the *clinical-development and regulatory access* question — is there a marketed drug, an open trial, a
jurisdiction. The two do not collide:

- A BRD4 **degrader** could be biologically high-achievability (engages target, defeats wash-back —
  high on axis 2) yet translationally **F4** here because every clinical BET program has contracted
  (low on axis 3).
- **Omega-3 / vitamin D** are translationally **F1** (in any grocery store) yet low-confidence on axis
  2 (concentration mismatch, no CIC-DUX4 data).

So feasibility is **not** a proxy for plausibility, and a low feasibility band is **not** a reason to
drop a hypothesis — it is a reason to *label* it honestly. The two-lane rule from PR #16 carries over
verbatim: **feasibility annotates the confirmatory lane for clinician/patient awareness; it never prunes
the Forward-Hypotheses lane.** A concept-only idea (F5) can still be the most valuable forward
hypothesis.

---

## 3. The feasibility scheme (the framework layer)

For every confirmatory-lane intervention, record the issue's six dimensions. Collapse
**development-stage + regulatory-status + trial-availability** into a single **Feasibility Band** (bands,
not false-precision numbers — same rationale as PR #16 §3); keep **geography, repurposing, and barriers**
as explicit columns.

| Band | Definition (access path *for a patient with this disease*) |
|---|---|
| **F1 — Accessible now** | Approved & marketed in ≥1 major jurisdiction; an on-label-adjacent, off-label, or expanded-access route plausibly exists. |
| **F2 — Accessible via trial / named-patient** | Not approved for this use, but in **active human trials** (ideally enrolling a relevant population) or reachable via expanded-access/compassionate-use. |
| **F3 — In development, no clear route here** | Clinical-stage somewhere, but no trial open to this disease/geography and no access path. |
| **F4 — Discontinued / withdrawn / on hold** | Mechanism may be strong, but the **access path is closed** — program halted, drug withdrawn, or under regulatory hold. The issue's explicit "discontinued / FDA-EMA hold" case. |
| **F5 — Concept only** | No clinical-stage agent exists (preclinical/theoretical). |

**Banding is jurisdiction- and time-stamped.** FDA ≠ EMA ≠ PMDA access can differ for the *same* drug,
and a band can change overnight on a regulatory action (the tazemetostat case below moved
F1→F4 in the US in March 2026 with no change in biology). Every band carries an "as of" date.

**Design principle (ties to issue #8 / PR #16):** a hypothesis whose only access path is F4/F5 should be
displayed with that label adjacent to its evidence tier, so a reader never mistakes "mechanistically
attractive" for "obtainable." Uncertainty/closure on the feasibility axis attenuates *display
prominence in the confirmatory lane*, not the idea's place in the forward lane.

**Why an F3/F4 closure happened matters as much as the band (issue #9 follow-up).** An F4 band says
*access is closed* but not *why* — and "discontinued/withdrawn" must never be read as **biological
invalidation**. The companion [feasibility-attrition-reason extension](feasibility-attrition-reason-extension.md)
(ADR-0013) adds an **attrition-reason annotation (R0–R5)** — never-developed (R0) / target-invalidated
(R1) / trial-efficacy-failure (R2) / subgroup-dilution (R3) / regulatory action (R4) / commercial
deprioritization (R5) — and the decoding rule that **only R1 (and a biomarker-enriched R2) carries
negative biological information**; R3/R4-commercial/R5 are biology-silent. It is an annotation on this
axis, **not a new scoring axis**.

---

## 4. Applied to `protocol-v1.md` (Clinical / Experimental track) — as of June 2026

Every regulatory/trial fact below was checked against a live source this run (Provenance). Bands are
**US-centric unless noted**; EMA/PMDA divergence is called out because this patient's geography is not
encoded and access differs by jurisdiction. **Evidence tier (axis 1) is unchanged from the catalog;
this table adds axis 3 only.** Nothing here is a recommendation to obtain, enroll in, or avoid any of it.

| Intervention (vector) | Feasibility band (as of Jun 2026) | Development stage / regulatory status | Trial availability | Geography | Repurposing route | Major translational barrier |
|---|---|---|---|---|---|---|
| **Tazemetostat — EZH2i** (V3→V4) | **REVISED 2026-12-27 → F5-US, F5-EU** (was *"F4 (US), **F3 (EU)**"* — **the EU band was wrong and is corrected, not retracted**; see the dated block "§Night-15 correction") | FDA accelerated approval epithelioid sarcoma (2020-01-23) + FL (2020-06-18); **FDA approval of NDA 211723 withdrawn EFFECTIVE 2026-06-22** (Federal Register 2026-12367, 91 FR 37120). **EU: no marketing authorisation ever — and the orphan designations were never for any sarcoma** | Withdrawal followed the SYMPHONY-1 second-primary-malignancy signal; all trials and expanded-access programmes discontinued | US (closed), EU (**never authorised**) | Off-label route **closed** — withdrawal of approval, not merely of marketing | **Second primary malignancies** in the SYMPHONY-1 *combination*, cited in the withdrawal notice itself; see §5.1 and the night-15 block |
| **Valemetostat — EZH1/2i** (V3→V4; alternative to tazemetostat) | **F2 (trials), F1 (Japan only, distant indication)** | Approved **Japan** (EZHARMIA): aggressive ATL 2022-09, R/R PTCL 2024-06; no US/EU approval | Solid-tumor trials recruiting (NCT06244485 + DXd-ADC combos; NCT07303387; pediatric NCCH1904 showed activity in **INI1-negative** tumors) | Japan (approved); US/EU trial-only | Hematologic→solid-tumor trial expansion | No CIC-DUX4 data; geography; combos are with ADCs, not standalone |
| **Entinostat — class-I HDACi** (V3→V4) | **F3** | No approval anywhere; pivotal breast trial (E2112, +exemestane) did **not** meet OS `[VERIFY]` | Earlier-phase combos persist `[VERIFY]` | — | — | Repeated late-phase failures; narrow window |
| **Vorinostat — pan-HDACi** (V3→V4) | **F1 (US), F4/none (EU)** | FDA CTCL approval 2006; **not approved in EU** (application withdrawn) `[VERIFY EU specifics]` | Investigator trials in solid tumors exist | US (CTCL), not EU | CTCL→off-label | Toxicity overlap with ifosfamide; pan-HDAC non-selectivity |
| **BET inhibitors as a class** (V1/V3/V4) | **F3–F4** ⬇ | Class has **contracted sharply**: BMS-986158/ezobresib **dropped by BMS**; **AbbVie exited** BET; **birabresib** GBM trial **terminated** (lack of activity); **molibresib** development **halted** | **ZEN-3694 is the main survivor** — FDA Fast Track + Orphan Drug (NUT carcinoma, +abemaciclib); +niraparib NCT06161493 | US-centric trials | None approved → trial-only | On-target toxicity (thrombocytopenia/GI); reversible occupancy; **no BETi is approved anywhere** |
| **CDK4/6 inhibitors** (palbociclib/ribociclib/abemaciclib) (V1/V3) | **F1 (HR+/HER2− breast ONLY) · F2 for this phenotype** | FDA + EMA approved HR+ breast (2015–2017) | Sarcoma trials small/mixed; abemaciclib in combos. **Re-verified live 2026-12-27: `NCT04040205` RECRUITING but it REQUIRES a CDK-pathway alteration that has never been measured in this phenotype; CAMPFIRE (`NCT05440786`) is Ewing-ONLY and ACTIVE_NOT_RECRUITING** | US + EU + more | Breast→off-label/basket | Cytostatic-only; CCNE1 bypass; additive myelosuppression with ifosfamide. ⚠ **BAND QUALIFIED night 16 — it was an unqualified `F1`, and `F1` means accessible NOW, which is true for HR+/HER2− breast and not for this phenotype.** ⚠ **And the rationale beneath it is weaker than this row implied: "CDK4 is driver-robust" is WITHDRAWN — `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix, confirmed in a second resource (Cell Model Passport `SIDM01173`: `"crispr_ko_available": false`).** ⚠ `CCNE1` bypass is **not hypothetical on this branch**: Sim 41 puts `CCNE1` **above the Ewing maximum in all three CIC-DUX4 lines**. **Not a treatment recommendation and not about any individual** (`SCOPE.md`) |
| **Azacitidine / decitabine — DNMTi** (V3→V4) | **F1** | FDA + EMA approved MDS/AML | Solid-tumor immune-priming trials exist | US + EU + more | MDS/AML→off-label/trial | Solid-tumor efficacy unproven; myelosuppression |
| **Pembrolizumab / nivolumab ± ipilimumab** (V4) | **F1** | FDA + EMA approved across many indications | SARC028 (NCT02301039) + successors done; sarcoma trials ongoing | US + EU + more | Broad→off-label/basket | Modest sarcoma monotherapy ORR; needs V3 MHC-I priming |
| **N-803 / nogapendekin alfa inbakicept (Anktiva) — IL-15 superagonist** (V4 NK) | **F1 (US), F2/F1 (EU pending)** | **FDA approved 2024-04-22** (NMIBC + BCG, CIS); **EMA CHMP positive opinion** for conditional MA | Solid-tumor combo trials exist | US (approved); EU advancing | NMIBC→off-label/trial | Approved indication is intravesical NMIBC — systemic-solid-tumor route is trial-stage |
| **Personalized neoantigen mRNA vaccine** (V940/mRNA-4157 *intismeran autogene*; BNT122) (V4) | **F2** | **Phase 3 recruiting** — V940-001/INTerpath-001 (melanoma), INTerpath-002 (NSCLC); KEYNOTE-942 5-yr RFS HR 0.510 (Jan 2026) | Phase 3 enrolling, but in **melanoma/NSCLC**, not sarcoma | Global Phase 3 sites | Platform repurposable to any solid tumor with tissue | Indication-distant; **needs tumor tissue**; anti-PEG titer caveat (catalog §mRNA); manufacturing lead-time |
| **Adoptive NK transfer** (V4 NK) | **F2 (heme) / F3 (solid sarcoma)** | Clinical-stage in heme; solid-tumor sarcoma is early | Heme trials; few solid-sarcoma trials | Specialized centers | Heme→solid (unproven) | Solid-tumor trafficking/persistence; manufacturing |
| **CIC-DUX4 junction ASO / PROTAC / junction vaccine / CAR-T / TCR-T** (V3/V4) | **F5** | No clinical-stage agent | None | — | — | Undruggable-TF + solid-tumor delivery; **fusion-confirmed only — POSSIBLY INAPPLICABLE to this fusion-unconfirmed patient** |
| **Transcriptional-condensate disruptors** (V3, forward) | **F5** | Preclinical concept only | None | — | — | CIC-DUX4 condensate behavior uncharacterized |

**Naturally-Achievable track (diet/supplements):** all **F1 on access** (grocery-store / OTC) — but
that high feasibility is exactly why the catalog's honesty lives on axes 1–2 (concentration mismatch,
no CIC-DUX4 data, the curcumin-piperine/CYP3A4–ifosfamide interaction). **F1 access ≠ established
benefit** — the clearest illustration of why feasibility must stay orthogonal to plausibility, not
collapse into it.

**Disease-specific trial note (rare positive):** a Phase II of **regorafenib** in metastatic bone/soft-tissue
sarcomas (**NCT02389244**, REGOBONE Cohort E) includes a **CIC-rearranged cohort** — one of the very few
registered trials to name this entity rather than fold it into an undifferentiated basket. Tier for
regorafenib in CIC-rearranged: `Clinical-Trial`. **Status updated 2026-06-13:** the trial is
**`ACTIVE_NOT_RECRUITING`** (primary completion 2024-10-25; completion 2026-03-11; last update
2025-09-16) and the **CIC Cohort-E efficacy results are not yet published / not posted** — so this entry
is **results-pending**, *not* a negative result (ClinicalTrials.gov API, accessed 2026-06-13). For the
full answer to "was it deprioritized?" — and the **attrition-reason taxonomy (R0–R5)** that distinguishes
a commercial/safety/diluted closure from genuine biological invalidation — see the
[feasibility-attrition-reason extension](feasibility-attrition-reason-extension.md) (issue #9 follow-up /
ADR-0013). Short version: results-pending + mechanism not driver-directed, **not** negative efficacy.

---

## 5. Headline findings — where feasibility and plausibility diverge

### 5.1 The catalog's central bridge agent changed access status (the load-bearing finding)
`protocol-v1.md` Top-Level Finding #2 names **tazemetostat (EZH2i) restoring MHC-I as "the cleanest
V3→V4 bridge … the catalog's central cross-vector dependency,"** and Top-Level Finding #1's strongest
rival rests on the EZH2i route. As of **2026-03-09**, **Ipsen voluntarily withdrew tazemetostat
(Tazverik) from all approved US indications** (epithelioid sarcoma + follicular lymphoma) after the
**SYMPHONY-1** combination trial raised a **secondary-hematologic-malignancy** signal that an
independent monitoring committee judged might outweigh benefit. Two things must be stated precisely:

- **This is a commercial/voluntary market withdrawal by the manufacturer, not an FDA revocation of the
  approval or a finding that EZH2 inhibition is wrong.** The *mechanism* (PRC2/EZH2 → APM/MHC-I
  de-repression) is unchanged; the *access path in the US* closed.
- **It was never EMA-approved** (US-only as of early 2025), so EU access was already trial-only.

**Consequence for the catalog (axis 3 only; axes 1–2 unchanged):** the single most-cited clinical agent
in the catalog moved **F1 → F4 (US)** with no biological news. The mechanism survives; the *named drug*
does not, in its main jurisdiction. The constructive substitution is the **EZH2/EZH1 class, not the
molecule**: **valemetostat** (Japan-approved for ATL/PTCL; active solid-tumor and pediatric
INI1-negative trials) keeps the *mechanism* reachable via trials — at lower feasibility (no US/EU
approval, no CIC-DUX4 data). This is precisely the issue's thesis: a biologically central hypothesis
can have its practical footing shift overnight, and the framework should see it.

### 5.2 The "strongest mechanistic entry point" sits on a contracting clinical pipeline
Top-Level Finding #1 calls **BRD4/BET inhibition the strongest mechanistic entry point**. On axis 3, the
clinical BETi field has **contracted sharply**: BMS dropped ezobresib/BMS-986158, AbbVie exited the
space, birabresib's GBM trial was terminated for lack of activity, and molibresib development halted.
**No BET inhibitor is approved anywhere**, and the main surviving clinical asset is **ZEN-3694** (Fast
Track/Orphan in NUT carcinoma, in combinations). So the catalog's strongest *mechanism* is, today, among
its weaker *access* stories — F3–F4, not F1. The honest read: pursue BRD4 biology, but expect the route
to be a single trial-stage asset or a degrader concept (F5), not an off-the-shelf drug.

### 5.3 Where feasibility is genuinely favorable (and why that is not the same as "best")
The highest-feasibility clinical entries are the **repurposable approved drugs** — CDK4/6 inhibitors,
azacitidine/decitabine, checkpoint antibodies (all **F1**, FDA+EMA) and **N-803/Anktiva** (US-approved
2024, EMA advancing). These have real off-label/basket access. But each is **modest or unproven in
CIC-DUX4** on axes 1–2 (CDK4/6i cytostatic + CCNE1 bypass; checkpoint monotherapy modest in sarcoma;
N-803's approved route is intravesical, not systemic). **High feasibility + modest plausibility is a
different object from low feasibility + high plausibility** — and the whole point of separating the axes
is to keep the reader from averaging them into a single misleading score.

### 5.4 The most developmentally mature *platform* is indication-distant
The personalized **neoantigen mRNA vaccine** platform (V940/intismeran autogene; BNT122) is the most
trial-mature immunotherapy concept relevant to V4 — **Phase 3 recruiting** with positive 5-year
melanoma data (HR 0.510). But it is **F2, not F1**, for this patient: the trials are in melanoma/NSCLC,
it needs tumor tissue, and the catalog's anti-PEG caveat applies. Platform maturity ≠ access for *this*
disease.

---

## 6. Forward feasibility hypotheses (idea-generation lane — exempt from feasibility pruning)

Tagged `Theoretical`; these are *access-path* hypotheses, not biological claims. They illustrate that a
feasibility layer can also generate ideas, not only flag closures.

1. **[Forward Hypothesis] Treat the EZH2 *mechanism* as the durable target and the *molecule* as
   swappable.** With tazemetostat's US access closed, re-anchor the V3→V4 bridge on the EZH2/EZH1
   *class* via **valemetostat** solid-tumor trials (incl. the pediatric INI1-negative arm that is
   mechanistically adjacent to BAF-related dependencies). Falsifier/test: confirm a PRC2 dependency and
   MHC-I induction in a CIC-DUX4 model under valemetostat before treating feasibility as transferable
   from tazemetostat. *This keeps the catalog's central bridge alive on axis 1–2 while honestly
   re-banding axis 3.*
2. **[Forward Hypothesis] Use the rare disease-named cohort as the realistic enrollment surface.** The
   regorafenib CIC-rearranged cohort (NCT02389244) shows dedicated cohorts *do* occasionally exist;
   the highest-feasibility forward move for any V1/V3 candidate is to seek **basket/umbrella trials with
   a molecularly-defined fusion-sarcoma stratum** rather than a CIC-DUX4-dedicated trial (which the
   rarity makes near-impossible — counterfactual-trial-forensics cross-cutting §). Test: map current
   sarcoma baskets for fusion-defined strata that would admit a fusion-unconfirmed case.
3. **[Forward Hypothesis] Maintain a standing "regulatory-watch" trigger on the catalog's load-bearing
   agents.** Because feasibility moves without biology (this run caught a 3-month-old withdrawal),
   the highest-value low-cost addition is a periodic re-check of the ≤5 most-cited clinical agents'
   status. Test: re-run §4's verification on a cadence; a band change (e.g., an EMA approval, a clinical
   hold) is the trigger to revise the clinician brief.

---

## 7. What this layer does **not** do (honest limitations)

- **It is not a recommendation to enroll, obtain, or avoid anything.** Bands describe the *access
  landscape*, not what this patient should do — that is the oncologist's decision.
- **It ranks access, not benefit.** F1 ≠ "works"; F5 ≠ "worthless." The dietary track is F1 and mostly
  low-confidence; junction ASOs are F5 and (if the fusion were confirmed) high-plausibility.
- **Jurisdiction- and date-stamped, and perishable.** Every band is "as of June 2026" and US-centric
  unless noted. Regulatory status changes; the tazemetostat case is the proof. Re-verify before any use.
- **It does not gate the forward lane.** Per golden rule #5 and PR #16's two-lane rule, low feasibility
  never removes a hypothesis from idea-generation.
- **`[VERIFY]` items are not asserted.** Entinostat's pivotal-trial outcome, vorinostat's precise EU
  status, and the regorafenib cohort's current recruitment were not fully confirmed this run and are
  flagged, not stated as fact.
- **Atypical-case flag unchanged.** The fusion-unconfirmed status makes the **F5** junction-specific
  rows POSSIBLY INAPPLICABLE regardless of feasibility; the fusion-agnostic rows (EZH2-class, BET,
  CDK4/6, DNMTi, checkpoint, NK, dietary) remain in-scope.
- **No new biology, no fabricated citations.** Every accession/approval is sourced (§Provenance) or
  flagged `[VERIFY]`.

**Evidence tier of this layer:** `Established` for the verified regulatory/trial facts (FDA/EMA/PMDA
actions and registered trials, each cited); the *scheme itself* is a transparency/prioritization tool,
not evidence about the patient.

---

## Provenance — sources verified this run (June 2026)

- **Tazemetostat FDA approvals:** epithelioid sarcoma accelerated approval 2020-01-23; follicular
  lymphoma 2020-06-18 (FDA; *FDA granted accelerated approval to tazemetostat for follicular lymphoma*).
- **Tazemetostat US market withdrawal:** Ipsen, **2026-03-09**, all approved US indications, SYMPHONY-1
  secondary-hematologic-malignancy signal; **commercial/voluntary withdrawal, not an FDA revocation**
  (OncLive, *FDA Indications for Tazemetostat … Are Voluntarily Withdrawn*; CancerNetwork,
  *Tazemetostat Withdrawn From Follicular Lymphoma, Sarcoma Markets*, 2026-03-09).
- **Tazemetostat EU status:** not EMA-approved / US-only as of early 2025 (everyone.org,
  *Tazemetostat's EMA approval*). `[VERIFY any post-2025 EU filing]`.
- **Valemetostat (EZHARMIA, DS-3201):** Japan approval aggressive ATL 2022-09, R/R PTCL 2024-06; dual
  EZH1/2; solid-tumor trials NCT06244485 (+DXd ADCs), NCT07303387, pediatric NCCH1904 (INI1-negative
  activity) (Daiichi Sankyo; OncLive; *Valemetostat Tosilate: First Approval*, Drugs 2022, PMID
  36310058).
- **N-803 / nogapendekin alfa inbakicept (Anktiva):** FDA approval **2024-04-22** (NMIBC + BCG, CIS,
  QUILT-3.032); EMA CHMP positive opinion for conditional MA (FDA; OncLive; Urology Times).
- **BET inhibitors:** BMS dropped BMS-986158/ezobresib; AbbVie exited BET (oncologypipeline/ApexOnco,
  *Bristol backs out of BET inhibition*); birabresib GBM trial terminated for lack of activity
  (ClinicalTrials.gov NCT02296476); molibresib development halted (JNCI Cancer Spectrum 2020); ZEN-3694
  FDA Fast Track + Orphan in NUT carcinoma (+abemaciclib), +niraparib NCT06161493 (Zenith Epigenetics;
  OncLive; CancerNetwork). Class review: *Bromodomain inhibitors a decade later*, Br J Cancer 2020.
- **V940 / mRNA-4157 (intismeran autogene):** Phase 3 V940-001/INTerpath-001 (melanoma) + INTerpath-002
  (NSCLC) recruiting; KEYNOTE-942/mRNA-4157-P201 5-year RFS HR 0.510 reported Jan 2026 (Merck/Moderna
  press releases; CancerNetwork).
- **Regorafenib CIC-rearranged cohort:** Phase II NCT02389244, cohort for CIC-rearranged sarcoma
  (ClinicalTrials.gov). `[VERIFY current recruitment status]`.
- **CDK4/6i, azacitidine/decitabine, pembrolizumab/nivolumab/ipilimumab:** FDA + EMA approvals in their
  on-label indications — `Established` common knowledge, consistent with `protocol-v1.md` Clinical track.
- **Vorinostat:** FDA CTCL 2006; not EU-approved — `[VERIFY EU specifics]`. **Entinostat:** no approval;
  pivotal breast outcome `[VERIFY]`.

*Decision record:* this layer is adopted via
[ADR-0003](../docs/adr/0003-translational-feasibility-layer.md) (issue #9 / PR).

*No new biology, no fabricated citations, not medical advice. Bands are jurisdiction- and date-stamped
(as of June 2026) and perishable — re-verify before any external use.*

---

# ⚠ BAND REFRESH — 2026-12-19 (supersedes the June-2026 bands above)

> **Read this section before using any band above.** Bands in the main body are stamped **June 2026** and
> **7 of 10 re-checked perishable statuses had changed.** The rows above are **preserved, not rewritten**
> (they record what was true in June); this block is the current state. All statuses below were verified
> against **ClinicalTrials.gov API v2** and regulatory sources on the dates given.
>
> Research simulation only — **not medical advice, not a treatment recommendation.** A band is an *access*
> judgement, never an endorsement.

## Changed bands

| Item | June 2026 | **2026-12** | What changed | Verified |
|---|---|---|---|---|
| **RP1 / vusolimogene oderparepvec (Tudriqev)** — oncolytic HSV-1 (M4 / V4) | **F4** "twice-rejected FDA path" | **F2-US** ⬆⬆ | **FDA accelerated approval 2026-08-06** after two CRLs. The catalog's "twice-rejected" framing is **obsolete**. | **RE-VERIFIED 2026-12-20 against two primary FDA surfaces — the caveat is cleared and this band may now enter a `protocol-vN.md`.** FDA CBER product page `fda.gov/vaccines-blood-biologics/tudriqev` (approval date **August 6, 2026**) and openFDA SPL `openfda.brand_name:TUDRIQEV` → **BLA 125827**, generic `VUSOLIMOGENE ODERPAREPVEC-WTPG`, Replimune Inc., route **intratumoral**, SPL effective **2026-08-17**, accelerated approval. **Scope limit now explicit: the indication is unresectable advanced cutaneous melanoma in combination with nivolumab after progression on a PD-1-blocking regimen — there is no sarcoma indication, so any sarcoma use is off-label.** **Registry correction:** Drugs@FDA was the wrong place to look — BLA 125827 is a **CBER** therapeutic biologic and returns `NOT_FOUND` from `api.fda.gov/drug/drugsfda` and from `accessdata.fda.gov/.../daf?ApplNo=125827`. Use the CBER product list, the Purple Book or the SPL. |
| **Tazemetostat** — EZH2i (V3→V4) | **F4 (US), F3 (EU)** | **F5-global** ⬇⬇ | All trials **and** all expanded-access programs discontinued; in the EU it was **never authorised at all** — orphan designation removed from the Union Register, **April 2026**. Dual attribution **R4 + R2**. | 2026-12-18 |
| **N-803 / nogapendekin alfa inbakicept (Anktiva)** — IL-15 superagonist (V4 NK) | **F1 (US), F2/F1 (EU)** | **F1-US, and now with a first sarcoma route** | Label expanded **2026-10-14**; **first sarcoma trial** `NCT07261657` — **RECRUITING**, synovial sarcoma + myxoid/round-cell liposarcoma. Not this entity, but the nearest sarcoma route this agent has ever had. | API v2, **2026-12-19**: `RECRUITING`, last update 2026-12-11 |
| **Inobrodib** — p300/CBP **bromodomain** inhibitor | F3 (phase 1/2) | **F2** ⬆ | Advanced to **phase 3**. | 2026-12-18 |
| **TT125-802** — p300/CBP bromodomain inhibitor | F3 | **F3→F4 (watch)** | Trial **completed with no results posted**. Not a failure signal on its own; a reporting gap. | 2026-12-18 |
| **NTX1088** — anti-PVR (V4) | F2/F3 | **F3** ⬇ | **Enrolment closed.** | 2026-12-18 |
| **REGOBONE Cohort E** (`NCT02389244`) — regorafenib, incl. a **CIC-rearranged** cohort | F2 "results pending" | **F4 — closed and still unreported** | Status now **`COMPLETED`** (last update 2026-07-21) with *CIC-Rearranged Sarcoma* among its conditions, **14+ months with no posted results**. Still **not** a negative-biology signal (see the attrition extension). | API v2, **2026-12-19** |
| **T-VEC + pembrolizumab** (`NCT03069378`) | ORR 30% (catalog) | **confirmed 13/41 = 31.7%** | Registry results now posted and **consistent** with the catalog's recorded figure. Status `ACTIVE_NOT_RECRUITING`, last update 2026-07-17. | API v2, **2026-12-19** |

## Trials this layer did not carry — CIC-rearranged sarcoma specifically

Queried `clinicaltrials.gov/api/v2` on `query.cond="CIC-rearranged sarcoma"`, **2026-12-19**. Four studies
name the entity; **three of them are not in the catalog**:

| NCT | Status (2026-12-19) | What it is | Band |
|---|---|---|---|
| **NCT06414434** | `ACTIVE_NOT_RECRUITING` | **BTX-A51** (CK1α/CDK7/CDK9 inhibitor) phase 1 pilot, n=24 est., in MDM2-amplified / myxoid liposarcoma **and CIC-rearranged sarcoma**. Start 2024-09-30, est. completion 2027-06-01. **The only CIC-named interventional study of a targeted agent in the registry.** | **F3** — enrolment closed, results pending |
| **NCT07089992** | `RECRUITING` | **URSa-1**, a phase 2 **minibasket of pembrolizumab in ultra-rare sarcomas**, n=32 est., start 2025-12-04. | **F2** — an open route, subject to eligibility |
| **NCT06820957** | **`TERMINATED`** | Randomized phase 2/3 **vincristine–irinotecan–regorafenib added to VDC/IE**. Terminated; **`whyStopped` = "Drug supply issues"**; actual enrolment **2** of a planned phase-2/3 cohort. | **F4** — but **R5 (commercial/logistics)**, explicitly **not** R1/R2. **No negative biology.** |
| **NCT02389244** | `COMPLETED` | REGOBONE — see above. | F4 (unreported) |

> **The BTX-A51 study is the most notable gap.** It is the one registry trial that names CIC-rearranged
> sarcoma as a target population for a targeted agent, and the catalog does not carry it. It is
> **CDK9-adjacent**, which connects to the independent 2026 literature signal on **CDK2 + CDK9/MYC in
> CIC-rearranged sarcoma**. Enrolment is closed, so it is not an access route for this patient — it is an
> **evidence** route, and its readout should be watched.

**Era-B note.** Under `CASE-BASELINE.md` §5a as corrected on 2026-12-19, CIC-named trials are weighted at
the **D1+D2 posterior (~0.42, up from ~0.36)** — their relevance rose slightly with the driver correction,
and the Ewing/round-cell basket routes (`NCT07089992`, `NCT07261657`) keep their up-weighting. Neither is
"in this tumour".

*Band refresh verified 2026-12-19 (ClinicalTrials.gov API v2) and 2026-12-18 (regulatory, Lane B).
Perishable — re-verify before any external use. Not medical advice.*

---

## Dated correction block — 2026-12-21 (night 5). The body above is NOT retro-edited.

> Added under the ADR-0009 maintenance rule, in the same change as `evidence-refresh-2026-12.md`
> **Addendum D**, which carries the full provenance. **Perishable — re-verify before any external use.
> Not medical advice and not a treatment recommendation.**

### The EZH2-inhibitor class is not stranded: `zeprumetostat` is approved

**`zeprumetostat`** — oral, selective small-molecule **EZH2** inhibitor, Jiangsu Hengrui Pharmaceutical —
received **conditional approval in China in August 2025** for adults with **relapsed/refractory peripheral
T-cell lymphoma** after ≥ 1 prior line (**PMID 41410728**, *Drugs* 2026;86(3):391–396,
doi `10.1007/s40265-025-02271-0`; abstract read verbatim 2026-12-21). A phase-2 study in r/r **cutaneous**
T-cell lymphoma, **NCT07854639**, is `NOT_YET_RECRUITING` with start **2026-10-31**.

| | Band | Basis |
|---|---|---|
| **tazemetostat** (the molecule) | **F5-global — UNCHANGED** | all trials and expanded-access programs discontinued; never authorised in the EU |
| **EZH2 inhibition as a class/node** | **F5 → F3** | an approved agent exists (China, conditional) plus **valemetostat** (EZH1/2i, approved Japan — §F2 row above) and a recruiting phase 2 |
| **`zeprumetostat` for THIS case** | **F4** | **China-only, conditional, non-sarcoma indication.** Not an access route for a patient outside China; **no FDA or EMA status was checked** |

**What this changes and what it does not.** Tier and mechanism are untouched. What changes is the
inference the catalog had started to draw from tazemetostat's collapse — §5 and the "re-anchor the V3→V4
bridge" note at the end of the body read as though the EZH2 route were pharmacologically closed. **It is
not.** This matters directly to **Sim 17** (2026-12-21), which found that EZH2 inhibition de-represses an
MHC-I presentation program in Ewing lines: that node now has a clinical-stage class behind it.
**`[VERIFY]`**: the mechanism is sourced to an authoritative secondary review rather than a label, and the
regulatory detail has not been checked against a Chinese NMPA primary source.

### MCL1 inhibitors: F4–F5 and deteriorating

ClinicalTrials.gov API v2, 2026-12-21: **BRD-810 returns no registered study at all**; AMG 176 (×3),
AZD5991, ABBV-467 and S227928 are all **TERMINATED**; S64315/MIK665 studies **COMPLETED** with the
`NCT04702425` combination terminated for "business reasons". **No approved or actively-recruiting MCL1
asset was identified.** The DUX4/MCL1 "re-arm" line was already on hold as **driver-contingent**
(golden rule 9) and dropped out of 99.1% of Sim 10's sweeps; it is now **also pharmacologically stranded**,
which is a second and independent reason to keep holding it.

*Correction block verified live 2026-12-21 (ClinicalTrials.gov API v2 + NCBI E-utilities). The bands in
the body above were verified 2026-12-19/18 and are superseded only where this block says so.*

---

## Dated correction block — 2026-12-27 (night 15). The body above is revised, NOT retracted.

> Added under the ADR-0009 maintenance rule, on an owner decision of 2026-12-26 that this layer's **EU
> band for tazemetostat be revised to the regulator record rather than the layer being retracted**. Every
> fact below was read from a **primary regulator source in this session**; nothing is carried forward from
> an earlier night unchecked. **Perishable from 2026-12-28 — re-verify before any external use. Not
> medical advice and not a treatment recommendation.**

### 1. The US withdrawal: the date in this repository was wrong, and it conflated three events

The repository carried **2026-03-09** as the date tazemetostat's "US indications were withdrawn." That is
the date of **Ipsen's market-withdrawal announcement**, a company action. The **FDA withdrawal of approval
is a separate, later, regulatory act**, and the primary record pins it precisely:

| Date | Event | Source |
|---|---|---|
| 2020-01-23 | FDA accelerated approval, NDA 211723, **epithelioid sarcoma** | the withdrawal notice, recounting the approval history |
| 2020-06-18 | FDA accelerated approval, **two follicular-lymphoma indications** (under Type 9 NDA 213400, administratively closed at approval; indications inherited by parent NDA 211723) | ditto |
| **2026-03-06** | **Epizyme notified FDA** of the increased rate of second primary malignancies in the TAZVERIK arm of **SYMPHONY-1 (EZH-302)** — the trial required to confirm the two FL indications — **and, at the same time, that it was withdrawing TAZVERIK from marketing in the United States** | ditto, verbatim |
| **2026-03-09** | **Ipsen's market-withdrawal announcement.** A company announcement, not the FDA action | trade press. **HUTCHMED acted the same day for China/HK/Macau and Eisai separately on 2026-03-19 for Japan** — which is why **"worldwide" is overstated and has been dropped** |
| 2026-04-16 / 2026-04-20 | FDA met Epizyme to discuss voluntary withdrawal; FDA then requested in writing that Epizyme waive the expedited withdrawal procedures of FD&C Act § 506(c)(3)(B) | the notice |
| 2026-04-30 | Epizyme's letter asking FDA to withdraw approval of NDA 211723 under 21 CFR 314.150(d), waiving expedited procedures | the notice |
| **2026-06-22** | **FDA APPROVAL WITHDRAWN — the effective date, all three indications.** Verbatim: *"Approval is withdrawn as of June 22, 2026."* Stated reason: the increased rate of second primary malignancies in the confirmatory trial | **Federal Register doc 2026-12367, 91 FR 37120–37121**, Notice, Docket FDA-2026-N-6402, filed 6-18-26; **read in full live 2026-12-27** |

**Use 2026-06-22.** The distinction is not pedantry: withdrawal of *approval* closes the off-label route
that withdrawal of *marketing* alone would not, which is why the band moves to **F5-US** rather than F4.

> ⚠ **METHOD NOTE, and it generalises beyond this drug: openFDA LAGS the Federal Register.** Checked
> 2026-12-26: `drug/drugsfda.json` read only `marketing_status: "Discontinued"` for NDA211723 with **no
> 2026 withdrawal submission at all**; `drug/label.json` served an **effective 2026-04-29 label still
> carrying BOTH indications**; `drug/ndc.json` carried a forward-dated `marketing_end_date` of
> **2029-04-30**. **An openFDA-only check misses this withdrawal entirely.** For a withdrawal of approval,
> go to the Federal Register. This note is why night 14 was right to record the substance as supported and
> the date as uncorroborated rather than editing either.

### 2. The EU band — corrected from the Community Register, and it is narrower than previously recorded

Read live 2026-12-27 from the **EU Community Register of orphan medicinal products** (the register's own
JSON datasets, both the active and not-active lists, plus each designation's own detail page) and from the
**Community Register of authorised human medicinal products**:

| Designation | Indication | Sponsor / designated | Status read 2026-12-27 | Removal |
|---|---|---|---|---|
| `EU/3/18/2004` | diffuse large B-cell lymphoma | Ipsen Pharma / 2018-03-21 | **WITHDRAWN** | "Removal of orphan designation from Community Register", procedure closed **2026-04-10** |
| `EU/3/18/2005` | **follicular lymphoma** | Ipsen Pharma / 2018-03-21 | **ACTIVE — still listed** | **none** |
| `EU/3/18/2006` | malignant mesothelioma | Ipsen Pharma / 2018-03-21 | **WITHDRAWN** | "Removal of orphan designation from Community Register", procedure closed **2026-04-10** |

**Three findings, and two of them correct our own correction:**

1. **There is no EU marketing authorisation.** The authorised human-medicines register returns **zero**
   entries for tazemetostat or TAZVERIK, and all three orphan designations carry an **empty linked-product
   field**. `F3 (EU)` in the June table implied an EU access route one rung better than the US one. **There
   has never been an EU route at all → F5-EU.** This is the substantive correction and it is the one the
   owner asked for.
2. **"The orphan designation was withdrawn in April 2026" is TWO OF THREE, and the date is 2026-04-10** —
   not "April 2026" generally, and not all of them. **`EU/3/18/2005` (follicular lymphoma) is still
   active.** An orphan designation surviving a withdrawal of approval is not a contradiction — designation
   and authorisation are different instruments — but a reader told "the designation was withdrawn" would
   get the register wrong.
3. **None of the three EU designations was for a sarcoma of any kind.** They are DLBCL, follicular
   lymphoma and mesothelioma. **There was never an EU sarcoma designation to withdraw**, so no EU
   regulatory event ever bore on the epithelioid-sarcoma indication, let alone on a round-cell one.

> ⚠ **A BLOCK, named rather than reported as an absence (ADR-0026).** The **EMA's own** surfaces were not
> read. `ema.europa.eu/en/medicines` serves a **client-side JavaScript medicine finder** that returns no
> result to a non-JS client, and `ema.europa.eu/en/medicines/ema_group_types/ema_orphan` returned **HTTP
> 429** with no `Retry-After`. **The findings above rest entirely on the European Commission's Community
> Register, which is the legal register and is sufficient for them — but "EMA was not read" is recorded
> here, not silently folded in.** The Commission register pages are themselves JS-rendered; the data was
> obtained from the JSON datasets embedded in the page source, not from the rendered table.

### 3. What this changes, and what it does not

**Changed:** the EU band (F3 → **F5-EU**), the US band (F4 → **F5-US**), the withdrawal date
(2026-03-09 → **2026-06-22**), and the word "worldwide" (**dropped**).

**Unchanged:** every evidence tier and every mechanism in this layer. A feasibility band is an *access*
judgement; **it is not a statement about biology** (ADR-0013). Tazemetostat's collapse is **R4 + R2** —
regulatory, plus a confirmatory-trial safety failure — and the **EZH2-inhibition node itself is not
pharmacologically closed**: the 2026-12-21 block above records `zeprumetostat` (approved China,
conditional) and valemetostat (approved Japan) and holds the **class/node at F3**. That reading stands.

**⚠ Carried as a separate, open question, not settled here:** PMID 42599162 argues the SYMPHONY-1 myeloid
risk is **on-target EZH2 biology**, i.e. a concern bearing on the whole class rather than on one molecule.
If that holds it would condition the class/node band above, which currently rests on two *other* approved
EZH2/EZH1 inhibitors. It is an **argument in a perspective article, not trial data → `Mechanistic`**, and
it is the V3 lead's to reconcile, not this layer's to pre-empt.

*Night-15 correction block. Federal Register and EU Community Register read live 2026-12-27; openFDA
figures quoted from night 14's 2026-12-26 run and labelled as such. Perishable. Not medical advice.*
