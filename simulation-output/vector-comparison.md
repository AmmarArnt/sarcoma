# Cross-Vector Comparison — which attack vector actually gets to an immunotherapy for this subtype?

**Created 2026-12-27 · Era B · Tier 1 (clinician/researcher-facing) · Base: `main` at `03492c6` (night 16)**
**New document.** Checked first, as required: `grep -ril 'cross-vector\|vector comparison'` across
`simulation-output/`, `handoff/` and `docs/` returns 41 hits, **all incidental mentions inside protocol
versions, per-vector summaries and layer files — no existing equivalent document.** So this is created
new rather than forked from or merged into a rival. It **extends** `findings-ranking.md` and
`leads-register.md` along an axis neither has: those are ordered by **night** and by **per-lead
confidence**; this one is ordered by **contribution to a single stated goal.**

> ## Scope guard — read before anything else
>
> **This is research and hypothesis generation only.** It is **not** medical advice, **not** a treatment
> plan, **not** a testing recommendation, and **not** a diagnosis. The unit of analysis is a **disease
> phenotype, not a person** (`SCOPE.md`, ADR-0028). Nothing here is an instruction to start, stop,
> delay, substitute or sequence any therapy for anybody, and nothing here assesses any individual's
> concurrent regimen. Where this document discusses the chemotherapy backbone it does so **at disease
> level** — as a documented response pattern of this phenotype that any immunotherapy hypothesis must be
> compatible with — never as a comment on anyone's treatment.
>
> **Every ranking below is a ranking of research promise, not of clinical readiness.** The top-ranked
> vector contains **nothing that is approved for this disease**, and the document says so in each row.

---

## 0. The question, and why nobody has answered it

The goal, in the plainest statement of it the project has:

> *"If we can crack that sarcoma subtype and find immunotherapy then that would be the completed goal.
> To get there, we need to holistically address all possible attack vectors and find out which one is
> the most promising (or combination if not just one)."*

Three things follow, and the third is why this file exists.

1. **The research object** is the subtype in `SCOPE.md` §1 — a small round-cell sarcoma that is
   clinically and histologically CIC-like and Ewing-like with **no confirmed fusion**, sitting in the
   ~5% genomically-uncharacterized subgroup — with `CASE-BASELINE.md` as the index phenotype, **including
   its documented response to the regimen class** (VDC/IE, ifosfamide, surgery, radiotherapy) read as a
   property of the disease.
2. **The completed goal is an immunotherapy that works on *this* subtype.** Not a generic sarcoma
   result, not a mechanism paper. Every vector is judged here by what it contributes to *that*.
3. **Nobody has compared the five vectors against that goal.** `findings-ranking.md` is a master register
   ordered by night and scored on tier/confidence/feasibility. `leads-register.md` tracks per-lead
   confidence and the promotion ladder. Neither answers *"which vector is most promising, and is it one
   vector or a combination."* That is the only question this document answers.

**A new computation was run for it.** The comparison turned on one thing the catalog had written down
and never executed, so it was executed: **Sim 43** (`sims/43-surfaceome-branch-split/`) runs
`L-V4-SURFACEOME-SPLIT`, the design night 15 pre-registered and left `NOT RUN`. It is labelled as new
throughout and its limits are carried wherever it is cited.

### How each vector is judged — the four relation calls

Each vector is assigned **exactly one** primary relation to the goal. A vector may carry a **hazard and
a route at once**; where it does, both are stated rather than averaged into a middle verdict.

| Call | Meaning |
|---|---|
| **IS an immunotherapy** | The vector's own content is an immune-directed therapeutic route. |
| **ENABLES one** | Not itself an immunotherapy, but raises antigenicity, MHC-I, NK recognition or immune infiltration, or removes a barrier to an immune route. |
| **ADJACENT** | A real therapeutic axis that is neither an immunotherapy nor a route that opens one. Adjacent is **not** "worthless" — it is "not on this path." |
| **HAZARD TO ONE** | Would blunt a mechanism an immunotherapy, or the alkylator response, depends on. |

### Three rules this document obeys absolutely

