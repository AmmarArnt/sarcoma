# Salvage 0001 — the V4 HLA-E/NKG2A escape valve, and the mitochondrial / host-metabolic layer

> **What this is.** Two branches in this repository carried research that was never merged and never had a
> pull request opened: `claude/firmware-replacement-vectors-W0sZM` (one commit, 2026-06-06) and
> `claude/sarcoma-mitochondria-theory-liki8d` (two commits, 2026-09-17). This file harvests what survives
> from both **at disease level**, written as current catalog prose rather than as a diff. The branches
> themselves are **not merged, rebased or cherry-picked**, and the original files are not reproduced.
>
> **Research simulation and hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> treatment, testing, dietary or supplement recommendation.** No dosing, no sequencing, no
> start/stop/delay/substitute instruction, and nothing here is timed to anyone's treatment.
>
> **⚠ Scope.** `SCOPE.md` is normative and postdates both branches. The second branch is **person-directed
> on its face** — it was written around a named individual's surveillance state and ends in staged
> recommendations. Under `SCOPE.md` §4 and ADR-0028 that framing never becomes in scope, whatever its
> biology is worth. Where the original text was person-directed, the underlying biology has either been
> **restated at disease level** or **dropped and recorded as dropped** (§6). The original wording is
> reproduced nowhere, including in quotation.
>
> **Tier 2 artifact** (researcher-facing layer; CLAUDE.md §8). **Not a fifth vector** (golden rule #8):
> §2 supplies mechanism to **V4** and a hazard to **V3→V4**; §3–§5 supply mechanism to **V4** and
> **V1**, and extend the persister/reservoir spine of `chemosensitivity-ddr-cellstate-layer.md`
> (ADR-0021).
>
> **Era B** (`CASE-BASELINE.md`, ADR-0022). Both branches predate the Era-B correction record and the
> Sim 13 recalibration; neither may be read as describing the current driver posterior.

---

## 0. How to read this file

Every lead below carries **three** separate statements, and the file is built so a reader cannot collapse
them into one.

**(a) What it rests on.** Both branches were written under a **total literature-egress block**, so every
identifier they carried was snippet-level and many claims carried no identifier at all. **This salvage was
run as a verification pass**: where a branch assertion could be settled against the literature, it was
settled rather than carried across marked unsupported. **Forty PubMed records were opened live** in this
session (§1). Only what genuinely could not be settled is marked **`UNSUPPORTED`**, and such a claim is
**not repeated as fact**.

**(b) Its examination state — `UNEXAMINED` and `UNSUPPORTED` are different things and are kept apart.**

| State | Meaning |
|---|---|
| **`UNEXAMINED`** | Nobody has looked. The claim may be true; no result bears on it. |
| **`UNSUPPORTED`** | No source says it — after looking. A **provenance** verdict, not a disproof. |
| **`EXAMINED — NEGATIVE`** | Somebody looked and it failed. Named with the result that killed it. |
| **`EXAMINED — PARTIAL`** | Looked at, and the answer bears on part of the claim only. |
| **`ALREADY STANDING`** | Reached independently since and already in the catalog. |

**(c) Its effect on the recorded alkylator response — mandatory on every lead.** `CASE-BASELINE.md`
records **>95% necrosis to first-line VDC/IE**, **complete radiographic response of the relapsed lung
nodules to four cycles of ifosfamide**, and a **repair-proficient** comparator phenotype; §4 reads the
state as cycling, mitochondrially primed, sensing-competent and repair-limited, and notes that **the
alkylator complete response requires cells in S-phase**. Against that:

| Call | Meaning |
|---|---|
| **BLUNTS** | Mechanistically predicted to reduce that response. **A hazard however good the lead's own mechanism looks, and reported as one.** |
| **PROTECTS** | Predicted to preserve or deepen it. |
| **UNTOUCHED** | No documented or mechanistically argued interaction with it. |

Where a lead splits — acute killing versus durability — both halves are given, following the convention
already used in `v3-hot-patching/v7/synthetic-lethality.md` §3.5.

**Three leads in this salvage are hazards on this axis: `S-A3`, `S-B9` and `S-C5`.** The first two are
hazards for the *same* structural reason, and neither branch saw it.

---

## 1. Provenance and method

- **Read, not merged.** Both branches were read with `git show` / `git diff origin/main...origin/<branch>`.
  Neither was merged, rebased or cherry-picked.
- **No simulation was run.** The Boolean route counts in §2 are reported **as the first branch reported
  them** and were **not reproduced here**; the second branch ran no simulation at all and said so.
- **Forty PubMed records were opened live** via `scripts/pubmed_fetch.py` (NCBI E-utilities, 2026-12-29),
  across six queries, with title, journal, year, DOI, PMC identifier and publication types read for each and
  full abstracts read for the load-bearing subset: **40450658 · 26895752 · 40909561 · 41963291 · 36658425 ·
  35608580 · 29290465 · 30110365 · 40698729 · 39843734 · 31636463 · 29088702 · 24477002 · 34201079 ·
  42103356 · 21191066 · 18657862 · 32109375 · 41820523 · 42702301 · 41225624 · 38286828 · 34118189 ·
  41090785 · 31413316 · 29789598 · 41819262 · 38182643 · 30051648 · 29414764 · 28261475 · 9486650 ·
  9427624 · 9660937 · 41620417 · 39516648 · 26056363 · 37343530 · 30619086 · 28196596.**
- **That pass changed eight things, and none of them is cosmetic.** It **reversed two corrections this
  salvage had itself made** — a claim provisionally withdrawn as sourceless turned out to be **verbatim in a
  real paper's abstract** (`S-B5`), and a result provisionally downgraded to a preprint turned out to have a
  **peer-reviewed version** whose identifier the branch had half-right (`S-B8`). It **reclassified the
  headline lead of the first branch from `UNEXAMINED` to `EXAMINED — NEGATIVE`** on the arm that matters,
  using a paper **already cited in this repository** for a different purpose (`S-A2`). It **converted two
  sourceless mechanistic assertions into verified ones** (`S-B3`, `S-C5`). It **replaced a review-by-URL
  citation with the three primary 1998 papers** (`S-A1`). It **turned an inferred alkylator hazard into a
  directly sourced one** (`S-A3`). It **recovered an identifier the branch had failed to capture at all**
  (`S-C4`). And it **corrected a model attribution** in the wrong-signed register (`S-C5`).
- **Abstracts are not full text.** Under ADR-0020 a claim sourced only from an abstract stays `[VERIFY]`
  against the live full source. "Verified" below means **the record exists and its abstract states the
  claim**, which is what the branches could not establish for anything.
- **⚠ Amended 2026-12-29, after merge: a correction audit this file should have run the first time.** The
  original pass read 40 records and **checked none of them for correction or retraction notices.** That gap
  has now been closed by querying the `CommentsCorrections` block of **all 40** records (E-utilities, single
  `efetch`, 40/40 parsed). **Five carry a notice.** The audit, and what each does to the claim it supports,
  is §1a below. **One of the five — the paper behind this salvage's `S-A3` hazard — has a correction whose
  content is paywalled and remains unread**, so it is recorded as *unknown*, not as *benign*. *(2026-12-30:
  it was not paywalled — cell.com serves it as Open Archive; only the DOI and ScienceDirect routes return 403.
  It has been read; the closure is in the `✔ CLOSED` block of the `S-A3` box.)* **A correction
  nobody looked at is the defect this project's own checks have caught before** (ADR-0034): a check is not
  passed by an argument that never tested the thing it was written for, and "errata are usually clerical"
  is exactly such an argument.

### 1a. Correction audit of all 40 cited records (added 2026-12-29)

**5 of 40 carry a `CommentsCorrections` notice.** Nothing in the audit retracts anything, nothing changes an
examination state, and **no lead is withdrawn** — but two sourcing qualifications and one disclosure fact
come out of it.

| Cited record | Notice | Content | Effect on the claim here |
|---|---|---|---|
| **32109375** (`S-A3`) | **Erratum** PMID **33049208**, *Cancer Cell* 2020;38(4):584 | ⚠ **NOT RETRIEVED — paywalled.** No abstract, no PMC copy for erratum or original, no OA full text, HTTP 403 from publisher, key-gated text-mining endpoint | **UNKNOWN.** One of four legs downgraded to `[VERIFY — uncorrected-source]`; hazard stands on the other three. See `S-A3` and §7 item 14 *(2026-12-30: not paywalled — cell.com Open Archive; only the DOI and ScienceDirect routes return 403. §7 item 14 is now vacant; the closure is in the `✔ CLOSED` block of the `S-A3` box)* |
| **39843734** (`S-B7`) | **Publisher Correction** PMID **39948434**, *Nature* 2025;639(8053):E5 | **Read in full (PMC11882446).** A figure-panel **label**: the far-left panel of Fig. 1c read "Bulk TIL02" and is amended to "Bulk TIL04" | **None.** Purely clerical; touches no result |
| **39843734** (`S-B7`) | **Author Correction** PMID **40715527**, *Nature* 2025;644(8076):E33 | **Read in full (PMC12350160).** ⚠ **A DATA correction, not clerical:** "calculation and transcription errors in the data for **Fig. 5g, Extended Data Fig. 7c,g and Extended Data Fig. 8e**"; corrected data "has led to **minor changes in the graphs**"; figures and Source data updated, originals supplied for comparison | **Partial — see `S-B7`.** The corrected panels are the *functional* readouts, not the mechanism ones. **The notice makes no statement that the conclusions are unaffected** |
| **41225624** (`S-B8`) | **Correction** PMID **42576238**, *J Hematol Oncol* 2026;19(1):54 | **Read in full (PMC13459379).** An **omitted Competing Interests statement**: inventors on patent applications covering BCL-xL PROTACs **including DT2216**; co-founders, equity holders, employees and consultants of **Dialectic Therapeutics**, which is developing DT2216 | **No data changed** — but a disclosure fact that belongs beside a feasibility claim. See `S-B8` |
| **29414764** (`S-C5`) | **Erratum** PMID **29961712**, *J Lipid Res* 2018;59(7):1311 | ⚠ **NOT RETRIEVED.** PMC6027912 exists but holds metadata only, with no body text in the OA XML | **UNKNOWN**, on a minor supporting row of the wrong-signed register's ketogenic entry. Recorded, unread |

**Update 2026-12-30 — the `32109375` row above is closed.** Erratum PMID 33049208 was read by the owner on
2026-12-29 and is Open Archive at cell.com, not paywalled; it corrects Figure 4B of the PDAC mouse model
(duplicated Vehicle images in the T-to-P panels, revised online), states that the error does not affect any of
the data or conclusions, and is an in-vivo imaging panel rather than an HR panel. The row is left as the
2026-12-29 audit recorded it; `S-A3` carries the dated closure, and its "§7 item 14" pointer is now vacant.

**40909561** also returns an `UpdateIn` pointing at **41090785** — that is the preprint-to-published link
already handled in `S-B8`, not a correction. **The remaining 35 records carry no notice of any kind.**
- **Perishable facts** (regulatory and trial status) were **not** re-verified except where noted. Under
  golden rule 1 and `docs/09` they do not carry across sessions. Treat every F-band here as inherited.
- **Grounding** (`scripts/openmed_ner.py --team v4-lead`, 70 entities): **RAN, exit 0.** As on previous
  nights, newline-joined input merges spans, so clean four-field rows were recovered for only 29 of 90 rows.
  Cleanly recognised: *Ewing sarcoma* (DISEASE 0.963 / Cancer), *mtDNA* (Cellular_component), *metformin*
  and *monalizumab* (Simple_chemical). Observed mis-labels: *CIC-DUX4* as Cell, *SLC16A1* as Anatomy,
  *MT-ND5* as Organism, *urolithin A* as Gene_or_gene_product. The remainder sit inside merged spans and are
  **not individually confirmed**. A parse and model-coverage limitation, **not** evidence the terms are not
  biomedical — and **grounding is not fact-checking and not tiering** (CLAUDE.md §5).

---

## 2. From branch one — the V4 HLA-E / NKG2A escape valve

The branch extended the Boolean immune-state model to make HLA-E a **dynamic node coupled to classical
class-I restoration**, rather than the static favourable parameter the earlier model had used, and added an
anti-NKG2A lever and an interferon-free regulatory-T-cell-depletion lever. The logic ran against a
CIC-DUX4-on/off baseline inherited transitively from GEO **GSE60740**; **no dataset, accession or value was
invented**, and the branch said so.

This sits in **V4**, which is live and under active examination. The branch's own output files are not
carried across; the six leads below are — and the headline one does not survive in the form the branch gave
it.

### S-A1 · HLA-E surface display is downstream of classical class-I peptide supply
**Mechanism.** HLA-E reaches the surface only as an MHC-I molecule — it needs β2-microglobulin — and it
needs a **VL9 leader nonamer derived from the signal sequences of classical HLA-A/-B/-C**. Restoring
classical class I therefore *supplies HLA-E with its own stabilising ligand*. Interferon-γ independently
raises HLA-E.
**Rests on — now primary literature rather than reviews cited by URL.** The branch pointed at a Nature
paper by web address and two review PMC identifiers. The three primary 1998 papers were opened live this
session: **PMID 9486650** (*Nature* 1998) — HLA-E binds the natural-killer-cell receptors CD94/NKG2A, B and
C; **PMID 9427624** (*Current Biology* 1998) — **TAP- and tapasin-dependent HLA-E surface expression
correlates with the binding of an MHC class I leader peptide**, which is the leader-peptide dependence
itself; and **PMID 9660937** (*Molecular Cell* 1998) — structural features impose tight peptide-binding
specificity in HLA-E. `Established`.
**State.** **`ALREADY STANDING`.** `protocol-v5.md` carries this as a 2026-12-27 V4 re-reading, in the
sharper operational form the branch did not reach: because surface HLA-E tracks classical class-I peptide
supply, **HLA-E transcript is the wrong readout for the NKG2A brake**. The branch is the earlier statement
of the same mechanism and adds nothing to it except, now, better citations.
**Alkylator call: UNTOUCHED** — a mechanism and readout claim, not an intervention.

### S-A2 · ⚠ "Anti-NKG2A is load-bearing on the restoration arm" — the premise holds, the payoff failed where it has been tested
**What the branch claimed.** That the NKG2A/CD94 brake applies to **both** effector arms — NK, and
NKG2A-positive CD8 — so restoring visibility to enable CD8 killing simultaneously raises a brake on the arm
being enabled and on the arm previously relied upon; and therefore that anti-NKG2A is **load-bearing rather
than optional** on any class-I-restoration arm.
**What the branch rested it on.** A qualitative Boolean scan: making the coupling live collapsed the
clearance space from **176 to 100** of 512 combinations, **88 of the 100 survivors** contained anti-NKG2A,
and the 12 that did not were precisely the routes which never restore class I and never induce interferon. A
parity gate reproduced the uncoupled model identically across all 128 combinations. **These counts were not
reproduced here, and they are combinatorial bookkeeping — not probabilities and not effect sizes.** The
branch's decisive edge — that an EZH2 inhibitor *specifically* co-induces HLA-E — was tagged
`INFERRED` with "none found" in the branch's own source table.
**What verification found, and it is decisive.** **PMID 34201079** (*Cancers* 2021, DOI
10.3390/cancers13122857) is a **direct functional test of this premise in the Ewing branch**, and this
repository already cites it — in `v4-immune-watchdog/v6/nk-cell-activation.md`, for the narrower point that
HLA-E is common in Ewing biopsies. Its abstract, read in full this session, settles three things at once:
- **The co-induction half is supported in Ewing.** HLA-E **was induced in Ewing sarcoma cells by
  interferon-γ in vitro and by GD2-specific CAR-T treatment in vivo**, and was detected on tumour cells or
  infiltrating myeloid cells in **a majority of human Ewing biopsies**.
- **The brake arm does engage.** Interaction of HLA-E-positive Ewing cells with GD2-specific CAR-T
  **induced upregulation of the HLA-E receptor NKG2A**.
- **The functional payoff failed.** HLA-E expressed by Ewing tumour cells **or** by myeloid bystander cells
  **both failed to reduce the antitumour effector functions of the CAR-T cells.** The authors' own
  conclusion is that non-classical HLA molecules are expressed under inflammatory conditions but have
  **limited functional impact on antigen-specific T cells, arguing against a relevant therapeutic benefit
  from combining CAR-T therapy with HLA-G or HLA-E checkpoint blockade in this cancer.**
**State. `EXAMINED — NEGATIVE` on the antigen-specific T-cell arm, in the Ewing branch.** The branch's
mechanism is right and its *consequence* is the thing that did not materialise in the one place it has been
measured in this tumour family. Three caveats bound how far the negative reaches, and they are the reason
this is not recorded as a kill:
1. It tests **GD2-redirected CAR-T**, not endogenous CD8 T cells arriving after epigenetic priming — a
   CAR-T cell is already antigen-engaged at high avidity and is the least likely effector to be tipped by a
   marginal inhibitory signal.
2. **It does not test the NK arm at all.** `v6/nk-cell-activation.md` records exactly this gap: the NK
   functional consequence of HLA-E in Ewing is untested. The escape valve survives there, if anywhere.
3. Under **ADR-0029** this is an **Ewing/P1 claim, not a CIC-branch claim.**
**And the agent class now has clinical numbers, which the repository did not extract.** **PMID 42103356**
(*J Immunother Cancer* 2026, DOI 10.1136/jitc-2025-014325, NCT05162755) reports the first-in-human study of
the anti-NKG2A antibody S095029, alone and with an anti-PD-1: well tolerated, **no dose-limiting toxicities
in either arm, maximum tolerated dose not reached**, and the trial reports full receptor occupancy from the
30 mg every-two-weeks level upward — cited here as what that trial administered and observed, not as a
number for anyone to act on. Across 21 monotherapy and 20 combination patients there were **four confirmed
partial responses** — 2 of 21 (9.5%) and 2 of 20 (10%) — with a clinical benefit rate of **19.5%**, and
**none of the responders had received prior anti-PD-1**. Notably, **three of the four responding histologies
were sarcomas** (uterine sarcoma, leiomyosarcoma, plus a porocarcinoma and a squamous carcinoma of unknown
primary). That is a **tiny, unselected, heavily pretreated series in soft-tissue rather than round-cell
sarcoma**, and it is an observation, not a signal to build on. `v4-summary-v6.md` CLIN-8 (2026-12-27) read
this record as "abstract only read; efficacy not extracted" and stated monalizumab's own status as not
verified and not asserted — the efficacy is now extracted, and monalizumab specifically remains unverified.
**Alkylator call: UNTOUCHED.** Anti-NKG2A is immune-directed; no DNA-damage-response or S-phase mechanism is
documented or arguable for it, and the phase-1 record above reports no toxicity that would bear on an
alkylator backbone.

### S-A3 · ⚠ HAZARD — the branch's headline package reaches its target state only with CDK4/6 inhibition
**What the branch actually showed.** The only combinations that both arrest the cells and clear them
immunologically carry **CDK4/6 inhibition** alongside anti-NKG2A; without it the restoration routes are
killed but still cycling. CDK4/6i is load-bearing for the "arrested" half of the branch's own target state.
The branch noted a second-order problem of its own — that adding CDK4/6i to a pure NK route is
self-defeating under the coupling, because its interferon induction raises HLA-E and trips the brake.
**Why this is a hazard, now directly sourced rather than inferred.** `v3-hot-patching/v7/clinical-
experimental.md` §4 predicts CDK4/6i **antagonistic when concurrent** with an S-phase-dependent alkylator and
records the prediction as inferred from other tumours. The primary source behind it was opened live this
session and **states the point in its own abstract**: **PMID 32109375** (*Cancer Cell* 2020) — CDK4/6
inhibitors "are **not expected to cooperate with DNA-damaging or antimitotic chemotherapies** as the former
prevent cell-cycle entry, thus **interfering with S-phase- or mitosis-targeting agents**," and they
additionally "**prevent recovery from multiple DNA-damaging agents**," which the paper attributes to
repression of **homologous-recombination proteins required for recovery from chromosomal damage**. One
nuance the abstract also carries and which must travel with the citation: *sequential* administration
**after** a taxane **did** cooperate in pancreatic models. The antagonism claim is about **concurrency**.

> **⚠ FLAGGED 2026-12-30 (night 20) — NOT a retraction; the DIRECTION of one leg is in question and the row's
> owner should check it.** Raised by the V3 lane's Synthetic-Lethality specialist and then checked by the
> night-20 orchestrator against the abstract of PMID 32109375 as served by NCBI on 2026-12-30. Two things
> in the paragraph above read more strongly than the abstract does: **(i)** the sentence *"not expected to
> cooperate with DNA-damaging or antimitotic chemotherapies … interfering with S-phase- or mitosis-targeting
> agents"* is the abstract's statement of the **prior expectation**, which the paper then qualifies — it is
> not the paper's finding; **(ii)** *"prevent recovery from multiple DNA-damaging agents"* describes the
> **tumour cells'** recovery, via repression of homologous-recombination proteins, when the inhibitor is
> given **after** the cytotoxic — i.e. in that paper the HR leg is the mechanism of **cooperation**, not of
> blunting. **What survives unchanged:** the concurrency concern (G1 arrest during an S-phase-dependent
> agent), which rests on mechanism and on other sources — the V3 specialist names PMIDs 22751436 and
> 22733811 as the concurrent-arrest precedents, **both unread by the orchestrator, `[VERIFY]`**. **So `S-A3`
> should be read as a CONCURRENCY- and SEQUENCE-dependent hazard, and the "`BLUNTS` on all four legs"
> wording in `handoff/HANDOFF.md` night 19 §4 over-counts: the HR leg does not point toward blunting.**
> Nothing here is a statement about sequencing anyone's therapy (`SCOPE.md` §3–4); it is a statement about
> what one abstract says. V4 owns this row and is mandatory on night 21.
>
> **✔ CLOSED 2026-12-30 — `[VERIFY — uncorrected-source]` LIFTED from the homologous-recombination leg; the
> erratum below was READ.** The repository owner personally read erratum **PMID 33049208**, *Cancer Cell*
> 2020;**38(4):584**, DOI **10.1016/j.ccell.2020.09.012**, on **2026-12-29**, via the publisher's own journal
> front-end at **cell.com**. The paragraphs below this block are the **2026-12-29 state, kept as recorded**
> (ADR-0025 §1) — they describe the item as it stood while it was open, and are superseded by this block.
> 1. **It was not paywalled.** cell.com serves the erratum as **Open Archive**. Only the **DOI** route and the
>    **ScienceDirect** route return HTTP 403; that was a statement about those routes, not about the article.
>    The "paywalled" wording below is therefore wrong on its own terms and is preserved only as the record.
> 2. **What it corrects is one in-vivo panel: Figure 4B of the pancreatic-ductal-adenocarcinoma (PDAC) mouse
>    model.** The **Vehicle Day 1 and Day 7 images were duplicated into the T-to-P (paclitaxel then
>    palbociclib) Day 1 and Day 7 panels.** The figure was **revised in the online version**.
> 3. **The notice states in writing that the error does not affect any of the data or conclusions.** That is
>    the notice's own statement, reported as such and not as this file's inference.
> 4. **⚠ The narrowing — read this before reading the lift as support for the HR leg.** The corrected panel
>    is **in-vivo imaging inside the *sequencing* arm. It is not a molecular homologous-recombination panel.**
>    The erratum **never bore on the homologous-recombination mechanism itself.** The marker is lifted
>    **because the source is now read, not because the HR leg was ever what the erratum was about.** Nothing
>    in this closure is evidence for, or a vindication of, the HR leg; leg 4 stays cited as what that paper's
>    abstract states, with the abstract-level caveat of ADR-0020 unchanged.
> 5. **Net: the BLUNTS call now stands on all four legs.** §7 item 14, which carried the open question, is
>    dropped (its number is left vacant rather than renumbering the entries after it).
>
> **⚠ CORRECTION NOTICE ON THE SOURCE, CONFIRMED TO EXIST AND NOT READ — amended 2026-12-29 (superseded by
> the closure above).**
> **PMID 32109375 carries a published erratum: PMID 33049208, *Cancer Cell* 2020 Oct 12;38(4):584, DOI
> 10.1016/j.ccell.2020.09.012.** Confirmed from three independent records this session: NCBI E-utilities
> returns `CommentsCorrections RefType="ErratumFor"` pointing at 32109375 (and the reciprocal `ErratumIn`
> on the original), Europe PMC returns `type: "Erratum for"`, and Crossref returns `type: erratum` with
> `update-to` the original DOI, dated 2020-10-12.
>
> **Its content could not be retrieved, so what it corrects is UNKNOWN.** PubMed carries no abstract for
> it; neither the erratum nor the original has a PMC copy; Europe PMC and Semantic Scholar both resolve to
> the publisher landing page with no free full text; and cell.com and ScienceDirect both return HTTP 403 to
> automated requests while the DOI resolves to a redirect stub. The Elsevier text-mining endpoint requires
> a key this project does not hold.
>
> **This is deliberately NOT recorded as "the correction does not affect the claim."** Nothing read this
> session supports that, and an erratum assumed clerical because errata are usually clerical is exactly the
> defect class ADR-0034 exists to catch — a criterion satisfied by an argument that never tested the thing
> it was written for. **Whether the erratum touches the homologous-recombination or
> chemotherapy-recovery result is an open question, recorded as open** (§7 item 14).
>
> **What the amendment costs this hazard, stated precisely.** The hazard has **four legs and only one of
> them is exposed**:
> - **Leg 1 — the general mechanism — unaffected.** That cell-cycle-entry blockade interferes with an
>   S-phase-targeting agent is stated in that abstract as **a prior expectation of the field, not as the
>   paper's novel result**, and it is independently entailed by `CASE-BASELINE.md` §4's own reading that the
>   alkylator complete response requires cells in S-phase. An erratum to this paper cannot reach it.
> - **Leg 2 — this repository's own prediction — unaffected.** `v7/clinical-experimental.md` §4 predicts
>   the antagonism independently, across a set of four sources.
> - **Leg 3 — CDK4 not driver-robust, unmeasured on the CIC branch — unaffected.** No dependence on this
>   paper at all.
> - **Leg 4 — the specific result: repression of homologous-recombination proteins, and prevention of
>   recovery from multiple DNA-damaging agents — EXPOSED.** This *is* that paper's own finding and it *is*
>   the kind of result an erratum could touch. **It is accordingly downgraded to
>   `[VERIFY — uncorrected-source]`: cited as what the abstract of the uncorrected record states, pending a
>   reading of the erratum, and not relied on alone.** *(2026-12-30: marker lifted — the erratum has been read
>   and corrects a Figure 4B in-vivo imaging panel, not a molecular HR panel; see the closure block above.)*
>
> **Net: the hazard stands, on legs 1–3, and its strongest single citation is now qualified.** Nothing
> about the BLUNTS call changes, because the call never rested on leg 4 by itself. **What would close
> this:** one reading of a single printed page — Cancer Cell 38(4):584 — by anyone with institutional
> access or an ordinary browser. *(2026-12-30: done — read 2026-12-29; the hazard now stands on all four
> legs. See the closure block above.)*
>
> Separately and not a correction: the original also carries a `CommentIn`, PMID 32183946 (*Cancer Cell*
> 2020;37(3):265–267), which is editorial commentary, not an erratum, and was not read either.

Two further positions converge against the branch's package, and it predates both:
1. **CDK4 is not driver-robust** and is **unmeasured on the CIC branch** (CLAUDE.md §1; ADR-0029 — a
   round-cell claim must be split by driver branch, and this one is not).
2. **It is aimed at the compartment already being handled.** The cycling bulk has been cleared twice;
   ADR-0021 and `CASE-BASELINE.md` §4 name the **reservoir** as the unsolved problem, and
   `findings-ranking.md` already warns that CDK4/6i targets the cycling bulk, not the reservoir.
**State.** **`EXAMINED — NEGATIVE` on the CDK4/6i dependency**, as a superseded reading. The escape-valve
logic in `S-A2` does not depend on it; the branch's *headline package* does.
**Alkylator call: BLUNTS when concurrent.** An agent that prevents cell-cycle entry works against a
response whose own mechanism requires cells in S-phase, and the same agent class is reported to impair
recovery from DNA damage — the second clause carried `[VERIFY — uncorrected-source]` per the box above
until **2026-12-30, when the marker was lifted** on the owner's reading of the erratum (the BLUNTS call now
stands on all four legs; the erratum corrected an in-vivo imaging panel, not the HR mechanism). **Reported as a hazard.** It is the structural objection, and the same one falls on `S-B9`.

