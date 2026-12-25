# Sim 31 — FH-V.1 answered: *SLFN11* does predict alkylator sensitivity, more weakly than TOP1, and not for ifosfamide

**Night 10 · 2026-12-25 · `sims/31-slfn11-alkylator-nci60/`**

> Research simulation and hypothesis generation only. **Not medical advice, not a diagnosis, not
> a testing or treatment recommendation, and nothing here is about any individual's regimen**
> (`SCOPE.md`). Where the published VDC/IE protocol's agents appear, they appear as literature
> about a published protocol.

---

## Read these two bounds before any number

**B1 — NCI-60 contains no round-cell sarcoma line.** Sixty lines, nine lineages, **not one
sarcoma** of any kind. This run therefore **cannot** test lineage selectivity and does not try.
What it tests is FH-V.1 *as stated* — a gene–drug association. On the Directness ladder that is
**P3/P4** and it stays there whatever the numbers say.

**B2 — source correlation, disclosed before the run.** Night 1 recorded that this repo's whole
*SLFN11* spine descends from **one laboratory (Pommier) and one comparator disease (SCLC)**.
**CellMiner and NCI-60 are that laboratory's own resource.** This night is independent of the
prior nights on **data** and **method**; it is **not** independent on **source** from the
literature it is testing. Stated here, not discovered later.

---

## Headline

**`L-V4-FHV1` has been STALLED for seven consecutive nights and tonight it gets an answer — a
partial one, in three pieces.**

**1. The association is real.** Across the 21 directly-acting alkylating agents CellMiner's own
`AlkAg` annotation marks as FDA-approved or in clinical trials (platinums and prodrugs excluded),
**18/21 (86%) carry a positive Spearman rho with *SLFN11***, class median **+0.2954**, against a
pre-registered negative-control band of **[−0.1265, −0.1171]** (TUBB, HDAC). **K-31-B1, the
FH-V.1 kill, does not fire.** The positive control passed first and emphatically: **TOP1 median
rho +0.6027** (camptothecin +0.682, topotecan +0.672, SN-38 +0.659, irinotecan +0.614), with
vincristine correctly null at −0.074.

**Two of the three agents the register has named as PRISM-blocked for seven nights now have an
answer, and it is positive:** **melphalan +0.5942 (p = 5.6 × 10⁻⁷)** and **bendamustine +0.4283
(p = 1.1 × 10⁻³)**. **The third, carmustine, reads +0.2248 at p = 0.084 — not significant.**

**2. The transfer is weaker than the classes *SLFN11* is established for.** Class medians:
**TOP1 +0.6027 > platinum +0.5123 > TOP2 +0.3846 > AlkAg-direct +0.2954 ≫ TUBB −0.1265 ≈ HDAC
−0.1171.** `K-31-B2` does not fire — the alkylators are clearly above the negative band — but the
ordering is the finding. **FH-V.1's premise survives; its implicit promise, that the SLFN11 spine
transfers to the alkylators as strongly as to TOP1/PARP, does not.**

**3. The one agent the lane actually wants is the one that stays uninterpretable.
`K-31-A1` fires for ifosfamide.** Ifosfamide returns **rho +0.3449, p = 0.0132** — *the same
magnitude as the directly-acting class median*, which is exactly the condition the pre-registered
prodrug guard named. The consequence is applied, not noted: **ifosfamide's number is reported as
uninterpretable and the stall is NOT lifted for ifosfamide.**

The reason this is a principled application and not mere rule-following is **cyclophosphamide**:
the same oxazaphosphorine chemistry, the same hepatic CYP2B6/3A4 activation requirement, and it
reads **rho +0.0268, p = 0.858** — null, as a drug inert in a plate must be. **Two drugs with the
same activation requirement cannot differ by 0.32 in rho on the strength of their alkylation,
because neither alkylates in a plate.** Whatever ifosfamide's correlation is tracking, it is not
ifosfamide's alkylation. Night 4 used cyclophosphamide as this exact control in GDSC; it earns its
keep again here.

---

## Pre-registered criteria and what each returned

All fixed in the script docstring before first execution (`run_sim31.py`, lines 53–104).

