# Sim 62 — RESULTS

**The `TE441T` with-and-without sensitivity pass over V1's DepMap CIC-branch figure inventory —
including the three per-LINE resistance ROUTES that a median-only pass structurally cannot reach.**
V1 lane · night 23 · 2027-01-02 · `claude-opus-5` · real data, **nothing fetched**.

> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, and nothing
> here is about any individual** (`SCOPE.md`). This is a **provenance and methodology** result, not a
> biological one. It **retracts nothing** (ADR-0025 §1) and it **does not drop the line**.

---

## 0. One-line summary

**V1's 37 published CIC-branch gene medians are insensitive to the contested line — but V1's headline
claim does not rest on medians, and the per-LINE route arm FIRED: one of the three published resistance
routes, `R_rb1_loss`, is carried ENTIRELY by `TE441T`, while dropping either other line loses nothing.**
A median-only sensitivity pass — the design Sim 58 ran for V3 — would have certified V1's inventory clean
and never seen it.

**What this deliberately excludes:** any claim about what `TE441T` is; any drug-response number; anything
about the index phenotype's alkylator response (the phenotype lens is applied in the lane summary, where
the leads are, not here); any CRISPR, mutation, copy-number or fusion statistic.

**Confidence: high (0.97) in the arithmetic; the interpretation is bounded by n = 3 lines / 2 patients.**

---

## 1. The question, and why it is not a repeat of Sim 58

`TE441T` / `ACH-000772` / `SIDM01173` / `CVCL_1754` is labelled `CIC-DUX4 Sarcoma` by DepMap 24Q4 and
**Rhabdomyosarcoma by BOTH Cellosaurus (NCIt C3359) and Cell Model Passports** under the same RRID. The
conflict is **UNRESOLVED**; label-error confidence **0.35**, unchanged by this run. `TE441T` is the
branch's **entire second patient**.

Night 22's Sim 58 ran this pass over **the V3 half** of the inventory and **explicitly left V1's half for
the V1 lane**. Night 21 had named the fix and deliberately not run it, because the affected figures were
V1's and V3's and neither lane was running. **The item was open on OWNERSHIP, not on difficulty** — the
two DepMap files were already on disk with both sha256 verified from the bytes.

**It is not a copy of Sim 58, because V1's figure inventory differs in KIND and not only in membership:**

| | V3's CIC-branch figures | V1's headline claim |
|---|---|---|
| What it is | **branch medians** | `L-V1-CDK-BRANCH-RESISTANCE`, via Sim 41's `K-41-B1` / `K-41-B2` / `K-41-B3` |
| How it is computed | median over the 3 lines | **three per-LINE resistance routes, evaluated on INDIVIDUAL cell lines and never on a median** |
| What a median leave-one-out tells you about it | everything | ⚠ **nothing** |

A route fired by exactly one line **lives or dies with that line**. That is why Arm R below is new work,
and it is the arm where a contested line can actually matter.

**Sim 58's headline was reused as a PRIOR, not re-derived:** `TE441T` moved V3's figures **LESS** than
either other line (median |LOO| 0.1196 vs 0.2196) **because it is the extreme value in 85.7% of genes and
a 3-median ignores extremes.** That is estimator arithmetic, not biology. It transfers to Arm M. **It does
not transfer to Arm R, where extremeness is exactly what makes a route fire.**

---

## 2. Pre-registration — declared before any datum was read

Full text sits in `run_sim62.py` above its `=== RUN ===` banner. Summary:

