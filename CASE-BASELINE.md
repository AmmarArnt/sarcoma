# CASE BASELINE — the current working snapshot (Era B, from 2026-08-02)

> **This file is the canonical description of the case this repository is about.**
> Every agent, human contributor, and new piece of research works against **this** snapshot — not
> against the older framing still embedded in `protocol-v1..v4`, `sims/01–09`, `docs/`, and
> `ADR-0001..0020`. Those artifacts are **preserved, not rewritten**; §5 tells you how to read them.
>
> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis.**
>
> **This describes an index *phenotype*, not a patient under care.** It is a research input: the
> clinical pattern that anchors which questions are worth asking. It is not a chart, not a request
> for care, and not a basis for any individual decision. `SCOPE.md` is normative and overrides this
> file where they appear to conflict.

---

## 1. The baseline in one paragraph

The tumour is a **small round-cell sarcoma, clinically and histologically CIC-like / Ewing-like, with NO
confirmed fusion** on genomic testing — the ~5% genomically-uncharacterized subgroup. It has now
demonstrated, twice, a **deep response to conventional chemotherapy**: >95% necrosis at first-line
resection (Jan 2025) and **complete radiographic resolution of relapsed lung nodules after 4 cycles of
ifosfamide** (2026). That chemo-responsiveness is **atypical for canonical CIC-DUX4**, which is
**repair-proficient** on the one available molecular series — POLE upregulation and proficient DNA repair,
Seligson et al. *npj Precis Oncol* 2025, **PMID 40542203** (n=39, pathway-expression evidence, not a
functional DDR assay) — and whose clinical course is correspondingly poor:

