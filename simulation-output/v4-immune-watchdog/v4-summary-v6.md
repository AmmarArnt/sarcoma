# Vector 4 — Immune Watchdog Summary (Run 6)

**Status: COMPLETE.** Written **incrementally** — each section was committed to disk as its specialist
landed, so that an interrupted run still leaves a usable artifact. Reconciliation was never deferred to
the end.

Summary: Reconciliation of four Run-6 V4 specialist files (Checkpoint/T-cell, NK, Microbiome–Immune,
Neoantigen-Vaccine — all authored 2026-12-27, live verifications stamped that date) into one ranked,
**track-separated**, driver-tagged candidate list for a chemo-responsive, Ewing-like, **driver-unresolved**
small round-cell sarcoma (`CASE-BASELINE.md`, Era B), re-stated against a V3 → V4 MHC-I bridge that was
**downgraded to a hypothesis under test on 2026-12-27**.

Confidence: **low-to-medium, and lower than Run 5's** — not because new evidence went against V4, but
because the step V4's leading route depended on stopped being a bridge. Three structural facts cap this
vector: (1) **surface peptide–MHC-I has never been measured in this tumour class**, so the central premise
of both the T-cell and the vaccine routes is unmeasured in *both* directions; (2) **immune-infiltrate data
on the index phenotype does not exist** (K1, §3); (3) the driver is a coin flip (**D1 0.311 ≈ D4 0.306**,
overlapping 90% CIs), so roughly half the posterior has no fusion target at all.

**Research simulation / hypothesis generation only. Not medical advice, not a diagnosis, not a testing or
treatment recommendation.** The unit of analysis is a **disease phenotype, not a person** (`SCOPE.md`). No
dosing, no start/stop/delay/substitute/sequence instruction, no assessment of any individual's regimen, and
**no timing of any intervention to any individual's treatment window**. The post-chemotherapy
minimal-residual-disease (MRD) window appears in this file **only as a mechanistic claim about this
disease** (§7). Published trial exposures appear in prose, as what a study administered. Regulatory and
trial status is **perishable** and is date-stamped **2026-12-27** throughout; night 14's checks
(2026-12-26) were treated as expired and re-verified.

---

## 0. Input status — what this vector was and was not given

| Required input | State | How it is recorded |
|---|---|---|
| V3 `MHC-I Upregulation Candidates` section, run 6 | **PRESENT** (`simulation-output/v3-hot-patching/v3-summary-v6.md`, 2026-12-27) | Consumed in full, including its seven-item MAY / MAY NOT list. See §1. |
| mRNA-vaccine team summary, run 6 | **NOT DISPATCHED — the input is UNEXAMINED** | See §0.1. `python scripts/dispatch.py gate` returns **exit 2** for this reason, with the V3 leg `ok`. |

### 0.1 The mRNA-team input is UNEXAMINED — not absent, not negative, not infeasible

`mrna-vaccine-lead` **was not dispatched for run 6.** Tonight's two lanes were drawn at random and came up
V1 and V4; the mRNA lane was not among them.

**That input is therefore UNEXAMINED. It is not absent, it is not negative, and it is not infeasible.**
Nobody looked. A reader must be able to tell a claim this project disproved from one it never examined,
and this is the second kind. Any future reader who finds no mRNA-platform content in run 6 should not read
that as a null result: run 5's mRNA summary exists and was not superseded, refuted, or re-checked tonight.

**Conclusions in this file that would have consumed mRNA-team input, and therefore carry an UNEXAMINED
dependency rather than a resolved one:**

| Conclusion | Why it needed the mRNA lane | Status |
|---|---|---|
| **C-1. Personalised mutanome mRNA/LNP vaccine (CLIN-3)** — platform immunogenicity, anti-PEG/anti-LNP pre-existing immunity, and whether prior mRNA-platform exposure alters take-rate | The mRNA lane owns LNP/TLR platform immunology and pre-existing-platform-immunity evidence | **UNEXAMINED.** The run-5 anti-PEG prevalence figure was *not* carried forward because the Neoantigen specialist could not re-verify it. Peptide, DC-lysate, CAR and oncolytic-virus entries do **not** carry this dependency. |
| **C-2. Vaccine-induced or adjuvant-induced NK / innate activation** as a contributor to the NK route (NK-1, NK-2) | The mRNA lane owns documented innate/NK modulation by the BNT162b2 platform | **UNEXAMINED.** The NK route's primary mechanism (activating-ligand engagement) does **not** depend on it; only the "innate bystander boost" variant does. |
| **C-3. Systemic inflammatory-context modifier** on the inflammation-state lens (§6) | The mRNA lane owns persistent low-grade inflammation / cytokine-profile findings | **UNEXAMINED.** §6's inflammation-state reasoning stands on ADR-0006 alone and is not contingent on this. |
| **C-4. Checkpoint-pathway modulation** by prior mRNA-platform exposure | The mRNA lane owns documented checkpoint/cytokine-milieu effects | **UNEXAMINED.** No checkpoint entry's rank in §4 turns on it. |

