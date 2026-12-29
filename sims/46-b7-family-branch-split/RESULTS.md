# Sim 46 — B7-H4 tested as a replacement antigen and rejected; and the *NLRC5* → *HLA-B* dissociation stops being an open tension

**Night 18 · 2026-12-29 · `sims/46-b7-family-branch-split/`**
**Leads under test:** `L-V4-CD276-BRANCH` (the §7.4 replacement question) · `L-D1-TRANSACTIVATOR-UNCOUPLED` · `L-D1-TRANSACTIVATOR-RELEASE` · `L-V4-IFN-INPUT` · `L-D1-MHCI` (a refinement, not a night)
**Run:** `.venv/bin/python sims/46-b7-family-branch-split/run_sim46.py` → exit 0; `… addendum_enhanceosome.py` → exit 0
**Data:** `MANIFEST.md` — four files, **all already cached in this repository**, every sha256 recomputed this session from the bytes on disk. **No network access was required.**

> Research and hypothesis generation only. Nothing here is a treatment, testing or dosing
> recommendation, and nothing here applies to any individual's regimen (`SCOPE.md`, normative).
> The unit of analysis is a **disease phenotype, not a person**.

---

## 0. The one-paragraph answer

**The candidate tonight's scan suggested was tested against a criterion written to kill it, and it
died.** `VTCN1`/B7-H4 is **not** a replacement for the demoted `CD276` as the antigen
`vector-comparison.md` §7.4 says V4's internal ADCC + NK pairing should be built on: `K-46-B1` **fires
on two of its three clauses** — the CIC-DUX4 cell-line median is **0.0000** (values `0.1890 / 0.0000 /
0.0000`, below the expressed bar), and the primary-tumour Δ is **−0.0071 (p = 0.91)**, sitting
**+0.2049 above the array floor in CIC tumours and +0.2119 in the comparator**, i.e. at background in
both entities on both platforms. **So V4 has no replacement antigen from this source, and §7.4 should
say so rather than substitute one.** Two unplanned things came out of the context panel and are
reported as *hypothesis-generating observations under no criterion*: **`CD274`/PD-L1 is at array
background in CIC-DUX4 primary tumours with complete separation downward (δ = −1.000, p = 1.7 × 10⁻⁵)
and rises +3.8777 — the largest move in the whole knockdown arm — when CIC-DUX4 is knocked down**; and
**`ICOSLG` is the only panel gene above the comparator maximum in *both* strata**, though on tissue by
**0.0066 log₂**, which is a tie and is written as one. And the addendum closes night 17's open tension:
**saturation of `HLA-B` is excluded as a hard ceiling by measurement** — the same probeset reaches
**13.6676 elsewhere in the same 31-sample series, a demonstrated headroom of +3.3667 log₂** over
`IB120`'s 10.3010 — while **`K-46-D1` fired**, eliminating a missing SXY-enhanceosome component, and
**`CIITA` is flat at background**, showing the effect is class-I-specific and not a generic
transactivator artefact.

---

## 1. Why this run exists

Night 17 **demoted `CD276`/B7-H3**: Sim 43's cell-line complete separation above the Ewing maximum
(Δ **+2.58**) became, on primary tissue, Δ **+0.3165**, p = 0.11, with the CIC median (6.8285) **not
above the comparator maximum** (7.3646) — and *above the comparator maximum* is the form the claim took.
`vector-comparison.md` §7.4 nonetheless still names `CD276` as the antigen V4's pairing *"should be
rebuilt on"*, flagged as one night of Sim 43 data. **§7.4 therefore rests on a demoted antigen and
needs either a replacement or an honest statement that there is none.**

Tonight's 24-hour scan surfaced **"B7-H4 represents a site-specific immunotherapy target in small bowel
gastrointestinal stromal tumor"** (*Front Immunol*, 2026-12-14, **PMID 43249733**, DOI
`10.3389/fimmu.2026.2047418`; verified live this session) — RNA-seq of 42 primary gastric and small bowel
GISTs with validation in two cohorts (n = 77, n = 78) and a 68-tumour tissue microarray. **That is a lead
source with a date and a DOI, not an evidence tier, and GIST is a different entity.** The computable
question it licenses is narrow: **is `VTCN1`/B7-H4 expressed in round-cell sarcoma, split by branch?**

