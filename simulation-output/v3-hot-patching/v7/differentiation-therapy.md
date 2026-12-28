# V3 Hot Patching — Differentiation Therapy Specialist (Run v7, night 17, 2026-12-28)

**Summary:** Develops what `CONFLICT-2` (p300/CBP inhibition × retinoid differentiation) *means*, for the **index
phenotype** in `CASE-BASELINE.md` (chemo-responsive, Ewing-like small round-cell sarcoma, **no confirmed fusion**,
driver unresolved: **D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306**, 90% CIs overlapping). Covers: (i) every
published test of p300/CBP × retinoid I could find, and what it does and does not show; (ii) whether a retinoid route
exists that does not need p300/CBP; (iii) differentiation / permanent-exit routes that are not retinoid; (iv) the VDR
axis (cannot be read in this cohort); (v) HDAC isoforms for the shared HDACi entry; (vi) one declared exploratory
check of a retinoid-response gene set under p300/CBP inhibition in public CIC-DUX4-model data; (vii) a
**BLUNT / PROTECT / UNTOUCHED** call on the alkylator response for every candidate. **Deliberately excluded:** the
MHC-I Upregulation Candidates section (Epigenetic specialist), the full HDACi/EZH2i/BETi clinical landscape, ASO/PROTAC,
synthetic lethality, and anything about any individual's regimen. The dietary vitamin A / β-carotene / vitamin D / butyrate
arms are carried from `v6/differentiation-therapy.md` and only re-verified where noted (§9, §13).

**Confidence: low overall; medium on the *negative* statements about the literature.** I am fairly confident about *what
the indexed literature does and does not contain* on p300/CBP × retinoid (§3.2). I have **no** confidence that any
differentiation mechanism transfers to this phenotype's relapse-seeding reservoir, which has never been measured and
which every cell-line number in this repository is biased away from (`protocol-v5` §9 item 7).

> **Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or treatment
> recommendation.** `SCOPE.md` governs: the unit of analysis is a **disease phenotype, not a person**. Every
> BLUNT / PROTECT / UNTOUCHED call below is a statement about **tumour-level mechanism in the phenotype**, never about
> what any person should take, stop, delay or sequence. Trial-administered doses appear only in prose as what a named
> trial gave. Questions about a real regimen belong with the treating oncologist and hospital pharmacist, who hold the
> medication list, organ function, cycle timing and the authority to act.

---

## 0. Method declarations (ADR-0029 / 0030 / 0031 / 0032) — stated before anything else

- **No expression number in §3.8, §5 or §8 is newly computed from DepMap.** The branch-split values quoted from Sim 40
  (night 15, `L-D1-RETINOID-AXIS`) are **quotations**; their estimator is the one Sim 40 declared: `median` per branch,
  contrast = arithmetic difference of medians on native log2(TPM+1), **no pseudocount**, assay = **DepMap 24Q4
  expression**, cohort **24 Ewing + 3 CIC-DUX4**. Per ADR-0029 the three CIC-DUX4 values are given individually
  wherever I cite a branch claim; I took them from `sims/40-retinoid-vdr-branch-split/sim40_verdict.json`.
- **ADR-0031:** the CIC-DUX4 branch has **3 lines with expression and n = 0 with CRISPR** (`L-D1-CRISPR-N0`, 0.99). I
  cite **no** CRISPR number as a CIC-branch number. The one CRISPR-adjacent statement, "EZH2 0/27", is an **Ewing-proxy
  P1** number from the register.
