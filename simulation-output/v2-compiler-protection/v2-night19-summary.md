# Vector 2 — Compiler Protection — Night 19 Summary (2026-12-30)

Summary: V2's second Era-B pass — a provenance test of the branch-level *POLE* elevation night 18 handed
this lane (Sim 49), a blunt/protect reading of the HSP90 / ACSL4 / Nrf2–HO-1 chemosensitisation axis, and
a delta reconciliation of the antioxidant, DNA-repair and anti-inflammatory specialists under the
phenotype lens. It deliberately excludes any person-directed statement, any dose, and any timing advice.

Confidence: medium for Sim 49's provenance findings (real data, estimators declared before the run, one
criterion fired on a second provider), low for the transfer of every blunt/protect call to a round-cell
tumour on an oxazaphosphorine — no resource reached holds that readout (§11, written after the run).

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation.** `SCOPE.md` is normative and overrides everything below. **The unit of
> analysis is a disease phenotype, not a person.** Nothing here assesses anyone's regimen, gives a dose,
> or says when anyone should start, stop, delay, substitute or sequence anything. Where a published trial
> dose appears it is in prose, as what that trial administered. **Ifosfamide is not "imminent" in the
> index phenotype — it was administered and produced a complete radiographic response of relapsed lung
> nodules** (`CASE-BASELINE.md` §2); every timing statement below is a claim about when a window opens
> or closes *mechanistically in this disease*.

---

## 0. The honest ceiling — first, not as a closing caveat

**V2 is the most generic vector, and its expected effect on an EXISTING tumour is small.** Its
mechanistic home is the rate at which *new* rearrangements arise in mesenchymal progenitors. That is a
prevention-shaped argument. The index lesion already carries its driver, whatever that driver is. Nothing
in this document is a route to tumour control, and a reader who comes away with "take antioxidant
supplements" has been failed by it — the strongest evidence this vector holds about anything is
**evidence of harm** (§8).

**What V2 can legitimately contribute under Era B is mostly negative and mostly about hazard:** the
phenotype under study responded deeply, twice, to DNA-damaging chemotherapy (>95% necrosis to first-line
VDC/IE; complete radiographic response of relapsed lung nodules to four cycles of ifosfamide). **That
response is the thing being studied, so it is the thing not to break.** V2's natural interventions —
quench ROS, raise thiol pools, improve repair fidelity — are, in the tumour compartment, exactly the
mechanisms by which an alkylator response is lost. **So every lead below carries one of four calls on the
alkylator response: `BLUNT`, `PROTECT`, `UNTOUCHED`, or `UNEXAMINED`. `UNTOUCHED` is never a default**, and
`UNEXAMINED` (nobody looked) is kept distinct from `UNSUPPORTED` (looked; not supported).

**Driver framing (golden rule 9).** The driver is unresolved: **D1 cryptic CIC-DUX4 0.311 ≈ D4
phenocopy 0.306, overlapping 90% CIs** (Sim 13). Neither is leading. "Not CIC-DUX4" is not established
(~26–31% still holds). Fusion-agnosticism is checked per entry in §9, not assumed.

---

## 1. Process disclosures — recorded before any result

1. **This is a SOLO-LANE dispatch.** `dispatch.py gate` was not run; the gate is waived at orchestrator
   level. **Consequence, honoured in §7: the mRNA inflammatory-context input is `UNEXAMINED` — never "no
   relevant effect".** *(Amended later the same night, original left standing: the mRNA lane finished and
   relayed five findings after Sim 49 had closed. §7 now records the axis as narrowed, not closed.)*
2. **⚠ A deviation from my brief, recorded and not smoothed (ADR-0025 §1).** I was instructed to put this
   header, the scope banner, the ceiling statement and the kill criteria into this file **before** the
   specialists returned. **That did not happen:** the three specialist dispatches ran in the foreground
   and had returned before this file was created. **No computation of any kind had been run when the
   criteria in §2 were written**, so the pre-registration is intact with respect to *data*. It is **not**
   intact with respect to *literature*: by the time §2 was written I had read the DNA-repair specialist's
   report of Kosibaty 2025 (PMID 40760094 — the fusion binds *POLE* intron 1 and fusion knockdown lowers
   *POLE*), the orchestrator's relay of GSE279467, and Sim 47's own `IB120` figure (*POLE* −4.9904 on
   knockdown). **So criterion `K-49-C1` is a REPLICATION test on an independent provider with a strongly
   anticipated outcome, not a blind test, and its prior is stated beside it.**
3. **Specialist outputs live under `n19/`, not `v6/`.** The run number is still `v6` (no full cycle has
   consumed it) and night 16's `v6/` files exist; writing there would have clobbered them.
4. **Orchestrator relay received mid-flight and folded in** (GSE279467 and three sibling accessions) — see
   §3.0. It arrived **before** any computation and **after** I had already planned a GSE248116
   knockdown arm; it changed no criterion and added one optional arm (C2).

---

## 2. Pre-registered kill criteria — STATED BEFORE THE RUN (Sim 49, `sims/49-pole-branch-provenance/`)

Written 2026-12-30 before any value was read. Every free choice (estimator, thresholds with anchors,
detection floors, pseudocounts) is declared in the docstring of `run_sim49.py` and mirrored here. **Each
row names the result that ends the lead.** Bars are not moved after the run; a criterion found
mis-specified under ADR-0034 is reported as fired-or-not on its letter *and* flagged.

