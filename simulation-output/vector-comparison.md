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
