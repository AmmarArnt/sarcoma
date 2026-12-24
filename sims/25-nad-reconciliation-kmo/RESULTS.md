# Sim 25 — The two NAD reconciliations night 7 left untested

**Night 8 of the nightly research lane · 2026-12-24 · branch `AmmarArnt/nightly-research-n8`**

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** Disease-level analysis only (`SCOPE.md`, ADR-0028). Published trial
> doses appear in prose as literature, never as a column.

**Data:** `MANIFEST.md` · **Grounding:** `grounding.tsv` (44/45 entities; `QPRT` unrecognised by the
`v1-lead` team and recognised by `v4-lead` in Sim 24) · **Pre-registration:** the docstrings of
`run_sim25.py` and `run_sim25_partC.py`, each committed before its own execution · **Logs:**
`run_log.txt`, `run_log_partC.txt` · **Verdicts:** `sim25_verdict.json`, `sim25C_verdict.json`

---

## 0. The two things to read if you read nothing else

**1. `L-NAD-feed` survives the hardest test available — and it is cut down to size by it.** Round-cell
lines really are more sensitive to the NAMPT inhibitor daporinad than the general drug-sensitivity of
those lines predicts, in **both GDSC arms independently** (residualised p = **6.6 × 10⁻⁴** and
**0.047**). But **round-cell lines are generally more drug-sensitive than average** (general-sensitivity
z **−0.33** and **−0.45** vs pan-cancer +0.06), and removing that takes roughly **40% of night 7's
effect** with it (z −1.164 → −0.697; −0.923 → −0.556). And the context night 7 never computed is
deflationary: **daporinad ranks 27th of 375 and 48th of 286 compounds by round-cell selectivity** —
top decile, not exceptional, and **two to three times less selective than talazoparib, olaparib,
niraparib, irinotecan and SN-38**, which are the PARP and TOP1 classes this repo already knows about
through SLFN11. **Sim 25 independently rediscovers the SLFN11/PARP–TOP1 axis as the strongest
round-cell selectivity signal in GDSC, with NAMPT inhibition well below it.**

**2. `L-NAD-kmo` splits into a strengthened observation and a killed mechanism — and the register's
"fusion-agnostic" label on it is WRONG.** The specificity check night 7 asked for passes emphatically:
*KMO* is **round-cell-specific, not pan-sarcoma** (median **4.822** vs **0.084** in 104 other bone and
soft-tissue sarcoma lines, p = **4.6 × 10⁻¹⁴**, **0/104** above the round-cell median). But the mechanism
fails from three directions at once, and the third is the one that matters most to this case:
**all three CIC-DUX4 lines are *KMO*-null** (0.345 / 0.642 / 0.227 vs Ewing median 5.138; **23/24 Ewing
lines above 1.0, 0/3 CIC-DUX4**, complete separation — CIC max 0.642 < Ewing min 0.678). Night 7 logged
this row as *"Fusion-agnostic, unlike `L-NAD-feed`"*. **It is the most fusion-contingent result in the
NAD lane, more so than `L-NAD-feed`, where the single CIC-DUX4 line was merely less sensitive.**

---

## 1. Part A — is the daporinad selectivity a general-sensitivity artefact?

**The reconciliation night 7 never named.** The register listed 21-day adaptation, the NAPRT bypass and
off-target activity. It did not consider that round-cell lines might simply be more sensitive to
everything in GDSC, which would make the whole reading an artefact. That is the cheapest and most
dangerous alternative, so it is the one tested first.

| Criterion | Statement | Outcome |
|---|---|---|
| **K-25-A0** | merge adequacy, **evaluated FIRST** | **PASSES exactly.** GDSC1 round-cell median ln(IC50) = **−6.146**, reproducing Sim 23 to three decimals. |
| **K-25-A1** | the selectivity is a general-sensitivity artefact | **Does not fire — in both arms independently.** |
| **K-25-A2** | selectivity rank among all compounds (context, not a kill) | **Reported, and deflationary.** |
| **K-25-B1** | the NAPRT bypass does not behave as published | **Does not fire.** |
| **K-25-B2** | NAPRT explains the round-cell effect | **Reported; it does not.** |

