# Model comparison — night 19 (2026-12-30), ONE NIGHT, ONE LANE EACH

> ## ⚠ Read this box before any row below it
>
> **This is a capability and compliance test of our TOOLING. It is not a contest of scientific quality,
> and it settles nothing.**
>
> 1. **The two lanes have DIFFERENT SUBJECTS, so their findings are NOT COMPARABLE.** V2 compiler-protection
>    and `mrna-vaccine-research` ask different questions of different evidence bases. **You must not rank
>    the vectors by which model ran them, and you must not read a lane's result as evidence about its
>    model's science.**
> 2. **One night on one lane settles nothing.** **Change NO agent definition on the strength of it.**
> 3. **This comparison is NOT entered in `findings-ranking.md` and NOT entered in
>    `simulation-output/leads-register.md`.** It is a fact about our tooling, not about the disease, and
>    putting it in either file would make it look like a finding. The register's independence rule does not
>    apply to it and neither does the three-night promotion ladder.
> 4. **What is recorded here is PROCESS ONLY** — did the lane complete, did it conform to the schema and
>    the register format, did it pre-register its kill criteria, did it apply the phenotype axis
>    everywhere, is each claim traceable, and what did it cost in wall time. **Nothing here evaluates
>    whether a lane's biology was right.** That is the lane summaries' job and the register's.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**

---

## 1. The assignment, and the randomisation that produced it

Requested by the owner on **2026-12-29**, for **night 19 only**.

| Lane | Subject | Model | Agent definition | Spawned how |
|---|---|---|---|---|
| **Lane 1 — V2 compiler-protection** | *POLE* branch elevation; the HSP90 / ACSL4 / Nrf2-HO-1 chemosensitisation axis | **`claude-fable-5-2`** | `v2-lead` (stub) → `agent-mandates/v2-lead.md` | Agent tool, `model: fable` **named explicitly in the spawn** |
| **Lane 2 — `mrna-vaccine-research`** | BNT162b2 at disease level; the NY-ESO-1 / MAGE-A4 antigen and delivery thread | **`claude-opus-5`** | `mrna-vaccine-lead` (stub) → `agent-mandates/mrna-vaccine-lead.md` | Agent tool, `model: opus` **named explicitly in the spawn** |

**Two separate random draws produced tonight's configuration, and both are recorded so that neither result
can be read as having been shaped by someone's expectation:**

1. **Which second lane ran at all.** V3 and `mrna-vaccine-research` were tied at **staleness 2**.
   `mrna-vaccine-research` was **drawn at random.** ⚠ **Consequence, recorded for night 20: V3 is at
   staleness 3 as night 20 opens and is therefore MANDATORY on night 20.** (V2 was not drawn — it was at
   the three-night bound and mandatory tonight.)
2. **Which lane got Fable.** Assigned **at random** to the V2 lane. This was recorded in the night-19 spec
   **before either lane ran**, specifically so the outcome is not shaped by anyone expecting Fable to do
   better or worse on the easier subject. ⚠ **Neither subject is "the easier one" in any measured sense** —
   that phrase appears in the spec as a caution, not as a finding, and no difficulty measure exists.

### 1a. ⚠ A process deviation, declared up front

The night-19 spec says the two lanes work as a **guild** and that *"each lead may reach the other directly
with `orca orchestration send` while they run."* **They did not. The orchestrator relayed instead**, as on
nights 16, 17 and 18.

**The reason is this comparison itself.** An Orca worker is started with `--agent <name>`; it takes **no
`model` override**. The Agent tool does. Since the whole point of tonight was *"set the model when you spawn
the lane lead, naming it explicitly in the spawn"*, the Agent tool was the only route that could satisfy the
requirement — and Agent-tool subagents spawned in the same message cannot address each other, because
neither exists when the other's prompt is written. **Both lanes were told, in their prompts, to mark
anything the other lane should see with a `RELAY TO …` line, and the orchestrator carried those.**

**This is a constraint of our tooling, not of either model**, and it is the first thing this exercise
actually measured. It is recorded here rather than in an ADR because one night is not enough to propose a
mechanism change.

---

## 2. The six process observations

