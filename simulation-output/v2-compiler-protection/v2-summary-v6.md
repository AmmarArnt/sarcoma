# Vector 2 — Compiler Protection Summary (v6)

**Run 6 · night 16 · 2026-12-27 · Era B.** First examination of this vector under the Era-B case
baseline. Written incrementally; each section was appended as its specialist landed.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> treatment plan.** `SCOPE.md` is normative and overrides `CLAUDE.md`, this agent's own definition, and
> the prompt that launched it. The unit of analysis is a **disease phenotype**, not a person. Nothing
> here assesses any individual's concurrent regimen, produces dosing, or recommends starting, stopping,
> delaying, substituting, sequencing or timing anything for anyone. Published trial dose ranges appear
> only in prose, as what a trial administered, with the citation.

**Summary:** What reducing double-strand-break rate and improving repair fidelity in mesenchymal
progenitors can and cannot contribute in a chemo-responsive, Ewing-like, driver-unresolved round-cell
sarcoma — and, mostly, what the literature says **not** to do. It deliberately excludes anything aimed at
cells already carrying the driver lesion (V1/V3/V4 territory).

**Confidence: low-to-medium for the vector as a whole.** The mechanistic chain
*inflammation / ROS → DSB → aberrant repair → new rearrangement* is well grounded. Everything downstream
of it is not: there is **no P0 anchor**, no direct evidence in this tumour class for any entry, no human
outcome data for any dietary or supplement intervention in sarcoma of any subtype, and the vector's own
premise — that neighbouring progenitors are at risk of acquiring *the same* lesion — may not hold at all
if the driver is D4 or D5 (combined ≈ 0.46). **The high-confidence content of this output is its harm and
interference findings, which do not depend on the driver.**

---

## 0. The honest position, stated first and not buried

**This vector's expected effect on an existing tumour is small.** V2 is upstream prevention. It does not
shrink a tumour, does not clear a persister reservoir, and does not alter the trajectory of established
metastatic disease. Three things make that statement *stronger* tonight than it was in Era A, not weaker:

1. **The chemo-responsive phenotype sharpens the central tension rather than softening it.**
   `CASE-BASELINE.md` §4 models the DDR state as **sensing-competent, repair-limited, predicted
   SLFN11-positive (0.937, 90% CI 0.820–0.984 — predicted, NEVER MEASURED)**. The repair limitation is
   the most plausible basis for two deep responses. V2's stated goal is to **improve repair fidelity**,
   and no systemic nutrient has demonstrated compartment selectivity between a mesenchymal progenitor
   and a tumour cell. So for several entries the honest finding is **the tension is unresolvable at the
   level of a systemic nutrient, and that is itself the reason the entry ranks low** — not a caveat
   appended to a recommendation.
2. **V2's premise is driver-contingent in a way the vector's name hides.** "Protect the compiler so the
   next cell does not acquire the same translocation" presumes a translocation. Under D3/D4/D5 there may
   be no recurring junction to prevent. The vector is **fusion-agnostic in its mechanisms** and
   **driver-contingent in its rationale**, and those are different things.
3. **The chemo-responsive phenotype removes the one framing that previously justified urgency.** Era-A
   V2 output was built around "alkylator-based treatment is imminent". It is not (§1).

**What V2 does contribute, and it is not nothing:** a verified register of documented harm and
antagonism. Four randomized trials with hard harm endpoints, a mouse-metastasis literature, a narrow
therapeutic window, and a newly-confirmed polyphenol exposure-**reduction** direction. Those are
`Established` and `Clinical-Trial` tier and driver-independent. **A reader looking for what to take will
find this output unsatisfying; a reader looking for what the literature contraindicates will not.**

---

## 1. What I disregarded in my own agent definition

**This is a deliverable, not a footnote.** `.claude/agents/v2-lead.md` was not revised on night 15 (only
`v1-lead` and `v3-lead` were) and it is stale in ways that are not merely cosmetic. I did **not** edit it
— writes under `.claude/` raise a permission prompt only a person can click, and the owner is away. A
corrected replacement has been prepared by the coordinator at `handoff/pending-claude-dir-n16/v2-lead.md`.
*(Path note, 2027-01-01: that directory was applied and deleted on 2026-12-29 under ADR-0036; the corrected
definition is now `agent-mandates/v2-lead.md`, which a night can edit directly.)*
What follows is what I **actually hit while working**, which is the part only this agent can supply.

### 1a. Disregarded as FALSE and PERSON-DIRECTED

| # | What line 16 of my definition says | Why I disregarded it |
|---|---|---|
| **D-1** | *"…and alkylator-based treatment (ifosfamide) is imminent."* | **Both false and out of scope.** `CASE-BASELINE.md` line 50 records a **complete radiographic response of relapsed lung nodules to four cycles of ifosfamide, already administered**. Ifosfamide is not imminent; it has been given and it worked. And the clause is person-directed — it frames the vector around an individual's anticipated treatment window, which is `SCOPE.md` boundary 4. **I did not import the framing, and I instructed all three specialists in writing not to.** This mattered operationally: every Era-A V2 file is built on it, so the correction had to be issued three times rather than noted once. |
| **D-2** | The whole definition is silent on `SCOPE.md`. | `v1-lead` and `v3-lead` now carry a `SCOPE.md`-first-read instruction; mine does not. Without it, an agent reading only its own definition would treat the Era-A V2 corpus — which grades a named individual's self-administered regimen compound by compound and issues verdicts "for this patient" — as the model to follow. **That corpus violates `SCOPE.md` boundaries 1, 2, 3 and 4 simultaneously.** The hardest single consequence: it means the three specialist role sections in `docs/06-agent-architecture.md` could each be followed exactly and still produce out-of-scope output. |

### 1b. Disregarded as a DEADLOCK my definition cannot resolve

| # | What it says | What I did |
|---|---|---|
| **D-3** | *"Run `python scripts/dispatch.py gate`. If it does not exit 0, **stop**."* | **The gate exits 2** (`mRNA team output not yet on disk: …mrna-vaccine-summary-v6.md`), verified live this session. Followed literally, this vector can never run: `mrna-vaccine-lead` has now gone **three runs undispatched**, so the gate is unsatisfiable by anything V2 can do. **The orchestrator waived the gate at its own level and the decision is recorded as the orchestrator's, not mine.** The conservative consequence I honoured in exchange is in §2. |
| **D-4** | *"Read `simulation-output/mrna-vaccine-research/mrna-vaccine-summary-vN.md`."* | **The file does not exist for N = 6.** Disregarded as unsatisfiable, recorded as a gap, not worked around. |

### 1c. Omissions — present in `v1-lead`/`v3-lead`, absent from mine

| # | Missing from my definition | Why its absence is load-bearing |
|---|---|---|
| **D-5** | The **`SCOPE.md` first-read instruction** | See D-2. The single most consequential omission. |
| **D-6** | The **standing mandate, items 3 and 4** | Item 3 (*push a forward hypothesis as far as in-silico work can go rather than parking it at "needs a lab check"*) and item 4 (*a second night of the same computation is not an independent night*). Without item 3 this vector's natural output is a list of unrunnable suggestions. |
| **D-7** | Required reading of **`simulation-output/leads-register.md`** | Without it I would not have found **`L-NAD-feed`**, which is a **direct, already-registered conflict with this vector's own NAD⁺ entry** (§6) — a prior night had already found that raising NAD⁺ precursor supply is the wrong direction for the tumour arm. A V2 lead reading only its own definition would have written the NAD⁺ entry as a clean positive. |
| **D-8** | Required reading of **`protocol-v5.md`** | §0 and the revision notice carry the three-state legend (`UNSUPPORTED` / `UNEXAMINED` / `BLOCKED`) and the standing statement that **every V2 axis is `UNEXAMINED` as of 2026-12-27**. My definition would have had me treat this as a routine re-run of a previously-covered vector. It is this vector's **first** Era-B pass. |
| **D-9** | The **ADR-0029 / ADR-0030 / ADR-0031 method-discipline block** | Applied from the launch prompt instead. It bites in V2 specifically through DNA-repair **gene dependencies**: every CRISPR number in this vector's scope is an **Ewing-proxy P1** number, because the CIC-DUX4 branch has **n = 0** in the DepMap CRISPR matrix. |
| **D-10** | **ADR-0026** (a block names its search) and **ADR-0025 §1** (record defects, do not silently fix Era-A files) | Both were needed tonight. ADR-0025 §1 governs §9 below; without it the correct-looking action would have been to repair the Era-A citations in place. |
| **D-11** | Any instruction to **re-verify the Era-A citation base** | My definition treats the Era-A V2 tier as sound. It is not (§9). |
| **D-12** | Any statement that **tier ≠ confidence** | My definition asks for tiers but never for calibrated confidence. |

### 1d. Things in my definition that are RIGHT and that I kept

Recorded so the replacement does not lose them: the instruction to say plainly that **this vector's effect
on an existing tumour is small**; the mandatory `DO NOT RECOMMEND` section; the **three-evidence-classes**
rule (dietary pattern / cofactor sufficiency in the deficient / high-dose in the replete) and the explicit
failure condition *"a summary that amounts to 'take antioxidant supplements' has failed"*; the instruction
to **flag an antioxidant-vs-chemo conflict at lead level rather than quietly downgrading the entry**; and
**fetch-wide-rank-deep** with the Sim 11 note that ATBC sat at PubMed position #385.

### 1e. Not covered by the coordinator's replacement — reported as requested

- **The `sarcoma-chemo-interactions` skill has no axis for reduced absorption or for direct chemical
  reactivity.** It screens only the CYP3A4 / P-gp *exposure-raising* direction. That is the blind spot in
  §7, and it sits in a `.claude/` skill file, not in an agent definition.
- **Three `.claude/` skill files misattribute Sayin 2014.** `sarcoma-vector-context` (V2 section),
  `sarcoma-pre-output-check` (A6) and `sarcoma-orchestrator-intake` (line 88) all describe PMID 24477002
  as a **mouse melanoma metastasis** paper. Read live, it is a **mouse lung-cancer progression** paper;
  the melanoma lymph-node-metastasis work is **Le Gal 2015, PMID 26446958**. The harm signal is real and
  both papers exist — **the attribution is wrong, and it is wrong in the three files every agent in this
  project loads**. Reported, not edited.
- **The mRNA gate deadlock needs an owner-level decision, not a wording fix** (D-3). Rewording my
  definition does not dispatch `mrna-vaccine-lead`.

---

## 2. The mRNA inflammatory-context input is `UNEXAMINED` — stated, not absent

My definition requires folding the mRNA team's NF-κB / chronic-inflammation findings into the
Anti-Inflammatory reconciliation (§7). **That fold-in did not happen, because the input does not exist.**

- **No `mrna-vaccine-summary-v6.md` exists.** `mrna-vaccine-lead` has gone **three runs undispatched**.
- The orchestrator **waived** the gate for tonight; **the decision is the orchestrator's** and is recorded
  as such here.
- **The input is `UNEXAMINED` — not "no relevant effect", and not an absence.** Nobody looked.
  `UNEXAMINED` and `UNSUPPORTED` are different states (register row `L-UNEXAMINED-VS-UNSUPPORTED`,
  confidence 1.00): the first is a gap in coverage and licenses nothing; the second is evidence.
- **The Era-A V2 files state that BNT162b2 produces no documented persistent NF-κB, cytokine or
  genomic-instability signal.** That was a *different run's* input, it was never re-verified, and
  **it is not carried forward.** Carrying it would convert an unexamined axis into a negative result.
- **Named as a gap for the orchestrator:** V2's inflammatory-context dependency is unresolved, exactly as
  V4's is.

---

## 3. Ranked Candidate List

Ranked by evidence tier, then calibrated confidence, then by how the §4 tension resolves — an entry whose
tension is **unresolvable** is ranked below one that resolves cleanly, even at the same tier. **Confidence
is the computation's own credence and never promotes the tier.** `CIC?` = direct evidence in this tumour
class. Every identifier below was fetched from NCBI live on **2026-12-27**.

