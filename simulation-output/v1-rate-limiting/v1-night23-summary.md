# Vector 1 — Rate Limiting Summary · Night 23 (2027-01-02)

**Summary:** V1's own `TE441T` sensitivity pass (Sim 62) reproduced all 222 published CIC-branch figures
and found the median arm insensitive but **the per-LINE route arm FIRED** — `R_rb1_loss` is carried
entirely by the contested line; **V1's dietary track turns out to have ZERO `UNTOUCHED` compounds (0 of
14)**, the same coverage-state defect V3 found in itself, with two new alkylator hazards (zinc,
sulforaphane); the `L-V1-POLYPHENOL-EXPOSURE-DROP` falsifier's **second leg also failed**, so the row
survives with its transfer number **split by route** rather than bounded at one figure; and the CDK4/6 +
PI3K scan item resolves to a **commentary whose three load-bearing framings are absent from the primary
paper**.

**What this deliberately excludes:** any claim about what `TE441T` is; `IB120`'s provenance (not attempted
— §10 item 2); `RB1` functional status beyond a bounding statement (§5A); and the antigen-presentation half
of PMID 43265454, which belongs to the mRNA lane and V4.

**Confidence: medium-high.** The Sim 62 arithmetic is as solid as this repository gets (222/222
reproduction, both checksums recomputed from the bytes), but every branch figure still rests on **3 lines
/ 2 patients**, every CRISPR statement in this vector remains an **Ewing-proxy P1** statement, and the two
literature results tonight are in-vitro transporter work and a fusion-positive Ewing screen.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, and nothing
> here is about any individual** (`SCOPE.md`, normative). Nothing below assesses anyone's regimen, produces
> a dose, or starts / stops / delays / substitutes / sequences any therapy for anyone. Published
> pharmacology and trial dose-ranges appear **as literature only**.

**Model check, as required every night:** my own system prompt names **`claude-opus-5`** and only that
model. No discrepancy. (Night 20's V1 had one; night 22's two lanes did not.)

---

## 0. ⚠⚠ Standing guardrails restated, because two were violated in V1's own earlier work

- **Driver unresolved, top two TIED:** D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, overlapping
  90% CIs (Sim 13). **D1 + D2 = 0.416 ≈ ~0.42.** D1 is **not** reported as leading; "not CIC-DUX4" is
  **not** claimed (~26% holds). **`~0.36` appears nowhere in this file.**
- **`CDK4` is NOT driver-robust — it is UNMEASURED on the CIC branch.** Tonight's work touches the CDK4/6
  axis twice and neither touch changes that.
- **Tazemetostat's US approval (NDA 211723, all three indications) was WITHDRAWN effective 2026-06-22**
  (91 FR 37120–37121). Its **EMA** status moved tonight — see §4.3.
- **Regional hyperthermia is setting-dependent** and is not cited here.
- **`L-V1-CDK-BRANCHDIFF` is STALLED on a cohort that does not exist** (Sims 51 and 53 searched GEO at
  series *and* sample level, and ArrayExpress). **That search was not re-run.**

---

## 1. Ranked Candidate List

Ranked by what tonight actually established, not by mechanistic attractiveness. **The alkylator axis is a
column, not a footnote.**

| # | Candidate / finding | Layer | Mechanism | Tier | CIC-DUX4 direct? | Alkylator axis | Cross-vector | Source |
|---|---|---|---|---|---|---|---|---|
| 1 | **`R_rb1_loss` is a single-line dependency** — V1's 3-route resistance inventory drops to 2 without the contested line | V1 provenance | per-line route: `RB1` 1.9855 < Ewing min 2.1408, margin **0.1553** log2 | `Preclinical-Cell` (expression only) | n/a — a provenance result | **UNTOUCHED** (a provenance finding; it changes no intervention) | V3 (shares Sim 41/58 inventory) | **Sim 62**, `K-62-R1` FIRES |
| 2 | **`L-V1-POLYPHENOL-EXPOSURE-DROP` — falsifier's 2nd leg FAILS; transfer SPLITS by route** | V1 PK | intestinal OATP1A2/2B1 uptake inhibition lowers **input**, not clearance (t½ ≈ unchanged) | `Clinical-Trial` (human PK) for the class; `Preclinical-Cell` for the substrate attributions | None direct | 🔴 **BLUNT — HAZARD**, and the clearest one in the project because it is the only one shown in humans | V2 (`L-V2-INTERACTION-AXIS-GAP`) | §3 |
| 3 | **CDK4/6 + PI3K (ribociclib + copanlisib)** — reported as a **HAZARD**, on the primary, not the commentary | V1 cell-cycle | ribociclib G0/G1 arrest **with minimal effect on viability alone**, amplifying copanlisib-driven apoptosis | `Preclinical-Animal` (2 Ewing xenografts) | **None — fusion-POSITIVE Ewing throughout** | 🔴 **BLUNT — HAZARD, 0.30** (unchanged from night 22; substrate loss now measured one step deeper) | V3 (owns the CDK4/6i hazard row) | **PMID 42314514** (primary); PMID 43262804 (commentary) |
| 4 | **V1's dietary track has ZERO `UNTOUCHED` compounds** — 0 of 14; 4 `UNEXAMINED`; 10 had direct alkylator experiments no earlier V1 night retrieved | V1 dietary | n/a — a coverage audit | mixed, per compound | None direct | ⚠ **3 BLUNT candidates (curcumin, sulforaphane, zinc), 4 PROTECT candidates, 3 conflicted — and NO compound passes the 4-leg `UNTOUCHED` admission test** | V3, V4 (sulforaphane, zinc) | §5 |
| 5 | **`CCNE1` complete separation is `TE441T`-INDEPENDENT** | V1 cell-cycle | lowest CIC value is `NCCCDS1X1C1` 4.9160 > Ewing max 4.5466 | `Preclinical-Cell` | n/a | **UNTOUCHED** | V3 | **Sim 62** §2.6 |
| 6 | **`RHOH` / GGAA-microsatellite as a CONTRAST CASE** — a fusion-positive mechanism CIC-DUX4 does not use | V1 throttle | EWS-FLI1 binds upstream of `RHOH`; promoter activation ~5-fold, **lost without the GGAA region** | `Preclinical-Cell` | **None — and that is the point** | **UNEXAMINED** | V3 | **PMID 43263580** |
| 7 | **`ALKBH5` → MYC as an epitranscriptomic input to transcriptional amplitude** | V1 throttle | m6A demethylase sustains MYC while destabilising `NLRC5` | `Preclinical-Animal` (osteosarcoma, syngeneic + humanized) | **None — OSTEOSARCOMA** | **UNEXAMINED** | V4 / mRNA lane own the antigen-presentation half | **PMID 43265454** |

⚠ **Nothing in this table is a recommendation.** Rows 2, 3 and parts of 4 are **hazards**; rows 1 and 5 are
provenance; rows 6 and 7 are **`UNEXAMINED`** and carried as forward hypotheses (§6), not as candidates.

---

## 2. ⭐⭐ Sim 62 — V1's `TE441T` sensitivity pass (the night's primary result)

**Full artifact: `sims/62-te441t-sensitivity-v1-figures/`.** Nothing was fetched; both DepMap 24Q4 files
were already on disk with **both sha256 recomputed from the bytes and matching** Sim 14's and Sim 58's
records. The item was open on **ownership, not difficulty** — night 21 named it and left it because the
affected figures were V1's and V3's and neither lane was running; Sim 58 did the V3 half on night 22 and
**explicitly left this half for V1**.

**⚠ This simulation does not write that `TE441T` is a CIC-DUX4 line and does not write that it is not.**
The conflict is **UNRESOLVED**; label-error confidence **0.35**, and **nothing tonight moved it** —
nothing in Sim 62 is evidence about the label. `TE441T` carries `PT-nDp3Xt` and is the branch's **entire
second patient** (`ACH-002795` and `ACH-002796` both carry `PT-5JIQX7`, re-verified from the bytes), so
the line is **not dropped**: this is a sensitivity pass, not a deletion.

### 2.1 Why it is not a repeat of Sim 58 — and the methodological finding that follows

| | V3's CIC-branch figures | **V1's headline claim** |
|---|---|---|
| What it is | branch **medians** | `L-V1-CDK-BRANCH-RESISTANCE`, via Sim 41's `K-41-B1/B2/B3` |
| How computed | median over 3 lines | **three per-LINE routes, on INDIVIDUAL lines, never a median** |
| What a median LOO says about it | everything | ⚠ **nothing** |

**Results, against criteria each carrying a magnitude and a pre-named confounder (ADR-0040):**

| Criterion | Magnitude | Outcome |
|---|---|---|
| `K-62-G0` gate, **evaluated first** | ≥0.90 of figures within ±0.01 log2(TPM+1) | ✅ **PASS — 222/222 = 1.0000** |
| `K-62-M1` medians | attributable excess `A` > 0.50 log2(TPM+1) | **DOES NOT FIRE — 0 of 37** (max `A` = 0.2742 at `MYC`) |
| **`K-62-R1` routes** | ≥1 route lost of 3, strictly more than either other line | ⭐⭐ **FIRES — `R_rb1_loss`, 1 vs 0 vs 0** |
| `K-62-R2` (`K-41-B3` reversal) | <2 of 2 remaining lines fire ≥2 routes | **DOES NOT FIRE**, and **FLOOR-LIMITED** |

**The mechanism replicates Sim 58's on an independent gene set:** `TE441T` is the extreme of the three in
**89.2%** (33/37) of genes, and its median |LOO| is **0.1363** against **0.2900** and **0.2473** for the
other two — i.e. **the contested line moves the medians LESS than either other line, again**, because a
3-median ignores extremes. Two lanes, two gene sets, one piece of estimator arithmetic.

### 2.2 ⚠⚠ The finding worth carrying out of this vector

The `RB1` **median** barely moves when `TE441T` is dropped (−0.0552; `A` = −0.5521 — *calmer* than the
other lines). On the **route** arm it is the only gene that fires.

> **A median-only leave-one-out — the design Sim 58 ran and night 21 named as the fix — would have
> certified V1's `RB1` figure as untroubled while the per-line route it carries was entirely
> contested-line-dependent.** Only the route arm answers the question V1's headline claim rests on.

This is ADR-0040's *"use the bar that answers the question asked"* one level up: **not just the right
threshold, but the right ESTIMATOR.** An inventory audit that audits the wrong statistic is a **coverage
state dressed as a clean bill of health** — the same shape as night 22's `UNTOUCHED`-vs-`UNEXAMINED`
finding in V3, reached here from the statistics side.

### 2.3 What firing does and does not do to `L-V1-CDK-BRANCH-RESISTANCE`

**It does not kill the lead.** `K-41-B1` fires only if no CIC-fired route clears the specificity bar
(≤11 of 24 Ewing lines). Without `TE441T`, the fired set is {`E_cyclinE_bypass`, `6_cdk6_absent`}, firing
in **1/24** and **5/24** Ewing lines — both still branch-informative, so **`K-41-B1` still does not fire.**

