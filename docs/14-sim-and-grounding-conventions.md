# 14 — Simulation, grounding, and research-assist conventions

**Tier 3 (contributor / LLM).** These were `CLAUDE.md` §4, §5 and §5b until 2026-12-28, when they were
moved here so they are read when a sim is actually being written instead of being re-sent on every
request of every subagent. **The content is unchanged.**

`CLAUDE.md` §5 keeps the non-negotiables (real data only, report the failure, never invent, and the list
of provenance ADRs to read). Everything below is the procedure.

## 4. Running the Python simulations

Interpreter: the repo venv at `.venv/bin/python` (from a git worktree, the main checkout's venv). It has
pandas, numpy, scipy, networkx, requests, GEOparse, `openmed`, and `torch`/`transformers` (the
ADR-0024 research-assist layer). `scripts/openmed_ner.py`, `scripts/research_models.py`,
`scripts/pubmed_fetch.py` and `scripts/dispatch.py` find the venv themselves.

Each sim is run as `.venv/bin/python sims/NN-*/<script>.py`; `sims/00-INDEX.md` lists them with their
convergent findings.

Conventions for a new sim:
- **Real data only.** Cache raw downloads under the sim's own `data/` (gitignored) and write a
  `MANIFEST.md` with source URLs, accession IDs, access date, and sha256. Never invent a dataset, accession,
  gene-effect value, or compound — if a download or API fails, report the failure.
- **Remote-range access (ADR-0027).** Reading a remote **bigWig** (`pyBigWig`) or **TileDB-SOMA** store
  (`cellxgene-census`) by HTTP range request **counts as real data** — prefer it to downloading tens of GB
  to query a few loci. When no whole file is downloaded there is **no sha256 to give**: record a
  **served-object fingerprint** instead (exact per-sample URL + the header read from the remote object +
  access date) and **state explicitly that no whole-file checksum was computed and why**. A manifest that
  silently omits sha256 is non-compliant; one that explains its absence is compliant. **Never copy a
  checksum from a landing page** — that asserts bytes this session never received. **Pin versioned stores
  to a resolved version**, never an alias (`census_version="2025-11-08"`, not `"stable"`). Declare the
  normalisation where no input/control track exists, and what it fails to control for.
- **If you install into the shared venv, re-verify the toolchain in the same session** and record the
  result (ADR-0027): `scripts/openmed_ner.py --check` and `scripts/research_models.py check`.
  `cellxgene-census` downgraded **pandas 3.0.3 → 2.3.3**; both entry points were re-checked (exit 0).
- **Declare the free choices before the run (ADR-0030).** Any number a later night is expected to
  reproduce must state **in the script, before the computation** — (1) the **estimator**: every
  aggregation and contrast statistic *by name* (`median` or `mean`, and over what grouping), not just the
  formula; (2) **every threshold** with the anchor it was calibrated against; (3) the **assay detection
  floor** and what the script does with values at or below it. A number whose estimator is implicit in the
  code is not a reproducible quantity. And when a reproduction gate **fails**, do not conclude the earlier
  figure is wrong until you have checked the two nights computed the **same** quantity — where the free
  choices are enumerable, enumerate them (Sim 30: `median`/`median` reproduced night 8's four cells to
  within 0.008 where `mean`/`mean` matched 0/4). Declaring is provenance, not robustness: where the choice
  moves a conclusion, report that as its own finding.
  **A pseudocount is part of the contrast statistic (clarification, 2026-12-25, night 11).** ADR-0030 §1
  already covers it, but this lane did not read it that way: Sim 29 used `+1`, Sim 32 declared `+0.5`, and
  the same *ENPP3* comparison reads **−6.673 vs −7.419**. The divergence is largest exactly where a
  branch-*absence* claim is made, because it scales with how close the suppressed group sits to zero. Write
  `log2((med_A + 0.5)/(med_B + 0.5))`, never "log₂ fold change" — and a differing pseudocount is **a
  different quantity, not a failed reproduction**.
- **Check a pre-registered criterion against the defect it was written for (ADR-0034, 2026-12-29).**
  ADR-0030 makes a run **reproducible**; it says nothing about whether the quantity is the **right** one.
  So every criterion states **which defect it would catch**, not merely what fires it — and **where the
  lane already has a recorded instance of that defect, state whether the criterion would have fired on
  it.** **A criterion the known instance would have PASSED is mis-specified, and its non-firing is
  reported at near-zero confidence rather than as a clean result.** Sim 45's worked example: `K-45-B2`
  asked whether any cached accession carrying a perturbation arm is **unmentioned** in a `RESULTS.md`,
  did not fire — and `GSE60740` **was** mentioned, by Sims 19/29/32, on the very night its `IB120` arm
  went unread, so the motivating instance passes the test. Reported at **0.15**. A satisfied-but-
  mis-specified criterion is **recorded, not deleted** (ADR-0025 §1). This is the mirror of the
  evaluate-the-adequacy-gate-first rule: **a gate can be too easy to clear as well as impossible**, and
  clearing an easy one is reported as weakly as failing an impossible one.
- **Name the assay that measured the cohort (ADR-0031, 2026-12-27).** Not "the 27 Ewing lines" but "the
  27 Ewing lines **in the DepMap 24Q4 CRISPR matrix**". Any claim joining two assays must report
  **`n_both`** — the number of lines in which *both* things were measured — and that, not the larger
  cohort, is the n the claim rests on. Every sim defining a cohort **enumerates its assay coverage in
  `MANIFEST.md`** (one row per subtype; columns labelled / assay-A / assay-B / both). Sim 40 found the
  lane's **expression** Ewing cohort (24 lines) and its **CRISPR** Ewing cohort (27 lines) **share only
  17 lines**, and that 17 of the 51 lines DepMap labels *Ewing Sarcoma* have neither assay — so
  "GPX4 is a dependency in 27/27 Ewing lines **and those are the CD99-high lines**" joins two different
  sets. **A provenance rule, not a statistical one**: it does *not* require restricting to the
  intersection, and existing artifacts are **not** retrofitted.
- **Name the RESOURCE that assigned the label, and check whether the resources agree (ADR-0032,
  2026-12-27).** ADR-0031 makes you name the **assay**; it does not make you name the **annotator**, and
  a disease label is an annotation with a provider, not a measurement. Write *"the 3 lines DepMap 24Q4
  `Model.csv` labels `CIC-DUX4 Sarcoma` in `OncotreeSubtype`"*. **For any branch with `n ≤ 5`,
  cross-check every member against a second resource by RRID** — Cellosaurus is the cheap default, one
  HTTP call per line — and **record the result per line in `MANIFEST.md`, agreement included.** Sim 41
  found **DepMap labels `ACH-000772` / RRID `CVCL_1754` `CIC-DUX4 Sarcoma` while Cellosaurus labels the
  same RRID Rhabdomyosarcoma** — one third of the CIC-DUX4 branch, on **the atypical member of the n = 3
  group**, which is **the only one of the three with any third-party data** (`CVCL_YL54` and `CVCL_YL55`
  are cross-referenced to DepMap and Wikidata only). **A disagreement is carried in the sentence that
  states the claim, never in a footnote, and is never resolved by assertion** — name the searches run
  and the sources not searched (ADR-0026). Like ADR-0031 this is **provenance, not statistics**: it does
  **not** require excluding a contested line, does **not** turn an n = 3 result into n = 2, and existing
  artifacts are **not** retrofitted.
  **Where a disagreement can be put to a cheap, PRE-REGISTERED discharge criterion, do that rather than
  carrying it indefinitely** — write the criterion and its two outcomes down *before* the lookup, run the
  adequacy gate first, and report the outcome as declared. Sim 41's worked example: DepMap's own fusion
  table was asked whether it carries the junction, it does (`ACH-000772` → `CIC--DUX4`), and the conflict
  is **discharged in DepMap's favour but not resolved** — a check inside the disputed resource is not
  independent of it. **And read an ABSENT fusion call as almost nothing**: the same table misses the
  junction in `ACH-002795`, which PMID 31898195 founds as patient-derived CIC-DUX4 (PMID 24950227 —
  short-read callers fail on CIC::DUX4).
- Write `RESULTS.md` (real numbers + honest limitations), `entities.txt`, and `grounding.tsv` (§5).
- Add a row to `sims/00-INDEX.md` and update `findings-ranking.md` in the same change when the result is
  worth comparing (ADR-0009).
- Isolate experimental runs in a worktree: `git worktree add -b sim-<topic> ../sarcoma-<topic> <base>`.


## 5. Grounding with OpenMed NER

Every agent and sim grounds the biomedical entities it names (genes, drugs, diseases) with OpenMed NER
before finalizing — confirming the names are recognized biomedical terms. Grounding is **not**
fact-checking: it cannot tell you a drug was withdrawn or a trial closed (use `docs/09` for that), and it is
not evidence tiering.

```bash
python scripts/openmed_ner.py --list-teams                 # team -> model map (also docs/07)
python scripts/openmed_ner.py --check                      # can grounding run here?
python scripts/openmed_ner.py --team v3-synthetic-lethality \
    --text-file sims/02-dependency-mining/entities.txt --format tsv > grounding.tsv
```

Pick the `--team` whose models fit the entity types (genes/proteins → `v3-synthetic-lethality`;
drugs+genes → `v1-lead`; immune → `v4-lead`) and note any entity NER did not recognize. The CLI is
offline-first (cached weights never touch the Hub) and auto-selects MLX or PyTorch. **Exit code 3** means
the weights aren't cached and huggingface.co is unreachable (typical in network-restricted cloud
sessions): record grounding as `NOT RUN` with the reason, as in
`sims/10-chemoresponse-cellstate/grounding.tsv`, and never invent scores. Fixes are in `docs/07`.