**Net effect on the ranking: none of the top five entries changes rank because of C-1…C-4.** The
dependency is real but peripheral to what ranks highest, and it is recorded here rather than silently
dropped.

---

## 1. What the MHC-I bridge downgrade costs V4, concretely

V3 downgraded the MHC-I bridge **from a bridge to a hypothesis under test**, re-stated its primary leg as
**p300/CBP inhibition on the D1 branch only** at `Preclinical-Animal` / abstract level, and carried it at
**confidence 0.25**. `protocol-v5.md` built V4's immune strategy on that bridge as a *standing* step. It is
not one.

**Three of V3's MAY-NOTs bind this file absolutely, and are honoured throughout:**

1. **There is NO surface-protein claim anywhere in V3.** Every MHC-I statement there is **transcript or
   chromatin**, never surface peptide–MHC. **No entry in this file assumes surface presentation was
   measured.** This cuts in *both* directions and that symmetry is the single most important correction of
   the night: it is equally unproven that this tumour's class-I surface density is **low**. The
   "MHC-I-low" premise that makes the NK missing-self argument attractive is **itself unmeasured in this
   phenotype.**
2. **The `+0.2895` class-I module rise is NOT quoted as a standing positive anywhere in this file.** It
   fell on night 13 when its own pre-registered compositional control `K-37-B1` fired (within-sample
   percentile rank **+1.403** against a declared **+2.000** bar; replicate panel medians interleave,
   two-sided Mann–Whitney 3v3 **p = 1.0000**); `L-D1-CAUSAL` dropped **0.45 → 0.25**. The arithmetic was
   correct; the *interpretation* was withdrawn.
3. **No additivity is assumed anywhere for p300/CBP inhibition plus a retinoid arm.** They are expected to
   antagonise (RAR/RXR uses p300/CBP as an obligate coactivator). Treated as a **combination-design
   constraint**, not a safety claim.

### 1.1 Named V4 entries that were resting on the bridge, and what is left of them

| V4 entry (as carried in `protocol-v5` / run-5 V4) | What it assumed | What is left of it after 2026-12-27 |
|---|---|---|
| **"Epigenetic priming → anti-PD-1"** — EZH2i or p300/CBPi to raise class-I, then checkpoint blockade | A *standing* priming step that raises surface pMHC-I | **Demoted from a combination candidate to a hypothesis-under-test.** The p300/CBP leg is `Preclinical-Animal`/abstract (PMID 41299516, imChCDS mouse CIC::DUX4 model, abstract-level), **D1-branch only (≈42% of the posterior as D1+D2)**, confidence 0.25, and **whether its readout is surface protein is itself `[VERIFY]`.** The EZH2 leg has **no vehicle anywhere** (NDA 211723 withdrawn effective 2026-06-22, 91 FR 37120; never any EU authorisation; never any round-cell indication) and its measured class-I effect is **Ewing / P1, two lines, one night**. **Rank dropped from the top of the clinical track to CLIN-4.** |
| **"Anti-PD-1 monotherapy / CPI combinations"** as a near-term option | That priming would supply the presentation the tumour lacks | **Survives only as a conditional, and the condition cannot currently be checked.** SARC028 (PMID 28988646, NCT02301039) **missed its primary endpoint in both cohorts**; the **Ewing cohort was 0/13**. The conditional is now explicitly "conditional on a *surface* class-I measurement that has never been made in this tumour class." → **CLIN-2.** |
| **"Junction-specific vaccine / junction TCR-T"** | Both a confirmed fusion *and* presentation | **HOLD, on two independent grounds** (§5.2). Unchanged by tonight except that the second ground (presentation) is now weaker, not stronger. |
| **"Personalised mutanome vaccine"** | Presentation, plus enough somatic variants to vaccinate against | **Downgraded.** Downstream of an unproven priming step *and* limited by low TMB, for which no verified figure exists in CIC-rearranged sarcoma (the premise rests on an abstract-only Ewing atlas, PMID 42674817, `[VERIFY]`). → **CLIN-3.** |
| **"NKG2A / HLA-E blockade"** | Implicitly, a class-I-family readout | **Re-framed, and the re-framing is a finding.** HLA-E surface density tracks **classical class-I peptide supply** (its canonical ligand is the leader peptide of HLA-A/B/C). So **HLA-E transcript is the wrong readout for the NKG2A brake**, and if classical class-I is genuinely low, the NKG2A brake may be **weak for the same reason the T-cell route fails** — which is an argument *for* the NK route, not against it. → **CLIN-5, and candidate row `L-V4-HLAE-PEPTIDE`.** |
| **"Missing-self NK engagement"** | **Nothing from the bridge** | **Unaffected, and it rises by default to the top of the clinical track** — see §2 for the important correction to how this is usually argued. |