### S-A4 · The β2-microglobulin-loss null control — the brake is specific to the restoration path
**Mechanism.** Under antigen-presentation loss there is no surface classical class I, therefore no VL9
leader peptide, therefore no stabilised surface HLA-E, therefore no NKG2A brake — and anti-NKG2A is
irrelevant on that path. Clearance, if it happens, proceeds by the NK missing-self route.
**Rests on.** The same Boolean model, as an internal consistency check (the branch reported zero active
brakes in that condition), plus the now primary-sourced leader-peptide dependence of `S-A1` (PMID 9427624),
which makes the prediction a direct corollary of verified biology rather than a model artifact.
**State.** **`UNEXAMINED`** experimentally. Its value is as a **branch-conditional**: the escape valve is a
liability of the *restoration* path specifically and not of the antigen-loss path, which makes it a
discriminating test rather than a general caution. That framing is not in the catalog, and it survives
`S-A2`'s negative intact — indeed `S-A2` strengthens it, since PMID 34201079 found HLA-E induced only under
inflammatory conditions, i.e. where classical presentation is active.
**Alkylator call: UNTOUCHED.**

### S-A5 · "Stay interferon-cold" — kept as a sign, dropped as a sequencing claim
**What the branch claimed.** That the NK route holds only while interferon-cold, so any
interferon-inducing or class-I-restoring step forfeits the missing-self advantage — restated by the branch
as a **sequencing** rule.
**What has happened since, with both sources verified live this session.** `protocol-v5.md` records a
2026-12-27 re-reading on **PMID 21191066** (*J Immunol* 2011 — a human NK activation/inhibition threshold
lets small changes in target-cell surface phenotype dramatically alter susceptibility to NK killing) and
**PMID 18657862** (*Mol Immunol* 2008 — NK cells recognise and lyse Ewing sarcoma cells through
NKG2D- and DNAM-1-dependent pathways). On that reading there is **an optimum class-I density, not a
maximum**, and the catalog explicitly states that the **"NK-first versus priming-first sequencing" question
is mis-framed**.
**State.** **`EXAMINED — PARTIAL`, and split.** The **sign** survives and is reached twice by independent
routes — the branch via an HLA-E brake, the current catalog via threshold gating — which is worth recording
as convergence. The **sequencing framing** does not survive and is not carried.
**Alkylator call: UNTOUCHED.**

