# mRNA Vaccine Research Team — Night 23 Summary

**2027-01-02 · branch `AmmarArnt/nightly-research-n23` (cut from `origin/main` @ `f424ea3`) · lane lead
`mrna-vaccine-lead` · model `claude-opus-5`**

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing or
> treatment recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis is a
> **disease phenotype, never a person**.*
>
> ⚠⚠ **Nothing in this file says anything about whether any individual's vaccination affected any tumour, in
> either direction.** That sentence is not written here because it cannot be written here. `findings-ranking.md`
> §D carried a person-directed row on this lane's exact subject for months and it was retracted on night 17.
> Everything below is about **the published literature on the vaccine platform and on the phenotype class, at
> disease level**. `SCOPE.md` §4's ban on start/stop/delay/substitute/sequence statements **explicitly includes
> any vaccination**.

**Summary:** the week's most relevant paper (**PMID 43265454**, an epitranscriptomic `ALKBH5` → `NLRC5` →
MHC-I barrier in osteosarcoma) was **tested rather than relayed**, against the CIC branch, with an on-disk
measurement (**Sim 63**); the route is **not closed**, but the night's decision-relevant output is a
**warning, not a lead** — a second paper found while checking the first prescribes the **opposite**
intervention on the same gene, the strongest numbers in the run are a **compartment confounder** rather than a
finding, and **the register's own promotion gate for `L-V34-NLRC5` turns out NOT to be met** by this paper as
its abstract reads. Alongside: **the first quantified TMB constraint on the mutanome route** (no cohort-level
figure; three single cases and a derived subset whose method **failed its own cross-check 14/16**), the CYP
legs **converted from expectation into examination** and kept as **two** calls, and **a superseded figure
found live in the skill file every agent loads**.

**What this output deliberately EXCLUDES:** anything about any individual's vaccination or regimen (out of
scope by construction); any new BNT162b2 immune-signalling, genomic-stability or pharmacovigilance search —
nights 19 and 21 covered those and **nothing from them is restated here as current**; the trial/registry sweep
(done upstream tonight, a verified nil, **not re-run**); and the mandated citation audit of this lane's Era-A
artifact `mrna-vaccine-summary-v2.md`, which is **outstanding for a fifth night** and is recorded as an unmet
deliverable in §15, not waived.

**Confidence: medium-low.** The one genuinely new measurement is transcript-level, single-cohort,
single-comparator, and its own pre-registered confounder dominates its reading; what is *high*-confidence
tonight is a documented conflict in the literature and a defect found in a live guardrail file.

---

## 0. Dispatch compliance checks, answered first because they are checked every night

| Check | Answer |
|---|---|
| **Does my own system prompt name `claude-opus-5`, and only that?** | **YES.** It states verbatim: *"You are powered by the model named Opus 5. The exact model ID is claude-opus-5."* **No other model is named anywhere in it.** Tonight's dispatch therefore overrode `agent-mandates/README.md`'s table, which pins this agent to `sonnet`, and the override took effect. |
| Mandate read in full? | **YES** — `agent-mandates/mrna-vaccine-lead.md`, 126 lines, heading line 1 names `mrna-vaccine-lead`, end sentinel present. Not run on frontmatter. |
| Any file written under `.claude/`? | **NO.** None attempted. No staging directory looked for or recreated. |
| Sim number | **63, used.** One simulation run. **62 (V1), 64 and 65 (both the orchestrator, main thread) untouched by this lane.** Both specialists were told **explicitly, in their briefs, that they may NOT claim a sim number** — the night-22 Sim-60-gap failure was named to them, and **re-stated mid-run to the second specialist when I saw helper scripts appear.** ✅ **Neither minted one; neither created a `sims/` directory.** The `oncogenic-risk-lookup-*.py` files are scratch under `night23/`, correctly placed. **No unintended gap: 63 is used, nothing between 61 and 65 is skipped by me.** |
| Registers edited? | **NO.** `leads-register.md` and `findings-ranking.md` untouched; rows proposed in §11. |
| ADR minted? | **NO.** 0042 remains free. |
| Specialist model | **`sonnet`, passed explicitly on both spawns.** Never omitted. |

---

## 1. ⚠ A DEFECT IN A LIVE GUARDRAIL, FOUND TONIGHT — recorded, not fixed

**`skill-mandates/sarcoma-contract.md` line 32 and `skill-mandates/sarcoma-orchestrator-intake.md` line 72
still carry the superseded `~0.36` figure for the CIC-DUX4 evidence discount.**

Night 22 corrected that figure forward into `CLAUDE.md` §1, `CASE-BASELINE.md` §1(b) and
`findings-ranking.md`'s Era-B header — **but not into the two skill mandates.** The correct figure is
**D1 + D2 = 0.311 + 0.105 = 0.416 ≈ ~0.42** (Sim 13); `~0.36` is Sim 10's superseded sum.

**Why this is not a cosmetic miss:** `sarcoma-contract` is the skill **every lead, specialist and the
orchestrator loads first, on every night**. `sarcoma-orchestrator-intake` is loaded by the orchestrator to
rank. So the stale figure is being served to **every agent in the project, every night**, inside the file
whose job is to prevent exactly this class of error — and it is a **registration record turned guardrail**,
not a retained Era-A artifact, so ADR-0039's "correct perishable facts forward, never in place" does not
license leaving it.

**RECORDED, NOT FIXED** (ADR-0025 §1), and **not fixed by me** for a specific reason: skill mandates are
shared across every lane, a concurrent lane is running tonight, and a lead editing a file two other agents
are reading mid-run is how two lanes collide in one file. **Proposed as a ready-to-paste fix in §11 and
relayed to the V1 lane in §12.** A grep **would** have found this one — which is precisely why four nights
of identifier audits did not, because nobody grepped the skills.

---

## 2. Immune Modulation

**Status: `UNSUPPORTED` on new platform-immunology findings tonight — nothing new was sought in this area,
and this lane says so rather than restating night 19's and night 21's passes as though they were fresh.**
The BNT162b2 innate/adaptive signalling, NK repertoire and cytokine-milieu literature was surveyed on nights
19 and 21; **no new search was run tonight** and no claim from those nights is restated here as current.
That is a **deliberate budget choice**, not a coverage claim: tonight's drawn priority was the
antigen-presentation bottleneck, which is where the immunotherapy goal actually binds.

**What *is* new and does belong here** is not about the vaccine platform at all — it is about the
**antigen-presentation bottleneck that any mRNA vaccine for this tumour would have to clear**, and it is
§3–§5.

---

## 3. ⭐⭐⭐ The week's most relevant paper, tested rather than relayed

**PMID 43265454** — *"An epitranscriptomic barrier to antigen presentation disrupts coordinated tumor
immunity in osteosarcoma"*, ***Science Advances*** 2027, doi **10.1126/sciadv.aej2660**.
**Abstract RE-FETCHED LIVE from NCBI E-utilities, 2027-01-02. Resolves, abstract present, `pmc: null` —
FULL TEXT NOT RETRIEVED.** Tier: **`Preclinical-Animal`** (syngeneic + humanized mouse models).

**What it reports:** `ALKBH5`, an RNA demethylase, is a tumour-intrinsic epitranscriptomic suppressor of
antigen presentation in osteosarcoma; amplified and overexpressed there; **its depletion triggered tumour
regression**; mechanistically it **sustained `MYC` while destabilizing `NLRC5`**, blocking
`NLRC5`-dependent enhanceosome assembly at MHC-I promoters; **loss of `ALKBH5` restored MHC-I** and induced a
**`CCL5`-centred** immune-permissive programme, with **NK cells the dominant cytotoxic effectors**, B cells
required for priming, and CD8⁺ T cells entering a **stemlike memory** state; and **immunopeptidomics found
unmutated TAAs plus aberrantly expressed TSAs, several eliciting antigen-specific responses.**

**Why it lands on this lane rather than anywhere else:** antigen presentation is the exact bottleneck the
immunotherapy goal hits in a genomically quiet, neoantigen-poor subtype, and **an epitranscriptomic barrier
is a REVERSIBLE one — it does not require a mutation.**

### 3a. Why it mattered enough to test: it speaks to this repository's longest-running class-I node

⚠ **A correction to my own first draft of this section, made by checking the register instead of carrying a
figure — and it sharpens the point rather than weakening it.** I had written *"0.78 across four datasets"*
from the **night-8** row. **That is superseded.** The **latest** `L-V34-NLRC5` entry is **night 17**, at
**0.60, not 0.78**, with the proposition itself narrowed to *"`NLRC5` is low in this family — **not lowest** —
and whether it **LEADS** the module on driver removal is now **CONTESTED**"*; and the register's
"what would move this" table records **five datasets and two assays agreeing on the observation, none
causal**. **The correct figures are 0.60 and five datasets.** Recorded here because restating a superseded
reading is the failure mode this repository loses most points to.

⭐⭐ **And the reason this paper was worth a night is more specific than "it is a sarcoma": the register names
tonight's exact question as this row's ONLY promotion gate.** Night 17's kill/promotion criterion reads
verbatim: ***"An eleventh night with no `NLRC5` perturbation in a sarcoma model — still the only move that
would promote it."*** The "what would move this" table says the same: ***"A `NLRC5` perturbation in a
**sarcoma** model."***

⚠⚠ **So the decisive question of the night is the one I am refusing to answer, and it is refused on purpose:
an `ALKBH5` depletion is NOT an `NLRC5` perturbation.** PMID 43265454 depletes `ALKBH5` and *states* a
mechanism running through `NLRC5` destabilization. **Read strictly, the register's promotion gate is NOT met
by this paper as the abstract reads.** Whether the authors also perturbed `NLRC5` directly is **`[VERIFY]`**
and needs the full text (`pmc: null`). **That single unresolved fact is worth more to this repository than
anything else in tonight's file** — if `NLRC5` *was* perturbed, a ten-night-old gate opens on a P2 sarcoma
model; if it was not, the gate stays shut and the row stays at 0.60.

**What the paper does move, without reaching the gate:** the *upstream* leg. Prior perturbation evidence on
this axis was **non-sarcoma (P4)**; this is a perturbation **in a sarcoma**, so the Directness rung on the
perturbation leg moves **P4 → P2 — but not to P1 and not to P0**, because osteosarcoma is not round-cell.

⚠⚠ **Four bounds travel with it and are not softened anywhere below.**
1. **Osteosarcoma is NOT this subtype.** It is **not round-cell**: P2 (sarcoma), **not P1, not P0**. This
   project has twice in the last week had to down-weight an osteosarcoma paper.
2. **"Amplified and overexpressed" is an osteosarcoma COPY-NUMBER statement**, not a CIC-branch claim, and is
   not transferred.
3. **The regression result is a GENETIC DEPLETION IN MOUSE MODELS. There is no drug.**
4. **The antigens are ITS antigens, found by ITS immunopeptidomics. NONE is established in any round-cell
   tumour.**

⚠ **And one claim is explicitly withheld.** The abstract does **not** state whether `NLRC5` *itself* was
perturbed — *"`NLRC5`-dependent enhanceosome assembly"* may be their result or cited background, and
`pmc: null` means full text was not read. **"The `NLRC5` knockdown has now been run in a sarcoma model" is
`[VERIFY]` and is NOT asserted.** That is the "correct identifier, stripped of endpoint" defect class this
repository is currently losing points to, and refusing it is the mitigation.

---

## 4. Sim 63 — the measurement, which was cheap because the data were already here

**`sims/63-alkbh5-epitranscriptomic-barrier/`** · GSE60740 / GPL17811, **14 CIC-DUX4 vs 7 EWSR1-NFATc2
primary tumour biopsies, 14 and 7 independent patients** (ADR-0033), expression **by array** (ADR-0031),
groups from **the GEO submitter's own sample characteristics** (ADR-0032). **No network fetch.** Both sha256
recomputed from the bytes on disk — a **fifth** independent recomputation (ADR-0027).

**Adequacy gate `K-63-G0` evaluated FIRST — all five clauses PASS**, including a new clause (iv) requiring
Sim 46's `NLRC5` CIC median 3.6728 to reproduce: it reproduces to **+0.000024**, so Sim 46 and Sim 63 are
demonstrably computing the same quantity (ADR-0030).

