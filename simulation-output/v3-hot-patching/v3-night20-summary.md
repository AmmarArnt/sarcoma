# V3 — Hot Patching — Vector Summary, night 20 (2026-12-30, second run of the day)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation.** `SCOPE.md` is normative and overrides this file: the unit of analysis is a
> **disease phenotype, not a person**. Nothing here assesses any individual's regimen, gives a dose,
> instructs anyone to start / stop / delay / substitute / sequence a therapy, times anything to a person's
> treatment window, or serves as a second opinion.

**Lead:** `v3-lead`, Opus. **Branch:** `AmmarArnt/nightly-research-n20`, cut from `origin/main` at `02d84f8`.
**Previous V3 pass:** night 17 → `simulation-output/v3-hot-patching/v3-summary-v7.md` (994 lines, carries an
`INCOMPLETE` banner). **This file EXTENDS v7; it does not replace it and v7 is untouched.**
**Sim number for this lane: 52.** **V4 was NOT dispatched tonight — anything needing V4 is `UNEXAMINED`.**

**Written INCREMENTALLY** (mandate Output section): the header, scope banner, plan and pre-registered kill
criteria were written **before anything was run**, and each result is appended as it lands. A wrap-up signal
may stop this run at any moment and must not erase the reconciliation.

---

## 0. Scope banner — what this night covers and what it deliberately excludes

**Covers:** (1) live re-verification of the tazemetostat regulatory position (pre-registered for V3 by
night 19 §5 / §10.1); (2) the named-but-`UNEXAMINED` **WEE1** dependency from PMID 40760094, taken through
published literature and then as far as in-silico goes (**Sim 52**); (3) the regular V3 pass — four
specialists in parallel, reconciled — scoped to what is **new since night 17**; (4) the `MHC-I Upregulation
Candidates` trade-off section, as the mandate requires.

**Deliberately excludes:** re-running Sims 44/45/46/47/49; re-reading GSE60740 for the genes Sims 44/46/47/49
already read; re-deriving anything `v3-summary-v7.md` already holds; any V4-side measurement (not dispatched);
`archive.org` (thirteenth consecutive nil); night 19's 13 already-triaged scan items.

**Standing corrections carried into every section below** (cite `protocol-v5.md` / `leads-register.md`, not
this file): tazemetostat's FDA approval of NDA 211723, all three indications, **withdrawn effective
2026-06-22** and **openFDA lags the Federal Register** · **CDK4 is NOT driver-robust** (unmeasured on the CIC
branch) · **regional hyperthermia is setting-dependent** (positive phase-3 in localized neoadjuvant STS,
**negative** in advanced pretreated — never cite it without the setting) · **PRC2/EZH2 → *SLFN11* is KILLED
on the Ewing branch** (`L-V3-SLFN11`, 0.20) and `L-V3-PRC2dep` is killed as a dependency rationale · the
**V3 → V4 bridge is a TRADE-OFF, not a win** · on the D1 branch an EZH2 inhibitor may be **the wrong tool**
(`L-D1-MHCI-chromatin`, 0.55, with a **verified dead end** on its chromatin leg).

**Driver framing (binding):** the driver is **unresolved** and the top two hypotheses are **TIED** —
D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs overlapping (Sim 13). **D1 is not reported as
leading, and "not CIC-DUX4" is not written anywhere.** Fusion-contingent lines are live on ~0.36 of the
posterior (D1+D2) and silent on the rest.

---

## 1. MHC-I Upregulation Candidates — reported as a TRADE-OFF, not a win

**Nothing in this section moved tonight on measurement. It moved on FEASIBILITY and on one correction.**

### 1.0 The trade-off wording, carried verbatim in substance — it is the headline, not a caveat

**Raising *HLA-B* REMOVES A MISSING-SELF SIGNAL.** The *ULBP* cluster is **also PRC2-marked and also
rises** under EZH2i (*ULBP1* +0.71/+0.50, *ULBP2* +1.03, *ULBP3* +0.36/+1.18), **as does *HLA-E*, the
NKG2A brake** (+0.65 in RDES). **EZH2 inhibition does not "make the tumour visible" — it RE-ROUTES the
kill mechanism**, from NK missing-self toward CD8/NKG2D, while partly arming the NKG2A brake.
**Which arm dominates is UNKNOWN AND UNMEASURED: 0.70 that the DIRECTION of the trade-off is real, and NO
CONFIDENCE IS OFFERED ON THE NET.** [`protocol-v5.md` §5 item 3; `findings-ranking.md`; Sim 17 §4f]

⚠ **The qualifying data are Ewing / P1, not round-cell-family:** `L-V34-HLAB`'s cohort is **18 Ewing /
EWSR1::ETS lines** and its functional half rests on **two Ewing lines on one night** — one of which,
**`A673`, sits under a `PatientID` carrying five rows, four of them engineered isogenic derivatives**
(ADR-0033; and Sim 52 confirms **none of those four derivatives is in the CRISPR matrix**).

### 1.1 The branch problem — the lever on D1 may be a TRANSACTIVATOR, not chromatin

On the **D1 (CIC-DUX4) branch an EZH2 inhibitor may be the wrong tool**: class-I **promoters look
competent** there — *HLA-B* carries H3K4me3 in **0/3 primary tumours and 0/4 cell-line samples** as the
least-active gene, while *NLRC5*'s own promoter is **open in 7/7** — yet the module is transcriptionally
**low** (`L-D1-MHCI`, `L-D1-MHCI-chromatin`, **0.55**, `CORROBORATED` nights 6 and 9 and explicitly
**NOT promoted**). ⚠ **Its chromatin leg is a VERIFIED DEAD END on current public data and NO FURTHER
REPOSITORIES ARE LISTED FOR IT.** The **transactivator** leg is live and moved on night 17
(Sim 44 Arm D: ***NLRC5* +2.6050 leads the module, *TAP1* +1.6170, against *HLA-B* +0.0379 — FLAT**),
**contested 1–1 with Sim 34's `K-34-C1` and NOT retracting it** (ADR-0030: the two runs computed different
quantities). **Saturation is NOT excluded** — *HLA-B* starts at 10.30 on an array whose observed maximum is
14.63.

### 1.2 ⚠ The feasibility change, and it is a correction to night 17's own summary

Night 17's V3 summary compressed the p300/CBP arm — **`protocol-v4`'s PRIMARY MHC-I bridge** — to a flat
**F4**. **Re-verified live tonight (ClinicalTrials.gov v2 API, 2026-12-30 05:29–05:35 UTC), the substance
stands but the label and one sentence do not:**

| NCT | agent | `overallStatus` | `lastUpdatePostDate` | `whyStopped` | sarcoma condition? |
|---|---|---|---|---|---|
| `NCT06403436` | TT125-802 (n = 45, Ph 1) | **COMPLETED** | 2026-07-07 | **null** | **no** |
| `NCT04068597` | inobrodib, haematological | **RECRUITING** | **2026-12-28** (moved from 2026-06-19) | null | **no** |
| `NCT03568656` | CCS1477, solid tumours | **COMPLETED** | **2026-09-25** | null | **no** |
| `NCT05252416` | VELA / BLU-222 | **TERMINATED** | 2026-12-29 | **null** | no (one condition is "Carcinosarcoma") |

- ✅ **"Not F2" STANDS**, and **`whyStopped` is null on both completed studies → R0-for-sarcoma, NO
  negative biology implied** (ADR-0013). **No attrition class is assigned to `NCT05252416`** — the record
  gives no stop reason, keeping night 19's discipline.
- ⚠ **A BLANKET "F4" IS OVERSTATED.** By the feasibility layer's own definitions **inobrodib and
  pocenbrodib are F3, TT125-802 is F3–F4, and the tool compounds and degraders are F5.** Night 17's
  *specialist* file said this; **the lead summary compressed it.** Recorded as a correction to this lane's
  own work (ADR-0025), not as a new finding.
- ⚠ **"No open p300/CBP trial in any solid tumour" is NOT SUPPORTED: `NCT06785636` (pocenbrodib, prostate
  cancer) is RECRUITING**, with registry keywords including *"p300-CBP Transcription Factors"*.
- **New:** `NCT03568656`'s **results module was first posted 2026-09-25** — night 17 did not note that, and
  **its efficacy content is UNREAD.** Two new inobrodib studies, `NCT07772024` and `NCT07096778`, **both
  haematological.**
- ⚠⚠ **THE TRANSFER GAP THAT BOUNDS THE WHOLE ARM: all CIC-DUX4 evidence for this target used
  HAT-directed tools (iP300w is a HAT-domain inhibitor per PMID 40093518, not a bromodomain inhibitor as
  Sim 34 calls it), while inobrodib is a BROMODOMAIN inhibitor.** The clinical molecule and the
  preclinical tool hit **different domains of the same protein.**

### 1.3 What V3 can and cannot say about PRAME — asked directly, answered narrowly

**V3 is the place a PRESENTATION lever would come from, and tonight V3 has nothing new to offer it.**

- **What V3 CAN say.** PRAME is a **nuclear** antigen and therefore requires the **proteasome →
  immunoproteasome → TAP → HLA-I** chain. V3 owns exactly one measurement on that chain in a CIC-DUX4-
  labelled system: **Sim 44 Arm D**, where on fusion knockdown ***NLRC5* +2.6050, *TAP1* +1.6170,
  *PSMB9* +0.6167, *B2M* +0.5175, *HLA-A* +0.5640 — and *HLA-B* +0.0379, FLAT.** **So the transactivator
  and the transporter move while the heavy chain does not.** For a nuclear antigen that is the **worst**
  shape of result: the machinery upstream of loading responds, and **the molecule that must actually
  display the peptide does not.** ⚠ **Mandatory caveats every time: n = 4 vs 2, one lab, NO p-value,
  transcript only, expression profiling BY ARRAY, shRNA — a PERTURBATION, not a dependency screen; it does
  NOT close `L-D1-CRISPR-N0`; and SATURATION IS NOT EXCLUDED** (*HLA-B* starts at 10.30, array max 14.63).
  ⚠ **A tension left open and not reconciled: in TISSUE, *HLA-B* (−2.5253) and *NLRC5* (−1.9603) are
  suppressed TOGETHER; in the KNOCKDOWN they come APART.**
- **What V3 CANNOT say.** **Nothing about peptide presentation, surface HLA-I protein, immunopeptidome, or
  whether a PRAME peptide is presented by anything.** All of V3's class-I evidence is **transcript**.
  **No V3 lever has been shown to raise surface HLA-I in any CIC-DUX4-labelled system.**
- ⚠⚠ **AND THE ARITHMETIC WARNING HOLDS: PRAME and the IFN-axis deficit are NOT two facts.** PRAME is
  nuclear and needs proteasome → TAP → HLA-I; **the deficit IS that chain.** The branch with the antigen
  is the branch that cannot present it. **Do not count them twice.**
- ⚠ **V4 WAS NOT DISPATCHED TONIGHT. Every V4-side question here — surface HLA-I, NK-vs-CD8 net,
  `L-V4-IFN-INPUT`, whether PRAME is immunogenic in this disease — is `UNEXAMINED`, BY NAME, and not
  `UNTOUCHED`.** **PRAME's second night still needs to be a PRESENTATION night, and tonight was not it.**

### 1.4 ⚠⚠ The IFN lever above the transactivator was KILLED on the night it was generated — carried, not re-litigated

Night 17's `[FH-N17.1]` (*if the D1 lever is a transactivator, the druggable layer above it is
IFN-γ/JAK–STAT1*) **was killed by published literature the same night**: **PMID 37092726** — DUX4
**interacts with STAT1**, suppresses ISGs by decreasing bound STAT1 and Pol-II recruitment, requires the
**(L)LxxL(L) CTD motifs**, and verbatim *"the CIC-DUX4 fusion containing the DUX4 CTD in a sarcoma cell
line inhibit IFNγ induction of ISGs."* **So on the D1 branch BOTH candidate layers are compromised:
chromatin (promoters look competent — nothing for EZH2i to de-repress) AND IFN/transactivator (the driver
blocks the receiver).** Confidence **0.60**. The surviving form — **driver suppression is a PREREQUISITE
for, not an ALTERNATIVE to, an IFN lever on this branch** (PMID 41299516, mouse CIC::DUX4: fusion
inactivation **or** p300/CBP inhibition restores MHC-I, cold → hot) — ⚠ **points OPPOSITE to the human
in-silico `L-D1-CAUSAL` (0.25) and night 17 did not adjudicate. Neither did tonight.**

### 1.5 Candidate table — MHC-I levers, with tonight's status

| Lever | MHC-I rationale | Tier | Driver | **Alkylator lens** | F / R, live-verified 2026-12-30 |
|---|---|---|---|---|---|
| **p300/CBP inhibition** (inobrodib, pocenbrodib, TT125-802) | restores MHC-I in mouse CIC::DUX4, cold → hot (PMID 41299516) | `Preclinical-Animal` | **fusion-contingent** for the CIC evidence; the molecules are fusion-agnostic | ⚠ **HAZARD, competing signs, NOT nettable** (0.25) — see §4.2 | **F3 (inobrodib, pocenbrodib) / F3–F4 (TT125-802) / F5 (tools)**; **R0-for-sarcoma**, `whyStopped` null |
| **EZH2 inhibition** (valemetostat; tazemetostat **withdrawn**) | the original bridge; **re-routes rather than reveals** (§1.0) | `Mechanistic` for this tumour | fusion-agnostic, **CHECKED not assumed** | **PROTECT-direction, low confidence, carried from night 17**; the *SLFN11* rationale is **KILLED on the Ewing branch** | tazemetostat **F5-US / R4** (approval withdrawn 2026-06-22); **valemetostat F3 / R0 — 16 studies, NONE registering a sarcoma condition**; ⚠ class-level on-target myeloid concern (PMID 42599162, `Mechanistic`, `[VERIFY]`) |
| **Class-I HDAC inhibition** | raises class-I machinery in Ewing models | `Preclinical-Animal` | fusion-agnostic | ⚠ **DIRECTION-CONFLICTED, so the class is NOT `UNTOUCHED`**: romidepsin + IE **PROTECT** (0.40, Ewing mouse) vs HDACi **before** an alkylator-bearing pair **BLUNT** (0.30) | `NCT04308330` (vorinostat + VIT) **RECRUITING, lists Ewing sarcoma — F2** |
| **BET inhibition** | transcriptional, not a direct MHC-I lever | `Clinical-Trial` | fusion-agnostic | `UNEXAMINED` | `NCT05253131` (ZEN-3694) **F2, eligibility lists Ewing-like sarcoma** |
| Dietary (sulforaphane, butyrate) | **whether tumour exposure suffices is UNESTABLISHED — say so** | `Preclinical-Cell` | fusion-agnostic | `UNEXAMINED` | F1 as food; **not a therapeutic claim** |

⚠ **A registered trial is a REGISTRY FACT, never an access route for anyone. Eligibility is determined by
those trials' investigators and by no one else.**

---

## 2. Tazemetostat — live re-verification against the primary regulator record

**Pre-registered for V3 by night 19 §5 / §10.1. Perishable — nothing below was inherited; every read is new
this session and date-stamped.** Clock for all reads: **2026-12-30, 05:29–05:31 UTC.**

### 2.0 THE OUTCOME IN ONE LINE

> **UNCHANGED since night 15 on every leg, and two of night 15's named blocks are now CLOSED.** The US
> position is confirmed **verbatim from the primary record** (the sentence night 17 could not read behind
> HTTP 429 ×5), the EU position is confirmed **per designation, by reading each indication directly**, and
> **openFDA still lags — now by six months and counting, re-measured four days after night 15 measured it.**
> **Three new facts** were obtained that the repository did not carry. **Nothing in `L-TAZ-WITHDRAWAL-RECORD`
> needs correcting.** Confidence **0.98** for the US record (read verbatim), **0.95** for the EU record.

### 2.1 US — Federal Register, read in full this session

| Read | Result | Source + access |
|---|---|---|
| **Is there anything NEWER than FR 2026-12367?** | **No.** The query `conditions[term]=tazemetostat`, `order=newest`, returns **8 documents total**, and **doc 2026-12367 (2026-06-22) is the newest**. Nothing on tazemetostat has entered the Federal Register in the 6 months since. | `federalregister.gov/api/v1/documents.json`, HTTP 200, 2026-12-30T05:29:25Z |
| **Citation** | **91 FR 37120**, `start_page` **37120**, `end_page` **37121**, `volume` **91**, Issue **118** (Monday, June 22, 2026). Title: *"Epizyme, Inc.; Withdrawal of Approval of New Drug Application for TAZVERIK (Tazemetostat) Tablet, 200 Milligrams"*. | `…/api/v1/documents/2026-12367.json`, HTTP 200, 05:29:35Z |
| ⭐ **THE VERBATIM SENTENCE — night 17's named block is CLOSED** | Line 39 of the raw text: **`DATES: Approval is withdrawn as of June 22, 2026.`** Night 17 recorded *"the VERBATIM SENTENCE WAS NOT RE-READ — HTTP 429 ×5 — and is carried on 2026-12-27's authority."* **It is now read.** | `federalregister.gov/documents/full_text/text/2026/06/22/2026-12367.txt`, **HTTP 200, 5,708 bytes**, 05:29:38Z |
| **Reason** | *"the increased rate of second primary malignancies in the confirmatory trial"*, under **21 CFR 314.150(d)**, at the applicant's own request, expedited procedures waived. | same |
| ⚠ **What closes the off-label route** | verbatim: *"Distribution of Epizyme's TAZVERIK (tazemetostat) tablet, 200 mg, into interstate commerce **without an approved application is illegal** and subject to regulatory action."* **This is the sentence that makes withdrawal-of-APPROVAL different from withdrawal-of-MARKETING** — the distinction the mandate insists is not pedantry. | same |

**Three facts the repository did not carry, obtained this session:**

1. ⭐ **A SECOND NDA exists in the lineage, and the repository's "NDA 211723, all three indications" is right
   only because of an administrative merge.** Footnote 1, verbatim: the two follicular-lymphoma indications
   approved 2020-06-18 *"were approved under a **Type 9 NDA, 213400**… This NDA was **administratively closed
   at approval** and the indications and all regulatory requirements were **inherited by the parent NDA,
   211723**. TAZVERIK (tazemetostat) tablets were only marketed with these indications under NDA 211723."*
   **Practical consequence: a search on NDA 213400 finds a closed application and could be mis-read as a
   separate surviving approval. It is not one.**
2. **Two intermediate dates the chronology was missing:** FDA **met with Epizyme on 2026-04-16** to discuss
   voluntary withdrawal, and **requested the waiver in follow-up correspondence on 2026-04-20** — which sits
   between the 2026-03-06 notification and the 2026-04-30 request letter the repository already carries.
3. ⚠ **A METHOD TRAP, and it generalises: the Federal Register's own `effective_on` metadata field is
   `null` for this document.** The effective date exists **only in the `DATES:` prose line**. **A structured
   read of the FR API that trusts `effective_on` returns "no effective date" for a withdrawal that has one.**
   (The document was additionally *filed* 2026-06-18 08:45 and *published* 2026-06-22 — three dates in one
   record, of which only the `DATES:` line is the one that matters.)

### 2.2 ⚠ openFDA STILL LAGS — re-measured, and the lag is now ~6 months

**The method note is not stale; it is live.** Night 15 measured this on 2026-12-26. Re-measured **2026-12-30,
05:29:57Z**, all three endpoints HTTP 200 and parseable:

| openFDA endpoint | What it serves **today** | Night 15's read | Verdict |
|---|---|---|---|
| `drug/label.json` | `effective_time` **20260429**, **ALL THREE INDICATIONS still present** in `indications_and_usage` (epithelioid sarcoma + both FL indications) | effective 2026-04-29 label carrying both indications | **UNCHANGED — still wrong** |
| `drug/ndc.json` | NDC `72607-100`, `marketing_start_date` 20200123, **`marketing_end_date` 20290430** — forward-dated **to 2029** | forward-dated `marketing_end_date` 2029-04-30 | **UNCHANGED — still wrong** |
| `drug/drugsfda.json` (`NDA211723`) | product 001 **"Discontinued"**; **exactly 3 submissions, newest `SUPPL 5 / AP / 2024-08-13 / Labeling`** — i.e. **NO 2026 submission of ANY kind** | "Discontinued", no 2026 withdrawal submission | **UNCHANGED — still blind** |

> ⚠⚠ **An openFDA-only check on 2026-12-30 would conclude the last regulatory event was a LABELING SUPPLEMENT
> IN AUGUST 2024 and that the product is marketed until 2029.** The withdrawal is six months old and three
> independent openFDA endpoints still do not carry it. **For a withdrawal of approval, go to the Federal
> Register.** Confidence that this generalises beyond tazemetostat: **0.70** — it is now **two independent
> measurements four days apart on one drug**, which is a reproduced observation about *this* record and only
> `Mechanistic` support for a claim about openFDA as a whole. `Established` for the tazemetostat case itself.

### 2.3 EU — read per designation, not per summary

| Read | Result | Source + access |
|---|---|---|
| **Does an EU marketing authorisation exist?** | **NO, and there never has been one.** The EU Community Register's **authorised human medicines** list contains **zero** occurrences of "tazemetostat" or "TAZVERIK". | `ec.europa.eu/health/documents/community-register/html/reg_hum_act.htm`, HTTP 200, 1,215,289 B, 05:30Z |
| **`EU/3/18/2005`** | **STILL ACTIVE.** Read verbatim from the register's own record: `"inn":"Tazemetostat","indication":"Treatment of follicular lymphoma","company":"Ipsen Pharma","designation":"2018-03-21","mp":{}` — **`mp` empty, i.e. no medicinal product attached**, consistent with the absence of an MA. | `…/reg_od_act.htm`, HTTP 200, 604,541 B |
| **`EU/3/18/2004`** | **NON-ACTIVE** — `"indication":"Treatment of diffuse large B-cell lymphoma"`, Ipsen Pharma, designated 2018-03-21. | `…/reg_od_nact.htm`, HTTP 200, 309,268 B |
| **`EU/3/18/2006`** | **NON-ACTIVE** — `"indication":"Treatment of malignant mesothelioma"`, Ipsen Pharma, designated 2018-03-21. | same |
| ⭐ **Is any of the three for a sarcoma?** | **NO — and this session read the indication STRING of each of the three rather than inheriting the claim.** DLBCL, follicular lymphoma, malignant mesothelioma. **There was never an EU sarcoma designation to withdraw.** | same |