### S-A6 · The pre-registered falsifier — partly executed already, and blocked where it is not
The branch pre-registered: assay **surface** HLA-A/B/C **and** HLA-E in CIC-DUX4 lines ± EZH2 or HDAC
inhibition; the premise survives if classical class I rises **with** HLA-E and adding anti-NKG2A increases
killing of the restored cells, and fails if class I rises **without** HLA-E co-induction or anti-NKG2A adds
no killing.
**Half of it has in effect been run, and returned the falsifying answer — on a different inducer and a
different effector.** PMID 34201079 (`S-A2`) induced HLA-E in Ewing cells with interferon-γ and with
CAR-T exposure, confirmed NKG2A upregulation, and found **no reduction in effector function** — the
branch's own stated falsification condition for the T-cell arm. What remains genuinely unexecuted is
narrower and should be stated that way: **(i)** whether an EZH2 inhibitor specifically co-induces *surface*
HLA-E, and **(ii)** whether the brake bites on the **NK** arm, which no study in this family has tested.
**And the design as written is blocked on the branch it names.** `protocol-v5.md` records that the named
unblocking move — a CIC-DUX4 EZH2-inhibitor series — is **a verified dead end**, so the surface arm runs on
**Ewing/round-cell lines (P1)** and the result is then an **Ewing-branch claim** (ADR-0029); the CIC branch
has **n = 0** relevant perturbation data of this kind. Separately, **tazemetostat's FDA approval (NDA
211723, all three indications) was withdrawn effective 2026-06-22** — that does not invalidate tool-compound
use in an assay, but it changes the feasibility framing of the whole EZH2-inhibitor arm, and the branch
predates it.

---

## 3. From branch two — the mitochondrial / endosymbiotic surfaces

The branch's central correction survives and is worth keeping: **the mitochondrion is not the rogue agent.**
The tumour's genome is nuclear; its mitochondria are largely conscripted infrastructure. The defection is at
the multicellular level, and what the framing earns is the observation that a defecting cell must **silence
an ancient alarm it cannot delete**. `Established` as endosymbiotic theory; the cheating-in-multicellularity
research programme is **PMID 26056363** (*Phil Trans R Soc B* 2015, DOI 10.1098/rstb.2014.0219, PMC4581024),
**verified live this session** — the branch gave the DOI without an identifier and without a full author list.

The branch's own red-team section conceded that much of the layer is "metabolism wearing an evolutionary
costume" and that the framing earns its place in exactly two places — the alarm (`S-B5`) and the trafficking
channel (`S-B7`). That concession is accurate and is carried forward rather than quietly dropped.

### S-B2 · ⚠ The commons constraint, and the clinical failure that proves it
**Mechanism.** If mitochondria are shared cooperative infrastructure, attacking them *as a class* hits the
most oxidative-phosphorylation-dependent cooperators — neurons, cardiomyocytes, skeletal muscle — before it
hits most tumour cells. The framing predicts its own principal failure mode.
**Rests on — the strongest-tier evidence in the entire salvage.** **PMID 36658425** (*Nature Medicine*;
**opened live**): IACS-010759, a potent selective complex-I inhibitor, in two phase-1 dose-escalations —
relapsed/refractory AML (**NCT02882321**, n = 17) and advanced solid tumours (**NCT03291938**, n = 23).
Narrow therapeutic index; **dose-limiting elevated blood lactate and neurotoxicity**; **no recommended
phase-2 dose established**; only modest target inhibition and limited antitumour activity at tolerated
doses; **both trials discontinued**. Reverse translation in mice showed changes indicative of **peripheral
neuropathy**, minimised by co-administering an HDAC6 inhibitor. The authors urge **caution in the continued
development of complex-I inhibitors as antitumour agents**. `Clinical-Trial`.
**State.** **`EXAMINED — NEGATIVE`.** Under ADR-0013 this is **R2 on toxicity and therapeutic index, and
explicitly not R1 target invalidation** — the distinction cuts both ways. It does **not** refute
oxidative-phosphorylation dependence as tumour biology. It **does** refute *systemic catalytic complex-I
blockade* as the delivery strategy, on a mechanism-based and therefore not formulation-fixable basis.
**F4** for the agent; **F3/F5** for the class in this disease, inherited and `[re-verify]`.
**Alkylator call: UNTOUCHED** — no DNA-damage-response mechanism, and nothing here bears on alkylator
killing. **Separate class-level note, not applied to anyone:** this class's dose-limiting toxicity is
peripheral neurotoxicity, the same organ system as the dose-limiting toxicity of a VDC/IE component
(vincristine). Recorded under golden rule 7 as a class-level overlap; it is **not** an interaction check
against any person's medication list and nothing here may be read as one.

### S-B3 · Adjuvant metformin is negative in the recurrence-prevention setting — and the reason is now sourced
**Rests on.** **PMID 35608580** (*JAMA* 2022; **opened live**): MA.32, phase 3, randomised,
placebo-controlled, double-blind, **n = 3,649** high-risk non-metastatic breast cancer on standard therapy,
enrolled 2010–2013 with follow-up to October 2020. In the hormone-receptor-positive primary population
(n = 2,533, median follow-up 96.2 months) invasive disease-free survival events were 2.78 vs 2.74 per 100
patient-years, **HR 1.01 (95% CI 0.84–1.21), P = .93**; death 1.46 vs 1.32 per 100 patient-years, HR 1.10
(0.86–1.41), P = .47; the receptor-negative stratum was declared futile at interim; **none of the three
analysed secondary outcomes differed**. One datum the branch did not carry: **grade-3 non-haematological
toxic events were more frequent on metformin, 21.5% vs 17.5%, P = .003**. `Clinical-Trial` (phase 3).
Transfer: breast → round-cell sarcoma, **P3**.
**Why it failed — the branch asserted this with no source; it is now verified.** **PMID 37343530**
(*Chemotherapy* 2023, DOI 10.1159/000531606), titled *Why Metformin Should Not Be Used as an Oxidative
Phosphorylation Inhibitor in Cancer Patients*, states that **plasma metformin remains in the micromolar
range at therapeutic doses, while millimolar concentrations are required to inhibit complex-I activity in
isolated mitochondria, and that there is no evidence metformin accumulates within mitochondria** — so the
"mitochondrial" mechanism is largely not operating at achievable human exposure. See also **PMID 30619086**
(*Front Endocrinol* 2018, *Metformin-Induced Mitochondrial Complex I Inhibition: Facts, Uncertainties, and
Consequences*). This is the canonical golden-rule-6 concentration-mismatch failure, and it is no longer an
assertion. Secondary reasons — unselected population, no oxidative-phosphorylation biomarker enrichment —
are design facts visible in the trial record.
**State.** **`EXAMINED — NEGATIVE`.** ADR-0013 class **R2, biomarker-unenriched**. **F1** access but
**carrying negative phase-3 adjuvant evidence**, a worse position than merely unproven. It removes the
most-reached-for "mitochondrial" adjuvant from the evidence-backed column.
**Alkylator call: UNTOUCHED.**

