# V3 — Hot Patching — NIGHT 22 (2027-01-01)

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a
> treatment plan.** `SCOPE.md` is normative and overrides this file. The unit of analysis is a **disease
> phenotype**, not a person. Nothing here assesses anyone's regimen, doses anything, or tells anybody
> when to act.
>
> **Written INCREMENTALLY as specialists landed** (per the `v3-lead` mandate, Output section). Sections
> appear in the order they were reconciled, not in order of importance.

**Lane:** V3 Hot-Patching, night 22. **Model:** `claude-opus-5`, named explicitly at spawn.
**Sim number:** 58 (`sims/58-te441t-sensitivity-v3-figures/`). **Specialists:** four, all `model: sonnet`,
outputs under `simulation-output/v3-hot-patching/v22/`.

**One-line summary.** This lane spent its budget on the repository's cheapest open item — a
with-and-without-`TE441T` sensitivity pass over every V3-owned DepMap CIC-branch figure (Sim 58) — plus a
re-read of the p300/CBP feasibility band against `NCT03568656`'s 36 dose arms, the arrest-vs-direct-regulation
confound at its third independent arrival, and a FET-machinery tolerability read. **It deliberately
excludes:** anything requiring a fetch that night 21 already showed to be blocked, any re-run of Sims
45–56, any claim from Sim 55's class-I panel in either direction, and any dietary recommendation.

**Confidence (whole output): medium.** The provenance work (Sim 58) is high-confidence because it is
arithmetic on bytes already checksummed on disk; the feasibility and tolerability reads are
medium-to-low because both rest on coverage gaps rather than on measurements in this disease.

---

## 1. `MHC-I Upregulation Candidates` — a TRADE-OFF, not a win

> **This section is first because the schema requires it, not because it is the strongest thing in the
> file. It is reported as a trade-off and it got weaker tonight, not stronger.**

**The standing trade-off wording, carried verbatim and unchanged** (`protocol-v5.md` §5 item 3;
`findings-ranking.md`; Sim 17 §4f): raising *HLA-B* **removes a missing-self signal**, and the *ULBP*
cluster is also PRC2-marked and also rises (*ULBP1* +0.71/+0.50, *ULBP2* +1.03, *ULBP3* +0.36/+1.18), as
does ***HLA-E*, the NKG2A brake** (+0.65 in RDES). EZH2 inhibition does not simply "make the tumour
visible": it **re-routes the kill mechanism**, from NK missing-self toward CD8/NKG2D, while partly arming
the NKG2A brake. **Which arm dominates is unknown and unmeasured** — confidence **0.70** that the
direction of the trade-off is real, **no confidence offered on the net.**

**`CONFLICT-1` is not rescued tonight and I am not attempting to rescue it.** The published round-cell
data point against the bridge: **PMID 21191066** (raising class I made Ewing cells *resistant*; lowering it
did not raise killing; 3-D spheroids with higher class I were highly resistant) and **PMID 18657862**
(inducing or antibody-blocking class I did not significantly change lysis; what correlated with lysis was
NKG2D and DNAM-1 ligand density). The honest V3 position remains that **the charge is not wrong but too
simple in BOTH directions** — EZH2i moves three NK-relevant ligand classes at once, in different
directions. Confidence **0.60** in that framing; falsifier below in §7.

### 1.1 ⚠⚠ Night 21's Sim 55 cuts against this vector, and it is folded in rather than around

**`CD274`/PD-L1 was the MOST-OPENED promoter of all 22 under BOTH estimators and EXCEEDS `HLA-B` under
both** (+1.2808 siQ / +1.0764 siS, concordant across two independent siRNAs). Consequence, stated as V4
stated it: **`[FH-N18.1]` is ASYMMETRICALLY SUPPORTED — its co-induction WARNING is better evidenced than
its single-deficit-RELIEF PREMISE.**

**What this means for V3's bridge, in one sentence:** the half of the bridge that predicts a *cost*
(co-induction of an inhibitory ligand alongside the intended one) now has better chromatin evidence than
the half that predicts a *benefit*. **That is a worse position than V3 held on night 20, and it is
V3's own bridge that got worse.**

**The bounds on that, carried in full and not minimised:** one cell line, **zero biological replicates, no
p-value**, **chromatin not surface protein**, a **driver-REMOVAL** experiment rather than an EZH2i or
p300/CBPi experiment, and **fusion-contingent on a coin-flip posterior** (D1 0.311 ≈ D4 0.306). It
therefore constrains a **combination design**, not any single agent.

