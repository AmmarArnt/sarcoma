# V3 — Hot Patching — NIGHT 22 (2027-01-01)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> treatment plan.** `SCOPE.md` is normative and overrides this file. The unit of analysis is a **disease
> phenotype**, not a person. Nothing here assesses anyone's regimen, doses anything, or tells anybody
> when to act.
>
> **Written INCREMENTALLY as specialists landed** (per the `v3-lead` mandate, Output section). Sections
> appear in the order they were reconciled, not in order of importance.

**Lane:** V3 Hot-Patching, night 22. **Model:** `claude-opus-5`, named explicitly at spawn.
**Sim number:** 58 (`sims/58-te441t-sensitivity-v3-figures/`). **Specialists:** four, all `model: sonnet`,
outputs under `simulation-output/v3-hot-patching/v22/`.

**One-line summary.** This lane spent its budget on the repository's cheapest open item — a
with-and-without-`TE441T` sensitivity pass over every V3-owned DepMap CIC-branch figure (Sim 58) — plus a
re-read of the p300/CBP feasibility band against `NCT03568656`'s 36 dose arms, the arrest-vs-direct-regulation
confound at its third independent arrival, and a FET-machinery tolerability read. **It deliberately
excludes:** anything requiring a fetch that night 21 already showed to be blocked, any re-run of Sims
45–56, any claim from Sim 55's class-I panel in either direction, and any dietary recommendation.

**Confidence (whole output): medium.** The provenance work (Sim 58) is high-confidence because it is
arithmetic on bytes already checksummed on disk; the feasibility and tolerability reads are
medium-to-low because both rest on coverage gaps rather than on measurements in this disease.

---

## 1. `MHC-I Upregulation Candidates` — a TRADE-OFF, not a win

> **This section is first because the schema requires it, not because it is the strongest thing in the
> file. It is reported as a trade-off and it got weaker tonight, not stronger.**

**The standing trade-off wording, carried verbatim and unchanged** (`protocol-v5.md` §5 item 3;
`findings-ranking.md`; Sim 17 §4f): raising *HLA-B* **removes a missing-self signal**, and the *ULBP*
cluster is also PRC2-marked and also rises (*ULBP1* +0.71/+0.50, *ULBP2* +1.03, *ULBP3* +0.36/+1.18), as
does ***HLA-E*, the NKG2A brake** (+0.65 in RDES). EZH2 inhibition does not simply "make the tumour
visible": it **re-routes the kill mechanism**, from NK missing-self toward CD8/NKG2D, while partly arming
the NKG2A brake. **Which arm dominates is unknown and unmeasured** — confidence **0.70** that the
direction of the trade-off is real, **no confidence offered on the net.**

**`CONFLICT-1` is not rescued tonight and I am not attempting to rescue it.** The published round-cell
data point against the bridge: **PMID 21191066** (raising class I made Ewing cells *resistant*; lowering it
did not raise killing; 3-D spheroids with higher class I were highly resistant) and **PMID 18657862**
(inducing or antibody-blocking class I did not significantly change lysis; what correlated with lysis was
NKG2D and DNAM-1 ligand density). The honest V3 position remains that **the charge is not wrong but too
simple in BOTH directions** — EZH2i moves three NK-relevant ligand classes at once, in different
directions. Confidence **0.60** in that framing; falsifier below in §7.

### 1.1 ⚠⚠ Night 21's Sim 55 cuts against this vector, and it is folded in rather than around

**`CD274`/PD-L1 was the MOST-OPENED promoter of all 22 under BOTH estimators and EXCEEDS `HLA-B` under
both** (+1.2808 siQ / +1.0764 siS, concordant across two independent siRNAs). Consequence, stated as V4
stated it: **`[FH-N18.1]` is ASYMMETRICALLY SUPPORTED — its co-induction WARNING is better evidenced than
its single-deficit-RELIEF PREMISE.**

**What this means for V3's bridge, in one sentence:** the half of the bridge that predicts a *cost*
(co-induction of an inhibitory ligand alongside the intended one) now has better chromatin evidence than
the half that predicts a *benefit*. **That is a worse position than V3 held on night 20, and it is
V3's own bridge that got worse.**

**The bounds on that, carried in full and not minimised:** one cell line, **zero biological replicates, no
p-value**, **chromatin not surface protein**, a **driver-REMOVAL** experiment rather than an EZH2i or
p300/CBPi experiment, and **fusion-contingent on a coin-flip posterior** (D1 0.311 ≈ D4 0.306). It
therefore constrains a **combination design**, not any single agent.

⚠ **I quote no Sim 55 class-I number in either direction** — its adequacy gate `K-55-A0` failed on clause
(iv) and the Arm-B verdict flips from 0-of-10-up to 9-of-10-up between two indefensible estimators. The
`CD274` result above is the one item V4 reported as **robust to the normalisation choice**, which is why
it is the only one cited.

### 1.2 The branch problem is unchanged and it is the deeper objection

**On the CIC-DUX4 (D1) branch an EZH2 inhibitor may be the wrong tool altogether.**
`L-D1-MHCI-chromatin` (FH-N6.1, **0.55**, `CORROBORATED` across nights 6 and 9, **explicitly NOT
promoted**): class-I **promoters look competent** on that branch — *HLA-B* carries H3K4me3 in 0/3 primary
tumours and 0/4 cell-line samples as the least-active gene, while *NLRC5*'s own promoter is **open in
7/7** — and yet the module is transcriptionally **low**. If that holds, the lever there is a
**transactivator, not chromatin**, on a branch carrying one of the two joint-highest posteriors.
⚠ **The named route to test it is a verified dead end** (CIC-DUX4 repressive-mark chromatin outside
`GSE248040`/`GSE248117` does not exist; night 8 verified this). **I am not listing repositories for it
again** — this row may be structurally un-promotable on current public data.

