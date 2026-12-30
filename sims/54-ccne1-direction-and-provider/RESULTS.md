# Sim 54 — `CCNE1` is fusion-DEPENDENT but **not fusion-SUFFICIENT**: the gain-of-function arm separates it from the fusion's direct ETS output

**V1 (Rate Limiting) lane · night 20 · 2026-12-30 · `sims/54-ccne1-direction-and-provider/`**
**`run_sim54.py`, final invocation exit 0. Dispatched as "Sim 50" and renumbered to 54 BEFORE any
computation ran** (`sims/00-INDEX.md` reserves 49/50 for night 19); every criterion was written as
`K-54-*` and never existed under another label.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation, and NOT about any individual** (`SCOPE.md`, normative). The unit of
> analysis is a disease phenotype. **A knockdown, a degrader, an ectopic-expression construct or a kinase
> inhibitor applied to a cell line is an EXPERIMENT, not a therapy**, and nothing below says otherwise.
> Transcript abundance is not protein, not kinase activity, not repair capacity and not drug response;
> ChIP occupancy is not function. No number here may be read as any of those.
>
> **Driver status: UNRESOLVED, a coin flip** — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**,
> overlapping 90% CIs (Sim 13). **D1 is NOT leading; "not CIC-DUX4" is NOT established** (~26% holds).
> Every CIC-branch result below is **driver-contingent**: it describes what is true *if* the driver is
> CIC-class — ~0.36–0.42 of the posterior — and is **silent** on D4/D5.
>
> **V1 cannot fix the driver lesion.** Nothing here repairs, removes or replaces a fusion or a *CIC*
> loss-of-function allele.

---

## 0. The one-paragraph answer

Night 19 pre-registered `CCNE1` for the second-knockdown-provider test with the expected answer
"read-out", and this lane declared a prior of **0.93** before opening anything — while stating plainly
that **the knockdown answer had already been seen in two providers plus a degrader** (`GSE60740`/`IB120`
**−2.6178**; `GSE248116` 4/4, median **−1.4988**; p300 degrader **−2.2752 / −1.6314**), so re-reading it
would credit no night. Three genuinely independent arms were run instead. **Arm A (DATA + DIRECTION,
`GSE295624`): ectopic CIC::DUX4 in 293T raises `CCNE1` by only +0.5723 — short of the +1.0 bar — in a
system where the fusion's canonical targets *ETV4*/*ETV5*/*SPRY4*/*DUSP6*/*ETV1* rise +3.6 to +9.0 and
where the pre-declared ceiling probe `K-54-A2` EXCLUDES the 293T-saturation explanation (`CCNE1` sits at
the 30th percentile of expressed genes in empty vector, with ~70 percentiles of headroom). Not one of the
20 replication-panel genes, and neither `CCND2` (+0.0446) nor *POLE* (+0.9200) nor `CDK2`/`MYC`/`E2F1`,
clears the bar either.** **Arm B (METHOD, `GSE248040` DUX4 MNase-ChIP): the `CCNE1` promoter IS occupied
— 4/4 replicates ≥ 2.0× matched Input — but at 2.35–4.22, the weakest of five target loci, against
*ETV4* 7.2–8.1 and *POLE* 17.7–64.2.** **Arm C (METHOD only, credits NO night): `CCNE1`'s fall on
knockdown does NOT exceed the replication programme — 1 of 4 contrasts beyond −0.5, robust across three
panel definitions, against *POLE*'s 4 of 4 on the identical test.** **Arm D (DATA, `GSE291596`):
tagtociclib 200 nM produced NO replication-programme or *MYC* movement in either CIC line — against a
declared prior of 0.90 — but the GEO record states no exposure duration, so this arm cannot separate "no
arrest" from "too early", and it does NOT refute PMID 42972022.** The synthesis: **no branch-elevated
cell-cycle node has survived as an independent throttle for a third time — but `CCNE1` does not collapse
to a read-out the way *POLE* did, and the honest third state is fusion-DEPENDENT, not fusion-SUFFICIENT,
context-dependent.**

---

## 1. Why this run exists, and what was already known before it

