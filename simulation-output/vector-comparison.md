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

## ⚠ CURRENCY NOTE — night 18 (2026-12-29). Read this before any section below

This document was written on 2026-12-27 against `main` at `03492c6`. **Two nights of results have landed
since, and both of them went AGAINST this document's V4 sections.** The affected passages are **annotated
in place** rather than rewritten — §4's ligand and `CD276` paragraphs, §4's coverage table, §7.4's antigen
choice, and §9 item 7 — and the original wording is preserved in each so a reader who quoted it can find
it.

**What changed, in one block:**

| This document says | What now holds |
|---|---|
| the activating-ligand panel is **4 of 7 higher** on the CIC branch (Sim 43, lines) | **PRESENCE replicated in 14 primary tumours from 14 patients and is now a 2-night finding (0.85). ENRICHMENT did not: 1 of 6, `ULBP3` +1.96 → −0.0179, and `PVR` REVERSED with complete separation downward.** ⚠ **Four things changed at once — write "not replicated against a DIFFERENT comparator", never "refuted in tissue"** |
| **`CD276`** is branch-enriched with complete separation and is *"the only new druggable surface target this lane has produced"* | **DEMOTED to direction only** — Δ +0.3165, p = 0.11, **not above the comparator maximum**, which is the form the claim took |
| §7.4: the V4-internal pairing *"should be rebuilt on"* `CD276` | ⚠⚠ **V4 HAS NO VALIDATED REPLACEMENT ANTIGEN.** The substitute search ran on night 18 and **failed**: `VTCN1`/B7-H4 is below the expressed bar in **24/24 Ewing and 3/3 CIC lines** (round-cell sarcoma generally, not a branch property); `ICOSLG` clears the comparator maximum by **0.0066 log₂ — a tie — with an unresolved sign**; `NCR3LG1`/B7-H6 reads **lower** on the CIC branch, cutting **against** missing-self |
| V4 ranks first on the strength of a new surface target | **V4 still ranks first — for a CHANGED REASON.** Not because it has a target (**tonight it has none**), but because it is the only vector whose central premise was **tested in 14 primary tumours from 14 patients and survived**, and the only one that can now **explain its own clinical failures mechanistically**: `CD274`/PD-L1 is at array background on this branch with complete separation downward, and because `CD274` is an **ISG**, low PD-L1 + low class I + low `PSMB9` + low `TAP1` is **one IFN-axis deficit, not four facts** |
| the `NLRC5` → `HLA-B` relationship reads as a causal chain under tissue co-suppression | **DEMOTED to a correlation inside a tumour-type contrast.** `HLA-B` in `IB120` is 10.3010 and the CIC-DUX4 tumour median is 10.3265 — **the line is already at the branch level and driver removal leaves it there**, while `TAP1`, `NLRC5`, `IRF1`, `CD274` and `ULBP2` all move. **A hard ceiling is EXCLUDED by measurement** (the `HLA-B` probeset reaches 13.6676 in the same series; night 17's 14.6250 was the whole-array maximum over all probesets, the wrong quantity) — **COMPRESSION is not excluded** |

⚠ **And the one that cuts across the whole document: a transactivator lever on this branch moves the
activating/inhibitory ratio the RIGHT way for NK (`ULBP2` +1.1518) and the WRONG way for T cells
(`HLA-B` +0.0379, `HLA-E` +0.2648). The V3 → V4 bridge fails for the route it was built for and
incidentally favours the route the architecture did not intend it for** — which is **consistent with
`CONFLICT-1`, not independent of it.**

**And V1's sections changed too, in the same night and in both directions:**

| This document says | What now holds |
|---|---|
| §1's alkylator hazard is **pharmacokinetic** — a compound lowering backbone **exposure**, priced at 0.20 transfer | ⚠⚠ **There is now a PHARMACODYNAMIC hazard on the alkylator limb itself: PMID 12097302, dietary curcumin INHIBITED cyclophosphamide-induced tumour regression IN VIVO.** Not a reduced dose reaching the tumour — **the damage response blunted at the target.** And the PK half moved **both ways**: the class widened to **seven human PK studies**, while transfer to **this** backbone narrowed to **~0.10 or below**, because an input-side mechanism cannot lower an injected drug's exposure. **See §1's amendment; the ranking is unchanged** |
| `CCND2`/`CCNE1` above the Ewing maximum is V1's cell-cycle rationale | **The ELEVATION replicated in 14 primary tumours from 14 patients with complete separation — and the same night DEMOTED what it means: `CCND2` falls in 4 of 4 contrasts on a second, independent knockdown provider, so it is a DOWNSTREAM, FUSION-DRIVEN READ-OUT, not an independent throttle.** A marker, not a route, and **driver-contingent** |
| **nothing** about `UBE3A` | **Tested the morning it published and absent from every resource this lane can reach** — not branch-enriched, **lower** in primary models, unmoved by knockdown in both providers, **0 of 27** in Ewing CRISPR where `BRD4` is −0.9514 in 27/27. ⚠ **This does NOT refute PMID 43246215**, whose mechanism is protein–protein and invisible to a transcript matrix; `n_both` on the CIC branch is **0** |

⚠ **One row was HELD BACK deliberately and the reasoning is in the register: `L-V1-CDK-BRANCHDIFF` reached
three nights and is NOT promoted to `OWNER-READY`**, because the third night's **comparator and assay
changed together** — the same four-way confound night 17 used to refuse a *negative* replication, and
applying it to one sign and not the other is the asymmetry ADR-0029 exists to prevent.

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

> ### ⚠⚠ AMENDMENT, night 18 (2026-12-29): this section UNDERSTATES the hazard, and the understatement is in one word
>
> Everything above describes a **PHARMACOKINETIC** hazard — a compound lowering a backbone agent's
> **exposure**. **There is now a PHARMACODYNAMIC one on the alkylator limb itself, and it is direct and
> in vivo: PMID 12097302 — dietary curcumin INHIBITED cyclophosphamide-induced tumour regression in an
> animal**, and blocked mechlorethamine and doxorubicin apoptosis in vitro. **That is not a reduced dose
> reaching the tumour; it is the damage response itself being blunted at the target**, on the limb that
> produced over 95% necrosis and a complete radiographic response in this phenotype. Logged as
> `L-V1-CURCUMIN-ALKYLATOR-BLUNT`, **0.70** that the observation is real (`[VERIFY]`, abstract level) and
> **0.25** that it transfers at achievable exposure — the ~1 µM effect concentration is **~26–150× above
> best-formulation free curcumin** and **≥ ~500× above typical** (PMID 40487425). ⚠ **NOT REPLICATED in
> either direction since 2002, established this session rather than assumed; not in Ewing or CIC-DUX4;
> and the deciding variable — the tumour's NRF2/ALDH state — is UNMEASURED.**
>
> ⚠ **And the PK half moved in BOTH directions the same night.** The exposure-lowering class **widened to
> seven human PK studies** (a review reporting 72% of analyses with decreased exposure), so the direction
> is firmer than the 0.90 above; **but the transfer to THIS backbone is bounded FURTHER, from 0.20 to
> ~0.10 or below**, by the same mechanism that makes it real — half-life is unchanged in nearly every
> study, so the effect is **reduced input**, and **an input-side mechanism cannot lower the exposure of an
> injected drug.** Both transporter routes that do exist for IV agents run the **other** way: inhibiting
> hepatic OATP uptake of doxorubicin points to **higher** plasma exposure, and inhibiting hOCT2 renal
> uptake of ifosfamide (PMID 21077648) points to **lower toxicity**. **The gap between 0.90 and ~0.10 is
> the finding, and both halves must be quoted together.**
>
> **Net effect on the ranking: none — V1 stays third.** The conclusion this section draws is unchanged
> and if anything better supported; what changes is that **the hazard is now of two kinds and the
> pharmacodynamic one is the harder of the two to bound.**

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

---

## 4. V4 — Immune Watchdog

### What it actually proposes, in this subtype

V4 tries to **restore immune visibility and clearance** of tumour cells — checkpoint blockade, NK and
γδ-T effector engagement, antibody-dependent cellular cytotoxicity against surface antigens, IL-15-axis
effector support, vaccines, oncolytic virus, and the microbiome–immune axis. It is the only vector whose
content *is* the goal rather than a route toward it, and after night 15's bridge downgrade its internal
ranking **inverted**: the routes that need neither a resolved driver nor restored class I now rank
highest by default, and the epigenetic-priming route that used to lead was demoted to ninth.

### Relation to the goal

> **IS an immunotherapy.** This is the only vector for which the call is definitional rather than argued.

That is not by itself a reason to rank it first — a vector can be on the right path and have nothing on
it. The argument for its rank is in §6 and rests on what was checked this session, not on the definition.

### Best-supported finding

Here the honest answer requires separating two things the catalog keeps separate, and a third that is new
as of today.

**(a) The best-supported finding *in* V4 is `L-V34-HLAB`'s counterpart — and it is a NEGATIVE result.**
**`L-W1-K3`** — *an AND-gate (missing-self **AND** stress ligand) is **NECESSARY** — silence alone is not
safe.* It is one of the project's two `OWNER-READY` rows.

- **Tier: `Established`** (normal-tissue reference data, not an inference).
- **Confidence, quoted: `0.90 → 0.92 → 0.95 → 0.96`** — nights **3, 4, 5, 6** — *"unchanged tonight."*
  **Four nights, three providers.**
- **The four nights:** NIH-GTEx v8, 54 normal tissue sites (silence alone flags **14/54**) → **HPA
  single-cell consensus, 155 normal cell types** → **HPA IHC protein, 50 tissue × cell-type pairs** →
  **CZI CELLxGENE Census, release pinned `2025-11-08`, 36.8M cells, 616 cell types** (ADR-0027 remote
  range access). Across all four, **silence alone flags 21–44% of normal human cell types** — **25.0% in
  Census, within 0.0 points of night 4's independent 25%.** **Neural types are 3.72× over-represented;
  53 of 57 neural types are flagged.**
- ⚠ **Its three mandatory cautions, which must be read before it is quoted:** (1) **It is a NEGATIVE
  RESULT AND A DESIGN CONSTRAINT — there is nothing in it to act on.** (2) **K1 gates the entire frame**
  (see Coverage). (3) The gate is **necessary but NOT sufficient**: `L-W1-K3-suff` was **killed twice**
  (`0.25 → 0.10`, nights 4 and 5), and the **NOT-gate repair fails** — HLA-E rescues **0 of 21** attacked
  neural types; CD47's half partially re-opened at **0.35, on transcript only**.

**(b) The highest-ranked *route* is CLIN-1, and until today its premise had never been checked on this
branch.** CLIN-1 — missing-self / activating-ligand NK engagement — is `Mechanistic` on
`Preclinical-Cell` premises, P1, **fusion-agnostic**, and critically it is **antagonistic to a successful
bridge rather than dependent on one.** Its premise is PMIDs **18657862** and **21191066**: NK killing of
round-cell lines tracks **NKG2D + DNAM-1 ligand density** and is merely *threshold-gated* by class I.

**(c) NEW THIS SESSION — Sim 43 checked (b)'s premise on the CIC-DUX4 branch, and it passed.**

> **`sims/43-surfaceome-branch-split/` — executes `L-V4-SURFACEOME-SPLIT`, the design night 15
> pre-registered and left `NOT RUN`. Labelled NEW. One night.**
>
> **`K-43-C1`, the pre-registered ligand gate, DID NOT FIRE — and did not come close.** Across the
> 24 Ewing and 3 CIC-DUX4 lines **in the DepMap 24Q4 expression matrix** (ADR-0031; estimator
> `median`/`median`, arithmetic difference of medians on native log2(TPM+1), **no pseudocount**):
> **0 of 7 activating-ligand genes are branch-absent**, the panel statistic is **3.1811** against an
> expressed bar of 1.0, and **4 of 7 are HIGHER on the CIC branch** — `ULBP2` **+1.04**, `ULBP3`
> **+1.96**, `MICB` **+1.31**, `NECTIN2` **+1.45**. Per ADR-0029, the three CIC values individually:
> `ULBP3` **3.1094 / 2.6485 / 3.2750** against an Ewing **maximum of 2.1473** — complete separation
> *upward*. It **survives dropping the contested line** (7/7 expressed in the two agreed-label lines).
>
> **This is the first branch split in sixteen nights to come back in FAVOUR of a lane-claimed premise.**
> On seven consecutive prior genes it went the other way (*KMO*, *QPRT*, *ENPP3*, *ENPP1*, *ENTPD1*,
> *SLFN11*, *ALPL* — 7/7 placing all 3 CIC lines below the Ewing median, against 0/5 housekeeping
> controls). So the prior was poor and the result is against it.
>
> **A second, independent new finding: `CD276` / B7-H3 is branch-ENRICHED with complete separation** —
> all three CIC lines **7.8779 / 6.2730 / 7.3598** above the Ewing **maximum 5.6628**, Δ **+2.58**. It is
> **MHC-independent**, **fusion-agnostic**, ADC- and CAR-addressable, and survives dropping the contested
> line. **It is the only new druggable surface target this lane has produced.**
>
> ⚠⚠ **WITHDRAWN IN PLACE (night 18, 2026-12-29; the wording above is preserved so a reader who quoted
> it can find it). The complete-separation form of this claim DOES NOT REPLICATE in primary tissue.**
> Sim 44 (night 17; **14 CIC-DUX4 primary tumour biopsies, 14 patients**, GSE60740 / GPL17811) gives
> `CD276` **Δ +0.3165, p = 0.11, NOT above the comparator maximum** — and *above the comparator maximum*
> is the form this claim took. **Direction only.** Night 17's handoff required this paragraph to be
> re-read with that attached; the annotation was not made that night and is made now.
> ⚠ **Two further qualifications, both mandatory wherever this is cited.** (1) **The comparator, the
> platform and the material changed at the same time** (3 CIC lines vs 24 **Ewing** lines → 14 CIC
> tumours vs 7 **EWSR1-NFATc2** tumours, array) — **four simultaneous changes**, so this reads
> *"not replicated against a DIFFERENT comparator"*, **never** *"refuted in tissue."* (2) ADR-0033:
> *"survives dropping the contested line"* above is really **"survives reducing to a single patient"**,
> because the branch is **3 lines but 2 patients** and the third line is the contested `TE441T` — and
> Sim 45 (night 18) confirms that the shared-patient pair sits **inside the expression matrix** the
> claim was computed against, not merely inside the label table.
>
> **And three Ewing-derived routes are removed from this branch**, all specificity-clean: **`STEAP1`
> Δ −7.38** (Ewing median 7.4933, **0/24** Ewing lines below the bar; CIC **0.4330 / 0.1110 / 0.0841**) —
> the largest clean branch difference the lane has produced, which **ends the STEAP1-CAR route on this
> branch**; **`IL1RAP` Δ −5.17**, which is the **EWSR1::FLI1-induced control returning exactly the answer
> the biology predicts** and is therefore evidence the method reads real signal; **`ENPP1` Δ −2.93**,
> independently reproducing night 9.
>
> ⚠ **Night-18 annotation on two of those three.** **`STEAP1`: the route STAYS CLOSED but the KIND of
> claim closing it changes** — in primary tissue Δ −7.38 → **−0.3102 (p = 0.149)**, near-background in
> **BOTH** entities (+0.29 / +0.60 above the array floor), so the branch *difference* vanishes while the
> near-*absence* broadens. **Do not read Sim 44 as re-opening the STEAP1-CAR route.** **`IL1RAP`
> REVERSED to +0.8290**, exactly as Sim 44's script pre-declared it might: it is EWSR1::FLI1-induced and
> the tissue comparator is **NFATc2, not an ETS fusion**, so its Sim 43 role as a positive control
> **does not transfer** — which means the "evidence the method reads real signal" argument above holds
> for Sim 43 and must not be carried to Sim 44. **`ENPP1` is unaffected.**
>
> ⚠ **What Sim 43 does NOT establish, carried with every citation of it:** it is **transcript, never
> surface protein and never surface density** — and density is the quantity PMID 18657862 actually
> correlated with lysis. It shows **no NK cell killing anything**. It cannot test dependency or
> sensitivity (`L-D1-CRISPR-N0`, **0.99**: `n = 0` CIC-DUX4 CRISPR lines). **Every line in it is
> CD99-high BULK** (PMID **42925917**) — the compartment chemotherapy already clears twice — so it says
> **nothing** about the CD44-high persister reservoir. **n = 3 is a direction**, and newly: **the branch
> is 3 lines but 2 PATIENTS** (`ACH-002795` and `ACH-002796` share DepMap `PatientID` `PT-5JIQX7`;
> Cellosaurus independently reports both Female/29Y). **It is ONE NIGHT** — the promotion ladder needs
> three independent ones, and a second DepMap read would not be a second night.

### The rest of V4's route list, placed honestly

| Route | Tier / status | Why it sits where it does |
|---|---|---|
| **CLIN-2** anti-PD-1 ± anti-CTLA-4 | `Clinical-Trial` — **and NEGATIVE in the nearest cohort** | **SARC028** (PMID 28988646 / `NCT02301039`) **missed its primary endpoint in both cohorts**: STS 7/40, bone 2/40, **Ewing 0/13.** The one feasibility gain is perishable: **`NCT07089992` (URSa-1) RECRUITING, last update 2026-07-27, PHASE2, enrolment 32, MSKCC, US only, with a "CIC-rearranged sarcoma" arm by name → F2.** ⚠ Its inclusion asks for a **pathological** diagnosis with molecular characterisation recorded only *"if available."* |
| **CLIN-3** GD2 ADCC (dinutuximab beta) | `Clinical-Trial` elsewhere, **target unmeasured here** | `NCT06839703` RECRUITING 2026-10-29, **F3**. **GD2 unmeasured in the index tumour.** ⚠ **Sim 43 cannot rank it either way** — see below. |
| **CLIN-4** IL-15 superagonist (N-803) | `Clinical-Trial`, wrong indication | BLA 761336, approved **2024-04-22**, **NMIBC only** → **F3 for sarcoma.** |
| **CLIN-5** allogeneic NK / CAR-NK | `Preclinical-Animal`, **with a direct negative** | **GD2-CAR-NK FAILED to clear Ewing xenografts (PMID 28197367).** `NCT02100891` (STIR) **TERMINATED for slow enrolment = R0, not R1** — no negative biology (ADR-0013). |
| **CLIN-6** DC-lysate vaccine | `Clinical-Trial`, F4 | PMID 26823601 — **the only vaccine entry with round-cell-family clinical data.** |
| **CLIN-8** NKG2A / TIGIT | `Clinical-Trial` — **phase-3 failures** | **SKYSCRAPER-01 OS HR 0.87, P = .22** (PMID 42507968). `NCT05378425` (NTX-1088, anti-PVR) is **ACTIVE_NOT_RECRUITING** — ~~⚠ `immune-watchdog-expansion.md` is STALE and still says "recruiting."~~ **⚠ THIS FLAG IS WITHDRAWN, 2026-12-28 (night 17): the claim was FALSE when written.** `immune-watchdog-expansion.md` was corrected in **night 15's PR (#61, `8088ece`)**, which landed on `main` *before* this document was merged (#63, `d0d6842`); the file already read `ACTIVE_NOT_RECRUITING`, with a dated correction note. **The status reading above is correct and unchanged** (re-verified live a third time 2026-12-28: `ACTIVE_NOT_RECRUITING`, `lastUpdatePostDate` 2026-04-30 ACTUAL). What was wrong was **a provenance claim about another file's state, asserted without checking it** — the same error class as quoting a number without its assay. **New from Sim 43:** `PVR` and `NECTIN2`, the TIGIT ligands, are **expressed on both branches**, so the TIGIT failure is **not** explained by ligand absence here. |
| **CLIN-9** epigenetic priming → checkpoint | **DEMOTED from first to ninth; 0.25** | Carried as **possibly CATEGORICALLY MIS-SPECIFIED** — see `CONFLICT-1` in §3. |
| **CLIN-10** mutanome vaccine | `Theoretical` | **No verified TMB figure exists for CIC-rearranged sarcoma.** Carries the UNEXAMINED mRNA dependency **C-1** (§5). |
| **CLIN-11** oncolytic virus | `Clinical-Trial` (signal), `Theoretical` (here) | `NCT03069378` T-VEC + pembrolizumab **ORR 30%**, ACTIVE_NOT_RECRUITING — but **Ewing/round-cell lines show LOW susceptibility and no CIC-DUX4 OV data exist.** |
| **CLIN-12** FMT | **Negative** | **MITRIC 0/12 with immune toxicity in 6/12**; **TACITO missed its primary endpoint, P = 0.053.** F5 here. |
| **CLIN-13** junction vaccine / TCR-T | **HOLD, on two independent grounds** | (1) Fusion existence ≈ **0.42** posterior (D1+D2). (2) **Even on D1 the fusion is CRYPTIC, so the breakpoint peptide is unknown and no construct can be designed.** |
| **`L-V4-GDT-GD2`** Vδ2 γδ-T MHC-independent ADCC | night **15**, **0.30**, **UNOWNED by any specialist** | PMID **26942051**. **Fusion-agnostic AND bridge-independent** — the two properties that rank highest post-downgrade. Sim 43 was pre-registered as *"the gating experiment"* for it. |

⚠ **On GD2, Sim 43's answer is "unresolved in both directions", and the pre-registered specificity
criterion is why.** `K-43-B1` (both GD2 synthases branch-absent) **did not fire** — `B4GALNT1`, the
committed step, is expressed on the CIC branch (**4.9672 / 1.8237 / 2.5336**). `ST8SIA1`, the
rate-limiting GD3 synthase, *is* at the assay floor in all three CIC lines (**0.0286 / 0.0000 / 0.0144**)
— **but `K-43-E1` FIRED on it: 18 of 24 Ewing lines are ALSO below the expressed bar, and the EWING
median (0.3276) is itself below it.** So *"GD3 synthase at the floor"* describes **round-cell sarcoma
generally, not the CIC branch** — the `CDK6` correction of night 16 repeating, caught in advance because
the criterion was sited on an **absolute** threshold rather than on the comparator's max/min (night 16's
threshold disclosure 19). **And GD2 is a glycolipid, not a gene:** the synthases are a two-step proxy, so
a negative is evidence the branch cannot *build* it and a positive is **not** evidence it is on the
surface. **Consequence: GD2-directed routes cannot be ranked on cell-line transcript, and the gating
measurement is IHC or flow on tissue — which is not an in-silico experiment and is not runnable on public
data.**

