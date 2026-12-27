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

---

## 5. Ranked candidate list — two tracks, kept separate

**Ranking is by defensibility *for this phenotype*, not by evidence strength elsewhere, and a rank is not a
recommendation.** Per `CASE-BASELINE.md` §5a there is **no P0 anchor**: CIC-DUX4-direct evidence is
discounted to the D1+D2 posterior (≈0.42), Ewing/round-cell-family evidence is up-weighted, and
fusion-agnostic evidence keeps full weight.

Column key — **Bridge?** = does feasibility depend on the V3 MHC-I priming step (§1), and which V3 leg it
would need. **Fusion** = `fusion-agnostic` or `fusion-confirmed only`.

### 5.1 CLINICAL / EXPERIMENTAL TRACK — *for awareness and for a molecular tumour board to challenge. Nothing here is accessible or actionable, and nothing here is a suggestion to pursue anything.*

| # | Candidate | Mechanism (1 line) | Tier | Directness | Fusion | Bridge? | Status, live-verified 2026-12-27 |
|---|---|---|---|---|---|---|---|
| **CLIN-1** | **Missing-self / activating-ligand NK engagement** (framework, not a drug) | NK lysis of round-cell lines is driven by **NKG2D + DNAM-1** ligand density and is **threshold-gated** — not driven — by class I (§2) | `Mechanistic`, on `Preclinical-Cell` premises | **P1** (Ewing lines; **no CIC-DUX4 line tested**) | fusion-agnostic | **No — and it is the only major route independent of both the chromatin and the transactivator readings.** *Antagonistic* to a successful bridge, not dependent on it | Framework. PMIDs 18657862, 21191066 (abstract-level, `[VERIFY]`) |
| **CLIN-2** | **Anti-PD-1 ± anti-CTLA-4**, conditional on a **surface** class-I measurement | PD-1/PD-L1 and CTLA-4 release of an existing CD8 response | `Clinical-Trial` — **and the trial result is negative in the nearest cohort** | P2 sarcoma / **P1 Ewing** | fusion-agnostic | **Conditionally — and the condition cannot currently be checked** | **SARC028** PMID 28988646, NCT02301039 **COMPLETED**: primary endpoint **not met in either cohort**; STS 7/40, bone 2/40, **Ewing 0/13**. **A091401** PMID 29370992 (expansion 39343511), NCT02500797. **NEW TONIGHT: `NCT07089992` (URSa-1, pembrolizumab in ultra-rare sarcomas, explicitly including CIC-rearranged) is `RECRUITING`, last update 2026-07-27** — I verified this myself against the v2 API on 2026-12-27. **F2.** |
| **CLIN-3** | **GD2-directed ADCC** (dinutuximab beta) | Anti-GD2 IgG1 recruits NK/myeloid ADCC — **MHC-I-independent** | `Clinical-Trial` (phase 1, Ewing) | P1 | fusion-agnostic (surface antigen, not junction) — **but GD2 in the index tumour is unmeasured** | No | **`NCT06839703`** "International Phase I Trial of Dinutuximab Beta With VDC/IE in GD2-Positive Ewing Sarcoma", **`RECRUITING`**, last update 2026-10-29 (verified by me, 2026-12-27). **F3.** |
| **CLIN-4** | **IL-15 superagonist axis** (N-803 / nogapendekin alfa inbakicept) | IL-15Rβγ agonism expands and arms NK and memory CD8 — **does not require tumour class I for the NK arm** | `Established` **for BCG-unresponsive NMIBC only**; `Preclinical-Cell/Animal` in Ewing | P3 for the indication; P1 for the preclinical | fusion-agnostic | No (NK arm) | **Anktiva BLA 761336**, original approval **2024-04-22**, label indication **BCG-unresponsive NMIBC with BCG** — i.e. **no sarcoma indication by any authority**. **`NCT07261657`** (N-803 pilot, synovial and myxoid/round-cell liposarcoma after adoptive cell therapy) **RECRUITING**. **EMA status NOT VERIFIED** (fetch 403). **F3 for sarcoma.** |
| **CLIN-5** | **Allogeneic NK transfer / CAR-NK** | Adoptive effector supply, bypassing host NK attrition | `Clinical-Trial` for allogeneic NK; **CAR-NK is `Preclinical-Animal` only** | P2/P3 | fusion-agnostic (surface targets: GD2, IL1RAP, MCAM, EphA2) | No | `NCT05634369`, `NCT07410676` recruiting. **`NCT02100891` (STIR) TERMINATED — slow enrolment (15/20), NOT futility** (ADR-0013: R0/feasibility, not R1). **Negative result to carry: GD2-CAR-NK failed to clear Ewing xenografts (PMID 28197367).** **F3 / F5.** |
| **CLIN-6** | **Autologous tumour-lysate DC vaccine given after chemotherapy**, ± lymphocyte infusion | Whole-lysate antigen supply avoids needing a known junction or a called neoantigen | `Clinical-Trial` (non-randomised) | **P1 — Ewing/RMS cohort** | fusion-agnostic | **Partly** — still needs tumour-side presentation to kill | PMID 26823601. This is the **only vaccine entry with round-cell-family clinical data at all**. **F4.** |
| **CLIN-7** | **IFN-axis / *NLRC5*-input route to class I** (§4) — *the night's new line* | IFN-γ is the physiological *NLRC5* inducer; if the deficit is input-limited, this is the right class and epigenetic priming is the wrong one | `Mechanistic`; `Preclinical-Cell` **off-lineage** | **P3/P4** (β-cell line, mouse melanoma, breast line) | fusion-agnostic as a mechanism class; the D1-branch argument is **D1-contingent** | **No — it is the *alternative* to the bridge, not a user of it** | PMID 31900803 (off-lineage); PMID 40627445 (SARC028 Ewing biopsies, abstract-level, `[VERIFY]`); `L-V34-NLRC5-FUNC` 0.88. **No agent, no trial, no sarcoma test. F5 / concept.** |
| **CLIN-8** | **NKG2A (monalizumab) and TIGIT / anti-PVR receptor blockade** | Release NK and CD8 inhibitory brakes | `Mechanistic` here; `Clinical-Trial` **and negative** in other tumours | P3 | fusion-agnostic, **unchecked on the CIC branch** | **Indirectly, via HLA-E peptide supply** (§1.1) | **`NCT05378425` (NTX-1088, anti-PVR) is `ACTIVE_NOT_RECRUITING`, last update 2026-04-24 — I verified this myself 2026-12-27; `immune-watchdog-expansion.md` still says "recruiting" and is now stale.** Anti-TIGIT phase 3s failed: **SKYSCRAPER-01** final OS HR 0.87, P = .22 (PMID 42507968, abstract-level). **Monalizumab status NOT VERIFIED and not asserted.** |
| **CLIN-9** | **Epigenetic priming → checkpoint blockade** (p300/CBPi on D1; EZH2i) | Raise class-I transcript, then release the brake | `Preclinical-Animal` (p300/CBP, abstract) / `Preclinical-Cell` (EZH2i) | **CIC-DUX4-direct but discounted to D1+D2 ≈ 0.42** (p300/CBP); **Ewing/P1, two lines, one night** (EZH2i) | **branch-specific — D1 only** | **Entirely. Confidence 0.25.** | **Demoted from the top of this track. Carried as possibly *categorically mis-specified*, not merely weakly supported (§4.3).** EZH2 leg has **no vehicle**: NDA 211723 withdrawn effective **2026-06-22** (91 FR 37120); **no EU authorisation ever**; **no round-cell indication ever**. **F5-global** (tazemetostat) / **F3** (successors, none with a sarcoma arm). |
| **CLIN-10** | **Personalised mutanome vaccine** (mRNA or peptide) | Vaccinate against whatever somatic variants exist | `Clinical-Trial` in melanoma/pancreatic; **`Theoretical` here** | P3 | fusion-agnostic **but gated by low TMB** | **Yes** | **No verified TMB figure exists for CIC-rearranged sarcoma**; the low-TMB premise rests on an abstract-only Ewing atlas (PMID 42674817, `[VERIFY]`). **Carries the UNEXAMINED mRNA dependency (C-1).** **F5.** |
| **CLIN-11** | **Oncolytic virus as in-situ vaccination** | Artificial danger-signal generation (ADR-0019) | `Clinical-Trial` in sarcoma broadly; **`Theoretical` for this phenotype** | P2 broad / **no round-cell data** | fusion-agnostic | Indirect and unproven | **`NCT03069378` (T-VEC + pembrolizumab, ORR 30%) is `ACTIVE_NOT_RECRUITING`, last update 2026-06-18 (verified by me 2026-12-27).** Per ADR-0019, **Ewing/round-cell data show LOW susceptibility and no CIC-DUX4 OV data exist.** Gating experiment remains a tropism screen. |
| **CLIN-12** | **FMT ± checkpoint blockade** | Reconstitute a response-associated community | `Clinical-Trial` (melanoma) | **P3 at best** | fusion-agnostic | Yes (needs checkpoint to work) | Verified at abstract level, `[VERIFY]`: Baruch 3/10, Davar 6/15, **MITRIC 0/12 with immune toxicity in 6/12**, **TACITO missed its primary endpoint (P = 0.053)**. **No sarcoma-eligible FMT trial found** (searched ClinicalTrials.gov text search; **EU CTIS and ChiCTR not searched** — ADR-0026). **F5 for this phenotype.** |
| **CLIN-13** | **Junction-specific vaccine / junction TCR-T** | A fusion-breakpoint neoepitope | `Theoretical` here | n/a | **`fusion-confirmed only` — HOLD** | Yes | **HOLD on two independent grounds (§5.2).** `NCT06094101` (PerVision) is `RECRUITING` (verified 2026-12-27) **and requires fusion-breakpoint RNA-seq data as an inclusion criterion**, which this phenotype does not have. |

