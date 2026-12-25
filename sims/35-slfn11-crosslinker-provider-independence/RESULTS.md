# Sim 35 — `L-V4-FHV1` on an independent source, and what the source change actually showed

**Night 12 · 2026-12-25 · GDSC release 8.5 (Sanger/MGH) × DepMap Public 24Q4 (Broad)**

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** This measures a gene–drug rank association in cultured cell lines. It says
> nothing about any person, any regimen, or any treatment decision.

---

## 0. The one-paragraph answer

**Priority 1 — "change the SOURCE for `L-V4-FHV1`" — is PARTLY MET, and the part that was met is not the
part the lead needed most.** The source change worked: *SLFN11*'s association with **topoisomerase-I
inhibitors** replicates emphatically on a completely independent provider, panel and expression source
(class median rho **+0.4852**, 3/3 compounds at p < 1 × 10⁻²⁷), **and it is STRONGER in sarcoma lines than
pan-cancer — rho +0.7838 across 25–28 sarcoma-lineage lines, 3/3 significant — which is the first time any
night has put this association in sarcoma material at all, because NCI-60 contains no sarcoma line.** But
**the index claim — directly-acting alkylators — could barely be tested here**: GDSC 8.5 contains **one**
adequately-screened interstrand crosslinker (mitomycin-C, GDSC1 only), and it sits in the arm whose
positive-control gate **failed on a bar that was unreachable by construction**. **And a post-hoc check
found that the confound night 11 declared "does not exist" DOES exist on this source** — Spearman(*SLFN11*,
general drug sensitivity) = **+0.17 / +0.16, p ≈ 10⁻⁵ over ~714 lines**, against **−0.0073 / +0.0080,
p ≈ 0.95** in NCI-60. **The absence of that confound is a property of NCI-60, not of *SLFN11*.**

**Net effect on the lead: arm (a) does NOT get a second independent night from this run, and one of
night 11's headline sentences must be re-written.**

---

## 1. What was declared before the run (ADR-0030)

Reproduced from the script docstring, which is the authoritative copy.

**Estimators, by name.** `z_within_drug` = per-`DRUG_ID` z-score of `LN_IC50`, **centre = mean, scale =
sd(ddof=0)**. **Sign convention: `sensitivity = −z_within_drug`, so a positive rho means *SLFN11*-high is
MORE sensitive** — the same convention nights 10–11 used, stated because inverting it would invert every
verdict. `gen_sens(line)` = aggregation of that line's `z_within_drug` across every compound it was
screened against, **computed BOTH as `mean` and as `median` and both reported**, because that exact choice
moved a conclusion on nights 8–10. `sens_resid = −(z_within_drug − gen_sens)`. Contrast statistic =
**Spearman rank correlation**; class summary = **median of per-compound rho**. **No pseudocount** —
there is no ratio and no log of a count anywhere in this script.

**Thresholds, each with its anchor.** Adequacy: `frac(LN_IC50 > ln(MAX_CONC)) < 0.50`, anchored on
night 4's observed **0.97–1.00** for the regimen alkylators in GDSC and night 9's 0.974 for
cyclophosphamide — a deliberately loose bar, with **the exact fraction printed for every compound**.
Significance: **p < 0.05, two-sided, uncorrected; no multiple-testing correction applied and none
pre-registered.** Minimum n per correlation: **15 lines**.

**Detection floor.** DepMap log2(TPM+1), floor **0.0**. **112 models sit at it and were KEPT** — they are
the informative low end of the predictor and dropping them would bias every correlation upward.

---

## 2. The pre-registered criteria and what they returned