### Strongest objection, from the catalog's own record

**K1: immune-infiltrate data on the index phenotype does not exist — and it has not moved in fourteen
consecutive nights.**

This is the objection, and it is stronger than any individual route's weakness, because **K1 gates the
whole frame** including the `OWNER-READY` `L-W1-K3`. Note the wording the register insists on: it is
**not** *"has not been found."* The most that can be said is **`L-W1-K1-bound`** — cytotoxic lymphocytes
are **present in 7/7 Ewing tumours at 3.34% of cells, P1** — and that row was **pre-registered as NOT
resolving K1**, because **presence is not engagement.**

Compounding it: **surface pMHC-I has never been measured in this tumour class**, so the missing-self
premise underlying CLIN-1 is **unproven in BOTH directions** — Sim 43 raises the activating side and
leaves the inhibitory side exactly where `L-D1-MHCI` (**0.85 → 0.90**, nights 5 and 10) left it, on
transcript. **`L-V4-IMMUNOPEPTIDOME` is recorded `NOT RUN` and is not runnable in silico at all.**

And the blunt clinical objection: **the nearest checkpoint cohort to this disease returned 0 of 13.**

### Coverage — stated honestly and separately

| | |
|---|---|
| **Nights V4 has been a lane** | **the second-most-examined vector — nights 3, 4, 5, 6, 8, 9, 10, 15**, plus Sim 43 today. |
| **EXAMINED and supported** | the AND-gate's **necessity** (4 nights, `OWNER-READY`); class-I-low on the D1 branch (2 nights, transcript); the activating-ligand **PRESENCE** premise on the CIC branch (**2 nights** — Sim 43 lines, Sim 44 primary tissue, **0.85**). ⚠⚠ **UPDATED night 18: two entries in this cell as originally written are now WRONG and are corrected rather than left. (a) The activating-ligand ENRICHMENT half moved to UNSUPPORTED-against-a-different-comparator — Sim 43's 4-of-7-higher became 1 of 6 in tissue, `ULBP3` +1.96 → −0.0179 (p = 0.689), and `PVR` REVERSED with complete separation downward (δ = −1.000, p = 1.7 × 10⁻⁵). (b) `CD276` branch-enrichment is DEMOTED to direction-only (Δ +0.3165, p = 0.11, not above the comparator maximum).** Both carry the four-simultaneous-changes caveat: *"not replicated against a DIFFERENT comparator"*, never *"refuted in tissue."* |
| **EXAMINED and UNSUPPORTED — killed** | **`L-W1-K3-suff`** (sufficiency) — killed **twice** (n4, n5). **`L-W1-K3-notgate`** HLA-E half — killed n5, **pre-registered**. **`L-W1-A`** — killed n3. **CLIN-9's framing** — demoted and flagged mis-specified. **STEAP1 / IL1RAP / ENPP1 as routes on this branch — newly killed by Sim 43.** |
| **UNEXAMINED** | **whether any immune effector engages this tumour at all (K1).** Also: **`L-V4-GDT-GD2` is UNOWNED by any specialist** — no agent in `.claude/agents/` has the γδ-T arm in scope, which is a coverage gap in the *team structure*, not in the evidence. |
| **BLOCKED, not zero** | surface pMHC-I and the immunopeptidome (`NOT RUN`, not runnable in silico); NK cytotoxicity against any CIC-DUX4 line (**no such assay exists in any source read**); every dependency question on this branch (`n = 0` CRISPR). |

