# Sim 48 — preserved code: the HLA-E / NKG2A escape-valve Boolean model

> **⚠ THIS IS A CODE-PRESERVATION DIRECTORY, NOT AN EXECUTED SIMULATION.**
>
> **The run was never reproduced.** Nothing here was executed by the session that placed it here, and no
> output in this directory has been checked against anything.
>
> **The numbers in the three CSVs are the abandoned branch's output. They are NOT catalog evidence**, they
> are not a result, and they must not be cited, quoted, ranked, or counted as a finding. Treat every value
> in them as the output of a program nobody in the current repository has run.
>
> **The leads are carried elsewhere.** The research content of this work lives in
> **`simulation-output/salvage-0001-v4-escape-valve-and-mitochondrial-layer.md` §2** (leads `S-A1`–`S-A6`),
> merged as PR #67 / commit `c447f3b`. **Read the leads there, not the CSVs here.** In particular, that
> file records that the branch's headline claim — that anti-NKG2A is load-bearing on a class-I-restoration
> arm — is **`EXAMINED — NEGATIVE` on the antigen-specific T-cell arm** (PMID 34201079), which is the
> opposite of what this model concluded. **The code is preserved; its conclusion is not endorsed.**
>
> Research simulation and hypothesis generation only. Not medical advice (`SCOPE.md`).

---

## Why this directory exists

The source branch `claude/firmware-replacement-vectors-W0sZM` (single commit `bed00d7`, 2026-06-06) was
never merged and never had a pull request opened, and is being deleted. Salvage 0001 harvested its research
content at disease level but deliberately did not carry its code, which left this script as the **only
copy** in existence. It is preserved here so that deleting the branch does not destroy work that would take
real effort to re-derive — **preserving the code, not the run.**

## Why the number changed from 07 to 48

The branch numbered itself `sims/07-hlae-escape-valve/`. **That slot is occupied on `main`** by
`sims/07-tumorigenesis-trajectory/`, an unrelated executed simulation, so the branch could never have been
merged as-numbered. **48 was the next unoccupied number** at the time of preservation. This renumbering is
the only change made to the material: no file content was edited.

## What is here, and what is not

| File | Bytes | sha256 |
|---|---|---|
| `hlae_escape_valve.py` | 15,021 | `200149ad05da0e477727b31d5ba0ac719abd070f9b8a4aaac41eb97ca19a1864` |
| `scan_coupling_on.csv` | 28,810 | `06acbf2da5c8c4b51bec15b635e3e72b3f29915423b9a079daf2ee2a46f3838a` |
| `scan_coupling_off.csv` | 28,810 | `571c86ae319d88332c236309c2f3d3bf6b2f74cc7a41489d9aa39f7c2b909e56` |
| `scan_b2mlost_coupling_on.csv` | 28,810 | `6ea2c709c45eda16ee0dc5d139ec9d9a108f13d07969d58b09adfb4eb7e06163` |

**All four digests are byte-identical to the ones the source branch recorded in its own `MANIFEST.md`**,
recomputed on the extracted bytes at preservation time (2026-12-29). That establishes the bytes travelled
intact; it establishes **nothing whatever** about whether the numbers inside them are right.

Each CSV is 512 data rows plus a header, one row per intervention combination, with columns
`intervention, n, Prolif, MHCI, HLA_E_surface, NKG2A_brake, NKG2D_L, DNAM_active, Tcell_kill, NK_kill,
ImmuneKill, Senescent, Cleared, TargetState`.

**Deliberately not carried from the branch directory:** `MANIFEST.md`, `RESULTS.md`, `summary.json` and
`entities.txt`. `RESULTS.md`'s content is superseded by the salvage file's §2, which states the same
material with current provenance, live-verified citations, and the examination states and alkylator calls
`RESULTS.md` predates. The sha256 table above reproduces the only part of `MANIFEST.md` that is still
load-bearing. The remainder is reachable from the source branch's git history for as long as that history
survives, and is reachable from the preserved commit `bed00d7` regardless.

## What the model was

A Boolean hypothesis generator, not a data analysis. It extends `sims/04-immune-state-model/` by making
HLA-E a **dynamic node coupled to classical class-I restoration** rather than the static favourable
parameter Sim 04 used, adds an anti-NKG2A lever and an interferon-free regulatory-T-cell-depletion lever,
applies the NKG2A brake to both the NK and the CD8 arms, and exhaustively scans the intervention space. It
is qualitative: route counts are combinatorial bookkeeping, **not probabilities and not effect sizes**.

Its only experimental-data anchor is inherited transitively from Sims 01/04 (GEO **GSE60740**); it
downloads nothing and invented no accession, value or compound.

## If anyone ever wants to run it

**Nobody has, since 2026-06-06. Expect it to need work, and do not assume a clean run means a valid one.**

```
.venv/bin/python sims/48-hlae-escape-valve-preserved-code/hlae_escape_valve.py
```

Known conditions, none of them tested at preservation time:

1. **Needs `pandas`**, and the interpreter must be the project venv (`.venv/bin/python`; from a worktree,
   the main checkout's venv) per CLAUDE.md §5.
2. **It loads Sim 04 at run time by relative path** — `importlib.util.spec_from_file_location` against
   `../04-immune-state-model/immune_state_model.py`, resolved from the script's own directory. Because this
   directory sits at the same depth under `sims/` as the original did, **the renumbering does not break that
   path**, and `sims/04-immune-state-model/immune_state_model.py` is present on `main` as of `c447f3b`.
3. **⚠ Its parity gate compares against Sim 04's current behaviour, and that is the real hazard.** The
   branch's gate asserts the extension reproduces Sim 04 identically with the coupling off, and the branch
   stated it "will fail loudly if Sim 04's logic drifts." **Whether Sim 04 has drifted since 2026-06-06 was
   never tested**, here or by Salvage 0001. A parity failure therefore means "Sim 04 changed, or this script
   is wrong, and you do not yet know which."
4. **A run would be a new simulation and needs the full ADR-0009 / ADR-0030 treatment** — declared
   estimator and thresholds before the run, a `MANIFEST.md`, a `RESULTS.md` with honest limitations,
   `entities.txt` and grounding, a row in `sims/00-INDEX.md`, and a `findings-ranking.md` row in the same
   change. **Do not overwrite the CSVs in place**: a fresh run writes a fresh directory, so that the
   preserved 2026-06-06 bytes stay distinguishable from anything produced later.
5. **Do not reconcile its output with anything.** No reconciliation against Sim 04, the salvage file, the
   leads register or `findings-ranking.md` has been attempted, and none was asked for. If a future run
   produces different numbers from the CSVs here, that is **not** by itself a finding about either.

## Provenance

- **Source branch:** `claude/firmware-replacement-vectors-W0sZM`, commit `bed00d7906acd439054f659ff6f06226a5587d31`, 2026-06-06.
- **Original path:** `sims/07-hlae-escape-valve/`.
- **Preserved:** 2026-12-29, by extraction with `git show` from the fetched branch. The branch was **not**
  merged, rebased or cherry-picked.
- **Research content:** `simulation-output/salvage-0001-v4-escape-valve-and-mitochondrial-layer.md` §2
  (PR #67, commit `c447f3b`).
- **Tier 3** (contributor/LLM-facing) under CLAUDE.md §8, with a row in `sims/00-INDEX.md`.