> **⚠ Two corrections to the sentence above, 2026-12-30 (night 19). The PREMISE SURVIVES AND IS NOW BETTER
> SOURCED; the parenthesis does not.**
>
> **(a) The `n=39` attribution is withdrawn as written.** The V2 lane reports that **39 is that paper's DNA
> cohort, not the cohort behind its pathway-expression evidence**, so attaching it to "pathway-expression
> evidence" states the wrong denominator for the claim it qualifies. **The abstract was re-read live from
> NCBI on 2026-12-30 and contains no `n` at all**, so this correction **withdraws the figure rather than
> replacing it**: the right denominator is **NOT ESTABLISHED** here and needs the full text.
> **"Pathway-expression evidence, not a functional DDR assay" still stands** — that half was never in
> doubt and is the load-bearing half.
>
> **(b) A second, stronger source now exists, and it CUTS BOTH WAYS — add it rather than swapping it in:
> PMID 40760094**, *"The CIC::DUX4 oncoprotein maintains DNA integrity through direct regulation of the
> catalytic subunit of DNA polymerase epsilon (POLE)"* (abstract read live 2026-12-30; it is the published
> paper behind **`GSE279467`**). It **credentials POLE as a direct CIC::DUX4 target**, with **POLE loss
> increasing DNA damage and inducing p21-mediated senescence in vitro and in vivo.** ⚠⚠ **Read the
> consequence carefully, because it is the opposite of the intuitive one: if POLE is a DIRECT FUSION
> TARGET, then POLE upregulation is a property OF THE FUSION, not an independent property of this tumour's
> repair machinery — so it is DRIVER-CONTINGENT, live on ~0.42 of the posterior (D1+D2) and SILENT on the
> ⟨⚠ **Figure corrected 2027-01-01 (night 22), prior value `~0.36` preserved here per ADR-0025 §1.** §3's
> table gives **D1 0.311 + D2 0.105 = 0.416 ≈ 0.42** and §5a already read *"now ~0.42, up from ~0.36"*, so
> **~0.36 was Sim 10's SUPERSEDED sum** and this paragraph had kept it while §3 and §5a moved on — i.e. this
> file disagreed with itself across three sections. **Found by the night-22 V2 lane**, which also found the
> same stale figure in `CLAUDE.md` §1 and `findings-ranking.md`'s Era-B header; both are corrected forward
> in the same change. ⚠ **Past `## Night N` handoff sections and retained Era-A artifacts are NOT
> retro-edited** — several still carry `~0.36` as a record of what was written then.⟩
> rest.** **Sim 49 reached this independently from knockdown data before the paper was located**
> (`K-49-C1`: *POLE* falls in 4 of 4 fusion-knockdown contrasts in `GSE248116`, beyond a 20-gene
> replication panel in 4 of 4). **Two routes, one answer.**
>
> **What this does NOT do:** it does not resolve the driver, it does not make the index phenotype
> repair-proficient, and it does not license "this tumour is POLE-high." **Sim 49 also found that
> *"POLE*-high ⇒ resistant to DNA-damaging agents" is `UNSUPPORTED`, and so is its reverse** (`K-49-D1`
> INDETERMINATE; median partial ρ +0.011 GDSC2 / +0.023 GDSC1 across 33 agents, `n_both` 714). ⚠ **And the
> same paper names a neighbouring dependency this baseline had not recorded: CIC::DUX4-mediated CCNE1
> upregulation compromising the G1/S transition and conferring a dependence on the G2/M checkpoint kinase
> WEE1** — which meets night 18's unexplained `CCNE1` Δ **+4.8152, Cliff's δ = 1.0** in CIC-DUX4 primary
> tumours from the other side. **Logged here as a pointer; no vector has examined WEE1 and it is
> `UNEXAMINED`, not supported.**
>
> **⚠ Correction to the sentence just above, 2026-12-30 (night 20) — the SOURCE was wrong, the pointer
> stands.** PMID 40760094 is **not** the primary source for the *CCNE1* → G1/S → WEE1 dependency; it
> restates it as background and its own result is *POLE*. The primary sources, both abstracts read live
> from NCBI on 2026-12-30: **PMID 31329165** (*J Clin Invest* 2019, doi 10.1172/JCI126366 — *CCNE1* and
> *ETV4* as direct, "neomorphic" CIC-DUX4 targets, and a dependence on the CCNE–CDK2 complex) and
> **PMID 35315355** (*JCI Insight* 2022, doi 10.1172/jci.insight.152293 — WEE1 as a vulnerability in
> patient-derived CIC-DUX4 sarcoma, genetic and pharmacologic, in vitro and in vivo). **Two consequences
> for how this baseline reads it:** (i) PMID 35315355's own first sentence frames CIC-DUX4 sarcoma as
> *"chemotherapy-insensitive"* — the vulnerability was characterised in the phenotype this baseline is
> **not** (§5a: down-weight sharply); (ii) all three papers come from **one laboratory**, so they are not
> three independent providers. ~~**WEE1 was unexamined *by this repository*, not by the literature.**~~
> **— struck the same night, because it is also wrong:** the V3 lane had examined WEE1 **twice** before
> night 19 called it `UNEXAMINED` (`simulation-output/v3-hot-patching/v6/synthetic-lethality.md`, night 14,
> and `v7/synthetic-lethality.md` §1.5/§3.3, night 17, which already cites PMID 35315355). **The accurate
> statement: WEE1 was examined by V3 as an Ewing-proxy and pan-cancer question, and had not been examined
> against the CIC-branch knockdown, gain-of-function or drug-response data until night 20.** What the
> vectors found then is in `handoff/HANDOFF.md`, night 20. 5-year OS **43%** vs **77%** in
stage- and age-matched Ewing sarcoma (**PMID 28346326**, n=115), median OS **18 months** (**PMID
36537582**, n=79), and in advanced disease a median duration of systemic treatment response of **2.1
months** (**PMID 35178869**, n=18). The chemo-sensitive phenotype is the one expected of the
Ewing/round-cell family instead. The working baseline is therefore: **a chemo-responsive, Ewing-like,
driver-unresolved round-cell sarcoma**, not "CIC-DUX4 sarcoma."

