# Era-B Citation Verification Pass — 2026-12-18

> **One-line summary.** This artifact full-text- or abstract-verifies the ten load-bearing citations of the
> Era-B evidence spine (`chemosensitivity-ddr-cellstate-layer.md` §2–§5 plus the `CASE-BASELINE.md` §2
> FISH guardrail) against live primary sources, and records per-item whether the ADR-0020 promotion gate
> is cleared. It deliberately **excludes** any re-analysis of the biology, any change to the driver
> posterior, any new recommendation, and any edit to the Era-A or Era-B artifacts themselves.
>
> **Confidence: high** — every identifier was resolved against the live NCBI E-utilities this session and
> seven of ten claims were checked against the authors' own wording; the three residual uncertainties are
> named explicitly in §5.
>
> **Research simulation / verification bookkeeping only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation.**

**Date:** 2026-12-18 · **Author:** verification worker (automated pass) · **Scope:** Era-B spine only.

---

## 0. Why this pass was possible now

`CASE-BASELINE.md` §7 records that on **2026-08-02** PubMed, PMC, nature.com, EuropePMC, Crossref and the
NCBI E-utilities **all returned HTTP 403** through that session's proxy. Every Era-B citation was therefore
stamped `[VERIFY]`, and ADR-0020's mandatory gate blocked the whole Era-B spine from entering any
`protocol-vN.md`.

**In this session egress is open.** Verified live on 2026-12-18: `eutils.ncbi.nlm.nih.gov` → HTTP 200,
`clinicaltrials.gov` API v2 → 200, `rest.uniprot.org` → 200, `huggingface.co` → 200. All lookups below were
made through the E-utilities (`esearch` / `esummary` / `efetch`, PubMed and PMC) plus targeted web search,
per `docs/09-verification-sources.md` §2 "Literature & accessions".

**This pass clears or fails the ADR-0020 gate *per item*, not wholesale.** Four of the ten items did not
survive as stated (§3), and two of those are structural rather than cosmetic.

---

## 1. Verification table

"Read" column: **FT** = PMC full text read · **ABS** = abstract/record read · **—** = not found.
Per ADR-0020, `[VERIFY]` is stripped only where the text actually read carries the *specific* claim.

| ID | Claim as stated in the artifact | Citation as given | Resolves? | Read | Supports claim as stated? | Corrected / added citation |
|---|---|---|---|---|---|---|
| **C1** | POLE upregulation + proficient DNA repair is the DDR phenotype of canonical CIC::DUX4 | *npj Precis Oncol* 2025, DOI 10.1038/s41698-025-00985-8 | **YES** — **PMID 40542203**, PMC12181340, DOI as given | **FT** | **YES** (with a method caveat, §2.1) | Add authors/pages: **Seligson ND, Paragji A, Shahalam F, Yilma B, Chen JL.** *npj Precis Oncol* 2025;9(1):199 |
| **C2** | ~30% of CIC patients have a good chemo response, "lower than Ewing" | Connolly et al., *Cancer Medicine* 2022, PMC9041083 | **YES** — **PMID 35178869**, PMC9041083, DOI 10.1002/cam4.4580 | **FT** | **NO** on the number; **PARTIAL** on the direction | No source found for "~30%". See §3.1 |
| **C3** | EWS-FLI1 directly transactivates SLFN11, driving Ewing chemo-sensitivity | Tang et al., *Clin Cancer Res* 2015, DOI 10.1158/1078-0432.CCR-14-2112 | **YES** — **PMID 25779942**, PMC4573368, DOI as given | **ABS** | **YES** on transactivation; **PARTIAL** on "chemo-sensitivity" scope (§2.2) | Correct as given. Full: **Tang SW, Bilke S, Cao L, Murai J, et al.** *Clin Cancer Res* 2015;21(18):4184–93 |
| **C4** | EZH2 deposits H3K27me3 over the SLFN11 locus; adding EZH2i to cytotoxic therapy prevented acquired resistance in SCLC models ("chemosensitive relapse") | Gardner et al., *Cancer Cell* 2017 | **YES** — **PMID 28196596**, PMC5313262, DOI 10.1016/j.ccell.2017.01.006 | **ABS** | **YES — fully, verbatim** | Add locator: **Gardner EE, Lok BH, Schneeberger VE, et al.** *Cancer Cell* 2017;31(2):286–299 |
| **C5** | Class-I HDACi (entinostat, romidepsin) **and 5-azacytidine** reactivate silenced SLFN11 and re-sensitise to DNA-damaging agents | Murai et al., *Clin Cancer Res* 2018;24(8):1944 | **YES** — **PMID 29391350**, PMC5899656, DOI 10.1158/1078-0432.CCR-17-0443; vol/issue/page exact | **FT** | **PARTIAL** — HDACi half YES; **azacytidine half NO**; **author wrong** | **Tang SW, Thomas A, Murai J, Trepel JB, Bates SE, Rajapakse VN, Pommier Y.** *Clin Cancer Res* 2018;24(8):1944–1953. First author is **Tang**, not Murai |
| **C6** | GPX4 loss kills drug-tolerant persisters and prevented tumour relapse in mice; persister state reversible/epigenetic, **KDM5A/B-associated** | Hangauer et al., *Nature* 2017, PMID 29088702 | **YES** — PMID as given, PMC5933935, DOI 10.1038/nature24297 | **FT** | **YES** on GPX4 + reversibility; **NO** on KDM5A/B | GPX4: **Hangauer MJ, Viswanathan VS, Ryan MJ, et al.** *Nature* 2017;551(7679):247–250. KDM5A: **Sharma SV, Lee DY, Li B, et al.** *Cell* 2010;141(1):69–80, **PMID 20371346**, PMC2851638 |
| **C7** | Chemotherapy lymphodepletion vacates IL-7/IL-15 cytokine sinks **and depletes Tregs** → homeostatic-proliferation rebound | *Cancer Res* 2005;65(20):9547 | **YES as a record** — **PMID 16230420**, DOI 10.1158/0008-5472.CAN-05-1175 | **ABS** | **NO — wrong paper, and the Treg clause is contradicted** | Cytokine-sink half: **Gattinoni L, Finkelstein SE, Klebanoff CA, et al.** *J Exp Med* 2005;202(7):907–912, **PMID 16203864**, PMC1397916, DOI 10.1084/jem.20050732. Treg clause: **no supporting source**, see §3.2 |
| **C8** | Ewing ~53% good histologic response (the comparator for C2) | *uncited* | **n/a** | **ABS** (candidates) | **UNSOURCED** — and probably a transplanted number (§3.3) | Nearest verifiable figure: **Aso A, Aiba H, Traversari M, et al.** *Skeletal Radiol* 2024;53(12):2653–2664, **PMID 38713225** — 83/184 (**45%**) with ≥95% necrosis. For the CIC-vs-Ewing contrast: **Antonescu CR, Owosho AA, Zhang L, et al.** *Am J Surg Pathol* 2017;41(7):941–949, **PMID 28346326**, PMC5468475 — Ewing 5-yr OS **77%** vs CIC **43%**, p=0.002 |
| **C9** | NK cells reconstitute first after chemotherapy lymphodepletion, weeks-to-months ahead of T cells | *uncited*, `[Established … VERIFY specific source]` | **n/a** | **ABS** | **PARTIAL — now sourceable, but the wording overstates it** (§3.4) | **Mackall CL, Fleisher TA, Brown MR, et al.** *Blood* 1994;84(7):2221–2228, **PMID 7919339**; and **Williams AP, Bate J, Brooks R, et al.** *eJHaem* 2020;1(1):142–151, **PMID 35847713**, PMC9176016, DOI 10.1002/jha2.27 |
| **C10** | CIC break-apart FISH has a documented **14–46%** false-negative rate, and short-read callers **filter CIC::DUX4 on the DUX4 repeats** | *uncited* (`CASE-BASELINE.md` §2) | **n/a** | **ABS** | **PARTIAL** — range verified as **14–43%**, not 14–46%; the "repeat-filtering" mechanism is **unsourced** | FN rate: **Yoshida A, Arai Y, Kobayashi E, et al.** *Histopathology* 2017;71(3):461–469, **PMID 28493604**, DOI 10.1111/his.13252 (**14%**) · **Koo SC, Cardenas M, Stow P, et al.** *Arch Pathol Lab Med* 2025;149(10):913–921, **PMID 39985394**, DOI 10.5858/arpa.2024-0407-OA (**20%**, 3/15) · **Cloutier JM, Al-Rohil RN, Patel RM, Ko JS, Linos K.** *J Cutan Pathol* 2025;52(4):324–331, **PMID 39921488**, PMC12435752, DOI 10.1111/cup.14792 (**26–43%** pooled, 36 studies / 436 cases). Caller failure: **Panagopoulos I, Gorunova L, Bjerkehagen B, Heim S.** *PLoS One* 2014;9(6):e99439, **PMID 24950227**, PMC4064965 |