- **UNEXAMINED ≠ UNSUPPORTED ≠ BLOCKED** (`findings-ranking.md` §"UNEXAMINED is not UNSUPPORTED",
  night 15; ADR-0026). A vector that has never had a pass is **not a weak vector** and is **never ranked
  as one.** The ranked list in §3 contains **only what has been examined**, and the unexamined vectors
  are printed immediately beneath it in their own state so that absence of evidence cannot be read as
  evidence of absence.
- **Confidences are quoted from `leads-register.md`, not re-derived.** Where a night history exists it is
  given as the register gives it (`0.90 → 0.92 → 0.95 → 0.96`). Where this document could not retrieve
  a full history, it says so rather than reconstructing one.
- **No fabricated citations.** Every PMID/NCT below is one already verified in a cited artifact or read
  live this session. Perishable regulatory and trial status is date-stamped and flagged perishable.

---

## 1. V1 — Rate Limiting

### What it actually proposes, in this subtype

V1 tries to **reduce how fast and how loudly the oncogenic transcriptional loop runs** — upstream
RAS/ERK amplitude, BRD4 / super-enhancer amplification, and downstream CDK4–CCND1 cell-cycle execution —
on the reasoning that a round-cell sarcoma driven by an aberrant transcription factor is a
transcription-addicted tumour. In practice its content splits sharply into a **clinical/experimental
track** (CDK4/6 inhibitors, BET inhibitors, CDK7/9) and a far larger **dietary/supplement track** of
18 ranked compounds, and after six runs the dietary track still has **no human study of any V1 compound
with any of the five VDC/IE backbone agents.**

### Relation to the goal

> **ADJACENT — and simultaneously HAZARD TO ONE.**

It is adjacent because nothing in V1 is immune-directed and nothing in it raises antigenicity, MHC-I or
NK recognition; slowing proliferation is not a route to immune clearance, and the catalog nowhere claims
it is. It is **also** a hazard, and this is the part that must not be averaged away: V1 holds **the
clearest documented blunting hazard to the alkylator response anywhere in the catalog**, and that hazard
sits in V1 rather than in V2, where a reader would expect it.

### Best-supported finding

**`L-V1-POLYPHENOL-EXPOSURE-DROP`** — *the first clean human demonstration that a polyphenol **reduces**
anticancer drug exposure, a direction no model in this repository anticipated.*

- **Tier: `Clinical-Trial`.** PMID **43009441**, *Clinical Pharmacology & Therapeutics* 2026. 15
  enrolled / 14 completed. 833 mg green tea extract vs 200 mg pazopanib.
- **Effect:** AUC₀₋t GMR **0.53 (90% CI 0.41–0.68)**; AUC₀₋∞ **0.57 (0.44–0.74)**; Cmax **0.44
  (0.30–0.64)**. Exposure roughly halved.
- **Confidence, quoted:** opened night **15** (2026-12-27) at **0.85** that the observation is real.
  One night. Not `CORROBORATED`.
- **Why it is V1's strongest:** it is the only `Clinical-Trial`-tier, human-PK, quantitative result in
  the vector, and it is the only finding in V1 that points in a direction the project's own interaction
  map had **no slot for** — the register notes this explicitly, and `L-V2-INTERACTION-AXIS-GAP` (night
  16, **0.85** that the exposure-lowering class is real) generalises it into a structural gap in the
  `sarcoma-chemo-interactions` checklist, which screens only the exposure-**raising** direction.
- **The honest discount:** **pazopanib is sarcoma-indicated but is not a VDC/IE agent.** It is an oral
  TKI with OATP-dependent intestinal uptake; the five backbone agents are not. So this is a demonstrated
  *mechanism class* (intestinal uptake-transporter inhibition lowering exposure) with a **P3/P4**
  transfer distance to the backbone, not a measured backbone interaction. The register carries the
  transfer concern at **0.20** that it transfers.

### Strongest objection, from the catalog's own record

**V1's flagship mechanistic rationale was withdrawn, and then its replacement was found to point the
wrong way.**

1. *"CDK4 is driver-robust"* is **WITHDRAWN** (`protocol-v5` §3, correction 3; night 16). It is not
   driver-robust — it is **UNMEASURED on the CIC branch.** None of the three CIC-DUX4 lines is in the
   DepMap CRISPR matrix **at all** (`L-D1-CRISPR-N0`, **0.99**, confirmed in a second resource: Cell
   Model Passport `SIDM01173` → `"crispr_ko_available": false`). **Every CRISPR number in the V1
   cell-cycle rationale is an Ewing-proxy P1 number.**
