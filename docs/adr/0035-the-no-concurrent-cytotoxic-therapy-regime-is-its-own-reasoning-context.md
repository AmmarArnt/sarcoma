# ADR-0035 — The no-concurrent-cytotoxic-therapy regime is its own reasoning context

**Status:** Accepted
**Date:** 2026-12-29
**Supersedes:** **nothing.** This is a **salvage**, not the original decision. The branch it is harvested
from (`claude/sarcoma-mitochondria-theory-liki8d`, 2026-09-17) numbered its own decisions **ADR-0023** and
**ADR-0024**, which were **already taken on `main`** by unrelated decisions (agent models / run versioning /
grounding portability, and the research-assist model layer). Those two ADR texts are **not carried**, were
never merged, and are not superseded by this one — they were never in force. This ADR takes the next free
number and records only the part of them that survives at disease level.
**Extends:** ADR-0005 (host-biology modifier layer), ADR-0020 (symmetric lane and the `[VERIFY]` gate),
ADR-0021 (chemo-response / cell-state layer and the persister-reservoir spine).
**Constrained by:** **`SCOPE.md` §4 and ADR-0028**, which postdate the originating branch and which this
ADR exists partly to enforce.
**Raised by:** `simulation-output/salvage-0001-v4-escape-valve-and-mitochondrial-layer.md` §5, which
harvested two unmerged branches and found that one of them had done real work inside a regime the framework
had never modelled — wrapped in a person-directed framing that `SCOPE.md` forbids.

> Research and hypothesis generation only. Nothing in this ADR is a treatment, testing, dietary or dosing
> recommendation, and nothing in it is about any individual (`SCOPE.md`).

---

## 1. The decision

> **Host-directed and dietary reasoning in this disease must state which therapy regime it assumes, because
> the framework's dominant safety gate behaves differently in each. A claim about a disease state in which
> no cytotoxic therapy is being given is a different claim from one about a state in which it is, and the
> two are not interchangeable.**
>
> **This is a statement about which constraints apply to a disease state. It is NOT, and may never become, a
> statement about when any person should do anything.**

Four consequences follow, and any output in this lane states which of them it is relying on.

1. **The chemotherapy-interaction gate is regime-conditional, not withdrawn.** Where no cytotoxic therapy
   is being given, the VDC/IE interaction screen of golden rule 7 and the `sarcoma-chemo-interactions`
   skill — CYP3A4 and P-glycoprotein competition, and the antioxidant-versus-reactive-oxygen-species-
   dependent-chemotherapy conflict — are **not live**. They **re-engage in full the moment any cytotoxic
   therapy is given.** An output that relies on the gate being dormant **says so explicitly**, so that the
   dependency is visible rather than inherited silently.
2. **Combination-only evidence does not transfer into a monotherapy regime.** Most of the promising
   literature in the host-directed space is combination data — fasting-mimicking plus chemotherapy,
   ketogenic plus checkpoint blockade, omega-3 plus drug. Golden rule 5's *"was it tested as monotherapy?"*
   therefore cuts **against** the candidates this lane itself proposes, and that must be stated rather than
   left for a reader to notice.
3. **Chronic-exposure risk replaces acute-interaction risk.** The hazard class changes: a sustained exposure
   in a wrong direction is not the same risk as a short one, and it is the class this regime admits. This is
   why a **wrong-signed register** belongs in the lane at all.
4. **The antioxidant-versus-residual-disease conflict stays live, and arguably becomes more relevant** —
   residual disease is the regime's defining feature, so the half of that standing conflict which concerns
   residual disease rather than concurrent chemotherapy is the half that applies.

### What this ADR explicitly does not license

- **It is not a timing rule.** `SCOPE.md` §4 forbids recommending that an intervention be timed to any
  person's treatment window. General claims about when, mechanistically, a window opens or closes in this
  disease are in scope; telling anyone when to act is not, and naming a regime is not the same as naming a
  moment.
- **It is not a fifth vector** (golden rule 8). It conditions V1, V2 and V4 reasoning and sits under the
  host-biology layer; it is not a new attack vector and generates no new team.
- **It does not raise any lead's evidence tier.** A reasoning-context claim is `Theoretical` and rests on
  this repository's own rules rather than on transfer from another tumour. Its confidence should be read as
  a claim about which constraints apply, not as a biological one.
- **It does not permit assessing any individual's concurrent regimen** (`SCOPE.md` §1). Observing that a
  gate is dormant in a regime is not an interaction check, and may not be converted into one.

---

## 2. Context

Every host-directed and dietary artifact in this repository was written under an implicit concurrent-therapy
assumption. ADR-0005's host-biology layer, golden rule 7 and the `sarcoma-chemo-interactions` skill all
exist to catch a candidate compound colliding with the VDC/IE backbone. That is the right default — it is the
regime in which the most harm is available — but it was never labelled as a default, so nothing in the
framework distinguished "this compound is dangerous" from "this compound is dangerous *alongside
ifosfamide*". Those are different claims with different scopes, and the distinction matters most precisely
where this disease spends the time between courses of therapy.

The 2026-09-17 branch noticed this and modelled the second regime. It also wrapped the result around a named
individual's monitoring state, proposed staged moves for that person, and in places timed interventions to a
treatment window — all of which `SCOPE.md` §4 and ADR-0028, both of which postdate it, place permanently out
of scope. The branch was never merged and never had a pull request opened.

