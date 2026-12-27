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
