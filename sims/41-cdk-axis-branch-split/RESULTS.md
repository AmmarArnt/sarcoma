# Sim 41 — RESULTS

**Night 16, 2026-12-27. Branch `AmmarArnt/nightly-research-n16`.**
Run by the nightly orchestrator in the main thread (not by a vector lead).

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> testing or treatment recommendation, and NOT about any individual** (`SCOPE.md`). Nothing here
> concerns any person, any regimen, or any drug's use for anyone.

---

## 0. One-paragraph summary

Night 15 withdrew *"CDK4 is driver-robust"* and opened `L-V1-CDK-BRANCH-RESISTANCE` (0.45, night 1)
on three expression facts. Tonight tested that row two ways it had never been tested — **specificity**
(do the Ewing lines themselves meet the same bars?) and **per-line coherence** (does any individual
CIC-DUX4 line carry the pattern, or only the median over three?) — and tried to execute the row's own
pre-stated drug-sensitivity falsifier. The outcome splits cleanly. **Two of night 1's facts consolidate
with complete separation** (`CCNE1` and `CCND2`, all three CIC-DUX4 lines above the **Ewing maximum**).
**Two weaken or die**: `CDK6`-at-the-floor turns out to describe **round-cell sarcoma generally, not
the CIC branch** (the *Ewing* median is itself below the expressed bar), and `RB1`-lower is carried as
an extreme by **one of three lines** while 5 of 24 Ewing lines share the CIC range. An independent,
DepMap-based published biomarker set (**PMID 38438376**) puts **three of its four palbociclib-sensitivity
markers in the resistance direction** on this branch and the fourth the other way. The row's own
falsifier is **still not executed**, now for a sharper reason than night 15's: the pre-declared adequacy
gate **failed at `n_both = 6`** against a declared minimum of 8, and **the bar was not lowered**. Two
provenance findings came out of the attempt and are arguably the night's most consequential results:
**Project Score / Sanger has no CRISPR data for TE-441-T either**, and **DepMap and Cellosaurus disagree
on that line's disease label** — on one third of the entire CIC-DUX4 branch. That second finding then got
its own **pre-registered discharge criterion, executed the same night**: DepMap's filtered fusion table
**does record a `CIC--DUX4` junction call for `ACH-000772`** (9 junction reads, 20 spanning fragments), so
the label conflict **discharges in DepMap's favour — within DepMap's own data, which is not independent of
it** (§7c). The by-product is sharper than the result: the **same table misses the junction entirely in
`ACH-002795`**, a line **independently published as CIC-DUX4** (PMID 31898195), so a *negative* in that
table is nearly worthless and a *positive* is not.

---

## 1. What was run

| File | What it is | Pre-registered? |
|---|---|---|
| `run_sim41.py` | the main run — seven criteria, every free choice declared in the module docstring **before** the computation | **Yes** |
| `addendum_sim41_specificity_evaluability.py` | absolute-threshold restatement of two legs that proved **not evaluable by construction** | **No — labelled POST-HOC** in the script, the JSON and here |
| `addendum_sim41_gdsc_palbociclib.py` | the register's own falsifier, against GDSC2 release 8.5 | **Yes** — criteria, estimator, thresholds, cohort rule and matching rule all written before any value was read |
| `addendum_sim41_fusion_discharge.py` | the **label conflict's** own discharge criterion, against the DepMap 24Q4 filtered fusion-call table | **Yes** — criterion quoted from the register row, gene-match and threshold policy declared before the table was read |
| `run_log.txt`, `run_log_addendum.txt`, `run_log_gdsc.txt`, `run_log_fusion.txt` | full stdout of each, including in-session sha256 lines | — |
| `sim41_verdict.json`, `sim41_addendum_verdict.json`, `sim41_gdsc_verdict.json`, `sim41_fusion_verdict.json` | machine-readable verdicts, every per-gene row with the **three CIC-DUX4 values individually** (ADR-0029) | — |

