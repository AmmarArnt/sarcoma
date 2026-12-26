# Run 6 — partial dispatch of `v1-lead` and `v3-lead` (2026-12-26)

**Status: STOPPED MID-RUN on a session usage limit. This is not a finished vector run and not a catalog
release.** **All seven specialist files completed** and are committed. **Neither lead summary exists**, and
**nothing here has been reconciled by a lead** — which is the whole of what is missing.

**V1 is 3 of 3 and V3 is 4 of 4.** Every specialist finished; both leads were stopped before reconciling. So
the remaining work is exactly two reconciliation passes — no specialist needs re-running.

This file is the handoff state. It is written here, next to the run-6 output, **deliberately not** into
`handoff/HANDOFF.md` or `simulation-output/leads-register.md` — see §6.

- **Base:** `origin/main` @ `bda2532` (night 14, PR #59), which carries the PR #58 audit edits to both agent files.
- **Run number:** N = 6 (`scripts/dispatch.py check`, exit 0; NER grounding runnable offline, all weights cached).
- **Dispatch scope:** the owner's approved narrow option B — `v1-lead` and `v3-lead` only. `v2-lead`, `v4-lead`
  and `mrna-vaccine-lead` were **not** dispatched; the Wave-2 gate stays shut by intent (audit §3, §5, §6).
- **Why these two:** a literature and evidence refresh of the two vectors not re-run since **2026-06-14**. The
  last vector summaries on disk are run **v3** — `protocol-v4` and `protocol-v5` were both written without a
  vector re-run, which is the staleness the audit flagged.

---

## 1. What finished and what did not

| Lead | Specialist | Output | Status |
|---|---|---|---|
| `v1-lead` | Bioavailability | `v1-rate-limiting/v6/bioavailability.md` | **FINISHED** (reported in full) |
| `v1-lead` | Supplement | `v1-rate-limiting/v6/compound-pharmacology.md` | **FINISHED** (file complete; no agent report received) |
| `v1-lead` | Food | `v1-rate-limiting/v6/food-sources.md` | **FINISHED** (landed during shutdown; reported in full) |
| `v1-lead` | — | `v1-rate-limiting/v1-summary-v6.md` | **NOT WRITTEN** |
| `v3-lead` | Epigenetic Therapy | `v3-hot-patching/v6/epigenetic-reprogramming.md` | **FINISHED** (file complete; no agent report received) |
| `v3-lead` | Differentiation Therapy | `v3-hot-patching/v6/differentiation-therapy.md` | **FINISHED** (landed during shutdown; no agent report received) |
| `v3-lead` | PROTAC / ASO | `v3-hot-patching/v6/clinical-experimental.md` | **FINISHED** (landed during shutdown; reported in full) |
| `v3-lead` | Synthetic Lethality | `v3-hot-patching/v6/synthetic-lethality.md` | **FINISHED** (landed during shutdown; no agent report received) |
| `v3-lead` | — | `v3-hot-patching/v3-summary-v6.md` | **NOT WRITTEN** |

All four completed files end with their proper closing matter and were checked as complete rather than
truncated mid-write. `differentiation-therapy.md` landed between the pre-shutdown inventory and the commit —
it was verified complete (16 sections, full bibliography) and scope-clean before being included, and it
reports its EMA lookup as a **block**, not a zero ("EMA — blocked, not read"), per ADR-0026. Both leads were stopped by the dispatcher, not by failure; each had completed its own
lead-level reading and live verification and was waiting on specialists.

**Both leads reported their last internal step before being stopped:** `v1-lead` — "specialists are running,
loading my own skills and continuing context work"; `v3-lead` — "while the specialists run, I'll do the
lead-level live verification myself."

## 2. The one thing to read first — tazemetostat may be worse than the agent file records

`v3-hot-patching/v6/epigenetic-reprogramming.md` is the most consequential surviving file. Its live
re-verification found a **material escalation** beyond what `.claude/agents/v3-lead.md` carries ("US
indications withdrawn 2026-03-09, never approved for any round-cell sarcoma"):

- **PMID 42599162** (*Clin Cancer Res*, 2026) states Ipsen withdrew tazemetostat **"from all markets and
  indications"** in March 2026 after SYMPHONY-1 (hematologic second primary malignancies **5.7% vs none** in
  controls), and **argues the myeloid risk is on-target EZH2 biology** — i.e. a risk bearing on *other* EZH2
  programmes, not a one-drug problem. The file correctly tiers this `Mechanistic`: it is a perspective and an
  argument, **not trial data**.
- The FDA drug-alert page ("content current as of 05/11/2026") records 18/318 (5.7%) as of 2026-03-06, three
  deaths, Ipsen's **plans** to withdraw, and all expanded-access programmes discontinued. openFDA reads
  marketing status **"Discontinued"** for NDA211723.
- The file flags honestly (§"What I could not establish", item 6) that it could **not** establish whether the
  US withdrawal has been *executed* versus announced.

**Implication for V3 that no lead got to reconcile:** if the myeloid risk is on-target class biology, that
conditions the entire EZH2i line in this vector — which is the line the MHC-I bridge was built on. This needs
a lead's judgement before it reaches any catalog text. It is recorded here, not acted on.

### 2a. A second, independent conflict with `protocol-v5` — p300/CBP vs retinoids

Reported by the Differentiation specialist (its §11, FH-2) and **also unreconciled**: p300/CBP inhibition and
retinoids are expected to **antagonise** each other, because RAR/RXR transcription uses p300/CBP as a
coactivator. **`protocol-v5` carries p300/CBP inhibition as its top MHC-I bridge**, so if this holds, the
catalog's leading bridge is in tension with the retinoid differentiation track.

The specialist is explicit that the mechanism is textbook, that it offers **no direct citation**, and that
**no source tests it** — so this is `Mechanistic` at best and belongs in the forward lane, not in catalog
text. Two separate threads now bear on `protocol-v5`'s MHC-I bridge from opposite directions (EZH2i class
safety in §2, p300/CBP–retinoid antagonism here). Neither is resolved and neither should move the catalog
without a lead.