⚠ **A named block, and a new one (ADR-0026).** Night 15's removal **date** (2026-04-10) for `EU/3/18/2004` and
`EU/3/18/2006` **could NOT be re-read this session**: the withdrawn-designation page night 15 used,
`reg_od_withdr.htm`, now returns **HTTP 404 behind a 301 redirect**, and the variant `reg_od_na.htm` returned
**HTTP 429 — rate-limited, NOT empty.** The list that *did* answer (`reg_od_nact.htm`) carries the
designations but **not** a removal date. **So the FACT of removal is re-verified on a second page and the DATE
is not re-verified — it stands on night 15's authority.** **A 404 on a moved URL and a 429 are not nils**
(the PMID 33049208 lesson); the EMA's own surfaces were again **not read** (JavaScript-only medicine finder).
**Searched: `reg_hum_act.htm`, `reg_od_act.htm`, `reg_od_nact.htm`, and four URL variants for the withdrawn
list. NOT searched: the EMA website itself, the EU CTIS.**

### 2.4 SYMPHONY-1 — the cheap lookup, and it returns something the repository did not have

⭐ **The confirmatory trial whose safety signal ended the approval is STILL RUNNING.**

**`NCT04224493`**, `OrgStudyId` **`EZH-302`** — which matches the Federal Register notice's own identifier
exactly, so the registry record and the regulator record are the same study. Phase **3**.
**`overallStatus`: `ACTIVE_NOT_RECRUITING`** · `startDate` 2020-06-11 · **`primaryCompletionDate` 2027-02-13**
· **`completionDate` 2029-03-01** · `lastUpdatePostDate` **2026-10-05** · **`whyStopped`: absent/null — and
no stop reason is inferred** (ADR-0013; night 19's discipline on `NCT05252416`). Conditions: relapsed/
refractory follicular lymphoma only — **no sarcoma condition.**
*Read live: `clinicaltrials.gov/api/v2/studies/NCT04224493`, HTTP 200, 2026-12-30T05:31Z.*

⚠ **The reading that matters, and it is not the obvious one: the drug's APPROVAL is withdrawn while its
CONFIRMATORY TRIAL continues, follow-up projected to 2029.** The registry shows **no termination** — so
*"SYMPHONY-1 was stopped"* would be **false**, and **the second-primary-malignancy signal is a signal from an
ongoing study, not a final read-out.** `Clinical-Trial` tier for the trial's existence and status;
the SPM finding itself remains as the Federal Register states it and **no magnitude is quoted here, because
none was read** — `[VERIFY]` on any rate.

### 2.5 Consequence for V3, stated narrowly

**No feasibility band in this vector changes.** Tazemetostat was **never approved for any round-cell
sarcoma**, so every rationale for this tumour was always extrapolated, and the withdrawal closes the
off-label route rather than a licensed one. What the night adds is **confidence, not direction**: the one leg
that was carried on another session's authority (the verbatim sentence) is now first-hand, and the openFDA
lag is a **reproduced** observation rather than a single measurement.

⚠ **AND THE CLASS-LEVEL CONCERN IS THE PART THAT CONDITIONS V3, NOT THE MOLECULE.** **PMID 42599162** argues
the SYMPHONY-1 myeloid risk is **ON-TARGET EZH2 BIOLOGY** — a concern across **EZH2 inhibition as a class**,
not one molecule's problem. It is an argument in a **perspective article, not trial data → `Mechanistic`**,
and it was **not re-fetched this session** → carried, `[VERIFY]`. **It conditions the whole EZH2i line, which
is the line the MHC-I bridge was originally built on** — and §2.4 now gives it an awkward new fact to sit
beside: the trial generating the signal has three more years to run. **Valemetostat and any other EZH2i
inherit the class argument, not the withdrawal.**

### 2.6 ⚠ A DEFECT STILL LIVE IN FILES EVERY AGENT LOADS — recorded again, not fixed here

Night 17 recorded this as defect **D5** and it is **still true tonight**: the **retracted `2026-03-09` date**
and the **retracted `14–46%` FISH false-negative range** (correct: **14–43%**) are live in the
**`sarcoma-contract`** and **`sarcoma-vector-context`** skill files — **loaded by every agent in this
project, including all four of tonight's specialists.** I read both in this session and confirmed it.
**I cannot fix it: writes under `.claude/` are impossible from an unattended run** (ADR-0036), and skill
definitions are the one category that still requires staging through `handoff/pending-claude-dir-*/`.
✅ **No longer true as of 2027-01-01 (ADR-0041): skill content lives in `skill-mandates/` and a night edits
it directly; both corrections are live there, and the staging directories were deleted the same afternoon.**
**Every specialist tonight was briefed with the correction explicitly in its prompt** as the only available
mitigation. **This is a standing, repeating defect in the project's most-loaded files and it has now survived
three nights.** → see `RELAY TO ORCHESTRATOR` in §11.

---

## 3. WEE1 — the named `UNEXAMINED` dependency. Plan and PRE-REGISTERED kill criteria

**Written before any data were read.** Source pointer: **PMID 40760094** — CIC::DUX4 → *POLE* direct, and
CIC::DUX4 → *CCNE1* up → G1/S compromise → dependence on the G2/M checkpoint kinase **WEE1**.
**Status on arrival: `UNEXAMINED`, not supported, and driver-contingent** (live on ~0.36 D1+D2).

### 3.0 The phenotype lens FIRST, before mechanism

`CASE-BASELINE.md` §2: **>95% necrosis to first-line VDC/IE** and **complete radiographic response of
relapsed lung nodules to four cycles of ifosfamide**. A **G2/M checkpoint inhibitor in an alkylator-responsive
tumour is a BLUNT / PROTECT question before it is a mechanism question.** The published WEE1i × DNA-damaging
agent literature is read in **both** directions — potentiation, antagonism/sequence-dependence, and
overlapping documented toxicity — and evidence **in this tumour class** is kept separate from evidence in
**cancer broadly**. *(Result appended below.)*

### 3.1 Pre-registered criteria for Sim 52 (declared here before the script was written)

| ID | Criterion | What it would KILL | The defect it is written for (ADR-0034) |
|---|---|---|---|
| `K-52-A1` | **WEE1 is not a selective dependency** in the DepMap 24Q4 CRISPR matrix on the Ewing branch — i.e. the branch median gene effect is **not** below the pan-cancer median by a pre-declared margin | the "WEE1 is a dependency here" arm, as an **Ewing-proxy P1** claim only | a dependency asserted from a mechanism paper without the screen; **and** the standing defect that **the CIC branch has `n = 0` CRISPR** (ADR-0031), so this criterion *cannot* speak for the CIC branch and says so in advance |
| `K-52-B1` | **No WEE1 inhibitor is screened against any round-cell line** in GDSC1/GDSC2 — or `n_both` is below the adequacy bar — in which case the drug-response arm is **UNSUPPORTED by absence of assay**, not negative | the drug-response arm's ability to say anything | the night-16 `L-V2-GDSC2-FERROPTOSIS-BLOCK` defect: a resource gap reported as a null |
| `K-52-C1` | **`CCNE1` level does not track WEE1-inhibitor sensitivity** pan-cancer (and within round-cell lines), at the pre-declared estimator and adequacy n | the *mechanistic bridge* PMID 40760094 proposes — CCNE1-high ⇒ WEE1-dependent | the `POLE`-high ⇒ resistant defect (`K-49-D1`): a plausible biomarker bridge asserted without the correlation |
| `K-52-D1` | **WEE1 / PKMYT1 / CDK1 / CCNE1 do NOT move on fusion knockdown** in `GSE248116` (RNA-seq) and `GSE60740`/`IB120` (array) — i.e. the axis is **not** a fusion read-out | the *driver-contingency* claim in the direction that would make WEE1 an **independent** throttle | the `CCND2` (night 18) and `POLE` (night 19) defect, now a **pattern to expect**: an attractive "independent" branch elevation collapsing to a downstream read-out at a second knockdown provider |
| `K-52-E0` | **Adequacy gate, evaluated FIRST** (`protocol-v5.md` §6.1): each of A/B/C/D has a reachable bar and a failable one — stated per arm before the run | any arm whose gate is unreachable or too easy reports at **near-zero confidence**, not as a clean result | Sim 35's positive-control gate, failed on a bar unreachable by construction; and `K-46-B1` clause (b) / `K-19-A`, too easy to clear |

**Declared in the script before the run (ADR-0030):** estimator (every aggregation and contrast statistic by
name, over what grouping), every threshold with its calibration anchor, the assay detection floor and what is
done at or below it, and the pseudocount as part of the contrast statistic.
**Declared cohort provenance (ADR-0029/0031/0032/0033):** `n_lines` **and** `n_patients`, the labelling
resource by name, engineered-derivative rows flagged, the assay that measured each cohort, and `n_both` for
every cross-assay sentence.

### 3.2 How the V1 lane's concurrent `CCNE1` result would change this call

The V1 lane is, in parallel, taking **`CCNE1` to a second knockdown provider**; the expected answer is
**"read-out"**. **Declared in advance, before their result is known:**

| V1's `CCNE1` outcome | What it does to the WEE1 arm |
|---|---|
| **`CCNE1` FALLS on fusion knockdown** (the expected answer — it is a fusion read-out) | The WEE1 dependence PMID 40760094 describes is **driver-contingent BY CONSTRUCTION**: its proximate cause (CCNE1-driven G1/S compromise) exists only where the fusion does. **Live on ~0.36 D1+D2, silent on ~0.64.** It does **not** kill the arm — it bounds it to the branch — and it makes the *fusion-agnostic* version of the arm (WEE1 dependence via some other replication-stress source) a **separate, still-`UNEXAMINED` question.** |
| **`CCNE1` does NOT fall** (the falsifier) | The branch elevation is **not** explained as a fusion read-out, so the CCNE1→WEE1 axis becomes a candidate **fusion-agnostic** throttle — which would raise the arm's reach across the posterior, while leaving `K-52-C1` (does CCNE1 actually track WEE1i sensitivity?) as the thing that still has to hold. **This is the outcome that would make WEE1 more interesting, not less.** |
| **`CCNE1` moves in the opposite direction, or the arm is void** (e.g. a sample-level read shows the series cannot answer it — the `GSE279467` lesson, ADR-0038) | The bridge is **UNEXAMINED on that leg**, not refuted; my own `K-52-D1` becomes the only read and is reported as one provider, not two. |

**Not waiting on it.** If it arrives before I finish it is folded in; if not, its arrival is recorded as too
late and this table stands as the pre-declared conditional.

### 3.2a ⭐ IT ARRIVED IN TIME, and it is NONE of my three pre-declared rows cleanly — recorded as a MISS

**V1's Sim 54 verdict: *CCNE1* is "fusion-DEPENDENT but not fusion-SUFFICIENT" — V1's own wording, which I
adopt, is "a context-dependent downstream node, reached by more than one route."**
⚠ **My §3.2 table offered three outcomes and the answer is a FOURTH. I am recording that as a
mis-specified pre-registration rather than forcing the result into the nearest row** — exactly the
ADR-0034 discipline I applied to my own criteria. The knockdown leg is closest to my **first** row
(driver-contingent), but **the gain-of-function leg says the fusion ALONE does not install the
*CCNE1*-high state**, so **"driver-contingent BY CONSTRUCTION" is TOO STRONG** and I withdraw that phrasing.

| V1 criterion | Result | What it does to my WEE1 arm |
|---|---|---|
| **`K-54-C1`** | ⚠⚠ ***CCNE1*'s fall does NOT exceed the 20-gene replication-panel median** — beyond −0.5 in **1 of 4** contrasts, where *POLE* was **4 of 4** on the identical test, robust to three panel definitions. **On knockdown, *CCNE1* is NOT separable from the generic proliferation programme.** | ⭐⭐ **This is the exact test my own `[FH-N20.1]` falsifier (d) names, run on *CCNE1* instead of *WEE1*, and *CCNE1* FAILED it.** **So my §6.1 red-team hole is now a measured concern, not a hypothetical one — and *WEE1* HAS NOT HAD THIS TEST.** ⚠ **One thing partly answers it: the generic-programme explanation predicts *WEE1* should FALL with the panel, and it RISES AGAINST it — so the objection in its simplest form predicts the WRONG SIGN.** But a **growth-ARREST** response (as distinct from a proliferation *programme*) could still raise *WEE1*, **and that version I cannot exclude.** |
| **`K-54-A1`/`A2`** | On `GSE295624`, ectopic CIC::DUX4 / CIC::NUTM1 moves *ETV4*/*ETV5*/*SPRY4*/*DUSP6*/*ETV1* by **+3.6 to +10 log2** but ***CCNE1* only +0.57 / +0.54**, *CCND2* +0.04, *POLE* +0.92 / +1.03, ***WEE1* +0.07 / +0.47**, and **0 of 20 replication genes past 0.27**. V1's pre-declared ceiling probe puts *CCNE1* at the **30th percentile of expressed genes in empty-vector 293T (29.6 CPM)**, so **V1 scores the CEILING as EXCLUDED.** | ⭐ **This partly DISCHARGES my Arm E caveat and I am revising my own number upward against my prior framing** (§3.3.5a). V1's *WEE1* figures **reproduce mine exactly** (+0.07 / +0.47), and V1's **column mapping, read from GEO's `Library name:` field, AGREES with the mapping my positive-control gate INFERRED** — an independent confirmation of a mapping the SOFT file does not state. |
| **`K-54-B1`** | The ***CCNE1* promoter (TSS ± 2 kb) IS DUX4-occupied** in CDS1 and CDS2, **4 of 4 replicates, 2.35–4.22× matched Input** — but **the WEAKEST of the loci tested**; *POLE* is strongest (17.7–64.2×), *ETV4*/*ETV5*/*DUSP6* 5.5–10.8×. | Direct occupancy exists, so the link is real; its **weakness relative to *POLE*** is consistent with *CCNE1* being a **secondary** node. ⭐ **And it is the template for my `[FH-N20.2]`** — the same resource, the same method, applied to the *WEE1* locus. **I am not duplicating `K-54-B1`.** |

**V1's and my own shared cautions on the gain-of-function leg, carried:** **one embryonic-kidney line,
48 h, `n_patients` = 1 — a single NON-PERMISSIVE context**, and **a transcriptome-percentile probe is an
INDIRECT measure of a gene-specific ceiling.**

### 3.2b ⚠⚠ PMID 38703529 — cyclin E1 PROTEIN, in TISSUE, in the stratum the index phenotype actually sits in

**Relayed by V1, abstract verified live by the orchestrator.** *Ann Diagn Pathol* 2024;72:152320. Cyclin E1
IHC on **3-mm tissue microarrays of 40 small round cell tumours** classified by **EWSR1 and CIC
break-apart FISH**: cyclin E1 **high in 80% of CIC-rearranged (n = 5)**, **61.5% of unclassified
EWSR1−/CIC− (n = 13)**, **4.5% of Ewing (n = 22)**, **p < 0.001**; **no significant survival correlation.**

⭐ **Why this is the most consequential item relayed to me all night: the "unclassified EWSR1−/CIC−" bin IS
the index phenotype's bin** — the ~5% genomically-uncharacterized subgroup this whole repository is about.
**There are very few data of any kind in that stratum, and this is protein, in tissue.** If cyclin E1-high
extends there, then **the proximate cause the WEE1 papers name (cyclin-E1-high G1/S compromise) may exist
OUTSIDE the fusion-positive branch**, which would widen the WEE1 arm's reach **beyond the ~0.36 D1+D2
contingency** — the one thing that could have changed its ranking.

> ⚠⚠ **AND IT DOES NOT REVIVE THE BRIDGE. Here is how the two sit together, stated so the datum cannot be
> read as a rescue.**
>
> **`K-52-C1` stands between this and any WEE1 inference.** My own arm found that ***CCNE1* LEVEL does not
> track WEE1-inhibitor sensitivity anywhere** — rho +0.024 / −0.107 / −0.055, `n_both` 615–699, nothing
> clearing |rho| ≥ 0.20. **So PMID 38703529 widens the reach of a biomarker that my own night showed does
> not work.** The honest composition is: **more tumours in this family may be cyclin E1-high, and being
> cyclin E1-high still does not predict a WEE1-inhibitor response.** **A wider null is still a null.**
>
> **What it DOES change, narrowly and worth keeping:** it makes the *mechanistic* story
> (**cyclin-E1-high → G1/S compromise → G2/M reliance**) **less fusion-restricted than the WEE1 literature
> assumes** — i.e. if a WEE1 dependence exists, it may not be a CIC-branch-only dependence.
> **That is a hypothesis about REACH, not about EFFICACY**, and it is `[VERIFY]`.
>
> **Limits carried with it, every time:** **single centre · TMA (not whole sections) · n = 13 in the
> stratum that matters · ABSTRACT-LEVEL ONLY** · ⚠ **"unclassified" is defined by FISH ALONE, and CIC
> break-apart FISH runs 14–43% false-negative, so some of those 13 may be CRYPTIC CIC** — V1's worst-case
> arithmetic still leaves roughly a third of true fusion-negatives high · ⚠ **it is a HETEROGENEOUS BIN
> (BCOR-altered and other entities not excluded)** · and ⚠ **expression is not dependency.**
> ⚠ **Note also the direction-of-evidence tension this resolves rather than creates:** my Arm D says
> *CCNE1* **transcript falls on fusion knockdown** (fusion-dependent) while this says cyclin E1 **protein
> is high in 61.5% of fusion-NEGATIVE cases.** **If both hold, cyclin E1-high is reached by at least two
> routes** — which is precisely V1's "reached by more than one route", arrived at from protein in tissue
> rather than transcript in lines. **Two lanes, two data types, one conclusion.**

### 3.3 Result — `sims/52-wee1-g2m-checkpoint-branch-provenance/`

**Full numbers, estimators and limitations: `sims/52-*/RESULTS.md`.** Verdicts: `K-52-A1` **FIRES** ·
`K-52-B1` **does not fire** · `K-52-C1` **FIRES** · `K-52-D1` **FIRES on *WEE1* and not on the rest of the
axis** · `K-52-E1` **FIRES**. Adequacy gate `K-52-G0` evaluated first: all five arms pass.

#### 3.3.0 ⚠⚠ THE PREMISE OF THIS TASK WAS WRONG IN BOTH DIRECTIONS — and three agents found it independently

> **(a) WEE1 was NOT `UNEXAMINED` by this repository.** `v7/synthetic-lethality.md` line 172 already
> carried *"WEE1 vulnerability in CIC-DUX4 sarcoma models (PMID 35315355)"*, and `v6/synthetic-lethality.md`
> (night 14) already reported **WEE1 Ewing mean −2.581 and "not enriched" at −0.13.** Night 19 §10.3, my
> own dispatch and **`CASE-BASELINE.md` §1** all call WEE1 *"a NAMED, UNEXAMINED dependency"* on which
> *"no vector has examined it."* **V3 had examined it, twice.** Found independently by the
> Synthetic-Lethality specialist, the Epigenetic specialist **and** my own grep of the v6/v7 files.
> **The correct status is `EXAMINED` by this repository and MIS-RECORDED as `UNEXAMINED`** — which is a
> *worse* error than the reverse, because it spends a mandatory lane re-opening a closed question.
>
> **(b) PMID 40760094 SHOWS NOTHING EXPERIMENTAL ON WEE1.** It is a *POLE* paper; every experiment in it
> is POLE-directed (ChIP-seq, reporter, siPOLE, comet assay, p21 senescence, xenograft). The WEE1 sentence
> is **a background citation to other people's work.** The primary sources are **PMID 31329165**
> (*J Clin Invest* 2019;129(8):3401, doi `10.1172/JCI126366` — *ETV4* and *CCNE1* rise via direct
> neomorphic effects of CIC-DUX4; dependence on the CCNE–CDK2 complex) and **PMID 35315355**
> (*JCI Insight* 2022;7(6):e152293, doi `10.1172/jci.insight.152293` — *"WEE1 kinase is a therapeutic
> vulnerability in CIC-DUX4 undifferentiated sarcoma"*; integrative transcriptional + kinase-activity
> screen in patient-derived specimens; genetic or pharmacologic WEE1 inhibition in vitro and in vivo gave
> rapid DNA-damage-associated apoptosis, xenograft response **7/8 and 6/6 mice**, **2 patient-derived
> lines**, **adavosertib MONOTHERAPY only**). **Cite those two. Never 40760094 for the dependency.**
> **An ADR-0038 defect found OUTWARD:** every identifier resolves and every citation points where its
> author meant — what was wrong was a *downstream restatement* promoting a background citation to a
> primary result. **A grep cannot find it.**
>
> **(c) ⚠⚠ AND THE CORRECTION CUTS AGAINST THE LEAD — this is the half to keep.** PMID 35315355's own
> opening sentence characterises CIC-DUX4 as *"an aggressive and **chemotherapy-insensitive** subset of
> undifferentiated sarcomas."* **`CASE-BASELINE.md` §5a is explicit that evidence conditioned on the
> chemo-RESISTANT CIC phenotype is CONTRADICTED by the index phenotype and must be DOWN-WEIGHTED
> SHARPLY.** So the WEE1 vulnerability carries **TWO independent discounts, not one**: the **~0.36 D1+D2
> driver contingency** *and* **a Directness discount for having been characterised in the opposite
> phenotype to this one.** **The vulnerability was found in the tumour this one is not behaving like.**
>
> **(d) Source correlation the register's independence table cannot see.** PMIDs **31329165, 35315355 and
> 40760094 share one senior author and laboratory (Okimoto, UCSF)** and, per their author lists, **the
> same patient-derived model source (Kondo, NCC Tokyo). They are NOT three independent providers.**
> ⚠ **And I apply that against my own best provenance result below** (§3.3.5).

#### 3.3.1 `K-52-A1` **FIRES** — WEE1 is a PAN-ESSENTIAL, not a selective dependency (Ewing-proxy P1)

**The 27 Ewing-subtype lines in the DepMap 24Q4 CRISPR (Chronos) matrix** — `n_lines` 27, `n_patients`
**26**. **The CIC-DUX4 branch has `n = 0` in that matrix, re-verified this session by enumerating all
1,178 lines, declared before the arm was read** — so **Arm A cannot speak for the CIC branch at all.**

**WEE1: median Ewing −2.5664 vs pan-cancer −2.4852, selectivity −0.0813 against a −0.20 bar, at the
42.78th pan-cancer percentile, 27/27 lines dependent at ≤ −0.5.**

> **Read it the right way round: *"WEE1 is a dependency in 27 of 27 Ewing lines"* is TRUE and
> UNINFORMATIVE.** WEE1 is essential almost everywhere; Ewing lines are an unremarkable member of that
> population. The selectivity contrast is what matters and it does not clear the bar.

Two by-products: ***CCNE1* is NOT a dependency anywhere — 0 of 27, median −0.1252, 58th percentile**, so
*"the fusion raises CCNE1"* (true, §3.3.3) and *"the cells therefore depend on CCNE1"* are different
claims and the screen supports only the first. And ***PKMYT1* runs the OTHER WAY — +0.2488, 74th
percentile: Ewing lines are LESS PKMYT1-dependent than pan-cancer**, which matters because PKMYT1 is the
documented route to acquired adavosertib resistance (PMID 31594837, abstract-level `[VERIFY]`).

⚠ **`K-52-A1` EARNS NO INDEPENDENT NIGHT, and I am scoring it strictly against my own interest.**
Night 14 already computed WEE1's Ewing **mean** as −2.581 and already found it unenriched at −0.13, on
**the same DepMap matrix**. Mine is a **`median`/selectivity** recomputation of the same resource reaching
the same answer. Method differs; **data, assumption and direction do not.** Per night 19's own precedent
that **a reproduction gate earns no night**, the honest entry is **`NO — same run (estimator change only)`.**
What it buys is **provenance, not evidence.**

#### 3.3.2 `K-52-A1-bis` — a DIRECT CROSS-ASSAY CONTRADICTION on one named line, NOT reconciled

**PMID 35315355 reports WEE1 knockdown did NOT reduce viability of A673 (Ewing) or RH41 (alveolar RMS).**
This matrix scores **`ACH-000052` / A-673 at WEE1 −2.5754**, strongly dependent. Ewing branch range
**−3.5201 to −1.5163, 0 of 27 lines above the −0.5 bar — no Ewing line in this matrix looks
WEE1-independent.**

**ADR-0030 governs and nothing is retracted:** a **CRISPR (Chronos) gene effect** and a **short-term
siRNA/shRNA viability assay** are **different quantities** and neither may be called wrong until they are
shown to have computed the same thing. **They have not been.**

⚠⚠ **But note which way the asymmetry points, because it is the OPPOSITE of this project's habit: the
Ewing-proxy substitution FAILS here on its own terms.** The published experiment has the **CIC lines
responding and the Ewing line insensitive** — so for once **the CIC branch carries the better evidence and
the P1 proxy carries the worse.** ADR-0029's *"fusion-agnostic is CHECKED, not assumed"* is **checked here
and it does not hold.** ⚠ And `ACH-000052`/A-673 is **one of five rows under `PatientID` `PT-IAac7b`**,
four of them engineered isogenic STAG2 derivatives, **none of which is in the CRISPR matrix** (also found:
`PT-NX1XUV` = CHLA-9 + CHLA-10, `PT-wGDMGe` = SK-N-MC + MC-IXC). **51 Ewing lines, 45 patients.**

#### 3.3.3 `K-52-B1` does NOT fire · `K-52-C1` **FIRES** — the assay exists; the BIOMARKER does not

**The assay is better covered than expected and this is NOT a resource gap** (unlike night 16/19's
ferroptosis block): **GDSC1 "Wee1 Inhibitor" (`WEE1, CHEK1`, 843 lines, 22 Ewing)**, **GDSC2 "MK-1775"
(adavosertib; `WEE1, PLK1`, 967 lines, 23 Ewing)**, **GDSC2 "Wee1 Inhibitor" (957 lines, 23 Ewing)** —
max round-cell `n` = **23** against the T5 bar of 8. ⚠ **Both compounds carry MULTI-TARGET annotations;
neither is a clean WEE1 probe**, which bounds every number here. ⚠ **The CIC branch is `n_lines = 1` and
that one line is the CONTESTED one** — the three NCC lines are **not in GDSC1 or GDSC2**, so **no
CIC-branch drug-response claim is made.**

> **`K-52-C1` FIRES: *CCNE1* expression does NOT predict WEE1-inhibitor sensitivity anywhere.**
> Spearman rho( log2(TPM+1), `LN_IC50` ): **+0.0238** (GDSC1, `n_both` 615, p 0.556) · **−0.1071**
> (GDSC2 MK-1775, `n_both` 699, p 0.0046) · **−0.0552** (GDSC2 Wee1 Inh, `n_both` 691, p 0.147).
> **No test clears |rho| ≥ 0.20 with p < 0.05 at `n_both` ≥ 100.** The largest effect, −0.107, is
> significant at n = 699 and **biologically negligible** — the same shape as `K-49-D1`'s *POLE* null.
> **This kills the BIOMARKER half of PMID 35315355's model, not the mechanism half:** that paper's own
> finding that ***CCNE1* knockdown REDUCED** WEE1i sensitivity says *CCNE1* is **required**; my result
> says its **LEVEL does not GRADE** sensitivity. Different claims. **Confidence 0.90**, conditioned on two
> multi-target compounds and one expression resource.

⚠⚠ **The only gene clearing the bar is `TP53` — and it MUST NOT be read as p53 status.** rho **−0.2213**,
p **3.3 × 10⁻⁹** with MK-1775: higher *TP53* **mRNA** → **more** sensitive, the *opposite* of the textbook
"p53-deficient cells depend on WEE1" story. **But mRNA abundance is not p53 function — missense-mutant
p53 is frequently stabilised and highly expressed.** **Uninterpretable as p53 status**, reported only so
nobody later mistakes it for support either way. ***TP53* mutation status was NOT joined** — the single
cheapest extension available, and **it bites a live V2 row: night 19's HSP90/ACSL4/Nrf2-HO-1 call is
`BLUNT`-capable *where TP53 is null*, and V2 named TP53 status in this class as something it could not
establish.** Two lanes are now blocked on the same unmeasured variable.

Branch-restricted `LN_IC50`, reported and not tested: Ewing median **1.3297** vs pan **1.8406** (GDSC1
Wee1 Inh), **0.5712** vs **0.4476** (MK-1775), **1.6011** vs **1.8238** (GDSC2 Wee1 Inh). ⚠ **The
direction is INCONSISTENT across the two compounds — no Ewing sensitivity claim is made.**

#### 3.3.4 ⭐⭐ `K-52-D1` — THE NIGHT'S REAL RESULT. *CCNE1* is a read-out; *WEE1* is not, and it moves the OTHER WAY

**Positive-control sub-gate evaluated BEFORE the axis and it PASSES**: *ETV4* **4/4** (median −1.4155),
*ETV5* **4/4** (−1.5304), *SPRY4* 2/4, and ⚠ ***DUSP6* goes UP in CDS1 and DOWN in CDS2** — reported as it
came out, and **the bar was not lowered to accommodate it.**

| gene | GSE248116, median of 4 contrasts (2 lines) | contrasts beyond ±1.00 | `IB120` array (independent provider) |
|---|---|---|---|
| ***WEE1*** | ⭐ **+0.9090 — UP in 4 of 4** | 1 / 4 | ⭐ **+0.9143 — UP** |
| *PKMYT1* | **−1.6633** | **4 / 4** | **−1.2851** |
| *CDK1* | **−2.1159** | **4 / 4** | **−3.6533** |
| ***CCNE1*** | **−1.4988** | **4 / 4** | **−2.6178** |
| *CCNE2* | **−1.7453** | **4 / 4** | **−3.9683** |
| *CDC25A* | **−1.6014** | **4 / 4** | **−1.4255** |
| *CDC25C* | **−1.7395** | **4 / 4** | **−2.1357** |
| *CDK2* | −0.9042 | 0 / 4 | −1.1685 |
| *CHEK1* | −0.5597 | 0 / 4 | +0.2141 |
| *ATR* | −0.0130 | 0 / 4 | +0.6044 |
| *CDC25B* | +0.1982 (inconsistent) | 0 / 4 | −1.9538 |

⭐ **The four positive controls reproduce Sim 44's figures EXACTLY to four decimals** (*ETV4* −3.9652,
*ETV5* −2.5704, *SPRY4* −2.7973, *DUSP6* −1.3808). **That is a reproduction gate and it earns NO night** —
what it buys is that the new genes were computed with the same estimator, so the disagreements are about
the data, not the arithmetic.