## 5b. Research-assist models (retrieval / dedupe / entailment) — ADR-0024

A second model layer answers **navigation** questions, where §5 answers "is this a real term?" Registry,
per-team mapping and the full boundary are in **`docs/12-research-assist-models.md`**; validated in
`sims/11-literature-triage-retrieval/`.

```bash
python scripts/research_models.py list-models          # models / tasks / teams
python scripts/research_models.py check --team v3-lead # runnable here?
python scripts/pubmed_fetch.py --query '("CIC::DUX4") AND (p300 OR CBP)' \
    --retmax 500 --require-abstract --out /tmp/hits.jsonl   # REAL PMIDs, live
python scripts/research_models.py rank --query "<the question>" \
    --candidates /tmp/hits.jsonl --rerank --top 20
```

| Task | Use it for |
|---|---|
| `rank` | which abstract to read first (evidence-refresh lane, ADR-0020) — **fetch wide, rank deep**, always `--rerank` |
| `dedupe` | two vectors reporting one finding (orchestrator intake) |
| `similar` | is a finding already in `findings-ranking.md` (ADR-0009 maintenance) |
| `transfer` | topical proximity to the case — a reading-order **prior**, never a Directness rung |
| `entail` | does the cited source support, ignore or **contradict** the draft claim |

**The boundary (non-negotiable).** A similarity/relevance/entailment score is **not** an evidence tier, not
a citation, not a verification, not a confidence, and not a P0–P4 rung. **A high entailment score never
clears a `[VERIFY]` tag; only reading the live source does.** This layer is blind to perishable facts and
is **tooling, not a fifth vector** (golden rule 8). Exit code 3 → record **NOT RUN** and continue, exactly
as for grounding. `pubmed_fetch.py` writes nothing on failure, so a partial pool is never reused as whole.

Use `pubmed_fetch.py` whenever a PMID needs to exist: every record it emits came from NCBI this run, which
is the one real defence against golden rule 1.


