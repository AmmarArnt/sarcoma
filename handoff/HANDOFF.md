# HANDOFF — nightly research lane

## ⚠ STANDING MANDATE (owner, 2026-12-19) — supersedes earlier session rules

Canonical copy, with full wording, is in **`.claude/agents/orchestrator.md`** (top section). Summary:

1. **Write access is granted.** Commit and open PRs in `AmmarArnt/sarcoma` **without asking**. You own any
   PR you open until it is ready; **only the owner approves or merges — never merge your own work.** Still
   no posting to other external surfaces; issue comments stay with `github-issue-runner`.
2. **The Era-B corrections are AUTHORIZED** — the owner's answer to the open question. Correct
   `CASE-BASELINE.md` and the driver posteriors (including the unsupported ~30% CIC figure) and propagate
   through Sim 10, `findings-ranking.md` and the feasibility layers. **Tier-1 files are no longer frozen.**
3. **Go bolder in silico — the main change.** Stop parking leads at "this needs a lab check"; that stopping
   point is now the target. Push each lead as far as computation allows (structure/binding, expression and
   single-cell, perturbation/knockdown, network modelling, reanalysis of published trial and cohort data).
   **Design each simulation so it can fail, state what would kill the lead, report calibrated confidence.**
   Golden rules are unchanged — bolder means more computation, *never* weaker evidence standards.
4. **Multi-night corroboration gates the owner.** A lead reaches the owner only after the same simulation
   returns high confidence on **several separate nights, independently** — not one run repeated. Track it in
   **`simulation-output/leads-register.md`** (created 2026-12-19; read its independence rule before adding a
   row). **Never send a one-night hypothesis.**

Spending rule unchanged: on `Wrap up for today`, stop and finalize this file.


> **⚠ Read `SCOPE.md` FIRST — it is normative and it overrides this file (ADR-0028, landed on `main`
> 2026-12-22 via PRs #48 and #49, from outside this lane).** The unit of analysis is a **disease
> phenotype, not a person**. Five hard boundaries: no assessment of any individual's concurrent regimen
> (including "helping / neutral / harmful" **for a person**), no dosing for an individual, no
> start / stop / delay / substitute / sequence instruction, no timing an intervention to a particular
> person's treatment window, no second opinion. **Check every planned lane against it before running the
> night, not after writing it up** — night 7's owner-originated lead needed re-framing and the re-framing
> is what made it a good question.
>
> **Then read this file, then that night's new archive.org input.** Then read
> `CASE-BASELINE.md` (the canonical Era-B case) before doing anything else.
>
> Companion file: **`handoff/input-triage.md`** — the running log of which external inputs were
> ingested, excluded, and why. Check it before researching a new input so a rejection is not
> re-litigated.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**

**Workspace:** `/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research` (git worktree)
**Branch:** cut fresh from `origin/main` each night — night 8 used `AmmarArnt/nightly-research-n8` off
`c8d3968`, night 7 used `AmmarArnt/nightly-research-n8`'s predecessor `…-n7`; earlier nights reused
`AmmarArnt/nightly-research`, whose remote copy is stale after each squash-merge
(see the night-7 branch note) · **write access granted (mandate item 1)** — commit and open PRs
without asking. **You own any PR you open until it is ready; only the owner approves or merges.**
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (worktrees have no venv of their own)

---

## ✅ NIGHT NUMBERING — CANONICAL, and the divergence is RESOLVED (daytime, 2026-12-29 · **ADR-0037**)

**Read this before writing a `## Night N` heading.** The divergence flagged on night 17 (§8) and carried
on night 18 (§7) is settled: **this file's section headings were right at every row** and
`simulation-output/leads-register.md`'s `Night` column was **one ahead from 2026-12-27**. The register is
corrected, with every changed cell carrying its prior value inline. **Nothing in the night sections below
was renumbered.**

**The sequence was derived from `origin/main`, not from either file** — the per-night branch
(`AmmarArnt/nightly-research-n<N>`) and PR title are written at the start of each run and are independent
of both. **The last four nights: 15 = 2026-12-27 (#61) · 16 = 2026-12-27 (#62) · 17 = 2026-12-28 (#64) ·
18 = 2026-12-29 (#66). So the next night is 19.** The full night → date → PR → merge-commit table is in
**ADR-0037 §2a** and in the register's **Night-numbering reconciliation** section.

**The cause:** **PR #63 (`AmmarArnt/vector-comparison`, Sim 43, merged 2026-12-27 22:44 CET) was a daytime
cross-vector comparison, not a 1 AM run** — and the register put `17` in its rows' `Night` cells anyway.
One off-by-one, six cells, and every later night inherited it.

### The rule — what consumes a night number

| Case | Consumes a number? |
|---|---|
| **A run that writes a `## Night N` section here** | **Yes.** The section is the unit — governance-only nights included (night 2 is the precedent). |
| **A LOST run** — dies before writing a section (a `.claude/` permission prompt at step 1, a crash, a usage limit before any artifact) | **NO. The next run takes that number.** ⚠ **Record the loss anyway** — a dated line in the next night's section naming what failed. A lost night is a fact about the lane; it is not a number. |
| **A RESTARTED run**, same date, same lanes | **One number.** The restart continues the night it restarted. |
| **TWO runs in one calendar day** (hand-started second run, catch-up) | **TWO numbers** — already the practice and the correct one: 2026-12-25 holds nights 10, 11 and 12. Night numbers count **RUNS, never calendar nights.** Say which it was in the heading. |
| **A DAYTIME or non-nightly lane** — cross-vector comparison, salvage, audit, cost reduction, a `dispatch.py` run-`N` cycle, an issue-runner pass | **NO, never.** Its register rows read **`NOT A NIGHT INDEX`**. **This is the defect ADR-0037 exists to prevent.** |

**Authority, for the next time they disagree:** **this file is authoritative for the night INDEX**; the
register is authoritative for **how many independent nights a LEAD has accrued**. Neither is authoritative
for the other's quantity, and the index is settled from `origin/main` rather than by preferring a file.
**The DATE remains authoritative on every register row.**

⚠ **Three counters, do not conflate them:** the **night index** (this file) · the **run number `N`**
(`dispatch.py`; **run 6 is not night 6** — it landed as PR #60 between nights 14 and 15) · the **sim
number** (`sims/00-INDEX.md`, taken from `origin/main`, never from a stale branch).

---

## ✅ STAGING DIRECTORIES — ALL CLEARED AND REMOVED (daytime, 2027-01-01, owner instruction)

**Read this before following any `handoff/pending-claude-dir-*/` pointer in the night sections below.**
Eight staging directories existed across nights 15–22. **All eight are now removed from the repo.** Every
correction they held was carried forward first and verified file-by-file before deletion, so **no pointer
below names a live action** — each is a historical record of where a fix was staged, not a place to go.

| Directory | Night / date staged | Where its content lives now |
|---|---|---|
| `-n15/` `-n16/` `-n17/` `-models/` `-n18/` | nights 15–18, 2026-12-27 → 2026-12-29 | **`agent-mandates/<name>.md`** (agent content, n18 the newest intended version, byte-for-byte) and — for their four skill files — forward through `-stubs/` into **`skill-mandates/`**. Deleted in the ADR-0036 change (PR #67) |
| `-stubs/` | daytime 2026-12-29 | Agent loader stubs **installed** in `.claude/agents/` (byte-identical, re-verified 2027-01-01); its four skill files carried into **`skill-mandates/`** |
| `-n20/` | **night 20, 2026-12-30** — three skill files, four strings | **`skill-mandates/sarcoma-contract.md`, `-vector-context.md`, `-orchestrator-intake.md`** — tazemetostat withdrawal **effective 2026-06-22** and FISH **14–43%** are live there |
| `-n22/` | **night 22, 2027-01-01** — one file, one line | **`skill-mandates/sarcoma-pre-output-check.md`** — item A6 now reads **Le Gal 2015, PMID 26446958**, with Sayin 2014 (PMID 24477002, lung progression) named as the other paper |

**The one directory that remains is `handoff/pending-claude-dir-stubs-skills/`, and it is KEPT deliberately**
— it is still the destination for a future *frontmatter* change to a skill (`name`, `description`, `model`),
because that has to live in the file Claude Code reads to register the skill at all. **Content changes never
stage again:** edit `skill-mandates/<name>.md` / `agent-mandates/<name>.md` directly (ADR-0036, ADR-0041).

⚠ **Known dangling pointer, left alone on purpose:** the six stubs in `.claude/agents/*.md` each name
`handoff/pending-claude-dir-stubs/` as the destination for a frontmatter change. **Writes inside `.claude/`
are impossible unattended (ADR-0036), so this pass could not correct them.** The correct destination for an
agent frontmatter change is now a **newly created** staging directory, or `-stubs-skills/` alongside the
skill stubs — **not** the deleted `-stubs/`. `agent-mandates/README.md` carries the same note.

---

## Night 23 — 2027-01-02 (lanes chosen by STALENESS: **V1** mandatory, **`mrna-vaccine-research`** drawn at random)

> ✅ **COMPLETE — §§0a through 11 all landed, and the `<!-- N23-PENDING -->` marker that stood here while
> the night ran has been removed.** **This section was written INCREMENTALLY, section by section, as each
> part landed — the hard requirement repeated from night 22, where the discipline is the reason the night
> survived.** ⚠ **It held tonight: the scan triage (§1) landed before either lane was dispatched, Sims 64
> and 65 (§2, §2b) and the `RB1` decision (§2a) were written and committed while the lanes ran, and §3 was
> written the moment V1 reported rather than being held for the mRNA lane.** The lane artifacts are:
> `simulation-output/v1-rate-limiting/v1-night23-summary.md`,
> `simulation-output/mrna-vaccine-research/mrna-night23-summary.md`,
> **`simulation-output/evidence-refresh-2027-01-02-night23.md`** (the scan triage, which landed FIRST and is
> complete), and `sims/64-*/RESULTS.md` plus `sims/65-*/RESULTS.md` (the orchestrator's own two runs).

**Branch `AmmarArnt/nightly-research-n23`, cut fresh from `origin/main` at `f424ea3`** (PR #80, the staging
deletion). **Night number settled by ADR-0037:** night 22 was the first run of 2027-01-01, this is the
**first run of 2027-01-02**, so it is **night 23** — and this file has 22 `## Night N` sections above it,
which is the check. **Numbering taken from `origin/main`, never from a branch: last ADR 0041, so the next
free ADR number is 0042; highest sim on main is 61, so sims 62 (V1), 63 (mRNA) and 64 (the orchestrator's
own) were this night's reservations — **and a second orchestrator run took 65.** ⚠ **ADR 0042 was RESERVED
and NOT minted; it is still free (§9 item 1).** ⚠ **Sim 60 remains an UNINTENDED gap** and sims 50, 55 and 56 remain
taken or deliberate gaps. **`sims/00-INDEX.md` is the authority for sim numbers, not a handoff sentence.**

**The orchestrator ran on `claude-opus-5`.** **Both lane leads were spawned through the Agent tool with
`model: opus` named EXPLICITLY** rather than relying on inheritance — the tool's `model` field is an enum
(`opus`/`sonnet`/`haiku`/`fable`) and does not take a full model ID, so `claude-opus-5` was named in the only
form the tool accepts. ⚠ **One deliberate divergence, recorded rather than silent: `agent-mandates/README.md`
pins `mrna-vaccine-lead` to `sonnet`, and tonight's dispatch overrode it to `opus` on instruction. The
divergence is in the lane's own brief so the lane could report it too.** **Specialists were directed to
`model: sonnet`, passed explicitly.** **No file under `.claude/` was written by anyone.**

### 0a. ⚠ THE LEFTOVER DAYTIME BRANCH — recorded so it cannot be lost, and NOT touched

The workspace opened tonight on branch **`install-skill-stubs`** carrying commit **`79ab70a` ("Install skill
loader stubs into .claude/skills (ADR-0041)")**. **It is not mine, I did not touch it, and nothing tonight
amends, rebases, discards or force-pushes over it. The branch is left exactly where it was** and the night
branch was cut fresh from `origin/main` instead.

**Three facts, each checked rather than assumed, and nothing inferred beyond them:**

1. **`79ab70a` is NOT contained in `origin/main`** (`git branch -r --contains` returns only
   `origin/install-skill-stubs`) — so **the branch exists on the remote**, which the night's brief did not
   expect, and **the commit itself is unmerged**. **No pull request is open for it** (`gh pr list --state
   open` returns nothing).
2. **Its tree is BYTE-IDENTICAL to `81f46a2`, the commit PR #79 landed on `main`** — `git rev-parse
   79ab70a^{tree}` equals `git rev-parse 81f46a2^{tree}`. Same eight files, same 202 insertions / 1,322
   deletions, same title, authored 53 seconds apart. **So the CONTENT of this commit is already on `main`;
   only the commit and branch are unmerged.**
3. ⚠⚠ **I make NO claim about whether those stubs are correct.** I did not review them, it is not this
   night's work, and a tree matching what the owner merged is a statement about bytes, not about
   correctness.

**For whoever picks it up:** the branch appears redundant rather than lost, but **that is a conclusion for a
human to draw, not for this night**, and it is written down here so the question is not rediscovered.

### 0b. Lane selection, and the record night 24 needs

| Vector | Last pass | Staleness as night 24 opens |
|---|---|---|
| **V1** | **night 23 (tonight)** | **1** |
| V2 | night 22 | **2** |
| V3 | night 22 | **2** |
| **V4** | **night 21** | **⚠⚠ 3 — MUST BE A LANE ON NIGHT 24** |
| `mrna-vaccine-research` | **night 23 (tonight)** | **1** |

> **NIGHT 24 MUST INCLUDE V4.** It reaches the three-night bound — the rule the owner set on 2026-12-27: no
> vector waits more than three nights for a pass. ⚠ **V4 has now been deferred by a random draw once (tonight,
> against mRNA at staleness 2), which is the same pattern that made V1 mandatory tonight.** **The second slot
> on night 24 is a V2 / V3 draw at staleness 2.**

**Tonight's lanes.** **V1 was MANDATORY** — last pass night 20, deferred by a random draw **twice running**
(nights 21 and 22), reaching the three-night bound. **The second lane was a V4 / `mrna-vaccine-research` draw
at staleness 2, both last run on night 21, broken AT RANDOM before the briefs were written, and mRNA won.**
⭐ **The draw happened to be useful: tonight's single most relevant paper is an antigen-presentation paper,
which is the mRNA lane's own bottleneck** (§1). ⚠ **But V4's cheapest open item — the with-and-without-
`TE441T` arithmetic on two committed CSVs, night 22 §9 priority 1 — belongs to a vector that is not a lane for
the third night running**, so the orchestrator absorbed it (§2), following the night-20/21/22 precedent for a
carried item whose owning vector is not dispatched.

**Both lanes were checked against `SCOPE.md` §4 BEFORE the briefs were written, not after.** V1's dietary and
supplement pharmacology is in scope at the literature level (mechanism, tier, documented harm and antagonism)
and nothing in it may be framed for a person; the mRNA lane's boundary is sharper than any other team's
because the index phenotype is anchored to a real person who received real vaccinations, and its brief
repeats the night-17 retraction verbatim as the reason.

### 1. ✅ The scan triage — landed FIRST, complete, and it cost nine abstracts and one repository grep

**`simulation-output/evidence-refresh-2027-01-02-night23.md`**, written by the orchestrator in the main
thread while the lanes worked. **Cheap verification before expensive simulation.**

- **Nine PMIDs read live from NCBI. All nine resolve, all nine carry abstracts, ZERO flagged** — no
  `Retracted Publication`, no `Expression of Concern`. ⭐ **Which identifiers were RE-FETCHED and which were
  CARRIED is stated explicitly in §9 of that file** — the mitigation V3 invented on night 22 for the defect
  class a grep cannot see, applied here the first night after it was named.
- ⭐⭐⭐ **The night's most relevant paper is PMID 43265454** (*Science Advances*, doi 10.1126/sciadv.aej2660):
  **ALKBH5**, an m6A RNA demethylase, is a **tumour-intrinsic epitranscriptomic suppressor of antigen
  presentation**; it **sustains MYC while destabilizing NLRC5, blocking NLRC5-dependent enhanceosome assembly
  at MHC-I promoters**; its depletion **restored MHC-I**, induced a **CCL5-centred** immune-permissive
  programme and **regressed tumours in syngeneic and humanized models**, with **NK cells the dominant
  cytotoxic effectors** and CD8+ T cells entering a **stemlike memory** state; and **immunopeptidomics found
  unmutated tumour-associated plus aberrantly expressed tumour-specific antigens it calls "bonafide vaccine
  candidates."** ⭐⭐ **Why it matters here rather than generically: antigen presentation is the exact
  bottleneck the immunotherapy goal hits in a genomically quiet, neoantigen-poor subtype, and an
  epitranscriptomic barrier is a REVERSIBLE one — it needs no mutation.** **Given to BOTH lanes**; the mRNA
  lane owns the antigen-presentation half and V1 was given only the **MYC** clause, at the weight one clause
  of someone else's abstract supports. ⚠ **OSTEOSARCOMA, not round-cell; the antigens are ITS antigens; the
  depletion is GENETIC, not a drug; and MHC-I restoration is reported as a TRADE-OFF, not a win, because
  night 21's Sim 55 found `CD274` moving over `HLA-B`.**
- ⭐⭐ **The ADR-0040 corollary was run BEFORE dispatch rather than retroactively — and it changed what that
  paper means here.** A grep of all five committed `sims/*/*_per_gene.csv` found **`ALKBH5`, `METTL3`,
  `METTL14`, `YTHDF1`, `FTO`, `RHOH` and `RAC1` absent** — but **`NLRC5` PRESENT**, in
  `sims/46-b7-family-branch-split/sim46_per_gene.csv` since night 18: **CIC-DUX4 primary tumour median
  3.6728 vs comparator 5.6331, Δ −1.9603, Cliff's δ −0.8776, p 0.000516**, against DepMap lines running the
  **other way** (CIC 1.2928 vs Ewing 0.8196, Δ **+0.4732**) and an `IB120` knockdown arm that is
  **materially unmoved (Δ −0.0506)**. ⚠⚠ **And the number only means anything against the right bar: 3.6728
  sits one ten-thousandth BELOW night-22 Sim 59's EXPRESSED bar of 3.6732 on the same array and platform, so
  `NLRC5` here is MARGINAL — neither clearly expressed nor clearly absent. A criterion written against the
  background floor (≈ 2.16) would have cleared comfortably and said nothing, which is precisely the
  `K-56-B1` defect ADR-0040 was minted for.** ⚠⚠ **The confounder is named in advance and not resolved:
  `NLRC5` is an immune-cell-expressed gene, so lower bulk `NLRC5` in tumour tissue is equally consistent with
  a LOWER INFILTRATE as with tumour-intrinsic suppression, and no deconvolution was run. Recorded as a
  starting point with a named alternative explanation, never as a finding.**
- ⚠⚠ **TWO scan items were routed on a framing the abstract contradicts, and both were corrected before a
  lane could spend on them.** **PMID 43262804** (CDK4/6 × PI3K in Ewing) **is a COMMENTARY, not primary
  data** — its own abstract reads *"Gloege et al. [1] conducted a high-throughput screen and discovered…"* —
  so V1 was told to find and cite the primary source if it uses the result at all. And **PMID 43264206 is a
  SPINDLE-cell neoplasm, not a "round-and-spindle cell" one**: pan-TRK positive, S100/SOX10 negative,
  retained H3K27me3, a calf tumour. ⚠ **That is the SECOND WEEK RUNNING a scan item nearly reached a lane on
  a read the abstract contradicts** (night 22 §5.5 downgraded a YAP1::KMT2A routing for the same reason), so
  it is becoming a pattern in the scan rather than an accident. **Neither was routed on its corrected
  reading; 43264206 was not routed at all.**
- ⚠⚠ **The CDK4/6 item carries this phenotype's measured hazard, described approvingly by its own authors.**
  *"Ribociclib traps ES cells at the G0/G1 checkpoint"* is the arrest mechanism night 22's V3 lane holds at
  **BLUNT / HAZARD 0.30 with the hazard as the headline** (E2F-module substrate loss **−0.80 to −1.65 log2**
  in 3 Ewing lines, 0.95 the module falls; the link from module fall to alkylator kill **still inference**;
  documented blunting precedents **anthracycline/taxane in TNBC, not alkylators**). ⚠⚠ **And the authors'
  own "non-genotoxic concept for a maintenance or bridge therapy" is a SEQUENCING concept: mechanism and
  their published framing, cited as literature, are in scope; `SCOPE.md` §4 forbids turning it into any
  start / stop / delay / substitute / sequence statement for any individual, and nothing waives that.**
  ⚠ **`copanlisib` is stated in that abstract as withdrawn from the US market — flagged as PERISHABLE and
  handed to V1 for live verification rather than carried from an abstract sentence.**
- ⭐ **One item earns its place purely as a CONTRAST CASE, which is the most useful shape a fusion-positive
  paper can take here. PMID 43263580**: `RHOH` is activated by EWS-FLI1 **through a GGAA microsatellite**
  (promoter activation ≈5-fold, **lost without the microsatellite region**), with `RHOH` and `RAC1` falling
  on knockdown of EWS-FLI1 **or** EWS-ERG while `RHOA`/`RHOB`/`RHOC` do not. **GGAA-microsatellite enhancer
  formation is an `EWSR1::ETS` mechanism CIC-DUX4 does not use**, so it licenses a sharp, pre-registrable
  prediction with a real falsifier — *a target whose activation depends on a GGAA microsatellite should not
  be maintained on a CIC branch.* ⚠ **`RHOH` is absent from every per-gene CSV here, so it needs a real read,
  and in this phenotype it is `UNEXAMINED`.**
- **Three further keeps are recorded so nobody re-triages them and none was routed:** **PMID 43265078**
  (Li-Fraumeni breast RT, **no radiation-induced sarcoma in 21 irradiated patients**, subsequent malignancy
  48% vs 44%, **p = 1.0**, and its own conclusion says *"a clinically meaningful increase cannot be
  excluded"* — a **germline-host radiosensitivity** question in **breast** cancer, not a tumour alkylator
  question); **PMID 43264321** (PFN1 — ⚠ **the experiments are in `hTERT-RPE1`, a retinal pigment epithelial
  line, NOT a sarcoma**, and its result is a **gene-set-level** cell-cycle/repair read-out, precisely the
  class Sim 57 showed cannot be separated from proliferation at transcript level); and **PMID 43265143**
  (QUEST HRQoL, 500+ patients — background, no mechanism).
- ⚠ **Both bone-delivery items (PMIDs 43262778, 43265059) were routed to the mRNA lane with an explicit
  DO-NOT-SPEND instruction**, because the burden in this phenotype is **LUNG, not bone**,
  `L-MRNA-OSTEO-DELIVERY-NIL` already exists, and night 22 rejected a hydroxyapatite-targeting item for the
  same reason. **43262778 is additionally a REVIEW and says so.** **A recorded checked-negative is the
  correct output and is worth more than a stretch.**
- **Nils, and all four are true nils with their queries verified:** ClinicalTrials.gov's broad query returned
  **0** for the window — ⭐ **verified rather than assumed: widened to 2026-12-28 it returns 29**, so the date
  filter works and the registry posted nothing over New Year; the subtype query returned **5 records, all
  already known, none updated in the window**, so **nothing was added to the trial catalog tonight**. CTIS
  returned nothing newer than **23/12/2026** (⚠ sorted locally because its sort parameter is **accepted and
  ignored**). archive.org returned **0** — the **TENTH consecutive** nil, still the bulk AI-written *"Second
  Medical Opinion"* series when widened — **spend no further budget there**. Europe PMC's `SRC:"PPR"` query
  returned **0 preprints**. Conference abstracts are out of season. **A nil in five sources is a statement
  about five sources, never about the world** (ADR-0026).

### 2. ⭐⭐ The orchestrator's own run — Sim 64, and it ran BEFORE anything expensive, on ZERO fetches

`sims/64-v4-te441t-sensitivity/` · run in the **main thread**. **This is night 22 §9 priority 1, which that
night called *"the cheapest open item in the repository"* — and it was cheap to RUN and expensive in
CONSEQUENCE.** **V4 owns the surface-antigen and class-I axes and V4 is NOT a lane for the third night
running**, so the orchestrator absorbed it, on the night-20/21/22 precedent for a carried item whose owning
vector is not dispatched. ⚠ **Ownership, not difficulty, is why it was open.**

**The question:** do V4's published DepMap CIC-branch **LINE** figures depend on DepMap's contested
`CIC_DUX4` label for `TE441T` / `ACH-000772` — which Cellosaurus (NCIt C3359) and Cell Model Passports both
call Rhabdomyosarcoma — **and which is the branch's ENTIRE SECOND PATIENT** (`ACH-000772` = `PT-nDp3Xt`;
`ACH-002795` and `ACH-002796` are **both** `PT-5JIQX7`)? V3 ran the equivalent on night 22 as Sim 58.

- ✅ **`K-64-G0` PASSES 4/4, evaluated FIRST** (ADR-0034): **62 of 62 rows reproduce their own published
  median at 4 dp with exactly three values each**, the **line order was read from each sim's OWN verdict
  JSON rather than guessed from column position**, and ⭐ **the one clause that is not a self-check passed
  too: `NLRC5` appears in BOTH source tables, computed by different scripts on night 18, and the values
  agree exactly.** ⚠ **Its confounder clause — that a printed-precision disagreement is a different
  quantity, not a failed reproduction (ADR-0030) — was declared and did not have to be used.**
- ⭐⭐ **`K-64-A1` FIRES on 3 distinct genes, and the comparison with V3 is the result: `B2M`, `CD276` and
  `PSMB9` move ≥ T1 = 0.50 attributably, a 6.5% rate against Sim 58's 1 of 91 (1.1%). V4's line panels are
  ~6× more label-sensitive than V3's.** **T1 was taken deliberately from `K-58-B1` so the two passes are
  comparable, and the n=3→n=2 estimator change was the named confounder, discharged by a leave-one-out
  triple over all three lines** — ⚠ **`MCAM` moved 0.5283 and was CORRECTLY NOT COUNTED because another
  line is the larger mover, which is exactly what that clause is for.**
- ⭐⭐ **`PSMB9` is the sharpest number in the run and it is a SIGN FLIP: Δ-vs-Ewing `+0.5277 → −0.2856`.**
  The cause is mechanical and worth stating because it generalises: **one of the three lines sits at
  `0.0286`, essentially at the declared 0.1 detection floor, so the published median is the mean of the two
  survivors and falls 0.8134 when one of them is removed.** ⚠ **`B2M` keeps its direction and loses
  magnitude (Δ −2.0227 → −1.3721; `TE441T` is the LOW line there); `CD276` keeps its direction and loses
  ~21% (Δ +2.5767 → +2.0332; `TE441T` is the HIGH line) — and night 18 already had to demote a `CD276`
  claim for an unrelated reason.**
- ⚠⚠ **`K-64-B1` FIRES on exactly ONE weakening flip of 70 verdict cells — and it is `NLRC5`, the gene
  tonight's scan made load-bearing, four hours earlier and from a completely different direction.** V4's
  published *"expressed on the CIC branch"* **line** call is `cic_expressed` **True → False**, median
  **1.2928 → 0.8629** across the declared 1.0 bar, on values `TE441T 1.4594 / NCCCDS1X1C1 0.4330 /
  NCCCDS1X3C1 1.2928`. ⚠⚠ **That is COINCIDENCE OF TIMING and is NOT corroboration of anything** — one is a
  paper about osteosarcoma, the other is arithmetic on three cell lines.
- ⭐⭐ **The confounder clause did more work here than any other single clause this week.** **14 flips
  occurred. 13 are `branch_absent` False → True — exactly the direction the clause pre-committed to calling
  artefacts, because with n = 2 the *"ALL below"* condition has one fewer chance to fail — and one is
  `B3GALT4` crossing the expressed bar on a move of 0.0656, i.e. marginal on both sides of it.**
  ⚠⚠ **Without that clause this criterion would have reported fourteen flips and read as "V4's line verdicts
  collapse without `TE441T`". The honest count is one.**
- ⚠ **`K-64-C1` FIRES at 0.7903 — but reproduces only HALF of Sim 58's pattern, and the disagreement is
  reported rather than smoothed over.** `TE441T` is the **extreme** line more often than the n = 3 null
  (**0.7826** on distinct genes vs 0.6667) but is **NOT predominantly the HIGH line** (**0.6522**, at or
  below the null, against Sim 58's **0.6923** above it). ⭐ **The reassuring half does reproduce and is still
  an ESTIMATOR FACT, not reassurance: `TE441T` moves the figures LESS than either other line (median |LOO|
  0.1762 vs 0.2447) because it is usually the extreme value and a 3-median ignores extremes.** ⚠ **The
  immune-context-panel-versus-proliferation-panel explanation of the split is a hypothesis this run
  generated and tested by NOTHING — no proliferation measurement was made. 0.30.**
- ✅ **V4's PRIMARY-TUMOUR figures need no qualifier from this pass at all: no cell line appears in them, so
  they are label-independent BY CONSTRUCTION.** ⚠⚠ **Reported as a structural fact and NOT as reassurance**
  — and the sharpest case is `NLRC5` itself, where **the two arms point OPPOSITE WAYS in different
  material** (tissue δ **−0.8776** DOWN vs comparator; lines **+0.4732** UP vs Ewing), with the tissue median
  **3.6728** sitting **one ten-thousandth below** Sim 59's expressed bar of **3.6732**, i.e. **MARGINAL**.
  **A discordance to report, not to resolve by preferring an arm.**
- ⚠⚠ **Four unplanned observations are recorded and explicitly NOT scored** (ADR-0025 §1). The one that
  matters most for how this sim is read: **three of the four Δ-sign flips are HOUSEKEEPING CONTROLS with
  published deltas of ±0.04** — `ACTB` and `TBP` — **and a sign flip on a quantity already indistinguishable
  from zero is not information.** It is recorded so nobody later counts four sign flips where there is one.
  Also: **`PSMB8`, `PSMB9`'s immunoproteasome partner in the same panel, does NOT behave the same way**
  (movement 0.2450, below T1, largest mover `ACH-002795`) — **so the immunoproteasome pair splits**, with no
  explanation offered.
- ⚠⚠ **What it does NOT do, stated in `RESULTS.md` §6 rather than buried: it does not resolve the label
  (0.35, unchanged), does not drop the line, retracts nothing, and does not verify either source table
  against the DepMap matrix — Sim 43's `data/` is not committed, so Sim 64 checks each table against ITSELF
  and against the OTHER, while Sim 58 did the stronger check against the bytes on a different panel set.**
  **Confidence that any of it changes a therapeutic conclusion in V4: 0.05. It changes which numbers need a
  qualifier, not which routes are viable.**
- ⭐ **And one piece of tooling is FIXED rather than re-noted: night 22's reproducible grounding defect is
  confirmed to be specific to a newline- or space-separated entity list.** Sim 64 fed `openmed_ner.py`
  **prose** instead — **exit 0, 29 rows, every gene span clean and typed `Gene_or_gene_product` at
  0.861–0.952, no merged spans.** ⚠ **One mis-typing survives and is recorded, not hidden: `CIC-DUX4` typed
  `CHEM` at 0.709 and `ACH-000772` typed `Cell` at only 0.573.** ⚠⚠ **Grounding is neither fact-checking nor
  tiering and no score here is evidence.**

### 2b. ⭐⭐ Sim 65 — `K1`'s fourth-night resource, and the useful half of the result is a RE-SCOPING

`sims/65-pxd050234-units-census/` · main thread, second orchestrator run. **Night 22 §9 item 11**, and
`L-V4-EWS-PROTEOME-HLA-PROGNOSIS`'s named-but-unopened resource. **V4's axis again, and V4 is not a lane.**

- ⚠⚠ **THE HANDOFF HAS CALLED THIS ITEM "CONCRETE AND CHEAP" FOR FOUR NIGHTS. It is concrete. It is NOT
  cheap — the processed DIA-NN output is `search_output.7z`, 3,220,172,683 bytes ≈ 3.22 GB in a 7z archive,
  read from a HEAD request tonight.** ⭐ **That mis-scoping explains four nights better than any lane's
  budget does, and it is the single most actionable line in this section.** **The cheapest remaining step is
  now NAMED and is three orders of magnitude smaller: `samples_runs_stages.xlsx`, 16,695 bytes, which may
  carry the donor and stage columns the SDRF lacks.**
- **What WAS cheap was the annotation, and all three criteria on it FIRE.** One 255,582-byte download, sha256
  recomputed from the bytes and **matched against a separately-requested `Content-Length`**.
- ⚠⚠ **`K-65-A1` FIRES at 4.4865×, and it is the ADR-0033 defect in its purest form on a resource this
  project was about to build on: `PXD050234` is 332 RUNS / 179 COLLAPSED SAMPLES / 74 INFERRED DONOR
  PREFIXES.** **Quoting "n = 332" overstates independence by up to ~4.5×; "n = 179" by up to ~2.4×.**
  ⚠ **The trap is that `source name` has 332 DISTINCT VALUES — it reads like a sample id and is not one.**
  ⚠ **The 74 is an INFERENCE from file-name structure and is `[VERIFY]` at 0.45: the SDRF carries NO
  patient, donor or subject column at all, so it is an upper bound on independence, not a patient count.**
  ⭐ **All three levels are quoted together by pre-registration, so a reader who rejects either collapse can
  still see the count they reject.**
- ⚠⚠ **`K-65-B1` FIRES: `characteristics[disease] = "not available"` on 332 of 332 rows, so THIS ANNOTATION
  FILE cannot be used to select a disease cohort.** ⚠ **Per its confounder clause that is NOT "the disease is
  unknown" — the project title is *"Proteomic landscapes of Ewing sarcoma…"* and `Ewing sarcoma` is an
  explicit submitted keyword. The annotation layer and the submission are different artifacts.** An ADR-0032
  finding in a new place: **the project record and its own community annotation disagree about whether the
  disease is recorded at all.**
- ⚠ **`K-65-C1` FIRES: every row declares `technical replicate` = 1 while 153 samples carry TWO runs each**
  (two compensation-voltage settings). **Reported as "the replicate fields cannot be taken at face value",
  NOT as "the submitters mislabelled their replicates" — it may be a VOCABULARY mismatch, and the clause
  pre-committed that wording.** Operationally: an analysis trusting that field would treat **332 correlated
  measurements as 332 independent ones.**
- ⚠⚠ **Unplanned and NOT scored: `characteristics[organism part] = "adipose tissue"` on all 332 rows of a
  BONE and soft-tissue tumour study**, and `cell type = "not applicable"` throughout. ⭐ **Handled exactly as
  night 22 settled `GSE218036`'s THYMIC note: RECORD IT, DO NOT "FIX" IT.** The resource stays usable and
  the note travels with it.
- ⭐⭐ **A 200 IS NOT AN ANSWER, and tonight it was live rather than quoted: the PRIDE v2 `files/byProject`
  endpoint returned HTTP 200 with ZERO BYTES twice — with a filter and without, so it is the ENDPOINT and
  not the filter — and the successful SDRF GET took THREE attempts (`curl (7)` connect failure, `curl (52)`
  empty reply, then 200 with `--retry-all-errors`). The whole record is in `MANIFEST.md` rather than
  smoothed into "downloaded the file".** ⭐ **And the portable routing lesson, which is the first POSITIVE
  counter-example this project has to set beside night 22's DSMZ and ATCC failures: the three non-RAW files
  are NOT on the v3 API's first page and ARE in the plain HTTPS directory listing. An agent that asked the
  API alone would have concluded there are no processed results, and would have been WRONG.**
- ⚠⚠ **What it does NOT do: it reads NO PROTEIN.** The `HLA-A/B/C` · `B2M` · `TAP1` · `PSMB8/9` · `NLRC5` ·
  `PRAME` coverage question `K1` actually asks **remains a COVERAGE GAP, never a null** (ADR-0026). ⚠ **And
  note how directly it would have borne on tonight: Sim 64 found `B2M`, `CD276` and `PSMB9` label-sensitive
  and `NLRC5`'s line call label-carried — ALL AT TRANSCRIPT LEVEL — and this is the resource that could in
  principle answer them at protein level. It did not.** ⚠ **EWING cohort throughout: every figure is an
  Ewing / P1 statement and NEVER a CIC-branch number** (ADR-0029).
- ⭐ **Grounding clean again on prose input** — exit 0, 17 rows, every gene `Gene_or_gene_product` at
  0.924–0.945, **a second confirmation that night 22's merged-span defect is specific to list input.**
  ⚠ **Recorded honestly: *ferroptosis* was NOT detected at all, and *bone* is typed `Cancer` at 0.760.**

**Ranking and register updated in the same change:** `findings-ranking.md` rows **Y-8 … Y-10** and register
row **`L-V4-PXD050234-UNITS`** — ⚠ **crediting NO night, and explicitly NOT a night for
`L-V4-EWS-PROTEOME-HLA-PROGNOSIS`: that row is about a prognostic ASSOCIATION and this one reads no protein
and tests no association.**

### 2a. ⭐⭐ `RB1` finally has an OWNER — a decision taken without asking, with the alternative named

**Night 22 §9 priority 3**, and the third night it was carried. `RB1` was surfaced **three nights running
from three different directions** — night 21 §4.2, night 20 §8 item 12, night 22's CDK4/6i hazard row, which
called it *"the highest-value unmeasured variable the project has named"* — and **it belonged to no vector,
which is exactly why three nights passed without it moving.** Recorded in
**`simulation-output/biomarker-voi-stratification.md` §6**, because `RB1` is a value-of-information item and
that is the VoI layer.

- **V1 owns the GATE from night 24** — whether Rb-pathway status is measurable here, what would measure it,
  and what it implies for the **CDK4 / CCND1 cell-cycle-execution leg and that leg's alkylator hazard**.
  ⭐ **This follows V1's existing mandate rather than inventing a remit.**
- **V4 keeps the CONSEQUENCE** — the interferon / MHC-I bridge — and **consumes V1's reading rather than
  re-deriving it.**
- ⚠⚠ **The framing survives the split: the hazard and the bridge benefit share ONE gate and there is no
  configuration yielding the bridge without the hazard.** Splitting ownership of a shared gate is
  bookkeeping; it does not split the gate. **It is NOT a fifth vector** (golden rule 8).
- **The alternative NOT taken:** giving the gate to V4, which is mandatory on night 24 and owns the benefit.
  **Rejected** because the gate is a cell-cycle variable V4 would have had to reach into V1's leg to use, and
  because an owner that is a lane *next* night rather than *this* night delays the item a fourth time.
- ⚠ **Sent to the running V1 lane as an explicitly NON-BLOCKING routing note** — told not to re-plan around
  it, and told that *"not done, budget went to priorities 1–3"* is a complete and correct answer, which is
  what night 22's V3 lane did with the same item. **Owned is not examined.**
- ⚠⚠ **The conflation the assignment exists to prevent, restated because night 22 found it live: `RB1`
  TRANSCRIPT values already exist on disk (Sim 49 tissue Δ −1.0023 plus a DepMap arm), so "no `RB1` data of
  any kind" is WRONG — while FUNCTIONAL / PROTEIN status remains genuinely unmeasured, the night-20
  metastatic 50%-of-1,043-specimens figure being IHC. Quoting the transcript as though it closed the
  functional question is the error.**

**Ranking and register updated in the same change** (ADR-0009): `findings-ranking.md` §Y rows **Y-1 … Y-7**,
and register rows **`L-V4-TE441T-SENSITIVITY`**, **`L-V4-NLRC5-LINE-LABELCARRIED`** and
**`L-ORCH-SCAN-FRAMING-DEFECT`** — ⚠ **all three proposed as crediting NO night toward promotion, because
provenance about our own numbers is not a finding about the disease.** ⚠ **And `L-V4-TE441T-SENSITIVITY` is
NOT a second night for `L-V3-TE441T-SENSITIVITY`: different panels, different genes, and the two passes
DISAGREE on half of `K-64-C1` / `K-58-C1`.**

### 3. LANE 1 — V1 Rate-Limiting (MANDATORY, at the three-night bound). Sim 62, on `claude-opus-5`

**Summary: `simulation-output/v1-rate-limiting/v1-night23-summary.md`. Sim:
`sims/62-te441t-sensitivity-v1-figures/`.** Model check clean — `claude-opus-5` only, no discrepancy
between what was named at spawn and what ran. **Nothing written under `.claude/`. The lane edited NO
register**; its rows were proposed ready-to-paste in §11 and **applied by the orchestrator** (see
`findings-ranking.md` "Night 23 / V1 lane rows" and the matching `leads-register.md` section). It used Sim
number **62** as reserved and touched **none** of 63 / 64 / 65.

**⭐⭐ The night's real result — `K-62-R1` FIRES, the first published kill-criterion structure this pass
has hit.** V1's headline claim (`L-V1-CDK-BRANCH-RESISTANCE`, via Sim 41's `K-41-B1/B2/B3`) rests on
**three per-LINE resistance ROUTES**, never on a median — so Sim 58's median leave-one-out design could not
see it. Route **`R_rb1_loss` is carried ENTIRELY by `TE441T`**: 1 route lost vs **0 and 0** for the other
two lines; the branch route inventory drops **3 → 2**. ⚠ **It does NOT kill the lead** — without the line
the remaining set {`E_cyclinE_bypass`, `6_cdk6_absent`} fires in 1/24 and 5/24 Ewing lines, both still
branch-informative, so **`K-41-B1` still does not fire.** `K-62-M1` does **not** fire (0 of 37 on the
pre-registered reading; 2 — `AURKA`, `MYC` — on an existence reading the lane named as overstating and did
not score). `K-62-R2` does not fire but is **FLOOR-LIMITED**. The adequacy gate passed **222/222** with both
sha256 recomputed from the bytes. ⚠ **No night is proposed for the reproduction** — reproducing one's own
arithmetic is hygiene, the standard Sim 58 set.

**⚠⚠ The portable finding, and it is the most transferable thing either lane produced tonight: a
median-only pass would have certified `RB1` CLEAN.** The `RB1` median moves only **−0.0552** (`A` =
−0.5521 — *calmer* than either other line's) while the route it carries is **wholly contested-line-
dependent**. So **ADR-0040's "use the bar that answers the question asked" extends to the ESTIMATOR, not
only to the threshold.** Carried as `L-V1-METHOD-ESTIMATOR-BLINDSPOT`, and **relayed to V3**, whose Sim 58
was medians-only — ⚠ **which does NOT invalidate Sim 58**: Sim 58 answered the question V3's figures posed,
and V1's figures posed a different one. Sim 58's mechanism otherwise **replicates** (`TE441T` extreme in
**89.2%**, median \|LOO\| **0.1363** vs 0.2900 / 0.2473). Two figures get *stronger* without the contested
line (`CCND2` separation 0.204 → 2.44 log2; `CCNE1`'s complete separation is `TE441T`-**independent**), and
`K-62-S1` turns the published CIC `SLFN11` median into a **reporting requirement** — 0.2750 *is*
`TE441T`'s own value, 0.4658 without it — **retracting nothing.** ⚠ An **ADR-0040 defect in Sim 41's own
design** (`R_rb1_loss` is a compound OR) is **recorded, evaluated both ways, and NOT retrofitted**.
⚠ The lane **does not** write that `TE441T` is or is not a CIC-DUX4 line; label-error confidence **0.35,
unmoved**, and the line is **not dropped** — it is the branch's entire second patient.

**⚠⚠ The phenotype lens (§4 of tonight's brief) produced the lane's most uncomfortable result, and it runs
against the lane's own earlier work: V1's dietary track has ZERO `UNTOUCHED` compounds — 0 of 14.** Four
are `UNEXAMINED`; the other **ten have direct oxazaphosphorine or nitrogen-mustard experiments that no
earlier V1 night had retrieved.** V1's earlier `UNTOUCHED*` labels (EGCG, selenium, omega-3, berberine)
were **search-coverage states, not examinations** — ⭐ **the same defect V3 found in itself on night 22,
reached independently in another vector, which makes it a cross-vector pattern and not a second night for
either lane.** ⚠⚠ **Ten states moved from "nobody looked" to "somebody looked", NOT from "unknown" to
"safe."** Two new hazards: **zinc** (0.40 mechanism / **≤0.10 at dietary exposure**, `L-V1-ZINC-ALKYLATOR-
BLUNT`) and **sulforaphane upgraded to BLUNT on direct in-cell data** (mechlorethamine IC50 **3.4–13×**,
Nrf2-dependent, PMID 26454883) — ⚠ **non-sarcoma, ~10–1000× food-achievable, synergy-publication-biased,
and sulforaphane's concentration is UNREAD because the abstract carries none.** ⚠⚠ **Sulforaphane is
carried by V3 and V4 as well; the hazard must travel with it into both.** `L-V1-CURCUMIN-ALKYLATOR-BLUNT`
gets a **caveat and no re-grade** — four opposite-direction or null papers exist against its "no
replication in either direction" clause.

**`L-V1-POLYPHENOL-EXPOSURE-DROP` — the lane addressed the night's named example directly, and the row
survived its own falsifier's second leg.** 3 of 5 backbone agents are documented OATP1A2/2B1 substrates
(all in vitro; **no human transporter experiment for any of them**). ⚠⚠ **The transfer SPLITS by route:
≤0.05 for the IV backbone, ~0.30 (0.15–0.45) for ORAL ETOPOSIDE** on one human datum (**PMID 12389073**,
grapefruit juice, AUC **−26.2%**, **n = 6**, CYP3A/P-gp co-modulation not excluded) — against **0.90** that
the class is real. ⭐⭐ **And the phenotype-relevant line: IFOSFAMIDE has the WEAKEST OATP link of the five
— the agent behind the complete radiographic response is the one LEAST exposed to this mechanism.** ⚠ V1's
standing bound *"no human study of any V1 compound with any backbone agent"* is **FALSE AS WORDED and was
NARROWED, not retired.** ⚠ **Both legs of the original falsifier have now failed, so the row needs a NEW
one** (proposed: a human PK study of any V1 compound with oral etoposide showing AUC GMR ≥ 0.85).

**The CDK4/6 + PI3K item is now primary-sourced and reported on its hazard.** Primary is **PMID 42314514**
(Gloege et al.); its own abstract says ribociclib alone gives **"G0/G1 arrest with minimal effect on
viability"** — *that is* the substrate-loss mechanism, stated by the authors about their own data. ⚠⚠
**Three framings in circulation — "non-genotoxic", "maintenance or bridge", "cancer stem cell" — are the
COMMENTATOR's (PMID 43262804) and are absent from the primary's full text.** **0.30 BLUNT unchanged from
night 22 — better sourced, not moved**, and therefore **no independent night.** ⚠ **The alkylator
interaction is `UNEXAMINED`, not `UNTOUCHED`: no alkylator and no etoposide appears in any of the 180
combinations.**

**Perishable and `[VERIFY]` work:** copanlisib's FDA withdrawal is **2024-03-18** (89 FR 19327, NDA
209936), **two years old — not recent**, and **EMA authorisation never existed** (application withdrawn
2021-12-20). The **tazemetostat EMA `[VERIFY]` is CLOSED** at centralised-dataset level (0 of 2,778), three
residuals still open. ⚠ **The gnomAD pin is NOT closed** — the API is GRCh38, unversioned, matches neither
v4.0 nor v4.1, **and the "FUS most constrained" ordering REVERSES in GRCh37.**

**Housekeeping:** grounding **exit 0, 57 rows, recorded WEAK** (the nested-span defect reproduced on the
same two identifiers; all three specialists used comma/prose input and none hit it). ⭐ The lane
independently found a further mitigation — **appending a period per entity gives 0 nested spans** —
**proposed, not adopted.** `research_models.py` **not used for a FIFTH consecutive night, stated rather
than skipped silently.** **`IB120` not attempted**; the wording stays *"not in these three resources."*
The `RB1` ownership note was acknowledged mid-run without re-planning, and the lane gave the cheap bounding
statement asked for. A red-team pass is recorded in its §10.1, **including the admission that it did not
search disconfirmation as hard as it searched the result.**

**⚠ V1's closing line: `BREAKTHROUGH CANDIDATES: none`** — and it weighed three rows to get there.
`L-V1-POLYPHENOL-EXPOSURE-DROP` now has **three nights with genuinely differing independence axes** and
**V1 still declines it**, for two reasons that cut against its own lane: the 0.90 half is **established
human pharmacology this project did not discover**, and the half that *is* ours stands at **≤0.05** for the
IV agents and rests on **six patients** for the one oral agent. ⚠⚠ **V1 states plainly that the promotion
question is live tonight and belongs to the orchestrator and the owner, not to the lane.** See §8 for what
the orchestrator did with it.

### 4. LANE 2 — `mrna-vaccine-research` (drawn at random from the V4/mRNA tie at staleness 2). Sim 63, on `claude-opus-5`

**Summary: `simulation-output/mrna-vaccine-research/mrna-night23-summary.md`. Sim:
`sims/63-alkbh5-epitranscriptomic-barrier/`. Specialists:
`.../night23/immune-effects.md`, `.../night23/oncogenic-risk.md`.** Model check clean — the lane quoted
its own system prompt verbatim and only `claude-opus-5` appears in it, so **tonight's dispatch override of
`agent-mandates/README.md`'s `sonnet` pin took effect.** **No `.claude/` write. No register write by the
lead or either specialist**, and **neither specialist minted a sim number** (the lead re-stated that
mid-run on seeing helper scripts appear). ⭐ The lead **verified by content, not by assumption**, that the
`00-INDEX.md` / `findings-ranking.md` changes it found on disk were the **V1 lane's**.

**⭐⭐⭐ The scan's starred paper was TESTED, not relayed — and the night's output is a WARNING rather
than a lead.** PMID 43265454's upstream node `ALKBH5` **is measurable on GPL17811**, absent **by symbol
only**, because the platform annotation predates the symbol (`54890_at  54890  alkB, alkylation repair
homolog 5 (E. coli)`). ⚠⚠ **A lane that grepped the symbol and stopped would have recorded a FALSE
COVERAGE GAP and closed the thread for the wrong reason — and that cuts directly against ADR-0040's own
pre-registration corollary, which tells a lane to grep the per-gene CSVs before pre-registering.** Gate
**5/5**, including a **new clause reproducing Sim 46's `NLRC5` anchor to +0.000024**. `ALKBH5` **6.4356,
69.98th pct, above the expressed bar → the route is NOT CLOSED, nothing more** (0.80 present in the
tissue; **0.20 tumour-cell-intrinsic**, the compartment caveat credentialed by PMID 42447266's functional
prognostic **stromal** `ALKBH5` in PDAC CAFs). `K-63-C1` **did not fire against a declared 0.55 prior** —
the direction reproduced **weakly, on one comparator**.

**⚠⚠ THE NIGHT'S MOST CONSEQUENTIAL RESULT, and it is the opposite of what the steer invited.** **PMID
42533115 (read live) has `ALKBH5` SUPPRESSING PD-L1 via m6A-`YTHDF3`** — prescribing the **opposite**
manipulation to the osteosarcoma paper. So an `ALKBH5`-depletion MHC-I route carries **a named mechanism
for raising PD-L1.** ⭐⭐ **That is a SECOND independent mechanism for the WARNING half of the V3 → V4
bridge, after Sim 55's `CD274`-over-`HLA-B` — and it generalises further than the first, because this axis
is NOT interferon-driven, so "an MHC-I-raising intervention also raises PD-L1" no longer rests on the
trivially-IFN case where both genes are simply IFN-γ-inducible.** `YTHDF3` **is expressed** here (79.59th
pct) while `CD274` sits at **background** (2.2966, Sim 46) — both readings are owed.

**⚠⚠ `L-V34-NLRC5`'s promotion gate is NOT met, and the lane refused to move the number.** The register
names *"a `NLRC5` perturbation in a **sarcoma** model"* as the only promoting move; **an `ALKBH5` depletion
is not that**, and whether `NLRC5` was itself perturbed is **`[VERIFY]`** (`pmc: null`). Proposed
**unchanged at 0.60, no night credited** — ⭐ and the lane **corrected its own draft**, which had carried
the superseded **0.78 / four-datasets** figure. ⭐⭐ **ONE FULL-TEXT RETRIEVAL DECIDES A TEN-NIGHT GATE:
retrieve PMID 43265454's full text and answer one question — was `NLRC5` perturbed directly? If yes, the
gate opens on a **P2** model (the upstream perturbation leg moves **P4 → P2**, not P1, not P0). If no, it
stays shut. No compute required. This is the cheapest high-value action available to night 24.**

**⚠⚠ The strongest numbers in the run are a CONFOUNDER, recorded not fixed.** `NLRC5`, `CCL5`, `CD274`,
`TAP1`, `PSMB9` and `HLA-A/B/C` are **all** immune-expressed and IFN-inducible and **all** low in the
**same 14 biopsies** — **one explanation, not eight findings** — filed as a mandatory caution on
`L-D1-MHCI`'s **tissue** arm (0.90, `CORROBORATED`, **not overturned**; the single-cell split behind
`L-V34-NLRC5`, `B2M` 99.4% of tumour cells vs `NLRC5` 3.1%, is what a pure-infiltrate story cannot
produce). ⭐⭐ **And the reconciliation reading, which is the orchestrator's and neither lane's: with Sim
64, the two arms of the class-I claim have ORTHOGONAL weaknesses — the TISSUE arm is label-robust but
infiltrate-confounded, the CELL-LINE arm is compartment-clean but label-fragile (`NLRC5`'s `cic_expressed`
flag flips True → False when `TE441T` is dropped). Neither weakness is the other's, so NEITHER ARM RESCUES
THE OTHER, and the agreement between them is weaker than it looks.** ⚠ `NLRC5` sits **−0.000357 below**
the operative bar — nominal, and the lane **says so rather than leaning on it.**

**⭐ ADR-0040 earned its keep on the first night it was in force, and the lane demonstrated it rather than
asserting it: `K-63-B1` FIRED while `K-63-B2` MISSED BY 0.0056.** Sim 59's bundled form would have returned
**one flat "does not fire" and hidden the discordance entirely.**

**Alkylator axis (the §4 phenotype lens):** `ALKBH5` depletion is a **HAZARD** — **`UNSUPPORTED` by a named
40-record search** and ⚠⚠ **`UNEXAMINED` on family selectivity, because `ALKBH2`/`ALKBH3` repair precisely
the lesion class ifosfamide creates, and an *a priori* expectation that an RNA demethylase carries no
alkylator interaction is not an examination.** The CYP legs are kept as **TWO** calls, not collapsed into
one: **CYP3A `UNTOUCHED` ~0.70 — ⚠ a CONCURRENCE with V2's night-22 number and NOT independent of it (the
same two PMIDs), so it must not be logged as a second night — and CYP2B6 `UNEXAMINED` WITH NO NUMBER.**

**Oncogenic-risk track:** the **first quantified TMB constraint** this lane has had (0–4.5 mut/Mb; ≤ 1.0
in the only multi-patient subset) — ⚠⚠ **but no cohort figure exists, and the derived subset's method
FAILED ITS OWN CROSS-CHECK 14 of 16, so the lead did NOT promote it to a sim. That was the lead's call,
made against its own result.** ⭐⭐ **The clearest negative method result of the night came out of the same
work and reaches much further: 14 of 16 CIC–DUX4 SV calls in the FoundationOne Heme release land in
leiomyosarcoma, angiosarcoma and liposarcoma, 2 in Ewing, 0 of 58 in the URC/EL stratum — an SV-call-based
CIC cohort definition is UNRELIABLE on at least one provider, and this repository defines CIC branches by
label and call in several places. A design constraint in the `L-W1-K3` family sense: nothing to act on,
something to stop doing.** Bone-delivery items closed as a **recorded negative**, as expected.

**⚠⚠ A DEFECT IN TWO LIVE GUARDRAILS, found by this lane and FIXED by the orchestrator tonight.**
`skill-mandates/sarcoma-contract.md:32` and `skill-mandates/sarcoma-orchestrator-intake.md:72` were still
serving the D1+D2 posterior as **`~0.36`** — Sim 10's superseded sum — **to every agent that loaded them on
nights 22 and 23.** Root `CLAUDE.md` was corrected forward on night 22; **the skills were missed by that
forward correction.** ⭐ **The lane flagged it and deliberately did NOT fix it — "a lead editing a shared
skill while another lane reads it is how two lanes collide" — which is the right call and is why the fix is
the orchestrator's** (see §5 for the action and §11 for the re-grep). ⭐ **A grep would have found it; nobody
had grepped the skills.**

**The lane left work on the table and said so rather than silently:** it is **leaving the carried `CDH4`
Arm-D follow-on**, with reasons, and offers the estimator **unconditionally**.

**⚠ `mrna-vaccine-research`'s closing line: `BREAKTHROUGH CANDIDATES: none`.**

### 5. ⚠⚠ DEFECTS OF THIS ORCHESTRATOR'S OWN, recorded not hidden (ADR-0025 §1)

1. ⚠⚠ **`git add -A` swept in-progress lane files into MY commits, twice.** Sim 62 (V1's) went into the
   **Sim 64** commit `b8b5114`, and V1's summary plus the mRNA lane's partials
   (`sims/63-alkbh5-epitranscriptomic-barrier/RESULTS.md`, `mrna-night23-summary.md`, the `night23/`
   specialist files) went into the **Sim 65** commit `465128c`. **Nothing was lost, overwritten or
   corrupted** — but **those two commit messages do not describe what they contain**, and a reader going by
   message alone would attribute a lane's work to the orchestrator's sim. ⚠ **Not rewritten: the history is
   left as it happened and the mis-description is recorded here instead.** **Remedy adopted for the
   remainder of the night and recommended as standing practice: stage EXPLICIT PATHS, never `-A`, while any
   lane is running.**
2. ⚠⚠ **I put THREE wrong facts into V1's brief, and the lane corrected all three.** (a) **PMID 21077648's
   "organic anion transporters" are OATs (SLC22), NOT OATPs** — V1's night 18 had used it as OATP support
   and **my brief repeated that error forward instead of catching it.** (b) My brief asserted *"no paper
   says etoposide is an OATP substrate"*, which is **now FALSE for OATP2B1.** (c) ⚠⚠ **I attributed the
   CDK4/6+PI3K framings "non-genotoxic", "maintenance or bridge" and "cancer stem cell" to the AUTHORS;
   they are the COMMENTATOR's (PMID 43262804) and are absent from the primary's full text.** The primary is
   **PMID 42314514** (Gloege et al.), whose own abstract says **"G0/G1 arrest with minimal effect on
   viability"** — *that* is the hazard. **The same misattribution is in
   `evidence-refresh-2027-01-02-night23.md` and in §1 of this section**; it is corrected **here**, forward,
   with the wrong wording named so the error is findable rather than invisible.
3. ⚠ **`copanlisib`'s FDA withdrawal is 2024-03-18** (89 FR 19327, NDA 209936) — **two years old, not
   recent** — and **EMA authorisation never existed** (application withdrawn 2021-12-20). **Tonight's
   evidence refresh reads as though the withdrawal were new.** Corrected here and in the register row; the
   refresh's own wording is left as written.
4. ⚠ **The night-23 section of `findings-ranking.md` was headed `§W`, a letter night 21 already holds.**
   Corrected to **`§Y`** within the same night (the row ids were always `Y-1 … Y-10`, so no row id changed
   and nothing pointed at the wrong letter). **Recorded, not silently fixed.**
5. ⚠ **I opened two register rows the V1 lane did not propose** — `L-V1-ZINC-ALKYLATOR-BLUNT` and
   `L-V1-SULFORAPHANE-ALKYLATOR-BLUNT` were proposed for `findings-ranking.md` only — **and I wrote their
   `Kill criterion` cells myself**, to ADR-0040 shape, because the lane supplied none. **Those two cells are
   ORCHESTRATOR-AUTHORED, UNRUN, and the lane has not agreed to them.** Stated in the register section
   itself so it cannot be mistaken for the lane's work.
6. ⚠ **Sim 63's index row was RE-CUT by me** from the lane's five-cell shape into this file's standard
   `Question / Data / Headline result / Kill criterion` columns. **This is precisely the
   "correct-identifier-context-stripped" defect class that night 22 established is introduced AT
   RECONCILIATION and that a grep cannot see.** Mitigation applied: the adaptation is **declared above the
   row**, and **the lane's summary is named as authoritative** wherever a reading differs.

### 6. ⭐ The guild — what actually crossed between the lanes, and what did not

**Both lanes got the scan's starred paper (PMID 43265454) and both did something with it, which is the
whole point of routing it to two.** V1 graded the axis and found **branch `MYC` is NOT elevated** on
DepMap lines; the mRNA lane **measured the node** on primary tissue. ⭐ **The relay that paid for itself:
V1's `NLRC5` pointer reached the mRNA lane before it finalized, and the mRNA lane's finding that `ALKBH5`
is measurable on GPL17811 (absent by symbol only) came back the other way.** ⭐ **The mRNA lane also sent
back a PSMB-level correction — `PSMB9`'s LINE delta sign-flips under the contested label while `PSMB8`'s
does not, and its own citation is the TISSUE delta, which is unaffected.**

⚠⚠ **And the guild produced the night's sharpest same-night reconciliation item, which I have acted on:
V1's `L-V1-ALKBH5-MYC-UNEXAMINED` went STALE WITHIN THE SAME NIGHT.** Two lanes examined that axis tonight
from two directions — V1 on DepMap lines (CIC 6.5413 vs Ewing 7.2000, Δ −0.6587) and Sim 63 on GSE60740
tissue (CIC 11.2221 vs `EWSR1-NFATc2` 8.0758, δ +1.0000, p 0.000017) — and **neither supports the `MYC`
leg.** `UNEXAMINED` means nobody looked; **two lanes looked.** ⭐ **Resolution applied, and it is a SPLIT
rather than a wholesale re-grade: the `MYC` LEG is now `UNSUPPORTED` (searched, measured on two arms, no
support found — with the comparator and compartment dependence named, since the two arms differ on both and
point in opposite directions), while the EPITRANSCRIPTOMIC AXIS itself remains correctly `UNEXAMINED` by
V1.** ⚠ **V1's own row is left standing exactly as the lane wrote it (ADR-0025 §1); the correction is
carried FORWARD in `findings-ranking.md`, because leaving `UNEXAMINED` in place would record a coverage gap
where a measured negative exists — the precise error that file's §D was retracted for on night 17.**

⚠ **What did NOT cross, stated rather than smoothed: the mRNA lane got NO REPLY from V1 on the `~0.36`
defect or on the symbol note, and recorded both as NON-ANSWERS, not as agreement.** That is the correct
record. ⚠⚠ **And the structural fact behind it, which tonight's brief got wrong: the brief said each lead
"may reach the other directly." It cannot — the orchestrator is the only relay, and every cross-lane
message tonight passed through me.** A lane that finishes before its sibling therefore has **no way to be
answered**, which is exactly what happened to the mRNA lane's two questions.

### 7. K1 — unresolved for a TWENTY-THIRD consecutive night, but no longer on the same grounds

**`K1` is not closed.** ⭐ **But Sim 65 changed what kind of open item it is: the handoff has called the
PRIDE `PXD050234` route "concrete and cheap" for FOUR NIGHTS, and it is concrete and it is NOT cheap** —
the processed DIA-NN output is **`search_output.7z`, 3,220,172,683 B ≈ 3.22 GB**, identified and **not
downloaded.** ⚠⚠ **That explains four nights of non-execution better than any lane's budget does, and the
handoff's own wording was the obstacle.** The `HLA-A/B/C` · `B2M` · `TAP1` · `PSMB8/9` · `NLRC5` · `PRAME`
coverage question `K1` actually asks **remains a COVERAGE GAP and was never a null** (ADR-0026). ⚠ **And
the resource's own annotation will not select a disease cohort: `characteristics[disease] = "not
available"` on 332 of 332 rows.**

### 8. Decisions this lane took without asking, with the alternative named each time

1. **`RB1` ownership split: V1 owns the GATE from night 24, V4 keeps the CONSEQUENCE.** Alternative named
   and rejected: giving the gate to V4 as well, which would have kept the whole axis in one vector but put
   a **cell-cycle-execution** variable in the immune vector's hands. **Sent to V1 mid-run as explicitly
   NON-BLOCKING**; V1 acknowledged, did not re-plan, and supplied the cheap bounding statement. Recorded in
   `biomarker-voi-stratification.md` §6 and in `L-V1-RB1-FUNCTIONAL-GATE`.
2. ⚠⚠ **`L-V1-POLYPHENOL-EXPOSURE-DROP` is NOT promoted to `OWNER-READY`, and I am the one who had to
   decide it, because V1 explicitly handed the question up.** The row **does** now have three nights with
   genuinely differing independence axes, which is the bar. **I decline it on the same reasoning the lane
   gave against its own work, and I think the lane was right:** the **0.90** half is **established human
   pharmacology this project did not discover**, and the half that is **ours** — transfer to *this*
   backbone — sits at **≤ 0.05** for the IV agents and rests on **six patients** for the single oral agent,
   with CYP3A and P-gp co-modulation not excluded. ⭐ **A row whose strong half is somebody else's
   textbook and whose own half is n = 6 is not what `OWNER-READY` is for.** **Alternative named: promote it
   and let the owner weigh the split themselves** — rejected because `leads-register.md` governs what leaves
   the repo, and a split that needs two paragraphs of caveat to avoid being read as advice about intake is
   exactly what `SCOPE.md` §4 exists to stop. ⚠ **It stays `EXPLORING` → candidate `CORROBORATED`, and the
   promotion question is now formally live for the owner.** **`L-W1-K3` remains the only `OWNER-READY` row.**
3. **The mRNA lane's crediting recommendation on `L-MRNA-ALKBH5-PDL1-CONFLICT` taken as given:** a NEW row
   cross-referenced to `L-MRNA-IFN-PULSE-HLAI`, **not a second night for it.** Alternative named and
   rejected: crediting tonight to night 17's row, which would have **widened that row's proposition
   mid-history** — its scope is an *IFN pulse* specifically, and tonight's route is not interferon-driven.
4. **The two guardrail fixes in `skill-mandates/` applied by me, not by the lane that found them.**
   Alternative: leave them for the owner. Rejected — they are **live files every agent loads nightly**, and
   one more night of `~0.36` is one more night of every lane weighting CIC-DUX4-direct evidence wrongly.
   **The prior value is preserved inline with its date, so nothing is quietly rewritten.**
5. **No ADR-0042 minted tonight.** See §9 item 1.

### 9. For night 24 — in priority order

1. ⚠⚠ **`scripts/research_models.py` (ADR-0024) has now gone SIX consecutive nights unrun** — V1 reported
   the fifth tonight and stated it rather than skipping silently. Night 22 asked for "a decision rather than
   a seventh note", and **tonight did not mint it either**: I deliberately held ADR-0042 until both lanes
   had landed so two agents could not mint the same number, and by then the budget was committed to
   applying twenty-nine proposed rows. ⭐ **It is the first item on night 24's list and it needs a DECISION,
   not a measurement: either the tool is part of the nightly loop and a lane is told to use it, or ADR-0042
   records that it is navigation-only tooling that no lane needs, and the nightly "not used" note stops.
   Next free ADR number is 0042, verified from `origin/main` tonight.**
2. ⭐⭐ **ONE FULL-TEXT RETRIEVAL DECIDES A TEN-NIGHT GATE, and it needs no compute: PMID 43265454 — was
   `NLRC5` perturbed DIRECTLY, or only via `ALKBH5`?** If directly, `L-V34-NLRC5`'s eleven-night promotion
   gate opens on a **P2** model. If not, it stays shut. **Highest value per unit cost in either lane's
   file.** ⚠ `pmc: null`, so this is a retrieval task, not a query.
3. ⭐ **The cheapest high-value TEST in either file, also needing no new data: FH-23.1 — does `NLRC5`'s δ
   stay ≤ −0.50 after conditioning on inferred immune fraction?** It is the one move that separates
   `L-D1-MHCI`'s tissue arm from the infiltrate confounder the mRNA lane recorded against it.
4. **Lane selection by STALENESS, per §0b:** **V4 is MANDATORY** (three-night bound), and the second slot
   is a **V2 / V3 draw at staleness 2.** ⚠ **V1 and the mRNA lane both ran tonight and are at staleness 0 —
   do not pick either.**
5. ⚠ **`RB1`: V1's first move on the gate it now owns is a SEARCH, not a sim** — does any public
   **protein-level** resource (CPTAC, DepMap proteomics, an RPPA panel) hold pRb or phospho-Rb for **any**
   CIC-branch or round-cell line at all? ⭐ And tonight made the gate's transcript leg **weaker, not
   stronger**: `K-62-R1` shows it is carried entirely by the contested line.
6. ⚠⚠ **`L-MRNA-TMB-SV-PROVIDER-DISCORDANCE` is a standing design constraint and should be read before any
   sim that defines a CIC cohort by SV call.** 14 of 16 such calls on one provider land in unrelated
   histologies. **This repository defines CIC branches by label and call in several places; none of them has
   been audited against this.**
7. **`L-V1-POLYPHENOL-EXPOSURE-DROP` needs a NEW falsifier** — both legs of its original one have now
   failed. V1 proposes: *a human PK study of any V1 compound with oral etoposide showing AUC GMR ≥ 0.85.*
8. **The `ALKBH2`/`ALKBH3` family-selectivity question is `UNEXAMINED`, not searched** — and it is the one
   that matters for the alkylator axis, because those two repair precisely the lesion class ifosfamide
   creates.
9. **`K1` is re-scoped, not closed** (§7). Any future attempt must budget for **3.22 GB**, and must not
   rely on `PXD050234`'s disease annotation.
10. ⚠ **The grounding tool's nested-span defect has a SECOND candidate mitigation, proposed and NOT
    adopted: V1 found that appending a period per entity gives 0 nested spans.** Tonight's prose-input fix
    already gives exit 0 with clean gene spans; **whether to adopt the period form is a tooling decision
    nobody has taken.**

### 10. ⚠ Do NOT do these

1. **Do NOT report `D1` as leading.** D1 0.311 ≈ D4 0.306, overlapping 90% CIs. **And do not write `~0.36`
   for the D1+D2 posterior** — it is **~0.42**, and two live skill files were serving the wrong number
   until tonight.
2. **Do NOT claim "not CIC-DUX4"** — ~26% still holds. `CASE-BASELINE.md` §2's guardrail governs.
3. **Do NOT treat Sim 63's `ALKBH5` result as "expressed by tumour cells"** — tumour-intrinsic confidence is
   **0.20**, and a functional prognostic **stromal** `ALKBH5` precedent exists (PMID 42447266).
4. ⚠⚠ **Do NOT cite the `ALKBH5`-depletion MHC-I route without its PD-L1 counterpart.** Two
   `Preclinical-Animal` literatures prescribe **opposite** manipulations; quoting one is quoting half.
5. **Do NOT quote `L-V1-POLYPHENOL-EXPOSURE-DROP`'s 0.90 without the split transfer** (≤ 0.05 IV, ~0.30
   oral etoposide on **n = 6**), and **do not read it as an instruction about anyone's intake.**
6. **Do NOT call any V1 dietary compound `UNTOUCHED`** — **0 of 14 qualify**, and ten of them have direct
   alkylator experiments that were simply never retrieved. ⚠ **"Somebody looked" is not "safe."**
7. **Do NOT write "CDK4/6i is driver-robust"** — driver-robustness on the CIC branch is **UNMEASURED** — and
   **do not attribute "non-genotoxic", "maintenance or bridge" or "cancer stem cell" to the authors of PMID
   42314514.** They are the commentator's.
8. **Do NOT log CYP3A `UNTOUCHED` ~0.70 as a second night** — it is a **concurrence** with V2's night-22
   number on the **same two PMIDs**, and **CYP2B6 carries no number at all.**
9. **Do NOT quote `n = 332` for PRIDE `PXD050234`** — it is **332 runs / 179 collapsed samples / 74 inferred
   donor prefixes**, and the 74 is itself `[VERIFY]` (the SDRF carries no donor column).
10. **Do NOT count Sim 62's 222/222 or Sim 63's 5/5 gate as evidence** — reproducing one's own arithmetic is
    hygiene, and both lanes declined a night for it.
11. **Do NOT build a CIC cohort from SV calls on one provider** without reading item 6 of §9 first.
12. ⚠⚠ **Do NOT write anything into `.claude/`.** Mandates live in `agent-mandates/` and `skill-mandates/`
    and are edited normally. **Only a stub's FRONTMATTER needs a staging directory**; the one that exists is
    `handoff/pending-claude-dir-stubs-skills/`, and an **agent** frontmatter change needs a newly created
    one.
13. **Do NOT touch `79ab70a` on `install-skill-stubs`** (§0a). It is on the remote, has no open PR, and its
    tree is byte-identical to PR #79's merge — **but no claim is made here about whether the stubs are
    correct.**
14. **Do NOT merge or approve tonight's PR.** Carol merges.

### 11. Verification and tooling record (2027-01-02, night 23)

- **Night number** verified from `origin/main` before anything was written: 22 existing `## Night N`
  sections → **23**. Highest sim on `origin/main` **61** (60 is an unintended gap), last ADR **0041** →
  **next free 0042**. Branch `AmmarArnt/nightly-research-n23` cut from `f424ea3`.
- **Branch `install-skill-stubs` / `79ab70a` examined factually and NOT touched:**
  `git branch -r --contains` → **only `origin/install-skill-stubs`**, so it is **on the remote** but **not
  in `origin/main`**; `git rev-parse 79ab70a^{tree}` **equals** `81f46a2^{tree}`, PR #79's merge — same 8
  files, 202 insertions / 1,322 deletions, authored 53 s apart; `gh pr list --state open` → **none**.
- **Markdown table cell-count validator** (the night-22 unescaped-`|Cliff δ|` defect) run after **every**
  bookkeeping edit — **five separate runs across `sims/00-INDEX.md`, `findings-ranking.md` and
  `leads-register.md`, 0 mismatches every time**, most recently 140 / 527 / 619 rows.
- ⭐ **ADR-0040's pre-registration corollary run BEFORE dispatch, not retroactively** (night 22 ran it
  retroactively twice): `ALKBH5`, `METTL3`, `METTL14`, `YTHDF1`, `FTO`, `RHOH` and `RAC1` absent from all
  five per-gene CSVs; **`NLRC5` PRESENT** in `sim46_per_gene.csv` with its figures recorded in advance.
  ⚠⚠ **And the mRNA lane then showed the corollary's limit: on GPL17811 a SYMBOL grep answers it WRONGLY,
  because the annotation predates the symbol.**
- **Grounding:** night 22's merged-span defect **fixed rather than re-noted** — it is specific to
  **newline/space-separated lists**, and prose input gives exit 0 with clean gene spans (Sim 64: 29 rows,
  0.861–0.952; Sim 65: 17 rows, 0.924–0.945). ⚠ **Surviving mis-typings recorded, not hidden:** `CIC-DUX4`
  typed `CHEM` 0.709 and `ACH-000772` typed `Cell` 0.573 (Sim 64); `bone` typed `Cancer` 0.760 and
  **`ferroptosis` not detected at all** (Sim 65). V1's run is **recorded WEAK** — the nested-span defect
  reproduced on the same two identifiers.
- **`scripts/research_models.py` NOT used — a SIXTH consecutive night, stated not skipped.** See §9 item 1.
- **Nine PMIDs verified live** in the refresh; two identifiers (43261708, 43261166) **CARRIED from night 22
  and labelled as carried**, per night 22's own mitigation for the reconciliation defect class.
- ⭐ **Repo-wide re-grep for the `~0.36` guardrail defect after fixing it: no further LIVE instance.** The
  remaining hits are **ULBP fold-changes in `agent-mandates/v3-lead.md` (unrelated)**,
  **`CASE-BASELINE.md`'s own correction note**, and **dated `docs/adr/0022`, which is not retro-edited.**
- **Sims run:** **62** (V1), **63** (mRNA lane), **64** and **65** (orchestrator, main thread). **Both
  orchestrator sims ran BEFORE anything expensive and Sim 64 fetched nothing at all.** Numbers 62 and 63
  were reserved for the lanes in advance and **neither specialist minted a number.**
- **Nothing was written under `.claude/`** by me, by either lead, or by either specialist — **verified, not
  assumed.**

**BREAKTHROUGH CANDIDATES: none.** *Stated as a conclusion and not a default.* Both lanes independently
returned `none`, and the three rows with any claim to it were each weighed and declined.
**`L-V1-POLYPHENOL-EXPOSURE-DROP`** is the only row in the repository that reached a third night with
genuinely differing independence axes tonight, and **§8 item 2 records why I declined it: its strong half
is established human pharmacology this project did not discover, and its own half is ≤ 0.05 for the IV
backbone and n = 6 for the one oral agent.** **`L-V1-TE441T-LABEL`** and
**`L-MRNA-ALKBH5-PDL1-CONFLICT`** are the night's two real results and both are **one night old**.
⚠⚠ **The night's most consequential finding is a WARNING, not a candidate — an `ALKBH5`-depletion MHC-I
route carries a named mechanism for raising PD-L1 — and a warning is never a breakthrough candidate.**
**`L-W1-K3` remains the only `OWNER-READY` row in the repository, and it is a negative result and a design
constraint.**

---

## Night 22 — 2027-01-01 (lanes chosen by STALENESS: **V2** mandatory, **V3** drawn at random)

> ✅ **COMPLETE — written incrementally, section by section, and NO `<!-- N22-PENDING -->` marker remains.
> Both lanes landed in full, including V3's four late arrivals (§4.9).** ⚠ **The incremental discipline was
> the reason it survived: had the wrap-up signal arrived at any point, everything written up to that point
> was already committed.** **If a FUTURE night's section stops at such a marker, the night was wrapped up
> before that part landed — read the lane summaries directly:**
> `simulation-output/v2-compiler-protection/v2-night22-summary.md` and
> `simulation-output/v3-hot-patching/v3-night22-summary.md`, plus
> `simulation-output/evidence-refresh-2027-01-01-night22.md` (the scan triage, which landed first and is
> complete) and `sims/59-cdh4-rcadherin-branch-check/RESULTS.md` (the orchestrator's own run, also complete).

**Branch `AmmarArnt/nightly-research-n22`, cut fresh from `origin/main` at `7e5294a`** (night 21, PR #76).
**Night number settled by ADR-0037:** night 21 was the first run of 2026-12-31, this is the **first run of
2027-01-01**, so it is **night 22**. Numbering taken from `origin/main`, not from any branch: **last ADR
0039; sims 57 (V2), 58 (V3, a deliberate gap if that lane ran no simulation) and 59 (the orchestrator's
own).** Sims 50, 55 and 56 remain taken or deliberate gaps. **`sims/00-INDEX.md` is the authority for sim
numbers, not a handoff sentence.**

**The orchestrator ran on `claude-opus-5`.** **Both lane leads were spawned through the Agent tool with
`model: opus` named EXPLICITLY** rather than relying on inheritance — the tool's `model` field is an enum
(`opus`/`sonnet`/`haiku`/`fable`) and does not take a full model ID, so `claude-opus-5` was named in the only
form the tool accepts. **`claude-fable-5-2`, Opus 5.5 and Opus 5.6 remain out for the orchestrator** (night
20's classifier stall; settled, not revisited). **Specialists were directed to `model: sonnet`.** **No file
under `.claude/` was written by anyone** — mandate content lives in `agent-mandates/`, and `.claude/agents/`
holds only loader stubs (ADR-0036).

### 0. Lane selection, and the record night 23 needs

| Vector | Last pass | Staleness as night 23 opens |
|---|---|---|
| **V1** | **night 20** | **⚠⚠ 3 — MUST BE A LANE ON NIGHT 23** |
| **V2** | **night 22 (tonight)** | **1** |
| **V3** | **night 22 (tonight)** | **1** |
| V4 | night 21 | **2** |
| `mrna-vaccine-research` | night 21 | **2** |

> **NIGHT 23 MUST INCLUDE V1.** It reaches the three-night bound — the rule the owner set on 2026-12-27: no
> vector waits more than three nights for a pass. **The second lane is a V4 / `mrna-vaccine-research` draw at
> staleness 2.**

**Tonight's lanes.** **V2 was MANDATORY** — it was at the three-night bound as night 22 opened (last pass
night 19), and night 21's random draw is what deferred it. **The second lane was a V1 / V3 draw at staleness
2, broken AT RANDOM before the briefs were written, and V3 won.** ⭐ **The draw happened to be the useful
one:** the cheapest open item in the repository — the `TE441T` with-and-without sensitivity pass — belongs to
**V1 and V3**, so it arrived with a lane rather than waiting a fourth night. ⚠ **But V1 has now been deferred
by a random draw for the second time running, and is mandatory on night 23.**

### 1. ✅ The scan triage — landed first, complete, and it cost one repository grep and six abstracts

**`simulation-output/evidence-refresh-2027-01-01-night22.md`**, written by the orchestrator in the main
thread while the lanes worked. **Cheap verification before expensive simulation.**

- ✅ **The one flagged trial check was answered from the repository WITHOUT SPENDING A QUERY.**
  **`NCT06820957`** was re-queried live on 2026-12-31 by **both** the night-21 orchestrator and the V4 lane:
  `TERMINATED`, `whyStopped` **"Drug supply issues"**, enrolment **2**, last update **2026-10-05** — and the
  catalog carries it correctly in **four** places including its **ADR-0013 R5** classification.
  ⚠ The residual is night 21's recorded date drift: **two retained V3 lane files carry `2026-10-02`**. Per
  **ADR-0039** that is corrected **forward, here, never in place**.
- **Six PMIDs read live from NCBI. All six resolve, all six carry abstracts, zero flagged.**
- ⭐⭐ **The night's most useful paper is the one that reports its own null, and it is about OUR METHOD.**
  **PMID 43259364** (*OMICS*) integrated **eight public transcriptomic and proteomic datasets in a rare
  sarcoma "without merging expression matrices"** — independently, this project's own ADR-0029 discipline —
  and then says in its own abstract: the composite immune/interferon result was **"inconclusive"**; the
  **held-out result was statistically NULL (FDR = 0.529 for ALL THREE AXES) and "did not replicate discovery
  after correction"**; **coverage was ZERO** for the CDK4/6, PLK1 and druggable-RTK signatures, leaving its
  lead programme **"without usable proteomic coverage"**; and *"the findings do not establish prognostic,
  predictive, or treatment-guiding signatures."* ⚠⚠ **This is external calibration on the CEILING of this
  project's own approach and it is not flattering.** ⚠ **A METHODS finding, ranked BELOW every real-data row**
  (ADR-0009), and **biologically P3–P4 — chordoma is notochordal and TBXT-driven.** **Do NOT cite its
  immune/interferon prioritisation as support for V4's axis**; the paper calls that result inconclusive and
  the entity is wrong.
- **PMID 43260318** — *"EWSR1 suppression limits the development of experimental liver fibrosis"* — a
  **wild-type EWSR1 loss-of-function phenotype that is BENEFICIAL rather than toxic over six weeks**, which is
  a mild genuine tolerability datum for V3's PROTAC/ASO track. ⚠⚠ **And it cuts the other way on V2's axis:
  malondialdehyde down, superoxide dismutase partially restored, apoptosis-associated responses attenuated —
  an ANTIOXIDANT-LIKE phenotype, which on a ROS-dependent backbone is a plausible BLUNT direction, the same
  shape as `L-V2-GPX4-ANTIOXIDANT-INVERSION` reached from an unrelated starting point.** ⚠ **The inhibitor is
  NOT NAMED in the abstract — `[VERIFY]`, and no compound is quoted.** Hepatic stellate cells are
  **fibroblasts**, not V2's mesenchymal progenitors; mouse liver is not human tumour; and **wild-type EWSR1 is
  not a fusion oncoprotein.** **Both lanes were given it.**
- **PMID 43261708** — EWSR1-region alterations in **two melanomas** mimicking clear cell sarcoma.
  ⭐ **Its one real use: `CASE-BASELINE.md` §2's guardrail is an ASYMMETRY — "read a positive fusion call as
  support and an ABSENT one as very nearly nothing" — and the absent-call half is extensively sourced while
  the POSITIVE half had never been stress-tested here. This stress-tests it.** ⚠⚠ **It changes NO number:**
  the index phenotype has **no reported EWSR1 fusion at all**, so a caution about reading positive EWSR1 calls
  has nothing to attach to. **`n` = 2, case reports, MELANOMA.** **A diagnostic-reasoning note, not a
  posterior update, and not a revision to §2.**
- ⚠⚠ **`NCT06820957` aside, FOUR scan items were CHECKED rather than assumed and all four came back negative
  for this stratum.** The **FAP radioligand** item does **not** reopen FAP — night 21 killed it **on
  MECHANISM, not absence of data**, and a GIST case report touches none of its three legs. The
  **hyperthermia nanoring** paper **must not be cited as hyperthermia support**: regional hyperthermia is
  **setting-dependent** (positive phase-3 in localized neoadjuvant STS, **negative** in advanced pretreated),
  and the index phenotype's open problem is relapsed lung nodules, i.e. the negative setting. The
  **hydroxyapatite-targeting** negative is irrelevant because **nobody proposed bone-targeted delivery** — the
  burden is LUNG. And ⚠ **the YAP1::KMT2A routing to V2 is DOWNGRADED to a note: it is a SPINDLE-cell,
  CD34-diffuse-strong, Ki-67 ≈ 5%, 2 cm, no-adjuvant, NED-at-12-months tumour — NOT a round-cell entity at
  all.** **Recording a checked negative is the point.**
- ⚠ **The osteosarcoma costimulatory signature (PMID 43261166) does not clear this project's bar**: no
  external validation cohort named, drug "sensitivity" is **CellMiner PREDICTION not measurement**, and the
  validation is **qRT-PCR of three genes in cell lines**, which validates expression rather than prognosis.
  ⭐ **Its use is the contrast with the chordoma paper: two public-data integrations in non-round-cell sarcoma
  landed the same week, and the one that reported its own null is the more useful paper.**
- **The two preprints are NOT PEER REVIEWED and are kept honestly as "mechanism adjacent, disease distant"** —
  both matched only because FUS is *"fused in sarcoma"* and **both are ALS structural biology.** FET-family
  RGG/condensate behaviour and FET–transportin recognition are the machinery the fusion oncoproteins run on.
  **Routed to V3 for a cheap read, explicitly not a simulation.** ⚠ **Neither may be cited at any tier while
  it is a preprint.**
- **Nils, and they are true nils:** ClinicalTrials.gov's broad query returned **0** for the window — ⭐ and it
  was **verified as a real nil rather than assumed**: widened to 2026-12-25 it returns **29**, latest update
  2026-12-29, so the query works and the registry simply posted nothing over New Year. CTIS returned nothing
  newer than **23/12/2026** (⚠ sorted locally because its sort parameter is **accepted and ignored**);
  archive.org returned **0** — the **FIFTEENTH consecutive** nil, still the bulk AI-written *"Second Medical
  Opinion"* series when widened — **spend no further budget there**; conference abstracts are out of season.
  **A nil in five sources is a statement about five sources, never about the world** (ADR-0026).

### 2. ⭐ The orchestrator's own run — Sim 59, and it ran BEFORE anything expensive, which is what was asked

`sims/59-cdh4-rcadherin-branch-check/` · run in the **main thread**. **V4 owns the surface-antigen axis and
V4 is not a lane tonight**, so the orchestrator absorbed the check — the night-20 / night-21 precedent for a
carried item whose owning vector is not dispatched.

The scan attached an explicit instruction to the new anti-CDH4 antibody paper: **check whether CDH4 is
expressed in this stratum before anyone spends more on it, and do it BEFORE a simulation rather than after.**

- **Adequacy gate `K-59-G0` PASSED 4/4, evaluated FIRST** (ADR-0034): both sha256 **recomputed from the bytes
  on disk** — a **fourth** independent recomputation eleven nights after the first — the 14 + 7 groups
  reproduced from **the GEO submitter's own characteristics** (ADR-0032), and Sim 56's anchors reproduced
  **`PRAME` 10.6523 and `MAGEA4` 2.6505, both exact to 4 dp.**
- **`K-59-A1` does NOT fire, against a prior of 0.55 declared before looking.** `CDH4` median **9.8169** vs an
  expressed bar of **3.6732** — **94.12nd percentile, rank 1,011 of 18,960, 0 of 14 below the bar, 0 of 14 at
  the background floor.** **The CDH4 route is NOT CLOSED on transcript.** ⚠⚠ **Per the confounder clause
  written INTO the criterion before the run, that means "not closed" and NEVER "expressed on the tumour
  cells": bulk tissue cannot assign a transcript to the tumour compartment, no deconvolution was run, and
  CDH4 is a neural-development cadherin, so vascular and neural stroma is a live alternative this run does
  not exclude in either direction.** Confidence the signal is tumour-cell rather than stromal: **0.35** — the
  binding uncertainty, and it is unresolved.
- ⚠ **`K-59-B1` FIRES: `CDH4` is NOT driver-robust** — Cliff's **δ +0.9388**, **p 0.0001**, Δ **+3.3753**
  against `EWSR1-NFATc2`, **which `CASE-BASELINE.md` §3 makes a D4 SUB-ENTITY.** ⚠⚠ **Arm B therefore tests
  DRIVER-ROBUSTNESS across the 0.311 / 0.306 coin flip and CANNOT test "CIC vs Ewing" — EWSR1-NFATc2 is not
  Ewing sarcoma.** **Both readings are recorded because they point opposite ways:** against a **construct** it
  is **the exact inverse of PRAME's virtue** (live on only **~0.42** of the posterior — D1+D2 = 0.311 + 0.105 = **0.416**, Sim 13 — and silent on the rest); for a
  **discriminator** it is the first near-separating candidate in primary tumours, and it arrives **the same
  week night 21 retired `FH-19-2`, PRAME's discriminator claim.** ⭐ **Same samples, same platform, same run:
  `CDH4` δ +0.9388 / p 0.0001 versus `PRAME` δ +0.2653 / p 0.3509.** A same-denominator comparison, not a
  transfer.
- ⚠⚠ **Two things keep it small, and both are in `RESULTS.md` §5 rather than buried.** **(a) It is NOT
  complete separation** — one comparator sample reads **8.8986**, above the CIC **minimum of 8.5223**, so
  δ = 0.9388 **not 1.000**. ⚠ **That is the exact claim shape night 18 had to demote for `CD276`**; here the
  material is already primary tissue and the separation is already incomplete, so **"near-separating, one
  overlapping comparator sample"** is the only available form. **(b) `CDH11` (+0.7959, p 0.0023) and `CDH2`
  (+0.6939, p 0.0097) move the same way**, so this may be a **cadherin-PROGRAMME difference rather than a
  CDH4-specific one** — confidence it is CDH4-specific: **0.30**. ⚠ `CDH1` and `CDH3` are at background in
  **both** entities, consistent with both being mesenchymal, so they are **not informative negative controls**
  and do not rescue the specificity argument. ⭐ **The reagent partly does: Ca4Mab-3 reports no detectable
  cross-reactivity with 21 other cadherins, so a transcript-programme confound bears on what the BIOLOGY
  means, not on what the ANTIBODY binds.**
- ⭐ **The two-bar design is a deliberate correction of night 21's own defect, not a flourish.** The mRNA lane
  convicted its `K-56-B1` of being too lenient for using a 10th-percentile **background** floor alone — a gene
  can clear it while sitting at the 36th percentile. **Sim 59 declares BOTH a background floor (2.1647) and
  an EXPRESSED bar (3.6732, the operative one), and reports the percentile rank alongside.** **Both criteria
  carry a MAGNITUDE and a CONFOUNDER rather than an existence condition** — the discipline both lanes were
  told to adopt tonight, applied to the orchestrator first.
- **The motivating paper, PMID 43262301, read live — and it is a REAGENT paper.** ⭐ It supplies a
  **flow-cytometry-capable IgG1κ anti-CDH4 mAb** where prior mAbs were western-blot-only, **KD ≈ 1.1–1.4 ×
  10⁻⁹ M**, and **endogenous CDH4 detected in U2OS, an OSTEOSARCOMA line** — the nearest thing to
  protein-level evidence on a sarcoma cell. ⚠⚠ **Zero round-cell content, zero efficacy, zero in-vivo, zero
  safety, and its closing "may have potential applications in the development of therapeutic strategies" is
  the authors' own speculative line and is NOT upgraded here.** `n_lines` 1, `n_patients` 1, **no round-cell
  line tested.**
- ⚠ **`UNEXAMINED`, not unsupported, and it is HALF of what the scan actually asked:** the **undifferentiated
  round-cell stratum** is not in GSE60740 at all, and neither is **BCOR-altered D4**. ⚠ **`CDH4`'s
  fusion-dependence was NOT tested** — the GSE60740 knockdown samples exist and were deliberately not used, so
  the Arm-D-style perturbation test Sim 56 ran for PRAME is **the cheapest remaining follow-on.** ⚠ **No
  DepMap arm was run and there is therefore NO `TE441T` with-and-without pair for `CDH4`** — deliberately,
  because V3 was running that pass tonight and a second agent computing it would have collided.
- **Confidence a CDH4-directed agent produces tumour control in this phenotype: 0.05.** Link 1 of 5
  (transcript → protein → surface protein → accessible epitope → tumour-restricted enough to spare normal
  tissue). **Alkylator axis: `UNEXAMINED`** — ⚠ **NOT `UNTOUCHED`**: an *a priori* expectation that an
  antibody carries no oxazaphosphorine interaction **is not an examination.**

### 2a. ⭐⭐ ADR-0040 minted — as the REMEDY, not as a conviction of tonight's lanes

**`docs/adr/0040-a-kill-criterion-must-state-a-magnitude-and-a-confounder.md`.** **`CLAUDE.md` §5 and
`docs/adr/README.md` updated to match. The next free ADR number is 0041.**

Night 21 §9 item 6 recorded this as *"a candidate ADR if a third night sees it; not written tonight."*
**I minted it before the third night rather than after, because the mRNA lane had already proposed it against
itself** (row `L-MRNA-CRITERION-TOO-LENIENT`) and a rule that exists only after the defect recurs is a rule
that cost a night to learn twice.

**The case, as the ADR states it: pre-registration has held for four consecutive nights — no gate re-cut
after a failure, verdicts reported as declared even when the declared form looks worst. CALIBRATION has
not.** Five criteria over three nights, three different agents:

| Criterion | The defect |
|---|---|
| `K-19-A` (night 19) | The first, convicted by the mRNA lane itself |
| `K-56-B1` | Asked whether `MAGEA4` sat at/below a **10th-percentile BACKGROUND floor** — it cleared that bar **while sitting at the 36.37th percentile, rank 11,857/18,960**, i.e. at background. **The corrected form fires; the pre-registered form did not** |
| `K-21-F` | Asked whether an HDACi × doxorubicin repair divergence **EXISTED** rather than whether it **survived proliferation adjustment.** It exists; the authors' own E2F adjustment puts the interval at **−0.516 to +0.010, spanning zero** |
| `K-21-E` | **Compound**, and its halves split — the operative clause held, *"mechanistically distinct"* was false |
| Sim 55 clause (v) | ⭐ **Mis-specified in the OPPOSITE direction — too STRICT**, holding an Input track to an H3K27ac threshold. **A gate can be badly written in EITHER direction**, which was a new entry in the defect catalogue |

⚠⚠ **What makes it dangerous is that every surrounding process worked.** All five were declared in advance,
evaluated in the declared order, reported with their pre-registered verdicts and never rewritten.
**The paperwork was impeccable and the instrument was blunt.** An existence bar almost always clears — in a
high-dimensional matrix something is nearly always present, different and correlated — so it is **not a
falsifier but a formality that protects the lead it was written to endanger.**

**The rule:** every criterion, gate clause and falsifier states **(1) a MAGNITUDE** — a numeric threshold with
its quantity named, using **the bar that answers the question asked** (an *expressed* bar for an expression
question, never a *background* floor) — and **(2) a CONFOUNDER it must survive**, named in advance **with the
verdict it pre-commits the criterion to**, so a non-firing criterion reads *"not closed"* rather than
*"established"*. **No compound criteria.** **Over-strictness is the same class of defect as over-leniency**,
and per ADR-0034 **neither licenses re-cutting the bar after seeing the data.** **Grep
`sims/*/*_per_gene.csv` for a gene before pre-registering a criterion about it** — night 21 wrote a falsifier
against a quantity another lane had computed two nights earlier.

- ⚠⚠ **It RETROFITS NOTHING.** All five criteria keep their pre-registered verdicts, and **a criterion
  convicted of mis-specification is NOT thereby a criterion that fired** — `K-56-B1` is still reported as not
  firing, with the conviction beside it. **Nothing here licenses re-scoring a past night.**
- ⭐ **It was applied to the orchestrator before it was asked of either lane.** Sim 59 declares **two bars
  rather than one** explicitly because of `K-56-B1`, and **its confounder clause is what keeps `K-59-A1`'s
  non-firing verdict reading "the route is NOT CLOSED" instead of "CDH4 is expressed on the tumour cells"** —
  a materially weaker and materially more honest claim than the same number would otherwise have supported.
- ⚠ **Honest costs, in the ADR rather than hidden:** it raises the cost of writing a sim; **a pro-forma
  confounder is a NEW way to fail it** and the next night that catches one should record it there; it **does
  not make anyone better at GUESSING the right magnitude**, only at making the guess auditable; and **it has
  NO enforcement mechanism if lanes stop red-teaming themselves** — two of the five were caught by the agent
  that committed them, which is the healthy version and also the fragile one.
- **Both lanes were told the number is taken**, so neither double-mints it.

### 2b. ⚠⚠ THREE DEFECTS IN LIVE FILES, all found by the V2 lane, all in files it correctly declined to edit

#### 2b.1 A LIVE `SCOPE.md` §4 violation — corrected IN PLACE, because it is a live layer

**`simulation-output/host-biology-modifier-layer.md`, the sarcopenia row, read *"Directly relevant to
imminent high-dose ifosfamide."*** ⚠⚠ ***"Imminent"* times an intervention to a particular person's treatment
window, which `SCOPE.md` §4 forbids and which NOTHING CAN WAIVE.** ⚠ ***"High-dose"* was additionally
unsourced** — the record says **four cycles of ifosfamide** and states **no dose**.

**Corrected in place, with the prior wording preserved in the note.** ⭐ **The in-place/forward distinction
matters and was checked rather than assumed: ADR-0039 corrects RETAINED protocol versions forward and LIVE
layers in place. This is a live layer.** ⚠ **The same sentence class was corrected in V2's own mandate on
night 16, so this is a recurrence of a known class in a different file.**

#### 2b.2 The guardrail carries the defect it exists to prevent — STAGED, not applied

**`.claude/skills/sarcoma-pre-output-check/SKILL.md` item A6** still reads *"NAC accelerated metastasis in
**Sayin 2014 mouse melanoma** model."* ⚠⚠ **Two real papers conflated into one: the melanoma/metastasis
result is Le Gal 2015, PMID 26446958; Sayin 2014 is PMID 24477002 and is LUNG CANCER PROGRESSION.**

⚠⚠ **This is the file every agent runs immediately before writing output, specifically to catch this class of
error — and item A6 is the item that tells agents to flag this very harm signal.** The same conflation was
corrected across five lines in three files on an earlier night and this copy was missed.

**Writes inside `.claude/` are impossible unattended (ADR-0036), so a corrected copy is staged in
`handoff/pending-claude-dir-n22/`** with a README naming the destination path and a ready-to-paste `diff` and
`cp`. ⚠ **Two earlier pending directories are still present — `pending-claude-dir-n20/` and
`pending-claude-dir-stubs/`. Night 22 did not check, apply or delete either and makes NO claim about their
state.**

> ✅ **SINCE RESOLVED (later the same day, daytime 2027-01-01).** The corrected line was applied into
> **`skill-mandates/sarcoma-pre-output-check.md`**, where item A6 now reads *"NAC accelerated METASTASIS in a
> mouse MELANOMA model — Le Gal 2015, PMID 26446958"* with Sayin 2014 named as the separate lung-progression
> paper. **`handoff/pending-claude-dir-n22/` is removed**, and so are `-n20/` and `-stubs/` — the state night
> 22 declined to claim was checked file-by-file before deletion and every staged correction was already
> carried forward. See the standing **STAGING DIRECTORIES** section at the top of this file.

#### 2b.3 ⚠⚠ `CASE-BASELINE.md` disagreed with ITSELF on the driver posterior, and the wrong figure reached MY OWN work

**§1(b) carried `~0.36` for D1+D2 while §3's table gives `D1 0.311 + D2 0.105 = 0.416` and §5a already read
*"now ~0.42, up from ~0.36"*.** **`~0.36` is Sim 10's SUPERSEDED sum; `~0.42` is Sim 13's.** The stale figure
had also propagated into **`CLAUDE.md` §1** and **`findings-ranking.md`'s Era-B header**, which is how it
reached new work — **and it reached mine: I wrote *"~0.36 of the posterior"* in Sim 59's `RESULTS.md`, the
evidence refresh, handoff §2 and ranking row X-2.** ⚠ **All four of mine are corrected, and so are the three
live files, with prior values preserved inline per ADR-0025 §1.**

⭐ **It is an EDITABLE Era-B file, so ADR-0039's "correct forward, never in place" does NOT apply and it was
fixed properly** — the V3 lane made exactly that distinction unprompted and correctly did not touch the file
mid-run. ⚠ **Past `## Night N` sections and retained Era-A artifacts are NOT retro-edited and several still
carry `~0.36` as a record of what was written then.**

### 3. LANE 1 — V2 Compiler-Protection (MANDATORY). Sim 57, on `claude-opus-5`

`sims/57-repair-signature-instrument-validity/` · `simulation-output/v2-compiler-protection/v2-night22-summary.md`
(824 lines, + `v22/`, **three specialists on `model: sonnet`**). **The lane reports its own system prompt
names `claude-opus-5` and only that — no discrepancy.**

#### 3.1 ⭐⭐ The lane asked the INSTRUMENT question before spending on biology, and the instrument answered against it

**The question: is `HALLMARK_DNA_REPAIR` — the gene set the handed HDACi item's entire divergence is measured
in — itself proliferation-loaded?** If it were, the handed item would be a measurement artefact rather than a
biological confound. **This is the cheapest possible question to ask before anything else, and it was asked
first.**

- ⚠ **The adequacy gate FAILED: 12,402 genes above the FPKM floor against a declared 15,000.** ⭐ **The bar
  was NOT re-cut — the FOURTH consecutive night this project has declined that.** **Arms C and D therefore
  carry NO CLAIM**, and the lane disclosed their content under embargo rather than quietly dropping them.
- ⚠⚠ **The lane convicted itself of THREE pre-registration defects in `K-57-A0`:** the threshold **sat above
  what the assay can deliver**; the clause was **MIS-SCOPED** — an expression-matrix clause gating Arm B,
  which reads no expression data at all; and it declared a **median over a 6-gene arrest panel where the two
  estimators gave OPPOSITE SIGNS.**
- ⭐⭐ **`K-57-B1` DOES NOT FIRE, and this is the result the lane most wanted on record.** Concordance of
  `HALLMARK_DNA_REPAIR` with GO:0006281 is **0.2617**, which **clears the magnitude bar** — **but the
  POSITIVE CONTROL FAILED** (`G2M_CHECKPOINT` reached only **0.4091** against a **0.65** bar), so **the
  confounder was not survived and the specific claim is WITHHELD.** ⭐⭐ **The lane's own sentence, and it is
  the best single argument for ADR-0040 that exists: *"Had I written an existence bar, I would have reported
  a false finding tonight."***

#### 3.2 ⭐⭐ What survives — and it REFRAMES the confound the project has now met three times

**`HALLMARK_DNA_REPAIR` is 10.46× enriched for GO repair genes and only 7.4% mitotic-cell-cycle (11 of
149).** Its non-repair ballast is **RNA/nucleotide metabolism and transcription** (68.5% / 45.9% / 34.2%);
**cell cycle is just 5.4%.**

> ⚠⚠ **So the arrest confound CANNOT be a gene-set-MEMBERSHIP artefact. It must run through REGULATION,
> because repair genes are themselves E2F targets.** **That kills the obvious remedy: curating a cleaner
> repair gene set would NOT fix it.**

⭐ **The lane's DNA-repair specialist reached the same place independently, from the literature rather than
the annotation** — **PMID 25881042**, and **PMID 19417021**, in which **`PCI-24781` lowers *RAD51* through an
E2F site on its promoter.** **Two routes, one answer**, which is the shape this project trusts most.

⭐⭐ **The consequence that travels furthest: NO TRANSCRIPT-LEVEL E2F ADJUSTMENT CAN SUCCEED.** PMID
43253589's adjustment — the one whose robust interval spans zero — **did not fail; it was STRUCTURALLY
INCAPABLE.** ⭐ **And it generalised to another lane's estimator within the same night: V3's Sim 61 convicted
its OWN E2F-module subtraction on this result, unprompted**, because that subtraction **scales by an
E2F-module readout and is therefore a transcript-level E2F adjustment in disguise** while *WEE1* is itself an
E2F target (§4).

#### 3.3 ⭐ A citation audit that came back CLEAN — and a defect class a grep cannot see

- ✅ **281 carried identifiers re-verified live: ZERO identifier defects.** **V2's Era-A citation problem was
  VECTOR-SPECIFIC, not project-wide** — a clean, informative negative, and the kind this lane is usually
  denied.
- ⚠⚠ **But the "correct identifier, stripped of species / route / endpoint" class is ALIVE AT TEN INSTANCES,
  and it is invisible to an identifier grep.** ⭐ **The strongest: PMID 33678115's *"EPA did not alter
  cyclophosphamide cytotoxicity"* is UNINFORMATIVE BY CONSTRUCTION — cyclophosphamide cannot be activated in
  a culture plate. A null that was never a null.** ⚠ **This is the third defect class this project has
  confirmed cannot be automated**, and tonight's staged skill fix (§2b.2) is a fourth instance of the
  same shape found by the same lane.

#### 3.4 The three handed items, and the CYP figure's provenance was wrong

- ⚠⚠ **The handed CYP `UNTOUCHED` 0.80 had the WRONG PROVENANCE.** The only 0.80 in the registers is
  **`L-MRNA-ALKYLATOR-UNTOUCHED`, which is about vaccine inflammation — a different subject.** **V2's own
  rows were `UNEXAMINED` at 0.25.** The lane re-derived rather than inheriting: **CYP3A leg → `UNTOUCHED`
  ~0.70**, and ⚠⚠ **`CYP2B6` — the PRINCIPAL cyclophosphamide activator — is `UNEXAMINED` for every
  candidate, and the lane assigned it NO NUMBER rather than inventing one.**
- ⭐ **V1's standing "no human study with any backbone agent" FAILS for V2, in the useful direction: NAC did
  NOT alter ifosfamide PK in 20 SARCOMA PATIENTS (PMID 1623211).** ⚠ **Parent-drug plasma PK only — and a PK
  null is NOT a PD null.** It says nothing about metabolite exposure, response, or the reservoir.
- ✅ **ADR-0038 DISCHARGED: `GSE218036` was opened at SAMPLE level before being built on** — **18 samples, 6
  conditions × 3 replicates, ALL `143B` (1 line / 1 patient), FPKM, exact concentrations recovered.**
  ⚠⚠ **A provenance defect found and RECORDED NOT FIXED: the submission metadata says *"Total RNA was
  isolated from each THYMIC sample"* in an osteosarcoma cell-line experiment.** **The series stays usable;
  anything quoting that record must carry the note.** ⚠ **`PXD101` / `PCI-24781` → belinostat / abexinostat
  stays `[VERIFY]`** — those are the codes GEO actually carries.

#### 3.5 The lane's own audit against ADR-0040, run on itself the night the ADR landed

| Criterion | Verdict against ADR-0040 |
|---|---|
| `K-57-A0` | ⚠⚠ **Fails on THREE counts** — **compound** (five clauses in one), **no confounder clause at all**, and a magnitude anchored to *"what would be convincing"* rather than **what the assay can deliver**, i.e. **too STRICT — the corollary's own named failure mode** |
| **`K-57-B1`** | ⭐⭐ **Fully compliant — and it is the one that WORKED.** Its confounder clause pre-committed the verdict in writing, so its non-firing reads **"withheld"**, not "refuted" and not "the set is fine" |
| `K-57-C1` | ✅ Compliant — pre-committed to *"partly separable"*, not *"separable"* |
| `K-57-D1` | ⚠ **Compliant in FORM, undermined in EXECUTION** — its confounder clause rests on a 6-gene median that gave **opposite signs between estimators**, so the clause could not discharge its own pre-committed duty |

⭐ **The lane also ran the grep corollary RETROACTIVELY, having failed to run it before pre-registering — and
it would have caught something.** Three of its six arrest-panel genes already had per-gene numbers on disk:
**`CDKN1A`** (Sim 49's DDR/alkylator-determinant panel *and* its `IB120` knockdown arm), **`MDM2`** (same
panel plus a DepMap arm) and **`RB1`** (tissue arm, Δ **−1.0023**). `CDKN1B`, `GADD45A` and `E2F1` were
genuinely new. ⚠ **This is the same defect the mRNA lane found in its own past on night 21 §5.4, reproduced.**
**Mitigating and stated so it is not overstated:** Sim 49's numbers come from `GSE248116`/DepMap rather than
`GSE218036`, **so they are not duplicate computations of the same quantity** — but the corollary's point is
that the lane should have known before declaring.

> ⭐⭐ **One routing note that ONLY the grep surfaced, and night 23 needs it.** Night 21 §9 item 4 calls
> ***`RB1` status* the highest-value unmeasured variable the project has named.** **Sim 49 already carries
> per-gene `RB1` TRANSCRIPT values.** ⚠⚠ **This does NOT contradict the handoff** — *"`RB1` status"* there
> means **functional / protein / Rb-pathway** status, and the night-20 metastatic figure (**50% of 1,043
> specimens Rb-positive**) is **IHC**, so **that remains genuinely unmeasured.** **But "no `RB1` data of any
> kind" would be wrong, and anyone designing around that gap should know the transcript values exist.**

#### 3.6 The shape of the lane's output

- ⚠ **NINE of FIFTEEN ranked rows are HAZARDS, each reported as the HEADLINE rather than footnoted** — which
  is the alkylator axis working as the owner specified it.
- **V2 states at the TOP of its summary, not the bottom, that it remains the most generic vector and its
  expected effect on an EXISTING tumour is small.**
- **24 proposed rows handed over ready-to-paste (1 sim-index + 16 findings + 7 register), of which 10 are
  proposed as crediting NO NIGHT — against the lane's own interest. It edited no register file.**

#### 3.7 ⭐⭐ The lane revised itself against V3 in BOTH directions, and produced the night's sharpest rule

**Revisions recorded BESIDE the original text rather than replacing it** (the night-21 convention); **§3.2 of
its summary is left exactly as written.**

- **One figure moved: `L-V2-REPAIR-SIGNATURE-REGULATORY` 0.80 → 0.85**, on **V3's hand-picked-panel argument
  only.** ⭐ **The lane deliberately did NOT raise it again on the Sim 61 corroboration — "that is a second
  ARGUMENT, not a new measurement, and stacking argument on argument earns no increment."** Its status cell
  now reads **"`K-57-B1` DID NOT FIRE — *not closed*, never *established*."**
- ⭐ **It WITHDREW its own generosity.** Its §3.2 sentence that *"V3's evidence is better than mine"* is
  withdrawn, because **V3 said it overstates V3's case** — a margin on 1-vs-1 contrasts from two lines in one
  laboratory, transcript only, no p-value. **The honest statement both lanes now sign: NEITHER INSTRUMENT IS
  STRONG.**
- ⚠⚠ **It counted a FOURTH defect against itself, and it is one I caused by relaying:** **reproducing a
  relayed summary statistic without asking for its per-contrast spread.** V3's *"the *WEE1* rise travels with
  a p21 rise"* is true of the **4-of-4 panel margin** and **NOT true contrast-by-contrast** (`CDS1_KDQ`: p21
  **−0.056** while *WEE1* **+0.894**). **V2's taxonomy is unaffected; its WORKED EXAMPLE was weaker than it
  presented it.** ⚠ **I passed that statistic on without asking for its spread, so the defect is mine as much
  as V2's — recorded in §5.**
- ⭐⭐ **The night's sharpest and most portable result, and it is a cross-lane product neither lane could have
  produced alone:**

  > **An adjustment that normalises by a module to which the test gene belongs is not an adjustment.**

  **Sim 57 predicted that no transcript-level E2F adjustment can succeed. Sim 61 then convicted its OWN
  E2F-module subtraction on that prediction, unprompted** — the subtraction **scales by an E2F-module
  readout** while ***WEE1* is itself an E2F target** — and its negative-control failure on *ETV4* is
  therefore **the PREDICTED behaviour of that estimator class, not a surprise.** ⭐ **A prediction made by one
  lane, confirmed on a different estimator in a different dataset, by the lane it inconveniences.** **The
  rule is checkable by inspection, which is what makes it worth keeping.** ⚠ **Credited to the V3 lane, whose
  result it is; V2 generalised it and proposes it as crediting NO night for itself.**
- ⭐ **And it generalises Sim 57 beyond MSigDB:** if the confound is regulatory, **curation buys NO immunity
  at all** — not by GO verification, and **not by hand-picking, which is harder to audit rather than safer.**

### 4. LANE 2 — V3 Hot-Patching (drawn at random from the V1/V3 tie). Sims 58 + 61, on `claude-opus-5`

**Model discipline clean.** The lane ran on `claude-opus-5`, named explicitly at spawn, and **its own
system prompt names `claude-opus-5` and only that — no discrepancy**, unlike night 20's V1. **All four
specialists and both mechanical helpers were spawned with `model: sonnet` passed explicitly** (ADR-0023);
**`model` was never omitted on a mechanical helper.**

⚠ **Three of four specialists landed: PROTAC/ASO, Synthetic Lethality, Differentiation Therapy. Still out
at the time this was written: Epigenetic Therapy, and the Era-B citation-spine audit** — a `model: sonnet`
helper checking V3's PMIDs live against NCBI, **the audit V3 has never had** while V1, V4 and V2 have had
**41 defects found between them**. **The lane's summary is complete and safe without them**: only §6.2/§10
is marked PENDING, with an explicit notice that if the marker is still there, that specialist's own file
under `v3-hot-patching/v22/` is the primary record. **Nothing is lost.**

#### 4.1 Sim 58 — ⭐⭐ the first full reproduction of V3's CIC-branch figure inventory

**Question: does V3's published DepMap CIC-branch inventory depend on DepMap's contested `CIC_DUX4` label
for `TE441T` / `ACH-000772`** — which Cellosaurus (NCIt C3359) and Cell Model Passports both call
Rhabdomyosarcoma — **and since `TE441T` is the branch's ENTIRE SECOND PATIENT, what does "3 lines, 2
patients" cost if the label is wrong?**

**Nothing was fetched.** Both inputs were already on disk and **both sha256 were recomputed from the bytes
and matched against Sim 14's own MANIFEST** — which exercises night 20 §8 item 10's candidate-ADR habit
(verify a re-used object against the repository's own published checksum) **for the second time and by the
mechanism that item named.**

- ✅ **`K-58-A0` PASSES: 82 of 82 published V3 CIC-branch / Ewing-comparator medians reproduce EXACTLY** —
  not within ±0.01 but to full printed precision, including Sim 14's 16-significant-figure values; **91/91
  genes resolved, none absent.** Plus an **unplanned second check**: Sim 49's `B_depmap` arm, a different
  script on a different night, agrees on CIC median, Ewing median **and** delta to 4 dp on 16/16
  overlapping genes. ⚠ **This is reproduction of ARITHMETIC, not of interpretation** — and the lane itself
  proposes it as crediting **no** night, because *"reproducing your own arithmetic is hygiene, not
  evidence."*
- ⭐⭐ **`K-58-B1` FIRES on 1 of 91 genes** — `DHRS3`, Δ **+2.6974 → +1.3627**. Eight genes move past
  T1 = 0.50 log2 at all, **but only one attributably**: `ALDH1A3` moves 0.65, yet **either other line moves
  it MORE** (+1.87, +2.52). ⭐ **An existence bar would have misreported that as eight.** The gene was
  scored against a **leave-one-out triple over all three lines**, because an n=3→n=2 median change is a
  **different estimator** and guarantees some movement on its own.
- ⭐⭐ **The headline that looks like reassurance is an ESTIMATOR FACT and the lane refuses to report it as
  reassurance.** `TE441T` moves the figures **LESS** than either other line (median \|LOO\| **0.1196** vs
  **0.2196**; largest of the three in only **22/91 = 0.2418**, below the 1/3 null) — **because it is the
  extreme value in 85.7% of genes and a 3-median ignores extremes.** ⚠⚠ **A 3-line median of which one line
  may be a different disease is a weak estimator whatever its label sensitivity.**
- **`K-58-C1` FIRES (0.8571)** and `TE441T` is **systematically the HIGH line** (63/91 = 0.6923; **9/11
  cell-cycle genes, 6/6 VDR-axis**). **Leading explanation: proliferation rate, not disease label.**
  **Label-error confidence stays 0.35, unchanged by anything tonight; the line is NOT dropped and nothing
  is retracted.**
- ⭐⭐ **`K-40-B2` / `CONFLICT-2` SURVIVE the drop**: all five core retinoid receptors stay above the floor
  without `TE441T`, and **`RARB` — the weakest of the five, the one holding `K-40-B2` at 4 of 5 — RISES**
  (0.1635 → 0.3257). **Night 15 failed to retire the concern on absence-of-target grounds; night 22
  establishes it cannot be retired on label-error grounds either.**
- ⚠⚠ **`K-58-D1` fires as pre-registered with TWO of its own clauses recorded as mis-specified**: clause
  (a) was a **sign test with no magnitude floor** — a bare existence bar, **5 flips as written, 0 once a
  0.50 floor is applied**, all five with deltas under 0.24; clause (b) used an **incoherent majority
  denominator** (`≥2 of 3` against `≥1 of 2` — a two-thirds majority against a one-half share), **13 as
  written, 4 coherently**. The pair is also **COMPOUND**, which ADR-0040 forbids. **Recorded, not
  rewritten. No bar was re-cut.** ⭐ **And `K-58-B1`, the criterion that carried the night's result, was
  well-specified** — magnitude T1 = 0.50 **and** a named confounder (the estimator change, via the LOO
  triple). **That contrast is the clearest in-run demonstration ADR-0040 has.**
- ⚠⚠ **A provenance note the lane recorded almost in passing, and it touches the project's most-cited
  mover: THE PUBLISHED CIC `SLFN11` MEDIAN IS `TE441T`'S OWN VALUE (0.2750); without that line it is
  0.4658.** **`SLFN11`-maintenance is Sim 10's single biggest mover (+1.145) and sits in the pursue-set in
  100% of samples**, so a figure behind it being **one contested line's own number** is a standing
  qualifier, not a footnote. ⚠ **It RETRACTS nothing — a 3-line median is still a 3-line median and
  `K-58-B1` did not fire on `SLFN11` — but any future `SLFN11` claim on this branch must state which value
  it uses and why.** **Ranked at `X-50`.**
- ⭐ **And the cohort arithmetic was verified from the files rather than inherited**: `ACH-000772` = patient
  `PT-nDp3Xt`, while `ACH-002795` and `ACH-002796` are **both** `PT-5JIQX7` — **confirming in this run that
  `TE441T` is the branch's entire second patient** (ADR-0033), instead of carrying that fact from a prior
  night.

#### 4.2 Sim 61 — the arrest confound, and TWO self-disconfirmations against this lane's own prior work

**Created by the lane's Synthetic Lethality specialist; number PROVISIONAL, and Sim 60 is an UNINTENDED
gap** (§2b / `sims/00-INDEX.md`). It answers night 20 §8 priority 2.

- ⚠⚠ **The *WEE1* rise does NOT replicate by a second route.** In `GSE248116`'s **p300-degrader** arm the
  fusion programme falls but ***WEE1* FALLS TOO** (−0.19, −0.44). The rise has replicated **only by
  knockdown** — and the lane ran this as a **falsification attempt against its own register row.**
- ⚠⚠ **The p21 framing fails contrast-by-contrast.** In `CDS1_KDQ`, **p21 FALLS (−0.056) while *WEE1*
  rises +0.894**, and the p21-high doxorubicin arm also *lowers* *WEE1*. *"The rise travels with a p21
  rise"* is true of the **4-of-4 panel margin** and **not** of the contrasts. **That is the claim I relayed
  to V2 without its spread (§5.2). V3 asks that both attributions stand, and they do: the original
  aggregate-without-spread is mine, and V3 states that it propagated it further, sending V2 a flat
  "travels with a p21 rise" before Sim 61 had run.** ⭐ **Recording it twice, from both ends, is the right
  outcome — neither agent is using the other as cover.**
- **Arrest attribution collapses**: RB/E2F- or p53-type arrest **≤ 0.10**, any arrest including unexamined
  types **≤ 0.25**, fusion directly represses *WEE1* 0.30. **Direction 0.80 and dependence 0.15 are
  unchanged** — the demotion is on the *attribution*, not on the observation.
- ⭐ **SIGN separable, MAGNITUDE not.** Unrelated-route arrest **lowers** *WEE1* in **7/7** arms (−1.20 to
  −3.19 log2); knockdown **raises** it in **5/5** (+0.76 to +1.04).
- ⚠⚠ **`K-61-W1` = INDETERMINATE, and its pre-declared negative control FAILED on `ETV4`** — the arrest
  arms predict **57%** of `ETV4`'s fall against a **25%** bar. **The canonical fusion read-out is itself
  partly arrest-coupled.** **The bar was NOT re-cut** (a fifth consecutive night). Per-arm slopes differ 3×.
- ⭐ **Sim 61 convicted its OWN estimator on V2's Sim 57, unprompted**: its E2F-module subtraction **scales
  by an E2F-module readout**, so it is *"a transcript-level E2F adjustment in disguise"* — and *WEE1* is
  itself an E2F target. **That is the return leg of the guild (§6), and it is the night's sharpest
  methodological result.**
- ⚠ **NO adequate arrest arm exists in CIC-branch cells.** The only candidate, `GSE291596` (tagtociclib),
  moved the module **+0.019 / +0.095** — **it did not arrest**, repeating `K-54-D1` on a different module.
  Named next sources: **LINCS L1000 `sig_info`/`cell_info` (`GSE92742`)**, then `GSE165729`, then the
  `GSE248040` bigWigs at the *WEE1* locus. **Seen but NOT opened: `GSE165729`, `GSE220114`, `GSE302748`.**
- ⭐⭐ **Two items owned by NO vector are now answered, and one kills a transfer.** ***`CCNE1` absolute COPY
  NUMBER = 2 in all three CIC-labelled lines***, line by line, **identical with or without `TE441T`**, and
  **0 of 40 Ewing lines reaches the 99th-percentile amplification bar of 12.6**. **PMID 40169546's
  PKMYT1–CCNE1 logic rests on AMPLIFICATION, so it does NOT transfer by its stated mechanism** — the
  branch elevation is **regulatory**. This answers night 21 §9 item 12's *"`CCNE1` copy number, never
  searched at all."* **A negative result and a design constraint, which is the class this project values.**
  And **`CDKN2A` transcript detected in 14/14 CIC-DUX4 biopsies (median 5.00)** — ⚠⚠ **but against the
  array's own 10th PERCENTILE, an imported convention and NOT a calibrated detection limit, which is
  exactly what the carried question asked for; and detection is not p16 function.** **Partly closed at
  best.**
- ⚠ **Sim 61's own ADR-0040 shortfalls, recorded not rewritten:** `G1` is **COMPOUND**; `G0a`/`G0b` name a
  magnitude but **no confounder and no pre-committed non-firing verdict**; and **`G0b`'s failure silently
  excluded MCF7, the doxorubicin arm and the copanlisib arm.**

#### 4.3 ⭐⭐ Differentiation — a standing V3 framing CORRECTED, and the only in-vivo ifosfamide datum in the lane

**Two material corrections to framing that `protocol-v5.md` §4, this lane's mandate and several nights of
V3 text all carry.**

1. ⭐⭐ **`CONFLICT-2` HAS a published pharmacological test — it was never only an inference.**
   **PMID 38137472** (*Biomedicines* 2023, **full text read this session**): SH-SY5Y, **1 µM retinoic acid
   ± 15 µM C646** (a p300 HAT-domain inhibitor); **C646 lowered H3ac/H3K14ac and "almost blocked"
   RA-induced neurite differentiation and the Tuj1/MAP2 rise.** `P-b` moves **0.55 → 0.62**, now **scoped
   to a differentiation readout** rather than stated flatly. ⚠ Counter-data reported rather than
   suppressed: **PMID 39267787** (ATRA + A-485 **cooperative** in liver cancer — but the readout is
   repression of `TRIM71` and the retinoid acts as a **repressor** at that locus, so a different question,
   not a contradiction) and **PMID 27001426** (C646 no effect on RAR-agonist-induced Scx localisation —
   also not a differentiation test).
   ⭐⭐ **WHY FOUR NIGHTS OF SEARCHING MISSED IT, and the lesson generalises: PMID 38137472's ABSTRACT says
   "specific inhibition of HATs" and NEVER NAMES C646.** An abstract-level search **structurally cannot**
   find it. ⚠⚠ **So night 20's "no pharmacological test found" was a TRUE statement about an abstract-level
   search and a FALSE impression about the world** — the ADR-0026 distinction, in its sharpest worked
   instance yet, and the reason that ADR is phrased as a claim about the *search*.
2. ⚠⚠ **"p300/CBP is an OBLIGATE coactivator for RAR/RXR" is RETIRED as overstated.** The genetic tests
   show the dependence is **paralog- and context-specific**, which "obligate" asserts it is not: **p300 but
   NOT CBP** in F9 cells (PMIDs 9607768, 10475063); **CBP for `Stra8`, with p300 knockdown ENHANCING it**
   (PMID 23785470); **PCAF for ATRA granulocytic differentiation** (PMID 28053092). **Replacement wording:
   RAR/RXR output is p300/CBP-DEPENDENT AT MOST TARGETS, with the responsible paralog context-specific
   and, in this tumour, UNKNOWN.** ⚠ **Corrected FORWARD, never in place**; `protocol-v5.md` is the current
   catalog and promotion is user-gated either way. ⭐ **It opens a design while closing the easy version:**
   a **paralog-sparing** p300/CBP agent could in principle lower fusion-driven output while preserving
   RA-target output — **`P-f`, new tonight, at 0.20**, `Theoretical` / **F5 Concept-only**, because **no
   paralog-selective agent exists and there is no bromodomain-mode × retinoid test at all.**

⭐ **A cross-connection to this lane's own data that nobody engineered.** PMID 38137472 also shows
**RIP140/`NRIP1` overexpression LOWERS RA-target expression** — and **Sim 40 found `NRIP1` at +5.3689 on
the CIC branch**, re-verified tonight and **label-robust** (+5.3689 → +5.2986). **So the branch this
phenotype may sit on carries a >5-log₂ elevation of a corepressor that the one confirming paper shows
suppresses retinoid output — a second reason a retinoid route may underperform on D1, mechanistically
SEPARATE from `CONFLICT-2`, which is about the coactivator.** `Mechanistic`, **0.45** that it transfers
(one paper, neuroblastoma, overexpression not endogenous level). ⚠ **`NRIP1`'s FUNCTION on this branch is
`UNEXAMINED`.**

⭐⭐ **The out-of-cycle risk was EXAMINED, not assumed — and there is an in-vivo IFOSFAMIDE datum.** The
risk: alkylator killing needs S-phase fork collision and Fanconi interstrand-crosslink repair, so an agent
driving cells out of cycle could **protect** them. For protection: PMIDs **31455775**, **17256134**,
**24416428**. Against: PMID **39518006** and ⭐⭐ **PMID 41463266 — the ONLY in-vivo ifosfamide datum
anywhere in this lane: romidepsin + IE gave SMALLER tumours than IE alone**, i.e. **chemo-SENSITISATION on
the exact alkylator axis this phenotype is defined by.** ⚠ **Bounds before anyone runs with it:
`Preclinical-Animal`, romidepsin is a class-I HDAC inhibitor and not a differentiation agent per se, the
model is not stated as CIC-branch, and it is ONE study. It does NOT license a combination claim and it is
not a sequencing statement for anybody.** ⭐ **And the useful shape the specialist proposes at 0.40: the
SIGN of an exit agent's effect on alkylator killing tracks the arrested cell's DNA-REPAIR AND CHECKPOINT
CAPACITY, not the DEPTH of arrest — which turns "does arrest protect?" from a yes/no into a measurable,
testable property.**

#### 4.4 PROTAC / ASO — the routed paper is weightless, and two specialists converged without talking

⚠⚠ **PMID 43260318 has NO INHIBITOR-ALONE ARM** (Control / CCl₄ / CCl₄+6k only), so **normal-tissue
tolerability was never measured**; the "EWSR1 inhibitor" is a **vendor catalogue compound** (MedChemExpress
HY-154979) with an **unverified target** and uncharacterised selectivity; EWSR1 is **raised** in fibrotic
liver, so an induced level is what was lowered. **Male C57BL/6, 6–8 wk, n = 6/group, CCl₄ i.p. 6 wk, 6k
10 mg/kg/day ORAL GAVAGE** — species and route stated because **stripping them is a documented defect class
here** (V2's ten instances). **0.85 that the paper moves the tolerability question by < 0.02.** ⭐ **The
Differentiation specialist reached the same verdict independently in its own §9.8 — two specialists, same
conclusion, no contact.**

**The concern is carried instead by mouse and human genetics**: PMIDs **17415412** (pre-B block, meiotic
failure, **radiation hypersensitivity**), **21030557** (HSC senescence), **25918410** (mitochondrial loss
via PGC-1α), **34100066** (male sterility), plus **gnomAD LOEUF 0.238 `EWSR1` / 0.127 `FUS` / 0.475
`TAF15`** — ⚠ **`[VERIFY]`, release NOT pinned.** Counter-weights carried honestly: **PMID 35921433**
(B-cell-specific deletion benign at baseline) and **PMIDs 35075293 / 40414239** (ION363 lowered wild-type
FUS in human CNS, tolerable short-term — ⚠ **intrathecal, n = 12, fatal disease, no haematology or
fertility read-out**). ⚠ **This is a claim about a MACHINERY CLASS, not about this tumour's driver: there
is no confirmed EWSR1 fusion here and none has been reported. FET dependence is `UNEXAMINED` for D4 and
`UNSUPPORTED` by one named query for D1.**

**Both preprints yield no concrete handle, said plainly.** `PPR1405907` (FUS RRM/RGG2 × U1 snRNA,
enhanced-sampling MD) targets **a region FET fusions do not retain**; `PPR1406001`'s **EGCG docking hit is
a FREQUENT-HITTER-class result supporting no EGCG claim** and was **kept out of the dietary track** — again
the same call, independently, from two specialists. Both `Theoretical`/`Mechanistic`, both flagged **NOT
PEER REVIEWED**, and the fusion-retention inferences are flagged as the specialists' own,
**`[no direct citation]`**.

#### 4.5 The alkylator axis — ⚠ NO V3 candidate earned `UNTOUCHED`, and the hazard is the headline

| Candidate | Call | |
|---|---|---|
| **CDK4/6 inhibition** | ⚠⚠ **BLUNT — HAZARD, 0.30. The hazard IS the headline** | Substrate loss is now **MEASURED** (E2F module **−0.80 to −1.65 log2** in 3 Ewing lines), 0.95 that the module falls. ⚠ The link from module fall to alkylator kill is **still inference**, and the documented blunting precedents are **anthracycline/taxane in TNBC, not alkylators** |
| **Retinoid / rexinoid** | ⚠ **HAZARD: BLUNT 0.30 / PROTECT 0.20 / no net effect 0.50** | **Reported as a hazard despite the modal outcome being "no net effect"** — a blunting lead is reported on its hazard, not on its mode |
| **p300/CBP inhibitor** | ⚠ **HAZARD, competing signs: 0.30 / 0.40 / 0.30** | ⭐ **Its own endpoint is arrest/senescence, so the concern attaches to the AGENT, not to the retinoid combination** |
| **Class-I HDAC inhibition** | **PROTECT (SENSITISE sub-case): 0.15 / 0.45 / 0.40** | The call **PMID 41463266 moved**. On **Ewing P1** evidence, `fusion-confirmed only`; ⚠ **the CIC branch is `UNEXAMINED`** |
| ***WEE1* inhibition** | **PROTECT by construction**, net **`UNEXAMINED`**, P(BLUNT) ≤ 0.08 | ⚠ Acts on the **bulk**, not the reservoir |
| **LSD1i · BAF · BETi + retinoid · fusion disruptors · vitamin D** | ⚠ **`UNEXAMINED`** | **A coverage state — kept strictly separate from `UNSUPPORTED`** |

#### 4.6 Live registry and regulatory checks by this lane

**`NCT06820957` TERMINATED, `whyStopped` "Drug supply issues", last update 2026-10-05 — confirming my date
correction INDEPENDENTLY**, which is how a perishable correction should be confirmed. **Tazemetostat's
withdrawal verified against the FEDERAL REGISTER API itself** (doc 2026-12367, 91 FR 37120–37121, published
2026-06-22, verbatim *"Approval is withdrawn as of June 22, 2026"*) — ⚠ **openFDA deliberately NOT used,
because it lags.** **`NCT06403436` (TT125-802) re-verified: COMPLETED, n = 45 actual.** Thirteen further
NCTs re-read without change. New to this lane: **`NCT04768972`** (ION363 phase 3, FUS-ALS),
**`NCT07862959`** (ION363 expanded access, AVAILABLE — ⚠ registry fact only), and **`NCT07695311`**, titled
"EWSR1 immunotherapy" but **an mRNA fusion-peptide vaccine requiring a confirmed breakpoint — it does NOT
target wild-type EWSR1** and is `fusion-confirmed only`.

⚠⚠ **What the differentiation-track registry reads have in common, and it is a coverage gap rather than a
null: ATRA trials in sarcoma exist but are in RMS (`NCT07355855`) or LMS (`NCT06528769`); the recruiting
inobrodib trial (`NCT04068597`) is HAEMATOLOGY ONLY; and `NCT04308330` is the only recruiting study here
that includes this tumour's family at all — and it is an HDACi, not a differentiation agent.** **The
p300/CBP feasibility band STAYS F3, with its reason changed from "results pending" to "36 dose/schedule
arms and enrols no sarcoma."**

#### 4.7 ⚠ Grounding is recorded as WEAK tonight, not as clean

`scripts/openmed_ner.py --team v3-lead` on Sim 58's 62-entity list: **exit 0, 131 rows, no score invented.**
⚠⚠ **But a weakness was found independently by two agents: a newline- or space-separated entity list
produces MERGED SPANS and mis-typings** — `NCCCDS1X1C1` yields a spurious `X1C1` → `Gene_or_gene_product`
0.518, `NCCCDS1X3C1` a `3C1` 0.422, `ETV5` is typed `Organism` at 0.392, and *tagtociclib* comes back
`GENE/PROTEIN` at 0.719. **Recorded as weak rather than as clean** — stated because the merged spans make
it tempting to read the scores as validation, **and grounding is neither fact-checking nor tiering.**
⚠ **`scripts/research_models.py` was NOT RUN by this lane either — a FOURTH consecutive night across the
project. Load-bearing abstracts were read directly from NCBI instead, which is the better source, but the
tool's non-use is now a standing pattern that deserves a decision rather than another note.**

#### 4.8 What this lane could NOT establish — and three things it names as NOT done

**Could not establish:** which `TE441T` label is right (**0.35 unchanged**; ATCC/DSMZ unqueried by the lane
— I tried and failed, §11); **whether Sim 28's `TE441T`-ONLY GDSC2 figures should be retracted, relabelled
or left** — ⚠⚠ **wholly label-contingent by construction, no sensitivity pass can rescue them because
"without" is the empty set, and this needs a DECISION rather than a computation**; **`RB1` status, for a
THIRD night from a third direction, still owned by NOBODY**; the confound's **magnitude**; **p16
FUNCTION**; **protein-level anything** — *"every number in this summary is transcript, chromatin or copy
number"*; **EMA status for tazemetostat** (surface returned an error page, so *"no EU marketing
authorisation has ever existed"* is carried `[VERIFY]`); the **gnomAD release pin**; **V1's and V4's
CIC-branch passes**, which are `UNEXAMINED` and **not infeasible** — ⭐⭐ **V4's needs NO RECOMPUTE AT ALL,
because `sim43_per_gene.csv` already carries a literal `cic_values` column and `sim46_per_gene.csv` a
`line_cic_values` column, both committed: it is arithmetic on a CSV, not a simulation** — *"ownership, not
difficulty, is why they are open"*; and **whether a cleaner dietary read exists at all** — the dietary
track is **empty tonight**, which is a statement about what four specialists advanced and **`UNEXAMINED`,
not `UNSUPPORTED`.**

⭐ **And an honesty item worth copying: the lane states that the every-PMID-verified-live standard is met
by its specialists for the PMIDs they introduced, but NOT by its summary as a whole**, because it
reproduced PMIDs from its own earlier nights. **It says so rather than implying otherwise** — which is
exactly what the still-running citation-spine audit is for.

**Named as NOT done:** `RB1` (budget went to priorities 1 and 2; *"I did not record an expectation as an
examination"*); **`findings-ranking.md`'s MCL1 feasibility cell still needs a human** — unmet from nights
17, 18, 19, 20 **and 21**, and **night 22 did not invent a band either**; and **`IB120` against ATCC and
DSMZ**, where the instruction stands: say ***"not in these three resources"***, never *"not a real line"*.

#### 4.9 ⭐⭐ LANDED AFTER WRAP-CHECK — the Era-B citation audit, and THREE of the four late arrivals correct this lane

**The lane completed. All four specialists landed plus the citation audit; the summary is final at 1,434
lines.** Four things arrived after §4.1–§4.8 were written, **and three of them are corrections to V3
itself.** ⚠ **Read §4.1–§4.8 as written BEFORE these; nothing above was retro-edited.**

**(a) ⭐⭐ V3's citation spine is audited — the last of the four vectors, and it is the strongest form of
that finding anyone here has produced, because EVERY identifier was fetched.** **175 PMIDs fetched live via
`pubmed_fetch.py` — all 175 resolve. 98 NCT records via ClinicalTrials.gov v2 — all 98 resolve, and all 120
status-bearing citations match live status with `whyStopped` strings VERBATIM. 9 PMCIDs + 5 DOIs
cross-checked, 0 defective. ZERO FABRICATED IDENTIFIERS.** No `Retracted Publication` and no `Expression of
Concern` — the one flagged record (PMID 33049208) is a **Published Erratum that V3's files already handle
correctly**. **Six defects: class 1 = 0 · class 2 = 1 clear + 4 mild · class 3 = 0 · class 4 = 0 ·
class 5 = 1 + 1.**

⚠⚠ **The clear defect is LOAD-BEARING and must be acted on: PMID 24416428's "C646 abolishes ATRA-induced
melphalan resistance" WAS NEVER TESTED.** C646 appears only in the Ape/Ref-1 expression experiment
(Fig 6D); **the melphalan arms (Fig 7) use ATRA alone.** **It is one of THREE credits behind a 0.25 HAZARD
confidence, so that figure must be RE-DERIVED ON TWO.** **Recorded, not corrected in place** (ADR-0025 §1).

⚠⚠ **And the audit's most important finding is about the LEAD'S OWN ROLE, which is why it belongs in a
handoff rather than only in a lane file.** In **both** defect `D5` (PMID 42810684 — species *"mouse ES
cells"* dropped) and `D6` (PMID 17256134 — **phenylbutyrate + 13-cis-RA TOGETHER**, prostate/colon lines,
**PACLITAXEL or DOXORUBICIN, not an alkylator**), **THE SPECIALIST FILE WAS RIGHT AND THE LANE SUMMARY
STRIPPED THE QUALIFIER.** ⭐⭐ **The defect is introduced AT RECONCILIATION, not at research — and it is
precisely the class a grep cannot find.** **This is the same class V2 independently found at ten instances
("correct identifier stripped of species/route/endpoint") and it now has a named MECHANISM: reconciliation
is where it enters.** ⚠ **Note for anyone tempted to relax: ~165 of the 175 were checked at title/abstract
level only, and the one clear defect was found precisely BY READING FULL TEXT. The remainder is unchecked
at depth, not cleared.** Mitigation applied by the lane: its §11 item 11 names exactly which PMIDs in the
file were **carried** rather than re-fetched.

**(b) ⚠⚠ The lane's own 36-arm framing was PARTLY WRONG and its specialist corrected it.** The registry
shows **36 REPORTING GROUPS against 8 REGISTERED ARMS** — dose escalation alone produces many groups. **What
escalation does NOT explain is the schedule mix and the "Modified Formulation"; and all the larger cohorts
(Parts B1, E1, E2) use ONE schedule, 4-on/3-off BD.** **The "searching hard for a window" reading survives
WEAKENED.** Outlook: haematology expanding (`NCT07772024`, `NCT07096778`, `NCT04068597`) while the
solid-tumour study **completed with no registered successor** → **0.25** that a sarcoma route opens within a
year. **`NCT04575766` (FT-7051) is TERMINATED, "Sponsor Decision"** (mechanism class `[VERIFY]`).

⚠⚠ **A bookkeeping defect that needs a human with authority over three files: the p300/CBP feasibility band
is recorded as F3 (`protocol-v5.md` §7), F2 (`translational-feasibility-layer.md`) and F4
(`leads-register.md` + night 20).** **F2 is a MOLECULE-level band for MYELOMA. F4 MISUSES THE SCALE — the
layer defines F4 as halted/withdrawn and the programme is in PHASE 3.** **The lane adopts F3 (0.70) and the
substantive fact is unchanged under all three**, but **three files disagreeing is a defect whoever is
right.**

**(c) ⭐ The spike-in question is ANSWERED, and the answer is split by disease: YES for Ewing, NONE FOUND
for CIC-DUX4, DSRCT or BCOR-altered.** Cleanest instance **`GSE268941`** (TTC-466 EWS::ERG knockdown,
*E. coli* spike-in, DESeq2 median-ratio). ⚠ `GSE144651`/`GSE144688` declare spike-in **without the
species** `[VERIFY]`; `GSE302426`'s evidence is **file names only** `[VERIFY]`; `GSE243171` aligns to dm6,
which is **not** spike-in normalisation; `GSE165783` used spike-in for everything **except** H3K27ac.
⭐⭐ **And the `GSE248040` paper (PMID 38275898) has ZERO spike-in mentions in full text — independently
confirming Sim 55's method finding and RETIRING night 20 §8 item 4 for a SECOND reason.** (The same full
text also has zero BRD4/EZH2/CDK4 mentions.) **Searched:** GEO (6 queries, 137 series, sample-level
metadata for 135), ENCODE (A673 and SK-N-MC `spikeins_used` **EMPTY**), ArrayExpress/BioStudies (13 terms,
26 records, none a histone ChIP in this family). **Next unsearched:** remaining CIC/DSRCT methods text, then
bioRxiv/medRxiv, then SRA/BioSample attributes and `RAW.tar` READMEs, then ChIP-Atlas/Cistrome.
⚠⚠ **The Ewing contrasts are a P1 CALIBRATION PROXY for the normalisation offset, NOT CIC-DUX4 data**, and
the lane **quotes no Sim 55 class-I number anywhere.**

**(d) ⚠⚠ One more alkylator datum — and a correction to a standing call in `findings-ranking.md` that the
lane proposes against its own brief.** **PMID 33089597: EPZ011989 + cyclophosphamide in six rhabdoid
xenografts, NO antagonism.** ⚠ **Transfer 0.30, and the reason is the useful part: rhabdoid is
EZH2-DEPENDENT and round-cell lines are NOT, so the one disease tested is the one where the drug works for
a reason that does not apply here.** ⚠⚠ **The specialist's verdict, which the lead adopts and which
contradicts the brief I gave it: *"weaker than briefed — `UNTOUCHED` was a COVERAGE STATE rather than an
evidenced absence for any drug class."* So `findings-ranking.md`'s "V3's epigenetic track → `UNTOUCHED`,
with one `PROTECT` exception" OVERSTATES what was ever measured, and is CORRECTED FORWARD below (row
X-46).** ⭐ **A hazard not previously named: p300/CBP inhibition as a HAZARD-CANDIDATE (0.30) via DELIVERED
DOSE — myelosuppression overlap with the VDC/IE backbone, NOT a cell-autonomous mechanism. The specialist
flags V2 as the right lane for the haematologic question and V3 has NOT claimed it.** ⚠ **That routing is
correct and night 23 should honour it: it is a V2 question arriving through V3.**

⭐ **And a defect the lane fixed rather than shipped:** a stray `</content>` tag leaked into its summary's
tail from a `Write` call and was removed — **recorded because a malformed tail silently breaks a downstream
parse.**

#### 4.10 The lane's own verdict

**Nine proposed register rows, SIX of them proposing credit for NO night and FOUR of those against the
lane's own interest** (`L-V3-TE441T-SENSITIVITY`, `L-V3-CICBRANCH-REPRODUCED`, `L-D1-RETINOID-ANTAGONISM`,
`L-V3-CDKN2A-PERTUMOUR`). Eleven ranking rows, **alkylator axis on every one**, **the two methodology rows
placed LAST by the lane itself** (ADR-0009). **Four forward hypotheses** (`[FH-N22.1]`–`[FH-N22.4]`).
**`BREAKTHROUGH CANDIDATES: none`** — and the reasons cut against its own work: the strongest result is
**provenance**, the one clean new biological finding is a **negative result**, the reassuring headline is an
**estimator fact**, **two results disconfirm its own prior work**, it **moved its own taxonomy 0.70 → 0.35**
on an inconvenient result from the other lane, the **V3 → V4 bridge got WORSE** (Sim 55's
`CD274`-over-`HLA-B` means the bridge's *warning* half is better evidenced than its *premise*),
`CONFLICT-2` **survives** so V3's two most-developed sub-tracks **still antagonise each other on live
targets**, and **the lane mis-specified pre-registered criteria on the third consecutive night.**
Its closing line: ***"Nothing here should reach the owner."***

### 5. ⚠⚠ SIX DEFECTS OF THIS ORCHESTRATOR'S OWN, recorded not hidden (ADR-0025 §1)

**Two of them put a wrong number or a wrong framing into another agent's work, which is the class that
matters.**

#### 5.1 ⚠⚠ I propagated the superseded driver posterior into my own sim — and a lane caught it

**I wrote *"live on only ~0.36 of the posterior (D1+D2)"* in Sim 59's `RESULTS.md`, in the evidence refresh,
in handoff §2 and in ranking row X-2.** **The current figure is ~0.42** — `CASE-BASELINE.md` §3 gives
**D1 0.311 + D2 0.105 = 0.416**, and **~0.36 is Sim 10's SUPERSEDED sum.**

⚠ **I did not invent it: I inherited it from `CLAUDE.md` §1, which carried `~0.36`, as did
`findings-ranking.md`'s Era-B header and `CASE-BASELINE.md` §1(b) itself.** ⭐ **But inheriting a wrong number
from a normative file is exactly how a wrong number survives, and "the instruction file said so" is not a
defence when §3 of the same baseline contradicts it two sections away.** **Found by the V2 lane. All four of
my uses and all three live files are corrected** (§2b.3).

#### 5.2 ⚠⚠ I relayed a summary statistic without asking for its per-contrast spread — and V2 built on it

**I carried V3's *"the *WEE1* rise travels with a p21 arrest signature"* to V2 with its 4-of-4 panel margin of
+1.48 and its four `CDKN1A` values. I did not ask whether the coupling held contrast-by-contrast. It does
not** — in `CDS1_KDQ`, **p21 FALLS (−0.056) while *WEE1* RISES +0.894**, and the p21-high doxorubicin arm
also *lowers* *WEE1*.

⚠⚠ **V2 reproduced the claim on my relay and counted it as its OWN fourth defect. It is at least as much
mine: I am the relay, and a relay that passes on an aggregate without its spread has added a defect rather
than carried a finding.** ⭐ **Both lanes corrected it forward rather than in place, and V3 volunteered the
correction against its own earlier message.** **The rule for the next orchestrator: when relaying an
aggregate statistic between lanes, ask for the per-unit spread before passing it on, or label it explicitly
as an aggregate whose spread has not been seen.**

#### 5.3 My Sim 59 index row rendered 7 cells against a 5-column header

**Unescaped absolute-value pipes — `|Cliff δ|` — which markdown reads as cell separators.** ⚠ **This is the
EXACT defect class night 21's `model: sonnet` bookkeeping helper caught on the Sim 56 row**, reproduced by
the orchestrator who recorded that catch. ⭐ **Caught by a cell-count validator I ran over all three
bookkeeping files rather than by eye** — and the validator is now the thing I hand to the bookkeeping helper,
because eyes demonstrably do not catch it.

#### 5.4 My Sim 59 script's inline gloss mis-stated the cadherin types

**`run_sim59.py`'s comments describe the moving cadherins as a *"type-II/neural"* pattern.** ⚠ **Wrong, and
the platform file says so**: `GPL17811_table.txt` annotates **CDH1, CDH2, CDH3 and CDH4 as *type 1*** and
**CDH11 as *type 2***, and the motivating abstract independently calls CDH4 *"a type I cadherin."* **The
pattern is not a cadherin-type pattern at all.** ⭐ **Recorded in `RESULTS.md` §5 A3 rather than edited away;
the script's NUMBERS are unaffected — only its gloss was wrong.**

#### 5.5 I routed a paper to a lane on its TITLE and had to downgrade the routing after reading the abstract

**I sent the YAP1::KMT2A case report to V2 as *"a fusion-defined sarcoma outside the FET/CIC families…
relevant to how a fusion-negative round-cell case is classified."*** ⚠ **On reading the abstract it is a
SPINDLE-cell, CD34-diffuse-strong, MUC4-negative, Ki-67 ≈ 5%, 2 cm, locally-resected, no-adjuvant,
NED-at-12-months tumour — NOT a round-cell entity at all.** **Downgraded to a note in the same night by the
orchestrator who routed it** (§1). ⭐ **I had told V2 it was "a cheap read at most", which limited the damage,
but the honest lesson is that a routing decision made before reading the abstract is a guess wearing a
routing's clothes.**

#### 5.6 ⚠ My dispatch brief told the V3 LANE its sim number and said nothing about its SPECIALISTS

**V3's Synthetic Lethality specialist created `sims/61-arrest-confound-separability/` having never been given
a number, because the V3 lead omitted numbering from all four specialist briefs.** ⭐ **The lead reported that
as its own defect and did not blame the specialist** — and it is right that the omission was its own. ⚠ **But
my brief is where that instruction should have originated: I assigned 58 to the lane and never said what a
specialist may or may not claim.** **The rule, now in `sims/00-INDEX.md`: a specialist given a research
question that can turn into a simulation must be told its sim number, or told that it may not claim one.**
**Sim 60 is recorded as an UNINTENDED gap behind an unverified collision-guess; 61 stands and was not
renumbered** (§4).

### 6. ⭐ The guild — three questions, three answers, and a return leg that arrived the same night

**The channel, again, and night 21 §6 did not prevent it.** V2 opened the night by trying to reach V3 with
`orca orchestration send` addressed to `run:run_2a616878d4e2`. **That channel has no handle for a sibling
lane** — both lanes are subagents inside this orchestrator's session, so an orca send reaches the
orchestrator's *coordinator*, not V3. V2's first attempt landed as a passive task note; its second, typed
`question`, reached me. The coordinator then ruled, verbatim, that it *"cannot relay this … the relay named
in night 21 section 6 is yours to perform"*, and that a non-answer must be recorded as **"no reply
received", never as agreement**. I performed the relay with `SendMessage` against V3's agent id.

⚠ **Night 21 §6 established exactly this and it still cost two sends.** The reason is structural, not
careless: **a lane cannot learn a channel rule from a handoff section it has no reason to read before it
needs the channel.** V2 read the mandate and the baseline, not night 21 §6. **The fix belongs in the
brief, which is mine: from night 23, every lane brief states in one line that the orchestrator is the only
relay and that `orca orchestration send` does not reach a sibling lane.** I did not state it tonight.

**All three questions were delivered and all three were answered.** The verbatim questions are V2's
summary §1; V3's answers are its §3.1.

| # | V2 asked | V3 answered | What the answer did |
|---|---|---|---|
| **1** | Which gene set and which estimator is behind any "DNA repair" / "E2F-G2M" number in V3's night-20 *WEE1* work? | ⭐ **Not a Hallmark set score at all** — a per-gene margin against a 20-gene replication panel on V1's `K-54-C2` estimator, pre-registered before the genes were opened, on `GSE248116`'s four fusion-knockdown contrasts | ⭐⭐ **The most valuable relay of the night, and it is a NEGATIVE result.** It told V2 its Sim 57 finding **does not apply to V3's number directly**, which is what V2 would otherwise have claimed. A relay that stops a claim is worth as much as one that starts one |
| **2** | Is the p21 / `CDKN1A` rise **protein** or **transcript**? | **Transcript** | It **cut against V2's own design**: a transcript p21 read is exactly what a 6-gene transcript arrest panel is comparable to, which makes V2's panel instability the binding problem rather than a level mismatch. V2 reported that against itself |
| **3** | If V3 touches HDACi tonight: two drug codes at 1.5 µM for 24 h in **one** osteosarcoma line is the **entire** empirical basis, and the source's own E2F-adjusted estimate spans zero (−0.253, −0.516 to +0.010) — it must not enter a V3 ranking as a repair finding | **Accepted.** V3 will not open `GSE218036` and carries the THYMIC-metadata note wherever the record is quoted | Held. ⚠ Per the coordinator's ruling this item is **`UNEXAMINED` on the ifosfamide axis — not `UNTOUCHED` and not `UNSUPPORTED`.** Those three states stay distinct in the ranking |

**The return leg, and it is the part worth keeping.** V2's methods claim — *no transcript-level E2F
adjustment can separate direct regulation from arrest, because both run through the same cis-element* —
was **confirmed downstream the same night, on another lane's estimator**: V3's Sim 61 convicted its own
E2F-module subtraction as *"a transcript-level E2F adjustment in disguise"*, and its negative-control
failure is the **predicted** behaviour of that estimator class. Two lanes, two estimators, one conclusion,
reached independently and then joined by relay. That is what the guild is for. Ranked at `X-24`.

⚠ **One relay carried a defect, and it was mine** (§5.2): I passed V3's p21 **panel margin** to V2 without
its per-contrast spread. The margin is 4-of-4; the contrasts are not (`CDS1_KDQ`: p21 **−0.056** while
*WEE1* **+0.894**). **V3 then corrected its own relay forward in its §3.4 and V2 left its §3.1 as written**
— the correct handling: a lane summary is a dated artifact, so it is corrected forward and not in place
(ADR-0039's logic applied to a lane summary rather than a catalog version). V2 counted its uncritical
reproduction as its own fourth defect; it is at least as much mine.

⭐ **A disagreement is recorded UNMERGED, at V3's own request, and I did not reconcile it away.** V3
revised its three-way-split confidence **0.70 → 0.35** after V2's membership-vs-regulation taxonomy, and
**retains 0.60** on the narrower point that `K-54-D1` is an **absence**, not a presence. The lead
reconciles; it does not homogenise. Joint state: **two presences sharing one regulatory route, plus one
absence.**

### 7. K1 — unresolved for a TWENTY-FIRST consecutive night

**Immune-infiltrate data on the index phenotype does not exist.** Restated per the standing instruction,
**not re-investigated**, and it accrues **no** independence credit.

Nothing in tonight's scan touches it. The only immune/interferon item, the chordoma paper
(PMID **43259364**), is **a different entity with zero CIC/DUX4/round-cell content**, and its own abstract
calls the result inconclusive — **explicitly not a `K1` answer**. Sim 59 is a **surface antigen**, which
says nothing about infiltrate. **PMID 41813675 remains an Ewing cohort and remains not a `K1` answer;
`PRIDE PXD050234` is still identified and NOT downloaded, a fourth night.** **Say it again on night 23.**

### 8. Decisions this lane took without asking, with the alternative named

1. **I ran Sim 59 before dispatching either lane.** Alternative: dispatch first and check CDH4 later, or
   hand the check to a lane. Taken because the brief said *"do that check before any simulation, not
   after"*, and because a cheap check that can retire a route is worth more before the expensive work than
   after it. Cost: one grep and one reuse of Sim 56's validated data.
2. **I corrected `~0.36` → `~0.42` in three LIVE files in place** (`CASE-BASELINE.md` §1(b), `CLAUDE.md`
   §1, the `findings-ranking.md` Era-B header), priors preserved inline. Alternative: correct forward only.
   Taken because ADR-0039 corrects a **retained version** forward and a **live normative file** in place —
   a normative file that is wrong stays wrong for every future night until it is fixed where it is read.
3. **I corrected `host-biology-modifier-layer.md` line 113 in place** rather than forward, for the same
   reason: it is a live layer carrying a `SCOPE.md` §4 violation, and a violation must not survive the
   night that found it.
4. **I minted ADR-0040 myself rather than asking a lane to propose it.** Alternative: let V2 propose it,
   since V2 found the sharpest instance. Taken because both lanes were already mid-run and would otherwise
   have been audited against a rule that did not yet exist; V2 then self-audited against it in its §8.1 and
   **proposed no ADR of its own**, which is the outcome I wanted.
5. **I took the LATER of two disagreeing confidences** (0.85 over 0.80) in V2's own handover and recorded
   the disagreement inline. Alternative: paste what the findings row said. Taken because the register row
   and §5 both carry the revised figure and §3.3 gives the reason for the revision.
6. **I stopped the IB120 provenance hunt at four curl attempts** and recorded a **FAILURE REPORT, not a
   nil** (ADR-0026). One past my own stop rule; recorded as such.
7. **I did not renumber Sim 61.** Alternative: renumber it to 60 and close the gap. Taken because a
   renumber would break the sim's own `MANIFEST.md` and the cross-references already written into two
   summaries, and because **a recorded gap is more honest than a tidy sequence.**

### 10. ⚠ Do NOT do these

1. **Do NOT report D1 as leading, and do NOT use `~0.36`.** D1 **0.311** ≈ D4 **0.306**, overlapping 90%
   CIs; D1+D2 = **0.416 ≈ ~0.42**. `~0.36` is Sim 10's superseded sum and it was live in `CLAUDE.md` §1
   and `CASE-BASELINE.md` §1(b) until tonight. **If you see `~0.36` anywhere outside a dated Era-A artifact
   or a past `## Night N` section, it is a defect — correct it forward, or in place if the file is live.**
2. **Do NOT cite tazemetostat as approved.** NDA 211723, all three indications, **withdrawn effective
   2026-06-22**; openFDA lags the Federal Register. **Do NOT cite regional hyperthermia without its
   setting** (positive in localized neoadjuvant STS, **negative** in advanced pretreated). **Do NOT call
   CDK4 driver-robust** — it is unmeasured on the CIC branch.
3. **Do NOT treat `NCT06820957` as open.** **TERMINATED**, reason *"Drug supply issues"*, n = 2. The
   catalog already says so in four places — **verified tonight by grep, without spending a trial query.**
4. **Do NOT reach a running lane with a fresh `Agent` call, and do NOT try `orca orchestration send` to
   reach a sibling lane.** The orca channel has **no handle** for a subagent inside the orchestrator's
   session; it reaches the coordinator instead. **The orchestrator is the only relay.** State this in the
   brief (§6) — night 21 §6 stating it in the handoff was not enough.
5. **Do NOT record a non-answer as agreement.** A lane that does not reply is **"no reply received"**.
6. **Do NOT collapse `UNEXAMINED`, `UNTOUCHED` and `UNSUPPORTED`.** They are three states and a reader must
   be able to tell a claim we disproved from one we never looked at. The handed HDACi × doxorubicin item is
   **`UNEXAMINED` on the ifosfamide axis** — per the coordinator's explicit ruling tonight.
7. **Do NOT let the E2F-adjusted estimate (−0.253, −0.516 to +0.010) enter any ranking as a repair
   finding, in either lane.** Coordinator's ruling, and V2's §2.3 independently reaches the same place:
   **no transcript-level E2F adjustment can separate direct regulation from arrest**, so the adjustment was
   **structurally incapable**, not merely unsuccessful.
8. **Do NOT quote `GSE218036` without the THYMIC-metadata note.** `!Sample_extract_protocol_ch1` says
   *"Total RNA was isolated from each THYMIC sample"* on multiple samples of a **143B osteosarcoma**
   experiment. Series-wide submission copy-paste; the matrix stays usable; the note travels with it.
   **Recorded and not fixed is the right handling — do not "fix" it.**
9. **Do NOT harden `PXD101` → belinostat or `PCI-24781` → abexinostat.** GEO carries the **codes only**.
   The mapping stays **`[VERIFY]`** until read from a source that states it.
10. **Do NOT re-cut a bar after seeing the data** (ADR-0034), and **do NOT write a bare existence
    criterion** (ADR-0040). State a **magnitude** and the **confounder it must survive**, with the verdict
    the non-firing case pre-commits you to. **Grep `sims/*/*_per_gene.csv` for a gene before pre-registering
    a criterion about it** — tonight that corollary was not run and would have caught three genes.
11. **Do NOT treat a CRISPR number as a CIC-branch number.** `n` = **0 CRISPR** on that branch (ADR-0031);
    the branch is **3 lines / 2 patients** (ADR-0033); the DepMap round-cell set is **24 Ewing + 3 CIC-DUX4
    pooled** and unsplit it is an **Ewing/P1** claim (ADR-0029).
12. **Do NOT write into `.claude/`.** No permission grant and no permission mode covers it unattended
    (ADR-0036, probed 2026-12-29). Agent behaviour lives in `agent-mandates/`; a stub-frontmatter or skill
    change is **staged** under `handoff/pending-claude-dir-*/` with a `cp` list. One is staged tonight.
    ✅ **Updated later the same day (daytime 2027-01-01):** skill *content* no longer stages at all — it lives in `skill-mandates/<name>.md`
    and is edited directly (ADR-0041). Only a **frontmatter** change still stages, and the only staging
    directory that still exists is `handoff/pending-claude-dir-stubs-skills/`.
13. **Do NOT relay an aggregate without its spread.** Tonight's own defect (§5.2): a 4-of-4 panel margin
    concealed a contrast where p21 **fell** while *WEE1* rose. **A relay that drops the spread has added a
    defect, not carried a finding.**
14. **Do NOT approve or merge this night's pull request.** Branch `AmmarArnt/nightly-research-n22`; `main`
    is ruleset-protected and a direct push is rejected by design.
15. **Do NOT renumber Sim 61 to close the Sim 60 gap.** The gap is recorded as **UNINTENDED** with its
    cause in `sims/00-INDEX.md`; a renumber would break that sim's own manifest and two summaries'
    cross-references.

### 11. Verification and tooling record (2027-01-01, night 22)

⚠ **This section is written incrementally and the V3 portion is appended when that lane lands. Anything
below is already verified.**

**Every perishable status was verified live tonight; none was carried across sessions.**

**By the orchestrator:** **six PMIDs resolved live and every one carries an abstract, zero flagged** —
`scripts/pubmed_fetch.py --query "<pmid>[uid]" --summary` on **43262301, 43259364, 43260318, 43261708,
43260256, 43261166** (`pmc: null` on the first four — abstract-only, and the briefs say so). **CDH4's
Entrez id was read out of `GPL17811_table.txt` itself** (`1002_at 1002 cadherin 4, type 1, R-cadherin
(retinal)`), **not assumed**. **`NCT06820957` resolved by repository grep** — four catalog locations, all
already correct, **no trial query spent**. ⚠ **Two retained V3 files carry `2026-10-02` against a live
`2026-10-05`; corrected FORWARD per ADR-0039, never in place.**

⚠⚠ **One verification FAILED and is recorded as a FAILURE REPORT, not a nil (ADR-0026): IB120's cell-line
provenance.** Four curl attempts, none settled anything. DSMZ Solr returned **HTTP 200 / 51,713 B with ZERO
occurrences of "IB120"** while reporting *"456 results"* — **the catalogue default; the query term was
never applied.** ATCC returned **HTTP 200 / 343,922 B of a Coveo JavaScript shell** — its `#q=` is a
**fragment that never reaches the server**. Two guessed DSMZ detail URLs returned **404** (DSMZ accessions
are numeric `ACC-###`). ⚠ **A 200 with a plausible result count is not an answer. Nothing about IB120 was
learned, and nothing may be reported as learned.** I stopped at four attempts — **one past my own stop
rule**, recorded as such.

**Sims: 57 (V2), 58 + 61 (V3), 59 (orchestrator).** ⚠ **Sim 60 is an UNINTENDED gap**, cause recorded.
**Real data throughout.** Sim 59 reused `GSE60740` / `GPL17811` with **both sha256 values MATCHING on a
fourth independent recomputation from the bytes on disk** — and its adequacy gate `K-59-G0` **passed 4 of
4** (checksums, groups 14 + 7, anchors `PRAME 10.6523` and `MAGEA4 2.6505` **exact to 4 dp**, floor 2.1647
vs 2.1546 inside ±0.10, probe `1002_at` present). **Estimator, thresholds, detection floor and pseudocount
declared in each script before its run (ADR-0030); every adequacy gate evaluated FIRST (ADR-0034).**

⭐⭐ **A failing bar was honoured rather than re-cut for a FOURTH consecutive night (V2: 12,402 genes above
the FPKM floor against a declared 15,000 — `NO CLAIM` on Arms C and D) and a FIFTH (V3's `K-61-W1` left
INDETERMINATE).** ⭐ **And `K-57-B1` is the night's cleanest demonstration of why ADR-0040 exists: its
magnitude bar was CLEARED (concordance 0.2617) but its POSITIVE CONTROL FAILED (`G2M_CHECKPOINT` 0.4091
against a 0.65 bar), so the confounder was not survived and the claim is WITHHELD.** V2's own sentence:
*"Had I written an existence bar, I would have reported a false finding tonight."*

**Grounding:** Sim 59 **exit 0, 43 rows**, after `scripts/openmed_ner.py --check` reported **Hub ok (HTTP
200), 9 models cached**. **No score was invented anywhere.**

**Registers:** both lanes handed over **ready-to-paste** `PROPOSED …` blocks and **edited none of those
files themselves**. A **`model: sonnet`** helper applied V2's rows against a cell-count validator and
**FLAGGED six things rather than pasting silently — the FOURTH CONSECUTIVE NIGHT a mechanical helper has
caught a reasoning agent's error**: a lane disagreeing with itself on a confidence (0.80 vs 0.85 — the
later figure taken, disagreement recorded), a methods row placed above a real-data row (moved, ADR-0009), a
6-cell row under a 5-column header, a now-stale internal cross-reference, the lane's night-credit note
having no column to live in, and **sims 58 and 61 having directories but no index rows**. ⚠⚠ **And the
orchestrator's OWN Sim 59 index row rendered 7 cells against a 5-column header — unescaped absolute-value
pipes, the EXACT defect class night 21's helper caught, reproduced by the orchestrator who wrote that
catch into the handoff.** Caught by a validator, **not by eye**. All three files now validate at **zero
cell-count mismatches**.

**Nothing was promoted.** No lead reached three independent high-confidence nights; `protocol-v5.md` was
not superseded. **`L-W1-K3` remains the only `OWNER-READY` row, was not re-run, and is unchanged — still a
negative result and a design constraint.**

#### 11a. The V3 lane's half of the verification record

**Read live by V3:** **PMID 43260318** resolved from NCBI and **read in full through the publisher page**.
**Tazemetostat's withdrawal verified against the FEDERAL REGISTER API ITSELF** — doc 2026-12367, 91 FR
37120–37121, published 2026-06-22, verbatim *"Approval is withdrawn as of June 22, 2026"* — ⚠ **openFDA
deliberately NOT used because it lags.** **`NCT06403436` re-verified (COMPLETED, n = 45 actual).** Thirteen
NCTs re-read without change, including **`NCT05252416` (TERMINATED, `whyStopped` null, NO R-class
assigned)**; three new to the lane. **PMID 38137472 and PMID 39267787 full text read this session.**
⚠ **EMA NOT re-verified** — its surface returned an error page, so *"no EU marketing authorisation has ever
existed"* is carried **`[VERIFY]`**. ⚠ **The gnomAD release behind the FET LOEUF values is NOT pinned** →
`[VERIFY]`; **exact EWSR1 breakpoints NOT fetched** → `[VERIFY]`.

⚠⚠ **A named search that is INCOMPLETE and says so**: the Differentiation specialist's full-text scan ran
PubMed q1a–q1d and q2a–q2i (**503 unique records, 262 co-mentioning p300/CBP and a retinoid**) plus Europe
PMC E1–E4 and a full-text proximity scan of 347 open-access candidates — **but 64 of 347 Europe PMC fetches
failed with HTTP 500, so ~18% of candidates were NOT scanned.** **Not found: no p300/CBP inhibitor ×
retinoid test in ANY sarcoma, round-cell or CIC model**, and none with a bromodomain-mode or
paralog-selective agent. **Non-open-access full text, patents and conference abstracts were not searched.**
**That is how a nil should read** (ADR-0026).

⚠ **One more honest nil, of a different kind: the CDKN2A/B GIST preprint was REFUSED by its host and was
therefore NOT used** — recorded rather than worked around.

### 9. For night 23 — in priority order

⚠ **Lane selection is forced, and the record above is what makes it checkable.** Last pass by vector:
**V1 = night 20** · V4 = 21 · mRNA = 21 · **V2 = 22** · **V3 = 22**. **V1 is the stalest and will be at
THREE nights' wait, which is the bound — so V1 is MANDATORY on night 23 and is not a draw.** The second
slot is a **tie between V4 and `mrna-vaccine-research`, both last run on night 21 — break it at random.**

1. ⭐⭐ **V4's with-and-without-`TE441T` pass, which needs NO RECOMPUTE AT ALL.** `sim43_per_gene.csv`
   already carries a literal `cic_values` column and `sim46_per_gene.csv` a `line_cic_values` column, **both
   committed.** **It is arithmetic on a CSV, not a simulation** — the cheapest open item in the repository,
   and V3 declined to run it only because it is another vector's headline. **V1's is nearly as cheap**: the
   same two DepMap files are on disk and both sha256 were verified tonight. ⚠ **Both are `UNEXAMINED`, not
   infeasible: ownership, not difficulty, is why they are open.**
2. ⚠⚠ **The Sim 28 DECISION — and it is a decision, not a computation.** Sim 28's `TE441T`-ONLY GDSC2
   drug-response figures are **wholly label-contingent by construction**: "without `TE441T`" is **the empty
   set**, so **no sensitivity pass can ever rescue them.** Retract, relabel or leave? **V3 names this the
   sharpest unaddressed consequence of the label conflict in the repository, and it is V3's own row.**
3. ⚠⚠ **Assign `RB1` to a vector.** Surfaced for a **THIRD** night from a **third** direction (night 21
   §4.2, night 20 §8 item 12, and tonight's CDK4/6i hazard row). **The hazard and the interferon-bridge
   benefit share ONE `RB1` gate and there is no configuration yielding the bridge without the hazard.**
   It is a `biomarker-voi-stratification.md` item and **it belongs to nobody, which is why three nights have
   passed.** ⚠ Tonight surfaced that **`RB1` TRANSCRIPT values already exist on disk** (tissue Δ −1.0023,
   Sim 49) while **functional/protein status remains genuinely unmeasured** — do not conflate them.
4. **Put the relay rule in the LANE BRIEF, not only in the handoff.** One line: *the orchestrator is the
   only relay; `orca orchestration send` does not reach a sibling lane; a non-answer is "no reply
   received".* **Night 21 §6 stated it in the handoff and night 22 still cost two failed sends** (§6).
   **Also tell every specialist its sim number, or that it may not claim one** (§5.6 / the Sim 60 gap).
5. **The next unsearched source for a CIC-branch arrest arm is NAMED: LINCS L1000 `sig_info`/`cell_info`
   (`GSE92742`)**, then `GSE165729`, then the `GSE248040` bigWigs at the *WEE1* locus. **Seen but NOT
   opened: `GSE165729`, `GSE220114`, `GSE302748`.** ⚠ **Only the SIGN of the arrest confound is separable;
   V2's Sim 57 and V3's Sim 61 jointly imply the MAGNITUDE is structurally unidentifiable from
   transcript-level data, so a third transcript-level attempt is NOT the right next move** — an adequate
   CIC-branch arrest arm, or a protein/cell-cycle readout, is.
6. ✅ **BOTH V3 deliverables LANDED before wrap and are in §4.9 — this item is CLOSED, not carried.** The
   Epigenetic Therapy specialist reconciled (and corrected the lane's own 36-arm framing) and the Era-B
   citation audit ran: **175/175 PMIDs, 98/98 NCTs, ZERO fabricated identifiers.** ⚠⚠ **Two things it
   leaves for night 23, though:**
   - ⚠⚠ **RE-DERIVE the 0.25 p300/CBP hazard confidence ON TWO CREDITS, not three.** PMID 24416428's
     melphalan claim **was never tested** (row `X-44`). **The figure is not retired — it is
     under-supported until re-derived.**
   - ⚠⚠ **A HUMAN must reconcile the p300/CBP feasibility band across THREE files** (F3 in
     `protocol-v5.md` §7, F2 in `translational-feasibility-layer.md`, F4 in `leads-register.md` +
     night 20). **F2 is a molecule-level myeloma band; F4 MISUSES THE SCALE** — the layer defines F4 as
     halted/withdrawn and the programme is in **phase 3**. V3 adopts **F3 (0.70)**; the substantive fact is
     unchanged under all three, **but three files disagreeing is a defect whoever is right** (row `X-47`).
   - ⭐ **And route the NEW hazard to the lane V3 named rather than to V3: p300/CBP inhibition as a
     HAZARD-CANDIDATE (0.30) via DELIVERED DOSE — myelosuppression overlap with the VDC/IE backbone, not a
     cell-autonomous mechanism. V3 flagged V2 as the right lane and did NOT claim it.** **Honour that.**
6a. ⚠⚠ **The defect class V2 found at ten instances now has a NAMED MECHANISM, and acting on it is a
   night-23 item rather than a note: "correct identifier stripped of species/route/endpoint" is introduced
   AT RECONCILIATION, not at research.** V3's audit found it **twice in its own summary where the
   specialist file had it right** (`D5`, `D6`). ⭐ **The cheap mitigation V3 invented and every lane should
   copy: name, in the summary, exactly which identifiers were RE-FETCHED this session and which were
   CARRIED.** ⚠ **And do not read "zero fabricated identifiers" as "clean": ~165 of V3's 175 were checked at
   title/abstract level only, and the one clear defect was found BY READING FULL TEXT.**
7. ⚠ **`findings-ranking.md`'s MCL1 feasibility cell STILL needs a human** — unmet from nights 17, 18, 19,
   20, 21 **and 22.** **No night has invented a band and none should.**
8. ⚠ **`scripts/research_models.py` has now gone unrun for FOUR consecutive nights across the project.**
   Load-bearing abstracts were read directly from NCBI instead, which is the better source — **so this
   deserves a decision (narrow the tool's stated role, or retire it) rather than a seventh note.**
9. ⚠ **The grounding tool has a reproducible defect worth fixing rather than re-noting:** a newline- or
   space-separated entity list produces **merged spans and mis-typings** (`X1C1` at 0.518, `3C1` at 0.422,
   `ETV5` typed `Organism`, *tagtociclib* as `GENE/PROTEIN` at 0.719). **Found independently by two agents
   tonight.** Grounding is recorded as **WEAK** this night, not clean.
10. ⚠ **`IB120` — my four attempts failed and the next approach should be different, not repeated.** DSMZ's
    Solr endpoint ignored the query term and ATCC's search lives in a URL fragment the server never sees.
    **Try DSMZ's numeric `ACC-###` accession space or its catalogue export, not a guessed detail URL**, and
    do not re-issue the two calls that returned 200 with nothing. **Until then: *"not in these three
    resources"*, never *"not a real line"*.**
11. **`K1` — say it again.** Twenty-first consecutive night. `PRIDE PXD050234` is **identified and NOT
    downloaded, a fourth night** — that one is concrete and cheap.
12. ⚠ **A human must run the staged `cp`** in `handoff/pending-claude-dir-n22/README.md`: the
    `sarcoma-pre-output-check` item A6 still says *"Sayin 2014 mouse melanoma"* — **the exact conflation,
    inside the guardrail meant to prevent it.** **Nothing in the repo can apply it** (ADR-0036).
    ✅ **DONE, differently, later the same day (2027-01-01):** ADR-0041 moved the skill's content out of `.claude/`
    into **`skill-mandates/sarcoma-pre-output-check.md`**, where the corrected Le Gal 2015 line is live and
    needs no `cp`. `handoff/pending-claude-dir-n22/` is removed. **No human step remains for this item.**
13. **Two `[VERIFY]`s to close cheaply if a lane has budget:** tazemetostat's **EMA** status (the surface
    errored tonight) and the **gnomAD release pin** behind the FET LOEUF values.

---

**BREAKTHROUGH CANDIDATES (night 22, 2027-01-01): `none`.**

**Both lanes reached that conclusion independently, before reading each other's, and both gave reasons that
cut against their own work — the third consecutive night that has happened.** **V2's best result is a
WITHHELD claim**: `K-57-B1`'s magnitude bar was **cleared** (concordance 0.2617) and its **positive control
FAILED** (`G2M_CHECKPOINT` 0.4091 against 0.65), so the confounder was not survived — *"had I written an
existence bar, I would have reported a false finding tonight."* What survives **reframes the night's central
confound rather than resolving it**: `HALLMARK_DNA_REPAIR` is **10.46× GO-repair-enriched and only 7.4%
mitotic**, so the arrest confound **cannot be a membership artefact — it runs through REGULATION**, which
means **curating a cleaner gene set would not fix it** and **no transcript-level E2F adjustment can
succeed.** ⭐⭐ **That was then confirmed downstream the SAME NIGHT on another lane's estimator**, when V3's
Sim 61 convicted its own E2F-module subtraction as *"a transcript-level E2F adjustment in disguise."* **Two
lanes, two estimators, one conclusion — and it is a conclusion about the limits of the project's own
method, which is worth more than a candidate.**

**V3's strongest result is PROVENANCE** — 82/82 of its CIC-branch figures reproduce exactly — **and it
proposes that as crediting no night**, because *"reproducing your own arithmetic is hygiene, not
evidence."* **Its one clean new biological finding, `CCNE1` copy number = 2 in 3/3 CIC lines, is a NEGATIVE
result and a design constraint**: it removes the PKMYT1–CCNE1 transfer rather than adding a route. **Two of
its results disconfirm its own prior work** (the *WEE1* rise does not replicate by a second route; the p21
framing fails contrast-by-contrast), and **it moved its own confound taxonomy 0.70 → 0.35** on the other
lane's inconvenient result. **Nine of V2's fifteen ranked rows are HAZARDS and it reported them as
headlines; no V3 candidate earned `UNTOUCHED` at all.**

**My own lane's result is the same shape.** **Sim 59 found the CDH4 antibody route NOT CLOSED on transcript
(median 9.8169 against an expressed bar of 3.6732, 0 of 14 below it) but NOT DRIVER-ROBUST** — useless as a
construct antigen, because it is live on only ~0.42 of the posterior. ⭐ **Its real value is accidental and
is a DISCRIMINATOR, not a target: CDH4 is the first near-separating D1-vs-D4 candidate in primary tumours**
(δ **+0.9388**, p **0.0001**, Δ **+3.3753**) — **arriving in the same week PRAME's discriminator claim was
retired, from the same samples, the same platform and the same run** (PRAME δ +0.2653, p 0.3509). ⚠ **And
it is NOT complete separation**: one comparator sample at 8.8986 sits above the CIC minimum of 8.5223, and
CDH11 (+0.7959) and CDH2 (+0.6939) move the same way, so the signal may be a cadherin-programme shift
rather than a CDH4 fact. **One night, one dataset, 14 + 7 samples. That is a lead to carry, not a
breakthrough, and nothing here reaches the owner.**

⚠⚠ **The night's most consequential item is a rule, not a result: ADR-0040.** Tonight produced **three
criteria that were well-specified and carried their results** (`K-58-B1`, `K-59-A1`, `K-59-B1`) and **at
least seven that were not** — two clauses in `K-58-D1`, three in V2's self-conviction, and Sim 61's `G1`,
`G0a` and `G0b`. **A criterion that states a magnitude and names the confounder it must survive reads
"not closed" when it fails to fire; a bare existence criterion reads "established" and is wrong.** **Four
of tonight's seven defects would have produced a false positive, and one nearly did.**

⭐⭐ **And the night's quietest result may outlast the loud ones: V3's citation spine was audited by
fetching EVERY identifier — 175/175 PMIDs, 98/98 NCTs with all 120 status strings matching VERBATIM, zero
fabricated identifiers — which completes the audit across all four vectors.** **Together with V2's 281
clean re-verifications, the project's Era-A identifier problem is now measured rather than feared, and it
was VECTOR-SPECIFIC.** ⚠⚠ **But the live defect class is sharper than ever and now has a MECHANISM: the
"correct identifier stripped of species, route or endpoint" defect is introduced AT RECONCILIATION, not at
research — V3 found it twice in its own summary where its specialist file had it right, and V2 found it at
ten instances independently. A grep cannot see it, and the lead is where it enters.** **One of those
instances is load-bearing** (`X-44`: a claim that was never tested, behind one third of a hazard
confidence). **That is the finding a reader of this handoff should act on first.**

**`L-W1-K3` remains the only `OWNER-READY` row and is unchanged. `K1` is unresolved for a twenty-first
consecutive night. Nothing was promoted, and promotion is user-gated in any case.**

---

---

## Night 21 — 2026-12-31 (lanes chosen by STALENESS: **V4** mandatory, **`mrna-vaccine-research`** drawn at random)

> ⚠ **WRITTEN INCREMENTALLY. If this section stops at a `<!-- N21-PENDING -->` marker, the night was wrapped
> up before that part landed — read the lane summaries directly:**
> `simulation-output/v4-immune-watchdog/v4-night21-summary.md` and
> `simulation-output/mrna-vaccine-research/mrna-night21-summary.md`, plus
> `simulation-output/evidence-refresh-2026-12-31-night21.md` (the scan triage, which landed first and is
> complete).

**Branch `AmmarArnt/nightly-research-n21`, cut fresh from `origin/main` at `1799b0c`** (night 20, PR #75).
**Night number settled by ADR-0037:** night 20 was the second run of 2026-12-30, this is the **first run of
2026-12-31**, so it is **night 21**. Numbering taken from `origin/main`, not from any branch: **last ADR
0038; sims 55 (V4) and 56 (mRNA lane, a deliberate gap if that lane ran no simulation).** Sim 50 remains a
deliberate gap. **`sims/00-INDEX.md` is the authority for sim numbers, not a handoff sentence** — the
defect night 20 §2 recorded.

**The orchestrator ran on `claude-opus-5`, and the Fable experiment is OVER.** Night 20 ran a
`claude-fable-5-2` orchestrator; it was flagged by a classifier mid-handoff and then stalled at an
unanswerable prompt. **`claude-fable-5-2`, Opus 5.5 and Opus 5.6 are all out for the orchestrator.**
**Both lane leads were spawned through the Agent tool with `model: opus` named EXPLICITLY** rather than
relying on inheritance — the tool's `model` field is an enum (`opus`/`sonnet`/`haiku`/`fable`) and does not
take a full model ID, so `claude-opus-5` was named in the only form the tool accepts. This is
non-negotiable and costs nothing: it means a future change to the orchestrator's model can never silently
drag the reasoning lanes along with it. **Specialists were directed to `model: sonnet`.** **No file under
`.claude/` was written by anyone** — mandate content lives in `agent-mandates/`, and `.claude/agents/`
holds only loader stubs (ADR-0036).

### 0. Lane selection, and the record night 22 needs

| Vector | Last pass | Staleness as night 22 opens |
|---|---|---|
| V1 | night 20 | **2** |
| **V2** | **night 19** | **⚠⚠ 3 — MUST BE A LANE ON NIGHT 22** |
| V3 | night 20 | **2** |
| **V4** | **night 21 (tonight)** | **1** |
| **`mrna-vaccine-research`** | **night 21 (tonight)** | **1** |

> **NIGHT 22 MUST INCLUDE V2.** It reaches the three-night bound, which is the rule the owner set on
> 2026-12-27: no vector waits more than three nights for a pass. **The second lane is a V1 / V3 draw at
> staleness 2.**

**Tonight's lanes.** **V4 was MANDATORY** — it was at the three-night bound as night 21 opened (last pass
night 18). **The second lane was a V2 / `mrna-vaccine-research` tie at staleness 2, broken AT RANDOM
before the spec was written, and `mrna-vaccine-research` won.** Not a judgement about either. ⚠ **That is
precisely why V2 is now the stalest vector and is mandatory on night 22** — the random draw deferred it,
and the bound does not forgive a deferral twice.

### 1. ✅ The scan triage — landed first, complete, and it resolves all three flagged trial checks

**`simulation-output/evidence-refresh-2026-12-31-night21.md`**, written by the orchestrator in the main
thread while the lanes worked. **Cheap verification before expensive simulation**, which is the order the
night was told to work in.

- **Nine PMIDs re-fetched live from NCBI** via `scripts/pubmed_fetch.py`. **All nine resolve.** ⚠ **Two
  return NO ABSTRACT** (`43255102`, a commentary; `43251311`, which **PubMed dates 2027, not 2026**) — both
  recorded as title-only rather than summarised from their titles.
- **All three flagged trial-status checks re-queried live, 2026-12-31, four records, all HTTP 200.**
  **`NCT06820957`** is **TERMINATED**, `whyStopped` **"Drug supply issues"**, actual enrolment **2** — and
  ✅ **the catalog already carries it correctly in four places**, including its **ADR-0013 R5** classification
  and the "no negative biology" reading. **`NCT06414434`** **ACTIVE_NOT_RECRUITING** at **F3** — correct, and
  its estimated completion **2027-06-01** matches the live `completionDate` exactly. **`NCT07089992`**
  **RECRUITING** — correct in substance. ⚠ **Two date drifts recorded rather than silently fixed:**
  `NCT06820957`'s last update is **2026-10-05** where two files say 2026-10-02, and `NCT07089992`'s is
  **2026-07-28** where the register says 2026-07-27.
- ⚠ **ONE GENUINELY STALE CELL, and the decision taken about it is in §6:** **`protocol-v3.md` §202 carries
  `NCT02389244` (REGOBONE Cohort E) as `ACTIVE_NOT_RECRUITING`. It is `COMPLETED`** — actual completion
  **2025-09-03**, last update 2026-07-21, actual enrolment 163, **`hasResults` false**. So it is now
  **unreported for ~16 months.** ⚠⚠ **The substantive reading survives the status change unharmed: it is
  `R0` — a REPORTING failure, not a negative result — and together with `NCT06820957`'s R5 closure, the
  regorafenib question in round-cell sarcoma is UNANSWERED AT BOTH ENDS.**
- ⭐⭐ **The night's one method find, and it is a cross-night convergence nobody engineered.** **PMID
  43253589** (two HDACi × doxorubicin in 143B osteosarcoma, a reanalysis of `GSE218036`) reports a
  DNA-repair transcriptional divergence between abexinostat and belinostat — **and then deflates it in its
  own abstract: after adjustment for E2F Targets the estimate's robust interval SPANS ZERO (−0.516 to
  +0.010), and the authors say the difference "may therefore reflect variation in proliferation or
  cell-cycle arrest at 24 h."** **That is the SAME arrest-vs-direct-regulation confound night 20's V3 lane
  hit on *WEE1*** (its rise travels with a p21 rise), arrived at independently, on a different axis, by a
  different route. **It raises the priority of night 20 §8 priority 2** — an equal-magnitude arrest imposed
  by an unrelated route — and it converges with `K-54-D1`, where a CDK2-inhibitor arrest signature did not
  appear against a 0.90 prior. ⚠ **A methodology finding, which must NEVER be ranked above a real-data one**
  (ADR-0009). **Handed to V2 as a labelled handover for night 22**; `GSE218036` is public and reusable but
  **has not been opened and must be read at sample level before it is relayed as a resource** (ADR-0038).
- **Three items the scan flagged as worth a look were CHECKED rather than assumed, and all three came back
  negative for this stratum** — the undifferentiated-uterine-sarcoma case report has **no molecular workup
  at all** (IHC only), the therapy-related sarcoma case is on the **radiation** axis not the alkylator one,
  and the histiocytic-sarcoma transdifferentiation case (⭐ identical IGH/IGL rearrangements across three
  tumours, a real lineage-plasticity precedent) is **haematologic lineage, `n = 1`**, and belongs to the
  Tumorigenesis / Cell-of-Origin team's artifact set, not to a vector. **Recording a checked negative is
  the point.**
- ⚠ **Every item routed to V1, V2 or V3 is marked `UNEXAMINED` — NOT YET EXAMINED — because those vectors
  were not dispatched. Never "found infeasible."** That includes the Timosaponin A-III natural-product item
  (V1), whose **exposure-feasibility question comes first**, exactly as `L-V1-POLYPHENOL-EXPOSURE-DROP` was
  handled, and for which **no pharmacokinetic figure was read**.
- ⚠ **The CDKN2A/B GIST preprint is explicitly REFUSED as a licence for night 20's two open cell-cycle
  items** (per-tumour `CDKN2A` against the detection floor; ***CCNE1* copy number, never searched at all**).
  A prognostic association in GIST transfers to this class at approximately nothing, and both items still
  **belong to no current vector**.
- **Nils, and they are true nils:** ClinicalTrials.gov's broad query returned **ZERO** for the window — **a
  genuine nil, not a broken query**; CTIS returned nothing newer than **23/12/2026**; archive.org returned
  `numFound: 0`, a **clean** nil and the **fourteenth consecutive** one — **spend no further budget there**;
  conference abstracts are out of season. **A nil in five sources is a statement about five sources, never
  about the world** (ADR-0026).

### 2. Two carried items closed by the orchestrator, because the vectors that own them were not lanes

**Both are in `simulation-output/evidence-refresh-2026-12-31-night21.md` (§2a, §2b), with rows in
`findings-ranking.md` §W and `leads-register.md`.** The precedent is night 20's, when its orchestrator read
`NCT05275426`'s posted results itself rather than carrying *"the single highest-value unread item"* into
another night.

#### 2.1 ⚠⚠ `TE441T` — night 20 §8 priority 8, and the answer is worse than the question implied

**Four API calls and one read of a file already on disk. This is the ADR-0032 cross-check of an `n ≤ 5`
branch, and it had never been done.**

- **DepMap 24Q4** calls `ACH-000772` / `SIDM01173` a **CIC-DUX4 Sarcoma** with an explicit
  `ModelSubtypeFeatures = CIC_DUX4`. **Cellosaurus `CVCL_1754`** calls the same line
  **`NCIt C3359 Rhabdomyosarcoma`** + `ORDO Orphanet_780 Rhabdomyosarcoma` and mentions **CIC and DUX4
  nowhere.** **Cell Model Passports `SIDM01173`** calls it **`cancer_type` "Rhabdomyosarcoma"**.
  ⚠ **No identifier ambiguity — Cellosaurus's own cross-references list `DepMap; ACH-000772` AND
  `Cell_Model_Passport; SIDM01173` — and NO "Problematic cell line" flag. It is a straight DISEASE-LABEL
  disagreement, 2:1, not a contamination report.**
- ⚠⚠ **The cost, ENUMERATED not asserted: DepMap holds EXACTLY THREE CIC-DUX4 models, and the other two
  (`NCCCDS1X1C1`, `NCCCDS1X3C1`) SHARE PATIENT `PT-5JIQX7`. So `TE441T` IS THE ENTIRE SECOND PATIENT, and
  the standing ADR-0033 figure "3 lines, 2 patients" is 2 patients ONLY because this label holds. If it
  is wrong, the CIC branch is 2 lines from ONE patient and those two are derivatives of each other.**
  ⚠ The contested line is also **the only one of the three Cell Model Passports carries at all**, so it is
  the line behind `SIDM01173`'s `"crispr_ko_available": false` — the fact the project quotes for the
  CRISPR block.
- ⚠ **It retracts NOTHING** (ADR-0030: a failed cross-check is not by itself grounds to retract an earlier
  figure), and **confidence that DepMap's is the WRONG label is only 0.35** — **CIC-rearranged sarcoma was
  not a recognised entity when this line was banked** (NBL collection, transferred to ATCC 1982), so **two
  honest labels is the leading alternative and is stated as one.** ⚠ A PubMed query over all three name
  forms × CIC / DUX4 / rhabdomyosarcoma returned **ZERO hits** — neither label rests on a citable
  molecular re-call this search can find.
- ⭐ **Sim 49 already demonstrated the fix: *POLE* is +2.64 with `TE441T` and +2.60 without it. PER-GENE
  SENSITIVITY, not deletion.** ⚠⚠ **Dropping the line is REFUSED — it would take the branch to one patient
  and is the ADR-0034 failure mode in a new costume.** ⭐ **The with-and-without pass is RUNNABLE ON DATA
  ALREADY ON DISK, needs no fetch, and was DELIBERATELY NOT RUN: those figures are V1's and V3's rows and
  neither was a lane.** `UNEXAMINED`, not infeasible.
- **`IB120`, the other half: absent from Cellosaurus confirmed live** (`numFound: 0`), absent from DepMap
  and CMP per standing records, **while its shRNA data exists and is used.** ⚠ **ATCC and DSMZ were NOT
  queried, so priority 8 is only PARTLY closed.** Say *"not in these three resources"*, never *"not a real
  line"*.

#### 2.2 `NCT03568656`'s posted results — READ, closing night 20 §8 priority 4

**CCS1477 / inobrodib, a p300/CBP bromodomain inhibitor (CellCentric) — ⭐ the exact molecule Sim 9 named
in its OWN falsifier.** `COMPLETED` 2025-07-06, results first posted **2026-09-25**, actual enrolment
**219**, PHASE1/2, **36 dose and schedule arms across Parts A–H**.

- ⚠⚠ **IT ENROLS NO SARCOMA.** Conditions are mCRPC, metastatic breast, NSCLC, advanced solid tumours;
  **the 3,481-character eligibility text contains "sarcoma" ZERO times** (its one *"soft tissue"* mention
  is a RECIST phrase about mCRPC); no arm group mentions sarcoma. **A COVERAGE GAP, NOT A NULL — the
  identical shape to `NCT05275426`, and NOT evidence about p300/CBP inhibition in round-cell sarcoma in
  either direction.**
- **What it DOES settle — the arm's "results-pending" framing is closed, and human tolerability is now a
  real number: SERIOUS AEs 84/219 = 38.4%** (monotherapy 63/153 = **41.2%**, combination 21/66 =
  **31.8%**).
- ⚠⚠ **DO NOT QUOTE THE ALL-CAUSE DEATH FIGURE (174/219 = 79.5%) AS A SAFETY SIGNAL.** It is **all-cause
  mortality over a follow-up of up to 363 weeks (~7 years)** in metastatic prostate, breast and lung
  cancer — **not treatment-attributed**, and it reads as expected for that population and window.
  ⚠ **The 97.7% "other AE" figure is an artefact of a posted `frequencyThreshold` of 0%** and is not a
  signal either.
- ⚠ **No comparator arm, no limitations text posted, and the record itself discloses
  `certainAgreement.piSponsorEmployee = true`.** **Efficacy was deliberately NOT extracted** — the
  secondary endpoints are **PSA and circulating-tumour-cell response in mCRPC**, which have no analogue in
  this disease. No publication searched for.
- ⭐ **Part H1, CCS1477 + atezolizumab, is the ONLY p300/CBP-inhibitor × CHECKPOINT human datum anywhere in
  this project** — directly on the V3 → V4 bridge. ⚠⚠ **`n` = 7, 5 of 7 with a serious AE. SEVEN PATIENTS,
  and NO inference is drawn from it: its EXISTENCE is the finding, not its numbers.**
- ⭐ **A feasibility datum in itself: 36 dose/schedule arms in one study — once daily, twice weekly,
  3-on/4-off, 4-on/3-off, 5-on/2-off, 10-on/4-off, BD, two formulations — is a programme searching HARD
  for a therapeutic window.**

### 3. ⚠ TWO DEFECTS OF THIS ORCHESTRATOR'S OWN, recorded not hidden (ADR-0025 §1)

#### 3.1 The brief told V4 that bytes were already fingerprinted when they were not — and V4 caught it

**My dispatch brief, repeating night 20 §8 item 4, told the V4 lane that the `GSE248040` H3K27ac bigWigs
were *"already listed with fingerprints in Sim 54's `MANIFEST.md`."* **THEY ARE NOT THE SAME OBJECTS.**
Sim 54 fingerprinted the **DUX4 ChIP** (`GSM7905083`–`86`, `GSM7905095`–`98`); the H3K27ac
siCTRL/siQ/siS arm is **`GSM7905067`–`GSM7905072`** and had **never been fetched before tonight.**
**The lane checked rather than trusting the brief, fetched and fingerprinted the right objects itself, and
relayed the correction back.** ⚠ **Night 20's handoff sentence is left in place with this note beside it
rather than edited** — the convention that caught the Sim-50 defect. **Anyone planning work on "bytes
already fingerprinted" must check WHICH bytes.**

#### 3.2 ⚠⚠ A dispatch error that could have cost a lane summary, caught in one tool round

**Carrying V4's relay to the mRNA lane, the orchestrator spawned a SECOND `mrna-vaccine-lead` agent
through the Agent tool instead of messaging the running one.** Two agents of the same type would have been
writing **the same summary file**. **Caught within one tool round and stopped before it performed any
write** — its last action was reading its own mandate — **and `mrna-night21-summary.md` was verified
intact at 574 lines afterwards.** The relay was then delivered to the original agent with **`SendMessage`
to its agent ID**, which is the correct mechanism and the one that preserves its context.

> ⚠⚠ **Recorded prominently because an unattended night that LOST a lane summary to a double-write would
> look exactly like this at step one, and would be very hard to diagnose afterwards.** **The rule for the
> next orchestrator: to reach a RUNNING lane, use `SendMessage` with its agent ID. A fresh `Agent` call
> starts a NEW agent with none of its context and a licence to overwrite its files.** The two lanes still
> cannot message each other directly, so the orchestrator remains the relay — and this is the hazard that
> role carries.

### 4. LANE 1 — V4 Immune Watchdog (MANDATORY). Sim 55, on `claude-opus-5`

`sims/55-chromatin-class-i-axis/` · `simulation-output/v4-immune-watchdog/v4-night21-summary.md` (+ `v21/`,
**two of four specialists** on `model: sonnet`; **NK and Microbiome were NOT spawned and are named as an
`UNEXAMINED` coverage state, with the NK omission's cost stated by the lane itself**). **The lane reports
its own system prompt names `claude-opus-5` and only that — no discrepancy**, unlike night 20's V1.

#### 4.1 ⚠⚠ The primary criterion fired, and the lane's own gate forbids it to believe the firing

**The computation handed to it: `GSE248040`'s H3K27ac under siCTRL vs CIC-DUX4 knockdown at the class-I /
interferon loci** — `GSM7905067`–`72`, **six ADR-0027 fingerprints, 0 fetch failures, 22/22 coordinates
resolved from a live UCSC read, zero coverage gaps** (notable: the class-I panel has produced coverage
gaps on every other platform this project has used).

- **`K-55-B1`** — *"driver removal OPENS H3K27ac at the class-I axis"* — **prior 0.35, declared below 0.5
  and DESIGNED to fire. It FIRED: 0 of 10 genes up.**
- ⚠⚠ **But `K-55-A0`, the adequacy gate, FAILED on clause (iv): all three housekeeping promoters fell
  concordantly, max |Δ| 1.0457 against a declared bar of 0.5. Per the rule written before the run, NO
  CLAIM IS MADE about the class-I axis.** ⭐ **The bar was NOT re-cut — the third consecutive night this
  project has declined that** (ADR-0034).
- ⭐⭐ **The real result is a METHOD finding that RETIRES the carried question.** `sumData` is equal **to
  within 0.01% across all six tracks** while H3K27ac `maxVal` falls **102 → 73 → 64**. **CPM normalisation
  assumes the perturbation leaves total signal unchanged — and this perturbation removes the
  p300-RECRUITING fusion** (PMID 38275898's own central claim is direct p300 interaction), **so a genuine
  global H3K27ac fall is the PREDICTED outcome of the experiment and is inseparable from a technical
  offset. There is no spike-in control in the series.** ⚠⚠ **The Arm-B verdict FLIPS from 0-of-10-up to
  9-of-10-up between two defensible estimators, and neither is defensible here.** **Confidence 0.85.**
  → **Night 20 §8 item 4 is ANSWERED AS NOT-ANSWERABLE from these bytes and must be RETIRED, not carried a
  fourth night.**
- ⭐ **Surviving and robust to the normalisation choice — two things, and only two:** the **positive
  control** (4 of 5 published CIC-DUX4 targets lose H3K27ac; `CCNE1` and `ETV4` remain the two most
  negative after centring), and **`K-55-C1`, which does NOT fire: `CD274`/PD-L1 is the MOST-OPENED
  promoter of all 22 under BOTH estimators (+1.2808 siQ / +1.0764 siS, concordant across two independent
  siRNAs) and EXCEEDS `HLA-B` under both.** ⚠⚠ **So `[FH-N18.1]` is now ASYMMETRICALLY SUPPORTED: its
  co-induction WARNING is better evidenced than its single-deficit-RELIEF PREMISE.** ⚠ One line, **zero
  biological replicates, no p-value**, chromatin not surface protein, and fusion-contingent on a posterior
  where the driver is a coin flip.
- ⚠ **Two defects in the lane's own pre-registration, recorded not fixed:** clause (iv) is real and the bar
  was not re-cut; **clause (v) was MIS-SPECIFIED by the lane — it held an Input track to an H3K27ac
  background threshold — and was NOT re-run with a corrected number.** ⭐ **"A gate can be too STRICT as
  well as too lenient" is the lane's own phrasing and it is a genuinely new entry in this project's defect
  catalogue.**

#### 4.2 ⚠⚠ `S-A3` resolved — "BLUNTS on all four legs" is WITHDRAWN AS WRITTEN, and the hazard survives

**All three PMIDs read live.** **Night 19 §4's wording and `salvage-0001`'s `✔ CLOSED` item 5 are withdrawn.**

- **Leg 4 (PMID 32109375) is the mechanism of COOPERATION in the sequential schedule**, not of blunting —
  confirming the flag night 20's orchestrator raised. **Leg 2 is this project's OWN PREDICTION, not
  evidence. Leg 3 is a driver-applicability DISCOUNT, not a blunting leg.**
- **The hazard SURVIVES**, carried by **PMIDs 22751436 and 22733811 — which nobody in this project had
  read.**
- ⭐⭐ **And the finding that makes it a value-of-information item rather than a warning: BOTH surviving
  papers are explicitly RETINOBLASTOMA-PROTEIN-DEPENDENT, AS IS the CDK4/6i interferon bridge (PMID
  28813415). HAZARD AND BENEFIT SHARE ONE GATE. There is no configuration that yields the bridge without
  the hazard — and `RB1` STATUS IN THIS TUMOUR CLASS IS UNMEASURED**, which night 20's metastatic lane had
  already flagged from the other side (50% of 1,043 sarcoma specimens Rb-positive).
- ⚠ **Full text was unobtainable for all three** — no PMC copy, publisher block not circumvented. **The
  lane says plainly it could not read 32109375 in full.**

#### 4.3 ⚠⚠ PMID 41813675 opened — and MY BRIEF WAS WRONG ABOUT IT

**I handed this to V4 as *"simultaneously the protein falsifier every lane has called its biggest gap AND a
possible partial answer to `K1`."* **It is not the second of those.**

- *Nature Communications* 2026, **`PMC13111610`**, 170 samples / 74 patients. ⚠⚠ **IT IS AN EWING COHORT:
  "CIC" appears 0 times, "DUX4" 0 times, "fusion-negative" 0 times. NOT a `K1` answer and not a partial
  one.**
- ⭐ **But it IS the first protein-level, human-tumour, prognostically-anchored result on V4's own axis:
  HLA proteins + type-I interferon signalling + proteasome activity are the GOOD-prognosis module
  (FDR < 0.02)**, validated by multiplexed immunofluorescence on 25 samples.
- ⚠ **Its direction of causation cuts AGAINST V4**: the paper's own imaging reads as substantially
  macrophage/infiltrate, and **`HLA-DR` is class II**.
- ⚠⚠ **THE MATRIX IS NOT IN HAND** — the supplementary fetch returned **1,816 bytes of HTML, not
  spreadsheets.** **Gene coverage is a COVERAGE GAP, never a null** (ADR-0026). **PRIDE `PXD050234`
  identified, NOT downloaded.**

#### 4.4 The abemaciclib bridge — real, P1, one paper, sponsor's own lab, hazard attached

- ⭐ **A V3→V4 interferon / antigen-presentation bridge on an arrest-class agent EXISTS and is documented
  in Ewing** (abemaciclib 500 nM–1 µM, MHC-I protein up, persisting ~4 days after washout; PMID 30131386).
- ⚠ **"Abemaciclib SPECIFICALLY" is NOT supported — it is a class effect.** ⚠ **STAT1 necessity is NOT
  ESTABLISHED: the joining query returned zero hits.** ⚠ **Exactly ONE paper, from the drug sponsor's own
  laboratory, with no independent replication.**
- ⚠⚠ **The only alkylator datum in the literature is the NEGATIVE one: abemaciclib + cyclophosphamide
  showed NO added benefit in PDX.** **HELD, not advanced** — and read with §4.2, the bridge and the hazard
  are the same `RB1` gate.

### 5. LANE 2 — `mrna-vaccine-research` (drawn at random). Sim 56, on `claude-opus-5`

`sims/56-cta-construct-antigen-primary-tumour/` · `simulation-output/mrna-vaccine-research/mrna-night21-summary.md`
(+ `night21/`, two specialists on `model: sonnet`). **The lane reports its own system prompt names
`claude-opus-5` and only that — no discrepancy.**

#### 5.1 ⭐ The PRAME construct side, tested in PRIMARY TUMOURS — and it holds

**Night 19's pre-registered `FH-19-1` falsifier run VERBATIM on data already on disk** (`GSE60740`/`GPL17811`,
14 CIC-DUX4 primary tumours / **14 patients** + 7 EWSR1-NFATc2 / 7 patients; **both sha256 RECOMPUTED from
the bytes on disk this session**). **Pipeline validated 9/9 within ±0.10 against night 5's `L-D1-MHCI` and
night 10's `ENPP1` from the same dataset — `ENPP1` exact to 4 dp.**

- **`K-21-B` does NOT fire, and not narrowly:** `PRAME` median **10.6523** vs floor **2.1546**, **0/14 at
  floor**, **96.85th percentile, rank 561 of 18,960.**
- ⭐ **Arm D, NEW and declared both ways: `PRAME` expression is FUSION-INDEPENDENT** — it does not move
  (**−0.3006**) in a line where the knockdown gate passed 4/5 and **`ETV4` fell −3.9652.** **A fall would
  have hurt the lane's own lead, and the lane said so before running it.**
- ⭐⭐ **The comparator turns out to be a D4 SUB-ENTITY** (`EWSR1::non-ETS` is D4 per `CASE-BASELINE.md` §3),
  **and this cuts BOTH ways, with both recorded:** PRAME is high there too (**9.3272**, Δ +1.3251, Cliff's
  δ 0.2653, **p = 0.3509, NOT significant**), so **the antigen is DRIVER-ROBUST across the 0.311/0.306 coin
  flip — exactly what a construct needs — AND `FH-19-2`'s D1-vs-D4 DISCRIMINATOR claim is RETIRED BY ITS
  OWN FALSIFIER (0.45 → 0.15).** It also converts night 19's `UNEXAMINED` item 2.
- **`MAGEA4` is at BACKGROUND** (CIC median 2.6505, **36.37th percentile, rank 11,857 of 18,960**) — night
  19's de-prioritisation now measured **in the right entity** rather than transferred from a 6-case Ewing
  stratum. ⚠ **NY-ESO-1 has NO PROBESET — a coverage gap, not a null.**
- ⚠ **Limit the lane states itself: this is TRANSCRIPT, and `EWSR1-NFATc2` is NOT the `EWSR1::ETS` Ewing
  comparator of PMID 37477762, so the IHC 8/8-vs-2/10 contrast is not directly contradicted.** What is
  killed is the **discriminator** claim.

#### 5.2 The PEG-lipid question — fired, and partly AGAINST this lane's own night-19 wording

- **`K-21-A` fires on its strict clause: no sponsor document, protocol, EPAR or FDA review document states
  the lipid composition for either investigational product.** ⚠ **It was NOT cheap to close, contrary to
  my brief's expectation.**
- ⚠⚠ **But clause (ii) leans against the lane: BNT122 is an IV lipoplex (~0.10; composition "proprietary"
  per PMID 39762422 full text; only ever-named composition DOTMA/DOPE) while mRNA-4157 is an IM LNP
  reported "similar to the Spikevax LNP" (~0.75, `[VERIFY]`). So NIGHT 19'S "CLASS-MISMATCHED TWICE OVER"
  IS RETRACTED FOR mRNA-4157** — route and particle now **match** the mouse study and **only species
  mismatches.** **The 0.10 SPLITS BY CLASS: ~0.04 IV-lipoplex / ~0.10 IM-LNP.**
- ⚠ **A correction to my own brief: `ALC-0159` is not PEG2000-DMG — Spikevax's lipid is.**

#### 5.3 The two method items, both closed as negatives

- **`K-21-D` FIRES (0.93): a QSP-to-clinical-response pipeline CANNOT be instantiated here, and the binding
  constraint is STRUCTURAL rather than modelling capability** — its calibration anchor is a population
  response rate, and `CASE-BASELINE.md` §1 already establishes **no verified CIC-rearranged response rate
  exists.** At least four required inputs are unobtainable and **the source paper reports no validation at
  all.** **A negative design constraint, ranked below every real-data row** (ADR-0009).
- **`K-21-E` fires on its operative clause: `SLFN12` is NOT corroboration for `SLFN11` (0.97).** One real
  overlap (**both are N-terminal-domain tRNA-Leu(TAA) RNases, 0.80**) and it touches **neither the
  alkylator response nor replication stress.** ⚠ **The lane convicts its own criterion: its OTHER clause
  ("mechanistically distinct") was FALSE.**

#### 5.4 ⚠⚠ The lane's self-audit, which is the most important thing it produced

> **THREE of its SIX pre-registered criteria were MIS-SPECIFIED IN THE SAME DIRECTION** — **existence bars
> where MAGNITUDE or SURVIVES-CONFOUNDING bars were needed** (`K-56-B1`, `K-21-F`, `K-21-E`). **SECOND
> CONSECUTIVE NIGHT, IDENTICAL FAILURE MODE.** **Every verdict was still reported as pre-registered and no
> gate was lowered.** The lane's own words: *"That is the most important methodological output of the night
> and it is about me, not the data."*

⚠ **And a bookkeeping defect it found in its own past: night 19 pre-registered a falsifier whose DepMap
clause V4's Sim 43 had ALREADY COMPUTED two nights earlier** (Δ **+0.8965** — under two-fold, heterogeneous
in both branches, **and the low value is the contested `TE441T`**, which §2.1 is about). **Not re-run.**

### 6. The guild — the relay that worked, and the one that nearly cost a summary

**The lanes still cannot message each other** (an Orca worker takes no `model` override; the Agent tool
does, and naming Opus was mandatory). **The orchestrator relayed.**

1. **→ mRNA, from V4: the HLA-A\*02:01 allele gate.** Verified PRAME-directed constructs are
   **HLA-A\*02:01-restricted** (`NCT03686124`, `NCT04262466`, `NCT07686367`, `NCT07156136`), PRAME is
   intracellular, so a PRAME construct inherits **two gates a surface target does not have — an ALLELE gate
   and a CLASS-I-FUNCTION gate.** ⭐⭐ **The mRNA lane folded it in and ANSWERED the priming-vs-effector
   question with it: an mRNA construct ESCAPES the allele gate that binds PRAME TCR-T, but NOT the
   class-I-function gate.** **That is the cleanest cross-lane product of the night.**
2. **→ mRNA, from V4: Sim 55's `CD274`-over-`HLA-B` signal.** ⭐ **The lane CHECKED its 0.10 construct
   confidence against it rather than leaving it, and reported that it STAYS at 0.10** — with the caveats
   that this is **chromatin, not protein**, and a **driver-removal** experiment, **so it constrains a
   COMBINATION design, not PRAME alone.** ⭐ **A lane re-examining its own figure on another lane's
   inconvenient data and reporting "unchanged" is a better outcome than a move would have been.**
3. **→ mRNA, from V4: PRAME is NOT a second night for `L-V4-IFN-INPUT`.** Both lanes agree the two outputs
   are **ONE FINDING SEEN FROM TWO SIDES.** ⭐ **Both said so independently, and both said it in their own
   `BREAKTHROUGH CANDIDATES` reasoning.**
4. ⚠⚠ **→ orchestrator, from V4: MY BRIEF WAS WRONG about which bytes were fingerprinted** (§3.1). **The
   lane checked instead of trusting me.**
5. **→ V2 (next night's lane), from mRNA:** the HDACi × doxorubicin handover (**0.20 repair-specific /
   0.65 cell-cycle-confounded**); ⭐ **`POLE`/`HSP90`/`ACSL4` × BNT162b2 is now COMPLETE for PubMed rather
   than capped — still ZERO, an upgrade in BASIS with no change in direction, and the lane credits itself
   NO NIGHT for it** (⚠ `POLE` 0 relevant of 77 hits, the hits being the English word *"pole"*; `ACSL4` 0
   records, with 11 ferroptosis hits that are **mRNA-vaccine DESIGN papers, not BNT162b2 studies**); the
   endpoint-mismatch warning on PMID 39800264; and the CYP oxazaphosphorine axis at `UNTOUCHED` 0.80.
6. **→ V4, from mRNA:** afami-cel / lete-cel status verified live (**Tecelra converted to traditional
   approval 2026-06-17, age 12+, HLA-A\*02 + MAGE-A4-restricted; lete-cel NOT approved**) — closing the
   lane's own night-19 `[VERIFY]`; **FAP dies on MECHANISM, not on absence of data**; and **the class-I
   module appears in Sim 56 ONLY as a pipeline gate and is NOT a second night for `L-V4-IFN-INPUT`.**

### 7. K1 — unresolved for a TWENTIETH consecutive night

**Immune-infiltrate / immune-engagement data on the index phenotype still does not exist.** ⚠⚠ **Both lanes
said so by name, independently, and both refused the nearest candidate:** PMID 41813675 is **an EWING
cohort with zero CIC mentions**, PRAME is an **antigen** not an infiltrate, Sim 55 is **chromatin in one
line**, and cyclin E1 is **a marker**. ⭐ **v3's MHC-I-low-vs-doubly-cold fork advanced AGAINST V4's own
interest — branch-level evidence now leans DOUBLY COLD (0.40), against this vector's strongest lever — but
the fork asks about the INDEX RELAPSE CLONE, which is `K1`, so it stays formally `UNEXAMINED` for the index
phenotype.** **Say it again on night 22.**

### 8. Decisions this lane took without asking, with the alternative named

| Decision | What was taken | The alternative |
|---|---|---|
| **A perishable trial status went stale inside a RETAINED Era-A protocol (`protocol-v3.md` / `NCT02389244`)** | ⭐ **`ADR-0039` minted: the retained version is NEVER edited and the correction goes FORWARD.** `CLAUDE.md` §1 updated to match. ⚠ **Found independently by the V4 lane too, which also noted-and-did-not-edit** | Editing a superseded protocol version, which makes the Era-A record unauditable and sets the precedent that retained versions are mutable |
| **V4's SIX "credit NO night" rows were missed in the first bookkeeping pass** | **Applied in a second pass.** ⚠ **The lane's own §13 prose says FOUR while its table lists SIX — the TABLE is taken as authoritative and the prose discrepancy is recorded, not edited away** | Applying four and losing two rows the lane proposed **against its own interest** |
| **The mRNA lane's own two outputs disagreed on `FH-19-2`'s confidence (0.45 → 0.15 vs 0.55 → 0.25)** | **0.45 → 0.15 taken as canonical (two of three agreeing: its register row and its summary §12), with the prior value preserved inline** (ADR-0025 §1) | Picking one silently, or reporting both without saying which governs |
| **V4's two METHODS rows were applied in lane order, above the mRNA lane's real-data rows** | **Moved to the END of §W as W-40/W-41**, matching the rule V4 itself asked for | Leaving a methods row above a real-data row, which is exactly what ADR-0009 forbids |
| **The Sim 56 index row carried 4 cells against a 5-column header** | **A fifth cell supplied from the lane's OWN §9; its four cells left unchanged and unreworded** | Padding it with an empty cell (renders under the wrong headings) or rewriting the lane's text |
| **`TE441T`'s label conflict touches every CIC-branch DepMap figure in the repository** | ⚠⚠ **NOTHING retracted and the line NOT dropped** (§2.1); the **per-gene sensitivity pass named as the fix and deliberately NOT run, because those figures are V1's and V3's rows and neither was a lane** | Dropping `TE441T` (takes the branch to ONE patient — ADR-0034's failure mode in a new costume) or recomputing another vector's headline numbers unasked |
| **`NCT03568656` had been carried unread for several nights and V3 was not a lane** | **The orchestrator read it** (§2.2) — night 20's own precedent with `NCT05275426` | Carrying a named priority into a fifth night unread |
| **Carrying V4's relay, I spawned a SECOND `mrna-vaccine-lead` instead of messaging the running one** | **Stopped within one tool round before any write; file verified intact; relay re-sent by `SendMessage`** (§3.2) | Two agents of one type writing one summary file — **the failure mode that silently destroys a lane's night** |

### 9. For night 22 — in priority order

1. ⚠⚠ **V2 IS A MANDATORY LANE** — it reaches the three-night bound (§0), and **tonight's random draw is
   what deferred it. The bound does not forgive a deferral twice.** **The second lane is a V1 / V3 draw at
   staleness 2.** **V2 arrives with THREE handed items, all from tonight's mRNA lane** (§6 relay 5): the
   **HDACi × doxorubicin** divergence (0.20 repair-specific / **0.65 cell-cycle-confounded**), the
   **completed-not-capped** `POLE`/`HSP90`/`ACSL4` × BNT162b2 negative, and the **CYP oxazaphosphorine
   axis** at `UNTOUCHED` 0.80.
2. ⭐⭐ **THE CHEAPEST OPEN ITEM IN THE REPOSITORY IS NOW THE `TE441T` SENSITIVITY PASS** (§2.1). **Every
   CIC-branch DepMap figure should carry a with-and-without-`TE441T` pair, the way Sim 49 did for *POLE*
   (+2.64 / +2.60). THE DATA IS ON DISK AND NO FETCH IS NEEDED.** It belongs to **V1 and V3**, so it
   arrives naturally if either wins the second-lane draw. ⚠ **Do NOT drop the line.**
3. ⚠⚠ **RETIRE night 20 §8 item 4. Do NOT carry it a fourth night.** Sim 55 answered it as
   **not-answerable from `GSE248040`'s bytes** (§4.1). ⭐ **What replaces it is a real and narrower
   question: is there ANY spike-in-normalised or ChIP-Rx H3K27ac dataset in this disease family?** **Not
   searched by anyone.**
4. ⭐⭐ **`RB1` STATUS IN THIS TUMOUR CLASS IS THE HIGHEST-VALUE UNMEASURED VARIABLE THE PROJECT HAS NAMED,
   and tonight is the second night running it has surfaced from a different direction** (§4.2; night 20
   §8 item 12). **Hazard and interferon-bridge benefit share that one gate.** It is a
   `biomarker-voi-stratification.md` item rather than a vector's, and **nobody owns it.**
5. **PMID 41813675's MATRIX is still not in hand** — the supplementary fetch returned **1,816 bytes of
   HTML**. **`PRIDE PXD050234` is identified and NOT downloaded.** ⚠ **It is an EWING cohort — so it is a
   protein falsifier for Ewing-proxy P1 claims, NOT a `K1` answer** (§4.3). **Treat a missing gene there as
   a COVERAGE GAP** (ADR-0026).
6. ⚠ **BOTH LANES NOW HAVE THE SAME PRE-REGISTRATION DEFECT AND IT IS GETTING WORSE, NOT BETTER.** The
   mRNA lane mis-specified **three of six** criteria **in the same direction** (existence bars where
   magnitude bars were needed), **second consecutive night**; V4 mis-specified a gate clause **in the
   opposite direction** (too strict). ⭐ **The honest reading is that this project is now better at
   DECLARING criteria than at CALIBRATING them.** **A candidate ADR if a third night sees it; not written
   tonight.**
7. **The `NCT03568656` follow-ons:** `GSE218036` must be **read at SAMPLE level before being relayed as a
   resource** (ADR-0038, earned on exactly this mistake); and the **p300/CBP arm's feasibility band should
   be re-read in light of a 36-dose-arm search for a therapeutic window** (§2.2).
8. ⚠ **`findings-ranking.md`'s MCL1 feasibility cell STILL needs a human** — carried unmet from nights 17,
   18, 19 **and 20**. **Night 21 did NOT invent a band either.**
9. **`IB120` against ATCC and DSMZ** — the half of night 20 §8 priority 8 that is **still open** (§2.1).
   **Cellosaurus is now confirmed negative; the other two were not queried.**
10. ⚠ **V4's own biggest named gap is UNEXAMINED for a FOURTH night: ICI toxicity management vs alkylator
    pharmacology** (steroid CYP3A4/CYP2B6 vs two CYP-activated prodrugs). **Budget went to the CDK4/6i axis
    instead, which the lane examined properly — that was the right call and the gap is still the gap.**
    ⚠ **NK and Microbiome specialists were NOT spawned tonight and the NK omission has a stated cost: every
    NK ligand was left out of the Sim 55 panel.**
11. **Night 20 §8 item 10 is still a CANDIDATE ADR and tonight did not test it** — verifying a re-used
    remote object against the **repository's own published checksum**. ⚠ **Sim 55 used ADR-0027
    served-object fingerprints on bigWigs, which is a different mechanism; the figshare `computed_md5`
    habit was NOT exercised a second time.**
12. **Still unexamined and owned by no vector:** per-tumour `CDKN2A` against the detection floor, and
    ***CCNE1* copy number, never searched at all.** ⚠ **Both lanes flagged and neither took them, correctly.**

### 10. ⚠ Do NOT do these

- **Do not report D1 as leading, and do not write "not CIC-DUX4"** (~26% still holds). **D1 0.311 ≈ D4
  0.306, overlapping CIs.**
- ⚠⚠ **Do not quote ANY of Sim 55's class-I numbers in EITHER direction.** The gate failed. **In
  particular do NOT quote `HLA-A` −0.6349 / −0.9002 as "`HLA-A` closes on driver removal" — it is AT THE
  DETECTION FLOOR.** And **do not quote the 9-of-10-up reading either**: both estimators are indefensible
  here.
- ⚠⚠ **Do not say "`S-A3` BLUNTS on all four legs."** It is withdrawn (§4.2). **Leg 4 is the mechanism of
  COOPERATION in the sequential schedule, leg 2 is our own prediction, leg 3 is a driver discount.** **The
  hazard survives as CONCURRENCY- and RB-dependent**, on PMIDs 22751436 and 22733811.
- ⚠ **Do not cite PMID 41813675 as a `K1` answer or as CIC-relevant.** **It is an EWING cohort: "CIC" 0,
  "DUX4" 0, "fusion-negative" 0.** And **do not cite any gene as absent from it — the matrix was never
  obtained.**
- ⚠ **Do not say "abemaciclib specifically."** It is a **class effect**, from **one paper, from the
  sponsor's own lab**, with **STAT1 necessity NOT ESTABLISHED** and **the only alkylator datum negative**
  (abemaciclib + cyclophosphamide, no added benefit in PDX).
- ⚠⚠ **Do not count PRAME as a second night for `L-V4-IFN-INPUT`, and do not count tonight's two lanes as
  two PRAME nights.** Both lanes said independently: **one finding seen from two sides.**
- ⚠ **Do not say `PRAME` discriminates D1 from D4.** `FH-19-2` is retired by its own falsifier
  (**0.45 → 0.15**, p = 0.3509). ⭐ **Do say it is DRIVER-ROBUST, which is the useful half.**
- ⚠ **Do not repeat night 19's "class-mismatched twice over" for mRNA-4157.** **Retracted** — route and
  particle now match the mouse study; **only species mismatches.** **The anti-PEG bound SPLITS: ~0.04
  IV-lipoplex / ~0.10 IM-LNP.** ⚠ **And `ALC-0159` is NOT PEG2000-DMG — Spikevax's lipid is.**
- ⚠⚠ **Do not quote `NCT03568656`'s all-cause death figure (174/219) as a safety signal** — all-cause, up
  to 363 weeks, metastatic prostate/breast/lung. **And do not cite the study as evidence about p300/CBP
  inhibition in round-cell sarcoma: it enrols NO SARCOMA** (§2.2). ⚠ **Its 97.7% "other AE" rate is an
  artefact of a `frequencyThreshold` of 0%.**
- ⚠ **Do not treat `TE441T`'s label conflict as a retraction of anything, and do not drop the line**
  (§2.1). **Confidence DepMap is the wrong one is only 0.35.**
- **Do not cite "bytes already fingerprinted in Sim 54's `MANIFEST.md`" for the `GSE248040` H3K27ac arm.**
  Those were the **DUX4 ChIP** samples (§3.1).
- ⚠ **Do not use the Agent tool to reach a RUNNING lane. Use `SendMessage` with its agent ID** (§3.2).
- **Do not spend budget on archive.org.** **Fourteenth consecutive nil.**
- **Do not re-run Sims 45, 46, 47, 49, 51, 52, 53, 54, 55 or 56**, and **do not reuse 50, 55 or 56 as
  directory numbers.**
- **Do not re-read PMID 43252078** (read in full night 19), **and do not re-attempt the K1 preprint** — it
  is a literature review with no cohort, no assay and no original data.
- ⚠ **Do not check a withdrawal of approval against openFDA** — tazemetostat's (NDA 211723, all three
  indications) was **withdrawn effective 2026-06-22** and openFDA lags the Federal Register. ⚠ **`CDK4` is
  NOT driver-robust — it is UNMEASURED on the CIC branch.** ⚠ **Regional hyperthermia is
  setting-dependent** — positive phase-3 in localized neoadjuvant STS, **negative** in advanced pretreated.
- ⚠ **Do not cite `NCT05275426` as evidence in CIC-rearranged sarcoma** (one EWSR1::ETS arm only — a
  coverage gap), and **do not say SYMPHONY-1 was stopped** (`NCT04224493` is ACTIVE_NOT_RECRUITING to 2029).

### 11. Verification and tooling record (2026-12-31, night 21)

**Read live this session — by the ORCHESTRATOR:** **nine PMIDs** via `scripts/pubmed_fetch.py`
(43251311, 43253917, 43252699, 43251975, 43253589, 43255102, 43256525, 43251181, 43250286 — **all nine
resolve; TWO carry NO ABSTRACT**); **five ClinicalTrials.gov v2 records** (`NCT06820957`, `NCT06414434`,
`NCT07089992`, `NCT02389244`, **`NCT03568656` including its full posted results module**), all HTTP 200;
**Cellosaurus** (`CVCL_1754` full record, and `IB120` → `numFound: 0`); **Cell Model Passports**
(`SIDM01173` → sample `SIDS00409` → `cancer_type` **"Rhabdomyosarcoma"**; ⚠ **one endpoint failed honestly
and is recorded: `ncit_classifications/110` returns HTTP 404, so the NCIt code behind CMP's label was NOT
OBTAINED and is not guessed**); and **DepMap 24Q4 `Model.csv` enumerated in full — all 2,105 models.**
**By V4:** three `S-A3` PMIDs (**32109375, 22751436, 22733811**, ⚠ **full text unobtainable for all
three**), PMID **41813675** full text (`PMC13111610`), PMID **30131386**, canon PMID 28813415, four PRAME
trial records, and `NCT07089992` / `NCT06414434` / `NCT02389244` re-verified independently of me.
**By the mRNA lane:** PMID **39762422** full text, afami-cel / lete-cel regulatory status (**Tecelra
converted to traditional approval 2026-06-17**), and the completed-not-capped PubMed sweeps.

**Sims: 55 (V4), 56 (mRNA).** **Real data throughout** — `GSE248040` (**six bigWigs by remote range read,
ADR-0027 served-object fingerprints, 0 fetch failures**), live UCSC hg19 `ncbiRefSeqCurated`,
`GSE60740`/`GPL17811` (⭐ **both sha256 RECOMPUTED from the bytes on disk this session, not inherited**),
DepMap 24Q4, NCBI E-utilities, Cellosaurus, Cell Model Passports. **Estimator, thresholds, detection floor
and pseudocount declared in each script BEFORE its run (ADR-0030); every adequacy gate evaluated FIRST
(ADR-0034), and ⭐ the one that FAILED was honoured rather than re-cut — third consecutive night.**

**Grounding:** Sim 55 **exit 0, 55 rows**; Sim 56 run. **No score was invented anywhere.**
**`research_models.py` was NOT RUN by either lane** — the third consecutive night, and load-bearing
abstracts were read directly from NCBI instead.

**Registers:** both lanes handed over **ready-to-paste** `PROPOSED REGISTER ROWS` / `PROPOSED
FINDINGS-RANKING ROWS` / `PROPOSED SIM INDEX ROW` and **edited none of those files themselves**.
`findings-ranking.md` gains **§W with 41 rows** (19 orchestrator + 11 V4 + 11 mRNA, the two methods rows
placed LAST on purpose); `leads-register.md` gains **9 orchestrator + 8 V4 + 13 mRNA rows plus V4's six
credit-NO-night rows**. ⭐⭐ **FOURTEEN rows across the two lanes are proposed BY THE LANES THEMSELVES as
crediting no night, and the orchestrator upheld every one.** ⚠⚠ **FOUR defects in the bookkeeping pass were
caught by the `model: sonnet` helper that applied the rows and FLAGGED them instead of pasting silently —
the THIRD CONSECUTIVE NIGHT a mechanical helper has caught a reasoning agent's error** (§8): six missed
rows, a lane disagreeing with itself on a confidence figure, a methods row above a real-data row, and a
4-cell row under a 5-column header. **All three touched files validate at ZERO real cell-count mismatches
once escaped pipes are discounted.** ⚠ **One residual inconsistency, recorded not resolved: §W now holds
THREE different table shapes**, because neither lane's proposed columns matched §W's eight and forcing
them would have put values under the wrong headings. **Nothing was promoted. No lead reached three
independent high-confidence nights. The two `OWNER-READY` rows were not re-run and are unchanged — both
remain negative results and design constraints.**

⚠ **A usage note for the next night: `check.sh` was not modified and no `/usage` parse was performed by
this orchestrator** — the wrap-up signal never arrived, so **the 70% threshold was never approached and
the AFFORD clamp was not exercised.** **Night 21 finished well inside its allowance on `claude-opus-5`.**
⚠ **`check.sh` still has a `#!/bin/zsh` shebang and uses zsh's `print -r --`: run it as `zsh check.sh` or
by path, NEVER under `bash`.**

**BREAKTHROUGH CANDIDATES (night 21, 2026-12-31): none.** **Both lanes reached that conclusion
independently, before reading each other's, and both gave reasons that cut against their own work.**
**V4's primary criterion fired at a declared prior of 0.35 — and its OWN adequacy gate then forbade it to
read that firing as biology, so the lane's best result is a METHOD failure that RETIRES a question the
handoff had carried for three nights**: `GSE248040`'s CPM-normalised H3K27ac cannot support a per-locus
knockdown contrast when the perturbation removes the p300-recruiting fusion, and **the class-I verdict
flips from 0-of-10-up to 9-of-10-up between two indefensible estimators.** Its one positive —
**`CD274`/PD-L1 as the most-opened promoter of 22 under both estimators, exceeding `HLA-B` under both** —
supports only the **WARNING half of `[FH-N18.1]`, not its premise**, and rests on **one cell line, zero
biological replicates, no p-value**, fusion-contingent on a coin-flip posterior. It also **withdrew
"`S-A3` BLUNTS on all four legs" from its own owner-facing box**, and found that **the surviving hazard
and the interferon-bridge benefit share ONE `RB1` gate that is UNMEASURED in this class.** **The mRNA lane
had the strongest night it has had — `PRAME` at the 96.85th percentile in 14 primary tumours, 0 of 14 at
the detection floor, fusion-INDEPENDENT on a perturbation arm that could have killed it, and driver-robust
across the 0.311/0.306 flip — and it still says none, for four reasons it supplied itself: two nights is
not several; antigen AVAILABILITY was never the binding constraint and PRESENTATION still is; this result
and V4's are ONE FINDING SEEN FROM TWO SIDES, not two; and a lane that mis-specified THREE of its SIX
criteria in one night, in the same direction, for the SECOND CONSECUTIVE NIGHT, has not earned a
breakthrough call.** The same lane **retired its own `FH-19-2`** and **retracted night 19's
"class-mismatched twice over."** ⚠ **And the night's most consequential orchestrator finding is a
PROVENANCE one that makes every existing CIC-branch cell-line number MORE caveated rather than less:
`TE441T` is labelled CIC-DUX4 by DepMap and RHABDOMYOSARCOMA by both Cellosaurus and Cell Model Passports,
and it is THE ENTIRE SECOND PATIENT of a branch the project reports as "3 lines, 2 patients."** **Nothing
here should reach the owner.** Full reasoning: night 21 §2.1, §4.1, §4.2 and §5.4.

---

---

## Night 20 — 2026-12-30, SECOND run of the day (lanes chosen by STALENESS: **V3** mandatory, **V1** drawn at random)

> ⚠ **WRITTEN INCREMENTALLY. If this section stops at a `<!-- N20-PENDING -->` marker, the night was wrapped
> up before that part landed — read the lane summaries directly:**
> `simulation-output/v3-hot-patching/v3-night20-summary.md` and
> `simulation-output/v1-rate-limiting/v1-night20-summary.md`.

**Branch `AmmarArnt/nightly-research-n20`, cut fresh from `origin/main` at `02d84f8`** (night 19, PR #74).
**Night number settled by ADR-0037: two runs in one calendar day are two numbers — night 19 was the first
run of 2026-12-30, this is night 20.** Numbering taken from `origin/main`: **last ADR 0038; sims 52 (V3),
53 (orchestrator), 54 (V1).**

**The orchestrator ran on `claude-fable-5-2`** (the owner moved it on 2026-12-30). **Night 19's model
comparison was NOT repeated, no comparison note was written, and `model-comparison-n19.md` was not
opened.** **Both lane leads were spawned through the Agent tool with `model: opus` named explicitly** — the
tool's `model` field is an enum (`opus`/`sonnet`/`haiku`/`fable`) and does not take a full model ID, so
"`claude-opus-5`" was named in the only form the tool accepts; each lead was asked to report the model ID
in its own system prompt (both reported `opus`; ⚠ **V1 reports its own system prompt names the model TWICE and INCONSISTENTLY —
`claude-opus-5-6` in one block, `claude-opus-5` in a later one — and recorded the discrepancy rather than
picking one quietly**). **No file under `.claude/` was written
by anyone.**

### 0. Lane selection, and the record night 21 needs

| Vector | Last pass | Staleness as night 21 opens |
|---|---|---|
| **V1** | **night 20 (tonight)** | **1** |
| V2 | night 19 | **2** |
| **V3** | **night 20 (tonight)** | **1** |
| **V4** | **night 18** | **⚠⚠ 3 — MUST BE A LANE ON NIGHT 21** |
| `mrna-vaccine-research` | night 19 | **2** |

> **NIGHT 21 MUST INCLUDE V4.** It is at the three-night bound. The second lane is a draw between V2 and
> `mrna-vaccine-research` (both at 2).

**Tonight's second lane (V1) was drawn AT RANDOM from the V1 / V4 tie at staleness 2**, before the spec was
written, and was not re-rolled. Not a judgement about either vector.

### 1. Sim 53 — the two-entity cohort, searched at SAMPLE level. It still does not exist in GEO

`sims/53-gsm-sample-level-two-entity-sweep/`, run by the orchestrator in the main thread while the lanes
worked. It executes night 19 §10 priority 6 and closes **Sim 51's own declared falsifier**.

- ⚠⚠ **`K-53-A1` DOES NOT FIRE. THE STALL ON `L-V14-TWOENTITY-COHORT` IS NOT LIFTED**, so
  `L-V1-CDK-BRANCHDIFF` gets no new comparator from GEO. The criterion is **`K-51-A1` unchanged** — three
  clauses, clause (c) not droppable, and a one-sample CIC arm declared *not estimable* **before** the run.
- **The nil is not a blind query: adequacy gate `K-53-G0` passes 3 of 3** (the sample-level search recovers
  `GSE245914`, `GSE248116`, `GSE60740`). 152 GSM records → 19 series; the series-level re-issue → 31 series,
  **none truncated**; 35 distinct, **9 new relative to Sim 51**, none qualifying.
- ⚠ **Sim 51's "`retmax=60` truncated two queries (136 and 167)" was a mixed-entry-type artefact**: with
  `gse[Entry Type]` the four counts are 20 / 12 / 23 / 10. Night 19's worry was right to register and is
  now closed.
- ⚠ **The near-miss, recorded so nobody runs with it: `GSE320108`** — 20 fresh-frozen tumours on ONE
  platform, with Ewing and small-round-blue-cell entries. **Sample titles are REFERRAL diagnoses, no sample
  carries a CIC label or any fusion, and it is METHYLATION, not expression.** Its paper was not read.
- ⭐ **By-product, and the night's first relay: `GSE295624`** — 293T, ectopic **HA-CIC::DUX4 ×3** and
  **HA-CIC::NUTM1 ×3** vs empty vector ×3, polyA RNA-seq at 48 h. **A GAIN-OF-FUNCTION direction this
  project had never had, and the only D2-partner arm in any resource it has used.** **Read at sample level
  BEFORE it was relayed** (ADR-0038 — the correction night 19's orchestrator earned), and sent to both
  lanes with its limit attached in advance: **293T carries SV40 large T / adenoviral E1A, so a FLAT
  *CCNE1* there is not evidence of independence.** Its two PMIDs (40463157, 41575738) are **unread by the
  orchestrator**.
- **Confidence: 0.97** the criterion does not fire on GEO as queried · **0.70** that no qualifying
  expression series exists in GEO at all (up from 0.55) · **0.00** that none exists anywhere.
  **Unsearched: SRA, EGA, dbGaP, cBioPortal, ICGC/TARGET, single-cell atlases** — and the next ones are
  controlled-access, which is a resource boundary and must be said as one.

### 2. ⚠ A defect of this night's own — a sim number, recorded not hidden

**The orchestrator dispatched the V1 lane as "Sim 50"** on the strength of night 19 §7's *"so Sim 50 is
free"*. **`sims/00-INDEX.md` says the opposite** — 49 and 50 were reserved at night 19's dispatch and
*"do not reuse 49 or 50 on a later night"* — **and the index is the authority for sim numbers.** Caught
within minutes while writing Sim 53's index row; the lane was told to rename to **Sim 54** before it had
run anything. **Night 19's handoff line and night 19's index note contradict each other; the handoff line
is the wrong one, and it is left in place with this note beside it rather than edited.** **Read
`sims/00-INDEX.md` for the next number, not a handoff sentence.**

### 3. LANE 2 — V1 Rate-Limiting (drawn at random). Sim 54, on `claude-opus-5`

`sims/54-ccne1-direction-and-provider/` · `simulation-output/v1-rate-limiting/v1-night20-summary.md`
(+ `n20/`, three specialists on `model: sonnet`). ⚠ **The lane reported that its own system prompt names
its model TWICE and INCONSISTENTLY — `claude-opus-5-6` in one environment block, `claude-opus-5` in a
later one — and recorded the discrepancy rather than picking one quietly.** The Agent tool's `model`
field is an enum, so `opus` is the only form it accepts; what it resolved to is the above.

- ⚠⚠ **`CCNE1` IS NEITHER A READ-OUT NOR AN INDEPENDENT THROTTLE, AND NIGHT 19'S PREDICTION ("read-out",
  prior 0.93) IS NOT WHAT CAME BACK.** The honest third state, which the register has no word for:
  **`CCNE1` is fusion-DEPENDENT but NOT fusion-SUFFICIENT.** Removing the fusion lowers it in two
  providers; **adding** the fusion to 293T raises it only **+0.5723** while the fusion's ETS targets move
  **+3.6 to +9.0** — and **`K-54-A2`, declared before the answer was seen, EXCLUDES the 293T ceiling**
  (`CCNE1` sits at the **30.1st percentile** of expressed genes in empty vector: ~70 percentiles of
  headroom, unused).
- ⚠ **`K-54-C1` is the leg that separates it from *POLE*: `CCNE1`'s fall on knockdown does NOT exceed a
  20-gene replication panel — 1 of 4 contrasts, against *POLE*'s 4 of 4** — robust across three panel
  definitions (1, 2, 1 of 4). **`K-54-B1`: the `CCNE1` promoter IS DUX4-occupied, 4 of 4 replicates, but
  it is the WEAKEST of five loci tested** (2.35–4.22× matched Input) — and ⭐ ***POLE* is the STRONGEST,
  17.7–64.2×, an independent corroboration of PMID 40760094's direct-regulation claim by a different
  assay class** (occupancy, where Sim 49 had abundance). **A V2/DDR datum, flagged not claimed.**
- ⚠⚠ **THE GENERALISATION IS BIGGER THAN `CCNE1`: under ectopic CIC::DUX4, NOT ONE of the 20 replication
  genes and none of `CCNE1` / `CCND2` / *POLE* / `CDK2` / `MYC` / `E2F1` clears the ±1.0 bar.** The
  fusion's direct, context-independent output is the **ETS/ETV de-repression module**; the cell-cycle
  programme is **downstream and context-dependent.** ⚠ **0.45, not higher, that this is a property of CIC
  fusions rather than of 293T / 48 h / transient transfection — one line, one timepoint, `n_patients` = 1.**
- ⚠ **`K-54-D1` DID NOT FIRE, against a declared prior of 0.90**, and the lane **does not get to call CDK2i
  a demonstrated BLUNT hazard**: in the authors' own deposited RNA-seq (`GSE291596`, tagtociclib 200 nM)
  the replication-panel median moves the **wrong way** (+0.039 / +0.208). ⚠⚠ **This does NOT refute
  PMID 42972022** — the record carries **no exposure duration at all**, transcript is not cell cycle, a
  replication panel is not a MYC signature, and the authors used top-10k + PyDESeq2 (**a different
  quantity**). **A criterion written so its expected outcome would produce a caution produced none.**
- **Two defects in its own run, recorded not fixed away:** `GSE248116_All_samples_data_counts.tsv.gz` is
  named "counts" and **is not an integer matrix** (81,453 of 578,200 values non-integer); and **free
  choice 9 was FALSE as written** — it declared "Sim 49's panel, unchanged" and the list **differed on 9
  of 20 genes**. ⭐ **The reproduction gate caught it** (`CCNE1` leg exact to 0.0000 while the panel leg
  missed by 0.028–0.138 — the ADR-0030 signature). **Sim 49's figures are NOT challenged.** **"The same
  panel as Sim N" is not a declaration; the gene list is.**
- ⭐⭐ **THE NIGHT'S MOST PHENOTYPE-RELEVANT RESULT CAME FROM THE FOOD SPECIALIST, NOT THE SIM, AND IT IS
  MEASURED WHERE THIS PHENOTYPE ACTUALLY SITS: cyclin E1 PROTEIN is high in 61.5% of unclassified
  `EWSR1−`/`CIC−` round-cell tumours vs 4.5% of Ewing and 80% of CIC-rearranged (p < 0.001)** — PMID
  **38703529**, *Ann Diagn Pathol* 2024;72:152320, **abstract re-read live by the orchestrator**. Every
  other number in the lane is driver-contingent; this one is **protein, in human tissue, in the
  fusion-NEGATIVE stratum.** ⚠ **Bounds, all of which travel with it: n = 13 unclassified / 5 CRS / 22 ES,
  ONE centre, a TMA, abstract-level `[VERIFY]`, a heterogeneous bin, FISH-only classification (14–43%
  CIC false-negative — worst case still leaves ≈32% vs 4.5%), expression is NOT dependency, and THE
  PAPER'S OWN SURVIVAL CORRELATION WAS NOT SIGNIFICANT.** **Not a K1 answer. Not an argument for a CDK2
  inhibitor.**
- **`L-V1-CDK-BRANCHDIFF` stays HELD at `CORROBORATED`, no night credited, and NO dataset is named** —
  not re-litigated, as instructed. ⚠ **But tonight makes BOTH its genes markers rather than throttles,
  which is an argument FOR the hold independent of the comparator confound.**
- **`GSE291596` opened and read at sample level** (paper: PMID **42972022**, *Commun Med* 2026 —
  orchestrator-verified). **The `NCT05252416` collision is at the TARGET, not the disease:** VELA is
  CCNE1-amplification-selected in epithelial tumours and **does not enrol this disease**; TERMINATED with
  **`whyStopped` null and no reason inferred.** CDK2 leg demoted **below BETi (F4)**. ⚠ **Which of
  `CIC01`/`CIC02` carries which fusion is NOT ESTABLISHED from the record.**
- **Preprint P1 used as a prompt only and it supports nothing**: posted **2026-12-22, not 12-30**, and the
  CIC-sarcoma CDKN2A/B literature is **SILENT** (no recurrent deletion reported; one case, PMID 27664537).
  **Agreement is BY SILENCE**; the discriminating test is runnable on disk and **was not run.**
- **12 leads, every one with a call: BLUNT 4 · PROTECT 1 · UNTOUCHED 2 · `UNEXAMINED` 5.** ⚠ **The lane
  WEAKENED its own standing hazard on V3's challenge** (CDK2i 0.55 → 0.45; arrest-class blunting is
  **concurrency- and sequence-dependent, mechanism-level**). New hazard: **resveratrol INHIBITED
  etoposide- and vincristine-induced death in three Ewing lines** (PMID 26055805, `[VERIFY]`), ~0.15
  transfer. New bound: **the dietary ARREST route is unreachable at a systemic tumour site — and it bounds
  benefit and hazard TOGETHER** (arrest needs 25–100 µM; systemic-site tissue totals ≤ ~0.2 µM-eq; the
  high values are gut-lumen/portal compartments a lung nodule does not share). ⚠ **It does NOT bound the
  non-arrest BLUNT routes, which sit 1–2 orders lower and stay live.**
- ⚠ **METHODOLOGY, and it changes the standing default: "take any attractive branch elevation to a second
  knockdown provider" is SATURATED.** Three nights, three same-direction answers, prior now ~0.93 — a
  fourth use is close to no experiment. **The discriminating tests at equal cost are (a) does the fusion
  ALONE raise it and (b) does it move beyond the proliferation programme.**

### 4. LANE 1 — V3 Hot-Patching (MANDATORY, three-night bound). Sim 52, on `claude-opus-5`

`sims/52-wee1-g2m-checkpoint-branch-provenance/` ·
`simulation-output/v3-hot-patching/v3-night20-summary.md` (+ `n20/`, four specialists on `model: sonnet`).

- ⚠⚠ **THE NIGHT'S PREMISE WAS WRONG IN BOTH DIRECTIONS, AND BOTH LANES FOUND IT INDEPENDENTLY.**
  **(a) WEE1 was NOT `UNEXAMINED` by this repository** — V3's own `v6/synthetic-lethality.md` (night 14,
  WEE1 Ewing mean −2.581, "not enriched" −0.13) and `v7/synthetic-lethality.md` (night 17, already citing
  PMID 35315355) had examined it; what had **never** been examined is the CIC-branch knockdown,
  gain-of-function and drug-response data. **(b) PMID 40760094 shows NOTHING EXPERIMENTAL ON WEE1** — it
  is a *POLE* paper restating the chain as a **background citation**. **The primaries are PMID 31329165**
  (*J Clin Invest* 2019 — `CCNE1` as a direct neomorphic target, CCNE–CDK2 dependence) **and PMID
  35315355** (*JCI Insight* 2022 — the WEE1 dependency itself). **Both abstracts read live by the
  orchestrator before `CASE-BASELINE.md` §1 was corrected.** ⚠ **An ADR-0038 defect found OUTWARD: every
  identifier resolves and every citation points where its author meant — what was wrong is a DOWNSTREAM
  RESTATEMENT promoting a background citation to a primary result, which a grep cannot find.**
- ⚠⚠ **AND THE CORRECTION CUTS AGAINST THE LEAD, which is the half to keep: PMID 35315355's own opening
  sentence calls CIC-DUX4 *"an aggressive and CHEMOTHERAPY-INSENSITIVE subset"*** — so the vulnerability
  was characterised **in the phenotype this one is not behaving like**, and `CASE-BASELINE.md` §5a
  requires a **sharp Directness down-weight ON TOP of the ~0.36 D1+D2 driver contingency.** ⚠ **Plus:
  31329165, 35315355 and 40760094 share ONE senior author and laboratory (Okimoto, UCSF) and one
  patient-derived model source (Kondo, NCC Tokyo) — NOT three independent providers**, a correlation the
  register's independence table structurally cannot see.
- **`K-52-A1` FIRES: WEE1 is PAN-ESSENTIAL, not selective** — Ewing median **−2.5664** vs pan-cancer
  −2.4852, selectivity **−0.0813** against a pre-declared −0.20 bar, **42.8th percentile**, 27/27
  dependent. **So "WEE1 is a dependency in 27 of 27 Ewing lines" is TRUE AND UNINFORMATIVE.** ⚠
  **Ewing-proxy P1 — the CIC branch has `n = 0` CRISPR** (re-verified over all 1,178 lines). **Credits NO
  night: it changes only the estimator against night 14's result, and the lane proposed `NO — same run`
  against its own interest.**
- **`K-52-C1` FIRES — the BIOMARKER half of the WEE1 model is DEAD.** *CCNE1* expression does **not**
  predict WEE1-inhibitor sensitivity anywhere: rho **+0.0238** (GDSC1, `n_both` 615), **−0.1071** (GDSC2
  MK-1775, 699), **−0.0552** (GDSC2, 691); nothing clears |rho| ≥ 0.20. ⚠ **It does NOT contradict that
  paper's finding that *CCNE1* KNOCKDOWN reduced sensitivity — "required" and "grades the response" are
  different claims.** **`K-52-B1` did NOT fire — 23 round-cell lines are screened, so this is a real
  negative and NOT a resource gap** (unlike night 16's ferroptosis block).
- ⭐⭐ **`K-52-F1` FIRES TOO, AND IT WAS RUN TONIGHT RATHER THAN DEFERRED: TP53 *mutation status* does not
  separate WEE1-inhibitor response either** — 4 comparisons, `n_both` **956 / 946**, all three classes
  (hotspot-missense / truncating / wild-type) above the adequacy gate, **nothing clears 0.30 ln-units and
  nothing reaches p < 0.05.** ⚠⚠ **It AFFIRMATIVELY DE-INTERPRETS arm C's own `TP53` mRNA hit** (−0.2213,
  `n_both` 699 — the only gene that cleared |rho| ≥ 0.20), **which was uninterpretable as p53 status
  anyway, because mRNA abundance is not p53 function and missense-mutant p53 is frequently stabilised and
  highly expressed. Do not quote that mRNA correlation in either direction.** **So BOTH proposed
  biomarkers for this axis are dead on the same resource.** ⚠ **Confidence held down to 0.80 by the lane
  itself: DepMap's `no-call` group is NOT wild-type, and that contamination biases toward the null** —
  `OmicsSomaticMutationsProfile.csv` (502 MB) is the named next source and was **NOT obtained.** ⚠ **And
  neither GDSC compound is a selective WEE1 inhibitor** (GDSC2 MK-1775 is annotated WEE1 + PLK1), so all
  three negative legs rest on **multi-target** compounds — the lane said so itself.
- ⭐ **A provenance upgrade worth adopting beyond this lane: both re-used DepMap matrices were verified
  against FIGSHARE'S OWN `computed_md5`, with a mismatch coded as a hard fail.** Two HTTP calls, and it
  catches something **no self-recorded hash can** — a release file silently replaced upstream.
- ⭐ **`K-52-D1` fires on *WEE1* and on nothing else, in the direction nobody predicted: *WEE1* transcript
  RISES on fusion knockdown (+0.909 `GSE248116`, +0.914 `IB120` — two platforms, two providers, two
  medians agreeing to 0.0053) while the WHOLE EXECUTION MODULE FALLS** (*CCNE1* −1.50/−2.62, *CDK1*
  −2.12/−3.65, *CCNE2*, *CDC25A*, *CDC25C*, *PKMYT1*, all 4/4). **So the fusion SUPPRESSES *WEE1* while
  RAISING its substrate load** — mechanistically **concordant** with a WEE1 dependence, reached from data
  neither source paper used. ⚠ **Sub-threshold on the pre-declared ±1.00 bar, WHICH WAS NOT LOWERED — the
  consistency is the finding, not the magnitude. No p-value. Transcript only: 0.80 that the DIRECTION is
  real, 0.15 that it establishes a DEPENDENCE.**
- ⚠⚠ **AND THE CROSS-LANE TEST OF THAT RESULT IS THE BEST THING EITHER LANE DID TONIGHT.** V3 asked V1 to
  run its replication-panel margin on *WEE1*; V1 did (`K-54-C2`, method extension, **credits no night**,
  reading pre-registered in the script before the genes were opened). **Result: *WEE1* rises beyond the
  panel in 4 of 4 (margin +2.21) — the simple "it's just the proliferation drop" objection is REFUTED on
  sign.** ⚠⚠ **But the alternative V1 was asked to pre-register is ACTIVELY SUPPORTED, not merely
  unexcluded: *CDKN1A* (p21) rises against the panel in 4 of 4 too (+1.48), so *WEE1*'s rise travels with
  an ARREST-RESPONSE signature — and PMID 40760094 itself reports *POLE* loss inducing p21-mediated
  senescence, so a p21 rise is the EXPECTED consequence of perturbing this network.** **The test cannot
  separate the two readings, and the arrest-response one is the more parsimonious.** ⚠ **A third fact
  nobody was looking for: *PKMYT1* runs the OPPOSITE way (−0.52 margin, 0 of 4 up) — WEE1 and its
  paralogue DISSOCIATE on fusion knockdown, so a dual WEE1/PKMYT1 agent and a selective WEE1 agent are
  NOT interchangeable readings on this branch.**
- **`K-52-E1` fires on the orchestrator's relayed `GSE295624`:** ectopic fusion does **not** lower *WEE1*
  (+0.07 DUX4 / +0.47 NUTM1) while positive controls move +3.6 to +8.4 → ***WEE1* suppression is
  fusion-DEPENDENT but not fusion-SUFFICIENT — the same shape as V1's `CCNE1` verdict, on a different
  gene.** ⚠ **Arm informational content revised 0.10 → 0.30 ONLY, on V1's ceiling probe, and not further.**
- **THE PHENOTYPE-LENS CALL, APPLIED BEFORE MECHANISM AS REQUIRED: WEE1 inhibition is `UNEXAMINED` on the
  alkylator axis with a POTENTIATING-leaning direction — and `UNEXAMINED` is NOT `UNTOUCHED`.** BLUNT
  **≤ 0.08**; potentiation in vitro ≈ 0.60; ⚠ **net knowable today ≈ 0.05**; transfer ≤ 0.2. ⭐ **The
  closest real datum is an OXAZAPHOSPHORINE one and V3 found it after V1 reported it could not:
  4-hydroperoxycyclophosphamide + AZD1775 SYNERGISTIC in four rhabdomyosarcoma lines (PMID 27324022,
  full text) — concurrent only, in vitro only, NOT ifosfamide.** ⚠⚠ **"No antagonism found" is a GAP IN
  THE LITERATURE, NOT A SAFETY DEMONSTRATION, and the sign is SCHEDULE-SET in ≥ 4 systems.** **The
  documented harm is TOXICITY, not antagonism** (DLT with platinum/irinotecan/TMZ, prolonged grade-4
  neutropenia with carboplatin in children, two azenosertib combination trials stopped for toxicity);
  **no trial of any WEE1 or PKMYT1 inhibitor with ifosfamide or cyclophosphamide exists.** ⚠ **It is
  BULK-directed — aimed at the compartment the alkylator has already cleared twice — and if the index
  tumour is *CCNE1*-low the question is MOOT rather than BLUNT; its *CCNE1*, *TP53* and *WEE1* status are
  all unmeasured.** **Net: HELD. Not killed, not promotable. Night 1 of a CORRECTED ladder.**
- ⭐ **TAZEMETOSTAT RE-VERIFIED, UNCHANGED ON EVERY LEG, and two named blocks CLOSED.** FR doc
  **2026-12367 = 91 FR 37120–37121** is still the **newest** of 8; ⭐ **night 17's `HTTP 429 ×5` block is
  closed — the raw text was read (5,708 B) and the sentence is verbatim: `DATES: Approval is withdrawn as
  of June 22, 2026.`** Reason: *"the increased rate of second primary malignancies in the confirmatory
  trial"*, 21 CFR 314.150(d). **EU: ZERO tazemetostat entries in the authorised-medicines register — there
  was never an EU marketing authorisation; each of the three orphan designations' indication STRINGS was
  read and NONE is a sarcoma.** **Three facts new tonight: (1)** a **second NDA, 213400 (Type 9)**, held
  the two FL indications and was **administratively closed at approval** and inherited by parent 211723 —
  a search on 213400 finds a closed application that could be mis-read as a surviving approval;
  **(2)** two intermediate dates (FDA–Epizyme meeting **2026-04-16**, waiver request **2026-04-20**);
  **(3)** ⚠ **a METHOD TRAP that generalises — the Federal Register API's `effective_on` field is `null`
  for this document; the effective date exists ONLY in the `DATES:` prose line, so a structured read that
  trusts `effective_on` returns "no effective date" for a withdrawal that has one.**
- ⚠⚠ **openFDA STILL LAGS, re-measured four days after night 15: label `effective_time` 20260429 with ALL
  THREE INDICATIONS still present, NDC `marketing_end_date` forward-dated to 20290430, and `drugsfda`'s
  newest submission a LABELING SUPPLEMENT OF 2024-08-13 — no 2026 submission of any kind.** **An
  openFDA-only check today would conclude the drug is marketed until 2029.** 0.70 that this generalises
  beyond tazemetostat; `Established` for this case.
- ⭐ **SYMPHONY-1 IS NOT STOPPED, which the repository did not have: `NCT04224493` (`OrgStudyId` EZH-302,
  matching the FR notice's own identifier) is ACTIVE_NOT_RECRUITING, primary completion 2027-02-13,
  completion 2029-03-01, `whyStopped` absent and NO reason inferred.** ⚠ **So the drug's APPROVAL is
  withdrawn while its CONFIRMATORY TRIAL runs to 2029 — the second-primary-malignancy signal is a signal
  from an ONGOING study, not a final read-out, and *"SYMPHONY-1 was stopped"* would be FALSE.** **No
  magnitude is quoted because none was read** (`[VERIFY]` on any rate). **The class-level argument
  (PMID 42599162, on-target EZH2 biology, `Mechanistic`, not re-fetched) conditions the whole EZH2i line
  — which is the line the MHC-I bridge was built on.** **No V3 feasibility band changes: tazemetostat was
  NEVER approved for any round-cell sarcoma.**
- ⭐⭐ **`NCT05275426` NAMES CIC-REARRANGED SARCOMA, IS COMPLETED, AND ITS RESULTS WERE POSTED
  2026-11-09 — which FALSIFIES this repository's standing claim that BTX-A51 (`NCT06414434`) is the only
  registered trial naming the disease.** Found by V3; ⚠ **a ClinicalTrials.gov TERM search MISSED it,
  because the name appears only in eligibility text — term searches under-find eligibility-only
  mentions.** **The orchestrator read the posted results so the row is READ, not `ACTION NEEDED`:**
  phase 2 LY2880070 (oral CHK1i) + low-dose gemcitabine, relapsed/refractory, **enrolment 14, COMPLETED,
  `whyStopped` absent**; the pilot cohort is *"Ewing-like sarcomas including CIC-rearranged,
  BCOR-rearranged, EWSR1::non-ETS, or DSRCT"*. ⚠⚠ **But the POSTED RESULTS CARRY ONE ARM ONLY — "Ewing
  sarcoma… EWSR1 fusion with an ETS family member": 14 started, 14 completed; primary outcome at 6 months
  PROGRESSIVE DISEASE 13 of 14, withdrawal 1 of 14; AE module 6 months, deaths 8 of 14, serious AEs 8 of
  14. NO pilot-cohort group appears anywhere in the posted results, so for the CIC/Ewing-like class this
  trial is a COVERAGE GAP, NOT A NULL** — whether anyone entered that cohort is **NOT ESTABLISHED**. **For
  the axis V3 spent the night on it is a Clinical-Trial-tier NEGATIVE read-out for a checkpoint-kinase
  inhibitor plus a replication-stress agent in relapsed/refractory EWSR1::ETS Ewing sarcoma** — small,
  single-arm, pretreated, and **gemcitabine is not an alkylator.** **Eligibility text read ONLY to say
  which diseases the trial enrols; a registry fact is never an access route** (`SCOPE.md` §4.3/§4.5).
- ⚠ **V3's standing "LEAVE V3 UNTOUCHED with one PROTECT exception" DOES NOT SURVIVE THIS PASS. Of 15
  leads: 3 BLUNT-direction · 1 PROTECT-direction · 1 UNTOUCHED · 2 HAZARD/conflicted and NOT NETTABLE ·
  3 `UNSUPPORTED` by named searches · 5 `UNEXAMINED`.** **The ONE `UNTOUCHED` is an immunological argument
  that does not touch alkylator pharmacology at all**, and the two most-developed clinical arms (p300/CBP,
  class-I HDACi) are **DIRECTION-CONFLICTED rather than safe. No alkylator datum anywhere in this vector
  is ifosfamide-specific.**
- ⚠ **It fired at its own night-17 work twice.** *(a)* **V3's own "retinoid → ALDH1A1/3A1 ↑ →
  oxazaphosphorine detoxification" arrow is `UNSUPPORTED` and the one direct test runs the OTHER way** —
  retinoic acid **LOWERED** ALDH activity and **RAISED** 4-HC toxicity (PMID 15470086, 16614850), i.e.
  sensitising; **night 17's own SPECIALIST file had it under SENSITISE and only the lead SUMMARY said
  "induces" — a lead-summary compression defect.** The hazard survives through **ALDH-independent**
  channels (BLUNT 0.30 / SENSITISE 0.20 / no net 0.50), and ⭐ **palifosfamide, which bypasses the aldehyde
  step, is the named control that would separate the arms.** *(b)* **Night 17's flat "F4" for p300/CBP is
  OVERSTATED** — "not F2" stands (no sarcoma condition on any of 7 registered studies, `whyStopped` null
  on both completed ⇒ **R0-for-sarcoma, no negative biology**), but by the layer's own definitions
  inobrodib and pocenbrodib are **F3**, and ⚠ **"no open p300/CBP trial in any solid tumour" is NOT
  SUPPORTED — `NCT06785636` (pocenbrodib, prostate) is RECRUITING.** ⚠ **`NCT03568656`'s results were
  first posted 2026-09-25 and are UNREAD.**
- **Three implementation defects in its own run, recorded (ADR-0025 §1).** The serious one: ⚠⚠ **Arm D-i
  was VOIDED BY AN INDEXING BUG on the first run** — `GSE248116` is indexed `ENSG…_SYMBOL`, so the
  positive-control sub-gate reported *ETV4*/*ETV5*/*DUSP6*/*SPRY4* as "NOT IN MATRIX". **A void-on-a-bug
  is a false negative of exactly the ADR-0034 class and would have silently deleted the night's only real
  result.** Also: **declared floor F2 is DEGENERATE on that matrix** (>10% all-zero rows ⇒ 10th percentile
  exactly 0.0) — a second labelled floor was added **and the declared one retained**; **`GPL17811` has NO
  gene-symbol column** (symbols mapped via Entrez IDs); and **`K-52-E0` in the plan is `K-52-G0` in the
  script** because the relay that created Arm E arrived after pre-registration — **content unchanged, the
  label moved, recorded rather than silently renamed.**
- ⭐ **Night 19 priority 8 PARTLY DISCHARGED: `NCC-CDS2-C1` = `CVCL_YL70` is a FIFTH CIC-DUX4-labelled
  line** (Cellosaurus, live, NCIt C165663, with a `CIC + DUX4` fusion variant cited to PMID 31898195), and
  **NOT part of DepMap** — so `GSE248116`'s `CDS1` + `CDS2` are two distinct lines with separate
  establishment papers, whereas **DepMap's two NCC lines are X1 and X3 xenograft passages of ONE case.**
  ⚠ **`n_patients = 2` is INFERRED FROM LINE PROVENANCE, NOT ESTABLISHED** (`GSE248116` carries no patient
  id — a resource gap, not a zero). **`IB120`: Cellosaurus `numFound: 0` — not in Cellosaurus at all, a
  COVERAGE GAP and never a disagreement; its label still rests on ONE provider.** ⚠⚠ **And V3 discounted
  its own best provenance result: all three NCC lines are ONE laboratory's panel and Cellosaurus's label
  derives from that lab's publications, so "two providers agree" is weaker than it looks.** ⭐ **What
  survives is why `IB120` matters: it is the ONE genuinely cross-source leg of the *WEE1* result.**

### 4b. The Metastatic Disease Specialist (`model: opus`, named explicitly) — the compartment audit, and the one re-grading of a lane's conclusion

**Artifact: `simulation-output/metastatic-disease-considerations-n20.md`** (909 lines, NEW;
`metastatic-disease-considerations-v3.md` untouched). Mandated by `agent-mandates/orchestrator.md`; it ran
concurrently with the handoff write-up, edited no register itself, spawned no helpers, and **ran no live
registry query — every trial/regulatory fact in it is attributed to V1, V3 or the orchestrator with their
timestamps and is perishable.** Grounding `openmed_ner.py --team orchestrator` **exit 0, 64 rows** (its TSV
deliberately left uncommitted in `/tmp` — Tier 4 in a Tier 1/2 directory). **21 cited PMIDs all read
first-hand, one full text; everything else `[VERIFY]`.**

⭐ **The headline is a grading, not a finding: 8 of tonight's 10 named claims are `BULK-BOUND` or are
compartment-invariant wiring statements with no therapeutic content; 1 is `COMPARTMENT-REASSIGNED`.** Its
sharpest sentence is stronger than V3's own framing — **a CRISPR gene-effect screen, an `LN_IC50` and a bulk
knockdown transcriptome are STRUCTURALLY INCAPABLE of reporting a non-dividing cell's dependency**, so WEE1
pan-essentiality, BOTH dead biomarker bridges and the arrest-class hazard are statements about the bulk and
**are not negatives in the reservoir** (stated in both directions). ⚠ **Invariance buys nothing
therapeutically and must never be quoted as "it applies to metastatic disease."**

⚠⚠ **It re-graded a night-20 conclusion of V3's — narrowed, not deleted.** V3's *"the unsolved problem is
the persister reservoir and nothing here touches it"* is **correct for the axis as V3 MEASURED it and
premature for the axis as PUBLISHED**: **PMID 43187590** (*Cell Death Dis* 2026, abstract **and** full text
`PMC13870252` read) reports WEE1 and Myt1 holding CDK1 inactive (Myt1→Thr14, WEE1→Tyr15) in **endocycling
drug-tolerant persisters created BY genotoxic chemotherapy**, with adavosertib or RP-6306 at 1 µM forcing
mitotic catastrophe. ⚠ **Bounds all READ rather than inferred: PC3 / DU145 / MDA-MB-231 carcinoma,
p53-MUTANT, in vitro only; cisplatin/etoposide/doxorubicin with ZERO occurrences of "ifosfamide" or
"cyclophosphamide"; "sarcoma" 0 times, "xenograft" 0 times; the authors state in-vivo relevance is untested
→ Directness P3, transfer confidence 0.15.** ⚠ **Its abstract's "p53-independent" means signalling INSIDE
the state, NOT the cell's p53 status — do not quote it otherwise.**

⭐⭐ **It reframes the *TP53* join three lanes want.** The endocycling route needs a p53-deficient cell, and
in this family ***TP53* differs BY COMPARTMENT**: **5.1% pathogenic in localized Ewing at diagnosis** (PMID
41183255, COG **AEWS18B1-Q**, prospective, n = 351) versus **documented SELECTION of *TP53*-altered clones at
relapse** (PMID 42981545, Euro Ewing 2012 + CombinaiR3, **347 patients / 991 samples**). **So a DepMap or
pan-cancer join — V3's `[FH-N20.5]`, already partly executed tonight as `K-52-F1` — answers the BULK question
only: confidence it resolves the reservoir question 0.10.** ⚠ Both cohorts are `FET::ETS` Ewing (P1) and the
index phenotype would be **excluded from both by its own fusion-negative status**.

🔴 **ONE new BLUNT-direction call, and it lands on V1's and V3's SHARED PREMISE rather than on a compound:**
every "throttle the programme" lever (BETi, p300/CBPi, CDK9, degraders, ASOs) works by lowering fusion
output, and **in this family that is a published, single-cell-characterised route INTO dormancy** (PMID
34997546: siRNA against `EWSR1/FLI1`, two dormant populations, ~1% dormant-like and 2–4% stem-like cells in
an exponentially proliferating line *and* in xenografts, prolonged-dormant survival via **FAM134B-dependent
autophagy**, re-entering cells MORE stem-like). **BLUNT-direction 0.30 / no net 0.60 / sensitise 0.10;
`UNEXAMINED` as a tested interaction.** ⚠ **NOT an argument against those agents** — a smaller dormant
reservoir may beat a large cycling tumour and **nothing measures the trade** — and ⭐ **hazard and lever share
one denominator: on ~0.60 of the posterior there is no fusion to suppress.**

**A named absence, and the most reusable thing in the file (ADR-0026 form, four searches named with dates):**
**ZERO dormancy / persister / quiescence / MRD studies exist in CIC-rearranged or fusion-negative round-cell
sarcoma — 67 CIC-metastasis records checked programmatically — and endocycling has never been looked for in
ANY round-cell sarcoma.** In the Ewing family there are **exactly three on-point papers, all cell-line-based**
(36148888 slow-cycling chemoresistant cells; 34997546 above; 30131386 a CDK4/6i **inducing quiescence**).
**Every dormancy datum in this family is in `EWSR1::FLI1` Ewing — none in a CIC or fusion-negative tumour.**

⭐⭐ **Two resources it names that nobody had flagged:** **PMID 36394520** — in Ewing, **MATCHED primary and
metastatic tumours from the same patient differ in replication stress, WEE1 level and inhibitor
sensitivity**, which is the direct answer to "does metastatic biology change this axis" and on this axis it
measurably does (matched-pair *n* not stated); and **PMID 41813675** (*Nat Commun* 2026) — a **170-sample /
74-patient primary–relapse–metastasis proteomic atlas, >10,000 proteins**, i.e. a named human dataset for
**the protein falsifier both lanes said they could not run**. ⚠⚠ **NOT OPENED: reusability and gene coverage
NOT ESTABLISHED; PRIDE / ProteomeXchange / the data-availability statement not searched.** Also upgraded:
**fusion-agnostic ctDNA MRD in this family is `Clinical-Trial`, not `Mechanistic`** (PMIDs 42743455 — COG
AEWS1221 + LEOPARD, 140 localized / 255 metastatic, baseline ctDNA HR 2.36 and 2.15 — and 42981545), ⚪
**UNTOUCHED earned**, with ⚠⚠ **prognostic stratification in a trial cohort NOT a monitoring recommendation
for anyone** and `None direct` in CIC.

⚠ **Corrections it made, including to itself.** **Both lanes used PMIDs 28619757 and 36603130 for the
arrest-then-release schedule argument and both are P2, NOT P1** — 28619757 is `SK-LMS1` leiomyosarcoma +
`HT-1080` fibrosarcoma with a leiomyosarcoma PDX, 36603130 is pan-sarcoma naming no round-cell subtype; ⭐
the same check returns a real denominator, **50% of 1,043 sarcoma specimens Rb-positive, and `RB1` status in
THIS class is UNMEASURED and has not been named by any lane.** **PMID 42355429's "metastatic Ewing signature"
is lung surfactant proteins and secretoglobins from resected lung metastases** — a contamination trap any
future primary-vs-met contrast must pre-declare against (ADR-0030). **PMID 42865994 does NOT clear the
layer's `[VERIFY]` on GPX4 "disjointness"** — its cells are bulk lines (⭐ but `FSP1` as a response modifier
and GPX4 **degraders** are new here). **And its own: the CIC query was first run capped at `--retmax 40`,
re-run at 300 gives 67 — recorded, not silently fixed (ADR-0025 §1); the *TP53* search returned its cap and
is truncated.**

**Phenotype lens, 12 items:** BLUNT-direction 1 · PROTECT-direction 2 · **UNTOUCHED (earned) 2** ·
direction-conflicted/not-nettable 1 · `UNSUPPORTED` 1 · **`UNEXAMINED` 4** · methodology 1. **Could not
establish:** which state this phenotype's reservoir occupies (**0.00 established**; `CASE-BASELINE.md` §4's
slow-cycling model now **0.55, down from an implicit near-certainty**), whether CIC-DUX4 knockdown induces
dormancy (0.30), any protein measurement, *TP53* and `RB1` in this class.

**Its relays, carried here rather than re-numbered into §5** (they arrived after those eleven were closed):
**→ V3**, its `[FH-N20.4]` is better supported on mechanism than 0.20 and weaker on transfer, and **its
cheapest falsifier has a flaw — CFSE tracks cell DIVISION, not DNA replication, so an endocycling cell
retains the dye exactly like a quiescent one; ploidy on the label-retaining fraction is the discriminator.**
**→ V4 (mandatory night 21), three items are its:** abemaciclib's **interferon / antigen-presentation**
response in Ewing models (an arrest-class agent carrying a V3→V4 bridge, unnoticed by both lanes); PMID
41813675's neutrophil-vs-macrophage/T-cell prognostic associations across primary/relapse/metastasis; and
v3's unchanged **MHC-I-low vs doubly-cold** fork. **→ orchestrator**, flagged and explicitly **NOT proposed**:
autophagy/`FAM134B`, `FSP1` and polyamine-depletion ferroptosis **map onto none of the four fixed vectors** —
candidate supplementary-team material, **never a fifth vector (golden rule 8), and a team needs the user's
agreement.** **Decision taken: a row WAS added to `docs/13-artifact-index.md`** (it previously referenced
`metastatic-disease-considerations.md` generically) — the specialist left that call to the orchestrator.

### 5. The guild — eleven relays, carried by the orchestrator, and they changed both lanes

**The lanes still cannot message each other** (ADR: an Orca worker takes no `model` override; the Agent
tool does, and naming Opus was mandatory tonight). **The orchestrator relayed, and READ EVERY DATASET AT
SAMPLE LEVEL BEFORE NAMING IT** — ADR-0038, the correction night 19 earned.

1. **→ both lanes: `GSE295624`**, found by Sim 53 and **read at `targ=gsm` first**: 293T, 3 × EV /
   3 × HA-CIC::NUTM1 / 3 × HA-CIC::DUX4. ⭐ **A gain-of-function DIRECTION this project had never had, and
   the only D2-partner arm in any resource it has used.** **Its limit was stated BEFORE either lane
   opened it** — 293T's SV40 large T / E1A background, so **a flat cell-cycle result is NOT evidence of
   independence** — and **both lanes carried that caveat into their pre-registration.** ⭐ **V1 read the
   column mapping from GEO's `Library name:` field; V3 INFERRED it from its positive-control gate; the
   SOFT file states neither and the two agree.** **Same data on the same night is not a second night, and
   V3 explicitly left `CCNE1` to V1 rather than computing it twice.**
2. **→ V3, from V1: the WEE1 CITATION-CHAIN correction** (§4). **Verified by the orchestrator from NCBI
   before it was carried**, and it **cuts against the lane it was sent to** — the chemo-insensitive
   framing and the one-laboratory correlation are both discounts on V3's own lead.
3. **→ V3, from V1: `GSE248040` is a p300/CBP resource on V3's axis** — a p300 ChIP in a CIC-DUX4 line,
   H3K27ac under siCTRL/siQ/siS, and H3K27ac/H3K4me1/me3 in **three primary CIC tumours**. ⚠ **Two
   cautions carried with it: its paper (PMID 38275898) contains ZERO mentions of BRD4, EZH2 or CDK4 — so
   it supports a p300 claim and not the BET/EZH2/CDK4 claim an Era-A file attached to it — and there is
   NO DUX4 ChIP in the primary tumours.** **V3 pre-registered the H3K27ac read and did NOT run it.**
4. **→ V3, from V1: `CCNE1` is fusion-dependent but not fusion-sufficient** → **V3 WITHDREW its own phrase
   *"driver-contingent BY CONSTRUCTION"* as too strong and adopted V1's wording.** ⭐ **A lane revising its
   framing on another lane's data, mid-night.**
5. **→ V3, from V1: PMID 38703529** (cyclin E1 protein in the fusion-negative stratum) → ⚠ **V3 took it
   and REFUSED to let it revive its own dead biomarker: *"the IHC WIDENS THE REACH OF A BIOMARKER MY OWN
   NIGHT KILLED — a wider null is still a null."* It changes REACH, not efficacy.** ⭐ **And it RESOLVES a
   tension rather than creating one: transcript falling on knockdown and protein high in 61.5% of
   fusion-NEGATIVE cases both hold if cyclin-E1-high is reached by more than one route** — V1's
   conclusion, from protein in tissue instead of transcript in lines.
6. **→ V1, from V3: PMID 27324022, the oxazaphosphorine × WEE1i combination study V1 reported it could
   not find** → V1's *"shown: 0.0 — nobody has run it"* narrowed to **"not with ifosfamide, not in this
   class, not in vivo."**
7. **→ V1, from V3: the arrest-vs-abrogation split is a DIRECTION, NOT A RULE** — reversible G1 arrest
   **SENSITISED** Rb-positive sarcoma cells to a WEE1 inhibitor after release (PMID 28619757, 36603130),
   and a **WEE1/Myt1-dependent ENDOCYCLING persister state** exists (PMID 43187590), ⚠ **so the residual
   reservoir may not be G1-quiescent at all.**
8. **→ V1, from V3: PMID 32109375's direction** → **V1 AMENDED ITS OWN STANDING HAZARD rather than
   defending it** (CDK2i 0.55 → 0.45; the paper must not be cited for blunting without its concurrency
   qualifier). **The orchestrator checked that abstract itself and annotated `salvage-0001`'s `S-A3` box
   as FLAGGED, NOT RETRACTED:** the *"not expected to cooperate"* sentence is the paper's **stated prior
   expectation**, and its reported result is **cooperation when sequenced AFTER a taxane**, with the
   homologous-recombination mechanism being the mechanism of that cooperation. ⚠ **So night 19 §4's
   "BLUNTS on all four legs" OVER-COUNTS — the HR leg does not point toward blunting.** **V4 owns that
   row and is mandatory on night 21.**
9. ⭐⭐ **→ V1, from V3: RUN MY TEST ON MY OWN RESULT** — the replication-panel margin on *WEE1*. **V1 ran
   it (`K-54-C2`), pre-registered the reading, and returned an answer that is half vindication and half
   problem** (§4). ⭐ **A lane asking another lane for the test most likely to undermine its own finding is
   the single best thing in this night's record.**
10. **→ V3, from the orchestrator: `NCT05275426`'s posted results READ** (§4), so the row closes as read.
11. **→ both lanes: `GSE248117` is a SUPERSERIES of `GSE248040` + `GSE248116`** — **night 19 §10.5's "98
    further samples" DOES NOT EXIST**; the number double-counts a parent against its own children. **V1
    found it, the orchestrator confirmed it at sample level (54 = 44 ChIP + 10 RNA, and those 10 are the
    already-read samples), and both lanes dropped the item.** ⚠ **V3 added: 4 of `GSE248116`'s 10 samples
    are the dGBP1 p300-DEGRADER arm, so the fusion-knockdown design is 4 contrasts over 2 lines — anyone
    citing "GSE248116, n = 10" for a knockdown result over-counts by more than half.**

### 6. Decisions this lane took without asking, with the alternative named

| Decision | What was taken | The alternative |
|---|---|---|
| **The handoff said Sim 50 was free; `sims/00-INDEX.md` said it was reserved** | **The INDEX won: V1 renumbered 50 → 54 before any computation ran, and the contradiction is recorded in §2 rather than edited away** | Trusting the handoff sentence, producing a second Sim 50 and an ambiguous citation forever |
| **Two lanes needed Opus while the orchestrator ran on Fable** | **`model: opus` named explicitly in both Agent spawns**, and each lane asked to report the model ID its own prompt carries | Omitting `model`, which silently inherits Fable — the one failure mode the night was told to avoid |
| **The skill files still carry the retracted tazemetostat date and FISH range, for a third V3 pass** | **Staged at `handoff/pending-claude-dir-n20/` — three files, four strings, each byte-identical otherwise, with a `diff` instruction and a `cp` list.** ✅ **Since applied into `skill-mandates/sarcoma-contract.md`, `-vector-context.md` and `-orchestrator-intake.md` (ADR-0041, 2027-01-01); the staging directory was removed the same afternoon, after all four strings were verified live there** | Editing `.claude/` (impossible unattended) or recording the defect a fourth time and changing nothing |
| **`CASE-BASELINE.md` §1 attributed the WEE1 chain to the wrong paper** | **Corrected in place with the original preserved, after reading both primaries live** — and then ⚠ **the correction box's OWN first version was struck the same night**, because it repeated night 19's false claim that no vector had examined WEE1 | Leaving a Tier-1 file pointing at a background citation, or "fixing" it from the lane's report without reading the sources |
| **Sim 53's clause (c) failed again, and `GSE320108` was one clause from qualifying** | **`K-53-A1` reported as NOT FIRING, and the near-miss written up so nobody runs with it** | Dropping a clause so the sweep would fire — the ADR-0034 failure mode, declined for the second night running |
| **V3's `NCT05275426` row arrived as `ACTION NEEDED` with posted results unread** | **The orchestrator read the results itself and relayed them, so the row closes as READ with a coverage gap named** | Carrying "the single highest-value unread item of night 20" into night 21 unread |
| **Both lanes' best results are negatives that fired against their own leads** | **Reported as the headline, in the direction they point** | Leading with the one positive (cyclin E1 protein), which is one night old and from a single provider |

### 7. K1 — unresolved for a NINETEENTH consecutive night

**Immune-infiltrate data on the index phenotype still does not exist, and nothing tonight touches it.**
⚠ **Tonight's cyclin E1 protein result is NOT a K1 answer either** — it is a marker in the fusion-negative
stratum, not immune infiltrate — and ⚠ **V4 was NOT A LANE TONIGHT, so every V4-dependent axis is
`UNEXAMINED` BY NAME, not null.** **Say it again on night 21, where V4 is mandatory.**

### 8. For night 21 — in priority order

1. ⚠⚠ **V4 IS A MANDATORY LANE** — three-night bound (§0). **The second lane is a V2 /
   `mrna-vaccine-research` draw at staleness 2.** **V4 arrives with a specific item: `salvage-0001`'s
   `S-A3` BLUNTS call, whose HR leg this night flagged as pointing the OTHER way** (§5 relay 8). **It is
   V4's row; read PMID 32109375 in full, and PMIDs 22751436 / 22733811, before changing anything.**
   ⭐ **And the Metastatic Disease Specialist handed V4 THREE more (§4b): abemaciclib's interferon /
   antigen-presentation response in Ewing models — an arrest-class agent carrying a V3→V4 bridge that BOTH
   lanes missed; PMID 41813675's neutrophil-vs-macrophage/T-cell prognostic associations across primary,
   relapse and metastasis; and v3's unchanged MHC-I-low-vs-doubly-cold fork.**
2. ⭐ **THE CHEAPEST OPEN TEST IS NOW THE ONE THAT SEPARATES ARREST-RESPONSE FROM DIRECT REGULATION.**
   *WEE1*'s rise travels with a p21 rise (§4). **The discriminating experiments, both runnable on bytes
   already fingerprinted: DUX4 occupancy at the *WEE1* locus in `GSE248040`** (one window, the bigWigs are
   in Sim 54's `MANIFEST.md`), **and an equal-magnitude arrest imposed by an unrelated route.**
3. ⚠ **The `TP53` join was ALREADY RUN tonight — do NOT re-run it as new work.** `K-52-F1` fired
   (§4): TP53 **mutation status** does not separate WEE1i response, `n_both` 956/946. **What is left is
   one specific thing: the `no-call` group is not wild-type, and `OmicsSomaticMutationsProfile.csv`
   (502 MB) — the named next source — was NOT obtained.** ⚠ **This still meets night 19's V2 result from
   the other side** (the HSP90/ACSL4/Nrf2-HO-1 call is BLUNT-capable where TP53 is null, and V2 named TP53
   status in this class as something it could not establish) — **but note what tonight's result does and
   does not do for V2: it is a PAN-CANCER drug-response negative, and TP53 status IN THIS TUMOUR CLASS
   remains NOT ESTABLISHED. The join cannot establish it, and nothing tonight did.**
   ⚠⚠ **AND THE METASTATIC SPECIALIST REFRAMED WHAT THE JOIN IS WORTH AT ALL (§4b): *TP53* in this family
   DIFFERS BY COMPARTMENT** — 5.1% pathogenic in localized Ewing at diagnosis (PMID 41183255, COG, n = 351)
   versus **documented selection of *TP53*-altered clones at relapse** (PMID 42981545, 347 patients / 991
   samples). **A DepMap or pan-cancer join answers the BULK question only; confidence it resolves the
   reservoir question is 0.10.** **So do not spend a night buying the 502 MB profile in the belief that it
   settles the persister question — it settles the bulk question more completely, which is a smaller
   prize than it looked at midnight.**
4. **`NCT03568656`'s results, first posted 2026-09-25, are UNREAD** — a p300/CBP study, on V3's axis.
5. **Read `GSE248040`'s H3K27ac under siCTRL vs fusion knockdown at the *WEE1* / *PKMYT1* / *CCNE1* loci
   and at *HLA-B* / *NLRC5* / *TAP1* / *PSMB8-9*** — V3 pre-registered it and did not run it. ⚠ **No DUX4
   ChIP exists in the three primary tumours.**
6. **PRAME still needs its second night, and it must be a PRESENTATION night** (night 19 §10.4) — **the
   collision with `L-V4-IFN-INPUT` is the thing to test, not to restate.** V4 is the lane for it.
7. **`findings-ranking.md`'s MCL1 feasibility cell STILL needs a human** — carried unmet from nights 17,
   18 and 19. ⚠ **Night 20 did NOT invent a band either**, and the night-19 note naming what would fill it
   stands.
8. **Cross-check `IB120` against Cell Model Passport, ATCC and DSMZ** — Cellosaurus does not carry it
   (§4). **`TE441T` remains UNRESOLVED** between Cellosaurus and DepMap.
9. **The two-entity cohort: GEO is now CLOSED at both series and sample level** (§1). **The next sources
   are SRA, EGA, dbGaP, cBioPortal and ICGC/TARGET — and the next ones are CONTROLLED-ACCESS, which is a
   RESOURCE BOUNDARY and must be said as one, never as "no dataset exists".**
10. ⭐ **Adopt V3's provenance upgrade project-wide: verify a re-used remote object against the
    REPOSITORY'S OWN published checksum** (figshare `computed_md5` for DepMap), not only against a hash we
    recorded ourselves — two HTTP calls, and it is the only way to catch a release file replaced upstream.
    **A candidate ADR if a second night finds it useful; not written tonight.**
11. ⭐⭐ **NEW, and the cheapest thing the metastatic lane opened (§4b): the *WEE1* rise as a
    DORMANCY-ENTRY signature, runnable on `GSE248116` plus the dGBP1 arm with a dormancy panel
    pre-declared from PMID 34997546 BEFORE the run (ADR-0030).** ⚠ **And a flaw in the falsifier V3 named:
    CFSE tracks cell DIVISION, not DNA replication, so an endocycling cell retains the dye exactly like a
    quiescent one — DNA content / ploidy on the label-retaining fraction is the discriminator.**
12. ⚠ **A provenance repair both lanes owe: PMIDs 28619757 and 36603130, carried by V1 and V3 for the
    arrest-then-release schedule argument, are leiomyosarcoma / fibrosarcoma / pan-sarcoma — P2, not P1
    (§4b).** ⭐ **The same check hands night 21 a real denominator: 50% of 1,043 sarcoma specimens are
    Rb-positive, and `RB1` STATUS IN THIS TUMOUR CLASS IS UNMEASURED AND HAS NOT BEEN NAMED BY ANY LANE**
    — a candidate for `biomarker-voi-stratification.md` rather than for a vector.
13. **The protein falsifier both lanes called their biggest gap now has a NAMED human resource: PMID
    41813675, 170 samples / 74 patients across primary, relapse and metastasis, >10,000 proteins.** ⚠⚠
    **NOT OPENED — reusability and gene coverage NOT ESTABLISHED, and PRIDE / ProteomeXchange / the
    data-availability statement were not searched. Treat a missing gene there as a COVERAGE GAP (ADR-0026),
    never as a null.**
14. **Runnable and not run, from V1's own red-team pass: per-tumour CDKN2A against the detection floor**
    (the P1 discriminating test, data on disk), and ⚠ ***CCNE1* COPY NUMBER was never searched at all** —
    it belongs to no current vector.

### 9. ⚠ Do NOT do these

- **Do not report D1 as leading, and do not write "not CIC-DUX4"** (~26% still holds).
- ⚠⚠ **Do not cite PMID 40760094 for the WEE1 dependency or for the *CCNE1* → G1/S → WEE1 chain.** It
  restates them as background. **Cite PMID 31329165 and 35315355** — and **never without the
  chemo-insensitive framing and the one-laboratory correlation.**
- ⚠⚠ **Do not call `CCNE1` a driver-contingent read-out, and do not call it an independent throttle.** It
  is **fusion-dependent but not fusion-sufficient**, and its knockdown fall **does not exceed the
  proliferation programme** (1 of 4).
- ⚠⚠ **Do not flatten `CCND2`, *POLE* and `CCNE1` into one sentence.** `CCND2` **never fell in `IB120`**
  (+0.0926, still unexplained); *POLE* fell in both providers **and** beyond the panel **and** is the most
  occupied locus; `CCNE1` does neither of the last two. **Three results, three shapes.**
- ⚠ **Do not read *WEE1*'s rise on fusion knockdown as established direct regulation.** **p21 rises with
  it**, the arrest-response reading is the more parsimonious, and **the bar was sub-threshold and was not
  lowered.**
- ⚠ **Do not treat "no published WEE1i × alkylator antagonism" as a safety finding.** It is a **gap in the
  literature**, the sign is **schedule-set in ≥ 4 systems**, and the documented harm is **toxicity**.
- ⚠⚠ **Do not quote Sim 52 arm C's `TP53` mRNA correlation (−0.2213) in EITHER direction.** mRNA
  abundance is not p53 function, and `K-52-F1` — TP53 **mutation status**, `n_both` 956/946 — found no
  separation at all. **And do not read `K-52-F1` as establishing TP53 status in this tumour class: it is a
  pan-cancer drug-response negative and that status is still NOT ESTABLISHED.**
- ⚠ **Do not read any of Sim 52's three WEE1 drug-response legs as being about a SELECTIVE WEE1
  inhibitor** — GDSC2's MK-1775 is annotated WEE1 + PLK1, and all three rest on multi-target compounds.
- ⚠⚠ **Do not say SYMPHONY-1 was stopped** — `NCT04224493` is ACTIVE_NOT_RECRUITING to 2029 — and **do not
  quote a second-primary-malignancy rate: none was read.**
- ⚠ **Do not check a withdrawal of approval against openFDA.** Three endpoints still carry the drug as
  marketed to 2029, six months on. **Go to the Federal Register — and do not trust its `effective_on`
  field, which is `null` here.**
- ⚠⚠ **Do not cite `NCT05275426` as evidence in CIC-rearranged sarcoma.** Its posted results carry **one
  EWSR1::ETS Ewing arm only**; for the Ewing-like/CIC class it is a **coverage gap, not a null.**
- ⚠ **Do not cite PMID 32109375 for CDK4/6i "blunting" without the concurrency qualifier** — and do not
  repeat night 19 §4's "BLUNTS on all four legs" as written.
- **Do not say `GSE248117` holds 54 further samples, and do not plan work on "98 further samples."** It is
  a **SuperSeries**. **Do not cite "GSE248116, n = 10" for a knockdown result** — 4 of the 10 are the
  p300-degrader arm.
- ⚠ **Do not cite `GSE279467` as a fusion-knockdown resource** (night 19) — it is **siPOLE**.
- **Do not reuse Sim 50 as a directory number** (§2), and **do not re-run Sims 45, 46, 47, 49, 51, 52,
  53 or 54.**
- **Do not quote cyclin E1's 61.5% without n = 13, the single provider, the FISH false-negative objection
  and the paper's OWN non-significant survival correlation.** **Expression is not dependency.**
- **Do not quote fish oil / 16:4(n-3)'s 0.85 without its 0.20 transfer bound**, or
  `L-V1-POLYPHENOL-EXPOSURE-DROP`'s 0.90 without its ≤ ~0.10.
- ⚠ **Do not cite ATBC / CARET / SELECT as evidence about an ALKYLATOR RESPONSE.** They measured
  **incidence** endpoints.
- ⚠⚠ **Do not count PRAME and the IFN-axis deficit as two facts**, and **do not treat PRAME or cyclin E1
  as a K1 answer.**
- **Do not read "WEE1 is a dependency in 27 of 27 Ewing lines" as selectivity** — it is **pan-essential**,
  42.8th percentile, and **Ewing-proxy P1: the CIC branch has `n = 0` CRISPR.**
- **Do not credit a night for a reproduction gate** (`K-54-C0`, `K-54-C2`, `K-52-A1`'s estimator change).
- **Do not spend budget on archive.org.** Thirteenth consecutive nil.
- **Do not `git add -A` while lanes are running** (night 19).

### 10. Verification and tooling record (2026-12-30, night 20)

**Read live this session — by the ORCHESTRATOR:** PMIDs **31329165**, **35315355**, **40760094** (the WEE1
chain, before correcting `CASE-BASELINE.md`), **38703529** (cyclin E1 IHC), **42972022** (the CDK2/CDK9
paper), **27324022** (the RMS combination study — PMID, title and subject only; the result is V3's
full-text read), **32109375** (the `S-A3` direction flag); **`NCT05275426`** including its **posted
results**; GEO at sample level for **`GSE295624`, `GSE295625`, `GSE320108`, `GSE223546`, `GSE248040`** and
the **`GSE248117` SuperSeries relations**. **By V3:** the **Federal Register** API and the **raw document
text**, three **openFDA** endpoints, three **EU Community Register** pages plus four URL variants,
**`NCT04224493`**, **`NCT06785636`**, **`NCT06403436`**, **`NCT04068597`**, **`NCT03568656`**,
**Cellosaurus** for `NCC-CDS2-C1` and `IB120`, and ~20 PubMed queries / 95 registry records on the WEE1
axis. **By V1:** **9 PMIDs**, UCSC hg19 TSS coordinates, Ensembl REST, ClinicalTrials.gov v2
(`NCT05252416`, `NCT05905341`, `NCT06414434`), and **`GSE291596` / `GSE248040` / `GSE248117` at sample
level**.

**Sims: 52 (V3), 53 (orchestrator), 54 (V1).** Real data throughout — DepMap 24Q4, GDSC1+GDSC2 27Oct23,
`GSE248116`, `GSE60740`/GPL17811, `GSE295624`, `GSE248040` (8 bigWigs by **remote range read**),
`GSE291596`, NCBI E-utilities, Cellosaurus. **ADR-0027 fingerprints where the object is a query response
(Sim 53: 23 reads, all HTTP 200, no 429 this run); sha256 where a file was fetched.** **Estimator,
thresholds, detection floor and pseudocount declared in each script before its run (ADR-0030); every
adequacy gate evaluated FIRST (ADR-0034).** ⚠ **Five implementation defects recorded across the two sims
and none fixed away** — including **a void-on-a-bug that would have deleted V3's only real result** and
**a false free-choice declaration caught by V1's own reproduction gate.**

**Grounding:** Sim 53 **exit 0, 29 rows**; Sim 54 **exit 0, 122 rows**; Sim 52 run. ⚠ **The bare-gene-symbol
coverage gap recurs for a FOURTH consecutive night** — `CDK2`, `POLE`, `WEE1`, `MYC`, `RB1`, `CCND2` and
the four double-colon fusion names return no clean span, while spelled-out forms and every chemical
ground fine. **No score was invented anywhere.** **`research_models.py` was NOT RUN by either lane** —
night 19 saw it fail in both directions in one night, and every load-bearing abstract was read directly
from NCBI instead.

⭐ **A provenance habit worth keeping, introduced by V3: both re-used DepMap matrices were checked
against figshare's own `computed_md5` with a mismatch coded as a HARD FAIL** — which catches an upstream
replacement that a self-recorded hash cannot. **V3's own citation audit: 17 of 17 PMIDs verified live,
17 of 17 titles consistent with the claim attached, ZERO fabrications — and four claims were WEAKENED by
that audit while none was upgraded.**

**Registers:** both lanes handed over **ready-to-paste `PROPOSED REGISTER ROWS` / `PROPOSED
FINDINGS-RANKING ROWS` / `PROPOSED SIM INDEX ROW`** sections **and edited none of those files themselves**
(the lanes ran concurrently). **V1 proposed 8 register rows and 13 ranking rows; V3 proposed 14
and 15** — `findings-ranking.md` gains **§V with 28 rows**, every one carrying a
blunt/protect/untouched call or `UNEXAMINED`, and `leads-register.md` gains **22 rows** in two
lane sections. ⭐ **THREE of V3's rows are proposed BY THE LANE ITSELF as crediting no night**
(`L-V3-WEE1-PANESSENTIAL`, an estimator-only change against night 14; `L-V3-WEE1-ARREST-CONFOUND`, a
method extension on already-read data; and the `IB120` control reproduction) — **against its own
interest, and the orchestrator upheld all three.** ⚠ **A defect of the orchestrator's own, recorded in
the register beside the corrected text (ADR-0025 §1): the sentence this orchestrator first wrote above
those rows was wrong on THREE counts** — it said `NO — same night` where the register's phrase is
`NO — same run`, it described `L-V3-IB120-ONE-PROVIDER` as a reproduction control when it is a labelling-
provenance row, and it said two rows where there are three. **It was caught by the `model: sonnet`
bookkeeping helper that applied the rows, which flagged four problems with it rather than pasting it
silently** — the second night running that a mechanical helper has caught a reasoning agent's error. The
orchestrator applied them. **`CASE-BASELINE.md` §1 corrected (twice, the second time against its own first
wording); `salvage-0001`'s `S-A3` annotated as FLAGGED not retracted; three skill files staged for the
owner.** **Nothing was promoted. No lead reached three independent high-confidence nights. The two
`OWNER-READY` rows were not re-run and are unchanged — both remain negative results and design
constraints.**

⭐ **The usage guard measured against a FABLE orchestrator for the first time — and it works unchanged.**
`check.sh` was **not** modified. Its `/usage` parse found both lines it needs (`session=30% week=11%
day=7of7 threshold=70%` at 09:22, logged to `usage.log`, no `wrapped-up` marker written), so the third
`Current week (Fable)` line that nothing parses **did not break anything** — it is simply ignored, and the
weekly gate it feeds off is the all-models line, which still exists. **Two things worth knowing for a
future night:** (1) `check.sh` has a `#!/bin/zsh` shebang and uses zsh's `print -r --`, so invoking it as
`bash check.sh` fails at line 22 with `print: command not found` — run it as `zsh check.sh` or by path,
never under `bash`; (2) the AFFORD clamp is inert on **day 7 of 7** (`DAYSLEFT = 1` ⇒ AFFORD ≈ 391), so
tonight's threshold was the plain 70% cap and the weekly safety net was never exercised — its stale 4.4
ratio (flagged in the script's own comment) **remains unmeasured on the new plan.** ⚠ **A Fable
orchestrator is markedly cheaper per unit of work than night 19's:** the session line sat flat at **26%
for the 40 minutes** covering both lanes' reconciliation and only reached **30%** after it, against a 70%
budget — **night 20 finished at well under half its allowance.**

**BREAKTHROUGH CANDIDATES (night 20, 2026-12-30): none.** **Both lanes' headline results are NEGATIVE and
both fired against the lane that proposed them.** V1 predicted *"read-out"* for `CCNE1` at a declared prior
of **0.93** and got neither that nor independence — **fusion-DEPENDENT but not fusion-SUFFICIENT**, with its
knockdown fall **not separable from the generic replication programme** (1 of 4 vs *POLE*'s 4 of 4) and its
promoter the **weakest-occupied of five loci**; and its pre-registered CDK2-inhibitor arrest signature
**did not appear against a prior of 0.90**, so the lane **does not get to call CDK2i a demonstrated
hazard.** V3 found the night's own premise **wrong in both directions** — WEE1 was **not** unexamined by
this repository, and **PMID 40760094 shows nothing experimental on WEE1** — then killed **the biomarker
half of the WEE1 model** (`CCNE1` does not predict WEE1i sensitivity, |rho| ≤ 0.107 at `n_both` 615–699),
showed **WEE1 is pan-essential rather than selective**, and **held** its own best finding after asking V1
to run the test most likely to undermine it: ***WEE1*'s rise on fusion knockdown survives the proliferation
panel, but p21 rises with it, so the arrest-response explanation is SUPPORTED, not excluded.** **Its one
clinically-shaped lead carries TWO independent discounts** — the ~0.36 driver contingency **and** a sharp
Directness down-weight for having been characterised in the **chemotherapy-insensitive** phenotype — **and
its three source papers are one laboratory.** The one positive, **cyclin E1 protein in 61.5% of
fusion-NEGATIVE round-cell tumours (PMID 38703529)**, is **ONE NIGHT OLD, n = 13, a single centre, a TMA,
abstract-level, a MARKER and not a therapy, and the paper's own survival correlation was NOT
significant.** **`L-V1-CDK-BRANCHDIFF` stays HELD at `CORROBORATED`** — and tonight makes both its genes
**markers rather than throttles**, which is an argument for the hold. ⚠⚠ **And the Metastatic Disease Specialist graded 8 of the 10 claims BULK-BOUND — a CRISPR screen, an `LN_IC50` and a bulk knockdown transcriptome cannot report a non-dividing cell's dependency — so tonight's clean negatives are negatives IN THE BULK and say nothing about the reservoir; it also added the night's only new BLUNT-direction call, on V1's and V3's SHARED premise rather than on any compound (lowering fusion output is a published route INTO dormancy, 0.30, `UNEXAMINED` as tested).** **Nothing here should reach the
owner.** Full reasoning: night 20 §10 and §4b.

---

## Night 19 — 2026-12-30 (lanes chosen by STALENESS: **V2** mandatory, **`mrna-vaccine-research`** drawn at random)

**Branch `AmmarArnt/nightly-research-n19`, cut fresh from `origin/main` at `4cf1ca5`** — which carries
night 18 (#66), the two salvage PRs (#67, #68), the agent-definition split into loader stubs +
`agent-mandates/` (#69, #70), the salvage register rows (#71) and the night-numbering reconciliation
(#72, #73). Numbering taken from `origin/main`: **next sim was 49, next ADR was 0038.** **PR #74.**
**Night number settled by ADR-0037: this is night 19**, and no renumbering was needed.

✅ **Night 18 §0's "FIRST THING NIGHT 19 MUST DO" was ALREADY DONE before this night opened.**
`handoff/pending-claude-dir-n18/` and the superseded `-n15/`, `-n16/`, `-n17/`, `-models/` are **gone from
`origin/main`** — PRs #69 and #70 applied the whole backlog in a daytime session on 2026-12-29 and
introduced the **loader-stub / `agent-mandates/` split (ADR-0036)**. ⚠ **That split is what made tonight's
`orchestrator.md` audit possible at all from an unattended run**, and it is the single largest change to
how this lane can work on itself. **`handoff/pending-claude-dir-stubs/` is the only staging directory left**
and holds frontmatter-only changes.

> ✅ **Superseded 2027-01-01.** `handoff/pending-claude-dir-stubs/` is itself now removed — its agent loader
> stubs are installed in `.claude/agents/` and its four skill files were carried into `skill-mandates/`.
> **`handoff/pending-claude-dir-stubs-skills/` is the only staging directory left**, for a skill
> *frontmatter* change only.

### 0. Lane selection, and the record night 20 needs

Staleness, as night 19 opened — **verified against this file's night-18 §1 table first and agreed**:

| Vector | Last pass | Staleness as night 20 opens |
|---|---|---|
| V1 | night 18 | **2** |
| **V2** | **night 19 (tonight)** | **1** |
| **V3** | **night 17** | **⚠⚠ 3 — MUST BE A LANE ON NIGHT 20** |
| V4 | night 18 | **2** |
| `mrna-vaccine-research` | **night 19 (tonight)** | **1** |

> **NIGHT 20 MUST INCLUDE V3.** It is at the three-night bound. **The second lane is a draw between V1 and
> V4 (both at 2).** ⚠ **And V3 arrives with a standing item attached: night 18 §10 says *"do re-verify
> tazemetostat; openFDA lags the Federal Register."* Tonight deliberately did NOT** — see §5.

**Tonight's second lane was drawn AT RANDOM** from the V3 / `mrna-vaccine-research` tie at staleness 2.
**Recorded so nobody later reads the choice as a judgement about either vector.**

### 1. ⚠ FOR NIGHT 19 ONLY — a model comparison, and where it is deliberately NOT recorded

On the owner's request of 2026-12-29, the **V2 lane ran on `claude-fable-5-2`** and the
**`mrna-vaccine-research` lane on `claude-opus-5`**. **Which lane got Fable was chosen at random**, recorded
in the spec before either ran. **The model was named explicitly in each spawn; NO file under `.claude/` and
no `agent-mandates/` lead file was edited to change a model.**

**The note is `simulation-output/model-comparison-n19.md` and it records PROCESS ONLY.** ⚠⚠ **It is
deliberately NOT in `findings-ranking.md` and NOT in `leads-register.md`** — it is a fact about our tooling,
not about the disease, and entering it in either would put it on a promotion ladder it has no business on.
**The two lanes have different subjects, so their findings are NOT comparable: do not rank the vectors by
which model ran them, and do not read a lane's result as evidence about its model's science. One night on
one lane settles nothing — change NO agent definition on the strength of it.**

⚠ **A process deviation, declared in the note itself:** the spec says the lanes may reach each other
directly with `orca orchestration send`. **They could not, and the orchestrator relayed instead** (as on
nights 16–18). **An Orca worker is started with `--agent <name>` and takes NO `model` override; the Agent
tool does** — so satisfying *"name the model explicitly in the spawn"* ruled out the only route that would
have let the lanes talk. **That is a constraint of our tooling, not of either model**, and it is the first
thing the exercise actually measured.

### 2. Sim 51 — the comparison BOTH V1 and V4 are blocked on. Searched, and it does not deliver

`sims/51-roundcell-two-entity-cohort-sweep/`, **run by the orchestrator in the main thread** so the lanes
could spend their budget on reasoning. It executes night 18's **priority 4**. ⚠ **A SEARCH, not a
biological claim in any vector — V1 and V4 were not lanes tonight and this does not open their axes.**

- ⚠⚠ **`K-51-A1` DOES NOT FIRE. THE STALL IS NOT LIFTED.** 26 de-duplicated GSE series adjudicated against
  three clauses pre-registered in `sweep.sh`: **(a)** ≥1 CIC **and** ≥1 **EWSR1::ETS** Ewing sample,
  **(b)** one platform, **(c)** **primary tumour tissue**. None satisfies all three.
- **But the statement moved from "not searched" to "searched, and these two repositories do not contain
  it", and ARRAYEXPRESS IS CLOSED on this axis: its only `CIC-DUX4` hit, under BOTH the quoted and the
  unquoted query form, is `E-GEOD-60740` — which IS `GSE60740`, the series night 18 already recorded as
  searched and already rejected.** A genuine nil: HTTP 200, parseable JSON, both forms agreeing.
- ⚠⚠ **THE SHARPER NEGATIVE, and the part a reader would otherwise get wrong: GEO DOES hold a one-platform
  series carrying both entities — `GSE245914` — and it would make the comparison WORSE, not better.** Its
  sample census, read tonight: **1 × CIC-DUX4 sarcoma, 2 × Ewing sarcoma, 3 × DSRCT, and 6 of 6
  `tissue: Patient-derived xenograft`.** So **n = 1 on the CIC side** against DepMap's 3 lines / 2 patients,
  **PDX rather than primary tissue**, and an **Ewing arm with NO fusion stated at sample level** (ADR-0032 —
  the labelling resource is the GEO submitter and it did not say). **The blocker is not that nobody has
  profiled both entities together; it is that every series that does is smaller, further from tissue, or
  less molecularly specified than the comparison it would replace.** ⚠ **A lane reading "n = 6, both
  entities, one platform" off a search result and running with it would be substituting a worse confound
  for a known one.**
- ⚠ **Clause (c) was the clause that failed, and it was NOT dropped to make the criterion fire.** That is
  the **ADR-0034** failure mode — a gate made too easy to clear — and `K-46-B1` clause (b) is the standing
  instance. **Recording that the temptation arose and was declined is part of the result.**
- ⭐ **The by-product mattered the same night: `GSE279467` — *"The CIC::DUX4 oncoprotein maintains DNA
  integrity through direct regulation of the catalytic subunit of DNA polymerase epsilon (POLE)"*** (n = 4,
  GPL24676) — **relayed MID-FLIGHT to the V2 lane**, which night 18 handed *POLE* **+5.4183, Cliff's δ =
  1.0**. ⚠⚠ **Handed over as a way for the arm to DIE, not as support: if the fusion DIRECTLY drives
  *POLE*, a branch-level POLE elevation is a fusion-driven READ-OUT and therefore driver-contingent** —
  structurally identical to night 18's `CCND2` demotion. **The paper is UNREAD: no PMID retrieved, sample
  composition unread, the human platform string unconfirmed at sample level.** `[VERIFY]` throughout.
- **`GSE248117` (n = 54) + `GSE248040` (n = 44): the "rest of GSE248116" night 18 asked for is 98 FURTHER
  SAMPLES UNDER TWO SIBLING ACCESSIONS**, not extra columns of one series. ⚠ Both are **CIC-DUX4 only** —
  depth on one branch, not breadth across two. **Also logged and NOT opened (golden rule 8): `GSE291596`,
  CDK2+CDK9 co-targeting in CIC-rearranged sarcoma — colliding with tonight's TERMINATED `NCT05252416`
  (VELA, BLU-222) on the same axis as the held `L-V1-CDK-BRANCHDIFF`.**
- **ADR-0027 observed: remote API reads, so served-object fingerprints and NO sha256**, because a query
  response is not a stable object. ⚠ **One `esummary` read returned HTTP 429 — RATE-LIMITED, NOT EMPTY —
  and was re-issued; both attempts are rows in `raw/FINGERPRINTS.tsv`. A 429 read as a nil is how a sweep
  invents an absence.**
- **Confidence: 0.97** that the criterion does not fire on these two repositories as queried tonight (an
  enumeration of saved responses) · **0.55** that no qualifying series exists in GEO at all · **0.00** in
  any claim that none exists anywhere.
- ⚠ **The next unsearched source is CHEAPER than the ones night 18 named: a GEO `db=gsm` SAMPLE-LEVEL
  search.** A series whose *summary* never says "CIC" but whose *samples* are labelled CIC is invisible to
  every query run tonight — the sweep's own declared falsifier. **Still unsearched: ICGC/TARGET, any
  single-cell round-cell dataset, cBioPortal, SRA, EGA, dbGaP.** Also **`retmax=60` TRUNCATED two queries
  (counts 136 and 167)**, which is a second, independent and cheaper-to-close way the sweep could be wrong.

### 3. `orchestrator.md` audited — the last unaudited agent definition

Night 18 §0/§9 priority 3. `agent-mandates/orchestrator.md`. **Fourteen findings; FOUR are DEFECTS, not
omissions.**

1. ⚠⚠ **NO `SCOPE.md` BLOCK AT ALL** — in the agent that writes the clinician-facing catalog and is the
   **last filter** on person-directed content coming out of the lanes. **The filter was describing the
   defect it was supposed to catch.**
2. ⚠⚠ **A FALSE, PERSON-DIRECTED PHRASE, LIVE: *"the imminent ifosfamide context"*. Ifosfamide is NOT
   imminent — it was administered and produced a complete radiographic response. THE IDENTICAL SENTENCE WAS
   CORRECTED OUT OF `v2-lead.md` ON NIGHT 16 AND SURVIVED HERE FOR THREE FURTHER NIGHTS.** **This, not
   finding 1, is the most consequential defect.**
3. ⚠⚠ **A DEADLOCKING GATE: *"`dispatch.py ready` must pass … If it fails, stop"* — which CANNOT exit 0 on
   a one- or two-lane night, i.e. on EVERY night since night 15.** Same defect class as `v4-lead.md`'s,
   found on night 18. **Replaced with a three-row table distinguishing a full cycle, a nightly/partial run
   and a daytime pass — not deleted.**
4. ⚠⚠ **NO METHOD-DISCIPLINE BLOCK** — ADR-0025/0026/0027/0029/0030/0031/0032/0033/0034 **all absent** from
   the one agent that reconciles cohort claims **across** lanes, **so a correctly-qualified lane claim is
   laundered into an unqualified catalog sentence.** Written around that specific failure.

Ten omissions fixed: the phenotype lens and why `UNTOUCHED` must be earned · `UNEXAMINED` vs `UNSUPPORTED` ·
mandate item 5 and the `BREAKTHROUGH CANDIDATES:` line · the three binding `docs/13` register rules ·
write-incrementally · partial-input handling · ADR-0037's three counters · reuse-first · ADR-0009 and golden
rule 8 · the standing perishable corrections and the interaction map's exposure-lowering blind spot.

⚠ **THE PATTERN ACROSS THREE AUDITED DEFINITIONS IS THE FINDING, not any one file: `mrna-vaccine-lead.md`
(night 17), `v4-lead.md` (night 18) and `orchestrator.md` (tonight) EACH lacked a `SCOPE.md` block, and TWO
OF THE THREE carried a gate that could never pass.** The **STANDING MANDATE items 1–4 are reproduced
verbatim** — they are the canonical copy this file points at. **One night's audit is not a licence to
rewrite a role.**

### 4. The erratum item is CLOSED — and the narrowing is the load-bearing half

`simulation-output/salvage-0001-v4-escape-valve-and-mitochondrial-layer.md`. The owner read erratum
**PMID 33049208** (*Cancer Cell* 38(4):584, doi `10.1016/j.ccell.2020.09.012`) on 2026-12-29;
**verified live against NCBI E-utilities tonight** — `pubtype` **"Published Erratum"**, citation and DOI
exact, correcting *"CDK4/6 Inhibitors Impair Recovery from Cytotoxic Chemotherapy in Pancreatic
Adenocarcinoma"* (PMID 32109375), the S-A3 source.

- `[VERIFY - uncorrected-source]` **lifted from the homologous-recombination leg**; the **BLUNTS call now
  stands on all four legs**; §7's "could not establish" item **dropped** (item 14 left **vacant**, not
  renumbered).
- ⚠⚠ **THE NARROWING: the corrected panel is Figure 4B of the PDAC mouse model — Vehicle Day 1/Day 7 images
  duplicated into the T-to-P panels — i.e. IN-VIVO IMAGING INSIDE THE SEQUENCING ARM, not a molecular HR
  panel. The erratum NEVER BORE on the HR mechanism itself. The marker is lifted because the source has
  been READ, NOT because the HR leg was vindicated.** The notice states **in writing** that the error does
  not affect any of the data or conclusions.
- **It was NOT paywalled** — cell.com serves it as **Open Archive**; only the **DOI and ScienceDirect**
  routes return **403**. **Method lesson added BESIDE the perishable-status note, not instead of it: try the
  publisher's own journal front-end before recording a correction as unreadable.**
- **Six further places that would otherwise have contradicted the closure are annotated in place and
  dated, original wording preserved** (ADR-0025 §1) — including the two §1/§1a rows still reading
  *"paywalled and remains unread"*. Done by a **`model: sonnet`** bookkeeping subagent; it flagged those two
  itself rather than leaving them silently stale.

### 5. Decisions this lane took without asking, with the alternative named

| Decision | What was taken | The alternative |
|---|---|---|
| **The spec wanted the lanes to message each other; the model pin made that impossible** | **Agent tool with the model named explicitly, orchestrator relaying** — and the deviation declared in the comparison note | Orca workers, which can message each other but take **no `model` override** — i.e. abandoning the one requirement the night existed for |
| **Sim 51's clause (c) was the clause that failed** | **Kept, and `K-51-A1` reported as NOT FIRING** | Dropping (c) so `GSE245914` would qualify — the ADR-0034 failure mode, and it would have substituted an n = 1 PDX confound for a known cell-line one |
| **`GSE279467` landed mid-flight on the V2 lane's own gene** | **Relayed immediately, with the DIRECTION spelled out as a way for the arm to die**, and explicitly not as support | Holding it to the end-of-night synthesis, where it could no longer have changed what the lane ran |
| **The MCL1 feasibility cell, unmet for two nights** | **Left empty, but the emptiness made EXPLICIT** — what would fill it, and a warning against the available shortcut (Sim 13 §7's cardio-gated F3–F4 is conditioned on a CIC-class driver and was not derived as this row's feasibility) | Inventing a band, or leaving a structurally short row that reads as an oversight |
| **Tazemetostat re-verification (night 18 §10's standing item)** | **Deliberately NOT done, and handed to night 20 with V3** — it is V3's axis, V3 is mandatory on night 20, and nothing tonight restated the superseded reading | Spending budget re-verifying a status no lane tonight relied on |
| **`orchestrator.md` had four defects in the file governing synthesis** | **Audited and fixed in `agent-mandates/`, with all fourteen findings listed in the file itself** | Leaving the last unaudited definition for a daytime session, which is how finding #2 survived three nights |

⚠ **A defect of this night's own, recorded not rebased (ADR-0025 §1): commit `71266b8` used `git add -A`
and swept the two lanes' in-flight specialist files into the Sim 51 commit.** Nothing was lost and no lane
was disrupted, **but that commit's message does not describe part of its contents.** Explicit paths were
used for every commit after it. **Do not `git add -A` while lanes are running.**

### 6. LANE 1 — V2 Compiler Protection (MANDATORY, three-night bound). Sim 49, on `claude-fable-5-2`

`sims/49-pole-branch-provenance/` · `simulation-output/v2-compiler-protection/v2-night19-summary.md`.
**The pre-registered kill criterion fired against the hypothesis night 18 handed the lane.**

- ⚠⚠ **`K-49-C1` FIRES: *POLE* FALLS in 4 of 4 fusion-knockdown contrasts in `GSE248116`
  (−3.80 / −1.78 / −1.76 / −1.92), beyond a 20-gene replication panel in 4 of 4. The branch elevation is a
  FUSION-DRIVEN READ-OUT, so it is DRIVER-CONTINGENT** — live on ~0.36 of the posterior (D1+D2) and
  **silent on the rest**. ⚠ **Structurally identical to night 18's `CCND2` demotion: the SECOND time a
  second knockdown provider has converted an attractive "independent throttle" into a downstream read-out.
  That is now a pattern to EXPECT, not a surprise — and it is the cheapest test this project has.**
- ⭐ **The lane declared its prior BEFORE the test — *"a replication with a stated prior of about 0.90, not
  a blind test"*.** The honest framing, and the one most easily omitted.
- **Surviving:** `K-49-G0` reproduces the handed figure to **0.0000**; `K-49-A1` **excess over the
  replication programme +3.6798**, with **0 of 20** panel genes reaching *POLE*; `K-49-B1` elevated vs
  Ewing in **both** resources — **+2.64** DepMap lines (**+2.60 without the contested `TE441T`**), **+5.16**
  GSE165032.
- ⚠⚠ **THE TRAP WAS REPORTED IN THE DIRECTION IT POINTS, which is the hardest thing the night asked:
  the elevation holds on every provenance leg, and conditional on a CIC-class driver that is MILD PRESSURE
  AGAINST THIS PROJECT'S OWN "repair-limited" PREMISE.** **Mild, and all three bounds are the lane's own:**
  the drug-response bridge is **≈ zero**, ***POLE2/3/4* are NOT co-elevated** (so it is not a holoenzyme
  signature), and **nothing ties Pol-ε ABUNDANCE to CROSSLINK repair** — the repair class this phenotype's
  response actually tests.
- **Two directions died, including the one that would have made it actionable.** *"POLE*-high ⇒ resistant"*
  is **`UNSUPPORTED`, and so is its reverse**: `K-49-D1` **INDETERMINATE**, median partial ρ **+0.011**
  GDSC2 / **+0.023** GDSC1, 33 agents at adequate n, `n_both` **714**, 286 unique drugs. **ACSL4 competence
  on the CIC branch KILLED as a direction — 11.4th percentile, 3 lines / 2 patients** (Ewing survives only
  marginally at 31.7th). ⚠ **That bites the handed HSP90 axis: the ferroptosis-execution arm reads LOW on
  the branch the mechanism would have to work in.** **`K-49-S1` did NOT confirm *SLFN11*-low in tissue —
  ambiguous by design, infiltrate cannot be excluded, declared in advance.**
- ⚠⚠ **THE LOAD-BEARING PHENOTYPE CALL, AND THE LANE REFUSED TO COLLAPSE IT: the HSP90 / ACSL4 / Nrf2-HO-1
  chemosensitisation axis is SPLIT THREE WAYS — `PROTECT` where shown (0.65 / 0.20), `UNEXAMINED` in this
  class, and `BLUNT`-CAPABLE where TP53 is null (0.25) — and the lane then named TP53 STATUS IN THIS CLASS
  AS SOMETHING IT COULD NOT ESTABLISH, i.e. it identified the unmeasured variable on which its own call's
  SIGN depends.** **Do not quote any one third of that call alone.** **No readout exists: the GIST paper
  (PMID 43247758) adds a ferroptotic route but NO evidence in this class, and there is NO ferroptosis
  inducer in GDSC1 *or* GDSC2** — extending night 16's `L-V2-GDSC2-FERROPTOSIS-BLOCK` to a second resource.
- **All 19 leads carry a call:** **6 BLUNT or BLUNT-leaning, 3 PROTECT or PROTECT-leaning, 2 UNTOUCHED,
  8 `UNEXAMINED`.** Highest real-confidence hazard: **fish oil / 16:4(n-3), 0.85 real / 0.20 transfer**,
  on **cisplatin mouse models only** — quote both numbers together. ⚠⚠ **And the harm literature's
  endpoints are NAMED rather than borrowed: β-carotene, vitamin E and selenium are `UNEXAMINED` here
  because ATBC / CARET / SELECT document harm on INCIDENCE endpoints, not on an alkylator response — a
  distinction this repository has previously blurred.**
- **The lane fired at its own earlier work twice and at its own unplanned reads once, all RECORDED not
  fixed away:** its night-16 *"no antioxidant × ifosfamide study exists"* is **WRONG (two exist, both
  null)**; its *"1 of 5 backbone agents screened"* row is **too narrow — doxorubicin and etoposide are in
  GDSC1**, a correction that **weakens its own prior stall**; and a late pass **walked back two UNPLANNED
  tissue reads it had overstated** (*ALDH1A1* **heterogeneous in tissue, range to 10.47**; tissue *HMOX1*
  **does NOT separate, δ −0.16, p = 0.585**) — **both under NO criterion, caught by the lane itself.**
- ⭐ **It declined to assign an attrition class to `NCT05252416` because the registry record carries no stop
  reason** — refusing to infer a reason it had been invited to look for (ADR-0013 discipline).

### 7. LANE 2 — `mrna-vaccine-research` (drawn at random). On `claude-opus-5`

`simulation-output/mrna-vaccine-research/mrna-night19-summary.md` + `night19/`. **No sim, so Sim 50 is
free.** **Three of six criteria fired, two against its own brief or its own prior wording.**

- ⭐ **THE ONE POSITIVE, AND IT ARRIVES WITH ITS OWN REFUTATION ATTACHED. PRAME: 8/8 in CIC-rearranged
  sarcoma vs 2/10 Ewing** (whole tissue sections, clone **QR005**, PMID **37477762**, *Virchows Arch* 2023,
  350 cases — **re-verified live by the orchestrator**) **plus one RNA-seq-confirmed CIC::DUX4 case
  (PMID 40599504) = 9/9 across TWO independent providers.** **JUNCTION-AGNOSTIC** — which is why it
  matters: **V4 has had no replacement surface antigen since `VTCN1` died on night 18.**
  ⚠⚠ **IT COLLIDES HEAD-ON WITH V4's OWN STRONGEST NEW MECHANISM: PRAME is a NUCLEAR antigen requiring
  proteasome → TAP → HLA-I, and the CIC branch's ONE IFN-AXIS DEFICIT is exactly that chain. THE BRANCH
  WITH THE ANTIGEN IS THE BRANCH THAT CANNOT PRESENT IT. NOT independent of `L-V4-IFN-INPUT` — do not count
  them as two facts.** Held at **`EXPLORING`, 1 night**: the contrast is **arithmetic on 18 patients**, the
  8 labels are **one pathology provider** and **IHC with molecular confirmation NOT established** (the
  lane's own load-bearing assumption), and the **source paper's own title flags "imperfect specificity."**
- ⚠⚠ **A FIFTH CITATION-DEFECT CLASS, THE FIRST FOUND OUTWARD: PMID 40599504 states TWICE that PRAME "has
  not been reported" in CIC-rearranged sarcoma — TWO YEARS AFTER 37477762 reported 8 of 8.** **The
  dangerous direction is the opposite of the intuitive one: an unchecked novelty claim makes a
  WELL-REPLICATED finding look like an n-of-1.** → **ADR-0038** (written tonight). **A grep cannot find it:
  every identifier resolves and every citation points where its author meant.**
- **`K-19-B` fired against the night's OWN BRIEF:** the osteosarcoma ICB review (PMID 43247692) the scan
  handed it as a delivery source contains **NO LNP and NO mRNA-vaccine content at all — zero hits**; its
  delivery material is **hydrogels and scaffolds, none a route to a small lung nodule.** **The
  orchestrator's scan nominated it; the lane returned it empty.**
- **The scan's own best antigen pointer CHECKED AND KILLED:** NY-ESO-1 **1/6** and MAGE-A4 **0/6** in the
  only round-cell-adjacent stratum, **none trial-eligible**; the series' own sentence read in PMC. ⚠ **NO
  CIC-rearranged and NO undifferentiated-round-cell category among the 64 — a COVERAGE GAP, never a null**
  — and the assay is a **TMA, not whole sections.** **0.10, and that 0.10 is a BOUND FROM A 6-CASE STRATUM.**
- **`K-19-D` fired against THIS LANE'S OWN NIGHT-17 WORDING.** Night 17 wrote *"none of the studies found
  reports a sarcoma stratum with a count."* **Wrong:** the Korean national series (PMID **42919412**,
  36,024,394 individuals, 176 months) carries **bone 9,247 and soft-tissue 21,719 with counts**, bone
  **RR 0.923 (99% CI 0.714–1.195)**. **Recorded, not retro-edited. The conclusion SURVIVES ON A BETTER
  BASIS — a real stratum count instead of a class upper-bound rate, 0.80 → 0.85** — and ⚠⚠ **it still reads
  *"the instruments cannot see an effect this small"*, NEVER *"no effect."***
- **`K-19-A` did not fire AND the lane found it too easy to clear**, applying **ADR-0034 to its own
  pre-registration**: 8/8 clears a bar 8/80 would not, **because no `n` was ever written into it.**
- ⭐ **It DECLINED thread (a) — the citation re-audit — by applying the independence test to it and getting
  `NO — same run` on all four axes.** `L-MRNA-V2-CITATION-DEFECT` carried unchanged, **no night credited**,
  `mrna-vaccine-summary-v2.md` untouched. **Refusing to manufacture an independent night when the budget
  was there to spend is the behaviour the register exists to produce.**
- ⚠ **11 of 11 leads carry a call. NO lead is BLUNT, NO lead is PROTECT — and the lane says plainly THAT IS
  NOT A CLEAN BILL OF HEALTH: 8 of 11 are `UNEXAMINED`, because its "untouched" immunology was mostly
  unexamined.** **One hazard named precisely so its absence cannot be read as its refutation: vaccination →
  neutropenia → reduced DELIVERED DOSE INTENSITY, 0.10 — the ONE route that would blunt with NO
  pharmacokinetic change, i.e. the form night 17's PK examination structurally could not have seen.**

### 8. The guild worked, and it corrected the orchestrator

**Two relays each way; the lanes could not message each other, so the orchestrator carried them.**

1. **→ V2: `GSE279467`**, sent mid-flight because its title is the V2 lane's own gene. ⚠⚠ **AND THE LANE
   FALSIFIED THE RELAY. `GSE279467` IS A siPOLE SERIES, NOT A FUSION KNOCKDOWN** — the lane read it **at
   sample level**, which the orchestrator had explicitly not done, so its **Arm P is VOID** and its
   knockdown **failed the positive-control gate**; the lane **did not lower the bar.** **The QUESTION was
   right and the DATASET named to answer it was WRONG.** The lane answered from **`GSE248116`** instead,
   where `K-49-C1` fired. ⚠ **Independently confirmed afterwards: the published paper behind that series
   is PMID 40760094, and its own abstract is a POLE-LOSS study.** **STANDING LESSON: a relay sent on a
   title and a platform string, without a sample-level read, can hand a lane a dataset that cannot answer
   the question it is sent to answer. Read the samples before naming the resource.**
2. **→ V2: the mRNA lane's five findings**, which **arrived after Sim 49 had closed and reopened no arm** —
   recorded as such rather than retrofitted. **V2's §7 now reads: the mRNA inflammatory-context axis is
   EXAMINED AT PLATFORM LEVEL and NULL OR UNSUPPORTED ON EVERY EXAMINED LEG, on capped searches, with NO
   ONCOLOGY ENDPOINT ANYWHERE — NARROWED, NOT CLOSED.** Better than either "UNEXAMINED" or "no effect".
3. **→ mRNA, from V2:** its human Nrf2 null (PMID 40733716) is **blood**, while Sim 49 saw — unplanned and
   under no criterion — **tumour *HMOX1* rising on fusion knockdown in two providers and *NFE2L2* lower in
   CIC-DUX4 tissue** (tissue *HMOX1* does **not** separate). **A platform-ROS → tumour-Nrf2 hypothesis
   needs a tumour-compartment readout.** ⚠ **V2 also caught an arithmetic problem in the other lane's
   source: PMID 40733716's abstract states 246 nurses but its subgroups sum to 251 (97 + 119 + 35), and the
   vaccination-count null is a SECONDARY statement — read the full text before leaning on the n.**
4. **→ mRNA, from V2:** a sibling defect class, **"identifier correct, `n` conflated"** — which is what
   produced tonight's `CASE-BASELINE.md` §1 correction. **And: Routy 2018 (PMID 29097494) carries an
   erratum, PMID 42986980, UNREAD.**

### 9. K1 — unresolved for an EIGHTEENTH consecutive night

**Immune-infiltrate data on the index phenotype does not exist.** Night 18's candidate answer — the
*Tumor Immune Microenvironment of Undifferentiated Spindle and Small Round Cell Sarcomas* **PREPRINT**
(`10.20944/preprints202612.2830.v1`) — **is a LITERATURE REVIEW: no cohort, no assay, no original data**,
and its full text was **not retrieved** (Akamai bot page; Europe PMC HTTP 500), so **its CIC case count is
still NOT VERIFIED.** **It remains the closest thing to a K1 answer in eighteen nights, and it is a review,
which is itself the finding.** ⚠ **Tonight's PRAME result is NOT a K1 answer either** — it is antigen
expression, not immune infiltrate. **Say it again on night 20.**

### 10. For night 20 — in priority order

1. ⚠⚠ **V3 IS A MANDATORY LANE** — three-night bound (§0). **The second lane is a V1 / V4 draw at
   staleness 2.** **V3 arrives with night 18's standing item attached: RE-VERIFY TAZEMETOSTAT** (approval
   withdrawn effective 2026-06-22; **openFDA lags the Federal Register**). Tonight deliberately did not
   (§5).
2. **The cheapest open test in the project, and it has now worked twice: TAKE ANY ATTRACTIVE "INDEPENDENT"
   BRANCH ELEVATION TO A SECOND KNOCKDOWN PROVIDER FIRST.** `CCND2` (night 18) and *POLE* (tonight) both
   collapsed to driver-contingent read-outs on exactly that test. **`CCNE1` Δ +4.8152, δ = 1.0 is the next
   obvious candidate and has NOT had it** — ⚠ **and PMID 40760094 says CIC::DUX4 drives `CCNE1` directly,
   so the expected answer is "read-out", which makes it a cheap and genuinely falsifiable prediction to
   register in advance.**
3. ⭐ **WEE1 is a NAMED, UNEXAMINED dependency** (PMID 40760094: CIC::DUX4 → `CCNE1` → G1/S compromise →
   **dependence on the G2/M checkpoint kinase WEE1**). **No vector has examined it.** It is **`UNEXAMINED`,
   not supported**, it is **driver-contingent**, and ⚠ **the phenotype lens must be applied before anything
   else: a G2/M checkpoint inhibitor in a tumour that responds to alkylators is a BLUNT/PROTECT question
   first and a mechanism second.**
4. **PRAME needs its second night, and the night it needs is a PRESENTATION night, not another expression
   night** (§7). **The collision with `L-V4-IFN-INPUT` is the thing to test, not to restate.**
5. **Mine `GSE248117` (n = 54) and `GSE248040` (n = 44)** — the rest of the GSE248116 study is **98 further
   samples under two sibling accessions** (§2), **CIC-DUX4 only**.
6. **The two-entity cohort: the next source is a GEO `db=gsm` SAMPLE-LEVEL search, and it is CHEAPER than
   ICGC/TARGET** (§2). **Also re-run Sim 51 with a higher `retmax`** — two queries were truncated at 60
   against counts of 136 and 167.
7. **`findings-ranking.md`'s MCL1 feasibility cell STILL needs a human** — carried unmet from nights 17 and
   18; **tonight made the gap explicit and named what would fill it, and still did not invent a band** (§5).
8. **Cross-check `IB120`, `CDS1`, `CDS2` against Cellosaurus and Cell Model Passport** — carried from night
   18 priority 5. **V2 read three cell-line labels from Cellosaurus tonight; `TE441T` remains
   UNRESOLVED (Cellosaurus: rhabdomyosarcoma; DepMap: CIC-DUX4).**
9. **Patient counts behind GSE248116 and GSE165032 are NOT ESTABLISHED** (ADR-0033) — `GSE248116` carries
   **no patient id at all**, which is a resource gap, not a zero.

### 11. ⚠ Do NOT do these

- **Do not report D1 as leading, and do not write "not CIC-DUX4"** (~26% still holds).
- ⚠⚠ **Do not read Sim 49 as showing this tumour is POLE-high or repair-proficient.** The elevation is
  **driver-contingent**, and **both** *POLE*-high readings are **`UNSUPPORTED`**.
- ⚠⚠ **Do not cite `GSE279467` as a fusion-knockdown resource.** It is **siPOLE**, its knockdown failed the
  positive-control gate, and the orchestrator's own relay was wrong about it.
- **Do not quote any one third of the HSP90 / ACSL4 / Nrf2-HO-1 call alone.** It is **split three ways**
  and its sign depends on **TP53 status, which is unestablished in this class.**
- **Do not quote fish oil / 16:4(n-3)'s 0.85 without its 0.20 transfer bound**, or
  `L-V1-POLYPHENOL-EXPOSURE-DROP`'s 0.90 without its ≤ ~0.10.
- ⚠ **Do not cite ATBC / CARET / SELECT as evidence about an ALKYLATOR RESPONSE.** They document harm on
  **incidence endpoints**. They remain load-bearing counter-examples — for the thing they measured.
- ⚠⚠ **Do not count PRAME and the IFN-axis deficit as two facts.** PRAME is nuclear and needs
  proteasome → TAP → HLA-I; the deficit is that chain.
- **Do not treat tonight's PRAME result as a K1 answer.** Antigen expression is not immune infiltrate.
- **Do not read the mRNA epidemiology as "no effect."** It is *"the instruments cannot see an effect this
  small"*, and for a disease at this incidence those are different statements.
- **Do not reuse `K-46-B1` clause (b) as written** (night 18), and **do not reuse `K-19-A` as written** —
  the lane itself found it too easy to clear.
- **Do not credit a night for a reproduction gate** — `K-49-G0` is a gate.
- **Do not enter the model comparison in `findings-ranking.md` or the leads register**, and **do not change
  any agent definition on the strength of it** (§1).
- **Do not `git add -A` while lanes are running** (§5).
- **Do not spend budget on archive.org.** Twelfth consecutive nil.
- **Do not re-run Sims 45, 46, 47 or 49**, and **do not re-read GSE60740 for the genes Sims 44/46/47/49
  read.**

### 12. Verification and tooling record (2026-12-30, night 19)

**Read live from NCBI this session:** by the **orchestrator** — **33049208** (the erratum; `pubtype`
*Published Erratum*, citation and DOI exact), **37477762**, **40599504**, **42919412** (PRAME and
epidemiology spot-checks), **40542203** and **40760094** (the `CASE-BASELINE.md` §1 correction). By the
**V2 lane** — **32 PMIDs** re-fetched and read at abstract level, including the four from the mRNA relay;
**`NCT05252416`** and **`NCT01798485`** from the registry; **three cell-line labels from Cellosaurus**;
**`GSE279467` at SAMPLE level**. By the **mRNA lane** — **43252078, 43247692, 43247089, 37477762, 40599504,
42919412, 41013858**, **PMC13916490** full text, and **`NCT06422806`** via the ClinicalTrials.gov v2 API at
**00:33Z**.

**Sim 51 — ADR-0027 remote API reads: served-object fingerprints, NO sha256**, ten reads in
`raw/FINGERPRINTS.tsv`. ⚠ **One `esummary` read returned HTTP 429 — rate-limited, NOT empty — and was
re-issued; both attempts recorded.** **Sim 49 — real data from five resources** (GSE60740, GSE248116,
GSE165032, DepMap 24Q4, GDSC1+GDSC2), with the **detection floor (tissue 2.1546, `IB120` 2.1851),
estimator, thresholds and pseudocount declared in the script before the run.**

**Grounding:** Sim 51 **exit 0, 37 rows** — ⚠ **coverage gap recorded, the THIRD consecutive night one has
been: 5 of 24 entities returned NO SPAN and ALL FIVE are bare gene symbols (`POLE`, `CDK2`, `CDK9`, `MYC`,
`CBP`), while the spelled-out "DNA polymerase epsilon" grounded fine.** mRNA lane **exit 0, 69 rows**, with
a gap on product names (`mRNA-4157` 0.445, `PEG-lipid` 0.379). **No score was invented anywhere.**
⚠ **`research_models.py entail` FAILED IN BOTH DIRECTIONS IN ONE NIGHT** — `neutral` 0.8013 on a claim
present *verbatim* in its premise, and 0.97 "entailment" on an association-only paper scored as causation;
**both re-read by hand**, and the V2 lane **did not run it at lead level at all**, reading abstracts
directly instead. **Named resource gaps:** no ferroptosis inducer in **GDSC1 or GDSC2**; `GSE248116`
carries **no patient id**; `TE441T`'s entity **unresolved** between Cellosaurus and DepMap.

**Registers:** `leads-register.md` **+27 rows** (4 orchestrator, 11 mRNA, 12 V2), with **two UPDATE rows
credited NO night** and one row's night count **settled downward to 1** by the orchestrator against the
lane's open question. `findings-ranking.md` gains **§U with 17 rows**, every one carrying a
blunt/protect/untouched call or `UNEXAMINED`, plus the **MCL1 feasibility cell made explicit without
inventing a band**. **`CASE-BASELINE.md` §1 corrected** (a Tier-1 file, verified live first).
**`agent-mandates/orchestrator.md` audited** and **`v2-lead.md`'s output paths fixed**. **ADR-0038
written.** **Nothing was promoted. No lead reached three independent high-confidence nights.** **The two
`OWNER-READY` rows were not re-run and are unchanged; both remain negative results and design
constraints.**

**BREAKTHROUGH CANDIDATES:** **none.** **Tonight's two strongest results are both NEGATIVE and both fired
against the lane that proposed them** — *POLE* is a driver-contingent read-out (`K-49-C1`), and the scan's
own best antigen pointer, NY-ESO-1/MAGE-A4, is near-absent in the only stratum that exists. **The one
positive, PRAME 8/8 vs 2/10, is ONE NIGHT OLD, rests on 18 patients from a single pathology provider with
molecular confirmation NOT established, and arrives with its own refutation attached: PRAME is a nuclear
antigen requiring proteasome → TAP → HLA-I, which is precisely the chain the CIC branch's one IFN-axis
deficit disables — so it is NOT independent of `L-V4-IFN-INPUT` and the branch with the antigen is the
branch that cannot present it.** **`L-V1-CDK-BRANCHDIFF` stays HELD** — Sim 51 searched for the cohort that
would unblock it and **did not find one**, and **both lane leads, asked independently, agreed it must not
be promoted on what was found.** **Nothing here should reach the owner.**

---

## Night 18 — 2026-12-29 (lanes chosen by STALENESS: **V4** and **V1**)

> ✅ **Editorial note, 2027-01-01 — applies to every `handoff/pending-claude-dir-*/` pointer in this
> section.** `-n15/`, `-n16/`, `-n17/`, `-models/` and `-n18/` were all applied and deleted in the
> ADR-0036 change (PRs #69/#70, daytime 2026-12-29); `-stubs/`, which replaced them, was deleted
> 2027-01-01. **Their agent content lives in `agent-mandates/<name>.md` and their skill content in
> `skill-mandates/<name>.md`.** The §0 instruction below and the next-step items that repeat it are a
> record of what night 18 asked for, **not a live action** — nothing remains to apply.

**Branch `AmmarArnt/nightly-research-n18`, cut fresh from `origin/main` at `3dfc2df`** — which carries
night 17 (#64) **and** a daytime cost-reduction pass (#65) that trimmed root `CLAUDE.md` by 72%, moved
mechanical subagents down a model tier, and created **`handoff/pending-claude-dir-models/`**. Numbering
taken from `origin/main`: **next sim was 45, next ADR was 0034.** **PR #66.**
⚠ **This worktree arrived on the stale night-17 branch. `git checkout main` FAILS here** (`main` is
checked out in the primary worktree `/Users/ammararnautovic/code/sarcoma`) — **branch directly off
`origin/main`**, as night 17 did.

### 0. ⚠⚠ FIRST THING NIGHT 19 OR A DAYTIME SESSION MUST DO: apply `handoff/pending-claude-dir-n18/` — and **ONLY** it

**No file under `.claude/` was written tonight.** `bypassPermissions` does not cover writes there and a
prompt would have stalled the night.

> **`pending-claude-dir-n18/` SUPERSEDES `-n15/`, `-n16/`, `-n17/` AND `-models/`. Apply n18 ALONE, then
> delete all five.** None was ever applied. n18 was built **on top of `-models/`** (itself built on
> `-n17/`) by copying all nine of its files — **`diff -q` verified clean** — and replacing **one**.
> **Applying more than one would copy an older file over a newer one.** Ten files; **nine are
> byte-identical to `-models/`'s**, included only so applying one directory is correct. The README there
> has the exact `cp` lines.

| File | Destination | What changed |
|---|---|---|
| **`v4-lead.md`** | `.claude/agents/v4-lead.md` | ⚠⚠ **THE ONLY SUBSTANTIAL CHANGE — audited for the FIRST TIME, night 17's mandatory item. Eleven findings; three are DEFECTS, not omissions.** **(1) NO `SCOPE.md` BLOCK AT ALL**, on the vector whose central mechanism is a **treatment-window** claim — the ADR-0021 MRD material is one word from a person-shaped instruction in every direction; the same defect was found in `mrna-vaccine-lead.md` on night 17. **(2) A DEADLOCKING GATE** — *"Run `dispatch.py gate`. If it does not exit 0, stop"*, which **can never exit 0 on a single-lane night**; replaced with a section distinguishing a full cycle from a solo dispatch, not deleted. **(3) NO METHOD-DISCIPLINE BLOCK** — ADR-0025/0026/0029/0030/0031/0032 absent, so dispatching it re-imports unsplit pooled-cohort claims; added, plus **ADR-0027** and **ADR-0033**, which **no** lead file carried. Also: the standing mandate and required reading; the **phenotype lens with the concrete reason "untouched" is unsafe in V4** (CYP-activated prodrugs, inflammation-driven CYP3A4/2B6 downregulation); the **Era-A corrections on V4's own leads** (`CD276` demoted, ligand enrichment not replicated, `STEAP1`, `MICA` coverage gap, the `NLRC5`→`HLA-B` dissociation); **K1**; an **UNEXAMINED-vs-UNSUPPORTED** section; the **three PMID-less microbiome citations**; **do not spawn the full wave on a short night**; and **Output reversed to write INCREMENTALLY** |
| `v1-lead.md` · `v2-lead.md` · `v3-lead.md` · `mrna-vaccine-lead.md` · `orchestrator.md` · `skills/*.md` (4) | as in `-models/`'s README | **carried forward UNCHANGED — `cp`'d verbatim, `diff -q` clean** |

⚠ **`orchestrator.md` is now the LAST UNAUDITED DEFINITION.** It was not touched tonight — the budget did
not allow doing it properly. **It should be night 19's or a daytime session's item.**

### 1. Lane selection, and the record night 19 needs

Lanes are chosen by **staleness** (owner, 2026-12-27); a never-run vector is the stalest there is; ties
broken at random; **no vector waits more than three nights.** The coordinator's record was **verified
against this file first and agreed.**

| Vector | Last pass | Staleness as night 19 opens |
|---|---|---|
| **V1** | **night 18 (tonight)** | 1 |
| **V2** | **night 16** | **3 — ⚠ MUST BE A LANE ON NIGHT 19** |
| V3 | night 17 | 2 |
| **V4** | **night 18 (tonight)** | 1 |
| `mrna-vaccine-research` | night 17 | 2 |

> **NIGHT 19 MUST INCLUDE V2.** It is at the three-night bound. **And tonight handed V2 two concrete
> items it did not ask for:** ***POLE* +5.4183 with Cliff's δ = 1.0, complete separation in CIC-DUX4
> primary tissue** — the gene night 16 excluded for want of a measurement, flagged by V1 and **not
> claimed** (golden rule 8) — and the **HSP90/ACSL4/Nrf2-HO-1 chemosensitisation axis** from tonight's
> scan. The second lane is a draw between **V3** and `mrna-vaccine-research` (both at 2).

### 2. Sim 45 — the ADR-0033 completion, and a worry about an `OWNER-READY` row resolved in its favour

`sims/45-cohort-independent-units-census/`, **run by the orchestrator in the main thread** so the lanes
could spend their budget on reasoning (the night-16/17 arrangement). It executes night 18's priority 3.

- **`K-45-A1` FIRES.** **The 24 Ewing lines in the DepMap 24Q4 EXPRESSION matrix are 23 PATIENTS; the 27
  in the CRISPR matrix are 26 PATIENTS; the 17-line intersection is 17/17 and CLEAN.** The CIC-DUX4
  expression cohort is **3 rows / 2 patients**, with `PT-5JIQX7` confirmed **inside the matrix the claims
  were computed against** — night 17 had established it only of the label table. **CRISPR `n = 0`
  confirmed a SEVENTH time** (not credited a night — same data, same method).
- ⚠⚠ **THE `L-V34-HLAB` WORRY IS CLOSED IN THAT FINDING'S FAVOUR. All four engineered A673 derivatives
  (`ACH-001007`–`ACH-001010`, `EngineeredModel = "genetic knockout"`) are in NEITHER matrix, so the
  cohort holds EXACTLY ONE A673 row.** Night 17's statement was **not wrong** — the five rows and the
  shared `PatientID` are real — **but the implication a reader would draw from it is, and it would have
  been carried into tonight's reading of one of only two `OWNER-READY` rows.** Recorded as a
  de-escalation of this lane's own concern (ADR-0025 §1). **The row was NOT re-run, its confidence is
  UNCHANGED, and it is still a negative result and a design constraint.**
- **Two multi-row Ewing patients night 17 NEVER NAMED — `PT-wGDMGe` (both rows in CRISPR) and
  `PT-NX1XUV` (both rows in expression) — are the ONLY two that land inside an assay cohort, and NEITHER
  is an engineered derivative.** No name-pattern scan could have found them. **The duplicate that was
  obvious to the eye is harmless; the ones that reduce the n are invisible to the method that found it.**
  That is why ADR-0033 asks for a `PatientID` join and not a derivative audit.
- **By-product worth carrying: CIC-DUX4 material sits in at least FIVE cached accessions across FOUR
  providers** — GSE60740 (14 tumours + `IB120` shRNA), **GSE165032** (4 patient-derived models),
  **GSE248116** (`CDS1`/`CDS2` + a p300-degrader arm), GSE295623/GSE295624 (293T overexpression). **So
  "3 lines, 2 patients, 0 in CRISPR" is a DEPMAP GENETIC-DEPENDENCY-SCREEN bottleneck, not a
  repository-wide one.** None of it closes `L-D1-CRISPR-N0`.

### 3. ADR-0034 — raised by Sim 45 against its own arm

**A pre-registered criterion must be checked against the defect it was written for.** Arm B implemented
the cached-resource remedy, pre-registered `K-45-B1`, and did not fire — **on a glob that covered 2 of 23
GEO accessions.** Arm B2 widened it to all 23 and `K-45-B2` **also** did not fire. ⚠⚠ **And that
reassurance is worth 0.15, because `GSE60740` WAS mentioned in `RESULTS.md` — by Sims 19, 29 and 32 — on
the very night its `IB120` arm went unread. The motivating instance passes the test written to catch it.**
*"The accession is mentioned somewhere"* and *"its arms have been read"* are different propositions.
**The remedy is NOT discharged — it is one layer less open, because the inventory now exists.**
It is the **mirror of evaluate-the-adequacy-gate-first**: a gate can be **too easy to clear** as well as
impossible. **Not covered by ADR-0030**, which governs reproducibility and not whether the quantity is
the right one.

### 4. LANE 1 — V4 Immune Watchdog (stalest; last pass night 15). Sim 46

`sims/46-b7-family-branch-split/` · `simulation-output/v4-immune-watchdog/v4-night18-summary.md`.
**The candidate died and the by-product is the better result.**

- ⚠⚠ **`K-46-B1` FIRES on 2 of 3 clauses: `VTCN1`/B7-H4 — the night's own lead-source candidate — is NOT
  a replacement for the demoted `CD276`.** CIC line median **0.0000** (`0.1890/0.0000/0.0000`); tissue Δ
  **−0.0071, p = 0.913**. **The stronger form of the negative is that it is NOT A BRANCH DIFFERENCE AT
  ALL: below the expressed bar in 24/24 Ewing AND 3/3 CIC lines, within +0.21 of the array floor in BOTH
  entities — round-cell sarcoma GENERALLY, the night-16 `CDK6` shape.** Robust to the probe objection
  (two platforms, two materials, one answer) and **concordant with its own lead source**, which calls
  B7-H4 *site-specific*. **So `vector-comparison.md` §7.4 now reads "V4 has no validated replacement
  antigen", not "rebuild on X".**
- **The saturation argument is MEASURED, not waved at.** Night 17's **14.6250 was the whole-array maximum
  over all probesets — the wrong quantity.** The `HLA-B` probeset `3106_at` reaches **13.6676 elsewhere
  in the same 31-sample series**: headroom **+3.3667 log₂**. ⚠ **A hard ceiling is EXCLUDED; COMPRESSION
  remains UNEXCLUDED, and that distinction travels in the sentence.** `L-D1-TRANSACTIVATOR-UNCOUPLED`
  **0.50 → 0.65**, a deliberately small raise.
- ⚠ **And the causal reading is DEMOTED: `HLA-B` in `IB120` is 10.3010 and the CIC-DUX4 TUMOUR median is
  10.3265 — the line is already AT the branch level and driver removal leaves it there**, while `TAP1`,
  `NLRC5`, `IRF1`, `CD274` and `ULBP2` all move. **The tissue co-suppression is a correlation inside a
  tumour-type contrast, not a demonstrated causal chain.** Four explanations remain live and unseparated.
  Two further eliminations by pre-declared criteria: **`K-46-D1` fired** (all 8 SXY-enhanceosome
  components above floor; `RFXAP` +1.0822, `RFXANK` +1.3974 *higher* on the CIC branch) and **`CIITA` is
  flat below floor** — the class-I-specificity control night 17 lacked.
- ⭐ **UNPLANNED, under no criterion by declaration: `CD274`/PD-L1 is at array background in CIC-DUX4
  primary tumours with COMPLETE SEPARATION DOWNWARD (δ = −1.000, p = 1.7 × 10⁻⁵) and rises +3.8777 on
  knockdown — the largest mover in the arm.** ⚠ **It is NOT a fifth fact: `CD274` is an ISG, so low PD-L1
  + low class I + low `PSMB9` + low `TAP1` is ONE IFN-AXIS DEFICIT — the first mechanistic REASON this
  project has for the checkpoint failure.** ⚠ **A hazard as much as a lever**, and **fusion-contingent.**
- **The ratio cuts where nobody designed for it:** `ULBP2` **+1.1518** (activating) against `HLA-B`
  **+0.0379** and `HLA-E` **+0.2648**. **The V3→V4 bridge fails for the route it was built for and
  incidentally favours the route the architecture did not intend it for** — ⚠ **consistent with
  `CONFLICT-1`, NOT independent of it.**
- **Capped deliberately and NOT filling the §7.4 slot:** `ICOSLG` clears the comparator maximum in both
  strata **but on tissue by 0.0066 log₂ — a TIE** — with an **unresolved sign** (ICOS is high on Tregs),
  and it was **under NO criterion**; `NCR3LG1`/B7-H6 reads **LOWER** on the CIC branch, **cutting AGAINST
  missing-self**, with **no probeset on GPL17811** (coverage gap, never a zero).
- **The lane applied ADR-0034 to its own pre-registration the night it landed** and found `K-46-B1`
  clause (b) **too easy to fire** — it would false-kill a gene high in tissue and absent in culture. **The
  verdict stands on (a)+(c); the criterion must not be reused as written.**
- ⚠ **NO V4 route is called BLUNT or PROTECT, and that is NOT a clean bill of health.** The cell-therapy,
  checkpoint-toxicity and IL-15 legs have **never been examined** on the alkylator axis → **`UNEXAMINED`,
  not `UNTOUCHED`.**
- **Seven trials verified live** (all HTTP 200, all `lastUpdatePostDate` 2026-12-28 ACTUAL), incl.
  **`NCT05120271` TERMINATED** — ⚠ **`whyStopped` verbatim *"Strategic decision in line with portfolio
  reprioritization"*, ADR-0013 **R5**, and the posted **0-of-8 objective response is a FACT IN THE RESULTS
  and is NOT given as the reason for stopping. Do not merge the two.** **A pooled ICI prior now exists:
  PMID 43247089, 31 studies / 717 patients, ORR 11.7%, Ewing 5.9% — a CALIBRATION input, BONE sarcomas,
  0.30 that it transfers.** **The three PMID-less microbiome citations resolved: 29097494 / 29097493 /
  33542131 — and "sarcoma" appears in NONE of them.**

### 5. LANE 2 — V1 Rate Limiting (night 16; tie with V2 broken at random). Sim 47

`sims/47-ccnd2-driver-independence/` · `simulation-output/v1-rate-limiting/v1-night18-summary.md`.
**The pre-registered kill criterion fired against the lane's own attractive hypothesis.**

- ⚠⚠ **`CCND2` is NOT a driver-independent branch elevation. On GSE248116 — a second, INDEPENDENT
  knockdown provider (`CDS1`+`CDS2`, two siRNAs, a different laboratory, RNA-seq not array) — `CCND2`
  FALLS in 4 of 4 contrasts, median −1.2532.** So it is a **downstream, fusion-driven READ-OUT, not an
  independent throttle — DEMOTED as a V1 rationale, and driver-CONTINGENT.** The action gate `K-47-E0`
  was evaluated **FIRST** and passed, with **`CCND2` deliberately EXCLUDED from its own gate** because
  Sim 44's five-gene gate contained it, which made "4 of 5" partly circular. **`IB120`'s +0.0926
  reproduced to 0.0000 and is the DISCORDANT OBSERVATION, not the biology**; saturation was excluded
  inside the arm.
- **Meanwhile the elevation itself got STRONGER: it replicates in 14 CIC-DUX4 PRIMARY TUMOURS (14
  patients) with complete separation** (`CCND2` Δ +2.6274, CIC median 9.8525 above the comparator maximum
  8.3135; `CCNE1` Δ +4.8152, δ **1.0**) **and reproduces to 0.0001 in GSE165032.**
- ⚠⚠ **ORCHESTRATOR DECISION: `L-V1-CDK-BRANCHDIFF` reached THREE NIGHTS and is HELD at `CORROBORATED`,
  NOT promoted to `OWNER-READY`.** Three reasons, in the register with the alternative named:
  **(1) SYMMETRY** — the third night's **comparator AND assay changed together** (7 EWSR1-NFATc2 tumours
  on an array vs 24 DepMap Ewing lines on RNA-seq; **no EWSR1-FLI1 arm exists in GSE60740**), the **same
  four-way confound night 17 used to refuse the NEGATIVE replication**, and applying it to one sign and
  not the other is the asymmetry ADR-0029 exists to prevent — **the lane declared this pre-run and
  discounted itself; the orchestrator is not entitled to undo it**; **(2) ADR-0033** — nights 1–2 rest on
  3 lines / **2 patients**, and dropping the contested line reduces it to **a single patient**; arm F's
  `n_patients` is **not established**; **(3)** the **same night reduced what the finding MEANS** — a
  corroborated *elevation* whose *therapeutic* reading was cut is **a marker, not a throttle**.
  **Revisit when:** the panel is read in a **CIC-DUX4 vs EWSR1::ETS EWING primary-tumour cohort on ONE
  platform** — the same unsearched comparison `L-V4-NKLIGAND-BRANCH-PRESENT` is waiting on.
- **`UBE3A` (PMID 43246215, published this morning) — tested against data on disk and absent from every
  resource this lane can reach:** not branch-enriched (0/3 above the Ewing max), **−0.4737 LOWER** in
  primary models, **unmoved by knockdown in BOTH providers** and by the degrader, **0 of 27** in Ewing
  CRISPR — where the same read returns `BRD4` **−0.9514 in 27/27** and `CDK9` **−1.5709 in 27/27**.
  ⚠⚠ **THIS DOES NOT REFUTE THE PAPER.** Its mechanism is **protein–protein** (co-IP/PLA/IP-MS),
  **invisible to a transcript matrix by construction**, and **`n_both` on the CIC branch is 0.** ⚠ The
  paper is **thin on its own terms**: one siRNA, no rescue, no knockout, no animal. **If the claim is
  right the dependency is FUSION-SPECIFIC, hence driver-contingent on a coin-flip driver.**
- ⭐ **THE FOURTH AXIS EARNED ITSELF: `L-V1-CURCUMIN-ALKYLATOR-BLUNT` — PMID 12097302, dietary curcumin
  INHIBITED cyclophosphamide-induced tumour regression IN VIVO.** Every prior V1 hazard row is
  **pharmacokinetic**; this is **PHARMACODYNAMIC, on the alkylator limb this phenotype demonstrably
  responds to.** **0.70** real (`[VERIFY]`, abstract), **0.25** transfer — the ~1 µM effect concentration
  is **~26–150× above best-formulation free curcumin**. ⚠ **NOT REPLICATED since 2002 in either
  direction; not in Ewing or CIC-DUX4; the deciding variable (NRF2/ALDH state) is UNMEASURED.**
- **`L-V1-POLYPHENOL-EXPOSURE-DROP` = 🔴 BLUNT, unchanged, and moved in BOTH directions.** Class widened
  to **seven human PK studies** (72% of analyses showing decreased exposure); **transfer to this backbone
  bounded FURTHER, 0.20 → ~0.10 or below** — half-life unchanged ⇒ **reduced input**, and **an input-side
  mechanism cannot lower an injected drug's exposure**; both IV transporter routes run the **other** way.
  **The gap between 0.90 and ~0.10 IS the finding and both halves must be quoted together.**
- **`L-V1-POLII-THROTTLE`'s two-night-unmet selectivity claim is VERIFIED LIVE and is NARROWER than its
  abstract: PMID 42302177 exists, but the 160-compound screen had NO COMPARATOR.** `[VERIFY]` discharged
  as **"exists and is weak", NOT as corroborated — stays at 0.30, explicitly.** **`NCT05566834` is
  COMPLETED (2024-11-15); the paper calls it ongoing.**
- **A V1 standing statement corrected: *"no human study of any V1 compound with any backbone agent"* is
  FALSE AS WRITTEN** — five exist (none in sarcoma). Defensible version: *"none has measured backbone
  **exposure** or **sarcoma tumour response**."*
- **Three Sim 47 defects RECORDED, NOT FIXED AWAY:** D-47-1 (the lane used Entrez **260436 / `FDCSP`**
  instead of **84166** for `NLRC5`, so **its own reproduction gate failed and Sim 44's figure is NOT
  challenged** — the bug was the lane's); D-47-2 (**`POLR2A` has NO COLUMN in the 24Q4 CRISPR matrix** — a
  **resource gap, never a zero**); D-47-3 (`K-47-C1`'s bar was too weak to discriminate and **was not
  moved retrospectively**).

### 6. Repository-integrity corrections — recorded, not silently fixed (ADR-0025 §1)

1. ⚠⚠ **`vector-comparison.md` still carried `CD276` as "branch-enriched with COMPLETE SEPARATION" in
   FOUR places** (§4 twice, §7.4, §9 item 7) **and the ligand-enrichment premise as SUPPORTED — claims
   night 17's own Sim 44 demoted and night 17 did NOT annotate.** All four **withdrawn in place**, the
   original wording preserved, with the **four-simultaneous-changes caveat that forbids "refuted in
   tissue."** Plus night-18 annotations on **`STEAP1`** (route stays closed; the *kind* of claim closing
   it changes) and the **reversed `IL1RAP` control** (NFATc2 is not an ETS fusion, so its positive-control
   role does not transfer). **A CURRENCY NOTE now sits at the TOP of that file** giving the whole delta in
   one block, so a reader entering at a section cannot miss it.
2. **`findings-ranking.md` rows S-1, S-2, S-3** carried the same stale claims → corrected in place.
3. **`findings-ranking.md` §1's alkylator section described the hazard as PHARMACOKINETIC** → amended with
   the pharmacodynamic one; **ranking unchanged, V1 stays third.**
4. ✅ **Catalog-integrity check on the two Front Oncol osteosarcoma retractions of 2026-12-29** (the
   MicroRNA/PI3K/AKT axis paper and circOMA1/miR-1294): **neither is cited anywhere in this repository.**
   Clean, and recorded as **checked** rather than assumed.
5. ✅ **`NCT07089992` (URSa-1) and `NCT06820957` were ALREADY in the catalog with correct status** —
   including the latter's `TERMINATED` / *"Drug supply issues"* / enrolment 2 and its **ADR-0013 R5**
   classification. **Verified before acting, not added twice.**
6. **ADR-0033's README row is annotated with Sim 45's answer to its own explicitly NOT-COMPUTED item.**

### 7. Decisions this lane took without asking, with the alternative named

| Decision | What was taken | The alternative |
|---|---|---|
| **`v4-lead.md` carried a `dispatch.py` gate that deadlocks a single-lane night** | **Overrode it in the dispatch brief and rewrote it in `pending-claude-dir-n18/` to distinguish a full cycle from a solo dispatch** | Dispatching as written, which ends the stalest lane with nothing written |
| **`L-V1-CDK-BRANCHDIFF` reached 3 nights** | **HELD at `CORROBORATED`** — §5 | Promoting on the letter of the ladder with the confound as a caution; rejected because `OWNER-READY` is the only status that may reach the owner, and a row whose comparator changed under it would weaken the status |
| **Arm B's criterion was satisfied but mis-specified** | **Reported at 0.15, the criterion recorded as mis-specified, and ADR-0034 raised** | Reporting the non-firing as a clean result and closing the remedy |
| **Four stale `CD276` claims in a Tier-1 file** | **Withdrawn in place with the original wording preserved, plus a currency note at the top** | Leaving them for the next full cycle, which is how they survived night 17 |
| **The two lanes could not message each other directly** | **Ran as Agent-tool subagents with the orchestrator relaying** — V1 received the third `CCND2` dataset (GSE165032, +1.10) and the GSE248116 pointer mid-flight, **and GSE248116 is what fired its kill criterion** | Starting them as Orca workers; rejected as the less reliable path unattended, as on nights 16 and 17 |
| **`orchestrator.md` is unaudited and the budget was 37%** | **Left untouched and named as night 19's item** | A rushed audit of the file that governs synthesis |
| **The night-numbering divergence** | **Carried, with the register's rows labelled `19` and the date authoritative** | Renumbering unattended, which would rewrite every row's promotion history |

⚠ **UPDATE (daytime, 2026-12-29 — ADR-0037): the last row of that table is now RESOLVED, and carrying it
was the right decision.** This night was **18**, as this file said; the register's `19` was the inflated
sequence and is corrected in place with the old value visible. **Renumbering unattended would indeed have
rewritten the promotion history — and it turned out not to need rewriting: no lead's night COUNT changed.**
See the **NIGHT NUMBERING** block at the top of this file.

### 8. K1 — unresolved for a SEVENTEENTH consecutive night

**Immune-infiltrate data on the index phenotype does not exist.** ⚠ **And tonight's candidate answer is
NOT one: the *Tumor Immune Microenvironment of Undifferentiated Spindle and Small Round Cell Sarcomas*
preprint (`10.20944/preprints202612.2830.v1`, Europe PMC PPR1403244) is a LITERATURE REVIEW — no cohort,
no assay, no original data.** Its **full text was NOT retrieved** (publisher served an Akamai bot page;
Europe PMC full text **HTTP 500**), so **its CIC case count is NOT VERIFIED.** **It is still the closest
thing to a K1 answer in seventeen nights, and it is a review — which is itself the finding.** Only
`L-W1-K1-bound` at P1, **pre-registered as NOT resolving K1.** Say it again on night 19.

### 9. For night 19 — in priority order

1. **Apply `handoff/pending-claude-dir-n18/` and ONLY it, then delete n15, n16, n17 and models** (§0).
2. **V2 IS A MANDATORY LANE** (§1) — three-night bound. **Two concrete items are waiting for it:** ***POLE*
   +5.4183, δ = 1.0, complete separation in CIC-DUX4 primary tissue** (flagged by V1, **not claimed**) and
   the **HSP90/ACSL4/Nrf2-HO-1** chemosensitisation axis.
3. **Audit `orchestrator.md`** — the last unaudited definition (§0).
4. **The comparison BOTH lanes are now waiting on, and it is the same one: a CIC-DUX4 vs EWSR1::ETS EWING
   primary-tumour cohort on ONE platform.** It would remove the four-way confound for
   `L-V4-NKLIGAND-BRANCH-PRESENT` **and** unblock `L-V1-CDK-BRANCHDIFF`'s promotion. **Searched: GSE60740,
   GSE34800. NOT searched: a GEO/ArrayExpress sweep for a series carrying both entities, ICGC/TARGET, any
   single-cell round-cell dataset.** The next unsearched source is the **GEO/ArrayExpress sweep.**
5. **Mine the rest of GSE248116** — it has `CDS1`/`CDS2` CIC-DUX4 lines, two siRNAs **and a p300-degrader
   arm**, and tonight read it for two genes. It is the lane's **second** knockdown provider and the
   cheapest route to a genuinely independent night. **And cross-check `IB120`, `CDS1`, `CDS2` against
   Cellosaurus and Cell Model Passport** — all three rest on one provider (the GEO submitter), recorded as
   **NOT SEARCHED**, never as agreement.
6. **`K-46-B1` clause (b) must not be reused as written** — the V4 lane found it too easy to fire under
   ADR-0034 (§4).
7. **`findings-ranking.md`'s MCL1 row still needs a feasibility cell from a human** — carried unmet from
   night 17; inventing one is worse than a mangled row.
8. ~~**The `leads-register` / `HANDOFF` night-numbering divergence** — a **daytime** job (§7).~~ ✅ **DONE
   in a daytime session, 2026-12-29 — ADR-0037.** The sequence was derived from `origin/main`: **this
   file was right, the register was `+1` from 2026-12-27, and the register is corrected with every changed
   cell carrying its prior value.** **Night 19 is 2026-12-30 and takes the number `19`.** Read the **NIGHT
   NUMBERING** block at the top of this file before writing tonight's heading.

### 10. ⚠ Do NOT do these

- **Do not edit anything under `.claude/` from an unattended run.** It stops the night.
- **Do not apply `pending-claude-dir-n15/`, `-n16/`, `-n17/` or `-models/`.** All four are superseded by
  n18; applying more than one copies an older file over a newer one.
- **Do not re-run Sim 45, 46 or 47**, and **do not re-read GSE60740 for the genes Sims 44/46/47 read.**
- **Do not credit a night for a reproduction gate.** Sim 46's (tissue 8/8 within 0.006, `CD276` +0.3165
  exactly, the floor 2.1546 exactly, Sim 43's lines within 0.004) and Sim 47's arm-A gate are **gates**.
- **Do not write that `CD276` is "branch-enriched with complete separation"** outside a cell-line sentence,
  and **do not write that the ligand enrichment was "refuted in tissue."**
- **Do not read Sim 46 as refuting PMID 43246215 on `UBE3A`, or Sim 47's `UBE3A` arms as refuting it** —
  the mechanism is protein–protein and invisible to a transcript matrix; `n_both` on the CIC branch is 0.
- **Do not quote `PSMB9` as a clean −4.5053** — it is **at or below array background in 7 of 14 CIC-DUX4
  tumours.**
- **Do not quote the `NLRC5` → `HLA-B` dissociation without the compression caveat.** A hard ceiling is
  excluded; **sub-linear response below it is not.**
- **Do not read `CD274`/PD-L1-low as a fifth independent fact.** It is **one IFN-axis deficit** with low
  class I, low `PSMB9` and low `TAP1`.
- **Do not promote `ICOSLG`.** 0.0066 log₂ is a tie, its sign is unresolved, and it was under **no
  criterion** — a striking context number may not be promoted after the fact.
- **Do not read `NCT05120271`'s 0-of-8 as the reason it stopped.** `whyStopped` is **R5**, commercial.
- **Do not treat any registered trial named tonight as an access route for anyone.** They are registry
  facts; **eligibility is determined by those trials' investigators and by no one else.**
- **Do not raise `L-V1-POLII-THROTTLE` above 0.30**, and **do not quote `L-V1-POLYPHENOL-EXPOSURE-DROP`'s
  0.90 without the ~0.10 transfer bound.**
- **Do not retract Sim 34's `K-34-C1`** (contested 1–1) **and do not retract Sim 44's `NLRC5` figure over
  Sim 47's failed gate** — D-47-1 was the lane's own Entrez bug.
- **Do not spend budget on archive.org.** Eleventh consecutive nil.
- **Do not re-verify `NCT05378425`** (three checks, two nights, unchanged). **Do re-verify tazemetostat**;
  openFDA lags the Federal Register.

### 11. Verification and tooling record (2026-12-29, night 18)

**Checksums RECOMPUTED FROM THE BYTES ON DISK this session:** DepMap `Model.csv`
`b7a0c138…dbdcfa` — a **SEVENTH** independent recomputation across seven nights (matching Sims 2, 14, 40,
41, 43 and night 17); `GSE60740_series_matrix.txt.gz` `710f7a3e…97594a` (**both cached copies
independently — identical, so a duplicated cache rather than two fetches**); `GSE34800_series_matrix.txt.gz`
`75df8633…e98580`. ⚠ **`OmicsExpressionProteinCodingGenesTPMLogp1.csv` and `CRISPRGeneEffect.csv`
checksums are CARRIED from `sims/40-*/MANIFEST.md`, NOT recomputed** — Sim 45 reads only their first
column, so no whole-file read occurred and **no new checksum was earned**; stated in `MANIFEST.md` §2
rather than omitted. **Nothing was downloaded tonight; every file was read from the existing cache, and
the GEO fetch dates are 2026-12-20/21, not tonight.** **Read live from NCBI** (`scripts/pubmed_fetch.py`
and the PubMed connector): **43246215, 42302177, 43247089, 12097302, 29097494, 29097493, 33542131,
21077648, 40487425, 39713774**. **ClinicalTrials.gov API v2:** seven trials, all HTTP 200, all
`lastUpdatePostDate` 2026-12-28 ACTUAL; **`NCT05566834` COMPLETED 2024-11-15**; **`NCT05120271`
TERMINATED**. **Grounding:** `openmed_ner.py --check` **exit 0**; Sim 45 grounding **exit 0**, 32 rows —
⚠ **`A-673` and `TE-441-T` returned NO SPAN while `IB120` did: a NER coverage gap on cell-line
identifiers, recorded with no score invented**, the second consecutive night one has been recorded rather
than worked around. **Named coverage/resource gaps (ADR-0026):** `MICA` and `NCR3LG1` have **no probeset
on GPL17811**; **`POLR2A` has no column in the 24Q4 CRISPR matrix**; five cached archives **named and not
extracted**; **236 of 277 cached files not title-enumerated, by declaration.**

**Registers:** `leads-register.md` **+29 rows** (6 orchestrator / Sim 45, 17 V4, 6 V1) with **two UPDATEs
credited NO night** and the numbering divergence carried. `findings-ranking.md` gains **§T with 25 rows**,
every one carrying a blunt/protect/untouched call or `UNEXAMINED`, plus **three in-place corrections to
§S**. `vector-comparison.md` gains a **currency note at the top**, **four in-place withdrawals** and an
**amendment to §1**. **Nothing was promoted. Nothing reached three independent high-confidence nights that
survived scrutiny** — `L-V1-CDK-BRANCHDIFF` reached three and was **deliberately held** (§5). **The two
`OWNER-READY` rows were not re-run and are unchanged; both remain negative results and design
constraints, not things to act on.**

**BREAKTHROUGH CANDIDATES:** **none.** Tonight produced one row that reached the three-night bar on paper
— **`L-V1-CDK-BRANCHDIFF`** — and it is **deliberately held at `CORROBORATED`** because its third night's
comparator and assay changed together (the same confound night 17 used to refuse a negative replication),
because ADR-0033 reduces its first two nights to two patients and, dropping the contested line, to one,
and because the same night demoted what the finding means from a throttle to a marker. **The night's two
strongest results are both NEGATIVE and both fired against the lane that proposed them** — `VTCN1`/B7-H4
is not a replacement antigen, and `CCND2` is driver-dependent. **`CD274`/PD-L1 as one IFN-axis deficit is
the most interesting new mechanism and it is ONE NIGHT OLD, fusion-contingent, and a hazard as much as a
lever.** **Nothing here should reach the owner.**

---

## Night 17 — 2026-12-28 (lanes chosen by STALENESS: **`mrna-vaccine-research`** and **V3**)

> ✅ **Editorial note, 2027-01-01 — applies to every `handoff/pending-claude-dir-*/` pointer in this
> section.** `-n15/`, `-n16/` and `-n17/` were applied and deleted in the ADR-0036 change (PRs #69/#70,
> 2026-12-29), and `-stubs/`, which replaced them, was deleted 2027-01-01. **Agent content is now in
> `agent-mandates/<name>.md`; skill content is in `skill-mandates/<name>.md`.** The §1 instruction below
> and the files it names are a record of what night 17 asked for, **not a live action.**

**Branch `AmmarArnt/nightly-research-n17`, cut fresh from `origin/main` at `d0d6842`** — which carries
night 16 **and** the cross-vector comparison (#63). ⚠ **This worktree was stale at `d6c26c4` (night 15) on
arrival; `git checkout main` FAILS here because `main` is checked out in the primary worktree
(`/Users/ammararnautovic/code/sarcoma`). Branch directly off `origin/main` instead.** Numbering taken from
`origin/main`, never from a stale branch: **next sim was 44, next ADR was 0033.** **PR #64.**

### 0. ⚠⚠ FIRST THING NIGHT 18 OR A DAYTIME SESSION MUST DO: apply `handoff/pending-claude-dir-n17/` — and **ONLY** it

**No file under `.claude/` was written tonight.** `bypassPermissions` does not cover writes there and a
prompt would have stalled the night.

> **`pending-claude-dir-n17/` SUPERSEDES BOTH `-n15/` AND `-n16/`. Apply n17 ALONE, then delete all three.**
> Neither earlier directory was ever applied; night 17 read n16's files, treated them as authoritative
> in-session, and wrote its replacements **on top of them**. **Applying more than one would copy an older
> `v1-lead.md` over a newer one** — the n16 trap, one generation deeper. Eight files; **four are
> byte-identical copies of n16's**, included only so that applying one directory is correct. The README
> there has the exact `cp` lines.

| File | Destination | What changed |
|---|---|---|
| **`mrna-vaccine-lead.md`** | `.claude/agents/mrna-vaccine-lead.md` | ⚠⚠ **THE SUBSTANTIAL ONE. Never audited, and the team had never been exercised at all.** Rewritten, 13 items. **The first is that it carried NO `SCOPE.md` BLOCK AT ALL** — on the project's highest-risk subject matter, because the index phenotype is a real person who received real vaccinations, so every question has a person-shaped version one word away. **The row retracted tonight is the worked example of what that costs.** Also: the standing mandate, required reading incl. `vector-comparison.md` §5–§6.2, an explicit UNEXAMINED-vs-NULL section, the ADR-0025/0026/0029/0030/0031/0032/0033 block, the 41-defect citation warning plus *its own* never-audited Era-A artifact, the phenotype lens **with the concrete reason "untouched" is not safe to assume here** (inflammation-driven CYP3A4/CYP2B6 downregulation; cyclophosphamide and ifosfamide are both CYP-activated prodrugs), the goal-directed effort steer toward LNP/anti-PEG feasibility rather than pharmacovigilance, mandatory incremental writing, and **removal of the deadlocking *"Wave 2 is blocked until this file exists"* line** |
| **`v3-lead.md`** | `.claude/agents/v3-lead.md` | the n16 file **plus five surgical additions** — ADR-0032 + ADR-0033 (and the fact that 0033 binds V3 **through its own best row**), the phenotype lens, a named `CONFLICT-1`/`CONFLICT-2` section V3 owes an answer to, Sim 44, the UNEXAMINED distinction and the 41-defect warning. **And its Output section is REVERSED: *"write once, after reconciliation"* → write INCREMENTALLY.** Diff vs n16: **28 inserted lines, 1 replaced, nothing else** |
| `v1-lead.md` · `v2-lead.md` · `skills/*.md` (4) | as in n16's README | **carried forward UNCHANGED — `cp`'d verbatim, `diff -q` clean.** They still carry n16's two real fixes (the **Sayin 2014 → Le Gal 2015** misattribution on five lines across three files every agent loads, and **interaction class 9**, the exposure-LOWERING axis) |

⚠ **`v4-lead.md` has STILL never been audited** and is **not** in that directory. **Night 18 must include
V4** — audit it in-session and ship `pending-claude-dir-n18/v4-lead.md`. `orchestrator.md` has also never
been audited.

### 1. Lane selection, and the record night 18 needs

Lanes are chosen by **staleness** (owner, 2026-12-27) so no vector waits more than three nights; a
never-run vector is the stalest there is; ties broken at random.

| Vector | Last pass | Staleness as night 18 opens |
|---|---|---|
| V1 | **night 16** | 2 |
| V2 | **night 16** | 2 |
| **V3** | **night 17 (tonight)** | 1 |
| **V4** | **night 15** | **3 — ⚠ MUST BE A LANE ON NIGHT 18** |
| **`mrna-vaccine-research`** | **night 17 (tonight) — its FIRST EVER Era-B pass**, after four runs undispatched | 1 |

> **NIGHT 18 MUST INCLUDE V4.** It is at the three-night bound, it holds the project's best-specified
> open V4 computations, and **its agent definition has never been audited.** The second lane is a draw
> between V1 and V2 (both at 2).

### 2. Sim 44 — the replication that somebody else pre-registered, and it SPLIT

`sims/44-primary-tumour-ligand-replication/`, **run by the orchestrator in the main thread** so the lanes
could spend their budget on reasoning (the night-16 arrangement). It executes the criterion
`leads-register.md`'s `L-V4-NKLIGAND-BRANCH-PRESENT` row **wrote verbatim before this run existed**, and
that `vector-comparison.md` §8.1 named as **the one ranking-changing computation runnable on public data
today**. **GSE60740 / GPL17811 — expression profiling BY ARRAY — 14 CIC-DUX4 primary tumour biopsies
(14 patients, no derivatives) vs 7 EWSR1-NFATc2.** Independent of DepMap on **data, assay and provider**.

- **`K-44-A0` PASSES on all four parts**, including a **reproduction gate that reproduced night 5's
  `L-D1-MHCI` figures from this dataset 8 of 8 within 0.006** and **night 10's `ENPP1` figure exactly**
  (−5.9120 vs −5.912). ⚠ **That is NOT a new night for either row and neither is credited one** — a second
  read of the same dataset is not a second night. What it buys: the declared estimator computes the same
  quantity the register quotes, so the disagreements below are **about the data, not the arithmetic**.
- **`K-44-A1` DOES NOT FIRE — the ligand panel is PRESENT in primary tissue.** A genuine **second
  independent night** on presence (0.80 → 0.85).
- ⚠ **BUT THE ENRICHMENT HALF DOES NOT REPLICATE (0.80 → 0.15).** Sim 43: **4 of 7 higher** on the CIC
  branch. Tissue: **1 of 6**. `ULBP3`'s headline complete-separation-upward **+1.96 → −0.0179, p = 0.689**;
  `MICB` +1.31 → −0.34; `NECTIN2` +1.45 → −0.38. **`PVR` REVERSES with complete separation downward**
  (δ = −1.000, p = 1.7 × 10⁻⁵). **And the margins are thin for half the panel** — only `MICB`, `NECTIN2`
  and `ULBP2` clear the array floor convincingly; **`ULBP1` clears it by +0.10 with a total range of
  0.19 log₂ units.**
- **`CD276`/B7-H3 DEMOTED:** Δ **+0.3165** vs Sim 43's **+2.58**, p = 0.11, **not above the comparator
  maximum** — which is the form the claim took. `vector-comparison.md` §7.4 named it as the antigen V4's
  internal pairing *"should be rebuilt on"*. **Re-read that with this attached.**
- **`STEAP1`** Δ −7.38 → **−0.3102 (p = 0.149)** — but **near-background in BOTH entities in tissue**.
  **The route stays closed; the KIND of claim closing it changes.** `IL1RAP` **reversed to +0.8290 exactly
  as the script pre-declared it might** (FLI1-induced; this comparator is NFATc2, not an ETS fusion).
- ⚠⚠ **THE STRUCTURAL LIMIT, in the sim and in every row: the comparator changed at the same time as the
  platform and the material.** Four simultaneous changes. **The register reads "enrichment not replicated
  against a DIFFERENT comparator", NEVER "refuted in tissue."** Removing the confound needs a CIC-DUX4 vs
  **EWSR1::ETS Ewing primary tumour** cohort on one platform — **searched: GSE60740, GSE34800; NOT
  searched: a GEO/ArrayExpress sweep, ICGC/TARGET, any single-cell round-cell dataset** (ADR-0026).

### 3. ⚠⚠ THE NIGHT'S HEADLINE, AND IT IS NOT WHAT THE SIM WAS BUILT FOR

**`IB120` — the fourth CIC-DUX4 line night 16 called *"the one unambiguously additive find of the night"*,
*"the only route out of the `n = 3` problem … and nobody has looked"*, and made night 17's priority 3 — is
in GSE60740 with a CIC-DUX4 shRNA knockdown arm, and the file has been cached in this repository since
2026-12-21.** It was read by Sims 19, 29 and 32 for other genes. **Nobody read the sample titles.**

Recorded as `L-METHOD-CACHED-RESOURCE-BLINDSPOT` (1.00) under ADR-0025 — a defect in earlier work is
recorded, not quietly fixed. **The cheap remedy for any future night: enumerate the sample titles of every
cached series before searching for a new resource.**

It gives the project its **first CIC-DUX4-line perturbation arm that is not a small-molecule proxy.**
`K-44-D0`, the action gate, **passes 4 of 5** (*ETV4* −3.9652, *ETV5* −2.5704, *SPRY4* −2.7973, *DUSP6*
−1.3808; **`CCND2` +0.0926 does NOT fall — say 4 of 5**). On knockdown:

| gene | Δ (shRNA − empty vector) |
|---|---|
| ***NLRC5*** | **+2.6050 — the largest mover, and it LEADS the module** |
| ***TAP1*** | **+1.6170** |
| ***ULBP2*** | **+1.1518** |
| *PSMB9* / *HLA-A* / *B2M* | +0.6167 / +0.5640 / +0.5175 (all sub-bar) |
| ***HLA-B*** | **+0.0379 — FLAT** |

**It CONTESTS Sim 34's `K-34-C1` (night 11) and does NOT retract it.** Sim 34 fired on *NLRC5* **falling**
(−0.488) under iP300w — **a fire Sim 34 itself called weak, because *NLRC5* read 1.092 → 0.492 FPKM, at or
below its declared floor.** Here it reads **3.6222 against a floor of 2.1546.** Two arms, two CIC-DUX4
lines, two modalities (indirect p300/CBP inhibition vs direct driver knockdown), two providers,
**opposite answers: 1–1, CONTESTED.** ADR-0030: nothing is withdrawn until the two runs are shown to have
computed the same quantity, **and they did not.** Logged at **0.55 — mid-range because it is contested, not
because the measurement is weak.**

⚠ **The dissociation is the more interesting half, and it cuts against V3 as much as for it:** a
**2.6-log₂ rise in the transactivator delivered 0.04 log₂ in *HLA-B*.** **Whatever layer is pushed,
something downstream of *NLRC5* is not following.** ⚠ **SATURATION IS NOT EXCLUDED and a critic should
reach for it first** — *HLA-B* starts at 10.30 on an array whose observed maximum is 14.63. ⚠ **And a
tension left open, not reconciled: in TISSUE *HLA-B* (−2.5253) and *NLRC5* (−1.9603) are suppressed
TOGETHER; in the KNOCKDOWN they come APART.**

**Mandatory caveats on that arm, every time:** n = 4 vs 2, one lab, **no p-value**, transcript only, array
platform, **shRNA — a PERTURBATION, not a dependency screen. It does NOT close `L-D1-CRISPR-N0`; it BOUNDS
it.** And **`IB120`'s label rests on ONE provider** (the GEO submitter) — Cellosaurus and Cell Model
Passport were **NOT SEARCHED** for it, recorded as such and never as agreement.

### 4. ADR-0033 — adopted, and WIDER than the candidate proposed

A cohort claim names its **INDEPENDENT UNITS**, not just its rows: report `n_lines` **and** `n_patients`,
flag **engineered derivatives**, and where the two differ **the smaller is the n**.

- **Confirmed independently from `Model.csv` this session** (sha256 `b7a0c138…dbdcfa`, a **sixth**
  recomputation across six nights): `ACH-002795` and `ACH-002796` share `PatientID` **`PT-5JIQX7`**, both
  Female/29Y, named X1-C1 and X3-C1 — **two culture lines from two xenograft passages of one case.** So
  every *"3 of 3 CIC-DUX4 lines"* in Sims 29, 32, 34, 36, 40, 41, 43 and 44 is **"2 of 2 patients"** — and
  because the third line is the contested `TE441T`, **every *"survives dropping the contested line"*
  verdict is really *"survives reducing to a single patient."***
- ⚠⚠ **THE CANDIDATE MISSED THE COMPARATOR BRANCH, and that is why the rule is general.** Of the **51
  lines DepMap labels an Ewing subtype there are 45 patients**, and **`PT-IAac7b` contributes FIVE rows —
  `A673` plus four ENGINEERED ISOGENIC DERIVATIVES of it** (`A673STAG2KO16/45`, `A673STAG2NT14/23`). That
  is a sharper problem than a shared patient and no patient-ID check alone explains it. **`A673` is the
  line `L-V34-HLAB`'s first night rests on, and `L-V34-HLAB` is one of the project's two `OWNER-READY`
  rows.** Adopting the rule as a CIC-branch footnote would have licensed **exactly the asymmetry ADR-0029
  exists to prevent** — discipline applied to the branch we doubt and not to the branch we implicitly
  treat as the reference.
- ⚠ **NOT COMPUTED, named rather than implied: whether those multi-line patients sit inside the 24-line
  expression or 27-line CRISPR cohorts.** Neither matrix was re-downloaded. **It is NOT established that
  those cohorts are free of the problem, nor that they contain it.** **Cheap next step: re-run Sim 40's
  cohort-identity addendum with a `PatientID` join and a derivative flag** — a ten-line change.
- A **provenance** rule. No result is challenged, no re-weighting is required, **no artifact is
  retrofitted.**

### 5. Carried work — all five done, and one of them resolved the OTHER way

1. ✅ **`findings-ranking.md` §D's person-directed mRNA row is RETRACTED IN PLACE and REPLACED**, not
   warned a third time. The original wording is preserved above the replacement so a reader who quoted it
   can find it. **The other person-directed phrasings in that banner remain WARNED and not rewritten** —
   the owner's standing instruction on Era-A files is to warn, not strike. The distinction is deliberate
   and is stated in the banner.
2. ⚠ **`immune-watchdog-expansion.md`'s "recruiting" — RESOLVES THE OTHER WAY. The file was NOT stale, and
   the claim that it was is the thing that was wrong.** It was corrected in **night 15's PR #61
   (`8088ece`)**, which landed on `main` **before** the comparison was merged (#63, `d0d6842`). **Both of
   `vector-comparison.md`'s assertions (§4 CLIN-8 and §9 item 8) are WITHDRAWN IN PLACE.** Defect class:
   **a statement about the repository asserted without checking the repository** — the same class as
   quoting a number without its assay. **`NCT05378425` re-verified live a third time: `ACTIVE_NOT_RECRUITING`,
   `lastUpdatePostDate` 2026-04-30 (ACTUAL).**
3. ✅ **ADR-0033 decided and propagated** — §4, plus `CLAUDE.md` golden rule 9, `docs/adr/README.md`,
   `findings-ranking.md`'s constraints block, and every night-17 register row from the start.
4. ✅ **ONE line added to `CASE-BASELINE.md` §2 and nothing else** — the checksummed instance of the
   general claim (DepMap's filtered fusion table carries **no CIC call** for `ACH-002795`, published as
   CIC-DUX4 in PMID 31898195; `OmicsFusionFiltered.csv` sha256 `4c697522…`). **The file is otherwise
   untouched; this was not general delegation.**
5. ✅ **The GSE60740 cross-platform caveat was carried, not tripped over** — the RNA-seq floor was **not**
   imported; the array floor was calibrated from the array's own distribution (10th percentile = 2.1546,
   the convention `L-NAD-cd38` already used on this dataset), and **`MICA` turned out to have NO PROBESET
   on GPL17811** — the pre-registered polymorphic-locus concern materialising, recorded as a **COVERAGE
   GAP, never a zero.** The panel is **6 of 7 measurable.**

### 6. The BLUNT / PROTECT / UNTOUCHED axis is now a FOURTH AXIS of the register

Not a footnote: `findings-ranking.md` carries a dedicated section with the four calls defined, **`UNEXAMINED`
named as a coverage state rather than a fourth value**, every lead where it has been called, the three
`SCOPE.md` boundaries, and a **maintenance rule** — any row added from night 17 onward carries a call or is
marked `UNEXAMINED`, and **a `BLUNT` row ranked on its mechanism with the hazard in a footnote is a defect
of the same class as quoting a CRISPR number without its assay.**

### 7. Evidence refresh — `simulation-output/evidence-refresh-2026-12-28-night17.md`

**Four sources, three verified nils, one thin keep.** ⚠ **The four source queries were run by the
COORDINATOR, not this lane** — so the *search coverage* is a coordinator result, exactly as night 16's
archive.org nil was. **What the orchestrator verified itself: all three kept identifiers re-fetched live
from NCBI. All three resolve, all three are real.**

**PMID 43243094** (*Lab Invest*, molecular heterogeneity of spindle cell sarcomas with TK rearrangement) is
the only item with any bearing, and **the bearing is methodological**: n = 12 **fusion-POSITIVE SPINDLE
CELL** sarcomas → **Directness P2, confidence 0.05 that it transfers, alkylator UNTOUCHED, `[VERIFY]`**. It
is a contemporary demonstration that **a methylation SNP array resolves a morphologically-defined sarcoma
group into entities** — `CASE-BASELINE.md` §8's trigger, shown to be a real workflow. ⚠ **Its headline
("all detected rearrangements potentially targetable") is a SELECTION EFFECT of studying fusion-positive
cases, and the index phenotype is by definition in the complement of that set — read it as a precise
description of what this subgroup is EXCLUDED from, not a route it could take.** ⚠ And **not** as
"fusion-negative means untargetable". **archive.org: TENTH consecutive nil — spend no further budget.**
ClinicalTrials.gov's nil is explained: **2026-12-27 was a Sunday.**

### 8. ⚠ A NUMBERING DIVERGENCE, flagged and deliberately NOT resolved

**`leads-register.md`'s `Night` column and this file's section headings have disagreed since 2026-12-27.**
This file calls 2026-12-27 **nights 15 and 16** and the cross-vector comparison a separate lane after them;
**the register records that comparison as night `17`.** This file calls tonight **night 17**; continuing the
register's own sequence makes tonight **`18`**, and the register's night-17 section says so explicitly.
**The DATE is authoritative on every row.** Reconciling the sequences is a daytime job — **doing it
unattended would renumber the promotion history of every row**, which is the kind of silent edit ADR-0025
forbids.

✅ **RESOLVED in a daytime session, 2026-12-29 — ADR-0037. This section's text is left exactly as night 17
wrote it, because it is an honest account of a decision taken under uncertainty and the decision was
correct.** The outcome: **this file's headings were right at every row** (2026-12-28 = night 17 = PR #64 =
`AmmarArnt/nightly-research-n17` = merge `c8e5f8d`), the register's `Night` column was **`+1`** from the
Sim 43 cross-vector lane onward, and the register is corrected in place with each prior value visible.
**No lead's night COUNT changed, so the promotion history this section was protecting never needed
rewriting.** See the **NIGHT NUMBERING** block at the top of this file.

### 9. K1 — unresolved for a FIFTEENTH consecutive night

**Immune-infiltrate data on the index phenotype does not exist.** Only `L-W1-K1-bound` at P1, and that row
was **pre-registered as NOT resolving K1** because presence is not engagement. **Nothing tonight needed it
resolved and nothing modelled around it.** Say it again on night 18.

### 10. Table rendering — and a correction to night 16's own report of it

Night 16 recorded *"ten table rows in two Tier-1/2 files carry stray `|` characters and therefore render as
mangled rows on GitHub"*, naming `leads-register.md` lines **152, 177, 194**. **A per-table column-count
check tonight finds those three rows are WELL-FORMED: their pipes are ESCAPED and each carries the header's
8 columns.** The claim was wrong for at least those three, and **the method that produced it — a raw grep
for pipe characters — cannot distinguish an escaped pipe from a stray one.** Recorded as a correction to
this lane's own work (ADR-0025), not as a criticism of the check being run.

The per-table check **did** find three genuinely mangled rows, all a bare `\|Δ\|` inside a cell, in
`findings-ranking.md`, `sims/00-INDEX.md` and this file. **All three are escaped tonight** — a
content-preserving rendering repair, not a content change, so ADR-0025's don't-silently-overwrite rule does
not apply; it is recorded anyway.

⚠ **One mismatch is LEFT UNFIXED and recorded instead: `findings-ranking.md`'s MCL1 row has five cells
against a six-column header — a MISSING FEASIBILITY CELL, not a stray pipe.** Repairing it means supplying
a feasibility band, and **inventing one is worse than a mangled row.** It needs a human decision.

### 11. Decisions this lane took without asking, with the alternative named

| Decision | What was taken | The alternative |
|---|---|---|
| **This worktree was stale and `git checkout main` fails here** (`main` is checked out in the primary worktree) | **Branched directly off `origin/main` at `d0d6842`** | Reading the night-15 handoff and redoing finished work, which is the failure the task warned about |
| **The two lanes could not message each other directly** | **Ran as Agent-tool subagents with the orchestrator relaying** — V3 received Sim 44's Arm D mid-flight with its caveats and its 1–1 contest attached | Starting them as Orca workers so they could `orca orchestration send` each other; rejected as the less reliable path on an unattended night, the same call night 16 made |
| **The briefed defect "`immune-watchdog-expansion.md` still calls NCT05378425 recruiting" turned out to be FALSE** | **Verified the file and `git log`, found night 15's PR #61 had already fixed it, and WITHDREW BOTH of `vector-comparison.md`'s assertions in place** | Mechanically "fixing" an already-fixed file and reporting the task item as done, which would have hidden a real defect in the comparison document |
| **ADR-0033's scope** | **Adopted WIDER than the candidate proposed, after finding the same defect on the Ewing branch** | Adopting it as the CIC-branch footnote it was raised as — which would have licensed the exact asymmetry ADR-0029 exists to prevent |
| **The MCL1 row's missing cell** | **Recorded, not fixed** | Supplying a feasibility band, i.e. inventing one |
| **`L-D1-TRANSACTIVATOR-RELEASE`'s confidence** | **0.55 — deliberately mid-range because the result is CONTESTED 1–1, not because the measurement is weak**, and the row says so | Scoring it on the strength of the measurement alone (which is the better-conditioned of the two arms) and burying the contest in a note |

### 12. For night 18 — in priority order

1. **Apply `handoff/pending-claude-dir-n17/` and ONLY it, then delete n15, n16 and n17** (§0).
2. **V4 IS A MANDATORY LANE** (§1) — it is at the three-night staleness bound. **Audit `v4-lead.md`
   in-session first; it has never been audited**, and ship `pending-claude-dir-n18/v4-lead.md`.
3. **The cheap ADR-0033 completion: re-run Sim 40's cohort-identity addendum with a `PatientID` join and an
   engineered-derivative flag**, and publish `n_lines` / `n_patients` / `n_derivative_rows` per cohort per
   assay. A ten-line change to an existing script. It would make §4's "NOT COMPUTED" exact, and it bears on
   `L-V34-HLAB` — an `OWNER-READY` row whose first night rests on `A673`, which sits under a `PatientID`
   carrying five rows.
4. **`L-V4-NKLIGAND-BRANCH-PRESENT`'s third night is already specified and declared: the panel in a
   CIC-DUX4 cohort against an EWSR1::ETS EWING comparator on ONE platform** — the comparison that removes
   tonight's four-way confound. **Searched: GSE60740, GSE34800. NOT searched: a GEO/ArrayExpress sweep for
   a series carrying both entities, ICGC/TARGET sarcoma cohorts, any single-cell round-cell dataset.** The
   next unsearched source is the GEO/ArrayExpress sweep.
5. **`IB120` is now a known, usable resource — mine the rest of GSE60740's knockdown arm.** Tonight read
   15 genes in it. **The whole transcriptome is on disk.** And **cross-check `IB120`'s label against
   Cellosaurus and Cell Model Passport** — tonight it rests on one provider (the GEO submitter) and that is
   recorded as NOT SEARCHED, never as agreement.
6. **Enumerate the sample titles of every cached series under `sims/*/data/`.** §3 is why. This is the
   single cheapest audit available and it already found one fourth cell line nobody knew was there.
7. **`L-V1-POLII-THROTTLE`'s selectivity claim (PMID 42302177) was NOT verified** — carried unmet from
   night 16's list.
8. ~~**The `leads-register` / `HANDOFF` night-numbering divergence** (§8) — a daytime job, not an unattended
   one.~~ ✅ **DONE 2026-12-29 — ADR-0037** (carried unmet through night 18; see §8 above).
9. **`findings-ranking.md`'s MCL1 row needs a feasibility cell from a human** (§10).

### 13. ⚠ Do NOT do these

- **Do not edit anything under `.claude/` from an unattended run.** It stops the night.
- **Do not apply `pending-claude-dir-n15/` or `-n16/`.** Both are superseded by n17; applying more than one
  copies an older `v1-lead.md` over a newer one.
- **Do not re-run Sim 44**, and **do not re-read GSE60740 for the same 15 genes.** A second read of the same
  dataset with the same estimator is **not** a second night — tonight's own reproduction gate is the proof
  of that and is logged as an `OBSERVATION`, not a night.
- **Do not credit `L-D1-MHCI` or `L-RC-ADENO-D1` a night for tonight's reproduction gate.** Neither is.
- **Do not quote Sim 43's "4 of 7 HIGHER on the CIC branch" without tonight's tissue result beside it**,
  and **do not write that the enrichment was "refuted in tissue"** — it was **not replicated against a
  DIFFERENT comparator**, and four things changed at once.
- **Do not quote `CD276` as "branch-enriched with complete separation"** outside a cell-line sentence. On
  tissue it is Δ +0.3165, p = 0.11, **not** above the comparator maximum.
- **Do not read Sim 44's `STEAP1` result as re-opening the STEAP1-CAR route.** It is near-background in
  **both** entities in tissue.
- **Do not read `MICA` as branch-absent.** It has **no probeset on GPL17811** — a coverage gap.
- **Do not treat Arm D as closing `L-D1-CRISPR-N0`.** shRNA is a perturbation, not a dependency screen.
- **Do not retract Sim 34's `K-34-C1`.** It is **contested 1–1**, and ADR-0030 forbids withdrawal until the
  two runs are shown to have computed the same quantity — they did not.
- **Do not quote Arm D's heavy-chain dissociation without the saturation caveat.** *HLA-B* starts at 10.30
  on an array whose observed maximum is 14.63.
- **Do not write that `TE441T` is a CIC-DUX4 line, and do not write that it is not** — use night 16's
  permitted sentence. **And never run the fusion-call criterion in reverse**; an absent call is a
  demonstrated false negative.
- **Do not re-verify `NCT05378425`** — three checks, two nights, unchanged. **Do re-verify tazemetostat**;
  it is the V3 feasibility ceiling and openFDA lags the Federal Register.
- **Do not spend budget on archive.org.** Tenth consecutive nil.
- **Do not re-run the night-16 items already marked spent**: the DepMap fusion lookup, the CDK panel split,
  `K-41-B1`/`K-41-E0` (and **do not lower `K-41-E0`'s `n_both ≥ 8` bar later either**), the Cell Model
  Passport enumeration, or night 15's 25 re-verified identifiers.
- **Do not re-probe LINCS for A673 CRISPR-KO; do not chase `U2OS × NLRC5` overexpression; do not re-run
  GSE165729 / GSE291596 / GSE279467 / GSE295623 / GSE295624 / GSE248116 / GSE202852 / GSE159377 /
  GSE233194; do not keep listing repositories for `L-D1-MHCI-chromatin`'s CHROMATIN leg** (verified dead
  end — but note the **transactivator** leg is live and moved tonight); **do not query another large panel
  for `L-V4-FHV1`.**
- **Do not treat `NCT07089992` or `NCT06414434` as an access route for anyone.** They are registry facts.
  **Eligibility is determined by those trials' investigators and by no one else.**

### 14. Verification and tooling record (2026-12-28, night 17)

**Read live via NCBI E-utilities** (`scripts/pubmed_fetch.py`, every identifier fetched this session):
**43243094**, **43241658**, **43241940** — all three resolve, all three real, all three returned abstracts.
**Abstract-sourced claims remain `[VERIFY]`** (ADR-0020). **ClinicalTrials.gov v2:** `NCT05378425`
re-verified — **`ACTIVE_NOT_RECRUITING`**, `lastUpdatePostDate` **2026-04-30 (ACTUAL)**, unchanged across
three checks. **Checksums recomputed from the bytes on disk this session:** DepMap `Model.csv`
`b7a0c138…dbdcfa` (**a SIXTH independent recomputation across six nights**, matching Sims 2, 14, 40, 41,
43); `GSE60740_series_matrix.txt.gz` `710f7a3e…97594a` and `GPL17811_table.txt` `b68b1518…c7257191`, **both
matching `sims/19-*/MANIFEST.md` exactly — a second independent recomputation four nights apart.** ⚠ **The
GEO fetch date is 2026-12-21 (Sim 19's session), NOT tonight** — stated in Sim 44's `MANIFEST.md` §1a rather
than implied, and a night re-verifying freshness must re-fetch. **Named coverage gap (ADR-0026):** `MICA`
has **no probeset on GPL17811**. **Grounding:** `openmed_ner.py --check` **exit 0**; Sim 44 grounding
**exit 0** — ⚠ **the class-I line (`HLA-A/B/C/E`, `B2M`, `TAP1`, `NLRC5`, `PSMB9`) and `ETV4`/`ETV5`
returned NO SPAN** from the `v4-lead` team's models; **a NER coverage gap, recorded, with no score
invented.** **`research_models.py`: NOT RUN by the orchestrator — a deliberate choice, not an exit-3
failure** (three abstracts is below the threshold where reranking adds anything).

**Registers:** `leads-register.md` **+29 new rows (154 → 183) and 4 UPDATES to existing rows** — 8 new from
the orchestrator's Sim 44, **7 new + 4 updates** from the V3 lane, **14 new** from the mRNA lane — plus two
forward pointers on night-16 rows. ⚠ **Two of the V3 lane's ten proposals were DEDUPED AWAY rather than
entered** (`L-D1-NLRC5-LEAD-CONTESTED`, `L-D1-MODULE-DISSOCIATION`): they read the same Sim 44 Arm D,
the same 4-vs-2 samples and the same estimator as the orchestrator's two transactivator rows — **one night,
not two**, and the lane's 0.50 was *set to match* Sim 44's verdict, so **the two numbers are not two
estimates.** Also updated:
`findings-ranking.md` gains **a fourth axis with its own section and maintenance rule**, one row
**retracted in place and replaced**, and one new constraints entry. **Nothing was promoted. Nothing reached
three independent high-confidence nights. The two `OWNER-READY` rows (`L-W1-K3`, `L-V34-HLAB`) were not
re-run and are unchanged — and both remain negative results and design constraints, not things to act on.**
⚠ **ADR-0033 now touches `L-V34-HLAB`'s provenance** (its first night rests on `A673`, one of five rows
under a single `PatientID`, four of them engineered derivatives) — **a labelling consequence, not a
challenge to the finding.**

### 15. LANE 2 — V3 Hot Patching (stalest lane; last pass night 14)

**Output:** `simulation-output/v3-hot-patching/v3-summary-v7.md` (994 lines) + four specialist files under
`v3-hot-patching/v7/` — `epigenetic-reprogramming.md`, `differentiation-therapy.md`,
`clinical-experimental.md`, `synthetic-lethality.md`. **`v3-summary-v6.md` untouched.**
**All four specialists landed; none was cut off.** **Lane confidence in its own output: MEDIUM.**
**⚠ The summary carries an `INCOMPLETE — stopped on the night-17 spending ceiling` banner at the top: §1–§8
are finished, §9 is PARTIAL.** The Synthetic-Lethality file arrived with the stop order, so **its candidates
are summarised in §9.4 and NOT merged into §9.1's ranking** — a reader of §9.1 is reading three specialists,
not four. **The entailment check was never started.** **The lane ran no new computation**: `K-N17-C` and the
`L-D1-LOADING-SPLIT` statistic are **pre-registered, not executed.**

**⚠⚠ THE LANE'S HEADLINE IS A CONVERGENT NEGATIVE ON V3's OWN CENTRAL IDEA, AND IT ARRIVED BY THE LANE
KILLING ITS OWN HYPOTHESIS.** It generated `[FH-N17.1]` — *if the D1 lever is a transactivator, the
druggable layer above a non-druggable transactivator is IFN-γ/JAK–STAT1* — and **published literature killed
it the same night.** **PMID 37092726** (*eLife* 2023, Spens/Tapscott, re-fetched live): DUX4 **interacts with
STAT1**, suppresses ISGs by decreasing bound STAT1 and Pol-II recruitment, requires the **(L)LxxL(L) CTD
motifs**, and verbatim — *"the CIC-DUX4 fusion containing the DUX4 CTD in a sarcoma cell line inhibit IFNγ
induction of ISGs."* **So on the D1 branch BOTH candidate layers are compromised: chromatin (promoters look
competent — nothing for EZH2i to de-repress) AND IFN/transactivator (the driver blocks the receiver).**
Confidence 0.60.

**But the counter-evidence COMPLETES rather than refutes it, and this is the usable form.** Both specialists
independently found **PMID 41299516** (*Mol Cancer* 2025, mouse CIC::DUX4): fusion inactivation **or
p300/CBP inhibition** restores MHC-I, cold → hot. **Those are DRIVER-DIRECTED interventions — exactly what
the revised prediction requires.** The surviving hypothesis: **driver suppression is a PREREQUISITE for, not
an ALTERNATIVE to, an IFN lever on this branch.** ⚠ **The mouse in-vivo result and the human in-silico
`L-D1-CAUSAL` (0.25) point OPPOSITE ways and the lane did not adjudicate.**

**⚠ The lane's main additive contribution is a RE-OPENING, not a new claim — and Sim 44 does not assert it.**
Night 14 drove `L-D1-LOADING-SPLIT` 0.50 → 0.20 when `K-39-B1` fired, **but wrote its own bound verbatim:
*"HEK293T DOES NOT EXPRESS THE IMMUNOPROTEASOME… SILENT ON THE IMMUNOPROTEASOME HALF."*** Arm D measures
exactly that half in a system that expresses it (*PSMB9* **5.7531 vs floor 2.1546, +0.6167**; *TAP1*
**+1.6170** vs *HLA-B* **+0.0379**), in a CIC-DUX4-labelled line, under the **opposite perturbation
direction.** **Proposed 0.20 → 0.40, capped there by ADR-0030 applied against the lane's own interest**: the
two nights computed **different quantities** (within-decile percentile vs raw \|Δ\|), so it **re-opens the
QUESTION and does not refute night 14's STATISTIC.** ⚠ **`sims/44-*/RESULTS.md` makes no such connection —
the bridge is the lane's reading.**

**Citation audit of V3's Era-B spine: 8 defects (D1–D8), 0 fabricated identifiers, exactly 1 grep-findable.**
24 PMIDs re-fetched by the lead, ~176 across specialists, all resolve. **D3 is new and valuable: the two June
misattributions are A SWAP** — `dCBP-1` ×17 in **PMC10814785**, `iP300w` ×103 in **PMC8511258**, zero
cross-occurrence; **June's FH-2 was retracted for a wrong identifier when the right identifier exists.**
**D5: the retracted tazemetostat `2026-03-09` date is live in FOUR `.claude` files, THREE of them SKILLS
loaded by every agent**, and `sarcoma-contract` also carries the retracted **14–46%** FISH range (correct
**14–43%**). **D6: `protocol-v5` §4's "NKG2D/DNAM-1 ligand density correlated with lysis" is NOT in PMID
18657862** — the paper shows receptor-dependence by blockade. **⚠ The lane's own first draft reproduced that
same error, caught it, and recorded it** — the most honest thing in the file. **D8: Sim 34 calls iP300w a
bromodomain inhibitor; PMID 40093518 says HAT domain** — so **all CIC-DUX4 evidence for this target used
HAT-directed tools while inobrodib is a bromodomain inhibitor.** ⚠ **Two provisional defects were
WITHDRAWN: Sim 41 §5 handles PMID 38438376 exemplarily. The incompleteness was in the briefing, not in
night 16's work.**

**`CONFLICT-1` — answered, and the lane does NOT use the answer to rescue itself.** The two primary sources
**agree only on the half that is not about V3's perturbation** and **disagree on the half that is**
(21191066 positive; 18657862 a **null in both directions**); EZH2i moves **three** NK-relevant classes at
once (*HLA-B* ↑, *ULBP1/2/3* ↑, *HLA-E* ↑); 21191066's own **threshold model** is why neither vector can
predict the net; and **both papers are NK-only while CLIN-9 is a CD8/checkpoint route**, so the demotion's
basis is cross-arm. **The lane explicitly does not propose restoring CLIN-9 and says ninth place is right**,
on the narrower basis *"the net is unmeasured."*

**Feasibility change worth carrying: the p300/CBP arm — `protocol-v4`'s PRIMARY MHC-I bridge — is F4, not
F2/F3.** NCT03568656 **COMPLETED**; NCT06403436 **COMPLETED** (n = 45, Phase 1); NCT04068597 **RECRUITING
but haematological only**; **no sarcoma condition on any of the three**; `whyStopped` **null** on both
completed studies → **R0-for-sarcoma, not R1/R2 — no negative biology implied** (ADR-0013). ⚠ **Federal
Register doc 2026-12367 re-verified live (91 FR 37120–37121), but the VERBATIM SENTENCE WAS NOT RE-READ —
HTTP 429 ×5 — and is carried on 2026-12-27's authority.**

**Six items the lane had to disregard in its agent definition**, all now addressed in
`pending-claude-dir-n17/v3-lead.md`: *"write once, after reconciliation"* (reversed — it wrote
incrementally from before the first specialist landed, as instructed); the tazemetostat date; the absence of
ADR-0031/0032 from the live file (it used the pending file); `sarcoma-contract`'s stale date **and**
retracted FISH range; the MCL1 softening (retained, neither over- nor under-stated, 99.1% → 91.3%); and the
**dietary track, kept but labelled thin by construction — V3 has no food or supplement specialist.**

**Two V3 flags recorded in `leads-register.md` as prose rather than rows:** **PMID 41554678** (CanSaRCC,
*Cancer Med* 2026, real-world CIC-rearranged outcomes) **may trigger `CASE-BASELINE.md` §8's last row and
its response numbers were NOT read** — the highest-value unread paper of the night, **UNEXAMINED, not
negative**; and the **retinoid BLUNT mechanism is now concrete — retinoid → `ALDH1A1`/`3A1` ↑ →
oxazaphosphorine detoxification**, against **PMID 24416428** where a p300/CBP inhibitor *abolished* an
ATRA-driven melphalan-resistance effect.

### 16. LANE 1 — `mrna-vaccine-research` (owner-fixed; its FIRST pass in seven nights)

**Output:** `simulation-output/mrna-vaccine-research/mrna-vaccine-summary-v7.md` + `v7/immune-effects.md`
(53,269 B), `v7/oncogenic-risk.md` (64,429 B), `v7/oncogenic-risk-grounding.tsv`. **Both specialists landed
and finished; neither was cut off.** **⚠ The lead's summary carries the same `INCOMPLETE` banner: §1–§6 are
written; the Relevance-to-mRNA-Cancer-Vaccines, Relevance-to-V2-and-V4, alkylator, Forward-Hypotheses,
could-not-establish and red-team sections were NEVER WRITTEN AS SECTIONS** (the specialists' versions of
three of them exist in their own files), and **the lead never ran its own `sarcoma-pre-output-check`** — the
specialists ran theirs. **Evidence base: abstract-level and `[VERIFY]`.** 28 load-bearing PMIDs re-checked;
**all 159 numeric PMIDs in the specialist files confirmed to EXIST, but what the other 131 CLAIM was not
checked.**

**⚠ The correct one-word status for this lane is EXAMINED-PARTIALLY — not `UNEXAMINED`, and emphatically not
null.** This is **night 1** of its ladder.

**What it established that changes how the project should write about this axis.**
- **TMB: no cohort-level numeric TMB exists for CIC-rearranged sarcoma in the three cohorts this project has
  been citing** (0.85, re-checked live). PMC9041083 (**35178869**) says *"low"* in five patients across
  different platforms **with no intervals**, plus one patient at **4.5 mut/Mb**; keyword sweeps of
  PMC5468475 (**28346326**) and PMC10134374 (**36537582**) found **nothing on mutational burden**.
  **NOT searched: supplements, figures, GENIE/cBioPortal, the BCOR / EWSR1-non-ETS phenocopy set.**
  ⚠ **The one documented ICI response in this disease occurred at TMB 0** (**40128305**, nivolumab +
  relatlimab) — **so do not run "low TMB → ICI will not work" anywhere in this repository.**
- **Anti-PEG: the project's framing had the magnitude wrong by an order of magnitude.** BNT162b2 gives
  **1.78-fold IgG / 2.64-fold IgM**; **mRNA-1273 gives 13.1-fold and 68.5-fold** (**35758934**, re-read), and
  **durable elevation beyond 6 months was seen only for mRNA-1273.** The mouse effect is **hepatic** — minor
  at the intramuscular site (**40339658**), and **an intramuscular cancer vaccine is the intramuscular
  case.** **Whether mRNA-4157 or BNT122 even contain a PEG-lipid is UNRESOLVED.** Confidence that prior
  BNT162b2 measurably constrains a later LNP mRNA vaccine in humans: **0.10.**
- **⚠⚠ The integration question breaks the agent file's own standing assumption.** No human integration
  demonstration exists — **and none was TESTED**; the only vaccine experiment is **one hepatoma line** whose
  authors **say integration is unknown**. **The residual plasmid-DNA / SV40 claim is PEER-REVIEWED and
  CONTESTED BETWEEN PEER-REVIEWED PAPERS** (**40913499**, **41390528**, **42599093**) — **not
  "non-peer-reviewed claims only", which is what the agent file assumed.**
- **Epidemiology: no study found can SEE a sarcoma, Ewing or CIC effect.** The detectable effect is roughly
  **2.5–3-fold at best**, computed on **class upper-bound rates because no CIC-specific rate was found.**
  **"The instruments cannot see an effect this small" ≠ "no effect"** — at this incidence those are
  different statements and only the first is supported.
- **Immune context: only antigen-specific T-cell memory and the IgG4 class switch are durable at ≥12
  months.** Anything innate, NK, IFN or cytokine is **transient, conflicting, or not measured past ~8
  months.** The **vaccine-and-ICI survival association is largely selection-confounded**, covers **NSCLC,
  melanoma and RCC only**, and has **no sarcoma data** (causal reading 0.20).

**Alkylator call: UNTOUCHED, confidence 0.80, examined at CLASS LEVEL ONLY.** Inflammation lowers CYP3A and
CYP1A2 transiently in humans (**33341941**, **34473836**); the vaccine's pulse is small, ~24 h to 1 month
(**38090597**). ⚠ **`CYP2B6` runs the OTHER WAY in vivo — the metabolic ratio ROSE ~100–120% in both human
studies — so a suppression story for cyclophosphamide activation is UNSUPPORTED.** **Ifosfamide activation
is multi-enzyme (CYP3A5, 2C19, 2B6, 2C9), so suppressing one enzyme gives no net direction** (**25934575**).
**Interaction class 9 does not apply.** ⚠ **No vaccine-specific data on cytotoxic PK or P-gp were found at
all — an UNTESTED QUESTION, not a null.** **One blunting route is documented but exposure-mismatched:**
spike expressed from **DNA vectors** blunted chemotherapy-induced p53 targets **in cell lines**
(**38709242**), confidence **0.10–0.15** that it operates after mRNA-LNP dosing.

**Citation audit of the Era-A `mrna-vaccine-summary-v2.md`: 22 entries, 14 defective, 1 probable, 2
unresolved, 5 clean.** **11 PMIDs resolve to unrelated papers; only 2 of its 15 are sound as cited.** Barda
(**34432976**) is a **42-day adverse-event study, not cancer incidence** — entailment returned
**contradiction (0.81)**. NCT04486378 is a **terminated colorectal ctDNA trial, not urothelial.** The
*"Doerfler 2022 rebuttal"* **is not found**, and the Doerfler paper that exists **argues integration is
possible.** The Ndeupen finding is **mouse**, species stripped. **v1 shares 12 of 14 defective identifiers.**
⚠ **v2 says "the patient" ×23 and contains a test-ordering line — a `SCOPE.md` §4 breach of the same class
as the `findings-ranking.md` §D row retracted tonight, in a DIFFERENT file.** **Not carried forward; not
retro-edited** (ADR-0025 §1). ⚠ **Most of v2's conclusions survive DIRECTIONALLY — but they were
RE-DERIVED from sources read tonight, not re-asserted.** **This is the fourth vector spine audited and the
fourth to come back defective; the base rate, not any single file, is the finding.**

**Fifteen items the lane had to disregard in its agent definition**, all addressed in
`pending-claude-dir-n17/mrna-vaccine-lead.md` — which is **why the lane could name them rather than trip
over them**. The ones that matter beyond this lane: it has **no `SCOPE.md` block at all** and its specialist
hand-off **omits the scope boundaries**; its *"Wave 2 is blocked until this file exists, so write it even
when the answer is null"* line **invites writing a null where nothing was tested**; it has **no alkylator
lens**; the agent file and `sarcoma-output-schema` give **different output paths**;
`sarcoma-chemo-interactions` **lacks interaction class 9** (carried by hand);
`sarcoma-contract` carries **stale 26%, 14–46%, 0.36 and the tazemetostat 2026-03-09 date.**
⚠ **`scripts/dispatch.py check` prints run v6 while tonight's paths are v7, so `dispatch.py gate` will not
see this file** — a real gate defect, left for a daytime session.

### 17. What the two lanes change about §12's priority list

**Nothing is removed. Four items are added, and they sit BELOW items 1–2 (apply the pending dir; V4 is
mandatory), which are unchanged.**

- **2a. THE SINGLE CHEAPEST HIGH-VALUE COMPUTATION AVAILABLE: run `L-D1-LOADING-SPLIT`'s own kill criterion
  — night 14's within-decile-percentile statistic on night 17's Arm D data.** Cached data, a known script,
  a pre-registered criterion with both outcomes written down, and it settles a row that moved tonight. **It
  is the only ranking-changing computation either lane left on the table.**
- **2b. Read PMID 41554678** (CanSaRCC real-world CIC-rearranged outcomes). It **may trigger
  `CASE-BASELINE.md` §8's last row** and **nobody has read its response numbers.** One fetch.
- **2c. `L-MRNA-TMB-NOCOHORT`'s named-but-unsearched sources** — supplements, figures, GENIE/cBioPortal,
  the BCOR / EWSR1-non-ETS phenocopy set. ADR-0026 requires the next pass to search them or re-state that
  it did not.
- **2d. `.claude/` infrastructure is now reported stale by THREE independent lanes** (V3 and mRNA tonight,
  V2 on night 16): the tazemetostat date in **four** files, the retracted **14–46%** FISH range, the missing
  **interaction class 9**, and the **v6/v7 `dispatch.py` gate mismatch.** **The recurrence is the finding.**
  It needs an **owner-gated, attended** change — `pending-claude-dir-n17/` covers the two agent files but
  **not the three skills.**

⚠ **And add to §13's "do NOT" list:** **do not read `v3-summary-v7.md` §9.1 as a four-specialist ranking** —
the Synthetic-Lethality candidates are in §9.4 only. **Do not read the mRNA summary's missing sections as
null findings** — they are unwritten sections, and the specialists' files hold three of them. **Do not quote
`[FH-N17.1]` as a live hypothesis**; it was killed the night it was generated and is retained as a `KILLED`
row because a fired kill criterion is the most valuable entry in the register.

---

**BREAKTHROUGH CANDIDATES: none.**

Nothing reached three independent high-confidence nights. Stated per candidate, because "none" is only
honest if it is itemised: (1) the two `OWNER-READY` rows (`L-W1-K3`, `L-V34-HLAB`) **were not re-run** and
remain **negative results and design constraints, not things to act on** — and ADR-0033 now touches
`L-V34-HLAB`'s provenance. (2) The night's strongest new biological result,
**`L-D1-TRANSACTIVATOR-RELEASE`** (*NLRC5* +2.6050 on direct CIC-DUX4 knockdown), is **contested 1–1 by
design** against Sim 34's `K-34-C1` and is logged at **0.55** for that reason. (3) The headline replication
**SPLIT** — `L-V4-NKLIGAND-BRANCH-PRESENT` gained a night on **presence** (0.80 → 0.85) while **losing its
enrichment claim** (0.80 → 0.15), and **`CD276` — the one new druggable surface target this project had
produced — was DEMOTED** from complete separation to Δ +0.3165, p = 0.11. (4) The one confidence **raise**,
`L-D1-LOADING-SPLIT` to 0.40, is a **re-opening on a different statistic**, which ADR-0030 says is
explicitly **not** a corroboration. (5) The night's highest-confidence rows — `L-METHOD-CACHED-RESOURCE-
BLINDSPOT`, `L-METHOD-ESTIMATOR-PORTABLE`, `L-MRNA-V2-CITATION-DEFECT`, `L-V3-CITATION-INFRA-STALE` — are
**constraints on this lane's own data and bookkeeping, which REMOVE confidence rather than adding any.**
(6) Both lanes independently reported **BREAKTHROUGH CANDIDATES: none**, and both reached it before reading
each other.

## Night 16 — 2026-12-27 (lanes drawn: **V2 and V1**; started by hand, not by the 1 AM automation)

> ✅ **Editorial note, 2027-01-01 — applies to every `handoff/pending-claude-dir-*/` pointer in this
> section.** `-n15/` and `-n16/` were applied and deleted in the ADR-0036 change (PRs #69/#70,
> 2026-12-29), and `-stubs/`, which replaced them, was deleted 2027-01-01. **Agent content is now in
> `agent-mandates/<name>.md`.** Night 16's two real skill fixes — the **Sayin 2014 → Le Gal 2015**
> misattribution and **interaction class 9**, the exposure-lowering axis — were carried forward through
> `-stubs/` and are **live in `skill-mandates/sarcoma-pre-output-check.md` and
> `skill-mandates/sarcoma-chemo-interactions.md` (§9)**. The §1 instruction below is a record of what
> night 16 asked for, **not a live action.**

**Branch `AmmarArnt/nightly-research-n16`, cut fresh from `origin/main` at `8088ece`.** Numbering taken
from `origin/main`, never from a stale branch: **next sim was 41, next ADR was 0032.**

**Input:** nothing new, and the scan was **not run by this lane**. The coordinator ran the archive.org
query itself before dispatch and instructed this lane not to spend budget re-running it: **zero items** in
the 24 h window (2026-12-26 → 12-28), and 40 in a widened sanity-check window, every one the same bulk
machine-written *"Second Medical Opinion (2027)"* / *"Segunda Opinión Médica"* series already dropped.
**Ninth consecutive nil return.** Recorded in `handoff/input-triage.md` as a **NIL RETURN**, with the
provenance stated honestly — **it records a coordinator result, not an independent verification by the
orchestrator**, and a later night must read it that way.

### 1. ⚠⚠ FIRST THING NIGHT 17 OR A DAYTIME SESSION MUST DO: apply `handoff/pending-claude-dir-n16/` — and **NOT** `-n15/`

**No file under `.claude/` was written tonight.** `bypassPermissions` does not cover writes there, the
owner was away, and a prompt would have stalled the night.

> **`pending-claude-dir-n16/` SUPERSEDES `pending-claude-dir-n15/`. Apply the n16 directory only, then
> delete BOTH.** The n15 directory was never applied, so night 16 read its files, treated them as the
> authoritative definitions in-session, and wrote its replacements **on top of them**. **Applying both
> would copy n15's older `v1-lead.md` over the newer one.** The n15 README now says so at its top.

| File there | Destination | What changed |
|---|---|---|
| **`v2-lead.md`** | `.claude/agents/v2-lead.md` | **The substantial one, and this file had NEVER been corrected.** A **false, person-directed** framing removed (*"alkylator-based treatment (ifosfamide) is imminent"* — it was **administered**, with a complete radiographic response; night 14's audit found it and it **survived two more runs** because only `v1-lead` and `v3-lead` were edited then), plus eleven additions: the `SCOPE.md`-first block, the standing mandate, `leads-register`/`protocol-v5` as required reading, the full ADR-0029/0030/0031/**0032**/0026/0025 method-discipline block, the Era-A citation warning with the new defect class, **an mRNA gate that no longer deadlocks a single-lane nightly pass**, the real Era-B ROS tension, the V1 cross-vector collision, `UNEXAMINED` vs `UNSUPPORTED`, and mandatory incremental writing |
| `v1-lead.md` | `.claude/agents/v1-lead.md` | the n15 file **plus** ADR-0032 **plus** the Sim 41 correction (two of night 15's four CDK expression facts do **not** hold as branch claims) |
| `v3-lead.md` | `.claude/agents/v3-lead.md` | **carried forward UNCHANGED** — V3 was not a lane tonight; it is here only so one directory is applied instead of two |
| **`skills/sarcoma-vector-context-SKILL.md`** · **`skills/sarcoma-orchestrator-intake-SKILL.md`** · **`skills/sarcoma-output-schema-SKILL.md`** | the matching `.claude/skills/*/SKILL.md` | **⚠ ADDED LATE, after the V2 lane reported — a citation misattribution in files EVERY agent loads, on five lines across three files.** All three attributed mouse-melanoma-**metastasis** to **Sayin 2014**. **Both identifiers read live: Sayin 2014 is PMID 24477002, LUNG CANCER PROGRESSION; the melanoma paper is Le Gal 2015, PMID 26446958.** Two real papers conflated into one, on a harm signal the V2 lead is **required** to address |
| **`skills/sarcoma-chemo-interactions-SKILL.md`** | `.claude/skills/sarcoma-chemo-interactions/SKILL.md` | **A new interaction class 9: the checklist had NO axis for the exposure-LOWERING direction.** Adds intestinal **OATP1A2/OATP2B1** uptake inhibition (anchor **PMID 43009441** — green tea extract halved pazopanib exposure in humans) and **direct chemical reactivity**, with the absorption-specific bound and the **oral-etoposide counter-example (PMID 39713774)** that V2 reported against itself |

**Seven files, not three.** All four skill copies were made with `cp` from the live files and then patched
surgically — **a diff against the files on disk shows 1 / 2 / 2 changed lines and one 25-line insertion,
and nothing else.** Nothing was retyped.

⚠ **Two deliberate gaps, named rather than hidden: `v4-lead.md` and `mrna-vaccine-lead.md` have NEVER
been audited** against ADR-0029/0031/0032 the way `v1-lead` and `v3-lead` have. V4 was a lane on night 15
and produced ten citation defects and `CONFLICT-1` without any definition change being proposed.

⚠⚠ **AND ONE OWNER DECISION NO FILE IN THAT DIRECTORY CAN SUBSTITUTE FOR.** `mrna-vaccine-lead` has gone
**three runs undispatched** and V2's definition **gates V2 on its output**, so followed literally
`scripts/dispatch.py gate` exits 2 and **V2 can never run.** Tonight's waiver is written into the
replacement `v2-lead.md` so no future night improvises it — **but a waiver is a workaround. Whether
`mrna-vaccine-lead` should be dispatched, retired, or folded into V2/V4 is a DISPATCH decision and it is
the owner's.** The V2 lane raised it; this lane cannot answer it.

### 2. What ran, and what each produced

**Sim 41 — `sims/41-cdk-axis-branch-split/`, run by the orchestrator in the main thread** (so the V1 lane
could spend its whole budget on consequences rather than on a computation). It tested
`L-V1-CDK-BRANCH-RESISTANCE` **two ways night 15 never did** and tried to execute **the row's own
pre-stated drug-sensitivity falsifier**. Estimator `median`/`median`, contrast = arithmetic difference of
medians on native log2(TPM+1), **no pseudocount and no fold change anywhere**; adequacy gate evaluated
first and **passes**; housekeeping control **0/5**; lineage controls reproduce Sim 40 **to four decimals**.

- **The row splits in half.** **`CCNE1` and `CCND2` consolidate with complete separation** — all three
  CIC-DUX4 lines above the **Ewing maximum**, and **0 of 24 Ewing lines reach even the lowest CIC `CCNE1`
  value**. **But `CDK6`-at-the-floor is DEAD as a branch claim** — `CDK6`'s **Ewing** median is **0.2985**,
  itself below the expressed bar, with 5/24 Ewing lines at or below the floor, so it describes
  **round-cell sarcoma generally** — and **`RB1`-lower is WEAK** (one of three lines below the Ewing
  minimum; 5/24 Ewing lines inside the CIC range). **A correction to our own wording, not to night 15's
  numbers**, which reproduce exactly.
- **New and same-direction:** `CDK4` itself (−0.6083) and `CCND1` (−1.3605) are **3/3 below the Ewing
  median** — the cyclin-D1/CDK4 axis is **lower** on this branch while cyclin E1 is above the Ewing max.
- **`CDK2`/`CDK9` are branch-PRESENT but NOT branch-ENRICHED** (`CDK2` 3/3 **below** the Ewing median).
  Required phrasing. Not a dependency claim and cannot be made into one at `n = 0`.
- **The independent anchor, read live: PMID 38438376** (*npj Breast Cancer* 2024, **itself a DepMap
  reanalysis**) names increased `CCND1`+`RB1` and reduced `CCNE1`+`CDKN2A` as palbociclib-**sensitivity**
  biomarkers → **three of four point to resistance here, the fourth (`CDKN2A`) the other way.** ⚠
  **`SKP2` not measured.** ⚠ **The cyclin-D direction is CONTESTED** (PMID 35982377 runs the other way).
  ⚠ **`CCND2` is UNANCHORED — the paper names `CCND1`, not `CCND2`. Infer NO direction from it.**
- **The falsifier is STILL NOT EXECUTED, and the reason is now precise.** A pre-declared GDSC2 route
  (release 8.5, downloaded this session, 21,330,376 B, sha256 `f950a702…` computed from the bytes
  received) with an adequacy gate of `n_both ≥ 8`. **The gate FAILED at `n_both` = 6 and the bar was NOT
  lowered.** One raw datum is in the log and **binds nothing**: `TE-441-T` `LN_IC50` +4.2259, `AUC`
  0.9767. **Do not read it in either direction.**
- **Addendum 3, also pre-registered, DID execute, and it answered the §4 headline's own criterion.** The
  DepMap filtered fusion table (`OmicsFusionFiltered.csv`, 11,409,659 B, sha256 `4c697522…` computed from
  the bytes received this session) records **`ACH-000772` → `CIC--DUX4`, JR 9, SF 20** → **outcome (a),
  the label conflict discharges in DepMap's favour — inside DepMap's own data.** **And the same table has
  NO CIC call for `ACH-002795`, a published CIC-DUX4 line.** Full reading rules in **§4a**; they matter
  more than the verdict.

**V1 lane — `v1-summary-v6-addendum-n16.md`, 1,122 lines, 10 sections, written incrementally.**
`v1-summary-v6.md` is **untouched** and remains the baseline. **No specialist was re-run.** It traced the
CDK4 restatement to **seven** Era-B documents still resting on the withdrawn framing, searched **three of
the four** named-unsearched CRISPR sources, and cleared **both** standing `[VERIFY]` tags. See §3 and §4.

**V2 lane — `v2-summary-v6.md`, V2's FIRST EVER Era-B pass.** See §5.

### 3. The night's corrections to this project's own reasoning

**These matter more than anything new, and tonight there are four.**

1. **`protocol-v5.md` §0 row 9 CONTRADICTED ITS OWN REVISION NOTICE 138 lines above it** — it still read
   *"CDK4 is the driver-robust cell-cycle dependency — **Unchanged**"*, in the section the catalog
   introduces with *"read this table or read nothing"*. **Corrected.** Found by the V1 lane, and
   independently by the orchestrator in the same hour.
2. **The flagship WEE1 + ifosfamide row carried a CRISPR number with neither the assay nor the branch
   named** (`findings-ranking.md`, defect **D-16-B**) — and **it has a clinician-facing brief.** **Nobody
   had worked the `n = 0` consequence through to it.** **The result is NOT challenged; the provenance
   label was missing.** The same sentence is now in the oncologist brief. ⚠ **It is worse here than
   elsewhere because this combination intersects the backbone the index phenotype actually received**,
   so an unlabelled proxy is more likely to be read as direct.
3. **"High (convergent)" on the CDK4 row was one line of evidence read three times** (defect **D-16-A**):
   Sims 1, 2 and 8 all read **the same** DepMap CRISPR matrix, in which the CIC branch is `n = 0`. Three
   sims agreeing on Ewing-proxy data is not convergence across branches. **And the same error recurred in
   tonight's own work** — the orchestrator's first confidence update counted PMID 38438376's `CCNE1` and
   `CCND1` markers as two supports when they **share one anchor**. The V1 lane caught it.
4. **A disease label is an annotation with a provider, and the providers disagree** → **ADR-0032**, §4.

### 4. ⚠⚠ THE NIGHT'S HEADLINE: one third of the CIC-DUX4 branch is under a CONTESTED LABEL

| Resource | Record | Disease |
|---|---|---|
| **DepMap 24Q4 `Model.csv`** | `ACH-000772` · `TE441T` · ATCC `CRL-7767` · RRID **`CVCL_1754`** | **`CIC-DUX4 Sarcoma`** (both `OncotreePrimaryDisease` and `OncotreeSubtype`) |
| **Cellosaurus** | **`CVCL_1754`** — the same RRID | **Rhabdomyosarcoma** |

**Found twice, independently, on one night** — the orchestrator via Cellosaurus ↔ `Model.csv`, the V1 lane
via the Cell Model Passport model list. The V1 lane then **tried hard to kill it and could not**: PubMed
**0 records** under three spellings; **Europe PMC full text returns 7 papers, NONE characterising `TE441T`
as CIC-DUX4**, and those with identifiable context use it as a **rhabdomyosarcoma** line. **The asymmetry
is the strong part: PMID 31898195 confirms the OTHER TWO lines ARE properly founded CIC-DUX4
patient-derived lines** — so the doubt is specific to `TE441T`, not general to the branch.

**Why it bites.** `TE441T` is **the atypical member of the n = 3 group** — the only one with `CDK6` above
the detection floor, the only one below the Ewing `RB1` minimum, the lowest `CCND2` — **and the only one
of the three with ANY third-party data at all** (`CVCL_YL54` and `CVCL_YL55` are cross-referenced to
**DepMap and Wikidata only**). **So every route out of DepMap for this branch runs through the one line
whose membership of the branch is in question.**

**It does NOT weaken `CCNE1`'s complete separation** — `TE441T` is the *highest* of the three there. What
it bounds is the **`RB1` leg**, which `TE441T` alone carries, and that leg was already weak on its merits.

#### 4a. ⚠ The discharge criterion was **PRE-REGISTERED and then EXECUTED the same night** — outcome (a)

The criterion was written into the register row and the script docstring **before** the table was read,
quoted here verbatim: *"if the DepMap fusion-call table records a CIC::DUX4 fusion call for `ACH-000772`,
the conflict DISCHARGES IN DEPMAP'S FAVOUR; if it records none, the doubt HARDENS."* `K-41-F0` adequacy
gate evaluated first and **PASSED** (target present, 247 call rows; 6 CIC-involving rows across 5 models
in the file, so a negative would have been interpretable). Then `K-41-F1`:

**`OmicsFusionFiltered.csv`, DepMap 24Q4 Public, 11,409,659 B, sha256
`4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6` computed from the bytes received this
session, records `ACH-000772` → `CIC--DUX4`, JunctionReadCount 9, SpanningFragCount 20, FFPM 0.5429.**
**Outcome (a): DISCHARGES IN DEPMAP'S FAVOUR.**

Per line (ADR-0029): `TE441T` 247 calls / **`CIC--DUX4`** · `NCCCDS1X1C1` 9 calls / **NONE** ·
`NCCCDS1X3C1` 10 calls / **`CIC--DUX4`**.

**Read it exactly this way and no further.**

- ✅ DepMap's label for `ACH-000772` **has junction-level support in DepMap's own molecular data** and is
  not a bare annotation. That is what the criterion asked.
- ⚠ **"Discharged" is NOT "resolved".** It is a lookup **inside the disputed resource**, so it is **not
  independent of DepMap**. Cellosaurus still labels `CVCL_1754` **Rhabdomyosarcoma** and **has not been
  shown wrong**. **The permitted sentence is: "the 3 lines DepMap 24Q4 `Model.csv` labels `CIC-DUX4
  Sarcoma`, one of which Cellosaurus labels Rhabdomyosarcoma under the same RRID, and for which DepMap's
  own fusion table carries a `CIC--DUX4` junction call."**
- ⚠ **STILL NOT SEARCHED** (ADR-0026): the ATCC `CRL-7767` product record, the Cell Model Passport
  publication links, the DepMap portal's own provenance notes. **Night 17 keeps them.**

**⚠⚠ THE BY-PRODUCT IS MORE USEFUL THAN THE RESULT, and it is the thing to carry forward.** The same
table has **no CIC-involving call at all** for `ACH-002795` / `NCC-CDS1-X1-C1` — **the line PMID 31898195
independently reports as a patient-derived CIC-DUX4 line** — with **9** total call rows against
`TE441T`'s **247**. So a filtered short-read fusion table **demonstrably misses a real CIC::DUX4 junction
inside this very branch**, exactly as **PMID 24950227** predicts. **Read a positive fusion call as support
and an ABSENT one as very nearly nothing, and NEVER run this criterion in reverse to cast doubt on a
line's label.** It also **reverses §4's asymmetry**: the line whose *label* was in question is the one with
junction support, and the two lines with clean published provenance are the ones the table covers thinly
or not at all. **And the same caller limitation is why the index phenotype's own fusion-negative report is
weak evidence of fusion absence** (`CASE-BASELINE.md` §2) — this is that argument, demonstrated on data
rather than cited.

**ADR-0032 is NOT withdrawn.** Its rule is what found the conflict; what changed is the worked example's
ending. Written up in `sims/41-*/RESULTS.md` §7c, `MANIFEST.md` §2b, the ADR's own addendum, register row
`L-METHOD-LABEL-DISCHARGE`, and Group R.

### 5. V2 — the first examination, and what it found

**`v2-summary-v6.md`, 1,004 lines, 20 sections, written incrementally** (the mandate was honoured — the
file existed and carried its floor long before the lane finished). Three specialists under `v6/`, plus
**`sims/42-gdsc2-v2-assay-inventory/`**. **Nine register rows, written by the orchestrator** — the lane
proposed them in its §19 and wrote nothing to `leads-register.md` or `findings-ranking.md`, so two lanes
could not collide in one file.

**V2's own honest position, kept verbatim and not softened by me: its expected effect on an EXISTING
tumour is small.** Its mechanism is about the rate of **new** rearrangements in mesenchymal progenitors,
and the index lesion already carries its driver. **A first pass is not a promising pass — it is a pass.**

**5a. What the lane had to disregard in its own agent definition — twelve items.**

- **FALSE and PERSON-DIRECTED:** line 16's *"alkylator-based treatment (ifosfamide) is imminent"*.
  `CASE-BASELINE.md` line 50 records a **complete radiographic response of relapsed lung nodules to four
  cycles of ifosfamide, already given**. The lane treated it as out of scope under `SCOPE.md` rather than
  as an instruction, and said so in its output.
- **An UNSATISFIABLE GATE.** V2's definition gates it on this run's mRNA output. `mrna-vaccine-lead` has
  now gone **three runs undispatched**, so `scripts/dispatch.py gate` exits 2 and **followed literally,
  this vector can never run.** The orchestrator **waived the gate** for this single-lane pass (§8) with
  the mandatory consequence that the mRNA input is recorded **`UNEXAMINED`, never "no relevant effect"**.
  **The deadlock needs a DISPATCH decision from the owner, not a wording fix** — the replacement
  definition in `handoff/pending-claude-dir-n16/` cannot resolve it and does not pretend to.
- **A required read of a file that does not exist**, plus omissions D-5 … D-12 (the `SCOPE.md`-first
  block, the standing mandate, the `leads-register`/`protocol-v5` required reading, and the
  ADR-0029/0030/0031 method-discipline block — all present in `v1-lead.md` and `v3-lead.md`).
- **Three things the orchestrator's replacement did NOT already cover**, reported by the lane and now
  added: (1) `sarcoma-chemo-interactions` **has no axis for reduced absorption or direct chemical
  reactivity**; (2) **three skill files every agent loads misattribute Sayin 2014**; (3) the gate deadlock
  above.

**5b. The citation audit — V2 is the THIRD independent tier, and it does NOT replicate the first two.**

**17 defects**, at a comparable *rate* to V1's and V4's but in a **different mode**: **2** wrong
identifiers (22009905 → spine surgery; 8422923 → *Arabidopsis* peroxidase), **1** `Retracted Publication`
cited for a claim not in it (**23432189**), **1** right identifier on the wrong claim (21990298),
**11 named sources with NO resolvable identifier at all**, **≥6** claim-level. **4 of ~14
identifier-bearing citations defective (29%). ZERO fabricated identifiers** — golden rule 1's worst
failure mode is still not occurring. **⚠ A grep-based identifier audit — how V1 and V4 were checked — is
blind to 11 of the 17.** **Running total across three independent tiers: 14 + 10 + 17 = 41. The Era-A
citation base is not assumed sound anywhere.**

**⚠ Defect class #14 is LIVE, not merely inherited.** The lane caught **PMID 39128506 generated TONIGHT**
by its own DNA-repair specialist — a paclitaxel-**neuropathy** paper cited as an anticancer-efficacy paper
— and **retracted the claim before writing**. That is the audit working in real time.

**⚠ Three defects OUTSIDE V2. The orchestrator re-fetched all four identifiers live from NCBI this
session and all four held, then corrected them in place** (the evidence-refresh convention, ADR-0020):

| Where | Was | Live check | Now |
|---|---|---|---|
| `host-biology-modifier-layer.md` | Routy 2018 = **29209380** | **29209380 is a diabetes-and-depression health-economics paper in *Psychiatry Investigation*** | **29097494** (adjacent Gopalakrishnan **29097493** re-verified and **CORRECT**; Davar 2021 named with no resolvable identifier → **`[VERIFY]`**) |
| `docs/05-attack-vectors.md`, `docs/06-agent-architecture.md` | NAC accelerated metastasis in **mouse melanoma** (**Sayin 2014**) | **Sayin 2014 = PMID 24477002, *"Antioxidants accelerate LUNG CANCER PROGRESSION in mice"***; the melanoma-metastasis paper is **Le Gal 2015, PMID 26446958** | **Both cited, with the endpoints separated.** Two real papers had been conflated into one |
| **`.claude/skills/sarcoma-vector-context`, `-orchestrator-intake`, `-output-schema`** | the same Sayin misattribution, **in files EVERY agent loads** | same | **⚠ NOT FIXED — `.claude/` was off limits tonight. It goes to `handoff/pending-claude-dir-n16/` and is named in §1.** |

**5c. Sim 42 — two negative provenance results, and one of them explains a seven-night stall.**

`sims/42-gdsc2-v2-assay-inventory/`, promoted from a scratch script **on the orchestrator's ruling**
(§8), with the full apparatus: sha256 recomputed in session and matching, an ADR-0031 coverage table, a
row in `sims/00-INDEX.md`. **`K-42-A0` adequacy declared in the docstring and evaluated FIRST: PASSED.**
**⚠ `K-42-B1` is DISCLOSED as formulated AFTER the run and is not claimed as pre-registered** — the lane
said so itself rather than dressing it up (ADR-0030).

- **GDSC2 release 8.5 contains NO ferroptosis agent — 0 of 7, from 286 drugs enumerated.** So V2's two
  reservoir-directed forward hypotheses are **not runnable there**. **`STALLED` with the search NAMED:
  4 resources blocked, 6 NOT SEARCHED** (ADR-0026). **Do not write that no public ferroptosis screen
  exists.**
- **Only 1 of the 5 VDC/IE backbone agents is in GDSC2** — cyclophosphamide, **a prodrug a cell plate
  cannot activate** (NCI-60's correctly-null **+0.0268, p = 0.858**, is a positive control *passing*, not
  a negative finding). **So `L-V4-FHV1`'s seven-night ifosfamide stall GENERALISES and is EXPLAINED — for
  two different reasons, absent or present-but-unactivatable — rather than resolved.** An independent
  resource from NCI-60, so it is that row's next independent data point and **not a promotion**.

**5d. Cross-lane — the collision the coordinator asked for, and it is NEGATIVE in the useful direction.**

- **V2's interaction map shares V1's polyphenol exposure-DROP blind spot — three ways**, with **four
  further human PK studies** beyond PMID 43009441 and an **OATP1A2/2B1 intestinal-uptake mechanism**.
  ⚠⚠ **Two lanes reaching this on ONE NIGHT is one night with two routes, NOT two nights**, and
  `L-V1-POLYPHENOL-EXPOSURE-DROP` stays at night 1. ⚠ **V2 failed one leg against itself: oral etoposide
  IS used in relapsed Ewing sarcoma (PMID 39713774)**, so the "IV-only, therefore bounded" argument does
  not hold in full.
- **V1's "no human study with any backbone agent" finding holds for V2's candidates too — tested, not
  assumed.**
- **⚠ The sharpest cross-lane flag is NEGATIVE and it constrains V1.** Curcumin, EGCG, quercetin and
  sulforaphane serve both vectors, but their best-documented *in vivo* action is **NRF2 induction, which
  is tumour-protective**. **So V1 may cite them for BRD4/HDAC mechanisms and NEVER for "antioxidant
  benefit."**

**5e. `SCOPE.md` residue — wider than night 15 established.** **All six** Era-A V2 files are
person-directed across **all four** boundaries, and **none of them was among night 15's eight warned
files**. Banners added, **nothing below any banner touched** — the owner's standing instruction is to
warn, not to strike, and not to reproduce. **Running total of warned files: 8 + 6 + `findings-ranking.md`
§D = 15.** The lane flagged `findings-ranking.md` §D as outside its own write scope and **the orchestrator
applied that banner**, naming five person-directed phrasings and an **`F1` "actionable today"** band
attached to a person's regimen — including a row calling the mRNA question **"a null finding"**, which is
**doubly wrong**: person-directed, and `UNEXAMINED` is not null.

**5f. What V2 could not establish.** Six axes remain **`UNEXAMINED`** and are listed in its §19: the
**mRNA inflammatory-context** input · **microbiome-derived SCFA** effects on progenitor redox ·
**exercise and sleep/circadian** modifiers · **topoisomerase-II transcriptional-load stress** (the V1↔V2
synergy, **examined by neither lane**) · **human PK for resveratrol, thymoquinone and 6-gingerol** ·
whether **etoposide or cyclophosphamide** are OATP substrates. **`UNEXAMINED` is a gap, not a null
result.** And the lane's own flag on its **main conceptual contribution** (`L-V2-BRAKE-NOT-SHORTAGE`,
0.40, independence **NO — same run**) is kept: *"the pass's main conceptual contribution rests on it, so
its weakness is the most consequential in the output."* It was **not used to rank any entry**.

**V2's closing line: `BREAKTHROUGH CANDIDATES: none`.**

### 6. The `n = 0` CRISPR constraint — three of four named sources now SEARCHED

| Source | Status | Result |
|---|---|---|
| **Project Score / Sanger (Cell Model Passport)** | **SEARCHED · REACHABLE · informative negative** | **0 of 3.** `SIDM01173` returns `"crispr_ko_available": false`; both NCC lines **absent from the resource entirely**; **0 `CIC`-annotated models among all 1,984.** ⚠ **The adequacy gate was evaluated FIRST and PASSES — 10 Ewing-annotated models there DO carry CRISPR-KO data — so the absence is informative, not vacuous** |
| **GEO custom CRISPR screens** | **SEARCHED · REACHABLE · no screen** | all 8 hits resolved and read |
| **bioRxiv / medRxiv** (Europe PMC `SRC:"PPR"`) | **SEARCHED · REACHABLE · no screen** | — |
| **BioGRID ORCS** | **BLOCKED — nothing concluded** | HTTP 401 on the 32-char key, HTTP 403 Cloudflare interstitial on the export link, JS-only file browser. **A block, never a zero** (ADR-0026) |

**Two by-products matter more than the negative.** (1) **The block is specifically a GENETIC-DEPENDENCY
block, not a total functional-data block** — `IB120` shRNA data exists, which narrows how the constraint
should be read. (2) **`IB120` is a FOURTH CIC-DUX4 line, in NEITHER DepMap NOR Cell Model Passport** — a
route out of the `n = 3` problem this lane did not know about. **That is the one unambiguously additive
find of the night.**

⚠ **DOUBLE-COUNTING GUARD, recorded by the V1 lane and binding:** the orchestrator's single-model query
and the lane's whole-list enumeration are **two routes into ONE resource on ONE night — one data-axis
night, not two.** The **label** finding (§4) is the one with genuinely independent routes.

⚠ **A block inside the thread, recorded and not smoothed:** the Cell Model Passport pagination endpoint
**500'd on page 4**, so that enumeration was declared **UNSATURATED under the lane's own pre-declared
stopping rule and DISCARDED**. The result rests on the canonical complete model list, sha256 in session.

### 7. Citations — both standing `[VERIFY]` tags cleared, and a FOURTEENTH defect of a NEW KIND

- **Berberine resolved, and the defect is a new class.** The *"~1% oral bioavailability"* figure is
  **0.68% IN RATS** (PMID **21637946**, read live). **The figure is sourceable; what the repository
  carried was the number with the species and the route removed.** ⚠ **The first thirteen V1 defects were
  all WRONG IDENTIFIERS, so a grep for bad identifiers does not find this class at all.** Running total
  **fourteen** in V1; **twenty-four across two independent tiers** with V4's ten.
- **Minnelide identity DISCHARGED** (register item 10's precondition). **PMID 38169017** resolves the
  apparent "safe vs toxic" contradiction by **dissolving it** rather than deciding it: the two statements
  were a tolerability *ceiling* and a toxicity *profile*, and the profile is **grade ≥ 3 in 69%,
  neutropenia 38%, two concentration-linked severe cerebellar toxicities.** → `L-V1-POLII-THROTTLE` opened
  at **0.30**, with its **selectivity claim explicitly UNVERIFIED**.

### 8. Decisions this lane took without asking, with the alternative named

The owner was away and the mandate forbids stopping to ask. **Three conservative reversible options were
taken and each is recorded:**

| Decision | What was taken | The alternative |
|---|---|---|
| **The mRNA gate blocks V2, and no run-6 mRNA summary exists** | **Waived at orchestrator level for a single-lane nightly pass**, with the mandatory consequence that the mRNA input is recorded **`UNEXAMINED`, never "no relevant effect"** — and the waiver is now written into the pending `v2-lead.md` so it cannot deadlock again | Not dispatching V2 at all, which would have left the one lane that has never been examined unexamined for a fourth run |
| **The lanes could not message each other directly** | They ran as **Agent-tool subagents with the orchestrator relaying** — V1 got Sim 41's results mid-flight, V2 got the provenance findings and the new defect class | Starting them as Orca workers so they could `orca orchestration send` each other; rejected as the less reliable path on an unattended night |
| **`L-V1-POLII-THROTTLE`: the V1 lane offered "open at 0.30 OR hold one more night"** | **Opened at 0.30**, because the stated night-15 reason for declining — unresolved identity — **is discharged**, and a low-confidence row with its gap named is more informative than another deferral. **A row can be killed; a deferral accumulates nothing** | Holding, which the lane also offered |

### 9. K1 — unresolved for a FOURTEENTH consecutive night. Stated, not modelled around.

**Immune-infiltrate data on the index phenotype does not exist.** Only `L-W1-K1-bound` at P1. **No
conclusion written tonight needs it resolved**, and nothing tonight modelled around it. Say it again on
night 17.

### 10. For night 17 — in priority order

1. **Apply `handoff/pending-claude-dir-n16/` (§1). Three file copies, then delete BOTH pending
   directories.**
2. ~~**Query the DepMap fusion-call table for `ACH-000772`.**~~ **DONE on night 16 — §4a. Outcome (a),
   discharged in DepMap's favour, NOT resolved.** What remains of it, and it is small: the **ATCC
   `CRL-7767` product record** and the **DepMap portal's provenance notes**, which are the only routes
   left that are *independent of DepMap's own data*. Low priority — the question is now discharged, not
   open. **Do NOT re-run the fusion lookup; it is spent.**
2a. **PROPOSED, NOT APPLIED — a one-line addition to `CASE-BASELINE.md` §2, left for the owner.** §2 already
   says the index phenotype's fusion-negative report is **weak** evidence of fusion absence. §4a now
   demonstrates that on data: DepMap's own filtered fusion table **misses** the junction in a line
   **published as CIC-DUX4** (`ACH-002795`, PMID 31898195). That is a concrete, checksummed instance of
   the general claim and it would strengthen §2 — **but `CASE-BASELINE.md` is Tier 1 and canonical, and
   this lane did not edit it unattended.** The conservative reversible option was to record the proposal
   here; the alternative was to edit the case file, which the owner has never delegated.
3. **`IB120`** — the fourth CIC-DUX4 line, in neither DepMap nor Cell Model Passport. **Find out what
   data exists for it.** It is the only route out of the `n = 3` problem that surfaced tonight, and
   nobody has looked.
4. **`L-V4-SURFACEOME-SPLIT` is STILL the best-specified unrun computation in the register** and it is
   still the gating experiment for `L-V4-GDT-GD2`. **It was night 15's priority 2 and night 16 did not
   touch it, because V4 was not drawn.** Its pre-registration requirements are already written into its
   register row so they cannot be chosen after seeing the data — **and ADR-0032 now adds one: cross-check
   the three CIC-DUX4 labels before computing on them.**
5. **`L-V1-POLII-THROTTLE`'s selectivity claim (PMID 42302177) was NOT verified.** It is the first thing
   a second night on that row must do.
6. **`v4-lead.md` and `mrna-vaccine-lead.md` have never been audited** against ADR-0029/0031/0032 (§1).
7. **`mrna-vaccine-lead` has now gone THREE runs undispatched** and every mRNA axis is `UNEXAMINED`.
   **Say so rather than letting the blank accumulate.**
8. **Small but real: ten table rows in two Tier-1/2 files carry stray `|` characters and therefore render
   as mangled rows on GitHub.** Found by a column-count check tonight, **recorded and not fixed**
   (ADR-0025 — and they are earlier nights' rows, not this night's). `findings-ranking.md` lines **166,
   183, 214, 244, 290, 312, 381**; `leads-register.md` lines **152, 177, 194**. A content-preserving
   escape of the stray pipes is a five-minute job for a daytime session. **Tonight's own rows pass the
   check.**

### 11. ⚠ Do NOT do these

- **Do not edit anything under `.claude/` from an unattended run.** It stops the night.
- **Do not apply `handoff/pending-claude-dir-n15/`.** It is superseded; applying both would copy the older
  `v1-lead.md` over the newer one.
- **Do not re-run Sim 41** or re-split the CDK panel. It is spent, and a second night of the same
  computation is not an independent night.
- **Do not re-cut `K-41-B1` or `K-41-E0`.** Both are reported as declared. **`K-41-E0` failed at
  `n_both` = 6 against a declared 8 and the bar was NOT lowered — do not lower it later either.**
- **Do not quote `CDK6`-at-the-floor as a branch difference**, and do not quote **`RB1`-lower** without
  saying one of three lines carries it and that it is the contested line.
- **Do not infer any CDK4/6i direction from `CCND2`.** PMID 38438376 names `CCND1`.
- **Do not write that `TE441T` is a CIC-DUX4 line, and do not write that it is not** — §4a discharged the
  conflict **in DepMap's favour inside DepMap's own data**, which is support for the label, **not a
  resolution of the disagreement**. Use the permitted sentence in §4a.
- **Do not read an ABSENT fusion call as evidence a line lacks the fusion** — demonstrated false negative
  in §4a — and **do not run the §4a criterion in reverse** against `ACH-002795` or any other line.
- **Do not read `TE-441-T`'s palbociclib `LN_IC50` in either direction.** Its gate failed.
- **Do not count the orchestrator's and the V1 lane's Cell Model Passport queries as two nights.**
- **Do not quote the superseded blended 0.60** for `L-V1-CDK-BRANCH-RESISTANCE`; read the two split rows.
- **Do not re-verify the 25 identifiers night 15 re-fetched**, and do not re-triage night 15's seven
  candidate register items.
- **Do not re-probe LINCS for A673 CRISPR-KO; do not chase `U2OS × NLRC5` overexpression; do not re-run
  GSE165729 / GSE291596 / GSE279467 / GSE295623 / GSE295624 / GSE248116 / GSE202852 / GSE159377 /
  GSE233194; do not keep listing repositories for `L-D1-MHCI-chromatin`; do not query another large panel
  for `L-V4-FHV1`.** (Carried from nights 14 and 15, still current.)
- **Do not treat `NCT07089992` or `NCT06414434` as an access route for anyone.** They are registry facts.
  **Eligibility is determined by those trials' investigators and by no one else.**

### 12. Verification and tooling record (2026-12-27, night 16)

**Read live via NCBI E-utilities:** PMIDs **38438376**, **35982377**, **33409716**, **37801505** by the
orchestrator; **21637946** (berberine), **38169017** (Minnelide safety), **42972022** (re-read, not
trusted from a summary), **31898195** and 3 more individually by the V1 lane. **Abstract-sourced claims
remain `[VERIFY]`** for any use beyond reading order (ADR-0020). **ClinicalTrials.gov v2:** 4 NCTs
re-verified, **none changed**; `NCT06414434` confirmed to name *CIC-Rearranged Sarcoma*. **Primary APIs:**
**Cellosaurus** (`CVCL_1754`, `CVCL_YL54`, `CVCL_YL55`), **Sanger Cell Model Passport** (`SIDM01173` and
the complete 1,984-model list), **figshare** article `27993248` (**73 files, none** matching
prism/drug/gdsc/ctrp), **Europe PMC full text**, **GDSC2 bulk release 8.5**. **Checksums:** DepMap
`Model.csv` and the expression matrix **recomputed in session and matching `sims/14` and `sims/40`
exactly — a FOURTH independent recomputation across four nights**; GDSC2 sha256
`f950a7027be265f8a7a74220a27fd18cbd368485349bd8c2048e88bb1cd07560` and DepMap
`OmicsFusionFiltered.csv` sha256 `4c697522de4485e0f581655fe8e900db739e12d457c5debc3083ae0db3e630f6`
(11,409,659 B, figshare file 51065693), **both computed from the bytes received, never copied from a
landing page** (ADR-0027). **Named BLOCKS:** `cancerrxgene.org/api` **HTTP 410** ·
**PharmacoDB** *"Under Maintenance"* · **BioGRID ORCS** 401/403/JS · Cell Model Passport pagination
**HTTP 500 on page 4** (enumeration declared UNSATURATED and **discarded**) · DepMap **PRISM/CTRP** absent
from the 24Q4 Public bundle. **Grounding:** `openmed_ner.py --check` **exit 0**; Sim 41 grounding exit 0
(genes 0.847/0.827, chemicals 0.880/0.840/0.924, Cancer 0.796, **no unrecognised entity class**); V1
exit 0; V2 grounding written per specialist. **`research_models.py` NOT RUN — a deliberate choice by the
orchestrator and by V1, not an exit-3 failure** (four abstracts is below the threshold where reranking
adds anything).

**Registers:** `leads-register.md` **126 → 132+ rows**; `findings-ranking.md` **Group R added**.
**Nothing was promoted. Nothing reached three independent high-confidence nights. The two `OWNER-READY`
rows (`L-W1-K3`, `L-V34-HLAB`) were not re-run and are unchanged, and `L-W1-K3` remains a negative result
and a design constraint, not something to act on.**

**BREAKTHROUGH CANDIDATES:** none. Tonight's two strongest results — `L-METHOD-LABEL-PROVENANCE` (0.97)
and `L-D1-CRISPR-N0` (0.99) — are **constraints on this lane's own data, not leads**; they carry no
evidence tier and **remove confidence rather than adding any**. The one hypothesis that moved up,
`L-V1-CDK-BRANCHDIFF` (0.80), is a statement that **two branches differ**, not that anything works, and
its therapeutic half **went DOWN** (`L-V1-CDK-RESIST-DIR` 0.45 → 0.40) with **a falsifier that has now
been unrunnable two nights running**. The CDK2/CDK9 displacement is a **re-order inside a demoted leg** —
both nodes aim at the **cycling bulk chemotherapy has already cleared twice**, not the persister
reservoir. The two unambiguously additive finds are both **by-products**: **`IB120`, a fourth CIC-DUX4
line** that **nobody has looked at**, and **a demonstrated false negative in DepMap's filtered fusion
table on a published CIC-DUX4 line** (§4a), which tells every future night how to read an absent fusion
call — including the index phenotype's own. Carol applies the multi-night bar and is the only route to the
owner.

---

## Night 15 — 2026-12-27 (lanes drawn: **V1 and V4**; plus two reconciliation passes paid for by run 6)

> ✅ **Editorial note, 2027-01-01 — applies to every `handoff/pending-claude-dir-*/` pointer in this
> section.** `-n15/` was applied and deleted in the ADR-0036 change (PRs #69/#70, 2026-12-29), and
> `-stubs/`, which replaced it, was deleted 2027-01-01. **Its agent content lives in
> `agent-mandates/<name>.md`, byte-for-byte.** The §1 instruction below is a record of what night 15
> asked for, **not a live action** — nothing remains to apply.

**Branch `AmmarArnt/nightly-research-n15`, cut fresh from `origin/main` at `9ccd439`.** Numbering taken
from `origin/main`, never from a stale branch: **next sim was 40, next ADR was 0031.** Five commits:
`b06795e` → `4a9d900` → `ea7f665` → `2a11966` (+ this file).

**Input:** nothing new. The archive.org advancedsearch API returned **zero items** added
2026-12-26 → 2026-12-27; the 18 hits in the wider window are all the known bulk machine-written *"Second
Medical Opinion (2027)"* series already dropped on night 14. **Recorded in `handoff/input-triage.md` as a
NIL RETURN, which is a different state from a rejection** — nothing was evaluated and rejected tonight, the
query simply returned nothing, and a later night must not read the entry as "assessed and excluded".

### 1. ⚠⚠ FIRST THING NIGHT 16 OR A DAYTIME SESSION MUST DO: apply `handoff/pending-claude-dir-n15/`

**Claude Code will not let `bypassPermissions` cover writes inside `.claude/`, so every edit to a file
under `.claude/` raises a prompt only a person can click.** At 1 AM nobody was awake and the coordinator
had no allow verb. So the two agent-definition edits are **written as complete replacement files** in
`handoff/pending-claude-dir-n15/` with a README giving each destination path. **Applying them is a copy;
nothing has to be re-derived.**

| File there | Destination | What changed |
|---|---|---|
| `v3-lead.md` | `.claude/agents/v3-lead.md` | Tazemetostat corrected to the **Federal Register effective date 2026-06-22** (doc 2026-12367, 91 FR 37120), with 2026-03-06 (company notification to FDA) and 2026-03-09 (Ipsen's market-withdrawal **announcement**) kept as their own earlier events, **"worldwide" dropped**, and the openFDA-lags method note kept |
| `v1-lead.md` | `.claude/agents/v1-lead.md` | **"CDK4 is driver-robust" restated as UNMEASURED on the CIC branch** (`n = 0` CIC-DUX4 lines in the DepMap CRISPR matrix → every CRISPR number in that vector is an Ewing-proxy P1 number) |
| — | `.claude/agents/orchestrator.md` | **No change needed.** Do not edit it looking for one |

⚠ **A correction to the coordinator's own note, recorded so night 16 does not repeat it: the two LEAD
SUMMARIES are not `.claude/` files.** They land at `simulation-output/v1-rate-limiting/v1-summary-v6.md`
and `simulation-output/v3-hot-patching/v3-summary-v6.md`, outside `.claude/`, and **both were written in
full tonight.** Only the agent *definition* files were deferred.

### 2. What ran, and what each produced

**Two reconciliation passes (the specialist tier was already complete and merged by PR #60 — no specialist
was re-run).**

- **`v3-summary-v6.md` — 1,086 lines, written incrementally, MHC-I section first.** Its verdict: **the
  MHC-I bridge is downgraded from a bridge to a hypothesis under test.** p300/CBP restated as
  **D1-branch-only at `Preclinical-Animal`/abstract level and carried at 0.25, not rescued**, per the
  owner's instruction; the EZH2 leg demoted **further** (no vehicle, Ewing/P1, two lines, one night, a
  **re-routing not a restoration**, plus the class-level myeloid argument). **Neither leg is load-bearing
  as a clinical bridge today.** The thread that gained is the ***NLRC5* transactivator axis** — if the
  class-I deficit is **transactivator-limited rather than chromatin-limited**, then **epigenetic priming is
  the wrong drug class, not an under-dosed one.** Its three hardest MAY-NOTs for V4: **no surface-protein
  claim exists anywhere in V3** (all transcript or chromatin), **never quote `+0.2895` as a standing
  positive**, **no additivity for p300/CBPi + a retinoid**.
- **`v1-summary-v6.md` — 753 lines, written incrementally.** Found a **thirteenth** citation defect
  (`17689184`, curcumin–topoisomerase II, whose replacement is about CYP inhibition and **does not support
  the claim** → **retracted, not corrected**, and it matters because the backbone carries **two Topo-II
  agents**). Re-fetched **25 identifiers live**. Thymoquinone's CYP inhibition is a **CYP2C9 story (IC50
  0.5 µM), not CYP3A4 (25.2 µM)** — a ~50× difference the Era-A files had **backwards**. Live F-bands:
  CDK4/6i **F2**, BETi **F4 / R5-not-R1** (`NCT02986919` `whyStopped` = *"Lack of enrollment"* → **no
  negative biology about BRD4**), BTX-A51 **F3**.

**Sim 40 — `sims/40-retinoid-vdr-branch-split/`.** The DepMap branch-split for the retinoid and VDR genes
that twelve nights had never run. All six criteria **declared before the computation** and all reported
**as declared, none re-cut**. Estimator `median`/`median`; contrast = **arithmetic difference of medians on
native log2(TPM+1)**, **no pseudocount and no fold change computed anywhere**.

- `K-40-A0` adequacy, evaluated first: **passes** (24 Ewing / 3 CIC-DUX4; 51 of 52 genes present, `RARRES3`
  absent and reported absent). Lineage controls confirm the labels: ***ETV4* +9.2095**, ***NKX2-2*
  −5.1811**. `K-40-C1` housekeeping **does not fire, 0/5** → the branch signal is biology, not read depth.
- **`K-40-B1`, the primary kill, does NOT fire** — 0 of 5 core receptors branch-absent; *RARA* 2.8817,
  *RARG* 3.6882, *RXRA* 4.3161, *RXRB* 5.0440 all expressed.
- **`K-40-B2`, the pre-registered reversal, FIRES** → the branch is **retinoid-competent**, so **the
  p300/CBP-vs-retinoid antagonism concern is LIVE on the D1 branch, not moot.** *The run was built so it
  could retire that objection and it did not.*
- **The axis decomposes rather than resolving:** **receptor-competent, machinery-rewired.** Eleven
  machinery genes branch-absent (*CRABP1* **−5.9586**, *RBP1* **−5.1596**, *CYP26B1* **−3.9649**, *ALDH1A1*
  **−3.5854**, …) while **three run hard the other way**, each 0/3 below the Ewing median: ***ALDH1A3*
  +6.0801** (a synthesis isoform switch), ***NRIP1* +5.3689** (a corepressor), ***DHRS3* +2.6974** (a direct
  RAR target → **indirect evidence RA signalling is ON**).
- `K-40-D1` VDR **does not fire, and it is a weak does-not-fire**; `K-40-E1` **FIRES** — **0 of 3 CIC-DUX4
  lines in the CRISPR matrix**, asked **from the positive side** by reading the whole first column.

**`ADR-0031` — a cohort claim must name which assay measured it.** It came out of `K-40-E1` printing
*"27 of 24 Ewing lines"*, two denominators in one sentence. **The misleading print is preserved and
quoted** in `RESULTS.md` §8, the ADR, the register row and the sims index as the thing that surfaced it.
Of **51** lines DepMap labels *Ewing Sarcoma*: **24 expression, 27 CRISPR, only 17 BOTH, 17 with neither.**
A **provenance rule, not a statistical one** — it does **not** require restricting to the intersection, and
**existing artifacts are not retrofitted.**

**V4 lane — `v4-summary-v6.md`, 827 lines, 14 sections, written incrementally.** See §3.

### 3. The night's two corrections to this project's own reasoning

**These matter more than anything new.**

1. **`CONFLICT-1` — the missing-self framing is wrong as stated.** PMIDs **21191066** and **18657862**
   (verified live): Ewing NK killing is driven by **NKG2D + DNAM-1 ligand density** and is
   **threshold-gated** by class I — **raising class I made cells resistant, lowering it did NOT raise
   killing.** So the NK arm is **orthogonal to V3, not downstream of it**, and **the only thing that
   damages it is V3 priming succeeding.** `protocol-v5` carries the two as compatible. ⚠ **The NK route's
   RANK rises tonight only because the bridge downgrade demoted its competitors — its EFFICACY is unchanged
   and nothing new supports it. That distinction must travel with any quotation.** ⚠ **HLA-E is re-framed:
   surface density tracks classical class-I peptide supply, so HLA-E *transcript* is the wrong readout for
   the NKG2A brake.** ⚠ **Surface pMHC-I has never been measured in this tumour class — the missing-self
   premise is unproven in BOTH directions.**
2. **"The Ewing cohort" was two cohorts** (ADR-0031, above), and **tonight's own worked example is
   `GPX4`**: *"a dependency in 27/27 Ewing lines, and those are the CD99-high lines"* joins a CRISPR
   dependency to an expression level, with only 17 of the 27 having CD99 measured at all. **The 27/27
   figure is NOT challenged; what is tagged is the JOIN.**

**Twenty-three defective Era-A citations in one night across two independent vector tiers** (V1's thirteen
+ V4's ten). **The Era-A citation base is no longer assumed sound anywhere, and that is now this lane's
working assumption.** ⚠ **And one correction to the previous handoff's own wording, made by running the
grep rather than repeating the claim: it is NOT true that all thirteen are absent from
`findings-ranking.md`. PMID 38275898 is cited there twice and the citation is CORRECT** — read live, it is
*"CIC-DUX4 Chromatin Profiling Reveals New Epigenetic Dependencies…"* (**Cancers 2024**), a genuine
p300/CBP-in-CDS paper. **Citing it for BET / EZH2 / CDK4 dependence is unsupported; citing it for p300/CBP
is right.** The other twelve are absent from both files.

### 4. Owner decisions discharged tonight

| Decision | State |
|---|---|
| **1 — re-examine both MHC-I challenges and REVISE the documents resting on the bridge** | **Done.** `protocol-v5.md` carries a **revision notice** (revised in place, **not** superseded and **not** retracted) with four sections; the mouse-model result is carried at **0.25 and not rescued**, as instructed |
| **2 — re-verify every reference in the affected files, corrections into BOTH the protocol and the findings ranking** | **Done.** 25 identifiers re-fetched live by V1, ~75 PMIDs + ~20 NCT records by V4's specialists, 7 regulatory/registry endpoints by this agent. Carried into `protocol-v5.md`, `findings-ranking.md` and `leads-register.md` |
| **3 — warnings at the top of the superseded person-directed files, sections left exactly where they are** | **Done, and EXTENDED from 3 files to 8, stated not silent.** Greps found five more. **Nothing below any warning was edited, struck or removed.** The worst is `v4-immune-watchdog/microbiome-immune.md` — a named-person *"avoid broad multi-strain probiotic supplementation"* instruction **timed to that person's anticipated therapy**, crossing all four hard boundaries at once |
| **Carol's four direct corrections** (tazemetostat date · EU band · CDK4 "driver-robust" · GPX4 verify tag) | **All four applied**, each against a primary source read live this session, **not carried forward from the brief** |
| **The catalog must say a non-dispatched lane is UNEXAMINED** | **Done** in `protocol-v5.md` §2 of the notice **and** as a standing three-state legend (`UNSUPPORTED` / `UNEXAMINED` / `BLOCKED`) in `findings-ranking.md` |

### 5. K1 — unresolved for a THIRTEENTH consecutive night. Stated, not modelled around.

**Immune-infiltrate data on the index phenotype does not exist.** Only `L-W1-K1-bound` at P1. **No
conclusion written tonight needs it resolved**, and nothing tonight modelled around it. Say it again on
night 16.

### 6. Two new threshold disclosures — running count **18**. Neither was re-cut.

- **SEVENTEEN** — `K-40-B2`'s above-median leg **admits detection-floor genes**. The two genes above the
  Ewing median are *RXRA* (+0.3643, real) and *RARB* (+0.0260, where **both** medians sit at the floor).
  **The leg rests on *RXRA* alone**; the 4/5-expressed leg carries the conclusion. **Rule for the next
  panel: an "above the comparator median" leg must exclude genes at the detection floor on BOTH sides.**
- **EIGHTEEN** — `K-40-D1` is **NOT EVALUABLE BY CONSTRUCTION** (the same class as night 13's `K-36-D1`):
  *VDR*'s **Ewing** median is itself below the expressed bar, so a branch-absence gate reduces to "lower
  than something that is already nothing". **Rule: a branch-absence gate must be sited on a gene that
  clears the expressed bar in the COMPARATOR branch** — the sibling of night 14's disclosure TWELVE.

### 7. For night 16 — in priority order

1. **Apply `handoff/pending-claude-dir-n15/` (§1).** It is two file copies.
2. **`L-V4-SURFACEOME-SPLIT` is the best-specified unrun computation in the register** and it is the
   **gating experiment for `L-V4-GDT-GD2`**, the one effector arm the bridge downgrade does not touch.
   `CD276`, the GD2-synthesis enzymes, `STEAP1`, `PRAME`, `ENPP1`, **24 Ewing vs 3 CIC-DUX4**, three CIC
   values listed individually (ADR-0029), estimator/thresholds/**pseudocount** declared in the script
   before the computation (ADR-0030), **and the assay named with `n_both` for any expression↔CRISPR join
   (ADR-0031)**. Its pre-registration requirements are already written into the register row **so they
   cannot be chosen after seeing the data.**
3. **`L-V4-GDT-GD2` has no owner.** Vδ2 γδ-T ADCC against GD2⁺ Ewing (PMID 26942051) is **fusion-agnostic
   AND bridge-independent** — the two properties everything else lost tonight. It was surfaced as a gap,
   not produced by a specialist. **Being bridge-independent is not evidence of efficacy.**
4. **The red-team alternative V4 flagged and did NOT force into its own vector: a myeloid / macrophage
   explanation** (TAM, CD47–SIRPα) fits the same cold-tumour data and **would make class-I state largely
   beside the point.** If it is pursued it is a **supplementary team, never a fifth vector** (golden
   rule 8).
5. **`v2-lead` and `mrna-vaccine-lead` have now gone two runs undispatched.** Every V2 and mRNA axis is
   **UNEXAMINED**. If the draw keeps missing them, say so rather than letting the blank accumulate.
6. **The seven candidate register items** from the run-6 handoff were triaged tonight — see the
   *"Night-15 triage of the candidate register items"* block in `leads-register.md`. **Do not re-triage
   them.**

### 8. ⚠ Do NOT do these

- **Do not edit anything under `.claude/` from an unattended run.** It stops the night. Use
  `handoff/pending-claude-dir-<n>/` instead.
- **Do not re-run Sim 40** or re-split the retinoid/VDR panel. It is spent, and a second night of the same
  computation **is not an independent night** (mandate item 4).
- **Do not re-cut `K-40-B2` or `K-40-D1`.** Both are reported as declared, with their disclosures. A
  post-hoc leg that "explains" a criterion is the error night 14 recorded.
- **Do not write "the retinoid axis is absent on the CIC-DUX4 branch" — and do not write "it is intact".**
  The accurate sentence is **receptor-competent, machinery-rewired**.
- **Do not state that the NK arm is now supported.** Its rank rose because its competitors fell.
- **Do not read `ADR-0031` as requiring an intersection-only analysis**, and **do not retrofit existing
  artifacts** to it.
- **Do not re-verify tazemetostat through openFDA alone** — it lags the Federal Register and misses the
  withdrawal entirely.
- **Do not re-probe LINCS for A673 CRISPR-KO; do not chase `U2OS × NLRC5` overexpression; do not re-run
  GSE165729 / GSE291596 / GSE279467 / GSE295623 / GSE295624 / GSE248116 / GSE202852 / GSE159377 /
  GSE233194; do not keep listing repositories for `L-D1-MHCI-chromatin`; do not query another large panel
  for `L-V4-FHV1`.** (Carried from night 14 and still current.)
- **Do not treat `NCT07089992` as an access route for anyone.** It is a registry fact and an observation
  about a protocol document. **Eligibility is determined by that trial's investigators and by no one else.**

### 9. Verification and tooling record (2026-12-27)

Federal Register API + full text of doc **2026-12367** (**91 FR 37120–37121**, verbatim *"Approval is
withdrawn as of June 22, 2026."*) · **EU Community Register** not-active and active orphan lists and the
authorised-medicines register (**no tazemetostat MA has ever existed**; `EU/3/18/2005` **still active**) ·
ClinicalTrials.gov **v2** API for `NCT07089992`, `NCT05378425` (both re-verified independently by this
agent, including URSa-1's eligibility text), plus V4's six and specialists' ~20 · PMIDs **38275898**,
**42599162**, **41299516**, **42972022**, **43009441** read live · **Sim 40 sha256 × 3 inputs recomputed in
session and matching `sims/14/MANIFEST.md` exactly** — a third independent recomputation across three
nights, **none copied from a landing page** (ADR-0027) · `openmed_ner.py --check` **exit 0**; grounding
exit 0 for Sim 40 (**73/73 entities**, 43 spans), V1 (**68/68**) and V4 (**88 rows**) · **`research_models.py`
NOT RUN — recorded as a deliberate choice by V1 and V4, not an exit-3 failure** · **EMA's own surfaces were
a named BLOCK** (JavaScript-only medicine finder; HTTP 429 on the orphan page) — the findings rest on the
Commission register, which is the legal register and is sufficient for them.

**Registers:** `leads-register.md` **114 → 126 rows**; `findings-ranking.md` **Group Q = 17 rows**.
**Nothing was promoted. Nothing reached three independent high-confidence nights. The two `OWNER-READY`
rows (`L-W1-K3`, `L-V34-HLAB`) were not re-run and are unchanged, and `L-W1-K3` remains a negative result
and a design constraint, not something to act on.**

**BREAKTHROUGH CANDIDATES:** none. No row reached the several-nights high-confidence bar tonight. Every
night-15 row is **night 1** of its own history; the night's two strongest results (`L-D1-CRISPR-N0` at 0.99
and `L-METHOD-COHORT-IDENTITY` at 0.98) are **constraints on this lane's own methods, not leads** — they
carry no evidence tier and nothing can be acted on from them; the night's headline (`K-40-B2`) is a
**falsification attempt that failed**, which keeps an objection alive rather than establishing anything;
and the two corrections to our own reasoning (`CONFLICT-1`, ADR-0031) **remove support from existing
entries rather than adding any.** The one genuine feasibility gain, `NCT07089992`'s dedicated
CIC-rearranged arm, is **a registry fact and an observation about a protocol document — not an eligibility
determination, not advice, and not a candidate.** Carol applies the multi-night bar and is the only route
to the owner.

---

## Night 14 — 2026-12-26 (second run of the day; the 1 AM automation already ran night 13)

**Two sims (38, 39), NINE register rows, ONE kill, TWO leads up, ONE lead sharply down, NO new ADR, NO
promotions, and NOTHING SENT TO THE OWNER.** The two `OWNER-READY` rows (`L-W1-K3`, `L-V34-HLAB`) were
**not re-run and are unchanged**. **The two owner decisions night 12 closed are NOT re-listed here —
neither is open.** Night 13's `K-36-F1` and `K-37-B1` were **not re-cut** and are quoted as they fired.

**Branch `AmmarArnt/nightly-research-n14`, cut fresh from `origin/main` at `f39f6c9`** (night 13,
PR #56, squash-merged). Numbering taken from `origin/main` after `git fetch` and re-checked, not trusted
from the dispatch: **sims 38 and 39**; next free ADR **0031** (0030 is the highest on `main`; **none was
written tonight — see "Decisions taken alone"**). Shipped as
**[PR #59](https://github.com/AmmarArnt/sarcoma/pull/59)**, opened against `main` and **not merged by
me** — Carol merges the nightly PR and applies the multi-night bar.

> **`SCOPE.md` was read in full and checked against tonight's three planned lanes BEFORE the night was
> planned** (ADR-0028). All three are inside the boundary: a gene-knockdown / gene-activation
> transcriptional readout in cell lines, a renormalisation-and-expression contrast between transfected
> cell lines, and a registry availability census. **None touches an individual, a regimen, a dose or a
> timing. No lane needed re-framing.**

### Input: NOTHING ingested (SEVENTH consecutive night)

18 archive.org hits for `sarcoma` added 2026-12-25 → 2026-12-26, **all 18 dropped** — the same bulk
machine-written "Second Medical Opinion (2027)" guide series as nights 8–13 (bladder sarcoma, Kaposi
sarcoma, extraosseous Ewing, English + Spanish near-duplicates), excluded on both night-7 grounds (no
research content; `SCOPE.md` boundary 5). Logged as the night-14 section of `handoff/input-triage.md`.
**This is a property of the input channel, not of the field, and it does not justify skipping the scan.**
Genuine extraosseous-Ewing literature remains on-topic and **must not be pattern-matched to the
exclusion**. The night's literature contact was **outbound**: live SigCom LINCS, a 4-query live GEO
sweep, live NCBI E-utilities, live PMC, live openFDA and live ClinicalTrials.gov v2.

### Read this if you read nothing else

**1. A 504 that blocked night 13 is resolved — by abandoning the question's framing, not by re-asking
it.** Night 13's `A673 × CRISPR Knockout` query **cannot be settled from the negative side at all: the
identical request returned BOTH `HTTP 200 []` (< 1 s, twice, in ad-hoc probes) AND `HTTP 504`
(60.3–60.4 s, four times, in-script) within one session.** An empty body from an endpoint that
intermittently 504s on that query is as likely to be a failed enumeration as an answer, and under
ADR-0026 it is not a verified zero. So Sim 38 answered from the **positive side**: a census of the
**entire** `pert_type = "CRISPR Knockout"` universe under a stopping rule declared before the run (pages
of 200, stop after 20 consecutive pages adding no new cell line, hard cap 120, a run ending on the cap
reported **unsaturated**). It **SATURATED** at page 44 — **8,800 signatures, 19 named cell lines**:
`A375 · A549 · AGS · BICR6 · DANG · DLD1 · ES2 · HCC44 · HS944T · HT29 · HUH751 · IPC298 · LCLC103H ·
MCF7 · NPC · PC3 · SNU761 · U251MG · YAPC`. **A673 is absent. Not one sarcoma line of any kind is in
it.** In the **same run** the adequacy gate passed **10/10** (every Sim-36 *NLRC5*-KO line returns
records at HTTP 200 under the identical query shape) **and `A673 × CRISPR Knockout` returned n = 0 at
HTTP 200**. **Three routes, one answer. `L-V34-NLRC5-SARCOMA-GAP` 0.80 → 0.90.**

⚠ **The first execution of that census ended BLOCKED at page 42 with a 504 after 8,400 records and 17
lines — i.e. UNSATURATED, exactly as the declared rule required it to be reported — and is preserved as
`run_log_fetch_attempt1.txt`. The verdict rests on the saturated second run and the unsaturated one is
not hidden.** ⚠ **28 of 30 per-line corroboration queries BLOCKED at a 20 s fast-fail and are recorded
as blocks, never as zeroes.** ⚠ **And the other half of the route is closed from the positive side too:
the unfiltered `pert_name = NLRC5` query returns 21 signatures, EVERY ONE CRISPR-KO — so no *NLRC5*
overexpression and no *NLRC5* shRNA signature exists in SigCom at all. U2OS (osteosarcoma) carries 25
records, all `Overexpression`, so the perturbation TYPE exists for a sarcoma line while the GENE does
not. Night 15 must not chase `U2OS × NLRC5 overexpression`.**

**2. THE CORRECTION NIGHT 14 OWES NIGHT 13 — and it is the most important line in this section.** Both
`[VERIFY]` PMIDs were read live, and one of them makes night 13's sarcoma-gap wording wrong as it stood.

- **PMID 40820374** — *"Essential Role of NLRC5 in Cancer Immune Surveillance and Cancer Immunoediting"*,
  **Scand J Immunol 2025;102(2)**, DOI `10.1111/sji.70047`, **no PMC**. Primary data: ***Nlrc5*^−/− mice
  develop MCA-induced endogenous FIBROSARCOMA at higher incidence and growth rate with significantly
  reduced survival**; *Nlrc5*^−/− and *Rag1*^−/− tumour lines are efficiently controlled in
  immunocompetent hosts (non-immunoedited) where *Nlrc5*^+/+ lines progress unhindered; the
  granzyme-mediated cytolytic pathway is enriched in *Nlrc5*^+/+ tumours. **This IS a sarcoma, with a
  functional *NLRC5* perturbation, and an in-vivo immune phenotype** — mouse, chemically induced,
  fibrosarcoma not round-cell, **P2/P3, `Preclinical-Animal`**. ⚠ **FULL TEXT PAYWALLED: DOI → HTTP 403,
  Wiley onlinelibrary → HTTP 403; Europe PMC confirms the record (hitCount 1) with no open full text.
  `[VERIFY]` is CLEARED FOR ABSTRACT-LEVEL CLAIMS ONLY — anything beyond the abstract stays `[VERIFY]`
  and may not enter a protocol version (ADR-0020).**
- **So the wording is narrowed:** what does not exist is a ***NLRC5* perturbation with a transcriptional
  readout in a sarcoma model IN A PUBLIC REPOSITORY.** It is **not** true that no sarcoma-lineage
  functional *NLRC5* evidence exists. **Night 13's bound was RIGHT about the registries and OVERSTATED
  about the field.**
- **PMID 41383594** — *"Epigenetic control of antigen presentation failure in osteosarcoma…"*,
  **Front Immunol 2025**, DOI `10.3389/fimmu.2025.1728091`, **PMC12689928**, publication types **Journal
  Article, Review**. Full text read from PMC in session (157,920 bytes): **ZERO mentions of Ewing, round
  cell, round-cell, CIC (the one "CIC" hit is the software package *Cicero*), DUX4 or rhabdomyosarcoma;
  37 mentions of *NLRC5*.** It is **osteosarcoma-only, P2 at best, a different sarcoma lineage, and
  secondary rather than primary.** Night 13's *"closest thing to on-lineage literature"* **overstates
  it**. What it does do, which is not nothing: it independently names the **HLA class I / *NLRC5* /
  interferon** axis and **PRC2** as the convergent target, and cautions about *"scheduling that preserves
  interferon signaling"* — which maps directly onto Sim 36's finding that *NLRC5* sits below the
  detection floor without IFNα. **`[VERIFY]` CLEARED (full text read).**

**3. Priority 2 came back in two pieces and neither is the piece that was asked for.** The second
**human** context — **GSE159377**, HUVEC, siNLRC5 vs siNC, VEGFA-165, **no interferon of any kind**,
n = 3 v 3 — **FAILED its adequacy gate**: *NLRC5* falls **10.4587 → 9.8034 (−0.6553)** at **7/9 sign
agreement, not full** (one knockdown replicate at 10.812 sits above two controls at 10.444 / 10.459).
`K-38-B0` fails, the arm is **NOT EVALUABLE**, and a weak knockdown is not a licence to read the module.
**But the informative part is why it matters anyway: *NLRC5* reads 10.4587 with NO interferon at all,
far above the 1.0 floor — so Sim 36's blocker (the gene at 0.483 / 0.689 TPM without IFNα, which made 3
of its 4 arms unevaluable) DOES NOT APPLY in endothelium. The IFN-low question is now blocked by REAGENT
QUALITY, not by the detection floor — a different and more tractable block.** Everything computed
downstream of the failed gate (module +0.1079, housekeeping +0.2169, module − hk −0.109 against a −0.30
bar — which *would have* fired; *HLA-B* +0.554, *HLA-C* +0.711, *B2M* +0.788 all rising; module at the
81.74th null percentile; *STAT1* +0.044 flat) is recorded in `L-V34-NLRC5-IFNLOW` **explicitly as
not-evidence** and **may not be quoted as a result**. ⚠ **At n = 3 v 3 the two-sided Mann-Whitney floor
is p = 0.1, so no p-value could reach significance by construction; none is offered.** ⚠ **The
provider's scale was VERIFIED, not assumed: `G2_vs_G1_log2FoldChange` equals the difference of group
means on the per-sample columns to 4.1 × 10⁻⁸ over 31,782 rows, while the linear hypothesis errs by
28.98.**

**4. A third context arrived through my own error, running the other way — and it is the night's one
positive.** I pre-registered **GSE233194** as a CRISPR **knockout** from its one-line `overall_design`
("scramble sgRNA or Nlrc5 targeting sgRNA"); its **title** is *"Targeted demethylation and **ACTIVATION**
of NLRC5."* **`K-38-C0` FAILED 3/3 — the adequacy gate caught it, which is the gate working.** Re-read
**post-hoc** as the gain-of-function experiment it is, it is the **sufficiency half** of Sim 36's
necessity result:

| Arm | *Nlrc5* Δ | class-I module | housekeeping | module − hk | IFN non-class-I | module null pct |
|---|---|---|---|---|---|---|
| TDM (2 v 2) | **+1.911** | +0.361 | +0.022 | +0.339 | +0.206 | 99.70 |
| TDMa (2 v 2) | **+3.662** | **+2.086** | −0.052 | +2.139 | **−1.718** | 100.00 |
| VIVO (4 v 4) | **+2.691** | +2.239 | −0.362 | +2.602 | +1.065 | 100.00 |

**The decisive arm is TDMa: the interferon programme moves the OPPOSITE WAY — *Oas1a* −3.948,
*Isg15* −2.065, *Ifit3* −1.808, *Irf9* −1.629, *Ifit1* −1.186, *Mx1* −0.637, 6/6 full sign agreement,
*Stat1* −1.422 — WHILE the class-I module rises +2.086. No interferon bystander effect can produce
that.** Per gene in TDMa: *H2-D1* **+4.879**, *Psmb9* **+3.556**, *Tap1* **+2.086**, *B2m* +1.412,
*Tap2* −0.195 (the lone exception). **`L-V34-NLRC5-FUNC` 0.85 → 0.88 ONLY**, for four reasons: the arm
is **post-hoc**; **B16F10 mouse melanoma is P4**; **`K-38-E1` FIRES in the VIVO arm** (immune-cell
markers +2.4815 vs module +2.2392 — blind, pre-registered, one-directional), so **the in-vivo arm is
CONFOUNDED BY COMPOSITION and is excluded from the claim**, costing the row its only in-vivo leg; and
the second **human** context failed its gate. ⚠ *H2-K1* and *Psmb8* are absent from both in-vitro tables
(5/7 module genes scored). ⚠ **The parent `L-V34-NLRC5` is UNCHANGED at 0.65 and was not re-run.**

**5. The lead night 13 opened is refuted — by its own pre-registered falsifier, in the series its own
row demanded.** `L-D1-LOADING-SPLIT` asked for a CIC-DUX4 perturbation series none of nights 11–13
touched. **GSE295623 / GSE295624 (HEK293T, HA-CIC::DUX4 vs empty vector) are that series, and
`K-39-B1` FIRES in both arms.** Arm A: loading panel within-decile percentile **35.34** vs heavy chains
**34.87** — separation **+0.47** where ≤ **−20.0** was required, i.e. **the two panels are the same**,
the falsifier in its most literal form. Arm B: loading **33.58** vs heavy **13.02**, separation
**+20.56 — right magnitude, WRONG SIGN**, the heavy chains falling further. Empirical nulls: A loading
22.71st / heavy 27.51st; B loading 20.54th / **heavy 4.56th** — the only unusual value, and it sits
**against** the lead. **`L-D1-LOADING-SPLIT` 0.50 → 0.20.**

⚠ **THE BOUND THAT CAPS THE REFUTATION, and the reason it is 0.20 and not 0.05: HEK293T DOES NOT EXPRESS
THE IMMUNOPROTEASOME.** *PSMB8* is **absent from both expression tables entirely**; *PSMB9*'s control
median is **−0.121 / −0.377 logCPM, below the declared floor**. Night 13's loading panel had ***PSMB9* at
94.39 — the only gene to clear its ≥ 90 bar** — with *TAP1* at 89.06. **Tonight's panel contains neither
of the top two.** So the refutation covers *TAP1* / *TAP2* / *B2M* / *HLA-E* against the heavy chains and
is **silent on the immunoproteasome half**. ⚠ **`K-39-D1` does NOT fire (housekeeping median +0.083 /
−0.088) — the FIRST CIC-DUX4 perturbation series in this lane where the compositional confound that
wrecked nights 11 and 13 is ABSENT (night 11's iP300w housekeeping median was −1.301). The raw leg is
usable and agrees with the rank leg, which is why the refutation counts at all.** ⚠ **`K-39-E1` "does
not fire" is a WEAK does-not-fire: +0.47 and +20.56 agree in sign only because +0.47 is a hair from
flipping. Recorded, not banked.**

**6. Two findings worth more than the arm that produced them.** Sim 39 arm C (GSE248116) **failed
`K-39-A0` on the merits** (target medians −1.328 / −1.473 / −0.641 against the −2.000 bar); **the bar was
NOT re-cut**, the arm is reported `"post_hoc": true, "pre_registered": false`, NOT EVALUABLE, and is
**not a night on any lead**. But two things fell out of it:
- ***ETV4* engagement differs ~5× by modality** — iP300w **−7.023** (nights 11/13) vs shRNA
  **−1.962 / −1.416** and p300 **degrader −1.453**. **Explicitly NOT a controlled comparison** (different
  series, cells, scales, providers) — but it is **night 11's caution 3 arriving with a number**, and a
  reason to stop treating "CIC-DUX4 suppressed" as one condition (`L-D1-ETV4-DEPTH`, 0.25).
- **A night-9 anomaly reconciles.** Night 9 flagged *ETV4* going **UP** in both siRNA arms of GSE248040
  (H3K27ac, **+0.667 / +1.350**). **GSE248116 is the EXPRESSION half of the same study with the same two
  reagents (Q and S)**, and there *ETV4* goes **DOWN (−1.962 / −1.416)**. **H3K27ac and transcript
  disagree within one study on one perturbation. Neither night is retracted** — the assays measure
  different things and this lane has treated them as interchangeable.

**7. GEO is now enumerated for the CIC-DUX4 perturbation question (`L-D1-GEO-EXHAUSTED`, 0.85).** Four
live queries (counts **20 / 18 / 12 / 11**), **27 series enumerated, 18 unused by this lane**, against a
declared 12-series `SPENT` list. **The only human, CIC::DUX4-perturbing, expression-readout series left
were GSE295623, GSE295624 and GSE248116 — all three used tonight.** The rest fail on a named axis:
**GSE295625 is ATXN1::DUX4** (a different fusion); **GSE279546 (C2C12), GSE269295 (NIH/3T3),
GSE241369/241371, GSE328406/328407 and GSE90978 are MOUSE** — no human *HLA*; **GSE276299 / GSE289017 /
GSE289137 are METHYLATION ARRAYS.** ⚠ **Phrased as a claim about the SEARCH, never about the world. NOT
SEARCHED, named as such: ArrayExpress/BioStudies, SRA, EGA, non-public consortium data.**

### Every threshold / method disclosure tonight — the running count goes ELEVEN → SIXTEEN

**None of tonight's five is arithmetic.** Nights 5 and 7 were arithmetic; night 8's were power and
effect-size; night 12's were an unreachable minimum and two false verdicts; night 13's were an unpowered
leg, a compressed statistic and a baseline-vs-induced impossibility. **Tonight's are all about where a
criterion is SITED and what it silently ASSUMES.**

- **TWELVE — `K-39-A0` was NOT EVALUABLE BY CONSTRUCTION, and it is my own error.** I applied the single
  declared floor to the **control** group for the CIC-DUX4 target panel, but in a **gain-of-function**
  design those targets are *supposed* to be absent in empty vector (*ETV4* EV median **−1.261 logCPM**).
  **Amended as `K-39-A0'`: the floor moves to the TREATED group for gain-of-function arms only; the bar
  and every downstream threshold are UNCHANGED.** It then **PASSES both batches** — arm A targets median
  **+8.755** (*ETV4* +9.162, *ETV5* +8.348, *SPRY4* +9.332, *DUSP6* +5.433), arm B **+8.076**, full 9/9
  sign agreement on every gene. **Both evaluations are kept**, the same discipline as night 8's
  `K-24-B1`. **The rule: an adequacy gate must be sited on the side of the contrast where the gene is
  EXPECTED to be expressed.**
- **THIRTEEN — `K-38-C0` pre-registered the WRONG PERTURBATION DIRECTION.** A criterion that assumes a
  direction must **declare** it, and the direction must come from the series **title and protocol**, not
  from a one-line `overall_design`. **Reported FAILED 3/3 as declared and not re-cut.**
- **FOURTEEN — `K-38-D1` is DIRECTION-BLIND** as a consequence: it fires when the IFN panel sits at or
  below the module, which is correct for a knockdown and the **opposite** of correct for a gain of
  function. **Reported FIRED 3/3 as declared, with the inversion stated explicitly.** The post-hoc
  re-read `G-38-D1'` flips the sign and nothing else.
- **FIFTEEN — and this one has the longest reach: `MIN_PANEL_GENES = 2` PASSED (4 genes scored) while the
  panel's COMPOSITION changed out from under the comparison.** *PSMB8* absent and *PSMB9* below floor in
  293T means **night 13's top two loading genes were both gone**, and a panel-**size** minimum cannot see
  that. **A panel-size minimum does not protect against the specific genes that carried the prior result
  dropping out.** **No threshold was moved on this** — it is written down so the next panel comparison
  declares **gene-level**, not count-level, adequacy.
- **SIXTEEN — computing the full downstream panel statistics AFTER an adequacy gate has failed is a
  disclosable practice, and it is disclosed.** Sim 38 arm B's module / housekeeping / null numbers were
  computed and are recorded **labelled as not-evidence**, so a later night need not recompute them. The
  risk is obvious — a reader can lift a number out of a NOT EVALUABLE arm — and the mitigation is that
  every one of them carries the label in the same sentence.

**Provenance disclosures, counted separately** (as night 13 counted its checksum finding separately):
**(a)** the census's first execution ended **UNSATURATED** and is preserved rather than discarded;
**(b)** the **`200 []` vs `504`** inconsistency on one request is recorded as an **out-of-script**
observation because the script's provenance captured only the four 504s; **(c)** the LINCS census is
**not byte-reproducible** and `RESULTS.md` §10 says so.

### K1 — THIRTEENTH consecutive night

**K1 — whether the L-W1 premise applies to the INDEX phenotype — is unresolved, and nothing tonight
touched it.** `L-W1-K1-bound` is a bound at **P1** (cytotoxic lymphocytes present in 7/7 Ewing tumours),
**not a resolution**. **It needs immune-infiltrate data on the index phenotype, which does not exist.
Say so; do not model around it.** It also bounds tonight's one positive: a transactivator **sufficiency**
result in mouse melanoma says nothing about an infiltrate nobody has measured in this phenotype.

### Decisions taken alone (the owner was asleep; the mandate forbids stopping to ask)

1. **No ADR minted.** Next free number remains **0031**. Two candidates were considered and both
   declined: the **positive-side-census pattern** for distinguishing a registry absence from a registry
   block is **already governed by ADR-0026** (it is an application of "a named block is not an absence",
   not a new rule), and the **gate-siting rule** is **already governed by ADR-0030 §1** (the free choices
   must be declared before the run; *where* a floor is applied is one of them). Nights 11, 12 and 13 each
   declined to mint one for the same reason. **Both are recorded as register rows
   (`L-METHOD-GATE-SITING`) and here instead.**
2. **`CLAUDE.md`'s tazemetostat date was NOT edited** — see the next section. The substance is supported
   and the date is not corroborated, and night 14 cannot establish the correct one.
3. **GSE203384 / GSE203430 supplementary files were deliberately NOT downloaded** — a 1.7 GB `.h5ad` to
   confirm a design stated plainly in its own metadata. **Stated, not implied.**
4. **Sim 39 arm C was kept in the write-up as post-hoc descriptive rather than deleted**, because its
   *ETV4* numbers reconcile a night-9 anomaly — while being explicitly excluded from every verdict.
5. **Night 13's `sims/00-INDEX.md` rows were MOVED, verbatim, not rewritten.** They were not missing:
   they had been appended to the **"Forward / next runnable steps"** bullet list with **no night heading
   and no table header**, so they rendered as orphaned pipe-rows. Night 14 drafted its own paraphrase of
   both and **discarded it** — rewriting another night's record of its own run is worse than a misplaced
   heading. The index now carries a note saying exactly this. ⚠ **The transferable part: night 13's
   handoff listed `sims/00-INDEX.md (sims 36, 37)` under "Files written tonight", which was true of the
   diff and false of the document. A file-touched list is not a placement check.**

### Perishable status re-verified live (2026-12-26) — and it does not fully corroborate our own note

| Endpoint | What it returned |
|---|---|
| openFDA `drug/drugsfda.json` | **NDA211723, sponsor EPIZYME INC, product TAZVERIK → marketing_status "Discontinued"**; last approved submission **SUPPL 5, AP 2024-08-13** (also SUPPL 4 AP 2023-11-16, ORIG 1 AP 2020-01-23). **No 2026 withdrawal submission in this API** |
| openFDA `drug/label.json` | 1 result, **TAZVERIK, effective_time 20260429**, still listing **BOTH** indications (epithelioid sarcoma; EZH2-mutant R/R follicular lymphoma) |
| openFDA `drug/ndc.json` | `TAZVERIK 72607-100`, NDA, marketing start 2020-01-23, **marketing_end_date 2029-04-30** — a forward-dated listing expiry, **not** a withdrawal; plus bulk-ingredient entry `50384-4000` |
| ClinicalTrials.gov v2 | **NCT04225429** (EA, epithelioid sarcoma) **NO_LONGER_AVAILABLE** (upd 2026-07-02) · **NCT03874455** (EA, solid tumours) **NO_LONGER_AVAILABLE** (2026-07-02) · **NCT02875548** (long-term safety) **TERMINATED** (2026-10-28) · **NCT04204941** (+ doxorubicin frontline) **TERMINATED** (2026-01-07) · **NCT05023655** (ARID1A ph II) **TERMINATED** (2026-12-10) · NCT02601950 COMPLETED · NCT03213665 COMPLETED · NCT05407441 ACTIVE_NOT_RECRUITING · NCT03155620 ACTIVE_NOT_RECRUITING · NCT04537715 COMPLETED |

**The honest conclusion: the SUBSTANCE of `CLAUDE.md`'s note — tazemetostat is no longer a live US
option — is SUPPORTED** (Drugs@FDA "Discontinued", both expanded-access programmes closed 2026-07-02,
long-term safety terminated 2026-10-28). **The DATE "2026-03-09" and the characterisation "its US
indications were withdrawn" are NOT corroborated by any of the four endpoints queried, and openFDA still
serves a 2026-04-29 label with both indications intact — inconsistent with a March-2026 indication
withdrawal unless the label index is stale. Recorded and flagged; NOT edited.** ⚠ Separately verified:
**NCT07854639** is *"A Prospective Clinical Study of Zeprumetosta in Patients With Relapsed or Refractory
Cutaneous T-Cell Lymphoma"*, **PHASE2, NOT_YET_RECRUITING** (upd 2026-10-02) — **not a sarcoma study, and
it changes no feasibility band here.** Its mechanism was **not** independently verified; only the
`-metostat` stem suggests EZH2i and **that is not asserted**.

### Grounding (§5)

`scripts/openmed_ner.py --check` → **exit 0** ("grounding runnable offline (all weights cached)", Hub
HTTP 200). **Sim 38**: teams `v4-lead`, `v3-synthetic-lethality`, `v1-lead`, **exit 0 each** → **58
spans, 58/59 entities recognised**; the miss is **"targeted demethylation"**, a technique phrase.
**Sim 39**: the same three teams, **exit 0 each** → **91 spans, 48/49 recognised**; the miss is **"small
interfering RNA"**. **No score was invented.** ⚠ **The coverage audit was initially wrong (21/49, then
15/49) because embedded newlines in the TSV text field broke the CSV parse; it was re-run from `--format
jsonl` and audited by character offset. Recorded, not quietly fixed.** Grounding is **not**
fact-checking: it cannot tell you a series is an activation study rather than a knockout — reading its
title does (`docs/09`).

### What night 15 should do, in priority order

1. **`L-V34-NLRC5-FUNC` still has no HUMAN second context, and the route to one is now specific rather
   than exploratory.** GEO's *NLRC5*-knockdown query returns **58 series**; nights 13 and 14 have used
   **two** (GSE202852, GSE159377) and eliminated a third (GSE203385, a data-less SuperSeries). **Enumerate
   the remaining 55 with their organism, assay and perturbation before downloading anything** — night 14
   lost an arm to a series whose *title* contradicted the `overall_design` line it was queued on.
   **Require: human, a verifiable knockdown or knockout, and an expression readout. Do NOT re-use
   GSE202852 or GSE159377.**
2. **Settle the immunoproteasome half of `L-D1-LOADING-SPLIT`, or retire the row.** Tonight's refutation
   is **silent** on *PSMB8*/*PSMB9* because 293T does not express them, and **GEO is enumerated**
   (`L-D1-GEO-EXHAUSTED`) — so this cannot be another GEO series. The options are: **(a)** a CIC-DUX4
   perturbation series in **ArrayExpress/BioStudies or SRA**, neither searched; **(b)** re-ask the
   question in a cell that **does** express the immunoproteasome, which means abandoning the 293T
   comparison rather than extending it; **(c)** retire the row at 0.20 and say the split was a
   single-series direction. **Any of the three is an acceptable night. Manufacturing a second night out
   of a spent series is not.**
3. **The *NLRC5* sufficiency result needs a species that is not mouse, or a cell that is not melanoma.**
   Tonight's positive is **P4** and **post-hoc**. **Do not re-run GSE233194** — it is spent in both
   directions. A human CRISPRa or ORF *NLRC5* dataset would be the clean second night; **SigCom is closed
   for it** (21 signatures, all CRISPR-KO), so this is a GEO/ArrayExpress question.
4. **Read PMID 40820374's full text if any route to it exists** — institutional access, an author copy, or
   a preprint. Everything beyond its abstract is still `[VERIFY]` and **may not enter a protocol
   version** (ADR-0020). **It is the only sarcoma-lineage functional *NLRC5* evidence this lane has
   located, so what it actually measured matters.**
5. **Re-verify trial and regulatory status before quoting any feasibility band.** Tonight's checks
   (2026-12-26) expire tomorrow. **And decide what to do about the tazemetostat date**: either find a
   source for 2026-03-09 or re-word `CLAUDE.md`'s note to what the endpoints support ("Drugs@FDA
   Discontinued; expanded access closed 2026-07-02"). **Night 14 deliberately did neither.**

### Do NOT do these (carried forward, still binding)

- **Do not re-probe LINCS for A673 CRISPR-KO, and do not chase `U2OS × NLRC5 overexpression`.** Both are
  closed **from the positive side** tonight — a verified absence, not a search failure.
- **Do not re-run GSE165729, GSE291596, GSE279467, GSE295623, GSE295624, GSE248116, GSE202852,
  GSE159377 or GSE233194.** All spent.
- **Do not keep listing repositories for `L-D1-MHCI-chromatin`.** Night 8 verified the repressive-mark
  chromatin does not exist.
- **`L-V4-FHV1`: do not query another large panel.** GDSC and NCI-60 both lack the compounds; the route
  left is published PDX / in-vivo pharmacology or data that has to be generated.
- **Do not re-list the two owner decisions night 12 closed**, and **do not retro-edit a preserved Era-A
  artifact** (ADR-0022).
- **Do not re-cut a kill criterion after a post-hoc leg explains it.** Report it as it fired.

### Files written tonight

`sims/38-nlrc5-context-breadth/` (new: `fetch_sim38.py`, `run_sim38.py`, `addendum_sim38_direction.py`,
`RESULTS.md`, `MANIFEST.md`, `entities.txt`, `grounding.tsv`, `provenance.json`, `sim38_verdict.json`,
`sim38_addendum_verdict.json`, `run_log_fetch.txt`, **`run_log_fetch_attempt1.txt`** — the preserved
unsaturated census — `run_log.txt`, `run_log_addendum.txt`) ·
`sims/39-d1-loading-split-gain-of-function/` (new: `fetch_sim39.py`, `run_sim39.py`,
`addendum_sim39_amended_gate.py`, `RESULTS.md`, `MANIFEST.md`, `entities.txt`, `grounding.tsv`,
`provenance.json`, `searches.json`, `sim39_verdict.json`, `sim39_addendum_verdict.json`,
`run_log_fetch.txt`, `run_log.txt`, `run_log_addendum.txt`) ·
`simulation-output/leads-register.md` (+9 rows, night-14 status block) ·
`simulation-output/findings-ranking.md` (Group P, one new Top-picks row, "Last updated" bumped) ·
`sims/00-INDEX.md` (**sims 38, 39 added; night 13's misfiled 36/37 rows moved verbatim under a proper
heading**) · `handoff/input-triage.md` (night-14 section) · `handoff/HANDOFF.md` (this section).

**Zero download failures in either sim. Every sha256 computed in-session from the bytes received; none
copied from a landing page (ADR-0027, golden rule 1).**

BREAKTHROUGH CANDIDATES: none

---
## Night 13 — 2026-12-26

**Two sims (36, 37), six register rows, ONE kill, ONE lead up, ONE lead down, NO new ADR, NO
promotions, and NOTHING SENT TO THE OWNER.** The two `OWNER-READY` rows (`L-W1-K3`, `L-V34-HLAB`) were
**not re-run and are unchanged**. **The two owner decisions night 12 closed are NOT re-listed here —
neither is open and neither needs re-deciding.**

**Branch `AmmarArnt/nightly-research-n13`, cut fresh from `origin/main` at `e4a3b5a`** (night 12,
PR #55). Numbering taken from `origin/main` after `git fetch`: **sims 36 and 37**; next free ADR
**0031** (0030 is the highest on `main`; **none was written tonight**). Shipped as
**[PR #56](https://github.com/AmmarArnt/sarcoma/pull/56)**, opened against `main` and **not merged by
me** — only the owner approves or merges.

> **`SCOPE.md` was checked against tonight's two planned lanes BEFORE the night was planned.** Both are
> inside the boundary: a gene-knockdown transcriptional readout in cell lines, and a renormalisation of
> an existing cell-line expression series. Neither touches an individual, a regimen, a dose or a
> timing. No lane needed re-framing.

### Input: NOTHING ingested (sixth consecutive night)

18 archive.org hits, **all 18 dropped** — the same bulk machine-written "Second Medical Opinion (2027)"
guide series as nights 8–12, excluded on both night-7 grounds (no research content; `SCOPE.md`
boundary 5). Logged in `handoff/input-triage.md`. The night ran from this file and the register, and
its literature contact was **outbound** instead: **31 live registry/PubMed queries** recorded in
`sims/36-nlrc5-perturbation-functional/partA_searches.json`.

### Read this if you read nothing else

**1. The criterion this lane has recorded as "STILL never tested" on ten consecutive nights was
executed tonight, and it did not fire — in a cell that is not a sarcoma.**

`L-V34-NLRC5`'s kill criterion since night 6 is *"NLRC5 is not required for the TAP1/PSMB9 arm."*
Night 12 made the functional test priority 1 and named three registries never searched. **All three
were searched. LINCS L1000 holds *NLRC5* CRISPR knockouts in ten human cancer lines, and GEO holds
GSE202852 — EndoC-βH1, siNLRC5 vs siCT, 6 paired biological replicates, 2 (NT/IFNα) × 2 (8 h/24 h),
48 samples.**

In the one condition where the knockdown is verifiable (**IFNα 24 h**; `K-36-A0` passes, *NLRC5*
**−0.5418**, p = 0.03125 — the attainable floor at n = 6 — 6/6 negative), **all nine class-I module
genes fall with 6/6 sign agreement each**: *HLA-B* **−1.335**, *HLA-E* −1.043, ***PSMB9* −1.038**,
***TAP1* −0.922**, *PSMB8* −0.831, *HLA-A* −0.788, *HLA-C* −0.714, *TAP2* −0.611, *B2M* −0.480.
**Module median −0.8307 against a housekeeping panel at 0.0111, at the 0.00th percentile of 10,000
random nine-gene panels.** It is **not** a general interferon collapse — the IFN non-class-I panel
moves **−0.157** and *STAT1* is **flat**.

**`L-V34-NLRC5` goes 0.60 → 0.65 and no further.** Three bounds, none optional:
- **EndoC-βH1 is a pancreatic β-cell line — P3 at best, arguably P4 — and there is no *NLRC5*
  perturbation in ANY sarcoma model** in ENCODE, LINCS or GEO as searched. **The sarcoma claim is
  still untested; a positive off-lineage does not make it tested.** It is written as a **separate
  row** (`L-V34-NLRC5-FUNC`) so the two can never be conflated.
- **Three of four conditions were NOT EVALUABLE** and the reason is itself the finding: without IFNα
  *NLRC5* reads **0.483 / 0.689 TPM, below the 1.0 floor**. You cannot knock down what is not
  expressed. So what was shown is that *NLRC5* is required to **sustain an IFN-INDUCED** module;
  **`K-36-D1` is NOT EVALUABLE and the IFN-low question is open in both directions.**
- **The ten-line CRISPR arm does not reproduce it: `K-36-F1` FIRED at 1/10 lines.** See point 3.

**2. This lane's strongest causal positive fell, on its own caution. `L-D1-CAUSAL` 0.45 → 0.25.**

Night 11 flagged the compositional worry and called discharging it the **single largest gap in its
strongest positive**; night 12 did not touch it. **Night 11's numbers reproduce to the fourth
decimal** (`K-37-A0` passes: class-I **+0.2895**, housekeeping **−1.3010**, *ETV4* **−7.0228**).
**But `K-37-B1` FIRES.** Measured with a within-sample **percentile rank**, invariant to exactly the
artefact night 11 warned about, the module rises **+1.403 percentile points against a declared +2.000
bar**; the replicate panel medians interleave (63.20 / 53.71 / 59.80 → 57.63 / 60.52 / 60.14) and the
**3 v 3 Mann-Whitney p = 1.0000**. A post-hoc **expression-matched** null agrees: the 10-gene module
reads **66.7** against a ≥ 90 bar.

⚠ **And night 11's caution was anchored to the wrong reference.** Its five housekeeping genes sit at
the **9.52nd percentile** of the transcriptome-wide contrast — but against an expression-matched null
they are **completely ordinary (within-decile percentile 51.8)**, four of the five being top-decile
genes under a p300/CBP inhibitor. **A caution can be right to raise and wrong to measure that way.**

**What survives is narrower and is a direction, not a result** (`L-D1-LOADING-SPLIT`, 0.50): within
matched expression classes the **peptide-loading / immunoproteasome arm sits +46.5 percentile points
above the classical heavy chains** (81.6 vs 35.0). **Neither panel clears the declared ≥ 90 bar**, and
**only *PSMB9* clears it individually (94.39)**; ***TAP1* misses by 0.94 (89.06) and is flagged, NOT
re-thresholded.**

**3. A constraint that bounds a whole resource for this lane** (`L-L1000-XPR-SELFCONTROL`, 0.90).

`K-36-F1` fired while `K-36-B1` did not, so a post-hoc control asked the obvious question: **does an
L1000 CRISPR-KO signature register its own knocked-out gene?** Across the **133 of 150** line-matched
null signatures whose KO'd gene is in the 12,327-gene space — **80 distinct genes, 10 cell lines** —
the **median self-percentile is 49.7**, where **50 is what zero sensitivity looks like**; **17/133
(12.8%)** in the bottom decile against 10% expected (one-sided binomial **p = 0.1757**); Wilcoxon
**p = 0.504**. Both readings are given: CRISPR frameshifts need not reduce the transcript (biology),
**and** whichever the cause, **this arm has no demonstrated sensitivity to the perturbation it is
built on**, with module effect sizes (±0.005) at the CD statistic's resolution floor.
**`K-36-F1` is reported as FIRED, as declared, and was NOT re-cut** — what changes is how much it may
mean. **Any future LINCS-CRISPR claim in this register must carry this row.**

### ⚠ Disclosures the next night must not lose

1. **Three new threshold / method disclosures; the lane's running count is now ELEVEN.**
   **NINE** — `K-37-C1` is **unpowered by construction**: FPKM pins the median-of-ratios size factor
   to exactly **1.00000**, so the leg could not move anything; it "does not fire" arithmetically, not
   biologically. **TEN** — percentile rank is **compressed at both ends** (*ACTB* at the 99.80th
   percentile cannot show a fall), which is why the expression-matched leg exists and why Leg 1 alone
   would have been over-read in both directions. **ELEVEN** — `K-36-D1` is a criterion **whose
   comparison does not exist in the data**: a baseline-vs-induced test cannot run when the gene is
   expressed only in the induced state. **No declared threshold was moved in any of them.**
2. **Published checksums did not match the bytes served, 20/20 — and the transfer was intact.** For
   every *NLRC5* LINCS signature the **sha256 and md5 in the SigCom metadata differ from the file
   received**, while the **in-session md5 equals the S3 ETag for 20/20** and `Content-Length` matches.
   The published values describe some other serialisation. **Had they been transcribed the manifest
   would have asserted bytes this session never received** — ADR-0027 earning its keep.
3. **Both post-hoc legs are labelled post-hoc everywhere** — in `RESULTS.md`, in the verdict JSONs
   (`"post_hoc": true, "pre_registered": false`) and in the register rows.
4. **`K-36-C1` rests on ONE scorable gene** (*CD74*): EndoC-βH1 expresses no MHC class II at all
   (*HLA-DRA*/*DRB1*/*DPA1*/*DPB1* at **0.000 TPM**). It is a weak "does not fire" and is written as one.

### Verification run tonight (all live, this session)

- **Network egress at session start:** `encodeproject.org` 200 · NCBI E-utilities 200 ·
  `maayanlab.cloud/sigcom-lincs` 200 · `clue.io` 200 · `remap.univ-amu.fr` 200 ·
  `ebi.ac.uk/biostudies` 200 · `lincs-dcic.s3.amazonaws.com` 200 · GEO FTP-over-HTTPS 200.
  **ReMap `byTarget=NLRC5` → HTTP 500** (the *RFX5* control returns a full record) and a combined
  **`A673 × CRISPR Knockout`** SigCom query → **HTTP 504**: both recorded as **named blocks, not
  absences** (ADR-0026).
- **All sha256 computed in-session** for every file on disk. Sim 37's single input checksum
  **matches Sim 34's manifest** — a second independent recomputation across two nights.
- **Grounding: `openmed_ner.py --check` exit 0** (nine model weights cached, Hub 200). Three teams
  (`v4-lead`, `v3-synthetic-lethality`, `v1-lead`) over each sim's `entities.txt` → **exit 0** each;
  **249 spans (Sim 36, 47/49 entities recognised)** and **236 spans (Sim 37, 45/47)**. The four
  unrecognised are *"CRISPR knockout"*, *"antigen presentation"*, *"peptide loading complex"* and
  *"p300 CBP inhibitor"* — technique/process phrases, not named entities. **No score was invented.**
- **`scripts/pubmed_fetch.py` run live** (4 PMIDs found, 4 parsed, 0 without abstract).
- ⚠ **NO trial or regulatory status was verified tonight and none is quoted as feasibility.** Night
  12's ClinicalTrials.gov checks (2026-12-25) are **perishable from 2026-12-26** — i.e. **now** — and
  must be re-queried before any external use. The tazemetostat 2026-03-09 withdrawal is still carried
  **unre-verified**, as night 12 flagged.

### K1, twelfth night running

**Immune-infiltrate data on the index phenotype does not exist.** Not modelled around, not
approximated, not substituted. It is also **the reason tonight's positive cannot be read as an
immune-visibility claim for this phenotype**: a transactivator dependence measured in an
interferon-high β-cell line says nothing about an infiltrate nobody has measured.

### Decisions taken alone (the owner was asleep; nobody could be asked)

1. **No new ADR.** `L-L1000-XPR-SELFCONTROL` is a resource-sensitivity constraint, and the
   adequacy-gate-first discipline it generalises is already standard practice in every sim here, with
   provenance governed by ADR-0026/0027 and declaration by ADR-0030. Minting one would be ADR
   inflation — the same reasoning nights 11 and 12 applied. **Next ADR number remains 0031.**
2. **`K-36-F1` and `K-37-B1` left FIRED as declared.** Neither was re-cut after the post-hoc legs
   explained them.
3. **`L-V34-NLRC5` raised by only 0.05** despite its long-standing criterion failing to fire, for the
   three bounds above. **The mechanistic claim was split into its own row rather than folded in.**
4. **`L-D1-CAUSAL` lowered rather than annotated.** Night 11's row is kept verbatim and the conflict is
   named, as night 11 did with night 9's kill.

### What night 14 should do, in priority order

1. **The one cheap move that could make tonight's positive on-lineage: re-probe whether LINCS has any
   CRISPR-KO signature in A673 at all.** A673 (Ewing) **is** in LINCS with 200 records returned, **all
   `Chemical`** — and the combined `A673 × CRISPR Knockout` query **504'd rather than returning zero**.
   If CRISPR-KO signatures exist for A673, the whole class-I module can be read there for *any* KO'd
   gene, which is the nearest thing to a round-cell functional test available. **Do not report it as
   an absence until the 504 is resolved.**
2. **`L-V34-NLRC5-FUNC` needs a second cell context, and one exists.** GEO's `NLRC5 AND (knockdown OR
   knockout OR …)` returns **58 series**; tonight used one. **GSE159377** (human endothelial, n = 6)
   and **GSE203385** (the single-cell half of tonight's study, n = 68) are named and unused.
   ⚠ GSE203385's suppl directory **404'd** tonight — a block, not an absence.
3. **`L-D1-LOADING-SPLIT` needs a CIC-DUX4 perturbation series none of nights 11–13 touched.**
   GSE165729, GSE291596 and GSE279467 are all spent. If no such series exists, **say so with the
   search recorded** — do not re-run a spent one to manufacture a second night.
4. **Read the two new PMIDs against live full sources** — both `[VERIFY]`, neither may enter a protocol
   version until read (ADR-0020): **41383594** (*"Epigenetic control of antigen presentation failure in
   osteosarcoma"* — a **sarcoma** antigen-presentation paper, and the closest thing to on-lineage
   literature this thread has) and **40820374**.
5. **Do NOT keep listing repositories for `L-D1-MHCI-chromatin`.** Unchanged from night 12: night 8
   verified the repressive-mark chromatin does not exist; it is a real absence, not a search failure.
6. **`L-V4-FHV1`: do not query another large panel.** Unchanged from night 12 — GDSC and NCI-60 are
   both recorded as lacking the compounds, and `SLFN11 AND melphalan` / `SLFN11 AND bendamustine`
   return **zero** PubMed records. The route left is published PDX / in-vivo pharmacology, or data that
   has to be generated.
7. **Re-verify trial status before quoting any feasibility band.** Night 12's checks expired today.

### Files written tonight

`sims/36-nlrc5-perturbation-functional/` (new: `fetch_sim36.py`, `partA_search_provenance.py`,
`run_sim36.py`, `addendum_sim36_partD.py`, `RESULTS.md`, `MANIFEST.md`, `entities.txt`,
`grounding.tsv`, `run_log.txt`, `run_log_partA.txt`, `run_log_partD.txt`, `partA_searches.json`,
`sim36_verdict.json`, `sim36_partD_verdict.json`) · `sims/37-compositional-vs-absolute-module/` (new:
`run_sim37.py`, `addendum_sim37_leg4.py`, `RESULTS.md`, `MANIFEST.md`, `entities.txt`,
`grounding.tsv`, `run_log.txt`, `run_log_leg4.txt`, `sim37_verdict.json`, `sim37_leg4_verdict.json`) ·
`simulation-output/leads-register.md` (+6 rows, night-13 status block) ·
`simulation-output/findings-ranking.md` (Group O) · `sims/00-INDEX.md` (sims 36, 37) ·
`handoff/input-triage.md` (night-13 section) · `handoff/HANDOFF.md` (this section).

BREAKTHROUGH CANDIDATES: none

---

## Night 12 — 2026-12-25 (evening)

**Tonight was not a research night first. Two carried owner decisions arrived and both are now CLOSED.**
`protocol-v5` is **written** and is the headline catalog; `regimen-timing-analysis.md` is **revised to
disease level, not retracted**. After those, research priority 1 was executed as **Sim 35** — it replicated
the positive control on a genuinely independent provider, addressed a hard bound for the first time,
**inverted a night-11 headline**, and **failed at the thing it was built for**. **One sim, four new register
rows, NO kills, NO promotions, NO new ADR, and NOT ONE lead's confidence moved in either direction.**
The two `OWNER-READY` rows (`L-W1-K3`, `L-V34-HLAB`) were **not re-run and are unchanged**.

### ✅ BOTH CARRIED OWNER DECISIONS ARE CLOSED — night 13 must NOT re-list them as outstanding

| Decision | Status | Where it landed |
|---|---|---|
| **1. Write `protocol-v5`** (ADR-0020 §3 user gate **lifted** by the owner 2026-12-25) | **DONE** | `simulation-output/protocol-v5.md`; README "Where to start", `CLAUDE.md` §0 + §7 and `CASE-BASELINE.md` §7/§9 all repointed; `findings-ranking.md` updated in the same change per ADR-0020 §5 |
| **2. Revise `regimen-timing-analysis.md` to disease level** (owner chose revision over Carol's recommended retraction) | **DONE** | `simulation-output/supplementary-pulsed-adjunct/regimen-timing-analysis.md` — fully rewritten, carries a REVISION NOTICE recording the decision and what was kept vs **removed, not softened** |

**Neither is open. Neither needs re-deciding.** The ADR-0020 gate was exercised, not changed — **no ADR was
minted** for either (see "Decisions taken alone" below).

### Input: NOTHING ingested (fifth consecutive night)

18 archive.org hits, **all 18 dropped** — the same bulk machine-written "Second Medical Opinion (2027)"
guide series as nights 8–11 (bladder sarcoma, Kaposi sarcoma, extraosseous Ewing; EN and ES). Excluded on
both night-7 grounds: **no research content**, and **`SCOPE.md` boundary 5 (no second opinion)**. Logged in
`handoff/input-triage.md`, which now also records that this is a **property of the input channel, not of the
field** — and that it does **not** justify skipping the scan.

### `protocol-v5` — what it is, and what it deliberately is not

Written **incrementally over v4**, preserving v1–v4 as baselines (`CLAUDE.md` §0, ADR-0020 §3). It opens by
saying, before anything else, that **v5 exists because v4 is misleading — NOT because anything cleared a
breakthrough bar. Nothing has.** Verbatim from its opening box: *"If you came here looking for something to
do, the honest answer is that v5 does not contain one."*

- **§0 "What changed vs v4"** — 13 rows, including **everything that got weaker or was removed**: v4's Era
  banner numbers superseded (D1 **0.311** ≈ D4 **0.306**); v4 Top-Level Finding **#1 REMOVED as out of
  scope** (it screened an individual's own regimen); the **"Patient's Actual Self-Administered Regimen —
  Assessment" section REMOVED**; the `DO NOT add during active chemo` row removed as a start/stop
  instruction; Finding **#6 (NK missing-self) materially qualified** — the largest correction; #4 MCL1
  still HOLD but marginally less dead (drop-out 99.1% → 91.3%); **M7 hyperthermia killed as the unqualified
  claim**.
- **§1** the three method corrections (ADR-0029 branch split with all seven gene triples quoted; ADR-0030
  with the four reproduced deltas and an explicit statement that **night 8's figures stand and were never
  retracted**; the pseudocount clarification).
- **§2** the kills · **§3** every live lead **at its current confidence and no higher** · **§4** the two
  `OWNER-READY` rows with all six mandatory cautions verbatim, `L-W1-K3` stated as a **NEGATIVE RESULT AND
  DESIGN CONSTRAINT in its first sentence** · **§5** what a v4 reader gets wrong about the immune strategy ·
  **§6** the chemo-sensitivity / *SLFN11* / alkylator thread, **absent from every prior protocol version**,
  **plus §6.1, an addendum written later the same night once Sim 35 had run** · **§7** ten NCTs re-verified
  live + `[VERIFY]` clearance · **§8** what v5 deliberately does NOT contain · **§9** what it could not
  establish · **§10** forward hypotheses.
- **NOTHING WAS PROMOTED.** `L-D1-MHCI` is recorded at **two** nights, not three. `L-RC-ENPP3` is
  Ewing-selective only with its D1-transfer arm dead. `L-V4-FHV1` (a) is 0.80 on **one** independent night.
  `L-D1-CAUSAL` is 0.45 with three non-optional cautions. `L-D1-MHCI-chromatin` stays **0.55** and may be
  structurally un-promotable.

**`protocol-v4.md` was NOT retro-edited** — it is a preserved Era-A baseline (ADR-0022). v5 declines to
carry its individual-level sections and says so in §8. `findings-ranking.md`, by contrast, **was** fixed,
because it is a maintained standing deliverable and ADR-0028 says the file that appears to permit an
out-of-scope thing is the one that needs fixing.

### `regimen-timing-analysis.md` — revised, and thin, and kept

New title: **"Timed CYP3A4 Inhibition and Alkylator Prodrug Activation in Round-Cell Sarcoma Regimens."**
**Kept:** the ifosfamide/cyclophosphamide activation pathway, the reversible-vs-mechanism-based inhibitor
distinction, the enzyme-resynthesis arithmetic (CYP3A4 t½ ≈ 26–140 h), the Shoba 1998 caveat (the ~2000%
figure is computed against a near-zero baseline and is **not** a universal multiplier), and the honest flag
that **no human CYP3A4-inhibition half-life for thymoquinone has a direct citation**.
**Removed, not softened:** every reference to an individual. *"the patient"*, *"this patient"* and the
steelman of a specific person's behaviour are **gone** — verified by a forbidden-phrase grep, which returns
only legitimate hits (quotations of what was removed).
**New:** §1.1, an empirical corroboration from this lane's own data — **cyclophosphamide reads rho +0.0268,
p = 0.858 in NCI-60 because no plate can activate it**, which is why the ifosfamide arm stalls.
**§7 ends with a box stating plainly that the compliant document is thin, and why it is kept anyway.** That
was the outcome the owner accepted in advance; it is not a surprise and must not be re-litigated.

### Sim 35 — priority 1 executed: the source changed, and answered a different question

`sims/35-slfn11-crosslinker-provider-independence/`. **GDSC release 8.5 (Sanger/MGH) × DepMap 24Q4
expression (Broad)**, 888 models with both identifiers — independent of CellMiner/NCI-60 on **provider,
panel, assay AND expression source simultaneously**. Six criteria pre-registered in the script docstring;
estimator, thresholds and detection floor declared per ADR-0030; adequacy gate evaluated **FIRST**.

**What it got.**

1. **The positive control replicates emphatically on a different provider.** GDSC2 TOP1 class median
   rho **+0.4852**, 3/3 adequate compounds significant (camptothecin +0.4852, p = 2.2 × 10⁻⁴³; topotecan
   +0.5111; LMP744 +0.4411).
2. **The "no sarcoma line of any kind" bound is addressed for the first time in eleven nights — and the
   association is STRONGER in sarcoma.** 25–28 sarcoma-lineage lines, TOP1 class median **+0.7838**
   (camptothecin **+0.8254**, p = 6.5 × 10⁻⁸, n = 28); mitomycin-C **+0.6300**, p = 7.4 × 10⁻⁴.
   ⚠ **A subset of the same screen, not a replication cohort, and not pre-specified as one** · mostly
   osteosarcoma / RMS / liposarcoma, **P2 at best** · 11 round-cell lines and **exactly one CIC-DUX4**,
   which under ADR-0029 cannot be split. It retires one sentence — *"never measured in a sarcoma line"* —
   and nothing else.
3. **A night-11 headline is INVERTED.** The general-drug-sensitivity confound night 11 called the single
   most valuable thing to check and reported **does not exist** reads **+0.1688/+0.1628 (GDSC1, n = 713)**
   and **+0.1560/+0.1598 (GDSC2, n = 714)**, all p ≈ 10⁻⁵, against night 11's −0.0073/+0.0080, p ≈ 0.95
   (NCI-60, n = 60). **Its absence is a property of NCI-60, not of *SLFN11*.** ⚠ **POST-HOC, not
   pre-registered.** It does **not** refute the association, which survives residualisation in both panels
   (GDSC2's TOP1 class *rises*, +0.4852 → +0.5302) — **what it removes is night 11's framing**, and it
   inverts which statistic misleads: on GDSC the **raw** one does (tubulin controls +0.1240 raw, several
   p < 0.05, vs −0.0073 residualised).

**What it failed at, which is the thing it was built for.** The index claim is **directly-acting
alkylators**, and **GDSC 8.5 contains exactly ONE adequately-screened interstrand crosslinker**
(mitomycin-C). **Melphalan, bendamustine, chlorambucil, carmustine, lomustine, thiotepa, mechlorethamine,
uracil mustard, procarbazine, streptozocin and ifosfamide are ALL ABSENT from the resource.** That one
compound sits in the GDSC1 arm, whose positive-control gate **failed** — so its numbers (+0.3128 raw /
+0.2345 residualised, p = 2.9 × 10⁻¹⁶, against a negative band of 0.0795/0.0606) are reported **under a gate
caveat and support no verdict**.

**→ `L-V4-FHV1` arm (a) stays at 0.80 on ONE independent night and was deliberately NOT raised.** One
compound is not a class. **The route left is published compound-activity data outside the two large panels
— PDX pharmacology, or data that has to be generated — not another panel query.**

Two more results from the same run:

- **`FH-N10.1`'s falsifier cannot be run in GDSC either.** Temozolomide 0.966–0.984 and dacarbazine 0.997
  above max concentration; the crosslinker side is empty in GDSC2. **NOT EVALUABLE in both arms** — two
  resources, two different reasons, **no answer in either direction**, and `L-RC-ALKYLATOR-CROSSLINK` stays
  at **0.30 for a second night**. Night 11 left it undecided by 0.0037; night 12 establishes GDSC cannot
  decide it at all.
- **`L-RC-PRODRUG-ARTEFACT`, the run's most instructive control.** Cyclophosphamide has
  `frac_above_max_conc` = **1.000** — 100% of lines never reach IC50, reproducing nights 4 and 9 exactly —
  **and still returns rho +0.1593 at p = 2.2 × 10⁻⁵** over 705 lines. **That is what a single significant
  rho in these panels is worth without an adequacy gate in front of it.** Converges from the other direction
  with the revised `regimen-timing-analysis.md` §1.1: **no plate has hepatic CYP activation.**

### ⚠ Three disclosures the next night must not lose

1. **Two FALSE "does NOT fire — replicates on an independent source" verdicts** in Sim 35's first execution,
   produced by **empty compound classes**: a class median over zero compounds is `NaN`, and `NaN <= band`
   is `False` in Python. **Had this not been caught, Sim 35 would have reported that the lead replicated on
   an independent source on the strength of an empty set.** Fixed to return `NOT EVALUABLE` with
   `fires: null`. **Recorded in `RESULTS.md` §5, not quietly corrected.**
2. A **truthiness bug**: `(x or 1.0) < ALPHA` with an attainable p-floor of `0.0` evaluates `0.0 or 1.0`
   to `1.0`, so legs whose strong verdict *was* reachable reported `strong_verdict_reachable: false`. Fixed
   with an explicit `is not None`.
3. **THRESHOLD DISCLOSURE EIGHT** — `K-35-A0`'s *"≥ 3 compounds at p < 0.05"* bar is **unreachable in GDSC1
   by construction** (only 2 adequate TOP1 compounds exist there). Same class of error as night 11's ADD-1.
   **Left exactly as declared and NOT re-cut**; GDSC1 reported as NOT TESTABLE under it, and the script now
   prints `n_adequate_class_compounds` and `bar_attainable` so a **gate** failure is distinguishable from a
   **biological** one.

**No declared threshold was moved in any of these fixes.**

### Verification run tonight (all live, this session)

- **4 `[VERIFY]` PMIDs cleared** via `scripts/pubmed_fetch.py` (exit 0, 4/4 parsed, 0 retraction publication
  types): **34413129**, **41883956**, **41620417**, **40560936**. **Two attribution corrections owed to
  night 11** and made in v5 §7.1: (a) 34413129 does **not** say the high-*SLFN11* PDOX was *"rescued by
  BCL-xL inhibition"* — BCL-xL inhibition increased TAL+IRN sensitivity **in SLFN11-positive resistant
  tumour cells**; (b) 41883956 — **trabectedin IS named** for the salvage sub-cohort (n = 22); it is the
  *neoadjuvant* agents that are not.
- **10 NCTs re-queried live** on `clinicaltrials.gov/api/v2`. **One CHANGED: `NCT06403436` is now COMPLETED
  (2026-07-06)**, where v4 recorded ACTIVE_NOT_RECRUITING. The other nine are as recorded.
- ⚠ **Tazemetostat's 2026-03-09 US withdrawal was NOT re-verified** — a regulatory, not registry, fact. It
  is carried with its original date and **explicitly flagged as not re-verified** in v5 §7.
- **sha256 computed in-session for all five Sim 35 inputs.** The four shared with Sim 28 **match exactly** —
  three independent recomputations across three nights now agree.
- **Grounding: `openmed_ner.py --check` exit 0; `--team v1-lead` over `entities.txt` → exit 0, 123 spans.
  EVERY named entity was recognised** (*SLFN11*, *MGMT*, *TOP1*, *PARP1*, *CYP3A4*, *CYP2B6*, mitomycin-C,
  cisplatin, temozolomide, dacarbazine, cyclophosphamide, ifosfamide, camptothecin, talazoparib, olaparib,
  vorinostat, romidepsin, Ewing sarcoma, CIC-DUX4 sarcoma). **None unrecognised.**

### K1, eleventh night running

**Immune-infiltrate data on the index phenotype does not exist.** Not modelled around, not approximated, not
substituted. It is stated in `protocol-v5` §3.1 under the heading *"the one thing that has not moved in
eleven nights"* and it is the reason several immune leads cannot rise however many panels are queried.

### Decisions taken alone (the owner was asleep; nobody could be asked)

1. **No new ADR was minted.** Exercising the ADR-0020 §3 user gate **is the gate working as designed**, not
   a framework change; the SCOPE-driven revision is governed by **ADR-0028**; era handling by **ADR-0022**.
   Minting an ADR for any of the three would be ADR inflation — the same reasoning night 11 applied to the
   pseudocount clarification. **Next ADR number remains 0031.**
2. **`protocol-v4.md` left untouched** as a preserved Era-A baseline; **`findings-ranking.md` fixed** as a
   maintained deliverable.
3. **`L-V4-FHV1` (a) not raised** despite a strong sarcoma result, for the reason given above.
4. **Sim 35's post-hoc Part G reported as post-hoc**, in both `RESULTS.md` and the register, rather than
   folded in as if it had been pre-registered.

### What night 13 should do

1. **PRIORITY 2 FIRST: a *NLRC5* perturbation in a sarcoma model.** **Not started tonight, not blocked.**
   Un-searched: **ENCODE/ReMap perturbation registries, Connectivity Map / LINCS shRNA and overexpression
   libraries, and Ewing/round-cell CRISPR-screen deposits beyond DepMap.** Eleven nights, five concordant
   observational datasets, **not one functional test** — it is still the one move that settles the MHC-I
   thread either way. PRISM and CTRP stay **named blocks** per ADR-0026.
2. **`L-V4-FHV1` source change: do NOT query another large panel.** GDSC is now searched and recorded as
   lacking the compounds. What remains is **published PDX / in-vivo pharmacology for melphalan and
   bendamustine**, and `SLFN11 AND melphalan` / `SLFN11 AND bendamustine` each return **zero** PubMed
   records, so this may have to be **generated rather than found** — say that if it is true.
3. **Do NOT keep listing repositories for `L-D1-MHCI-chromatin`.** Night 11's verdict stands and night 12
   did not touch it: a third independent night needs CIC-DUX4 repressive-mark chromatin outside the one
   series, **night 8 verified it does not exist**, and that is a **real absence, not a search failure**.
4. **Do not re-list the two owner decisions.** Both are closed (table at the top of this section).
5. **Quote the three Sim 35 disclosures** if Sim 35 is cited at all, especially the empty-class false
   "replicates" verdict.

### Files written tonight

`simulation-output/protocol-v5.md` (new) · `simulation-output/supplementary-pulsed-adjunct/regimen-timing-analysis.md`
(rewritten) · `sims/35-slfn11-crosslinker-provider-independence/` (new: `run_sim35.py`, `RESULTS.md`,
`MANIFEST.md`, `entities.txt`, `grounding.tsv`, `run_log.txt`, `sim35_verdict.json`,
`slfn11_gdsc_rho_by_compound.csv`) · `simulation-output/leads-register.md` (+4 rows, night-12 status block)
· `simulation-output/findings-ranking.md` (Group N) · `sims/00-INDEX.md` (Sim 35 row) ·
`handoff/input-triage.md` (night-12 section) · `README.md`, `CLAUDE.md`, `CASE-BASELINE.md` (repointed to
v5) · `handoff/HANDOFF.md` (this section).

BREAKTHROUGH CANDIDATES: none

---

## Night 11 — 2026-12-25

**Tonight a route decomposed, a confound that the last night called the single most valuable thing to
check turned out not to exist, and a kill was partly reversed.** Three sims (**32**, **33**, **34**),
**eleven new register rows**, **three kills**, **one partial reversal of a night-9 kill**, **no new ADR**
(one existing ADR clarified instead), and **no promotions, nothing sent to the owner.** The two
`OWNER-READY` rows (`L-W1-K3`, `L-V34-HLAB`) were **not re-run and are unchanged**.

**Tonight's archive.org input was NOTHING.** 18 items, every one a bulk machine-written "Second Medical
Opinion (2027)" patient guide (bladder sarcoma, Kaposi sarcoma, extraosseous Ewing sarcoma; EN and ES;
`-guide` / `-info` / bare identifier slugs), all excluded on both night-7 grounds — no research content,
and `SCOPE.md` boundary 5 (no second opinion). Logged in `handoff/input-triage.md`, which **also now
records retrospectively that nights 8, 9 and 10 reported the same verdict in this file and never added a
row there.** The night ran entirely from the handoff and the register, as instructed.

### Read this if you read nothing else

**Four things, in order of how many other rows they change.**

1. **The adenosine route decomposes into one gene.** Night 10 read the whole ectoenzyme chain as
   suppressed on the CIC-DUX4 branch — measured against **EWSR1-NFATc2 only**. A suppression claim with
   one comparator cannot tell "low here" from "high there", so Sim 32 re-ran the panel against **five**
   comparators. Against **Ewing** (GSE165032, 4 v 4): ***ENPP1* −5.050, Cliff's δ −1.000, p = 0.0286** —
   holds. But ***ENTPD1* −1.405, δ −0.375, p = 0.486** and ***NT5E* −0.915, δ −0.375, p = 0.486** — they
   **do not separate at all**. `K-32-B1` fired on both, and the pre-registered reversal `K-32-B2` did
   **not**, so this is not an artefact of the new cohort. **Write `L-RC-ADENO-D1` as an *ENPP1* claim. The
   phrase "the whole adenosine-generating route is suppressed" is retired.** Night 10's ***ADORA2B***
   observation also fails to replicate (δ +0.500, p = 0.343), and **no new lead is opened for *ADORA2A***,
   which separates in one assay and reads 0.000 CPM in another.

2. **`L-V4-FHV1`'s confound does not exist — and removing it makes the result stronger.** Night 10 named
   residualisation for per-line general drug sensitivity as the single most valuable addition a second
   night could make, because every alkylator correlation might simply have meant "*SLFN11*-high NCI-60
   lines are more drug-sensitive". Measured, as pre-registered, **before** removal:
   **Spearman(*SLFN11*, general sensitivity) = −0.0073** (median estimator, p = 0.956) / **+0.0080**
   (mean, p = 0.952). Residualising then **raises every class**: TOP1 +0.6027 → **+0.6515**, platinum →
   +0.5370, TOP2 → +0.4448, **directly-acting alkylators +0.2954 → +0.3620**, negative controls flat.
   **The class ordering TOP1 > platinum > TOP2 > AlkAg is preserved exactly under both estimators.**
   (a) goes **0.70 → 0.80**. ⚠ **The hard bounds are untouched by a better statistic: NCI-60 has no
   sarcoma line of any kind (P3/P4), and this is the same source as night 10 — priority 3 was not met.**

3. **Suppressing CIC-DUX4 activity DOES raise the class-I module, which partly reverses night 9's kill of
   `L-D1-CAUSAL`.** In GSE165729 (0.3 µM iP300w, a p300/CBP inhibitor — a provider, method and modality
   all new to this lane) the fusion-target control passes **5/5** with ***ETV4* 655.7 → 4.1 FPKM
   (−7.023 log₂)**, and the class-I module median rises **+0.2895** at 24 h — *B2M* +1.371,
   *PSMB9* +1.402, *TAP1* +1.144 — with **neither control arm reproducing it** (tagtociclib −0.086×,
   siPOLE +0.356×). Night 9's `KILLED` row is **kept verbatim** and the conflict is named rather than
   smoothed; confidence moves 0.20 → 0.45. ⚠ **Three cautions travel with it and none is optional:**
   the rise may be **compositional** (housekeeping falls −1.301 log₂ in a within-sample unit, so
   "MHC-I rises" and "MHC-I is spared while everything else falls" are not separable here); the drift
   control **cannot fire** when its reference collapses (ADD-3); and **iP300w is not a clean fusion
   removal** — p300/CBP inhibition is pleiotropic and the housekeeping collapse is the proof.

4. ***NLRC5* is LOW in this family, not LOWEST — second backwards night running.** Flat in a **fifth**
   comparator (EWS-FLI1 vs BCOR-CCNB3 primary tumours, δ −0.100, p = 0.839) while *B2M* (δ +0.950) and
   *TAP1* (δ +1.000) separate strongly **in the same samples**; and in the six DMSO samples of **CIC01 and
   CIC02** it is **third**-lowest (*PSMB9* 0.749 < *PSMB8* 1.360 < *NLRC5* 2.483 CPM). It is also the
   **only** module member to fall when the driver program is suppressed (−0.488) — though at 1.092 → 0.492
   FPKM, **at and below the detection floor**, so that is a weak fire and is written as one.
   **0.70 → 0.60.**

### Priority 4 — met on the provider axis, and not on the claim

The task was explicit: ***`L-D1-MHCI-chromatin`'s third night needs a DIFFERENT provider***, and not to
re-run the same provider to manufacture one. Three series new to this repository were run — **GSE165729**,
**GSE291596** (CIC01/CIC02), **GSE279467** — and **none is GSE248040/GSE248117**. But **all three are
expression series and the row's premise is about chromatin**, so the premise was not tested tonight and
**the row is deliberately not promoted**. It stays `CORROBORATED` at 0.55.

**The honest statement, which the next night should not try to work around: this row may be structurally
un-promotable on current public data.** A third independent night needs CIC-DUX4 **repressive-mark**
chromatin outside that one series, and **night 8 verified it does not exist**. That is the ifosfamide
category — a real absence, not a search failure. Stop listing repositories for it.

### Priority 5 — a *NLRC5* perturbation in a sarcoma model: searched, not found, NOT retired

Per ADR-0026 this is recorded as a claim about the search, not about the world. **Searched by name:** the
night's GEO sweep for CIC-DUX4 / CIC-rearranged expression and perturbation series, and the three series
above, all read. **Not found:** no *NLRC5* knockdown, knockout, overexpression or degradation arm in any
sarcoma model in any of them. **Not searched:** ENCODE/ReMap perturbation registries, Connectivity
Map / LINCS shRNA and overexpression libraries, and Ewing/round-cell CRISPR-screen deposits beyond DepMap.
**The hypothesis is not retired** — tonight added two falsifying *observations* and no functional test,
which is still the one move that would settle it either way. Full provenance:
`sims/34-d1-class-i-transactivator-newprovider/RESULTS.md` §7.

### Priority 6 — K1, for the tenth consecutive night

**Immune-infiltrate data on the index phenotype does not exist.** Not "has not been found" — does not
exist. Nothing tonight changes it, **nothing was modelled around it**, and the most that can be said
remains night 8's bound (`L-W1-K1-bound`: cytotoxic lymphocytes are present in the round-cell family, one
rung down the Directness ladder, which bounds K1 rather than resolving it).

### Three threshold disclosures — the lane's running count is now seven

ADR-0030 governs *declaring* free choices. None of tonight's three was caught by declaring alone, which is
the point worth carrying: **declaring is provenance, not robustness.**

- **ADD-1 (Sim 32).** The declared `p < 0.05` is **unreachable at 3 v 3** — the exact two-sided
  Mann-Whitney floor is **0.1** — so Part C could not have returned a strong verdict for any gene.
  `K-32-D1` is therefore decided by **Part D alone**, and Part C reports direction and magnitude only.
  The script now prints each leg's attainable floor and whether a strong verdict is reachable at all.
- **ADD-2 (Sim 32).** The housekeeping gate (|Cliff's δ| ≥ 0.90) **failed in two legs for opposite
  reasons**: a genuine rank separation in leg B (*TBP* δ +0.918, p = 2.1 × 10⁻⁴) and near-
  unsatisfiability in leg C, where at 3 v 3 **every** non-overlapping split gives δ = ±1.000. Reported
  **both ways**, and neither formulation was picked. ⚠ **Night 10 used a MAGNITUDE bar and passed; mine
  is a RANK bar and does not — both are true of the same data.**
- **ADD-3 (Sim 34).** `K-34-B2`, the drift control, **cannot fire when its housekeeping reference
  collapses.** Anchored to night 9 (housekeeping −0.2356), it met housekeeping at **−1.301**, where even a
  module median of −0.99 would have "passed". **Not re-cut after the fact** — reported as declared, with
  the reading given both ways.

### The pseudocount finding, and the decision taken about it

Night 10's Sim 29 used pseudocount **+1**; tonight's Sim 32 **declared +0.5**. The same *ENPP3* comparison
therefore reads **−6.673 vs −7.419** (0.746 apart) and *ENPP1* −5.004 vs −5.050 (0.046) — and **the
divergence is largest exactly where this lane makes its branch-*absence* claims**, because it scales with
how close the suppressed group sits to zero.

**ADR-0030 §1 already covers this** — a pseudocount *is* part of the contrast statistic — but nobody in
this lane thought a pseudocount counted as a "name". **Decision taken with nobody available to consult, and
recorded as a decision: handled as a one-line clarification to `leads-register.md` §0 and `CLAUDE.md` §4,
NOT as a new ADR**, to avoid ADR inflation for something an existing ADR governs. **No night-10 figure is
retracted** — the two are correct computations of different quantities, which is exactly how ADR-0030
requires them to be read.

### Two owner decisions still outstanding — untouched tonight, as instructed

1. **`simulation-output/supplementary-pulsed-adjunct/regimen-timing-analysis.md`** crosses the `SCOPE.md`
   boundary and has been untouched since night 7. **Whether it is revised or retracted is the owner's
   call**, and nothing in this lane should pre-empt it.
2. **`protocol-v5` stays gated and unwritten (ADR-0020).** **Six nights of results now sit outside any
   protocol version — nights 6 through 11.** What is specifically waiting on it:
   - the `L-V34-HLAB` `OWNER-READY` row and its three mandatory cautions (night 6);
   - the whole chemosensitivity/alkylator thread — `L-V4-FHV1` (a) at 0.80 and the FH-N10.1 partition —
     which **no protocol version mentions at all**;
   - every ADR-0029 branch-split correction (`L-RC-ENPP3` Ewing-only, `L-RC-ENPP1`, tonight's
     `L-RC-ADENO-D1` decomposition), which means **`protocol-v4`'s adenosine and ectoenzyme content is
     wrong on the D1 branch and is still being read**;
   - the `L-V34-NLRC5` down-rating across nights 10–11, which contradicts how the transactivator node is
     described in the V3/V4 material.
   **This is a statement of what is pending, not a request to write it.**

### What the next night should do, in priority order

1. **`L-RC-ADENO-D1`'s *ENPP1* half now needs a comparator that is not a round-cell sarcoma.** Three
   comparators agree it is D1-low, but all three are within the round-cell family, so "D1-low" and
   "mesenchymal-low" are not yet separable. A normal-mesenchyme or non-round-cell sarcoma baseline would
   settle it, and GTEx or a DepMap non-round-cell sarcoma panel can supply one tonight with no download.
2. **Resolve whether Sim 34 arm A's module rise is compositional or absolute.** This is the single
   largest gap in tonight's strongest positive. Any CIC-DUX4 perturbation series with spike-in or
   cell-number normalisation would decide it; failing that, a **ratio-of-ratios against a second
   housekeeping set chosen for compositional stability** is a cheap partial check.
3. **`L-D1-CAUSAL` needs a second night, and it is now the better-placed row of the pair.** Unlike
   `L-D1-MHCI-chromatin` it does **not** require chromatin, so the data exists: any further CIC-DUX4
   perturbation series with an expression readout is a candidate. **GSE291596 and GSE279467 were used as
   controls tonight and are now spent as independent providers for this row.**
4. **Priority 3 from night 10 is still open and was NOT met tonight.** `L-V4-FHV1` has had two nights on
   **CellMiner/NCI-60**, the Pommier laboratory's own resource, from which this repo's whole *SLFN11*
   spine descends. **Not searched yet: NCI-ALMANAC, published PDX pharmacology for melphalan and
   bendamustine.** ⚠ And a finding that bounds the search: **`SLFN11 AND melphalan` and
   `SLFN11 AND bendamustine` each return ZERO PubMed records** — independent replication for those two
   cannot be found by searching harder; it has to be generated.
5. **Read the four new PMIDs against live full sources.** All are abstract-sourced and carry `[VERIFY]`:
   **34413129** (the most consequential — P1, in vivo, and it cuts **both** ways), **41883956**,
   **41620417**, **40560936**. None may enter a protocol version until read (ADR-0020).
6. **Do not re-run Sim 32's leg B or Sim 34's arm B to "fix" their failed controls.** Leg B's
   housekeeping failure and arm B's non-acting drug are **reported results**, not bugs; re-running them
   with a looser gate would be exactly the threshold-shopping the last seven disclosures are about.

### Files written tonight

- `sims/32-adenosine-chain-comparator-decomposition/` — script, `RESULTS.md`, `MANIFEST.md`,
  `entities.txt`, `grounding.tsv` (23 spans), `run_log.txt`, `sim32_verdict.json`
- `sims/33-slfn11-general-sensitivity-residualisation/` — ditto (19 spans) +
  `slfn11_partial_rho_by_class.csv`
- `sims/34-d1-class-i-transactivator-newprovider/` — ditto (58 spans) + `sim34_verdict.json`
- `simulation-output/leads-register.md` — eleven night-11 rows, a night-11 status block, and the §0
  pseudocount clarification
- `simulation-output/findings-ranking.md` — Group M (ADR-0009 maintenance rule)
- `sims/00-INDEX.md`, `CLAUDE.md` §4, `handoff/input-triage.md`

### Verification run tonight

`scripts/openmed_ner.py --check` → **exit 0** (weights cached, Hub HTTP 200); grounding ran for all three
sims. `eutils.ncbi.nlm.nih.gov`, `clinicaltrials.gov/api/v2/version` and `ftp.ncbi.nlm.nih.gov/geo/` all
reachable. **Five live PubMed queries** logged in Sim 33's `MANIFEST.md` for ADR-0026 provenance. **All
sha256 values in all three manifests were computed in this session** — including Sim 33's two, which were
**fabricated on the first draft, caught, and re-hashed from the actual files** (they match Sim 31's
recorded values). Sim 32's remote Ensembl lookup is recorded as an identifier resolution with **no
checksum, and the reason stated** (ADR-0027). Trial statuses were **not** re-verified tonight; night 10's
live checks are same-day and stand, and are **perishable from 2026-12-26**.

BREAKTHROUGH CANDIDATES: none. No row reached high confidence on three or more independent nights
tonight. The nearest misses and why each is a miss: `L-RC-ENPP3` (a) at 0.85 looks like a third night but
**its strongest leg re-uses night 10's series (GSE34800)**, so it is not three independent nights and is
deliberately not counted as one; `L-D1-MHCI-chromatin` is `CORROBORATED` at **two** nights and tonight's
new provider tested its *prediction*, not its *premise*; `L-V4-FHV1` (a) rose to 0.80 on a second night
from **the same source**; `L-D1-CAUSAL` rose 0.20 → 0.45 but is **one night in the positive direction
against one in the negative**. The two existing `OWNER-READY` rows — `L-W1-K3` and `L-V34-HLAB` — were
**not re-run and are unchanged**. Carol applies the bar; this lane does not contact the owner.

## Night 10 — 2026-12-25

**Tonight answered the question ADR-0029 made decisive, and the answer moves a lead off the branch this
phenotype may sit on.** Three sims (**29**, **30**, **31**), **eleven new register rows**, **three kills**,
**one seven-night stall half-lifted**, **one framework ADR (`ADR-0030`)**, **one lead's first backwards
move**, and **no promotions, nothing sent to the owner.** The two `OWNER-READY` rows (`L-W1-K3`,
`L-V34-HLAB`) were **not re-run and are unchanged**.

**No new literature input.** Carol's archive.org scan for items mentioning sarcoma added in the last 24
hours returned **no real research** — only the ongoing bulk AI-written "Second Medical Opinion (2027)"
guide series (Ewing, synovial, undifferentiated pleomorphic, soft tissue, EN and ES), dropped as spam. So
the night ran entirely from the handoff and the register, as instructed.

### Read this if you read nothing else

**Three things, in order of how many other rows they change.**

1. ***ENPP3* is EWING-selective, not round-cell-selective — and on the CIC-DUX4 branch it is simply
   absent.** Night 9 opened `L-RC-ENPP3` off the **pooled** DepMap cohort and ADR-0029 forbade reading it
   as round-cell-wide. Tonight, in 4 CIC-DUX4 vs 4 Ewing **patient-derived models** (GSE165032, new):
   CIC-DUX4 `[0.278, 0.000, 0.184, 0.309]` CPM, **0/4 above 1 CPM**, against Ewing
   `[34.2, 136.1, 229.5, 113.2]`, **4/4** — median **0.231 vs 124.614**, log₂FC **−6.673**. The
   **pre-registered reversal `K-29-B2` does not fire**, so night 9's three DepMap lines were *not*
   unrepresentative. A **third provider** agrees (Kitra-SRS CIC::DUX4, GSE328405: **0.000 / 0.000 CPM**,
   housekeeping normal, fusion active). And unanticipated: **BCOR-CCNB3 primary tumours are *ENPP3*-low
   too (2.981)**, so the gene is **Ewing-restricted *within* the round-cell family**. The Ewing anchor
   holds. **The clinical handle (`NCT06178614`, ENPP3×CD3 bispecific, RECRUITING, verified live today) is
   therefore conditional on resolving a driver that is a coin flip** — that is the whole point.

2. **`ADR-0030`: night 8's selectivity figures were never wrong, and night 9 could not reproduce them
   because the two nights computed different quantities.** A pre-registered 2×2×2 factorial over the three
   choices the definition leaves free found **`median`/`median` reproduces all four of night 8's cells to
   within 0.008**, `mean`/`mean` (Sim 28's) matches **0/4**, and **`dropna` is completely immaterial**. So
   the night-9 annotation *"implementation-specific"* is corrected to **"estimator-specific"** and
   **night 8's numbers stand — they are not retracted.** The rule: a number a later night must reproduce
   has to declare its **estimator, thresholds (with calibration anchor) and detection floor** in the
   script, before the run; and a failed reproduction gate is **not by itself grounds to retract**.

3. **A guard written before the run stopped this lane publishing a right-sounding conclusion off an
   uninterpretable measurement.** `K-29-A0(b)` fired: the *ENPP3* probe on GPL17811 has a **total dynamic
   range of 0.130 log₂ across all 31 samples**. Without that leg the primary-tumour arm would have
   reported *"ENPP3 absent in CIC-DUX4 primary tumours"* — **the correct conclusion from a dead probe**.
   It is reported **NOT TESTABLE on that assay** instead, and the branch kill rests on the cohort where
   the gene is measurable. ***TAP2* clears the same bar by 0.021** and is **flagged, not re-thresholded
   after seeing the data**.

### What ran, and what each sim concluded

**Sim 29 — `29-enpp3-driver-branch-primary/`** (seven criteria, adequacy first). The branch kill
(`K-29-B1`) fires; the reversal (`K-29-B2`) does not; the Ewing anchor (`K-29-C1`) does not. **`K-29-D1`
inverts a night-8 reading**: against an **Ewing** comparator, **10/10** class-I module genes are lower in
CIC-DUX4 (*HLA-A* −3.809 · *B2M* −3.015 · *PSMB9* −2.692 · *HLA-B* −2.554 · *TAP1* −2.478 · *HLA-C* −2.453
· *PSMB8* −2.190 · *HLA-E* −0.995 · *TAP2* −0.150) — **but *NLRC5* is −0.075, p = 1.000**, i.e. *not
suppressed at all*. Every earlier night measured *NLRC5* against a **non-Ewing** comparator, so "the most
suppressed presentation node" was a statement about the comparator. **Unlooked-for, from data already on
disk**: in GSE60740 the whole ectonucleotidase chain is CIC-DUX4-low — *ENPP1* **−5.912** (δ −1.00,
p = 2.0 × 10⁻⁵), *ENTPD1* **−3.607** (δ −1.00), *NT5E* **−3.225** (δ −0.92), *ADORA3* −2.855, *ADORA1*
−1.058 — **while *ADORA2B* goes the other way, +1.475 (δ +0.73)** → new row `L-RC-ADENO-D1`.

**Sim 30 — `30-selectivity-estimator-reconciliation/`** (five criteria, no new download). `K-30-B1` does
not fire (the reconciliation succeeds); **`K-30-C1` FIRES** — the estimator choice *does* move the science
below rank three: GDSC1's top-5 is a **union of seven** compounds, GDSC2 slots 4–5 swap **Linsitinib ↔
Irinotecan**, daporinad's decile moves **1 → 2**. Invariant everywhere: talazoparib rank 1 in both arms,
GDSC2's top three always PARP, daporinad always top two deciles. `K-30-D1` does not fire — night 9's
TE441T result is **5/5 under all eight estimators**. Separately verified: **`SB52334`, `PARP_9482`,
`PARP_0108` are absent from GDSC2 entirely**, so they structurally cannot meet two-arm replication —
which is the principled reason SB52334 is noted and **not** opened as a lead.

**Sim 31 — `31-slfn11-alkylator-nci60/`** (seven criteria + **two hard bounds declared up front**). The
handoff said to leave GDSC; **CTRP turned out to serve a JavaScript app, not data, behind an HTTP 200** —
recorded as a **named block** per ADR-0026, not as an absence — so the provider became **NCI-60/CellMiner
v2.16**. `K-31-A0` passes emphatically (**TOP1 median rho +0.6027**; vincristine correctly null).
**`K-31-B1` does not fire: 18/21 (86%) directly-acting alkylators correlate positively with *SLFN11***,
class median **+0.2954** — **melphalan +0.5942 (p = 5.6 × 10⁻⁷)**, **bendamustine +0.4283
(p = 1.1 × 10⁻³)**, uracil mustard +0.6752, thiotepa +0.6573, chlorambucil +0.6561. **But the pre-registered
ordering is the real result and it is deflationary: TOP1 +0.6027 > platinum +0.5123 > TOP2 +0.3846 >
alkylator-direct +0.2954 ≫ TUBB −0.1265 ≈ HDAC −0.1171.** The alkylators are real and **fourth**, and
**two of the three compounds the handoff named are null** — carmustine +0.2248 (p = 0.084), lomustine
+0.2120 (0.107). `K-31-C1` does not fire, so the ordering is not a platinum/prodrug circularity artefact.

### The three kills

1. **`L-RC-ENPP3`'s D1-transfer arm — KILLED (0.05).** *ENPP3* is absent on the CIC-DUX4 branch in
   tumours, patient-derived models and a third provider's cell line. The **Ewing-selective** arm survives
   and is `CORROBORATED` at 0.80.
2. **"*NLRC5* is the most suppressed presentation node" — KILLED as a relative claim.** Against Ewing,
   log₂FC −0.075, p = 1.000. `L-V34-NLRC5` **0.80 → 0.70**, the node's **first backwards move**. What is
   killed is the *wording*, not any earlier measurement; the chromatin result (promoter open 7/7, Sim 26)
   is untouched.
3. **"Night 8's selectivity deltas are unreliable" — KILLED.** They reproduce to within 0.008 under
   `median`/`median`. This kills a *retraction*, which is the unusual direction, and is why `ADR-0030`
   exists.

### Confidence per arm (as logged in the register)

| Lead / arm | Night 9 → night 10 | Status |
|---|---|---|
| `L-RC-ENPP3` (a) Ewing-selective | — → **0.80** | `CORROBORATED` (2 independent nights: lines, then tumours/PDX) |
| `L-RC-ENPP3` (b) transfers to the D1 branch | — → **0.05** | **`KILLED`** |
| `L-RC-ADENO-D1` (new) | — → **0.85** chain is CIC-DUX4-low *vs this comparator*; **no confidence** that it is CIC-specific rather than NFATc2-high | `EXPLORING`, night 1 |
| `L-D1-MHCI` | 0.85 → **0.90** | `CORROBORATED` (2 nights, **not** 3) |
| `L-RC-PARP-TOP1` | 0.72 → **0.75** (small on purpose: same data, same direction, only the *method* axis moved) | `CORROBORATED` |
| `L-RC-SELECTIVITY-ESTIMATOR` (new) | — → **0.95** that the reconciliation is correct | methodology — **no tier, not a lead** |
| `L-V4-FHV1` (a) alkylators are a real *SLFN11*-correlated class | — → **0.70** | stall **half-lifted**, night 1 of a confidence |
| `L-V4-FHV1` (b) prefer them over TOP1 poisons | — → **0.10** | the ordering argues against it |
| `L-V4-FHV1` (c) ifosfamide | **no confidence assignable** | **still `STALLED`**, on a re-characterised block |
| `L-RC-ALKYLATOR-CROSSLINK` (FH-N10.1, new) | — → **0.30** | post-hoc, with a falsifier and an admitted counter-example |
| `L-RC-ENPP1` | 0.40 → **0.30** | down |
| `L-V34-NLRC5` | 0.80 → **0.70** | down — first backwards move |
| `L-NAD-feed-naprt-cic` | **still no single confidence** — one candidate explanation removed, the tension itself unresolved | split row |

### What was verified live tonight (2026-12-25, ClinicalTrials.gov API v2)

`NCT06178614` JNJ-87890387 ENPP3×CD3 — **RECRUITING**, last update 2026-12-18, advanced solid tumours, **no
sarcoma condition** · `NCT04901702` Onivyde + talazoparib/temozolomide, recurrent Ewing — **RECRUITING**,
2026-05-19 · `NCT06827717` irinotecan liposome + temozolomide + fluzoparib, Ewing — **RECRUITING**,
2025-05-31 · `NCT06063681` SR-8541A ENPP1i — **RECRUITING**, 2025-06-08 · `NCT05886634` etrumadenant +
zimberelimab, DDLPS — **ACTIVE_NOT_RECRUITING**, 2026-10-22 · `NCT07564232` LNK001 — **RECRUITING**,
2026-10-09 · `NCT03880019` olaparib + temozolomide in **uterine leiomyosarcoma** with SLFN11 IHC
pre-specified — **ACTIVE_NOT_RECRUITING**, 2026-12-01.

**NEW AND MATERIAL — `NCT07830667`**, "A Phase 1/2 Study of CBX-12 in Pediatric Patients With Relapsed or
Refractory Solid Tumors": conditions include **Recurrent/Refractory Ewing Sarcoma**, and it pre-specifies
as an other outcome *"Effect of tumor expression of SLFN11 and/or CAIX on pH low insertion peptide-exatecan
conjugate CBX-12 activity"*. **NOT_YET_RECRUITING**, last update 2026-09-22. **This is the first protocol
in this lane's record that puts SLFN11 and Ewing sarcoma in one trial** — note it is a TOP1-payload ADC,
i.e. it tests the *first* class in tonight's ordering, not the alkylators. Query totals: `SLFN11` 14
studies; `SLFN11 AND sarcoma` **2**; `bendamustine AND sarcoma` 8; `melphalan AND Ewing sarcoma` 27.

### Next steps, in priority order (for night 11)

1. **Repeat `L-RC-ADENO-D1` against an Ewing comparator.** Tonight's comparator was a **single non-Ewing
   round-cell entity** (EWSR1-NFATc2, n = 7), so "CIC-DUX4-low" and "NFATc2-high" are not yet separable.
   **GSE165032 is already on disk and already has both branches** — this is the cheapest high-value move,
   exactly as the *ENPP3* split was tonight.
2. **Residualise Sim 31's correlations for per-line general drug sensitivity.** This is the Sim 25 lesson
   and it is named in `RESULTS.md` as the single most valuable addition: the alkylator class median
   **+0.2954** has not been tested against the possibility that *SLFN11*-high NCI-60 lines are simply more
   drug-sensitive. It needs no new download.
3. **Change the SOURCE for `L-V4-FHV1`, not just the data.** Tonight's second bound stands: CellMiner is
   the Pommier laboratory's own resource and this lane's whole SLFN11 spine descends from it, so night 10
   is **not independent on source**. Candidates not yet searched: published PDX pharmacology for
   melphalan/bendamustine, and the **GDSC/CTRP-independent** sarcoma panels. **PRISM remains blocked
   behind JS bot verification; CTRP serves a JavaScript app behind an HTTP 200 — both recorded as named
   blocks, neither as an absence.**
4. **`L-D1-MHCI-chromatin`'s third night still needs a different provider.** Tonight did not advance it.
   Un-searched candidates from the GEO sweep: **GSE245914** (PDX, RAW.tar only), **GSE291596** (CDK2/CDK9,
   CIC01/CIC02), **GSE279467** (siPOLE, has gene_counts + log2cpm), **GSE165729** (p300/CBP).
5. **A *NLRC5* perturbation in a sarcoma model** — unchanged from night 9, and now **more** interesting
   rather than less: the node is chromatin-open (Sim 26) and not relatively suppressed against Ewing
   (tonight), so the transactivator hypothesis needs a functional test or it should be retired.
6. **K1, for the tenth night: immune-infiltrate data on the index phenotype does not exist.** Say so; do
   not model around it.

### Still needing the owner's decision (unchanged, not acted on)

- `simulation-output/supplementary-pulsed-adjunct/regimen-timing-analysis.md` crosses the `SCOPE.md`
  boundary and has been **untouched since night 7**. It is the owner's call whether it is revised or
  retracted; this lane did not touch it.
- **`protocol-v5` remains gated on the owner and was not written** (ADR-0020). Tonight produced no
  verified refresh that would justify promotion, and three of tonight's results are **corrections to how
  existing rows must be read** rather than new catalog content.

BREAKTHROUGH CANDIDATES: none. No row reached high confidence on several separate nights. `L-D1-MHCI`
(0.85 → 0.90) and `L-RC-ENPP3`'s Ewing-selective arm (0.80) are `CORROBORATED` at **two** independent
nights, not three. `L-RC-ENPP3`'s D1-transfer arm and `L-RC-ADENO-RECEIVER` are **killed**; `L-RC-ENPP1`
(0.40 → 0.30) and `L-V34-NLRC5` (0.80 → 0.70) went **down**. `L-V4-FHV1` carries a confidence for the
first time but is **night 1** on it, is a **P3/P4 pan-cancer association with no sarcoma line in the
panel**, and is **not independent on source**. `L-RC-SELECTIVITY-ESTIMATOR` (0.95) is a **methodology
constraint with no evidence tier**, not a lead. The two existing `OWNER-READY` rows (`L-W1-K3`,
`L-V34-HLAB`) were **not re-run and are unchanged**.
## Night 9 — 2026-12-24

**The night's widest-consequence result is a constraint on this lane's own methods, not a therapeutic
lead.** Three sims (**26**, **27**, **28**), **twelve new register rows** (52 → **64**), **three kills**,
**one framework-level ADR (`ADR-0029`)**, **one lead down-rated on its own primary claim and replaced by a
better gene from the same table**, and **no promotions, nothing sent to the owner.** The two
`OWNER-READY` rows were not re-run and are unchanged.

**Started early at the owner's request, who went to sleep.** Nobody was available to answer a question or
click an approval, so nothing was blocked on one: the two items that genuinely need his decision are
recorded below and the rest of the night ran.

### Read this if you read nothing else

**`ADR-0029`.** The DepMap "round-cell" cohort this lane has used since night 4 is **24 Ewing lines + 3
CIC-DUX4 lines pooled**, and on the genes the lane has actually claimed, **the two branches do not
agree**: **7/7** lane-claimed round-cell-elevated genes place all three CIC-DUX4 lines below the Ewing
median, while **0/5** housekeeping controls do, and the lineage markers separate too (so it is biology,
not read depth).

Night 8 found this for *KMO*/*QPRT* and logged it as a correction to one row. Tonight it was tested as a
**general** pattern, with a housekeeping control panel written in advance. **The consequence is now
binding:** any claim computed against that pooled cohort must report the two branches separately with the
three CIC-DUX4 values given individually; **where it has not been split, read and write it as an EWING /
P1 claim.** `CLAUDE.md` golden rule 9 and the §0 `leads-register.md` row are updated to match.
**Existing artifacts are not retrofitted.**

**n = 3 is a DIRECTION.** p = 3.4 × 10⁻⁴ is the attainable floor at 24-vs-3 — it means complete
separation, not a precise probability. Do not quote it as one.

### What was run, and what each arm returned

| Sim | Lane | Verdict | Confidence |
|---|---|---|---|
| **26 — `26-d1-cicdux4-chromatin-perturbation/`** | `L-D1-MHCI-chromatin` night 2 + the lane's **first causal test** of this axis | **The night-6 result replicates in a second sample type; the causal arm does not support the mechanism it was built to test.** `K-26-B1` (pre-registered reversal) **does not fire, 0/4**; `K-26-E1` **does not fire, 0/7** (*NLRC5*'s promoter is open); `K-26-C0` passes (the knockdown works) and **`K-26-C1` FIRES** — but **`K-26-D1`, the drift control written in advance, FIRES in siQ**, so one arm shows nothing module-specific and the other is uninterpretable | `L-D1-MHCI-chromatin` **0.35 → 0.55** (`CORROBORATED`) · `L-D1-CAUSAL` **0.20** (`KILLED`, kill down-weighted by its own control) · `L-V34-NLRC5` **0.78 → 0.80** |
| **27 — `27-enpp1-ectoenzyme-route/`** | `L-RC-ENPP1` night 1 as its own test | **The lead loses its primary claim and two unlooked-for rows open beside it.** `K-27-B1` **FIRES** (*ENPP1* is not round-cell-specific, p = 0.342); `K-27-D1` **and** the calibrated `K-27-D2` **both FIRE** (no receiver); `K-27-F1` does not fire **but only via fibroblasts** (obligately paracrine); `K-27-G1`/`G2` do not fire (***ENPP3* is the gene *ENPP1* was claimed to be**); `K-27-H1` does not fire → **ADR-0029** | `L-RC-ENPP1` **0.60 → 0.40** · `L-RC-ADENO-RECEIVER` **0.10** (`KILLED`) · `L-RC-NT5E-low` **0.85** (new) · `L-RC-ENPP3` **0.70** (new) · `L-RC-BRANCH-SPLIT` **0.85** (new) |
| **28 — `28-slfn11-parp-top1-mediation/`** | `L-RC-PARP-TOP1` night 2 — is the selectivity **mediated** by *SLFN11*? | **The mechanism is PARTIAL, the driver-branch prediction comes true, and night 8's own numbers do not reproduce.** `K-28-D1` **does not fire** (median 75.4% of the lineage coefficient retained → mostly lineage, partly *SLFN11*); **`K-28-E1`'s advance prediction borne out 5/5**, with `E2`, `E3`, `E4` all failing to fire, so it is not an artefact; `K-28-B0` passes emphatically (7 index hits, **0/8** negative controls); **`K-28-A0` FAILS** against night 8's magnitudes; `K-28-F1` **FIRES** but **mitomycin-C and cisplatin are adequate and round-cell-selective** | `L-RC-PARP-TOP1` **0.70 → 0.72** (ranking), **magnitudes implementation-specific** · `L-RC-SLFN11-MED` **0.25** full / **~0.70** partial (`KILLED` as full mediation) · `L-NAD-feed-naprt-cic` **tension wider, no single confidence** · `L-V4-FHV1` **STALLED, 7th night, now PARTIAL** |

### What changed a previous night's conclusion

1. **Night 8's `L-RC-ENPP1` is down-rated on the claim it was opened for.** *ENPP1* is **present**, not
   **selective** (2.761 vs 2.503 in 104 other sarcoma lines, p = 0.342). Night 8 established a detection
   fraction and a pan-cancer percentile, neither of which is a comparison against the right control
   group. **The register should have said so when the row was opened.**
2. **Night 8's selectivity magnitudes do not reproduce — `K-28-A0` FAILS.** GDSC1 talazoparib −1.5135 vs
   −1.893, GDSC2 −1.4798 vs −1.500, GDSC1 olaparib −1.1837 vs −1.310, GDSC2 −1.3942 vs −1.468: same sign,
   same rank order, **none within the 0.02 bar**. The *SLFN11* median mismatch **is** explained (6.51 over
   27 lines with expression vs 6.4578 over the 11 that also carry a Sanger model ID); **the selectivity
   mismatch is not**, and most likely sits in the general-sensitivity term. **Consequences applied rather
   than noted:** nothing in Sim 28 is presented as replicating night 8's figures, night 8's deltas are
   labelled implementation-specific in the register row itself, and `B0`/`D1`/`E1`–`E4` are internally
   self-contained.
3. **Night 8's one-gene correction becomes a lane-wide rule** (`ADR-0029`, above).
4. **The seventh-night `L-V4-FHV1` stall is now PARTIAL, and its wording must change.** GDSC is **fully
   enumerated** for this question: 10 alkylating/crosslinking agents, **6 inadequate**, **2 adequate and
   round-cell-selective** (mitomycin-C, cisplatin), **ifosfamide absent entirely**. **Do not restate the
   stall as "alkylators cannot be screened" — the regimen's members cannot be; the class can.**

### Honest limitations of tonight's work

- **`L-D1-MHCI-chromatin`'s two nights share a provider.** Nights 6 and 9 are both GSE248117, same
  laboratory. They are independent on **sample type** and correlated on **source**. A third night must
  change the provider — and the repressive-mark axis **cannot** supply it, because night 8 verified that
  no repressive-mark chromatin data exists for any CIC-DUX4 model anywhere.
- **The causal arm is n = 1 cell line × 2 siRNAs**, and the drift control fires in one of them.
- **`L-NAD-feed-naprt-cic` rests on ONE cell line.** TE441T is the only CIC-DUX4 line with GDSC
  pharmacology at all, GDSC2 only. Three criteria agreeing on one cell line is one cell line.
- **`L-RC-ENPP3` is one night and, by ADR-0029, an EWING claim**: all three CIC-DUX4 lines read 0.000.
- **A pattern explicitly refused in Sim 26.** Classical class-I reads 0.00–5.70 H3K4me3 while *B2M* reads
  42–89 and *HLA-E* 13–47 — which is the signature of **MHC mappability bias**. Sim 20's `K-M3`
  polymorphism control **was not re-run**, so the one comparison that confound would invalidate is not
  used, in either direction.
- **No CNV screen** for CDS1/CDS2 or the three tumours (Sim 17's *CDKN2A* lesson).
- **Trial searches used `pageSize=25` without `countTotal`**, so they establish **presence, not
  exhaustive absence** — except the `PARP AND CIC-rearranged sarcoma` query, which returned **0 rows**.
- **Grounding recognition was low on first pass and the night-1 gotcha was the cause, in my own work.**
  Newline-separated `entities.txt` makes NER read the list as running text and merge spans. Joining with
  `". "` and taking the union of three teams gave **38/38, 43/43, 24/24**. Recorded in each MANIFEST.

### ⚠ Two items that need the owner's decision — recorded, not acted on

1. **`simulation-output/supplementary-pulsed-adjunct/regimen-timing-analysis.md` is still untouched and
   still his call.** ADR-0028 defers it as the one artifact that crosses the `SCOPE.md` boundary. **Night
   9 did not touch it.** Carried forward unchanged from nights 7 and 8.
2. **`protocol-v5` remains gated on the owner and was not written.** Four nights of results now sit
   outside any protocol version.

### Next steps, in priority order

1. **Split `L-RC-ENPP3` by driver branch — the data is already on disk.** `GSE60740`'s **14 primary
   CIC-DUX4 tumours** are cached in `sims/19-*/data/` and have **never been queried for *ENPP3***. This is
   the cheapest high-value move available and it is the question ADR-0029 makes decisive.
2. **Reconcile `K-28-A0`.** The gap between night 8's and tonight's selectivity magnitudes is most likely
   in the general-sensitivity term — a **code** question, resolvable with no new data.
3. **Change the provider for `L-D1-MHCI-chromatin`'s third night.** A GEO sweep for CIC-DUX4 chromatin
   outside GSE248117 / GSE248040, or a CIC-DUX4 expression series from a different laboratory.
4. **`L-V4-FHV1`: leave GDSC.** CTRP, NCI-60, or published PDX pharmacology for melphalan / bendamustine /
   carmustine. PRISM stays blocked behind JS bot verification.
5. **A *NLRC5* perturbation in a sarcoma model.** Five datasets and two assays agree on the observation;
   not one is causal. This is the only move that promotes the row.
6. **K1, for the ninth night.** Immune-infiltrate data on the **index phenotype** does not exist. Say so;
   do not model around it.

### Open threads

- **`L-W1-K3` and `L-V34-HLAB` are the only `OWNER-READY` rows and were not re-run tonight.** Read their
  mandatory cautions in the night-5 and night-6 register sections before either is quoted anywhere.
- **Five badly-specified thresholds in five nights**, tonight's a new variety: a threshold **uncalibrated
  against its own anchor** (`K-27-D1`). The anchor was computed first exactly as pre-registered, then the
  cut was fixed without reference to it.
- **Fourth recurrence of a silent symbol/label mismatch in a control, twice in one night** (*STING1* vs
  *TMEM173*; `Sample2` vs `Sample`). The generalising fix was applied: **a criterion that cannot
  distinguish "absent" from "mislabelled" now exits rather than reporting a verdict.**

BREAKTHROUGH CANDIDATES: NONE. No row reached the multi-night high-confidence bar tonight. The nearest is `L-D1-MHCI-chromatin` (0.35 → 0.55), which is `CORROBORATED` at **2** independent nights and whose two nights are **correlated on provider**; `L-RC-ENPP3` (0.70) and `L-RC-NT5E-low` (0.85) are **night 1**; `L-RC-ENPP1` went **down** (0.60 → 0.40); `L-RC-PARP-TOP1` (0.70 → 0.72) had its adequacy gate **fail**. The two existing `OWNER-READY` rows — `L-W1-K3` (0.90 → 0.92 → 0.95 → 0.96) and `L-V34-HLAB` (0.60 → 0.85 → 0.90) — were **not re-run and are unchanged**.

---

## Night 8 — 2026-12-24

**The night began with searching, not simulating, and that is why it produced anything.** Three register
rows had been blocked for between two and six nights on sources the register itself named as **"not
searched"**. The ADR-0026 sweep took under an hour, **lifted two stalls, closed one gap as a verified
absence, and supplied the data for both of tonight's simulations**. Two sims (**24**, **25** — the latter
in three parts), **twelve new register rows**, **five kills**, **one large correction to a night-7 row**,
**no promotions, nothing sent to the owner.** No new ADR — the night changed no framework rule.

**Branch `AmmarArnt/nightly-research-n8`, cut fresh from `origin/main` at `c8d3968`** (PR #50, merged
2026-12-23), as night 7 did. Numbering taken from `origin/main` after `git fetch`: **sims 24 and 25**,
next free ADR **0029** (0027 and 0028 are taken; **none was written tonight**).

> **`SCOPE.md` was checked against tonight's planned lanes BEFORE the night was planned**, as ADR-0028
> and night 7's lesson 1 require. **All lanes are inside the boundary** — they are expression,
> dependency, chromatin, drug-response and normal/tumour-tissue work on a disease phenotype. No lane
> needed re-framing this time. The one artifact ADR-0028 flags as *crossing* the line,
> **`supplementary-pulsed-adjunct/regimen-timing-analysis.md`**, was **not touched**, and **it is still
> the owner's decision and still the clearest piece of unfinished business on `main`.**

### The one thing to read if you read nothing else

**"Not searched" is a to-do item, and this lane had three of them sitting for up to six nights.** Night 6
learned that *tooling* debt masquerades as evidence scarcity. **Night 8's finding is that SEARCH debt does
the same thing and is even cheaper to pay off.**

- **`L-NAD-cd38`'s stall said "not searched: any single-cell or spatial round-cell sarcoma dataset."**
  **34 GEO series exist.** One of them — **GSE277083**, 7 primary Ewing tumours with matched blood,
  6,228 author-annotated cells — answered the question the same night. **This lane now has
  immune-infiltrate data on a round-cell sarcoma at single-cell resolution for the first time.**
- **`L-V34-HLAB`'s CIC-DUX4 gap named three unsearched sources.** All three were searched, plus a
  complete enumeration of GEO. **No public repressive-mark chromatin data exists for ANY CIC-DUX4 model
  in GEO, SRA, ArrayExpress/BioStudies or ENCODE.** That gap is **not fixable by searching harder** — it
  needs data that has not been generated. **Stop carrying it as a gap with a next source.**
- **`L-NAD-feed`'s CIC-DUX4 gap:** 0 GEO series for NAMPT/FK866/daporinad in any sarcoma or CIC model,
  0 trials of the class in any sarcoma. **Still open, and the only route left is published PDX
  pharmacology in the literature — a PubMed query, not a repository one.**

**The second thing: `L-NAD-kmo` was logged on night 7 as "fusion-agnostic, unlike `L-NAD-feed`". That is
wrong, and it is the largest correction of the night.** All three CIC-DUX4 lines are ***KMO*-null**
(0.345 / 0.642 / 0.227 vs an Ewing median of **5.138**; **23/24 Ewing above floor, 0/3 CIC-DUX4**,
**complete separation**). On the D1 branch — one of the two joint-highest driver posteriors — **the node
is absent, not merely weaker.** It is the most fusion-contingent result in the NAD lane.

### Results, with their kill criteria

**Sim 24 — the CD38 question at single-cell resolution** (GSE277083, 7 primary Ewing tumours + matched
blood)

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-24-A0** | assay/label adequacy, **FIRST** | **PASSES on all three legs** — labels verified by marker detection, not trusted (*PTPRC* 71.7% immune vs 1.0% tumour; *CD3E* 69.3% in T cells; *NKX2-2* 64.7% vs 2.1%). |
| **K-24-A1** | CD38 absent from the infiltrate too → full kill | **FIRES** (paired p = 0.156, immune higher in 4/7, **14 CD38⁺ cells in 6,228**) — ⚠ **with a power disclosure, below.** |
| **K-24-A2** | tumour-intrinsic reading restored (**pre-registered reversal**) | **Does not fire** — night 7's cell-line kill **replicates in primary tissue** (0.08%, zero in 5/7 patients). |
| **K-24-B1** | ectoenzyme chain not assemblable | **As written FIRES; corrected, does NOT fire.** See below — this is the night's methodological finding. |
| **K-24-C1** | blood/tumour contrast uninformative | **FIRES** (p = 0.125, n = 4) — direction consistent: tumour T cells CD38-**lower** than the same patient's blood T cells in **4/4**. |
| **K-24-D0 / D1** | cytotoxic method control / L-W1 premise unsupported at P1 | **PASSES / does not fire** — cytotoxic lymphocytes in **7/7** tumours, **3.34%** of cells. |
| **K-24-E1** | *HLA-B* not the lowest class-I transcript in primary tumour cells | **FIRES** — *HLA-B* lowest in **2/7**, ***HLA-C* lowest in 5/7**. |

**Sim 25 — the two NAD reconciliations** (DepMap 24Q4 + GDSC 8.5 + GSE291060)

| Criterion | Pre-registered | Outcome |
|---|---|---|
| **K-25-A0 / C0** | merge adequacy, **FIRST**, both parts | **PASS, reproducing Sim 23 exactly** (ln IC50 **−6.146**; *KMO* **4.822**). |
| **K-25-A1** | the selectivity is a **general-sensitivity artefact** | **Does not fire, in both arms** — but **~40% of night 7's effect was general sensitivity** (z −1.164 → **−0.697**, p → 6.6 × 10⁻⁴; −0.923 → **−0.556**, p → **0.047**). |
| **K-25-A2** | selectivity rank (context) | **Deflationary: daporinad ranks 27/375 and 48/286**, behind talazoparib, olaparib, niraparib, irinotecan, SN-38. |
| **K-25-B1** | the NAPRT bypass misbehaves | **Does not fire** — *NAPRT* predicts **resistance** as published (+0.178 / +0.207, p = 2.7 × 10⁻⁶ / 1.2 × 10⁻⁵) **and round-cell lines are NAPRT-HIGHER while still more sensitive.** |
| **K-25-C1** | *KMO* elevation is a **pan-sarcoma** artefact | **Does not fire, emphatically** — 4.822 vs **0.084** in 104 other sarcoma lines, **0/104** above the round-cell median. |
| **K-25-D1** | the pathway has **no entry step** | **FIRES, as pre-registered** — *IDO1*, *IDO2*, *TDO2* **all at floor**; and *KYNU* (26/27) and *HAAO* (23/27) too. |
| **K-25-E1** | the axis is not functionally engaged | **"Does not fire" — and the criterion is BADLY SPECIFIED.** See the lessons. |
| **K-25-F1** | the elevation is **not load-bearing** | **FIRES** — *KMO* is not a dependency (**0/27** below −0.5, p = 0.284). |
| **K-25-G** | tryptophan→NAD de-novo third bypass | **Self-falsified in the same run** — *KYNU*/*HAAO* at floor break the route in its middle. |
| **K-25-H0** | fusion-activity adequacy, **FIRST** | **PASSES** (*NR0B1* −3.100, *NKX2-2* −2.871 vs max \|housekeeping\| 0.422; monotone across six doses). |
| **K-25-H1** | entry step not inducible | **Does not fire** (*IDO1* +0.796, p = 0.019) — ⚠ **weak: only ~2× the housekeeping drift.** |
| **K-25-H2** | ***KMO* collapses with fusion loss** | **FIRES** (rho **−0.435**, p = **5.2 × 10⁻⁴**) — **the pathway is never complete in EITHER state.** |
| **K-25-H3** | the AHR output does not follow | **Does not fire** (score rho +0.519; *AHR* itself +2.72, p = 2.0 × 10⁻¹⁴) — ⚠ **but the target set SPLITS: canonical *CYP1A1* FALLS.** |

### What moved, and by how much

| Row | Night 7 | Night 8 | Why |
|---|---|---|---|
| `L-NAD-kmo` **(a) expression** | 0.50 | **0.85** | round-cell-specific, **not** pan-sarcoma; 0/104 other-sarcoma lines above the median |
| `L-NAD-kmo` **(b) mechanism** | (0.50 implied) | **0.10**, tier `Mechanistic` → **`Theoretical`** | four independent failures; the mechanistic bridge is what broke |
| `L-NAD-feed` | 0.80 | **0.65** | survives residualisation twice, but ~40% of the effect was general sensitivity and it ranks 27th/48th |
| `L-NAD-cd38` | 0.10 | **0.05** | the reversal criterion did not fire on primary tissue — **second independent night** |
| `L-V34-NLRC5` | 0.75 | **0.78** | a fourth dataset, **but still an observation, not a causal test** |
| **New rows** | — | `L-NAD-cd38-tme` · `L-RC-ENPP1` · `L-W1-K1-bound` · `L-V34-NECTIN-TIGIT` · `L-V34-HLAB-tissue` · `L-NAD-feed-naprt-cic` · `L-NAD-kmo-state` · `L-RC-PARP-TOP1` | — |

**Two genuinely new leads came out of results nobody asked for:**

- **`L-RC-ENPP1`** — the adenosine route **is** assembled in this tumour and it is **CD38-independent**:
  *ENPP1* in **63.8%** of tumour cells, *ENTPD1* on myeloid/stromal, ***NT5E*/CD73 on CAFs (36.9%) and
  endothelium (13.2%)**. **ENPP1 hydrolyses NAD⁺ as well as ATP.** This came out of *correcting a kill
  criterion*, not from a hypothesis.
- **`L-RC-PARP-TOP1`** — an unbiased 375/286-compound scan puts **talazoparib, olaparib, niraparib,
  irinotecan and SN-38** at the top of round-cell selectivity, 2–3× above daporinad, **with no knowledge
  of SLFN11 used in the ranking**. It independently recovers Sim 14's *SLFN11*-high finding — **and
  sharpens `L-V4-FHV1`'s objection that those classes are not the alkylators, which is what this
  phenotype's clinical course responded to.**

### Honest limitations of tonight's work

- **Every tumour and every line in both sims is Ewing or EWSR1::ETS except the three CIC-DUX4 lines in
  Sim 25 §4. That is P1, and this case has NO P0 anchor.** The one CIC-DUX4 result tonight — *KMO*-null —
  points **away** from the lead transferring to D1.
- **`K-24-B1` fired because of how I wrote it, not because of the tumour.** It enumerated tumour / T /
  myeloid and the enzyme it was looking for (CD73) lives on fibroblasts and endothelium. **Both
  evaluations are kept in `sim24_verdict.json`; the criterion was not silently widened.**
- **Two badly-specified criteria tonight, and both are NEW varieties.** `K-24-A1` is a **power** failure
  — a detection-fraction test on a gene at the assay floor cannot tell absence from insensitivity, and
  the blood sensitivity anchor (CD38 **1.6–3.9%** even in blood) should have been computed before the
  criterion was fixed. `K-25-E1` is an **effect-size** failure — rho **+0.063** at p = 0.0104 across
  n = 1,673 "does not fire" and would have licensed the exact opposite of the honest reading. **Four
  badly-specified thresholds in four nights.**
- **The Part C housekeeping drift is real and is applied, not re-learned**: *GAPDH* +0.42, *ACTB* +0.39
  across the dose gradient. ***IDO1*'s +0.80 is only ~2× that**, so `K-25-H1`'s "does not fire" is weak.
  Only *CYP1B1*, *AHR*, *KYNU*, *HAAO* and *KMO* clear the drift.
- **Part C is one cell background and shares two authors with the paper it tests** (Cidre-Aranaz,
  Grünewald), and the clones are A673-derived — **A2.2 is the same clone night 5 used. The cell
  background on this axis has never left A673.** Disclosed before the run.
- **No metabolite was measured anywhere tonight** — no kynurenine, 3-HK, quinolinate, NAD⁺, NMN, NR,
  adenosine or ADPR. Transcript, gene effect and drug response only.
- **Single-cell compartment fractions carry a published confound**: `GSE200529` exists to document that
  dissociation protocol biases the sarcoma single-cell transcriptome.
- **n is small everywhere**: 7 patients, 4 paired blood/tumour pairs, **3 CIC-DUX4 lines** carrying the
  whole driver-split result on complete separation.

### Next steps, in priority order

1. **`supplementary-pulsed-adjunct/regimen-timing-analysis.md` still needs the owner's decision.**
   ADR-0028 names it as the artifact that **crosses** the `SCOPE.md` boundary and defers it explicitly.
   **Not resolved tonight, and not resolvable in a nightly run. Still the top item on the board and still
   not a research question.**
2. **Test the prediction `L-NAD-feed-naprt-cic` registered tonight.** CIC-DUX4 lines are ***NAPRT*-low**
   (0.888 / 1.251 in two of three, vs Ewing 4.991, p = 0.001), and *NAPRT* predicts NAMPT-inhibitor
   **resistance** — so CIC-DUX4 should be **more** sensitive, **yet TE441T is the least sensitive line in
   its arm.** Registered in advance so it cannot be resolved post hoc. **The sharpest cheap experiment
   left in the NAD lane.** Needs PRISM (still gated) or **published CIC-DUX4 PDX pharmacology**.
3. **`L-NAD-kmo` needs a metabolite, and no public dataset in this lane's reach supplies one.** Say that
   plainly rather than running a fourth transcript night. The live sub-question worth a cheap look:
   **KMO-high with *KYNU* at floor implies 3-hydroxykynurenine accumulation**, which is redox-active in
   its own right — a *different* hypothesis from the one that died, with its own falsifier.
4. **`L-RC-ENPP1` is the best new fusion-agnostic thread tonight opened.** First move is cheap: is
   *ENPP1* a **dependency** in round-cell lines (DepMap gene effect)? ENPP1-inhibitor status is
   **perishable and was NOT verified tonight.**
5. **`L-D1-MHCI-chromatin` has an available, unanalysed resource: GSE248117's CDS1/CDS2 CIC-DUX4 cell
   lines and its siCIC-DUX4 H3K27ac arm.** Active marks only, same series and laboratory as night 6's
   three primary tumours — **independent on sample type, correlated on provider.**
6. **`L-V34-HLAB`'s CIC-DUX4 gap is CLOSED as a verified absence.** Four repositories searched with
   recorded queries. **Stop listing next sources for it; the data does not exist.**
7. **`K1` is unresolved for the SEVENTH consecutive night.** Tonight added a **bound at P1** — cytotoxic
   lymphocytes present in 7/7 round-cell tumours — which was **pre-registered as not resolving K1**.
   It needs immune-infiltrate data on the **index phenotype**, which does not exist. **Say so; do not
   model around it.**
8. **Do not write `protocol-v5`.** ADR-0020: it is the owner's decision and still gated on them. Tonight
   adds nothing to the case either way.
9. **`sims/00-INDEX.md` was appended to tonight with a proper table header** — glance at it anyway, per
   the night-6 defect that night 7 fixed.

### Open threads

- **Blocked, with the block named** (ADR-0026): **PRISM Repurposing** behind `depmap.org`'s JS bot gate —
  **sixth night** · **EU CTIS 403** · **WHO ICTRP endpoint not found** · **CIC-DUX4 repressive-mark
  chromatin: VERIFIED ABSENT across GEO, SRA, ArrayExpress/BioStudies and ENCODE** (new tonight, and this
  one is settled rather than pending) · **CD38 at protein level in a round-cell TUMOUR** — `GSE236284` is
  CITE-seq but cell lines only (new tonight) · **published CIC-DUX4 PDX pharmacology not searched** (a
  literature query, not a repository one) · HPA's single-cell per-tissue table still 404s.
- **Perishable and re-verified live tonight (2026-12-24) — do not carry unchecked:** `NCT07107126`
  (RPT1G, oral selective NAMPT inhibitor) **RECRUITING**, ph1 AML/MDS, last update **2026-03-23**;
  `NCT02702492` and `NCT04281420` **TERMINATED** (**R5 sponsor/strategy, explicitly not R1**);
  `NCT04914845` **COMPLETED**, last update **2026-01-07**; `NCT03921879` (OT-82) **UNKNOWN**, last update
  **2020-10-22**. **ZERO NAMPT-inhibitor, NR or NMN trials in any sarcoma** (4 queries, all 0).
  **The class remains F4, not dead.** Two trivial date corrections against night 7's record are logged in
  `sims/25-*/RESULTS.md` §5 rather than silently overwritten. **No PARP, TOP1 or ENPP1 inhibitor status
  was verified tonight and none may be quoted as feasibility without live re-verification.**
- **Network egress verified at session start:** NCBI E-utilities, ClinicalTrials.gov v2,
  `api.cellxgene.cziscience.com`, **`ebi.ac.uk/biostudies/api/v1/search`**, **`encodeproject.org`**, GEO
  FTP-over-HTTPS and **`rest.ensembl.org`** → **200**. `www.ebi.ac.uk/gxa/json/experiments` → **500**.
  **NCBI returns 429 under rapid unthrottled esearch — throttle your loops.** Grounding runnable
  (`--check` exit 0); **71/71 and 44/45 entities recognised** (the one miss, `QPRT`, is recognised by the
  `v4-lead` team and not by `v1-lead`).
- **Nothing has been sent to the owner.** Two rows are *eligible* and **eligibility is not a report.**

---

## Night 7 — 2026-12-23

**The whole night went to one owner-originated lead: NAD⁺ supplements.** One sim (**23**), five register
rows, **two kills**, no promotions, **nothing sent to the owner.** No new ADR — the night changed no
framework rule.

**Branch `AmmarArnt/nightly-research-n7`, cut fresh from `origin/main` at `116912b`.** Numbering taken
from `origin/main` after `git fetch`, as every night since night 3: **sim 23**, next free ADR **0029**
(0027 and 0028 are taken; **none was written tonight**).

> **Branch note.** The old lane branch `AmmarArnt/nightly-research-n6` still carries night 6's five
> pre-squash commits and is **not** an ancestor of `main` — PR #47 was squash-merged, and its content
> **is** on `main` (`sims/20`, `21`, `22` all present). Rather than reset-and-force-push as nights 4 and
> 5 did, night 7 **branched fresh from `origin/main`**, which is simpler and leaves the old branch
> harmless. **Check `git ls-tree origin/main sims/` before concluding anything is missing.**

### ⚠ READ FIRST: the scope boundary moved between nights, and it changed this night's shape

**`main` advanced past night 6 through two PRs that did not come from this lane** — **#48** "Scope the
repository to disease-level research, not individual care" and **#49** "Align the runtime surfaces with
SCOPE.md, and record the boundary as ADR-0028". **`SCOPE.md` is now normative and overrides every other
file in the repository**, this handoff included.

**The owner's new lead, as asked, was one sentence from the wrong side of boundary 1** — *"whether
supplementation would help the immune side or feed the tumour"* is framing a compound as helping /
neutral / harmful, and boundary 1 forbids that **for a person**. **It was re-framed to the disease level
before the night was planned, not after the work was written:**

| Asked | Run as |
|---|---|
| "would it feed the tumour?" | is **NAD⁺ biosynthesis a dependency or a selective vulnerability** in this tumour family? |
| "would it help the immune side?" | what does published pharmacology say about **NAD⁺ and effector persistence**, and is the **CD38–NAD⁺ axis tumour-intrinsic** here? |
| "does it touch L-W1?" | does **NAD⁺ status add or remove discrimination** in the AND-gate frame nights 3–6 built? |

**All three are squarely in scope and none is advice.** The re-framing cost nothing and produced a better
question. **Every future night must check its planned lanes against `SCOPE.md` before running them** —
this is now a standing step, and ADR-0028 makes it an obligation for any new agent file, skill, prompt or
schema too.

**Lanes checked against the boundary and parked:** none of the register's open moves falls outside it —
they are all chromatin, expression, dependency and normal-tissue work. The one artifact ADR-0028 itself
flags as crossing the line, **`supplementary-pulsed-adjunct/regimen-timing-analysis.md`** (it lands on a
concrete washout interval before a next ifosfamide cycle), was **not touched tonight**: ADR-0028 says
that tree "needs its own decision" and that preserve-not-rewrite may be the wrong convention for it.
**That decision is the owner's and it is the clearest piece of unfinished business on `main`.**

### The one thing to read if you read nothing else

**The owner's question has two halves and they point in opposite directions. The night does not
adjudicate between them, and that is the finding rather than a failure to reach one.**

- **Tumour half — and it is the unfavourable one.** Round-cell lines are **selectively, dramatically
  sensitive to NAMPT inhibition**: daporinad (FK866/APO866) median IC50 **2.14 nM vs 70.8 nM** pan-cancer
  in GDSC1 (**p = 6.6 × 10⁻⁶**, AUC 0.076 vs 0.520, **all 21 lines below the pan median**) and **2.63 nM
  vs 20.1 nM** in GDSC2 (**p = 5.5 × 10⁻⁵**), **two independently screened arms**, with the **adequacy
  gate passed FIRST in both** (ln(IC50) spread at the **100th percentile of all 542 screened drugs** —
  the exact opposite of Sim 14's alkylator failure). NAD⁺ salvage is load-bearing for these cells, and
  the direction of travel the field has chosen in this lineage is to **lower** tumour NAD⁺.
- **Immune half — real elsewhere, untested here.** **CD38 is absent from the tumour cell** (median 0.084
  log₂(TPM+1), **26/27 lines at floor**), so the NAD-consuming brake sits on immune cells. Published
  preclinical work genuinely supports NAD⁺ as a substrate for effector persistence and memory
  differentiation (**PMID 29129787**, **42231576**, **42962052**) — **all of it P3/P4, none of it in a
  sarcoma.**
- **Nothing measures the net effect of raising NAD⁺ in both compartments at once in this disease, and
  no NAD⁺ precursor has ever been trialled in any sarcoma.** That is the honest headline.

**The second thing:** the L-W1 sub-question resolved **cleanly, negatively, and on a direction written
down before the run**. **K-D1 fired in the worse-than-neutral sense** — the normal cell types the silence
rule already over-flags are **NAD-LOWER**, not higher, at every cut, so an NAD/quiescence term would
**select FOR** the 53 neural types rather than excluding them. **The L-W1 specificity problem gets
harder, not easier.**

### Results, with their kill criteria

| Part | Pre-registered criterion | Outcome |
|---|---|---|
| A | **K-A1 adequacy, evaluated FIRST** | **PASSES** — *NAMPT* pan-cancer mean gene effect −0.4357. |
| A | **K-A2 lineage specificity** | **Does not fire — by 0.0024, and that is not a result.** Δ −0.1024 against a \|Δ\| < 0.10 bar, **p = 0.295**, 8/27 lines below −0.5. **Honest reading: CRISPR dependency is NOT lineage-selective.** |
| A | **K-A3 Preiss–Handler escape** | **FIRES.** *NAPRT* 59.7th pan-cancer percentile, **0/27 at floor**. The nicotinic-acid bypass is intact. |
| B | **K-B0 assay adequacy, evaluated FIRST** | **PASSES in both arms** (26.3% / 20.9% never reach IC50; sd at the 100th percentile). |
| B | **K-B1 no selective sensitivity** | **Does not fire, twice, independently.** |
| C | **K-C0 immune control** | **FAILS in both tumour cohorts** — *CD3E* and *CD8A* below the array 10th-percentile floor. |
| C | **K-C1 tumour-intrinsic CD38** | **NOT TESTABLE in the tumour cohorts** (both excluded); **the cell-line half kills the tumour-intrinsic reading on its own.** |
| D | **K-D0 method control** | **PASSES** — after a disclosed bug, below. |
| D | **K-D1 NAD adds no discrimination** | **FIRES, in the pre-registered worse direction.** |

### Honest limitations of tonight's work

- **The night re-learned three of this project's own written-down failure modes, and the written-down
  fixes are what caught two of them.** (1) The **Sim 14 branch-order rule** stopped `L-NAD-cd38` being
  published as a false negative — **in the first pass, before the rule was wired in, K-C1 "FIRED" on an
  array that cannot see T cells at all.** (2) The **Sim 15 NaN-in-a-control bug recurred verbatim**: Part
  D matched `klass` against `["neural","CNS"]` while Sim 22's classifier emits `"CNS/neural"`, so the
  neural subset was empty, its median NaN, and **K-D0 reported NOT TESTABLE for a string mismatch**. (3)
  The **ADR-0027 unbounded-Census trap** was hit one night after Sim 22 wrote it down — the first Part D
  asked Census for every matching cell and did not return. **Reading the previous night's limitations
  section is cheaper than re-deriving it.**
- **Two badly-specified thresholds in three nights.** K-A2 missed its effect-size bar by **0.0024** on a
  quantity with p = 0.295. Night 5 made the same class of error on `K3-pr-C`. **A criterion written as a
  conjunction of a p-value and an arbitrary effect-size cut can fail for arithmetic rather than biology.
  Write the single test.**
- **Part D carries a large depth confound and it is stated rather than buried.** Housekeeping falls in
  the flagged types too (*ACTB* −0.622, p = 7.8 × 10⁻¹¹). **Only *NAMPT* falls by more than housekeeping**
  (−0.852) while *GAPDH* rises; ***NAPRT*, *NMRK1* and *NADK* fall by LESS than *ACTB* and are not
  separable from it.** The verdict's direction survives; its magnitude does not.
- **`L-NAD-feed` is in the wrong driver branch.** **36 of 37** GDSC round-cell lines are Ewing, the
  mechanism is **EWS-FLI1-contingent** by its own source's knockdown experiment, and **the one CIC-DUX4
  line is the least sensitive in its arm.** The same P1-without-a-P0-anchor limitation `L-V34-HLAB`
  carries.
- **Nothing in Sim 23 measured NAD⁺.** Transcript, gene effect and drug response only — no NAD⁺, NMN, NR
  or nicotinamide concentration in any compartment.
- **Sim 23's two halves disagree** (pharmacology selective, CRISPR not) and the reconciliations were
  **not tested**.

### Next steps, in priority order

1. **`supplementary-pulsed-adjunct/regimen-timing-analysis.md` needs the owner's decision.** ADR-0028
   names it as the artifact that **crosses** the `SCOPE.md` boundary rather than merely being out of
   date, and explicitly defers it. **Do not resolve it unilaterally in a nightly run** — but do not let
   it keep rolling forward unmentioned either. **This is the top item on the board and it is not a
   research question.**
2. **`L-NAD-feed` needs a CIC-DUX4 model.** PRISM Repurposing is still behind `depmap.org`'s JS bot gate
   (the same block as `L-V4-FHV1`, now **four** nights old). The unsearched alternatives are a **GEO/SRA
   sweep for NAMPT-inhibitor response in CIC-rearranged models** and published CIC-DUX4 PDX pharmacology.
3. **`L-NAD-cd38`'s microenvironmental half is untested, not refuted**, and bulk arrays structurally
   cannot answer it. It needs **single-cell or spatial data on a round-cell sarcoma**; the register row
   names exactly which sources were and were not searched.
4. **`L-NAD-kmo` is the best fusion-agnostic thread opened tonight** and it needs a **functional**
   readout — kynurenine, an AHR target signature, or NK co-culture — plus a check that the elevation is
   round-cell rather than pan-sarcoma.
5. **`L-V34-HLAB`'s CIC-DUX4 gap is unchanged from night 6.** GSE248040 is a **verified** dead end; the
   next unsearched sources are **SRA raw reads for its BioProject**, ArrayExpress/BioStudies and ENCODE.
6. **`K1` is still unresolved and still gates the whole L-W1 frame** — **fifth** consecutive night of
   recording it. Needs immune-infiltrate data on *this* tumour, which does not exist. **Say so; do not
   model around it.**
7. **The protocol-v5 question remains the owner's** (ADR-0020, unchanged). Tonight adds nothing to the
   case either way — it is a single owner-originated lead, mostly negative. **Do not write it unprompted.**
8. **`sims/00-INDEX.md` had a formatting defect from night 6 and it is fixed here** — sims 20–22's rows
   had been appended into a bullet list with **no table header**. Worth a glance after any night that
   appends to that file.

### Open threads

- **Blocked, with the block named** (ADR-0026 discipline): **PRISM Repurposing** behind `depmap.org`'s JS
  bot gate · **EU CTIS 403** · **WHO ICTRP endpoint not found** · **`GSE248040` verified to contain no
  H3K27me3 track** (retired as a resource, night 6) · **no single-cell round-cell sarcoma dataset
  searched for yet** (new tonight) · HPA's single-cell per-tissue table still 404s.
- **Perishable and re-verified tonight — do not carry unchecked:** the **NAMPT-inhibitor class is F4, not
  dead** — `NCT07107126` (**RPT1G**, selective NAMPT inhibitor, oral) is **RECRUITING**, phase 1, AML,
  last update 2026-03-25. `NCT02702492` (KPT-9274 + niacin ER ± nivolumab) and `NCT04281420` (ATG-019 ±
  niacin ER) are both **TERMINATED for sponsor/strategy reasons — R5, explicitly not R1**; `NCT04914845`
  **COMPLETED**; `NCT03921879` (OT-82) is **UNKNOWN with a 2020-10-23 last update**. **No NAMPT-inhibitor
  trial and no NR/NMN trial exists in any sarcoma.**
- **Network egress verified at session start:** NCBI E-utilities, ClinicalTrials.gov v2, UniProt,
  HuggingFace, GEO FTP-over-HTTPS **and** `acc.cgi`, `api.cellxgene.cziscience.com`, Protein Atlas,
  openFDA → **200**. **`ndownloader.figshare.com` root 404** (the root, not a file path).
  **`www.ebi.ac.uk/gxa/json/experiments` 403.** NCBI returns **429** under rapid unthrottled esearch —
  rate-limit your own loops. Grounding runnable (`--check` exit 0).
- **Nothing has been sent to the owner.** Two rows are *eligible*; **eligibility is not a report.**

---

## Night 6 — 2026-12-22 (section written on night 7; night 6 landed without one)

**Night 6 shipped as [PR #47](https://github.com/AmmarArnt/sarcoma/pull/47) and was merged, but it never
wrote a handoff section** — the state it left is recorded only in `simulation-output/leads-register.md`
(night-6 status section) and `findings-ranking.md` group **H**. **Read those two for the detail.** The
summary, reconstructed from them so the chain of nights is not broken:

- **The night began with tooling**, because the register had named tooling — not evidence — as the block
  on two rows for three consecutive nights. `pyBigWig` and `cellxgene-census` were installed; **one of
  them moved `L-V34-HLAB` from one cell line to eighteen the same night.**
- **Sims 20, 21, 22.** `L-V34-HLAB` → **`OWNER-READY`** (0.90, 18 Ewing lines, GSE176400 read by remote
  bigWig range request). `L-W1-K3` → **fourth night on a third provider** (CZI Census), **0.96**, and
  **caution 3 on its promotion is DISCHARGED**. `L-V34-NLRC5-sep` **KILLED on a pre-registered direction
  that turned out wrong**, while the parent `L-V34-NLRC5` node got **stronger** (0.55 → 0.75).
- **Two of night 5's own mechanism claims fell:** *HLA-B* is **bivalent, not silenced**, and the
  peptide-loading machinery **does** carry H3K27me3 — **night 5 had read both off binary peak calls that
  missed six-fold continuous enrichment.**
- **ADR-0027** (remote-range data access and provenance when no file is downloaded) and **Lane B
  Addendum E**, which **downgraded M7 regional hyperthermia** to setting-dependent.
- **`GSE248040` retired as a blocker via a verified absence**, and the night-5 `L-W1-K3-notgate` kill
  **partially reversed** on its *CD47* half.

---

## Night 5 — 2026-12-21

**No new input** — archive.org returned nothing mentioning sarcoma in the last 24 hours. Network egress
re-verified at session start: NCBI E-utilities, ClinicalTrials.gov v2, UniProt, HuggingFace, GEO (FTP-over-
HTTPS **and** `acc.cgi`), Ensembl, ENCODE, Protein Atlas, openFDA, figshare, `cog.sanger.ac.uk` → **200**;
**`api.cellxgene.cziscience.com` read-timed-out at session start but answered 200 later the same night**;
**EU CTIS 403**; WHO ICTRP root 200 but its API path **404**. Grounding runnable (`--check` exit 0).

**Numbering taken from `origin/main` after `git fetch`** (the night-3 lesson, now applied without incident):
sims **17 / 18 / 19**, ADR **0026** — and unlike night 4, **one was written**. The lane branch was
byte-identical to `main` after PR #45's squash-merge (`git diff origin/main HEAD` empty, checked **before**
force-pushing), so it was reset onto `origin/main` and force-pushed with `--force-with-lease`.

**Ten commits on `AmmarArnt/nightly-research`, PR opened against `main`, NOT merged by me.** The owner's
2026-12-20 instruction to the coordinator is that my PRs may be merged automatically after review — **I
still do not merge my own work.**

### The one thing to read if you read nothing else

**The register has its first `OWNER-READY` row, and it is a negative result.** `L-W1-K3` — *an AND-gate is
necessary; MHC-I silence alone is not safe* — cleared the three-night gate: GTEx bulk tissue (n3) → HPA
single-cell transcript (n4) → **HPA immunohistochemistry at protein level and cell-type-within-tissue
resolution (n5)**, 0.90 → 0.92 → **0.95**, same direction, method control passing each night. At protein
level silence alone flags **17/50 = 34%** of normal cell-type pairs — *more* than either transcript night —
and 21–44% across all nine sweep settings.

**Three cautions are mandatory (ADR-0026) and must travel with it:** it is a **design constraint, not a
therapeutic lead and nothing to act on**; **K1 still gates the whole L-W1 frame** (third night running);
and **nights 4 and 5 share HPA as provider** — independent on assay, correlated on source. **I have not
sent it to the owner.** Promotion makes a row eligible; the owner decides.

**The second thing:** night 4 was wrong that BCOR::CCNB3 expression data does not exist. **GSE34800 — ten
fusion-annotated primary tumours — has been public since 2012.** Night 4 searched genotype matrices and not
GEO. That produced ADR-0026's first rule and, on the data itself, a kill.

### What was done

1. **Sim 17 — `L-V34-HLAB` night 2** (`sims/17-hlab-ezh2i-perturbation/`), the night's main simulation and
   the move the register named: *a different data layer, not a second cell-line ChIP track.*
2. **Sim 18 — `L-W1-K3` night 3 at protein level** (`sims/18-lw1-k3-protein-notgates/`), on two of the
   three axes the register listed, plus the NOT-gates.
3. **Sim 19 — the BCOR::CCNB3 stall lifted** (`sims/19-bcor-ccnb3-shh-premise/`).
4. **Lane B Addendum D** — five of the nine remaining lanes closed; **four still open**; the file stays
   `PARTIAL`.
5. **Registers maintained in the same changes**: `leads-register.md` (10 rows + night-5 section),
   `findings-ranking.md` (group **G**, 16 rows), `sims/00-INDEX.md`.
6. **The CD44-high persister bias is now annotated CENTRALLY** at the top of `findings-ranking.md`
   (night-4 next-step 5, closed) — naming which row families it applies to and which it does not.
7. **ADR-0026** + propagation into `CLAUDE.md` §0, the register's usage section, and the README.

### Results, with their kill criteria

| Sim | Pre-registered criterion | Outcome |
|---|---|---|
| 17 | **K-H2 drug-action control** (evaluated **first**) | **PASSES** — 8/14 canonical PRC2 targets up > 0.5 log2 in both lines, housekeeping flat. So K-H1 was *evaluable*. |
| 17 | **K-H1 allele-selectivity** | **Does not fire.** Tazemetostat raises *HLA-B* **+1.15 (RDES, p = 4.1 × 10⁻⁴)** / **+3.54 (SKES1, p = 0.029)** vs *HLA-A* +0.16 / +0.47 (both ns). |
| 17 | **K-H3 / K-H4 orthogonal assay + locus artefact** | **Neither fires.** Independent-lab CUT&RUN: *HLA-B* H3K27me3 **0.672**, *HLA-A* **0.000**, *HLA-C* 0.086; *HOXA9* 1.000, *ACTB*/*GAPDH*/*B2M* 0.000. |
| 17 | **K-H5 pharmacological specificity** | **Does not fire, partially wounds** — entinostat alone gives +0.37 / +0.83 vs tazemetostat's +1.15 / +3.54. |
| 18 | **METHOD CONTROL** | **Passes**, and **excludes *ULBP2*** for zero dynamic range (`Not detected` 76/76). |
| 18 | **K3-pr-B necessity kill** | **Does not fire** — 34% silence-flagged at protein level, 21–44% across the sweep. |
| 18 | **K3-pr-C sufficiency re-test** | **Kill stands, on a new basis.** The two night-4 types don't replicate; **neurons are attacked at every non-empty setting**. |
| 18 | **K3-pr-D NOT-gates** | **FIRES — and it was predicted on night 4.** HLA-E 0/1, CD47 0/1. |
| 19 | **K-BC1 entity control** | **PASSES decisively** — *CCNB3* +9.78, *NKX2-2* −9.25, both complete separation. |
| 19 | **K-BC2 premise kill** | **Does not fire as written** — *PTCH1* +3.65, *GLI2* +3.16, *GLI3* +3.51. Which is why Part C exists. |
| 19 | **Part C — the competing explanation** | **Wins.** 8/24 non-hedgehog Polycomb targets rise just as hard, effect sizes indistinguishable (**p = 0.60**); *GLI1* ns; **ligands and *SMO* flat**. Vismodegib acts at SMO. **STALLED → KILLED.** |

### Honest limitations of tonight's work

- **Sim 17 is the first night in this lane where NO pre-registered criterion fired on the main lead.** That
  is exactly when a write-up overstates, so its red-team section is its longest, and **`L-V34-HLAB-spec`
  was opened and immediately killed** rather than letting the narrow framing stand. The effect is
  **module-wide, not allele-specific**: *TAP1*/*TAP2*/*PSMB8/9*/*NLRC5* rise as much while carrying **no
  H3K27me3**, so that arm is **indirect**.
- **Two of tonight's sims disagree**, and it is recorded in the same change as both: Sim 17 finds *HLA-B*
  the lowest class-I transcript in cell lines; **Sim 19 finds *HLA-C* lowest in 8/14 CIC-DUX4 and 5/10
  BCOR-CCNB3 *primary tumours***. **Primary-tumour data wins**; that sub-claim drops 0.35 → **0.20**.
  Sim 17's chromatin and perturbation results survive it.
- **Baseline headroom explains much of Sim 17's RDES half** — panel slope −0.145 (r = −0.57), *HLA-B*
  residual only **z = +0.95** there vs +2.54 in SKES1. **SKES1 carries that result.**
- **Sim 17 Part B is A673 again.** Independent on assay, lab and peak caller — **not on the cell line.**
- **My own K3-pr-C threshold was badly specified** (1/50 = 2.00% against a 1/54 = 1.9% bar; different
  denominators, both "one cell type"). Recorded rather than rounded into compliance.
- **Sim 19 applies no multiple-testing correction** across ~64 tests, and with n = 10 vs 4 **p = 0.0020 is
  the floor** — every "p = 0.0020" means complete separation, not a precise probability.
- **A deletion can masquerade as an unmarked locus**: *CDKN2A* reads zero for all three marks in A673
  because it is **deleted** there, so Sim 17's chromatin classes are only as good as that line's
  copy-number state, which was not screened.
- **Everything in Sim 17 is transcript; everything in Sim 18 is ordinal IHC.** Neither measures
  peptide–MHC at the surface.

### Next steps, in priority order

1. **Install a bigWig reader (`pyBigWig` or `deeptools`). This is the single highest-value action open to
   the lane.** `GSE176400` holds **18 Ewing cell lines with histone marks** and is bigWig-only; it is the
   only resource that would give `L-V34-HLAB` a cell line other than A673 — the one axis that has not moved
   across two nights. Four other Ewing chromatin series are blocked for the same reason.
2. **Knock *NLRC5* down in silico and test whether the *TAP1*/*PSMB9* arm collapses while *HLA-B* does
   not.** `L-V34-NLRC5` is the night's clearest new candidate: it moved in **both** of tonight's
   perturbations (tazemetostat in Ewing, CIC-DUX4 shRNA in IB120), it is the most suppressed presentation
   node in both cohorts, and **nothing in the repo has examined it.**
3. **`L-V34-HLAB-fn` needs a CIC-DUX4 line or a primary-tumour EZH2i series.** Both of tonight's lines are
   EWSR1::FLI1 (**P1**; this case has **no P0 anchor**). **`GSE248040` is still unmined** and is named in
   `sims/00-INDEX.md` as the CIC-DUX4 ChIP-seq resource.
4. **A fourth night on `L-W1-K3` must use a NON-HPA source** — CZI CELLxGENE Census answered 200 late in
   the session, but `cellxgene-census` is not installed. This is the only move that breaks the provider
   correlation.
5. **`L-D1-MHCI` needs one more independent cohort** — ideally protein or methylation rather than array
   transcript — and it promotes. Two datasets already agree.
6. **`K1` is still unresolved and still gates the whole L-W1 frame.** Third night of saying so. It needs
   immune-infiltrate data on *this* tumour, which does not exist. **Say so; do not model around it.**
7. **The protocol-v5 question remains the owner's** (ADR-0020, unchanged). Tonight **strengthens** the case
   — Lane B is now five lanes further on, the EZH2 node has a clinical-stage class behind it, and the
   catalog's BCOR/SHH node is resolved — but **do not write it unprompted.**
8. **Four Lane-B lanes are still unchecked**: host-biology, mRNA, **M7 regional hyperthermia** (which has a
   positive phase-3 STS RCT and has never been re-verified), and the condensate frontier.

### Open threads

- **Blocked, with the block named** (ADR-0026 discipline): **bigWig reader** (five Ewing chromatin series) ·
  **PRISM Repurposing** behind `depmap.org`'s JS bot gate (`L-V4-FHV1`) · **EU CTIS 403** · **WHO ICTRP
  endpoint not found — a tooling failure, probably fixable, not an unavailability** · **`cellxgene-census`
  not installed** · **`GSE248040` unmined** · HPA's single-cell **per-tissue** table still 404s (the file
  cached in `sims/15-.../data/` is verified **not a valid zip**).
- **Perishable and re-verified tonight — do not carry unchecked:** `zeprumetostat` is an **approved**
  (China, conditional, Aug 2025, r/r PTCL) oral **EZH2 inhibitor** (PMID 41410728), so the **class is
  F5 → F3** while **tazemetostat the molecule stays F5-global**; tazemetostat's discontinuation reason is
  **combination-specific and NOT target invalidation**; `NCT06414434` (BTX-A51, CIC-rearranged) is now
  **`ACTIVE_NOT_RECRUITING`**; the **MCL1 class has largely collapsed** (BRD-810 has **no registered study
  at all**).
- **Nothing has been sent to the owner.** One row is *eligible*; eligibility is not a report.

---

## Night 4 — 2026-12-20

**No new input** — the archive.org scan for the last 24 hours found nothing worth keeping. Network egress
re-verified at session start (NCBI E-utilities, ClinicalTrials.gov v2, UniProt, HuggingFace, GEO,
api.fda.gov, accessdata.fda.gov, Ensembl, ENCODE, cog.sanger.ac.uk, ndownloader.figshare.com → HTTP 200;
`depmap.org/portal/api/*` serves a bot-verification interstitial, `api.datacommons.org` 401).
Grounding runnable: `scripts/openmed_ner.py --check` → all nine model weights cached, exit 0.

**Numbering taken from `origin/main`, not from this branch** (the night-3 lesson after PR #43):
sims **14 / 15 / 16**, next free ADR **0026 — and none was written**, because nothing this night changed
the framework. Three new sims, eight new register rows, one perishable status re-verified, one refresh lane
closed, and the superseded driver posterior finally removed from the files the agents actually read.
**Branch `AmmarArnt/nightly-research`, 8 commits, [PR #45](https://github.com/AmmarArnt/sarcoma/pull/45)
opened against `main`, assigned to the owner, NOT merged** — the agent owns it until the owner says it is
ready.

> **Branch note for the next night.** PR #44 was squash-merged, so the remote lane branch still carried its
> 15 pre-merge commits while being **byte-identical to `main`** (`git diff origin/main
> origin/AmmarArnt/nightly-research` was empty). The lane branch was therefore reset onto `origin/main` and
> force-pushed with `--force-with-lease`; no content was lost and PR #44 keeps its own history on GitHub.
> Expect to do the same after #45 merges — and check the diff is empty **before** force-pushing, never after.

### What was done

1. **Sim 14 — EZH2/PRC2 → SLFN11 chromatin axis** (`sims/14-ezh2-slfn11-chromatin-axis/`), the night's main
   simulation. Four kill criteria pre-registered in the script docstring before first execution.
   DepMap 24Q4 + GDSC 8.5 + ENCODE replicated peaks + Ensembl.
2. **Sim 15 — single-cell re-run of the L-W1 K3 test** (`sims/15-lw1-k3-singlecell/`), HPA single-cell
   consensus, scoring rule copied **unchanged** from Sim 12 so only the data layer differs.
3. **Sim 16 — separating BCOR from the PTCH1 confound** (`sims/16-bcor-ptch1-shh/`), cell lines plus a
   live cBioPortal sweep of all 32 TCGA PanCancer Atlas studies (10,071 samples, zero study failures).
4. **PMID 40298239 read beyond its title** (next-step item 4) — see below.
5. **RP1 re-verified** against primary FDA sources (next-step item 6) — and the registry gotcha recorded in
   `docs/09-verification-sources.md` as a new discipline item.
6. **Lane B closed to 24/24 abstract-verified**: the twelve title-level-only items now have their abstracts
   read, as Addendum C in `simulation-output/evidence-refresh-2026-12.md`. **The file as a whole is still
   PARTIAL** (the GEO sweep, EU CTIS/WHO ICTRP, pharmacovigilance and the host-biology/mRNA/M7 lanes are
   still unchecked) — the header says so.
7. **The Sim 13 correction propagated into the operational files.** Night 3 fixed `CASE-BASELINE.md` and the
   registers but left "D4 0.386 > D1 0.264" standing in `CLAUDE.md`, the `sarcoma-contract` skill,
   `orchestrator.md` and `v3-lead.md` — i.e. in every file an agent loads at the start of a task. Fixed.
   ADRs, `protocol-v4.md`, `chemosensitivity-ddr-cellstate-layer.md` and `input-triage.md` keep the old
   numbers deliberately: dated records and Era-A artifacts are **not** retro-edited.

### The one thing to read if you read nothing else

**The night's strongest result is one nobody asked for.** Sim 14 went looking for PRC2 silencing of SLFN11
and did not find it — **K-B fired** (0 of 27 round-cell lines EZH2-dependent; EZH2 gene effect +0.010 vs
−0.088 pan-cancer; |Spearman| ≤ 0.046 over n=1,103) and K-C came back uninformative because the one
round-cell line with ENCODE chromatin, A673, is SLFN11-**high** (96.6th percentile, H3K27me3 = 0.000 over
the locus). But the same chromatin panel shows **H3K27me3 selectively over HLA-B** (promoter 0.588, body
0.652, with zero H3K4me3 and zero H3K27ac) while HLA-A and HLA-C are active, and TAP1 and ULBP1 bivalent.
That is a **V3→V4 bridge candidate with a positive method control in the same file** (CDKN2A's zero peaks
reproduce the known deletion) — `L-V34-HLAB`, one night, confidence 0.55, **EXPLORING**.

The second thing: **Sim 15 killed the AND-gate sufficiency claim** rather than rescuing it. Moving from bulk
GTEx to single cells **multiplied the false-positive share 2.79×** (1/54 = 1.9% → 8/155 = 5.2%, monotone
across the sweep), and the survivors are not obscure — **cardiomyocytes** and **esophageal basal cells**
clear the gate. `L-W1-K3-suff` 0.25 → **0.10, KILLED**. The necessity half went the other way: the gate
rescues neurons 8/8, hepatocytes 1/1, memory lymphocytes 6/6, so `L-W1-K3` 0.90 → **0.92** and becomes the
register's **first `CORROBORATED` row** (two nights, independent on data *and* direction).

### Results, with their kill criteria

| Sim | Pre-registered criterion | Outcome |
|---|---|---|
| 14 | **K-A substrate** | Does **not** fire, but splits on the driver: Ewing median SLFN11 6.51 (97.7th pct, above SCLC's 65.7) vs three CIC-DUX4 lines at 0.275 / 0.903 / 0.029. SLFN11 KO gives round-cell lines a *fitness gain* (+0.170 vs −0.024, p=6.8e-10). |
| 14 | **K-B dependency** | **FIRES.** PRC2 is not a dependency in this lineage and SLFN11 has no PRC2 relationship. The EZH2i→SLFN11 line is **wounded**, not merely unsupported. |
| 14 | **K-C chromatin** | **Uninformative by construction** — the only available round-cell line is SLFN11-high. Says nothing either way; the unanticipated HLA-B finding came out of the same panel. |
| 14 | **K-D alkylator (FH-V.1)** | **NOT TESTABLE.** TOP1 5/5 and PARP 9/9 replicate (topotecan ρ=−0.511, q=1e-35), but 97–100% of lines never reach IC50 for any alkylator and cyclophosphamide — a prodrug inert in vitro — returns q=1.7e-4 with an **opposite-signed** AUC correlation. Reported as inadequate assay, not as a negative. |
| 15 | **K3-sc-A / K3-sc-B** | **K3-sc-B fires on both halves** (above). Method control passes: neural presentation 8.9 vs cohort 22.6, immune 65.9, progenitor proliferation 99.1 vs 3.3. |
| 16 | **K-BP + control gate** | **NOT ADVANCEABLE IN SILICO.** The control gate never opened: vismodegib IC50 is above the top dose in 99–100% of lines and GLI1 sits at 0.71–1.04 log2(TPM+1) in all four genotype groups. Tumours: PTCH1-mutant Δ **−0.066**, p=0.88, Cliff's δ −0.046, per-study direction scattered. |

**Sim 16's real finding is a correction to night 3's own next-step list.** Item 3 called the separating
falsifier "tractable in silico." It is **cheap but not decisive**: BCOR/PTCH1 co-mutation counts track
hypermutation (UCEC 245, STAD 77, SKCM 75, COADREAD 66), every SHH-driven entity in cBioPortal is
mutations-only with no mRNA profile, and the genotype matrix is damaging-SNVs — so a ***BCOR::CCNB3* fusion
is not represented in it at all**. FH-BCOR.2 is **STALLED on data availability, not refuted.**

**PMID 40298239** (21 CIC::DUX4 · 18 BCOR::CCNB3 · 148 Ewing, single centre) — read in full. Histopathologic
regression response was **"similar among all three groups"**, which is the opposite of what next-step item 4
hoped for: chemo response carries **little likelihood ratio between D1 and D4**, so it cannot sharpen
`P(S_hi|D)`. DUX4 IHC was positive in 100% of CIC::DUX4 cases. One finding cuts against night 3's framing:
BCOR::CCNB3 regression was **30% on the Ewing regimen vs 70% on non-Ewing regimens** (n ≤ 18 — hypothesis,
not evidence).

**RP1 / vusolimogene oderparepvec** — now verified from two primary sources, not second-hand: openFDA SPL
gives **BLA 125827**, Replimune, intratumoral, label effective 20260817, accelerated approval, melanoma +
nivolumab; FDA CBER's product page gives approval **2026-08-06**. Both `api.fda.gov/drug/drugsfda` and
Drugs@FDA return **NOT_FOUND** for ApplNo 125827 — **Drugs@FDA does not contain CBER biologics**, which is
now `docs/09` discipline item 4. The feasibility row is updated; the virotherapy layer gets a *dated
correction block* (the body is not retro-edited) retiring the "rejected twice" framing and recording that
RP1 is ΔICP34.5/ΔICP47.

### Materially new from Lane B

- **PMID 42600063** — CIC-rearranged **PDX**: 63% regression to ecubectedin, 24% to PM54. **n=1 model,
  16-day endpoint, and the authors themselves call the activity "modest."**
- **PMID 43161291** — low EWSR1::ETS → kynurenine → impaired NK cytotoxicity; AHR inhibition restores NK
  killing and cuts metastatic competence. **Fusion-agnostic** and orthogonal to the L-W1 problem.
- **PMID 41973074** — IL1RAP ADCs. The fusion *induces* the target, so this is fusion-contingent — but
  IL1RAP IHC is a cheap conditional test.
- **PMID 42925917** — ferroptosis vulnerability maps to the **CD44-high** state while the cell lines are
  CD99-high. **This is a standing bias against the persister compartment in every DepMap-based conclusion in
  this repo, Sim 14 included.** Note it whenever a DepMap dependency is quoted.

### Honest limitations of tonight's work

- **Two decision-logic bugs were caught by inspection, not by the data**, and both are disclosed in the
  RESULTS files: Sim 14's K-D branch order originally let statistical significance outrank assay adequacy
  (it would have reported the alkylator axis as *confirmed*), and Sim 15's method control falsely read
  FAILED because `np.median` propagated NaN from cell types whose proliferation genes all read zero. The
  Sim 15 fix changed **no K3 number**. A kill criterion whose branch order is wrong is worse than none.
- **DepMap 24Q4 is the newest release on the public figshare API**; `Chronos parameters (Public 26Q3)` proves
  newer data exists but only behind figshare+. The `Model.csv` / `CRISPRGeneEffect.csv` sha256 reproduce
  Sim 02's manifest exactly — an independent provenance cross-check.
- **HPA's per-tissue single-cell tables 404** (they serve HTML). Sim 15 therefore pools cell types across
  organs, so its false-positive share is a **lower bound** — the honest direction, given the result.
- **CD99 shows zero ENCODE peaks despite 99.9th-percentile expression** — a PAR1 mapping/blacklist artefact.
  Every PAR-region negative in Sim 14 is uninterpretable, CD99 above all.

### Next steps, in priority order

1. **`L-V34-HLAB` needs a second independent night** — and it is the most promising thing on the board.
   The independence axes point at a **different data layer**: primary-tumour H3K27me3 or an EZH2i-treatment
   expression series showing HLA-B rising, rather than a second cell-line ChIP track. One line, one night is
   not a finding.
2. **K1 is still unresolved and still gates the whole L-W1 frame** (unchanged from night 3). Needs immune
   infiltrate data on this tumour, which does not exist. Say so rather than modelling around it.
3. **Re-run Sim 14's part D on a dataset with alkylator dynamic range** (patient-derived or PRISM), or
   accept FH-V.1 as untestable in public cell-line pharmacology and say so in the catalog. Note that
   `depmap.org/portal/api/*` is bot-gated, so PRISM Repurposing was **not** obtainable this night.
4. **FH-BCOR.2 is STALLED, not dead.** It needs *BCOR::CCNB3*-fusion expression data, which no public
   genotype matrix in this repo's reach contains. Do not re-run Sim 16 against TCGA expecting a different
   answer — the limitation is the cohort, not the method.
5. **The CD44-high persister bias (PMID 42925917) should be annotated once, centrally**, rather than
   re-discovered per sim. It applies to every DepMap-derived dependency in `findings-ranking.md`.
6. **The protocol-v5 question remains the owner's** (unchanged, ADR-0020). Both night-1 blockers are still
   cleared and Lane B is now 24/24 abstract-verified, which strengthens the case — **but do not write it
   unprompted.**
7. **`CASE-BASELINE.md` was deliberately NOT annotated** with Sim 14's driver-contingent SLFN11 split. The
   split rests on **n=3 CIC-DUX4 lines** and the multi-night rule applies. If a second night reproduces it
   on different data, that annotation is the right next edit.

### Open threads

- **Lane B's remaining lanes** (GEO/dataset sweep, methylation-classifier literature, EU CTIS, WHO ICTRP,
  pharmacovigilance portals, MCL1/BRD-810, condensates, host-biology / mRNA / M7) are **still unchecked**.
  Part 2 is 24/24; the file is not.
- **No ADR this night.** Three sims, a re-verification and a refresh addendum are all existing lanes. The
  posterior propagation is a correction to existing rules, not a new one. Worth stating explicitly so the
  next session does not go looking for ADR-0026 — **0026 is still free.**
- **Nothing is `OWNER-READY`.** `L-W1-K3` is the register's first `CORROBORATED` row (2 nights); the ladder
  needs 3 independent nights. **Nothing may reach the owner yet.**

---

## Night 3 — 2026-12-19 (started in the morning, not at 1 AM, on the owner's instruction)

**No new input** — the archive.org scan for the last 24 hours found nothing worth keeping. **Network egress
re-verified open** at session start (NCBI E-utilities, ClinicalTrials.gov API v2, UniProt, HuggingFace,
GTEx → HTTP 200).

**One-line state:** the night-1 correctness debts are **paid**, the owner's L-W1 question is **answered and
largely negative**, and the carried-over work (BCOR, retraction watch, registers) is **done**. Six commits,
**[PR #44](https://github.com/AmmarArnt/sarcoma/pull/44) opened against `main`, assigned to the owner,
NOT merged** — the agent owns it until the owner says it is ready. **Status: `MERGEABLE` / `CLEAN`,
14 commits, re-verified 2026-12-19 after resolving a conflict with PR #43 (below).**

### ⚠ PR #43 landed on `main` mid-flight — read this before numbering anything

PR #43 ("Research-assist model layer") merged to `main` while this branch was open and **claimed both
numbers this branch had used**. Git flagged only **one** content conflict (`findings-ranking.md`) because
the other two collisions sit on distinct paths — but in this repo an ADR number and a sim number are
**identifiers**, so they had to be resolved too. All three were pure text reconciliation; **no result
changed**, and both sims were re-run after the rename and produce identical numbers.

| Collision | `main` (PR #43) owns | This branch renumbered to |
|---|---|---|
| ADR number | **ADR-0024** — research-assist model layer | **ADR-0025** — Era-B correction protocol + standing mandate |
| Sim number | **Sim 11** — `11-literature-triage-retrieval/` | **Sim 13** — `13-era-b-posterior-recalibration/` |
| `findings-ranking.md` header | rewrote the "Last updated" block | **chained** chronologically: 2026-12-19 → 2026-12-18 → 2026-08-02, rather than choosing |

**Sim 12 (L-W1) did not collide and keeps its number**, so `sims/00-INDEX.md` now lists **12 before 13**.
`docs/adr/README.md` gained the ADR-0025 row this branch had omitted. **PR #43's own references to its
Sim 11 and ADR-0024 were left untouched** — if you grep for "Sim 11" or "ADR-0024" you will still find
them, and they are correct.

**Lesson for tomorrow night: take the next ADR and sim number from `origin/main`, not from the branch.**
`git fetch origin && ls sims/ && ls docs/adr/` before creating either. This branch picked 11 and 0024 from
a stale base and cost a renumbering pass.

### What was done

| # | Work | Outcome |
|---|---|---|
| 1 | **Era-B corrections** (mandate item 2, authorized) → **Sim 13** + `era-b-correction-record-2026-12.md` | **The kill criterion fired.** The ~30% CIC figure is retracted (absent from PMC9041083), the ~53% Ewing figure is retracted (unsourced), and once the posteriors are re-derived on verified anchors **D4 no longer leads D1: 0.306 vs 0.311, overlapping CIs.** The DDR/SLFN11 cell-state read **survived unchanged** (0.937). Propagated through `CASE-BASELINE.md` §§1–5a, 7–9, Sim 10 (banner, not rewritten), `findings-ranking.md` §E, and both feasibility layers. |
| 2 | **L-W1 — the owner's "three strikes" question**, both arms, K3 first → **Sim 12** | **Arm A KILLED as natural biology** (three independent adverse literature lines). **Arm B STALLED** above the synapse timescale. **K3 did not fire at tissue resolution** and produced the night's one positive result. **Effector turnover is the only real discriminator; sparse encounters are not — which corrects the brief.** |
| 3 | **Retraction watch — first run** (unrun through nights 1–2) | 31/32 clean, **1 hit**: `PMID 42022387` points at an unrelated veterinary correction. The Ewing-OV-sensitivity claim is **retracted**; ADR-0019's caveat stands. |
| 4 | **p300/CBP catalytic-vs-bromodomain** (night-1 next-step 5) | **Resolved, and the finding was overstated.** Its own source (PMID 42229678, verified) reports catalytic HAT inhibitors in early-phase clinical study. **The v5 blocker is lifted.** |
| 5 | **BCOR-altered therapeutics** (carried over 2 nights) → `bcor-altered-therapeutics-2026-12.md` | **Its own kill criterion largely fires.** Prognostically informative (~75% 5-yr OS vs CIC's 43%), **therapeutically quiet** — no entity-specific agent; treatment *is* the Ewing protocol. One new node (BCOR→SHH→vismodegib) heavily discounted on a PTCH1 confound. |
| 6 | **Feasibility refresh** | 7 of 10 bands changed. **RP1 F4 → F2-US**, **tazemetostat F4-US → F5-global**. Three CIC-named trials the catalog did not carry, incl. **NCT06414434 (BTX-A51)**. |
| 7 | **Registers + ADR-0025** | `findings-ranking.md` §E (the ADR-0020 ledger), `sims/00-INDEX.md` rows, **`leads-register.md`'s first six real rows**, and ADR-0025 recording the Era-B correction protocol + the standing mandate. |

### The one thing to read if you read nothing else

**This was a second mostly-subtractive night, and that is two in a row.** Two numbers retracted, one claim
retracted on a wrong PMID, one headline driver posterior superseded, one owner-originated lead largely
killed — **and one finding *against* the catalog withdrawn because it was itself overstated.** The catalog
is now more trustworthy than it was on 2026-12-18, but smaller.

**The single most important correction:** `CASE-BASELINE.md` said the driver leaned D4. **It does not.**
D1 and D4 are tied at ~0.31 with overlapping CIs, and **~67% of that shift came from removing false
precision, not from new data** — see Sim 13's published 2×2 before quoting the result either way.
**Do not now report D1 as leading**; that is a coin flip.

### Next steps, in priority order

1. **Single-cell re-run of the L-W1 K3 test.** The GTEx result is **bulk** and therefore structurally
   optimistic — it cannot see an MHC-I-low sub-population inside an MHC-I-adequate tissue, which is exactly
   the owner's stem-cell-niche worry. This is the **highest-value next night's work on L-W1** and it is the
   only thing that would make the AND-gate-sufficiency confidence (currently **0.25**) move.
2. **K1 is unresolved and gates the whole L-W1 frame.** Does the watchdog engage-then-disengage at all, or
   never engage? Needs immune-infiltrate data on this tumour, which does not exist. **Say so rather than
   modelling around it.**
3. **Separate BCOR from PTCH1 on the SHH node.** BCOR-altered, **PTCH1-wild-type** lines: no SHH-target
   elevation and no SMO-inhibitor sensitivity would kill FH-BCOR.2 cheaply. Tractable in silico.
4. **Read PMID 40298239** (21 CIC::DUX4 · 18 BCOR::CCNB3 · 148 Ewing, single centre) — currently
   title-level only. It is the best candidate for sharpening the `P(S_hi|D)` parameters Sim 13 had to widen.
5. **Resolve whether BCOR::CCNB3 Cyclin D1 positivity is CCNB3 cross-reactivity.** Gates FH-BCOR.1.
6. **Re-verify the RP1 FDA approval against Drugs@FDA** before it enters any `protocol-vN.md`. Still
   second-hand.
7. **The protocol-v5 question is now the owner's to answer.** Night 1 recommended waiting on two blockers.
   **Both are cleared** — the p300/CBP conflation is resolved (and was overstated) and the `P(response|D1)`
   correction is done. A v5 scoped to the verified Part-1 statuses plus the verified literature items is
   now defensible. **Promotion stays user-gated (ADR-0020) — do not write it unprompted.**
8. **L-W1 needs a second independent night** before any part of it could ever reach the owner. The
   register's independence axes point at: a **different dataset** (single-cell rather than GTEx bulk) and a
   **different direction** (attempt to falsify the AND-gate necessity rather than reproduce it).

### Open threads

- **Lane B of the 2026-12 refresh is still PARTIAL.** Remaining unchecked: methylation-classifier
  literature, the GEO/dataset sweep, host-biology / mRNA / M7 lanes, EU CTIS and WHO ICTRP, the
  pharmacovigilance portals, MCL1/BRD-810 and condensate updates. Twelve of 25 literature items are still
  title-level only.
- **No ADR was needed for the research itself** — verification, refresh and correction are existing lanes.
  ADR-0025 was written for the *framework* changes (the correction protocol, the mandate, the two-pass
  retraction watch).

---

## Night 2 — 2026-12-19: governance only, no research run

**No new input** (archive.org scan returned 0 hits for the last 24 hours), and **the wrap-up signal arrived
before any research began**, so the night's assigned priorities — BCOR-altered sarcoma therapeutics, the
retraction watch, the registers — are **all still untouched and carried forward**. No subagents were
spawned, so none needed stopping.

What was done, and it is all governance:
- **Wrote the owner's standing mandate into the repo** so no future night has to be told again:
  `.claude/agents/orchestrator.md` (canonical, full wording, top section) and the summary block at the top
  of this file.
- **Created `simulation-output/leads-register.md`** — the per-night confidence register mandate item 4
  requires, with the independence rule (data / method / assumption / direction), the kill-criterion
  requirement, and a promotion ladder where only `OWNER-READY` may reach the owner. **Deliberately empty**:
  nights 1 and 2 ran no simulation, so backfilling it would have meant inventing confidences. It carries a
  queue of five candidate leads with a first-attack and a kill criterion each.

**The most important change for tomorrow: Tier-1 files are no longer frozen.** Last night's handoff said to
ask the owner before touching `CASE-BASELINE.md`; mandate item 2 *is* that answer. The correctness debts
below are now **authorized work, not open questions**.

## Status as of night of 2026-12-18 (night 1) — session ended on a wrap-up signal

**One-line state:** the ADR-0020 verification gate is **partly cleared** — Era B contains no fabricated
references, but four of its claims are misattributed or numerically unsupported and two numbers must be
retracted; separately, **7 of 10 perishable statuses changed since June** and two findings now cut against
the *current* catalog (RP1's approval, and a catalytic-vs-bromodomain conflation under protocol-v4's
headline p300/CBP node). **No register was updated before the session ended** — see Next steps 1–4, which
are correctness debts rather than improvements. Both lanes' artifacts are written and self-describing.

**If you read only one thing:** tonight was mostly a *subtractive* night. Nothing was promoted; several
things the catalog asserts turned out to be wrong, unsourced, or stale. That is the lane working as
designed (ADR-0020 is symmetric), but it means **the catalog is currently less trustworthy than it looks**,
and the next session's first job is repair, not new research.


### The headline for whoever reads this next

**Network egress is open in this workspace.** Verified 2026-12-18:
`eutils.ncbi.nlm.nih.gov`, `clinicaltrials.gov/api/v2`, `rest.uniprot.org`, `huggingface.co` → all **HTTP 200**.

This matters more than any single finding. The entire **Era-B evidence spine has been stuck behind the
ADR-0020 verification gate since 2026-08-02**, when PubMed/PMC/nature.com/EuropePMC/Crossref all returned
403 and every Era-B citation was stamped `[VERIFY]` (`CASE-BASELINE.md` §7). That gate blocks Era B from
entering any `protocol-vN.md`. **Tonight is the first session that can clear it.** Re-check egress at the
start of every night — it has varied between sessions — with:

```bash
/Users/ammararnautovic/code/sarcoma/.venv/bin/python -I - <<'PY'
import requests
for u in ["https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi",
          "https://clinicaltrials.gov/api/v2/studies?query.term=CIC-DUX4&pageSize=1",
          "https://rest.uniprot.org/uniprotkb/P35637.fasta",
          "https://huggingface.co/api/models?limit=1"]:
    try: print(requests.get(u,timeout=25).status_code, u)
    except Exception as e: print("ERR", u, str(e)[:80])
PY
```

### Done tonight

| # | Work | State |
|---|---|---|
| 1 | **Triaged the night's archive.org input** — histiocytic sarcoma / T-cell lymphoma case report | **Done** → `handoff/input-triage.md`. **EXCLUDED** from the evidence base (wrong entity/lineage, no DOI or PMID, diagnosis rests on CD68 alone with no molecular testing, publisher self-upload). One NOTE-ONLY methodological observation kept; changes nothing in the catalog. |
| 2 | **Sim 10 OpenMed NER grounding** — was recorded `NOT RUN` since 2026-08-02 (HuggingFace blocked) | **Done** → `sims/10-chemoresponse-cellstate/grounding.tsv` rewritten with a real run. 37/39 entities recognized. All four previously-ungrounded entities (**SLFN11, POLE, KDM5A/B, GPX4**) confirmed. `ferroptosis` and `drug-tolerant persister` returned no span — process terms outside the NER label sets, recorded honestly, no score invented. |

**A reusable gotcha found in (2), worth knowing before you run grounding again:** feeding
`entities.txt` straight to `scripts/openmed_ner.py` (one entity per line) makes the models read the list
as running text and **merge adjacent entities into one span** — e.g. a single span covering
"SLFN11 EZH2 H3K27me3 PRC2 POLE EWSR1 FLI1" at 0.926. That is not per-entity grounding. Join the entities
with `". "` instead so each gets its own span. Prior sims' `grounding.tsv` files may contain merged spans
from this same cause — **worth auditing** (see Next steps).

### Lane A — Era-B citation verification: **COMPLETE**

→ `simulation-output/era-b-citation-verification-2026-12.md` (528 lines)

**This is the most important result of the night, and it is largely a negative one.** All ten
identifiers in the Era-B spine resolved against live NCBI E-utilities — **there are no fabricated PMIDs,
PMCIDs or DOIs in Era B**, which is the thing that most needed checking. But on whether each source
actually supports the claim attributed to it: **4 YES · 4 PARTIAL · 2 NO.**

**I independently spot-checked the two headline negatives rather than taking them on trust**, and both
confirm. Via `efetch` on PMC9041083 (Connolly) full text: the strings "30%" and "33%" occur **zero**
times; "median duration of systemic treatment response of 2.1 months" is verbatim; the neoadjuvant
breakdown is evaluable in **three patients only**; and the single occurrence of "53%" is CIC **2-year
overall survival**, not an Ewing response rate. All ten PMIDs resolve with titles matching their claims
(PMID 40542203's title literally *is* claim C1).

**Verified — `[VERIFY]` stripped, now promotable:**
- **C1** POLE/repair-proficiency in CIC::DUX4 → Seligson ND et al., *npj Precis Oncol* 2025;9(1):199,
  **PMID 40542203**. Caveat: n=39 Tempus cohort, **pathway-expression** evidence, not a functional DDR assay.
- **C4** EZH2→SLFN11 chemosensitive relapse → Gardner EE et al., *Cancer Cell* 2017;31(2):286–299,
  **PMID 28196596**. Cleanest pass in the set; **the §4 dual-purpose epigenetic argument's anchor holds.**
- **C6 (GPX4 half)** → Hangauer, **PMID 29088702** — "prevents tumour relapse in mice" verbatim.
- **C3**, **C5 (HDACi half)**, **C9**, **C10 (FISH half)** — verified, re-wording required.

**Did NOT survive — stays forward-lane, must be corrected or retracted in place (ADR-0020):**
1. **C2 — "~30% of CIC patients respond well" is not in Connolly and appears to be 1-of-3 (n=3) presented
   as a population rate.** This propagates into **`CASE-BASELINE.md` §1** and **Sim 10's `P(response|D1)`**.
   The Era-B *premise* survives (C1 plus four verified survival series), but the number must go. Better
   substitutes, all verified: Antonescu 2017 (**PMID 28346326**) CIC 5-yr OS 43% vs matched Ewing 77%;
   GRACefUl (**PMID 36791667**) 3-yr OS 39.6%, n=88; Brahmi (**PMID 36537582**) median OS 18 months, n=79;
   CanSaRCC (**PMID 41554678**).
2. **C7 — wrong paper, and the Treg clause is actively refuted.** PMID 16230420 is Wang/Shu/Plautz:
   **irradiation** not chemo, mechanism is intratumoral effector proliferation not cytokine sinks, and it
   states *"intratumoral Treg cells were not detected."* The correct cytokine-sink source is **Gattinoni,
   PMID 16203864** — which itself rejects *both* the Treg mechanism and the homeostatic-proliferation
   framing ("increased function rather than increased numbers"). **FH-10.3's falsifier is now invalid**,
   and both candidate papers use irradiation, not chemotherapy — a transfer step the layer never flagged.
3. **C8 — "Ewing ~53%" is unsourced and looks like a transplanted number** (CIC 2-yr OS, per the full-text
   check above). The CIC-vs-Ewing comparator table is also **non-commensurable**: RECIST in advanced
   disease vs histologic necrosis in localized bone. Nearest real figure 45% (Aso 2024, PMID 38713225).
4. **C5 — "5-azacytidine" is not in the paper** (the real finding is **decitabine**), and the **first
   author is Tang SW, not Murai**.
5. **C6 KDM5A/B — absent from Hangauer entirely.** Correct source is Sharma, *Cell* 2010, **PMID 20371346**
   — and **KDM5A only; KDM5B remains unsourced.**

**C10 / the §5a guardrail is STRENGTHENED, not weakened** — three real sources: 14% (**PMID 28493604**),
20% (**PMID 39985394**), 26–43% pooled over 36 studies/436 cases (**PMID 39921488**). So the honest range
is **14–43%, not 14–46%**. The caller failure is real (**PMID 24950227**) but *"filter on the DUX4
repeats"* is an **unsourced mechanistic gloss — retract the mechanism, keep the phenomenon.**

**Two scope findings per-citation checking nearly missed**, both worth carrying forward:
- Every cited SLFN11→sensitivity result is on the **TOP1/PARP/platinum axis — never alkylators**, which is
  what actually worked in this patient. Became FH-V.1 in the artifact.
- The whole SLFN11 spine descends from **one laboratory (Pommier) and one comparator disease (SCLC)** — a
  source-correlation weakness that per-citation verification structurally cannot catch.

### Lane B — evidence refresh 2026-12: **PARTIAL, stopped on the wrap-up signal**

→ `simulation-output/evidence-refresh-2026-12.md` — marked **PARTIAL**, with a per-item verification
register in §0 and a **"Resume here"** pointer in §3f. **Read that register before reusing anything from
it**; items are labelled VERIFIED / NOT YET CHECKED / IN PROGRESS and the unchecked ones are gaps, not
absences of news.

**Part 1 (perishable statuses) is COMPLETE and primary-source-verified** (ClinicalTrials.gov API v2 +
FDA/EMA, access date 2026-12-18). **7 of 10 statuses CHANGED since June** — the catalog's feasibility
bands were materially stale. Two moved two bands, in opposite directions:

- **RP1 is now an approved drug.** Vusolimogene oderparepvec (Tudriqev) received FDA accelerated approval
  **2026-08-06** after two CRLs. The catalog's "twice-rejected FDA path" is **obsolete**: **F4 → F2-US**.
  There is also a **recruiting** sarcoma OV trial, `NCT06898970` (angiosarcoma, VO + pembrolizumab).
- **Tazemetostat is worse than recorded.** All trials *and* all expanded-access programs discontinued; in
  the EU it was **never authorised at all** (orphan designation removed from the Union Register, April
  2026). **F4-US → F5-global**, dual **R4+R2** attribution.
- **inobrodib advanced to phase 3**, while the other p300/CBP bromodomain inhibitor **TT125-802 completed
  with no results posted**.
- **N-803**: label expanded 2026-10-14, and it now has its **first sarcoma trial** — `NCT07261657`,
  recruiting (synovial sarcoma + myxoid/round-cell liposarcoma).
- **NTX1088** closed enrolment. **REGOBONE's CIC cohort** went from "pending" to **closed and still
  unreported** 14 months on. **T-VEC+pembro** results are now in the registry: **13/41 = 31.7%**,
  consistent with the catalog's recorded 30%.
- Three CIC-rearranged-sarcoma trials the catalog does not carry, including a **CIC-specific BTX-A51
  study** and a recruiting ultra-rare-sarcoma pembrolizumab basket.

**I independently re-queried four NCT IDs** (`NCT06898970`, `NCT07261657`, `NCT03069378`, `NCT02389244`)
against the live API and all four match Lane B's report, including REGOBONE showing `COMPLETED` with
*CIC-Rearranged Sarcoma* among its conditions. **I did not personally re-check the FDA approval page** —
that claim rests on Lane B's primary-source attribution plus the corroborating drug name and recruiting
trial. **Re-verify the RP1 approval against Drugs@FDA before it is written into a protocol version.**

**Refutations — the valuable half (ADR-0020 is symmetric):**
1. **ADR-0019's premise that Ewing/round-cell tumours are OV-resistant is challenged at the root.** Patient-
   derived Ewing cultures *do* express ICAM-1 and are CVA21-sensitive; the prior low susceptibility looks
   like a **cell-line artefact** (PMID 42022387 as reported — **abstract-level, `[VERIFY]`, and the PMID
   itself still needs confirming**). If it holds, the oncolytic-virotherapy layer's central caveat weakens.
2. **protocol-v4's central p300/CBP node conflates two pharmacologies.** The CIC-direct evidence is for
   **catalytic HAT** inhibition, while every clinical-stage asset is a **bromodomain** inhibitor (PMID
   42229678, `[VERIFY]`). This goes to the heart of v4's headline change and must be resolved before any v5.

**Top literature deltas** (all `[VERIFY]` unless the register says otherwise): **Minnelide in a CIC::DUX4
GEMM**; **CDK2 + CDK9/MYC in CIC-rearranged sarcoma**; **GPX4/FSP1 ferroptosis in Ewing** — the first
lineage-proximate support for the Era-B persister claim. **SLFN11 finally has one sarcoma paper**
(osteosarcoma) and it **complicates rather than confirms**: the functional claim survives, the prognostic
one does not transfer.

**Unchecked and explicitly flagged as gaps:** BCOR-altered sarcoma therapeutics (**material — D4 is the
leading driver hypothesis**), the methylation-classifier literature, the GEO/dataset sweep, host-biology /
mRNA / M7 lanes, EU CTIS and WHO ICTRP, the pharmacovigilance portals, MCL1/BRD-810 and condensate
updates, and — **notably — the retraction/correction watch that caught the 2026-06 WEE1 error.** Twelve of
25 literature items are **title-level only** and stay `[VERIFY]`.

### Open threads / not yet started

- **`findings-ranking.md` + `sims/00-INDEX.md` not yet updated** for tonight's work. ADR-0009's maintenance
  rule requires a row add/update in the **same change** as a new result or a changed perishable band.
  **This is the first thing to do once Lanes A and B land.** Grounding alone (item 2) does not need a row —
  it is not a finding — but the Lane A/B outputs will.
- **No ADR written tonight.** Probably none is needed: verification and refresh are *existing* lanes
  (ADR-0020), not framework changes. If Lane B's result turns out to justify a protocol-v5, that promotion
  is user-gated and may want an ADR — ask the owner, do not append one unilaterally.
- **Nothing committed yet** tonight.

---

## Next steps, in priority order

> **Re-read under the 2026-12-19 mandate.** Items 1, 2 and 4 below were written as *blocked on an owner
> decision*; that decision has arrived and they are now **authorized**. Where the text says "ask the owner
> first" about the Era-B corrections, **that gate is closed — proceed.** The ordering below still holds:
> fix the known-wrong numbers before building anything new on top of them, and under mandate item 3 the
> repair work is also the natural first use of the bolder in-silico licence (re-deriving `P(response|D1)`
> and re-running the Sim 10 sweep *is* a simulation, and it should carry a kill criterion and a calibrated
> confidence like any other).
>
> **Suggested order for night 3:** (a) correct `CASE-BASELINE.md` + propagate through Sim 10 /
> `findings-ranking.md` / feasibility layers — mandate item 2, authorized; (b) the untouched night-2
> priorities, starting with the **retraction watch** (cheap, and skipping it is how a retracted finding
> survives in the catalog) and **BCOR-altered therapeutics** (D4 is the leading hypothesis); (c) open the
> first real `leads-register.md` rows from the candidate queue. Consider opening a PR for nights 1–2's
> artifacts, which is now permitted — **do not merge it.**

1. **`findings-ranking.md` is NOT yet updated — this is an acknowledged ADR-0009 debt.** The maintenance
   rule wants the register updated in the *same* change as a new result; tonight's wrap-up signal arrived
   mid-reconciliation and I chose to leave the Tier-1 register untouched rather than rush edits into it.
   Nothing is lost — everything needed is in the verification artifact — but the register still shows the
   pre-verification state and says "Last updated: 2026-08-02". Add/update rows for: the C1/C4/C6 promotions,
   the C2/C7/C8 retractions, and the corrected C10 range. ADR-0020 is **symmetric** — record the refutations
   as prominently as the confirmations.
2. **Propagate the C2 correction, with the owner's agreement.** `CASE-BASELINE.md` §1 states canonical
   CIC-DUX4 "responds well in only ~30% of patients". **That number is not in its cited source.** It also
   feeds Sim 10's `P(response|D1)`, so the driver posteriors (D1 0.264 / D4 0.386) rest partly on it.
   - `CASE-BASELINE.md` is itself an **Era-B** document, so it *may* be updated (Era-A artifacts may not) —
     but it is the canonical baseline and I did **not** edit it unilaterally. **Ask the owner first.**
   - Open question for the owner: does `P(response|D1)` need re-deriving, and does Sim 10 need a re-run?
     My read is that the *direction* survives on the four verified survival series, so the posteriors
     probably shift rather than invert — **but that is a guess until someone re-runs the sweep, and it
     should not be written down as though it were a result.**
3. **Repair FH-10.3 in the chemo-response layer (forward-lane edit, no owner gate needed).** Its falsifier
   ("no Treg trough in this patient") tests a mechanism that Gattinoni explicitly rejects, so the hypothesis
   is currently unfalsifiable as written. The defensible narrower version: *lymphodepletion raises the
   per-cell functional capacity of tumour-reactive CD8+ T cells by freeing IL-7/IL-15*. Drop the Treg-trough
   and homeostatic-proliferation components; add the irradiation-vs-chemotherapy transfer caveat.
4. **Update the feasibility bands — 7 of 10 changed.** `translational-feasibility-layer.md` and
   `feasibility-attrition-reason-extension.md` both carry stale bands. The two that matter most:
   **RP1 F4 → F2-US** (approved 2026-08-06; re-verify against Drugs@FDA first) and **tazemetostat F4-US →
   F5-global** with dual R4+R2. Date-stamp everything 2026-12-18.
5. **Resolve the p300/CBP catalytic-vs-bromodomain conflation before any v5.** This is the sharpest
   finding against the *current* catalog: protocol-v4's headline change is a consolidated p300/CBP
   multi-vector node, but the CIC-direct evidence is for catalytic HAT inhibition while every clinical-stage
   asset is a bromodomain inhibitor. If that holds, v4's central node does not have the clinical translation
   path it claims. **Verify PMID 42229678 at full text first** — it is currently `[VERIFY]`.
6. **Surface the protocol-v5 question to the owner.** Promotion is **user-gated** (ADR-0020); do not write a
   v5 unprompted, and never overwrite v1–v4. Lane B recommends a v5 **scoped to Part 1 plus the twelve
   verified literature items**, explicitly *not* one claiming to cover the full 2026-06→12 literature.
   Lane A **narrows it further**: the §4 epigenetic mechanism spine clears the gate, but the §5
   immunological-window argument and the §2 comparator table do not. **My read: a v5 is premature** until
   items 2 and 5 are resolved — a v5 built on an unresolved p300/CBP pharmacology question and an
   uncorrected `P(response|D1)` would bake in both errors. Owner's call.
7. **Finish Lane B** from its §3f "Resume here" pointer — start with **BCOR-altered sarcoma therapeutics**
   (D4 is the leading hypothesis and it is the most material gap) and the **retraction/correction watch**
   (it caught the 2026-06 WEE1 retraction; skipping it is how a retracted finding survives in the catalog).
4. ~~**Audit prior sims' `grounding.tsv` for merged spans**~~ — **done 2026-12-18, and the result is
   reassuring: the merge artifact is NOT systemic.** All ten sims were checked for multi-token spans.
   Almost every hit is a legitimately multi-word entity (`Ewing sarcoma`, `natural killer cell`,
   `MHC class I`, `DUX4 C-terminal transactivation domain`). Prior sims had mostly already fed entities
   period-separated, which is why they avoided the problem. Only two genuine merges exist, both cosmetic
   and neither affecting a finding:
   - `sims/05-systemstate-sequencing` — one span `[I. B2M. CD8 T cell]` merged across three entities.
   - `sims/01-signature-reversal` — one span `[dichloro-…-benzenesulfonamide. 4]`, plus stray quote
     characters in several spans (`Ingenol 3, 20-dibenzoate"""`), which look like CSV-quoting leakage
     in that sim's `entities.txt` rather than an NER problem.
   No re-run is warranted; no grounding claim anywhere in the repo is invalidated. Left as-is (Era-A
   artifacts are not retro-edited). Flagged only so nobody re-discovers it as new.
5. **Re-verify `CASE-BASELINE.md` §7** once Lane A lands. If the Era-B spine verifies, §7's "snippet/
   abstract-level only" statement becomes **out of date** — but note the Era-A/Era-B rule: Era-A artifacts
   are never retro-edited. `CASE-BASELINE.md` is itself an **Era-B** document, so it *may* be updated —
   confirm with the owner before editing the canonical baseline.

8. **L-W1 — the owner's "three strikes" watchdog question (queued 2026-12-19, owner-originated).**
   Full brief, kill criterion and run order: **`simulation-output/leads-register.md` → section "L-W1"**.
   *Does anything accumulate across repeated non-signalling encounters, so that a watchdog meeting the same
   "radio silence" twice could act on the second?*
   - **Placement is already settled, do not re-litigate it:** this belongs **inside V4 "Immune Watchdog"**
     (a fixed vector, golden rule #8) — extending `immune-watchdog-expansion.md` Module C and its FH-1.
     **Not a fifth vector, not a parallel structure.**
   - **The gap is real:** missing-self is already V4's Rank-1 framing, but the repo has **nothing** on NK
     education/licensing thresholds, hysteresis, or integration over encounters, and treats surveillance as
     a single-encounter decision throughout. "Memory-like NKG2C+" appears once, only as a *cell product*.
   - **First question is whether the literature already answers it** — NK licensing and adaptive NKG2C⁺ NK
     cells are established fields, and classical licensing is a developmental set-point against *self*-MHC
     rather than a counter over encounters, so the "three strikes" analogy may dissolve on contact. **If the
     literature kills the lead, say so plainly rather than preserving it as a forward hypothesis.**

9. **Night 2's untouched priorities, carried forward verbatim** — none was started:
   - **BCOR-altered sarcoma therapeutics** (Lane B's most material gap; D4 at 0.386 is the leading driver
     hypothesis, and this is its largest unexamined branch).
   - **The retraction/correction watch** — still unrun. It is what caught the 2026-06 WEE1 retraction.
     Cheap, and omitting it is precisely how a retracted finding quietly survives in the catalog.
   - **The registers** — `findings-ranking.md` and `sims/00-INDEX.md`, now unblocked (see item 1).

## Inputs still to process

- None outstanding. Both of tonight's items are triaged in `handoff/input-triage.md` (one excluded as
  off-entity, one excluded as bulk spam per Carol's pre-filter).
- **Standing note:** *extraosseous Ewing sarcoma* is on-topic under Era-B weighting (§5a up-weights the
  Ewing/round-cell family). Tonight's spam batch included that keyword but is still excluded as bulk
  AI-generated content with no verifiable identifier. Genuine extraosseous-Ewing literature in a future
  scan **should** be ingested — don't pattern-match it to tonight's exclusion.

## Standing reminders for any night

- **`SCOPE.md` before anything, including this file.** It is normative (ADR-0028) and overrides every
  other file in the repo. **Check the night's planned lanes against its five boundaries before running
  them.** A lane that falls outside it is **parked and said so**, not quietly reshaped mid-write-up.
- `CASE-BASELINE.md` next. The driver is **genuinely unresolved and the top two are tied**: D1 cryptic
  CIC-DUX4 **0.311** [0.133, 0.494] ≈ D4 phenocopy **0.306** [0.164, 0.476], overlapping 90% CIs (Sim 13,
  2026-12-19). **The "D4 0.386 > D1 0.264" ordering is superseded — and D1 is not now leading either.**
  Never default to CIC-DUX4 biology; equally, **never state "it is not CIC-DUX4"** — cryptic CIC-DUX4 still
  holds ~31%, and CIC break-apart FISH has a documented high false-negative rate.
- Reuse existing artifacts before spawning anything (`CLAUDE.md` §0 has the question → artifact table).
  Re-running the full multi-agent cycle is slow, expensive and almost never what the question needs.
- Era-A artifacts (2026-06-02 → 2026-08-01) are **preserved, not rewritten**; `CASE-BASELINE.md` §5 is the
  translation table. Write a *new* dated artifact rather than clobbering.
- No fabricated citations, ever. Tier every claim. Perishable regulatory/trial status must be re-verified
  live and date-stamped — never carried across sessions unchecked.
- Four attack vectors are fixed (V1–V4). New topics are supplementary teams, never a fifth vector.

---

Night 14 (2026-12-26, second run of the day): no row reached high confidence on three or more independent nights. Tonight's two headlines are **a verified absence** (the LINCS CRISPR-KO arm holds no sarcoma line of any kind) and **a refutation of this lane's own one-night-old claim** (`L-D1-LOADING-SPLIT` 0.50 → 0.20, and the refutation is silent on the immunoproteasome half because HEK293T does not express it). The one positive — *NLRC5* activation raising the class-I module while the interferon programme falls — is **post-hoc, in mouse melanoma (P4), and its in-vivo arm is excluded by a pre-registered confound**, so `L-V34-NLRC5-FUNC` moved 0.85 → **0.88 only**. The two `OWNER-READY` rows were not re-run and are unchanged, and `L-W1-K3` is still a negative result and a design constraint. Full reasoning in the Night 14 section above. Nights 13, 12, 11, 10 and 9 were also NONE. Carol applies the bar; this lane does not contact the owner.

BREAKTHROUGH CANDIDATES: none

---

## ⚠ FILE-LEVEL BREAKTHROUGH LINE (most recent night; this file is reverse-chronological)

**BREAKTHROUGH CANDIDATES (night 21, 2026-12-31): none.** **Both lanes reached that conclusion
independently, before reading each other's, and both gave reasons that cut against their own work.**
**V4's primary criterion FIRED at a declared prior of 0.35 — and its OWN adequacy gate then forbade it to
read that firing as biology** (all three housekeeping promoters fell concordantly, max |Δ| 1.0457 against
a declared bar of 0.5; **the bar was NOT re-cut, third consecutive night**). **So the lane's best result is
a METHOD failure that RETIRES a question the handoff had carried for three nights:** `GSE248040`'s
CPM-normalised H3K27ac **cannot** support a per-locus knockdown contrast when the perturbation removes the
**p300-recruiting** fusion, and **the class-I verdict FLIPS from 0-of-10-up to 9-of-10-up between two
indefensible estimators.** Its one positive — **`CD274`/PD-L1 as the most-opened promoter of 22 under BOTH
estimators, exceeding `HLA-B` under both** — supports only the **WARNING half of `[FH-N18.1]`, not its
premise**, and rests on **one cell line, zero biological replicates, no p-value**, fusion-contingent on a
coin-flip posterior. It also **WITHDREW "`S-A3` BLUNTS on all four legs" from its own owner-facing box**
(leg 4 is the mechanism of **cooperation**, leg 2 is this project's own prediction, leg 3 a driver
discount), and found that **the surviving hazard and the interferon-bridge benefit share ONE `RB1` gate
that is UNMEASURED in this class.** **The mRNA lane had the strongest night it has had — `PRAME` at the
96.85th percentile in 14 primary tumours / 14 patients, 0 of 14 at the detection floor,
fusion-INDEPENDENT on a perturbation arm that could have killed it, and DRIVER-ROBUST across the
0.311/0.306 flip — and it still says none, for four reasons it supplied itself:** two nights is not
several; **antigen AVAILABILITY was never the binding constraint and PRESENTATION still is**; this result
and V4's are **ONE FINDING SEEN FROM TWO SIDES, not two**; and **a lane that mis-specified THREE of its SIX
criteria in one night, in the same direction, for the SECOND CONSECUTIVE NIGHT, has not earned a
breakthrough call.** It also **retired its own `FH-19-2`** (PRAME does not discriminate D1 from D4,
p = 0.3509) and **retracted night 19's "class-mismatched twice over"** for mRNA-4157. ⚠⚠ **And the night's
most consequential orchestrator finding is a PROVENANCE one that makes every existing CIC-branch
cell-line number MORE caveated rather than less: `TE441T` is labelled CIC-DUX4 by DepMap and
RHABDOMYOSARCOMA by BOTH Cellosaurus and Cell Model Passports, and it is THE ENTIRE SECOND PATIENT of a
branch this project reports as "3 lines, 2 patients"** — though **confidence that DepMap is the wrong one
is only 0.35**, nothing was retracted, and **the line was NOT dropped.** **Nothing here should reach the
owner.** Full reasoning: night 21 §2.1, §4.1, §4.2 and §5.4.

---

**BREAKTHROUGH CANDIDATES (night 20, 2026-12-30, second run of the day): none.** **Both lanes' headline
results are NEGATIVE and both fired against the lane that proposed them.** **V1** predicted *"read-out"*
for `CCNE1` at a declared prior of **0.93** and got **neither that nor independence**: `CCNE1` is
**fusion-DEPENDENT but not fusion-SUFFICIENT** — its knockdown fall is **not separable from the generic
replication programme** (1 of 4 contrasts vs *POLE*'s 4 of 4), its promoter is the **weakest-occupied of
five loci**, and **ectopic fusion does not raise it with the 293T ceiling empirically excluded** — while
its pre-registered CDK2-inhibitor arrest signature **did not appear against a prior of 0.90**, so the lane
**does not get to call CDK2i a demonstrated hazard.** **V3** found the night's own premise **wrong in both
directions** (WEE1 was **not** unexamined by this repository; **PMID 40760094 shows nothing experimental on
WEE1**), then **killed BOTH proposed biomarkers for the axis on the same resource** — *CCNE1* expression
(`K-52-C1`, |rho| ≤ 0.107) and **TP53 mutation status** (`K-52-F1`, `n_both` 956/946) — showed **WEE1 is
pan-essential rather than selectively required**, and **HELD its own best finding** after asking V1 to run
the test most likely to undermine it: ***WEE1*'s rise on fusion knockdown survives the proliferation panel,
but p21 rises with it, so the arrest-response explanation is SUPPORTED rather than excluded.** **Its one
clinically-shaped lead carries TWO independent discounts** — the ~0.36 driver contingency **and** a sharp
Directness down-weight for having been characterised in the **chemotherapy-insensitive** phenotype — **its
three source papers are ONE laboratory, and the nearest clinical test of its governing idea
(`NCT05275426`, CHK1i + gemcitabine) came back NEGATIVE: progressive disease in 13 of 14, with NO
pilot-cohort data posted at all, i.e. a coverage gap for this class rather than a null.** The one positive,
**cyclin E1 protein in 61.5% of fusion-NEGATIVE round-cell tumours (PMID 38703529)**, is **ONE NIGHT OLD,
n = 13, a single centre, a TMA, abstract-level, a MARKER and not a therapy — and the paper's own survival
correlation was NOT significant.** **`L-V1-CDK-BRANCHDIFF` stays HELD at `CORROBORATED`**, and tonight
makes both its genes **markers rather than throttles**, which is an argument for the hold. ⚠⚠ **And the Metastatic Disease Specialist graded 8 of the 10 claims BULK-BOUND — a CRISPR screen, an `LN_IC50` and a bulk knockdown transcriptome cannot report a non-dividing cell's dependency — so tonight's clean negatives are negatives IN THE BULK and say nothing about the reservoir; it also added the night's only new BLUNT-direction call, on V1's and V3's SHARED premise rather than on any compound (lowering fusion output is a published route INTO dormancy, 0.30, `UNEXAMINED` as tested).** **Nothing here
should reach the owner.** Full reasoning: night 20 §10 and §4b.

<details><summary>Previous night's line (night 19, 2026-12-30) — kept for the record</summary>

**BREAKTHROUGH CANDIDATES (night 19, 2026-12-30): none.** **Tonight's two strongest results are both
NEGATIVE and both fired against the lane that proposed them** — `K-49-C1` killed the *POLE* branch
elevation's driver-independence (*POLE* falls in 4 of 4 fusion-knockdown contrasts in a second independent
provider, so it is a **driver-contingent read-out**, live on ~0.36 of the posterior), and the scan's own
best antigen pointer, **NY-ESO-1 / MAGE-A4, is near-absent** in the only round-cell-adjacent stratum that
exists. **The one positive — PRAME 8/8 in CIC-rearranged sarcoma vs 2/10 Ewing, junction-agnostic, V4's
first candidate antigen since `VTCN1` died — is ONE NIGHT OLD, rests on 18 patients from a SINGLE pathology
provider with molecular confirmation NOT established, and arrives with its own refutation attached: PRAME
is a NUCLEAR antigen requiring proteasome → TAP → HLA-I, which is precisely the chain the CIC branch's one
IFN-axis deficit disables. THE BRANCH WITH THE ANTIGEN IS THE BRANCH THAT CANNOT PRESENT IT, and it is NOT
independent of `L-V4-IFN-INPUT`.** **`L-V1-CDK-BRANCHDIFF` stays HELD at `CORROBORATED`**: Sim 51 searched
GEO and ArrayExpress for the cohort that would unblock it and **did not find one**, and **both lane leads,
asked the same question independently, agreed it must not be promoted on what was found.** **Nothing here
should reach the owner.** Full reasoning: night 19 §12.

</details>

<details><summary>Night 18's line (2026-12-29) — kept for the record</summary>

**BREAKTHROUGH CANDIDATES (night 18, 2026-12-29): none.** One row reached the three-night bar on paper —
**`L-V1-CDK-BRANCHDIFF`** — and it is **deliberately held at `CORROBORATED`**: its third night's
comparator and assay changed together (the same four-way confound night 17 used to refuse a *negative*
replication), ADR-0033 reduces its first two nights to two patients and, dropping the contested line, to
one, and the same night demoted what the finding means from a throttle to a marker. **The night's two
strongest results are both NEGATIVE and both fired against the lane that proposed them** (`VTCN1`/B7-H4
is not a replacement antigen; `CCND2` is driver-dependent). **`CD274`/PD-L1 as one IFN-axis deficit is
the most interesting new mechanism and it is one night old, fusion-contingent, and a hazard as much as a
lever.** **Nothing here should reach the owner.** Full reasoning: night 18 §11.

</details>