| Criterion | Pre-registered statement | Outcome |
|---|---|---|
| **K-31-A0** positive control, **FIRST** | TOP1 class median rho > **+0.30** and above the TUBB/HDAC band, else everything downstream is "method uninformative" | **PASSES** — TOP1 **+0.6027** (n = 17), TOP2 +0.3846 (n = 26), TUBB **−0.1265** (n = 24), HDAC **−0.1171** (n = 15) |
| **K-31-A1** prodrug guard, **before the verdict** | cyclophosphamide/ifosfamide returning the directly-acting magnitude ⇒ both uninterpretable | **FIRES for ifosfamide** (+0.3449 vs class median +0.2954). **Cyclophosphamide +0.0268, p = 0.858 — correctly null** |
| **K-31-B1** the FH-V.1 kill | <half the agents positive **and** class median inside the negative band | **does NOT fire** — 18/21 positive (86%), median +0.2954, outside the band |
| **K-31-B2** the discrimination test | AlkAg at or below the negative band while TOP1 is high ⇒ the transfer fails | **does NOT fire** — but see the class ordering above; this is the result that needs reading, not the verdict word |
| **K-31-C1** platinum separation | the AlkAg verdict flips when platinums/prodrugs are put back ⇒ circular | **does NOT fire** — median moves only +0.2954 → +0.3201. Cisplatin **+0.5454** and carboplatin **+0.5123** are reported separately as pre-registered (oxaliplatin +0.0457, null) |
| **K-31-D1** source-correlation disclosure | mandatory annotation, not a kill | **recorded** in `sim31_verdict.json` so it travels with any quotation |

---

## The full directly-acting alkylator table

| Drug | CellMiner MOA | rho | p | n lines |
|---|---|---|---|---|
| Uracil mustard | A7\|AlkAg | **+0.6752** | 3.3 × 10⁻⁹ | 60 |
| Thiotepa | A7\|AlkAg | **+0.6573** | 1.2 × 10⁻⁸ | 60 |
| Chlorambucil | A7\|AlkAg | **+0.6561** | 1.3 × 10⁻⁸ | 60 |
| **Melphalan** | A7\|AlkAg | **+0.5942** | 5.6 × 10⁻⁷ | 60 |
| Pipobroman | A7\|AlkAg | +0.5148 | 2.6 × 10⁻⁵ | 60 |
| Melphalan (2nd entry) | A7\|AlkAg | +0.5103 | 6.9 × 10⁻⁵ | 55 |
| Mitomycin | A2\|AlkAg | +0.4463 | 3.5 × 10⁻⁴ | 60 |
| **Bendamustine HCl** | A2\|A6\|AlkAg | **+0.4283** | 1.1 × 10⁻³ | 55 |
| Mitomycin (2nd entry) | A2\|AlkAg | +0.3972 | 1.8 × 10⁻³ | 59 |
| Porfiromycin | A7\|AlkAg | +0.3804 | 2.7 × 10⁻³ | 60 |
| Nitrogen mustard HCl | A7\|AlkAg | +0.2954 | 0.022 | 60 |
| Procarbazine HCl | A7\|AlkAg | +0.2838 | 0.053 | 47 |
| Mechlorethamine | A7\|AlkAg | +0.2707 | 0.040 | 58 |
| Streptozocin | A7\|AlkAg | +0.2639 | 0.067 | 49 |
| **Carmustine** | A7\|AlkAg | **+0.2248** | **0.084** | 60 |
| Lomustine | A6\|AlkAg | +0.2120 | 0.107 | 59 |
| Dacarbazine | A7\|AlkAg | +0.1284 | 0.328 | 60 |
| Estramustine disodium phosphate | A7\|TUBB\|AlkAg | +0.0554 | 0.700 | 51 |
| Irofulven | Apo\|AlkAg\|RDI | −0.0258 | 0.847 | 58 |
| Estramustine | A7\|TUBB\|AlkAg | −0.0833 | 0.530 | 59 |
| Mitotane | A7\|Ho\|AlkAg\|anti-Ho\|CYP11A1 | −0.2320 | 0.121 | 46 |