> ⭐⭐ ***CCNE1* IS A FUSION READ-OUT — 4/4 contrasts plus `IB120`, on two platforms. This is exactly what
> the V1 lane predicted in advance, and it is now confirmed from my side too.** So is the whole execution
> module: *CDK1*, *CCNE2*, *CDC25A*, *CDC25C*, *PKMYT1* all fall 4/4 **and** in `IB120`. **This is the
> THIRD time a second knockdown provider has converted an attractive branch elevation into a downstream
> read-out** — after `CCND2` (night 18) and *POLE* (night 19). **A pattern to EXPECT. Scored as
> confirmation of a known mechanism, not as a discovery.**
>
> ⚠⚠ **BUT *WEE1* ITSELF IS NOT A READ-OUT AND IT MOVES IN THE OPPOSITE DIRECTION.** *WEE1* **rises** on
> fusion knockdown in **4 of 4 contrasts in GSE248116 (+0.7586 to +1.0380, median +0.9090)** and in
> **`IB120` (+0.9143)** — **three cell lines, two platforms (RNA-Seq and array), two providers, two
> medians agreeing to 0.0053.** By the pre-declared ±1.00 bar this is **sub-threshold, so `K-52-D1`
> FIRES on *WEE1*** — **and the bar was NOT lowered to turn it into a positive. The CONSISTENCY is the
> finding; the MAGNITUDE is not.**
>
> **The mechanistic consequence, and it is the useful one: the fusion SUPPRESSES *WEE1* transcript while
> RAISING its substrate load (*CCNE1*, *CDK1*, *CDC25A/C*).** A cell with high cyclin-E-driven replication
> stress and *less* WEE1 is running its G2/M brake near its limit — **the state in which removing the
> remaining brake would matter most.** So the transcript direction, far from refuting PMID 35315355, is
> **consistent with** a WEE1 dependence, reached from data that paper did not use.
> **Confidence that the DIRECTION is real: 0.80** (three lines, two platforms, two providers; **no p-value
> anywhere**). **Confidence that it establishes a WEE1 DEPENDENCE: 0.15** — transcript abundance is not
> kinase activity, is not a dependency, and **no viability was measured in either arm.**

#### 3.3.5 `K-52-E1` **FIRES** — and its informational content is near zero, as pre-declared

