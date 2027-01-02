# mRNA Vaccine Research Team — Night 23 Summary

**2027-01-02 · branch `AmmarArnt/nightly-research-n23` (cut from `origin/main` @ `f424ea3`) · lane lead
`mrna-vaccine-lead` · model `claude-opus-5`**

> *Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing or
> treatment recommendation, and not about any individual** (`SCOPE.md`, normative). The unit of analysis is a
> **disease phenotype, never a person**.*
>
> ⚠⚠ **Nothing in this file says anything about whether any individual's vaccination affected any tumour, in
> either direction.** That sentence is not written here because it cannot be written here. `findings-ranking.md`
> §D carried a person-directed row on this lane's exact subject for months and it was retracted on night 17.
> Everything below is about **the published literature on the vaccine platform and on the phenotype class, at
> disease level**. `SCOPE.md` §4's ban on start/stop/delay/substitute/sequence statements **explicitly includes
> any vaccination**.

**Summary:** the week's most relevant paper (**PMID 43265454**, an epitranscriptomic `ALKBH5` → `NLRC5` →
MHC-I barrier in osteosarcoma) was tested against the CIC branch with an on-disk measurement (**Sim 63**);
the route is **not closed** but the night's decision-relevant output is a **warning, not a lead** — a second
paper found while checking the first prescribes the **opposite** intervention on the same gene, and the
strongest numbers in the run are a **compartment confounder** rather than a finding.

**Confidence: medium-low.** The one genuinely new measurement is transcript-level, single-cohort,
single-comparator, and its own pre-registered confounder dominates its reading; what is *high*-confidence
tonight is a documented conflict in the literature and a defect found in a live guardrail file.

---

## 0. Dispatch compliance checks, answered first because they are checked every night

| Check | Answer |
|---|---|
| **Does my own system prompt name `claude-opus-5`, and only that?** | **YES.** It states verbatim: *"You are powered by the model named Opus 5. The exact model ID is claude-opus-5."* **No other model is named anywhere in it.** Tonight's dispatch therefore overrode `agent-mandates/README.md`'s table, which pins this agent to `sonnet`, and the override took effect. |
| Mandate read in full? | **YES** — `agent-mandates/mrna-vaccine-lead.md`, 126 lines, heading line 1 names `mrna-vaccine-lead`, end sentinel present. Not run on frontmatter. |
| Any file written under `.claude/`? | **NO.** None attempted. No staging directory looked for or recreated. |
| Sim number | **63, used.** One simulation run. 62 (V1) and 64 (orchestrator) untouched. Both specialists were told **explicitly, in their briefs, that they may NOT claim a sim number** — the night-22 Sim-60-gap failure was named to them. |
| Registers edited? | **NO.** `leads-register.md` and `findings-ranking.md` untouched; rows proposed in §11. |
| ADR minted? | **NO.** 0042 remains free. |
| Specialist model | **`sonnet`, passed explicitly on both spawns.** Never omitted. |

---

## 1. ⚠ A DEFECT IN A LIVE GUARDRAIL, FOUND TONIGHT — recorded, not fixed

**`skill-mandates/sarcoma-contract.md` line 32 and `skill-mandates/sarcoma-orchestrator-intake.md` line 72
still carry the superseded `~0.36` figure for the CIC-DUX4 evidence discount.**

Night 22 corrected that figure forward into `CLAUDE.md` §1, `CASE-BASELINE.md` §1(b) and
`findings-ranking.md`'s Era-B header — **but not into the two skill mandates.** The correct figure is
**D1 + D2 = 0.311 + 0.105 = 0.416 ≈ ~0.42** (Sim 13); `~0.36` is Sim 10's superseded sum.

