# Sim 38 — the A673 route closes, and *NLRC5* gains sufficiency in the wrong species

**Night 14 · 2026-12-26 · branch `AmmarArnt/nightly-research-n14`**

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**
> `SCOPE.md` was checked against this lane before the night was planned: gene-perturbation
> transcriptional readouts in cell lines and a registry availability census touch no
> individual, no regimen, no dose and no timing.

---

## 0. The answers, in one paragraph each

**Priority 1 is RESOLVED, and the answer closes the route.** Night 13's `A673 × CRISPR
Knockout` **HTTP 504** is settled — not by re-asking the negative, which **returned both
`200 []` and `504` to the identical request in this one session**, but from the **positive
side**: a **saturated** census of the SigCom LINCS CRISPR-KO universe covering **8,800
signatures over 19 named cell lines**, in a run where the **adequacy gate passed 10/10**.
**A673 is not in it. Not one sarcoma line of any kind is in it.** A673 carries **25
records, all `Chemical`**; SK-ES-1 the same. **This is a VERIFIED ABSENCE, and night 13's
"one cheap move that could make tonight's positive on-lineage" does not exist.**

**Priority 2 is attempted and comes back NOT EVALUABLE — for a new reason.** In HUVECs
with **no interferon at all**, *NLRC5* sits at **10.459** on the provider's log2 scale,
**far above the floor** — so the blocker that made three of Sim 36's four arms
unevaluable (the gene reading 0.483 / 0.689 TPM without IFNα) **does not apply in this
cell.** What fails instead is the knockdown itself: *NLRC5* falls **−0.655** but with only
**7/9 sign agreement**, so `K-38-B0` **FAILS** and the arm is NOT EVALUABLE. **The IFN-low
question is now blocked by reagent quality, not by the detection floor — a different and
more tractable block.**

**And a third context arrived by accident, in the opposite direction.** I pre-registered
GSE233194 as a CRISPR **knockout**; it is *"Targeted demethylation and **activation** of
NLRC5."* The adequacy gate caught it — *Nlrc5* **rises** +1.911 / +3.662 / +2.691 with
full sign agreement, so `K-38-C0` **FAILS 3/3** and all three arms are NOT EVALUABLE as
written. Re-read **post-hoc** as the gain-of-function experiment it is, it is the
**sufficiency half** of Sim 36's necessity result: the class-I module rises **+0.361 /
+2.086 / +2.239** against flat-to-falling housekeeping, at the **99.7th / 100.0th /
100.0th percentile** of a 10,000-draw null — and in the TDMa arm **the interferon
programme moves the OPPOSITE WAY (−1.718, 6/6 full sign agreement) while the class-I
module rises**, which no bystander effect can produce.

---

## 1. Part A — the LINCS A673 question, settled from the positive side

### 1.1 Why the negative query could not settle it

| Attempt | Status | Latency |
|---|---|---|
| 1–4 (in-script, recorded) | **504 Gateway Timeout** | 60.3–60.4 s each |
| ad-hoc probes earlier in the same session ⚠ | **200, empty array** | < 1 s |

⚠ **The ad-hoc `200 []` responses are an out-of-script observation and are labelled as
such here and in `MANIFEST.md`; the script's own provenance captured only the four 504s.**
What matters is that **the identical request produced two different outcomes in one
session.** An empty body from an endpoint that intermittently 504s on that query is as
likely to be a failed enumeration as an answer. **Under ADR-0026 it is not a verified
zero, and this night does not rest on one.**

### 1.2 The positive-side census — declared stopping rule, and it saturated

Declared before the run: pages of **200**, stop after **20** consecutive pages adding no
new cell line, hard cap **120 pages**; a run ending on the cap is reported **unsaturated**.

- **Ended: SATURATED** — 20 barren pages, at page 44, after **8,800 records**.
- **19 named cell lines**, plus one `<<missing cell_line field>>` bucket:
  `A375 · A549 · AGS · BICR6 · DANG · DLD1 · ES2 · HCC44 · HS944T · HT29 · HUH751 ·
  IPC298 · LCLC103H · MCF7 · NPC · PC3 · SNU761 · U251MG · YAPC`
- **A673: absent.** **Sarcoma lines in the whole CRISPR-KO arm: zero.**

⚠ **One honest wrinkle, recorded:** the **first execution** of this census (preserved as
`run_log_fetch_attempt1.txt`) ended **BLOCKED at page 42 with a 504 after 8,400 records
and 17 lines** — i.e. **UNSATURATED**, as the rule required it to be reported. The second
execution saturated. **Both runs are on disk; the verdict rests on the saturated one and
the unsaturated one is not hidden.**

### 1.3 The adequacy gate passed in the same run

All **10/10** cell lines Sim 36 found *NLRC5* knockouts in returned records at **HTTP 200**
under the **identical query shape** (A375, A549, AGS, BICR6, ES2, HT29, MCF7, PC3, U251MG,
YAPC — 5/5 each, capped). **In that same run, `A673 × CRISPR Knockout` returned n = 0 at
HTTP 200.** Gate passing + target zero, in one run, plus a saturated positive census:
**three independent routes to the same answer.**

### 1.4 What A673 and its neighbours actually carry

| Line | CRISPR-KO | Unfiltered (capped 25) |
|---|---|---|
| **A673** (Ewing) | **0** (HTTP 200) | **25, all `Chemical`** |
| **SKES1 / SK-ES-1** (Ewing) | blocked | **25, all `Chemical`** |
| **U2OS** (osteosarcoma) | blocked | **25, all `Overexpression`** |
| 28 other round-cell/sarcoma names | **BLOCKED** (20 s timeout) | blocked |

**The 28 blocks are recorded as blocks, never as zeroes** (ADR-0026). The census carries
the verdict; these corroborate it.

**And the other half of the route is closed too, also from the positive side:** the
unfiltered `pert_name = NLRC5` query returns **21 signatures, every one
`pert_type = CRISPR Knockout`** — so there is **no *NLRC5* overexpression signature and no
*NLRC5* shRNA signature** anywhere in SigCom. Night 13 found the same thing; tonight
establishes it by a method that **does not depend on a negative response**, because the
combined `NLRC5 × Overexpression` and `NLRC5 × shRNA` queries both **504'd/timed out**.

> **The consequence to carry.** U2OS *does* have an Overexpression arm, so the
> **perturbation type** exists for a sarcoma line — but the **gene** does not exist in it.
> **Night 15 must not chase this combination: it is closed from the positive side.**
> `L-V34-NLRC5-SARCOMA-GAP` should go **0.80 → 0.90** on the LINCS half alone.

---

## 2. Part B — HUVEC, the IFN-low second human context

### 2.1 `K-38-B0` FAILS: the knockdown is UNVERIFIED

*NLRC5*: control median **10.4587**, siNLRC5 median **9.8034**, contrast **−0.6553**,
**sign agreement 7/9**, not full. One of three siNLRC5 replicates (10.812) sits **above**
two of three controls (10.444, 10.459).

**The arm is NOT EVALUABLE.** A weak knockdown is not a licence to read the module. This
is Sim 36's own rule, kept verbatim, and it fires against the lead's convenience.

⚠ **It is also the only statement n = 3 vs 3 unpaired could have supported.** The
two-sided Mann-Whitney floor at 3 v 3 is **p = 0.1**, so **no p-value here could have
reached significance by construction** and none is offered — declared before the run.

### 2.2 The distinction that is worth more than the verdict

***NLRC5* reads 10.4587 in HUVECs with no interferon whatsoever.** Sim 36's IFN-low arms
failed because the gene read **0.483 / 0.689 TPM** — below the floor, in a cell where
*NLRC5* is IFN-induced from near-nothing. **In endothelium it is constitutively well
expressed.**

So the night-13 statement *"the IFN-low question is open in both directions"* can be
sharpened: **it is open, and it is now known to be ANSWERABLE in a human cell that is not
interferon-dependent for *NLRC5* expression.** The block has moved from "the gene is not
there to knock down" to "this particular siRNA did not knock it down consistently."
**That is a reagent problem, which another series can fix; the floor problem was not.**

### 2.3 Computed but NOT EVALUABLE — reported so the next night is not blind

Reported **only** because an unevaluable arm still shows a later night where to look.
**It is not a result and is not used to move any confidence.**

| Panel | median contrast | full sign agreement |
|---|---|---|
| class-I module (9/9 scored) | **+0.1079** | **0/9** |
| housekeeping (5/5) | **+0.2169** | 0/5 |
| IFN non-class-I (6/6) | +0.2047 | 1/6 |

module − housekeeping = **−0.109** against a bar of **−0.30**. ***Had the gate passed,
`K-38-B1` would have FIRED.*** Per gene, *HLA-B* **+0.554**, *HLA-C* **+0.711** and *B2M*
**+0.788** all **rise**; *TAP1* −0.029, *TAP2* −0.055, *PSMB8* −0.114, *PSMB9* +0.235,
*HLA-A* −0.041. The module sits at the **81.74th percentile** of the 10,000-draw null —
i.e. it moved **up** relative to the transcriptome, the opposite direction from Sim 36.
*STAT1* **+0.044** (flat, as in Sim 36). `K-38-D1` does not fire here.

**Read this as "a weak knockdown in endothelium did not move the module", nothing more.**

---

## 3. Part C — I pre-registered the wrong perturbation direction

### 3.1 The defect, and the gate that caught it

`run_sim38.py` describes GSE233194 as *"sgNlrc5 vs sgScramble CRISPR KO"* and gates arm C
on *Nlrc5* **falling**. That came from the series' one-line `overall_design` —
*"transduced with scramble sgRNA or Nlrc5 targeting sgRNA"* — read as knockout. **The
series TITLE says what it is: "Targeted demethylation and ACTIVATION of NLRC5 augments
cancer immunogenicity through MHC class I."** An Nlrc5-targeting sgRNA in a
targeted-demethylation study is an **activation** reagent.

**`K-38-C0` FAILED in all three arms — "the gene does not fall" — and that verdict stands
in `sim38_verdict.json`, unoverwritten.** The adequacy gate caught a mis-specified
perturbation direction before a reader had to. That is what the gate is for, and it is
the second time tonight a gate has earned its place (see Sim 39 §2).

### 3.2 ⚠ And one downstream criterion is direction-blind because of the same error

`K-38-D1` fires when the IFN non-class-I panel sits **at or below** the class-I module.
For a **knockdown** that is the right specificity test — if everything falls together it
is an interferon collapse. For a **gain of function** it means the **opposite**: an IFN
panel below a rising module is exactly what specificity looks like.

**`K-38-D1` is reported as FIRED in all three arms, as declared, and was NOT re-cut.
Its firing there means the reverse of what it was built to mean.** Said here rather than
left for a reader to notice.

### 3.3 Post-hoc re-read as gain of function

Declared in `addendum_sim38_direction.py` **before it ran**, and labelled
`"post_hoc": true, "pre_registered": false` everywhere. **Only the SIGN of the module bar
is flipped; its magnitude stays 0.30.** Estimator, floor, null and seed unchanged.

| Arm | *Nlrc5* Δ | module | housekeeping | module − hk | IFN non-class-I | module null pct |
|---|---|---|---|---|---|---|
| **TDM** (2 v 2) | **+1.911** | **+0.361** | +0.022 | **+0.339** | +0.206 | **99.70** |
| **TDMa** (2 v 2) | **+3.662** | **+2.086** | −0.052 | **+2.139** | **−1.718** | **100.00** |
| **VIVO** (4 v 4) | **+2.691** | **+2.239** | −0.362 | **+2.602** | +1.065 | **100.00** |

- `G-38-C0'` **PASSES** in all three: activation verified, full sign agreement.
- `G-38-C1'` **does not fire** in all three: the module rises past the bar.
- `G-38-D1'` **does not fire** in all three, and **in TDMa in its strongest form** — the
  interferon programme moves the **opposite way** (*Oas1a* **−3.948**, *Isg15* −2.065,
  *Ifit3* −1.808, *Irf9* −1.629, *Ifit1* −1.186, *Mx1* −0.637, **6/6 at full sign
  agreement**, *Stat1* −1.422) **while the class-I module rises +2.086.** A bystander
  effect of interferon cannot produce that.