**Sim 44's `IB120` arm still says both things at once, and both belong here:** the transactivator-mediation
prediction **HOLDS** and *NLRC5* **leads** the class-I module on knockdown (*NLRC5* +2.6050, *TAP1*
+1.6170, *ULBP2* +1.1518) — **the opposite of Sim 34's `K-34-C1`, which is 1–1 CONTESTED and NOT
retracted** — **and the dissociation cuts against V3 harder**: a 2.6-log₂ rise in the transactivator
delivered **0.04 log₂** in *HLA-B*. **Saturation is an unexcluded explanation** (*HLA-B* starts at 10.30
on an array whose observed maximum is 14.63). Mandatory caveats: n = 4 vs 2, one lab, no p-value,
transcript only, expression profiling **by array**, and **shRNA — a perturbation, not a dependency
screen.** It does **not** close `L-D1-CRISPR-N0`.

### 1.3 The one human datum on the V3 → V4 bridge, and its existence is the finding

**`NCT03568656` Part H1 — CCS1477 (inobrodib) + atezolizumab — is the ONLY p300/CBP-inhibitor ×
checkpoint human datum anywhere in this project, and it sits directly on this lane's V3 → V4 bridge.**
⚠⚠ **`n` = 7, 5 of 7 with a serious AE. SEVEN PATIENTS. No inference is drawn from those numbers — its
EXISTENCE is the finding.** `Clinical-Trial`, confidence **0.95** that the arm exists and was conducted,
**no confidence offered** on any efficacy or safety direction from it.

### 1.4 Alkylator axis for this section

**UNTOUCHED** for the epigenetic MHC-I-priming route itself — no documented PK/PD interaction between
EZH2 inhibition, p300/CBP inhibition or BET inhibition and any of the five backbone agents (vincristine,
doxorubicin, cyclophosphamide, ifosfamide, etoposide). ⚠ **The one PROTECT exception on V3's track
(PRC2/EZH2 → *SLFN11*) is NOT banked**, for the two recorded reasons: it is
`[no direct citation for SLFN11 modulation in CIC-DUX4; mechanism inferred from the PRC2→SLFN11
literature and the §4 cell-state posterior]`, and **ADR-0021 is explicit that SLFN11 IHC and BH3 profiling
carry ≈ 0 EVSI here because the clinical course already bought that information** — simultaneously a
reason the prediction is plausible and a reason measuring it would change nothing. ⚠ And on the Ewing
branch the thread it rests on is **KILLED** (`L-V3-SLFN11`, 0.20): Ewing lines are *SLFN11*-**high**
(median 6.51 log2 TPM+1, 97.7th pan-cancer percentile), A673's *SLFN11* locus carries **zero H3K27me3**,
and *SLFN11* knockout gives round-cell lines a **fitness gain** (+0.170 vs −0.024, p = 6.8 × 10⁻¹⁰).
**There is nothing at that locus for an EZH2 inhibitor to de-repress.**

---

## 2. ⭐⭐ PRIORITY 1 — Sim 58, the `TE441T` with-and-without sensitivity pass. DONE

**`sims/58-te441t-sensitivity-v3-figures/`** · real data, **nothing fetched**, both inputs already on disk
and both sha256 **recomputed from the bytes** and matched against Sim 14's MANIFEST. Full numbers and all
limitations in that directory's `RESULTS.md`; the headline reconciliation is here.

### 2.1 ✅ The gate passes, and the reproduction result is a finding nobody asked for

**`K-58-A0` PASSES all three clauses**, evaluated first, before any statistic it qualifies (ADR-0034):
3 of 3 CIC-labelled models carry an expression row; the Ewing expression cohort is **24 lines / 23
patients**, reproducing nights 14 and 17 (ADR-0031 — **not** the 51 labelled rows and **not** the 27-line
CRISPR cohort); and **82 of 82 published figures reproduce within ±0.01 — in fact exactly, to full printed
precision.** 91 of 91 requested genes resolved; none absent.

⭐⭐ **This is the first full reproduction of V3's CIC-branch figure inventory, and a second, unplanned one
agrees with it: `sims/49-pole-branch-provenance/sim49_per_gene.csv`'s `B_depmap` arm — a different script,
a different night, a different lane's question, the same two files — agrees on the CIC median, the Ewing
median AND the delta to 4 dp on 16 of 16 overlapping genes**, including `POLE` (+2.6358 / 8.2280 /
5.5922) and `SLFN11` (−6.2366 / 0.2750 / 6.5116). **Confidence 0.98.**

⚠ **It is a reproduction of ARITHMETIC, not of interpretation.** Two scripts agreeing says nothing
whatever about whether DepMap's label is right, and nothing about whether a 3-line, 2-patient median
means anything.

### 2.2 ⭐⭐ `K-58-B1` fires on exactly ONE gene of 91 — and the design is why that number is trustworthy

**The criterion:** *"dropping `TE441T` moves no V3-owned CIC-branch figure by more than 0.50 log2."*
Prior **0.55**. **Magnitude:** T1 = 0.50 log2(TPM+1), re-used from V1's `K-54-C2` ±0.5 panel test and
Sim 55's 0.5 housekeeping clause rather than invented. **The confounder it must survive, named in
advance:** a median over 3 values and a median over 2 values are **different estimators** — with n = 3 the
median is the middle value, with n = 2 it is the mean of both — so **some movement is arithmetically
guaranteed and is not evidence about the disease label.** The criterion is therefore scored **only against
a leave-one-out triple computed for all three lines**, not for `TE441T` alone.

| Reading | Result |
|---|---|
| Genes whose CIC median moves past 0.50 **at all** — the existence reading | **8 of 91** |
| Genes where the move is **attributable to the contested line** — the pre-registered reading | **1 of 91** |

