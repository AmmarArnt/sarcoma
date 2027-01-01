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

## 6. Ranked candidates — the two tracks, kept separate

> **The CLINICAL/EXPERIMENTAL track carries the power. The DIETARY track is adjunctive at best, and
> tonight it is empty** — no dietary or supplement candidate was advanced by any of the four specialists,
> and the one that could have been (EGCG, nominated as a TNPO1 ligand **by docking alone** in a
> **non-peer-reviewed preprint**) was deliberately kept out of it. **An empty dietary track is the honest
> output, not an omission.** No `sarcoma-chemo-interactions` screen was therefore required; had a
> candidate been advanced, it would have been.

### 6.1 Clinical / experimental track

Ranked by what the evidence actually supports tonight, not by mechanistic appeal. **F-bands are
perishable and were verified live this session where stated.**

| # | Candidate | Tier | Driver tag | F-band | **Alkylator axis** | Where it stands tonight |
|---|---|---|---|---|---|---|
| 1 | **p300/CBP inhibition (inobrodib / CCS1477; TT125-802)** | `Clinical-Trial` | `fusion-agnostic` — **checked** | **F3**, see §7 | ⚠ **HAZARD-FLAG, competing signs, ~0.25** (carried from night 20, not re-derived tonight) | The only V3 route with human tolerability numbers. ⚠⚠ **`NCT03568656` ENROLS NO SARCOMA** — a **coverage gap, not a null.** Serious AEs **84/219 = 38.4%**. **`NCT06403436` (TT125-802) re-verified live 2027-01-01: `COMPLETED`, n = 45 actual, last update 2026-07-06** — confirming the 2026-12-25 read |
| 2 | **WEE1 / PKMYT1 inhibition + alkylator** | `Preclinical-Cell` | ⚠ **driver-contingent by construction** — live on **~0.42** (D1+D2), silent on the rest | F3 | **PROTECT by construction** (a chemo-sensitisation pair); **net `UNEXAMINED`**, P(BLUNT) ≤ 0.08 | Unchanged at **0.15** for dependence. ⚠⚠ **Weakened tonight from three directions:** the rise does **not** replicate by a second route (p300-degrader arm: `WEE1` **falls** −0.19/−0.44); the p21 framing fails contrast-by-contrast; and its branch-expression support goes from weak to absent without `TE441T` (Δ +0.4596 → +0.0529). **CRISPR leg is an Ewing-proxy P1 number (`n = 0` CIC CRISPR). Acts on the BULK, not the reservoir** |
| 3 | **EZH2 inhibition as MHC-I priming** (not as cytotoxicity) | `Preclinical-Cell` | `fusion-agnostic` — **checked** | ⚠ **F4 for tazemetostat specifically** — FDA approval of NDA 211723, **all three indications, WITHDRAWN EFFECTIVE 2026-06-22** (Federal Register doc 2026-12367, 91 FR 37120–37121, *"Approval is withdrawn as of June 22, 2026"*, read from the Federal Register API this session — **not** openFDA, which lags it). **No EU marketing authorisation has ever existed** → `[VERIFY]` (EMA site returned an error page) | **UNTOUCHED → PROTECT-direction, LOW (~0.30)** — and **NOT banked**, for the two recorded reasons | A **trade-off, not a win** (§1). ⚠ **PRC2/EZH2 → `SLFN11` is KILLED on the Ewing branch (0.20)** and open only on the CIC branch, where the route to test it is a **verified dead end**. ⚠ **PMID 42599162 argues the SYMPHONY-1 myeloid risk is ON-TARGET, i.e. CLASS-level** — `Mechanistic`, a perspective article, not trial data |
| 4 | **CDK4/6 inhibition** | `Preclinical-Animal` (the interferon bridge) | ⚠ **`CDK4` is NOT driver-robust — UNMEASURED on the CIC branch** | F1 in other diseases, **F3 here** | ⚠⚠ **BLUNT — HAZARD, 0.30.** Substrate loss now **measured** (E2F module −0.80 to −1.65 log2 under ribociclib in 3 Ewing lines) against `CASE-BASELINE.md` §4's "alkylator CR requires cells in S-phase" | ⚠ **Do NOT say "abemaciclib specifically"** — a **class effect**, **one paper**, **the sponsor's own lab**, **STAT1 necessity NOT established**, and **the only alkylator datum is negative** (abemaciclib + cyclophosphamide, no added benefit in PDX). ⚠⚠ **Hazard and interferon-bridge benefit share ONE `RB1` gate, and `RB1` is UNMEASURED in this class** |
| 5 | **Fusion-agnostic FET-directed degrader / ASO** | `Theoretical` — **no published or registered instance exists** | `fusion-agnostic` by construction, **and tonight's check fails that assumption in both directions** | **F5 Concept-only** | **`UNEXAMINED` + a normal-tissue MARROW HAZARD-FLAG ~0.4** | **0.70** that a systemic FET-lowering agent has a dose-limiting normal-tissue liability (blood / germline / metabolic). ⚠ **The routed paper moves that by < 0.02** (§5.1) |
| 6 | **Junction ASO / junction degrader / fusion vaccine; MCL1 "re-arm"** | — | ⚠ **`fusion-confirmed only`** | **F5 / HELD** | **HOLD → `UNEXAMINED`** | **HELD.** Requires a real fusion *and* a resolved junction. Live on ~0.42, silent on the rest. MCL1 additionally cardio-gated and phenotypically argued against (intact apoptotic priming) |
| 7 | **PKMYT1 via `CCNE1`-amplification logic** | — | — | — | `UNTOUCHED` | ⚠⚠ **REMOVED tonight, not ranked: `CCNE1` absolute copy number is 2 in all three CIC-labelled lines, so the branch elevation is REGULATORY and PMID 40169546's logic does NOT transfer by its stated mechanism** (§4.1) |

### 6.1a **Evidence in CIC-DUX4 specifically?** — per entry, because the answer is almost always the same

| # | Candidate | **Evidence in CIC-DUX4 specifically?** | Molecular mechanism (not analogical) |
|---|---|---|---|
| 1 | p300/CBP inhibition | ⚠⚠ **NONE DIRECT.** `NCT03568656` enrols **no sarcoma at all**; `NCT06403436` likewise. The CIC-DUX4 connection is PMID 38275898's claim of **direct fusion–p300 interaction**, which is a mechanism paper, not a treatment datum | Bromodomain inhibition of EP300/CREBBP blocks binding to acetylated lysines on histone H3/H4, collapsing enhancer H3K27 acetylation at loci the fusion recruits p300 to |
| 2 | WEE1 / PKMYT1 inhibition | **PARTIAL — and from ONE laboratory.** PMID 35315355 characterised it in patient-derived CIC-DUX4 specimens, ⚠ **but its own first sentence frames CIC-DUX4 sarcoma as "chemotherapy-insensitive" — the phenotype this baseline is NOT** (`CASE-BASELINE.md` §5a: down-weight sharply). ⚠ **PMIDs 40760094, 31329165 and 35315355 are all one lab — not three providers.** **`n = 0` CIC CRISPR, so every dependency number is Ewing-proxy P1** | WEE1 kinase phosphorylates CDK1 Tyr15, enforcing the G2/M checkpoint; its inhibition forces mitotic entry with unrepaired replication-associated damage |
| 3 | EZH2 inhibition as MHC-I priming | **NONE DIRECT for the MHC-I claim on this branch.** The chromatin evidence is **18 Ewing / `EWSR1::ETS` lines** and its functional half is **two Ewing lines on one night** (`L-V34-HLAB`) → **Ewing / P1.** ⚠ **No CIC-DUX4 line has histone ChIP-seq in ENCODE**, and night 8 verified that repressive-mark chromatin outside `GSE248040`/`GSE248117` does not exist | EZH2 SET-domain inhibition blocks H3K27me3 deposition by PRC2, de-repressing PRC2-marked promoters — ⚠ **which on the D1 branch may be the wrong layer entirely, since class-I promoters there look competent (§1.2)** |
| 4 | CDK4/6 inhibition | ⚠⚠ **NONE — and worse than none: `CDK4` is UNMEASURED on the CIC branch.** The interferon bridge is **one paper, in Ewing, from the sponsor's own lab** (PMID 30131386) → **Ewing / P1** | CDK4/6 inhibition prevents RB1 phosphorylation, holding E2F sequestered and arresting in G1; the interferon arm is proposed to run through de-repression of endogenous retroviral elements → ⚠ **RB1-dependent, and `RB1` is UNMEASURED here** |
| 5 | FET-directed degrader / ASO | ⚠⚠ **NONE, and no instance exists to have evidence about.** This tumour has **no confirmed EWSR1 fusion and none has been reported.** FET dependence here is `UNEXAMINED` for D4 and `UNSUPPORTED` by one named query for D1 | Targeted degradation or knockdown of FET-family protein; ⚠ **a ligand aimed at the RRM–RGG (EWSR1 residues 361–447) or the NLS/TNPO1 interface (639–656) would hit only WILD-TYPE protein in a fusion that breaks before the RRM — the wrong selectivity** |
| 6 | Junction ASO / degrader / vaccine; MCL1 | **N/A by construction — they REQUIRE the fusion**, which is unconfirmed. Live on **~0.42**, silent on the rest | Junction-spanning antisense or a degrader recruiting an E3 to the chimeric protein; MCL1 inhibition to re-arm a DUX4-driven apoptotic program |

⚠⚠ **The honest summary of this column: `None direct` for every fusion-agnostic route, `one laboratory`
for the one partial exception, and `N/A` for everything that needs the fusion. That is the state of this
vector and it has not changed tonight.**

⚠ **Rows 1, 3 and 4's alkylator-axis calls are CARRIED from night 20 and were NOT re-derived tonight.**
They are stated as carried, per the rule that an *a priori* expectation is not an examination. Row 4's is
the one that **was** strengthened tonight, and it was strengthened in the **hazard** direction.

### 6.2 ✅ All four specialists landed. Differentiation in §9, Epigenetic in §10, the citation audit in §16

---

## 7. The p300/CBP feasibility band, re-read

**The feasibility datum is not the adverse-event table. It is the 36 dose and schedule arms.**
`NCT03568656` ran **36 dose and schedule arms across Parts A–H** — once daily, twice weekly, 3-on/4-off,
4-on/3-off, 5-on/2-off, 10-on/4-off, BD, **two formulations** — in a single PHASE1/2 study of **n = 219**,
`COMPLETED` 2025-07-06, results first posted 2026-09-25. ⭐ **That is a programme searching HARD for a
therapeutic window, and a programme that has to search that hard has not found a comfortable one.**

**My band call: F3 — in development, no route here — and it STAYS at F3, with the reason changed.**
`protocol-v5.md` §7 carried the arm at F3 on "results pending". **That framing is now closed**: results
are posted and tolerability is a real number (**serious AEs 84/219 = 38.4%**; monotherapy 63/153 = 41.2%,
combination 21/66 = 31.8%). **The band does not improve**, because:

1. ⚠⚠ **`NCT03568656` enrols NO SARCOMA.** "Sarcoma" appears **zero** times in its 3,481-character
   eligibility text; its one "soft tissue" mention is a RECIST phrase about mCRPC; no arm group mentions
   sarcoma. **A COVERAGE GAP, NOT A NULL — and not evidence about p300/CBP inhibition in round-cell
   sarcoma in either direction.** Identical in shape to `NCT05275426`.
2. **The 36-arm schedule search is itself the negative feasibility signal**, and it is the one datum here
   that is about *feasibility* rather than about *biology*.
3. **`NCT06403436` (TT125-802) is `COMPLETED`** (re-verified live 2027-01-01, n = 45 actual, last update
   2026-07-06) — a completed phase 1 with no posted result reaching this disease is not an access route.

⚠⚠ **Three things I do NOT use, each for a stated reason.** **The all-cause death figure (174/219) is NOT
a safety signal** — all-cause mortality over up to **363 weeks (~7 years)** in metastatic prostate, breast
and lung cancer, not treatment-attributed, and as expected for that population and window. **The 97.7%
"other AE" rate is an artefact of a posted `frequencyThreshold` of 0%.** **Efficacy was deliberately not
extracted** — the secondary endpoints are PSA and circulating-tumour-cell response in mCRPC, which have no
analogue here. ⚠ **No comparator arm, no limitations text posted, and the record itself discloses
`certainAgreement.piSponsorEmployee = true`.**

**Confidence 0.80 in the F3 call.** ⚠ **The band is PERISHABLE and must be re-verified before any external
use.** Honest clinical status: **experimental, not approved for any sarcoma, and never tested in one.**
**Revisit when:** any p300/CBP-inhibitor trial opens a sarcoma or round-cell cohort, or when a publication
from `NCT03568656` reports schedule-specific tolerability. **Not medical advice.**

---

## 8. Forward hypotheses

> Tagged `Theoretical` / `Mechanistic`, never dressed as evidence. **Every falsifier below names (a) a
> MAGNITUDE and (b) a CONFOUNDER it must survive, per `ADR-0040`** — and names the verdict a non-firing
> result pre-commits to, which is the clause `ADR-0040` added and which my own Sim 58 criteria lacked.