**Assay naming (ADR-0031).** The main run reads **one** assay, the **DepMap 24Q4 Public expression
matrix**. It reads **no CRISPR gene-effect value at all**, so no `n_both` is applicable there and none
is asserted. The GDSC addendum joins **two** resources and **reports `n_both` explicitly**; it is the
number the comparison would have rested on, and it is why the gate failed.

---

## 2. K-41-A0 — adequacy gate, evaluated first. **PASS.**

| Check | Result |
|---|---|
| Ewing lines in the DepMap 24Q4 **expression** matrix | **24** |
| CIC-DUX4 lines in the same matrix | **3** — `TE441T`, `NCCCDS1X1C1`, `NCCCDS1X3C1` |
| Genes requested / present / absent | 36 / **36** / 0 |
| Lineage controls reproduce Sim 40's direction | ***ETV4* +9.2095**, ***NKX2-2* −5.1811** — identical to Sim 40 to four decimals |
| `CCND2`, `CCNE1`, `CDK6`, `RB1`, `CDK2`, `CDK9` all present | yes |

**K-41-D1 housekeeping / composition control does NOT fire (0 of 5).** `ACTB`, `GAPDH`, `TBP`,
`RPL13A`, `PPIA` are all present at comparable levels on both branches, so the branch signal below is
biology and not read depth or normalisation.

---

## 3. The night-1 facts, re-examined one at a time

Estimator `median`/`median`; contrast = **arithmetic difference of medians on native log2(TPM+1)**;
**no pseudocount and no fold change is computed anywhere** (the matrix is already log-transformed).
Expressed bar ≥ 1.0; detection floor ≤ 0.1. The three CIC-DUX4 values are given individually
(ADR-0029); n = 3 is a **direction**.

| Gene | Ewing median | Ewing min | Ewing max | CIC median | Δ | the three CIC values | Verdict tonight |
|---|---|---|---|---|---|---|---|
| **`CCNE1`** | 3.1212 | 1.4060 | **4.5466** | 5.4002 | **+2.2790** | 4.9160 · 5.4002 · 5.8649 | **CONSOLIDATES — complete separation, all 3 above the Ewing maximum** |
| **`CCND2`** | 2.3484 | 0.0000 | **4.8565** | 7.3003 | **+4.9519** | 5.0605 · 7.3003 · 7.3907 | **CONSOLIDATES — complete separation**, but see §5: it is **unanchored** to any published CDK4/6i biomarker |
| **`RB1`** | 4.4973 | **2.1408** | 5.5326 | 3.2555 | −1.2418 | 1.9855 · 3.2555 · 3.3660 | **WEAK** — only `TE441T` falls below the Ewing minimum; 5 of 24 Ewing lines sit at or below the highest CIC value |
| **`CDK6`** | **0.2985** | 0.0000 | 1.8520 | 0.0841 | −0.2144 | 0.0144 · 0.0841 · 0.4330 | **DEAD as a branch claim** — the **Ewing** median is itself **below the expressed bar**, and 5 of 24 Ewing lines are at or below the floor |

### 3a. The `CDK6` correction, stated plainly

Night 15 wrote that `CDK6` is *"at the assay floor in all three CIC-DUX4 lines"*. **That is true and it
is not a branch difference.** `CDK6`'s **Ewing** median is **0.2985**, which is below this project's
standing expressed bar of 1.0, and 5 of the 24 Ewing lines sit at or below the detection floor. So the
accurate sentence is: **`CDK6` is low across round-cell sarcoma in this matrix, on both branches.**
This is **recorded as a correction to our own wording, not a correction to the number** (ADR-0025 §1) —
the three CIC values night 15 reported are reproduced here exactly.

### 3b. What is new, and it points the same way as the surviving facts

`CDK4` itself is **3/3 below the Ewing median** (−0.6083; CIC 7.5490 · 7.6387 · 7.9738) and `CCND1` is
**3/3 below** (−1.3605; 7.5294 · 7.6092 · 8.0868). So on this branch the **cyclin-D1/CDK4 axis is lower
while cyclin E1 is above the Ewing maximum.** `AURKA` is 3/3 below (−1.4533); `CDKN1A` is 0/3 below
(+2.2027) but with an Ewing max of 8.2941 there is no separation, so it carries little. `CDKN2A` is 2/3
below (−0.4198) — and under §5's biomarker set that leans the **other** way, which is stated here rather
than dropped.