**What changes:**
- The branch route count drops from **3 to 2**.
- ⚠ The mandate already graded `RB1`-lower **Weak** — *"it is the contested line that carries it."* **That
  wording was correct but unmeasured. Sim 62 measures it**, pre-registered and scored over the LOO triple.
- ⚠ **The only route `TE441T` uniquely contributes is a margin of 0.1553 log2(TPM+1) below an Ewing
  minimum that 5 of 24 Ewing lines sit inside the CIC range of anyway.**
- ⚠ `K-62-R2`'s survival is **floor-limited**: both remaining lines reach ≥2 routes only via
  `6_cdk6_absent`, which is **defined on the 0.1 detection floor** — fired by *measurement absence*, not a
  measured difference. Per the pre-commitment that reads **"not closed"**, never "established". And
  `CDK6`-at-the-floor is already dead as a branch claim (Ewing median 0.2985, itself below the expressed
  bar; 5/24 Ewing at or below floor) — it describes round-cell sarcoma generally.

### 2.4 An ADR-0040 defect in Sim 41's own design — RECORDED, NOT FIXED AWAY

**`R_rb1_loss` as Sim 41 defined it is a COMPOUND CRITERION** — an `OR` of an absolute floor (`RB1` ≤ 0.1)
and a relative below-minimum (`RB1` < `ewing_min`). ADR-0040 forbids that. **Sim 41 predates ADR-0040 and
is NOT retrofitted** (ADR-0025 §1). Sim 62 evaluated route R **both ways**: `TE441T` fires it via the
**below-minimum leg only** (1.9855 ≫ 0.1), and **no CIC line fires the floor leg at all** — that leg is
dead weight on this branch. **No criterion in Sim 62 is sited on the split legs**; the split is an
observation on Sim 41's design, not a re-cut of its bar.

### 2.5 `K-62-S1` — the `SLFN11` reporting requirement, confirmed independently from the bytes

| Quantity | log2(TPM+1) |
|---|---|
| CIC median, **all 3 lines** (the **published** figure) | **0.2750** |
| `TE441T`'s **own value** | **0.2750** — *the published median IS this line's own value* |
| CIC median **without `TE441T`** | **0.4658** |
| Ewing median (24 lines / 23 patients) | 6.5116 |

`SLFN11`-maintenance is Sim 10's single biggest mover (**+1.145**). **This retracts nothing** — both
values sit far below the Ewing median and the direction is unchanged. ⚠⚠ **But the standing requirement
holds: any `SLFN11` claim on this branch must state WHICH VALUE IT USES AND WHY.** `SLFN11` is one of only
four genes where `TE441T` is *not* the extreme — it is the **middle** value, which is exactly why it is the
median.

### 2.6 Two figures that get *stronger* without the contested line

- **`CCNE1`** — the lowest CIC value is `NCCCDS1X1C1` **4.9160**, not `TE441T` (5.8649, the *highest*);
  Ewing max **4.5466**. **The complete-separation claim is `TE441T`-INDEPENDENT.** Most robust figure in
  V1's inventory against the label conflict.
- **`CCND2`** — all three clear the Ewing max (4.8565), but `TE441T` at **5.0605** clears it by only
  **0.204** while the others sit at 7.3003 / 7.3907. **Removing the contested line WIDENS the separation to
  2.44 log2.**

⚠⚠ **Reproducing V1's own arithmetic is HYGIENE, NOT EVIDENCE.** Sim 58 proposed its 82/82 as crediting
**no night**; the same standard applies, and **no night is proposed for the 222/222 reproduction.**

---

## 3. Supplementation Notes — `L-V1-POLYPHENOL-EXPOSURE-DROP`, re-derived

Specialist file: `simulation-output/v1-rate-limiting/n23/compound-pharmacology.md`.

### 3.1 The headline, and both halves must be quoted together

> **0.90 that the exposure-LOWERING class is real** — seven human PK studies plus a review reporting **72%
> of analyses with decreased exposure**; anchor **PMID 43009441**, green tea extract halved pazopanib
> exposure (AUC₀₋t GMR **0.53**, 90% CI 0.41–0.68; Cmax **0.44**; t½ **1.12**; 15 enrolled / 14 completed)
> — **against a transfer to this phenotype's backbone that is now SPLIT BY ROUTE rather than bounded at one
> number.** ⚠⚠ **The gap between those figures IS the finding.**

### 3.2 ⚠ The falsifier's second leg also FAILS — the row survives, and is raised on one axis

The row dies *only* if **no backbone agent is an OATP1A2/2B1 substrate AND none has an oral formulation in
use.** Leg one already failed (oral etoposide is used in relapsed Ewing sarcoma, **PMID 39713774**).
**Leg two now fails too.** Per drug, **all in vitro, and no human transporter experiment exists for any of
them**:

| Drug | OATP1A2 | OATP2B1 | Evidence — **species · system · endpoint** |
|---|---|---|---|
| **Doxorubicin** | **Yes** | not found | human OATP1A2 in HEK293, ~2× uptake (PMID 24554572); HeLa (27777271); HEK293 (35008681). **Mouse** Oatp1a/1b-knockout plasma AUC 1.3–1.7× |
| **Etoposide** | not found | **Yes (indirect)** | human OATP2B1 in MDCKII, counterflow + cytotoxicity (30380886, abstract only); human OATP2B1 in A431, ≥3× toxicity shift, probe-uptake IC₅₀ 1.88 µM — **inhibition, not transport** (30863990, full text); **monkey** recombinant OATP2B1 (30652318) |
| **Vincristine** | not found | **Yes (weak)** | **hamster** CHO transfected with human OATP2B1 (28828541, abstract only); only ~10% of human hepatocyte uptake is OATP-mediated |
| **Cyclophosphamide** | not found | not found | nothing applicable |
| **Ifosfamide** | not found | not found | nothing applicable |

⚠ **No direct LC-MS etoposide uptake measurement into human OATP2B1 or OATP1A2 cells exists** — the
OATP2B1 attribution rests on counterflow and cytotoxicity shifts. Etoposide × OATP1A2 is **empty**.

### 3.3 ⭐ The transfer number splits, and the split is the refinement

| Route | Transfer | Basis |
|---|---|---|
| **Intestinal mechanism → the IV backbone** | **≤ 0.05** | an input-side effect cannot lower an injected drug. Not 0.00 only because biliary excretion followed by intestinal reuptake of IV doxorubicin is **untested** |
| **Oral etoposide** | **~0.30 (range 0.15–0.45, a judgement)** | three in-vitro papers **plus one human datum: PMID 12389073 — grapefruit juice lowered oral etoposide AUC by 26.2% in 6 patients.** ⚠ CYP3A and P-gp co-modulation by the juice is **not excluded** |

⚠⚠ **The most phenotype-relevant line in the whole section: ifosfamide has the WEAKEST OATP link of the
five** — nothing applicable in either isoform. **Ifosfamide is the agent that produced the complete
radiographic response of the relapsed lung nodules.** The alkylator response that is *"the thing not to
break"* is **the one least exposed to this mechanism.** Its documented transporter is **hOCT2 in the renal
tubule (PMID 21077648), a TOXICITY route, not a tumour-exposure route** — in vitro, with cimetidine
preventing ifosfamide toxicity in hOCT2 cells; **tumour uptake was not tested.**

### 3.4 ⚠⚠ Two defects in V1's and V2's own earlier work, corrected FORWARD

1. **V1 night 18 cited PMID 21077648's "cyclophosphamide did not interact with organic anion transporters"
   as support on the OATP leg. Those are OATs (SLC22), NOT OATPs.** Wrong transporter family. **My own
   brief for tonight repeated it.** Corrected forward here; the Era-A/earlier artifacts are not retro-edited.
2. **Night 18 and the night-22 V2 lane both wrote that no paper says etoposide is an OATP substrate. That
   is now FALSE for OATP2B1.** Corrected forward.

### 3.5 ⚠ V1's standing bound is FALSE AS WORDED — narrowed, not retired

The claim *"after six runs there is still no human study of any V1 compound with ANY of the five backbone
agents"* **does not survive.** Human RCTs exist for **omega-3/DHA and curcumin** — both V1-listed — with
anthracycline-, cyclophosphamide- and vincristine-containing regimens (PMIDs 34842343, 31192682, 19920822,
40000988, 39223927). **They use toxicity or PD endpoints, none reports backbone PK in the abstract, and
none is in sarcoma.**

> **The narrowed bound, which does survive: no human study of any V1 compound reports BACKBONE PK with any
> of the five agents, and there is no human study of any V1 compound with IFOSFAMIDE or ETOPOSIDE at all,
> under the terms searched.**

**PMID 1623211 verified live** — NAC did not alter ifosfamide PK in **20 sarcoma patients**; ⚠ **parent-drug
plasma PK only, and a PK null is not a PD null.** **NAC is a V2 compound, so it does not retire V1's
bound** — omega-3 and curcumin do.

⚠ **Rodent signs do not predict human signs** (rosuvastatin up in rats, **−20%** in humans; fexofenadine
**+68%** with piperine, **−70%** with green tea). Every animal row above carries its species in the table.

⚠ **Nothing in §3 is an instruction about anyone's intake** (`SCOPE.md` §§1–4).

---

## 4. Bioavailability Notes — the CDK4/6 + PI3K item, and the perishable facts

Specialist file: `simulation-output/v1-rate-limiting/n23/bioavailability.md`.

### 4.1 ⚠⚠ The scan item is a COMMENTARY, and three of its load-bearing framings are NOT in the primary

**PMID 43262804** (Marx C., *Transl Oncol* 76:103190, doi `10.1016/j.tranon.2026.103190`) is a
**single-author commentary with no data of its own.** Its primary is **PMID 42314514** — Gloege HF et al.,
*"Combined inhibition of CDK4/6 and PI3K pathways exhibit highly synergistic activity and translational
potential in Ewing sarcoma"*, *Transl Oncol* 71:102866, doi `10.1016/j.tranon.2026.102866`, PMC13311142.
**I verified that identification independently via live PubMed metadata** after the specialist proposed it
(two agents agreeing is evidence, not verification). **Identification confidence 0.99** — not 1.0, because
the commentary's own reference list was not readable and Europe PMC returned zero references, which is a
**failed lookup, not a finding**.

⚠⚠ **Three framings in my own dispatch brief trace to the COMMENTATOR, not to the primary authors** — zero
full-text hits in the primary for each:

| Framing | Where it actually comes from |
|---|---|
| *"tumor-initiating or cancer stem cell populations"* | **the commentary**. The primary says only: *"All tumors progressed after the combination treatment ended."* |
| *"non-genotoxic"* | **the commentary** |
| *"maintenance or bridge therapy"* | **the commentary** |

**This is the project's named defect class in a new form — "correct identifier, stripped of its
provenance" — and it was introduced at the dispatch/reconciliation step, not at research.** My brief
attributed the commentator's framing to *"the authors' own framing."* **Corrected here.**

### 4.2 What the primary actually supports — and it reads as the hazard, more sharply than the commentary

From the primary's own abstract: 28 FDA-approved or late-stage compounds, **180 combinations**; copanlisib
+ ribociclib synergistic; **"ribociclib primarily induced a G0/G1 arrest with minimal effect on Ewing cell
viability but significantly enhanced the apoptotic effect of copanlisib"**; two Ewing xenografts, survival
prolonged.