### 2b. The tazemetostat withdrawal DATE in our own files is wrong

The PROTAC/ASO specialist pinned the primary regulatory record, and it does not say what `CLAUDE.md` and
`.claude/agents/v3-lead.md` say:

- **Federal Register 2026-12367 (91 FR 37120, 2026-06-22):** FDA approval withdrawn **"as of June 22, 2026"**;
  Epizyme notified FDA on **2026-03-06**.
- **2026-03-09**, the date carried throughout this repository, is **Ipsen's market-withdrawal announcement**,
  not the FDA withdrawal. They are two different events roughly three months apart, and our files conflate them.
- **"Worldwide" is overstated.** HUTCHMED (2026-03-09, China/HK/Macau) and Eisai (2026-03-19, Japan) acted separately.
- openFDA **lags** the Federal Register: `drugsfda` reads "Discontinued" with no 2026 withdrawal submission, the
  label is still effective 20260429 **with both indications present**, and NDC `marketing_end` is 20290430. An
  openFDA-only check would have missed the withdrawal entirely.
- **EMA:** orphan designation withdrawn April 2026; no EU marketing authorisation found. **This contradicts
  `translational-feasibility-layer.md`, which carries "F3 (EU)".** The specialist did not edit that layer.

This corrects a standing statement in `CLAUDE.md`, so it needs an owner-level decision rather than a quiet
edit. Separately, the 18/318 SPM figure is **only partly verified** — PMID 42599162 supports *5.7% vs none*,
not the 18/318 numerator.

### 2c. BET and EZH2 dependence in CIC-DUX4 rests on a misattributed citation

The most consequential of six defects the PROTAC/ASO specialist found in its own June file: **PMC10814785
(PMID 38275898) contains zero mentions of BRD4, EZH2 or CDK4**, checked by full-text grep. The June file cited
it for BET/EZH2/CDK4 dependence in CIC-DUX4. **That dependence claim is therefore unsupported**, and the
specialist downgraded it. Likewise **dCBP-1 was misattributed** to PMC8511258 (which is iP300w, zero mentions
of dCBP or degrader), so June's Forward Hypothesis 2 is **retracted**.