| Where `CCNE1` had ALREADY been read on fusion perturbation | Resource | Assay | Value(s) | Sim |
|---|---|---|---|---|
| `IB120`, shRNA vs empty vector | `GSE60740` / GPL17811 | array | **−2.6178** | 47 §5c |
| `CDS1`/Q, `CDS1`/S, `CDS2`/Q, `CDS2`/S | `GSE248116` | RNA-seq | **−2.6504 · −1.5831 · −1.4145 · −1.2069** | 47 §6, 49 §2.3 |
| `CDS2` + p300 degrader, Exp_A / Exp_B | `GSE248116` (**same resource**) | RNA-seq | **−2.2752 · −1.6314** | 47 §6c |
| 3 DepMap CIC-DUX4 lines vs 24 Ewing | DepMap 24Q4 | RNA-seq | +2.2790, **3/3 above the Ewing maximum** | 41, 47 |
| 14 CIC-DUX4 vs 7 EWSR1-NFATc2 primary tumours | `GSE60740` | array | **+4.8152, Cliff's δ = 1.0** | 47 §4b |

**So the "further pair −2.28 / −1.63" is the degrader arm of `GSE248116`, a different PERTURBATION inside
the SAME resource — not a third provider.** The two distinct knockdown providers are `GSE60740` and
`GSE248116`. **This run claims no night for any of the above.**

**Declared prior, written before any matrix was opened:** P(`CCNE1` elevation is a driver-contingent
read-out rather than an independent throttle) = **0.93**; arm A 0.60, arm B 0.70, arm C 0.45, arm D 0.90.
A prior of 0.93 means a confirmation is worth very little and **only a refutation would be interesting**.

**Primary-source correction made during this run and verified live.** The CIC::DUX4 → `CCNE1` → G1/S →
**WEE1** chain does **not** originate in PMID 40760094 (which restates it as background; its own result is
*POLE*). The primary sources are **PMID 31329165** (*J Clin Invest* 2019 — `CCNE1` as a **direct,
neomorphic** CIC-DUX4 target, and the **CCNE–CDK2** dependence) and **PMID 35315355** (*JCI Insight* 2022
— the WEE1 dependency). ⚠ **PMID 35315355 frames CIC-DUX4 as a "chemotherapy-insensitive subset", i.e.
the phenotype `CASE-BASELINE.md` §5a says to down-weight sharply** — the index phenotype has responded
deeply to DNA-damaging chemotherapy twice.

---

## 2. Every free choice, declared in the script BEFORE the computation (ADR-0030)

| # | Choice | Value | Calibration anchor |
|---|---|---|---|
| 1 | **PRIMARY contrast statistic** (arms A, C, D) | counts → CPM → **`log2((med_CPM_treat + 1)/(med_CPM_ctrl + 1))`**. The **pseudocount is +1 on the CPM scale and is part of the statistic** | **identical to Sim 47 arm E / Sim 49 arm C**, so the numbers are commensurable with them |
| 2 | **SECONDARY statistic** (arm A) | difference of group medians on the **provider's** log2-CPM file — edgeR `cpm(log=TRUE)`, **average prior count of 2** per the GEO record. **A DIFFERENT QUANTITY, not a reproduction** | ADR-0030 |
| 3 | "Moves" bar | \|Δ\| > **1.0** log2 | Sims 34/44/47 |
| 4 | "Falls"/"rises" bar, gates | beyond ±**0.5** log2 | Sims 34/44/47/49 |
| 5 | RNA-seq adequacy floor | control **CPM ≥ 10** | Sim 47 §6b-bis |
| 6 | Arm B estimator | **mean bigWig coverage over TSS ± 2,000 bp**, then **ratio DUX4 / matched Input** | the resource's own build is hg19 |
| 7 | Arm B pseudocount | Input mean 0 ⇒ **+0.01 to BOTH numerator and denominator**, part of the statistic | declared pre-run (**never triggered** — no window had a zero Input) |
| 8 | Arm B occupancy bars | ≥ **2.0** occupied · < **1.5** not · between = **AMBIGUOUS** | the ambiguous band exists so the criterion cannot be forced to a verdict |
| 9 | **Replication panel** | ⚠ **declared as "the SAME 20 genes Sim 49 used" — THAT DECLARATION WAS FALSE; see D-54-2.** Corrected to Sim 49's `REPL_PANEL` verbatim | — |
| 10 | Multiple testing | **none; NO p-value computed in any criterion** | 3v3 and 1v1 cannot support one |
| 11 | Housekeeping | `ACTB`, `GAPDH`, `RPL13A`, `PPIA`, `TUBB` | Sims 47/49 |
| 12 | ADR-0027 | bigWigs = remote range reads ⇒ **served-object fingerprint, NO sha256** | ADR-0027 |