### S-B5 · Make the endosymbiont report, don't starve it — and a withdrawal that verification reversed
**Mechanism.** Because of bacterial ancestry, mitochondria carry molecules innate immunity evolved to read
as infection: **mitochondrial DNA** (circular, CpG-rich, hypomethylated), **N-formyl peptides**,
**cardiolipin**, **mitochondrial double-stranded RNA**. When mitochondrial DNA escapes into the cytosol —
under genomic instability, metabolic stress, or **therapy-induced damage** — it is sensed by **cGAS–STING**,
and also TLR9 and NLRP3, driving type-I interferon, dendritic-cell maturation and T-cell infiltration.
`Established` for the sensing; `Mechanistic` for the tumour application. Branch sources for the sensing
chain (Exp Mol Med 2023 DOI 10.1038/s12276-023-00965-7, PMC10687031, PMC8873532) were **not opened** →
`[VERIFY]`; the specific immunological result below was, and it carries the section.
**The result, verified, and it contains both halves the branch split apart.** **PMID 38286828**
(*Nature Cancer* **2024** — the branch dated it 2023 — DOI 10.1038/s43018-023-00721-w, PMC11056318;
**opened live**), *Mitochondrial DNA mutations drive aerobic glycolysis to enhance checkpoint blockade
response in melanoma*: truncating mutations of the mitochondrial-DNA-encoded complex-I gene *Mt-Nd5*
engineered into murine melanoma models **promoted a Warburg-like metabolic shift that reshaped tumour
microenvironments in both mice and humans**, consistently eliciting an antitumour immune response
characterised by **loss of resident neutrophils**; the tumours were **sensitised to checkpoint blockade in a
neutrophil-dependent manner**, and **induction of redox imbalance was sufficient to induce the effect in
mitochondrial-DNA-wild-type tumours**.
**⚠ A correction this salvage made and verification reversed.** The branch separately asserted that lesions
with greater than 50% heteroplasmy showed a checkpoint-blockade response rate about 2.5× higher, with **no
identifier attached anywhere**, and an earlier draft of this file withdrew it as unsupported. It is not
unsupported: the same abstract states that **patient lesions bearing >50% mitochondrial-DNA mutation
heteroplasmy demonstrated a response rate to checkpoint blockade improved by ~2.5-fold over
mitochondrial-DNA-wild-type cancer.** The branch's failure was **bibliographic, not evidential** — it had
the right finding, split across two bullets as though from two sources, with the identifier omitted and the
year wrong. **The claim is verified and reinstated.** `Clinical-correlative` for the patient-lesion half,
`Preclinical-Animal` for the engineered half.
**⚠ And it stands in genuine, published conflict with `S-B7`.** PMID 38286828 reports high-heteroplasmy
mitochondrial-DNA mutation as **improving** checkpoint-blockade response; **PMID 39843734** (*Nature* 2025,
also verified, `S-B7`) reports **the presence of a mitochondrial-DNA mutation in tumour tissue as a poor
prognostic factor** for checkpoint inhibitors in melanoma and non-small-cell lung cancer. **Both are
verified, both touch melanoma, and they point opposite ways.** A candidate reconciliation — that the two
differ in *threshold* (>50% heteroplasmy versus mere presence) and in *locus of action* (a tumour-intrinsic
glycolytic/redox shift versus transfer of defective organelles into lymphocytes), so that high-heteroplasmy
tumour-intrinsic mutation could sensitise while transfer-mediated replacement is what carries the poor
prognosis — is **my own and is sourced by nobody**: `UNSUPPORTED` as a reconciliation, and recorded only so
the conflict is not quietly resolved in either direction. **The honest position is that the sign of
mitochondrial-DNA mutational burden on checkpoint response is contested in the primary literature.**
**State.** **`UNEXAMINED`** in this tumour class. Directness **P3** — melanoma and mouse models; **no
sarcoma and no round-cell data**. `Preclinical-Animal` for the biology, `Theoretical` here. **Feasibility
F5/F3, inherited:** there is **no clinical-stage agent** whose mechanism is selective mitochondrial redox
perturbation to trip cGAS–STING. STING agonists are a **different** and largely disappointing intervention
and are **not** claimed here as a path.
**Why it is worth keeping anyway.** It is a **second, endogenous danger-signal generator** beside the
oncolytic-virus route of ADR-0019, and unlike that route it is **fusion-agnostic** — applying to the ~5%
fusion-unconfirmed phenotype (golden rule 9) — and **not anatomy-limited**: it needs no injectable lesion,
which was the access objection that bounded the virotherapy layer. The verified detail that makes it
non-trivial is that **partial complex-I perturbation acted through redox imbalance, with redox imbalance
alone sufficient** — so **catalytic blockade and redox perturbation are not the same intervention**, and the
immune payoff tracks the one `S-B2` does *not* condemn.
**Alkylator call: UNTOUCHED, and plausibly concordant.** DNA-damaging chemotherapy and prior whole-lung
irradiation are themselves documented mitochondrial-DNA-release and STING-priming stimuli, so this route
sits **downstream of** alkylator damage rather than competing with it. No mechanism for blunting alkylator
killing was found. "Concordant" is an inference, not a result.

### S-B6 · Tumour-infiltrating NK cells fail for a mitochondrial reason — a measurable failure mode
**Mechanism.** **PMID 31636463** (*Nature Immunology* 2019; **opened live**): tumour-infiltrating NK cells
in human liver cancers had **small, fragmented mitochondria**, whereas liver NK cells outside the tumour and
peripheral NK cells had normal large tubular mitochondria. Fragmentation **correlated with reduced
cytotoxicity and NK cell loss**, and **predicted poor survival**. The hypoxic microenvironment drove
sustained **mTOR–Drp1** activation and excessive fission; **inhibiting fragmentation improved mitochondrial
metabolism, survival and antitumour capacity**. `Preclinical-Animal` with human correlative data.
**The lactate/acidosis arm, with the branch's unnamed sources now identified.** The branch cited the
monocarboxylate-transporter work by PMC identifier only; **PMC6143925 = PMID 30051648** (*Cancer Medicine*
2018), *Downregulation of MCT4 for lactate exchange promotes the cytotoxicity of NK cells in* **breast
carcinoma** — the branch did not state the lineage. The exhausted-T-cell arm is **PMID 39516648** (*Nature
Immunology* 2024, DOI 10.1038/s41590-024-01999-3), *Dysfunction of exhausted T cells is enforced by
MCT11-mediated lactate metabolism*. Both **verified to exist with these titles**; neither abstract was read
in full, so the detailed mechanistic sub-claims stay `[VERIFY]`. The surrounding commons mechanism —
glucose and glutamine competition, mTOR–HIF-1α suppression in T cells, low extracellular pH impairing
cytotoxic-lymphocyte and NK killing — was snippet-level on the branch and is not separately verified here.
**State.** **`UNEXAMINED`** in sarcoma — **P3**, liver and breast, mechanism named, **no sarcoma data**. It
does **not** conflict with this repository's 2026-12-27 bridge downgrade: that re-reading concerns **ligand
density and class-I threshold gating** on the tumour side, while this concerns **effector fitness** on the
host side. Different claims about different cells, and the catalog currently carries only the first.
**Why it is worth keeping.** It converts the standing NK argument from a preference into a claim with a
**measurable failure mode** — NK mitochondrial morphology, and the lesional lactate and pH environment — and
it is fusion-agnostic. It also supplies something `S-A2` now makes more valuable: if the NK arm is the only
place the HLA-E brake could still bite, then the NK arm's *other* documented failure mode belongs in the
same analysis. One corollary survives: if NK effector failure is mitochondrial and acidosis-driven, **ex
vivo** metabolic conditioning of an NK product is the tractable lever, placing the intervention on the
manufacturing side (M3) rather than on drugging a transporter. `Theoretical`. **F3/F5 inherited:** AZD3965
(MCT1) clinical-stage, MCT4 inhibitors preclinical, **no DRP1 agent** — all `[re-verify]`.
**Alkylator call: UNTOUCHED.** Host-immune effector fitness; no DNA-damage-response or S-phase mechanism.
No alkylator interaction is documented for monocarboxylate-transporter inhibition and none was found — an
absence of evidence, recorded as such.

### S-B7 · Tumour → T-cell mitochondrial transfer: an immune-evasion axis nothing in the catalog measures
**Mechanism.** **PMID 39843734** (*Nature* 2025; **opened live**): mitochondrial-DNA mutations were
identified in tumour-infiltrating lymphocytes **shared with the cancer cells**, and mitochondria carrying
those mutations transfer from cancer cells into the lymphocytes. Transferred mitochondria **do not undergo
mitophagy**, because mitophagy-inhibitory molecules attach to them and are co-transferred, producing
**homoplasmic replacement**. T cells that acquire the mutations show **metabolic abnormalities and
senescence, with defects in effector function and memory formation**, and impaired antitumour immunity in
vitro and in vivo. `Preclinical-Cell/Animal` plus human TIL sequencing. The same paper reports mitochondrial-
DNA mutation in tumour tissue as a **poor** prognostic factor for checkpoint inhibitors in melanoma and
non-small-cell lung cancer — the published conflict set out in `S-B5`.

> **⚠ TWO CORRECTION NOTICES ON THIS SOURCE, BOTH READ — amended 2026-12-29.** The §1a audit found that
> PMID 39843734 carries **two** notices, neither of which the original pass had looked at. Both were
> retrieved in full from PMC.
> - **Publisher Correction (PMID 39948434):** a figure-panel label, "Bulk TIL02" → "Bulk TIL04" in Fig. 1c.
>   **Clerical. No effect.**
> - **Author Correction (PMID 40715527): a data correction.** "Calculation and transcription errors" in
>   **Fig. 5g, Extended Data Fig. 7c and 7g, and Extended Data Fig. 8e**; the corrected data "has led to
>   **minor changes in the graphs**"; figures and Source data were updated and the originals supplied for
>   comparison. **The notice does not state that the conclusions are unaffected** — that sentence, common in
>   such notices, is absent, and its absence is reported rather than read either way.
>
> **Which panels those are, from the paper's own captions (PMC11798832), because it decides the reach:**
> **Fig. 5g** is the **killing assay** — DsRed⁻ versus DsRed⁺ CD8⁺ T cells sorted from the TILs of
> wild-type-mitochondria versus mutated-mitochondria tumours, against OVA targets (n = 4 per group).
> **Extended Data Fig. 7c** is tumour growth in **CD8⁺-T-cell-depleted** mice and **7g** tumour growth in
> **SCID** mice (n = 6 per group) — the two immunodeficiency controls. **Extended Data Fig. 8e** is
> **MC-38 and B16-OVA tumour growth under anti-PD-1 in *Tfam*-floxed versus *Tfam*-floxed *Cd4*cre mice** —
> the genetic T-cell-mitochondrial-dysfunction arm of the checkpoint-response claim.
>
> **So the correction lands on the functional readouts and not on the mechanism ones, which is the half
> this lead does not depend on.** `S-B7`'s value here is the **unmeasured-axis argument** and the
> **mtDNA-variant-sharing readout** — and the variant-sharing observation, the mitophagy-escape mechanism
> and the homoplasmic-replacement finding are in **none** of the corrected panels. What *is* corrected is
> the **magnitude of the functional consequence** (killing, tumour growth, anti-PD-1 response). Accordingly:
> the measurement argument is **unaffected**; the claims "defects in effector function" and "impaired
> antitumour immunity in vivo" are **`[VERIFY — corrected-figures]`**, to be quoted from the corrected
> version rather than the original; and because **ED Fig. 8e sits in the supporting set for the
> checkpoint-response arm**, the published conflict with `S-B5` should be re-read against the corrected
> figures before anyone tries to resolve it. **The lead is not withdrawn and its state does not change** —
> it was `UNEXAMINED` in this disease before the audit and it still is.