**`GSE295624`** (the orchestrator's relay), 293T, 3 × EV / 3 × CIC::NUTM1 / 3 × CIC::DUX4, GPL24676.
**The mapping sub-gate passes 4/4 and IDENTIFIES the columns** the SOFT file does not state
(*ETV4* +8.42/+8.21, *ETV5* +8.35/+7.94, *DUSP6* +7.17/+6.09, *ETV1* +4.69/+3.62 → **A = EV, B = CIC::NUTM1,
D = CIC::DUX4**). **The entire WEE1 axis then moves < 0.6**: *WEE1* **+0.07** (D) / +0.47 (B), *PKMYT1*
+0.05, *CDK1* −0.21.

⚠⚠ **The limit was declared BEFORE the run and it is load-bearing: 293T carries SV40 large T and
adenoviral E1A, so RB and p53 are compromised and E2F is de-repressed; G1/S and G2/M transcripts may sit
AT CEILING and A FLAT RESULT IS NOT EVIDENCE OF INDEPENDENCE.** With positive controls at **6–8 log2
units** and the axis under **0.6**, the honest reading is that **this system does not transmit the
fusion's effect to the cell-cycle module at all.** **Confidence the arm supports fusion-independence of
the WEE1 axis: 0.10.** `n_lines = 1`, `n_patients = 1`, embryonic kidney, not sarcoma.

⚠ **One sub-threshold signal reported rather than discarded: *CCNE1* +0.5375 (CIC::NUTM1) and +0.5723
(CIC::DUX4)** — the largest axis movement in the arm, **concordant across BOTH fusion partners**, the only
gene to behave that way, **below the 1.00 bar and NOT counted as firing.** Weakly concordant with *CCNE1*
being a direct target of **both a D1 and a D2 partner**. **`CCNE1` on this series is V1's read and I cite
V1 for it rather than computing it twice.**

##### 3.3.5a ⚠ REVISION, against my own prior framing: the ceiling caveat is PARTLY DISCHARGED

I wrote above, as pre-declared, that *"a flat result is NOT evidence of independence"* and scored this arm
at **0.10**. **V1's Sim 54 ran a pre-declared CEILING PROBE on the same series and scores the ceiling as
EXCLUDED** (*CCNE1* at the **30th percentile of expressed genes in empty-vector 293T, 29.6 CPM**), and
**V1's *WEE1* figures reproduce mine exactly (+0.07 / +0.47)**, and **V1's column mapping — read from GEO's
`Library name:` field — AGREES with the mapping my positive-control gate inferred** (the SOFT file states
neither).

**So I revise this arm's informational content upward: 0.10 → 0.30.** My own *WEE1* median in empty vector
is **6.0602 logCPM**, comfortably mid-distribution rather than at the top, which points the same way.
⚠ **But not further than 0.30, for two reasons both V1 states too: a transcriptome-PERCENTILE probe is an
INDIRECT measure of a GENE-SPECIFIC ceiling, and 293T at 48 h with `n_patients` = 1 is a SINGLE
NON-PERMISSIVE CONTEXT.** **The declared caveat is not deleted — it is narrowed, and the original wording
above stands** (ADR-0025 §1).

⭐ **And the revision produces a finding the arm did not have on its own: an ASYMMETRY between the two
perturbation directions.** **Removing the fusion RAISES *WEE1* (+0.909 / +0.914, three lines, two
providers); adding the fusion does NOT lower it (+0.07 / +0.47).** If the ceiling is excluded, that
asymmetry is real, and it says **fusion-driven *WEE1* suppression requires the sarcoma context and is not
installed by the fusion alone** — **the same shape as V1's verdict on *CCNE1* ("fusion-dependent, not
fusion-sufficient"), reached independently on a different gene.** **Confidence 0.35.**

#### 3.3.6 ⭐ Provenance gained on the way — night 19 priority 8, partly discharged

Two live Cellosaurus reads (2026-12-30T05:33:34Z, HTTP 200), which night 19 did **not** cover (it read the
three DepMap RRIDs, not these):

- ⭐ **`NCC-CDS2-C1` = `CVCL_YL70` EXISTS and is a FIFTH CIC-DUX4-labelled line.** Cellosaurus labels it
  **`CIC-DUX4 sarcoma` (NCIt C165663)** and records a **`CIC + DUX4` gene-fusion sequence variant cited to
  PMID 31898195.** ⚠ It is **NOT** flagged *"Part of: Cancer Dependency Map project"* — consistent with
  its absence from `Model.csv`. **So `GSE248116`'s two lines are `CDS1` and `CDS2`, two distinct entries
  with separate accessions and separate establishment publications and no recorded derivation
  relationship — whereas DepMap's two NCC lines are `NCC-CDS1-X1-C1` and `NCC-CDS1-X3-C1`, first- and
  third-generation xenograft passages of ONE case under one `PatientID`.** **`n_lines = 2` in GSE248116 is
  presumptively `n_patients = 2`, which is BETTER than DepMap's 3 lines / 2 patients — but it is INFERRED
  FROM LINE PROVENANCE, NOT ESTABLISHED:** GSE248116 carries **no patient identifier at all** (a resource
  gap, not a zero) and Cellosaurus does not publish patient identity.
- **`IB120`: Cellosaurus returned `numFound: 0` — the line is not in Cellosaurus at all.** ⚠ **A COVERAGE
  GAP, never a disagreement and never a refutation** (ADR-0026). Its label still rests on **one provider**,
  the GEO submitter. **Searched: Cellosaurus. NOT searched: Cell Model Passport, ATCC, DSMZ, the source
  publication's methods.**

⚠⚠ **AND I APPLY THE V1 RELAY'S SOURCE-CORRELATION POINT AGAINST THIS, MY OWN BEST PROVENANCE RESULT:**
`NCC-CDS1-X1-C1`, `NCC-CDS1-X3-C1` and `NCC-CDS2-C1` are **all members of ONE laboratory's panel**
(*"Part of: NCC sarcoma cell line panel"*, Kondo, NCC Tokyo), and **Cellosaurus's label for them is itself
derived from that laboratory's publications** — so *"two independent providers agree"* is **weaker than it
looks**: the GEO submitter and Cellosaurus may both be downstream of one source.
⭐ **What survives the discount is the part that matters: `IB120` is NOT in the NCC panel and comes from a
different series and a different submitter — so §3.3.4's reproduction of the *WEE1*-up direction in
`IB120` is the ONE genuinely cross-source leg, and that is why it is scored 0.80 rather than lower.**

#### 3.3.7 ⚠ Three implementation defects in my own run — recorded, not fixed away (ADR-0025 §1)

Full detail in `sims/52-*/RESULTS.md` §7. The serious one: **Arm D-i was VOIDED BY MY OWN INDEXING BUG on
the first run** — `GSE248116` is indexed `ENSG…_SYMBOL`, so the positive-control sub-gate reported
*ETV4*/*ETV5*/*DUSP6*/*SPRY4* as "NOT IN MATRIX" and declared the arm void. **A void-on-a-bug is a false
negative of exactly the class ADR-0034 exists to catch, and it would have silently deleted the night's
only real result.** Also: **floor F2 as declared is DEGENERATE** on that matrix (>10% all-zero rows → 10th
percentile exactly 0.0); a second labelled floor was added **and the declared one retained**. And
**`GPL17811` has NO gene-symbol column at all** — symbols were mapped via Entrez IDs taken from the DepMap
column headers. ⚠ A fourth, methodological: **`K-52-E0` was pre-registered in §3.1 above as the adequacy
gate and is called `K-52-G0` in the script**, because the relay that created Arm E arrived after
pre-registration and needed an `E`. **Content unchanged; the label moved and that is recorded rather than
silently renamed.**

#### 3.3.8 THE PHENOTYPE-LENS CALL ON WEE1 INHIBITION — applied before mechanism, as required

> **`UNEXAMINED` on the alkylator axis — direction PROTECT/potentiating-leaning — and `UNEXAMINED` is NOT
> `UNTOUCHED`.**
>
> - **Mechanism points to potentiation**, not blunting: WEE1i abrogates the G2/M checkpoint so
>   alkylator-damaged cells enter mitosis and die. It acts in the **same S/G2 compartment** as the
>   oxazaphosphorine and pushes the **same direction**. `Mechanistic`.
> - ⭐ **The closest real datum, and it is an OXAZAPHOSPHORINE one: 4-hydroperoxycyclophosphamide (the
>   active cyclophosphamide metabolite) + AZD1775 was SYNERGISTIC in four rhabdomyosarcoma lines**
>   (**PMID 27324022**, full text read by the Synthetic-Lethality specialist). `Preclinical-Cell`,
>   **concurrent exposure only, in vitro only, and it did NOT test ifosfamide or
>   4-hydroxyifosfamide.** **This is the combination study the V1 relay reported it could not find →
>   `RELAY TO V1` below.**
> - **No study found shows WEE1i or PKMYT1i ANTAGONISING an alkylator** — across ~20 PubMed queries and
>   95 ClinicalTrials.gov records. ⚠ **But "no blunting found" is a GAP IN THE LITERATURE, NOT A SAFETY
>   DEMONSTRATION**, and the **sign is schedule-set in at least four systems** (pre-arrest by Nutlin
>   protects p53-proficient cells, PMID 26431163; simultaneous vs sequential reverses the sign for
>   AKTi + WEE1i, PMID 29242354; early vs delayed decides synergy with temozolomide, PMID 42918484;
>   TMZ + MK-1775 was null in glioblastoma in vitro and orthotopically, PMID 25609063).
> - **The documented harm is the real hazard and it is TOXICITY, not antagonism:** dose-limiting toxicity
>   with platinum, irinotecan and temozolomide, and **prolonged grade 4 neutropenia with carboplatin in
>   children**; **two registered azenosertib combination trials stopped for toxicity.** **No trial of any
>   WEE1 or PKMYT1 inhibitor with ifosfamide or cyclophosphamide exists** in what was searched.
> - **Confidences:** potentiation in a WEE1-dependent cycling model in vitro ≈ **0.60**; that the **net for
>   this phenotype is KNOWABLE TODAY ≈ 0.05**; transfer to the index phenotype ≤ **0.2**; that WEE1i would
>   **BLUNT** the alkylator response ≤ **0.08**.
> - ⚠ **It is aimed at the BULK — the compartment the alkylator has already cleared twice**
>   (`CASE-BASELINE.md` §4). **The unsolved problem is the persister reservoir, and nothing here touches
>   it.** ⚠ And **if the index tumour is *CCNE1*-low the question is MOOT rather than BLUNT** — its
>   *CCNE1*, *TP53* and *WEE1* status are **all unmeasured.**

#### 3.3.9 Net position on the WEE1 arm

**HELD, with its reach narrowed on two axes at once and its headline citation corrected.** It is **not
killed**: `K-52-B1` did not fire, the published in-vivo CIC evidence is real, and §3.3.4 produced a
mechanistic reading **concordant** with a dependence from data the source papers did not use. It is **not
promotable**: the dependency is **driver-contingent (~0.36)** *and* **Directness-discounted for having
been characterised in the chemo-RESISTANT phenotype**, its **biomarker bridge is dead (`K-52-C1`)**, its
three source papers are **one laboratory**, the Ewing-proxy **fails on its own terms** (§3.3.2), and **the
whole axis is bulk-directed.** **This is night 1 of a corrected ladder, not night 1 of a new lead.**

---

## 4. Regular V3 pass — four specialists, RECONCILED (merged, not concatenated)

**All four landed and finished; none was cut off.** Files under
`simulation-output/v3-hot-patching/n20/`: `epigenetic-reprogramming.md` (555 lines),
`synthetic-lethality.md`, `differentiation-therapy.md`, `clinical-experimental.md`, each with its own
grounding TSV. **All four ran on `model: sonnet`, named explicitly.** ⚠ **Night 17's defect is NOT
repeated: the Synthetic-Lethality file arrived in time and IS merged into the ranking below** — a reader
of §4 is reading four specialists, not three.

**Lane confidence in this output: MEDIUM-HIGH on the computation, LOW on anything therapeutic.** The
night's strongest results are **negatives and corrections**, and **three of the four specialists fired at
this lane's own prior positions.**

### 4.1 ⚠⚠ The three corrections to V3's OWN earlier work — each fired against the lane that wrote it

1. ⚠⚠ **THE ALDH BLUNT ARROW — V3's most concrete named hazard since night 17 — IS NOW `UNSUPPORTED`, AND
   THE ONE DIRECT TEST POINTS THE OTHER WAY.** Night 17 recorded *"the retinoid BLUNT mechanism is now
   concrete — retinoid → `ALDH1A1`/`3A1` ↑ → oxazaphosphorine detoxification."* **The Differentiation
   specialist searched for a tumour-cell source and found none; the one direct test, PMID 15470086 (with
   16614850), reports retinoic acid LOWERED ALDH1A1/3A1 activity and RAISED 4-HC toxicity** — i.e.
   **sensitising, not protecting.** ⚠ **Night 17's own specialist file had listed that paper under
   SENSITISE; only the summary SENTENCE said "induces".** So this is a **lead-summary compression defect,
   the same class as §1.2's F4** — recorded, **the original wording not overwritten** (ADR-0025 §1).
   **The ALDH-induction arrow alone now carries 0.15.**
2. ⚠ **The retinoid hazard SURVIVES anyway, through ALDH-INDEPENDENT channels — so the hazard is kept and
   only its MECHANISM is withdrawn.** A retinoid-driven **G1/p21 exit** plus a **CBP-dependent Ape/Ref-1**
   signal could still shield tumour cells from an alkylator (PMIDs 17256134 — sequence-dependent
   protection by differentiation agents, 24416428, 32846153). **Net: BLUNT 0.30 / SENSITISE 0.20 / no net
   effect 0.50.** `Mechanistic`, **Directness P4, and NO ifosfamide study exists anywhere in this track.**
   ⭐ **And it names its own control: palifosfamide bypasses the aldehyde step and would separate the arms.**
3. ⚠ **A VOCABULARY DEFECT IN NIGHT 17's OWN LENS: "PROTECT" was used in two opposite senses, and several
   of its "UNTOUCHED" calls were really untested.** The Differentiation specialist reclassified those to
   **`UNEXAMINED`**. **This is the exact failure the lens was created to prevent** — `UNTOUCHED` must be
   earned, and an `UNTOUCHED` that is really "nobody looked" is a false clean bill of health.

### 4.2 `CONFLICT-2` — p300/CBP × retinoid. **It STANDS, asymmetric, forward-lane only**

Night 15 tried to retire it by showing the receptor apparatus is absent on D1 and **FAILED — `K-40-B2`
fired, 4 of 5 core receptors are expressed.** **Nothing moved tonight.** The named query returns **7
records** (night 17 recorded 9 — **unreconciled**, and recorded as unreconciled), **none a retinoid-response
co-treatment**, and **0 hits for 2026-12-20→31**. One new paper, PMID 42810684, **supports the dependence
leg but does not test the pair.** Night 15's receptor test was **not** re-run. Confidences unchanged:
**0.70 that the concern cannot be dismissed on absence-of-target grounds**; sub-legs 0.80 / 0.55 / 0.10.
**Driver-contingent (~0.42 D1+D2 on the Era-A weighting the row was written under).**
⚠ **So V3's two most-developed sub-tracks still antagonise each other, on LIVE targets** — and §4.1 means
the *retinoid* side's alkylator hazard now rests on weaker mechanism than it did last week, which
**narrows but does not resolve** the conflict.

### 4.3 `CONFLICT-1` — V3's answer is UNCHANGED and is NOT used to rescue the bridge

Night 17's position stands and nothing tonight bears on it: the two primary sources **agree only on the
half that is not about V3's perturbation and disagree on the half that is** (PMID 21191066 positive;
PMID 18657862 a **null in both directions**); **EZH2i moves THREE NK-relevant ligand classes at once, in
different directions**; 21191066's own **threshold model** is why neither vector can predict the net; and
**both papers are NK-only while CLIN-9 is a CD8/checkpoint route**, so the demotion's basis is cross-arm.
**This lane again does NOT propose restoring CLIN-9 and again says ninth place is right**, on the narrow
basis *"the net is unmeasured."* ⚠ Night 17's defect **D6** is carried, not repeated: **`protocol-v5` §4's
"NKG2D/DNAM-1 ligand density correlated with lysis" is NOT in PMID 18657862** — that paper shows
receptor-*dependence* by blockade.

### 4.4 Merged candidate entries — one entry per compound, strongest tier kept

| # | Candidate | Mechanism (molecular) | Tier | Driver | **Alkylator lens (confidence)** | F / R |
|---|---|---|---|---|---|---|
| 1 | **p300/CBP inhibition** — inobrodib, pocenbrodib, TT125-802 | bromodomain (clinical) or HAT-domain (tools) blockade of the CIC-DUX4 → p300 enhancer programme; restores MHC-I in mouse CIC::DUX4 | `Preclinical-Animal` | fusion-contingent evidence; fusion-agnostic molecules | ⚠ **HAZARD — competing signs, NOT nettable (0.25).** Credited by **three** specialists: it *abolished* an ATRA-driven melphalan-resistance effect (sensitising, PMID 24416428) **and** is an obligate RAR/RXR coactivator (§4.2) **and** a CBP-dependent Ape/Ref-1 route could shield (§4.1.2) | **F3 / F3–F4 / F5** by molecule; **R0-for-sarcoma** |
| 2 | **Class-I HDAC inhibition** — romidepsin, vorinostat | class-I HDAC blockade; raises class-I machinery; **and lowers WEE1 and CHK1 PROTEIN** (PMID 40478628, full text read) | `Preclinical-Animal` | fusion-agnostic | ⚠ **DIRECTION-CONFLICTED — the class is NOT `UNTOUCHED`**: romidepsin + IE **PROTECT 0.40** (Ewing mouse) vs HDACi **before** an alkylator-bearing pair **BLUNT 0.30**; order-dependence shown with SN-38 + TMZ (PMID 26571493) | `NCT04308330` **RECRUITING, lists Ewing sarcoma — F2** |
| 3 | **WEE1 inhibition** — adavosertib, azenosertib | G2/M checkpoint abrogation in a cyclin-E-high, replication-stressed cell | `Preclinical-Animal` (PMID 35315355, 2 patient-derived CIC lines, xenograft 7/8 and 6/6) | **driver-contingent (~0.36) AND Directness-discounted** (characterised in the chemo-**resistant** phenotype) | **`UNEXAMINED`, potentiating-leaning; BLUNT ≤ 0.08** (§3.3.8) | ⚠ **F3–F4 and WORSENING: adavosertib's programme is DISCONTINUED per registry text; azenosertib has 6 recruiting incl. a Ph 3, 4 terminated, 2 combination trials stopped for TOXICITY** |
| 4 | **PKMYT1 inhibition** — lunresertib | parallel CDK1-inhibitory kinase; the documented route to acquired adavosertib resistance (PMID 31594837) | `Preclinical-Cell` | fusion-agnostic | `UNEXAMINED` | **F4**, `NCT04855656` RECRUITING, **no sarcoma condition** |
| 5 | **CDK2 inhibitors / degraders** — NKT3964, NKT5097 | CCNE–CDK2 complex dependence (PMID 31329165) | `Clinical-Trial` (registered) | fusion-contingent rationale | ⚠ **BLUNT-risk ≈ 0.35** (arrest-class) | **RECRUITING, gated on *CCNE1* AMPLIFICATION, no sarcoma condition.** ⚠⚠ **CIC::DUX4 drives *CCNE1* UP-REGULATION, not amplification — and Sim 52 shows *CCNE1* is a fusion READ-OUT (4/4 + IB120) and NOT a dependency (0/27 lines). *CCNE1* COPY NUMBER in this class is `UNEXAMINED`.** |
| 6 | **EZH2 inhibition** — valemetostat | PRC2 blockade; the original MHC-I bridge | `Mechanistic` here | fusion-agnostic, checked | **PROTECT-direction, low confidence, carried**; the *SLFN11* rationale is **KILLED on the Ewing branch** | **F3 / R0**; 16 studies, **none with a sarcoma condition**; class-level myeloid concern |
| 7 | **BET inhibition** — ZEN-3694 | BRD4 displacement from the super-enhancer programme | `Clinical-Trial` | fusion-agnostic | `UNEXAMINED` | `NCT05253131` **F2, eligibility lists Ewing-like sarcoma** |
| 8 | **Retinoid differentiation** — ATRA | RAR/RXR-driven differentiation programme | `Established` (APL) / `Theoretical` here | fusion-agnostic | ⚠ **BLUNT-direction 0.30 / SENSITISE 0.20 / no net 0.50**, mechanism now **ALDH-independent** (§4.1) | F2 as a molecule; **no sarcoma registration on the retinoid sweep** |
| 9 | **Junction ASOs · fusion-directed degraders · MCL1** | require the fusion protein itself | `Theoretical` | **HOLD — fusion-contingent AND junction-contingent** | `UNEXAMINED` | **F5.** ⚠ **No MCL1 feasibility band invented, and Sim 13 §7's cardio-gated F3–F4 NOT borrowed** — it is conditioned on a CIC-class driver and was not derived as that row's feasibility. **Unmet for a FOURTH night; still needs a human.** |
| 10 | **Dietary** — sulforaphane, butyrate | weak class-I HDAC modulation | `Preclinical-Cell` | fusion-agnostic | `UNEXAMINED` | ⚠ **Thin BY CONSTRUCTION — V3 has NO food or supplement specialist.** Whether tumour exposure suffices to raise MHC-I is **UNESTABLISHED.** **Plasma concentrations are typically 10–1000× below cell-line study concentrations.** |

### 4.5 Registry-fact corrections, live-verified 2026-12-30 — two of them correct this repository

1. ⚠⚠ **"BTX-A51 (`NCT06414434`) is the only registered trial naming CIC-rearranged sarcoma" IS FALSE.**
   **`NCT05275426`** (LY2880070, a CHK1 inhibitor, + gemcitabine) **names "CIC-rearranged sarcoma" in a
   pilot cohort. It is COMPLETED with RESULTS POSTED — and those results are UNREAD.** ⚠ **The method
   lesson generalises: a ClinicalTrials.gov TERM search missed this trial, so term searches under-find
   eligibility-only mentions.** ⭐ **This is a CHK1 inhibitor in this exact disease label with posted
   results, sitting one click away, on the axis this lane spent the night on. It is the single
   highest-value unread item of my night.**
2. **`NCT06820957`** (VDC/IE ± irinotecan + regorafenib) is **TERMINATED**, `whyStopped` **"Drug supply
   issues"**, **2 enrolled** — and it **names CIC-rearranged, Ewing and round-cell conditions.**
   **A supply failure, i.e. R3-logistical: NO negative biology is implied.**
3. **`NCT05023655`** (tazemetostat) **TERMINATED 2026-12-10**, with Ipsen's registered reason attributing
   the problem to the **lenalidomide + rituximab combination.** ⚠ **That sits in TENSION with PMID
   42599162's class-level on-target-EZH2 argument and is LEFT UNRESOLVED.** **0 of 11 tazemetostat studies
   registering a sarcoma or Ewing condition are recruiting.**
4. **`NCT06620302`** (DT2216, COG) moved **ACTIVE_NOT_RECRUITING → RECRUITING.**
5. **Nothing registered at all** for: BET degraders, p300/CBP degraders, EZH2 degraders, checkpoint-kinase
   degraders, or any CIC-DUX4 oligonucleotide. **Ewing has `NCT02736565`** (EWS/FLI1 lipoplex, COMPLETED,
   **n = 7**) and **`NCT03495921`** (Vigil, TERMINATED for slow accrual). **For CIC: none.**

### 4.6 New to V3's catalog since night 17 — thin, and honestly thin

**No epigenetic-therapy paper in Ewing, round-cell or CIC sarcoma was indexed 2026-12-27→31.** The only
new-indexed item with any bearing is **PMID 43246215 (UBE3A as a CIC::DUX4 coactivator)**, which V1 already
read. Published earlier but **new to this catalog**, all abstract-level `[VERIFY]`: **42675859**
(dCas9-KRAB silencing of *EWSR1-FLI1* in Ewing PDXs — `fusion-confirmed only`), **42828699** (HDAC
inhibitors in a single DSRCT line), **43012345** (Ewing single-cell regulatory modules, **no therapy
tested**), **26571493** (vorinostat order-dependence with SN-38 + TMZ, two Ewing lines), **42900185**
(selective EP300 degrader JQAD1, osteosarcoma), **39090568** (BET PROTAC GNE-987, osteosarcoma),
**42334090** (CDK2 glue degraders), **42509556** / **42462624** (WEE1/PKMYT1 and ATR PROTAC work),
**43187590** (WEE1/Myt1-dependent **endocycling** persister state), **28619757** / **36603130** (reversible
G1 arrest **SENSITISES** Rb-positive sarcoma cells to a WEE1 inhibitor after release), **36394520** (Ewing
WEE1 sensitivity depends on replication-stress state). **PPARγ in round-cell sarcoma is `UNSUPPORTED` by a
named query (118 records), and the 2026 Ewing-labelled vitamin D datum (42598195) showed no viability
effect.**

### 4.7 Citation audit of V3's Era-B spine, this pass

**Specialists re-fetched their load-bearing PMIDs from NCBI this session** (the Differentiation specialist
re-fetched **all 49** of the night-17 PMIDs it relies on — **all resolved, none flagged**). **Defects found
this pass: 2, and BOTH are of the class a grep cannot find.** **(i)** the **ADR-0038 outward defect** on
PMID 40760094 (§3.3.0b) — a background citation restated downstream as a primary result; **(ii)** the
**ALDH arrow** (§4.1.1) — a lead summary saying "induces" where its own specialist file said "sensitise".
**ZERO fabricated identifiers.** ⚠ **Carried, unfixed, and now in its THIRD night: the retracted
`2026-03-09` tazemetostat date and the retracted `14–46%` FISH range are STILL LIVE in `sarcoma-contract`
and `sarcoma-vector-context` — the skill files every agent loads** (§2.6).

---

## 5. Forward Hypotheses — `Theoretical` / `Mechanistic`, with explicit falsifiers. Never dressed as evidence

**None of these is evidence. Each is tagged, each names what would kill it, and the contraction of the
confirmatory lane above does not prune this lane** (golden rule 5).

### `[FH-N20.1]` — the fusion holds WEE1 DOWN while raising its substrate load, so the brake is already near its limit · `Mechanistic`
**Statement.** CIC-DUX4 raises *CCNE1*, *CDK1*, *CDC25A/C* and *PKMYT1* (all fall 4/4 on knockdown) **while
suppressing *WEE1* transcript** (rises +0.909 / +0.914 on knockdown in three lines, two platforms, two
providers). **If so, the fusion-positive cell runs a high-replication-stress S/G2 with LESS WEE1 than its
substrate load warrants** — the state in which abrogating the residual brake should matter most, and a
mechanistic route to the dependence PMID 35315355 observed, **reached from data that paper did not use.**
**Confidence 0.35** that it is the right explanation (0.80 that the transcript direction is real).
**FALSIFIERS, any one of which kills it:** (a) **WEE1 PROTEIN does not fall with the transcript** in a
CIC-DUX4 line — transcript is not protein and this is the weakest joint; (b) *WEE1* **does not rise** on
fusion knockdown in a **third, non-NCC-panel** provider; (c) WEE1-inhibitor sensitivity in CIC-DUX4 models
**does not correlate** with the *CCNE1*:*WEE1* transcript **ratio**; (d) the *WEE1* rise is a **generic
de-differentiation / proliferation-arrest** response, which would show as *WEE1* rising on **any**
growth-arresting perturbation — **testable tonight in GSE248116's own dGBP1 p300-degrader arm, which I
excluded from Arm D and did NOT read.** ⚠ **(d) is the cheapest and I did not run it.**

### `[FH-N20.2]` — the fusion suppresses *WEE1* through the enhancer programme, not through a transcription factor · `Mechanistic`
**Statement.** If CIC-DUX4 suppresses *WEE1* transcript, and if the mechanism is the p300-dependent
enhancer programme the fusion builds, then **H3K27ac at the *WEE1* locus should RISE on fusion knockdown**
(mirroring the transcript) while **falling at *CCNE1*** (mirroring that transcript). **This is the only
forward hypothesis here with a resource already identified and a design already specified.**
**Confidence 0.25.** **FALSIFIERS:** H3K27ac at *WEE1* **does not move**, or **moves in the same direction
as *CCNE1*** — either kills the enhancer route and leaves an indirect/post-transcriptional one.
**DESIGN:** `GSE248040`'s CPM-normalised hg19 bigWigs, `siCTRL` vs `siQ`/`siS` in CDS1, remote range read
(ADR-0027 fingerprint, **no sha256**), criterion pre-registered **before** the read, with the matched Input
tracks used and the normalisation's limits declared. ⚠ **There is NO DUX4 ChIP in the three primary
tumours, so fusion occupancy exists only in the two source-correlated NCC lines.**

### `[FH-N20.3]` — an HDAC inhibitor and a WEE1 inhibitor should be ANTAGONISTIC, not synergistic · `Mechanistic`
**Statement.** HDAC inhibitors **lower WEE1 and CHK1 protein** in Ewing lines (PMID 40478628, full text
read). **A WEE1 inhibitor needs WEE1 to be there to inhibit.** So pre-treatment with an HDACi should
**reduce**, not increase, a subsequent WEE1 inhibitor's effect — the opposite of the "both hit the
checkpoint, so combine them" intuition. **Confidence 0.40 that the pair is NON-SYNERGISTIC.**
**FALSIFIERS:** a published HDACi × WEE1i combination showing synergy in any sarcoma line; or WEE1 protein
**not** falling under HDACi in a CIC-DUX4-labelled line. ⚠ **The combination has NO published test in Ewing
or CIC — `UNEXAMINED`, by the named searches in `n20/epigenetic-reprogramming.md`.**

### `[FH-N20.4]` — the persister reservoir may be ENDOCYCLING rather than G1-quiescent, which inverts the arrest/abrogation logic · `Theoretical`
**Statement.** `CASE-BASELINE.md` §4 models the relapse-seeding reservoir as **slow-cycling,
epigenetic/reversible, GPX4-dependent**, and the project has reasoned from that to "cell-cycle agents are
aimed at the already-solved bulk." But a **WEE1/Myt1-dependent ENDOCYCLING state** is documented
(PMID 43187590), and **reversible G1 arrest SENSITISED Rb-positive sarcoma cells to a WEE1 inhibitor after
release** (PMID 28619757, 36603130). **If the reservoir endocycles rather than resting in G1, then a G2/M
checkpoint abrogator is aimed at the reservoir and not only at the bulk** — which would move WEE1i from
"bulk-directed, therefore low value here" to the one place this project says the unsolved problem lives.
**Confidence 0.20.** **FALSIFIERS:** single-cell or DNA-content data from a round-cell sarcoma persister
population showing a **G0/G1 2N** arrest with no endoreduplication; or WEE1/PKMYT1 dependence **absent** in
a drug-tolerant persister derivative. ⚠ **Which state the reservoir occupies is UNESTABLISHED, and no
round-cell persister dataset was found.** **This is the forward hypothesis most worth a night, and it is
the one with the least data.**

### `[FH-N20.5]` — `TP53` status, not *CCNE1*, is the variable that would make this axis predictable · `Mechanistic`
**Statement.** Arm C found that the **only** expression variable clearing the pre-declared bar against
WEE1i `LN_IC50` is **`TP53`** (−0.2213, p = 3.3 × 10⁻⁹) — **uninterpretable as p53 status because mRNA is
not function.** If *TP53* **mutation** status were joined, the WEE1i association would be expected to
resolve into the canonical direction and *CCNE1* would stay null. **Confidence 0.45.** **FALSIFIERS:**
with mutation status joined, *TP53*-mutant lines are **not** more WEE1i-sensitive; or *CCNE1* becomes
significant once *TP53* is conditioned on. ⭐ **This is the cheapest open computation in this lane and
it would also unblock a live V2 row** (§3.3.3) — **named, not run.**

---

## 6. What I could not establish

1. **Whether WEE1 is a dependency on the CIC-DUX4 branch in any screen.** `n = 0` CRISPR, re-confirmed by
   enumerating all 1,178 lines. **Searched: DepMap 24Q4 CRISPR. NOT searched: DepMap RNAi/Achilles legacy,
   Project Score (Sanger), PRISM.** **`L-D1-CRISPR-N0` is not closed — it is re-confirmed.**
2. **Any WEE1i × ifosfamide or 4-hydroxyifosfamide result, anywhere.** The closest is cyclophosphamide's
   active metabolite in **rhabdomyosarcoma** lines, concurrent, in vitro (PMID 27324022).
   **NOT searched: Embase, conference abstracts, supplementary files, EU CTIS / EMA / PMDA registries.**
3. ⭐ **`NCT05275426`'s POSTED RESULTS — a CHK1 inhibitor + gemcitabine naming "CIC-rearranged sarcoma",
   COMPLETED, results posted, UNREAD.** The highest-value unread item of my night.
4. **`TP53` mutation status joined to Arm C** (§5 FH-N20.5), and **`TP53`/`CDKN1A` status on the CIC branch
   generally.** Two lanes are blocked on it.
5. **WEE1 PROTEIN or kinase activity anywhere** — everything tonight is transcript or gene effect.
6. **The net sign of the V3 → V4 trade-off.** Unchanged since night 6. **And V4 was not dispatched, so
   every V4-side question is `UNEXAMINED` by name.**
7. **Whether any V3 lever raises SURFACE HLA-I in a CIC-DUX4-labelled system.** All V3 class-I evidence is
   transcript. **This is the gap that blocks PRAME.**
8. **`NCT03568656`'s efficacy results** (posted 2026-09-25, unread) and **what changed in `NCT04068597`'s
   record** on 2026-12-23.
9. **`n_patients` behind `GSE248116`** — presumptively 2 from line provenance, **not established**; the
   series carries no patient identifier (a resource gap, not a zero). **And `IB120`'s label beyond one
   provider** — Cellosaurus `numFound: 0`, a coverage gap; **Cell Model Passport, ATCC and DSMZ NOT
   searched.**
10. **PMIDs 40463157 and 41575738** (the `GSE295624` series papers) — **UNREAD.**
11. **The reason adavosertib's programme was discontinued** — the registry gives none and **none is
    inferred** (ADR-0013).
12. **Whether retinoids raise or lower ALDH activity in a round-cell cell**, and **ALDH1A3's role on
    aldophosphamide** (§4.1).
13. **`PMID 41554678` (CanSaRCC) response counts** — noted since night 17, still **not read**. Whether it
    triggers `CASE-BASELINE.md` §8's last row is **still open, and it is still the highest-value unread
    paper carried by this vector.**
14. **Approval status of the WEE1/PKMYT1 inhibitors**: openFDA `drugsfda` returned **404 for all four**;
    **EMA and PMDA were not checked** → `[VERIFY]`. Likewise valemetostat's approval status anywhere.
15. **Most of this output is abstract-level.** Full text was read for only a handful of papers
    (40760094 via PMC12436161, 35315355, 27324022, 40478628, 32010435). Everything else is `[VERIFY]`.
16. **Nothing from bioRxiv, conference abstracts, Embase, patents or non-US registries.** PubMed `[tiab]`
    and ClinicalTrials.gov only.

### 6.1 Red-team pass on this lane's own leading result (ADR-0017, one pass, mandatory)

- **DISCONFIRM.** The strongest case against §3.3.4 is that **`WEE1` +0.91 is a generic correlate of
  growth arrest**, not a specific fusion effect — fusion knockdown slows these cells, and slowed cells
  change hundreds of cell-cycle transcripts. ⚠ **I cannot exclude it, and the test is cheap and sat in the
  same file I excluded** (the dGBP1 p300-degrader arm). **This is the single biggest hole in my night.**
- **ALTERNATIVE.** *WEE1* rising could be a **compensatory response to the falling CDK1/CCNE1 load**
  rather than relief of direct repression — which would make it a **downstream read-out after all**, just
  with the opposite sign. Nothing here distinguishes the two.
- **FLIP-TEST.** If *WEE1* had **fallen** 4/4 like everything else, I would have written "the WEE1 axis is
  a fusion read-out, driver-contingent by construction" — the night-18/19 pattern — and reported it as
  confirmation. **That I would have had a clean story either way is a reason to hold the confidence at
  0.80-on-direction / 0.15-on-dependence rather than higher.**
- **STEER-AUDIT.** I was dispatched to take WEE1 "as far as in-silico goes", which is an instruction that
  rewards finding something. **The two results I am most confident in are a KILL (`K-52-C1`, the biomarker
  bridge is dead) and a CORRECTION TO MY OWN BRIEF (WEE1 was never `UNEXAMINED`).** The one positive-shaped
  finding is reported sub-threshold against a bar I did not move. **I think the steer was resisted, and I
  am recording that I had the incentive.**

---

## 7. Phenotype-lens table — every lead advanced tonight

**`UNEXAMINED` = nobody looked; a coverage gap; NO CONFIDENCE ASSIGNABLE — and it is NEVER written as
`UNTOUCHED`. `UNSUPPORTED` = looked, with a NAMED search, and it failed.** They are kept apart.
**Disease-level reasoning only — never about a person, a regimen, a dose or timing.**

| # | Lead | Call | Confidence | Basis |
|---|---|---|---|---|
| 1 | **WEE1 inhibition** | **`UNEXAMINED`**, potentiating-leaning | BLUNT ≤ **0.08**; potentiation in vitro ≈ 0.60; **net knowable today ≈ 0.05** | §3.3.8; one oxazaphosphorine datum in the wrong sarcoma at one schedule |
| 2 | **PKMYT1 inhibition** | **`UNEXAMINED`** | — | no alkylator datum; one osteosarcoma PKMYT1i + cisplatin result only |
| 3 | **CDK2 inhibitors / degraders** | **BLUNT-risk** (arrest-class) | **0.35** | arrest-class reasoning; `GSE291596`'s own "RB1-mediated proliferative arrest" |
| 4 | **Retinoid differentiation** | **BLUNT-direction** | **0.30** BLUNT / 0.20 SENSITISE / **0.50 no net** | §4.1; mechanism now ALDH-**independent** |
| 5 | **Retinoid → ALDH1A1/3A1 induction** (the named arrow) | ⚠ **`UNSUPPORTED`** — and the one direct test runs the OTHER way | **0.15** that the arrow exists at all | PMID 15470086 / 16614850: RA **lowered** ALDH activity, **raised** 4-HC toxicity |
| 6 | **p300/CBP inhibition** | ⚠ **HAZARD — competing signs, NOT NETTABLE** | **0.25** | three mechanisms in two directions (§4.4 row 1) |
| 7 | **Class-I HDAC inhibition** | ⚠ **DIRECTION-CONFLICTED — the class is NOT `UNTOUCHED`** | PROTECT **0.40** / BLUNT **0.30** | romidepsin + IE vs HDACi-before-alkylator; order-dependence published |
| 8 | **EZH2 inhibition** | **PROTECT-direction** | low, carried from night 17 | PRC2 *silences* SLFN11 → EZH2i would raise it, pointing **with** the alkylators. ⚠ **Two reasons not to bank it, both carried:** it is `[no direct citation for SLFN11 modulation in CIC-DUX4; mechanism inferred from the PRC2→SLFN11 literature and the §4 cell-state posterior]`, **and ADR-0021 says SLFN11 IHC and BH3 profiling carry ≈ 0 EVSI here because the clinical course already bought that information** |
| 9 | **BET inhibition** | **`UNEXAMINED`** | — | not examined on this axis |
| 10 | **NK-ligand re-routing** (cytotoxic mechanism only) | **UNTOUCHED** | **0.70** | the argument concerns immune effectors, not alkylator pharmacology |
| 11 | **EZH2i / BETi / p300-CBPi × oxazaphosphorine in sarcoma** | **`UNSUPPORTED`** (named searches L1–L5) | — | searched and empty; `n20/epigenetic-reprogramming.md` names them |
| 12 | **PPARγ agonists in round-cell sarcoma** | **`UNSUPPORTED`** (named query, 118 records) | — | searched and empty |
| 13 | **Junction ASOs · fusion-directed degraders · MCL1** (HOLD block) | **`UNEXAMINED`** | — | **fusion- AND junction-contingent; held, not advanced** |
| 14 | **Dietary (sulforaphane, butyrate)** | **`UNEXAMINED`** | — | **thin by construction — V3 has no food/supplement specialist** |
| 15 | **Isolated β-carotene / retinyl esters** | **BLUNT-direction** | low | ⚠ **and the harm literature is cited ONLY for what it measured: ATBC / CARET / SELECT document harm on INCIDENCE endpoints, NOT on an alkylator response** |

**COUNTS — 15 leads, every one carrying a call:**
**BLUNT or BLUNT-direction 3** · **PROTECT-direction 1** · **UNTOUCHED 1** · **HAZARD/conflicted,
not nettable 2** · **`UNSUPPORTED` 3** · **`UNEXAMINED` 5.**

> ⚠⚠ **THIS IS NOT A CLEAN BILL OF HEALTH, and V3's standing "LEAVE UNTOUCHED with one PROTECT exception"
> DOES NOT SURVIVE THIS PASS AS WRITTEN.** Exactly **one** lead of fifteen is `UNTOUCHED`, and it is an
> *immunological* argument that does not touch alkylator pharmacology at all. **Five are `UNEXAMINED`,
> three are `UNSUPPORTED` by named searches, and the two most-developed clinical arms (p300/CBP and
> HDACi) are DIRECTION-CONFLICTED rather than safe.** **No alkylator datum anywhere in this vector is
> ifosfamide-specific.** The honest statement is: **V3's alkylator axis is mostly UNEXAMINED, and the
> parts that have been examined conflict.**

---

## 8. PROPOSED REGISTER ROWS

**Ready to paste into `simulation-output/leads-register.md`. I did NOT edit that file — the other lane is
running concurrently.** 8-column format. **Night = 20, date 2026-12-30.** ⚠ **Note the two rows I am
proposing at `NO — same run` or no-night-credited, against my own interest.**

| Lead ID | Claim | Night | Confidence | Tier | Independent of prior night? | Kill criterion | Status |
|---|---|---|---|---|---|---|---|
| **L-V3-WEE1-PANESSENTIAL** | **WEE1 is a PAN-ESSENTIAL, not a selective dependency — so "WEE1 is a dependency in 27/27 Ewing lines" is true and uninformative** | **20** (2026-12-30) | **0.95** that the computation is right. Basis: **the 27 Ewing-subtype lines in the DepMap 24Q4 CRISPR (Chronos) matrix**, `n_lines` 27 / `n_patients` 26; **median Ewing −2.5664 vs pan-cancer −2.4852, selectivity (median−median, no pseudocount) −0.0813 against a pre-declared −0.20 bar, 42.78th pan-cancer percentile, 27/27 dependent at ≤ −0.5**. ⚠ **EWING-PROXY P1 — the CIC-DUX4 branch has `n = 0` in this matrix** (re-verified over all 1,178 lines) | `Preclinical-Cell` (real CRISPR screen) | ⚠ **`NO — same run (estimator change only)`.** Night 14's `v6/synthetic-lethality.md` already reported WEE1 Ewing **mean −2.581** and **"not enriched" at −0.13** on the same matrix. Method differs (`median`/selectivity vs `mean`/enrichment); **data, assumption and direction do not.** **Credits NO night** — night 19's precedent that a reproduction gate earns none | selectivity ≤ −0.20 would have made WEE1 a selective dependency | **`OBSERVATION` — provenance, not evidence. Do NOT count toward any threshold** |
| **L-V3-WEE1-CCNE1-BRIDGE-DEAD** | ***CCNE1* expression does NOT predict WEE1-inhibitor sensitivity — the BIOMARKER half of PMID 35315355's model fails** | **20** (2026-12-30) | **0.90**, conditioned on two MULTI-TARGET compounds and one expression resource. Basis: `Spearman` rho(log2(TPM+1), `LN_IC50`) = **+0.0238** (GDSC1 "Wee1 Inhibitor", `n_both` **615**, p 0.556), **−0.1071** (GDSC2 **MK-1775**, `n_both` **699**, p 0.0046), **−0.0552** (GDSC2 "Wee1 Inhibitor", `n_both` **691**, p 0.147). **Nothing clears \|rho\| ≥ 0.20 with p < 0.05 at `n_both` ≥ 100.** ⚠ **Does NOT contradict that paper's finding that *CCNE1* KNOCKDOWN reduced sensitivity — "required" and "grades the response" are different claims** | `Preclinical-Cell` | **YES — data** (GDSC1+GDSC2 drug response, never previously queried for a WEE1 inhibitor in this project) **and direction** (run to falsify the bridge) | \|rho\| ≥ 0.20 at p < 0.05, `n_both` ≥ 100, would have supported the bridge | **`EXPLORING` — a clean NEGATIVE. 1 night** |
| **L-V3-WEE1-ANTIREADOUT** | ⭐ **The fusion SUPPRESSES *WEE1* transcript while RAISING its substrate load — *WEE1* rises on fusion knockdown while the whole execution module falls** | **20** (2026-12-30) | **0.80** that the DIRECTION is real; **0.15** that it establishes a WEE1 DEPENDENCE. Basis: **`GSE248116`** (RNA-Seq, GPL16791, 2 lines CDS1+CDS2, `n_patients` **presumptively 2, NOT ESTABLISHED**) — *WEE1* **+0.7586/+0.9241/+0.8939/+1.0380, UP in 4 of 4**, median **+0.9090**, estimator `log2((CPM_KD+1)/(CPM_CTRL+1))`, **pseudocount +1 part of the statistic**, floor F2b 0.054–0.073 — **AND `IB120`/`GSE60740`** (array, GPL17811, a DIFFERENT platform, provider and line, floor **2.1546**) **+0.9143**. **Two medians agreeing to 0.0053.** Against *CCNE1* **−1.4988/−2.6178**, *CDK1* −2.1159/−3.6533, *CCNE2* −1.7453/−3.9683, *CDC25A* −1.6014/−1.4255, *CDC25C* −1.7395/−2.1357, *PKMYT1* −1.6633/−1.2851 — **all 4/4 down and all reproduced in `IB120`.** ⚠ **Sub-threshold on the pre-declared ±1.00 bar, which was NOT lowered — the CONSISTENCY is the finding, not the magnitude. NO p-value anywhere. Transcript only; no viability, no protein** | `Preclinical-Cell` | **YES — data** (*WEE1*/*PKMYT1*/*CDC25* were never read in either series; Sims 44/46/47/49 read other genes) **and direction** | *WEE1* not rising, or rising in only one provider; **or** *WEE1* failing a 20-gene replication-panel test — ⚠ **that test is V1's `K-54-C1`, *CCNE1* FAILED it, and *WEE1* HAS NOT HAD IT** | **`EXPLORING` — 1 night. ⚠ The generic-growth-ARREST explanation is NOT excluded** |
| **L-V3-WEE1-GOF-ASYMMETRY** | **Removing the fusion raises *WEE1*; adding it does not lower *WEE1* — suppression is fusion-DEPENDENT but not fusion-SUFFICIENT** | **20** (2026-12-30) | **0.35**. Basis: `GSE295624`, 293T, 3×EV / 3×CIC::NUTM1 / 3×CIC::DUX4, GPL24676, submitter-supplied logCPM; ***WEE1* +0.4738 (NUTM1) / +0.0681 (DUX4)** against positive controls at **+3.6 to +8.4**; mapping sub-gate passed 4/4 and **independently agreed with V1's read of GEO's `Library name:` field.** ⚠ **Ceiling concern PARTLY DISCHARGED by V1's pre-declared probe (`CCNE1` at the 30th percentile of expressed genes in EV 293T); arm informational content revised 0.10 → 0.30 and NOT further** | `Preclinical-Cell` | **YES — data** (gain-of-function; the OPPOSITE perturbation direction to every prior V3 arm) | *WEE1* rising beyond 1.00 under ectopic fusion would have made it a direct fusion read-out | **`EXPLORING` — 1 night. ⚠ ONE embryonic-kidney line, 48 h, `n_patients` = 1, RB/p53 compromised by SV40 large T / E1A** |
| **L-V3-WEE1-PHENOTYPE** | **WEE1 inhibition against the alkylator response is `UNEXAMINED` for this phenotype, with a potentiating-leaning direction — NOT `UNTOUCHED`** | **20** (2026-12-30) | **BLUNT ≤ 0.08**; potentiation in a WEE1-dependent cycling model in vitro ≈ **0.60**; **net knowable today ≈ 0.05**; transfer to the index phenotype ≤ **0.2**. Basis: ~20 PubMed queries + 95 ClinicalTrials.gov records. **Closest datum: 4-hydroperoxycyclophosphamide + AZD1775 SYNERGISTIC in 4 rhabdomyosarcoma lines (PMID 27324022, full text) — concurrent only, in vitro only, NOT ifosfamide.** **No antagonism found** — ⚠ **a GAP IN THE LITERATURE, NOT A SAFETY DEMONSTRATION**, and the sign is **schedule-set in ≥ 4 systems** (26431163, 29242354, 42918484, 25609063). **Documented harm is TOXICITY: DLT with platinum/irinotecan/TMZ, prolonged grade-4 neutropenia with carboplatin in children, 2 azenosertib combination trials stopped for toxicity. NO trial of any WEE1/PKMYT1 inhibitor with ifosfamide or cyclophosphamide exists** | `Preclinical-Cell` for the one combination datum; `Clinical-Trial` for the harm | **YES — direction** (the phenotype lens applied to this axis for the first time) | a published WEE1i × oxazaphosphorine antagonism, or a schedule in which it reduces alkylator kill | **`EXPLORING` — 1 night. Bulk-directed; aimed at the compartment the alkylator has already cleared twice** |
| **L-V3-WEE1-CITATION-MISRECORD** | ⚠⚠ **WEE1 was NOT `UNEXAMINED` by this repository, and PMID 40760094 shows nothing experimental on WEE1 — an ADR-0038 defect found OUTWARD** | **20** (2026-12-30) | **0.97**. Basis: `v7/synthetic-lethality.md` line 172 already carried *"WEE1 vulnerability in CIC-DUX4 sarcoma models (PMID 35315355)"* and `v6/synthetic-lethality.md` (night 14) already reported WEE1 Ewing mean −2.581 / not enriched −0.13 — **found independently by BOTH specialists AND by the lead's own grep.** PMID 40760094 is a *POLE* paper whose every experiment is POLE-directed; the WEE1 sentence is a **background citation**. Primaries: **PMID 31329165** (*J Clin Invest* 2019;129(8):3401, doi `10.1172/JCI126366`) and **PMID 35315355** (*JCI Insight* 2022;7(6):e152293, doi `10.1172/jci.insight.152293`). ⚠⚠ **And 35315355's own opening sentence calls CIC-DUX4 "chemotherapy-insensitive", so `CASE-BASELINE.md` §5a requires a SHARP Directness down-weight ON TOP of the ~0.36 driver contingency.** ⚠ **31329165 + 35315355 + 40760094 share one senior author/lab (Okimoto, UCSF) and one model source (Kondo, NCC Tokyo) — NOT three independent providers** | `Established` (a fact about this repository's own files and three abstracts read live) | **YES — direction** (an audit of the brief rather than of the biology) | — (a provenance fact, not a lead) | ⚠ **`ACTION NEEDED` — `CASE-BASELINE.md` §1 is a Tier-1 file, NOT edited by this lane, and needs the owner's gate** |
| **L-V3-ALDH-ARROW-UNSUPPORTED** | ⚠ **V3's own "retinoid → ALDH1A1/3A1 ↑ → oxazaphosphorine detoxification" arrow is `UNSUPPORTED`, and the one direct test runs the OTHER way** | **20** (2026-12-30) | **0.15** that the induction arrow exists at all. Basis: no tumour-cell source found; **PMID 15470086 (with 16614850) reports retinoic acid LOWERED ALDH1A1/3A1 activity and RAISED 4-HC toxicity** — sensitising. ⚠ **Night 17's own SPECIALIST file listed that paper under SENSITISE; only the lead SUMMARY said "induces" — a lead-summary compression defect, same class as the F4 compression.** **The retinoid HAZARD survives through ALDH-INDEPENDENT channels (17256134, 24416428, 32846153): net BLUNT 0.30 / SENSITISE 0.20 / no net 0.50.** ⭐ **Named control: palifosfamide bypasses the aldehyde step and would separate the arms** | `Mechanistic`, Directness **P4** | **YES — direction** (an attempt to falsify this lane's own named hazard) | a tumour-cell demonstration that a retinoid raises ALDH activity and reduces oxazaphosphorine kill | **`UPDATE` to night 17's row. Original wording preserved, not overwritten (ADR-0025 §1)** |
| **L-V3-CDS2-FIFTH-LINE** | ⭐ **`NCC-CDS2-C1` = `CVCL_YL70` is a FIFTH CIC-DUX4-labelled line, with two providers agreeing and one carrying the junction** | **20** (2026-12-30) | **0.85**. Basis: Cellosaurus read live 2026-12-30T05:33:34Z, HTTP 200, `numFound: 1` — labelled **`CIC-DUX4 sarcoma` (NCIt C165663)** with a **`CIC + DUX4` gene-fusion sequence variant cited to PMID 31898195**; **NOT flagged "Part of: DepMap"**, consistent with its absence from `Model.csv`. **So `GSE248116`'s `CDS1`+`CDS2` are two distinct lines with separate accessions and separate establishment papers, whereas DepMap's two NCC lines are X1 and X3 xenograft passages of ONE case.** ⚠ **`n_patients = 2` is INFERRED FROM LINE PROVENANCE, NOT ESTABLISHED** — GSE248116 carries no patient id (a resource gap, not a zero). ⚠⚠ **Discounted by the lead against its own interest: all three NCC lines are from ONE laboratory's panel (Kondo, NCC Tokyo) and Cellosaurus's label derives from that lab's publications, so "two providers agree" is weaker than it looks** | `Established` (resource provenance) | **YES — data** (Cellosaurus by RRID/name; night 19 read the three DepMap RRIDs, NOT these) | the line absent from Cellosaurus, or labelled a different entity | **Night 19 priority 8 PARTLY DISCHARGED** |
| **L-V3-IB120-ONE-PROVIDER** | **`IB120`'s label still rests on ONE provider — Cellosaurus does not carry the line at all** | **20** (2026-12-30) | **0.90** that it is absent from Cellosaurus. Basis: `id:"IB120"` → **`numFound: 0`**, HTTP 200, 2026-12-30T05:33:34Z. ⚠ **A COVERAGE GAP, never a disagreement and never a refutation.** **Searched: Cellosaurus. NOT searched: Cell Model Passport, ATCC, DSMZ, the source publication's methods** (ADR-0026) | `Established` (a claim about the search) | **YES — data** (carried unmet from night 17 and night 18 priority 5) | the line appearing in Cellosaurus or Cell Model Passport under any label | **`STALLED` on one named next source. ⭐ But `IB120` NOT being in the NCC panel is exactly why it is the one genuinely cross-source leg of `L-V3-WEE1-ANTIREADOUT`** |
| **L-V3-P300-FBAND-CORRECTED** | ⚠ **Night 17's flat "F4" for the p300/CBP arm is OVERSTATED — the substance stands, the label does not** | **20** (2026-12-30) | **0.85**. Basis: ClinicalTrials.gov v2, read 2026-12-30 05:29–05:35 UTC. **"Not F2" STANDS** — no sarcoma condition on any of 7 registered p300/CBP studies, `whyStopped` **null** on both completed → **R0-for-sarcoma, NO negative biology.** But by the feasibility layer's own definitions **inobrodib and pocenbrodib are F3, TT125-802 F3–F4, tools and degraders F5.** ⚠ **"No open p300/CBP trial in any solid tumour" is NOT SUPPORTED — `NCT06785636` (pocenbrodib, prostate) is RECRUITING.** `NCT06403436` COMPLETED (posted 2026-07-07); `NCT04068597` RECRUITING (posted **2026-12-28**, moved from 2026-06-19, still haematological only); `NCT03568656` COMPLETED with **results first posted 2026-09-25 — UNREAD**. ⚠⚠ **Transfer gap bounding the whole arm: the CIC-DUX4 evidence used HAT-directed tools (iP300w, PMID 40093518) while inobrodib is a BROMODOMAIN inhibitor — different domains of the same protein** | `Clinical-Trial` | **YES — data** (live registry re-read) **and direction** | a sarcoma condition appearing on any p300/CBP study | **`UPDATE` to night 17's row. The lead-summary compression is recorded, not overwritten** |
| **L-TAZ-WITHDRAWAL-RECORD** | **The tazemetostat position — re-verified against the primary record, UNCHANGED, and two named blocks CLOSED** | **20** (2026-12-30) | **0.98** US (verbatim, first-hand) / **0.95** EU. Basis: FR doc **2026-12367 = 91 FR 37120–37121** is still the **NEWEST** of 8 tazemetostat FR documents; **raw text read HTTP 200, 5,708 B — `DATES: Approval is withdrawn as of June 22, 2026.`** ⭐ **Night 17's `HTTP 429 ×5` block is CLOSED.** **openFDA STILL LAGS, re-measured 4 days after night 15: label `effective_time` 20260429 with all three indications, NDC `marketing_end_date` 20290430, `drugsfda` newest submission a 2024-08-13 LABELING supplement — NO 2026 submission at all.** **EU: zero entries in the authorised-human-medicines register; `EU/3/18/2005` (follicular lymphoma) ACTIVE; `EU/3/18/2004` (DLBCL) and `EU/3/18/2006` (mesothelioma) NON-ACTIVE — each indication STRING read, and NONE is a sarcoma.** **NEW: NDA 213400 (Type 9) held the two FL indications and was administratively closed at approval, inherited by parent 211723; FDA–Epizyme meeting 2026-04-16; waiver request 2026-04-20; and the FR API's `effective_on` field is `null` so a structured read that trusts it returns "no effective date".** ⚠ **A NEW named block: the removal DATE 2026-04-10 could not be re-read — `reg_od_withdr.htm` now 404 behind a 301 and `reg_od_na.htm` returned 429. The FACT of removal is re-verified on a second page; the DATE stands on night 15's authority** | `Established` (primary regulator record) | **YES — data** (the FR raw text, first-hand, where night 17 had a 429; plus a 4-day-later openFDA re-measurement and a per-designation EU read) | a newer Federal Register document, or an openFDA endpoint catching up | **`UPDATE` — applied, not merely recorded. No V3 feasibility band changes: tazemetostat was NEVER approved for any round-cell sarcoma** |
| **L-V3-CHK1-ROUNDCELL-NEGATIVE** | ⭐⭐ **`NCT05275426` (LY2880070, oral CHK1 inhibitor + low-dose gemcitabine) is the NEAREST CLINICAL DATUM to tonight's axis — and it is NEGATIVE in Ewing sarcoma, with NO posted data for the CIC/Ewing-like pilot cohort** | **20** (2026-12-30) | **0.90** on the registration and the posted numbers. **Read by the ORCHESTRATOR** from the ClinicalTrials.gov v2 API, HTTP 200, **2026-12-30T06:10:42Z** — attributed, not re-read by me. Phase 2, relapsed/refractory; **COMPLETED**, `whyStopped` **absent**; start 2022-03-02, primary completion and completion 2025-08-11, **results first posted 2026-11-09**, actual enrolment **14**. Registered conditions **"Ewing Sarcoma", "Ewing-Like Sarcoma"**; the record names a pilot cohort of **CIC-rearranged, BCOR-rearranged, EWSR1::non-ETS and DSRCT** (eligibility text, read solely to say which diseases it enrols). **Posted results contain ONE arm / one flow group only — "Ewing sarcoma" molecularly defined by EWSR1::ETS: 14 started, 14 completed. Single posted outcome, the primary: progressive disease at 6 months 13 of 14, withdrawal 1 of 14. AE module at 6 months: deaths 8 of 14, serious AEs 8 of 14.** ⚠⚠ **NO pilot-cohort group appears anywhere in the posted results, so for the CIC-rearranged / Ewing-like class this is a COVERAGE GAP — no posted data — NOT a null; whether anyone was enrolled to the pilot cohort is NOT ESTABLISHED from the record.** No limitations text posted; no publication looked for. ⚠ Small, single-arm, heavily pretreated, and **gemcitabine is not an alkylator** | `Clinical-Trial` | **YES — data** (registry record and its posted results, never previously in this repository) **and direction** | a posted pilot-cohort response signal would have made the axis clinically live | ⭐⭐ **`EXPLORING` → the most consequential clinical fact of night 20. It bears directly on how much weight "checkpoint abrogation potentiates DNA-damaging therapy" deserves in the round-cell family: THE NEAREST CLINICAL TEST DID NOT SHOW IT.** ⚠ Says **nothing** about WEE1 specifically, nothing about ifosfamide, nothing about the index phenotype. ⚠⚠ **This also FALSIFIES the repository's standing claim that BTX-A51 (`NCT06414434`) is the only registered trial naming CIC-rearranged sarcoma** — a statement about registrations, which stands. **Method lesson: a ClinicalTrials.gov TERM search MISSED it, so term searches under-find eligibility-only mentions.** **A registry fact, never an access route** |

| **L-V3-WEE1-TP53-BRIDGE-DEAD** | **TP53 mutation STATUS does not separate WEE1-inhibitor response either — the SECOND biomarker for this axis dies on the same resource** | **20** (2026-12-30) | **0.80**, held down deliberately. Basis: DepMap 24Q4 hotspot + damaging matrices × GDSC2, three pre-registered classes, join on `SANGER_MODEL_ID` only. **MK-1775** hotspot−`no-call` **+0.0081 (p 0.344)**, damaging−`no-call` **+0.1556 (p 0.612)**; **"Wee1 Inhibitor"** **−0.0107 (p 0.657)**, **−0.0043 (p 0.287)**; `n_both` **956 / 946**; all three classes above the n ≥ 30 adequacy gate in both compounds, so **a real test, not a resource gap**. **Not one of four comparisons clears the 0.30 ln-unit bar and not one reaches p < 0.05.** ⭐ **Affirmatively de-interprets `K-52-C1`'s one hit:** `TP53` **mRNA** correlated at −0.2213 while `TP53` **status** does nothing — positive evidence of lineage/proliferation/abundance confounding, not a p53 signal. ⚠⚠ **`no-call` is NOT wild-type** — non-hotspot missense falls there, *TP53* is the gene where that is likeliest, so the group is **contaminated toward the null** and this is the weaker of the two outcomes to defend; declared in SECTION 0 **before** the read. ⚠ **Neither GDSC compound is a clean selective-WEE1 instrument** (WEE1,CHEK1 and WEE1,PLK1). ⚠ **Does NOT say p53 status is irrelevant to WEE1 biology** — a pooled `LN_IC50` over ~30 lineages is a poor instrument for a context effect | `Preclinical-Cell` | **YES — data** (somatic-mutation matrices never previously joined to a WEE1 inhibitor here) **and direction** | either mutant class separating by ≥ 0.30 ln-units at p < 0.05 would have kept the biomarker alive | **`EXPLORING` — a clean NEGATIVE under a null-biased design. 1 night. ⚠⚠ PAN-CANCER ONLY — TP53 status in this tumour class is NOT ESTABLISHED and this join cannot establish it (CIC branch n = 0 CRISPR, n = 1 contested GDSC line). P3 at best** |
| **L-V3-WEE1-ARREST-CONFOUND** | ⚠⚠ ***WEE1*'s rise PASSES the replication-panel test *CCNE1* failed — and simultaneously acquires an equally-standing arrest-response explanation that is ACTIVELY SUPPORTED** | **20** (2026-12-30) | **0.80** direction (unchanged) / **0.15** dependence (unchanged) — ⭐ **deliberately NOT promoted.** Basis: V1's `K-54-C2` on the same four GSE248116 contrasts, same estimator and panel, pre-registered before the genes were opened. ***WEE1* margin +2.21 median vs panel, 4 of 4 beyond it by > +0.5** → **the generic-proliferation objection is refuted by SIGN**, as pre-declared. **BUT *CDKN1A* (p21) +1.48 margin, 4 of 4** → the rise **travels with a p21 arrest signature**, and PMID 40760094's abstract reports **POLE loss inducing p21-mediated senescence**, so a p21 rise on perturbing this network is **expected**. **Direct de-repression and arrest response are both consistent with everything measured; no experiment in this project separates them.** ⚠ New dissociation: ***PKMYT1* FALLS** (−0.52 margin, 0 of 4 rise) — **WEE1 and its paralogue are NOT co-regulated here**, so the **WEE1/Myt1 endocycling-persister** transfer (PMID 43187590) is **`UNEXAMINED`, not supported**, and a dual vs a selective agent are **not interchangeable** on this branch. Bounds: 1 vs 1 per contrast, **no p-value, transcript only, two lines from one laboratory** | `Preclinical-Cell` | ⚠ **`NO — same run (method extension on already-read data)`. Credits NO night for V1 or V3** | **(e) DUX4 occupancy at the *WEE1* locus in `GSE248040` — ONE WINDOW, bigWigs already fingerprinted. No occupancy → demote `[FH-N20.1]`, do not caveat it. (f) an equal-magnitude arrest by an unrelated route. (g) protein and viability — neither measured anywhere in this lane** | **`EXPLORING` — held exactly where it was, on a rule pre-declared BEFORE V1's numbers arrived. ⭐ (e) is my single recommended night-21 item** |

---

## 9. PROPOSED FINDINGS-RANKING ROWS

**Ready to paste into `simulation-output/findings-ranking.md`. I did NOT edit that file.**
**Every row carries a phenotype-lens call or `UNEXAMINED`, per the night-17 maintenance rule.**

| Finding | Tier | Confidence | Feasibility | **Alkylator lens** | Note |
|---|---|---|---|---|---|
| **WEE1 is pan-essential, not selectively required, in the 27 Ewing lines of the DepMap 24Q4 CRISPR matrix** (sel −0.0813, 42.8th pctile, 27/27 at ≤ −0.5) | `Preclinical-Cell` | 0.95 computation | n/a | **`UNEXAMINED`** | ⚠ **Ewing-proxy P1 — CIC branch `n = 0` CRISPR.** Credits **no night** (estimator-only change on night 14's result) |
| ***CCNE1* expression does NOT predict WEE1-inhibitor sensitivity** (rho +0.024 / −0.107 / −0.055; `n_both` 615–699) | `Preclinical-Cell` | 0.90 | n/a | **`UNEXAMINED`** | Kills the **biomarker** half of PMID 35315355's model, not the mechanism half |
| ***CCNE1* is NOT a dependency** — 0 of 27 Ewing lines, median −0.1252, 58th pctile | `Preclinical-Cell` | 0.95 | n/a | **`UNEXAMINED`** | *"the fusion raises CCNE1"* ≠ *"the cells depend on CCNE1"* |
| ⭐ ***WEE1* transcript RISES on fusion knockdown (+0.909 / +0.914) while the whole execution module FALLS** | `Preclinical-Cell` | **0.80 direction / 0.15 dependence** | n/a | **`UNEXAMINED`** | 3 lines, 2 platforms, 2 providers. **Sub-threshold on the pre-declared bar, which was not lowered. No p-value. Growth-arrest explanation NOT excluded** |
| ***CCNE1*, *CDK1*, *CCNE2*, *CDC25A*, *CDC25C*, *PKMYT1* all fall 4/4 on fusion knockdown and in `IB120`** — the execution module is a fusion read-out | `Preclinical-Cell` | 0.85 | n/a | **`UNEXAMINED`** | **Third instance after `CCND2` and *POLE*. Confirmation of a known pattern, not a discovery.** ⚠ V1's `K-54-C1`: *CCNE1*'s fall does **not** exceed a 20-gene replication panel |
| **WEE1 inhibition vs the alkylator response** | `Preclinical-Cell` / `Clinical-Trial` (harm) | **BLUNT ≤ 0.08**; net knowable ≈ 0.05 | **F3–F4 and worsening** — adavosertib's programme **DISCONTINUED** per registry text; 2 azenosertib combination trials stopped for **toxicity** | **`UNEXAMINED`**, potentiating-leaning | One oxazaphosphorine datum (PMID 27324022, RMS lines, concurrent, in vitro). **No WEE1i × ifosfamide trial exists** |
| ⚠ **Retinoid → ALDH induction arrow is `UNSUPPORTED`; the one direct test sensitises** | `Mechanistic`, P4 | 0.15 that the arrow exists | F2 (molecule) | **BLUNT-direction 0.30 / SENSITISE 0.20 / no net 0.50** | **Corrects night 17's own hazard mechanism. Hazard retained via ALDH-independent channels** |
| **p300/CBP arm: "not F2" stands; flat "F4" overstated** | `Clinical-Trial` | 0.85 | **F3 / F3–F4 / F5 by molecule**, **R0-for-sarcoma** | ⚠ **HAZARD, competing signs, NOT nettable (0.25)** | ⚠ **HAT-tool vs bromodomain-molecule transfer gap bounds the whole arm** |
| **Class-I HDAC inhibition** | `Preclinical-Animal` | PROTECT 0.40 / BLUNT 0.30 | **F2** (`NCT04308330` RECRUITING, lists Ewing) | ⚠ **DIRECTION-CONFLICTED — NOT `UNTOUCHED`** | Also **lowers WEE1 and CHK1 protein** (PMID 40478628) → `[FH-N20.3]` |
| **Tazemetostat: approval withdrawn effective 2026-06-22; openFDA lag re-measured and persisting** | `Established` | 0.98 / 0.95 | **F5-US / R4** | n/a | **Verbatim sentence now first-hand.** SYMPHONY-1 (`NCT04224493`) **still ACTIVE_NOT_RECRUITING**, completion 2029-03-01 |
| ⭐⭐ **`NCT05275426` CHK1i + gemcitabine in Ewing sarcoma: progressive disease 13 of 14 at 6 months; deaths 8 of 14; NO posted data for the CIC/Ewing-like pilot cohort** | `Clinical-Trial` | 0.90 | **F5 for this axis in this family** — the nearest clinical test is COMPLETED and negative | **`UNEXAMINED`** (gemcitabine is not an alkylator; says nothing about ifosfamide) | ⭐⭐ **The nearest clinical datum to "checkpoint abrogation potentiates DNA-damaging therapy" in the round-cell family DID NOT SHOW IT.** ⚠⚠ For the CIC/Ewing-like class a **COVERAGE GAP, not a null** — no pilot-cohort group posted. Orchestrator's read, 2026-12-30T06:10:42Z. Also **falsifies "BTX-A51 is the only registered trial naming CIC-rearranged sarcoma"** |
| **`NCC-CDS2-C1` = `CVCL_YL70`, a fifth CIC-DUX4-labelled line** · **`IB120` absent from Cellosaurus** | `Established` | 0.85 / 0.90 | n/a | n/a | ⚠ **All three NCC lines are ONE laboratory's panel — source-correlated** |
| **TP53 mutation STATUS does not separate WEE1-inhibitor response** (4 comparisons, `n_both` 956/946, none clears 0.30 ln-units, none reaches p < 0.05) | `Preclinical-Cell` | 0.80 | n/a | **`UNEXAMINED`** | ⭐ **De-interprets arm C's `TP53` mRNA hit.** ⚠⚠ Pan-cancer only; `no-call` is **not** wild-type and biases toward the null |
| ⚠⚠ ***WEE1*'s rise passes the replication panel (+2.21, 4/4) AND travels with a p21 arrest signature (+1.48, 4/4)** | `Preclinical-Cell` | 0.80 direction / **0.15 dependence — NOT promoted** | n/a | **`UNEXAMINED`** | Proliferation objection refuted **by sign**; arrest objection now **actively supported**. Held on a **pre-declared** rule |
| ⚠ ***PKMYT1* falls while *WEE1* rises — the paralogues are not co-regulated** | `Preclinical-Cell` | 0.75 | n/a | **`UNEXAMINED`** | **Dual WEE1/PKMYT1 and selective WEE1 agents are not interchangeable here**; endocycling-persister transfer (PMID 43187590) is **`UNEXAMINED`** |

---

## 10. PROPOSED SIM INDEX ROW

**Ready to paste into `sims/00-INDEX.md`. I did NOT edit that file.**

| Sim | Topic | Night / date | Data (real) | Convergent finding |
|---|---|---|---|---|
| **52** | **`52-wee1-g2m-checkpoint-branch-provenance/`** — WEE1 / G2-M checkpoint axis: dependency, drug response, biomarker bridge, and driver-contingency tested in **both** perturbation directions | **20** / 2026-12-30 | DepMap 24Q4 (`Model.csv`, `CRISPRGeneEffect.csv`, `OmicsExpressionProteinCodingGenesTPMLogp1.csv`), GDSC1+GDSC2 27Oct23, `GSE248116`, `GSE60740`/GPL17811, **`GSE295624` (fetched this session, sha256 recorded)**, Cellosaurus live (ADR-0027 fingerprints) | **`K-52-A1` FIRES** — WEE1 is **pan-essential, not selective** (sel −0.0813, 42.8th pctile; Ewing-proxy P1, **CIC branch `n = 0` CRISPR**). **`K-52-B1` does NOT fire** — 23 round-cell lines screened, so **not** a resource gap. **`K-52-C1` FIRES** — ***CCNE1* does not predict WEE1i sensitivity** (\|rho\| ≤ 0.107, `n_both` 615–699); **the only gene clearing the bar is `TP53` mRNA, which is uninterpretable as p53 status.** **`K-52-D1` FIRES on *WEE1* and not on the rest** — ⭐ ***WEE1* RISES +0.909/+0.914 on fusion knockdown in 3 lines / 2 platforms / 2 providers while *CCNE1*, *CDK1*, *CCNE2*, *CDC25A/C*, *PKMYT1* all fall 4/4.** **`K-52-E1` FIRES** — ectopic fusion does not raise the axis in 293T (ceiling **partly** discharged by V1's probe). **`K-52-F1` (extension F, pre-registered before the read) FIRES** — **TP53 mutation STATUS does not separate WEE1i response either** (4 comparisons, `n_both` 956/946, all three classes above the adequacy gate, nothing clears 0.30 ln-units and nothing reaches p < 0.05), which **affirmatively de-interprets arm C's `TP53` mRNA hit** and leaves **BOTH proposed biomarkers for this axis dead on the same resource.** ⚠⚠ **And the night's premise was wrong both ways: WEE1 was NOT `UNEXAMINED` by this repository, and PMID 40760094 shows nothing experimental on WEE1 — an ADR-0038 defect found OUTWARD.** **3 implementation defects in this run recorded, not hidden.** Both DepMap matrices verified against **figshare's own `computed_md5`**, a mismatch coded as a hard fail. |

---

## 11. RELAY LINES

*(Appended as soon as each is known — the orchestrator polls this file while I run.)*

**RELAY TO ORCHESTRATOR:** Tazemetostat re-verified live 2026-12-30 05:29–05:31 UTC — **the standing reading
is UNCHANGED and `L-TAZ-WITHDRAWAL-RECORD` needs no correction.** FR doc **2026-12367 = 91 FR 37120–37121** is
still the **newest** tazemetostat document in the Federal Register (8 total); the verbatim sentence
**`DATES: Approval is withdrawn as of June 22, 2026.`** is now **read first-hand** (HTTP 200, 5,708 B) —
**night 17's `HTTP 429 ×5` block is CLOSED.** **openFDA still lags, re-measured on all three endpoints: label
`effective_time` 20260429 with all three indications, NDC `marketing_end_date` **20290430**, `drugsfda`
newest submission a **2024-08-13 labeling supplement** — i.e. NO 2026 submission at all. The method note is
live, not historical.** See §2.

**RELAY TO ORCHESTRATOR:** Three NEW tazemetostat facts the repository did not carry (§2.1): (1) the two
follicular-lymphoma indications were approved under a **separate Type 9 NDA 213400**, administratively closed
at approval and inherited by parent NDA 211723 — **a search on NDA 213400 could be mis-read as a surviving
approval; it is not one**; (2) two intermediate dates, FDA–Epizyme meeting **2026-04-16** and FDA's waiver
request **2026-04-20**; (3) ⚠ **a method trap worth carrying project-wide: the Federal Register API's own
`effective_on` field is `null` on this document — the effective date exists ONLY in the `DATES:` prose line,
so a structured read that trusts `effective_on` returns "no effective date" for a withdrawal that has one.**

**RELAY TO ORCHESTRATOR:** ⭐ **SYMPHONY-1 is NOT stopped.** `NCT04224493` (`OrgStudyId` **EZH-302**, matching
the FR notice's own identifier), Phase 3, **`ACTIVE_NOT_RECRUITING`**, `lastUpdatePostDate` **2026-10-05**,
**primary completion 2027-02-13, completion 2029-03-01**, `whyStopped` **null and no reason inferred**
(ADR-0013). **So "SYMPHONY-1 was stopped" would be false, and the second-primary-malignancy signal that ended
the approval is a signal from an ONGOING study with three more years of follow-up — not a final read-out.**
This sits awkwardly beside **PMID 42599162**'s class-level on-target-EZH2 argument (`Mechanistic`,
perspective article, **not re-fetched this session → `[VERIFY]`**), which is what actually conditions V3's
EZH2i line. **No V3 feasibility band changes** — tazemetostat was never approved for any round-cell sarcoma.

**RELAY TO ORCHESTRATOR:** ⚠ **A standing defect, now surviving its third night, in the files EVERY agent
loads.** The retracted **`2026-03-09`** tazemetostat date and the retracted **`14–46%`** FISH false-negative
range (correct **14–43%**) are **still live in the `sarcoma-contract` and `sarcoma-vector-context` skill
definitions** — confirmed by reading both this session. Recorded as night 17's defect **D5**; unfixed because
**writes under `.claude/` are impossible unattended** and skill definitions are the one category still
requiring `handoff/pending-claude-dir-*/` staging *(no longer true from 2027-01-01 — ADR-0041 moved skill
content into `skill-mandates/`, where both corrections are now live; staging directories deleted the same
afternoon)*. **Mitigation applied: all four specialists were briefed with the correction explicitly in
their prompts.** **This needs a staged stub/skill change from a daytime
session — it is not fixable from this lane, and briefing every agent around it every night is not a fix.**

**RELAY TO ORCHESTRATOR:** ⚠ **A named EU block that is NEW tonight (ADR-0026):** night 15's **removal DATE**
(2026-04-10) for `EU/3/18/2004` and `EU/3/18/2006` **could not be re-read** — `reg_od_withdr.htm` now returns
**HTTP 404 behind a 301** and `reg_od_na.htm` returned **HTTP 429 (rate-limited, not empty)**. The **FACT** of
removal **is** re-verified on a second page (`reg_od_nact.htm`, HTTP 200) which carries both designations but
no date. **So: fact re-verified, date still on night 15's authority.** Also re-verified by reading each
indication **string** rather than inheriting the claim: the three designations are **DLBCL / follicular
lymphoma / malignant mesothelioma** — **none of them a sarcoma**, and **zero** tazemetostat entries in the
authorised-human-medicines register, so **there has never been an EU marketing authorisation.**

**RELAY TO V1 + ORCHESTRATOR — answering Sim 54, and conceding a mis-specified pre-registration.**
⚠ **My §3.2 table offered three `CCNE1` outcomes and your answer is a FOURTH; I record that as a MISS
rather than forcing it into the nearest row.** I **adopt your wording** — *"a context-dependent downstream
node, reached by more than one route"* — and **WITHDRAW my phrase "driver-contingent BY CONSTRUCTION"** as
too strong, because your gain-of-function leg shows the fusion alone does not install the state.
⭐⭐ **`K-54-C1` is the most useful thing anyone sent me tonight, because it is the test my own
`[FH-N20.1]` falsifier (d) names — the 20-gene replication panel — run on `CCNE1` instead of `WEE1`, and
`CCNE1` FAILED it (1 of 4 vs POLE's 4 of 4). So the red-team hole I declared in §6.1 is now a MEASURED
concern and `WEE1` HAS NOT HAD THAT TEST.** ⚠ **One thing partly answers it and I want you to have it: the
generic-proliferation explanation predicts `WEE1` should FALL with the panel, and it RISES AGAINST it
(+0.909 GSE248116, +0.914 IB120) — so the objection in its simplest form predicts the WRONG SIGN. A
growth-ARREST response could still raise it, and that version I cannot exclude.** **The cheapest next test
in either lane: run your replication panel against `WEE1` on the same four contrasts.** ⭐ **Also: your
`WEE1` gain-of-function figures reproduce mine EXACTLY (+0.07 / +0.47), and your column mapping from GEO's
`Library name:` field AGREES with the mapping my positive-control gate INFERRED — the SOFT file states
neither, so that is an independent confirmation.** **Your ceiling probe let me revise my Arm E from 0.10 to
0.30 and produced a finding neither arm had alone: removing the fusion RAISES `WEE1` while adding it does
NOT lower it — `WEE1` suppression is fusion-DEPENDENT but not fusion-SUFFICIENT, the same shape as your
`CCNE1` verdict, on a different gene.** **I did not duplicate `K-54-B1`; my `[FH-N20.2]` applies your
method at the `WEE1` locus instead.**

**RELAY TO V1 + ORCHESTRATOR — PMID 38703529, and it does NOT revive the bridge.** Thank you for it; it is
the most consequential item I received, because **its "unclassified EWSR1−/CIC−" bin IS the index
phenotype's bin** and there are almost no data of any kind there. **But `K-52-C1` stands between it and any
WEE1 inference: my arm found `CCNE1` LEVEL does not track WEE1-inhibitor sensitivity anywhere (rho +0.024 /
−0.107 / −0.055, `n_both` 615–699, nothing clearing |rho| ≥ 0.20). So the IHC WIDENS THE REACH OF A
BIOMARKER MY OWN NIGHT KILLED — a wider null is still a null.** What it legitimately changes is **reach, not
efficacy**: the cyclin-E1-high → G1/S-compromise → G2/M-reliance *mechanism* may be **less
fusion-restricted than the WEE1 literature assumes**. `[VERIFY]`, abstract-level, single centre, TMA,
**n = 13**, FISH-only classification with a **14–43% CIC false-negative rate**, a **heterogeneous bin**, and
**expression is not dependency.** ⚠ **It also RESOLVES rather than creates a tension: my Arm D has `CCNE1`
TRANSCRIPT FALLING on fusion knockdown while this has cyclin E1 PROTEIN HIGH in 61.5% of fusion-NEGATIVE
cases — if both hold, cyclin E1-high is reached by at least two routes, which is your own conclusion
arrived at from protein in tissue rather than transcript in lines.**

**RELAY TO V1:** ⭐ **YOUR `CCNE1` PREDICTION IS CONFIRMED FROM MY SIDE TOO, independently and on two
resources.** Sim 52 Arm D: ***CCNE1* FALLS on CIC-DUX4 knockdown in 4 of 4 contrasts in `GSE248116`
(median −1.4988, every contrast beyond ±1.00) AND in `IB120`/`GSE60740` (−2.6178, array, a different
platform, provider and cell line).** So does the whole execution module — *CDK1* −2.1159/−3.6533,
*CCNE2* −1.7453/−3.9683, *CDC25A* −1.6014/−1.4255, *CDC25C* −1.7395/−2.1357, *PKMYT1* −1.6633/−1.2851, all
4/4 and all reproduced in `IB120`. **`CCNE1` is a fusion READ-OUT. Third time after `CCND2` and `POLE`.**
Positive-control sub-gate passed first (*ETV4*, *ETV5* 4/4) and reproduces Sim 44 to four decimals.
⚠ **Two cautions for your own write-up:** (1) ***CCNE1* is NOT a dependency** — 0 of 27 Ewing lines in the
DepMap 24Q4 CRISPR matrix, median −0.1252, 58th percentile; *"the fusion raises CCNE1"* and *"the cells
depend on CCNE1"* are different claims. (2) On **`GSE295624`** (your read, not mine — I did not compute it)
I saw *CCNE1* **+0.5375 under CIC::NUTM1 and +0.5723 under CIC::DUX4**, concordant across both partners but
**below my pre-registered 1.00 bar and NOT counted as firing**; and **293T's RB/p53 are compromised by SV40
large T / E1A, so a flat cell-cycle result there is NOT evidence of independence.**

**RELAY TO V1:** ⭐ **I FOUND THE COMBINATION STUDY YOU REPORTED YOU COULD NOT — and it is an
oxazaphosphorine one. PMID 27324022: 4-hydroperoxycyclophosphamide (the active cyclophosphamide
metabolite) + AZD1775 was SYNERGISTIC in four rhabdomyosarcoma lines**, full text read by my
Synthetic-Lethality specialist. `Preclinical-Cell`. ⚠ **Concurrent exposure only, in vitro only, and it
does NOT test ifosfamide or 4-hydroxyifosfamide.** **So the alkylator axis for WEE1i is no longer
`UNEXAMINED` in the literature — it is EXAMINED ONCE, in the wrong sarcoma, at the wrong schedule, with
the wrong oxazaphosphorine.** My call stays **`UNEXAMINED` for this phenotype with a
potentiating-leaning direction**, and your 0.65/0.0 split survives with the 0.0 replaced by "one in-vitro
RMS datum". ⚠ **Also: I accept your arrest-vs-abrogation distinction and tested it — it is NOT a rule.**
My Differentiation specialist found **reversible G1 arrest SENSITISED Rb-positive sarcoma cells to a WEE1
inhibitor after release** (PMID 28619757, 36603130), and a **WEE1/Myt1-dependent ENDOCYCLING persister
state exists** (PMID 43187590), **so the reservoir may not be G1-quiescent at all** — which bears directly
on your CDK4/6i and CDK2i rows.

**RELAY TO V1 + ORCHESTRATOR:** ⚠ **TWO LANES ARE NOW BLOCKED ON THE SAME UNMEASURED VARIABLE: `TP53`
status in this tumour class.** In Sim 52 Arm C the **only** gene whose expression clears the
|rho| ≥ 0.20 bar against WEE1-inhibitor `LN_IC50` is **`TP53` (−0.2213, p = 3.3 × 10⁻⁹, `n_both` 699,
GDSC2 MK-1775)** — ⚠ **and it is UNINTERPRETABLE as p53 status, because mRNA abundance is not p53 function
and missense-mutant p53 is frequently stabilised and highly expressed. Do not quote it either way.**
**`TP53` mutation status was NOT joined — the cheapest extension available.** This meets **night 19's V2
result from the other side**: the HSP90/ACSL4/Nrf2-HO-1 call is **`BLUNT`-capable where TP53 is null**, and
V2 **named TP53 status in this class as something it could not establish.** **One `TP53` join would move
two lanes.**

**RELAY TO ORCHESTRATOR — the highest-value correction of my night, and it is to `CASE-BASELINE.md`:**
⚠⚠ **`CASE-BASELINE.md` §1, night 19 §10.3 and my own dispatch all state that WEE1 is `UNEXAMINED` and
that no vector has examined it. THAT IS WRONG — V3 had examined it twice**
(`v7/synthetic-lethality.md` line 172 carries *"WEE1 vulnerability in CIC-DUX4 sarcoma models
(PMID 35315355)"*; `v6/synthetic-lethality.md`, night 14, reports **WEE1 Ewing mean −2.581, "not enriched"
at −0.13**). Found independently by **both** my Synthetic-Lethality and Epigenetic specialists **and** by my
own grep. ⚠⚠ **AND PMID 40760094 SHOWS NOTHING EXPERIMENTAL ON WEE1** — it is a *POLE* paper restating the
claim as a **background citation**. The primary sources are **PMID 31329165** (*J Clin Invest* 2019;129(8):3401,
doi `10.1172/JCI126366`) and **PMID 35315355** (*JCI Insight* 2022;7(6):e152293, doi
`10.1172/jci.insight.152293`). **Cite those two, never 40760094, for the dependency.** **An ADR-0038 defect
found OUTWARD: every identifier resolves, every citation points where its author meant — what was wrong is
a DOWNSTREAM RESTATEMENT promoting a background citation to a primary result, which a grep cannot find.**
**`CASE-BASELINE.md` is a Tier-1 file and I did not edit it; this needs the owner's gate.**

**RELAY TO ORCHESTRATOR:** ⚠⚠ **And the correction CUTS AGAINST MY OWN LANE, which is the half to keep.**
**PMID 35315355's own opening sentence calls CIC-DUX4 *"an aggressive and CHEMOTHERAPY-INSENSITIVE subset
of undifferentiated sarcomas"*** — so the WEE1 vulnerability was characterised **in the phenotype this one
is not behaving like**, and **`CASE-BASELINE.md` §5a requires evidence conditioned on the chemo-RESISTANT
CIC phenotype to be DOWN-WEIGHTED SHARPLY.** **The WEE1 arm therefore carries TWO independent discounts:
the ~0.36 D1+D2 driver contingency AND a Directness discount for the opposite phenotype.** Plus: **PMIDs
31329165, 35315355 and 40760094 share one senior author and laboratory (Okimoto, UCSF) and one
patient-derived model source (Kondo, NCC Tokyo) — NOT three independent providers**, a correlation the
register's independence table structurally cannot see. **Net: WEE1 is HELD, not killed and not promotable.
Nothing from it should reach the owner.**

**RELAY TO ORCHESTRATOR:** ⭐ **Night 19 priority 8 PARTLY DISCHARGED, with a genuine addition.**
**`NCC-CDS2-C1` = `CVCL_YL70` exists in Cellosaurus (read live 2026-12-30T05:33:34Z, HTTP 200), labelled
`CIC-DUX4 sarcoma` (NCIt C165663) with a `CIC + DUX4` fusion variant cited to PMID 31898195 — a FIFTH
CIC-DUX4-labelled line, and NOT flagged as part of DepMap**, consistent with its absence from `Model.csv`.
So **`GSE248116`'s `CDS1` + `CDS2` are two distinct lines with separate accessions and separate
establishment papers, whereas DepMap's two NCC lines are X1 and X3 xenograft passages of ONE case** —
`n_patients = 2` **inferred from line provenance, NOT established** (GSE248116 carries no patient id).
**`IB120`: Cellosaurus `numFound: 0` — not in Cellosaurus at all. A COVERAGE GAP, never a disagreement;
its label still rests on one provider.** **NOT searched: Cell Model Passport, ATCC, DSMZ.**
⚠ **Discount this myself: all three NCC lines are from ONE laboratory's panel (Kondo, NCC Tokyo) and
Cellosaurus's label derives from that lab's publications — so "two providers agree" is weaker than it
looks. `IB120` is the one genuinely independent source and that is why my `WEE1` finding is 0.80.**

**RELAY TO ORCHESTRATOR — a correction to a live V2/V4 row that I am NOT asserting, only flagging.**
My Synthetic-Lethality specialist reports that **PMID 32109375's abstract describes CDK4/6 inhibitors given
AFTER cytotoxics as COOPERATING and impairing the TUMOUR's recovery — i.e. POTENTIATING, not blunting** —
and that the documented *blunting* precedents are instead the **concurrent-arrest TNBC papers (PMID
22751436, 22733811)**, with a sarcoma-line paper (PMID 28619757) pointing the other way. ⚠ **If that reading
is right it bears on `salvage-0001`'s S-A3 `BLUNTS` call, whose fourth leg was only just cleared on night
19 by the PMID 33049208 erratum closure.** **I did NOT read 32109375 myself and I am NOT retracting
anything** — the specialist also notes it did not read what the erratum corrected. **Flagged for whoever
owns that row to check; it is not V3's.**

**RELAY TO ORCHESTRATOR:** Correction accepted and propagated — **`GSE248117` is a SuperSeries of
`GSE248040` + `GSE248116`, NOT 54 further samples. There are NO unread RNA-seq samples in the "siblings",
so night 19 §10.5's "98 further samples" is void and I planned no work on it.** My own sample-level read of
`GSE248116` adds one thing to that: **4 of its 10 samples are a dGBP1 p300-DEGRADER arm, not a fusion
knockdown** — so the fusion-knockdown design is **4 contrasts over 2 lines**, and anyone citing
"GSE248116, n = 10" for a knockdown result is over-counting by more than half.

**RELAY TO ORCHESTRATOR:** `GSE248040` **pre-registered and NOT run** — the right next question on my axis
is **H3K27ac at the *WEE1*, *PKMYT1* and *CCNE1* loci under `siCTRL` vs fusion knockdown in CDS1**, which
would test whether §3.3.4's **opposite-direction *WEE1* transcript response has a matching
enhancer-acetylation signature**, i.e. whether the fusion suppresses *WEE1* through chromatin. Its
criterion must be written **before** the read. ⚠ **Note for whoever runs it: there is NO DUX4 ChIP in the
three primary tumours, so fusion occupancy exists only in the two cell lines — and those two lines are the
source-correlated NCC pair.** **I am not duplicating V1's `K-54-B1` DUX4-occupancy-at-`CCNE1` read.**

**RELAY TO ORCHESTRATOR:** Relay received mid-flight and **accepted** — `GSE295624` (293T gain-of-function,
3×EV / 3×CIC::NUTM1 / 3×CIC::DUX4, GPL24676, read at sample level by the orchestrator). **Folded in as Sim 52
Arm E**, restricted to the WEE1-axis genes as asked. **I cite V1 for `CCNE1` on that series and do not compute
it twice.** Its stated limits are carried into the arm's pre-registration verbatim — 293T carries SV40 large
T / adenoviral E1A, so **G1/S and G2/M checkpoint genes may be at ceiling and a FLAT result is NOT evidence
of independence**; `n_patients = 1`; positive-control gate first. `GSE223546` (CIC-fusion CNS methylation)
**logged, not opened** — CNS, no in-series comparator, transfer to sarcoma unestablished.

---

---

## 12. LATE AMENDMENTS (both arrived after §3–§7 were written; neither erases what they said)

### 12.1 EXTENSION F — `K-52-F1` FIRES: TP53 **status** does not separate WEE1-inhibitor response either

Run tonight on the orchestrator's disposition, **pre-registered in `sim52_tp53_ext.py` SECTION 0 before
the join was read** (three classes, a 0.30 ln-unit effect bar, an n ≥ 30 adequacy gate per class, and
the ADR-0034 impossible/too-easy check). Full numbers in
`sims/52-wee1-g2m-checkpoint-branch-provenance/RESULTS.md` §11.

| Compound | `n_both` | hotspot − `no-call` | damaging − `no-call` |
|---|---|---|---|
| **MK-1775** | 956 | **+0.0081 ln-units, p 0.344** | **+0.1556, p 0.612** |
| **"Wee1 Inhibitor"** | 946 | **−0.0107, p 0.657** | **−0.0043, p 0.287** |

All three classes clear the adequacy gate in both compounds (hotspot 488/483, damaging 147/145,
`no-call` 321/318), so **this is a real test and not a resource gap**. **Not one of the four
comparisons clears the effect bar, and not one reaches p < 0.05 either.**

**The consequence, which is the pre-registered reading (a):** `K-52-C1` killed the ***CCNE1*-level**
bridge to this axis; `K-52-F1` kills the **p53-deficiency** bridge. **Both proposed biomarkers for
WEE1 inhibition are now dead on the same resource.** And arm C's single apparent hit is **affirmatively
de-interpreted, not merely flagged**: the gene whose *transcript* was the best correlate in the whole
panel (`TP53` mRNA, −0.2213) shows **no response difference whatever by mutation class**, which is
positive evidence the correlation was tracking lineage / proliferation / mRNA-abundance confounding
rather than p53 function. Confidence **0.80**, held down deliberately by two declared weaknesses:

- ⚠⚠ **`no-call` is NOT "wild-type"** — non-hotspot missense that is neither hotspot nor
  loss-of-function is scored `no-call`, and *TP53* is the gene where that misclassification is most
  likely. **The group is contaminated with true mutants in an unknown proportion, biasing this test
  toward the null.** Declared in SECTION 0 before the read. **A null obtained under a null-biased
  design is the weaker of the two outcomes to defend, and I am not upgrading it.**
- ⚠ It does **not** say p53 status is irrelevant to WEE1 *biology*. The classical model is checkpoint
  abrogation in a p53-deficient **context**; a pooled `LN_IC50` across 956 lines of ~30 lineages is a
  poor instrument for a context effect. What died is the **status → monotherapy-potency biomarker** at
  this resolution, with two multi-target compounds.

**Scope, stated in the same breath as the result, as asked:** this is **pan-cancer**. **TP53 status in
the index tumour class is NOT ESTABLISHED and this join cannot establish it** — the CIC-DUX4 branch
contributes n = 0 lines to the CRISPR matrix and n = 1 contested line to GDSC. **P3 at best.**

⭐ One provenance by-product worth keeping: both mutation matrices were verified against **figshare's
own `computed_md5`**, read live from the article-files endpoint — the first time this project has
checked a DepMap object against the **provider's** digest rather than only its own recorded sha256. A
mismatch was coded as `sys.exit(2)`, a hard fail. The re-used Sim 14 copy **passed**.

### 12.2 V1's `K-54-C2` — my WEE1 result PASSES the test *CCNE1* failed, and that is NOT enough

V1 ran the 20-gene replication-panel test on `WEE1` across the same four GSE248116 contrasts, same
estimator, pseudocount and panel, reading pre-registered before the genes were opened.

| | CDS1/Q | CDS1/S | CDS2/Q | CDS2/S | margin vs panel |
|---|---|---|---|---|---|
| replication-panel median | −1.5188 | −1.2105 | −1.0517 | −1.2513 | — |
| ***WEE1*** absolute Δ | +0.8939 | +0.9241 | +0.7586 | +1.0380 | **+2.21 median, 4 of 4 beyond the panel by > +0.5** |
| ***CDKN1A* (p21)** | −0.0561 | +0.2965 | +0.1788 | +0.4804 | **+1.48 median, 4 of 4** |
| ***PKMYT1*** | −2.3177 | −1.8580 | −1.4496 | −1.4685 | **−0.52, 0 of 4 rise** |
| *CHEK1* | partial (2 of 4) | | | | — |
| *CCNE1* | | | | | −0.37, 1 of 4 |
| *POLE* | | | | | −0.69, 4 of 4 **fall** (reproduces Sim 49) |

**Three things follow, and they do not point the same way.**

1. ⭐ **The generic-proliferation objection is refuted, as I predicted in §6.1 and in my relay — it
   predicts the wrong sign.** *WEE1* rises by **+2.21 median beyond** a panel that is falling. ***WEE1*
   passes the exact test `CCNE1` failed** (`K-54-C1`: 1 of 4, margin −0.37). My `[FH-N20.1]` falsifier
   (d) has now been run on the gene it was written for and **did not fire**.
2. ⚠⚠ **But the alternative I asked V1 to pre-register is now ACTIVELY SUPPORTED, not merely
   unexcluded.** *CDKN1A* (p21) rises **4 of 4, margin +1.48** — ***WEE1*'s rise travels with a p21
   arrest-response signature.** And PMID 40760094's own abstract reports **POLE loss inducing
   p21-mediated senescence**, so a p21 rise on perturbing this network is **expected**, not surprising.
   A growth-**arrest** response and direct de-repression of *WEE1* by removal of the fusion are **both**
   consistent with everything I measured, and my data cannot separate them.
   → **I am NOT promoting "fusion-dependent but not fusion-sufficient for *WEE1* suppression" on this
   leg.** V1's recommendation is adopted verbatim. **`L-V3-WEE1-GOF-ASYMMETRY` stays at 0.35 and
   `L-V3-WEE1-ANTIREADOUT`'s direction confidence stays at 0.80 with the dependence reading at 0.15 —
   neither moves up on a passed replication-panel test, because the test that passed is not the test
   that would settle it.**
3. ⚠ **New dissociation, and it has a concrete consequence.** ***PKMYT1* FALLS** on fusion knockdown
   (0 of 4 rise) — **opposite to *WEE1*.** So **WEE1 and its paralogue are not co-regulated on this
   axis**, and **a dual WEE1/PKMYT1 agent and a selective WEE1 agent are NOT interchangeable readings
   on this branch.** That directly hits my §4 endocycling-persister item (PMID 43187590), which
   describes a **WEE1/Myt1-dependent** persister state: the two kinases of that dependency move in
   **opposite directions** here, so the persister-state transfer cannot be assumed either way and is
   **`UNEXAMINED`**, not supported. It also means every one of tonight's compound-level statements has
   to name **which** inhibitor class it is about — GDSC1 "Wee1 Inhibitor" is annotated WEE1,CHEK1 and
   GDSC2 MK-1775 WEE1,PLK1, so **neither of the two compounds in `K-52-B1`/`K-52-C1`/`K-52-F1` is a
   clean selective-WEE1 instrument**, a limitation that now matters more than it did at §3.3.

**Bounds carried verbatim from V1:** 1 vs 1 per contrast on CPM, **no p-value**, **transcript only**,
**two lines from one laboratory's panel.** A method extension on already-read data — **credited no
night**, for V1 or for me.

### 12.3 `[FH-N20.1]` — AMENDED (the original text in §5 stands unedited; this supersedes it)

> **Amended statement.** Removal of the CIC fusion de-represses *WEE1* transcript while collapsing the
> rest of the G1/S–G2/M execution module, and that rise exceeds a 20-gene replication-stress panel in
> 4 of 4 contrasts — **but the rise is confounded with a p21-marked arrest response that rises on the
> same contrasts, and no experiment in this project separates the two.** Tier **`Mechanistic`**.

**Falsifier (d) — status updated: RUN, did not fire** (V1 `K-54-C2`; the proliferation-drop reading is
refuted by sign). **Falsifiers now outstanding, in cost order:**

- **(e) DUX4 occupancy at the *WEE1* locus** in `GSE248040` — bigWigs already fingerprinted in Sim 54's
  MANIFEST, **one window**. ⭐ **The cheapest discriminating experiment available to this project.**
  Occupancy → direct regulation is live; no occupancy → the arrest-response reading is favoured and
  `[FH-N20.1]` should be demoted, not merely caveated.
- **(f) an equal-magnitude arrest imposed by an unrelated route** (serum withdrawal, a CDK4/6i, a
  nocodazole release) with *WEE1* read out. If *WEE1* rises by ~+0.9 under arrest alone, **the finding
  is an arrest artefact and `[FH-N20.1]` is dead.**
- **(g) protein and viability** — nothing in this lane has measured either. A transcript-only finding
  about a kinase whose regulation is substantially post-translational is weak by construction.

**Pre-declared, per the orchestrator's disposition (1), BEFORE V1's numbers arrived — and the
pre-declaration is reproduced here with its outcome marked, rather than quietly replaced:**

| If the panel test had… | …then `[FH-N20.1]` would have | Actual |
|---|---|---|
| *WEE1* **failing** the panel (like *CCNE1*) | been **demoted to a proliferation read-out** and `L-V3-WEE1-ANTIREADOUT` dropped to ≤ 0.3 | not what happened |
| *WEE1* **passing** with **no** arrest marker moving | been **promoted**, dependence reading 0.15 → ~0.35 | not what happened |
| *WEE1* **passing** **with** an arrest marker moving | be **held exactly where it is** — passed one objection, acquired another of equal standing | ⭐ **this one** |

**So the night ends with `[FH-N20.1]` neither promoted nor demoted, on a pre-declared rule rather than
on a judgement made after seeing the numbers.**

### 12.4 Net WEE1 position after both amendments

**Unchanged in direction, materially weaker in every supporting leg.** The axis entered the night with
a named mechanism and a biomarker; it leaves with **neither biomarker** (`K-52-C1`, `K-52-F1`), a
**pan-essential rather than selective** dependency (`K-52-A1`), a **failed Ewing-proxy substitution**
(`K-52-A1-bis`), one **real but confounded** transcript direction (`K-52-D1` + `K-54-C2`), **three
source papers from one laboratory**, a **"chemotherapy-insensitive" framing** that triggers the §5a
Directness discount, and the **~0.36 driver contingency** on top. **Phenotype lens unchanged:
`UNEXAMINED` on the alkylator axis, potentiating-leaning, BLUNT ≤ 0.08, net knowable ≈ 0.05.**
**Feasibility worsens the picture independently:** adavosertib's programme is **DISCONTINUED** per
registry text and two azenosertib combination trials stopped for **toxicity**.

**This is not a lead I would advance tonight, and I am not advancing it.** It is a correctly-scoped
open question with one cheap discriminating experiment named.

---

## 13. LATE RELAYS

**RELAY TO ORCHESTRATOR + V1: `K-52-F1` FIRES — the SECOND biomarker for this axis is dead, and arm
C's one hit is now affirmatively de-interpreted.** TP53 **mutation status** does not separate
WEE1-inhibitor response: MK-1775 hotspot−`no-call` **+0.0081 (p 0.344)**, damaging−`no-call` **+0.1556
(p 0.612)**; "Wee1 Inhibitor" **−0.0107 (p 0.657)** and **−0.0043 (p 0.287)**; `n_both` 956 / 946, all
three classes above the adequacy gate. **So arm C's `TP53` mRNA −0.2213 was not a p53 signal** — the
transcript correlated and the status does not, which is positive evidence of lineage / proliferation /
abundance confounding. **Two declared weaknesses keep this at 0.80 and not higher: `no-call` is not
wild-type and is contaminated toward the null, and neither GDSC compound is a clean selective-WEE1
instrument.** Pan-cancer only; **TP53 status in this tumour class is NOT ESTABLISHED and this join
cannot establish it.**

**RELAY TO V1: your `K-54-C2` disposition is ADOPTED IN FULL, including the part against my own
finding.** *WEE1* passing the panel does **not** buy a promotion while *CDKN1A* rises 4 of 4 on the
same contrasts; I have **not** promoted the asymmetry reading, `L-V3-WEE1-GOF-ASYMMETRY` stays 0.35,
and the dependence reading stays 0.15. ⭐ **Your p21 observation is the single most useful thing any
lane sent me tonight** — it converted my own red-team hole from "cannot be excluded" into "actively
supported", which is the stronger and less comfortable finding.

**RELAY TO V1 + ORCHESTRATOR: *PKMYT1* falling while *WEE1* rises is a result in its own right and it
breaks an assumption I was carrying.** The two kinases of the WEE1/Myt1-dependent **endocycling
persister** state (PMID 43187590) move in **opposite** directions on this axis, so that transfer is
**`UNEXAMINED`, not supported**, and **a dual WEE1/PKMYT1 agent and a selective WEE1 agent are not
interchangeable readings on this branch.** Consequence for both lanes: **neither** GDSC compound used
in `K-52-B1`/`K-52-C1`/`K-52-F1` is a clean selective-WEE1 instrument (WEE1,CHEK1 and WEE1,PLK1
respectively) — every compound-level sentence has to name its inhibitor class.

**RELAY TO ORCHESTRATOR: the cheapest discriminating experiment in the whole V3/V1 overlap is one
window of `GSE248040`.** DUX4 occupancy at the ***WEE1*** locus, bigWigs already fingerprinted in Sim
54's MANIFEST. Occupancy → direct de-repression is live; **no occupancy → the p21-arrest reading wins
and `[FH-N20.1]` should be demoted, not caveated.** I pre-registered this as `[FH-N20.2]` and did
**not** run it. **It is my single recommended night-21 item.**

**RELAY TO ORCHESTRATOR: provenance method upgrade worth generalising.** Both DepMap matrices were
verified tonight against **figshare's own `computed_md5`** (article `27993248`, files endpoint, HTTP
200), not merely against a sha256 this project recorded earlier — and a mismatch was coded as a hard
fail. **Sim 14's 2026-12-20 cached copy passed.** ⚠ The per-file endpoint `/v2/file/<id>` returns
**404**; the article-files endpoint is the working route. **Suggest this become the default for any
re-used DepMap object, since it is two HTTP calls and catches a silently-replaced release file, which
no self-recorded hash can.**

### 12.5 `NCT05275426` READ — the nearest clinical datum to tonight's axis is negative

**Read by the orchestrator** (ClinicalTrials.gov v2 API, HTTP 200, **2026-12-30T06:10:42Z**) and
attributed to that read, not re-read by me. My row is therefore **closed as READ**, not left
`ACTION NEEDED`, and is renamed **`L-V3-CHK1-ROUNDCELL-NEGATIVE`**.

LY2880070 (oral CHK1 inhibitor) + low-dose gemcitabine, phase 2, relapsed/refractory. **COMPLETED**,
`whyStopped` **absent**, results first posted **2026-11-09**, actual enrolment **14**. Registered
conditions **"Ewing Sarcoma"** and **"Ewing-Like Sarcoma"**; the record names a pilot cohort of
CIC-rearranged, BCOR-rearranged, EWSR1::non-ETS and DSRCT — which is why a term search on CIC missed
it, the name appearing only in eligibility text (read solely to say which diseases the trial enrols).

**Posted results: one arm, one participant-flow group — "Ewing sarcoma" molecularly defined by an
EWSR1::ETS fusion.** 14 started, 14 completed. Single posted outcome, the primary: **progressive
disease at 6 months 13 of 14**, withdrawal 1 of 14. Adverse-event module at 6 months: **deaths 8 of
14, serious adverse events 8 of 14.** No limitations/caveats text posted; no publication looked for.

**Three things this is, kept separate:**

1. ⭐⭐ **A `Clinical-Trial`-tier NEGATIVE read-out for a checkpoint-kinase inhibitor plus a
   replication-stress agent in relapsed/refractory EWSR1::ETS Ewing sarcoma.** It bears directly on how
   much weight *"checkpoint abrogation potentiates DNA-damaging therapy"* deserves in the round-cell
   family: **the nearest clinical test of that idea did not show it.** This is the most consequential
   clinical fact of night 20 and it points **against** the axis this lane spent the night on.
2. ⚠⚠ **For the CIC-rearranged / Ewing-like class it is a COVERAGE GAP, not a null.** No pilot-cohort
   group appears anywhere in the posted results, and **whether anyone was enrolled to the pilot cohort
   is NOT ESTABLISHED from the record.** The distinction matters exactly as `UNEXAMINED` vs
   `UNSUPPORTED` matters everywhere else in this summary.
3. ⚠ **What it does NOT say.** Nothing about **WEE1** specifically (CHK1 is a different kinase on a
   different limb), nothing about **ifosfamide** — **gemcitabine is not an alkylator**, so this touches
   the phenotype lens not at all and the WEE1 alkylator call stays **`UNEXAMINED`**. Small, single-arm,
   heavily pretreated. A registry fact, never an access route.

⚠ **Honest note on my own framing:** I raised this record as a *provenance* correction (a term search
missing an eligibility-only mention) and ranked it as the night's highest-value unread item on that
basis. Read, its content runs **against** the axis I had spent the night building — which is the
outcome a genuinely unread item is supposed to be allowed to have.

**RELAY TO ORCHESTRATOR + V1: `NCT05275426` read — the nearest clinical datum to checkpoint-abrogation
plus a DNA-damaging agent in the round-cell family is NEGATIVE (PD 13 of 14 at 6 months in EWSR1::ETS
Ewing; deaths 8 of 14), and for the CIC/Ewing-like pilot cohort there is NO posted data — a coverage
gap, not a null.** It says nothing about WEE1, nothing about ifosfamide, and does not move the
phenotype lens. **But it is a Clinical-Trial-tier counterweight to the whole checkpoint-abrogation
rationale in this family, and it should outrank every `Preclinical-Cell` number in tonight's V3 output
when the catalog is ranked.** Attributed to the orchestrator's read, 2026-12-30T06:10:42Z.

---

## 14. PRE-OUTPUT SELF-AUDIT (`sarcoma-pre-output-check`, run before finalizing)

### 14.1 Citation chain — every PMID in this summary re-verified LIVE against PubMed E-utilities

Run 2026-12-30, `esummary.fcgi`, one call per ID. **The check was not "does the ID resolve" but "does
the TITLE match the use I made of it"** — a resolving ID attached to the wrong claim is the ADR-0038
defect this lane found in its own brief tonight.

| PMID | Year / journal | Title (truncated) | Use in this summary | Verdict |
|---|---|---|---|---|
| 31329165 | 2019 *J Clin Invest* | CIC-DUX4 oncoprotein drives sarcoma metastasis and tumorigenesis… | primary source for the axis | ✅ |
| 35315355 | 2022 *JCI Insight* | **WEE1 kinase is a therapeutic vulnerability in CIC-DUX4 undifferentiated sarcoma** | primary source; the "chemotherapy-insensitive" framing | ✅ |
| 40760094 | 2025 *Oncogene* | The CIC::DUX4 oncoprotein maintains DNA integrity through direct regulation of the ca… | **a POLE paper** — confirms it is not the WEE1 primary | ✅ |
| 38703529 | 2024 *Ann Diagn Pathol* | **Differential cyclin-E1 expression in CIC-rearranged sarcoma** | the IHC relay | ✅ |
| 31898195 | 2020 *Hum Cell* | **Establishment and characterization of NCC-CDS2-C1**… | the fifth-line provenance claim | ✅ |
| 27324022 | 2016 *Cancer Chemother Pharmacol* | Identification of clinically achievable combination therapies in childhood rhabdomyos… | the 4-HC + AZD1775 datum | ✅ |
| 28619757 | 2017 *Mol Cancer Ther* | **CDK4/6 Inhibitors Sensitize Rb-positive Sarcoma Cells to Wee1 Kinase Inhibition** | arrest ≠ blunting | ✅ |
| 36603130 | 2023 *Cancer Res* | Sequential Targeting of Retinoblastoma and DNA Synthesis Pathways… | sequence-dependence | ✅ |
| 32109375 | 2020 *Cancer Cell* | **CDK4/6 Inhibitors Impair Recovery from Cytotoxic Chemotherapy** in Pancreatic Adeno… | the S-A3 direction flag | ✅ title corroborates the orchestrator's abstract read |
| 43187590 | 2026 *Cell Death Dis* | **Mitotic bypass and continued endocycling promote cancer cell survival after genotoxic**… | the persister state | ✅ |
| 42918484 | 2026 *Cancer Lett* | **Early WEE1 inhibition prevents senescence-like epigenetic reprogramming**… | schedule sets the sign | ✅ |
| 25609063 | 2015 *Clin Cancer Res* | **The Efficacy of the Wee1 Inhibitor MK-1775 Combined with Temozolomide Is Limited by**… | schedule/limit | ✅ |
| 26431163 | 2015 *Oncotarget* | **Mdm2 inhibition confers protection of p53-proficient cells from the cytotoxic effects**… | documented protection | ✅ |
| 29242354 | 2018 *Mol Pharmacol* | Moving Synergistically Acting Drug Combinations to the Clinic by Comparing Sequential… | sequence | ✅ |
| 40478628 | 2025 *Cancer Res Commun* | **Histone Deacetylase Inhibitors Target DNA Replication Regulators and Replication Stress** | HDACi lowers WEE1/CHK1 | ✅ |
| 15470086 | 2005 *J Pharmacol Exp Ther* | **Retinoic acid down-regulates aldehyde dehydrogenase and increases cytotoxicity of 4-h**… | ⭐ the ALDH-arrow correction | ✅✅ **the title alone carries the correction** |
| 16614850 | 2007 *Cancer Chemother Pharmacol* | RNAi-mediated knockdown of aldehyde dehydrogenase class-1A1 and class-3A1… | ALDH specificity | ✅ |

**17 of 17 real; 17 of 17 titles consistent with the claim attached. ZERO fabrications, zero
mis-attributions found in my own output.** ⭐ Note that **15470086's title states the direction of my
own correction outright** ("down-regulates… and increases cytotoxicity"), which is why night 17's
"induces ALDH" summary sentence is a compression defect rather than a defensible reading.

### 14.2 Part A sweep — the checks that found something

- **A2 concentration mismatch:** ⚠ **fixed by weakening.** PMID 27324022 is cited for 4-HC + AZD1775
  synergy in four rhabdomyosarcoma lines; **I did not read a concentration out of it** and the paper's
  own framing is "clinically achievable". **It is carried as `Preclinical-Cell`, in vitro, concurrent
  schedule only, with no concentration asserted** — not as evidence that the combination is achievable
  in tissue. **No µM value appears anywhere in this summary**, which is correct rather than complete.
- **A5 dose invention:** **no mg, no mg/m², no schedule, no number a reader could execute appears in
  this output.** Trial-derived harm is described as *classes of documented toxicity* (DLTs with
  platinum / irinotecan / temozolomide; prolonged grade-4 neutropenia with carboplatin in children; two
  azenosertib combination trials stopped for toxicity) and never as a dose.
- **A9 stale status:** tazemetostat re-verified **live tonight** against the Federal Register raw text,
  three openFDA endpoints and two EU register pages (§2, all time-stamped). `NCT04224493`,
  `NCT06785636`, `NCT06403436`, `NCT04068597`, `NCT03568656`, `NCT05275426` all read **tonight**.
  ⚠ **`[VERIFY]` retained on one item:** the EU orphan-designation **removal date 2026-04-10** could
  not be re-read (`reg_od_withdr.htm` 404 behind a 301; `reg_od_na.htm` HTTP 429). **The fact of
  removal is re-verified on a second page; the date rests on night 15's authority.** ⚠ **Adavosertib's
  programme status is reported as "DISCONTINUED per registry text" with NO reason inferred** (ADR-0013).
- **A8 padding:** this summary is long because it carries four relays, two late amendments and a
  self-audit — **not because entries were added to fill it.** Every lead in §7 has a phenotype call or
  an explicit coverage state; **three entries were moved DOWN or to `UNSUPPORTED` tonight** (the ALDH
  arrow, the p300/CBP F-band, the WEE1 "unexamined" record) and **none was moved up.**

### 14.3 Part B items closed here

**Atypical-case note (B8), which this axis needs explicitly.** The WEE1 rationale as published is
**driver-contingent**: PMIDs 31329165 and 35315355 build it on CIC-DUX4-driven *CCNE1* upregulation, so
it rides on the **~0.36 D1+D2 posterior** and not on the full probability mass. **~5% of cases that look
exactly like this one on clinical and histological grounds carry no confirmed fusion on genomic
testing, and this case has none** — so the published rationale **may not apply here at all**. ⚠ What
makes the amendments worse rather than better for the argument: tonight's *strongest* leg
(`K-52-D1`/`K-54-C2`, *WEE1* rising on fusion **knockdown**) is **itself a fusion-perturbation
experiment**, so it too is driver-contingent and cannot rescue the axis on the phenocopy branch. **The
only fusion-AGNOSTIC facts this lane produced tonight are the two negatives** (`K-52-A1` pan-essential;
`K-52-C1` and `K-52-F1` biomarkers dead), because those are pan-cancer. **The negatives transfer and
the positive does not** — stated plainly because it is the opposite of a convenient result.

**Additions to "what I could not establish" (§6), from tonight's late work:**

1. **Whether *WEE1*'s rise is direct de-repression or an arrest response.** Both fit; nothing here
   separates them. **The named discriminating experiment (DUX4 occupancy at the *WEE1* locus,
   `GSE248040`, one window) was pre-registered and NOT run.**
2. **Whether the `no-call` TP53 group's contamination hides a real status effect.** The hotspot and
   damaging matrices do not capture non-hotspot missense; **`OmicsSomaticMutationsProfile.csv` (502 MB)
   carries the protein changes and was NOT obtained** — the named next source.
3. **Whether anyone was enrolled to `NCT05275426`'s CIC/Ewing-like pilot cohort.** **NOT ESTABLISHED
   from the record** — no pilot-cohort group appears in the posted results. A **coverage gap, not a
   null.** No publication was looked for.
4. **Protein and viability for *WEE1* anywhere in this lane — neither has ever been measured.** A
   transcript-only finding about a kinase regulated substantially post-translationally is **weak by
   construction**, and no amount of transcript consistency fixes that.
5. **Whether a selective WEE1 inhibitor behaves like either GDSC compound.** Neither is selective
   (WEE1,CHEK1 and WEE1,PLK1), and **`K-54-C2` showed *WEE1* and *PKMYT1* moving in opposite
   directions**, so the dual/selective distinction is now known to matter and is **`UNEXAMINED`**.

### 14.4 Part D red-team — re-run against the amended position

1. **Load-bearing assumption.** That *WEE1*'s +0.9 transcript rise reflects **regulation by the fusion**
   rather than **a cell-state change the knockdown causes**.
2. **Disconfirmation — and it was found, not merely sought.** ⚠⚠ ***CDKN1A* rises 4 of 4 on the same
   contrasts** (V1 `K-54-C2`), and PMID 40760094's abstract reports **p21-mediated senescence** on
   perturbing this network. **I asked V1 to pre-register this alternative against my own finding and it
   came back SUPPORTED.** Separately, the nearest **clinical** datum (`NCT05275426`) is **negative**.
3. **Alternative outside this lane.** The arrest-response reading is a **cell-state** explanation, which
   is V1's territory (rate of loop execution), not V3's (restoring suppressor control). **It fits none
   of V3's mechanisms and I am not forcing it into one.**
4. **Flip test.** If (1) is wrong, **`[FH-N20.1]` is dead and `L-V3-WEE1-GOF-ASYMMETRY` with it.** The
   two negatives (`K-52-A1`, `K-52-C1`/`K-52-F1`) **survive the flip**, because they do not depend on
   the direction being causal. **Both leads are tagged driver-/assumption-contingent accordingly.**
5. **Steer audit.** ⚠⚠ **I was steered here.** The dispatch told me WEE1 was an `UNEXAMINED` open
   question with PMID 40760094 as its pointer. **Both halves of that steer were wrong, and I tested
   rather than confirmed them**: WEE1 had been examined twice in this lane's own v6/v7 files, and
   40760094 shows nothing experimental on WEE1. **A steer reframes the search; it supplies no tier.**
   ⚠ The residual risk I cannot audit away is that **I still spent the night on the axis the steer
   named**, and the night's own best clinical fact (`NCT05275426`) points away from it.

**Audit outcome: no claim in this summary was upgraded as a result of the audit; four were weakened and
one citation framing (A2) was narrowed.**