> ⚠⚠ **"G0/G1 arrest with minimal effect on viability alone" IS the alkylator hazard, stated by the primary
> authors about their own data.** An agent that arrests without killing removes the S-phase substrate that
> an alkylator needs. Night 22's V3 lane has CDK4/6 inhibition at **BLUNT — HAZARD, 0.30, with the hazard
> as the headline**; **tonight does not move that number**, it sources it better.

**Measured one step deeper tonight,** via a pre-declared scratch read (in `/tmp`, **not** a sim) that first
reproduced all six of Sim 61's published Ribo/Copan values to ±0.005 before the Combination arm was opened:
**combination E2F-module change −1.233 / −1.576 / −1.670 log2 (A673 / EW8 / TC32) — deeper than either
single agent in 3 of 3 lines.** Copanlisib **alone** also lowers the module in EW8 and TC32 (−1.05 / −1.37)
but **not** in A673 (+0.11).

⚠ **What that does NOT do: the link from module fall to alkylator kill is STILL INFERENCE.** The documented
blunting precedents remain **anthracycline/taxane in TNBC, not alkylators**. And **no alkylator and no
etoposide was tested anywhere in the 180 combinations** — the library's only cytotoxics are gemcitabine,
vincristine, irinotecan/SN-38 and doxorubicin. **So the alkylator interaction is `UNEXAMINED`, not
`UNTOUCHED`.** Copanlisib **alone** is likewise `UNEXAMINED`.

⚠ **Concentration mismatch, and it is large.** Both drugs were used at their **48-hour IC50s**: ribociclib
**15 µM** ≈ **3.6× human mean steady-state Cmax (total)** and **≈12× free Cmax**; copanlisib **0.5 µM**
≈ **3.3× free Cmax**. The paper prints the copanlisib IC50 as **both 0.5 µmol/L and 0.5 nmol/L** — an
internal inconsistency, flagged `[VERIFY]`. **No sarcoma tumour-tissue concentration of either drug was
found.** Quoted as published pharmacology; **not as a dose.**

⚠ **"Maintenance or bridge therapy" is a SEQUENCING concept** and `SCOPE.md` §3–4 forbid turning it into
any start/stop/delay/substitute/sequence statement for any individual. It is reported here **only** as the
commentator's published framing, correctly attributed.

⚠ **Fusion-POSITIVE Ewing throughout** (EWSR1::FLI1-driven lines and xenografts). **Driver-robustness on the
CIC branch is UNMEASURED.**

### 4.3 Perishable facts — verified live tonight

| Fact | Status, verified 2027-01-02 |
|---|---|
| **Copanlisib, FDA** | **Approval of NDA 209936 WITHDRAWN effective 2024-03-18** (89 FR 19327, via the **Federal Register API**). Bayer requested it voluntarily after the confirmatory trial failed to verify benefit in follicular lymphoma. ⚠ **openFDA shows only `Discontinued` and cannot find the product by ingredient name — it LAGS, exactly as it did on tazemetostat.** ⚠ Note the date: this is **2024**, not a recent event; the commentary's bare "has been withdrawn" concealed a two-year-old withdrawal |
| **Copanlisib, EMA** | **No marketing authorisation has ever existed.** Bayer withdrew its application (MZL, EMEA/H/C/004334) on **2021-12-20**. **FDA and EMA differ and both are stated**, per the contract |
| **Tazemetostat, EMA** | ⭐ **`[VERIFY]` CLOSED at the centralised-dataset level** — **zero records** across EMA's open-data JSON (2,778 records, timestamp 2027-01-01T18:01:49Z), positive control passes. ⚠ **Three residuals remain open: a pending application, the orphan register, and national authorisations** |
| **gnomAD release pin** (FET LOEUF `EWSR1` 0.238 / `FUS` 0.127 / `TAF15` 0.475) | ⚠ **`[VERIFY]` NOT CLOSED, and a defect found.** The values reproduce exactly from the **browser API on GRCh38**, which **carries no version string**, and match **neither** the v4.0 **nor** the v4.1 downloadable files (≈0.249 / 0.104 / 0.44). **What survives:** every source tested gives LOEUF < 0.5 for all three genes. **What does not: the "FUS is the most constrained" ordering REVERSES in the GRCh37 lineage** (`EWSR1` 0.218 < `FUS` 0.237). **Cite these as "API, GRCh38, unversioned" — never as "v4.1".** |

---

## 5. ⭐⭐ Food Sources — V1's dietary-track coverage audit, and it found the same defect V3 found

Specialist file: `simulation-output/v1-rate-limiting/n23/food-sources.md`.

### 5.1 The count, which is the finding

**Of V1's 14 dietary compounds: `UNTOUCHED` = 0. `UNEXAMINED` = 4. The other 10 have direct experiments
with an oxazaphosphorine or nitrogen mustard that NO EARLIER V1 NIGHT HAD RETRIEVED.**

| State (alkylator axis; cyclophosphamide/ifosfamide limb primary) | Compounds | n/14 |
|---|---|---|
| **`UNTOUCHED`** (examined, evidenced absence) | **none** | **0** |
| `UNSUPPORTED` | none | 0 |
| **`UNEXAMINED`** | berberine (only a BCNU datum), lycopene, kaempferol, luteolin | **4** |
| PROTECT (candidate) | quercetin, fisetin, selenium (non-food forms only), EGCG (weak) | 4 |
| **BLUNT (candidate)**, each with an opposite-direction paper | curcumin (carried row), **sulforaphane**, **zinc** | 3 |
| Conflicted, hazard flag **retained** | omega-3, apigenin, genistein | 3 |

> ⚠⚠ **The same defect V3 found in itself on night 22, running the other way. V1's earlier `UNTOUCHED*`
> was a SEARCH-COVERAGE STATE, not an examination** — it had been applied to EGCG, selenium, omega-3 and
> berberine, while quercetin, apigenin, fisetin, genistein and zinc sat at `UNEXAMINED` or uncalled.
> **Nobody in this lane had looked. The literature had.**

⚠⚠ **This says nothing good about any compound's standing.** The evidence is **non-sarcoma**, at roughly
**10–1000× food-achievable concentration**, and **biased toward synergy results** (positive-direction
papers are the ones that get published and the ones a title query retrieves). **Ten states changed from
"nobody looked" to "somebody looked" — not from "unknown" to "safe."**

**The `UNTOUCHED` admission test, and it matters that it has four separate legs** — tumour endpoint,
activation-competent agent, statistical power, and food-achievable exposure. **None of the 14 passes.**
⚠ The test was written **after** running the queries but **before** classifying any compound — stated
plainly because writing it after classification would be the ADR-0034 failure mode. Nearest candidates:
EPA with cyclophosphamide in vitro; curcumin and PEITC against cyclophosphamide clastogenicity in mouse
marrow.

### 5.2 Two hazards, reported as hazards

- ⚠ **Zinc — NEW, and it had been uncalled.** Zinc pre-treatment **reduced melphalan, cisplatin and
  Adriamycin antitumour activity** in a **nude-mouse bladder xenograft** (PMID 7923149); a cell-free study
  (7880833) shows **metallothionein binds melphalan covalently**. **Bounds, which are heavy:** 1982–95
  abstracts, **no replication found**, **injected zinc salts rather than dietary zinc**, cyclophosphamide
  appears only in a *normal-marrow* paper, and the **opposite sign appears with temozolomide**. Carried
  call: **0.40** that the route is real in a tumour expressing metallothionein; **≤0.10 (judgement) at
  dietary exposure.** ⚠ **Metallothionein genes are absent from all per-gene CSVs on disk** — re-grepped.
- ⚠ **Sulforaphane — upgraded from BLUNT-on-mechanism to BLUNT on direct in-cell data.** It raised the
  **mechlorethamine IC50 3.4–13×** in mouse keratinocytes and a transformed line, **Nrf2-dependent**
  (PMID 26454883). Carried call **0.35**. ⚠ Sulforaphane is a **cross-vector** compound (V1/V3/V4) — see §7.
- **Flags only:** apigenin (authors' own in-vivo hypothesis of **inhibited cyclophosphamide activation**,
  21469013); genistein (**tumour growth stimulated** in a hormone-dependent model, 15507846); omega-3
  (16:4(n-3), agents unstated).

### 5.3 ⚠ A correction the specialist proposed and I am NOT applying — it is the owner's call

**`L-V1-CURCUMIN-ALKYLATOR-BLUNT`'s "no replication in either direction" clause is OVERSTATED.** Four
opposite-direction or null direct papers were retrieved: **27895780, 18718065, 22826883** (in-vivo arm
unclear) and **9487365**. **The row was NOT re-graded** — a caveat is proposed in §11.2, not a new grade.
This is ADR-0025 §1: a defect in earlier work is **recorded, not quietly fixed**.

### 5.4 The standing bound, from a second independent direction

The food specialist reached the same conclusion as the supplement specialist (§3.5) **from a different
compound set**: omega-3 has human data with **cyclophosphamide-containing regimens** (19920822, 31192682,
10206290, 24085546; ⚠ **30912414 treated as unreliable — its abstract is internally inconsistent**).
⚠⚠ **Two specialists converging is evidence, not verification** — the V1 citation-integrity finding says
exactly this. The narrowed wording in §3.5 stands, now supported twice.

### 5.5 ⚠ "Natural" is not "safe" — the harm signals, carried because they are load-bearing

Required in every V1 output and not boilerplate (`SCOPE.md` "what IS in scope"; golden rule on
`No "natural = safe" framing`). Tonight's audit **adds to** this list rather than replacing it:

- **β-carotene supplementation *increased* lung-cancer incidence in heavy smokers** — **ATBC PMID 8127329**,
  **CARET PMID 8602180**.
- **Vitamin E supplementation *increased* prostate-cancer incidence** — SELECT.
- **Selenium has a narrow safety window** — which is exactly why tonight's selenium PROTECT candidacy is
  recorded **for non-food forms only** and is not a dietary statement.
- ⚠⚠ **NAC:** the **melanoma-METASTASIS** result is **Le Gal 2015, PMID 26446958**. **Sayin 2014 is PMID
  24477002 and is LUNG CANCER PROGRESSION** — a different paper, tumour and endpoint. **Two real papers have
  been conflated into one across this repository; the one cited here on ifosfamide PK is neither of them
  (PMID 1623211).** Cite whichever you mean, never the hybrid.
- **New tonight, and in the same spirit:** **zinc** and **sulforaphane** — two compounds whose V1 rationale is
  entirely benign-sounding (repair cofactor; HDAC modulation) and which now carry **direct alkylator-blunting
  data** (§5.2).

### 5.6 Food sources (the part of this file with standing value)

The full compound × source × preparation table is in the specialist file. ⚠ **No mg/day figure appears
anywhere in it or here**, per the schema's hard constraint; RDA-relevant servings only (e.g. Brazil nuts
1–2/day for selenium — **and selenium's window is narrow**, which is why the PROTECT candidacy above is
for **non-food forms only**).

---

