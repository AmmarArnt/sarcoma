# V1 — Rate Limiting · Night 20 (2026-12-30, second run of the day)

**Lane lead model: `claude-opus-5` · branch `AmmarArnt/nightly-research-n20` · sim: `sims/54-ccne1-direction-and-provider/`**
**Specialist models, named explicitly at spawn: Food / Supplement / Bioavailability all `model: sonnet`.
No mechanical helper was spawned; no subagent was spawned without an explicit `model`.**

> ⚠ **Provenance note on the model ID, recorded rather than silently resolved.** This session's system
> prompt contains **two conflicting self-identifications**: an earlier environment block saying *"Opus
> 5.6 … claude-opus-5-6"* and a later one saying *"Opus 5 … claude-opus-5"*. **The later statement is
> recorded above.** Flagged because this project logs which model produced which artifact, and a run that
> cannot say so unambiguously should say *that* rather than pick one quietly.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation, and NOT about any individual** (`SCOPE.md`, normative — its five hard
> boundaries bind every line below and nothing waives them). The unit of analysis is a **disease
> phenotype**, not a person. Nothing here assesses anyone's regimen, produces a dose, or tells anyone to
> start, stop, delay, substitute, sequence or time anything.
>
> **Driver status: UNRESOLVED, a coin flip** — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**,
> 90% CIs overlapping (Sim 13). **D1 is NOT leading. "Not CIC-DUX4" is NOT established** (~26% still
> holds). Every CIC-DUX4-branch result below is **driver-contingent**: it describes what is true *if* the
> driver is CIC-class, which is ~0.36–0.42 of the posterior (D1+D2) and **silent** on D4/D5.
>
> **V1 cannot fix the driver lesion.** Nothing in this vector repairs, removes or replaces a fusion or a
> *CIC* loss-of-function allele. V1 throttles the rate at which an already-running oncogenic programme
> executes. Said plainly, every night, because it bounds everything below.
>
> **A knockdown, a degrader or an ectopic-expression construct in a cell line is an EXPERIMENT, not a
> therapy**, and nothing below says otherwise.

---

## What this output covers, and what it deliberately excludes

**Covers:** the G1/S axis of V1 — `CCNE1`/`CDK2` — tested on three axes independent of the knockdown
reads already taken (Sim 54); `GSE291596`/`NCT05252416` opened and verified live; a CDKN2A/B direction
check prompted by a preprint; and a specialist pass scoped to the **arrest-hazard class**.

**Deliberately excludes:** any treatment plan, regimen, dose, schedule or timing (`SCOPE.md`); any
assessment of any individual's medication list; `L-V1-CDK-BRANCHDIFF`'s promotion question (held, not
re-litigated, §4); night 19's 13 scan items (not re-triaged); re-reads of Sims 45/46/47/49/51 and of
GSE60740 for genes those sims already read; and the ~12 compounds in §7d that the specialists surfaced
and this lane declined to carry.

**Confidence (whole output): medium.** The four pre-registered gates all passed before the statistics they
qualify, two arms are on resources this lane had never opened, and the two load-bearing literature items
were re-read live by the lead rather than taken from a specialist — **but every literature claim here is
abstract-level and `[VERIFY]`, the sim is transcript and ChIP-occupancy only with no protein, activity or
drug-response measurement, the gain-of-function arm rests on one cell line at one timepoint with
`n_patients` = 1 by construction, and the one result that bears directly on the index phenotype
(§3h) is n = 13 from a single pathology provider.**

---

## 0. Status — written BEFORE anything ran, appended to as results land

This section was created with the plan, the declared prior and the pre-registered kill criteria **before
the first computation**, per the night's operating rules. A wrap-up signal may stop this lane at any
time; what is already written stands.

| # | Work item | Status |
|---|---|---|
| 1 | **`CCNE1` to a genuinely independent axis** — Sim 54 | pre-registered below |
| 2 | `L-V1-CDK-BRANCHDIFF` — stays **HELD** at `CORROBORATED`; not re-litigated | see §4 |
| 3 | **`GSE291596`** (CDK2+CDK9 co-targeting in CIC-rearranged sarcoma) — read at sample level, paper found | see §2, §5 |
| 4 | **PREPRINT P1** — CDKN2A/B in GIST; used as a prompt only, never as support | see §6 |
| 5 | Regular V1 pass — three specialists (`model: sonnet`), reconciled not concatenated | see §7 |
| 6 | Tonight's scan was nil (PubMed 0, CTG 0, CTIS 0, archive.org 0); night 19's 13 items NOT re-triaged | noted |

**⚠ Renumbering, disclosed for provenance: this sim was dispatched as "Sim 50" and renumbered to
**Sim 54** by the orchestrator (`sims/00-INDEX.md` reserves 49 and 50 for night 19 and 50 is a deliberate
gap). **The renumbering happened BEFORE any computation ran** — only reconnaissance GEO metadata reads
had been issued. Every criterion below was written as `K-54-*` and never existed under another label.

---

## 1. `CCNE1` — the declared prior, and the honest statement that a look has already been taken

### 1a. ⚠ This is a REPLICATION WITH A LOOK ALREADY TAKEN. Stated before the result, not after.

Night 19 pre-registered `CCNE1` as "the next obvious candidate" for the second-knockdown-provider test
with the expected answer **"read-out"**. **The fusion-knockdown answer has already been seen — in what is
already two knockdown providers plus a degrader** — and the first duty of this section is to say so
plainly rather than to re-read those numbers and call it a night. Confirmed against the two sims, with
the resource behind each value named:

| Where `CCNE1` was already read on fusion perturbation | Resource | Assay | Value(s) | Read by |
|---|---|---|---|---|
| `IB120`, shRNA vs empty vector | **`GSE60740` / GPL17811** | **array** | **−2.6178** | Sim 47 §5c |
| `CDS1`/siQ, `CDS1`/siS, `CDS2`/siQ, `CDS2`/siS | **`GSE248116`** | **RNA-seq** | **−2.6504 · −1.5831 · −1.4145 · −1.2069** (median −1.4988) | Sim 47 §6, Sim 49 §2.3 |
| `CDS2`, p300 degrader `dGBP1`, Exp_A / Exp_B | **`GSE248116`** (same resource, different perturbation) | RNA-seq | **−2.2752 · −1.6314** | Sim 47 §6c, Sim 49 §2.3 |

**So the "further pair −2.28 / −1.63" is the p300-degrader arm of `GSE248116`, NOT a third provider** —
a different perturbation inside the same resource. The two genuinely distinct knockdown providers are
`GSE60740`/`IB120` and `GSE248116`/`CDS1`+`CDS2`. **Re-reading any of these tonight would credit no
night, and this lane does not claim one for them.**

### 1b. The declared prior, written before the run (and before the matrices were opened)

| Proposition | Prior | Why this number |
|---|---|---|
| **`CCNE1`'s CIC-branch elevation is a driver-contingent READ-OUT, not an independent throttle** | **0.93** | Higher than the V2 lane's ~0.90 for *POLE*, and deliberately so: *POLE* had been seen falling in **one** provider when its prior was set; `CCNE1` has already been seen falling in **two** providers plus a degrader, and **PMID 40760094** reports CIC::DUX4 driving `CCNE1` directly. A prior this high means a confirmation is worth very little and **only a refutation would be interesting** |
| Arm A — ectopic CIC::DUX4 **raises** `CCNE1` past the +1.0 bar | **0.60** | Lower than 0.93 on purpose: the host line is 293T (SV40 large T / adenoviral E1A, RB and p53 compromised, E2F already de-repressed), so `CCNE1` may sit near its ceiling at baseline and **a flat result there is uninformative rather than contrary** |
| Arm B — a DUX4 ChIP peak/enrichment exists at the `CCNE1` promoter | **0.70** | The paper behind the resource reports CIC-DUX4 as a potent transcriptional activator at its binding sites; whether `CCNE1` is one of them is a different question and has not been checked here |
| Arm C — `CCNE1`'s fall exceeds the generic replication programme | **0.45** | Genuinely uncertain. Sim 49 published the panel medians and the `CCNE1` values side by side without computing the margin, and eyeballing them suggests it may be marginal |
| Arm D — CDK2 inhibition in CIC-rearranged lines produces a proliferative-arrest signature | **0.90** | The series abstract itself reports "RB1-mediated proliferative arrest"; this arm exists to put a number on it **and to force the phenotype-lens call**, not to discover it |

### 1c. What would make tonight independent — and on which axis

Per the register's independence rule, a night counts only if **data, method, assumption or direction**
differed. Declared per arm, before the run:

| Arm | Resource | Independence axis vs Sims 47/49 | Credits a night? |
|---|---|---|---|
| **A** | **`GSE295624`** — ectopic CIC::DUX4 **and** CIC::NUTM1 in 293T | **DATA *and* DIRECTION** — a resource this lane has never opened, and the opposite perturbation direction (gain-of-function, not knockdown) | **YES if the gate passes** |
| **B** | **`GSE248040`** — DUX4 MNase-ChIP bigWigs, CDS1 + CDS2 | **METHOD** — occupancy, not abundance. A different assay class entirely | **YES if the gate passes** |
| **C** | `GSE248116` (already read) | **METHOD ONLY**, on data already read. A quantity Sim 49 never computed, but the same matrix | **NO — declared in advance as crediting no night** |
| **D** | **`GSE291596`** — tagtociclib vs DMSO, CIC01 + CIC02 | **DATA** — a resource logged by Sim 51 and never opened | **YES if the gate passes** |

---

## 2. Sim 54 — every free choice declared in the script BEFORE the computation (ADR-0030)

| # | Choice | Value | Calibration anchor |
|---|---|---|---|
| 1 | **Primary contrast statistic**, arms A, C, D | counts → CPM → **`log2((med_CPM_treat + 1) / (med_CPM_ctrl + 1))`**. The **pseudocount is +1 on the CPM scale and is part of the contrast statistic** | **identical to Sim 47 arm E / Sim 49 arm C, so the numbers are commensurable with them** |
| 2 | **Secondary statistic**, arm A | arithmetic difference of group medians on the **provider's own log2-CPM file**, no pseudocount, reported alongside the primary | ADR-0030: a differing pseudocount is **a different quantity, not a failed reproduction** |
| 3 | **"Moves" bar** | \|Δ\| > **1.0** log2 | the bar Sims 34/44/47 declared and re-used |
| 4 | **"Falls"/"rises" bar, gates** | Δ beyond ±**0.5** log2 | the bar Sims 34/44/47/49 declared and re-used |
| 5 | **RNA-seq adequacy floor** | control **CPM ≥ 10** for a gene to enter any percentile or panel statistic | Sim 47 §6b-bis's genome-wide percentile analysis used exactly this |
| 6 | **Arm B estimator** | **mean bigWig coverage over a fixed window**, then **ratio DUX4 / matched Input**. Window = canonical TSS ± **2,000 bp**, hg19, coordinates fetched **live from UCSC**, never from memory | the resource's own build is GRCh37/hg19 (`!Sample_data_processing`) |
| 7 | **Arm B pseudocount** | if an Input window mean is 0, **+0.01 CPM is added to BOTH numerator and denominator** and this is part of the statistic | declared pre-run so a zero-denominator cannot be handled ad hoc |
| 8 | **Arm B occupancy bars** | ratio ≥ **2.0** = occupied; < **1.5** = not occupied; in between = **ambiguous** | set pre-run; the "ambiguous" band exists so the criterion cannot be forced to a verdict |
| 9 | **Replication panel** | the **same 20 genes** Sim 49 used, unchanged | so arm C's margin is comparable to Sim 49's *POLE* margin |
| 10 | **Multiple testing** | **none applied; no p-value computed in any criterion.** 3 vs 3 and 1 vs 1 cannot support one | Sim 47 free choice 8 |
| 11 | **Housekeeping set** | `ACTB`, `GAPDH`, `RPL13A`, `PPIA`, `TUBB` | unchanged from Sims 47/49 |
| 12 | **ADR-0027** | the bigWigs and the remote GEO reads are **range/stream reads of served objects**: **served-object fingerprint, NO sha256**, tool versions pinned in `MANIFEST.md` | ADR-0027 |

**An array floor and an RNA-seq floor are different quantities and are never interchanged in this run.**

### 2a. Pre-registered kill criteria — written into the script before execution