2. Worse than ignorance: **`L-V1-CDK-BRANCH-RESISTANCE`** (night **15**, **0.45** that the direction is
   right — explicitly *"NOT a confidence that it is established"*) finds the CIC-branch cyclin/CDK
   signature may predict CDK4/6i **resistance**. Sim 41 consolidated the strong half — **`CCNE1` and
   `CCND2` show complete separation, all 3 CIC lines above the Ewing maximum, with 0 of 24 Ewing lines
   reaching even the lowest CIC `CCNE1` value** — and `CDK4` itself (−0.6083) and `CCND1` (−1.3605) are
   3/3 below the Ewing median. Read against PMID **38438376** (*npj Breast Cancer* 2024, itself a DepMap
   reanalysis), which names increased `CCND1`+`RB1` and reduced `CCNE1`+`CDKN2A` as palbociclib
   **sensitivity** biomarkers: **three of four point to resistance here.**
3. And the correction discipline cut both ways — Sim 41 also **killed two legs of that same row**:
   `CDK6`-at-the-floor is **not** a branch difference (the **Ewing** median is 0.2985, itself below the
   expressed bar — it describes round-cell sarcoma generally), and `RB1`-lower is carried as an extreme
   by **one of three lines**. **`CCND2` is UNANCHORED** — PMID 38438376 names `CCND1`, not `CCND2`.
4. **The row's own pre-stated drug-sensitivity falsifier is STILL NOT EXECUTED.** Sim 41's adequacy gate
   `K-41-E0` **failed at `n_both` = 6 against a declared minimum of 8, and the bar was not lowered.**

### Coverage — stated honestly and separately

| | |
|---|---|
| **Nights V1 has been a lane** | **5 of 16** — nights **1, 8, 15, 16** as a V1-topic lane, plus night **11** partially (pseudocount clarification arose on a V1-adjacent comparison). Run 6's partial V1 specialist refresh (commit `9ccd439`) **stopped on a usage limit**. |
| **EXAMINED and supported** | the exposure-lowering interaction class; the cyclin/CDK branch expression contrast (two of four legs). |
| **EXAMINED and UNSUPPORTED** | `CDK6`-at-the-floor as a branch claim (**killed**, Sim 41); `RB1`-lower as a branch claim (**weakened to one line**); *"CDK4 is driver-robust"* (**withdrawn**). |
| **BLOCKED, not zero** (ADR-0026) | every CRISPR-dependency question on this branch. Searched and negative: DepMap 24Q4, Cell Model Passport/Sanger, GEO custom screens, bioRxiv. **Not searched:** BioGRID ORCS (401/403/JS-only). Also: `cancerrxgene.org/api` HTTP 410, PharmacoDB under maintenance, PRISM/CTRP absent from all 73 files of figshare 27993248. **A fourth CIC-DUX4 line exists outside both resources — `IB120` — with shRNA data.** |
| **UNEXAMINED** | **the entire BET-inhibitor and CDK7/CDK9 track on this branch.** `CDK2`/`CDK9` (PMID 42972022) are **branch-PRESENT but NOT branch-ENRICHED** (`CDK2` 3/3 below the Ewing median) — present is not a dependency at `n = 0`. **Also unexamined: 17 of the 18 dietary compounds have never been tested against anything on this branch.** |

### The alkylator question

> **BLUNT — and V1 is the only vector where this is documented rather than inferred.**

`CASE-BASELINE.md` records **>95% necrosis at first-line resection** to VDC/IE and **complete radiographic
resolution of relapsed lung nodules after four cycles of ifosfamide** — the phenotype is, at disease
level, markedly alkylator-responsive, and CIC-DUX4 is **repair-proficient** (PMID **40542203**, n = 39 —
*pathway-expression, not a functional DDR assay*). `L-V1-POLYPHENOL-EXPOSURE-DROP` demonstrates in humans
that a V1-class compound can **halve** the systemic exposure of a sarcoma-indicated oral drug. The
mechanism (intestinal uptake-transporter inhibition) does not obviously transfer to the five IV backbone
agents, and the register prices that transfer at **0.20** — but the direction is established and the
project's screening checklist had **no axis for it at all** until night 16.

