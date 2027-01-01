# V3 — PROTAC / ASO Specialist (Clinical / Experimental Track) — night 22 (2027-01-01)

**Clinical / Experimental — not naturally achievable; for awareness only.**

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or treatment
> recommendation.** `SCOPE.md` is normative: the unit of analysis is a **disease phenotype, not a person**. Nothing here
> assesses any individual's regimen, gives a dose, or tells anyone to start, stop, delay, substitute, sequence or time any
> therapy. **A registered trial is a REGISTRY FACT, never an access route for anyone — eligibility is decided by that
> trial's investigators and by no one else.** Any dose quoted below is **what a named study administered to a named
> species by a named route**, cited as literature.

**Role:** PROTAC / ASO Specialist, V3 (Hot Patching). Extends, does not regenerate, `n20/clinical-experimental.md`
(night 20) and `v7/clinical-experimental.md` (night 17). **No existing artifact was edited.** Era B. Driver **unresolved**:
D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs overlapping (Sim 13). D1 is not reported as leading and
"not CIC-DUX4" is not written anywhere. Scope limit obeyed: **published constructs and registered trials only**.

Access stamp for every live read below: **2027-01-01, UTC, ~00:15–00:50** (ClinicalTrials.gov API v2, Federal Register API,
UniProt REST, Europe PMC REST, gnomAD API, NCBI E-utilities via `scripts/pubmed_fetch.py`, Frontiers article page).
Perishable from **2027-01-02**.

---

## 1. Summary, confidence, headline