| # | Entry | Layer | Mechanism (molecular) | Tier | Conf. | CIC? | Tension (§4) | Cross-vector | Source |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Whole-food, plant-forward dietary pattern** | A — lower DSB rate | Lower systemic oxidant and inflammatory load; **no single-molecule mechanism is claimed** | `Dietary-Observational` | 0.45 | None | **Neutral-to-progenitor.** Food-matrix exposures do not reach the plasma concentrations at which antioxidant interference has been demonstrated | V1, V4 | EPIC: HR **0.97** per 200 g/day more fruit+veg (PMID **20371762**) — the authors themselves urge caution |
| 2 | **Mediterranean pattern — circulating IL-6 / CRP** | C — inflammation | Pattern-level reduction in IL-6 and CRP; mechanism not attributable to any one constituent | `Clinical-Trial` (biomarker endpoint) | 0.70 | None | **Neutral.** A biomarker shift, not a repair or ROS intervention | V4 | IL-6 **−0.42 pg/mL** (PMID **24787907**); the 33-RCT pool shows **no TNF effect** (PMID **41211687**) |
| 2b | *Mediterranean pattern — cancer outcomes* | C | — | `Dietary-Observational` | 0.40 | None | — | V4 | Cohort RR **0.86** cancer mortality (PMID **28954418**, *Nutrients* 2017, re-fetched live by this lead); among survivors the 2017 meta-analysis is **non-significant**, a 2026 one gives HR 0.83 (0.70–0.99) (PMID **41829977**, *Nutrients* 2026, re-fetched live by this lead). **None of it is in sarcoma of any subtype.** |
| 3 | **Omega-3 EPA/DHA** (supplement-level, during chemo/radiotherapy) | C — inflammation | EPA/DHA displace arachidonate in membrane phospholipid; substrate for SPM synthesis | `Clinical-Trial` (pooled biomarker) | 0.55 | None | **⚠ CONFLICTED, and it is the opposite of the intuitive direction.** Omega-3 is the **substrate of the lipid peroxidation GPX4 defends against**, so enriching membranes could *sensitise* a GPX4-dependent reservoir rather than protect it. Carried as FH-2, not as a benefit claim | V1, V4 | IL-6 **−1.25 pg/mL**, TNF **−0.40 pg/mL** (PMID **34606391**). Mechanistic leg: DHA lowered GPx-4, GPX4 knockdown enhanced DHA cytotoxicity, **vitamin E reversed it** (PMID **17431126**) |
| 4 | **Selenium — repletion ONLY where a deficiency is documented** | A + B | Selenocysteine supply to **GPX1-4** and **TXNRD1**; GPX4 is selenium-supply-limited | `Clinical-Trial` (subgroup) | 0.35 | None | **⚠ UNRESOLVABLE, and it is rank-lowering, not caveat-worthy.** Selenium supplies GPX4 in the progenitor **and in the tumour and its persister reservoir alike**. The only selectivity evidence points the **wrong** way | V1, V3 | Benefit confined to **low baseline selenium** (PMID **12699469**, PMID **24563519**); GPX4 selenium-dependence (PMID **29290465**); LRP8/selenocysteine as a vulnerability in MYCN-amplified neuroblastoma (PMID **37435859**). **Harm at high baseline** and SELECT null for selenium (PMID **19066370**) |
| 5 | **Curcumin** (supplement-level) | C — inflammation | Measured effect on circulating cytokines; **direct NF-κB inhibition at achievable human plasma concentration is NOT shown** | `Clinical-Trial` (biomarker) | 0.55 | None | **Indeterminate**, and it plausibly lowers all three inflammation states at once (§7) | V1, V4 | IL-6 **−1.31 pg/mL**, TNF **−3.48 pg/mL**, **IL-1β unchanged** (PMID **36804260**). Measured human exposure **0.51–1.77 µM at multi-gram intake** — a concentration mismatch against every cell-line NF-κB study |
| 6 | **Magnesium** | B — repair fidelity | Obligate cofactor for DNA polymerases and repair nucleases | `Mechanistic` | 0.40 | None | **Admitted non-resolution.** Systemic and non-selective. V2 adds nothing beyond ordinary electrolyte care | — | Genomic-stability role (PMID **11295157**, a 2001 *review* — which also states magnesium "promotes the growth of existing tumors"). ⚠ **Correction to this lane's own brief: renal magnesium wasting is well documented for CISPLATIN (PMID 375794); for ifosfamide it is thin** — 1.2% hypomagnesaemia in a long-term platinum-free series (PMID **19826134**), the dominant lesion being proximal tubulopathy (PMID **8486147**) |
| 7 | **Folate / B12 / B6** | B + C | Nucleotide-pool maintenance; deficiency → uracil misincorporation → chromosome breakage | `Mechanistic` | 0.30 | None | **Partly resolved and then re-opened.** Deficiency correction points one way; **folic-acid excess in established neoplasia points the other.** Net tumour-side effect unresolvable | V1 (dNTP pools) | Deficiency mechanism (PMID **9096386**); folic-acid excess / adenoma recurrence (PMID **17551129**, NCT00272324) |
| 8 | **Zinc** | B — repair fidelity | p53 requires a structural Zn²⁺ for wild-type conformation; PARP1 activity is zinc-status-sensitive | `Mechanistic` | 0.30 | None | **⚠ UNRESOLVABLE, and the reason is an unmeasured variable.** In **p53-wild-type** colorectal cells zinc *increased* doxorubicin's effect (PMID **26297485**) — i.e. it could cut either way depending on **tumour TP53 status, which is unmeasured in this phenotype** | V1, V4 | p53 metal-ion requirement (PMID **8467489**); PARP1 and cellular zinc status (PMID **33645215**). **Excess zinc causes copper deficiency** |
| 9 | **Food-level vitamin C, vitamin E, carotenoids** | A — lower DSB rate | Radical scavenging at food-matrix exposure | `Mechanistic` | 0.25 | None | **Protects progenitors at best — and it FLIPS at supplement level.** The same molecules at supplement concentration are §8's harm entries | V1 | Food-level: no trial endpoint. Supplement-level: §8 |
| 10 | **NAD⁺ precursors (nicotinamide, NR, NMN)** | B — repair fidelity | PARP and sirtuin substrate supply | `Mechanistic` | 0.15 | None | **HELD — and a registered conflict, not an open question** (§6) | V1, V3 | Only large trial is skin-cancer chemoprevention (PMID **26488693**). Against: vitamin B3 derivatives **support pancreatic cancer survival and chemoresistance** in mouse models (PMID **41724424**) |

**Considered and NOT given a ranked entry** (reasons in §5 and §7, not omissions): polyphenols *as
antioxidants* (**EGCG ≈ 0.17 µM**, **quercetin 0.052 µM** measured human plasma — quercetin plasma is
**unchanged by diet** — against cell-line NF-κB work at 10–50 µM: a 100–1000× concentration mismatch);
**thymoquinone** (and see §10); **intravenous pharmacologic ascorbate** (a **pro-oxidant drug class**, not
a dietary antioxidant, and therefore not a V2 entry in either direction); **glutathione / NAC "boosters"**
(§8); **resveratrol, 6-gingerol** (human PK **not searched** — `UNEXAMINED`, not "fails").

---

## 4. The central tension, resolved entry by entry — and the one real distinction

`CASE-BASELINE.md` §4: **sensing-competent, repair-limited, predicted SLFN11-positive (0.937, 90% CI
0.820–0.984 — predicted, NEVER MEASURED).** V2 wants to **lower ROS** and **raise repair fidelity** in
mesenchymal progenitors. The backbone's efficacy in this phenotype is most plausibly explained by the
tumour **not** being able to do the second of those. The conflict is real and it is not rhetorical.

**The one distinction that does real work** — and it is this pass's main conceptual contribution:

> **A repair limit imposed by a BRAKE is not the same as a repair limit imposed by a SUBSTRATE SHORTAGE.**
> SLFN11 (or an HR / ARID1A lesion) is a brake: it aborts replication under damage regardless of how much
> zinc, magnesium or folate is available. A micronutrient corrects a **substrate shortage**. On that
> reading a cofactor is **unlikely to relieve a brake**, so the tension is narrower than it first appears.
>
> ⚠ **But that reading is mechanistic and has been tested nowhere.** It is carried as **FH-V2.1** with a
> falsifier, **not** as a resolution, and no entry in §3 is ranked on the strength of it.

**Per-entry resolutions are in the §3 "Tension" column** and are not repeated here. The distribution is
the finding: of ten entries, **two are neutral, one protects progenitors only, four are admitted
non-resolutions or unresolvable, two are actively conflicted in the wrong direction, and one is held on a
registered conflict.** That distribution is why §0 says what it says.

### 4a. Conditional on an unmeasured variable — what flips if SLFN11 IHC is negative

`CASE-BASELINE.md` §8: if SLFN11 IHC is negative, the §4 DDR read **fails** and chemo-sensitivity runs
through another route (e.g. HR / ARID1A), opening the ATR/CHK1i branch. That branch is **live**, not
hypothetical: **all three DepMap CIC-DUX4 lines are SLFN11-LOW** (0.275 / 0.903 / 0.029 vs an Ewing median
of 6.512) — n = 3, **a direction only**, value-to-line order not re-verified by this lead, and see the
⚠ label caveat in §11a.

| Entry | Under SLFN11-negative |
|---|---|
| Magnesium; zinc **deficiency-correction**; the selenium/GPX4 persister arm | **No flip** — none of them was resting on the SLFN11 read |
| Zinc's **PARP1** arm; folate; selenium's **TXNRD1 → ribonucleotide-reductase** arm | **The adverse read STRENGTHENS** — under an HR lesion these feed the backup repair the tumour would then depend on |
| **NAD⁺ precursors** | **Strongest flip, and it worsens.** PARP-dependent backup repair is the likely load-bearing route under an HR/ARID1A lesion, so raising PARP substrate supply is more adverse under the negative branch, not less |
| **If D1 is true** | The repair-limited premise itself weakens and the effects become **less predictable, not safer** |

**Stated plainly: SLFN11 IHC has ≈ 0 EVSI for treatment selection (ADR-0021 — the clinical course already
bought that information), but it is NOT zero for this vector**, because several V2 entries change sign on
it. That is a genuine and, as far as this lead can tell, previously unrecorded asymmetry. It is **not** a
testing recommendation.

---

## 5. Antioxidant Protocol — reconciled

Full specialist output: `simulation-output/v2-compiler-protection/v6/antioxidant-protocol.md`.

**ROS sources in the TME**, as published mechanism: mitochondrial superoxide leak under high
transcriptional/metabolic load; **NOX2**-derived superoxide and H₂O₂ from activated macrophages and
neutrophils; hypoxia–reoxygenation cycling via xanthine oxidase. All `Mechanistic`; **none measured in
this tumour class.**

**Endogenous system vs dietary supply — the distinction that disposes of most of this layer.** SOD1/2,
CAT, GPX1–4 and TXNRD1 are **enzymes**, not scavengers; diet supplies their cofactors (Se, Zn, Cu, Mn) and
nothing more. The **NFE2L2/KEAP1** axis is the regulator — and **NRF2 induction is the dominant in-vivo
action of most dietary "antioxidants"** (curcumin, EGCG, sulforaphane). That matters because **NRF2
activation is tumour-protective**, promotes **BACH1** stabilisation and confers ferroptosis resistance
(PMID **29731393**; PMID **31257023**; PMID **31257027**). **So the dietary compounds V1 and V3 like for
other mechanisms are, on their best-documented in-vivo action, working for the tumour in V2's terms.**
This is the cleanest statement this vector can make and it is a negative one.

### 5a. The three evidence classes, kept strictly apart

| Class | What it supports | What it does NOT support |
|---|---|---|
| **(a) Dietary pattern / whole food** (epidemiological) | A small, consistent association: EPIC **HR 0.97 per 200 g/day** (PMID **20371762**) | Any single-molecule mechanism; any effect on an existing tumour |
| **(b) Cofactor sufficiency in the DEFICIENT** | The clearest class. Selenium's benefit was **confined to men with low baseline selenium** (PMID **12699469**, PMID **24563519**) | Anything about a replete person |
| **(c) High-dose supplementation in the REPLETE** | **Nothing. It is §8.** Pooled: no mortality benefit (PMID **22419320**); USPSTF found insufficient/no benefit and named the β-carotene harm (PMID **35727272**) | — |