This matters beyond V3: BET and CDK4 are V1's rationale too. Recorded, not fixed; Era-A files untouched.

### 2c-bis. "CDK4 is driver-robust" no longer holds as written — and that is a V1 claim

`CLAUDE.md` and `.claude/agents/v1-lead.md` both carry that V1's throttle and cell-cycle targets "were found
largely driver-robust (Sim 8)". The Synthetic-Lethality specialist **withdraws that for CDK4**: CDK4 is
expressed on both branches, but on the CIC branch **`CCND2` and `CCNE1` sit above the Ewing maximum, `CDK6` is
at the assay floor in all three CIC-DUX4 lines, and `RB1` is lower.** A CIC-branch CDK4 dependency is
therefore **unmeasured**, not robust.

The hard constraint underneath it: **none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix at all
(n = 0)**, so *every* CRISPR number in this vector is an Ewing-proxy **P1** number. Reported as a **block, not
a zero** (ADR-0026) — DepMap PRISM and CTRP are access blocks; Project Score/Sanger, BioGRID ORCS, GEO custom
screens and bioRxiv were not searched.

Provenance is good: the run **reproduced Sim 2's nine Ewing means to within 0.005** and its file checksums
match the `sims/02` and `sims/14` manifests. It also declares a comparator difference from v5 (selectivity
computed against all lines *including* Ewing) as **a different quantity, not a failed reproduction** —
exactly the ADR-0030 discipline.

### 2c-ter. A standing layer's "reservoir-disjoint" framing is not supported for GPX4

**GPX4 is a dependency in 27/27 Ewing lines** (mean −1.569, selectivity −0.736) — and those are the **bulk,
CD99-high** lines. So the reservoir-disjoint framing in **ADR-0021 / `chemosensitivity-ddr-cellstate-layer.md`
FH-10.2 is not supported for GPX4**, which was supposed to be the persister-selective arm against CDK4/6i on
the bulk. The specialist asks that the layer's wording be tagged `[VERIFY]` and is explicit that **the layer
is not retracted**. It did not edit the layer.

Also of note, as a worked example of the research-assist boundary holding: June's claim of "limited in vivo
effect of palbociclib" is **withdrawn** because the only retrievable abstract (PMID 28404587) says palbociclib
*blocked* mouse CDS growth — and the `entail` model had scored the opposite claim as entailed (0.67). The
specialist caught it by **re-reading the abstract**, which is precisely what `docs/12`'s boundary requires.

### 2d. One registered trial does name this phenotype

**`NCT06414434` (BTX-A51), ACTIVE_NOT_RECRUITING**, registered 2024-05-07 — the only registered trial found
naming **CIC-rearranged sarcoma** as a target. New to the file, not new to the world. Also newly cited:
**PMID 40093518** (BT-O2C, a published CIC::DUX4 p300 degrader) and **PMID 41299516** (p300/CBP restores MHC-I
in a CIC::DUX4 mouse model) — the latter an independent experimental statement in the same direction as
`L-D1-CAUSAL`, though it does **not** rescue that row's in-silico number, which the specialist correctly
carried at 0.25 (night 13) rather than +0.2895.

## 3. Citation integrity — twelve defective Era-A PMIDs (recorded, NOT fixed)

The Bioavailability specialist checked every Era-A PMID in its scope against live NCBI on 2026-12-26.
**Eleven resolve to unrelated papers and one returns no record.** Examples: the "Cheng 2001" PMID is a
pharmacy-history article; the "Lee 2002 EGCG" PMID is a p53 paper; the "Clarke 2011 sulforaphane" PMID is an
ECG paper.

- Correct replacements found: **11712783, 12376503, 9816216, 18950181, 20638827, 18505970, 21413691**; the
  curcumin P-gp citation is replaced by **21506134** and **18480186**.