**Headline: 10/10 given identifiers resolved — zero fabricated PMIDs, PMCIDs or DOIs in the Era-B spine.**
The failures are all *attribution* and *number* failures, not invented-reference failures. On the specific
claim attributed: **4 YES · 4 PARTIAL · 2 NO**.

---

## 2. Per-item notes on the items that passed

### 2.1 C1 — verified, with an important method caveat
`[Clinical-genomic / Preclinical-Cell — expression-level]` · **Evidence in CIC-DUX4 specifically: YES — this is
the one genuinely CIC-DUX4-direct citation in the Era-B spine.**
*Mechanism as actually demonstrated:* in 39 CIC::DUX4 patients drawn from 28,636 sarcoma cases in the Tempus
AI database (Tempus xT targeted DNA + transcriptome, routine clinical care), **POLE and five DNA-repair
pathway signatures are transcriptionally upregulated** in CDS versus Ewing samples, and in CDS cell lines
versus shRNA CIC::DUX4 knockdown; homologous recombination was the most consistently highly expressed
pathway; POLE correlated positively with MKI67. TMB was low (median 0.8 mut/Mb) and no tumour was MSI-high —
an independent genome-stability corroboration.
*Caveat that matters for Era-B reasoning:* this is **pathway-expression evidence, not a functional DDR
assay** — no comet assay, no RAD51 foci, no measured repair capacity. The paper itself says the data "**may
explain**" the chemotherapy-resistant phenotype. So the Era-A premise "CIC::DUX4 is repair-proficient and
therefore chemo-resistant" rests on an expression correlate plus a clinical association, which is exactly
the kind of claim `CASE-BASELINE.md` §5a already down-weights for this patient. Verification **confirms the
citation without strengthening the inference**.
*Confidence (axis 2):* Directness **P0 for CIC-DUX4 biology** — but under §5a this case has no P0 anchor, so
it enters at the D1+D2 posterior (~0.36). Reproducibility: single cohort, single database, n=39.

### 2.2 C3 — verified on the molecular claim, narrower than the artifact implies on the drug claim
`[Preclinical-Cell + Clinical-correlative]` · **Evidence in CIC-DUX4 specifically: None direct** (Ewing; P1
under §5a, up-weighted).
*Mechanism:* EWS-FLI1 binds near the SLFN11 transcription start site and positively regulates SLFN11; higher
SLFN11 correlated with better tumour-free survival in Ewing patients.
*The scope gap:* the drug sensitivities the paper actually demonstrates are to **camptothecin and
PARP-inhibitor + temozolomide combinations** — the TOP1/PARP axis. It does **not** demonstrate SLFN11-driven
sensitivity to the alkylators, anthracycline or TOP2 poison that make up VDC/IE. The artifact's phrase
"driving Ewing chemo-sensitivity" is therefore broader than the cited evidence. This does not overturn the
Era-B cell-state read, but it means the step from "SLFN11-competent" to "that is why ifosfamide worked" is a
**mechanistic extrapolation across damage classes, not a cited result** — and it should be labelled as such.