⚠ **I quote no Sim 55 class-I number in either direction** — its adequacy gate `K-55-A0` failed on clause
(iv) and the Arm-B verdict flips from 0-of-10-up to 9-of-10-up between two indefensible estimators. The
`CD274` result above is the one item V4 reported as **robust to the normalisation choice**, which is why
it is the only one cited.

### 1.2 The branch problem is unchanged and it is the deeper objection

**On the CIC-DUX4 (D1) branch an EZH2 inhibitor may be the wrong tool altogether.**
`L-D1-MHCI-chromatin` (FH-N6.1, **0.55**, `CORROBORATED` across nights 6 and 9, **explicitly NOT
promoted**): class-I **promoters look competent** on that branch — *HLA-B* carries H3K4me3 in 0/3 primary
tumours and 0/4 cell-line samples as the least-active gene, while *NLRC5*'s own promoter is **open in
7/7** — and yet the module is transcriptionally **low**. If that holds, the lever there is a
**transactivator, not chromatin**, on a branch carrying one of the two joint-highest posteriors.
⚠ **The named route to test it is a verified dead end** (CIC-DUX4 repressive-mark chromatin outside
`GSE248040`/`GSE248117` does not exist; night 8 verified this). **I am not listing repositories for it
again** — this row may be structurally un-promotable on current public data.

**Sim 44's `IB120` arm still says both things at once, and both belong here:** the transactivator-mediation
prediction **HOLDS** and *NLRC5* **leads** the class-I module on knockdown (*NLRC5* +2.6050, *TAP1*
+1.6170, *ULBP2* +1.1518) — **the opposite of Sim 34's `K-34-C1`, which is 1–1 CONTESTED and NOT
retracted** — **and the dissociation cuts against V3 harder**: a 2.6-log₂ rise in the transactivator
delivered **0.04 log₂** in *HLA-B*. **Saturation is an unexcluded explanation** (*HLA-B* starts at 10.30
on an array whose observed maximum is 14.63). Mandatory caveats: n = 4 vs 2, one lab, no p-value,
transcript only, expression profiling **by array**, and **shRNA — a perturbation, not a dependency
screen.** It does **not** close `L-D1-CRISPR-N0`.

### 1.3 The one human datum on the V3 → V4 bridge, and its existence is the finding

**`NCT03568656` Part H1 — CCS1477 (inobrodib) + atezolizumab — is the ONLY p300/CBP-inhibitor ×
checkpoint human datum anywhere in this project, and it sits directly on this lane's V3 → V4 bridge.**
⚠⚠ **`n` = 7, 5 of 7 with a serious AE. SEVEN PATIENTS. No inference is drawn from those numbers — its
EXISTENCE is the finding.** `Clinical-Trial`, confidence **0.95** that the arm exists and was conducted,
**no confidence offered** on any efficacy or safety direction from it.

### 1.4 Alkylator axis for this section

**UNTOUCHED** for the epigenetic MHC-I-priming route itself — no documented PK/PD interaction between
EZH2 inhibition, p300/CBP inhibition or BET inhibition and any of the five backbone agents (vincristine,
doxorubicin, cyclophosphamide, ifosfamide, etoposide). ⚠ **The one PROTECT exception on V3's track
(PRC2/EZH2 → *SLFN11*) is NOT banked**, for the two recorded reasons: it is
`[no direct citation for SLFN11 modulation in CIC-DUX4; mechanism inferred from the PRC2→SLFN11
literature and the §4 cell-state posterior]`, and **ADR-0021 is explicit that SLFN11 IHC and BH3 profiling
carry ≈ 0 EVSI here because the clinical course already bought that information** — simultaneously a
reason the prediction is plausible and a reason measuring it would change nothing. ⚠ And on the Ewing
branch the thread it rests on is **KILLED** (`L-V3-SLFN11`, 0.20): Ewing lines are *SLFN11*-**high**
(median 6.51 log2 TPM+1, 97.7th pan-cancer percentile), A673's *SLFN11* locus carries **zero H3K27me3**,
and *SLFN11* knockout gives round-cell lines a **fitness gain** (+0.170 vs −0.024, p = 6.8 × 10⁻¹⁰).
**There is nothing at that locus for an EZH2 inhibitor to de-repress.**

---

## 2. ⭐⭐ PRIORITY 1 — Sim 58, the `TE441T` with-and-without sensitivity pass

*(This section is completed in §5 below, after the pre-registration. Pre-registration first, per
ADR-0030 and ADR-0034.)*

---
</content>