| Item | Declared value | Calibration anchor |
|---|---|---|
| **E1 group estimator** | branch **MEDIAN** over models with an expression row | reproduces Sim 41 and Sim 58 exactly; **not re-invented** |
| **E2 contrast** | **difference of medians** on native log2(TPM+1), Δ = CIC − Ewing | the matrix is already logged |
| **Pseudocount** | **NONE, by construction** — the matrix is already log2(TPM+1), so Δ is a difference of medians of logged values and **not** `log2((a+c)/(b+c))`. A pseudocount here would be a **category error**. | ADR-0030 requires the pseudocount be named; the honest answer is "none, and here is why" |
| **E3 LOO** | `median(all 3) − median(remaining 2)`, **for each of the three lines in turn** | the confounder clause |
| **E4 attributable excess** | `A(g) = |loo(TE441T)| − median(|loo(other1)|, |loo(other2)|)` — **one scalar per gene**, so `K-62-M1` sites **one threshold on one quantity** and is **not compound** | ADR-0040 |
| **T1 materiality** | **0.50** log2(TPM+1) (≈1.41-fold) | **reused, not re-invented**: Sim 58's T1, itself from V1's `K-54-C2` panel test (±0.5) and Sim 55's housekeeping clause |
| **T3 reproduction** | **±0.01** log2(TPM+1) | the precision at which Sim 41 printed its figures |
| **Expressed bar** | **1.0** log2(TPM+1) — Sim 41's own, used in route E, which is an **expression** question, **so the expressed bar is the bar that answers it** and the detection floor would be the wrong bar | ADR-0040 |
| **Detection floor** | **0.1** log2(TPM+1) — **Sim 41's own, NOT Sim 58's 0.0.** This run reproduces Sim 41's figures, so it must use Sim 41's floor; using Sim 58's would compute a *different quantity* and then mis-report it as a failed reproduction. **Declared in advance rather than discovered later.** | ADR-0030 |
| **Floor handling** | flagged `AT-FLOOR`, delta still computed and reported, verdict reported **floor-limited**; **nothing imputed, substituted or dropped** | — |
| **p-values** | **none computed anywhere**; n = 3 does not support one, and Sim 41 computed none either | — |

**Prior declared before the run:** `K-62-M1` does **not** fire on any gene — **0.80**. Higher than Sim
58's 0.55 *because Sim 58 had already established the mechanism.* ⚠ **Stated first so the result reads as
the replication it is and not as a blind test** — the discipline the night-19 V2 lane introduced.

---

## 3. ✅ `K-62-G0` — the adequacy gate, EVALUATED FIRST, PASSES

Evaluated before any statistic it qualifies (ADR-0034, `protocol-v5.md` §6.1).

| Clause | Magnitude | Result |
|---|---|---|
| (i) both sha256 match the recorded values | exact | **PASS** (2 / 2) |
| (ii) exactly 3 CIC-labelled models, all with an expression row | 3 / 3 | **PASS** |
| (iii) Ewing expression cohort is 24 lines / 23 patients | exact | **PASS** (24 / 23) |
| (iv) ≥ **0.90** of V1's recomputable published figures reproduce within **±0.01** log2(TPM+1) | 0.90 | **PASS — 222 / 222 = 1.0000** |

**Confounder the gate had to survive, named in advance:** a figure that differs because this run computed
a **different quantity** (a different floor, estimator or pseudocount) is **not** a failed reproduction
(ADR-0030, explicit). No figure needed that defence — all 222 reproduced.

### ⭐ The reproduction is a finding in its own right, and it was not the point of the run

**All 222 of V1's published CIC-branch and Ewing-comparator figures reproduce EXACTLY**, to the full
printed precision, from the bytes on disk — every branch median, every Δ, and **every per-line value** of
Sim 41's five arms. **37 of 37 requested genes resolved in the matrix; none was absent.**

This is the **first full reproduction of V1's CIC-branch figure inventory**, and it is the V1 counterpart
of Sim 58's 82 / 82. It says two things: the figures were computed the way their artifacts say they were,
and the checksummed bytes are the bytes those figures came from.

⚠⚠ **Reproducing your own arithmetic is HYGIENE, NOT EVIDENCE.** Sim 58 proposed its 82/82 reproduction as
crediting **no night**, and **the same standard is applied here: no night is proposed for this.** It is a
reproduction of *arithmetic*, not a validation of *interpretation*, and it says nothing whatever about
whether DepMap's label is right.

---

## 4. `K-62-M1` — the MEDIAN arm. **DOES NOT FIRE**, and the reason matters more than the result

**Criterion as pre-registered:** fires on gene `g` if `A(g) > 0.50` log2(TPM+1). **Prior 0.80 that it does
not fire.**

**Confounder it had to survive, declared in advance:** a median over 3 values and a median over 2 values
are **different estimators** — with n = 3 the median is the middle value, with n = 2 it is the mean of
both — so **some movement is arithmetically guaranteed and is not evidence about the disease label.** That
is why the criterion is sited on `A` (the leave-one-out triple) and **not** on `|loo(TE441T)|`.

