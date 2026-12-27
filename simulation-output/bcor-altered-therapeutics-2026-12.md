# BCOR-Altered Sarcoma Therapeutics — the D4 branch, examined

**Dated 2026-12-19 · Era B · V1/V3 relevant · carried over from nights 1–2 as the most material gap**

> **Why this exists.** `CASE-BASELINE.md` §2 lists **BCOR-altered** sarcoma as one of the entities bundled
> inside **D4 (phenocopy / misclassified)**, and D4 was the catalog's leading driver hypothesis. The
> evidence refresh flagged BCOR-altered therapeutics as its **largest unexamined branch**. It has been
> carried forward untouched for two nights. This is that examination.
>
> **Context correction, same day.** D4 is **no longer "leading"** — Sim 13 re-derived the posteriors on
> verified anchors and D4 fell to **0.306, statistically tied with D1 at 0.311**
> (`era-b-correction-record-2026-12.md`). The BCOR branch therefore carries **less** posterior weight than
> when it was queued, not more. It is still worth examining — D4 at 0.306 is a third of the belief mass —
> but the framing "the leading hypothesis's biggest gap" is retired.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.** All identifiers verified live against NCBI E-utilities 2026-12-19.

---

## 1. What BCOR::CCNB3 sarcoma actually is, clinically

**Imanishi J et al., *Jpn J Clin Oncol* 2025;55(10):1097–1104, PMID 40652565** — "Update on the management
of BCOR::CCNB3 sarcoma". Tier: **`Established`** (review of clinical management). Directness: **P1**
(fusion round-cell family) under `docs/10`.

| Feature | BCOR::CCNB3 | Comparator |
|---|---|---|
| **5-year OS** | **~75%** | CIC-rearranged **43%** (PMID 28346326) · matched Ewing **77%** (same paper) |
| Metastatic at diagnosis | **~20%** | — |
| Local recurrence after surgery | **~20%** (attributed to infiltrative growth) | — |
| Standard systemic therapy | **Ewing sarcoma protocol**, wide resection | same backbone this patient received |
| Demographics | predominantly **males under 20**, slight bone predominance | — |
| IHC | **CD99, BCOR, Cyclin D1, SATB2** positive; CCNB3 distinguishes it from BCOR-ITD | — |
| Prognostic marker | **"Complete response to neoadjuvant chemotherapy may indicate a better prognosis"** | — |
| Aggressiveness | **"less aggressive than Ewing sarcoma"** | — |

### Three things in that table matter for this case

**(a) The survival profile fits this patient better than CIC does.** BCOR::CCNB3's ~75% 5-year OS sits
beside matched Ewing's 77% and far above CIC's 43%. Under the Era-B framing — a tumour that has responded
deeply to chemotherapy twice — a BCOR-altered entity is **phenotypically consistent** in a way canonical
CIC-DUX4 is not. This is a *consistency* argument, not evidence of identity.

**(b) The neoadjuvant-response prognostic signal is directly applicable.** This patient had **>95% necrosis
at first-line resection**. In BCOR::CCNB3 specifically, complete neoadjuvant response "may indicate a better
prognosis." **Note the hedge is the source's own** — "may indicate" — and this is a review statement, not a
powered analysis. It is a favourable-if-true alignment, not a finding.

**(c) Cyclin D1 positivity is a mechanistic bridge the catalog already has a node for.** BCOR::CCNB3 is
**Cyclin D1-positive by IHC**. The catalog's V1 **CDK4/CCND1** node (`CDK4_CCND1_i`, one of the
consistently top-ranked interventions in Sims 8/10/11 — ⚠ **CORRECTED 2026-12-27: it was described here
as *driver-robust*, and that attribution is WITHDRAWN. Driver-robustness is UNMEASURED on the CIC
branch** — `n = 0` CIC-DUX4 lines in the DepMap 24Q4 CRISPR matrix, confirmed in a second resource
(Cell Model Passport `SIDM01173`: `"crispr_ko_available": false`), so **every CRISPR number behind that
node is an Ewing-proxy P1 number**) targets exactly that axis.