**State.** **`UNEXAMINED`, and entirely absent from this repository** — no artifact on `main` mentions
mitochondrial transfer at all. Directness **P3**; **no sarcoma data**.
**Why it is the branch's best structural find.** The catalog's immune programme measures the **tumour's**
phenotype — class I, nectins/CD155, HLA-E, NK fitness. **None of those would detect this.** The read is
**mitochondrial-DNA-variant sharing between tumour and its tumour-infiltrating lymphocytes**, in principle
recoverable from the *same* paired sequencing data as a variant-overlap analysis rather than a new assay.
Measurement **F2/F3** — needs paired tumour and TIL sequencing, i.e. fresh **P2** tissue under ADR-0011, and
it is a reanalysis question rather than an off-the-shelf test. Intervention **F5** — no clinical agent blocks
mitochondrial transfer.
**A second reason to keep it, now stronger.** If it operates here, it is an independent reason
CD8-dependent routes underperform — arriving at the same place as the 2026-12-27 bridge downgrade from a
different direction, and at the same place as `S-A2`'s negative from a third. **Three independent mechanisms
predicting the same disappointment on the CD8 arm is the most coherent pattern in this salvage**, and it is
worth more than any one of them.
**Alkylator call: UNTOUCHED.**

---

## 4. The reservoir leads — where the branch aimed, and where the aim was wrong

### S-B8 · The reservoir's BH3 node is BCL-XL, not MCL1 — peer-reviewed after all, already standing, and narrower than claimed
**Mechanism.** **PMID 41090785** (*Cells* 2025, DOI 10.3390/cells14191557, PMC12524137; **opened live**):
MYC-suppressed persistent triple-negative breast cancer cells are metabolically flexible and upregulate
oxidative-phosphorylation genes and respiratory function **in response to DNA-damaging anthracyclines such
as doxorubicin, but not to taxanes**; the elevated mitochondrial biomass was associated with elongation
suggestive of increased fusion. A **genome-wide CRISPR screen in doxorubicin-persistent,
oxidative-phosphorylation-high cells identified BCL-XL as the top survival dependency — in the quiescent
persisters, not in their untreated proliferating counterparts**. Those cells were **highly sensitive to
BCL-XL inhibitors but not to BCL2 or MCL1 inhibitors**; BCL-XL inhibition rapidly abrogated mitochondrial
elongation and respiratory function, followed by caspase-3/7 activation and death. The platelet-sparing
PROTAC degrader **DT2216 enhanced doxorubicin efficacy against xenografts without the thrombocytopenia**
seen with first-generation BCL-XL inhibitors.
**⚠ A correction this salvage made and verification reversed.** The branch cited this as "PMID 40909561 /
PMC12524137", and an earlier draft of this file downgraded it to a preprint, because PMID 40909561 **is** a
bioRxiv preprint (PMC12407681, DOI 10.1101/2025.08.21.671546). Searching for a published version found one:
the branch's **PMC identifier was correct and belongs to the peer-reviewed *Cells* 2025 article**, PMID
**41090785**. The branch had mismatched a preprint PMID to a published PMC id. **The work is peer-reviewed;
the downgrade is withdrawn.** `Preclinical-Animal`.
**One sub-claim remains unconfirmed, and it is the load-bearing one.** The branch stated that persisters
generated after **epirubicin or cyclophosphamide** were also BCL-XL-dependent, which was the bridge from
anthracycline persisters to **alkylator** persisters. That statement is in **neither** abstract — preprint or
published. It may well be in the full text, which was not read. Recorded as **unconfirmed at abstract
level**, not as unsupported, and **not carried**: what is verified covers **anthracycline-driven** persisters
specifically. Doxorubicin is a VDC component, so the lead still touches this phenotype's actual exposure —
but via the anthracycline, not via the alkylator, and that distinction was doing silent work in the branch.
**State.** **`ALREADY STANDING`, and better provenanced on `main` than on the branch.**
`v3-hot-patching/v7/clinical-experimental.md` already carries the same forward hypothesis — that the
persister reservoir may depend on BCL-XL more than the bulk — with a falsifier, alongside live registry
reads of 2026-12-03/2026-12-27 (NCT04886622 **COMPLETED**, n = 20; NCT06620302 **ACTIVE_NOT_RECRUITING**;
NCT06964009 **RECRUITING**) and the phase-1 platelet-sparing data at **PMID 41225624** (*J Hematol Oncol*
2025, *First in human phase 1 study of DT2216, a selective BCL-xL degrader, in patients with
relapsed/refractory solid malignancies* — existence and title **verified live this session**).

> **⚠ A CORRECTION ON THAT PHASE-1 PAPER, READ — amended 2026-12-29.** The §1a audit found PMID 41225624
> carries a correction, **PMID 42576238** (*J Hematol Oncol* 2026;19(1):54), retrieved in full from
> PMC13459379. **It changes no data and no result**: the original article "erroneously omits a Competing
> Interests statement", which the notice supplies. The omitted disclosure is substantial and is recorded
> here because it sits directly beside a feasibility claim — authors are **inventors on patent applications
> covering BCL-xL PROTACs including DT2216**, and the set includes **co-founders, equity holders, employees
> and consultants of Dialectic Therapeutics, the company developing DT2216**. **This is not a reason to
> discount the trial's safety or pharmacokinetic findings**, which stand as published; it is context that
> belongs with any future reading of its efficacy framing, and the kind of fact a catalog should carry
> rather than rediscover. The platelet-sparing claim itself is additionally supported by the independent
> preclinical work above. It also
carries something the branch could not: a **CIC-branch expression read** — *BCL2L1* lower in 3/3 CIC lines,
Δ −1.156, with *MCL1* not differing. That read is **mRNA, n = 3 lines / 2 patients (ADR-0033), and the CIC
branch has n = 0 CRISPR (ADR-0031)** — **a direction, not a dependency**.
**Alkylator call: PROTECTS on acute killing; HAZARD for durability.** The dual call already recorded on
`main` survives. `v7/clinical-experimental.md` §4 predicts DT2216 **sensitising** against an
S-phase-dependent alkylator in a repair-limited primed cell, and the paper itself shows
degrader-plus-anthracycline enhancement in vivo. But `v7/synthetic-lethality.md` §3.5 records the
counterweight: **sublethal MOMP in survivors of BH3-mimetic exposure generates a persister phenotype** —
the class can manufacture the reservoir it is aimed at. Confidence that the mechanism operates in round-cell
cells is recorded there at **0.2**. Both halves travel together or neither does. Note the precision above:
the verified sensitisation is to an **anthracycline**; the alkylator half is predicted, not shown.
**The load-bearing uncertainty, which the branch stated honestly and which still stands.** This phenotype was
metastatic at diagnosis with twelve lung nodules, so the relapse may be outgrowth of a **pre-existing
metastatic clone** rather than a drug-tolerant persister state. If so the whole reservoir frame — BCL-XL and
ferroptosis alike — is aimed at a compartment that is not there. Falsifier, unchanged: paired
primary-versus-relapse sequencing showing a selected genetic clone with distinct driver and copy-number
architecture.

### S-B9 · ⚠ HAZARD — mitochondrial one-carbon metabolism in Ewing: the highest-Directness lead in the salvage, and an alkylator hazard
**Mechanism.** **PMID 40698729** (*Cancer Research Communications* 2025; **opened live**): elevated
expression of several one-carbon metabolism genes is significantly associated with reduced survival in Ewing
sarcoma, and **both genetic and pharmacologic inhibition of serine hydroxymethyltransferase 2 — the
mitochondrial arm of the pathway — substantially inhibits Ewing sarcoma cell proliferation and
colony-forming ability**, primarily by depleting **glycine and the one-carbon units required for de novo
purine nucleotide synthesis**. Genetic depletion **dramatically impaired tumour growth in a xenograft
model**. `Preclinical-Cell` for the proliferation work, `Preclinical-Animal` for the xenograft.
**One thing the branch's own source contains and the branch missed.** The same paper reports that inhibiting
one-carbon metabolism at a **different node, with the clinically relevant dihydrofolate reductase inhibitor
pralatrexate**, similarly yields profound growth inhibition, with depletion of thymidylate **and** purine
nucleotides. The branch scored the pathway **F5** on the grounds that SHIN1 and AGF347 are tool compounds —
but its source names a node with an existing clinical agent. A real feasibility observation; that agent's
**current regulatory and trial status is perishable and was not verified here**, so no F-band is asserted.
**Directness, stated precisely.** Under Era B §5a this is the **highest-Directness lead in the whole
salvage** — Ewing/round-cell family, **P1**, where everything else sits at P3/P4. But under **ADR-0029 it is
an Ewing/P1 claim and not a CIC-branch claim**: the data are Ewing lines, and the CIC branch has **no SHMT2
data of any kind**. The branch justified the lead partly on D4 "leading the posterior at 0.386" — **that
reading is superseded** (ADR-0021/0022/0025; Sim 13: D1 0.311 ≈ D4 0.306, overlapping 90% CIs). The
Directness argument survives the correction, because Era B up-weights the Ewing/round-cell family regardless
of which co-leading hypothesis holds; the posterior figure quoted does not.
**State.** **`UNEXAMINED` in this repository** — SHMT2 and one-carbon metabolism appear nowhere on `main`.
Genuinely new, and the only new lead here at P1.
**Alkylator call: BLUNTS. Reported as a hazard, and this is the hazard neither branch saw.** The branch
noted only that the target is proliferation-directed and so aimed at the bulk rather than the reservoir. The
sharper problem is the structural one of `S-A3`: the paper's own phenotype is **G1 to early-S arrest**, and
depleting thymidylate and purine nucleotides blocks cells before and within S-phase — against a response
whose recorded mechanism **requires cells in S-phase** (`CASE-BASELINE.md` §4). A proliferation-directed
antimetabolite is predicted to **degrade the one thing this phenotype has demonstrated twice**, and the
sourced CDK4/6i finding in `S-A3` — that cell-cycle-entry blockade also **impairs recovery from DNA-damaging
agents** — is the same mechanism arriving by a second route. Separately and at class level, antifolate
myelosuppression overlaps the myelosuppression of the alkylator backbone; recorded under golden rule 7 as a
class-level overlap, **not** an interaction check against anyone's regimen.
**Net.** Keep it as a **bulk-directed, Ewing-branch, high-Directness lead with an explicit alkylator
hazard** — not as a reservoir answer. It does not address the post-response problem, and the branch said so.

### S-B10 · Glycerophospholipid biosynthesis on the SLFN11-negative branch — examined since, and it did not replicate
**What the branch proposed.** A contingency for the scenario where SLFN11 comes back negative: targeting
glycerophospholipid biosynthesis overcomes chemoresistance driven by SLFN11 loss in Ewing sarcoma, with
FSG67 restoring DNA-damaging-agent sensitivity in SLFN11-deficient models. The branch cited this by DOI and
PMC identifier; the record is **PMID 41620417** (*Cell Death & Disease* 2026, PMC12877146), **verified live
this session**.
**State.** **`EXAMINED — NEGATIVE`, and the repository already holds the same identifier.**
`v3-hot-patching/v7/synthetic-lethality.md` §1.7 cites **PMID 41620417** by name, pre-registered its premise
before running it, and then ran it: *GPD2* is lower in 3/3 CIC lines (Δ −1.386) but **the pre-registered
criterion did not fire**; within Ewing, ρ(*SLFN11*, *GPD2*) = **−0.178** (p = 0.41, against a pre-registered
prediction of ≥ +0.20) — **the wrong sign**; the glycerophospholipid-pathway genes are **mixed**, with no
direction pre-registered for them. Confidence that the branch difference reflects SLFN11 loss rather than
branch identity is recorded at **0.15**, and the pattern is equally explained by the branch-wide lowering of
ADR-0029. The contingency row is superseded by a negative on-`main` result, recorded here so the negative
stays visible rather than being re-proposed. The branch was reaching for a real paper; the repository had
already tested its transfer and found none.
**Alkylator call: the branch claimed PROTECTS** — restoring DNA-damaging-agent sensitivity. **That claim
does not stand**, because its premise did not replicate. Recorded as withdrawn, not as a hazard.