> **⚠ Correction, 2026-12-19 (authorized; ADR-0025).** This paragraph previously stated that canonical
> CIC-DUX4 "responds well in only **~30%** of patients." **That figure is retracted: it is not in its cited
> source.** Full-text `efetch` on PMC9041083 (Connolly, PMID 35178869) returns zero occurrences of "30%";
> the figure appears to be 1-of-3 (n=3 neoadjuvant-evaluable) restated as a population rate. **No verified
> population chemotherapy-response rate for CIC-rearranged sarcoma exists** — the three substantial cohorts
> report survival only. The *premise* survives on the mechanism plus the survival differential above, both
> verified; **the number does not.** See `simulation-output/era-b-correction-record-2026-12.md` and
> `sims/13-era-b-posterior-recalibration/`.

## 2. What is established, what is inferred, what is still open

Keeping these three columns apart is the whole point of this file.

| | Statement | Status |
|---|---|---|
| **Established (clinical record)** | No confirming CIC-DUX4 / CIC-NUTM1 / CIC-FOXO4 fusion was found on genome sequencing | **Fact** |
| | Morphology/clinic read as CIC-rearranged / Ewing-like small round-cell sarcoma | **Fact** (pathology) |
| | Excellent response to first-line VDC/IE (>95% necrosis); complete radiographic response of relapsed lung nodules to 4× ifosfamide | **Fact** (pathology report + imaging) |
| | Metastatic from diagnosis (12 lung nodules); WLI + leg RT; NED May 2025→May 2026; oligometastatic relapse May 2026 | **Fact** |
| **Inferred (modelled, ADR-0021 / Sim 10)** | The tumour's DNA-damage-response state is **repair-limited / SLFN11-competent** | **~94% posterior**, 90% CI 0.83–0.98 |
| | ~~Most-likely driver is a **phenocopy / non-canonical entity (D4)** rather than cryptic CIC-DUX4 (D1)~~ **RETRACTED 2026-12-19** → **D1 and D4 are co-leading and indistinguishable** | **0.311 vs 0.306**, CIs overlapping (Sim 13) — *not* a lean in either direction |
| **Still open** | **The actual driver is UNRESOLVED.** | see §3 |
| | Whether SLFN11 is expressed in this tumour (never measured; no SLFN11 data exist in CIC-DUX4 at all) | **Unmeasured** |
| | Whether the relapse is a drug-tolerant persister population or a pre-existing metastatic clone | **Unmeasured** |

### The single most important guardrail

> **"Not CIC-DUX4" is NOT the baseline. "Driver unresolved, CIC-DUX4 less likely than before" is.**
>
> Cryptic CIC-DUX4 (D1) holds **~31%** posterior probability — **as of 2026-12-19 it is statistically tied
> with D4, not behind it** (§3). CIC break-apart FISH has a documented **14–43%** false-negative rate
> (**PMID 28493604** 14%, **PMID 39985394** 20%, **PMID 39921488** 26–43% pooled over 36 studies / 436
> cases) and short-read callers are documented to fail on CIC::DUX4 (**PMID 24950227**) — a fusion-negative
> report is *weak* evidence of fusion absence. Do not let this baseline harden into "it's Ewing sarcoma."
>
> **Addendum 2026-12-28 (night 17), one line, owner-authorized, and the ONLY change made to this file in
> that session — a worked instance of the sentence above, on checksummed data rather than by citation:
> DepMap's own filtered fusion table (`OmicsFusionFiltered.csv`, 24Q4 Public, 11,409,659 B, sha256
> `4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6`, computed from the bytes received on
> 2026-12-27) carries NO CIC-involving fusion call at all for `ACH-002795` / NCC-CDS1-X1-C1 — a line PMID
> 31898195 independently reports as a patient-derived CIC-DUX4 line — i.e. a filtered short-read caller
> demonstrably MISSES a real CIC::DUX4 junction inside this very branch, exactly as PMID 24950227
> predicts. Read a positive fusion call as support and an ABSENT one as very nearly nothing.** (Sim 41
> Addendum 3; ADR-0032.)
>
> *Corrections 2026-12-19:* the false-negative range was "14–46%" — **the 46% upper bound is retracted**;
> three verified sources put the honest range at **14–43%**. The accompanying mechanistic gloss that callers
> *"filter on the DUX4 repeats"* is **retracted as unsourced** — the caller failure is real, the stated
> mechanism for it was not sourced.
> **"Ewing-like" is a morphological descriptor covering several entities** (BCOR-altered, EWSR1::non-ETS,
> undifferentiated round-cell, true Ewing) — it is not a molecular diagnosis, and no EWSR1 fusion has been
> reported either.