**The failure condition my definition names is avoided by construction: this output's net recommendation
on antioxidant supplementation is NEGATIVE, not cautious-positive.**

### 5b. ROS-dependence of the three agents — stated precisely, not asserted as a class

This is where Era-A V2 was loosest, and the correction matters because it changes which worry is real.

| Agent | Is cytotoxicity ROS-dependent? | What the literature actually shows |
|---|---|---|
| **Doxorubicin** | **Contested — not asserted here.** | The one direct antagonism dataset, **vitamin C with antineoplastics (PMID 18829561)**, was in **leukaemia/lymphoma** models and ran through **preserved mitochondrial membrane potential**, not through ROS. ⚠ **And that is the sharpest form of the tension in this phenotype**, because `CASE-BASELINE.md` §4 infers **intact mitochondrial apoptotic priming** from the complete response — the exact thing that dataset reports being preserved |
| **Etoposide** | **No.** A **TOP2** poison. | **No antioxidant × etoposide efficacy study was found in PubMed.** Named as a search, not an absence (§15) |
| **Ifosfamide** | **No — direct alkylation.** | The real alkylator-resistance axis is **GSH/GST conjugation** (PMID **8555414**, PMID **9118472**), which is a *glutathione-supply* question, not a radical-scavenging one. **No antioxidant × ifosfamide efficacy study exists.** ⚠ The Era-A V2 line *"alkylation-primary, therefore lower concern"* is **half right on mechanism and unsupported as a safety claim** — the GSH route is a different and live mechanism it never considered |

> **The lead-level conflict flag my definition requires** (*"flag the conflict at lead level rather than
> quietly downgrading the entry"*): **entries 9 and 4 of §3 conflict with the backbone's documented
> pharmacology and are NOT downgraded for it — they are ranked where they are on their own evidence, and
> the conflict is recorded here.** For entry 9 (food-level C/E/carotenoids) the conflict is at
> supplement-level concentration, not food level. For entry 4 (selenium) the conflict is **GSH/GPX4
> supply**, which is the live alkylator-resistance axis and is **not** addressed by the ROS framing at all.

### 5c. The GPX4 / persister conflict — this vector's sharpest internal problem, examined for the first time

`CASE-BASELINE.md` §4 models the relapse-seeding compartment as a **slow-cycling, GPX4-dependent
drug-tolerant persister reservoir**. On that model **a lipophilic antioxidant that spares lipid
peroxidation is working for the reservoir.**

- **α-tocopherol is the principal lipoprotein cargo protecting tumours from ferroptosis** (PMID
  **40500442**, *Nature* 2025). **FSP1/CoQ10 runs parallel to GPX4** (PMID **31634900**).
- So **isolated lipophilic antioxidants are the closest mechanistic match to the reservoir's own escape
  route** of anything in this vector.
- ⚠ **Real in mechanism, NOT demonstrated in dietary exposure.** No study links dietary or supplemental
  α-tocopherol to tumour ferroptosis sensitivity in humans.
- ⚠ **All GPX4 numbers are Ewing-proxy P1** — 27/27 Ewing **CRISPR** lines, **CIC-DUX4 n = 0 in the
  CRISPR matrix**, now a **two-resource** finding (§11a).

**Confidence 0.60 that the mechanism is correctly described; 0.15 that any achievable dietary exposure
moves it.** Carried forward as **FH-1**.

---

## 6. DNA Repair Support — reconciled, and the registered conflict

Full specialist output: `simulation-output/v2-compiler-protection/v6/dna-repair-support.md`.
Per-cofactor content is in §3 rows 4 and 6–10 and is not duplicated. Two things belong at lead level.

### 6a. `L-NAD-feed` — a conflict, stated as a conflict and NOT resolved

- **The register says:** NAD⁺ salvage is load-bearing in the round-cell family, so **raising precursor
  supply is the wrong direction for the tumour arm** (GDSC 8.5 daporinad: round-cell median IC50
  **2.14 nM vs 70.8 nM** pan-cancer, **two independently screened arms**, adequacy gate `K-B0` passed
  first).
- **This vector's own entry says:** raising precursor supply supports normal-tissue repair.
- **Both are stated. Neither is resolved, and the conflict is not quietly settled in V2's favour.**
- ⚠ **A correction to this lane's own brief, found by reading the register rather than quoting it:** the
  brief cited **night 7 at 0.80**. The register's **latest** row is **night 8 at 0.65, `EXPLORING`**, cut
  down because ~40% of the effect is **general sensitivity of round-cell lines**. **Both are reported; the
  current value is 0.65.**
- **What the row measures is a NAMPT-inhibitor screen in cell lines, not a supplement** — the inference
  from "inhibiting NAD⁺ synthesis kills these lines" to "feeding NAD⁺ precursors helps them" is a
  **direction, not a demonstration**.
- **Bounds carried from the register, not recomputed:** 21/21 GDSC1 lines are **Ewing**; **TE441T is the
  least sensitive line in its arm** (n = 1, a direction only, **and see the contested-label warning in
  §11a**); **DepMap 24Q4 *NAMPT* CRISPR disagrees** (−0.394 vs −0.292, p = 0.295) and is an **Ewing-proxy**
  number with **CIC n = 0**.
- **Independent literature cuts both ways:** vitamin B3 derivatives **supported pancreatic cancer survival
  and chemoresistance** in mouse models (PMID **41724424**).
- ⚠ **A defect in this lane's OWN specialist output, caught at lead level and corrected here:** PMID
  **39128506** was reported as *"nicotinamide riboside enhanced paclitaxel's anticancer effect."* Fetched
  live, it is *"Nicotinamide riboside activates SIRT3 to prevent paclitaxel-induced **peripheral
  neuropathy**"* (*Toxicol Appl Pharmacol* 2024) — **a neuroprotection paper, not an anticancer-efficacy
  paper.** The claim is **retracted from this summary, not corrected**, because the identifier is right
  and the claim is simply not in it. **This is exactly night 15's defect class #14** (right identifier,
  claim not supported) and it shows the class is generated live, not only inherited from Era A.
- **Dropped on scope grounds:** Era-A's "post-ifosfamide NAD⁺ repletion window" — it times an intervention
  to a treatment window (`SCOPE.md` boundary 4).
- **Not restated as live:** the `KILLED` rows `L-NAD-cd38` and `L-NAD-timeout`.
- **Trial status, verified live 2026-12-27** via ClinicalTrials.gov API v2: nicotinamide riboside → **0
  studies** in sarcoma; nicotinamide mononucleotide → **0**; selenium → **0**; N-acetylcysteine → **1**,
  `NCT02094625`, **COMPLETED**, and it is *cisplatin-induced hearing loss*, not an efficacy study. **Status
  is perishable; re-verify before reuse.**

### 6b. The Ku70/Ku80 zinc claim is withdrawn

The Era-A V2 corpus and the `sarcoma-vector-context v2` skill both state that **zinc is required for
Ku70/Ku80 (XRCC6/XRCC5)**. **No supporting source was found**, and the claim is **dropped, not
re-tiered.** The zinc entry in §3 therefore rests on **p53's structural metal-ion requirement** (PMID
**8467489**) and **PARP1 zinc-status sensitivity** (PMID **33645215**) only. ⚠ **The skill file still
carries the unsupported claim and I did not edit `.claude/`** — reported in §1e's neighbourhood and in the
register proposal.

---

## 7. Anti-Inflammatory Protocol — reconciled

Full specialist output: `simulation-output/v2-compiler-protection/v6/anti-inflammatory-protocol.md`.
The mRNA fold-in is §2 (`UNEXAMINED`). Entries are §3 rows 2, 3 and 5.

**M1/M2:** carried as `Mechanistic`, 0.60, **and the dichotomy itself is superseded** in the current
literature (PMID **42982366**, 2026). **No single-cell macrophage data exist for the index phenotype.**
Ewing TAM density as a prognostic marker is **unresolved — two small cohorts disagree** (PMID **21771572**
poor prognosis; PMID **41896958**).

**SPMs:** `Mechanistic`, **0.30, with contested measurement.** A 2026 critical review doubts SPMs are
endogenous mediators at all (PMID **42665162**); a validated-method paper finds formation real but
**stimulus-dependent and absent in whole blood** (PMID **42264331**). **"Fish oil raises plasma SPMs" is
NOT carried as established.**

**Systemic-inflammation modifier (NLR / mGPS)**, from `host-biology-modifier-layer.md`: carried **as that
layer states it — it conditions and annotates and never overrides real-data vector evidence, and it is not
a fifth vector.** Ewing-specific adult cohort: **GPS OS HR 2.67 per level** (PMID **42820668**).
⚠ **A defect found in that layer, reported not fixed:** it cites **Routy 2018 as PMID 29209380**, which
resolves to *"Health Care Utilization and Expenditures of Patients with Diabetes Comorbid with
Depression"* (*Psychiatry Investig* 2017). **The correct identifier is PMID 29097494** (*Science* 2018),
verified live. The same layer's **PMC6133428 → PMID 30200120** resolves correctly and **closes an open
`[VERIFY]`** there.

### 7a. The inflammation-state lens, per entry (ADR-0006)

**Lowering inflammation is not the same as improving anti-tumour immunity.** The lens is anchored by two
anthracycline-efficacy arms that an anti-inflammatory strategy could blunt: **P2RX7 → NLRP3 → IL-1β in
dendritic cells** (PMID **19767732**) and **TLR4** (PMID **17704786**). ⚠ **Both are mouse findings with
only a breast-cancer human association** — they are not established in sarcoma and are not stated as such.

| Entry | State 1 tumour-promoting | State 2 anti-tumour activation | State 3 treatment toxicity |
|---|---|---|---|
| **Omega-3** | probably ↓ | **unmeasured** | probably ↓ |
| **Curcumin** | plausibly ↓ | **plausibly ↓ — the adverse direction**; a TLR4 effect cannot be excluded and no source was found either way | plausibly ↓ |
| **EGCG** | — | — | **dominated by the interaction class (§7b), not by the lens** |
| **Quercetin** | **no mechanism-level case at food intake** (0.052 µM) | — | — |

**Driver-contingent tumour-cell effects, checked not assumed:** **DUX4 fusions blunt the IFN-γ/STAT1 arm**
(PMID **37092726**; PMID **41299516**) and **EWS-FLI1 impairs TNF-induced NF-κB transcription** (PMID
**20691659**). So the inflammatory wiring of the tumour cell itself **differs by branch** — these entries
are fusion-agnostic in exposure and **driver-contingent in tumour-cell response.**

### 7b. ⚠ YES — V2's interaction map has the polyphenol exposure-DROP blind spot. Three ways.

**The answer to the cross-lane question is affirmative, and it is worse than a one-off.**

1. **Direction.** The Era-A V2 interaction map screens polyphenols **only** for CYP3A4 / P-gp inhibition
   leading to **raised** exposure. The lowering direction has no slot.
2. **The checklist itself.** The `sarcoma-chemo-interactions` skill has **no axis for intestinal OATP
   uptake inhibition and none for direct chemical reactivity.** That is a `.claude/` skill file; **not
   edited** (§1e).
3. **It is a pattern, not a single paper.** Beyond PMID **43009441** (green tea extract → pazopanib
   AUC₀₋t GMR **0.53**, Cmax **0.44**, re-read at source and matching the register row): green tea extract
   also lowered **raloxifene** (AUC ≈ 0.60, PMID **37639334**), **lisinopril** (AUC GMR **0.337**, PMID
   **33048477**) and **atorvastatin** (PMID **31997084**, *Eur J Drug Metab Pharmacokinet* 2020, re-fetched live by this lead); and
   **orange and apple juice cut aliskiren AUC by 62–63%** (PMID **21204914**). The common mechanism
   points to **intestinal OATP1A2/2B1 inhibition**.

**The register's bound holds for the IV backbone — but not completely, and the gaps are nameable:**

