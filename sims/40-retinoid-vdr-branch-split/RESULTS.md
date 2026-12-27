# Sim 40 — RESULTS

**Is the retinoid / VDR differentiation axis present on the CIC-DUX4 branch, or is it an Ewing/P1 axis?**

Night 15, **2026-12-27**. Branch `AmmarArnt/nightly-research-n15`. Scripts: `run_sim40.py` (five
pre-registered criteria, all declared in the module docstring before the computation) and
`addendum_sim40_cohort_identity.py` (**POST-HOC**, labelled post-hoc everywhere).

**Research simulation and hypothesis generation only. Not medical advice, not a diagnosis, not a
treatment recommendation, and not about any individual (`SCOPE.md`).** The unit of analysis is a
disease phenotype. Nothing here assesses anyone's regimen or recommends starting, stopping, delaying,
substituting or sequencing any therapy.

---

## 0. Why this ran

Two independent threads from the 2026-12-26 V1/V3 specialist tier converge on one unchecked question.

1. The **V3 Differentiation specialist** reports that **p300/CBP inhibition and retinoids should
   antagonise each other**, because RAR/RXR transcription uses p300/CBP as a coactivator.
   `protocol-v5` carries **p300/CBP inhibition as its top MHC-I bridge**, so the catalog's leading
   bridge is in tension with its own retinoid differentiation track. The mechanism is textbook, has
   **no direct citation, and no source tests it** → `Mechanistic`, forward lane.
2. **ADR-0029**: the DepMap "round-cell" cohort is **24 Ewing + 3 CIC-DUX4 pooled**, and on seven
   consecutive lane-claimed genes the branches did not agree. **The retinoid and VDR genes have never
   been split by branch** — so the axis the antagonism argument is *about* was unchecked on the branch
   this phenotype may sit on.

The argument presupposes a retinoid axis that is actually wired. If the receptors were absent on the
CIC-DUX4 branch, the antagonism concern would be **moot** there. That is a real answer in either
direction, and every input was already on disk.

## 1. The declared free choices (ADR-0030 §1), restated

| Choice | Value |
|---|---|
| Group central tendency | **`median` over cell lines within a branch** (named for both branches) |
| Contrast statistic | **arithmetic difference of medians on native log2(TPM+1)**: `delta = median_CIC − median_Ewing` |
| Pseudocount | **none, and none is possible** — the matrix is already log-transformed, so no fold change is computed anywhere in this run. Stated so the next night does not look for one |
| Rank statistic | count of CIC-DUX4 lines strictly below the Ewing median, **out of 3** |
| Expressed bar | **log2(TPM+1) ≥ 1.0** (≥ 1 TPM). Anchor: the same floor Sims 29, 32, 34, 36 used, carried unchanged for comparability |
| Detection floor | **log2(TPM+1) ≤ 0.1**. Anchor: DepMap 24Q4 serves undetected genes as exactly 0.0; 0.1 leaves one bin of headroom |
| Floor handling | reported verbatim, counted as "at the floor", **excluded from any multiplicative statistic; never imputed, dropped or pseudocounted** |
| Branch-absence bar | all 3 CIC-DUX4 lines strictly below the Ewing median **AND** CIC-DUX4 median below the expressed bar. Anchor: night 9's `KMO`/`QPRT` and night 10's `ENPP3` pattern |
| Housekeeping control | **0 of 5** may meet the branch-absence bar. Anchor: night 9, where 0/5 did |
| p-values | **none computed.** At 24-vs-3 the attainable one-sided floor is 3.4 × 10⁻⁴ and it means **complete separation, not a probability** (ADR-0029) |

## 2. Adequacy first — `K-40-A0` **PASSES**

24 `Ewing Sarcoma` and exactly 3 `CIC-DUX4 Sarcoma` lines with expression; the three are
**`TE441T`, `NCCCDS1X1C1`, `NCCCDS1X3C1`** as ADR-0029 names them. `DUX4` present in the matrix, 5/5
housekeeping genes present. **51 of 52 requested genes are in the matrix**; `RARRES3` is absent and is
**reported as absent, not substituted**.

