# `sarcoma-chemo-interactions` — skill mandate

> **This file is the live, authoritative content of the `sarcoma-chemo-interactions` skill (Chemo-Interaction Screening Checklist).**
> `.claude/skills/sarcoma-chemo-interactions/SKILL.md` is only a loader stub — it carries the frontmatter Claude
> Code needs to register the skill, and an instruction to read this file. **Edit this file, not
> the stub.** It is an ordinary tracked repo file, so an unattended run can rewrite it with no
> permission prompt (ADR-0041, applying ADR-0036's scheme to skills).
>
> Invoked as `/sarcoma-chemo-interactions`. Everything below is the skill's content as the invoking agent sees it.

---

This skill is a **scaffold for the screening process**, not a claims database. The job is to look up real interactions in real sources — PubChem, DrugBank, NCCN guidelines, FDA labels — and report what you find. Do not invent interactions to look thorough; do not omit them to look conservative.

## SOC Regimen for CIC-Rearranged Sarcoma

Typical front-line regimen is **Ewing-like multi-agent chemotherapy**:

| Drug | Class | Primary metabolic / interaction axis |
|---|---|---|
| **Vincristine** | Vinca alkaloid (anti-microtubule) | CYP3A4 substrate; P-gp substrate. CYP3A4 inhibitors → increased toxicity (neuropathy) |
| **Doxorubicin** | Anthracycline (topoisomerase II inhibitor + ROS generator) | CYP3A4 / CBR1 metabolism; P-gp substrate. **ROS-mediated mechanism — high-dose antioxidants are the canonical concern** |
| **Cyclophosphamide** | Alkylating agent (prodrug) | CYP2B6, CYP3A4 activation to 4-hydroxy-CY; CYP inhibitors can reduce activation |
| **Ifosfamide** | Alkylating agent (prodrug) | CYP3A4 activation; ROS contribution to mechanism; CNS toxicity from chloroacetaldehyde metabolite |
| **Etoposide** | Topoisomerase II inhibitor | CYP3A4 substrate; P-gp substrate |

Plus surgery and radiation as indicated.

## Interaction Classes Every Candidate Must Be Screened Against

For each candidate compound your output recommends, check each of these axes and write what you find (with citation). Write `not screened — out of scope for this output` if you intentionally skipped one.

### 1. CYP3A4 modulation

Vincristine, doxorubicin, cyclophosphamide, ifosfamide, and etoposide all go through CYP3A4 to some degree. Strong CYP3A4 inhibitors raise vincristine/etoposide AUC (toxicity) and impair cyclophosphamide/ifosfamide activation (efficacy).

**Examples of dietary compounds with documented CYP3A4 activity (look up specifics yourself):** grapefruit furanocoumarins, St. John's wort (induction), curcumin, EGCG, quercetin, resveratrol, piperine, berberine, milk thistle silymarin.

### 2. CYP2B6 / CYP2C9 modulation

Cyclophosphamide activation depends partly on CYP2B6. Several polyphenols modulate CYP2C9. Check for the specific compound.

### 3. P-glycoprotein (P-gp / ABCB1) modulation

Vincristine, doxorubicin, and etoposide are P-gp substrates. P-gp inhibition increases CNS exposure and toxicity. P-gp induction reduces efficacy.

**Known modulators to look up:** piperine, curcumin, quercetin, EGCG, resveratrol, ginsenosides.

### 4. ROS-axis interference (high-dose antioxidants)

Doxorubicin and ifosfamide mechanisms include ROS generation. High-dose antioxidant supplementation (NAC, vitamin C, vitamin E) may theoretically reduce efficacy. Clinical data are mixed but medical oncology guidelines generally advise against high-dose antioxidant supplementation **during** cytotoxic chemotherapy. **Dietary intake (whole foods) is treated differently from supplement-level dosing — say which one you are recommending.**

### 5. UGT / SULT / GST conjugation pathways

Doxorubicinol formation goes through CBR1; doxorubicin glucuronidation goes through UGT2B7. Less commonly modulated by dietary compounds, but flag known interactions.

### 6. Topoisomerase II direct interactions

Some polyphenols (notably high-dose EGCG, genistein, quercetin in cell-free assays) have Topo II–poison activity. Theoretical concern for combination with etoposide/doxorubicin: additive or antagonistic? Cell-line evidence; clinical relevance unclear. Flag and stop — do not extrapolate.

### 7. Anti-platelet / bleeding risk

Garlic, ginkgo, high-dose fish oil, vitamin E, curcumin — relevant when chemo is combined with surgery (which it often is in sarcoma management).

### 8. Hepatic / renal load

Ifosfamide is nephrotoxic; doxorubicin is cardiotoxic. Concurrent supplements with renal or hepatic load (e.g., high-dose NSAID-like polyphenols) compound the burden.

### 9. ⚠ Exposure-LOWERING: intestinal uptake-transporter inhibition and direct chemical reactivity

**ADDED 2026-12-27 (night 16). Classes 1–8 above screen in ONE direction only — whether a candidate
*raises* drug exposure by inhibiting CYP3A4 or P-gp. There was no axis for the opposite sign, and both
the V1 and the V2 lane found the gap independently on the same night.**

Screen every candidate for these two as well:

- **Intestinal uptake-transporter (OATP1A2 / OATP2B1) inhibition.** A polyphenol that inhibits influx at
  the enterocyte **reduces** oral drug absorption. The anchor read live that night: **green tea extract
  halved pazopanib exposure in humans — AUC₀₋t GMR 0.53 (90% CI 0.41–0.68), Cmax 0.44 — PMID 43009441**,
  *Clin Pharmacol Ther* 2026, with four further human PK studies found by the V2 lane. **Every
  interaction model in this repository had assumed polyphenols raise exposure.**
- **Direct chemical reactivity** between a candidate and the agent itself (chelation, redox adduct
  formation, binding in the gut lumen) — a physicochemical interaction, not a metabolic one, and
  therefore invisible to a CYP/P-gp screen.

**The declared bound, which travels with the class and must be stated whenever it is cited:** the
mechanism may be **absorption-specific** (t½ ratio 1.12, close to unity, points at reduced absorption
rather than induced clearance), and **four of the five VDC/IE backbone agents are given IV**, where an
absorption mechanism cannot reach them. **But do not write "IV only, therefore irrelevant" — oral
etoposide IS used in relapsed Ewing sarcoma (PMID 39713774)**, which the V2 lane reported against its own
hypothesis. **Confidence: 0.85 that the exposure-lowering class is real; 0.20 that it transfers to the IV
backbone.** Register rows: `L-V1-POLYPHENOL-EXPOSURE-DROP`, `L-V2-INTERACTION-AXIS-GAP`.

## Output Format for Each Screened Compound

When a vector lead or sub-agent reports a compound in the dietary/supplement track, the screening line should read:

```
{Compound} — chemo screening:
  CYP3A4: {modulator? source} | P-gp: {modulator? source} | ROS-axis: {concern at supplement dose? source} | Other: {note} | Citation: {PMID / DrugBank / NCCN}
```

If no documented interaction was found, write `none found in {source(s) checked}`. **Never write "no interactions" without saying which sources were checked.**

## What This Skill Does Not Do

- It does not list specific interactions. The lookup must be done against real sources.
- It does not authorize claims about chemotherapy regimens.
- It does not replace the orchestrator's `Standard-of-Care Interaction Map` — that's a synthesis across all vector outputs.

## Bottom Line

Every dietary recommendation that reaches the orchestrator must arrive with an interaction-screening line. Compounds with documented interactions are not necessarily disqualified — they're flagged for oncologist review. The orchestrator decides what makes it into the final catalog.

<!-- END OF MANDATE: sarcoma-chemo-interactions -->