**An array floor and an RNA-seq floor are different quantities and are never interchanged in this run.**

---

## 3. Criteria — outcomes on their letter

| ID | Pre-registered statement | Outcome | The numbers |
|---|---|---|---|
| `K-54-A0` | adequacy, FIRST: presence + ETV4/ETV5/DUSP6 median rise > +1.0 under **BOTH** fusions + housekeeping ≤1/5 | **PASS** | *ETV4* +8.21/+8.42, *ETV5* +7.94/+8.35, *DUSP6* +6.09/+7.17 (DUX4/NUTM1); gate medians **+7.9441 / +8.3465**; housekeeping **0 of 5** movers, max \|Δ\| 0.28 |
| **`K-54-A1`** | `CCNE1` Δ > +1.0 ⇒ READOUT · \|Δ\| ≤ 1.0 ⇒ INDETERMINATE · < −1.0 ⇒ CONTRADICTS | **`INDETERMINATE_ceiling_not_excluded`** | **+0.5723** secondary / **+0.5461** primary (CIC::DUX4); +0.5375 / +0.4722 (CIC::NUTM1). ⚠ the label's own words are contradicted by `K-54-A2`; **the bar is NOT retrospectively moved** |
| **`K-54-A2`** | ceiling probe, declared pre-run: `CCNE1` EV percentile among genes at CPM ≥ 10 | **`BELOW_TOP_DECILE_ceiling_EXCLUDED`** | **29.55 CPM = 30.10th percentile** of 10,055 expressed genes. ~70 percentiles of headroom, unused |
| `K-54-B0` | adequacy, FIRST: loci resolvable + DUX4/Input ≥ 2.0 at *ETV4* **and** *ETV5* in **both** lines + desert < 1.5 | **PASS** | *ETV4* 7.23–8.09, *ETV5* 6.74–10.75; desert **0.37–1.01**; 0 chrom failures, 0 fetch failures |
| **`K-54-B1`** | `CCNE1` promoter DUX4/Input ≥ 2.0 in ≥3 of 4 ⇒ OCCUPIED | **`OCCUPIED`** | **4.215 · 2.714 · 3.291 · 2.352 — 4 of 4**, but the **weakest of five** targets |
| `K-54-C0` | **GATE — CREDITS NO NIGHT.** Reproduce Sim 49's `GSE248116` `CCNE1` and panel medians to 0.01 | **PASS, 8 of 8 to 0.0000** (after D-54-2) | — |
| **`K-54-C1`** | `CCNE1` minus panel median beyond −0.5 in ≥3 of 4 ⇒ FALLS BEYOND THE PANEL | **`NOT_SEPARABLE_FROM_THE_PROLIFERATION_PROGRAMME`** | margins **−1.1316 · −0.3726 · −0.3628 · +0.0445 → 1 of 4.** Sim 49's *POLE*: −2.2810/−0.5678/−0.7099/−0.6686 → **4 of 4** |
| `K-54-D0` | adequacy, FIRST: 3v3 per line + housekeeping ≤1/5 + ≥7,000 genes at CPM ≥ 10 | **PASS** | 3/3/3/3; **0 of 5** movers; **9,258** and **8,739** genes |
| **`K-54-D1`** | panel median < −0.5 under tagtociclib in **BOTH** lines ⇒ ARREST SIGNATURE PRESENT (a **hazard** call, not a win) | **`ARREST_SIGNATURE_NOT_ESTABLISHED_on_this_bar`** | panel median **+0.0392** (CIC01) / **+0.2079** (CIC02) — the **wrong direction**. *MYC* −0.0915/−0.1930 |
| `K-54-D2` | **exploratory, NO bar set in advance** | reported | `CCNE1` **+0.3582 / +0.7174** under CDK2 inhibition; `CDKN1A` +0.0137/+0.3266; `WEE1` ≈0. **Promoted on nothing** |

---

## 4. Arm detail

### 4.1 Arm A — `GSE295624`, ectopic CIC::DUX4 / CIC::NUTM1 in 293T

