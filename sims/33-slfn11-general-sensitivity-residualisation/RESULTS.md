# Sim 33 — RESULTS

**Does *SLFN11*'s alkylator association survive removal of per-line general drug sensitivity?
The Sim 25 lesson applied to night 10's NCI-60 result.**

Night 11 · 2026-12-25 · research simulation / hypothesis generation only.
**NOT medical advice, NOT a diagnosis, NOT a testing or treatment recommendation.**

---

## 0. The one-paragraph answer

**The confound this sim was built to find does not exist in NCI-60, and the result it was built to
break got stronger.** *SLFN11* expression and per-line general drug sensitivity are
**uncorrelated**: Spearman **−0.0073** (median aggregator, p = 0.956) and **+0.0080** (mean,
p = 0.952) across the 60 lines. So *SLFN11*-high NCI-60 lines are **not** simply more drug-sensitive,
and residualising on general sensitivity **raises** every class median rather than lowering it:
directly-acting alkylators **+0.2954 → +0.3620**, TOP1 **+0.6027 → +0.6515**, TOP2 +0.3846 → +0.4448,
platinum +0.5123 → +0.5370, while the negative controls stay flat (TUBB −0.1265 → −0.1231, HDAC
−0.1171 → −0.1239). **`K-33-B1` does not fire** (18/21 agents still positive, class median far
outside the recomputed negative band); **`K-33-C1` does not fire** — night 10's ordering
**TOP1 > platinum > TOP2 > AlkAg-direct ≫ negatives** is preserved *exactly*, under both estimators;
and **`K-33-D1` does not fire**, so the verdict does not depend on the `median`/`mean` choice that
cost night 9 an adequacy gate.

**This is the opposite of what Sim 25 found for GDSC daporinad**, where the same move removed ~40% of
the effect, and it is the opposite of what the handoff expected. The reason is now measurable and
on the record: **GDSC's round-cell lines are generally drug-sensitive (z −0.33 / −0.45); NCI-60's
*SLFN11*-high lines are not.** The two are different confounds and only one of them is present.

**One criterion is a near-tie and must not be read as a pass.** `K-33-E1` — night 10's own named
falsifier for `L-RC-ALKYLATOR-CROSSLINK` (FH-N10.1) — asked whether **MGMT** separates the
bifunctional/monofunctional partition at least as well as *SLFN11* does. *SLFN11* separation
**0.2925**, MGMT separation **0.2888**. It does not fire **by 0.0037**, i.e. by 1.3% of its own
magnitude. **That decides nothing**, and FH-N10.1 stays low.

---

## 1. The confound, measured before it was removed

This quantity has never been computed in this lane and it is what the whole sim turns on.

| General-sensitivity estimator | Spearman(*SLFN11*, general sensitivity) | p | gs range across lines |
|---|---|---|---|
| **median** over 26,572 compounds | **−0.0073** | 0.956 | −0.590 … +0.770 |
| **mean** over 26,572 compounds | **+0.0080** | 0.952 | −0.635 … +0.876 |

*SLFN11* itself has real dynamic range — log₂(FPKM+1) **0.000 … 3.900**, median 0.910 across 60 lines
— so the near-zero correlation is not a range artefact. **`K-33-A0(a)` and `(b)` pass.**

**This bounds the whole analysis before any class is read.** A covariate uncorrelated with the
predictor cannot be the reason the predictor correlates with the outcome. Everything below is a
consequence of that one number.

## 2. Residualisation, class by class — the attenuation goes the wrong way

Partial Spearman on ranks, *SLFN11* vs compound activity, controlling for the line's general
sensitivity. A **negative** "magnitude lost" means the association got **stronger**.

| Class | n compounds | raw median rho | partial (median est.) | magnitude lost | partial (mean est.) |
|---|---|---|---|---|---|
| **TOP1** (positive control) | 17 | +0.6027 | **+0.6515** | **−8.1%** | +0.6436 |
| platinum | 3 | +0.5123 | **+0.5370** | −4.8% | +0.5299 |
| TOP2 | 26 | +0.3846 | **+0.4448** | **−15.7%** | +0.4297 |
| **AlkAg, directly-acting** | 21 | +0.2954 | **+0.3620** | **−22.5%** | +0.3417 |
| TUBB (negative control) | 24 | −0.1265 | −0.1231 | +2.7% | −0.1264 |
| HDAC (negative control) | 15 | −0.1171 | −0.1239 | −5.8% | −0.1290 |