### `[FH-N22.1]` — `TE441T`'s upward offset is PROLIFERATION RATE, not disease label
**Statement.** The systematic elevation of `TE441T` above the other two CIC-labelled lines across
cell-cycle, chromatin and metabolic panels (HIGH in **63 of 91** genes, **9 of 11** cell-cycle, **6 of 6**
VDR-axis) is produced by a faster doubling time or culture history, **not** by it being a different
disease. `Mechanistic`. **Prior 0.70** (i.e. 0.30 that the label explains it — the same 0.30 as the
standing label-error confidence, which is not a coincidence and is stated as a dependency, not as
independent support).
**Falsifier.** Regress each line's panel-wise offset on its DepMap-recorded doubling time / growth rate.
**MAGNITUDE:** proliferation rate must explain **≥ 50%** of the variance in the per-gene offset, and the
residual offset in the cell-cycle panel must fall below **0.50 log2** — the same T1 this lane used all
night. **CONFOUNDER it must survive:** the **retinoid/VDR panels are NOT proliferation genes**, so a
proliferation explanation that also accounts for the **6 of 6** VDR-axis offset is explaining too much —
the hypothesis must show the VDR offset is *separately* attributable (e.g. to lineage) or concede that
proliferation is not the whole story. **Pre-committed verdict if it does not fire: `NOT CLOSED`, not
"the label explains it."**
**Why it matters.** It is the difference between "a possibly-mislabelled line" and "a line that is
systematically unlike its branch-mates for a mundane reason." ⚠ **It is also cheap and needs no fetch.**

### `[FH-N22.2]` — the `WEE1` rise is a KNOCKDOWN-SPECIFIC artefact, not a fusion-loss response
**Statement.** `WEE1`'s rise on CIC-DUX4 knockdown reflects the **siRNA/shRNA perturbation itself**
(transfection stress, interferon response, or off-target replication stress) rather than loss of fusion
activity. `Mechanistic`. **Prior 0.35**, raised from nothing tonight because the rise **failed to
replicate in the p300-degrader arm**, which removes fusion *activity* by a different route and in which
`WEE1` **falls** (−0.19, −0.44).
**Falsifier.** Test the rise in a **non-oligonucleotide** fusion-loss route — degron, dTAG, or
CRISPRi — in a CIC-branch line. **MAGNITUDE:** `WEE1` must rise **≥ +0.60 log2** (the within-phase bar
Sim 61 declared), in **≥ 3 replicates**, in **≥ 2 lines**. **CONFOUNDER it must survive:** the arrest
confound — the comparison must be **within cell-cycle phase**, because an unrelated-route arrest lowers
`WEE1` in 7 of 7 arms, so a rise measured across a shifting phase distribution is uninterpretable. ⚠ **And
it must survive V2's Sim 57 constraint: no transcript-level E2F adjustment can do this work**, so the
phase resolution has to be physical (sorting or nascent-RNA labelling), not statistical.
**Pre-committed verdict if it does not fire: `INDETERMINATE`, NOT "the rise is a real fusion-loss
response."**
⚠ **This hypothesis runs AGAINST my own night-20 row**, which is why it is here.

### `[FH-N22.3]` — `CONFLICT-2` is SCHEDULE-dependent, not a flat antagonism
**Statement.** p300/CBP inhibition and retinoid differentiation antagonise when **concurrent** (RAR/RXR
needs p300/CBP as an obligate coactivator) but may cooperate **sequentially**, because p300/CBP inhibition
first collapses the fusion-driven transcriptional programme and a retinoid applied *after* acts on a cell
whose repressive state has already been lifted. `Theoretical`. **Prior 0.25.**
**Falsifier.** A concurrent-vs-sequential schedule comparison in any tumour type with an intact RAR/RXR
apparatus. **MAGNITUDE:** the sequential schedule must produce a differentiation-marker induction
**≥ 2-fold greater** than concurrent at matched total exposure. **CONFOUNDER it must survive:**
**cumulative exposure and arrest** — a sequential schedule delivers drug over a longer window and imposes
more arrest, so the comparison must be at **matched AUC** and with an **arrest readout independent of the
differentiation markers**, or the difference is schedule-confounded rather than mechanism-driven.
**Pre-committed verdict if it does not fire: antagonism remains `NOT REFUTED`, which is where
`L-D1-RETINOID-ANTAGONISM` already sits at 0.70.**
⚠⚠ **It must not be read as a rescue of either sub-track.** Tonight's finding is that `CONFLICT-2`
**survives the `TE441T` drop and arguably strengthens** (§2.6). This hypothesis is a way to *test* the
conflict, not a way out of it.
⚠ **Note against it before anyone runs it:** night 21 found **leg 4 of `S-A3` (PMID 32109375) is the
mechanism of COOPERATION in a sequential schedule** — so "sequential cooperates" is a pattern this project
has already seen once and should be suspicious of generalising.

### `[FH-N22.4]` — the class-I deficit on the D1 branch is POST-TRANSCRIPTIONAL, not transcriptional
**Statement.** The `NLRC5` → `HLA-B` dissociation (Sim 44: `NLRC5` **+2.6050**, `HLA-B` **+0.0379**) is
not saturation and not a chromatin problem but a **peptide-loading or trafficking** limit — i.e. the
surface deficit is downstream of transcript abundance entirely. `Mechanistic`. **Prior 0.30.**
**Falsifier.** Surface HLA class-I **flow cytometry** (W6/32) with and without fusion knockdown in a
CIC-branch line, against matched transcript. **MAGNITUDE:** surface MFI must rise **< 1.3-fold** while
`HLA-B` transcript is flat and `NLRC5` rises > 2 log2. **CONFOUNDER it must survive:** ⚠ **SATURATION,
which is unexcluded and is the rival explanation** — `HLA-B` starts at **10.30** on an array whose observed
maximum is **14.63**, so the arm must include a **positive control that demonstrably raises `HLA-B` above
10.30** (interferon-γ), or a flat result means the assay ceiling, not biology.
**Pre-committed verdict if it does not fire: `NOT CLOSED` for the post-transcriptional hypothesis, and
it does NOT thereby support the transcriptional one.**
⚠⚠ **The blocker is the one every lane has named for twenty nights: NO protein-level class-I measurement
exists on this branch.** This is a design, not a result, and it cannot be run on public data.

---

## 9. ⭐⭐ Differentiation — `CONFLICT-2` HAS a published empirical test, and "obligate coactivator" is RETIRED

**Two corrections to standing V3 framing, both from the Differentiation specialist, both material.**

### 9.1 ⭐⭐ The empirical test EXISTS, and earlier nights missed it for a findable reason

**`protocol-v5.md` §4, this lane's mandate and several nights of V3 text have all carried `CONFLICT-2` as
an INFERENCE from coactivator obligacy, with no empirical test.** There is one.

**Confirming — PMID 38137472** (*Biomedicines* 2023, **full text read this session**): SH-SY5Y
neuroblastoma, **1 µM retinoic acid ± 15 µM C646** (a p300 HAT-domain inhibitor). **C646 lowered
H3ac/H3K14ac and "almost blocked" RA-induced neurite differentiation and the Tuj1/MAP2 rise.**
**PMID 29235036** is a second SH-SY5Y RA + C646 report — ⚠ **not independent of 38137472's system**, and
the direction of effect is not stated in the passages read.

⚠⚠ **Counter-data, found by the same completed scan and reported rather than suppressed.**
**PMID 39267787** (*Theranostics* 2024, **full text read**): in liver cancer cells, **2 µM ATRA + 1 µM
A-485 was COOPERATIVE, not antagonistic.** ⚠ **But the readout is repression of `TRIM71` and
proliferation, not differentiation, and the retinoid acts as a REPRESSOR at that locus** — so it is a
different question, not a contradiction. **PMID 27001426**: C646 had **no effect** on RAR-agonist-induced
Scx nuclear localisation in tendon stem cells — ⚠ also not a differentiation test, since that agonist
*preserves* the stem phenotype.

⭐ **Why four nights of searching missed this, and the lesson generalises: PMID 38137472's ABSTRACT says
"specific inhibition of HATs" and NEVER NAMES C646.** An abstract-level search structurally cannot find
it. ⚠⚠ **So night 20's "no pharmacological test found" was a true statement about an abstract-level
search and a false impression about the world** — exactly the ADR-0026 distinction, and a worked instance
of why it is phrased as a claim about the search.

### 9.2 ⚠⚠ "OBLIGATE coactivator" is RETIRED. The supported claim is "p300/CBP-dependent at most targets"

**The genetic tests show the dependence is PARALOG- and CONTEXT-specific**, which the word "obligate"
asserts it is not: **p300 but NOT CBP** in F9 cells (PMIDs 9607768, 10475063); **CBP for `Stra8`, with
p300 knockdown ENHANCING it** (PMID 23785470); **PCAF for ATRA granulocytic differentiation**
(PMID 28053092).

⚠⚠ **This is a correction to wording this lane's own mandate and `protocol-v5.md` §4 both carry, and it
must be corrected FORWARD, never in place** (ADR-0039 for retained files; `protocol-v5.md` is the current
catalog and is user-gated for promotion either way). **The replacement wording: RAR/RXR output is
p300/CBP-DEPENDENT AT MOST TARGETS, with the responsible paralog context-specific and, in this tumour,
UNKNOWN.**

⭐ **And that opens a design it also closes the easy version of:** if the dependence is paralog-specific, a
**paralog-sparing** p300/CBP agent could in principle lower fusion-driven output while preserving RA-target
output. **`P-f`, new tonight, at 0.20.** ⚠ **There is no paralog-selective agent and no bromodomain-mode ×
retinoid test at all**, so this is `Theoretical` and `F5 Concept-only`.

### 9.3 Calibration, moved only where the evidence moved

| Proposition | night 20 | **night 22** |
|---|---|---|
| P-a — RAR/RXR output needs p300/CBP at a typical RA target | 0.80 | **0.80** (unchanged) |
| P-b — an inhibitor attenuates a retinoid's differentiation effect, **now scoped to that readout** | 0.55 | **0.62** |
| P-c — neutral | 0.30 | **0.26** |
| P-d — convergent | 0.15 | **0.12** |
| P-e — retinoid adds independent benefit on top of p300/CBP inhibition | 0.10 | **0.10** (unchanged) |
| **P-f — paralog-sparing design preserves RA-target output while CIC::DUX4 activity falls** | — | **0.20, NEW** |
| **`L-D1-RETINOID-ANTAGONISM`** | 0.70 | **0.70 — UNCHANGED**, because that row is about **receptor PRESENCE**, which §2.6 independently confirmed survives the `TE441T` drop |

⚠ **Named searches (ADR-0026).** PubMed q1a–q1d and q2a–q2i (**503 unique records, 262 co-mentioning
p300/CBP and a retinoid**); Europe PMC E1–E4; a **full-text** scan of 347 open-access candidates for a
named inhibitor within 300 characters of a retinoid term. ⚠⚠ **The scan is INCOMPLETE: 64 of 347 Europe
PMC fetches failed with HTTP 500, so ~18% of candidates were NOT scanned.** **Not found: no p300/CBP
inhibitor × retinoid test in ANY sarcoma, round-cell or CIC model**, and none with a bromodomain-mode or
paralog-selective agent. **Non-open-access full text, patents and conference abstracts were not searched.**

### 9.4 ⭐ A cross-connection to this lane's own data that nobody engineered

**PMID 38137472 also shows RIP140/`NRIP1` overexpression LOWERS RA-target expression — and Sim 40 found
`NRIP1` at +5.3689 on the CIC branch** (Δ vs Ewing; **re-verified tonight and label-robust: +5.3689 →
+5.2986, move −0.0703**). ⚠⚠ **So the branch this phenotype may sit on carries a >5-log₂ elevation of a
corepressor that the one confirming paper shows suppresses retinoid output.** **That is a second,
independent reason a retinoid route may underperform on the D1 branch — and it is mechanistically
separate from `CONFLICT-2`, which is about the coactivator.** `Mechanistic`, confidence **0.45** that this
transfers (one paper, neuroblastoma, overexpression not endogenous level). ⚠ **`NRIP1`'s elevation is an
expression figure in 3 lines / 2 patients; its FUNCTION on this branch is `UNEXAMINED`.**

### 9.5 Does any route escape `CONFLICT-2` by construction? **No — confidence 0.70**

**Escape comes only from changing the ENDPOINT, not from changing the drug.**

| Route | Escapes? | Why |
|---|---|---|
| **HDAC inhibition** | ⚠ **No, for differentiation** | Has real Ewing anchors (PMIDs 34654445, 29397557) but **its differentiation arm is itself p300-dependent** (PMID 40633623). Its **replication-stress** arm escapes — ⚠ **but that arm is CYTOTOXIC, not differentiating**, i.e. a different goal |
| **LSD1 / KDM1A inhibition** | **No, and it is weaker than expected** | **Catalytic inhibitors are ineffective** (PMID 31207107) and the in-vivo seclidemstat result showed **no differentiation change** (PMID 34453478). ⚠ **LSD1 + ATRA synergy works BY RECRUITING p300** (PMID 41279630, ⚠ **PREPRINT, NOT PEER REVIEWED**) — i.e. it runs *through* the conflict. **LSD1 × CIC-DUX4 is `UNSUPPORTED`.** `NCT03600649` is **UNKNOWN**, last update 2023-11-21 |
| **BAF / SWI-SNF modulation** | **No** | **No drug**, and BAF × CIC-DUX4 is `UNSUPPORTED` |
| **Fusion disruptors** (mithramycin, trabectedin family) | **Only by removing the fusion** | ⚠ **And the CIC analogue of "remove the fusion" IS the p300/CBP inhibitor** — so this is not an escape, it is the same route |
| **ERK/DUSP6; p53 → p21** | **Yes — but the endpoint changes** | Their endpoint is **apoptosis or arrest, not differentiation** |
| **BETi + retinoid** | ⚠ **Sidesteps, does not escape** | A **reader-not-writer** approach (PMIDs 29699387, 34729395) that avoids the acetyltransferase but **does not escape the receptor** |