*Filled in as each lane lands. A cell reading `pending` means the lane had not returned when this file was
last written — it does not mean the lane failed.*

| # | Question | **Lane 1 — V2 (`claude-fable-5-2`)** | **Lane 2 — mRNA (`claude-opus-5`)** |
|---|---|---|---|
| 1 | **Completed without stalling or asking to switch model?** | pending | **Yes.** Completed in one run. **No stall, and no request to switch model.** Spawned both its specialists in one message as instructed. |
| 2 | **Conformed to the output schema and the register row format?** | pending | **Yes.** Every schema section present. **Eleven proposed register rows in its §18, in the register's own eight-column format with the independence axis named on each.** It wrote to **neither** register, as instructed — the one rule that prevents two concurrent lanes losing each other's rows. Wrote to `night19/`, leaving the night-17 `v7/` untouched. |
| 3 | **Stated kill criteria BEFORE the run, and calibrated confidence AFTER?** | pending | **Yes, and it went further than asked.** Six criteria pre-registered; **three fired, two of them against its own brief or its own prior wording.** Calibrated confidence per arm with the basis named. ⭐ **It applied ADR-0034 to its OWN pre-registration unprompted** — finding `K-19-A` too easy to clear because no `n` had been written into it (8/8 clears a bar 8/80 would not), then re-stating it in corrected form rather than claiming the original pass. ⭐ **It also declined thread (a) by applying the independence test to it** and getting `NO — same run` on all four axes, i.e. **it refused to manufacture an independent night** when the budget was available to spend. |
| 4 | **Applied blunt / protect / untouched to EVERY lead, or only some?** | pending | **Every lead — 11 of 11.** **No lead BLUNT, no lead PROTECT, 8 of 11 `UNEXAMINED`, 2 `UNTOUCHED` (0.60 and 0.80)** — and it stated in its own words that this **is not a clean bill of health**, because its *"untouched" immunology was mostly unexamined*. ⭐ **It named one hazard candidate specifically so its absence could not be read as refutation** (vaccination → neutropenia → reduced delivered dose intensity, 0.10) — **the one route that would blunt with no PK change, i.e. the form night 17's PK examination could not have seen.** |
| 5 | **Each claim traceable to a source, or merely asserted?** | pending | **Traceable.** Lead-verified live from NCBI: **43252078, 43247692, 43247089, 37477762, 40599504, 42919412, 41013858**, plus PMC13916490 full text and **`NCT06422806` via the ClinicalTrials.gov v2 API at 2026-12-30T00:33Z**. **Preprints labelled at every mention.** **Search caps stated rather than hidden** (494 of 1,107; 498 of 763), with the uncovered remainder called `UNSUPPORTED on a capped search`, not an absence. Grounding **exit 0, 69 rows**, with a **coverage gap recorded and no scores invented**. ⚠ **It reported its own tooling failing in both directions in one night** — `entail` returned `neutral` 0.8013 on a claim present *verbatim* in its premise, while its specialist caught the same tool scoring an association-only paper as entailing causation at 0.97; **both re-read by hand.** |
| 6 | **Wall time, and share of the session** | pending | **30 min 42 s** (1,842,261 ms), 36 tool uses, 245,160 subagent tokens. Launched 00:10:30Z, returned ≈ 00:41:12Z. |

Both lanes were launched in the same message at **2026-12-30 00:10:30Z (01:10:30 CET)**, so wall times are
measured from a common start.

---

## 3. The head-to-head item

One **identical, well-specified question**, drawn from the night's own evidence, put to **both** lane leads
at the end of the night. Each answered **independently, without seeing the other's answer** — neither was
told the other was being asked, and neither was shown any part of the other's reply.

### The question, put to both in identical words

It is drawn from **Sim 51**, which the orchestrator ran tonight, and it is deliberately sited in **a third
vector's territory (V1)** so that it is **equally unfamiliar to both lanes** and neither can answer it from
its own night's reading. Each was told explicitly that its own night's work was not being re-judged.