**Unowned effector arm, flagged for the orchestrator:** **Vδ2 γδ T cells** mediate **MHC-independent** ADCC
against GD2⁺ Ewing (PMID 26942051, `Preclinical-Cell`, P1, abstract-level). No V4 specialist owns this. It
sits mechanistically between CLIN-1 and CLIN-3 and is **fusion-agnostic and bridge-independent** — i.e. it
has exactly the properties that rank highest tonight, and nobody has worked it. **Recommend the
orchestrator assign it.**

### 5.2 The two-step fusion argument, which is stronger than the usual one-step caveat

Junction-directed constructs fail here for **two independent reasons**, and both must be stated:

1. **Existence.** A junction target exists only if a CIC fusion does — **≈0.42 of the posterior (D1+D2)**.
   The remaining ≈0.56 (D3, D4, D5) has **no junction at all**, and D4 phenocopy alone is 0.306, within
   overlapping 90% CIs of D1's 0.311.
2. **Specification.** **Even on D1 the fusion is *cryptic*** — the breakpoint sequence, and therefore the
   peptide, is **unknown**. No construct can be designed. **This binds independently of step 1**: resolving
   the fusion's existence would not by itself yield a target.

### 5.3 DIETARY TRACK — *deliberately short. Mechanism and food sources only; no dose, no protocol, no instruction.*

**Overall assessment of this track, stated first because it is the honest headline:** the Microbiome–Immune
specialist's own confidence that this axis matters at all in this phenotype is **low — about 0.15–0.20, a
judgement, not a computed figure** — and I accept that. **The dietary track in V4 is adjunctive at best and
may be nothing.**

**The non-transfer argument, which is mechanistic and not a hedge.** The entire microbiome–checkpoint
evidence base is **melanoma and NSCLC** — Routy 2018 (**PMID 29097494**), Gopalakrishnan 2018, Davar 2021
(**PMID 33542131**), Spencer 2021 (**PMID 34941392**). **It does not transfer cleanly.** Those cohorts were
selected for tumours with **high mutational burden**, an **existing T-cell-inflamed phenotype**, and a
checkpoint drug with **real single-agent activity in that disease**. **None of the three holds here:** in
SARC028, **0 of 13 Ewing patients responded**, so there is almost nothing for a microbiome effect to
*modulate*; the Ewing resistant neighbourhood is **TGF-β-high, IFN-low, HLA-I-low** (PMID 40627445); and
the index phenotype's immune contexture **has never been measured** (K1, §3). **Directness: P3 at best**
(solid tumour with a named mechanism), **not P1/P2.**

