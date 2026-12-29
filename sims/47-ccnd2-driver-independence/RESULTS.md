# Sim 47 — `CCND2`'s branch elevation is **driver-DEPENDENT**: the pre-registered kill criterion fired on a second, independent knockdown provider

**V1 (Rate Limiting) lane · night 18 · 2026-12-29 · `sims/47-ccnd2-driver-independence/`**

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation, and NOT about any individual** (`SCOPE.md`, normative). The unit of
> analysis is a disease phenotype. Nothing here is a therapy: a knockdown of a fusion in a cell line is
> an experiment, not a treatment, and nothing below says otherwise.
>
> **Driver status: UNRESOLVED, a coin flip** — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**,
> overlapping 90% CIs (Sim 13). Every CIC-DUX4-branch result below is therefore **driver-contingent**:
> it describes what is true *if* the driver is CIC-class, and that is about half the posterior.

---

## 0. The one-paragraph answer

Night 17 found an apparent collision: `CCND2` sits **above the Ewing maximum in all 3 DepMap CIC-DUX4
lines** (Sim 41) yet **does not fall** when CIC-DUX4 is knocked down in `IB120` (Sim 44, **+0.0926**).
Three hypotheses were pre-registered — (a) the elevation is driver-independent, (b) the knockdown arm is
underpowered or the array saturates, (c) the two observations measure different things. **Hypothesis (a)
is KILLED.** On **GSE248116 — a second, independent knockdown provider, two different lines (CDS1, CDS2),
two different siRNAs, a different laboratory and RNA-seq rather than an array — `CCND2` falls in 4 of 4
knockdown contrasts, median −1.2532** (`K-47-E1`, action gate `K-47-E0` passed **first**, 3 of 4
non-`CCND2` targets down, **0 of 3** housekeeping movers). The elevation itself is *more* robust than
before — it **replicates in 14 CIC-DUX4 primary tumours** with complete separation (Δ **+2.6274**, CIC
median 9.8525 above the comparator **maximum** 8.3135, Cliff's δ 0.9592) and **reproduces to 0.0001** in a
third resource (GSE165032, **+1.1001** against Sim 29's published **+1.10**). But it is a **downstream,
fusion-driven elevation, not an independent throttle.** Saturation was excluded inside arm B itself, so
what survives alongside (a)'s death is **hypothesis (c): `IB120` on this array is the discordant
observation, not the biology.** Separately, tonight's `UBE3A` literature item was put to three matrices:
`UBE3A` is **+0.2858 over the Ewing median but 0/3 above the Ewing maximum**, **−0.4737 (i.e. lower) on
the CIC side** in primary models, **does not move** on driver knockdown in either provider
(+0.1159, +0.1424), and is **a dependency in 0 of 27 Ewing CRISPR lines** (median gene effect **−0.0757**)
while the same read returns `BRD4` **−0.9514 in 27/27** and `CDK9` **−1.5709 in 27/27`. **This does not
refute the paper** — if UBE3A is essential in CIC::DUX4 sarcoma, that dependency is **fusion-specific and
invisible to every resource this lane can reach** (`n_both` on the CIC-DUX4 branch = **0**).

---

## 1. Why this run exists, and who wrote its criteria

The criteria for arms A and B descend from results **somebody else recorded first**:

- `L-V1-CDK-BRANCHDIFF` (night 16, 0.80) — `CCND2`/`CCNE1` above the Ewing maximum in all 3 CIC-DUX4
  lines, complete separation.
- `K-44-D0` (night 17) — the action gate that **passes 4 of 5**, with `CCND2` **+0.0926** the exception.
  **Say "4 of 5", never "5 of 5".**

Arms **E** and **F** exist because the **orchestrator relayed two further cached resources to this lane
mid-run** (GSE248116, GSE165032). That relay is the reason this run has a real falsifier rather than a
second reading of the same file, and it is recorded here as the provenance of the arms, not absorbed
silently.

---

## 2. Every free choice, declared in the script **before** the computation (ADR-0030)

| # | Choice | Value | Calibration anchor |
|---|---|---|---|
| 1 | **Estimator** | `median` over group → **arithmetic difference of medians** on the matrix's native log scale. **No pseudocount, no fold change, no ratio** (arms A, B, C) | both matrices already log-scaled |
| 2 | "**Moves**" bar, perturbation arm | \|Δ\| > **1.0** log2 | the bar Sim 34 declared and Sim 44 re-used for `K-44-D1` |
| 3 | "**Falls**" bar, action gate | Δ < **−0.5** log2 | the bar Sim 34 declared and Sim 44 re-used for `K-44-D0` |
| 4 | **Array** detection floor | 10th percentile of all probeset × sample values in the analysed cohorts = **2.1546** (tissue), **2.1851** (`IB120`) | Sim 44's FREE CHOICE 4, reused so the floors are comparable |
| 5 | **RNA-seq** detection floor | log2(TPM+1) ≤ **0.1**; "expressed" ≥ **1.0** | Sims 40/41/43, unchanged |
| 6 | **CRISPR dependency** bar | Chronos gene effect ≤ **−0.5** | DepMap's own convention; raw medians reported so a reader can re-threshold |
| 7 | **Saturation** probe | empty-vector value in the **top decile** of all `IB120` probeset values = **9.0894** | declared pre-run so it could not be chosen after seeing where `CCND2` sat |
| 8 | Multiple testing | **none applied**; **no p-value computed at all** in arms B, C(ii) or E | n = 4 vs 2 and n = 1 vs 1 cannot support one |
| — | **Arm E contrast statistic** | counts → CPM → **`log2((CPM_kd + 1) / (CPM_ctrl + 1))`**. The **pseudocount is +1 on the CPM scale and is part of the contrast statistic** | declared before the run |
| — | **Arm F contrast statistic** | **`log2((med_CIC + pc) / (med_Ewing + pc))`**, reported at **both pc = +1** (Sim 29's choice) **and pc = +0.5** | ADR-0030 clarification: a differing pseudocount is **a different quantity, not a failed reproduction** |

**An array floor and an RNA-seq floor are different quantities and are never interchanged in this run.**

---

## 3. ⚠ Two defects in THIS run, recorded and not quietly fixed (ADR-0025 §1)

Both were found by the script's own gates, which is what the gates are for.

| # | Defect | How it surfaced | Disposition |
|---|---|---|---|
| **D-47-1** | The reproduction gate `K-47-A0(iv)` **FAILED** on first execution: this run read `NLRC5` at **−0.0068** against Sim 44's **−1.9603** | ADR-0030 requires checking that the two runs computed the **same quantity** before any figure is treated as wrong. **They did not.** This run used Entrez **260436**, which the GPL17811 table itself describes as *"follicular dendritic cell secreted protein"* (FDCSP). `NLRC5` is **84166**, which is what Sim 44 used | **Sim 44's figure is NOT challenged. The bug was in this run's gene mapping.** Fixed, with the wrong ID and the reason recorded inline in the script. On re-execution the gate reproduces **both** anchors to **0.0000** |
| **D-47-2** | The CRISPR sign-convention control crashed: **`POLR2A` has no column in the DepMap 24Q4 CRISPR matrix** | an unhandled `None` | **A RESOURCE GAP — never a zero and never "POLR2A is not essential"** (ADR-0026). The control was widened to **three** present pan-essentials (`POLR2B`, `RPL13A`, `SNRPD1`) so the gate does not rest on one gene. All three pass |
| **D-47-3** | `K-47-C1`'s bar was **too weak to discriminate** — "above the Ewing median in ≥ 2 of 3 lines" returns `SURVIVES` on a margin of **+0.2858 that sits entirely inside the Ewing range** (0/3 above the Ewing maximum) | noticed on reading the result, **after** the run | **The bar is NOT retrospectively moved.** `K-47-C1` is reported as it fired — `SURVIVES` on the letter — and the substantive reading is reported against it in §6. Recorded as a **pre-registration lesson**: "above the median" is a weak enrichment bar when the comparator cohort is wide |

---

## 4. Arm A — `CCND2` and the CDK panel in **14 CIC-DUX4 primary tumours**

### 4a. `K-47-A0` adequacy gate, evaluated **first** — **PASS**, all four parts

| Part | Bar | Result |
|---|---|---|
| (i) probe coverage | `CCND2` **and** `CCNE1` have a probeset on GPL17811 | **PASS** — `894_at`, `898_at`; all 11 panel genes measurable |
| (ii) group assignment, from sample **strings** | 14 CIC-DUX4 / 7 EWSR1-NFATc2 | **PASS** — 14 / 7 |
| (iii) housekeeping | ≤ 1 of 5 moving by > 1.0 | **PASS** — 1 of 5 (`TUBB` +1.6153; `ACTB` +0.1542, `GAPDH` −0.2451, `RPL13A` +0.4220, `PPIA` +0.6033) |
| (iv) **reproduction** of Sim 44's tissue numbers to 0.001 | *HLA-B* −2.5253, *NLRC5* −1.9603 | **PASS** — both to **0.0000** (after D-47-1) |

### 4b. The panel — estimator `median`/`median`, arithmetic difference of medians, no pseudocount

CIC-DUX4 primary tumour (n = **14 samples / 14 patients**) vs EWSR1-NFATc2 primary tumour
(n = **7 / 7**), GSE60740 / GPL17811 array. MWU p and Cliff's δ are **descriptive and used in no
criterion** (free choice 8); **no multiple-testing correction**.

| gene | CIC median | cmp median | **Δ** | CIC min..max | cmp min..max | CIC med > cmp **MAX**? | Cliff δ | MWU p |
|---|---|---|---|---|---|---|---|---|
| *CCND1* | 10.4773 | 9.0847 | **+1.3926** | 8.5415..11.3554 | 8.2336..10.4827 | no | 0.7347 | 0.0056 |
| ***CCND2*** | 9.8525 | 7.2251 | **+2.6274** | 7.8133..10.7736 | 6.5793..8.3135 | **YES** | 0.9592 | 6.88e-05 |
| ***CCNE1*** | 9.5788 | 4.7636 | **+4.8152** | 7.9932..10.6551 | 3.4000..6.5516 | **YES** | **1.0** | 1.72e-05 |
| *CDK2* | 7.5851 | 6.1977 | **+1.3873** | 6.8018..8.5352 | 5.7555..7.3573 | **YES** | 0.9184 | 0.0002 |
| *CDK4* | 10.6662 | 9.5917 | **+1.0745** | 10.1036..11.1067 | 8.8259..10.5572 | **YES** | 0.9184 | 0.0002 |
| *CDK6* | 3.1620 | 3.4501 | **−0.2881** | 3.0340..5.8656 | 3.3008..4.6637 | no | −0.6531 | 0.0159 |
| *RB1* | 6.1299 | 7.1322 | **−1.0023** | 5.1727..7.0285 | 6.2870..8.0804 | no | −0.8980 | 0.0003 |
| *CDKN2A* | 4.9951 | 3.0427 | **+1.9523** | 3.8190..5.7573 | 2.8639..4.0339 | **YES** | 0.9184 | 0.0002 |
| *SKP2* | 3.7273 | 3.1824 | **+0.5448** | 3.2720..5.3573 | 2.9755..3.8133 | no | 0.6531 | 0.0159 |
| ***POLE*** | 11.9176 | 6.4993 | **+5.4183** | 11.3776..12.8647 | 5.2153..7.1325 | **YES** | **1.0** | 1.72e-05 |

**0 of 14 CIC values are at or below the array floor for any panel gene** — nothing here is a
floor artefact.

**`K-47-A1` outcome = `c_REPLICATES`.** `CCND2` Δ **+2.6274**, CIC median **9.8525** above the comparator
**maximum 8.3135** — the form `L-V1-CDK-BRANCHDIFF`'s claim takes, in tissue.

### 4c. ⚠ The confound, declared before the run and binding

**This arm's comparator is 7 EWSR1-NFATc2 PRIMARY TUMOURS on an ARRAY. Sim 41's was 24 DepMap EWING
CELL LINES on RNA-seq. There is NO EWSR1-FLI1 arm in GSE60740.** Comparator **and** assay change at once
and this run cannot separate them. A *positive* replication under a changed comparator is weaker evidence
than it looks, exactly as night 17 held a *negative* one to be (`L-V4-CD276-BRANCH-ENRICHED`, demoted
when Δ +2.58 in lines became +0.3165 in tissue). **The symmetry is deliberate: the same discount applies
when the result goes the lane's way.**

### 4d. Four things in this table nobody asked for, flagged rather than buried

1. ***POLE* +5.4183, Cliff's δ 1.0, complete separation.** Night 16 **explicitly excluded `POLE`** from
   `L-V1-CDK-BRANCH-RESISTANCE` because it had not been measured. **It is now measured, in primary
   tissue.** This bears directly on `CASE-BASELINE.md` §1, where POLE upregulation and repair-proficiency
   in CIC::DUX4 (PMID **40542203**) is the mechanism the index phenotype's chemo-response runs *against*.
   ⚠ **It is also a V2 / DDR datum, not a V1 one** — flagged, not claimed.
2. ***CDK4* +1.0745 above the comparator maximum in TISSUE, against −0.6083 and 0/3 above the Ewing
   median in LINES.** The two resources **disagree in sign** on `CDK4`. Comparator and assay both differ,
   so this is a discordance to record, not a correction of either.
3. ***RB1* −1.0023, Cliff's δ −0.8980.** Night 16 **weakened** `RB1`-lower as a branch claim ("carried as
   an extreme by ONE of three lines; 5/24 Ewing lines inside the CIC range"). It gains a **tissue leg
   here against a different comparator** — the only one of night 16's two weakened facts to do so.
4. ***CDK6* −0.2881 (lower, Cliff's δ −0.6531).** Night 16 found `CDK6`-at-floor describes **round-cell
   sarcoma generally**. In tissue `CDK6` is **not at the floor** (3.1620 vs floor 2.1546) but *is* lower
   on the CIC side. Neither confirms nor refutes night 16; it is a third, different reading.

---

## 5. Arm B — `IB120`: reproduction passes, and saturation is excluded

### 5a. `K-47-B0` reproduction gate, evaluated **first** — **PASS, 5 of 5 to 0.0000**

| gene | Sim 44 | this run | \|diff\| |
|---|---|---|---|
| *ETV4* | −3.9652 | **−3.9652** | 0.0000 |
| *ETV5* | −2.5704 | **−2.5704** | 0.0000 |
| *DUSP6* | −1.3808 | **−1.3808** | 0.0000 |
| *SPRY4* | −2.7973 | **−2.7973** | 0.0000 |
| ***CCND2*** | **+0.0926** | **+0.0926** | 0.0000 |

Action gate re-derived: **4 of 5 fall** below −0.5. **Say "4 of 5", never "5 of 5".** Sim 44's arm D is
**exactly reproducible** and nothing in it is in question.

### 5b. The saturation alternative — hypothesis (b) — is **excluded in this arm**

Top-decile cut of all 113,760 probeset × sample values in the 6 `IB120` samples = **9.0894**.
`CCND2`'s empty-vector median is **7.7677** — **NOT in the saturating decile.** And two genes that *did*
fall sit at comparable baselines: *ETV4* **9.3275** (Δ −3.9652) and *SPRY4* **7.4333** (Δ −2.7973), the
latter **below** `CCND2`'s baseline. **The array had room to show a fall and did not.**

### 5c. The rest of the CDK panel in the knockdown arm — **never read in this arm before**

| gene | shRNA | empty vector | **Δ** | moves? |
|---|---|---|---|---|
| *CCND1* | 10.4203 | 11.5617 | **−1.1413** | **MOVES** |
| ***CCND2*** | 7.8603 | 7.7677 | **+0.0926** | no |
| *CCNE1* | 7.0959 | 9.7137 | **−2.6178** | **MOVES** |
| *CDK2* | 6.8289 | 7.9974 | **−1.1685** | **MOVES** |
| *CDK4* | 9.5512 | 10.1379 | **−0.5867** | no |
| *CDK6* | 3.7869 | 3.7545 | **+0.0325** | no |
| *RB1* | 7.0073 | 7.0355 | **−0.0283** | no |
| *CDKN2A* | 2.8608 | 2.8793 | **−0.0185** | no |
| *SKP2* | 5.0924 | 4.9747 | **+0.1176** | no |
| *POLE* | 5.1492 | 10.1396 | **−4.9904** | **MOVES** |

**⚠ `CCNE1` −2.6178 and `POLE` −4.9904 fall hard on driver knockdown while `CCND2` does not.** So
`CCND2` is the **only** member of the branch-elevated set that failed to respond in this line — which
already made (b) and (c) more likely than (a) before arm E ran.

**`K-47-B1` outcome = `SURVIVES_THIS_NIGHT_driver_independence_not_excluded`** — and arm E then killed
it. That ordering is the point: **arm B could not falsify the hypothesis and arm E could.**

---

## 6. Arm E — GSE248116, a **second independent knockdown provider**: `K-47-E1` **FIRES**

Two lines (**CDS1**, **CDS2**), two siRNAs (**Q**, **S**), DMSO controls, **RNA-seq counts**, a different
laboratory. Read by Sim 39 for other genes; **`CCND2` was never read in it**, so this is new work on a
cached resource. Estimator: **`log2((CPM_kd + 1)/(CPM_ctrl + 1))`**, pseudocount **+1 on the CPM scale**.
**n = 1 vs 1 per contrast — the four contrasts are listed individually and never only pooled.**

| gene | CDS1/KDQ | CDS1/KDS | CDS2/KDQ | CDS2/KDS | **median of 4** | ctrl CPM CDS1/CDS2 |
|---|---|---|---|---|---|---|
| *ETV4* | −2.8590 | −1.0654 | −1.4344 | −1.3966 | **−1.4155** | 1027.88 / 1505.93 |
| *ETV5* | −3.2462 | −1.2537 | −1.6039 | −1.4570 | **−1.5305** | 1100.73 / 1453.49 |
| *DUSP6* | **+1.4308** | **+0.7865** | −1.0993 | −1.2950 | **−0.1564** | 76.66 / 129.38 |
| *SPRY4* | −0.4907 | −0.8986 | −1.5128 | −1.6776 | **−1.2057** | 302.21 / 272.53 |
| ***CCND2*** | **−1.4676** | **−0.7465** | **−1.2494** | **−1.2571** | **−1.2532** | 987.20 / 766.19 |
| *CCND1* | −1.8786 | −0.8015 | −2.1301 | −1.8886 | **−1.8836** | 906.22 / 1228.54 |
| *CCNE1* | −2.6504 | −1.5831 | −1.4145 | −1.2069 | **−1.4988** | 211.26 / 66.83 |
| *CDK4* | −0.6491 | −0.6651 | −0.5078 | −0.6034 | **−0.6262** | 304.01 / 189.65 |
| *CDK6* | −0.0114 | +0.1300 | −0.1402 | −0.1402 | **−0.0758** | **0.05 / 0.10** |
| *RB1* | +0.7786 | +0.9336 | −0.1125 | +0.3489 | **+0.5637** | 6.76 / 21.68 |
| *CDKN2A* | +0.1114 | +0.1790 | −0.2601 | +0.0387 | **+0.0751** | 40.20 / 40.81 |
| *UBE3A* | +0.4040 | +0.1539 | +0.1308 | +0.1260 | **+0.1424** | 80.43 / 108.66 |
| *ACTB* | −0.7019 | −0.6985 | −0.1777 | −0.0058 | **−0.4381** | 3734.51 / 3215.02 |
| *GAPDH* | −1.3035 | −1.0649 | −0.7934 | −0.4858 | **−0.9291** | 2986.56 / 2041.77 |
| *RPL13A* | −0.1315 | −0.2317 | −0.1200 | −0.1955 | **−0.1635** | 1786.64 / 1441.85 |

### 6a. `K-47-E0` action gate, evaluated **first** — **PASS**

**3 of 4** non-`CCND2` canonical targets fall (*ETV4*, *ETV5*, *SPRY4*; bar ≥ 3 of 4). **0 of 3**
housekeeping movers. ⚠ ***DUSP6* splits by line** — up in CDS1 (+1.43, +0.79), down in CDS2 (−1.10,
−1.30). That is recorded, not smoothed: the gate passes without it, but one canonical target behaves
oppositely in the two lines and a reader should know.

**`CCND2` is excluded from this gate deliberately** — it is the gene under test, and Sim 44's five-gene
gate contained it, which makes "4 of 5" partly circular when `CCND2` is what is being judged.

### 6b. `K-47-E1` — **`KILLED_ccnd2_falls_on_a_second_provider`**

**`CCND2` falls in 4 of 4 knockdown contrasts** (bar for the kill: ≥ 3 of 4), median **−1.2532**, in
**both** lines and with **both** siRNAs. **Hypothesis (a) — driver-independent elevation — is dead.**

And the kill is stronger than arm B could have made it in the other direction: **GSE248116 is RNA-seq,
which does not saturate the way an array does**, so the one alternative arm B could not fully exclude is
addressed by a route arm B does not have.

### 6b-bis. ⚠ A POST-HOC check, **DISCLOSED as not pre-registered** — and it was worth running

The red-team pass before writing flagged a weakness my pre-declared housekeeping gate (bar \|median\| >
1.0) was **too loose to catch**: in arm E, *ACTB* **−0.4381** and *GAPDH* **−0.9291** both drift *down*,
and `CCND2`'s **−1.2532** is only ~0.32 beyond *GAPDH*. If the whole transcriptome were sliding down,
"`CCND2` falls" would be an artefact of composition rather than a result. **So I computed the genome-wide
distribution of the same contrast statistic**, over genes with control CPM ≥ 10.

| contrast | n genes | genome-wide **median** | q10 | q05 | `CCND2` | **percentile of `CCND2`** |
|---|---|---|---|---|---|---|
| CDS1/KDQ | 9,825 | **−0.0990** | −1.0929 | −1.6546 | −1.4676 | **6.24** |
| CDS1/KDS | 9,825 | **−0.0824** | −0.8882 | −1.2677 | −0.7465 | **13.22** |
| CDS2/KDQ | 10,098 | **+0.0300** | −0.6781 | −1.0047 | −1.2494 | **3.02** |
| CDS2/KDS | 10,098 | **+0.0250** | −0.6725 | −1.0171 | −1.2571 | **3.07** |

**The transcriptome as a whole does NOT drift down** — the genome-wide medians are −0.099, −0.082, +0.030,
+0.025. **The *ACTB*/*GAPDH* drift is gene-specific, not global**, so the compositional artefact I was
worried about is not what is happening, and `K-47-E1` is not an artefact of normalisation.

**But the honest refinement is this: by the pre-declared −0.5 bar, `CCND2` falls in 4 of 4 contrasts;
by genome-wide percentile, 3 of 4 sit in the bottom ~6% and one — CDS1/KDS, −0.7465 — sits at the 13th
percentile, which is a fall but an unremarkable one.** The kill stands as pre-registered. **It is a
clear result, not an overwhelming one**, and that is why the confidence in §11 is 0.85 and not higher.

⚠ **This analysis was formulated AFTER the run and is disclosed as not pre-registered** (ADR-0030; the
pattern Sim 42 established for `K-42-B1`). It is reported because it *could* have overturned the kill and
did not — had I run it only after seeing that it supported the result, that would be a different and
worse thing.

### 6c. `K-47-E2`, exploratory, **no bar set in advance** — the p300 degrader arm

| gene | Exp_A | Exp_B | median |
|---|---|---|---|
| *ETV4* | −1.9208 | −0.9859 | **−1.4533** |
| ***CCND2*** | −1.8028 | −1.5567 | **−1.6797** |
| *CCND1* | −0.6707 | −0.7649 | −0.7178 |
| *CCNE1* | −2.2752 | −1.6314 | **−1.9533** |
| *CDK4* | −0.9161 | −0.1935 | −0.5548 |
| *UBE3A* | +0.3645 | −0.0685 | +0.1480 |
| *ACTB* | +0.1155 | +0.2394 | +0.1774 |

**The dissociation this arm was designed to look for does NOT exist.** `CCND2` falls under the p300
degrader (**−1.6797**) *and* under driver knockdown (**−1.2532**), and Sim 34's bromodomain **inhibitor**
in a *different* line reported **−1.833**. Three perturbations, three laboratories, same direction.
⚠ A degrader and a bromodomain inhibitor are **not the same perturbation**, so this is a **comparison,
not a reproduction**, and no criterion was set for it in advance.

---

## 7. Arm F — GSE165032, the **third** resource: `CCND2` elevation confirmed, and a same-quantity check

4 CIC-DUX4 vs 4 Ewing patient-derived models, counts → CPM → median over 4 → `log2((med+pc)/(med+pc))`.

| gene | CIC median CPM | Ewing median CPM | **contrast pc=+1** | contrast pc=+0.5 |
|---|---|---|---|---|
| *ETV4* | 1410.369 | 0.202 | **+10.1975** | +10.9729 |
| ***CCND2*** | 1699.977 | 792.494 | **+1.1001** | +1.1006 |
| *CCND1* | 679.240 | 1856.236 | **−1.4490** | −1.4497 |
| *CCNE1* | 49.012 | 4.284 | **+3.2425** | +3.3714 |
| *CDK4* | 105.288 | 91.085 | **+0.2069** | +0.2080 |
| *CDK6* | 15.412 | 30.535 | **−0.9422** | −0.9638 |
| *RB1* | 37.053 | 71.717 | **−0.9343** | −0.9434 |
| *CDKN2A* | 19.170 | 9.944 | **+0.8821** | +0.9133 |
| ***UBE3A*** | 126.628 | 176.228 | **−0.4737** | −0.4752 |
| *ACTB* | 3135.775 | 2452.711 | +0.3543 | +0.3544 |
| *GAPDH* | 2003.873 | 1521.396 | +0.3972 | +0.3973 |

`K-47-F0` entity control **PASS** (*ETV4* **+10.1975**). `K-47-F1` = **`AGREES_ccnd2_elevated_on_cic_side`**.

⚠ **This is a same-quantity check, NOT an independent night.** At **pc = +1** — Sim 29's own choice —
this run returns **+1.1001** against Sim 29's published **+1.10**, a difference of **0.0001**. At
**pc = +0.5** it returns **+1.1006**. Here the pseudocount barely matters (0.0005) **because neither group
sits near zero** — the opposite of the *ENPP3* case where the same two choices differed by 0.746. That
contrast is itself the ADR-0030 lesson working as intended.

⚠ **`n_patients` for this cohort is NOT ESTABLISHED** — GSE165032 carries no PatientID field, so
ADR-0033's independent-unit count **cannot be verified** and is recorded as **UNKNOWN**, not assumed
to be 4. **This bounds the arm: 4 models may be fewer than 4 patients.**

---

## 8. Arm C — `UBE3A`, tonight's literature item, put to three matrices

### 8a. Cohorts — ADR-0031 assay coverage **and** ADR-0033 independent units

| branch (DepMap 24Q4 `Model.csv`.`OncotreeSubtype`) | labelled | in 24Q4 **expression** | in 24Q4 **CRISPR** | **`n_both`** | **`n_patients`** (expression) |
|---|---|---|---|---|---|
| `Ewing Sarcoma` | 51 | **24** | **27** | **17** | **23** (`PT-NX1XUV` contributes 2 rows) |
| `CIC-DUX4 Sarcoma` | 3 | **3** | **0** | **0** | **2** |

| ModelID | name | `PatientID` | rows from this patient |
|---|---|---|---|
| `ACH-000772` | `TE441T` | `PT-nDp3Xt` | 1 |
| `ACH-002795` | `NCCCDS1X1C1` | **`PT-5JIQX7`** | **2** |
| `ACH-002796` | `NCCCDS1X3C1` | **`PT-5JIQX7`** | **2** |

**3 LINES but 2 PATIENTS.** Every "3 of 3 CIC-DUX4 lines" in this lane — including this run's own
`CCND2` and `CCNE1` cells — is biologically **"2 of 2 patients"**; and because the third line is the
**contested `TE441T`** (ADR-0032: DepMap `Model.csv` labels it `CIC-DUX4 Sarcoma`, Cellosaurus labels
the same RRID `CVCL_1754` Rhabdomyosarcoma, and DepMap's own fusion table carries a `CIC--DUX4` junction
call for it — **discharged in DepMap's favour, not resolved**), **"survives dropping the contested line"
is really "survives reducing to a SINGLE PATIENT."**

**`L-D1-CRISPR-N0` is re-derived here from the positive side: `n_both` on the CIC-DUX4 branch = 0.
Every CRISPR number below is an EWING-PROXY P1 number.**

### 8b. `K-47-C0` adequacy — **PASS**

`UBE3A` present in all three matrices. Sign-convention control, in the **27 Ewing CRISPR lines**:
`POLR2B` **−2.5166**, `RPL13A` **−1.8271**, `SNRPD1` **−2.7299` — all ≤ −1.0. ⚠ **`POLR2A` has no column
in the 24Q4 CRISPR matrix at all** — a resource gap, never a zero (D-47-2).

### 8c. C(i) branch split — DepMap 24Q4 expression, three CIC values **individually** (ADR-0029)

| gene | Ewing med (n=24) | Ewing min..max | **the 3 CIC values** | Δ | >Ewing med | >Ewing **MAX** |
|---|---|---|---|---|---|---|
| ***UBE3A*** | 5.1720 | 4.5717..5.9695 | `TE441T` **5.7274** / `NCCCDS1X1C1` **5.4578** / `NCCCDS1X3C1` **5.3642** | **+0.2858** | **3/3** | **0/3** |
| *CCND2* | 2.3484 | 0.0000..4.8565 | **5.0605** / **7.3003** / **7.3907** | **+4.9519** | 3/3 | **3/3** |
| *CCNE1* | 3.1212 | 1.4060..4.5466 | **5.8649** / **4.9160** / **5.4002** | **+2.2790** | 3/3 | **3/3** |
| *CDK4* | 8.2470 | 7.2056..9.2057 | **7.9738** / **7.5490** / **7.6387** | **−0.6083** | 0/3 | 0/3 |
| *CCND1* | 8.9696 | 7.1418..10.2569 | **8.0868** / **7.6092** / **7.5294** | **−1.3605** | 0/3 | 0/3 |

(The `CCND2`/`CCNE1`/`CDK4`/`CCND1` rows **reproduce Sim 41 exactly** — `CCNE1` 4.9160 · 5.4002 · 5.8649
against an Ewing maximum of 4.5466; `CDK4` −0.6083; `CCND1` −1.3605. That is a **fourth** recomputation
of these cells and it is a reproduction, not a new night.)

### 8d. C(ii) + C(iii) — knockdown movement and the Ewing-proxy dependency read

`UBE3A` on driver knockdown: **`IB120` +0.1159** · **GSE248116 +0.1424** (4/4 contrasts, all between
+0.126 and +0.404) · **p300 degrader +0.1480**. **It does not move, in any provider, under any
perturbation tested.**

| gene | median GE (**27 Ewing CRISPR lines**) | min..max | lines ≤ −0.5 | median GE (all lines) |
|---|---|---|---|---|
| ***UBE3A*** | **−0.0757** | −0.4291..+0.3539 | **0/27** | −0.0646 |
| *POLR2B* | −2.5166 | −3.1306..−1.4239 | 27/27 | −2.4108 |
| *SNRPD1* | −2.7299 | −3.2620..−1.5974 | 27/27 | −2.6331 |
| *RPL13A* | −1.8271 | −2.3197..−1.2072 | 12/12 | −1.8969 |
| *BRD4* | **−0.9514** | −1.3991..−0.5322 | **27/27** | −0.9691 |
| *CDK9* | **−1.5709** | −1.9250..−0.7780 | **27/27** | −1.4551 |
| *EP300* | −0.2807 | −0.7854..+0.3274 | 6/27 | −0.2745 |
| *CREBBP* | +0.1567 | −0.4166..+0.8205 | 0/27 | +0.0114 |
| *CDK4* | −1.4715 | −2.7417..−0.1665 | **24/27** | −0.6177 |
| *CCND1* | −1.5286 | −2.9013..+0.2994 | 24/27 | −0.8446 |
| *CDK2* | −0.5162 | −1.1695..−0.1257 | 17/27 | −0.6239 |
| *SKP2* | −0.4629 | −1.5584..−0.1827 | 10/27 | −0.5763 |
| *CDK6* | −0.0403 | −0.2755..+0.1710 | **0/27** | −0.5046 |
| *CCND2* | −0.0111 | −0.3416..+0.2206 | 0/27 | −0.0779 |
| *CCNE1* | −0.1252 | −0.4623..+0.0923 | 0/27 | −0.1513 |
| *RB1* | +0.2416 | −0.0348..+0.6040 | 0/27 | +0.2237 |

**The read is adequate to find a transcription-machinery dependency when one exists** — `BRD4` and
`CDK9` are dependencies in **27 of 27** Ewing lines. `UBE3A` is a dependency in **0 of 27**.

### 8e. `K-47-C1` — fired `SURVIVES` on the letter; the substantive reading is the opposite

The criterion as pre-registered ("above the Ewing median in ≥ 2 of 3 CIC lines **OR** moves > 1.0 on
knockdown") returns **`SURVIVES`** because `UBE3A` is above the Ewing median in 3/3. **The bar is not
retrospectively moved** (D-47-3). But the substance is:

- the margin is **+0.2858**, and **0 of 3** CIC lines exceed the Ewing **maximum** — `UBE3A` sits
  **entirely inside the Ewing range**, which is not what `CCND2` (+4.95, 3/3 above max) or `CCNE1`
  (+2.28, 3/3 above max) look like;
- on a **second resource** (GSE165032 primary models) `UBE3A` runs the **other way**, **−0.4737**;
- it **does not move** on driver knockdown in **either** provider;
- it is **not a dependency in any of 27 Ewing lines**.

**So: `UBE3A` is NOT branch-enriched, and this lane cannot find it by looking at branch expression.**

### 8f. ⚠ What this does **not** establish, stated as strongly as the result

**None of this refutes the Front Oncol 2026 claim** (`UBE3A functions as a transcriptional coactivator
essential for CIC::DUX4 sarcoma biology`, DOI `10.3389/fonc.2026.1985680`, PMID **43246215**, read live
this session by the V1 supplement specialist). Four reasons, and each is a reason the resource rather
than the paper is the limit:

1. **A coactivator can be an essential dependency at constant expression.** Expression is not dependency,
   and that was declared before the run.
2. **`n_both` on the CIC-DUX4 branch is 0.** There is no CRISPR dependency data for any CIC-DUX4 line in
   DepMap *or* Cell Model Passport (`L-D1-CRISPR-N0`, 0.99). The paper's claim is **CIC-specific** and the
   only functional read available here is an **Ewing proxy**, which is a different branch.
3. The paper's own mechanism is **protein–protein**: co-IP, PLA and IP-MS showing UBE3A associates with
   the CIC::DUX4 **protein**, absent in four wild-type-CIC lines. **A protein-interaction dependency is
   invisible to a transcript matrix by construction.**
4. The paper's perturbation is **one siRNA reagent, 10 nM, 48 h, no rescue, no knockout, no second
   reagent, no animal model**, with a 4-hour dye-reduction viability readout — so the "essential" claim is
   itself thinly supported, and its selectivity rests on a supplementary figure that could not be read.

**What the arm *does* establish** is the shape of the next experiment: if UBE3A matters here, the
dependency is **fusion-specific**, and **a CRISPR or degrader arm in a CIC-DUX4 line is the only thing
that would show it.** That is a wet experiment and is named as such.

---

## 9. Criteria summary

| criterion | pre-registered statement | outcome |
|---|---|---|
| `K-47-A0` | adequacy: coverage + 14/7 groups + housekeeping ≤1/5 + reproduce Sim 44's tissue *HLA-B*/*NLRC5* to 0.001 | **PASS** (after D-47-1) |
| `K-47-A1` | `CCND2` tissue replication, three declared outcomes | **`c_REPLICATES`** — Δ +2.6274, above the comparator maximum |
| `K-47-B0` | reproduce Sim 44's five `K-44-D0` values to 0.001 | **PASS, 5/5 to 0.0000** |
| `K-47-B1` | `CCND2` driver-independence in `IB120` | **`SURVIVES_THIS_NIGHT`** — then killed by arm E |
| `K-47-C0` | `UBE3A` present + pan-essential sign control ≤ −1.0 | **PASS** (3/3 controls; `POLR2A` absent, D-47-2) |
| `K-47-C1` | `UBE3A` branch-**enrichment** reading, scope-limited | **`SURVIVES` on the letter; substantively NOT enriched** (D-47-3) |
| `K-47-E0` | GSE248116 action gate, 4 non-`CCND2` targets, ≥3 of 4 fall | **PASS** — 3/4, 0/3 housekeeping movers |
| **`K-47-E1`** | **`CCND2` falls in ≥3 of 4 contrasts on a SECOND provider ⇒ driver-independence KILLED** | **🔴 FIRES — 4 of 4, median −1.2532** |
| `K-47-E2` | exploratory p300-degrader arm, **no bar set in advance** | reported; no dissociation found |
| `K-47-F0` | GSE165032 entity control, *ETV4* higher on the CIC side | **PASS** — +10.1975 |
| `K-47-F1` | `CCND2` elevated on the CIC side in the third resource | **`AGREES`** — +1.1001 vs Sim 29's +1.10 |

---

## 10. What this run could NOT establish

1. **Whether `CCND2` elevation is driver-dependent in `IB120` specifically.** Arm E answers the question
   in CDS1 and CDS2. `IB120` remains discordant and **this run does not explain why.** Saturation is
   excluded (§5b); line-specific biology, hairpin efficiency not measured in this arm, timepoint, and
   array dynamic range are all live and **none is distinguished here**.
2. **Whether the tissue replication (arm A) would survive an EWSR1-FLI1 comparator.** GSE60740 has none.
   The comparator is EWSR1-NFATc2 and the assay is an array; **both differ from Sim 41 at once.**
3. **`n_patients` for GSE165032 (4 models) and GSE248116 (2 lines).** Neither series carries a patient
   identifier. **UNKNOWN, not assumed.**
4. **`IB120`'s label against any second provider.** Cellosaurus and Cell Model Passport were **NOT
   SEARCHED** for it in this run (ADR-0026/0032). Recorded as NOT SEARCHED, **never as agreement**.
5. **Anything about UBE3A as a dependency on the CIC-DUX4 branch.** `n_both` = 0. **Searched:** DepMap
   24Q4 CRISPR (enumerated), DepMap 24Q4 expression, GSE60740, GSE248116, GSE165032. **NOT SEARCHED:**
   BioGRID ORCS, Project Score/Sanger (searched and negative on night 16 for `TE-441-T` only), GEO custom
   CRISPR screens beyond these three series, bioRxiv.
6. **Any protein-level statement about anything.** Every number here is **transcript or gene effect**.
   No protein, no activity, no surface density, no drug response.
7. **Any drug-sensitivity leg.** `L-V1-CDK-GDSC-GATE`'s falsifier is **still not executed** — a third
   consecutive night. GDSC2 was inventoried on night 16 (`L-V2-GDSC2-FERROPTOSIS-BLOCK`) and
   `K-41-E0`'s `n_both ≥ 8` bar was **not lowered** and is not lowered here either.

---

## 11. Tiering

| Claim | Tier | Directness | Confidence (in the computation) |
|---|---|---|---|
| `CCND2` falls on CIC-DUX4 knockdown in CDS1 + CDS2, 4/4 contrasts, median −1.2532 | `Preclinical-Cell` | **P1-adjacent / CIC-branch cell lines** — but driver-contingent, ~0.42 of the posterior | **0.85** that the computation is right; **0.55** that it generalises to this phenotype, because the phenotype may be D4 |
| `CCND2` branch-elevated in 14 CIC-DUX4 primary tumours, complete separation | `Preclinical-Cell` (human tissue transcript) | **P1** against an EWSR1-NFATc2 comparator | **0.80** in the measurement; **0.50** that it would hold against an EWSR1-FLI1 comparator — **untested** |
| `UBE3A` not branch-enriched and not an Ewing dependency (0/27) | `Preclinical-Cell` | **P1 Ewing proxy; `n_both` = 0 on the CIC branch** | **0.90** in the computation; **0.0** that it says anything about UBE3A dependency in CIC-DUX4 |
| `POLE` +5.4183 complete separation in tissue | `Preclinical-Cell` | **P1** | **0.80** in the measurement; a **V2/DDR** datum, flagged not claimed |

**Grounding:** `scripts/openmed_ner.py --team v1-lead` ran, **exit 0**, 63 rows in `grounding.tsv`.
Entities were recognised (`CCND2` → `Gene_or_gene_product`, `CIC-DUX4 sarcoma` → `Cancer`,
`palbociclib` → `CHEM`/`Simple_chemical`), **with merged-span artefacts** where the newline-delimited
input was read as continuous text — recorded rather than cleaned. **Grounding is not fact-checking and
is not an evidence tier.**

*Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation, and not about any individual.*