| Criterion | GDSC1 | GDSC2 |
|---|---|---|
| **K-35-A0** — TOP1 positive-control gate (median rho > 0 **and** ≥ 3 compounds at p < 0.05) | **FAIL → ARM NOT TESTABLE.** Median rho **+0.4331**, **2/2** adequate compounds significant — but only **2** adequate TOP1 compounds exist in GDSC1, so **the bar was UNREACHABLE BY CONSTRUCTION** | **PASS.** Median rho **+0.4852**, **3/3** adequate compounds significant (camptothecin +0.4852 p = 2.2 × 10⁻⁴³; topotecan +0.5111 p = 4.6 × 10⁻³⁸; LMP744 +0.4411 p = 1.1 × 10⁻²⁷) |
| **K-35-B1** — crosslinker class at or below the negative-control band | **does NOT fire** (mitomycin-C **+0.3128** raw / **+0.2345** residualised vs band 0.0795 / 0.0606) — ⚠ **but the arm gate failed, so this supports NO verdict**, and the class is **one compound** | **NOT EVALUABLE — zero adequate crosslinker compounds.** Mitomycin-C is absent from GDSC2 and the platinums sit at **0.76–0.85** above max concentration |
| **K-35-B2** — crosslinker rho negative (would CONTRADICT CellMiner) | does not fire | **NOT EVALUABLE** |
| **K-35-C1** — FH-N10.1's falsifier: monofunctional methylators ≥ crosslinkers | **NOT EVALUABLE** — zero adequate monofunctional compounds (temozolomide 0.984 above max conc) | **NOT EVALUABLE** — neither side has an adequate compound |
| **K-35-D1** — the sarcoma leg | TOP1 median rho_sarcoma **+0.3605** (n = 27); **mitomycin-C +0.6300, p = 7.4 × 10⁻⁴, n = 25** — ⚠ under the gate caveat | **TOP1 median rho_sarcoma +0.7838, 3/3 significant** — camptothecin **+0.8254** (p = 6.5 × 10⁻⁸, n = 28), LMP744 **+0.7838** (p = 3.6 × 10⁻⁶, n = 25), topotecan **+0.7285** (p = 3.6 × 10⁻⁵, n = 25) |
| **K-35-E1** — estimator robustness | B1 invariant across all three estimators; C1 not evaluable | **NOT EVALUABLE — no evaluable leg** |
| **K-35-F1** — prodrug sanity (one-directional by construction) | — | **Cyclophosphamide reads `frac_above_max_conc` = 1.000 — 100% of lines never reach IC50**, reproducing night 4 and night 9 exactly. ⚠ **And it still returns rho +0.1593 at p = 2.2 × 10⁻⁵** |

### 2.1 The cyclophosphamide datum is the most useful control in the table

