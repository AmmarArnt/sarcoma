# V3 Synthetic-Lethality Specialist — Persister-State and DDR Dependencies, Run 7 (night 17, 2026-12-28)

**Summary.** Run-7 delta on `v6/synthetic-lethality.md` for a small round-cell sarcoma, CIC-like / Ewing-like, **no confirmed fusion**
(`CASE-BASELINE.md`, Era B). It asks one question: **is there a synthetic-lethal dependency that belongs to the relapse-seeding
persister state rather than to the chemo-sensitive bulk?** Covers the GPX4/FSP1 ferroptosis-defence axis and its state-gating, the
cell-cycle-arrest × ferroptosis interaction, DDR-directed dependencies (ATR/CHK1/WEE1) and the *SLFN11*-loss state, and
sublethal-MOMP persister generation. **Deliberately excludes:** BRD4/BET, CDK2/CDK9/transcription-machinery, MCL1 detail, PRC2
(all unchanged from v6, not re-run), ASO/PROTAC and differentiation (other specialists), and anything shaped like an assessment of an
individual's regimen, a dose, or a timing (`SCOPE.md`). Research simulation / hypothesis generation only — **not medical advice, not a
testing or treatment recommendation.**

**Confidence: medium on the computed numbers (gates passed, estimators declared before the run), low on every transfer to the index phenotype.**
Every CRISPR number below is an **Ewing-proxy P1 number at n = 0 on the CIC branch**; no persister-state measurement of any kind exists
in any round-cell sarcoma resource I could reach.

---

## 0. Read first

**0.1 Scope.** Unit of analysis is a disease phenotype. Alkylator-response calls below are **mechanistic statements about the phenotype's
response mechanism**, not statements about anyone's regimen, schedule or interactions. Documented pharmacology appears as literature only.
Anyone with a question about a real regimen needs the treating oncologist and hospital pharmacist (full medication list, organ function,
cycle timing, authority to act).

**0.2 Driver state.** D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, 90% CIs overlapping (`CASE-BASELINE.md` §3). Not a CIC-DUX4 file, not an Ewing
file. CIC-class-direct evidence ~D1+D2 (~0.42), not excluded; Ewing evidence P1; no P0 anchor.