| Reading | Count |
|---|---|
| Genes whose CIC median moves past 0.50 **at all** (the **existence** reading, which **OVERSTATES**) | **2 of 37** — `AURKA` (+0.5072), `MYC` (−0.5484) |
| Genes where the move is **ATTRIBUTABLE** to the contested line (the **pre-registered** reading) | **0 of 37** |

**Largest attributable excess anywhere in the inventory: `A` = 0.2742, at `MYC`** — barely half the bar.
An existence bar would have reported 2 movers where the pre-registered bar reports none.

### 4.1 The mechanism replicates Sim 58's on an independent gene set

| Quantity | Sim 58 (V3, 91 genes) | **Sim 62 (V1, 37 genes)** |
|---|---|---|
| `TE441T` is the extreme of the three | 85.7% | **89.2%** (33 / 37) |
| median \|LOO\|, `TE441T` | 0.1196 | **0.1363** |
| median \|LOO\|, the other lines | 0.2196 | **0.2900** (`NCCCDS1X1C1`) / **0.2473** (`NCCCDS1X3C1`) |

**The contested line moves the medians LESS than either other line, again, and for the same reason: it is
almost always the extreme, and a 3-median ignores extremes.** Two lanes, two gene sets, one mechanism.

The four genes where `TE441T` is **not** the extreme are `ACTB`, `CDK7`, `DUX4` and `SLFN11`.

### 4.2 ⚠⚠ What the non-firing pre-commits this lane to — stated before the run, honoured after it

> **"V1's median figures are NOT CLOSED against the label conflict — they are INSENSITIVE TO IT BY
> CONSTRUCTION OF THE ESTIMATOR."**
>
> **NOT** "the label conflict is established harmless." **NOT** "V1's figures are robust."

This is the ADR-0040 discipline doing actual work: a criterion that does not fire reads *"not closed"* and
never *"established."* §5 shows why that wording was not pedantry.

### 4.3 Two figures that get *stronger* without the contested line — worth recording

- **`CCNE1`.** The standing claim is *"`CCNE1` sits above the Ewing maximum in all three lines, and 0 of
  24 Ewing lines reach even the lowest CIC value."* **The lowest CIC value is `NCCCDS1X1C1` = 4.9160, not
  `TE441T` (5.8649, the highest).** Ewing max = 4.5466. **So the complete-separation claim is
  `TE441T`-INDEPENDENT: drop the contested line and the minimum CIC value RISES to 4.9160, still clear of
  the Ewing maximum.** This is the single most robust figure in V1's inventory against the label conflict.
- **`CCND2`.** All three lines sit above the Ewing maximum (4.8565) — but `TE441T` at **5.0605** clears it
  by only **0.204**, while the other two sit at 7.3003 and 7.3907. **The contested line is the one that
  nearly breaks the claim; removing it WIDENS the separation to 2.44 log2.**

---

## 5. ⭐⭐ `K-62-R1` — the ROUTE arm. **IT FIRES**, on route `R_rb1_loss`

**Criterion as pre-registered:** fires if dropping `TE441T` loses ≥ 1 of the 3 published routes **and**
loses strictly more than dropping either other line. **One quantity** — `n_routes_lost` under
leave-one-out, out of 3 — **compared across the three lines.**

**Confounder it had to survive, named in advance:** with only 2 lines remaining, **any route fired by
exactly one line is lost whenever that line is the one removed.** A route loss under leave-one-out is
therefore **expected for any singleton-fired route** and is not specific to `TE441T`. The criterion is
consequently evaluated over the **LOO triple**, each line removed in turn — exactly as Arm M is.

### 5.1 The three routes, per line, all three present (reproduces `K-41-B1/B2/B3` exactly)

Route rules **quoted from `run_sim41.py`, not restated from memory**. `ewing_max(CCNE1)` = **4.5466**,
`ewing_min(RB1)` = **2.1408**.

