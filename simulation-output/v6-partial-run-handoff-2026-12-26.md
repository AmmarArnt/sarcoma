# Run 6 — partial dispatch of `v1-lead` and `v3-lead` (2026-12-26)

**Status: STOPPED MID-RUN on a session usage limit. This is not a finished vector run and not a catalog
release.** **Five** specialist files were completed and are committed; two were not written, and **neither
lead summary exists**. Nothing here has been reconciled by a lead.

**V1's specialist tier is COMPLETE (3 of 3)** — it needs only its lead summary. V3 is 2 of 4.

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
| `v3-lead` | PROTAC / ASO | `v3-hot-patching/v6/clinical-experimental.md` | **NOT WRITTEN** |
| `v3-lead` | Synthetic Lethality | `v3-hot-patching/v6/synthetic-lethality.md` | **NOT WRITTEN** |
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
  - Era-A files are not edited (ADR-0025 §1), so **those violations still stand in the June files.** This is a
    pattern across the Era-A V1/V3 tier, not one file, and it is an owner-level decision alongside §3.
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
2. **`v1-lead` needs no specialist re-run at all** — all three of its files are done. Re-dispatch it only to
   reconcile and write `v1-summary-v6.md`. Re-dispatch `v3-lead` with **PROTAC/ASO** and **Synthetic
   Lethality** outstanding. The five finished files should be handed to their leads as completed input,
   **not regenerated** — their live verifications are stamped 2026-12-26 and regenerating them would both cost
   the tokens again and lose the verification record.
3. Both leads still owe their reconciliation and their consolidated summary, including the
   `MHC-I Upregulation Candidates` top section for V3 (its framing blocks are already drafted in the
   epigenetic file and can be carried verbatim).
4. Re-verify anything perishable again if resumption slips past a few days — the 2026-12-26 stamps are the
   whole point of the refresh and they decay.
5. Decide, separately and at owner level, what to do about the twelve defective Era-A PMIDs in §3.

---

*Research simulation / hypothesis generation only. Not medical advice, not a protocol, not a second opinion.
Nothing in this run assesses any individual's regimen or recommends starting, stopping, delaying, substituting
or sequencing any therapy. Regulatory and trial status is perishable from 2026-12-26.*
