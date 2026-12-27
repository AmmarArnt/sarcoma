# Discussion Brief — WEE1 Inhibition as a Forward Hypothesis in CIC-DUX4 Sarcoma

**Prepared:** 2026-05-29 · **For:** discussion with treating oncologist / molecular tumor board
**Status:** Research-simulation hypothesis. **Not medical advice.** Nothing here is a recommendation to start, stop, or combine any drug. All citations are real and verifiable.

---

## Patient context (1 line)
Soft-tissue CIC-rearranged sarcoma (fusion **not** genomically confirmed — the ~5% atypical subgroup), oligometastatic lung relapse after VDC/IE + surgery + whole-lung irradiation, now beginning **high-dose ifosfamide**.

## The hypothesis (1 line)
**WEE1 inhibition is synthetically lethal with DNA-damaging chemotherapy and was reported as a dependency in CIC-DUX4 sarcoma — making the WEE1-inhibitor + ifosfamide axis worth evaluating, in a trial/biomarker context, if response to ifosfamide alone proves limited.**

## Mechanism (why it could matter here)
- WEE1 kinase enforces the **G2/M checkpoint** by phosphorylating CDK1/CDK2 (Tyr15), pausing the cell to repair DNA before mitosis.
- A WEE1 inhibitor abrogates that checkpoint → cells with unrepaired DNA damage are forced into mitosis → **mitotic catastrophe / apoptosis**.
- The effect is greatest **combined with a DNA-damaging agent** and in tumors lacking the G1 checkpoint (e.g., TP53-altered, high replication stress). **Ifosfamide is a DNA-damaging alkylator** — the mechanistic partner WEE1 inhibition needs.

## Disease-specific evidence
- **CIC-DUX4 dependency:** WEE1 was identified as a therapeutic vulnerability in CIC-DUX4 sarcoma; the WEE1 inhibitor **adavosertib** caused DNA damage (↑γH2AX), reduced CDK1-Y15 phosphorylation, and induced apoptosis in **patient-derived CIC-DUX4 lines, in vitro and in vivo** — *Lin et al., JCI Insight 2022* (PMC8986087).
- **Related context:** CIC::DUX4 sarcomas show high replication stress / POLE upregulation (npj Precision Oncology 2025, s41698-025-00985-8), consistent with checkpoint dependence.
- **Indirect clinical hint:** a confirmed partial response in a Ewing sarcoma patient on a pediatric trial of adavosertib + irinotecan (ADVL1312, COG, PMID 31857431).

## Supporting in-silico convergence (hypothesis-generating only)
Three independent computational analyses on public data converged on this axis (full code/results in this repository, branch with `sims/`):
- **Network model:** of all single/double targeted interventions tested, **only WEE1 inhibition + a DNA-damage input (ifosfamide) robustly collapsed modeled tumor-cell viability**; targeted monotherapies escaped via known resistance routes.
- **CRISPR dependency mining (DepMap, Ewing proxy):** WEE1 is a strong dependency (caveat: broadly essential, not CIC-selective — argues for the *combination/window* rationale, not WEE1 alone).
  - ⚠ **Added 2026-12-27 — the word "proxy" above is now quantified, and it is stronger than it sounds.** The screen is the **DepMap 24Q4 CRISPR matrix, which contains 27 Ewing sarcoma lines and ZERO CIC-DUX4 lines** — `n = 0`, established by enumerating all 1,178 lines in the matrix (Sim 40) and **confirmed in a second, independent resource** (Sanger Cell Model Passport `SIDM01173` returns `"crispr_ko_available": false`; Sim 41). **So this leg is an Ewing-proxy P1 number, with no CIC-DUX4 dependency datum behind it at all — not a thin one, none.** **The result itself is NOT challenged; what was missing was this label.** It matters more here than elsewhere in the repository because **this combination intersects the chemotherapy backbone the index phenotype actually received**, which makes an unlabelled proxy easier to read as direct evidence than it is. Nothing in this brief is a treatment recommendation or advice for any individual (`SCOPE.md`).
- **Signature-reversal (CIC-DUX4 transcriptome):** independently nominated the IGF1R→PI3K/AKT/mTOR and CDK4 axes (separate hypotheses).
*These are qualitative, hypothesis-generating analyses, not validated predictions.*

## Honest status of the drugs (important)
- **Adavosertib (AZD1775)** — the agent used in the CIC-DUX4 study — **development was discontinued** (narrow therapeutic window/toxicity). Not an available therapy.
- **Azenosertib (ZN-c3)** — newer, more selective WEE1 inhibitor in trials, but **under FDA partial clinical holds** on several studies (safety).
- **No WEE1-inhibitor trial is dedicated to CIC-DUX4 or sarcoma** at present.
- **Toxicity overlap:** WEE1 inhibitors and high-dose ifosfamide are both **myelosuppressive**; any combination carries additive marrow toxicity and is a **trial-context, closely-supervised** question — not an off-label add-on.

## Questions for the oncologist / molecular tumor board
1. Can this case be reviewed by a **molecular tumor board**?
2. Are there **open trials of a WEE1 inhibitor (e.g., azenosertib) or other DNA-damage-response (DDR) agents** — in sarcoma, AYA baskets, or tumor-agnostic phase 1/2 — for which I might be eligible?
3. Does my tumor have **WEE1-sensitivity features** (TP53 status, replication stress, POLE/DNA-repair profile) testable on existing or new tissue?
4. Given shared myelosuppression, under what (trial-only) conditions could a WEE1-inhibitor + chemo combination ever be considered safely?
5. Should we obtain **long-read re-sequencing to confirm fusion status** — strengthening eligibility for any molecularly-targeted trial and resolving the unconfirmed-fusion question?

## When this becomes most relevant
**If response to ifosfamide alone is limited.** That is the trigger to revisit this brief, take it to a molecular tumor board, and look for an open DDR/WEE1-inhibitor trial. The standard ifosfamide plan and local control of the single lung lesion remain the established backbone; this is an adjunct hypothesis to explore through proper channels.

## Provenance
Generated by a multi-agent research simulation (CIC-rearranged sarcoma). Key citations: PMC8986087 (CIC-DUX4 WEE1 dependency); Front Oncol 2022 / Clin Cancer Res 2021 (WEE1 mechanism); ADVL1312 PMID 31857431 (pediatric Ewing PR); npj Precis Oncol 2025 s41698-025-00985-8 (POLE/repair). Drug-status sources: AstraZeneca adavosertib discontinuation; FDA azenosertib partial holds (2024–2025). Verify all before clinical use.
