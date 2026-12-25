# Sim 34 — Does removing CIC-DUX4 *activity* release the MHC-I module, and does *NLRC5* lead it?

**Night 11 · 2026-12-25 · `sims/34-d1-class-i-transactivator-newprovider/`**
**Leads under test:** `L-D1-MHCI-chromatin` (FH-N6.1) · `L-D1-CAUSAL` (KILLED n9) · `L-V34-NLRC5`
**Run:** `.venv/bin/python sims/34-d1-class-i-transactivator-newprovider/run_sim34.py` → exit 0
**Data:** `MANIFEST.md` (three series, **all new to this repository**, four sha256 computed this session)

> Research and hypothesis generation only. Nothing here is a treatment, testing or dosing
> recommendation, and nothing here applies to any individual's regimen (`SCOPE.md`).

---

## 1. Why this sim exists, and what it does and does not deliver

Night 10 set the priority verbatim: ***`L-D1-MHCI-chromatin`'s third night needs a DIFFERENT
provider*** — nights 6 and 9 are both GSE248117/GSE248040, one laboratory, and a third night from the
same series would not be a third night. Three un-searched candidates were named. Tonight runs three of
them, and **none of the three is that series**:

| Arm | Series | Perturbation | Role |
|---|---|---|---|
| **A** | **GSE165729** | 0.3 µM **iP300w** (p300/CBP bromodomain inhibitor), 3 untreated / 3 × 4 h / 3 × 24 h | **the causal arm** |
| **B** | **GSE291596** | **tagtociclib** 200 nM (CDK2/CDK9) vs DMSO in **CIC01** and **CIC02**, 3+3 each | specificity control + a fourth CIC baseline cohort |
| **C** | **GSE279467** | **siPOLE** vs non-targeting siRNA in NCC-CDS1-X1-C1 | second specificity control |

**The honest scope limit, stated before the results.** The provider axis moves. The *proposition* does
not stay the same. `L-D1-MHCI-chromatin` is a claim about **chromatin** — that *HLA-B*'s promoter is
competent and *NLRC5*'s promoter is open on the D1 branch, so the module is held down at the
transactivator level rather than the chromatin level. These three series carry **no chromatin data at
all**. So this sim **cannot be the third night of that claim on its own terms**, and the row is
**not promoted tonight**. What it can do — and does — is test the claim's forward *prediction*:
if the module is held down by a transactivator rather than by closed chromatin, then removing CIC-DUX4
activity should release the module, and *NLRC5* should move first and largest. **One half of that
prediction holds and the other fails.**

## 2. K-34-A0 — the gates, before any reading

| Arm | Perturbation-action control | Result | Housekeeping median log₂FC |
|---|---|---|---|
| A | ≥ 3/5 canonical CIC-DUX4 targets down > 0.5 log₂ at 24 h | **5/5 — PASSES** (*ETV4* **−7.023**, *ETV5* −2.854, *SPRY4* −2.950, *DUSP6* −2.048, *CCND2* −1.833) | **−1.301** |
| B | any MYC-panel member moving > 0.5 log₂ | **FAILS** (max \|log₂FC\| = *CCNE1* +0.411; *MYC* −0.136, *CDK2* +0.127, *CDK9* +0.123) | −0.004 |
| C | *POLE* down > 0.5 log₂ | **PASSES** (−0.558) | −0.128 |

**A0 passes on the two arms that carry the criteria (A and C).** Arm B's drug did not visibly act on
the panel declared for it, so **arm B's flat class-I result cannot be read as a specificity control** —
a drug that did nothing is not evidence that CDK2/CDK9 inhibition leaves presentation alone. Arm B's
other job survives that failure intact: **K-34-E1 uses only its six DMSO samples** and does not depend
on the drug working at all.

**⚠ The limitation that bounds everything in arm A.** FPKM and CPM are *within-sample compositional*
units: a genuine global transcriptional shutdown cannot show up as a global decrease. Four of five
housekeeping genes fall by more than 1 log₂ under iP300w (median −1.301), which in a compositional unit
means **other transcripts are taking up library share**. So arm A's class-I numbers are a **relative
share** result, not a demonstrated absolute increase in MHC-I transcript per cell. Separating the two
needs spike-in- or cell-number-normalised data, which this series does not provide. Every arm-A
conclusion below inherits this ceiling.