### 1.2 The cost in one sentence

**The bridge downgrade does not refute any V4 entry; it removes the step that converted V4's largest group
of entries (every CD8-T-cell-dependent route: checkpoint blockade, every vaccine, junction TCR-T) from
"mechanistically blocked" to "plausibly unblocked" — so that group falls back behind the one route that
never needed it.**

---

## 2. The missing-self route — and the correction to how this project has been arguing it

This vector's standing framing, carried from `docs/05-attack-vectors.md` and the run-5 summary, is: *an
MHC-I-low tumour that evades CD8 T cells is, for the same reason, an NK target.* Tonight's NK specialist
went to the primary Ewing literature and **the data do not support that framing as stated.** This is a
correction V4 should have made earlier.

**What the Ewing-family data actually show** (`Preclinical-Cell`, Directness **P1** — Ewing lines, not
CIC-DUX4 lines; abstract-level, `[VERIFY]`):

- Killing of Ewing lines by NK cells is driven by **NKG2D plus DNAM-1** engagement of activating ligands.
  **Inducing or antibody-blocking class I did not significantly change lysis** (PMID 18657862).
- Lowering class I on monolayers **did not raise** NK killing either (PMID 21191066).
- The one quantitative study found a **class-I threshold**, not a gradient: **raising** class I made cells
  resistant, and 3-D spheroids with higher class I were **highly resistant** (PMID 21191066).

**So the corrected framing is:** the NK route is **not driven by low class I — it is driven by activating
ligand density, and it is *threshold-gated* by class I.** It is therefore **orthogonal to V3, not
downstream of it**, and the only thing that damages it is **V3 priming succeeding and crossing that
threshold.**

**What that means for tonight.** The NK route's **rank within V4 rises as the priming story weakens**,
because everything it competes with just lost its enabling step while it lost nothing. **Its absolute
efficacy is unchanged** — this is a re-ranking, not new evidence for NK therapy. That distinction is the
whole point and it must not be smoothed over in the catalog.

**It also creates a genuine, named combination conflict for the orchestrator:** **V3 priming and the V4 NK
route are antagonistic in principle.** If p300/CBP inhibition does raise class I on the D1 branch, it
moves cells *across* the PMID 21191066 resistance threshold and should make them **worse** NK targets
while making them better T-cell targets. The catalog currently carries both as compatible. They are not
assumed additive, and they may be mutually subtractive.

### 2.1 The strongest objection to the NK route, and it is serious

**The cells that make the missing-self premise true also carry the signal that disables the effector.** In
paired SARC028 **Ewing** biopsies, the poor-response neighbourhood was **class-I-low, IFN-low and
TGF-β-high** (PMID 40627445, abstract-level, `[VERIFY]`). TGF-β is a canonical NK suppressor. Supporting
objections:

- NK function is **impaired at diagnosis** in Ewing patients (n = 11), and prolonged contact with sarcoma
  cells **reversibly downregulates NKG2D / DNAM-1 / NKp30** (PMIDs 18657862, 23624801) — NK exhaustion is
  documented in this family, not hypothetical.
- **GD2-CAR-NK failed to clear Ewing xenografts** (PMID 28197367) — the most direct negative result
  available for the cellular version of this route.
- **NK presence in the index tumour is unmeasured** (K1, §3).
- A heavily pretreated host — and this phenotype's defining course includes **prior whole-lung
  irradiation** — may have an attrited NK compartment. **No data were found on NK function after
  whole-lung irradiation in sarcoma** (PubMed only was searched).

---

## 3. K1 — unresolved for twelve consecutive nights. Stated plainly.

**K1 is the question of whether the L-W1 immune premise applies to the INDEX phenotype. It has been
unresolved for TWELVE consecutive nights.**

