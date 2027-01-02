# V1 Supplement / Literature Specialist — Night 23 (run v6), 2027-01-02

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT about any
> individual.** The unit of analysis is a **disease phenotype** (`SCOPE.md`, normative). Nothing here assesses
> anyone's regimen, produces a dose, frames a compound as helping / neutral / harmful **for a person**, or
> says when to start, stop, delay, substitute or sequence anything. Doses appear only in prose, as what a study
> administered, and only where a concentration mismatch or a comparison cannot be stated without them. A question about a regimen someone is actually taking
> belongs with their treating oncologist and hospital pharmacist (they hold the full medication list, organ
> function, cycle timing and the authority to act).

**Summary:** closes, or fails to close, one falsifier leg of `L-V1-POLYPHENOL-EXPOSURE-DROP` — *is any of
vincristine, doxorubicin, cyclophosphamide, ifosfamide or etoposide a documented substrate of OATP1A2
(`SLCO1A2`) or OATP2B1 (`SLCO2B1`)?* — then re-derives V1's standing "no human study" bound, and checks the two
IV-agent transporter routes (hepatic OATP → doxorubicin; hOCT2 → ifosfamide). **Deliberately excludes:** any
computation, any new compound entry, CYP/P-gp screens (nights 18 and 20), dosing, and anything about an
individual's regimen.

**Confidence: medium.** Every identifier below was resolved live against NCBI on 2027-01-02 and at least its
abstract read; four papers were read in PMC full text. But the decisive substrate claims are **in-vitro,
abstract-level for three of seven papers, and none measures the backbone agent in a human transporter
experiment.**

**Case framing:** driver unresolved — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, overlapping 90% CIs
(Sim 13); no P0 anchor (`CASE-BASELINE.md` §5a). **Reading of the lens:** **BLUNT** = predicted to reduce
alkylator-induced tumour kill (reported as a HAZARD however good its mechanism); **PROTECT** = preserves or
enhances it; **UNTOUCHED** = examined and no route found; **UNSUPPORTED** = examined, evidence not there;
**UNEXAMINED** = nobody looked. An *a priori* expectation is **not** an examination and is never recorded as one.

---

## 0. The answer first

1. **The falsifier does NOT fire on its substrate leg. Answer: YES for three of five agents — all in vitro, none
   in a human transporter experiment — and NOT FOUND for the two alkylators.**
   Doxorubicin ↔ **OATP1A2** (three papers, human OATP1A2 in cells; mouse knockouts). Etoposide ↔ **OATP2B1**
   (two human-OATP2B1 papers by *indirect* methods + one *monkey*-ortholog direct-uptake paper). Vincristine ↔
   **OATP2B1** (transfected hamster cells; ~10% of human hepatocyte uptake). **Cyclophosphamide and ifosfamide:
   nothing found for either isoform.** Both legs of the row's stated falsifier have now failed (oral etoposide is
   used — PMID 39713774; and ≥1 backbone agent is an OATP substrate in vitro), so **the row survives as written.**
2. **The transfer leg is not retired, and it is not one number.** The lead's brief quotes "0.90 that the class is
   real / ≤~0.10 that it transfers". **Quote both together — and note that the second number was hiding two
   different cells:**
   - **0.90 that the class is real** (carried; see §5 for what I re-fetched).
   - **Intestinal-uptake mechanism → the IV backbone agents (vincristine, doxorubicin, cyclophosphamide,
     ifosfamide): ≤ 0.05.** An input-side mechanism cannot lower the exposure of an injected drug. Not 0.00
     because the biliary-excretion → intestinal-reuptake loop for IV doxorubicin (PMID 24554572 reports reduced
     biliary excretion in knockout mice) has never been tested for a *lowering* effect (`UNEXAMINED`).
   - **Oral etoposide: RAISED, to ~0.30 (judgement, range 0.15–0.45).** Every link now has some evidence and no
     link has been joined to another: an OATP2B1-substrate signal (three in-vitro papers), an oral formulation in
     relapsed-Ewing use (39713774), and **one human datum that a flavonoid-rich juice lowered oral etoposide AUC
     26.2%** (12389073, n = 6, with CYP3A/P-gp co-modulation as an unexcluded alternative).
3. ⚠⚠ **The finding the lead most needs: the thing not to break is the IFOSFAMIDE response, and ifosfamide has the
   weakest OATP link of the five.** The exposure-lowering signal points at **etoposide (a topoisomerase II
   poison, not the alkylator)**. For ifosfamide I found **no OATP1A2/2B1 substrate evidence, and the one
   transporter it is documented to use is hOCT2 in renal tubule** (toxicity, not tumour kill).
4. ⚠ **V1's standing bound is FALSE as worded and is narrowed (§3).** Human studies of V1-listed compounds
   (omega-3/DHA, curcumin) with anthracycline/cyclophosphamide/vincristine regimens exist — at toxicity/PD
   endpoints, none reporting backbone-agent PK in its abstract, none in sarcoma. **Nothing found for ifosfamide
   or etoposide with any V1 compound.**
5. ⚠ **Three corrections to artifacts already in the repo, found by reading full text (§6):** (i) V1 night 18 and
   V2 night 22 both wrote "no paper says etoposide is an OATP2B1/1A2 substrate" — **that is now false for
   OATP2B1**; (ii) PMID 21077648's "organic anion **transporters**" are OATs (SLC22), **not OATPs** — it
   establishes nothing about OATP1A2/2B1; (iii) PMID 30863990 back-attributes etoposide–OATP2B1 to "Fahrmayr et
   al. 2012", a paper that is about **OATP1B1**.

