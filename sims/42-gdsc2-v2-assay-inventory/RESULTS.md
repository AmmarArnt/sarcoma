# RESULTS — Sim 42: what GDSC2 does and does not screen, for V2's forward hypotheses

**Night 16 · 2026-12-27 · V2 (Compiler Protection) lane.** Read `MANIFEST.md` first — every free choice
was declared in the script docstring before the file was opened, and **this sim computes no statistic.**

> **Research simulation / hypothesis generation only. Not medical advice.** Nothing here is a claim about
> this disease; it is a claim about a **resource**. It therefore carries **no evidence tier**, and nothing
> can be acted on from it.

## Adequacy gate — evaluated first, PASSED

`DRUG_NAME` / `PATHWAY_NAME` / `SANGER_MODEL_ID` all present. **242,036 rows · 286 unique drugs · 969
unique models.**

## The two findings

### 1. GDSC2 contains no ferroptosis agent at all — 0 of 7

| Keyword | Result |
|---|---|
| `rsl3`, `ml162`, `ml210`, `erastin`, `ferrostatin`, `liproxstatin`, `fin56` | **ABSENT, all seven** |

**Why it matters.** `CASE-BASELINE.md` §4 models the relapse-seeding compartment as a **GPX4-dependent
drug-tolerant persister reservoir**, and V2's two sharpest forward hypotheses (`FH-1` lipophilic
antioxidant → reservoir protection; `FH-2` omega-3 membrane enrichment → reservoir sensitisation) both need
a ferroptosis-sensitivity readout. **They are not runnable in GDSC2.** Combined with the blocks named in
`MANIFEST.md`, **this is a named BLOCK with its search enumerated, not an absence** (ADR-0026) — six
resources were **not** searched and are listed.

**Confidence 1.00** that GDSC2 release 8.5 contains none of the seven: it is an enumeration of a file, not
an inference. **Confidence 0.00** in any statement of the form "no public ferroptosis screen exists" — that
is not what was checked.

### 2. Only one of the five VDC/IE backbone agents is in GDSC2 — and it is a prodrug a plate cannot activate

| Backbone agent | In GDSC2 release 8.5 | `n` models | `PATHWAY_NAME` |
|---|---|---|---|
| Cyclophosphamide | **PRESENT** | 957 | `DNA replication` |
| Doxorubicin | **ABSENT** | — | — |
| Etoposide | **ABSENT** | — | — |
| Ifosfamide | **ABSENT** | — | — |
| Vincristine | **ABSENT** | — | — |

**Why it matters, and it generalises an existing register row.** Register row `L-V4-FHV1` records the
ifosfamide arm as `STALLED` with the block **re-characterised**: *no plate can activate ifosfamide; it
needs a system with hepatic metabolism.* This inventory corroborates that from an **independent resource**
and extends it in a way the row did not state: **four of the five backbone agents are absent from GDSC2 for
a different and more mundane reason — they are simply not screened** — and **the one that is present
(cyclophosphamide) shares ifosfamide's oxazaphosphorine activation requirement**, so its GDSC2 numbers
inherit the same prodrug problem. In NCI-60, cyclophosphamide read **+0.0268, p = 0.858 — correctly null**
against *SLFN11* for exactly this reason (`L-V4-FHV1`, night 10).

**Confidence 0.95.** **No evidence tier** — a provenance finding about a resource.

### 3. What IS available, for a later night

| Class | Present | `n` models |
|---|---|---|
| **PARP inhibitors** (`Genome integrity`) | olaparib · talazoparib · rucaparib · veliparib · niraparib | 967 · 956 · 948 · 949 · 894 |
| NAD axis | **Daporinad** (`Metabolism`) — the `L-NAD-feed` row's own source | 595 |
| Redox | **Elesclomol** only, and GDSC classes it `Protein stability and degradation`, not redox | 225 |

`PATHWAY_NAME` classes with the most drugs: `Unclassified` 34 · `Other` 28 · `PI3K/MTOR signaling` 26 ·
`Other, kinases` 22 · **`DNA replication` 20** · **`Genome integrity` 13** · `Cell cycle` 13 ·
`ERK MAPK signaling` 13 · `Apoptosis regulation` 13 · `Chromatin histone methylation` 12 · …

**Consequence:** the repair axis **is** reachable in GDSC2 even though the ferroptosis axis is not. V2's
`FH-5` is pre-registered against it in `simulation-output/v2-compiler-protection/v2-summary-v6.md` §14,
with its estimator, thresholds, cohort rule, matching rule and adequacy gate fixed **before** any value is
read, and with an `n_both` requirement — **and with the standing warning that `n_both` will be small**
(Sim 41's palbociclib gate failed at `n_both = 6` against a declared 8 and **the bar was not lowered**).

## Kill criteria — and an honest note about which one was actually pre-registered

| ID | Criterion | Pre-registered in the docstring? | Fired? |
|---|---|---|---|
| `K-42-A0` | **Adequacy, evaluated FIRST.** The file must expose `DRUG_NAME`, `PATHWAY_NAME`, `SANGER_MODEL_ID`, else report `BLOCKED` and print nothing else | **YES — in the docstring before the file was opened** | **Did not fire — PASSED** |
| `K-42-B1` | The inventory is uninformative if **every** probed class is present, since nothing would then be learned about what blocks V2's forward hypotheses | ⚠ **NO — formulated at write-up time, AFTER the run.** Recorded as such rather than presented as pre-registered | (Would not have fired: two of five classes are absent or near-absent) |

⚠ **`K-42-B1` is disclosed, not claimed.** ADR-0030 requires a criterion to be declared in the script
before the computation; this one was not, so it is **not** a pre-registered kill criterion and must not be
quoted as one. The thing that makes the result safe is not `K-42-B1` — it is that **the keyword list itself
was fixed in the docstring before the file was opened**, so no probe could be chosen after seeing which
drugs were present. A later sim reusing this script should move `K-42-B1` into the docstring.

## Limitations, stated honestly

- **Substring matching will miss a synonym.** The keyword list was fixed before the run and is listed in
  the docstring; a drug screened in GDSC2 under a name containing none of those substrings would be read as
  absent. For the ferroptosis class the risk is low (`RSL3`, `ML162`, `ML210`, `erastin` are the field's
  standard names) but it is **not zero**, and it is the single most likely way this result is wrong.
- **GDSC2 release 8.5 only.** GDSC1 was not inventoried; neither was any other release.
- **No cohort was defined**, so nothing here says anything about round-cell lines specifically.
- **This is not a biological result** and must not be cited as one.