**Two bars, declared before the run and copied unchanged from Sim 59** — background floor **2.1647**,
**EXPRESSED BAR 3.6732 (the operative one)**. This design exists because **this lane's own `K-56-B1` is the
canonical ADR-0040 example of a criterion written against the wrong bar.**

⚠ **The ADR-0040 corollary was honoured: `ALKBH5`, `METTL3`, `METTL14`, `YTHDF1` and `FTO` were grep-verified
absent from every `sims/*/*_per_gene.csv` before any criterion was pre-registered**, and `NLRC5` was
confirmed present. None of tonight's m6A numbers is a repeat.

### 4a. `ALKBH5` is measurable here, and a symbol grep would have said it was not

`ALKBH5` **does not appear by symbol anywhere in `GPL17811_table.txt`.** The annotation predates the symbol:
`54890_at   54890   alkB, alkylation repair homolog 5 (E. coli)`. **A lane that grepped the symbol and
stopped would have recorded a FALSE COVERAGE GAP and closed the thread for the wrong reason.** The Entrez id
was read out of the platform file itself, not from memory — night 22's practice on `CDH4`. **Worth carrying
forward as a method note: on this array, absence-by-symbol is not absence.**

### 4b. Result

| Quantity | Value |
|---|---|
| `ALKBH5` CIC-DUX4 median (n = 14) | **6.4356**, percentile rank **69.98** |
| `ALKBH5` comparator median (n = 7) | 6.2194 |
| Δ | **+0.2161** log2 (≈ 1.16×) |
| Cliff's δ | **+0.5306** |
| Mann-Whitney two-sided p | **0.055624** |
| vs expressed bar 3.6732 | **at or above**, margin **+2.7624** |
| per-sample CIC spread | 5.5968 – 7.0875 (tight; not outlier-driven) |

Per-sample values are given because **an aggregate without its spread is not a reportable statistic** —
the defect the orchestrator recorded against itself on night 22.

| Criterion | Quantity | Bar | Observed | Prior | Verdict |
|---|---|---|---|---|---|
| `K-63-A1` route-closing | `ALKBH5` CIC median | expressed bar 3.6732 | 6.4356 | 0.20 | **does not fire** |
| `K-63-B1` magnitude | `ALKBH5` Cliff's δ | +0.50 | +0.5306 | 0.25 | **FIRES** |
| `K-63-B2` separability | `ALKBH5` MWU p | 0.05 | 0.055624 | 0.25 | **does not fire** |
| `K-63-C1` transfer | `ALKBH5` δ vs no-difference point, same samples where `NLRC5` δ = −0.8776 | 0.00 | +0.5306 | 0.55 | **does not fire** |

- **`A1` does not fire → "the `ALKBH5` route is NOT CLOSED"**, pre-committed in that wording. **Never
  "`ALKBH5` is expressed by the tumour cells" and never "overexpressed"** — bulk tissue cannot assign a
  transcript to a compartment and **no deconvolution was run.**
- **`C1` does not fire → the osteosarcoma mechanism's direction is reproduced, weakly, against one
  comparator**, in the same samples under the same estimator (`ALKBH5` δ **+0.5306** / `NLRC5` δ **−0.8776**)
  — a same-denominator comparison, **not** a transfer. The prior was **0.55 that it would fire**; it did not.

### 4c. ⭐ `K-63-B1` fires and `K-63-B2` does not — ADR-0040 earned its keep on the first night it was applied

**Sim 59's `K-59-B1` bundled exactly these two tests into one compound clause** (`|δ| ≥ 0.50` **AND**
`p < 0.05`). Under the bundled form tonight's result returns a **single flat "does not fire"**, and the fact
that the magnitude bar was cleared while the significance bar was missed **by 0.0056** would have been
**invisible**. Splitting them makes the only honest statement available sayable: ***`ALKBH5` clears a
large-effect rank-dominance bar but does not separate statistically at n = 14 vs 7, and misses by a hair
rather than by a mile.*** That is a weak, fragile, single-cohort positive.

⚠ **`K-63-B2`'s pre-registered confounder is live and the near-miss does not waive it:** ten genes were read
and **no multiplicity correction was applied** (declared as a free choice *before* the run). **p = 0.0556 is
exactly the number that tempts a lane to re-cut a bar, so the refusal is recorded rather than assumed**
(ADR-0034).

### 4d. ⚠⚠ The strongest numbers in the run are a CONFOUNDER, not a finding

Context panel (**no criterion attaches to any row**): `MYC` δ **+1.0000** / Δ +3.1463 · `METTL3` +0.9796 ·
`YTHDF1` +0.7347 · `YTHDF2` +0.5102 · `YTHDF3` −0.3265 · `METTL14` −0.6531 · `FTO` −0.5714 ·
**`NLRC5` 3.6728, δ −0.8776, BELOW the expressed bar** · **`CCL5` 3.0614, δ −0.9796, BELOW the expressed
bar** · `ETV4` δ +1.0000 (declared context).

### 4d′. ⚠ `NLRC5` against the operative bar, to six decimal places, because the margin is the point

**Expressed bar 3.6732 (3.673157). `NLRC5` CIC median 3.6728 (3.672800). Margin −0.000357 — `NLRC5` falls
BELOW the operative bar, by roughly three ten-thousandths of a log2 unit, and sits at exactly the 50.00th
percentile of the pooled distribution.**

**So on the bar that answers the question asked, `NLRC5` is MARGINAL on the CIC-DUX4 branch — neither clearly
expressed nor clearly absent** — and every statement about it tonight is made against that reading and not
against the background floor (2.1647), which it clears by 1.5182. ⚠ **A margin of 0.000357 is far smaller
than any plausible array measurement error, so the "below the bar" call is nominal and must not be leaned on
in either direction; the defensible statement is "at the median of the array", which is what the percentile
rank says without any bar at all.** `CCL5` by contrast is **−0.6118 below the bar** (44.48th pct) and
`ALKBH5` **+2.7624 above** it (69.98th pct) — those two margins are real.

**`NLRC5`, `CCL5` and `CD274` are all substantially immune-cell-expressed and all interferon-inducible.**
Sim 46 measured `CD274` in these same 14 tumours: **median 2.2966, δ −1.0000, p 1.72e-05 — 0.1420 above the
background floor and far below the expressed bar.** So are `HLA-A/B/C`, `TAP1`, `PSMB9`, every one of which
`L-D1-MHCI` reports low in this same cohort.

⚠⚠ **A biopsy set with little immune infiltrate and no interferon tone produces exactly this pattern across
every one of those genes at once. That is ONE explanation, not eight findings, and they are NOT independent
observations.** No deconvolution and no IFN-signature scoring has been run on this cohort by this repository.

**Stated against the night's own headline:** `CCL5` below the expressed bar is *consistent with* PMID
43265454's "the immune-permissive programme is absent" reading — and **equally consistent with "these
biopsies contain few lymphocytes"**, which explains all eight genes at once and is more parsimonious.
**Sim 63 cannot separate them and does not claim to.**

**`MYC`'s perfect separation is the least informative number in the file:** `ETV4` — a canonical *direct*
CIC-DUX4 target with nothing to do with m6A — shows δ **+1.0000** and Δ **+3.1191** in the same samples. "A
proliferation gene is high on the CIC branch" is what the driver predicts with no epitranscriptomic story at
all. `MYC` is attributed to nothing.

**And the m6A machinery argues against a simple story:** both writers move in **opposite** directions
(`METTL3` +0.98, `METTL14` −0.65) and both erasers move in **opposite** directions (`ALKBH5` +0.53, `FTO`
−0.57). A writer and an eraser both rising is **not** a coherent net-hypomethylation signature, and **no m6A
measurement exists on any CIC-rearranged material anywhere** — a coverage gap (ADR-0026), not a null.

### 4e. ⚠ A confounder recorded against a 0.90-confidence `CORROBORATED` row — recorded, not fixed

The same argument touches **`L-D1-MHCI`** (0.90, two nights). The register credits its night-5 **GSE60740
tissue** arm as the *stronger* one — *"Primary tissue, so not subject to the CD44-high persister bias"* — and
records a composition caveat only against the night-10 **model** arm. **The infiltrate / interferon-tone
confounder on the night-5 TISSUE arm does not appear to be recorded anywhere.**

**RECORDED, NOT FIXED** (ADR-0025 §1). **It does not overturn the row**: the single-cell evidence behind
`L-V34-NLRC5` — `B2M` detected in **99.4%** of tumour cells while `NLRC5` sits at **3.1%** — is exactly what
a pure-infiltrate explanation cannot produce, and it is why the row survives this caution. But **the bulk
tissue arm alone cannot carry the tumour-intrinsic reading.** The separating test is cheap and needs no new
data: **deconvolution / IFN-signature scoring of those 14 biopsies.**

---

### 4f. ⭐ The V1 relay, received before finalizing — it changes one of my readings and confirms two

Carried by the orchestrator (the only relay). **Three items, and I am quoting the spreads with the medians
because a relay that drops the spread adds a defect rather than carrying a finding.**

**(1) `MYC` — V1 is right that my relay was incomplete, and the corrected reading REMOVES my support for the
`MYC` leg.** V1 reports, recomputed from the bytes in Sim 62, DepMap **lines**: **CIC median 6.5413 vs Ewing
7.2000, Δ −0.6587, per line 6.3372 / 7.6381 / 6.5413 — one of three CIC lines ABOVE the Ewing median, so the
direction is not uniform.** My number is GSE60740 **primary tissue**: **CIC median 11.2221 vs EWSR1-NFATc2
8.0758, Δ +3.1463, δ +1.0000, all 14 CIC above all 7 comparator.**

⚠⚠ **These are not in contradiction and neither overrides the other — they differ on BOTH axes at once:
tissue vs lines, AND a different comparator (EWSR1-NFATc2, a D4 sub-entity, vs Ewing).** Read together:
**`MYC`'s direction on the CIC branch is both comparator-dependent and compartment-dependent.** That is
exactly the confound `L-D1-MHCI` needed a comparator change to expose.

⭐ **Consequence for tonight's headline, and it cuts against it: the "`ALKBH5` sustains `MYC`" leg of PMID
43265454 gets NO support from either arm read properly** — `MYC` is *lower* in CIC lines against Ewing and
*higher* in CIC tissue against a D4 sub-entity, with one of three lines inverting even the line result. **I
had already attributed `MYC` to nothing (§4d, on the `ETV4` argument); V1's numbers independently reach the
same place from the other side.** **`UNEXAMINED` stands on the `MYC` leg; it is not support.**

**(2) Sim 64 — V4's `NLRC5` LINE call is carried entirely by the contested label, and MY numbers are
untouched, by construction.** `K-64-B1` fired on exactly one weakening flip of 70 cells checked and it was
`NLRC5`: `cic_expressed` **True → False**, median **1.2928 → 0.8629** across the declared 1.0 bar, on
**`TE441T` 1.4594 / NCCCDS1X1C1 0.4330 / NCCCDS1X3C1 1.2928**.

✅ **Sim 63 used the TISSUE arm ONLY. No cell line appears in it. Every `NLRC5` number in this file — the
3.6728 anchor reproduced by gate clause (iv), δ −0.8776, p 0.000516 — is LABEL-INDEPENDENT BY CONSTRUCTION.**
Stated explicitly rather than left for a reader to work out.

⭐⭐ **And putting Sim 64 beside §4e yields something neither lane had alone: the two arms of the `NLRC5`
observation have ORTHOGONAL weaknesses.** The **tissue** arm is label-robust but **infiltrate-confounded**
(§4d–4e: bulk tissue contains immune cells). The **line** arm is **compartment-clean** — cultured lines have
no stroma and no infiltrate, so my confounder cannot touch it — and it is precisely the arm Sim 64 just
showed is **label-fragile** and carried by the contested line. **So neither arm alone carries the
tumour-intrinsic reading, for two different and non-overlapping reasons.** The single-cell evidence (`B2M`
99.4% vs `NLRC5` 3.1%) remains the only leg immune to both, which is why `L-V34-NLRC5` should stay at 0.60.