**Lineage controls behave exactly as the branch labels require**, which is what licenses everything
below:

| Control | Ewing median | CIC-DUX4 median | TE441T · NCCCDS1X1C1 · NCCCDS1X3C1 | Reading |
|---|---|---|---|---|
| ***ETV4*** | 0.1375 | **9.3470** | 10.136 · 9.347 · 9.135 | **+9.21** — the canonical CIC-DUX4 target is on, in all three, hugely. The branch labels are right |
| ***NKX2-2*** | 5.1811 | **0.0000** | 0.124 · 0.000 · 0.000 | **−5.18, branch-absent** — an EWSR1-FLI1 target, correctly absent off the Ewing branch |
| *CD99* | 10.0788 | 8.3320 | 9.862 · 8.332 · 8.018 | **−1.75 but expressed in both.** Relevant to the "CD99-high bulk" framing — see §6 |
| *DUX4* | 0.0000 | 0.0841 | 0.084 · 0.164 · 0.014 | **at the floor in BOTH.** Expected — the fusion carries a C-terminal *DUX4* fragment and this probe does not capture it. **No inference is drawn from it** |

## 3. `K-40-C1` housekeeping / composition control — **does NOT fire, 0/5**

*ACTB* +0.039 · *GAPDH* −0.459 · *TBP* +0.048 · *RPL13A* +0.748 · *PPIA* −0.299. None meets the
branch-absence bar; none is even close. **So every branch verdict below is biology, not read depth or
normalisation** — the ADR-0029 discipline, and the thing that failed on nights 11 and 13.

## 4. `K-40-B1` the primary kill — **does NOT fire**, and `K-40-B2` the reversal — **FIRES**

**The retinoid receptors are present on the CIC-DUX4 branch.** 0 of 5 core receptors meets the
branch-absence bar.

| Core receptor | Ewing median | CIC median | Δ | n<med /3 | CIC expressed? |
|---|---|---|---|---|---|
| ***RARA*** | 3.9164 | **2.8817** | −1.0348 | 3 | **yes** |
| *RARB* | 0.1375 | 0.1635 | +0.0260 | 1 | no — **and at the floor in BOTH branches** |
| ***RARG*** | 4.1667 | **3.6882** | −0.4785 | 2 | **yes** |
| ***RXRA*** | 3.9518 | **4.3161** | **+0.3643** | 1 | **yes** |
| ***RXRB*** | 5.2744 | **5.0440** | −0.2305 | 3 | **yes** |

`K-40-B2`, pre-registered as the reversal so a fired `B1` could not be a cohort artefact, **fires**:
four of five core receptors are expressed in the CIC-DUX4 branch and two sit above the Ewing median.

> **→ The consequence, and it is the opposite of the convenient one. The p300/CBP-vs-retinoid
> antagonism concern is LIVE on the D1 branch, not moot.** The branch is **receptor-competent**: a
> p300/CBP inhibitor and a retinoid would be acting on a RAR/RXR apparatus that is actually expressed
> in these cells. This run was designed so that it *could* have retired the objection, and it did not.
> `protocol-v5`'s top MHC-I bridge keeps that tension and must carry it.

