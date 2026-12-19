# Era-B Correction Record — 2026-12-19

> **What changed in the canonical Era-B artifacts on 2026-12-19, and why.** Authorized by the owner's
> standing mandate item 2 (`.claude/agents/orchestrator.md`); framework rationale in **ADR-0025**.
>
> **This record exists so the corrections are auditable rather than silent.** Every row names the artifact,
> the old text, the new text, and the verification that forced the change.
>
> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not a testing or
> treatment recommendation.**

---

## 1. Why this was needed

Night 1 (2026-12-18) ran the first live citation verification of the Era-B evidence spine after network
egress reopened → `era-b-citation-verification-2026-12.md`. It returned **4 YES · 4 PARTIAL · 2 NO** with
**no fabricated identifiers** — all ten PMIDs/PMCIDs/DOIs resolve. But four claims were misattributed and
two numbers had to be retracted outright. Those numbers were not decorative: **one of them was the
calibration target for Sim 10's driver posteriors**, which `CASE-BASELINE.md` §3 reports as the current
belief about the case.

Night 1 stopped short of editing Tier-1 files, correctly, because the baseline was frozen pending an owner
decision. **That decision arrived on 2026-12-19 and authorized the corrections.** This record is the result.

## 2. The two retracted numbers

| Number | Where it was asserted | What live verification found | Disposition |
|---|---|---|---|
| **"canonical CIC-DUX4 … responds well in only ~30% of patients"** | `CASE-BASELINE.md` §1; Sim 10 docstring + `[CONSISTENCY CHECK]` target for the D1 arm | Full-text `efetch` on **PMC9041083** (Connolly, **PMID 35178869**): the strings "30%" and "33%" occur **zero** times. The paper is n=18 (7 advanced); it reports **one** durable CR to VDC/IE and a **median duration of systemic treatment response of 2.1 months**. The neoadjuvant breakdown is evaluable in **three patients**. The figure appears to be **1-of-3 restated as a population rate.** | **RETRACTED.** The *premise* (canonical CIC-DUX4 is chemo-resistant relative to Ewing) survives on verified mechanism + verified survival data; the *number* does not. |
| **"~53% good histologic response in Ewing"** | Sim 10 docstring + `[CONSISTENCY CHECK]` target for the D4 arm; the §2 CIC-vs-Ewing comparator table | **Unsourced.** The only "53%" in the cited paper is CIC **2-year overall survival** — a transplanted number. The comparator table is additionally **non-commensurable**: RECIST in advanced disease vs histologic necrosis in localized bone. | **RETRACTED**, and replaced by a derived bound (§3). |

**No verified population chemotherapy-response rate for CIC-rearranged sarcoma exists.** PubMed was
searched 2026-12-19 with three formulations; the two most specific returned **zero** records. The three
substantial cohorts report survival only — Antonescu **PMID 28346326** (5-yr OS 43% vs matched Ewing 77%,
n=115), Brahmi **PMID 36537582** (median OS 18 months, n=79), Connolly **PMID 35178869** (response
*duration*, n=18). **That absence is recorded as a finding, not filled with a substitute.**

## 3. The replacement anchor, derived rather than asserted

**Aiba et al. 2025, PMID 40526143** (*Eur J Orthop Surg Traumatol* 2025;35(1):251), n=181 Ewing sarcoma
patients receiving preoperative chemotherapy alone: median histological response **90%**, **IQR 60–100%**.
The same paper uses **>95% histological response** as its own outcome threshold. The published quartiles
bound the rate at that threshold with no further assumption:

- median 90% < 95% ⟹ **P(≥95%) ≤ 0.50**
- Q3 = 100% ⟹ **P(≥95%) ≥ 0.25**

> **P(O1 | Ewing-like) ∈ [0.25, 0.50].** Verified live 2026-12-19.
> **Sim 10's implied value was 0.562 — it violated this bound**, over-predicting Ewing good-response and
> thereby inflating the likelihood ratio in favour of D4.