## 3. Driver posterior (the current belief, from `sims/13-era-b-posterior-recalibration/`)

**Superseded 2026-12-19.** Sim 10's posteriors were calibrated against two response-rate figures that
night-1 verification showed do not exist (§1 correction box). Sim 13 re-derived them using only live-
verified anchors, enforcing the one real outcome constraint available by rejection sampling. **The kill
criterion fired: D4's lead over D1 does not survive.**

| Driver hypothesis | Era-A prior | Sim 10 (superseded) | **Current posterior (Sim 13)** | 90% CI |
|---|---|---|---|---|
| **D1 — cryptic / false-negative CIC-DUX4** | 0.450 | 0.264 | **0.311** | [0.133, 0.494] |
| D2 — rare non-DUX4 CIC partner (NUTM1/FOXO4/LEUTX/NUTM2A) | 0.120 | 0.100 | **0.105** | [0.042, 0.209] |
| D3 — non-fusion **CIC** inactivation (LOF) | 0.100 | 0.095 | **0.094** | [0.030, 0.201] |
| **D4 — phenocopy / misclassified** (BCOR-altered, EWSR1::non-ETS, undifferentiated) | 0.200 | 0.386 | **0.306** | [0.164, 0.476] |
| D5 — orphan / epigenetic phenocopy | 0.130 | 0.156 | **0.156** | [0.063, 0.294] |

> **The correct statement is now: D1 and D4 are co-leading and indistinguishable at ~0.31 each.**
> Margin D4 − D1 moved **+0.122 → −0.006**; D4 is modal in 45.3% of accepted samples, D1 in 48.8%; the
> two 90% CIs overlap almost entirely. **Do not report D1 as leading either** — that is a coin flip.
> Confidence that "D4 leads" is no longer supportable: **0.85**. Confidence that "D1 leads": **0.50**.

