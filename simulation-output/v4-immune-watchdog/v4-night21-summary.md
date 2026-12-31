# V4 — Immune Watchdog · night 21 · 2026-12-31

> **Research and hypothesis generation only.** Not medical advice, not a diagnosis, not a testing or
> treatment recommendation. The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`,
> normative, ADR-0028). Nothing here assesses any individual's regimen, gives any dose, recommends
> starting / stopping / delaying / substituting / sequencing any therapy for anyone, or times anything
> to any person's treatment window. General claims about when a window opens or closes **in this
> disease** are in scope; telling anyone when to act is not. Registered trials named below are
> **registry facts and never an access route for anyone** — eligibility is determined by those trials'
> investigators and by no one else.

**Model.** My own system prompt names **`claude-opus-5`** ("You are powered by the model named Opus 5.
The exact model ID is `claude-opus-5`"). **One ID only — no discrepancy to record.** Specialists spawned
on `model: sonnet`, named explicitly.

**Lane.** Single-lane staleness-driven dispatch. `dispatch.py gate` **NOT run** and deliberately so
(`agent-mandates/v4-lead.md` §"The gate": on a single-lane night there is no same-night V3 or mRNA
summary and the gate can never exit 0). **Continuing from
`simulation-output/v4-immune-watchdog/v4-night18-summary.md`, not starting fresh.** The most recent
sibling outputs read, neither from tonight: `v3-hot-patching/v3-night20-summary.md` (night 20) and
`mrna-vaccine-research/mrna-vaccine-summary-night19.md` (night 19) — versions named in §9.

**Summary.** This output covers: the `S-A3` `BLUNTS` leg-count resolution; Sim 55, a chromatin read of the
class-I / interferon axis under CIC-DUX4 knockdown; the first protein-level resource on V4's axis
(PMID 41813675, opened and found to be a **Ewing** cohort); a CDK4/6-inhibitor interferon /
antigen-presentation bridge; PRAME as a **presentation** rather than an expression question; and a
live trial-status audit. **It deliberately excludes:** any antigen-**expression** work (the mRNA lane owns
that axis tonight); any dietary or supplement candidate (none was generated — §10.1); any re-reading of
PMID 43252078 (settled night 19); and any re-run of Sims 45, 46, 47, 49, 51, 52, 53 or 54.

**Confidence: MEDIUM overall — and the two things I am most confident in are a method failure and a
hazard narrowing, not a positive finding.** The night's primary pre-registered criterion fired *and* its
own adequacy gate failed, so the headline is that a carried question is **not answerable from the
resource it was carried on**. Nothing here approaches a promotion bar.

**Evidence in CIC-DUX4 specifically?** ⚠ **Almost nowhere, and it is named per entry.** Sim 55 is the only
item on CIC-DUX4 material at all (one line, `CDS1`, one provider). PMID 41813675 is **Ewing — zero CIC,
zero DUX4**. The CDK4/6-inhibitor bridge is **Ewing (P1) / soft-tissue sarcoma (P2) / breast (P3)** with
**nothing in CIC-rearranged sarcoma**. PRAME's presentation chain is **NUT carcinoma, osteosarcoma and
Ewing**, with **no PRAME peptide–HLA measurement in any CIC-rearranged tissue**. **This case has NO P0
anchor** — the driver is unresolved and **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306 with overlapping
90% CIs**, so CIC-DUX4-direct evidence is discounted to **D1+D2 ≈ 0.42** and is **not excluded**. **D1 is
NOT leading. "Not CIC-DUX4" is NOT established (~26% still holds).**

**Citation provenance — who read what.** ⚠ Stated because two of the three reading agents tonight were
specialists and conflating that would be a citation-integrity defect. **Read live from NCBI BY ME this
session (abstract level):** PMIDs **32109375**, **22751436**, **22733811**, **41813675**, plus
**`PMC13111610` full text** and three ClinicalTrials.gov v2 records. **Read by the Checkpoint/T-cell
specialist (`model: sonnet`):** 28813415 and 30131386 at full-text level (Extended Data / Supplementary
*not* seen), 42284392 and 37092726 in targeted parts, and 29160310 / 37854019 / 31178407 / 27496135 /
29133594 / 28620137 at abstract level. **Read by the Neoantigen specialist (`model: sonnet`):** 41644270,
34818552, 11136822, 28628042, 24973179, 19274709, 28630682, 35138909, 42165161, 42715345, 39659431,
40205198 and twelve NCT records. **I did not independently re-verify the specialists' identifiers**, and
**two agents agreeing is evidence, not verification.** Every claim resting on an abstract alone stays
`[VERIFY]` at full-text level (ADR-0020).

**Specialists — two of four spawned, and the other two are an UNEXAMINED coverage state, not a null.**
Spawned on **`model: sonnet`, named explicitly at spawn** (the reasoning stayed with me; no mechanical
helper inherited Opus): **Checkpoint / T-cell** → `v21/cdk46i-interferon-bridge.md`, and **Neoantigen
Vaccine (clinical)** → `v21/prame-presentation-axis.md`. **NOT spawned, under the explicit
short-night rule:** the **NK Cell** specialist and the **Microbiome–Immune** specialist.
⚠ **The NK omission has a real cost and I am naming it rather than burying it:** v3's MHC-I-low vs
doubly-cold fork is a V4 item tonight (§8.1), I left every NK ligand out of the Sim 55 panel, and an NK
specialist would have been the natural owner of both. **Microbiome was skipped deliberately** — its three
anchor papers are melanoma / NSCLC / RCC checkpoint-response studies that **say nothing about the
NK/missing-self route**, so it was the cheapest thing to drop.

**Sections (filled incrementally as they land):**

1. RELAY TO mRNA LANE
2. `S-A3` — the `BLUNTS` call resolved, leg by leg
3. PMID 41813675 — the protein falsifier, opened
4. Sim 55 — pre-registered kill criteria and result
5. Abemaciclib / CDK4-6i → interferon → antigen presentation
6. PRAME — the presentation night
7. Registry and catalog maintenance
8. K1 — nineteenth → twentieth night
9. UNEXAMINED vs UNSUPPORTED
10. Phenotype-lens calls (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED)
11. Forward hypotheses — `[FH-N18.1..3]` advanced or retired, new entries
12. What I could not establish + red-team pass
13. PROPOSED REGISTER ROWS / FINDINGS-RANKING ROWS / SIM INDEX ROW

---

## 1. RELAY TO mRNA LANE

**Carry these four through the parent. I cannot message the other lane and have not tried.**

1. ⚠⚠ **PRAME is NOT a second night for `L-V4-IFN-INPUT` and must never be counted as one.** My
   specialist's work tonight is a **presentation** result, not an expression result, and it lands **on
   the same axis** as the interferon deficit rather than beside it. If the mRNA lane advances PRAME as a
   construct antigen tonight, the two outputs are **one finding seen from two sides**, not two findings.
   **The 9/9 across two providers is still 9 patients and one dominant laboratory.**
2. ⭐ **A constraint the mRNA lane needs before it designs anything PRAME-shaped:** the verified
   PRAME-directed constructs are **HLA-A\*02:01-restricted** (`NCT03686124` IMA203 `RECRUITING`;
   `NCT04262466` brenetafusp `ACTIVE_NOT_RECRUITING`; `NCT07686367` `NOT_YET_RECRUITING`; `NCT07156136`
   `RECRUITING` — all verified live 2026-12-31). **PRAME is intracellular and reachable only through HLA
   class I.** So a PRAME construct inherits **two gates a surface target does not have** — an allele gate
   and a class-I-function gate — on a branch this lane has repeatedly measured as class-I-suppressed.
   ⚠ **`NCT07172958` lists Ewing sarcoma** (PRAME-specific T cells + a B7-H3 CAR); **no registry record
   anywhere lists CIC-rearranged sarcoma.** That is a **coverage gap, never a null.**
3. ⚠ **A correction the mRNA lane may be about to re-import:** `handoff/HANDOFF.md` night 20 §8 item 4
   and tonight's brief both say the bigWigs for the `GSE248040` H3K27ac knockdown read "are already
   fingerprinted in Sim 54's `MANIFEST.md`". **They are not the same objects** — Sim 54 fingerprinted the
   **DUX4 ChIP** (`GSM7905083`–`86`, `GSM7905095`–`98`); the H3K27ac siCTRL/siQ/siS arm is
   **`GSM7905067`–`GSM7905072`** and had never been fetched. Anyone planning work on "bytes already
   fingerprinted" should check which bytes.
4. **Settled and not to be re-read as new work:** PMID **43252078** (NY-ESO-1 13/64, MAGE-A4 20/64) was
   read in full by the mRNA lane on night 19. **NY-ESO-1 and MAGE-A4 stay de-prioritised as construct
   antigens for this class at 0.10**, bounded from a **6-case Ewing stratum** (NY-ESO-1 1/6, MAGE-A4 0/6,
   none trial-eligible), with **no CIC-rearranged and no undifferentiated-small-round-cell category among
   the 64 at all** — a **COVERAGE GAP, not a null** — and scoring **unblinded to histology**. I did not
   re-open it.

**What I did NOT do, deliberately:** I ran no antigen-**expression** work. That axis is the mRNA lane's
tonight and duplicating it would have bought a second opinion, not a second night.

## 2. `S-A3` — the `BLUNTS` call, resolved leg by leg

**All three papers read live from NCBI on 2026-12-31 at abstract level** (`32109375`, `22751436`,
`22733811`). ⚠ **Full text was NOT retrieved for any of the three** — `32109375` and its erratum
`33049208` have **no PMC copy** (`pmc.ncbi.nlm.nih.gov/tools/idconv` returns *"Identifier not found in
PMC"*, re-confirmed this session), and I did not attempt to circumvent the publisher. **So this is an
abstract-level resolution and the `[VERIFY]` of ADR-0020 stands on every full-text-level detail.** The
brief asked me to read 32109375 "in full"; **I could not, and I am saying so rather than implying I did.**

### 2.1 The verdict

> ⚠⚠ **Night 19 §4's "BLUNTS on all four legs" is WITHDRAWN as written, and the `✔ CLOSED` block's
> closing sentence in `salvage-0001` — *"Net: the BLUNTS call now stands on all four legs"* — is
> WITHDRAWN with it.** The hazard **survives**, but it is **not a four-leg hazard** and it was never
> **unconditional**. It is a **CONCURRENCY-dependent and RETINOBLASTOMA-PROTEIN-dependent** hazard, and
> **the retinoblastoma-protein status of this tumour class has never been measured.**
>
> **Nothing is retracted; the direction and the shape change** (ADR-0025 §1). `S-A3` stays a HAZARD.

### 2.2 What the four legs actually are now

| Leg | Night-19/20 reading | **Night-21 reading, after reading the sources** |
|---|---|---|
| **1 — the general mechanism.** Cell-cycle-entry blockade interferes with an S-phase-targeting agent | "unaffected" | **STANDS, and is correctly labelled.** In PMID 32109375's abstract this is explicitly the **field's prior expectation**, not that paper's result. It is independently entailed by `CASE-BASELINE.md` §4's own read that the alkylator complete response requires cells in S-phase. **Tier `Mechanistic`. It needs no citation to that paper at all, and should stop being hung on one.** |
| **2 — this repository's own prediction** (`v7/clinical-experimental.md` §4) | "unaffected" | **STANDS as a prediction.** ⚠ **It is this project's own inference, so it is not an independent leg of evidence** — counting it alongside three literature legs inflates the count. **Demoted from "a leg" to "the hypothesis the legs are evidence about."** |
| **3 — CDK4 is not driver-robust, unmeasured on the CIC branch** | "unaffected" | **STANDS, and is the most robust of the four.** It depends on no paper. ⚠ It is also **not a blunting leg** — it is a *driver-applicability* discount. **Counting it as a BLUNTS leg was a category error.** |
| **4 — the homologous-recombination result (PMID 32109375)** | "`[VERIFY — uncorrected-source]` lifted; BLUNTS stands" | ⚠⚠ **POINTS THE OTHER WAY, confirmed from the abstract.** Verbatim: *"sequential administration of CDK4/6 inhibitors **after taxanes cooperates** to prevent cellular proliferation"*, and *"**This effect correlates with the repressive activity of CDK4/6 inhibitors on homologous recombination proteins required for the recovery from chromosomal damage**"*, and *"CDK4/6 inhibitors also **prevent recovery from multiple DNA-damaging agents, suggesting broad applicability for their sequential administration after available chemotherapeutic agents**."* **The homologous-recombination mechanism is the mechanism of COOPERATION in the sequential schedule. It is not a blunting leg and it never was.** |

**So the honest count is: ONE mechanistic leg (1), ONE driver-applicability discount (3) which is not
about blunting, ONE of this project's own predictions (2) which is not evidence, and ONE leg that points
toward cooperation under a different schedule (4).** ⚠ **"Four legs" was never four legs.**

### 2.3 ⭐ The two legs that actually carry the hazard — and they were `[VERIFY]` until tonight

The two papers night 20's orchestrator named as the concurrent-arrest precedents and left **unread** are
the real support, and reading them **strengthens the hazard while narrowing it sharply**:

| PMID | System | What it shows | Schedule | **The gate nobody had named** |
|---|---|---|---|---|
| **22751436** *Cell Cycle* 2012 | triple-negative breast cancer, **doxorubicin** | CDK4/6 inhibition yields a cooperative **cytostatic** effect with doxorubicin but **"ultimately protects RB-proficient cells from doxorubicin-mediated cytotoxicity"**, producing **recurrent populations** specifically in RB-proficient models | **CONCURRENT** | ⚠⚠ **RETINOBLASTOMA-PROTEIN-DEPENDENT, stated explicitly: *"CDK4/6 inhibition does not alter the therapeutic response of RB-deficient TNBC cells"*** |
| **22733811** *J Biol Chem* 2012 | triple-negative breast cancer, **taxanes + anthracyclines + ionizing radiation** | Arrest **"prevented the induction of DNA damage and associated cell death in an RB-dependent manner"** — explicit antagonism. ⭐ **And on direct damage it did NOT change the overall repair rate; it "significantly shifted the burden of this repair from homologous recombination to non-homologous end joining"** | **COMBINATION** (order not stated in the abstract) | ⚠⚠ **RB-DEPENDENT, stated explicitly** |

> ⭐⭐ **The finding of the night on this item: the entire concurrent-antagonism literature behind `S-A3`
> is conditioned on RETINOBLASTOMA-PROTEIN PROFICIENCY — and `RB1` status in this tumour class is
> UNMEASURED and was named by no lane until night 20 §8 item 12.** The only denominator anyone has is the
> one that item surfaced: **50% of 1,043 sarcoma specimens Rb-positive.** So the hazard applies on
> something like **a coin flip of an unmeasured variable**, in a tumour class where it has never been
> looked for.
>
> **This is a HAZARD and a VALUE-OF-INFORMATION item at once.** It does not reduce the hazard — a 50%
> prior on the gating variable is not reassurance — but it **changes what the hazard is a statement
> about**, and it identifies `RB1` status as the single cheapest thing that would make the `S-A3` call
> determinate. ⚠ **Documented as uncertainty, NOT as a testing mandate for anyone** (`SCOPE.md`).

⚠ **Leg 4's second clause cuts a third way and must travel with it.** PMID 22733811's repair-channel
result — **homologous recombination → non-homologous end joining**, which the authors call
*"error-prone"* and tie to *"disease progression"* — is **neither blunting nor cooperation**. It is a
**mutagenesis** concern, and it lands on **V2's axis (Compiler Protection), not V4's.** Flagged for the
orchestrator rather than forced into this vector (golden rule 8).

### 2.4 What must stop being written

- ⛔ **"BLUNTS on all four legs."** Withdrawn, in `handoff/HANDOFF.md` night 19 §4 **and** in
  `salvage-0001`'s `✔ CLOSED` item 5.
- ⛔ **Citing PMID 32109375 for CDK4/6-inhibitor blunting**, with or without a qualifier. Its result is
  **cooperation in the sequential schedule.** The concurrency concern should be cited to **22751436** and
  **22733811**, which actually demonstrate it — **with their RB-dependence attached every time.**
- ⛔ **Any sentence implying a schedule.** All three papers are about schedule, and **nothing here is a
  statement about sequencing anyone's therapy** (`SCOPE.md` §3–§4). The in-scope claim is mechanistic:
  *in this disease, cell-cycle-entry blockade and an S-phase-dependent agent act on the same substrate,
  and in RB-proficient models the published direction of the concurrent combination is antagonistic.*

**Confidence.** That the concurrent-antagonism direction is real **in RB-proficient cells**: **0.80**
(two papers, one laboratory group, one tumour type, 2012, abstract-level). That it transfers to this
phenotype: **0.25** — triple-negative breast cancer is **P2/P3**, no round-cell model was tested, and
**no paper read tonight tested ifosfamide at all.** That leg 4 points toward blunting: **0.10**, down
from the 1.00 the `✔ CLOSED` block implied.

## 3. PMID 41813675 — the protein falsifier, opened

**It exists, it is real, and it is not what the handoff hoped.** Verified live 2026-12-31: *Nature
Communications* 2026, DOI `10.1038/s41467-026-70449-5`, **PMC13111610**, full text retrieved from PMC by
E-utilities (195,492 B as served).

**Title, verbatim: *"Proteomic landscape of Ewing sarcoma primary tumors and metastases."*** 170 tumour
samples from **74 patients**, primary / relapsed / metastatic, **>10,000 proteins**, with multiplexed
immunofluorescence validation.

### 3.1 ⚠⚠ First, the thing the brief got wrong, and it matters

> **This is an EWING SARCOMA cohort. It is NOT a K1 answer and must not be logged as a partial one.**
> The full text contains **zero occurrences of "CIC"**, **zero of "DUX4"** and **zero of
> "fusion-negative"** (counted programmatically over the retrieved text). Every patient in it is an
> `EWSR1`-fusion Ewing sarcoma. **K1 asks for immune engagement in the INDEX PHENOTYPE** — a
> fusion-negative, driver-unresolved round-cell tumour that would be **excluded from this cohort by its
> own fusion-negative status.**
>
> **So: Directness P1 (fusion round-cell family), never P0, and for the CIC / fusion-negative class it is
> a COVERAGE GAP, not a null** (ADR-0026). **K1 is unresolved for a TWENTIETH consecutive night** (§8).

### 3.2 ⭐⭐ What it does buy, and it is the best thing V4 has had in several nights

**For the first time in this project, a PROTEIN-level, human-tumour, prognostically-anchored result lands
directly on V4's own axis — and it points the same way V4's transcript work does.** Quoted from the
retrieved full text:

> *"patients with good prognosis (no relapse, no metastasis, and more than 3 years of disease-free
> survival) showed enrichment of **HLA proteins and type 1 interferon signaling, as well as proteasome
> activity**. On the other hand, patients with poor prognosis exhibited enrichment of oxidative
> phosphorylation, cell cycle, and DNA replication"* (FDR < 0.02).

And in the consensus-cluster analysis: cluster 3 shows *"higher levels of HLA proteins (MHC class I and
MHC class II)"* with enriched antigen processing and presentation; cluster 2 shows *"high expression of
anti-inflammatory signals, primarily dominated by neutrophil and checkpoint proteins (**AZU1, S100A8 and
10, CD276**, etc.)"*. Multiplexed immunofluorescence on 25 samples **validated** the deconvolution —
more CD68⁺ macrophages, HLA-DR⁺ cells and CD4⁺ T cells in cluster 3; more neutrophils in cluster 2 — and
the paper concludes *"elevated macrophages and HLA+ cells are associated with better prognosis."*

**Three consequences for this lane, in order of weight:**

1. ⭐⭐ **The class-I / interferon / proteasome module that V4 has measured as SUPPRESSED on the CIC branch
   is, at protein level in the sibling entity, the GOOD-PROGNOSIS module.** V4 has spent several nights
   establishing that `HLA-A/B/C`, `B2M`, `TAP1`, `PSMB9`, `STAT1`, `IRF1` and `CD274` are low together in
   CIC-DUX4 primary tumours and calling it *"one interferon-axis deficit, not four observations."* This
   paper supplies, independently and in protein, the **prognostic sign** of that module. **Tier
   `Clinical-Trial`-adjacent — it is a prognostic association in a real human cohort, so I score it
   `Mechanistic` on tier (an association, not an intervention) and HIGH on provenance.** Confidence the
   association is correctly transcribed: **0.90.** Confidence it transfers to the index phenotype:
   **0.30** (P1, Ewing, and the index tumour would be excluded from the cohort).
2. ⚠ **It is an ASSOCIATION, and the direction of causation is open in a way that cuts against V4.** A
   tumour with more immune infiltrate has more immune-cell protein in a bulk lysate. The paper's own
   deconvolution and imaging show the signal is **substantially infiltrate composition** — cluster 3's
   `HLA-DR`⁺ CD68⁺ cells are **macrophages**, and `HLA-DRA` is **class II**, not class I. ⚠⚠ **So this is
   NOT clean evidence that tumour-cell class I drives outcome**, and reading it that way would repeat
   exactly the error night 18 caught in `L-V4-THREEGENE-NO-COLLISION` (the `LYZ`/`HLA-DRA`/`CTSS` score
   turned out to be a **macrophage-content** score). **The same caution applies here and I am applying it
   to a result I would rather keep.**
3. ⚠ **`CD276`/B7-H3 — V4's demoted antigen — is named as a protein, in the POOR-prognosis,
   neutrophil-dominated cluster.** That is the **first protein-level `CD276` observation this lane has
   ever had**, and it is in Ewing, not CIC. It does **not** revive `CD276` as a branch-discriminating
   target (that claim died on the *separation* form, Δ +0.3165, p = 0.11) and it is **not** a V4 lever —
   but it does mean a future `CD276` discussion has a protein anchor in the sibling entity. **Logged as an
   observation at 0.70 on transcription-accuracy, 0.00 on therapeutic implication.**

### 3.3 ⚠ The reusability question, answered — and the answer is NOT YET

**This was the brief's cheap-verification item and it has a concrete, negative result.**

| Question | Answer, 2026-12-31 |
|---|---|
| Does the paper exist? | **Yes.** PMID 41813675, PMC13111610, verified live |
| What entity? | **Ewing sarcoma (`EWSR1`-fusion).** Zero CIC, zero DUX4, zero fusion-negative |
| Is the raw data deposited? | **Yes — PRIDE / ProteomeXchange `PXD050234`** (data-availability statement read verbatim). Imaging in BioImage Archive `S-BIAD1597` |
| Is the processed matrix downloadable? | ⚠ **NOT OBTAINED THIS RUN, and the fetch FAILED, reported as a failure.** The statement says *"The processed proteomics data generated in this study are provided in the Supplementary data"* and *"Source data are provided with this paper."* The two workbooks (`MOESM4_ESM.xlsx` = Supplementary Data 1–5; `MOESM6_ESM.xlsx` = Source Data File) were requested from the PMC `bin/` path and **the server returned 1,816- and 1,817-byte HTML documents, not spreadsheets** |
| **Does it cover `HLA-A/B/C`, `B2M`, `TAP1`, `PSMB8/9`, `NLRC5`, `PRAME`?** | ⚠⚠ **NOT ESTABLISHED.** In the *main text* the counts are: `HLA` **13** (all generic or `HLA-DR`), `B2M` **0**, `TAP1` **0**, `PSMB8` **0**, `PSMB9` **0**, `NLRC5` **0**, `PRAME` **0**, `CD274` **0**. **A main-text absence is NOT matrix absence** — these are gene-level entries in a >10,000-protein matrix nobody has opened. **Treat every one as a COVERAGE GAP (ADR-0026), never as a null.** The one protein-level class-I-axis gene the main text *does* name is **`PSMA3`**, as an immunofluorescence antibody |

> **Verdict on the handoff's hope:** PMID 41813675 is **the best-named protein resource this project has**
> and it is **not yet a usable one**. The next action is a **FETCH, not a computation**: the Nature
> article page, the ProteomeXchange/PRIDE `PXD050234` record, or the PMC OA package. **Named as a
> resource boundary, not as "no protein data exists."** It was the right cheap verification to run first
> — it cost very little and it stopped a night from being committed to a matrix that is not in hand.

## 4. Sim 55 — pre-registered kill criteria and result

**Full result: `sims/55-chromatin-class-i-axis/RESULTS.md`** (+ `MANIFEST.md`, `run_sim55.py` with every
free choice and all four criteria in its docstring written **before** the single invocation, `run_log.txt`,
`sim55_verdict.json`, `entities.txt`, `grounding.tsv`, live UCSC provenance in `raw/`, and a clearly
labelled **post-hoc** secondary read).

**Confidence: 0.85 in the arithmetic and in the method finding. ZERO in any biological claim about the
class-I axis from this resource.**

### 4.1 The headline — my own primary criterion fired, and the gate says I may not believe it

> ⚠⚠ **`K-55-B1` FIRED exactly as pre-registered (0 of 10 class-I genes concordantly opened, against a
> declared prior of 0.35 and a bar of ≥ 3). AND the adequacy gate FAILED on clause (iv). Per the rule
> written into the script before the run, THE GATE FAILING MEANS NO CLAIM IS MADE — so Sim 55 reports
> `K-55-B1` as FIRED and simultaneously reports that the firing CANNOT BE READ AS BIOLOGY.**
>
> **`GSE248040`'s bigWigs are CPM-normalised. CPM normalisation assumes the perturbation does not change
> total signal — and this perturbation removes the fusion whose central published property is recruiting
> the acetyltransferase p300 (PMID 38275898). A genuine global fall in H3K27ac is therefore the
> PREDICTED outcome of the experiment, and CPM normalisation cannot tell it apart from a technical
> offset. There is no spike-in control in the series.**
>
> ⭐⭐ **Measured consequence: the sign of the class-I result FLIPS with the normalisation choice —
> 0 of 10 genes up under the pre-registered estimator, 9 of 10 up under a housekeeping-centred one. So
> handoff night 20 §8 item 4 is ANSWERED AS NOT-ANSWERABLE from these bytes and should be RETIRED, not
> carried a fourth night.**

| Part | Verdict |
|---|---|
| `K-55-A0` gate | ⚠ **FAIL** — (i) tracks PASS, (ii) coordinates PASS, **(iii) positive control PASS**, **(iv) negative control FAIL**, **(v) gene-free window FAIL** |
| `K-55-B1` primary | **FIRED**, 0 of 10 up. ⚠ **Not readable as biology** |
| `K-55-B2` the sharper claim | **DID NOT PASS** — 0 machinery up, 0 heavy chains up. Neither half opened |
| ⭐ `K-55-C1` hazard | **DID NOT FIRE — the co-induction hazard is SUPPORTED**, and it is the one verdict robust to the defect |
| `K-55-D0` Arm D | **EXPLORATORY, NOT RUN, as declared** |

### 4.2 The positive control worked — so the perturbation is real

Published direct CIC-DUX4 targets lost promoter H3K27ac in **both** independent siRNAs: **`ETV4`
−1.6300 / −1.0282 · `ETV5` −0.9996 / −1.0186 · `DUSP4` −1.1326 / −0.9234 · `CCNE1` −1.5038 / −1.2356**;
`DUSP6` discordant. **4 of 5 against a bar of ≥ 3.** ⭐ **And it survives the centring: after it,
`CCNE1` and `ETV4` are the two most-negative genes in the whole 22-gene panel.** The knockdown worked and
acted where the published biology says it should. **That is not in doubt under either estimator.**

⚠ **`CCNE1`'s fall credits NO night and is not independent of V1's night-20 result** — it is a chromatin
read of the same direction V1 established on transcript. The standing caution is unchanged: **`CCNE1` is
fusion-DEPENDENT but not fusion-SUFFICIENT; do not call it a driver-contingent read-out and do not call it
an independent throttle.**

### 4.3 ⚠ Two defects in my own pre-registration, recorded not fixed away (ADR-0025 §1, ADR-0034)

1. **Clause (iv) is a REAL failure.** All three housekeeping promoters fell concordantly — `ACTB`
   −0.8329, `GAPDH` −0.8672, `RPL13A` −0.7052 (means) — max |Δ| **1.0457** against a `MOVE_BAR` of 0.5.
   **The bar was NOT raised and NOT lowered.** Re-cutting it to change what `K-55-B1` does is the exact
   failure mode ADR-0034 exists to prevent. ⭐ **This is the third consecutive night this project has
   declined to re-cut a gate.**
2. **Clause (v) was MIS-SPECIFIED BY ME.** The gene-free window is at background in the H3K27ac tracks
   exactly as intended (0.0103–0.0146) and "failed" only on the **Input** tracks at ~0.10 CPM — **which is
   simply what an input track's genome-wide background is.** I set the threshold without thinking about
   what I was holding to it. ⚠ **A gate can be wrong by being too STRICT as well as too lenient.** It is
   **not** re-run with a corrected number, because that would be re-cutting a gate after seeing the data.
   **Clause (v) as written must not be reused.** The overall gate verdict stays FAIL on clause (iv),
   which is the real one.

### 4.4 ⭐ The one thing that survives: `CD274` opens, and it outranks `HLA-B` under both estimators

| gene | Δ siQ | Δ siS | pre-registered | centred (post hoc) | centred rank of 22 |
|---|---|---|---|---|---|
| ⭐ **`CD274`** / PD-L1 | **+1.2808** | **+1.0764** | ✔ **UP** | **+1.9804** | **1st** |
| **`STAT1`** | **+0.8622** | **+0.6236** | ✔ **UP** | **+1.5447** | **2nd** |
| `HLA-B` | +0.2695 | +0.5881 | flat / discordant | +1.2306 | 3rd |

**`CD274` and `STAT1` are the only two of twenty-two genes called up under the pre-registered estimator
and they are ranks 1 and 2 under the post-hoc one.** They move **against** the global shift — the hardest
direction for a dilution artefact to produce — concordantly, across two independent siRNAs.

> **`[FH-N18.1]`'s co-induction hazard now has chromatin-level support in a SECOND cell line (`CDS1`)
> from a SECOND provider by a DIFFERENT assay.** Night 18's `CD274` +3.8777 was transcript, on an array,
> in `IB120`, from GSE60740's submitter.
>
> ⚠⚠ **`[FH-N18.1]` is now ASYMMETRICALLY SUPPORTED: its WARNING is better evidenced than its PREMISE.**
> The hazard half — that relieving the interferon-axis deficit co-induces the dominant T-cell checkpoint
> ligand — gained direct support. The relief half — that the deficit is one lesion that *can* be relieved
> — gained **nothing**, because the class-I arm is unreadable.
>
> ⚠ And `STAT1` opening alongside is **consistent with** PMID 37092726's protein-level
> DUX4-CTD-antagonises-STAT1 mechanism rather than independent of it. **`CD274` and `STAT1` are both
> interferon-stimulated genes, so this is ONE axis moving, not two facts** — the discipline night 18
> imposed on its own four-gene version, applied here.

### 4.5 Bounds that travel with every number above

**ONE cell line (`CDS1`), ONE laboratory, ONE harvest, ZERO biological replicates** — `siQ`/`siS` is a
two-reagent concordance check, not an n. **No p-value was computed anywhere and none should be quoted**
(declared as free choice 9 before the run). **H3K27ac at a promoter is not transcription, not protein and
not surface peptide-MHC.** **siRNA is a PERTURBATION, not a dependency screen** — it bounds
`L-D1-CRISPR-N0` and does not close it; the CIC branch has **`n = 0` in the DepMap CRISPR matrix**.
**`CDS1`'s label rests on ONE provider** (the GEO submitter + PMID 38275898); Cellosaurus, Cell Model
Passport, ATCC and DSMZ **NOT SEARCHED** for it. **`HLA-A` is at the detection floor and its Δ must not be
quoted as "`HLA-A` closes on driver removal."** The resource's own two cautions are unchanged: PMID
38275898 contains **zero mentions of BRD4, EZH2 or CDK4** — a **p300** claim only — and there is **NO DUX4
ChIP in the three primary tumours.** **Driver applicability: this is a fusion-knockdown experiment, so
everything is contingent on a fusion being present — D1+D2 ≈ 0.42 of the posterior; D1 0.311 ≈ D4 0.306,
TIED, D1 is NOT leading, and "not CIC-DUX4" is NOT established.**

## 5. Abemaciclib / CDK4-6i → interferon → antigen presentation

**Specialist: Checkpoint / T-cell, `model: sonnet`, named explicitly at spawn. Full output:
`simulation-output/v4-immune-watchdog/v21/cdk46i-interferon-bridge.md`.** This is the item the Metastatic
Disease Specialist handed V4 by name and that **both night-20 lanes missed**. **Confidence: medium on the
literature map, low on transfer — everything round-cell rests on ONE paper from ONE laboratory.**

### 5.1 The bridge is real, and it exists in Ewing — in exactly one paper

| Layer | Source | What it actually shows | Tier / Directness |
|---|---|---|---|
| **The canon** | **PMID 28813415** (breast; full text read, Extended Data not seen) | CDK4/6 inhibition lowers **DNMT1** in an **RB-dependent** way (abolished by shRNA-RB1) → endogenous retroviral de-repression → double-stranded RNA → RIG-I/MDA5 → **IFN-λ (type III)**, whose neutralising antibody **reverses the pSTAT1 rise**. ISG output is **JAK-dependent** (ruxolitinib). Antigen-processing/TAP transcripts and surface MHC-I rise. Function: OT-I co-culture, Treg suppression. ⚠ **ELISA did NOT detect IFN-α/β/γ** | `Preclinical-Animal`, **P3** |
| ⭐ **The round-cell leg — the whole of it** | **PMID 30131386** (Ewing; full text read, Supplementary not seen) | In **RB-proficient** Ewing lines, **abemaciclib at 500 nM – 1 µM for up to 16 days** lowers DNMT1 and raises **`STAT1`/`IRF1`/`CXCL10`/`IDO1`/`HLA-B` transcripts** plus **pSTAT1-Y701, IRF9 and MHC-I protein**. **MHC-I persists ~4 days after washout** | `Preclinical-Cell`/`-Animal`, **P1** |
| **Soft-tissue sarcoma** | **PMID 42284392** (*Sci Adv* 2026; UPS / fibrosarcoma / liposarcoma) | abemaciclib → dsRNA → type-I IFN → **IFN-β secretion**, with **`PSMB8`/`PSMB9` engagement** | `Preclinical-Cell`, **P2** |

⚠⚠ **Read PMID 30131386's limits before anything is built on it.** No T-cell function readout, **no PD-L1
readout**, **no TAP or immunoproteasome readout**, **no ERV result** (the assay appears in the Methods
only); the "ligand-independent" framing rests on **a non-detect ELISA with no JAK test**; immunodeficient
hosts; **the drug sponsor's own laboratory**; **no independent replication**. ⚠ **Nothing was found for
CIC-rearranged sarcoma** — stated in ADR-0026 form: *not found in the PubMed queries run on 2026-12-31;
**bioRxiv, GEO and DepMap NOT SEARCHED.***

### 5.2 ⭐ The collision I asked for — and the answer is NOT ESTABLISHED, in a specific and useful way

The question was whether a CDK4/6 inhibitor's antigen-presentation effect runs **through STAT1**, because
on the CIC branch the driver's own C-terminal domain antagonises STAT1 (**PMID 37092726**).

> **Verdict: STAT1 is NOT ESTABLISHED AS A NECESSITY, and the chain splits in two.**
> - **IFN PRODUCTION** is multi-route (RB–DNMT1–ERV, cGAS–STING, TBK1) and most plausibly runs through
>   **IRF3, not STAT1** — ⚠ **that part is inference, not tested.**
> - **ISG / MHC-I OUTPUT** runs through **STAT1/IRF9** in every model that measured it, and is
>   **JAK-dependent** in the one model that tested JAK.
> - ⚠ **No STAT1 / IRF1 / IRF9 loss-of-function experiment with a CDK4/6 inhibitor was found at all** —
>   the query joining CDK4/6 × STAT1/IRF1/JAK-STAT × MHC/HLA returned **zero hits.**
>
> ⭐ **So the predicted CIC-branch state is "LIGAND-RICH, OUTPUT-POOR": the inhibitor would still make
> interferon, and the branch would still be bad at responding to it.** The lever and the block sit on the
> **same wire**, downstream rather than upstream. **This applies on D1 only (~0.31). On D4/D5 there is no
> fusion CTD to antagonise STAT1 and the Ewing paper is the nearest anchor.** ⚠ **A prediction nobody has
> tested — `Mechanistic`, not evidence.**

⚠ **PMID 37092726's own bounds, read live:** its CIC-DUX4-specific evidence is **one human sarcoma line
(`Kitra-SRS`)** plus ectopic expression in myoblasts; **only IFN-γ was tested in the sarcoma line**; the
block of the IFN-β/MDA5/RIG-I/cGAS routes was **partial, and in myoblasts.**

### 5.3 Three further results, two of which cut against the lead

1. ⚠ **Abemaciclib's distinctness is polypharmacology, not a cleaner interferon effect.** It also inhibits
   **CDK2/cyclin A/E, CDK1, CDK9, GSK3α/β and CAMKIIγ/δ** (PMIDs 31178407, 27496135, 29133594, 28620137).
   **Palbociclib and ribociclib also raise MHC-I in ≥ 3 systems, so the interferon/MHC-I effect looks like
   a CLASS effect** — and **no head-to-head comparison of interferon or MHC-I magnitude was found.** So
   "abemaciclib specifically" is **not supported**; what *is* specific to it is extra kinase coverage.
2. ⚠⚠ **PD-L1 co-induction is UNEXAMINED in round-cell, not unsupported — and outside sarcoma the
   evidence CONFLICTS.** PD-L1 protein **rises** on CDK4/6 inhibition via **SPOP** (PMID 29160310) — and
   that route is **STAT1-INDEPENDENT**. It rises in resistant MPNST and in senescent colorectal models.
   But in CDK4/6i-senescent breast cells **MHC-I rose while `CD274` did not** (PMID 37854019). **No PD-L1
   readout appears in the text of any of the three papers in §5.1.**
   ⭐ **This matters for tonight's Sim 55 result specifically:** the SPOP route is a way for PD-L1 to rise
   **without** class I rising, which is `[FH-N18.1]`'s worst case reached by a second, independent
   mechanism.
3. ⭐ **A mechanistic reason a CDK4/6-only inhibitor might not even reach DNMT1 on this branch** — the
   specialist's `[FH-N21.3]`, and it joins three lanes' work: **CIC-DUX4 → `CCNE1` → CDK2 keeps RB
   phosphorylated**, so a CDK4/6-selective agent may fail to produce the arrest the DNMT1 effect depends
   on, and **abemaciclib's CDK2 activity may be exactly what rescues it.** ⚠ `Mechanistic`, untested, and
   it rests on `CCNE1` being elevated — which night 20 established as **fusion-dependent but not
   fusion-sufficient**, so the premise carries that discount.

### 5.4 ⚠⚠ The phenotype-lens call — and it is the reason this lead does not advance

> **CDK4/6 inhibition CONCURRENT with VDC/IE-class cytotoxics: BLUNT-direction. HAZARD.**
> Confidence **0.65** at cell level, **0.30** that it transfers to this tumour. This is §2's resolution
> applied: the antagonism is real in **RB-proficient** cells, **concurrent**, in triple-negative breast
> cancer, and **`RB1` status in this tumour class is UNMEASURED.**
>
> ⭐ **And the specialist resolved an open question in `v3`'s own record from night-20's `V-34`:** PMID
> 30131386's **in-vivo** arm was **CONCURRENT** — abemaciclib was additive with **doxorubicin in 8 of 14
> PDX models**, while **abemaciclib + cyclophosphamide showed NO added benefit.** ⚠⚠ **That is the
> closest thing to an alkylator read anywhere in this literature and it is the NEGATIVE one.** In vitro
> the same paper reports **resistance to chemotherapy during concurrent treatment, reversible after
> washout.** ⚠ **No paper read tonight tested ifosfamide. `SLFN11` × CDK4/6i returned zero hits.**

| Lead | Call | Confidence |
|---|---|---|
| CDK4/6i **concurrent** with VDC/IE-class cytotoxics | 🔴 **BLUNT-direction, HAZARD** | 0.65 cell-level / 0.30 transfer |
| CDK4/6i **sequential** after a cytotoxic | ⚠ **UNEXAMINED** for alkylators and for any round-cell model | — |
| CDK4/6i's interferon / antigen-presentation output vs chemosensitivity | ⚠ **UNEXAMINED** | — |
| Effect on the **persister reservoir** | ⚠ **BLUNT-direction, CONFLICTED, not nettable** — PMID 30131386's companion finding is a CDK4/6i **inducing quiescence** | — |

**Net: the V3→V4 bridge the Metastatic Specialist spotted is real, is P1 in Ewing, and is carried by an
arrest-class agent whose concurrent combination with this phenotype's own effective chemotherapy points
the wrong way, gated on an unmeasured `RB1`.** It is logged as a **bridge with a hazard attached**, not as
a lever. **It does not advance and it is not proposed for promotion.**

## 6. PRAME — the presentation night

**Specialist: Neoantigen / Vaccine (clinical), `model: sonnet`, named explicitly. Full output:
`simulation-output/v4-immune-watchdog/v21/prame-presentation-axis.md`, tagged
`Clinical / Experimental — for awareness only.` Confidence: LOW–MEDIUM.** It was a **presentation** night,
not an expression night; the 8/8-vs-2/10 expression result was **not re-derived**.

### 6.1 The collision — NOT CONFIRMED AND NOT REFUTED, which is the honest answer

> **The processing chain PRAME needs is HALF-ESTABLISHED, and the half that bears on this branch is the
> half nobody has tested.**

| Link | Status |
|---|---|
| PRAME peptides **are** eluted from **HLA-A\*02:01** on tumour cells | **Established in other entities.** `SLLQHLIGL` detected in **4/4 HLA-A\*02⁺ PRAME⁺ NUT-carcinoma samples** (PMID 41644270) and in an osteosarcoma line (PMID 34818552) |
| **Proteasomal** processing | Shown **in vitro for four epitopes** including `SLLQHLIGL` (PMID 11136822) |
| **Immuno**proteasome dependence | Shown for **one** epitope, `ALYVDSLFFL` (PMID 28628042). ⚠⚠ **That paper names β5i = `PSMB8`, NOT the `PSMB9` this lane measured at or below array background in 7 of 14 CIC-DUX4 tumours.** Whether `SLLQHLIGL` — the epitope the constructs target — needs the immunoproteasome: **not found in the queries run; epitope databases and sponsor data NOT SEARCHED** |
| **TAP** dependence | ⚠ **ASSUMED from canonical biology and NEVER TESTED FOR PRAME** |
| **A PRAME peptide–HLA measurement in any CIC-rearranged or Ewing TUMOUR TISSUE** | ⚠⚠ **DOES NOT EXIST in what was searched.** And **no study read measured TAP, `B2M` or `PSMB` status alongside its mass spectrometry** |

**Indirect support for the collision, in related tumours:** natural-affinity PRAME-specific T cells
**failed to recognise native antigen on Ewing cells** (PMID 24973179) · **HLA class I was lost in 79% of
Ewing tumours, with lung metastases consistently lacking it** (PMID 19274709) · in TCGA/CCLE sarcomas
**PRAME expression correlates NEGATIVELY with antigen-presentation genes** (PMID 28630682).

**Evidence against a decisive collision, and it is real:** one PRAME bispecific killed with **as few as
10 epitopes per cell** (PMID 39659431), and a PRAME-expressing **Ewing line (`TC32`) was killed by an
engineered PRAME TCR** (PMID 34818552). ⭐ **So the question is peptide–HLA DENSITY against CONSTRUCT
SENSITIVITY, not present-versus-absent** — which is a materially different and more tractable question
than the one this lane has been posing.

⚠⚠ **The `L-V4-IFN-INPUT` collision is on the SAME AXIS as the PRAME expression finding, not beside it.
PRAME gets NO second night for `L-V4-IFN-INPUT` and `L-V4-IFN-INPUT` gets no night from PRAME.**

### 6.2 The registry picture — verified live 2026-12-31, registry facts only

⚠⚠ **None of these is an access route for anyone. Eligibility is determined by those trials' investigators
and by no one else** (`SCOPE.md`). **No investigator named in any record was contacted.**

| NCT | Construct | Status | HLA requirement | Sarcoma eligible? |
|---|---|---|---|---|
| `NCT03686124` | IMA203 TCR-T | **RECRUITING** | **HLA-A\*02:01** | Not listed as a condition; **the phase-1 paper (PMID 40205198) reports treating sarcoma patients** |
| `NCT04262466` | brenetafusp | ACTIVE_NOT_RECRUITING | HLA-A\*02:01 + PRAME⁺ | no sarcoma named |
| `NCT05958121` | IMA402 | RECRUITING | *"confirmed HLA status"*; **allele not stated — none asserted** | generic solid tumour |
| `NCT07686367` | brenetafusp (NCI) | NOT_YET_RECRUITING | HLA-A\*02:01 | ⚠ **synovial sarcoma and myxoid/round-cell liposarcoma ONLY — not CIC, not Ewing** |
| `NCT07156136` | IMC-P115C | RECRUITING | HLA-A\*02:01 + PRAME⁺ | no sarcoma named |
| ⭐ `NCT07172958` | PRAME-specific T cells **+ B7-H3 CAR-T** | RECRUITING | no allele criterion found — **`[VERIFY]`** | ⭐ **Ewing sarcoma listed**, registry ages 1–23 |

Also read: `NCT05812027` (TScan screening; collects HLA genotype **and HLA loss of heterozygosity**;
"Sarcoma" listed), `NCT07266298`, `NCT06743126`, `NCT06112314`, `NCT03503968` (**TERMINATED**),
`NCT06660420`. ⚠⚠ **No registry record lists CIC-rearranged sarcoma — a COVERAGE GAP, not a null.**

### 6.3 Three things this forecloses, and one it opens

1. ⚠⚠ **PRAME is NOT a replacement for the demoted surface target `CD276`, and this is now sourced rather
   than asserted.** PRAME is intracellular and reachable **only** through HLA class I, so it carries **an
   allele gate and a class-I-function gate that a surface CAR or ADC does not.** ⭐ And note the second
   edge: **low class I would raise NK missing-self visibility** — so the same property that hurts the
   PRAME route helps the NK route. **That belongs to the NK leg, and `L-V34-NKRATIO-FAVOURED` already
   carries it.**
2. ⚠ **Escape precedents exist in SIBLING HLA-restricted programmes, not in PRAME:** WT1 TCR-T with
   **β1i (`PSMB9`) loss** (PMID 35138909), tebentafusp with **HLA haplotype loss** (PMID 42165161), Merkel
   cell TCR-T with **class-I silencing** (PMID 42715345). ⚠ **No PRAME-construct escape case was found in
   PubMed; conference abstracts and regulatory documents NOT SEARCHED.**
3. ⭐ **The reversal direction is DRIVER-DEPENDENT, which is a new and useful distinction.** On **D1**, the
   DUX4 C-terminal domain blocks STAT1 (PMID 37092726), which argues **against** IFN-γ priming as a way to
   raise presentation — while **p300/CBP inhibition restored MHC-I in the mouse CIC::DUX4 model** (PMID
   41299516). On **D4/D5**, Ewing class-I loss is **regulatory and IFN-γ-reversible in lines**. **So the
   same intervention has opposite prospects on the two tied driver hypotheses** — and the driver is a coin
   flip.

**Confidences:** PRAME peptides presentable on HLA-A\*02:01 in some tumours **0.85** · the collision holds
at protein level **0.45** · the CIC branch presents PRAME at a constructible density **0.25 (unmeasured)** ·
a PRAME-directed construct controls this entity **≤ 0.10, unchanged.**

⚠ **Two self-reported weaknesses I am carrying forward rather than smoothing:** the specialist did not
re-read `B2M` in `v4-night18-summary.md` and took it from its tasking; and the **IMA203 ↔ anzutresgene
autoleucel** mapping is **unverified `[VERIFY]`.** Grounding exit 0 — but **`PRAME` did not ground as a
gene and "B7-H3" was split into "B7" and "H3"**: coverage gaps, not absences.

## 7. Registry and catalog maintenance

**All read live from `clinicaltrials.gov/api/v2` on 2026-12-31, HTTP 200.** ⚠⚠ **Registry facts.
Not access routes. Eligibility is determined by those trials' investigators and by no one else**
(`SCOPE.md`). **Perishable — re-verify before any reuse.**

| NCT | Catalog says | **Live, 2026-12-31** | Action |
|---|---|---|---|
| `NCT07089992` URSa-1 | `L-V4-URSA1-ELIGIBILITY` (night 15) + `vector-comparison.md` CLIN-2, **last update 2026-07-27**, RECRUITING | **RECRUITING** (unchanged). `lastUpdatePostDate` **2026-07-28 ACTUAL**. Phase 2, **32 ESTIMATED**, condition *"Sarcoma"*, `whyStopped` null, `hasResults` false | ⚠ **The date MOVED BY ONE DAY.** Band **PERISHABLE and unchanged**; the recorded date needs a bump to 2026-07-28. **No biological change** |
| `NCT06414434` BTX-A51 | ACTIVE_NOT_RECRUITING | **ACTIVE_NOT_RECRUITING** (unchanged), 2026-07-01 ACTUAL, Phase 1, 24 ESTIMATED. Conditions **include `CIC-Rearranged Sarcoma`** | **Confirmed. No change** |
| ⚠ `NCT02389244` REGOBONE regorafenib | `protocol-v3.md` carries **ACTIVE_NOT_RECRUITING**, results not posted | **COMPLETED**, 2026-07-21 ACTUAL, **163 ACTUAL** enrolled, **`hasResults` false**. Conditions **include `CIC-Rearranged Sarcoma`** | ⚠ **The STATUS half is STALE** (ACTIVE_NOT_RECRUITING → COMPLETED); **the "results not posted" half is still CORRECT.** `protocol-v3.md` is an **Era-A file** — **noted, NOT edited. The owner decides whether a retained Era-A protocol gets corrected** |

### 7.1 `NCT06820957` — judged, not re-queried

**I did not duplicate the parent's live call** and the termination reason had not reached me at write
time. **What a terminated front-line metastatic combination trial naming this class means for the
catalog**, independent of the reason:

- **It is a FEASIBILITY fact, not a biological one, until the reason is read.** ADR-0013 attrition
  reasons **R1 (biology/target failure)** and **R5 (commercial/operational)** are not distinguishable
  without `whyStopped`, and night 18's `NCT05120271` is the worked example: **terminated for
  *"strategic decision in line with portfolio reprioritization"* while carrying an unrelated 0-of-8
  response rate in its posted results. The two must never be merged.**
- ⚠⚠ **What it does change regardless of reason: it removes the only front-line registered study naming
  `CIC-rearranged sarcoma`, `metastatic undifferentiated round cell sarcoma`, `round cell sarcoma with
  EWSR1-non-ETS fusion` and `sarcoma with BCOR alterations` together** — i.e. the one record that enrolled
  **across the whole driver-unresolved posterior** rather than one branch of it. **For the catalog's
  combination-feasibility band that is a genuine subtraction**, and `NCT06414434` and `NCT02389244`
  (which also name `CIC-Rearranged Sarcoma`) do not replace it: one is Phase 1 and
  ACTIVE_NOT_RECRUITING, the other is COMPLETED with no results posted.
- **For the IMMUNOTHERAPY band specifically it changes little**, because it was not an immunotherapy
  study. The immunotherapy band's anchor is unchanged: **pooled bone-sarcoma ICI ORR 11.7% (95% CI
  8.0–16.1), Ewing 5.9%** (PMID 43247089), and **SARC028's Ewing 0/13**.

**Confidence 0.85** that the feasibility read above is right; **0.00** that it says anything about
biology until `whyStopped` is read.

## 8. K1 — UNEXAMINED, by name, for a TWENTIETH consecutive night

> ⚠⚠ **`K1` — any direct observation of immune engagement, or its absence, in the index phenotype —
> is `UNEXAMINED`. Not unsupported. Nobody has looked, because the data do not exist.**
> **Twentieth consecutive night. Saying it by name, as required.**

**Nothing tonight touches it, and I want to be explicit about the three things that came closest and are
not it:**

1. ⚠⚠ **PMID 41813675 is NOT a K1 answer** — it is a **170-sample / 74-patient EWING SARCOMA** proteomic
   cohort with **zero CIC, zero DUX4 and zero fusion-negative** occurrences in its full text (§3.1). The
   index phenotype **would be excluded from it by its own fusion-negative status.** **Directness P1. For
   the CIC / fusion-negative class it is a COVERAGE GAP, not a null.**
2. ⚠ **Sim 55 is not a K1 answer** — it is chromatin in **one cell line**, and K1 asks about a tumour in a
   person.
3. ⚠ **PRAME is not a K1 answer**, and nor was night 20's cyclin E1 protein. **Neither antigen expression
   nor a marker is immune engagement.**

**The closest candidate answer in twenty nights remains a PREPRINT that is a literature review with no
cohort, no assay and no original data** (`10.20944/preprints202612.2830.v1`, Europe PMC `PPR1403244`).
⚠ **Its full text was never retrieved** — the publisher served an Akamai bot page and Europe PMC returned
HTTP 500 on night 18, and **I did not attempt it again tonight and did not circumvent the block.** So the
count of CIC-rearranged cases it discusses is **still NOT VERIFIED.**

**`L-W1-K1-bound` remains the only P1 bound and was PRE-REGISTERED AS NOT RESOLVING K1, because presence
is not engagement.** It is not modelled around silently anywhere in this summary.

### 8.1 ⭐ v3's MHC-I-low vs doubly-cold fork — mine, and advanced against V4's own interest

The fork (`protocol-v3.md` §, `metastatic-disease-considerations-v3.md`, `findings-ranking.md`): is the
relapse clone **MHC-I-low but NK-ligand-RETAINED** — in which case the NK/missing-self lever, V4's
strongest, has a handle — or **DOUBLY COLD**, in which case neither effector does?

> **The accumulated V4 evidence now leans toward DOUBLY COLD, and that cuts against this vector's best
> argument. Confidence 0.40, and deliberately not higher.**

| Evidence | Direction |
|---|---|
| Activating NK-ligand **PRESENCE** replicated in 14 CIC-DUX4 primary tumours / 14 patients (`K-44-A1` did not fire) | → **MHC-I-low-NK-exposed** |
| Activating NK-ligand **ENRICHMENT** did NOT replicate: **1 of 6** in tissue vs 4 of 7 in lines; `ULBP3` +1.96 → **−0.0179, p = 0.689**; **`PVR` REVERSES with complete separation downward** (δ = −1.000, p = 1.7 × 10⁻⁵). Only `ULBP2` replicates upward | → **doubly cold** |
| ⚠ **`NCR3LG1`/B7-H6, the NKp30 activating ligand, reads LOW on the CIC branch** — 3/3 below the Ewing median, Δ −0.9240 (night 18, first measurement ever) | → **doubly cold** |
| HLA class I **lost in 79% of Ewing tumours, lung metastases consistently lacking it** (PMID 19274709, §6.1) | → MHC-I-low **confirmed**; says nothing about NK ligands |
| Sim 55 | ⚠ **says NOTHING — no NK ligand was in the panel. A gap of my own design, named** |

⚠⚠ **Three bounds that keep the fork formally OPEN.** (a) The enrichment loss is confounded across **four
simultaneous changes** — tissue↔line, array↔RNA-seq, provider **and comparator entity** — so it reads
*"enrichment NOT REPLICATED AGAINST A DIFFERENT COMPARATOR"*, **never "refuted in tissue"**. (b) **`MICA`
has no probeset on GPL17811 and `NCR3LG1` has none either — COVERAGE GAPS, never zeros.** (c) ⚠⚠ **All of
it is branch-level evidence from OTHER patients' tumours and cell lines. The fork asks about the INDEX
RELAPSE CLONE, which is K1, which is unmeasured.** **So: the fork is `UNEXAMINED` for the index
phenotype, and the branch-level lean is toward doubly cold.** Those are two different statements and
collapsing them would be the exact defect this section exists to prevent.

## 9. UNEXAMINED vs UNSUPPORTED

**A reader must be able to tell a V4 claim we DISPROVED from one NOBODY LOOKED AT. These are different
epistemic states and this lane has conflated them before. V4 has more of the second than any other vector
because the disease is too rare for dedicated trials — writing "no evidence" where the truth is "nobody
has looked" is a defect, not a conservative choice.**

**Sibling outputs read, neither from tonight (the gate was not run — see the header):**
`simulation-output/v3-hot-patching/v3-night20-summary.md` (**night 20**, V3's most recent) and
`simulation-output/mrna-vaccine-research/mrna-night19-summary.md` (**night 19**, the most recent that
existed when I started). ⚠ **`mrna-night21-summary.md` and `sims/56-cta-construct-antigen-primary-tumour/`
appeared during my run — that is the OTHER LANE working concurrently tonight. I did not read, use or
touch either, and I claim nothing from them.** Anything depending on tonight's mRNA output is
`UNEXAMINED` by dispatch, not null.

### 9.1 UNSUPPORTED — looked at, and the evidence came back against

| Claim | What killed it | How hard |
|---|---|---|
| ⚠ **"`S-A3` BLUNTS on all four legs"** | §2. **Leg 4 points toward COOPERATION** in the sequential schedule — the homologous-recombination mechanism is the mechanism of cooperation, read from the abstract; leg 2 is this project's own prediction, not evidence; leg 3 is a driver-applicability discount, not a blunting leg | **Strong on the count.** The HAZARD itself survives, narrowed to **concurrency × RB-proficiency** |
| ⚠ **Citing PMID 32109375 for CDK4/6-inhibitor blunting** | Its reported result is **cooperation when sequenced after a taxane**; the "not expected to cooperate" sentence is the field's **prior expectation** | **Strong.** Cite 22751436 / 22733811 instead, with RB-dependence attached |
| ⚠ **"Abemaciclib specifically carries the interferon bridge"** | §5.3. **Palbociclib and ribociclib also raise MHC-I in ≥ 3 systems — it reads as a CLASS effect**, and no head-to-head magnitude comparison was found | **Moderate.** What *is* abemaciclib-specific is extra kinase coverage (CDK2/1/9, GSK3, CAMKII) |
| ⚠ **PMID 41813675 as a K1 answer or a partial one** | §3.1. **Zero CIC, zero DUX4, zero fusion-negative** in its full text; it is an `EWSR1` Ewing cohort and the index phenotype would be **excluded from it** | **Strong, and it was the brief's own framing that this corrects** |
| **PMID 41813675 as a runnable matrix tonight** | §3.3. The two supplementary workbooks returned **1,816/1,817-byte HTML, not spreadsheets.** Gene coverage **NOT ESTABLISHED** | **A FETCH FAILURE, reported as one.** This is a resource boundary, **not** a null |
| **`VTCN1`/B7-H4 as a branch-discriminating target** | Night 18 `K-46-B1` fired on 2 of 3 clauses; below the expressed bar in **24/24 Ewing and 3/3 CIC lines**; two platforms, two materials, one answer | Strong for transcript. Overturnable only by protein |
| **`CD276`/B7-H3 as a *complete-separation* branch target** | Night 17: Δ +2.58 → **+0.3165, p = 0.11**, not above the comparator maximum | Strong. ⭐ **New tonight: `CD276` now has its first PROTEIN observation (§3.2) — in Ewing, in the POOR-prognosis cluster. It does not revive the separation claim** |
| **`STEAP1`-CAR route** | Near-background in **both** entities in tissue; reproduced exactly on lines as a night-18 gate | Strong, ⚠ confounded with the comparator change |
| **`NLRC5` as the demonstrated cause of `HLA-B` suppression** | Night 18: driver removal moves `NLRC5` +2.6050, `HLA-B` +0.0379; the line already sits **at** the branch tissue level | **Moderate** — one line, four alternatives unseparated. ⚠ **Sim 55 does NOT help: its class-I arm is unreadable** |
| **Saturation as a HARD CEILING for `HLA-B`** | Night 18 `K-46-D0`: the probeset reaches 13.6676 in the same series, headroom **+3.3667** | **Measured.** ⚠ **Compression remains UNEXCLUDED** |
| **"Three strikes" / a counter over non-signalling NK encounters** | `L-W1-A` **KILLED** — three independent adverse literature lines | Strong |
| **Silence alone as a safe NK trigger** | `L-W1-K3` **`OWNER-READY`** — an AND-gate is *necessary*. ⚠ **A negative result and a DESIGN CONSTRAINT, not something to act on** | Strong |
| **Junction-specific vaccine / CAR-T / TCR-T / junction ASO** | **Fusion-contingent, HELD.** D1+D2 ≈ 0.42 and **on D1 the fusion is cryptic, so no breakpoint peptide can be designed** | Strong as a **feasibility block**; **no negative biology implied** |
| **PRAME as a replacement for `CD276`** | §6.3. PRAME is **intracellular, reachable only through HLA class I** — it carries an allele gate and a class-I-function gate a surface target does not | **Strong on the category point** |
| **NY-ESO-1 / MAGE-A4 as construct antigens for this class** | Settled night 19 at **0.10**, bounded from a **6-case Ewing stratum**; ⚠ **no CIC and no undifferentiated-round-cell category among the 64 at all** | Strong **as a de-prioritisation**; ⚠ the CIC absence is a **COVERAGE GAP, not a null** |

### 9.2 UNEXAMINED — never looked at, or looked at and BLOCKED

| Gap | State | What is blocking |
|---|---|---|
| ⚠⚠ **`K1` — any direct observation of immune engagement, or its absence, in the index phenotype** | **UNEXAMINED, TWENTIETH CONSECUTIVE NIGHT** | **No such data exists in any source read.** The closest candidate is **a literature review with no cohort, no assay and no original data**, whose full text was never retrieved |
| ⚠⚠ **`RB1` status in this tumour class** | **UNMEASURED, and newly load-bearing** | §2.3. **The entire concurrent-antagonism literature behind `S-A3` is RB-dependent.** Named by no lane until night 20 §8.12. The only denominator anyone has is **50% of 1,043 sarcoma specimens Rb-positive** |
| **Surface protein, anywhere in V4** | **UNEXAMINED** | Everything in this vector is transcript, and now chromatin. **`L-V4-IMMUNOPEPTIDOME` is not merely `NOT RUN` — it is not runnable.** ⭐ **PMID 41813675 is the first NAMED human protein resource; §3.3 says it is not yet in hand** |
| **Whether any effector kills a CIC-DUX4 cell** | **UNEXAMINED** | **No NK-cytotoxicity assay against any CIC-DUX4 line exists in any source read across 21 nights.** ⚠ Partial counter tonight: a PRAME-expressing **Ewing** line (`TC32`) was killed by an engineered PRAME TCR (PMID 34818552) — **Ewing, not CIC, and a TCR not an NK cell** |
| **PRAME peptide–HLA measurement in CIC-rearranged or Ewing TISSUE** | **UNEXAMINED** | §6.1. Does not exist in what was searched. **Epitope databases and sponsor data NOT SEARCHED** |
| **Whether `SLLQHLIGL` needs the immunoproteasome** | **NOT SEARCHED** | The one immunoproteasome result is for a **different epitope** and names **`PSMB8`**, not the `PSMB9` this lane measured |
| **TAP dependence of PRAME presentation** | ⚠ **ASSUMED, NEVER TESTED** | Canonical biology stands in for a measurement |
| **PD-L1 co-induction under CDK4/6i in round-cell** | **UNEXAMINED, not unsupported** | §5.3. No PD-L1 readout in any of the three §5.1 papers. ⚠ Outside sarcoma the evidence **CONFLICTS** (SPOP route up, PMID 29160310; senescent breast flat, PMID 37854019) |
| **A STAT1/IRF1/IRF9 loss-of-function test with a CDK4/6 inhibitor** | **DOES NOT EXIST in what was searched** | The joining query returned **zero hits**. So §5.2's "ligand-rich, output-poor" prediction is **untested** |
| **CDK4/6i SEQUENTIAL after an alkylator, in any round-cell model** | **UNEXAMINED** | ⚠ And the one alkylator datum that exists points the wrong way: **abemaciclib + cyclophosphamide showed NO added benefit** in PDX (PMID 30131386, concurrent). **No paper read tonight tested ifosfamide** |
| **`SLFN11` × CDK4/6i** | **SEARCHED, ZERO HITS** | A recorded nil, not a null |
| ⚠⚠ **ICI toxicity management vs alkylator pharmacology** | **UNEXAMINED — night 18 named it the lane's biggest unexamined axis and it is STILL unexamined** | Steroid-containing IO toxicity management touches CYP3A4/CYP2B6, and cyclophosphamide and ifosfamide are **both CYP-activated prodrugs**. ⚠ **Budget reached the CDK4/6i axis instead, and I examined that one properly rather than listing all of them. This one did not get examined and I am not pretending otherwise** |
| ⚠ **Lymphodepletion conditioning for every cell-therapy route** | **UNEXAMINED** | **Cyclophosphamide + fludarabine is stated in the records for `NCT03686124`, `NCT07172958` and `NCT07266298`.** Same CYP-prodrug axis. **Never examined in this project** |
| **CIC-DUX4 branch gene dependency** | **BLOCKED** | **`n = 0` in the DepMap CRISPR matrix**; Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false`. **BioGRID ORCS, GEO custom screens and bioRxiv NOT SEARCHED** |
| **A spike-in-normalised (ChIP-Rx) H3K27ac series under CIC-DUX4 knockdown** | **NOT FOUND / NOT SEARCHED** | §4. Not in `GSE248040`, `GSE248116`, `GSE248117` or `GSE60740`; **a GEO-wide sweep NOT SEARCHED.** Without one, the class-I chromatin question is not answerable |
| **Whether a dose- or time-resolved CIC-DUX4 perturbation exists** | **NOT SEARCHED** | GEO was not searched for one this run either. **No claim that none exists** (ADR-0026) |
| **`CDS1` by any provider other than the GEO submitter** | **NOT SEARCHED** | Cellosaurus, Cell Model Passport, ATCC, DSMZ. ⚠ Night 20 found **Cellosaurus does not carry `IB120`** — a different line; **`TE441T` remains UNRESOLVED** |
| **NK ligands in the Sim 55 panel** | ⚠ **A GAP OF MY OWN DESIGN** | I panelled the class-I axis and the checkpoint ligands and **left `ULBP1-3`, `MICA/B`, `NECTIN2`, `PVR` and `NCR3LG1` out.** §8.1's fork would have been directly addressable and I did not address it |
| **Microbiome → NK / missing-self** | **UNEXAMINED, structurally** | All three anchor papers (29097494, 29097493, 33542131) are **checkpoint-response** studies in **melanoma and NSCLC/RCC/urothelial**. **No microbiome evidence of any kind bears on the NK/missing-self route** |
| **Every mRNA-dependency in V4** | **UNEXAMINED BY DISPATCH** | `CLIN-10` carries mRNA dependency `C-1` as UNEXAMINED. **The mRNA lane IS running tonight; its output arrived after mine began and I did not consume it.** No resource blocks this — only sequencing |
| **The `V2 × V4` reservoir pair** | **BLOCKED** | Sim 42: **0 of 7** ferroptosis agents in GDSC2. **NOT SEARCHED: LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID ORCS, GEO custom screens, bioRxiv.** The next action is a **SEARCH, not a computation** |

