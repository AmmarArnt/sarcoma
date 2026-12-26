# Sim 39 — `L-D1-LOADING-SPLIT` night 2: the falsifier, run backwards

**Night 14 · 2026-12-26 · branch `AmmarArnt/nightly-research-n14`**

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**
> `SCOPE.md` was checked against this lane before the night was planned: a gene-expression
> contrast between transfected cell lines touches no individual, no regimen, no dose and
> no timing.

---

## 0. The one-paragraph answer

Night 13's pre-registered falsifier for `L-D1-LOADING-SPLIT` — *"if a second CIC-DUX4
perturbation series with an expression readout shows the heavy chains moving with the
loading genes, the split is noise"* — **was executed in two untouched human series and
in the opposite perturbation direction, and `K-39-B1` FIRED IN BOTH.** Introducing
HA-CIC::DUX4 into 293T raises the canonical target panel by **+8.75 and +8.08 log₂ units
median** (*ETV4* **+9.162 / +8.209**, full sign agreement) and moves the class-I module by
**≤ 0.24 log₂ units in either direction**. In arm A the loading and heavy panels are
**indistinguishable** (within-decile percentile **35.34 vs 34.87, separation +0.47**
against a required ≤ −20.0); in arm B the separation is **+20.56 — large but in the WRONG
SIGN**, the heavy chains falling *further* than the loading genes. **`L-D1-LOADING-SPLIT`
goes 0.50 → 0.20.**