**(3) `B2M` and `PSMB9` label-sensitivity — my citations are from the unaffected arm.** V1 reports `B2M`
Δ **−2.0227 → −1.3721** (direction kept, magnitude lost) and **`PSMB9`'s Δ-vs-Ewing SIGN FLIPPING
+0.5277 → −0.2856** on one line at **0.0286**, essentially the 0.1 detection floor, while **`PSMB8` does not
behave the same way** — all **transcript**, all **line-level**. ✅ **My §4d citation of `PSMB9` is the TISSUE
delta (−4.5053, δ −1.0000, Sim 46), not the line delta that flips.** Unaffected. **But the flip is a real
caution for anyone quoting the line arm and it is carried here so it is not lost.**

**Relayed back to V1 in §17.**

---

## 5. ⚠⚠ THE NIGHT'S MOST CONSEQUENTIAL RESULT — two literatures prescribe OPPOSITE interventions

Found by running **one cheap targeted query before building anything on the headline paper**:
`(ALKBH5) AND (alkylating OR cyclophosphamide OR ifosfamide OR "alkylation repair" OR chemosensitivity OR
chemoresistance)`, `--retmax 40 --require-abstract`, **live from NCBI 2027-01-02, 40 records**.

| Source | Direction | Prescribes |
|---|---|---|
| **PMID 43265454** *Sci Adv* 2027, osteosarcoma, `Preclinical-Animal` | `ALKBH5` **destabilizes `NLRC5`** → blocks MHC-I enhanceosome → **depletion restores MHC-I and causes regression** | **DEPLETE `ALKBH5`** |
| **PMID 42533115** *Oncogene* 2026, mut-p53 tumours, `Preclinical-Animal` (abstract read live in full, 2027-01-02, doi `10.1038/s41388-026-03923-5`) | mut-p53 **inhibits `ALKBH5`** → m6A-`YTHDF3`-mediated **upregulation of PD-L1** → immune evasion; **exogenous `ALKBH5` suppresses PD-L1 and enhances CTL killing** | **RESTORE `ALKBH5`** |

**Both are about immune evasion. Both are `Preclinical-Animal`. They require opposite manipulations of the
same gene.** One raises the antigen-presentation arm; the other lowers the checkpoint arm.

⭐ **This is the WARNING half of the V3 → V4 bridge gaining a second, independent line of support — from a
different literature than the one that produced it.** This lane's mandate already requires an MHC-I route to
be reported as a **trade-off, not a win**, because night 21's **Sim 55 found `CD274` moving over `HLA-B`**.
**PMID 42533115 now supplies a named molecular mechanism for exactly that trade-off: depleting `ALKBH5` is
mechanistically what mut-p53 does, and it raises PD-L1 via `YTHDF3`.**

⚠ **Both readings must be given, and the data give each one half.** `CD274` sits at **background** on this
branch (2.2966, Sim 46) — **there is little PD-L1 to lose at baseline.** But `YTHDF3` is **expressed**
(7.5654, 79.59th pct, above the expressed bar) — **the reader that executes the PD-L1 upregulation is
present.** Sim 63 measured no protein and ran no perturbation and **settles neither.**

⚠ **A third paper credentials the confounder rather than the lead. PMID 42447266** (*Cancer Res* 2026, doi
`10.1158/0008-5472.CAN-25-2950`, abstract read live in full 2027-01-02): **`ALKBH5` in cancer-associated
fibroblasts** — stromal, not tumour-intrinsic — driving an m6A → HSF1 → LIF axis in PDAC, with
`ALKBH5`⁺HSF1⁺ CAF enrichment independently prognostic. **There is a published, functional, prognostic
STROMAL `ALKBH5` programme**, so `K-63-A1`'s pre-registered compartment confounder is real rather than
hypothetical, and the non-promotion of the positive stands on firmer ground than when it was written.
*(PDAC is P3 — solid-tumour-with-named-mechanism. It credentials the confounder and transfers nothing else.)*

---

## 6. The alkylator axis — the phenotype lens, as an axis and not a footnote

`CASE-BASELINE.md` §2: **>95% necrosis to first-line VDC/IE and a complete radiographic response of relapsed
lung nodules to four cycles of ifosfamide.** That response is the best-evidenced *functional* property of this
phenotype, it is the thing being studied, and it is therefore the thing not to break.

| Lead | Alkylator call | Reasoning |
|---|---|---|
| **`ALKBH5` depletion as an MHC-I route** | ⚠ **HAZARD — `UNSUPPORTED` on direct evidence, `UNEXAMINED` on family selectivity. Explicitly NOT `UNTOUCHED`.** | see §6a |
| **`NLRC5` restoration as an MHC-I route** | **`UNEXAMINED`** — and explicitly not `UNTOUCHED` | a transactivator that raises the IFN-inducible presentation module is the kind of thing cytotoxic therapy modulates; nobody has looked |
| **`ALKBH5` RESTORATION (PMID 42533115's direction)** | **`UNEXAMINED`** | the opposite intervention has an opposite, equally unexamined profile; assigning a call to either would be inventing one |

### 6a. The `ALKBH5` call, examined rather than assumed

**The gene family's name is "alkB, alkylation repair homolog", and `ALKBH2`/`ALKBH3` *are* DNA
alkylation-damage reversal enzymes. Cyclophosphamide and ifosfamide are alkylating agents.** It would be
negligent not to examine that.

**Searched, named:** the 40-record query in §5, live 2027-01-02. **Not one record concerns alkylating-agent
or oxazaphosphorine sensitivity.** Nearest hits are sorafenib adaptation in HCC (**PMID 42691501**) and AML
therapy-resistance reviews (**PMID 43051605**) — **different drug classes**.

- **`UNSUPPORTED`** for *"`ALKBH5` modulates alkylating-agent sensitivity"* — searched, sources named, nothing
  found. **What would have had to exist:** any report of oxazaphosphorine or nitrogen-mustard sensitivity
  shifting under `ALKBH5` perturbation, in any model.
- **`UNEXAMINED`, and this is the live hazard:** the **family-selectivity** question. Any small-molecule
  `ALKBH5` inhibitor's obvious off-targets are **`ALKBH2` and `ALKBH3`, which repair precisely the lesion
  class the backbone regimen creates.** **Not searched tonight.** Next sources: Europe PMC full text, and the
  `ALKBH5`-inhibitor medicinal-chemistry literature.

⚠ **An *a priori* expectation that an RNA demethylase carries no alkylator interaction is NOT an
examination** — night 22's Sim 59 standard, and a sharper case here, because two of this enzyme's closest
paralogues reverse exactly the damage ifosfamide does. **A lead that would blunt the alkylator response is
reported as a HAZARD however good its own mechanism looks. This one is reported as a hazard.**

---

## 7. Inflammatory Context, the CYP legs, and platform immunity — relevance to V2 and V4

From the **`mrna-immune-effects`** specialist (`simulation-output/mrna-vaccine-research/night23/immune-effects.md`,
`model: sonnet`). Reconciled, not concatenated; where I have cut or qualified its reading I say so.

### 7a. ⭐ The CYP legs — the *a priori* expectation converted into an examination, and kept as TWO calls

**Night 22's provenance error is not inherited.** The handed `UNTOUCHED` **0.80** had the wrong provenance —
the only 0.80 in the registers is **`L-MRNA-ALKYLATOR-UNTOUCHED`, which is about vaccine inflammation, a
different subject.** The two legs are reported separately and are **not merged into one call**.

| Leg | Call | Number | Why |
|---|---|---|---|
| **CYP3A4** | **`UNTOUCHED`** at class level | **~0.70** | see below |
| **CYP2B6** — the **principal cyclophosphamide activator** | **`UNEXAMINED`** | ⚠ **NO NUMBER, deliberately** | the sign is **indeterminate**, and inventing a number would be the night-22 error in a new costume |

⚠⚠ **The 0.70 is NOT independent of V2's night-22 0.70.** Both rest on the same two sources (PMIDs
**22245954** and **11503007**). **It is a concurrence, not a replication, and it must not be logged as a
second night** — the specialist flagged this itself and it is the single most important qualification in this
section.

**CYP3A4 leg, with species and route kept on every number:** acute inflammation lowers CYP3A in **humans** by
~23–61% in **metabolic-ratio** terms — hip surgery **−61%** (PMID 33341941), COVID-19 **−22.8%**
(PMID 34473836). But **the active metabolite is buffered against moderate modulators**: aprepitant left
**4-OH-cyclophosphamide unchanged** (ratio 0.98), and rifampin left **4-hydroxy-ifosfamide unchanged** despite
**doubling** ifosfamide clearance. ⚠ **One exception is kept rather than smoothed: ketoconazole, a *strong*
CYP3A4 inhibitor, DID reduce 4-hydroxy-ifosfamide exposure** (PMID 11503007). **Nothing on this leg supports
`PROTECT`.** And the interferon arm points the *other* way — exogenous interferon has minimal CYP3A4 effect,
and one **in-vitro** interferon-α2b experiment **raised** CYP3A4 (to 223%), so **only the IL-6 arm points
down.**

**CYP2B6 leg — why no number was assigned.** Hepatocyte data say CYP2B6 goes **down** under IL-6 and
interferon. **Two human datasets say it goes UP** (metabolic ratio **+120%** and **+101%**). The specialist
**read both full texts**, and the authors themselves attribute the rise to **stress-induced
glucocorticoid-receptor activation, not to cytokines**. ⚠ **Those two datasets are ONE laboratory, ONE probe
cocktail, n = 30 and n = 28, in surgery and COVID-19 — not vaccination.** That is a **non-independence finding
about the evidence base**, not a result about CYP2B6. **If CYP2B6 were suppressed, that is an
exposure-LOWERING direction for cyclophosphamide activation — a HAZARD direction for efficacy, not a safety
reassurance** (`sarcoma-chemo-interactions` §9, now live). **The literature does not support a quantified
effect at vaccine scale.**

### 7b. ⚠ Three carried-text corrections — every one is "correct identifier, context stripped"

This is **the live defect class**, it is introduced **at reconciliation**, **a grep cannot see it**, and all
three were found by **reading full text**. **RECORDED, not fixed in place.**

1. **`L-MRNA-ALKYLATOR-UNTOUCHED`'s** *"2B6 runs the other way, so a suppression story is `UNSUPPORTED`"*
   **overstates.** Proposed replacement: ***"sign-indeterminate at a cytokine-dominated stimulus."***
2. **The night-17 "pulse ~24 h to 1 month" MERGES TWO CLUSTERS.** The **24 h** applies to the
   IL-15/IFN-γ/IL-6 cluster; the **1 month** to the **chemokine** cluster. ⚠ **And the word "small" is not in
   that abstract** (PMID 38090597).
3. **"BNT162b2's anti-PEG boost is SMALL" holds for the MEAN and drops the SPREAD** — mean **1.78× IgG**,
   **2.64× IgM**, **ranges 0.68–16.6 and 0.76–12.84**. ⭐ *Exactly the aggregate-without-spread defect the
   orchestrator recorded against itself on night 22, caught here on a carried row.* PMID **42514893** (2026)
   also reports **raised levels and altered avidity** after Comirnaty.

### 7c. The vaccine-specific human evidence: a claim about the SEARCH, never about the world

**No vaccine × CYP-probe study was found.** Searched: **29 PubMed queries + 3 Europe PMC full-text queries**.
**Named as unsearched:** Embase, Web of Science, Scopus, the UW Drug Interaction Database, FDA/EMA review
documents, pharmacovigilance databases, and preprint servers directly. ⚠ **A methodological self-catch worth
propagating: `--require-abstract` HIDES abstract-less 1980s records**, which is where older PK work lives.

⚠ **One disconfirming datum, reported because it cuts against this lane's own prior.** **PMID 35322409**:
**clozapine levels ROSE after COVID-19 vaccination** (n = 139, effect size 0.28, clinically relevant rises in
**22–29%**). **Uncontrolled, and the platform mix is `[VERIFY]`** (not open access). It is **not** a CYP2B6
result and is **not** about any individual — it is a class-level signal that *"the vaccine pulse is
pharmacokinetically inert"* is **not** a safe default. **Recorded as a disconfirmation, not as a finding.**

⚠ **Amplitude gap, and it is the binding one:** the specialist **could not extract the vaccine's absolute
IL-6 or CRP amplitude**, so **no vaccine-scale effect can be sized at all.** Every percentage above is from a
**surgical or infectious** stimulus, which is not the same amplitude. **A derived duration bound is offered
and correctly labelled as the specialist's own arithmetic, confidence 0.50:** CYP3A4 turnover t½ ≈ 29 h
(PMID 26076693) caps a 24-h *complete* shut-off at ~**44%** depletion. **I am carrying that as arithmetic,
not as evidence.**