### The alkylator question

> **LEAVE UNTOUCHED — and more than that, the alkylator response may be V4's best opening, which is the
> one place in this document where chemotherapy and immunotherapy point the same way.**

Nothing in V4 is a documented PK/PD hazard to VDC/IE. The positive reading comes from ADR-0021
(`chemosensitivity-ddr-cellstate-layer.md`): **the post-chemotherapy MRD window is the best immunological
moment, and it closes — NK first.** That is mechanistically coherent with Sim 43's result (the activating
ligands NK needs are present on this branch) and with the phenotype's documented alkylator responsiveness
(>95% necrosis; complete radiographic resolution of relapsed lung nodules after four cycles of
ifosfamide): a tumour that is debulked and immunogenically stressed is the condition under which a
ligand-density-driven NK route has the most to work with.

**Three hard limits on that reading, and they are not small.**
1. **Response is confounded with setting** — ADR-0021 says so explicitly. First-line necrosis and
   relapsed-nodule response are different settings and must not be pooled into one "chemosensitivity."
2. **The window argument is about timing, and timing for an individual is out of scope** (`SCOPE.md`
   boundary 4). The in-scope claim is the **general mechanistic** one: that the MRD state is when
   effector-to-target ratios are most favourable and when NK-relevant stress ligands are most induced.
   **Nothing here is a sequencing or timing recommendation for anybody.**