- **Oral formulations exist in this disease.** **Oral etoposide is used in relapsed Ewing sarcoma** (PMID
  **39713774**). Whether etoposide or cyclophosphamide are OATP substrates is **`UNEXAMINED`**.
- **Hepatic OATP1B uptake runs the OPPOSITE way** — inhibiting it would *raise* plasma exposure (PMID
  **27777271**, doxorubicin).
- **Direct chemical antagonism is a separate, demonstrated class**: EGCG with bortezomib (PMID
  **19190249**) — but that is boronic-acid chemistry **none of the backbone agents share**.
- **Human data on the backbone: still none.** **V1's standing finding holds for V2's candidate set too,
  and this lead tested it rather than assuming it: after six runs there is no human study of ANY V2
  candidate compound with ANY of the five VDC/IE backbone agents.** Every entry in V2's interaction map is
  class-benchmark data, a non-chemotherapy probe, or rodent oral-route data the IV backbone does not use.
  **The nearest things that exist are not substitutes:** a murine **sarcoma-180** study with cisplatin/5-FU
  (PMID **41974524**) and **SWOG S0221** in breast cancer (PMID **31855498**; antioxidant use during
  chemotherapy, **adjHR 1.41, P = .06 — NOT significant**, and this lead corrected the specialist's
  initial over-strong reading of it).

---

## 8. Harms / Null Trials — the `DO NOT RECOMMEND` register

**Mandatory section. These are load-bearing counter-examples under `SCOPE.md`, not boilerplate.** Every
identifier below was fetched from NCBI **live on 2026-12-27** by this lead, independently of the
specialist that first cited it. Trial doses appear in prose, as what each trial administered.

| Trial / literature | Population | What was randomized | Outcome | Tier |
|---|---|---|---|---|
| **ATBC** — PMID **8127329**, *NEJM* 1994 | **29,133 male smokers** | β-carotene 20 mg/day; α-tocopherol 50 mg/day | **β-carotene arm: lung cancer +18% (95% CI 3–36%), total mortality +8%.** α-tocopherol: **no effect** on lung cancer (−2%, CI −14 to +12%) | `Established` |
| **CARET** — PMID **8602180**, *NEJM* 1996 | **18,314 smokers and asbestos-exposed workers** | β-carotene 30 mg/day **+ retinyl palmitate** | **Lung cancer RR 1.28 (1.04–1.57); all-cause death RR 1.17. The trial was stopped early.** | `Established` |
| **SELECT** — PMID **19066370** (*JAMA* 2009) and **21990298** (*JAMA* 2011), `NCT00006392` | **35,533 men** | Vitamin E 400 IU/day; selenium 200 µg/day | **Vitamin E: prostate cancer HR 1.17 (99% CI 1.004–1.36) — harm, reported on EXTENDED follow-up after the initial null.** Selenium: **null** (HR 1.09, n.s.) | `Established` |
| **Selenium's narrow window** — PMID **14519754** (NPC, *JNCI* 2003); **12699469**; **24563519**; Cochrane **29376219** | Varies | Selenium 200 µg/day | **Squamous-cell carcinoma HR 1.25**; benefit **confined to low baseline selenium**; **harm appears at high baseline status**; Cochrane: **no cancer prevention from supplements** | `Established` |
| **Pooled supplement meta-analyses** — Cochrane **22419320**; USPSTF **35727272** | Healthy and diseased | Mixed antioxidant supplements | **No mortality benefit**; USPSTF finds insufficient or no benefit and **names the β-carotene harm** | `Established` |
| **Antioxidants during cytotoxic therapy** — **18829561**; head-and-neck RCTs **15812073**, **16027437**; **31855498** (SWOG S0221) | Cell lines; head-and-neck RT; breast chemo | Vitamin C with antineoplastics; α-tocopherol during RT; self-reported supplement use | Vitamin C **antagonised** cytotoxicity *in vitro*; the head-and-neck trials are the canonical during-radiotherapy harm signal; SWOG S0221 **adjHR 1.41, P = .06 — not significant** and must not be quoted as significant | `Preclinical-Cell` / `Clinical-Trial` |
| **The NAC / antioxidant-metastasis literature** — **24477002** (Sayin, *Sci Transl Med* 2014); **26446958** (Le Gal, *Sci Transl Med* 2015); **31257027** + **31257023** (BACH1, *Cell* 2019); **36774779** (*Redox Biol* 2023); **35892873** (*Cancers* 2022) | Mouse models | NAC, vitamin E, vitamins C and A | **Antioxidants accelerate lung-cancer progression** (Sayin); **increase melanoma metastasis** (Le Gal); the mechanism converges on **BACH1 stabilisation downstream of NRF2**; ROS-lowering doses of vitamins C and A **accelerate melanoma metastasis** | `Preclinical-Animal` |
| **Counter-signals, reported rather than suppressed** | Mouse | — | **NRF2 *deficiency* also promotes melanoma growth and lung metastasis** (PMID **29721548**) — so the axis is **not monotonic**, which is itself a reason to distrust any dose-directional recommendation | `Preclinical-Animal` |

> ⚠ **A citation-attribution error in the project's own skill files, which every agent loads.**
> `sarcoma-vector-context` (V2 section), `sarcoma-pre-output-check` (A6) and `sarcoma-orchestrator-intake`
> (line 88) all describe **Sayin 2014 (PMID 24477002)** as a **mouse MELANOMA METASTASIS** paper. Read
> live, its title is *"Antioxidants accelerate lung cancer **progression** in mice"* — the
> melanoma-**metastasis** work is **Le Gal 2015, PMID 26446958**. **The harm signal is real and both
> papers exist; the attribution is wrong, in three files.** Reported, **not edited** (`.claude/`).

**`DO NOT RECOMMEND`, stated as the literature states it and not softened:** isolated high-dose
**β-carotene**; **vitamin A / retinyl palmitate** in combination with it; **vitamin E** supplementation in
replete people; **selenium** supplementation in people who are **not** selenium-deficient; **NAC** and
glutathione-raising supplements as a cancer strategy; **stacked multi-antioxidant supplement regimens**;
and **antioxidant supplementation concurrent with radiotherapy**. ⚠ **No "natural = safe" framing**: every
entry above is a naturally occurring micronutrient.

**What these trials do NOT establish, stated because it is the most over-claimed part of this literature:**
**none of them establishes the mechanism of its own harm.** ATBC and SELECT are outcome trials; the
BACH1/NRF2 account is a **mouse** mechanism proposed afterwards and is not demonstrated to be the one that
operated in those trials. Confidence **0.95** that the harm is real; **0.35** that BACH1/NRF2 explains it.

---

## 9. Era-A citation re-verification — V2 is the THIRD independent tier, and its defect MODE differs

**Mandate: the Era-A citation base is not assumed sound.** V1 found thirteen defects, V4 ten. **V2's tier
had never been checked.** It was checked tonight by all three specialists plus this lead, and the result
is informative in a way neither a high nor a low count alone would have been.

### 9a. The count

**Seventeen defective citations across the three Era-A V2 specialist files.** But the distribution is the
finding:

| Defect class | V2 count | Identifiers / sources |
|---|---|---|
| **(i) Identifier resolves to an UNRELATED paper** | **2** | **22009905** (cited as "Cook et al., *JAMA* 2011" in `antioxidant-protocol.md`; resolves to *"Posterior cervical spine arthrodesis incorporating C2 laminar screw fixation"*, *Orthop Surg* 2010) · **8422923** (cited as Hainaut & Milner in `dna-repair-support.md`; resolves to an *Arabidopsis* ascorbate-peroxidase gene paper, *FEBS Lett* 1993 — **correct identifier is 8467489**) |
| **(ii) Identifier real but RETRACTED, and cited for a claim it does not make** | **1** | **23432189** (PREDIMED, *NEJM* 2013, in `anti-inflammatory-protocol.md`). PubMed `pubtype` includes **`Retracted Publication`**, verified live; the corrected republication is **29897866** (`Corrected and Republished Article`). **And the claim it is cited for — reduced cancer incidence — is not in it**; that result is the breast-cancer-only **26365989** (*JAMA Intern Med* 2015) |
| **(iii) Right identifier, WRONG claim attached** | **1** | **21990298** (the SELECT **vitamin E** paper) cited for a **selenium** claim; the selenium result is **19066370** |
| **(iv) Named source with NO resolvable identifier** | **11** | `antioxidant-protocol.md`: "Hickey 2008" (**0 PubMed records** on author+title), "Janelle 2020", "Abdelhamid 2020". `dna-repair-support.md`: "Giovannucci & Chan, *JAMA* 2007" (**no match**; the finding is Cole 2007, **17551129**, `NCT00272324`), **"WORLD trial" — no such trial found**, "Duthie et al." (bare name, ≥4 matching papers), "NIH ODS fact sheet", "DrugBank". `anti-inflammatory-protocol.md`: "Orlowski & Baldwin, ***Science*** 2002" (**wrong journal** — it is *Trends Mol Med*, **12127724**), "Serhan, *Nat Rev Immunol*, multiple landmark papers", "Haas et al., radiobiology literature" (**0 PubMed records**, and the resolvin–radiation-lung claim itself was not found), "DrugBank; FDA omega-3 monograph" |
| **(v) Claim-level defects — right identifier, claim not supported** (night 15's class #14) | **≥ 6**, listed in 9b | — |

**Of the ~14 identifier-bearing citations across the three files, 4 are defective (29%) — and a further
11 references carry no identifier at all.**

> ### 9b. The significant finding: V2 fails differently, and a grep would miss most of it
>
> **V1's thirteen and V4's ten were predominantly WRONG IDENTIFIERS.** V2's dominant failure mode is
> **MISSING identifiers** — eleven named sources with no PMID, DOI or NCT at all — and **claim-level
> drift**, where the identifier is right and the claim is not in it. **Neither class is findable by a grep
> for identifiers that fail to resolve**, which is how the first two tiers were audited.
>
> **So this is a third independent tier and it does NOT simply replicate the first two. The correct
> conclusion is stronger than "the defect rate is comparable": the Era-A citation base is unsound in at
> least two distinct modes, and the audit method that found the first mode is blind to the second.**
> Confidence **0.90**.
>
> **Claim-level defects found tonight (class v):**
> - ATBC's α-tocopherol arm described as a *"non-significant reduction"* in lung cancer. **It was null**
>   (−2%, CI −14 to +12%) — a direction asserted where the trial reports none.
> - *"Selenium 200 µg/day above the 400 µg/day UL"* — **internally self-contradictory.**
> - The Sayin **"Nrf2-VEGF"** mechanism — **not in the abstract.**
> - **Zinc is required for Ku70/Ku80** — **no source found; withdrawn** (§6b).
> - **"100–200 NAD⁺ molecules consumed per damage event"** and **"post-alkylator NAD⁺ depletion is
>   documented"** — **unsourced numbers.**
> - **Ifosfamide → renal magnesium wasting** — **overstated**, in the Era-A file *and in this lane's own
>   briefing prompt* (§3 row 6). **This is the closest V2 analogue of V1's defect #14 (berberine's
>   "~1%" being 0.68% in RATS, PMID 21637946, verified live tonight): the right drug class, the wrong
>   drug.**
> - **PMID 39128506**, generated **tonight** by this lane's own DNA-repair specialist rather than
>   inherited (§6a) — which demonstrates the class is **live, not merely historical.**
> - **11 further unsourced numeric claims** logged in `v6/anti-inflammatory-protocol.md`.
>
> ⚠ **Also found, OUTSIDE V2's own files and reported not fixed:** `host-biology-modifier-layer.md` cites
> **Routy 2018 as PMID 29209380**, which resolves to a **diabetes-and-depression** paper (§7); and
> `findings-ranking.md` **line 196** carries a person-directed Era-A residue (*"absent from the regimen"*).

### 9c. What was NOT done, deliberately

**No Era-A file's citations were fixed.** ADR-0025 §1: defects are **recorded, not silently repaired**.
The only edit made to any Era-A V2 file tonight is the **warning banner** described in §12.
**There are ZERO fabricated identifiers in the Era-A V2 tier** — every identifier present either resolves
or resolves to the wrong paper. That is worth stating as the one clean result.

---

## 10. In-silico work done tonight — a declared GDSC2 feasibility inventory