**Declared estimators.** Array (GSE60740 / GPL17811): `median` over group, **arithmetic difference of
medians on the matrix's native log2 scale, no pseudocount** (Sim 47's estimator). DepMap 24Q4 expression:
difference of medians of `log2(TPM+1)`; **and** `log2((med_A + 0.5)/(med_B + 0.5))` on back-transformed
TPM. RNA-seq counts (GSE248116, GSE165032): counts → CPM → `log2((CPM_a + 1)/(CPM_b + 1))` per contrast
(Sim 47's estimator; **+1 on the CPM scale is part of the statistic**). Drug association: Spearman ρ and
partial Spearman ρ on ranks. **Thresholds:** "moves" = |Δ| > **1.0** log2 (Sim 34/44/47's bar); "falls" =
Δ < **−0.5** (Sim 34/44/47's action-gate bar); expressed = `log2(TPM+1)` ≥ **1.0**, floor ≤ **0.1** (Sims
40/41/43); array floor = 10th percentile of all probeset × sample values in the analysed cohort (Sim
44's free choice 4).

| ID | Question | Evaluated | **The result that ends the lead** |
|---|---|---|---|
| **`K-49-G0`** | Adequacy gate — is the number I was handed the gene I think it is, and can I reproduce it? | **FIRST** | (i) the *POLE* probeset must be Entrez **5426** and the GPL17811 table's own description string must name DNA polymerase epsilon's catalytic subunit (the D-47-1 class of defect — a wrong Entrez ID — is the defect this leg is written for); (ii) Sim 47's +5.4183 (tissue) and −4.9904 (`IB120`) must reproduce to 0.001; (iii) ≤ 1 of 5 housekeeping genes moves by > 1.0. **If (i) fails the whole item is void and nothing downstream is reported as a POLE result.** A gate is credited **no night**. |
| **`K-49-A1`** | Is the tissue elevation **POLE-specific**, or is it the replication / S-phase programme as a whole (the comparator, EWSR1-NFATc2, is a different entity and a plausibly slower-cycling one)? | after G0 | Excess = Δ(*POLE*) − median Δ over a **20-gene replication/S-phase panel fixed in the script** (`POLE2 POLE3 POLE4 POLD1 POLA1 PRIM1 PCNA MCM2 MCM3 MCM4 MCM5 MCM6 MCM7 GINS2 CDC45 RFC4 MKI67 TOP2A RRM2 TYMS`). **If excess ≤ +1.0 log2, "POLE-specific" is DEAD** and the elevation is reported as a proliferation-programme difference. Sited on an absolute bar, not on the panel's extremum. |
| **`K-49-B1`** | Does the elevation survive a **change of comparator to EWING** (the P1 anchor), in a different assay and material? ADR-0029/0031/0032/0033 apply. | after G0 | DepMap 24Q4 expression: 3 CIC-DUX4 lines (**2 patients**; `TE441T` label contested) **listed individually** vs 24 Ewing lines (23 patients). **If Δ(median CIC − median Ewing) < +1.0 log2, the branch-vs-Ewing claim is DEAD in lines.** Arm B2 repeats it in GSE165032 (4 CIC-DUX4 models vs 4 Ewing, RNA-seq counts). **Dead in both → the elevation is a statement about the EWSR1-NFATc2 comparator only. Split → reported as split.** Robustness legs reported, not criteria: drop `TE441T`; POLE-minus-panel excess in lines. |
| **`K-49-C1`** | Is the elevation **driver-INDEPENDENT** — could a tumour without the fusion carry it? (The orchestrator's relay names the same test; I had planned it.) | action gate `K-49-C0` FIRST (≥ 3 of 4 contrasts with *ETV4* **and** *ETV5* falling < −0.5) | GSE248116, `CDS1`/`CDS2` × siRNA Q/S, four contrasts **listed individually**. **If *POLE* falls (< −0.5) in ≥ 3 of 4 contrasts, driver-independence is DEAD: the elevation is a fusion-driven READ-OUT and is driver-CONTINGENT.** ⚠ **Prior that it fires ≈ 0.90** (see §1 item 2) — this is replication on a second provider. Specificity leg, declared now: if *POLE*'s fall is not more negative than the replication panel's median fall by > 0.5 in ≥ 3 of 4, the fall is **indistinguishable from proliferation arrest** and "direct regulation" is not supported *by this dataset*. |
| **`K-49-S1`** | *SLFN11* on the CIC-DUX4 branch **in primary tissue** — never read (the three DepMap lines read 0.275 / 0.903 / 0.029 against an Ewing median of 6.512). | after G0 | **Asymmetric by declaration, because tumour tissue contains SLFN11-expressing immune and stromal cells:** an at-floor result is informative (absent even with infiltrate); an above-floor result is **ambiguous and supports no tumour-cell claim**. "Tissue confirms SLFN11-low" requires CIC median ≤ array floor + **1.0**. **If the CIC median is > floor + 1.0 the line-level "SLFN11-low on the CIC branch" reading is NOT confirmed in tissue and stays a 3-line / 2-patient observation.** |
| **`K-49-D1`** | **The bridge the whole reading rests on: does *POLE* expression predict RESISTANCE to DNA-damaging agents?** GDSC2 8.5 × DepMap 24Q4 expression, pan-cancer; agents = every GDSC2 drug whose `PATHWAY_NAME` is `DNA replication` or `Genome integrity` **plus** a named crosslinker/alkylator list fixed in the script; **cyclophosphamide excluded by declaration** (an unactivated prodrug — Sim 42). | adequacy gate `K-49-D0` FIRST (≥ 300 lines with both assays; ≥ 5 agents) | Statistic: partial Spearman ρ(*POLE*, `LN_IC50`) controlling for the replication-panel score and for per-line general drug sensitivity (median `LN_IC50` z across all drugs). **If the median partial ρ across agents is ≤ 0, "POLE-high ⇒ resistant" is UNSUPPORTED in the only readout available** (ρ > 0 = higher POLE, higher IC50 = resistance). Supported only if median ρ ≥ **+0.10** *and* ≥ 2/3 of agents are positive. In between → `INDETERMINATE`, said plainly. ⚠ The source paper's own exploratory GDSC read reports POLE-high tracking **sensitivity** (specialist's full-text read, PMID 40542203) — **so the direction is anticipated here too**; what is new is the declared estimator and the two residualisations. |
| **`K-49-E1`** | HSP90 / ACSL4 axis — **the only readout I actually have is TRANSCRIPT** (GDSC2 holds no ferroptosis agent; `L-V2-GDSC2-FERROPTOSIS-BLOCK`). Is the ferroptosis **execution** arm even present in the round-cell bulk? | after G0 | *ACSL4* in 24 Ewing lines and 3 CIC-DUX4 lines (individually), with pan-cancer percentile. **"ACSL4-competent" is DEAD on a branch if its median `log2(TPM+1)` < 1.0 OR its median sits in the bottom pan-cancer quartile** (where the ACSL4-null, ferroptosis-refractory lines sit). ⚠ **ADR-0034 self-check, made now:** *ACSL4* is broadly expressed, so the absolute leg alone is too easy to pass — hence the percentile leg. **Passing shows a transcript is present; it does NOT show ferroptosis sensitivity, and no number from this arm may be quoted as one.** |

**Forward-hypothesis falsifiers — stated here, before any computation (details in §10):**

- **`[Forward Hypothesis]` FH-N19.1 — POLE-high on the CIC branch is a fusion-driven replication-machinery
  read-out, not a repair-capacity state, so it neither predicts alkylator resistance nor contradicts the
  index response.** *Falsified if* `K-49-C1` does **not** fire (POLE holds up on fusion knockdown) **or**
  `K-49-D1` returns `SUPPORTED` (POLE-high predicts resistance).
- **`[Forward Hypothesis]` FH-N19.2 — the round-cell bulk is ACSL4-competent, so a lipophilic
  radical-trapping antioxidant has a ferroptosis-execution arm to act against (sharpening night 16's
  FH-1).** *Falsified if* `K-49-E1` fires on the Ewing branch.
- **`[Forward Hypothesis]` FH-N19.3 — the blunting agent in "fish oil" is hexadeca-4,7,10,13-tetraenoic
  acid, 16:4(n-3), not EPA or DHA; "omega-3" is therefore the wrong unit of analysis for the alkylator
  axis.** *Falsified if* purified EPA or DHA reproduces the chemoresistance phenotype in the same model at
  matched exposure, or if 16:4(n-3)-free oil does. **Not testable in silico tonight — a literature
  hypothesis with a wet-lab design.**

**The trap, named before the run so I cannot steer around it afterwards.** A *POLE* elevation that
**survives** `K-49-A1`, `K-49-B1` and is **not** a mere read-out would be evidence *for* the
repair-proficient reading of canonical CIC-DUX4 — and therefore evidence that the index phenotype's
response is **harder** to explain under D1, i.e. it would press **against** the Era-B "repair-limited"
premise *if the driver is CIC-class*. **If that is what the data say, it is reported in that direction.**

### 2a. Amendments made BEFORE the run, after reading metadata only (no expression or response value read)

These were added after §2 was first written and before `run_sim49.py` was executed. They are additions and
clarifications; **no bar in the table above was changed.**

1. **`GSE279467` verified at sample level — it is NOT a fusion-knockdown series, so it cannot serve
   `K-49-C1`.** Fetched live 2026-12-30 (`GSE279467_family.soft.gz`, 2,972 B). `!Series_pubmed_id` =
   **40760094**. Four samples, *Homo sapiens*, **one line (`NCC-CDS1-X1-C1`)**: two non-targeting-siRNA
   controls and two **POLE-targeting siRNA** replicates. The orchestrator's relay offered it as a possible
   knockdown provider and flagged its sample metadata as unread; read, it is a **POLE-perturbation**
   series. **`K-49-C1` therefore rests on GSE248116 alone** (plus Sim 47's `IB120` figure, carried, not
   re-credited). GSE279467 enters as **arm P — exploratory, under NO criterion by declaration**, with one
   positive-control gate (`POLE` itself must fall > 1.0 log2 in both replicates or the arm reports
   nothing). n = 2 vs 2, **1 line, 1 patient**, and the line is DepMap `ACH-002795`, i.e. **not a new
   patient** relative to arm B.
2. **`K-49-D0` gains the per-agent adequacy rule Sim 35 declared**, adopted unchanged: an agent is
   `ADEQUATE` only if fewer than half its screened lines have `LN_IC50` above `ln(MAX_CONC)` (i.e. the
   fitted IC50 is mostly inside the tested range). **`K-49-D1` is computed over ADEQUATE agents only**;
   inadequate agents are listed, not hidden.
3. **`K-49-D1` strata declared now, descriptive only:** crosslinkers/alkylators (`Cisplatin`,
   `Oxaliplatin`, `Mitomycin-C`, `Temozolomide`), topoisomerase poisons, antimetabolites, and
   PARP/ATR/ATM/DNA-PK inhibitors are summarised separately so a pathway-level median cannot hide a
   class-level sign. **The criterion is still the all-agent median as written.**
4. **Arm D2, secondary, NOT part of `K-49-D1`:** the cached compound list shows **`Doxorubicin` and
   `Etoposide` are screened in GDSC1** — two actual backbone agents. Sim 42 enumerated **GDSC2 only**, so
   `L-V2-BACKBONE-UNSCREENED` ("1 of 5 in GDSC2") is true as written and **too narrow as read**. Arm D2
   repeats the `K-49-D1` statistic on GDSC1's DNA-replication / genome-integrity agents and reports
   doxorubicin and etoposide by name.
5. **HSP90 arm — the readout that actually exists.** GDSC holds four HSP90 inhibitors (`Luminespib`,
   `Tanespimycin`, `SNX-2112`, `CCT-018159`) and **no ferroptosis inducer**. So what I can measure is
   **HSP90-inhibitor sensitivity by entity and its association with *ACSL4* transcript** — **not**
   ferroptosis, and **not** chemosensitisation. Descriptive, under no criterion, and labelled as such.

---

## 3. Sim 49 — what ran, and what each criterion returned

Full numbers, per-contrast tables and limitations: `sims/49-pole-branch-provenance/RESULTS.md`;
provenance, `n_both`, `n_patients` and the per-line label cross-check: `MANIFEST.md`. The script was
executed **once** (exit 0); no bar, panel or estimator was changed after output was seen.

### 3.0 Relays folded in — and said so

- **Orchestrator relay 1 (GSE279467 and three sibling accessions) — folded in before the run.** I
  verified GSE279467 at sample level myself: it is a **POLE-knockdown** series, not a fusion-knockdown
  series (§2a item 1), so it could not serve `K-49-C1` and entered as exploratory arm P. `GSE248117`,
  `GSE248040` and `GSE245914` were **logged, not opened**. `GSE291596` (CDK2 + CDK9 in CIC-rearranged
  sarcoma) is **not this vector's** — logged for V1/V3 in §13, not opened (golden rule 8).
- **Orchestrator relay 2 (five mRNA-lane findings) — arrived AFTER Sim 49 had closed and after every
  criterion had been evaluated. Folded into §7, where it replaces the blank `UNEXAMINED` line §1 item 1
  promised.** I re-fetched all four PMIDs it names from NCBI myself (2026-12-30) and read the abstracts;
  each says what the relay says it says. **It reopens no arm** (ADR-0034); §7 records what it would have
  done to each closed arm, which is: nothing.

### 3.1 Outcomes

| ID | Outcome | One line |
|---|---|---|
| `K-49-G0` | **PASS** | Probeset `5426_at` is *POLE* by the platform's own description; +5.4183 and −4.9904 reproduce to 0.0000; 1 of 5 housekeeping genes moves |
| `K-49-A1` | **SURVIVES** | Tissue Δ(*POLE*) +5.4183 vs replication-panel median +1.7385 → **excess +3.6798**; 0 of 20 panel genes reach it |
| `K-49-B1` | **SURVIVES in both resources** | DepMap lines vs Ewing **+2.6358** (`TE441T` 9.9577 / `NCCCDS1X1C1` 8.1476 / `NCCCDS1X3C1` 8.2280 vs Ewing median 5.5922; **+2.5956 without the contested `TE441T`**; 3/3 above the Ewing maximum). GSE165032 models **+5.1594** |
| `K-49-C0` | **PASS** | *ETV4* and *ETV5* fall in 4 of 4 contrasts |
| **`K-49-C1`** | **FIRED** | ***POLE* falls in 4 of 4 fusion-knockdown contrasts** (−3.7998 / −1.7783 / −1.7616 / −1.9199), beyond the replication panel in 4 of 4 → **driver-independence is dead; the elevation is a driver-CONTINGENT read-out** |
| `K-49-S1` | **NOT CONFIRMED** (ambiguous by declaration) | *SLFN11* CIC tissue median 4.1639 against a floor + 1.0 bar of 3.1546 |
| `K-49-D0` | **PASS** | `n_both` 714; 10 of 33 agents adequate |
| `K-49-D1` | **`INDETERMINATE`** | Median partial ρ(*POLE*, `LN_IC50`) **+0.0110** (GDSC2); secondary GDSC1 arm **+0.0232**. Raw ρ is negative and vanishes on residualisation |
| `K-49-E1` | **Ewing: SURVIVES, marginally. CIC-DUX4: KILLED (direction; 3 lines / 2 patients)** | *ACSL4* Ewing median at the 31.7th pan-cancer percentile; CIC median at the 11.4th |
| arm P | **VOID** | siPOLE lowered *POLE* by only −0.4486 / −0.6687 against a > 1.0 bar; the arm supports nothing and the bar was not lowered |

### 3.2 What it means, in the direction the data point

1. **The handed number holds up.** The *POLE* elevation is not an artefact of the EWSR1-NFATc2
   comparator, not a proliferation difference, and not carried by the contested line.
2. **It is a consequence of the fusion, not an independent property of the tumour.** Tier
   `Preclinical-Cell` for the read-out claim (two knockdown providers: `IB120` in GSE60740, carried from
   Sim 47, and `CDS1`/`CDS2` in GSE248116, new), consistent with Kosibaty 2025 (PMID 40760094 — fusion
   binding at *POLE* intron 1 by ChIP-seq; abstract and specialist's read). **Under an unresolved driver
   this is a statement about ~0.36 of the posterior mass (D1 + D2) and is silent about the rest.**
3. **The trap, reported as promised.** Conditional on a CIC-class driver, the tumour carries very high
   *POLE* transcript, and the one functional study reports *POLE* knockdown raising γH2AX, pCHK1 and
   comet tails in CIC-DUX4 lines — *POLE* is doing protective work there. **That is mild pressure against
   a "repair-limited" reading conditional on D1, and I am reporting it as such.** It is mild for four
   stated reasons: the drug-response bridge is ≈ 0 in the only readouts reached; the accessory subunits
   *POLE2/3/4* are **not** co-elevated in lines (−1.06 / −0.77 / −2.01), so more catalytic-subunit
   transcript is a weak argument for more holoenzyme; Pol ε is a replicative polymerase and nothing
   reached tonight ties its abundance to interstrand-crosslink repair; and the same branch reads
   *SLFN11*-low and *ALDH1A1*-low (absent in two of three lines), which pull in opposite directions on
   oxazaphosphorine response.
4. **"POLE-high = repair-proficient" is `UNSUPPORTED`; "POLE expression changes the alkylator response"
   is `UNEXAMINED`.** These are different statements. The first was looked at (the source paper's
   evidence is transcript plus pathway scores with no functional repair assay; Sim 49's bridge is ≈ 0).
   The second cannot be looked at: no resource reached holds an activated-oxazaphosphorine readout.
5. **Tissue evidence is not independent of the source paper.** PMID 40542203's expression arm uses
   GSE60740 (and GSE34620). Night 18's contrast and tonight's arm A are re-reads of the same tumours.
   Arms B, B2 and C are different material.

### 3.3 Unplanned observations — under NO criterion, hypothesis-generating only, not to be promoted

| Observation | Numbers | Why it is recorded |
|---|---|---|
| ***SLFN11* is low in CIC-DUX4 models on a second provider** | GSE165032 CPM CIC [7.9, 14.9, 19.7, 5.0] vs Ewing [227, 457, 719, 321] → **−4.9747**; DepMap lines 0.275 / 0.0286 / 0.903 vs Ewing median 6.5116; `IB120` empty vector 3.1918 (≈ floor + 1.0) and **unmoved by knockdown** (−0.0642); GSE248116 median Δ −0.0469 | Sim 13's `P(S_hi | D1) = 0.20` currently rests on PMID 40542203. This is a measurement-based input from material that paper did not use. **An input for the orchestrator — I have not re-derived any posterior and do not report either driver as leading.** Not fusion-reversible in either knockdown provider, so it reads as a lineage/state feature of the branch, not a fusion read-out |
| ***ALDH1A1* is absent in the two `NCC-CDS1` passages and low-median in tissue; *ALDH3A1* is at floor** | Lines 1.5261 / 0.0 / 0.0 vs Ewing median 3.5854; tissue median 2.6542 (floor 2.1546; Δ −2.2813; Cliff's δ −0.71) — **but the tissue range runs 2.46 to 10.47, so some CIC-DUX4 tumours read high and the branch is heterogeneous** (tissue also contains stroma); GSE279467 control CPM 0.00; *ALDH3A1* at floor in 14/14 tumours | The two aldehyde dehydrogenases that detoxify aldophosphamide/aldoifosfamide. A non-*SLFN11* route to oxazaphosphorine sensitivity under D1 — the opposite sign to the *SLFN11* row. Carried as a **post-hoc** forward hypothesis (§10, FH-N19.4) |
| ***HMOX1* rises on fusion knockdown in both providers** | `IB120` +3.1049; GSE248116 +2.1998 / +1.4875 / +1.9774 / +1.6058 (median +1.7916); tissue *NFE2L2* −1.2171 vs EWSR1-NFATc2 (Cliff's δ −0.88). **Tissue *HMOX1* does NOT separate** — median Δ −1.1558 but δ −0.16, p = 0.585, range 3.72–11.48 | *HMOX1* is **fusion-responsive in knockdown lines**; *NFE2L2* is lower in CIC tissue; **a low tissue HO-1 baseline is not shown.** Low control counts in `CDS2` (*HMOX1* CPM 3.47) make the fold fragile |
| ***CCNE1* is high and fusion-dependent** | Tissue +4.8152; lines +2.2790 (3/3 above Ewing maximum); GSE165032 +3.2425; falls 4 of 4 on knockdown (median −1.4988) | Not V2's lead — relayed to V1/V3 (§13). Consistent with PMIDs 33152268 and 38703529 |
| **Ferroptosis-defence transcripts are low in the CIC lines** | *GPX4* at the 5.6th / 9.0th percentile in the two `NCC-CDS1` passages; *SLC7A11* −1.88; *AIFM2* −1.48; *FTH1* −1.47; *ACSL3* +1.07; *GCLM* +1.95 | With *ACSL4* low, the branch reads low on **both** execution and defence — uninterpretable for sensitivity without a functional readout |

---

## 4. Ranked Candidate List

**Ranked by evidence tier (the contract's order), which is NOT a ranking of desirability.** In this
vector the best-evidenced rows are harms. "Direct?" answers *evidence in this tumour class specifically*.
The alkylator-response call is in §5 for every row.

| Rank | Compound / lead | Layer | Mechanism (molecular) | Tier | Round-cell / CIC-DUX4 direct? | Cross-vector | Source |
|---|---|---|---|---|---|---|---|
| 1 | **β-carotene, high-dose supplement — HARM** | Supplement (replete) | Not settled; proposed pro-oxidant cleavage products and altered retinoid signalling in smoke-exposed lung `[no direct citation at lead level; proposed mechanisms are in the specialist file]` | `Clinical-Trial` (two RCTs, harm) | None direct (lung-cancer incidence in smokers) | V3 (retinoid row) | PMID 8127329; PMID 8602180 |
| 2 | **Vitamin E, high-dose supplement — HARM**; **selenium supplement — NULL, harm at high baseline status** | Supplement (replete) | α-tocopherol: lipid-phase radical trapping; selenium: selenoprotein (GPX, TXNRD) saturation above requirement | `Clinical-Trial` (RCT) | None direct (prostate-cancer incidence) | V1 (selenium row) | PMID 19066370; 21990298; 24961880; 29376219 |
| 3 | **Mesna** (selective protectant) | Clinical supportive care | Thiol that conjugates acrolein in urine; circulates largely as the inactive disulfide, so little free thiol reaches tumour | `Established` for uroprotection (label; regulatory status `[VERIFY]` — not re-fetched by the lead) | Used with ifosfamide across sarcoma regimens; no tumour-compartment study in this class | — | PMID 8180015; thiol reactivity PMID 12124304 |
| 4 | **Dexrazoxane; amifostine** (selective protectants) | Clinical supportive care | Dexrazoxane: iron chelation and TOP2B catalytic inhibition in cardiomyocytes `[no direct citation; standard pharmacology, not re-read tonight]`; amifostine: phosphatase-activated thiol WR-1065 (PMID 12124304 for its reactivity) | `Established` for their labelled uses (`[VERIFY]`); tumour-protection question `Clinical-Trial`, unresolved | None direct for ifosfamide | — | PMID 17875725; 23104132; 36162822; 9099346; 17289291 |
| 5 | **Fish oil / 16:4(n-3) — chemoresistance HAZARD** | Dietary supplement / food | 16:4(n-3) → GPR120 on splenic F4/80⁺CD11b-low macrophages → lysophosphatidylcholine(24:1) → impaired DNA-damage response to cisplatin | `Preclinical-Animal` (mouse, **cisplatin**); one human PK study of 16:4(n-3) after fish oil; one null human pilot | None direct; no oxazaphosphorine tested | **V1, V4** (both list omega-3) | PMID 21907927; 26181186; 25387467; 28183801; 33183547; 15523890 |
| 6 | **NAC** | Supplement | Cysteine donor → GSH; lowers ROS and p53 activation | `Preclinical-Animal` — for harm (metastasis; progression) **and** for non-interference with ifosfamide cytotoxicity | **Yes, one lab:** EW-7 Ewing xenograft | — | PMID 26446958; 24477002; 22993321; 21609276 |
| 7 | **HSP90 inhibition × DNA crosslinkers** | Clinical / experimental | HSP90 client loss — FANCA, BRCA1, RAD51, CHK1, WEE1, DNA-PKcs — disables crosslink repair and checkpoint | `Preclinical-Animal` / `Preclinical-Cell` | Ewing preclinical HSP90-inhibitor data exist; **none with an oxazaphosphorine; none on the CIC branch** | V3 | PMID 17327415; 28300840; 18676850; 24388362 |
| 8 | **Oxazaphosphorine detoxification state (*ALDH1A1*, *ALDH3A1*, GST/GSH, NRF2)** — a tumour state, not a compound | Tumour biology | ALDH oxidises aldophosphamide/aldoifosfamide to inactive carboxy-metabolites; GST/GSH conjugate the mustards | `Preclinical-Cell` for the mechanism; **transcript only** for this tumour class (Sim 49, unplanned) | Sim 49: *ALDH1A1* present in Ewing lines, absent in CIC lines | V1 | PMID 10469894; 8562935; 8083225; 8555414; 7786310 |
| 9 | **Curcumin** | Dietary / supplement | JNK and ROS-dependent apoptosis signalling inhibited | `Preclinical-Animal` (breast models; abstract only) | None direct | **V1, V4** | PMID 12097302 |
| 10 | **HSP90 → ACSL4 → ferroptosis; Nrf2–HO-1** (handed item 2) | Experimental | HSP90 loss stabilises ACSL4 (PUFA-phospholipid synthesis) and suppresses Nrf2/HO-1 | `Preclinical-Cell` + one xenograft arm, **GIST, imatinib** | None direct; Sim 49 transcript read only | V3 | PMID 43247758 |
| 11 | **Lipophilic radical-trapping antioxidants vs a GPX4-dependent reservoir** (night-16 FH-1) | Dietary / supplement | α-tocopherol-class agents terminate phospholipid peroxyl radical chains = ferroptosis inhibition | `Theoretical` for the inversion; components `Preclinical-Cell`/`-Animal` | *GPX4* dependency 27/27 Ewing lines (**Ewing-proxy P1; CIC n = 0**) | V1 | PMID 40500442; 29290465; 31634900 |
| 12 | **NF-κB inhibition; systemic-inflammation tone (IL-6 → CYP3A4/CYP2B6)** | Host biology | IL-6 down-regulates hepatic CYPs that activate oxazaphosphorines; NF-κB drives survival signalling after alkylation | `Mechanistic` | None direct | V4, host layer | PMID 21458669; 34153143 |
| 13 | **Cofactor sufficiency** (zinc, magnesium, folate/B12/B6, selenium, NAD⁺ precursors) | Diet / deficiency correction | Enzyme cofactors for repair, nucleotide synthesis and selenoproteins | `Mechanistic`; deficiency correction clearer than repletion | None direct | V1, V4 | PMID 29376219; 14519754; 41724424; 41349909 |
| 14 | **Dietary pattern (Mediterranean-type)** | Diet | No single molecular mechanism — a pattern | `Dietary-Observational` | None direct | V1, V4, host layer | PMID 29897866 (republished; the original, 23432189, is retracted) |
| 15 | **Timosaponin A-III; ERO1A** (scan items) | Experimental / bioinformatic | See §6 | `Preclinical-Animal` (osteosarcoma) / `Theoretical` | None direct | — | PMID 43252699; PMC13904640 |

---

## 5. The central tension, resolved entry by entry

**The tension:** protect normal progenitors from damage, and do not protect the tumour from chemotherapy.
**How it resolves:** it does not resolve in general — it resolves per entry, by asking *which compartment
the agent reaches* and *which arm of the cytotoxic mechanism it touches*. Three structural findings do
most of the work:

- **Compartment-selective protectants exist and are the only clean resolution.** Mesna is selective by
  pharmacokinetics (it is the disulfide in plasma and a thiol in urine). Nothing dietary has that
  property.
- **The cytotoxic arm of an oxazaphosphorine is alkylation, not ROS.** A hydrophilic thiol that does not
  reach the mustard does not blunt it — which is why the two NAC × ifosfamide studies are null on
  cytotoxicity. But the same compound class carries harm on *other* endpoints (metastasis; progression).
  **`UNTOUCHED` on cytotoxicity is not "safe".** This is the lead-level conflict flag for NAC.
- **Detoxification is tumour-intrinsic.** Whether a tumour can dispose of the activated drug (ALDH,
  GST/GSH, NRF2 tone) is a property of the tumour, and inducers of that programme are the entries most
  plausibly able to blunt. On the CIC branch the ALDH arm reads absent in two of three lines and
  low-median but heterogeneous in tissue (unplanned).

### 5.1 The call on every lead

`real` = confidence the effect exists in the system where it was shown. `transfer` = confidence it holds
for a round-cell sarcoma on an oxazaphosphorine. **A `BLUNT` call is a HAZARD.**

| # | Lead | **Call on the alkylator response** | real / transfer | Conditioned on |
|---|---|---|---|---|
| 1 | *POLE* transcript elevation (CIC branch) | **`UNEXAMINED`** | — | No oxazaphosphorine readout exists. The inference "*POLE*-high ⇒ repair-proficient ⇒ blunt" is **`UNSUPPORTED`** (`K-49-D1` `INDETERMINATE`, ρ ≈ +0.01) |
| 2 | *SLFN11*-low state on the CIC branch | **`UNEXAMINED`** for oxazaphosphorines (0 PubMed records, specialist's search). Direction from other DNA-damaging agents: **BLUNT-predicting** | 0.75 that CIC models are *SLFN11*-low / 0.30 that it governs oxazaphosphorine response | A tumour state, not an intervention. **Contradicted by the index response if the driver is CIC-class** — which is either evidence against a CIC-like state or evidence for a non-*SLFN11* route |
| 3 | *ALDH1A1* / *ALDH3A1* low or absent on the CIC branch | **PROTECT-leaning** (cannot detoxify the activated drug); **`UNEXAMINED`** functionally | 0.80 that ALDH-high confers oxazaphosphorine resistance where shown / 0.30 that the absence explains sensitivity here | **Post hoc.** Transcript only; 3 lines / 2 patients plus 14 tumours, **heterogeneous in tissue (range to 10.47)** |
| 4 | HSP90 inhibition × crosslinkers | **`PROTECT`** in the cited models; **`UNEXAMINED`** for round-cell + oxazaphosphorine | 0.65 / 0.20 | Platinum and mitomycin models; client-loss mechanism |
| 5 | HSP90 inhibition × cyclophosphamide in a p53-null setting | **`BLUNT`-capable** | 0.25 / — | One autochthonous mouse T-lymphoma study (PMID 28300840; abstract read by the lead): ganetespib + cyclophosphamide was synergistic in **mutant**-p53 tumours, while in **p53-null** mice overall survival was 0.85-fold that of cyclophosphamide alone even though progression-free survival still improved. **A mixed result in one model; the sign of the HSP90 call is TP53-contingent, and TP53 status in this tumour class is not established here** |
| 6 | Nrf2–HO-1 inducers (sulforaphane-class) | **`BLUNT`-leaning — CONFLICTED** | 0.45 / 0.10 | **Lead-level conflict flag:** NRF2 drives GSH/GST detoxification (blunt), but PMID 35264971 reports cyclophosphamide killing *via* NRF2/HMOX1-dependent ferroptosis with hemin enhancing it (protect). **The sign is not settled and I am not settling it** |
| 7 | Lipophilic radical-trapping antioxidants (vitamin E class) | **`UNEXAMINED`**; hint `BLUNT` | — / 0.20 | Only if a ferroptotic arm contributes to the kill; that arm is unmeasured here |
| 8 | NAC — cytotoxic arm of ifosfamide | **`UNTOUCHED`** | 0.55 / (already Ewing) | Two studies, **one laboratory, abstracts only** (PMID 22993321 xenograft; 21609276 cells). **Carries separate harm flags on metastasis and progression** |
| 9 | Mesna | **`UNTOUCHED`** | 0.70 | Compartment selectivity; decades of concurrent use |
| 10 | Amifostine; dexrazoxane | **`UNEXAMINED`** for ifosfamide | — | Their tumour-protection literature concerns other agents |
| 11 | Curcumin | **`BLUNT`** | 0.35 / 0.10–0.15 | Breast models, cyclophosphamide; abstract only; exposure mismatch at dietary intake |
| 12 | Oral glutathione / GSH-raising supplements | **`BLUNT`** (untested) | 0.40 mechanistic | GSH is the conjugating substrate for the mustards |
| 13 | Vitamin C | **`UNEXAMINED`** for alkylators | — (doxorubicin arm: `BLUNT` 0.40, specialist) | — |
| 14 | β-carotene, vitamin E, selenium supplements | **`UNEXAMINED`** for alkylator response | — | Their documented harm is on **incidence** endpoints (§8), not chemo response |
| 15 | Fish oil / 16:4(n-3) | **`BLUNT`** | **0.85 / 0.20** | **Cisplatin mouse models only.** No oxazaphosphorine confirmed tested (the full drug panel of PMID 21907927 was not readable). Purified EPA did not blunt, and enhanced cyclophosphamide, in a different mouse model (PMID 15523890) |
| 16 | Dietary polyphenols — drug-exposure lowering | **`BLUNT` for ORAL agents** | **0.90 real, with ≤ ~0.10 that it transfers to the intravenous backbone** | Intestinal uptake mechanism; the IV backbone bypasses it |
| 17 | Systemic inflammation → hepatic CYP3A4/CYP2B6 → prodrug activation | **`UNEXAMINED`**; mechanistic lean: lower inflammation is PROTECT-ward | — / 0.25 | CYP3A4 makes both the active and the chloroacetaldehyde branches, so the net is not predictable from mechanism |
| 18 | NF-κB inhibition | PROTECT-ward, **`UNEXAMINED`** in this class | 0.35 mechanistic | PMID 21458669; no Ewing data |
| 19 | Cofactors in the replete (zinc, Mg, folate/B12/B6, selenium, NAD⁺ precursors) | **`UNEXAMINED`**; theoretical `BLUNT` hazard | — / 0.10–0.25 | Night-16's brake-vs-substrate hypothesis is untested |
| 20 | Dietary pattern | **`UNEXAMINED`** | — | No study of dietary pattern against alkylator response in any sarcoma was found |
| 21 | Timosaponin A-III | **`UNEXAMINED`**; lean PROTECT | — / 0.15 | Osteosarcoma lines and one xenograft; no ROS measured; no human PK |
| 22 | ERO1A | **`UNEXAMINED`** | — | Bioinformatic only; no round-cell cohort |
| 23 | mRNA-LNP platform ROS (§7) | **`UNEXAMINED`** | — | No oncology endpoint anywhere |
| 24 | *CCNE1*-high / CDK2-class (not V2's) | **`UNEXAMINED`** | — | Relayed to V1/V3 |

### 5.2 Antioxidant Protocol — reconciled (specialist file: `n19/antioxidant-protocol.md`)

**There is no antioxidant protocol to give, and that is the finding.** Three evidence classes, kept
apart:

1. **Dietary pattern — `Dietary-Observational`.** Whole-food patterns rich in polyphenols and carotenoids
   associate with lower cancer incidence in populations. No effect on an existing sarcoma is shown, and
   effect sizes on existing-tumour outcomes in any cancer are small.
2. **Cofactor sufficiency in the deficient — `Mechanistic`, clearer.** Correcting a documented deficiency
   restores an enzyme system to normal function. That is a statement about deficiency, not about benefit
   from more.
3. **High-dose supplementation in the replete — `Clinical-Trial`, unsupported or harmful** (§8).

Molecular content the specialist added this pass: oxazaphosphorine detoxification runs through ALDH1A1 /
ALDH3A1 (PMID 10469894, 8562935, 8083225, 16614850, 11914911) and GST/GSH (PMID 8555414, 7786310,
9815953), under NRF2 control (PMID 34321315, 42704985); thiol reactivity toward the reactive
intermediates differs by two orders of magnitude between protectants (PMID 12124304), which is part of
why "a thiol" is not one thing. **Two content corrections to this lane's own night-16 output:** it said no
antioxidant × ifosfamide study and no Ewing NAC study exists — **both exist and both are null on
cytotoxicity** (PMID 22993321, 21609276); and it gave a US selenium upper level where the current EFSA
value is lower (PMID 36698500).

**`DO NOT RECOMMEND` (carried from the specialist, as literature):** high-dose β-carotene; high-dose
vitamin E; selenium supplementation in the replete; NAC as an "antioxidant support" agent; oral
glutathione; any "antioxidant stack" framed as chemoprotection. None of this is a statement about any
individual's intake.

### 5.3 DNA Repair Support — reconciled (specialist file: `n19/dna-repair-support.md`)

- **Seligson 2025 (PMID 40542203), read in full by the specialist.** Its *POLE* evidence is **mRNA
  only**, on Affymetrix arrays GSE60740 + GSE34620, with *POLE* chosen from a 4,347-gene list. Its
  "proficient repair" is pathway-score enrichment plus a quiet DNA landscape; **no HRD score, no
  functional repair assay, no chemotherapy-response data.** *POLE* tracks *MKI67* across its 14,221
  samples (r² 0.83) and less so within CIC::DUX4 (0.54) — consistent with Sim 49's finding that the
  excess over proliferation is real. **Its n = 39 is the DNA-sequencing cohort, not the expression
  cohort** (§14 — a defect in how `CASE-BASELINE.md` §1 words it).
- **Kosibaty 2025 (PMID 40760094)** is the functional paper and is missing from the baseline: fusion
  binding at *POLE*, fusion knockdown lowering *POLE*, *POLE* knockdown producing replication stress and
  p21-associated senescence without apoptosis. **No chemotherapy data.**
- **No study of *POLE* expression as a predictor of alkylator response was found.** *POLE2* knockdown
  lowering a cisplatin IC50 (PMID 38370377) and the *POLE*-mutation literature (PMID 27894751, 42386138)
  are different questions and are kept apart.
- **Cofactors, three classes each:** deficiency correction is the only clearly supported class; repletion
  in the replete is thin; high-dose is null or harmful (selenium: PMID 29376219, pooled RCT risk ratio
  1.01; NAD⁺ precursors: conflicting preclinical direction, PMID 41724424 vs 41349909).

### 5.4 Anti-Inflammatory Protocol — reconciled (specialist file: `n19/anti-inflammatory-protocol.md`)

- **The omega-3 entry is where V2's intended benefit and a documented chemoresistance mechanism
  collide, and the collision is real but narrower than "omega-3".** The blunting species in the mouse
  work is 16:4(n-3), acting through host splenic macrophages, against **cisplatin**. Purified EPA did not
  reproduce it. **So the unit of analysis is the oil's 16:4(n-3) content, not "omega-3"** (FH-N19.3).
  This is flagged to V1 and V4, which both list omega-3 without it. **Concentration check, in the
  opposite direction from the usual one:** the specialist's read of PMID 26181186 (abstract only) is that
  fish oils contained 16:4(n-3) in the low-micromolar range and that healthy volunteers' plasma levels
  rose up to twentyfold after the products' labelled daily amount — i.e. the active species is reached
  in humans, unlike the polyphenols. What is missing is not exposure but a test against an alkylator.
- **Inflammatory tone and prodrug activation.** IL-6 lowers the hepatic CYPs that activate
  oxazaphosphorines. This is the systemic-inflammation modifier of `host-biology-modifier-layer.md` (NLR,
  CRP, mGPS — prognostic in soft-tissue sarcoma) meeting V2 at a specific mechanism. **Whether it changes
  delivered active drug in any sarcoma is `UNEXAMINED`.** The layer's own rule holds: prognostic is not
  targetable, and nutrition means correcting deficiency, not boosting.
- **Dietary pattern vs isolated compounds.** The pattern is epidemiology. One of the trials this lane
  previously leaned on is retracted and republished (PMID 23432189 → 29897866), and a secondary
  breast-cancer analysis carries an erratum the specialist could not read (PMID 26365989; erratum
  30398520) — its headline hazard ratio is **withdrawn from this lane's output `[VERIFY]`**.

### 5.5 Handed item 2 — HSP90 / ACSL4 / Nrf2–HO-1 (PMID 43247758): the call

**What the paper is** (read in full by the specialist, PMC13912775): GIST-T1 and GIST-882 with
imatinib-resistant sublines, one xenograft arm (six per group, no imatinib and no ferroptosis inhibitor
in vivo). HSP90 silencing stabilises ACSL4 and **suppresses** Nrf2/HO-1. Ferrostatin-1 rescued the
ferroptotic phenotype; **no lipophilic dietary antioxidant was tested, and whether ferrostatin-1 reverses
the imatinib sensitisation was not tested.**

**The call.**

- **HSP90 inhibition × the alkylator response: `PROTECT` where shown (crosslinker models, by client
  loss — a different mechanism from this paper's), `UNEXAMINED` for a round-cell sarcoma on an
  oxazaphosphorine.** The GIST paper adds a ferroptotic route to the same sign; it does not add evidence
  in this class. Transfer confidence 0.20.
- **An antioxidant against that route: `UNEXAMINED`, hint `BLUNT` (0.20).** The paper shows a
  radical-trapping agent abolishing the ferroptotic phenotype. That is the mechanism night-16's FH-1
  proposed, shown in a different tumour with a different drug. **It is a HAZARD in direction, unmeasured
  in size.**
- **What readout actually exists here** (per `L-V2-GDSC2-FERROPTOSIS-BLOCK`, now extended to GDSC1 — no
  ferroptosis inducer in either): transcript, CRISPR dependency and HSP90-inhibitor sensitivity only.
  *ACSL4* is marginally competent in Ewing lines and low in the CIC lines; *GPX4* is a dependency in
  27/27 Ewing lines (Ewing-proxy P1; CIC n = 0); Ewing lines are more sensitive than average to
  luminespib and SNX-2112 and **less** sensitive to tanespimycin (the two tanespimycin reads agree; I
  have no verified explanation `[VERIFY]`). **None of these is a ferroptosis or chemosensitisation
  readout.**
- **Collision with night-16's rows.** `L-V2-GPX4-ANTIOXIDANT-INVERSION` (FH-1) gains a **precondition
  check that splits by branch** — the execution arm is present in Ewing lines and low in CIC lines — and
  an external mechanistic precedent in GIST. Its own kill criterion (lipophilic vs hydrophilic
  antioxidant shifting ferroptosis sensitivity) **was not tested and cannot be on the resources
  reached.** `L-V2-OMEGA3-RESERVOIR` (FH-2) is untouched by data and now sits beside the 16:4(n-3)
  hazard: the same supplement class carries a proposed sensitising route and a demonstrated blunting
  route, through different molecules and different compartments.

---

## 6. Scan items and feasibility annotations

| Item | What it is | Status, verified live 2026-12-30 unless marked | F-band / R-reason |
|---|---|---|---|
| **ERO1A** (PMC13904640) | Bioinformatic pan-sarcoma analysis; **no Ewing, CIC or round-cell cohort**; overall survival not associated (hazard ratio 1.14, 0.93–1.40) — specialist's read | Not a V2 candidate | F5 / R0 |
| **Timosaponin A-III** (PMID 43252699) | Osteosarcoma lines 143B and KHOS (IC50 2.556 and 2.829 µM), one xenograft. **The brief's premise that *NCF4* induction means ROS generation is NOT supported — no ROS was measured.** No human PK; rat PK only (PMID 36651556); reported P-gp substrate (PMID 36500651) — specialist's read | Preclinical only | F5 / R0 |
| **NCT05252416** (BLU-222, CDK2 inhibitor) | `overallStatus` **TERMINATED**; **the registry record carries no `whyStopped` field**; enrolment 50 actual; no sarcoma cohort among its conditions | Read from ClinicalTrials.gov API v2 by me. **The stop reason is unclassifiable from the registry, so no R-reason is assigned and the class is not cited as failed.** Not V2's — relayed (§13) | F-band not assigned by this lane |
| **HSP90-inhibitor class** | Ganetespib phase 3 **NCT01798485**: `TERMINATED`, `whyStopped` = "The study was stopped after the first Interim Analysis due to futility" (record last verified by its sponsor 2016-05) | Read by me from the registry. Lung cancer with docetaxel — **not sarcoma, not an alkylator**. Pimitespib's regulatory status `[VERIFY]` (PMID 42314908, specialist) | **F3 `[VERIFY]` / R2** for ganetespib in that population — population-dependent, not a class verdict |
| **Mesna, dexrazoxane, amifostine** | Marketed supportive-care agents | Labels read by the specialist via openFDA; **not re-fetched by the lead; EMA status not checked → `[VERIFY]`** | F1 `[VERIFY]` |
| **Ferroptosis inducers** (RSL3, ML162, ML210, erastin, FIN56) | Tool compounds | Absent from GDSC1 and GDSC2 by name | F5 / R0 |

Host-layer modifiers this vector touches (`host-biology-modifier-layer.md`): **systemic inflammation
(NLR, CRP, mGPS)** — prognostic in soft-tissue sarcoma, mapped to V2 as inflammatory DSB context and, new
this pass, to prodrug activation (§5.4); **nutritional status** — the layer's rule is "correct
deficiency, not boost", which is the same line §5.2 draws. Both are accessible (F1) as *measurements*;
neither is shown to be a lever on tumour outcome.

---

## 7. mRNA inflammatory-context input — NARROWED, NOT CLOSED

§1 item 1 said this would be recorded `UNEXAMINED` because the lane was dispatched solo. **That is now
partly wrong.** The mRNA lane finished and relayed five items; I re-fetched its four PMIDs and read the
abstracts. The honest statement:

**The mRNA inflammatory-context axis is now examined AT PLATFORM LEVEL and found NULL OR UNSUPPORTED on
every leg examined, on CAPPED searches, with NO ONCOLOGY ENDPOINT anywhere.** It is neither "no relevant
effect" nor a blank.

| Leg | Status | Evidence, and its limit |
|---|---|---|
| **Nrf2 in humans** | **Examined — `UNSUPPORTED` / null, narrow** | PMID 40733716 (*Vaccines* 2025): PBMC *NFE2L2* expression not associated with number of vaccinations (p = 0.598) in BNT162b2-vaccinated nurses. Cross-sectional; blood, not tumour; no within-person change; no oncology endpoint. **My read adds two cautions:** the vaccination-count null is a secondary statement — the abstract's headline is higher *NFE2L2* in the never-infected; and the abstract's subgroups (97 + 119 + 35 = 251) do not sum to its stated 246 |
| **ROS in vaccinated humans** | **Examined — an observation with an ENDPOINT MISMATCH for this vector** | PMID 39800264 (*J Allergy Clin Immunol* 2025, observational): monocytic ROS, DNA damage in neighbouring PBMCs and T-cell apoptosis after vaccination; the authors suggest antioxidants "might improve" **vaccine** performance. **That is a claim about the T-cell response to vaccination. It is NOT imported here as support for antioxidants in any chemotherapy context** — where antioxidant interference is a documented harm class (§8) |
| **LNP-generated ROS** | **Examined — a platform property in the tested systems** | PMID 40681859 (*Nat Biomed Eng* 2025, mouse + in vitro, abstract only). `Preclinical-Animal`; not sarcoma, not human. Which commercial lipid was the comparator is not in the abstract `[VERIFY]`. No Nrf2, HO-1 or NF-κB readout |
| **p53 / DNA-damage response** | **Examined — EXPOSURE MISMATCH; not carried as evidence** | PMID 38709242 (*Oncotarget* 2024, `Preclinical-Cell`): **plasmid-transfected** spike blunted p53 targets and raised viability after **cisplatin**. Transfection is not vaccine delivery; cisplatin is not an oxazaphosphorine. The mRNA lane's transfer confidence is 0.05 and I adopt it |
| ***POLE*, HSP90, *ACSL4* × the platform** | **`UNSUPPORTED` on a CAPPED search — a claim about the search** | The mRNA lane fetched 494 of 1,107 and 498 of 763 hits. No relevant record in the fetched set; no dataset pointer |
| **NF-κB in a tumour compartment** | **`UNEXAMINED`** | The mRNA lane found only adjuvant-design papers |
| **Tumour HO-1 / ferroptosis state after vaccination** | **`UNEXAMINED`** | No study |
| **IL-6 pulse → hepatic CYP → oxazaphosphorine activation** | **`UNEXAMINED`** | The cytokine pulse is documented as transient (mRNA lane, carried); nobody has measured prodrug activation against it |
| **Any sarcoma; any chemotherapy-response endpoint** | **`UNEXAMINED`** | — |

**What this input would have done to tonight's closed arms (ADR-0034 — recorded, not reopened):**
nothing. No Sim 49 criterion concerns the vaccine platform. For §5.5, the human *NFE2L2* null is in blood
and cannot speak to the tumour-intrinsic, fusion-responsive *HMOX1* signal Sim 49 saw in knockdown lines (§3.3); the two
observations are about different compartments and do not corroborate or contradict each other.

---

## 8. Harms / Null Trials — addressed head-on

Doses below are stated as **what each trial administered**, with its citation. None is a recommendation.

- **ATBC (PMID 8127329; `Clinical-Trial`).** 29,133 male smokers in Finland were randomised to
  α-tocopherol (the trial gave 50 mg daily), β-carotene (the trial gave 20 mg daily), both, or placebo.
  Lung-cancer incidence was **18% higher** in the β-carotene arms and total mortality 8% higher.
- **CARET (PMID 8602180; `Clinical-Trial`).** 18,314 smokers, former smokers and asbestos-exposed workers
  received β-carotene with retinyl palmitate (the trial gave 30 mg and 25,000 IU daily) or placebo.
  Relative risk of lung cancer **1.28**, of death from any cause **1.17**; stopped early.
- **SELECT (PMID 19066370, 2009; PMID 21990298, 2011; `Clinical-Trial`).** 35,533 men received selenium
  (the trial gave 200 µg daily as L-selenomethionine), vitamin E (400 IU daily), both, or placebo. **Null
  for prevention in 2009; with longer follow-up, vitamin E alone raised prostate-cancer incidence
  (hazard ratio 1.17).** A later analysis by baseline selenium status found supplementation raised
  high-grade disease in men who started replete (PMID 24961880; specialist's read).
- **Selenium's narrow window.** Pooled randomised evidence shows no reduction in cancer incidence (PMID
  29376219, risk ratio 1.01). Benefit signals come from low-baseline populations (PMID 14519754); the
  current EFSA tolerable upper level is 255 µg per day (PMID 36698500) — lower than the US figure this
  lane previously carried. Deficiency, sufficiency and excess are three different states.
- **NAC — two papers, two endpoints, cited separately.** **Le Gal 2015 (PMID 26446958): melanoma
  METASTASIS** — NAC and a vitamin E analogue increased lymph-node metastases in a mouse melanoma model
  without changing primary tumours. **Sayin 2014 (PMID 24477002): LUNG-CANCER PROGRESSION** — NAC and
  vitamin E accelerated tumour progression in B-RAF- and K-RAS-driven mouse lung cancer by lowering ROS,
  DNA damage and p53. Both `Preclinical-Animal`; neither is a sarcoma model.
- **NAC × ifosfamide — a null on a different endpoint.** NAC did not reduce ifosfamide's antitumour
  effect in an EW-7 Ewing xenograft or in cells (PMID 22993321, 21609276; one laboratory; abstracts
  only). **This does not offset the two papers above: they measure metastasis and progression, this
  measures cytotoxicity.**
- **Chemotherapy interference, by agent.** Doxorubicin and etoposide have ROS-dependent components;
  the oxazaphosphorines act by alkylation and are disposed of by thiol conjugation and ALDH oxidation.
  So the interference class differs by agent: radical scavengers for the first two, **thiol donors and
  detoxification inducers for the alkylators**. Curcumin inhibited cyclophosphamide-induced apoptosis in
  breast models (PMID 12097302; abstract only). Fish-oil-derived 16:4(n-3) induced cisplatin resistance
  in mice (PMID 21907927, 26181186). **Metabolic axis:** vincristine, doxorubicin and etoposide are
  CYP3A4 and/or P-gp substrates, and ifosfamide and cyclophosphamide are prodrugs activated by CYP3A4 and
  CYP2B6 — so an inducer or inhibitor changes *activation* of the alkylators, not only clearance
  `[no direct citation at lead level; standard pharmacology per the sarcoma-chemo-interactions checklist;
  compound-by-compound screening is in the specialist files]`.
- **Dexrazoxane — a protectant with its own harm signals.** A lower tumour response rate in one breast
  trial and a secondary-malignancy signal in one paediatric analysis are on record (PMID 17875725,
  23104132, 36162822; specialist's read of the label and papers). Selective protection is not free.
- **Null human data.** A fish-oil pilot in lung cancer was null (PMID 33183547). The Mediterranean-diet
  trial this lane once cited is retracted and republished (PMID 23432189 → 29897866).
- **⚠ An endpoint-mismatch guard, new tonight.** PMID 39800264's suggestion that antioxidants might
  improve vaccine performance is about T-cell responses to vaccination and is **not** evidence for
  antioxidants in an oncology setting (§7).

---

## 9. Driver applicability and atypical-case notes — CHECKED, not assumed

**Under Era B the index phenotype IS the atypical case** — no confirmed fusion. The driver posterior is
**D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping intervals; neither is leading, and "not
CIC-DUX4" is not established.** Nothing below re-derives that posterior.

| Lead | Fusion-agnostic? | How it was checked | Consequence |
|---|---|---|---|
| *POLE* elevation | **NO — driver-contingent** | `K-49-C1` fired on a second knockdown provider | Applies with the D1 + D2 weight (~0.36); silent on D4/D5. **Do not use *POLE* as a fusion-agnostic feature of this phenotype** |
| *CCNE1* elevation | **NO — contingent** (unplanned read) | Falls 4 of 4 on knockdown | Relayed to V1/V3 |
| *HMOX1* / Nrf2–HO-1 tone | **NO — contingent** (unplanned read) | Rises on knockdown in two providers | The Nrf2–HO-1 arm of §5.5 has a branch-specific baseline |
| *SLFN11*-low | **Branch-specific, NOT shown fusion-reversible** | Low in CIC models on three materials; unmoved by knockdown in two providers | A lineage/state feature of the CIC branch. **Ewing lines read high (median 6.51).** If a phenocopy tumour resembles Ewing in this respect — **not established** — the two top driver hypotheses would predict opposite *SLFN11* states |
| *ALDH1A1* low/absent | **Branch-specific** (unplanned) | Present in Ewing lines; absent in two of three CIC lines; low-median but heterogeneous in CIC tissue | The detoxification determinant differs by branch |
| *ACSL4* competence | **Branch-split** | `K-49-E1` — passes on Ewing, fails on CIC; unmoved by knockdown (median +0.0597) | FH-1's execution arm is not driver-robust |
| *GPX4* dependency | **UNKNOWN on the CIC branch** | CRISPR n = 0 there (ADR-0031) | An Ewing-proxy P1 claim only; unsplit pooled statements are Ewing statements (ADR-0029) |
| HSP90-inhibitor sensitivity | **Ewing: measured (n = 5–6). CIC: one line, contested label** | GDSC1/GDSC2 | Not established on the CIC branch |
| Fish-oil 16:4(n-3) hazard | **Fusion-agnostic by mechanism** — host splenic macrophages | Mechanism is host-side; **but** tested only against cisplatin, in non-sarcoma models | Driver does not gate it; drug class might |
| ATBC / CARET / SELECT / NAC harms | **Fusion-agnostic** — host and population level | Not sarcoma evidence at all | Applies as a class warning, not as tumour-specific evidence |
| Cofactor sufficiency; inflammation → CYP | **Fusion-agnostic** — host | By mechanism | Full weight on Directness; thin on effect |
| Oxazaphosphorine detoxification inducers (NRF2 class) | **Mechanism fusion-agnostic; baseline tone branch-specific** | Sim 49 unplanned reads | The same inducer meets a different starting state on each branch |

**Fusion-dependent entries in this vector:** none of the ranked candidates is a junction-directed agent.
The driver-contingent items are tumour *states* (rows 1–3, 5, 6), which matter because they change what a
fusion-agnostic compound would be acting on.

---

## 10. Forward Hypotheses

Falsifiers for FH-N19.1–3 were stated in §2 before any computation. FH-N19.4 was not, and says so.

**`[Forward Hypothesis]` FH-N19.1 — *POLE*-high on the CIC branch is a fusion-driven
replication-machinery read-out, not a repair-capacity state; it neither predicts alkylator resistance nor
contradicts the index response.** *Mechanistic basis:* fusion binding at *POLE* (PMID 40760094); *POLE*
tracks *CCNE1*-driven replication demand; accessory subunits not co-elevated. *Pre-stated falsifier:*
`K-49-C1` does not fire, **or** `K-49-D1` returns `SUPPORTED`. *Outcome:* **NOT FALSIFIED** — `K-49-C1`
fired and `K-49-D1` is `INDETERMINATE`. **Not confirmed either:** the bridge is unsupported in both
directions, and the pan-cancer variation does not span the CIC extreme. *Test that would decide it:*
isogenic *POLE* dosage titration in a CIC-DUX4 line with 4-hydroperoxy-ifosfamide (a pre-activated
analogue) and an interstrand-crosslink repair readout. Tier `Mechanistic`.

**`[Forward Hypothesis]` FH-N19.2 — the round-cell bulk is *ACSL4*-competent, so a lipophilic
radical-trapping antioxidant has a ferroptosis-execution arm to act against.** *Pre-stated falsifier:*
`K-49-E1` fires on the Ewing branch. *Outcome:* **survives on the Ewing branch, marginally (31.7th
percentile against a 25th-percentile bar); FAILS on the CIC-DUX4 branch as a direction (3 lines / 2
patients).** So the night-16 inversion hypothesis is **branch-dependent**, and under an unresolved driver
it cannot be stated for the index phenotype. *Test:* a ferroptosis-inducer dose-response with and without
α-tocopherol versus a hydrophilic antioxidant, in Ewing and CIC-DUX4 lines, with *ACSL4* knockout as the
negative control. Tier `Theoretical`.

**`[Forward Hypothesis]` FH-N19.3 — the blunting agent in fish oil is 16:4(n-3), not EPA or DHA; "omega-3"
is the wrong unit of analysis for the alkylator axis.** *Mechanistic basis:* PMID 21907927, 26181186,
25387467, 28183801; purified EPA not blunting (PMID 15523890). *Pre-stated falsifier:* purified EPA or DHA
reproduces the resistance phenotype at matched exposure, or 16:4(n-3)-free oil does. *Outcome:*
**UNTESTED — not testable in silico.** *Test:* the published mouse design repeated with an activated
oxazaphosphorine in a round-cell xenograft, three arms (16:4(n-3), purified EPA, vehicle), with splenic
macrophage depletion as the mechanistic control. Tier `Theoretical`. **A hypothesis about a molecule, not
a statement about anyone's diet.**

**`[Forward Hypothesis]` FH-N19.4 — POST HOC, generated after seeing Sim 49's data, under no
pre-registered criterion. On the CIC branch, oxazaphosphorine sensitivity is explained by absent
aldehyde-dehydrogenase detoxification (*ALDH1A1* absent in two of three lines, *ALDH3A1* at floor), not by
*SLFN11*.** ⚠ Tissue is heterogeneous — some CIC-DUX4 tumours read *ALDH1A1*-high — which already limits it.
*Mechanistic basis:* ALDH1A1/3A1 oxidise the aldo-intermediate to inactive carboxy-metabolites (PMID
10469894, 8562935, 8083225). *Why it matters:* it would let a CIC-class tumour be *SLFN11*-off **and**
oxazaphosphorine-sensitive, removing the tension the index response creates for D1 — **which is exactly
why it must be treated with suspicion: it is a hypothesis that rescues a premise.** *Falsifier, stated now
for a future run:* if *ALDH1A1* re-expression in a CIC-DUX4 line does not shift the IC50 of an activated
oxazaphosphorine by more than twofold, or if CIC-DUX4 lines are not more sensitive than Ewing lines to it
at baseline, FH-N19.4 is dead. Tier `Theoretical`. **It changes no posterior and I have not used it to
rank anything.**

**Specialists' forward hypotheses, carried by reference** (renumbered to avoid a collision with the
above): DR-FH-1 *POLE* as a *CCNE1*–CDK2 read-out (now partly tested — consistent); DR-FH-2 an
HSP90–FANCA persister arm; DR-FH-3 brake-vs-substrate by lesion type; DR-FH-4 *CCNE1* orthogonal to
alkylator sensitivity; AI-FH-5 16:4(n-3) content as the variable; AI-FH-7 IL-6 × CYP metabolite ratios;
AI-FH-8 NF-κB × EWS-FLI1. Each has its falsifier in its specialist file.

---

## 11. Calibrated confidence — AFTER the run, with what each number is conditioned on

| Claim | Confidence | Conditioned on |
|---|---|---|
| *POLE* transcript is elevated in CIC-DUX4 material relative to Ewing | **0.90** | Three materials, two assays; holds without `TE441T`. Not conditioned on the label dispute |
| The elevation exceeds the proliferation programme | **0.85** | A 20-gene panel I chose before the run; opposite-signed panel differences in tissue and lines both leave *POLE* high |
| The elevation is fusion-dependent | **0.85** | Two knockdown providers plus one ChIP-seq paper; **not blind** (prior 0.90); housekeeping genes also fell in the second provider |
| It reflects **direct** regulation rather than cell-cycle exit | **0.60** | The margin over the panel is small in 3 of 4 contrasts; rests mostly on PMID 40760094 |
| *POLE* abundance has no practical association with DNA-damaging-agent IC50 across cell lines | **0.70** | Two GDSC datasets, declared residualisation; **no statement about the CIC extreme, and no oxazaphosphorine** |
| *POLE*-high blunts the alkylator response in this tumour class | **not assessable — `UNEXAMINED`** | — |
| CIC-DUX4 models are *SLFN11*-low relative to Ewing | **0.75** | Lines and models agree; tissue ambiguous; **the only pre-registered leg did not confirm** |
| *ACSL4* is lower on the CIC branch than in Ewing | **0.55** | 3 lines / 2 patients, one with a contested label, plus one model set; no tissue probe |
| *GPX4* is a dependency in Ewing lines | **0.90** | 27/27 lines; also a dependency in 70.5% of all lines, so only partly selective |
| HSP90 inhibition sensitises to crosslinkers where tested | **0.65**; transfer to round-cell + oxazaphosphorine **0.20** | Specialist's literature read; TP53-contingent sign |
| Fish-oil 16:4(n-3) blunts cisplatin in mice | **0.85**; transfer to oxazaphosphorines **0.20** | One research group's mouse series |
| NAC leaves ifosfamide cytotoxicity untouched | **0.55** | One laboratory, abstracts only |
| High-dose β-carotene and vitamin E supplementation cause harm in the populations tested | **0.95** | Large RCTs; **not sarcoma, not a chemo-response endpoint** |
| Any V2 dietary entry improves outcome of an existing round-cell sarcoma | **≤ 0.05** | No evidence found in any direction |

**Overall confidence line (also at the top): medium for Sim 49's provenance findings; low for the
transfer of every blunt/protect call to a round-cell tumour on an oxazaphosphorine.**

---

## 12. `UNEXAMINED` and `UNSUPPORTED` — two lists, kept apart

**`UNSUPPORTED` — looked at, not supported:**

- "*POLE*-high = repair-proficient" (transcript and pathway scores only; bridge ≈ 0).
- "*POLE*-high ⇒ resistant to DNA-damaging agents" (`K-49-D1` `INDETERMINATE` on its letter; numerically
  ≈ 0 in two datasets) — and equally its reverse, "*POLE*-high ⇒ sensitive", once residualised.
- "The *POLE* elevation is driver-independent" (`K-49-C1` fired).
- "*SLFN11*-low is confirmed in CIC-DUX4 tissue" (`K-49-S1` did not confirm).
- "The CIC branch is *ACSL4*-competent" (`K-49-E1`, direction).
- "*NCF4* induction by Timosaponin A-III means ROS generation" (no ROS measured).
- "ERO1A is prognostic in round-cell sarcoma" (no such cohort; overall survival not associated).
- "No antioxidant × ifosfamide study exists" (two exist) — this lane's own earlier statement.
- The mRNA platform perturbs *NFE2L2* in human blood (null, narrow); *POLE*/HSP90/*ACSL4* × the platform
  (capped search).

**`UNEXAMINED` — nobody looked, or I could not:**

- Any effect of *POLE* abundance, *SLFN11* state, *ALDH1A1* state or *ACSL4* state on **oxazaphosphorine**
  response — no activated-oxazaphosphorine readout in any resource reached.
- Ferroptosis sensitivity in any round-cell line; any antioxidant's effect on it.
- HSP90 inhibition combined with an oxazaphosphorine in any sarcoma model.
- 16:4(n-3) against any alkylator; the full drug panel of PMID 21907927.
- Vitamin C, β-carotene, vitamin E, selenium, zinc, magnesium, folate/B12/B6 and NAD⁺ precursors against
  alkylator response.
- Amifostine and dexrazoxane against ifosfamide response.
- Dietary pattern against chemotherapy response in any sarcoma.
- Inflammatory tone against oxazaphosphorine activation in patients.
- *GPX4* and every other CRISPR dependency on the CIC branch (n = 0).
- Protein-level POLE, ALDH1A1, SLFN11, ACSL4 in this tumour class — everything here is transcript.
- NF-κB, tumour HO-1 and any chemo-response endpoint after mRNA vaccination.
- `GSE248117`, `GSE248040`, `GSE245914`, `GSE291596` — logged, not opened. CTRP, PRISM, PharmacoDB — not
  re-attempted tonight.

---

## 13. Cross-vector flags and relays

- **V1 and V4 — omega-3.** Both list omega-3 EPA/DHA. The 16:4(n-3) hazard (§5.4) is attached to fish oil
  as a product, in cisplatin mouse models. Neither vector's entry should cite omega-3 against an
  alkylator backbone without it.
- **V1 and V4 — curcumin.** Dietary curcumin inhibited cyclophosphamide-induced apoptosis in breast
  models (PMID 12097302). `BLUNT`, 0.35 real, 0.10–0.15 transfer.
- **V1 — polyphenol exposure lowering.** The 0.90 for the effect on oral agents is never quoted without
  its ≤ ~0.10 transfer to the intravenous backbone.
- **V1 / V3 — *CCNE1* and CDK2.** *CCNE1* is high and fusion-dependent on the CIC branch in Sim 49
  (unplanned). `GSE291596` (CDK2 + CDK9) and PMID 42972022 are theirs. **NCT05252416 is TERMINATED with no
  stated reason in the registry — do not cite the class as failed on it, and do not read its enrolment
  count as a reason.**
- **V3 — HSP90.** Client-loss sensitisation to crosslinkers is `Preclinical`; the phase 3 futility stop
  was in lung cancer with a taxane.
- **Orchestrator — a Sim 13 input, not a re-derivation.** `P(S_hi | D1) = 0.20` can now cite measured
  *SLFN11* in CIC-DUX4 models from material PMID 40542203 did not use (GSE165032; DepMap lines). And
  `CASE-BASELINE.md` §1 lacks PMID 40760094.
- **Orchestrator — `L-V2-BACKBONE-UNSCREENED`.** Doxorubicin and etoposide are in **GDSC1**. The row is
  true as written (GDSC2) and too narrow as read.

RELAY TO MRNA LANE: your Nrf2 null (PMID 40733716) is PBMC; Sim 49 saw, unplanned and under no criterion, that tumour *HMOX1* is fusion-suppressed in two knockdown providers (`IB120` +3.10; GSE248116 median +1.79, 4 of 4) and that *NFE2L2* reads lower in CIC-DUX4 tissue (tissue *HMOX1* does not separate). Any platform-ROS → tumour-Nrf2 hypothesis needs a tumour-compartment readout; blood cannot stand in for it.

RELAY TO MRNA LANE: PMID 40733716's abstract is internally inconsistent on n — it states 246 nurses and subgroups of 97 + 119 + 35 = 251 — and its headline is higher *NFE2L2* in the never-infected; the vaccination-count null is secondary. Read the full text (PMC12300208) before leaning on the n.

RELAY TO MRNA LANE: the endpoint-mismatch class you flagged (PMID 39800264) is acknowledged and guarded in §7 and §8 here; it is not imported. A sibling class from this lane: **identifier correct, n conflated** — `CASE-BASELINE.md` §1 attaches n = 39 to PMID 40542203's expression evidence, but 39 is its DNA-sequencing cohort.

RELAY TO MRNA LANE: Routy 2018 (PMID 29097494) now carries an erratum (PMID 42986980, dated 2026-11-05, unread by this lane) — relevant to V4 and to any microbiome-conditioned vaccine argument. `GSE279467` is a siPOLE series, not a fusion knockdown, and its knockdown was too weak to pass a 1.0-log2 positive-control gate in my hands.

---

## 14. Verification, grounding and tooling record (2026-12-30)

- **Citations.** Specialists re-fetched this lane's carried identifiers: antioxidant 55, DNA-repair 53,
  anti-inflammatory 73 — **0 identifier defects in 181.** Content-level defects found in this lane's own
  night-16 output: antioxidant 2, DNA-repair 3, anti-inflammatory 2 (listed in each specialist file).
  **I re-fetched 32 PMIDs myself** (27 before the run, the four mRNA-relay PMIDs, and 28300840) and read
  each abstract against the claim it carries here. Everything else is the specialists' read and is
  marked so where load-bearing.
- **A defect in a file I may not edit.** `CASE-BASELINE.md` §1 conflates PMID 40542203's n = 39 (DNA
  cohort) with its expression evidence. **Class: identifier correct, n conflated.**
- **A defect under `.claude/`.** The `sarcoma-pre-output-check` skill, part A item 6, still attributes
  the melanoma result to Sayin 2014. Proposed for `handoff/pending-claude-dir-*/`; **not written.**
  ✅ **Written 2027-01-01 into `skill-mandates/sarcoma-pre-output-check.md` instead (ADR-0041 moved skill
  content out of `.claude/`); the staging directories were deleted the same afternoon.**
- **Registry.** NCT05252416 and NCT01798485 read from the ClinicalTrials.gov API v2 by me today. No
  eligibility search was run; no investigator was contacted.
- **Cell-line labels.** Three RRIDs read from Cellosaurus today; `TE441T` disagrees with DepMap and is
  unresolved.
- **Grounding.** `openmed_ner.py --team v2-lead` on Sim 49's entities: **exit 0**, 57 rows
  (`sims/49-pole-branch-provenance/grounding.tsv`). Scores are recorded as returned and are not evidence.
  Specialist grounding files are under `n19/`.
- **`research_models.py`.** **NOT RUN by the lead** — neither `rank` nor `entail`. The `entail` pass on
  load-bearing claims was replaced by reading the abstracts directly. No score is reported anywhere in
  this file.
- **`K-46-B1` clause (b)** was not reused.
- **What this lane set aside in its own agent definition**, on the dispatching brief's authority and the
  baseline's: it did not run `dispatch.py gate` (solo dispatch); it did not treat ifosfamide as imminent
  (`CASE-BASELINE.md` §2 records it as administered); it wrote to `v2-night19-summary.md` and `n19/`, not
  `v2-summary-vN.md` and `vN/`.
- **Pre-output check.** Run before finalising; results in §15.1.

---

## 15. What I Could Not Establish

1. **Whether anything in this vector changes an oxazaphosphorine response in a round-cell sarcoma.** No
   resource reached holds that readout. Every blunt/protect call is transferred from another drug,
   another tumour, or mechanism.
2. **Whether *POLE* protein or Pol ε holoenzyme is elevated**, and whether it bears on crosslink repair.
3. **Whether *SLFN11* is low in CIC-DUX4 tumour cells in tissue** — infiltrate cannot be excluded.
4. **Whether `TE441T` is a CIC-DUX4 line.**
5. **How many distinct patients sit behind GSE248116 and GSE165032**, and whether `CDS1` is `NCC-CDS1`.
6. **Ferroptosis sensitivity of any line in this class**, and therefore the size of the lipophilic-
   antioxidant hazard.
7. **The full drug panel of the original fish-oil resistance paper**; the full text of PMID 12097302;
   the errata 30398520 and 42986980; the full texts behind the four mRNA-relay abstracts.
8. **Why Ewing lines are less sensitive to tanespimycin and more sensitive to two other HSP90
   inhibitors.**
9. **Current regulatory status** of mesna, amifostine, dexrazoxane and pimitespib in the EU and Japan —
   `[VERIFY]`.
10. **Why NCT05252416 stopped.**
11. **TP53 status in this tumour class**, on which the sign of the HSP90 call depends.
12. **Any human data on diet, supplements or inflammation against outcome in any round-cell sarcoma.**

### 15.1 Pre-output check and red-team pass (ADR-0017, one pass)

`sarcoma-pre-output-check` was run on this file before finalising. Fixes it produced: three mechanism
statements gained an explicit no-direct-citation tag; the 16:4(n-3) entry gained its concentration
statement; the harms section gained the CYP3A4 / CYP2B6 / P-gp axis; one driver-applicability cell that
overstated what a phenocopy tumour would look like was softened.

- **Load-bearing assumption.** That DNA-damaging agents other than oxazaphosphorines, in cell lines that
  do not span the CIC extreme, say anything about this tumour class's alkylator response. I do not
  believe they say much — which is why the *POLE* call is `UNEXAMINED` and not `UNTOUCHED`.
- **Disconfirmation.** The strongest published evidence against "*POLE* is only a read-out" is PMID
  40760094's functional work (knockdown produces replication stress) and PMID 40542203's proficient-repair
  reading; *POLE2* knockdown sensitising to cisplatin (PMID 38370377) points the same way. All three are
  reported above, and the direction they press in is stated in §3.2 item 3.
- **Alternative outside this lane.** The response is **setting, not state** — burden, lesion size and
  delivered dose-intensity — or **host activation** (hepatic CYP2B6/CYP3A4). Either would make every
  tumour-transcript item here moot. Both belong to existing layers (the cell-state layer's own confound
  note; the host-biology layer); neither needs a new team.
- **Flip test.** If the driver is not CIC-class, the *POLE*, *CCNE1*, *HMOX1*, *ALDH1A1* and *ACSL4*-low
  items do not apply at all — tagged **driver-contingent** in §9. The harm trials and the 16:4(n-3)
  hazard survive the flip. If transcript does not track protein, the *ALDH1A1* and *ACSL4* calls fall —
  tagged transcript-only throughout.
- **Steer audit.** The brief handed *POLE* with a lean toward a provenance failure, and handed the HSP90
  paper as a chemosensitisation lead. *POLE* **survived** provenance — against the lean — and then turned
  out to be a read-out; the HSP90 paper was **not** adopted as evidence in this class. The mRNA relay
  proposed specific wording for §7; I adopted it because my own read of the four abstracts supports it,
  and added two cautions the relay did not contain.

---

## 16. Proposed changes — NOT applied by this lane

- **`sims/00-INDEX.md`:** a row for `49-pole-branch-provenance/` — "Does the branch-level *POLE*
  elevation survive provenance discipline? Yes — POLE-specific, Ewing-comparator-robust, and a
  fusion-driven read-out (driver-contingent); the resistance bridge is indeterminate ≈ 0."
- **`findings-ranking.md`:** rows per the register rows below (orchestrator merges).
- **`CASE-BASELINE.md` §1:** reword the n = 39 attribution; add PMID 40760094.
- **Sim 13:** note the measurement-based input for `P(S_hi | D1)`; no re-derivation requested by me.
- **`agent-mandates/v2-lead.md`:** (a) drop "ifosfamide is imminent"; (b) add the four-way lens call as a
  required column; (c) require the 16:4(n-3) caveat on any omega-3 row; (d) require that a GDSC inventory
  names GDSC1 and GDSC2 separately.
- **`.claude/skills/sarcoma-pre-output-check`:** correct the Sayin/Le Gal attribution (via
  `handoff/pending-claude-dir-*/`). ✅ **Done 2027-01-01 in `skill-mandates/sarcoma-pre-output-check.md`;
  no staging route is involved any more (ADR-0041).**
- **`.claude/skills/sarcoma-vector-context` V2 table:** the omega-3 row ("anti-inflammatory → fewer
  aberrant proliferation signals") needs the chemoresistance caveat (via the same handoff route).
- **No new ADR is proposed.** One candidate for the orchestrator's judgement, not mine: a rule that a
  criterion's *prior* be stated beside it when the outcome is anticipated from literature (what §1 item 2
  did ad hoc).

---

## § PROPOSED REGISTER ROWS

In the register's column format. **Not written to `leads-register.md`.** "Independent of prior night?"
names the axis or says `NO — same run`.

| Lead | Claim | Night | Confidence + basis | Tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-V2-POLE-READOUT** | The branch-level *POLE* elevation night 18 handed over is real, POLE-specific and Ewing-comparator-robust — **and is a fusion-driven read-out, so it is driver-CONTINGENT** | **19** (2026-12-30) | **0.90** elevated vs Ewing (DepMap lines +2.6358, +2.5956 without `TE441T`; GSE165032 +5.1594); **0.85** fusion-dependent (GSE248116: falls 4 of 4, beyond the replication panel 4 of 4; `IB120` carried). Sim 49 | `Preclinical-Cell` | **YES — data** relative to night 18's tissue contrast (different material and assay: lines, models, a second knockdown provider). ⚠ Arm A re-reads the same tumours as night 18 **and** as PMID 40542203 — not independent on that leg. ⚠ `K-49-C1` was not blind (prior 0.90) | **Pre-stated:** excess over a 20-gene panel ≤ +1.0 kills specificity (did not fire); Δ vs Ewing < +1.0 kills the comparator claim (did not fire); falls in ≥ 3 of 4 knockdown contrasts kills driver-independence (**FIRED**) | `EXPLORING` — if a night-18 *POLE* row exists this is its second night on the data axis; **the claim it supports is the CONTINGENT one**. Not owner-ready |
| **L-V2-POLE-BRIDGE** | "*POLE*-high ⇒ resistant to DNA-damaging agents" is not supported — nor is its reverse | **19** | **0.70** that there is no practical pan-cancer association after residualising proliferation and general sensitivity (GDSC2 median partial ρ +0.0110, 10 agents; GDSC1 +0.0232, 18 agents). **0.00** in any statement about the CIC extreme or about oxazaphosphorines | `Preclinical-Cell` | `NO — same run` | **Pre-stated:** median partial ρ ≤ 0 → `UNSUPPORTED`; ≥ +0.10 and ≥ 2/3 positive → `SUPPORTED`; between → `INDETERMINATE` (**returned `INDETERMINATE`**) | `EXPLORING`, night 1. A negative-leaning null. ⚠ All GDSC2 crosslinkers inadequate; one CIC-labelled line in the join |
| **L-V2-SLFN11-CIC-MEASURED** | *SLFN11* is low in CIC-DUX4 models on material independent of PMID 40542203 — a measurement-based input for Sim 13's `P(S_hi | D1)` | **19** | **0.75** (GSE165032 −4.9747; DepMap lines 0.275 / 0.0286 / 0.903 vs Ewing 6.5116; unmoved by knockdown in two providers) | `Preclinical-Cell` | **YES — data** (GSE165032 is a provider not previously read for this gene). ⚠ **Unplanned — the only pre-registered leg (`K-49-S1`, tissue) did NOT confirm.** I recommend it is **not credited as a night** | `K-49-S1`: tissue median > floor + 1.0 → not confirmed in tissue (**that is what happened**). For next time: dies if a tumour-cell-resolved read (IHC or single-cell) shows SLFN11 in CIC-DUX4 tumour cells | `EXPLORING`. ⚠ An input, not a posterior update; neither driver is leading |
| **L-V2-ALDH-ABSENT-CIC** | FH-N19.4 — absent *ALDH1A1*/*ALDH3A1* on the CIC branch offers a non-*SLFN11* route to oxazaphosphorine sensitivity | **19** | **0.30.** Transcript only; lines 1.5261 / 0.0 / 0.0 vs Ewing 3.5854; tissue median near floor **but range to 10.47 — heterogeneous** | `Theoretical` | `NO — same run`, **and POST HOC** | **Stated after the data, for a future run:** dies if *ALDH1A1* re-expression does not shift an activated-oxazaphosphorine IC50 more than twofold, or if CIC-DUX4 lines are not more sensitive than Ewing lines at baseline | `EXPLORING`, night 0 — post hoc, not a night. ⚠ A hypothesis that rescues a premise; treat with suspicion |
| **L-V2-ACSL4-BRANCH-SPLIT** | The ferroptosis execution arm is transcript-competent in Ewing lines (marginally) and low in CIC-DUX4 lines — FH-1's precondition is branch-dependent | **19** | **0.55** for the branch difference (Ewing 31.7th percentile; CIC 11.4th; 3 lines / 2 patients) | `Preclinical-Cell` (transcript) | **YES — data, but on a PRECONDITION of `L-V2-GPX4-ANTIOXIDANT-INVERSION`, not on its kill criterion.** I recommend it is **not** counted as that row's second night | **Pre-stated (`K-49-E1`):** dead on a branch if median < 1.0 or in the bottom pan-cancer quartile (**Ewing survives; CIC killed as a direction**) | `EXPLORING`, night 1. ⚠ A transcript is not ferroptosis sensitivity |
| **L-V2-GDSC1-BACKBONE** | Doxorubicin and etoposide ARE screened in GDSC1; no ferroptosis inducer is in GDSC1 either | **19** | **1.00** — an enumeration of a checksummed file | — (provenance; no tier) | **YES — data** (GDSC1 had not been inventoried) | `L-V2-BACKBONE-UNSCREENED`'s own criterion names GDSC2 and **did not fire**; this row narrows how that row may be read | **Refines** `L-V2-BACKBONE-UNSCREENED` (true as written, too narrow as read) and **extends** `L-V2-GDSC2-FERROPTOSIS-BLOCK` to GDSC1. Ifosfamide and vincristine absent from both |
| **L-V2-FISHOIL-16-4** | FH-N19.3 — the chemoresistance-inducing species in fish oil is 16:4(n-3), not EPA/DHA; "omega-3" is the wrong unit | **19** | **0.85** real in cisplatin mouse models (PMID 21907927, 26181186, 25387467, 28183801); **0.20** transfer to oxazaphosphorines | `Preclinical-Animal` for the observation; `Theoretical` for the alkylator transfer | **YES — direction** relative to `L-V2-OMEGA3-RESERVOIR` (opposite sign, different molecule, different compartment). `NO — same run` as evidence | **Pre-stated:** dies if purified EPA or DHA reproduces the phenotype at matched exposure, or if 16:4(n-3)-free oil does. **Untested** | `EXPLORING`, night 1. **Call: `BLUNT` — a HAZARD.** ⚠ Not a statement about anyone's diet |
| **L-V2-HSP90-ALKYLATOR** | HSP90 inhibition sensitises to crosslinkers by client loss; the GIST ferroptosis paper (PMID 43247758) adds a route but no evidence in this class; the sign is TP53-contingent | **19** | **0.65** real / **0.20** transfer; `BLUNT`-capable 0.25 in a p53-null model (PMID 28300840) | `Preclinical-Animal` / `Preclinical-Cell` | `NO — same run` (literature) | Dies if an HSP90 inhibitor fails to shift an activated-oxazaphosphorine IC50 in Ewing lines, or shifts it the wrong way | `EXPLORING`, night 1. **Call: `PROTECT` where shown; `UNEXAMINED` here.** ⚠ Phase 3 futility stop (NCT01798485) was lung cancer + taxane |
| **L-V2-NAC-IFOSFAMIDE-NULL** | Two studies of NAC with ifosfamide exist — one in an Ewing xenograft — and both are null on cytotoxicity; this lane's night-16 statement that none exists was wrong | **19** | **0.55** `UNTOUCHED` on cytotoxicity (PMID 22993321, 21609276; one laboratory; abstracts only) | `Preclinical-Animal` | **YES — data** relative to night 16 (identifiers that pass missed) | Dies if the full texts show a tumour-growth difference the abstracts omit | `EXPLORING`, night 1. ⚠ **`UNTOUCHED` on cytotoxicity is not safe** — the metastasis and progression flags are separate endpoints |
| **L-V2-CITATION-DEFECT-MODE** (update) | The mode holds on a second file set: 0 identifier defects in 181 re-fetched, 7 content-level defects, and one new class — identifier correct, n conflated | **19** | **0.90** | — (no tier) | **YES — data** (the night-16 output tier, not the Era-A tier the row was built on) | Dies if a re-fetch of the same identifiers finds a wrong-paper resolution | Second night for the claim that V2's defects are claim-level. ⚠ Specialist-performed; the lead re-fetched 32 |
| **L-V2-MRNA-CONTEXT** | The mRNA inflammatory-context axis is examined at platform level and null or unsupported on every examined leg — narrowed, not closed | **19** | **0.80** that no platform effect on V2's axes is documented in the fetched set; **0.00** in any statement about a tumour compartment | `Clinical-Trial` (observational human) / `Preclinical-Animal` / `Preclinical-Cell` by leg | **YES — data** (first input from that lane on these axes). `NO — same run` within the night | Dies if a tumour-compartment or chemo-response readout after vaccination is found | `EXPLORING`, night 1. ⚠ Capped searches; no oncology endpoint; PMID 39800264 is endpoint-mismatched and PMID 38709242 exposure-mismatched |
| **L-V2-HMOX1-FUSION-SET** | *HMOX1* rises on fusion knockdown in two providers; *NFE2L2* is lower in CIC-DUX4 tissue; **tissue *HMOX1* does not separate (δ −0.16, p = 0.585)** | **19** | **0.45** — unplanned, low control counts in one line, and not corroborated by tissue | `Preclinical-Cell` | `NO — same run`, **unplanned, under no criterion** | **For next time:** dies if *HMOX1* does not rise by > 1.0 log2 in ≥ 3 of 4 contrasts of a third knockdown provider | `EXPLORING`, night 0 — not a night |

*Not medical advice. A research simulation about a disease phenotype; nothing here concerns any
individual's care.*