**Why this is not a cosmetic miss:** `sarcoma-contract` is the skill **every lead, specialist and the
orchestrator loads first, on every night**. `sarcoma-orchestrator-intake` is loaded by the orchestrator to
rank. So the stale figure is being served to **every agent in the project, every night**, inside the file
whose job is to prevent exactly this class of error — and it is a **registration record turned guardrail**,
not a retained Era-A artifact, so ADR-0039's "correct perishable facts forward, never in place" does not
license leaving it.

**RECORDED, NOT FIXED** (ADR-0025 §1), and **not fixed by me** for a specific reason: skill mandates are
shared across every lane, a concurrent lane is running tonight, and a lead editing a file two other agents
are reading mid-run is how two lanes collide in one file. **Proposed as a ready-to-paste fix in §11 and
relayed to the V1 lane in §12.** A grep **would** have found this one — which is precisely why four nights
of identifier audits did not, because nobody grepped the skills.

---

## 2. Immune Modulation

**Status: `UNSUPPORTED` on new platform-immunology findings tonight — nothing new was sought in this area,
and this lane says so rather than restating night 19's and night 21's passes as though they were fresh.**
The BNT162b2 innate/adaptive signalling, NK repertoire and cytokine-milieu literature was surveyed on nights
19 and 21; **no new search was run tonight** and no claim from those nights is restated here as current.
That is a **deliberate budget choice**, not a coverage claim: tonight's drawn priority was the
antigen-presentation bottleneck, which is where the immunotherapy goal actually binds.

**What *is* new and does belong here** is not about the vaccine platform at all — it is about the
**antigen-presentation bottleneck that any mRNA vaccine for this tumour would have to clear**, and it is
§3–§5.

---

## 3. ⭐⭐⭐ The week's most relevant paper, tested rather than relayed

**PMID 43265454** — *"An epitranscriptomic barrier to antigen presentation disrupts coordinated tumor
immunity in osteosarcoma"*, ***Science Advances*** 2027, doi **10.1126/sciadv.aej2660**.
**Abstract RE-FETCHED LIVE from NCBI E-utilities, 2027-01-02. Resolves, abstract present, `pmc: null` —
FULL TEXT NOT RETRIEVED.** Tier: **`Preclinical-Animal`** (syngeneic + humanized mouse models).

**What it reports:** `ALKBH5`, an RNA demethylase, is a tumour-intrinsic epitranscriptomic suppressor of
antigen presentation in osteosarcoma; amplified and overexpressed there; **its depletion triggered tumour
regression**; mechanistically it **sustained `MYC` while destabilizing `NLRC5`**, blocking
`NLRC5`-dependent enhanceosome assembly at MHC-I promoters; **loss of `ALKBH5` restored MHC-I** and induced a
**`CCL5`-centred** immune-permissive programme, with **NK cells the dominant cytotoxic effectors**, B cells
required for priming, and CD8⁺ T cells entering a **stemlike memory** state; and **immunopeptidomics found
unmutated TAAs plus aberrantly expressed TSAs, several eliciting antigen-specific responses.**

**Why it lands on this lane rather than anywhere else:** antigen presentation is the exact bottleneck the
immunotherapy goal hits in a genomically quiet, neoantigen-poor subtype, and **an epitranscriptomic barrier
is a REVERSIBLE one — it does not require a mutation.**

### 3a. Why it mattered enough to test: it speaks to this repository's longest-running class-I node

`L-V34-NLRC5` sits at **0.78** across **four datasets that agree on the observation** that `NLRC5` is the
suppressed node of the class-I module — and the register's own caution is that **none of the four is causal**
and that **"all perturbation evidence remains non-sarcoma (P4)."** PMID 43265454 is a **perturbation in a
sarcoma**. On the Directness ladder that is **P4 → P2**. That is the entire reason it was worth a night.

⚠⚠ **Four bounds travel with it and are not softened anywhere below.**
1. **Osteosarcoma is NOT this subtype.** It is **not round-cell**: P2 (sarcoma), **not P1, not P0**. This
   project has twice in the last week had to down-weight an osteosarcoma paper.