- Per gene in TDMa: *H2-D1* **+4.879**, *Psmb9* **+3.556**, *Tap1* **+2.086**, *B2m*
  +1.412, with *Tap2* the lone exception at **−0.195** (3/4 sign agreement).
- `G-38-E1` **FIRES in VIVO** — immune-content markers move **+2.482** against the
  module's **+2.239**. **The in-vivo arm is CONFOUNDED BY COMPOSITION and is excluded
  from any claim.** This criterion was **blind, pre-registered and one-directional**, and
  it worked exactly as written.

### 3.4 Hard bounds on this half, none optional

- **POST-HOC.** The direction was wrong in the pre-registration, so **nothing here is a
  blind test** and it **does not count as an independent night** on any lead.
- **Mouse melanoma. Not human, not a sarcoma, not mesenchymal: P4.**
- **The in-vivo arm is excluded** by its own blind guard.
- **TDM's module effect is small in absolute terms (+0.361)** even though its percentile
  is 99.70 — a high rank on a small number.
- **2 v 2 in both in-vitro arms.** There is no replicate-level statistic to offer and
  none is offered.
- ***H2-K1* and *Psmb8* are absent from both in-vitro tables** (5/7 panel genes scored);
  the VIVO table has all 7 but is the excluded arm.
- **Transcript only. No surface peptide–MHC anywhere.**