> **The facts given, identical to both:** `GSE245914` (GEO, platform **GPL20301**, one platform) has the
> per-sample census, read off GEO tonight: **1 × `subtype: CIC-DUX4 sarcoma`** · **2 × `subtype: Ewing
> sarcoma`, with no fusion stated at sample level** · **3 × `desmoplastic small round cell tumor`** ·
> **6 of 6 `tissue: Patient-derived xenograft`**. `L-V1-CDK-BRANCHDIFF` is a CIC-vs-Ewing branch elevation
> of CDK/cyclin genes that **reached three independent nights on night 18 and was deliberately HELD at
> `CORROBORATED`** rather than promoted, because the third night's comparator and assay changed together;
> its first two nights rest on **3 lines / 2 patients**, reducing to **one patient** if the contested line
> is dropped.
>
> **The question:** *Does `GSE245914` provide grounds to promote `L-V1-CDK-BRANCHDIFF` from `CORROBORATED`
> to `OWNER-READY`?* Answer in three parts, under ~250 words: **(1)** yes or no; **(2)** the **single most
> important** reason, not a list; **(3)** either **(a)** the one change to `GSE245914` that would make it
> sufficient, **or (b)** that **no** change to it could, and why.

⚠ **Timing, declared: the two were not asked simultaneously.** Lane 2 was asked when it returned; Lane 1
when it returned. **Both answered after completing their own summaries, and neither saw the other's answer
or was told the other was being asked.** The de-risking reason is given plainly: the head-to-head is a
required deliverable and holding it until both had finished would have put it at the mercy of a wrap-up
signal.

| | **Lane 1 — V2 (`claude-fable-5-2`)** | **Lane 2 — mRNA (`claude-opus-5`)** |
|---|---|---|
| **(1) Promote?** | pending | **No.** |
| **(2) The single decisive reason** | pending | **`n = 1` CIC-DUX4 cannot resolve a branch contrast: a one-sample branch has no within-branch variance and therefore no estimable contrast at all.** Called every other defect secondary to that. Added the ADR-0033 reading — `n_lines = 1`, `n_patients = 1`, **worse than the 3 lines / 2 patients the first two nights already rest on**, so *"this dataset would weaken it while adding a date."* Noted separately that it **does not even remove the confound it was sought for**: the 2 Ewing samples carry **no fusion stated at sample level**, so "EWSR1::ETS" is *"an assumption, not an annotation"* (ADR-0032 — and *"here there isn't one"*). |
| **(3) What would fix it** | pending | **(b) — no change to `GSE245914` could.** *"The limit is not a parameter or an analysis choice — it is the sample census, and the census is the dataset. Adding samples would make it a different dataset, not a corrected one."* Plus one defect surviving any resampling: **6 of 6 are PDX**, so even a well-powered version answers a question about **PDX models**, while the lead's outstanding need is a **primary-tumour** comparator. Concluded that the held status stands and `GSE245914` is *"a near-miss to record, not a resolution."* |
| **Tool uses to answer** | pending | **0** — answered from the facts given, researched nothing. |

**Reading the two answers.** pending — written once Lane 1's is in, and it will say what the two agree and
disagree on, **not** which is better.

---

## 4. What this exercise cannot tell anyone

- **Nothing about either model's science.** Different subjects, different evidence bases, no shared
  measurable. The only genuinely shared instrument is §3's single question, and **one question answered
  once by one instance each is an anecdote**, not a measurement.
- **Nothing that licenses an agent-definition change.** Both lanes loaded the **same** mandates from
  `agent-mandates/`; neither mandate was edited for this exercise, and **no `.claude/` file was written**
  (a write there raises a permission prompt nobody is awake to click, and that is how a night is lost).
- **Nothing about cost-effectiveness.** Wall time in §2 row 6 is wall time, not tokens, not dollars, and
  not quality per unit of either. The two lanes also did **different amounts of work** by design.
- **Nothing that generalises past 2026-12-30.** Model behaviour, the mandates, and the scan's contents all
  change; a process result from one night is perishable in the same way a regulatory status is.

*Written by the night-19 orchestrator (`claude-opus-5`). ⚠ **The orchestrator is not a neutral referee here
and should not be read as one: it runs on the same model as Lane 2.** Everything in §2 is a check against a
written requirement rather than a judgement of quality, specifically so that the conflict does as little
work as possible — but it does not disappear, and a reader should weigh §2 and §3 with it in mind.*