---

## 1. Per-drug answer (primary question)

Every cell carries **species · system · endpoint**. **Tier** is of the underlying observation; reviews add none.
Route in VDC/IE: vincristine, doxorubicin, ifosfamide, (cyclophosphamide) IV; etoposide IV in the backbone, **oral in
the relapsed-Ewing literature (39713774)**.

| Drug | OATP1A2 | OATP2B1 | What the evidence actually is | Tier | What it does NOT show |
|---|---|---|---|---|---|
| **Doxorubicin** | **YES (in vitro + mouse)** | not found | **24554572** (2014): **human** OATP1A2 in **HEK293** ≈ **2-fold** uptake, *not* OATP1B1/1B3; **mouse** Oatp1a/1b⁻/⁻ → plasma AUC **1.3×**, liver AUC 1.4× lower, liver:plasma up to 4.1× lower; liver-restricted **human** OATP1A2/1B1/1B3 transgene partly rescued; authors call doxorubicin "an atypical OATP1A/1B substrate". **27777271** (2017): OATP1A2 (not 1B1/1B3) transports in vaccinia-expressed **HeLa**; OATP1A2/1B1/1B3 all transport in **MDCKII transwells** (**discordant across systems**); four *SLCO1A2* variants impair transport; **mouse** Slco1a/1b⁻/⁻ AUC **1.7×**, liver:plasma **2.3×** lower, clearance **−40%**. **35008681** (2021): **human** OATP1A2*1 **HEK293** uptake; variants *2/*3 markedly lower. | `Preclinical-Cell`; `Preclinical-Animal` | No human in-vivo transporter datum. Knockouts are **lifelong, total** loss, not chemical inhibition. Rodent signs do not predict human signs (rosuvastatin ↑ in rats, **−20%** in humans, PMIDs 32407265 vs 35399656; fexofenadine **+68%** with piperine, PMID 27981349, **−70%** with green tea, PMID 35678032). |
| **Etoposide** | **not found** | **YES — 3 papers, 2 indirect + 1 other species** | **30380886** (2018, *abstract only*): **human** OATP2B1 in **MDCKII**; competitive counterflow, then "cytotoxicity assays … to validate the finding of etoposide and teniposide … being substrates". **30863990** (2019, **full text read**): **human** OATP2B1-expressing **A431**; etoposide ≥3× more toxic than parental (SR > 3) and inhibits Cascade-Blue uptake, **IC₅₀ 1.88 ± 0.32 µM** — *inhibition*, not a transport measurement; authors warn ABCB1/ABCG2 efflux "may mask" the effect. **30652318** (2019, abstract): **monkey** (cynomolgus/rhesus) **recombinant** OATP1B1/1B3/**2B1** transport etoposide — *species ≠ human*. **32806706** (review) lists etoposide among OATP2B1 anticancer substrates — **secondary, not independent.** | `Preclinical-Cell` | **No direct LC-MS uptake of etoposide into human OATP2B1 or OATP1A2 cells was seen.** OATP1B1: substrate in HEK (21923755); OATP1B3: *inhibition* only, Ki 13.5 µM (25618019) — **hepatic, not the question.** Human in-vivo OATP attribution: none. |
| **Vincristine** | not found | **YES (weak, hepatic)** | **28828541** (2017, *abstract only*): **hamster (CHO)** cells transfected with human OATP1B1, 1B3, **2B1** took up more vincristine than wild type; in **suspended human hepatocytes only ~10%** of total uptake was OATP-attributable, "overshadowed" by a benzbromarone-sensitive efflux. | `Preclinical-Cell` | OATP1A2 not in the abstract's transfected set. Hepatic sinusoid, not intestinal apical. |
| **Cyclophosphamide** | not found | not found | 39566716 (2024, **mouse**, high-fat-diet): hepatic/renal **rodent** Oatps fall and CTX blood level rises; hepatocyte-uptake experiments say "OATPs may be an important factor" — **isoform not named in the abstract, rodent, hepatic, expression-regulation study.** | — | Does **not** answer the human OATP1A2/2B1 question. |
| **Ifosfamide** | not found | not found | 31719649 (2019, **mouse, intragastric**, grapefruit juice/naringin): no transporter measured; its discussion asserts OATP **"pumps back"** ifosfamide into the lumen — the **wrong direction for an uptake family**, so treated as non-evidence. **Abstract and body disagree** (abstract: Cmax +22.9% / +17.8%, final sentence "decreased the Cmax"; table: Cmax +22.8% / +10.4%, **AUC unchanged**, n = 3 per table note). | — | Rodent, wrong route (ifosfamide is IV in the backbone), no transporter experiment. |

**Substrate vs inhibitor vs "some OATP" — stated explicitly.** OATP1B1/1B3 papers (21923755, 25618019, 30782852's
OATP1B emphasis) are **hepatic** and **do not answer** this question; I report them only so they are not mistaken
for it. **30863990's IC₅₀ is inhibition of a probe's uptake, not proof of transport.** The FDA table read live
(`fda.gov` DDI "Table 3-1") **does not list OATP1A2 or OATP2B1 at all**, so there is no regulatory
substrate list to lean on for either isoform. [read via a summarising fetch tool — not verbatim]

**What I searched (ADR-0026 — claims about my search, not the world).** *PubMed via `scripts/pubmed_fetch.py`,
2027-01-02:* (OATP1A2 OR SLCO1A2) × five drugs → 8 hits; (OATP2B1 OR SLCO2B1) × five drugs → 4; etoposide ×
(OATP2B1/1A2/SLCO/"organic anion transporting polypeptide") → 7; (cyclophosphamide OR ifosfamide) × same → 4;
(doxorubicin OR vincristine) × (OATP2B1 OR SLCO2B1) → 1; **alias-inclusive** ("OATP-A", "OATP-B", SLC21A3, SLC21A9)
× all five + vinca/anthracycline/oxazaphosphorine → 9; three broader "OATP AND {drug}" queries capped at
`retmax 30` (**so truncated — titles only, off-topic**). *Europe PMC full-text* (`BODY:`) etoposide × OATP2B1 → 49;
etoposide × OATP1A2 (OA) → 38; ifosfamide × (1A2/2B1) (OA) → 16; cyclophosphamide × (1A2/2B1) (OA) → 46 —
**only titles scanned; I grepped three OA reviews and one OA paper in full, not the 149 hits.**
**Not found under these terms** means exactly that. **Sources NOT searched or not reachable:** DrugBank (HTTP 403),
ACS publisher page for 30380886 (403), UCSF-FDA TransPortal (home page only — its search was not run),
Metrabase, ChEMBL, PharmGKB, ITC/Giacomini transporter reviews, Embase/Scopus, FDA "clinical substrates" sub-page.

---

## 2. The exposure-lowering entry — re-derived, not restated

`Clinical-Trial` (human PK) for the class; `Mechanistic` for its attribution.

**Mechanism statement.** Catechins/flavanones can inhibit apical uptake transport (OATP1A2/OATP2B1) at the
enterocyte, lowering oral absorption of an OATP substrate; t½ ~unchanged (pazopanib t½ GMR **1.12**, 90% CI
1.05–1.20) is the signature of reduced **input**. ⚠ **The pazopanib abstract I re-read does not name OATP** — that
attribution is a V2-lane inference, `[VERIFY]` at full text. **Evidence in this tumour specifically?** None direct.
Pazopanib is indicated in advanced STS (stated in the abstract) but the study was **15 healthy participants,
oral, single 200 mg tablet, GTE 833 mg tablet daily ×9 d**: AUC₀₋t GMR **0.53** (0.41–0.68, n = 13), Cmax **0.44**
(0.30–0.64, n = 14) — 43009441, re-fetched. The class-level review **39748104** (re-fetched): **72% of analyses**
reported decreases of **18–99%**, 6% a 50% rise (sildenafil), 22% no effect — **etoposide is not among the drugs
it lists.**

**Chemo screening line (`sarcoma-chemo-interactions` §9):** CYP3A4: not screened tonight | P-gp: not screened
tonight (but note 30863990's own statement that etoposide is an ABCB1 and ABCG2 substrate) | ROS-axis: not
screened | **Other: intestinal-uptake inhibition (exposure-LOWERING) — applies to the ORAL route only; doxorubicin
and vincristine, cyclophosphamide and ifosfamide IV are not reachable by it** | Citation: 43009441, 39748104,
12389073, 30863990, 30380886. **Harm/antagonism field:** exposure-lowering of a cytotoxic is the harm direction.
*A question about a regimen someone is actually taking belongs with their treating oncologist and hospital
pharmacist — documented interactions with etoposide (oral), doxorubicin (hepatic OATP, mouse).*

### 2a. The one human datum on a backbone agent, read for what it is

**12389073** (2002, *Eur J Clin Pharmacol*, abstract only): six **patients**, crossover, **oral etoposide after
grapefruit juice → AUC −26.2%; median absolute bioavailability 52.4% vs 73.2%**; the authors called the direction
"unexpected" and found large inter-individual variability. ⚠ Three limits a reader must carry: **n = 6**; grapefruit
juice also carries CYP3A/P-gp-active furanocoumarins, so the reduction is **not uniquely attributable to OATP**; and
the abstract says "randomized" while describing fixed days (1, 4, 8) — **order control unclear.** `Clinical-Trial`.
Rodent flavonoid data point the **other way** (titles only: kaempferol "enhanced bioavailability of etoposide" in
rats, PMID 19183886; quercetin and morin rat studies 19414395, 17315145) — **the human sign is not recoverable
from the rodent sign.**

---

## 3. V1's standing bound — re-derived, and it does not survive as written

**Claim tested:** *"after six runs there is STILL no human study of any V1 compound with ANY of the five backbone
agents."*

**Verdict: FALSE as worded → NARROWED.** Human studies exist for V1-listed compounds (omega-3 EPA/DHA, curcumin — both
in `sarcoma-vector-context v1`) co-administered with backbone regimens. **All abstract-level; none reports
backbone-agent PK; none is in sarcoma.**

| PMID | V1 compound | Backbone agent(s) | Design | Endpoint | Note |
|---|---|---|---|---|---|
| 34842343 | omega-3 | doxorubicin | RCT, n = 60, children, ALL | echo + oxidative-stress + troponin | toxicity protection claimed |
| 31192682 | omega-3 (EPA+DHA) | adriamycin/cyclophosphamide → paclitaxel | RCT, n = 53, LABC | CTCAE toxicity | **null** except xerostomia |
| 30912414 | omega-3 | CAF | RCT, n = 48, LABC | Ki-67, VEGF, OS/DFS | ⚠ **internally inconsistent**: text says Ki-67 "decreased" but the parenthetical gives 42.4 vs 39.2 without an unambiguous arm; survival in "weeks" — **not relied on** |
| 19920822 | DHA | FEC | **single-arm** phase II, n = 25 | ORR 44% | **cannot separate DHA from chemotherapy** |
| 40000988 | curcumin | vincristine | RCT, n = 141, children, ALL | neuropathy incidence 39.4% vs 70.0% | antileukaemic efficacy **not reported** in abstract |
| 39223927 | nano-curcumin | doxorubicin | RCT, n = 46, breast | LVEF | cardiac only |

**What survives, as the narrowed bound:** *"Under the terms searched (2027-01-02), I found **no human study of any
V1 compound with ifosfamide or etoposide**, and **no human PK study of any V1 compound with any of the five
backbone agents**; the human studies that exist are toxicity/PD trials of omega-3 and curcumin with
anthracycline, cyclophosphamide-containing and vincristine regimens, none in sarcoma."* The ifosfamide half is the
one that matters to the phenotype.

**PMID 1623211 — verified live.** *Anti-Cancer Drugs* 1992: ifosfamide PK in **20 patients with soft-tissue and bone
sarcomas**, IV; "Some patients also received NAC"; **"NAC had no effect on ifosfamide pharmacokinetics"**; day-1 vs
day-5 PK differed (auto-induction). ⚠ **Parent-drug plasma PK only — a PK null is not a PD null.** The
per-arm *n* is not in the abstract; the abstract's "1.2 or 2.0 mg/m²/day" is almost certainly a units slip and I do
not restate it. **NAC is a V2 compound, not V1, so it does not retire V1's bound** — V1's bound is retired by
omega-3/curcumin, not by NAC. It **does** matter as the only human ifosfamide-vs-supplement-class PK read I found,
and it is sarcoma-setting (P2).

---

## 4. The two IV-agent transporter routes — verified

| Clause | Verdict | Species · system · endpoint | Caveat |
|---|---|---|---|
| **Hepatic OATP inhibition → HIGHER doxorubicin plasma exposure** | **Confirmed in direction, in mouse only** | Mouse Oatp1a/1b⁻/⁻ (24554572: AUC **1.3×**) and Slco1a/1b⁻/⁻ (27777271: AUC **1.7×**, clearance **−40%**) | Genetic knockout ≠ chemical inhibition; **rodent sign ≠ human sign**; no human datum; EGCG plasma is sub-µM (n18) so a systemic-inhibitor concentration is unestablished. |
| **hOCT2 renal uptake of ifosfamide → lower toxicity if blocked** | **Confirmed in direction, in vitro** | 21077648 (2011, abstract): ifosfamide — **not** cyclophosphamide — is transported by **hOCT2-expressing cells**, also in isolated **human and mouse** proximal tubules, absent in OCT-deficient mice; **cimetidine "completely prevented" ifosfamide-induced loss of viability in hOCT2 cells** | "Proposed", never shown in patients. **Tumour uptake of ifosfamide was not tested**, so the effect of blocking OCT2 on **tumour kill is `UNEXAMINED`.** |
| **"Cyclophosphamide did not interact with OATs or OCT2"** | **Correct for OATs and OCT2 — and silent on OATPs** | same paper: "both did not interact with **organic anion transporters**" | ⚠ **OATs (SLC22A) ≠ OATPs (SLCO).** Full text not read (ACS 403) — which OATs were tested is `[VERIFY]`. V1 night 18 paraphrased this as support for the OATP leg; it is not. |
| **Neither route lowers TUMOUR exposure** | **Mostly — with one counter-datum** | 35008681 (full text read): **naringin at 500 µM attenuated doxorubicin (100 µM, 72 h) cytotoxicity in OATP1A2-transfected HEK293 cells** — the only exposure-lowering-at-the-cell datum for an IV agent | **Supra-physiological concentrations, transfected non-tumour cells**; in the breast lines it was the OCT blocker MPP⁺, not naringin, that acted — the abstract's "cell lines expressing the respective transporters" **merges two experiments.** |

**Human tumour-level datum for the route:** 24671357 (2014, **breast, n = 124**, IHC, retrospective, anthracycline/taxane
NAC): **combined high OATP1A2 / high OCT6** independently predicted good pathologic response in TNBC. Tier
`Dietary-Observational` is the wrong box — this is **tumour-expression association**, tagged `Mechanistic` (P3,
non-sarcoma, **taxane** is OATP1A2's named substrate in the abstract, not doxorubicin).

---

## 5. Identifiers — re-fetched this session vs carried

**RE-FETCHED live (NCBI E-utilities, 2027-01-02), abstract read:** 43009441, 39713774, 1623211, 21077648, 39748104,
35399656, 32407265, 35678032, 27981349, 12389073, 27777271, 24554572, 35008681, 28828541, 30380886, 30782852,
26318989, 21039758, 21824501, 25618019, 21923755, 25757960, 39566716, 25301452, 31719649, 30863990, 30652318,
24671357, 34842343, 31192682, 30912414, 19920822, 40000988, 39223927.
**Full text read (targeted sentence extraction, not whole-paper):** 30863990 (PMC6510822), 31719649 (PMC6851181,
PubMed-MCP), 35008681 (PMC8745601), 32806706 (PMC7464370). **Full text grepped, no drug-level hit:** 39143954,
36015138. **Full text NOT obtainable:** 27777271 (PMC5198512 — Europe PMC returned a stub), 30380886, 28828541,
21077648, 12389073, 24554572 → **all abstract-level; claims resting on them are tagged so.**
**Titles only:** 19183886, 19414395, 17315145.
**CARRIED from the brief or repo, NOT re-fetched:** 24419562, 29480324, 37639334, 35594703 (four of the "seven human
PK studies"; I re-fetched only **three of the seven** — 43009441, 35678032, 39748104 — plus the related human
rosuvastatin study 35399656; the count "seven" is **carried**); 12649196 (Allen 2003, seen only as a reference string inside 30863990); **the 0.90 / ≤0.10 figures**.
**Not an identifier defect, but read-time defects found (the named project defect class — "correct identifier,
stripped of species / route / endpoint"):** (1) 30863990's "Fahrmayr 2012 = OATP2B1" (the paper is **OATP1B1**);
(2) 31719649 abstract ≠ its own table (direction of Cmax/Tmax); (3) 35008681 abstract merges a naringin/HEK
experiment with an MPP⁺/breast-line one; (4) 21077648 "organic anion transporters" read as "OATPs" by V1 n18;
(5) 30652318 is **monkey** OATP2B1 — a reader skimming "OATP2B1 transports etoposide" loses the species.
⚠ **Five instances at full-text/careful-abstract level — zero of which an identifier grep can see.**

**`research_models.py`: NOT USED.** Bought nothing; navigation was done with direct queries, and I did not want a
score near any `[VERIFY]` (ADR-0024). **Grounding (`openmed_ner.py --team v1-supplement`, comma-separated list):
exit 0; 14/14 chemical entities detected by both chemical models with exact spans and no merged spans.** ⚠ **The
team's models are chemical-only: OATP1A2, OATP2B1, SLCO1A2, SLCO2B1, OCT2, "Ewing sarcoma" and "grapefruit juice"
were NOT detected — they are UNGROUNDED, not wrong.** Grounding is neither fact-checking nor tiering.

---

## 6. Corrections to artifacts already in the repo (forward-only; nothing retro-edited — ADR-0039)

| Where | Said | Now |
|---|---|---|
| V1 n18 `bioavailability.md` §"Is etoposide an intestinal OATP1A2/2B1 substrate? I found no paper that says so" | none found | **Superseded for OATP2B1:** 30380886, 30863990, 30652318 (species-qualified). **OATP1A2 still not found.** |
| V2 n22 `antioxidant-protocol.md` §FH falsifier rationale "OATP1A2 substrate status is established for fexofenadine and nadolol, not etoposide (query A3 found none)" | none | Same supersession. ⚠ **That falsifier is also a compound criterion** ("OATP1A2- **and** OATP2B1-expressing cells < 2×, **and** catechin does not reduce Papp > 20%") — ADR-0040 says split; forward-only note, not a re-scoring. |
| V1 n18 §"Cyclophosphamide did not interact with organic anion transporters or hOCT2 … (PMID 21077648)" | used as support on the OATP leg | **OATs ≠ OATPs.** Correct for OCT2; says nothing about OATP1A2/2B1. |
| Lead's brief / register: "after six runs … NO human study of any V1 compound with ANY backbone agent" | — | §3. |

---

## 7. Phenotype lens (mandatory) — per lead advanced

| Lead | Calls on the **alkylator (ifosfamide/cyclophosphamide) response** | Calls on other backbone agents | Basis |
|---|---|---|---|
| Intestinal OATP-uptake inhibition by polyphenols | **UNEXAMINED** for ifosfamide/cyclophosphamide IV. *(Predicted inapplicable to an injected drug — that is an a priori expectation and is not recorded as UNTOUCHED.)* | **BLUNT — HAZARD, oral etoposide only**: 12389073 (−26.2% AUC) + OATP2B1 signal | Human n = 6; in-vitro ×3 |
| Oral cyclophosphamide × polyphenols | **UNEXAMINED** — I found no study; oral cyclophosphamide is a real formulation (6539613, 1984 bioavailability paper, title only) | — | search returned nothing joined |
| Hepatic OATP1A/1B inhibition (systemic) | **UNSUPPORTED-by-search**: no OATP route found for ifosfamide/cyclophosphamide | doxorubicin plasma **↑** (mouse) — the **toxicity** direction; tumour effect `UNEXAMINED` | 24554572, 27777271 |
| hOCT2 block (ifosfamide renal uptake) | **UNEXAMINED** for tumour kill — tumour uptake never tested | — | 21077648 |
| Omega-3 / DHA (human, with AC/CAF/FEC) | **UNEXAMINED** (no ifosfamide study) | toxicity-protective signals; **efficacy not separable** (single-arm / inconsistent) | §3 |
| Curcumin (human, with vincristine / doxorubicin) | **UNEXAMINED** (no ifosfamide study) | protects neuropathy / LVEF endpoints; antitumour effect of the backbone agent not reported in either abstract — **whether it blunts is unknown**, not shown absent | 40000988, 39223927 |
| NAC × ifosfamide (V2 compound, context only) | **UNTOUCHED (PK arm only)** — examined, parent-drug PK unchanged in 20 sarcoma patients; **PD arm `UNEXAMINED`** | — | 1623211 |

---

## 8. Forward Hypotheses

Each criterion is **single-clause** (ADR-0040), states a **magnitude** and a **confounder with its pre-committed
verdict**, and **declares its free choices before any run** (ADR-0030) so that nobody re-cuts the bar after seeing
data (ADR-0034). **No simulation is claimed or reserved by this file;** FH-23.3 needs a computation and the V1 lead
decides whether to run it.

### `[Forward Hypothesis] FH-23.1` — etoposide is a *direct* OATP2B1 substrate, and a catechin/flavanone can lower its apical uptake in a polarised human enterocyte model

*Tier:* `Theoretical`. *Mechanistic basis:* three in-vitro papers point at OATP2B1 but **none measured etoposide
itself in human-OATP2B1 cells**; a cytotoxicity shift and a probe-inhibition IC₅₀ are indirect and efflux-confounded
(30863990's own caution). *Why untested:* the two human-isoform papers were *method* papers, not etoposide studies.
*Design (three separate experiments):* (a) LC-MS/MS intracellular etoposide, OATP2B1-HEK vs vector-HEK, at
three etoposide concentrations across a pH series that includes an intestinal-lumen-like acidic value and pH 7.4
`[pH-dependence of OATP2B1 transport is textbook-level but not read this session — VERIFY]`; (b) same for OATP1A2
(so the missing isoform is answered); (c) Caco-2 (or equivalent) apical→basolateral Papp of etoposide ± catechin at a
lumen-relevant concentration.

- **F1 (direct uptake, OATP2B1).** *Magnitude:* intracellular etoposide ratio OATP2B1/vector **< 2.0** at all three
  concentrations. *Confounder:* endogenous/engineered ABCB1/ABCG2 efflux lowers net accumulation (30863990 names
  it). *Verdict pre-committed:* ratio < 2.0 **with** efflux inhibited → "not a direct substrate in this system" ;
  ratio < 2.0 **without** efflux inhibition → **"NOT CLOSED"**, never "not a substrate".
- **F2 (direct uptake, OATP1A2).** Same magnitude and confounder, reported separately; a non-firing result reads
  "not shown", because nothing in the literature I reached has ever measured it.
- **F3 (barrier Papp).** *Magnitude:* Papp reduced by **< 20%** with the catechin (threshold chosen to sit just under
  the −26.2% of 12389073 and declared now). *Confounder:* the same catechin also inhibits P-gp, which **raises**
  etoposide Papp and can mask an OATP effect; a second confounder, **chemical binding of etoposide by the catechin in
  the donor** (class 9, second bullet), lowers free drug with no transporter involved. *Verdict:* < 20% → **"not shown,
  NOT CLOSED"** unless repeated with P-gp inhibited; a ≥ 20% fall that persists in a **cell-free** donor mixture →
  attributed to binding, **not** transport.

*Phenotype lens:* **BLUNT (hazard)** for etoposide exposure if it holds; **ifosfamide response UNEXAMINED.**
*Fusion-agnostic;* driver-independent (a pharmacology claim).

### `[Forward Hypothesis] FH-23.2` — the 26.2% fall in oral etoposide AUC after grapefruit juice decomposes into an OATP part and a CYP3A/P-gp part, and only the OATP part transfers to polyphenols

*Tier:* `Theoretical`. *Basis:* grapefruit juice carries flavanones (naringin, the component 21039758 credits for
OATP1A2 inhibition) **and** furanocoumarins (CYP3A/P-gp). *Design:* crossover PK of oral etoposide with (i) whole
juice, (ii) furanocoumarin-free/flavanone-rich preparation, (iii) control, in a population already receiving oral
etoposide as standard care — **a study design for researchers, not advice for anyone**; PK endpoint AUC and Cmax.
*Why untested:* the only human datum (12389073) is a 2002 pilot; its authors did not attribute a mechanism.

- **F4.** *Magnitude:* the geometric-mean AUC ratio of (ii)/(iii) has a **90% CI lower bound ≥ 0.80** (i.e. no
  reduction beyond 20%). *Confounder:* oral-etoposide bioavailability is intrinsically highly variable (12389073:
  "large in all arms"), so a **CI spanning 0.80–1.25 is an underpowered null**. *Verdict:* CI spanning 0.80–1.25 →
  **"not closed — underpowered"**, never "no OATP effect"; only a CI wholly inside 0.80–1.25 licenses "no effect of
  at least 20%".

*Phenotype lens:* **BLUNT (hazard)** for oral etoposide exposure; ifosfamide **UNEXAMINED**.

### `[Forward Hypothesis] FH-23.3` — whether the OATP1A2 → doxorubicin route is even *available* in this tumour is a tumour-expression question nobody has asked

*Tier:* `Mechanistic`. *Basis:* 35008681 shows an OATP1A2 inhibitor reducing doxorubicin cytotoxicity in
OATP1A2-transfected cells; 24671357 shows OATP1A2/OCT6 IHC associated with anthracycline/taxane response in TNBC.
**Neither is sarcoma.** *Pre-registration check (ADR-0040 "grep before you pre-register"):* I grepped
`sims/*/*_per_gene.csv` for `SLCO1A2` and `SLCO2B1` — **zero hits in the five per-gene files**; both appear only in
Sim 01's CIC-DUX4 **signature** (log2FC 0.0116 and 0.1308), which is a *differential*, not an abundance, so **tumour
expression is `UNEXAMINED`** and no prior computation answers it. *Design (a computation — the lead decides whether
to run it; I mint no number):* DepMap RNA-seq expression for the **24 Ewing + 3 CIC-DUX4** lines, **pooled-and-unsplit
is an Ewing/P1 claim** (ADR-0029); report `n_lines` **and** `n_patients` (CIC branch = 3 lines, 2 patients, ADR-0033);
name the assay (RNA, **not** CRISPR — the CIC branch has n = 0 CRISPR, ADR-0031).

- **F5 (SLCO1A2).** *Magnitude:* branch-median `log2(TPM+1)` **< 1.0** (an **expressed** bar for an expression
  question, not a background floor; estimator, floor and pseudocount to be declared in the script before the run).
  *Confounder:* cell-line RNA ≠ patient tumour — stroma and endothelium express these transporters, and RNA ≠
  membrane protein. *Verdict:* < 1.0 → "not expressed above the bar **in these lines**; says nothing about patient
  tumour or microenvironment"; ≥ 1.0 → "route not closed at RNA level", **never** "transporter functional".
- **F6 (SLCO2B1).** Same bar, confounder and verdicts, reported separately (30380886 describes OATP2B1 as
  "ubiquitously expressed", so expect a **non-firing of the "absent" reading** and plan the confounder clause
  accordingly).

*Phenotype lens:* tumour-side OATP1A2 **would be a BLUNT route only for doxorubicin**, not for the ifosfamide
response; **UNEXAMINED.** *Fusion-agnostic;* but **DepMap-only evidence inherits the D1/D4 tie** — the 3 CIC lines
speak only for D1/D2 (~0.42).

---

## 9. What I Could Not Establish

- **No direct (LC-MS) etoposide uptake into human OATP2B1 or OATP1A2 cells** — the OATP2B1 case is two indirect human
  papers plus a monkey-ortholog paper; the OATP1A2 case for etoposide is **empty**.
- **Full text of six load-bearing papers** (27777271, 30380886, 28828541, 21077648, 12389073, 24554572) was not
  obtainable; their claims are **abstract-level**. 27777271's human-isoform numbers beyond what the abstract gives
  are unread.
- **30863990's numeric SR for etoposide** (Fig. 4 / Table S4) was not extracted — only that etoposide was listed
  among the substrate-positive compounds (Table 1).
- Whether **OATP1A2 or OATP2B1 dominates intestinal uptake in humans** — not established here; 21824501 (abstract)
  says both "have been suggested".
- **Whether 43009441's effect is OATP-mediated** — the abstract does not say so; carried from V2, `[VERIFY]`.
- **Any human datum that a V1 compound changes the exposure of any backbone agent** — none found; 12389073 is juice.
- **Oral cyclophosphamide × polyphenol** — found nothing; a coverage state, not a negative.
- **Whether this phenotype's treatment ever involves an oral formulation** — not a question this repository may
  answer about anyone (SCOPE.md); I treat oral etoposide only as a **literature fact about relapsed Ewing**.
- **DrugBank, TransPortal search, Metrabase, PharmGKB** — not reached (§1).

**Red-team pass (one, `sarcoma-pre-output-check` Part D).** (1) *Load-bearing assumption:* that "transported in
transfected cells" implies "transported at enterocyte level in humans" — if wrong, oral etoposide reverts to
~0.10. (2) *Strongest disconfirming evidence:* the monkey/human split in 30652318, the efflux-masking caution in
30863990, vincristine's ~10% OATP share, doxorubicin's discordance across HeLa/HEK/MDCKII, and the fact that the
only human etoposide datum is a confounded juice — **I searched for these as hard as for support.** (3) *Alternative
outside V1–V4:* a **transporter-pharmacology / DDI-screening supplementary team** (direct uptake assays) would
answer F1–F3 in a way no literature lane can — flagged, not forced into a vector. (4) *Flip test:* if the OATP
attribution of 12389073 is wrong, the −26.2% stands as a **CYP3A/P-gp or binding** datum and the row's class is
unaffected but **assumption-contingent**. (5) *Steer audit:* the brief framed "yes raises, no retires" — I
**tested** that binary and found it cannot carry a "yes" that is in vitro, abstract-level, agent-specific and
route-specific; the lead's second number is split for that reason, not to satisfy the framing.

## 10. Atypical-case note

Every claim here is **fusion-agnostic** (transporter pharmacology) and applies whatever the driver; nothing depends on
a CIC-fusion protein being present. Any DepMap-based tumour-expression statement (FH-23.3) carries the Ewing/CIC
pooling caveat above.

## 11. Cross-vector flags

- **V2:** the three supersessions in §6; please carry them and split the n22 FH falsifier under ADR-0040. NAC's
  1623211 null is **untouched-PK / unexamined-PD** — do not let "PK null" be read as "PD null".
- **V3 / V4:** none.
- **Orchestrator:** the "standing bound" text in the register should be replaced with the §3 narrowed wording.

## Proposed rows — for the V1 lead to apply (I edit neither file)

**`findings-ranking.md` — Night 23 V1 supplement rows** (`| # | Finding | Tier | Conf. | Feas. | ALKYLATOR AXIS | Night credit |`;
IDs are placeholders for the lead to renumber):

