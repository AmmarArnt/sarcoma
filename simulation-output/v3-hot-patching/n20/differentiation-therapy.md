# V3 Hot Patching — Differentiation Therapy Specialist — night 20 (2026-12-30, second run of the day)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or
> treatment recommendation.** `SCOPE.md` is normative: the unit of analysis is a **disease phenotype, not a
> person**. Nothing here assesses any individual's regimen, gives a dose, or tells anyone to start, stop,
> delay, substitute, sequence or time any therapy. Every BLUNT / PROTECT / UNTOUCHED call is a statement
> about **tumour-level mechanism in the phenotype**. Trial-administered doses, where they appear, are prose
> literature only.

**Role:** Differentiation Therapy Specialist, V3 (Hot Patching). **Extends, does not regenerate,**
`simulation-output/v3-hot-patching/v7/differentiation-therapy.md` and `v3-summary-v7.md` §9.3 (night 17).
**No existing artifact was edited.**
**Era:** B. **Driver:** unresolved — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs
overlapping (Sim 13). D1 is **not** reported as leading; "not CIC-DUX4" is **not** written anywhere. No P0
anchor (`CASE-BASELINE.md` §5a).

**Written INCREMENTALLY.** This header and plan were on disk before any live query ran; sections are appended
as they land and the status table is updated. A stop signal may truncate the file.

**One-line summary.** What has moved since night 17 on (1) `CONFLICT-2` (p300/CBP inhibition × retinoid
differentiation); (2) the retinoid → ALDH → oxazaphosphorine **BLUNT hazard**; (3) any new differentiation
evidence in round-cell / CIC / Ewing sarcoma; (4) live trial status; (5) whether a differentiation lever bears
on the WEE1 / G2-M axis (PMID 40760094). **Deliberately excludes:** re-running night 15's receptor test, any
DepMap/GDSC computation (Sim 52 is the lead's tonight), Sims 44/45/46/47/49, the MHC-I section (Epigenetic
specialist), dosing, and anything about any individual.

## Status table (updated as sections land)

| § | Section | Status |
|---|---|---|
| 0 | Method declarations and conventions (incl. the PROTECT vocabulary collision) | **DONE** |
| 1 | What is new since night 17 (headline) | **DONE** |
| 2 | **⚠ LEAD HAZARD — retinoid × oxazaphosphorine; the ALDH arrow's sign problem** | **DONE** |
| 3 | `CONFLICT-2` — what has moved | **DONE** |
| 4 | New differentiation evidence in round-cell / CIC / Ewing since night 17 | **DONE** |
| 5 | WEE1 / G2-M axis × differentiation | **DONE** |
| 6 | Live trial verification (ClinicalTrials.gov v2, 2026-12-30) | **DONE** |
| 7–8 | Ranked candidates (clinical + dietary) · Phenotype lens table | **DONE** |
| 9 | Forward Hypotheses (5, with falsifiers) | **DONE** |
| 10 | What I could not establish + red-team pass | **DONE** |
| 11–12 | Chemo-interaction screen + computation named for the lead · PROPOSED REGISTER ROWS | **DONE** |
| 13 | Verification / grounding (exit 0) / bibliography | **DONE** |

## Plan

1. Read SCOPE / baseline / v7 specialist file / v7 summary §9.3 / protocol-v5 §0, §2 / register rows — **done**
   before this file was created.
2. **PubMed via `scripts/pubmed_fetch.py`** (NCBI E-utilities, this session) for: retinoid / ATRA / isotretinoin /
   fenretinide in Ewing / CIC / round-cell / sarcoma since 2026-12-28 (i.e. anything indexed after night 17) and
   a wider sweep 2025-2026; vitamin D/VDR; HDACi-driven differentiation; PPARγ; ALDH × oxazaphosphorine /
   ifosfamide / retinoid; p300/CBP × retinoid; differentiation × WEE1 / replication stress / G2-M. Every PMID
   printed must have come from these fetches.
3. **Re-verify trials live** with `curl https://clinicaltrials.gov/api/v2/studies/<NCT>` (never the MCP):
   NCT07355855, NCT06528769, NCT04068597, NCT07772024, NCT03568656, NCT06403436, NCT00217412 and a
   condition-level sweep for retinoid/differentiation trials registering Ewing/round-cell/CIC. Report
   `overallStatus`, `lastUpdatePostDate`, `whyStopped` (null is null), sarcoma-condition presence.
4. Ground entities: `scripts/openmed_ner.py --team v3-differentiation` → `n20/differentiation-grounding.tsv`
   (exit 3 → `NOT RUN`, no invented scores).
5. Phenotype lens on every lead (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED / UNSUPPORTED + confidence).
6. `sarcoma-chemo-interactions` screen for dietary/supplement candidates; `sarcoma-pre-output-check`; finalise.

**Not touched by design:** `.claude/`, `handoff/HANDOFF.md`, `leads-register.md`, `findings-ranking.md`,
`sims/00-INDEX.md`, `sims/`, any existing artifact, git state. Proposed rows go in §10 of this file.

---

## 0. Method declarations and conventions (stated before anything else)

**What was and was not done tonight.** Literature (NCBI E-utilities through `scripts/pubmed_fetch.py`) and registry
(`curl` to `clinicaltrials.gov/api/v2`, never the MCP) work only. **No DepMap / GDSC computation was run** — Sim 52 is
the lead's tonight; where a computation would help, §11.2 *names* it. No sim directory, no MANIFEST, no register edit.
**Confidence in the whole file: medium on the negative statements about the literature (what the indexed abstracts do
and do not contain), low on every biological transfer to this phenotype.** Nothing here has a P0 anchor
(`CASE-BASELINE.md` §5a).

- **Numbers quoted from earlier nights are quotations, not recomputations**, and carry their source's estimator
  (ADR-0030): Sim 40 branch values = DepMap 24Q4 expression, native log2(TPM+1), per-branch median, difference of
  medians, **no pseudocount**, detection floor ≈ 0.14–0.16 on that scale, cohort **24 Ewing + 3 CIC-DUX4 pooled** (ADR-0029:
  unsplit = Ewing/P1). Tissue values (*ALDH1A1* median 2.6542 vs floor 2.1546, range 2.46–10.47; *ALDH3A1* at floor in
  14/14) are **Sim 49 Arm A** (`GSE60740`, array `GPL17811`, difference of medians, no pseudocount; read at sample level
  by Sim 49 per ADR-0038). `n_patients` for that tissue set is **not stated in the sources I read** → recorded as
  **not established**, not assumed.
- **ADR-0031.** The CIC-DUX4 branch has **n = 0 in the CRISPR matrix**; I cite **no** CRISPR number as a CIC number. I cite
  no cross-assay sentence, so `n_both` is not reported (none is computed).
- **ADR-0032 (permitted sentence, used as-is).** The 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, one of which
  Cellosaurus labels Rhabdomyosarcoma under the same RRID, and for which DepMap's own fusion table carries a `CIC--DUX4`
  junction call. I do **not** write that `TE441T` is, or is not, a CIC-DUX4 line. An absent fusion call is very nearly nothing.
- **ADR-0033.** The CIC-DUX4 branch is **3 lines, 2 patients.** Any "3/3 lines" sentence below is therefore at most
  2 independent patients.
- **ADR-0026.** Every "not found" below names the query and what was **not** searched; none is "no dataset contains it".
- **ADR-0038.** No dataset was read tonight. `GSE279467` is siPOLE, **not** a fusion knockdown, and is not used.
- **"New" means new to this repository's record** (not in `v7/differentiation-therapy.md`, `v3-summary-v7.md`,
  `leads-register.md` or `protocol-v5.md`), established by a PMID diff against those four files. PubMed exposes year,
  not day, so "since night 17" cannot be resolved finer than that; **new-to-the-repo is not new-in-the-world.**
- **Every PMID printed here was returned by NCBI this session** — the 49 carried from night 17 that I rely on were
  re-fetched by `[uid]` query and **all 49 resolved, 0 flagged** — and every mechanism statement is abstract-level
  unless I say otherwise, i.e. **`[VERIFY]` for anything that needs a figure, a method or a concentration.**

### 0.1 ⚠ A vocabulary collision inside night 17's own record — fixed here so it cannot propagate

Night 17 used **"PROTECT" in two opposite senses.** In `v3-summary-v7.md` §9.1 row 1 and `v7/differentiation-therapy.md`
§9.3, **"PROTECT-by-arrest"** means *the **tumour** is protected from an S-phase-dependent alkylator* — i.e. the response is
**BLUNTED**. In §9.1 row 2 (romidepsin + IE), **"✅ PROTECT"** means *the **response** is protected / enhanced.* The
two-way use is a live mis-read hazard for the orchestrator.