Group assignment from GEO `!Sample_description` *"Library name:"* — **A = empty vector, B = HA-CIC(ex20)::NUTM1(ex6), D = HA-CIC::DUX4** — **established from the record, not inferred.** Transient
transfection, RNA at 48 h, replicates transfected on separate days. **`n_patients` = 1 by construction.**

| gene | EV log2CPM | **CIC::DUX4** | **CIC::NUTM1** | primary (DUX4) | EV CPM |
|---|---|---|---|---|---|
| *SPRY4* | −3.4938 | **+8.9696** | +10.0383 | +5.5260 | 0.00 |
| *ETV4* | −0.6995 | **+8.2086** | +8.4244 | +6.9010 | 0.53 |
| *ETV5* | −0.0925 | **+7.9441** | +8.3465 | +6.9635 | 0.86 |
| *DUSP6* | −1.2106 | **+6.0929** | +7.1695 | +4.4993 | 0.35 |
| *ETV1* | +1.3660 | **+3.6190** | +4.6917 | +3.2108 | 2.53 |
| *CCND1* | +6.4019 | **+1.4375** | +2.2666 | +1.4301 | 84.50 |
| ***POLE*** | +7.8745 | **+0.9200** | +1.0269 | +0.9382 | 234.66 |
| ***CCNE1*** | +4.8743 | **+0.5723** | +0.5375 | +0.5461 | **29.55** |
| *WEE1* | +6.0602 | +0.0681 | +0.4738 | +0.0704 | 66.90 |
| *E2F1* | +6.5866 | +0.0497 | −0.0014 | +0.0568 | 96.41 |
| ***CCND2*** | +5.3637 | **+0.0446** | −0.0842 | +0.0450 | 41.52 |
| *CDK2* | +6.8814 | −0.0567 | −0.1031 | −0.0540 | 117.85 |
| *MYC* | +7.6190 | −0.1181 | +0.0088 | −0.1112 | 198.57 |
| *CDK4* · *CDK6* · *RB1* · *CDKN2A* · *CDKN1A* · *MKI67* · *CHEK1* | — | all \|Δ\| < 0.21 | all \|Δ\| < 0.19 | — | — |
| **20-gene replication panel** | — | **0 of 20 move; max \|Δ\| 0.11** | **0 of 20; max \|Δ\| 0.27** | — | — |

**The shape of this table is the finding.** The fusion's canonical ETS/ETV de-repression module moves
**+3.6 to +9.0**; **the entire cell-cycle and replication programme does not move at all**, `CCND1` alone
excepted. `CCNE1` gets **+0.57**.

⚠ **Declared before the run and binding: a FLAT `CCNE1` in 293T is NOT evidence of driver-independence.**
293T carries SV40 large T and adenoviral E1A; RB and p53 function are compromised and E2F is already
de-repressed. **The only outcome that would have reopened the independence hypothesis was a FALL, and
`CCNE1` did not fall.** **`K-54-A2` nevertheless closes the ceiling escape hatch empirically**, which is
why it was declared in advance.

⚠ **Disclosed: AFTER `K-54-A0` was written and BEFORE the run, PMIDs 41575738 / 40463157 were read live**
and report **CIC::NUTM1 driving a transcriptional programme DISTINCT from CIC::DUX4's** — which makes the
gate's "BOTH fusions" clause **stricter** than it looked when written. **The criterion was NOT changed.**
It passed anyway.

⚠ **Independent concordance, NOT a second night.** The V3 lane opened the same series the same night and
obtained **+0.54 / +0.57**, having **inferred** the column mapping from the positive controls where this
lane **read it from the record**. Same data, same night ⇒ corroboration of the computation only.

### 4.2 Arm B — `GSE248040`, DUX4 MNase-ChIP occupancy (hg19, CPM-normalised bigWigs)

**DUX4 / matched-Input mean coverage, TSS ± 2 kb:**

| locus | CDS1 r1 | CDS1 r2 | CDS2 r1 | CDS2 r2 |
|---|---|---|---|---|
| ***POLE*** | **20.620** | **17.727** | **64.183** | **30.837** |
| *ETV5* | 10.749 | 9.362 | 6.742 | 7.990 |
| *DUSP6* | 9.088 | 8.646 | 9.761 | 5.499 |
| *ETV4* | 7.251 | 7.339 | 8.090 | 7.232 |
| *CCND2* | 4.921 | 4.574 | 3.484 | 5.433 |
| ***CCNE1*** | **4.215** | **2.714** | **3.291** | **2.352** |
| gene desert (negative control) | 0.850 | 1.010 | 0.374 | 0.716 |