```
| X-N23-S1 | **Etoposide is an OATP2B1 substrate in vitro** — two human-isoform papers by INDIRECT methods (PMIDs 30380886, 30863990) + one MONKEY-ortholog direct-uptake paper (30652318); ⚠ no direct LC-MS uptake in human OATP2B1/1A2 cells; OATP1A2 NOT found | Preclinical-Cell | 0.55 | n/a | **BLUNT (hazard) for oral-etoposide exposure only; ifosfamide response UNEXAMINED** | **credit 1 night** (data axis) |
| X-N23-S2 | **Doxorubicin is an OATP1A2 substrate in vitro** (PMIDs 24554572, 27777271, 35008681) and mouse Oatp1a/1b knockouts raise plasma AUC 1.3–1.7× — ⚠ knockout ≠ inhibitor; rodent sign ≠ human sign; OATP2B1 NOT found | Preclinical-Cell / Preclinical-Animal | 0.75 in vitro; human in-vivo UNEXAMINED | n/a | **UNEXAMINED (tumour kill); toxicity direction ↑ plasma** | **credit 1 night** (data axis) |
| X-N23-S3 | **Vincristine is an OATP2B1 substrate in transfected hamster cells but only ~10% of human hepatocyte uptake** (PMID 28828541, abstract-level) | Preclinical-Cell | 0.55 | n/a | not applicable | **credit NO night** — weak, hepatic |
| X-N23-S4 | **Cyclophosphamide and ifosfamide: NO OATP1A2/2B1 substrate evidence found under stated terms** ⚠ a claim about the search; 21077648's "organic anion transporters" are OATs, NOT OATPs | — | 0.65 that the literature I could reach is silent | n/a | **UNSUPPORTED-by-search (OATP route); ifosfamide's documented route is hOCT2 (renal)** | **credit 1 night** (search-bounded negative) |
| X-N23-S5 | **V1's standing "no human study" bound is FALSE as worded and is NARROWED**: human RCTs of omega-3/DHA and curcumin with anthracycline / cyclophosphamide-containing / vincristine regimens exist (PMIDs 34842343, 31192682, 30912414, 19920822, 40000988, 39223927) — toxicity/PD endpoints, none with backbone PK in its abstract, none in sarcoma; **none found with ifosfamide or etoposide** | Clinical-Trial | 0.80 (search-bounded) | n/a | **UNEXAMINED (ifosfamide)** | **credit 1 night** (falsification of own standing claim) |
| X-N23-S6 | ⚠⚠ **The transfer number was hiding two cells**: intestinal route → IV backbone **≤ 0.05**; **oral etoposide ~0.30 (0.15–0.45)** — quoted WITH "0.90 that the class is real" | Mechanistic | 0.30 (judgement) | n/a | **BLUNT (hazard), oral etoposide; the ifosfamide response has the weakest OATP link of the five** | **credit 1 night** (direction axis) |
| X-N23-S7 | **FIVE "correct identifier, stripped of species/route/endpoint" instances found at read time in papers cited for this question** (30863990↔21923755; 31719649 abstract≠table; 35008681 merged experiments; 21077648 OAT≠OATP; 30652318 monkey) | Established (audit) | 0.85 | n/a | not applicable | **credit NO night** — method axis |
```