**Immune-infiltrate data on the index phenotype does not exist.** Not "has not been found" — **does not
exist.** No infiltrate measurement, no immune contexture, no class-I immunohistochemistry, no NK or T-cell
quantification has been published for this phenotype.

The most that can be said is night 8's bound, **`L-W1-K1-bound`**: **cytotoxic lymphocytes are present in
7/7 Ewing tumours** — which is **one rung down the Directness ladder (P1, Ewing, not CIC-DUX4 and not the
index phenotype)**, and which was **pre-registered as a bound before the data were read**. It **bounds**
K1; it does **not** resolve it. The only human immune record the Neoantigen specialist located in this
tumour class at all is **a single CIC::DUX4 case report** (PMID 40128305) — n = 1.

**This file does not approximate K1, does not substitute for it, and contains no conclusion that needs it
resolved.** Every entry below is written so that it survives K1 being open, or is explicitly marked as
gated on it. Where a route needs an immune contexture that has never been measured — the microbiome
→ T-cell-priming story most of all (§5.3) — that is said in place rather than assumed away.

---

## 4. Transactivator-limited or chromatin-limited? — V4's question more than V3's

This is the thread that gained the most functional evidence this window, and neither challenge to the
bridge touches it. **It is V4's question rather than V3's, because it does not change whether a
chromatin drug works — it changes whether a chromatin drug is the right drug class at all, and the thing
being restored is V4's input.** The evidence below is **read from the nightly lane, not re-derived**
(`leads-register.md` rows `L-V34-NLRC5`, `L-V34-NLRC5-FUNC`, `L-V34-NLRC5-IFNLOW`,
`L-V34-NLRC5-SARCOMA-GAP`, `L-V34-HLAB`; `handoff/HANDOFF.md` nights 13–14).

### 4.1 The state of the evidence, with its holes left in

**For a transactivator limitation (necessity half) — `L-V34-NLRC5-FUNC`, 0.88, nights 13–14:**
*NLRC5* knockdown collapses the **whole nine-gene class-I module** in an **interferon-high β-cell line**
(GSE202852, EndoC-βH1, siNLRC5 vs siCT, 6 paired replicates): *HLA-B* **−1.335**, *PSMB9* **−1.038**,
*TAP1* **−0.922**, **6/6 sign agreement each**, module median **−0.8307** at the **0.00th percentile of
10,000 random nine-gene panels**, housekeeping **0.0111**, and it is **not** a general interferon collapse
(*STAT1* flat, **−0.0118**). **Tier `Preclinical-Cell`. Directness P3/P4 — a pancreatic β-cell line is not
a sarcoma and not a tumour.**

**The hole in the necessity half — `L-V34-NLRC5-IFNLOW`:** **without interferon the gene reads 0.483 /
0.689 TPM, below the detection floor, so three of four conditions were NOT EVALUABLE.** The knockdown
result exists **only in the interferon-high condition.** That is exactly the condition this tumour's
poor-response neighbourhood is *not* in (PMID 40627445: IFN-low). **The necessity result is therefore
measured in the one state where the route is least likely to be the operative constraint here.**

**For sufficiency — GSE233194, mouse B16F10, *NLRC5* gain-of-function, P4, post-hoc:** targeted
demethylation raises the class-I module **+2.086 while the interferon programme moves the opposite way**
(*Oas1a* **−3.948**, *Isg15* **−2.065**, 6/6 sign agreement) — **which no interferon bystander effect can
produce.** That internal control is the single strongest thing about this axis: it rules out the most
obvious confound. It is still **mouse melanoma, post-hoc, P4.**

**The gap — `L-V34-NLRC5-SARCOMA-GAP`, 0.90, `STALLED`, verified from the positive side:** there is **no
*NLRC5* perturbation with a transcriptional readout in any sarcoma model in any public repository.** LINCS
holds **21 *NLRC5* signatures, every one CRISPR-KO, in 19 named cell lines, not one a sarcoma.** Per
ADR-0026 this is a *searched* absence with the sources named (ENCODE, LINCS, GEO, by name with counts);
**not searched: unpublished laboratory data.**