**`CCNE1` is bound — consistent with PMID 31329165's "direct, neomorphic" claim — and is the weakest of
the five target loci**, 2–4× under the ETS targets and ~10× under *POLE*.

⚠ **Three bounds declared with the arm.** (a) The bigWigs are **CPM-normalised by `bamCoverage`, not
spike-in normalised** — only the ratio to the **matched Input** is defensible; absolute heights are not
comparable across tracks. (b) **One window per gene**, not the whole locus: a negative would not have
excluded occupancy elsewhere and this positive does not locate a functional element. (c) The antibody is
against **DUX4** — the fusion's C-terminal moiety, and the only DUX4 in these lines — **not** against CIC.

**⚠ A V2 / DDR datum, flagged not claimed: *POLE* is the single most heavily DUX4-occupied locus of the
six, by ~5×.** That is an **independent corroboration of PMID 40760094's "direct regulation of *POLE*" by
a different assay class** — occupancy, where Sim 49 had abundance and knockdown. **It does not alter Sim
49's finding that "*POLE*-high ⇒ resistant to DNA-damaging agents" is `UNSUPPORTED` in both directions.**

### 4.3 Arm C — `GSE248116`, the margin over the replication programme (**METHOD ONLY, NO NIGHT**)

| contrast | `CCNE1` | replication-panel median | **margin** | beyond −0.5? |
|---|---|---|---|---|
| CDS1/Q | −2.6504 | −1.5188 | **−1.1316** | **YES** |
| CDS1/S | −1.5831 | −1.2105 | −0.3726 | no |
| CDS2/Q | −1.4145 | −1.0517 | −0.3628 | no |
| CDS2/S | −1.2069 | −1.2513 | **+0.0445** | no |

**Robustness across three panel definitions — 1, 2 and 1 of 4 beyond the bar. None reaches 3 of 4, so
the verdict does not depend on the panel choice.** In three of four contrasts `CCNE1` falls **no further
than the average replication gene**; in one it falls slightly **less**.

### 4.4 Arm D — `GSE291596`, tagtociclib 200 nM in `CIC01` / `CIC02`

**`K-54-D1` did not fire, against a declared prior of 0.90.** Panel median **+0.0392 / +0.2079**; *MYC*
−0.0915 / −0.1930; *MKI67* −0.1543 / +0.1150; *ETV4* −0.2339 / −0.1697.

⚠⚠ **This does NOT refute PMID 42972022, and four reasons make the RESOURCE rather than the paper the
limit — three of them things the GEO record does not state:**

1. **Treatment duration is NOT ESTABLISHED** — no `!Sample_treatment_protocol`, no
   `!Sample_growth_protocol`, no exposure time at sample level. A CDK2 inhibitor acts on **RB
   phosphorylation**, post-translationally; an arrest can be underway before transcription reflects it.
   **This arm cannot separate "no arrest" from "too early", and does not try.**
2. **Transcript is not cell cycle.** The paper's arrest claim rests on functional assays.
3. **Wrong panel for the MYC claim.** These 20 genes are Sim 49's **replication** panel, chosen for
   comparability with arm C. *"MYC oncogenic programs"* is a **MYC-target-signature** claim this panel
   does not test. A limitation, not a negative.
4. **A different quantity.** The authors filtered to the **top 10,000 expressing genes** and used
   **PyDESeq2** (stated in the GEO record); this arm is a panel median on CPM with a +1 pseudocount.

⚠ **Which of `CIC01` / `CIC02` carries CIC::DUX4 vs CIC::NUTM1 is NOT ESTABLISHED** from the record.
`CCNE1`'s DMSO level differs **~8.7×** between them (**281.80** vs **32.35** CPM) and **this run cannot
say which fusion sits on which side of that difference.**

---

## 5. ⚠ Two defects in THIS run, recorded and not quietly fixed (ADR-0025 §1)