### S-B11 · The unification: the GPX4 row and the oxidative-phosphorylation-high phenotype are one lipid-redox vulnerability
**Claim.** ADR-0021's persister row is GPX4-dependence and ferroptosis vulnerability (**PMID 29088702**,
*Nature* 2017, *Drug-tolerant persister cancer cells are vulnerable to GPX4 inhibition* — **existence and
title verified live this session**). GPX4 defends against **lipid peroxidation**; the mitochondrion is both
a principal reactive-oxygen source and a key site of that peroxidation. The branch's reading is that the
oxidative-phosphorylation-high persister phenotype and the GPX4 dependency are **two readings of one
lipid-redox vulnerability** — the persister survives by running oxidative metabolism and must therefore pay
a continuous antioxidant tax to do it. The branch presented this as raising the prior on an existing
`Low`-confidence row rather than adding a hypothesis, which is the right weight for it.
**State.** **`EXAMINED — PARTIAL`.** `v7/synthetic-lethality.md` §1.6 examined the adjacent question on the
CIC branch and found *FSP1* at the floor and *ZEB1* above every Ewing line — features that in other lineages
accompany **greater** GPX4 reliance — with *GCLM* pointing the other way. Its own verdict is that these are
**mRNA, n = 3, a direction and not a dependency**, and that within Ewing (n_both = 17) neither shows. The
unification is coherent and partially consistent with what has been measured, and remains a classification
claim rather than a result.
**Alkylator call: UNTOUCHED** — it reclassifies two existing rows and proposes no intervention. Its
consequences for intervention appear in `S-C5`.

---

## 5. The host-metabolic leads, restated at disease level

The second commit of the mitochondrial branch was written around a person. Under `SCOPE.md` §4 that framing
is out of scope and stays out. What follows is the biology, restated as claims about a **disease state** —
a round-cell sarcoma phenotype in which no cytotoxic therapy is being given and residual disease below
imaging resolution is possible. Nothing below is timed to anything, and §6 records what was dropped.

### S-C1 · The no-concurrent-cytotoxic-therapy regime is its own reasoning context
**Claim, at disease level.** Reasoning about host-directed or dietary mechanisms in this disease has always
assumed a concurrent-therapy regime. In a regime where no cytotoxic therapy is being given, four things
change at once:
1. **The chemotherapy-interaction gate is not engaged** — the CYP3A4/P-glycoprotein competition and the
   antioxidant-versus-reactive-oxygen-species-dependent-chemotherapy conflict that golden rule 7 exists to
   catch are not live — and it **re-engages the moment any cytotoxic therapy is given**. The repository's
   standing flags are dormant in the one regime and live in the other; they are not withdrawn.
2. **Combination-only evidence does not transfer.** Most of the promising literature in this space is
   combination data — fasting-mimicking plus chemotherapy, ketogenic plus anti-PD-L1, omega-3 plus drug.
   Golden rule 5's "was it tested as monotherapy?" therefore cuts **against** the candidates this lane
   itself proposes.
3. **Chronic-exposure risk replaces acute-interaction risk**, and that is the risk class this regime admits.
4. **The antioxidant-versus-residual-disease half of the standing conflict stays live** — arguably more so,
   because residual disease is the regime's defining feature.
**State.** **`UNEXAMINED` as a modelled context** — no prior artifact models it. It is a **reasoning-context
claim, not a biological one**, and its confidence should be read that way: it rests on this repository's own
rules rather than on transfer from another tumour. **Recorded as ADR-0035.**
**Alkylator call: UNTOUCHED** — a statement about which constraints apply, not an intervention.

### S-C2 · Autophagy has no assignable direction in a dormant reservoir
**The split — both sides now carry primary identifiers, which the branch gave only as PMC numbers.**
- **One camp: PMID 29789598** (*Nature Communications* 2018, PMC5964069), *Autophagy promotes the survival of
  dormant breast cancer cells and metastatic tumour recurrence*. Autophagy is **required for the survival of
  disseminated dormant tumour cells**; inhibition decreased dormant-cell survival and metastatic burden, with
  **ATG7** essential, and **the mechanism is mitochondrial** — blocking autophagic flux causes accumulation
  of damaged mitochondria and reactive oxygen species, then apoptosis. This camp reached humans as a
  recurrence-prevention concept (**CLEVER, NCT03032406**, registry record **perishable and unverified**).
- **The other camp: PMID 31413316** (*Nature Communications* **2019**, PMC6694140), *Autophagy inhibition
  elicits emergence from metastatic dormancy by inducing and stabilizing Pfkfb3 expression*. Autophagy
  inhibition **awakens** dormancy; depleting autophagy genes **reactivated** dormant cells and drove
  outgrowth.
Both verified to exist with these titles; neither abstract was read in full, so the detailed mechanistic
sub-claims stay `[VERIFY]`. **Note what verification sharpened: the two camps are in the same journal, one
year apart.** This is a live disagreement in a leading venue, not a stale paper against a current one.
**State.** **`UNEXAMINED` in this tumour class; genuinely contested in the source lineage.** Both camps are
preclinical, both in breast models, and they disagree on the **sign**. A real scientific controversy, not a
gap in anybody's search, and the honest output is to state the split and decline to pick a side. Note which
way that cuts: the popular justification — "it induces autophagy, which fights cancer" — rests on the
*contested* side, while the side with a human prevention trial says the opposite.
**Corollary, carried as a forward hypothesis.** If dormant-cell death under autophagy blockade proceeds via
damaged-mitochondria and reactive-oxygen accumulation, then a **selective mitophagy inducer should relieve
that pressure and support dormant-cell persistence** — i.e. the most mitochondria-specific natural product
class on the market is plausibly pointed the wrong way for this compartment. `Theoretical`. **Falsifier:** a
mitophagy inducer in a dormancy model showing reduced, not increased, dormant-cell survival. **No dormancy
or sarcoma data exist in either direction** — `UNEXAMINED`, and the branch found none either.
**Alkylator call: UNTOUCHED by either direction** — no interaction with alkylator killing is documented for
autophagy modulation in either sign. **One non-obvious consequence, recorded as mechanism and not as
strategy:** the awakening direction would convert non-proliferating cells into proliferating ones, which on
this phenotype's own reading would make them *more* alkylator-susceptible, not less. The awakening risk and
the alkylator axis therefore point opposite ways. That trade-off belongs on the record; it is not a
proposal, and nothing here recommends inducing it.

### S-C3 · Structured exercise after adjuvant chemotherapy — the only phase-3 recurrence evidence in this lane
**Rests on.** **PMID 40450658** (*NEJM* 2025; **opened live**): phase 3, 55 centres, **n = 889** patients
with resected colon cancer **who had completed adjuvant chemotherapy**, randomised to a 3-year structured
exercise programme or health-education materials, enrolled 2009–2024 (**NCT00819208**). At median follow-up
**7.9 years**, disease-free survival was significantly longer with exercise — **HR 0.72 (95% CI 0.55–0.94),
P = 0.02**; **5-year disease-free survival 80.3% vs 73.9%** (difference 6.4 points, 95% CI 0.6–12.2);
results **consistent with** longer overall survival, HR for death **0.63 (95% CI 0.43–0.94)**, **8-year
overall survival 90.3% vs 83.2%**. **Musculoskeletal adverse events occurred more often in the exercise
group, 18.5% vs 11.5%.** `Clinical-Trial` (phase 3). *The branch reported this as "90% vs 83%" and gave no
registry identifier; the figures above are as the trial's own abstract states them.*
**Mechanism, where it has been dissected.** **PMID 26895752** (*Cell Metabolism* 2016; **opened live**):
voluntary wheel running produced **over 60% reduction in tumour incidence and growth across five tumour
models**; NK infiltration rose significantly; **depleting NK cells enhanced tumour growth and blunted the
benefit of exercise**; NK cells were mobilised by **epinephrine**, β-adrenergic blockade blunted the
training-dependent inhibition, and IL-6-blocking antibodies blunted tumour suppression, intratumoral NK
infiltration and NK activation. `Preclinical-Animal`.
**State.** The outcome claim is **`EXAMINED` and positive — in colon cancer. P3** (solid tumour with a named
mechanism). **There is no recurrence-outcome exercise evidence in sarcoma at all**: the sarcoma literature
covers function, gait, disability and quality of life, and the branch recorded one review stating outright
that the effect of increased activity on sarcoma growth and progression is **unknown** (`[VERIFY]`, not
opened here). The mechanism being **NK-dependent and fusion-agnostic** is what makes it worth carrying in
*this* catalog rather than in a general survivorship document — it lands on the repository's own immune
thesis and covers the ~5% fusion-unconfirmed phenotype.
**The one concrete framework consequence.** `host-biology-modifier-layer.md` (ADR-0005) carries its physical
activity row at `Clinical-Trial` for tolerability, fatigue and quality of life but only **`Mechanistic` for
outcome**. **That outcome tier is now out of date**: this result upgrades it to **`Clinical-Trial` (phase 3,
disease-free *and* overall survival) in colon cancer**. The row's "not sarcoma" caveat is **unchanged**. Per
the Era-A preservation rule the row must be **annotated, not rewritten**; the edit is proposed in this pull
request's register block rather than made here.
**An internal conflict this surfaces, and the branch's own resolution of it marked honestly.** ADR-0005's
autonomic row holds that sympathetic and β2-adrenergic signalling is **pro-metastatic and
immunosuppressive**, while PMID 26895752 shows the **epinephrine surge is required** for exercise's NK
mobilisation and that β-blockade blunts the benefit. The branch proposed **tonic versus pulsatile** adrenergic
signalling as the reconciliation and conceded it found **no source stating it in those terms** —
**`UNSUPPORTED` as a reconciliation**, and carried as a forward hypothesis only. **Falsifier:** no difference
in NK mobilisation after acute exertion stratified by β-blockade, or equal benefit under β-blockade.
`Mechanistic`. Recorded as a mechanistic prediction about a signalling axis; it is **not** applied to any
medication list, and no such application may be drawn from it.
**Alkylator call: UNTOUCHED.** No documented or arguable interaction with alkylator cytotoxicity.

### S-C4 · Omega-3 DHA → membrane lipid composition → ferroptosis, with a hint of a normal-tissue window
**Rests on.** **PMID 41963291** (*Cell Death & Disease*, DOI 10.1038/s41419-026-08744-8, PMC13180983;
**opened live**): in a collection of colorectal cancer patient-derived tumour organoids, DHA markedly
reduced viability in a time- and concentration-dependent manner **without inducing apoptosis**; the organoids
were pronouncedly sensitive **irrespective of KRAS or TP53 mutational status**, while **organoids from normal
colon tissue were less affected**. Mechanistically DHA **induced ferroptosis** — lipid-peroxide accumulation,
partially rescued by ferroptosis inhibitors — and fluorescently labelled DHA localised predominantly to the
**endoplasmic reticulum and mitochondria**, where it promoted oxidative stress. **DHA impaired the regrowth
of oxaliplatin-tolerant persister cells and enhanced oxaliplatin efficacy in sequential treatment models.**
`Preclinical-Cell` (organoid).
**The identifier the branch could not capture, now recovered.** The branch cited the acidity mechanism by
journal, year and title only, recording explicitly that it had **no DOI or PMID**. It is **PMID 34118189**
(*Cell Metabolism* 2021), *Peroxidation of n-3 and n-6 polyunsaturated fatty acids in the acidic tumor
environment leads to ferroptosis-mediated anticancer effects* — **verified to exist with that title this
session**; the abstract was not read in full, so its content stays `[VERIFY]`.
**State.** **`UNEXAMINED` in this disease** — no ferroptosis or lipidomic data exist in CIC-DUX4 or any
round-cell sarcoma, and no dormancy model has been tested with dietary polyunsaturated fat. **P3/P4.**
**Two reasons it is the most interesting food-mechanism lead in the repository.** First, it **partially
answers the commons objection** of `S-B2`: normal-tissue organoids were less affected, so there is at least a
hint of a therapeutic window rather than an attack on shared infrastructure. Second, it **closes a loop with
`S-B6`**: the acidosis the tumour creates as an immune weapon is the same acidosis reported to potentiate
polyunsaturated-fat peroxidation.
**Three things to keep honest about it.** The persister and chemotherapy-enhancement data are with
**oxaliplatin, a platinum, in sequential models** — not an alkylator, and not concurrent; transfer to the
alkylator backbone is an inference. The required in-vivo membrane-enrichment magnitude is **unestablished**,
which is golden rule 6 applied to the one dietary mechanism that plausibly escapes it. And the direction sits
inside the repository's unresolved antioxidant-versus-residual-disease question, because lipid-peroxidation
biology is exactly where that tension lives. Separately and at class level, high-intake marine-oil exposure
carries documented antiplatelet effects; a class-level pharmacology fact, applied to nobody.
**Alkylator call: UNTOUCHED on acute killing; plausibly PROTECTS on durability.** The mechanism is
**pro-oxidant** — it drives lipid peroxidation rather than quenching it — so it runs **opposite** to the
antioxidant-interference concern and is not predicted to blunt a reactive-oxygen-dependent component of the
regimen class. The durability half is an inference from `S-B11` plus the oxaliplatin persister result, not a
measurement, and is flagged as such.