---

## 4. The two tests night 1 never ran

### 4a. K-41-B2 — per-line coherence. **Does NOT fire.** 3 of 3 lines fire ≥ 1 route.

Routes defined per **line**, never on a median, declared before the run: **E** = cyclin-E1/CDK2 bypass
(`CCNE1` ≥ expressed bar **and** > the Ewing maximum, 4.5466); **R** = `RB1` ≤ floor **or** < the Ewing
minimum, 2.1408; **6** = `CDK6` ≤ floor.

| Line | `CCNE1` | `RB1` | `CDK6` | E | R | 6 | routes |
|---|---|---|---|---|---|---|---|
| `TE441T` | +5.8649 | +1.9855 | +0.4330 | ✔ | ✔ | — | **2** |
| `NCCCDS1X1C1` | +4.9160 | +3.2555 | +0.0841 | ✔ | — | ✔ | **2** |
| `NCCCDS1X3C1` | +5.4002 | +3.3660 | +0.0144 | ✔ | — | ✔ | **2** |

So the pattern is **not** an artefact of taking a median over three lines — every line carries two
routes. But note **which** two differ per line: `TE441T` is the only line with `CDK6` above the floor
and the only one below the Ewing `RB1` minimum. **Route E is the only route all three share.**

### 4b. K-41-B1 — specificity. Reported **as declared**, and **two of its three legs are NOT EVALUABLE BY CONSTRUCTION**

As declared, K-41-B1 **does not fire**, and K-41-B3 (the pre-registered reversal) **fires**: all three
lines fire ≥ 2 routes and every fired route "cleared" the specificity bar of ≤ 11 of 24 Ewing lines
(E 1/24, R 1/24, 6 5/24).

**⚠ But two of those three numbers are properties of the definition, not of the data, and quoting them
as specificity would be an error.** Routes E and R are defined against an **extremum** of the Ewing
branch. Under the declared leave-one-out rule, **exactly one** Ewing line can exceed the maximum of the
other 23, and **exactly one** can fall below the minimum of the other 23. **So "1 of 24" is pinned at 1
by arithmetic.** Those legs cannot fail a bar of ≤ 11 and therefore cannot kill anything. This is the
same failure class as night 13's `K-36-D1` and night 15's `K-40-D1`, and it is recorded below as
**threshold disclosure NINETEEN**.

**Only Route 6 gave a genuinely evaluable specificity fraction in the declared run: 5 of 24 Ewing lines,
against 2 of 3 CIC-DUX4 lines** — and §3 shows that leg is the dead one.

**K-41-B1 was NOT re-cut.** The post-hoc restatement is reported separately, labelled post-hoc, and
changes no verdict:

| Restated leg (POST-HOC) | Anchor | Ewing lines firing | CIC lines firing |
|---|---|---|---|
| **E′** `CCNE1` ≥ min(CIC) | 4.9160 | **0 / 24** | **3 / 3** |
| **R′** `RB1` ≤ max(CIC) | 3.3660 | **5 / 24** | 3 / 3 |
| **6′** `CDK6` ≤ floor | 0.1000 | **5 / 24** | 2 / 3 |

**E′ is the one that matters: not a single one of the 24 Ewing lines reaches even the *lowest* of the
three CIC-DUX4 `CCNE1` values.** Complete separation. R′ and 6′ show ~21% of the Ewing branch shares
the CIC range, i.e. neither is branch-specific. **These anchors could only be chosen after seeing the
CIC values, which is exactly why they are labelled post-hoc and must not be cited as pre-registered.**

### 4c. K-41-C1 / C2 — the replacement node. **Branch-present, NOT branch-enriched.**