3. **It does not reach the reservoir.** `CASE-BASELINE.md` §4: the relapse-seeding compartment is a
   **slow-cycling, GPX4-dependent, drug-tolerant persister reservoir**, and **Sim 43's lines are all
   CD99-high bulk.** Whether the activating ligands Sim 43 found on bulk lines are also present on the
   CD44-high reservoir is **UNEXAMINED**, and it is the single most important thing this document cannot
   answer.

---

## 5. mRNA-vaccine research (supplementary team, named in this comparison as a fifth section)

> ⚠ **First, a structural note that is not pedantry.** `mrna-vaccine-research` is a **supplementary
> research team, not a fifth attack vector** (golden rule 8). It is included here because the comparison
> asks for it by name, and because it carries a dependency two V4 routes rest on. **Nothing below should
> be read as promoting it to a vector.**

### What it actually proposes, in this subtype

The team's question is narrow and auditable: **whether BNT162b2 mRNA COVID-19 vaccination has documented
or plausible effects on factors relevant to small round-cell sarcoma development or progression** —
immune/inflammatory state and any genomic-risk claim — producing a research brief that `v2-lead`,
`v4-lead` and the orchestrator consume. **"No relevant effect" is an explicitly valid and complete
output** for it, which is unusual and correct for a team whose job is partly to rule something out.

### Relation to the goal

> **UNEXAMINED — it has no relation call, because it has never had a pass in Era B.**
>
> **It is NOT ranked, NOT ranked as weak, and NOT assigned one of the four calls.** Assigning it
> "ADJACENT" would be exactly the error ADR-0026 and the night-15 UNEXAMINED rule forbid: an unexamined
> thing placed on a scale reads as a measured low score.

### Best-supported finding

**There is none, and that is the honest entry.** `mrna-vaccine-summary-v2.md` exists as an **Era-A**
artifact; **three subsequent runs left the team undispatched.** Its §7 (relevance to V4) is the part two
V4 routes depend on, and it has not been re-examined under Era-B framing.

⚠ **A correction this document is making, and it is a real one.** `findings-ranking.md` §D still carries
an **Era-A** row describing the mRNA result as *a null finding for this patient's current biology.* That
phrasing is **wrong twice over**:

1. **It is person-directed** — *this patient's current biology* — which crosses `SCOPE.md` boundary 1.
   This is the same residue class `L-V2-PERSON-DIRECTED-WARNED` found across all six Era-A V2 files at
   confidence **1.00**, and night 15's eight-file sweep did not catch it either.
2. **It conflates UNEXAMINED with NULL.** A team that has not been dispatched in Era B has not returned
   a null finding; it has returned nothing. **"No relevant effect" is a valid output only when the team
   has actually run** — and the Era-A artifact's framing assumed canonical CIC-DUX4 biology, which
   `CASE-BASELINE.md` §5 supersedes.

**This is recorded as a finding of this comparison and flagged for correction in `findings-ranking.md`,
not corrected silently** (ADR-0025: corrections are made in place and recorded, and a superseded claim is
retracted in place rather than quietly edited). The row should read **UNEXAMINED**, not null.

### Strongest objection, from the catalog's own record

The objection is not to the team's conclusion — there is no Era-B conclusion to object to. It is to the
**architecture**: `scripts/dispatch.py` gates **Wave 2** (`v2-lead`, `v4-lead`) on *this run's mRNA
summary exists.* So a standing gate in the run sequence depends on a team that **has not run in three
runs**, and the gate has been satisfied by an Era-A artifact whose case framing is superseded. That is a
process defect, and it is why **CLIN-10 (mutanome vaccine) carries dependency C-1 as UNEXAMINED.**