### The numbers

| | GDSC1 | GDSC2 |
|---|---|---|
| round-cell lines / pan | 21 / 627 | 16 / 397 |
| baseline from | 378 drugs × 968 lines | 286 drugs × 967 lines |
| **raw** daporinad z, round-cell vs pan | **−1.164** vs −0.027, p = **3.3 × 10⁻⁶** | **−0.923** vs −0.190, p = **2.7 × 10⁻⁵** |
| **general sensitivity** itself, round-cell vs pan | **−0.331** vs +0.063 | **−0.454** vs +0.060 |
| **residualised** daporinad z | **−0.697** vs −0.081, p = **6.6 × 10⁻⁴** | **−0.556** vs −0.202, p = **0.047** |
| selectivity rank, raw / residualised | **27** / **33** of 375 | **48** / **47** of 286 |

**The honest reading.** The effect is real and survives the correction twice, but **about 40% of it was
the lines being generally drug-sensitive**, and in GDSC2 the residualised effect sits at p = 0.047 — at
the edge. **"Selectively, dramatically sensitive" (night 7's wording) should become "selectively
sensitive, in the top decile of screened compounds, behind the PARP and TOP1 inhibitors."**

The compounds that beat it, in both arms, are the same classes:

| GDSC1 top residualised-selective | Δ resid | | GDSC2 | Δ resid |
|---|---|---|---|---|
| Talazoparib | **−1.893** | | Talazoparib | **−1.500** |
| PARP_9482 | −1.587 | | Olaparib | −1.468 |
| SB52334 | −1.336 | | Niraparib | −1.440 |
| Linsitinib | −1.332 | | Linsitinib | −1.227 |
| Olaparib | −1.310 | | Schweinfurthin A | −1.182 |
| PARP_0108 | −1.221 | | Irinotecan | −1.049 |
| Pemetrexed | −1.157 | | BEN | −0.983 |
| YM201636 | −1.137 | | SN-38 | −0.968 |
| *(Daporinad: −0.616, rank 33)* | | | *(Daporinad: −0.354, rank 47)* | |

**This is a convergence, not a digression.** Sim 14 established that Ewing lines are *SLFN11*-high (97.7th
pan-cancer percentile, above SCLC's 65.7). PARP and TOP1 inhibitors are the drug classes *SLFN11*
sensitises to. **An unbiased selectivity scan of 375 and 286 compounds puts exactly those classes at the
top in round-cell lines, with no knowledge of SLFN11 used in the ranking.** It also re-states
`L-V4-FHV1`'s unresolved objection in sharper form: the classes GDSC says are most round-cell-selective
are **not the alkylators**, and alkylators are what the clinical course of this phenotype responded to.

### The NAPRT bypass behaves exactly as published — and that makes night 7's caveat sharper

`NAPRT` expression predicts daporinad **resistance** across all screened lines: Spearman **+0.178**
(n = 645, one-sided p = **2.7 × 10⁻⁶**) in GDSC1 and **+0.207** (n = 412, p = **1.2 × 10⁻⁵**) in GDSC2.
The nicotinic-acid rescue (**PMID 20515945**, *Mol Cancer Ther* 2010, verified live 2026-12-24) is
visible in the very dataset the sensitivity claim comes from.

**And round-cell lines carry MORE of the bypass enzyme than average** — `NAPRT` **5.601** vs **4.899**
log2(TPM+1) — **while still being more sensitive.** Night 7 fired K-A3 on NAPRT being intact and
concluded that "a plate with no nicotinic acid probably overstates the in-vivo window." **Tonight makes
that concern stronger, not weaker: these cells are sensitive despite being NAPRT-high, so the
nicotinic-acid-free plate is doing more work than a NAPRT-low cohort would need it to.** Within the
NAPRT-high stratum the round-cell effect persists (GDSC1 p = 0.033, n = 5; GDSC2 p = 0.173, n = 3) —
**n = 5 and n = 3, a direction and not a result.** The NAPRT-low stratum had too few round-cell lines to
test at all, because round-cell lines are nearly all NAPRT-high.

**GDSC media vitamin-B3 composition remains unverified** — carried forward from night 7 as an unmeasured
modifier, not resolved.

---

## 2. Part B — `L-NAD-kmo`: specific, but not entered, not engaged, not needed

| Criterion | Statement | Outcome |
|---|---|---|
| **K-25-C0** | merge adequacy, **evaluated FIRST** | **PASSES exactly** — *KMO* round-cell median **4.822**, reproducing Sim 23. |
| **K-25-C1** | the elevation is a **pan-sarcoma** artefact | **Does not fire, emphatically.** |
| **K-25-D1** | the pathway has **no entry step** | **FIRES, as pre-registered.** |
| **K-25-E1** | the axis is not functionally engaged | **"Does not fire" — and the criterion is badly specified. See §2.3.** |
| **K-25-F1** | the elevation is **not load-bearing** | **FIRES.** |
| **K-25-G** | tryptophan→NAD de-novo route as a third bypass | **Self-falsified in the same run.** |

### 2.1 Specificity — the check night 7 asked for, and it passes

| Cohort | n | *KMO* median log2(TPM+1) |
|---|---|---|
| **Round-cell (Ewing + CIC-DUX4)** | 27 | **4.822** |
| Other bone / soft-tissue sarcoma | 104 | **0.084** |
| Non-sarcoma | 1,542 | 0.176 |

**p = 4.6 × 10⁻¹⁴** vs other sarcoma, and **0 of 104** other-sarcoma lines sits above the round-cell
median. **The elevation is a property of this lineage, not of sarcoma.** That is a genuine second
independent night on the observation — a new comparator cohort and a different null model — and it moves
the expression claim up, not down.

### 2.2 …but the pathway has no entry step, and that was pre-registered as the likely outcome

| Gene | round-cell | other sarcoma | non-sarcoma | round-cell lines below floor (1.0) |
|---|---|---|---|---|
| **IDO1** | 0.367 | 0.176 | 0.070 | **20/27** |
| **IDO2** | 0.000 | 0.000 | 0.000 | **27/27** |
| **TDO2** | 0.151 | 0.678 | 0.163 | **20/27** |
| AFMID | 5.681 | 5.032 | 5.014 | 0/27 |
| **KYNU** | 0.138 | 0.362 | 1.254 | **26/27** |
| **KMO** | **4.822** | 0.084 | 0.176 | 4/27 |
| **HAAO** | 0.070 | 0.163 | 0.098 | **23/27** |
| **QPRT** | **5.163** | 3.574 | 3.881 | 3/27 |
| ACMSD | 0.057 | 0.029 | 0.057 | 27/27 |
| AHR | **2.108** | 3.404 | 3.519 | 4/27 |

**K-25-D1 fires: `IDO1`, `IDO2` and `TDO2` are all at floor.** Tryptophan enters the kynurenine route
only through those three. **In the state these lines are in, round-cell cells cannot make kynurenine
themselves** — so a *tumour-intrinsic* kynurenine→AHR route is unsupported, and *KMO* would at most be
consuming kynurenine made elsewhere.

**And the middle of the pathway is missing too**: `KYNU` (26/27 below floor) and `HAAO` (23/27). So the
profile is **high KMO and high QPRT with no entry and no middle** — the enzymes at the two ends of a
pathway whose interior is absent.

**`AHR` itself is LOWER in round-cell lines** (2.108) than in other sarcoma (3.404) or non-sarcoma
(3.519). The receptor the mechanism runs through is under-expressed in exactly the lineage carrying the
elevated enzyme.

### 2.3 A criterion I wrote badly, and the honest reading it would have hidden

**K-25-E1 "does not fire"** on its literal terms: Spearman of *KMO* against the AHR-target score across
1,673 lines gives **rho = +0.063, p = 0.0104**. **That is a statistically significant and biologically
negligible correlation**, significant only because n = 1,673. Taken at face value it would license the
sentence *"the kynurenine–AHR axis is functionally engaged"*, which the rest of the data contradicts:

- **within round-cell lines the correlation is NEGATIVE and non-significant** — rho **−0.179**, p = 0.37
  (n = 27), which is the cohort the claim is actually about;
- the **AHR-target score is LOWER in round-cell lines** (2.583) than in other sarcoma (3.533) or
  non-sarcoma (3.523);
- **`AHR` itself is lower** (§2.2).

**The honest verdict is that the axis is not engaged in these cells — if anything it is less engaged than
in other lineages — and the criterion as written could not say so.** This is the **fourth badly-specified
threshold in four nights** (night 5's `K3-pr-C`, night 7's `K-A2`, tonight's `K-24-A1` power problem and
this one). The failure mode here is new: **a significance test on a very large n, where the effect size
was never bounded.** *Write the effect size into the criterion, not only the p-value.*

### 2.4 Function, to the limit of what in-silico reaches: *KMO* is not a dependency

**K-25-F1 fires.** Control first: *KMO* has a non-trivial pan-cancer spread (sd 0.110), so the test is
evaluable.

| Gene | pan-cancer mean | round-cell mean | round-cell < −0.5 | p (round-cell more dependent) |
|---|---|---|---|---|
| **KMO** | +0.0432 | **+0.0329** | **0/27** | **0.284** |
| QPRT | −0.0087 | +0.0463 | 0/27 | 0.995 |
| IDO1 | +0.0264 | +0.0355 | 0/27 | 0.586 |
| AHR | +0.0423 | +0.0604 | 1/27 | 0.759 |
| **NAMPT** | −0.4357 | **−0.4690** | **8/27** | **0.148** |
| NAPRT | −0.1396 | −0.1143 | 0/27 | 0.826 |

**The 99.5th-percentile expression buys no fitness requirement in culture.** And `NAMPT` **reproduces
night 7's non-selective CRISPR read on a different test framing** (one-sided Mann-Whitney, p = 0.148,
rather than night 7's p-and-effect-size conjunction that missed its bar by 0.0024) — **so that half of
`L-NAD-feed`'s internal disagreement is confirmed, not explained away.**

**This is a functional readout and it is not the functional readout the register asked for.** Night 7
named "kynurenine, an AHR target signature, or NK co-culture". **No kynurenine was measured, no NK assay
was run, and neither is obtainable from public data in this lane.** Gene-effect is fitness in culture
under chronic knockout — it speaks to requirement, not to secreted-metabolite immunosuppression, which
is the mechanism actually claimed.

### 2.5 K-25-G falsified itself in the same run

The cross-link hypothesis was that KMO + QPRT give these cells a **third NAD route** — tryptophan → …
→ quinolinate → NaMN — independent of NAMPT salvage and the NAPRT bypass, which would be a further reason
the acute and chronic NAMPT phenotypes disagree. **It does not hold: `KYNU` and `HAAO` sit at the floor,
so the route is broken in its middle**, and the script's own route check returns `False`. **Recorded as a
hypothesis that died on the data that was meant to support it**, which is cheaper than carrying it a
night.

---

## 3. Part C — the correction that reframes everything above

**Part B's K-25-D1 looked like a refutation of PMID 43161291 and is not one.** Reading that paper's
abstract live (Carreño-Gonzalez *et al.*, *Signal Transduct Target Ther* 2026;11:543, PMID **43161291**,
verified 2026-12-24) shows the mechanism is explicitly **state-dependent**:

> "Low EWSR1::ETS states foster tryptophan catabolism and accumulation of the endogenous AHR agonist
> kynurenine, which in turn promotes an immunosuppressive tumor microenvironment characterized by
> impaired natural killer (NK) cell cytotoxicity…"

DepMap lines grow in the **fusion-HIGH, proliferative** state. A floor-level IDO1/TDO2 there is what the
paper predicts, not evidence against it. **So Part B characterises the baseline state and adjudicates
nothing.** The question that adjudicates it is: **does the entry step rise when fusion activity falls?**

**GSE291060** answers it — an EWS::FLI1 **degron titration**, 6 dose levels (0 → 150 nM) × 10 samples
each on-treatment, built for exactly this axis and not for this question.

### Disclosed before the run, not discovered after (ADR-0026)

**GSE291060 shares two authors with PMID 43161291 — Florencia Cidre-Aranaz and Thomas G. Grünewald.**
It is **not a fully independent source.** It is usable because it is a different experiment for a
different purpose (plasticity, PMID 41484205) in which the kynurenine axis was not the question. A second
correlation: the clones are A673-derived (A2.2, B3.1), and **A2.2 is the same clone behind GSE291134,
which night 5 used for `L-V34-HLAB`. The cell background in this lane has still never left A673 on this
axis.**

| Criterion | Statement | Outcome |
|---|---|---|
| **K-25-H0** | fusion-activity adequacy, **evaluated FIRST** | **PASSES.** `NR0B1` **−3.100**, `NKX2-2` **−2.871** in the top arm vs 0 nM; max \|housekeeping\| **0.422**. `NR0B1` falls monotonically across all six doses (3.366 → 0.601). |
| **K-25-H1** | the entry step is **not inducible** | **Does not fire** — `IDO1` rises (rho **+0.303**, p = **0.019**, 0.053 → 0.614). ⚠ **Heavily discounted: see below.** |
| **K-25-H2** | ***KMO* collapses with fusion loss** | **FIRES** — rho **−0.435**, p = **5.2 × 10⁻⁴**, 0.381 → 0.038. |
| **K-25-H3** | the AHR output does not follow | **Does not fire** — AHR-target score rho **+0.519**, p = **2.2 × 10⁻⁵**; `AHR` itself **+2.72** (rho +0.799, p = 2.0 × 10⁻¹⁴); `CYP1B1` **+4.58** (rho +0.827, p = 4.1 × 10⁻¹⁶). |

### What this means, read against itself

**The pathway is never complete in either state, and that is the night's cleanest pre-registered kill.**

| | fusion-HIGH (0 nM) | fusion-LOW (150 nM) | direction |
|---|---|---|---|
| `IDO1` (entry) | 0.053 | 0.614 | **up**, p = 0.019 |
| `TDO2` (entry) | 0.367 | 0.293 | down, ns |
| `KYNU` (middle) | 0.188 | 2.992 | **up**, p = 6.0 × 10⁻⁵ |
| **`KMO`** | **0.381** | **0.038** | **DOWN**, p = 5.2 × 10⁻⁴ |
| `HAAO` | 1.999 | 0.105 | **DOWN**, p = 9.5 × 10⁻⁷ |
| `QPRT` | 3.363 | 2.114 | down, ns |
| `AHR` | 2.300 | 5.024 | **up**, p = 2.0 × 10⁻¹⁴ |
| `CYP1B1` | 1.987 | 6.571 | **up**, p = 4.1 × 10⁻¹⁶ |

**In the fusion-high state there is KMO and QPRT but no substrate. In the fusion-low state there is
substrate and no KMO.** K-25-H2's pre-registered consequence was written before the run — *"the pathway
can never be assembled in either state and the lead dies from the other end"* — and it fired.

**Three discounts that must travel with this, the first of them large:**

1. **The housekeeping drift is not negligible.** `GAPDH` rises **+0.42** (rho +0.732, p = 3.0 × 10⁻¹¹)
   and `ACTB` **+0.39** across the gradient. **`IDO1`'s +0.80 is only about twice that**, so **K-25-H1's
   "does not fire" is weak**: the entry-step induction is **not confidently separable from the
   normalisation drift**. `CYP1B1` (+4.58), `AHR` (+2.72), `KYNU` (+2.80), `HAAO` (−1.89) and `KMO`
   (−0.19 against a *rising* baseline, so worse than it looks) are the movements that clear the drift.
   **This is night 7's Part-D depth confound recurring, and it is applied here rather than re-learned.**
2. **The AHR target set splits.** `CYP1B1` and `NQO1` rise; **`CYP1A1` FALLS** (−0.197, rho −0.495) and
   `TIPARP` falls. **CYP1A1 is the most canonical AHR target**, so "AHR pathway activation" is supported
   by the receptor and by CYP1B1/NQO1 and contradicted by CYP1A1/TIPARP. Reported as split.
3. **Absolute levels stay low.** `IDO1` at 0.614 log1pCPM is still close to nothing. **Induction is not
   sufficiency**, and nothing here measured kynurenine.

### The adequacy check I did not pre-register, and had to run

**Is A673 a legitimate model for a KMO claim?** If A673 were KMO-null, Part C could say nothing about
KMO. Checked against DepMap:

**A673 *KMO* = 4.635 log2(TPM+1), the 41st percentile of the 27 round-cell lines, round-cell median
4.822.** A673 is KMO-positive and near the middle. **The check passes and Part C's KMO result stands.**
Disclosed alongside it: A673 has the **highest `KYNU` (1.064) and near-highest `HAAO` (2.488)** of any
round-cell line, so it is *atypical on the mid-pathway* — in the direction that would make the pathway
look **more** complete, not less. **The collapse result is therefore conservative.**

---

## 4. The driver split — the correction with the largest consequence

Checked post-hoc, after Part C, because Part C forced the question of which lines the KMO claim covers:

| Gene | Ewing median (n = 24) | **CIC-DUX4 values (n = 3)** | Ewing ≥ 1.0 | CIC ≥ 1.0 | p |
|---|---|---|---|---|---|
| **KMO** | **5.138** | **0.345 / 0.642 / 0.227** | **23/24** | **0/3** | 3.4 × 10⁻⁴ |
| **QPRT** | **5.424** | **0.696 / 0.043 / 0.163** | **24/24** | **0/3** | 3.4 × 10⁻⁴ |
| AFMID | 5.674 | 5.483 / 5.774 / 5.694 | 24/24 | 3/3 | 0.457 |
| IDO1 | 0.373 | 0.000 / 0.014 / 0.000 | 7/24 | 0/3 | 0.009 |
| TDO2 | 0.220 | 0.043 / 0.000 / 0.000 | 7/24 | 0/3 | 0.017 |
| AHR | 2.243 | 0.506 / 1.778 / 3.057 | 21/24 | 2/3 | 0.256 |
| NAMPT | 4.864 | 5.678 / 5.589 / 6.216 | 24/24 | 3/3 | 0.923 |
| **NAPRT** | **4.991** | **3.786 / 0.888 / 1.251** | 24/24 | 2/3 | **0.001** |

**Complete separation on *KMO*: CIC-DUX4 maximum 0.642 < Ewing minimum 0.678.** p = 3.4 × 10⁻⁴ is the
floor achievable at n = 24 vs 3, so the p-value means separation rather than magnitude.

**Two consequences, and the second is new tonight:**

1. **`L-NAD-kmo` is not fusion-agnostic.** The register's night-7 row says *"Fusion-agnostic, unlike
   `L-NAD-feed`."* **That must be corrected.** On the D1 branch — one of the two joint-highest driver
   posteriors — the node is **absent**, not merely weaker. Golden rule 9 applies to it in its strongest
   form.
2. **`NAPRT` is low on the CIC-DUX4 branch** (0.888 and 1.251 in two of three lines, vs Ewing 4.991,
   p = 0.001). Since tonight confirmed `NAPRT` predicts daporinad **resistance**, this predicts
   CIC-DUX4 lines should be **more** NAMPT-inhibitor-sensitive, not less — **yet TE441T was the least
   sensitive line in its GDSC arm.** n = 1 on the pharmacology side and n = 3 on the expression side.
   **Recorded as a tension, not resolved, and flagged as the sharpest cheap experiment in the lane.**

---

## 5. Perishable facts, re-verified live tonight (2026-12-24) — do not carry unchecked

| Item | Status as read tonight |
|---|---|
| `NCT07107126` (RPT1G, oral selective NAMPT inhibitor) | **RECRUITING**, phase 1, AML / MDS, last update **2026-03-23** |
| `NCT02702492` (KPT-9274 + niacin ER ± nivolumab) | **TERMINATED**, phase 1, last update 2024-10-03 — **R5 sponsor/strategy, explicitly not R1** |
| `NCT04281420` (ATG-019 ± niacin ER) | **TERMINATED**, phase 1, last update 2024-04-27 — **R5** |
| `NCT04914845` | **COMPLETED**, phase 1, AML, last update **2026-01-07** |
| `NCT03921879` (OT-82) | **UNKNOWN**, last update **2020-10-22** |
| **NAMPT inhibitor / NR / NMN trial in any sarcoma** | **ZERO.** `ClinicalTrials.gov` v2 returns 0 for `NAMPT inhibitor sarcoma`, `nicotinamide riboside sarcoma`, `nicotinamide mononucleotide sarcoma` and `daporinad`. |
| PMIDs cited here | **43161291**, **28160567**, **20515945**, **29129787**, **42231576** — all four fields (date, journal, title) retrieved live from NCBI tonight |

Two date corrections against night 7's record, both trivial and both recorded rather than silently
overwritten: `NCT07107126` reads 2026-03-**23** (night 7: 03-25) and `NCT03921879` reads 2020-10-**22**
(night 7: 10-23). **The NAMPT-inhibitor class remains F4, not dead.**

---

## 6. What I could not establish

- **No metabolite was measured anywhere in this sim** — no kynurenine, no 3-hydroxykynurenine, no
  quinolinate, no NAD⁺, no NMN, no NR, no tryptophan. Every result is transcript, gene effect or drug
  response.
- **No NK assay, no AHR reporter, no isotope tracing.** The "functional" readouts here are CRISPR fitness
  and transcriptional output, which are not the mechanism PMID 43161291 claims.
- **Part C is one cell background (A673-derived) and shares two authors with the paper it tests.** Both
  are disclosed above and neither is fixable from public data tonight.
- **n = 3 CIC-DUX4 lines** carries the entire driver-split result. It is complete separation on a tiny
  denominator.
- **GDSC media vitamin-B3 composition is still unverified**, so the NAPRT/nicotinic-acid argument remains
  an inference about culture conditions rather than a measurement of them.
- **`L-NAD-feed`'s CIC-DUX4 gap is not closed.** Tonight's GEO and SRA sweeps found **no**
  NAMPT-inhibitor response data in any CIC-rearranged model (`handoff/source-sweep-2026-12-24.md`), and
  **PRISM Repurposing is still behind `depmap.org`'s JS bot gate — six nights now.**
- **Nothing here says anything about whether any person should take anything.** It is a statement about
  enzyme expression and drug response in cell lines.

---

## 7. What a further independent night would have to change

| Row | The specific open move | Why it is not a repeat |
|---|---|---|
| **`L-NAD-feed`** | The **CIC-DUX4 NAPRT-low prediction** in §4: NAPRT-low CIC-DUX4 lines should be *more* NAMPT-inhibitor-sensitive, and TE441T is not. Resolve it in any CIC-DUX4 model with pharmacology — PRISM if the gate opens, or published PDX data | a pre-registered, directional prediction on the branch the lead is missing, derived tonight and not yet tested |
| **`L-NAD-kmo`** | **Kynurenine or 3-hydroxykynurenine measurement**, or an AHR reporter, in a fusion-low round-cell model. No public dataset in this lane's reach supplies either | tonight is the third consecutive expression/transcript night; the mechanism needs a metabolite |
| **`L-NAD-kmo`** | What *is* KMO doing, if the pathway is broken on both sides? **KMO-high + KYNU-low implies 3-hydroxykynurenine accumulation**, which is redox-active in its own right | a different mechanistic hypothesis from the one that died, with its own falsifier |
| **NEW — PARP/TOP1 selectivity** | The unbiased scan put talazoparib, olaparib, niraparib, irinotecan and SN-38 at the top in round-cell lines, 2–3× above daporinad. **`L-V4-FHV1` asked whether SLFN11 predicts *alkylator* sensitivity and was STALLED; this is the complementary question with data that exists** | an unanticipated result from a compound ranking carried as context |
| **`L-NAD-immune`** | Any readout in a sarcoma model — the whole arm is still P3/P4 | unchanged from night 7; nothing tonight touched it |

---

*Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
recommendation.*
