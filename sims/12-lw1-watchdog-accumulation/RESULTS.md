# Sim 12 — RESULTS: L-W1, "three strikes" — does anything accumulate across repeated non-signalling encounters?

**Run date:** 2026-12-19 · **Era B** · **V4 Immune Watchdog** (inside a fixed vector — not a fifth vector)
**Tiers:** `Mechanistic` for the GTEx specificity analysis (real expression data) · `Theoretical` for the
encounter-dynamics model (literature-*informed* contact statistics, not measurements)

> Owner-originated lead, raised 2026-12-19. Brief, arms and pre-registered kill criteria:
> `simulation-output/leads-register.md` → section **L-W1**.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing
> or treatment recommendation.**

---

## The answer, in the order the brief demanded it

### 1. Is it already answered in the literature? **Largely yes, and the answer is unfavourable.**

| Candidate mechanism | What it actually is | Verdict for "three strikes" |
|---|---|---|
| **NK education / licensing** — Kim S et al., *Nature* 2005, **PMID 16079848** | Calibration of responsiveness against **self-MHC** at a developmental set-point | **The analogy dissolves on contact**, exactly as the brief predicted. Licensing is not a tally over target encounters. It sets *how hard* a cell hits, not *how many times it has looked*. |
| **Adaptive / memory NKG2C⁺ NK cells** — Gumá M et al., *Blood* 2004, **PMID 15304389**; Lopez-Vergès S et al., *PNAS* 2011, **PMID 21825173** | Durable, expandable NK subsets imprinted by **HCMV** | Real persistent state — but it remembers **strong engagement**, never its absence. There is no described "memory of having found nothing." |
| **Adaptive features of NK cells** — Sun JC et al., *Nature* 2009, **PMID 19136945** | NK cells do have antigen-specific-like recall | Same objection: recall of a **signal**, not of silence. |
| **Serial engagement / contact-duration heterogeneity** — Forslund E et al., *J Immunol* 2015, **PMID 26320254** | Single-cell imaging: NK subsets differ in migration and contact dynamics; contacts are minutes-to-tens-of-minutes | **This is Arm B's real substrate** — and it operates at the synapse timescale, which is 3–4 orders of magnitude below the owner's "goes away and comes back" framing. |
| **Sustained ligand → desensitization** — Oppenheim DE et al., *Nat Immunol* 2005, **PMID 16116470** | Sustained NKG2D-ligand exposure **impairs** NK surveillance | **Runs the wrong way.** Persistent exposure produces hyporesponsiveness, not escalation. Any engineered accumulator has to fight this biology, not exploit it. |
| **NKG2D as the stress/second signal** — Bauer S et al., *Science* 1999, **PMID 10426993**; Jamieson AM et al., *Immunity* 2002, **PMID 12150888**; Sagiv A et al., *Aging* 2016, **PMID 26878797** (NKG2D ligands in senescence surveillance) | Stress-inducible MICA/ULBP as activating ligands | **This is where the real answer is** — see K3. |

> **Plainly: the mechanism the owner described is not known to exist.** No described mechanism counts
> non-signalling encounters. The three nearest established fields — licensing, NK memory, and
> dwell-time sensing — each fail for a *different* reason, which is the strongest form this negative
> result could take.

### 2. K3 — specificity, evaluated FIRST, on real data

**This is the part that was run before any per-arm conclusion, per the brief.** Tested on **GTEx v8
median expression across 54 normal tissue sites** (real data; see MANIFEST.md), scoring each tissue on a
presentation axis (geometric mean of HLA-A/B/C, B2M, TAP1/2), a stress axis (max of MICA, MICB, ULBP1–3,
RAET1E/G — NKG2D binds any of them), and a proliferation axis.

**Silence alone is not safe, and now there is a number for it:**

| Rule | Normal tissues flagged (of 54) |
|---|---|
| **R1 — silence alone** (presentation ≤ bottom quartile) | **14 / 54** |
| **R2 — AND-gate** (R1 **and** NKG2D ligand above across-tissue median) | **1 / 54** |
| **R3 — R2 and proliferating** | **1 / 54** |

Swept across stringency, the AND-gate flags **0/54** at the bottom-10%, -15% and -20% cuts, and 1/54 at
the bottom quartile.

**So the answer to "can it discriminate at all?" is: at tissue resolution, yes — but only with the
AND-gate, and the AND-gate is doing all of the work.**

The 10 lowest-presentation normal tissues are **nine brain regions plus pancreas and skeletal muscle** —
and every one of them fails the AND-gate, because their NKG2D-ligand levels sit at **0.15–0.38× the
across-tissue median**. That is a genuinely reassuring real-data result for the owner's neuron worry.

**The owner's named worry-tissues, individually:**