| # | Defect | How it surfaced | Disposition |
|---|---|---|---|
| **D-54-1** | Arm C crashed: `int()` on `'244.56'`. **`GSE248116_All_samples_data_counts.tsv.gz` is named "counts" but is NOT integer — 81,453 of 578,200 values are non-integer** | unhandled `ValueError`, invocation 1 | Parse widened to `float`; **the file's nature recorded because the filename misleads**. `K-54-C0` then adjudicated same-quantity and passed to 0.0000 |
| **D-54-2** | **FREE CHOICE 9 was FALSE as written** — it declared "the SAME 20 genes Sim 49 used, unchanged" and the list written **differed on 9 of 20** | **`K-54-C0` caught it**, invocation 2: the `CCNE1` leg reproduced to **0.0000** while the panel leg missed by 0.028–0.138. Same pipeline, one quantity exact, another off — the signature ADR-0030 says to check for | **Sim 49's figures are NOT challenged and NOT retracted.** Panel replaced with Sim 49's list verbatim (`run_sim49.py` line 147); the wrong list **retained and published as a sensitivity**. ⚠ **A defect in MY pre-registration, not in Sim 49.** Lesson: *"the same panel as Sim N" is not a declaration — the gene list is.* Without the reproduction gate, arm C would have silently compared `CCNE1` against a panel Sim 49 never used |

**No criterion, bar or threshold was changed between invocations.**

---

## 6. What this run does and does NOT mean

1. **The pattern's DIRECTION holds a third time.** `CCND2` (Sim 47), *POLE* (Sim 49) and `CCNE1`
   (tonight) have each been taken past the branch elevation that made them attractive, and **none is an
   independent throttle this vector could pull.** Three for three.
2. **But the three results differ in detail and must not be flattened.** `CCND2` **failed to fall in
   `IB120`** (+0.0926, still unexplained, saturation excluded); *POLE* fell in **both** providers, **beyond
   the replication panel 4/4**, and is the **most occupied** locus; `CCNE1` falls in **both** providers but
   **does not exceed the replication programme (1/4)** and **is not raised by the fusion alone**. A single
   sentence covering all three would be false for at least one.
3. **The honest third state: `CCNE1` is fusion-DEPENDENT but not fusion-SUFFICIENT.** Removing the fusion
   lowers it; adding the fusion to a cell lacking the rest of the context does not raise it, with the
   ceiling explanation empirically excluded; its promoter is bound, weakly. **A context-dependent
   downstream node, not a direct immediate output.** The register's binary has no word for this.
4. **The generalisation is bigger than `CCNE1`.** Under ectopic CIC::DUX4, **not one of 20 replication
   genes and none of `CCNE1`/`CCND2`/*POLE*/`CDK2`/`MYC`/`E2F1` clears the ±1.0 bar, while the ETS module
   moves +3.6 to +9.0.** The fusion's **direct, immediate, context-independent output is ETS/ETV
   de-repression**; the cell-cycle programme is **downstream and context-dependent**.
5. **What it does NOT show.** It does **not** show the fusion fails to drive `CCNE1` in sarcoma cells —
   the knockdown data show it does. It does **not** refute PMID 31329165 — arm B supports it. It does
   **not** make the cell-cycle nodes irrelevant. **One immortalised embryonic-kidney line at 48 h,
   `n_patients` = 1 by construction, is a single non-permissive context**, not proof that no context
   short of sarcoma would work.
6. **Driver-contingency (golden rule 9, checked not assumed).** Everything in arms A–D is a statement
   about CIC-class fusion biology, weight ~0.36–0.42 (D1+D2), **silent** on D4/D5.
7. **The methodological consequence.** Night 19's "take it to a second knockdown provider" has returned
   the same answer three nights running and is now **saturated**; on a prior of 0.93 a fourth use is close
   to no experiment. **The discriminating tests are (a) does the fusion ALONE raise it, and (b) does it
   move beyond the proliferation programme.** Both cost about the same.
8. **The phenotype lens.** Nothing in this run touches an alkylator readout. `CCNE1` abundance,
   occupancy and the arrest question are **`UNEXAMINED`** on that axis — **not `UNSUPPORTED`**. The one
   phenotype-lens consequence available, the CDK2-inhibitor arrest hazard, **did not reach support
   tonight** and remains a mechanistic inference from the authors' own words (§4.4).

---

## 6a. `K-54-C2` — an arm added MID-RUN at the V3 lane's request (**method extension, credits NO night**)

