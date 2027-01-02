# V1 Rate Limiting — Bioavailability, night 23 (2027-01-02), run v6: a commentary, its primary paper, the G0/G1 trap read as the alkylator hazard, and what reachable exposure does to the synergy claim
# Sub-agent role: Bioavailability Specialist
# Output for: V1 Team Lead, night 23 reconciliation

Summary: **Covers** (1) what PMID 43262804 is and the primary source behind it (found, read in full text, not merely the abstract); (2) what the primary paper measured against what the commentary says it measured; (3) concentration / route / tissue-reachability for **copanlisib and ribociclib**, as published pharmacology; (4) the **BLUNT / PROTECT / UNTOUCHED** call for the combination, including a **descriptive re-read of data already on disk** (`GSE279738`, the primary paper's own RNA-seq, which Sim 61 used for two of its four arms and never read for the fourth); (5) copanlisib's **live-verified** FDA and EMA status; (6) two `[VERIFY]` closures (tazemetostat EMA; gnomAD pin). **Deliberately excludes:** any dietary or supplement candidate (none arose, so there is **no curcumin + piperine entry and the Shoba 1998 caveat is not reproduced** — it is not manufactured); any start / stop / delay / substitute / **sequence** statement for anyone; any dose a reader could act on; any re-run of the `L-V1-CDK-BRANCHDIFF` cohort search (Sims 51 and 53 stand); the CIC-branch question (`n = 0` CRISPR, unmeasured).

Confidence: **High** that the primary source is PMID 42314514 and that copanlisib's status is as stated (both read live from primary surfaces tonight); **medium** that the paper's synergy is real in the five Ewing lines it used (one lab, one screening platform, one series, no independent replication found); **low** that any of it transfers to an EWSR1::FLI1-*negative*, driver-unresolved tumour — every datum is Ewing (`P1`), and the CIC-DUX4 branch is `n = 0` for this drug pair; **medium-low (0.30 carried, not moved)** on the alkylator-blunting link, which is still inference.

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.** The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`, normative). Everything below is published pharmacology and trial/registry reporting. It does not assess anyone's regimen, gives no dose, and makes **no start / stop / delay / substitute / sequence statement for any individual**. The authors' "maintenance or bridge" framing is quoted as **published literature and nothing more**. A question about a regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing and the authority to act.

Case framing (Era B, `CASE-BASELINE.md`): driver unresolved; D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306** (overlapping 90% CIs; D1 is **not** reported as leading; "not CIC-DUX4" is **not** claimed, ~26% stands); D1+D2 **0.416 ≈ ~0.42**. **The phenotype under study is the chemo-responsive one** (>95% necrosis to first-line VDC/IE; complete radiographic response of relapsed lung nodules to four cycles of ifosfamide), so a lead that would blunt that response is reported as a **HAZARD** however good its own mechanism looks.

---

## 0. Answer in seven lines (read this if nothing else)

1. **PMID 43262804 is a single-author COMMENTARY** (Marx C., Ilmenau; *Transl Oncol* 76:103190, online **2026-12-31**), not primary data. It reports **no experiment of its own.** **Its primary source is PMID 42314514** — Gloege HF et al., *Transl Oncol* 71:102866, online 2026-06-18, doi `10.1016/j.tranon.2026.102866`, **PMC13311142**, read in **full text** tonight. The two papers are **one line of evidence read twice**, and the commentary's author is not on the primary's author list.
2. **Three of the commentary's load-bearing framings are NOT in the primary paper** (string search of the full text, 0 hits each): "*tumor-initiating or cancer stem cell*", "*non-genotoxic*", "*maintenance or bridge*". What the primary actually says is narrower: **"All tumors progressed after the combination treatment ended"** in subcutaneous xenografts after a 15- or 42-day course.
3. **The G0/G1 trap IS the alkylator hazard, measured in the primary's own data.** Its RNA-seq (`GSE279738`, already on disk from Sim 61) shows the **combination arm drives the Hallmark E2F-module down −1.23 / −1.58 / −1.67 log2 (A673 / EW8 / TC32) — deeper than ribociclib alone in 3 of 3 lines** (−1.03 / −0.80 / −1.49), and **copanlisib alone also lowers it in 2 of 3 lines** (−1.05 / −1.37; A673 +0.11). **BLUNT — HAZARD, 0.30, unchanged:** the substrate loss is measured; the module-fall → alkylator-kill link is still inference. **The paper tested no alkylator and no etoposide:** its 28-compound library contains gemcitabine, vincristine, irinotecan/SN-38 and doxorubicin as its only cytotoxics.
4. **Concentration mismatch, both drugs:** the in-vitro work used each drug's 48-h IC50 — **ribociclib 15 µM ≈ 3.6× mean steady-state human Cmax (total) and ≈ 12× the free-fraction Cmax**; **copanlisib 0.5 µM ≈ 3.3× free Cmax** (the paper also prints the copanlisib IC50 as **0.5 nmol/L** in one place — an internal 1,000× contradiction it does not resolve).
5. **Copanlisib regulatory status (verified live, Federal Register API, 2027-01-02):** FDA approval of NDA 209936 **withdrawn, effective 2024-03-18** (89 FR 19327, Bayer's voluntary request, because the required confirmatory trial **did not verify clinical benefit** in follicular lymphoma). **EMA: no marketing authorisation has ever existed** — Bayer withdrew its application (MZL) on 2021-12-20. **FDA and EMA differ** (approved-then-withdrawn vs never-authorised).
6. **Both `[VERIFY]` tags were worked:** **tazemetostat EMA — CLOSED at the surface level** (zero of 2,778 records in EMA's own medicines dataset, timestamp 2027-01-01T18:01:49Z, positive control passes); **gnomAD release pin — NOT closed, and worse than unpinned:** the three LOEUF values **reproduce from the gnomAD browser API (GRCh38) but match neither the v4.0 nor the v4.1 downloadable constraint files** (§5.2).
7. **Phenotype lens for the headline:** CDK4/6i + PI3Ki combination → **BLUNT — HAZARD (0.30)**, hazard as the headline; the copanlisib component alone → **`UNEXAMINED`** for the alkylator response (not `UNTOUCHED`); the commentary's framing is a sequencing concept and is **not** turned into any individual-level statement.

---

## 1. JOB 1 — What PMID 43262804 is, and the primary behind it

### 1.1 Identification (re-fetched tonight; see §9 for the re-fetched / carried ledger)

| | Commentary | Primary |
|---|---|---|
| PMID | **43262804** | **42314514** |
| Title | *Cooperative suppression of the CDK4/6 and PI3K pathways provides a novel therapeutic approach for Ewing sarcoma* | *Combined inhibition of CDK4/6 and PI3K pathways exhibit highly synergistic activity and translational potential in Ewing sarcoma* |
| Authors | **Marx C** (sole author; Ilmenau Univ. of Technology) | **Gloege HF**, De Los Santos MAIC, … Hall MD (NCATS), Blandin A-F, **Crompton BD** (Dana-Farber / Boston Children's, NCATS; 18 authors) |
| Journal / date | *Transl Oncol* 76:103190, online 2026-12-31 | *Transl Oncol* 71:102866, online 2026-06-18 (issue Sep 2026) |
| DOI / PMC | `10.1016/j.tranon.2026.103190` / none | `10.1016/j.tranon.2026.102866` / **PMC13311142** |
| What it is | **Commentary** — "Gloege et al. [1] conducted a high-throughput screen…". No methods, no data. | **Primary**: 28-compound / 180-combination screen, RPPA + western + bulk RNA-seq, flow, two s.c. xenograft models |
| Read as | abstract (NCBI) | **full text (PMC13311142)** |

**How the link was established, and what was NOT read.** The commentary's own reference [1] was **not read** — the commentary has no PMC copy, and Europe PMC returned `hitCount: 0` for its reference list, which is **a failed lookup, not a finding**. The identification therefore rests on **content match, not on the reference list**: first-named author (Gloege, "et al."), the copanlisib + ribociclib pair, the "high-throughput screen", the same journal, the same disease, and the commentary's mechanism sentences mapping onto the primary's text. I rate the identification **0.97**, not 1.0, for exactly that reason. `GSE279738`'s own `!Series_pubmed_id = 42314514` (on-disk SOFT copy, last update Aug 31 2026) and its contributor list (Gloege, De Los Santos, … Crompton) corroborate it from a third direction.

### 1.2 Commentary claim vs what the primary measured

| Commentary says | What the primary's full text actually says / measured | Verdict |
|---|---|---|
| "high-throughput screen… highly cytotoxic synergy between copanlisib and ribociclib" | 28 agents (24 named in the methods' first list + palbociclib, SN-38, doxorubicin, GSK-461364A = **28**); 180 kinase-inhibitor × {cell-cycle, chemotherapy, ATR} combinations, **two lines (A673, TC32), 72 h, CellTiter-Glo, 10×10 matrices, excess-over-HSA ranking**; copanlisib + ribociclib "most robust synergy" then retested in **five** lines at 48/72 h with **CI < 0.7** = synergy and Excess-over-Bliss | **Supported.** "Cytotoxic" is the commentary's word: ribociclib alone had "minimal effect on viability"; the synergy is **copanlisib-driven apoptosis enhanced by ribociclib** |
| "ribociclib traps ES cells at G0/G1, **which amplifies** copanlisib's suppression of mTOR effectors and blunts critical mitotic genes" | Ribociclib → G0/G1 arrest at 48 h (flow). RPPA: combination loses S6 protein; PLK1, Aurora A, CDK1–cyclin B1 fall. GSEA: combination anticorrelated with G2M-checkpoint signatures. **Causal claim is hedged in the source: "These data *suggest* that the G0/G1 arrest… promotes a more complete suppression of the mTOR survival pathway"** — no arrest-independent control (e.g. a non-CDK4/6 route to G1 arrest) was run | **Correlative in the primary; stated as established in the commentary.** Also: the primary reports **ribociclib did NOT suppress S6/4EBP1 phosphorylation** (contrast with abemaciclib in breast cells, its ref [50]); BIM/PUMA did **not** differ between combination and copanlisib alone ("data not shown") — **the apoptosis mechanism is unidentified** |
| "froze tumor progression and extended survival in vivo" | **TC32** s.c. in NSG: 15-day cohort and **42-day survival cohort** (10/arm); only **one** combination mouse progressed *during* therapy; survival significantly longer vs vehicle and single agents. **A673** validation: combination vs vehicle only (no single-agent arms), 15 days, survival extended. **Six mice across arms were censored** (gavage trauma or >10% weight loss); the paper says daily oral gavage prevented treatment beyond ~two months | **Supported as stated for s.c. xenografts, two lines, both Ewing, both immunodeficient hosts.** `Preclinical-Animal` |
| "**rapid post-treatment rebound** indicates… does not fully eliminate residual tumor-initiating or cancer stem cell populations" | Primary: **"All tumors progressed after the combination treatment ended."** The words *stem*, *tumor-initiating*, *persister*, *residual* do **not** occur in the full text (0 hits). **Stem-cell / initiating-cell populations were not measured.** | **The commentary's inference, not a finding of the primary.** Regrowth after a cytostatic-dominant regimen is also explained by **non-stem surviving bulk cells** |
| "**non-genotoxic** concept for a **maintenance or bridge** therapy" | "genotoxic", "maintenance", "bridge", "alkylat*", "ifosfamide", "sequen*" — **0 hits** in the primary. The primary frames it as "relapsed or refractory Ewing sarcoma" and "immediately applied to a clinical trial" | **The commentary's own framing**, reported here as literature and not adopted |

### 1.3 Internal inconsistencies I found in the primary (quantity-bearing ones only)

1. **Copanlisib IC50 is printed as `0.5 µmol/L` (RPPA section) and `0.5 nmol/L` (flow section)** — the same experiment class, a **1,000× unit conflict**, unresolved in the text I read. Ribociclib is `15 µmol/L` in both. Every concentration-mismatch number for copanlisib below is therefore **conditional on the µM reading**, which is the one consistent with the drug being active in cells at all; this is **`[VERIFY]` against the supplementary single-agent curves (Supplemental Table 1), which I did not read.**
2. Tolerability cohort: Methods say **5 male mice** × 5 days; the Fig. 4A legend says vehicle **n = 3** and combination **n = 3**.
3. Fig. 4 legend and text use "second efficacy cohort, enrolment 300–500 mm³" for panels H–K while Methods give 100–200 mm³ for the survival cohort. Not load-bearing here; recorded.

### 1.4 What the screen did and did not test against chemotherapy (load-bearing for the phenotype lens)

The **complete** 28-compound library is enumerated in the Methods. Its cytotoxics are **gemcitabine, vincristine, irinotecan (SN-38), doxorubicin** — **no ifosfamide, no cyclophosphamide or activated metabolite, no etoposide, no temozolomide.** The design crossed each mTOR-pathway kinase inhibitor against {cell-cycle inhibitors, chemotherapy, ATR inhibitor}: so **copanlisib × doxorubicin / vincristine / irinotecan / gemcitabine pairs were screened and their matrices exist in the Supplement (Tables 2–3), which I did not read** — and **ribociclib × cytotoxic was NOT a screened pair** (both sit on the non-kinase-inhibitor side). **Consequence: the paper offers zero direct data on CDK4/6i × the alkylator this phenotype responded to, and the PI3Ki × cytotoxic data that do exist are unread.** → `UNEXAMINED`, not `UNTOUCHED`.

---

## 2. What is already on disk (the cross-link nobody engineered) — Sim 61 holds the primary paper's RNA-seq

**Read first, before any network call** (`sims/61-arrest-confound-separability/`): Sim 61 used `GSE279738` (RSEM TPM, `GSE279738_RAW.tar`, sha256 `d2ec2521…d931b2`, matches its MANIFEST) as its **ribociclib arrest arm** and reported the **copanlisib single-agent arms as "descriptive only — not an arrest arm"**. The series is the **primary paper's own dataset**: title "*A novel combination of CDK4/6 and PI3K inhibitors exhibits highly synergistic activity…*", `Series_pubmed_id = 42314514`, four arms per line — **DMSO / Ribociclib / Copanlisib / Combination** — 2–3 replicates, three lines (A673 n = 2/arm; EW8, TC32 n = 3/arm), each treated **at the 48-h IC50 of each agent** (not exposure-matched across lines).

**What Sim 61 holds and reports (carried from its `RESULTS.md`, corroborated below):**

| Arm (E2F-module Δ, log2, Hallmark E2F_TARGETS minus 14-gene EXCL, `E1` log2(TPM+1)) | A673 | EW8 | TC32 |
|---|---|---|---|
| Ribociclib | −1.031 | −0.800 | −1.487 |
| Copanlisib (Sim 61: "descriptive only") | **+0.112** | −1.047 | −1.375 |

**What Sim 61 did NOT use:** the **Combination** arm (its regex matches `Combo`; no contrast was built). Its `G0b` failure also silently excluded the copanlisib arm from pooling (Night 22 §4.2).

### 2.1 Scratch descriptive read of the Combination arm (NOT a sim; no number claimed; nothing written under `sims/`)

Declared **before** the Combination files were read, estimator / module / floor **copied unchanged from Sim 61** (ADR-0030): `x = log2(TPM+1)`; Δ = mean(treated) − mean(DMSO) per line; module = Hallmark `E2F_TARGETS` (h.all.v2023.2.Hs) minus the same 14 EXCL genes; detection floor mean linear TPM ≥ 1.0; modDelta = median over passing module genes (186–187 of ~190 pass in every arm). **Reproduction gate run first and passed: all six Sim 61 Ribo/Copan values reproduced to ±0.005** (so the Combination numbers are not void). Script in Appendix A.

| E2F-module Δ (log2) | A673 (n 2/2) | EW8 (n 3/3) | TC32 (n 3/3) |
|---|---|---|---|
| Ribociclib | −1.031 | −0.800 | −1.487 |
| Copanlisib | +0.112 | −1.047 | −1.375 |
| **Combination** | **−1.233** | **−1.576** | **−1.670** |
| Combination − min(single agent) | −0.202 | −0.529 | −0.183 |

**What this supports.** (a) **The combination is the deepest substrate-loss arm in 3 of 3 lines** — by 0.18–0.53 log2 beyond the better single agent. (b) **The PI3K inhibitor is not a passive partner:** copanlisib alone lowers the E2F module by ≥ 1 log2 in 2 of 3 lines, so the hazard attaches to the **combination as a whole and to the copanlisib component in EW8/TC32**, not to ribociclib only. (c) **A673 copanlisib (+0.112) is a natural within-paper contrast:** a copanlisib-treated arm with no module fall (whether that line's PI3K pathway readouts fell I did not read; the RPPA tables are in the unread Supplement).

**What it does NOT support.** It is **transcript abundance of a module at 48 h at IC50 exposure in three Ewing lines** — one estimator, two to three replicates, no sensitivity rerun at alternative floors, **no alkylator in any arm.** It measures **substrate loss, not kill**; it cannot move the module-fall → alkylator-kill link, which stays inference (`CASE-BASELINE.md` §4 states the alkylator CR needs cycling cells; the documented blunting precedents are **anthracycline/taxane in TNBC, not alkylators**, per Night 22 V3). It says nothing about the CIC branch (`n = 0`). **I did not re-cut any gate; this is a descriptive arm read, not a verdict** — the lead may wish to register it as an arm of Sim 62 with ADR-0040 criteria (FH-A below is the design).

---

## 3. Concentration, route and tissue mismatches (my discipline's core job)

**Reading rules.** "Total" = plasma total drug; "free" = total × (1 − in-vitro plasma protein binding) from the label; human numbers are from the **FDA labels read live tonight** and are **adult** label exposures (copanlisib pediatric model below). Conversions use free-base MW I carried (ribociclib 434.5; copanlisib 480.5) — **salt-vs-base for the copanlisib label figure is `[VERIFY]`, worth ≤ ~15% and not conclusion-changing.** No dose is given or implied; these are exposures reported by labels.

| Quantity | In vitro / mouse (primary, PMC13311142) | Human (label, live) | Ratio, my arithmetic | Species · route · endpoint |
|---|---|---|---|---|
| **Ribociclib** | **15 µM** = IC50 at 48 h, used for RPPA / RNA-seq / flow (≈ 6.5 µg/mL) | steady-state **Cmax 1,820 ng/mL (CV 62%)**, AUC₂₄ 23,800 ng·h/mL; protein binding **~70%**; Vss/F 1,090 L; CYP3A4 metabolism (Kisqali label NDA 209092, eff. 2026-07-01, openFDA label API) | **≈ 3.6× mean total Cmax; ≈ 12× free Cmax (~1.26 µM); ≈ 22× the 24-h mean free conc (~0.68 µM)** | in-vitro Ewing cell lines, 48 h continuous, CellTiter-Glo / flow / RNA-seq vs **human oral adult breast-cancer label PK** |
| **Copanlisib** | **0.5 µM** (RPPA text) — **or 0.5 nmol/L** (flow text); 48-h IC50 | Cmax **463 ng/mL (range 105–1,670)** and AUC₀₋₂₅ₕ 1,570 ng·h/mL at the labelled dose; protein binding **84.2%** (albumin); t½ 39.1 h; blood:plasma 1.7; Vd 871 L (Aliqopa label 209936 s012, 2023-09-07) | 0.5 µM ≈ 240 ng/mL ≈ **0.5× total Cmax, ≈ 3.3× free Cmax (~0.15 µM), ≈ 24× the 25-h mean free conc (~0.02 µM)** | in-vitro 48 h continuous vs **human IV** short infusion, with a long-tailed t½ |
| **Mouse** | ribociclib **75 mg/kg/day oral gavage**; copanlisib **14 mg/kg every other day, intraperitoneal** — the paper calls this the mouse MTD | — | **No mouse PK was measured in the paper** (none found in the full text); murine exposure cannot be mapped to the human numbers | NSG, s.c. TC32 / A673, 15–42 d |

**Findings.**
1. **Ribociclib is the clearer mismatch:** the synergy and the arrest biology were characterised at an exposure roughly an order of magnitude above human free Cmax. The screen itself (10×10 matrices at lower concentrations) **contains the information to ask whether synergy persists at reachable free exposure — I did not read those matrices** (Supplement). This is the basis of FH-B.
2. **Copanlisib's mismatch is route- and schedule-shaped, not only magnitude-shaped:** human exposure is a short IV peak (0.5× the in-vitro total) followed by a long low tail; the in-vitro arm is a **48-h continuous** hold at the IC50. Continuous-vs-pulsed is **untested** in the paper.
3. **Route:** the mouse used **intraperitoneal** copanlisib (the clinical route is intravenous). IP delivers a first-pass hepatic component IV does not; the paper does not discuss it.
4. **Tissue distribution to a mesenchymal / round-cell tumour: NOT ESTABLISHED for either drug.** No tumour-tissue concentration of ribociclib or copanlisib in Ewing or any sarcoma was found. The nearest human datum is **ribociclib in recurrent high-grade glioma** (PMID **41206763**, *Neuro-Oncology* 2026, phase 0/1, n = 24, NCT03834740): *median unbound ribociclib in gadolinium-non-enhancing tumour regions exceeded the biochemical CDK4/6 IC50*, Ki-67-positive cells fell — **a CNS tumour, at the biochemical (enzyme) IC50, not the 15 µM cell IC50 — `Clinical-Trial`, not transferable to a sarcoma nodule.** For copanlisib: **PMID 37042099** (*Clin Transl Sci* 2023) is a model-informed **pediatric** dosing paper reporting adult-like plasma exposure in children with relapsed/refractory solid tumours — **plasma, not tumour.** Abstract-level both → `[VERIFY]` full text.
5. **Adult label PK is not pediatric / young-adult Ewing PK for ribociclib** (no such dataset read). Carried as an unquantified uncertainty.

**Tier for the exposure-mismatch finding:** `Preclinical-Cell` (the synergy) bounded by `Established`-grade label pharmacology (the human exposures). **Not a finding that the combination cannot work** — a statement that the published activity is characterised at concentrations the labelled human exposures do not obviously reach.

---

## 4. Phenotype lens — BLUNT / PROTECT / UNTOUCHED (three distinct states kept distinct)

`UNTOUCHED` here means **evidenced** absence of effect on the alkylator response; `UNEXAMINED` means nobody looked (this includes *a priori* expectation); `UNSUPPORTED` means a claim was tested and disproved. **No `UNTOUCHED` call is made tonight for any entry.**

| Entry | Call | Basis and bounds |
|---|---|---|
| **CDK4/6 inhibition (ribociclib), as the combination's arrest component** | ⚠ **BLUNT — HAZARD, 0.30 (carried from Night 22 V3; NOT moved)** | **Substrate loss MEASURED** (E2F module −0.80 to −1.49 log2 under ribociclib in 3 Ewing lines; 0.95 the module falls). `CASE-BASELINE.md` §4: alkylator CR requires cells in S-phase. **Link from module fall to alkylator kill = INFERENCE**; documented blunting precedents are anthracycline/taxane in TNBC, **not alkylators**. Tonight's increment is on the *substrate* half only (§2.1). `Preclinical-Cell` (measurement) / `Mechanistic` (link) |
| **Copanlisib (PI3Ki), single agent** | **`UNEXAMINED`** for the alkylator response | Two-sided a priori: a lowered E2F module in 2/3 lines argues BLUNT by the same substrate logic; PI3K-pathway inhibition impairing survival/DNA-damage signalling argues PROTECT (`[no direct citation; mechanism inferred from PI3K/AKT survival signalling and PIKK-family crosstalk]`). **The paper's own screen contains PI3Ki × doxorubicin / vincristine / irinotecan / gemcitabine matrices (unread) — the data exist; nobody in this repository has opened them** |
| **The combination** | ⚠ **BLUNT — HAZARD reported as the headline**; net **`UNEXAMINED`** for alkylators specifically | Hazard headlined because a blunting lead is reported on its hazard, not its mode. **No ifosfamide / cyclophosphamide / etoposide arm exists anywhere in the paper.** The deeper module fall in the combination (§2.1) **raises the substrate-loss magnitude, not the probability of the link** |
| **"Maintenance / bridge" framing (the commentary's)** | **Not a finding; `Theoretical`.** No call made | It is a **sequencing concept**; `SCOPE.md` §4 forbids converting it to any start/stop/delay/substitute/sequence statement for any individual, and **this file does not**. Mechanism only: an arrest-imposing, non-DNA-damaging regimen removes the S-phase substrate an S-phase-dependent alkylator needs **whenever the two exposures overlap in the same cells**; whether or when that overlap occurs in any setting is a clinical question for clinicians and is out of scope |

**Reservoir lens (`CASE-BASELINE.md` §4).** CDK4/6i + PI3Ki acts on the **cycling bulk**, the compartment chemotherapy has already cleared twice; the primary's own regrowth of *all* tumours after the course ended is **consistent with a bulk-directed cytostatic-dominant regimen** and is not evidence about the persister reservoir (which was not measured). A cytostatic regimen that raises the quiescent fraction is a *candidate route to enlarging* a slow-cycling compartment — **Theoretical**, untested, see FH-C.

**Driver lens (golden rule 9, "fusion-agnostic" is CHECKED not assumed).** All primary data are **EWSR1::FLI1-driven Ewing lines (P1)**; this case has **no confirmed fusion**. The mechanism (CDK4/6 arrest + PI3K inhibition) is fusion-agnostic *in principle*, but **driver-robustness is unmeasured on the CIC branch** (`n = 0` CRISPR; I do not write "CDK4/6i is driver-robust"). Repository-internal context, read not re-run: Sim 41 placed `CCNE1` above the Ewing maximum in all three CIC-DUX4 lines, `CDK6` at the assay floor and `RB1` lower — the direction that predicts CDK4/6i **resistance** on that branch, not merely ignorance; `L-V1-CDK-BRANCHDIFF` is **STALLED on a cohort that does not exist** (Sims 51/53) and **I did not re-run that search.**

**SOC interaction screening line (skill `sarcoma-chemo-interactions`; published pharmacology, not applied to anyone):**
`Ribociclib — chemo screening: CYP3A4: substrate — "extensive hepatic metabolism mainly via CYP3A4" (label, read live); its **own inhibitory strength on CYP3A4 was NOT read** [VERIFY] | P-gp: not screened — out of scope for this output | ROS-axis: n/a (not an antioxidant) | Other: **concentration-dependent QT prolongation** (label warning); label advises avoiding co-use with QT-prolonging drugs; myelosuppression overlap with ifosfamide/doxorubicin/etoposide is a class expectation, not read here | Citation: Kisqali label (openFDA label API, eff. 2026-07-01).`
`Copanlisib — chemo screening: CYP3A: primary metabolic route, label reduces exposure advice with strong inhibitors/inducers (Aliqopa label 209936 s012) | Other: label adverse reactions hyperglycemia, hypertension, leukopenia/neutropenia; ifosfamide-CYP3A4 activation and vincristine/etoposide-CYP3A4 clearance are the SOC axes — whether either drug changes them was NOT read [VERIFY] | Citation: Aliqopa label.` **Both lines are literature-level; neither is an assessment of any person's medications** (`SCOPE.md` §1).

---

## 5. JOB 2 — Copanlisib regulatory status (PERISHABLE — verified live 2027-01-02)

| Authority | Surface queried (and how) | Exact status read | Date read |
|---|---|---|---|
| **FDA** | **Federal Register API itself** (`federalregister.gov/api/v1/documents/2024-05619.json` + the document's raw-text URL), per the project's tazemetostat discipline — **openFDA deliberately not the authority** | Document **2024-05619**, **89 FR 19327**, Notice, 2024-03-18: *"Bayer HealthCare Pharmaceuticals Inc.; Withdrawal of Approval of New Drug Application for ALIQOPA (Copanlisib) for Injection, 60 Milligrams per Vial."* **"DATES: Approval is withdrawn as of March 18, 2024."** Reason given in the notice: NDA 209936 (approved **2017-09-14**, accelerated approval, relapsed follicular lymphoma after ≥ 2 prior therapies) — *"the required postmarketing trial did not verify the clinical benefit of copanlisib for FL"*; FDA met Bayer 2023-11-08; Bayer's voluntary request 2023-12-08, hearing waived; distribution without an approved application "is illegal" | 2027-01-02 |
| **FDA (cross-check only)** | openFDA `drugsfda` API, `application_number:"NDA209936"`, meta `last_updated` 2026-12-29 | product ALIQOPA, **`marketing_status: Discontinued`**; last submissions are labelling supplements (latest **2023-09-07**). ⚠ **Here openFDA carries "Discontinued" and does NOT carry the words "withdrawal of approval"** — a weaker statement than the notice, so the lag lesson is confirmed in a milder form (search by `openfda.generic_name:"copanlisib"` returned **404 NOT_FOUND**, i.e. the withdrawn product is not findable by ingredient name) | 2027-01-02 |
| **EMA** | EMA medicines open-data JSON (`…/medicines-output-medicines_json-report_en.json`, 2,778 records, timestamp **2027-01-01T18:01:49Z**) **and** the Aliqopa EPAR page (`…/EPAR/aliqopa`, "last updated 10/02/2023") | `medicine_status: "Application withdrawn"`, `EMEA/H/C/004334`, Aliqopa / copanlisib dihydrochloride, **`withdrawal_of_application_date: 20/12/2021`**; page: *"Bayer AG withdrew its application for a marketing authorisation of Aliqopa for… previously treated marginal zone lymphoma (MZL)… withdrew the application on 20 December 2021."* Orphan designation EU/3/18/2064 (MZL) | 2027-01-02 |

**FDA and EMA differ, and only one authority acted on an approval:** the **FDA approved (2017) and later withdrew (2024-03-18)**; the **EU never authorised copanlisib** (application withdrawn 2021 after the first CHMP stage). **Feasibility band (`translational-feasibility-layer.md`), as of 2027-01-02: `F4` (US — approval withdrawn, not merely marketing) · `F5` (EU — never authorised); attrition `R2` (confirmatory trial failed to verify benefit — in follicular lymphoma) + `R4` (regulatory action, voluntary request).** Per ADR-0013's decoding rule, **R2 in FL is biology-silent for Ewing sarcoma**: it is not negative information about PI3K inhibition in this disease.

**Trial-side (ClinicalTrials.gov API v2, 2027-01-02):** query `intr=copanlisib, cond=sarcoma` returned **NCT03458728** (pediatric copanlisib; **TERMINATED**, last update 2023-12-04) and NCT03886649 (B-cell NHL; TERMINATED). Queries `intr=ribociclib, cond=Ewing Sarcoma` and `intr=copanlisib AND ribociclib` each returned **0 studies** — a statement about *those query strings on that day*, not about the world (ADR-0026). The commentary's own conclusion is consistent: translation "will depend on transferring it to a PI3K inhibitor that is currently available."

---

## 6. JOB 3 — the two `[VERIFY]` tags

### 6.1 Tazemetostat — EMA status: **CLOSED at the centralised-authorisation surface, with three stated residuals**

**Method.** The night-22 EMA web surface errored; tonight the **EMA medicines open-data JSON** (timestamp 2027-01-01T18:01:49Z; 2,778 records across *Authorised 1,886 · Withdrawn 437 · Application withdrawn 288 · Refused 72 · Opinion 33 · Lapsed 29 · Expired 19 · Revoked 10 · Suspended 2 · Withdrawn from rolling review 2*) was searched **as whole-record text**, case-insensitive. **`tazemetostat`: 0 records; `tazverik`: 0 records.** **Positive control passes:** `copanlisib` → 1 record (Aliqopa, *Application withdrawn*), `ribociclib` → 2 (Kisqali, *Authorised*; Etcamah, *Authorised* — blank `active_substance`, found only because the search was whole-record, not field-restricted).
**Reading.** No centralised EU marketing authorisation, refusal, withdrawn application or revocation exists for tazemetostat in EMA's own dataset. **Residuals, not closed:** (i) a *pending* application would sit in EMA's separate "under evaluation" list, not in this dataset; (ii) the orphan-designation register (COMP) is a different surface — the repository already records the orphan designation as removed from the Union Register April 2026 and "never for any sarcoma"; (iii) national authorisations are out of EMA's centralised scope. **`[VERIFY]` is reduced from "surface errored" to "(i)–(iii)".** Carried, not re-verified tonight: the FDA withdrawal facts (NDA 211723, effective 2026-06-22, doc 2026-12367, 91 FR 37120–37121) — **I did not restate tazemetostat as approved.**

### 6.2 gnomAD release pin behind FET LOEUF 0.238 / 0.127 / 0.475 — **NOT closed; the finding is that the values do not correspond to any downloadable release I could test**

| Source (read tonight) | EWSR1 | FUS | TAF15 |
|---|---|---|---|
| **gnomAD browser API, `gene.gnomad_constraint`, `reference_genome: GRCh38`** — `oe_lof_upper` (obs/exp pLoF) | **0.2377** (14 / 92.07) | **0.1271** (5 / 82.70) | **0.4747** (37 / 102.55) |
| → rounds to the carried values | **0.238 ✓** | **0.127 ✓** | **0.475 ✓** |
| gnomAD **v4.1** `constraint_metrics.tsv`, MANE-select / canonical (ETag `14df4b2a…`, gen. 1713398672300555, 95,546,041 B, last-modified 2024-04-18) | 0.249 (14 / 88.04) | 0.104 (3 / 74.81) | 0.440 (34 / 102.81) |
| gnomAD **v4.0** `constraint_metrics.tsv`, MANE-select (ETag `612f3899…`, gen. 1699401636986163, 85,888,818 B, last-modified 2023-11-08) | 0.249 (14 / 87.95) | 0.104 (3 / 74.74) | 0.441 (34 / 102.72) |
| API, `GRCh37` (→ v2.1.1-lineage) | 0.218 (4 / 42.03) | 0.237 (4 / 38.63) | 0.398 (11 / 45.72) |

**Reading.** The V3 night-22 values **reproduce exactly from the live API on GRCh38** — so they were read correctly — **but the API's per-gene constraint object carries no version string, and its counts (FUS obs 5, TAF15 obs 37) match neither the v4.0 nor the v4.1 published per-transcript files** (which agree with each other to within 0.001). I could not determine which release the API field is computed from. **What does NOT change:** every source tested gives **LOEUF < 0.5 for all three genes** (strong LoF depletion) — the qualitative claim in `L-V3-FET-TOLERABILITY` survives in **4 of 4 readings**. **What DOES change, and nobody had noticed:** the **ordering** "FUS (most constrained) < EWSR1 < TAF15" holds in v4.0, v4.1 and the GRCh38 API but is **reversed for FUS vs EWSR1 in the GRCh37 / v2.1.1 lineage** (EWSR1 0.218 < FUS 0.237), so any sentence that leans on *"FUS is the most constrained"* is **release-dependent** (Night-22 `clinical-experimental.md` line 150 leans on it). **Pin status: the values should be cited as "gnomAD browser API, GRCh38, read 2027-01-02, release unversioned by the API"; do not write "v4.1" or "v4.0".** ADR-0027 posture: no sha256 is claimed for the API; the two downloaded files carry served-object fingerprints (ETag / generation / size) above.

---

## 7. Forward Hypotheses

> Both designs are **in-vitro / in-silico, disease-level** mechanism tests. Exposure-*order* arms in FH-A exist **only to separate mechanism (is substrate loss the cause?)** and carry **no implication for any person's schedule** (`SCOPE.md` §§3–4).

### [Forward Hypothesis] FH-A — the arrest component blunts an **activated** oxazaphosphorine in Ewing lines, and the effect is **arrest-mediated, not PI3K-mediated** · tier `Theoretical` (`Mechanistic` basis)
- **Statement.** In the three lines of `GSE279738`, co-exposure with ribociclib (matched to each line's 48-h IC50, as in the primary) **shifts the IC50 of an activated ifosfamide metabolite (4-hydroperoxy-ifosfamide, which removes the CYP-activation confound) upward, by an amount that tracks each line's measured E2F-module fall (§2.1)**; copanlisib alone does **not** shift it in **A673** (module Δ +0.112) but does in **EW8/TC32** (−1.05 / −1.37) — i.e. the shift follows the **module fall, not the PI3K route**.
- **Mechanistic basis.** Activated oxazaphosphorine adducts require replication to convert to lethal lesions (`CASE-BASELINE.md` §4); a G0/G1 arrest removes S-phase cells; copanlisib's module fall in EW8/TC32 is a measured, arrest-independent-of-ribociclib route to the same substrate loss.
- **Design.** A673, EW8, TC32; arms {DMSO, ribociclib, copanlisib, combination} × 6-point activated-ifosfamide dose-response, 72 h; readout **fractional kill normalised to each non-alkylator arm** (so that cytostasis is not read as kill), confirmed by annexin V / cleaved caspase-3; an **EdU-incorporation** readout per arm to put a measured S-phase fraction beside each kill curve; in-vitro **order arms** (drug-then-alkylator vs co-exposure) solely to test whether substrate loss is the cause.
- **Falsifier — criterion K-A1 (per-line, evaluated separately for each of the 3 lines; no pooling across lines):** hazard **supported** in a line if the activated-ifosfamide **IC50 fold-shift in the ribociclib arm vs alkylator alone is ≥ 1.5** (quantity: fold-change in IC50 of normalised fractional kill). **Hazard refuted for that line** if the fold-shift is **< 1.2 with replicate CV ≤ 15%**; between 1.2 and 1.5 is **indeterminate**.
- **Confounder K-A1 must survive:** ribociclib's cytostasis lowers the CellTiter-Glo / cell-number baseline independent of death, inflating apparent potentiation *or* hiding it. **Pre-committed verdict:** if the fold-shift is < 1.2 on the normalised readout **but** the un-normalised readout shows ≥ 1.5, the line reads **"not closed"** (readout-dependent), never "refuted".
- **Falsifier — criterion K-A2 (separate; the arrest-attribution claim):** the **Spearman correlation across the 3 lines × 3 arms (9 points) between EdU-negative fraction and IC50 fold-shift is ≥ +0.7**. The non-firing verdict pre-commits to **"attribution not closed"** (n = 9 points from 3 lines cannot exclude a PI3K-route effect), **not** "established as non-arrest".
- **Why untested:** the published screen had no oxazaphosphorine arm (§1.4); Sim 61 used only the single-agent arms of this dataset.

### [Forward Hypothesis] FH-B — the synergy is **not expressed at reachable free exposure** · tier `Theoretical` (`Preclinical-Cell` basis)
- **Statement.** Re-reading the paper's own **10×10 NCATS matrices** (A673, TC32; 72 h), the **Excess-over-Bliss in the matrix region with ribociclib ≤ the human free Cmax (~1.3 µM) and copanlisib ≤ its human free Cmax (~0.15 µM)** is **near zero**, i.e. the headline synergy lives in the concentration region the labels do not reach.
- **Mechanistic basis.** Synergy arises from the arrest-amplified-mTOR-suppression model (§1.2), which depends on depth of arrest; depth of CDK4/6 arrest is concentration-dependent.
- **Design.** A data re-analysis plus, if warranted, a re-run at the reachable region (free concentration in 10% FBS medium ≈ nominal, so the free-based bound is applied to nominal as an approximation — stated). **No new dataset is invented; the matrices are in the paper's Supplement (not read tonight).**
- **Falsifier K-B1 (per line, A673 and TC32 separately):** the hypothesis is **refuted** if the **mean Excess-over-Bliss in the reachable-free region is ≥ 0.15 (15 percentage points of fractional inhibition)** — an **expressed-synergy** bar, not a background floor — **and CI < 0.7** in that region's central cell.
- **Confounder it must survive:** continuous 72-h exposure vs a **pulsed** in-vivo exposure (copanlisib t½ 39 h but a short high peak; §3) — a continuous-exposure synergy at reachable concentrations would overstate pulsed activity. **Pre-committed verdict:** if K-B1 fires, the result reads **"synergy present at reachable free concentration under continuous exposure; pulsed exposure UNEXAMINED"** — never "reachable in vivo".

### [Forward Hypothesis] FH-C — a cytostatic-dominant combination **enlarges a slow-cycling compartment** · tier `Theoretical`, flagged for a possible supplementary team (persister biology; not a fifth vector)
- **Statement.** Following drug washout, cells from the combination arm are **enriched for a Ki-67-negative / p27-high quiescent fraction** and re-enter the cycle slowly, the same cell state `CASE-BASELINE.md` §4 names as the relapse-seeding reservoir.
- **Design.** Same three lines; 48-h combination at IC50, washout, time-resolved EdU / Ki-67 / p27 and clonogenic recovery vs DMSO and single agents.
- **Falsifier K-C1:** refuted if the **Ki-67-negative fraction 7 days post-washout exceeds the DMSO arm by < 5 percentage points** (quantity: absolute difference in Ki-67⁻ fraction). **Confounder:** residual drug retention in cells/medium after washout (ribociclib is lysosomally sequestered in some cells — `[no direct citation; recalled, not fetched]`) imitates persistence; **pre-committed verdict:** a non-firing result with undocumented washout adequacy reads **"not closed"**.

---

## 8. What I Could Not Establish (and the red-team pass)

1. **The commentary's reference [1]** — not read; Europe PMC returned 0 references (failed lookup). Identification rests on content match (0.97).
2. **The primary's supplementary tables** — single-agent IC50 curves (**which copanlisib unit is right**), PI3Ki × doxorubicin / vincristine / irinotecan / gemcitabine matrices, RPPA tables, Supplemental Tables 6–8 (tumour data, censoring). **Not read.** These bear directly on the hazard call.
3. **Whether the copanlisib arm's E2F fall is an arrest or a transcriptional-programme effect** — not separable here; the same confound Sim 61 found for WEE1 applies (arrest vs direct effect).
4. **Any tumour-tissue concentration of either drug in a sarcoma**; any ribociclib PK in pediatric/young-adult Ewing patients.
5. **Any alkylator (ifosfamide/cyclophosphamide) × ribociclib or × copanlisib datum in any tumour** — none found in the paper; I ran no literature sweep beyond the PK queries above, so **"none exists" is a claim about this session's search, not about the world.**
6. **Whether gnomAD's API `gnomad_constraint` corresponds to any named release** (§6.2).
7. **CIC-branch behaviour of the combination** — `n = 0`; unmeasured.
8. **Copanlisib label MW basis (salt vs base)** `[VERIFY]`; ribociclib CYP3A4-inhibition strength `[VERIFY]`.

**Red-team pass (ADR-0017, one pass).** *Load-bearing assumption:* that the E2F-module median is a valid proxy for S-phase substrate at the IC50 exposure — if wrong, §2.1's "deepest arm" reading weakens (it is a transcript-level read of 2–3 replicates). *Disconfirmation searched for:* I looked for evidence **against** the hazard and found it in the paper itself — **copanlisib-alone EW8/TC32 drops the module as much as ribociclib yet the paper calls copanlisib the apoptosis driver**, so module fall and kill are **not** tightly coupled there, which **cuts against treating module fall as a kill-blunting proxy** (it may mark programme change, not lost S-phase). That is why the link stays at 0.30 and not higher. *Alternative outside my lane:* the response phenotype may be set by SLFN11/repair state (`CASE-BASELINE.md` §4), making arrest irrelevant to alkylator kill — an `L-V3` matter. *Flip test:* if substrate loss does not blunt alkylation, the hazard collapses to "no net effect" but **the concentration mismatch (§3) survives untouched**; the hazard entry is therefore **assumption-contingent**, the mismatch is not. *Steer audit:* the brief framed the G0/G1 trap as "the hazard, measured"; I **tested** that and it holds for the *substrate*, not for the *kill*.

**Research-models statement.** `scripts/research_models.py` was **NOT used**; all identifiers were obtained by direct fetch (`pubmed_fetch.py`, the PubMed MCP, registries), so it bought nothing and no entailment score is in play.

---

## 9. Identifier ledger — RE-FETCHED this session vs CARRIED

**Re-fetched 2027-01-02 (read from the primary surface):** PMID **43262804** (NCBI record, abstract, authors) · PMID **42314514** (NCBI record + **full text via PMC13311142**) · DOIs `10.1016/j.tranon.2026.103190` / `…102866` **as returned by NCBI (not resolved through doi.org)** · FR doc **2024-05619** / **89 FR 19327** / NDA **209936** (Federal Register API + raw text) · openFDA `drugsfda` NDA209936 · EMA `EMEA/H/C/004334` (open-data JSON + EPAR page) · **NCT03458728**, **NCT03886649** (status via ClinicalTrials.gov API) · PMID **41206763**, **37042099** (abstracts, `pubmed_fetch.py`) · Kisqali label NDA **209092** (openFDA label API, eff. 2026-07-01) · Aliqopa label 209936 s012 (FDA PDF) · gnomAD API + v4.0 + v4.1 constraint files · EMA medicines JSON (tazemetostat / copanlisib / ribociclib searches) · Europe PMC record for 43262804.
**Read from disk (on-disk copy, not re-fetched tonight):** `GSE279738` SOFT (`Series_pubmed_id`, contributors, arms) and the RAW tar (sha256 `d2ec2521…` verified equal to Sim 61's MANIFEST) · Sim 61 `RESULTS.md` / `sim61_arrest.py`.
**CARRIED from the lead's brief / repository and NOT re-verified:** tazemetostat FDA withdrawal (NDA 211723, 2026-06-22, doc 2026-12367, 91 FR 37120–37121) · the E2F-module "−0.80 to −1.65 / 0.95 / 0.30" figures (partly **re-derived**: per-line ribociclib values reproduced) · D1/D4/D1+D2 posteriors · `L-V1-CDK-BRANCHDIFF` STALLED (Sims 51/53) · Sim 41 CIC-branch expression facts · `NCT06820957` TERMINATED (not queried) · the ADR-0013 R-taxonomy and F-band definitions.
**Caveat the lead asked me to keep:** "no identifier fabricated" here means **each identifier resolved to the record described**; **the full text was read only for PMC13311142**. Everything else is abstract- or label-level.

**Grounding.** `scripts/openmed_ner.py --team v1-bioavailability` (prose-separated sentences, not a newline/space list) → **exit 0**, 20 rows, models `pharma_detection_superclinical` + `chemical_detection_pubmed`, **no merged spans**: Copanlisib 0.942/0.948, Ribociclib 0.938/0.942, Tazemetostat 0.944/0.941, Ifosfamide 0.952/0.943, doxorubicin 0.939/0.939, etoposide 0.945/0.943, vincristine 0.948/0.937, cyclophosphamide 0.954/0.947 (all `CHEM`). **Coverage gap: these two models are chemical-only — genes (EWSR1, RB1, E2F, PLK1, …) and diseases were not typed, so gene grounding is NOT RUN for this team.** Grounding is not fact-checking and not tiering.

---

## 10. Proposed ready-to-paste rows (I do not edit the registers; the lead applies these)

**`simulation-output/findings-ranking.md`** (columns: Finding | Source | Evidence tier | Confidence | Feasibility | Note):

| **The G0/G1 arrest in the CDK4/6i + PI3Ki (ribociclib + copanlisib) Ewing paper is the alkylator-blunting substrate loss, measured in the paper's own RNA-seq: combination E2F-module Δ −1.233 / −1.576 / −1.670 log2 (A673 / EW8 / TC32), deeper than either single agent in 3/3 lines; copanlisib alone also falls in 2/3 (−1.047 / −1.375; A673 +0.112)** | PMID **42314514** (primary, PMC13311142); `GSE279738`; night-23 V1 scratch read (descriptive, **not a sim**), reproduction gate vs Sim 61 passed ±0.005 | `Preclinical-Cell` (measurement) / `Mechanistic` (link to alkylator kill — inference) | **0.95** module falls (carried); **0.30 BLUNT — HAZARD (unchanged)** that it blunts alkylator kill; Ewing P1 only, CIC branch `n = 0` | **F4 (US, copanlisib) · F5 (EU) · ribociclib F1 breast-only / F3 here** · R2 + R4 (copanlisib) | ⚠ **No alkylator or etoposide arm exists in the paper (28-compound library: gemcitabine, vincristine, irinotecan/SN-38, doxorubicin only).** The copanlisib component is `UNEXAMINED`, not `UNTOUCHED`; the paper's PI3Ki × doxorubicin/vincristine/irinotecan/gemcitabine matrices exist and are **unread**. One paper, one lab, Ewing only. |
| **PMID 43262804 is a single-author COMMENTARY on PMID 42314514; its "tumor-initiating/cancer-stem-cell", "non-genotoxic" and "maintenance or bridge" framings are NOT in the primary's full text (0 hits each)** | PMID 43262804; PMID 42314514 full text read 2027-01-02 | `Theoretical` (commentary framing) | High (0.97 identification; reference [1] not read) | n/a | Do not cite the commentary as evidence; cite the primary. **"Maintenance or bridge" is a sequencing concept — reported as literature only (`SCOPE.md` §4).** |
| **Concentration mismatch: the primary's mechanistic work used ribociclib 15 µM (≈ 3.6× human total Cmax, ≈ 12× free Cmax) and copanlisib 0.5 µM (≈ 3.3× free Cmax), continuous 48 h; the paper prints the copanlisib IC50 as both 0.5 µM and 0.5 nmol/L** | PMC13311142; Kisqali label NDA 209092; Aliqopa label 209936 s012 | `Preclinical-Cell` bounded by `Established` label PK | Medium (arithmetic from label figures; copanlisib salt/base `[VERIFY]`) | F4 / F1-breast | No mouse PK in the paper; mouse copanlisib was **IP**, clinical route IV. FH-B would test whether synergy survives at reachable free exposure. |
| **Copanlisib regulatory status (PERISHABLE): FDA approval of NDA 209936 WITHDRAWN effective 2024-03-18 (89 FR 19327, Federal Register API, read 2027-01-02); EMA — never authorised, application withdrawn 2021-12-20 (EMEA/H/C/004334)** | Federal Register API; EMA medicines JSON 2027-01-01T18:01:49Z | `Established` (regulatory record) | High | **F4 (US) / F5 (EU)**, R2 + R4 | openFDA shows only `Discontinued` and is not findable by ingredient name — Federal Register is the authority. |
| **Tazemetostat EMA: zero of 2,778 records in EMA's own medicines dataset; positive control passes** | EMA open-data JSON, 2027-01-01T18:01:49Z | `Established` (regulatory record, negative) | High for the centralised dataset; residuals (pending application, orphan register, national) stated | F5-EU (unchanged) | Closes the night-22 "surface errored" `[VERIFY]` at the dataset level only. |
| **gnomAD FET LOEUF (0.238 / 0.127 / 0.475) reproduce from the browser API (GRCh38) but match neither v4.0 (0.249 / 0.104 / 0.441) nor v4.1 (0.249 / 0.104 / 0.440); FUS-most-constrained ordering reverses in the GRCh37 lineage** | gnomAD API + downloadable constraint files (ETag/generation fingerprints in §6.2) | `Mechanistic` (population-genetic constraint) | Qualitative "all three LOEUF < 0.5": 4/4 sources. Ordering: release-dependent | n/a | Cite as "API, GRCh38, unversioned, 2027-01-02"; do **not** write "v4.1". |

**`simulation-output/leads-register.md`** (columns: Lead | Claim | Night | Confidence + basis | Tier | Independent of prior night? | Kill criterion | Status):

| **`L-V1-CDK-PI3K-ARREST-HAZARD`** | **The CDK4/6i + PI3Ki combination imposes the deepest measured E2F-module loss of any arm in the primary's data and no alkylator arm exists, so the published "non-genotoxic maintenance/bridge" concept is the alkylator-blunting hazard described approvingly** | **23** (2027-01-02) | **0.30** that it blunts alkylator kill (carried; **link = inference**); substrate loss measured in 3/3 lines. Basis: PMID 42314514 + `GSE279738` | `Preclinical-Cell` / `Mechanistic` | **No** — it **re-reads Sim 61's own dataset and converges with Night 22's V3 HAZARD call; it is the same evidence, not a second independent night** (so it does not add an independent night toward `OWNER-READY`) | **FH-A K-A1:** per-line activated-ifosfamide IC50 fold-shift **≥ 1.5** supports, **< 1.2 with CV ≤ 15%** refutes for that line; confounder = cytostasis in the viability readout; non-firing reads "not closed" | `OPEN` — **not** an owner-facing lead; negative-result/design-constraint character |

---

## Appendix A — scratch script (run from `/tmp`, not in the repository; reproduction gate first)

```python
# SCRATCH, NOT A SIM. Declarations fixed before any Combo file was read (copied from sims/61 sim61_arrest.py):
# E1: x = log2(TPM+1), pseudocount 1.0; delta = mean(treated) - mean(DMSO) per line
# MOD = Hallmark E2F_TARGETS (h.all.v2023.2.Hs) minus EXCL(14 genes); floor: mean linear TPM >= 1.0 over (treated, DMSO)
# Reproduction gate: Ribo/Copan must match Sim 61 to +/-0.005 before Combo is read. Descriptive only.
EXCL=set("WEE1 PKMYT1 CDK1 CDK2 CCNE1 CCNE2 CDC25A CDC25B CDC25C CHEK1 ATR CDKN1A POLE POLE2".split())
# ...reads GSE279738/rsem/*.genes.results.gz, groups TPM by gene_id, arms DMSO|Ribo|Copan|Combo per line...
# modDelta = median(delta over passing module genes)
# Output: reproduction OK for all six; Combo modDelta A673 -1.233 (n_genes 186, n 2/2),
#         EW8 -1.576 (187, 3/3), TC32 -1.670 (186, 3/3)
```

<!-- END OF FILE: v1-rate-limiting/n23/bioavailability.md -->