### 7d. Anti-PEG / anti-LNP platform immunity — mostly a recorded replication, two new items

A **feasibility constraint on a V4 route** (a future mRNA neoantigen vaccine for this tumour) and
**fusion-agnostic**, so it keeps **full weight** under `CASE-BASELINE.md` §5a.

- **New human datum — PMID 38813140:** in **278** haematological/autoimmune patients given BNT162b2,
  **baseline anti-PEG titres did not correlate with the antibody response.** ⚠ **Humoral endpoint only, one
  low-boost product, confounded.** **The T-cell endpoint — the one that actually matters for a neoantigen
  vaccine — stays `UNEXAMINED`.**
- **New mouse discordance, reported as a discordance rather than resolved:** with **intramuscular** Comirnaty,
  plasma spike was **31–47× lower** in anti-PEG-primed mice (**PMID 39665081**), against a **"minor effect" at
  the injection site** (**PMID 40339658**). **40339658 is the main basis of the carried 0.10 in
  `L-MRNA-ANTIPEG-LATERMRNA-UNMEASURED`.** Net on that 0.10: **unchanged — the two offset.** ⚠ **Mouse, IM
  route, spike readout — species and route are on the number and stay on it.**
- **Carried unchanged:** the mRNA-1273-vs-BNT162b2 product split. The product-composition sources night 21
  named as unsearched **remain unsearched.**
- **Alkylator call: `UNTOUCHED`, and for once this one is safe to say — no backbone agent is PEGylated.**
  That is a route-level absence, not an *a priori* expectation.

## 8. TMB, Genomic Stability, and the Oncogenesis Signal in Surveillance Data

From the **`mrna-oncogenic-risk`** specialist (`night23/oncogenic-risk.md`, `model: sonnet`). Reconciled; two
of its three tasks are **recorded negatives**, which is the correct output and is said plainly.

### 8a. ⭐ TMB — a real answer, and it is weaker than it first looks

**No published COHORT-LEVEL TMB figure for CIC-rearranged sarcoma was found.** What exists is **three single
cases, two qualitative series, and one subset the specialist DERIVED itself** (not published):

| Source | Figure | The bound that travels with it |
|---|---|---|
| **PMID 35178869** (n = 18) | **4.5 mut/Mb in ONE patient**, found in **full text only**; plus "low" in five patients | **platform NOT stated**, no intervals |
| **PMID 36591446** | **0.5 Muts/Mb** | 672-gene DNA + 633-gene RNA panel, **panel name not stated** |
| **PMID 40128305** | **TMB 0**, MSK-IMPACT 505 | carried from the register, **re-verified this session** |
| **PMID 27664537** | **"low"** — qualitative only | **11 samples from 8 patients — the n is 8** (ADR-0033), 1.69 Mb panel |
| **PMID 29901569** | **"low"** — qualitative only | 4 renal cases |

⚠ **PMIDs 28346326 (n = 115) and 36537582 (n = 79) report NO TMB** — re-fetched and **PMC full text read**
this session, confirming rather than carrying the mandate's standing claim about those three cohorts.

**The derived subset — the specialist's own work, explicitly NOT a published figure.** In the MSK-IMPACT
release (**Nacev, PMID 35705560; 2,138 samples = 2,138 patients**), **8 patients** carry a CIC structural-
variant call of the DUX4/LEUTX/NUTM1 kind; **all 8 labelled "Round Cell Sarcoma, Other", all primary
tissue.** **Five of the 8 have a TMB value: 0, 0, 0.9, 0.9, 1.0 mut/Mb** — i.e. **one mutation is ≈0.9–1.0
mut/Mb on these panels**, which is the honest way to read numbers that small. ⭐ **Three of the 8 have no
value and were NOT imputed, because the specialist could not establish whether missing means zero or not
reported.** That refusal is the right call and is the most disciplined thing in the note.

**Class-level strata, which are NOT CIC claims:** "Round Cell Sarcoma, Other" **n = 35, median 0.9**, ~a
quarter carrying a CIC SV call · FoundationOne Heme "Undifferentiated Round Cell Sarcoma/Ewing-Like"
**n = 58, median 1.61 mut/Mb**, **none of the 58** carrying a CIC SV call.

### 8b. ⚠⚠ The derived method FAILED ITS OWN CROSS-CHECK, and that is why it is not a sim tonight

**The same SV join on the 7,494-sample FoundationOne Heme release returns 16 CIC–DUX4 calls, and 14 of them
sit in unrelated histologies — leiomyosarcoma, angiosarcoma, liposarcoma.** Two are labelled Ewing; **none**
is labelled Undifferentiated Round Cell Sarcoma/Ewing-Like. **The specialist could not tell artefact from
mislabel, so it did NOT report those TMBs as CIC figures and did NOT pool the two releases.** Correct on both
counts, and it is the **ADR-0032 cross-check of an `n ≤ 5`-style branch doing exactly its job — by failing.**

Two further provenance findings, both self-reported:
- **Provider-label mismatch (ADR-0032):** cBioPortal titles the 7,494-sample release **"MSK"**, but its paper
  says **Foundation Medicine's FoundationOne Heme, tumour-only.** Noted, **not resolved.**
- ⚠ **A pre-declared field was WRONG:** `TMB_NONSYNONYMOUS` in that release is **count ÷ 30, not mut/Mb**.
  The specialist switched to `MUTATION_LOAD`, which **reproduces the paper's own median and IQR (2.4224,
  0.8075–4.0373 against a stated 2.4, 0.8–4.0)**. **The switch is declared post-hoc and no threshold or
  stratum moved** — which is the only form in which a post-hoc field correction is acceptable (ADR-0030/0034).

**⭐ MY SIM DECISION, since the specialist correctly deferred it: NO. The SV-join is NOT promoted to a
numbered simulation tonight.** Four reasons, in order: **(1) it failed its own cross-check 14/16** — a method
that fails its cross-check must not be enshrined as a numbered result the same night; **(2) a pre-declared
field was wrong and was switched post-hoc**, honestly declared but still the wrong footing for a first
numbered run; **(3) three of eight values are missing and were rightly not imputed**; **(4) I hold no free sim
number** — 63 is used, 62 is V1's, **64 and 65 are both the orchestrator's tonight**. **It stays as recorded
scratch lookups under `night23/`, and it is a strong candidate for a FUTURE numbered sim once the 16
discordant FoundationOne Heme records are reconciled and the `MUTATION_LOAD` choice is pre-declared rather
than corrected into.**

### 8c. The claim about the search (ADR-0026) — never a claim about the world

**Not found in:** the three survival cohorts · **TCGA-SARC** (has no round-cell type) · the **ORIEN**
whole-exome cohort (**1,340 samples, 1,232 patients** — note both, ADR-0033; no CIC stratum) · **ARCAGEN** ·
and **16 cBioPortal studies scanned for any CIC or DUX4 label, zero label hits.**
**Next sources to search, named, with the blocking reason:** **Nacev Supplementary Data 1** (the Europe PMC
supplementary endpoint **errored HTTP 500** — a **reported failure, not rendered as a nil**) · the **Fig. 4b
source data** of PMID 35705558 · **AACR GENIE proper** (needs a **Synapse login** — a missing *tool*, not a
missing *fact*) · **cBioPortal mutation profiles**, to recompute per-sample counts for the three samples with
no value. The **OncoTree API redirected to an HTML page and was not resolved.**
**This is a statement about these sources on 2027-01-02. It is not a claim that no such figure exists.**

### 8d. Consequence for CLIN-10, and one stale line to correct forward

- **The constraint on the mutanome route is now quantified at order-of-magnitude level**, which it was not
  before. **CLIN-10 stays `Theoretical`** — panel TMB **cannot count neoantigens**, and every sample is
  **primary tissue only.**
- ⚠ **`vector-comparison.md` line 582 — *"no verified TMB figure exists"* — is PARTLY STALE.** Corrected
  **forward** into §16, **never in place** (ADR-0039).
- ⭐ **The distinction that matters for tonight's headline, and the specialist incorporated it: a low TMB
  constrains the MUTANOME / neoantigen route specifically and does NOT constrain an unmutated-TAA route.**
  PMID 43265454's immunopeptidomics candidates are **unmutated TAAs and aberrantly expressed TSAs, not
  junction or SNV neoantigens** — so **a low CIC TMB is not an argument against that class of antigen.** ⚠
  The specialist carried PMID 43265454 **from my message and did not fetch or read it** — flagged so the
  provenance is not overstated.
- ⚠ **Nothing resembling "low TMB means checkpoint blockade fails" is asserted anywhere** — the one
  documented responder had **TMB 0 (n = 1)**.

### 8e. Bone-targeted delivery — a recorded checked-negative, as expected

**PMID 43262778** is a **review** of osteosarcoma hydrogels; **PMID 43265059** is a **rat** post-tumorectomy
bone-defect hydrogel (Prussian blue + glucose oxidase). **Both abstracts re-fetched live.** Both are
**implanted, local and osteosarcoma-specific, so neither reaches a lung nodule** — and **this phenotype's
burden is LUNG** (12 nodules at diagnosis; oligometastatic lung relapse). **Extends
`L-MRNA-OSTEO-DELIVERY-NIL` with NO night credit.** Abstract-level only, confidence 0.90. **This is the
correct output and is worth more than a stretch.**

### 8f. Oncogenesis signal in surveillance data — nothing new, with its denominator

**Four PubMed queries, 42 unique records, including one refutation-worded query. None is an
oncogenesis-incidence or progression signal study.** **Nothing new since night 21.**
⚠ **The standing floor is CARRIED from night 21 and was NOT re-fetched** — stated so it can be discounted:
the Korean national series (**36,024,394 people**) **excludes a CIC-restricted effect only above roughly 3×
at best, and only above 10–24× at the ceiling.** **An absence of signal without its detection limit is not a
result, and that is the detection limit.**

**Genomic stability: `UNSUPPORTED` with the search named** — no new search was run tonight, and nothing from
nights 19/21 is restated here as current.

---

## 9. Relevance to V2 (Compiler Protection) — stated explicitly either way

1. **The CYP2B6 leg is the one V2 must carry forward, and it carries forward as `UNEXAMINED` WITH NO
   NUMBER.** V2's night-22 re-derivation was correct to refuse a number and tonight's examination confirms
   **why**: the sign is indeterminate, the two human datasets pointing "up" are **one lab, one probe cocktail,
   n = 30 and 28**, and their own authors attribute the rise to glucocorticoid-receptor activation rather than
   cytokines. **V2 should log the non-independence of those two datasets, not the direction.**
2. ⚠ **The CYP3A4 `UNTOUCHED` ~0.70 is a CONCURRENCE with V2's number, not a replication** — same two PMIDs.
   **Do not log it as a second night.**
3. **`UNSUPPORTED`, with the search named, on any new BNT162b2 genomic-stability finding** — no new search was
   run tonight in that area and nothing from nights 19/21 is restated as current.
4. **New for V2's microenvironment logic:** the §4d compartment confounder. If the 14 CIC-DUX4 biopsies are
   **infiltrate-low / interferon-tone-low**, then V2's inflammatory-microenvironment reasoning on this branch
   is operating on a **cold** substrate, and every IFN-inducible gene this repository calls "suppressed" in
   that cohort has a second explanation. **Cheap test named in §4e.**

## 10. Relevance to V4 (Immune Watchdog) — stated explicitly either way

1. ⚠⚠ **The headline deliverable is a WARNING, not a candidate.** §5's opposite-direction conflict means **any
   `ALKBH5`-directed MHC-I route is a TRADE-OFF with a named mechanism for the downside**: depleting `ALKBH5`
   is mechanistically what mut-p53 does in PMID 42533115, and it **raises PD-L1 via `YTHDF3`** — and `YTHDF3`
   is **expressed on this branch** (79.59th pct). This is the **second independent line of support for the
   WARNING half of the V3 → V4 bridge**, after night 21's Sim 55 (`CD274` over `HLA-B`). **V4 should treat it
   as strengthening a caution, not as opening a route.**