### Coverage — stated honestly and separately

| | |
|---|---|
| **Nights/runs it has been a lane** | **ZERO in Era B.** One Era-A artifact (`mrna-vaccine-summary-v2.md`); **three runs undispatched.** |
| **UNEXAMINED** | **all of it**, under Era-B framing. |
| **UNSUPPORTED** | **nothing** — no Era-B claim has been tested and failed. |
| **BLOCKED** | nothing is blocked. **This is the one of the five that is cheap to examine and simply has not been** — unlike V2's ferroptosis readout or V4's immunopeptidome, there is no named resource block standing in the way. |

### The alkylator question

> **UNEXAMINED.** No V2- or V4-relevant inflammatory-state interaction with VDC/IE has been assessed for
> this team in Era B. The *a priori* expectation is **leave untouched** — a vaccine-induced inflammatory
> state is not a documented PK/PD modifier of the five backbone agents — but **expectation is not
> examination**, and this document will not record one as the other.

---

## 6. The ranked answer

### 6.1 Ranked — **examined vectors only**

| # | Vector | Relation to the goal | Why here | Confidence, carried honestly |
|---|---|---|---|---|
| **1** | **V4 — Immune Watchdog** | **IS an immunotherapy** | It is the only vector whose content is the goal; its top-ranked route is **bridge-independent**, so it **survived** the night-15 downgrade that damaged V3; it carries **no documented alkylator hazard** and plausibly **gains** from the MRD window; and as of today it is **the only vector with a target premise actually checked on the CIC-DUX4 branch** (Sim 43), where the check came back **positive**. | **HIGH that V4 is the right vector to pursue** — the relation is definitional and the branch check is now in its favour. **LOW that any specific V4 route works** — the nearest checkpoint cohort returned **0/13**, the NK premise is one night old and transcript-only, and **K1 is unmoved in fourteen nights.** ⚠ **These two confidences must not be collapsed into one.** |
| **2** | **V3 — Hot Patching** | **ENABLES one (claimed — a hypothesis under test)** *and* **HAZARD TO ONE** | The most mechanistically developed vector, with the deepest examined record and one of the project's two `OWNER-READY` rows (`L-V34-HLAB`, `0.60 → 0.85 → 0.90`). Ranked second rather than first because **the thing it offers V4 is the thing that switches off V4's best route** (`CONFLICT-1`), its own purpose was downgraded from a bridge to a hypothesis at night 15, and its EZH2 arm's feasibility ceiling fell with the **2026-06-22 tazemetostat withdrawal**. | **MODERATE-HIGH on the chromatin observation** (3 nights, 3 providers) · **LOW on its relevance here** — it is a **P1 observation in the wrong driver branch**, its functional half is one night old, and `L-D1-MHCI-chromatin` (**0.35 → 0.55**) suggests the branch's class-I suppression is **transactivator-level, so V3's EZH2 lever may be pointed at the wrong layer.** |
| **3** | **V1 — Rate Limiting** | **ADJACENT** *and* **HAZARD TO ONE** | Not on the immunotherapy path at all, and it holds **the clearest documented blunting hazard to the alkylator response in the catalog** (`L-V1-POLYPHENOL-EXPOSURE-DROP`, `Clinical-Trial`, **0.85**, AUC GMR **0.53**). Its flagship rationale was **withdrawn** (*"CDK4 is driver-robust"*) and its replacement reading points at **resistance** on this branch, not ignorance. | **HIGH that the exposure-lowering class is real** (human PK, quantified) · **LOW (0.20) that it transfers to the IV backbone** · **0.45 on the branch-resistance direction, explicitly "NOT a confidence that it is established."** |
| **4** | **V2 — Compiler Protection** | **ADJACENT** — and mostly a **harm register**; carries **two opposite-signed HAZARDS TO ONE** | Its mechanism of action is **preventing a lesion that has already occurred**; its own summary says its expected effect on an existing tumour is small. **One pass, night 16**, which found mainly that its Era-A tier was defective in a mode the audit was blind to and that all six of its Era-A files were person-directed. **Nothing in it is above `Mechanistic` tier in the benefit direction**, while the harm direction has **large RCTs** (ATBC/CARET, SELECT). | **HIGH on the provenance/bookkeeping rows** (**1.00**, **1.00**, **0.95** — but these are facts about files and resources, not about the disease) · **LOW on every therapeutic row** (**0.60/0.15**, **0.55**, **0.40**, **0.35**). |

**Ranked 4th is not "ruled out."** V2 holds the only entry in the whole catalog that points at the
**persister reservoir** — the compartment `CASE-BASELINE.md` §4 names as the unsolved problem — and that
is why it appears in the best cross-vector pair in §7 despite ranking last among the examined.

### 6.2 **UNEXAMINED — printed separately, and NOT ranked**

> **`mrna-vaccine-research` — UNEXAMINED.**
> **Zero passes in Era B.** One Era-A artifact; three runs undispatched. **No Era-B claim about it has
> been tested and failed.** It is **not** ranked fifth, because it is not ranked at all.
>
> **A vector or team with no pass is not a weak one.** Absence of evidence here is **absence of
> examination**, and it is the one of the five with **no resource block standing in its way** — i.e. the
> cheapest coverage gap in the project to close. `findings-ranking.md` §D currently mis-states it as a
> *null finding*, which §5 above flags for correction.

### 6.3 The one-sentence answer

> **V4 is the most promising single vector, and the reason is now empirical rather than definitional:
> after Sim 43, it is the only vector with a target premise checked on the CIC-DUX4 branch and found
> present — but the honest form of that answer is "V4 is where to look," not "V4 has something that
> works," because its best route rests on one night of transcript data in bulk cell lines and the
> question of whether any immune effector engages this tumour at all has not moved in fourteen nights.**

---

## 7. Combinations

### 7.1 First, placing the catalog's existing flagship correctly

> **WEE1 inhibition + ifosfamide** (group A of `findings-ranking.md`; Sims 2 + 3; `Preclinical-Cell`;
> confidence Medium-High; F3/F1; it has its own oncologist brief) is **the best-evidenced combination in
> the entire catalog — and it is a CHEMO-SENSITISATION pair, not an immunotherapy.**
>
> It belongs in this document only to be placed, not to be ranked against the immune routes: it raises the
> potency of an alkylator the phenotype already responds to. That is a **different goal** from the one
> this comparison is scored against. ⚠ **Its CRISPR leg is an Ewing-proxy P1 number** (27 Ewing lines,
> `n = 0` CIC-DUX4) — a provenance label added night 16 that **does not challenge the result itself.**
> ⚠ **It also acts on the chemo-sensitive bulk, not the GPX4-dependent reservoir.**
>
> **It must not be allowed to crowd out the immune routes, and it is not the answer to the stated goal.**

### 7.2 All ten pairs

Scored on four columns, as required. **"Catalog support"** means the catalog contains something
specifically about the *pair*, not just about each leg.