**`leads-register.md` — amendment to `L-V1-POLYPHENOL-EXPOSURE-DROP` (night 3 candidate; lead to decide whether the
night counts as independent):** *"Falsifier state 2027-01-02: **both legs now FAIL** — oral etoposide is used (39713774)
AND etoposide/doxorubicin/vincristine are OATP substrates in vitro (30380886, 30863990, 30652318, 24554572, 27777271,
35008681, 28828541; OATP1A2×etoposide not found; cyclophosphamide/ifosfamide not found). Confidence **0.90** that the
class is real **AND** **≤ 0.05** transfer via intestinal route to IV agents **AND ~0.30** (0.15–0.45) for oral
etoposide. **State: EXPLORING; the row is not retired.** Human datum 12389073 (−26.2% oral etoposide AUC, n = 6,
CYP3A/P-gp co-modulation unexcluded). Ifosfamide — the agent behind the documented alkylator response — has no OATP
link found."*

**New row:** `| L-V1-ETOPOSIDE-OATP2B1-ORAL | Etoposide is an OATP2B1 substrate in vitro and the only backbone cell where an intestinal-uptake polyphenol effect is mechanistically reachable | 23 (2027-01-02) | 0.30 that a dietary OATP-active flavonoid lowers oral etoposide AUC by ≥ 20% in humans; 0.55 that direct uptake would be confirmed | Preclinical-Cell / Clinical-Trial | YES — first cell in which the lane's exposure-lowering class meets a backbone agent | F1–F4 above (magnitude + confounder each; "not closed" verdicts pre-committed) | EXPLORING, night 1 — BLUNT (hazard), oral route only |`

**New row:** `| L-V1-STANDING-BOUND-NARROWED | "No human study of any V1 compound with any backbone agent" is FALSE as worded; narrowed to "no human PK study with any; none at all with ifosfamide or etoposide" | 23 | 0.80 search-bounded | Clinical-Trial | YES — retires a standing claim | a human study of a V1 compound with ifosfamide or etoposide at ANY endpoint, found under broader terms, retires the narrowed form; confounder = retrieval miss (the same failure that produced V2's D5) | CLOSED-AS-NARROWED; re-search each night |`

**Proposed `skill-mandates/sarcoma-chemo-interactions.md` §9 addition (not under `.claude/`):** *"When citing a
transporter finding, name the **isoform, species, system and endpoint** — OAT (SLC22) ≠ OATP (SLCO); monkey ≠ human;
'inhibits probe uptake' ≠ 'is transported'. The only backbone cell where the intestinal-uptake mechanism is reachable
is **oral etoposide**; IV agents are reachable only by the systemic (hepatic OATP, mouse) route, which **raises**
plasma exposure."*

*Research simulation / hypothesis generation only — not medical advice.*