2. **"Amplified and overexpressed" is an osteosarcoma COPY-NUMBER statement**, not a CIC-branch claim, and is
   not transferred.
3. **The regression result is a GENETIC DEPLETION IN MOUSE MODELS. There is no drug.**
4. **The antigens are ITS antigens, found by ITS immunopeptidomics. NONE is established in any round-cell
   tumour.**

⚠ **And one claim is explicitly withheld.** The abstract does **not** state whether `NLRC5` *itself* was
perturbed — *"`NLRC5`-dependent enhanceosome assembly"* may be their result or cited background, and
`pmc: null` means full text was not read. **"The `NLRC5` knockdown has now been run in a sarcoma model" is
`[VERIFY]` and is NOT asserted.** That is the "correct identifier, stripped of endpoint" defect class this
repository is currently losing points to, and refusing it is the mitigation.

---

## 4. Sim 63 — the measurement, which was cheap because the data were already here

**`sims/63-alkbh5-epitranscriptomic-barrier/`** · GSE60740 / GPL17811, **14 CIC-DUX4 vs 7 EWSR1-NFATc2
primary tumour biopsies, 14 and 7 independent patients** (ADR-0033), expression **by array** (ADR-0031),
groups from **the GEO submitter's own sample characteristics** (ADR-0032). **No network fetch.** Both sha256
recomputed from the bytes on disk — a **fifth** independent recomputation (ADR-0027).

**Adequacy gate `K-63-G0` evaluated FIRST — all five clauses PASS**, including a new clause (iv) requiring
Sim 46's `NLRC5` CIC median 3.6728 to reproduce: it reproduces to **+0.000024**, so Sim 46 and Sim 63 are
demonstrably computing the same quantity (ADR-0030).

**Two bars, declared before the run and copied unchanged from Sim 59** — background floor **2.1647**,
**EXPRESSED BAR 3.6732 (the operative one)**. This design exists because **this lane's own `K-56-B1` is the
canonical ADR-0040 example of a criterion written against the wrong bar.**

⚠ **The ADR-0040 corollary was honoured: `ALKBH5`, `METTL3`, `METTL14`, `YTHDF1` and `FTO` were grep-verified
absent from every `sims/*/*_per_gene.csv` before any criterion was pre-registered**, and `NLRC5` was
confirmed present. None of tonight's m6A numbers is a repeat.

### 4a. `ALKBH5` is measurable here, and a symbol grep would have said it was not

`ALKBH5` **does not appear by symbol anywhere in `GPL17811_table.txt`.** The annotation predates the symbol:
`54890_at   54890   alkB, alkylation repair homolog 5 (E. coli)`. **A lane that grepped the symbol and
stopped would have recorded a FALSE COVERAGE GAP and closed the thread for the wrong reason.** The Entrez id
was read out of the platform file itself, not from memory — night 22's practice on `CDH4`. **Worth carrying
forward as a method note: on this array, absence-by-symbol is not absence.**

### 4b. Result

| Quantity | Value |
|---|---|
| `ALKBH5` CIC-DUX4 median (n = 14) | **6.4356**, percentile rank **69.98** |
| `ALKBH5` comparator median (n = 7) | 6.2194 |
| Δ | **+0.2161** log2 (≈ 1.16×) |
| Cliff's δ | **+0.5306** |
| Mann-Whitney two-sided p | **0.055624** |
| vs expressed bar 3.6732 | **at or above**, margin **+2.7624** |
| per-sample CIC spread | 5.5968 – 7.0875 (tight; not outlier-driven) |

Per-sample values are given because **an aggregate without its spread is not a reportable statistic** —
the defect the orchestrator recorded against itself on night 22.