## 5A. `RB1` functional / protein status — the orchestrator's night-24 assignment, acknowledged

A routing note arrived mid-run assigning **`RB1` functional / protein / Rb-pathway status to V1 from night
24 onward** (V1 owns the **gate**; V4 keeps the **consequence**, the interferon/MHC-I bridge, and consumes
V1's reading rather than re-deriving it; the hazard and the bridge benefit **share one `RB1` gate** and
there is no configuration yielding the bridge without the hazard). **I did not re-plan tonight's run on
it and dropped none of priorities 1–3.**

**I did have budget for the cheapest first step the note asked for — a statement of what the transcript
values do and do not bound — and it is unusually apt tonight, because Sim 62's only firing criterion is
about `RB1`.**

**What `RB1` data exist, kept strictly apart:**

| Layer | Status | Values |
|---|---|---|
| **Transcript, primary tissue** | **EXISTS on disk** | Sim 49 tissue arm, Δ **−1.0023** |
| **Transcript, cell lines** | **EXISTS on disk, and Sim 62 re-derived every value tonight** | CIC median **3.2555** vs Ewing **4.4973** (Δ **−1.2418**); per line **1.9855** / 3.2555 / 3.3660; Ewing min **2.1408**, max 5.5326 |
| **Protein / functional (pRb, phospho-Rb, Rb-pathway competence)** | ⚠⚠ **GENUINELY UNMEASURED in this phenotype** | — |

> ⚠⚠ **The conflation this assignment exists to prevent, stated explicitly: the transcript values DO NOT
> BOUND the functional status.** `RB1` mRNA present does not establish pRb protein present, and it
> certainly does not establish Rb-pathway *competence* — which is a phosphorylation state, not an
> abundance. The night-20 metastatic figure (**50% of 1,043 specimens Rb-positive**) is **IHC**, i.e. it is
> protein in *other* cohorts, not function in this one. **Quoting the transcript values as though they
> closed the functional question is the error.**

**What tonight adds to the gate, at zero extra cost:** ⚠⚠ **the transcript evidence for `RB1`-lower on this
branch is now known to be carried by the contested line.** Sim 62's `K-62-R1` shows the per-line
`RB1`-loss route is fired **only** by `TE441T`, by a margin of **0.1553 log2(TPM+1)** below an Ewing
minimum that **5 of 24 Ewing lines sit inside the CIC range of anyway** — and the *median* barely moves
(−0.0552). **So the gate's transcript leg is weaker than it looked before tonight, and this is the single
most useful thing V1 can hand its own night-24 self.**

**What would measure it (a statement, not a simulation, per the note):** pRb and phospho-Rb (Ser780 /
Ser807-811) **IHC or western on tumour tissue**, read against a cyclin-D–CDK4/6-competent control — i.e.
**a protein assay, and no public transcript resource can substitute for it.** ⚠ The honest bound:
**this is a wet-lab measurement and is outside what this repository can run.** The in-silico question V1
*can* pose on night 24 is narrower — whether any public **protein-level** resource (CPTAC, the DepMap
proteomics matrix, or an RPPA panel) contains pRb or phospho-Rb for **any** CIC-branch or round-cell line
at all, which is a **search** and not a biological claim (ADR-0026). **Not started tonight.**

---

## 6. Forward Hypotheses

Each carries a magnitude, a named confounder, and the verdict its non-firing pre-commits to (ADR-0040).
**None is dressed as evidence; all are `Theoretical` or `Mechanistic`** (golden rule 5).

### `[Forward Hypothesis]` FH-23-A — the GGAA-microsatellite contrast test

**Statement.** A target whose activation depends on a **GGAA microsatellite** should **not** be maintained
on a CIC branch, because GGAA-microsatellite enhancer formation is an **EWSR1::ETS** mechanism that
CIC-DUX4 does not use. `RHOH` is the cleanest available instance.

**Mechanistic basis (`Preclinical-Cell`, fusion-positive).** PMID **43263580**: `RHOH` expressed in Ewing
lines and patient samples, **nearly absent from mesenchymal stem cells**; knockdown of EWS-FLI1 **or**
EWS-ERG reduced `RHOH` **and** `RAC1` mRNA while `RHOA`/`RHOB`/`RHOC` were **not** reduced; EWS-FLI1 bound
upstream of `RHOH` with H3K27ac present in primary tumours; promoter activation **~5-fold, lost in a
construct lacking the GGAA-microsatellite region.** ⚠ Re-fetched live tonight.

**Why it is worth V1's time.** This is the **most valuable shape a fusion-positive paper can take for this
lane**: not a candidate, but a **discriminator**. `ETV4` already separates the branches by **+9.2095**
(Sim 41) — if `RHOH` behaves as a GGAA-dependent gene should, it gives a *second*, mechanistically distinct
branch discriminator that does not depend on the `CCND2`/`CCNE1` axis.

**Design.** Read `RHOH` and `RAC1` in the DepMap 24Q4 expression matrix, branch-split, **3 CIC lines
individually vs 24 Ewing lines**, with `RHOA`/`RHOB`/`RHOC` as the paper's own internal controls and
`ETV4`/`NKX2-2` as lineage controls. Data already on disk; **no fetch needed.**

**Falsifier, with magnitude and confounder.**
- **Magnitude:** the hypothesis fails if the CIC-branch `RHOH` median is **≥ 1.0 log2(TPM+1)** — the
  **EXPRESSED bar** — and within **0.50 log2(TPM+1)** of the Ewing median. ⚠ **The expressed bar is used
  because this is an expression question; the 0.1 detection floor would be the wrong bar** (ADR-0040).
- ⚠⚠ **`RHOH` and `RAC1` are ABSENT from every per-gene CSV on disk** — I re-ran the grep over
  `sims/*/*_per_gene.csv` (five exist: 43, 44, 46, 47, 49). So this needs a real read; **no number is
  pre-assumed.**
- **Confounder, named in advance:** `RHOH` expression is **normally restricted to haematopoietic tissue**,
  so a low CIC value could reflect **lineage** rather than **absent GGAA-microsatellite enhancer activity**
  — and `RAC1` is broadly expressed, so a `RAC1` difference is weak evidence either way.
- **Verdict a non-firing pre-commits to:** *"GGAA-dependence as a branch discriminator is NOT CLOSED"* —
  never *"established"*, and never *"`RHOH` is a CIC target."*

**Alkylator axis: `UNEXAMINED`.** Nothing known, nobody has looked, and an *a priori* expectation is not an
examination.

### `[Forward Hypothesis]` FH-23-B — the epitranscriptomic input to transcriptional amplitude

**Statement.** V1 throttles the oncogenic loop at transcription (BRD4/super-enhancer) and at execution
(CDK4/CCND1). It has **never examined an epitranscriptomic input to oncogenic transcriptional amplitude**.
`ALKBH5` (m6A demethylase) **"sustained MYC expression while destabilising `NLRC5`"** (PMID **43265454**;
re-fetched live) is exactly such an input, and it is a **single mechanism that loads V1's amplitude axis
and V4's antigen-presentation axis at once.**

**Mechanistic basis (`Preclinical-Animal`, OSTEOSARCOMA).** `ALKBH5` amplified and overexpressed in
osteosarcoma; depletion triggered regression in syngeneic and humanized models; **`NLRC5`-dependent
enhanceosome assembly at MHC-I promoters blocked.**

**Why it is reported at forward-hypothesis weight and not as a candidate.** ⚠ **Osteosarcoma, not
round-cell.** ⚠ **The MYC claim is ONE CLAUSE of an abstract whose subject is antigen presentation** — the
paper's own evidence is built for the immune half. ⚠ `ALKBH5`, `METTL3`, `METTL14`, `YTHDF1` and `FTO` are
**absent from every per-gene CSV on disk** (re-grepped tonight). **The mRNA lane owns the antigen-
presentation half; this entry is only the amplitude leg.**

⭐ **One on-disk cross-link nobody engineered: `NLRC5` IS PRESENT**, in
`sims/46-b7-family-branch-split/sim46_per_gene.csv`. So the *`NLRC5` half* of this mechanism is
branch-readable tonight at zero fetch cost; **the `ALKBH5`/MYC half is not.**

**Design.** Two arms, the **adequacy arm first**: (1) is `ALKBH5` even **expressed** on the CIC branch —
3 lines individually vs 24 Ewing, DepMap 24Q4, on disk; (2) only if it clears the expressed bar, test
whether branch `MYC` tracks it. ⚠ Sim 62 already gives the `MYC` branch figures: CIC median **6.5413** vs
Ewing **7.2000** (Δ **−0.6587**), per line 6.3372 / 7.6381 / 6.5413 — **MYC is not elevated on this
branch**, which is itself mild pressure against the hypothesis and is stated *before* the test.

**Falsifier, with magnitude and confounder.**
- **Magnitude:** fails if the CIC-branch `ALKBH5` median is **below 1.0 log2(TPM+1)** (the expressed bar) —
  an unexpressed demethylase cannot sustain anything.
- **Confounder, named in advance:** `ALKBH5` is a **housekeeping-range** RNA-modification enzyme in most
  tissues, so clearing the expressed bar is **nearly uninformative on its own** — the bar is therefore a
  **one-way gate** (it can kill the hypothesis, it cannot support it). ⚠ **This is a criterion that may be
  too LENIENT, declared as such before the run** (ADR-0040: a gate can fail in either direction).
- **Verdict a non-firing pre-commits to:** *"an epitranscriptomic input to V1's amplitude axis is
  `UNEXAMINED` and remains so"* — never *"supported."*

**Alkylator axis: `UNEXAMINED`.**

### `[Forward Hypothesis]` FH-23-C — the one test that would actually close the CDK4/6i hazard

**Statement.** The CDK4/6i → alkylator blunting hazard (0.30, BLUNT) rests on a **two-link chain** whose
second link has never been measured: (i) CDK4/6i lowers the E2F module — **MEASURED**, −0.80 to −1.65 log2
in 3 Ewing lines (night 22), deepened to −1.23 to −1.67 in the combination arm (tonight); (ii) a lowered
E2F module lowers **alkylator kill** — **INFERENCE ONLY, in every artifact this project holds.**

**Why no existing dataset closes it.** **No alkylator and no etoposide appears anywhere in the 180
combinations** of PMID 42314514, and the documented blunting precedents are **anthracycline/taxane in TNBC**
— a different drug class and a different disease.

**Design.** An in-vitro co-exposure test in Ewing-proxy lines: ribociclib pre-exposure followed by
**4-hydroperoxy-ifosfamide** (the activated metabolite — ifosfamide itself is a prodrug requiring hepatic
CYP activation and is inert in culture, which is **why this experiment has never fallen out of a standard
screen**), against ribociclib-naive controls, reading clonogenic survival.

**Falsifier, with magnitude and confounder.**
- **Magnitude:** the hazard is **not** supported if ribociclib pre-exposure shifts the activated-ifosfamide
  IC50 by **< 2-fold** in **≥ 2 of 3** lines.
- **Confounder, named in advance:** ribociclib arrest **reduces cell number** independently of any
  drug-interaction effect, so a survival-fraction readout confounds **arrest with protection**. The test is
  therefore scored on **IC50 shift at matched viable-cell input**, not on raw survival.