| Worry | GTEx site | Silent? | AND-gate fires? |
|---|---|---|---|
| Hepatocytes | Liver | **no** | no |
| Neurons | Brain (amygdala, ACC, caudate, cerebellum, …) | **YES** | **no** — stress ligands far below median |
| Memory lymphocytes | Whole blood, Spleen | **no** | no |
| **Immune-privileged** | **Testis** | **YES** | **YES** ← |

> **The one surviving false positive is testis, and it is worse than it first looks.** Presentation 0.38×
> median, stress ligand 1.03× median — and **HLA-E at 81.4 TPM, which is 0.18× median and ranks 53rd of
> 54 tissues.** So testis has **no compensating NKG2A/HLA-E brake either**: low classical MHC-I, stress
> ligand present, low HLA-E. That is the worst available combination, in an immune-privileged organ the
> owner named explicitly. *(I initially expected testis to carry a high-HLA-E brake and checked: it does
> not.)*

**K3 verdict: does NOT fire at tissue resolution — with a limitation that must be read alongside it.**

> **GTEx is bulk tissue.** It averages over cell types and includes MHC-I-high infiltrating immune cells.
> **It structurally cannot see an MHC-I-low, stress-ligand-high sub-population inside an MHC-I-adequate
> tissue — which is precisely the owner's stem-cell-niche worry.** This test can **rule in** a specificity
> problem; it is weak at **ruling one out**. A single-cell atlas re-run is the obvious next night's work,
> and it is the honest way to make this result load-bearing.

**Expected false-positive burden, stated as the brief requires:** at tissue resolution, **1 of 54 sites
(≈2%)**, concentrated in **testis**, with no HLA-E mitigation. Silence alone would give **14 of 54
(≈26%)**, dominated by **CNS** and skeletal muscle. The AND-gate therefore reduces the normal-tissue
burden by roughly an order of magnitude — **but at a cell resolution the data cannot reach, the true
figure is unknown and is probably higher.**

### 3. Where would the state live?

| Substrate | Verdict |
|---|---|
| Effector-intrinsic counter (epigenetic/transcriptional) | Exists as a **class** (adaptive NKG2C⁺, cytokine-induced memory-like NK) but every instance is induced by a **strong signal**, never by its absence. |
| Receptor set-point (licensing) | Real, quantitative, and **not a counter**. |
| Sustained-ligand desensitization | Real and **inverted** — the biology actively opposes accumulation. |
| **State on the target / in the niche** | The **only** substrate the dynamics favour (see §4) — and nothing known marks a target cell as "inspected N times". Engineering it means writing durable state onto a tumour cell you do not control. |
| Synthetic circuit in an engineered cell product | **The most tractable branch.** A recombinase/CRISPRa-style counter is a known synthetic-biology primitive — but no NK or CAR-NK implementation was located this night, and it inherits the K3 problem whole. |

### 4. The two arms, run against each other

30-day horizon, mean contact 20 min (exponential), 3 strikes / 90 min dwell threshold, counter half-life
7 days, 4,000 simulations per cell. **P(rule fires on a silent target):**

| n effectors | enc/day | **Arm A** (per-effector counter) | **Arm B-local** (single contact) | **Arm B-target** (cumulative on target) |
|---|---|---|---|---|
| 1 | 5.0 | **1.000** | 0.803 | 1.000 |
| 3 | 5.0 | 1.000 | 0.811 | 1.000 |
| 10 | 5.0 | 1.000 | 0.809 | 1.000 |
| 50 | 5.0 | 0.993 | 0.806 | 1.000 |
| **300** | **5.0** | **0.037** | 0.828 | **1.000** |
| 1 | 0.2 | 0.518 | 0.066 | 0.611 |
| 300 | 0.2 | 0.000 | 0.065 | 0.609 |

**(b) Effector turnover is decisive, and it kills Arm A.** At 5 encounters/day, Arm A's firing
probability collapses from **1.000 with a single effector to 0.037 with 300** — because a per-cell counter
restarts at zero for every new effector. Arm B-target is **completely unaffected** (1.000 throughout),
because its state is on the target, not the effector. **NK cells recirculate; a tumour cell in a lesion is
inspected by many different NK cells, not the same one repeatedly. That is the physiologically realistic
regime, and it is the regime in which Arm A does not work.**

**(a) Sparse encounters do NOT discriminate — this corrects the brief.** The brief predicted that
sparseness separates the arms: *"a timer keyed on continuous exposure never fires if contacts are brief
and widely spaced, whereas a counter still accumulates."* That holds only against **Arm B-local** (0.066).
**Arm B-target is cumulative, not continuous**, and under sparseness it fires *slightly more often than the
counter* (0.611 vs 0.518). **The brief conflated "continuous" with "cumulative."** One of the owner's two
named discriminating conditions therefore does not discriminate, and should be dropped from the lead rather
than carried forward.

---

## Kill criteria — evaluated