**Standing mandate item 3** says push a forward hypothesis as far as in-silico work can go rather than
parking it at "this needs a lab check". Three of this vector's four forward hypotheses turn on
**ferroptosis / lipid-peroxidation sensitivity**, so the first question is whether any public
pharmacogenomic resource screens the agents that would test them.

**Decision taken, and then superseded by a coordinator ruling — both recorded.** My first decision was
**not** to create a sim directory: the coordinator owns the GDSC2 cache (`sims/41-*`) and had asked to be
told before any run, and no answer was obtainable. The conservative reversible option I took was a
**read-only, estimator-free inventory** of the already-cached file, writing nothing into `sims/`, plus a
fully pre-registered design (FH-5). **The coordinator then ruled — correctly, and I accepted it — that a
script reading a real dataset is not scratch and does not belong under `handoff/` (CLAUDE.md §9), and that
no number may be cited from a script that stays there.** Because this summary **does** cite its numbers, it
was promoted to a full sim with the apparatus ADR-0030/0031/0027 require.

**Sim 42 — `sims/42-gdsc2-v2-assay-inventory/`** (`gdsc2_v2_inventory.py`, `MANIFEST.md`, `RESULTS.md`,
`inventory-stdout.txt`, `entities.txt`, `grounding.tsv`, row in `sims/00-INDEX.md`). **Declared in the
docstring before any value was read** (ADR-0030): **estimator — none** (no aggregation, no contrast, no fold change, **no
pseudocount**, and **no `LN_IC50`, `AUC` or `Z_SCORE` value is read or reported**); **thresholds — none**
(the only operation is substring matching against a keyword list fixed in the docstring); **cohort rule —
none applied**, deliberately, because GDSC's `TCGA_DESC` labels **A673, a canonical Ewing line,
`UNCLASSIFIED`** and is not a usable cohort field; **detection floor — not applicable**; **adequacy gate,
evaluated FIRST** — the file must expose `DRUG_NAME`, `PATHWAY_NAME`, `SANGER_MODEL_ID` or the inventory is
reported `BLOCKED`.

**Assay named (ADR-0031):** GDSC2 fitted dose response, bulk release 8.5,
`GDSC2_fitted_dose_response_27Oct23.xlsx`, **sha256 `f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560`,
recomputed in session by this lane (21,330,376 B) independently of the Sim 41 lane that downloaded it, and
matching** — a second independent recomputation, **not copied from a landing page** (ADR-0027). **`n` below
is "distinct models screened against that drug IN GDSC2" and is joined to nothing.**

**Adequacy gate PASSED:** 242,036 rows · **286 unique drugs** · **969 unique models**.

| Class probed | Result |
|---|---|
| **Ferroptosis inducers / inhibitors** — `RSL3`, `ML162`, `ML210`, `erastin`, `ferrostatin`, `liproxstatin`, `FIN56` | ⚠ **ABSENT — 0 of 7.** **GDSC2 contains no ferroptosis agent at all.** |
| **VDC/IE backbone** — doxorubicin, etoposide, ifosfamide, cyclophosphamide, vincristine | ⚠ **1 of 5.** Only **cyclophosphamide** (n = 957, `DNA replication`). **Doxorubicin, etoposide, ifosfamide and vincristine are ABSENT from GDSC2.** |
| **Redox / ROS agents** | **1 of 6** — **Elesclomol** only (n = 225, classed `Protein stability and degradation`, not redox). |
| **NAD axis** | **Daporinad** (n = 595, `Metabolism`) — the `L-NAD-feed` row's own source. |
| **PARP inhibitors** | **5 of 5 present**, all in `Genome integrity`: olaparib 967 · talazoparib 956 · rucaparib 948 · veliparib 949 · niraparib 894. |

### Two findings, neither of which is a result about biology

1. ⚠ **FH-1 and FH-2 are NOT runnable in GDSC2 — and this is a named BLOCK, not an absence** (ADR-0026).
   **Searched and found absent:** GDSC2 release 8.5 (all 286 drugs enumerated; 0/7 ferroptosis keywords).
   **Named blocks carried from the coordinator, not re-derived:** `www.cancerrxgene.org/api/...` → **HTTP
   410**; **PharmacoDB** → *"Under Maintenance"*; **DepMap PRISM and CTRP absent from all 73 files of the
   24Q4 Public figshare article 27993248**; **PRISM JS-bot-gated for an eighth night.** **NOT searched:**
   LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID ORCS, GEO custom screens, bioRxiv. **"No public dataset
   contains a ferroptosis screen" is NOT what this says.**
2. ⚠ **Only one of the five backbone agents is in GDSC2 at all — and it is a PRODRUG a plate cannot
   activate.** Cyclophosphamide needs hepatic CYP oxidation. **This corroborates register row
   `L-V4-FHV1`'s ifosfamide stall from an independent resource and generalises it:** the stall is not an
   ifosfamide-search failure, it is **structural to cell-line pharmacology**, and it now covers **four of
   five backbone agents for a different reason — they are simply not screened.** **Confidence 0.95** (it
   is an enumeration of a file, not an inference). **It carries no evidence tier: it is a provenance
   finding about a resource, not a claim about this disease, and nothing can be acted on from it.**

---

## 11. Method constraints applied, and cohort provenance

### 11a. Three constraints that bind what V2 may write, carried not re-derived

1. ⚠ **One third of the CIC-DUX4 branch sat under a CONTESTED disease label — now DISCHARGED, which is
   weaker than RESOLVED.** DepMap 24Q4 `Model.csv` labels `ACH-000772` / **TE441T** / RRID `CVCL_1754` /
   ATCC `CRL-7767` as **`CIC-DUX4 Sarcoma`**; **Cellosaurus labels the same RRID as Rhabdomyosarcoma**
   (read live from `api.cellosaurus.org`, 2026-12-27). **Sim 41 addendum 3 then executed the conflict's
   own pre-registered discharge criterion** (`K-41-F1`): DepMap's **filtered fusion table does record**
   `ACH-000772` → `CIC--DUX4` (JR 9, SF 20). **So it discharges in DepMap's favour — but the check sits
   inside DepMap's own data and is therefore not independent of it, and Cellosaurus has not been shown
   wrong.** V2 carries it as **discharged, not resolved**, on the **SLFN11-low read in §4a** and the
   **TE441T daporinad bound in §6a**.
   ⚠ **The by-product matters more to V2 than the discharge does, and it cuts against this vector's own
   premise.** That same filtered table has **NO CIC call for `ACH-002795` / NCC-CDS1-X1-C1**, a line **PMID
   31898195** founds as **patient-derived CIC-DUX4**. **So a filtered short-read fusion table demonstrably
   misses a real CIC::DUX4 junction inside this very branch**, exactly as **PMID 24950227** predicts.
   **Consequence applied, not noted: nowhere in this summary is an absent fusion call read as evidence of
   fusion absence — in a cell line or in the index phenotype.** Read a positive call as support and a
   negative as very nearly nothing. This **raises** the weight on D1 relative to any reading that treats
   the index phenotype's fusion-negative report as informative, and it is a further reason §0 point 2
   calls V2's *rationale* driver-contingent rather than settled.
2. ⚠ **`L-D1-CRISPR-N0` is now a TWO-RESOURCE finding.** Cell Model Passport **`SIDM01173`** (Sanger /
   Project Score) returns verbatim `"crispr_ko_available": false` for TE-441-T; the other two CIC lines
   (`CVCL_YL54`, `CVCL_YL55`) are cross-referenced to **DepMap and Wikidata only**. **So every CRISPR
   number in V2's scope — DNA-repair gene dependencies and the `GPX4` 27/27 figure above all — is an
   Ewing-proxy P1 number, on two resources rather than one.** Where this summary cites a repair-gene or
   `GPX4` dependency, it carries that caveat inline.
3. ⚠ **The Ewing comparator shrinks at every resource boundary.** Of 51 lines DepMap labels *Ewing
   Sarcoma*: **24 expression · 27 CRISPR · only 17 BOTH · 17 with neither** (ADR-0031). Night 16 adds a
   third column: **DepMap-expression ∩ GDSC2-palbociclib = 6 of 24.** **A claim's real `n` is whatever
   survives the last join.** **V2 reports no two-resource join in this summary and therefore owes no
   `n_both`** — and Sim 42's inventory is deliberately single-assay so that it owes none either; **had it
   needed one it would have reported it and stopped, not lowered a bar** (Sim 41's `K-41-E0` failed at
   `n_both = 6` against a declared 8 and **was not lowered**) — the §10 inventory is deliberately single-assay for exactly this reason. Where V2 *quotes*
   another lane's joined number (`GPX4` 27/27 CRISPR ↔ CD99-high expression), **it quotes it as a tagged
   join, not as a finding** (`protocol-v5` carries it `[VERIFY]` on two independent grounds).

### 11b. ADR-0029 — "fusion-agnostic" checked, not assumed

**V2's mechanisms are fusion-agnostic** (host redox, host inflammation, micronutrient cofactor supply —
none is driver-dependent, and `CASE-BASELINE.md` §5a keeps fusion-agnostic evidence at **full weight**).
**V2's rationale is driver-contingent** (§0 point 2). And **two tumour-cell inflammatory findings are
branch-specific and were checked**: DUX4 fusions blunt the **IFN-γ/STAT1** arm (PMID **37092726**, PMID
**41299516**) and EWS-FLI1 impairs **TNF-induced NF-κB** transcription (PMID **20691659**) — so the same
anti-inflammatory exposure meets **different tumour-cell wiring on the D1 and D4 branches.** Not assumed.

---

## 12. Person-directed Era-A content — what I found and what I did

**All six Era-A files in `simulation-output/v2-compiler-protection/` are person-directed, and NONE carried
a warning.** Night 15 extended warnings from three files to eight; **no V2 file was among the eight.**

Per the standing instruction — *report it; do not edit a warning in yourself unless the file has none at
all, in which case add only the banner and change nothing below it* — **all six had none at all, so I added
only the banner**: `antioxidant-protocol.md`, `dna-repair-support.md`, `anti-inflammatory-protocol.md`,
`v2-summary.md`, `v2-summary-v2.md`, `v2-summary-v3.md`. **Nothing below any banner was edited, struck,
reordered or removed.** The banner names the `SCOPE.md` boundaries crossed (1, 2, 3 and 4 — all four), the
two factual corrections to the premise, and the superseding v6 file.

**What the content is, described rather than reproduced:** each file grades a **named individual's
self-administered regimen** (liposomal vitamin C, curcumin + piperine, thymoquinone / black-cumin oil,
vitamin D, honey, vegetable and fruit juices) compound by compound against therapy that person was
receiving, labels compounds **for that person**, and **times its central argument to that person's
anticipated alkylator exposure.** `v2-summary-v3.md` reaches a **"Verdict for this patient"** on liposomal
vitamin C. **None of it is reproduced here and none of it is updated.**

**Reported to the orchestrator, not acted on:** `findings-ranking.md` **line 196** carries a
person-directed Era-A residue (*"absent from the regimen"*). It is outside V2's directory and outside this
lead's write scope (two lanes must not collide in that file).

---

## 13. Cross-Vector Flags