No multiple-testing correction is applied across the 21 agents, and none was pre-registered.
Read the individual p-values accordingly; the class-level statistics are what the criteria turn on.

### A post-hoc pattern, labelled as post-hoc, and the forward hypothesis it becomes

The class is clearly **not homogeneous**, and the ordering is mechanistically suggestive: the top
of the table is **bifunctional DNA crosslinkers** (uracil mustard, thiotepa, chlorambucil,
melphalan, mitomycin, bendamustine) and the bottom is **nitrosoureas and monofunctional
methylating agents** (carmustine, lomustine, dacarbazine, streptozocin, procarbazine — all
non-significant). That fits *SLFN11*'s known function: it acts at stressed replication forks, and
interstrand crosslinks are the lesion class that most strongly blocks a fork, while
O⁶-methylguanine lesions run through MGMT and mismatch repair instead.

**This partition was NOT pre-registered. It is post-hoc and it has a counter-example inside it:
mechlorethamine is bifunctional and reads only +0.2707.** (It is also the most hydrolytically
unstable agent in the table, which is a plausible but unverified excuse and is recorded as an
excuse rather than an explanation.)

So it is registered as a **forward hypothesis with its falsifier**, not as a finding:

> **FH-N10.1** (`Mechanistic`, forward lane) — *SLFN11* sensitisation within the alkylating class
> tracks **interstrand-crosslinking capacity**, not alkylation per se, so bifunctional
> crosslinkers separate from monofunctional methylators. **Falsifier:** in an independent
> compound-activity resource, partition the alkylating agents by functionality *before* looking
> at the rhos; if monofunctional methylators show the same *SLFN11* association as bifunctional
> crosslinkers, or if MGMT status explains more of the variance than functionality does, the
> hypothesis is dead.

---

## What the stall now is, precisely

The register has carried `L-V4-FHV1` as **`STALLED` on PRISM Repurposing** (melphalan,
bendamustine, carmustine) for seven nights. That wording has to change.

| Agent | Night 9 state | Tonight |
|---|---|---|
| **Melphalan** | blocked behind PRISM | **answered: +0.5942, p = 5.6 × 10⁻⁷** |
| **Bendamustine** | blocked behind PRISM | **answered: +0.4283, p = 1.1 × 10⁻³** |
| **Carmustine** | blocked behind PRISM | **answered: +0.2248, p = 0.084 — no detectable association** |
| **Ifosfamide** | absent from GDSC entirely | **present in NCI-60, and uninterpretable there (prodrug guard fired)** |
| **Cyclophosphamide** | inert in a plate (night 4) | **confirmed inert in a second resource: +0.0268, p = 0.858** |

**Sources searched this run, named per ADR-0026:** CellMiner / NCI-60 (**searched, open, used** —
26,572 compounds × 60 lines, v2.16, 2026-10-28); **CTRP via the CTD2 Data Portal path
`ctd2-data.nci.nih.gov/Public/Broad/CTRPv2.0_2015_ctd2_ExpandedDataset/` (searched 2026-12-25 —
now serves a JavaScript single-page application, not a directory listing: a NAMED BLOCK, not an
absence)**; **PRISM Repurposing still behind `depmap.org`'s JS bot gate — seventh night**.
**Not searched: published PDX pharmacology for these agents** (a PubMed query, not a repository
one), **NCI-ALMANAC combination data**, **the GDSC successor releases**.

**What remains genuinely unresolved, and it is the part that matters most for this phenotype:**
no public cell-line resource can tell you whether *SLFN11* predicts **ifosfamide** sensitivity,
because no plate can activate ifosfamide. **That is not a search failure and it will not be fixed
by searching harder** — it needs a system with hepatic metabolism (PDX, GEMM, or a co-culture with
an activating compartment). Same category as night 8's finding that no CIC-DUX4 repressive-mark
chromatin data exists anywhere.

---

## S1 — the published protocol's other agents, as literature context