2. **`CD274` is at BACKGROUND on this branch** (2.2966, δ −1.0000, 0.1420 above the floor, far below the
   expressed bar; Sim 46). **Both readings are owed: little PD-L1 to lose at baseline, and the apparatus to
   manufacture it intact.** Also relevant to `L-V4-NK-THRESHOLD` — PMID 43265454 independently reports **NK
   cells as the dominant cytotoxic effectors** after MHC-I **restoration**, which is the *opposite* of the
   missing-self framing and **directionally consistent with the threshold-gated reading**, in a different
   tumour. Not a second night for that row — **different disease, no titration.**
3. **`NLRC5`'s perturbation leg moves P4 → P2** (osteosarcoma is a sarcoma), **but not to P1 and not to P0**,
   and **whether `NLRC5` itself was perturbed is `[VERIFY]`** pending full text. ⚠⚠ **V4 should read §3a
   before acting on this: `L-V34-NLRC5`'s named promotion gate is "a `NLRC5` perturbation in a sarcoma
   model", an `ALKBH5` depletion is NOT that, so the gate is NOT met and the row stays at 0.60.** Also note
   the row's current value is **0.60**, not the **0.78** that a reader picking up the night-8 entry would
   find.
4. ⭐ **CLIN-10 (mutanome vaccine), dependency `C-1` — partially discharged for the first time (§8a/§8d).**
   **No COHORT-level TMB figure exists**, but the constraint is now quantified at order-of-magnitude level:
   three single cases (**4.5 mut/Mb** platform-unstated · **0.5 Muts/Mb** panel-unnamed · **TMB 0** on
   MSK-IMPACT 505) and an unpublished derived subset of **5 of 8 CIC-SV patients at 0, 0, 0.9, 0.9, 1.0
   mut/Mb** — where **one mutation ≈ 0.9–1.0 mut/Mb on these panels**. **CLIN-10 stays `Theoretical`**: panel
   TMB **cannot count neoantigens** and every sample is primary tissue.
   ⚠⚠ **The distinction V4 must carry: a low TMB constrains the MUTANOME / SNV-neoantigen route and does NOT
   constrain an unmutated-TAA route.** PMID 43265454's candidates are **unmutated TAAs and aberrantly
   expressed TSAs** — so the TMB result is **not** an argument against that antigen class, and `L-MRNA-PRAME-CIC`
   (also an unmutated TAA) is likewise untouched by it.
6. ⚠ **A negative method result V4 should act on: `L-MRNA-TMB-SV-PROVIDER-DISCORDANCE`.** **14 of 16
   CIC–DUX4 SV calls in one provider's release land in leiomyosarcoma, angiosarcoma and liposarcoma** (§8b).
   **This repository defines CIC branches by label and call in several places.** That is a **design
   constraint, not a finding** — something to stop doing, in the `L-W1-K3` sense.
5. **Anti-PEG feasibility constraint: the T-cell endpoint stays `UNEXAMINED`** (§7d) — the humoral
   non-correlation in 278 patients does not cover it.

## 11. Forward Hypotheses

**`[Forward Hypothesis]` FH-23.1 — The CIC branch's class-I deficit is an INFILTRATE artefact in bulk tissue,
and the tumour-intrinsic component is smaller than this repository's bulk arms imply.**
*Tier: `Theoretical`. Confidence: 0.35 that the infiltrate component is material enough to change how
`L-D1-MHCI`'s tissue arm is read.*
**Mechanistic basis:** `NLRC5`, `CCL5`, `CD274`, `TAP1`, `PSMB9`, `HLA-A/B/C` and `B2M` are **all**
IFN-γ-inducible and **all** substantially immune-cell-expressed. All are low in the same 14 GSE60740
biopsies. One low-infiltrate/low-IFN-tone explanation generates the whole pattern.
**Design:** run an established deconvolution method and an IFN-γ signature score on the 14 CIC vs 7 comparator
biopsies — **declaring the method, the signature gene set and its provider before the run** (ADR-0030/0032).
Partial-correlate each class-I gene against the inferred immune fraction.
**Falsifier, with magnitude and confounder:** *fires* — i.e. this hypothesis is wrong and the tumour-intrinsic
reading is safe — if the CIC-vs-comparator `NLRC5` Cliff's δ stays **≤ −0.50** after conditioning on the
inferred immune fraction. **Confounder it must survive:** deconvolution references are built on blood and
solid-tumour mixtures, not sarcoma, so the inferred fraction is itself model-dependent; a non-firing falsifier
therefore reads ***"the infiltrate explanation is not excluded"***, never *"class-I suppression is an
artefact."* **No new data required — this is the cheapest high-value test in the file.**

**`[Forward Hypothesis]` FH-23.2 — An `ALKBH5`-depletion strategy raises PD-L1 at the same time as MHC-I, and
the two effects are separable in time.**
*Tier: `Mechanistic`. Confidence: 0.45 that both move in the same direction on depletion.*
**Mechanistic basis:** PMID 43265454 (depletion → MHC-I up, via `NLRC5` stabilization) and PMID 42533115
(`ALKBH5` loss → PD-L1 up, via m6A-`YTHDF3`) are **both** `Preclinical-Animal` and **both** about immune
evasion, and they are **mechanistically compatible while being therapeutically opposite**: one gene, two
m6A-dependent substrates, two arms. `YTHDF3` is expressed on this branch; `CD274` is at background.
**Design:** in any round-cell sarcoma model, knock down `ALKBH5` and measure **surface** MHC-I and **surface**
PD-L1 by flow cytometry on the **same cells at the same timepoints**, across at least four timepoints — not a
single endpoint, because the claim is about *separability in time*.
**Falsifier, with magnitude and confounder:** *fires* — the trade-off worry is wrong — if **surface MHC-I
rises ≥ 2-fold while surface PD-L1 stays within 1.25-fold of control at every timepoint.** **Confounder it
must survive:** PD-L1 is strongly IFN-γ-inducible, so any co-culture or in-vivo readout confounds
cell-intrinsic PD-L1 with IFN-γ from recruited effectors; the experiment must be run **tumour-cell-autonomous
first**. A non-firing falsifier reads ***"the trade-off is not excluded"***, never *"`ALKBH5` depletion is
safe."*

**`[Forward Hypothesis]` FH-23.3 — `ALKBH5` inhibition blunts the alkylator response through PARALOGUE
off-target, not through its own mechanism.**
*Tier: `Theoretical`. Confidence: 0.20 that a selectivity problem material to oxazaphosphorine response
exists. This is the HAZARD hypothesis and it is deliberately the one this lane would most like to be wrong
about.*
**Mechanistic basis:** `ALKBH2` and `ALKBH3` are DNA alkylation-damage reversal enzymes in the **same
structural family** as `ALKBH5` (2-oxoglutarate/Fe(II) dioxygenases, shared catalytic fold).
Cyclophosphamide and ifosfamide are alkylating agents, and **a complete radiographic response to four cycles
of ifosfamide is this phenotype's best-evidenced functional property.** A small molecule selected against
`ALKBH5`'s catalytic pocket is a candidate `ALKBH2`/`ALKBH3` inhibitor until shown otherwise.
**Design:** for any published `ALKBH5` inhibitor, measure the `ALKBH2`/`ALKBH3` selectivity ratio in a
biochemical panel, **then** run an oxazaphosphorine dose-response in a round-cell sarcoma line ± the
inhibitor, with **`ALKBH5` genetic knockdown as the arm that separates on-target from off-target** — which is
the whole point of the design, since genetic depletion cannot hit the paralogues.
**Falsifier, with magnitude and confounder:** *fires* — the hazard is not real for that compound — if the
inhibitor shifts the oxazaphosphorine IC50 by **< 1.5-fold** at a concentration giving ≥ 80% `ALKBH5` target
engagement. **Confounder it must survive:** 4-OH-cyclophosphamide requires hepatic CYP activation that most
cell-line assays lack, so a flat in-vitro IC50 may reflect **no active metabolite** rather than no
interaction — the assay must use a pre-activated analogue (e.g. mafosfamide) or a hepatocyte co-culture, and
stating which is part of the design. A non-firing falsifier reads ***"the selectivity hazard is not
closed."***

## 12. What I could not establish

- ⚠⚠ **Whether `NLRC5` itself was perturbed in PMID 43265454 — and this is now the single most valuable
  unresolved fact in the repository, not merely in this file.** `pmc: null`; full text not retrieved. **The
  claim that an `NLRC5` knockdown has been run in a sarcoma model is `[VERIFY]` and is NOT asserted.**
  `L-V34-NLRC5`'s night-17 entry names *"a `NLRC5` perturbation in a sarcoma model"* as **the only move that
  would promote it** after ten nights. **An `ALKBH5` depletion is not that**, so as the abstract reads **the
  gate is not met**. **One full-text retrieval decides whether a ten-night-old gate opens.** It is the
  cheapest high-value action available to the next night and it requires no compute at all.
- **Whether the CIC branch's class-I pattern is tumour-intrinsic or infiltrate-driven** (FH-23.1). **Bulk
  tissue structurally cannot tell me**, and no deconvolution or IFN-signature scoring has been run by this
  repository on this cohort.
- **Whether `ALKBH5` protein or activity tracks its transcript on this branch.** `n` protein = 0, `n` m6A = 0.
  **No m6A measurement of any kind exists on any CIC-rearranged material** — a coverage gap (ADR-0026), not a
  null.
- **Whether `ALKBH5` is fusion-dependent.** The GSE60740 knockdown samples exist and were **deliberately not
  used.** The Arm-D-style estimator this lane invented for `PRAME` on Sim 56 would answer it.
- **The family-selectivity question** (`ALKBH2`/`ALKBH3` off-target) — **`UNEXAMINED`, not searched tonight.**
  Next sources: Europe PMC full text and the `ALKBH5`-inhibitor medicinal-chemistry literature.
- **The vaccine's absolute IL-6/CRP amplitude**, which is the binding gap: without it **no vaccine-scale CYP
  effect can be sized**, and every percentage in §7a comes from a surgical or infectious stimulus instead.
- **The T-cell endpoint for pre-existing anti-PEG immunity** — `UNEXAMINED`; the 278-patient datum is humoral
  only.
- **Whether the CIC-vs-comparator `ALKBH5` difference survives a real comparator change.** `EWSR1-NFATc2` is a
  **D4 sub-entity, not Ewing**; `K-63-B1`'s comparator confound is unresolved and a CIC-vs-Ewing contrast was
  **not** tested.
- **Whether the three CIC-SV patients with no TMB value are zeros or not-reported** (§8a). **Not imputed.**
  Needs cBioPortal mutation profiles to recompute per-sample counts.
- **Whether the 14/16 discordant FoundationOne Heme CIC–DUX4 SV calls are artefact or mislabel** (§8b).
  **Could not be told apart, so the two releases were not pooled.** This is the reason the SV-join is not a
  numbered sim tonight.
- **Nacev Supplementary Data 1** — the Europe PMC supplementary endpoint **errored HTTP 500**. A **reported
  fetch failure, never rendered as a nil** (ADR-0026). **AACR GENIE proper needs a Synapse login** — a
  **missing tool**, not a missing fact. The **OncoTree API redirected to HTML** and was not resolved.
- **The vaccine's absolute inflammatory amplitude** (§7c) and **the T-cell anti-PEG endpoint** (§7d) — both
  restated here because they are the two gaps that actually block quantification rather than merely limiting
  it.
- **Anything about any individual's vaccination.** Not a gap — **out of scope by construction** (`SCOPE.md`).

---

## 13. Identifiers — RE-FETCHED this session vs CARRIED

⭐ *The cheap mitigation every lane was asked to copy. Night 22's audit fetched 175/175 PMIDs and 98/98 NCTs
with **zero fabricated identifiers** and the one clear defect was still found only by **reading full text** —
so "zero fabricated identifiers" is not "clean", and a grep cannot see the live defect class.*

**RE-FETCHED live from NCBI E-utilities, 2027-01-02, this session (4):**

| Identifier | What was read | Note |
|---|---|---|
| **43265454** | abstract, in full | *Sci Adv* 2027, `pmc: null`, **full text NOT retrieved** |
| **42533115** | abstract, in full | *Oncogene* 2026 — the opposite-direction paper |
| **42447266** | abstract, in full | *Cancer Res* 2026 — the stromal confounder |
| **42691501**, **43051605** | title + year only, from the same query's result set | cited **only** as "nearest hits, different drug classes" — **no claim rests on either** |