**0.3 The binding constraints, applied.**
- **ADR-0031 / `L-D1-CRISPR-N0` (0.99).** *DepMap 24Q4 `Model.csv` labels 3 lines `CIC-DUX4 Sarcoma`; **0 of 3 are in the 1,178-line 24Q4 CRISPR
  matrix** (re-enumerated this session, gate G1). Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false` (night 16, not re-queried).*
  Every dependency number here is an **Ewing-proxy P1** number. **Block, not zero** (ADR-0026): searched DepMap 24Q4 matrix (enumerated) and
  PubMed (§1.7); **not searched** DepMap releases after 24Q4, Project Score re-query, BioGRID ORCS (blocked night 16), GEO custom screens
  beyond night 16's sweep, `IB120` shRNA data.
- **Cohort naming (ADR-0031).** Of 51 lines DepMap 24Q4 labels `Ewing Sarcoma`: **24 have expression, 27 have CRISPR, 17 have both (`n_both`)**; this run's
  pan-cancer join is **1,103 lines** with both matrices. Where a sentence joins a dependency to an expression level, **`n_both` is the n.**
- **ADR-0032.** The three lines are *"the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, one of which (`ACH-000772`/`TE441T`, RRID
  `CVCL_1754`) Cellosaurus labels Rhabdomyosarcoma, and for which DepMap's own fusion table carries a `CIC--DUX4` junction call."* Order in every
  three-value cell below is **TE441T / NCC-CDS1-X1-C1 / NCC-CDS1-X3-C1**. I do not write that any of them is, or is not, a CIC-DUX4 line.
- **ADR-0029/0030.** n = 3 is a **direction**; 3.4 × 10⁻⁴ is the attainable floor (complete separation). Estimators, thresholds and floors declared in the
  script docstring before the run (§1.1). No pseudocount contrast is computed here.

**0.4 Three corrections to existing text, recorded not quietly fixed (ADR-0025 §1)** — full table in §6: (i) `v6/synthetic-lethality.md` §3.6 and
`chemosensitivity-ddr-cellstate-layer.md` FH-10.2 attribute **CD99-high** to the 27 CRISPR lines (an ADR-0031 join defect; §1.4 shows CD99 is **lower** on the CIC branch);
(ii) the layer's "GPX4-dependent persister" is **class-level and was never measured in any round-cell model**; (iii) the layer calls CDK4/6i a bulk-directed agent
without stating that it is **documented to antagonise DNA-damaging cytotoxics** in RB-proficient cells (§3.2), which is the sharpest hazard in this vector.

---

## 1. Computation record

Scratch scripts `/tmp/v7_sl_compute.py`, `/tmp/v7_sl_t6.py` (not committed, per instruction); outputs `/tmp/v7_sl_compute_out.txt`. **Declarations (estimators,
thresholds + anchors, floors, pre-registered directions and kills) were written in the script docstrings before the first run.**

### 1.1 Declared choices (abridged; full text in the docstring)
- **Data:** DepMap 24Q4 Public (figshare 27993248): `Model.csv`, `CRISPRGeneEffect.csv` (Chronos), expression `log2(TPM+1)`. **sha256 recomputed this session** and equal to
  `sims/40` MANIFEST (`b7a0c138…`, `3d8f3ec6…`, `2a71dc94…`); files cached from 2026-12-26, not re-downloaded. **24Q4 is not the latest DepMap release.**
- **Estimators:** correlation = **Spearman** (two-sided, pairwise-complete); Ewing group statistic = **median** (n = 24 expression); CIC values listed individually; PROLIF = **mean** of
  log2(TPM+1) over `MKI67, TOP2A, PCNA, MCM2, CCNB1, CDK1`; MES = **mean** over `VIM, ZEB1`; a second, **lineage-centred** estimator (subtract the **median** within `OncotreeLineage`,
  lineages ≥ 10 models, 24 lineages, n = 1,091). No pseudocount.
- **Threshold + anchor:** a correlation is "present" only if **|ρ| ≥ 0.20 AND p < 0.01 AND sign as pre-registered**. Anchor: Sim 35's cyclophosphamide control (no hepatic CYP in the plate) returned ρ +0.1593, p = 2.2 × 10⁻⁵, n = 705 — an artefact-level correlation — so |ρ| < 0.20 is "not distinguishable from artefact-level" whatever the p. "Branch differs" = all three CIC values one side of the Ewing median **and** |median Δ| ≥ 1.0 (anchor: v6 §2.2).
- **Floor:** expression ≤ 1.0 kept, printed, flagged — never dropped.
- **Underpower disclosure:** at `n_both` = 17, p < 0.05 needs |ρ| ≥ ~0.48 → that arm is **direction-only** and carries no kill.
- **Disclosure stated before the run:** DepMap lines are **baseline cultured lines, not drug-tolerant persisters**; T1/T2 test a *proxy* for the persister state, not the state.

### 1.2 Gates (evaluated first) — all PASS
G1 census: 51 / 24 expr / 27 CRISPR / **17 both**; CIC 3 labelled / 3 expr / **0 CRISPR**. G2: *GPX4* Chronos mean over the 27 Ewing lines in the DepMap 24Q4 CRISPR matrix = **−1.5688** (v6: −1.569).
G3: *SLFN11* on the three CIC lines = **0.275 / 0.029 / 0.903**; **0/5** housekeeping genes (*ACTB, GAPDH, RPL13A, TBP, PPIA*) place all three below the Ewing median. Line-identity controls: *ETV4* 10.136 / 9.347 / 9.135 vs Ewing median 0.138; *NKX2-2* 0.124 / 0.000 / 0.000 vs 5.181.

### 1.3 T1 / T2 — does *GPX4* dependence track a persister-like baseline state? (pan-cancer, `n_both` = 1,103; P3/P4; **Ewing is one lineage among 24**)

| Test (pre-registered sign) | raw ρ (p) | lineage-centred ρ (p), n = 1,091 | Verdict at the declared bar |
|---|---|---|---|
| **T1** *GPX4* effect ~ MES score (−) | **−0.3159** (5.6 × 10⁻²⁷) | **−0.1108** (2.5 × 10⁻⁴) | raw PRESENT; centred **below bar** |
| **T2** *GPX4* effect ~ PROLIF score (+; slower cycling → more dependent) | **−0.0406** (0.18) | +0.0521 (0.085) | **not present on either estimator; raw sign is wrong** |
| *(in code, not in the docstring kill list — exploratory)* *GPX4* effect ~ *ZEB1* (−) | −0.3470 (1.4 × 10⁻³²) | −0.1258 (3.1 × 10⁻⁵) | raw present; centred below bar |
| *(exploratory)* *GPX4* effect ~ *AIFM2*/FSP1 expression (+; FSP1 high buffers) | **+0.3424** (1.1 × 10⁻³¹) | **+0.1909** (2.1 × 10⁻¹⁰) | raw present; centred a hair under 0.20 |

**K-V7-A did not fire — by the rule I declared, which counted a raw estimate.** Disclosure: that rule is more permissive than I would now write; **if the bar had required the lineage-centred estimate, K-V7-A would have fired for T1 and T2 both.** Not re-cut. Plain reading:
the mesenchymal-state premise of PMID 28678785 **replicates pan-cancer but is mostly a between-lineage effect** (−0.316 → −0.111 within lineage); **a "slow-cycling → more GPX4-dependent" gradient is not present at all** in baseline lines.
`Preclinical-Cell`, P3/P4. **This is the one prediction in the persister thesis that DepMap could test, and it is null.** It does not test whether *persisters* are GPX4-dependent (Hangauer: they are, in other cancers).

### 1.4 T3 — inside the Ewing branch, same lines carrying both assays (`n_both` = 17)
*A673, CADOES1, CHLA10, COGE352, EW8, EWS502, MHHES1, NCCES1C1, RDES, SKES1, SKNEP1, SKNMC, SKPNDW, TC106, TC138, TC205, TC71.*
*GPX4* Chronos over these 17: **median −1.127, range [−2.929, −0.567]**; over all 27 CRISPR lines range [−3.332, −0.567]; **0 of 27 above −0.5** (estimators differ from v6's 27-line **mean** −1.569; not comparable).
Spearman of *GPX4* effect vs: *CD44* −0.142 (p 0.59; predicted −), *CD99* +0.294 (0.25; predicted +), MES −0.039 (0.88; predicted −), PROLIF +0.118 (0.65; predicted +), *AIFM2* **−0.191** (0.46; predicted +, **wrong sign**).
Only *CD99* matches direction and size; at n = 17 this is **direction-only and effectively null** (K-V7-B "does not fire" on that single estimate; I do not count it as support). The CD44-high (ROS/glutathione/ferroptosis-enriched) vs CD99-high (proliferative/OXPHOS) dichotomy of PMID 42925917 **is not visible as a *GPX4*-dependence gradient in 17 lines**; and *GPX4* has a **ceiling** (27/27 dependent), which suppresses any gradient.

### 1.5 T4 — does low *SLFN11* predict ATR / CHK1 / WEE1 dependency? (pan-cancer, n = 1,103; P3/P4)
ρ(*SLFN11* expression, effect): *ATR* +0.0506, *CHEK1* −0.0186, *WEE1* −0.0563, *PKMYT1* +0.0675, *PARP1* −0.0035, *ATM* −0.0592 (pre-registered sign +; none reaches 0.20; lineage-centred all |ρ| ≤ 0.053).
Negative controls: *PSMA1* −0.1155 (p 1.2 × 10⁻⁴ — an artefact-level ρ at this n, as the anchor predicts), *SF3B1* −0.0110; *POLR2A* **absent from the CRISPR matrix header — reported absent, not substituted**.
**K-V7-C fires.** **But it is non-informative about the literature it nominally tests:** *ATR/CHEK1/WEE1/PKMYT1* are dependent in 94–100% of the 1,103 lines (SD 0.26–0.44; *WEE1* median −2.49), and the published *SLFN11*-loss synthetic lethality is **drug-conditional** — those cells "solely rely on ATR activation … under PARPi treatment" (PMID 27708213), and ATR/CHK1 inhibitors *re-sensitise SLFN11-KO cells to DNA-damaging drugs* (PMID 33536335). A baseline-knockout matrix cannot see a dependency that exists only under drug. **Kill reads: "not supported as a *baseline* dependency"; the conditional claim is untouched.**

### 1.6 T5 — expression branch split: 24 Ewing lines (median [min–max]) vs the three CIC lines individually (ADR-0029)

| Gene | Ewing | CIC (TE441T / X1 / X3) | Differs? | Why it is on the panel |
|---|---|---|---|---|
| *SLFN11* | 6.512 [5.066–8.252] | 0.275 / 0.029 / 0.903 | **yes, complete separation, 3/3 ≤ 1.0** | reproduces v5/v6 |
| *AIFM2* (FSP1) | 2.215 [0.465–4.542] | 0.934 / 0.740 / 0.585 | **yes, 3/3 ≤ 1.0** (Ewing 1/24 ≤ 1.0) | FSP1 down-regulation is the persister marker of PMID 41481741 |
| ***ZEB1*** | 1.815 [0.202–3.333] | **3.542 / 3.996 / 3.942** | **yes — all three above the Ewing maximum** (Δ +2.127) | the high-mesenchymal marker named in PMID 28678785 — **new this run** |
| *VIM* | 8.298 [6.039–10.544] | 8.878 / 9.095 / 9.006 | all above median; Δ +0.708 < 1.0 → not "differs" | |
| *GCLM* | 3.167 [1.856–4.646] | 5.114 / 4.381 / 5.614 | **yes** (Δ +1.947; 2/3 above Ewing max) | counter-feature: more glutathione-synthesis capacity |
| *SLC7A11* | 3.072 [0.926–5.083] | 1.195 / 0.832 / 1.864 | **yes** (Δ −1.876; 1/3 ≤ 1.0) | not a dependency in Ewing (v6) |
| *GPX4*, *ACSL4*, *LPCAT3*, *GCLC*, *TXNRD1*, *SEPHS2*, *SEPSECS* | — | mixed / within range | no | PUFA-lipid and selenoprotein machinery **not** branch-different |
| *MBOAT1* | 1.945 [0.275–3.254] | 1.000 / 0.333 / 0.084 | **yes** (Δ −1.611; 3/3 ≤ 1.0) | PMID 37963466: low *MBOAT1*/*EMP2* ↔ more PUFA-phospholipid ↔ GPX4i sensitivity (interpretive; no prediction pre-registered) |
| *DGAT1* / *DGAT2* | 4.890 / 3.451 | 5.756 / 2.950 / 3.231 · 3.729 / 1.546 / 1.485 | no (mixed) | PMID 38167301 lipid-droplet buffer |
| *CD44* / *CD99* | 1.106 / **10.079** [8.839–11.303] | 2.623 / 1.339 / 0.791 · **9.862 / 8.332 / 8.018** | CD44 no · **CD99 lower in 3/3 (Δ −1.747; 2/3 below the Ewing minimum)** | "CD99-high bulk" does not describe the CIC lines |
| *DDIT3* / *ATF4* / *EIF2AK1* (HRI) | 5.374 / 8.914 / 6.162 | 3.587 / 3.225 / 4.503 · within range · 5.463 / 5.235 / 5.382 | DDIT3 lower (Δ −1.786); ATF4 no; HRI no | ISR arm of PMID 36055199; **baseline only** |
| *KDM5A* / *KDM5B* | 3.782 / 4.718 | within range | no | persister-associated demethylases: no branch difference |
| *CA9* | 0.716 | 0.333 / 0.029 / 0.000 | uninformative (15/24 Ewing also ≤ 1.0) | PMID 43228035 marks persisters *after* drug; baseline is low everywhere |
| *ATR* / *CHEK1* / *WEE1* / *ATM* | 3.820 / 5.261 / 4.900 / 3.960 | all within range, \|Δ\| < 1.0 | no | replication-stress kinases present on both branches |
| *PKMYT1* | 5.332 | 5.865 / 3.432 / 3.390 | no (mixed) | |
| *BCL2L1* / *MCL1* | 4.495 / 5.881 | 3.960 / 3.131 / 3.339 · 6.343 / 6.071 / 6.653 | BCL2L1 lower (Δ −1.156); MCL1 no | reproduces v6 |

**Reading, with the constraint named.** On expression only, the CIC branch carries two features that **in other lineages accompany *greater* GPX4 reliance** (FSP1 backup at the floor; *ZEB1* above every Ewing line) and one that points the other way (*GCLM* up). These are **mRNA, n = 3, and the pan-cancer correlations behind them lose most of their size within lineage (§1.3)**; within Ewing (`n_both` = 17) neither shows. They are a **direction**, not a dependency, and the CIC lines have no CRISPR.

### 1.7 T6 — does the CIC branch show the *SLFN11*-loss metabolic signature of PMID 41620417? (declared in `/tmp/v7_sl_t6.py` before running)
Premise (abstract): *SLFN11* loss in Ewing patient-derived models → **lower *GPD2*, higher glycerol-3-phosphate, enhanced glycerophospholipid (GPL) biosynthesis**; the GPAT inhibitor FSG67 restored SN-38 sensitivity.
*GPD2*: Ewing median 3.578 [0.098–4.999]; **CIC 2.791 / 2.192 / 1.189** — lower in 3/3, Δ −1.386. **K-V7-D does not fire.** **But** within Ewing (n = 24 expression) ρ(*SLFN11*, *GPD2*) = **−0.178** (p 0.41; predicted ≥ +0.20) — wrong sign. GPL-pathway genes (*GPAM, GPAT3, GPAT4, AGPAT2, LPIN1, CHKA, PCYT1A, CHPT1, CEPT1*) are **mixed**, and no direction was pre-registered for them. So the branch difference is consistent with, and not evidence for, an *SLFN11*-loss signature; it is equally the branch-wide lowering pattern of ADR-0029 (7/7 earlier "round-cell-elevated" genes). Confidence it reflects *SLFN11* loss rather than branch identity: **0.15**.

### 1.8 Literature method
`pubmed_fetch.py` (NCBI, live, this session) — 17 queries, pooled ~1,900 records; `research_models.py rank --rerank` over 294 persister/ferroptosis/Ewing records (**reading order only**; the top-ranked item was PMID 29088702 and the ranking excluded nothing — I scanned titles of every pool). `entail` on 9 load-bearing claim–abstract pairs: 7 entailed as expected; PMID 33536335 "SLFN11 loss is synthetically lethal with ATR/CHK1i" scored **neutral 0.77** (the abstract says re-sensitisation; the title says synthetic lethality); the claim "low SLFN11 → *greater* ATRi–lurbinectedin synergy" scored **contradiction 0.9995** against PMID 40560936 and its reversal scored entailment 0.96 — i.e. that abstract points **opposite** to the PMID 33536335 / 27708213 direction (§3.4). **Scores cleared nothing.** Retraction/erratum flags: none on any PMID printed here (six flagged records in other pools were not used).

---

## 2. What the persister literature says about *which node is state-gated* (no new data in this tumour; all abstract-level, `[VERIFY]` for any figure)

| Finding | System (species/route stated where the abstract states it) | PMID |
|---|---|---|
| Persister cells from many cancers/drugs acquire GPX4 dependency; loss of GPX4 function kills persisters (in vitro) and **prevents tumour relapse in mice**; the state is the high-mesenchymal therapy-resistant state | cancer cell lines in vitro (species not in the abstract I read `[VERIFY]`); relapse prevention in mice (route/agent not in abstract) | 29088702; 28678785 |
| GPX4 dependency exists across therapy-resistant states with **high *ZEB1***, incl. EMT | human cancer cell lines and organoids | 28678785 |
| **FSP1 is down-regulated in several persister types; persisters that survive GPX4 inhibition rely on residual FSP1**; HDAC inhibition raises ROS and sensitises persisters to GPX4 inhibition; surviving persisters down-regulate OXPHOS | multiple persister cell types (not sarcoma) | 41481741 |
| **Opposite direction:** TNBC dormant persisters have **reduced** GPX4 with adaptive **FSP1 up**; combined FSP1+GPX4 inhibition lethal in proliferative DTPs | human TNBC models | 40972157 |
| Persister vs resistant states differ: persisters GPX4-sensitive in vivo; MAPK-reactivated resistant cells shift to GPX4-independent cystine transport | BRAF V600E lung adenocarcinoma models (mouse in vivo arm) | 39094577 |
| Persister ferroptosis sensitivity may be correlative of extended drug exposure rather than caused by the state | PC9 / LNCaP / HT1080 persister-like lines, lipidomics (diPUFA-PL enriched; reversion → resistant) | 41459585 |
| **Sublethal MOMP after BH3-mimetic exposure generates persisters** (cytochrome c → HRI → ISR/ATF4), with increased GPX4i sensitivity and in-vivo colonisation | cell lines + mouse | 36055199 |
| **Cell-cycle arrest (CDK4/6i or p53 stabiliser) sensitises to covalent GPX4 inhibitors but not system xc⁻ inhibitors** (↑ PUFA-PL; ↓ *MBOAT1*/*EMP2*); a GPX4i + CDK4/6i combination shrank tumours | cell lines + mouse xenograft | 37963466 (commentary 38364774) |
| **Cell-cycle arrest confers ferroptosis RESISTANCE** via DGAT-dependent lipid-droplet sequestration of PUFAs; DGAT inhibition re-sensitises; some slow-cycling 5-FU-resistant cells carry lipid droplets | cell lines + mouse | 38167301 |
| CDK4/6i + BRD4i → senescence, elevated GPX4, selective ferroptosis in senescent cells | KRAS-mutant NSCLC models (mouse) | 38277141 |
| Ewing lines are selectively GPX4-vulnerable with FSP1 setting magnitude (DepMap-derived + inhibitors/degraders/knockout) | Ewing cell lines | 42865994 |
| Ewing CD44-high (EMT/ROS/glutathione/ferroptosis-enriched) vs CD99-high (E2F/DNA-repair/OXPHOS; more doxorubicin-sensitive) states | Ewing cell populations, proteomic | 42925917 (issue-dated 2027 in NCBI) |

**Synthesis.** "GPX4-dependent persister" is not one thing: *which* node carries the load (GPX4 vs FSP1 vs a DGAT lipid-droplet buffer) is set by arrest depth, OXPHOS, lipid remodelling and exposure history, and **two well-cited papers disagree on the sign of the arrest effect.** The persister thesis is therefore a *conditional map*, not a single druggable node.

---

## 3. Candidates — each with the phenotype lens (alkylator response) and the compartment call

Alkylator-response vocabulary: **BLUNT** (would reduce the S-phase/DDR-dependent kill that produced the two deep responses) · **PROTECT** (shelters the compartment from it) · **UNTOUCHED**. "Bulk" = chemo-sensitive cycling compartment; "reservoir" = slow-cycling persister compartment (`CASE-BASELINE.md` §4, hypothesised, never measured here).

### 3.1 GPX4 / FSP1 ferroptosis-defence axis, with HDAC inhibition as a persister sensitiser — **fusion-agnostic in mechanism; checked on the Ewing branch only**
- **Mechanism.** GPX4 (selenoprotein) reduces membrane phospholipid hydroperoxides; FSP1 (*AIFM2*) regenerates reduced CoQ as a parallel suppressor; class-I HDAC inhibition raises ROS and, in persisters, sensitises to GPX4 loss (PMID 41481741). `Mechanistic`.
- **Evidence.** Ewing-proxy dependency: *GPX4* **27/27 of the 27 Ewing lines in the DepMap 24Q4 CRISPR matrix** (mean −1.5688, range [−3.332, −0.567]); *AIFM2* and *SLC7A11* not dependencies (v6, reproduced in range). Independent Ewing report (PMID 42865994, `Preclinical-Cell`). Persister dependence: PMID 29088702 (`Preclinical-Animal`, other cancers, P3/P4). **In this tumour: none.** **CIC branch: no CRISPR (n = 0); expression only (§1.6).**
- **Directness.** Ewing P1; persister arm P3/P4; CIC-DUX4-direct: none.
- **Compartment call: BOTH — and I cannot make it reservoir-selective.** The bulk is GPX4-dependent in the Ewing proxy (27/27) *and* the pan-cancer proliferation gradient is null (T2). **Any selectivity for the reservoir must come from the FSP1/OXPHOS/lipid state (§2), which this resource cannot measure.** FH-10.2's "disjoint" stays untenable for GPX4 (tag stands).
- **Alkylator call: UNTOUCHED** on the DDR/S-phase mechanism (no replication or repair arm). **Not shown benign:** ifosfamide metabolites deplete glutathione in vitro — 4-hydroperoxyifosfamide, acrolein and chloroacetaldehyde at ~16–30 µM in human peripheral-blood lymphocytes (PMID 7949243); chloroacetaldehyde ~100 µM halved GSH in murine P388 cells in vitro, with one patient's lymphocytes falling to ~30% during an 8-h infusion (n = 1; PMID 2735940); cerebral GSH depletion in mice (PMID 8763899). A ferroptosis-defence inhibitor shares that glutathione/GPX4 pool, so **additive toxicity or potentiation is plausible and unmeasured** — a safety unknown, not an efficacy claim. `Theoretical`.
- **HDACi arm:** in Ewing lines HDACi down-regulate replication regulators (RRM1/2, CHK1, WEE1, MCM2–7, CDT1; PMID 40478628) and **synergise** with doxorubicin/etoposide (PMID 39518006, G1 arrest also reported) → toward potentiation, **not tested with ifosfamide**. HDAC3–*SLFN11* re-expression is shown in ovarian lines (PMID 42607195), not here.
- **Dietary modulator (direction only; not advice).** Selenium supports selenoprotein synthesis and lipophilic radical-trapping antioxidants (vitamin E) oppose lipid peroxidation — **both point opposite to ferroptosis induction**; PUFA availability points toward it (PMID 37963466, 41459585; V2 rows `L-V2-GPX4-ANTIOXIDANT-INVERSION`, `L-V2-OMEGA3-RESERVOIR` — **referenced by register name; their PMIDs were not re-fetched here**). **Exposure mismatch:** no dietary exposure resembles a covalent GPX4 inhibitor; *GPX4* is a dependency in 70.5% of all lines (v6), so the normal-tissue constraint is the real limit. **A lipophilic ferroptosis inhibitor would PROTECT a GPX4-dependent reservoir — a hazard to durability, invisible to an antioxidant-vs-chemo screen.** Selenium/vitamin E harm signals (SELECT, narrow selenium window) stay load-bearing. `[VERIFY]`, not re-sourced.
- **Feasibility.** GPX4/FSP1 inducers **F5, R0** (no interventional ferroptosis/GPX4/FSP1 study in sarcoma found, 2026-12-28, §4). Vorinostat: openFDA "Prescription" (ZOLINZA, NDA021991; indication not re-read, **FDA only; EMA/PMDA not checked `[VERIFY]`**), in Ewing as phase 1 with chemotherapy (NCT04308330) → **F3**.
- **Confidence.** Ewing-proxy dependency **0.9**; persister-selectivity **≤ 0.15**; CIC branch at least as GPX4-reliant as Ewing **0.25** (two expression legs; one counter-leg; correlations lineage-attenuated); actionability ≈ 0.03.
- **Falsifier.** GPX4 or FSP1 loss tolerated in a CIC-DUX4 model; or GPX4 dependence **absent in persister-enriched Ewing-model cells**; or FSP1 re-expression does not rescue.

### 3.2 CDK4/6 inhibition × GPX4 inhibition ("arrest to sensitise") — **HAZARD flag: BLUNT**
- **Mechanism.** Arrest sensitises to covalent GPX4i via PUFA-PL (PMID 37963466) **or** protects via DGAT lipid droplets (PMID 38167301) — sign is context-set. Separately, **CDK4/6 inhibition antagonises DNA-damaging cytotoxics in RB-proficient cells**: cytostatic cooperation with doxorubicin, then **protection from doxorubicin-mediated cytotoxicity**, absent in RB-deficient cells (PMID 22751436); arrest prevents induction of DNA damage and death by taxanes/anthracyclines RB-dependently and shifts repair HR → NHEJ after γ-irradiation (PMID 22733811). A review states the antagonism is a hypothesis with "multiple preclinical studies" showing cooperation (PMID 32546660). `Preclinical-Cell`, **triple-negative breast models**, P3/P4. **No source located for ifosfamide or any crosslinker** — extrapolation, `[VERIFY]`.
- **Alkylator call: BLUNT (class-level, S-phase-dependent kill).** **Compartment: bulk** — the compartment already handled twice; it converts cycling cells into the arrested state that §2 associates with persister behaviour. **A lead that blunts the demonstrated response is a HAZARD however good its ferroptosis rationale.**
- **CIC branch.** *CDK4* −0.608 and *CCND1* −1.361 below the Ewing median in 3/3 (night 16); *CDK6* DEAD as branch claim; *RB1* WEAK (1/3); CDK4/6i RB-function dependence: expression ≠ function. **CDK4 is unmeasured on the CIC branch (n = 0).** Infer no CDK4/6i direction from *CCND2*.
- **Clinical context (carried from v6, not re-read today `[VERIFY]`):** palbociclib + ganitumab 0/10 responders in relapsed Ewing and CAMPFIRE registry-posted results [no PMID re-fetched this session; carried from v6 text — unverified here]. Palbociclib: openFDA "Prescription" (indications not re-read). **F2 off-label / R2**.
- **Dietary modulator.** None credible. **Confidence** the hazard direction applies to a crosslinker in this phenotype: **0.35** (mechanistically coherent, sourced only for anthracycline/taxane/γ-IR in breast).
- **Falsifier.** CDK4/6i-arrested round-cell cells show unchanged or enhanced crosslinker killing, or arrest-induced GPX4i sensitivity fails to appear.

### 3.3 ATR / CHK1 / WEE1 (replication-stress checkpoint) — **bulk-directed; potentiates, does not blunt; fusion- and SLFN11-conditional**
- **Mechanism.** In Ewing lines EWS-FLI1 drives *CHEK1* and other ATR-pathway members; berzosertib + cisplatin synergises through CHEK1 loss, checkpoint loss and mitotic catastrophe, with durable complete responses in 50% of animals in subsets of models (PMID 38506712; cell lines + mouse xenografts). FET fusion oncoproteins impair ATM activation, making ATR a collateral dependency in patient-derived xenografts of FET-rearranged cancers (PMID 41811428). Elimusertib enhances chemotherapy and radiation in Ewing lines/CAM (PMID 41896265). In S-phase-arrested Ewing cells ATR–CHK1–WEE1 inhibition drives rapid CDK1- and caspase-dependent apoptosis without mitotic entry (PMID 42270776). `Preclinical-Cell/Animal`, **Ewing P1; mechanism EWS::FLI1/FET-contingent.**
- **CIC-DUX4-direct:** WEE1 vulnerability in CIC-DUX4 sarcoma models (PMID 35315355); POLE up (PMID 40760094, 40542203). *WEE1* is dependent in 100% of the 1,103 lines — **non-selective**.
- **Alkylator call: UNTOUCHED→POTENTIATES (no BLUNT signal).** Synergy is with platinum/chemotherapy in Ewing lines; **no ifosfamide/crosslinker pair read.** **Compartment: bulk** — replication-stress-dependent, i.e. the cycling compartment chemotherapy already clears; **aimed at the solved problem**. Overlap of myelosuppression with the backbone is a clinical unknown I do not assess.
- **Driver contingency.** The Ewing mechanism is **fusion-contingent** (EWS::FLI1 → *CHEK1*; FET → ATM). Applies to D4's EWSR1::non-ETS fraction only if the FET mechanism extends (untested); D1: WEE1/POLE data are CIC-direct but fusion-confirmed models. **No-fusion D5: no data.**
- **Feasibility / R.** NCT05071209 elimusertib, relapsed/refractory solid tumours incl. Ewing: **ACTIVE_NOT_RECRUITING** (update 2026-12-03); registry-posted phase-2 response entries read **0 in all three strata** `[VERIFY: not peer-reviewed; cohort definitions not opened]`. NCT05275426 LY2880070 (CHK1i) + gemcitabine in Ewing/Ewing-like: **COMPLETED**, n = 14, results posted, **posted primary-outcome table ambiguous — not interpreted**. **F3 / R2-provisional (monotherapy, unselected).**
- **Confidence.** Mechanism in Ewing **0.7**; transfer to the index phenotype **≤ 0.2**.
- **Falsifier.** Synergy absent in an EWSR1-fusion-negative round-cell line; or *CHEK1* not fusion-regulated in the CIC lines (expression is present, §1.6).

### 3.4 The *SLFN11*-loss state — **conditional dependencies; only relevant where *SLFN11* is lost**
- **Why it matters here.** The predicted-**SLFN11-positive** phenotype (0.937, predicted never measured) does **not** engage these; they matter (a) on the **CIC branch** (SLFN11 at floor 3/3) and (b) for an **acquired-resistance relapse** (PMID 28196596, SCLC: H3K27me3-linked *SLFN11* silencing, EZH2i prevented resistance in vivo — **the Ewing half of this is KILLED (`L-V3-SLFN11`); do not re-open**).
- **ATR/CHK1.** *SLFN11* absence → synthetic lethality with ATR/CHK1 inhibitors; inhibitors re-sensitise KO cells to topotecan, etoposide, cisplatin, talazoparib (PMID 33536335); ATR inhibition overcomes PARPi resistance of SLFN11-inactivated cells (PMID 27708213). **Direction conflict:** in 14 soft-tissue sarcoma lines **low *SLFN11* was associated with *reduced* lurbinectedin–berzosertib synergy** (PMID 40560936). Not reconciled; context-dependent. `Preclinical-Cell`, P2–P4.
- **Glycerophospholipid arm (new to this vector).** *SLFN11* loss in Ewing patient-derived models → lower *GPD2*, ↑ G3P, ↑ fatty-acid unsaturation, ↑ GPL biosynthesis; FSG67 restored SN-38 sensitivity (PMID 41620417; species/route not in the abstract `[VERIFY]`). It is the **only state-specific (resistance-state) SL I found in an Ewing model.** T6 (§1.7): *GPD2* lower on all three CIC lines but within-Ewing correlation wrong-signed.
- **Alkylator call: UNTOUCHED** (conditional on loss; **the restored drug was a TOP1 poison, not an alkylator**; crosslinker untested). **Compartment: resistant/relapse state** (not bulk). **F5, R0** (no GPAT inhibitor in any trial I looked for; not searched beyond CT.gov sarcoma queries).
- **Confidence.** **0.2** transfer to the index phenotype (CIC-branch *SLFN11* at floor is mRNA; the predicted SLFN11-positive read argues against engagement); K-V7-C non-informative (§1.5).
- **Falsifier.** *SLFN11* IHC positive in the index phenotype's tissue → this arm is moot (`CASE-BASELINE.md` §8 reads the converse: negative IHC opens ATR/CHK1i — a statement about information, not a recommendation to test).

### 3.5 Sublethal-MOMP persister generation by BH3 mimetics — **HAZARD for the held MCL1 line (durability, not acute response)**
- **Mechanism.** Survivors of BH3-mimetic exposure show a persister phenotype requiring sublethal MOMP, cytosolic cytochrome c → HRI → ISR/ATF4, with colonisation in vivo and **increased GPX4i sensitivity** (PMID 36055199, cell lines + mouse). `Preclinical-Cell/Animal`, P3/P4.
- **Why it bites here.** The phenotype's **mitochondrial priming is INTACT** (`CASE-BASELINE.md` §4) — the same property that lets damage convert to death is the property sublethal MOMP exploits. *BCL2L1* is lower on the CIC branch (3/3, Δ −1.156) with *MCL1* not differing, so a partial-MCL1-occupancy exposure is conceivable. Baseline ISR genes are present (*ATF4* unchanged, *EIF2AK1* unchanged; *DDIT3* lower).
- **Alkylator call: UNTOUCHED on acute killing; HAZARD for durability** (could manufacture the reservoir the layer is worried about). **Compartment: generates the reservoir.** MCL1 line remains **HOLD** (cardiac DLTs, F4–F5 per v6, carried `[VERIFY]`).
- **Confidence** the mechanism operates in round-cell cells: **0.2**. See FH-SL7.

### 3.6 Carried unchanged — not re-run this run
BRD4/BET non-selective (v6); CDK2/CDK9 and Pol II machinery (CIC-direct; v6 §3.2 and the register — identifiers not re-fetched here, so not printed); **PRC2/EZH2 dependency `KILLED` (`L-V3-PRC2dep`) and the Ewing-branch EZH2→*SLFN11* lever `KILLED` (`L-V3-SLFN11`)** — reproduced inside this run only in that *SLFN11* mean Chronos stays positive (v6). *SLFN11* IHC and BH3 profiling carry ≈ 0 EVSI for therapy selection (ADR-0021): nothing here argues otherwise.

---

## 4. Ranked summary and perishable status

| Rank | Candidate | Tier | Directness | Compartment | Alkylator call | Fusion | F / R | Transfer confidence |
|---|---|---|---|---|---|---|---|---|
| 1 | **GPX4/FSP1 axis (+ HDACi sensitiser)** | Preclinical-Cell (Ewing) / Animal (persister, other cancers) | P1 / P3–P4 | **both; reservoir-selectivity unestablished** | UNTOUCHED (GSH-pool unknown) | agnostic in mechanism; Ewing-checked only | F5 R0 / HDACi F3 | dep 0.9 · persister ≤ 0.15 |
| 2 | **ATR/CHK1/WEE1** | Preclinical-Cell/Animal | P1 (EWS::FLI1/FET) · CIC WEE1 direct | **bulk** | **POTENTIATES, no BLUNT** | **fusion-contingent** | F3 R2-prov. | ≤ 0.2 |
| 3 | ***SLFN11*-loss state (ATR/CHK1i; GPL arm)** | Preclinical-Cell | P1–P4 | resistant/relapse state | UNTOUCHED | Ewing; CIC *SLFN11* floor | F5 R0 (GPL) · F3 (ATR) | 0.2 |
| 4 | **BH3-mimetic persister seeding (hazard)** | Preclinical-Cell/Animal | P3–P4 | generates reservoir | UNTOUCHED acute; **HAZARD durability** | agnostic | F4–F5 (carried) | 0.2 |
| 5 | **CDK4/6i × GPX4i** | Preclinical-Cell/Animal (TNBC etc.) | P3–P4; CIC unmeasured | bulk → arrested state | **BLUNT — HAZARD** | agnostic (CIC unmeasured) | F2 / R2 | hazard 0.35 |
| — | PRC2 dependency; EZH2→SLFN11 (Ewing) | **KILLED** | — | — | — | — | — | — |

Rank is defensibility as written, **not a testing recommendation, and it does not prune §5**.

**Perishable status — read live 2026-12-28** (`clinicaltrials.gov/api/v2`; openFDA `drugsfda`):

| Item | Status as returned | Note |
|---|---|---|
| NCT05071209 elimusertib | ACTIVE_NOT_RECRUITING; update 2026-12-03; ph1/2; n = 31 actual; results posted | conditions incl. recurrent/refractory Ewing sarcoma |
| NCT05275426 LY2880070 + gemcitabine | COMPLETED; update 2026-11-09; ph2; n = 14 actual; results posted | Ewing and Ewing-like sarcoma |
| NCT04308330 vorinostat + chemotherapy | RECRUITING; update 2026-04-15; ph1; primary completion est. 2026-12-31 | Ewing among conditions |
| NCT01858168 olaparib + temozolomide (± irinotecan) | COMPLETED; update 2025-12-19; ph1 | Ewing, rhabdomyosarcoma |
| **NCT06820957** regorafenib + VDC/IE-backbone (title "new combination"), newly diagnosed **metastatic** disease | **TERMINATED — "Drug supply issues"**; n = 2 actual; update 2026-10-05 | **conditions name CIC-rearranged sarcoma, EWSR1-non-ETS round-cell sarcoma and BCOR-altered sarcoma** — a trial naming this phenotype's drivers; closure is **operational (R0/R5-type), not negative biology** `[VERIFY]` |
| Ferroptosis / GPX4 / FSP1 × sarcoma | **no relevant interventional study** (query returned one unrelated Kaposi sarcoma trial) | v6's 0 reproduced |
| Vorinostat / palbociclib | openFDA "Prescription" (NDA021991; NDA207103/NDA212436) | indications not read; **openFDA lags the Federal Register**; EMA/PMDA not checked |
| Panobinostat | **no record returned by the openFDA `drugsfda` query** — not interpreted | `[VERIFY]` via Federal Register (the tazemetostat lesson) |

**Not checked:** EU CTIS/EudraCT, WHO ICTRP, PMDA, EMA, BTX-A51 `NCT06414434` and the other v6 table rows (carried, not re-read).

---

## 5. Forward Hypotheses (golden rule 5 — `Theoretical`/`Mechanistic`; never pruned by §4)

- **[Forward Hypothesis] FH-SL5 (carried from v6, strengthened by a second leg, not by a measurement) — the CIC branch is at least as GPX4-reliant as Ewing.**
  *Basis:* FSP1 (*AIFM2*) at the floor 3/3 (v6) **and** *ZEB1* above the Ewing maximum 3/3 (§1.6; PMID 28678785); counter-leg *GCLM* up. *Test:* GPX4 degron/knockout in the three lines labelled `CIC-DUX4 Sarcoma` by DepMap against FSP1-low and FSP1-high Ewing lines, with FSP1 re-expression and a *ZEB1* knockdown arm. *Falsifier:* GPX4 loss less lethal on the CIC lines, or *ZEB1* knockdown does not change sensitivity. *Why untested:* **no CRISPR on the CIC branch (`L-D1-CRISPR-N0`)**.
- **[Forward Hypothesis] FH-SL7 — Alkylator survivors in a highly primed tumour become persisters through sublethal MOMP → HRI → ISR, and those survivors are GPX4i-sensitive.**
  *Basis:* intact priming (the response) + PMID 36055199. *Test:* expose round-cell lines (Ewing, and the CIC lines if obtainable) to graded activated-alkylator exposure *in vitro*; isolate survivors; read cytosolic cytochrome c, p-eIF2α/ATF4, HRI dependence (HRI knockout) and GPX4i/FSP1i sensitivity versus the non-surviving bulk. This is a **laboratory design, not a sequencing proposal for any person.** *Falsifier:* survivors show no HRI/ATF4 signature, or are not GPX4i-sensitive. *Why untested:* no round-cell persister model exists; the 2022 paper used BH3 mimetics.
- **[Forward Hypothesis] FH-SL8 — In round-cell lines the sign of the arrest → ferroptosis effect is set by DGAT/lipid-droplet capacity versus *MBOAT1*/*EMP2*-set PUFA-PL, and the CIC branch (*MBOAT1* at the floor 3/3; *DGAT1/2* mixed) leans toward sensitisation.**
  *Basis:* PMIDs 37963466 vs 38167301; §1.6. *Test:* 2 × 2 × 2 (CDK4/6i or other arrest × covalent GPX4i × DGAT1i) with PUFA-PL lipidomics in two Ewing and the three CIC-labelled lines; **include a crosslinker-kill arm so the BLUNT hazard (§3.2) is measured, not assumed.** *Falsifier:* arrest confers resistance in both branches, or DGAT inhibition does not flip the sign. *Why untested:* no combination of these in any sarcoma.
- **[Forward Hypothesis] FH-SL9 — The within-model persister-versus-bulk comparison that FH-10.2 requires: a CD44-high/CD99-high Ewing axis plus a drug-survivor fraction, GPX4/FSP1 dependence read in the same cells.**
  *Basis:* PMID 42925917 (states differing in glutathione/ferroptosis programs) + §1.4 (the baseline *GPX4* dependence shows no gradient, so selectivity, if any, is state-set). *Test:* sort CD44-high vs CD99-high cells from the same Ewing line, ± survivors of a DNA-damaging exposure; GPX4/FSP1 degron per population; **report `n_both` explicitly** and name the assay. *Falsifier:* GPX4 dependence indistinguishable across the three populations (then FH-10.2's disjointness fails for GPX4 on direct evidence). `Mechanistic`.
- **[Forward Hypothesis] FH-SL10 — The CIC branch's *SLFN11* floor makes a GPL-biosynthesis/ATR–CHK1 conditional vulnerability present at baseline (unlike Ewing, where it appears only on relapse), and *GPD2* is its readout.**
  *Basis:* PMID 41620417 + 33536335/27708213 + §1.7 (*GPD2* 3/3 lower; within-Ewing correlation wrong-signed, so weak). *Test:* isogenic *SLFN11* re-expression in a CIC-labelled line; read *GPD2*, G3P and SN-38/crosslinker/ATRi sensitivity. *Falsifier:* *SLFN11* re-expression changes none of them. *Why untested:* no SLFN11 manipulation exists in any CIC-labelled line. `Theoretical`; 0.15.

---

## 6. Corrections to earlier text — recorded, not quietly fixed (ADR-0025 §1; other files not edited by this role)

| Statement | Where | Problem | Replacement | What stands |
|---|---|---|---|---|
| "In the Ewing-proxy lines — which are the bulk (CD99-high) —" *GPX4* is dependent in 27/27 | `v6/synthetic-lethality.md` §3.6 (and `chemosensitivity-ddr-cellstate-layer.md` FH-10.2, already `[VERIFY]`) | joins CRISPR (27) to CD99 expression (24); `n_both` = 17; and on the CIC branch CD99 is **lower** (§1.6) | "the 27 Ewing lines in the DepMap 24Q4 CRISPR matrix", with CD99 stated only for the 24 expression lines | 27/27 dependency; "persister-specificity unsupported" |
| "GPX4-dependent persister reservoir" as a premise | `CASE-BASELINE.md` §4 | class-level (other cancers); none measured in a round-cell model; baseline DepMap shows no proliferation gradient (T2) | keep as `Mechanistic`, P3/P4, **forward lane** | Hangauer result in its own system |
| CDK4/6i described as "aimed at the bulk" without a hazard | layer §3 Read 4 / §7 | omits documented DNA-damage-cytotoxic antagonism (PMIDs 22751436, 22733811) | §3.2 | the compartment point |
| `v6` ranks CDK4/CCND1 #1 on dependency strength | §4 | strength is Ewing-proxy; hazard and CIC-branch n = 0 not in the rank | rank by defensibility for this phenotype (§4 here) | the v6 numbers |
| v6 §2.2 labels TE 441.T as a CIC-DUX4 line without the label caveat | `v6` | ADR-0032 | §0.3 sentence | expression numbers |

---

## 7. Atypical-case notes (golden rule 9; "fusion-agnostic" is checked, not assumed)

| Entry | Contingency | Applies if no confirmed fusion? |
|---|---|---|
| GPX4/FSP1 | metabolic; Ewing-checked; CIC expression-only | plausibly; **unmeasured off Ewing** |
| ATR/CHK1/WEE1 | EWS::FLI1→*CHEK1*; FET→ATM impairment | **fusion-contingent**; WEE1/POLE CIC-direct only in fusion-confirmed models |
| *SLFN11*-loss state | conditional on *SLFN11* status | irrelevant if *SLFN11* is positive (predicted 0.937, unmeasured) |
| BH3-mimetic seeding | agnostic mechanism | yes in principle; untested |
| CDK4/6i × GPX4i | RB-function-dependent | **CIC branch unmeasured**; hazard is class-level |

---

## 8. What I Could Not Establish

1. **Any persister-specific dependency in any round-cell sarcoma.** DepMap holds baseline lines only; no persister or drug-tolerant model of Ewing or CIC-DUX4 sarcoma exists in anything I searched (PubMed ×17 queries; DepMap 24Q4). *Not searched:* DepMap > 24Q4, GEO persister datasets in sarcoma, bioRxiv beyond PubMed's preprint indexing, PRISM/CTRP (blocked), BioGRID ORCS (blocked night 16).
2. **Any CIC-DUX4 CRISPR number** — `n = 0` (§0.3). *GPX4, FSP1, SLFN11-conditional, CDK4/6* on the CIC branch: **unmeasured, not refuted.**
3. **Whether *SLFN11* is expressed in the index phenotype** (never measured); §3.3–3.4 are conditional on it.
4. **Whether the relapse is a persister population or a pre-existing metastatic clone** (`CASE-BASELINE.md` §2): every reservoir statement here assumes the former.
5. **Protein, lipidomics, ferroptosis or lipid-peroxidation readouts** for any line. T5/T6 are mRNA.
6. **Full text of any paper.** Every PMID below was fetched from NCBI this session and read at abstract level; any figure, concentration, route or species not in an abstract is `[VERIFY]`. The 2027 issue date of PMID 42925917 is as NCBI returns it.
7. **Whether CDK4/6i antagonism extends to crosslinkers** — sourced only for anthracycline/taxane/γ-IR in TNBC.
8. **The interpretation of the NCT05275426 posted outcome table** and the cohort definitions of NCT05071209.
9. **Estimator caveats.** The K-V7-A rule counted a raw (lineage-confounded) estimate (disclosed §1.3); *ZEB1*/*AIFM2* correlations were in code but outside the docstring's kill list (labelled exploratory); `POLR2A` control absent; one code patch after the first execution (control-skip + variance print) moved **no** declared threshold; no multiple-testing correction (descriptive). Declaring is provenance, not robustness.
10. **No dietary compound is advanced**, so `sarcoma-chemo-interactions` was not invoked; direction statements in §3.1 are mechanistic only.

**Red team (ADR-0017), one pass.** *Load-bearing assumption:* that GPX4/FSP1 biology of other cancers' persisters applies to this reservoir — and, in the CIC branch, that mRNA of three lines predicts dependency. *Disconfirmation searched for as hard as support:* T2 null, within-Ewing null, K-V7-C, the TNBC low-GPX4 paper (40972157), the persister-vs-resistant split (39094577), the arrest-resistance paper (38167301), and the sample of clinical nulls (NCT05071209 as posted). *Best alternative outside V3:* persister generation by **sublethal MOMP** belongs with the chemo-response/V4 layers and the **tumour-intrinsic apoptotic-priming** question (FH-SL7) — flag for a possible supplementary "persister biology" team (not a fifth vector). *Flip test:* GPX4 candidate is **assumption-contingent** (flips if persisters are GPX4-low as in TNBC); CDK4/6i hazard flips if RB is non-functional; ATR/CHK1 flips with fusion status. *Steer audit:* the brief supplied the persister thesis and asked for a state-specific SL; I **tested** the one DepMap-testable prediction (T2) and it was null — the thesis stands as class-level biology, not as a result in this disease.

---

## 9. Method record
- **Grounding (`openmed_ner.py --team v3-synthetic-lethality`, 49 entities one per line):** `--check` runnable offline; **ran, exit 0.** Because the entity file was one-per-line, models returned **merged multi-line spans**, so **no per-entity score exists**; every gene fell inside a recognised span (oncology model Gene_or_gene_product 0.897; genome model GENE/PROTEIN 0.922; protein model 0.935 and 0.905); drugs inside a Simple_chemical span (0.860), diseases inside a Cancer span (0.912). Weak/mis-typed: *talazoparib* (genome model 0.807, typed as gene), *abemaciclib/ribociclib* (0.834, gene), "sarcoma / CIC-rearranged sarcoma / small round-cell sarcoma" typed GENE/PROTEIN 0.851, "CIC-rearranged" typed protein 0.638. **Grounding is not fact-checking.** Entity list and TSV in `/tmp` (not committed).
- **Not run:** nothing required was skipped; EU/PMDA/EMA registries not queried (§4).

## 10. Bibliography (every PMID below was fetched from NCBI E-utilities this session through `pubmed_fetch.py`; abstract-level only; none carried a retraction/erratum flag)
**Persister / ferroptosis:** 29088702 (*Nature* 2017); 28678785 (*Nature* 2017); 41481741 (*Sci Adv* 2026); 40972157 (*Redox Biol* 2025); 41459585 (*Ferroptosis Oxid Stress* 2025); 39094577 (*Cell Rep Med* 2024); 36055199 (*Cell* 2022); 37963466 (*Cell Chem Biol* 2024); 38364774 (commentary, same journal); 38167301 (*Nat Commun* 2024); 38277141 (*Cancer Res* 2024); 43228035 (*Cancer Lett* 2026; CA9, read, not used for a claim).
**Ewing / round-cell:** 42865994 (*Front Oncol* 2026); 42925917 (*J Proteomics*, issue 2027); 41811428 (*Cancer Res* 2026); 38506712 (*Clin Cancer Res* 2024); 41896265 (*Sci Rep* 2026); 42270776 (*Oncogene* 2026); 40478628 (*Cancer Res Commun* 2025); 39518006 (*Cancers* 2024); 41620417 (*Cell Death Dis* 2026); 25779942 (*Clin Cancer Res* 2015); 34413129 (*Mol Cancer Ther* 2021).
**SLFN11 / DDR:** 33536335 (*PNAS* 2021); 27708213 (*Oncotarget* 2016); 40560936 (*Clin Cancer Res* 2025); 28196596 (*Cancer Cell* 2017); 42607195 (*ACS Chem Biol* 2026).
**CIC-direct:** 35315355 (*JCI Insight* 2022); 40760094 (*Oncogene* 2025); 40542203 (*NPJ Precis Oncol* 2025).
**CDK4/6 × cytotoxic:** 22751436 (*Cell Cycle* 2012); 22733811 (*J Biol Chem* 2012); 32546660 (*Mol Cancer Ther* 2020, review).
**Ifosfamide / glutathione:** 7949243 (*Anti-Cancer Drugs* 1994); 2735940 (*Biochem Pharmacol* 1989); 8763899 (*Br J Cancer Suppl* 1996).
**Data:** DepMap 24Q4 Public, figshare 27993248 (sha256 recomputed); ClinicalTrials.gov API v2 and openFDA `drugsfda` (2026-12-28); `simulation-output/leads-register.md` rows `L-D1-CRISPR-N0`, `L-V3-SLFN11`, `L-V3-PRC2dep` (read, not edited); `protocol-v5.md`; `CASE-BASELINE.md`; `v6/synthetic-lethality.md`.

---

## Addendum — ADR-0033 compliance, added by the night-17 ORCHESTRATOR, not by this specialist

> **Provenance of this addendum.** The specialist flagged the gap itself in its final report and offered to
> patch the file; the night-17 stop order was already in force, so the orchestrator wrote it instead rather
> than restart the agent. **No number in this file changes.**

**ADR-0033 was adopted on 2026-12-28, the same night this file was written**, so the file predates the rule
it is now measured against. The rule: *a cohort claim reports its INDEPENDENT BIOLOGICAL UNITS, not only its
rows; where `n_lines` and `n_patients` differ, the smaller is the n the claim rests on.*

- **The 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma` are 3 lines but 2 PATIENTS** —
  `ACH-002795` and `ACH-002796` share `PatientID` `PT-5JIQX7` (both Female / 29Y; two xenograft passages of
  one case). So **every "3 of 3 CIC lines" statement in §1.6 and §3 of this file is biologically "2 of 2
  patients"**, and because the third line is `TE-441-T`, **any "survives dropping the contested line"
  verdict here is really "survives reducing to a single patient."**
- **The Ewing comparator has the same defect in a sharper form:** of 51 Ewing-labelled lines there are
  **45 patients**, and `PT-IAac7b` contributes **five rows — A673 plus four engineered isogenic
  derivatives of it.**
- **This is PROVENANCE, not statistics.** It challenges no result in this file, requires no re-weighting,
  and **does not turn an n = 3 direction into an n = 2 one** — it states what the n always was.

**Separately confirmed as already correct:** §3.2's CDK wording agrees with night 16's refinement —
*CDK6* is **not** a branch difference, *RB1*-lower is carried as an extreme by one of three lines,
*CDK4* and *CCND1* are 3/3 below the Ewing median, and **CDK4 itself is UNMEASURED on the CIC branch**
(`n = 0` in the CRISPR matrix; Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false`).