**Statistical floors (declared, as in Sim 32 ADD-1).** Two-sided exact Mann-Whitney floors: **arm A
3 v 3 → p = 0.1**, arm C 2 v 2 → 0.333, arm B 6 v 6 → 0.0022. **No arm-A or arm-C result can reach
p < 0.05 at any effect size.** Arms A and C are read as direction and magnitude only; no criterion
references significance.

## 3. Arm A — the class-I module at 24 h under iP300w

| Gene | Control FPKM | 24 h FPKM | log₂FC |
|---|---|---|---|
| *PSMB9* | 0.647 | 3.353 | **+1.402** |
| *B2M* | 533.768 | 1382.484 | **+1.371** |
| *TAP1* | 1.534 | 4.600 | **+1.144** |
| *PSMB8* | 2.121 | 3.945 | +0.664 |
| *HLA-E* | 50.902 | 76.048 | +0.570 |
| *TAP2* | 14.712 | 14.809 | +0.009 |
| *HLA-A* | 12.896 | 12.830 | −0.007 |
| *HLA-C* | 6.374 | 5.116 | −0.270 |
| *HLA-B* | 85.183 | 65.675 | −0.370 |
| ***NLRC5*** | **1.092** | **0.492** | **−0.488** |
| **module median** | | | **+0.2895** |

Kinetics (S1, secondary): the same module reads **−0.1785 at 4 h → +0.2895 at 24 h**. The rise is
late, which is what a transcriptional release downstream of a perturbation looks like rather than an
immediate direct effect — though at n = 3 per timepoint this is a shape, not a measurement.

## 4. The criteria

