# Sim 55 — RESULTS

**Chromatin state at the class-I / interferon axis under CIC-DUX4 knockdown.**
V4 (Immune Watchdog) lane · night 21 · 2026-12-31 · `claude-opus-5`.

> Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
> treatment recommendation. The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`).

---

## 0. The headline, stated before the numbers

> **⚠ The adequacy gate FAILED on two of its five clauses, so this sim makes NO CLAIM about the class-I
> axis. `K-55-B1` fired exactly as pre-registered, and the gate failure means that firing CANNOT be read
> as biology.**
>
> **What the night actually bought is a METHOD result that retires the question from this resource:**
> `GSE248040`'s knockdown bigWigs are **CPM-normalised**, and CPM normalisation assumes the total signal
> is unchanged by the perturbation. **This perturbation removes the acetyltransferase-recruiting fusion**
> — PMID 38275898's own central claim is that CIC-DUX4 acts through direct interaction with **p300** — so
> a genuine global fall in H3K27ac is a *predicted consequence of the experiment*, and CPM normalisation
> **cannot distinguish it from a technical offset.** There is no spike-in control in this series.
>
> **Consequence: the sign of the class-I result FLIPS with the normalisation choice** — 0 of 10 genes up
> under the pre-registered estimator, **9 of 10 up** under a housekeeping-centred one. Neither estimator
> is defensible here. **Handoff night 20 §8 item 4 is therefore ANSWERED AS NOT-ANSWERABLE from these
> bytes, and should be retired rather than carried forward a fourth night.**
>
> **One thing is robust to the choice and only one:** `CD274`/PD-L1 is the **most-opened locus in the
> whole 22-gene panel under BOTH estimators**, and it exceeds `HLA-B` under both. **`[FH-N18.1]`'s
> co-induction hazard gains direct chromatin-level support; `[FH-N18.1]`'s single-deficit *relief* model
> gains nothing.**

**Confidence: high in the arithmetic and in the method finding (0.85); ZERO in any biological claim about
the class-I axis from this resource.**

---

## 1. Pre-registered criteria — verbatim from the docstring, not reconstructed

`run_sim55.py` was written in full and saved **before it was executed once**, with the window, the
estimator by name, the pseudocount written out, every threshold and its calibration anchor, the detection
floor, the gene panels, the four criteria and the declared priors. One invocation, exit 0. **Nothing was
changed between writing and running.**

| Criterion | Pre-registered statement | Prior | Verdict |
|---|---|---|---|
| `K-55-A0` | Adequacy gate, **evaluated FIRST**, five clauses, each reported separately | n/a — a gate | ⚠ **FAIL** — (i) PASS, (ii) PASS, **(iii) PASS**, **(iv) FAIL**, **(v) FAIL** |
| `K-55-B1` | **PRIMARY.** *"Driver removal OPENS H3K27ac at the class-I / presentation axis."* **FIRES if fewer than 3 of 10 Arm-B genes are concordantly up ≥ 0.5 in both siRNAs** | **0.35**, declared below 0.5 and **designed to fire** | **FIRED — 0 of 10 up.** ⚠ **But see §3: not readable as biology** |
| `K-55-B2` | The sharper claim, declared separately: *"the dissociation is at the chromatin level — loading machinery opens, heavy chains do not."* **PASSES only if ≥ 2 of {`TAP1`,`PSMB8`,`PSMB9`,`NLRC5`} up AND 0 of {`HLA-A`,`HLA-B`,`HLA-C`} up** | 0.30 | **DID NOT PASS — 0 machinery up, 0 heavy chains up.** Neither half opened |
| `K-55-C1` | The **hazard** criterion for `[FH-N18.1]`: *"`CD274` opens with or before `HLA-B`."* **FIRES AGAINST the hazard if `CD274` is not concordantly up, OR `HLA-B` exceeds `CD274` in both siRNAs** | 0.55 that `CD274` opens | **DID NOT FIRE — the hazard is SUPPORTED**, and it is the one verdict robust to §3 |
| `K-55-D0` | Arm D (transcript join vs `GSE248116`) is **EXPLORATORY, NO CRITERION, NOT RUN** — declared so no later night can present it as novel | n/a | **NOT RUN, as declared** |

---

## 2. The gate, clause by clause — including the two that failed

### (i) Tracks — **PASS**
All six bigWigs opened by remote range read; **0 fetch failures, 0 chromosome failures, 0 window
failures**; 22/22 windows resolved on all six 297-chromosome lists. Fingerprints in `MANIFEST.md` §A.

### (ii) Coordinates — **PASS**
**22 of 22 panel genes resolved** to an hg19 `ncbiRefSeqCurated` TSS from a live UCSC read.
**Zero coverage gaps** — notable in itself, because the class-I line has produced coverage gaps on every
other platform this project has used (`MICA` and `NCR3LG1` have no probeset on GPL17811).

### (iii) ⭐ Positive control — **PASS, and this is the clause that matters most**
Published direct CIC-DUX4 targets must **lose** H3K27ac on fusion knockdown.

| gene | Δ siQ | Δ siS | concordant & ≥ 0.5? |
|---|---|---|---|
| `ETV4` | **−1.6300** | **−1.0282** | ✔ down |
| `ETV5` | **−0.9996** | **−1.0186** | ✔ down |
| `DUSP4` | **−1.1326** | **−0.9234** | ✔ down |
| `CCNE1` | **−1.5038** | **−1.2356** | ✔ down |
| `DUSP6` | +0.4874 | −0.1996 | ✘ discordant |

**4 of 5, bar was ≥ 3 of 5. The perturbation IS visible in this assay.** ⭐ **And it survives §3's
centring in rank order: after housekeeping-centring, `CCNE1` (−0.5679) and `ETV4` (−0.5273) are the two
most-negative genes in the entire 22-gene panel.** So the knockdown worked and acted where the published
biology says it should — that part is not in doubt under either estimator.

⚠ `DUSP6` discordant is recorded, not explained. It is **the one positive-control gene that went UP under
centring (+0.9457)** and no account is offered for it.

### (iv) ⚠ Negative control — **FAIL. This is the defect.**
All three housekeeping promoters moved **down**, concordantly, in both siRNAs:

| gene | Δ siQ | Δ siS | mean |
|---|---|---|---|
| `ACTB` | −1.0457 | −0.6201 | **−0.8329** |
| `GAPDH` | −0.9870 | −0.7474 | **−0.8672** |
| `RPL13A` | −0.7021 | −0.7084 | **−0.7052** |

**Max \|Δ\| = 1.0457 against `MOVE_BAR` 0.5 → the FC6 calibration anchor FAILED.** The pre-registered
consequence, written into the script before the run, is that every arm **degrades to direction-only**.

> ⚠⚠ **The bar was NOT raised, and NOT lowered.** Changing it to make `K-55-B1` behave differently is
> precisely the failure mode ADR-0034 exists to prevent. **This is the third consecutive night on which
> this project has declined to re-cut a gate** (nights 19 and 20 declined the same thing on Sim 53).

### (v) ⚠ Gene-free window — **FAIL, and the gate clause itself was MIS-SPECIFIED**

| track | mean over `chr4:35,000,000–35,002,000` |
|---|---|
| `siCTRL_H3K27ac` | 0.0121 |
| `siQ_H3K27ac` | 0.0146 |
| `siS_H3K27ac` | 0.0103 |
| `siCTRL_Input` | 0.0977 |
| `siQ_Input` | 0.1205 |
| `siS_Input` | 0.1024 |

**The H3K27ac tracks are at background exactly as intended (0.010–0.015).** The clause failed only on the
**Input** tracks, which sit at ~0.10 CPM — **the expected genome-wide background of an input track**,
against a threshold of `DETECTION_FLOOR × 10 = 0.1` that I set without thinking about what an input
track's background *is*.

> **Recorded as a defect in MY OWN pre-registration, found by running my own gate (ADR-0025 §1,
> ADR-0034).** A gate can be wrong by being **too strict** as well as too lenient. Clause (v) tests
> "is the region genuinely empty of H3K27ac signal" and the H3K27ac answer is **yes**; the Input leg
> should never have been held to the same number. ⚠ **Clause (v) as written must not be reused.** It is
> **not** re-run here with a corrected threshold — that would be re-cutting a gate after seeing the data.
> **The overall gate verdict therefore stays FAIL**, carried on clause (iv), which is a real failure.

---

## 3. ⭐⭐ The method result — why the class-I question is not answerable from these bytes

Clause (iv) is not noise. It is a **global, concordant, ~0.80 log₂ downward shift** in the
H3K27ac/Input ratio at every well-acetylated promoter in both knockdown arms. The header figures in
`MANIFEST.md` §A show its signature directly: **`sumData` is equal to within 0.01% across all six tracks
while H3K27ac `maxVal` falls 102 → 73 → 64.** That is what CPM normalisation does when the *distribution*
of a mark changes but the total is forced to a constant.

**And the shift has two candidate explanations that this experiment cannot separate:**

| Explanation | Status |
|---|---|
| **Technical** — lower ChIP efficiency or a higher background fraction in the knockdown libraries, diluting peak signal after CPM scaling | **UNEXCLUDED** |
| ⭐ **Biological** — removing the fusion removes p300 recruitment, so **global H3K27ac genuinely falls.** This is the *predicted* outcome of PMID 38275898's own central finding | **UNEXCLUDED, and it is the more interesting one** |

**Neither normalisation is defensible under that ambiguity:**

- **CPM / pre-registered estimator** assumes total signal is unchanged — **violated if the biology is
  real**, and it is exactly the biology the paper reports.
- **Housekeeping centring** assumes housekeeping promoters are unaffected — **violated in the same
  scenario**, since a global acetylation fall would hit them too, and centring would then *subtract the
  real effect*.

**The measured consequence, computed post hoc and carrying no criterion** (`secondary_log.txt`;
global shift from the three housekeeping promoters = **−0.8018 log₂**):

| | Arm-B genes called UP |
|---|---|
| **Pre-registered estimator** | **0 of 10** → `K-55-B1` FIRES |
| **Post-hoc housekeeping-centred** | **9 of 10** (all but `HLA-A`) → the opposite conclusion |

> ⚠⚠ **The sign of the class-I result is NOT ROBUST TO THE NORMALISATION CHOICE. Sim 55 cannot answer
> `K-55-B1` or `K-55-B2` in either direction, and does not.** The pre-registered verdict is reported as
> the verdict because that is the rule; **it is not reported as biology, and nothing is promoted on
> either estimator.**
>
> **What would settle it:** a spike-in-normalised (ChIP-Rx) or a quantitative H3K27ac measurement under
> CIC-DUX4 knockdown, or a global H3K27ac western / mass-spectrometric readout from the same cells.
> **None exists in `GSE248040` and none was found in any resource this project has read.** ⚠ Stated in
> ADR-0026 form: **not found in `GSE248040`, `GSE248116`, `GSE248117` or `GSE60740`; a GEO-wide sweep for
> a spike-in-normalised CIC-DUX4 H3K27ac series was NOT SEARCHED.**

---

## 4. The one conclusion that survives: `CD274` opens, and it outranks `HLA-B` under both estimators

| gene | Δ siQ | Δ siS | pre-registered call | centred (post hoc) | centred rank of 22 |
|---|---|---|---|---|---|
| ⭐ **`CD274`** / PD-L1 | **+1.2808** | **+1.0764** | ✔ **UP** | **+1.9804** | **1st** |
| **`STAT1`** | **+0.8622** | **+0.6236** | ✔ **UP** | **+1.5447** | **2nd** |
| `HLA-B` | +0.2695 | +0.5881 | flat / discordant | +1.2306 | 3rd |
| `PDCD1LG2` / PD-L2 | +0.0893 | +0.4497 | flat / discordant | +1.0713 | 4th |
| `NLRC5` | +0.3515 | −0.0708 | flat / discordant | +0.9421 | 6th |
| `TAP1` | −0.2721 | −0.0201 | flat / discordant | +0.6557 | 12th |
| `HLA-A` | −0.6349 | −0.9002 | ✘ **DOWN** | +0.0343 | 15th |
| `TAP2` | −0.6982 | −0.9233 | ✘ **DOWN** | −0.0090 | 16th |

**`CD274` and `STAT1` are the only two of twenty-two genes called UP under the pre-registered estimator,
and they are ranks 1 and 2 under the post-hoc one.** They move **against** the direction of the global
shift, which is the hardest direction for an artefact to produce: a dilution offset pushes everything
down, and these two went up anyway, concordantly, across two independent siRNAs.

> **`K-55-C1` does not fire. `CD274` opens, and `HLA-B` does not exceed it under either estimator.**
> **`[FH-N18.1]`'s co-induction hazard now has chromatin-level support in a SECOND cell line
> (`CDS1`) from a SECOND provider, by a DIFFERENT assay** — night 18's `CD274` +3.8777 was transcript on
> an array in `IB120` from GSE60740's submitter.
>
> ⚠⚠ **Read what this does and does not do.** It supports the **hazard half** of `[FH-N18.1]` — that
> relieving the interferon-axis deficit co-induces the dominant T-cell checkpoint ligand. It supports
> **nothing** about the **relief half**, because the class-I arm is unreadable (§3). **The forward
> hypothesis is now asymmetrically supported: its warning is better evidenced than its premise.**
>
> ⚠ And `STAT1` opening alongside is **consistent with** PMID 37092726's protein-level
> DUX4-CTD-antagonises-STAT1 mechanism rather than independent of it; `CD274` and `STAT1` are **both
> interferon-stimulated genes**, so this is **one axis moving, not two facts** — the same discipline
> night 18 imposed on its own four-gene version.

---

## 5. Full per-gene table (pre-registered estimator)

`ratio = log2((mean_H3K27ac + 0.01) / (mean_Input + 0.01))` over TSS ± 2,000 bp, hg19.
`Δ_X = ratio(siX) − ratio(siCTRL)`. **No p-values — n = 1 per arm, by declaration (FC9).**

| gene | arm | ratio siCTRL | ratio siQ | ratio siS | Δ siQ | Δ siS | call | floor? |
|---|---|---|---|---|---|---|---|---|
| `HLA-A` | B | 0.4375 | −0.1974 | −0.4626 | −0.6349 | −0.9002 | down | **yes** |
| `HLA-B` | B | −0.9564 | −0.6869 | −0.3683 | +0.2695 | +0.5881 | flat/disc. | no |
| `HLA-C` | B | −0.0353 | −0.4023 | +0.1201 | −0.3670 | +0.1554 | flat/disc. | no |
| `HLA-E` | B | 3.4455 | 3.3434 | 3.5833 | −0.1021 | +0.1378 | flat/disc. | no |
| `B2M` | B | 5.0680 | 5.0269 | 4.7838 | −0.0412 | −0.2842 | flat/disc. | no |
| `TAP1` | B | 3.7073 | 3.4352 | 3.6872 | −0.2721 | −0.0201 | flat/disc. | no |
| `TAP2` | B | 3.5394 | 2.8412 | 2.6161 | −0.6982 | −0.9233 | down | no |
| `PSMB8` | B | 1.7845 | 1.6921 | 1.8550 | −0.0923 | +0.0705 | flat/disc. | no |
| `PSMB9` | B | 3.7352 | 3.4153 | 3.8696 | −0.3199 | +0.1344 | flat/disc. | no |
| `NLRC5` | B | 2.0355 | 2.3870 | 1.9647 | +0.3515 | −0.0708 | flat/disc. | no |
| ⭐ `CD274` | C | −1.0626 | +0.2182 | +0.0138 | **+1.2808** | **+1.0764** | **up** | no |
| `PDCD1LG2` | C | −1.4729 | −1.3836 | −1.0232 | +0.0893 | +0.4497 | flat/disc. | no |
| `STAT1` | C | 2.9040 | 3.7663 | 3.5276 | **+0.8622** | **+0.6236** | **up** | no |
| `IRF1` | C | 2.1385 | 2.0463 | 1.9688 | −0.0921 | −0.1696 | flat/disc. | no |
| `ETV4` | pos | 6.4327 | 4.8027 | 5.4045 | −1.6300 | −1.0282 | **down** | no |
| `ETV5` | pos | 6.9272 | 5.9276 | 5.9085 | −0.9996 | −1.0186 | **down** | no |
| `DUSP6` | pos | 5.8610 | 6.3484 | 5.6614 | +0.4874 | −0.1996 | flat/disc. | no |
| `DUSP4` | pos | 6.5206 | 5.3880 | 5.5972 | −1.1326 | −0.9234 | **down** | no |
| `CCNE1` | pos | 4.0284 | 2.5246 | 2.7928 | −1.5038 | −1.2356 | **down** | no |
| `ACTB` | hk | 5.2461 | 4.2004 | 4.6260 | −1.0457 | −0.6201 | down | no |
| `GAPDH` | hk | 5.2346 | 4.2477 | 4.4873 | −0.9870 | −0.7474 | down | no |
| `RPL13A` | hk | 4.5998 | 3.8977 | 3.8914 | −0.7021 | −0.7084 | down | no |

⚠ **`HLA-A` is the one gene at the DETECTION FLOOR** (its Input window mean is < 0.01 CPM in at least one
arm). **Its Δ is therefore the least trustworthy number in the table and must not be quoted as
"`HLA-A` closes on driver removal."** That is a measurement-provenance fact, not a result — the same
shape as night 18's `PSMB9`-at-array-floor refinement.

⚠ **`CCNE1` falling −1.5038 / −1.2356 is consistent with night 20's finding that `CCNE1` is
fusion-DEPENDENT but not fusion-SUFFICIENT.** It is **not** independent of that result and credits no
night for it: this is a *chromatin* read of the same direction V1 established on transcript, and the
handoff's standing caution applies unchanged — **do not call `CCNE1` a driver-contingent read-out and do
not call it an independent throttle.**

---

## 6. Limitations — all of them

1. **ONE cell line (`CDS1`), ONE laboratory, ONE harvest. ZERO biological replicates.** `siQ`/`siS` is a
   two-reagent concordance check, not an n. **No p-value is computed anywhere and none should be quoted.**
2. **The gate failed.** §3. The class-I arms are **not readable in either direction**.
3. **H3K27ac at a promoter is not transcription, not protein, and not surface peptide-MHC.** It is one
   layer closer to mechanism than transcript and **no closer to the clinic**. V4 still has **no protein
   measurement of anything** (§4 of the lane summary notwithstanding — that is someone else's cohort).
4. **siRNA knockdown is a PERTURBATION, not a dependency screen.** It **bounds** `L-D1-CRISPR-N0`; it does
   not close it. **The CIC branch has `n = 0` in the DepMap CRISPR matrix** (ADR-0031).
5. **`CDS1`'s CIC-DUX4 label rests on ONE provider** (the GEO submitter + PMID 38275898). Cellosaurus,
   Cell Model Passport, ATCC and DSMZ **NOT SEARCHED** for it (ADR-0032/0026).
6. **DRIVER APPLICABILITY — the discount that governs everything here.** This is a fusion-knockdown
   experiment, so every result is **contingent on a fusion being present**. The driver is **unresolved
   and the top two hypotheses are TIED** — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs
   overlapping. **D1+D2 ≈ 0.42 of the posterior carries a fusion; on the rest there is no driver to
   remove.** **D1 is NOT leading. "Not CIC-DUX4" is NOT established (~26% still holds).**
7. **A single window, a single pseudocount.** TSS ± 2 kb and +0.01 are **part of the statistic**; a
   different pseudocount is **a different quantity, not a failed reproduction** (ADR-0030).
8. **`ETV4` has three annotated TSS** and the longest-transcript rule picked one. Recorded as a free
   choice, not hidden.
9. The gene-free negative-control window's emptiness is **Sim 54's live verification, reused and not
   re-verified this run.**
10. **The resource's own two cautions travel with it:** PMID 38275898 contains **zero mentions of BRD4,
    EZH2 or CDK4** — it supports a **p300** claim only — and **there is NO DUX4 ChIP in the three primary
    tumours**, so nothing here reaches primary tissue.
11. **Arm D was declared and NOT RUN.** The transcript join against `GSE248116`'s `CDS1` KDQ/KDS/CTRL is
    available and is the obvious next step; it is recorded as declared-and-deferred **so that a later
    night cannot present it as a novel idea.** ⚠ And note in advance: **4 of `GSE248116`'s 10 samples are
    the `dGBP1` p300-degrader arm**, so that join is **2 contrasts in `CDS1`**, not ten samples.

---

## 7. What would overturn this

| Conclusion | What kills it |
|---|---|
| **The method result (§3)** | A spike-in-normalised (ChIP-Rx) H3K27ac series under CIC-DUX4 knockdown showing the global shift is absent — which would restore CPM as a valid normalisation and make the class-I arm readable |
| **`CD274` opens (§4)** | A CIC-DUX4 model in which driver suppression leaves PD-L1 at background; or a **surface** PD-L1 flow measurement showing no protein change under knockdown. ⚠ **Not runnable in silico — named as such** |
| **The positive control (§2 iii)** | Nothing available; it agrees with the published biology and survives both estimators |

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a
testing or treatment recommendation. Nothing here is an access route for any person, and nothing here
applies to any individual's regimen (`SCOPE.md`, normative).*