**`K-33-A0(c)` passes** under both estimators: TOP1 stays far above the `+0.30` bar and far above the
**recomputed** negative band ([−0.124, −0.123] and [−0.129, −0.126]). So residualisation removed a
covariate without removing the one association *SLFN11* is established for.

The OLS-residual Spearman (the secondary method check) agrees compound by compound — e.g. melphalan
partial **+0.6982** vs OLS-residual **+0.6783**; chlorambucil +0.7679 vs +0.7617; bendamustine
+0.4347 vs +0.4595. The partial is not an artefact of working on ranks.

**Top of the residualised alkylator table:** uracil mustard **+0.7754** (p = 5.6 × 10⁻¹³) ·
chlorambucil **+0.7679** · thiotepa **+0.7124** · **melphalan +0.6982** (p = 7.9 × 10⁻¹⁰) ·
pipobroman +0.5621 · mitomycin +0.4626 · **bendamustine +0.4347** (p = 1.0 × 10⁻³).

### The three agents the register names individually

| Agent | night 10 (raw) | partial, median est. | partial, mean est. | change |
|---|---|---|---|---|
| **Melphalan** | +0.5942 (p = 5.6 × 10⁻⁷) | **+0.6982** (p = 7.9 × 10⁻¹⁰) | +0.6711 | stronger |
| **Bendamustine** | +0.4283 (p = 1.1 × 10⁻³) | **+0.4347** (p = 1.0 × 10⁻³) | +0.4321 | unchanged |
| **Carmustine** | +0.2248 (**p = 0.084, "answered null"**) | **+0.3133 (p = 0.0157)** | +0.3000 (p = 0.030) | **null → nominally positive** |

**A correction night 11 owes night 10:** carmustine was reported as *"answered null — no detectable
association."* After residualisation it is **nominally positive at p = 0.0157**, so part of its null
was a general-sensitivity effect. It should be written as *"weakly positive, at the monofunctional
class level (+0.31) and well below the crosslinker level (+0.60–0.78)"*, **not** as "null". There was
**no multiple-testing correction across the 21 agents on either night**, and none was pre-registered,
so a single p = 0.016 among 21 tests is exactly the kind of value that would not survive one.

### The published protocol's other agents, as literature context only (`SCOPE.md`)

Etoposide [TOP2] +0.5001 → **+0.5583** (p = 4.3 × 10⁻⁶) · doxorubicin [TOP2] +0.2164 → +0.2459
(p = 0.061) · vincristine [TUBB] −0.0736 → −0.0733 (p = 0.588, correctly null). **This is a statement
about a published regimen's agents in a 60-line panel, and about nothing and nobody else.**

## 3. `K-33-E1` — the FH-N10.1 falsifier, run in full, and it is a near-tie

The partition was **declared from published chemistry in the script's constant block before any rho
was computed** — bifunctional (two reactive arms, can form an interstrand crosslink) vs
monofunctional (one arm / O⁶-alkylation). Ten agents resolved bifunctional, five monofunctional, and
**six were left unassigned and reported rather than forced into a group** (porfiromycin, nitrogen
mustard hydrochloride, estramustine ×2, irofulven, mitotane).

| | *SLFN11* partial rho (median) | MGMT raw rho |
|---|---|---|
| bifunctional (n = 10) | **+0.5772** | +0.1636 |
| monofunctional (n = 5) | **+0.2847** | −0.1252 |
| **separation** | **0.2925** | **0.2888** |

**`K-33-E1` does not fire — by 0.0037.** Taken as written that leaves FH-N10.1 alive; taken honestly
it means **the criterion cannot distinguish the two explanations**, and I am recording it the second
way.

**And the MGMT pattern is the mechanistically coherent one, which cuts against reading the near-tie
in FH-N10.1's favour.** Monofunctional agents correlate **negatively** with MGMT — carmustine
**−0.2254**, procarbazine −0.2221, lomustine −0.1252 — which is textbook: MGMT reverses
O⁶-alkylguanine, so MGMT-high lines resist nitrosoureas and methylators. Bifunctional agents
correlate **positively** (+0.07 to +0.27), which MGMT biology does not predict and which is most
likely a correlate of something else. **So MGMT is doing real, interpretable work on the
monofunctional arm, and *SLFN11* on the bifunctional arm — the two are better read as
complementary than competing**, and the partition's *existence* (a factor-of-two difference in class
median, now from a pre-declared split) is better supported than its *attribution* to crosslinking.