K-41-C1 (branch-absence) **does not fire**; K-41-C2 (branch-present in all three lines individually)
**fires**. `CDK2` 4.7570 · 5.2098 · 5.5729 and `CDK9` 5.2071 · 5.0853 · 6.6355 all clear the expressed
bar. **But `CDK2` is 3/3 below the Ewing median (−0.9884) and `CDK9` is essentially equal (−0.1250).**
The correct phrase is **"branch-present, not branch-enriched"**. `CCNT1` (−0.2277) and `CDK13`
(−1.0806) are both 3/3 below the Ewing median; `CCNT2`, `CDK7` and `CCNH` are flat.

**This is not a dependency claim and cannot be made into one here:** `n = 0` CIC-DUX4 lines in the
DepMap 24Q4 CRISPR matrix (`L-D1-CRISPR-N0`), so every CRISPR number in this vector remains an
**Ewing-proxy P1** number (ADR-0031).

---

## 5. The independent literature anchor — verified live, 2026-12-27

**PMID 38438376**, *npj Breast Cancer* 2024, *"The search for CDK4/6 inhibitor biomarkers has been
hampered by inappropriate proliferation assays."* Read live via NCBI E-utilities this session. It is a
**DepMap reanalysis**, which makes it methodologically close to our own data rather than merely topical.
Verbatim from the abstract: *"palbociclib-sensitive cell types are also sensitive to Cyclin D1, CDK4 and
CDK6 knockout/knockdown, whereas the palbociclib-resistant lines are sensitive to Cyclin E1, CDK2 and
SKP2 knockout/knockdown"*, and *"Potential biomarkers of palbociclib-sensitive cells are increased
expression of CCND1 and RB1, and reduced expression of CCNE1 and CDKN2A."*

| Published palbociclib-**sensitivity** marker | Direction on the CIC-DUX4 branch (this run) | Points toward |
|---|---|---|
| increased `CCND1` | **3/3 below the Ewing median** (−1.3605) | resistance |
| increased `RB1` | **3/3 below the Ewing median** (−1.2418) | resistance |
| reduced `CCNE1` | **above the Ewing maximum, 3/3** | resistance |
| reduced `CDKN2A` | 2/3 below the median (−0.4198) | **sensitivity** |

**Three of four in the resistance direction; the fourth the other way, stated and not dropped.**
Evidence tier for the transfer: **`Preclinical-Cell`**. Directness: the paper is breast/pan-lineage
DepMap, so **P3 — solid tumour with a named mechanism**; the convergence is with the *mechanism*, not
with this tumour.

Three things bound it, all of which must travel with any quotation:

1. **`SKP2` was NOT measured in this run.** It is in the paper's resistant-line dependency set. Recorded
   as a gap; **not filled post hoc**, and it is the obvious first member of a pre-registered panel on a
   later night.
2. **The cyclin-D direction is CONTESTED in the literature.** **PMID 35982377** (*Sci China Life Sci*
   2023) reports the **opposite** for that arm — *"palbociclib-resistant breast cancer cells expressed
   significantly higher levels of Cyclin D1 and CDK4 proteins"*. The two are **not commensurable**
   (de-novo sensitivity across lineages vs acquired resistance in one lineage), and both must be cited
   rather than one of them. **PMID 33409716** (review) lists `RB1` loss, `CDK6` overexpression, cyclin-E
   upregulation and `CDK7` overexpression among resistance mechanisms — note `CDK6` **over**expression
   there, which is the opposite of what the CIC branch shows.
3. **`CCND2` is unanchored.** PMID 38438376 names **`CCND1`**, not `CCND2`. The `CCND2` complete
   separation is real and striking and **it does not have a published CDK4/6i biomarker direction in
   either sense.** Do not infer resistance from it and do not infer sensitivity from it.

---

## 6. The register's own falsifier — attempted, and **NOT EVALUABLE**. The bar was not lowered.