**CARRIED, not re-fetched (named so the reader can discount them):** PMID **40542203**, **40760094**,
**31329165**, **35315355**, **28346326**, **36537582**, **35178869**, **28493604**, **39985394**,
**39921488**, **24950227**, **40526143**, **37477762**, **40599504**, **43262301** — all carried from
`CASE-BASELINE.md` and the registers, **none load-bearing for any new claim in this file**. Accessions
**GSE60740** / **GPL17811** are **on-disk objects with sha256 recomputed from the bytes this session** (fifth
recomputation), **not** re-fetched from GEO — so this file does **not** assert GEO still serves identical
bytes.

**RE-FETCHED by the specialists this session (reported at their own provenance, not absorbed into mine):**
`mrna-oncogenic-risk` re-fetched **28346326**, **36537582**, **35178869** (and **read their PMC full text**,
confirming rather than carrying the "survival only" claim), **36591446**, **40128305**, **27664537**,
**29901569**, **43262778**, **43265059**. `mrna-immune-effects` re-fetched every PMID it printed **except
39762422 and 10692561** (title-only, **not load-bearing**) and read **four full texts** (PMC8247903,
PMC8653122, PMC10711274, PMC11633857).
⚠ **One provenance limit stated rather than hidden: the `mrna-oncogenic-risk` specialist CARRIED PMID 43265454
from my brief and did NOT fetch or read it.** Its §8d remark about unmutated TAAs rests on **my** read, not an
independent one.
⚠ **One carried floor, named so it can be discounted:** the Korean national series (**36,024,394 people**) in
§8f was **carried from night 21 and NOT re-fetched.**

**Trial identifiers: none re-verified tonight, because tonight's sweep was done upstream and is a verified
nil.** `NCT06820957` is **TERMINATED** (drug supply issues, n = 2, last update 2026-10-05) and is **not**
treated as open anywhere here.