**The chromatin side has not vanished, and the two are not exclusive.** `L-V34-HLAB` (0.85) holds that
**H3K27me3 selectively marks *HLA-B*** vs *HLA-A*/*HLA-C* in **A673** — now on two assays, two labs, two
peak callers (ENCODE ChIP-seq 0.588/0.652; GSE291134 CUT&RUN 0.672/0.672, with *HLA-A* 0.000) — **but the
axis that never changed is the cell line: A673 is the only round-cell line in ENCODE with H3K27me3.**
Meanwhile `L-D1-MHCI-chromatin` (0.55, **explicitly not promoted**) holds that class-I **promoters look
competent**: *HLA-B* carries H3K4me3 as the **least-active** gene in **0/3** primary tumours and **0/4**
cell-line samples, while ***NLRC5*'s own promoter is open in 7/7** — and yet the module is
transcriptionally low.

### 4.2 My reading of the question

**The honest answer is that the two hypotheses are not cleanly separable on current data, and the most
defensible reading is that the class-I deficit on the D1 branch is *input*-limited rather than
*chromatin*-limited — where "input" means the IFN → NLRC5 transactivation axis, and NLRC5 is a node on it
rather than the whole of it.**

The reasoning, and I want the weak links visible:

1. **An open *NLRC5* promoter in 7/7 with a low module is the observation that does the work.** If the
   transactivator's own locus is accessible and its targets are still low, the limitation sits **upstream
   of chromatin at that node** — in the signal that drives the transactivator, not in the mark that
   silences it. That is a chromatin *observation* arguing against a chromatin *lesion*.
2. **But `L-V34-HLAB` says a chromatin lesion exists at *HLA-B* specifically**, and the two can both be
   true: an allele-selective H3K27me3 lesion at one locus is compatible with a module-wide input deficit at
   the other eight. **They are not competing explanations of the same observation; they are explanations of
   different observations.** Anyone who reports this as "transactivator, therefore not chromatin" has
   over-read it — including, if it says so, this file's own summary line. **`L-V34-HLAB` is also one cell
   line, which is what caps it.**
3. **The IFN-low context is the decisive unknown.** The necessity evidence exists only where IFN is high;
   the index phenotype's nearest analogue neighbourhood is IFN-low. **If the limitation is IFN-input, the
   lever is an IFN-axis intervention, not an epigenetic one and not an NLRC5-directed one** — and nothing
   NLRC5-specific would be needed or sufficient.
4. **No causal test exists in any sarcoma.** `L-D1-CAUSAL` is **0.25** after night 13;
   `L-V34-NLRC5-SARCOMA-GAP` is `STALLED` at 0.90. **The hypothesis is well-posed and untested in this
   lineage.** It should not be reported as established in either direction.

### 4.3 What it changes for every V4 entry that assumed epigenetic priming would raise visibility

**If the deficit is input-limited, epigenetic priming is the *wrong drug class, not an under-dosed one*.**
Concretely, for V4:

- **It does not merely lower the confidence on CLIN-4 (epigenetic priming → checkpoint); it changes the
  kind of claim CLIN-4 is.** A low-confidence right-class candidate is improved by better dosing, a better
  agent, or a bigger trial. A wrong-class candidate is not improved by any of those. **CLIN-4 is now
  carried as a candidate that may be categorically mis-specified**, and that is a different disposition
  from "promising but weakly supported."
- **It promotes an IFN-axis route from nowhere to a named alternative** — and makes it V4's most
  interesting *new* line of the night. **IFN-γ is the physiological *NLRC5* inducer**, and it raised
  *NLRC5* and HLA-ABC in an MHC-I-deficient breast line (PMID 31900803, `Preclinical-Cell`,
  **off-lineage**). In SARC028 Ewing biopsies, **IFN response and HLA-I correlated**, and the poor-response
  neighbourhood was **IFN-low, HLA-I-low, TGF-β-high** (PMID 40627445, abstract-level, `[VERIFY]`). That
  is a coherent, testable picture: the deficit co-segregates with the *input*, not obviously with a mark.
- **But the IFN route carries the inflammation-state cost squarely (§6), and it is not a free swap.** An
  IFN-axis intervention raises **PD-L1** and **HLA-E** alongside class I — i.e. it installs two brakes
  while releasing one — and **on the D1 branch a reported DUX4–STAT1 antagonism, if real, would block the
  route outright.** That antagonism is `[VERIFY]` and unverified; it is named as a falsifier below, not as
  a finding.
- **It does not touch the NK route at all** (§2), which is now the only major V4 route that is independent
  of *both* the chromatin and the transactivator readings.
- **For the vaccine track it changes nothing and helps nothing.** A vaccine needs **surface peptide–MHC**.
  Whether the deficit is chromatin- or input-limited, **the measurement a vaccine actually requires has
  never been made in this tumour class.**

<!-- APPEND -->

</content>
