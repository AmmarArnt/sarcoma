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


> **Read this file first, then that night's new archive.org input.** Then read
> `CASE-BASELINE.md` (the canonical Era-B case) before doing anything else.
>
> Companion file: **`handoff/input-triage.md`** — the running log of which external inputs were
> ingested, excluded, and why. Check it before researching a new input so a rejection is not
> re-litigated.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**

**Workspace:** `/Users/ammararnautovic/orca/workspaces/sarcoma/nightly-research` (git worktree)
**Branch:** `AmmarArnt/nightly-research` · **write access granted (mandate item 1)** — commit and open PRs
without asking. **You own any PR you open until it is ready; only the owner approves or merges.**
**Interpreter:** `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (worktrees have no venv of their own)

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

- `CASE-BASELINE.md` first. The driver is **genuinely unresolved** (D4 phenocopy 0.386 > D1 cryptic
  CIC-DUX4 0.264). Never default to CIC-DUX4 biology; equally, **never state "it is not CIC-DUX4"** —
  cryptic CIC-DUX4 still holds ~26%, and CIC break-apart FISH has a documented high false-negative rate.
- Reuse existing artifacts before spawning anything (`CLAUDE.md` §0 has the question → artifact table).
  Re-running the full multi-agent cycle is slow, expensive and almost never what the question needs.
- Era-A artifacts (2026-06-02 → 2026-08-01) are **preserved, not rewritten**; `CASE-BASELINE.md` §5 is the
  translation table. Write a *new* dated artifact rather than clobbering.
- No fabricated citations, ever. Tier every claim. Perishable regulatory/trial status must be re-verified
  live and date-stamped — never carried across sessions unchecked.
- Four attack vectors are fixed (V1–V4). New topics are supplementary teams, never a fifth vector.