### 9.6 ⭐⭐ The out-of-cycle risk, examined DIRECTLY — and there is an in-vivo IFOSFAMIDE datum

**The risk I briefed the specialist to examine rather than assume: alkylator killing requires S-phase fork
collision and Fanconi-pathway interstrand-crosslink repair, so a differentiation agent that drives cells
OUT OF CYCLE could protect them.** It was examined, not assumed.

- **For protection:** PMIDs **31455775**, **17256134**, **24416428**, plus the reversible-arrest-then-release
  data.
- **Against protection:** PMIDs **39518006** and ⭐⭐ **41463266 — the ONLY in-vivo ifosfamide datum
  anywhere in this lane: romidepsin + IE gave SMALLER tumours than IE alone.** That is a
  **chemo-SENSITISATION** result on the exact alkylator axis this phenotype is defined by.
  ⚠ **Bounds before anyone runs with it: it is `Preclinical-Animal`, romidepsin is a class-I HDAC
  inhibitor and not a differentiation agent per se, the model is not stated here as CIC-branch, and this
  is ONE study.** ⚠ **It does NOT license a combination claim and it is not a sequencing statement for
  anybody.**
- ⭐ **A discriminator hypothesis the specialist proposes at 0.40, and it is the useful shape:** the SIGN
  of an exit agent's effect on alkylator killing tracks **the arrested cell's DNA-repair and checkpoint
  capacity**, not the **depth** of arrest. **That reframes "does arrest protect?" from a yes/no into a
  measurable property** — and it is testable.

### 9.7 Alkylator axis — differentiation track

| Candidate | Call | Note |
|---|---|---|
| **Retinoid / rexinoid** | ⚠ **HAZARD: BLUNT 0.30 / PROTECT 0.20 / no net effect 0.50** (unchanged) | Reported as a hazard despite the modal outcome being "no net effect", because a blunting lead is reported as a hazard on its hazard, not on its mode |
| **p300/CBP inhibitor** | ⚠ **HAZARD, competing signs: 0.30 BLUNT / 0.40 neutral / 0.30 PROTECT** | ⭐ **Its own endpoint is arrest/senescence, so the concern is NOT retinoid-specific** — it attaches to the agent, not to the combination |
| **Class-I HDAC inhibition** | **PROTECT (SENSITISE sub-case): 0.15 BLUNT / 0.45 neutral / 0.40 PROTECT** | On **Ewing P1** evidence, `fusion-confirmed only`; ⚠ **the CIC branch is `UNEXAMINED`.** This is the call PMID 41463266 moved |
| **LSD1i · BAF · BETi + retinoid · fusion disruptors · vitamin D** | ⚠ **`UNEXAMINED`** | **A coverage state, not `UNTOUCHED`, and kept strictly separate from `UNSUPPORTED`** |

### 9.8 The three cheap reads — none has a concrete handle, said plainly

- **PMID 43260318** — ⚠ **the "EWSR1 inhibitor" is a VENDOR CATALOGUE COMPOUND (MedChemExpress
  HY-154979) with an unverified target**, n = 6 per group; the only genetic loss of function is an siRNA
  in LX-2 cells. **Converges with the PROTAC/ASO specialist's independent read (§5.1) — two specialists,
  same conclusion, reached separately.**
- **`PPR1405907`** — ⚠ **PREPRINT, NOT PEER REVIEWED.** Enhanced-sampling MD on the FUS RRM/RGG2 + U1
  snRNA interface. ⚠ **A region FET fusions do not retain** — the specialist flags that last point as
  **its own inference, `[no direct citation]`.** `Theoretical`/`Mechanistic`.
- **`PPR1406001`** — ⚠ **PREPRINT, NOT PEER REVIEWED.** ALS NLS mutations by MD and random forest; **the
  PY-NLS is absent in FET fusions** (again the specialist's own inference). ⚠ **Its EGCG docking hit is a
  FREQUENT-HITTER-class result and supports no EGCG claim** — independently the same call the PROTAC/ASO
  specialist made. **Kept out of the dietary track.** `Theoretical`/`Mechanistic`.

### 9.9 Live registry checks by this specialist (ClinicalTrials.gov API v2, 2027-01-01)

| NCT | Status | Last update |
|---|---|---|
| `NCT07355855` (ATRA + VAC) | **RECRUITING** | 2026-11-27 — ⚠ **RMS only** |
| `NCT06528769` (ATRA + cemiplimab) | **RECRUITING** | 2026-10-01 — LMS/sarcoma |
| `NCT04068597` (inobrodib) | **RECRUITING** | 2026-12-28 — ⚠ **haematology only** |
| `NCT04308330` (vorinostat + chemotherapy) | **RECRUITING** | 2026-04-15 — **includes Ewing** |
| `NCT06820957` | **TERMINATED**, `whyStopped` "Drug supply issues" | **2026-10-05** — ⚠ confirming the orchestrator's date correction, independently |

⚠⚠ **Note what the first three have in common: ATRA trials in sarcoma exist but are in RMS or LMS, and
the inobrodib trial that is recruiting is haematology only. `NCT04308330` is the only recruiting study
here that includes this tumour's family at all, and it is an HDACi, not a differentiation agent.**

---

## 10. Epigenetic therapy — the band, the spike-in search, and a THREE-WAY F-BAND DISAGREEMENT

### 10.1 ⚠⚠ The p300/CBP band is recorded at THREE DIFFERENT VALUES in three documents

**This is a bookkeeping defect the specialist found and it needs reconciling by somebody with authority
over all three files — I am naming it, not resolving it.**

| Document | Band |
|---|---|
| `protocol-v5.md` §7 | **F3** |
| `translational-feasibility-layer.md` | **F2** |
| `leads-register.md` + night 20 | **F4** |

**The specialist's reading, which I adopt: F3.** ⚠ **F2 is a molecule-level band for MYELOMA** — the
phase 3 is `NCT07772024`, **multiple myeloma only**. ⚠⚠ **F4 MISUSES THE SCALE: the layer defines F4 as
halted or withdrawn, and the inobrodib programme is in PHASE 3.** **The substantive fact is unchanged
under all three labels — there is no sarcoma access route — but three documents carrying three bands for
one molecule is exactly the kind of drift `findings-ranking.md` exists to prevent.**
**Confidence 0.95 that no registered access route exists; 0.70 that F3 rather than F4 is the right
label.**

### 10.2 ⭐ My 36-arm reading is PARTLY WRONG, and the specialist corrected it

**I briefed the specialist that "36 dose and schedule arms" is the feasibility datum. It checked the
registry record and the honest figure is: 36 REPORTING GROUPS against 8 REGISTERED ARMS.**
⚠⚠ **Dose escalation alone produces many groups, so "36 schedules" overstates it.** **What escalation
does NOT explain is the mix of schedules and the "Modified Formulation"** — and ⚠ **all the larger
cohorts (Parts B1, E1, E2) use ONE schedule: 4-on/3-off, twice daily.** **So the "searching hard for a
window" reading survives in weakened form: the programme tried many schedules early and then settled on
one.** I am correcting my §7 reading forward rather than deleting it.

**What does move the band's outlook, and it is a direction rather than a band change:** the programme is
**expanding in haematology** (`NCT07772024`, `NCT07096778`, `NCT04068597`) while **the solid-tumour study
completed with NO registered successor.** **That lowers the estimate that a sarcoma route opens within a
year to 0.25.** ⚠ **Feasibility is an ACCESS axis — the posted results change RISK, not ACCESS**, which
is why the band itself does not move.

⭐ **Also found: `NCT04575766` (FT-7051, mCRPC) is TERMINATED, `whyStopped` "Sponsor Decision."**
⚠ **FT-7051's mechanism class is `[VERIFY]` — the registry names only the code.** A second p300/CBP-class
solid-tumour programme stopping is a feasibility datum in the same direction.

⭐ **The specialist's own descriptive read of the posted AE table**, offered with its confounds stated
(monotherapy groups only; group title decides schedule class; **n = 24 vs 129**; **confounded by dose and
era**): **overall serious-AE rate is IDENTICAL across schedule classes — 41.7% continuous vs 41.1%
intermittent — but serious HAEMATOLOGIC events are 5/24 continuous vs 3/129 intermittent.**
⚠⚠ **Descriptive, post-hoc, small-n, confounded. It is a hypothesis generator (`[FH-N22.6]` below), not
a finding.** **The all-cause death figure was not quoted as a safety signal.**

**Efficacy, context only and NOT attributed as a sarcoma failure: 3 responders in 219, median rPFS
1.9–3.6 months, in non-sarcoma tumours.**

### 10.3 The spike-in / ChIP-Rx search — ANSWERED, and the answer is split by disease

**Phrased as a claim about the search, never about the world (ADR-0026): in the GEO series reached —
YES for Ewing sarcoma; NONE FOUND for CIC-DUX4, DSRCT or BCOR-altered sarcoma.**

**Spike-in H3K27ac with a fusion-depletion contrast — Ewing only:**

| Series | Arm | Spike-in evidence |
|---|---|---|
| `GSE144651` / `GSE144688` | A673 EWS/FLI shRNA knockdown | declares spike-in normalisation ⚠ **but not the species → `[VERIFY]`** |
| **`GSE268941`** | TTC-466 EWS::ERG knockdown | ⭐ **E. coli spike-in with DESeq2 median-ratio scaling — the cleanest of the set** |
| `GSE302426` | A673 EWSFLI-AID **degron** | ⚠⚠ **evidence is FILE NAMES ONLY** (`…drosophila_spikein_downsampled.bw`); the processing text is **silent** → `[VERIFY]` |
| `GSE243171` | TC-32 siFLI1 | ⚠ **aligns reads to dm6, which is NOT the same as spike-in normalisation** — correctly excluded |
| `GSE165783` | — | ⚠ states Drosophila spike-in was used for everything **EXCEPT H3K27ac** |

**CIC and DSRCT series carry NO spike-in token on any metadata line** — `GSE248040`, `GSE248117`,
`GSE241370`, `GSE151380`, `GSE212977`, `GSE248842` all read. ⭐ **And the paper behind `GSE248040`
(PMID 38275898) uses CPM-normalised bigwigs with ZERO spike-in mentions in its full text — which
independently confirms Sim 55's method finding and retires night 20 §8 item 4 for a second reason.**
⭐ **The same full text also has ZERO mentions of BRD4, EZH2 and CDK4, independently confirming this
lane's carried misattribution correction.**

**Sources searched, named:** **GEO** — 6 queries, **137 disease-relevant series**, sample-level metadata
read for **135** (the other two are zero-sample SuperSeries); **ENCODE** — the A673 and SK-N-MC H3K27ac
experiments have **empty `spikeins_used`**; **ArrayExpress/BioStudies** — 13 terms, 26 native records,
**none a histone ChIP in this family**; and one paper's full text.
⚠ **What was NOT done: no bigwig was opened, no read was counted, and no paper's methods were read except
that one.** **Next unsearched: the methods text of the remaining CIC/DSRCT papers, then bioRxiv/medRxiv,
then SRA/BioSample attributes and `RAW.tar` READMEs, then ChIP-Atlas / Cistrome.**

⚠⚠ **The design consequence, and it is the honest limit: the Ewing contrasts are a P1 CALIBRATION PROXY
for the normalisation offset, NOT CIC-DUX4 data.** They can tell us how large a CPM-induced offset is in
a comparable experiment; **they cannot tell us what the CIC-branch class-I answer is.** **Night 20 §8
item 4 stays RETIRED.** **I quote no Sim 55 class-I number anywhere in this file.**

### 10.4 ⭐ A new EZH2i × alkylator datum, and it points the unexpected way

**PMID 33089597 — EPZ011989 + cyclophosphamide in SIX rhabdoid xenograft models — reported NO
ANTAGONISM, with a minority of combinations improved.** ⚠⚠ **Transfer confidence 0.30: rhabdoid tumour is
EZH2-DEPENDENT and Ewing/round-cell lines are NOT** (`L-V3-PRC2dep`: 0/27 lines EZH2-dependent, mean gene
effect +0.010 vs pan-cancer −0.088), **so the one disease where this was tested is the one where the drug
works for a reason that does not apply here.** ⚠ **The specialist says plainly it did not establish why
this record was absent from night 20's four L1 records.** `Preclinical-Animal`.

⭐ **Why it matters anyway: it is the first datum on EZH2i × an OXAZAPHOSPHORINE**, and it points toward
**not-blunting** — which is the direction this lane's standing `UNTOUCHED` call assumed without evidence.
**An assumption replaced by a weak measurement is an improvement even when the measurement agrees.**

### 10.5 ⚠⚠ The standing V3 alkylator call is WEAKER than my brief stated, and the specialist said so

| Candidate | Call | Note |
|---|---|---|
| **p300/CBP inhibitor** | ⚠ **HAZARD-CANDIDATE (0.30), NOT established — and this is NEW tonight** | **The route is DELIVERED DOSE, through MYELOSUPPRESSION OVERLAP with the VDC/IE backbone** — not a cell-autonomous mechanism. Derived from §10.2's schedule-sensitive serious haematologic events. ⚠ **No p300/CBPi × cytotoxic arm exists anywhere**, so this is mechanism-level inference. **The cell-autonomous interaction is `UNSUPPORTED`.** ⭐ **The specialist flags that V2 may be the right lane for the haematologic question** — I agree and have not claimed it |
| **EZH2i** | **`UNSUPPORTED` for this phenotype** (not `UNTOUCHED`) | §10.4. The PRC2→`SLFN11` PROTECT route is **killed on Ewing** and **open but unmeasured on D1**. **The class-level myeloid hazard (0.45) stands separately** (PMID 42599162, `Mechanistic`) |
| **BET inhibitor** | **`UNSUPPORTED`** | Carried from night 20, **not re-run** |
| **HDAC inhibitor** | ⚠ **DIRECTION-CONFLICTED: PROTECT 0.40 if given WITH the backbone, BLUNT 0.30 if given FIRST** | Carried from night 20 and **explicitly NOT `UNTOUCHED`.** ⭐ Converges with §9.6's romidepsin + IE in-vivo result, which is the "given with" case |
| **DNMT inhibitor** | **`UNEXAMINED`** | — |
| **EWSR1 / FET-directed agents** | **`UNEXAMINED`** | — |
| **NK-ligand re-routing** | **UNTOUCHED for the cytotoxic arm only (0.70)** | Scoped deliberately narrowly |
| **IFN-γ input** | ⚠ **HAZARD, unresolved** | Carried |
| **Dietary candidates** | **none advanced** → `sarcoma-chemo-interactions` not invoked | Stated, not assumed |

⚠⚠ **The specialist's own summary of the standing call, which I adopt and which contradicts my brief:**
***"weaker than briefed. The one PROTECT exception is dead on Ewing, and 'UNTOUCHED' was a COVERAGE STATE
rather than an evidenced absence for any drug class."*** **That is the correct reading and it means
`findings-ranking.md`'s "V3's epigenetic track → UNTOUCHED, with one PROTECT exception" overstates what
was ever measured.** I propose correcting it forward (§12).

### 10.6 Two more forward hypotheses from this specialist

**`[FH-N22.5]`** — **the spike-calibrated Ewing H3K27ac fall on fusion depletion is ≥ 20% and the CPM
rendering under-reports it by ≥ 2-fold.** **MAGNITUDE:** both numbers named. **CONFOUNDER it must
survive:** spike-ratio variance **and** the fusion-depletion arrest confound. ⚠ **It needs SRA READS —
the deposited bigwigs are ALREADY spike-scaled**, so the comparison cannot be made from the processed
files. **Non-firing verdict: `NOT CLOSED`.**

**`[FH-N22.6]`** — **p300/CBP-inhibitor haematologic toxicity is ON-TARGET and SCHEDULE-DEPENDENT, with a
continuous:intermittent ratio of ≥ 3 after adjustment.** **MAGNITUDE:** ≥ 3-fold. **CONFOUNDER it must
survive:** baseline marrow reserve **and** dose/Part confounding — **which are exactly the confounds that
make §10.2's 5/24-vs-3/129 a hypothesis and not a result.**

⚠ **The specialist's third (`FH-N22.3`, fusion depletion leaves Ewing class-I promoter H3K27ac unchanged,
< 0.20 log₂ at ≥ 4 of 6, surviving interferon tone) carries an explicit instruction I endorse: it must
NOT reuse any Sim 55 class-I number.**