`leads-register.md` row `L-V1-CDK-BRANCH-RESISTANCE` carries, from night 15: *"If the three CIC-DUX4
lines sit INSIDE the Ewing IQR for palbociclib sensitivity, the hypothesis fails."* Night 15 recorded it
as unrunnable because DepMap PRISM and CTRP are access blocks. Tonight found a route night 15 had not
named — and it still does not run, for a **more precise reason**.

**What was declared before any value was read:** `LN_IC50` exactly as GDSC2 serves it; comparator median
and quartiles via `numpy.percentile` **linear interpolation (numpy default == R type 7)**; "inside the
IQR" = **Q1 ≤ value ≤ Q3, inclusive**; comparator = the **intersection** of this project's standing
24-line DepMap 24Q4 expression Ewing cohort with the GDSC2 palbociclib set, with **`n_both` reported**;
matching by uppercase-and-strip-non-alphanumerics; **adequacy gate `n_both` ≥ 8**.

| | Result |
|---|---|
| GDSC2 palbociclib rows | **968**, across 968 models |
| `TE-441-T` (`SIDM01173`) palbociclib rows | **1** |
| **`n_both`** (DepMap-expression Ewing ∩ GDSC2 palbociclib) | **6** — `A673`, `SK-ES-1`, `CADO-ES1`, `MHH-ES-1`, `SK-PN-DW`, `TC-71` |
| **K-41-E0 adequacy gate (≥ 8)** | **FAIL → NOT EVALUABLE** |
| K-41-E1 / E2 / E3 | **NOT EVALUABLE.** No verdict is reported on any of them |

**The gate is reported as declared and the bar was not lowered.** Deciding after the fact that six is
enough is precisely the post-hoc move night 14 recorded as this lane's error.

**One raw datum is in the log and it binds nothing:** `TE-441-T` palbociclib `LN_IC50` **+4.2259**, `AUC`
**0.9767**, GDSC panel `Z_SCORE` **+0.5004**. **No criterion is evaluated on it.** It is **n = 1 model**,
it is on **the one line whose subtype label is contested** (§7), the `Z_SCORE` is a **panel-wide** z and
not an Ewing-relative one, and **it must not be read in either direction.** It is recorded here because
suppressing a measured value would be worse than reporting it with its constraints.

**Why this is a finding and not just a failure — it is ADR-0031 again, one resource further out.**
Night 15: of 51 lines DepMap labels *Ewing Sarcoma*, **24** have expression, **27** have CRISPR, **17**
have both. Tonight adds a third column: **DepMap-expression ∩ GDSC2-palbociclib = 6 of 24.** The Ewing
comparator shrinks every time the question crosses a resource boundary, and a claim's real `n` is
whatever survives the last join.

**Named blocks and reachable routes (ADR-0026 — a claim about the search, never about the world):**

| Source | Status tonight | Detail |
|---|---|---|
| **GDSC2 bulk release 8.5** | **REACHABLE, used** | `cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/GDSC2_fitted_dose_response_27Oct23.xlsx`, HTTP 200 |
| `www.cancerrxgene.org/api/...` | **BLOCK** | **HTTP 410 Gone** |
| **PharmacoDB** | **BLOCK** | `pharmacodb.ca/api/v1/...` served an **"Under Maintenance"** page (HTTP 200, maintenance body) |
| **Cell Model Passport** | **REACHABLE, used** | `api.cellmodelpassports.sanger.ac.uk/models/SIDM01173`, HTTP 200 |
| **Cellosaurus** | **REACHABLE, used** | `api.cellosaurus.org`, HTTP 200 |
| DepMap PRISM / CTRP | **BLOCK, carried from night 15** | and newly: the DepMap 24Q4 Public figshare article **27993248** lists **73 files, none** matching prism / drug / repurposing / sanger / gdsc / ctrp / oncref |
| LINCS_LDP `LCL-1413` | **NOT SEARCHED** | the cross-reference exists; the resource was not queried |
| Cosmic-CLP `924248`, ChEMBL-Cells `CHEMBL3308304` | **NOT SEARCHED** | named here so a later night does not re-derive the list |

---

## 7. ⚠ Two provenance findings, and they may matter more than the biology