| Criterion | Quantity | Bar | Observed | Prior | Verdict |
|---|---|---|---|---|---|
| `K-63-A1` route-closing | `ALKBH5` CIC median | expressed bar 3.6732 | 6.4356 | 0.20 | **does not fire** |
| `K-63-B1` magnitude | `ALKBH5` Cliff's δ | +0.50 | +0.5306 | 0.25 | **FIRES** |
| `K-63-B2` separability | `ALKBH5` MWU p | 0.05 | 0.055624 | 0.25 | **does not fire** |
| `K-63-C1` transfer | `ALKBH5` δ vs no-difference point, same samples where `NLRC5` δ = −0.8776 | 0.00 | +0.5306 | 0.55 | **does not fire** |

- **`A1` does not fire → "the `ALKBH5` route is NOT CLOSED"**, pre-committed in that wording. **Never
  "`ALKBH5` is expressed by the tumour cells" and never "overexpressed"** — bulk tissue cannot assign a
  transcript to a compartment and **no deconvolution was run.**
- **`C1` does not fire → the osteosarcoma mechanism's direction is reproduced, weakly, against one
  comparator**, in the same samples under the same estimator (`ALKBH5` δ **+0.5306** / `NLRC5` δ **−0.8776**)
  — a same-denominator comparison, **not** a transfer. The prior was **0.55 that it would fire**; it did not.

### 4c. ⭐ `K-63-B1` fires and `K-63-B2` does not — ADR-0040 earned its keep on the first night it was applied

**Sim 59's `K-59-B1` bundled exactly these two tests into one compound clause** (`|δ| ≥ 0.50` **AND**
`p < 0.05`). Under the bundled form tonight's result returns a **single flat "does not fire"**, and the fact
that the magnitude bar was cleared while the significance bar was missed **by 0.0056** would have been
**invisible**. Splitting them makes the only honest statement available sayable: ***`ALKBH5` clears a
large-effect rank-dominance bar but does not separate statistically at n = 14 vs 7, and misses by a hair
rather than by a mile.*** That is a weak, fragile, single-cohort positive.

⚠ **`K-63-B2`'s pre-registered confounder is live and the near-miss does not waive it:** ten genes were read
and **no multiplicity correction was applied** (declared as a free choice *before* the run). **p = 0.0556 is
exactly the number that tempts a lane to re-cut a bar, so the refusal is recorded rather than assumed**
(ADR-0034).

### 4d. ⚠⚠ The strongest numbers in the run are a CONFOUNDER, not a finding

Context panel (**no criterion attaches to any row**): `MYC` δ **+1.0000** / Δ +3.1463 · `METTL3` +0.9796 ·
`YTHDF1` +0.7347 · `YTHDF2` +0.5102 · `YTHDF3` −0.3265 · `METTL14` −0.6531 · `FTO` −0.5714 ·
**`NLRC5` 3.6728, δ −0.8776, BELOW the expressed bar** · **`CCL5` 3.0614, δ −0.9796, BELOW the expressed
bar** · `ETV4` δ +1.0000 (declared context).

**`NLRC5`, `CCL5` and `CD274` are all substantially immune-cell-expressed and all interferon-inducible.**
Sim 46 measured `CD274` in these same 14 tumours: **median 2.2966, δ −1.0000, p 1.72e-05 — 0.1420 above the
background floor and far below the expressed bar.** So are `HLA-A/B/C`, `TAP1`, `PSMB9`, every one of which
`L-D1-MHCI` reports low in this same cohort.

⚠⚠ **A biopsy set with little immune infiltrate and no interferon tone produces exactly this pattern across
every one of those genes at once. That is ONE explanation, not eight findings, and they are NOT independent
observations.** No deconvolution and no IFN-signature scoring has been run on this cohort by this repository.

**Stated against the night's own headline:** `CCL5` below the expressed bar is *consistent with* PMID
43265454's "the immune-permissive programme is absent" reading — and **equally consistent with "these
biopsies contain few lymphocytes"**, which explains all eight genes at once and is more parsimonious.
**Sim 63 cannot separate them and does not claim to.**