| Criterion | Verdict |
|---|---|
| **K0(a)** — Arm A natural mechanism is memoryless w.r.t. non-signalling encounters | **FIRES.** Three independent lines (licensing is developmental; NK memory is of engagement; sustained ligand desensitizes) all say no counter exists. |
| **K0(b)** — no engineered substrate could hold the count | **Does NOT fire.** A synthetic counter in a cell product is a standard primitive. **So Arm A survives only as an engineered branch** — the natural-mechanism claim is dead. |
| **K1** — misapplied premise (the watchdog never engages at all) | **NOT RESOLVED, and it is the sharpest remaining objection.** The whole frame assumes engage-then-disengage. If MHC-I-low cells are never productively engaged, or if the limiting step is NK *infiltration* rather than NK *decision*, counting is irrelevant however good the biology. **This sim cannot settle it** — it has no data on this tumour's immune infiltrate. |
| **K2** — Arm B has no integrator above the synapse timescale | **PARTIALLY FIRES.** Dwell-time sensing is real but resets on disengagement (Arm B-local: real, and useless at the owner's timescale). Arm B-target is the only dynamically viable form and has **no known substrate**. |
| **K3** — silence indistinguishable from benign quiescence | **Does NOT fire at tissue resolution** (1/54 with the AND-gate vs 14/54 without). **Unresolved at cell resolution**, which is where the owner's worry actually lives. |

## Calibrated confidence, per arm

| Claim | Confidence | Basis |
|---|---|---|
| **Arm A as natural biology does not exist as described** | **0.85** | Three independent literature lines, all adverse; each fails for a different reason. |
| Arm A as an **engineered** circuit is constructible | **0.60** | Synthetic counters are a known primitive, but **no NK/CAR-NK implementation was located this night** — not verified against a specific construct. |
| Arm B exists **at the synapse timescale** | **0.80** | Serial engagement and contact-duration heterogeneity established (PMID 26320254). |
| Arm B **integrates over hours-to-days** | **0.20** | No described mechanism; Arm B-local resets on disengagement. |
| Arm B-target **dominates Arm A under effector turnover** | **0.75** | Direct model result, robust across the grid; contact statistics are literature-informed ranges, not measurements. |
| **An AND-gate is NECESSARY** (silence alone is not safe) | **0.90** | 14/54 normal tissues flagged by silence alone, on real GTEx data. |
| An AND-gate is **SUFFICIENT** for safety | **0.25** | Bulk-tissue resolution; the test is optimistic by construction. |

---

## The honest bottom line for the owner

**The "three strikes" mechanism, as natural biology, is not known to exist, and the immune system appears
to be wired the opposite way** — persistent exposure *desensitizes*. The counting framing also loses to the
timing framing on its own dynamics: **under realistic effector turnover, a per-effector counter cannot
reach threshold, while a cumulative dwell-time integrator on the target is unaffected.** And of the owner's
two discriminating conditions, only one actually discriminates.

**What the lead does contribute, and it is real:** a **quantitative, real-data demonstration that the
AND-gate is necessary** — missing-self alone would flag **14 of 54 normal tissues**, concentrated in the
CNS. The catalog already carries missing-self + NKG2D-ligand as V4's Rank-1 framing, but it carried it as a
*qualitative* argument. **It now has a number, and a named residual false positive (testis) with no HLA-E
brake.** That is the output of this night, and it is an annotation on V4's existing framing rather than a
new mechanism.

**This is not softened into a forward hypothesis to keep the lead alive**, per the brief's pre-registration.
Arm A (natural) is **KILLED**. Arm B is **STALLED above the synapse timescale**. The engineered branch
survives, but its value does not come from counting.

## What I could not establish

- **K1 — whether the premise applies at all.** Needs immune-infiltrate data on this tumour (none exists).
  **This is the top gap and it gates everything else.**
- **Specificity at cell resolution.** GTEx bulk cannot see MHC-I-low sub-populations. The stem-cell-niche
  worry is **unresolved**, not answered.
- **Whether a synthetic encounter-counter has ever been built in an NK or CAR-NK product.** Searched; not
  located. Confidence 0.60 is on the *primitive*, not on a demonstrated construct.
- **Whether this tumour is MHC-I-low at all.** Never measured. The entire frame is conditional on it.
- **Protein-level confirmation.** All GTEx evidence is **transcript**-level. MHC-I surface presentation is
  heavily post-transcriptionally regulated, so transcript levels are a proxy with known failure modes.
- **The contact statistics.** Encounter rate, contact duration and effector turnover in a human sarcoma
  lesion are **not measured anywhere I could find**. The grid is a sensitivity analysis over plausible
  ranges, which is why the arm result is reported as a *direction* (turnover kills counters) rather than as
  a probability for this patient.

---

*Sim 12, 2026-12-19. Owner-originated lead L-W1, night 1 of the lead. **Does not reach `OWNER-READY`** —
per the brief, no arm may be promoted on a single night. Research simulation only — not medical advice,
not a diagnosis, not a testing or treatment recommendation.*