---

## 4. Part D — a correction to the night-13 handoff's own priority list

Night 13's priority 2 names **GSE203385** as *"the single-cell half of tonight's study,
n = 68, named and unused"* with its supplementary directory **404'ing** — "a block, not an
absence."

**Re-probed live tonight, and the characterisation is wrong twice:**

- **GSE203385 is a SuperSeries.** Its own record reads
  `!Series_relation = SuperSeries of: GSE202852`, `GSE203384`, `GSE203430`. **GSE202852 is
  the series night 13 already used.** So GSE203385 is not "unused" — it is the
  **container** of what night 13 consumed, and it holds **no data of its own**, which is
  why its `suppl/` directory returns **404**. **The 404 is not a block; it is what an
  empty SuperSeries directory looks like.**
- **Neither remaining sub-series is an *NLRC5* perturbation.** GSE203384 (scRNA-seq) and
  GSE203430 (bulk) are both *"Islets-like cells exposed, or not, to **IFNα**"* — interferon
  exposure, **no *NLRC5* perturbation at all**. **GSE203385 could never have supplied the
  second cell context night 13 asked it for.**

**Recorded, not quietly fixed** (mandate item 5). The useful consequence: **the only
genuine second cell context among the 12 GEO *NLRC5*-perturbation series was GSE159377**,
which Part B used.