- **No verified replacement** exists for the berberine "~1%" bioavailability figure — that figure stays `[VERIFY]`.
- The twelve appear in: the `bioavailability.md` files, the `v1-summary*` files, `protocol-v1/v3/v4.md`, and
  `supplement-protocol*.md`. They were **grep-confirmed absent** from `protocol-v5.md` and `findings-ranking.md`.
- **Per ADR-0025 §1 these were recorded, not quietly fixed.** No Era-A file was edited. This needs a dated
  correction record — which is a decision for the owner/Carol, not something this run should have taken.
- Separately: **PMID 38910277 is withdrawn** (PubMed type "Retracted Publication"), verified live. It is not
  cited as support in the new file; the case there is built from primary studies.

`v1-rate-limiting/v6/compound-pharmacology.md` §1 carries its own parallel citation-integrity findings against
the Era-A v3 files, and likewise states it did not edit them.

**Independently corroborated by a third specialist.** The Food specialist separately checked the PMIDs in
`v1-summary-v3.md` against live NCBI and found **six** that resolve to unrelated papers — and **five of its six
corrections match the Bioavailability specialist's list exactly**, having been reached by a different agent
from a different file:

| Wrong PMID | Resolves to | Correct PMID |
|---|---|---|
| 21593198 | an ECG paper | 21816223 |
| 18539765 | a palliative-care paper | 18950181 |
| 20674321 | a *Candida* immunity paper | 20638827 |
| 11763884 | a pharmacy-postcards paper | 11712783 |
| 8693961 | a Japanese urology paper | 9816216 |
| 18612170 | a plant-botany paper | 18505970 |

Two independent agents converging on the same corrections means **this defect is real and reproducible, not one
agent's retrieval error.** It also means the defect spans at least `v1-summary-v3.md` and the
`bioavailability.md` files. ATBC and CARET, which carried no PMIDs in v3, are now verified as **8127329** and
**8602180**.

## 4. Scope audit — done by the dispatcher, because no lead reconciliation happened

The leads were stopped before reconciling, so the `SCOPE.md` enforcement duty assigned to them was not
exercised by them. I ran it directly over all three surviving files:

- **Person-directed imperatives** (`you should` / `patient should` / `start taking` / `stop taking` /
  `recommend starting|stopping` / `discontinue`): **no violations.** Every `discontinue`/`Discontinued` hit
  refers to a *drug product's* marketing status or a *trial arm*, never an instruction to a person.
- **Era-A "[PATIENT TAKING]" construct / `currently taking` / `his|her regimen`:** **absent.**
- **Per-person helping/neutral/harmful verdicts** (`safe for him|her|them|the patient`): **absent.**
- **Nothing needed striking in the new files.** But **two specialists independently report that the Era-A June
  files they superseded contained real `SCOPE.md` violations**, which they correctly did not reproduce and
  recorded as superseded:
  - **Differentiation:** the June file's **"Patient Regimen Assessment"** section, "this patient's" framing
    around juicing, supplements and upcoming chemotherapy, per-component **"neutral / helpful" ratings**, and a
    timing flag ("raise before/while starting high-dose ifosfamide") — `SCOPE.md` boundaries 1, 3, 4 and 5.
  - **Food:** a **"Patient Case Anchor"**, `[PATIENT TAKING]` tags, and a forward hypothesis about
    **sequencing compounds against a treatment window** — boundaries 1, 3 and 4.
  - **PROTAC/ASO** (its defect D5): June §4's **"Practical implication for this patient"**, plus **a quoted
    valemetostat trial dose** in an actionable form — phenotype-not-person, and no dose a reader can act on.
  - Era-A files are not edited (ADR-0025 §1), so **those violations still stand in the June files.** **Three
    of the seven specialists independently found one in the file they superseded** — this is a pattern across
    the Era-A V1/V3 tier, not one file, and it is an owner-level decision alongside §3.
- The Bioavailability specialist additionally self-reports moving trial doses out
  of table cells into one prose paragraph (§4.2) so no reader can read a dose column down — which is the
  `SCOPE.md` "cited as literature, never as a column" rule applied correctly.