- **Verdict a non-firing pre-commits to:** *"the second link is NOT CLOSED and the hazard stays at BLUNT on
  mechanism"* — explicitly **NOT** *"CDK4/6i is safe with alkylators."* ⚠ A non-firing result must never be
  reported as reassurance about any person's therapy (`SCOPE.md`).

**Alkylator axis: this hypothesis IS the alkylator axis.** It is proposed precisely because the axis is
currently carried by inference.

---

## 7. Cross-Vector Flags

| To | Flag |
|---|---|
| **V3** | **`R_rb1_loss` is a single-line dependency (Sim 62 `K-62-R1`).** V3 shares the Sim 41/58 figure inventory and its Sim 58 pass was **medians only** — ⚠ **V3 should check whether any of ITS published claims rests on a per-line or per-sample verdict rather than a median, because Sim 58 could not have seen it.** This is the portable half of tonight's work. |
| **V3** | **CDK4/6i hazard is better-sourced, not changed.** The primary (PMID 42314514) states **"G0/G1 arrest with minimal effect on viability"** in its own abstract. The **0.30 BLUNT** call stands. ⚠ The *"non-genotoxic maintenance or bridge"* framing is the **commentator's**, not the primary authors' — V3 should not attribute it to the primary. Combination E2F-module fall: **−1.233 / −1.576 / −1.670** log2. |
| **V2** | ⚠⚠ **A defect in V2's night-22 output and V1's night-18 output alike: "no paper says etoposide is an OATP substrate" is now FALSE for OATP2B1** (PMIDs 30380886, 30863990, 30652318 — all in vitro, species attached). Corrected forward, not in place. |
| **V2** | ⚠⚠ **PMID 21077648's "did not interact with organic anion transporters" means OATs (SLC22), NOT OATPs.** V1 night 18 used it as support on the OATP leg and that was the wrong transporter family. `L-V2-INTERACTION-AXIS-GAP` should carry the correction. |
| **V2** | **The transfer number now SPLITS by route** — **≤0.05** for the IV backbone, **~0.30** for oral etoposide (human datum: **PMID 12389073**, grapefruit juice, oral etoposide AUC **−26.2%**, n=6). V2 should stop quoting a single figure. |
| **V4 / mRNA lane** | **PMID 43265454's antigen-presentation half is yours.** V1 took only the `ALKBH5`→MYC amplitude clause. ⭐ **`NLRC5` is already on disk in `sims/46-b7-family-branch-split/sim46_per_gene.csv`** — the `NLRC5` leg is branch-readable at zero fetch cost. |
| **V3 and V4** | ⚠⚠ **SULFORAPHANE is a shared compound (V1/V3/V4) and its alkylator call was UPGRADED tonight to BLUNT on direct in-cell data** — it raised the **mechlorethamine IC50 3.4–13×** in mouse keratinocytes and a transformed line, **Nrf2-dependent** (PMID 26454883, 0.35). V3 carries sulforaphane on the HDAC-modulation track and V4 on possible MHC-I upregulation; **both should carry the alkylator hazard with it.** |
| **V2 and V4** | ⚠ **ZINC acquired a NEW hazard and had been uncalled in V1**: zinc pre-treatment **reduced melphalan, cisplatin and Adriamycin antitumour activity** in a nude-mouse bladder xenograft (PMID 7923149); metallothionein binds melphalan covalently (7880833). **0.40** that the route is real in a metallothionein-expressing tumour; **≤0.10 at dietary exposure.** V2 carries zinc for repair fidelity (Ku70/Ku80) and V4 for NK activity — **the hazard travels with it.** ⚠ Bounds are heavy: 1982–95 abstracts, no replication, **injected salts not dietary zinc**, opposite sign with temozolomide. |
| **All lanes** | ⚠⚠ **`UNTOUCHED` was a COVERAGE STATE in V1 too.** V3 found this in itself on night 22; V1 found it tonight, **0 of 14**. ⭐ **Every lane should assume its own `UNTOUCHED` labels are coverage states until a 4-leg admission test (tumour endpoint · activation-competent agent · power · achievable exposure) has actually been run against them.** |
| **All lanes** | ⭐ **A reproducible grounding defect has a cheap fix** (§9). |

---

## 8. Atypical-Case Notes — driver applicability, CHECKED not assumed

| Item | Applicability |
|---|---|
| Sim 62's route/median figures | **Fusion-agnostic as computed** — they are DepMap expression arithmetic. ⚠ But **the cohort is defined BY the `CIC-DUX4 Sarcoma` label**, so their *interpretation* is driver-contingent, live on D1+D2 ≈ **~0.42** and silent on the rest. |
| `CCNE1` / `CCND2` branch separation | **Driver-contingent in interpretation** (CIC-labelled cohort), and `CCNE1` is independently credentialed as a **direct, "neomorphic" CIC-DUX4 target** (PMID 31329165) — which makes it *more* fusion-contingent, not less. |
| **CDK4/6 + PI3K** | ⚠ **Fusion-POSITIVE Ewing throughout** (EWSR1::FLI1 lines + xenografts). **Driver-robustness on the CIC branch is UNMEASURED.** Do not write "CDK4/6i is driver-robust." |
| **`RHOH` / GGAA** | ⚠ **Explicitly EWSR1::ETS-contingent — that is the entire point of using it as a CONTRAST case.** It is the one item here whose *value* comes from being fusion-specific. |
| **`ALKBH5` / MYC** | **Fusion-agnostic on its face** (an RNA-modification enzyme), but **CHECKED: not checked.** Osteosarcoma source, absent from every per-gene CSV, and `MYC` is **not elevated** on the CIC branch (Δ −0.6587). Recorded `UNEXAMINED`. |
| **Polyphenol exposure drop** | **Fusion-agnostic — host pharmacology, full weight** (`CASE-BASELINE.md` §5a). This is the one row tonight where fusion-agnosticism is genuinely established rather than assumed: a transporter in human intestine does not know what drives the tumour. |

**For the ~5% fusion-unconfirmed subgroup this repository studies:** no item advanced tonight is
junction-dependent, so none is lost to that subgroup. `RHOH` is the inverse case — it would **not** apply,
and that is what makes it informative.

---

## 9. Grounding, tooling, and identifier provenance

**Grounding (Sim 62, `--team v1-lead`): exit 0, 57 rows, `grounding.err` empty — recorded WEAK, not
clean.** The known nested-span defect **reproduced exactly on the same two identifiers night 22 saw**:
`X1C1` typed `Gene_or_gene_product` at **0.518** inside `NCCCDS1X1C1`, and `3C1` at **0.422** inside
`NCCCDS1X3C1`. **2 nested spans of 57.** No score was invented.

⭐ **A cheap mitigation, tested tonight, and it works.** Re-running the identical list with **a period
appended to each line** — explicit sentence boundaries instead of a bare newline-separated list — gives
**exit 0, 56 rows, ZERO nested spans.** Both inputs and outputs are kept in the sim directory so the
comparison is checkable.

| Input form | Exit | Rows | Nested / merged spans |
|---|---|---|---|
| newline-separated (current convention) | 0 | 57 | **2** |
| **one entity per sentence (`<entity>.`)** | 0 | 56 | **0** |

**Proposed, not adopted** — a convention change is the owner's call. ⚠ And it changes nothing about what
grounding *is*: **grounding is neither fact-checking nor tiering**, and a confidence score is not a tier.
Specialist grounding: `v1-supplement` **exit 0**, 14/14 chemical spans clean (comma-separated input);
`v1-bioavailability` **exit 0**, 20 rows, no merged spans (prose-separated input); `v1-food` **exit 0**,
**27 of 28 chemical entities recognised (0.907–0.945), no merged or fragmented spans — recorded CLEAN for
the chemicals** (comma-separated input). ⚠⚠ **All three specialists used comma- or prose-separated input
and none hit the defect; the only run that hit it is mine, on the newline-separated list. That is a
second, independent confirmation that the input FORM is the cause**, not the model. ⚠ All three carry a
**coverage gap**: `OATP1A2`, `OATP2B1`, `SLCO1A2`, `SLCO2B1`, `OCT2`, `metallothionein`, "Ewing sarcoma"
and "grapefruit juice" were **not detected** — **ungrounded, not wrong**; the `v1-bioavailability` and
`v1-food` team models are **chemicals-only**, so gene and disease grounding was not run at all there.

**`scripts/research_models.py`: NOT USED, by me or by either reporting specialist — a fifth consecutive
night project-wide, and it is stated rather than skipped silently.** Every load-bearing abstract was read
directly from live NCBI, which is the better source; a score would have bought reading order over ~6
identifiers and cleared no `[VERIFY]`.

### Re-fetched THIS SESSION vs CARRIED — the mitigation every lane now copies

**Re-fetched and read live by me personally:** PMID **42314514** (full metadata + abstract, to verify the
specialist's primary-source identification independently), PMID **43262804**, PMID **43263580**, PMID
**43265454**. **Recomputed from the bytes:** both DepMap 24Q4 sha256 values; all 222 Sim 41 figures; the
`SLFN11` values; the `MYC`/`CCNE1`/`CCND2`/`RB1`/`CDK6` branch numbers. **Re-grepped tonight:**
`sims/*/*_per_gene.csv` for `RHOH`, `RAC1`, `ALKBH5`, `METTL3`, `METTL14`, `YTHDF1`, `FTO` (absent) and
`NLRC5` (**present**, sim 46).

**Re-fetched by specialists** (34 PMIDs by the supplement specialist; ~65 records plus named anchors by the
food specialist; the bioavailability specialist's list includes PMC13311142, FR doc 2024-05619, NDA 209936,
EMEA/H/C/004334, NCT03458728, NCT03886649, the Kisqali and Aliqopa labels, and the gnomAD and EMA
datasets). ⚠ **Checked at TITLE level only by the food specialist, and therefore the weakest links in this
file:** 11673071, 42994596, 36615603, 42922451, 36304817, 42653808, 12376503, 29691233, 11361045. **Full text actually read** — and this is the
part that matters, since ~165 of V3's 175 night-22 identifiers were checked at title/abstract level only
and its one clear defect was found **by reading full text**: 30863990, 31719649, 35008681, 32806706,
42314514.

**CARRIED and NOT re-verified tonight — stated so nobody reads this file as fully refreshed:** the
tazemetostat **FDA** withdrawal facts (91 FR 37120; re-verified night 22, not tonight); the D1/D4
posteriors and Sim 13's numbers; the `L-V1-CDK-BRANCHDIFF` stall; `NCT06820957`'s TERMINATED status; four
of the seven human PK studies behind the 0.90 figure (24419562, 29480324, 37639334, 35594703 — three of
seven were re-fetched); PMID 12649196, seen only as a reference string; PMID 39713774 (oral etoposide in
relapsed Ewing); the 0.90 class figure itself; night 22's V3 E2F-module numbers; and the carried PK figures
behind the dietary audit's concentration-mismatch column (EGCG 77.9 ng/mL, sulforaphane 0.7–3.7 µM, fisetin
0.035 µM, berberine 0.68%, and a human apigenin/luteolin 0.03–0.34 µM that is **uncited in `v1-summary-v3`**
and should be treated as `[VERIFY]` until sourced).