**Convention used in this file (matches tonight's brief):**

| Call | Meaning for the alkylator response of the index phenotype |
|---|---|
| **BLUNT** | would **reduce** the response — **a HAZARD** |
| **PROTECT** | would **preserve or enhance** the response (a sensitiser is a PROTECT sub-case, written *SENSITISE* where the mechanism is a sensitiser) |
| **UNTOUCHED** | **examined**, and found neutral |
| **UNEXAMINED** | nobody looked — a coverage gap — **no confidence assignable** |
| **UNSUPPORTED** | looked, with a **named** search, and it failed |

Night 17's **"PROTECT-by-arrest" = BLUNT** in this vocabulary. And under the stricter rule, several night-17 calls written
"UNTOUCHED" (vitamin-D deficiency correction, fenretinide "UNTOUCHED by evidence", butyrate "UNTOUCHED at achievable
exposure") were **absence of a test, not a neutral test** — they are **UNEXAMINED** here (§8).

---

## 1. What is new since night 17 — the headline

| # | Item | Status |
|---|---|---|
| **1** | ⚠⚠ **The "retinoid → *ALDH1A1*/*ALDH3A1* ↑ → oxazaphosphorine detox" arrow, carried as "concrete" since night 17, has NO tumour-cell source in what I could reach — and the one direct test of retinoid × ALDH × activated-oxazaphosphorine is OPPOSITE-signed (PMID 15470086: retinoic acid *down*-regulated ALDH1A1/3A1 and *raised* 4-HC toxicity).** The *hazard* survives through three other, ALDH-independent channels, but its sign, as written, does not. | **new — a correction to the record** (§2) |
| **2** | **`CONFLICT-2`: nothing has moved. The conflict STANDS.** No pharmacological p300/CBP-inhibitor × retinoid test exists in what I searched (7 records on the n17 query vocabulary; **0 in 2026-12-20→31**). One new mechanistic data point (PMID 42810684) supports the *dependence* leg (P-a) and adds a feedback twist; it does not test the pair. | **unchanged**, confidence below (§3) |
| **3** | **The retinoid × alkylator hazard is no longer only "one myeloma paper".** A *sequence-dependent protective effect of differentiation agents on cell-cycle-dependent cytotoxics* (PMID 17256134, prostate/colon, doxorubicin/paclitaxel) is located; and the **only clinical record co-administering a retinoid with an oxazaphosphorine** (PMID 41815915, uncontrolled, abstract-only) **cannot adjudicate** (§2.6). | **new, adds a channel** |
| **4** | **WEE1 / G2-M axis (PMID 40760094): the "slow-cycling is antagonistic to checkpoint abrogation" intuition is NOT a rule.** Reversible G1 arrest *sensitised* Rb-positive sarcoma cells to a WEE1 inhibitor **after release** (PMID 28619757, 36603130). The antagonism is **schedule- and reversibility-dependent**, and a **WEE1/Myt1-dependent drug-tolerant-persister state** exists (PMID 43187590) that is **not** G1-quiescent. **No study of any differentiation agent × WEE1/ATR/CHK1 inhibitor in sarcoma was found.** | **new** (§5) |
| **5** | **Registry:** the night-17 NCT set re-verified 2026-12-30, **no status change that matters**; **one registered trial not previously in this lane's record enrols the whole differential — `NCT06820957` — TERMINATED, `whyStopped` = "Drug supply issues", 2 patients enrolled.** | (§6) |
| **6** | Differentiation evidence in round-cell/CIC/Ewing since n17: **nothing that moves a call.** Six items located, all descriptive, preclinical or off-entity (§4). **PPARγ and vitamin-D searches: stalled, with named queries.** | (§4) |
| **7** | Four **Forward Hypotheses** (§9), two of which are **corrections or refinements of night-17 hypotheses** rather than new ideas. | (§9) |

---

## 2. ⚠ THE LEAD HAZARD OF THIS TRACK — retinoid × the oxazaphosphorine response, and what the evidence actually licenses

> **Read this section before any other. It is the thing the differentiation track is most likely to get wrong about
> the index phenotype's defining response, and it has two halves that point in opposite directions: the hazard is
> real as a *class of concern*; the specific arrow the project has been carrying is not supported as written.**

### 2.1 The hazard as the project carries it, and where it came from

`leads-register.md` (night 17, "Two V3 flags that are not rows", item 2) and `v3-summary-v7.md` §9.3 carry:
**retinoid → `ALDH1A1`/`ALDH3A1` ↑ → oxazaphosphorine (cyclophosphamide / ifosfamide) detoxification**, set against
**PMID 24416428** (a p300/CBP inhibitor *abolished* an ATRA-driven melphalan-resistance effect).

**Night 17's own specialist file records the opposite sign.** `v7/differentiation-therapy.md` §9.1 lists the ALDH
evidence under **SENSITISE**: PMID 15470086 and 16614850. The summary's sentence *"retinoid signalling **induces**
*ALDH1A1*, so the retinoid would push the **wrong** way"* is **uncited** in both files. I re-read the abstracts tonight.

### 2.2 Arrow by arrow — what each link has, tier, direction

| Arrow | Best source located tonight | Tier · Directness | Direction | Confidence the link holds *in this phenotype's tumour cells* |
|---|---|---|---|---|
| **A1. Retinoid ↑ ALDH1A1/3A1 in tumour cells** | **No tumour-cell source found.** Up-direction observations exist only for *RA-synthesising* ALDH1A isoforms in **non-tumour tissue** — mouse intestine, *Aldh1a2* as an RA-inducible target (29073082, abstract) — or for **HDAC inhibition**, not retinoid: TSA ↑ RALDH2/RALDH3 in rat pituitary cells, **blocked by a HAT inhibitor** (26654743); ginger ↑ *ALDH1A1* in Caco-2 colonic cells (33132350). | `Mechanistic` · **P4** (and none in a sarcoma) | ↑ | **0.15** |
| **A1′. Retinoid ↓ ALDH1A1/3A1** (the opposite arrow) | **15470086** (A549 + other lung lines): retinoids at pharmacologic doses for ≥48 h **decreased ALDH1A1 and ALDH3A1 activity and protein, not mRNA** (post-translational), and **increased 4-HC and acetaldehyde toxicity**; **16614850**: ATRA still added toxicity on top of double RNAi knockdown, "suggesting additional mechanisms"; **32293355**: ATRA reduced *ALDH1A1* expression and **directly inhibited active ALDH1A1** in NSCLC stem-like cells. | `Preclinical-Cell` · **P4** (lung) | ↓ | **0.25** that it operates here (ALDH1A1 is **absent in 2 of 3 CIC-branch lines**, so there is little to lower) |
| **A2. ALDH1A1/3A1 detoxify the *activated* oxazaphosphorine** | **16614850**: each enzyme contributes about equally to 4-HC resistance (A549); **19224214**: a CPA-resistant osteosarcoma xenograft **overexpressed ALDH3A1, not ALDH1A1**, and was **sensitive to palifosfamide (isophosphoramide mustard), which bypasses the aldehyde step**; **9394035**: human erythrocyte ALDH-1 oxidises aldophosphamide (host, see §2.5). **No source tests ifosfamide's aldo-metabolite directly.** | `Preclinical-Cell` / `Preclinical-Animal` (osteosarcoma xenograft, **P2**) | detox | **0.80** where shown (as night 19's V2 lane stated); **ifosfamide-specific: not established** |
| **A3. The phenotype has the enzymes to be raised or lowered** | *ALDH1A1*: DepMap lines **1.5261 · 0.0 · 0.0** vs Ewing median **3.5854** (3 lines, 2 patients); tissue (`GSE60740`, 14 CIC tumours) median **2.6542 vs floor 2.1546, range 2.46–10.47**; *ALDH3A1* at floor in **14/14**. ***ALDH1A3* is high in two lines (6.53, 7.83) and low in the third (1.49); whether ALDH1A3 detoxifies aldophosphamide is not established in anything I fetched.** | quotation of Sim 40 / Sim 49 | — | The tissue figure is a **range, not a distribution**: the sources do not say how many of the 14 read high. **Do not state *ALDH1A1* as uniformly high or uniformly low.** |

### 2.3 The hazard, restated at the strength the evidence licenses

> **Hazard H-RET.** *A retinoid-driven exit from S-phase, with a CBP-dependent survival/repair signal, could shield the
> tumour from an S-phase-dependent DNA-crosslinking alkylator; an ALDH-mediated enzymatic arm that would add to this
> is **possible but unsourced in tumour cells and has its only direct test pointing the other way**.*
>
> **Tier: `Mechanistic`** for the composite (every arm is `Preclinical-Cell` or weaker, **none in a sarcoma that is
> round-cell, none with ifosfamide**). **Directness P4.** **BLUNT at 0.30** (unchanged from night 17), **SENSITISE 0.20,
> no net effect / unresolved 0.50** (I moved 0.05 from SENSITISE to "no net" because ALDH1A1 is absent in 2 of 3 lines,
> leaving less for a retinoid to remove). **Of that 0.30, the ALDH-*induction* arrow specifically contributes at most
> 0.15.** **It stays the lead hazard of the track** because it is the only one that touches the *defining* response, it
> is cheap to test, and a **wrong-signed hazard is still a hazard**: the *test* it demands is unchanged.

**The three ALDH-independent channels that keep the hazard alive even if A1 fails:**

| Channel | Source (this session) | What it shows | Caveat |
|---|---|---|---|
| **G1/p21 exit shields a cell-cycle-dependent cytotoxic — and the effect is sequence-dependent** | **17256134** — phenylbutyrate + 13-cis-retinoic acid ("differentiation agents") with paclitaxel or doxorubicin: **pretreatment with the differentiation agents "abolished" the enhanced inhibition seen with co-treatment**, "suggesting a protective effect to this sequence"; the pair induced p21 and **G1 arrest**, the cytotoxics G2/M arrest | prostate and colon lines, in vitro and in vivo; **P4**; **not an alkylator, not a sarcoma** | the abstract is the source; schedule is a *mechanistic* property here, not an instruction to anyone |
| **CBP-dependent ATRA → Ape/Ref-1 → alkylator resistance** | **24416428** (carried; re-fetched) — ATRA raised *Ape/Ref-1* through a non-canonical p38–MSK–CREB cascade with CBP recruitment and counteracted **melphalan**; **C646 abolished it** | myeloma, `Preclinical-Cell`, **P4**; concentrations not in the abstract `[VERIFY]` | the *only* record pairing a p300/CBP inhibitor with a retinoid, **and it runs the alkylator-friendly way** |
| **Retinol palmitate lowered CPA and doxorubicin cytotoxicity in S-180 mouse sarcoma cells** | **32846153** — micronucleus test; also in non-tumour cells | `Preclinical-Cell`, murine sarcoma line, **P2**; abstract-only; "retinol palmitate" is a **supplement-form retinoid**, not ATRA | the same abstract says RP *protected normal cells*, so it is not tumour-selective; **not ifosfamide** |

### 2.4 The ALDH-bypass control the field already has — and which night 17's FH-3 lacked

**Palifosfamide (isophosphoramide mustard, 19224214)** is the ifosfamide-derived active mustard **formed after the
aldehyde-dehydrogenase step**, and was active against a CPA-resistant, ALDH3A1-overexpressing osteosarcoma xenograft.
That makes it the **clean control that separates the two halves of H-RET**: a retinoid's effect on *activated-oxazaphosphorine*
killing = (ALDH-dependent component) + (ALDH-independent component: G1 exit, Ape/Ref-1); **the same retinoid's effect on
palifosfamide killing isolates the ALDH-independent component alone.** This sharpens night 17's FH-3 and is carried as
**`[FH-N20.3]`** (§9). *(Regulatory status of palifosfamide is not examined; it is used here as a mechanistic probe in a
hypothetical experiment, not as a candidate.)*

### 2.5 Host-level ALDH is a different axis and must not be conflated with the tumour-level one

ALDH also detoxifies oxazaphosphorines **in the host** (erythrocyte ALDH-1: **9394035**, "important in vivo role … in
systemic aldophosphamide detoxification") and clears the ifosfamide by-product chloroacetaldehyde (**38504218**, n = 15
children with Ewing sarcoma or rhabdomyosarcoma, lymphocyte ALDH activity measured as a detox-capacity marker; high
inter- and intra-individual variation; "a role of ALDH in late renal dysfunction is possible"). A retinoid acting on **host**
ALDH, or on host CYP3A4/CYP2B6 (retinoids **raise** CYP3A4/CYP2B6 mRNA in human hepatocytes, **35545255**; **n = 3** donors),
would alter **exposure and toxicity**, which is a *separate* question from the tumour-cell response. **Neither was studied
for ifosfamide in any source fetched → UNEXAMINED.** This is stated as pharmacology in the literature, **not** applied to
any individual's medication list (`SCOPE.md` boundary 1); that question belongs with the treating oncologist and the
hospital pharmacist, who hold the full list, organ function, cycle timing and the authority to act.

### 2.6 The clinical record — what exists, and why it cannot decide anything

| Record (live-verified 2026-12-30, §6) | What it is | Lens call |
|---|---|---|
| **`NCT07355855`** — all-trans retinoic acid **+ VAC** (vincristine, actinomycin D, **cyclophosphamide**), previously untreated intermediate/high-risk **rhabdomyosarcoma**; `RECRUITING`, last update **2026-11-27**; estimated primary completion 2029-01; no results posted | **The closest registered test of a retinoid on an oxazaphosphorine backbone in a sarcoma.** Not Ewing, not round-cell, not CIC. It is **cyclophosphamide, not ifosfamide**, and the primary endpoint concerns efficacy of the combination, **not** a mechanism-level separation of the arms | **UNEXAMINED** — a future result would be one datum on one sarcoma |
| **PMID 41815915** — a "tumour tissue editing" synthesis across 15 phase I/II trials of nuclear-receptor agonists (**pioglitazone ± dexamethasone or ATRA or interferon-α**) with **metronomic treosulfan, trofosfamide** (an oxazaphosphorine), capecitabine or azacitidine in 13 relapsed/refractory tumour types incl. sarcomas; "CR in three, cCR in another five" | Uncontrolled, multi-component, heterogeneous, **abstract-only** `[VERIFY]`; **no arm isolates the retinoid, no round-cell sarcoma is named, no alkylator-specific attribution is possible** | **UNEXAMINED** — it is the only located human record *co-administering* a retinoid and an oxazaphosphorine, and it **neither supports nor refutes** BLUNT. `Clinical-Trial` (uncontrolled), **P3-P4** |

> **The sentence this section licenses for the catalog:** *"A retinoid × oxazaphosphorine interaction in this phenotype is
> UNEXAMINED. The class-level BLUNT concern is real on mechanism (`Mechanistic`, 0.30); the specific ALDH-induction
> mechanism carried since night 17 is not supported as written (0.15) and its only direct test is opposite-signed. A
> palifosfamide-controlled, ALDH-isogenic experiment would separate the arms."*

---

## 3. `CONFLICT-2` — p300/CBP inhibition × retinoid differentiation: what has moved (answer: nothing that changes the position)

**I did not re-run night 15's receptor test** (`K-40-B2` fired: 4 of 5 core receptors expressed on the CIC branch;
register disclosure seventeen — its above-median leg rests on *RXRA* alone — carried unchanged) **and I did not repeat
night 17's §3.7 exploratory read of `GSE165729`** (n = 3 per arm, gate failed, INDETERMINATE).

### 3.1 The searches, so the "nothing" is a claim about the search (ADR-0026)