- All three files close with a no-medical-advice statement routing regimen questions to the treating
  oncologist and hospital pharmacist.

One **cosmetic defect, not corrected**: `epigenetic-reprogramming.md` stamps its perishable block "perishable
from 2026-12-27" while the run date is 2026-12-26. Recorded rather than silently edited (ADR-0025 §1).

## 5. Constraint compliance for this dispatch

- **No protocol version was written.** `protocol-v5.md` remains the headline catalog; `protocol-v4.md` and
  earlier remain preserved baselines (ADR-0022). No `protocol-v6.md` exists.
- **No register row was added**, and `findings-ranking.md` was not touched.
- **Nothing under `sims/` or `handoff/` was touched.**
- **The README, `CLAUDE.md` and `CASE-BASELINE.md` were not re-pointed** at anything.
- **Nothing is promoted and nothing reached the owner.** The multi-night independent-corroboration bar is
  unchanged and remains Carol's to apply. Every candidate in the surviving files is a candidate only.
- `dispatch.py gate` will report **partial** rather than empty after this. Per the dispatch instructions that
  is **expected and accepted** and is not something to fix.

## 6. Why this file is here and not in `handoff/HANDOFF.md` or `leads-register.md`

The wrap-up instruction asked for this state to be written into `handoff/HANDOFF.md` and
`simulation-output/leads-register.md`. **Both are forbidden to this dispatch**, explicitly and with a stated
reason: night 15 starts at 1 AM from `origin/main`, both files are tracked and owned by the nightly lane, and a
divergent edit on this branch would collide at merge and cost a night. `handoff/HANDOFF.md` is 193 KB and
tracked; `leads-register.md` is tracked.

So the state lives here instead — a new, previously untracked path that night 15 cannot collide with — and it
is written to be self-contained, which is what "tomorrow night can continue from it alone" actually requires.
**Carol should decide** whether to fold this into `handoff/HANDOFF.md` after night 15 has landed, or leave it
standing where it is. Flagged rather than resolved unilaterally.

## 7. How to resume

1. Re-cut from `origin/main` **after night 15 lands**, and re-apply this branch's three specialist files.
2. **Neither lead needs any specialist re-run** — all seven files are done. Re-dispatch each lead **only to
   reconcile and write its summary** (`v1-summary-v6.md`, `v3-summary-v6.md`), handing it the finished files
   as completed input. **Do not regenerate them**: their live verifications are stamped 2026-12-26 and
   regenerating would cost the tokens again and destroy the verification record. This is the cheap half of the
   run — the expensive half is already paid for.
3. Both leads still owe their reconciliation and their consolidated summary, including the
   `MHC-I Upregulation Candidates` top section for V3 (its framing blocks are already drafted in the
   epigenetic file and can be carried verbatim).
4. Re-verify anything perishable again if resumption slips past a few days — the 2026-12-26 stamps are the
   whole point of the refresh and they decay.
5. Decide, separately and at owner level, what to do about the twelve defective Era-A PMIDs in §3.
6. **Seven candidate lead-register items** are named by the Synthetic-Lethality specialist for a later night to
   triage (it did **not** write them to the register, per this dispatch's limits): the transcription-machinery
   family; MCL1/BCL2L1 state-contingency; GPX4 bulk-dependency vs the persister framing; CAMPFIRE and the
   phase-2 CDK4/6i results; the PARP + irinotecan ORR; the EWS::FLI1–DHX9 mechanism vs SLFN11 mediation; and
   CCNE1/CCND2/POLE expression on the CIC-DUX4 branch. Each needs the normal multi-night independence test
   before it means anything.
7. **Two specialists independently tagged the tazemetostat `2026-03-09` date `[VERIFY]`** before §2b pinned
   the Federal Register. Treat §2b as the live answer and re-verify rather than carrying either date forward.

---

*Research simulation / hypothesis generation only. Not medical advice, not a protocol, not a second opinion.
Nothing in this run assesses any individual's regimen or recommends starting, stopping, delaying, substituting
or sequencing any therapy. Regulatory and trial status is perishable from 2026-12-26.*