> **Forward Hypothesis FH-BCOR.1** *(tier: `Mechanistic`; falsifier stated)*
> If the driver is BCOR-altered, the CDK4/CCND1 node is not merely a node whose **driver-robustness is
> unmeasured on the CIC branch** (⚠ **CORRECTED 2026-12-27 — this clause previously read *"not merely
> driver-robust (its current justification — it scores well under every driver hypothesis)"*, which stated
> the WITHDRAWN claim as the node's justification; `n = 0` CIC-DUX4 lines exist in the DepMap 24Q4 CRISPR
> matrix**) but **driver-indicated**, because Cyclin D1 is a defining immunophenotypic feature of the
> entity.
> **⚠ FH-BCOR.1's own logic is UNAFFECTED by that correction** — it argues from Cyclin D1 IHC positivity
> in BCOR::CCNB3, which is a **D4-branch** argument and never depended on `CDK4` being driver-robust
> across D1–D5. What the correction removes is the *contrast* the sentence was drawing against.
> **Falsifier:** Cyclin D1 IHC negative on this patient's tissue, or demonstration that BCOR::CCNB3 Cyclin
> D1 positivity reflects CCNB3 fusion-partner cross-reactivity rather than genuine CCND1 pathway
> dependence. **Note the second falsifier is a real concern** — CCNB3 is itself a cyclin, and
> immunophenotypic Cyclin D1 positivity in a cyclin-fusion tumour needs its specificity checked before
> anything is built on it. I could not resolve this from the review.
> **Important: this does not change the catalog's recommendation**, because CDK4/6i is already highly
> ranked and already carries the ADR-0021 caveat that it hits the **cycling bulk, not the persister
> reservoir** — the part of the disease that is actually unsolved. A stronger rationale for an
> intervention aimed at the wrong compartment is not a therapeutic advance.

## 2. The one genuinely new therapeutic node: BCOR loss → SHH activation

**Takami H et al., *Sci Rep* 2025;16(1):3239, PMID 41419593, PMC12830980** — "Chondrosarcoma organoids
reveal SHH pathway activation driven by PTCH1 and BCOR alterations". Tier: **`Preclinical-Cell`**
(patient-derived organoids + xenograft validation). Directness: **P2/P3** — see the caveats, they are
serious.

**What the paper reports:** two chondrosarcoma patient-derived organoid lines, whole-exome profiling
showing **loss-of-function mutations in PTCH1 and BCOR**, inferred **Sonic Hedgehog pathway activation**,
and **vismodegib** (an approved SHH/SMO inhibitor) showing "strong in vitro antitumor activity, indicating
functional pathway dependence."

> **This is a therapeutic node the catalog does not carry at all**, and it points at an **F1 approved
> drug**. That is rare enough in this disease to be worth stating plainly.

### And now the four reasons to discount it heavily

1. **Wrong tumour.** Chondrosarcoma is a cartilage-matrix-producing bone sarcoma. It is **not** a small
   round-cell sarcoma and is not in the Ewing/round-cell family. Under `docs/10` this is **P2 at best**
   (sarcoma), arguably **P3** (solid tumour with a named mechanism). Rarity lowers the rung; it does not
   exclude — but two rungs is a lot.
2. **Attribution is not established.** The title says *"PTCH1 **and** BCOR alterations"*. **PTCH1 LOF is
   the canonical, sufficient cause of SHH pathway activation** — it is the textbook mechanism. BCOR is a
   co-occurring alteration in the same two lines. **Nothing in the abstract isolates a BCOR-specific
   contribution**, and the simplest reading is that PTCH1 explains the SHH activation and the vismodegib
   response entirely. Treating this as "BCOR → SHH" would be an over-read.
