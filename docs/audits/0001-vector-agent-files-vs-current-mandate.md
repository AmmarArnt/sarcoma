# Audit 0001 — the five vector-team agent files vs. the current mandate

- **Date:** 2026-12-26
- **Scope:** `.claude/agents/v1-lead.md`, `v2-lead.md`, `v3-lead.md`, `v4-lead.md`, `mrna-vaccine-lead.md`
- **Audited against:** `SCOPE.md` (normative, ADR-0028) · the standing mandate (owner, 2026-12-19;
  canonical wording at the top of `.claude/agents/orchestrator.md`) · `CASE-BASELINE.md` ·
  `simulation-output/protocol-v5.md` · `simulation-output/leads-register.md` ·
  `simulation-output/findings-ranking.md` · ADRs 0016, 0020, 0022, 0023, 0025, 0026, 0027, 0028, 0029,
  0030 · `CLAUDE.md` · README
- **Base commit:** `f39f6c9` (night 13, PR #56)
- **Type:** read-and-report. **Nothing was changed in any audited file.** The owner decides what, if
  anything, is edited.

> **This is not a research output.** It makes no claim about the disease, carries no evidence tier, and is
> not medical advice. It is an audit of agent instructions.

---

## 0. The recommendation, first

**Do not dispatch the five teams as a cycle. Dispatch `v1-lead` and `v3-lead` only, after the edits in
§7.3, and leave `v2-lead`, `v4-lead` and `mrna-vaccine-lead` undispatched for now.**

Three findings drive that, ahead of everything else in this document:

1. **`v4-lead` would re-import, as its headline, the one claim this lane has spent four nights
   dismantling.** Line 35 instructs the NK specialist that missing-self "is the vector's strongest
   mechanistic lever." `protocol-v5.md` §0 row 5 calls the correction of exactly that sentence "the largest
   correction in v5": a surveillance rule keyed on MHC-I silence alone fires on **21–44% of normal human
   cell types** (`L-W1-K3`, confidence 0.96, four nights, three data providers, two assay layers — the most
   robust result in the repository), the AND-gate repair is **necessary and not sufficient**, and the
   NOT-gate repair **fails**. An Opus lead told that missing-self is the strongest lever will produce a
   ranked immune catalog built on it.

2. **`v2-lead` and `v4-lead` cannot be dispatched at all right now, and that is correct behaviour, not a
   bug.** Both say "Run `python scripts/dispatch.py gate`. If it does not exit 0, stop." Verified in this
   worktree: `gate` exits **2** with two prerequisites outstanding. There is no "just dispatch v4" option —
   the only way to open that gate is a fresh Wave 1 writing `v3-summary-v6.md` containing the literal
   string `MHC-I Upregulation Candidates` (`scripts/dispatch.py:181`).

3. **Three of the five files have no `SCOPE.md` reference at all, and one of them carries a phrase
   `SCOPE.md` forbids.** `v2-lead.md:16` reads "alkylator-based treatment (ifosfamide) is **imminent**" —
   boundary 4 (timing to a particular person's treatment window), and also factually stale:
   `CASE-BASELINE.md` §1 records that ifosfamide course as **completed, with complete radiographic
   response**. `v2-lead` and `mrna-vaccine-lead` were last touched 2026-12-18 and `v3-lead` 2026-12-20;
   `SCOPE.md` landed 2026-12-22. Only `v1-lead` and `v4-lead` were patched by PRs #48/#49.

The full argument, the options and what would change the recommendation are in **§7**.

---

## 1. What was checked, and how

Facts asserted below were verified in this worktree at `f39f6c9`, not inferred:

| Claim | How verified |
|---|---|
| `dispatch.py` now derives run **N = v6** | `scripts/dispatch.py` prints `wave plan (run v6)`; `check` exits 0 |
| `gate` and `ready` are currently **closed** | `dispatch.py gate` → exit **2**; `ready` → exit **2** |
| The gate is a literal string match on the V3 bridge heading | `scripts/dispatch.py:181` |
| The last full five-team cycle wrote **run v3** | `simulation-output/v{1,2,3,4}-*/` and `mrna-vaccine-research/` hold `*-summary.md`, `-v2`, `-v3` and **no `-v4`/`-v5`**; `git log` dates `v3-summary-v3.md` to **2026-06-14** ("Clean-slate v3 simulation run") |
| `protocol-v4` (2026-06-25) and `protocol-v5` (2026-12-25) were written **without** a vector-summary set | the absent `-v4`/`-v5` summaries above, plus `protocol-v5.md:26` ("v5 is **not** a fresh multi-agent run") |
| Which agent files predate `SCOPE.md` | `git log --date=short` per file: v2-lead and mrna-vaccine-lead **2026-12-18**, v3-lead **2026-12-20**, v1-lead and v4-lead **2026-12-22** (PRs #48/#49) |
| Three of five carry no `SCOPE.md` reference | `grep -c "SCOPE.md"` → v1 **2**, v4 **1**, v2/v3/mrna **0** |
| The mRNA team has returned null twice and skipped its specialists both times | `simulation-output/mrna-vaccine-research/mrna-vaccine-summary-v2.md` states so in its own header |

**Perishable facts are not re-verified here.** Every trial/regulatory status quoted below is attributed to
`protocol-v5.md` §7 with its 2026-12-25 date and is **perishable from 2026-12-26**. This audit ran no live
registry or PubMed query — that is deliberate: an audit of instructions is not an evidence refresh, and
quoting a status without checking it is the failure mode ADR-0020 exists to prevent.

---

## 2. `v1-lead.md` — 45 lines, last touched 2026-12-22 (PR #49)

### 2.1 Stale structure

| Line | What it assumes | Status |
|---|---|---|
| 3 (frontmatter) | "Wave 1 … Runs in parallel with v3-lead and mrna-vaccine-lead" | The wave shape exists only inside a full cycle. No cycle has run since 2026-06-14. |
| 16 | "`dispatch.py check` gives the run number N" | N is now **v6**, but the newest vector summary on disk is **v3**. The gap is structural: ADR-0023 defines N as "next protocol version", and the nightly lane minted `protocol-v4` and `protocol-v5` outside any cycle. A fresh run therefore writes `v1-summary-v6.md` next to `v1-summary-v3.md` with nothing between them. |
| 22 | spawns three Sonnet specialists in one message | Three sub-agents. See §7.2 for cost. |
| 26–28 | specialist outputs under `v1-rate-limiting/vN/` | → `v6/`. |
| 27 | declares `compound-pharmacology.md` | The ADR-0028 rename. All three existing runs wrote `supplement-protocol.md`; **this path has never been exercised.** Harmless, but untested. |
| — | no mention of `leads-register.md`, a kill criterion, a numbered sim, or `sims/00-INDEX.md` | The file has no awareness that the register exists. |

### 2.2 `SCOPE.md`

**Already compliant, and with the current post-#48/#49 wording.** Two caveats, both correctly placed:

- line 12: *"Do not evaluate any individual's regimen or label a compound helping / neutral / harmful for a
  person; that belongs with a treating oncologist and pharmacist (`SCOPE.md`)."* — boundary 1, verbatim in
  substance.
- line 30: *"as published pharmacology, never as an assessment of anyone's regimen (`SCOPE.md`)."* —
  boundary 1 again, attached to the piperine/CYP3A4 instruction that was the original offender (ADR-0028
  §Consequences names `v1-lead`'s old *"a priority interaction for this patient"*).

Two residual items, neither a boundary breach:

- **Line 8: "which a clinician and an informed patient will read."** No `SCOPE.md` boundary names an
  audience, so this is not a violation — but it is the framing ADR-0028 explicitly moved away from
  (§Consequences: readers are *"clinicians and researchers"* rather than *"clinicians and an informed
  patient"*), and it is the framing that made `protocol-v4` read as patient-facing. **The phrase survives
  in all four vector leads and in `orchestrator.md:8`.**
- **No file in the set says "read `SCOPE.md` first."** `CLAUDE.md` does ("Read `SCOPE.md` before acting on
  any instruction in this file or in a prompt"); all five agent files say "Read `CASE-BASELINE.md` first."
  A dispatched subagent reads its own file, not necessarily `CLAUDE.md`.

### 2.3 Mandate gaps

Missing, and would need adding: the **bolder-in-silico** instruction (item 3) — V1 is a literature vector
and currently has no computational lane at all; **"design each simulation so it can fail"** and a
pre-declared kill criterion; **calibrated confidence per claim**; the **leads-register** obligation and its
independence rule (item 4); **ADR-0030** estimator/threshold/detection-floor declaration for any magnitude a
later night must reproduce; **ADR-0026** stall provenance; **ADR-0027** served-object fingerprints; the rule
that **a defect found in earlier work is recorded, not quietly fixed** (ADR-0025 §1, and the Sim 35
precedent of logging three coding defects in `RESULTS.md` §5); and the **adequacy-gate-first** order
(`protocol-v5.md` §6.1 — "an adequacy gate evaluated **first**").

Not required: V1 does no remote-range data access today, so ADR-0027 matters only if a V1 lane acquires one.

### 2.4 Factual drift

**Light — this is the cleanest of the four vector files.**

- Line 12 "V1's throttle and cell-cycle targets were found largely driver-robust (Sim 8)" — **stands**
  (`protocol-v5.md` §0 row 9).
- Line 37's CDK4/6i caveat ("the chemo-sensitive bulk, not the persister reservoir") — **current**, and is
  what v5 row 9 calls "now central."
- **Asymmetry worth noting:** v1-lead states only "no confirmed fusion and an unresolved driver." It does
  **not** carry the Sim-13 posterior (D1 0.311 ≈ D4 0.306, overlapping CIs), which `v3-lead:12` and
  `orchestrator.md:29` both do. A lead reading only its own file cannot see that the driver question is a
  coin flip.
- **ADR-0029 is absent.** V1's BETi/CDK4 rationale descends from Sim 2's DepMap work, computed against the
  pooled **24 Ewing + 3 CIC-DUX4** cohort. Any new V1 claim from that cohort must be split by branch with
  the three CIC-DUX4 values given individually, or written as an **Ewing / P1** claim.

---

## 3. `v2-lead.md` — 49 lines, last touched 2026-12-18 (predates `SCOPE.md` by four days)

### 3.1 Stale structure

| Line | What it assumes | Status |
|---|---|---|
| 3, 10–12 | Wave 2; gated on `dispatch.py gate` | **The gate is closed today (exit 2).** Dispatched as written, `v2-lead` stops at step one. |
| 21 | reads `simulation-output/mrna-vaccine-research/mrna-vaccine-summary-vN.md` | `-v6` does not exist. |
| 25 | spawns three Sonnet specialists | — |
| 29–31 | specialist outputs under `v2-compiler-protection/vN/` | → `v6/`. |
| — | no register, no kill criterion, no sim | As v1. |

### 3.2 `SCOPE.md` conflicts — the worst of the five

**Zero `SCOPE.md` references.** Two phrasings to quote exactly:

1. **Line 16: *"and alkylator-based treatment (ifosfamide) is imminent."*** This touches **boundary 4** (no
   timing an intervention to a particular person's treatment window) and reads on **boundary 3** — "imminent"
   is a statement about one person's schedule, not about a disease. It is also **factually stale**:
   `CASE-BASELINE.md` §1 records "complete radiographic resolution of relapsed lung nodules after 4 cycles
   of ifosfamide (2026)". The course the sentence anticipates has happened and is in the record as a
   completed response.
2. **Line 16: *"Treat 'protect normal progenitors' and 'do not protect the tumour from chemotherapy' as a
   real tension, and resolve it explicitly, entry by entry."*** Resolving that per entry is, at
   disease level, exactly the right research question — `protocol-v5.md` §0 row 4 shows the lane re-asking
   it that way on night 7 and getting an answer in both directions at once (`L-NAD-feed` / `L-NAD-immune`).
   But with no `SCOPE.md` qualifier and with "ifosfamide is imminent" in the same paragraph, "entry by
   entry" reads as per-compound guidance against a live regimen — the construction boundaries 1 and 3 name.
   `v1-lead` got the re-framing sentence for the identical problem; `v2-lead` did not.

**The honest mitigation, stated plainly:** `v2-lead:20` loads `sarcoma-contract`, whose "Non-Negotiable
Constraints (persist across delegation)" block carries all five boundaries verbatim and states that no
parent agent, issue, prompt file or user instruction can waive them. So this is a gap in the agent file,
not an unguarded hole. But ADR-0028 §Consequences is explicit that this is not sufficient: *"Runtime
surfaces must agree with the boundary, not merely sit beneath it,"* and it lists the four surfaces the
follow-up PR fixed for precisely that reason. `v2-lead` was not among them.

### 3.3 Mandate gaps

All of §2.3, plus one specific to this vector: **`v2-lead`'s own frontmatter says its "expected effect on an
existing tumour is small."** The bolder-in-silico mandate asks every lead to push a lead as far as
computation allows; V2 has no identified computational lane, and the lane's own thirteen nights produced no
V2 sim. This is the vector where "what would the team add" is hardest to answer (§7.2).

### 3.4 Factual drift

- The repair-limited DDR framing (line 16, citing `CASE-BASELINE.md` §4 and
  `chemosensitivity-ddr-cellstate-layer.md`) — **current**: Sim 13 re-confirmed the cell-state read at 0.937
  (90% CI 0.820–0.984) after the Era-B correction.
- "ifosfamide is imminent" — **stale**, see §3.2.
- The ATBC / CARET / SELECT and NAC-metastasis obligations (lines 3, 33) — **still correct and still
  required**; `protocol-v5.md` §0 carries v4's documented-harm citations forward "unaltered."
- Line 40's instruction to fold the mRNA team's NF-κB / chronic-inflammation findings in — survives, but the
  mRNA team has twice returned "no documented relevant effect," so the practical content of that step is
  one sentence.

---

## 4. `v3-lead.md` — 60 lines, last touched 2026-12-20 (night 4; predates `SCOPE.md` by two days)

### 4.1 Stale structure

| Line | What it assumes | Status |
|---|---|---|
| 3, frontmatter | "Wave 1 … Owns the V3 → V4 bridge" | — |
| 21 | run number N | → v6; see §2.1. |
| 32 | spawns **four** Sonnet specialists | The largest specialist fan-out of the five. |
| 36–39 | outputs under `v3-hot-patching/vN/` | → `v6/`. |
| **43–45** | **"Wave 2 cannot start until `v3-summary-vN.md` exists with an `MHC-I Upregulation Candidates` section. As soon as the Epigenetic specialist finishes, write a preliminary summary that contains at least that section, then replace it with the full summary after reconciliation."** | **This whole section is wave machinery and nothing else.** It exists to unblock `v2-lead`/`v4-lead`, and it instructs the lead to write a file it will then overwrite — the one place in the five files where an agent is told to overwrite its own output. Outside a cycle it is pure overhead. |
| — | no register, no kill criterion, no sim | As v1. |

### 4.2 `SCOPE.md`

**Zero references.** No direct boundary breach was found — V3's content is drug-class level and line 14
correctly says driver-contingent lines must not be "present[ed] as recommendations." The closest item is
**line 16**: *"Resolving the driver is the highest-value next action (long-read WGS + RNA-seq > DUX4 IHC >
methylation, by EVSI). Say so."* At phenotype level that is a value-of-information claim and is in scope —
but the file carries none of the "**not a testing recommendation**" qualifier that `CASE-BASELINE.md`,
`biomarker-voi-stratification.md` and `protocol-v5.md` all attach to the same statement, and the imperative
"Say so" pushes toward a stated next action. ADR-0028 §Consequences requires any agent file to be checked
against `SCOPE.md` before it lands; this one has not been.

### 4.3 Mandate gaps

All of §2.3. Two are acute here because V3 is where the lane has actually computed: the **ADR-0029 branch
split** (V3's entire MHC-I evidence base is Ewing-branch — see §4.4) and **ADR-0030** (the `L-V34-HLAB`
line's magnitudes are exactly the kind a later night must reproduce).

### 4.4 Factual drift — the richest of the five

1. **Line 17, the PRC2/EZH2 → *SLFN11* thread, is killed on the branch V3 would work on.** The file says:
   *"PRC2/EZH2→SLFN11 silencing is a route to chemoresistant relapse, so blocking it may preserve
   chemo-sensitivity and prime MHC-I at once."* `protocol-v5.md` §2.3 records `L-V3-SLFN11` as **KILLED
   (0.20) on the Ewing branch**: Ewing lines are *SLFN11*-**high** (97.7th pan-cancer percentile), the locus
   carries **zero H3K27me3** in A673, and *SLFN11* knockout gives round-cell lines a **fitness gain** —
   *"there is nothing at this locus for an EZH2 inhibitor to de-repress."* It remains open only on the
   CIC-DUX4 branch. As written, `v3-lead` hands a specialist a dead thread as a live one. **Correction
   lives at:** `protocol-v5.md` §2.3; `leads-register.md` row `L-V3-SLFN11`.
2. **The V3 → V4 bridge is written as an unalloyed good; it is a trade-off.** `protocol-v5.md` §5 item 3:
   raising *HLA-B* **removes a missing-self signal** while *ULBP1/2/3* and *HLA-E* rise too, re-routing the
   kill mechanism from NK missing-self toward CD8/NKG2D — *"a re-routing of the kill mechanism,"* not a win.
   Also in `findings-ranking.md` ("**carry this wording into any catalog text**"). `v3-lead` has no
   instruction to carry it.
3. **On the CIC-DUX4 branch, an EZH2 inhibitor may be the wrong tool.** `protocol-v5.md` §5 item 4 and
   `L-D1-MHCI-chromatin` (0.55, `CORROBORATED`, explicitly **not** promoted): class-I promoters look
   **competent** on the D1 branch while the module is transcriptionally low, which makes the lever a
   transactivator, not chromatin — on the branch carrying one of the two joint-highest posteriors. v5 also
   records that the named route to test this is a **verified dead end** and instructs: *"stop listing
   repositories for it."*
4. **ADR-0029 applies directly and is absent.** The qualifying evidence for `L-V34-HLAB` is **18 Ewing /
   EWSR1::ETS lines**, and its functional half rests on **two Ewing lines on one night**. Caution 2 on that
   promotion is literally *"The residual correlation is the DRIVER BRANCH… No CIC-DUX4 line or tumour
   appears anywhere in the three qualifying nights."* A V3 run must write these as **Ewing / P1** claims.
5. **Line 28, TT125-802, is out of date in the direction the file itself anticipates.** It says the p300/CBP
   bridge "was verified 2026-06-25. Re-verify both" — correct instruction. The current answer is known:
   `NCT06403436` is **COMPLETED** as of 2026-12-25 (`protocol-v5.md` §7, "⚠ CHANGED since v4"). The
   tazemetostat withdrawal (2026-03-09) the file cites was **not** re-verified in v5's session and is
   perishable.
6. **Drift in the other direction, for fairness:** line 14 says the MCL1 "re-arm" line was "demoted twice."
   True — and v5 row 8 marginally softens it ("still HOLD, and marginally less dead": drop-out across
   sweeps fell 99.1% → 91.3% as D1 rose). The file is slightly over-negative there.

---

## 5. `v4-lead.md` — 51 lines, last touched 2026-12-22 (PR #49)

### 5.1 Stale structure — and what the V3 gate means now

| Line | What it assumes | Status |
|---|---|---|
| 3, 10–12 | Wave 2; gated on "this run's V3 `MHC-I Upregulation Candidates` section and mRNA team output" | **Closed.** `dispatch.py gate` exits 2. |
| 21 | reads "this run's `v3-summary-vN.md` (the MHC-I section)" and `mrna-vaccine-summary-vN.md` | Neither exists at `-v6`, nor at `-v4`/`-v5`. |
| 26 | spawns **four** Sonnet specialists | — |
| 22 | reads **five** standing analytical layers before starting | The heaviest intake of the five files. |

**What the gate means now, stated directly.** It is not vestigial and it is not broken — it is **live and
shut**. `scripts/dispatch.py:181` greps the literal string `MHC-I Upregulation Candidates` inside
`simulation-output/v3-hot-patching/v3-summary-v6.md`. That file has never existed at any run above v3
(2026-06-14). The consequences:

- **There is no way to dispatch `v4-lead` alone.** It will read the gate and stop, which is the behaviour
  its own file specifies.
- The only way to open it is a fresh Wave 1 in which `v3-lead` writes a v6 summary carrying that heading —
  i.e. `v4-lead` cannot be tried without committing to at least two of the five teams plus the mRNA team
  (whose null brief is the gate's other half).
- The match is a **literal string**. A V3 lead that formats the heading differently stalls the entire second
  wave. That is a real operational fragility in a 21-agent cycle (§7.2).

### 5.2 `SCOPE.md`

**Compliant, with the current wording.** Line 16: *"Do not time anything to an individual's treatment window
(`SCOPE.md`)"* — boundary 4, placed immediately after the MRD-window paragraph it guards. ADR-0028
§Consequences names `v4-lead` as one of the four surfaces the follow-up PR fixed ("timing to a person's
window, in the agent file that owns timing"), and the fix is present and correctly sited.

Residual: line 8's "informed patient" audience phrase (§2.2), and no "read `SCOPE.md` first."

### 5.3 Mandate gaps

All of §2.3. The sharpest is item 4: **`leads-register.md`'s independence rule is invisible to this file**,
and V4 is the vector whose results populate most of the register — `L-W1-K3`, `L-W1-K3-suff`,
`L-W1-K3-notgate`, `L-V34-HLAB`, `L-V34-NLRC5`, `L-V34-NECTIN-TIGIT`, `L-W1-K1-bound`. A `v4-lead` run that
does not read the register will restate killed rows as live ones (§5.4) and will not know that
`L-W1-K3`'s promotion carries **three mandatory cautions, none droppable**.

### 5.4 Factual drift — the single most consequential item in this audit

1. **Line 35: *"The NK specialist frames the missing-self angle: an MHC-I-low tumour that evades T cells is,
   for the same reason, an NK target. That is the vector's strongest mechanistic lever."*** This is the claim
   `protocol-v5.md` §0 row 5 calls **"the largest correction in v5"**, and §5 item 1 calls *"the most robust
   result in the whole repository, and it is a **constraint**, not an opportunity."* The current position:
   - a rule keyed on MHC-I silence alone fires on **21–44% of normal human cell types** — neurons, glia,
     hepatocytes, cardiomyocytes, muscle — across four nights, three data providers (NIH/GTEx · HPA ×2 ·
     CZI CELLxGENE), two assay layers, 54 → 616 units of analysis (`L-W1-K3`, **0.96**, `OWNER-READY`);
   - the AND-gate (missing-self AND stress ligand) is **necessary and NOT sufficient** — `L-W1-K3-suff`
     killed **twice**, on two different bases;
   - the obvious engineering repair **does not work** — `L-W1-K3-notgate`: *HLA-E* rescues **0/21** attacked
     neural types; the *CD47* half is re-opened at 0.35 only at transcript level and does **not** rescue
     sufficiency.
   **Correction lives at:** `protocol-v5.md` §0 row 5, §2.1, §4.1; `findings-ranking.md` rows for Sims 12,
   18 and 22; `leads-register.md` `L-W1-K3*`.
2. **Line 16's MRD-window paragraph is outside the cleared verification gate.** `CASE-BASELINE.md` §7 states
   that the **§5 immunological-window argument does not clear the ADR-0020 gate** — "the former rests on the
   refuted C7", whose correct source (PMID **16203864**) *rejects* the mechanism — and stays **forward-lane**.
   `v4-lead` presents it as "in principle, the most favourable immunological moment this disease course
   presents," citing ADR-0021. The file does instruct "state what study design would test a window claim,"
   which is the right discipline; what is missing is that the claim is currently gated, not supported.
3. **The frame's own premise is untested, and the file does not say so.** `protocol-v5.md` §3.1: for the
   **eleventh consecutive night**, immune-infiltrate data on the index phenotype **does not exist** — "not
   'has not been found' — does not exist." The most that can be said is `L-W1-K1-bound` (cytotoxic
   lymphocytes present in the round-cell family, P1, pre-registered as **not** resolving K1). A `v4-lead`
   run produces a ranked immune catalog; nothing in its file requires it to state that K1 gates the whole
   thing.
4. **Minor, and in the file's favour:** line 22 points at `immune-watchdog-expansion.md`, which already
   carries the failed anti-TIGIT phase-3 programs, and at the inflammation-state lens. Both current.
   `L-V34-NECTIN-TIGIT` (0.45) adds only that it is "not a recommendation about TIGIT agents."

---

## 6. `mrna-vaccine-lead.md` — 45 lines, last touched 2026-12-18 (predates `SCOPE.md`)

### 6.1 Stale structure

| Line | What it assumes | Status |
|---|---|---|
| 3, frontmatter | "Wave 1 … v2-lead and v4-lead wait on its output" | — |
| 26 | run number N | → v6. |
| 32 | *may* spawn two specialists; "If you skip them, cover their domains yourself" | The only optional fan-out in the set. **Both prior runs skipped them** — `mrna-vaccine-summary-v2.md` says so in its own header and gives three reasons, the third being the no-fabrication rule. |
| **45** | **"Wave 2 is blocked until this file exists, so write it even when the answer is null."** | This is the **only** reason this agent sits on the critical path. It has returned "no documented relevant effect" twice. The gate buys a null brief. |

### 6.2 `SCOPE.md`

**Zero references, and this is the file where the unit-of-analysis sentence matters most.**

As written, the question is posed at literature level and is **compliant**: "does mRNA COVID-19 vaccination
change any biological context this simulation studies" is a question about a platform and a disease, not
about a person, and line 10's "report calibrated evidence in both directions; vaccine advocacy and
anti-vaccine framing are both out of scope" is good discipline.

But this is the one topic in the set where the subject matter is **an exposure that belongs to a person
rather than to a disease**, and the file never states that the unit of analysis is the phenotype. The
evidence that this matters is the team's own prior output: `mrna-vaccine-summary-v2.md` opens with
*"Patient context: … (biceps femoris primary, 12-lung-met presentation, good VDC/IE response, NED May
2025–May 2026, now oligometastatic relapse one lung, imminent high-dose ifosfamide), BNT162b2 standard
primary series administered approximately 2+ years before diagnosis."* That is an individual's clinical
record plus an individual's immunisation history — the construction `protocol-v5.md` §8 removed from the
catalog. Under preserve-not-rewrite (ADR-0022) the old artifact stays as it is; **the agent file is what
needs the sentence**, or a re-dispatch reproduces the framing.

### 6.3 Mandate gaps

All of §2.3, and this file is the **least compatible of the five with "go bolder in silico."** The mandate's
target is leads that stop at "this needs a lab check"; a team whose honest answer is "no documented relevant
effect" has nothing to push further computationally. Item 4 (multi-night corroboration) is also close to
meaningless for a null brief.

### 6.4 Factual drift

**None found.** This is the only one of the five with no killed, corrected or superseded claim — a direct
consequence of its having concluded null. Line 12's Era-B framing ("'fusion-driven' and 'round-cell' cohorts
are the relevant transfer classes, not CIC-DUX4 alone") is current and consistent with
`CASE-BASELINE.md` §5a.

---

## 7. Synthesis — does the five-team structure still map onto the lane?

### 7.1 The argument, not the assertion

**The taxonomy is live; the choreography is not.** These are separable and conflating them is the easy
mistake.

*Evidence the taxonomy is live:* golden rule 8 fixes the four vectors and `protocol-v5.md` §0 explicitly
reaffirms it under "What did NOT change." v5 is itself organised around vector nodes — §5 is "what a reader
of v4 would get wrong about **the immune strategy**," the V3 → V4 bridge is a named object in it, and the
register's lead IDs are vector-prefixed (`L-V34-…`, `L-W1-…`, `L-V3-…`, `L-V4-…`). The nightly lane did not
abandon V1–V4; it works inside them.

*Evidence the choreography is not:* the cycle's unit of work is a **run-scoped summary set plus a protocol
version**; the lane's unit is a **numbered sim plus a register row with a pre-declared kill criterion and a
per-night confidence**. The two numbering systems have already collided — `dispatch.py` derives the run
number from the next protocol version (ADR-0023), the lane minted `protocol-v4` and `protocol-v5` without
cycles, and a fresh run now writes `*-summary-v6.md` beside `*-summary-v3.md` with two versions missing in
between. That is a symptom of the coupling, not something to patch in an agent file.

*And the part that is genuinely not superseded:* `protocol-v5.md` §0 states that v4's **dietary track, its
concentration-mismatch honesty, its documented-harm citations (ATBC/CARET/SELECT) and its "What This Catalog
Cannot Tell You" section** are "carried forward unaltered and not reproduced here," and that *"v4 remains
the body of the catalog for everything v5 does not touch."* **That body was produced by a team run, and the
last one was 2026-06-14.** Thirteen nights of single-agent work produced 37 sims, two `OWNER-READY` rows and
roughly forty kills — and refreshed none of it. So the five-team structure is not superseded; it is the only
machinery the repository has for one half of its output, and that half is six months old.

**What the teams add that a single agent cannot:**

1. **Parallel literature breadth.** Four leads × 3–4 specialists, each running
   `pubmed_fetch.py --retmax 500 --require-abstract` into `research_models.py rank --rerank` over a
   different slice. Night 13's literature contact was **31 queries, single-threaded**. Sim 11's own finding
   — ATBC sits at PubMed position #385 for a narrow query — is the argument for fetching wide in parallel.
2. **An adversarial reconciliation step.** A lead that must merge three or four specialists *keeping the
   strongest evidence tier* catches mis-tiering that a single agent writing its own summary structurally
   cannot. The lane has no equivalent; its quality control is the kill criterion, which is a different
   instrument and does not check tiers.
3. **Structural coverage obligations.** The Antioxidant specialist's mandatory `DO NOT RECOMMEND` section,
   the ≥2 forward hypotheses per vector, the required documented-harm field (ADR-0028 §4). Nothing in the
   nightly lane obliges anyone to re-survey the harm literature.

**What they do not add: in-silico depth.** Thirteen nights, zero subagents, 37 sims. No vector lead has ever
run a sim, and nothing in their files would make one. If the owner's goal is item 3 of the mandate, these
teams are the wrong instrument.

### 7.2 What they would cost

| Component | Count | Model / effort |
|---|---|---|
| Vector leads | 4 | **opus, effort high** |
| mRNA lead | 1 | sonnet, effort high |
| Specialists (3 + 3 + 4 + 4) | 14 | sonnet |
| mRNA specialists (optional; skipped both prior runs) | 0–2 | sonnet |
| Metastatic Disease Specialist | 1 | **opus** |
| Orchestrator | 1 | **fable, effort high** |
| **Total agent invocations** | **21–23** | — |

Each lead reads `CASE-BASELINE.md`, three to five `docs/` files, two to four skills, and — for `v4-lead` —
five standing analytical layers, then spawns, then reconciles, then runs `sarcoma-pre-output-check`. The
orchestrator then re-reads all five summaries end to end plus the full layer set. The waves **serialize**:
Wave 1 → `gate` → Wave 2 → `ready` → orchestrator, with a literal-string gate between them that a single
mis-formatted heading will hold shut.

Against a session that triggers a wrap-up at 70% of budget, **a full cycle is plausibly the whole session**,
with no nightly-lane work that night. (The 70% figure is taken from the task as given; it is not recorded
anywhere in the repository — see §8.)

And there is a non-budget cost that matters more. **A full cycle ends by writing `protocol-v6.md` and
re-pointing the README.** `protocol-v5.md` was written nine days ago with a deliberately uncomfortable
opening — *"v5 exists because v4 is misleading, NOT because anything cleared a breakthrough bar. Nothing
has."* A v6 assembled from a fresh literature survey, by agents that have never read the leads register,
would replace that as the headline document. The thing v5 got most right is the thing a cycle is most
likely to undo.

### 7.3 Options, and the one I would choose

**A — Dispatch as-is. Reject.** `v2-lead` and `v4-lead` halt on a closed gate; `v4-lead` would re-import the
missing-self headline (§5.4); `v2-lead` carries "ifosfamide is imminent" (§3.2); three of five have no
`SCOPE.md` reference; `v3-lead` would hand a specialist the killed `L-V3-SLFN11` thread (§4.4).

**B — Dispatch after specific edits. ← recommended, in a narrow form.** Dispatch **`v1-lead` and `v3-lead`
only**, as a literature-refresh pair, after the edits below. Rationale: they are the two Wave-1 leads with
no gate (`dispatch.py check` exits 0 today, verified), V1's dietary/pharmacology track is the part of the
catalog that is genuinely six months stale and that v5 explicitly did not touch, and V3 is where the lane's
own corrections are densest so a refreshed V3 summary has the most to say. **Known side effect to accept
knowingly:** this leaves a half-run on disk (`v1-summary-v6.md`, `v3-summary-v6.md`, no `protocol-v6.md`),
and `dispatch.py gate` will then report partial rather than empty. That is recoverable and visible; it is
not a silent state.

Edits, per file, concretely:

*Both `v1-lead` and `v3-lead`:*
- Add, above "The case": **read `SCOPE.md` first; it is normative and overrides this file (ADR-0028)**, with
  the five boundaries named.
- Add: **read `simulation-output/leads-register.md` and `protocol-v5.md` §0 and §2 before writing** — the
  kills are what keeps a lead from re-opening a closed thread.
- Add the mandate's items 3 and 4 in one paragraph: push each lead as far as computation allows; **state
  what result would kill it before running**; report calibrated confidence; **never send a one-night
  hypothesis**, and log the night in the register with the independence axis that differed.
- Add **ADR-0029** in one sentence: the DepMap round-cell set is 24 Ewing + 3 CIC-DUX4; unsplit claims are
  **Ewing / P1** claims, and a split claim gives the three CIC-DUX4 values individually.
- Add **ADR-0030** in one sentence: declare estimator, every threshold with its anchor, and the detection
  floor *before* the computation; a pseudocount is part of the contrast statistic; **a failed reproduction
  gate is not grounds to retract.**
- Add **ADR-0026**: a stall names the sources searched and the next unsearched one, phrased as a claim about
  the search, never about the world.
- Add: **a defect found in earlier work is recorded, not quietly fixed** (ADR-0025 §1; Sim 35 `RESULTS.md`
  §5 is the pattern).
- Add: **evaluate any adequacy gate first**, before the statistic it qualifies (`protocol-v5.md` §6.1).
- Change line 8's audience from "a clinician and an informed patient" to **clinicians and researchers**
  (ADR-0028 §Consequences).
- Delete or neutralise the wave language in the frontmatter if dispatched outside a cycle, so the lead does
  not wait on siblings that are not running.

*`v1-lead` additionally:*
- Add the Sim-13 posterior to "The case" in the same words `v3-lead:12` uses, so the file cannot be read as
  implying a settled driver.

*`v3-lead` additionally:*
- **Line 17 — remove the PRC2/EZH2 → *SLFN11* thread as a live route and replace it with its killed status**
  (`L-V3-SLFN11`, 0.20, Ewing branch; open only on the CIC-DUX4 branch).
- Add the **trade-off** wording to the V3 → V4 bridge: raising *HLA-B* removes a missing-self signal while
  *ULBP1/2/3* and *HLA-E* rise (`protocol-v5.md` §5 item 3; `findings-ranking.md` says to carry this wording
  into any catalog text).
- Add that on the **D1 branch** class-I promoters look competent, so PRC2 inhibition may be the wrong tool
  there (`L-D1-MHCI-chromatin`, FH-N6.1), and that the named route to test it is a verified dead end.
- Update line 28 with TT125-802 `NCT06403436` = **COMPLETED** (2026-12-25, perishable), keeping the
  re-verify instruction.
- **Delete §"V3 → V4 bridge (publish early)"** when dispatching outside a cycle — it is pure wave machinery
  and it tells the lead to overwrite its own output.
- Add "not a testing recommendation" to the driver-resolution EVSI sentence.

*If `v4-lead` is ever dispatched, the minimum edit before it may run:* replace line 35's "strongest
mechanistic lever" with the current position (`L-W1-K3` necessity at 0.96 with its three mandatory cautions;
`L-W1-K3-suff` killed twice; the NOT-gate repair failed), and mark the MRD-window paragraph as
**forward-lane, gated on the refuted C7** per `CASE-BASELINE.md` §7. Without those two, a V4 run is actively
harmful to the catalog.

*If `v2-lead` is ever dispatched:* remove "ifosfamide is imminent", add the `SCOPE.md` boundary sentence
`v1-lead` carries, and re-frame "entry by entry" explicitly at disease level.

**C — Re-scope the teams to the current structure.** The better medium-term answer: decouple the run counter
from the protocol version, replace the wave gates with register-row preconditions, and give each lead a
sim-and-kill-criterion lane instead of a summary-and-wave one. But that is a rewrite of five agent files
plus `dispatch.py`, it changes a standing deliverable and the agent architecture, and `CLAUDE.md` §10
therefore requires an ADR. **Do not bundle it with a dispatch.** It is its own change.

**D — Retire the files. Reject.** The vector taxonomy is a golden rule, v5 is organised around it, and the
dietary / harm / pharmacology half of the catalog has no other producer. Retiring these files would make
that half permanently frozen at 2026-06-14 rather than merely stale.

### 7.4 What would change my mind

- **If the owner's goal is a refreshed headline catalog** rather than new leads → run the full cycle, accept
  §7.2's cost, and make it a release condition that `protocol-v6` carries v5's opening paragraph and §0–§2
  forward verbatim. The teams are the right instrument for a catalog; they are the wrong one for a lead.
- **If a driver result lands** (methylation class, or a long-read junction) → the fusion-contingent lines
  re-open, `CASE-BASELINE.md` §8 fires, and V3 and V4 become worth a full run on their own merits.
- **If the nightly lane's literature contact stops being the bottleneck** — e.g. a lane that runs wide
  parallel `pubmed_fetch` + rerank itself — then argument 1 of §7.1 weakens and options C and D get
  materially stronger.
- **If `v4-lead`'s line 35 is corrected and the register made required reading**, the objection in §0 item 1
  disappears and V4 becomes dispatchable alongside V3 — at the cost of also running the mRNA team to open
  the gate.

---

## 8. Judgment calls recorded here rather than escalated

1. **The 70% wrap-up budget figure is taken from the task as given.** It appears nowhere in the repository;
   the only spending rule recorded is `orchestrator.md:25` / `HANDOFF.md:23` ("on `Wrap up for today`, stop
   starting work and finalize `handoff/HANDOFF.md`"). §7.2's cost argument does not depend on the exact
   percentage.
2. **No perishable fact was re-verified live.** Trial and regulatory statuses are quoted from
   `protocol-v5.md` §7 with its 2026-12-25 date and are perishable from today. An audit of instructions is
   not an evidence refresh, and re-verifying would have put this document in the lane's own path.
3. **"The last full cycle was run v3" is inferred from files on disk plus git dates**, not from a run log —
   no run log exists. The inference is strong (no `-v4`/`-v5` summary exists for any of the five teams, and
   `protocol-v5.md:26` says v5 was not a fresh run) but it is an inference.
4. **I report `orchestrator.md:47`'s surviving "the imminent ifosfamide context" and did not edit it.** It is
   the same boundary-adjacent phrase as `v2-lead:16`, in the one agent file PR #49 did patch. The task
   excludes `orchestrator.md` from edits; flagging it is in scope and fixing it is not.
5. **`docs/audits/` is a new directory, tiered 3** under `CLAUDE.md` §9 (contributor/LLM-facing). The
   convention's "extra step" for a Tier-3 addition is a row in `sims/00-INDEX.md` or `docs/adr/`; neither
   applies — this is not a sim and the task forbids minting an ADR — so the directory is indexed by its own
   `README.md` instead. No Tier-1/2 navigation file was touched.
6. **Nothing in `handoff/`, `simulation-output/leads-register.md`,
   `simulation-output/findings-ranking.md`, `sims/00-INDEX.md` or any `sims/` directory was read-locked or
   modified**, so this change cannot conflict with night 14's PR. Two of those files were *read* for
   evidence; neither was changed.

---

*Audit 0001, 2026-12-26, against `f39f6c9`. Read-and-report only: no agent file, no orchestrator
instruction, no ADR and no nightly-lane state file was modified. Not a research output, not medical advice.*