**For V1 (tonight's other lane), V3, V4 and the orchestrator.**

1. ⚠ **The single most important cross-vector flag, and it is a NEGATIVE one.** **Curcumin, EGCG,
   quercetin and sulforaphane serve V1, V3, V4 and V2 — and in V2's terms their best-documented in-vivo
   action is working for the tumour.** Their dominant in-vivo mechanism is **NRF2 induction**, which is
   tumour-protective and promotes **BACH1** stabilisation and ferroptosis resistance (PMID **29731393**,
   PMID **31257023**, PMID **31257027**). **V1 and V3 may cite them for BRD4, HDAC or kinase mechanisms;
   neither may cite them for "antioxidant benefit", and V2 gives them no ranked entry.** Cross-vector
   preference downstream should **not** be read off the number of vectors a compound touches
   (`sarcoma-orchestrator-intake`: rank by total evidence weight, not vector count).
2. ⚠ **The ROS axis cuts both ways and the conflict is stated at lead level, not resolved by downgrading
   entries.** V2 wants ROS **lower** in progenitors; the backbone's efficacy in this phenotype is most
   plausibly explained by the tumour **failing to repair damage**; V1's bioavailability thread is about
   **raising** compound exposure. **Raising exposure of an NRF2-inducing polyphenol is the one combination
   that moves all three of those in the adverse direction at once.** Flagged for the orchestrator as a
   genuine inter-vector conflict.
3. **V2's interaction map HAS V1's polyphenol exposure-DROP blind spot** (§7b) — answered as asked, in the
   affirmative, with three independent demonstrations beyond PMID 43009441 and a named mechanism (OATP1A2/2B1).
   **Requested of whoever next edits `.claude/`: add "reduced absorption" and "direct chemical reactivity"
   as interaction axes to `sarcoma-chemo-interactions`.** Not edited by this lead.
4. **Zinc and selenium appear in V1 and V2 with OPPOSITE intent** — V2 as repair support, V1 as
   cell-cycle / apoptosis pressure. **Neither direction is compartment-selective on the available data, so
   neither lane may count them as a win.**
5. **Selenium is the supply side of `GPX4`.** The V1/V3 persister-reservoir hypotheses (`FH-10.2`) rest on
   that node. **Selenium repletion could support the persister dependency.** `GPX4` selectivity is already
   `[VERIFY]` on two grounds and the 27/27 figure is **Ewing-proxy, CIC `n = 0`, now two-resource.**
6. **Omega-3 is the substrate `GPX4` defends against** — the opposite-sign hypothesis (FH-2), relevant to
   V1's and V3's reservoir work.
7. **Thymoquinone:** the Era-A V2 file calls it a **CYP3A4 and CYP2C9** inhibitor. **V1's standing
   correction is CYP2C9 (IC50 0.5 µM), NOT CYP3A4 (25.2 µM) — a ~50× difference the Era-A files had
   backwards** (PMID 29989011). **Not resolved here; it is V1's lane.** `[VERIFY]`
8. **Folate / one-carbon metabolism overlaps V1's dNTP and cell-cycle ground**, and the NAD⁺ entries
   collide across both lanes (§6a).
9. **For V4:** V2's anti-inflammatory entries and V4's immune entries are **not additive and may be
   opposed** — see the inflammation-state lens (§7a) and the two anthracycline-efficacy arms (P2RX7/NLRP3,
   TLR4) that an anti-inflammatory strategy could blunt.

---

## 14. Forward Hypotheses

**Every falsifier below is stated BEFORE any computation**, and none of them has been computed. Per golden
rule 5 these are bold in hypothesis space and are **never dressed up as evidence**; per the two-lane rule
the scoring axes annotate them but never prune them.

### `[Forward Hypothesis] FH-1` — The reservoir hypothesis inverts this vector's own advice for lipophilic antioxidants

**Statement.** In a tumour whose relapse-seeding compartment is a **GPX4-dependent, slow-cycling persister
reservoir**, a **lipophilic** antioxidant that terminates lipid-peroxidation chain propagation is
**functionally a ferroptosis inhibitor**, and therefore **supports the reservoir** — the opposite of V2's
stated intent — while a **hydrophilic** antioxidant is not, because the reservoir's vulnerability is
specifically membrane lipid peroxidation. **The hydrophilic/lipophilic axis, not the "antioxidant" label,
is the one that predicts the sign of the effect.**

**Mechanistic basis.** GPX4 reduces phospholipid hydroperoxides using glutathione (PMID **29290465**);
**FSP1/CoQ10 acts in parallel** (PMID **31634900**); and **α-tocopherol is the principal lipoprotein cargo
protecting tumours from ferroptosis** (PMID **40500442**, *Nature* 2025). α-Tocopherol is a
chain-breaking **lipid-phase** radical scavenger — the same chemistry as ferrostatin-1. Tier:
`Preclinical-Cell` / `Preclinical-Animal` for the components; **`Theoretical` for the inversion itself.**
Confidence **0.60** in the mechanism as described, **0.15** that achievable dietary exposure moves it.

**Falsifier, stated first.** *If a ferroptosis-sensitivity readout in round-cell lines shows α-tocopherol
and a hydrophilic antioxidant (ascorbate at non-pharmacologic concentration) shifting sensitivity by
indistinguishable amounts, the hydrophilic/lipophilic axis is not the operative variable and FH-1 is
dead.* A second, independent falsifier: *if `GPX4` dependency in round-cell lines is no greater than
pan-cancer once per-line general sensitivity is residualised, the reservoir premise it rests on fails.*

**How far in-silico work got it tonight, and where it stopped.** **Sim 42 establishes that it is NOT
runnable in GDSC2** — 0 of 7 ferroptosis agents, out of 286 drugs enumerated. That is a **named block with
its search listed** (`sims/42-*/MANIFEST.md`), **not** an absence: PRISM and CTRP are blocked, and
LINCS_LDP, Cosmic-CLP, ChEMBL-Cells, BioGRID ORCS, GEO custom screens and bioRxiv were **not searched**.
**The next step is a search of those six, not a lab.** ⚠ Any `GPX4` dependency number used to test it will
be **Ewing-proxy P1 on two resources** (§11a).

### `[Forward Hypothesis] FH-2` — The opposite-sign hypothesis: omega-3 may SENSITISE the reservoir

**Statement.** Membrane enrichment with **EPA/DHA increases the polyunsaturated-phospholipid substrate pool
that GPX4 must detoxify**, so omega-3 supplementation may **sensitise** a GPX4-dependent persister
reservoir to ferroptosis rather than protect it — making omega-3 the **only** entry in this vector whose
V2-intended anti-inflammatory benefit and its reservoir effect point in the **same** (favourable) direction.

**Mechanistic basis.** In a cell-line study, **DHA lowered GPx-4, GPX4 knockdown enhanced DHA cytotoxicity,
and vitamin E reversed it** (PMID **17431126**) — all three legs of the hypothesis in one paper, in the
predicted direction. Tier: `Preclinical-Cell`. Confidence **0.35**. ⚠ **This is a hypothesis, not a reason
to take fish oil**, and nothing here is a recommendation to anyone.

**Falsifier, stated first.** *If membrane PUFA enrichment at an achievable dietary exposure does not
measurably change ferroptosis sensitivity in round-cell lines — or if it changes it in the protective
direction — FH-2 is dead.* **A pre-specified concentration-mismatch guard, declared now:** the DHA
concentrations in PMID 17431126 must be compared against measured human plasma/membrane EPA+DHA before any
transfer is claimed; **if the gap exceeds one order of magnitude the hypothesis is `Theoretical` only and
may not be carried further.**

**Why it has not been tested.** It requires a ferroptosis readout in round-cell lines, which Sim 42 shows
GDSC2 cannot supply, **and** a membrane-lipid perturbation arm, which no public pharmacogenomic resource
carries at all. **This one does need a wet-lab arm, and that is a finding rather than a shrug.**

### `[Forward Hypothesis] FH-V2.1` — A cofactor cannot relieve a brake, only a shortage

**Statement.** **A repair limit imposed by a BRAKE (SLFN11, or an HR/ARID1A lesion) is mechanistically
immune to micronutrient repletion, whereas a repair limit imposed by a SUBSTRATE SHORTAGE is not.** If that
is right, then V2's central tension is **narrower than it appears**: a cofactor intervention aimed at
normal progenitors cannot rescue a tumour whose limitation is a brake, and the two goals are **not** in
direct conflict for the cofactor entries specifically.

**Mechanistic basis.** SLFN11 blocks replication at stressed forks independently of nucleotide or metal-ion
availability; zinc, magnesium and folate act on enzyme conformation and nucleotide supply. Tier:
`Mechanistic`. Confidence **0.40** — and **this is the hypothesis on which this pass's main conceptual
contribution rests, so its weakness is the most consequential one in the output.**

**Falsifier, stated first.** *If zinc, magnesium or folate repletion measurably restores damage survival in
an SLFN11-high line but not in an SLFN11-null isogenic partner, the brake is cofactor-sensitive and
FH-V2.1 is dead.* The **isogenic SLFN11 pair is the whole design** — a correlation across unrelated lines
cannot test it, because general sensitivity confounds it (the `L-NAD-feed` row lost ~40% of its effect to
exactly that confound).

**⚠ It is carried as a hypothesis and NOT used to rank any entry in §3.** No entry's position depends on it.

### `[Forward Hypothesis] FH-4` — The missing interaction axis is absorption, not induction

**Statement.** The interaction class that matters for dietary compounds in this disease is **not** CYP3A4 /
P-gp inhibition raising exposure — the direction every model in this repository assumes — but **intestinal
OATP1A2/2B1 inhibition LOWERING absorption**, and it is therefore invisible to the screening checklist this
project uses.

**Mechanistic basis.** Four independent human PK studies in the same direction: green tea extract →
pazopanib **AUC₀₋t GMR 0.53, Cmax 0.44, t½ ratio 1.12** (PMID **43009441**); → raloxifene AUC ≈ 0.60 (PMID
**37639334**); → lisinopril AUC GMR **0.337** (PMID **33048477**); → atorvastatin (PMID **31997084**); and
orange/apple juice → aliskiren **AUC −62–63%** (PMID **21204914**), the canonical OATP2B1 demonstration.
**The near-unity t½ ratio points at reduced absorption, not induced clearance.** Tier: `Clinical-Trial`
(human PK) for the observations; **`Mechanistic` for the OATP attribution.** Confidence **0.85** that the
effect is real; **0.20** that it transfers to the VDC/IE backbone.

**Falsifier, stated first.** *If none of the five backbone agents is an OATP1A2/2B1 substrate and no oral
formulation of any of them is used in this disease, FH-4 cannot touch the backbone and is bounded to oral
targeted agents.* ⚠ **One leg of that falsifier is already known to fail: oral etoposide IS used in
relapsed Ewing sarcoma** (PMID **39713774**). Whether etoposide or cyclophosphamide are OATP substrates is
**`UNEXAMINED`** — and that is the single cheapest next check in this whole vector.

**The actionable research output** (not a clinical action): **add "reduced absorption" and "direct chemical
reactivity" as interaction axes to `sarcoma-chemo-interactions`.** Requested in §13; not edited here.

### `[Forward Hypothesis] FH-5` — pre-registered design, declared in full so nothing can be chosen after seeing data

**Statement.** *SLFN11* expression predicts PARP-inhibitor sensitivity across GDSC2, and the round-cell
branch sits where its **predicted** SLFN11 status says it should — which would give the §4 DDR read its
first independent, non-Pommier-resource corroboration. Tier if run: `Preclinical-Cell`. **Not run
tonight.**

**Why it is V2's and not V1's:** it tests the **repair axis** this vector is named for, and it bears
directly on §4a — the branch that opens if SLFN11 IHC is negative.

**Declared BEFORE any value is read** (ADR-0030), so that a later night executes rather than chooses:

| Free choice | Declared value |
|---|---|
| **Adequacy gate, evaluated FIRST** | `n_both` (models with **both** a GDSC2 `LN_IC50` for the drug **and** a DepMap expression value for *SLFN11*) **≥ 8 per drug**. ⚠ **If it fails, report it as declared and STOP. Do NOT lower the bar.** Sim 41's palbociclib gate failed at **`n_both` = 6 against a declared 8 and was not lowered**; Sim 42 shows the Ewing comparator shrinks at every resource boundary |
| **Estimator** | **Spearman rank correlation** of *SLFN11* log2(TPM+1) against `LN_IC50`, computed **per drug** across all GDSC2 models with both measurements; reported as the **median** of the five per-drug rho values, named as `median` |
| **Covariate, measured BEFORE removal** | Per-line general drug sensitivity (median `LN_IC50` across all 286 GDSC2 drugs), then a **partial Spearman on ranks**. **The confound is reported whether or not it is removed** |
| **Negative controls, fixed now** | Two non-DDR drug classes drawn from `PATHWAY_NAME`: `Cytoskeleton` and `Chromatin histone acetylation` |
| **Positive control, fixed now** | The **TOP1** class, for which *SLFN11* is `Established` (NCI-60 median **+0.6027**, `L-V4-FHV1`). **If the positive control does not reproduce, the run is void** |
| **Thresholds** | Significance **p < 0.05 uncorrected, with the absence of multiple-testing correction stated**, as `L-V4-FHV1` nights 10–11 were |
| **Detection floor** | *SLFN11* values at or below the DepMap expression floor are **reported as at-floor and retained**, never dropped; a result resting on at-floor values on **both** sides is declared not evaluable (night 15's disclosure SEVENTEEN) |
| **Pseudocount** | **None.** No ratio or fold change is computed. `log2((a+0.5)/(b+0.5))` is not used because no contrast of that form appears |
| **Cohort rule** | **No subtype cohort.** The pan-GDSC2 correlation is the primary analysis; the round-cell branch is reported **descriptively and per line**, with the **three CIC-DUX4 values given individually** where present (ADR-0029), and `TE441T`'s **discharged-not-resolved** label carried (§11a) |
| **Assay named** (ADR-0031) | GDSC2 fitted dose response release 8.5 × DepMap 24Q4 expression. **`n_both` reported per drug.** Any sentence of the form *"depends on X and is high in Y"* is forbidden without it |

**Falsifier, stated first.** *If the median per-drug rho across the five PARP inhibitors falls inside the
negative-control band, SLFN11 does not predict PARP-inhibitor sensitivity and FH-5 is dead.* **A second,
pre-stated bound:** GDSC2's round-cell representation is small and the branch's CIC lines may not be
screened at all — **in which case the result is an Ewing/P1 claim and must be written as one.**

---

## 15. Atypical-Case Notes — driver applicability, checked not assumed

| Entry class | Fusion-agnostic? | Note |
|---|---|---|
| **All ten §3 entries** (host redox, host inflammation, micronutrient cofactor supply) | **Fusion-agnostic in MECHANISM — checked.** `CASE-BASELINE.md` §5a keeps fusion-agnostic evidence at **full weight** | **None of these mechanisms is driver-dependent.** They apply to the fusion-unconfirmed ~5% subgroup exactly as to a fusion-confirmed case |
| **V2's RATIONALE** (prevent neighbouring progenitors acquiring *the same* lesion) | ⚠ **DRIVER-CONTINGENT** | The premise presumes a recurring translocation. **Under D3 (non-fusion CIC LOF), D4 (phenocopy) or D5 (orphan) — combined ≈ 0.56 — there may be no junction to prevent.** Flagged because it is easy to miss: the *mechanisms* are agnostic and the *point of applying them* is not |
| **Tumour-cell inflammatory response** | ⚠ **BRANCH-SPECIFIC — checked, not assumed** | DUX4 fusions blunt **IFN-γ/STAT1** (PMID **37092726**, **41299516**); EWS-FLI1 impairs **TNF-induced NF-κB** (PMID **20691659**). **The same exposure meets different wiring on D1 and D4** |
| **All CRISPR-derived numbers in V2's scope** | — | **Ewing-proxy P1 on two resources** — DepMap CIC-DUX4 `n = 0`, confirmed by Cell Model Passport `SIDM01173` (§11a) |
| **Junction-specific approaches** (ASO, junction vaccine, junction CAR-T) | **N/A to this vector** | V2 proposes none. Noted so the orchestrator does not have to check |
| ⚠ **A fusion-negative REPORT** | — | **Is weak evidence of fusion absence, and tonight that got stronger:** DepMap's filtered fusion table **misses a known patient-derived CIC-DUX4 line** (`ACH-002795`, PMID **31898195**), as PMID **24950227** predicts; clinical CIC break-apart FISH runs **14–43% false-negative**. **No sentence in this summary reads an absent fusion call as absence** |

**No entry in §3 is withheld from the fusion-unconfirmed case.** The §8 harm register applies regardless of
driver — which is precisely why it is the most transferable content this vector produces.

## 16. Feasibility bands and attrition reasons — verified live 2026-12-27

V2 has almost no clinical/experimental lane, which is itself worth stating.

| Entry | F-band | R-reason | Verified live |
|---|---|---|---|
| Dietary pattern; food-level micronutrients | **F1** (accessible now, no regulatory step) | — | n/a — not a regulated intervention |
| Selenium / zinc / magnesium / folate / B12 / B6 **as deficiency correction** | **F1** — ordinary clinical nutrition, **not a V2 lever** | — | **ClinicalTrials.gov API v2, 2026-12-27: `selenium + sarcoma` → 0 studies** |
| Nicotinamide / NR / NMN | **F1** as supplements; **F5 for this indication** | **R0 — never built.** Not R1: nothing was invalidated, nobody tried | **ClinicalTrials.gov API v2, 2026-12-27: `nicotinamide riboside + sarcoma` → 0; `nicotinamide mononucleotide + sarcoma` → 0** |
| N-acetylcysteine | **F1** as a drug; **not recommended** (§8) | — | **ClinicalTrials.gov API v2, 2026-12-27: `N-acetylcysteine + sarcoma` → 1, `NCT02094625`, COMPLETED — and it is *cisplatin-induced hearing loss*, a toxicity-prevention study, not an efficacy study** |
| IV pharmacologic ascorbate | **Not a V2 entry in either direction** — a pro-oxidant drug class | — | — |

⚠ **All bands are PERISHABLE and must be re-verified live before reuse.** Access date **2026-12-27**;
source **ClinicalTrials.gov API v2** (`docs/09-verification-sources.md`). **None of this is an access
route, an eligibility statement, or a suggestion that anyone enrol.**

---

## 17. What I Could Not Establish

**Named searches, per ADR-0026 — a block names what was searched and what was not, never "no data exists".**

### 17a. Gaps in the evidence

1. **Nothing CIC-DUX4-specific exists on ROS, NRF2, GPX4 or antioxidants** — not one entry in this vector
   has P0 evidence, and under Era B there is no P0 anchor to have.
2. **No antioxidant × doxorubicin, etoposide or ifosfamide EFFICACY study exists in sarcoma of any
   subtype.** Searched: PubMed. The nearest things are **not** substitutes — a murine sarcoma-180 study
   with cisplatin/5-FU (PMID **41974524**) and **SWOG S0221** in breast cancer (PMID **31855498**,
   **adjHR 1.41, P = .06, NOT significant**).
3. **No human study of ANY V2 candidate with ANY of the five backbone agents.** V1's standing finding was
   **tested, not assumed, and it holds for V2 too** (§7b). Sim 42 adds the resource-side counterpart:
   **four of the five are not even screened in GDSC2.**
4. **0 PubMed hits for any dietary compound's effect on tumour SLFN11.**
5. **No immune-infiltrate, cytokine, CRP or NLR data on the index phenotype** — **K1, unresolved for a
   FOURTEENTH consecutive night.** Stated, not modelled around. **No conclusion in this summary needs it
   resolved.**
6. **No single-cell macrophage data for this tumour class**, and Ewing TAM prognostic data **disagree**
   between two small cohorts (PMIDs **21771572**, **41896958**).
7. **Whether food-level or supplemental α-tocopherol reaches a tumour compartment at an anti-ferroptotic
   concentration** — the load-bearing unknown for FH-1.
8. **Whether etoposide or cyclophosphamide are OATP1A2/2B1 substrates** — `UNEXAMINED`, and the cheapest
   open question in the vector (§14 FH-4).
9. **Human PK for resveratrol, thymoquinone and 6-gingerol was NOT searched** — `UNEXAMINED`, **not
   "fails the achievability test"**.
10. **The mechanism of the ATBC, CARET and SELECT harm is not established by those trials.** The
    BACH1/NRF2 account is a mouse mechanism proposed afterwards (confidence 0.35 that it explains them),
    and the axis is **not monotonic** — NRF2 *deficiency* also promotes metastasis (PMID **29721548**).
11. **Every claim in this output is abstract-level.** No full text was read by this lead or by any
    specialist. Claims exceeding an abstract carry `[VERIFY]`.
12. **No new DepMap computation was run**, so every register-sourced DepMap number here is **quoted, not
    recomputed**.

### 17b. Searched where, and NOT searched where

**Searched:** PubMed (live, E-utilities) · ClinicalTrials.gov **API v2** · GDSC2 release 8.5 (all 286 drug
names enumerated, Sim 42). **NOT searched by this lane:** Embase · the Cochrane Library directly ·
bioRxiv · Google Scholar · EU CTIS · LINCS_LDP · Cosmic-CLP · ChEMBL-Cells · BioGRID ORCS · GEO custom
screens. **Carried as named blocks, not re-derived:** `cancerrxgene.org/api` HTTP 410 · PharmacoDB *"Under
Maintenance"* · DepMap PRISM and CTRP absent from all 73 files of figshare 27993248.

### 17c. Red-team self-challenge (ADR-0017) — one pass, and it changed the output

1. **Load-bearing assumption.** That the tumour's chemo-sensitivity is explained by a **repair limitation**
   (predicted SLFN11-positive, 0.937). **It is predicted and never measured.** Everything in §4 hangs on it.
2. **Disconfirmation — searched as hard as for support, and it is strong.** *(a)* **PMID 40542203**
   (Seligson, *npj Precis Oncol* 2025, n = 39) reports CIC::DUX4 as **POLE-upregulated and
   repair-PROFICIENT** — so **if D1 is true (≈ 0.31, co-leading), the repair-limited premise is
   contradicted by the only molecular series that exists**, and it is pathway-expression evidence, not a
   functional DDR assay, on either side. *(b)* **The stronger disconfirmation is of V2's own goal, and it
   is not driver-dependent at all: no human trial has ever demonstrated that any antioxidant or
   anti-inflammatory intervention reduces the rate of de-novo chromosomal rearrangement in any tissue.**
   The vector's endpoint has never been measured in a human being. **That is recorded here as the single
   most important limitation of this vector, above any individual entry.**
3. **Alternative outside this lane — flagged, not forced in.** A **myeloid / macrophage** account (TAM,
   CD47–SIRPα), which V4 surfaced on night 15, fits the same cold-tumour and high-ROS data and **would
   relocate the lever from dietary antioxidants to TAM reprogramming.** If pursued it is a **supplementary
   team, never a fifth vector** (golden rule 8). A second alternative that would retire this vector
   outright: **if the tumour arose from a single transformed clone with no ongoing field effect, V2 has no
   target population.** Neither is resolvable from here.
4. **Flip test — and the conclusion SURVIVES.** If the SLFN11/repair-limited read is wrong, §8's harm
   register is **unaffected** (those are randomized human outcome trials, driver-independent), and §3's
   benefit entries were never load-bearing. **The §0 conclusion — small expected effect, real documented
   harms — survives the flip.** What does **not** survive is the per-entry tension analysis in §4, which
   is tagged **assumption-contingent** throughout.
5. **Steer audit — and this is where the pass earned its place.** The orchestrator steered me toward *"the
   chemo-responsive phenotype makes the tension sharper than Era A assumed."* I tested it rather than
   confirming it, and the result is **split**: the steer is **confirmed** on two mechanisms Era A never
   examined (**NRF2/BACH1**, and **GPX4/lipid peroxidation vs the persister reservoir**), and
   **CORRECTED** on the one Era A actually relied on — **the naive "antioxidants blunt ROS-dependent
   chemotherapy" worry is WEAKER than the Era-A files assume for two of the three agents**, because
   **etoposide is a TOP2 poison and ifosfamide is a direct alkylator, and neither is ROS-dependent for
   cytotoxicity.** **The real concern moved: to GSH/GST conjugation for the alkylator (PMIDs 8555414,
   9118472) and to lipid peroxidation for the reservoir.** A steer reframes the search; it supplied no
   evidence tier here, and it was partly wrong.

---

## 18. Grounding, tooling and verification record — 2026-12-27

- **`scripts/dispatch.py gate` → exit 2** (`mRNA team output not yet on disk`). **Waived at orchestrator
  level; the decision is the orchestrator's** (§1 D-3, §2). Run number **6**.
- **`scripts/openmed_ner.py --check` → exit 0**, all nine models cached, Hub HTTP 200.
- **Grounding RUN, exit 0:** `sims/42-gdsc2-v2-assay-inventory/grounding.tsv` (**team `v2-lead`** =
  `dna_detection_supermedical` + `chemical_detection_pubmed` + `disease_detection_superclinical`;
  **62 spans** over the lead's full entity set in `entities.txt`). Specialist grounding:
  `v6/grounding-antioxidant.tsv` (**66 spans, every entity recognised, all ≥ 0.80**),
  `v6/grounding-dna-repair.tsv` + `v6/grounding-dna-repair-chem-disease.tsv` (two passes — the
  `v2-dna-repair` team carries **gene/protein models only**, so chemicals and diseases were grounded
  separately with `v2-lead`), `v6/grounding-anti-inflammatory.tsv`. ⚠ **A real tooling limitation, recorded
  rather than worked around: the `v2-anti-inflammatory` team has no gene model, so it exited 0 while
  recognising no gene or cytokine entities.** Grounding is **not** fact-checking and is not an evidence tier.
- **`scripts/research_models.py check --team v2-lead` → exit 0.** `rank --rerank` and `entail` were used by
  all three specialists. **Entailment triage, reported because it demonstrates the boundary:** the
  Antioxidant specialist ran 26 pairs, **6 returned neutral or contradiction, all six were re-read against
  the abstract, and one of its OWN claims was corrected** (SWOG S0221 "significantly associated" → **not
  significant**). The DNA-Repair specialist scored a **deliberately inverted** zinc claim at **0.93
  entailment** — ⚠ **a score is reading order only; it is not a tier, not a citation, not a verification,
  and it never clears `[VERIFY]`.**
- **Identifiers fetched LIVE from NCBI E-utilities by this lead on 2026-12-27, independently of the
  specialist that first cited them: 80 unique PMIDs.** All resolve. The three Era-A defects were confirmed by reading
  the record, not by trusting the report — **22009905** (spine surgery), **8422923** (*Arabidopsis*
  peroxidase), **23432189** (`pubtype` contains **`Retracted Publication`**, with **29897866** as the
  `Corrected and Republished Article`).
- **ClinicalTrials.gov API v2**, four queries, 2026-12-27 (§16).
- **Sim 42 input sha256 recomputed in session and matching** (§10, `MANIFEST.md`) — **a second independent
  recomputation, not copied from a landing page** (ADR-0027).
- **`.claude/` — NOT EDITED.** Three requested changes are recorded in §1e and §13 for a person to apply.
- **Era-A V2 files — the ONLY edit is the warning banner** (§12). No citation was fixed (ADR-0025 §1).
- **Not done, and named:** no commit, no PR, no owner contact, no email, no write to
  `leads-register.md` or `findings-ranking.md` (§19 proposes rows for the orchestrator to write).

---

## 19. Proposed register rows — for the ORCHESTRATOR to write, not written here

`leads-register.md` and `findings-ranking.md` are **not** written by this lead, so two lanes cannot collide
in one file. Each row gives ID · claim · confidence with basis · tier · independence axis · **kill criterion
stated before the work** · status.

| ID | Claim | Confidence + basis | Tier | Independence | Kill criterion (pre-stated) | Status |
|---|---|---|---|---|---|---|
| **`L-V2-CITATION-DEFECT-MODE`** | **The Era-A V2 tier is defective at a comparable rate to V1's and V4's but in a DIFFERENT MODE — missing identifiers and claim-level drift rather than wrong identifiers — so the audit method that found the first two tiers is BLIND to V2's dominant failure class** | **0.90.** 17 defects across three files: **2** resolve to unrelated papers (22009905, 8422923), **1** is `Retracted Publication` cited for a claim not in it (23432189), **1** is a right identifier on the wrong claim (21990298), **11** are named sources with **no resolvable identifier**, and **≥6** are claim-level. **4 of ~14 identifier-bearing citations defective (29%).** **Zero fabricated identifiers** | — (citation-integrity defect; no tier) | **YES — data AND method.** Third independent vector tier, three specialists plus the lead, four retrieval routes; and the **defect class itself is new to this audit** | **It dies if a grep-based identifier audit of the three Era-A V2 files finds the same defects the claim-level read found** — it does not: 11 of the 17 are invisible to it | **Recorded, NOT fixed** (ADR-0025 §1) |
| **`L-V2-GDSC2-FERROPTOSIS-BLOCK`** | **GDSC2 release 8.5 contains NO ferroptosis agent (0 of 7, from 286 drugs enumerated), so V2's two reservoir-directed forward hypotheses are not runnable there** | **1.00** — an enumeration of a file, not an inference. **0.00** in any statement that no public ferroptosis screen exists | — (provenance finding about a resource; **no tier**) | **YES — data.** GDSC2 had not been inventoried for this axis | `K-42-A0` adequacy, **declared in the docstring and evaluated FIRST: PASSED**. ⚠ `K-42-B1` was **formulated after the run** and is disclosed as not pre-registered | **`STALLED` on availability, with the search NAMED** — 4 resources blocked, **6 not searched** (ADR-0026) |
| **`L-V2-BACKBONE-UNSCREENED`** | **Only 1 of the 5 VDC/IE backbone agents is in GDSC2 — cyclophosphamide — and it is a prodrug a plate cannot activate, so `L-V4-FHV1`'s ifosfamide stall generalises: the backbone is largely unscreened in the major public pharmacogenomic resource, for TWO different reasons** | **0.95** — enumeration plus the published oxazaphosphorine activation requirement. Corroborated by NCI-60's correctly-null cyclophosphamide (+0.0268, p = 0.858) | — (provenance; **no tier**) | **YES — data.** An independent resource from `L-V4-FHV1`'s NCI-60 | **Dies if any of doxorubicin, etoposide, ifosfamide or vincristine is found in GDSC2 under a synonym the fixed keyword list missed** — the stated limitation of Sim 42 | **`EXPLORING`, night 1.** Nothing can be acted on from it |
| **`L-V2-GPX4-ANTIOXIDANT-INVERSION`** | **FH-1 — in a GPX4-dependent persister reservoir, a LIPOPHILIC antioxidant is functionally a ferroptosis inhibitor and supports the reservoir; the hydrophilic/lipophilic axis, not the "antioxidant" label, predicts the sign** | **0.60** mechanism as described (PMID 40500442 *Nature* 2025; 29290465; 31634900); **0.15** that achievable dietary exposure moves it | `Preclinical-Cell`/`Preclinical-Animal` for components; **`Theoretical`** for the inversion | **YES — direction.** V2 has only ever modelled antioxidants as progenitor-protective; this is the first entry in which an antioxidant acts FOR the tumour by a non-chemo-interference route | **Stated before any computation:** if α-tocopherol and a hydrophilic antioxidant shift ferroptosis sensitivity in round-cell lines by indistinguishable amounts, the axis is not operative and FH-1 is dead | **`EXPLORING`, night 1** — and **`STALLED` on the readout** per `L-V2-GDSC2-FERROPTOSIS-BLOCK` |
| **`L-V2-OMEGA3-RESERVOIR`** | **FH-2 — omega-3 membrane enrichment may SENSITISE the GPX4-dependent reservoir rather than protect it; the only V2 entry whose intended benefit and reservoir effect point the same way** | **0.35.** All three legs in one cell-line paper in the predicted direction (PMID 17431126: DHA lowered GPx-4; GPX4 knockdown enhanced DHA cytotoxicity; **vitamin E reversed it**) | `Preclinical-Cell` | **YES — direction** (opposite-signed to FH-1 on the same node) | **Stated before any computation:** if achievable membrane PUFA enrichment does not change ferroptosis sensitivity in round-cell lines, or changes it protectively, FH-2 is dead. **Concentration-mismatch guard declared: a gap > 1 order of magnitude caps it at `Theoretical`** | **`EXPLORING`, night 1.** ⚠ **A hypothesis, not a reason for anyone to take fish oil** |
| **`L-V2-BRAKE-NOT-SHORTAGE`** | **FH-V2.1 — a repair limit imposed by a BRAKE (SLFN11, HR/ARID1A) is immune to micronutrient repletion; one imposed by a SUBSTRATE SHORTAGE is not. If right, V2's central tension is narrower than it appears for the cofactor entries** | **0.40.** Mechanistic reading only, **tested nowhere.** ⚠ **The pass's main conceptual contribution rests on it, so its weakness is the most consequential in the output** | `Mechanistic` | **NO — same run.** It is this lane's own reasoning, not an independent line | **Stated before any computation:** if zinc, magnesium or folate repletion restores damage survival in an **SLFN11-high line but not in an SLFN11-null ISOGENIC partner**, the brake is cofactor-sensitive and FH-V2.1 is dead. The isogenic pair is the whole design | **`EXPLORING`, night 1.** ⚠ **Not used to rank any entry in §3** |
| **`L-V2-SLFN11-EVSI-ASYMMETRY`** | **SLFN11 IHC has ≈ 0 EVSI for treatment selection (ADR-0021) but NOT zero for V2 — several V2 entries change SIGN on it, and the NAD⁺ entry worsens under the negative branch** | **0.55.** Derived from `CASE-BASELINE.md` §8 plus the per-entry analysis in §4a; no new computation | `Mechanistic` | **YES — assumption.** ADR-0021's zero-EVSI finding was computed for therapy selection only; this asks a different decision question of the same variable | **Dies if every V2 entry's sign is invariant to the SLFN11 branch** — §4a shows three strengthen and one flips | **`EXPLORING`, night 1.** ⚠ **NOT a testing recommendation** (`SCOPE.md`) |
| **`L-V2-INTERACTION-AXIS-GAP`** | **FH-4 — V2's interaction map, and the project's `sarcoma-chemo-interactions` checklist, screen only the exposure-RAISING direction and have no axis for intestinal OATP uptake inhibition or direct chemical reactivity** | **0.85** that the exposure-lowering class is real (five independent human PK studies, one mechanism); **0.20** that it transfers to the IV backbone | `Clinical-Trial` (human PK) for the observations; `Mechanistic` for the OATP attribution | **YES — direction**, and it **corroborates `L-V1-POLYPHENOL-EXPOSURE-DROP` from a second lane with four further studies** | **Stated first:** if no backbone agent is an OATP1A2/2B1 substrate and none has an oral formulation in use, FH-4 is bounded to oral targeted agents. ⚠ **One leg already fails — oral etoposide IS used in relapsed Ewing sarcoma (PMID 39713774)** | **`EXPLORING`, night 1.** Actionable output is a **checklist amendment**, not a clinical action |
| **`L-V2-PERSON-DIRECTED-WARNED`** | **All six Era-A V2 files are person-directed across all four `SCOPE.md` boundaries and NONE was among night 15's eight warned files; banners added, nothing below them touched** | **1.00** — a bookkeeping fact | — (no tier) | **n/a** | — | **Applied tonight**, six files. ⚠ **`findings-ranking.md` line 196 carries a person-directed residue — reported, outside this lead's write scope** |

**V2 axes NOT reached tonight, marked `UNEXAMINED` and kept separate from `UNSUPPORTED`:** the **mRNA
inflammatory-context** input (§2) · **microbiome-derived SCFA** effects on progenitor redox · **exercise and
sleep/circadian** modifiers from `host-biology-modifier-layer.md` · **topoisomerase-II transcriptional-load
stress** (V2 layer D — the V1↔V2 synergy, examined by neither lane) · **human PK for resveratrol,
thymoquinone and 6-gingerol** · whether **etoposide or cyclophosphamide** are OATP substrates.

---

## 20. Closing

**The vector's own honest position, restated last as well as first: its expected effect on an existing
tumour is small, and tonight's work makes that statement stronger rather than hedged.** The content worth
carrying forward is the **harm register (§8)**, the **citation-defect mode finding (§9b)**, the
**lipophilic/hydrophilic inversion (FH-1)** and the **interaction-axis gap (FH-4)** — three of which are
negative results and the fourth of which is a request to amend a checklist.

**Nothing in this document is medical advice, a diagnosis, a testing recommendation, or a statement about
any individual.**

*V2 lead · run 6 · night 16 · 2026-12-27 · `sarcoma-pre-output-check` run before writing · gate waived at
orchestrator level · grounding exit 0 · 80 unique identifiers re-fetched live.*