| Agent | MOA | rho with *SLFN11* | p |
|---|---|---|---|
| Etoposide | TOP2 | **+0.5001** | 4.7 × 10⁻⁵ |
| Doxorubicin HCl | TOP2 | +0.2164 | 0.097 |
| Vincristine sulfate | TUBB\|Tu-frag | −0.0736 | 0.583 |

Context about a published protocol in a 60-line panel with no sarcoma in it. **Not a statement
about any individual's treatment, not a prediction of response, and not a basis for any
sequencing or substitution decision** (`SCOPE.md` boundaries 1, 3 and 4).

## S2 — the correlation's dynamic range

*SLFN11* log₂(FPKM+1) across the 60 lines: min 0.000, Q1 0.057, median 0.910, Q3 2.041, max
3.900; **26/60 lines below 0.5.** The association rests on a genuinely bimodal distribution, not
on a narrow band — which is the opposite of the `TAP2` situation in Sim 29.

---

## What I could not establish

- **Nothing about round-cell sarcoma.** Bound B1. The panel contains no sarcoma line. Every
  number here is a pan-cancer gene–drug association and must be written as P3/P4.
- **Nothing about ifosfamide.** The prodrug guard fired, the consequence was applied, and the
  reason (cyclophosphamide's clean null on identical chemistry) makes the number harder to
  rescue, not easier.
- **Causality.** A Spearman correlation across 60 lines is not a causal claim. No *SLFN11*
  knockout, knockdown or restoration appears anywhere in this run.
- **Independence from the literature being tested.** Bound B2, structural, unremovable here.
- **What ifosfamide's +0.345 *is* tracking.** Candidate explanations — residual CYP expression in
  some NCI-60 lines, a proliferation-rate correlate, a screen-batch correlate — were **not
  tested**. The honest statement is "uninterpretable", not "artefactual by mechanism X".
- **Activity z scores are a summary.** They aggregate −log₁₀(GI50) across screens rather than a
  single clean dose–response, and compounds with multiple NSC entries (melphalan, mitomycin,
  topotecan, irinotecan, teniposide) appear more than once. Duplicate entries were **not**
  collapsed; they are visible in the tables, and they inflate neither the class median
  materially (melphalan's two entries read +0.594 and +0.510) nor any criterion's verdict.
- **No multiple-testing correction** across the 21 alkylators, and none was pre-registered.
- **Carmustine's null is a null, not an absence of effect** — p = 0.084 at n = 60 is
  underpowered for a rho of +0.22.

## Red-team pass

- **Disconfirm.** The strongest attack is that *SLFN11* correlates with **general drug
  sensitivity** and the alkylator signal is that, not alkylation. Three things cut against it:
  the TUBB and HDAC classes are **negative** (−0.127, −0.117) rather than merely weaker, so there
  is no global sensitivity term pulling everything positive; vincristine is flat; and
  cyclophosphamide, a drug that cannot act at all, reads +0.027. **However, this run did NOT
  residualise for per-line general sensitivity the way Sims 25/28/30 did for GDSC, and that is a
  real gap** — it is the single most valuable thing a second night on this question should add.
- **Alternative explanation.** *SLFN11* correlates with lineage (it is high in leukaemia and
  SCLC-like lines) and lineage correlates with chemosensitivity. Not controlled for here. With
  nine lineages and 60 lines there is not much power to control it.
- **Flip test.** Had K-31-B1 fired, FH-V.1 would have been killed and the §4 spine declared not
  to extend to the class this phenotype responded to. The script says so in advance. It did not
  fire — and the write-up's job then becomes resisting the overstatement, which is what K-31-B2
  and the class-median ordering are for.
- **Steer audit.** The handoff named "leave GDSC: CTRP, NCI-60, or published PDX pharmacology" as
  priority 4. NCI-60 was taken because it was reachable and CTRP was not. The choice of resource
  was not conditioned on the answer — the download preceded any analysis, and the positive
  control was evaluated first.
- **Premature-closure guard.** This is **one night**. `L-V4-FHV1` does not become a corroborated
  finding tonight; it becomes a row with an actual confidence instead of "no confidence
  assignable", on a sub-question (melphalan, bendamustine, the class) while staying blocked on
  the sub-question that matters most (ifosfamide).