⚠ **"Zero fabricated identifiers" is NOT "clean."** Five read-time defects were found tonight that **no
identifier grep would show**: PMID 30863990 back-attributes etoposide–OATP2B1 to a paper about **OATP1B1**;
31719649's abstract contradicts its own table; 35008681's abstract merges two experiments; 21077648's
"organic anion transporters" are **OATs, not OATPs**; 30652318 is **monkey** OATP2B1.

---

## 10. What I Could Not Establish

1. **What `TE441T` is.** Unresolved, 0.35, **unmoved**. Sim 62 is evidence about arithmetic, not about the
   line, and I did not attempt the label question.
2. **`IB120`'s cell-line provenance — NOT ATTEMPTED TONIGHT, and that is a choice I am naming.** The brief
   permitted a *different* approach (DSMZ numeric `ACC-###` space or a catalogue export) and forbade
   re-issuing the two calls that returned HTTP 200 with zero occurrences. I spent the budget on Sim 62 and
   the OATP question instead. **The only permitted wording therefore still holds: *"not in these three
   resources"*, never *"not a real line."***
3. **The second link of the CDK4/6i hazard chain** — that a lowered E2F module lowers **alkylator** kill.
   **No alkylator and no etoposide is in the 180 combinations**, the TNBC precedents are a different drug
   class, and **n = 0 on the CIC branch.** FH-23-C is the design; it was not run.
4. **Whether OATP1A2 or OATP2B1 dominates human intestinal uptake** — unresolved, and it decides how much of
   §3.3's oral-etoposide 0.30 is real.
5. **Any direct LC-MS etoposide uptake measurement into human OATP2B1 or OATP1A2 cells.** The attribution
   rests on counterflow and cytotoxicity shifts.
6. **Any human datum that a V1 compound changes backbone EXPOSURE.** Omega-3 and curcumin trials exist with
   backbone-containing regimens but report toxicity/PD endpoints, not PK, and none is in sarcoma.
7. **The gnomAD release pin** — still `[VERIFY]`, and the API carries no version string. The
   "`FUS` most constrained" ordering **reverses** in the GRCh37 lineage.
8. **Tazemetostat EMA's three residuals** — a pending application, the orphan register, and national
   authorisations. The centralised dataset is closed; those are not.
9. **The primary's Supplement (PMID 42314514)** — it holds the copanlisib-unit resolution and the
   PI3Ki × doxorubicin / vincristine / irinotecan / gemcitabine matrices. **These bear directly on the
   hazard call and exist unread.** Named as the next cheap read.
10. **`RHOH`, `RAC1`, `ALKBH5` branch values** — absent from every per-gene CSV; FH-23-A and FH-23-B are
    designs, not results. **No number was pre-assumed for any of them.**
11. **Whether ribociclib's own CYP3A4-inhibition strength matters here, and copanlisib salt-vs-base in the
    label figure** — both `[VERIFY]`.
12. ⚠ **Whether V3's published inventory contains a per-line/per-sample claim that Sim 58's median-only
    pass could not see.** That is the portable half of tonight's finding and **it is V3's to check, not
    mine.** Relayed in §7.
13. ⚠⚠ **The four `UNEXAMINED` dietary states (berberine, lycopene, kaempferol, luteolin) are claims about
    the food specialist's PubMed searches ONLY.** Triage was by **title regex with a 100-record cap**, and
    **a recall check recovered seven further papers the filter had dropped** — so recall is known-imperfect
    and named as such. **Not searched: Embase, Scopus, Web of Science, ClinicalTrials.gov, DrugBank, drug
    labels, and all full texts.** Phrase these as *"not found in PubMed under the terms used"*, never
    *"nothing exists"* (ADR-0026).
14. **No full text was read in the dietary audit.** Concentrations are missing from the abstracts of
    37895893, 39519817, 31360305, **26454883** (the sulforaphane hazard), 15523890, 26710838 and
    **7923149** (the zinc hazard) — i.e. **the two new hazards' concentrations are unread**, which is
    exactly where a concentration mismatch would hide.
15. **Tumour-state variables that would decide whether the dietary hazards are even applicable are
    unmeasured in this phenotype:** metallothionein, NRF2, ALDH and CYP2B6. ⚠ **Metallothionein genes are
    absent from every per-gene CSV on disk** (re-grepped).
16. **The power leg of the `UNTOUCHED` admission test could not be assessed for any candidate null** — so
    no compound could have passed it even had the other three legs held.
17. **`RB1` FUNCTIONAL / PROTEIN status** — unmeasured, newly assigned to V1 from night 24, and **not
    started tonight** beyond the bounding statement in §5A. ⚠ The transcript values **do not bound it.**

### 10.1 Red-team self-challenge (ADR-0017, one pass, recorded as the skill requires)

1. **Load-bearing assumption.** That **Sim 41's three route definitions are a sound operationalisation of
   "CDK4/6i-resistance route" at all.** Everything in §2.3 inherits it. If route R is a poor construct, its
   single-line dependency is a finding about a bad ruler.
2. **Disconfirmation.** The route *construct* is well-supported — `RB1` loss is an established clinical
   CDK4/6i-resistance route. **The strongest evidence against my own reading is inside Sim 41's own
   addendum: 5 of 24 Ewing lines sit inside the CIC `RB1` range, so route R is weakly discriminating
   regardless of `TE441T`.** ⚠ **I did not search as hard for disconfirmation as for the result** — I used
   Sim 41's existing addendum numbers rather than seeking fresh contrary literature, and I am naming that
   rather than implying a symmetric search.
3. **Alternative outside my lane.** The branch "difference" may be a **patient-level artifact rather than a
   disease-level one**: the branch is **2 patients**, and `TE441T` is one of them, so *any* figure carried by
   one line is also carried by one patient. That is an **ADR-0033 / provenance** reading, not a V1 mechanism,
   and it fits none of V1–V4 cleanly. ⚠ **Flagged rather than forced into a vector** (golden rule 8).
4. **Flip test.** If the route construct is wrong: **the methodological finding SURVIVES** — the
   median-vs-route estimator mismatch (§2.2) is construct-independent arithmetic. **The specific claim about
   `L-V1-CDK-BRANCH-RESISTANCE` does NOT survive**, so it is tagged **construct-contingent** as well as
   driver-contingent.
5. **Steer audit.** My dispatch brief named this item, predicted it was cheap, and framed it as a median
   pass. **I tested rather than confirmed:** I added the route arm the brief did not ask for, and that is
   the arm that fired. ⚠ **And the brief was wrong in three places I had to correct** — the "authors' own
   framing" attribution (§4.1), the OAT-vs-OATP transporter family (§3.4), and the implication that copanlisib's
   withdrawal was recent (it is 2024-03-18). **A steer reframes the search; it supplies no evidence tier.**

---

## 11. Proposed ready-to-paste rows — **I have applied NONE of these**

Per the dispatch brief, I do not edit `leads-register.md`, `findings-ranking.md` or `sims/00-INDEX.md`.
**Rows that credit no night to my own lane are proposed as such, honestly.**

### 11.1 For `sims/00-INDEX.md`

```markdown
## Sim 62 (2027-01-02, night 23 — the V1 Rate-Limiting lane, run on `claude-opus-5`)

| Sim | Question | Data | Headline result | Kill criterion |
|---|---|---|---|---|
| **62 — `62-te441t-sensitivity-v1-figures/`** | **The with-and-without-`TE441T` sensitivity pass over V1's DepMap CIC-branch figure inventory — the cheapest open item in the vector, left for V1 by Sim 58 and open on OWNERSHIP, not difficulty.** Unlike V3's half, V1's headline claim (`L-V1-CDK-BRANCH-RESISTANCE`, via Sim 41's `K-41-B1/B2/B3`) rests on **three per-LINE resistance ROUTES evaluated on individual cell lines and never on a median**, so a median leave-one-out says **nothing** about it. Two arms: medians (Sim 58's design, reused) and **routes (new)**. | **Real data, NOTHING FETCHED.** DepMap 24Q4 `Model.csv` (645,696 B) + `OmicsExpressionProteinCodingGenesTPMLogp1.csv` (506,628,654 B), cached by Sim 14, **both sha256 RECOMPUTED from the bytes and MATCHING** Sim 14's and Sim 58's records. **Expression only** (ADR-0031); CIC branch **3 lines / 2 patients**, Ewing **24 lines / 23 patients** (ADR-0033), never pooled (ADR-0029). Estimator, thresholds, detection floor (**0.1, Sim 41's, NOT Sim 58's 0.0 — declared in advance**) and pseudocount (**none, by construction**) declared in the script before the run (ADR-0030). Grounding **exit 0**, 57 rows, **recorded WEAK** (2 nested spans reproduced). | ⭐⭐ **`K-62-R1` FIRES: route `R_rb1_loss` is carried ENTIRELY by `TE441T` — 1 route lost vs 0 and 0 for the other two lines.** V1's branch route inventory drops from **3 to 2**. ⚠ **It does NOT kill the lead**: without the line the fired set {`E_cyclinE_bypass`, `6_cdk6_absent`} fires in 1/24 and 5/24 Ewing lines, both still branch-informative, so `K-41-B1` still does not fire. ⚠⚠ **The portable finding: the `RB1` MEDIAN barely moves (−0.0552, `A` = −0.5521, calmer than either other line), so a median-only pass — Sim 58's design — would have certified V1's `RB1` figure clean while the route it carries was entirely contested-line-dependent. Not just the right threshold but the right ESTIMATOR.** `K-62-M1` **does not fire (0 of 37** on the pre-registered reading; 2 — `AURKA`, `MYC` — on the existence reading that overstates), and the Sim 58 mechanism **replicates**: `TE441T` is the extreme in **89.2%** of genes, median \|LOO\| **0.1363** vs 0.2900 / 0.2473. `K-62-R2` does not fire but is **FLOOR-LIMITED** (both remaining lines reach ≥2 routes only via a floor-defined route). ⭐ **`CCNE1`'s complete separation is `TE441T`-INDEPENDENT** (lowest CIC value is `NCCCDS1X1C1` 4.9160 > Ewing max 4.5466) and **`CCND2` gets STRONGER without the line** (separation widens from 0.204 to 2.44 log2). `K-62-S1`: published CIC `SLFN11` median **0.2750 IS `TE441T`'s own value**; **0.4658** without it — **retracts nothing**, creates a reporting requirement. ⚠ **ADR-0040 defect RECORDED not fixed: Sim 41's `R_rb1_loss` is a COMPOUND criterion (an OR); evaluated both ways, no criterion sited on the split legs, Sim 41 NOT retrofitted.** ⚠ **Does NOT write that `TE441T` is or is not a CIC-DUX4 line; label-error confidence 0.35, unmoved.** | **`K-62-G0`** adequacy gate **evaluated FIRST, PASSES — 222/222 figures reproduce to ±0.01** (sha256 ×2, 3/3 CIC with expression, 24/23 Ewing); confounder: *a different quantity is not a failed reproduction* · **`K-62-M1`** fires if attributable excess `A` > **0.50** log2(TPM+1); confounder: *n=3 and n=2 medians are DIFFERENT ESTIMATORS, so some movement is guaranteed* — hence scored on the LOO triple, not on `TE441T` alone · **`K-62-R1`** fires if dropping `TE441T` loses ≥**1** of 3 routes **and strictly more than either other line**; confounder: *a singleton-fired route is lost whenever its line is removed* · **`K-62-R2`** fires if <**2 of 2** remaining lines fire ≥2 routes; confounder: *route 6 is DEFINED ON the floor* · **`K-62-S1`** a reporting requirement, no threshold. **Every non-firing criterion pre-committed to "NOT CLOSED", never "established"** (ADR-0040); no bar was re-cut after the data (ADR-0034). |
```