### 2.3 C4 — the cleanest pass in the set
`[Preclinical-Animal]` · **Evidence in CIC-DUX4 specifically: None direct** (SCLC PDX; P3 under ADR-0014).
The abstract carries both halves of the claim in the authors' own words: H3K27me3 deposition "within the
gene body of SLFN11" (the artifact's "over the SLFN11 locus" is a fair, if slightly looser, paraphrase), and
"Inclusion of an EZH2 inhibitor with standard cytotoxic therapies **prevented emergence of acquired
resistance** and augmented chemotherapeutic efficacy." "Chemosensitive relapse" is the paper's own title
term. **`[VERIFY]` stripped.** The §4 dual-purpose epigenetic argument's central citation stands.
*Feasibility (axis 3) is unchanged and still binding:* **F3**, and tazemetostat's US status remains an
R4 regulatory closure. Status facts are perishable and were **not** re-verified in this pass — this pass
covered literature citations only, not regulatory status.

### 2.4 C6 (GPX4 half) — verified fully
`[Preclinical-Animal]` · **Evidence in CIC-DUX4 specifically: None direct**; Hangauer's panel contains no
round-cell sarcoma, so the claim is class-level (P3/P4).
"Loss of GPX4 function results in selective persister cell ferroptotic death in vitro and **prevents tumour
relapse in mice**" — verbatim. Reversibility is demonstrated in the full text (BT474 persisters regrow and
re-acquire lapatinib sensitivity; "reversible, nonmutational mechanisms"). **`[VERIFY]` stripped on the
GPX4 and reversibility claims.** One wording note: Hangauer says **"nonmutational"**; the word *epigenetic*
does not appear anywhere in the paper. The artifact's "epigenetic" framing is imported from Sharma 2010.

---

## 3. Claims that did NOT survive verification

### 3.1 C2 — "~30% of CIC patients have a good chemo response" is not in the cited paper
**Verdict: NO on the number, PARTIAL on the direction.**

Connolly EA et al. (PMID 35178869, PMC9041083) resolves exactly as cited and was read in full. **The string
"30%" does not occur anywhere in the paper**, and no response-rate figure of that kind is reported. What the
paper actually reports:

- 18 patients total; 7 with advanced disease at diagnosis.
- "Durable systemic therapy responses occurred infrequently with a **median duration of systemic treatment
  response of 2.1 months**."
- **One** durable complete response of metastatic disease to VDC/IE.
- Responses to pazopanib (n=1) and pembrolizumab (n=1): none.
- Neoadjuvant histologic response was **evaluable in three patients only**: >90% therapy-related change
  (1), 50% necrosis (1), <50% necrosis (1).

**Most likely provenance of "~30%":** that last line — **1 of 3 = 33%**. If so, an n=3 denominator has been
presented as a population response rate for a disease. That is a material overstatement and it propagates
directly into `CASE-BASELINE.md` §1 ("responds well in only ~30% of patients") and into Sim 10's
`P(response | D1)` parameterisation.