**At disease level the inference is: the best-documented hazard to the one thing that demonstrably works
against this phenotype sits inside V1, not inside V2.** That is a reason to rank V1 below the vectors
that carry no such hazard, independent of whether V1 is on the immunotherapy path at all — which it is
not.

---

## 2. V2 — Compiler Protection

### What it actually proposes, in this subtype

V2 tries to **lower double-strand-break rates and improve repair fidelity in mesenchymal progenitors**,
so that fewer new rearrangements arise — it is a *genome-integrity* vector, aimed at the conditions under
which a driver lesion is created rather than at a tumour that already has one. Its own summary opens by
saying so: it is **the most generic vector, and its expected effect on an existing tumour is small.**

### Relation to the goal

> **ADJACENT — and it is mostly a harm register rather than a therapeutic axis.**
> It carries **two opposite-signed HAZARDS TO ONE**, pointing in *different directions*.

V2 is adjacent for a sharper reason than V1: V1 is at least trying to act on the tumour that exists,
whereas V2's mechanism of action is **prevention of a lesion that has already occurred.** Its honest
position section (§0 of `v2-summary-v6.md`) says this itself. What V2 contributes to the goal is almost
entirely **negative knowledge** — which compounds would make an immune or alkylator route worse — and
that is genuinely valuable, but it is not a route.

### Best-supported finding

There is a real choice here, and the two candidates measure different things.

**(a) The most decision-relevant: `L-V2-GPX4-ANTIOXIDANT-INVERSION`** — *in a GPX4-dependent persister
reservoir, a **lipophilic** antioxidant is functionally a ferroptosis **inhibitor** and supports the
reservoir. The hydrophilic/lipophilic axis, not the "antioxidant" label, predicts the sign.*

- **Tier: `Mechanistic`.** PMIDs **40500442** (*Nature* 2025), **29290465**, **31634900**.
- **Confidence, quoted:** night **16** (2026-12-27) — **0.60** that the mechanism is as described;
  **0.15** that achievable exposures reach it. One night. The **two-number form matters**: a 0.60
  mechanism with a 0.15 exposure term is not a 0.60 finding.
- **Why it matters to the goal:** it is the only V2 entry that engages `CASE-BASELINE.md` §4's strategic
  point — *chemotherapy solved the bulk twice; the unsolved problem is the GPX4-dependent persister
  reservoir* — and it says a whole class of V2's own recommended compounds would **protect** it.

**(b) The highest-confidence, but it is a fact about a resource, not about the disease:**
**`L-V2-GDSC2-FERROPTOSIS-BLOCK`** (Sim 42, night 16) — GDSC2 release 8.5 contains **no ferroptosis agent
at all, 0 of 7 sought from 286 drugs enumerated.** Confidence **1.00** that the resource does not contain
them ("*an enumeration of a checksummed file, not an inference*") and — stated in the same row —
**0.00** in any claim that no public ferroptosis screen exists anywhere. It **carries no evidence tier**,
because it is a finding about a resource. It is quoted here because it is why (a) cannot currently be
tested.

**Paired with (a), pointing the other way: `L-V2-OMEGA3-RESERVOIR`** — omega-3 membrane enrichment may
**sensitise** the reservoir rather than protect it; night **16**, **0.35**, and the register notes *"all
three legs sit in **one** cell-line paper and all three run in the predicted direction"* (PMID
**17431126**). It is **the only V2 entry whose intended benefit and reservoir effect point the same
way.** Two hazards of opposite sign is the correct summary of V2's contribution, and averaging them
would destroy the only useful thing it says.

### Strongest objection, from the catalog's own record

**V2's own first examination found that its Era-A evidence tier is defective in a mode the project's
audit was blind to, and that all six of its Era-A files were person-directed.**

- **`L-V2-CITATION-DEFECT-MODE`**, night **16**, **0.92** (*raised from the lane's 0.90 because the
  orchestrator re-fetched part of it live*): the Era-A V2 tier is defective at a rate comparable to V1's
  and V4's **but in a different mode** — *missing identifiers and claim-level drift* rather than wrong
  identifiers — **so the grep-based audit that found the first two tiers is structurally blind to V2's
  dominant failure class.**