### 11.2 For `findings-ranking.md`

```markdown
| `L-V1-TE441T-LABEL` / Sim 62 | **V1's per-LINE route `R_rb1_loss` is carried ENTIRELY by the contested line `TE441T` (1 route lost vs 0 and 0); V1's 37 gene MEDIANS are insensitive (0 of 37), and the median arm is insensitive BY CONSTRUCTION of the estimator, not by robustness** | `Preclinical-Cell` (DepMap 24Q4 expression, 3 lines / 2 patients) | confidence **0.97** arithmetic (222/222 reproduction), **0.90** that `R_rb1_loss` is a genuine single-line dependency, **0.00** in any claim about what `TE441T` is | F-n/a (a provenance finding, not an intervention) | **UNTOUCHED** — a provenance result; it changes no intervention and touches no drug | night 23 |
| `L-V1-METHOD-ESTIMATOR-BLINDSPOT` (NEW) | **A median-only leave-one-out certifies figures whose per-line route verdicts are single-line-dependent. ADR-0040's "use the bar that answers the question" extends to the ESTIMATOR, not only the threshold** | — (a methodology finding; no evidence tier) | **0.95** — demonstrated on `RB1`, where the median is calmer than the other lines' while the route is wholly contested-line-carried | F-n/a | **UNTOUCHED** | night 23 |
| `L-V1-POLYPHENOL-EXPOSURE-DROP` | **Falsifier's SECOND leg also fails — 3 of 5 backbone agents are documented OATP1A2/2B1 substrates (all in vitro, no human transporter experiment). The row survives and the TRANSFER SPLITS BY ROUTE: ≤0.05 for the IV backbone, ~0.30 (0.15–0.45) for ORAL ETOPOSIDE on one human datum (PMID 12389073, grapefruit juice, AUC −26.2%, n=6)** | `Clinical-Trial` (human PK) for the class; `Preclinical-Cell` for the substrate attributions | **0.90** the class is real (7 human PK studies + a review reporting 72% of analyses decreased) against the split transfer above. ⚠⚠ **BOTH HALVES MUST BE QUOTED TOGETHER** | F1 (the compounds are accessible; that is what makes it a hazard) | 🔴 **BLUNT — HAZARD.** ⭐ **But the most phenotype-relevant line: IFOSFAMIDE has the WEAKEST OATP link of the five — the agent that produced the complete radiographic response is the one LEAST exposed to this mechanism** | night 23 |
| `L-V1-CDK4-6-PI3K-HAZARD` (NEW) | **The CDK4/6 + PI3K synergy is PRIMARY-SOURCED (PMID 42314514, Gloege et al.) and reported ON ITS HAZARD: the primary's own abstract says ribociclib gives "G0/G1 arrest with MINIMAL EFFECT ON VIABILITY" alone. ⚠ Three framings in circulation — "non-genotoxic", "maintenance or bridge", "cancer stem cell" — are the COMMENTATOR's (PMID 43262804), absent from the primary's full text** | `Preclinical-Animal` (2 Ewing xenografts; fusion-POSITIVE throughout) | **0.30 BLUNT, UNCHANGED from night 22** — better sourced, not moved. Substrate loss measured one step deeper (combination E2F module −1.233 / −1.576 / −1.670 log2, deeper than either single agent in 3/3); **the link from module fall to ALKYLATOR kill is still INFERENCE** | F4 — **copanlisib's FDA approval (NDA 209936) was WITHDRAWN effective 2024-03-18, 89 FR 19327, verified live 2027-01-02; EMA authorisation NEVER existed (application withdrawn 2021-12-20)**. R-reason: confirmatory trial failed to verify benefit | 🔴 **BLUNT — HAZARD.** ⚠ **The alkylator interaction is `UNEXAMINED`, not `UNTOUCHED`: no alkylator and no etoposide appears in any of the 180 combinations.** ⚠ Concentration mismatch: ribociclib 15 µM ≈ 12× free Cmax; copanlisib 0.5 µM ≈ 3.3× free Cmax | night 23 |
| `L-V1-GGAA-CONTRAST` (NEW, `[Forward Hypothesis]`) | **A target whose activation depends on a GGAA microsatellite should NOT be maintained on a CIC branch — an EWSR1::ETS mechanism CIC-DUX4 does not use. `RHOH` is the cleanest instance (PMID 43263580: promoter activation ~5-fold, LOST without the GGAA region)** | `Theoretical` for the prediction; `Preclinical-Cell` (fusion-positive) for the source | **0.00 — NOT ASSESSED.** `RHOH` and `RAC1` are **absent from every per-gene CSV on disk** (re-grepped night 23); no number is pre-assumed | F5 concept-only | **UNEXAMINED** — nobody has looked, and an *a priori* expectation is not an examination | night 23 |
| `L-V1-ALKBH5-MYC-UNEXAMINED` (NEW) | **An epitranscriptomic input to oncogenic transcriptional amplitude (`ALKBH5` "sustained MYC expression while destabilising `NLRC5`", PMID 43265454) — an axis V1 has NEVER examined** | `Preclinical-Animal` for the paper; the compound/axis carries **no project tier because no lane has tiered it** | **0.00 — NOT ASSESSED.** ⚠ OSTEOSARCOMA, not round-cell; the MYC claim is ONE CLAUSE of an abstract about antigen presentation; `ALKBH5`/`METTL3`/`METTL14`/`YTHDF1`/`FTO` absent from every per-gene CSV. ⚠ Mild pressure against it, stated before any test: **branch `MYC` is NOT elevated** (CIC 6.5413 vs Ewing 7.2000, Δ −0.6587, Sim 62) | F5 | **UNEXAMINED** | night 23 |
| `L-V1-DIETARY-UNTOUCHED-IS-COVERAGE` (NEW) | **V1's dietary track has ZERO `UNTOUCHED` compounds: 0 of 14. Four are `UNEXAMINED`; the other TEN have direct oxazaphosphorine or nitrogen-mustard experiments that no earlier V1 night had retrieved. V1's earlier `UNTOUCHED*` labels (EGCG, selenium, omega-3, berberine) were SEARCH-COVERAGE STATES, not examinations — the same defect V3 found in itself on night 22, running the other way** | mixed per compound; the **audit itself** carries no evidence tier | **0.90** that the relabelling is correct as a coverage statement. ⚠ **0.00 that any compound is thereby safer** — evidence is non-sarcoma, at ~10–1000× food-achievable concentration, and biased toward synergy publications | F1 (dietary compounds are accessible — which is what makes the hazards matter) | ⚠ **3 BLUNT candidates (curcumin carried, sulforaphane, zinc), 4 PROTECT candidates, 3 conflicted, 4 `UNEXAMINED`. NO compound passes the 4-leg `UNTOUCHED` admission test (tumour endpoint · activation-competent agent · power · achievable exposure)** | night 23 |
| `L-V1-ZINC-ALKYLATOR-BLUNT` (NEW) | **Zinc pre-treatment reduced melphalan, cisplatin and Adriamycin antitumour activity in a nude-mouse bladder xenograft (PMID 7923149); metallothionein binds melphalan covalently, cell-free (PMID 7880833). Zinc had been UNCALLED in V1** | `Preclinical-Animal` (mouse xenograft) / `Preclinical-Cell` (cell-free) | **0.40** that the metal–thiol sequestration route is real in a metallothionein-expressing tumour; **≤0.10 (judgement) at dietary exposure.** ⚠ Bounds: 1982–95 abstracts, **no replication found**, **injected zinc salts not dietary zinc**, cyclophosphamide appears only in a normal-marrow paper, and **the opposite sign appears with temozolomide** | F1 | 🔴 **BLUNT (candidate) — reported as a HAZARD.** ⚠ Metallothionein, NRF2, ALDH and CYP2B6 state in this phenotype is **UNMEASURED**; metallothionein genes are **absent from every per-gene CSV on disk** | night 23 |
| `L-V1-SULFORAPHANE-ALKYLATOR-BLUNT` (NEW) | **Upgraded from BLUNT-on-mechanism to BLUNT on direct in-cell data: sulforaphane raised the mechlorethamine IC50 3.4–13× in mouse keratinocytes and a transformed line, and the effect is Nrf2-dependent (PMID 26454883)** | `Preclinical-Cell` (mouse keratinocytes + a transformed line) | **0.35**. ⚠ **Concentration UNREAD — the abstract carries none**, and that is where a mismatch would hide | F1 | 🔴 **BLUNT (candidate) — HAZARD.** ⚠⚠ **Cross-vector: sulforaphane is carried by V3 (HDAC modulation) and V4 (possible MHC-I upregulation). The hazard must travel with it into both** | night 23 |
| `L-V1-CITATION-DEFECT` | **Five read-time defects found tonight that NO identifier grep would show: PMID 30863990 back-attributes etoposide–OATP2B1 to a paper about OATP1B1 · 31719649's abstract contradicts its own table · 35008681's abstract merges two experiments · 21077648's "organic anion transporters" are OATs (SLC22), NOT OATPs — V1 night 18 used it as OATP support · 30652318 is MONKEY OATP2B1** | — (a citation-integrity finding) | **0.95** — each found by reading, four at full text | F-n/a | **UNTOUCHED** | night 23 |
```

### 11.3 For `leads-register.md`