### 7a. Project Score / Sanger has **no CRISPR data for TE-441-T either**

`api.cellmodelpassports.sanger.ac.uk/models/SIDM01173`, read live 2026-12-27, returns verbatim
**`"crispr_ko_available": false`** (and `"drugs_available": true`). **Project Score / Sanger was one of
the four sources night 15 named as NOT SEARCHED for `L-D1-CRISPR-N0`. It is now searched, and the answer
is negative.** So the `n = 0` CRISPR gap on the CIC-DUX4 branch is confirmed in a **second independent
resource**, not just DepMap.

And the other two lines cannot be chased anywhere: Cellosaurus cross-references **`NCC-CDS1-X1-C1`
(`CVCL_YL54`)** and **`NCC-CDS1-X3-C1` (`CVCL_YL55`)** to **DepMap and Wikidata ONLY**. That is a
stronger statement than "not searched" — there is no third-party resource listed to search.
**BioGRID ORCS, GEO custom CRISPR screens and bioRxiv remain NOT SEARCHED by this run.**

### 7b. **DepMap and Cellosaurus disagree on `TE441T`'s disease label — on one third of the CIC-DUX4 branch**

| Resource | Record | Disease label |
|---|---|---|
| **DepMap 24Q4 `Model.csv`** | `ACH-000772`, `StrippedCellLineName` `TE441T`, `SourceType` ATCC, `CatalogNumber` **CRL-7767**, `RRID` **CVCL_1754** | **`CIC-DUX4 Sarcoma`** (both `OncotreePrimaryDisease` and `OncotreeSubtype`) |
| **Cellosaurus** | **`CVCL_1754`** — the same RRID | **Rhabdomyosarcoma** |

**The conflict's pre-stated discharge criterion was then EXECUTED, later the same night — see §7c. It
returned outcome (a), and §7b must be read together with it.** The paragraphs below record the state of
the question *before* that lookup, and are kept rather than rewritten.

**Unresolved at the time §7b was written, and deliberately not resolved by assertion.** Searches run: PubMed for
`"TE-441.T" OR "TE441.T" OR "TE 441.T"` (27 records, none mentioning the line in title or abstract) and
PubMed for `"CIC-DUX4" AND cell line AND (rhabdomyosarcoma OR misclassified OR reclassif*)` (**1**
record, PMID 28643791, about EWSR1 fusions and PAX7 — not on point). **NOT searched:** the ATCC
`CRL-7767` product record, the Cell Model Passport publication links, and the DepMap portal's own
provenance notes. **Do not write that TE441T is a CIC-DUX4 line and do not write that it is not.**

**Why it bites.** `TE441T` is the line that behaves differently in several of tonight's tables — the only
one of the three with `CDK6` above the detection floor, the only one below the Ewing `RB1` minimum, the
lowest `CCND2`, and **the only one of the three with any drug-sensitivity or third-party data at all.**
So the one line that could extend this branch beyond DepMap is the one whose membership of the branch is
in question.

**This is a gap in ADR-0029 and ADR-0031 as written.** ADR-0029 says split by branch; ADR-0031 says name
the assay that measured the cohort. **Neither says: name the resource that assigned the label, and check
whether the resources agree.** A candidate **ADR-0032** is proposed in tonight's handoff on this basis.

### 7c. The discharge criterion, **pre-registered and EXECUTED** — outcome **(a)**

Script: `addendum_sim41_fusion_discharge.py`, run 2026-12-27, log `run_log_fusion.txt`, verdict
`sim41_fusion_verdict.json`. **Pre-registered, not post-hoc:** the criterion was written into the register
row and the script docstring *before* the table was read, quoted here verbatim from the row —

> *"If the DepMap fusion-call table records a CIC::DUX4 fusion call for `ACH-000772`, the conflict
> DISCHARGES IN DEPMAP'S FAVOUR; if it records none, the doubt HARDENS."*