**What the paper does support:** the *qualitative* direction. Its introduction states CIC-rearranged sarcomas
"are linked to poorer treatment responses and survival outcomes **compared to Ewing sarcoma**" — but as a
cited assertion (the paper's ref 2 = Antonescu 2017), not as an original finding of this series.

**Better-grounded substitutes, all verified this session**, which support "worse than Ewing" on survival
rather than on response rate:
- Antonescu 2017 (PMID 28346326): CIC 5-yr OS **43%** vs stage/age-matched Ewing **77%**, p=0.002.
- Palmerini E et al., GRACefUl, *Eur J Cancer* 2023;183:11–23, **PMID 36791667**: 3-yr OS **39.6%** (95% CI
  27.7–51.3) in 88 CIC-rearranged cases.
- Brahmi M et al., *Cancer Med* 2023;12(7):7801–7807, **PMID 36537582**, PMC10134374: 79 patients, median OS
  **18 months**, no difference between Ewing-style and STS-style regimens.
- Wittmann Dayagi T et al. (CanSaRCC), *Cancer Med* 2026;15(1):e71495, **PMID 41554678**, PMC12815609:
  "Chemotherapy benefit remains uncertain."

**Consequence:** the Era-B premise "a deep chemo response is atypical for canonical CIC-DUX4" survives — it
is supported by C1 (repair-proficient phenotype) and by the four survival series above — but the specific
**30% figure must be retracted in place** and either re-derived or replaced with "durable responses are
infrequent and short (median 2.1 months)". **Flagged for `findings-ranking.md` maintenance.**

### 3.2 C7 — wrong paper, and the Treg clause is actively contradicted
**Verdict: NO. This is the most consequential finding in the pass.**

PMID 16230420 resolves to **Wang LX, Shu S, Plautz GE**, *Cancer Res* 2005;65(20):9547–54, "Host
lymphodepletion augments T cell adoptive immunotherapy through **enhanced intratumoral proliferation of
effector cells**." The volume/issue/page are exactly as cited, so this is a real record — but it is not a
paper about cytokine sinks, and on three points it says something different from, or opposite to, the claim:

1. **It is not chemotherapy.** The conditioning is **total body irradiation** in murine MCA 205 models.
2. **It names a different mechanism.** The benefit is attributed to enhanced **antigen-driven intratumoral
   proliferation** of T-effector cells. IL-7 and IL-15 are not mentioned in the abstract; "cytokine sink" is
   not the paper's frame.
3. **It argues against the Treg clause.** "In this tumor model, **intratumoral T(reg) cells were not
   detected**; consequently, intratumoral T-effector cells produced identical amounts of IFN-γ … irrespective
   of total body irradiation conditioning."
4. **Its conclusion partly undercuts the window framing.** "Total body irradiation was **not required** for
   immunologically specific curative therapy … provided that a 3- to 12-fold higher T-cell dose was
   administered." The paper's own point is that lymphodepletion is *substitutable by dose*, not obligatory.

**Correct source for the cytokine-sink half:** **Gattinoni L et al.**, *J Exp Med* 2005;202(7):907–912,
**PMID 16203864**, PMC1397916 — "Removal of homeostatic cytokine sinks by lymphodepletion enhances the
efficacy of adoptively transferred tumor-specific CD8+ T cells." `[Preclinical-Animal]`. This paper does
state that "**the γC cytokines IL-7 and IL-15 were required**" and that lymphodepletion "removes endogenous
cellular elements that act as **sinks** for cytokines." That half of the artifact's claim is therefore
sourceable — just not to the paper cited.

**But Gattinoni refutes the other two halves of the same sentence:**
- **Treg depletion:** "Elimination of CD4+CD25+ regulatory T cells has been proposed as a key mechanism …
  We found that **even in the genetic absence of T reg cells**, a nonmyeloablative regimen substantially
  augmented CD8+ T cell reactivity." Treg removal is explicitly *not* the operative mechanism.
- **"Homeostatic-proliferation rebound":** "enhanced antitumor efficacy … was caused by **increased function
  rather than increased numbers** of tumor-reactive T cells, **as would be expected by homeostatic
  mechanisms**." The paper names and rejects the proliferation framing.

**Net effect on the layer.** §5's immunological-window argument (item 2) and **FH-10.3** rest on this
sentence. After verification, the defensible version is narrower: *lymphodepletion raises the per-cell
functional capacity of tumour-reactive CD8+ T cells by freeing IL-7/IL-15*, which is still a real and
citable rationale for acting in the post-chemotherapy window — but the Treg-trough and
homeostatic-proliferation components must be **dropped**, and FH-10.3's falsifier ("no Treg trough in this
patient") is no longer a valid falsifier because the mechanism it tests was never the operative one. Note
also that both candidate papers use **irradiation**, not chemotherapy, as the depleting agent — a transfer
step the layer did not flag.

### 3.3 C8 — "Ewing ~53% good histologic response" is unsourced and looks like a transplanted number
**Verdict: UNSOURCED.**

No source states this. The **53%** that exists in the immediate citation neighbourhood is a *different
quantity for the other disease*: Connolly's introduction, quoting Antonescu 2017, reads "the 2- and 5-year
overall survival (OS) rates were **53%** and 43%" — i.e. **CIC 2-year overall survival**. The artifact's
table presents 53% as *Ewing good histologic response*, in the row immediately adjacent to the (also
problematic) CIC 30%. I cannot prove the provenance, but the coincidence of value, source paper and
adjacency makes a number-transplant the most parsimonious explanation, and I am flagging it as such rather
than hiding it.

**Verified real figures that could replace it**, with the caveat that **none of them is commensurable with
C2** (see below):
- **45%** — Aso A et al., *Skeletal Radiol* 2024;53(12):2653–2664, PMID 38713225: 83 of 184 Ewing patients
  with tumour necrosis ≥95% after neoadjuvant chemotherapy. `[Clinical]`
- Mean histological response **83%** across 474 localized Ewing of bone — Righi A et al., *Eur J Surg Oncol*
  2021;47(7):1778–1783, **PMID 33622576** (proportion of good responders not given in the abstract).
- Euro-EWING99 defines a "good histologic response" as **<10% viable cells** — Le Deley MC et al., *J Clin
  Oncol* 2014;32(23):2440–8, **PMID 24982464**. Useful for the threshold, not for a rate.

**The deeper problem is commensurability, not the number.** C2's "good chemo response" in CIC is
RECIST/clinical response in a largely advanced-disease cohort; C8's Ewing figure is *histologic necrosis at
resection in localized bone disease*. Putting "~30%" and "~53%" side by side in one table implies a
like-for-like comparison that does not exist. Even with both numbers corrected, **the comparison itself
should be re-stated as survival-based** (Antonescu's 43% vs 77%), which is the one axis on which CIC and
Ewing have actually been compared head-to-head in a matched cohort.

### 3.4 C9 — now sourceable, but the stated wording overstates the asymmetry
**Verdict: PARTIAL.** `[Established — haematopoietic reconstitution kinetics]`, downgraded in *scope*, not
tier. **Evidence in CIC-DUX4 specifically: None direct.**

Two real sources support the operational conclusion:
- **Mackall CL et al.**, *Blood* 1994;84(7):2221–2228, **PMID 7919339**: during intensive chemotherapy for
  cancer, CD4+ T cells fell 588→105/mm³ (p=0.0002), CD8+ 382→150 (p=0.0009), B cells 149→4 (p=0.01), while
  "**natural killer cell numbers did not show significant declines**" (171±30 → 114±24, p=0.19).
- **Williams AP et al.**, *eJHaem* 2020;1(1):142–151, **PMID 35847713**: "CD4 T cells remained significantly
  reduced 18 months after treatment, but CD8 cells and **natural killer cells recovered to normal values**."

**What this does and does not license.** It supports: *NK cells are relatively spared during cytotoxic
chemotherapy and return to normal while the CD4 T-cell compartment stays depleted for a year or more.* That
is enough to carry the NK-first sequencing argument. It does **not** support the artifact's literal wording
"NK cells reconstitute **first** … weeks-to-months ahead of **the T-cell compartment**", because in Williams
the **CD8** compartment recovers alongside NK — the asymmetry is NK/CD8 versus CD4, not NK versus T. The
claim should be re-worded accordingly.

Two transfer caveats the artifact did not carry: both cohorts are haematologic-malignancy-weighted
(Mackall: intensive chemotherapy at the NCI Pediatric Branch; Williams: UKALL 2003 paediatric ALL), so this
is **P3** on the ADR-0014 ladder, not `Established-in-this-setting`; and neither studies ifosfamide
specifically.

### 3.5 C5 — right paper, wrong first author, and one drug that is not in it
**Verdict: PARTIAL.** Two separate defects:

1. **Attribution.** The record is **Tang SW, Thomas A, Murai J**, et al. — Tang, Thomas and Murai
   "contributed equally", but the first author is **Tang**, not Murai. Citing it as "Murai et al." will not
   resolve for a reader. (Note the collision risk: Tang SW is *also* first author of C3. Both are Pommier-lab
   papers; the Era-B spine cites two different Tang-first-author SLFN11 papers and labels one of them Murai.)
2. **5-azacytidine.** The strings "azacytidine" and "azacitidine" **do not appear in the paper**. What the
   paper's introduction cites — as *other groups'* prior findings, its refs 9 and 13 — is that "the DNA
   demethylating drug, **5-aza-2′-deoxycytidine (decitabine)** and the EZH2 inhibitor, EPZ011989 induced
   SLFN11 expression." Decitabine is a different agent from azacitidine (same hypomethylating class,
   different incorporation and PK). So the artifact attributes to this paper (a) a drug it never tested and
   (b) under a name no source used.

**The HDACi half is fully verified** and `[VERIFY]` is stripped on it: class I HDAC inhibitors
(**romidepsin, entinostat**) strongly induced SLFN11 mRNA and protein across a broad cancer cell panel
while class II (rocilinostat) did not; SLFN11 rose in PBMCs of cutaneous T-cell lymphoma patients treated
with romidepsin; camptothecin + class I HDACi was synergistic in many lines. `[Preclinical-Cell, with a
clinical pharmacodynamic correlate]`. Note the re-sensitisation was shown for **camptothecin, topotecan,
hydroxyurea and cisplatin — but explicitly not paclitaxel** — again the TOP1/replication-stress axis rather
than the VDC/IE alkylator axis (same scope gap as C3).

### 3.6 C6 (KDM5A/B half) — not in Hangauer
**Verdict: NO, with a correct source available.** "KDM5", "JARID" and "H3K4" appear **nowhere** in Hangauer
2017 (full text searched). The correct source is Hangauer's own reference 2: **Sharma SV et al.**, *Cell*
2010;141(1):69–80, **PMID 20371346**, PMC2851638 — drug-tolerant persisters "maintain viability via
engagement of IGF-1 receptor signaling and an altered chromatin state that requires the histone demethylase
**RBP2/KDM5A/Jarid1A**." `[Preclinical-Cell]` — PC9 EGFR-mutant lung cancer under erlotinib, i.e. a
targeted-therapy persister model, not a chemotherapy one.

**KDM5B is still unsourced.** Sharma names KDM5A/RBP2/Jarid1A only. The artifact's "KDM5A/KDM5B-associated"
should be narrowed to KDM5A unless a KDM5B source is supplied. One useful by-product: Sharma also reports
that persisters are selectively ablated by **IGF-1R inhibitors or chromatin-modifying agents** — a
mechanistic route the Era-B layer's reservoir section does not mention at all, and which is fusion-agnostic.

### 3.7 C10 — range overstated by 3 points at the top; the mechanism clause is invented
**Verdict: PARTIAL.** This one matters because it underpins the `CASE-BASELINE.md` §2 guardrail and hence
the "cryptic CIC-DUX4 still ~26%" posterior.

**The false-negative half is well-supported, and in fact better-supported than the baseline claims** — three
independent sources, none previously cited:

| Source | Design | FISH false-negative rate |
|---|---|---|
| Yoshida A et al., *Histopathology* 2017;71(3):461–469, PMID 28493604 | 4 FISH-negative / RNA-seq-positive CIC-DUX4 cases vs 9 FISH-positive, single centre | "We estimated that the FISH false-negative rate for CIC-rearranged sarcomas was **14%**" |
| Koo SC et al., *Arch Pathol Lab Med* 2025;149(10):913–921, PMID 39985394 | 44 tumours, 25 tested by FISH + RNA-seq + methylation array, St Jude | **20%** (3/15) for FISH; 14% (2/14) each for RNA-seq and methylation array |
| Cloutier JM et al., *J Cutan Pathol* 2025;52(4):324–331, PMID 39921488, PMC12435752 | Systematic review, 36 studies, 436 CIC-rearranged sarcomas (ASDP Appropriate Use Criteria) | "**a false-negative rate that ranges from 26% to 43%**" |

So the defensible range is **14–43%**, not 14–46%. A 3-point overstatement is small, but the baseline quotes
it as a precise literature range, so it should be corrected to **"14–43%"** and attributed. Cloutier
additionally confirms the second-line claim: "**Next-generation sequence RNA fusion analysis also carries a
risk of false negatives**, which may be partly mitigated through manual data review."

**The mechanism clause is where this fails.** "Short-read callers **filter** CIC::DUX4 **on the DUX4
repeats**" is **not what any source says.** The verified phenomenon is caller *failure*, documented in
**Panagopoulos I et al.**, *PLoS One* 2014;9(6):e99439, **PMID 24950227**, PMC4064965: on a t(4;19)
small-round-cell tumour, FusionMap, FusionFinder and ChimeraScan returned **1017, 102 and 101** fusion
transcripts respectively and **CIC-DUX4 was in none of them**, while a plain `grep` of the fastq for 20 nt
of CIC exon 20 recovered **15 chimeric CIC-DUX4 reads**. The authors attribute this to callers' "imperfect
both sensitivity and specificity" and separately note the fusion region is **GC-rich** (requiring a special
polymerase for RT-PCR). They do **not** invoke repeat-based filtering. Antonescu 2017 adds a related
independent data point: a CIC-DUX4 fusion was demonstrable in only **57%** of 115 CIC-rearranged sarcomas,
with DUX4 on 4q35 in 35% and on 10q26 in 22% — the two-locus structure is real, but no source ties it
causally to caller filtering.