| Line | `E_cyclinE_bypass` | `R_rb1_loss` | `6_cdk6_absent` | `n_routes` |
|---|---|---|---|---|
| `TE441T` | **True** | **True** | False | 2 |
| `NCCCDS1X1C1` | **True** | False | **True** | 2 |
| `NCCCDS1X3C1` | **True** | False | **True** | 2 |
| **Ewing lines firing, of 24** | **1** | **1** | **5** | — |

### 5.2 The leave-one-out triple — and this is the result

| Line dropped | Routes still fired by ≥1 remaining CIC line | Routes **LOST** | `n_lost` |
|---|---|---|---|
| **`TE441T`** | `E_cyclinE_bypass`, `6_cdk6_absent` | **`R_rb1_loss`** | **1** |
| `NCCCDS1X1C1` | all three | none | **0** |
| `NCCCDS1X3C1` | all three | none | **0** |

**`K-62-R1` FIRES: 1 > max(0, 0).** Route `R_rb1_loss` is fired by **exactly one line of three, and it is
the contested one.** The loss is not an artefact of removing *a* line — removing either other line loses
nothing.

### 5.3 ⚠⚠ The methodological finding, which is the most portable thing in this run

The `RB1` **median** moves by **−0.0552** when `TE441T` is dropped — `A` = **−0.5521**, i.e. the contested
line moves the `RB1` median *less* than the others do. **On the median arm, `RB1` is one of the calmest
genes in the inventory.** On the route arm it is the only one that fires.

> **A median-only leave-one-out — the design Sim 58 ran, and the design night 21 named as the fix — would
> have certified V1's `RB1` figure as untroubled while the per-line route it carries was entirely
> contested-line-dependent.** The two arms disagree because they answer different questions, and **only
> the route arm answers the question V1's headline claim actually rests on.**

This is ADR-0040's "use the bar that answers the question asked" reappearing one level up: **not just the
right threshold, but the right ESTIMATOR.** An inventory audit that audits the wrong statistic is a
coverage state dressed as a clean bill of health — the same shape as night 22's `UNTOUCHED`-vs-
`UNEXAMINED` finding in V3, reached here from the statistics side.

### 5.4 What FIRING does and does not do to `L-V1-CDK-BRANCH-RESISTANCE`

**It does not kill the lead.** Sim 41's primary kill `K-41-B1` fires only if **no** CIC-fired route clears
the specificity bar (≤ 11 of 24 Ewing lines). Without `TE441T`, the fired set is
{`E_cyclinE_bypass`, `6_cdk6_absent`} — firing in **1 / 24** and **5 / 24** Ewing lines respectively, so
**both remain branch-informative and `K-41-B1` still does not fire.** The headline claim survives.

**What changes is the inventory and the strength of one leg:**

- The branch's route count drops from **3 to 2** on the contested line's removal.
- ⚠ **The `RB1`-loss route is now a MEASURED single-line dependency, not a noted weakness.** The mandate
  already graded `RB1`-lower as **Weak** — *"one of three lines below the Ewing minimum, 5/24 Ewing lines
  inside the CIC range, and it is the contested line that carries it."* **Sim 62 converts that remark into
  a pre-registered, leave-one-out-scored result.** The wording in `agent-mandates/v1-lead.md` was
  *correct*; it was not *measured*. It is now.
- ⚠ **Route R on this branch is a RELATIVE call only.** The ADR-0040 split (§5.5) shows `TE441T` fires R
  via the below-minimum leg (`RB1` = 1.9855 < 2.1408) and **not** via the floor leg (1.9855 ≫ 0.1). So the
  only route `TE441T` uniquely contributes is a margin of **0.1553 log2(TPM+1)** below an Ewing minimum
  that 5 of 24 Ewing lines sit inside the CIC range of anyway.

### 5.5 ⚠ An ADR-0040 defect in Sim 41's own design — RECORDED, NOT FIXED AWAY

**`R_rb1_loss` as Sim 41 defined it is a COMPOUND CRITERION** — an `OR` of two different quantities, an
absolute floor (`RB1 ≤ 0.1`) and a relative below-minimum (`RB1 < ewing_min`). ADR-0040, minted night 22,
forbids that and requires the legs be split.

**Sim 41 predates ADR-0040 and is NOT retrofitted** (ADR-0030; existing artifacts are not retrofitted;
ADR-0025 §1: a defect found in earlier work is **recorded, not quietly fixed**). This run therefore
evaluated route R **both ways** and reports both:

| Line | R as published (the `OR`) | `_R_split_floor` (`RB1` ≤ 0.1) | `_R_split_belowmin` (`RB1` < 2.1408) |
|---|---|---|---|
| `TE441T` | True | **False** | **True** |
| `NCCCDS1X1C1` | False | False | False |
| `NCCCDS1X3C1` | False | False | False |

**No criterion in this run is sited on the split legs.** The split is an **observation on Sim 41's
design**, explicitly **not** a re-cut of Sim 41's bar and **not** a new verdict. The floor leg of route R
is **dead weight on this branch** — no CIC line fires it — which is worth knowing before anyone re-uses
the rule.

---

## 6. `K-62-R2` — the `K-41-B3` reversal. **DOES NOT FIRE**, and it is **FLOOR-LIMITED**

**Criterion:** fires if, with `TE441T` removed, fewer than **2 of the 2** remaining CIC lines fire ≥ 2
routes each (the published finding was 3 of 3 firing ≥ 2).

**Result: 2 of 2 remaining lines still fire ≥ 2 routes. Does not fire.**

⚠ **But the confounder named in advance bites, and the verdict is reported with it attached:** both
remaining lines reach ≥ 2 only via {`E_cyclinE_bypass`, `6_cdk6_absent`}, and **`6_cdk6_absent` is DEFINED
ON the 0.1 detection floor** — a line fires it by **measurement absence**, not by a measured difference.
`CDK6` values are `NCCCDS1X1C1` 0.0841 and `NCCCDS1X3C1` 0.0144, both at or below the floor.

> **So without the contested line, the "every CIC line has ≥ 2 routes to CDK4/6i insensitivity" reversal
> survives ONLY on a floor-defined route.** Per the pre-commitment, that reads **"not closed"**, never
> **"established."** And `CDK6`-at-the-floor is already dead as a branch claim — the **Ewing** median is
> 0.2985, itself below the expressed bar, with **5 / 24** Ewing lines at or below the floor, so it
> describes **round-cell sarcoma generally** (Sim 41; `agent-mandates/v1-lead.md`).

---

## 7. `K-62-S1` — the `SLFN11` provenance clause. **No kill threshold; a REPORTING REQUIREMENT**

Sim 58 handed this lane a provenance note bearing on V1's most-cited mover. **Confirmed from the bytes,
independently:**

| Quantity | Value (log2(TPM+1)) |
|---|---|
| CIC branch median, **all 3 lines** (the **published** figure) | **0.2750** |
| `TE441T`'s **own value** | **0.2750** — *the published median IS this line's own value* |
| CIC branch median, **without `TE441T`** | **0.4658** |
| `NCCCDS1X1C1` / `NCCCDS1X3C1` | 0.0286 / 0.9030 |
| Ewing median (24 lines / 23 patients) | 6.5116 |

`SLFN11`-maintenance is **Sim 10's single biggest mover (+1.145)**. **This retracts nothing** — both
values are far below the Ewing median either way, and the direction is unchanged.

> ⚠⚠ **The standing requirement it creates: any `SLFN11` claim on this branch must state WHICH VALUE IT
> USES AND WHY.** `SLFN11` is also one of only four genes in the inventory where `TE441T` is **not** the
> extreme of the three — it is the **middle** value, which is precisely why it *is* the median.

⚠ `SLFN11` is **not a Sim 41 figure**; it enters here as the Sim 58 cross-reference and is flagged as such
in `sim62_verdict.json`.

---

## 8. Grounding — exit **0**, 57 rows, recorded **WEAK**, and a reproducible defect MITIGATED

`python scripts/openmed_ner.py --team v1-lead --text-file entities.txt --format tsv` → **exit 0**, 57
rows, `grounding.err` empty.

⚠ **Recorded as WEAK, not clean.** The known reproducible nested-span defect **reproduced exactly**, on the
same two identifiers night 22 saw: **`X1C1` typed `Gene_or_gene_product` at 0.518** inside
`NCCCDS1X1C1`, and **`3C1` at 0.422** inside `NCCCDS1X3C1`. Both are fragments of a cell-line name
mis-typed as genes. **2 nested spans of 57 rows.**