The salvage therefore faced a question the framework had no rule for: what to do when out-of-scope framing
is wrapped around in-scope reasoning. The answer taken, and recorded here, is that **the regime distinction
is a property of the disease and survives; the direction to a person is not and does not.**

## 3. Decision

Adopt the four-part regime-conditionality rule in §1 as a standing constraint on host-directed and dietary
reasoning, and record the salvaged material as a **Tier 2** researcher-facing layer at
`simulation-output/salvage-0001-v4-escape-valve-and-mitochondrial-layer.md`.

Three accompanying conventions are adopted with it, because the salvage could not have been written without
them and future salvages will need them:

1. **`UNEXAMINED` and `UNSUPPORTED` are separate states and are reported separately.** A claim nobody has
   looked at is not a claim that failed, and a claim with no source is not a claim that was disproved. Any
   artifact that carries harvested or inherited material **keeps these apart explicitly**, so that a reader
   can tell a disproof from a gap. `EXAMINED — NEGATIVE`, `EXAMINED — PARTIAL` and `ALREADY STANDING` are
   the other three states the salvage needed.
2. **Every carried lead states its effect on the recorded alkylator response** — **BLUNTS**, **PROTECTS**,
   or **UNTOUCHED**, split into acute killing and durability where those differ, following the convention
   already used in `v3-hot-patching/v7/synthetic-lethality.md` §3.5. **A lead that would blunt the response
   is reported as a hazard however good its own mechanism looks.** The recorded response — >95% necrosis to
   first-line VDC/IE and a complete radiographic response of the relapsed lung nodules to four cycles of
   ifosfamide — is the most robust observation the project has, and a lead that works against it is making a
   trade the catalog must see.
3. **Harvesting is a verification pass, not a transcription pass.** Where an inherited assertion can be
   settled against the literature, it is settled before it is marked unsupported. In this salvage that
   discipline reversed two of the salvage's own corrections, reclassified a branch's headline lead from
   unexamined to negative using a paper already cited in this repository for a different purpose, converted
   two sourceless mechanistic assertions into verified ones, and corrected a model attribution — and it left
   exactly one claim genuinely unsupported after looking. **An inherited claim marked unsupported without a
   search is a claim that was not checked.**

## 4. Consequences

- **CLAUDE.md:** no golden rule changes. Rule 7's scope becomes regime-conditional as described in §1(1),
  which is a clarification of when it fires rather than a change to what it says.
- **`host-biology-modifier-layer.md` (ADR-0005):** its physical-activity row's **outcome** tier is out of
  date — phase-3 randomised recurrence evidence now exists in colon cancer (PMID 40450658, verified
  2026-12-29), where the row still reads `Mechanistic` for outcome. Per the Era-A preservation rule the row
  must be **annotated, not rewritten**, and the row's "not sarcoma" caveat stands unchanged. That edit is
  **proposed, not made**, in the salvage's pull-request register block.
- **For future sessions:** any new host-directed or dietary output names its regime. Any future salvage of
  unmerged or pre-`SCOPE.md` work follows §3's three conventions, and restates person-directed material at
  disease level or drops it and records the drop.
- **What it costs, honestly.** The lane it opens is the thinnest-evidenced in the repository — no sarcoma
  recurrence-outcome evidence exists for anything in it, its strongest item transfers from colon cancer at
  **P3**, and the reservoir premise much of it rests on is `Low`-confidence **P4** with no sarcoma model.
  Naming the regime makes that lane legible; it does not make it strong, and this ADR should not be cited as
  though it had.
- **The risk it creates, named.** A regime labelled "the interaction gate is dormant here" is a regime a
  reader could mistake for permission. It is not. The gate being dormant is a statement about which
  *analytical* constraint applies; it says nothing about whether any intervention is wise, and §1's
  non-licence list exists to keep that boundary visible. Every output in this lane carries the standing
  statement that nothing in it is medical advice and that every item belongs to a treating team.

## 5. Alternatives considered

- **Drop the second branch entirely as person-directed.** Defensible — the framing is out of scope on its
  face. Rejected because the regime distinction, the wrong-signed register's mechanism, and a phase-3
  recurrence result are all disease-level facts that do not depend on the framing, and discarding them
  would lose real content to a presentational problem. The person-directed material itself **was** dropped
  (`salvage-0001` §6).
- **Record it as a fifth vector or a new team.** Rejected: golden rule 8 fixes the four vectors, and this
  conditions existing reasoning rather than attacking the tumour by a new route.
- **Re-use the branch's own ADR numbers 0023 and 0024.** Rejected: both are occupied on `main` by unrelated
  accepted decisions, ADRs are append-only, and renumbering history to accommodate an unmerged branch would
  break the one property the ADR log has.
- **Fold the regime rule into ADR-0005 as an amendment.** Rejected: ADR-0005 is an Era-A artifact and the
  preservation rule says it is annotated rather than rewritten. A new ADR that points at it is the
  convention the log already uses.
- **Write the salvage without the alkylator axis**, as the branches did. Rejected, and this is the change
  with the most consequence: without that column, two of the salvage's leads — a high-Directness Ewing
  metabolic dependency and the arrest half of the first branch's headline immune package — read as
  attractive rather than as hazards to the one response this phenotype has twice demonstrated.