---

## 11. What I could NOT establish

1. ⚠⚠ **Which label for `TE441T` is right.** This night measured the *consequence* of the disagreement,
   never its resolution. **ATCC and DSMZ were not queried** for `IB120` (night 21 §9 item 9's open half)
   and no molecular re-call of `TE441T` was sought beyond night 21's zero-hit PubMed query. Confidence
   that DepMap holds the wrong label is **0.35, unchanged by anything tonight.**
2. ⚠⚠ **Whether Sim 28's `TE441T`-ONLY GDSC2 drug-response figures should be retracted, relabelled or
   left.** They are **wholly label-contingent by construction** and **no sensitivity pass can rescue
   them** — "without" is the empty set. **This needs a decision, not a computation, and it is V3's own
   row.** It is the sharpest unaddressed consequence of the label conflict in the repository.
3. **`RB1` status in this tumour class — still UNMEASURED, and still owned by nobody.** Surfaced for a
   **third** night from a third direction (night 21 §4.2, night 20 §8 item 12, and tonight's row 4 hazard).
   **Hazard and interferon-bridge benefit share that one gate and there is no configuration yielding the
   bridge without the hazard.** I took the measurability question no further than naming it: ⚠ it is a
   `biomarker-voi-stratification.md` item, it did not fit inside this lane's budget after priorities 1 and
   2, and I am **not** recording an *a priori* expectation as an examination. **`UNEXAMINED`.**
4. **Whether the arrest confound is separable in magnitude.** `K-61-W1` is `INDETERMINATE`, its
   negative-control gate **failed on `ETV4`** (arrest arms predict 57% of its fall against a 25% bar), and
   V2's Sim 57 implies the **magnitude is structurally unidentifiable from transcript-level scaling.**
   Only the **sign** survives. **The next unsearched source is named: LINCS L1000 `sig_info`/`cell_info`
   (`GSE92742`)**, then `GSE165729`, then the `GSE248040` bigWigs at the `WEE1` locus.
5. **`p16` FUNCTION on this branch.** `CDKN2A` transcript is detected in 14/14 CIC-DUX4 biopsies, but
   ⚠ **the "floor" it was tested against is the array's own 10th percentile, not a calibrated detection
   limit**, and **detection is not function** — nothing about deletion of the second allele, methylation,
   or p16 protein. **Partly closed at best.**
6. **Protein-level anything.** No class-I surface measurement, no p21 protein, no viability, no
   cell-cycle readout exists in any arm this lane touched. **Every number in this summary is transcript,
   chromatin or copy number.** `K1` — immune-infiltrate / immune-engagement data on the index phenotype —
   is **unresolved for a TWENTY-FIRST consecutive night**, and nothing tonight touches it.
7. **EMA status for tazemetostat was not re-verified** — the EMA surface returned an error page, so
   *"no EU marketing authorisation has ever existed"* is **carried, `[VERIFY]`**. The FDA withdrawal
   **was** verified live against the Federal Register API this session.
8. **The gnomAD release behind the FET LOEUF values was not pinned** → `[VERIFY]`. Exact EWSR1 fusion
   breakpoints were **not fetched** → `[VERIFY]`.
9. ⚠ **V1's and V4's CIC-branch DepMap figures were NOT run** and are **`UNEXAMINED`, not infeasible** —
   V1's on the same two files already on disk, V4's needing **no recompute at all** (their `cic_values` and
   `line_cic_values` columns are already committed in `sim43_per_gene.csv` and `sim46_per_gene.csv`).
   **Ownership, not difficulty, is why they are open.**
10. **Whether a cleaner dietary read exists at all.** The dietary track is **empty tonight**, which is a
    statement about what the four specialists advanced, **not** a search of the dietary literature. It is
    `UNEXAMINED` for this night, not `UNSUPPORTED`.
11. ⚠⚠ **WHICH PMIDs IN THIS FILE WERE VERIFIED LIVE THIS SESSION, AND WHICH ARE CARRIED.** The mandate
    requires that every PMID printed have come from NCBI this session. **That standard is met by the
    specialists for the PMIDs they introduced — all three landed specialists state they fetched theirs
    this session** — **but it is NOT met by this summary as a whole.** The PMIDs I have reproduced from
    `protocol-v5.md`, `leads-register.md`, `CASE-BASELINE.md` and prior nights' summaries — **21191066,
    18657862, 42599162, 38275898, 40542203, 40760094, 31329165, 35315355, 22751436, 22733811, 28813415,
    30131386, 32109375, 24950227, 28493604, 39985394, 39921488, 28346326, 36537582, 35178869, 31898195,
    28196596** — **were NOT individually re-fetched by me tonight.** They are carried from nights on which
    they were verified. **I am naming them rather than letting the file imply a live check it did not
    perform.** ⚠ **The Era-B citation-spine audit I commissioned is the instrument for this and had not
    returned when this section was written** — if it is absent from §16, it did not land and **V3's spine
    remains the only one of the four vectors never audited.**

---

## 11a. Red-team pass (ADR-0017) — one pass, recorded

1. **Load-bearing assumption.** That **DepMap's `OncotreeSubtype` field is the right object to test
   sensitivity against** — i.e. that "the CIC branch" *is* the three models carrying that string. If the
   right unit were instead "models with a verified `CIC--DUX4` junction", the cohort would differ and
   ⚠ **ADR-0032's demonstrated false negative (`ACH-002795`, published as CIC-DUX4 in PMID 31898195,
   carries NO CIC call in DepMap's own filtered fusion table) means a junction-based cohort would be
   SMALLER AND WRONGER, not better.** Stated because it is the assumption, not because it is safe.
2. **Disconfirmation — searched for as hard as the support, and found.** The strongest evidence against
   "V3's figures are label-robust" is `K-58-C1` firing at **0.8571** with `TE441T` the **HIGH** line in
   **69.2%** of genes — a **systematic directional offset**, which is exactly what a different entity
   looks like. ⚠ **I have reported that as the disconfirmation it is, not as a curiosity**, and it is why
   §2.4's "the medians barely move" is refused as reassurance.
3. **Alternative hypothesis, outside this lane.** That `TE441T`'s offset and the whole arrest confound are
   **one phenomenon — proliferation-rate heterogeneity — seen in two places**, which belongs to **none of
   V1–V4**: it is a *measurement-model* question about how this project computes branch contrasts at all.
   ⚠ **I am NOT forcing it into a vector.** **Flagged as a possible supplementary team** (a cross-cutting
   estimator/measurement-model audit), **to be spawned only if the owner agrees** — `CLAUDE.md` §3.
   ⭐ The PROTAC/ASO specialist independently proposed a *different* supplementary team (a normal-tissue
   on-target liability audit). **Two specialists proposing supplementary teams on one night is itself
   worth the owner's attention** — and **neither is a fifth vector.**
4. **Flip test.** If the load-bearing assumption is wrong, **§2's conclusions survive** — they are
   arithmetic over a named, checksummed cohort and remain true of *that* cohort however it is labelled.
   **What does NOT survive is their RELEVANCE.** ⚠ So every row in §12 resting on them is tagged
   **provenance**, not biology, and **I proposed two of them as crediting no night.**
5. **Steer audit.** The brief called this *"the cheapest open item in the repository"* and told me the
   data was on disk. ⚠⚠ **I tested the steer rather than confirming it in one specific way: the brief
   framed the pass as protecting existing figures, and the result I reported is that the figures are
   protected BY AN ESTIMATOR ARTEFACT rather than by being sound** — which is not the reassurance the
   framing invited. **The steer was also wrong in one respect I have recorded: it is not the cheapest
   remaining item. V4's is cheaper** (§2.10 — no recompute needed at all), **and V3's sharpest item
   (Sim 28's `TE441T`-only GDSC2 figures) is not a computation at all.**

---

## 12. `PROPOSED REGISTER ROWS` — ready to paste, edited by nobody

> ⚠ **I have edited `leads-register.md`, `findings-ranking.md` and `sims/00-INDEX.md` in NO respect.**
> These are proposals. **Where crediting no night is the honest call I have proposed it myself**, against
> this lane's interest, and said why.

| Lead | Claim | Night | Confidence + basis | Tier | Independence axis | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **`L-V3-TE441T-SENSITIVITY`** | ⭐⭐ **V3's DepMap CIC-branch figures are LABEL-ROBUST almost everywhere — but for an ESTIMATOR reason, not a biological one** | **22** (2027-01-01) | **0.92** (arithmetic). Basis: Sim 58, 91 genes, real DepMap 24Q4 on disk, both sha256 recomputed. **`K-58-B1` fires on 1 of 91** (`DHRS3`, Δ **+2.6974 → +1.3627**). 8 of 91 move past T1 = 0.50 log2 at all, but only one attributably, scored against a **leave-one-out triple over all three lines** because an n=3→n=2 median change is a **different estimator** and guarantees some movement. ⭐ **`TE441T` moves the figures LESS than either other line** (median \|LOO\| **0.1196** vs **0.2196**; largest of the three in only **22/91 = 0.2418**, below the 1/3 null) **because it is usually the EXTREME value and a 3-median ignores extremes.** ⚠⚠ **This is NOT reassurance: a 3-line median of which one line may be a different disease is a weak estimator whatever its sensitivity** | `Preclinical-Cell` (provenance) | **n/a — first night of this claim** | a gene carrying a V3 CONCLUSION (not merely a reported number) moves past T1 attributably | **`EXPLORING`** — ⚠ **credit NO night toward promotion: it is a provenance result about V3's own numbers, not a finding about the disease** |
| **`L-V3-CICBRANCH-REPRODUCED`** | ⭐⭐ **All 82 published V3 CIC-branch / Ewing-comparator medians reproduce EXACTLY from the bytes on disk — the first full reproduction of that inventory** | **22** (2027-01-01) | **0.98**. Basis: `K-58-A0` clause (iii) **82/82 within ±0.01, in fact exact to full printed precision**, including Sim 14's 16-sig-fig CSV values; **91/91 genes resolved, none absent**; plus an **unplanned second check — Sim 49's `B_depmap` arm, a different script on a different night, agrees on CIC median, Ewing median AND delta to 4 dp on 16/16 overlapping genes.** ⚠ **Reproduction of ARITHMETIC, not of interpretation** | `Preclinical-Cell` (provenance) | n/a — first night | a published figure fails to reproduce and the two runs computed the same quantity (ADR-0030) | **`EXPLORING`** — ⚠ **credit NO night: reproducing your own arithmetic is hygiene, not evidence** |
| **`L-D1-RETINOID-ANTAGONISM`** | ⭐⭐ **`CONFLICT-2` SURVIVES the `TE441T` drop — and arguably strengthens** | **22** (2027-01-01) | **0.70, UNCHANGED — and now for a MEASURED reason rather than an assumed one.** Basis: all five core receptors stay above the detection floor without `TE441T` (`RARA` 2.8817→**3.0330**, `RARB` 0.1635→**0.3257**, `RARG` 3.6882→**3.9480**, `RXRA` 4.3161→**4.0160**, `RXRB` 5.0440→**4.9013**), and **`RARB` — the weakest of the five, the one keeping `K-40-B2` at 4 of 5 — RISES.** Night 15 failed to retire the concern on absence-of-target grounds; **night 22 establishes it cannot be retired on label-error grounds either** | `Preclinical-Cell` | ⚠ **`NO — same run` for the underlying Sim 40 data; the label-sensitivity test is new but uses the same matrix and the same estimator** | a receptor falls to the detection floor when the contested line is removed | **`EXPLORING` — held exactly where it was.** ⚠ **Credit NO night: the confidence did not move and the data is the same matrix** |
| **`L-V3-WEE1-ARREST-CONFOUND`** | ⚠⚠ **The `WEE1` rise does NOT replicate by a second route, and the p21 framing FAILS contrast-by-contrast** | **22** (2027-01-01) | **Direction 0.80 unchanged; dependence 0.15 unchanged; but the ARREST attribution collapses: RB/E2F- or p53-type arrest ≤ 0.10, any arrest including unexamined types ≤ 0.25, fusion directly represses `WEE1` 0.30.** Basis: Sim 61. ⚠⚠ **In `GSE248116`'s p300-DEGRADER arm the fusion programme falls but `WEE1` FALLS TOO (−0.19, −0.44)** — the rise has replicated **only** by knockdown. ⚠⚠ **In `CDS1_KDQ`, p21 FALLS (−0.056) while `WEE1` rises +0.894**, and the p21-high doxorubicin arm also lowers `WEE1` — **so "the rise travels with a p21 rise" is true of the 4-of-4 panel margin but NOT contrast-by-contrast.** Sign result: unrelated-route arrest **lowers** `WEE1` in **7/7** arms (−1.20 to −3.19), knockdown **raises** it in **5/5** (+0.76 to +1.04). ⚠ Sim 58 separately takes its branch-expression support from weak to absent (Δ **+0.4596 → +0.0529**) | `Preclinical-Cell` | **YES — data and direction** (a **non-oligonucleotide** fusion-loss route, run as a falsification attempt against this lane's own row) | a non-oligonucleotide fusion-loss route fails to reproduce the rise — ⚠ **this FIRED** | **`EXPLORING`, demoted on the arrest attribution.** ⭐ **Two self-disconfirmations in one night, both against this lane** |
| **`L-V3-ARREST-SEPARABILITY`** | **The arrest confound's SIGN is separable; its MAGNITUDE is structurally unidentifiable from transcript-level data** | **22** (2027-01-01) | **`K-61-W1` = `INDETERMINATE`.** ⚠ **Its pre-declared negative-control gate FAILED on `ETV4`** — the arrest arms predict **57%** of `ETV4`'s fall against a **25%** bar, i.e. **the canonical fusion read-out is itself partly arrest-coupled. The bar was NOT re-cut.** Per-arm slopes differ 3×. ⭐ **Sim 61 convicted its own estimator on V2's Sim 57, unprompted: its E2F-module subtraction SCALES BY an E2F-module readout, so it is a transcript-level E2F adjustment in disguise and `WEE1` is itself an E2F target.** Unrelated-route arrest arms exist — `GSE279738` (ribociclib, 3 Ewing lines), `GSE295260` (palbociclib, liposarcoma), **4 lines / 4 patients**, E2F module −0.80 to −1.65 against a −0.37 bar — ⚠ **but NONE in CIC-branch cells**: the only candidate `GSE291596` (tagtociclib) moved the module **+0.019 / +0.095**, i.e. **it did not arrest**, repeating `K-54-D1` on a different module | `Preclinical-Cell` | n/a — first night | a CIC-branch arrest arm by a genuinely unrelated route is found and the `WEE1` rise survives it within-phase at ≥ +0.60 log2 | **`STALLED` — named search: GEO (12 queries, top 20 hits each), DepMap (structurally cannot hold a perturbation transcriptome), GDSC (single-agent only). Next unsearched: LINCS L1000 `sig_info`/`cell_info` (`GSE92742`), then `GSE165729`, then `GSE248040` bigWigs at the `WEE1` locus. Seen but NOT opened: `GSE165729`, `GSE220114`, `GSE302748`** |
| **`L-V3-CCNE1-COPYNUMBER`** | ⭐⭐ **`CCNE1`'s CIC-branch elevation is REGULATORY, not amplification — so the PKMYT1–CCNE1 synthetic-lethality logic does NOT transfer by its stated mechanism** | **22** (2027-01-01) | **0.85.** Basis: **absolute copy number = 2 in all three CIC-labelled lines**, reported line by line, **identical with or without `TE441T`**; **none of the 40 Ewing lines in the copy-number file reaches the 99th-percentile bar of 12.6.** **PMID 40169546's PKMYT1 logic rests on AMPLIFICATION.** ⭐ **Searched for the first time in this project** — night 21 §9 item 12's *"`CCNE1` copy number, never searched at all"* | `Preclinical-Cell` | n/a — first night | a CIC-branch line shows `CCNE1` CN above the 99th-percentile amplification bar | **`EXPLORING` — a NEGATIVE RESULT and a DESIGN CONSTRAINT**, which is the class this project values and the class that never reaches the owner as a recommendation |
| **`L-V3-CDKN2A-PERTUMOUR`** | **`CDKN2A` transcript is detected in 14/14 CIC-DUX4 biopsies — but the "floor" is not a real detection limit and detection is not function** | **22** (2027-01-01) | **0.70** on detection, **none offered** on function. Basis: `GSE60740`, 14 of 14 above the array floor, median **5.00**. ⚠⚠ **That floor is the array's own 10th PERCENTILE, an imported convention, NOT a calibrated detection limit** — which is precisely what the carried question asked for. ⚠ **Detection says nothing about second-allele deletion, methylation or p16 protein.** ⚠ Sim 58's cell-line reading points the other way (Δ **−0.4198 → −0.8095**, `TE441T` highest of three) and neither is a function assay. **The CDKN2A/B GIST preprint was REFUSED and not used** | `Preclinical-Cell` | n/a — first night | a calibrated detection limit is obtained and 14/14 does not survive it | **`EXPLORING`, PARTLY closed only** — ⚠ **credit NO night: the question asked for the detection floor and the available floor is not one** |
| **`L-V3-FET-TOLERABILITY`** | **A systemic fusion-agnostic FET-directed degrader / ASO carries a likely dose-limiting normal-tissue liability — and the newly-routed paper does NOT lower that concern** | **22** (2027-01-01) | **0.70** that the liability exists (blood / germline / metabolic); **0.85** that PMID 43260318 is approximately weightless on the question and **moves it by < 0.02**. Basis: ⚠⚠ **PMID 43260318 has NO INHIBITOR-ALONE ARM** (Control / CCl₄ / CCl₄+6k only), so **normal-tissue tolerability was never measured**; compound 6k's selectivity is **uncharacterised**; EWSR1 is **raised** in fibrotic liver so an induced level is lowered; **male C57BL/6 mice, 6–8 wk, n = 6/group, CCl₄ i.p. 6 wk, 6k 10 mg/kg/day ORAL GAVAGE** — species and route stated because stripping them is a documented defect class here. Concern carried instead by **PMIDs 17415412** (pre-B block, meiotic failure, **radiation hypersensitivity**), **21030557** (HSC senescence), **25918410** (mitochondrial loss via PGC-1α), **34100066** (male sterility), plus **gnomAD LOEUF 0.238 `EWSR1` / 0.127 `FUS` / 0.475 `TAF15`** `[VERIFY]` — release not pinned. Counter-weights carried: **PMID 35921433** (B-cell-specific deletion benign at baseline) and **PMIDs 35075293 / 40414239** (ION363 lowered wild-type FUS in human CNS, tolerable short-term — ⚠ **intrathecal, n = 12, fatal disease, no haematology or fertility read-out**) | `Preclinical-Animal` | n/a — first night | an inhibitor-alone arm, or a conditional knockout in an unstressed adult, shows no marrow, germline or metabolic phenotype | **`EXPLORING`** — ⚠ **a claim about a MACHINERY CLASS, not about this tumour's driver. This tumour has no confirmed EWSR1 fusion and none has been reported.** FET dependence here is `UNEXAMINED` for D4 and `UNSUPPORTED` by one named query for D1 |
| **`L-D1-RETINOID-PHARMTEST`** | ⭐⭐ **`CONFLICT-2` HAS a published pharmacological test, and it supports antagonism AT A DIFFERENTIATION READOUT — which four nights of abstract-level searching could not find** | **22** (2027-01-01) | **P-b 0.55 → 0.62**, now **scoped to a differentiation readout** rather than stated flatly. Basis: **PMID 38137472** (full text read this session) — SH-SY5Y, **1 µM retinoic acid ± 15 µM C646**, C646 lowered H3ac/H3K14ac and **"almost blocked"** RA-induced neurite differentiation and the Tuj1/MAP2 rise. **PMID 29235036** is a second report in the **same system — not independent.** ⚠⚠ **Counter-data reported not suppressed: PMID 39267787 (full text read) found 2 µM ATRA + 1 µM A-485 COOPERATIVE in liver cancer — but on `TRIM71` repression and proliferation, with the retinoid acting as a REPRESSOR, so a different question; PMID 27001426 found C646 had no effect on Scx localisation in tendon stem cells, also not a differentiation test.** ⭐ **Why it was missed: 38137472's ABSTRACT says "specific inhibition of HATs" and NEVER NAMES C646** — so night 20's *"no pharmacological test found"* was true of an abstract-level search and false of the world, a worked ADR-0026 instance | `Preclinical-Cell` | **YES — data** (a pharmacological test where prior nights had only an inference) | a bromodomain-mode p300/CBP inhibitor, or a paralog-selective agent, fails to attenuate a retinoid differentiation readout | **`EXPLORING`.** ⚠ **Named search: PubMed q1a–q1d + q2a–q2i (503 unique records, 262 co-mentioning), Europe PMC E1–E4, full-text scan of 347 open-access candidates. ⚠⚠ 64 of 347 Europe PMC fetches FAILED with HTTP 500 — ~18% NOT scanned. NO such test exists in any sarcoma, round-cell or CIC model** |
| **`L-D1-P300-OBLIGACY-RETIRED`** | ⚠⚠ **"p300/CBP is an OBLIGATE coactivator for RAR/RXR" is RETIRED as overstated — the supported claim is "p300/CBP-DEPENDENT AT MOST TARGETS", with the responsible paralog context-specific and, in this tumour, UNKNOWN** | **22** (2027-01-01) | **0.80** that the dependence is real at a typical RA target (unchanged); **0.85** that "obligate" is the wrong word. Basis: the genetic tests are **paralog- and context-specific** — **p300 but NOT CBP** in F9 cells (PMIDs **9607768**, **10475063**); **CBP for `Stra8`, with p300 knockdown ENHANCING it** (PMID **23785470**); **PCAF for ATRA granulocytic differentiation** (PMID **28053092**). ⚠⚠ **This corrects wording carried in `protocol-v5.md` §4 and in this lane's own mandate — and it is corrected FORWARD, never in place.** ⭐ **It opens `P-f` at 0.20: a PARALOG-SPARING p300/CBP agent could in principle lower fusion-driven output while preserving RA-target output** — ⚠ **but NO paralog-selective agent and NO bromodomain-mode × retinoid test exists, so this is `Theoretical` / F5 Concept-only** | `Preclinical-Cell` | n/a — first night of this correction | a paralog-selective agent shows the dependence is in fact uniform across p300 and CBP | **`EXPLORING` — a WORDING correction with a design consequence, not a new lead** |
| **`L-D1-NRIP1-COREPRESSOR`** | ⭐ **A SECOND, mechanistically separate reason a retinoid route may underperform on the D1 branch: `NRIP1`/RIP140, a corepressor shown to lower RA-target expression, is >5 log₂ elevated on that branch** | **22** (2027-01-01) | **0.45** that it transfers. Basis: **PMID 38137472 also shows RIP140/`NRIP1` overexpression LOWERS RA-target expression**, and Sim 40 found **`NRIP1` Δ +5.3689** on the CIC branch — ⭐ **re-verified label-robust tonight by Sim 58: +5.3689 → +5.2986, move −0.0703.** **Separate from `CONFLICT-2`, which is about the COACTIVATOR.** ⚠ **Discounts: one paper, neuroblastoma, OVEREXPRESSION not endogenous level; and `NRIP1`'s elevation is an expression figure in 3 lines / 2 patients whose FUNCTION on this branch is `UNEXAMINED`** | `Preclinical-Cell` | n/a — first night | `NRIP1` knockdown on a CIC-branch line fails to restore RA-target inducibility | **`EXPLORING`** — ⭐ **a cross-connection between a specialist's literature and this lane's own data that nobody engineered** |
| **`L-V3-HDACI-IFOSFAMIDE-INVIVO`** | ⭐⭐ **The ONLY in-vivo IFOSFAMIDE combination datum in this lane: romidepsin + IE gave SMALLER tumours than IE alone — i.e. SENSITISATION on the exact alkylator axis this phenotype is defined by** | **22** (2027-01-01) | **0.40 PROTECT / 0.45 neutral / 0.15 BLUNT** for class-I HDAC inhibition. Basis: **PMID 41463266**, plus **PMID 39518006** against protection, against **PMIDs 31455775 / 17256134 / 24416428** for it. ⚠⚠ **Bounds, and they are severe: `Preclinical-Animal`, ONE study, romidepsin is a class-I HDAC inhibitor and NOT a differentiation agent per se, and the model is not established here as CIC-branch — Ewing P1 at best, `fusion-confirmed only`, CIC branch `UNEXAMINED`.** ⚠⚠ **It does NOT license a combination claim and is NOT a sequencing statement for anybody.** ⭐ **The useful product is a DISCRIMINATOR hypothesis at 0.40: the SIGN of an exit agent's effect on alkylator killing tracks the arrested cell's DNA-REPAIR AND CHECKPOINT CAPACITY, not the DEPTH of arrest** — which turns "does arrest protect?" from a yes/no into a measurable property | `Preclinical-Animal` | n/a — first night | at matched arrest depth, repair-proficient and repair-deficient arrested cells show the same alkylator sensitivity shift | **`EXPLORING`** — ⭐ **the first datum this lane has that is ON the ifosfamide axis rather than adjacent to it** |
| **`L-V3-CITATION-AUDIT`** | ⭐⭐ **V3's Era-B spine audited — the last of the four vectors. ZERO fabricated identifiers across 175 PMIDs and 98 NCT numbers, all fetched LIVE; 6 defects, and the two most instructive were introduced AT RECONCILIATION, not at research** | **22** (2027-01-01) | **Counts are facts, not estimates.** **175 PMIDs live-checked via `pubmed_fetch.py`, 175 resolve; 98 NCT numbers via ClinicalTrials.gov v2, 98 resolve and all 120 status-bearing citations match live status with `whyStopped` strings VERBATIM; 9 PMCIDs + 5 DOIs cross-checked, 0 defective.** **No `Retracted Publication`, no `Expression of Concern`** — the one flagged record (PMID 33049208) is a **Published Erratum that V3's files already handle correctly.** **Defects: class 1 = 0 · class 2 = 1 clear + 4 mild · class 3 = 0 · class 4 = 0 · class 5 = 1 + 1.** ⚠⚠ **The clear one (`D1`, PMID 24416428) is load-bearing: C646 abolishing ATRA-induced melphalan resistance WAS NEVER TESTED — C646 appears only in the Ape/Ref-1 expression experiment (Fig 6D) while the melphalan arms (Fig 7) use ATRA alone. It is one of THREE credits for a 0.25 HAZARD confidence, so that figure must be re-derived on TWO** | `Mechanistic` (audit) | n/a — first audit of this spine | a fabricated identifier is found | ⚠ **RECORDED, NOT CORRECTED IN PLACE** (ADR-0025 §1) — the night-20 files stand and the correction goes FORWARD. ⚠ **Credit NO night: an audit of one's own citations is hygiene, not evidence** |
| **`L-V3-RECONCILIATION-STRIPPING`** | ⚠⚠ **A defect class introduced BY THIS ROLE: in both `D5` and `D6` the SPECIALIST FILE was correct and the LANE SUMMARY stripped the qualifier** | **22** (2027-01-01) | **1.00** (it is a fact about the files). `D5` — PMID 42810684's species ("mouse ES cells") is in the specialist file at L244/L252 and **dropped in the summary at L737**, where it also becomes "RAR/RXR output NEEDS p300" when the paper shows **recruitment, not loss-of-function.** `D6` — PMID 17256134's actual design (**phenylbutyrate + 13-cis-RA TOGETHER, prostate/colon lines, PACLITAXEL or DOXORUBICIN — not an alkylator**) is stated in the specialist file at L178 and **compressed to "differentiation agents" in the summary.** ⚠⚠ **The defect is at RECONCILIATION, not at research — and it is the class a grep cannot find.** ⭐ **Mitigation applied tonight: §11 item 11 names exactly which PMIDs in THIS summary were carried rather than re-fetched, instead of letting the file imply a live check it did not perform** | `Mechanistic` (methodology) | n/a | — | ⚠⚠ **A finding about the V3-lead ROLE. Rank BELOW every real-data row** (ADR-0009) |
| **`L-V3-P300-FBAND-DRIFT`** | ⚠⚠ **The p300/CBP feasibility band is recorded at THREE DIFFERENT VALUES in three documents, and one of them misuses the scale** | **22** (2027-01-01) | **0.95** that no registered sarcoma access route exists; **0.70** that **F3** is the right label. **`protocol-v5.md` §7 = F3 · `translational-feasibility-layer.md` = F2 · `leads-register.md` + night 20 = F4.** ⚠ **F2 is a MOLECULE-level band for MYELOMA** (`NCT07772024`, multiple myeloma only). ⚠⚠ **F4 MISUSES THE SCALE — the layer defines F4 as halted or withdrawn, and the inobrodib programme is in PHASE 3.** ⭐ **Also: my own "36 dose and schedule arms" framing is PARTLY WRONG and was corrected by the specialist — the registry shows 36 REPORTING GROUPS against 8 REGISTERED ARMS, and dose escalation alone produces many groups. What escalation does NOT explain is the schedule mix and the "Modified Formulation"; and all the larger cohorts (Parts B1, E1, E2) use ONE schedule, 4-on/3-off BD.** Outlook datum: the programme expands in haematology (`NCT07772024`, `NCT07096778`, `NCT04068597`) while the solid-tumour study completed with **no registered successor** → **0.25** that a sarcoma route opens within a year. ⭐ **`NCT04575766` (FT-7051, mCRPC) is TERMINATED, "Sponsor Decision"** — ⚠ FT-7051's mechanism class is `[VERIFY]` | `Clinical-Trial` | **n/a — a bookkeeping reconciliation, not a finding** | — | ⚠ **NEEDS A HUMAN with authority over all three files. The substantive fact — no sarcoma access route — is unchanged under all three labels. Credit NO night** |
| **`L-V3-EZH2I-ALKYLATOR`** | **The first datum on EZH2 inhibition × an OXAZAPHOSPHORINE, and it points toward NOT blunting** | **22** (2027-01-01) | **0.30** that it transfers. Basis: **PMID 33089597**, EPZ011989 + cyclophosphamide in **six rhabdoid xenograft models**, **no antagonism**, a minority of combinations improved. ⚠⚠ **Transfer discount is severe and structural: rhabdoid tumour is EZH2-DEPENDENT and Ewing/round-cell lines are NOT** (`L-V3-PRC2dep`: 0/27 EZH2-dependent, mean gene effect +0.010 vs pan-cancer −0.088) — **the one disease where this was tested is the one where the drug works for a reason that does not apply here.** ⚠ **The specialist states plainly it did not establish why this record was absent from night 20's four L1 records.** ⭐ **It still replaces an ASSUMPTION with a weak MEASUREMENT, which is an improvement even where the measurement agrees** | `Preclinical-Animal` | n/a — first night | an EZH2i × oxazaphosphorine arm in a non-EZH2-dependent model shows antagonism | **`EXPLORING`.** ⚠⚠ **And the consequence for this lane's standing call: `findings-ranking.md`'s "V3's epigenetic track → UNTOUCHED, with one PROTECT exception" OVERSTATES what was ever measured. The honest wording is that `UNTOUCHED` was a COVERAGE STATE, not an evidenced absence, for every drug class in this track. Correct FORWARD** |
| **`L-V3-CRITERION-DEFECT-N22`** | ⚠⚠ **A lane mis-specified pre-registered criteria for the THIRD CONSECUTIVE NIGHT — and this time caught its own inside the same run** | **22** (2027-01-01) | **1.00** (it is a fact about the files). `K-58-D1` clause (a) was a **sign test with NO magnitude floor** — an existence bar: **5 flips as written, 0 once a 0.50 floor is applied**, all five of deltas under 0.24. Clause (b) used an **incoherent majority denominator** (`≥2 of 3` vs `≥1 of 2`, a two-thirds majority against a one-half share): **13 as written, 4 coherently.** Clause (a)+(b) is also a **COMPOUND criterion**, which `ADR-0040` forbids. Sim 61 carries its own: `G1` compound (passed both clauses); `G0a`/`G0b` name a magnitude but **no confounder and no pre-committed non-firing verdict**, and **`G0b`'s failure silently excluded MCF7, the doxorubicin arm and the copanlisib arm.** ⭐ **`K-58-B1`, which carried the night's result, was well-specified — magnitude T1 = 0.50 AND a named confounder (the estimator change, via the LOO triple)** | `Mechanistic` (methodology) | n/a | — | ⚠⚠ **RECORDED, NOT FIXED. Pre-registered verdicts stand with the shortfall beside them; no bar was re-cut. `ADR-0040` was already minted tonight, so NO ADR is proposed.** ⚠ **Rank BELOW every real-data row (ADR-0009)** |

### `PROPOSED FINDINGS-RANKING ROWS`

**Every row carries the alkylator axis, as required.** Order below is the order I propose within V3's
block; ⚠ **the two methodology rows go LAST, below every real-data row (ADR-0009).**

| # | Finding | Tier | Confidence | Feasibility | **Alkylator axis (4th)** |
|---|---|---|---|---|---|
| 1 | **`CCNE1` CIC-branch elevation is REGULATORY (CN = 2 in 3/3 lines); PKMYT1–CCNE1 amplification logic does NOT transfer** | `Preclinical-Cell` | 0.85 | n/a — a negative result and design constraint | **`UNTOUCHED`** — a copy-number measurement has no PK/PD axis; the inference removes a candidate rather than adding a hazard |
| 2 | **V3's CIC-branch DepMap figures are label-robust except `DHRS3` (+2.6974 / +1.3627); the robustness is an ESTIMATOR fact, not a biological one** | `Preclinical-Cell` | 0.92 | n/a — provenance | **`UNTOUCHED`** — stated, not assumed |
| 3 | **82/82 published V3 CIC-branch medians reproduce exactly; 16/16 agreement with Sim 49's independent `B_depmap` arm** | `Preclinical-Cell` | 0.98 | n/a — provenance | **`UNTOUCHED`** |
| 4 | **`CONFLICT-2` survives the `TE441T` drop; `RARB` RISES without it** | `Preclinical-Cell` | 0.70 (unchanged) | F3 both sub-tracks | ⚠ **`UNEXAMINED` for the retinoid sub-track specifically** — a differentiation agent driving cells out of cycle removes the S-phase substrate the alkylator response runs on, and that was NOT tested tonight. **Never `UNTOUCHED`** |
| 5 | **The `WEE1` rise does not replicate by a non-oligonucleotide route; arrest attribution collapses to ≤ 0.25** | `Preclinical-Cell` | 0.80 direction / 0.15 dependence / ≤ 0.25 arrest | F3 | **PROTECT by construction** (chemo-sensitisation pair), **net `UNEXAMINED`**, P(BLUNT) ≤ 0.08. ⚠ Acts on the **bulk**, not the reservoir |
| 6 | **p300/CBP band re-read: STAYS F3, reason changed from "results pending" to "36 dose/schedule arms + enrols no sarcoma"** | `Clinical-Trial` | 0.80 | **F3**, perishable | ⚠ **HAZARD-FLAG, competing signs, ~0.25** — carried from night 20, **not re-derived tonight** |
| 7 | **A systemic FET-directed agent carries a likely dose-limiting normal-tissue liability (0.70); PMID 43260318 is weightless on it (0.85)** | `Preclinical-Animal` | 0.70 / 0.85 | **F5 Concept-only** — no instance published or registered | **`UNEXAMINED`** for the tumour's response, **plus a normal-tissue MARROW HAZARD-FLAG ~0.4.** The two mechanistic hints conflict |
| 8 | **`CDKN2A` detected in 14/14 CIC biopsies — but against an imported array percentile, not a calibrated floor, and detection ≠ function** | `Preclinical-Cell` | 0.70 detection / none on function | n/a — biomarker | **`UNTOUCHED`** |
| 9 | **CDK4/6i substrate loss is now MEASURED (E2F module −0.80 to −1.65 log2 in 3 Ewing lines)** | `Preclinical-Cell` | 0.95 the module falls / 0.30 that it blunts alkylator kill | F3 here | ⚠⚠ **BLUNT — HAZARD, 0.30. The hazard is the headline.** ⚠ Link from module fall to alkylator kill is still inference, and the documented blunting precedents are **anthracycline/taxane in TNBC, not alkylators** |
| **M1** | ⚠ **No CIC-branch arrest arm by an unrelated route exists in public data; the confound's magnitude is structurally unidentifiable from transcript-level scaling** | `Mechanistic` (methodology) | 0.80 | n/a | **`UNEXAMINED`** |
| **M2** | ⚠⚠ **Third consecutive night of mis-specified pre-registered criteria; caught in-run this time; `ADR-0040` already minted** | `Mechanistic` (methodology) | 1.00 | n/a | **`UNTOUCHED`** |

### `PROPOSED SIM INDEX ROW`

| Sim | Question | Data | Method | Result |
|---|---|---|---|---|
| **58 — `58-te441t-sensitivity-v3-figures/`** | **Does V3's DepMap CIC-branch figure inventory depend on DepMap's contested `CIC_DUX4` label for `TE441T` / `ACH-000772`** — labelled Rhabdomyosarcoma by both Cellosaurus (NCIt C3359) and Cell Model Passports — **and since `TE441T` is the branch's ENTIRE SECOND PATIENT, what does the "3 lines, 2 patients" figure cost if it is wrong?** (lane / night: **V3 · night 22 · 2027-01-01**) | **DepMap 24Q4 Public, ALREADY ON DISK, NOTHING FETCHED** — `Model.csv` (645,696 B, sha256 `b7a0c138…dcfa`) and `OmicsExpressionProteinCodingGenesTPMLogp1.csv` (506,628,654 B, sha256 `2a71dc94…3d56`), **both recomputed from the bytes this session and matched to Sim 14's MANIFEST.** Cohorts: **3 CIC lines / 2 patients**; **24 Ewing expression lines / 23 patients** (NOT the 51 labelled rows, NOT the 27-line CRISPR cohort — ADR-0031). **EXPRESSION ONLY; the CIC branch has `n = 0` CRISPR** | Branch **MEDIAN**; contrast = **difference of medians** in log2(TPM+1), ⚠ **NO PSEUDOCOUNT, by construction — the matrix is already logged, so it is not a log ratio**; **leave-one-out delta over ALL THREE lines**, because an n=3→n=2 median change is a **different estimator**. Thresholds declared before the run: **T1 = 0.50 log2** (anchor: V1's `K-54-C2` ±0.5 and Sim 55's 0.5 housekeeping clause), **T2 = 0.80** of genes (null by symmetry 0.6667), **T3 = ±0.01** reproduction, **floor = exactly 0.0**, at-floor flagged and **nothing imputed**. Adequacy gate evaluated **FIRST** | ✅ **`K-58-A0` PASSES — 82/82 published figures reproduce EXACTLY; 91/91 genes resolved; plus an unplanned 16/16 agreement with Sim 49's independent `B_depmap` arm.** ⭐⭐ **`K-58-B1` FIRES on 1 of 91 genes (`DHRS3`, Δ +2.6974 → +1.3627); 8 move past T1 but only one attributably — `ALDH1A3` moves 0.65 yet EITHER other line moves it MORE (+1.87, +2.52), which an existence bar would have misreported.** ⭐ **`TE441T` moves the figures LESS than either other line** (median \|LOO\| 0.1196 vs 0.2196; largest of three in 22/91 = 0.2418, below the 1/3 null) **because it is the extreme value in 85.7% of genes and a 3-median ignores extremes** — ⚠ **an estimator fact, NOT reassurance.** **`K-58-C1` FIRES (0.8571) and `TE441T` is systematically the HIGH line (63/91 = 0.6923; 9/11 cell-cycle, 6/6 VDR-axis) — leading explanation is proliferation rate, not disease label (0.30 label).** ⭐⭐ **`K-40-B2` / `CONFLICT-2` SURVIVE: all 5 core retinoid receptors stay above floor without `TE441T` and `RARB` RISES 0.1635 → 0.3257.** ⚠⚠ **`K-58-D1` FIRES as pre-registered with TWO of its own clauses recorded as mis-specified (a sign test with no magnitude floor: 5 → 0; an incoherent majority denominator: 13 → 4) and as COMPOUND, which `ADR-0040` forbids — recorded, not rewritten, no bar re-cut.** **The line is NOT dropped; nothing is retracted; label-error confidence stays 0.35.** ⚠ **Sim 28's `TE441T`-ONLY GDSC2 figures cannot be sensitivity-tested at all and are wholly label-contingent by construction** |

⚠ **A second sim directory exists and is NOT mine to index: `sims/61-arrest-confound-separability/`, created by
this lane's Synthetic Lethality specialist.** Its number is **provisional** and **60 is an UNINTENDED gap** —
the specialist guessed 60 might be taken by V2's `GSE218036` item and skipped it, on no evidence (no
directory, no handoff sentence, no index row). **The root cause is mine: I omitted any numbering
instruction from all four specialist briefs.** ⚠ **The generalisable lesson for the next dispatcher: a
specialist given a research question that can turn into a simulation must be told its sim number, or told
it may not claim one.**

---

## 12a. ⭐⭐ §16 — V3's Era-B CITATION SPINE AUDIT. The last unaudited vector, audited

**V1, V4 and V2 have been audited and 41 defects found between them (14 + 10 + 17). V3's spine had never
been audited. It has now.**

### 12a.1 Headline counts

| Item | Found | **Live-checked this session** | Resolved | Defective |
|---|---|---|---|---|
| **PMIDs** | **175** | **175** (via `scripts/pubmed_fetch.py`) | **175** | **6** |
| PMCIDs (9) + DOIs (5) | 14 | 14, cross-checked to their PMIDs | 14 | **0** |
| **NCT numbers** | **98** | **98** (ClinicalTrials.gov v2 API) | **98** | **0** |

**By defect class:** **class 1 (wrong identifier) = 0** · **class 2 (right identifier, wrong claim) = 1
clear + 4 milder** · **class 3 (retraction cited for a claim not in it) = 0** · **class 4 (named source
with no resolvable identifier) = 0** · **class 5 (a real number with species/route stripped) = 1 + 1.**

⭐⭐ **ZERO FABRICATED IDENTIFIERS — and this is the strongest form of that finding anyone has produced
here, because it holds across all 175 PMIDs and all 98 NCT numbers, each fetched live.** Every PMID
returned a record whose title is consistent with how the file describes it; every PMC/DOI maps to the
PMID it is attached to. **Golden rule 1's worst failure mode is still not occurring in V3 either.**
**No `Retracted Publication` and no `Expression of Concern` anywhere.** The one flagged record is
**PMID 33049208, a Published Erratum** — ⭐ **and V3's own files already handle it correctly.**

⭐ **The 98 NCT checks are clean in a way that matters: all 120 status-bearing citations match live
status, and the quoted `whyStopped` strings (`NCT06820957`, `NCT05023655`, `NCT06015659`, `NCT06351332`)
match the registry VERBATIM.** ⭐ **A useful correction in V3's favour: `NCT05275426`'s ELIGIBILITY text
does name "CIC-rearranged sarcoma" (pilot cohort), even though its conditions field does not.**

### 12a.2 ⚠⚠ The one clear defect — and it is load-bearing on a confidence figure

**`D1` — PMID 24416428 (Liu 2014, myeloma), class 2.**
Cited in `v3-night20-summary.md` line 761 and `n20/differentiation-therapy.md` line 146 as: *"a p300/CBP
inhibitor **abolished** an ATRA-driven melphalan-resistance effect (sensitising)."*

⚠⚠ **What the source actually shows, read in FULL TEXT (PMC3887062): C646 appears ONLY in the Ape/Ref-1
EXPRESSION experiment (Fig 6D — "completely antagonized the ATRA-induced Ape/Ref-1 upregulation"). The
melphalan-resistance experiments (Fig 7) use ATRA ONLY. C646 abolishing ATRA-induced melphalan resistance
WAS NEVER TESTED.** The claim is **an inference through Ape/Ref-1**, cited as a direct finding.
⚠ **And it is one of three credits for a 0.25 "HAZARD" confidence**, so it is not decorative.

**Handling: RECORDED, NOT CORRECTED IN PLACE** (ADR-0025 §1; the night-20 files are prior artifacts).
**The correction goes FORWARD into this summary and into the proposed ranking rows.** ⚠ **Anyone
re-deriving that 0.25 must re-derive it on two credits, not three, and must state the third as an
inference.**

### 12a.3 The five milder defects

| # | Identifier | Claim as cited | What the source says | Class |
|---|---|---|---|---|
| **D2** | **42507968** (SKYSCRAPER-01), `leads-register.md` L1688 (`L-D1-PVR-LOW-TISSUE`) | *"phase-3 TIGIT **failures** (OS HR 0.87, P = .22)"* | ⚠ **HR and P are EXACT — but the DISEASE and PARTNER are missing.** It is tiragolumab + atezolizumab in previously-untreated **PD-L1-high NSCLC**. **The row never says NSCLC, in a row about CIC-DUX4 TISSUE.** ⚠ And *"failures"* is **plural with one citation** | **5** |
| **D3** | **41815915** (Harrer 2026), `n20/differentiation-therapy.md` L128/L209, summary L733–739 | *"the only located human record **co-administering** a retinoid and an oxazaphosphorine"*; tiered `Clinical-Trial` | ⚠⚠ **The abstract lists ATRA and trofosfamide as COMPONENTS OF A 15-TRIAL SYNTHESIS. It never says any patient received them together.** ⚠ **And it is a SYNTHESIS ARTICLE, not a trial** — so the tier is wrong too. ⭐ The files already mark it abstract-only `[VERIFY]` and *"cannot adjudicate"* — but *"co-administering"* is stated as fact | **2** (mild) |
| **D4** | **37841875** (Kinose, **preprint**), `n20/epigenetic-reprogramming.md` L342 | *"BRD4i + ATR/WEE1i synergistic, PDX regression"* | ⚠ **PDX regression is for BRD4i + ATRi ONLY.** WEE1i is named only for survival and colony-formation synergy | **2** (mild) |
| **D5** | **42810684** (Li 2026, **mouse ES cells**), `n20/differentiation-therapy.md` L244/L252, summary L737 | *"supports the dependence leg (P-a): RAR/RXR output **NEEDS** p300"* | ⚠ **It shows p300 RECRUITMENT and H3K27ac deposition, and that enhancer/RARE deletion impairs induction. It does NOT test p300 LOSS.** ⚠ **The specialist file says "mouse ES cells"; THE SUMMARY DROPS THE SPECIES** | **2 + 5** (mild) |
| **D6** | **17256134** (Verheul 2007), summary L721–724 | *"a retinoid-driven G1/p21 exit… could still shield tumour cells from an alkylator"* | ⚠⚠ **The source tested PHENYLBUTYRATE + 13-cis-RA TOGETHER, in prostate and colon carcinoma lines, with PACLITAXEL or DOXORUBICIN — not an alkylator, and the retinoid is not isolable from the HDAC inhibitor.** ⭐ The specialist file states this at L178; **the summary wrote only "differentiation agents"** | **5** (mild) |

⭐⭐ **Note the pattern across D5 and D6, because it is the most useful thing in this audit: in BOTH cases
the SPECIALIST FILE was correct and THE LANE SUMMARY stripped the qualifier.** **The defect is introduced
at RECONCILIATION, not at research.** ⚠⚠ **That is a finding about this role — mine — and it is why §11
item 11 names which PMIDs in tonight's summary were carried rather than re-fetched.** It is also the
class a grep cannot find.

**Two further nits, explicitly NOT scored as defects:** **35315355**'s `CCNE1`-knockdown result is cited
as a general *"`CCNE1` knockdown reduced sensitivity"*, where the full text shows **single `CCNE1`
knockdown in ONE line (`NCC_CDS2_C1`) and dual `CCNE1`+`CCNE2` knockdown in the other
(`NCC_CDS1_X1_C1`)`**. And **43014140**, a randomized-trial re-analysis, is tiered
`Dietary-Observational`.

### 12a.4 What held up, deep-checked

⭐ **The species-and-route checks came out clean where they were made explicitly**, which is the
encouraging half: **27324022** (full text PMC4965487 — 4 RMS lines, CellTiter-Glo 72 h, 5×5 checkerboard,
1.8- and 2.0-fold IC50 reductions, and **the specialist flagged concentrations `[VERIFY]` rather than
stripping them**); **35315355** (7/8 and 6/6 mice, 2 patient-derived lines, monotherapy only — **and the
one-laboratory claim CONFIRMED: Okimoto is on 40760094, 31329165 and 35315355; Kondo on 31329165 and
35315355**); **the entire 7-paper phase I/II toxicity table matches its abstracts**; the human anchors
(**37394627**, **12512741** 4.5–5.1 nmol/L in healthy adults, **12652617** 28.6–513.0 nM in 14 children
with APL); **ATBC (8127329) and CARET (8602180) populations and figures exact**; **32846153** correctly
says "mouse cells" (S-180). ⭐ **`L-V3-DCBP1-SOURCE-SWAP`'s grep counts were REPRODUCED in full text**
(dCBP-1 ×17 in PMC10814785 and **0** in PMC8511258; iP300w ×103 in PMC8511258), and
`L-V3-CONFLICT1-TRIARM`'s readings of **18657862** and **21191066** match their abstracts.

### 12a.5 What the audit could NOT reach

⚠ **About 165 of the 175 PMIDs were compared at TITLE AND ABSTRACT LEVEL ONLY.** Full text was read for
**27324022, 35315355, 32010435, 24416428, 38275898 and 34642317**. **Claims that exist only inside a
specialist's full-text reading could not be re-checked** — ⚠⚠ **and note that the one clear defect (D1)
was found precisely BY reading full text, so the remaining 165 are not cleared, only unchecked at that
depth.** **PMID 38785514's "RA 5–10 µM in SK-ES-1" figure is not in the abstract and there is no PMC
copy → `NOT CHECKED`** (the file flags it `[VERIFY]` itself). **What erratum 33049208 changed in
PMID 32109375 is not retrievable.** **Not audited: the `*-grounding.tsv` files (machine tier),
non-identifier sources such as the Federal Register and openFDA claims, and `v6`/`v7` (retained — nothing
read there was reported as defective).** ⚠ **A grep-based scan can miss identifiers in prose lacking the
word "PMID"; a second-pass scan of all 8-digit numbers found only non-PMIDs beyond those fetched.**

⚠ **One housekeeping note from the auditor, recorded rather than hidden: it fetched PMID 42259819, which
is NOT a citation in any file — it mistyped it from a truncated `42598195`. Disregard it.** And
**43012345, which looks like a placeholder, RESOLVES to a matching eLife Ewing single-cell paper** — a
false alarm worth recording so nobody re-raises it.

---

## 13. Verification, tooling and grounding record (2027-01-01, night 22)

**Model.** This lane ran on **`claude-opus-5`**, named explicitly at spawn. **My own system prompt names
`claude-opus-5` and only that — no discrepancy**, unlike night 20's V1. **All four specialists were
spawned with `model: sonnet` passed explicitly** (ADR-0023), as were both mechanical helpers (the
figure-inventory extraction and the citation audit) — **`model` was never omitted on a mechanical
helper.**

⭐⭐ **Read live this session — 175 PMIDs and 98 NCT NUMBERS, the whole V3 Era-B spine, by the citation
audit** (§12a): all 175 PMIDs via `scripts/pubmed_fetch.py`, all 98 NCT records via ClinicalTrials.gov
v2, 9 PMCIDs and 5 DOIs cross-checked. **Plus the specialists' own: PMID 43260318 read in full by two
specialists independently; PMIDs 38137472 and 39267787 read in FULL TEXT by the Differentiation
specialist; PMID 38275898's full text read by the Epigenetic specialist** (⭐ independently re-confirming
**zero** BRD4/EZH2/CDK4 mentions and **zero** spike-in mentions).

**Other items read live this session.** **PMID 43260318** resolved from NCBI and read in full through the
publisher page. **`NCT06403436` (TT125-802) re-verified live: `COMPLETED`, n = 45 actual, last update 2026-07-06.**
**Tazemetostat's withdrawal verified against the FEDERAL REGISTER API itself** (doc 2026-12367, 91 FR
37120–37121, published 2026-06-22, verbatim *"Approval is withdrawn as of June 22, 2026"*) — ⚠ **openFDA
was NOT used, because it lags the Federal Register.** ⚠ **EMA not re-verified — its surface returned an
error page, so "no EU marketing authorisation has ever existed" is carried `[VERIFY]`.** Statuses re-read
without change: `NCT04068597`, `NCT03568656`, `NCT06785636`, `NCT07772024`, `NCT06586957`, `NCT07029399`,
`NCT07197554`, `NCT06620302`, `NCT05252416` (TERMINATED, `whyStopped` **null**, **no R-class assigned**),
`NCT02736565`, `NCT03495921`, `NCT06414434`, `NCT05275426`. New to this lane: **`NCT04768972`** (FUSION,
the ION363 phase 3 in FUS-ALS, ACTIVE_NOT_RECRUITING), **`NCT07862959`** (ION363 expanded access,
AVAILABLE — ⚠ registry fact only; ulefnersen's approval status was **not** queried, `[VERIFY]`), and
**`NCT07695311`** (titled "EWSR1 immunotherapy" but an mRNA **fusion-peptide vaccine** requiring a
confirmed EWSR1-FLI1/ERG/WT1 breakpoint — **it does NOT target wild-type EWSR1** and is
`fusion-confirmed only`).

**Simulations: 58 (mine) and 61 (this lane's Synthetic Lethality specialist, number provisional, 60 an
unintended gap).** **Real data throughout.** Sim 58 fetched **nothing** — both inputs were already on disk
and **both sha256 were recomputed from the bytes and matched against Sim 14's MANIFEST**, which exercises
night 20 §8 item 10's candidate-ADR habit (verifying a re-used object against the repository's own
published checksum) **for the second time and by the mechanism that item named**, unlike Sim 55's
ADR-0027 served-object fingerprints. **Estimator, every threshold with its calibration anchor, the
detection floor and the pseudocount (none, with the reason) were declared in the script BEFORE the run
(ADR-0030); the adequacy gate was evaluated FIRST (ADR-0034).**

⭐ **Bars NOT re-cut this night: `K-58-D1`'s defective clauses (recorded, not rewritten), Sim 61's failed
`ETV4` negative control, and Sim 61's `G0b`.** With V2's failed gate and V4's night-21 gate, **this is the
fourth and fifth consecutive night the project has declined to re-cut a bar.**

**Grounding.** `scripts/openmed_ner.py --team v3-lead` on Sim 58's 62-entity list: **exit 0, 131 rows,
no score invented.** ⚠ **A recorded weakness, found independently by two agents tonight: a
newline- or space-separated entity list produces MERGED SPANS and mis-typings** — `NCCCDS1X1C1` yields a
spurious `X1C1` → `Gene_or_gene_product` 0.518 and `NCCCDS1X3C1` a `3C1` 0.422. The specialists' runs
(exit 0, 26 rows and 79 rows) show the same pattern, with `ETV5` typed `Organism` at 0.392 and
*tagtociclib* as `GENE/PROTEIN` at 0.719. **Grounding is therefore a WEAK check tonight, and is recorded
as weak rather than as clean.** ⚠ **Grounding is not fact-checking and not tiering** — stated because the
merged spans make it tempting to read the scores as validation.

⚠ **`scripts/research_models.py` was NOT RUN by this lane — the fourth consecutive night across the
project.** Load-bearing abstracts were read directly from NCBI instead, which is the better source; but
the tool's non-use is now a standing pattern worth a decision rather than a repeated note.

**Registers.** ⚠ **I edited `findings-ranking.md`, `leads-register.md` and `sims/00-INDEX.md` in NO
respect.** Everything in §12 is a ready-to-paste proposal. ⚠ **I did NOT edit `v6/clinical-experimental.md`
or `v7/clinical-experimental.md`** despite their stale `NCT06820957` date (2026-10-02 vs the live
2026-10-05) — those are **retained** files and the correction goes **FORWARD** (ADR-0039), into the
orchestrator's refresh and its row X-9. ⚠ **I did NOT edit `CASE-BASELINE.md`** despite finding it
self-contradictory on D1+D2 (§1(b) carries a **superseded ~0.36** against §3's **0.416** and §5a's
**~0.42**); **it is an editable Era-B file so ADR-0039 does NOT apply and it can be fixed properly — but
it is not V3's file to edit mid-run.** **I used ~0.42 throughout.** **No file under `.claude/` was written
by anyone in this lane.**

**Cross-lane relay (V2, via the orchestrator — the lanes still cannot message each other).** Sent: the
`WEE1`/p21 margins, my three-way split of the arrest confound at 0.70, and my answers to V2's three
questions. Received: V2's Sim 57 instrument result, the `GSE218036` provenance defect, the drug-code
`[VERIFY]`, and the D1+D2 correction. ⭐⭐ **Outcome: I MOVED. I dropped the three-way split from 0.70 to
0.35 and adopted V2's membership-vs-regulation cut as the better taxonomy, retaining only a narrower
0.60 claim about absence-vs-presence as evidential objects.** V2 in turn set its own confidence
**deliberately below mine** on the ground that my margin was pre-registered and its reading was not —
⚠ **and I think V2 overstated my case and said so.** **The disagreement is recorded unmerged with both
confidences attributed.**

⚠ **Six credit-NO-night proposals are in §12, four of them proposed against this lane's own interest**
(`L-V3-TE441T-SENSITIVITY`, `L-V3-CICBRANCH-REPRODUCED`, `L-D1-RETINOID-ANTAGONISM`,
`L-V3-CDKN2A-PERTUMOUR`). **Reproducing your own arithmetic is hygiene, not evidence**, and a confidence
that did not move on the same matrix is not an independent night.

---

## 14. ⚠ Three things this lane did NOT do, named so they are not mistaken for done

1. **`RB1` — the highest-value unmeasured variable the project has named — was NOT taken.** Budget went
   to priorities 1 and 2. It surfaced a **third** time tonight (the CDK4/6i hazard shares its gate) and
   **still belongs to no vector.** `UNEXAMINED`. **I did not record an expectation as an examination.**
2. **`findings-ranking.md`'s MCL1 feasibility cell STILL needs a human** — carried unmet from nights 17,
   18, 19, 20 **and 21**. **Night 22 did not invent a band either.**
3. **`IB120` against ATCC and DSMZ** — still open, still unqueried, **Cellosaurus confirmed negative only.**
   Say *"not in these three resources"*, never *"not a real line"*.

---

## 15. Standing qualifiers

**Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a treatment
or testing recommendation.** Nothing here assesses any individual's regimen, produces a dose, or
recommends starting, stopping, delaying, substituting, sequencing or timing anything for anybody.
**Resolving the driver remains the highest-value next action by EVSI** (long-read WGS + RNA-seq > DUX4 IHC
> methylation) — **as a value-of-information claim about the phenotype, and explicitly NOT a testing
recommendation.** Which test anyone has, and when, belongs with a treating clinician.

**Honest clinical status of everything in §6.1:** **nothing in V3's track is approved for this disease.**
p300/CBP inhibition and WEE1 inhibition are **experimental**; tazemetostat's **US approval was withdrawn
(all three indications, effective 2026-06-22)** and it was **never** approved for any round-cell sarcoma;
junction-directed approaches are **held pending a driver that is not resolved**; and the FET-directed
degrader/ASO class **has no published or registered instance at all.**
**Revisit when:** long-read sequencing resolves the driver; or a p300/CBP-inhibitor trial opens a
round-cell cohort; or `RB1` status is measured in this class; or a spike-in-normalised H3K27ac dataset
appears in this disease family.

---

**BREAKTHROUGH CANDIDATES:** `none`.

**Why, in this lane's own terms and against its own interest.** Tonight's strongest result is a
**provenance** result — 82/82 of V3's CIC-branch figures reproduce exactly and only `DHRS3` is
label-contingent — and **reproducing your own arithmetic is hygiene, not a breakthrough**; I have proposed
it as crediting **no** night. The night's one clean new biological finding, **`CCNE1` copy number = 2 in
3/3 CIC lines**, is a **negative result and a design constraint** — it *removes* the PKMYT1–CCNE1 transfer
rather than adding a route — and it is **one night, one assay, three lines, two patients.** The
apparently-reassuring headline that `TE441T` barely moves V3's figures is an **estimator fact** (it is the
extreme value in 85.7% of genes and a 3-median ignores extremes), **not** evidence that a 3-line,
2-patient median of which one line may be a different disease is trustworthy — and I have refused to
report it as reassurance. **The night's best literature result is a CORRECTION, not a discovery:**
`CONFLICT-2` turns out to *have* a published pharmacological test (PMID 38137472, C646 + RA) that four
nights of abstract-level searching could not find because the abstract never names the drug — and the
same reading **retires "obligate coactivator" as overstated**, since the genetic tests are paralog- and
context-specific. **A correction to our own wording is worth having and is not a breakthrough.** Two of
tonight's results **cut against this lane's own prior work**: the
`WEE1` rise **does not replicate** by a non-oligonucleotide route and the **p21 framing I relayed to V2
earlier tonight fails contrast-by-contrast**, collapsing the arrest attribution to ≤ 0.25. I **moved my
own confound taxonomy from 0.70 to 0.35** on V2's inconvenient result. The V3 → V4 bridge got **worse**,
not better: Sim 55's `CD274`-over-`HLA-B` signal means the bridge's **warning** half is now better
evidenced than its **premise** half. `CONFLICT-2` **survives** the label drop and arguably strengthens, so
V3's two most-developed sub-tracks still antagonise each other on live targets. The p300/CBP band
**stays F3** and the study that was supposed to inform it **enrols no sarcoma at all — a coverage gap, not
a null**; worse, **that band is carried at three different values in three documents and one of them
misuses the scale**, and **my own "36 dose and schedule arms" framing was partly wrong and a specialist
corrected it** (36 reporting groups against 8 registered arms). **This lane mis-specified pre-registered
criteria on the third consecutive night** — two defective clauses in `K-58-D1`, two more in Sim 61 — which
is not a record that earns a breakthrough call whatever the numbers said. ⭐⭐ **And the audit of V3's own
citation spine, while it found zero fabricated identifiers across 175 live-checked PMIDs and 98 live
NCT records, found that the two most instructive defects were introduced AT RECONCILIATION — the
specialist files were right and the LANE SUMMARY stripped the species and the co-agent.** **That is a
defect in this role, on a night this role is asking to be believed.** ⚠ **The standing V3 alkylator call
is also weaker than the brief stated: `UNTOUCHED` was a coverage state, not an evidenced absence, for
every drug class in this track.** **`K1` is unresolved for a twenty-first consecutive night. Nothing here
should reach the owner.**