| Query | Result tonight | Night 17 | Reading |
|---|---|---|---|
| **Named p300/CBP inhibitors/degraders** (A-485, C646, CCS1477, inobrodib, SGC-CBP30, GNE-049, GNE-781, I-CBP112, iP300w, dCBP-1, CBPD-409, JQAD1, CPI-637, NEO2734, garcinol, anacardic acid) **AND** retinoid terms | **7 records**; restricted to **2026-12-20 → 12-31: no PubMed hits** | 9 | **I did not reconcile 7 vs 9** (different `--require-abstract` setting and an index that changes under us are both possible; I cannot tell which). **None of the 7 is a RARE-differentiation co-treatment**: 24416428 (myeloma, melphalan); 29487199 (SUMO, AML); 29235036 (C646 modulating HDACi-induced *Alox15* in SH-SY5Y neuroblastoma cells); 26654743 (anacardic acid vs TSA-induced RALDH in pituitary cells); 22955508, 21158707 (reviews); 39267787 (liver-cancer RNA-binding-protein paper, matched incidentally) |
| Wide (inhibitor/degrader/bromodomain terms × RAR/RXR/ATRA terms) | 199 records read at title level, then abstract-filtered for inhibitor + retinoid co-occurrence | 142 | **no new co-treatment** |
| HDAC-inhibitor-driven differentiation × p300 | one more neural-tumour-line datum (29235036) | — | below |

**Not searched (unchanged from night 17, plus):** full text, conference abstracts, patents, company data,
ClinicalTrials.gov combination registrations, non-English literature, bioRxiv by direct query beyond what PubMed itself indexes.
**Statement:** *no pharmacological p300/CBP-inhibitor × retinoid test of RARE-driven differentiation was found in PubMed
(named-inhibitor query: 7 records, 0 in the final ten days of the month; wide query: 199 records) — full text, preprint
servers beyond PubMed's own bioRxiv indexing, and company data not searched.* I hold **0.85** that this describes the
indexed abstract literature and **0.55** that no such experiment exists anywhere. **Absence of a test is not evidence of
additivity.**

### 3.2 Two new mechanistic data points, neither a test of the pair

| PMID | System | What it says | Effect on `CONFLICT-2` |
|---|---|---|---|
| **42810684** (*J Biol Chem* 2026) | mouse ES cells, RA-induced differentiation | ***Cyp26a1*, the RA-clearing enzyme, is induced through a **distal enhancer with functional RAREs, activated by ligand-dependent RAR/RXR binding, p300 recruitment and H3K27ac deposition**; deleting the enhancer or its RAREs impairs induction and shifts differentiation trajectories (less neuroectodermal progression, expanded undifferentiated/mesenchymal-like cells)** | **Supports P-a** (RAR/RXR output needs p300 *at an endogenous RARE enhancer*), `Preclinical-Cell`, P4. **Adds a feedback twist:** the retinoid's *own clearance* is p300-dependent, so p300/CBP inhibition could lower RA clearance as well as lower RARE output — the net on retinoid availability vs RARE transcription is **non-monotone** → `[FH-N20.2]` |
| **29235036** | SH-SY5Y neuroblastoma cells | the p300 **HAT** inhibitor **C646 modulated** HDACi (TSA, butyrate)-induced *Alox15* | **Supports the "HDACi arm inherits `CONFLICT-2`" reading** (night 17, PMID 40633623) in a *second*, neural-tumour system — but for **one gene**, `Preclinical-Cell`, P4; not differentiation per se |
| **42316073** (*BMC Cancer* 2026) | IHC, 95 bone-tumour cores | **CYP26A1 immunoreactivity "in general" absent in osteosarcoma and Ewing sarcoma** (present in 31.6% of bone tumours overall, most in giant-cell tumour); the abstract does not give the Ewing n | Tumour-cell **RA catabolism may be low** → RA clearance is more likely a host (hepatic) matter than a tumour-cell one, which narrows the usable part of the 8230282 observation. Descriptive, `Mechanistic`; **no round-cell/CIC case reported** |

### 3.3 Calibrated position (a partition, not independent probabilities) — **unchanged from night 17; the conflict STANDS**

| Proposition | Night 17 | **Tonight** | Why it did or did not move |
|---|---|---|---|
| **P-a.** RAR/RXR transcription of a typical RA target needs p300/CBP | 0.80 | **0.80** | 42810684 is *another instance of the same class of evidence* (non-sarcoma, developmental cell, genetic deletion); it does not raise the ceiling set by context-dependence (21220944) |
| **P-b.** …and that holds at **pharmacologic** inhibitor exposure in this phenotype, so p300/CBP inhibition *attenuates* a retinoid | 0.55 | **0.55** | still no pharmacological test; PCAF substitution, HAT-vs-bromodomain mode and partial inhibition all leave room |
| P-c. Neutral | 0.30 | **0.30** | — |
| P-d. Convergent (squelching) | 0.15 | **0.15** | — |
| **P-e.** A retinoid adds independent, durable benefit on top of p300/CBP inhibition | 0.10 | **0.10** | no retinoid datum in any CIC-DUX4 model has appeared |
| **That the concern cannot be dismissed on absence-of-target grounds** (`L-D1-RETINOID-ANTAGONISM`) | 0.70 | **0.70** | not re-tested; `K-40-B2` stands |

> **`CONFLICT-2` position, tonight: it STANDS, asymmetric, forward-lane.** One arm (p300/CBP inhibition) has
> CIC-DUX4-direct evidence including in vivo in an immunocompetent mouse (PMID 41299516); the other (retinoid
> differentiation) has **none on this phenotype**. **V3's top two clinical entries (p300/CBP inhibition; class-I HDAC
> inhibition) *and* the retinoid arm all route through p300 acetyltransferase output and therefore remain mutually
> antagonistic on published, non-sarcoma evidence.** The catalog should treat the retinoid arm as **forward-lane,
> not additive**. **Driver-contingency unchanged:** the p300/CBP rationale is CIC-DUX4-direct (**P0-discounted ≈ D1+D2 ≈ 0.42**)
> or EWS::FLI1-dependent (P1), and on D4 (≈ 0.31) neither is measured, so the whole conflict is **D1/D2-contingent**.
> **What would kill the concern** (unchanged): a p300/CBP-inhibitor + retinoid co-treatment in a CDS line showing
> additivity or synergy on an RA-target readout. **What would raise it from 0.55:** the same experiment showing
> attenuation at an adequate gate.

---

## 4. New differentiation evidence in round-cell / CIC / Ewing since night 17

**Search record (ADR-0026).** PubMed via `pubmed_fetch.py`, all queries in §13: retinoid terms × (Ewing | round cell | CIC-DUX4 |
rhabdomyosarcoma | sarcoma) → 192 records with abstract; differentiation × (Ewing | round-cell | CIC | EWS-FLI1) → 198; vitamin D/VDR ×
(Ewing | round cell | CIC | sarcoma) → 197; HDAC × (Ewing | CIC) → 23; PPARγ × (Ewing | CIC | rhabdomyosarcoma | sarcoma) → 118;
`CIC-DUX4`/`CIC::DUX4`/`CIC-rearranged` (any topic) → 273. **After a PMID diff against the four repository files, the items
below are the ones bearing on differentiation, exit or retinoid biology.** **Not searched:** full text, preprint servers beyond
PubMed's bioRxiv indexing, conference abstracts, patents, non-English literature.