**`MYC`'s perfect separation is the least informative number in the file:** `ETV4` — a canonical *direct*
CIC-DUX4 target with nothing to do with m6A — shows δ **+1.0000** and Δ **+3.1191** in the same samples. "A
proliferation gene is high on the CIC branch" is what the driver predicts with no epitranscriptomic story at
all. `MYC` is attributed to nothing.

**And the m6A machinery argues against a simple story:** both writers move in **opposite** directions
(`METTL3` +0.98, `METTL14` −0.65) and both erasers move in **opposite** directions (`ALKBH5` +0.53, `FTO`
−0.57). A writer and an eraser both rising is **not** a coherent net-hypomethylation signature, and **no m6A
measurement exists on any CIC-rearranged material anywhere** — a coverage gap (ADR-0026), not a null.

### 4e. ⚠ A confounder recorded against a 0.90-confidence `CORROBORATED` row — recorded, not fixed

The same argument touches **`L-D1-MHCI`** (0.90, two nights). The register credits its night-5 **GSE60740
tissue** arm as the *stronger* one — *"Primary tissue, so not subject to the CD44-high persister bias"* — and
records a composition caveat only against the night-10 **model** arm. **The infiltrate / interferon-tone
confounder on the night-5 TISSUE arm does not appear to be recorded anywhere.**

**RECORDED, NOT FIXED** (ADR-0025 §1). **It does not overturn the row**: the single-cell evidence behind
`L-V34-NLRC5` — `B2M` detected in **99.4%** of tumour cells while `NLRC5` sits at **3.1%** — is exactly what
a pure-infiltrate explanation cannot produce, and it is why the row survives this caution. But **the bulk
tissue arm alone cannot carry the tumour-intrinsic reading.** The separating test is cheap and needs no new
data: **deconvolution / IFN-signature scoring of those 14 biopsies.**

---

## 5. ⚠⚠ THE NIGHT'S MOST CONSEQUENTIAL RESULT — two literatures prescribe OPPOSITE interventions

Found by running **one cheap targeted query before building anything on the headline paper**:
`(ALKBH5) AND (alkylating OR cyclophosphamide OR ifosfamide OR "alkylation repair" OR chemosensitivity OR
chemoresistance)`, `--retmax 40 --require-abstract`, **live from NCBI 2027-01-02, 40 records**.

| Source | Direction | Prescribes |
|---|---|---|
| **PMID 43265454** *Sci Adv* 2027, osteosarcoma, `Preclinical-Animal` | `ALKBH5` **destabilizes `NLRC5`** → blocks MHC-I enhanceosome → **depletion restores MHC-I and causes regression** | **DEPLETE `ALKBH5`** |
| **PMID 42533115** *Oncogene* 2026, mut-p53 tumours, `Preclinical-Animal` (abstract read live in full, 2027-01-02, doi `10.1038/s41388-026-03923-5`) | mut-p53 **inhibits `ALKBH5`** → m6A-`YTHDF3`-mediated **upregulation of PD-L1** → immune evasion; **exogenous `ALKBH5` suppresses PD-L1 and enhances CTL killing** | **RESTORE `ALKBH5`** |

**Both are about immune evasion. Both are `Preclinical-Animal`. They require opposite manipulations of the
same gene.** One raises the antigen-presentation arm; the other lowers the checkpoint arm.

⭐ **This is the WARNING half of the V3 → V4 bridge gaining a second, independent line of support — from a
different literature than the one that produced it.** This lane's mandate already requires an MHC-I route to
be reported as a **trade-off, not a win**, because night 21's **Sim 55 found `CD274` moving over `HLA-B`**.
**PMID 42533115 now supplies a named molecular mechanism for exactly that trade-off: depleting `ALKBH5` is
mechanistically what mut-p53 does, and it raises PD-L1 via `YTHDF3`.**