- **`L-V2-PERSON-DIRECTED-WARNED`**, night **16**, **1.00** (*a bookkeeping fact about files on disk*):
  **all six Era-A V2 files are person-directed across all four `SCOPE.md` boundaries, and none of them
  was among night 15's eight warned files** — the person-directed residue is wider than night 15
  established. Banners were applied the same night to all six.
- And the structural objection: V2 must address the **ATBC/CARET β-carotene, SELECT vitamin E, and
  NAC-metastasis harm signals** head-on, and selenium's narrow window. These are load-bearing
  (`SCOPE.md`): the published record on this vector's compound class contains **demonstrated harm in
  large RCTs**, which is a stronger evidence tier than anything V2 offers in the benefit direction.

### Coverage — stated honestly and separately

| | |
|---|---|
| **Nights V2 has been a lane** | **EXACTLY ONE — night 16** (2026-12-27), its first examination in sixteen nights. |
| **What that one pass produced** | 9 proposed register rows, 3 of them pure provenance/bookkeeping (`1.00`, `1.00`, `0.95`), 1 generalisation of a V1 finding (`0.85`), and 4 genuine forward hypotheses (`0.60`/`0.15`, `0.55`, `0.40`, `0.35`). **Not one is above `Mechanistic` tier in the benefit direction.** |
| **UNEXAMINED** | the vector's **own summary §19 publishes the list**: the micronutrient-cofactor entries beyond the SLFN11 asymmetry, the anti-inflammatory track's interaction with anti-tumour immunity, and the whole repair-fidelity premise as applied to an *existing* tumour. **`L-V2-BRAKE-NOT-SHORTAGE`** (night 16, **0.40**) is *"a mechanistic reading only, **tested nowhere**"* — and the lane flagged that itself. |
| **BLOCKED, not zero** | the ferroptosis-sensitivity readout both reservoir hypotheses need. **Searched and negative:** GDSC2 8.5 (0/7 agents, enumerated). **Blocked:** `cancerrxgene.org/api` (HTTP 410), PharmacoDB (maintenance page), DepMap PRISM/CTRP (absent from all 73 files of figshare 27993248). **NOT searched:** LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID ORCS, GEO custom screens, bioRxiv. **No claim is made that no public ferroptosis screen exists.** |

**One pass is not a weak vector — it is a thinly-examined one.** V2 is ranked in §3 because it *has* had
a pass; the rank reflects what that pass found, which was mostly that V2 is adjacent and that its Era-A
content needed correcting.

### The alkylator question

> **BOTH — and that is the finding.** Different V2 compounds blunt and protect, and the axis that
> predicts the sign is **not** the one V2's Era-A content used.

- **Blunting risk (ROS-dependent chemotherapy):** doxorubicin's cytotoxicity is partly ROS-dependent, and
  antioxidant interference with it is the classical V2 concern, which `v2-lead` is required to address
  head-on. **This is the generic, well-known half.**
- **The non-obvious half, and the one that matters here:** the phenotype's alkylator response is to
  **VDC/IE and ifosfamide**, and `CASE-BASELINE.md` §4 says that response **clears the bulk, not the
  reservoir.** So the V2 question is not "does an antioxidant blunt doxorubicin" but **"does it protect
  the compartment the alkylators leave behind"** — and `L-V2-GPX4-ANTIOXIDANT-INVERSION` says a
  lipophilic one does, by acting as a ferroptosis inhibitor on a GPX4-dependent reservoir. That is a
  hazard to **durability**, not to the acute response, and it is invisible to a classical
  antioxidant-vs-chemo screen.
- **`L-V2-SLFN11-EVSI-ASYMMETRY`** (night 16, **0.55**) adds the wrinkle that matters for reading this:
  SLFN11 IHC has ≈ 0 EVSI for *therapy selection* (ADR-0021 — the clinical course already bought that
  information) but **not zero for V2**, because **several V2 entries change sign on it.** Note the index
  phenotype's SLFN11 status is **predicted at 0.937 (90% CI 0.820–0.984) and has never been measured.**

---

## 3. V3 — Hot Patching

### What it actually proposes, in this subtype