| PMID | Item | Tier · Directness · fusion tag | What it changes |
|---|---|---|---|
| **40269875** (2025) | Two Ewing sarcomas (EWSR1-rearranged by NGS and FISH) showed **post-chemotherapy neuroblastoma-like differentiation** (ganglion-like cells; chromogranin/synaptophysin/CD56 positive, **CD99 negative**) in a resection specimen of one primary and the pleural metastases of the other | **No tier of the seven fits a descriptive pathology case report; closest is `Mechanistic` (descriptive biology, nothing tested).** P1 (Ewing), `fusion-confirmed` | A reminder that **differentiation can be a *treatment-induced* histologic state in an Ewing-family tumour** — consistent with, and not evidence for, the persister/reservoir picture. **n = 2; no outcome stated in the abstract.** Does not change any call |
| **42316073** | CYP26A1 IHC (§3.2) | `Mechanistic`, P1–P2 | narrows the tumour-vs-host retinoid-clearance question |
| **42598195** (*J Bone Oncol* 2026) | 1,25-D3 in osteosarcoma (MG-63, SaOS-2), chondrosarcoma (SW-1353) and an **Ewing's sarcoma line (RD-ES)**: all lines expressed *VDR* and *PDIA3*; 1,25-D3 induced VDR nuclear translocation; **viability fell 23% in MG-63 and 10% in SW-1353 with "no significant changes" in SaOS-2 and RD-ES**; G1 accumulation only in MG-63; ***1,25-D3 reduced the proportion of apoptotic osteosarcoma cells by 18–30%***; migration reduced in MG-63, "a trend, albeit not significant" in RD-ES | `Preclinical-Cell` · **P1 for the RD-ES arm only (abstract labels it Ewing's sarcoma; fusion call not stated)**, P2 otherwise; concentration **not in abstract `[VERIFY]`** | The one new datum on **VDR in an Ewing-labelled line**: **no viability effect**. The **anti-apoptotic** shift in osteosarcoma lines is a *theoretical* BLUNT-direction signal on any apoptosis-dependent cytotoxic, **untested with chemotherapy** → vitamin D stays **UNEXAMINED** on the alkylator axis. `L-D1-VDR-AXIS` (VDR at the detection floor on both branches) is not touched |
| **41815915** (*Front Pharmacol* 2026) | NOA-regimen synthesis (§2.6) | `Clinical-Trial` (uncontrolled, phase I/II, abstract-only) · P3-P4 | the only located retinoid + oxazaphosphorine co-administration; **cannot adjudicate** |
| **22293175** (*J Clin Invest* 2012) *(not new in the world; new to this lane)* | **Myxoid round-cell liposarcoma** (FUS::DDIT3, i.e. TLS:CHOP): MSCs expressing the fusion are *committed to adipocytic differentiation but unable to terminally differentiate*; **ET-743 down-regulated the fusion and induced differentiation; PPARγ agonists enhanced it** | `Preclinical-Animal`, mouse · **P1-adjacent (a different fusion-driven round-cell sarcoma; no CIC or EWSR1 fusion)** · `fusion-confirmed only` | **A published differentiation programme in a fusion-driven round-cell sarcoma — and it works *by lowering the fusion's own expression*.** The CIC analogue (differentiation by fusion down-regulation) is the **p300/CBP-inhibition mechanism** (*ETV4* 655.7→4.1 FPKM, `L-D1-CAUSAL`), **not a retinoid one** |
| **39276936** (*J Biol Chem* 2024) *(same note)* | PRC2 inhibition in malignant **rhabdoid** tumours and MSCs de-represses bivalent *PPARG*/*CEBPA* → adipocyte differentiation; **rosiglitazone + the PRC2 inhibitor MAK683 gave a lower Ki67 fraction than MAK683 alone in xenografts**; high *CEBPA*/*PLIN1*/*FABP4* correlated with favourable prognosis in TCGA sarcoma | `Preclinical-Animal` · **P3** (rhabdoid, SMARCB1-deficient; not round-cell Ewing-like) · mechanism `fusion-agnostic` **but the PRC2 branch is KILLED for round-cell sarcoma: `L-V3-PRC2dep` 0.10 (0/27 lines EZH2-dependent, an Ewing-proxy P1 number), `L-V3-SLFN11` 0.20** | **Do not treat this as a live route here.** Recorded because it names a **differentiation partner (PPARγ) for an epigenetic agent** — the only such pairing located — and because it is a *de-repression* rationale, which `L-V3-PRC2dep` explicitly does not kill |

**Searches that stalled (stated as claims about the search):**
- **PPARγ agonist differentiation in Ewing / CIC / round-cell sarcoma:** *not found in PubMed (query: PPARG | PPARgamma | pioglitazone | rosiglitazone | troglitazone × Ewing | CIC-DUX4 | rhabdomyosarcoma | sarcoma × differentiation | adipogenic | growth; 118 records, of which only the liposarcoma, rhabdoid, osteosarcoma and RMS-lipid-signalling items above bore on sarcoma at all); not searched: full text, preprints beyond PubMed's indexing, non-English literature.* **Evidence for the entity: UNSUPPORTED (looked, named search, failed).**
- **Retinoid in CIC-DUX4:** the night-17 PubMed query returned 0 records; tonight's wider retinoid × (CIC-DUX4 | CIC::DUX4 | CIC-rearranged) terms returned no record bearing on it (the 192-record pool's CIC-matching items were all unrelated or diagnostic).
- **HDACi × Ewing/CIC differentiation:** nothing new beyond 41957177 (a 2026 review of targeted therapies in Ewing sarcoma, **not read beyond its abstract**).

**Pointers outside my lane, recorded so they are not lost (read at abstract level only, no call made):**
*(a)* **PMID 41554678** (CanSaRCC, *Cancer Med* 2026, n = 27 CIC-rearranged sarcomas, RECIST): in the 6 **localized** patients who received
chemotherapy the abstract lists 2 CR, 1 PR, 1 MR, 1 SD, 1 PD; in the **10 metastatic** patients 1 CR, 5 PR, 2 MR, 1 PD (9 classified; the abstract
does not say what the tenth was). **It names no pathologic response and no ifosfamide-specific rate.** The night-17 flag that this "may trigger `CASE-BASELINE.md` §8's last row" is **still unadjudicated by me**; it is a V-lead/orchestrator question. *(b)* **PMID 42600063:**
a single CIC-rearranged PDX regressed 63% (ecubectedin) / 24% (PM54) — n = 1 model. *(c)* **PMID 38703529:** cyclin E1 IHC high in **80%** of CIC-rearranged vs **4.5%**
of Ewing and **61.5%** of EWSR1-/CIC- unclassified small-round-cell tumours (n = 40 tissue-microarray cores; 5 CRS, 22 ES, 13 unclassified) — bears directly on §5.

---

## 5. Does any differentiation lever bear on the WEE1 / G2-M-checkpoint axis? (PMID 40760094)

### 5.1 What the axis is, from the sources (abstracts read this session)

- **PMID 40760094** (*Oncogene* 2025): *"CIC::DUX4-mediated **CCNE1** upregulation compromises the G1/S transition, leading to high DNA replication stress and conferring a dependence on the G2/M checkpoint kinase **WEE1**"*; **POLE** is a direct target, and **POLE loss increases DNA damage and induces p21-mediated senescence in vitro and in vivo.** *(Written in the paper's own words; the prior-work claim is attributed to "we and others".)*
- **PMID 35315355** (*JCI Insight* 2022): patient-derived CIC-DUX4 sarcomas **depend on WEE1** to limit DNA damage and unscheduled mitotic entry; genetic or pharmacologic WEE1 inhibition caused "rapid DNA damage-associated apoptotic induction" in vitro and in vivo. ⚠ **Its abstract's first sentence calls CIC-DUX4 "chemotherapy-insensitive"** — the opposite of the index phenotype; the WEE1 rationale in this paper is stated for **canonical** CIC-DUX4 and is **D1/D2-contingent** here.
- **PMID 38703529:** cyclin E1 is high in CIC-rearranged **and** in 61.5% of EWSR1-/CIC- unclassified cases (n = 13) — so **the WEE1 premise is CCNE1-state-contingent, and may not be fusion-contingent**; but that is a tissue IHC of 13 cases, abstract-level, `[VERIFY]`. Night 18's *CCNE1* Δ +4.8152 (Cliff's δ 1.0) in CIC-DUX4 primary tumours (Sim 49, `GSE60740`) reads the same way from the other side.
- **Ewing, not CIC:** WEE1 + RNR inhibition synergise in Ewing cells irrespective of p53 (**39962391**); **CDC7 (DDK) + WEE1 + irinotecan** was more effective than SOC regimens in Ewing xenografts and allowed **irinotecan de-escalation** (**43046312**); ATR–CHK1–WEE1 inhibition in S-phase-arrested Ewing cells triggers **CDK1- and caspase-dependent apoptosis within 2–4 h *without* widespread mitotic entry** (**42270776**). These are the lead's lane; they matter here only as the **target-population definition**: the cells WEE1 inhibition kills are **replication-stressed S/G2 cells**.

### 5.2 The persister reservoir is **not** simply "G1-quiescent" — a mapping problem for the baseline's §4

`CASE-BASELINE.md` §4 describes the relapse-seeding compartment as **slow-cycling, epigenetic/reversible, GPX4-dependent**. **PMID 43187590**
(*Cell Death Dis* 2026) describes a **different drug-tolerant-persister state**: after genotoxic chemotherapy, cells **bypass mitosis and continue
endocycling**; *persistent DNA-damage signalling sustains p53-independent CDK1 inhibition by WEE1 and Myt1*, survival **depends on this G2 checkpoint**,
and **WEE1/Myt1 inhibition forces mitotic entry, catastrophe and death.** The abstract names no tumour type; it is a **cell-line** result (`Preclinical-Cell`, **P4**).
**So at least two persister states are in the literature: a quiescent G0/G1 one, and an endocycling, WEE1/Myt1-dependent one.** A differentiation/G1-exit lever
pushes cells toward the first and **away from** the second. **No round-cell persister model was found** (query: Ewing | CIC-DUX4 | CIC::DUX4 | round cell sarcoma × persister |
drug-tolerant | slow-cycling | quiescen* | dormancy; 150 records; none bearing on a round-cell persister; **not searched:** full text, preprints beyond PubMed's indexing). → **which persister state this phenotype's relapse reservoir occupies is `UNEXAMINED`.**

### 5.3 What the literature supports about "slow-cycling is the opposite of checkpoint abrogation"

| Question | Source | Reading |
|---|---|---|
| Does reversible G1 arrest *antagonise* a WEE1 inhibitor? | **28619757** (*Mol Cancer Ther* 2017): palbociclib-induced **reversible** G1 arrest in **Rb-positive sarcoma cells** (SK-LMS1, HT-1080) "poises" them to be **more sensitive** to WEE1 inhibition (AZD1775) and doxorubicin **after drug removal**, validated in xenografts and an Rb-positive PDX. **36603130** (*Cancer Res* 2023): in vitro and in vivo, **abemaciclib first (reversible G1 arrest), then, on release, gemcitabine or a WEE1 inhibitor** → synergy; the abstract says both sequential and concomitant schedules were evaluated and an "effective two-step *sequential*" one was developed, **without stating the concomitant result** | **No** — *with release*. **The sign depends on reversibility and schedule.** These are **Rb-positive leiomyosarcoma/fibrosarcoma lines (P2)**, **CDK4/6-driven**; this phenotype's **CIC branch is CCNE1-high with *CDK4* low (−0.6083) and *CCND1* low (−1.3605) vs Ewing**, so a CDK4/6-gated arrest is not the one a CIC-type cell would be expected to take (night 16) |
| Does a *durable* differentiation exit remove the WEE1i-sensitive population? | **No direct test found.** Mechanistically: exit to a post-mitotic state has **no release step**, so the "prime-then-release" logic of 28619757 cannot apply | `Mechanistic`; the cells WEE1 inhibition needs (S/G2 under replication stress) are exactly what an exit programme **depletes** |
| Do differentiation agents protect against S/G2-phase cytotoxics when given first? | **17256134** (§2.3): differentiation-agent *pretreatment* abolished enhanced inhibition by doxorubicin/paclitaxel | prostate/colon, **P4**; the same G1-protective sequence logic |
| Does a retinoid act on the checkpoint kinases directly? | **31904486** (*Cancer Lett* 2020, FLT3-ITD AML): **ATRA degraded Chk1**, causing mitotic catastrophe, and **enhanced SN38** in vitro and in vivo; **37406967** (*APL*, 2023, abstract read) reports the converse: the CHK1 inhibitor MK-8776 in **ATRA-resistant APL cells** lowered PML-RARα and raised CD11b/granulocytic activity — i.e. **a checkpoint-kinase inhibitor that itself behaves as a differentiation-inducing agent in a fusion-driven leukaemia** | **a SENSITISING retinoid–checkpoint link in AML (P4, `fusion-confirmed` AML context)** — the *opposite* sign to the G1-exit logic; **no sarcoma, no WEE1** |
| Does the HDACi arm hit the same kinases? | **40478628** (carried, Ewing): HDACi down-regulate **RRM1/RRM2/CHK1/WEE1** and MCM2–7/CDT1 → impaired replication and replication-stress response | **P1** (Ewing, EWS-FLI1+ lines); `Preclinical-Cell`. HDAC inhibition may **phenocopy** checkpoint-axis inhibition rather than oppose it — **unmeasured in CIC** |
| Is there a **p21 convergence node**? | POLE loss → **p21-mediated senescence** in CIC::DUX4 sarcoma (**40760094**); p300/CBP inhibition "rapidly induc[es] cell cycle arrest" in CDS (**34642317**, carried); RA raised **p21** in Ewing SK-ES-1 cells (**38785514**, carried) | **three independent levers converge on p21-gated exit.** *p21 inhibits CDK2–cyclin E directly*, so a p21-mediated arrest is a route that **does not require the CDK4/6–RB axis** and **would act on exactly the CCNE1-driven state** — `Mechanistic`, **0.35**, and it is the basis of `[FH-N20.1]` |

### 5.4 Position and what is `UNEXAMINED`

> **Position (tonight).** A differentiation / permanent-exit lever is **mechanistically expected to oppose a G2/M-checkpoint-abrogation strategy in the
> CCNE1-high, replication-stressed state — *if the exit is durable and concomitant* — and the antagonism is *not* a rule: reversible G1 arrest *sensitised* Rb-positive sarcoma cells to WEE1 inhibition on release.**
> Confidence that the net interaction **in this phenotype** is antagonistic under concomitant exposure: **0.40** (`Theoretical`; D1/D2-contingent as far as the CCNE1 rationale goes, possibly CCNE1-state-contingent instead); that it is synergistic under a release-sequenced schedule: **0.25**; neutral/unresolved: **0.35**.
> **Nothing located tests any differentiation agent against WEE1/ATR/CHK1 inhibition in a sarcoma**: *not found in PubMed (retinoid | vitamin D | differentiation | senescence | quiescence × WEE1 | adavosertib | CHK1 | ATR inhibitor × sarcoma | Ewing | neuroblastoma | rhabdomyosarcoma: 11 and 14 records, none a test); not searched: full text, preprints beyond PubMed's indexing, conference abstracts, company data.*

**`UNEXAMINED` (coverage gaps — no confidence assignable):** (i) which persister state the reservoir occupies; (ii) any differentiation × WEE1 test in any sarcoma; (iii) *CDKN1A* (p21) status and *TP53* status on the CIC branch — I did not look, and p21 induction by RA in Ewing SK-ES-1 cells is one line; (iv) whether a retinoid lowers CHK1 outside AML.
**Computation I name for the lead rather than run:** §11.2.

---

## 6. Perishable status — re-verified live **2026-12-30** (ClinicalTrials.gov API v2, `curl`, never the MCP)

Source: `https://clinicaltrials.gov/api/v2/studies/<NCT>`, accessed 2026-12-30. Eligibility text was **not** read for any eligibility
decision; conditions fields were read only to say **which disease the trial enrols**. **`whyStopped` null is null** (ADR-0013). F-bands per
`translational-feasibility-layer.md` (F1 accessible now · F2 trial/named-patient in a relevant population · F3 in development, no route to this
disease · F4 discontinued/withdrawn/on hold · F5 concept only); R-reasons per ADR-0013 (R0 never developed · R1 biology invalidated · R2 efficacy
failure · R3 subgroup dilution · R4 regulatory · R5 commercial).

| NCT | Study (abbrev.) | `overallStatus` | `lastUpdatePostDate` | `whyStopped` | Sarcoma condition registered? | Which disease it enrols | F-band · R-reason (this disease) | Change vs 2026-12-28 |
|---|---|---|---|---|---|---|---|---|
| `NCT07355855` | **ATRA + VAC** (± anlotinib), untreated intermediate/high-risk | **RECRUITING** | 2026-11-27 | null | **Yes — rhabdomyosarcoma only** | RMS; **not** Ewing / round-cell / CIC | **F3 · R0** | none |
| `NCT06528769` | **ATRA + cemiplimab**, advanced | **RECRUITING** | 2026-10-01 | null | **Yes — leiomyosarcoma, sarcoma** | LMS; **not** Ewing / round-cell / CIC | **F3 · R0** | none |
| `NCT04068597` | **CCS1477 / inobrodib**, haematological | **RECRUITING** (Ph 1/2) | **2026-12-28** | null | **No** | haem only | **F3 · R0** | `lastUpdatePostDate` moved to the day of night 17; status unchanged |
| `NCT07772024` | **inobrodib + pomalidomide + dexamethasone**, myeloma | **RECRUITING** (Ph 3) | **2026-12-28** | null | **No** | myeloma only | **F3 · R0** | as above |
| `NCT03568656` | **CCS1477**, advanced tumours (CRPC, breast, NSCLC, solid) | **COMPLETED** | 2026-09-25 | null | **No** | not sarcoma | **F3 · R0** | none |
| `NCT06403436` | **TT125-802**, advanced solid tumours | **COMPLETED** (primary/final completion 2026-06-30 actual) | 2026-07-07 | null | **No** | not sarcoma | **F3 · R0**; programme-level reason **not determinable from the registry record** | none |
| `NCT00217412` | **vorinostat ± isotretinoin**, paediatric recurrent/refractory | **COMPLETED** (2009-09) | 2014-06-17 | null | **No sarcoma term** — conditions are leukaemia/lymphoma/CNS/neuroblastoma/"unspecified childhood solid tumor" | **not read for results; no sarcoma condition registered** | **F3 · R0** | none |
| `NCT04308330` | **vorinostat + vincristine, irinotecan, temozolomide**, relapsed/refractory solid tumours and CNS malignancies | **RECRUITING** (Ph 1) | 2026-04-15 | null | **Yes — Ewing sarcoma, rhabdomyosarcoma** (+ Wilms, neuroblastoma, hepatoblastoma, germ cell) | **Ewing sarcoma is a registered condition** | **F2 · R0** (class-I HDACi; the only recruiting trial in this lane's record that lists Ewing sarcoma) | *new to this lane's NCT list* |
| `NCT06820957` | **Metastatic round-cell / Ewing / CIC-rearranged**: VDC/IE ± **irinotecan + regorafenib** (Phase 2/3) | **TERMINATED** | 2026-10-05 | **"Drug supply issues"** (literal; biology-silent on its face) | **Yes — conditions include `CIC-Rearranged Sarcoma`, `Metastatic Ewing Sarcoma`, `Metastatic Undifferentiated Round Cell Sarcoma`, `Round Cell Sarcoma With EWSR1-non-ETS Fusion`, `Sarcoma With BCOR Genetic Alterations`** | **the whole differential of the index phenotype** | not a differentiation agent; **context only.** Enrolled **2 (actual)**; started 2025-11-10, ended 2026-09-22 | *new to this lane's NCT list* |
| `NCT06414434` | **BTX-A51**, liposarcoma or CIC-rearranged | **ACTIVE_NOT_RECRUITING** | 2026-07-01 | null | **Yes — `CIC-Rearranged Sarcoma`** | CIC-rearranged is a registered condition | not mine; context | none (the only registered trial naming CIC-rearranged as a *target*, as night 17 said, apart from `NCT06820957`'s broader list) |
| `NCT04833582` | **azenosertib (WEE1i) + gemcitabine**, osteosarcoma | **COMPLETED** (Ph 1, n = 31 actual) | 2026-04-03 | null | **Yes — osteosarcoma** | not round-cell | not mine; WEE1 context | — |

**Registry sweeps (free-text, same API; pagination 50; not a completeness guarantee):** *retinoid terms × (Ewing | round cell | CIC-rearranged | CIC-DUX4)* →
**one record, `NCT00898755`, a COMPLETED tissue-banking protocol whose registered interventions are specimen collection and laboratory analysis — not a retinoid trial.**
*Retinoid terms × sarcoma* → 7 records: three AIDS-related Kaposi's-sarcoma bexarotene/alitretinoin studies (all COMPLETED, 2005), `NCT00898755`, `NCT00217412`, `NCT06528769`, `NCT07355855`.
*Vitamin D terms × (Ewing | sarcoma)* → **0 records.** *WEE1 terms × (sarcoma | Ewing | CIC-rearranged | round cell)* → 2 records (`NCT04833582`; `NCT02095132`, adavosertib + irinotecan, paediatric CNS embryonal tumours, COMPLETED).
*HDAC terms × (Ewing | CIC-rearranged | round cell)* → `NCT04308330`, `NCT00112463` (romidepsin, adult sarcomas, COMPLETED), `NCT00020579`.
**Statement:** *no registered retinoid, vitamin-D or PPARγ trial enrols Ewing, round-cell or CIC-rearranged sarcoma on the ClinicalTrials.gov free-text queries above; EU CTIS, ChiCTR, UMIN and the ATRA + VAC trial's own national registry were **not** searched.*

**Regulatory status is not re-fetched tonight** for ATRA, isotretinoin, romidepsin, vorinostat, panobinostat or valemetostat — **`[VERIFY]`**; Drugs@FDA, the Federal Register and EMA were not queried. **Tazemetostat** is not a candidate here; the standing correction is **not restated or re-fetched** (see `protocol-v5.md` §0 row 7 and the 2026-06-22 Federal Register withdrawal it cites).

---

## 7. Ranked candidate list — clinical/experimental track and dietary track, kept separate

*No dose column. Tier is axis 1 only. Directness is on the P0–P4 ladder with **no P0 anchor** (`CASE-BASELINE.md` §5a). The DepMap round-cell set is 24 Ewing + 3 CIC-DUX4
pooled; unsplit it reads as **Ewing/P1** (ADR-0029). "Fusion-agnostic" is **CHECKED, not assumed** (column "Check"). Lens vocabulary is §0.1.*

### 7.1 Clinical / experimental track

| Rank | Entry | Mechanism (molecular) | Tier | Directness | Fusion tag · **Check** | F · R | **Alkylator lens** | Confidence it matters here |
|---|---|---|---|---|---|---|---|---|
| **1** | **p300/CBP inhibition as an exit/differentiation agent** *(the `CONFLICT-2` arm that has evidence; carried, not re-rated)* | loss of p300/CBP-dependent enhancer acetylation → fusion-target collapse (*ETV4* 655.7 → 4.1 FPKM in `GSE165729`) → arrest/senescence; restores MHC-I in mouse CDS | `Preclinical-Animal` (CDS, mouse); `Clinical-Trial` (haem only) | **P0-discounted ≈ 0.42** (CDS); P1 (Ewing, EWS::FLI1-dependent) | **`fusion-confirmed only`** for the rationale; **D4 branch unmeasured** | **F3 · R0** | **HAZARD, competing signs** — BLUNT-by-arrest 0.30 / SENSITISE-by-repair-suppression 0.40 / neither 0.30 (carried). With ifosfamide: **UNEXAMINED** | 0.45 (carried from `L-D1-CAUSAL`, not mine to re-rate) |
| **2** | **Class-I HDAC inhibition** *(shared with Epigenetic; isoforms in `v7/differentiation-therapy.md` §7)* | HDAC1/2/3 inhibition → acetylation gain at differentiation genes; down-regulation of RRM1/2, CHK1, WEE1, MCM2-7 (40478628) | `Preclinical-Animal` (Ewing xenograft; romidepsin + IE) | **P1 (Ewing, EWS-FLI1+)** | **`fusion-confirmed only`** — Ewing sensitivity is EWS-FLI1/EWS-ERG-dependent (31025088, carried); **CIC branch unmeasured. Check: PARTLY FAILED** | **F2 · R0** (`NCT04308330` lists Ewing; class precedent romidepsin/vorinostat) | **PROTECT** (response-enhancing) in Ewing, mouse: romidepsin + ifosfamide/etoposide beat IE alone (41463266). **⚠ New sub-hazard, `UNEXAMINED`: HDAC inhibition raised ALDH1A isoforms (RALDH2/3) in a pituitary line, HAT-dependent (26654743) → `[FH-N20.4]`.** Inherits `CONFLICT-2` (40633623; 29235036) | 0.30 |
| **3** | **Retinoid / RAR agonism** (ATRA, 13-cis-RA; strategy class) | RAR/RXR → *CDKN1A* (p21) ↑, SOX2 ↓ in Ewing SK-ES-1 (38785514); p300/CBP-dependent transcription (P-a 0.80) | `Established` (APL, P4) / **`Theoretical` here** | Ewing SK-ES-1 **P1 (one line)**; RMS P1 (21755593: ATRA fails to induce arrest with myogenic differentiation); neuroblastoma P3 | **UNCHECKED on the CIC branch — treat as Ewing/P1.** 4/5 core receptors expressed on the CIC branch but *RARB* at floor in both branches; *NRIP1* (RIP140) uniformly high | **F3 · R0** (marketed drugs: F1 on access, `[VERIFY]`) | ⚠ **BLUNT-risk HAZARD — the lead hazard of the track (§2).** BLUNT 0.30 / SENSITISE 0.20 / no net 0.50 | **0.10** (P-e) |
| **4** | **Differentiation / G1-exit × G2-M-checkpoint abrogation** *(new axis; **forward lane only**)* | p21-gated exit depletes the replication-stressed S/G2 cells WEE1 inhibition needs; or, if reversible, primes them (28619757) | `Theoretical` | P2 (Rb+ sarcoma, CDK4/6) / P4 | `fusion-agnostic` in mechanism; **CCNE1-state-contingent, fusion-contingency UNCHECKED** | — (no agent pair is in any trial) | **UNEXAMINED** (antagonism 0.40 concomitant / synergy 0.25 release-sequenced — a hypothesis, not a call) | 0.15 |
| **5** | **Fenretinide** | complex-II ROS → non-apoptotic dynamin-dependent death (fusion-positive RMS); death attenuated when EWS-FLI1 is knocked down (17700534, carried) | `Preclinical-Cell` | P1, EWS-FLI1-dependent | **`fusion-confirmed only`** | trial status not checked → `[VERIFY]` | **UNEXAMINED** | 0.10 |
| **6** | **PPARγ agonists** | PPARγ/C/EBPα adipogenic programme | `Preclinical-Animal` (myxoid round-cell liposarcoma, 22293175; rhabdoid + PRC2i, 39276936) | **P3 / off-entity** | `fusion-confirmed only` (FUS::DDIT3) | — | **UNEXAMINED**; **entity-level evidence UNSUPPORTED** (named query, §4) | **not advanced** |

### 7.2 Dietary track — thin by construction, and that is the honest report

| Entry | Finding | Tier · Directness | Alkylator lens |
|---|---|---|---|
| **Vitamin D — deficiency correction** (host-level) | no tumour-intrinsic claim; the one new Ewing-labelled datum (RD-ES, 42598195) shows **no viability effect**; *VDR* at the detection floor on both branches (`L-D1-VDR-AXIS`, no confidence assignable); **host-level only** | `Dietary-Observational` (43014140, carried) / `Preclinical-Cell` (42598195) · P4 / P1-line | **UNEXAMINED** (no alkylator datum; the osteosarcoma *anti-apoptotic* shift is a theoretical BLUNT-direction hint, untested with chemotherapy) |
| **Vitamin D — high dose** | SOLARIS (42545685, n = 455, metastatic colorectal) tested high-dose vs standard-dose D3 added to chemotherapy and **was negative** — cited as what that trial gave, not as a figure to act on | `Clinical-Trial` — **negative** · P4 | **UNEXAMINED** for alkylators |
| **Dietary butyrate** | HDAC **IC50 1.5 mM**, G0/G1 arrest IC50 0.68–0.76 mM in Ewing lines (29397557, carried) — **≈ 3 orders of magnitude above systemic exposure**; **butyrate supplementation raised migration of U2OS/143B/MG-63 cells via Wnt/β-catenin and "accelerat[ed] metastasis" in vivo (40759300; osteosarcoma, abstract read in full tonight)** | `Preclinical-Cell` / `Preclinical-Animal` · P4 (exposure) / P2 (osteosarcoma) | **UNEXAMINED** (the exposure argument makes a systemic effect unlikely, but that is an argument, not a test); **separate pro-metastatic hazard in osteosarcoma** |
| **Isolated β-carotene / retinyl-ester supplements** | ⚠ **DO NOT ADVANCE — documented human harm, on INCIDENCE endpoints, not on an alkylator response.** ATBC (8127329, 29,133 male smokers): lung-cancer incidence **+18% (95% CI 3–36%)**, total mortality +8% (1–16%); CARET (8602180, 18,314): **RR 1.28 (1.04–1.57)** for β-carotene + retinyl palmitate. **They remain load-bearing counter-examples for the thing they measured and are *not* evidence about this tumour's chemotherapy response.** "Natural" is not "safe." | `Clinical-Trial` — **harm** · P4 | **BLUNT signal at pharmacologic retinol palmitate in one abstract-only mouse-cell study (32846153)** — not ifosfamide; **0.15** |
| Ginger | *ALDH1A1* mRNA/protein ↑ in Caco-2 colonic cells (33132350) — a **food** component raising the isoform at issue in §2, in a colon-derived line, concentrations and exposure not in the abstract `[VERIFY]` | `Preclinical-Cell` · P4 | **UNEXAMINED** — recorded only because it is the one dietary item located that raises *ALDH1A1*; **no sarcoma, no oxazaphosphorine, no human exposure data; not advanced** |

**Atypical-case note.** ~5% of clinically and histologically similar cases carry no confirmed fusion, and **here the driver is unresolved (D1 0.311 ≈ D4 0.306)**. Every row tagged **`fusion-confirmed only`** (p300/CBP rationale, class-I HDACi sensitivity, fenretinide, PPARγ/FUS::DDIT3) **may not apply** to a D4/D5 tumour. The retinoid arm is **not** fusion-dependent in mechanism but is **unchecked** on the CIC branch (3 lines, 2 patients) and measured only in one Ewing line. The WEE1 rationale is CCNE1-state-dependent; whether that is the same as fusion-dependent is **not established**.

---

## 8. The phenotype lens — alkylator response of the index phenotype (>95% necrosis to VDC/IE; complete radiographic response of relapsed lung nodules to four cycles of ifosfamide)

Tumour-level mechanism only. **Nothing here says what any person should do.**

| # | Lead | Call | Confidence | Basis |
|---|---|---|---|---|
| 1 | **Retinoid / RAR agonism (class)** | **BLUNT-risk — HAZARD** (bidirectional, net unresolved) | BLUNT **0.30** / SENSITISE 0.20 / no net 0.50 | §2; `Mechanistic`, P4; **no ifosfamide study exists** |
| 2 | **The carried arrow "retinoid → ALDH1A1/3A1 ↑ → oxazaphosphorine detox"** | **UNSUPPORTED as stated** (looked; named search; failed) — *and* its only direct test is opposite-signed | operates in this phenotype: **0.15** | §2.2; query set in §13; **not searched:** full text, ALDH induction measured by activity assay in a sarcoma |
| 3 | **p300/CBP inhibition (the `CONFLICT-2` arm with evidence)** | **HAZARD — competing signs, not nettable** | BLUNT 0.30 / SENSITISE 0.40 / neither 0.30 (carried) | PROTECT-by-arrest in night 17's words = **BLUNT** here; repair-suppression arm (42702301, 42291750, 42440809, carried) |
| 4 | **Class-I HDAC inhibition** | **PROTECT** (response-enhancing) in Ewing, mouse | **0.40** (`Preclinical-Animal`, P1, EWS-FLI1+ lines; CIC branch unmeasured) | 41463266 — romidepsin + ifosfamide/etoposide vs IE alone; **the only P1 alkylator datum in V3** |
| 5 | **Retinoid × p300/CBP inhibitor, combined** | **UNEXAMINED** | none assignable | no co-treatment in any model (§3.1) |
| 6 | **Differentiation / G1-exit × WEE1-checkpoint abrogation** | **UNEXAMINED** | none assignable (a hypothesis only: §5.4) | no test in any sarcoma |
| 7 | **Vitamin D** (deficiency correction; high dose) | **UNEXAMINED** *(night 17: "UNTOUCHED" — reclassified, §0.1)* | none assignable | no alkylator co-treatment datum; SOLARIS involved other chemotherapy and was negative |
| 8 | **Fenretinide** | **UNEXAMINED** *(night 17: "UNTOUCHED by evidence")* | none assignable | ROS-generating; the ROS axis of ifosfamide is a hypothetical interaction, not examined in any source fetched |
| 9 | **PPARγ agonists** | **UNEXAMINED** (+ entity-level evidence **UNSUPPORTED**) | none assignable | §4 |
| 10 | **Dietary butyrate** | **UNEXAMINED** *(night 17: "UNTOUCHED at achievable exposure")* | none assignable | exposure argument ≠ test |
| 11 | **Isolated β-carotene / retinyl esters** | **BLUNT signal (single abstract)** | **0.15** | 32846153; ATBC/CARET are harm on **incidence**, not alkylator response |

**Counts (11 leads):** **BLUNT-direction: 2** (rows 1, 11) + **HAZARD-unresolved: 1** (row 3) · **PROTECT: 1** (row 4) · **UNSUPPORTED: 1** (row 2) · **UNEXAMINED: 6** (rows 5–10) · **UNTOUCHED (examined and neutral): 0.**
**Nothing in this track has been examined and found neutral.** Every alkylator datum that exists is **non-ifosfamide** (cyclophosphamide/4-HC, doxorubicin, melphalan, temozolomide, paclitaxel), **non-round-cell** except row 4 (Ewing, mouse), and **abstract-level**.

**Concentration mismatches carried (mandatory):** active ATRA in Ewing SK-ES-1 cells was **5–10 µM** in the full text read on night 15 (v6) — **the abstract does not state it and I did not re-read it tonight `[VERIFY]`** — against endogenous serum all-trans-RA **≈ 4.5–5.1 nmol/L** (12512741) and a **pharmacologic ATRA peak of 28.6–513.0 nM in 14 children with APL on a reduced schedule** (12652617): **≈ 10–350× below** the cell-active range at best, **≈ 1,000–2,200×** for the endogenous level. Dietary retinoid is three orders short. Butyrate: **mM in vitro vs µM systemic**. 1,25-D3 in 42598195: concentration not in the abstract.

---

## 9. Forward Hypotheses (not in the literature; each with a falsifier; tagged `Theoretical` / `Mechanistic`, never dressed as evidence)

### `[Forward Hypothesis FH-N20.1]` — p21 is the convergence node, and a durable p21-gated exit antagonises WEE1 inhibition in the CCNE1-high state
*Statement.* In a CCNE1-high, replication-stressed CIC::DUX4 cell, three levers — POLE loss (40760094), p300/CBP inhibition (34642317) and a retinoid (p21 ↑ in Ewing SK-ES-1, 38785514) — converge on **p21-gated exit**. Because p21 inhibits CDK2–cyclin E directly, the arrest does not need the CDK4/6–RB axis (cf. *CDK4* low, *CCND1* low on the branch) and **removes the S/G2 population a WEE1 inhibitor kills**. Prediction: **concomitant** exit induction *reduces* WEE1-inhibitor killing; **a reversible exit followed by release** *increases* it (the 28619757 logic); **a durable exit never releases**, so only the antagonism is observable.
*Design.* A CDS line (or the doxycycline-inducible mouse line of 41299516) × {retinoid, p300/CBP inhibitor (HAT-directed and bromodomain), vehicle} × {WEE1 inhibitor concomitant, WEE1 inhibitor after washout, none}; readouts EdU/DNA-content, CDK1-pTyr15, γH2AX, p21 (with *CDKN1A* knockdown arm), caspase-3/7. Report `n_lines` **and** `n_patients` (ADR-0033).
*Falsifier.* WEE1-inhibitor killing is **unchanged or enhanced** under concomitant exit induction **and** *CDKN1A* knockdown does not change that; or p21 is not induced by the retinoid in a CDS line (then the "convergence" is two levers, not three).
*Why untested.* No differentiation × WEE1/ATR/CHK1 study in any sarcoma was found (§5.4).
`Theoretical`, **0.40** (concomitant antagonism); **D1/D2-contingent** for the CCNE1 rationale, possibly CCNE1-state-contingent instead (38703529, 61.5% of unclassified cases). *Lens:* UNEXAMINED — this is a **checkpoint-axis** hypothesis, not an alkylator one.

### `[Forward Hypothesis FH-N20.2]` — p300/CBP inhibition changes retinoid *availability* as well as retinoid *output*, so the retinoid × p300/CBPi interaction is non-monotone
*Statement.* *Cyp26a1*, the RA-clearing enzyme, is induced through a RARE enhancer that needs liganded RAR/RXR, **p300 recruitment and H3K27ac** (42810684). A p300/CBP inhibitor should therefore **blunt RA-induced *CYP26A1* induction**, lowering clearance and **prolonging intracellular RA** while *also* lowering RARE-driven output at other targets. Net effect on any RA readout is therefore **time- and target-dependent**, which is a *second* reason that a single-timepoint co-treatment can be misread as either additivity or antagonism.
*Design.* The `CONFLICT-2` co-treatment (§3.3) with **time-course** readouts for *CYP26A1*, *CYP26B1* and *DHRS3* (RA-feedback genes) against *RARB*/*CRABP2* (output genes), and intracellular RA by LC-MS if available. **Caveat that must be built in:** *CYP26A1* and *CYP26B1* sit **at the floor** in the one CDS perturbation series (`GSE165729`, control < 1 FPKM), so a CDS line may not express the feedback arm at all — the first read is whether RA induces it.
*Falsifier.* RA-induced *CYP26A1/B1* induction is **unaffected** by catalytic p300/CBP inhibition, **or** is not inducible in the CDS line.
*Why untested.* No p300/CBPi × retinoid experiment exists (§3.1). `Mechanistic`, **0.20**; **D1/D2-contingent**. *Lens:* UNEXAMINED.