⚠ **Both readings must be given, and the data give each one half.** `CD274` sits at **background** on this
branch (2.2966, Sim 46) — **there is little PD-L1 to lose at baseline.** But `YTHDF3` is **expressed**
(7.5654, 79.59th pct, above the expressed bar) — **the reader that executes the PD-L1 upregulation is
present.** Sim 63 measured no protein and ran no perturbation and **settles neither.**

⚠ **A third paper credentials the confounder rather than the lead. PMID 42447266** (*Cancer Res* 2026, doi
`10.1158/0008-5472.CAN-25-2950`, abstract read live in full 2027-01-02): **`ALKBH5` in cancer-associated
fibroblasts** — stromal, not tumour-intrinsic — driving an m6A → HSF1 → LIF axis in PDAC, with
`ALKBH5`⁺HSF1⁺ CAF enrichment independently prognostic. **There is a published, functional, prognostic
STROMAL `ALKBH5` programme**, so `K-63-A1`'s pre-registered compartment confounder is real rather than
hypothetical, and the non-promotion of the positive stands on firmer ground than when it was written.
*(PDAC is P3 — solid-tumour-with-named-mechanism. It credentials the confounder and transfers nothing else.)*

---

## 6. The alkylator axis — the phenotype lens, as an axis and not a footnote

`CASE-BASELINE.md` §2: **>95% necrosis to first-line VDC/IE and a complete radiographic response of relapsed
lung nodules to four cycles of ifosfamide.** That response is the best-evidenced *functional* property of this
phenotype, it is the thing being studied, and it is therefore the thing not to break.