3. **n = 2 organoid lines**, in vitro drug sensitivity, no clinical data.
4. **BCOR LOF ≠ BCOR::CCNB3 fusion.** These are different lesions with different consequences. The
   entity bundled inside D4 is primarily **BCOR::CCNB3** (a fusion) and **BCOR-ITD**; this paper reports
   **loss-of-function point mutations**. They sit under the same WHO umbrella "sarcoma with BCOR genetic
   alterations" but are not interchangeable mechanistically.

> **Forward Hypothesis FH-BCOR.2** *(tier: `Preclinical-Cell`, confidence **low**)*
> BCOR alteration contributes to SHH pathway de-repression, making SMO inhibition (vismodegib,
> sonidegib — both **F1**, approved for basal cell carcinoma) a candidate node in BCOR-altered sarcoma.
> **Falsifier, and it is cheap and decisive:** an expression/dependency analysis in **BCOR-altered,
> PTCH1-wild-type** lines or tumours showing **no** SHH-target elevation (GLI1, PTCH1, HHIP) and **no**
> SMO-inhibitor sensitivity. **That is the next night's experiment** — it separates the BCOR contribution
> from the PTCH1 confound, which is the single thing standing between this and a real lead.
> **Do not advance this past `EXPLORING` until that separation is done.**

## 3. What is NOT there — the honest negative

**There is no BCOR-specific targeted therapy, and no BCOR-altered dependency screen.** A PubMed search on
`BCOR altered sarcoma therapeutic vulnerability dependency` returned **zero** records. The management
literature (PMID 40652565) is explicit: treatment is **wide resection plus the Ewing protocol** — i.e.
**exactly the backbone this patient already received**, with no entity-specific agent.

**So the therapeutic consequence of the D4-BCOR branch being true is close to nil for systemic therapy
selection.** If the driver were confirmed BCOR-altered tomorrow, the standard treatment would be the Ewing
protocol — which has already been given, twice, with deep responses. The branch changes **prognosis**
(~75% vs 43% 5-yr OS) and **classification**, not **management**.

> **This is the answer to the candidate lead's own kill criterion**, which was: *"BCOR-altered biology
> offers no therapeutic node distinct from what the catalog already carries."*
> **It largely FIRES.** The one candidate node (SHH/vismodegib) is confounded by PTCH1, in the wrong
> tumour, at n=2. The Cyclin D1 link strengthens an existing node rather than adding one, and strengthens
> it in the compartment that is already handled. **The branch is prognostically informative and
> therapeutically quiet.**

## 4. Comparative cohort worth carrying

**PMID 40298239** (*Am J Surg Pathol* 2026) — "The Extensive Case Series of 21 CIC::DUX4, 18 BCOR::CCNB3
and 148 Ewing's Sarcomas From a Single Center." **Not read beyond the title this night** → `[VERIFY]`.
This is the kind of single-centre three-way comparison that could sharpen the `P(S_hi|D)` parameters Sim 13
had to widen for lack of data, and it should be the **first thing read** on the next night that touches the
driver posterior.

## 5. What I could not establish

- **Whether Cyclin D1 positivity in BCOR::CCNB3 reflects CCND1 pathway dependence or CCNB3
  cross-reactivity.** This gates FH-BCOR.1 entirely and could not be resolved from the review.
- **Whether BCOR contributes to SHH activation independently of PTCH1.** Gates FH-BCOR.2. The
  separating experiment is named above and is tractable in silico.
- **This patient's age and sex against the BCOR::CCNB3 demographic** (males under 20). Deliberately not
  assumed from the case record.
- **Anything from PMID 40298239 beyond its title.**
- **Whether BCOR-ITD sarcoma differs therapeutically from BCOR::CCNB3.** Not examined; a remaining gap
  inside this branch.

---

*2026-12-19. Research simulation only — not medical advice, not a diagnosis, not a testing or treatment
recommendation. Identifiers verified live against NCBI E-utilities 2026-12-19; `[VERIFY]` where only the
title was read.*