**Summary.** Covers: (1) what a non-oncologic wild-type-EWSR1 suppression paper (PMID 43260318) does and does not say about the
tolerability of a FET-directed degrader or ASO, set against the genetic-loss literature and one human FET-knockdown precedent;
(2) two ALS structural-biology **preprints (NOT PEER REVIEWED)**; (3) a live re-read of every registry / regulatory status the
file leans on; (4) a BLUNT / PROTECT / UNTOUCHED / UNEXAMINED call per candidate. Excludes: any construct not in a paper or a
registered trial; any DepMap/GDSC computation; the checkpoint-kinase axis (Synthetic-Lethality's); anything about an individual.

**Confidence: medium.** Registry/regulatory reads are first-hand and dated (high). The EWSR1 paper was read in **full text**
(Frontiers page), but every *other* biology claim is abstract-level from other tissues and species. The tolerability call is a
**judgment over heterogeneous mouse / human-genetics / human-CNS evidence** — the probabilities below are calibrated judgments,
**not computed quantities**.

**Headline, ordered by weight:**

1. **PMID 43260318 does NOT lower the on-target-off-tumour concern for a FET-directed degrader/ASO, and its weight on that
   question is ≈ 0.** Confidence **0.85**. Four reasons, all from the full text: (i) the "EWSR1 inhibitor" is a **small molecule,
   compound 6k (MedChemExpress HY-154979), not a genetic knockdown**, and the authors state its selectivity is "not fully
   characterized" and that reduced EWSR1 expression "does not independently demonstrate direct target engagement"; (ii) the
   mouse design has **three arms — Control, CCl₄ model, CCl₄ + inhibitor — and no inhibitor-alone arm**, so normal-tissue
   tolerability was never measured; (iii) the only genetic arm is **siRNA in a human hepatic-stellate cell line (LX-2), in
   vitro**; (iv) the paper's own highlight is that **EWSR1 is *up*-regulated in fibrotic liver and activated stellate cells**, so
   the experiment lowers an *induced* level, which is not the situation of a degrader in healthy tissue. §2.
2. **The concern stays material, and the evidence that keeps it so is older and genetic.** Germline/conditional *Ewsr1* loss
   in mice gives pre-B-cell arrest, meiotic failure, premature senescence and **ionising-radiation hypersensitivity**
   (PMID 17415412), haematopoietic-stem-cell senescence (PMID 21030557), brown-fat lineage arrest (PMID 23987512), mitochondrial
   loss via PGC-1α degradation (PMID 25918410), and male sterility with post-pachytene deletion (PMID 34100066); and human
   population genetics shows **loss-of-function depletion in *EWSR1*, *FUS* and *TAF15*** (gnomAD LOEUF 0.238 / 0.127 / 0.475).
   Counter-weights are real and are stated in §2.3 (a *conditional* B-cell deletion is benign at baseline, PMID 35921433; and a
   **FUS-directed ASO has lowered wild-type FUS in human CNS with a tolerable short-term profile**, PMID 40414239, PMID 35075293,
   but intrathecally, in a fatal disease, in 12 people).
3. **The two PREPRINTS (NOT PEER REVIEWED) give no concrete handle and need no simulation.** Both are computational (MD /
   docking), both are FUS-specific, neither mentions a fusion oncoprotein. **One small structural-logic observation** —
   independent of the preprints, from live UniProt — is recorded in §3.3 and is the only thing worth carrying.
4. **Perishable-status re-read (§4):** TT125-802 `NCT06403436` **COMPLETED** (confirmed; unchanged since night 20); tazemetostat
   **FDA approval withdrawn as of 2026-06-22** confirmed **from the Federal Register API itself, not openFDA**. One *new*
   registry finding: **ION363 is registered and the FUSION phase-3 is ACTIVE_NOT_RECRUITING** — the only registered
   FET-family-lowering oligonucleotide, in ALS (§5).
5. **A name-collision hazard, recorded so nobody chases it:** `NCT07695311` is titled "**EWSR1 Immunotherapy**" but is an
   **mRNA-LNP fusion-peptide vaccine** that requires a confirmed EWSR1-FLI1/ERG/WT1 breakpoint — it does **not** target wild-type
   EWSR1 and is `fusion-confirmed only` (§5).

---

## 2. QUESTION 1 — the wild-type EWSR1 suppression paper, and what it means for FET-directed tolerability

### 2.1 Identity and provenance

| Field | Value (as read) |
|---|---|
| Paper | Zhang S, Wang C, Luo G, Mutalib MA. *EWSR1 suppression limits the development of experimental liver fibrosis and attenuates hepatic stellate cell activation and fibrosis-associated responses.* **Front Pharmacol** 17:1930327 |
| **PMID** | **43260318** — returned by NCBI E-utilities this session via `scripts/pubmed_fetch.py --query '43260318[uid]'` (1 record, abstract present, 0 retraction flags) |
| DOI | 10.3389/fphar.2026.1930327 |
| Dates | Frontiers page: **published 16 December 2026**. The brief's "2026-12-31" is the Europe PMC surfacing date (`MED/43260318`), not the publication date — recorded so the two are not conflated. |
| Read depth | **Full text** (Frontiers article page, fetched 2027-01-01). Europe PMC reports `inPMC = N`; the Europe PMC URL in the brief returns only the abstract. **Supplementary tables not read.** |
| Evidence tier | `Preclinical-Animal` (mouse, small-molecule) + `Preclinical-Cell` (human LX-2 line, siRNA). Not a degrader, not an ASO. |
| Peer-review status | Peer-reviewed journal article, no retraction flag. **Single group; 0 citations per Europe PMC at read time.** |

### 2.2 What it measured — species, route, model, numbers (kept attached)

- **Animal model:** male **C57BL/6 mice, 6–8 weeks old, n = 6 per group**; liver fibrosis induced by **intraperitoneal CCl₄** (2 mL/kg of a 1:4
  CCl₄:olive-oil solution, three times weekly for **6 weeks**). **Agent:** compound 6k, given by **oral gavage** at 10 mg/kg once
  daily **starting concurrently with the first CCl₄ dose** (a *prevention*-timed design, not treatment of established fibrosis).
  Three groups only: Control / CCl₄ model / CCl₄ + inhibitor.
- **Cell model:** **human LX-2** hepatic-stellate cell line, three EWSR1-targeting siRNAs screened, the most effective chosen; TGF-β1 stimulation.
- **Reported effect sizes (means from the text; these are *efficacy* numbers in a disease model, not safety numbers).** I computed
  "fraction of the disease-induced gap closed" = (model − treated)/(model − control):

| Endpoint (mouse, oral, CCl₄ model) | Control | CCl₄ model | CCl₄ + 6k | Gap closed (computed) |
|---|---|---|---|---|
| Liver index (%) | 3.90 | 10.47 | 6.79 | **56%** |
| Serum ALT (U/L) | 29.83 | 142.16 | 86.89 | **49%** |
| Serum AST (U/L) | 31.65 | 138.59 | 83.63 | **51%** |
| Collagen-positive area (%) | 2.21 | 39.43 | 12.46 | **73%** |

  Authors' own limitation, verbatim in substance: the design **"cannot distinguish between direct antifibrotic activity and
  protection against CCl₄-induced injury"**; n = 6, no a-priori sample-size calculation; single model; target engagement not shown.

### 2.3 Does it raise or lower the on-target-off-tumour concern — and by how much?

**Answer: it does not lower it; net effect ≈ 0; I assign it no more than ~5% of the weight of the genetic-loss evidence on this
question.** Calibrated confidence in that reading: **0.85** (0.10 that it should lower the concern modestly; 0.05 that it raises it).

Why the weight is ≈ 0 (each item is independent, so the conclusion is over-determined):

1. **Not a loss-of-function experiment.** Compound 6k was identified by activity-based protein profiling as a *possible* binder
   of EWSR1 (PMID 37294950, J Med Chem 2023, abstract: "might directly bind"; rat bile-duct-ligation and *Mdr2*-knockout mouse
   models). PMID 43260318 itself says off-target effects "cannot be excluded". My confidence that the in-vivo phenotype is
   **EWSR1-dependent: ~0.35** (judgment). If it is not, the paper is silent on EWSR1 loss.
2. **No healthy-tissue treated arm.** "Partially restored body-weight gain" is measured against a CCl₄-injured comparator and is
   not a tolerability endpoint. **Absence of a reported toxicity in an arm that never existed is not evidence of safety.**
3. **The variable was up before it was lowered.** EWSR1 is elevated in fibrotic liver / activated HSCs in this paper, so
   inhibition may be *normalising* an induced level; a degrader in quiescent healthy tissue starts from the baseline level.
4. **Data-quality flag (not an accusation).** Reported SDs on serum and cytokine measures are **implausibly tight for n = 6
   biological replicates**: coefficient of variation = **0.18%** (serum TNF-α 239.27 ± 0.44 pg/mL), **0.35%** (IL-6
   197.52 ± 0.70), **0.47%** (IL-1β 176.96 ± 0.84), **0.56%** (ALP 200.97 ± 1.13 U/L), **0.85%** (ALP 242.49 ± 2.05), **~2%**
   (ALT 142.16 ± 3.06). Liver-weight CVs (8%, 3%) are ordinary. One explanation is technical-replicate SDs reported as biological;
   the paper states "n = 6 biologically independent animals". **Reproducibility is therefore lower than a single-lab, n = 6 paper
   would already warrant** (`Reproducibility` axis: low). `[VERIFY]` against the supplementary data, which I did not read.
5. **The direction of the apoptosis finding is ambiguous for this project.** In the injured liver, inhibition *reduced* Bax and
   cleaved caspase-3 and *raised* Bcl-2 — a less-apoptotic tissue. The paper does not say which cell type, and says so. It is
   **not** evidence of a cell-autonomous anti-apoptotic effect, and it is not evidence against one (alkylator lens, §6).

What the paper *does* add, at low weight: EWSR1 participates in **adult** injury-response signalling (TGF-β/SMAD3,
inflammatory cytokines), so a systemic FET-directed agent would act on adult-tissue programmes, not only developmental ones.
That is a statement about **breadth of physiology touched**, not about harm.

### 2.4 What keeps the concern material — read alongside, all `Preclinical-Animal` unless stated

| Evidence | Species / route / model | What it shows | Caveat |
|---|---|---|---|
| **PMID 17415412** (Li, *J Clin Invest* 2007) | mouse, **germline** *Ews*⁻/⁻ | cell-autonomous pre-B-cell block; spermatocyte meiotic arrest with massive apoptosis; MEF premature senescence; **hypersensitivity to ionising radiation** | germline null, developmental + adult; abstract-level |
| **PMID 21030557** (*Blood* 2011) | mouse, *Ews* ablation in HSPCs | loss of stem-cell quiescence, early senescence, p16(INK4a) induction | abstract-level; effect sizes not read |
| **PMID 25918410** (*PNAS* 2015) | mouse, *Ews*-null | PGC-1α ubiquitination via FBXW7 ↑, mitochondrial abundance ↓ in brown fat and skeletal muscle; β-oxidation genes ↓ in liver | abstract-level |
| **PMID 23987512** (*Dev Cell* 2013) | mouse embryos/newborns | brown-fat lineage arrest (Bmp7 loss) | developmental; may not transfer to adult partial depletion |
| **PMID 34100066** (*Development* 2021) | mouse, **post-pachytene conditional** deletion | **male sterility** (spermatid elongation failure) | fertility is outside anything a chemotherapy-treated patient population can ignore — stated as a tissue risk, not advice |
| **PMID 35921433** (*PNAS* 2022) | mouse, **B-cell-specific** deletion | **no** effect on mature B subsets or basal immunoglobulin; *more* antigen-specific GC B cells after immunisation | the one clearly *benign-at-baseline* conditional phenotype — a genuine counter-weight |
| **PMID 25946189** (*Autophagy* 2015) | *Ewsr1*-KO MEFs and mice | autophagy inhibition via miR-125a/miR-351 → *Uvrag* ↓ | abstract-level |
| gnomAD constraint (API read, `reference_genome: GRCh38`; **dataset version not pinned in my query — `[VERIFY]` version**) | human population | observed/expected predicted-LoF: ***EWSR1* 14/92.1 = 0.152 (LOEUF 0.238, pLI ≈ 1.0)**; ***FUS* 5/82.7 = 0.060 (LOEUF 0.127)**; ***TAF15* 37/102.5 = 0.361 (LOEUF 0.475)** | tier `Mechanistic` (population-genetic inference). It says heterozygous **germline** loss (≈ 50% dose from conception) is selected against; it does **not** say a transient, partial, adult, pharmacological reduction is intolerable |
| **PMID 42953963** (*Nucleic Acids Res* 2026) | human cancer cell lines | EWSR1 is a selective translational repressor; its loss disrupts ER morphology and impairs UPR activation | cancer-cell context, not normal tissue |

### 2.5 The one human precedent — and why it is a counter-weight, not a licence

| Item | Read |
|---|---|
| Construct | **ION363** — a **non-allele-specific FUS antisense oligonucleotide** (PMID 35075293, *Nat Med* 2022). The *Lancet* 2025 series calls it **jacifusen** (PMID 40414239); the registry's expanded-access record calls it "ION363 (ulefnersen)". I treat them as one molecule **`[VERIFY]` INN equivalence**. |
| Human data | PMID 35075293: in one patient with a *FUS*-P525L mutation, repeated **intrathecal** infusions **lowered wild-type and mutant FUS** in the CNS. PMID 40414239: **12 participants** (median age 26, range 16–45), **serial intrathecal** injections over 2.8–33.9 months; transient CSF pleocytosis/protein rise in **6/12**; commonest adverse events back pain 6/12, headache 4/12, nausea 3/12, post-lumbar-puncture headache 3/12; **2 deaths, judged unrelated**; CSF neurofilament light down by up to 82.8% at 6 months; post-mortem CNS FUS protein reduced in 4. Open-label expanded-access case series — **no control arm**. |
| What it licenses | Sustained partial lowering of **FUS** (LOEUF 0.127, the *most* constrained of the three) in a **tissue compartment reached by a local route** is survivable for ≥ 2.8 months in adults and adolescents with a fatal disease. That **lowers** my prior that "constraint ⇒ intolerable" for partial pharmacological knockdown. |
| What it does not | Not *EWSR1*, not *TAF15*; **intrathecal, CNS-restricted** (not systemic; not marrow, gonad, liver, or lung-nodule exposure); indication is a gain-of-function ALS where the risk-benefit is not the same; n = 12; weeks-to-years, not the repeated systemic courses a tumour regimen implies; **no haematological or fertility read-out in the abstract**. |

### 2.6 Synthesis, calibrated

- **P(a systemic, fusion-agnostic FET-directed degrader or ASO has an expected on-target normal-tissue liability that is
  dose-limiting in ≥ 1 of {haematopoietic, germline, metabolic/mitochondrial} compartments) = 0.70** (judgment, `Preclinical-Animal`
  + `Mechanistic`); PMID 43260318 moves this by **< 0.02**. The human FUS-ASO precedent is the only thing in the set that would
  move it *down* materially, and only for a CNS-local route.
- **The constraint is on the *machinery class*, not on this tumour's driver.** **This tumour has no confirmed EWSR1 fusion and none
  has been reported** (`CASE-BASELINE.md` §2), so a FET-directed agent here is a claim about a machinery class whose dependence in
  this phenotype is **`UNEXAMINED`** — I searched PubMed for `("CIC-DUX4" OR "CIC::DUX4") AND (EWSR1 OR FUS OR TAF15 OR "FET family")`
  (40 records returned, `retmax` 40; judged **by title only** — none is a FET-dependency study in CIC-DUX4; they are pathology/diagnostic/case papers) — a *named search that found no
  dependency study*, so for D1 the honest word is **UNSUPPORTED-by-that-search**, and for D4 **UNEXAMINED**. And Sim 9 already found the
  CIC-DUX4 acidic transactivation module is **not** prion-like (PLAAC PRDscore 0.0 vs 77.6 EWSR1 / 113.7 FUS), so under D1 the FET
  low-complexity mechanism does **not** transfer.
- **The tumour-selectivity hook in Ewing is absent here.** PMID 42924892 (*Biology Open* 2026) reports that in Ewing lines — which
  carry **one** wild-type *EWSR1* allele — further conditional depletion (auxin degron) of the remaining allele *plus* EWSR1-FLI1
  expression increases mitotic-spindle damage and nocodazole-induced apoptosis. That is a **fusion-positive, monoallelic**
  vulnerability (`fusion-confirmed only`). A fusion-negative tumour has two wild-type alleles and no such haploinsufficiency
  hook: its therapeutic window for wild-type EWSR1 depletion is **not** supported by this literature.

---

## 3. QUESTION 2 — the two PREPRINTS (NOT PEER REVIEWED; `Theoretical` / `Mechanistic`)

Both read at **abstract level** from Europe PMC (`source PPR`, retrieved 2027-01-01). Full text not read. Neither is in PubMed, so
**no PMID exists**; cited by Europe PMC ID and DOI.

### 3.1 PPR1405907 — **NOT PEER REVIEWED** (bioRxiv, first posted 2026-12-29), doi 10.64898/2026.12.28.777215

Malekzadeh K, Rahimi K, Gupta A, Zerze G. *The intrinsically disordered RGG2 region reorganizes the RNA-binding interface of the
FUS RNA recognition motif.* **Method: enhanced-sampling atomistic simulation** of FUS RRM ± RGG2 bound to U1 snRNA stem-loop 3.
Finding (as claimed, computational): RGG2 stabilises the bound ensemble via a distributed multivalent arginine–RNA network and
**expands the set of bindable interfaces** rather than forming one fixed interface; it does not measurably change RNA stem folding.
`Theoretical`. **No experimental validation, no tumour, no degrader, no fusion.**

### 3.2 PPR1406001 — **NOT PEER REVIEWED** (bioRxiv, first posted 2026-12-28), doi 10.64898/2026.12.22.776299

Sinha P, Bahadur R. *ALS-associated mutations in FUS induces disruptions in dynamic residue communication networks and
ligand-binding pockets, influencing FUS-TNPO1 recognition.* **Method: MD + network analysis + a Random-Forest state classifier +
docking** for FUS R521C / R521H / P525L against TNPO1. Claims mutation-specific changes in communication networks and pocket shape;
**docking nominates EGCG as a "potential ligand" for TNPO1 regions** and runs ligand-bound MD. `Theoretical`.

> ⚠ **The EGCG docking hit must not migrate into the dietary track.** It is (i) a **docking score**, not a binding measurement;
> (ii) in a **NOT PEER REVIEWED** preprint; (iii) for **mutant FUS–TNPO1** in ALS; and (iv) the contract's own caveat applies — EGCG's
> oral exposure is orders of magnitude below cell-assay concentrations. **No tier above `Theoretical`; no entry created.**

### 3.3 Is there a concrete handle? **No for either preprint. One small structural observation that is *not* from them.**

- **Stated plainly:** neither preprint provides a handle that justifies a simulation. Both concern **wild-type FUS** structure
  in ALS. Spending more than this read would be padding.
- **The observation (live UniProt, 2027-01-01; `Mechanistic`):** human EWSR1 (**Q01844**, 656 aa) places the N-terminal
  **EAD (Gln/Pro/Thr-rich) at residues 1–285**, the **RRM at 361–447**, the RanBP2-type zinc finger at **518–549** and a
  **nuclear-localisation signal at 639–656**; human FUS (**P35637**, 526 aa) places its **RRM at 285–371** and zinc finger at
  422–453. Any FET::non-FET fusion whose FET breakpoint lies **before the RRM** retains the low-complexity N-terminus and
  **loses** the RRM–RGG region and the C-terminal NLS. **Consequence (deduction, not a finding):** the regions the two preprints
  study — the **RRM–RGG2 RNA interface** and the **FUS C-terminal PY-NLS/TNPO1 interface** — are, for such fusions, present only
  on the **wild-type** protein. A ligand or degrader engineered against them would be **oncoprotein-sparing and wild-type-directed**
  — i.e. the *wrong* selectivity for a fusion-targeted tumour approach and a pure on-target-off-tumour liability. An N-terminal-directed agent
  would hit both. **`[VERIFY]`: exact retained-exon boundaries for specific fusion types were not fetched tonight**; the statement
  holds only for breakpoints before residue 361 (EWSR1) / 285 (FUS).
- **Relevance to this tumour:** under D1 (CIC-class) the FET domain map is irrelevant; under D4 it is relevant **only if** D4 is a
  FET-rearranged entity (EWSR1::non-ETS), which **no test has shown** here. Tier `Theoretical`/`Mechanistic`; confidence in
  relevance to the index phenotype **≈ 0.1**. **Carried as Forward Hypothesis FH-N22.3 only because its falsifier is cheap.**

---

## 4. QUESTION 3 — live re-verification (2027-01-01, UTC)

Fields as returned. `submit` = `lastUpdateSubmitDate`. `whyStopped: null` reported as null — **no stop reason inferred**.

| Item | Source (endpoint) | Read | Status | submit / post | Verdict vs prior |
|---|---|---|---|---|---|
| **`NCT06403436`** TT125-802 (p300/CBP; P1, n = 45 ACTUAL; conditions incl. NSCLC, KRAS G12C; **no sarcoma**) | `clinicaltrials.gov/api/v2/studies/NCT06403436` | 00:15Z | **COMPLETED**, `whyStopped` null, no results posted | 2026-07-06 / 2026-07-07 | **Confirms** the 2026-12-25 read; `protocol-v4`'s ACTIVE-NOT-RECRUITING stays superseded |
| `NCT04068597` inobrodib, haematological | same | 00:15Z | RECRUITING | 2026-12-23 / 2026-12-28 | unchanged since n20 |
| `NCT03568656` CCS1477, advanced tumours | same | 00:15Z | COMPLETED (results posted), n = 219 ACTUAL | 2026-09-01 / 2026-09-25 | unchanged |
| `NCT06785636` pocenbrodib + darolutamide, mCRPC | same | 00:15Z | RECRUITING | 2026-08-18 / 2026-08-20 | unchanged |
| `NCT07772024` inobrodib + pomalidomide + dex, myeloma (P3, n = 450 EST) | same | 00:15Z | RECRUITING | 2026-12-23 / 2026-12-28 | unchanged |
| `NCT06586957` NKT3964 (CDK2 degrader) | same | 00:15Z | RECRUITING, P1 n = 238 EST; CCNE1-amp expansions; no sarcoma condition | 2026-11-02 / 2026-11-05 | unchanged |
| `NCT07029399` NKT5097 (CDK2/CDK4 degrader) | same | 00:15Z | RECRUITING, P1 n = 361 EST; no sarcoma condition | 2026-11-03 / 2026-11-05 | unchanged |
| `NCT07197554` ST-01156 (RBM39 degrader); **Ewing Sarcoma is a listed condition** | same | 00:15Z | RECRUITING, P1 n = 171 EST | 2026-11-10 / 2026-11-12 | unchanged |
| `NCT06620302` DT2216 (BCL-XL PROTAC) + irinotecan, COG | same | 00:15Z | RECRUITING, P1/2 n = 81 EST; sarcoma not a listed condition | 2026-12-15 / 2026-12-28 | unchanged since n20 |
| `NCT05252416` VELA (BLU-222, CDK2 inhibitor) | same | 00:15Z | **TERMINATED**, `whyStopped` null, n = 50 ACTUAL, `statusVerifiedDate` 2025-11 | 2026-12-20 / 2026-12-29 | unchanged; **no attrition class assigned** (an R-class would be an invention) |
| `NCT02736565` pbi-shRNA EWS/FLI1 type 1 LPX, Ewing (`fusion-confirmed only`) | same | 00:15Z | COMPLETED, n = 7 ACTUAL, no results | 2023-11-09 | unchanged |
| `NCT03495921` Vigil + irinotecan/temozolomide, Ewing (P3) | same | 00:15Z | TERMINATED, n = 32 ACTUAL, results posted; `whyStopped`: "Slow accrual and as a result, a strategic business decision" → **R5, biology-silent** | 2023-04-04 | unchanged |
| **`NCT04768972`** FUSION, **ION363** in FUS-ALS (P3) | same | 00:15Z | **ACTIVE_NOT_RECRUITING**, n = 89 ACTUAL | 2026-12-10 / 2026-12-11 | **new to this lane** |
| **`NCT07862959`** Early Access Program, ION363 ("ulefnersen"), FUS-ALS, age ≥ 10 | same | ~00:20Z | **AVAILABLE** ("from the availability of FUSION results until commercial availability") | 2026-12-15 | **new to this lane.** Registry fact only. The record's own wording implies **not commercially available** as of that date; I did **not** query Drugs@FDA for ulefnersen → approval status `[VERIFY]` |
| **`NCT07695311`** "EWSR1 immunotherapy" (mRNA-LNP fusion-peptide vaccine ± pembrolizumab; P1, n = 24 EST) | same | ~00:20Z | **NOT_YET_RECRUITING** | 2026-09-15 | requires **confirmed** EWSR1-FLI1 / -ERG / -WT1 breakpoint and HLA fit → **`fusion-confirmed only`; not applicable to a fusion-unconfirmed phenotype by its own eligibility** (registry fact) |
| `NCT06414434` BTX-A51, liposarcoma / **CIC-rearranged sarcoma** (P1, n = 24 EST) | same | 00:15Z | **ACTIVE_NOT_RECRUITING** | 2026-06-29 / 2026-07-01 | reported for completeness (n20 §1 item 6) |
| `NCT05275426` LY2880070 (CHK1i) + gemcitabine; conditions Ewing / Ewing-like / DSRCT | same | 00:15Z | COMPLETED (results posted), n = 14 ACTUAL | 2026-11-06 / 2026-11-09 | unchanged; outside my lane |
| **Tazemetostat — FDA approval of NDA 211723 (TAZVERIK)** | **Federal Register API** `federalregister.gov/api/v1/documents/2026-12367.json` | ~00:17Z | **Withdrawn.** Notice, 91 FR 37120–37121, published **2026-06-22**; "Epizyme, Inc.; Withdrawal of Approval of New Drug Application for TAZVERIK (tazemetostat) Tablet, 200 Milligrams"; `dates`: **"Approval is withdrawn as of June 22, 2026"**; Epizyme "voluntarily requested withdrawal … and has waived the expedited withdrawal procedures" | pub. 2026-06-22 | **Confirmed from the Federal Register, not openFDA** (openFDA lags and was deliberately not used). The API's `effective_on` field is null; the effective date rests on the notice's own `dates` sentence. The notice text read here does not itemise indications in the fields I pulled — "all three indications" is carried from prior nights **`[VERIFY]`** against the full notice |
| Tazemetostat — **EMA / EU** | `ema.europa.eu` (JSON report + site search) | ~00:25Z | **NOT RE-VERIFIED.** Both fetches returned an HTML error page ("Sorry"), not data | — | "no EU marketing authorisation ever" is **carried from n20, `[VERIFY]`** — I could not read it tonight |

**Regulatory status I deliberately do not state:** the approval status of ION363/ulefnersen in any jurisdiction (registry text only),
and any EMA/PMDA status (not reachable tonight).

---

## 5. Registered / published FET-family constructs — coverage, not recommendation

| Class | Published or registered instance found | Driver tag | F / R (live) | Coverage statement (ADR-0026) |
|---|---|---|---|---|
| **Wild-type EWSR1-directed degrader (PROTAC/glue)** | **None.** ClinicalTrials.gov `query.term (EWSR1 OR EWS-FLI1 OR FET) AND (degrader OR PROTAC OR "protein degradation")` → **0 relevant records** (1 irrelevant IVF hit). PubMed `(PROTAC OR degrader OR "targeted protein degradation" OR "molecular glue") AND (EWSR1 OR EWS-FLI1 OR "FET family" OR "Ewing sarcoma")`, 40 returned, **none** is an EWSR1 degrader; the closest item is a **methods chapter on engineered degrons in Ewing cells (PMID 42879021)**, which is a *laboratory tool*, not a therapeutic | fusion-agnostic (machinery) | **F5 / R0** | **Coverage gap.** Not searched: bioRxiv/medRxiv, patents, pipelines, non-US registries |
| **Wild-type EWSR1- or TAF15-directed ASO/siRNA** | **None** in ClinicalTrials.gov (`query.intr EWSR1`, `TAF15` → only fusion-directed or unrelated records) | fusion-agnostic | **F5 / R0** | **Coverage gap** |
| **FUS-directed ASO ION363** | **Yes — ALS only.** PMID 35075293, PMID 40414239; `NCT04768972`, `NCT07862959` | n/a (FUS-ALS) | **F5 for sarcoma**; in FUS-ALS: P3 active not recruiting / EAP available | A **tolerability precedent**, not a sarcoma construct. **Not advanced as a candidate** |
| **EWS/FLI1 shRNA lipoplex** | `NCT02736565` (P1, n = 7, COMPLETED, no results) | `fusion-confirmed only` (EWS/FLI1 type 1) | F5 (completed, no follow-on found) / R0 | no efficacy figure available |
| **EWS-FLI1 small molecule TK216 / YK-4-279 class** | `NCT02657005` TERMINATED ("Sponsor Decision"); `NCT05046314` COMPLETED; AML study `NCT03752138` WITHDRAWN | `fusion-confirmed only` | F4 / **R5 (sponsor decision; biology-silent)** | **not a degrader/ASO**; noted because PMID 43084670 (*Sci Adv* 2026) shows circSRSF5 → EIF4A3 stabilisation as a resistance route to YK-4-279 in Ewing cells |
| **Junction ASO / junction PROTAC for CIC::DUX4 or any unconfirmed fusion** | **None published or registered** (carried from n17/n20; not re-searched tonight) | `fusion-confirmed only`, **driver-contingent** | **F5 / R0** | **HOLD** (§7) |
| **MCL1 "re-arm the DUX4 death program"** | — | `fusion-confirmed only` + phenotypically argued against | no band assigned (cell UNMET nights 17–19; not borrowed) | **HOLD.** Demoted on two axes and cardio-gated by prior anthracycline; v5 §0 row 8 softens it **only marginally** (drop-out across sweeps 99.1% → 91.3%). **Neither over- nor under-stated.** |

---

## 6. The phenotype lens — BLUNT / PROTECT / UNTOUCHED / UNEXAMINED / UNSUPPORTED

Phenotype: **>95% necrosis to VDC/IE and complete radiographic response of relapsed lung nodules to four cycles of ifosfamide** —
cycling, repair-limited, apoptotically primed (`CASE-BASELINE.md` §4; DDR read ~94% *inferred, never measured*). **Disease-level
reasoning only.** `UNEXAMINED` = nobody looked (a coverage state, **never** written as `UNTOUCHED`); `UNSUPPORTED` = looked with a named
search and it failed. A call is a class-level mechanistic statement from other tumours/species.

| # | Candidate (published construct or registered trial only) | Driver tag | F / R | **Call** | Conf. | Basis and what is missing |
|---|---|---|---|---|---|---|
| 1 | **Fusion-agnostic FET-directed degrader or ASO** (no instance exists; a *class*) | machinery class; dependence in this phenotype `UNEXAMINED` (D1: `UNSUPPORTED` by the named PubMed search in §2.6) | F5 / R0 | **`UNEXAMINED` for the tumour's alkylator response.** ⚠ **Separate normal-tissue HAZARD-FLAG (therapeutic index): marrow** | none assignable for the tumour; hazard flag ≈ 0.4 | **Two opposite mechanistic hints, neither measured in this tumour class.** *Sensitising direction:* germline *Ews*-null mice are hypersensitive to ionising radiation and show DNA-repair-linked defects (PMID 17415412) and HSC senescence (PMID 21030557) — a DNA-damage sensitiser would not *blunt* an alkylator, but it would narrow the marrow margin of ifosfamide/VDC/IE myelosuppression. *Possible blunting direction:* in CCl₄-injured mouse liver, a putative EWSR1 inhibitor lowered Bax / cleaved caspase-3 and raised Bcl-2 (PMID 43260318, cell type not identified) — if a cell-autonomous anti-apoptotic shift existed in a primed tumour cell it could blunt an apoptosis-dependent response. **Not established, not nettable.** **No experiment pairing any FET-lowering agent with an alkylator or activated analogue was found.** |
| 2 | **Compound 6k** ("EWSR1 inhibitor", MedChemExpress research chemical) | machinery | not a clinical candidate; no registry entry | **not advanced → `UNEXAMINED`** | none | Listed only because PMID 43260318 uses it. Target selectivity uncharacterised (authors' words) |
| 3 | **ION363 / jacifusen / ulefnersen** (FUS ASO) | n/a for this tumour | F5 for sarcoma | **not advanced → `UNEXAMINED`** | none | Precedent for tolerability only; no oncology or alkylator datum |
| 4 | **Junction ASO · fusion-directed degrader · junction vaccine/CAR-T/TCR-T · `NCT07695311` mRNA fusion-peptide vaccine · MCL1 "re-arm"** | `fusion-confirmed only`, driver-contingent (≈ 0.36 live on D1+D2, **silent on the rest**) + needs a resolved junction | F5 / R0 (`NCT07695311`: F3, NOT_YET_RECRUITING, fusion-confirmed eligibility) | **HOLD → `UNEXAMINED`** | none | nothing published for CIC; MCL1 cardio-gated |
| 5 | **p300/CBP inhibitors/degraders** (inobrodib, pocenbrodib, TT125-802) — *carried from n20, status re-read tonight, lens **not re-examined*** | `fusion-confirmed only` as evidenced | inobrodib/pocenbrodib F3; TT125-802 F3–F4 (COMPLETED) | **HAZARD-FLAG, competing signs — carried** | ≈ 0.25 either way | ifosfamide-specific `UNEXAMINED` |
| 6 | **CDK2 degraders NKT3964 / NKT5097**; **CDK2 inhibitors** — carried from n20, **not re-examined** | rationale `fusion-confirmed only` | F3 / R0-for-sarcoma; VELA F4, no R assigned | **BLUNT-risk (HAZARD) — carried** | ≈ 0.35 | alkylator requires S-phase; no degrader × ifosfamide datum |
| 7 | **BCL-XL degrader DT2216** — carried, not re-examined | fusion-agnostic in principle | F3 / R0 | **PROTECT-direction by mechanism, low — carried** | ≈ 0.3 | combination partner in registry is irinotecan, not an alkylator |
| 8 | **RBM39 glue ST-01156** — carried | fusion-agnostic in principle | F2–F3 / R0 | **not callable → `UNEXAMINED`** | none | — |
| 9 | **BET degraders** — none registered | fusion-agnostic in principle, CIC branch unmeasured | F5 / R0 | **`UNEXAMINED`** | none | — |
| 10 | **Tazemetostat / EZH2i** — context only | — | US **F5 (approval withdrawn 2026-06-22, R4 regulatory)**; EU `[VERIFY]` | carried: **UNTOUCHED→PROTECT-direction low** in n17 | ≈ 0.3 | **carried, not re-examined tonight** |

**Counts (10 rows).** **BLUNT-risk: 1** (row 6, carried) · **PROTECT-direction: 1** (row 7, carried) · **competing, not nettable: 1** (row 5, carried) ·
**UNEXAMINED / not callable / HOLD: 6** (rows 1–4, 8, 9) · **UNTOUCHED: 0 earned tonight**. **Only rows 1–4 are new reads tonight; rows 5–10
are carried calls whose *statuses* were re-read and whose *lens* was not.** The headline for this phenotype is the row-1 marrow
hazard flag: for a FET-directed agent **the risk is a therapeutic-index risk on a class the phenotype's own response depends on
(an alkylator-sensitive, myelosuppression-limited regimen), not a demonstrated blunting of that response.**

---

## 7. Atypical-case / driver-applicability notes

- **Fusion-confirmed only (HOLD; not recommendations):** junction ASO, junction-specific PROTAC, junction vaccine/CAR-T/TCR-T,
  the EWS-FLI1 shRNA lipoplex (`NCT02736565`), TK216-class compounds, `NCT07695311`, the monoallelic-EWSR1 vulnerability of PMID 42924892,
  and the MCL1 "re-arm" line. Each applies **only** if a fusion exists *and* its junction is resolved; ~5% of CIC-like cases have no
  confirmed fusion, and for this phenotype no EWSR1 fusion has been reported either.
- **Fusion-agnostic *as a class*, "CHECKED, not assumed":** a wild-type-FET-directed agent is fusion-agnostic by construction, and
  tonight's check *fails the assumption in both directions* — the tolerability liability is real (§2) **and** its tumour-side
  selectivity hook (monoallelic wild-type dosage) requires a fusion this phenotype has not been shown to carry.
- **D1 is not reported as leading; "not CIC-DUX4" is not written.** ⚠ **dCBP-1 is not cited anywhere in this file** (misattribution to
  PMC8511258 — which is iP300w — stays retired).

---

## 8. Forward Hypotheses

All `Theoretical` or `Mechanistic`; none is evidence. Each concerns a **laboratory design on published constructs**, never a person,
schedule, dose or regimen. No construct is invented.

**[Forward Hypothesis] FH-N22.1 — Is the compound-6k antifibrotic phenotype EWSR1-dependent at all?** *(bears directly on whether PMID 43260318 has any weight on tolerability)*
*Statement (`Mechanistic`):* If 6k acts through EWSR1, its antifibrotic effect in CCl₄-treated mice should shrink in stellate-cell- or
hepatocyte-conditional *Ewsr1* knockout livers, and a genetic knockdown should reproduce the phenotype; if it persists, PMID 43260318 carries **zero** weight on EWSR1 loss.
*Basis:* authors' own concession that target engagement and selectivity are unestablished; PMID 37294950 ABPP "might directly bind".
*Test:* CCl₄ model (same species, strain, intraperitoneal CCl₄, 6-week prevention timing), arms: wild-type ± 6k; conditional-*Ewsr1* KO ± 6k; **plus the inhibitor-alone, healthy-liver arm the paper lacks**; read: collagen-positive area, liver index, ALT/AST, liver EWSR1 protein, and a **FUS/TAF15 paralog-compensation** read.
*Falsifier — **(a) magnitude:** 6k retains **≥ 50% of the WT-background reduction in collagen-positive area (the paper's 26.97-point gap: 39.43 → 12.46%)** in the KO background (i.e. ≥ ~13.5 points) ⇒ EWSR1-independent; **(b) confounder it must survive:** KO and WT mice must have **matched CCl₄ injury (ALT within ±15%)** and matched paralog (FUS/TAF15) expression, because a less-injured KO liver would show a smaller drug effect for reasons unrelated to target dependence, and paralog up-regulation could mask dependence.*
*Tag:* fusion-agnostic (machinery). *Alkylator lens:* `UNEXAMINED`. *Why untested:* the paper is 16 days old; the inhibitor-alone arm is simply absent.

**[Forward Hypothesis] FH-N22.2 — Marrow is the therapeutic-index-limiting compartment for any FET-lowering agent, and the limit moves with an activated alkylator.**
*Statement (`Mechanistic`):* partial (≈ 50–80%) acute depletion of EWSR1 in haematopoietic progenitors lowers their survival after an **activated cyclophosphamide/ifosfamide analogue** (in vitro, so no hepatic activation is needed — the same activation problem that made cyclophosphamide uninformative in GDSC, v5 §6.1) relative to matched controls, because *Ews* loss produces DNA-damage hypersensitivity (PMID 17415412) and HSC senescence with p16(INK4a) induction (PMID 21030557).
*Test:* mouse LSK/progenitor CFU-GM assays and human CD34⁺ cells, AID-degron or siRNA EWSR1 depletion to titrated residual protein (the AID-EWSR1 system is the published tool of PMID 42924892 — availability `[VERIFY]`), versus an **EWSR1-independent DNA-damage sensitiser** control and a **FUS or TAF15 depletion** control; read colony survival and γH2AX.
*Falsifier — **(a) magnitude:** IC50 shift of **< 1.5-fold** for the activated alkylator at ≤ 50% residual EWSR1 ⇒ no marrow sensitisation of practical size; **(b) confounder:** S-phase fraction must be **matched within 5 percentage points** between depleted and control cells, because the senescence/quiescence change itself (PMID 21030557) alters alkylator sensitivity independently of any repair role, and a **non-targeting ASO/siRNA** control is required to exclude a delivery artefact.*
*Tag:* fusion-agnostic. *Alkylator lens:* this hypothesis is **about** the therapeutic-index axis; the tumour-response axis stays `UNEXAMINED`. *Why untested:* no FET-lowering systemic agent has existed to prompt it.

**[Forward Hypothesis] FH-N22.3 — Domain architecture predicts which FET-directed ligands are fusion-sparing, and a fusion-negative tumour lacks the monoallelic hook.** *(carried only because the falsifier is cheap; relevance to the index phenotype ≈ 0.1)*
*Statement (`Theoretical`):* (i) an agent engaging the EWSR1/FUS **RRM–RGG or C-terminal NLS** region acts on the wild-type protein only for fusions that break before those regions, whereas an **N-terminal-EAD-directed** agent acts on both; (ii) the wild-type-EWSR1 depletion vulnerability of PMID 42924892 is a property of the **one-allele, fusion-positive** state and should vanish in an **isogenic two-allele, fusion-negative** cell.
*Basis:* UniProt Q01844/P35637 domain boundaries read 2027-01-01; PMID 42924892 (abstract); the two **NOT PEER REVIEWED** preprints supply only the context that these regions are structurally studied (FUS only). `[no direct citation; the consequence for fusion retention is deduced from domain boundaries, not reported]`.
*Test:* the published isogenic AID-EWSR1 / EWSR1-FLI1-mCherry system (PMID 42924892) versus a fusion-negative line engineered to carry AID on **one** versus **both** wild-type alleles; nocodazole-induced apoptosis and spindle damage read after depletion to matched residual EWSR1.
*Falsifier — **(a) magnitude:** nocodazole-induced apoptosis after ~50% EWSR1 depletion in the fusion-negative two-allele line is **≥ 50% of the increment seen in the fusion-positive one-allele line** ⇒ the hook is a dosage effect, not a fusion effect; **(b) confounder:** total EWSR1 dose must be matched across lines (residual protein by quantitative western within ±10%), and genetic background must be isogenic, otherwise line-specific mitotic fragility is read as a fusion effect.*
*Tag:* `fusion-confirmed only` for the premise. *Alkylator lens:* `UNEXAMINED`. *Why untested:* the monoallelic-EWSR1 system is a 2026 publication.

---

## 9. What I could not establish (and the red-team pass)

- **Supplementary data of PMID 43260318 were not read.** The implausibly tight SDs (§2.3 item 4) are a flag, not a finding; I cannot tell technical from biological replicates without them. `[VERIFY]`
- **Whether compound 6k engages EWSR1 in vivo** — unknown (authors concede). So I cannot say what *fraction* of EWSR1 function was lost, which is the number a tolerability comparison needs.
- **Normal-tissue EWSR1 dependence in adults is known only from mouse germline/conditional models and is abstract-level here.** I read no effect sizes from PMIDs 17415412, 21030557, 25918410, 23987512, 34100066, 35921433. Whether *partial, transient* depletion reproduces any of them: **unestablished**.
- **No marrow, gonad or lung-nodule exposure datum exists for any oligonucleotide or degrader against a FET protein.** The human FUS-ASO precedent is CNS-local.
- **gnomAD version was not pinned in my query**; the constraint values are reproducible from the API but the release is `[VERIFY]`. Constraint is population-genetic inference, not toxicology.
- **EWSR1/FUS/TAF15 essentiality in the round-cell cell lines** — **not looked up tonight** (no DepMap read); the CIC branch has n = 0 CRISPR (ADR-0031), so any such number would be Ewing-proxy P1 regardless.
- **EMA/EU tazemetostat status — not re-verified** (site returned an error page). **Ulefnersen approval status — not queried.**
- **Europe PMC reports the preprints as `inEPMC = N`; only abstracts were read.** "No concrete handle" is a statement about abstracts.
- **No CIC-DUX4–specific FET-dependence search beyond one PubMed query** (§2.6). "UNSUPPORTED" for D1 is scoped to that query; preprints, patents, other registries not searched.
- **Carried alkylator calls (rows 5–10) were not re-derived**; they are as strong as n17/n20 left them (≤ 0.35). **No class in this file was paired with ifosfamide or an activated analogue in a CIC-like or Ewing-like line in anything I read.**
- **Grounding:** see §10.

**Red-team pass (one pass, ADR-0017):**
1. *Load-bearing assumption:* that mouse developmental/germline and conditional phenotypes **transfer to partial, transient, adult pharmacological depletion**. If they do not, the concern drops (the FUS-ASO precedent is the evidence that it might).
2. *Disconfirmation searched:* I looked for the benign case as hard as for the harmful one — the B-cell conditional deletion (PMID 35921433), the human FUS-ASO series (PMIDs 40414239, 35075293), and the paper itself. They lower my prior for CNS-local/partial lowering and leave systemic exposure unaddressed.
3. *Alternative outside my lane:* tolerability is better read as a **cross-cutting normal-tissue on-target liability audit** (à la the metastatic-compartment audit) that would also catch CDK2/p300/BET degraders — **flag for the lead as a possible supplementary team, not a fifth vector.**
4. *Flip test:* if D4 contains an EWSR1-rearranged entity, the FET dependence of the tumour becomes live and the selectivity discussion (FH-N22.3) becomes relevant; if D1 is true it does not. Tagged `fusion-confirmed only` where it depends on that.
5. *Steer audit:* the brief labelled the paper "highest-value". I **tested** rather than confirmed it: its tolerability weight is ≈ 0. The brief also suggested a FET-machinery handle in the preprints; I found none and said so. **The steer supplied no evidence tier.**

---

## 10. Method log and grounding

- Read: `SCOPE.md`, `CASE-BASELINE.md`, `docs/06` (PROTAC/ASO role), `protocol-v5.md` §0, §2, §6–7, `docs/09`, `n20/clinical-experimental.md` (structure and carried calls), `sims/09` (LLPS result). Skills loaded: `sarcoma-contract` → `sarcoma-vector-context v3` → `sarcoma-output-schema protac-aso-specialist` → `sarcoma-pre-output-check`.
- **PMIDs printed in this file were each returned by NCBI E-utilities this session through `scripts/pubmed_fetch.py`:** 43260318, 37294950, 17415412, 21030557, 25918410, 23987512, 34100066, 35921433, 25946189, 35075293, 40414239, 42953963, 42924892, 42879021, 43084670. No other PMID is printed.
- Europe PMC (REST `search`, `EXT_ID`) for the paper's metadata and the two preprints; Frontiers article page for full text; UniProt REST for Q01844 / P35637; gnomAD GraphQL for constraint; ClinicalTrials.gov API v2 for all NCT fields; Federal Register API for 2026-12367.
- **Not run:** `scripts/research_models.py` (navigation only; nothing here is cleared by a score); any simulation (none warranted by the preprints).
- **OpenMed NER grounding: RAN, exit 0.** `scripts/openmed_ner.py --team v3-protac-aso --text-file entities-protac-aso.txt --format tsv` → `protac-aso-grounding.tsv` (26 rows; models `pharma_detection_superclinical`, `oncology_detection_superclinical`, `protein_detection_pubmed`). **Limitation:** the entity list was space-separated, so the models return merged multi-term spans (e.g. one `protein` span of 0.918–0.932 covering *EWSR1 FUS TAF15 FLI1 ERG WT1*), and several single terms are mis-labelled by the oncology model (`TT125-802` → Organism 0.267, `YK-4-279` → Organism 0.527, `NKT3964 NKT5097 ST-01156` → Cell 0.649; `CIC`/`DUX4`/`CIC-DUX4` are not separated out). This is a **span-merging and model-coverage limitation, not evidence the terms are non-biomedical.** **Grounding is not fact-checking and not tiering.** Files: `protac-aso-grounding.tsv`, `entities-protac-aso.txt`.

## 11. Bibliography (every PMID returned by NCBI this session; abstract read, full text read only for 43260318 via the publisher page)

| PMID | Citation (journal, year) | Used for |
|---|---|---|
| **43260318** | Zhang S et al., *Front Pharmacol* 2026, doi 10.3389/fphar.2026.1930327 | §2 — the tolerability question |
| 37294950 | Bao Y et al., *J Med Chem* 2023, doi 10.1021/acs.jmedchem.3c00286 (matrinane derivatives; compound 6k; ABPP → EWSR1) | §2.3 |
| 17415412 | Li H et al., *J Clin Invest* 2007, doi 10.1172/JCI31222 (*Ews*-null mice) | §2.4, §6 |
| 21030557 | *Blood* 2011, doi 10.1182/blood-2010-04-279349 (Ews and HSC senescence) | §2.4, §8 |
| 25918410 | *Proc Natl Acad Sci U S A* 2015, doi 10.1073/pnas.1504391112 (EWS, PGC-1α) | §2.4 |
| 23987512 | *Dev Cell* 2013, doi 10.1016/j.devcel.2013.07.002 (brown fat lineage) | §2.4 |
| 34100066 | *Development* 2021, doi 10.1242/dev.199414 (spermiogenesis) | §2.4 |
| 35921433 | *Proc Natl Acad Sci U S A* 2022, doi 10.1073/pnas.2123362119 (B-cell-specific deletion) | §2.4 |
| 25946189 | *Autophagy* 2015, doi 10.1080/15548627.2015.1035503 | §2.4 |
| 35075293 | *Nat Med* 2022, doi 10.1038/s41591-021-01615-z (ION363) | §2.5 |
| 40414239 | *Lancet* 2025, doi 10.1016/S0140-6736(25)00513-6 (jacifusen case series) | §2.5 |
| 42953963 | *Nucleic Acids Res* 2026, doi 10.1093/nar/gkag1022 | §2.4 |
| 42924892 | *Biol Open* 2026, doi 10.1242/bio.062763 | §2.6, §8 |
| 42879021 | *Methods Mol Biol* 2027 (degron chapter), doi 10.1007/978-1-0716-5587-0_16 | §5 |
| 43084670 | *Sci Adv* 2026, doi 10.1126/sciadv.aec1017 | §5 |
| *(no PMID — NOT PEER REVIEWED)* | PPR1405907, bioRxiv, doi 10.64898/2026.12.28.777215 | §3.1 |
| *(no PMID — NOT PEER REVIEWED)* | PPR1406001, bioRxiv, doi 10.64898/2026.12.22.776299 | §3.2 |

*Not medical advice. Research simulation only. Revisit when: (a) an EWSR1- or TAF15-directed agent is published or registered; (b) PMID 43260318's supplementary data or a genetic-knockdown replication appears; (c) the driver is resolved by long-read WGS/RNA-seq or methylation (CASE-BASELINE §8); (d) ulefnersen's regulatory status or a non-CNS FET-lowering exposure datum appears.*