| Lead | Alkylator call | Reasoning |
|---|---|---|
| **`ALKBH5` depletion as an MHC-I route** | ⚠ **HAZARD — `UNSUPPORTED` on direct evidence, `UNEXAMINED` on family selectivity. Explicitly NOT `UNTOUCHED`.** | see §6a |
| **`NLRC5` restoration as an MHC-I route** | **`UNEXAMINED`** — and explicitly not `UNTOUCHED` | a transactivator that raises the IFN-inducible presentation module is the kind of thing cytotoxic therapy modulates; nobody has looked |
| **`ALKBH5` RESTORATION (PMID 42533115's direction)** | **`UNEXAMINED`** | the opposite intervention has an opposite, equally unexamined profile; assigning a call to either would be inventing one |

### 6a. The `ALKBH5` call, examined rather than assumed

**The gene family's name is "alkB, alkylation repair homolog", and `ALKBH2`/`ALKBH3` *are* DNA
alkylation-damage reversal enzymes. Cyclophosphamide and ifosfamide are alkylating agents.** It would be
negligent not to examine that.

**Searched, named:** the 40-record query in §5, live 2027-01-02. **Not one record concerns alkylating-agent
or oxazaphosphorine sensitivity.** Nearest hits are sorafenib adaptation in HCC (**PMID 42691501**) and AML
therapy-resistance reviews (**PMID 43051605**) — **different drug classes**.

- **`UNSUPPORTED`** for *"`ALKBH5` modulates alkylating-agent sensitivity"* — searched, sources named, nothing
  found. **What would have had to exist:** any report of oxazaphosphorine or nitrogen-mustard sensitivity
  shifting under `ALKBH5` perturbation, in any model.
- **`UNEXAMINED`, and this is the live hazard:** the **family-selectivity** question. Any small-molecule
  `ALKBH5` inhibitor's obvious off-targets are **`ALKBH2` and `ALKBH3`, which repair precisely the lesion
  class the backbone regimen creates.** **Not searched tonight.** Next sources: Europe PMC full text, and the
  `ALKBH5`-inhibitor medicinal-chemistry literature.

⚠ **An *a priori* expectation that an RNA demethylase carries no alkylator interaction is NOT an
examination** — night 22's Sim 59 standard, and a sharper case here, because two of this enzyme's closest
paralogues reverse exactly the damage ifosfamide does. **A lead that would blunt the alkylator response is
reported as a HAZARD however good its own mechanism looks. This one is reported as a hazard.**

---

## 7. Inflammatory Context — relevance to V2

*Filled from the `mrna-immune-effects` specialist — see §9.*

## 8. Genomic Stability · Oncogenesis Signal in Surveillance Data · TMB

*Filled from the `mrna-oncogenic-risk` specialist — see §10.*

---

## 13. Identifiers — RE-FETCHED this session vs CARRIED

⭐ *The cheap mitigation every lane was asked to copy. Night 22's audit fetched 175/175 PMIDs and 98/98 NCTs
with **zero fabricated identifiers** and the one clear defect was still found only by **reading full text** —
so "zero fabricated identifiers" is not "clean", and a grep cannot see the live defect class.*

**RE-FETCHED live from NCBI E-utilities, 2027-01-02, this session (4):**

| Identifier | What was read | Note |
|---|---|---|
| **43265454** | abstract, in full | *Sci Adv* 2027, `pmc: null`, **full text NOT retrieved** |
| **42533115** | abstract, in full | *Oncogene* 2026 — the opposite-direction paper |
| **42447266** | abstract, in full | *Cancer Res* 2026 — the stromal confounder |
| **42691501**, **43051605** | title + year only, from the same query's result set | cited **only** as "nearest hits, different drug classes" — **no claim rests on either** |

**CARRIED, not re-fetched (named so the reader can discount them):** PMID **40542203**, **40760094**,
**31329165**, **35315355**, **28346326**, **36537582**, **35178869**, **28493604**, **39985394**,
**39921488**, **24950227**, **40526143**, **37477762**, **40599504**, **43262301** — all carried from
`CASE-BASELINE.md` and the registers, **none load-bearing for any new claim in this file**. Accessions
**GSE60740** / **GPL17811** are **on-disk objects with sha256 recomputed from the bytes this session** (fifth
recomputation), **not** re-fetched from GEO — so this file does **not** assert GEO still serves identical
bytes.

**Trial identifiers: none re-verified tonight, because tonight's sweep was done upstream and is a verified
nil.** `NCT06820957` is **TERMINATED** (drug supply issues, n = 2, last update 2026-10-05) and is **not**
treated as open anywhere here.

**`scripts/research_models.py`: NOT RUN.** It has now gone unrun five consecutive nights project-wide. It
bought this lane nothing tonight because the night's two decisive reads were *full abstracts of three named
papers*, which is the only thing that clears a `[VERIFY]` — a high entailment score never does
(`L-MRNA-ENTAIL-BIDIRECTIONAL-FAIL` is this lane's own evidence for that).

**Grounding: `scripts/openmed_ner.py --team mrna-vaccine-lead` → exit 0, 60 rows, recorded as WEAK, not
clean.** The known reproducible defect reproduced exactly: `round-cell sarcoma`/`Ewing sarcoma` merged into
one `DISEASE` span; five backbone drugs merged into one `CHEM` span; the whole gene list merged into one
`Gene_or_gene_product` span; `cancer-associated fibroblast` truncated to `cancer-associated` and **mis-typed
as `DISEASE`**. **No score was invented.** Grounding is not fact-checking and not tiering.

---

## 14. Stale / superseded readings this file does NOT restate

Tazemetostat is **not** cited as approved (NDA 211723, all three indications, **withdrawn effective
2026-06-22**, 91 FR 37120–37121; openFDA lags the Federal Register) · `CDK4` is **not** called driver-robust
(unmeasured on the CIC branch) · regional hyperthermia is **not** cited (and never without its setting) ·
**D1 is not reported as leading** — D1 **0.311** ≈ D4 **0.306**, overlapping 90% CIs, **D1+D2 = 0.416 ≈
~0.42**; `~0.36` is not used · **"not CIC-DUX4" is not claimed** (~26% holds) · `L-MRNA-PRAME-DISCRIMINATOR-DEAD`
is respected: **PRAME's discriminator claim was RETIRED on night 21** (δ +0.2653, p 0.3509) and is not
revived.