Input: `OmicsFusionFiltered.csv`, DepMap 24Q4 Public, 11,409,659 B, sha256
`4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6` **computed from the bytes received
this session** (ADR-0027). 50,008 rows, 1,670 distinct `ModelID`s. Declared choices, before the run:
`CIC` matched as a **whole token** (so `CICP*` and substrings do not count); **no read-count threshold
applied** — this is the *filtered* call set, so DepMap's own filters are the threshold and a second one
would be undeclared; no statistics, this is a lookup.

**`K-41-F0` adequacy gate, evaluated first — PASS.** `ACH-000772` is in the table (247 call rows) and the
file contains CIC-involving calls at all (6 rows across 5 models), so a negative would have been
interpretable.

**`K-41-F1` → OUTCOME (a): DISCHARGES IN DEPMAP'S FAVOUR.** Every CIC-involving call in the file, printed
without a threshold:

| ModelID | Line | FusionName | JunctionReadCount | SpanningFrag | FFPM | SpliceType |
|---|---|---|---|---|---|---|
| **`ACH-000772`** | **TE441T** | **`CIC--DUX4`** | **9** | **20** | 0.5429 | `INCL_NON_REF_SPLICE` |
| `ACH-000686` | — | `BRPF3--CIC` | 3 | 0 | 0.0524 | `INCL_NON_REF_SPLICE` |
| `ACH-000527` | — | `RAD9A--CIC` | 38 | 61 | 0.9181 | `ONLY_REF_SPLICE` |
| `ACH-000527` | — | `RAD9A--CIC` | 7 | 61 | 0.6306 | `ONLY_REF_SPLICE` |
| `ACH-000097` | — | `AC011603.2--CIC` | 3 | 0 | 0.0503 | `INCL_NON_REF_SPLICE` |
| `ACH-002796` | NCCCDS1X3C1 | `CIC--DUX4` | 9 | 1 | 0.0720 | `INCL_NON_REF_SPLICE` |

Per line (ADR-0029, each checked individually):

| Line | ModelID | In table | Total calls | CIC-involving |
|---|---|---|---|---|
| TE441T | `ACH-000772` | yes | **247** | **`CIC--DUX4`** |
| NCCCDS1X1C1 | `ACH-002795` | yes | **9** | **NONE** |
| NCCCDS1X3C1 | `ACH-002796` | yes | **10** | **`CIC--DUX4`** |

**What this does and does not settle — stated as the script declared it, not re-framed afterwards.**

- It **does** mean DepMap's `CIC-DUX4 Sarcoma` label for `ACH-000772` **has support in DepMap's own
  molecular data**, at the junction itself, and is not a bare annotation. That is what the criterion asked
  and that is the answer it gave.
- It is **a lookup inside one resource**, so it is **not independent of DepMap**. It cannot establish what
  the cell line *is*. The Cellosaurus record still reads **Rhabdomyosarcoma** for `CVCL_1754` and
  **Cellosaurus has not been shown to be wrong** — the two resources now disagree with DepMap's side
  carrying molecular support and Cellosaurus's side carrying none that this run looked for. **The ATCC
  `CRL-7767` product record remains NOT SEARCHED** (ADR-0026).
- The **declared bound** was that PMID 24950227 documents short-read callers failing on CIC::DUX4, so a
  negative would have been weak; **outcome (a) is not weakened by it** — a positive junction call is a
  positive.

**An unplanned by-product, and it calibrates that bound inside this very table.** `ACH-002795` —
`NCC-CDS1-X1-C1`, which **PMID 31898195 independently reports as a patient-derived CIC-DUX4 line** — has
**no CIC-involving call at all**, and only **9** total calls against TE441T's **247**. So the filtered
fusion table **misses a CIC::DUX4 junction in a line that is independently published as carrying one**.
That is a false negative observed *in the same file*, and it means the table's **absence of a call is
worth very little** while its **presence of one is worth a good deal** — exactly the asymmetry
PMID 24950227 predicts, now demonstrated rather than cited. It also **reverses the asymmetry noted in
§7b**: the line whose *label* was in question is the one with junction-level support, and the two lines
with clean published provenance are the ones the call table covers thinly or not at all.