| Pair | Mechanistic complementarity | Catalog support for the **pair**? | Blunts the alkylator response? | Testable in silico on public data? |
|---|---|---|---|---|
| **V1 × V2** | **Negative-only.** Both are adjacent; neither opens an immune route. The only interaction is that **both contain exposure-modifying compounds**, and `L-V2-INTERACTION-AXIS-GAP` (**0.85**) shows the project's screening checklist had no axis for the lowering direction in either. | **Yes — as a shared defect**, not a synergy. The V1 finding *generalises into* the V2 row. | ⚠ **YES — additively, and this is the worst pair in the set on this axis.** Two compound classes that each modify drug exposure, screened by a checklist that until night 16 looked in only one direction. | **No.** Needs human PK, not computation. |
| **V1 × V3** | **Real but internally antagonistic.** Both converge on the cell cycle and on transcriptional amplitude (CDK4/6 ∩ BET ∩ p300/CBP). | **Yes, and it is negative:** `CONFLICT-2` / `L-D1-RETINOID-ANTAGONISM` (**0.70**) — p300/CBP is an **obligate coactivator** for RAR/RXR, so V3's two sub-tracks antagonise each other on **live** targets (`K-40-B2` fired, 4/5 receptors expressed). | **Leave untouched** on the V3 side; **V1's hazard persists.** | **Partly.** Branch expression of the CDK/cyclin and retinoid-receptor modules **is** runnable and **has been run** (Sims 40, 41). Dependency is **BLOCKED** (`n = 0` CRISPR). |
| **V1 × V4** | **Attractive in general oncology, branch-contraindicated here.** CDK4/6 inhibition is reported to raise antigen presentation and T-cell activation — a textbook enabling pair. | **Yes, and it is discouraging:** `L-V1-CDK-BRANCH-RESISTANCE` (**0.45**) reads the branch cyclin/CDK signature as pointing at **resistance** (3 of 4 PMID 38438376 biomarkers), and CDK4/6i **acts on the bulk, not the reservoir** (ADR-0021). The enabling half also routes through the **downgraded** MHC-I bridge. | **Leave untouched** mechanistically; **V1's PK hazard persists.** | **Partly** — expression yes (done); the row's **own drug-sensitivity falsifier failed its adequacy gate** at `n_both` = 6 vs 8 declared, **and the bar was not lowered.** |
| **V1 × mRNA** | **Cannot be assessed.** | **No.** | **UNEXAMINED** (V1's half is known; the pair is not). | **Not applicable** until mRNA has a pass. |
| **V2 × V3** | **Thin.** Both touch DNA-damage response and chromatin, and **SLFN11 is the shared node** (PRC2/EZH2 → SLFN11; `L-V2-SLFN11-EVSI-ASYMMETRY`, **0.55**). | **Partial** — the SLFN11 node is documented in both, but no pair-level claim exists. | **Opposite signs, unresolved.** V3's EZH2 arm would *raise* SLFN11 (pointing **with** the alkylators); V2's lipophilic-antioxidant class would *protect the reservoir* (pointing **against durability**). | **Partly.** The SLFN11 chromatin half is runnable and partly run (Sim 14); **the ferroptosis half is BLOCKED** (Sim 42: 0/7 agents in GDSC2; 4 resources blocked, 6 not searched). |
| **V2 × V4** | ⭐ **The only pair in the set that addresses BOTH compartments with non-antagonistic mechanisms.** V4's routes act on the **bulk and the MRD window**; `L-V2-OMEGA3-RESERVOIR` (**0.35**) proposes omega-3 membrane enrichment **sensitises the GPX4-dependent persister reservoir** — the compartment V4 demonstrably cannot reach (Sim 43's lines are all CD99-high bulk). Nothing in either leg antagonises the other. | **Weak but real, and the only constructive pair-level content in the document.** Both legs exist as register rows; **no pair-level test exists.** ⚠ The **opposite-signed sibling** `L-V2-GPX4-ANTIOXIDANT-INVERSION` (**0.60** mechanism / **0.15** exposure) makes clear that **the wrong V2 compound in this pair makes it worse, not neutral.** | **Leave untouched** on both acute legs; ⚠ **and it is the only pair that targets DURABILITY rather than the acute response.** | ⚠ **NO — BLOCKED, and the block is named.** Sim 42: GDSC2 8.5 contains **0 of 7** ferroptosis agents from 286 enumerated. Blocked: `cancerrxgene.org/api` HTTP 410 · PharmacoDB maintenance · PRISM/CTRP absent from all 73 files of figshare 27993248. **NOT searched: LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID ORCS, GEO custom screens, bioRxiv.** **No claim is made that no public ferroptosis screen exists.** |
| **V2 × mRNA** | **Cannot be assessed.** This is the pair the **architecture** most depends on — `scripts/dispatch.py` gates `v2-lead` on the mRNA summary — and it is the pair with the least content. | **No.** | **UNEXAMINED.** | **Not applicable** until mRNA has a pass. |
| **V3 × V4** | **THE architectural pair, and the sharpest negative result in this document.** V3's entire purpose in the vector architecture is to enable V4 by re-priming MHC-I. | ⭐ **Yes, extensively, and it is NEGATIVE: `CONFLICT-1`.** PMID **21191066** — raising class I made Ewing cells **resistant**; lowering it **did not raise** killing; 3-D spheroids with *higher* class I were **highly resistant**. PMID **18657862** — inducing or antibody-blocking class I **did not significantly change lysis**; **ligand density did.** Consequence already applied: **CLIN-9 demoted from first to ninth, 0.25, possibly CATEGORICALLY MIS-SPECIFIED.** | **Leave untouched.** | **Partly** — the chromatin and transcript halves are runnable and **have been run** (Sims 14, 40, 41, 43). **The functional half — does raising class I change what any effector does — is NOT runnable in silico**, and `L-V4-IMMUNOPEPTIDOME` is `NOT RUN` and not runnable at all. |
| **V3 × mRNA** | **Cannot be assessed.** | **No.** | **UNEXAMINED.** | **Not applicable.** |
| **V4 × mRNA** | **Cannot be assessed — and this is the dependency that matters.** **CLIN-10 (mutanome vaccine) carries mRNA dependency C-1 as UNEXAMINED**, and `scripts/dispatch.py` gates `v4-lead` on the mRNA summary. | **A dependency is recorded; no pair-level finding exists.** | **UNEXAMINED.** | **Not applicable** until mRNA has a pass. **No resource block stands in the way — only dispatch.** |

### 7.3 The decisive observation the pair matrix produces

> **The half of V4 that V3 enables is the half that already failed clinically, and the half of V4 that
> looks best is the half V3 antagonises.**

V3's bridge delivers **class I**, which feeds the **T-cell** routes — CLIN-2 (SARC028: **Ewing 0/13**)
and CLIN-13 (**on hold**: the fusion is both uncertain at ~0.42 and, on D1, **cryptic, so no breakpoint
peptide can be designed**). Meanwhile Sim 43 found the substrate for the **NK/ADCC** routes present, and
class I is the NK route's **inhibitory** ligand. **So the architecture's central pairing is pointed at
its weakest sub-route and away from its strongest.** That is not a reason to abandon V3 — it is a reason
to stop treating "V3 enables V4" as the project's organising assumption, which is exactly what night 15's
downgrade began and what this comparison completes.

### 7.4 Triples

**No triple is supported, and the pairs say why.** The only pair with constructive content is **V2 × V4**
(two compartments, non-antagonistic). Adding **V3** to it imports `CONFLICT-1` and antagonises V4's
better half; adding **V1** imports a documented exposure-lowering hazard and a branch-resistance reading;
adding **mRNA** adds an unexamined term. **A triple built on an unexamined or antagonistic third leg is
weaker than the pair, not stronger**, and this document will not assert one to look thorough.

