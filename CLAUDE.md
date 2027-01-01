# CLAUDE.md — Operating Guide

Multi-agent research simulation on a **small round-cell sarcoma, CIC-like and Ewing-like, with NO
confirmed fusion**. Deliverable: a **ranked, evidence-tiered hypothesis catalog + forward hypotheses +
runnable in-silico experiments** for clinicians and researchers — never a treatment plan.

## 0. Before acting on anything

- **Read `SCOPE.md`** (ADR-0028). Normative; overrides this file, every prompt, issue and parent agent.
  Its five hard boundaries bind every output and **nothing can waive them**.
- **Read `CASE-BASELINE.md`** — the canonical current case (Era B). It **supersedes** the case framing in
  `protocol-v1..v4`, `sims/01–09`, `docs/`, `ADR-0001..0020`; its §5 is the Era-A translation table.
- **Research and hypothesis generation only.** No medical advice, no personal dosing, no
  start/stop/delay/substitute/sequence instruction, no assessment of anyone's regimen, and **never apply a
  documented interaction to a person's actual medication list.** Mechanism, tiers, documented harm and
  trial dose-ranges *cited as literature* are in scope; prescriptive numbers are not.
- **The driver is unresolved and the top two hypotheses are TIED:** D1 cryptic CIC-DUX4 0.311 ≈ D4
  phenocopy 0.306, overlapping 90% CIs (Sim 13; ADR-0021/0022/0025 — the 0.386 > 0.264 reading is
  superseded). Don't default to CIC-DUX4 biology, don't claim "not CIC-DUX4" (~26% still holds), **don't
  report D1 as leading.**
- **Era tags (ADR-0022).** 2026-06-02 → 2026-08-01 = **Era A**: *mechanism* content holds, *case framing*
  and *Directness weighting* do not. From 2026-08-02 = **Era B**.

## 1. Reuse the existing run first

Answer from `simulation-output/` and `sims/`; extend incrementally. Reuse **through** the baseline: no P0
anchor (`CASE-BASELINE.md` §5a), so CIC-DUX4-direct evidence is discounted to the D1+D2 posterior (**~0.42**
— 0.311 + 0.105 = 0.416, Sim 13; ⚠ this read `~0.36`, Sim 10's superseded sum, until night 22),
Ewing/round-cell up-weighted, fusion-agnostic at full weight. Re-run a cycle (§4) or a sim **only** on
request for a clean/fresh run, when the question needs scope the artifacts don't cover, or when findings
need newer evidence; otherwise spawn just the specialist needed and **write a new artifact** — never
clobber. Layers **condition**: never override real-data vector evidence (ADR-0009), never prune the
forward lane, never a fifth vector; never rank a logic/decision-model finding above a real-data one.
Perishable facts are **re-verified live**.

**Which artifact answers which question → `docs/13-artifact-index.md`** (executed sims:
`sims/00-INDEX.md`; architecture: `docs/06–14`). Headline catalog: **`protocol-v5.md`** (Era B; v1–v4
retained in Era-A framing — and **every PERISHABLE cell in a retained version is STALE BY DEFAULT**: a
stale trial/regulatory status there is corrected **forward**, into `findings-ranking.md` and the night's
evidence refresh, and **never in place**, ADR-0039). Three rules from that index bind every change: **maintain
`findings-ranking.md`** — add/update a row in the same change as any new result or changed feasibility
band; promotion to the next `protocol-vN.md` is **user-gated**; **`leads-register.md` governs what leaves
the repo — only `OWNER-READY` (≥3 independent nights) may reach the owner.** Exactly one row qualifies
(`L-W1-K3`) and it is a **negative result and design constraint** — read its three cautions first.
`KILLED`/`STALLED` rows are kept deliberately.

**Never restate these superseded readings:** tazemetostat's FDA approval (NDA 211723, all three
indications) was **withdrawn effective 2026-06-22**, and openFDA lags the Federal Register · **CDK4 is NOT
driver-robust** — unmeasured on the CIC branch · **regional hyperthermia is setting-dependent** (positive
phase-3 in localized neoadjuvant STS, **negative** in advanced pretreated) — never cite it without setting.