**Recommended wording for any future restatement:** "CIC break-apart FISH has a documented false-negative
rate of **14–43%** (Yoshida 2017; Koo 2025; Cloutier 2025), and standard short-read fusion callers have been
documented to miss CIC::DUX4 entirely on data in which the fusion is present (Panagopoulos 2014); the
mechanism of that caller failure is **not established** in the cited literature." **The guardrail survives
and is arguably strengthened — only its mechanistic gloss fails.**

---

## 4. ADR-0020 gate status after this pass

ADR-0020: *no Era-B finding may be promoted into a `protocol-vN.md` until it is full-text-verified against a
live source with the PMID/DOI confirmed inline.* Promotion itself remains **user-gated** (CLAUDE.md §0) —
this section says what is now *eligible*, not what should be promoted.

### 4a. PROMOTABLE — `[VERIFY]` stripped, PMID/DOI confirmed inline, claim matches source

1. **C1 — POLE upregulation + proficient DNA-repair pathway *expression* is a feature of CIC::DUX4
   sarcomas.** PMID 40542203. Full text read. Promotable **as worded here**, i.e. expression-level, n=39,
   single database, "may explain" — not as a functional repair-capacity finding.
2. **C4 — EZH2-mediated H3K27me3 deposition within the SLFN11 gene body underlies chemosensitive relapse in
   SCLC; adding an EZH2i to cytotoxic therapy prevented emergence of acquired resistance in PDX models.**
   PMID 28196596. The central citation of §4's dual-purpose epigenetic argument. Promotable at
   `Preclinical-Animal`, Directness **P3**, feasibility **F3** (status perishable, not re-verified here).