**`ALDH1A3` is the row that proves the design was necessary.** Its median moves 0.65 — past T1 — but
dropping **either of the other two lines** moves it **more** (+1.87, +2.52). **An existence bar would have
reported `ALDH1A3` as a `TE441T` problem. It is not one, and `ALDH1A3` is one of V3's own
differentiation-track headline figures.**

### 2.3 ⚠ `DHRS3` is the one genuinely label-contingent V3 figure — and it is in V3's own track

**Δ falls +2.6974 → +1.3627. The magnitude halves.** `TE441T` (5.0635) and `NCCCDS1X3C1` (4.9768) are
both high while `NCCCDS1X1C1` (2.3074) is not, so the median rests on the two high lines. **The sign does
not change and the verdict "`DHRS3` is elevated on the CIC branch" survives — but its effect size is
label-contingent and must henceforth be quoted as the pair `+2.6974 / +1.3627`.** `DHRS3` belongs to
Sim 40, `L-D1-RETINOID-ANTAGONISM` and the differentiation sub-track — i.e. **the one label-sensitive
figure is in the sub-track `CONFLICT-2` is about.** Confidence 0.90 (it is arithmetic).

### 2.4 ⭐⭐ The counter-intuitive result, and it is an ESTIMATOR fact, not a defence of the label

**`TE441T` moves V3's figures LESS than either other line does.** Median |LOO| **0.1196** for `TE441T` vs
**0.2196** for the other two; `TE441T`'s LOO is the largest of the three in only **22 of 91 = 0.2418**,
*below* the 1/3 null.

**Why:** `TE441T` is the **extreme** of the three values in 85.7% of genes, and **a median of three
ignores its extremes** — removing an extreme moves a 3-median less than removing the *middle* value,
because the middle value *is* the median. **The very property that makes `TE441T` look like an outlier is
the property that makes V3's branch medians insensitive to dropping it.**

⚠⚠ **I am not allowing this to read as reassurance.** If the label is wrong, the right response is **not**
"the medians barely move" — it is that **a 3-line median of which one line may be a different disease is a
weak estimator whatever its sensitivity.** Confidence **0.92** in the arithmetic; **no confidence offered**
that it makes the branch figures trustworthy.

### 2.5 `K-58-C1` fires — and `TE441T` is not merely extreme, it is systematically HIGH

**78 / 91 = 0.8571** of genes have `TE441T` as the min or max, against a 0.6667 symmetry null and a
declared 0.80 bar. **And the direction is asymmetric: HIGH in 63 / 91 = 0.6923, LOW in 15, MIDDLE in 13.**
It is the highest of the three at **9 of 11** cell-cycle genes (`CDK4`, `CDK6`, `CCND1`, `CCNE1`, `CDK2`,
`CDKN2A`, `POLE`, `PKMYT1`, `WEE1`; lowest only at `CCND2` and `RB1`), **6 of 6** VDR-axis, **9 of 11**
retinoid targets, **8 of 10** chromatin.

**Two readings and I do not choose between them.** (1) A different entity — a rhabdomyosarcoma line would
be expected to differ systematically from two passages of one CIC-rearranged case. (2) **A faster-cycling
or differently-cultured line** — a coherent upward offset across cell-cycle, chromatin and metabolic genes
is exactly what a proliferation-rate or culture-history difference produces and needs no disease-label
explanation at all. ⚠ **That is the arrest-vs-direct-regulation confound arriving in a fourth place, here
as a BETWEEN-LINE rather than a within-perturbation version.** Confidence **0.95** the offset is real and
directional; **0.30** that it is attributable to the label rather than to proliferation rate — i.e.
**reading 2 leads**, which is the same conclusion night 21 reached about the label itself.

⚠⚠ **Descriptive only. No p-value is computed and none may be quoted** — the 91 genes are not
independent; the retinoid, class-I and cell-cycle panels are each co-regulated, and the 0.6667 null
assumes an exchangeability that does not hold.

### 2.6 ⭐⭐ `K-40-B2` and `L-D1-RETINOID-ANTAGONISM` SURVIVE the drop — `CONFLICT-2` does not dissolve

This was the most consequential thing to check, because `CONFLICT-2` rests on the receptor apparatus being
**present** on the D1 branch. **All five core receptors stay above the detection floor without `TE441T`,
and `RARB` — the weakest of the five, the one that kept `K-40-B2` at 4 of 5 rather than 5 of 5 — RISES
from 0.1635 to 0.3257.**

| Receptor | median with | median **without** | above floor without? |
|---|---|---|---|
| `RARA` | 2.8817 | **3.0330** | yes |
| `RARB` | 0.1635 | **0.3257** | yes, and it **rises** |
| `RARG` | 3.6882 | **3.9480** | yes |
| `RXRA` | 4.3161 | **4.0160** | yes |
| `RXRB` | 5.0440 | **4.9013** | yes |

⚠⚠ **So if DepMap's label is wrong, `CONFLICT-2` does not go away — it arguably gets marginally worse,
because the receptor whose expression was most marginal becomes less marginal.** Night 15 failed to retire
this concern on absence-of-target grounds; **night 22 establishes it cannot be retired on label-error
grounds either.** `L-D1-RETINOID-ANTAGONISM` holds at **0.70, unchanged — and now for a measured reason
rather than an assumed one.** Confidence 0.90.

### 2.7 A provenance note on the most-quoted CIC `SLFN11` figure in this repository

**The published CIC-branch `SLFN11` median `0.2750070474998697` IS `TE441T`'s own value.** With three
lines the median is the middle value, and `TE441T` (0.2750) sits between `NCCCDS1X1C1` (0.0286) and
`NCCCDS1X3C1` (0.9030). Without it the figure is **0.4658**.