`run_sim54_armC_ext.py` · `armC_ext_log.txt` · `sim54_armC_ext.json`. **Not part of Sim 54's
pre-registered design** — added on a relay from V3 and disclosed as such. Estimator, pseudocount, panel
and bars identical to arm C; same bytes. **The reading was pre-registered in the script docstring before
the matrix was opened for these genes**, as V3 asked.

| gene | margin vs replication-panel median, per contrast | median | reading |
|---|---|---|---|
| ***WEE1*** | +2.4128 · +2.1346 · +1.8103 · +2.2894 | **+2.2120** | **4 of 4 rise > +0.5 — the simple generic-proliferation objection is REFUTED** |
| ***CDKN1A* (p21)** | +1.4627 · +1.5070 · +1.2305 · +1.7317 | **+1.4848** | ⚠⚠ **4 of 4 rise too — the arrest-RESPONSE alternative is ACTIVELY SUPPORTED, not merely unexcluded** |
| *CHEK1* | +1.4228 · +0.9388 · +0.1320 · +0.4036 | +0.6712 | 2 of 4 |
| ***PKMYT1*** | −0.7989 · −0.6475 · −0.3979 · −0.2172 | **−0.5227** | ⚠ **the OPPOSITE direction to `WEE1` — the paralogues dissociate on fusion knockdown** |
| `CCNE1` | −1.1316 · −0.3726 · −0.3628 · +0.0445 | −0.3677 | `NOT_SEPARABLE` (§4.3) |
| *POLE* | −2.2810 · −0.5679 · −0.7100 · −0.6685 | −0.6892 | **reproduces Sim 49's published margins to 0.0001** |

**Conclusion handed to V3:** WEE1 passes the test `CCNE1` failed, **but the p21 co-rise makes the
arrest-response reading the more parsimonious one, and PMID 40760094's own abstract reports *POLE* loss
inducing "p21-mediated cellular senescence" — so a p21 rise is the expected consequence of perturbing this
network, not a surprise.** This test **cannot** separate direct regulation from arrest response.
`n` = 1 vs 1 per contrast, transcript only, two lines from one laboratory's panel, no p-value.

## 7. Limitations, beyond the defects

- **`n_patients`:** `GSE295624` = **1 by construction**; `GSE291596` = **NOT ESTABLISHED**; `GSE248116`
  carries no patient id and `CDS1`/`CDS2` are **presumptively two patients from one laboratory's panel —
  inferred from line provenance (Cellosaurus `NCC-CDS2-C1` = `CVCL_YL70`, cited to PMID 31898195), NOT
  established** (ADR-0033, V3 relay).
- **`IB120` returns `numFound` 0 in Cellosaurus** — a coverage gap, **not** a disagreement (ADR-0032).
- **`TE441T` remains UNRESOLVED** between Cellosaurus (rhabdomyosarcoma) and DepMap (CIC-DUX4 Sarcoma).
  **This run writes neither that it is a CIC-DUX4 line nor that it is not**; no arm here depends on it.
- **Every literature claim is ABSTRACT-LEVEL** — PMIDs 42972022, 38703529, 27324022, 31329165, 35315355
  were read live at abstract level and no full text was retrieved; all carry `[VERIFY]`.
- **No protein, no activity, no drug-response measurement anywhere in this run.** Arm D measures
  transcripts after a drug, which is not a drug-response phenotype.
- **No peak BED is served for `GSE248040`** — bigWigs only; MACS2 peaks exist per the processing text but
  not in the served supplementary files. **ENCODE / ChIP-Atlas were NOT SEARCHED** for an independent CIC
  or DUX4 peak set.
- **Arm B is a single 4 kb window per gene** and `ETV4` has three annotated TSS; the longest-transcript
  rule picked one.
- **`research_models.py` NOT RUN** (reason in `MANIFEST.md` §F). **Grounding exit 0, 122 rows, with
  merged-span artefacts recorded not cleaned and the bare-gene-symbol coverage gap recurring for a FOURTH
  consecutive night.**
- **All of `K-54-D2` and every unplanned observation is under NO criterion** and is hypothesis-generating
  only; none may be promoted on this run.

## 8. Files

`run_sim54.py` · `run_log.txt` · `sim54_verdict.json` · `MANIFEST.md` · `entities.txt` ·
`grounding.tsv` · `raw/` (GEO/UCSC/Ensembl/CTG responses as served) · `data/` (git-ignored; sha256 in
`MANIFEST.md`).

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual.*