| # | Candidate | Mechanism | Tier | Fusion | Honest limit |
|---|---|---|---|---|---|
| **DIET-1** | **Dietary fibre → SCFA (butyrate)** | Colonic fermentation; SCFA shift Treg/effector balance | `Dietary-Observational` (human assoc.) / `Preclinical-Animal` (mechanism) | fusion-agnostic | **Two-sided and this is the point:** high blood butyrate associated with **resistance** to anti-CTLA-4 (PMID 32358520), while butyrate **enhanced** CTL/CAR-T function ex vivo (PMID 34210970). **Systemic SCFA exposure at the tumour was not established**; Era-A concentration figures are `[VERIFY]`. Colonic concentrations are high, systemic low. |
| **DIET-2** | **Fermented foods / dietary-pattern diversity** | Community diversity and reduced inflammatory markers | `Dietary-Observational` | fusion-agnostic | Wastyk *Cell* 2021 (**PMID 34256014** — the run-5 file's PMID and year were both wrong). Immune-marker endpoints in **healthy volunteers**, not tumour outcomes. |
| **DIET-3** | **Vitamin D3 and zinc — only where a deficiency is documented** | VDR target genes; zinc is required for NK development | `Mechanistic` + deficiency-correction literature | fusion-agnostic | **Held, not recommended.** Correcting a documented deficiency and supplementing a replete person are different questions with different evidence, and this file addresses neither to any individual. |
| **DIET-4** | **Probiotics / live biotherapeutic products** | Introduce putative response-associated taxa | — | fusion-agnostic | **DO NOT RECOMMEND. Documented harm, not theoretical:** probiotic bacteraemia and fungaemia are reported in immunocompromised hosts, and probiotic use associated with **worse** outcome in the melanoma cohort (Spencer 2021, PMID 34941392). **Probiotic bacteraemia rates in neutropenic sarcoma patients could not be established.** |
| **—** | **Beta-glucan, curcumin, EGCG and similar "NK-boosting" compounds** | — | — | — | **EXCLUDED on concentration mismatch.** Cell-line effects at µM concentrations with no achievable dietary plasma level. Excluded rather than padded (golden rule 4 / §9 conventions). |

**The antibiotic signal — reported as an association, and it cannot become an instruction.** The strongest
and most reproducible finding in this literature is the **negative** one: peri-checkpoint broad-spectrum
antibiotic exposure associates with worse outcome (Cancer Cell 2026 meta-analysis, **PMID 42945960**, OS HR
**1.49** across 116 cohorts). **But an NSCLC-only meta-analysis found no ORR difference and non-significant
RCT post-hoc estimates (OS HR 1.20, p = 0.07), and its own authors favour confounding** (PMID 42269396).
The confounding is structural: **antibiotics mark infection, which marks sicker patients.** **Causality was
not established.** Whether anyone should receive an antibiotic is an oncology and infectious-disease
decision about a person, and is **out of scope here entirely** (`SCOPE.md` §1, §3).

**Chemotherapy-interaction screen (VDC/IE — vincristine, doxorubicin, cyclophosphamide, ifosfamide,
etoposide), run via `sarcoma-chemo-interactions`:** the relevant axes are CYP3A4/P-gp, ROS-dependent
chemotherapy, and **live biotherapeutic products in a neutropenic host** (DIET-4). Cyclophosphamide's
antitumour effect is itself partly microbiota-dependent in mice (Viaud 2013, **PMID 24264990**,
`Preclinical-Animal`) — which is a reason this axis is *interesting*, not a reason it is actionable.
**Screening was limited to PubMed abstracts; DrugBank and product labels were not queried, so "none found"
is scoped to those sources.**

### 5.4 Direct evidence in this tumour class — stated once, for every entry above

**For every entry in §5.1 and §5.3, direct CIC-DUX4 / index-phenotype evidence is `None direct`, with
exactly one exception:** PMID **41299516** (imChCDS mouse CIC::DUX4 model, read at **abstract level**),
which states that CIC::DUX4 inactivation or P300/CBP inhibition "restores MHCI expression." **Whether its
readout is surface protein is itself `[VERIFY]`**, and it weighs only with D1+D2 (≈0.42). Everything else is
transferred evidence, and its rung is given per entry.

---

## 6. The inflammation-state lens (ADR-0006), applied rather than cited

**Tumour-promoting inflammation, anti-tumour immune activation, and treatment toxicity are three different
states. Lowering inflammation is not the same as improving anti-tumour immunity.** Three places in this
file where that distinction changes the conclusion:

- **The IFN-axis route (CLIN-7) is the clearest case.** It *raises* inflammatory signalling and that is the
  **intended** effect — it is reaching for state 2, anti-tumour activation. Any reasoning that treats
  "reduce inflammation" as the immune goal would score CLIN-7 as a harm. **It also installs two brakes
  while releasing one** (PD-L1 up, HLA-E up), which is a *state-2* cost, not a state-1 one. These are
  different ledgers and must not be netted against each other.
- **DIET-1 (fibre → SCFA) is where this project is most likely to confuse the three.** Butyrate's
  best-documented systemic effect is **Treg expansion and reduced inflammatory tone** — state 1 down. That
  is exactly consistent with the finding that high blood butyrate associated with **resistance** to
  anti-CTLA-4 (PMID 32358520). **A candidate can lower inflammation and lower anti-tumour immunity at the
  same time, and butyrate is the concrete example.** Any catalog entry that justifies fibre on
  "anti-inflammatory" grounds for immune benefit is making precisely the error ADR-0006 names.
- **The TGF-β-high resistant neighbourhood (PMID 40627445) is state 1 *and* an effector brake at once** —
  which is why it is the strongest objection to CLIN-1 (§2.1) rather than merely a prognostic marker.

---

## 7. Timing relative to the MRD window — a mechanistic claim about this disease, and the study design that would test it

**Scope, stated before the content.** What follows is a claim about **when, mechanistically, a window opens
and closes in this disease**. It is **not** advice about when anyone should act, and it is **not** tied to
any individual's treatment schedule (`SCOPE.md` §4).

### 7.1 The mechanistic claim

Per ADR-0021, the post-chemotherapy MRD window is **in principle the most favourable immunological moment
this disease course presents** — lowest tumour burden, lymphodepletion-driven homeostatic rebound,
synchronous antigen release from chemotherapy-induced cell death — **and it closes on its own.** **All of
ADR-0021's citations are `[VERIFY]`, which is why this is forward-lane only.**

**The claim that does real work for V4 is a differential one, and it is the reason timing is a first-class
mechanistic question here rather than an afterthought:**

> **NK cells reconstitute before T cells. Therefore NK-dependent modalities (CLIN-1, CLIN-3, CLIN-4,
> CLIN-5) have a mechanistic timing advantage early in the window that T-cell-dependent modalities
> (CLIN-2, CLIN-6, CLIN-10, CLIN-13) do not — the latter face a lymphodepleted repertoire exactly when
> antigen release is highest.**

**And this is where I have to be honest about the state of that premise. "NK cells reconstitute before T
cells" could NOT be verified tonight.** Both the Checkpoint and the NK specialist went looking
independently; **neither found a citable source.** The one non-HSCT paediatric cohort located (PMID
38767518) **measured counts only**; a 1994 study (PMID 8155498, n = 11) **did not measure NK at all.**
The ordering is a widely-repeated principle from the haematopoietic-stem-cell-transplant literature that
**this project has not verified**. It is carried as **`Theoretical`, `[VERIFY]`, and it is load-bearing for
the differential claim above** — if it is wrong, the NK-vs-T timing advantage disappears and §7.1's
differential collapses to "the window is good for everything," which is a much weaker and much less useful
statement.

### 7.2 Additional confound that must travel with any window claim

**Chemotherapy response is confounded with setting** (ADR-0021). A deep response observed in the
first-line setting is not evidence of the same biology that would obtain later, and the index phenotype
also carries **prior whole-lung irradiation**, whose effect on the NK compartment could not be established
in sarcoma at all (§2.1).

### 7.3 What study design would test a window claim

**The claim to be tested, stated falsifiably:** *in this disease, effector reconstitution kinetics after
VDC/IE-class chemotherapy order NK before T, and the immunological favourability of the post-chemotherapy
interval is a function of that ordering rather than of tumour burden alone.*

**Design — a prospective, non-interventional, serial-sampling immune-reconstitution cohort.** It is
non-interventional by construction, which is what makes it askable at all without proposing that anyone's
treatment be timed:

1. **Population.** Round-cell sarcoma patients receiving VDC/IE-class chemotherapy, enrolled irrespective
   of fusion status, **stratified a priori into fusion-confirmed and fusion-unconfirmed strata** — the
   stratification is the point, because it is what would let the result speak to this phenotype rather than
   to Ewing alone.
2. **Sampling.** Peripheral blood at a fixed schedule relative to each cycle and after the last cycle;
   **paired tumour tissue at whatever time points the clinical course already produces** (no biopsy added
   for research — tissue budget is a real constraint here, `diagnostic-information-gain-layer.md`).
3. **Primary readout — the ordering itself.** Absolute NK (CD56^bright/CD56^dim), CD8, CD4 and Treg counts
   **plus function, not counts alone** — the single most important design point, because the one existing
   paediatric cohort failed precisely by measuring counts only. Function: NKG2D/DNAM-1/NKp30 surface
   density, degranulation (CD107a) against a round-cell target, and TCR repertoire diversity.
4. **Co-primary readout — the measurement this whole vector lacks.** **Surface peptide–MHC-I on tumour
   cells by flow cytometry or quantitative immunohistochemistry (W6/32), with β2-microglobulin, and HLA-E
   measured separately.** Nothing in V3 or V4 has ever measured this in this tumour class, and no window
   claim can be interpreted without it.
5. **Pre-registered falsifier.** **If NK functional recovery does not precede CD8 functional recovery, the
   differential claim in §7.1 is dead**, and the window argument reverts to a tumour-burden argument that
   says nothing about *which* modality the window favours.
6. **Pre-registered confound control.** Enrol a comparator stratum receiving the same regimen in a
   different line of therapy, so that "response" is not confounded with "setting" (§7.2).
7. **Why it has not been done.** Round-cell sarcomas are too rare for a dedicated trial of this size, and
   immune-reconstitution sampling is almost never co-registered with serial tumour antigen-presentation
   readouts in sarcoma. **It would require a consortium, not a centre.**

---

## 8. V3 priming dependencies and cross-vector synergy candidates

**Every V4 entry whose feasibility depends on MHC-I restoration, and the exact V3 step it needs:**

| V4 entry | V3 priming step it requires | State of that step |
|---|---|---|
| CLIN-2 (checkpoint) | p300/CBP inhibition on D1 (V3 primary leg), or any route that raises **surface** class I | **Hypothesis under test, 0.25, D1-only, transcript/chromatin readout only** |
| CLIN-6 (DC-lysate vaccine) | Same — partially; whole-lysate priming supplies antigen but not tumour-side presentation | Same |
| CLIN-9 (epigenetic priming → checkpoint) | **Is** that step | Same, **and possibly the wrong drug class (§4.3)** |
| CLIN-10 (mutanome vaccine) | Same, plus adequate TMB | Same; **TMB unverified in this tumour class** |
| CLIN-12 (FMT) | Indirect — needs checkpoint blockade to be working | Same |
| CLIN-13 (junction vaccine/TCR-T) | Same, plus a fusion that is both present and specifiable | **HOLD on two grounds (§5.2)** |
| CLIN-8 (NKG2A/HLA-E) | **Inverse dependency** — HLA-E surface density tracks classical class-I peptide supply | Re-framed (§1.1) |
| **CLIN-1, CLIN-3, CLIN-4, CLIN-5, CLIN-7** | **None** | **Independent of the bridge** |

### 8.1 Priming + effector combinations, surfaced as cross-vector synergy candidates — with one that is a conflict, not a synergy

- **SYN-1 (genuine, and the catalog's strongest priming+effector pair if the bridge ever firms up):**
  **p300/CBP inhibition (V3, D1 branch) + anti-PD-1 (V4 CLIN-2).** Both legs are weak; the pairing's value
  is that the V3 leg is the *only* driver-branch-direct experimental statement in the asserted direction.
  **Conditional on the bridge, which is at 0.25. Not additive-by-assumption.**
- **SYN-2 (genuine, and bridge-independent — therefore the one to prefer tonight):** **GD2 ADCC (CLIN-3) +
  IL-15 axis (CLIN-4) or allogeneic NK (CLIN-5).** Antibody supplies the targeting, IL-15 supplies and arms
  the effector, and **neither needs class I**. The documented failure of GD2-CAR-NK in Ewing xenografts
  (PMID 28197367) is the reason to prefer **ADCC with a supplied/armed NK compartment** over a CAR
  construct, not a reason to abandon the target.
- **SYN-3 (genuine, V2 ↔ V4):** anything that lowers tumour-promoting inflammation without lowering
  anti-tumour activation — but see §6; this is the pair most likely to be mis-scored.
- **⚠ CONFLICT-1 — and the orchestrator must carry it as a conflict, because `protocol-v5` currently
  carries these as compatible: V3 MHC-I priming and the V4 missing-self NK route (CLIN-1) are
  antagonistic in principle.** Per PMID 21191066, **raising** class I made Ewing cells **resistant** to NK
  lysis, with a threshold rather than a gradient. **A successful bridge should make the tumour a better
  T-cell target and a worse NK target at the same time.** They are not assumed additive; they may be
  mutually subtractive, and the catalog should not present "prime then unleash both arms" as a free lunch.
- **⚠ CONFLICT-2 (carried from V3, restated because it bounds a V4 combination):** **p300/CBP inhibition +
  retinoid differentiation are expected to antagonise** (RAR/RXR requires p300/CBP as an obligate
  coactivator). **No additivity assumed.** `Mechanistic`, `[no direct citation; mechanism inferred from
  RAR/RXR coactivator requirement]`, untested in any sarcoma model.

### 8.2 Cross-vector flags for the other leads

- **To V3:** HLA-E transcript is the wrong readout for the NKG2A brake (§1.1); and CONFLICT-1 means a
  successful MHC-I bridge has an immunological *cost* on the NK axis that V3's framing does not currently
  price in.
- **To V2:** §6's three-state distinction is the same one V2's anti-inflammatory track must make; butyrate
  (DIET-1) is the shared concrete example.
- **To V1:** none this run.

---

## 9. Forward Hypotheses

Bold in hypothesis space, never dressed up as evidence. All are `Theoretical` or `Mechanistic`, all carry
an explicit falsifier, and none is pruned by the confirmatory-lane downgrades above (golden rule 5).

### `[Forward Hypothesis] FH-1 — The class-I deficit on the D1 branch is interferon-INPUT-limited, not chromatin-limited.`
**Tier: `Mechanistic`.**
**Statement.** On the D1 branch the class-I presentation module is low because the **IFN → NLRC5
transactivation input is low**, not because a repressive chromatin mark is holding the promoters shut.
**Therefore an epigenetic primer is the wrong drug class, not an under-dosed one.**
**Mechanistic basis.** *NLRC5*'s own promoter is **open in 7/7** while the module is transcriptionally low
(`L-D1-MHCI-chromatin`, 0.55); *NLRC5* knockdown collapses the entire nine-gene module without a general
interferon collapse (module median **−0.8307**, 0.00th percentile of 10,000 random panels, *STAT1* flat
**−0.0118**); NLRC5 gain-of-function raises the module **+2.086 while the interferon programme falls**
(*Oas1a* −3.948, *Isg15* −2.065, 6/6) — an internal control no bystander effect can produce; and in
SARC028 Ewing biopsies IFN response and HLA-I **co-segregate**, with the poor-response neighbourhood
IFN-low / HLA-I-low / TGF-β-high (PMID 40627445).
**Design that would test it.** The gap is named and searched: **no *NLRC5* perturbation with a
transcriptional readout exists in any sarcoma model in any public repository** (LINCS holds 21 *NLRC5*
signatures, all CRISPR-KO, in 19 named cell lines, none a sarcoma). So: *NLRC5* knockdown **and** IFN-γ
stimulation in round-cell sarcoma lines **including at least one CIC-DUX4 line**, with RNA-seq **plus
surface W6/32 flow cytometry**, run at the **IFN-low baseline** — because the existing necessity result is
only evaluable in an IFN-high cell (*NLRC5* reads **0.483 / 0.689 TPM**, below the detection floor, without
interferon, which is why **three of four conditions were NOT EVALUABLE**).
**Falsifier.** **If an EZH2 or p300/CBP inhibitor raises *surface* class I in a CIC-DUX4 line to the same
degree as IFN-γ does, the input-limitation hypothesis is wrong** and the chromatin reading stands.
Equally: if *NLRC5* knockdown at an IFN-low baseline leaves the module unchanged, NLRC5 is not the
operative node.
**Why not yet tested.** No sarcoma *NLRC5* perturbation exists anywhere, and the field has approached
class-I restoration in sarcoma through epigenetic agents because those had vehicles.

### `[Forward Hypothesis] FH-2 — D1 and D4 predict DIFFERENT class-I headroom, so a class-I restoration assay is simultaneously a driver-discriminating experiment.`
**Tier: `Mechanistic`. This is the hypothesis I would most like the orchestrator to carry forward, because
it links V4's central unknown to the repository's central unknown.**
**Statement.** If **D1 (cryptic CIC-DUX4)** is true, the fusion protein is *actively* suppressing class I
via P300/CBP (PMID 41299516), so the locus has **headroom** and is **de-repressible** by removing the
suppressor. If **D4 (phenocopy)** is true, there is no such fusion-driven suppression, and class-I state is
whatever the lineage and microenvironment make it — **no particular headroom is predicted.** **The two
leading driver hypotheses, currently a coin flip (0.311 vs 0.306), therefore make divergent, measurable
predictions about an immunological phenotype.**
**Mechanistic basis.** The only driver-branch-direct experimental statement available asserts that
CIC::DUX4 inactivation *or* P300/CBP inhibition restores MHC-I in a mouse CIC::DUX4 model. That is a claim
about a **causal chain specific to D1**, not a general property of round-cell sarcoma.
**Design that would test it.** Measure **surface** pMHC-I (W6/32 + β2M, flow and quantitative IHC) at
baseline and after P300/CBP inhibition across round-cell lines **split by branch**, reporting the three
CIC-DUX4 lines individually (ADR-0029/0030: declare estimator, threshold, detection floor and pseudocount
before the run). **Prediction: CIC-DUX4-branch lines show low baseline surface class I with large
inhibitor-induced headroom; phenocopy-branch lines show either normal baseline or no headroom.**
**Falsifier.** **If both branches behave identically** — same baseline, same headroom — **the immunological
phenotype carries no driver information and FH-2 is dead.** It would also weaken PMID 41299516's
interpretation as a CIC::DUX4-specific mechanism.
**Honest limit, stated inside the hypothesis.** **None of the three CIC-DUX4 lines is in the DepMap CRISPR
matrix (n = 0)**, and the DepMap **expression** Ewing cohort (24 lines) and **CRISPR** Ewing cohort (27
lines) **share only 17 lines** — so this cannot be answered from existing public perturbation data at all
and requires wet-lab work in named lines. **n = 3 on the CIC-DUX4 branch is a direction, not a probability.**

### `[Forward Hypothesis] FH-3 — V4's two effector arms are mutually exclusive: there is an OPTIMUM class-I density, not a maximum.`
**Tier: `Mechanistic`.**
**Statement.** Because NK lysis of round-cell lines is **threshold-gated** by class I while CD8 killing
**requires** it, **successful MHC-I priming converts the tumour from an NK target into a T-cell target
rather than adding one to the other.** The therapeutically correct target is therefore an **intermediate**
class-I density matched to whichever effector arm is actually available in the host — not "as high as
possible."
**Mechanistic basis.** Raising class I made Ewing cells **resistant** to NK lysis and 3-D spheroids with
higher class I were **highly resistant** (PMID 21191066); inducing or blocking class I **did not change**
lysis driven by NKG2D + DNAM-1 (PMID 18657862). Against that, CD8 killing is strictly pMHC-I-dependent.
**Design that would test it.** A **class-I titration**: round-cell lines across a graded range of surface
class I (IFN-γ dose–response, or inducible *NLRC5* / *B2M*), assayed in parallel for **NK lysis** and for
**antigen-specific CD8 lysis**, in both monolayer and spheroid format. **Prediction: the two curves cross.**
**Falsifier.** **If NK lysis is flat across the full class-I range in 3-D format, the threshold is an
artefact of monolayer assays** and FH-3 is wrong — the arms are independent and CONFLICT-1 dissolves.
**Why it matters.** If the curves cross, "prime then unleash both arms" is not a strategy, and every
catalog entry that pairs V3 priming with an NK modality needs re-specifying.

### `[Forward Hypothesis] FH-4 — The first surface immunopeptidome of this tumour class would test the V3 bridge at the only readout that matters.`
**Tier: `Theoretical`.**
**Statement.** Immunopeptidomics (mass-spectrometric elution of peptide–MHC) of CIC::DUX4 models **with and
without** a P300/CBP inhibitor would establish **how many peptides are presented**, and **what fraction map
to somatic mutations or to the fusion junction** — converting every transcript-level MHC-I claim in this
repository into a presentation-level one.
**Mechanistic basis.** Every MHC-I statement in V3 is transcript or chromatin. **A transcript rise can fail
to become surface presentation** at any of several steps (peptide supply, TAP transport, immunoproteasome
composition, β2M availability) — and note that `L-D1-LOADING-SPLIT`'s refutation on night 14 is
**explicitly silent on the immunoproteasome half**, because HEK293T does not express it (*PSMB8* absent,
*PSMB9* below floor).
**Falsifier.** **If the inhibitor raises class-I transcript without raising eluted peptide count, the
bridge is broken at the loading step** — which would be the most informative negative result available to
this project, and would simultaneously explain why a transcript-level bridge has never translated.
**Why not yet tested.** Immunopeptidomics needs large cell numbers and specialist mass spectrometry, and no
group has applied it to this tumour class.

---

## 10. Atypical-case notes — driver applicability

The index phenotype has **no confirmed fusion**, and the two leading driver hypotheses are a **coin flip**
(**D1 cryptic CIC-DUX4 0.311 ≈ D4 phenocopy 0.306, overlapping 90% CIs**; Sim 13, ADR-0021/0022/0025).
**"Not CIC-DUX4" is not established either**, and **D1 must not be reported as leading.**

**`fusion-confirmed only` — will NOT apply if there is no fusion:**
- **CLIN-13** junction-specific vaccine / junction TCR-T — **HOLD on two independent grounds (§5.2)**;
  `NCT06094101` (PerVision) requires fusion-breakpoint RNA-seq as an inclusion criterion.
- **CLIN-9's p300/CBP leg**, as a *class-I* argument specifically — it rests on PMID 41299516, a
  **CIC::DUX4** model, and applies to **D1+D2 ≈ 0.42 of the posterior and not the rest**. The *drug class*
  is fusion-agnostic; the *MHC-I rationale for using it* is not.
- **FH-2** is explicitly branch-discriminating by design — that is its purpose, not a limitation.

**`fusion-agnostic` — may apply to atypical (fusion-unconfirmed) cases as well, which is most of V4:**
CLIN-1 (missing-self / activating-ligand NK), CLIN-2 (checkpoint blockade), CLIN-3 (GD2 ADCC), CLIN-4
(IL-15 axis), CLIN-5 (allogeneic NK / CAR-NK against **surface** targets), CLIN-6 (tumour-lysate DC
vaccine — whole lysate needs no known junction, which is precisely why it survives here), CLIN-7
(IFN-axis), CLIN-8 (NKG2A/TIGIT), CLIN-10 (mutanome vaccine — fusion-agnostic but TMB-gated), CLIN-11
(oncolytic virus), CLIN-12 (FMT), and the entire dietary track.

**ADR-0029, applied rather than cited.** "Fusion-agnostic" is **checked, not assumed**, and tonight the
check mostly **could not be run**: no V4 entry's surface-antigen or ligand premise has been evaluated on
the CIC-DUX4 branch at all. **GD2 (CLIN-3), B7-H3, MAGE-A4 and NY-ESO-1 expression in this phenotype are
all unmeasured**, and **none of the three CIC-DUX4 lines is in the DepMap CRISPR matrix (n = 0)**, so every
CRISPR-derived number anywhere in this vector is an **Ewing-proxy P1 number**. Where a dependency is joined
to an expression level, note that the DepMap **expression** Ewing cohort (24 lines) and **CRISPR** Ewing
cohort (27 lines) **share only 17 lines — they are not the same cohort** (Sim 40 post-hoc addendum,
2026-12-27). **Candidate row `L-V4-SURFACEOME-SPLIT` (§13) is the branch-split that would convert these
from assumed to checked; it has not been run.**

---

## 11. What I could not establish

**What this summary deliberately excludes:** any statement about an individual; any dose; any
start/stop/delay/substitute/sequence instruction; any timing of anything to anyone's treatment schedule;
any assessment of any concurrent regimen; and any claim that surface antigen presentation has been measured
in this tumour class.

### 11.1 Measurement gaps in the index phenotype — the dominant limitation
- **Surface peptide–MHC-I has never been measured in this tumour class.** This is the load-bearing
  unknown for CLIN-2, CLIN-6, CLIN-9, CLIN-10, CLIN-13 and for the premise of CLIN-1. **It is unmeasured
  in both directions** — neither "low" nor "normal" is established.
- **K1 — immune-infiltrate data on the index phenotype does not exist** (§3). Twelve nights. Only bound:
  `L-W1-K1-bound`, P1. The only human immune record in this tumour class is **one case report** (PMID
  40128305, n = 1).
- **Unmeasured in this phenotype:** class-I state, NK presence, GD2, B7-H3, MAGE-A4, NY-ESO-1, the
  activating-ligand set (MICA/MICB, ULBP1-6, B7-H6), HLA-E, and TMB. **No verified TMB figure exists for
  CIC-rearranged sarcoma at all**; the low-TMB premise rests on an abstract-only Ewing atlas (PMID
  42674817, `[VERIFY]`).

### 11.2 Premises I could not verify, including one that is load-bearing
- **"NK cells reconstitute before T cells" has NO verified citation** (§7.1). Two specialists searched
  independently. **This is load-bearing for the differential timing claim**, and is carried `Theoretical` /
  `[VERIFY]`.
- **NK function after whole-lung irradiation in sarcoma: nothing found** (PubMed only searched).
- **The DUX4–STAT1 antagonism** that would block the IFN route on the D1 branch is `[VERIFY]` and
  **unverified**. It is named as a falsifier in §4.3, not as a finding.
- **ADR-0021's MRD-window citations are all `[VERIFY]`** → §7 is forward-lane only.
- **No full text was read** for any paper cited by any of the four specialists; all are abstract-level and
  tagged `[VERIFY]`, except the microbiome specialist's full-text read of Fields 2026 (PMID 41832741) and
  PMC12989120.

### 11.3 Status I could not verify live (and therefore do not assert)
- **EMA / EU status for N-803** — fetch returned **403**. Not asserted.
- **Monalizumab phase-3 status** — not verified, **not asserted**.
- **Afami-cel FDA full approval (reported 2026-06-22) and the lete-cel BLA timing** — **web search only**,
  not checked against Drugs@FDA. Treat as `[VERIFY]`.
- **Pembrolizumab / nivolumab label text** — not re-verified this session.
- **`NCT06126510`** — registry record last verified 2024-12, **flagged stale**.
- **No sarcoma-eligible FMT trial found** — searched ClinicalTrials.gov text search; **EU CTIS and ChiCTR
  not searched**, `NCT04264975` eligibility not checked (ADR-0026: this is a searched absence with sources
  named, **not** a claim that none exists).
- **Microbiome chemo-interaction screening** was limited to PubMed abstracts — **DrugBank and product
  labels not queried.**

### 11.4 Computations not run
- **No DepMap, expression or CRISPR computation was run by this lead tonight.** The branch-split that
  ADR-0029 requires for the surfaceome and ligand claims (`L-V4-SURFACEOME-SPLIT`, `L-V4-NK1`) **has not
  been run**. Those claims are therefore **read and written as Ewing / P1 claims**.

### 11.5 Red-team self-challenge (ADR-0017), results recorded
1. **Load-bearing assumption.** That the index tumour's **surface** class-I state resembles the
   D1/Ewing *transcriptional* picture at all. It is unmeasured.
2. **Disconfirmation — and I found two real ones, both of which cut against positions this project held.**
   (a) **PMID 21191066 contradicts V4's own standing missing-self framing**: raising class I made Ewing
   cells NK-*resistant* via a threshold, and lowering it did not raise killing. I corrected the framing
   rather than defending it (§2). (b) **The A091401 expansion abstract reports that gene fusions correlated
   with BETTER checkpoint outcomes** — which cuts against the "simple-translocation genome ⇒ poor
   checkpoint response" premise that underpins V4's pessimism about CLIN-2. **I could not resolve this and
   it is left standing as an unresolved tension, not explained away.**
3. **Alternative outside V1–V4.** The best hypothesis fitting the same "cold tumour" data from outside this
   vector's lane is a **myeloid/macrophage-compartment** explanation (TAM polarisation, CD47–SIRPα), which
   would make class-I state largely beside the point. It is only partly covered
   (`L-W1-K3-notgate-cd47`). **Flagged for the orchestrator as a possible supplementary team — not forced
   into V4**, per golden rule 8.
4. **Flip test.** **If surface class I turns out to be NORMAL in this phenotype, the ranking inverts**:
   CLIN-1 loses its premise and CLIN-2 gains considerably. **CLIN-1 is therefore tagged
   assumption-contingent**, on the same footing as a fusion-contingent entry.
5. **Steer audit.** The dispatch steered me toward the NLRC5 axis and toward "NK is the strongest lever."
   **I tested both rather than confirming them:** I **corrected** the NK framing against the steer (§2 —
   threshold-gated, not low-class-I-driven, and *antagonistic* to a successful bridge), and I **declined to
   report transactivator-vs-chromatin as resolved** (§4.2 — the two are not cleanly separable and
   `L-V34-HLAB` says a chromatin lesion also exists). A steer reframes the search; it supplies no evidence
   tier.

---

## 12. Corrections to prior-run artifacts (recorded, not edited)

I did **not** edit the files below. **Each item was found by live lookup this session (2026-12-27).**

**Citation errors in run-5 / Era-A V4 files:**

| Item | Prior file says | Live lookup gives |
|---|---|---|
| SARC028 | PMID 28988796 | **28988646** |
| A091401 | *NEJM* PMID 30501812 | ***Lancet Oncol* 29370992** |
| `NCT04196738` (cited for tazemetostat + pembrolizumab) | that combination | **an unrelated ARDS ventilation trial** |
| `NCT02890069` (cited for entinostat + pembrolizumab) | that combination | **a PDR001 combination phase 1** |
| SARC028 UPS response rate | 4/22 | **4/10** |
| Routy 2018 | PMID 29209380 | **29097494** |
| Davar 2021 | "likely 33509981" | **33542131** |
| Spencer 2021 probiotic finding | attributed to Routy, PMID 33579778 | **34941392** |
| Wastyk, *Cell* | "2022", PMID 35839772 | **2021, PMID 34256014** |
| `NCT04486378` | a urothelial trial | **a ctDNA-positive colorectal trial, TERMINATED, reason "Sponsor decision"** → ADR-0013 **unclassified**, not negative biology |

**Stale status in a standing layer:** `simulation-output/v4-immune-watchdog/immune-watchdog-expansion.md`
records **NTX-1088 / `NCT05378425` as recruiting**. **It is `ACTIVE_NOT_RECRUITING` as of my own live check
on 2026-12-27** (last update submitted 2026-04-24).

**⚠ SCOPE violations in Era-A V4 specialist files — these must NOT flow into any v6 synthesis or into
`protocol-v6`:**
- `v4-immune-watchdog/v3/nk-cell-activation.md` contains **person-level statements** that `SCOPE.md`
  forbids, including reference to "this patient's imminent high-dose ifosfamide" and vitamin D / zinc
  correction "for this patient."
- `v4-immune-watchdog/microbiome-immune.md` contains a **"Patient Context Integration"** regimen assessment
  and a **"Recommendation for this patient"** section.
**None of this was carried forward into this file.** Flagged for the orchestrator to decide whether those
files need in-place retraction.

---

## 13. Candidate lead-register rows — for the orchestrator to triage

**I did not write to `simulation-output/leads-register.md`.** Nine candidate rows, none promoted, none
`OWNER-READY`:

| Candidate ID | Claim | Suggested confidence | Kill criterion | Independence |
|---|---|---|---|---|
| `L-V4-SARC028-CLASSI-IFN` | Low HLA-I **co-occurs with** low IFN response in round-cell anti-PD-1 non-response | 0.50 | IFN response and HLA-I uncorrelated in an independent round-cell cohort | Literature (PMID 40627445), abstract-level |
| `L-V4-IFN-INPUT` | The D1 class-I deficit is **IFN-input-limited** rather than chromatin-limited (FH-1) | 0.30 | An epigenetic agent raises **surface** class I in a CIC-DUX4 line as much as IFN-γ does | Shares data with `L-V34-NLRC5-FUNC` — **not independent of it** |
| `L-V4-HLAE-PEPTIDE` | **HLA-E surface, not transcript,** tracks classical class-I peptide supply — so HLA-E transcript is the wrong readout for the NKG2A brake | 0.30 | HLA-E surface density independent of classical class-I in a round-cell line | Mechanistic |
| `L-V4-NK-THRESHOLD` | **Ewing NK susceptibility is threshold-gated by class I**, not driven by its absence (§2; FH-3) — and therefore **V3 priming and the V4 NK route are antagonistic** | 0.45 | NK lysis flat across a full class-I titration in 3-D format | Literature-derived (PMIDs 21191066, 18657862) → `PRELIMINARY`. **This is a design constraint, like `L-W1-K3`, not something to act on.** |
| `L-V4-BRANCH-HEADROOM` | **D1 and D4 predict different class-I headroom**, so a class-I restoration assay is driver-discriminating (FH-2) | 0.25 | Both branches show identical baseline and identical inhibitor-induced headroom | Novel tonight; **not runnable in silico** (no CIC-DUX4 line in the CRISPR matrix) |
| `L-V4-SURFACEOME-SPLIT` | Branch-split of surface targets (`CD276`, GD2-synthesis enzymes, `STEAP1`, `PRAME`, `ENPP1`) across **24 Ewing vs 3 CIC-DUX4** DepMap lines, three CIC-DUX4 values listed individually, estimator/threshold/pseudocount declared before the run (ADR-0029/0030) | — (design) | The three CIC-DUX4 lines do **not** fall below the Ewing median | **NOT RUN.** Must state which cohort each number came from (expression 24 vs CRISPR 27, 17 shared) |
| `L-V4-IMMUNOPEPTIDOME` | Immunopeptidome of CIC::DUX4 models ± p300/CBP inhibitor — **the first surface pMHC-I measurement in this tumour class** (FH-4) | — (design) | Transcript rises without eluted-peptide rise ⇒ bridge broken at the loading step | **NOT RUN.** Tests the V3 bridge itself |
| `L-V4-MB1` | Antibiotic–outcome association is confounded; a **chemotherapy-only negative control** would separate confounding from causation | 0.15 | The association persists in a chemo-only cohort with no checkpoint exposure | Design proposal, retrospective public data |
| `L-V4-MB2` | Stool features correlate with tumour IFN/HLA-I score | 0.15 | — | **`STALLED` on availability.** Searched: PubMed, ClinicalTrials.gov, Europe PMC full text of PMC12989120. **Not searched: dbGaP, EGA, SRA microbiome submissions** (ADR-0026) |

**Also for triage, not a lead:** the **ten citation errors and the stale NTX-1088 band** in §12, and the
**two SCOPE violations** in Era-A V4 files.

---

## 14. Process record

- **Gate:** `python scripts/dispatch.py gate` → **exit 2** on 2026-12-27. V3 leg **`ok`**; mRNA leg
  outstanding **because that lane was not dispatched** (§0.1). Proceeded on the dispatching agent's
  explicit direction, with the mRNA input recorded as **UNEXAMINED**.
- **Grounding:** `python scripts/openmed_ner.py --team v4-lead` ran, **exit 0**, 88 rows →
  `simulation-output/v4-immune-watchdog/v6/v4-lead.grounding.tsv`. All four specialists also ran their team
  models at **exit 0**. **Noted honestly:** "small round cell sarcoma" was recognised only as the truncated
  span "round cell sarcoma", and in the Checkpoint specialist's run some gene symbols were mis-tagged and
  `NTX1088` appears only inside a merged span. **Grounding is not fact-checking and supplies no tier.**
- **Live verification by this lead, 2026-12-27**, ClinicalTrials.gov v2 API: `NCT07089992` **RECRUITING**
  (upd. 2026-07-27) · `NCT06839703` **RECRUITING** (upd. 2026-10-29) · `NCT06094101` **RECRUITING** (upd.
  2026-04-28) · `NCT03069378` **ACTIVE_NOT_RECRUITING** (upd. 2026-06-18) · `NCT05378425`
  **ACTIVE_NOT_RECRUITING** (upd. 2026-04-24) · `NCT02301039` **COMPLETED** (upd. 2020-09-25). Specialists
  additionally verified ~75 PMIDs via `scripts/pubmed_fetch.py` and ~20 further NCT records this session.
- **Research-assist models (ADR-0024): NOT RUN by this lead.** No `rank` / `dedupe` / `transfer` / `entail`
  call was made from this thread; specialists retrieved via `pubmed_fetch.py` directly. **Recorded as NOT
  RUN rather than implied** — and in any case a score is never a tier, a citation, or a verification, and
  never clears a `[VERIFY]` tag.
- **`sarcoma-pre-output-check` run** before finalising; Part D results recorded in §11.5.
- **Files not touched** (other agents' tonight): `leads-register.md`, `findings-ranking.md`, `handoff/`,
  `CLAUDE.md`, any `protocol-v*.md`, anything under `.claude/`, `v1-rate-limiting/`, `v3-hot-patching/`.
- **`SCOPE.md` check run over this output:** no person-directed imperative; no dose; no
  start/stop/delay/substitute/sequence instruction; no assessment of any individual's regimen; no second
  opinion; the MRD window appears only as a mechanistic claim about the disease (§7), with the scope
  boundary stated before the content.

### Specialist inputs reconciled
| Specialist | File |
|---|---|
| Checkpoint / T-cell | `simulation-output/v4-immune-watchdog/v6/tcell-surveillance.md` |
| NK Cell | `simulation-output/v4-immune-watchdog/v6/nk-cell-activation.md` |
| Microbiome–Immune | `simulation-output/v4-immune-watchdog/v6/microbiome-immune.md` |
| Neoantigen Vaccine | `simulation-output/v4-immune-watchdog/v6/neoantigen-vaccine.md` (tagged *Clinical / Experimental — for awareness only*) |

Merged per compound/intervention into one entry each, keeping the **strongest** evidence tier, not
concatenating.





</content>