**A compound that cannot act in a plate returns a statistically significant positive rho.** Night 4 found
exactly this on an AUC-based statistic (*"cyclophosphamide, which cannot act in a plate, still returns
q = 1.7 × 10⁻⁴"*); this reproduces it on a rank statistic, a different arm and a different expression
source. **That bounds how much any single significant rho in this resource is worth**, and it is the
reason the adequacy gate is evaluated before anything else rather than alongside it.

It is also the pharmacology of the revised `regimen-timing-analysis.md` §1, arrived at from the other
direction: **no plate has hepatic CYP activation**, so an oxazaphosphorine is screened as an inert
prodrug and a correlation computed on its extrapolated fit is an artefact of curve fitting, not biology.

---

## 3. The post-hoc finding, and it is the most consequential thing in this run

> ⚠ **POST-HOC. NOT PRE-REGISTERED.** Added after the first execution, because the negative-control classes
> moved from **+0.12 raw to ≈ −0.01 residualised**, which is the opposite of night 11's observation in
> NCI-60. Labelled post-hoc here, in the script, and in the manifest.

**Spearman(*SLFN11*, per-line general drug sensitivity):**

| Source | `mean` estimator | `median` estimator | n lines |
|---|---|---|---|
| **NCI-60 / CellMiner** (night 11, `K-33-A0`) | **+0.0080**, p = 0.952 | **−0.0073**, p = 0.956 | 60 |
| **GDSC1** (this run) | **+0.1688, p = 5.9 × 10⁻⁶** | **+0.1628, p = 1.3 × 10⁻⁵** | 713 |
| **GDSC2** (this run) | **+0.1560, p = 2.8 × 10⁻⁵** | **+0.1598, p = 1.8 × 10⁻⁵** | 714 |

**Night 11's sentence — "the confound night 10 named as the single most valuable addition DOES NOT
EXIST" — is true of NCI-60 and false of GDSC.** It must be written as **"the confound does not exist *in
NCI-60*"**. On GDSC, *SLFN11*-high lines **are** generally more drug-sensitive, at rho ≈ +0.16 over ~714
lines.

**What this does and does not do to the lead.**

- It does **not** refute the association: it **survives residualisation in both arms** here, exactly as it
  did in NCI-60. Mitomycin-C goes +0.3128 → +0.2345; GDSC1's TOP1 class +0.4331 → +0.3992; and **GDSC2's
  TOP1 class goes UP, +0.4852 → +0.5302** — so residualisation is not uniformly deflationary even where
  the confound is real.
- It **does** remove night 11's framing that the confound is a non-issue. Whether residualisation matters
  is a **property of the panel**, and this lane now has it measured in two panels that disagree.
- It makes the negative controls **behave better after residualisation than before**: GDSC2's tubulin class
  sits at **+0.1240 raw** (several compounds at p < 0.05, which would read as a false positive on the raw
  statistic) and **−0.0073 residualised**. **On GDSC, the raw statistic is the misleading one.** That is
  the reverse of the reading night 11 took from NCI-60, where residualisation left the negatives flat.

---

## 4. The sarcoma leg — the hard bound, addressed

`L-V4-FHV1` has carried the same bound for two nights: ***NCI-60 contains no round-cell line and no
sarcoma line of any kind.*** This run has **35 sarcoma-lineage lines** with both a Sanger model ID and a
*SLFN11* value, of which **25–28 are screened per compound**, and **11 are round-cell (10 Ewing +
1 CIC-DUX4)**.

In GDSC2, restricted to those lines, the TOP1 class median rho is **+0.7838** — **higher than the
pan-cancer +0.4852 in the same arm** — with **3/3 compounds significant** at n = 25–28. In GDSC1,
**mitomycin-C reads +0.6300, p = 7.4 × 10⁻⁴** in 25 sarcoma lines, against +0.3128 pan-cancer.

**Three reasons not to over-read this, all of which apply.**

1. ⚠ **It is a subset of the same screen, not an independent cohort.** A stronger correlation in a
   25-line subset of a 714-line panel is one dataset, and the subset was not pre-specified as a
   replication cohort.
2. ⚠ **Sarcoma ≠ round-cell sarcoma ≠ this phenotype.** The 35 lines are mostly osteosarcoma,
   rhabdomyosarcoma, liposarcoma and leiomyosarcoma; **11 are round-cell and exactly ONE is CIC-DUX4.**
   Under **ADR-0029** an unsplit statement over this set is a **sarcoma/P2** claim at best, and nothing
   here is split by driver branch — **n = 1 on the D1 branch cannot be split.**
3. ⚠ **The standing CD44-persister caveat applies in full.** Every line here is a cultured, CD99-high,
   chemo-sensitive-bulk model, systematically biased away from the persister reservoir.

**But it does retire one specific sentence:** *"this association has never been measured in a sarcoma
line"* is no longer true, and the direction in sarcoma lines is **favourable and significant**.

---

## 5. Defects found in the first execution, and why they are reported rather than quietly fixed

**The first run of this script emitted two FALSE verdicts.** A false *"does NOT fire"* is the most
dangerous output this lane can produce, so they are recorded.

- **D1 — an empty class read as a passing verdict.** In GDSC2 the crosslinker class is empty after the
  adequacy filter, so its median was `NaN`, and `NaN <= band` is `False` in Python — which printed as
  ***"does NOT fire — replicates on an independent source"*** for a class containing **zero compounds**.
  Fixed: a class with no evaluable compound now returns **`NOT EVALUABLE`**, and `fires` is `null`, not
  `false`. **Had this not been caught, this sim would have reported that the lead replicated on an
  independent source on the strength of an empty set.**
- **D2 — a Python truthiness bug.** `(x or 1.0) < ALPHA` with an attainable p-floor of **0.0** evaluated
  `0.0 or 1.0` to `1.0`, so legs whose strong verdict **was** reachable reported
  `strong_verdict_reachable: false`. Fixed with an explicit `is not None` test.
- **D3 — coverage.** Class summaries and the sarcoma leg were computed only for arms whose gate passed, so
  GDSC1's mitomycin-C numbers were never printed. Fixed: computed for every arm and printed **under an
  explicit gate caveat** where the gate failed.

**No declared threshold was moved.** All three are logic defects.

### 5.1 Threshold disclosure — the lane's running count goes to eight

**K-35-A0's "at least 3 compounds at p < 0.05" is UNREACHABLE in GDSC1 by construction**: that arm has
only **2** TOP1 compounds clearing the adequacy and minimum-n filters, so **no biology could have
satisfied the bar there.** This is the same class of error as night 11's **ADD-1** (a declared `p < 0.05`
unreachable at 3 v 3).

**It is reported exactly as declared and was NOT re-cut.** GDSC1 is `NOT TESTABLE` under its own gate, and
its numbers are printed under that caveat and support no verdict. What the script now additionally prints
is `n_adequate_class_compounds` and `bar_attainable`, so **the nature of the failure is visible rather
than being indistinguishable from a biological failure.**

### 5.2 A second disclosure, of the ADD-2 kind

This script's adequacy bar is a **max-concentration bar**. Under it, **cisplatin is INADEQUATE**
(0.68 / 0.74 / 0.76 above max concentration) and is excluded from every class summary — **while reading
rho +0.341 (p = 3.6 × 10⁻²⁰) and +0.383 (p = 4.8 × 10⁻²²)**. **Night 9 called cisplatin *adequate* using
an AUC-based framing.** **Both are true of the same data**; they are different bars; **neither is re-cut
here.** Every inadequate compound is printed with its values under `reported_not_counted` — **reported,
not counted.**