**Adequacy gates are evaluated FIRST, before the statistic they qualify** (ADR-0034; `protocol-v5.md`
§6.1 — Sim 35's gate failed on a bar unreachable by construction and its numbers supported no verdict).
**An ADR-0034 self-check on each gate's reachability was made before the run and is recorded with it.**

| ID | Pre-registered statement | What it would mean |
|---|---|---|
| **`K-54-A0`** | **Adequacy, arm A, FIRST.** (i) `ETV1`, `ETV4`, `ETV5`, `DUSP6`, `CCNE1` all present in the `GSE295624` matrix; (ii) **positive-control gate** — the median of `ETV4`, `ETV5`, `DUSP6` rises by > **+1.0** log2 under **BOTH** CIC::DUX4 **and** CIC::NUTM1 vs empty vector; (iii) housekeeping — ≤ 1 of 5 moves by > 1.0. **If (ii) fails the arm supports NOTHING and the bar is NOT lowered** | *Reachable?* Yes — 293T carries no endogenous CIC fusion and `ETV4`/`ETV5` are the canonical CIC-repressed targets, so de-repression should be large. *Non-trivial?* Yes — a failed transfection or a non-functional construct fails it |
| **`K-54-A1`** | **The DIRECTION test.** `CCNE1` Δ > **+1.0** ⇒ `READOUT_direction_confirmed`. \|Δ\| ≤ 1.0 ⇒ **`INDETERMINATE_ceiling_not_excluded`**. Δ < **−1.0** ⇒ `CONTRADICTS_the_readout_reading` | ⚠ **Declared in advance: a FLAT `CCNE1` in 293T is NOT evidence of driver-independence.** The only outcome that would reopen the independence hypothesis is a **fall** |
| **`K-54-A2`** | **Ceiling probe, declared pre-run so it cannot be chosen after seeing A1.** `CCNE1`'s empty-vector percentile among genes with EV CPM ≥ 10. **Top decile ⇒ ceiling is the attribution for any flat A1; below ⇒ ceiling is EXCLUDED as the explanation** | makes the 293T caveat falsifiable instead of a blanket excuse |
| **`K-54-B0`** | **Adequacy, arm B, FIRST.** (i) all four loci resolvable on the served object's chromosome list; (ii) **positive control** — DUX4/Input ≥ **2.0** over the `ETV4` **and** `ETV5` promoter windows in **both** CDS1 and CDS2; (iii) **negative control** — a gene-desert window gives DUX4/Input < **1.5**. **If (ii) fails the arm supports NOTHING and the bar is NOT lowered** | *Reachable?* Yes — these are the source paper's own top targets. *Non-trivial?* Yes — a poor ChIP or a mis-mapped window fails it |
| **`K-54-B1`** | DUX4/Input over the **`CCNE1`** promoter window ≥ **2.0** in ≥ 3 of 4 DUX4 replicates ⇒ `OCCUPIED`. < **1.5** in ≥ 3 of 4 ⇒ `NOT_OCCUPIED_at_this_window`. Otherwise ⇒ `AMBIGUOUS` | **`NOT_OCCUPIED` would be the interesting result**: `CCNE1` would then be fusion-driven but **indirectly**, which changes what a `CCNE1` reading licenses |
| **`K-54-C0`** | **Reproduction gate — CREDITS NO NIGHT** (night-19 do-not list). Reproduce Sim 49's `GSE248116` `CCNE1` contrasts (−2.6504, −1.5831, −1.4145, −1.2069) and replication-panel medians (−1.5188, −1.2105, −1.0517, −1.2513) to **0.01** | if it fails, ADR-0030 requires first checking the two runs computed the **same quantity** |
| **`K-54-C1`** | `CCNE1` **minus** the 20-gene replication-panel median, per contrast. Beyond **−0.5** in ≥ 3 of 4 ⇒ `CCNE1_FALLS_BEYOND_THE_PANEL`. Fewer than 3 of 4 ⇒ **`NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME`** | the second outcome **weakens** the read-out claim without reviving independence — a third state the register does not yet have a word for |
| **`K-54-D0`** | **Adequacy, arm D, FIRST.** (i) 12 samples parse to 3 vs 3 per line from the sample strings; (ii) housekeeping ≤ 1 of 5 moves > 1.0; (iii) **detectability** — ≥ **7,000** genes at control CPM ≥ 10 in each line | *Anchor for (iii):* Sim 47 arm E saw 9,825 and 10,098 at the same floor, so 7,000 is a real transcriptome bar that a sparse or failed library would miss |
| **`K-54-D1`** | **The phenotype-lens test, not a therapeutic one.** Replication-panel median < **−0.5** under tagtociclib in **BOTH** lines ⇒ `ARREST_SIGNATURE_PRESENT` ⇒ ⚠ **the consequence is a HAZARD call, not a win: the same G1/S-arrest class as CDK4/6-inhibitor arrest (salvage-0001 S-A3) in a tumour whose alkylator CR requires cycling cells** | this criterion is written so that the *expected* outcome produces a **caution**, not a promotion |
| **`K-54-D2`** | **Exploratory, no bar set in advance, disclosed as such.** What `CCNE1` itself does under CDK2 inhibition (E2F feedback could push either way) | reported, promoted on nothing |

---

## 2b. ⚠ RELAYS — sent as soon as known, before the sim ran

**`RELAY TO ORCHESTRATOR:` night-19 priority 5 is based on a factual error about GEO's structure, and it
is cheap to correct. `GSE248117` is NOT 54 further samples and `GSE248040` is NOT 44 further samples:
`GSE248117` is a **SuperSeries** and `GSE248040` + `GSE248116` are its SubSeries.** Read at sample level
from GEO `targ=gsm` (2026-12-30): `GSE248117` lists **54** samples = `GSM7905055`–`GSM7905098` (**44**,
all ChIP-seq, = `GSE248040`) **+** `GSM7906078`–`GSM7906087` (**10**, = `GSE248116`). Those 10 are
**exactly** the 4 p300-degrader and 6 knockdown samples Sims 47 and 49 already read. **There are ZERO
previously-unread RNA-seq samples in the siblings. "98 further samples" does not exist** — the number
double-counts the parent against its own child. The study's series PMID is **38275898**. *(This is a
claim about these two GEO records as served today, not about the study's total output: raw fastq for 12
primary-tumour samples is deposited separately at `zenodo.org/records/10141898` per the series'
`!Series_overall_design`, and that was NOT retrieved.)*

**`RELAY TO V3:` `GSE248040` is a p300/CBP resource on YOUR axis and this lane is only borrowing its
DUX4 track.** Sample-level census: **`CDS1_WT_soni_p300`** (`GSM7905074`, a p300 ChIP in a CIC-DUX4
line, with its matched Input `GSM7905073`), plus **H3K27ac under `siCTRL` / `siQ` / `siS`** in CDS1
(`GSM7905067`/`69`/`71` with matched Inputs) — i.e. **the enhancer-acetylation response to fusion
knockdown**, and H3K27ac/H3K4me1/H3K4me3 in **three primary CIC tumours** (`CIC2`, `CIC3`, `CIC4`). All
served as **CPM-normalised hg19 bigWigs**, one per sample, readable by remote range read. ⚠ **Two
cautions attached: (1)** the series' paper is **PMID 38275898**, which is the same paper whose full text
(PMC10814785) this lane grepped and found to contain **zero mentions of BRD4, EZH2 or CDK4** — so it
supports a **p300** claim and **not** the BET/EZH2/CDK4-dependence claim the June file attached to it;
**(2)** there is **no DUX4 ChIP in the primary tumours** — the fusion-occupancy tracks exist only in CDS1
and CDS2 cell lines.

### 2c. ⚠⚠ RELAY TO V3 — the WEE1 citation chain is WRONG in the handoff and in `CASE-BASELINE.md` §1, and the correction cuts against the lead

**`RELAY TO V3:` the CCNE1 → G1/S → WEE1 claim does NOT originate in PMID 40760094. That paper only
restates it as background ("We and others have defined…"); its own result is *POLE*.** Found by this
lane's supplement specialist and then **verified live from NCBI by me** (2026-12-30). The primary sources
are:

| PMID | What it actually establishes | Read live |
|---|---|---|
| **31329165** — *J Clin Invest* 2019, DOI 10.1172/JCI126366, *"CIC-DUX4 oncoprotein drives sarcoma metastasis and tumorigenesis via distinct regulatory programs"* | **`CCNE1` is a DIRECT, "neomorphic" CIC-DUX4 target** (together with `ETV4`), and **the `CCNE`–`CDK2` complex is a molecular dependence** — i.e. this, not 40760094, is the primary citation for both the `CCNE1` direct-target claim AND the CDK2 dependence | ✅ abstract, 2026-12-30 |
| **35315355** — *JCI Insight* 2022, DOI 10.1172/jci.insight.152293, *"WEE1 kinase is a therapeutic vulnerability in CIC-DUX4 undifferentiated sarcoma"* | **The WEE1 dependency itself.** `CCNE1` upregulation compromises G1/S ⇒ dependence on the G2/M checkpoint; WEE1 inhibition in vitro and in vivo gave **rapid DNA-damage-associated apoptosis** in patient-derived CIC-DUX4 sarcomas | ✅ abstract, 2026-12-30 |

**⚠⚠ The caveat V3 needs most, and it is not in the handoff.** PMID 35315355's own first sentence is
*"CIC-DUX4 rearrangements define an aggressive and **chemotherapy-insensitive** subset of undifferentiated
sarcomas."* **The WEE1 paper's framing premise is the chemo-RESISTANT CIC phenotype — which
`CASE-BASELINE.md` §5a classes as "Contradicted by the index phenotype — down-weight sharply."** The
index phenotype has responded deeply to DNA-damaging chemotherapy **twice**. So the WEE1 lead arrives
with a **Directness discount V3 should apply before, not after, it ranks the lead**: the vulnerability was
characterised in the phenotype this case is *not*.

**⚠ And a phenotype-lens distinction worth having before V3 writes its call — this lane's own axis
produced it tonight.** On the alkylator-response axis, **the G1/S-arrest agents and the
checkpoint-abrogating agents fall on OPPOSITE sides, and they are routinely lumped together as
"cell-cycle drugs":**