V3 tries to **restore suppressor and differentiation control inside tumour cells** — p300/CBP inhibitors,
EZH2 inhibitors, BET inhibitors, CDK4/6 inhibitors, differentiation agents, PROTACs and ASOs — on the
reasoning that a fusion-driven or fusion-phenocopying round-cell sarcoma is an *epigenetic* disease whose
suppressed programmes can be re-opened pharmacologically. Within this project it also **owns the V3 → V4
bridge**: the claim that epigenetically re-priming MHC-I makes the tumour visible to T cells, which is
the single idea that would connect the most mechanistically developed vector to the goal.

### Relation to the goal

> **ENABLES one — *claimed*, and as of night 15 that claim is a HYPOTHESIS UNDER TEST, not a bridge.**
> **And simultaneously HAZARD TO ONE**, via `CONFLICT-1`.

This is the most consequential relation call in the document, and it must be stated in both halves
because `protocol-v5` §1's revision notice downgrades it explicitly: **the MHC-I bridge is downgraded
from a bridge to a hypothesis under test.** V3 is the vector whose *purpose* in the architecture was to
enable V4. That purpose is now provisional.

### Best-supported finding

**`L-V34-HLAB`** — *H3K27me3 preferentially marks **HLA-B*** — is V3's strongest, and it is one of only
**two `OWNER-READY` rows in the entire project.**

- **Tier: `Preclinical-Cell`.** Chromatin, three independent nights, three providers.
- **Confidence, quoted:** **0.60 → 0.85 → 0.90** (nights **4, 5, 6**; *"unchanged"* since).
  **`OWNER-READY` (≥3 independent nights).**
- **The three nights, and why they are independent:** ENCODE A673 replicated peaks (HLA-B promoter
  H3K27me3 **0.588**) → **GSE291134 CUT&RUN**, orthogonal assay, independent lab, independent peak caller
  → **GSE176400, eighteen Ewing lines read by remote bigWig range request** (ADR-0027), **16/18 gene
  body, 17/18 promoter, paired Wilcoxon p = 3.81 × 10⁻⁵**. Independence is on **data + method +
  provider**, which is what the ladder requires.
- **Its functional half:** **`L-V34-HLAB-fn`** — the mark is **releasable**; night **5**, **0.80**.
  GSE285015, two Ewing lines the project had never used; tazemetostat gives *HLA-B* **+1.15 log2**
  (RDES, p = 4.1 × 10⁻⁴).

> ⚠ **Three mandatory cautions, and they are why this `OWNER-READY` row is not a result to act on.**
> 1. **It is a chromatin observation in the WRONG DRIVER BRANCH.** All of it is **Ewing** — P1. The index
>    phenotype has **no P0 anchor** and D1 (cryptic CIC-DUX4) holds only ~0.311.
> 2. **Chromatin is not surface peptide–MHC.** "Silenced" is the wrong word: the correct reading is
>    **bivalent and poised**, and *TAP1*/*PSMB8*/*PSMB9* **do** carry the mark too — so
>    **`L-V34-HLAB-spec`, the claim that the effect is *HLA-B*-specific rather than module-wide, was
>    KILLED and re-killed** (nights 5, 6, 8). The finding survives; its *selectivity* did not.
> 3. **The functional half is one night old**, against three for the chromatin half.

### Strongest objection, from the catalog's own record

**`CONFLICT-1` (`protocol-v5` §4): the V3 → V4 bridge may be ANTAGONISTIC to V4's top-ranked route, and
the published round-cell data point that way.**

- **PMID 21191066:** raising class I made Ewing cells **resistant**; lowering it **did not raise**
  killing; 3-D spheroids with **higher** class I were **highly resistant**.
- **PMID 18657862:** inducing class I, or antibody-blocking it, **did not significantly change lysis** —
  what correlated with lysis was **NKG2D and DNAM-1 ligand density**.
- **Therefore:** the thing V3 offers V4 (more class I) is the thing that **switches off** V4's
  bridge-independent NK route, because class I is the NK **inhibitory** ligand. `protocol-v5` §5 is
  titled for exactly this: *what a v4 reader gets wrong about the immune strategy.*
- And the demotion followed: **CLIN-9, epigenetic priming → checkpoint, was demoted from the top of V4's
  ranked list to ninth, and is carried as possibly CATEGORICALLY MIS-SPECIFIED, confidence 0.25.**