3. **C6-GPX4 — GPX4 loss causes selective ferroptotic death of drug-tolerant persisters and prevents tumour
   relapse in mice; the persister state is reversible and nonmutational.** PMID 29088702. Full text read.
   Promotable at `Preclinical-Animal`, class-level, no round-cell sarcoma in the panel.
4. **C5-HDACi — class I HDAC inhibitors (romidepsin, entinostat), but not class II, induce SLFN11 and
   re-sensitise cells to TOP1 inhibitors, hydroxyurea and cisplatin.** PMID 29391350, **cited as Tang SW et
   al., not Murai**. Full text read. Promotable at `Preclinical-Cell` + clinical PD correlate.
5. **C3-transactivation — EWS-FLI1 binds near the SLFN11 TSS and positively regulates SLFN11; higher SLFN11
   correlates with better tumour-free survival in Ewing.** PMID 25779942. Promotable **restricted to the
   TOP1/PARP-temozolomide damage axis**; the extension to alkylators must stay labelled as inference.
6. **C10-FISH — CIC break-apart FISH false-negative rate 14–43%; NGS RNA fusion analysis also carries
   false-negative risk; short-read callers have been documented to miss CIC::DUX4 outright.** PMIDs
   28493604, 39985394, 39921488, 24950227. Promotable **with the range corrected and the repeat-filtering
   mechanism removed**.
7. **C6-KDM5A / C9 — persister chromatin state requires KDM5A (PMID 20371346); NK cells are relatively
   spared by cytotoxic chemotherapy and recover while CD4 T cells stay depleted ≥18 months (PMIDs 7919339,
   35847713).** Promotable **only in the re-worded forms given in §3.4 and §3.6** (KDM5A not KDM5A/B;
   NK/CD8-vs-CD4 not NK-vs-T).

### 4b. REMAINS FORWARD-LANE — fails the gate, must be corrected or retracted in place

1. **"~30% of CIC patients have a good chemo response."** No source. Retract in place; replace with
   "durable responses infrequent, median duration 2.1 months" (PMID 35178869) or with the survival contrast
   (PMID 28346326: 43% vs 77% 5-yr OS). **Also propagates into `CASE-BASELINE.md` §1 and Sim 10's
   `P(response | D1)` prior — flag to the orchestrator.**
2. **"Ewing ~53% good histologic response."** No source; probable transplant of CIC 2-year OS. Retract.
   The CIC-vs-Ewing comparison should be re-based on survival, not on two non-commensurable response
   measures.
3. **"Chemotherapy lymphodepletion … depletes Tregs → homeostatic-proliferation rebound."** The cited paper
   is the wrong paper; the correct paper (PMID 16203864) **explicitly rejects** both the Treg mechanism and
   the homeostatic-proliferation framing. Retract both clauses; keep only the IL-7/IL-15 cytokine-sink
   rationale, cited to Gattinoni, and flag that both source papers used irradiation rather than
   chemotherapy. **FH-10.3's falsifier must be rewritten.**
4. **"5-azacytidine reactivates silenced SLFN11."** Not in the cited paper; the real prior finding concerns
   **decitabine**. Retract or re-cite to the primary sources (Tang 2018's refs 9 and 13, not read in this
   pass).
5. **"KDM5B-associated."** Unsourced. Narrow to KDM5A.
6. **"Short-read callers filter CIC::DUX4 on the DUX4 repeats."** Mechanism unsourced. Retract the
   mechanism; keep the phenomenon.

### 4c. Is the p300/CBP-style promotion gate open for Era B?