**But the refutation is PARTIAL and the reason must travel with it: 293T does not express
the immunoproteasome.** *PSMB8* is **absent from the table entirely** and *PSMB9* reads
**−0.121 / −0.377 logCPM, below the declared floor** — so the loading panel here is
missing exactly the two genes night 13's result was built on, ***PSMB9* being the only
gene that cleared night 13's ≥ 90 bar (94.39)**. This arm refutes the split for
*TAP1*/*TAP2*/*B2M*/*HLA-E* versus the heavy chains and is **silent on the
immunoproteasome half of it.**

---

## 1. What was run, and why it is a harder test than another suppression series

Night 13 recorded GSE165729, GSE291596 and GSE279467 as **spent**. The GEO sweep in
`searches.json` (4 live queries, 27 series enumerated, 18 previously unused) found that
the **only human CIC-DUX4-perturbation expression series left in GEO** are GSE295623,
GSE295624 and GSE248116 — all three used here. See `MANIFEST.md` §"GEO sweep".

| Arm | Series | System | Direction | n |
|---|---|---|---|---|
| **A** | GSE295623 | 293T, May-2024 batch | **CIC::DUX4 INTRODUCED** | 3 v 3 |
| **B** | GSE295624 | 293T, April-2023 batch | **CIC::DUX4 INTRODUCED** | 3 v 3 |
| **C1/C2** | GSE248116 | CDS1 / CDS2 **sarcoma** lines, shRNA | CIC-DUX4 removed | 1 v 2 each |
| **C3** | GSE248116 | CDS2, **p300 degrader** | activity removed | 2 v 2 |

Every prior night on this axis *suppressed* the fusion — siRNA on night 9, the p300/CBP
catalytic inhibitor iP300w on nights 11 and 13. **Arms A and B run it backwards.** If the
split is a property of CIC::DUX4 activity, introducing the fusion must suppress the
loading arm *preferentially*; a split that appears only under suppression is a property
of the drug, not of the driver.

---

## 2. ⚠ A criterion I wrote wrong — reported as written, then amended

`run_sim39.py` applied the single declared detection floor to the **control** group for
every panel, **including the CIC-DUX4 target panel that forms the adequacy gate**. In a
loss-of-function design that is right. In a **gain-of-function** design it is
structurally wrong: the canonical targets are *supposed* to be absent from an
empty-vector cell — *ETV4*'s empty-vector median in 293T is **−1.261 logCPM** — so the
gate could not see the thing it exists to verify.

**`K-39-A0` therefore returned `NOT EVALUABLE (no scored targets)` for arms A and B.
That verdict is a property of my criterion, not of the data.** It is kept in
`sim39_verdict.json`, not overwritten — the same discipline night 8 applied to `K-24-B1`,
which scanned three compartments when the enzyme in question lives in a fourth.

**`K-39-A0'`, declared in the addendum before it ran:** for a *gain-of-function* arm only,
the action gate applies the floor to the group where the gene is **expected** to be
expressed — the treated group — while the module panels keep the floor on the control
group, unchanged. **The bar (≥ 2.0 log₂, full sign agreement) and every downstream
threshold are UNCHANGED.** One mis-sited floor is moved to the side of the contrast where
the gate's own logic puts it; nothing is re-cut after seeing a result.

**Both evaluations are in `sim39_verdict.json` and `sim39_addendum_verdict.json`.**

**Arm C is NOT rescued by the amendment and its bar was NOT re-cut.** See §4.

---

## 3. Arms A and B — the gain-of-function result

### 3.1 `K-39-A0'` PASSES emphatically, in both batches

| Gene | Arm A: EV → CD4 | Δ | Arm B: EV → CD4 | Δ |
|---|---|---|---|---|
| *ETV4* | −1.261 → 7.901 | **+9.162** | −0.700 → 7.509 | **+8.209** |
| *ETV5* | 0.075 → 8.423 | **+8.348** | −0.093 → 7.852 | **+7.944** |
| *SPRY4* | −3.198 → 6.134 | **+9.332** | −3.494 → 5.476 | **+8.970** |
| *DUSP6* | −0.159 → 5.274 | **+5.433** | −1.211 → 4.882 | **+6.093** |
| **panel median** | | **+8.755** | | **+8.076** |

Full sign agreement (9/9 pairs) on every gene, both batches. The construct works.

### 3.2 `K-39-D1` does NOT fire — and that is itself worth the run

Housekeeping panel median **+0.083** (arm A) and **−0.088** (arm B), both far inside the
1.0 bar.

**This is the first CIC-DUX4 perturbation series in this lane where the compositional
confound that wrecked nights 11 and 13 is simply absent.** Night 11's iP300w housekeeping
median was **−1.301**; that is what forced night 13's rank-invariant re-analysis and what
made `K-37-C1` unpowered by construction. Here **the raw-difference leg is usable**, and
it agrees with the rank leg.

### 3.3 `K-39-B1` FIRES in both arms

Raw contrasts, arm A: loading median **−0.125**, heavy median **−0.036**, i.e. **nothing
moves.** Arm B: loading **−0.081**, heavy **−0.141**.

Within-expression-decile percentiles:

| Panel | Arm A | Arm B |
|---|---|---|
| **loading** | **35.34** (n=4) | **33.58** (n=4) |
| **heavy** | **34.87** (n=3) | **13.02** (n=3) |
| housekeeping | 71.31 (n=5) | 30.78 (n=5) |
| **separation (loading − heavy)** | **+0.47** | **+20.56** |
| **bar (must be ≤ −20.0)** | **FIRES** | **FIRES** |

- **Arm A: +0.47.** The two panels are *the same*. This is night 13's falsifier condition
  in its most literal form — the heavy chains move with the loading genes.
- **Arm B: +20.56 — the right magnitude, the wrong sign.** Both panels are suppressed and
  the **heavy chains are suppressed more** (13.02 vs 33.58), the opposite of what the
  split predicts under induction.

Empirical nulls (10,000 draws, seed 20261226): arm A loading at the **22.71st** percentile
and heavy at the **27.51st**; arm B loading **20.54th**, heavy **4.56th**. Arm B's heavy
panel is the only one that sits anywhere unusual, and it sits there **against** the lead.

`K-39-C1` does not fire in either arm — raw and rank agree in sign.
`K-39-E1` does not fire: the two batches agree in sign. ⚠ **A weak "does not fire":
+0.47 and +20.56 agree in sign only because +0.47 is a hair's breadth from flipping. The
criterion as written is satisfied; the agreement it certifies is nearly vacuous, and this
is recorded rather than banked.**

### 3.4 ⚠ The bound that caps how much of the lead this refutes

**293T does not express the immunoproteasome.** *PSMB8* is **absent from the GSE295623 and
GSE295624 tables entirely**; *PSMB9*'s control median is **−0.121** (arm A) and **−0.377**
(arm B) logCPM, both **below the 1.0 floor** and correctly reported NOT EVALUABLE rather
than scored as zero.

Night 13's loading panel had six genes and its per-gene table put ***PSMB9* at 94.39 — the
only gene in either panel to clear the declared ≥ 90 bar** — with *TAP1* at 89.06, *PSMB8*
third. **Tonight's loading panel contains none of the top two.** What it contains is
*TAP1* (21.66 / 10.66), *TAP2* (50.12 / 52.09), *B2M* (49.02 / 62.51) and *HLA-E*
(16.81 / 15.07).

**So the honest scope of the refutation is:** the split does not reproduce for
*TAP1*/*TAP2*/*B2M*/*HLA-E* against the heavy chains under fusion induction in 293T, and
**the immunoproteasome half of the split is untested here, not refuted.**