### ⭐ A cheap mitigation, tested this run and it works

Re-running the identical entity list with **a period appended to each line** — creating explicit sentence
boundaries instead of a bare newline-separated list — gives **exit 0, 56 rows, and ZERO nested spans.**
Both inputs and both outputs are kept (`entities_sentence_delimited.txt`,
`grounding_sentence_delimited.tsv`) so the comparison is checkable.

| Input form | Exit | Rows | Nested / merged spans |
|---|---|---|---|
| newline-separated (the project's current convention) | 0 | 57 | **2** (`X1C1` 0.518, `3C1` 0.422) |
| **one entity per sentence (`<entity>.`)** | 0 | 56 | **0** |

**This is proposed, not adopted** — it is a convention change and belongs to the owner, not to a lane.
⚠ And it changes nothing about what grounding *is*: **grounding is neither fact-checking nor tiering**, and
a confidence score from it is not an evidence tier.

---

## 9. Honest limitations

1. **n = 3 lines / 2 patients.** Every branch figure here rests on that, and **n = 3 is a DIRECTION, not a
   precise probability** (ADR-0029). The route arm rests on **one line per route** for routes R and, in
   part, 6.
2. **This run is evidence about arithmetic, not about the cell line.** It cannot resolve the label
   conflict and does not try. Label-error confidence stays **0.35**.
3. **Expression only.** No CRISPR (`n = 0` on this branch), no protein, no function. A transcript-level
   route is not a demonstrated resistance mechanism — `L-V1-CYCLINE1-PROTEIN-FUSION-NEGATIVE` already
   records that gap for `CCNE1`.
4. **Every Ewing number is an Ewing-proxy P1 number**, and the comparator is **cell lines**, not tissue.
   Sim 47's tissue arm uses a different platform and a different comparator (7 EWSR1-NFATc2 primary
   tumours on an array) and **is not touched by this run** — `TE441T` is not in it.
5. **The specificity bar (≤ 11 of 24 Ewing lines) is Sim 41's, re-used unchanged.** It was not re-derived
   and not re-cut. Whether 11/24 is the right bar is a separate question this run does not open.
6. **`AURKA` and `MYC` move past 0.50 on the existence reading.** They do not clear the pre-registered
   bar, but they are named here rather than buried, because a reader quoting the existence reading would
   cite exactly those two.
7. **Route `E_cyclinE_bypass` is fired by all three lines and by 1 of 24 Ewing lines** — it is the route
   that carries the branch claim without the contested line, and this run says nothing about whether it
   carries it *well*.

---

## 10. Verdict summary

| Criterion | Magnitude | Confounder it had to survive | Outcome |
|---|---|---|---|
| **`K-62-G0`** (gate, **first**) | ≥ 0.90 of figures within ±0.01 | a different *quantity* is not a failed reproduction | ✅ **PASS — 222/222 = 1.0000** |
| **`K-62-M1`** (medians) | `A` > 0.50 log2(TPM+1) | n=3 vs n=2 medians are **different estimators** | **DOES NOT FIRE — 0 of 37.** Reads ***not closed***, via estimator insensitivity — **never "robust"** |
| **`K-62-R1`** (routes) | ≥ 1 route lost of 3, strictly more than either other line | a singleton-fired route is lost whenever its line is removed → scored over the **LOO triple** | ⭐⭐ **FIRES — `R_rb1_loss`, 1 vs 0 vs 0** |
| **`K-62-R2`** (`K-41-B3` reversal) | < 2 of 2 remaining lines fire ≥ 2 routes | route 6 is **defined on the floor** | **DOES NOT FIRE**, and **FLOOR-LIMITED** → ***not closed*** |
| **`K-62-S1`** (`SLFN11`) | none — a reporting requirement | — | Published median **0.2750** = `TE441T`'s own value; **0.4658** without it. **Retracts nothing** |

**Confidence 0.97** that the arithmetic is right (222/222 reproduction, both checksums verified from the
bytes). **Confidence 0.90** that `R_rb1_loss` is a genuine single-line dependency rather than an artefact
of the estimator — bounded below 0.97 because one line is one line, whatever the method around it.
**Confidence 0.00** in any statement about what `TE441T` is.