**Partly — and that is the honest answer, not a hedge.** The ADR-0020 precedent (protocol-v4, the verified
p300/CBP multi-vector node) required a *claim-by-claim* verified chain. Era B now has one: the **§4
dual-purpose epigenetic node (EZH2/PRC2 → SLFN11 maintenance + MHC-I de-repression)** rests on C4, C5-HDACi
and C3-transactivation, **all three of which now pass**, plus C1 as the CIC-side anchor, which also passes.
That spine is promotable.

What is **not** promotable is the **§5 immunological-window argument**, whose two quantitative supports both
failed (C7 wrong paper and partly refuted; C9 overstated) — and the §2 **comparator table**, both of whose
numbers (C2, C8) are unsourced. So: **the mechanism spine clears the gate; the timing argument and the
comparative-response table do not.**

---

## 5. What I could not establish

1. **The provenance of "~30%" and "~53%".** I established that neither number is in the cited paper and
   offered the most parsimonious explanation for each (an n=3 denominator; a transplanted CIC 2-year OS).
   **I could not prove either provenance** — only that the numbers as cited are unsupported. If the Era-B
   author had a different source in mind, it is not the one recorded.
2. **Whether a genuine CIC chemotherapy response rate exists anywhere in the literature.** I searched
   PubMed (five query formulations) and the web, and read Connolly, Brahmi, Palmerini/GRACefUl,
   Sparber-Sauer, CanSaRCC and Antonescu. **None reports a conventional objective response rate for
   CIC-rearranged sarcoma.** The series report survival, response *duration*, and small-n histologic
   responses. A defensible response rate for this disease may simply not exist — which is itself worth
   recording, and is a stronger statement in the patient's favour than a fabricated 30% (a low published
   response rate would make this patient's response more atypical; *no* published rate means the
   "atypicality" rests on the repair-proficiency biology and the survival contrast alone).
3. **The 46% upper bound.** Searched; not found. 43% (Cloutier 2025, pooled) is the highest figure I could
   source. A 46% figure may exist in a source I did not reach.
4. **Whether short-read caller failure on CIC::DUX4 is in fact repeat-driven.** I verified that callers fail;
   I could not source the stated reason. The FSHD literature on D4Z4 macrosatellite mapping and the 4q35 /
   10q26 DUX4 two-locus structure makes it *plausible*, but plausible is not cited.
5. **Full text for C3, C4, C9, C10 and the Gattinoni correction.** These were verified at
   **abstract/record level**. In each case the abstract carries the specific claim in the authors' own
   words, which is why `[VERIFY]` was stripped per ADR-0020's own proviso — but no figures, methods or
   supplementary data were inspected, and C4 in particular (the load-bearing EZH2–SLFN11 paper) deserves a
   full-text pass before it anchors a protocol version.
6. **Regulatory and trial status.** This pass covered **literature citations only**. Every feasibility band
   in the Era-B layer (tazemetostat F4-US, valemetostat, entinostat F3, N-803 F1-US, nivolumab+relatlimab
   F1-US, NTX1088 phase 1) remains **perishable and unverified as of today**, and must be re-checked against
   `docs/09` before any promotion. Do not read this artifact as having refreshed them.
7. **Whether the two "scope gap" findings change Sim 10's numbers.** C3 and C5 both demonstrate SLFN11-driven
   sensitivity on the **TOP1/replication-stress axis**, not the alkylator axis that actually produced this
   patient's responses. Whether that weakens `P(response | S_hi)` in Sim 10 is a modelling question I did not
   attempt and did not re-run.
8. **Entity grounding.** OpenMed NER **was run** this session (weights cached, Hub reachable, `--team
   v1-lead`): all named genes, drugs and diseases were recognised as biomedical entities. Two low-quality
   type assignments worth recording honestly — **ETV4** was typed `Organism` (0.501) and **WT1** `Cell`
   (0.152) by the oncology model; *ferroptosis* was not surfaced as an entity at all. Grounding confirms
   names, not claims (`docs/09` §1). No `grounding.tsv` was written, because this pass was scoped to a
   single new file.

### Red-team self-challenge (ADR-0017)

- **Load-bearing assumption.** That a claim's *specific* wording is what must be verified, not its
  direction. If one instead verified only direction, C2, C7 and C8 would all read as "broadly right" —
  CIC does respond worse than Ewing, lymphodepletion does open an immunological window, Ewing does respond
  better histologically. The failures are real but they are **precision failures inside a correct
  direction**, and the write-up should not be read as saying the Era-B thesis collapsed. It did not.
- **Disconfirmation.** I searched as hard for sources that *would* support "~30%" and "~53%" as for ones
  that refute them — five PubMed formulations plus two web searches each, including the three large CIC
  series published after the Era-B layer was written. The negative result is a searched negative, not an
  unsearched one. Residual risk: a figure buried in a review's text or a non-indexed source.
- **Alternative.** A reading that sits outside this pass's lane: the recurrence of *Pommier-lab SLFN11
  papers* (C3, C5) and of *SCLC* (C4) across the Era-B spine means the whole SLFN11 argument descends from
  one laboratory's programme and one comparator disease. That is a **source-correlation** weakness that
  per-citation verification cannot detect — every individual citation passes while the set is less
  independent than it looks. Flagged; it belongs to the confidence axis (Reproducibility), not to this gate.
- **Flip test.** If the load-bearing assumption is wrong and direction-level verification suffices, then
  seven of ten items pass and the gate opens broadly. I have reported both readings rather than only the
  strict one, and §4c states which parts clear under the strict reading.
- **Steer audit.** The task framing asserted that "the verification gate can finally be cleared" and that
  clearing it "is your job." I have **not** confirmed that steer: four items failed, and §4b lists what
  stays in the forward lane. A steer frames the search; it does not supply a verdict.

---

## 6. Forward hypotheses arising from the verification itself

Both are `Theoretical` / `Mechanistic`, fusion-agnostic, and belong to the **forward lane** — golden rule
#5: the confirmatory-lane failures above do not prune them.