> ⚠ **THRESHOLD DISCLOSURE SEVENTEEN — `K-40-B2`'s second leg is carried by a floor-level gene, and
> the criterion as declared permitted that.** The two receptors "above the Ewing median" are *RXRA*
> (+0.3643, genuinely expressed in both branches) and ***RARB* (+0.0260, where the Ewing median is
> 0.1375 and the CIC median 0.1635 — BOTH at or beside the detection floor)**. *RARB*'s contribution is
> arithmetic, not biological: it is one undetected gene scoring fractionally above another undetected
> gene. **The criterion was NOT re-cut** (the lane's standing discipline), and `B2` is reported as
> FIRED exactly as declared — but **the honest reading is that `B2` rests on `RXRA` alone on that leg**,
> while its *first* leg (4/5 expressed) is solid and is the part that carries the conclusion. **The
> rule for the next panel: an "above the comparator median" leg must exclude genes at the detection
> floor on BOTH sides, because a floor-vs-floor comparison has a sign and no content.**

> ⚠ ***RARB* is separately worth naming**: it is **absent in both branches** (0.14 / 0.16). *RARB* is
> the classically **methylation-silenced** retinoic-acid receptor across many tumour types. Its absence
> here is therefore **not** a branch finding — it is a shared one, and it is the one receptor whose
> absence could matter for retinoid responsiveness in **either** branch. This run cannot distinguish
> promoter methylation from any other cause and **does not claim to**.

## 5. The real finding — the retinoid axis **decomposes**: receptor-competent, machinery-depleted

The receptors are there. **The retinoid delivery, storage, synthesis and catabolism machinery
largely is not** — 11 of the retinoid panel's genes meet the branch-absence bar, against 0 of 5
housekeeping controls.

| Branch-absent on the CIC-DUX4 branch | Ewing median | CIC median | Δ | TE441T · 1X1C1 · 1X3C1 | What it is |
|---|---|---|---|---|---|
| ***CRABP1*** | 6.4128 | 0.4542 | **−5.9586** | 0.740 · 0.111 · 0.454 | cellular retinoic-acid binding protein 1 |
| ***RBP1*** | 5.6956 | 0.5361 | **−5.1596** | 0.536 · 0.111 · 1.029 | retinol binding protein 1 |
| ***CYP26B1*** | 4.0759 | 0.1110 | **−3.9649** | 0.227 · 0.070 · 0.111 | the RA-**degrading** enzyme |
| ***ALDH1A1*** | 3.5854 | 0.0000 | **−3.5854** | 1.526 · 0.000 · 0.000 | an RA-**synthesising** enzyme |
| ***CRABP2*** | 2.0007 | 0.3334 | −1.6672 | 1.575 · 0.333 · 0.227 | CRABP2 — delivers RA to RAR |
| ***RARRES2*** | 1.3979 | 0.0000 | −1.3979 | 1.269 · 0.000 · 0.000 | retinoic-acid receptor responder 2 |
| *STRA6* | 0.9594 | 0.0000 | −0.9594 | 0.310 · 0.000 · 0.000 | the retinol importer |
| *RXRG* | 0.8902 | 0.0000 | −0.8902 | 0.111 · 0.000 · 0.000 | RXR gamma (muscle/brain-restricted; deliberately **not** in the core set) |
| *RBP4* | 0.3781 | 0.0000 | −0.3781 | 0.098 · 0.000 · 0.000 | serum retinol transport — **at the floor in both**, a weak entry |

**And three genes run hard the OTHER way, which is why "the axis is off" would be the wrong summary:**

| Gene | Ewing median | CIC median | Δ | n<med /3 | What it means |
|---|---|---|---|---|---|
| ***ALDH1A3*** | 0.4477 | **6.5278** | **+6.0801** | **0/3** | **A different RA-synthesising aldehyde dehydrogenase is strongly ON.** *ALDH1A1* is out and *ALDH1A3* is in — an **isoform switch**, not a loss of RA synthesis |
| ***NRIP1*** (RIP140) | 0.1243 | **5.4931** | **+5.3689** | **0/3** | A nuclear-receptor **corepressor**, essentially absent in Ewing and strongly expressed in all three CIC-DUX4 lines |
| ***DHRS3*** | 2.2794 | **4.9768** | **+2.6974** | **0/3** | Reduces retinaldehyde back to retinol. **It is itself a direct RAR target gene**, so its elevation is *indirect evidence that RA signalling is active* on this branch |

> **The honest synthesis: the CIC-DUX4 branch does not lack retinoid signalling — it is wired
> differently.** Receptors present; *ALDH1A1*→*ALDH1A3* synthesis isoform switch; binding/transport
> proteins (*CRABP1/2*, *RBP1*, *STRA6*) lost; catabolism (*CYP26B1*) lost; a corepressor (*NRIP1*)
> gained ~5.4 log2 units; and a direct RAR target (*DHRS3*) up. **Losing CYP26B1 while keeping
> receptors is mechanistically interesting on its own** — it removes the cell's main way of degrading
> retinoic acid, which would be expected to make the branch *more*, not less, exposed to an exogenous
> retinoid. **This is a Forward Hypothesis, not a result** (see §8), and nothing here was measured
> under a retinoid.

**This is the same shape as night 11's adenosine decomposition**: a route the lane had been describing
as one thing resolves into per-gene statements that do not all agree. **The phrase "the retinoid
differentiation axis is absent on the CIC-DUX4 branch" must not be written** — and neither may "it is
intact". The accurate sentence is *receptor-competent, machinery-rewired*.

## 6. `K-40-D1` the VDR arm — **does NOT fire, and it is a WEAK does-not-fire**

Reported **separately** from the retinoid arm, never blended into one score.

*VDR* itself: Ewing median **0.2690**, CIC-DUX4 median **0.0841** (TE441T 0.651 · NCCCDS1X1C1 0.084 ·
NCCCDS1X3C1 0.014). `D1` requires all 3 below the Ewing median **and** the CIC median below the
expressed bar; **n_below is 2, not 3** — `TE441T` sits above — so it does not fire.

> ⚠ **THRESHOLD DISCLOSURE EIGHTEEN — `K-40-D1` is NOT EVALUABLE BY CONSTRUCTION, and this is the
> same class of error as night 13's `K-36-D1`.** *VDR*'s **Ewing** median is **0.2690**, i.e. ≈ 0.21
> TPM — **itself below the expressed bar and beside the detection floor.** A branch-absence criterion
> cannot discriminate when the gene is absent in the **reference** branch too: the test is
> "lower than something that is already nothing". **The criterion is reported as DECLARED and was NOT
> re-cut.** What can honestly be said is narrower and is not a branch claim: ***VDR* is at or near the
> detection floor in BOTH branches of this cohort, so the VDR axis is not measurable in either**, and
> any VDR-directed reasoning in this disease family rests on tissue or primary-tumour data, not on
> these cell lines. **The rule, which generalises: a branch-absence gate must be sited on a gene that
> clears the expressed bar in the COMPARATOR branch** — the sibling of night 14's disclosure TWELVE
> (a gate must be sited where the gene is expected to be expressed).

The VDR **machinery** is branch-absent in four places — ***CYP27B1*** (1.4876 → 0.3785, −1.1091),
***CYP24A1*** (1.9107 → 0.0000, −1.9107), *GC* (0.0426 → 0.0000) and *CUBN* (0.3389 → 0.0976) —
though *GC* and *CUBN* are **at the floor in both branches** and are weak entries by the same argument
as *VDR*. ***CYP24A1*** is the one that carries content: it is **the canonical VDR target gene**, so
its complete absence in all three CIC-DUX4 lines is consistent with no VDR signalling on this branch.
*CYP2R1* (3.9919 → 3.2141) is expressed in both. *CDKN1A* is **+2.2027** (3.5776 → 5.7803, 0/3 below)
— **but *CDKN1A* has many drivers and is NOT read here as a VDR readout.**

## 7. `K-40-E1` the CRISPR block — **FIRES**, and it is a block, not a biological kill

**0 of 3 CIC-DUX4 lines are in the DepMap 24Q4 CRISPR matrix at all**, against 27 Ewing lines, out of
1,178 lines total. The matrix was **enumerated in full from the positive side** — the whole first
column read and intersected — rather than inferred from a failed lookup, which is night 14's lesson.

**This independently reproduces, from a separate script, the n = 0 constraint the V3 Synthetic-
Lethality specialist reported on 2026-12-26.** It is the reason **every CRISPR number in the V1
cell-cycle rationale and in the `GPX4` finding is an Ewing-proxy P1 number**, and it is why
`CLAUDE.md`'s "CDK4 is driver-robust" was corrected to **"unmeasured on the CIC branch"** tonight.

**Searched** (ADR-0026): DepMap 24Q4 `CRISPRGeneEffect.csv`, enumerated in full.
**NOT searched, named as such:** Project Score / Sanger, BioGRID ORCS, GEO custom CRISPR screens,
bioRxiv preprint screens. **Named access blocks:** DepMap PRISM, CTRP, `depmap.org/portal/api`
(bot-verification interstitial). **This is a claim about what is in one matrix, never about the world.**

## 8. The addendum — **"the Ewing cohort" is TWO cohorts** (POST-HOC)

**Declared post-hoc in the script, in the verdict JSON and in every register row that cites it.**

`K-40-E1` printed the line *"0 of 3 CIC-DUX4 lines and **27 of 24** Ewing lines are in the CRISPR
matrix"*. **"27 of 24" is arithmetically impossible, and it is not a counting bug — it is two different
denominators printed in one sentence.** Chasing it produced a finding larger than the arm it came from.

| `OncotreeSubtype` | labelled in `Model.csv` | with expression | with CRISPR | **with BOTH** | expr-only | CRISPR-only | neither |
|---|---|---|---|---|---|---|---|
| **Ewing Sarcoma** | **51** | **24** | **27** | **17** | 7 | 10 | 17 |
| **CIC-DUX4 Sarcoma** | 3 | 3 | **0** | 0 | 3 | 0 | 0 |

**The lane's expression Ewing cohort (24) and its CRISPR Ewing cohort (27) share only 17 lines.**
Seven have expression and no CRISPR (`CBAGPN`, `CCLFPEDS0007T`, `CCLFPEDS0010T`, `CHLA218`, `CHLA32`,
`CHLA9`, `CHLA99`); ten have CRISPR and no expression (`ES4`, `ES5`, `ES8`, `EW1`, `EW16`, `EW22`,
`EW7`, `MCIXC`, `SCCH196`, `TC32`). Of the 51 lines DepMap labels Ewing, **17 have neither assay**.

> **Why this is not already covered.** **ADR-0029 splits by driver branch and is silent on assay
> coverage *within* a branch. ADR-0030 governs estimator, thresholds and detection floor — it says
> nothing about which cells were measured.** Cohort identity across assays is a **third** axis, and
> nights 11–14 each declined to mint an ADR precisely because an existing one covered their case.
> **This one is not covered → `ADR-0031`.**
>
> **The worked example, and it is tonight's own:** *"`GPX4` is a dependency in 27/27 Ewing lines, and
> those are the **bulk, CD99-high** lines"* takes a **dependency from the CRISPR matrix** and a
> **CD99 level from the expression matrix** and attributes both to one group of cells. **Only 17 of
> the 27 CRISPR lines have CD99 measured at all.** The GPX4 dependency figure is unaffected — it is a
> correct statement about 27 CRISPR lines — but the clause "and those are the CD99-high lines" is
> **about a different set**, and 10 of the 27 have no CD99 measurement in this release. This is a
> **second, independent reason** for the `[VERIFY]` tag applied to
> `chemosensitivity-ddr-cellstate-layer.md` FH-10.2 tonight, reached from provenance rather than from
> biology.

## 9. Forward hypotheses (`Mechanistic` / `Theoretical` — not evidence, with falsifiers)

**FH-40.1 — *CYP26B1* loss makes the CIC-DUX4 branch MORE retinoid-exposed, not less.**
`Mechanistic`. *CYP26B1* is the principal enzyme that degrades all-*trans* retinoic acid, and it is
**branch-absent (4.0759 → 0.1110, 3/3 below)** while four of five core receptors remain expressed. A
cell that keeps its receptors and loses its RA catabolism should sustain a *higher* intracellular RA
concentration for a given exposure. *Falsifier:* a retinoid dose-response in a CIC-DUX4 line
(`TE441T` is the only one of the three in common panels) showing **equal or lower** sensitivity than
Ewing comparators, or a CYP26 inhibitor producing no shift. *Why untested:* no retinoid dose-response
in any CIC-DUX4 model exists in GDSC 8.5 or NCI-60 as searched by this lane.

**FH-40.2 — the *ALDH1A1*→*ALDH1A3* switch relocates, rather than removes, RA synthesis.**
`Mechanistic`. *ALDH1A1* −3.5854 (3/3 below) against *ALDH1A3* **+6.0801 (0/3 below)**, with *DHRS3* —
a direct RAR target — **+2.6974 (0/3 below)** as indirect evidence that RA signalling is *on*.
*Falsifier:* *ALDH1A3* knockdown in a CIC-DUX4 line failing to reduce an RA-target readout (*DHRS3*,
*RARB*, *CYP26A1*); or direct RA measurement showing no RA in these cells. *Why untested:* **no
*ALDH1A3* perturbation in any CIC-DUX4 model exists in any repository this lane has searched**, and
the CRISPR route is closed at n = 0 (§7).

**FH-40.3 — *NRIP1* is the branch's retinoid brake.** `Theoretical`, and the weakest of the three.
*NRIP1*/RIP140 is a ligand-dependent nuclear-receptor corepressor and it goes **0.1243 → 5.4931
(+5.3689, 0/3 below)** — one of the largest single-gene branch differences in this run. If the branch
is receptor-competent but retinoid-unresponsive, a gained corepressor is a candidate explanation that
does not require losing a receptor. *Falsifier:* *NRIP1* knockdown failing to restore an RA-target
response; or any demonstration that these lines respond to RA normally, which would mean there is no
brake to explain. *Why untested:* no *NRIP1* perturbation in a sarcoma model was located; **and this
hypothesis has a named competitor it cannot yet beat — *RARB*'s absence in both branches (§4) is a
simpler explanation for retinoid unresponsiveness and does not need *NRIP1* at all.**

## 10. What this run could NOT establish

1. **Whether any of this makes a CIC-DUX4 cell retinoid-responsive.** Expression of a receptor is not
   a response. **Nothing here was measured under a retinoid**, and no retinoid dose-response in a
   CIC-DUX4 model was found in GDSC 8.5 or NCI-60.
2. **Whether the p300/CBP–retinoid antagonism actually occurs.** This run establishes that the
   apparatus it would act on **is expressed** — i.e. the concern is not moot. It does **not** test the
   antagonism, which remains `Mechanistic` with **no direct citation and no source testing it**.
3. **Anything functional on the CIC branch.** `K-40-E1`: n = 0 in the CRISPR matrix. Every dependency
   statement in this axis is an **Ewing-proxy P1** statement.
4. **Whether *RARB*'s absence is promoter methylation.** It is the textbook mechanism and this run has
   no methylation data. Not claimed.
5. **Whether three cell lines represent the branch.** n = 3 is a **direction**. Two of the three
   (`NCCCDS1X1C1`, `NCCCDS1X3C1`) are from one source series and may not be independent of each other
   — **this run does not establish that they are, and the point is raised against its own result.**
6. **Whether a newer DepMap release would change any of it.** 24Q4 is the newest release obtainable in
   this workspace, not the newest that exists (`sims/14/MANIFEST.md`); 26Q3 Chronos parameters exist on
   figshare+ and are unreachable here. **A block, not an absence.**
7. **The VDR axis in any form** (§6) — *VDR* is at the floor in both branches, so the arm answers
   nothing in either direction.
8. **Primary-tumour behaviour.** Cell lines only. No CIC-DUX4 primary-tumour retinoid-axis data was
   queried in this run.

## 11. Limitations of the method itself

- **Two criteria are compromised and both are disclosed rather than repaired**: `K-40-B2`'s
  above-median leg admits detection-floor genes (disclosure **SEVENTEEN**), and `K-40-D1` is not
  evaluable by construction (disclosure **EIGHTEEN**). **Neither was re-cut after the data was seen.**
- **The addendum is post-hoc** and is labelled post-hoc in three places.
- **No p-value is offered anywhere.** At 24-vs-3 the attainable floor means complete separation; the
  lane has over-read that number before and does not repeat it here.
- **`RARRES3` is absent from the matrix** and is reported absent rather than silently dropped from the
  target panel, which reduces that panel from 6 scorable genes to 5.
- **This is a single release of a single resource.** It is not a replication of anything, and it is
  **night 1** on every claim in it.

---

*Sim 40, night 15, 2026-12-27. All three input sha256 values were recomputed in this session from the
bytes on disk and **match `sims/14-ezh2-slfn11-chromatin-axis/MANIFEST.md` exactly** — a third
independent recomputation across three nights. No file was re-downloaded; nothing was fetched from the
network in this sim. Research simulation only — not medical advice, not a diagnosis, not a treatment
recommendation, and not about any individual.*