Caveat carried forward: this anchor is histologic necrosis in **localized skeletal** Ewing sarcoma. It is
commensurable with **O1** (this patient's >95% necrosis at first-line resection) but **not** with **O2**
(radiographic CR of relapsed lung nodules). O2 keeps its rEECur-anchored range. The C8 non-commensurability
is **reduced, not eliminated**.

## 4. Propagation — what was edited, file by file

### 4a. `CASE-BASELINE.md` (Tier 1, Era-B, editable)

| § | Before | After |
|---|---|---|
| **§1** | "repair-proficient and responds well in only ~30% of patients" | Mechanism (PMID 40542203) + three verified survival figures (PMID 28346326 / 36537582 / 35178869); **~30% retracted in an inline correction box** |
| **§2** inferred row | "Most-likely driver is a phenocopy (D4) rather than cryptic CIC-DUX4 (D1) — 0.386 vs 0.264" | **Struck through and replaced**: "D1 and D4 are co-leading and indistinguishable — 0.311 vs 0.306, CIs overlapping" |
| **§2** guardrail | "D1 still holds ~26%"; FISH false-negative "14–46%"; callers "filter CIC::DUX4 on the DUX4 repeats" | "~31%, **statistically tied with D4, not behind it**"; **14–43%** with three verified PMIDs (28493604 / 39985394 / 39921488); **caller-mechanism gloss retracted as unsourced**, phenomenon kept (PMID 24950227) |
| **§3** | Sim 10 posteriors as the current belief | **Superseded by Sim 13**, with 90% CIs, the fired kill criterion, and the 2×2 attribution |
| **§4** DDR row | "Sim 10; predicted, never measured" | "+ **re-confirmed by Sim 13** (0.937, CI 0.820–0.984)" — **this read survives the correction** |
| **§5a** | CIC-direct "discounted to ~0.36"; Ewing "up-weighted — D4 is now the leading hypothesis" | CIC-direct **~0.42**; Ewing **"up-weighted, but less sharply — D4 is no longer the leading hypothesis"**, *alongside* not ahead of the CIC-class anchor |
| **§7** | "Era-B spine is snippet/abstract-level only; every citation `[VERIFY]`" (2026-08-02 403s) | **Rewritten**: gate **partly cleared**, 4 YES / 4 PARTIAL / 2 NO, per-claim table, and an explicit statement of **what remains gated** (the §5 immunological-window argument and the §2 comparator table) |
| **§8** | — | New row: a verified CIC response rate would re-anchor and re-run Sim 13 |
| **§9** + footer | — | Pointer to this record; correction stamp (ADR-0025) |

### 4b. `sims/10-chemoresponse-cellstate/` (Era-B)

**Not rewritten.** A correction banner was added to `RESULTS.md` pointing to Sim 13. Sim 10 remains the
record of what was concluded under the retracted anchors — the same preserve-don't-clobber discipline the
Era-A rule applies, extended to a superseded Era-B sim (ADR-0025).

### 4c. `sims/13-era-b-posterior-recalibration/` — new

The re-derivation. Verified anchors only; rejection sampling on the one real outcome constraint;
pre-registered kill criterion; 2×2 attribution; calibrated confidence per claim; grounding run.

### 4d. `simulation-output/findings-ranking.md` (Tier 1)

Rows added/updated per the ADR-0009 maintenance rule, in this same change — **symmetrically**, recording
the retractions as prominently as the promotions.

### 4e. Feasibility layers

`translational-feasibility-layer.md` and `feasibility-attrition-reason-extension.md` — 7 of 10 perishable
bands changed since June; corrected and date-stamped (see those files' own 2026-12-19 blocks).

## 5. The result, in one line

**The correction damaged the driver claim and left the therapeutically decisive claim untouched.**
D4's lead over D1 collapsed (+0.122 → −0.006) and must be retracted; the DDR/SLFN11 cell-state read
(0.937) survived unchanged, because it never depended on a population response rate.

**What this is not.** It is **not** a finding that the driver is CIC-DUX4. D1 at 0.311 with a 90% CI
reaching 0.133 is not a conclusion. The driver is **more** unresolved than the baseline claimed.

## 6. What I could not establish

- Whether a verified CIC chemotherapy response rate exists anywhere (three query formulations; weak
  evidence of absence).
- Whether `P(S_hi | D1)` = 0.20 is right at all — it rests on one pathway-expression paper (n=39) with no
  functional DDR assay.
- Whether the "D4 / phenocopy" bundle (BCOR-altered, EWSR1::non-ETS, undifferentiated) is homogeneous
  enough in chemo-sensitivity for a single `P(S_hi|D4)` to be meaningful. **It probably is not** — this is
  the strongest remaining structural objection to the whole driver model, in either direction.
- Whether the §5 immunological-window argument can be repaired. C7's correct source (**PMID 16203864**,
  Gattinoni) rejects *both* the Treg mechanism and the homeostatic-proliferation framing, and both
  candidate papers use **irradiation, not chemotherapy** — a transfer step the layer never flagged.

---

*2026-12-19. Research simulation only — not medical advice, not a diagnosis, not a testing or treatment
recommendation.*