**[FH-V.1] The damage-class mismatch hypothesis — SLFN11 may not be what made ifosfamide work.**
*Hypothesis.* Verification showed that every cited SLFN11 → chemo-sensitivity result (C3, C5) is on the
**TOP1-inhibitor / replication-stress / platinum axis**, and that SLFN11 transfection explicitly failed to
sensitise to paclitaxel. Ifosfamide is a **nitrogen-mustard crosslinker**. If SLFN11 competence is the
operative mechanism in this patient, then the tumour should be *disproportionately* sensitive to a TOP1
inhibitor relative to its alkylator sensitivity; if instead the alkylator response runs through a
**homologous-recombination or interstrand-crosslink-repair** defect (the §8 ARID1A/SWI-SNF alternative the
Era-B layer already raised), the TOP1 axis need not be favoured at all.
*Mechanistic basis.* C3 (PMID 25779942), C5 (PMID 29391350) — both restricted to TOP1/PARP/platinum; C1
(PMID 40542203) reports **homologous recombination** as the most consistently upregulated repair pathway in
CDS, which makes HR the natural competing axis rather than an afterthought.
*What would test it.* SLFN11 IHC plus an HR-deficiency readout (RAD51 foci or an HRD score) on the same
archived specimen — a **P1 archived-FFPE** request under the ADR-0015 sequence, no fresh biopsy needed.
Discordance (SLFN11-negative but HRD-positive) reassigns the mechanism and, per `CASE-BASELINE.md` §8,
opens the ATR/CHK1i branch.
*Why untested.* No study has examined SLFN11 against alkylator sensitivity in any round-cell sarcoma; the
alkylator axis is simply absent from the SLFN11 literature.
*Driver applicability.* **Fusion-agnostic** — applies whether the driver is D1, D4 or D5.

**[FH-V.2] The persister-chromatin node may be IGF-1R-accessible, not only GPX4-accessible.**
*Hypothesis.* Tracing the KDM5A attribution to its true source (Sharma 2010, PMID 20371346) surfaced a
second, independent persister vulnerability the Era-B layer never carried: persisters were selectively
ablated by **IGF-1R inhibitors** as well as by chromatin-modifying agents. If the relapse-seeding reservoir
in this tumour is a Sharma-type KDM5A-dependent state, then IGF-1R blockade and GPX4/ferroptosis induction
are **two routes to the same compartment**, and the Ewing/round-cell family has an unusually deep — and
unusually disappointing — IGF-1R clinical history to learn from rather than repeat.
*Mechanistic basis.* Sharma 2010: persister viability requires IGF-1R signalling plus a KDM5A-dependent
chromatin state; Hangauer 2017 (PMID 29088702): the same class of state acquires GPX4 dependency. Both are
`Preclinical-Cell`/`Preclinical-Animal`, both class-level, neither in sarcoma.
*What would test it.* In a round-cell sarcoma persister model (which does not yet exist — building one is
the gating step), test whether IGF-1R inhibition and GPX4 inhibition are epistatic or additive against the
drug-tolerant fraction specifically, with the *bulk* population as the discriminating control.
*Why untested.* No CIC-like or round-cell persister model exists; the Ewing IGF-1R programmes were run
against **bulk** disease in unselected patients, never against a post-response residual compartment — which
is an R3 subgroup-dilution pattern (ADR-0013), not demonstrated target invalidation. **Do not read this as
"IGF-1R inhibitors work here"** — it is a reason to re-ask a question, at `Theoretical`.
*Driver applicability.* **Fusion-agnostic.**

---

## 7. Scope notes required by the contract

- **Atypical-case note.** Nothing in this pass is fusion-contingent: it verifies literature citations, and
  the two forward hypotheses are both fusion-agnostic. The one item that *bears on* fusion status is C10,
  and verification **strengthens** the `CASE-BASELINE.md` guardrail — a 14–43% FISH false-negative rate plus
  documented short-read caller failure plus Antonescu's finding that a fusion was demonstrable in only 57%
  of 115 CIC-rearranged sarcomas all support keeping cryptic CIC-DUX4 (D1) live. **Nothing here licenses
  "it is not CIC-DUX4."**
- **Standard-of-care interactions.** No dietary, supplement or pharmacologic candidate is recommended in
  this artifact, so the `sarcoma-chemo-interactions` VDC/IE screen is **not newly triggered**. The standing
  flags in the Era-B layer §9 (ifosfamide as a CYP3A4/CYP2B6-activated prodrug; the piperine/curcumin/
  thymoquinone CYP3A4 convergence) are **unchanged and unverified by this pass**.
- **Doses and concentrations.** No dose appears in this artifact. Where source concentrations matter they
  are reported as the source reported them (e.g. C5's SLFN11 induction is a cell-panel result; no in-vivo
  achievable concentration is claimed).
- **Tier discipline.** No tier was raised on verification. Confirming that a cell-line paper exists leaves
  it `Preclinical-Cell`; confirming Gardner 2017 leaves it `Preclinical-Animal` in SCLC PDX at Directness
  P3.
- **Era discipline.** No Era-A or Era-B artifact was edited. `chemosensitivity-ddr-cellstate-layer.md` and
  `CASE-BASELINE.md` are untouched; the corrections above are recorded here for the orchestrator to apply
  through the normal register-maintenance path (`findings-ranking.md`, ADR-0009 maintenance rule).

---

*Verification pass executed 2026-12-18 against live NCBI E-utilities (PubMed, PMC) and targeted web search,
per `docs/09-verification-sources.md`. Entity grounding: OpenMed NER run, `--team v1-lead`, all named
entities recognised (two low-confidence type assignments noted in §5.8). **Research simulation /
hypothesis generation only — not medical advice, not a diagnosis, not a testing or treatment
recommendation.***