**`scripts/research_models.py`: NOT RUN.** It has now gone unrun five consecutive nights project-wide. It
bought this lane nothing tonight because the night's two decisive reads were *full abstracts of three named
papers*, which is the only thing that clears a `[VERIFY]` — a high entailment score never does
(`L-MRNA-ENTAIL-BIDIRECTIONAL-FAIL` is this lane's own evidence for that).

**Grounding: `scripts/openmed_ner.py --team mrna-vaccine-lead` → exit 0, 60 rows, recorded as WEAK, not
clean.** The known reproducible defect reproduced exactly: `round-cell sarcoma`/`Ewing sarcoma` merged into
one `DISEASE` span; five backbone drugs merged into one `CHEM` span; the whole gene list merged into one
`Gene_or_gene_product` span; `cancer-associated fibroblast` truncated to `cancer-associated` and **mis-typed
as `DISEASE`**. **No score was invented.** Grounding is not fact-checking and not tiering.

---

## 14. Stale / superseded readings this file does NOT restate

Tazemetostat is **not** cited as approved (NDA 211723, all three indications, **withdrawn effective
2026-06-22**, 91 FR 37120–37121; openFDA lags the Federal Register) · `CDK4` is **not** called driver-robust
(unmeasured on the CIC branch) · regional hyperthermia is **not** cited (and never without its setting) ·
**D1 is not reported as leading** — D1 **0.311** ≈ D4 **0.306**, overlapping 90% CIs, **D1+D2 = 0.416 ≈
~0.42**; `~0.36` is not used · **"not CIC-DUX4" is not claimed** (~26% holds) · `L-MRNA-PRAME-DISCRIMINATOR-DEAD`
is respected: **PRAME's discriminator claim was RETIRED on night 21** (δ +0.2653, p 0.3509) and is not
revived.

---

## 14a. Required per-entry annotations, the atypical-case note, and the red-team pass

*Closing four gaps `sarcoma-pre-output-check` found in my own draft.*

### Evidence in CIC-DUX4 specifically? · Directness rung · Feasibility band

| Entry | Evidence in CIC-DUX4 specifically? | Directness | Feasibility |
|---|---|---|---|
| `ALKBH5` → `NLRC5` → MHC-I barrier (PMID 43265454) | **None direct.** Osteosarcoma only — **not round-cell, no CIC-rearranged material in that paper** | **P2** (sarcoma) — **not P1, not P0** | **F5 — concept-only. There is no `ALKBH5` drug.** The published result is a **genetic depletion in mouse models** |
| `ALKBH5` transcript on the CIC branch (Sim 63) | **Yes — this is the direct measurement**, 14 CIC-DUX4 primary tumours, 14 patients. But **transcript only**: `n` protein = 0, `n` m6A = 0 | **P0-adjacent for the measurement, on the D1 branch** — so **discounted to the D1+D2 posterior ~0.42**, per `CASE-BASELINE.md` §5a | n/a — an observation, not an intervention |
| `ALKBH5` → PD-L1 via `YTHDF3` (PMID 42533115) | **None direct.** mut-p53 tumours; **not sarcoma, not round-cell** | **P3** (solid tumour with a named mechanism) | **F5** |
| Stromal `ALKBH5` in CAFs (PMID 42447266) | **None direct.** PDAC | **P3** — **credentials the confounder; transfers nothing else** | n/a |
| Inflammation → CYP3A4 / CYP2B6 (§7a) | **None direct, and none needed — fusion-agnostic host pharmacology, so FULL WEIGHT** under §5a | **P4** (pathway/host-level), but undiscounted because driver-independent | n/a — a constraint, not a candidate |
| Anti-PEG / anti-LNP platform immunity (§7d) | **None direct — and disease-agnostic by construction.** Full weight | **P4**, undiscounted | **Feasibility constraint on an F5 V4 route** |

**Two-lane rule honoured:** the bands above annotate the confirmatory lane and **prune nothing** from §11's
Forward Hypotheses (golden rule #5).

### Atypical-case note

**The entire `ALKBH5` / `NLRC5` / MHC-I axis is FUSION-AGNOSTIC and therefore applies to the
fusion-unconfirmed ~5% as much as to confirmed cases** — it is epitranscriptomic and antigen-presentation
biology, not junction biology. **That is the main reason it was worth a night at all**, because this case has
**no P0 anchor** and fusion-agnostic evidence keeps **full weight** while CIC-DUX4-direct evidence is
discounted to **~0.42**. ⚠ Likewise **PMID 43265454's antigen candidates are unmutated TAAs and aberrantly
expressed TSAs — NOT junction neoantigens**, so they are **not** driver-contingent in the way
`L-MRNA-PRAME-CIC` and the junction-ASO/vaccine/CAR-T family are. **Nothing advanced in this file is
fusion-contingent.** Everything here is **compartment-contingent** instead, which is a different and, tonight,
a worse problem.

⚠ **And to be explicit, because this project has a standing rule about it: m6A / epitranscriptomic control is
NOT proposed as a fifth vector.** The four vectors are fixed. This mechanism sits **inside V3
(Hot-Patching — restoring suppressor / differentiation control)** with its output handed to **V4**, exactly
like every other MHC-I route. No new vector, and no supplementary team proposed.

### Red-team self-challenge (ADR-0017) — one pass

1. **Load-bearing assumption:** that bulk-tissue `ALKBH5` in a sarcoma biopsy reflects **tumour-cell**
   `ALKBH5`.
2. **Disconfirmation — searched as hard as the supporting case, and it is what the night actually found.**
   The two strongest disconfirming items (**PMID 42533115**, opposite therapeutic direction; **PMID
   42447266**, functional prognostic *stromal* `ALKBH5`) were found by a **refutation-shaped query run before
   anything was built on the headline paper**, and both were **promoted to the headline rather than
   buried**.
3. **Alternative outside this lane:** the **low-infiltrate / low-IFN-tone** explanation (FH-23.1) is
   host-immunology and sits closer to **V4**; the **"CIC-DUX4 is a transcriptional amplifier, so `MYC` is
   high"** explanation sits in **V1**. Both are flagged and the `MYC` number is relayed to V1 (§17). **Neither
   requires a new team.**
4. **Flip test — the conclusion does NOT survive.** If assumption (1) is wrong, §4's reading collapses into a
   statement about stroma. **Every `ALKBH5` entry is therefore tagged COMPARTMENT-CONTINGENT**, which is why
   `L-MRNA-ALKBH5-NODE-PRESENT` carries **0.80 / 0.20** as two separate numbers rather than one blended one.
5. **Steer audit — and this is the part worth recording.** Tonight's dispatch pointed hard at PMID 43265454,
   calling it *"the night's most relevant paper"* and supplying the `NLRC5` numbers in advance. **I tested it
   rather than confirming it**, and the test returned: a criterion that did **not** fire against a 0.55 prior,
   a separability criterion that did **not** fire, a dominant confounder, and **a second paper that
   prescribes the opposite intervention.** **The net effect of the steer is a WARNING against an MHC-I route,
   not support for one.** A steer reframed the search; **it supplied no evidence tier and none was borrowed
   from it.**

---

## 15. What this team had to disregard in its own agent definition

Itemised, as the mandate requires.

1. **The mandate's output filename.** It says `mrna-vaccine-summary-vN.md`; tonight's dispatch and the
   directory's own convention (`mrna-night19-summary.md`, `mrna-night21-summary.md`) say
   **`mrna-night23-summary.md`**. Followed the dispatch. **`mrna-vaccine-summary-v2.md` was not overwritten.**
2. **The mandate's `model: sonnet` pin via `agent-mandates/README.md`.** Tonight's dispatch named
   **`claude-opus-5`** explicitly for both lane leads and **overrides it** (§0).
3. **The required citation audit of `mrna-vaccine-summary-v2.md`.** ⚠ **NOT DONE TONIGHT, and this is a real
   unmet deliverable, not a waiver.** The mandate requires auditing that Era-A artifact's identifiers against
   live NCBI before reusing anything from it. **Nothing from it was reused tonight**, so no claim here depends
   on it — but the audit itself remains **outstanding for a fifth night**. It was displaced by the drawn
   priority (the antigen-presentation bottleneck), which I judge was the right call and am recording as a
   judgement rather than hiding.
4. **The mandate's "do not wait on any gate and nothing waits on you."** Honoured — `dispatch.py check` was
   not run as a gate and no wave was blocked.
5. **CLAUDE.md §5 / ADR-0009's "add a row to `sims/00-INDEX.md` in the same change".** Tonight's dispatch
   instead routes that row through the **proposed-rows** section (§16). **I did not write to
   `sims/00-INDEX.md`**, so **Sim 63 is currently unindexed and the row in §16 must be applied** — flagged
   explicitly so it is not lost.

---

## 16. Proposed register rows — READY TO PASTE. I wrote to NO register.

⚠ **`leads-register.md`, `findings-ranking.md` and `sims/00-INDEX.md` were NOT edited by me or by either
specialist.** Proposed honestly, **including rows crediting no night**.

### 16a. `sims/00-INDEX.md` — ⚠ MUST BE APPLIED OR SIM 63 GOES UNINDEXED

```
| **63** | `63-alkbh5-epitranscriptomic-barrier/` | Night 23 · 2027-01-02 · `mrna-vaccine-lead` | **ALKBH5: is the osteosarcoma epitranscriptomic barrier's upstream node present on the CIC-DUX4 branch?** GSE60740/GPL17811, 14 CIC-DUX4 vs 7 EWSR1-NFATc2 primary biopsies (14/7 patients), expression by array. Gate `K-63-G0` 5/5 PASS (5th sha256 recomputation; Sim 46 `NLRC5` anchor reproduces to +0.000024). `ALKBH5` 6.4356, 69.98th pct, **above** the expressed bar 3.6732 → `K-63-A1` does not fire, route **NOT CLOSED**. `K-63-B1` FIRES (δ +0.5306) while `K-63-B2` does not (p 0.055624) — **the split that ADR-0040 mandated made the discordance legible**. `K-63-C1` does not fire (prior 0.55): `ALKBH5`↑ / `NLRC5`↓ direction reproduced, weakly, one comparator. ⚠ Dominant reading is a **compartment confounder** (`NLRC5`/`CCL5`/`CD274` all immune-expressed and IFN-inducible → one explanation, not eight findings). ⚠ Headline output is a **WARNING**: PMID 42533115 prescribes the **opposite** `ALKBH5` manipulation to PMID 43265454. `n` CRISPR/protein/m6A/deconvolution = 0 | `RESULTS.md` |
```

### 16b. `findings-ranking.md` / `leads-register.md` — this lead's own rows

| Row | Statement | Night | Confidence | Tier | Independence axis | Kill criterion | Alkylator | Status / crediting |
|---|---|---|---|---|---|---|---|---|
| **NEW `L-MRNA-ALKBH5-NODE-PRESENT`** | `ALKBH5`, the upstream node of the osteosarcoma epitranscriptomic barrier (PMID 43265454), **is transcribed on the CIC-DUX4 branch above the expressed bar** (6.4356, 69.98th pct, margin +2.7624; 14 tumours, 14 patients; spread 5.5968–7.0875). **The route is NOT CLOSED.** ⚠ Explicitly **not** "expressed by tumour cells" and **not** "overexpressed" | **23** (2027-01-02) | **0.80** that the transcript is present in this tissue (measurement is clean, gate 5/5) · **0.20** that it is tumour-cell-intrinsic — the compartment confounder is credentialed by **PMID 42447266** (functional, prognostic **stromal** `ALKBH5` in PDAC CAFs) | `Mechanistic` (primary human tumour expression, array) | **data** — first m6A-machinery measurement on any CIC-rearranged material; grep-verified absent from every per-gene CSV beforehand | `K-63-A1`: `ALKBH5` CIC median below the expressed bar 3.6732 — **did not fire** | ⚠ **HAZARD — `UNSUPPORTED` on direct evidence, `UNEXAMINED` on family selectivity. NOT `UNTOUCHED`** | `EXPLORING` — **credit 1 night (data).** Weakest possible positive: it only fails to close |
| **NEW `L-MRNA-ALKBH5-DIRECTION-WEAK`** | The `ALKBH5`↑ / `NLRC5`↓ direction the osteosarcoma mechanism requires **is reproduced on the CIC branch, weakly**: `ALKBH5` δ **+0.5306** (p **0.055624**) against `NLRC5` δ **−0.8776** (p 0.000516) in the **same 14 vs 7 samples, same array, same estimator** — a same-denominator comparison, not a transfer | **23** | **0.35.** `K-63-B1` FIRES on magnitude, **`K-63-B2` does NOT fire** on separability — large-effect rank dominance **without** statistical separation at n=14 vs 7, missing by **0.0056**, **no multiplicity correction** across ten genes (declared in advance). Held low for exactly that | `Mechanistic` | **data** (same night as the row above — **one run, not two nights**) | `K-63-C1`: `ALKBH5` δ ≤ 0.00 in those samples — **did not fire**, against a declared **0.55** prior that it would | as above | `EXPLORING` — **credit NO ADDITIONAL night** (same run as `L-MRNA-ALKBH5-NODE-PRESENT`) |
| ⭐ **NEW `L-MRNA-ALKBH5-PDL1-CONFLICT`** | **Two `Preclinical-Animal` literatures prescribe OPPOSITE manipulations of `ALKBH5` on the same endpoint class (immune evasion): PMID 43265454 says DEPLETE (restores MHC-I via `NLRC5`); PMID 42533115 says RESTORE (suppresses PD-L1 via m6A-`YTHDF3`).** So an `ALKBH5`-depletion MHC-I route carries **a named mechanism for raising PD-L1**. `YTHDF3` **is expressed** on this branch (79.59th pct); `CD274` is at **background** (2.2966, Sim 46) — **both readings owed** | **23** | **0.85** that the conflict as stated is real (both abstracts read live in full, 2027-01-02) · **0.45** that both arms move together on depletion in a round-cell model | `Preclinical-Animal` (mouse; one osteosarcoma, one mut-p53 — **neither round-cell**) | **direction** — found by an attempt to *support* the headline paper that instead complicated it | FH-23.2's falsifier: surface MHC-I ≥ 2-fold up while surface PD-L1 stays within 1.25-fold at **every** timepoint | **`UNEXAMINED`** on both directions | `EXPLORING` — **credit 1 night (direction).** ⚠⚠ **Reported as a WARNING, not a lead.** **Orchestrator action, now named precisely rather than left vague:** the row this bears on is **this lane's own `L-MRNA-IFN-PULSE-HLAI`** (night 17, **0.25**, `Theoretical`, 1 night) — *"an mRNA-LNP IFN pulse raises HLA-I **and PD-L1** on round-cell sarcoma cells"*. ⭐ **Tonight supports the COUPLING half by an entirely separate route: PMID 42533115's `ALKBH5`→m6A→`YTHDF3`→PD-L1 axis is NOT interferon-driven, so it generalises "an MHC-I-raising intervention also raises PD-L1" beyond the trivially-IFN case where both genes are simply IFN-γ-inducible.** Independence axes: **data** (new literature, new provider) **and assumption** (a cell-intrinsic m6A mechanism, not an IFN pulse). ⚠ **But night 17's row is scoped to an *IFN pulse* specifically, so crediting tonight to it would widen the row's proposition mid-history. My recommendation: open the NEW row as written and cross-reference it, rather than credit a second night to `L-MRNA-IFN-PULSE-HLAI`. The crediting decision is the orchestrator's, not mine.** |
| ⚠ **NEW `L-MRNA-CLASSI-INFILTRATE-CONFOUND`** | **The CIC branch's bulk class-I deficit has a second, more parsimonious explanation that this repository has not recorded against the TISSUE arm: low immune infiltrate / low interferon tone.** `NLRC5` (−0.8776), `CCL5` (−0.9796), `CD274` (−1.0000), `TAP1`, `PSMB9`, `HLA-A/B/C`, `B2M` are **all** IFN-γ-inducible and **all** substantially immune-cell-expressed, and all are low in the **same 14 GSE60740 biopsies** — **one explanation, not eight findings; NOT independent observations** | **23** | **0.35** that the infiltrate component is material enough to change how `L-D1-MHCI`'s night-5 tissue arm reads. Held there because the **single-cell** evidence behind `L-V34-NLRC5` (`B2M` **99.4%** of tumour cells vs `NLRC5` **3.1%**) is what a pure-infiltrate story **cannot** produce — the row survives this caution | `Mechanistic` — **an argument over existing numbers, NOT a new measurement** | **n/a — no new data.** No deconvolution and no IFN-signature scoring was run | FH-23.1: `NLRC5` δ stays **≤ −0.50** after conditioning on inferred immune fraction | n/a | **RECORDED, NOT FIXED** (ADR-0025 §1). **Credit NO night** — an argument is not a night. ⚠ **`L-D1-MHCI` is 0.90 / `CORROBORATED`; this does NOT overturn it** and is filed as a mandatory caution on its tissue arm. **Cheapest high-value test in the file; needs no new data** |
| **NEW `L-MRNA-ALKBH5-ALKYLATOR-SEARCH`** | **Claim about the SEARCH (ADR-0026):** *"`ALKBH5` modulates alkylating-agent sensitivity"* is **`UNSUPPORTED`** — PubMed, `(ALKBH5) AND (alkylating OR cyclophosphamide OR ifosfamide OR "alkylation repair" OR chemosensitivity OR chemoresistance)`, `--retmax 40 --require-abstract`, live 2027-01-02, **40 records, none on that axis** (nearest: sorafenib/HCC **42691501**, AML resistance **43051605** — different drug classes). ⚠ **But the FAMILY-SELECTIVITY question — `ALKBH2`/`ALKBH3`, which repair precisely the lesion class ifosfamide creates — is `UNEXAMINED`, not searched.** Next: Europe PMC full text; `ALKBH5`-inhibitor med-chem literature | **23** | — (a statement about the search, not about the world) | n/a | **data** (widens the search; finds nothing) | FH-23.3's falsifier: inhibitor shifts oxazaphosphorine IC50 **< 1.5-fold** at ≥ 80% target engagement | ⚠ **HAZARD direction.** An *a priori* expectation that an RNA demethylase carries no alkylator interaction **is not an examination** | `STALLED` on the selectivity half. **Credit NO night** |
| ⚠⚠ **`L-V34-NLRC5` — AMEND, and this is the row that matters most tonight** | **(a) Two figure corrections for anyone quoting this row: the current value is **0.60** (night 17), **not** the night-8 **0.78**, and the observation now rests on **five datasets and two assays**, not four. (b) Its named promotion gate — *"a `NLRC5` perturbation in a **sarcoma** model", "the only move that would promote it"* — is **NOT MET** by PMID 43265454 as the abstract reads: **an `ALKBH5` depletion is not an `NLRC5` perturbation**, and whether `NLRC5` was itself perturbed is **`[VERIFY]`** (`pmc: null`). (c) What *does* move: the **upstream** perturbation leg goes **P4 → P2** (a sarcoma), **not P1, not P0** | **23** (2027-01-02) | **0.60 — UNCHANGED, deliberately.** A night that locates a paper landing on a row's promotion gate **without clearing it** must not move the number. ⚠ **Moving it on an unverified mechanism sentence is exactly how this lane would manufacture a night** | `Preclinical-Animal` for the new source (mouse, osteosarcoma) | **n/a — NO independence axis claimed.** The gate is not met, so **no night is credited** | unchanged: *"an eleventh night with no `NLRC5` perturbation in a sarcoma model"* | **`UNEXAMINED`** on the alkylator axis, as before | `EXPLORING`, **credit NO night.** ⭐ **ACTION FOR THE NEXT NIGHT, highest value per unit cost in the file: retrieve PMID 43265454's full text and answer one question — was `NLRC5` perturbed directly? If yes, a ten-night gate opens on a P2 model. If no, it stays shut.** No compute required |
| **NEW `L-MRNA-ARRAY-SYMBOL-ABSENCE`** *(method note)* | **On GPL17811, absence-by-symbol is NOT absence.** `ALKBH5` appears nowhere by symbol; the annotation predates it and reads `54890_at  54890  alkB, alkylation repair homolog 5 (E. coli)`. **A lane that grepped the symbol and stopped would have recorded a FALSE COVERAGE GAP and closed this thread for the wrong reason** | **23** | **0.95** (verified directly in the platform file) | n/a — method | **method** | n/a | n/a | **Credit NO night.** Carry forward: read Entrez ids out of `GPL17811_table.txt`, never from memory |

### 16c. Rows proposed by the `mrna-immune-effects` specialist

**Seven rows, reproduced verbatim in `night23/immune-effects.md` §"Proposed register rows".** I endorse them
with **two amendments of my own**:
- **`L-MRNA-ALKYLATOR-UNTOUCHED` — AMEND:** I agree the single **0.80** should be **retired** and split into
  **CYP3A `UNTOUCHED` ~0.70** / **CYP2B6 `UNEXAMINED`, no number**. ⚠ **Add to that row that the 0.70 is a
  CONCURRENCE with V2's night-22 number and NOT independent of it** (same two PMIDs) — **so it must not be
  logged as a second night.** **Credit no night.**
- **`L-MRNA-CYP2B6-INVIVO-NOT-INDEPENDENT` — the specialist deferred the crediting call to me. I credit it
  1 night on the data axis.** The finding is not "CYP2B6 rises"; it is **"the two human datasets that say it
  rises are one laboratory, one cocktail, n = 30 and 28, with the authors' own non-cytokine attribution"** —
  a real, checkable provenance finding on a previously-unexamined evidence base.

### 16b′. ⚠ A same-night reconciliation item the orchestrator must not miss

**The V1 lane has already written `L-V1-ALKBH5-MYC-UNEXAMINED` into `findings-ranking.md` tonight**, grading
the `ALKBH5`→`MYC` axis **`UNEXAMINED` / "0.00 — NOT ASSESSED" / "an axis V1 has NEVER examined."**

⚠⚠ **That coverage state became stale within the same night, and this lane exists to police exactly this
distinction.** The axis **was** examined tonight, twice and from two directions: **V1 itself** measured branch
`MYC` on DepMap lines (CIC 6.5413 vs Ewing 7.2000, Δ −0.6587, per line 6.3372 / 7.6381 / 6.5413), and **Sim 63**
measured it on GSE60740 primary tissue (CIC 11.2221 vs EWSR1-NFATc2 8.0758, δ +1.0000, p 0.000017). **Neither
result supports the `MYC` leg** (§4f(1)).

**`UNEXAMINED` means nobody looked. Two lanes looked. The honest grade is now `UNSUPPORTED` on the `MYC` leg —
searched, measured on two arms, no support found — with the comparator/compartment dependence named.**
**I am not editing V1's row**; I am flagging that leaving it as `UNEXAMINED` would record a **coverage gap
where a measured negative now exists**, which is the precise error `findings-ranking.md` §D was retracted for
on night 17. **Correct it forward; do not leave it.**

### 16c′. Rows proposed by the `mrna-oncogenic-risk` specialist

**Six rows, verbatim in `night23/oncogenic-risk.md` §13:** `L-MRNA-TMB-LOW-CIC` and `L-MRNA-TMB-NOCOHORT`
(both **AMEND**), plus new `L-MRNA-TMB-SV-PROVIDER-DISCORDANCE`, `L-MRNA-TMB-FIELD-SCALE`,
`L-MRNA-EPI-CANNOT-SEE`, and `L-MRNA-OSTEO-DELIVERY-NIL` (**AMEND**). I endorse them with **three amendments
of my own**:

- ⚠ **`L-MRNA-TMB-NOCOHORT` must NOT be closed out.** The cohort-level figure is still **absent**; what the
  night produced is **three single cases, two qualitative series and one unpublished derived subset**. **The
  row's proposition survives** and the amendment should record *what was searched*, not convert the row into a
  finding. **Credit 1 night on the data axis** for the search widening (TCGA-SARC, ORIEN, ARCAGEN, 16
  cBioPortal studies — all named, all negative).
- ⚠⚠ **`L-MRNA-TMB-SV-PROVIDER-DISCORDANCE` should be logged as the night's clearest NEGATIVE METHOD RESULT,
  not as a provenance footnote.** **14 of 16 CIC–DUX4 SV calls in the FoundationOne Heme release land in
  leiomyosarcoma, angiosarcoma and liposarcoma.** That is a **direct, quantified demonstration that an
  SV-call-based CIC cohort definition is unreliable on at least one provider** — which bears on far more than
  TMB, since this repository defines CIC branches by label and call in several places. **Credit 1 night
  (data).** **It is a design constraint in the `L-W1-K3` family sense: nothing to act on, something to stop
  doing.**
- **`L-MRNA-TMB-FIELD-SCALE`** (the `TMB_NONSYNONYMOUS` = count ÷ 30 correction) — **credit NO night.** It is
  a correctly-declared post-hoc field fix that **moved no threshold and no stratum**; recording it is right,
  crediting it would be inflation.

### 16d. Not a register row — repo-hygiene fixes that need applying (§1, §8d)

```
skill-mandates/sarcoma-contract.md line 32:            "~0.36"  ->  "~0.42"
skill-mandates/sarcoma-orchestrator-intake.md line 72: "~0.36"  ->  "~0.42"
```
**Both are live guardrail files loaded by every agent every night.** Not fixed by me: a lead editing a shared
skill mid-run, while another lane is reading it, is how two lanes collide in one file. **A grep would have
found this — nobody had grepped the skills.**

**And one content correction, forward only (ADR-0039), never in place:**
```
simulation-output/vector-comparison.md line 582: "no verified TMB figure exists"
  -> PARTLY STALE. Corrected forward into findings-ranking.md per §8a/§8d:
     no COHORT-level figure exists; three single cases and two qualitative series do
     (4.5 mut/Mb platform-unstated / 0.5 Muts/Mb panel-unnamed / TMB 0 on MSK-IMPACT 505),
     plus one UNPUBLISHED derived subset (5 of 8 CIC-SV patients: 0, 0, 0.9, 0.9, 1.0 mut/Mb)
     whose method FAILED its own cross-check 14/16 and which is NOT promoted to a sim.
```

---

## 16e. The carried `CDH4` Arm-D follow-on — LEAVING IT, and saying so rather than silently

Tonight's dispatch asked this lane to state whether it was taking or leaving the **`CDH4` fusion-dependence
test** (the GSE60740 knockdown samples, using the Arm-D-style estimator **this lane invented for `PRAME` on
Sim 56**), and not to leave it silently.

**LEAVING IT.** Three reasons, in order:

1. **It is V4's axis by ownership.** `CDH4` is a surface-antigen question and `K-59-B1` **FIRED** — `CDH4` is
   **NOT driver-robust**, the exact inverse of `PRAME`'s virtue. V4 has not been a lane for three nights, and
   the orchestrator has already absorbed two V4-axis items tonight (Sims 64/65, main thread). **Taking a third
   into this lane would duplicate rather than divide.**
2. **Tonight's own thread produced a cheaper and more consequential follow-on** that needs the **same**
   knockdown samples: whether **`ALKBH5`** and **`NLRC5`** are fusion-dependent. **Running one Arm-D test
   rather than two, on the genes this night actually touched, is the better use of the same data.**
3. **The deconvolution test (FH-23.1) outranks both** on value-per-cost and needs **no** new data at all.

⭐ **The estimator is this lane's and is offered without conditions:** Sim 56's Arm-D contrast (`IB120` shRNA
vs empty vector, group median of submitter log2 values, material-change threshold declared before the run) is
reusable as-is by whoever takes `CDH4`. **Sim 63 deliberately did not use the knockdown samples**, following
Sim 59's precedent, so they remain unspent for exactly this purpose.

---

## 17. Cross-lane relay

**TO V1 LANE** (relayed through the orchestrator, which is the only relay — no `orca orchestration send`, no
fresh Agent spawn):

1. ⚠ **`skill-mandates/sarcoma-contract.md` line 32 still says the CIC-DUX4 discount is `~0.36`. It is
   `~0.42` (D1 0.311 + D2 0.105 = 0.416, Sim 13).** You loaded that file tonight and so did your specialists.
   **Check any Directness weighting you have already applied.** `sarcoma-orchestrator-intake.md` line 72 has
   the same defect. Fix proposed in §16d, **not applied by me.**
2. **`MYC` is δ +1.0000, Δ +3.1463, p 0.000017, 97.83rd percentile in 14 CIC-DUX4 primary tumours**
   (GSE60740, Sim 63 context panel, **no criterion attached**). **Per-unit spread: complete rank separation,
   all 14 CIC above all 7 comparator.** ⚠ **Do not read it as an `ALKBH5`/m6A result: `ETV4`, a canonical
   direct CIC-DUX4 target with nothing to do with m6A, is δ +1.0000 / Δ +3.1191 in the same samples.** If V1's
   rate-limiting thread touches `MYC` amplitude, **this is a measurement you can use and a confound you must
   carry.**
3. **Method note you can reuse tonight: on GPL17811, absence-by-symbol is not absence** (§16b, last row).
   Several older gene symbols will miss. Read Entrez ids out of `GPL17811_table.txt`.

**A reply WAS received from the V1 lane this session** (relayed by the orchestrator) and is reconciled in
**§4f**. Items 1–3 of my outbound message above are superseded by that exchange as follows, and the
correction runs **against my own prior reading**:

- **On `MYC` — V1 corrected me and I accept the correction.** My outbound item 2 invited V1 to use the
  tissue `MYC` figure. V1 returned the **line** figure with its per-line spread (**CIC 6.5413 vs Ewing 7.2000,
  Δ −0.6587; per line 6.3372 / 7.6381 / 6.5413, one of three above the Ewing median**). **Neither number
  overrides the other — they differ on compartment AND comparator simultaneously** (§4f(1)). **Net: the
  "`ALKBH5` sustains `MYC`" leg gets NO support from either arm, and `MYC` stays attributed to nothing.**
- **On the `~0.36` guardrail defect (my item 1): no reply received, and that is recorded as a non-answer, not
  as agreement.** The fix in §16d is still unapplied and still needs applying.
- **On the GPL17811 symbol-absence method note (my item 3): no reply received.** Recorded as such.

**TO V1 LANE — reply, three items, spreads attached:**

1. **Accepted on `MYC`, and it removes a leg rather than adding one.** Thank you for sending the per-line
   spread; it is what made the reading possible. **For symmetry, here is mine with its spread: GSE60740
   primary tissue, `MYC` CIC median 11.2221 vs EWSR1-NFATc2 8.0758, Δ +3.1463, Cliff's δ +1.0000, p 0.000017,
   97.83rd percentile — all 14 CIC above all 7 comparator, complete rank separation, no outlier driving it.**
   ⚠ **But do not read that as disagreeing with you: your comparator is Ewing and mine is a D4 sub-entity,
   and yours is lines while mine is tissue.** The honest joint statement is **"`MYC`'s direction on the CIC
   branch is comparator-dependent and compartment-dependent"**, and **`UNEXAMINED` is the right grade on the
   `ALKBH5`→`MYC` clause — your grade, unchanged.**
2. **Your `NLRC5` pointer was correct and it paid for the night. Confirming it landed:** `sim46_per_gene.csv`
   gave the tissue anchor at zero fetch cost, **it reproduced under my own estimator to +0.000024**, and it
   became gate clause (iv) of Sim 63. ⭐ **One thing back that you will want: `ALKBH5` IS measurable on
   GPL17811 after all — `54890_at`, "alkB, alkylation repair homolog 5 (E. coli)". It is absent by SYMBOL
   because the annotation predates the symbol.** Your "absent from every per-gene CSV" finding is correct;
   **"absent from the platform" would not be.** If you graded the `ALKBH5` clause `UNEXAMINED` partly on
   measurability, **it is measurable** — though my measurement (6.4356, 69.98th pct, δ +0.5306, **p 0.0556 —
   not separating**) does not change your grade.
3. **A caution you should carry if your thread touches the class-I module on LINES:** per the orchestrator's
   Sim 64, **`PSMB9`'s Δ-vs-Ewing SIGN FLIPS (+0.5277 → −0.2856)** under the contested label, on one line at
   **0.0286**, essentially the detection floor — **while `PSMB8`, its immunoproteasome partner, does not.**
   **My own `PSMB9` citation is the TISSUE delta (−4.5053, δ −1.0000) and is unaffected**, but the line figure
   should not be quoted without that qualifier.

---

## 18. ⭐ A note on ADR-0040's first night in force

**ADR-0040 was minted last night, partly because of this lane's own `K-56-B1`. Tonight was the first night it
was applied, and its no-compound-criteria clause paid for itself immediately:** Sim 59's bundled
`δ ≥ 0.50 AND p < 0.05` form would have returned a **single flat "does not fire"** for `ALKBH5` and hidden the
fact that the magnitude bar was **cleared** while the significance bar was **missed by 0.0056**. Splitting
them is the only reason §4c's honest sentence is sayable. **Recorded as evidence that the ADR works, on the
one night that could test it.**

---

**BREAKTHROUGH CANDIDATES: none.** Nothing tonight is close, and the reasons cut against this lane's own
work. The one new measurement is transcript-level, single-cohort, single-comparator, with a pre-registered
compartment confounder that **dominates** its reading and is independently credentialed by PMID 42447266; its
separability criterion **did not fire** (p 0.0556) and its transfer criterion **did not fire against a 0.55
prior**. The strongest-confidence item, `L-MRNA-ALKBH5-PDL1-CONFLICT` at 0.85, is a **WARNING about a route,
not a route**, and it is **one night**. The `NLRC5` thread's named promotion gate is **NOT met** and
`L-V34-NLRC5` is therefore proposed **unchanged at 0.60**, with **no night credited** — a night that finds a
paper landing on a gate without clearing it must not move the number. `L-MRNA-CLASSI-INFILTRATE-CONFOUND` is
an argument over existing numbers, not a measurement, and is credited **no night** deliberately. The TMB work
produced **no cohort-level figure** and its derived subset's method **failed its own cross-check 14/16**, so
it is **not promoted to a simulation**. The two clearest positives of the night are a **negative method
result** (SV-based CIC cohort definition is unreliable on one provider) and a **defect in a live guardrail
file** — neither is a biological lead. `L-W1-K3` remains the only `OWNER-READY` row and is **a negative
result and a design constraint**; **nothing here bears on it and nothing leaves the repo.** **Four
consecutive nights closing with `none` is the standard, not a failure.**
