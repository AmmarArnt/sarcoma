# ADR-0039 — A perishable cell in a RETAINED protocol version is corrected FORWARD, never in place

**Status:** Accepted
**Date:** 2026-12-31 (night 21)
**Supersedes:** nothing. **Extends:** ADR-0022 (era tags; *"existing artifacts are not retrofitted"*),
golden rule 1 (regulatory / trial / safety status is **perishable** and verified live, never carried
across sessions), ADR-0013 (trial-attrition reason codes) and ADR-0025 §1 (a defect is recorded beside
the corrected text, not edited away).
**Raised by:** the **orchestrator** on night 21, from a stale trial-status cell found while executing the
night's own flagged trial-status checks.

> Research and hypothesis generation only. Nothing in this ADR is a treatment, testing or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`). Trial records are read solely
> to say which disease and which molecular subtype a trial enrols.

---

## 1. Context — two rules this project already holds, which collided for the first time

**Rule A, from ADR-0022 and the versioned-catalog convention:** `protocol-v5.md` is the headline Era-B
catalog; **`protocol-v1..v4` are retained in their Era-A framing on purpose**, and *"existing artifacts
are not retrofitted."* Nothing overwrites an earlier protocol version. The history **is** the deliverable,
for the same reason `leads-register.md` appends rather than replaces.

**Rule B, golden rule 1:** **regulatory, trial and safety status is perishable.** It is verified live
every session and never inherited. A stale status word is not a stylistic blemish — it is the class of
error most likely to mislead a clinician reading a catalog file.

**The collision, night 21.** `protocol-v3.md` §202 carries **`NCT02389244`** (REGOBONE Cohort E,
regorafenib, one of very few trials to name this entity) as **`ACTIVE_NOT_RECRUITING`, results NOT posted
(verified 2026-06-13)**. Re-queried live from the ClinicalTrials.gov v2 API on 2026-12-31, HTTP 200, it is
**`COMPLETED`** — actual completion **2025-09-03**, actual enrolment **163**, `hasResults` **false**.

So one cell in a retained artifact is **wrong by Rule B** and **unfixable by Rule A**. Before tonight the
project had no stated answer, and the two available moves were both bad: edit a superseded version (making
the Era-A record unauditable and setting the precedent that retained versions are mutable), or leave a
wrong perishable fact in a catalog file and say nothing.

---

## 2. The decision

> **A perishable cell inside a retained, superseded artifact is NEVER edited in place. It is corrected
> FORWARD — in `findings-ranking.md`, in the night's evidence-refresh artifact and in the register — and
> the retained version is left exactly as it was.**
>
> **And the general consequence is stated once, here, rather than re-discovered per file: EVERY PERISHABLE
> CELL IN EVERY RETAINED ERA-A ARTIFACT IS STALE BY DEFAULT.** A reader must assume so. Re-verify live or
> do not quote it.

Concretely, from night 21 onward:

1. **Identify what is perishable.** Trial status, recruitment state, enrolment counts, results-posted
   flags, regulatory approval and withdrawal status, retraction and correction status, feasibility bands
   derived from any of these. **Mechanism, tier and reasoning are NOT perishable** and this ADR does not
   touch them.
2. **Never edit the retained artifact.** Not the cell, not a footnote inside it, not a dated note beside
   it. The version is a record of what was believed and when.
3. **Correct forward, in three places.** A row in **`findings-ranking.md`** stating the live value, the
   stale value and the file that carries it; an entry in the night's **evidence-refresh** artifact with
   the API read and its timestamp; and a **`leads-register.md`** row if the correction bears on a lead.
   The forward correction must name the stale file and section so the next reader can get from one to the
   other.
4. ⚠ **Separate the STATUS WORD from the SUBSTANTIVE READING, and check whether the reading survives.**
   This is the half most easily skipped and it is where the value is. Night 21's instance: the status word
   changed (`ACTIVE_NOT_RECRUITING` → `COMPLETED`) and **the substantive reading did not** — results are
   still unposted, so the cell's actual content, *"results-pending, NOT R1/R2, not negative"*, remains
   true and becomes **sharper**: an `R0` **reporting** failure, now ~16 months after an ACTUAL completion
   date. **A status change is not automatically a finding change, and conflating them manufactures news.**
5. **If the headline version carries the same fact, FIX IT THERE.** This ADR protects **superseded**
   versions only. `protocol-v5.md` and every live layer are corrected normally and in place. ✅ On night 21
   `protocol-v5.md` carried nothing on this drug, which is why no in-place edit was needed — **that was
   checked, not assumed.**

---

## 3. Consequences

- **For current rules:** `CLAUDE.md` §1's *"Headline catalog: `protocol-v5.md` (Era B; v1–v4 retained in
  Era-A framing)"* now has a stated handling for the case where a retained version's perishable fact goes
  stale. No golden rule changes; this is a convention under golden rule 1 and ADR-0022.
- **For future sessions:** a lane that finds a stale perishable cell in `protocol-v1..v4` has an answer and
  does not need to ask or improvise. It also **does not get to count the correction as a finding** — a
  registry status is `Established` tier and confers no night toward any promotion.
- **New obligation, and it is small:** a forward correction must **name the stale file and section**.
  A correction that cannot be traced back to what it corrects is nearly worthless.
- **Honest trade-off:** the retained versions will accumulate wrong perishable cells over time, and a
  reader who opens `protocol-v3.md` without reading this ADR will meet one. That is accepted, because the
  alternative — mutable version history — is worse, and because the general warning in §2 ("stale by
  default") is the mitigation. ⚠ **It is a real cost, not a cost-free decision.**
- **What this explicitly does NOT do:** it does not license leaving a stale fact anywhere **live**; it does
  not apply to `CASE-BASELINE.md` (a Tier-1 file, corrected in place with the original preserved — night
  20's precedent); it does not apply to layers, registers or the headline protocol; and it says nothing
  about **mechanism** content in retained versions, which ADR-0022 already covers.

---

## 4. Alternatives considered

| Alternative | Why not chosen |
|---|---|
| **Edit `protocol-v3.md` in place with a dated note** | It makes the Era-A record unauditable and sets the precedent that retained versions are mutable. Once one cell is edited, no later reader can tell which cells are original. **The never-overwrite-a-version convention is load-bearing** and a trial status is a poor reason to spend it. |
| **Leave it and say nothing** | A wrong perishable fact in a catalog file is exactly the error class golden rule 1 exists to prevent, and silence would make the next night re-discover it. |
| **Add a blanket "this version may be stale" banner to each retained protocol and stop there** | ⚠ **Considered seriously and partly adopted** — §2's "stale by default" sentence is that banner, stated once here. Rejected as a *complete* answer because a banner tells a reader to distrust everything without telling them what is actually true; the forward correction does. **A banner alone converts a specific, fixable defect into generalised doubt.** |
| **Rewrite the retained protocols as a one-off "status refresh" pass** | It is Rule A's violation at scale, it would consume a night, and it would have to be redone every time any status moves. |
| **Mint no ADR and record the decision only in the night's handoff** | This is a **convention that binds future nights**, which `CLAUDE.md` §8 says is exactly what an ADR is for. A handoff sentence is where night 20's Sim-50 defect came from — a rule recorded only in prose gets contradicted. |