**The bound on all of this, stated as prominently as the result:** falsifier (i) asked for the
partition to be tested in an **independent compound-activity resource**. PRISM is JS-bot-gated
(eighth night) and CTRP serves a JavaScript app behind an HTTP 200 (second night), so no such
resource was available. **This is a within-resource test of a pre-declared partition, not the
independent replication the falsifier named.**

Night 10's own counter-example survives and gets worse: **mechlorethamine is bifunctional and has
the lowest *SLFN11* partial rho of the ten (+0.3090) and the highest MGMT rho (+0.2668)** — it sits
on the wrong side of both axes.

## 4. The source question — priority 3, answered partly, and not by this sim

The handoff's priority 3 was *"change the SOURCE for `L-V4-FHV1`, not just the data"*, because
CellMiner is the Pommier laboratory's own resource. **Sim 33 does not do that** — it is the same
resource, independent on **method** and **direction** only, and that is declared in its hard bound
B2. What tonight *did* do is search the literature, and the search found material.

**Sources searched tonight (ADR-0026 provenance), with outcomes:**

| Query | Result |
|---|---|
| `SLFN11 AND melphalan` | **0 PubMed records** |
| `SLFN11 AND bendamustine` | **0 PubMed records** |
| `SLFN11 AND sarcoma` | 21 records, all fetched with abstracts |
| `SLFN11 AND (xenograft OR PDX OR "in vivo")` | 41 records with abstracts |

**The first two lines are themselves a result, and they re-characterise the stall again:** the two
agents night 10 "answered" have **no published literature linking them to *SLFN11* at all**. Sims 31
and 33 are the only evidence that exists for melphalan and bendamustine, which means the independent
replication the register wants **cannot be found by searching harder for those two drugs** — it has
to come from a screening resource (PRISM, CTRP, NCI-ALMANAC) or be generated.

**Four records that are new to this repository and bear directly on this lane** (all
**abstract-sourced → `[VERIFY]`, forward lane only, ADR-0020; none may enter a `protocol-vN.md`**):

1. **PMID 34413129** — *Mol Cancer Ther* 2021, **SLFN11 IHC in 220 children with solid tumours**.
   **SLFN11 is expressed in 69% of paediatric sarcomas, 90% of Ewing and 100% of DSRCT.** In sarcoma
   cell lines protein expression **strongly correlated** with talazoparib and irinotecan response, and
   **knockout lost sensitivity in vitro *and in vivo***. **But**: retrospective analysis found **no
   association between SLFN11 level and favourable outcome**, and a **high-SLFN11 recurrent-Ewing PDOX
   failed TAL + IRN**; **BCL-xL inhibition restored sensitivity**, and the authors attribute the
   failure to **impaired apoptotic response**. **This is P1, in vivo, and it is the strongest
   both-directions item the SLFN11 spine has ever had in this repository.** It supports
   `L-RC-PARP-TOP1`'s mechanism and simultaneously shows the biomarker failing clinically in the
   closest available lineage. Note the connection to `CASE-BASELINE.md` §4: the named resistance
   mechanism is **impaired apoptotic priming**, and this phenotype's read is priming **INTACT** — i.e.
   the one condition under which the published failure mode would not apply. That is a hypothesis, not
   a reassurance.
2. **PMID 41883956** — *Front Oncol* 2026, **SLFN11 IHC in 242 soft-tissue-sarcoma patients**, a
   real-world cohort. In the neoadjuvant sub-cohort (n = 33) SLFN11 correlated with **pathological
   tumour regression after chemotherapy** (rho **0.73**, p = 0.016), and SLFN11-high was independently
   associated with better OS and DFS. **P2 — soft-tissue sarcoma, not the round-cell family —
   but protein level, in patients, which no prior item in this lane has been.** ⚠ **The abstract does
   not name the chemotherapy agents**, so the obvious and tempting inference — that this bears on the
   **ifosfamide** half of `L-V4-FHV1(c)`, since doxorubicin + ifosfamide is the usual neoadjuvant STS
   regimen — **is not supported by anything read tonight and must not be written down as if it were.**
   It is the single most worthwhile verification target for the next night.