- **ADR-0032 (permitted sentence, used as-is):** *the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4 Sarcoma`, one of
  which Cellosaurus labels Rhabdomyosarcoma under the same RRID (`CVCL_1754`, `ACH-000772`/TE441T), and for which
  DepMap's own fusion table carries a `CIC--DUX4` junction call.* I do **not** write that TE441T is, or is not, a
  CIC-DUX4 line. **The label conflict is load-bearing for this axis** and §3.8 shows how: the retinoid-machinery
  "rewiring" is carried mostly by the two NCC lines, and TE441T behaves differently on two of its headline genes.
- **One declared exploratory computation (§3.7)** on `GSE165729` (cached by Sim 34). Free choices declared in the
  script docstring *before* the run (estimator: arithmetic mean of 3 replicate FPKM; contrast
  `log2((mean_cond + 0.5)/(mean_ctrl + 0.5))`, pseudocount **0.5 FPKM**; floor: control mean < 1.0 FPKM = at floor, not
  evaluable for a decrease; reference: median of 5 housekeeping contrasts; thresholds and their anchors in §3.7). The
  script is at `/tmp/v7_diff_run/ra_under_ip300w.py` (scratch, not committed — I was told to write one file only).
- **ADR-0026:** every "not found" below names what was searched and what was not.

---

## 1. What is genuinely new in this file versus `v6/differentiation-therapy.md`

| # | Item | Status |
|---|---|---|
| 1 | **`CONFLICT-2` developed** (§3): first systematic search of p300/CBP-inhibitor × retinoid; paralog, coactivator-substitution and squelching readings; the p300/CBP inhibitor as an **exit agent in its own right**; an exploratory data check | **new** |
| 2 | **The antagonism concern is *asymmetric*** in evidence weight: one arm has CIC-DUX4-direct data (incl. in vivo), the other has none on this phenotype (§3.9) | **new framing** |
| 3 | A **second, wider reading of `CONFLICT-2`**: HDAC1/2-inhibitor-driven differentiation was *reversed by targeted p300 degradation* in a CRC organoid (PMID 40633623) — so the conflict is not retinoid-specific, it reaches the shared HDACi entry | **new** |
| 4 | Night 15's "retinoid axis rewired" is **carried by two of three lines**; the third (TE441T) is intermediate on *ALDH1A1*/*ALDH1A3*/*DHRS3* (§3.8) | **new reading of existing numbers** |
| 5 | **Phenotype-lens (BLUNT/PROTECT/UNTOUCHED)** on every candidate, with the first literature on retinoid × oxazaphosphorine activation (ALDH1A1/3A1) | **new** |
| 6 | **Flag:** `sims/34` MANIFEST labels iP300w a "bromodomain inhibitor"; the abstract of PMID 40093518 says it binds the **HAT** domain (§3.4, §14) | **new, for the orchestrator** |
| 7 | VDR: **no vitamin-D differentiation candidate advanced** (§5) | consistent with `L-D1-VDR-AXIS` |
| 8 | Dietary arms (vitamin A / β-carotene / vitamin D / butyrate) | **unchanged from v6**; load-bearing PMIDs re-fetched tonight |

---

## 2. Reading the two registered rows before going further

| Row | Night | Stated confidence | What it licenses |
|---|---|---|---|
| `L-D1-RETINOID-AXIS` | 15 | **0.80** the branch split is correctly measured; **no** confidence it predicts retinoid responsiveness | "receptor-competent, machinery-rewired" — not absent, not intact |
| `L-D1-RETINOID-ANTAGONISM` | 15 | **0.70** the concern cannot be dismissed on absence-of-target grounds; **0.0** the antagonism itself has been shown | the concern is *live*; nothing more |
| `L-D1-VDR-AXIS` | 15 | **none assignable** — *VDR* at floor in both branches | the axis cannot be read |

⚠ **Disclosure carried into everything below (register disclosure seventeen):** `K-40-B2`'s "above the Ewing median"
leg rests on *RXRA* alone (*RARB* is at the floor in both branches). The 4-of-5 *expressed* leg is solid.

---

## 3. `CONFLICT-2` — p300/CBP inhibition × retinoid differentiation

### 3.1 The conflict, restated so it can be tested

`protocol-v4`/`v5` move V3's primary MHC-I bridge to **p300/CBP inhibition** (inobrodib `CCS1477`; `TT125-802`), and the
only CIC-DUX4-direct evidence for it is **tool-compound** work (§3.6). Retinoid differentiation signals through
**RAR/RXR, which recruit p300/CBP as coactivators** (§3.3). So V3's two most-developed tracks act on one shared
node. The question is not "does the receptor exist" (night 15: it does) but **what the two arms do to each other, and
which arm the evidence supports**.

### 3.2 Is there published evidence on p300/CBP-inhibitor × retinoid co-administration in any system?

**Searched (tonight, live):**
(a) PubMed, query *named p300/CBP inhibitors* (`A-485`, `C646`, `CCS1477`, `inobrodib`, `SGC-CBP30`, `GNE-049`,
`GNE-781`, `I-CBP112`, `iP300w`, `dCBP-1`, `CBPD-409`, `JQAD1`, `CPI-637`, `NEO2734`, garcinol, anacardic acid) **AND**
retinoid terms (`retinoic`, `retinoid`, `ATRA`, `tretinoin`, `all-trans`, `bexarotene`, `fenretinide`, `isotretinoin`,
`13-cis`) → **9 records**; (b) a wider PubMed query (inhibitor/degrader/bromodomain terms **AND** retinoid/RAR terms, abstract
required) → 142 records, reranked; (c) Europe PMC, abstract-field query of the same inhibitor and retinoid vocabularies
→ 25 hits, of which **1 is a preprint and it is irrelevant** (PPR640596, an ischaemic-stroke modelling paper).
**Not searched:** full text (the search is abstract-level, so a Methods-only co-treatment is invisible), conference
abstracts, patents, company data, ClinicalTrials.gov combination registrations, bioRxiv/medRxiv by direct query (Europe
PMC's `SRC:PPR` filter was used), non-English literature.

**Result.** Across all three, **exactly one record has a pharmacological p300/CBP inhibitor and a retinoid in the same
experiment: PMID 24416428** (*PLoS One* 2014; myeloma U266 and RPMI-8226). It is **not** a test of RARE-driven
differentiation. ATRA upregulated *Ape/Ref-1* through a **non-canonical p38–MSK–CREB** cascade with CBP recruitment,
which counteracted **melphalan** (an alkylating agent); **C646**, a competitive CBP/p300 inhibitor, abolished the
ATRA-induced *Ape/Ref-1* upregulation, with CBP rather than p300 dominant. `Preclinical-Cell`, **P4** for this phenotype
(haematological, non-RARE arm), concentration not stated in the abstract `[VERIFY]`. **What it adds to `CONFLICT-2`:**
a case where p300/CBP inhibition *uncouples a retinoid effect* — here a harmful (chemoresistance) one — which is the
opposite of the sign the conflict worries about, and which is relevant to the phenotype lens (§9).

> **Statement.** *No test of a pharmacological p300/CBP inhibitor against retinoid-driven RARE differentiation was found
> in PubMed (named-inhibitor query, 9 records; wide query, 142 records) or in Europe PMC's abstract index (25 hits).* I
> hold **0.85** that this describes the indexed abstract literature and **0.55** that no such experiment exists
> anywhere (full text, posters, company data). **Absence of a test is not evidence of additivity.**

### 3.3 Evidence that retinoid transcription depends on p300/CBP (genetic and reconstitution, not pharmacological)

All rows are `Preclinical-Cell` unless stated; none is in a sarcoma; Directness **P4** (pathway-only).

| PMID | System | Finding (abstract-level) | Bearing |
|---|---|---|---|
| **21220944** | CBP/p300 **double-knockout** MEFs | RA-inducible gene expression "tends to be **uniformly dependent** on CBP/p300"; p53 targets *Cdkn1a*/*Mdm2* did **not** need them; target-gene context decides, coactivators "may not be HATs" | strongest genetic support for dependence — **and** a documented limit: dependence is promoter-contextual |
| 12646247 | Human mammary epithelial cells | antisense suppression of CBP/p300 → lower RARE-reporter transactivation and weaker ATRA growth arrest | dependence for the *growth-arrest* output |
| **9607768** | F9 embryonal carcinoma, hammerhead ribozymes | **p300-specific** ribozyme blocked RA-induced differentiation and *p21* induction; **CBP-specific** did not; *p27* needed CBP not p300; both needed for RA-induced apoptosis | **paralog split**: differentiation/p21 → p300; p27 → CBP |
| 23775127 | F9 + human cells | CTBP2 is a coactivator of RAR/RXR that **recruits p300**; CTBP2 knockdown confers RA-differentiation resistance | a second route *into* p300, not around it |
| 9445474 | CBP domain mapping | the CBP C/H3 domain is **not** required for RAR function; E1A blocks RAR by preventing assembly of CBP–NCoA coactivator complexes | RAR uses a CBP–NCoA assembly, not the STAT1-type C/H3 contact |
| 9445475 | HAT-requirement mapping | RAR, CREB and STAT-1 **require different HAT activities**; transcription-factor-specific configuration of the coactivator complex | the *catalytic* requirement is factor-specific (abstract does not say which HAT RAR needs — §3.4) |
| 41279630 | AML, **bioRxiv preprint** (2025) | LSD1/CoREST restrains RAR/RXR loci; Corin + ATRA disrupts CoREST–RAR/RXR and **recruits p300**; the authors frame "CoREST–p300 antagonism" as the axis of RA signalling | consistent, but **a preprint — `[VERIFY]` peer review status, not clearance-grade** |
| **40633623** | **CRC organoid / mouse** (*Gastroenterology* 2026) | **HDAC1/2 inhibition promotes differentiation; targeted degradation of p300 *reversed* the differentiation phenotype** | **the one published case of p300 loss undoing a differentiation agent — and the agent is an HDACi, not a retinoid** (§7) |
| 11641790 · 22142826 | SRF reporter · thyroid cancer, bexarotene | retinoid receptors compete with other factors for **limiting SRC-1/p300**; bexarotene releases p300 from NF-κB promoters | the **opposite-sign** reading (§3.5) |

### 3.4 Is there a retinoid route that does not require p300/CBP? (answer: not a differentiation route; I found escape *candidates* only)

| Candidate route | Evidence | Verdict |
|---|---|---|
| **The other paralog** | F9: differentiation/*p21* need **p300**, not CBP (9607768). CIC-DUX4 itself interacts **directly with p300** and p300 is "essential" for CDS proliferation (PMID 38275898, abstract only; **cited for p300 only** — see the lineage warning in §14). | **No paralog escape on current evidence:** both arms point at **p300**. A CBP-selective agent would not obviously hit the fusion arm. *Inference from two different systems, mouse EC cells and human CDS; confidence 0.30.* ⚠ PMID 40093518 states existing p300/CBP inhibitors "have so far been unable to differentiate between these closely related proteins". |
| **PCAF/KAT2B** | **9620851:** RXR/RAR recruits PCAF ligand-dependently, **independently of p300/CBP binding** (in vitro, cell extracts); **14581481:** RIP140 suppression of RA induction was reversed **most effectively by PCAF** | The **only genuine p300/CBP-independent coactivator route** found, and it is cell-free/overexpression evidence. **Whether it operates when p300/CBP catalysis is inhibited was not tested.** `Mechanistic`, 0.25. |
| **HAT-dead vs bromodomain-dead** | 9445475: factor-specific HAT requirement. 35902886 (breast, IFNγ): **catalytic** p300/CBP inhibition, **not** BET inhibition, curtailed Irf1-driven transcription — i.e. the *mode* of inhibition changes the transcriptional outcome | **Free choice, unmeasured for RAR.** Every CIC-DUX4 p300/CBP datum I found used a **catalytic/HAT-domain** tool or degrader (34642317 iP300w; 40093518 BT-O2C; 28953875 A-485 is the catalytic-inhibitor reference), whereas the **clinical-grade agent inobrodib is a bromodomain inhibitor** (37995682). So the clinical agent and the CDS-evidence agent are *different modes*, and nobody has asked which mode RAR tolerates. |
| **Non-genomic / RAR-independent retinoids** | **Fenretinide:** complex-II ROS → dynamin-dependent death in fusion-positive RMS (32144381); in Ewing, death is **attenuated when EWS-FLI1 is knocked down** (17700534; not for EWS-ERG lines). **ST1926** (adamantyl retinoid): DNA-damage response, G1/S arrest, strand breaks (15688616); synergy with ATRA in neuroblastoma xenografts (21633925) | These are **death**, not differentiation routes, and they are **fusion-contingent** (fenretinide) or of unverified status (ST1926: no trial status checked → `[VERIFY]`). Whether they need p300/CBP was not examined in any source I fetched. |
| **Bexarotene (RXR-selective)** | 22142826: bexarotene bypassed 13-cis-RA resistance in some thyroid cancers via an RXR-dependent NF-κB route **that works by releasing p300** | A retinoid route that *consumes* p300 rather than needing a free pool — see §3.5. |

> ⚠ **Flag for the orchestrator (label discrepancy, not edited).** `sims/34-…/MANIFEST.md` and `RESULTS.md` describe
> **iP300w as a "p300/CBP bromodomain inhibitor"**. The abstract of **PMID 40093518** says the degrader BT-O2C "recruit[s]
> p300 **through its HAT domain** using the potent spiro-hydantoin-based inhibitor, iP300w", and the iP300w paper's own
> abstract (34642317) says only "selective and potently P300/CBP inhibitor". On the abstracts I read, **iP300w is
> HAT-domain-directed**. If so, the label in Sim 34 is wrong, and **the HAT-vs-bromodomain distinction above matters**:
> the in-model CDS evidence and the clinical agent are not the same mode. I have not read full text; `[VERIFY]`.

### 3.5 The other sign of the conflict: convergence rather than antagonism

Three abstracts describe **liganded retinoid receptors competing for a limiting pool of p300/SRC-1**: RAR/RXR vs SRF
(11641790), the RXR ligand bexarotene releasing p300 from NF-κB promoters (22142826), and the standing observation
that RIP140 (*NRIP1*) competes with SRC-1 for receptor binding (9626662). CIC::DUX4 is a **p300-dependent transcriptional
activator** (38275898; 34642317). If p300/CBP is limiting, a liganded RAR/RXR could *draw p300 away from the fusion's
targets*, and the two arms would **converge** on the same program instead of antagonising. That is `[Forward
Hypothesis]` FH-1 (§12). Evidence it is real: **none in this tumour**; mechanism by analogy to SRF/NF-κB, `Mechanistic`, 0.15.

### 3.6 p300/CBP inhibition is *itself* a differentiation / permanent-exit agent in the relevant models

This reframes the conflict, because it means the "retinoid arm" may add a *second* exit programme to a first one that
already exists:

| PMID | Model | What p300/CBP inhibition did | Tag |
|---|---|---|---|
| 34642317 | CDS cell lines + **xenograft (mouse; route per paper, not in abstract)** | iP300w "rapidly induc[ed] cell cycle arrest" at low doses and **prevented growth of established CDS xenografts** | CIC-DUX4-direct; `Preclinical-Animal`; **fusion-confirmed only** |
| 41299516 | doxycycline-inducible **mouse** CIC::DUX4 model and derived cell line, immunocompetent hosts | P300/CBP inhibition **induces cell-cycle arrest, restores MHC-I, triggers anti-tumour immunity and regression** | CIC-DUX4-direct; `Preclinical-Animal`; fusion-confirmed only |
| 40093518 | CDS cell lines | p300 degrader BT-O2C cytotoxic, **IC50 152–221 nM**; lowers *ETV1/4/5* | `Preclinical-Cell` |
| 39367409 | Ewing (EWS::FLI1) | p300/CBP inhibition ≈ EWS::FLI1 knockdown; **senescence** via *LMNB1*; senescent cells then eliminated by a PI3K-pathway senolytic | Ewing P1; **EWS::FLI1-dependent** |
| 40890402 | Ewing | p300/CBP is a critical regulator of EWS::FLI1 enhancers; small-molecule inhibition **decelerates tumour growth in vivo** | Ewing P1; fusion-confirmed only |
| 37995682 | haematological models + **human trial** | inobrodib "induces **cell-cycle arrest and differentiation**"; **differentiation responses** in a subset of relapsed/refractory AML patients; synergy with standard-of-care agents in vivo (preclinical; agents unnamed in abstract) | P3-P4; `Clinical-Trial` (haem) |

**Consequence.** On current evidence the p300/CBP inhibitor already supplies a cell-cycle-exit / senescence programme in
CDS and Ewing models. A retinoid would therefore be justified only if it brought something the inhibitor does not — and
(§3.9) there is no positive evidence that it does on this phenotype. The conflict is real, but **its cost falls almost
entirely on the retinoid arm.**

### 3.7 Exploratory check — is a retinoid-response gene set p300/CBP-sensitive in the one public CDS perturbation series?

**What this is and is not.** A specialist-scale, one-dataset, n = 3-per-arm descriptive check. **Not a numbered Sim, not a
night, no p-value** (3-vs-3 exact floor p = 0.1). It reads **`GSE165729`** (0.3 µM iP300w; 3 control / 3 at 4 h / 3 at
24 h; submitter FPKM; sha256 `2268256c…380d33`, matching Sim 34's manifest), which is **the same resource Sim 34 used** — so it
adds **no independent data-axis night** to `L-D1-CAUSAL`. It *is* the first read of the retinoid panel in any
perturbation data in this repository, and a perturbation is what `CONFLICT-2` needs and expression panels cannot supply.

**Declared before the run (script docstring):** estimator = arithmetic mean of 3 FPKM per condition; contrast
`C = log2((mean_cond + 0.5)/(mean_ctrl + 0.5))`; relative contrast `R = C − median(C over ACTB, GAPDH, RPL13A, TBP,
PPIA)` (FPKM is compositional; Sim 34 found housekeeping genes fall under iP300w); **floor**: control mean < 1.0 FPKM =
not evaluable for a decrease (anchor: the conventional 1-FPKM bar, **not** calibrated on this dataset); **adequacy
gate**: all evaluable fusion targets (*ETV4*, *ETV1*, *ETV5*) must have `R ≤ −3.0` at 24 h (anchor: Sim 34's *ETV4*
−7.0 only — **a stricter gate than the anchor supports for *ETV1*/*ETV5***); **gene set S** = {*DHRS3*, *CYP26A1*,
*CYP26B1*, *RARB*, *CRABP2*, *CRABP1*, *NRIP1*, *STRA6*, *RARRES2*} fixed before looking; `K-R1` (supports p300/CBP
dependence) = ≥ 2/3 of evaluable members at `R ≤ −1.0` at 24 h; `K-R2` (independence/enhancement) = ≥ 2/3 at `R ≥ −0.5`.

**Result (24 h).**

| | Ctrl mean FPKM | 24 h mean | R | Evaluable |
|---|---|---|---|---|
| *ETV4* (fusion target) | 655.7 | 4.05 | **−5.87** | yes — reproduces v5's 655.7 → 4.1 |
| *ETV1* | 143.7 | 8.9 | −2.64 | yes |
| *ETV5* | 1586.2 | 218.5 | −1.56 | yes |
| *DHRS3* | 25.2 | 9.4 | −0.07 | yes |
| *CRABP2* | 1.72 | 1.24 | +0.96 | yes |
| *CRABP1* | 60.8 | 6.5 | **−1.83** | yes |
| *NRIP1* | 15.2 | 14.9 | +1.27 | yes |
| *STRA6* | 1.24 | 0.15 | −0.12 | yes |
| *CYP26A1*, *CYP26B1*, *RARB*, *RARRES2* | < 1 | — | — | **at floor** |

- **Adequacy gate: FAILED as declared** (only *ETV4* reaches R ≤ −3.0; *ETV1* −2.64, *ETV5* −1.56). The drug clearly acted
  (*ETV4* −5.87 relative to housekeeping), but **my gate was stricter than its anchor and I did not re-cut it.**
- `K-R1`: **not met** (1 of 5 evaluable at R ≤ −1.0). `K-R2`: **met arithmetically** (4 of 5 at R ≥ −0.5) — **but with the gate failed it is
  not licensed.** **Verdict: INDETERMINATE.**
- **Post-hoc, hypothesis-generating only (not a criterion, not counted):** at **4 h**, *DHRS3* fell 25.2 → 2.69 FPKM
  (R −2.97) and *NRIP1* 15.2 → 2.54 (R −2.33) — **faster than the fusion target** (*ETV4* R −1.27 at 4 h) — then
  **recovered by 24 h** (*DHRS3* 9.4; *NRIP1* 14.9). The 4 h housekeeping spread is 1.88 log₂, so the 4 h reference is
  unstable. Read as a possibility only: the *baseline* RA-pathway output of this model is p300/CBP-sensitive early and
  re-equilibrates (compensation by another HAT would be one reading; compositional drift is another).
- Descriptive: *RARB* (0.10 FPKM) and *VDR* (0.33 FPKM) sit at the floor in this model too; *ALDH1A3* is highly expressed
  (50.6 FPKM; 24 h R −0.39); *ALDH1A1* is **not in the file**. Caveats: **n = 3, one series, the nine-sample source-name
  ambiguity recorded in Sim 34 (nine lines vs three conditions) is unresolved, 0.3 µM is a tool-compound
  cell-culture concentration (nothing about human exposure follows), and iP300w is HAT-directed on the abstracts I read.**
  [`Preclinical-Cell`, confidence in any directional reading **0.20**]

### 3.8 Reading night 15's numbers critically (arithmetic on existing values — not a new computation)

Per-line values (Sim 40, DepMap 24Q4 expression, log2(TPM+1); order **TE441T · NCCCDS1X1C1 · NCCCDS1X3C1**; Ewing median in brackets):

| Gene | CIC-DUX4 lines | [Ewing median] | What the three values say |
|---|---|---|---|
| *RARA* | 2.7268 · 2.8817 · 3.1843 | [3.9164] | all three lower than Ewing; all expressed |
| *RARG* | 2.8540 · 3.6882 · 4.2079 | [4.1667] | TE441T lowest |
| *RXRA* | 5.3498 · 4.3161 · 3.7159 | [3.9518] | TE441T highest — **the only above-median leg that is not at floor** |
| *RXRB* | 5.0440 · 4.7126 · 5.0900 | [5.2744] | all slightly lower |
| *NRIP1* (RIP140) | 5.8595 · 5.4931 · 5.3526 | [0.1243] | **all three ≈ 5.4–5.9: the most uniform feature of the branch** |
| *ALDH1A3* | **1.4854** · 6.5278 · 7.8310 | [0.4477] | **TE441T is ~5–6 log₂ below the other two** |
| *ALDH1A1* | **1.5261** · 0.0000 · 0.0000 | [3.5854] | TE441T is the only line with any |
| *DHRS3* | 5.0635 · **2.3074** · 4.9768 | [2.2794] | **1X1C1 sits at the Ewing median (+0.03)**; the "+2.70" is carried by two lines |
| *CYP24A1* | 0.1635 · 0.0000 · 0.0000 | [1.9107] | at floor in the CIC lines |
| *VDR* | **0.6508** · 0.0841 · 0.0144 | [0.2690] | all near floor; TE441T highest |

**What this changes.** (1) The brief's statement that TE441T carries "the highest retinoid-receptor … values" is **true for
*RXRA* and *VDR*, not for *RARA*, *RARG* or *RXRB*** — it is the *lowest* of the three on *RARA* and *RARG*. (2) The
*ALDH1A1*→*ALDH1A3* "isoform switch" and the *DHRS3* elevation are **carried by the two NCC lines**, which the register
already says "may not be independent of each other". TE441T — the line whose label is contested (ADR-0032) — is
**intermediate**. So "machinery-rewired" is best read as **a feature of two possibly-related lines plus one that
partly agrees**, i.e. a *direction at n ≈ 2–3*, not a branch constant. (3) *NRIP1* is the one retinoid-axis feature
that **all three lines share** — the RA-receptor corepressor RIP140, which suppresses RA-induced gene activation and
whose suppression is reversed most effectively by **PCAF, not p300/CBP** (14581481). That is mechanistically the
most interesting convergence between night 15's expression facts and the p300/CBP question: **a high-RIP140 context
is one in which a p300/CBP-independent coactivator route (§3.4) would be the one that matters.** `Mechanistic`, 0.20.

### 3.9 Calibrated positions on `CONFLICT-2` (a partition, not independent probabilities)

| Proposition | Confidence | Tier / Directness | Basis |
|---|---|---|---|
| **P-a.** RAR/RXR-dependent transcription of a typical RA target requires p300/CBP as coactivator | **0.80** | `Preclinical-Cell` / `Mechanistic`, **P4** | genetic double-KO (21220944), antisense (12646247), paralog ribozymes (9607768), CTBP2→p300 (23775127) — all **non-sarcoma**; context-dependence is documented (21220944) |
| **P-b.** …and that dependence would hold in this phenotype's cells at **pharmacologic** inhibitor exposure, so that p300/CBP inhibition *attenuates* retinoid-driven differentiation | **0.55** | `Theoretical` | no pharmacological test exists (§3.2); partial inhibition, HAT-vs-bromodomain mode, PCAF substitution, paralog redundancy all leave room; receptor-competent machinery (4/5 core receptors) is on the branch but machinery is rewired |
| P-c. The two arms are **neutral** to each other (the RA programme is mostly p300/CBP-independent in these cells) | 0.30 | `Theoretical` | PCAF route; promoter-context dependence; 0.0 direct tests |
| P-d. The two arms **converge** (retinoid squelches p300/CBP off fusion targets, §3.5) | 0.15 | `Theoretical` | analogy to SRF/NF-κB only |
| **P-e.** A retinoid adds **independent, durable benefit** on this phenotype on top of what p300/CBP inhibition already supplies | **0.10** | `Theoretical`, P1–P4 | **zero** retinoid data in CIC-DUX4 (v6 PubMed query: 0 records); ATRA failed to delay MRD relapse in RMS (21755593); the pharmacologic ATRA range is 10–350× below the Ewing-cell-active 5–10 µM (§9.2) |

> **`CONFLICT-2` position.** *The concern is live and unresolved. It is **asymmetric**: one arm has CIC-DUX4-direct
> evidence, in vivo and in an immunocompetent model; the other arm has none on this phenotype. On evidence weight the
> catalog should treat p300/CBP inhibition as the arm with evidence and the retinoid arm as **forward-lane only, not
> additive** — and should not present the two as complementary until a co-treatment experiment exists.* The
> antagonism has **not** been shown (0.0, as night 15 said); P-b at 0.55 says it is more likely than not on mechanism,
> not that it is established. **Driver-contingency:** the p300/CBP-inhibitor rationale is CIC-DUX4-direct (**P0-discounted
> to ≈ the D1+D2 posterior, ~0.42**) or Ewing/EWS::FLI1-dependent (P1, fusion-confirmed); on the **D4** branch
> (≈ 0.31) neither is measured, so the *whole* conflict is **D1/D2-contingent**. **What would kill the concern:** a
> p300/CBP-inhibitor + retinoid co-treatment in a CDS line showing **additivity or synergy** on an RA-target readout
> (the register's existing criterion), or the §3.7-type perturbation showing RA targets **insensitive** at an adequate
> gate.

---

## 4. Differentiation / exit routes that are not retinoid

| Route | Mechanism (molecular) | Evidence | Needs p300/CBP? | Fusion tag | Lens |
|---|---|---|---|---|---|
| **p300/CBP inhibition itself** (§3.6) | removes p300/CBP-dependent enhancer activity → cell-cycle arrest / senescence | CDS 34642317, 41299516; Ewing 39367409, 40890402 | it *is* the p300/CBP lesion | CDS: fusion-confirmed; Ewing: EWS::FLI1-dependent | §9 — **HAZARD flag, competing signs** |
| **Class I HDAC inhibition** (HDAC1/2/3) | raises H3K27ac/H3K9ac at HDAC-bound regions → derepresses differentiation genes; HDAC3–NCoR blocks MYOD-driven myogenic differentiation | Ewing 34654445 (class I; **HDAC1/2 CRISPR-KO block local growth in xenografts**; increased endothelial and neuronal differentiation; **mimics EZH2 RNAi**), 31025088 (HDAC3 is an EWS-FLI1 target), 27956629 (RMS: HDAC3/NCoR) | **Yes in CRC organoid** (40633623) | Ewing: **EWS-FLI1/EWS-ERG-dependent** | §7, §9 — **SENSITISE-leaning** |
| **Butyrate (as an HDACi)** | class I/IIa HDAC inhibition | Ewing 29397557: **HDAC IC50 1.5 mM (1 h), G0/G1 arrest IC50 0.68–0.76 mM (72 h)**, βIII-tubulin re-expressed | presumably (HDACi class) | Ewing lines | **mM vs systemic µM — mismatch**; **pro-metastatic in osteosarcoma (40759300)** |
| **EZH2/PRC2 inhibition** | de-represses H3K27me3-marked genes; EWS/FLI1 binds the *EZH2* promoter and induces it; EZH2 maintains an undifferentiated phenotype and blocks endothelial and neuro-ectodermal differentiation, and **EZH2-mediated silencing depends on HDAC activity** (19289832, Ewing, abstract read) | RMS 37858275 (EZH2i + RA); synovial 39550391 | **opposite chromatin direction** to p300/CBPi | fusion-confirmed in each | ⚠ **0/27** round-cell lines EZH2-dependent — an **Ewing-proxy P1** number (`L-V3-PRC2dep`); de-repression ≠ dependency. Tazemetostat: FDA approval withdrawn eff. 2026-06-22 per `CLAUDE.md` (**carried, not re-fetched tonight**) |
| **SUMOylation inhibition to unlock RA response** | SUMOylation silences ATRA-responsive genes in non-APL AML | 29487199 (2-D08, anacardic acid) | n/a — still RAR | AML | an *unlocking* strategy for the retinoid arm, not an independent route. ⚠ Anacardic acid is classically described as a HAT inhibitor `[no direct citation; recalled, VERIFY]` — in that paper it *enhanced* ATRA response and the authors attribute it to SUMO inhibition |
| **Vitamin D / VDR** | — | not readable here | — | — | **not advanced** (§5) |

**Net.** I found **no route that produces differentiation or permanent exit in this phenotype's neighbourhood without
touching acetylation-dependent enhancer control**, and the routes with the most evidence (p300/CBPi, HDACi) pull
acetylation in **opposite directions**. HDACi raise acetyl marks that **p300 deposits** (40633623); p300/CBPi remove
them. A p300/CBPi × HDACi pairing is therefore its own antagonism question — **no co-treatment study found** (PubMed
pool of 300, filtered to inhibitor + HDAC terms: 26 records, **none** testing the pair; the near-misses are VPA lowering
Cbp/p300 levels, 27381264, and an HDACi-induced *ATP2A3* gene regulated by p300, 31146004).

---

## 5. The VDR axis — not advanced, and why (item B)

- **The axis cannot be read in this cohort** (`L-D1-VDR-AXIS`): *VDR* at floor in both branches — Ewing median **0.2690**,
  CIC-DUX4 median **0.0841** (**TE441T 0.6508 · NCCCDS1X1C1 0.0841 · NCCCDS1X3C1 0.0144**). *CYP24A1*, the canonical VDR
  target, is 0.1635 · 0.0000 · 0.0000. **No confidence in either direction; that is the finding.** The §3.7 data add that
  *VDR* is also at the floor (0.33 FPKM) in a CDS model — **descriptive, and the same cell-culture caveat applies**.
- **I advance no vitamin-D differentiation candidate on this cohort's expression data.** What rests on something else:
  - **Host-level only:** correcting a documented *deficiency* (restores substrate for local CYP27B1 → VDR/RXR). Supporting
    evidence is epidemiological: a UK-Biobank emulation found an inverse association with cancer mortality **only in
    insufficient/deficient** populations and none in replete ones (**43014140**, 2026; carcinoma-dominated, **P4**).
    `Dietary-Observational`. **Fusion-agnostic by construction.**
  - **High-dose supplementation has now failed in a phase 3:** SOLARIS (**42545685**, JAMA 2026, n = 455, previously
    untreated metastatic colorectal cancer) tested high-dose vs standard-dose D3 added to chemotherapy; the trial
    administered 8,000 IU daily × 14 days then 4,000 IU daily vs 400 IU daily — **cited as what that trial gave, not as a
    figure to act on**; the abstract I re-read states a phase 2 had suggested benefit and the phase 3 is the confirmatory
    test (primary-endpoint numbers are in v6 §0 and were not re-read tonight).
  - **Closest sarcoma tissue datum:** VDR immunohistochemistry in 57 osteosarcomas — "significant" expression in 43.9%,
    **associated with metastasis** (p < 0.001), more so with low serum 25-OH-D (**41872253**, 2026; osteosarcoma, **P2**,
    cross-sectional). **Not a differentiation finding and not round-cell.**
  - **A retinoid–VDR cross-talk observation:** in osteosarcoma lines ATRA **up-regulated VDR** and combined calcitriol +
    ATRA was more anti-proliferative in most lines (**32916897**; concentrations not in abstract `[VERIFY]`; P2). It
    carries a *dependency on RARα being high* — which on the CIC branch it is expressed (2.73–3.18) but lower than Ewing.
- **Phenotype lens:** vitamin-D deficiency correction **UNTOUCHED** (no alkylator-response data; host-level, not
  tumour-intrinsic). A VDR-agonist cell-cycle arm is a **theoretical BLUNT** mechanism of the same kind as any G1-exit
  agent (§9) but has **no data** here.

---

## 6. The cell-cycle crossover (item C) — constraint, not a candidate

I do **not** propose CDK4/6i from this file. Constraints from night 16 that bind any differentiation/exit argument:
*CDK6* at floor is **dead** as a branch claim (it describes round-cell sarcoma generally); *RB1* lower is **weak** (one
contested line); *CCNE1* and *CCND2* sit **above the Ewing maximum** (complete separation) while *CDK4* (−0.6083) and
*CCND1* (−1.3605) are **3/3 below the Ewing median**. **No CDK4/6i direction is inferred from *CCND2*** — PMID 38438376
names *CCND1*. The only link into *this* file is mechanistic: **retinoids lower CDK expression and cause G1 arrest in
RARA-high cells** (28412739, T-cell lymphoma, **P4**) and RA raised *p21* in Ewing SK-ES-1 cells (38785514) — which is
precisely the "exit from S-phase-susceptible state" mechanism whose consequence for the alkylator response is the
subject of §9.

---

## 7. HDAC inhibitors — the shared entry (item D)

Reported as **differentiation mechanism**, with isoforms named where the literature names them; the Epigenetic
specialist owns the class landscape and the lead will merge.

| Isoform / complex | Differentiation-relevant mechanism | Source (system) | Directness |
|---|---|---|---|
| **HDAC1/2** | HDAC1/2 catalytic inhibition → H3K27ac/H3K9ac gain at HDAC1/2-bound open chromatin → differentiation genes up; **reversed by p300 degradation** | 40633623 (CRC organoid) | P4 |
| **HDAC1/2** (Ewing) | CRISPR-KO of individual class I HDACs (HDAC1, HDAC2) blocks invasiveness and local xenograft growth; HDACi mimic EZH2 RNAi; increased endothelial and neuronal differentiation; **synergy with an EED inhibitor** | 34654445 (Ewing) | **P1, EWS-FLI1+** |
| **HDAC3** | EWS-FLI1 transcriptionally upregulates *HDAC3*; entinostat → G0/G1 arrest, ROS, DNA damage, HR impairment; HDAC3–NCoR blocks MYOD1 in RMS (the **NCoR/HDAC3** complex is also the canonical nuclear-receptor corepressor, so HDAC3 loss is the isoform-specific way to relieve RAR corepression) | 31025088 (Ewing, **EWS-FLI1/EWS-ERG-dependent sensitivity**), 27956629 (RMS) | P1 |
| **HDAC6** | active nuclear HDAC6 keeps SP1 acetylated, which supports binding of the **SP1/P300 activator complex** to the *EWSR1* and *EWSR1-FLI1* promoters; selective HDAC6 inhibition impairs that binding and **down-regulates *EWSR1-FLI1*** — i.e. **p300 sits upstream of the fusion gene's own expression in Ewing**, a second reason p300/CBP inhibition reaches the Ewing driver | 34345016 (Ewing; abstract read; mechanism claim abstract-level) | **P1, EWSR1-FLI1+ only** |
| **HDAC8** | an enriched DepMap vulnerability in **STAG2-mutant Ewing**; CRISPR and an HDAC8 degrader (XY-09-36) confirm; framed as cohesin regulation — **a dependency/death route, not differentiation** | 42677456 (Ewing, DepMap-derived → **Ewing-proxy P1**) | P1 |
| **Pan / class I**, replication (not differentiation) | HDACi downregulate RRM1/RRM2/CHK1/WEE1 and MCM2-7/CDT1 → **impaired DNA replication and replication-stress response**; also lower BRD4 protein | 40478628 (Ewing) | P1 |
| HDACi + ATRA in primary non-APL AML | modest, donor-dependent CD11b gains; **authors state it does not establish restored retinoid signalling**; BET-bromodomain-annotated compounds were *enriched* for RARE-reporter activity, class I HDAC annotations were not | 43173910 | P4 |

**Clinical precedent for the HDACi + retinoid pairing** (paediatric, not sarcoma-specific): PBTC-026 added vorinostat +
isotretinoin to an intensive chemotherapy backbone (cisplatin, vincristine, cyclophosphamide, etoposide) in embryonal CNS
tumours — "safe and feasible", n = 31, efficacy undefined (**34935967**, `Clinical-Trial`, **P3**); `NCT00217412` (vorinostat ± isotretinoin,
recurrent/refractory paediatric solid tumours, phase 1) is registered COMPLETED (§10) — **its results and population were not
read**.

**Shared-entry caution:** because HDAC1/2-inhibitor-driven differentiation was **p300-dependent** in CRC (40633623), the HDACi
arm is *not* a p300-independent alternative to the retinoid arm. It inherits `CONFLICT-2`.

---

## 8. Ranked candidate list

*No dose column. Tier is axis 1 only. Directness is on the P0–P4 ladder with **no P0 anchor** for this phenotype (§5a of
`CASE-BASELINE.md`). Any claim from the pooled DepMap round-cell set not split by branch reads as **Ewing / P1**. The
"Lens" column is the BLUNT/PROTECT/UNTOUCHED call on the **alkylator response of the index phenotype** (>95% necrosis to VDC/IE;
complete radiographic response of relapsed lung nodules to ifosfamide; repair-proficient reading, PMID 40542203 as cited in
`CASE-BASELINE.md`), derived in §9.*

| Rank | Entry | Mechanism (molecular) | Tier | Directness | Fusion tag | Lens | F-band / R-reason (live-verified 2026-12-28 where stated) | Confidence it matters here |
|---|---|---|---|---|---|---|---|---|
| 1 | **p300/CBP inhibition as an exit/differentiation agent** (the `CONFLICT-2` arm *with* evidence) | loss of p300/CBP-dependent enhancer acetylation → cell-cycle arrest / senescence; restores MHC-I (mouse CDS) | `Preclinical-Animal` (CDS, mouse) / `Clinical-Trial` (haem only) | **P0-discounted ≈ 0.42** (CDS); **P1** (Ewing, EWS::FLI1-dependent) | **fusion-confirmed only** for the rationale; D4 branch **unmeasured** | **HAZARD flag — competing signs: PROTECT-by-arrest vs SENSITISE-by-repair-suppression (§9.3)** | inobrodib: haem trials `NCT04068597` RECRUITING Ph1/2, `NCT07772024` RECRUITING Ph3 (myeloma); `NCT03568656` COMPLETED (solid tumours; no sarcoma in conditions). **F3 for this disease** (clinical-stage, no open trial here). **R0** for sarcoma (never built for it). TT125-802 `NCT06403436` COMPLETED Ph1; programme-level reason **not determinable from the registry record** | 0.45 (carried from `L-D1-CAUSAL`, not mine to re-rate) |
| 2 | **Class I HDAC inhibition** (shared) — isoforms in §7 | HDAC1/2/3 → acetylation gain at differentiation genes; replication-stress | `Preclinical-Cell` / `Preclinical-Animal` (Ewing xenograft, romidepsin + IE) | **P1 (Ewing, EWS-FLI1+)** | **fusion-confirmed only** (EWS-FLI1/EWS-ERG sensitivity) | **SENSITISE-leaning** in Ewing models (41463266) | regulatory status of romidepsin/vorinostat/panobinostat **not re-verified tonight** `[VERIFY]` — Epigenetic specialist owns it | 0.30 |
| 3 | **Retinoid / RAR agonism** (strategy class; ATRA, 13-cis-RA) | RAR/RXR → p21 up, SOX2 down, p300/CBP-dependent transcription | Established (APL) / **Theoretical here** | APL P4; Ewing SK-ES-1 **P1 (Ewing only)**; RMS P1; neuroblastoma P3 | **UNCHECKED on CIC branch** — treat as Ewing/P1 | **BLUNT-risk, bidirectional, unresolved → HAZARD flag (§9.1)** | **F1 on access** (marketed drugs) `[VERIFY: regulatory status not re-fetched]`; **R0** for Ewing/round-cell; sarcoma trials `NCT07355855` (ATRA + VAC, RMS, RECRUITING), `NCT06528769` (ATRA + cemiplimab, LMS, RECRUITING) — **neither Ewing/round-cell/CIC** | **0.10** (P-e) |
| 4 | **Fenretinide** | ROS/complex-II → non-apoptotic dynamin-dependent death; p38-MAPK; **not differentiation** | `Preclinical-Cell` | P1 (Ewing, **EWS-FLI1-dependent**) | **fusion-confirmed only** | **UNTOUCHED by evidence — no data; not the same as shown neutral** | no trial status checked → `[VERIFY]` | 0.10 |
| 5 | **Dietary butyrate** | class I/IIa HDAC inhibition (mM) | `Preclinical-Cell` / `Preclinical-Animal`; **pro-metastatic signal (osteosarcoma)** | P2 / P4 (systemic exposure) | fusion-agnostic by construction; response UNCHECKED | **UNTOUCHED at achievable exposure** (concentration mismatch) | F1 (food) | 0.05 |
| 6 | **Vitamin D — deficiency correction** | substrate for CYP27B1 → VDR/RXR | `Dietary-Observational` | P4 | fusion-agnostic by construction | **UNTOUCHED** | F1 | 0.10 |
| — | **Vitamin D — high dose** | same axis pushed past replete | `Clinical-Trial` (**negative**, 42545685) | P3–P4 | fusion-agnostic | no alkylator data | F1 | 0.02 |
| — | **Isolated β-carotene / retinyl ester supplements** | provitamin-A/retinol substrate; pro-oxidant in smoke context | `Clinical-Trial` — **harm** (ATBC 8127329: lung-cancer incidence +18%, 95% CI 3–36%; CARET 8602180: RR 1.28, 1.04–1.57) | P4 | fusion-agnostic | **BLUNT signal at pharmacologic retinol palmitate in one mouse cell study (32846153, abstract-only)** | F1 | not advanced |
| — | **Vitamin D differentiation candidate** | — | — | — | — | — | **NOT ADVANCED** (§5) | — |

---

## 9. The phenotype lens — alkylator response (BLUNT / PROTECT / UNTOUCHED), tumour-level mechanism only

**Frame (`CASE-BASELINE.md` §4):** the alkylator complete response requires **cycling (S-phase) cells** and an intact
damage-to-death route; the relapse-seeding compartment is a **slow-cycling, GPX4-dependent persister reservoir**. A
differentiation agent that converts cycling bulk to a quiescent/post-mitotic state is a *plausible* BLUNT candidate;
an agent that suppresses repair or detoxification is a plausible SENSITISE candidate. **Both are mechanisms, neither is
measured in this phenotype, and the call below is a hazard annotation, not advice.**

### 9.1 Retinoids — BLUNT-risk, bidirectional, **HAZARD flag**

| Direction | Evidence | Caveats |
|---|---|---|
| **BLUNT / PROTECT** | RA raised *p21* and reduced viability and SOX2 in Ewing SK-ES-1 (38785514); retinoids caused **G1 arrest with CDK2/4/6 down-regulation** in RARA-high T-cell lymphoma (28412739); **retinol palmitate reduced the cytotoxic/mutagenic effect of cyclophosphamide and doxorubicin (and the AC protocol) in S-180 mouse sarcoma tumour cells**, as well as in normal cells (32846153; retinol palmitate 1/10/100 IU/mL in vitro, 100 IU/kg in vivo, route not stated in abstract); **ATRA → Ape/Ref-1 → melphalan resistance in myeloma**, CBP-dependent (24416428) | all **non-ifosfamide**, mostly non-round-cell; two are abstract-only `[VERIFY]` |
| **SENSITISE** | RA down-regulated **ALDH1A1 and ALDH3A1** activity/protein (post-transcriptionally) and **increased 4-hydroperoxycyclophosphamide (the activated metabolite) and acetaldehyde toxicity** in A549 lung cells; ATRA added to ALDH1A1/3A1 double knockdown *still* increased 4-HC toxicity (15470086; 16614850). **Tretinoin + cyclophosphamide improved response in one of several murine models — "model-selective", authors deprioritise it** (38350880). Review: retinoids/rexinoids can inhibit **ABC transporters** and increase chemosensitivity in vitro; in vivo/clinical validation "lacking" (41303640) | **4-HC is cyclophosphamide's activated metabolite; none of these tested ifosfamide**; lung/mesothelioma models; pharmacologic retinoid doses |
| **Phenotype-specific context** | *ALDH1A1* is **branch-low** on the CIC-DUX4 lines (1.5261 · 0.0000 · 0.0000 vs Ewing 3.5854), so there is less *ALDH1A1* for a retinoid to remove; *ALDH1A3* is high in two lines (6.53, 7.83) and **whether ALDH1A3 detoxifies aldophosphamide/aldo-ifosfamide is not established in anything I fetched** — the established oxazaphosphorine-detoxifying isoforms in the literature I pulled are *ALDH1A1* and *ALDH3A1* (16614850). *ALDH3A1* was not in the Sim 40 panel. | an observation about an existing number, **not** a new claim that ALDH status explains the index response |

**Call: BLUNT-risk via G1-exit and a documented retinoid → alkylator-resistance signal; SENSITISE-possible via ALDH
suppression of an activated metabolite. Net unresolved; retain the HAZARD flag.** `Preclinical-Cell`, **P3-P4**, 0.30 that the
net direction on this phenotype is BLUNT, 0.25 SENSITISE, 0.45 no net effect. `[VERIFY]` throughout.

### 9.2 Concentration mismatch (mandatory) — retinoid axis

| Quantity | Value | Source | Gap vs Ewing-cell-active RA |
|---|---|---|---|
| RA active in Ewing SK-ES-1 cells | **5–10 µM** (full text read in v6; **abstract does not state it — not re-read tonight `[VERIFY]`**) | 38785514 | — |
| Endogenous serum all-trans-RA, healthy adults (n = 28) | **4.5 nmol/L (men) – 5.1 nmol/L (women)** | 12512741 | **≈ 1,000–2,200×** below |
| **Pharmacologic** ATRA peak, 14 children with APL, reduced schedule | **28.6–513.0 nM** | 12652617 | **≈ 10–350×** below |
| ATRA on continuous oral dosing | plasma levels **fall progressively**, speculated to reflect inducible CYP catabolism | 8230282 (54 patients, APL and lung cancer) | — |

Even *pharmacologic* retinoid reaches only the bottom of what the Ewing line responded to; a *dietary* retinoid is three
orders short. **No human PK puts a retinoid at tumour-tissue 5–10 µM.**

### 9.3 p300/CBP inhibition — **HAZARD flag, competing signs** (the other `CONFLICT-2` arm)

- **PROTECT-by-arrest:** the CDS/Ewing evidence *is* cell-cycle arrest and senescence (§3.6). The same S-phase logic that
  makes a retinoid a BLUNT candidate applies, with **better evidence that the arrest happens**.
- **SENSITISE-by-repair-suppression:** CBP inhibition (**C646**, HAT; **inobrodib**, bromodomain) disrupted DNA-repair and
  cell-cycle pathways and enhanced **doxorubicin** cytotoxicity in breast cancer models in vitro and in vivo (42702301);
  CCS1477/NEO2734 suppressed *RAD51*/*MYC*, prolonged γ-H2AX foci and enhanced **temozolomide** (an alkylator) in
  glioblastoma, extending survival in orthotopic models (42291750); inobrodib synergised with a DNA-PK inhibitor in AML
  (42440809).
- **Net:** the *sign* depends on whether damage precedes or follows arrest — a general mechanistic property and **a design
  variable for an experiment, not a statement about when anyone should do anything**. **Unmeasured in this phenotype.
  Retain the HAZARD flag until a CDS or Ewing model is run with an oxazaphosphorine.** 0.30 BLUNT / 0.40 SENSITISE / 0.30 neither.

### 9.4 Others

- **HDACi (class I):** romidepsin **plus ifosfamide/etoposide (IE)** gave a significantly smaller tumour volume than IE alone in an Ewing
  xenograft in vivo (41463266; mouse, route not in abstract) and synergised with doxorubicin/etoposide in vitro; HDACi
  down-regulate RRM1/2, CHK1, WEE1 and MCM2-7 (40478628). **SENSITISE-leaning, P1, fusion-confirmed Ewing lines only.**
- **Fenretinide:** no alkylator data. **UNTOUCHED by evidence (≠ neutral).** ROS-generating, so the ROS axis of ifosfamide is
  *a* hypothetical interaction; **not examined in any source fetched.**
- **Dietary butyrate:** theoretical G0/G1 arrest at mM concentrations (29397557) is not reachable systemically; **UNTOUCHED**
  at achievable exposure; separately **pro-metastatic** in osteosarcoma models (40759300: butyrate supplementation raised migration of U2OS/143B/MG-63 cells via
  Wnt/β-catenin; the abstract text I hold is truncated at "in vivo models further confirmed bu…", so the in-vivo
  claim, its species and its route are `[VERIFY]` — v6 recorded accelerated pulmonary metastasis).
- **Vitamin D, deficiency correction:** **UNTOUCHED.**

### 9.5 Chemo-interaction screen lines (`sarcoma-chemo-interactions`; pharmacology as literature, not applied to any person)

```
Retinoids (isotretinoin / ATRA) — chemo screening:
  CYP3A4: in human hepatocytes in vitro, 13-cis-RA, atRA and 4-oxo-13-cis-RA INCREASED CYP3A4 and CYP2B6 mRNA and decreased
          CYP2C9, CYP2D6, CYP1A2 mRNA (35545255); in 33 acne patients isotretinoin raised a CYP3A-activity marker modestly
          (geometric mean ratio 1.18, 90% CI 1.03–1.35) and a UGT2B marker (1.22) — CYP2D6 was NOT significantly reduced (37864393)
  P-gp / ABC: review — retinoids/rexinoids reduce ABC-transporter expression/function in vitro, in vivo/clinical validation lacking (41303640)
  ROS-axis: fenretinide is ROS-generating (32144381); retinol palmitate lowered CPA/DOX toxicity in mouse S-180 cells (32846153)
  Other: oxazaphosphorine activation runs through CYP2B6/CYP3A4 (per the skill scaffold) — the induction above is a documented
         transcriptional effect; its consequence for ifosfamide/cyclophosphamide activation was NOT studied in any fetched source.
         ATRA clearance is CYP-inducible (8230282).
  Citation: 35545255, 37864393, 41303640, 32846153, 32144381, 8230282