### `[Forward Hypothesis FH-N20.3]` — the retinoid's alkylator call splits into an ALDH-dependent and an ALDH-independent component, separable with palifosfamide *(a refinement of night 17's FH-3, which did not include the ALDH-bypass control)*
*Statement.* The retinoid's effect on **activated-oxazaphosphorine** killing = (a) an **ALDH-dependent component** — RA *lowers* ALDH1A1/3A1 activity post-translationally in the cells that express them (15470086) → **sensitises** — **plus** (b) an **ALDH-independent component** — G1/p21 exit and a CBP-dependent Ape/Ref-1 survival signal → **blunts** (17256134; 24416428). **Palifosfamide** (isophosphoramide mustard, formed *after* the aldehyde step; 19224214) isolates (b) alone. In ALDH1A1/3A1-**null** cells (2 of 3 CIC-branch lines for *ALDH1A1*; 14/14 tumours for *ALDH3A1*), (a) has nothing to act on and the net call is **(b), i.e. BLUNT**; in ALDH-expressing cells the call is **the sum**.
*Design.* Isogenic ± *ALDH1A1* and ± *ALDH3A1* round-cell lines (Ewing and CDS, `n_lines` and `n_patients` reported) × retinoid ± × {an activated ifosfamide-class species (mafosfamide, or 4-hydroxy-ifosfamide as stability allows), palifosfamide}; EdU for the exit readout; ALDEFLUOR activity for the enzyme arm; *ALDH1A3* measured as well (its role on aldophosphamide is **not established** and it is high in two CIC-branch lines).
*Falsifier.* The retinoid's effect on the activated-oxazaphosphorine **equals** its effect on palifosfamide in ALDH-expressing cells (the ALDH-dependent component is nil) **or** the retinoid has no effect on palifosfamide killing (the ALDH-independent component is nil — then the whole hazard H-RET reduces to the ALDH arm, and §2.3's two other channels die).
*Why untested.* No ifosfamide-specific retinoid study exists; the ALDH-bypass control has not been used for this question. `Theoretical`, **0.30**; **fusion-agnostic in mechanism, UNCHECKED on the CIC branch**; ALDH1A1 status is **heterogeneous in tissue (range to 10.47)**, so the call is **tumour-specific, not branch-wide**. *Lens:* this *is* the lens question.