- **ARREST class — CDK4/6i, and now CDK2i (tagtociclib, PMID 42972022; GEO `GSE291596` states "RB1-mediated
  proliferative arrest")** → takes cells OUT of cycle → **BLUNT risk** against a response that requires
  cycling cells. This is the standing `salvage-0001 S-A3` hazard, and tonight it gains a second member.
- **CHECKPOINT-ABROGATING class — WEE1i, and mechanistically also ATR/CHK1i** → forces damaged cells
  through G2/M → **mechanistically points the other way (PROTECT-of-the-response / plausibly
  synergistic with a DNA-damaging agent), NOT blunt.**
  ⚠ **But the alkylator-specific experiment is `UNEXAMINED`, not supported** — PMID 35315355 tested WEE1
  inhibition as **monotherapy**, genetic and pharmacologic; **it did not combine WEE1i with an
  oxazaphosphorine**, and this lane found no experiment that does. **`UNEXAMINED`, and kept strictly
  separate from `UNSUPPORTED`.** Confidence that the *direction* of the mechanism is right: **0.65**;
  confidence that it has been *shown* against this backbone: **0.0 — nobody has run it.**

**Independent convergence worth one line:** this lane's Food specialist, working the dietary track and
blind to the above, reached the same split — **caffeine (ATM/ATR checkpoint abrogation) was the only
candidate of ~a dozen whose predicted direction was PROTECT rather than BLUNT**, every arrest-imposing
candidate (I3C, EGCG, 1,25-D₃, retinoids) landing on the hazard side. **Same logic, two tracks.**

---

## 3. Results — Sim 54

**Every criterion fired on its letter. All four adequacy/reproduction gates PASSED, each evaluated
before the statistic it qualifies. Two defects are recorded below rather than quietly fixed.**

| Criterion | Outcome |
|---|---|
| `K-54-A0` adequacy, arm A | **PASS** (all three parts) |
| **`K-54-A1`** direction test | **`INDETERMINATE_ceiling_not_excluded`** — on the letter |
| **`K-54-A2`** ceiling probe | **`BELOW_TOP_DECILE_ceiling_EXCLUDED_as_the_explanation`** |
| `K-54-B0` adequacy, arm B | **PASS** (all three parts) |
| **`K-54-B1`** occupancy | **`OCCUPIED`** — 4 of 4 replicates |
| `K-54-C0` reproduction gate | **PASS**, 8 of 8 values to **0.0000** (after D-54-2) — **credits no night** |
| **`K-54-C1`** specificity vs proliferation | **`NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME`** — 1 of 4 |
| `K-54-D0` adequacy, arm D | **PASS** (all three parts) |
| **`K-54-D1`** arrest signature | **`ARREST_SIGNATURE_NOT_ESTABLISHED_on_this_bar`** — ⚠ against a declared prior of 0.90 |
| `K-54-D2` | exploratory, no bar, promoted on nothing |

### 3a. Arm A — ectopic CIC::DUX4 / CIC::NUTM1 in 293T. **The fusion does NOT raise `CCNE1`.**

Group assignment read from GEO's own `!Sample_description` **"Library name:"** field — **A = empty
vector, B = HA-CIC(ex20)::NUTM1(ex6), D = HA-CIC::DUX4**. **Established from the record, not inferred.**

**`K-54-A0` passed with the largest positive control this lane has ever recorded.** Under ectopic
CIC::DUX4 / CIC::NUTM1, on the provider's log2-CPM: *ETV4* **+8.21 / +8.42**, *ETV5* **+7.94 / +8.35**,
*SPRY4* **+8.97 / +10.04**, *DUSP6* **+6.09 / +7.17**, *ETV1* **+3.62 / +4.69**. Housekeeping: **0 of 5
movers** (max |Δ| 0.28). The gate's strict "BOTH fusions" clause passed.

**Then the result.** In that same system, with the ETS module moving **six to nine log₂ units**:

| gene | ectopic CIC::DUX4 | ectopic CIC::NUTM1 | EV median CPM | past the ±1.0 bar? |
|---|---|---|---|---|
| ***CCNE1*** | **+0.5723** | **+0.5375** | 29.55 | **NO** |
| *CCND2* | **+0.0446** | −0.0842 | 41.52 | **NO** |
| *POLE* | **+0.9200** | +1.0269 | 234.66 | **NO** (DUX4), marginal (NUTM1) |
| *CCND1* | +1.4375 | +2.2666 | 84.50 | **yes** — the only one |
| *CDK2* | −0.0567 | −0.1031 | 117.85 | no |
| *MYC* | −0.1181 | +0.0088 | 198.57 | no |
| *E2F1* | +0.0497 | −0.0014 | 96.41 | no |
| *WEE1* | +0.0681 | +0.4738 | 66.90 | no |
| **20-gene replication panel** | **every gene \|Δ\| < 0.27** | same | — | **0 of 20** |

Primary and secondary statistics agree throughout (`CCNE1` +0.5461 primary vs +0.5723 secondary), so this
is not a pseudocount artefact.

**`K-54-A2` closes the escape hatch.** The pre-declared worry was that 293T (SV40 large T / adenoviral
E1A; RB and p53 compromised, E2F de-repressed) would have `CCNE1` at its ceiling, making a flat result
uninformative. **It does not.** `CCNE1`'s empty-vector median is **29.55 CPM — the 30.10th percentile**
among the 10,055 genes at CPM ≥ 10. **There was roughly 70 percentiles of headroom and the fusion did
not use it.** The ceiling is **excluded as the explanation**, by a probe declared before the answer was
seen.

⚠ **`K-54-A1` is reported as it fired — `INDETERMINATE` on the letter — and the label's own words
("ceiling not excluded") are now contradicted by `K-54-A2`. The bar is NOT retrospectively moved**
(the Sim 47 `D-47-3` precedent). The substantive reading is in §3e.

**Independent concordance, recorded as corroboration of the computation and NOT as a second night:** the
V3 lane opened the same series tonight and reached **+0.54 (CIC::NUTM1) / +0.57 (CIC::DUX4)** — the same
numbers, from the same data, having **inferred** the column mapping from the positive controls where this
lane **read it from GEO's `Library name:` field**. Two agents, two routes to the mapping, identical
result. **Same data on the same night is not an extra night**, and V3 explicitly left `CCNE1` on this
series to this lane.

### 3b. Arm B — DUX4 occupancy. **The `CCNE1` promoter IS bound — and it is the weakest of five.**

`K-54-B0` passed: *ETV4* **7.23–8.09**, *ETV5* **6.74–10.75** against the matched Input in both lines
(bar ≥ 2.0); gene desert `chr4:35,000,000-35,002,000` — **verified live to contain zero
`ncbiRefSeqCurated` genes within ±250 kb** — gave **0.37–1.01** (bar < 1.5).

**DUX4 / matched-Input mean-coverage ratio, TSS ± 2 kb, hg19, TSS fetched live from UCSC:**

| locus | CDS1 rep1 | CDS1 rep2 | CDS2 rep1 | CDS2 rep2 | reading |
|---|---|---|---|---|---|
| ***POLE*** | **20.62** | **17.73** | **64.18** | **30.84** | the most heavily occupied locus tested, by ~5× |
| *ETV5* | 10.75 | 9.36 | 6.74 | 7.99 | canonical |
| *DUSP6* | 9.09 | 8.65 | 9.76 | 5.50 | canonical |
| *ETV4* | 7.25 | 7.34 | 8.09 | 7.23 | canonical |
| *CCND2* | 4.92 | 4.57 | 3.48 | 5.43 | occupied |
| ***CCNE1*** | **4.22** | **2.71** | **3.29** | **2.35** | **occupied — and the weakest of the five** |
| gene desert | 0.85 | 1.01 | 0.37 | 0.72 | negative control |

**`K-54-B1` = `OCCUPIED`** (4 of 4 ≥ 2.0). So `CCNE1` is a **bound** locus, consistent with PMID 31329165's
"direct, neomorphic" claim — **but at the bottom of the occupancy range**, 2–4× below the ETS targets and
~10× below *POLE*.

⚠ **Three bounds on this arm, declared with it.** The bigWigs are **CPM-normalised by `bamCoverage`, not
spike-in normalised**, so only the ratio to the **matched Input** is defensible — absolute heights are
not comparable across tracks. It is **one window per gene**, not the whole locus: a negative would not
have excluded occupancy elsewhere, and this positive does not locate a functional element. And the ChIP
antibody is against **DUX4**, i.e. the fusion's C-terminal moiety, in lines where the only DUX4 is the
fusion — appropriate here, but it is not a CIC antibody.

**⚠ `RELAY TO ORCHESTRATOR` and to the V2 lane: *POLE* is the single most heavily DUX4-occupied locus of
the six tested (17.7–64.2× over matched Input).** This is an **independent corroboration of PMID
40760094's "direct regulation of *POLE*" by a different assay class** — occupancy, where Sim 49 had
abundance and knockdown. **Flagged, not claimed: it is a V2 / DDR datum, not a V1 one**, and it does not
alter Sim 49's conclusion that *POLE*-high ⇒ chemo-resistance is `UNSUPPORTED` in both directions.

### 3c. Arm C — `CCNE1`'s fall does **not** exceed the replication programme (METHOD only, **no night**)

`K-54-C0` reproduces Sim 49's `GSE248116` figures **8 of 8 to 0.0000**. **It is a gate and credits no
night.**

| contrast | `CCNE1` | replication-panel median | **margin** | beyond −0.5? |
|---|---|---|---|---|
| CDS1/Q | −2.6504 | −1.5188 | **−1.1316** | **YES** |
| CDS1/S | −1.5831 | −1.2105 | −0.3726 | no |
| CDS2/Q | −1.4145 | −1.0517 | −0.3628 | no |
| CDS2/S | −1.2069 | −1.2513 | **+0.0445** | no |

**`K-54-C1` = `NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME` — 1 of 4 against a bar of 3 of 4.**
**Sim 49's *POLE* margins on the identical test were −2.2810 / −0.5678 / −0.7099 / −0.6686 — 4 of 4.**
So on the one axis where *POLE* was clean, `CCNE1` is not: in three of four contrasts `CCNE1` falls
**no further than the average replication gene**, and in one it falls slightly **less**.

**Robustness, computed because the verdict could have been an artefact of panel choice:** across three
panel definitions the margin reaches the bar in **1, 2 and 1 of 4** contrasts respectively. **No choice
reaches 3 of 4. The verdict does not depend on the panel.**

### 3d. Arm D — the CDK2-inhibitor arm. **⚠ The expected arrest signature did NOT appear, and my prior was 0.90.**

`K-54-D0` passed: 3 vs 3 per line from GEO's own sample titles; **0 of 5** housekeeping movers;
**9,258** and **8,739** genes at control CPM ≥ 10 (bar ≥ 7,000).

| | CIC01 | CIC02 |
|---|---|---|
| **20-gene replication-panel median** | **+0.0392** | **+0.2079** |
| *MYC* | −0.0915 | −0.1930 |
| *E2F1* | −0.0379 | +0.2069 |
| *MKI67* | −0.1543 | +0.1150 |
| *CCNE1* (exploratory, `K-54-D2`, no bar) | +0.3582 | +0.7174 |

**`K-54-D1` = `ARREST_SIGNATURE_NOT_ESTABLISHED_on_this_bar`.** The panel median moves in the **wrong
direction** in both lines. Nothing in the replication programme, and nothing in *MYC*, moves past the
bar at 200 nM in the authors' own deposited RNA-seq.

⚠⚠ **This does NOT refute PMID 42972022, and I am not claiming it does. Four reasons, each a reason the
RESOURCE rather than the paper is the limit, and three of them are things the GEO record does not
state:**

1. **Treatment duration is NOT ESTABLISHED.** `GSE291596` carries **no `!Sample_treatment_protocol`, no
   `!Sample_growth_protocol` and no exposure time** at sample level — checked directly. A CDK2 inhibitor
   acts on **RB phosphorylation**, a post-translational event; an arrest can be fully underway before the
   transcriptional consequence appears. **Without a timepoint this arm cannot distinguish "no arrest"
   from "too early to see it", and it does not try to.**
2. **Transcript is not cell cycle.** The paper's arrest claim rests on **functional** assays; a
   replication-panel median is not a proliferation assay, a Ki-67 or a flow cytometry profile.
3. **I tested the wrong panel for the MYC claim.** My 20 genes are Sim 49's **replication** panel, chosen
   so arm C would be comparable to Sim 49. **"MYC oncogenic programs" is a MYC-target-signature claim and
   this panel does not test it.** Reported as a limitation, not as a negative.
4. **A different quantity.** The authors' own processing — stated in the GEO record — filtered to **the
   top 10,000 expressing genes** and used **PyDESeq2**; this arm is a panel median on CPM with a +1
   pseudocount. ADR-0030: **a different estimator is a different quantity, not a failed reproduction.**

**The consequence for the hazard call is the one that matters, and it goes AGAINST this lane's
expectation.** `K-54-D1` was written so that its *expected* outcome would produce a **caution**. It did
not fire. **So this lane does NOT get to report "CDK2i is a demonstrated BLUNT hazard" tonight.** The
hazard stays a **mechanistic inference from the authors' own words** — `GSE291596`'s design statement
*"Concomitant with RB1-mediated proliferative arrest"* and PMID 42972022's *"inhibits tumor cell
proliferation"* — tier `Preclinical-Cell` for the arrest itself, and **`UNEXAMINED` on the alkylator
axis**. The pre-registration did its job by stopping a conclusion the lane wanted.

⚠ **Also NOT ESTABLISHED from the record: which of `CIC01` / `CIC02` carries CIC::DUX4 and which carries
CIC::NUTM1.** The GEO characteristics give only *"cell line: CIC01/CIC02"* and *"cell type: sarcoma"*.
`CCNE1`'s DMSO level differs ~8.7× between them (**281.80** vs **32.35** CPM) and **this lane cannot say
which fusion sits on which side of that difference.** A full-text read would settle it; it was not done.

### 3e. ⚠ Two defects in THIS run, recorded and not quietly fixed (ADR-0025 §1)

| # | Defect | How it surfaced | Disposition |
|---|---|---|---|
| **D-54-1** | Arm C crashed: `int()` on the value `'244.56'`. **`GSE248116_All_samples_data_counts.tsv.gz` is named "counts" but is NOT a pure integer matrix — 81,453 of 578,200 values are non-integer** | an unhandled `ValueError` on first execution | Parse widened to `float`. **The file's nature is recorded rather than glossed**; `K-54-C0` then adjudicated same-quantity and passed to 0.0000, so the estimator is unaffected |
| **D-54-2** | **FREE CHOICE 9 was FALSE as written.** It declared "the SAME 20 genes Sim 49 used, unchanged"; the list actually written **differed from Sim 49's `REPL_PANEL` on 9 of 20 genes** | **`K-54-C0` caught it** — the `CCNE1` leg reproduced to **0.0000** while the panel leg missed by 0.028–0.138. That signature (same pipeline, one quantity exact, another off) is precisely what ADR-0030 says to check before calling a figure wrong | **Sim 49's figures are NOT challenged and NOT retracted.** `PANEL` replaced with Sim 49's list verbatim from `run_sim49.py` line 147; the wrong list retained as a published sensitivity. ⚠ **This is a defect in MY pre-registration, not in Sim 49, and the honest lesson is that "the same panel as Sim N" is not a declaration — the gene list is.** Had the reproduction gate not existed, arm C would have silently compared `CCNE1` against a panel Sim 49 never used |

---

## 3f. The synthesis — and ⚠ the answer is NOT the one night 19 predicted

**Night 19 predicted "read-out". The declared prior was 0.93. The result is more interesting than
either, and the three independent arms disagree with each other in a way that is itself the finding.**

| test | `CCND2` (Sim 47) | *POLE* (Sim 49) | ***`CCNE1`* (tonight + prior)** |
|---|---|---|---|
| falls on knockdown, `GSE60740`/`IB120` | **NO — +0.0926, unexplained** | yes, −4.9904 | **yes, −2.6178** |
| falls on knockdown, `GSE248116` (4 contrasts) | yes, 4/4, −1.2532 | yes, 4/4, −1.8491 | **yes, 4/4, −1.4988** |
| **exceeds the replication panel** | not computed | **YES — 4 of 4** | **NO — 1 of 4** |
| **raised by the fusion ALONE (gain-of-function)** | **NO — +0.0446** | **NO — +0.9200, sub-bar** | **NO — +0.5723, ceiling excluded** |
| **promoter DUX4-occupied** | yes, 3.5–5.4 | **yes, strongest, 17.7–64.2** | **yes, weakest, 2.4–4.2** |

**Three things follow, and they must not be collapsed into one sentence.**

**(1) The pattern's DIRECTION holds for a third time — no branch-elevated cell-cycle node has survived
as an independent throttle.** `CCND2`, *POLE* and `CCNE1` have each now been taken past the branch
elevation that made them attractive, and **none of the three is an independent throttle this vector could
pull.** That is three for three.

**(2) But `CCNE1` does NOT collapse to a read-out the way *POLE* did, and saying so would be false for at
least one of the three.** Be exact: `CCND2` **failed to fall in `IB120`** (+0.0926) and that discordance
is *still* unexplained with saturation excluded; *POLE* fell in **both** providers **and** beyond the
replication panel **and** is the most occupied locus; `CCNE1` falls in **both** providers but **does not
exceed the replication programme** (1 of 4) and **is not raised by the fusion alone**. **Three results,
three different shapes.** The register's binary — independent throttle *vs* driver-contingent read-out —
**does not have a word for what `CCNE1` is**, and the honest third state is:

> **`CCNE1` is fusion-DEPENDENT but not fusion-SUFFICIENT.** Removing the fusion lowers it, in two
> providers. Adding the fusion to a cell that lacks the rest of the context does **not** raise it, in a
> system where the fusion's canonical ETS targets move 6–9 log₂ units and where the ceiling explanation
> is empirically excluded. Its promoter is bound, but weakly relative to those targets. **It is a
> context-dependent downstream node, not a direct immediate output.**

**(3) The generalisation is bigger than `CCNE1`, and it is new tonight.** Arm A read **all three** nodes
plus the whole replication panel on the gain-of-function axis at once. **Not one of the 20 replication
genes, and none of `CCNE1` / `CCND2` / *POLE* / `CDK2` / `MYC` / `E2F1`, moves past the ±1.0 bar under
ectopic CIC::DUX4 — while *ETV4*, *ETV5*, *SPRY4*, *DUSP6* and *ETV1* move +3.6 to +9.0.** The fusion's
**direct, immediate, context-independent output is the ETS/ETV de-repression module**; the cell-cycle and
replication programme is a **downstream, context-dependent consequence that ectopic fusion expression in
a non-permissive cell does not reproduce at all.**

**What this does NOT show, stated as strongly as the result.** It does **not** show that the fusion fails
to drive `CCNE1` in sarcoma cells — the knockdown data show it does. It does **not** refute PMID 31329165's
direct-target claim — arm B's occupancy supports it. It does **not** say the cell-cycle nodes are
irrelevant. And **one immortalised embryonic-kidney line at 48 h, `n_patients` = 1 by construction, is a
single non-permissive context**, not a demonstration that no context short of sarcoma would work.

### 3g. ⚠ The methodological consequence — the cheap test night 19 recommended is now SATURATED

Night 19's standing recommendation was *"take any attractive 'independent' branch elevation to a second
knockdown provider first."* **It has now returned the same answer three nights running.** On its fourth
use it would be a near-certain confirmation of a near-certain prior, which is close to no experiment at
all — the project's own standard, that a confirmation at prior 0.93 is worth very little.

**Tonight's two genuinely informative arms were the orthogonal ones**, and they cost about the same:
**gain-of-function direction** (arm A — which discriminated `CCNE1` from the ETS module, something no
amount of knockdown data could) and **the margin over a proliferation panel** (arm C — which separated
`CCNE1` from *POLE* on the one axis the knockdown axis cannot see). **Proposed replacement default, for
the handoff: a branch-elevated cell-cycle node should be presumed a context-dependent downstream
correlate, and the discriminating tests are (a) does the fusion alone raise it, and (b) does it move
beyond the proliferation programme — not another knockdown provider.**

---

## 3h. ⚠⚠ The night's most consequential finding came from the FOOD specialist, not from the sim

**Cyclin E1 PROTEIN is high in 61.5% of unclassified `EWSR1−`/`CIC−` round-cell tumours — the closest
published stratum to the index phenotype that exists.** `PMID 38703529`, *Ann Diagn Pathol* 2024, DOI
`10.1016/j.anndiagpath.2024.152320`, *"Differential cyclin-E1 expression in CIC-rearranged sarcoma"* —
surfaced by this lane's Food specialist and then **read live from NCBI by me** before it was used.

| group (tissue microarray, 40 small round cell tumours; cyclin E1 IHC + `EWSR1` and `CIC` break-apart FISH) | n | **cyclin E1 high** |
|---|---|---|
| CIC-rearranged sarcoma | 5 | **80 %** |
| **unclassified (`EWSR1−` / `CIC−`)** | **13** | **61.5 %** |
| Ewing sarcoma | 22 | **4.5 %** |

p < 0.001 across the three groups. Sensitivity/specificity of high cyclin E1 for detecting non-Ewing
cases: 95.5 % / 66.7 %. **Correlation with survival was NOT statistically significant** — say that
whenever this row is quoted.

**Why this is the most important thing in tonight's file.** Every other number in this summary is about
the **CIC branch** and is **driver-contingent**, applying to ~0.36–0.42 of the posterior and silent on
D4/D5. **This one is measured in the fusion-NEGATIVE unclassified group — which is where the index
phenotype actually sits** — and it is **protein, by IHC, in human tissue**, not transcript in a line.

**And it meets tonight's sim result from the opposite side.** If `CCNE1` were purely a fusion read-out,
the fusion-negative unclassified group should look like Ewing (4.5 %). **It does not — it looks like
CIC-rearranged sarcoma (61.5 % vs 80 %).** That is exactly what "fusion-dependent but not
fusion-sufficient, context-dependent" predicts: the node reaches a high state by more than one route.

**⚠ The obvious objection, and it does not dissolve the result.** "Unclassified `EWSR1−`/`CIC−`" is
assigned by **break-apart FISH**, which `CASE-BASELINE.md` §2 documents at a **14–43 %** false-negative
rate for *CIC*. So some of those 13 may be **cryptic CIC-rearranged**. Taking the **worst case for this
finding** — the full 43 % — gives ≈5.6 of 13 cryptic cases; even if **every one of them** were cyclin
E1-high, that leaves ≈2.4 of the 8 high cases among ≈7.4 genuinely fusion-negative tumours, i.e.
**≈32 %, still ~7× the Ewing rate.** **The result survives its own strongest objection, with a smaller
margin.** `[VERIFY]` — abstract-level; the full text was not read, and n = 13 with 5 CRS is small.

**What it is NOT.** Not a dependency (expression is not dependency — the lane's standing rule from
`L-V1-UBE3A-NOT-ENRICHED`). Not a drug response. Not a survival signal — the paper says so. Not an
answer to K1. And **not an argument for a CDK2 inhibitor in this phenotype** — see §8.

---

## 4. `L-V1-CDK-BRANCHDIFF` — **stays HELD at `CORROBORATED`. Not re-litigated, and NO dataset is named.**

The orchestrator's night-18 decision stands and this lane does not reopen it. Both night-19 lane leads
independently found `GSE245914` does not promote it (one-sample CIC-DUX4 arm ⇒ no within-branch variance,
contrast not estimable; 6 of 6 PDX against an outstanding need for a **primary-tumour** comparator), and
Sim 51 searched GEO and ArrayExpress and found no series satisfying all three clauses. **Tonight adds
nothing to that search and names no replacement dataset** — the orchestrator ran the GEO `db=gsm`
sample-level sweep (Sim 53) and relayed that **`K-53-A1` does not fire**, so there is no new comparator
from GEO either.

**⚠ But tonight does change what the row MEANS, and the orchestrator should see this before any future
promotion call.** Reason 3 of the hold was that Sim 47 *"demoted `CCND2` from a V1 rationale to a
downstream, fusion-driven read-out"*, i.e. *"a marker, not a throttle"*. **Tonight extends that to the
row's other half: `CCNE1` is also not a throttle** — and the gain-of-function arm shows the whole
cell-cycle module is **downstream and context-dependent**, not a direct fusion output. **So both genes
named in `L-V1-CDK-BRANCHDIFF` are now markers rather than throttles.** That is an argument for keeping
the row held **on its therapeutic reading**, and it is independent of the comparator confound that
motivated the hold. The *elevation* is unaffected and still replicates.

**Proposed status: unchanged — `CORROBORATED`, HELD, 3 nights, no night credited tonight.** The revisit
trigger is unchanged: a CIC-DUX4 vs EWSR1::ETS Ewing **primary-tumour cohort on ONE platform**.

## 5. `GSE291596` and the trials — opened, and the collision is at the TARGET, not the disease

**`GSE291596` is opened, read at sample level, and its paper is found: PMID 42972022**, *Communications
Medicine* 2026, DOI `10.1038/s43856-026-01956-1`, *"Co-targeting CDK2 and CDK9 inhibits MYC oncogenic
programs and has anti-tumor effects in CIC-rearranged sarcoma"* — abstract read live 2026-12-30. The
series is **12 samples**: `CIC01` and `CIC02` × DMSO / tagtociclib (PF-07104091) 200 nM × 3 replicates.
Patient-derived lines and matching xenografts from **CIC::DUX4 and CIC::NUTM1** tumours. Results in §3d.

**Live registry status, 2026-12-30T05:36:00Z (ClinicalTrials.gov API v2):**

| NCT | Status as served | What it actually enrols |
|---|---|---|
| **`NCT05252416`** (VELA, BLU-222) | **TERMINATED**; **`whyStopped` is null — the registry gives NO stop reason and none is inferred.** Phase 1, **50 actual**, last update 2026-12-20 | ⚠ **Conditions: advanced solid tumours, HR+/HER2− breast, ovarian, endometrial, gastric, oesophageal adenocarcinoma, carcinosarcoma, and *CCNE1 Amplification*. It does NOT enrol CIC-rearranged or round-cell sarcoma.** |
| **`NCT06414434`** | **ACTIVE_NOT_RECRUITING**. Phase 1, 24 estimated, last update 2026-06-29 | **BTX-A51 in liposarcoma or CIC-rearranged sarcoma** — confirmed as the only trial naming this disease |
| query `intr=tagtociclib` | **0 studies returned** | a claim about this query on this date (ADR-0026), not about the world |
| query `cond=sarcoma` + `intr=CDK2` | `NCT05905341` **WITHDRAWN** (PF-07224826) · `NCT05252416` **TERMINATED** | — |

**The precise statement about the collision.** `GSE291596`/PMID 42972022 and `NCT05252416` meet **at the
target — CDK2 / cyclin E1 — and not at the disease.** VELA was a **`CCNE1`-amplification-selected**
trial in epithelial tumours; it is terminated with **no stated reason**, and *"terminated"* in a registry
is not a safety signal, not an efficacy signal, and not transferable to a sarcoma. **The honest
translational-feasibility reading of the CDK2 axis in THIS disease:**

- **CDK2 leg — `F4`, no sarcoma vehicle.** Unchanged from the mandate's standing position. The only two
  sarcoma-condition CDK2 trials found are **WITHDRAWN** and **TERMINATED**; `tagtociclib` returns **0**
  trials under this query. ⚠ **`NCT05905341` WITHDRAWN and `NCT05252416` TERMINATED are two independent
  attrition events on the CDK2 axis, and neither has a stated reason — that is an `R`-reason pattern
  worth recording and NOT a mechanism conclusion.**
- **CDK9 leg — `F3`**, `NCT06414434` ACTIVE_NOT_RECRUITING, **the only trial naming CIC-rearranged
  sarcoma.** BTX-A51 is not a selective CDK9 inhibitor (it is a multi-kinase CDK9/CK1α/GSK3β agent)
  `[VERIFY]` — not re-verified tonight.
- **The ADR-0021 compartment caveat hits both nodes equally**: `CASE-BASELINE.md` §4 places cell-cycle
  agents on the **chemo-sensitive cycling bulk**, which chemotherapy has already solved twice, **not on
  the persister reservoir that actually seeds relapse.**

## 6. PREPRINT P1 — CDKN2A/B. **Used as a prompt. It does not support anything, and the check came back "silent".**

The item: *"CDKN2A/B Deletion Predicts Overall Survival in Gastrointestinal Stromal Tumor"*, doi
`10.64898/2026.12.21.26371195`. ⚠ **Europe PMC lists it as posted 2026-12-22, not 2026-12-30** — a date
correction. **It is a preprint (not peer reviewed), GIST is not a round-cell sarcoma, and a survival
association is not a dependency.** It is used here only to ask a direction question.

**What is actually known about CDKN2A/B in CIC-rearranged / round-cell sarcoma (specialist's search, and
it is a search claim, not a world claim):**

- **No recurrent CDKN2A/B deletion is reported in CIC-rearranged sarcoma.** The genomic series describe a
  low variant burden, and **PMID 40542203's main text names *ARID1A*, not CDKN2A**, as the recurrent
  variant. Tier `Preclinical-Cell` / genomic-series descriptive, `[VERIFY]` (abstract and main-text level).
- **One counter-instance: a single case with two-copy CDKN2A loss, PMID 27664537.** `[VERIFY]`. One case
  is a case, not a rate.
- **No locus-specific methylation or p16 IHC data were found** in the sources searched. **NOT SEARCHED:**
  cBioPortal, the Supplementary tables of PMID 40542203, ICGC/TARGET.
- **Deletion IS recurrent elsewhere in the family** — 6–32% of Ewing, and frequent in BCOR-rearranged
  tumours `[VERIFY]`. That matters for driver applicability: **a CDKN2A-deletion finding would point
  toward D4 (BCOR-altered) rather than D1.**

**This lane's own data point AWAY from deletion on the CIC branch** — `CDKN2A` **+1.9523** in 14 CIC-DUX4
primary tumours vs 7 EWSR1-NFATc2 (Sim 47), **+0.8821** in GSE165032 models, and tonight **−0.0717** under
ectopic CIC::DUX4 (i.e. unmoved by the fusion) — **so the literature and the data agree by SILENCE, which
is the weakest form of agreement there is.** ⚠ **The specialist flagged the right objection against its
own conclusion: a positive `CDKN2A` Δ would appear even if the COMPARATORS carried deletions.** The
discriminating test is **per-tumour `CDKN2A` expression against the detection floor in the 14 CIC
primaries**, which is runnable on data already on disk and **was not run tonight.** Logged as a cheap open
item, not as a result.

**Phenotype lens:** `UNEXAMINED`. A prognostic association in GIST says nothing about an alkylator
response in a round-cell sarcoma, and this lane will not pretend otherwise.

## 7. The regular V1 pass — three specialists (`model: sonnet`), **reconciled, not concatenated**

Spawned in parallel with `model: sonnet` named explicitly: **Food** (`n20/food-sources.md`), **Supplement**
(`n20/compound-pharmacology.md`), **Bioavailability** (`n20/bioavailability.md`). All three were scoped to
**the G1/S axis and the arrest-hazard class** — new since night 18 — and told not to regenerate §3/§3a/§3b/
§3c or the curcumin row. **The merge below keeps the strongest tier per compound and carries the
Bioavailability specialist's concentration verdict onto what the other two recommend, as the mandate
requires. Three findings survive reconciliation; most candidate compounds do not.**

### 7a. ⭐ The one that matters — and it is a **human tissue, protein-level** datum in the **right stratum**

Already reported in **§3h**: **PMID 38703529**, cyclin E1 IHC high in **61.5% of unclassified
`EWSR1−`/`CIC−`** round-cell tumours (n = 13) vs **4.5% of Ewing** (n = 22) and **80% of CIC-rearranged**
(n = 5), p < 0.001; survival correlation **not significant**; survives the FISH-false-negative objection
with a reduced margin (~32% vs 4.5% in the worst case). **Found by the Food specialist while searching
for a dietary cyclin-E handle — i.e. the lane's most phenotype-relevant result of the night came out of
the dietary track, which is the track this vector usually discounts.**

### 7b. The arrest-hazard class is **real, is NOT unconditionally antagonistic, and is bounded by exposure**

The three specialists converged on one reconciled picture, and the reconciliation changes the standing
hazard framing rather than repeating it:

1. **The class exists.** EGCG, resveratrol, silibinin, berberine, fisetin, lycopene, indole-3-carbinol
   and 1,25-D₃ have molecularly resolved **G1 / G1-S arrest** (p21 and p27 up; cyclin D/E–CDK2/4/6 down)
   at **10–200 µM** in vitro. Tier `Preclinical-Cell`.
2. **⚠ The sign is SCHEDULE-dependent, not fixed — this is the correction to the lane's own framing.**
   At drug grade the arrest→cytotoxic interaction is **RB- and schedule-dependent: concurrent dosing
   antagonises, arrest-then-washout SENSITISES**, including **in RB-positive sarcoma lines with
   doxorubicin (PMID 28619757)** `[VERIFY]`, and **RB-null cells are not protected.** So "arrest ⇒ blunt"
   is **an unconditional claim this lane should stop making**; the conditional claim is "**concurrent**
   arrest ⇒ blunt".
3. **The joint-experiment cell is MIXED, not one-directional.** Of ~17 supplement × cytotoxic pairings
   read: **calcitriol and fisetin each ENHANCED cyclophosphamide in vivo**; the in-vivo blunting results
   are **curcumin → cyclophosphamide (ROS/JNK, PMID 12097302)** and **genistein → cisplatin**, and
   **neither of those is an arrest mechanism**; polyphenols antagonised methotrexate and 6-MP, which are
   S-phase-dependent but **not part of VDC/IE**. ⚠ **The empty cell is exact: no experiment anywhere holds
   G1 arrest as the manipulated variable against an alkylator in a sarcoma.** `UNEXAMINED`.
4. **⭐ And the exposure ceiling bounds the hazard and the benefit TOGETHER — the symmetry is the
   finding.** Arrest needs **≥ 25–100 µM**; measured human **tumour or target-tissue** totals at
   **systemic** sites are **≤ ~0.2 µM-equivalent** (EGCG breast ~0.007, EGCG prostate ~0.04, curcumin
   glioblastoma ~0.15, sulforaphane skin ~0.19). The high tissue numbers are all in compartments a lung or
   soft-tissue nodule does not share (colorectal curcumin ~8–128 µM-eq, colorectal resveratrol 674 µM-eq,
   i.e. **gut-lumen and portal** exposure). **No human tissue-concentration datum exists for lung, bone or
   sarcoma for any of these compounds.** Verdict, with the specialist's confidence: **no oral dietary or
   supplement compound has been shown to impose a CDK4/6-inhibitor-magnitude arrest in human tumour
   tissue — 0.90**, and **≤ 0.05 (judgement, not computed) that any does so in a systemic metastatic
   sarcoma nodule**. **Symmetry confidence 0.80.**
   ⚠⚠ **The bound applies to the ARREST route ONLY.** The non-arrest BLUNT routes carried from night 18
   — **curcumin's ~1 µM ROS/JNK effect** and the Nrf2/ALDH axis — operate **one to two orders of magnitude
   BELOW** the arrest concentration and are **NOT bounded by this finding.** **Quoting the ceiling as if
   it retired the curcumin hazard would be wrong.**
5. **The instructive counter-example, kept because it cuts against the ceiling argument:** in colorectal
   tissue **resveratrol exceeded its own in-vitro arrest concentration ~7×, and Ki-67 fell only 5%
   (P = 0.05).** **Reaching the concentration did not produce the effect** — which is a *second*,
   independent reason to doubt the dietary arrest route, and a reason not to over-trust concentration
   arithmetic in either direction.

### 7c. ⚠ A new BLUNT datum on the backbone — and it is **not** on the alkylator limb

**PMID 26055805** (*J Cancer Res Clin Oncol* 2016, read live by me): **resveratrol INHIBITED etoposide-
and vincristine-induced cell death in three Ewing sarcoma lines** (WE-68 p53-wt, SK-ES-1 p53-mutant,
SK-N-MC p53-null — **so the effect is not p53-contingent**), while the synthetic SIRT1 activator SRT1720
**enhanced** it; combination-index analysis validated the opposing directions.

**Why this matters and exactly how far it goes.** It is **in the Ewing/round-cell family (P1)**, on **two
of the five VDC/IE backbone agents**, and it is a **pharmacodynamic** antagonism, not a PK one. ⚠ **But
etoposide and vincristine are NOT alkylators**, so against *the specific response this phenotype
demonstrated* — >95% necrosis to VDC/IE and a complete radiographic response to four cycles of ifosfamide
— **the alkylator limb is `UNEXAMINED`.** Concentrations are `[VERIFY]` (abstract only); free Cmax is
**~73× below** the S-phase-arrest concentration and parent resveratrol was **undetectable in human
prostate tissue**, so the transfer bound is the same one as §7b.4.

### 7d. What the specialists found and this lane is **declining to carry**

Honesty over completeness. **Orientin** (docking-led only, not ranked), **flavonoid CHK1 binders**
(docking-predicted and then **failed their own assay**, IC50 > 30 µM, PMID 43191504), **quercetin → WEE1
via miR-16-5p** (lung cancer cells, one lab, the only dietary WEE1 link found and far too thin to rank),
and **indole-3-carbinol's cyclin-E mechanism** (the mechanism is carried by I3C, which is **undetectable
in human plasma**, and its dimer DIM does **not** reproduce the elastase inhibition). **No dietary direct
WEE1 or CHK1 inhibitor was found** in the sources searched. **These are recorded so a later night does
not re-discover them as new.**