Vitamin D (calcitriol / D3) — chemo screening:
  CYP3A4: 1α,25(OH)2D3 INCREASED hepatic CYP3A4 expression and midazolam 1'-hydroxylation in human hepatocytes in vitro;
          "unlikely to significantly influence liver detoxification enzymes apart from CYP3A4" (35184385); VDR transactivates
          CYP3A4/3A5 like PXR, species- and organ-specific (31867158)
  P-gp: not screened in a source I read for this output
  ROS-axis: not an antioxidant at the dietary level in any source read
  Other: SOLARIS, a phase 3 of high-dose D3 with fluoropyrimidine/platinum/irinotecan chemotherapy, did not show benefit (42545685)
  Citation: 35184385, 31867158, 42545685
Butyrate — not screened beyond §9.4: no CYP/P-gp source fetched. Written as: none found in the sources checked (PubMed pools above).
```
Not applied to any individual's medication list (`SCOPE.md`); that question belongs with the treating oncologist and the
hospital pharmacist.

---

## 10. Perishable status — verified live 2026-12-28 (ClinicalTrials.gov API v2, accessed this session)

| NCT | Title (abbrev.) | Status 2026-12-28 | Phase | Relevance |
|---|---|---|---|---|
| `NCT06403436` | TT125-802, advanced solid tumours | **COMPLETED** | 1 | p300/CBP-family agent; unchanged from v5 §7 |
| `NCT07355855` | ATRA + VAC, **rhabdomyosarcoma** | **RECRUITING** | 2 | retinoid + VAC; not Ewing/round-cell/CIC |
| `NCT06528769` | ATRA + cemiplimab, **leiomyosarcoma** | **RECRUITING** | 2 | retinoid + checkpoint; not Ewing/round-cell/CIC |
| `NCT04068597` | CCS1477/inobrodib, haematological malignancies | **RECRUITING** | 1/2 | haem only |
| `NCT07772024` | Inobrodib + pomalidomide + dexamethasone, myeloma | **RECRUITING** | 3 | haem only |
| `NCT03568656` | CCS1477, advanced tumours (CRPC, breast, NSCLC, solid) | **COMPLETED** | 1/2 | no sarcoma in conditions |
| `NCT00217412` | Vorinostat ± isotretinoin, recurrent/refractory paediatric solid tumours | listed **COMPLETED** | 1 | results/population not read |

The ClinicalTrials.gov search `CCS1477 OR inobrodib OR CBP/p300` returned **no sarcoma-directed record** among the 30 results
listed (the list is noisy). **Not searched:** EU CTIS, Drugs@FDA/EMA labels for ATRA, isotretinoin, romidepsin, vorinostat,
panobinostat (their **regulatory** status is `[VERIFY]` throughout this file), UMIN/ChiCTR (the ATRA + VAC trial's site
registry was not checked). **Tazemetostat** is not a candidate here; its withdrawal is quoted from `CLAUDE.md` (2026-12-27
verification) and **not re-fetched by me**.

---

## 11. Atypical-case notes — "fusion-agnostic" is CHECKED, not assumed (ADR-0029)

| Candidate | Fusion dependence | Checked how |
|---|---|---|
| p300/CBP inhibition (rationale) | **CIC-DUX4-fusion-confirmed or EWS::FLI1-dependent** — the evidence is a fusion's *activation domain recruiting p300* (38275898; 34642317) or an EWS::FLI1 enhancer programme (40890402; 39367409). **D4 phenocopy: no measurement.** | read from abstracts |
| Retinoids (RAR/RXR) | **Branch-split is partial:** 4/5 core receptors expressed on the CIC branch, machinery rewired (§3.8); **response unmeasured**; Ewing data are EWS-FLI1+ lines | Sim 40 individual values; **per-line n = 3** |
| Fenretinide | **fusion-confirmed only** (death attenuated when EWS-FLI1 knocked down; not EWS-ERG lines) | 17700534 |
| Class I HDACi | Ewing sensitivity **EWS-FLI1/EWS-ERG-dependent** (31025088); CIC branch **unmeasured** | 31025088, 34654445 |
| EZH2i | fusion-confirmed in each source; **0/27** is an **Ewing-proxy P1** number; on the CIC branch class-I promoters look competent (v5 §0 row 7) | register |
| Vitamin D / dietary arms | fusion-agnostic by construction (host exposure); **tumour-intrinsic response UNCHECKED** | — |

~5% of clinically and histologically similar cases have no confirmed fusion; **every "fusion-confirmed only" row above does
not apply to a tumour that is D4/D5**, and the p300/CBP rationale **may not apply** either.

---

## 12. Forward Hypotheses (not in the literature; each with a falsifier)

### [Forward Hypothesis 1] — Coactivator convergence: liganded RAR/RXR squelches p300/CBP off CIC::DUX4 targets
*Statement.* In a CIC::DUX4 cell with expressed RARA/RXR (night 15), pharmacologic retinoid **lowers *ETV1/4/5* expression**
by drawing limiting p300/CBP away from fusion-bound enhancers, so the retinoid is *additive* with, not antagonistic to, a
p300/CBP inhibitor on the fusion arm. *Basis.* RAR/RXR compete with SRF and NF-κB for limiting SRC-1/p300 (11641790; 22142826);
CDS depends on p300 occupancy (38275898; 34642317). *Design.* CDS line; retinoid at the pharmacologic range of §9.2;
RT-qPCR of *ETV1/4/5* and CUT&RUN for p300 and H3K27ac at fusion loci; include a **RAR antagonist** arm. *Falsifier.* No fall in
*ETV4/5* and unchanged p300 occupancy at an adequate retinoid exposure, **or** a fall that a RAR antagonist does not reverse
(then it is not receptor-mediated squelching). *Why untested.* Nobody has co-treated a CDS model with a retinoid.
`Theoretical`, **0.15**; **D1/D2-contingent**. *Lens:* a convergent outcome would be a *fusion-arm* effect, not an exit effect.

### [Forward Hypothesis 2] — A p300/CBP-independent, PCAF-dependent retinoid route is the one that survives p300/CBP inhibition, and its brake is *NRIP1*
*Statement.* On the CIC branch, *NRIP1* (RIP140) is high in all three lines (5.35–5.86 vs Ewing 0.12). RIP140 suppresses
RA induction and the suppression is **reversed most effectively by PCAF** (14581481); RXR/RAR recruit PCAF independently of
p300/CBP (9620851). So an RA response under p300/CBP inhibition would be **PCAF-gated and RIP140-limited**. *Design.* CDS line
± p300/CBP inhibitor (HAT-directed *and* bromodomain, to test the §3.4 mode question) ± retinoid ± *NRIP1* knockdown ± *KAT2B*
(PCAF) knockdown; readout *DHRS3*/*RARB*/*CYP26A1* by RT-qPCR and RARE-reporter. *Falsifier.* Retinoid response under p300/CBP
inhibition is **unchanged by *KAT2B* knockdown** (no PCAF dependence) **or** *NRIP1* knockdown does not change it. `Mechanistic`, **0.20**.
*Why untested.* Needs the §3.4 HAT-vs-bromodomain comparison that nobody has run. *Lens:* the arm is a *retinoid* arm, so §9.1 applies.

### [Forward Hypothesis 3] — The "retinoid-responsive" and "alkylator-responsive" states are separable by ALDH isoform, and the differentiation agent's lens call is ALDH1A1/3A1-dependent
*Statement.* Retinoid **sensitisation** of oxazaphosphorines (15470086; 16614850) requires *ALDH1A1*/*ALDH3A1* to be present
to be removed; on a branch that is already *ALDH1A1*-low (1.5261 · 0 · 0), the retinoid's *sensitising* arm has little to act on, leaving
the **G1-exit BLUNT** arm (§9.1) dominant. The call is therefore **branch-conditional**. *Design.* Isogenic CDS or Ewing lines ± *ALDH1A1*/*ALDH3A1*,
± retinoid, with **4-hydroxy-ifosfamide or mafosfamide** (the activated, ALDH-sensitive species; **not** 4-HC alone) and a
cell-cycle (EdU) readout; *ALDH3A1* must be measured because Sim 40 did not. *Falsifier.* Retinoid sensitises
4-hydroxy-ifosfamide **equally** in *ALDH1A1*-low and *ALDH1A1*-high lines. `Theoretical`, **0.20**.

### [Forward Hypothesis 4] — p300/CBP inhibition makes the HDACi arm *worse*, not better, at the differentiation readout, and the two should not be combined to "reinforce" exit
*Statement.* Because HDAC1/2-inhibitor-driven differentiation required p300 (40633623), a p300/CBP inhibitor + HDACi pairing
should **blunt the HDACi's differentiation readout** while possibly still adding anti-proliferative effect. *Design.* CDS/Ewing
line; entinostat (class I) ± A-485/iP300w; readouts: H3K27ac CUT&Tag at differentiation genes, neuronal/endothelial markers
(34654445), EdU. *Falsifier.* Differentiation-marker induction by the HDACi is preserved under p300/CBP inhibition.
`Theoretical`, **0.40**.

---

## 13. What I could not establish (and the red-team pass, Part D of the pre-output check)

**Red-team pass (one pass, recorded):**
1. **Load-bearing assumption:** that RAR/RXR transcription in *these* cells needs p300/CBP the way it does in F9, MEFs and mammary cells. **None of the dependence evidence is in a sarcoma.** If PCAF or another coactivator carries the load here (§3.4), `CONFLICT-2` shrinks to a nuisance.
2. **Disconfirmation searched for as hard as support:** I searched for p300/CBPi × retinoid *synergy* (none found); for PCAF/CTBP2/non-p300 routes (found PCAF, in vitro); and for any DDR-sensitising effect of p300/CBPi (found it, §9.3) — which **cuts against my own BLUNT framing** and I left it in.
3. **Alternative outside my lane:** a **non-acetylation** exit route — e.g. senolytic clearance after p300/CBP-inhibitor-induced senescence (39367409, PI3K pathway) is a *clearance* route, not differentiation, and sits closer to V1/V4; I flag it for the orchestrator.
4. **Flip test:** if the load-bearing assumption is wrong, the *asymmetry* conclusion (§3.9) survives — it rests on evidence weight, not on the antagonism — but the *hazard* annotation weakens. Entries are tagged driver- and assumption-contingent.
5. **Steer audit:** the brief steered me toward developing `CONFLICT-2`; I tested it (adding the squelching and PCAF alternatives and the ADR-0032 reading of TE441T) rather than confirming it.

**What I could not establish:**
1. **No pharmacological p300/CBP-inhibitor × retinoid experiment on RARE-driven differentiation exists in anything I could search** (§3.2) — so **antagonism, additivity and convergence are all untested**.
2. **Whether the HAT-domain tool (iP300w) and the bromodomain clinical agent (inobrodib) differ in their effect on RAR** — and whether Sim 34's "bromodomain" label for iP300w is a mislabel (§3.4). Abstract-level only.
3. **The exploratory §3.7 check is INDETERMINATE** (gate failed as declared). The 4 h pattern is post hoc.
4. **Anything about the reservoir.** No retinoid, HDACi or p300/CBPi experiment in a persister-enriched round-cell model was found (PubMed only; Europe PMC full-text, bioRxiv not exhaustively searched). Established lines are CD99-high — and retinoid raised CD99 (38785514, abstract), i.e. moved cells *toward* the bulk state.
5. **Retinoid × ifosfamide specifically.** Every lens datum is cyclophosphamide/4-HC, doxorubicin, melphalan or temozolomide. **No ifosfamide-specific retinoid, HDACi or p300/CBPi study was found.**
6. **ALDH1A3's role in oxazaphosphorine detoxification** — not established in what I fetched; *ALDH3A1* unmeasured on the branch.
7. **Whether TE441T belongs in the CIC-DUX4 branch** (ADR-0032) — discharged inside DepMap, not resolved; it matters because it is the line that departs from the NCC pair on *ALDH1A1/1A3* and *DHRS3*.
8. **Regulatory status** of ATRA, isotretinoin, romidepsin, vorinostat, panobinostat, ST1926 — `[VERIFY]`; Drugs@FDA/EMA not queried tonight.
9. **Full text** of every paper except where noted — all mechanism statements are abstract-level, `[VERIFY]` for anything needing figures or methods (including the 5–10 µM RA concentration, which I could not re-confirm from the abstract tonight).
10. **38785514's CD99 observation** is from the abstract; the exact RA concentration is not.
11. **41279630 (bioRxiv)** is a preprint; no peer-reviewed version was looked for.

---

## 14. Verification, citation hygiene and tooling record (2026-12-28)

- **Every PMID in the bibliography below was returned by `scripts/pubmed_fetch.py` in this session** (queries listed in §3.2, §3.4, §4,
  §7, §9, and a targeted `[uid]` re-fetch of the 21 PMIDs carried from v6, all of which resolved). Retraction/erratum flags
  surfaced by the script in the pools I used (e.g. 15934135, 10409727, 42991029, 23959866, 19817970, 35211197, 19888899,
  35609308, 31292436, 29590644) are **none of the PMIDs I cite**; none of my cited records was flagged.
- **Lineage warnings honoured:** I did **not** re-cite **PMC10814785**. **PMID 38275898** is cited **only** for CIC-DUX4–p300
  interaction and p300 essentiality, both of which are in its abstract; its abstract contains **no** mention of BRD4, EZH2 or CDK4
  (consistent with the audit). **dCBP-1 / PMC8511258** not cited; the p300/CBP degrader cited is **BT-O2C (40093518)**.
- **Grounding:** `scripts/openmed_ner.py --team v3-differentiation` ran (exit 0; models `oncology_detection_superclinical`,
  `chemical_detection_pubmed`; 83 spans). All **58** listed entity strings matched an NER span under a **loose substring match** —
  grounding confirms recognised terms only, not facts or tiers. Entities file `/tmp/v7_diff_entities.txt` (scratch).
- **Research-assist ranking** (`research_models.py rank --rerank`) was used for reading order only; a score is not a tier.
- **Scratch only:** `/tmp/v7_diff_*.jsonl`, `/tmp/v7_abs.py`, `/tmp/v7_diff_run/ra_under_ip300w.py`. No sim directory, no MANIFEST,
  no `grounding.tsv` and no register row was written (I was instructed to write one file). **For the orchestrator:** §3.7 would
  need a `sims/NN-*/` home and a MANIFEST if promoted; it adds **no independent night** to `L-D1-CAUSAL` (same resource as Sim 34).
- **Not run:** DepMap re-read (instructed not to); Federal Register/Drugs@FDA/EMA lookups; EU CTIS.

---

## 15. Bibliography — every PMID returned by `pubmed_fetch.py` this session (abstract-level unless stated)

**`CONFLICT-2` / coactivators:** 24416428 (C646 + ATRA, myeloma, melphalan) · 21220944 (CBP/p300 dKO MEFs) · 12646247 (CBP/p300 in HMEC) ·
9607768 (p300 vs CBP, F9) · 23775127 (CTBP2→p300, RAR/RXR) · 9445474 (CBP domains in RAR) · 9445475 (factor-specific HAT requirement) ·
9620851 (PCAF as nuclear-receptor coactivator) · 14581481 (RIP140 vs PCAF) · 9626662 (RIP140 vs SRC-1) · 11641790 (RAR vs SRF, limiting p300) ·
22142826 (bexarotene releases p300) · 12392082 (CBP/p300 and RARβ in colon cancer cells) · 41279630 (**bioRxiv preprint**, CoREST–p300, AML) ·
40633623 (HDAC1/2i differentiation reversed by p300 degradation, CRC) · 35902886 (catalytic vs BET inhibition, IFNγ) · 27381264 (VPA lowers Cbp/p300) · 28953875 (A-485 discovery)
**p300/CBP in CIC-DUX4 / Ewing / haem:** 34642317 · 38275898 (**p300 interaction only**) · 41299516 · 40093518 · 39367409 · 40890402 · 37995682 ·
42702301 · 42291750 · 42440809
**Retinoids:** 38785514 · 17700534 · 32144381 · 21755593 · 10519894 · 37858275 · 39550391 · 43173910 · 29487199 · 28412739 · 15688616 ·
21633925 · 15470086 · 16614850 · 38350880 · 32846153 · 34935967 · 35545255 · 37864393 · 41303640 · 12512741 · 12652617 · 8230282
**HDAC:** 34654445 · 31025088 · 27956629 · 29397557 · 41463266 · 40478628 · 31146004 (title-level only)
**Vitamin D / dietary:** 42545685 · 43014140 · 41872253 · 32916897 · 35184385 · 31867158 · 40759300 · 8127329 · 8602180
**Case / cell-cycle context (carried, re-fetched):** 40542203 · 38438376
**Also read at abstract level tonight:** 34345016 · 42677456 · 19289832 · 31146004 (HDACi-induced *ATP2A3* with p300 at the promoter, HCC; used only as a near-miss in §4)
**Registry (ClinicalTrials.gov API v2, 2026-12-28):** NCT06403436 · NCT07355855 · NCT06528769 · NCT04068597 · NCT07772024 · NCT03568656 · NCT00217412
**Unresolvable identifiers printed:** **0.** Named claims with `[no direct citation]`: the anacardic-acid HAT-inhibitor aside (§4) and the NRIP1 = RIP140
alias (taken from Sim 40's own annotation, not a fetched source).