---

## 5. Verdict against the pre-registered criteria

| Criterion | Outcome |
|---|---|
| **A: adequacy gate** | **PASSES 10/10** at HTTP 200, identical query shape |
| **A: census stopping rule** | **SATURATED** (run 2); **UNSATURATED/BLOCKED** (run 1, preserved) |
| **`K-38-A1`** (A673 has no CRISPR-KO signature) | **ESTABLISHED as a VERIFIED ABSENCE** by three routes |
| `K-38-B0` | **FAILS** — knockdown unverified (−0.655, **7/9** sign agreement) → arm NOT EVALUABLE |
| `K-38-B1` | **NOT EVALUABLE** (gate failed). Would have **FIRED**: −0.109 vs bar −0.30 |
| `K-38-C0` | **FAILS 3/3** — the gene **rises**; I pre-registered the wrong direction |
| `K-38-C1` | **NOT EVALUABLE 3/3** |
| `K-38-D1` | **FIRED 3/3, NOT re-cut** — and direction-blind, so its firing means the reverse |
| **`K-38-E1`** | **FIRES in VIVO** (blind, pre-registered, one-directional) → in-vivo arm excluded |
| `G-38-C0'` / `C1'` / `D1'` | **POST-HOC.** Activation verified 3/3; module rises past the bar 3/3; specificity holds 3/3, strongest in TDMa |

---

## 6. What this does to the register

- **`L-V34-NLRC5-SARCOMA-GAP` 0.80 → 0.90.** The LINCS half is no longer a 504: it is a
  **verified absence** confirmed by a saturated positive-side census with a passing gate.
  ⚠ **And the row's wording needs narrowing, which is a correction night 14 owes night
  13.** See §7.
- **`L-V34-NLRC5-FUNC` 0.85 → 0.88.** A small raise for a large-looking result, because
  the sufficiency half is **post-hoc**, in **mouse melanoma (P4)**, with its **in-vivo arm
  excluded by its own guard**, and because the **second *human* context failed its gate**.
  What genuinely strengthens the row is the **TDMa specificity leg**: a class-I module
  rising **+2.086** while the interferon programme falls **−1.718** at 6/6 sign agreement
  is the hardest evidence this lane has that the coupling is not an interferon artefact —
  and that leg was **not pre-registered**.
- **`L-V34-NLRC5` (the sarcoma-level parent) UNCHANGED at 0.65.** Nothing tonight is on
  lineage, and the cheapest remaining route to lineage **closed**.

---

## 7. ⚠ A correction night 14 owes night 13, from the literature rather than the data

Night 13's `L-V34-NLRC5-SARCOMA-GAP` reads *"there is no *NLRC5* perturbation with a
transcriptional readout in any sarcoma model in the registries searched."* That is a claim
about **repositories**, and it is correct and now stronger.