### `[Forward Hypothesis FH-N20.4]` — the HDACi arm, V3's one PROTECT entry, may carry its own ALDH-up hazard
*Statement.* TSA raised ***RALDH2*/*RALDH3*** (retinal-dehydrogenase) expression in rat pituitary cells and a **HAT inhibitor blocked it** (26654743): HDAC inhibition → **acetylation-dependent *ALDH1A* induction**. If the same holds in round-cell sarcoma and the induced isoforms include *ALDH1A1*/*ALDH3A1*, then the class that looks **PROTECT** (romidepsin + IE, 41463266) carries an **ALDH-up BLUNT sub-hazard** that the 41463266 xenograft would have *averaged over*, and the induction would itself be **p300-dependent** — a third face of `CONFLICT-2`.
*Design.* Round-cell lines ± class-I HDACi ± catalytic p300/CBPi; ALDEFLUOR and RT-qPCR of *ALDH1A1*, *ALDH1A3*, *ALDH3A1*, then mafosfamide or 4-hydroxy-ifosfamide killing ± an ALDH1A1 inhibitor.
*Falsifier.* HDACi **does not raise** *ALDH1A1/1A3/3A1* activity in round-cell lines, **or** raises it with no change in activated-oxazaphosphorine killing.
*Why untested.* The located HDACi × ALDH datum is a rat pituitary line, `Mechanistic`, **P4**. **0.15.** *Lens:* UNEXAMINED.