---

## 6. Sources searched, and what is still not searched (ADR-0026)

**Searched this run, by name:** **GDSC release 8.5**, both arms, **all 402 / 295 compounds enumerated**,
with every alkylating, crosslinking, topoisomerase, tubulin and HDAC compound identified and classified;
**DepMap Public 24Q4** expression and model annotation.

**Found:** mitomycin-C (GDSC1 only), cisplatin, oxaliplatin, temozolomide, dacarbazine, cyclophosphamide.

**NOT found in GDSC 8.5 — and this is a claim about the resource, not about the world:** **melphalan,
bendamustine, chlorambucil, carmustine, lomustine, thiotepa, mechlorethamine, uracil mustard, procarbazine,
streptozocin and ifosfamide are all ABSENT from GDSC release 8.5.** That is why NCI-60 was reached for in
the first place, and it means **GDSC cannot supply a second independent night for the directly-acting
alkylator class as a class** — only for mitomycin-C.

**Still not searched, and now the only named routes left for arm (a):** **NCI-ALMANAC** (⚠ note before
anyone spends a night on it: ALMANAC is screened on the **NCI-60 panel**, so it is **not independent on
data** even though it is a different study); **published PDX pharmacology for melphalan and bendamustine**;
and **GDSC/CTRP-independent sarcoma panels**. **PRISM** (JS bot gate, **ninth** night) and **CTRP**
(JavaScript SPA) remain **NAMED BLOCKS, not absences.**

**And the bound that no search fixes, restated:** `SLFN11 AND melphalan` and `SLFN11 AND bendamustine` each
return **ZERO** PubMed records (night 11, live). Independent replication for those two **cannot be found by
searching harder; it has to be generated.**

---

## 7. What I could not establish

1. **Whether the directly-acting alkylator class association replicates on an independent source.** GDSC
   contains one adequate crosslinker, in the arm whose gate failed. **One compound is not a class.**
2. **FH-N10.1's falsifier, again.** Night 10 asked for the crosslinker-vs-methylator partition in an
   independent resource; night 11 could only attempt it inside CellMiner (undecided by 0.0037); **this run
   establishes that GDSC cannot run it either** — temozolomide and dacarbazine sit at 0.97–1.00 above max
   concentration. **Two resources, two different reasons, no answer.**
3. **Anything about ifosfamide.** Absent from GDSC, unactivatable in any plate.
4. **Anything about the CIC-DUX4 branch.** **One** CIC-DUX4 line carries GDSC pharmacology (the same
   TE441T bound as `L-NAD-feed-naprt-cic`), and n = 1 cannot be split per ADR-0029.
5. **Whether the sarcoma-line enrichment is real or a subset artefact.** It was not pre-specified as a
   replication cohort and it is a subset of the same screen.
6. **Any clinical consequence of any of this.** Cell lines in plates.

---

## 8. What this does to the register

| Row | Before | After | Why |
|---|---|---|---|
| `L-V4-FHV1` (a) | 0.80, `EXPLORING`, **one** independent night | **0.80, unchanged — and the reason it did not move is the finding** | The source changed as priority 1 required, but the index class is **one adequate compound in a gate-failed arm**. The TOP1 **positive control** replicated; the **index claim** did not get its night. ⚠ **And night 11's "the confound does not exist" is now source-specific.** |
| `L-V4-FHV1` — hard bound | *"NCI-60 contains no sarcoma line of any kind"* | **Bound ADDRESSED, not removed** | 25–28 sarcoma-lineage lines, TOP1 rho_sarcoma **+0.7838**, 3/3 significant; mitomycin-C **+0.6300**. Still P2 at best, still 1 CIC-DUX4 line, still cultured bulk |
| `L-RC-ALKYLATOR-CROSSLINK` (FH-N10.1) | 0.30, forward lane | **0.30, unchanged** | Its falsifier is **NOT EVALUABLE in GDSC** as well as undecided in CellMiner. **Nothing moved it in either direction and it must not be written as if something did.** |
| **NEW:** `L-V4-FHV1-CONFOUND-SOURCE` | — | **0.90** that the measurement is right | Spearman(*SLFN11*, general sensitivity) is **+0.16/+0.17, p ≈ 10⁻⁵ in GDSC** and **−0.007/+0.008, p ≈ 0.95 in NCI-60**. A **methodology constraint**, not a biological lead |

---

*Sim 35, night 12, 2026-12-25. Real public data only; nothing downloaded this session; every checksum
computed in-session. Research simulation / hypothesis generation only — not medical advice, not a
diagnosis, not a testing or treatment recommendation.*