### S-C5 · The wrong-signed register — where the reservoir model predicts a popular agent works *for* the reservoir
**The logic, in one sentence.** If a residual reservoir survives by paying a continuous antioxidant tax to
defend its membranes against lipid peroxidation (`S-B11`), then **anything that helps pay that tax is working
for the reservoir.** The register records those predictions on **equal footing** with positive hypotheses —
the symmetric-lane obligation of ADR-0020 applied to compounds that are freely available, easy to begin, and
plausibly taken daily for years. It is **not** a claim that any of these causes relapse, and it is **not an
instruction to stop anything**. Every row's source was chased in this session; one model attribution turned
out to be wrong, and one comparative claim could not be found at all.

| Agent class | Popular rationale | What the reservoir model predicts | What it rests on, after verification | State |
|---|---|---|---|---|
| **Selenium above sufficiency** | antioxidant, immune support | **Wrong-signed** — GPX4 **is** a selenoenzyme and its capacity is selenium-limited | **PMID 29290465** (*Cell* 2018, **abstract read**): selenium utilisation by GPX4 is required to prevent hydroperoxide-induced ferroptosis, and cells carrying a cysteine variant of GPX4 are **highly sensitive** to peroxide-induced ferroptosis. Plus **PMID 38182643** (*Sci Rep* 2024, PMC10770386, **verified**): selenoprotein P preserves GPX4 via cycling-selenium storage, regulating ferroptosis sensitivity in glioblastoma | `UNEXAMINED` as a prediction; mechanism `Preclinical-Cell` and verified |
| **Vitamin E / tocopherols** | antioxidant, membrane protection | **Wrong-signed** — the most mechanistically direct dietary ferroptosis *inhibitor* known | **PMID 30110365** (*PLOS One* 2018, **abstract read**): **α-tocopherol hydroquinone** is a dramatically more potent ferroptosis inhibitor than the parent and **inhibits 15-lipoxygenase by reducing its non-heme iron from Fe³⁺ to Fe²⁺** — and a **non-metabolizable analogue retaining antioxidant activity neither inhibited 15-LO nor prevented ferroptosis**, which shows the effect is **not** generic scavenging | `UNEXAMINED` as a prediction; mechanism verified, and sharper than the branch stated |
| **Tocotrienols specifically** | marketed as the superior vitamin E | branch asserted they *exceed* tocopherols at ferroptosis inhibition | **Searched and not found.** No record was located stating that comparative result. Adjacent reviews exist and are named rather than relied on — *Antioxidant activity of tocopherols and tocotrienols against lipid peroxidation and cell death: Revisited* (*Free Radic Res* 2026) and *Vitamin E and related tocols in cancer: Unraveling the paradox of antioxidant and pro-oxidant roles* (*J Nutr Biochem* 2026) | **`UNSUPPORTED`** — the only claim in this register that remains so after looking. **Not carried** |
| **Thiol antioxidants / NAC** | glutathione support | **Wrong-signed** — feeds the glutathione-consuming GPX4 reaction, on top of a pre-existing metastasis signal | The repository's oldest safety flag, identifier **verified live**: **PMID 24477002** (*Sci Transl Med* 2014), *Antioxidants accelerate lung cancer progression in mice* — NAC **and vitamin E** in KRAS/BRAF mouse lung models. Abstract not read in full → mechanism detail `[VERIFY]` | `EXAMINED` as a harm signal (`Preclinical-Animal`); the reservoir mechanism for it is `UNEXAMINED` |
| **Ketogenic pattern** | starve the glycolytic tumour | **Plausibly wrong-signed for this compartment** — oxidative cells *consume* ketones, so an oxidative-phosphorylation-high compartment is predicted to be **supplied**, not starved; and the rationale aims at the glycolytic cycling bulk, which chemotherapy has cleared twice | **PMID 28261475** (*Cancer & Metabolism* 2017, PMC5331634, **abstract read**) — and **the branch described the wrong model.** It is **transgenic MMTV-NEU-NT spontaneous mouse mammary tumours**, not HeLa xenografts. β-hydroxybutyrate administration **accelerated growth** of those tumours, with increases in ATP, glutamine, serine and choline-related metabolites, and the intratumoral concentration reached had **no effect on histone acetylation**. The paper's own framing is the "butyrate paradox": cells that preferentially use glucose are inhibited via histone acetylation, whereas **cells that oxidise the metabolite as a fuel fail to reach inhibitory concentrations and can be stimulated** — so the reasoning is *in the source*, not inferred. Predictive gate: **PMID 29414764** (*J Lipid Res* 2018, PMC5880499, **verified**), low ketolytic-enzyme levels predict ketogenic response | `UNEXAMINED` here; **conflicting** in the source literature (the branch also cited positive bladder, renal and colon data, `[VERIFY]`). Honest verdict: **direction is phenotype-dependent**, not "this is harmful" |
| **Mitophagy inducers** | mitochondrial renewal | **Plausibly wrong-signed** — see `S-C2` | mechanistic inference from PMID 29789598's kill mechanism; **no dormancy data in either direction** | `UNEXAMINED` |
| **Iron manipulation** | iron drives ferroptosis | **Contested — do not build on it** | direct negative, identifier **verified live**: **PMID 41819262** (*J Biol Chem* 2026, PMC13089158), *Labile iron pool dynamics do not drive ferroptosis in colorectal cancer cells* | **contested**, recorded at low weight |

**The convergence, stated as the post-hoc hypothesis it is.** The ferroptosis argument above was derived from
reservoir biology and it predicts **exactly the two agents SELECT tested** — vitamin E, the direct
lipid-peroxyl-targeting agent, and selenium, the GPX4 cofactor — and that trial produced harm signals rather
than benefit. The repository already carried SELECT, ATBC and CARET as cautionary clinical data; what this
adds is a **candidate mechanism** for why *those particular* counter-examples bite. It is explicitly
**post-hoc**, SELECT's endpoint was prostate-cancer incidence rather than sarcoma recurrence, and the
reservoir premise it rests on is itself `Low`-confidence **P4** with no sarcoma model. **Keep the distinction
the register depends on: the harm signals are examined; the reservoir explanation for them is not.**
**The counter-tension, which is real and is not hidden.** V2 argues **for** antioxidant sufficiency to reduce
new double-strand-break formation. §5 here argues **against** antioxidant excess in the presence of residual
disease. Both can hold — they concern different compartments — but anyone reading only one will draw the
wrong conclusion, so neither is stated without the other. The standing rule is unchanged and is a scope
limit, not advice: **this register concerns excess, not sufficiency**, several of these are essential
nutrients where **deficiency** is the real risk and its correction is standard care, and the difference
between the two is a laboratory question belonging to a treating team.
**Alkylator call for the register as a whole: BLUNTS — reported as a hazard, with one precision.** The
repository's standing flag is **antioxidant interference with reactive-oxygen-species-dependent
chemotherapy**, which bears on the **anthracycline** component of the regimen class; **alkylator killing
itself is not documented as antioxidant-sensitive**, and that distinction is kept rather than blurred. For
the register the two concerns point the same way — predicted to shield the reservoir, and predicted to
interfere with the reactive-oxygen-dependent half of the regimen class — which is why it is the salvage's
third hazard, and the one with the lowest barrier to being acted on.

---

## 6. What was dropped, and why

**Dropped as person-directed under `SCOPE.md` §4 / ADR-0028, and not restated in any form:**

1. **The second branch's staged "what is defensible" section** — an ordered set of moves organised for an
   individual to act on. The *justification grounds* it used (immune-surveillance · membrane-lipid ·
   measurable-host-variable · not-justified) are a sound way to organise evidence and are reflected in how
   §5 is laid out; the ordered recommendations are gone.
2. **Everything that timed an intervention to a treatment window**, in either direction. `S-C1` keeps only
   the disease-level statement that the chemotherapy-interaction gate is not engaged when no cytotoxic
   therapy is being given and re-engages when it is. No consequence for when anyone should do anything is
   drawn, and none may be.
3. **The irradiated-limb rehabilitation discussion** attached to `S-C3`. It was framed around one person's
   anatomy and prior radiotherapy field, and it is a rehabilitation-medicine question for a clinician. The
   disease-level residue is already in `S-C3`: the trial's own musculoskeletal adverse-event rate, 18.5%
   versus 11.5%, and the absence of any sarcoma recurrence-outcome evidence.
4. **The β-blockade flag as applied to a medication list.** Kept only as a disease-level mechanistic
   prediction with a falsifier (`S-C3`), explicitly unsourced as a reconciliation, and applied to nobody.
5. **The archived-tissue ketolytic-enzyme proposal in its original form**, which was framed as the test that
   would settle a dietary question for a particular person. The disease-level residue is a study design:
   ketone-utilisation capacity could in principle be read on archived tissue, with the caveats the branch
   itself gave — archived primary tissue may not represent the reservoir, and the immunohistochemistry is not
   a standard assay. It is **not a testing recommendation**, and `sims/10` / ADR-0021 already record that this
   class of assay carries ≈ 0 expected value for the driver question. The predictive premise itself is real
   and is cited in `S-C5` (PMID 29414764).
6. **The second branch's "correct deficiency, don't megadose"** as an instruction. Restated in `S-C5` as a
   statement of the register's scope limit — the register concerns excess, not sufficiency.
7. **Both branches' originating question wording**, and the second branch's framing of a monitoring state as
   a personal situation.

**Dropped for other reasons:**

8. **The first branch's simulation code, scan CSVs, summary JSON, entity file and index row.** No simulation
   was run or re-run in this pass, so there is no current result to attach to them; the branch's parity gate
   re-imports an upstream model at run time and would fail if that model has drifted, which was not tested.
   The branch also numbered itself into the `sims/07` slot, which is **occupied on `main`** by a different
   executed simulation — so the artifact could not have been merged as-numbered in any case.
9. **Both branches' edits to `findings-ranking.md`, `leads-register.md`, `host-biology-modifier-layer.md` and
   root `CLAUDE.md`.** Not reproduced. The register rows those edits intended are proposed in this pull
   request's `REGISTER ROWS TO ADD` block instead, so that a later night applies them without a concurrent
   edit conflict.
10. **Both of the second branch's ADRs, as numbered.** It wrote itself into **0023** and **0024**, which are
    **already taken on `main`** by different decisions (agent models/run versioning/grounding portability, and
    the research-assist model layer). Its ADR texts are not carried. What survives of them is `S-C1`, recorded
    as **ADR-0035**, which **supersedes nothing** — it is a salvage, not the original decision.
11. **Three superseded framings inside the branches**: the driver posterior quoted as "D4 leading at 0.386"
    (`S-B9`); the first branch's use of a Boolean model in which CDK4/6 inhibition is a benign arrest lever
    (`S-A3`); and the first branch's conclusion that anti-NKG2A is load-bearing, which does not survive
    PMID 34201079 on the arm the branch argued it for (`S-A2`).
12. **One claim that survived looking and is not carried**: the comparative tocotrienol-versus-tocopherol
    ferroptosis claim (`S-C5`), which was searched for and not found.

---

## 7. What I could not establish

1. **Neither simulation was re-run**, and the first branch's route counts were **not reproduced**. They are
   reported as the branch reported them, as a dependency structure rather than as quantities.