**No conclusion changes** — `SLFN11` is low on the CIC branch either way, 0.2750 or 0.4658 against an
Ewing median of 6.5116 — **but the identity is exactly the kind of thing a reader should know and nobody
had recorded.** ⚠ The same 16-digit value also appears as the CIC median for `MX1` (there it is
`NCCCDS1X3C1`'s value) and `IFI27` (there `NCCCDS1X1C1`'s): **a quantisation artefact of log2(TPM+1) near
the floor, not a coincidence and not a data defect.**

### 2.8 ⚠ `WEE1`'s branch-elevation figure very nearly zeroes out

**Δ +0.4596 → +0.0529.** Inside T1, so `K-58-B1` does not fire on it — but the *verdict* "`WEE1` is
elevated on the CIC branch relative to Ewing" **goes from weak to absent** when the contested line is
removed, and `TE441T` is the highest of the three at `WEE1` (5.7546 vs 4.5466 / 5.3600). **This costs
night 20's `WEE1` work nothing**, because that work ran on fusion-knockdown contrasts in `GSE248116`, not
on this branch delta. **But any future V3 text reaching for "`WEE1` is up on the CIC branch" as supporting
expression evidence must quote +0.4596 / +0.0529 and concede the second number supports nothing.**

### 2.9 ⚠⚠ TWO of my own `K-58-D1` clauses were MIS-SPECIFIED. Recorded, not fixed away

`ADR-0040` was minted tonight, by the orchestrator, **while this simulation was running.** It requires
every criterion to state a **magnitude** and a **confounder it must survive with the verdict it
pre-commits to**, and forbids **compound criteria**. **`K-58-D1` fails all three tests:**

| Defect | As pre-registered | Under a coherent clause |
|---|---|---|
| **(a) sign flip with NO magnitude floor — an existence bar** | **5 flips** (`ACTB`, `TBP`, `EP300`, `CD44`, `ATF4`) | **0** — all five are of deltas under 0.24, i.e. sign flips of numbers indistinguishable from zero |
| **(b) an INCOHERENT majority denominator** — I wrote `(≥2 of 3) ≠ (≥1 of 2)`, comparing a two-thirds majority against a one-half share | **13 flips** | **4** (`PPIA`, `RARG`, `KDM5B`, `MYC`), all the same shape: `TE441T` was one of two below the Ewing median, so removing it leaves a 1–1 split rather than reversing anything |
| **(c) COMPOUND criterion** — two clauses in one | ⚠ forbidden outright by `ADR-0040` | — |

**`K-58-D1` keeps its pre-registered verdict — it FIRES — with the shortfall stated beside it.** The
corrected readings are reported as a **clearly-labelled post-hoc quantity** and are **not** retro-declared
as pre-registered. **No bar was re-cut**; the corrected clauses *tighten*, which is the direction that
cannot manufacture a result.

⚠ **And the `K-58-B1` shortfall, stated even though it fired:** had it *not* fired, the correct reading
under `ADR-0040` is **"label-contingency is NOT CLOSED for V3's branch figures"**, not "the figures are
label-robust." The pre-registration should have said so in advance and did not.

⚠ **`ADR-0040`'s grep requirement (`sims/*/*_per_gene.csv` before pre-registering) was NOT performed**
and was run retrospectively and labelled as retrospective. It would not have changed the
pre-registration — Sim 44's and Sim 47's overlapping arms are primary-tissue and hold no DepMap
cell-line CIC values — **but it is what found §2.1's unplanned 16/16 cross-check.**

⚠⚠ **This is the THIRD CONSECUTIVE NIGHT a lane has mis-specified a pre-registered criterion. I was asked
to break the streak. I did not break it.** What is different is only that the lane caught its own inside
the same run. **`ADR-0040` was already minted before I reported this, so there is no ADR to propose** —
§8 records what I would have proposed and why the existing rule covers it.

### 2.10 What I could NOT reach, named precisely (ADR-0026)

- **V1's CIC-branch figures were NOT run: `L-V1-CDK-BRANCH-RESISTANCE`, `L-V1-CDK-BRANCHDIFF`, Sim 41,
  Sim 47's `CCND2`/`CCNE1`, Sim 54.** They run on **the same two files already on disk** and would take
  minutes. **`UNEXAMINED`, not infeasible — ownership is the only reason they are open.**
- **V4's are reachable even more cheaply than mine were:** `sims/43-surfaceome-branch-split/sim43_per_gene.csv`
  carries a literal `cic_values` column and `sims/46-b7-family-branch-split/sim46_per_gene.csv` carries
  `line_cic_values` — **so V4's with-and-without pass needs no recompute at all, only arithmetic on a CSV
  already committed.** I did not run it, following night 21's own precedent of not recomputing another
  vector's headline numbers unasked. **Named here so the next dispatcher knows it is a ten-minute job.**
- **Shared rows not covered:** `L-RC-BRANCH-SPLIT`'s `KMO`, `QPRT`, `ENPP3`, `ENPP1`, `ENTPD1`, `ALPL`
  triples; `L-V2-SLFN11-CIC-MEASURED` (V2-owned, quotes the same three values).
- ⚠⚠ **The sharpest unaddressed consequence of the label conflict in the whole repository is V3's own and
  CANNOT be sensitivity-tested at all: Sim 28's `TE441T`-ONLY GDSC2 drug-response figures.** There the CIC
  group *is* `TE441T` alone, so "without" is the empty set. ln(IC50) talazoparib **+1.252**, olaparib
  **+3.288**, niraparib **+2.796**, irinotecan **+0.880**, SN-38 **−4.419**, plus the residualised z
  values, are **wholly label-contingent by construction.** No pass can rescue them; they can only be
  relabelled. **This is the single item I would most want run next, and it needs a decision, not a
  computation.**