**ADR-0032 is NOT withdrawn by this.** The rule it states — name the resource that assigned the label,
cross-check a branch with `n ≤ 5` against a second resource, carry any disagreement in the claim sentence
— is what *found* this, and the disagreement is still live at the annotation layer. What changes is the
worked example's ending: the cross-check is now **discharged in DepMap's favour by DepMap's own data**,
which is a weaker thing than resolved.

---

## 8. Threshold disclosures — running count **19**. Not re-cut.

**NINETEEN — a specificity leg sited on an extremum is not evaluable by construction.** Two of
K-41-B1's three legs (Routes E and R) are defined against the Ewing **maximum** and **minimum**. Under
leave-one-out, **exactly one** of 24 lines can exceed the max of the other 23 and **exactly one** can
fall below the min of the other 23, so both counts are **pinned at 1/24 by arithmetic** and cannot fail
a bar of ≤ 11. **Only Route 6, sited on an absolute threshold, was evaluable.** Same class as night 13's
`K-36-D1` and night 15's `K-40-D1`.
**Rule for the next panel: a SPECIFICITY or PREVALENCE criterion must be sited on an ABSOLUTE threshold,
never on a rank or an extremum of the comparator group — an extremum-based count measures the definition
and not the data.** The sibling of night 15's disclosure SEVENTEEN (an above-median leg must exclude
detection-floor genes on both sides).

---

## 9. What this run could NOT establish

- **Anything about dependency.** `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix, and now
  `crispr_ko_available: false` at Sanger for the one line with third-party coverage. Every CRISPR number
  in V1 remains an **Ewing-proxy P1** number.
- **Anything about drug sensitivity.** The pre-declared adequacy gate failed at `n_both = 6`. The one
  visible `LN_IC50` binds nothing and is not read in either direction.
- **Anything about protein or activity.** Everything here is **transcript abundance**. Transcript is not
  protein, not kinase activity, and not response. `CDKN1A` and `RB1` in particular are heavily
  post-transcriptionally regulated.
- **What `TE441T` actually is.** §7c establishes that DepMap's label has junction-level support **in
  DepMap's own data**; it does not make DepMap right against Cellosaurus, and the ATCC `CRL-7767` record
  was not searched. The annotation-layer disagreement stands.
- **`SKP2`**, which §5's biomarker set names and this run did not measure.
- **Whether any of this transfers to the index phenotype.** The driver is unresolved — **D1 cryptic
  CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping 90% CIs.** A CIC-branch expression result is
  conditioned on D1 (and partly D2) being the right branch, which is roughly a coin flip.
- **K1 — immune-infiltrate data on the index phenotype — is unresolved for a FOURTEENTH consecutive
  night.** Nothing in this run needed it resolved and nothing here modelled around it.

---

## 10. Grounding and verification record

- **Inputs:** see `MANIFEST.md`. DepMap sha256 **recomputed in this session** and matching
  `sims/14`/`sims/40` exactly — a **fourth** independent recomputation across four nights, none copied
  from a landing page (ADR-0027). GDSC2 sha256 computed from the bytes received this session.
- **Read live via NCBI E-utilities, 2026-12-27:** PMIDs **38438376**, **35982377**, **33409716**,
  **37801505** (abstracts). Claims drawn from abstracts rather than full text remain **`[VERIFY]`** for
  any use beyond reading order (ADR-0020).
- **Read live from primary APIs, 2026-12-27:** Cellosaurus (`CVCL_1754`, `CVCL_YL54`, `CVCL_YL55`),
  Cell Model Passport (`SIDM01173`), figshare article `27993248`, GDSC2 bulk release 8.5.
- **`research_models.py` — NOT RUN.** A deliberate choice, not an exit-3 failure: the reading order here
  was settled by four abstracts, which is below the threshold where reranking adds anything.
- **Grounding:** `grounding.tsv`, `entities.txt`.

*Night 16, 2026-12-27. Research simulation / hypothesis generation only — not medical advice, not a
diagnosis, and not a testing or treatment recommendation.*