⚠ **Note the source's own framing, recorded before the result:** it calls B7-H4 ***site-specific***,
i.e. its central claim is that expression is anatomically restricted. That **predicts** absence outside
the gut. The negative below is therefore **concordant with the lead source, not in tension with it.**

---

## 2. `K-46-A0` — the adequacy gate, evaluated FIRST, all four parts

### (i) Coverage — **PASS for the gene under criterion; one context gap**

`VTCN1` → probeset **`79679_at`** (Entrez 79679, *"V-set domain containing T cell activation inhibitor
1"*) on GPL17811, and column **`VTCN1 (79679)`** in the DepMap matrix. Both were confirmed to exist
**before the script was written** — stated rather than concealed, because probe *presence* is not a
result.

⚠ **`NCR3LG1` / B7-H6 — the NKp30 ligand, and the most V4-relevant member of the B7 family — has NO
probeset on GPL17811.** A **COVERAGE GAP, never a zero and never branch absence** (ADR-0026), exactly as
`MICA` was in Sim 44. It is measurable in the line arm only, and is reported there on one stratum.

### (ii) Group assignment — **PASS**, from strings, never by position

14 CIC-DUX4 primary tumour biopsies · 7 EWSR1-NFATc2 primary tumours · 2 `IB120` empty-vector · 4
`IB120` shRNA · 4 `hMSC`, all assigned from `!Sample_title` strings. DepMap: **3** CIC-DUX4 and **24**
Ewing lines with an expression row. All six counts as pre-declared.

### (iii) Housekeeping (Arm A) — **PASS**, 1 of 5 against a declared bar of ≤ 1

`ACTB` +0.1542 · `GAPDH` −0.2451 · **`TUBB` +1.6153 (mover)** · `RPL13A` +0.4220 · `PPIA` +0.6033.
Identical to Sim 44; declared before the run, not re-cut after it.

### (iv) Reproduction — **PASS in both halves, and this is why §3–§5 can be read**

| | | |
|---|---|---|
| **TISSUE, night 5 `L-D1-MHCI`** | **8 of 8 within 0.006** against a declared bar of ≥ 6 within 0.01 | *HLA-A* −2.8186 / −2.82 · *HLA-B* −2.5253 / −2.53 · *HLA-C* −2.6747 / −2.68 · *B2M* −1.1682 / −1.17 · *TAP1* −2.6120 / −2.61 · *NLRC5* −1.9603 / −1.96 · *PSMB9* −4.5053 / −4.51 · *HLA-E* −0.9856 / −0.99 |
| **TISSUE, Sim 44 `CD276`** | **+0.3165 vs +0.3165 — exact** | |
| **TISSUE, detection floor** | **2.1546 vs 2.1546 — exact to 4 dp** | |
| **LINES, Sim 43** | **both within 0.004** | `CD276` **+2.5767** vs +2.58 · `STEAP1` **−7.3823** vs −7.38 |

> ⚠ **This is a reproduction of existing results and is NOT a new night for `L-D1-MHCI`, `L-RC-ADENO-D1`,
> `L-V4-CD276-BRANCH` or `L-V4-SURFACEOME-SPLIT`.** A second read of the same dataset with the same
> estimator is not a second night and none of those rows is credited one. What it establishes is
> narrower and still worth having: **this pipeline computes the same quantities the register already
> publishes, across BOTH platforms** — so where §3–§5 disagree with anything, the disagreement is about
> the data and not about the arithmetic (ADR-0030). It is also, to this lane's knowledge, the first time
> a single script has reproduced the array *and* the RNA-seq legs of this project's published figures in
> one run.

**Verdict: Arm A interpretable — YES. Arm B interpretable — YES. Arm C exploratory by declaration.**

---

## 3. `K-46-B1` — the primary criterion: **FIRES on two of three clauses**

### The gene under criterion

| Stratum | CIC-DUX4 | Comparator | Δ | Separation | Floor / bar |
|---|---|---|---|---|---|
| **Primary tumours** (14 CIC / 14 patients vs 7 EWSR1-NFATc2) | median **2.3595** | median 2.3665, **max 2.3934** | **−0.0071** | Cliff's δ **−0.041**, MWU **p = 0.913** | floor 2.1546; **margin +0.2049**; 0/14 at floor |
| **Cell lines** (3 CIC-DUX4 / **2 patients** vs 24 Ewing, DepMap 24Q4 **expression** matrix) | median **0.0000**, values **`0.1890 / 0.0000 / 0.0000`** | median 0.0426, min 0.0000, **max 0.5460** | **−0.0426** | **2 of 3** below the Ewing median; **0 of 3** above the Ewing max | expressed bar 1.0 — **CIC 3/3 below it, Ewing 24/24 below it** |

| Clause | Test | Result |
|---|---|---|
| (a) CIC-DUX4 **tissue** median ≤ detection floor | 2.3595 vs 2.1546 | **False** |
| (b) CIC-DUX4 **line** median < expressed bar | 0.0000 < 1.0 | ⚠ **TRUE** |
| (c) **tissue** Δ ≤ 0 | −0.0071 | ⚠ **TRUE** |

> ### **`K-46-B1` FIRES. `VTCN1`/B7-H4 is NOT a viable replacement for `CD276`.**

**And the strongest form of the negative is not a branch difference at all.** `VTCN1` is **below the
expressed bar in 24 of 24 Ewing lines and 3 of 3 CIC-DUX4 lines**, and within +0.21 of the array floor
in **both** primary-tumour entities. **This describes ROUND-CELL SARCOMA GENERALLY, not the CIC-DUX4
branch** — precisely the shape of the night-16 `CDK6` lesson, where "at the floor" turned out to be a
family-wide property mis-read as a branch property. Write it that way.

**`K-46-B2` (complete separation in BOTH strata) does not pass**, on both clauses: 0 of 3 line values
exceed the Ewing maximum (0.5460), and the tissue median 2.3595 does not exceed the comparator maximum
2.3934.

### Robustness of the negative, and the one thing that would overturn it

The obvious objection is **probe failure** — a near-floor array value can mean a bad probe rather than
absent transcript, as `MICA` demonstrated. **That objection does not survive here**, because the
**DepMap RNA-seq leg answers independently on a different platform, different material and different
provider, and gives the same answer** (3/3 CIC lines and 24/24 Ewing lines below the expressed bar).
Two platforms, two materials, one answer. **What would overturn it:** an IHC or flow measurement finding
B7-H4 *protein* on CIC-rearranged tumour tissue. **That is not runnable in silico and is named as such.**

---

## 4. The context panel — reported under NO criterion, as declared in advance

**These were pre-declared as context so that no multiple-testing laundering is possible. They are
hypothesis-generating observations, not results under test, and no confidence above `EXPLORING` is
claimed for any of them tonight.**

### 4.1 `CD274`/PD-L1 — the finding with the most consequence for the checkpoint arm

| | CIC-DUX4 | Comparator | Δ |
|---|---|---|---|
| **Primary tumours** | median **2.2966** (**margin above floor +0.1420**) | median 3.3369, max 5.3943 | **−1.0403**, **Cliff's δ = −1.000 (complete separation DOWNWARD)**, **MWU p = 1.72 × 10⁻⁵** |
| **Cell lines** | median 0.0144, values `0.2265 / 0.0000 / 0.0144` — **3/3 below the expressed bar** | median 0.0356, max 0.6960 | −0.0213 |
| **`IB120` CIC-DUX4 shRNA knockdown** (n = 4 vs 2, **exploratory**) | EV **2.3204** → shRNA **6.1981** | — | **+3.8777 — the LARGEST mover in the entire knockdown arm, larger than `NLRC5` (+2.6050)** |

**The two halves must be quoted together.** In CIC-DUX4 **primary tumours**, the ligand that PD-1/PD-L1
blockade depends on sits **+0.14 above the array floor**, lower than the comparator with **complete
separation**. In a CIC-DUX4 **line**, removing driver activity **induces it 3.88 log₂ from near
background.** The coherent mechanistic reading — and it unifies four facts rather than adding a fifth —
is that `CD274` is an **interferon-stimulated gene**, so *low PD-L1*, *low HLA class I*, *low `PSMB9`*
and *low `TAP1`* on this branch are **one IFN-axis deficit, not four independent observations**; and the
driver's documented antagonism of STAT1 (PMID **37092726**, *eLife* 2023, Spens/Tapscott — DUX4 binds
STAT1, reduces bound STAT1 and Pol-II at ISG promoters, and *"the CIC-DUX4 fusion containing the DUX4
CTD in a sarcoma cell line inhibit IFNγ induction of ISGs"*) is the proposed cause.

⚠ **Mandatory caveats, every time this is quoted:** n = 4 vs 2 · one line · one lab · no p-value ·
transcript only · array platform · **shRNA is a PERTURBATION, not a dependency screen — it does NOT
close `L-D1-CRISPR-N0`, it bounds it** · `IB120`'s label rests on **one provider** (the GEO submitter);
Cellosaurus and Cell Model Passport **NOT SEARCHED** · saturation is **not** a concern in this direction
(the rise starts at 2.3204, just above a floor of 2.1546) · and **transcript is not surface protein.**

**`PDCD1LG2`/PD-L2 points the same way** (tissue Δ −0.0277 but **Cliff's δ −0.857, p = 7.74 × 10⁻⁴**,
CIC median 2.2502, margin **+0.0956**; 3/3 lines at exactly 0.0000) and **`VSIR`/VISTA more sharply**
(tissue Δ **−2.2885**, δ −0.898, **p = 3.27 × 10⁻⁴**).

### 4.2 `ICOSLG` — the only panel gene above the comparator maximum in both strata, and the margin is a tie

| | CIC-DUX4 | Comparator | Δ |
|---|---|---|---|
| **Cell lines** | median **5.6398**, values **`5.8883 / 5.1018 / 5.6398`** — **3 of 3 above the Ewing maximum** | median 0.2628, **max 1.5410** | **+5.3770** — larger than `CD276`'s +2.5767 |
| **Primary tumours** | median **3.1095** | median 2.5272, **max 3.1029** | **+0.5824**, Cliff's δ **+0.878**, **p = 5.16 × 10⁻⁴** |

⚠⚠ **The tissue median exceeds the comparator maximum by 0.0066 log₂ (3.1095 vs 3.1029). That is a
tie, and it is written as a tie.** It technically satisfies the `K-46-B2` form that `CD276` failed, and
calling it a "complete separation" would be exactly the over-reading night 17 corrected. The absolute
tissue level is also low — **+0.9549 above the floor** — so this is a modest signal in tissue sitting on
top of a very large one in lines.

⚠ **And it does NOT answer §7.4's question.** `ICOSLG` (B7-H2 / CD275) is a **co-stimulatory** ligand
for ICOS, and **ICOS is highly expressed on regulatory T cells**, so tumour `ICOSLG` is as plausibly
immunosuppressive (Treg-expanding) as it is immunostimulatory. **It is not an ADCC target in the
`CD276` sense and must not be substituted into the §7.4 slot.** What it is, is a **branch-discriminating
surface molecule with an unresolved sign**, which is a different and smaller thing.

### 4.3 `NCR3LG1`/B7-H6 — an activating NK ligand, down on this branch, one stratum only

Cell lines: CIC median **0.6960**, values `1.5509 / 0.6960 / 0.4222`, **3 of 3 below the Ewing median**
(1.6200, max 3.8032), Δ **−0.9240**. **No probeset on GPL17811 → not measurable in tissue (coverage
gap, never a zero).** B7-H6 is the ligand for **NKp30**, so this is an *activating* NK input reading
*lower* on the CIC branch — relevant to the NK route, **never examined before tonight**, and resting on
**one stratum, 3 lines / 2 patients.** A direction, nothing more.

### 4.4 The Sim 43/44 ligand panel and the class-I module — reproduced, not re-claimed

All values reproduce Sims 43/44 exactly (§2 iv) and are **not** credited a night. Of note for reading
§5: **`PSMB9` in CIC-DUX4 primary tumours sits at 2.2605 with 7 of 14 tumours AT OR BELOW the floor** —
it is the **only** panel gene with samples at the floor. **So the register's published `PSMB9` −4.5053,
the largest class-I-module deficit, is half a floor effect**, and should be quoted as *"at or below
array background in 7 of 14 CIC-DUX4 tumours"* rather than as a clean magnitude. Recorded as a
**refinement to `L-D1-MHCI`**, under ADR-0025 — it is **recorded, not quietly fixed**, and it **retracts
nothing**: the direction is unchanged and the estimator is identical.

---

## 5. Arm C and the addendum — the *NLRC5* → *HLA-B* dissociation

Night 17 left this open and named it unreconciled: **in tissue `HLA-B` (−2.5253) and `NLRC5` (−1.9603)
are suppressed together; in the knockdown they come apart** (`NLRC5` **+2.6050**, `HLA-B` **+0.0379**).
`L-D1-TRANSACTIVATOR-UNCOUPLED` capped itself at 0.50 because **saturation was unexcluded**.

### 5.1 `K-46-D0` — saturation, measured instead of asserted

Night 17's argument was that *"`HLA-B` starts at 10.3010 on an array whose observed maximum is 14.6250."*
**That uses the maximum of the whole array over all probesets. The relevant quantity is the maximum the
`HLA-B` probeset itself attains within this same series.** Measured:

| probeset | `IB120`-EV | **max for THIS probeset in the 31 samples** | sample | **headroom** |
|---|---|---|---|---|
| `HLA-B` `3106_at` | 10.3010 | **13.6676** | `GSM1486552` | **+3.3667 log₂** |
| `HLA-A` `3105_at` | 6.9091 | 14.0085 | `GSM1486548` | +7.0994 |
| `B2M` `567_at` | 13.5185 | 14.5960 | `GSM1486552` | +1.0776 |
| `NLRC5` `84166_at` | 3.6222 | **7.0954** | **`GSM1486559` — an `IB120` shRNA sample** | +3.4732 |

> **Per the reading rule declared before the number was seen (headroom ≥ 2.0 log₂): a HARD CEILING at
> 10.30 is EXCLUDED on this probeset. COMPRESSION — sub-linear response below the ceiling — remains
> UNEXCLUDED, and that distinction travels in the sentence.**

And the sharpest version of the dissociation falls out of the same table: **the `NLRC5` series-wide
maximum is itself an `IB120` shRNA sample.** The knockdown drove `NLRC5` to the top of its own
demonstrated range while `HLA-B` used **1.1%** of its demonstrated 3.3667 log₂ headroom.

### 5.2 `K-46-D1` — **FIRES.** A missing SXY-enhanceosome component is eliminated

All eight components are above the floor in CIC-DUX4 tumours and none is lower than the comparator by
more than the mover bar; **two are higher on the CIC branch** — `RFXAP` **+1.0822** (p = 1.7 × 10⁻⁵) and
`RFXANK` **+1.3974** (p = 7.7 × 10⁻⁴). `RFX5` −0.3054 · `NFYA` +0.4820 · `NFYB` +0.8850 · `NFYC`
+0.3620 · `CREB1` −0.2472 · `ATF1` −0.4460. **The criterion was declared designed-to-fire and it
fired:** the enhanceosome looks intact, so a missing component cannot be the explanation.

### 5.3 `K-46-D3` — `CIITA` is the specificity control night 17 did not have

**`CIITA` is flat and at background everywhere**: CIC tumours **2.0094** — *below* the floor, margin
**−0.1452** — comparator 2.0264, tissue Δ **−0.0170**, and knockdown Δ **−0.0060**. So the class-**II**
transactivator does not move at all while the class-**I** transactivator moves **+2.6050**. **The effect
is class-I-specific and is not a generic transactivator artefact.**

### 5.4 `K-46-D2` — the IFN receiver (no criterion attached, declared in advance)

| gene | CIC tumours | comparator | tissue Δ | MWU p | **knockdown Δ** |
|---|---|---|---|---|---|
| `IFNGR1` | 9.7823 | 9.9526 | −0.1702 | 0.32 | +0.7364 |
| `JAK1` | 7.7734 | 7.5646 | +0.2088 | 0.29 | +0.2764 |
| `IFNGR2` | 9.3905 | 10.3604 | −0.9699 | 3.4 × 10⁻⁵ | +0.0556 |
| `JAK2` | 6.6983 | 8.2219 | −1.5237 | 0.038 | −0.7244 |
| **`STAT1`** | 5.7356 | 7.2778 | **−1.5422** | **1.7 × 10⁻⁵** | **+0.5436** |
| **`IRF1`** | 3.8599 | 5.9202 | **−2.0603** | 5.6 × 10⁻³ | **+1.8610 — the second-largest riser in the arm** |

**The receptor-proximal tier (`IFNGR1`, `JAK1`) is indistinguishable from the comparator; the
transducer/effector tier (`STAT1`, `IRF1`) is suppressed, and both are released on driver knockdown.**
This is **convergent with PMID 37092726 from a wholly different data source**, reached by measurement
rather than by citation — **and it is still only convergence.** ⚠ **No criterion was attached, and
deliberately so: `STAT1` and `IRF1` are themselves ISGs, so their low transcript is as plausibly the
CONSEQUENCE of blunted IFN signalling as its cause, and PMID 37092726's mechanism is
protein-interaction-level, which an expression table cannot see. An intact-looking `IFNGR1`/`JAK1` does
NOT refute that paper, and this table does NOT establish where in the chain the block sits.**

### 5.5 Arm C — the material axis, decomposed (EXPLORATORY, `K-46-C0`, no criterion)

`IB120` empty-vector line (n = 2) vs 14 CIC-DUX4 primary tumours, **same platform, same provider, same
branch, only the material differs**. **Median \|material Δ\| over the 21 non-housekeeping panel genes =
0.2289.** Compare with Sim 44's enrichment losses: `CD276` ≈ 2.26 · `ULBP3` ≈ 1.98 · `NECTIN2` ≈ 1.83 ·
`MICB` ≈ 1.65.

> **On this one line, the material axis alone moves the typical panel gene by about a fifth of a log₂ —
> roughly an order of magnitude less than the losses Sim 44 observed.** That points away from
> tissue-vs-line and toward the **comparator change** (24 Ewing lines → 7 EWSR1-NFATc2 tumours) as the
> dominant candidate explanation — which is exactly what Sim 44 named as its main structural limit, and
> exactly what its declared third-night criterion was written to attack.

⚠⚠ **Four reasons this is a direction and not a result, all declared before the run:** n = **2** on the
line side · `IB120` is **not one of Sim 43's three lines**, so this is not the same branch membership ·
the contrast mixes line-vs-tissue with **between-patient biological variation** across 14 different
tumours · and it decomposes **ONE of four confounded axes**, so it **cannot adjudicate the confound.**

⚠ **And the median understates the per-gene risk, which must be said:** the class-I / immunoproteasome
module moves *hardest* on the material axis and **in inconsistent directions** — `PSMB9` **+3.4926**
and `PSMB8` **+3.2481** (higher in the pure line than in bulk tumour) against `HLA-A` **−3.8388** and
`HLA-E` −1.2419 (lower in the line). **A single immune-infiltrate story would predict one direction and
these go both ways, so no such story is asserted.** The honest summary: **the material axis is small in
median and large and unexplained on exactly the genes V4 cares most about.**

### 5.6 So what explains the dissociation? The answer, with the eliminations named

**Three candidate explanations are now eliminated by measurement rather than by argument:**

| Explanation | Status |
|---|---|
| **Saturation as a hard ceiling** | **EXCLUDED on this probeset** — `3106_at` reaches 13.6676 in the same series, headroom +3.3667 (`K-46-D0`) |
| **A missing SXY-enhanceosome component** | **EXCLUDED** — all 8 above floor, 2 *higher* on the CIC branch (`K-46-D1` fired) |
| **A generic transactivator artefact** | **EXCLUDED** — `CIITA` flat at background while `NLRC5` moves +2.6050 (`K-46-D3`) |

**What survives, and it is a real demotion of a causal reading this project has been carrying:**
`HLA-B` in `IB120` sits at **10.3010**, and the CIC-DUX4 **tumour** median is **10.3265** — a difference
of **0.0256**. The line is already *at* the branch level. Removing the driver leaves it there (+0.0379)
while `TAP1` (+1.6170), `NLRC5` (+2.6050), `IRF1` (+1.8610), `CD274` (+3.8777), `PSMB9` (+0.6167) and
`ULBP2` (+1.1518) all move. **On this one line, `HLA-B` suppression is not maintained by ongoing
CIC-DUX4 activity, whereas the peptide-loading machinery and the IFN effector tier are.**

**Therefore: the tissue co-suppression of `HLA-B` and `NLRC5` is a CORRELATION INSIDE A TUMOUR-TYPE
CONTRAST, not a demonstrated causal chain** — two things both lower in CIC-DUX4 tumours than in
EWSR1-NFATc2 tumours, without `NLRC5` being shown to be the thing holding `HLA-B` down.

**Four explanations remain live and this run does NOT separate them:** (a) **kinetics** — one harvest
point, and a transcript with a large basal pool shows a smaller fractional change than one near the
floor; (b) **compression** of the probeset in its upper range, explicitly left unexcluded by `K-46-D0`;
(c) **an irreversibly set state** — fixed upstream of or parallel to the driver and not reverting within
the experiment's window; (d) **`HLA-B` is simply not `NLRC5`-limited in this line**, a locus-level and
possibly haplotype-level matter. **Distinguishing (a) from (c) requires a dose- or time-resolved
CIC-DUX4 perturbation, which is the second-night criterion `L-D1-TRANSACTIVATOR-UNCOUPLED` already
declared and which no cached resource provides.**

### 5.7 The consequence for the V3 → V4 bridge, which cuts in a direction nobody designed for

A lever that raises `NLRC5` on this branch would — on this single line's evidence — raise `TAP1`,
`PSMB9`, `IRF1` and **`ULBP2` (+1.1518, an activating NKG2D ligand)** while leaving the **inhibitory**
heavy chain `HLA-B` essentially flat (+0.0379) and `HLA-E`, the NKG2A brake, up only **+0.2648**.

> **For the T-cell route that is a failure: no heavy chain, no surface pMHC-I, and the loading machinery
> has nothing to load onto. For the NK route the activating-to-inhibitory ratio moves the *right* way.**

**The bridge V3 was built to deliver fails for the route it was built for, and incidentally favours the
route the architecture did not intend it for.** That is a second instance of
`L-V3-CONFLICT1-TRIARM`'s fourth strand, from a different lever. ⚠ **It is one line, n = 4 vs 2, no
p-value, transcript, and `CONFLICT-1`'s own primary sources (PMID 21191066, PMID 18657862) show that
ligand density — not class I — was what moved killing, so this is consistent with them rather than
independent of them.**

---

## 6. What this run cannot do

1. **It is transcript, in both strata.** It makes nothing surface protein. **`L-V4-IMMUNOPEPTIDOME`
   stays `NOT RUN` and surface pMHC-I stays unmeasured in this tumour class.**
2. **Arm A shares Sim 44's comparator**, so the comparator axis is **not** independent of night 17. Any
   Arm A direction reads *"against this comparator"*, never *"in tissue"* unqualified.
3. **No dependency claim.** `n = 0` CRISPR on the CIC-DUX4 branch; `n_both` = 0 for every cross-assay
   pairing in this run.
4. ⚠ **It says nothing about whether any effector kills anything. `K1` — any direct observation of
   immune engagement, or its absence, in the index phenotype — is untouched, as it has been for
   seventeen consecutive nights.**
5. **No literature search for B7-H4 in round-cell sarcoma was run** — the negative rests on data, and
   the absence of a contrary *publication* was **not** checked. Named under ADR-0026: **not searched**,
   never "does not exist."

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a
testing or treatment recommendation. Nothing here is an access route for any person, and nothing here
applies to any individual's regimen (`SCOPE.md`).*