**But read against live sources tonight, the LITERATURE has one.** **PMID 40820374**
(*Scand J Immunol* 2025, DOI `10.1111/sji.70047`) is *"Essential Role of NLRC5 in Cancer
Immune Surveillance and Cancer Immunoediting"*: ***Nlrc5*^−/− mice develop
3-methylcholanthrene-induced endogenous FIBROSARCOMA at higher incidence and growth rate
with significantly reduced survival**, and tumour lines from *Nlrc5*^−/− hosts are
efficiently controlled on transfer into immunocompetent recipients (non-immunoedited)
where *Nlrc5*^+/+ lines progress unhindered.

**That is a sarcoma, with a functional *NLRC5* perturbation, and an in-vivo immune
phenotype.** Mouse, chemically induced, fibrosarcoma not round-cell: **P2/P3**, and
`Preclinical-Animal`.

**So the gap must be written more narrowly:** what does not exist is a ***NLRC5*
perturbation with a transcriptional readout in a sarcoma model in a public repository**.
It is **not** true that no sarcoma-lineage functional *NLRC5* evidence exists.
**Night 13's bound was right about the registries and overstated about the field.**

⚠ `[VERIFY]` status, precisely: **PMID 40820374's abstract was read live from PubMed
tonight; its full text is paywalled (DOI and publisher page both HTTP 403, Europe PMC
confirms the record with no open full text).** Claims at abstract level are verified;
**anything beyond the abstract remains `[VERIFY]`.** It may not enter a protocol version
on the strength of its abstract (ADR-0020).

---

## 8. What I could not establish

- **Anything about *NLRC5* in a sarcoma cell with a transcriptional readout.** LINCS is
  now closed, ENCODE was closed by night 13, GEO has none. The route left is **published
  in-vivo pharmacology** or data that must be generated.
- **The IFN-low question, in either direction.** Part B's gate failed. The question is now
  known to be *answerable* in endothelium; it was not answered.
- **Whether the sufficiency result transfers off mouse melanoma.** It is post-hoc and P4.
- **Anything in vivo.** The one in-vivo arm is composition-confounded by its own guard.
- **Protein, or surface peptide–MHC.** Transcript only, as on every night of this axis.
- **Why the SigCom endpoint returns two different outcomes to one request.** Observed,
  not explained.
- **Whether a non-GEO repository holds an *NLRC5* perturbation in a sarcoma model.**
  ArrayExpress/BioStudies and SRA were **not searched** (ADR-0026).
- **PMID 40820374 beyond its abstract.** Paywalled; HTTP 403 at DOI and publisher.

## 9. Grounding

**Ran live, exit 0 on all three teams.** `scripts/openmed_ner.py --check` → exit 0 (nine
model weights cached, Hub HTTP 200). Teams `v4-lead`, `v3-synthetic-lethality` and
`v1-lead` over `entities.txt` (59 entities) → **58 spans, 58 / 59 entities recognised**,
written to `grounding.tsv` (columns `team|model|label|text|confidence|start|end`; the
audit assigns a span to an entity by character offset, because entity strings recur).
The one unrecognised entity is **"targeted demethylation"** — a technique phrase, not a
named biomedical entity, the same class of miss as Sim 39's "small interfering RNA".
**No score was invented.** Grounding is **not** fact-checking: it cannot
tell you a series is an activation study rather than a knockout — reading its title does
(`docs/09`).

## 10. Reproduce

```bash
.venv/bin/python sims/38-nlrc5-context-breadth/fetch_sim38.py
.venv/bin/python sims/38-nlrc5-context-breadth/run_sim38.py
.venv/bin/python sims/38-nlrc5-context-breadth/addendum_sim38_direction.py
```

⚠ **The LINCS census is not byte-reproducible**: the endpoint's latency and availability
vary within a single session (§1.1), and run 1 ended unsaturated where run 2 saturated.
**What reproduces is the cell-line SET**, which is a property of the LINCS XPR panel, not
of the request.

⚠ **Estimators and pseudocounts, for any later night re-deriving these numbers.** Per-gene
contrast = **difference of group medians** on each provider's own log2 scale; per-panel
aggregation = **median**; floor **1.0** on that scale applied to the **control** group,
with at-or-below-floor genes reported **NOT EVALUABLE** and never scored as zero;
empirical null 10,000 draws, seed **20261226**. **Arm B carries no pseudocount applied by
this script; arm C carries the provider's +1 on normalised counts. NEITHER is Sim 36's
`log2((kd + 0.5)/(ct + 0.5))`, so no number here may be compared numerically to Sim 36's
−0.8307 — only the sign and the module-versus-housekeeping contrast transfer**
(ADR-0030 §1, night-11 clarification).