⚠ **The one combination genuinely worth naming is INSIDE V4, not across vectors**, and the comparison
should say so rather than force it into a cross-vector slot: **a surface-antigen ADCC leg + an IL-15-axis
or allogeneic-NK effector leg** — antibody supplies targeting, IL-15 supplies and arms the effector, and
**neither needs class I or a resolved driver.** This is V4's own **SYN-2**, and it is the pairing V4 says
to prefer post-downgrade. **Sim 43 changes which antigen it should be built on:** GD2 is now **unresolved
in both directions** (`K-43-E1` fired on `ST8SIA1`; GD2 is a glycolipid and was not measured), while
**`CD276`/B7-H3 is branch-enriched with complete separation above the Ewing maximum**, MHC-independent,
fusion-agnostic, and modality-rich. ⚠⚠ **WITHDRAWN IN PLACE (night 18): the complete-separation form
does not replicate in primary tissue (Sim 44: Δ +0.3165, p = 0.11, not above the comparator maximum).
See §4's withdrawal note for the full qualification.**
⚠⚠ **AND THE SUBSTITUTE SEARCH RAN THE SAME NIGHT AND FAILED, so this section now reads: V4 HAS NO
VALIDATED REPLACEMENT ANTIGEN — not "rebuild it on X".** Sim 46 (night 18) tested `VTCN1`/B7-H4, the
night's own lead-source candidate: **`K-46-B1` fires on 2 of 3 clauses** — CIC line median **0.0000**
(`0.1890 / 0.0000 / 0.0000`), tissue Δ **−0.0071, p = 0.913** — and the stronger form of the negative is
that it is **not a branch difference at all**: `VTCN1` is below the expressed bar in **24/24 Ewing and
3/3 CIC lines** and within **+0.21** of the array floor in **both** tumour entities. **That describes
round-cell sarcoma generally** (the night-16 `CDK6` shape), it is **robust to the probe objection** (two
platforms, two materials, one answer), and it is **concordant with its own lead source**, which calls
B7-H4 *site-specific*. Two further candidates are **capped and do not fill the slot**: `ICOSLG` clears
the comparator maximum in both strata **but on tissue by 0.0066 log₂, which is a tie**, and its
immunological **sign is unresolved** (ICOS is high on Tregs) — it was under **no criterion** and may not
be promoted after the fact; and `NCR3LG1`/B7-H6 reads **lower** on the CIC branch in lines, **cutting
against the missing-self argument rather than for it**, with **no probeset on GPL17811** (a coverage gap,
never a zero). ⚠ **Counterweight, which must be read with it: `CLIN-5` already
contains a direct negative for the ADCC + NK concept in this family — GD2-CAR-NK FAILED to clear Ewing
xenografts (PMID 28197367)** — so this is a **re-targeting hypothesis, not a validated pair.**

### 7.5 Does the best combination beat the best single vector?

> **No — and the reason is structural rather than close.**

**Scored against the stated goal, the best combination is V2 × V4, and it does not beat V4 alone.** Both
its legs are weaker than V4's own content (**0.35**, one cell-line paper, three legs in a single
publication), **its test is blocked in four named resources and unsearched in six**, and the pair's value
is entirely in a **compartment** argument that neither leg has demonstrated. **The strongest pairing
overall is V4-internal** (§7.4), which is not a cross-vector combination at all.

**So the answer to "one vector or a combination?" is: one vector, V4 — with the caveat that the most
promising structure inside it is itself a two-legged construct, and with V2's reservoir hypothesis
retained as the one genuinely complementary outside idea.**

---

## 8. What would change the ranking

### 8.1 For the top single vector (V4) — **one computation, and it IS runnable on public data today**

> **Re-run Sim 43's activating-ligand and `CD276` panel on CIC-DUX4 PRIMARY HUMAN TUMOURS rather than
> cell lines — `GSE60740`.**

**Why this one and not another.** Sim 43's result is the load-bearing new fact in this document, and it
has exactly three weaknesses, all of which this single computation attacks at once:

| Sim 43 weakness | What `GSE60740` does to it |
|---|---|
| **Cell lines are CD99-high BULK** (PMID 42925917) — biased away from the CD44-high reservoir | **Primary tumours contain both compartments.** This is the *only* available move that escapes the cell-line bias without a new experiment. |
| **n = 3 lines, and newly only 2 PATIENTS** | **14 CIC-DUX4 primary tumours** — and 14 patients. |
| **One night; a second DepMap read would not be a second night** | **Independent on DATA (primary tissue, not lines), on ASSAY (expression array, not RNA-seq), and on PROVIDER.** It would be a genuine second night under the register's independence rule. |

**Status: VERIFIED LIVE this session** (NCBI eSummary, 2026-12-27): `GSE60740` exists, **31 human
samples**, *"Expression profiles of Ewing family of tumors authenticate distinct molecular entities,"*
expression profiling by array. **The 14-CIC-DUX4 / 7-EWSR1-NFATc2 composition is quoted from
`leads-register.md`'s night-5 `L-D1-MHCI` row, where this project already used it** (it is the dataset
that produced *HLA-A* **−2.82**, *HLA-B* −2.53, *HLA-C* −2.68) — **not re-derived here.**

**What it would and would not settle.** It would make or break the activating-ligand premise on tissue,
and it is the cheapest credible second night available. It would **not** make it protein: an expression
array is still transcript, so **`L-V4-IMMUNOPEPTIDOME` stays `NOT RUN` and surface pMHC-I stays
unmeasured in this tumour class.** ⚠ **A platform caveat to pre-register before running it**: array
probes for `ULBP1/2/3` and `MICA`/`MICB` are polymorphic-locus probes and may fail for reasons unrelated
to biology — **that must be declared as a detection-floor/coverage question in the script before the
computation**, per ADR-0030, or a probe failure will read as branch absence.

**Two things that would change the ranking more but are NOT runnable in silico**, named so they are not
mistaken for options: (1) **flow cytometry or IHC for B7-H3, GD2 and NKG2D ligands on CIC-rearranged
tumour tissue** — the only thing that converts any of this from transcript to surface protein; (2) **an
NK-cytotoxicity assay against a CIC-DUX4 line** — **no such assay exists in any source read**, and it
would resolve CLIN-1 directly where no amount of expression data can.

**And the thing that would unseat V4 entirely:** evidence on **K1** — any direct observation of immune
engagement, or its absence, in the index phenotype. **Fourteen consecutive nights have not moved it.**
`L-W1-K1-bound` (cytotoxic lymphocytes present in 7/7 Ewing tumours, 3.34% of cells, **P1**) was
**pre-registered as NOT resolving it**, because presence is not engagement.

### 8.2 For the top combination (V2 × V4) — **one piece of evidence, and it is BLOCKED today**

> **Any ferroptosis-sensitivity readout on a round-cell sarcoma model.**

Both legs of the pair — `L-V2-GPX4-ANTIOXIDANT-INVERSION` (reservoir **protected** by a lipophilic
antioxidant) and `L-V2-OMEGA3-RESERVOIR` (reservoir **sensitised** by omega-3) — are statements about
GPX4-dependent ferroptosis, and **neither can be tested without such a readout.**

**Runnable today? NO — and the block is named rather than assumed** (ADR-0026). Sim 42 enumerated
**GDSC2 release 8.5** from a checksummed file: **0 of 7** ferroptosis agents (`RSL3`, `ML162`, `ML210`,
erastin, ferrostatin, liproxstatin, FIN56) from **286 drugs**. Four further resources **blocked**:
`cancerrxgene.org/api` (HTTP 410) · PharmacoDB (maintenance page) · DepMap PRISM and CTRP (absent from
all 73 files of figshare 27993248). **Six NOT searched: LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID
ORCS, GEO custom screens, bioRxiv.**

> **The next action for this pair is therefore a SEARCH, not a computation** — the six unsearched
> resources. **It is explicitly NOT established that no public ferroptosis screen exists**, and Sim 42's
> own row states that at **0.00** confidence.

⚠ **Even a positive ferroptosis readout would be a `Preclinical-Cell` result in CD99-high bulk lines**,
i.e. in the wrong compartment for a hypothesis that is *about* the persister compartment. The clean test
is a **sorted CD44-high / CD99-high comparison**, which no public resource read here provides.

---

## 9. My own judgment calls

Per the task that commissioned this document: where a judgment was needed I made it rather than stopping
to ask, and each one is recorded here rather than buried in the prose.