- **It says nothing about which label is right.** ATCC and DSMZ were **not** queried for `IB120` (night 21
  §9 item 9's open half) and no molecular re-call of `TE441T` was sought beyond night 21's zero-hit
  PubMed query.
- ⚠ **A recorded inconsistency found while scoping, not fixed:** `sims/21-nlrc5-dependence/RESULTS.md`
  says its 27-line round-cell subset *"almost certainly contains no confirmed CIC-DUX4 line"*, which
  cannot be reconciled with 24 Ewing + 3 CIC = 27. **Recorded per ADR-0025 §1, not corrected.**

### 2.11 ⚠ The line is NOT dropped, and nothing is retracted

**Confidence that DepMap holds the wrong label remains 0.35, unchanged.** CIC-rearranged sarcoma was not
a recognised entity when this line was banked (NBL collection, to ATCC 1982), so **two honest labels is
the leading alternative and is stated as one.** Dropping `TE441T` would take the branch to **2 lines from
1 patient** — the ADR-0034 failure mode in a new costume. **Per ADR-0032 the permitted sentence, used
throughout:** the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, one of which Cellosaurus
labels Rhabdomyosarcoma (NCIt C3359) under the same RRID and Cell Model Passports labels
"Rhabdomyosarcoma" under `SIDM01173`, and for which DepMap's own fusion table carries a `CIC--DUX4`
junction call. **I do not write that `TE441T` is a CIC-DUX4 line and I do not write that it is not.**

**Alkylator axis for Sim 58: `UNTOUCHED` — and that is a statement about a provenance result, not a
compound.** A sensitivity pass over expression medians has no PK or PD interaction with any of the five
backbone agents. Stated rather than assumed.

---

## 3. The arrest-vs-direct-regulation confound — and I moved on V2's result

**Three arrivals were handed to me: night 20's `WEE1`/p21 (mine), `K-54-D1` (V1's CDK2-inhibitor arrest
signature that did not appear against a 0.90 prior), and the HDACi × doxorubicin item (V2's, PMID
43253589 / `GSE218036`).** My synthetic-lethality specialist ran the separability question as Sim 61;
V2 ran the instrument question as Sim 57. **Both results cut against me.**

### 3.1 ⚠⚠ I dropped my three-way split from 0.70 to 0.35, on V2's inconvenient result

I had argued that *if* `HALLMARK_DNA_REPAIR` is proliferation-loaded, my instance is still a different
object, because mine is a **per-gene margin against a 20-gene replication panel** rather than a set score.
**V2 found the set is NOT proliferation-loaded** — 10.46× enriched for GO:0006281 repair genes, only 7.4%
mitotic-cell-cycle (11/149), cell-cycle ballast just 5.4%. **So my conditional never triggers and my
argument for separating the instances on INSTRUMENTAL grounds loses its basis.**

⭐⭐ **V2's reframing is better than mine and I adopt it: the confound cannot be a gene-set-MEMBERSHIP
artefact, so it must run through REGULATION, because repair genes are themselves E2F targets.** V2's
DNA-repair specialist reached the same place independently from the literature (**PMID 25881042**;
**PMID 19417021**, where `PCI-24781` lowers *RAD51* through an **E2F site on its promoter**). **Two
consequences: curating a cleaner repair gene set would NOT fix the confound, and no transcript-level E2F
adjustment can succeed — PMID 43253589's adjustment did not fail, it was STRUCTURALLY INCAPABLE.**

**What I retain, at 0.60, is narrower and is about evidence quality rather than taxonomy:** `K-54-D1` is
an **ABSENCE** — a signature that did not appear against a 0.90 prior — and an absence is not the same
evidential object as two presences, whatever regulatory route generates them. **The honest count is two
presences sharing one regulatory route, plus one absence.** Not three arrivals, and not one.

⚠ **I do not credit V2's 0.55 as stronger than my revised 0.35 merely because it is higher.** V2's
`K-57-B1` **did not fire** — concordance 0.2617 cleared the magnitude bar but **the positive control
FAILED** (`G2M_CHECKPOINT` 0.4091 against a 0.65 bar), so the confounder was not survived and V2 withheld
the specific claim; its **adequacy gate also failed** (12,402 genes above the FPKM floor against a declared
15,000, **bar not re-cut**) and its Arms C/D carry **no claim**. **V2's reframing is more persuasive than
its criterion is conclusive, and I updated on the reframing and on PMID 19417021, not on the 10.46×.**
⚠ V2's generosity about my "pre-registered per-gene margin" **overstates my case**: a margin on 1-vs-1
contrasts from two lines in one laboratory, transcript only, no p-value, is not a strong instrument
either. **The disagreement is recorded unmerged with both confidences attributed.**

### 3.2 ⚠⚠ And my own night-20 framing is WRONG AS STATED — two self-disconfirmations from Sim 61

1. **The `WEE1` rise does NOT replicate by a second route.** In `GSE248116`'s **p300-degrader** arm (CDS2,
   one replicate per pair) the fusion programme falls but ***WEE1* falls too (−0.19 and −0.44).* The rise
   has so far replicated ONLY by knockdown.**
2. ⚠ **"The `WEE1` rise travels with a p21 rise" is true of the 4-of-4 panel margin but NOT
   contrast-by-contrast.** In `CDS1_KDQ`, **p21 FALLS (−0.056) while `WEE1` rises +0.894**, and the
   p21-high doxorubicin arm also *lowers* `WEE1`. **I relayed that framing to V2 earlier tonight more
   strongly than the data supports and I am correcting it forward, not in place.**

**Revised confidences on my own row** (`L-V3-WEE1-ARREST-CONFOUND`): the rise is carried by an RB/E2F- or
p53-type arrest **≤ 0.10**; by any arrest including unexamined types **≤ 0.25**; the fusion directly
represses `WEE1` **0.30**; the rise is a real knockdown response **0.80** (unchanged); `WEE1` dependence
established **0.15** (unchanged).