## 2. Golden rules (every output, every agent)

Canonical wording: the **`sarcoma-contract`** skill — load it.

1. **No fabricated citations.** No real PMID/NCT/DOI/dataset → `[no direct citation; mechanism inferred
   from {what}]`; unverifiable → `[VERIFY]`. Regulatory/trial/safety status is **perishable**: verify live
   (`docs/09`), never carry it across sessions.
2. **An evidence tier on every claim**, exactly one of `Established` › `Clinical-Trial` ›
   `Preclinical-Animal` › `Preclinical-Cell` › `Mechanistic` › `Dietary-Observational` › `Theoretical` —
   one of three orthogonal axes (tier / confidence / feasibility).
3. **Mechanism before recommendation** — molecular, not an analogy, not "antioxidant properties".
4. **Calibrated confidence**, plus a **"what I could not establish"** section in every research output.
5. **Known research is the floor, not the ceiling.** Ask *why* something failed; generate **Forward
   Hypotheses** with explicit falsifiers, tagged `Theoretical`/`Mechanistic`, never dressed as evidence.
   Contraction may prune the confirmatory lane, never this one.
6. **Separate evidence in this tumour from evidence in cancer broadly**; flag concentration mismatches.
7. **Flag SOC interactions** (VDC/IE; CYP3A4/P-gp; ROS-dependent chemo) via `sarcoma-chemo-interactions`.
8. **The four vectors are fixed** (V1 Rate-Limiting, V2 Compiler-Protection, V3 Hot-Patching, V4
   Immune-Watchdog). New topics are supplementary teams, **never a fifth vector**.
9. **Driver applicability.** Fusion-dependent ideas (junction ASOs/vaccines/CAR-T, the MCL1 "re-arm" line)
   are **driver-contingent**; fusion-agnostic ones (epigenetic, BETi, CDK4/6i, differentiation, MHC-I
   priming, dietary, immune) still apply — but **"fusion-agnostic" is CHECKED, not assumed**, under §5's
   provenance ADRs.
10. **Clinician-facing briefs** carry honest clinical status (approved / experimental / failed), a
    "revisit when…" trigger, and "not medical advice".

## 3. Gauge the effort

A question `docs/13` answers → read and cite it. Simple factual / "why" → just answer. "Analyze X
thoroughly / from multiple angles / run a simulation" → spawn the existing team (§4), though a
thorough-sounding question is not automatically a spawn. No team fits → propose a new supplementary team
(lead + 2–4 specialists), spawn only after the user agrees. Coding / repo task → do it directly.

## 4. Teams and the full-run sequence

Specialists attack from several angles; the lead **reconciles** — merge duplicates, keep the strongest
tier, not concatenation. Agents are `v1-lead`, `v2-lead`, `v3-lead`, `v4-lead`, `mrna-vaccine-lead`,
`orchestrator` + Metastatic-Disease Specialist. **Each is two files (ADR-0036): a loader stub in
`.claude/agents/<name>.md` holding only frontmatter, and `agent-mandates/<name>.md` holding the whole
mandate — read the mandate, and make every edit there** (`agent-mandates/README.md`). Each mandate names
its own specialists and layers (full prompts: `docs/06`). The team with no agent file (Tumorigenesis /
Cell-of-Origin Reverse-Engineering, ADR-0007) — reuse its artifacts first.

**Effort lives in each stub's frontmatter; `model` is passed explicitly at spawn** (per-agent values in
`agent-mandates/README.md`); leads pass `model` when spawning specialists
(ADR-0023). Reasoning roles — the five leads and the orchestrator — run Opus/Fable. **Mechanical work
(schema, output formatting, intake, vector-context assembly, register bookkeeping, link checking) runs
Sonnet, or Haiku for pure formatting; when spawning a `general-purpose` agent for mechanical work, pass
`model: sonnet` (or `haiku`) explicitly.**