**⚠ DISCLOSURE — a methodological lesson, not a result.** My `MIN_PANEL_GENES = 2` gate
passed (4 scored genes) while the panel's *composition* changed out from under the
comparison. **A panel-size minimum does not protect against the specific genes that
carried the prior result dropping out.** A future cross-context panel test needs a
per-gene continuity requirement, not just a count. **No threshold was moved on account of
this; it is recorded as a defect in how the criterion was specified.**

---

## 4. Arm C — `NOT EVALUABLE`, reported as such, and NOT re-cut

The three CDS sub-arms **failed `K-39-A0` on its merits**: the target panel moves by
**−1.328** (C1), **−1.473** (C2) and **−0.641** (C3) against a declared bar of **−2.000**.
**The bar stays at 2.0.** Arm C is reported in `sim39_addendum_verdict.json` as
`"post_hoc": true, "pre_registered": false`, explicitly **not a result and not a night on
any lead.**

For the record only, and emphatically not as evidence, the three sub-arms **disagree with
each other**: separation **−31.19** (C1, heavy chains rise *more*), **+14.57** (C2),
**+44.37** (C3). Three sub-arms, three answers, each at n = 1–2 behind a failed gate.
**That is what noise looks like and it is written as noise.**

### 4.1 Two observations from arm C that are worth more than its verdict

**(a) Target engagement differs by ~5× between the two p300-axis modalities.**

| Perturbation | *ETV4* Δ log₂ | Source |
|---|---|---|
| iP300w 0.3 µM (catalytic inhibitor) | **−7.023** | GSE165729, nights 11 & 13 |
| shRNA CIC-DUX4, CDS1 | −1.962 | GSE248116, tonight |
| shRNA CIC-DUX4, CDS2 | −1.416 | GSE248116, tonight |
| **p300 DEGRADER 100 nM, CDS2** | **−1.453** | GSE248116, tonight |

⚠ **Different providers, cell lines and units — NOT a controlled comparison**, and it is
recorded as such in `sim39_addendum_verdict.json`. But the direction of the gap is
night 11's own caution 3 (*"iP300w is not a clean fusion removal"*) arriving from a new
direction and with a number on it: **removing CIC-DUX4 itself, or degrading p300, moves
the canonical target far less than the catalytic inhibitor does.** If that survives a
controlled comparison, the night-11/13 module effect is substantially *not* fusion
removal.

**(b) A night-9 anomaly reconciles.** Night 9 flagged, without smoothing it, that *ETV4*
— a canonical CIC-DUX4 target — **went UP** in both siRNA arms of GSE248040 (+0.667 /
+1.350, H3K27ac). GSE248116 is **the expression half of the same study with the same two
reagents (Q and S)**, and there *ETV4* goes **DOWN** (−1.962 / −1.416). **H3K27ac at the
locus and the transcript disagree, within one study, on the same perturbation.** This is
an observation about assay discordance, not a resolution of either reading, and arm C's
failed gate means it cannot be pushed further here.

---

## 5. Verdict against the pre-registered criteria