1. **I assigned the four relation calls myself.** They are not quoted from any artifact — no artifact
   uses this vocabulary. **V4 = IS · V3 = ENABLES (claimed) + HAZARD · V1 = ADJACENT + HAZARD ·
   V2 = ADJACENT + two opposite-signed HAZARDS · mRNA = no call (unexamined).** Another reader could
   defensibly call V3 "ENABLES" without the hazard tag; I judged `CONFLICT-1` too well-evidenced
   (two PMIDs, both running against the bridge) to omit.
2. **I ranked V3 second and V1 third rather than the reverse.** Both are off the immunotherapy path and
   both carry hazards. I put V3 above V1 because V3's hazard is a *design* antagonism that can be
   designed around, whereas V1's is a *pharmacokinetic* hazard to the one modality the phenotype
   demonstrably responds to — and because V3's best finding is `OWNER-READY` while V1's is one night old.
3. **I ranked V2 fourth rather than declining to rank it on one pass.** This is the call I am least sure
   of. Night 16 *was* a real pass with nine rows, so V2 is examined and the UNEXAMINED rule does not
   protect it — but one pass against V3's eight is thin, and I have said so in the row rather than
   letting the rank stand alone.
4. **I did not assign `mrna-vaccine-research` any relation call, and did not rank it at all.** The task
   permitted ranking only what was examined; I judged that giving it even a provisional call would
   reproduce the exact error I flag in §5.
5. **I ran Sim 43 rather than writing the comparison from existing material alone.** The brief allowed a
   small computation where one would settle a comparison; I judged that the top three V4 routes all
   turning on an unchecked surface-target premise made this the one case where it did. **It changed the
   answer** — without it, V4's rank would have rested on the definitional argument alone.
6. **I treated "the branch is 3 lines but 2 patients" as a candidate ADR-0033 rather than a standing
   rule.** Adding a standing rule to the framework is not this document's authority. It is recorded in
   Sim 43's `RESULTS.md` §2 and `MANIFEST.md` §4 and flagged for the maintainer.
7. **I named `CD276`/B7-H3 as the antigen the V4-internal pairing should be rebuilt on.** That is my
   inference from one night of Sim 43 data plus the published modality landscape, **not** a catalog
   finding. It is tagged `Preclinical-Cell` / one night throughout and must not be read as more.
   ⚠⚠ **AND IT DID NOT HOLD. Sim 44 (night 17) demoted `CD276` to Δ +0.3165, p = 0.11, NOT above the
   comparator maximum — and the one-night tag on this item is exactly what made that an acceptable
   outcome rather than a retraction of a load-bearing claim.** Recorded night 18 as the worked example
   of why the tag was worth writing: the self-caveat was correct and the inference was wrong.
8. **I flagged the `findings-ranking.md` §D mRNA row for correction rather than editing it.** ADR-0025
   says corrections are recorded, not silently applied; and a Tier-1 register row is the maintainer's to
   change. ~~The same applies to `immune-watchdog-expansion.md`'s stale *"recruiting"* for
   `NCT05378425`, which I flagged in §4 and did not edit.~~ **⚠ The second half of this judgment call was
   made on a FALSE PREMISE and is withdrawn (night 17, 2026-12-28): that file was not stale — night 15's
   PR #61 had already corrected it, before this document was merged.** The `findings-ranking.md` §D half of
   the call stands and was acted on; the `immune-watchdog-expansion.md` half flagged a defect that did not
   exist. See §4's withdrawal note.
9. **I did not run `sarcoma-pre-output-check` as a spawned agent**, but I applied its red-team pass
   directly: *disconfirm* (§7.3 is the result of trying to disprove "V3 enables V4"), *alternative*
   (§7.5 asks whether a combination beats the single), *flip-test* (§8.1 names what would unseat V4),
   *steer-audit* (§9 is this list).

---

## 10. What I could not establish

1. **Whether any immune effector engages this tumour at all.** K1. **Fourteen consecutive nights.** Not
   *"not found"* — **does not exist** in any source read. Everything in §6 is ranked above this gap, not
   through it.
2. **Whether any Sim 43 target is on the cell surface as protein.** All 35 genes are transcript. **Surface
   pMHC-I has never been measured in this tumour class**, in either direction.
3. **Whether GD2 is present on CIC-DUX4 tumours.** `K-43-B1` did not fire; `K-43-E1` fired on the
   rate-limiting synthase; the committed synthase is expressed; **GD2 is a glycolipid and was not
   measured.** **Unresolved in both directions.**
4. **Whether the activating ligands Sim 43 found on bulk lines are present on the CD44-high persister
   reservoir** — the compartment `CASE-BASELINE.md` §4 names as the actual unsolved problem. **This is
   the single most important thing this document cannot answer**, and it bears directly on the top-ranked
   vector.
5. **Whether any of these targets is a dependency or a drug-sensitivity node on this branch.**
   `L-D1-CRISPR-N0`: `n = 0`. A **BLOCK**, not a zero — BioGRID ORCS remains unsearched, and **`IB120`,
   a fourth CIC-DUX4 line with shRNA data, is in neither DepMap nor Cell Model Passport.**
6. **Whether `TE441T` is a CIC-DUX4 sarcoma.** The Cellosaurus conflict was **reproduced live this
   session under two terminologies**; night 16's discharge stands and remains **weaker than a
   resolution**. Every Sim 43 verdict states whether it survives dropping that line (the load-bearing
   ones do).
7. **Whether `mrna-vaccine-research` has anything relevant to say.** Zero Era-B passes. I could not
   establish it has nothing — which is the point of §5.
8. **Whether V2's reservoir hypotheses are true in either direction.** Blocked in four named resources,
   unsearched in six.
9. **A full per-night confidence history for every row quoted.** Where the register gave one it is quoted
   verbatim (`0.90 → 0.92 → 0.95 → 0.96`; `0.60 → 0.85 → 0.90`; `0.75 → 0.78 → 0.80`;
   `0.35 → 0.55`); for several single-night rows the register records one night and one figure, and
   **I did not reconstruct histories that do not exist.**
10. **Whether the ranking survives a resolved driver.** D1 **0.311** ≈ D4 **0.306** with overlapping 90%
    CIs is a coin flip. Sim 43 checked the **D1/CIC-DUX4** branch. **If the phenotype is D4 (phenocopy),
    Sim 43's branch is the wrong branch too** — and nothing in this document establishes which it is.
    *"Not CIC-DUX4" is not established either.*

---

## 11. Where to go from here

| If you want… | Go to |
|---|---|
| The case as it stands | `CASE-BASELINE.md` |
| The headline catalog | `simulation-output/protocol-v5.md` (v1–v4 are Era-A baselines) |
| Every finding, ordered by night and scored | `simulation-output/findings-ranking.md` ⚠ **§D's mRNA row needs the correction in §5 above** |
| Per-lead confidence and the promotion ladder | `simulation-output/leads-register.md` |
| **The new computation behind §4 and §6** | **`sims/43-surfaceome-branch-split/`** — `RESULTS.md`, `MANIFEST.md`, `run_log.txt`, `sim43_per_gene.csv` |
| Why a rule exists | `docs/adr/` |

**Status of this document:** **one pass, 2026-12-27.** It is a **synthesis plus one new computation**, not
a protocol version. **No lead in it reaches `OWNER-READY`** — Sim 43 is **one night**, and the promotion
ladder requires three independent ones. **Nothing here may reach the owner as an actionable result**, and
the only two rows in the project that are `OWNER-READY` are both **negative results and design
constraints** (`L-W1-K3`, `L-V34-HLAB`), each carrying mandatory cautions quoted in §3 and §4.

**Not medical advice. Not a treatment plan. Not a testing recommendation. Not about any individual.**
**Revisit when:** K1 moves · a second independent night lands on the Sim 43 ligand panel (§8.1) · the
driver posterior shifts materially · tazemetostat or any cited trial status changes (**all perishable —
re-verify live**) · or `mrna-vaccine-research` finally gets an Era-B pass.