## 10. Phenotype-lens calls — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED

The phenotype's defining course is **>95% necrosis to first-line VDC/IE** and a **complete radiographic
response of relapsed lung nodules to four cycles of ifosfamide**, reading as **repair-proficient**.
**That response is the thing being studied, so it is also the thing not to break.** `UNEXAMINED` is a
**coverage state, not a fourth value.**

| V4 route / item | Call | Reasoning |
|---|---|---|
| 🔴 **`S-A3` — CDK4/6 inhibition CONCURRENT with an S-phase-dependent alkylator** | **BLUNT-direction, HAZARD — narrowed, not withdrawn** | §2. Real in **RB-proficient** triple-negative breast cancer, **concurrent** (PMIDs 22751436, 22733811, both RB-dependent and explicit). ⚠⚠ **GATED ON `RB1`, WHICH IS UNMEASURED IN THIS CLASS.** 0.80 cell-level / **0.25 transfer** |
| 🔴 **Abemaciclib (and class) concurrent with VDC/IE-class cytotoxics** | **BLUNT-direction, HAZARD** | §5.4. ⚠⚠ **The one alkylator datum in the whole literature is the NEGATIVE one — abemaciclib + cyclophosphamide showed NO added benefit in PDX** (PMID 30131386), against doxorubicin additivity in 8/14. In vitro: chemo-resistance during concurrent treatment, reversible on washout. 0.65 / **0.30 transfer** |
| ⚠ **CDK4/6i SEQUENTIAL after a cytotoxic** | **UNEXAMINED** | For alkylators and for any round-cell model. PMID 32109375's cooperation result is **pancreatic, after a TAXANE** — the index backbone contains no taxane |
| ⚠ **CDK4/6i's interferon output vs chemosensitivity** | **UNEXAMINED** | No study measured antigen presentation and chemosensitivity in the same system. **`SLFN11` × CDK4/6i: zero hits** |
| ⚠ **Effect on the persister reservoir** | **BLUNT-direction, CONFLICTED, NOT NETTABLE** | A CDK4/6i **inducing quiescence** is documented in this family (PMID 30131386's companion). ⚠ And night 20's standing call applies: **lowering fusion output is itself a published route INTO dormancy** (PMID 34997546). **Nothing measures the trade** |
| ⚠ **PRAME-directed TCR-T** | **UNEXAMINED** | **Cyclophosphamide + fludarabine lymphodepletion is stated in `NCT03686124`, `NCT07172958`, `NCT07266298`.** Both alkylators are **CYP-activated prodrugs** and conditioning moves inflammation state. **Never examined in this project** |
| ⚠ **PRAME-directed bispecifics** | **UNEXAMINED** | No lymphodepletion read in the registry text — ⚠ **which is not a finding of safety.** Cytokine-release management touches the CYP axis and was not examined |
| ⚠ **Allogeneic NK / CAR-NK** | **UNEXAMINED — still the lane's most consequential cell-therapy gap** | Same lymphodepletion axis. Unchanged from night 18 |
| ⚠ **Checkpoint blockade (PD-1/PD-L1/CTLA-4)** | **UNEXAMINED** | Not the ICI itself — **its toxicity management.** Steroids touch CYP3A4/CYP2B6. ⚠ **Night 18 named this the lane's biggest unexamined axis; it is unexamined again** |
| ⚠ **IL-15 superagonist** | **UNEXAMINED** | No alkylator-axis examination exists |
| ⚠ **Oncolytic virus** | **UNEXAMINED** | Fusion-agnostic, `Theoretical`; Ewing/round-cell data show **low** susceptibility and **no CIC-DUX4 OV data exist** |
| ⚠ **Anti-inflammatory conditioning of the TME** | **HAZARD-SHAPED and UNEXAMINED** | ADR-0006's inflammation-state lens: **lowering inflammation is not the same as improving anti-tumour immunity**, and inflammation-driven CYP downregulation means prodrug activation could move **either** way. **Direction unknown** |
| **Sim 55's chromatin measurements** | ⚪ **UNTOUCHED (earned)** | A promoter-acetylation measurement on cell lines touches no pharmacology in anyone |
| **PMID 41813675's prognostic associations** | ⚪ **UNTOUCHED (earned)** | A prognostic association read from a published cohort. ⚠⚠ **Prognostic stratification in a research cohort is NOT a monitoring recommendation for anyone** |
| **Registry verifications (§7)** | ⚪ **UNTOUCHED (earned)** | Reading a registry record changes nothing for anyone |
| ⚠ **`CD274` co-induction under any driver-directed lever** | **UNEXAMINED, and explicitly so** | Both legs unexamined on the alkylator axis. ⚠ **Do not read `UNTOUCHED` into it because the underlying measurement is untouched** |

> **Tally: BLUNT-direction 3 (two of them the same hazard seen from two sources) · PROTECT 0 ·
> UNTOUCHED (earned) 3 · UNEXAMINED 11.** ⚠⚠ **That is not a clean bill of health. The cell-therapy,
> checkpoint-toxicity, conditioning and IL-15 legs have STILL never been examined on this axis, and night
> 18 flagged the first of them as the lane's biggest gap three nights ago.** A lane reporting only
> `UNTOUCHED` here would be misreporting.

### 10.1 Dietary track — **EMPTY by outcome, not by omission**

**No dietary or supplement candidate was generated or advanced this run**, so `sarcoma-chemo-interactions`
**had nothing to screen and was NOT run vacuously.** Tonight's work is chromatin-level, literature-level
and registry-level throughout. ⚠ And the microbiome leg — where V4's dietary content would come from —
remains the one whose anchor evidence (PMIDs 29097494 / 29097493 / 33542131) is **melanoma and
NSCLC/RCC/urothelial checkpoint-response data that does not transfer cleanly and says nothing about the
NK/missing-self route**, which is this vector's strongest lever.

### 10.2 Clinical / experimental track — driver applicability tagged

| Route | Driver applicability | Status tonight |
|---|---|---|
| Allogeneic NK / CAR-NK | **fusion-agnostic** | `Theoretical`/`Preclinical-Cell`; ⚠ `CLIN-5` carries a direct negative — **GD2-CAR-NK FAILED to clear Ewing xenografts (PMID 28197367)** |
| IL-15 superagonist | **fusion-agnostic** | `Clinical-Trial` in other diseases; no round-cell data |
| Checkpoint blockade | **fusion-agnostic** | `Clinical-Trial`. **Prior: pooled bone-sarcoma ORR 11.7% (95% CI 8.0–16.1), Ewing 5.9%** (PMID 43247089); SARC028 **Ewing 0/13**. ⚠ Bone sarcomas, P1 at best |
| **Antibody / ADCC against a surface antigen** | **fusion-agnostic** | ⚠⚠ **STILL NO VALIDATED ANTIGEN** — `CD276` demoted, `VTCN1` dead, `STEAP1` closed, GD2 unresolved both ways, `ICOSLG` sign unresolved, `NCR3LG1` **low**. ⭐ **PRAME does NOT fill this slot (§6.3)** |
| **PRAME-directed TCR-T / TCR-bispecific** | **fusion-agnostic** — ⭐ **its one feasibility advantage over a junction construct** | `Clinical-Trial` (HLA-A\*02:01-restricted; §6.2). ⚠ **Two extra gates: allele and class-I function.** ⚠ **No registry record lists CIC-rearranged sarcoma** |
| Cancer-testis-antigen vaccine (`NCT07988799`) | **fusion-agnostic** | `Clinical-Trial`; CT antigens need no junction |
| **CDK4/6i as a V3→V4 priming bridge** | ⚠ **fusion-agnostic as a LEVER; its collision with STAT1 is D1-contingent (~0.31)** | `Preclinical-Cell`/`-Animal`, **P1 in Ewing on ONE paper.** 🔴 **Carries the §5.4 hazard** |
| Oncolytic virus | **fusion-agnostic** | `Theoretical`. Gating experiment is a **tropism screen** |
| **Junction-specific vaccine / CAR-T / TCR-T / junction ASO** | ⚠ **`fusion-confirmed only` — HELD** | Needs a real fusion **and** a resolved junction. **D1+D2 ≈ 0.42, and on D1 the fusion is CRYPTIC, so no breakpoint peptide can be designed** — a feasibility block, **not negative biology** |
| **Driver suppression + PD-1/PD-L1 blockade** | ⚠ **`fusion-confirmed only`** — requires a driver to suppress | `[FH-N18.1]`, and tonight its **hazard half strengthened while its premise half did not** |

## 11. Forward hypotheses

### 11.1 The three I inherited — advanced or retired by name

**`[FH-N18.1]` — "the interferon-axis deficit is one lesion, and relieving it induces its own brake."**
> ⭐ **ADVANCED, ASYMMETRICALLY, and the asymmetry is the finding.** Its **hazard half** gained direct
> chromatin-level support in a **second cell line from a second provider by a different assay**: `CD274` is
> the **most-opened locus of 22 under both estimators** (Sim 55 §4.4), Δ +1.2808 / +1.0764 across two
> independent siRNAs, **above `HLA-B` under both**. ⭐ And §5.3 supplies a **second, independent route** to
> the same worst case — the **STAT1-independent SPOP route** raises PD-L1 protein on CDK4/6 inhibition
> (PMID 29160310) while one senescent-breast model raised MHC-I **without** `CD274` (PMID 37854019).
> ⚠⚠ **Its PREMISE half gained NOTHING.** The class-I arm is unreadable (Sim 55 §3), so "one lesion that
> *can* be relieved" is no better evidenced tonight than it was on night 18. **Confidence on the hazard
> 0.70 (up from ~0.55); confidence on the relief premise 0.45, UNCHANGED.**
> **Falsifier unchanged: any CIC-DUX4 model in which driver suppression raises class I while PD-L1 stays
> at background.** Still `fusion-confirmed only`.

**`[FH-N18.2]` — "the architecture's bridge is pointed at the wrong effector."**
> **HELD, unchanged, and NOT advanced.** Sim 55 **could** have tested it and **did not**, because I left
> every NK ligand out of the panel (§9.2). ⚠ **That is a design gap of mine, not an absence of evidence.**
> **Confidence 0.50, unchanged.** ⚠ Still **consistent with, not independent of**, `CONFLICT-1`'s primary
> sources (PMIDs 21191066, 18657862), where **ligand density, not class I, moved killing.** Its falsifier
> is unchanged and **no NK-cytotoxicity assay against any CIC-DUX4 model exists in any source read.**

**`[FH-N18.3]` — "the comparator, not the material, is what collapsed Sim 43."**
> **HELD, unchanged, NOT advanced, and nothing tonight bears on it.** ⚠ It remains a **methods**
> hypothesis and **must never be ranked above a real-data finding** (ADR-0009). Its test is unchanged —
> the ligand panel in a CIC-DUX4 cohort against an **EWSR1::ETS Ewing** comparator on one platform — and
> **night 20 closed GEO at both series and sample level for that cohort.** The remaining sources are
> **SRA, EGA, dbGaP, cBioPortal and ICGC/TARGET**, and the next ones are **CONTROLLED-ACCESS — a RESOURCE
> BOUNDARY, never "no dataset exists."**

### 11.2 New tonight

**`[FH-N21.1]` — CPM normalisation is structurally wrong for any perturbation that removes a
chromatin-writer recruiter, and this family's key chromatin resource is built on it.**
*Statement.* In `GSE248040` and in any comparable series, fusion knockdown removes p300 recruitment
(PMID 38275898) and therefore plausibly lowers **global** H3K27ac — so CPM normalisation, which forces
total signal to a constant, **converts a real global biological effect into an apparent locus-specific
depletion everywhere else.** Any per-locus H3K27ac comparison across a CIC-DUX4 knockdown is therefore
**uninterpretable without a spike-in**, and the sign of any such comparison is **set by the normalisation
choice rather than by the data.**
*Mechanistic basis.* Measured tonight: `sumData` equal to within 0.01% across all six tracks while
H3K27ac `maxVal` falls **102 → 73 → 64**; all three housekeeping promoters fall concordantly
(mean **−0.8018 log₂**); and the Arm-B verdict flips from **0 of 10 up** to **9 of 10 up** between the
two estimators (Sim 55 §3).
*Study design that would test it.* **ChIP-Rx (exogenous-chromatin spike-in) H3K27ac under CIC-DUX4
knockdown**, or a global H3K27ac western / mass-spectrometric quantification from the same cells, with
the pre-registered prediction that **total H3K27ac falls measurably**.
*Falsifier.* A spike-in-normalised series in which global H3K27ac is unchanged on fusion knockdown —
which would restore CPM as valid here and make the class-I question answerable after all.
*Tier* `Mechanistic`. **Fusion-contingent as an experiment; the normalisation point itself is
fusion-agnostic and applies to any writer-recruiting fusion.** ⚠ **It is a METHODS hypothesis and must
never be ranked above a real-data finding** (ADR-0009). **Why not yet tested:** no spike-in-normalised
CIC-DUX4 H3K27ac series was found in any resource read, and a GEO-wide sweep was **NOT SEARCHED**.

**`[FH-N21.2]` — the `S-A3` hazard is a question about `RB1`, and in this class that makes it a coin flip
on an unmeasured variable.**
*Statement.* The concurrent CDK4/6i × genotoxic antagonism is **RB-dependent in every source that
measured it**, so in a tumour whose `RB1`/Rb status is unknown the hazard is neither established nor
excluded — it is **conditional on a variable nobody has measured in this entity**, and the hazard and the
drug's entire interferon-bridge mechanism **share that same dependency**, since the DNMT1 effect is also
RB-dependent (PMID 28813415, abolished by shRNA-RB1).
*Mechanistic basis.* PMID 22751436 — *"CDK4/6 inhibition does not alter the therapeutic response of
RB-deficient TNBC cells"*; PMID 22733811 — arrest *"prevented the induction of DNA damage and associated
cell death in an RB-dependent manner"*; PMID 28813415 — DNMT1 suppression abolished by RB1 knockdown.
Against **50% of 1,043 sarcoma specimens Rb-positive** and **`RB1` status in this class UNMEASURED**.
*Study design that would test it.* **Rb immunohistochemistry or `RB1` sequencing in a CIC-rearranged /
fusion-negative round-cell series**, read against both endpoints — chemo-response and
interferon/antigen-presentation induction.
*Falsifier.* A round-cell model in which the concurrent antagonism appears **regardless** of Rb status, or
in which the interferon bridge fires in an Rb-null line.
⭐ **The sharp consequence, and it is a genuine prediction rather than a restatement: on this axis the
hazard and the benefit cannot be separated. An Rb-proficient tumour gets BOTH the interferon bridge AND
the chemo-antagonism; an Rb-deficient one gets NEITHER. There is no configuration that yields the bridge
without the hazard.** *Tier* `Mechanistic`. **Fusion-agnostic.** ⚠ **Documented as uncertainty, NOT as a
testing recommendation for anyone** (`SCOPE.md`). **Why not yet tested:** `RB1` has never been named by
any lane in this project until three nights ago.

**`[FH-N21.3]` — the PRAME question is density-versus-sensitivity, not presence-versus-absence, and that
makes it answerable.**
*Statement.* The collision between dense PRAME antigen and a suppressed class-I axis does not resolve to
"target" or "no target". It resolves to whether the **peptide–HLA copy number per cell** on this branch
clears a **construct's measured sensitivity threshold** — and at least one PRAME bispecific has a
published threshold of **~10 epitopes per cell** (PMID 39659431).
*Mechanistic basis.* PRAME presentation is HLA-A\*02:01-restricted and proteasome-dependent (PMIDs
41644270, 34818552, 11136822); class I is lost in **79% of Ewing tumours** (PMID 19274709) and PRAME
expression correlates **negatively** with antigen-presentation genes in TCGA/CCLE sarcomas (PMID 28630682)
— yet a PRAME-expressing Ewing line was still killed by an engineered TCR (PMID 34818552).
*Study design that would test it.* **Quantitative immunopeptidomics for `SLLQHLIGL` copy number per cell**
on HLA-A\*02:01⁺ CIC-rearranged and Ewing material, read against each construct's published
sensitivity — with `TAP1`, `B2M` and `PSMB8/9` measured **in the same samples**, which no study has done.
*Falsifier.* A measured copy number **above** construct threshold on a class-I-suppressed CIC-rearranged
sample would dissolve the collision; one **below it in HLA-A\*02:01⁺ Ewing** would generalise it beyond
this branch.
*Tier* `Mechanistic`/`Theoretical`. **Fusion-agnostic.** ⚠ **Not runnable in silico — named as such.**
**Why not yet tested:** no PRAME peptide–HLA measurement exists in any CIC-rearranged or Ewing tissue, and
epitope databases and sponsor data were **NOT SEARCHED**.

## 12. What I could not establish + red-team pass

### 12.1 What I could not establish

1. **Anything about the class-I axis from `GSE248040`, in either direction.** The gate failed and the
   sign flips with the normalisation choice. **Sim 55's primary criterion fired and I am reporting that I
   may not believe it.**
2. **Whether the global H3K27ac fall is technical or biological.** Both are unexcluded, and the
   biological one is the **predicted** consequence of the paper's own central finding. **No spike-in
   exists in the series.**
3. **Full text of PMIDs 32109375, 22751436, 22733811.** All three resolutions are **abstract-level**;
   32109375 and its erratum 33049208 have **no PMC copy** (re-confirmed live) and I did not circumvent the
   publisher. **The brief asked for 32109375 in full and I could not get it.**
4. **PMID 41813675's gene coverage.** The matrix **was not obtained** — the PMC supplementary fetch
   returned HTML, not spreadsheets. `HLA-A/B/C`, `B2M`, `TAP1`, `PSMB8/9`, `NLRC5`, `PRAME` are
   **COVERAGE GAPS, never nulls.** **PRIDE `PXD050234` was identified but NOT downloaded or inspected.**
5. **Whether PMID 41813675's HLA–prognosis association is tumour-cell class I or infiltrate composition.**
   The paper's own imaging says **substantially infiltrate**, and `HLA-DR` is **class II**. **I cannot
   separate them and I am not claiming the reading I would prefer.**
6. **`RB1`/Rb status in this tumour class.** Unmeasured, and tonight it became load-bearing for the
   lane's one clinically-shaped hazard.
7. **Whether `K1` has any answer anywhere.** Twentieth night. ⚠ And I did **not** retry the preprint full
   text that night 18 failed to retrieve.
8. **Whether `CDS1` is a CIC-DUX4 line by any provider other than the GEO submitter.** Cellosaurus, Cell
   Model Passport, ATCC and DSMZ **NOT SEARCHED.** No claim that it is absent from them.
9. **Anything about NK ligands tonight** — a gap in **my own** Sim 55 panel design, which left v3's
   doubly-cold fork directly testable and untested.
10. **The `NCT06820957` termination reason.** The parent was verifying it; it had not reached me. §7.1 is
    deliberately written to hold **regardless of the reason**.
11. **`NCT05958121`'s HLA allele** — the record says *"confirmed HLA status"* and names no allele, so
    **none is asserted.** And the **IMA203 ↔ anzutresgene autoleucel** mapping is **`[VERIFY]`**.
12. **ICI toxicity management vs alkylator pharmacology** — night 18's named biggest gap, **unexamined for
    a fourth night.** Budget went to the CDK4/6i axis, which I examined properly instead of re-listing
    everything. **That was a choice, and it left this one open.**

### 12.2 Red-team pass (ADR-0017)

- **Disconfirmation.** My primary criterion was **written to fire** at a declared prior of 0.35 and it
  fired — but the honest reading is harsher than that: **my gate then told me the firing is worthless as
  biology, and I reported that rather than keeping the clean negative.** A lane that stopped at
  *"`K-55-B1` fired, the class-I axis does not open"* would have published a result it had already
  disproved internally. ⚠ **And I ran the post-hoc centring knowing it might destroy my own headline. It
  did.**
- **Load-bearing assumption.** That CPM-normalised bigWig coverage supports a per-locus between-arm
  contrast. **Flip test FAILED** — and the failure is the night's main result. ⚠ **The second
  load-bearing assumption survives: that the positive control validates the perturbation.** It holds under
  both estimators (`CCNE1` and `ETV4` are the two most-negative genes after centring), so **the knockdown
  working is not in question; only the normalisation is.**
- **Alternative outside this lane.** Three. **(a)** PMID 22733811's **homologous recombination →
  non-homologous end joining** repair-channel shift is a **mutagenesis** finding on **V2's** axis, not a
  blunting finding on V4's — flagged, not annexed. **(b)** PMID 41813675's HLA signal is substantially
  **macrophage/infiltrate composition**, which is the **host-biology / TME axis (ADR-0005)**, the same
  place night 18 sent the `LYZ`/`HLA-DRA`/`CTSS` score. **(c)** The specialist flagged a
  **therapy-induced-senescence–immune axis** that fits none of V1–V4 cleanly — **candidate supplementary-
  team material, never a fifth vector (golden rule 8), and a team needs the user's agreement.**
- **Steer audit.** The brief handed me four steers and **three of them did not survive as given.**
  (i) *"PMID 41813675 is a possible partial answer to K1"* — **it is not; it is a Ewing cohort with zero
  CIC and zero fusion-negative cases**, and I corrected the brief rather than accommodating it.
  (ii) *"a computation on bytes already fingerprinted"* — **the fingerprinted bytes were the DUX4 ChIP,
  not the H3K27ac arm**; this was a new fetch. (iii) *"the one test that could move `[FH-N18.1]` from
  transcript abundance to chromatin state"* — **it moved the hazard half and could not move the premise
  half at all.** (iv) *"abemaciclib's interferon response — an arrest-class agent carrying a V3→V4
  bridge"* — **this one survived and was the most productive steer of the four**, and the specialist
  returned it with a hazard attached rather than a lever. **None of the four supplied an evidence tier.**
- **Over-hedging check.** One pass, then stop. **The two things I am most confident in are a method
  failure and a hazard narrowing** — the normalisation result (0.85) and the `S-A3` leg-count correction —
  **and both are stated without hedging.** The `CD274` chromatin result is stated as supporting **one half**
  of a forward hypothesis and not as a finding about patients, because that is all it is.

## 13. Proposed rows

**I edited NONE of these files.** `leads-register.md`, `findings-ranking.md`, `sims/00-INDEX.md`,
`CASE-BASELINE.md` and `handoff/HANDOFF.md` are untouched by this lane — another lane ran concurrently.
The sections below are ready to paste.

⚠⚠ **Read the night-crediting first. I propose that FOUR of the eight register rows credit NO night**,
because nothing in them differed on data, method, assumption or direction from the night that already
holds them. Night 20's V3 lane proposed three such rows against its own interest and the orchestrator
upheld all three; **these four are the same shape.**

## PROPOSED REGISTER ROWS

| Lead ID | Claim (one line) | Night | Confidence + basis | Tier | Independence axis vs prior night | Kill criterion | Alkylator call | Sources searched / NOT searched | Status |
|---|---|---|---|---|---|---|---|---|---|
| ⚠⚠ **`L-V4-SA3-LEGCOUNT-CORRECTED`** | **A CORRECTION to this lane's own `OWNER`-facing hazard box: night 19 §4's "`S-A3` BLUNTS on all four legs" and `salvage-0001`'s `✔ CLOSED` item 5 are WITHDRAWN AS WRITTEN. The hazard survives but is CONCURRENCY- and RETINOBLASTOMA-PROTEIN-dependent, and leg 4 points toward COOPERATION** | **night 21 (2026-12-31)** | **0.90 that the leg count was wrong; 0.80 that the concurrent-antagonism direction is real in RB-PROFICIENT cells; 0.25 that it transfers to this phenotype; 0.10 that leg 4 points toward blunting (down from the 1.00 the `✔ CLOSED` block implied).** PMID **32109375** abstract verbatim: *"sequential administration of CDK4/6 inhibitors **after taxanes cooperates**"*, the homologous-recombination repression being *"the repressive activity … on homologous recombination proteins required for the recovery from chromosomal damage"* — **the mechanism OF cooperation.** Leg 2 is this project's own prediction (not evidence); leg 3 is a driver-applicability discount (not a blunting leg) | `Mechanistic` (leg 1) + `Preclinical-Cell` (22751436, 22733811) — ⚠ **abstract-level throughout; see kill criterion** | **YES — data.** Night 20's orchestrator read **one** abstract; this night read **all three** and the two that actually carry the hazard had never been read by anyone (`[VERIFY]` until now) | **Full text of PMIDs 32109375 / 22751436 / 22733811. NOT RETRIEVED — 32109375 and erratum 33049208 have NO PMC copy (re-confirmed live 2026-12-31); the publisher block was NOT circumvented. ADR-0020's abstract-level `[VERIFY]` STANDS on every full-text detail** | 🔴 **BLUNT-direction, HAZARD — narrowed, not withdrawn.** Concurrent × RB-proficient | **Searched live 2026-12-31:** NCBI E-utilities (all three abstracts), PMC ID converter. **NOT searched:** full text by any route; EMA/FDA labels; any round-cell CDK4/6i × alkylator study | **`OBSERVATION` + `HAZARD`. ⚠⚠ The hazard STANDS. What changes is its SHAPE and its COUNT.** ⛔ **Stop writing "BLUNTS on all four legs." ⛔ Stop citing 32109375 for blunting at all** — cite **22751436** and **22733811**, **always with their RB-dependence** |
| ⭐⭐ **`L-V4-RB1-GATES-SA3`** | **NEW, and it converts a hazard into a value-of-information item: the ENTIRE concurrent CDK4/6i × genotoxic antagonism literature is RETINOBLASTOMA-PROTEIN-DEPENDENT, and `RB1` status in this tumour class is UNMEASURED** | **night 21 (2026-12-31)** | **0.85 that the RB-dependence is correctly read from the sources; 0.00 that `RB1` status in this class is known.** PMID 22751436 verbatim: *"CDK4/6 inhibition **does not alter** the therapeutic response of **RB-deficient** TNBC cells"*. PMID 22733811: antagonism *"in an **RB-dependent** manner"*. ⭐ And PMID **28813415**: the DNMT1/interferon bridge is **also** RB-dependent (abolished by shRNA-RB1) — **so hazard and benefit share one gate.** Against the only denominator available: **50% of 1,043 sarcoma specimens Rb-positive** | `Preclinical-Cell` (the RB-dependence) — ⚠ **no tier for the index phenotype, because nothing was measured in it** | **n/a — first night of this lead** | **An `RB1`/Rb measurement in a CIC-rearranged or fusion-negative round-cell series; OR a round-cell model showing the concurrent antagonism regardless of Rb status** | 🔴 **BLUNT-direction, but CONDITIONAL on an unmeasured variable — and that is the row's point** | **Searched live 2026-12-31:** NCBI for 22751436, 22733811, 28813415. **NOT searched:** any Rb IHC series in round-cell sarcoma; cBioPortal; TARGET | **`EXPLORING` (1 night).** ⚠⚠ **A 50% prior on the gating variable is NOT reassurance — this does NOT reduce the hazard, it relocates it.** ⭐ **The non-obvious consequence: there is NO configuration that yields the interferon bridge WITHOUT the chemo-antagonism, because both are RB-dependent.** ⚠ **Documented as uncertainty, NOT a testing recommendation for anyone** (`SCOPE.md`) |
| ⭐⭐ **`L-METHOD-CPM-CHIP-INVALID`** | **NEW — `GSE248040`'s CPM-normalised H3K27ac bigWigs CANNOT support a per-locus knockdown contrast, because the perturbation removes the p300-recruiting fusion and CPM forces total signal constant. THE SIGN OF THE CLASS-I RESULT FLIPS WITH THE NORMALISATION CHOICE** | **night 21 (2026-12-31)** | **0.85.** Measured: `sumData` equal to within **0.01%** across all six tracks while H3K27ac `maxVal` falls **102 → 73 → 64**; all three housekeeping promoters fall concordantly (`ACTB` −0.8329, `GAPDH` −0.8672, `RPL13A` −0.7052; **max \|Δ\| 1.0457 vs a declared bar of 0.5**); and Arm B goes from **0 of 10 up** (pre-registered) to **9 of 10 up** (post-hoc centred) | `Mechanistic` — ⚠⚠ **a METHODS result; NEVER ranked above a real-data finding** (ADR-0009) | **n/a — first night.** No prior night examined normalisation in this resource | **A spike-in-normalised (ChIP-Rx) H3K27ac series under CIC-DUX4 knockdown showing global H3K27ac is UNCHANGED — which would restore CPM as valid and make the class-I question answerable** | ⚪ **UNTOUCHED (earned)** — a normalisation finding touches no pharmacology | **Searched:** `GSE248040` (6 tracks by remote range read), `GSE248116` (sample level, arm assignment only), live UCSC hg19. **NOT searched:** a GEO-wide sweep for a spike-in-normalised CIC-DUX4 H3K27ac series; PRIDE; any global H3K27ac quantification | **`EXPLORING` (1 night), and it RETIRES A CARRIED ITEM.** ⚠⚠ **Handoff night 20 §8 item 4 is ANSWERED AS NOT-ANSWERABLE from these bytes and should be retired, not carried a fourth night.** ⚠ **Two candidate causes UNSEPARATED — technical dilution vs a REAL global acetylation fall, which is the PREDICTED consequence of PMID 38275898's own central finding** |
| ⭐ **`L-V4-CD274-CHROMATIN-OPENS`** | **NEW — on CIC-DUX4 knockdown, `CD274`/PD-L1 is the MOST-OPENED promoter of 22 under BOTH estimators, and it exceeds `HLA-B` under both** | **night 21 (2026-12-31)** | **0.70 that the chromatin observation is right; 0.00 that it changes any clinical outcome.** Δ **+1.2808** (siQ) and **+1.0764** (siS) — **concordant across two independent siRNAs against the fusion** — and **rank 1 of 22** after post-hoc centring (+1.9804), with `STAT1` rank 2 (+1.5447). ⭐ **It moves AGAINST the global downward shift, the hardest direction for a dilution artefact to produce** | `Preclinical-Cell` (chromatin, one line) | **YES — data + method.** Night 18's `CD274` +3.8777 was **transcript, on an array, in `IB120`, from a different provider**; this is **chromatin, ChIP-seq, in `CDS1`, from a second provider** | **A CIC-DUX4 model in which driver suppression leaves PD-L1 at background; OR a SURFACE PD-L1 flow measurement showing no protein change under knockdown. ⚠ Not runnable in silico — named as such** | ⚠ **UNEXAMINED.** The combination it implies (driver suppression + PD-1/PD-L1 blockade) involves **steroid-containing IO toxicity management**, which touches CYP3A4/CYP2B6 and therefore alkylator prodrug activation. **Not examined — do not read `UNTOUCHED` into this** | **Searched:** `GSE248040` `GSM7905067`–`72`. **NOT searched:** any PD-L1 IHC series in CIC-rearranged sarcoma; protein-level PD-L1 anywhere in this class | **`EXPLORING` (2 nights — second night of the `CD274` observation, first at chromatin level).** ⚠⚠ **It does NOT stand alone as a separate fact: `CD274` and `STAT1` are BOTH interferon-stimulated genes, so this is ONE axis moving, not two.** ⚠ **It supports `[FH-N18.1]`'s HAZARD half only.** **Fusion-contingent — requires a driver to suppress** |
| ⚠⚠ **`L-V4-K1-UNRESOLVED`** | ⚠ **TWENTIETH CONSECUTIVE NIGHT: immune-engagement data on the index phenotype does not exist, and the newly-named protein atlas is NOT an answer** | **night 21 (2026-12-31)** | **0.00 that `K1` is resolved.** PMID **41813675** is a **170-sample / 74-patient EWING SARCOMA** proteomic cohort — full text retrieved from `PMC13111610` and counted programmatically: **"CIC" 0 occurrences, "DUX4" 0, "fusion-negative" 0.** The index phenotype **would be excluded from it by its own fusion-negative status** | **NONE — a cohort in a different entity is not a tier for this one** | **`NO` — nothing new was measured in the index phenotype** | **Any direct observation of immune engagement, or its absence, in the index phenotype** | ⚪ **UNTOUCHED (earned)** | **Searched live 2026-12-31:** NCBI E-utilities, PMC full text, PMC ID converter. ⚠ **NOT searched (and NOT retried):** the night-18 preprint's full text — the Akamai block and the Europe PMC HTTP 500 were not attempted again | **`STALLED`, twentieth night.** ⚠⚠ **Neither PMID 41813675, nor PRAME, nor Sim 55, nor night 20's cyclin E1 protein is a `K1` answer.** ⚠ **`L-W1-K1-bound` remains the only P1 bound and was PRE-REGISTERED AS NOT RESOLVING `K1`, because presence is not engagement. Saying it again.** ⚠ **The closest candidate answer in twenty nights is still a literature review with no cohort, no assay and no original data** |
| ⭐ **`L-V4-EWS-PROTEOME-HLA-PROGNOSIS`** | **NEW — the first PROTEIN-level, human-tumour, prognostically-anchored result on V4's own axis: HLA proteins + type-I interferon signalling + proteasome activity are the GOOD-prognosis module in Ewing sarcoma** | **night 21 (2026-12-31)** | **0.90 that the association is correctly transcribed; 0.30 that it transfers to the index phenotype; 0.35 that it is tumour-cell class I rather than infiltrate composition.** PMID **41813675**, verbatim from the retrieved full text: good prognosis (no relapse, no metastasis, > 3 y disease-free) *"showed enrichment of **HLA proteins and type 1 interferon signaling, as well as proteasome activity**"*, poor prognosis *"oxidative phosphorylation, cell cycle, and DNA replication"*, **FDR < 0.02**. Validated by multiplexed immunofluorescence on **25 samples** | `Mechanistic` (a prognostic **association** in a human cohort, not an intervention) — **Directness P1, never P0** | **YES — data.** The first protein resource this lane has ever had on this axis; everything prior is transcript | **A protein-level class-I / interferon measurement in a CIC-rearranged or fusion-negative round-cell cohort finding NO prognostic association** | ⚪ **UNTOUCHED (earned).** ⚠⚠ **Prognostic stratification in a research cohort is NOT a monitoring recommendation for anyone** | **Searched live 2026-12-31:** NCBI, PMC `PMC13111610` full text, PMC supplementary `bin/` path, data-availability statement. ⚠ **FETCH FAILED: both supplementary workbooks returned 1,816/1,817-byte HTML, not spreadsheets — the processed matrix is NOT IN HAND.** **NOT searched/downloaded:** PRIDE `PXD050234`, ProteomeXchange, BioImage Archive `S-BIAD1597`, the Nature article page, the PMC OA package | **`EXPLORING` (1 night).** ⚠⚠ **Gene coverage for `HLA-A/B/C`, `B2M`, `TAP1`, `PSMB8/9`, `NLRC5`, `PRAME` is NOT ESTABLISHED — main-text counts are all 0 but a MAIN-TEXT absence is NOT MATRIX absence. COVERAGE GAP (ADR-0026), never a null.** ⚠⚠ **The direction of causation cuts AGAINST V4: the paper's own imaging shows the signal is substantially MACROPHAGE/INFILTRATE composition and `HLA-DR` is CLASS II — the same error night 18 caught in `L-V4-THREEGENE-NO-COLLISION`.** ⭐ **Incidental: the first protein-level `CD276` observation this lane has had — in the POOR-prognosis neutrophil cluster. It does NOT revive the demoted separation claim** |
| **`L-V4-PRAME-PRESENTATION-GATED`** | **PRAME's presentation chain is HALF-established, and the half that bears on this branch is the half nobody has tested — PRAME is intracellular, HLA-A\*02:01-restricted, and is NOT a replacement for the demoted surface target `CD276`** | **night 21 (2026-12-31)** | **0.85 that PRAME peptides are presentable on HLA-A\*02:01 in some tumours; 0.45 that the collision holds at protein level; 0.25 that the CIC branch presents PRAME at a constructible density (UNMEASURED); ≤ 0.10 that a PRAME construct controls this entity, UNCHANGED.** Proteasomal processing shown in vitro for four epitopes incl. `SLLQHLIGL` (PMID 11136822); immunoproteasome dependence shown for **one** epitope naming **`PSMB8`** not `PSMB9` (PMID 28628042); ⚠ **TAP dependence ASSUMED, NEVER TESTED FOR PRAME** | `Clinical-Trial` (the constructs) + `Preclinical-Cell` (the processing chain) | ⚠⚠ **`NO — NOT A SECOND NIGHT FOR `L-V4-IFN-INPUT`, and `L-V4-IFN-INPUT` gets NO night from this.** It is a **presentation** result on the **same axis** as the interferon deficit, not beside it. It IS a first night for the presentation question itself | **A quantitative immunopeptidomic `SLLQHLIGL` copy-number measurement on HLA-A\*02:01⁺ CIC-rearranged material, read against each construct's published sensitivity, with `TAP1`/`B2M`/`PSMB8/9` measured in the SAME samples** | ⚠ **UNEXAMINED.** **Cyclophosphamide + fludarabine lymphodepletion is stated in `NCT03686124`, `NCT07172958`, `NCT07266298`** — both alkylators are CYP-activated prodrugs. **Never examined in this project** | **Searched live 2026-12-31:** NCBI (PMIDs 41644270, 34818552, 11136822, 28628042, 24973179, 19274709, 28630682, 35138909, 42165161, 42715345, 39659431, 40205198), ClinicalTrials.gov v2 (12 records). **NOT searched:** epitope databases; sponsor data; conference abstracts; regulatory documents | **`EXPLORING` (1 night, on the PRESENTATION question).** ⭐ **The reframing is the useful part: the question is peptide–HLA DENSITY vs CONSTRUCT SENSITIVITY, not presence vs absence — one bispecific killed at ~10 epitopes/cell (PMID 39659431) and a PRAME⁺ EWING line (`TC32`) was killed by an engineered TCR (PMID 34818552).** ⚠⚠ **No registry record anywhere lists CIC-rearranged sarcoma — COVERAGE GAP, not a null.** ⚠ `NCT05958121`'s allele is **not stated and none is asserted**; the **IMA203 ↔ anzutresgene autoleucel** mapping is **`[VERIFY]`** |
| ⭐ **`L-V34-CDK46I-IFN-BRIDGE`** | **NEW — an arrest-class agent carries a documented V3→V4 interferon / antigen-presentation bridge, and it exists in Ewing (P1) in exactly ONE paper from the drug sponsor's own laboratory. It is a BRIDGE WITH A HAZARD ATTACHED, not a lever** | **night 21 (2026-12-31)** | **0.85 that the effect is real in the published models; 0.25–0.30 that it transfers to this tumour.** PMID **30131386** (Ewing, RB-proficient lines, **abemaciclib 500 nM – 1 µM up to 16 days**): DNMT1 down; `STAT1`/`IRF1`/`CXCL10`/`IDO1`/`HLA-B` transcripts up; **pSTAT1-Y701, IRF9 and MHC-I protein up; MHC-I persists ~4 days after washout.** Canon: PMID **28813415** (RB-dependent DNMT1 → ERV → dsRNA → **IFN-λ**; JAK-dependent). Soft-tissue: PMID **42284392** (`PSMB8`/`PSMB9` engagement) | `Preclinical-Cell` + `Preclinical-Animal` — **Directness P1 (Ewing) / P2 (soft-tissue STS) / P3 (breast)** | **n/a — first night of this lead.** ⚠ It is **NOT** a second night for any MHC-I-priming row: the lever and the models are both new to this lane | **A CIC-DUX4 or round-cell model in which CDK4/6 inhibition fails to raise surface class I; OR an Rb-null round-cell line in which the bridge fires anyway** | 🔴 **BLUNT-direction, HAZARD.** ⚠⚠ **The only alkylator datum in the literature is the NEGATIVE one: abemaciclib + cyclophosphamide showed NO added benefit in PDX, against doxorubicin additivity in 8 of 14** (PMID 30131386, **concurrent**). In vitro: chemo-resistance during concurrent treatment, reversible on washout. **No paper tested ifosfamide. `SLFN11` × CDK4/6i: zero hits** | **Searched live 2026-12-31:** PubMed (the queries are in ADR-0026 form in the specialist file), ClinicalTrials.gov v2 (`NCT05440786` ACTIVE_NOT_RECRUITING, `NCT06113809` RECRUITING), DailyMed. **NOT searched:** bioRxiv, GEO, DepMap; EMA; the Verzenio indication text (**`[VERIFY]`**) | **`EXPLORING` (1 night), and HELD rather than advanced.** ⚠⚠ **"Abemaciclib specifically" is NOT supported — palbociclib and ribociclib raise MHC-I in ≥ 3 systems, so it reads as a CLASS effect with no head-to-head magnitude comparison found.** ⚠⚠ **STAT1 is NOT ESTABLISHED as a necessity: the output tier runs through STAT1/IRF9 where measured, the PRODUCTION tier probably through IRF3 — inferred, not tested — and the joining query returned ZERO hits.** ⚠ **`CDK4` is NOT driver-robust; it is UNMEASURED on the CIC branch** |

### Rows I propose should credit NO night

| Lead ID | Why no night | Proposed cell |
|---|---|---|
| **`L-D1-NLRC5-HLAB-NOT-CAUSAL`** | Sim 55 **could not test it** — the class-I arm is unreadable (gate failure). Nothing differed on data, method, assumption or direction **that produced an interpretable result** | **`NO — gate failed; no interpretable result`**, count unchanged at 1 night, confidence **0.60 UNCHANGED** |
| **`L-D1-TRANSACTIVATOR-UNCOUPLED`** | Same. The chromatin read was designed to bear on it and **does not** | **`NO — gate failed`**, 2 nights unchanged, **0.65 UNCHANGED** |
| **`L-D1-MHCI`** | Sim 55's class-I numbers are **not interpretable in either direction** and must not be quoted for or against the module | **`NO — gate failed`**, unchanged. ⚠ **Do NOT quote Sim 55's `HLA-A` −0.6349/−0.9002 as "`HLA-A` closes on driver removal" — it is at the DETECTION FLOOR** |
| **`L-V4-NKLIGAND-BRANCH-PRESENT`** | Its third-night criterion (the panel against an **EWSR1::ETS Ewing** comparator on one platform) was **not met and not attempted**. ⚠ And I left every NK ligand out of the Sim 55 panel | **`NO — criterion not attempted`**, 2 nights unchanged, **PRESENCE 0.85 / ENRICHMENT 0.15 UNCHANGED** |
| **`L-V4-URSA1-ELIGIBILITY`** | A date moved by one day with **no status change and no biological content** | **`NO — perishable re-verification only`.** Update the recorded `lastUpdatePostDate` to **2026-07-28 ACTUAL**; status **RECRUITING** unchanged |
| **`L-V4-CD276-BRANCH`** | ⭐ **A protein observation now exists (§3.2) but it is in EWING, not CIC, and it bears on the demoted *separation* claim not at all** | **`NO — different entity`**, 2 nights unchanged, **0.45 on direction UNCHANGED.** ⚠ Add only: *"first protein-level `CD276` observation (PMID 41813675, Ewing, poor-prognosis cluster) — does not revive the separation form"* |

## PROPOSED FINDINGS-RANKING ROWS

**For `§W — Night 21 (2026-12-31)`.** ⚠ **Every row carries a blunt/protect/untouched call or
`UNEXAMINED`** (the fourth-axis maintenance rule). ⚠⚠ **The two `Mechanistic`/methods rows must be ranked
BELOW every real-data row in this section (ADR-0009).**

| Finding | Source | Evidence tier | Confidence | Feasibility | Note |
|---|---|---|---|---|---|
| ⭐⭐ **HLA proteins + type-I interferon signalling + proteasome activity are the GOOD-prognosis module at PROTEIN level in Ewing sarcoma (170 samples / 74 patients, >10,000 proteins, FDR < 0.02), validated by multiplexed immunofluorescence on 25 samples** | PMID **41813675** / `PMC13111610`, full text read live 2026-12-31; `v4-night21-summary.md` §3 | `Mechanistic` (a prognostic **association**, not an intervention); **Directness P1** | **0.90** transcription / **0.30** transfer / **0.35** that it is tumour-cell class I rather than infiltrate | **F5 — not an intervention.** ⚠ The processed matrix is **NOT IN HAND** (fetch returned HTML); PRIDE `PXD050234` **not downloaded** | ⚪ **UNTOUCHED (earned).** ⚠⚠ **Ewing, not CIC — zero CIC / DUX4 / fusion-negative occurrences; NOT a `K1` answer.** ⚠⚠ **Direction of causation cuts AGAINST V4 — the paper's own imaging says substantially macrophage/infiltrate, and `HLA-DR` is class II** |
| ⭐ **On CIC-DUX4 knockdown, `CD274`/PD-L1 is the most-opened promoter of 22 under both estimators (Δ +1.2808 / +1.0764, concordant across two independent siRNAs) and exceeds `HLA-B` under both** | Sim 55 `K-55-C1`; `sims/55-chromatin-class-i-axis/RESULTS.md` §4 | `Preclinical-Cell` (chromatin, ONE line) | **0.70** on the observation / **0.00** that it changes any outcome | **F5** | ⚠ **UNEXAMINED** — the implied combination involves steroid-containing IO toxicity management, which touches CYP3A4/CYP2B6. ⚠⚠ **ONE axis moving, not two facts — `CD274` and `STAT1` are both ISGs.** Supports `[FH-N18.1]`'s **hazard half only.** **Fusion-contingent** |
| ⚠⚠ **The `S-A3` "BLUNTS on all four legs" reading is WITHDRAWN: leg 4 (homologous recombination, PMID 32109375) is the mechanism of COOPERATION in the sequential schedule; the hazard survives as CONCURRENCY- and RB-dependent, carried by PMIDs 22751436 and 22733811** | `v4-night21-summary.md` §2; three abstracts read live 2026-12-31 | `Mechanistic` (leg 1) + `Preclinical-Cell` (22751436, 22733811) — ⚠ **abstract-level, `[VERIFY]` on full text** | **0.90** on the count being wrong / **0.80** direction in RB-proficient cells / **0.25** transfer | **F5 — a correction** | 🔴 **BLUNT-direction, HAZARD — narrowed, not withdrawn.** ⛔ **Stop citing 32109375 for blunting** |
| ⭐⭐ **The concurrent CDK4/6i × genotoxic antagonism is RB-DEPENDENT in every source that measured it, and `RB1` status in this tumour class is UNMEASURED — hazard and interferon-bridge benefit share ONE gate** | `v4-night21-summary.md` §2.3, `[FH-N21.2]`; PMIDs 22751436, 22733811, 28813415 | `Preclinical-Cell` | **0.85** on the RB-dependence / **0.00** that `RB1` status is known here | **F5 — a value-of-information item** | 🔴 **BLUNT-direction, CONDITIONAL on an unmeasured variable.** ⚠ **A 50% prior (50% of 1,043 sarcoma specimens Rb-positive) is NOT reassurance.** ⚠ **Uncertainty, NOT a testing recommendation** |
| ⭐ **A V3→V4 interferon / antigen-presentation bridge exists on an arrest-class agent and is documented in Ewing (abemaciclib 500 nM–1 µM, MHC-I protein up, persisting ~4 days after washout) — in exactly ONE paper, from the sponsor's own laboratory, with no independent replication** | PMID **30131386**; canon PMID 28813415; STS PMID 42284392; `v21/cdk46i-interferon-bridge.md` | `Preclinical-Cell` + `Preclinical-Animal`; **P1 Ewing / P2 STS / P3 breast** | **0.85** in the published models / **0.25–0.30** transfer | **F2–F3** (CDK4/6 inhibitors are approved in other indications) — ⚠ **but see the note** | 🔴 **BLUNT-direction, HAZARD. The only alkylator datum is the NEGATIVE one: abemaciclib + cyclophosphamide showed NO added benefit in PDX.** ⚠ **"Abemaciclib specifically" NOT supported — class effect.** ⚠ **STAT1 necessity NOT ESTABLISHED.** ⚠ **`CDK4` is UNMEASURED on the CIC branch** |
| **PRAME's presentation chain is half-established; it is HLA-A\*02:01-restricted and intracellular, so it is NOT a replacement for the demoted surface target `CD276`. The real question is peptide–HLA DENSITY vs CONSTRUCT SENSITIVITY (~10 epitopes/cell for one bispecific), not presence vs absence** | `v21/prame-presentation-axis.md`; PMIDs 41644270, 34818552, 11136822, 28628042, 39659431 + 12 NCTs verified live | `Clinical-Trial` (constructs) + `Preclinical-Cell` (chain) | **0.85** presentable in some tumours / **0.45** collision at protein level / **0.25** constructible density here / **≤ 0.10** controls this entity | **F3** for the constructs; **F5** for this entity — ⚠⚠ **no registry record anywhere lists CIC-rearranged sarcoma** | ⚠ **UNEXAMINED** — cyclophosphamide + fludarabine lymphodepletion named in three records. ⚠⚠ **NOT a second night for `L-V4-IFN-INPUT` — same axis, not beside it.** ⚠ **TAP dependence ASSUMED, never tested for PRAME** |
| ⚠ **Twentieth consecutive night: `K1` — any direct observation of immune engagement in the index phenotype — is `UNEXAMINED`. The newly-named protein atlas is a Ewing cohort and is not an answer** | `v4-night21-summary.md` §8 | **NONE — a cohort in a different entity is not a tier for this one** | **0.00** that `K1` is resolved | n/a | ⚪ **UNTOUCHED (earned).** ⚠ **Neither PMID 41813675, nor PRAME, nor Sim 55, nor cyclin E1 is a `K1` answer.** ⚠ **The closest candidate in 20 nights is still a literature review with no cohort, no assay, no original data** |
| **Branch-level V4 evidence now leans toward DOUBLY COLD rather than MHC-I-low-NK-exposed — against this vector's strongest lever** | `v4-night21-summary.md` §8.1; nights 17–18 (Sims 43/44/46) | `Mechanistic` (tissue array) + `Preclinical-Cell` (lines) | **0.40**, deliberately not higher | **F5** | ⚪ **UNTOUCHED (earned).** ⚠⚠ **The fork asks about the INDEX RELAPSE CLONE, which is `K1`, which is unmeasured — so the fork stays formally `UNEXAMINED` for the index phenotype and only the BRANCH-level lean moved.** ⚠ **Enrichment loss is confounded across FOUR simultaneous changes; `MICA` and `NCR3LG1` are COVERAGE GAPS on GPL17811, never zeros** |
| ⚠ **`NCT02389244` (REGOBONE regorafenib) is COMPLETED, not ACTIVE_NOT_RECRUITING as `protocol-v3.md` carries it; 163 ACTUAL enrolled, results still NOT posted. Conditions include `CIC-Rearranged Sarcoma`** | ClinicalTrials.gov API v2, live 2026-12-31, HTTP 200 | — (a feasibility fact, **no tier**) | **0.95** on the registry facts | **F-band affected: the trial is closed** | ⚪ **UNTOUCHED (earned).** ⚠ **Era-A file — NOTED, NOT EDITED. The owner decides whether a retained Era-A protocol gets corrected.** ⚠ **Registry fact, never an access route for anyone** |
| ⚠⚠ **METHODS: `GSE248040`'s CPM-normalised H3K27ac bigWigs cannot support a per-locus knockdown contrast — the Arm-B verdict flips from 0-of-10-up to 9-of-10-up between two defensible normalisations, because the perturbation removes the p300-recruiting fusion while CPM forces total signal constant** | Sim 55 `K-55-A0` (iv) + the post-hoc read; `RESULTS.md` §3 | `Mechanistic` — ⚠⚠ **a METHODS result; NEVER ranked above a real-data finding** (ADR-0009) | **0.85** | **F5** | ⚪ **UNTOUCHED (earned).** ⚠⚠ **It RETIRES handoff night 20 §8 item 4 as not-answerable from these bytes.** ⚠ **Technical dilution vs a REAL global acetylation fall are UNSEPARATED, and the biological one is PMID 38275898's own predicted consequence** |
| ⚠ **METHODS, against my own pre-registration: Sim 55's gate clause (v) was MIS-SPECIFIED — it held an Input track to an H3K27ac background threshold. A gate can be too STRICT as well as too lenient** | Sim 55 §2 (v), `RESULTS.md` §4.3 | — (a pre-registration defect, **no tier**) | **1.00** on the observation | n/a | ⚪ **UNTOUCHED (earned).** ⚠ **NOT re-run with a corrected threshold — that would be re-cutting a gate after seeing the data. Clause (v) as written must not be reused. The gate verdict stays FAIL on clause (iv), which is the real failure.** ⭐ **Third consecutive night this project has declined to re-cut a gate** |

## PROPOSED SIM INDEX ROW

| Sim | Question | Data | Headline result | Kill criterion |
|---|---|---|---|---|
| **55 — `55-chromatin-class-i-axis/`** | **Is the `NLRC5` → `HLA-B` dissociation visible in CHROMATIN STATE? Every V4 claim about the class-I / interferon axis in this project is transcript abundance. Night 18 measured, in GSE60740's `IB120` shRNA arm, `NLRC5` +2.6050, `TAP1` +1.6170, `IRF1` +1.8610, `CD274` +3.8777 and `PSMB9` +0.6167 against `HLA-B` FLAT at +0.0379, leaving four explanations unseparated. Pre-registered by the V3 lane on night 20 and NOT RUN; it is on V4's axis.** ⚠ **Also: does `CD274` open with or before `HLA-B` — the co-induction hazard in `[FH-N18.1]`?** | **Real data, remote range reads under ADR-0027.** `GSE248040` **`GSM7905067`–`GSM7905072`** — `CDS1` siCTRL / siQ / siS **H3K27ac + matched Inputs**, CPM-normalised bigWigs, hg19, **six served-object fingerprints recorded, NO sha256 and none claimed, 0 fetch failures, 22/22 windows resolved**. Arm identity read from the record: `GSE248116`'s characteristics give **`siRNAQ against CIC-DUX4`** and **`siRNAS against CIC-DUX4`** ⇒ **two independent siRNAs, ONE line, ZERO biological replicates, NO p-values computed by declaration**. hg19 TSS fetched **live** from UCSC `ncbiRefSeqCurated`, **22/22 resolved, 0 coverage gaps**. ⚠⚠ **A handoff correction: the eight bigWigs Sim 54 fingerprinted are the DUX4 ChIP (`GSM7905083`–`86`, `95`–`98`), NOT this H3K27ac arm — this was a NEW fetch, not "bytes already fingerprinted"** | ⚠⚠ **`K-55-B1` FIRED (0 of 10 class-I genes concordantly opened, prior 0.35, bar ≥ 3) AND THE ADEQUACY GATE FAILED ON CLAUSE (iv) — so per the rule written into the script BEFORE the run, NO CLAIM IS MADE about the class-I axis.** ⭐⭐ **The night's real result is a METHOD finding that retires the question from this resource: `sumData` equal to within 0.01% across all six tracks while H3K27ac `maxVal` falls 102 → 73 → 64, all three housekeeping promoters falling concordantly (max \|Δ\| 1.0457 vs a declared bar of 0.5), and the Arm-B verdict FLIPPING from 0-of-10-up to 9-of-10-up between the pre-registered and a housekeeping-centred estimator. CPM normalisation assumes the perturbation does not change total signal — and this perturbation removes the p300-recruiting fusion (PMID 38275898), so a real global H3K27ac fall is the PREDICTED outcome and is UNSEPARABLE from a technical offset. There is no spike-in.** ⭐ **Surviving, and robust to the choice: the positive control (4 of 5 published CIC-DUX4 targets lose H3K27ac — `ETV4` −1.6300/−1.0282, `ETV5` −0.9996/−1.0186, `DUSP4` −1.1326/−0.9234, `CCNE1` −1.5038/−1.2356; `CCNE1` and `ETV4` remain the two most-negative genes after centring), and `K-55-C1` DOES NOT FIRE — `CD274` is the most-opened promoter of 22 under BOTH estimators (+1.2808/+1.0764; rank 1 centred) and exceeds `HLA-B` under both, so `[FH-N18.1]` is now ASYMMETRICALLY SUPPORTED: its WARNING is better evidenced than its PREMISE.** ⚠ **Two defects in the lane's own pre-registration recorded rather than fixed away: clause (iv) is a REAL failure and the bar was NOT re-cut (third consecutive night this project has declined that); clause (v) was MIS-SPECIFIED BY THE LANE — it held an Input track to an H3K27ac background threshold — and was NOT re-run with a corrected number.** ⚠ **`HLA-A` is at the DETECTION FLOOR and its Δ must not be quoted as "`HLA-A` closes."** ⚠ **`CCNE1`'s fall credits NO night and is not independent of V1's night-20 transcript result** | **Four criteria, in the script's docstring before the single invocation.** `K-55-A0` five-clause adequacy gate **evaluated FIRST** (tracks · coordinates · **positive control ≥ 3 of 5 published CIC-DUX4 targets losing H3K27ac** · **negative control ≤ 1 of 3 housekeeping moved AND housekeeping max \|Δ\| ≤ `MOVE_BAR`** · gene-free window) — **FAILED on (iv) and (v)** · **`K-55-B1` PRIMARY, prior 0.35, designed to fire: dies if fewer than 3 of 10 class-I genes are concordantly up ≥ 0.5 in BOTH siRNAs — FIRED** · `K-55-B2` the sharper claim declared separately (≥ 2 of `TAP1`/`PSMB8`/`PSMB9`/`NLRC5` up AND 0 of `HLA-A/B/C` up), prior 0.30 — **DID NOT PASS, neither half opened** · `K-55-C1` the **hazard** criterion, prior 0.55 — **DID NOT FIRE, hazard SUPPORTED** · `K-55-D0` Arm D (transcript join vs `GSE248116` `CDS1` KDQ/KDS/CTRL) **EXPLORATORY, NO CRITERION, NOT RUN — declared so no later night can present it as novel.** All free choices (TSS ± 2 kb window; `log2((H3K27ac + 0.01)/(Input + 0.01))`; `MOVE_BAR` 0.5 with the housekeeping panel as its calibration anchor; detection floor 0.01 CPM; the four gene panels; **no p-values**) declared in the docstring before the run (ADR-0030) |

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a
testing or treatment recommendation. Nothing here is an access route for any person, and nothing here
applies to any individual's regimen (`SCOPE.md`, normative).*