### `[Forward Hypothesis FH-N20.5]` — differentiation agents and WEE1/Myt1 inhibitors act on **different persister sub-states** and should not be assumed additive
*Statement.* **43187590** describes a persister state — **endocycling, G2-checkpoint-held by WEE1/Myt1** — that is **not** the quiescent G0/G1 state `CASE-BASELINE.md` §4 assumes. A durable differentiation/exit programme drives cells toward **quiescence/post-mitosis** and **away from** the WEE1/Myt1-dependent state; the two agent classes would therefore hit **different** reservoir sub-states, and *neither* result predicts the other's.
*Design.* A round-cell line (Ewing and CDS) after an IE-class genotoxic exposure; flow DNA content (> 4N, EdU+ = endocycling) and p21/Ki-67 (quiescent) to **partition the surviving fraction**; then ± WEE1/Myt1 inhibitor and ± exit agent on each sub-fraction.
*Falsifier.* Round-cell persisters show **no endocycling fraction** (the 43187590 state does not occur here), **or** a retinoid reduces the endocycling fraction **and** its WEE1-inhibitor sensitivity in parallel.
*Why untested.* No round-cell persister model was located (§5.2). `Theoretical`, **0.25**; **fusion-agnostic in mechanism, UNCHECKED** in round-cell lines. *Lens:* **UNEXAMINED.**

---

## 10. What I could not establish — and the red-team pass (one pass, recorded)

**Red-team pass (`sarcoma-pre-output-check` Part D):**
1. **Load-bearing assumption.** That **retinoid-induced G1/p21 exit** actually occurs and *protects* in this phenotype. The only Ewing datum is **one cell line** (SK-ES-1, 38785514) and the protection datum (17256134) is prostate/colon with a different cytotoxic. If wrong, §2's ALDH-independent channels weaken and the whole hazard drops toward the ALDH arm alone — which I have already shown is wrong-signed. **The hazard therefore sits at 0.30 on a thin base, and I say so.**
2. **Disconfirmation searched for as hard as support.** I searched specifically for a *retinoid-induced ALDH rise* (two PubMed pools, 200 + 46 records) **and found none in tumour cells; I found the opposite** (15470086, 16614850, 32293355) and **I let that overturn the night-17 arrow rather than defending it.** I also searched for retinoid *sensitisation* of oxazaphosphorines and found one model-selective positive (38350880, tretinoin pretreatment + cyclophosphamide, one of several murine models; the authors **deprioritise it**) and one weak cell result (38167952, ATRA + cyclophosphamide, oropharyngeal NO3 cells, abstract-level).
3. **Alternative outside my lane.** The best rival to "retinoid blunts via G1 exit" is **"host CYP induction changes oxazaphosphorine activation/exposure"** (retinoids raise CYP3A4/CYP2B6 mRNA in hepatocytes; 35545255, n = 3 donors) — a pharmacokinetic axis that belongs to V1/V2 bioavailability, not V3. **Flagged for the orchestrator, not advanced.** A second: a **senolytic/clearance route** after p300/CBP-inhibitor senescence (39367409) is not differentiation.
4. **Flip test.** If the p300-dependence of retinoid output (P-a) is wrong, `CONFLICT-2` shrinks to a nuisance, but the **asymmetry conclusion survives** (it rests on evidence weight, not on antagonism) and §2 is **unaffected** (it rests on the retinoid, not on p300).
5. **Steer audit.** The brief instructed me to carry the ALDH mechanism as concrete and as the lead hazard. **I tested it, found its sign unsupported, and kept it as the lead hazard on the strength of the *class* of concern and the test it demands, with its sign corrected.** I did not suppress the correction to honour the framing.

**What I could not establish (numbered):**
1. **Any retinoid × ifosfamide datum.** Every alkylator datum is cyclophosphamide/4-HC, doxorubicin, melphalan, temozolomide or paclitaxel. **None is ifosfamide.** Whether ALDH1A1/3A1 detoxify *aldo-ifosfamide* with the same kinetics as aldophosphamide was **not established in anything fetched**.
2. **Whether a retinoid raises or lowers ALDH activity in a round-cell sarcoma cell.** No such measurement exists in what I found. The *ALDH1A1* tissue range (2.46–10.47, 14 tumours) is a **range**; how many tumours read high, and the tissue's stromal contribution, are not in the sources. **Not stated as uniformly high or uniformly low.**
3. **ALDH1A3's role on aldophosphamide.** Unestablished; it is high in two of three CIC-branch lines.
4. **`CONFLICT-2`:** no pharmacological test; HAT-vs-bromodomain mode (the iP300w/inobrodib mismatch recorded on night 17, `L-V3-IP300W-DOMAIN-MISMATCH`) remains **unresolved**.
5. **Which persister state this phenotype's reservoir occupies** (§5.2) — `UNEXAMINED`.
6. ***CDKN1A* (p21) and *TP53* status on the CIC branch** — not looked at. FH-N20.1 depends on both.
7. **Whether the WEE1 premise is CCNE1-state- or fusion-contingent** — a 13-case IHC (38703529) at abstract level; `[VERIFY]`.
8. **The Ewing n in 42316073** and the **concentration** in 42598195 — not in the abstracts.
9. **38785514's RA concentration (5–10 µM)** — carried from a night-15/v6 full-text read; **not re-confirmed from the abstract tonight `[VERIFY]`.**
10. **Full text** of every paper above; all mechanism statements are abstract-level. **37406967, 31904486, 43187590 and 17256134 in particular drive §2.3 and §5 and are abstract-sourced.**
11. **The 7-vs-9 discrepancy** on the named-inhibitor × retinoid query (§3.1) — not reconciled.
12. **Regulatory status** of every retinoid, HDACi and palifosfamide; **EU CTIS, ChiCTR, UMIN** not searched; **results of `NCT00217412`** not read.
13. **PMID 41554678** (CanSaRCC): the abstract's response counts were noted, **not interpreted**; whether it triggers `CASE-BASELINE.md` §8's last row is open.
14. **A person-level statement of any kind** — none was attempted and none is licensed (`SCOPE.md`).

---

## 11. Chemo-interaction screen (`sarcoma-chemo-interactions`) and computation named for the lead

*Pharmacology as literature; **not** applied to any individual's regimen. Questions about a real regimen belong with the treating oncologist and the hospital pharmacist, who hold the medication list, organ function, cycle timing and the authority to act.*

### 11.1 Screening lines

```
Retinoids (isotretinoin / ATRA) — chemo screening:
  CYP3A4/CYP2B6: in human hepatocytes (n = 3 donors) 13-cis-RA, atRA and 4-oxo-13-cis-RA INCREASED CYP2B6 and CYP3A4 mRNA and
          DECREASED CYP1A2, CYP2C9, CYP2D6, OATP1B1 mRNA, concentration-dependently (35545255); in 33 acne patients isotretinoin raised
          a CYP3A-activity marker modestly (37864393). Consequence for oxazaphosphorine activation: NOT studied in any fetched source.
  P-gp / ABC: review — retinoids/rexinoids/carotenoids can reduce ABC-transporter expression/function in vitro; in vivo/clinical
          validation lacking (41303640)
  ROS-axis: fenretinide is ROS-generating (carried 32144381); retinol palmitate lowered CPA/DOX cytotoxicity in S-180 mouse cells (32846153)
  ALDH axis (tumour AND host): RA lowered ALDH1A1/3A1 activity and raised 4-HC toxicity in lung lines (15470086; 16614850); erythrocyte
          ALDH-1 contributes to systemic aldophosphamide detoxification (9394035); NO tumour-cell source for a retinoid-driven ALDH rise (§2.2)
  Other: ATRA clearance is CYP-inducible; plasma levels fall on continuous oral dosing (8230282); exposure-lowering class (skill axis 9)
          NOT screened for retinoids — out of scope for this output
  Citation: 35545255, 37864393, 41303640, 32846153, 15470086, 16614850, 9394035, 8230282
Vitamin D (calcitriol / D3) — chemo screening:
  CYP3A4: 1α,25(OH)2D3 increased hepatic CYP3A4 expression in human hepatocyte models in vitro (35184385); VDR transactivates CYP3A genes,
          species- and organ-specific (31867158) | P-gp: not screened in a source read for this output | ROS-axis: not an antioxidant at dietary level in any
          source read | Other: SOLARIS (42545685) — high-dose D3 with chemotherapy, no benefit | Citation: 35184385, 31867158, 42545685
Butyrate — none found in the sources checked (the PubMed pools in §13); no CYP/P-gp source fetched. Not a screened negative.
Ginger (ALDH1A1 ↑ in Caco-2, 33132350) — CYP3A4/P-gp/ROS-axis: not screened — out of scope for this output; recorded only as an ALDH1A1-raising food component.
HDAC inhibitors (romidepsin, vorinostat) — CYP/P-gp: not screened — out of scope (Epigenetic specialist owns the class).
Isolated β-carotene / retinyl esters — ROS-axis: the documented harm is on lung-cancer INCIDENCE in smokers (ATBC, CARET); the alkylator-response signal is
          one abstract-only mouse-cell study (32846153).
```

### 11.2 Computation I name for the lead and did **not** run (Sim 52's resources; declare everything in the script before the run — ADR-0030)