```markdown
| `L-V1-TE441T-LABEL` (Sim 62) | **V1's half of the `TE441T` sensitivity pass, executed. `K-62-R1` FIRES on route `R_rb1_loss`: 1 route lost vs 0 and 0. The median arm does not fire (0 of 37) and is insensitive BY CONSTRUCTION. `CCNE1`'s separation is `TE441T`-INDEPENDENT; `CCND2` gets STRONGER without the line** | **23** (2027-01-02) | **0.97** arithmetic · **0.90** that `R_rb1_loss` is a genuine single-line dependency · **0.00** in any claim about what the line is | `Preclinical-Cell` — transcript only, 3 lines / 2 patients | **YES — method AND direction.** Sim 58 (night 22) ran the MEDIAN design over V3's inventory; this adds the **per-LINE ROUTE arm that a median LOO structurally cannot reach**, and it was run as a falsification attempt on V1's own headline | `K-62-R1` (magnitude: ≥1 route of 3 lost, strictly more than either other line; confounder: a singleton-fired route is lost whenever its line is removed → scored over the LOO triple) — **IT FIRED** | **`EXPLORING`, night 1 of this row.** ⚠ **Does NOT kill `L-V1-CDK-BRANCH-RESISTANCE`** — `K-41-B1` still does not fire; the route inventory drops 3 → 2. ⚠ **NO NIGHT IS PROPOSED FOR THE 222/222 REPRODUCTION** — reproducing one's own arithmetic is hygiene, not evidence, the standard Sim 58 set. ⚠ **Label conflict UNRESOLVED, 0.35, unmoved; `TE441T` is the branch's entire second patient and is NOT dropped** |
| `L-V1-METHOD-ESTIMATOR-BLINDSPOT` (NEW) | **A median-only leave-one-out certifies as robust a figure whose per-line route verdict is wholly single-line-dependent — demonstrated on `RB1`, where the median is CALMER than the other lines' (`A` = −0.5521) while the route is entirely contested-line-carried. ADR-0040's "use the bar that answers the question asked" extends to the ESTIMATOR, not only the threshold** | **23** (2027-01-02) | **0.95** — it is a demonstrated arithmetic fact, not an inference | — (methodology; no evidence tier) | **n/a — night 1** | the finding dies if no published project claim anywhere rests on a per-line or per-sample verdict rather than an aggregate — ⚠ **one already does (`K-41-B1/B2/B3`), so this leg cannot close in the negative** | **`EXPLORING`, night 1.** ⭐ **Relayed to V3: Sim 58 was medians-only, so V3 should check whether any of ITS claims rests on a per-line/per-sample verdict.** ⚠ **It does NOT invalidate Sim 58** — Sim 58 answered the question V3's figures posed; V1's figures posed a different one |
| `L-V1-POLYPHENOL-EXPOSURE-DROP` | **The falsifier's SECOND leg fails too: 3 of 5 backbone agents are documented OATP1A2/2B1 substrates (doxorubicin OATP1A2; etoposide OATP2B1, indirect; vincristine OATP2B1, weak) — all in vitro, NO human transporter experiment for any of them. The row survives, and the TRANSFER NUMBER SPLITS BY ROUTE rather than sitting at one figure** | **23** (2027-01-02) — **night 3 of this row** | **0.90** the class is real (unchanged) against **≤0.05** transfer to the IV backbone and **~0.30 (0.15–0.45)** to **oral etoposide**, the latter on **one human datum (PMID 12389073, grapefruit juice, oral etoposide AUC −26.2%, n = 6, CYP3A/P-gp co-modulation NOT excluded)**. ⚠⚠ **BOTH HALVES TOGETHER, ALWAYS** | `Clinical-Trial` (human PK) for the class; `Preclinical-Cell` for the substrate attributions | **YES — direction.** Nights 1–2 accumulated studies showing the class is real; **night 3 attacked the row's own falsifier from the mechanism side and the transfer SPLIT, raising one sub-axis while lowering another.** Not more of the same evidence | **Both legs of the stated falsifier have now FAILED** — oral etoposide is in use (PMID 39713774) **and** a backbone agent is an OATP substrate. ⚠ **The row can no longer be killed by its original falsifier and NEEDS A NEW ONE** (proposed: a human PK study of any V1 compound with oral etoposide showing AUC GMR ≥ 0.85) | **`EXPLORING` → candidate `CORROBORATED`, 3 nights, the owner's call and not mine.** ⚠⚠ **I am NOT proposing `OWNER-READY`**: the class half is established pharmacology this project did not discover, and the project's own contribution — the transfer to this backbone — is ≤0.05 for the IV agents and rests on **6 patients** for the one oral agent. ⭐ **IFOSFAMIDE has the WEAKEST OATP link of the five; the agent behind the complete radiographic response is the LEAST exposed.** ⚠ **Not an instruction about anyone's intake** (`SCOPE.md`) |
| `L-V1-CDK4-6-PI3K-HAZARD` (NEW) | **The CDK4/6 + PI3K item resolved to its PRIMARY (PMID 42314514) and reported on its HAZARD. The primary's own abstract: ribociclib gives "G0/G1 arrest with MINIMAL EFFECT ON VIABILITY" alone — that IS the substrate-loss mechanism, stated by the authors about their own data. ⚠⚠ Three framings in circulation are the COMMENTATOR's (PMID 43262804) and are ABSENT from the primary's full text: "non-genotoxic", "maintenance or bridge", "tumor-initiating / cancer stem cell"** | **23** (2027-01-02) | **0.30 BLUNT — UNCHANGED from night 22.** Better sourced, not moved. Combination E2F-module fall **−1.233 / −1.576 / −1.670** log2 (A673 / EW8 / TC32), deeper than either single agent in 3/3 | `Preclinical-Animal` (2 Ewing xenografts), **fusion-POSITIVE throughout** | **NO — same direction as night 22's V3 call, reached from a different source.** A better citation for an unchanged number is not an independent night | the hazard is not supported if ribociclib pre-exposure shifts the activated-ifosfamide IC50 by **< 2-fold in ≥ 2 of 3 lines** (FH-23-C; confounder: arrest reduces cell number independently, so score IC50 shift at **matched viable-cell input**, not raw survival) | **`EXPLORING`, night 1 of this row, NO night credited to the hazard call itself.** ⚠ **The alkylator interaction is `UNEXAMINED`, not `UNTOUCHED` — no alkylator and no etoposide appears in ANY of the 180 combinations** (the only cytotoxics are gemcitabine, vincristine, irinotecan/SN-38, doxorubicin). ⚠ **Driver-robustness on the CIC branch is UNMEASURED — do NOT write "CDK4/6i is driver-robust."** ⚠ **F4: copanlisib FDA approval WITHDRAWN 2024-03-18 (89 FR 19327, verified live); EMA authorisation NEVER existed.** ⚠ Concentration mismatch: ribociclib 15 µM ≈ **12× free Cmax** |
| `L-V1-DIETARY-UNTOUCHED-IS-COVERAGE` (NEW) | **V1's dietary track has ZERO `UNTOUCHED` compounds — 0 of 14. Four `UNEXAMINED`; ten have direct alkylator experiments no earlier V1 night retrieved. V1's earlier `UNTOUCHED*` labels were SEARCH-COVERAGE STATES, not examinations** | **23** (2027-01-02) | **0.90** the relabelling is right as a coverage statement · ⚠ **0.00 that any compound is thereby safer** | mixed per compound; the audit carries no tier of its own | **n/a — night 1 of this row.** ⚠ It is the **same defect V3 found in itself on night 22**, reached independently in a different vector, which makes it a **cross-vector pattern rather than a second night for either lane** | the audit's own 4-leg `UNTOUCHED` admission test — tumour endpoint · activation-competent agent · power · food-achievable exposure. ⚠ **Written AFTER the queries but BEFORE any classification, stated plainly; none of the 14 passes, and the power leg could not be assessed for any candidate null** | **`EXPLORING`, night 1.** ⚠⚠ **This is NOT good news about any compound** — the evidence is non-sarcoma, at ~10–1000× food-achievable concentration, and **biased toward synergy publications** (a title-regex query retrieves positive-direction papers). **Ten states moved from "nobody looked" to "somebody looked", NOT from "unknown" to "safe."** ⚠ Search recall is known-imperfect: 100-record cap, and a recall check recovered **7 further papers the filter had dropped**; Embase, Scopus, WoS, ClinicalTrials.gov, DrugBank, labels and all full texts **not searched** |
| `L-V1-CURCUMIN-ALKYLATOR-BLUNT` | ⚠ **CAVEAT ONLY, NO RE-GRADE: the row's "no replication in either direction" clause is OVERSTATED — four opposite-direction or null direct papers exist (27895780, 18718065, 22826883 with an unclear in-vivo arm, 9487365)** | **23** (2027-01-02) — ⚠ **proposed as crediting NO NIGHT to the row's own direction** | **unchanged.** The defect is in the row's *coverage* clause, not in its grade | unchanged | **NO — this is a correction to a clause, not new evidence in either direction** | unchanged | **Status unchanged.** ⚠ **The row was deliberately NOT re-graded** (ADR-0025 §1: a defect in earlier work is **recorded, not quietly fixed**). The caveat is proposed; **applying it is the owner's call, not mine** |
| `L-V1-RB1-FUNCTIONAL-GATE` (NEW — opened so the night-24 assignment has somewhere to land) | ⚠⚠ **`RB1` FUNCTIONAL / PROTEIN status is UNMEASURED in this phenotype, and the TRANSCRIPT values DO NOT BOUND IT. What exists: Sim 49 tissue Δ −1.0023 and DepMap cell-line values (CIC median 3.2555 vs Ewing 4.4973, Δ −1.2418) — mRNA abundance, not pRb protein and not Rb-pathway competence, which is a PHOSPHORYLATION state. The night-20 "50% of 1,043 specimens Rb-positive" figure is IHC in OTHER cohorts** | **23** (2027-01-02) | **0.00 — NOT ASSESSED.** The row exists to hold a state, per the `L-V1-TIMOSAPONIN-UNEXAMINED` precedent | — (no tier; nothing has been measured) | **n/a — this row claims no night of evidence for anything** | **n/a — there is no lead yet to kill** | **`UNEXAMINED`, and the distinction is the row's whole purpose.** ⭐ **Tonight's one free contribution: Sim 62's `K-62-R1` shows the transcript leg of `RB1`-lower is carried ENTIRELY by the contested line** — fired only by `TE441T`, margin **0.1553 log2(TPM+1)** below an Ewing minimum that **5 of 24** Ewing lines sit inside the CIC range of, with the median moving only −0.0552. **So the gate's transcript leg is WEAKER than it looked before tonight.** ⚠ **Not started otherwise — budget went to priorities 1–3.** Next cheap step is a **SEARCH**, not a sim: does any public PROTEIN-level resource (CPTAC, DepMap proteomics, an RPPA panel) hold pRb or phospho-Rb for any CIC-branch or round-cell line at all |
```

---

**BREAKTHROUGH CANDIDATES: none**

*Reasoning, stated because "none" must be earned and not defaulted to.* Three rows were weighed and all
three were declined. **`L-V1-TE441T-LABEL` / Sim 62** is the night's real result and `K-62-R1` genuinely
fired — but it is **one night**, and a lead never reaches the owner on one. **`L-V1-METHOD-ESTIMATOR-
BLINDSPOT`** is the most portable thing here and is also **one night**. **`L-V1-POLYPHENOL-EXPOSURE-DROP`**
is the hard case: it **does now have three nights with genuinely differing independence axes** (data on
night 2, direction tonight), and its class half sits at 0.90. I am still not proposing it, for two reasons
that cut against my own lane's work: the 0.90 half is **established human pharmacology this project did not
discover**, and the half that *is* this project's contribution — transfer to this backbone — stands at
**≤0.05** for the IV agents and rests on **six patients** for the single oral agent, with **CYP3A and P-gp
co-modulation not excluded**. ⚠ **The promotion question is nonetheless now live and belongs to the owner,
not to me: the row reached its third night tonight.** `L-W1-K3` remains the only `OWNER-READY` row in the
repository, and it is a negative result and a design constraint.