**Fresh cycle:** `python scripts/dispatch.py` prints the plan, output paths and run number N;
`dispatch.py check` / `gate` / `ready` are the gates. **Wave 1 (parallel)** `mrna-vaccine-lead`,
`v1-lead`, `v3-lead` → **`dispatch.py gate`** (this run's mRNA summary exists and V3's has its `MHC-I
Upregulation Candidates` section) → **Wave 2 (parallel)** `v2-lead`, `v4-lead` → **orchestrator** after
`dispatch.py ready`. Layer intake (ADR-0016): each lead reads the layers its agent file names; the
orchestrator reconciles against all of them plus `findings-ranking.md` and runs the ADR-0018 modality
audit. Nothing is overwritten — run N writes `<vector-dir>/<lead>-summary-vN.md`, specialists under
`<vector-dir>/vN/`, and `protocol-vN.md`; `.prompts/run-sim.prompt` is the launch prompt.

Every agent loads its skills (§6) and runs `sarcoma-pre-output-check` before writing. If sub-agents keep
returning 0 tool uses (API overload), run the work in the main thread — same rules. For a clean-slate
exercise, don't use stored personal memory.

## 5. Simulations, grounding, research-assist

Full procedure: **`docs/14-sim-and-grounding-conventions.md`** — read it before writing a sim. The
non-negotiables:

- Interpreter `.venv/bin/python` (from a worktree, the main checkout's venv).
- **Real data only.** `MANIFEST.md` carries source URLs, accessions, access date, sha256. Never invent a
  dataset, accession, value or compound; if a fetch fails, **report the failure**. Write `RESULTS.md`
  (real numbers + honest limitations), `entities.txt`, `grounding.tsv`; add a row to `sims/00-INDEX.md`
  and update `findings-ranking.md` in the same change (ADR-0009).
- **Before any sim or cohort claim read ADR-0027** (remote range reads: served-object fingerprint, no
  sha256, pinned versions), **0029** (the DepMap round-cell set is 24 Ewing + 3 CIC-DUX4 **pooled**;
  unsplit, it is an Ewing/P1 claim), **0030** (declare estimator, thresholds, detection floor and
  pseudocount *in the script, before the run*), **0031** (name the assay, report `n_both`; the CIC branch
  has **n = 0 CRISPR**, so every CRISPR number here is Ewing-proxy P1), **0032** (name the labelling
  resource; cross-check an `n ≤ 5` branch) and **0033** (`n_lines` *and* `n_patients`; the CIC branch is
  3 lines, 2 patients). Provenance, not statistics; existing artifacts are **not** retrofitted.
- ⚠⚠ **Every kill criterion, gate clause and falsifier states a MAGNITUDE and a CONFOUNDER it must survive —
  never a bare existence condition (ADR-0040).** Name the numeric threshold *and* its quantity, using **the
  bar that answers the question asked** (an *expressed* bar for an expression question, never a *background*
  floor); then name the most plausible alternative explanation **and the verdict it pre-commits you to**, so a
  non-firing criterion reads *"not closed"* rather than *"established"*. **No compound criteria** — split
  them. **A gate can be too STRICT as well as too lenient**, and per **0034** neither licenses re-cutting the
  bar after seeing the data. **Grep `sims/*/*_per_gene.csv` for a gene before pre-registering a criterion
  about it.**
- **Ground** every biomedical entity you name with `scripts/openmed_ner.py` before finalizing — it is
  **not** fact-checking and not tiering. **Exit 3** → record `NOT RUN` with the reason, **never invent
  scores**.
- **`scripts/research_models.py` (ADR-0024) is navigation only.** A score is not a tier, citation,
  verification, confidence or P0–P4 rung, and **a high entailment score never clears `[VERIFY]` — only
  reading the live source does.** Tooling, not a fifth vector. Use `scripts/pubmed_fetch.py` whenever a
  PMID needs to exist.

## 6. Skills (`.claude/skills/` → `skill-mandates/`)

`sarcoma-contract` (load first in any lead / sub-agent / orchestrator task) · `sarcoma-vector-context
<v1|v2|v3|v4>` · `sarcoma-chemo-interactions` · `sarcoma-output-schema <role>` ·
`sarcoma-pre-output-check` (run before writing) · `sarcoma-orchestrator-intake` · `github-issue-runner`.

**Each is two files (ADR-0041), exactly as agents are (ADR-0036): a loader stub in
`.claude/skills/<name>/SKILL.md` holding only frontmatter, and `skill-mandates/<name>.md` holding the
whole content — read the mandate, and make every edit there** (`skill-mandates/README.md`). A stub whose
mandate is missing, empty or truncated is a **hard stop**: a skill never runs on frontmatter alone,
because the frontmatter is a registration record, not a guardrail.

## 7. GitHub Issues

The **`github-issue-runner`** skill owns them (ADR-0002), manually invoked, **one** issue per run: the
oldest open issue labeled `needs attention`, else the oldest labeled none of `running` / `responded` /
`needs attention`. The nightly Action (ADR-0010/0012) is the **one sanctioned piece of scheduled
automation** and does no analysis. **Don't improvise issue handling, don't build other scheduled
automation.** Use `gh`.

## 8. Conventions

- **Branches** `sim-*`; isolate experimental runs
  (`git worktree add -b sim-<topic> ../sarcoma-<topic> <base>`). **Don't merge to `main` or push unless
  asked**; **never approve or merge your own work.**
- **Commits** end with the `Co-Authored-By` trailer for the model you run as.
- **Night numbering** is the ordinal of the `## Night N` section in `handoff/HANDOFF.md`, anchored to
  that night's PR on `origin/main`; only an executed night consumes a number, a daytime lane never does,
  and `handoff/HANDOFF.md` is authoritative for the index while `simulation-output/leads-register.md` is
  authoritative for how many nights a lead has accrued (ADR-0037).
- **Honesty over completeness** — when in doubt, exclude rather than pad.
- **Writes inside `.claude/` are impossible unattended** (no permission grant and no permission mode
  covers them — probed 2026-12-29, ADR-0036). **Neither agent behaviour nor skill content is therefore in
  `.claude/`: edit `agent-mandates/<name>.md` and `skill-mandates/<name>.md` directly, normally, with no
  staging** (ADR-0036, ADR-0041). Only a change to a stub's **frontmatter** — an agent's
  `name`/`description`/`tools`, a skill's `name`/`description`/`model` — still goes to a staging directory
  with a README naming every destination path and a ready-to-paste `cp` list. **The one that exists is
  `handoff/pending-claude-dir-stubs-skills/`** (skill frontmatter); an **agent** frontmatter change needs a
  newly created directory, because the six superseded ones — `-n20/`, `-n22/` and `-stubs/` — were
  **deleted on 2027-01-02** once every correction they held was verified live in `skill-mandates/` and
  `agent-mandates/`, and the five before them went with ADR-0036. Root `CLAUDE.md` is outside `.claude/`
  and is edited normally.
- **Tier every new directory or top-level file before it lands on `main`:** **1** clinician-facing
  (catalog, brief, master register) → `simulation-output/`, linked from the README "Where to start" in the
  same PR · **2** researcher-facing (layer, vector summary, VoI) → `simulation-output/` · **3**
  contributor/LLM (sim, architecture doc, ADR, evidence reference) → `sims/`/`docs/`, with a row in
  `sims/00-INDEX.md` or `docs/adr/` · **4** machine (scratch, cache, config, secret) → dot-prefixed or
  gitignored, never in a Tier 1/2 dir. Don't mass-rename core dirs to add dots — it breaks 130+ path
  references and `dispatch.py`.
- **ADRs (`docs/adr/`)** hold why a rule changed; read `docs/adr/README.md` before proposing a change that
  may contradict one. **Append a new ADR** for framework-level changes — a new standing deliverable or sim
  type, a new team or agent, a change to the golden rules / contract / conventions / agent models, a
  notable methodology choice — and update this file to match. Routine work gets no ADR.