| Criterion | Outcome |
|---|---|
| `K-39-A0` as written | **NOT EVALUABLE BY CONSTRUCTION** in arms A/B (my error, §2); **FAILS** in C1/C2/C3 on the merits |
| `K-39-A0'` amended | **PASSES** in arms A and B (+8.755 / +8.076, full sign agreement) |
| **`K-39-B1`** | **FIRES in arm A (+0.47) and arm B (+20.56, wrong sign)** |
| `K-39-C1` | does not fire (raw and rank agree in sign) |
| `K-39-D1` | does not fire (+0.083 / −0.088) — **the compositional confound is absent here** |
| `K-39-E1` | does not fire — **weakly**; +0.47 is a hair from flipping sign |
| `K-38-*` | n/a — different sim |

---

## 6. What this does to the register

- **`L-D1-LOADING-SPLIT` 0.50 → 0.20.** Night 13's own falsifier fired, in the opposite
  perturbation direction, in two batches, with target engagement two orders of magnitude
  larger than the module response. Night 13 called it *"a DIRECTION, not a result"* and
  recorded that neither panel cleared its ≥ 90 bar; that caution was correct.
- **It is NOT taken to zero**, for one reason only: **the immunoproteasome is unmeasurable
  in 293T**, and *PSMB9* was the single gene that cleared night 13's bar.
- **`L-D1-CAUSAL` is not re-opened or re-closed by this**, and no confidence is moved on
  it tonight. Arms A/B show that *introducing* the fusion does not move the class-I module
  in 293T — which is consistent with night 13's 0.25 and with night 9's kill, and which is
  **P4 and in a non-mesenchymal cell**, so it is not independent evidence worth a step.

---

## 7. What I could not establish

- **Nothing about the immunoproteasome arm of the split.** 293T has no *PSMB8* row and
  sub-floor *PSMB9*. The half of night 13's result that carried its only above-bar gene
  is untested.
- **Nothing in a CIC-DUX4 sarcoma cell.** Arm C was the only sarcoma-cell arm and its
  adequacy gate failed. 293T is human embryonic kidney: **P4**, not even mesenchymal.
- **No protein, no surface peptide–MHC, anywhere.** Transcript only, as on every night
  this axis has been touched.
- **Whether the ~5× target-engagement gap between iP300w and the degrader/shRNA arms is
  real.** It is computed across different providers, cell lines and units and is a
  pointer, not a measurement.
- **Why H3K27ac and transcript disagree on *ETV4*** within GSE248040/GSE248116.
- **Whether a non-GEO repository holds a human CIC-DUX4 perturbation series.**
  ArrayExpress/BioStudies, SRA and ENCODE were **not searched** tonight (ADR-0026).

## 8. Grounding

**Ran live, exit 0 on all three teams.** `scripts/openmed_ner.py --check` → exit 0 (all
weights cached, Hub 200). Three teams — `v3-synthetic-lethality`, `v1-lead`, `v4-lead` —
over `entities.txt` (49 entities): **91 spans, 48 / 49 entities recognised.** The one
unrecognised is **"small interfering RNA"**, a technique phrase rather than a named
entity. **No score was invented.** Full table in `grounding.tsv`.
Grounding is **not** fact-checking: it cannot tell you a construct works or a trial
closed (`docs/09`), and it is not evidence tiering.

## 9. Reproduce

```bash
.venv/bin/python sims/39-d1-loading-split-gain-of-function/fetch_sim39.py
.venv/bin/python sims/39-d1-loading-split-gain-of-function/run_sim39.py
.venv/bin/python sims/39-d1-loading-split-gain-of-function/addendum_sim39_amended_gate.py
```

⚠ **Any later night re-deriving these numbers must use the same estimator and the same
pseudocount.** Per-gene contrast = **difference of group medians** on the provider's log2
scale; per-panel aggregation = **median**; rank statistic = **within-expression-decile
percentile** over 10 equal-count deciles assigned by control-group median; floor **1.0**
on the provider's own scale applied to the control group; seed **20261226**. **Arms A/B
carry no pseudocount applied by this script and arm C carries +1 on the CPM scale — both
are DIFFERENT QUANTITIES from Sim 32's +0.5 and Sim 36's `log2((kd+0.5)/(ct+0.5))` and
must not be compared numerically to either** (ADR-0030 §1, night-11 clarification).