**Where the shift came from — read before quoting.** Sim 13 publishes a 2×2 attribution. Of the 0.124
margin collapse, the **verified Ewing calibration bound** (PMID 40526143: median histological response 90%,
IQR 60–100%, n=181 ⟹ P(≥95%) ∈ [0.25, 0.50], which Sim 10's implied 0.562 **violated**) contributes ~25%;
**widening the over-narrow `P(S_hi|D1)` range** contributes ~67%. The correction works mainly by **removing
false precision**, not by moving a point estimate. Defending the old D4 lean requires defending the narrow
range — and that range was narrow *because* of the retracted ~30% figure.

**Note the counter-intuitive part, which the correction preserves:** entropy over the driver **rose** under
Sim 10 (2.065 → 2.110 bits) and stays essentially flat under Sim 13 (2.065 → 2.069). The chemo response did
not identify the driver. **The correction makes the driver question more open still, not less.** What the
response *did* resolve is the cell state (§4) — and that read **survives the correction unchanged**.

## 4. The cell-state read (what actually gates therapy now)

| Property | Read | Basis |
|---|---|---|
| Proliferative fraction | **high, cycling** | alkylator CR requires cells in S-phase |
| Pharmacologic accessibility | **lesions are reachable** — small, well-perfused lung nodules | the CR itself; favours antibodies + cell therapies, which are more delivery-limited than small molecules |
| Mitochondrial apoptotic priming | **INTACT** — damage converts to death | the CR itself (a BH3 profile without the assay) |
| DNA-damage response | **sensing-competent, repair-limited** → predicted **SLFN11-positive** | Sim 10, **re-confirmed by Sim 13** (0.937, 90% CI 0.820–0.984 after correction); *predicted, never measured* |
| Relapse-seeding compartment | **drug-tolerant persister reservoir** — slow-cycling, epigenetic/reversible, GPX4-dependent | relapse after deep response; class-level persister biology |

**Strategic consequence:** chemotherapy has solved the *bulk* problem twice. The unsolved problem is the
**reservoir**, and it has a different vulnerability profile than the bulk — so cell-cycle-directed agents
(CDK4/6i) and more bulk cytotoxicity are aimed at the part of the disease already being handled.

## 5. How to read Era-A artifacts (the translation table)

Era-A artifacts are **preserved, not rewritten** — ADRs are append-only, and `protocol-v1..v4` are retained
baselines. Read them through this table.

### 5a. The transferability ladder inverts (this is the big operational change)

`docs/10-evidence-transferability-hierarchy.md` (ADR-0014) scores evidence by biological proximity, with
**P0 = "in CIC-DUX4"** as the closest rung. Era-A treated CIC-DUX4-direct evidence as automatically P0 for
this case. **That assumption no longer holds.**

> **This case now has NO P0 anchor.** Neither CIC-DUX4-specific nor Ewing-specific evidence is "in this
> tumour," because we do not know what this tumour is. Directness must be **posterior-weighted across the
> driver hypotheses** rather than assumed.

| Evidence class | Era-A weighting | **Era-B weighting** |
|---|---|---|
| **CIC-DUX4-direct** (p300/CBP papers, MCL1 tumoroid papers, DUX4-STAT1/ISG antagonism, GSE60740) | P0 — closest possible | **Discounted to ~D1+D2 posterior — now ~0.42, up from ~0.36 (2026-12-19 correction) — not excluded.** Still the best mechanistic anchor *if* the driver is CIC-class. |
| **Ewing / fusion round-cell family** (SARC028, SLFN11/EWS-FLI1, rEECur, Ewing DepMap proxy lines) | P1 — one rung down | **Up-weighted, but less sharply than before.** D4 is **no longer "the leading hypothesis"** — it is tied with D1 (§3). The chemo phenotype still independently matches this family, so this remains *a* closest-available anchor — **alongside, not ahead of, the CIC-class one.** |
| **Fusion-agnostic** (host biology, immune/NK, cell-cycle, danger-signalling, modality/feasibility) | full weight | **Unchanged — full weight.** These were never driver-dependent and are the most robust part of the catalog. |
| **Evidence conditioned on the chemo-RESISTANT CIC phenotype** (POLE-high/repair-proficient reasoning) | assumed to apply | **Contradicted by the index phenotype** — down-weight sharply. |

A useful side effect: the Ewing-proxy substitutions the sims already made out of necessity (Sim 2 used
Ewing DepMap lines because no CIC-DUX4 CRISPR screen exists) are **less of a compromise under Era B than
they were under Era A**.

### 5b. Specific Era-A positions that change

| Era-A position | Era-B status |
|---|---|
| "CIC-rearranged sarcoma, CIC-DUX4 fusion" as the case framing | **Superseded** by this file |
| **"Resolve the driver first"** is the highest-leverage next action (ADR-0008) | **Qualified.** Still top-EVSI, but its purpose narrowed: it now mainly serves to re-open the fusion-contingent options. The therapeutically decisive variable (DDR state) was already resolved by the clinical course. |
| **MCL1 "re-arm the DUX4 death program"** — most promising novel target | **Held / demoted on two independent axes** — driver-contingent (ADR-0008) *and* phenotypically argued against (intact apoptotic priming, ADR-0021). Also cardio-gated by prior anthracycline. |
| **Junction-specific ASO / vaccine / TCR-T / CAR-T** | **Held.** Requires both a real fusion *and* a resolved junction; the drivers that support it lost posterior mass. |
| **"CIC-DUX4 is chemo-resistant"** as a background assumption | **Does not describe the index phenotype.** Any reasoning that leaned on it must be re-derived. |
| EZH2i repositioned as MHC-I priming, not cytotoxic (Sim 2, real DepMap data) | **Unchanged, and reinforced** — it gains a second rationale (SLFN11 maintenance, ADR-0021). Sim 2's real-data finding stands. |
| Throttle / cell-cycle / immune backbone (BETi, CDK4, NK/checkpoint) | **Unchanged** — driver-robust by construction (Sim 8), with one new caveat: CDK4/6i targets the cycling bulk, not the persister reservoir. |
| Golden rules #1–#10; the four fixed vectors; all layers (host-biology, feasibility, modality, VoI, steering) | **Unchanged.** Golden rule #9 (the atypical-case flag) moves from a footnote to the **centre** of the framing. |

## 6. Epistemic eras — the demarcation

| Era | Dates | Working assumption | Artifacts authored under it |
|---|---|---|---|
| **Era A** | 2026-06-02 → 2026-08-01 | **Canonical CIC-DUX4** sarcoma; fusion-unconfirmed treated as an *edge case* flagged per-entry | `protocol-v1..v4`, `sims/01–09`, `ADR-0001..0020`, all vector outputs, all analytical layers, `docs/00–11` |
| **Era B** | 2026-08-02 → | **Chemo-responsive, Ewing-like, driver-unresolved** round-cell sarcoma; the atypical case *is* the case | `CASE-BASELINE.md` (this file), `ADR-0021`, `ADR-0022`, `sims/10-chemoresponse-cellstate/`, `simulation-output/chemosensitivity-ddr-cellstate-layer.md` |

**Rule:** Era-A artifacts are never retro-edited to match Era B. They are historical records of what was
concluded under what assumption. When an Era-A conclusion conflicts with this baseline, **this baseline
wins for new work**, and §5b records the delta.

## 7. Verification status — read before quoting anything from Era B

**Updated 2026-12-19. The ADR-0020 gate is PARTLY CLEARED.** Network egress reopened on 2026-12-18
(`eutils.ncbi.nlm.nih.gov`, `clinicaltrials.gov/api/v2`, `rest.uniprot.org`, `huggingface.co` → HTTP 200,
re-confirmed 2026-12-19), and the Era-B spine was checked identifier by identifier against live NCBI
E-utilities → `simulation-output/era-b-citation-verification-2026-12.md`.

**Result: 4 YES · 4 PARTIAL · 2 NO, and no fabricated identifiers.** All ten PMIDs/PMCIDs/DOIs resolve —
the thing that most needed checking is clean. But four claims were misattributed and **two numbers have
been retracted** (the ~30% CIC response rate and the ~53% Ewing figure; §1 and §3).

| Status | Claims |
|---|---|
| **Verified — `[VERIFY]` stripped, promotable** | **C1** POLE/repair-proficiency in CIC::DUX4 (PMID **40542203**) · **C4** EZH2→SLFN11 chemosensitive relapse (PMID **28196596**) · **C6** GPX4 half (PMID **29088702**) · plus C3, C5 (HDACi half), C9, C10 (FISH half) with re-wording |
| **Retracted or corrected in place** | **C2** ~30% CIC response rate — *absent from its source* · **C8** ~53% Ewing — *unsourced* · **C7** wrong paper, Treg clause actively refuted (correct source PMID **16203864**, which rejects the mechanism) · **C5** "5-azacytidine" → **decitabine**, first author **Tang SW** not Murai · **C6** KDM5A/B → correct source PMID **20371346**, **KDM5A only** · **C10** false-negative range **14–46% → 14–43%**, and the "filters on the DUX4 repeats" mechanism retracted as unsourced |

**What remains gated.** The **§4 epigenetic mechanism spine clears** the ADR-0020 gate. The **§5
immunological-window argument** and the **§2 CIC-vs-Ewing comparator table** do **not** — the former rests
on the refuted C7, the latter on the retracted C8 and on a non-commensurable comparison (RECIST in advanced
disease vs histologic necrosis in localized bone). Those two stay **forward-lane**.

> **Promotion into a `protocol-vN.md` was user-gated (ADR-0020). ⚠ The owner LIFTED that gate on 2026-12-25 and `protocol-v5.md` was written against it that night** — not because anything cleared a breakthrough bar, but because `protocol-v4` is misleading and was still the headline document. **The `[VERIFY]` discipline in §2 of ADR-0020 is unaffected and still blocking.**

This does **not** weaken the *case facts* in §2 (those come from the patient record, not the literature) —
it constrains the *mechanistic interpretation* in §4 and §5a.

## 8. What would change this baseline again

| If… | Then… |
|---|---|
| Long-read WGS+RNA-seq finds a **canonical CIC::DUX4 junction** | Era B is largely reverted — D1 confirmed, this becomes a chemo-sensitive CIC-DUX4 outlier, and the full Era-A catalog re-applies (with the chemo phenotype as an outlier annotation) |
| **Methylation array returns CIC class** | D4 collapses; the CIC-directed catalog re-strengthens; the cell-state read (§4) survives independently |
| **Methylation array returns a non-CIC class** (e.g. BCOR, Ewing) | Era B hardens into a *specific* entity, and that entity's own literature becomes the P0 anchor |
| **SLFN11 IHC is negative** | The §4 DDR read fails; chemo-sensitivity runs through another route (e.g. HR/ARID1A) and the ATR/CHK1i branch opens |
| Disease **stops responding** to DNA-damaging chemotherapy | The core Era-B premise is gone; re-derive from the resistant phenotype |
| A verified CIC-rearranged-sarcoma cohort reporting an actual chemotherapy **response rate** is published or found | re-anchor `P(O1\|D1)` on it and re-run Sim 13; the current D1/D4 tie may break in either direction (2026-12-19) |

## 9. Where to go next

| Question | Read |
|---|---|
| What does the chemo response imply, and which immunotherapy vector/timing? | `simulation-output/chemosensitivity-ddr-cellstate-layer.md` (+ `sims/10-chemoresponse-cellstate/`) |
| **What exactly was corrected on 2026-12-19, and why** | **`simulation-output/era-b-correction-record-2026-12.md`** (+ `sims/13-era-b-posterior-recalibration/`, `simulation-output/era-b-citation-verification-2026-12.md`) |
| The full ranked hypothesis catalog | **`simulation-output/protocol-v5.md`** (2026-12-25, Era B — written against this file). Everything v5 does not touch is still `protocol-v4.md` (Era A — read via §5) |
| Every finding scored on the three axes | `simulation-output/findings-ranking.md` |
| Why the framework operates the way it does | `docs/adr/README.md` (ADR-0021, ADR-0022 are the Era-B records) |
| How sessions and agent teams work | `CLAUDE.md` |

---

*Baseline established 2026-08-02 (ADR-0022). **Corrected 2026-12-19 (ADR-0025)** — §1 ~30% figure
retracted, §3 driver posteriors re-derived on verified anchors (Sim 13), §2 false-negative range narrowed
to 14–43%, §5a Directness weights updated, §7 verification status partly cleared. Era-A artifacts are not
retro-edited; this file is an Era-B document and is editable under the owner's standing mandate.
Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a testing
or treatment recommendation.*