3. **PMID 41620417** — *Cell Death Dis* 2026, Ewing: ***SLFN11* loss drives chemoresistance** through
   downregulated **GPD2**, glycerol-3-phosphate accumulation and increased glycerophospholipid
   biosynthesis; **FSG67** restored SN-38 sensitivity in an SLFN11-deficient patient-derived model, and
   knockouts show an elevated phosphocholine/glycerophosphocholine ratio as a candidate non-invasive
   readout. **P1, and it connects the SLFN11 spine to the Era-B persister/relapse thread**
   (`CASE-BASELINE.md` §4) from a metabolic direction the catalog does not carry.
4. **PMID 40560936** — *Clin Cancer Res* 2025, ATR inhibition + lurbinectedin in soft-tissue sarcomas
   with **SLFN11 in a predictive role**. **P2.** Noted, abstract not analysed in detail tonight.

Also re-surfaced and already in the repo's refresh lane, so **not** new: **PMID 42260628** (alkylators
→ SLFN11 → PARP-1 dependency in ccRCC, logged as L11 on 2026-12-18) and **PMID 42686854** (paediatric
SLFN11, L10). ⚠ **Worth re-reading in tonight's light: L11's two alkylators are temozolomide and
streptozocin — both MONOFUNCTIONAL methylators, the group FH-N10.1 predicts should be weakly
associated.** An independent laboratory therefore built an SLFN11-dependent alkylator result on
exactly the chemistry FH-N10.1 says is the weak arm. That is a **counter-signal to FH-N10.1 from an
independent source**, and it is reported here rather than left for a later night to notice.

## 5. What this does to the register

| Row / arm | Before | After tonight |
|---|---|---|
| `L-V4-FHV1` (a) alkylator association | 0.70, night 1, **not residualised** | **0.80** — night 2, method + direction independent, the named confound measured and absent, ordering preserved, estimator-robust. Still P3/P4 and still the same **source**. |
| `L-V4-FHV1` (b) transfer as strong as TOP1/platinum | 0.10 | **0.10, unchanged and now estimator-robust** — the ordering survives residualisation intact |
| `L-V4-FHV1` (c) ifosfamide | no confidence assignable | **still none.** PMID 41883956 is the first plausible route to it and its agents are unverified. |
| `L-RC-ALKYLATOR-CROSSLINK` (FH-N10.1) | 0.30, post-hoc | **0.30, unchanged — and the basis has changed in both directions.** For: the partition is now **pre-declared** and separates by a factor of two. Against: MGMT separates it **essentially as well** (0.2888 vs 0.2925), MGMT's direction is the mechanistically coherent one, and an **independent** paper (PMID 42260628) built its SLFN11–alkylator result on two **monofunctional** agents. |
| `L-RC-PARP-TOP1` | 0.75 | no new computation. **PMID 34413129 is the first P1 in-vivo evidence both for its mechanism and against its clinical translation** — carried as a caution, not a confidence change. |

## 6. What I could not establish

- **No sarcoma line, no round-cell line.** NCI-60 has neither. Residualisation is a method change and
  **cannot move a Directness rung**: this stays **P3/P4**, exactly where night 10 put it.
- **The source did not change.** CellMiner remains the Pommier laboratory's own resource, and this
  lane's whole *SLFN11* spine descends from it. Priority 3 is **not discharged** by this sim.
- **Residualisation may remove real signal, and this sim cannot tell.** If *SLFN11* genuinely causes
  broad DNA-damage sensitivity, then general drug sensitivity is partly a *consequence* of *SLFN11*
  and controlling for it removes signal rather than confound. `K-33-A0(c)` is the only guard against
  that and it is a weak one. The near-zero *SLFN11*↔general-sensitivity correlation argues the
  question is moot **here**, but it does not settle it in principle.
- **n = 60, and a partial rho on 60 points.** Small, and the 21 alkylator p-values carry **no
  multiple-testing correction** on either night.
- **Activity z scores** summarise −log₁₀(GI50) across screens, not a single clean dose-response.
- **No protein, no DNA-damage readout, no in-vivo data** was generated here.
- **Ifosfamide remains unanswerable by any plate** — unchanged, and not a search failure.
- **Every literature claim in §4 is from an abstract and is `[VERIFY]`.** None may enter a
  `protocol-vN.md` (ADR-0020). The *Front Oncol* cohort's chemotherapy agents in particular are
  **unknown to me**.
- **Not a diagnosis, not a testing recommendation, not a treatment recommendation.** Nothing here says
  anything about any individual's therapy, timing or regimen (`SCOPE.md`).