### 3.3 Is the confound separable? Sim 61 says `INDETERMINATE`, and its gate failed

**`K-61-W1` = `INDETERMINATE`.** Its pre-declared **negative-control gate FAILED on `ETV4`** — the arrest
arms predict **57%** of `ETV4`'s fall against a **25%** bar, i.e. **the canonical fusion read-out is
itself partly arrest-coupled.** **The bar was NOT re-cut.** Per-arm slopes differ threefold.

⭐ **Sim 61 then convicted its own estimator on V2's result, unprompted:** its E2F-module subtraction
**scales by an E2F-module readout**, so it is a **transcript-level E2F adjustment in disguise**, and
`WEE1` is itself an E2F target — **the magnitude is structurally unidentifiable from transcript-level
scaling, and the negative-control failure is the EXPECTED behaviour of that estimator class.** **The SIGN
result survives** (it uses an independent arm, not the test genes' own module), as do the within-phase,
nascent-RNA and locus-binding elements of its proposed design.

⚠ **My ranking decision, on the record: Sim 61's verdict goes to the ranking AS `INDETERMINATE`, below
every real-data row, and its post-hoc +1.29 to +3.51 residual figure does NOT go to the ranking at all.**

**Where the sign result stands:** every unrelated-route arrest arm **lowers** `WEE1` mRNA (7 of 7 eligible
arms, −1.20 to −3.19 log2) while CIC-DUX4 knockdown **raises** it in 5 of 5 contrasts (+0.76 to +1.04).
Within the E2F module `WEE1` is the most-up member in all four CDS contrasts (99.5–100th percentile) and
sits at the **8th–18th** percentile in the three Ewing ribociclib arms. ⚠ **That rank comparison is
post-hoc.**

### 3.4 An unrelated-route arrest arm EXISTS — but only outside the CIC branch

**`GSE279738`** — ribociclib, three Ewing lines (`A673`, `EW8`, `TC32`); PMID 42314514 reports the arrest
as G0/G1. **`GSE295260`** — palbociclib, liposarcoma `LS8817`. **4 lines / 4 patients, all clearing the
declared adequacy gate, E2F module falling −0.80 to −1.65 log2 against a −0.37 bar.**

⚠⚠ **No adequate arrest arm exists in CIC-branch cells.** The only candidate, **`GSE291596`**
(tagtociclib, a CDK2 inhibitor, `CIC01`/`CIC02`), moved the module by **+0.019 and +0.095** — **it did not
arrest.** That **repeats `K-54-D1` on a different module**, and CDK2 is a *related* route to the WEE1 axis
anyway, so it would have been a poor unrelated-route arm even had it worked.

**Named searches (ADR-0026 — a claim about the search, never about the world):** GEO with **12 queries,
top 20 hits per query only**; DepMap (which structurally cannot hold a perturbation transcriptome); GDSC
(single-agent only). **Seen but NOT opened: `GSE165729`, `GSE220114`, `GSE302748`.**
**Next unsearched source: LINCS L1000 `sig_info` / `cell_info` (`GSE92742`)** — the only place a CDK4/6i
arm and a WEE1i arm could share a cell line. Then `GSE165729`, then the `GSE248040` H3K27ac bigWigs at the
`WEE1` locus that Sim 52 already pre-registered.

### 3.5 Alkylator axis for this section

| Lead | Call | Basis — and every one of these is MECHANISM, not measurement: **no dataset used tonight contains an alkylator arm** |
|---|---|---|
| **RB/E2F arrest imposed concurrently (CDK4/6i)** | ⚠ **BLUNT — HAZARD**, 0.30 | **Substrate loss is now measured**: the E2F module falls 0.80–1.49 log2 in Ewing lines under ribociclib. `CASE-BASELINE.md` §4 states the alkylator CR **requires cells in S-phase**, so removing the S-phase substrate is the blunting mechanism. ⚠ **The link from E2F-module fall to alkylator kill is still inference**, and **the documented blunting precedents are anthracycline/taxane in TNBC, not alkylators.** Reported as a hazard regardless — the hazard is the headline |
| **CDK2i in CIC cells (tagtociclib)** | **`UNEXAMINED`** | It did not arrest and no alkylator arm exists. ⚠ **Not written as `UNTOUCHED`** |
| **WEE1 / PKMYT1 inhibition** | **UNTOUCHED, leaning potentiating; net `UNEXAMINED`; P(BLUNT) ≤ 0.08** | Night 20's call, unchanged. ⚠ Arrest-then-WEE1i is a hazard to **WEE1i's own efficacy**, not an alkylator-blunting finding. **It acts on the BULK, not the persister reservoir** — the compartment chemotherapy has already cleared twice |
| **The HDACi × doxorubicin item** | ⚠⚠ **`UNEXAMINED` on the ifosfamide axis** | **Never `UNTOUCHED`, never `UNSUPPORTED`.** One cell line (**`n_lines` 1 / `n_patients` 1**), **osteosarcoma not round-cell**, a **24 h transcriptional endpoint** not functional repair, and **doxorubicin is an anthracycline / topo-II poison, NOT an oxazaphosphorine** |

### 3.6 ⚠⚠ The HDACi item does NOT enter any V3 ranking as a repair finding

`PCI-24781` and `PXD101` at 1.5 µM / 24 h in **one** osteosarcoma line is its entire empirical basis, and
**the source paper's own E2F-adjusted estimate spans zero (−0.253, robust interval −0.516 to +0.010).**
⚠ **`GSE218036` carries a series-wide submission-metadata copy-paste describing THYMIC tissue in what is a
143B osteosarcoma experiment** — carried at every mention, as V2 requires. ⚠ **The drug-code mapping
`PXD101` / `PCI-24781` → belinostat / abexinostat is general knowledge and stays `[VERIFY]`.**
**I did not open `GSE218036`** — it is V2's item (ADR-0038).

### 3.7 ⚠ Not a fourth arrest instance, and not cited

The chordoma paper (**PMID 43259364**) reports palbociclib reducing E2F and G2/M scores in xenografts.
**That is a CDK4/6 inhibitor doing what it does** and is not a fourth arrival. ⚠ **Its
immune/interferon prioritisation is NOT cited as support for the V3 → V4 bridge**: the paper's own
abstract calls that result inconclusive, and chordoma is notochordal and TBXT-driven, **P3–P4** to this
class. It would also have been the wrong kind of support — §1.1's problem is that the bridge's **warning**
half is better evidenced than its **premise** half, which a chordoma prioritisation cannot touch.

---

## 4. ⭐⭐ Two items owned by NO vector are now answered, and one kills a transfer

Both were carried on the "still unexamined and owned by no vector" list (night 21 §9 item 12), both are
cell-cycle and therefore nearest to V3, and **the CDKN2A/B GIST preprint was REFUSED as a licence for
either** — a prognostic association in GIST transfers to this class at approximately nothing.

### 4.1 ⭐⭐ `CCNE1` COPY NUMBER — searched for the first time in this project, and it is a clean negative

**Absolute copy number = 2 in all three CIC-labelled lines**, reported line by line, **identical with or
without `TE441T`**. **None of the 40 Ewing lines in the copy-number file reaches the 99th-percentile bar
of 12.6.**

⭐⭐ **Consequence, and it is the useful half: the `CCNE1` elevation on this branch is REGULATORY, not
amplification — so the PKMYT1–CCNE1 synthetic-lethality logic (PMID 40169546) rests on AMPLIFICATION and
does NOT transfer by its stated mechanism.** That is a **design constraint and a negative result**, which
is the class of finding this project has learned to value and the class that never reaches the owner as a
recommendation. Tier `Preclinical-Cell` (a cell-line copy-number assay), confidence **0.85**.
**`fusion-agnostic` — checked, not assumed:** copy number is a genomic fact independent of the driver
question. **Alkylator axis: `UNTOUCHED`** — a copy-number measurement has no PK/PD axis; the *inference*
it licenses (that a PKMYT1i route does not transfer) removes a candidate rather than adding a hazard.

### 4.2 Per-tumour `CDKN2A` — partly closed, and the floor is the problem

**Detected above the array floor in 14 of 14 CIC-DUX4 biopsies** (`GSE60740`, median 5.00).
⚠⚠ **But the question asked for "against the detection floor", and the floor available is not a real
one: it is the array's own 10th percentile, an imported convention, not a calibrated detection limit.**
⚠ **And detection is not p16 FUNCTION** — `CDKN2A` mRNA presence says nothing about deletion of the other
allele, methylation, or p16 protein. **Partly closed; the functional question is `UNEXAMINED`.**
Confidence **0.70** in the detection statement, **none offered** on function.

⚠ Note Sim 58's own `CDKN2A` cell-line reading alongside it: Δ **−0.4198 → −0.8095** without `TE441T`,
with `TE441T` the **highest** of the three (4.1595 vs 3.5910 / 2.8115). **Tissue and cell line point in
opposite directions and neither is a function assay.**

---

## 5. PROTAC / ASO — the FET-machinery tolerability read

### 5.1 The routed paper does NOT lower the tolerability concern, and its weight is about zero

**PMID 43260318** (resolved live from NCBI this session), *EWSR1 suppression limits experimental liver
fibrosis and attenuates hepatic stellate cell activation*, Front Pharmacol. ⚠ **Frontiers dates it
2026-12-16; 2026-12-31 is when Europe PMC surfaced it.**

**Model, with species and route NAMED — stripping those is a documented defect class in this repository:**
**male C57BL/6 mice, 6–8 weeks, n = 6 per group, CCl₄ intraperitoneally for 6 weeks.** The "EWSR1
inhibitor" is **compound 6k, a small molecule, ORAL GAVAGE, 10 mg/kg/day**, started together with the
CCl₄. **It is not a genetic knockdown.** The only genetic arm is **siRNA in the human LX-2 stellate cell
line, in vitro.** Efficacy, as fraction of the disease-induced gap closed: liver index 56%, ALT 49%,
AST 51%, collagen area 73%.

**Why it carries no tolerability weight — four reasons, and the first is decisive:**
1. ⚠⚠ **NO INHIBITOR-ALONE ARM.** The groups are Control, CCl₄ and CCl₄+6k. **Normal-tissue tolerability
   was never measured.** A paper with no unchallenged-animal arm cannot speak to on-target-off-tumour
   liability, which is the entire question it was routed for.
2. **Target engagement is not shown** — the authors concede 6k's selectivity is uncharacterised and that
   reduced EWSR1 expression does not demonstrate direct engagement. **Probability the effect is
   EWSR1-dependent at all: ~0.35** (the specialist's judgment, flagged as such).
3. **EWSR1 was UP before it was lowered** — it is raised in fibrotic liver, so the drug lowers an
   *induced* level, not a physiological one.
4. ⚠ **A question raised, not an accusation: the serum SDs are implausibly tight for n = 6 animals** —
   CV 0.18% for TNF-α, 0.56–0.85% for ALP, ~2% for ALT. **The supplement was not read.**

**Net: confidence 0.85 that this paper does not lower the tolerability concern for a FET-directed degrader
or ASO, and that its weight on that question is approximately zero.**

### 5.2 What keeps the concern material — and it is mouse and human genetics, not this paper

- **Mouse null and conditional phenotypes:** germline *Ews*-null mice have a pre-B block, meiotic failure
  and **hypersensitivity to ionising radiation** (PMID 17415412); *Ews* loss in haematopoietic stem cells
  causes **senescence** (PMID 21030557); *Ews*-null mice **lose mitochondria through PGC-1α degradation**
  (PMID 25918410); post-pachytene conditional deletion causes **male sterility** (PMID 34100066).
- **Human constraint (gnomAD):** loss-of-function depletion is strong for all three FET genes — **LOEUF
  0.238 `EWSR1`, 0.127 `FUS`, 0.475 `TAF15`.** ⚠ **The gnomAD release was not pinned → `[VERIFY]`.**
- **Counter-weights, carried rather than suppressed:** a **B-cell-specific `Ewsr1` deletion is benign at
  baseline** (PMID 35921433), and the FUS ASO **ION363 / jacifusen lowered wild-type FUS in human CNS with
  a tolerable short-term profile** (PMIDs 35075293, 40414239). ⚠ **That was intrathecal, in 12 people, in
  a fatal disease, with no haematology or fertility read-out** — route, n and endpoint all limit it.

**Calibrated: probability that a systemic fusion-agnostic FET-directed agent has a dose-limiting
normal-tissue liability in the blood, germline or metabolic compartments = 0.70. The routed paper moves
that by less than 0.02.**

⚠ **The limit I state myself: this is a claim about a MACHINERY CLASS, not about this tumour's driver.**
**This tumour has no confirmed EWSR1 fusion and none has been reported.** FET dependence in this phenotype
is **`UNEXAMINED` for D4**; for D1 it is **`UNSUPPORTED` by one named PubMed query**, and Sim 9 found the
CIC-DUX4 transactivation module is **not** prion-like. The Ewing "monoallelic wild-type EWSR1" hook
(PMID 42924892) needs a fusion this phenotype has not been shown to carry.

### 5.3 The two preprints yield NO concrete handle — said plainly

**`PPR1405907`** (doi 10.64898/2026.12.28.777215, FUS RGG2 reorganising the RRM RNA-binding interface) and
**`PPR1406001`** (doi 10.64898/2026.12.22.776299, ALS-associated FUS mutations disrupting residue
communication networks and FUS–TNPO1 recognition). ⚠⚠ **BOTH ARE PREPRINTS, NOT PEER REVIEWED** (Europe
PMC source PPR). **Abstracts only were read. Both are computational (MD/docking), FUS-only, with no tumour
and no fusion. There is no concrete handle and no simulation is warranted.** `Theoretical`.
⚠ `PPR1406001` nominates **EGCG** as a TNPO1 ligand **by docking alone** — tiered `Theoretical` and
**deliberately kept OUT of the dietary track**, because a docking hit is not a dietary rationale.

⭐ **One observation worth carrying, and it comes from UniProt rather than from the preprints:** EWSR1's
**RRM sits at residues 361–447 and its NLS at 639–656.** A fusion that breaks **before** the RRM keeps only
the N-terminus — **so a ligand aimed at the RRM–RGG or the NLS/TNPO1 interface would hit only WILD-TYPE FET
protein.** That is **the wrong selectivity — a pure off-tumour liability.** ⚠ Exact fusion breakpoints were
not fetched → `[VERIFY]`.

### 5.4 Driver applicability and the held lines

**Junction ASOs, junction-specific degraders, fusion vaccines (`NCT07695311` — titled "EWSR1
immunotherapy" but an mRNA fusion-peptide vaccine requiring a confirmed EWSR1-FLI1/ERG/WT1 breakpoint, so
it does NOT target wild-type EWSR1) and the MCL1 "re-arm the DUX4 death program" line are all
`fusion-confirmed only` and remain HELD.** Live on **~0.42** of the posterior (D1+D2, Sim 13 — **not the
superseded ~0.36**) and **silent on the rest.** MCL1 is neither over- nor under-demoted: still HOLD, still
cardio-gated by prior anthracycline, drop-out across sweeps 99.1% → 91.3% (`protocol-v5.md` §0 row 8).

**The FET-machinery class is `fusion-agnostic` BY CONSTRUCTION — and tonight's check fails that assumption
in both directions**, which is exactly what "checked, not assumed" is for.

⚠ **A coverage gap, not a null: NO wild-type EWSR1 or TAF15 degrader or ASO is published or registered.**
Searched in **ClinicalTrials.gov and PubMed only**; **preprints, patents, company pipelines and non-US
registries were NOT searched.**

### 5.5 Alkylator axis — and note that NO candidate earned `UNTOUCHED`

| Candidate | Call | Note |
|---|---|---|
| **Fusion-agnostic FET-directed degrader / ASO** (class; **no instance exists**) | **`UNEXAMINED`** for the tumour's alkylator response, **plus a normal-tissue MARROW HAZARD-FLAG ~0.4** | The two mechanistic hints **conflict** and neither is measured here. Germline *Ews*-null mice are **radiation-hypersensitive** and the HSC-senescence data point to a **narrower marrow margin** — that is a toxicity-overlap hazard, **not** blunting. The anti-apoptotic shift seen in injured liver is the possible *blunting* direction. **Reported as the conflict it is** |
| Compound 6k | not advanced → **`UNEXAMINED`** | — |
| ION363 / jacifusen / ulefnersen | not advanced → **`UNEXAMINED`** | — |
| Junction ASO / degrader / vaccine; MCL1 "re-arm" | **HOLD → `UNEXAMINED`** | `fusion-confirmed only` |

⚠⚠ **A coverage statement that belongs in the headline, not a footnote: NO class in this track was paired
with ifosfamide or an activated analogue in a CIC-like or Ewing-like line in anything read tonight.** The
alkylator axis for the whole PROTAC/ASO track is therefore **mechanism, never measurement.**

---
</content>