*Purpose:* put a number on §2.2 A3 and on the WEE1 premise **without** a CRISPR claim on the CIC branch. *Suggested, not mandated:*
- **(a) ALDH × oxazaphosphorine-class sensitivity.** Among round-cell lines with **both** an expression value and a drug-response value, report the partial association of *ALDH1A1*, *ALDH3A1* and *ALDH1A3* with sensitivity to any oxazaphosphorine-class agent **actually present** in the resource (cyclophosphamide needs activation, so a resource may lack a usable analogue — **if none is present, record `NOT RUN` with the reason, do not substitute**). Declare estimator, detection floor (≈ 2.15 on the tissue array scale; ≈ 0.14–0.16 on the DepMap log2(TPM+1) scale), pseudocount (none, per Sim 40/49), **`n_both`** (ADR-0031), **`n_lines` and `n_patients`** (ADR-0033; the CIC branch is 3 lines, 2 patients, so any CIC sentence is an n ≈ 2 sentence), and the labelling resource (ADR-0032; **do not** call `TE441T` CIC-DUX4 or non-CIC-DUX4).
- **(b) Retinoid-class response vs the retinoid machinery.** Association of tretinoin/isotretinoin/fenretinide sensitivity (if present) with *RARA*, *RXRA*, *NRIP1*, *CYP26A1/B1*, *CDKN1A* — **Ewing-proxy P1** unless the CIC subset is split out.
- **(c) WEE1 premise state.** *CCNE1*, *WEE1*, *CDKN1A*, *TP53* status vs adavosertib/azenosertib sensitivity, split by branch where `n_both` ≥ the declared floor; state that **every CRISPR-derived WEE1 number is an Ewing-proxy P1 number**.
**Pre-registered kills worth declaring:** (a) dies if *ALDH1A1*/*ALDH3A1* show no association with any oxazaphosphorine-class sensitivity at an adequate `n_both`; (c) dies if *CCNE1* does not associate with WEE1-inhibitor sensitivity in the pooled set.

---

## 12. PROPOSED REGISTER ROWS (proposals only — I did not edit `leads-register.md`, `findings-ranking.md`, `sims/00-INDEX.md` or `handoff/HANDOFF.md`)

*Independence column follows the register's rule: a night counts as independent only if data, method, assumption or direction differs.*

| Row | Lead | Night | Confidence & basis | Tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **`L-V3-RET-ALDH-SIGN`** *(NEW; a correction row — see Row 2 below)* | The carried arrow **"retinoid → ALDH1A1/3A1 ↑ → oxazaphosphorine detox" is not supported as written; its only direct test (15470086, 16614850) is opposite-signed.** Operates in this phenotype's tumour cells | 20 | **0.15.** `UNSUPPORTED` (named PubMed searches, 200 + 46 records, found no tumour-cell retinoid-driven ALDH rise); **0.25** for the opposite arrow | `Mechanistic` (the induction arm) / `Preclinical-Cell` (the opposite) · P4 | **YES — direction** (a falsification attempt on a carried hypothesis) | an ALDH1A1/3A1 **activity** rise on retinoid exposure in a round-cell line **and** a ≥ 2-fold shift in an activated-oxazaphosphorine IC50 | `EXPLORING`, night 1. ⚠ **Annotates `leads-register.md`'s night-17 flag 2 and `v3-summary-v7.md` §9.3's last paragraph.** *(The carried arrow's own row, if one exists, should not be killed — only its sign corrected.)* |
| **`L-V3-RET-ALKYLATOR-HAZARD`** | **Class-level BLUNT concern for a retinoid on the oxazaphosphorine response survives through ALDH-independent channels** (G1/p21 exit; CBP-dependent Ape/Ref-1; retinol palmitate); **net direction** BLUNT | 20 | **0.30** (unchanged from n17's `[0.30 / 0.25 / 0.45]` partition → **0.30 / 0.20 / 0.50**) | `Mechanistic` · P4 | `NO — same run of reasoning`, adds channel **17256134** (new data) → partly independent on **Data** | **FH-N20.3**: retinoid effect on **palifosfamide** killing = effect on activated-oxazaphosphorine killing in ALDH-null cells → the ALDH-independent channels are nil | `EXPLORING`, night 1 · **HAZARD, forward-lane** |
| **`L-V3-CONFLICT2-NOMOVE`** | `CONFLICT-2` unchanged: **no pharmacological p300/CBPi × retinoid test; 0 new records 2026-12-20 → 12-31; 7 records on the named query** | 20 | P-a **0.80**; P-b **0.55**; P-e **0.10**; concern not dismissable **0.70** — all unchanged | `Mechanistic` · P4 | **NO — same query set, one re-run** (counts as one repeat, not a night) | a co-treatment in a CDS line showing additivity/synergy on an RA readout | stays `EXPLORING`, **forward lane only** |
| **`L-V3-VOCAB-PROTECT`** *(a process finding, not a biology row)* | **Night 17 used "PROTECT" in opposite senses** (tumour protected = BLUNT; response protected). Several "UNTOUCHED" calls were absence-of-test = **UNEXAMINED** | 20 | **0.95** (read directly from the two files) | — | — | — | `OBSERVATION` — **needs an orchestrator decision on the lens vocabulary** |
| **`L-V3-DIFF-WEE1-GAP`** | Differentiation × WEE1/ATR/CHK1: **no study located**; reversible G1 arrest primes WEE1i sensitivity on release (28619757, 36603130), so antagonism is **schedule-dependent**, not a rule | 20 | **0.40** concomitant antagonism / 0.25 release-sequenced synergy / 0.35 neutral | `Theoretical` | — | FH-N20.1 falsifier | `EXPLORING`, night 1 · **forward lane**; **D1/D2-contingent or CCNE1-contingent** |
| **`L-V3-PERSISTER-DUALSTATE`** | The persister reservoir may be **two** states (quiescent G0/G1; endocycling WEE1/Myt1-dependent, 43187590); the baseline's §4 assumes one | 20 | **0.25** that the round-cell reservoir includes the endocycling state | `Theoretical` | — | FH-N20.5 falsifier | `EXPLORING`, night 1 |
| **`L-V3-HDACI-ALDH`** | The HDACi PROTECT entry may carry an ALDH-up sub-hazard (26654743) | 20 | **0.15** | `Mechanistic` · P4 | — | FH-N20.4 falsifier | `EXPLORING`, night 1 |

**Updates to existing rows (proposed):** `L-D1-RETINOID-ANTAGONISM` — **no change**; append "night 20: 0 new tests; 42810684 supports P-a at an endogenous RARE enhancer". `L-D1-VDR-AXIS` — append 42598195 (RD-ES, no viability effect). `L-V2-ALDH-ABSENT-CIC` — append that **a retinoid's call depends on the ALDH state it would find** (FH-N20.3) and that **ALDH1A1 is not uniformly absent: tissue range to 10.47**. **Findings-ranking:** the V3 differentiation row's feasibility band is **F3 · R0** for this disease (the n17 summary's merged table says F4 for p300/CBP; the band text defines F4 as *discontinued/withdrawn/on hold*, which does not describe a recruiting haematology programme — **the lead's call, not mine**).

---

## 13. Verification, grounding and bibliography

**Verification record.** All PMIDs below were returned by `scripts/pubmed_fetch.py` (NCBI E-utilities) **this session**; the 49 carried from night 17 that I rely on were re-fetched by `[uid]` query and **all 49 resolved, 0 flagged** by the script's retraction/erratum prompt (a prompt to look, not a clearance). Records fetched this session that I **read and used**: 15470086 · 16614850 · 24416428 · 9394035 · 19224214 · 38504218 · 38350880 · 38167952 · 32846153 · 32293355 · 29073082 · 26654743 · 33132350 · 29235036 · 17256134 · 31904486 · 37406967 · 28619757 · 36603130 · 35315355 · 38703529 · 40760094 · 43187590 · 43046312 · 42270776 · 39962391 · 40478628 · 34642317 · 42810684 · 42316073 · 42598195 · 40269875 · 41815915 · 22293175 · 39276936 · 42600063 · 41554678 · 38785514 · 41463266 · 41299516 · 40633623 · 37092726 · 8127329 · 8602180 · 42545685 · 40759300 · 12512741 · 12652617 · 8230282 · 35545255 · 37864393 · 41303640 · 35184385 · 31867158 · 21755593 · 41957177 *(title/abstract-level only)*.
**Titles seen but not read (not relied on):** 33550205, 21818590, 41771575, 38283216, 42907504, 42156088, 41279843, 41575738, 43012345, 42312950, 41096939, 39796220.
**Unresolvable identifiers printed: 0.** NCT ids come from the ClinicalTrials.gov v2 API, accessed 2026-12-30 (§6).
**Named claims with no direct citation:** (i) *NRIP1* ≡ RIP140 (alias, taken from the Sim 40 annotation, not a fetched source); (ii) the 5–10 µM RA figure for SK-ES-1 (carried from a prior full-text read) — `[VERIFY]`.

**PubMed queries run (E-utilities, `--require-abstract` unless stated; 2026-12-30):**
`ret_ewing` retinoid terms × (Ewing | round cell | CIC-DUX4 | CIC::DUX4 | CIC-rearranged | rhabdomyosarcoma | sarcoma), 192 · `diff_ewing` differentiation × (Ewing | round cell sarcoma | CIC-DUX4 | CIC::DUX4 | CIC-rearranged | EWS-FLI1) × (therapy | induce | agent), 198 · `ald` (ALDH1A1 | ALDH3A1 | ALDH1A3 | aldehyde dehydrogenase) × (ifosfamide | cyclophosphamide | oxazaphosphorine | mafosfamide | 4-HC | aldophosphamide), 182 · `ald_ret` ALDH × retinoid × (cyclophosphamide | ifosfamide | chemoresistance | chemosensitivity), 20 · `a1` ALDH × (induc* | upregulat* | transactivat*) × (retinoic acid | retinoid | ATRA | RARE), 200 · `a2` ALDH × retinoid × (chemoresist* | cyclophosphamide | 4-HC | mafosfamide), 46 · `p300ret` (p300 | CBP | CREBBP | EP300) × retinoid × (inhibitor | degrader | named inhibitors), 199 · `named` the night-17 named-inhibitor × retinoid vocabulary (no `--require-abstract`), **7** · `wee1` (WEE1 | adavosertib | G2/M checkpoint | replication stress) × (Ewing | CIC-DUX4 | round cell), 43 · `wee1diff`, 14 · `w1` WEE1 × (quiescen* | G1 arrest | cell cycle exit | slow-cycling | persister | senescen*), 59 · `w2` WEE1 × CDK4/6, 38 · `w3` WEE1/CHK1/ATR × (retinoic acid | retinoid | differentiation therapy | vitamin D), 11 · `w4` CCNE1 × CIC, 8 · `w5` retinoid × (WEE1 | CDC25 | G2/M | replication stress | CHK1) × cell cycle, 150 · `w6` retinoid × (ifosfamide | cyclophosphamide | oxazaphosphorine | alkylating) × (ALDH | resistance | sensitiz*), 25 · `w7` (Ewing | CIC | round cell) × (persister | drug-tolerant | slow-cycling | quiescen* | dormancy), 150 · `w8` ALDH × (Ewing | round cell | CIC | RMS | STS), 11 · `vitd` 197 · `hdac` 23 · `pparg` 118 · `cic_new` (any CIC-rearranged, 273).
**Not searched (ADR-0026):** full text; Europe PMC and bioRxiv by direct query (PubMed's own bioRxiv indexing only); conference abstracts; patents; company pipelines; non-English literature; EU CTIS / ChiCTR / UMIN.

### 13.1 Grounding (`scripts/openmed_ner.py --team v3-differentiation`)

`scripts/openmed_ner.py --team v3-differentiation` **ran, exit 0** (models `oncology_detection_superclinical`, `chemical_detection_pubmed`; run on this file's text) → **2,398 spans** written to `simulation-output/v3-hot-patching/n20/differentiation-grounding.tsv`. **All 39 key entity strings I checked** (retinoic acid, ATRA, isotretinoin, fenretinide, bexarotene, *ALDH1A1*/*ALDH3A1*/*ALDH1A3*, ifosfamide, cyclophosphamide, trofosfamide, palifosfamide, melphalan, doxorubicin, etoposide, vincristine, WEE1, adavosertib, CHK1, *CCNE1*, *CDKN1A*, p21, p300, CBP, vorinostat, romidepsin, vitamin D, butyrate, β-carotene, CYP3A4, CYP26A1, pioglitazone, rosiglitazone, PPAR, CIC-DUX4, EWS-FLI1, *RARA*, *NRIP1*, *POLE*) matched at least one span under a **loose substring match**. **Grounding confirms recognised terms only — it is not fact-checking, not tiering, and not verification.** Research-assist ranking (`research_models.py`) was **not** used.

### 13.2 Bibliography — every PMID printed in this file, by role

**ALDH / oxazaphosphorine / host:** 15470086 · 16614850 · 9394035 · 19224214 · 38504218 · 32293355 · 29073082 · 26654743 · 33132350
**Retinoid × cytotoxic / p300:** 24416428 · 17256134 · 32846153 · 38350880 · 38167952 · 42810684 · 29235036 · 40633623 · 21220944 · 9607768 · 9620851 · 14581481 · 41279630 *(bioRxiv preprint)*
**CIC-DUX4 / Ewing / round-cell:** 40760094 · 35315355 · 38703529 · 34642317 · 41299516 · 37092726 · 38785514 · 41463266 · 40478628 · 31025088 · 40269875 · 42316073 · 42598195 · 42600063 · 41554678 · 41957177 · 21755593 · 17700534 · 32144381
**WEE1 / checkpoint / persister:** 43187590 · 43046312 · 42270776 · 39962391 · 28619757 · 36603130 · 31904486 · 37406967
**Differentiation off-entity:** 22293175 · 39276936 · 41815915
**Dietary / host pharmacology:** 8127329 · 8602180 · 42545685 · 40759300 · 29397557 · 12512741 · 12652617 · 8230282 · 35545255 · 37864393 · 41303640 · 35184385 · 31867158 · 43014140
**Registry (2026-12-30):** NCT07355855 · NCT06528769 · NCT04068597 · NCT07772024 · NCT03568656 · NCT06403436 · NCT00217412 · NCT04308330 · NCT06820957 · NCT06414434 · NCT04833582 · NCT00898755 · NCT02095132 · NCT00112463

*End of file. Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a testing or treatment recommendation.*