| Criterion | Statement (pre-registered in the script docstring) | Outcome |
|---|---|---|
| **K-34-A0** | perturbation action per arm + housekeeping + detection floor | **PASSES** (arms A, C; B's action control fails) |
| **K-34-B1** | arm A module median ≤ 0 at 24 h with the action control passed → **FH-N6.1 loses its causal leg** | **does not fire** (+0.2895) |
| **K-34-B2** | module median − housekeeping median < +0.30 → indistinguishable from global drift | **does not fire** (+0.2895 − (−1.301) = **+1.5905**) |
| **K-34-C1** | *NLRC5*'s log₂FC is **below** the module median → mediation fails | **FIRES** (−0.488 vs +0.2895) |
| **K-34-D1** | a non-fusion-directed control raises the module to ≥ 80% of arm A's rise → generic response | **does not fire** (tagtociclib **−0.0864×**, siPOLE **+0.3558×**) |
| **K-34-E1** | *NLRC5* is **not** among the two lowest module members in the six CIC01/CIC02 DMSO samples | **FIRES** (*PSMB9* 0.749 and *PSMB8* 1.360 CPM are lower; *NLRC5* 2.483) |

### ADD-3 — a disclosure about K-34-B2, and the seventh instance of the same lane problem

**B2 is compromised by the thing it was built to catch.** It asks whether the module separates from
housekeeping by ≥ 0.30 log₂. It was anchored to night 9's K-26-D1, where housekeeping barely moved
(siQ −0.2356). Here **housekeeping itself falls 1.301 log₂**, so almost *any* module value clears the
margin: a module median of −0.99 would still have "passed" B2. **B2 as written cannot fire when the
housekeeping reference collapses**, and its non-firing therefore certifies much less than it looks
like it does. The specification carries part of the verdict — the seventh time this lane has caught
that (Sim 32 ADD-2 was the sixth; night 8/9's `median`/`mean` divergence, ADR-0030, was an earlier
one). **I am not re-cutting the threshold after the fact.** B2 is reported as declared, and the
reading is stated both ways: *module rises relative to housekeeping* is real; *module rises in
absolute terms* is **not established** by this data.

### What C1 firing does and does not establish

*NLRC5* is the **only** module member to fall while the module median rises — the exact opposite of
what the transactivator-mediation hypothesis predicts. But: *NLRC5* reads **1.092 FPKM in control and
0.492 FPKM treated**, i.e. the treated mean sits **below the declared 1.0 detection floor** and the
control mean barely above it. The gene was retained in the module because its per-sample maximum
clears the floor, which is the rule declared before the run. So **C1 fires on a gene measured at the
assay's detection floor**, and that is a weak fire, not a refutation. The honest statement is:
*in the one CIC-DUX4 series where the driver program was demonstrably suppressed, *NLRC5* did not
lead the class-I module and was measured too close to the floor to say where it went.*

The other two arms give no consistent *NLRC5* story either: siPOLE **+0.211** vs module +0.103
(*above* the module), tagtociclib −0.160 vs −0.025 (below). Three arms, three orderings.

## 5. What this does to `L-D1-CAUSAL`, which night 9 killed

Night 9 killed `L-D1-CAUSAL` ("removing CIC-DUX4 releases the MHC-I module") because the presentation
module did **not** rise on siCIC-DUX4 knockdown (H3K27ac module medians −0.2699 / −0.0869), with the
kill explicitly down-weighted by its own drift control firing in the siQ arm.

**Tonight points the other way, from an independent provider, an independent method (RNA vs H3K27ac)
and an independent perturbation modality (chemical p300/CBP inhibition vs siRNA):** the module median
rises **+0.2895**, with *B2M*, *TAP1* and *PSMB9* up more than 1 log₂ each, and neither control arm
reproducing it.

Two further points that bear on which night to trust on **target engagement**:

- Night 9's knockdown had ***ETV4* going UP in both siRNA arms** (+0.667 / +1.350) — reported then,
  not smoothed. Tonight *ETV4* falls **−7.023**, from 655.7 to 4.1 FPKM. On the canonical CIC-DUX4
  target, tonight's perturbation did what the label says and night 9's did not.
- iP300w is **not a clean fusion removal.** p300/CBP inhibition is pleiotropic — the housekeeping
  collapse is the visible proof of that — and that pleiotropy is precisely why B2 and D1 were written.
  D1 does not fire, which argues the module response is not a generic drug response; B2's non-firing
  (see ADD-3) argues much less than it appears to.

**Verdict carried to the register:** `L-D1-CAUSAL` stays **`KILLED` as stated on night 9's data**, with
a night-11 row recording that **an independent provider, method and modality now point the other way**
and that **the earlier kill's target engagement is the weaker of the two**. A `KILLED` row is not
quietly revived — it is re-opened on the record, with both results kept and the conflict named. The
sub-claim that now has evidence on both sides is the *direction*; what neither night establishes is an
*absolute* (non-compositional) rise.

## 6. What this does to `L-V34-NLRC5`

Two hits, in the same direction as night 10's correction:

1. **K-34-E1 fires.** In six DMSO samples of **CIC01 and CIC02** — two CIC-rearranged lines new to this
   repository — *NLRC5* is **third**-lowest, not lowest: *PSMB9* 0.749 < *PSMB8* 1.360 < *NLRC5* 2.483
   CPM. Night 10 already corrected "the most suppressed presentation node" to a claim relative to a
   non-Ewing comparator. Tonight the absolute-level version fails again, in a fourth and fifth CIC line.
2. **K-34-C1 fires**, weakly (§4): *NLRC5* does not lead the module when the driver program is
   suppressed.

The row's standing gap is unchanged and now ten nights old: **there is still no *NLRC5* perturbation
in a sarcoma model anywhere in the record.** Priority 5 asked for one tonight. See §7 — it was
searched for and not found, and the search is recorded rather than the absence asserted.

## 7. Priority 5 — a *NLRC5* perturbation in a sarcoma model (ADR-0026 provenance)

**Searched tonight, by name:** GEO series-level search for CIC-DUX4 / CIC-rearranged sarcoma
expression and perturbation series (the 102-hit sweep carried from earlier this night), and the three
series above, all of which were read. **Not found:** no *NLRC5* knockdown, knockout, overexpression or
degradation arm in any sarcoma model, in any of them. **Not searched:** ENCODE/ReMap perturbation
registries, the Connectivity Map / LINCS shRNA and overexpression libraries (which contain *NLRC5*
constructs but, as far as this sim checked, no sarcoma line), and the Ewing/round-cell CRISPR-screen
deposits beyond DepMap. **This is a statement about the search, not about the world** — a *NLRC5*
perturbation in a sarcoma model may exist in a source not searched here. The hypothesis is **not
retired**: tonight added two falsifying observations but no functional test, which is the one thing
that would settle it either way.

## 8. The ectoenzyme panel in this line (S2, secondary — not a criterion)

Logged because arm A is a fourth CIC-DUX4 expression cohort and the adenosine chain is a live lane
(Sim 32). At 24 h under iP300w: *ENPP3* +0.705 (from 0.000 FPKM — i.e. from nothing to 0.630, still
below the floor), *ENPP1* +0.322, *NT5E* +0.274, *ADORA2B* −0.141, *ENTPD1* −0.371, *CD38* −0.576;
module median +0.0665. **Baseline, which is the part worth carrying:** in the untreated samples
*ENPP1* 0.540, *ENPP3* 0.000, *ENTPD1* 0.634, *NT5E* 1.021, *CD38* 0.986, *ADORA2B* 1.546 FPKM —
five of six at or below the detection floor. That is a **fifth** CIC-DUX4 cohort in which *ENPP3* is
absent, and it agrees with Sim 32 Part A and Part E. It **disagrees** with Sim 32 Part F
(Kitra-SRS: *ENTPD1* 4.766/4.943 and *ADORA2B* 5.741/7.637 CPM, clearly above bar) — different lines,
different units, and the disagreement is reported, not resolved.

## 9. What I could not establish

- **Whether the module's rise is absolute or compositional.** The single biggest gap (§2). With
  housekeeping down 1.301 log₂ in a within-sample unit, "MHC-I rises" and "MHC-I is spared while
  everything else falls" are not separable in this data, and they have different biological meanings.
- **Whether arm A is 3 × 3 replicates or 9 distinct lines.** GEO's `!Sample_source_name` labels the
  nine samples `NCC-CDS-X1`…`NCC-CDS-X9`; `!Sample_title` reads as three conditions × three
  replicates, as do the submitter's own CSV column names. The sim follows the titles. **If the
  source-name reading is correct, every arm-A p-value is meaningless and the comparison is
  between-lines.** Recorded on night 6's precedent — recorded, not resolved; it needs the paper or a
  submitter clarification.
- **Whether tagtociclib acted at all** in arm B at 200 nM (the action control failed), so whether
  CDK2/CDK9 inhibition leaves presentation alone is untested, not answered.
- **A third night for `L-D1-MHCI-chromatin` on its own terms.** The provider changed; the assay
  could not. Chromatin for a CIC-DUX4 model outside GSE248040/GSE248117 was verified absent on night 8
  and nothing tonight changes that. The row stays `CORROBORATED`.
- **Any causal test of *NLRC5* itself** (§7).
- **Anything about the index phenotype directly.** All three series are CIC-DUX4-rearranged models.
  Per `CASE-BASELINE.md` §5a there is **no P0 anchor**: D1 holds ~0.311 and D4 ~0.306, so this is
  evidence conditional on a branch that is a coin flip, and it is weighted to the D1+D2 posterior,
  not taken as direct.
- **No multiple-testing correction** was applied across the 37-gene panel in any arm.

## 10. Tiering

| Claim | Tier |
|---|---|
| iP300w suppresses the CIC-DUX4 target program in this model (5/5 targets, *ETV4* −7.0 log₂) | `Preclinical-Cell` |
| The class-I module median rises at 24 h *relative to housekeeping* under iP300w | `Preclinical-Cell`, bounded by the compositional caveat |
| The class-I module rises in absolute terms | **not established** — `Theoretical` at best |
| *NLRC5* does not lead the module when the driver program is suppressed | `Preclinical-Cell`, **weak** (gene at the detection floor) |
| *NLRC5* is not the lowest-expressed module member in CIC01/CIC02 | `Preclinical-Cell` |
| p300/CBP inhibition as an MHC-I priming route on the D1 branch | `Mechanistic` / forward-lane — **no clinical status claimed here**; iP300w is a tool compound, not a therapeutic, and nothing about human exposure follows from a 0.3 µM cell-culture concentration |
