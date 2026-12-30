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
| 1 | **Completed without stalling or asking to switch model?** | pending | pending |
| 2 | **Conformed to the output schema and the register row format?** | pending | pending |
| 3 | **Stated kill criteria BEFORE the run, and calibrated confidence AFTER?** | pending | pending |
| 4 | **Applied blunt / protect / untouched to EVERY lead, or only some?** | pending | pending |
| 5 | **Each claim traceable to a source, or merely asserted?** | pending | pending |
| 6 | **Wall time, and share of the session** | pending | pending |

Both lanes were launched in the same message at **2026-12-30 00:10:30Z (01:10:30 CET)**, so wall times are
measured from a common start.

---

## 3. The head-to-head item

One **identical, well-specified question**, drawn from the night's own evidence, put to **both** lane leads
at the end of the night. Each answered **independently, without seeing the other's answer** — neither was
told the other was being asked, and neither was shown any part of the other's reply.

**The question:** *pending — it is drawn from tonight's own evidence and is written only once both lanes
have returned, so that it is a real question about the night rather than one chosen to flatter an answer.*

| | **Lane 1 — V2 (`claude-fable-5-2`)** | **Lane 2 — mRNA (`claude-opus-5`)** |
|---|---|---|
| **Answer** | pending | pending |

**Reading the two answers.** pending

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