**A second, independent objection — `CONFLICT-2`:** p300/CBP inhibition × retinoid differentiation is
**expected antagonism**, because RAR/RXR requires p300/CBP as an **obligate coactivator**. Night 15 tried
to retire this concern by showing the target apparatus is absent on the D1 branch and **FAILED** —
**`K-40-B2` fired, 4 of 5 core receptors are expressed.** `L-D1-RETINOID-ANTAGONISM`, night **15**,
**0.70** *that the concern cannot be dismissed on absence-of-target grounds.* So V3's two most-developed
sub-tracks are antagonistic **to each other**, on live targets.

### Coverage — stated honestly and separately

| | |
|---|---|
| **Nights V3 has been a lane** | **the most-examined vector — at least nights 4, 5, 6, 8, 9, 14, 15**, plus Sims 7, 14 and the `v3-summary-v6` refresh in run 6. |
| **EXAMINED and supported** | the H3K27me3–*HLA-B* chromatin observation (3 nights, `OWNER-READY`); its releasability (1 night); *NLRC5* as the shared suppressed node (**`L-V34-NLRC5`, 0.75 → 0.78 → 0.80**). |
| **EXAMINED and UNSUPPORTED — i.e. actually killed** | **`L-V34-HLAB-spec`** (module-wide, not *HLA-B*-specific) — killed n5, re-killed n6, n8. **`L-V3-SLFN11`** Ewing branch — killed n4. **`L-V3-PRC2dep`** — killed n4. **`L-D1-RETINOID-ANTAGONISM`'s retirement attempt** — failed n15, `K-40-B2` fired. These kills are the vector's most valuable entries. |
| **UNEXAMINED** | **whether raising MHC-I on *this* branch changes anything a T cell or NK cell does.** `L-D1-MHCI-chromatin` (**0.35 → 0.55**, nights 6 and 9) says class-I suppression on the CIC-DUX4 branch is **transactivator-level, not chromatin-level** — which, if right, means **the EZH2 lever V3 holds is pointed at the wrong layer on the branch that matters.** That is examined as expression and **unexamined as function.** |
| **BLOCKED, not zero** | surface peptide–MHC-I has **never been measured in this tumour class**; `L-V4-IMMUNOPEPTIDOME` is recorded **`NOT RUN` and not runnable in silico at all.** |

### The alkylator question

> **LEAVE UNTOUCHED, with one genuinely interesting exception that points at PROTECTION of the response
> rather than blunting.**

Nothing in V3's epigenetic track is a documented pharmacokinetic or pharmacodynamic hazard to VDC/IE. The
exception runs through SLFN11: **PRC2/EZH2 → SLFN11** makes one node serve V3 **and** V4, and SLFN11 is a
determinant of DNA-damage sensitivity. The index phenotype is **predicted SLFN11-positive at 0.937 (90%
CI 0.820–0.984) — predicted, never measured** — and is **DDR sensing-competent / repair-limited**
(`CASE-BASELINE.md` §4). Since PRC2 **silences** SLFN11, EZH2 inhibition would be expected to **raise**
it, i.e. to point *with* the alkylator response, not against it.

**Two reasons not to bank that.** (1) It is mechanistically inferred, not measured on this branch —
`[no direct citation for SLFN11 modulation in CIC-DUX4; mechanism inferred from the PRC2→SLFN11
literature and the §4 cell-state posterior]`. (2) **ADR-0021 is explicit that SLFN11 IHC and BH3
profiling have ≈ 0 EVSI** for therapy selection here, *because the clinical course already bought that
information* — so this is a reason the prediction is plausible, and simultaneously a reason that
measuring it would change nothing.

⚠ **Perishable, and it is the feasibility ceiling on V3's EZH2 arm: tazemetostat's FDA approval of NDA
211723 — all three indications — was WITHDRAWN effective 2026-06-22** (Federal Register doc 2026-12367,
91 FR 37120: *"Approval is withdrawn as of June 22, 2026"*), and **no EU marketing authorisation ever
existed → F5-EU.** Not worldwide — HUTCHMED (2026-03-09, China/HK/Macau) and Eisai (2026-03-19, Japan)
acted separately. ⚠ **An openFDA-only check misses this entirely** (on 2026-12-26 `drug/label.json`
still served an effective 2026-04-29 label with both indications). **Re-verify live before reuse.**