2. **Full text of nothing.** Forty records were opened live and abstracts read for the load-bearing subset;
   abstracts are not full text, and under ADR-0020 a claim sourced only from one stays `[VERIFY]` against the
   live full source.
3. **Verified to exist, but abstract not read in full** — so their detailed sub-claims remain `[VERIFY]`:
   PMIDs 9486650, 9427624, 9660937 (`S-A1`); 21191066, 18657862 (`S-A5`); 41820523, 42702301, 41225624,
   29088702 (`S-A3`, `S-B8`, `S-B11`); 41620417 (`S-B10`); 30051648, 39516648 (`S-B6`); 34118189 (`S-C4`);
   29789598, 31413316 (`S-C2`); 38182643, 29414764, 41819262, 24477002, 26056363, 30619086 (`S-C5`, §3).
4. **Still carrying no verified identifier at all, after looking:** the mitochondrial-DAMP sensing-chain
   sources (Exp Mol Med 2023 DOI 10.1038/s12276-023-00965-7, PMC10687031, PMC8873532, `S-B5`); the
   glucose/glutamine-competition and metabolic-siege sources (`S-B6`); the sarcoma-exercise review stating
   the progression effect is unknown (`S-C3`); the positive ketogenic data in bladder, renal and colon
   models (`S-C5`); and the comparative tocotrienol claim, which was searched for and **not found**.
5. **No regulatory or trial status was verified in this session.** Every F-band is **inherited or inferred**.
   That covers pralatrexate, AZD3965, navitoclax, SHIN1/AGF347, FSG67, monalizumab specifically,
   CLEVER/NCT03032406, and the DT2216 registry reads carried from `main`'s 2026-12-27 artifact, which are
   themselves perishable. The S095029 phase-1 record in `S-A2` was read as a publication, which is not the
   same as a current registry status.
6. **Whether this phenotype's residual compartment is oxidative-phosphorylation-high, GPX4-dependent or
   ferroptosis-susceptible at all.** Never measured, no assay done, no round-cell sarcoma model exists.
   Everything in §4 and §5 is class-level transfer.
7. **Whether a persister reservoir is the right model here**, as against outgrowth of a pre-existing
   metastatic clone. This is the dominant uncertainty across `S-B8`, `S-B11`, `S-C2`, `S-C4` and `S-C5`
   simultaneously, and it is unresolvable without paired primary-versus-relapse sequencing. If it resolves
   the other way, five of this file's leads lose their premise together.
8. **Whether the BCL-XL dependency extends to alkylator-generated persisters** (`S-B8`). The verified
   abstracts cover anthracyclines and exclude taxanes; the epirubicin/cyclophosphamide extension is in
   neither abstract and may be in the full text. **Unconfirmed, not unsupported.**
9. **The sign of mitochondrial-DNA mutational burden on checkpoint response** (`S-B5` versus `S-B7`). Two
   verified papers point opposite ways and my reconciliation is sourced by nobody.
10. **Whether the escape valve bites on the NK arm** (`S-A2`). The one functional test in this family used
    antigen-redirected T cells and did not test NK killing. This is the single highest-value open question
    the first branch leaves behind, and it is open in the narrow form, not the broad one.
11. **Any sarcoma-specific mitochondrial data.** None found by the branch, none found here. The closest
    anchor is the Ewing/round-cell family at **P1** (`S-B9`), which ADR-0029 confines to the Ewing branch.
12. **Quantitative anything.** No posterior, no expected value of information, no model. The ordering within
    each section is judgment, and is marked as such rather than scored.
13. **Grounding is partial.** It ran and exited 0; the parse recovered clean spans for 29 of 90 rows, with
    the mis-labels listed in §1. Terms inside merged spans are **not individually confirmed**, and grounding
    would not be fact-checking even if they were.
15. **What the erratum on PMID 29414764 corrects** (`S-C5` ketogenic row, added 2026-12-29). PMID
    **29961712**, *J Lipid Res* 2018;59(7):1311. The record exists and PMC6027912 is present, but the
    open-access XML carries **metadata only, with no body text**, so the content was not retrieved. A minor
    supporting row rather than a load-bearing one — the ketogenic entry rests primarily on PMID 28261475,
    which carries no notice — but it is **recorded as unread rather than passed over**.
16. **Whether the corrected figures change the magnitude of PMID 39843734's functional claims** (`S-B7`,
    added 2026-12-29). The Author Correction was read and the corrected panels identified precisely, but
    **the corrected values themselves were not read** — the notice characterises the changes as "minor" and
    supplies the originals for comparison, and **it makes no statement that the conclusions are unaffected**.
    The mechanism claims this lead depends on are in none of the corrected panels; the functional-magnitude
    claims are marked `[VERIFY — corrected-figures]`. Anyone resolving the `S-B5`/`S-B7` conflict on the
    sign of mtDNA burden for checkpoint response **must read the corrected ED Fig. 8e, not the original**.
17. **Whether any of the 40 records carries a notice issued after 2026-12-29.** The audit in §1a is a
    snapshot. Correction and retraction status is **perishable like any other live status** (golden rule 1,
    `docs/09`) and the audit needs re-running, not inheriting, on any session that leans on these citations.
    **Method lesson, added 2026-12-30 (from the closure of the `S-A3` erratum, PMID 33049208, DOI
    10.1016/j.ccell.2020.09.012, read by the owner 2026-12-29 at the cell.com route):** **try the publisher's
    own journal front-end before recording a correction as unreadable.** A 403 from a DOI resolver or from
    ScienceDirect is a statement about **those routes**, not about the article's availability — that
    erratum had been recorded as "paywalled" and is Open Archive on cell.com.

---

## 8. The salvage, on one screen

Ranked by what each lead is worth *now*, not by how it read on its branch. **The alkylator column is
mandatory and is the first thing to read.**

| # | Lead | Vector | Tier → here | Directness | Examination state | **Alkylator response** |
|---|---|---|---|---|---|---|
| `S-B9` | Mitochondrial one-carbon / SHMT2 dependency in Ewing | V1 | `Preclinical-Cell/Animal` → `Theoretical` | **P1** (Ewing branch only, ADR-0029) | **`UNEXAMINED`** — absent from this repo | ⚠ **BLUNTS** — G1→early-S arrest and nucleotide depletion against an S-phase-dependent response |
| `S-B7` | Tumour→T-cell mitochondrial transfer, homoplasmic replacement | V4 | `Preclinical-Cell/Animal` + human TIL seq | P3 | **`UNEXAMINED`** — absent from this repo. ⚠ **source carries 2 corrections, both read (§1a)**: mechanism panels untouched, functional-magnitude panels corrected | **UNTOUCHED** |
| `S-B6` | NK mitochondrial fragmentation (mTOR–Drp1) as the effector failure mode | V4 | `Preclinical-Animal` + human correlative | P3 | **`UNEXAMINED`** in sarcoma | **UNTOUCHED** |
| `S-C5` | The wrong-signed register | host / V2 boundary | `Preclinical-Cell` → `Mechanistic` | P4 | harm signals `EXAMINED`; mechanism **`UNEXAMINED`** | ⚠ **BLUNTS** the reactive-oxygen-dependent half of the regimen class |
| `S-C3` | Structured exercise after adjuvant chemotherapy | host / V4 | **`Clinical-Trial` (phase 3)** | P3 | `EXAMINED` positive in colon; none in sarcoma | **UNTOUCHED** |
| `S-C4` | Omega-3 DHA → membrane lipid → ferroptosis | host / V3 | `Preclinical-Cell` (organoid) → `Theoretical` | P3/P4 | **`UNEXAMINED`** in round-cell | **UNTOUCHED** acute; plausibly **PROTECTS** durability |
| `S-A4` | β2-microglobulin-loss null control — the brake is restoration-path-specific | V4 | Boolean + `Established` | P3/P4 | **`UNEXAMINED`** | **UNTOUCHED** |
| `S-C1` | The no-concurrent-cytotoxic-therapy reasoning context | framework | `Theoretical` (context model) | n/a | **`UNEXAMINED`** as a modelled context | **UNTOUCHED** |
| `S-B5` | Mitochondrial DAMP alarm as an endogenous danger-signal generator | V4 | `Preclinical-Animal` + `Clinical-correlative` → `Theoretical` | P3 | **`UNEXAMINED`**; sign of mtDNA burden on ICB **contested** | **UNTOUCHED**, plausibly concordant |
| `S-C2` | Autophagy direction in a dormant reservoir | host | `Preclinical-Animal`, **conflicting** | P3/P4 | **`UNEXAMINED`** here, contested at source | **UNTOUCHED** both signs |
| `S-B2` | Systemic catalytic complex-I blockade | V1 | **`Clinical-Trial`** | P3 | **`EXAMINED — NEGATIVE`** (R2 toxicity, not R1) | **UNTOUCHED**; class-level neurotoxicity overlap noted |
| `S-B3` | Adjuvant metformin in recurrence prevention | host / V1 | **`Clinical-Trial`** (phase 3) | P3 | **`EXAMINED — NEGATIVE`** (R2, unenriched; mechanism now sourced) | **UNTOUCHED** |
| `S-B11` | GPX4 row and oxidative-phosphorylation-high phenotype as one vulnerability | V3 / reservoir | classification claim | P4 | `EXAMINED — PARTIAL` on the CIC branch | **UNTOUCHED** |
| `S-A5` | "Stay interferon-cold" | V4 | logic + `Preclinical` | P1/P3 | `EXAMINED — PARTIAL`; sign kept, sequencing dropped | **UNTOUCHED** |
| `S-A1` | HLA-E surface display downstream of class-I peptide supply | V4 | `Established` | P3 | **`ALREADY STANDING`** | **UNTOUCHED** |
| `S-B8` | Reservoir BH3 node is BCL-XL not MCL1 | V3 | `Preclinical-Animal` (peer-reviewed) → `Theoretical` | P3→P4 | **`ALREADY STANDING`**, better on `main`; alkylator half unconfirmed | **PROTECTS** acute (anthracycline-shown) / ⚠ **HAZARD** durability ⚠ **phase-1 citation carries a read correction (§1a): omitted competing-interests statement, no data changed** |
| `S-A2` | Anti-NKG2A load-bearing on the class-I-restoration arm | V3→V4 | Boolean over `Established` edges, vs `Preclinical-Cell/Animal` | P1 for the test, P3/P4 for the model | **`EXAMINED — NEGATIVE`** on the antigen-specific T-cell arm; **`UNEXAMINED`** on the NK arm | **UNTOUCHED** |
| `S-B10` | Glycerophospholipid biosynthesis on the SLFN11-negative branch | V3 | — | — | **`EXAMINED — NEGATIVE`**, criterion did not fire | claimed PROTECTS — **withdrawn with its premise** |
| `S-A3` | CDK4/6 inhibition as the arrest half of the escape-valve package | V3→V4 | — | unmeasured on CIC branch | **`EXAMINED — NEGATIVE`**, superseded | ⚠ **BLUNTS** when concurrent — now directly sourced ⚠ **source carries an UNREAD, paywalled erratum (§1a) — one of four legs marked `[VERIFY — uncorrected-source]`; hazard stands on the other three** — **updated 2026-12-30: erratum read 2026-12-29 (Open Archive, not paywalled); corrects a Fig. 4B in-vivo imaging panel, not the HR mechanism; marker lifted; BLUNTS stands on all four legs** |

**`S-A6` is deliberately absent from this table.** It is not a lead but a **study design** — the first
branch's pre-registered falsifier, restated in §2 against the fact that half of it has in effect already
been run and returned the falsifying answer on a different inducer and a different effector, and that the
other half is blocked on the branch it names. It carries no alkylator call because it proposes no
intervention. The one genuinely open question it leaves — **whether the HLA-E/NKG2A brake bites on the NK
arm** — is the highest-value unexecuted measurement in this salvage, and is recorded in §7 item 10 rather
than as a row here.

---

*Salvaged 2026-12-29 from two unmerged branches, under Era B (`CASE-BASELINE.md`, ADR-0022) and
`SCOPE.md` / ADR-0028. Recorded as **ADR-0035**, which supersedes nothing. Not a fifth vector (golden rule
8). Forward-lane only under ADR-0020's `[VERIFY]` gate; nothing here may enter a `protocol-vN.md` without
the user-gated promotion step. Research simulation and hypothesis generation only — not medical advice, not
a diagnosis, and not a treatment, testing, dietary or supplement recommendation.*

**BREAKTHROUGH CANDIDATES:** none.