## 8. The phenotype lens — BLUNT / PROTECT / UNTOUCHED, per lead

**The subtype studied is the chemo-RESPONSIVE one: >95% necrosis to VDC/IE and complete radiographic
response of relapsed lung nodules to four cycles of ifosfamide.** Every lead advanced tonight carries a
call. **`UNEXAMINED` is kept strictly separate from `UNSUPPORTED`.** **Disease-level reasoning only —
nothing below is about a person, a regimen, a dose or timing** (`SCOPE.md`).

| # | Lead | Call | Conf. | Basis |
|---|---|---|---|---|
| 1 | **`CCNE1` fusion-dependent-not-sufficient** (new) | **`UNEXAMINED`** | — | Transcript + occupancy only. **No pharmacology attached, so there is nothing to blunt or protect.** Not `UNSUPPORTED` |
| 2 | **Cyclin E1 protein high in fusion-negative round-cell tissue** (PMID 38703529) | **`UNEXAMINED`** | — | IHC in archival tissue; **the paper's own survival correlation was not significant** and no chemotherapy axis was examined |
| 3 | **CDK2-inhibitor arrest (tagtociclib)** | 🔴 **BLUNT-risk UNDER CONCURRENCY ONLY** — ⚠ **amended, see §8c** | **0.45** — *mechanistic inference only, and the mechanism is itself conditional* (reduced from 0.55 after V3's relay) | **`K-54-D1` DID NOT FIRE**, so this is NOT supported by tonight's data. The call rests on the authors' own words (*"RB1-mediated proliferative arrest"*, *"inhibits tumor cell proliferation"*, PMID 42972022 / `GSE291596`). **The alkylator-combination experiment is `UNEXAMINED`.** ⚠⚠ **Concurrency- and sequence-dependent, mechanism-level: concurrent arrest antagonises, arrest-then-release may SENSITISE** (§7b.2, §8c). **The same qualifier now applies to the standing CDK4/6i `salvage-0001 S-A3` instance, which is a concurrency hazard and not a class property** |
| 4 | **The fusion's direct output is the ETS module, not the cell cycle** (new) | **`UNEXAMINED`** | — | A statement about transcriptional wiring. No intervention, nothing to blunt |
| 5 | ***POLE* is the most DUX4-occupied locus** (V2 relay) | **`UNEXAMINED`** | — | Occupancy. Sim 49 already found *POLE*-high ⇒ resistance **`UNSUPPORTED` in both directions** |
| 6 | **Resveratrol antagonises etoposide + vincristine in 3 Ewing lines** (PMID 26055805) | 🔴 **BLUNT** on **etoposide and vincristine**; **`UNEXAMINED`** on the alkylator limb | **0.70** that the observation is real (`[VERIFY]`, abstract); **~0.15** that it transfers at achievable exposure | P1, pharmacodynamic, p53-independent across three lines. **Two backbone agents — but not the limb this phenotype's CR was on** |
| 7 | **The arrest route cannot be reached orally** (new, bioavailability) | ⚪ **UNTOUCHED** *at achievable exposure* | **0.90** / ≤0.05 at a systemic site | **Bounds the hazard and the benefit together.** ⚠ **Does NOT bound the non-arrest routes** (curcumin ~1 µM, Nrf2/ALDH) |
| 8 | **CDKN2A/B in CIC sarcoma — literature silent** | **`UNEXAMINED`** | — | A prognostic association in GIST is not an alkylator-response claim |
| 9 | **Checkpoint-abrogating class (WEE1i) ≠ arrest class** (relay to V3) | 🟢 **PROTECT / potentiating-leaning**; **`UNEXAMINED`** as tested in this class | **0.72** on direction (raised from 0.65 by V3's PMID 27324022 relay, §8a) | WEE1i forces damaged cells through G2/M. ⚠ **Narrowed by V3's relay — §8a** (4-HC + AZD1775 synergy in RMS; **not** ifosfamide, **not** this class, **not** in vivo). ⚠ **Accepted as a DIRECTION, not a rule — §8c.** Overlapping myelotoxicity is the documented hazard, **not antagonism** |
| 10 | `L-V1-CDK-BRANCHDIFF` (carried, no night) | ⚪ **UNTOUCHED** | unchanged | Transcript measurement, no pharmacology |
| 11 | `L-V1-POLYPHENOL-EXPOSURE-DROP` (carried, no night) | 🔴 **BLUNT** | **0.90** real / **≤ ~0.10** transfer — **never quote one without the other** | Unchanged across 17 nights |
| 12 | `L-V1-CURCUMIN-ALKYLATOR-BLUNT` (carried, no night) | 🔴 **BLUNT** | 0.70 / 0.25 transfer | ⚠ **Explicitly NOT bounded by §7b.4** — it is a ~1 µM ROS/JNK effect, not arrest |

**Counts — 12 leads: 🔴 BLUNT 4 · 🟢 PROTECT 1 · ⚪ UNTOUCHED 2 · `UNEXAMINED` 5.**
(Lead 6 is counted once, as BLUNT, with its alkylator limb `UNEXAMINED`; lead 9 is counted once, as
PROTECT, with its tested-axis status `UNEXAMINED`. Leads 10–12 are carried and credited **no night**.)

### 8a. ⚠ Relay received from V3 mid-flight, FOLDED IN — it narrows a claim this lane had already published

V3, via the orchestrator, supplied the WEE1i × oxazaphosphorine datum this lane reported it could not
find. **PMID 27324022** — Kahen et al., *Cancer Chemother Pharmacol* 2016;78(2):313-23, DOI
`10.1007/s00280-016-3077-8`, *"Identification of clinically achievable combination therapies in childhood
rhabdomyosarcoma"* — **I re-fetched it live and confirm the PMID, title, journal and subject: 8 agents at
clinically achievable concentrations in 4 RMS lines, including the WEE1 inhibitor AZD1775.** ⚠ **The
specific pairwise result — 4-hydroperoxycyclophosphamide (the active cyclophosphamide metabolite) +
AZD1775 synergistic in four RMS lines — is V3's FULL-TEXT read, not visible in the abstract I retrieved,
and carries `[VERIFY]` from this lane.**

**So §2c's "confidence that it has been shown against this backbone: 0.0 — nobody has run it" is
WITHDRAWN AS WRITTEN and narrowed to:** *not run with **ifosfamide** or 4-hydroxyifosfamide; not run in
**this disease class**; not run **in vivo**; concurrent exposure only.* **An oxazaphosphorine-metabolite
datum does exist, in another sarcoma, and the direction is synergy — not antagonism.** That **raises**
confidence in the PROTECT direction modestly (0.65 → **0.72**) and leaves the axis `UNEXAMINED` for this
class. V3 reports the documented hazard is **overlapping toxicity, not antagonism**, with the sign
**schedule-dependent in at least four other systems** (V3's reads of PMIDs 26431163, 29242354, 42918484,
25609063 — **not verified by me**). **V3 accepted this lane's arrest-class vs checkpoint-abrogating split
as consistent with its own literature read**, which makes it two lanes agreeing from different sources —
and that is the one place tonight where the two lanes genuinely corroborate each other rather than
sharing data.

### 8b. ⚠ `K-54-C2` — V3's requested test, RUN. **`RELAY TO V3:` your WEE1 result passes the test `CCNE1` failed — but the alternative you asked me to pre-register is ACTIVELY SUPPORTED, not merely unexcluded.**

**METHOD EXTENSION on already-read data. CREDITS NO NIGHT.** Estimator, pseudocount, panel and bars
identical to arm C; same bytes as Sims 47/49. **The reading was pre-registered in the script docstring
before the matrix was opened for these genes** (`run_sim54_armC_ext.py`), exactly as V3 asked: *the simple
generic-proliferation objection predicts WEE1 **falls with** the panel; a **rise** refutes that simple form
but **not** a growth-arrest-response explanation.*

| gene | CDS1/Q | CDS1/S | CDS2/Q | CDS2/S | **margin vs panel, median** | reading |
|---|---|---|---|---|---|---|
| **20-gene replication panel** | −1.5188 | −1.2105 | −1.0517 | −1.2513 | — | the comparator |
| ***WEE1*** (absolute Δ) | **+0.8939** | **+0.9241** | **+0.7586** | **+1.0380** | **+2.2120** · **4 of 4 rise > +0.5** | ✅ **the simple objection is REFUTED** |
| ***CDKN1A* (p21)** | −0.0561 | +0.2965 | +0.1788 | +0.4804 | **+1.4848** · **4 of 4 rise > +0.5** | ⚠⚠ **the alternative, and it is SUPPORTED** |
| *CHEK1* | −0.0961 | −0.2717 | −0.9197 | −0.8478 | +0.6712 · 2 of 4 | partial |
| ***PKMYT1*** | −2.3177 | −1.8580 | −1.4496 | −1.4685 | **−0.5227** · **0 of 4 rise; 2 fall** | ⚠ **the OPPOSITE direction to WEE1** |
| *CCNE1* (for contrast) | −2.6504 | −1.5831 | −1.4145 | −1.2069 | −0.3677 · 1 of 4 | `NOT_SEPARABLE` (§3c) |
| *POLE* (for contrast) | −3.7998 | −1.7783 | −1.7616 | −1.9199 | −0.6892 · **4 of 4 fall** | **reproduces Sim 49's margins to 0.0001** |

**Three things for V3, and the second is the one that matters most:**

1. ✅ **Your WEE1 result survives the test `CCNE1` failed.** WEE1 **rises in absolute terms** (+0.76 to
   +1.04) while the replication programme falls by 1.05–1.52 — a margin of **+2.21**, against `CCNE1`'s
   **−0.37** and *POLE*'s **−0.69**. **The simple "it's just the proliferation drop" objection is refuted
   in 4 of 4 contrasts**, and the sign is opposite, which no generic-proliferation account predicts.
2. ⚠⚠ **But the alternative I pre-registered is not merely unexcluded — it is actively supported.
   *CDKN1A* (p21), the canonical growth-arrest marker, rises against the panel in 4 of 4 contrasts too,
   margin +1.48.** So **WEE1's rise travels with a p21 arrest-response signature**, which is precisely the
   *"growth-arrest-RESPONSE"* explanation rather than a specific fusion-suppresses-WEE1 relationship.
   **This test cannot distinguish them, and the co-rise of p21 makes the arrest-response reading the
   more parsimonious one.** ⚠ Note independently that **PMID 40760094's own abstract reports *POLE* loss
   inducing "p21-mediated cellular senescence"** — so a p21 rise is the *expected* consequence of
   perturbing this network, not a surprise. **Recommend V3 does NOT promote "fusion-dependent but not
   fusion-sufficient for WEE1 suppression" on this leg without a test that separates arrest-response from
   direct regulation** — e.g. WEE1 occupancy in `GSE248040` (the bigWigs are already fingerprinted in Sim
   54's `MANIFEST.md`, so the marginal cost is one window), or an equal-magnitude arrest imposed by an
   unrelated route.
3. ⚠ **`PKMYT1` runs the OPPOSITE way to `WEE1`** — it **falls** (−1.45 to −2.32, margin −0.52), where
   WEE1 rises. **WEE1 and its paralogue dissociate on fusion knockdown.** That bears directly on V3's
   item (3): if the persister state is **WEE1/Myt1-dependent** (PMID 43187590, V3's read, unverified by
   me), the two halves of that dependency are **not co-regulated by the fusion**, and a dual WEE1/PKMYT1
   agent and a selective WEE1 agent are therefore **not interchangeable** in this branch.

**Bounds on `K-54-C2`, stated with it:** `n` = 1 vs 1 per contrast on CPM; **no p-value and no multiple
testing**; transcript only; **two lines from one laboratory's panel**, 4 fusion-knockdown contrasts (V3's
item 5 is right — the other 4 of `GSE248116`'s 10 samples are the `dGBP1` p300-degrader arm, which is a
different perturbation and is not pooled here). **This credits no night and is not a result of Sim 54's
pre-registered design** — it was added mid-run on request and is disclosed as such.

### 8c. ⚠ Corrections ACCEPTED from V3's relay — my BLUNT calls were stated too firmly

**V3's item (4) is right and I am amending rather than defending.** Two changes, and both make this lane's
standing hazard framing **weaker and more precise**:

1. **`PMID 32109375` must not be cited for blunting without its qualifier.** The orchestrator checked the
   abstract directly: *"not expected to cooperate … interfering with S-phase- or mitosis-targeting
   agents"* is the **prior expectation the paper then qualifies**, and its reported result is that
   **CDK4/6 inhibition given sequentially AFTER a taxane COOPERATES**, by repressing homologous-
   recombination proteins the tumour cells need to recover. **So that paper's "impairs recovery" leg
   points toward potentiation-when-sequenced-after, and only the concurrency premise points toward
   blunting.** This lane does not cite 32109375 anywhere in this file, and **records here that it must not
   be used for a blunting claim without that qualifier.** The concurrent-arrest blunting precedents V3's
   specialist names are **PMIDs 22751436 and 22733811** — **V3's reads, unverified by me.**
2. **Every arrest-class BLUNT call in §8 is hereby qualified as CONCURRENCY- AND SEQUENCE-DEPENDENT,
   MECHANISM-LEVEL.** This is the same correction §7b.2 reached independently from the supplement track
   (concurrent dosing antagonises; arrest-then-washout sensitises, PMID 28619757, RB-dependent, RB-null
   cells not protected) — **so two independent routes now say the same thing, and the unconditional form
   of "arrest ⇒ blunt" should stop being written in this lane.** Concretely: **lead 3 (CDK2i) and the
   standing CDK4/6i instance are BLUNT *under concurrency*, and plausibly the reverse under sequential
   exposure after a cytotoxic.** The `salvage-0001 S-A3` instance stands as a **concurrency** hazard, not
   a class property. **Confidence on lead 3 is reduced from 0.55 to 0.45** to reflect that the mechanism
   itself is now conditional, not just untested.
3. **V3's item (3) also cuts against this lane's reservoir assumption, and it should be recorded even
   though it is uncomfortable:** if reversible G1 arrest **sensitises** Rb-positive sarcoma cells to a
   WEE1 inhibitor after release (PMIDs 28619757, 36603130 — V3's reads, unverified by me), and if there is
   a **WEE1/Myt1-dependent endocycling persister state** (PMID 43187590, V3's read), then **the residual
   reservoir may not be G1-quiescent at all** — which would weaken `CASE-BASELINE.md` §4's
   slow-cycling-persister framing, not just this lane's hazard call. **Flagged for the orchestrator; this
   lane did not verify any of the three PMIDs and is not asserting the claim.**
4. **V3's item (5), second half, accepted and already consistent with this lane:** `CCNE1` is **not a
   CRISPR dependency in the Ewing proxy — 0 of 27 lines, median gene effect −0.1252** (Sim 47 §8d read the
   same number). **The CIC branch is n = 0 CRISPR as always, so that is an Ewing-proxy P1 number.** It
   reinforces §9's withdrawal of `CCNE1` as a throttle: **not branch-dependent as a dependency, and now
   not fusion-sufficient as an abundance.**
5. **V3's adoption of this lane's framing is noted but is NOT additional evidence.** V3 withdrew
   *"driver-contingent by construction"* in favour of *"context-dependent downstream node, reached by more
   than one route"*. **Agreement between two lanes on an interpretation is not a second night and not a
   datum** — the underlying numbers are partly the same matrix.

## 9. Ranked candidates

**Ranking is for the confirmatory lane only and never prunes the forward lane.** Tier · Directness ·
Feasibility are three orthogonal axes and are not averaged.

| # | Candidate | Tier | Directness | Feasibility | Call |
|---|---|---|---|---|---|
| 1 | **Cyclin E1 as a STRATIFYING MARKER** in fusion-negative round-cell sarcoma (PMID 38703529) | `Preclinical-Cell` (human tissue IHC) | ⭐ **the closest stratum this project has — the `EWSR1−`/`CIC−` unclassified group** | `F1` as an **IHC assay on existing blocks**; **not a therapy** | **The night's top candidate — and it is a MARKER, not a treatment.** `[VERIFY]`, n = 13 |
| 2 | **CDK9 leg — BTX-A51** | `Clinical-Trial` | P1-adjacent; the **only** trial naming CIC-rearranged sarcoma | **`F3`**, `NCT06414434` **ACTIVE_NOT_RECRUITING** (live 2026-12-30) | Unchanged in rank; **ADR-0021 compartment caveat applies** — aimed at the cycling bulk |
| 3 | **BETi / `BRD4`** | `Preclinical-Cell` | P1 Ewing-proxy (`BRD4` a dependency in **27/27** Ewing CRISPR lines; **CIC branch n = 0 CRISPR**) | `F3` | Unchanged. **Its CIC-DUX4 rationale from PMC10814785 remains UNSUPPORTED** (zero mentions of BRD4 by full-text grep) |
| 4 | **CDK2 leg — tagtociclib** | `Preclinical-Cell` | P1-adjacent (CIC::DUX4 **and** CIC::NUTM1 patient-derived models, PMID 42972022) | **`F4` — no sarcoma vehicle; two unexplained attrition events** (§5) | ⬇ **DEMOTED tonight below BETi.** `K-54-D1` did not corroborate the arrest signature, and the BLUNT-risk call stands on mechanism alone |
| 5 | **`CCNE1` / `CCND2` as V1 throttle targets** | `Preclinical-Cell` | P1 | — | 🔴 **WITHDRAWN as throttles.** Fusion-dependent, context-dependent **markers**. §3f |
| 6 | Dietary / supplement arrest candidates (EGCG, resveratrol, silibinin, berberine, fisetin, I3C, 1,25-D₃) | `Preclinical-Cell` → `Mechanistic` | P3–P4 | **`F5` for the arrest mechanism** — unreachable orally at a systemic site | 🔴 **Not carried as candidates.** Carried only as **hazard** entries (§7b, §7c) |

**⚠ CDK4 is NOT driver-robust** — unmeasured on the CIC branch. **The CIC branch has n = 0 CRISPR lines,
so every CRISPR number in this vector is an Ewing-proxy P1 number.** The DepMap round-cell set is **24
Ewing + 3 CIC-DUX4 pooled — 3 lines / 2 patients** — and **`TE441T`'s label is UNRESOLVED between
Cellosaurus and DepMap: this lane writes neither that it is a CIC-DUX4 line nor that it is not.**

## 10. Cross-Vector Flags

- **`RELAY TO V3:`** the WEE1 citation chain correction and the **arrest vs checkpoint-abrogating class
  split** — §2c, folded with V3's reply in §8a. **Also: `GSE248040` is a p300/CBP resource on V3's axis**
  (§2b) and PMID 38275898 supports a **p300** claim, **not** the BET/EZH2/CDK4 claim attached to it.
- **`RELAY TO ORCHESTRATOR` (V2 / DDR):** ***POLE* is the most heavily DUX4-occupied locus of six, 17.7–
  64.2× over matched Input** — an independent, different-assay-class corroboration of PMID 40760094's
  direct-regulation claim. **Flagged, not claimed.** It does **not** disturb Sim 49's `UNSUPPORTED` verdict
  on *POLE*-high ⇒ resistance, and **nothing here says this tumour is POLE-high.**
- **`RELAY TO ORCHESTRATOR`:** the **`GSE248117` SuperSeries correction** — night-19 priority 5's "98
  further samples" does not exist (§2b).
- **`RELAY TO ORCHESTRATOR`:** **night 19's "second knockdown provider" default test is SATURATED** and
  the proposed replacement default is in §3g. **This is a methodology change and belongs in the handoff.**
- **V2 overlap:** resveratrol and the SIRT1/STAC axis (§7c) sit on V2's antioxidant-interference ground as
  much as V1's. **PMID 26055805 is handed over rather than claimed** — V2 owns the ROS-dependent-chemo
  interference question.
- **V4:** nothing tonight. ⚠ **And PMID 38703529 is NOT a K1 answer** — cyclin E1 IHC is antigen/marker
  expression, **not immune infiltrate**, exactly as night 19 said of PRAME. **K1 is unresolved for a
  NINETEENTH consecutive night.**

## 11. Forward Hypotheses

### `[Forward Hypothesis] FH-20.1 — `CCNE1` is high in this phenotype through a route the fusion does not supply, and the route is RB-pathway permissiveness`

**Statement.** Cyclin E1 reaches a high state in round-cell sarcoma by **at least two routes**: a
fusion-dependent one in CIC-rearranged tumours, and a **fusion-independent one** in the `EWSR1−`/`CIC−`
unclassified group. Tonight's gain-of-function arm says the fusion alone is **not sufficient** even where
its direct targets move 6–9 log₂; PMID 38703529 says cyclin E1 protein is high in **61.5%** of
fusion-negative unclassified tumours. **The proposed common requirement is a permissive RB/E2F state, not
the fusion.**

**Mechanistic basis.** `CCNE1` transcription is E2F-dependent; its promoter was shown occupied by DUX4
tonight but **weakly** (2.4–4.2× Input) relative to *ETV4* (7.2–8.1×) and *POLE* (17.7–64.2×). A weakly
bound, E2F-gated promoter is exactly the kind that needs **both** inputs. Tier `Mechanistic`.

**Falsifier, stated before any test.** It dies if, in the `EWSR1−`/`CIC−` cyclin-E1-high tumours, **RB
pathway status is intact and indistinguishable from the cyclin-E1-low cases** — i.e. if the high state
occurs without RB-pathway permissiveness. It also dies if deep sequencing shows **all** the
cyclin-E1-high unclassified cases carry cryptic CIC rearrangements (the quantitative bound in §3h says
false-negative FISH cannot account for all of them, but sequencing would settle it).

**Design.** Re-stain or re-score the PMID 38703529 microarray for **phospho-RB, p16 and CCNE1
amplification by FISH**, and long-read-sequence the 13 unclassified cases. No new cohort needed.

### `[Forward Hypothesis] FH-20.2 — the fusion's cell-cycle output requires a MESENCHYMAL chromatin context, and that is testable on data already public`

**Statement.** The reason ectopic CIC::DUX4 moves *ETV4*/*ETV5*/*SPRY4* by 6–9 log₂ in 293T while leaving
**all 20 replication genes and `CCNE1`/`CCND2`/*POLE*/`CDK2`/`MYC`/`E2F1`** unmoved is that the ETS module
is **directly de-repressed at pre-existing CIC-occupied sites**, whereas the cell-cycle programme requires
**enhancer architecture only a mesenchymal progenitor supplies.** Tier `Theoretical`.

**Mechanistic basis.** `GSE248040` shows the fusion's partner, p300, and H3K27ac redistribute on fusion
knockdown in CDS1 — i.e. the fusion **builds** enhancer states in a sarcoma cell. 293T has no such
mesenchymal enhancer repertoire to co-opt. `[no direct citation; mechanism inferred from the occupancy and
H3K27ac-on-knockdown design of GSE248040 plus the arm-A dissociation]`.

**Falsifier.** It dies if ectopic CIC::DUX4 in a **mesenchymal** cell (MSC, fibroblast, or an
EWSR1-FLI1-naive sarcoma line) **also** fails to raise `CCNE1` past +1.0 while raising *ETV4* — that would
mean the dissociation is a property of the construct or of transient 48 h expression, not of context. It
also dies if the arm-A result reverses at a later timepoint.

**Design, runnable in silico tonight-cheap:** search GEO for CIC::DUX4 or CIC::NUTM1 **ectopic expression
in a mesenchymal background** and apply `K-54-A0`/`K-54-A1` **unchanged**. If none exists, that is a named
stall (ADR-0026) and the wet design is a 48 h / 7 d timecourse of the same construct in MSCs.

### `[Forward Hypothesis] FH-20.3 — the arrest-BLUNT hazard is schedule-shaped, and the dietary track cannot reach the schedule`

**Statement.** The arrest-route BLUNT hazard is **conditional on CONCURRENCY**, not on arrest as such
(§7b.2: concurrent arrest antagonises, arrest-then-washout sensitises, RB-dependent). And the dietary
track **cannot reach the arrest concentration at a systemic tumour site at all** (§7b.4). **Therefore the
dietary arrest hazard is doubly bounded — by magnitude and by schedule — while the drug-grade arrest
hazard (CDK4/6i, CDK2i) is bounded only by schedule and is the real one.** Tier `Mechanistic`.

**Falsifier.** It dies if a dietary compound is shown to produce a **≥ 50% Ki-67 reduction in a systemic
(non-portal, non-luminal) tumour site** in a window-of-opportunity trial with **measured tumour-tissue
concentration and a dose-response** — the bioavailability specialist's own stated falsifier. It is
**weakened** (not killed) by the resveratrol colorectal counter-example, where the concentration *was*
exceeded ~7× and Ki-67 fell only 5% — which argues the hazard fails on **pharmacodynamics** as well as
exposure, i.e. it is bounded for a second, independent reason.

⚠ **This hypothesis does NOT bound the non-arrest BLUNT routes** — curcumin's ~1 µM ROS/JNK effect
(PMID 12097302) and the Nrf2/ALDH axis sit 1–2 orders of magnitude lower and remain live hazards.

## 11a. Driver applicability — fusion-agnostic vs driver-contingent, **CHECKED not assumed** (golden rule 9)

| Item | Applicability | Weight |
|---|---|---|
| Everything in Sim 54 arms A, B, C and `K-54-C2` | **DRIVER-CONTINGENT.** Every arm is in CIC-fusion material — ectopic CIC::DUX4/CIC::NUTM1, CIC-DUX4 lines, CIC-DUX4 knockdown | **~0.36–0.42** (D1+D2) and **SILENT on D4/D5** |
| Arm D (tagtociclib in `CIC01`/`CIC02`) | **DRIVER-CONTINGENT** — patient-derived CIC::DUX4 and CIC::NUTM1 models | same |
| ⭐ **Cyclin E1 protein in `EWSR1−`/`CIC−` tumours (PMID 38703529)** | ✅ **The ONE item here that speaks to the FUSION-NEGATIVE stratum** — i.e. to D4/D5 as much as to D1 | **the reason it ranks first in §9** |
| The arrest-hazard class, the exposure ceiling, resveratrol/backbone antagonism, the polyphenol PK class | ✅ **FUSION-AGNOSTIC — host and tumour-cell pharmacology, full weight** | unchanged |
| The arrest-vs-checkpoint-abrogating split (§2c, §8a, §8c) | ✅ **FUSION-AGNOSTIC as a mechanism**; ⚠ **but the WEE1 *dependency* that motivates it is driver-contingent** (PMID 35315355 is in CIC-DUX4) | split |
| CDK9 / BTX-A51, BETi / `BRD4` | **Fusion-agnostic in mechanism**, Ewing-proxy P1 in evidence (**CIC branch n = 0 CRISPR**) | — |

**Atypical-case note (mandatory).** ~5% of tumours presenting as CIC-rearranged on clinical and
histological grounds have **no confirmed fusion** on genomic testing, and **this index phenotype is one of
them.** ⚠ **Nothing advanced tonight is fusion-junction-dependent** — there is no ASO, junction vaccine or
CAR-T item in this file, so the ADR-0008 fusion-contingency exclusion does not bite. But the inverse
applies and is sharper: **seven of the twelve leads in §8 are measured in CIC-fusion material and are
silent on roughly 60% of the posterior.** The exception is §3h, which is measured in the
fusion-negative group — **and that asymmetry is the single best argument for ranking it first.**

## 11b. ⚠ Red-team pass on my own leading conclusion (ADR-0017, one pass, recorded)

**Leading conclusion challenged: "`CCNE1` is fusion-dependent but not fusion-sufficient."**

1. **Load-bearing assumption.** That **293T at 48 h is a fair test of sufficiency** — i.e. that the
   fusion's failure to raise `CCNE1` there reflects missing *context* rather than a missing *timepoint*,
   a construct artefact, or transient-transfection kinetics. **If that is wrong, arm A says nothing.**
2. **Disconfirmation — the strongest published evidence AGAINST my conclusion, searched for as hard as
   the support.** **PMID 31329165 directly contradicts it**: it reports `CCNE1` upregulation via
   *"neomorphic, direct effects of CIC-DUX4"*. **My own arm B supports that paper over me** — the `CCNE1`
   promoter *is* occupied, 4 of 4. **A direct target that an ectopic fusion fails to induce is an
   uncomfortable result and I am not going to smooth it**: the honest form is that occupancy and
   sufficiency came apart, and the paper measured the former.
3. **Alternative hypothesis outside this lane.** That `CCNE1`'s high state is set by **copy number**, not
   transcription — `CCNE1` amplification is a recurrent event in several cancers and `NCT05252416`
   enrolled on *CCNE1 Amplification*. **That mechanism sits in none of V1–V4** (it is a genomic-lesion
   question, closest to the Tumorigenesis / Cell-of-Origin team). **No CIC-sarcoma `CCNE1` copy-number
   data were searched tonight. Flagged, not forced into V1.**
4. **Flip test.** If 293T is not a fair test, **the "not fusion-sufficient" half dies** — but **arm C
   survives independently** (`CCNE1`'s fall does not exceed the replication programme, 1 of 4, robust
   across three panels, on a different resource), and **so does §3h** (protein, human tissue,
   fusion-negative stratum). **The conclusion is therefore tagged assumption-contingent on its arm-A
   half only**, and `L-V1-CCNE1-DEP-NOT-SUFFICIENT`'s 0.85/0.55 split reflects that.
5. **Steer audit.** The steer was explicit and strong: night 19 pre-registered the expected answer
   **"read-out"**, and the dispatch repeated it. **I am not confirming it.** The pre-registered prior was
   0.93 *for* the steer, the result came back as **neither** read-out nor independence, and §3g
   **recommends retiring the test the steer was built on.** The honesty requirement in the dispatch — that
   a look had already been taken — is discharged in §1a, which names all seven prior `CCNE1` values and
   the resource behind each, and **claims no night for any of them.**

**⚠ "Natural = safe" guard:** **no compound in this file is recommended.** Every dietary and supplement
entry here is carried as a **hazard** or as a **bounded non-finding**; §7d lists what was declined. The
documented-harm entries (resveratrol → etoposide/vincristine, curcumin → cyclophosphamide, the polyphenol
exposure-lowering class) are **the load-bearing part of the dietary track in this vector, not boilerplate.**

## 12. What I could not establish

1. **Whether the arm-A dissociation is about CONTEXT or about the construct / timepoint.** 293T is one
   non-permissive line at 48 h, `n_patients` = 1 by construction. **Searched:** `GSE295624`, `GSE295625`
   (no CIC fusion — not usable). **NOT SEARCHED:** GEO for CIC-fusion ectopic expression in a mesenchymal
   background; that is FH-20.2's first step and it is cheap.
2. **Whether tagtociclib produces an arrest at a timepoint the data could show.** **`GSE291596` states no
   exposure duration, no treatment protocol and no growth protocol** — a resource gap, never a zero.
   **NOT READ:** the full text of PMID 42972022, which would also say which of `CIC01` / `CIC02` carries
   which fusion. Both are cheap and both were left undone.
3. **Whether `CCNE1`'s promoter is occupied outside the one 4 kb window tested**, and whether the
   occupancy is at a functional element. **No peak BED is served for `GSE248040`** — bigWigs only.
   **NOT SEARCHED:** ENCODE, ChIP-Atlas, or any independent CIC/DUX4 peak set; the Zenodo deposit
   (`zenodo.org/records/10141898`) holding the 12 primary-tumour fastqs.
4. **Anything at protein, activity or drug-response level in the sim.** Every Sim 54 number is a
   transcript or a coverage ratio. **The one protein datum tonight (PMID 38703529) came from the
   literature, not from this lane's computation**, and is `[VERIFY]` at abstract level.
5. **Per-tumour `CDKN2A` expression against the detection floor in the 14 CIC primaries** — the test that
   would separate "CDKN2A high on the CIC branch" from "the comparators are deleted". **Runnable on data
   already on disk; NOT RUN.** The comparator objection therefore stands unresolved.
6. **Full text of every literature claim in this file.** PMIDs 42972022, 38703529, 26055805, 27324022,
   31329165, 35315355 are **abstract-level reads** and all carry `[VERIFY]`. V3's four schedule-dependence
   PMIDs (26431163, 29242354, 42918484, 25609063) were **not verified by me at all** and are attributed
   to V3.
7. **`n_patients` for `GSE291596`** (no patient id) and for `GSE248116` (no patient id; `CDS1`/`CDS2`
   **presumptively** two patients from **one laboratory's panel**, inferred from Cellosaurus line
   provenance, **not established**). **`IB120` returns `numFound` 0 in Cellosaurus — a coverage gap, not a
   disagreement.** **`TE441T` remains UNRESOLVED.**
8. **Why `CCND2` failed to fall in `IB120`** (+0.0926). Carried unexplained from Sim 47 for a third night;
   saturation is excluded and nothing tonight addressed it.
9. **Any drug-sensitivity leg for the CDK axis.** `L-V1-CDK-GDSC-GATE`'s falsifier is **still not
   executed — a FOURTH consecutive night.** `K-41-E0`'s `n_both ≥ 8` bar was **not lowered** and is not
   lowered here.
10. **Whether the ~8.7× `CCNE1` difference between `CIC01` and `CIC02` tracks the fusion partner.** Cannot
    be said — the line-to-fusion mapping is not in the GEO record.
11. **`research_models.py` was NOT RUN** this session; every load-bearing abstract was read directly from
    NCBI instead, which is the stronger route but covers less ground.
12. **Whether `CCNE1`'s high state in this disease is COPY-NUMBER driven rather than transcriptional.**
    Raised by my own red-team pass (§11b.3) and **not searched at all** — no CIC-sarcoma `CCNE1`
    copy-number data were looked for, in DepMap, cBioPortal or the genomic series. ⚠ **`NCT05252416`
    enrolled on *CCNE1 Amplification*, so the amplification axis is the one the clinical world actually
    selects on, and this lane has never examined it.** **It belongs to no current vector** — closest to the
    Tumorigenesis / Cell-of-Origin team — and is **flagged rather than forced into V1.**
13. **Whether `K-54-C2`'s WEE1 rise is direct regulation or an arrest response.** The p21 co-rise
    (4 of 4, +1.48) supports the latter and **this test cannot separate them**; the cheap discriminator
    named for V3 is **WEE1 occupancy in `GSE248040`**, whose bigWigs are already fingerprinted — **not
    run tonight.**

---

## PROPOSED REGISTER ROWS — handed over, **NOT written by this lane**

*(`simulation-output/leads-register.md` is not edited by me — the other lane runs concurrently.)*

| Lead ID | Claim | Confidence + basis | Tier | Independent? | Blunt/protect/untouched | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **`L-V1-CCNE1-DEP-NOT-SUFFICIENT`** (NEW) | **`CCNE1` is fusion-DEPENDENT but NOT fusion-SUFFICIENT: ectopic CIC::DUX4 raises it only +0.5723 where the fusion's ETS targets rise +3.6 to +9.0, with the 293T ceiling EMPIRICALLY EXCLUDED; its promoter is occupied but weakest of five; and its fall on knockdown does NOT exceed the replication programme (1 of 4 vs *POLE*'s 4 of 4)** | **0.85** in the computations (three arms, all gates passed first); **0.55** that it generalises to this phenotype, which may be D4. Declared prior 0.93 for "read-out" — **the result is neither that nor independence** | `Preclinical-Cell` — **transcript and ChIP occupancy only** | **YES — data AND direction AND method.** `GSE295624` never opened by this lane, the opposite perturbation direction, plus an occupancy assay and a proliferation-margin statistic | **`UNEXAMINED`** — no pharmacology attached | **`K-54-A1` as pre-registered.** A FALL (< −1.0) would have reopened driver-independence and **did not occur**. Next: *the dissociation reverses in a mesenchymal background* (FH-20.2) | `EXPLORING`, **night 1 for this lead.** ⚠ **293T is ONE non-permissive line at 48 h, `n_patients` = 1 by construction.** ⚠ **Does NOT refute PMID 31329165** — arm B's occupancy supports it. **Searched:** GSE295624, GSE248040, GSE248116, GSE291596. **NOT SEARCHED:** mesenchymal ectopic-expression series, ENCODE/ChIP-Atlas, Zenodo 10141898 |
| **`L-V1-FUSION-OUTPUT-IS-ETS-NOT-CELLCYCLE`** (NEW — **the generalisation, and the bigger of the two**) | **Under ectopic CIC::DUX4, NOT ONE of 20 replication genes and none of `CCNE1`/`CCND2`/*POLE*/`CDK2`/`MYC`/`E2F1` clears the ±1.0 bar, while *ETV4*/*ETV5*/*SPRY4*/*DUSP6*/*ETV1* move +3.6 to +9.0. The fusion's direct, context-independent output is ETS/ETV de-repression; the cell-cycle programme is downstream and context-dependent** | **0.85** in the computation; **0.45** that it is a general property of CIC fusions rather than of 293T / 48 h / transient transfection — **and that second number is the whole open question** | `Preclinical-Cell` | **YES — direction** (gain-of-function, where every prior night on these nodes was loss-of-function) | **`UNEXAMINED`** | **Dies if ectopic CIC::DUX4 in a MESENCHYMAL background also raises *ETV4* but not `CCNE1`** — that would make it a construct/timepoint property, not context (FH-20.2) | `EXPLORING`, night 1. ⚠ **ONE cell line, ONE timepoint, `n_patients` = 1** |
| **`L-V1-CYCLINE1-PROTEIN-FUSION-NEGATIVE`** (NEW — ⭐ **the most phenotype-relevant row of the night**) | **Cyclin E1 PROTEIN is high in 61.5% of unclassified `EWSR1−`/`CIC−` round-cell tumours vs 4.5% of Ewing and 80% of CIC-rearranged (p < 0.001) — i.e. in the fusion-NEGATIVE stratum, which is where the index phenotype sits** | **0.70** that the observation is real (`[VERIFY]`, abstract-level, **n = 13 unclassified / 5 CRS / 22 ES, single provider, TMA**); **0.60** that it is not fully explained by cryptic CIC — **even the worst-case 43% FISH false-negative rate leaves ≈32% vs Ewing's 4.5%** | `Preclinical-Cell` (**human tissue IHC — protein, not transcript**) | **YES — data AND assay class.** Protein in human tissue, in the `EWSR1−`/`CIC−` stratum; every prior `CCNE1` night in this lane was transcript on the CIC branch | **`UNEXAMINED`** — ⚠ **and the paper's own survival correlation was NOT significant; say so whenever this is quoted** | **Dies if long-read sequencing shows ALL cyclin-E1-high unclassified cases carry cryptic CIC rearrangements** (FH-20.1) | `EXPLORING`, night 1. ⚠ **Expression is NOT dependency** (the `L-V1-UBE3A-NOT-ENRICHED` rule). ⚠ **NOT a therapy and NOT an argument for a CDK2 inhibitor.** ⚠ **NOT a K1 answer.** **PMID 38703529** — found by the Food specialist, re-read live by the lead. **NOT SEARCHED:** full text, cBioPortal |
| **`L-V1-CDK2I-ARREST-HAZARD`** (NEW) | **A CDK2 inhibitor joins CDK4/6i in the G1/S-ARREST hazard class — but this lane's pre-registered test for it DID NOT FIRE, so the call rests on mechanism, not on data** | **0.55**, and deliberately not higher. `K-54-D1`: replication-panel median **+0.0392 / +0.2079** — the WRONG DIRECTION — and *MYC* −0.09/−0.19, in the authors' own deposited RNA-seq at 200 nM. The hazard rests on PMID 42972022 / `GSE291596`'s own words (*"RB1-mediated proliferative arrest"*) | `Preclinical-Cell` for the arrest; the hazard inference is `Mechanistic` | **YES — data** (`GSE291596` logged by Sim 51 and never opened) | 🔴 **BLUNT-risk, 0.55, MECHANISTIC INFERENCE ONLY. The alkylator-combination experiment is `UNEXAMINED`** | **`K-54-D1` DID NOT FIRE.** A criterion written so its EXPECTED outcome would produce a caution produced none — recorded as such | `EXPLORING`, night 1. ⚠⚠ **DOES NOT REFUTE PMID 42972022:** duration **NOT ESTABLISHED** in the record, transcript is not cell cycle, the panel is a REPLICATION panel and not a MYC signature, and the authors used top-10k + PyDESeq2 — **a different quantity**. ⚠ **§7b.2: arrest ⇒ blunt is SCHEDULE-CONDITIONAL, not unconditional.** ⚠ **Which line carries which fusion: NOT ESTABLISHED.** **Live:** `NCT05252416` TERMINATED (**no stated reason**, and it does **NOT** enrol this disease), `NCT05905341` WITHDRAWN, tagtociclib **0 trials** |
| **`L-V1-RESVERATROL-BACKBONE-BLUNT`** (NEW) | **Resveratrol INHIBITED etoposide- and vincristine-induced cell death in three Ewing sarcoma lines across all three p53 states, while SRT1720 enhanced it — a pharmacodynamic antagonism on two VDC/IE agents, in the round-cell family** | **0.70** that the observation is real (`[VERIFY]`, abstract); **~0.15** that it transfers at achievable exposure (free Cmax ~73× below the S-phase-arrest concentration; parent compound undetectable in human prostate tissue) | `Preclinical-Cell` | **YES — data.** A P1 round-cell-family antagonism datum this lane had never recorded | 🔴 **BLUNT on etoposide and vincristine; `UNEXAMINED` on the alkylator limb** — ⚠ **and the alkylator limb is the one this phenotype's CR was on** | **Bounded if the antagonism requires concentrations above achievable free resveratrol** — which §7b.4 and the colorectal Ki-67 counter-example both suggest | `EXPLORING`, night 1. **PMID 26055805**, read live. ⚠ **Not in CIC-DUX4.** ⚠ **Hand to V2** — SIRT1/ROS interference is V2's ground. ⚠ **Not an instruction about anyone's intake** (`SCOPE.md`) |
| **`L-V1-ARREST-ROUTE-EXPOSURE-CEILING`** (NEW) | **The dietary/supplement ARREST route cannot be reached in human tumour tissue at a systemic site — and the same ceiling bounds the benefit and the hazard together** | **0.90** that no oral compound has been shown to impose a CDK4/6i-magnitude arrest in human tumour tissue; **≤0.05** (judgement, **not computed**) at a systemic metastatic sarcoma site; **0.80** on the symmetry. Arrest needs ≥25–100 µM; systemic-site tissue totals are **≤ ~0.2 µM-eq**; the high values (colorectal curcumin 8–128, colorectal resveratrol 674 µM-eq) are **gut-lumen/portal** compartments a lung nodule does not share | `Clinical-Trial` (human tissue PK + window trials) | **YES — direction.** Night 18 bounded the PK route; this bounds the **pharmacodynamic** route, and bounds benefit and hazard **together** | ⚪ **UNTOUCHED at achievable exposure** — ⚠⚠ **for the ARREST route ONLY** | **Dies on a window trial at a non-portal, non-luminal site showing Ki-67 down ≥~50% vs placebo with measured tumour concentration and a dose-response** (FH-20.3) | `EXPLORING`, night 1. ⚠⚠ **DOES NOT bound the non-arrest BLUNT routes** — curcumin ~1 µM ROS/JNK (PMID 12097302) and Nrf2/ALDH sit 1–2 orders LOWER and stay live. ⚠ **Counter-example kept: colorectal resveratrol EXCEEDED its arrest concentration ~7× and Ki-67 fell only 5%** — the route fails on pharmacodynamics too. ⚠ **No human tissue datum for lung, bone or sarcoma for ANY of these compounds.** **All `[VERIFY]`, abstract-level** |
| **`L-V1-WEE1-CITATION-CHAIN`** (NEW — **a provenance correction, and it changes a Tier-1 file**) | **The CIC::DUX4 → `CCNE1` → G1/S → WEE1 chain does NOT originate in PMID 40760094, which restates it as background. Primary sources: PMID 31329165 (`CCNE1` as a DIRECT neomorphic target + the CCNE–CDK2 dependence) and PMID 35315355 (the WEE1 dependency) — and 35315355 frames the disease as "chemotherapy-INSENSITIVE", the phenotype `CASE-BASELINE.md` §5a says to down-weight sharply** | **0.95** on the attribution (both abstracts read live); **0.72** on the PROTECT/potentiating direction for checkpoint-abrogating agents after V3's relay | — (**a provenance finding**; the underlying claims are `Preclinical-Animal` / `Preclinical-Cell`) | **YES — direction** (verifying a citation chain two files had carried unchecked) | 🟢 **PROTECT / potentiating-leaning for the checkpoint-abrogating class; `UNEXAMINED` as tested in this disease** | **The arrest-vs-checkpoint split dies if a WEE1 inhibitor is shown to ANTAGONISE an oxazaphosphorine in any model** | `EXPLORING`, night 1. ⚠ **`CASE-BASELINE.md` §1 currently attributes the CCNE1→WEE1 pointer to 40760094 — a Tier-1 file needing a one-line provenance correction, which I did NOT make.** ⚠ **V3 relay: PMID 27324022 (4-HC + AZD1775 synergistic in 4 RMS lines) narrows "nobody has run it" to "not with ifosfamide, not in this class, not in vivo" — V3's FULL-TEXT read, `[VERIFY]` from me; I confirmed only PMID, title and subject.** ⚠ Documented hazard is **overlapping toxicity, not antagonism** |
| **`L-V1-SECONDPROVIDER-TEST-SATURATED`** (NEW — **methodology, for the handoff**) | **"Take any attractive branch elevation to a second knockdown provider" has returned the same answer three nights running (`CCND2` → *POLE* → `CCNE1`) and is now saturated; the discriminating tests at equal cost are (a) does the fusion ALONE raise it and (b) does it move beyond the proliferation programme** | **0.80.** Tonight's two informative arms were both orthogonal to the knockdown axis, and the one knockdown-axis arm (C) was declared in advance to credit no night | — (**a methodology finding; no evidence tier**) | **YES — method** | n/a | `EXPLORING`, night 1. ⚠ **This does NOT say the three results are the same** — §3f gives the three-way table and the three differ in detail; flattening them would be false for `CCND2`, which never fell in `IB120` |

**Rows carried with NO night credited:** `L-V1-CDK-BRANCHDIFF` (HELD, status and confidence unchanged;
§4 adds an argument for the hold, not a night) · `L-V1-POLYPHENOL-EXPOSURE-DROP` · `L-V1-CURCUMIN-ALKYLATOR-BLUNT`
· `L-V1-POLII-THROTTLE` · `L-V1-UBE3A-NOT-ENRICHED` · `L-V1-CCND2-DRIVER-DEPENDENT` · `L-D1-CRISPR-N0`
· `L-V14-TWOENTITY-COHORT`. **`K-54-C0` is a reproduction gate and credits no night** (night-19 do-not list).

## PROPOSED FINDINGS-RANKING ROWS

| Finding | Tier | Confidence | Feasibility | Blunt/protect/untouched |
|---|---|---|---|---|
| `CCNE1` fusion-dependent but not fusion-sufficient (Sim 54 arms A/B/C) | `Preclinical-Cell` | 0.85 computation / 0.55 transfer | n/a — mechanism | `UNEXAMINED` |
| The fusion's direct output is the ETS module, not the cell cycle (Sim 54 arm A) | `Preclinical-Cell` | 0.85 / 0.45 generality | n/a | `UNEXAMINED` |
| Cyclin E1 protein high in 61.5% of `EWSR1−`/`CIC−` round-cell tumours (PMID 38703529) | `Preclinical-Cell` (human tissue IHC) | 0.70 / 0.60 not-cryptic-CIC | **`F1` as an IHC marker assay; NOT a therapy** | `UNEXAMINED` |
| `CCNE1` promoter DUX4-occupied, 4/4, weakest of five loci (Sim 54 arm B) | `Preclinical-Cell` | 0.85 | n/a | `UNEXAMINED` |
| *POLE* the most DUX4-occupied locus of six (Sim 54 arm B) — **a V2/DDR datum** | `Preclinical-Cell` | 0.85 | n/a | `UNEXAMINED` |
| CDK2-inhibitor arrest signature **NOT established** in the authors' own deposited RNA-seq (Sim 54 arm D) | `Preclinical-Cell` | 0.80 in the computation; **the paper is NOT refuted** | CDK2 leg **`F4`** | 🔴 BLUNT-risk **0.55, mechanistic only** |
| Resveratrol antagonises etoposide + vincristine in 3 Ewing lines (PMID 26055805) | `Preclinical-Cell` | 0.70 / ~0.15 transfer | n/a | 🔴 **BLUNT** on 2 backbone agents; alkylator limb `UNEXAMINED` |
| The dietary arrest route is unreachable at a systemic tumour site — benefit and hazard bounded together | `Clinical-Trial` (human tissue PK) | 0.90 / ≤0.05 systemic / 0.80 symmetry | **`F5`** for the arrest mechanism | ⚪ **UNTOUCHED** — **arrest route ONLY** |
| CDKN2A/B in CIC sarcoma: no recurrent deletion reported; literature and data agree **by silence** | `Preclinical-Cell` | 0.50 — a search claim, and the comparator objection is unresolved | n/a | `UNEXAMINED` |
| WEE1 citation chain corrected to PMID 31329165 + 35315355 | — provenance | 0.95 attribution | n/a | 🟢 PROTECT-leaning 0.72; `UNEXAMINED` as tested |
| `GSE248117` is a SuperSeries — night-19's "98 further samples" does not exist | — provenance | 0.97 | n/a | n/a |
| The second-knockdown-provider test is saturated | — methodology | 0.80 | n/a | n/a |
| **`K-54-C2` (for V3):** WEE1 RISES against the replication panel 4/4 (margin +2.21) — the simple proliferation objection is refuted — **but *CDKN1A*/p21 rises 4/4 too (+1.48), so the arrest-RESPONSE alternative is SUPPORTED, not excluded**; and **`PKMYT1` runs the OPPOSITE way (−0.52)** | `Preclinical-Cell` | 0.85 in the computation; **0.35** that it reflects direct regulation rather than an arrest response | n/a | `UNEXAMINED` |

## PROPOSED SIM INDEX ROW

| # | Directory | Lane / night | Question | Verdict | Real data |
|---|---|---|---|---|---|
| **54** | `sims/54-ccne1-direction-and-provider/` | **V1 · night 20 · 2026-12-30** | Does `CCNE1`'s CIC-branch elevation survive a genuinely independent axis — gain-of-function DIRECTION, ChIP OCCUPANCY, a proliferation-panel MARGIN, and a CDK2-inhibitor arm — rather than a third knockdown read? | **`CCNE1` is fusion-DEPENDENT but NOT fusion-SUFFICIENT.** `K-54-A1` INDETERMINATE (+0.5723) with `K-54-A2` **EXCLUDING** the 293T ceiling; `K-54-B1` **OCCUPIED** 4/4 but weakest of five; `K-54-C1` **NOT SEPARABLE** from the replication programme (1 of 4 vs *POLE*'s 4/4); `K-54-D1` **arrest signature NOT established** against a 0.90 prior. **All four gates PASSED first. Two defects recorded (D-54-1, D-54-2).** Generalisation: under ectopic CIC::DUX4 the ETS module moves +3.6 to +9.0 and **the entire cell-cycle/replication programme does not move at all** | `GSE295624` · `GSE248040` (8 bigWigs, remote range reads, ADR-0027 fingerprints) · `GSE291596` · `GSE248116` (reused) · UCSC hg19 · Ensembl REST · CTG v2 · 9 PMIDs read live |

---

## Grounding

`scripts/openmed_ner.py --team v1-lead` — **exit 0, 122 rows** in
`sims/54-ccne1-direction-and-provider/grounding.tsv`. Recognised: `CCNE1`/`ETV4` →
`Gene_or_gene_product`, `CIC-rearranged sarcoma` / `undifferentiated round cell sarcoma` → `Cancer`,
`tagtociclib` → `CHEM`, `293T`/`HEK293T` → `Cell`. ⚠ **Merged-span / column-shift artefacts recorded
rather than cleaned** (the Sim 47 artefact class), and ⚠ **the bare-gene-symbol coverage gap recurs for a
FOURTH consecutive night** — `CDK2`, `POLE`, `WEE1`, `MYC`, `RB1`, `CCND2` returned no clean span while
spelled-out forms and every chemical grounded. **Grounding is not fact-checking and is not an evidence
tier. No score was invented.** `scripts/research_models.py` was **NOT RUN** — night 19 saw it fail in
both directions in one night, and every load-bearing abstract here was read directly from NCBI instead.

## V1 cannot fix the driver lesion

Nothing in this vector repairs, removes or replaces a CIC fusion or a *CIC* loss-of-function allele.
**And tonight narrowed V1's reach further rather than extending it:** the two cell-cycle nodes this vector
had carried as throttles — `CCNE1` and `CCND2` — are **markers of a downstream, context-dependent
programme**, not levers; the fusion's direct output is a transcription-factor module V1 has no handle on;
and the dietary arrest route cannot reach a systemic tumour site at all. **The honest statement of V1's
position after night 20 is that its best-evidenced nodes are further from being throttles than they were
at the start of the night**, and the night's most useful finding (§3h) is a **stratifying marker**, not an
intervention.

---

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual. Nothing here assesses anyone's regimen, carries a
dose, or recommends starting, stopping, delaying, substituting, sequencing or timing anything.*

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual.*
