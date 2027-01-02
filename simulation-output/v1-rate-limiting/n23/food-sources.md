# V1 Rate Limiting — Food Sources · Night 23 (run v6, 2027-01-02) · COVERAGE AUDIT of the dietary track against the alkylator axis
## Sub-agent role: Food Specialist · Output for: V1 Lead reconciliation

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing
> or treatment recommendation, and NOT about any individual.** The unit of analysis is a **disease
> phenotype** (`SCOPE.md`, normative; read first). Nothing here assesses anyone's regimen or intake,
> produces a dose, frames a food as helping / neutral / harmful **for a person**, or tells anyone to start,
> stop, delay, substitute, sequence or time anything. **"HAZARD" in this file is the project's
> phenotype-lens term — a hazard to the inference that a V1 candidate is compatible with an alkylator-
> responsive phenotype — never a statement about what anyone eats.** Documented interactions are cited as
> published pharmacology and are not applied to any medication list. A question about a real regimen
> belongs with the treating oncologist and hospital pharmacist, who hold the medication list, organ
> function, cycle timing and authority to act.

**Summary.** For each of V1's **14 dietary compounds**, (a) food sources (the standing role output),
(b) its **alkylator-axis state** — `BLUNT / PROTECT / UNTOUCHED / UNEXAMINED / UNSUPPORTED`, kept strictly
apart — with the citation that puts it there or the explicit statement that none does, and (c) its
concentration-mismatch status. **Excludes:** re-grading of `L-V1-CURCUMIN-ALKYLATOR-BLUNT` and
`L-V1-RESVERATROL-BACKBONE-BLUNT` (read, cited, **not re-graded**); the OATP/transporter mechanism behind
`L-V1-POLYPHENOL-EXPOSURE-DROP` (Supplement specialist's work tonight — cited and moved on); any new
compound (this is an audit, not a search for candidates); any simulation (none run, **no `sims/NN-*/`
directory created, no simulation number claimed or reserved**).

**Confidence: medium on the counts, low on every individual direction.** The counts follow from PubMed
title/abstract searches I can reproduce (§9) and from ~65 abstracts I read; but every "examined" call is
**abstract-level**, nearly every datum is a non-sarcoma mouse or cell-line result at a concentration 10–1000×
above food-achievable exposure, and the synergy literature is positive-result-biased, so the **absence of
nulls below is expected and is not evidence that nulls do not exist**.

---

## 0. THE ANSWER, FIRST — the count

| State (alkylator axis, oxazaphosphorine limb primary) | Compounds | n / 14 |
|---|---|---|
| **`UNTOUCHED` — examined, evidenced absence of effect** | **none** | **0** |
| **`UNSUPPORTED` — examined, the claim failed** | none | 0 |
| **`UNEXAMINED` — nobody in the PubMed-indexed literature I searched looked at a TUMOUR-response endpoint with an oxazaphosphorine** | **berberine** (class-proxy BCNU only), **lycopene**, **kaempferol**, **luteolin** | **4** |
| **Examined, direction PROTECT (cand.)** | quercetin, fisetin, selenium (organo/nano forms only), EGCG (weak) | 4 |
| **Examined, direction BLUNT (cand.) — each with an opposite-direction paper** | curcumin (carried row), sulforaphane (mustard, in cells), zinc (melphalan, in mice) | 3 |
| **Examined, CONFLICTED — no single nearest-chemistry direction; hazard flag retained** | omega-3 EPA/DHA, apigenin, genistein | 3 |

**So the honest answer to "UNTOUCHED vs UNEXAMINED" is neither of the two V3-shaped outcomes:
`UNTOUCHED` = 0 of 14, `UNEXAMINED` = 4 of 14 — and the other 10 were LABELLED wrongly in V1's earlier nights,
in the opposite direction.** V1 carried `UNTOUCHED*` (asterisk = "untouched by default") for EGCG, selenium,
omega-3, vitamin D and berberine, and `UNEXAMINED` / "not called" for quercetin, apigenin, fisetin, genistein
and zinc. **The defect is the same defect V3 found in itself — a label that recorded the lane's own search
coverage rather than the literature's — but here it mostly ran the other way round:** nine compounds had
direct alkylator-combination experiments in PubMed that no V1 night had retrieved, because the earlier
searches were one-off queries against one axis at a time. **Nobody in this lane had looked; the literature
had.** That is a finding about V1's search depth, and it does **not** improve any compound's standing:
every one of those experiments is in a non-sarcoma model, most at ≥10× food-achievable concentration.

**No compound earns `UNTOUCHED`, and that is stricter than the lane's own earlier definition.** §1 states
the admission test. The three nearest candidates (EPA vs cyclophosphamide in vitro; curcumin and PEITC vs
cyclophosphamide clastogenicity in mouse marrow) each fail at least one of its four legs.

**Compounds whose state I am CHANGING (10 of 14; reasons in §4):** quercetin (UNEXAMINED → PROTECT cand.),
fisetin (UNEXAMINED → PROTECT cand.), apigenin ("not called" → CONFLICTED), genistein (UNEXAMINED →
CONFLICTED), zinc ("not called" → **BLUNT cand. / HAZARD**), EGCG (`UNTOUCHED*` → PROTECT cand., weak),
selenium (`UNTOUCHED*` → PROTECT cand., non-food forms), omega-3 (`UNTOUCHED*` → CONFLICTED), berberine
(`UNTOUCHED*` → `UNEXAMINED`), sulforaphane (BLUNT cand. **MECH → DIRECT-vitro**, same direction).
**Unchanged (4):** curcumin, lycopene, kaempferol, luteolin.

**Hazards (carried under the lens rule "anything that would blunt is a HAZARD however good its own
mechanism looks"): zinc, sulforaphane, curcumin (carried), plus hazard flags on apigenin, genistein and
omega-3.** The **new** ones are **zinc** and **sulforaphane's mustard datum** (§5).

**One counter-example to V1's standing bound, flagged not searched:** omega-3 has **human** studies that
include cyclophosphamide-containing regimens (§6.1). The bound as worded ("no human study of any V1 compound
with ANY of the five backbone agents") is not true at that level of resolution.

---

## 1. Definitions, and the admission test for `UNTOUCHED` (ADR-0040 form)

- **`UNEXAMINED`** — nobody looked. A coverage gap. **`UNTOUCHED`** — somebody looked and found an
  evidenced absence. **`UNSUPPORTED`** — somebody looked and the claim failed. **An *a priori*
  expectation is not an examination and is never recorded as one.** `(cand.)` = candidate: the direction is
  reported, but at abstract level, in a model and at a concentration that do not establish transfer.
  **Normal-tissue protection data (ovary, kidney, bladder, heart, marrow) are never counted as PROTECT and
  never counted as an examination of tumour response** — lycopene, kaempferol, luteolin and berberine each have
  a shelf of such papers and that shelf is why they are `UNEXAMINED`, not `UNTOUCHED`.
- **Limbs kept apart.** *Oxazaphosphorine limb* (cyclophosphamide, ifosfamide, mafosfamide,
  4-hydroperoxycyclophosphamide) — what the relapse CR was bought with — is the primary limb. *Class-proxy
  limb* (melphalan, mechlorethamine, chlorambucil, busulfan, BCNU, temozolomide, dacarbazine) is reported
  but **never allowed to set the call alone**, and **temozolomide is the weakest proxy**: its response runs
  through O⁶-methylguanine / MGMT, whereas the oxazaphosphorine mustards act chiefly through N7-guanine
  cross-links `[no direct citation; mechanism inferred from alkylation-lesion chemistry — not looked up
  tonight]`. Most class-proxy hits in §9 are temozolomide-in-glioma and are **not** weighed as oxazaphosphorine
  evidence.
- **Nearest-chemistry rule for the carried call.** The call follows the nearest-chemistry datum
  (oxazaphosphorine > other nitrogen mustard > other alkylator). **Where any direct datum within the mustard
  class points to BLUNT or to reduced activation of the active metabolite, the HAZARD flag is retained** even
  if other papers point the other way — because the lens asks what would break the response, not what would
  average out.

**`UNTOUCHED` admission test — four SEPARATE legs, each with its confounder and the verdict a failure
pre-commits me to.** *Declared after the query grid was run and before any compound was classified; it is
stricter than the lane's earlier "a searched, tested null" and I am saying so rather than hiding it.*

| Leg | Magnitude / bar (the bar that answers the question asked) | Confounder it must survive | If the leg fails |
|---|---|---|---|
| **U1 endpoint** | a **tumour-cell** response endpoint — kill, regression, apoptosis, or CI/Bliss shift — **not** normal-tissue toxicity or clastogenicity | a normal-marrow DNA-damage null says nothing about tumour kill | "not closed" — stays `UNEXAMINED` at the response level |
| **U2 agent competence** | an oxazaphosphorine **in a form that can act in the assay**: 4-HC / mafosfamide, or CP/IFO with metabolic activation or in vivo | **cyclophosphamide and ifosfamide are prodrugs needing CYP activation** (`sarcoma-chemo-interactions` table), so a "null" with parent CP in a hepatocyte-free culture cannot detect anything | the null is void; "not closed" |
| **U3 power** | the source reports an interval or pre-stated margin that **excludes a ≥1.5-fold IC50 shift or a ≥0.2 deviation in the combination index** | a "no difference" from an underpowered assay | "not closed" |
| **U4 exposure** | tested at a compound concentration **within 10× of food-achievable free exposure** | a null at a supra-physiological concentration does not cover the achievable range | the null is a null *at that concentration only* |

**Result: 0 of 14 pass even U1–U3 together.** I read no paper whose abstract reports a power statement or
margin, so **U3 fails by construction at abstract level** for every candidate null (a full-text reader could
still rescue one — §8).

---

## 2. AUDIT TABLE — compound × food source × alkylator-axis state × evidence-or-explicit-absence × mismatch

Evidence is written **[species · route · endpoint]**; a number without those three is not carried.
`P4` = pathway-only directness for every entry (no sarcoma combination datum); exceptions noted.

| Compound | Food sources (§3) | Alkylator-axis state (carried call) | Evidence that puts it there — or the explicit absence | Concentration-mismatch status |
|---|---|---|---|---|
| **Quercetin** | capers, raw red onion, kale, apple skin | **PROTECT (cand.)** — *was UNEXAMINED (n20)* | **37895893** [mouse 4T1 TNBC · **dietary quercetin + CP** · tumour control ↑, T/NK ↑, Treg ↓]; **34951067** [cell + mouse TNBC · **Que + AC** · antitumour effect ↑, cardiotoxicity ↓ — mechanism ROS/ERK1/2]; **39519817** [2 bladder lines · **quercetin + mafosfamide** · synergy CI<1 **only when mafosfamide came first**, not reverse]; **31360305** [leukaemia lines · quercetin/apigenin + **CP**, cisplatin, chlorambucil · synergy lymphoid, antagonism with some agents in myeloid]. n=1 bladder case report (26844468). **No BLUNT datum found.** | **10–500×** (v6 `[VERIFY]`); free aglycone **not detectable** in plasma after oral quercetin glycosides (11361045, carried from n20); concentrations in 37895893/39519817/31360305 **not in abstracts** → `[VERIFY]` |
| **Omega-3 EPA/DHA** | oily fish, oysters | **CONFLICTED** — *was `UNTOUCHED*` (n18)* | PROTECT-leaning: **15523890** [mouse MAC16 colon adenocarcinoma · EPA + **CP** · growth inhibition ↑]; **19920822** [human n=25 single-arm phase II · DHA + FEC · RR 44%, no comparator]; **30912414** [human RCT n=48 · omega-3 + neoadjuvant CAF · Ki-67 ↓ — abstract internally inconsistent, see §6.1]. Null: **33678115** [cell lines ALL/Burkitt/AML/neuroblastoma · EPA ± **CP** · cytotoxicity unchanged] — **fails U2 (parent CP?) `[VERIFY]` and U3**. BLUNT-leaning: **26181186** [mouse · fish-oil-derived 16:4(n-3) · neutralised chemotherapy; **agents not named in the abstract**]. | incorporation into membranes is diet-achievable (v6: 20638827); raft/RAS effect concentration **not retrieved**; cell-line EPA 0.01–300 µg/mL (33678115) |
| **Berberine** | **no realistic food source** (trace in barberry) | **`UNEXAMINED`** (oxazaphosphorine) — *was `UNTOUCHED*` (n20)* | Tumour datum only with a **nitrosourea**: **2122945** [human brain-tumour lines + rat 9L · berberine + **BCNU** · additive; abstract truncated]. Oxazaphosphorine hits (15) are **all normal-tissue protection** (renal, hepatic, ovarian, cystitis) or reviews — **not counted**. | berberine used at **150 µg/mL ≈ 446 µM** (2122945; MW 336.4, my arithmetic) vs oral bioavailability ~0.68% in rat / low ng/mL in humans (42653808, carried from v6) |
| **Lycopene** | cooked/processed tomato, watermelon | **`UNEXAMINED`** | 9 hits on cyclophosphamide/ifosfamide: **normal-tissue protection** (kidney, testis, gut, endocrine), one 1998 antimutagenicity paper and one review. **No tumour-response study found.** | not established (no PK retrieved tonight) |
| **EGCG / green tea** | brewed green tea, matcha | **PROTECT (cand., weak)** — *was `UNTOUCHED*` (n18/n20)*; **oral-agent exposure BLUNT carried unchanged** | **26710838** [mouse Ca755 mammary carcinoma · **NanoGTE-based composite** (not EGCG alone) **+ CP** · antitumour effect ↑; abstract-level]. Mixed normal-tissue signal: **19103281** [rat · GTE repeated · **CYP2B mRNA/activity ↑, CYP3A ↓**, CP teratogenicity ↑]; **22447743** [mouse · moderate GTE attenuated, **highest dose exacerbated** CP effects]. **10942245**: green tea alone inhibited NHL xenografts; CP at MTD did not prevent Namalwa — **not a combination**. Carried: human green-tea extract halved oral pazopanib exposure (43009441) — **see §6.3, quoted with both halves**. | plasma total EGCG ≈ **0.17 µM** (12376503, Cmax 77.9 ng/mL, carried) vs 30 µM (n20) → **≈176×** |
| **Curcumin** | turmeric (fat co-ingestion) | **BLUNT (carried, NOT re-graded) — CONFLICTED** | **12097302** [mouse human-breast xenograft · dietary curcumin + **CP** · **regression inhibited**, JNK/apoptosis ↓; in vitro incl. **mechlorethamine**]. **Opposite or null direct papers exist, not in the row:** **27895780** [REH ALL cells · curcumin + CP · potentiation]; **18718065** [HT/CTX lymphoma line · curcumin + CTX · synergy via FANCD2 monoubiquitination ↓]; **22826883** [MCF-7/MDA-MB-231 + mouse mammary tumours · "sensitized tumour cells to cyclophosphamide and paclitaxel" — **whether the in-vivo arm included CP is not stated `[VERIFY]`**]; **9487365** [mouse marrow · curcumin priming · CP clastogenicity **not inhibited** — fails U1]. | free curcumin **< 2 nM typical, 6.7–38 nM best formulation** (40487425, re-read) vs **1 µM** blunting concentration (12097302, re-read) → **≥500× typical, ~26–150× best** |
| **Apigenin** | parsley, celery leaves, chamomile | **CONFLICTED** — *was "not called" (n18)* | PROTECT (cand.): **31360305**, **35614109** [Jurkat/THP-1 · apigenin + etoposide or **CP** · mitochondrial apoptosis ↑; "protective to control haematopoietic stem cells"]. **Hazard-direction:** **21469013** [mouse CD1 · apigenin p.o. · **CP-induced micronuclei ↓** "possibly due to … inhibition of cyclophosphamide metabolic activation"; the same paper's Ames test **with S9 activation** saw no effect on CP mutagenicity]; **18206345** [normal cells · apigenin ↓ CP genotoxicity]. | cell 10–40 µM vs human 0.03–0.34 µM (v1-summary-v3, uncited `[VERIFY]`) → ≈30–1,300× |
| **Kaempferol** | capers, kale, leeks, dill | **`UNEXAMINED`** | 16 hits on cyclophosphamide/ifosfamide: normal-tissue protection (**42994596** ifosfamide nephrotoxicity, rat) or formulas/decoctions; **36615603** is **docking only** (Ewing, in silico). **No tumour-response study found.** | not established; no PK retrieved |
| **Genistein** | soy (tofu, tempeh, edamame, miso) | **CONFLICTED; hazard flag retained** — *was UNEXAMINED (n20)* | PROTECT (cand.): **14707277** [SCID xenograft DLCL · genistein → **CHOP** · log₁₀ kill 1.0 → 2.6]; **11911265**, **11293263**, **10836210** [mouse LLC / B16 · genistein + **CP** · additive-to-synergistic, **route-dependent**]. **HAZARD:** **15507846** [mouse 16/C mammary cancer · genistein alone **or with CP** · **tumour growth stimulated**]; 11293263 also reports **higher primary-tumour recurrence in genistein arms** (86% genistein vs 25% control; the model to which those percentages belong is inferred from the abstract's order — LL2 — `[VERIFY]`). | plasma isoflavones mostly conjugates, limited free aglycone (42922451, re-resolved); cell concentrations not in abstracts |
| **Fisetin** | strawberries (dominant), apple skin, persimmon | **PROTECT (cand.)** — *was UNEXAMINED (n20)* | **21069336** [mouse LLC · fisetin + **CPA** · TGI 92% vs 66% CPA alone]; **23380621** [mouse LLC · liposomal fisetin + CP · delay 7.2 vs 4.2 d]; **26755433** [TNBC cells · fisetin ↑ cytotoxicity of cisplatin, 5-FU and **4-HC**]. One laboratory for the two mouse papers. | IC50 **59 µM** (LLC, 21069336) vs unformulated 1,000 mg Cmax ≈ **0.035 µM** (36304817, carried from v6) → **≈1,700×** (my arithmetic) |
| **Luteolin** | thyme, green pepper, celery | **`UNEXAMINED`** | 11 hits: normal-tissue protection (ovary, cystitis, liver) and glioma papers without an alkylator combination. **No tumour-response study with an oxazaphosphorine found.** | STS lines need **100 µM** (43108890, re-read) vs human ≪1 µM (v6, uncited) → ≈300–3,300× |
| **Selenium** | Brazil nuts, sardines, eggs | **PROTECT (cand.) for organoselenium/nano/selenite; FOOD FORMS (selenomethionine, nut selenium) `UNEXAMINED`** — *was `UNTOUCHED*` (n18)* | **18006844** [B-lymphoma lines · **methylseleninic acid + 4-HC**, melphalan, others · cytotoxicity ↑ to 2.5-fold at EC5–10]; **27856111** [tumour cells · DMSE (synthetic) + CP · sensitisation via ROS/p53]; **19221751**, **27696310** [mouse EAC · DMSE or **nano-Se + CP** · regression ↑]; **24619073** [rat/nude-mouse xenografts · Se-methylselenocysteine with CP/cisplatin/oxaliplatin/irinotecan · antitumour ↑; **which agent drove the tumour effect is not stated `[VERIFY]`**]; **9892492/9570356/9713502** [melphalan-resistance prevented by **selenite i.p.**; "relatively little effect" s.c. or in drinking water]. **Sign for selenomethionine: no datum.** | synthetic/nano forms and i.p. routes ≠ nut selenium; plasma selenium is mostly protein-bound, not selenite; **the route/form mismatch is the larger one** |
| **Zinc** | oysters, beef, pumpkin seeds (phytate lowers plant zinc) | **BLUNT (cand.) — HAZARD; CONFLICTED with a class-proxy** — *was "not called" (n18)* | **7923149** [**nude mouse human bladder xenograft** · zinc salts pre-treatment ↑ tumour and normal MT · **antitumour activity of cisplatin, Adriamycin and MELPHALAN markedly reduced**]; **7093947** [CHO cells · 100 µM ZnCl₂ · **≥10-fold survival vs melphalan**; "slightly above human serum" concentrations gave **4.5-fold**; protection *unrelated to MT induction capacity*]; **7565913** [mouse marrow · zinc chloride → MT ↑ 3.5× · **CP**, melphalan, cisplatin, ADR micronuclei ↓ — normal tissue]; **7880833** [cell-free · metallothionein **covalently sequesters melphalan** at zinc-cluster cysteines]. Opposite: **27556862** [GBM cells + intracranial xenograft · zinc + **temozolomide** · cytotoxicity ↑ — weakest proxy]. **No zinc × CP/IFO tumour-response study found.** | 100 µM (CHO) vs human serum; the "4.5-fold at slightly above serum" claim is **abstract-level, hamster, 1982** `[VERIFY]`; in vivo zinc was **pharmacological s.c./i.p. salt**, not dietary |
| **Sulforaphane / isothiocyanates** | broccoli sprouts (myrosinase), raw broccoli, watercress | **BLUNT (cand.) — HAZARD; CONFLICTED with class-proxy** — *was BLUNT (cand.) · MECH (n18)* | **26454883** [mouse primary keratinocytes + PAM212 (transformed) · **sulforaphane → Nrf2 → Mrp1 efflux** · **IC50 of nitrogen mustard (mechlorethamine) 1.4 → 4.8 µM and 1 → 13 µM**; absent in Nrf2⁻/⁻]. Opposite/other: **26648123**, **34150184** [glioma · SFN/PEITC + **TMZ** · sensitisation via MGMT↓ — **chemistry does not transfer to N7 cross-links**]; **9008717** [mouse marrow · PEITC · CP clastogenicity not reduced — fails U1]; **27168399** [n=1 case, PEITC then R-CHOP]. **No SFN × CP/IFO tumour-response study found.** | plasma 0.7–3.7 µM **total metabolites** at extract-scale amounts (29691233, carried from n20); concentration in 26454883 **not in abstract** → **not computable** |

---

## 3. Food sources — standing role output (schema)

Serving language is the **culinary unit in which the food is eaten — descriptive, not a recommendation, carrying no
mg figure.** Composition figures are **not** reproduced (uncited in v3, unverified). Food-source facts are
**carried** from `sarcoma-vector-context` and `v6/food-sources.md` unless marked; I did not retrieve a
food-composition database tonight.

| Compound | Best food source | Realistic serving (culinary) | Preparation note | Bioactive form — and what the **studies** used |
|---|---|---|---|---|
| Quercetin | capers, raw red onion (outer layers), kale, apple skin | garnish / condiment amounts | onion glycosides absorbed better than aglycone supplements; cooking leaches into liquid | plate: **glycosides** → plasma: **glucuronides**; studies: aglycone, nanosuspension, or extract |
| Omega-3 EPA/DHA | mackerel, sardines, wild salmon, herring, oysters | oily-fish portions | minimal heat; ALA (flax/chia/walnut) → EPA only ~5–10%, not a substitute | EPA/DHA in phospholipids; **studies used 1.8–2.4 g/day supplement-scale oils** (19920822, 31192682 — cited as what each trial administered) |
| Berberine | **none realistic** (trace in barberry; botanical/supplement) | — | — | isoquinoline alkaloid; studies: 150 µg/mL in culture |
| Lycopene | cooked/processed tomato, watermelon | tomato paste/sauce amounts | heat and fat **raise** absorption (cis-isomers) | cis-/all-trans-lycopene |
| EGCG | brewed green tea, matcha | a cup of tea | hot-water steep; hepatic adverse events cluster in **concentrated bolus extracts, not brewed tea** (43027674, v6) | plate: EGCG; studies: extract tablets / nano-composites |
| Curcumin | turmeric root/powder | culinary spice amounts | fat-soluble; see `n18/bioavailability.md` for the Shoba 1998 caveat (n=10, single dose, control below LOD — not a universal multiplier) | curcuminoids; plasma: conjugates |
| Apigenin | parsley, celery leaves, chamomile | herb/leaf amounts | leaves > stalks (v3, uncited) | flavone glycosides → aglycone; studies: aglycone |
| Kaempferol | capers, kale, leeks, dill | greens | leaches into cooking water | glycosides |
| Genistein | soy foods (tofu, tempeh, edamame, miso) | standard soy-food portions | fermentation shifts glycoside → aglycone; **ERβ activity is a separate real mechanism** | genistin → genistein; plasma mostly conjugates |
| Fisetin | strawberries (dominant), mango, apple skin, persimmon | a serving of strawberries | stable to freeze/thaw (v3, uncited) | aglycone → geraldol; **studies used i.p. or liposomal fisetin** |
| Luteolin | thyme, green pepper, celery | herb amounts | — | glycosides → aglycone |
| Selenium | Brazil nuts, sardines, eggs | **small, variable — nut selenium content differs widely by origin `[VERIFY]`** | ⚠ **narrow window:** reference upper intake limits exist (IOM; **not re-fetched** `[VERIFY]`); "more is better" is unsupported — SELECT (**19066370**, re-read: selenium 200 µg/d as L-selenomethionine, plus vitamin E 400 IU/d) stopped for futility and possible harm; 2026 secondary analysis (**42581651**) | selenomethionine (nut); **studies above used selenite, methylseleninic acid, DMSE or nano-Se** |
| Zinc | oysters, beef, pumpkin seeds | oysters are an occasional food | ⚠ one serving of oysters can exceed the daily reference intake (v6, `[VERIFY]`); excess zinc displaces copper; phytate lowers plant-zinc uptake | Zn²⁺; **studies above used ZnCl₂/zinc salts by injection** |
| Sulforaphane | broccoli sprouts; raw broccoli; (PEITC: watercress) | garnish-to-small-salad portion | **needs myrosinase** — chop/chew and let stand **before** heat; raw 37% vs cooked 3.4% bioavailability (18950181, v6) | plate: glucoraphanin; studies: free SFN; plasma: thiol conjugates |

**Counter-examples carried on every entry (load-bearing, not boilerplate):** supplemental **β-carotene raised
lung-cancer incidence in smokers** (ATBC **8127329**, +18% [3–36], re-read; CARET **8602180**, RR 1.28
[1.04–1.57], re-read); vitamin E and selenium in SELECT (**19066370**); **selenium has a narrow window**.
**"Natural" is not "safe" — and tonight's zinc, genistein and sulforaphane rows show the same compound
examined in both directions.**

---

## 4. Per-entry: mechanism, tier, tumour-specific evidence, driver basis, chemo screen

**Common to every entry.** *Evidence in this tumour specifically:* **`None direct`** (no CIC-DUX4, Ewing or
index-phenotype experiment joins any of these compounds to an alkylator). *Driver applicability (checked on
what basis):* the mechanisms below act on **drug disposition and apoptosis machinery** (GSH/GST, Nrf2→MRP1,
metallothionein, CYP activation, NF-κB) that exist in every cell type, so they are **fusion-agnostic in
mechanism** and **contingent in direction on tumour state** — NRF2, GST, MT, ALDH, CYP2B6 — **none of which is
measured in the index phenotype.** *Pointer, not a measurement:* Sim 49 (CIC-DUX4 **primary tumours**, a
different entity from the index phenotype; unplanned observations "under no criterion") reads `NFE2L2` Δ
**−1.2171** (Cliff's δ −0.88) and `ALDH3A1` at the array floor in 14/14 — i.e. the Nrf2/ALDH routes have
**less obvious substrate on the CIC-DUX4 branch than in a generic cell**, **mRNA, not activity, and not the
index tumour.** `MT1X/MT1E/MT1G/MT1F/MT2A` are **absent from all seven `sims/*/*_per_gene.csv` files** — the
metallothionein route's deciding variable is unmeasured in this repository. **Tier labels below apply to the
alkylator-axis claim only.**

**Quercetin — `Preclinical-Animal`.** ROS/ERK1/2 suppression in TNBC cells enhanced AC antitumour activity
(34951067); microbiome-dependent T/NK/Treg shifts alongside CP in 4T1 (37895893); GST inhibition by flavonoids
is reviewed (22998389, "quercetin and catechins … may cause GST inhibition") — a route that would *raise*
mustard retention. **Sequence is a design fact in cells, not advice:** synergy with mafosfamide appeared only
when the drug preceded the flavonoid (39519817). *Screen:* CYP3A4/P-gp — rat oral etoposide AUC +43–53%, **oral
not IV** (19414395, carried); CYP2C9/2E1/P-gp clinically significant for a limited substrate set (42827146,
carried); **CYP1A/2B induction in rat liver (11673071, title-level)** — 2B is the CP activator; cell-free Topo II
class flag (checklist §6 — **flag and stop**). *Citation:* as given.

**Omega-3 — `Preclinical-Animal` (CP, MAC16) with `Clinical-Trial`-grade heterogeneity in humans.**
Membrane incorporation of peroxidisable EPA/DHA; a lipid-peroxidation/oxidative-stress route
(19920822's stated rationale). **Opposite datum:** 16:4(n-3) from fish oil neutralised chemotherapy in mice
(26181186) **agents unstated in the abstract** — the PIFA programme was built on platinum, not in the backbone
`[VERIFY]`. *Screen:* bleeding (high-dose fish oil, checklist §7) — not separately searched tonight.

**Berberine — `Preclinical-Cell`** (BCNU additive, 1990). AMPK/complex-I route per V1 context; **CYP3A4
inhibition and induction, CYP2D6/2C9, P-gp/OCT/MATE** per a 2026 interaction review (42653808, carried).
*Screen:* as cited; **oxazaphosphorine × berberine tumour-response: not found in the PubMed queries of §9.**

**Lycopene — `Dietary-Observational` (V1 claim); alkylator axis: no tier, no examination.** ERK claim is
prostate-derived (v6). **Normal-tissue antioxidant protection of CP injury (8 papers) is mechanistically
ambiguous for this lens** — a compound that scavenges CP-induced ROS in kidney could do the same in a tumour
whose kill is ROS-dependent — and is **not** credited either way.

**EGCG — `Preclinical-Animal` (weak).** The **one** composite-extract in-vivo CP result (26710838) is not
EGCG-specific. **Mechanistic route with both signs:** GTE *raised* hepatic CYP2B (the CP 4-hydroxylase) and lowered
CYP3A in rats, **increasing** CP teratogenicity (19103281) — an **exposure-raising**, not exposure-lowering,
direction for the activated metabolite — but at the highest mouse dose protection turned to exacerbation
(22447743). These are **developmental, normal-tissue** endpoints. *Screen:* **the human exposure-LOWERING
class (axis 9) is carried at §6.3.**

**Curcumin — `Preclinical-Animal` (carried; not re-graded).** ROS/JNK blockade (12097302). **What I add without
re-grading:** the row says *"no replication in either direction"*; four direct oxazaphosphorine-combination
papers pointing the other way (or null in marrow) were retrieved tonight (§2), all abstract-level, none in vivo
with certainty. **That is a caveat the row should carry, not a change of its call** (§6.2).

**Apigenin — `Preclinical-Cell`** (leukaemia); **`Preclinical-Animal`** for the micronucleus datum. GSH/ATP
depletion and mitochondrial apoptosis with CP (31360305, 35614109). **The mechanism direction of concern:** the
authors of 21469013 themselves propose **inhibition of CP metabolic activation** to explain the in-vivo
micronucleus drop; their S9 (activation-competent) Ames arm showed no effect on CP — so **activation inhibition
is the authors' hypothesis, not a finding**, and is in the project's prodrug-activation class (checklist axes 1–2).

**Kaempferol — `Mechanistic`.** No alkylator mechanism identified in what I read.

**Genistein — `Preclinical-Animal`.** NF-κB suppression (14707277); ER-dependent growth stimulation in a
hormone-dependent model (15507846: *"reasonable to exclude breast and, perhaps, other hormone-dependent cancers"*
— the authors). **Carried from n20 (not re-fetched):** >10 µM promotes MG-63 osteosarcoma cells `[VERIFY]`.
*Screen:* cell-free Topo II poison class flag — **flag and stop**.

**Fisetin — `Preclinical-Animal`.** Antiangiogenic/microtubule effect in endothelial cells; Aurora B inhibition in
TNBC (26755433). **Its cytotoxic synergy with 4-HC is the only food-flavonoid datum with the *activated*
metabolite in a tumour line** besides quercetin/mafosfamide.

**Luteolin — `Preclinical-Cell`** (STS lines, 100 µM, 43108890 — soft-tissue sarcoma, P2, not round-cell).
*Evidence in this tumour specifically:* `None direct`.

**Selenium — `Preclinical-Animal` (non-food forms).** Organoselenium and nano-Se raise ROS/p53-dependent apoptosis
with CP (27856111, 19221751, 27696310); MSA inhibits NF-κB (18006844). **Mechanistic cross-reference, direction
unknown:** ifosfamide was reported to **inhibit thioredoxin reductase** (a selenoprotein) in tumour (18028906,
mouse H22), so selenium status could in principle modulate the target — **no selenium × ifosfamide datum exists
and I do not call it.** **Ewing lines are selectively dependent on selenium-metabolism genes and GPX4 (42865994,
re-resolved)** — a separate persister-reservoir thread. **Tier for food forms: none — `UNEXAMINED`.**

**Zinc — `Preclinical-Animal`.** Metallothionein induction: MT is cysteine-rich and **covalently binds
melphalan at zinc-cluster cysteines** (7880833); zinc also raised GSH and GST activity (6639670). **But the
first zinc paper states the protection was "unrelated to metallothionein induction capacity"** (7093947) — the
mechanism is **unresolved**. *Screen:* this is a **new interaction class for the checklist** (§10, proposal B).

**Sulforaphane — `Preclinical-Cell`** for the mustard datum. Nrf2 → MRP1 (ABCC1) efflux of GSH-conjugated
electrophile; the effect is **Nrf2-dependent** (absent in Nrf2⁻/⁻ cells) (26454883). Nrf2/ALDH route is **carried
from n18**. *Screen:* ROS-axis — Nrf2 activator, class concern at pharmacological exposure; whole-food level not
established.

**Chemo-screening lines (published pharmacology, not applied to anyone; "none found" = in the PubMed pool of §9 only;
NOT searched: DrugBank, PubChem, FDA/EMA labels, NCCN, Natural Medicines):**
```
Quercetin    — CYP3A4/P-gp: rat oral ETO AUC +43-53% (19414395, carried) | CYP2B induction rat (11673071, title) | ROS: ERK/ROS route (34951067) | Other: GST inhibition (22998389); Topo II flag | Axis 9: not screened
Omega-3      — CYP/P-gp: not screened | ROS: peroxidisable lipid, oxidative-stress rationale | Other: 16:4(n-3) chemoresistance (26181186, agents unstated); bleeding not searched | Axis 9: not screened
Berberine    — CYP3A4 inhibit+induce, 2D6/2C9, P-gp/OCT/MATE (42653808, carried review) | Axis 9: not screened
Lycopene     — none found in PubMed pool (normal-tissue papers only) | Axis 9: not screened
EGCG         — CYP2B up / CYP3A down (rat, 19103281) | Axis 9: OATP1A2/2B1 - human oral pazopanib AUC GMR 0.53 (43009441) | transfer: SEE 6.3
Curcumin     — carried row; CP BLUNT in vivo (12097302) | opposite direct papers 27895780, 18718065, 22826883[VERIFY] | null marrow clastogenicity 9487365
Apigenin     — possible inhibition of CP activation (authors' hypothesis, 21469013); S9 arm null | Axis 9: not screened
Kaempferol   — none found (normal-tissue papers only)
Genistein    — Topo II poison class flag | ER-dependent growth stimulation (15507846) | Axis 9: not screened
Fisetin      — none found beyond efficacy papers | Axis 9: not screened
Luteolin     — none found (normal-tissue papers only)
Selenium     — TXNRD (selenoprotein) inhibited by IFO in tumour (18028906) - direction unknown | narrow window (SELECT 19066370)
Zinc         — MT induction: cisplatin/ADR/melphalan antitumour activity reduced in mouse xenograft (7923149) | MT sequesters melphalan (7880833) | CP marrow micronuclei reduced (7565913)
Sulforaphane — Nrf2->MRP1: nitrogen mustard IC50 up 3.4-13x in cells (26454883) | PEITC: CP clastogenicity not reduced (9008717)
```

---

## 5. Hazards, stated plainly

1. **Zinc (NEW — the audit's most consequential finding).** The only **tumour-bearing-animal** datum in this audit
   that joins a V1 compound to a **bifunctional mustard** in the BLUNT direction is zinc pre-treatment reducing
   melphalan's antitumour activity in a human-bladder xenograft (**7923149**), with a covalent-sequestration
   mechanism (**7880833**) and an in-cell protection claim at concentrations "only slightly in excess of" human
   serum (**7093947**, hamster, 1982). **Bounds, all of which cut against transfer:** abstract-level `[VERIFY]`;
   **1982–1995, no replication found** (and the abstract of the first paper says the protection was MT-independent);
   in vivo zinc was a **pharmacological injected salt**, not dietary; melphalan and cisplatin/ADR, **not CP/IFO**
   (CP appears only in the **normal-marrow** micronucleus paper, 7565913); the opposite sign appears with
   temozolomide (27556862); MT expression in this tumour is **unmeasured**. *Carried call:* **BLUNT (cand.) —
   HAZARD, confidence 0.40** that a zinc-induced MT/GSH route would reduce oxazaphosphorine kill in a tumour
   that expresses it; **≤ 0.10** that dietary zinc within reference intakes raises tumour MT enough to matter
   (judgement, **not computed**).
2. **Sulforaphane's mustard datum (UPGRADED from MECH to DIRECT-vitro).** 3.4–13× higher IC50 for
   mechlorethamine with sulforaphane in keratinocytes and a **transformed** line, Nrf2-dependent (26454883).
   Mechlorethamine is the parent nitrogen mustard of the oxazaphosphorine active metabolite. **Bounds:** one paper,
   mouse cells, abstract-level; concentrations unstated; TMZ-in-glioma papers point the other way through a
   mechanism (MGMT) that does not transfer. *Carried call:* **BLUNT (cand.), confidence 0.35**; dietary-exposure
   transfer **not computable**.
3. **Curcumin (carried).** Not re-graded; **the caveat in §6.2 travels with it.**
4. **Hazard flags, not BLUNT calls:** **genistein** (hormone-dependent growth stimulation ± CP; 15507846),
   **apigenin** (authors' hypothesis of CP-activation inhibition; 21469013), **omega-3** (16:4(n-3), agents unstated).

**Concentration mismatch is the standing bound on all of the above, and it is symmetrical:** the same 10–1000×
gap that argues against a PROTECT (cand.) call being reachable through food argues against a BLUNT (cand.) call
being reachable through food — except where the **route is not diet** (injected zinc; i.p. selenite; i.p. or
liposomal fisetin) in which case the entry says nothing about food at all.

---

## 6. Cross-lane flags for the V1 lead

### 6.1 Counter-example to V1's standing bound (flagged; not searched for)
**The bound "after six runs there is still NO human study of any V1 compound with ANY of the five backbone
agents" is not true at the resolution of "contains a backbone agent".** Human data that contain **cyclophosphamide**
(and, in the same regimens, doxorubicin): **19920822** (DHA + FEC, n=25, single-arm phase II — *already cited in
`n18/bioavailability.md`*), **30912414** (omega-3 vs placebo with **neoadjuvant CAF**, n=48 RCT — ⚠ **its abstract
repeats a sentence, gives a 3.2-point Ki-67 difference on a scale near 40, and reports survival "in weeks"; I read
it as an unreliable source and do not weight it**), **31192682** (omega-3 2.4 g/day with AC → paclitaxel, n=53 RCT,
**toxicity** primary; no efficacy finding), **10206290** (adipose DHA vs response to mitoxantrone/vindesine/**CP**/5-FU,
n=56, observational), **24085546** (plasma n-3 vs response on **CHOP** in NHL, n=47, observational), and two
**case reports** (quercetin + oral metronomic CP, 26844468; PEITC then R-CHOP, 27168399). **What survives of the
bound:** none is in **sarcoma**, none is **VDC/IE**, and **none isolates a backbone agent's contrast** — so the
defensible wording is *"no human study of any V1 compound with VDC/IE or in a round-cell sarcoma, and none that
isolates an individual backbone-agent interaction."* **I did not search for these; they surfaced in the omega-3
query and I report them.** The Supplement specialist's live test of the bound is unaffected.

### 6.2 `L-V1-CURCUMIN-ALKYLATOR-BLUNT` — a caveat, not a re-grade
The row states the 2002 result has *"no replication in either direction, established this session."* **Tonight's
searches retrieved four direct curcumin-with-oxazaphosphorine papers pointing the other way or null:** 27895780,
18718065, 22826883 (in-vivo arm unclear `[VERIFY]`), 9487365 (null, **normal marrow**, fails U1). All are
abstract-level and none in a tumour in vivo with certainty, so **the row's call (BLUNT, 0.70 real / 0.25 transfer)
need not move — but its "no replication in either direction" clause is, at minimum, overstated and should carry
these four identifiers.** I do not edit the register.

### 6.3 `L-V1-POLYPHENOL-EXPOSURE-DROP` — cited, both halves together, not worked
**0.90** that an exposure-lowering class is real — seven human PK studies, a review reporting **72% of analyses with
decreased exposure**; anchor **PMID 43009441** [human · healthy volunteers · oral, single-dose pazopanib 200 mg ±
833 mg green tea extract · AUC₀₋t GMR **0.53** (90% CI 0.41–0.68), Cmax 0.44, t½ 1.12; 15 enrolled / 14 completed;
**re-read this session**] **against ~0.10 or below** that it transfers to this phenotype's VDC/IE backbone (an
input-side mechanism cannot lower the exposure of an injected drug; **oral etoposide in relapsed Ewing sarcoma,
PMID 39713774, 33 patients, re-read, keeps one cell open**). **The gap between those two numbers is the finding.**
The Supplement specialist works the transporter mechanism; **I add only that the EGCG row in §2 is
the audit's one human-demonstrated BLUNT arm and that it sits on an oral agent, not on the alkylator limb.**

### 6.4 Other flags
- **Selenium:** `UNEXAMINED` for **food forms** on this axis, and Ewing lines are selenium-metabolism/GPX4-dependent
  (42865994) — a persister-reservoir question for V2, handed over, not pursued.
- **Tool note, not mine to fix:** `sims/62-…` and `sims/64-…` directories already exist on disk in this worktree;
  I did not create, read beyond `ls`, or modify them.

---

## 7. Identifiers — RE-FETCHED this session vs CARRIED

**RE-FETCHED live this session (pubmed_fetch.py → NCBI E-utilities, 2027-01-02; PMID, title and abstract read):**
the ~65 records in the §2/§4 audit (including 39519817, 37895893, 34951067, 31360305, 26844468, 22998389, 35614109,
33678115, 15523890, 10206290, 30912414, 24085546, 2122945, 10942245, 26710838, 19103281, 22447743, 27895780,
22826883, 18718065, 9487365, 14707277, 11911265, 11293263, 10836210, 15507846, 21069336, 23380621, 26755433,
27856111, 18006844, 18028906, 9892492, 9570356, 9713502, 19221751, 27696310, 24619073, 21469013, 18206345, 27168399,
9008717, 26454883, 7880833, 7093947, 6639670, 2320583, 1458473, 2267627, 7565913, 8402657, 7923149, 7896039,
27556862, 31192682) **and, from the brief/prior nights, re-resolved and re-read:** **43009441, 12097302, 26055805,
19920822, 26181186, 8127329, 8602180, 19066370, 39713774, 40487425**, plus **43108890, 42865994, 42581651** (abstract
read). **Title-level only (resolved, abstract not read for the claim):** 11673071, 42994596, 36615603, 42922451,
36304817, 42653808, 12376503, 29691233, 11361045.

**CARRIED, NOT re-fetched:** every **number** attached to an identifier marked "carried" in §2/§4 — EGCG plasma
77.9 ng/mL (12376503), SFN 0.7–3.7 µM (29691233), fisetin 0.035 µM (36304817), berberine 0.68% (42653808),
quercetin free-aglycone absence (11361045), rat quercetin–etoposide AUC (19414395), the limited-substrate review
(42827146), vitamin-D/OATP1A2 Ki 21.6 µM (29480324 — not used tonight beyond cited context), the 18950181 and
43027674 food-prep findings (v6), the human apigenin/luteolin 0.03–0.34 µM (v1-summary-v3, **uncited**). **Carried
from the brief without re-fetch:** the row ids `L-V1-*` and their confidence figures (0.90 / ~0.10 / 0.85 / 0.20) —
quoted as the register states them; **I read the rows, not the underlying figures' derivation**. **Regulatory/trial
status was not relied on tonight**; none of the entries depends on an approval or registry state.

---

## 8. Forward Hypotheses (each with a MAGNITUDE and a CONFOUNDER, ADR-0040)

### `[Forward Hypothesis] FH-23.1 — the flavonoid PROTECT (cand.) signals are assay-format artefacts that vanish at food-achievable concentration`
**Statement.** The quercetin, fisetin and apigenin oxazaphosphorine-sensitisation results (§2) reflect
supra-physiological concentration and/or redox-readout artefact; in **round-cell** lines, with **activated**
cyclophosphamide, **no combination-index shift survives at ≤ 1 µM free-equivalent.** **Mechanistic basis.**
Flavonoids reduce tetrazolium/resazurin dyes directly (`[no direct citation; general assay knowledge — not
looked up tonight]`), most synergy papers report CI at 10–100 µM, and human free aglycone is ≈0–0.1 µM.
**Design.** **4-HC or mafosfamide** × each flavonoid, matrix 0.1–50 µM, in round-cell lines **reported
individually** (ADR-0029/0033 — 24 Ewing + 3 CIC-DUX4 pooled is an Ewing/P1 claim), readout **colony formation
and ATP/annexin**, **never a redox dye alone**; the drug-first/flavonoid-first order (39519817) as a factor.
**Falsifier (stated before any run).** *Magnitude:* **a Chou–Talalay CI ≤ 0.8 at ≤ 1 µM flavonoid in ≥ 2 of 3
round-cell lines** ⇒ the hypothesis is false and a low-concentration PROTECT (cand.) stands. *Confounder:* if
the readout is redox-based, or the compound autofluoresces in the channel used, **the result is "not closed",
not "established"** either way. Tier `Theoretical`. **Why untested:** no published combination uses a
round-cell line with an activated oxazaphosphorine at food-achievable flavonoid levels. ⚠ *A hypothesis about a
cell plate; carries no dose and says nothing about anyone's intake.*

### `[Forward Hypothesis] FH-23.2 — zinc protection of an alkylator response is metallothionein-dependent and therefore tumour-specific, not a property of zinc`
**Statement.** Zinc's blunting of a mustard (7923149; 7093947) requires tumour MT (or GSH/GST) induction; **in an
MT-low round-cell line, zinc pre-loading within ≤ 2× the physiological range does not shift 4-HC IC50.**
**Basis.** MT sequesters melphalan covalently (7880833); zinc raised GSH/GST (6639670); **but 7093947 reported
protection unrelated to MT induction capacity** — the two routes are separable. **Design.** Round-cell lines
stratified by measured `MT1X/MT1E/MT2A` (**absent from every `sims/*/*_per_gene.csv` — measure them; a
DepMap/GDSC expression-vs-4-HC/mafosfamide correlation would be the in-silico first step and must declare
estimator, threshold and floor before the run, ADR-0030**), ± MT siRNA, ± propargylglycine (the cystathionase
inhibitor used in 7923149), **± a growth-rate control**. **Falsifier.** *Magnitude:* **a ≥ 1.5-fold 4-HC IC50
rise with zinc in MT-knockdown or MT-low lines** ⇒ the protection is **MT-independent**, this entry stays BLUNT
(cand.) but the tumour-specificity claim is dead. *Confounder:* **zinc slows proliferation, and cells held out
of S-phase are less killed by an alkylator regardless of MT (the phenotype lens's own G1-hold hazard)** — an IC50
rise without a matched growth-rate/EdU control is **"not closed"**, never "established". Tier `Mechanistic`.
**Why untested:** the zinc–alkylator literature is 1982–1995 and pre-dates round-cell panels. ⚠ *Phenotype-level;
no intake statement.*

### `[Forward Hypothesis] FH-23.3 — METHOD: the four `UNEXAMINED` compounds are search-recall artefacts`
**Statement.** A second reader running the same 14×3 query grid **plus full-text and non-PubMed sources** retrieves
a tumour-response examination for **≥ 1 of berberine / lycopene / kaempferol / luteolin** with an oxazaphosphorine.
**Basis.** My triage used **title-keyword filtering** and a 100-record cap; a recall check on protection-titled
records with tumour-efficacy abstracts recovered **~10 further relevant papers** (selenium ×4, apigenin ×2, zinc
×1, …) that the title filter had dropped (selenium ×4, apigenin ×2, zinc ×1 — seven in all) — so recall is imperfect. **Design.** Blind re-run by a lane that has not
seen this file; abstract-level classification against §1 U1–U4. **Falsifier.** *Magnitude:* **recall of my
"examined" set < 0.85**, or **any new tumour-response oxazaphosphorine paper for the four** ⇒ those compounds leave
`UNEXAMINED`. *Confounder:* both readers share PubMed's index and tiab-only matching, so **a clean second pass
proves only that the same blind spot is shared** — its verdict is **"not closed"**, never "established absent".
Tier `Theoretical` (method). **Why untested:** no lane audits another's search recall.

---

## 9. What I Could Not Establish

1. **Every "examined" call is abstract-level.** Full text was read for none; **concentrations are missing from the
   abstracts of 37895893, 39519817, 31360305, 26454883, 15523890, 26710838, 7923149** → `[VERIFY]` and no fold-mismatch
   is stated for them. **U3 (power) could not be assessed for any candidate null**, so a full-text reader could still
   rescue an `UNTOUCHED` — 0 is a finding about abstracts.
2. **Recall is imperfect and I have a measured estimate of it (FH-23.3).** The triage was title-regex-based with a
   100-record cap per query (zinc-B and zinc-C returned exactly 100 and curcumin-B 99, so those three were probably
   truncated — and the zinc sets are dominated by "zinc finger" noise). **Four `UNEXAMINED` states are claims about PubMed title/abstract searches and nothing else.**
3. **Sources NOT searched** (ADR-0026): Embase, Scopus, Web of Science, Cochrane CENTRAL, ClinicalTrials.gov,
   bioRxiv/medRxiv, ChEMBL/BindingDB, DrugBank/PubChem/FDA-EMA labels, Natural Medicines, Chinese-language journals
   beyond what PubMed indexes, and **all full texts.** Synonyms searched: cyclophosphamide, ifosfamide,
   mafosfamide, 4-hydroperoxycyclophosphamide, oxazaphosphorine, Cytoxan, Endoxan, CTX, CPA, phosphoramide mustard,
   4-HC, Holoxan; **not searched:** other brand or laboratory-code names and further misspellings of ifosfamide.
4. **Publication bias.** Combination-index synergy is the publishable result; **the silence of nulls is expected**
   and the PROTECT (cand.) column is therefore **biased upward and not evidence of reachability.**
5. **Most direction-bearing evidence is a non-sarcoma mouse or cell-line result** (TNBC, Lewis lung, EAC, bladder,
   leukaemia, glioma). **Directness is P4 for every row.** The round-cell-family reference point — resveratrol
   blunting etoposide/vincristine in three Ewing lines (26055805) — is **not a V1-14 compound and was not re-graded.**
6. **Tumour NRF2 / ALDH / MT / GST / CYP2B6 state is unmeasured**, so no entry's **direction** can be transferred to
   the index phenotype. Sim 49's `NFE2L2`/`ALDH3A1` reads are a CIC-DUX4-**tissue** pointer, **mRNA**, exploratory.
7. **Red-team pass (one, Part D).** *Load-bearing assumption:* that a **PubMed-indexed combination experiment
   constitutes "examination"** — if full-text methods show activation-incompetent assays (parent CP in culture) for
   several of the "examined" papers, **the PROTECT (cand.) column shrinks toward `UNEXAMINED`** and the count moves
   back toward the V3-shaped answer. *Disconfirmation searched:* I searched **for nulls and for BLUNT data with the
   same effort as for synergy** (the protection-title recall check, the apigenin/zinc/sulforaphane/genistein
   hazards) and found hazards in **six** of fourteen — so the honest posture is "direction is compound-, context-
   and route-specific, and not predictable from the class". *Alternative outside V1:* the Nrf2/MT/GSH/GST
   determinants of alkylator response belong to **V2 (ROS/antioxidant) and host-biology**, handed over. *Flip
   test:* if the exposure assumption is wrong (food reaches µM in tumour), the **BLUNT calls (zinc,
   sulforaphane) strengthen and the PROTECT calls strengthen equally** — the audit is **assumption-contingent
   on exposure**. *Steer audit:* the brief asked for an audit that could return an empty result; I **tested**
   that — the result is not empty (0 UNTOUCHED, 4 UNEXAMINED) and is **the reverse of the anticipated failure**
   in its principal direction, which I report rather than suppress.
8. **The ATBC/CARET figures above are carried as supplement-level harms in smokers/asbestos-exposed men;** they are
   not about whole foods and not about this phenotype.
9. **No dosing or intake guidance is given or implied.** Trial amounts (DHA 1.8 g/day, omega-3 2.4 g/day, SELECT
   200 µg/d) appear in prose only as what each study administered.

---

## 10. Searches, grounding, and navigation tool

**PubMed, live 2027-01-02, via `scripts/pubmed_fetch.py` (E-utilities).** For each of the 14 compounds (synonym
sets in the script, `[tiab]`): **(A)** compound AND {cyclophosphamide, ifosfamide, mafosfamide,
4-hydroperoxycyclophosphamide, ifosphamide, oxazaphosphorine}; **(B)** compound AND {melphalan, chlorambucil,
mechlorethamine, nitrogen mustard, temozolomide, busulfan, carmustine, BCNU, dacarbazine, thiotepa, "alkylating
agent/drug"}; **(C)** compound AND {Cytoxan, Endoxan, CTX, CPA, phosphoramide mustard, 4-HC, Holoxan,
chloroacetaldehyde, acrolein}; plus targeted: zinc × metallothionein × alkylator; zinc × supplementation ×
CP/IFO × cancer; kaempferol/luteolin/lycopene × chemosensitisation × alkylator. **Hit counts (A/B/C):** quercetin
88/64/49 · omega-3 49/24/61 · berberine 15/12/17 · lycopene 9/2/12 · EGCG 27/25/33 · curcumin 55/99/49 · apigenin
16/13/7 · kaempferol 16/6/15 · genistein 30/28/43 · fisetin 5/4/2 · luteolin 11/13/8 · selenium 67/70/41 · zinc
63/100/100 · sulforaphane 23/50/64. **All exit codes 0.** Triage by title keyword, then abstract reading of the
candidates, then a recall check on protection-titled records (§9.2).

**Grounding.** `scripts/openmed_ner.py --team v1-food --text-file <entities> --format tsv` → **exit 0 (ran).**
**Entity list was comma-separated on one line** (the known merged-span defect is for newline/space-separated
lists). **27 of 28 entities recognised as `CHEM`** (confidence 0.907–0.945; lowest "glutathione" 0.907), **every
span aligned one-to-one with one entity — no merged or fragmented span observed**, so I record grounding as
**CLEAN for the chemical entities**. **Not returned: "metallothionein"** (a protein) — the team is configured
with a chemical-detection model only, so its absence is **a coverage property of the model, not a finding.** Grounding is
name recognition only — **not fact-checking, not tiering.** Raw TSV in `/tmp` (scratch, not committed).

**`scripts/research_models.py` was NOT used tonight;** no score, ranking or entailment figure appears in this file.
Every inclusion decision was made by a human-style read of the abstract.

**Pre-output check (`sarcoma-pre-output-check`) run before writing:** A1 citations — every PMID above was returned
by E-utilities this session or is marked *carried*; A2 concentration — stated with species/assay where the abstract
gives it, `[VERIFY]` where not; A3 cancer-class generalisation — every row is `None direct`, P4; A5 dose invention —
none (trial amounts are in prose as what a study gave); A6 "natural = safe" — ATBC/CARET/SELECT/selenium carried and
hazards reported on six compounds; A7 chemo interactions — screened per §4; A9 perishable status — none relied on.
B1–B9 — summary, confidence, per-entry tier, mechanism, "None direct", "Could Not Establish", Forward Hypotheses
(three), atypical-case note (§4: fusion-agnostic in mechanism, state-contingent in direction), axes (tier /
confidence / feasibility kept separate; no feasibility band claimed — nothing here is a clinical-track entry).
Part D red-team — §9.7.

---

## 11. PROPOSED rows — ready to paste (I have NOT edited either register; the V1 lead applies them)

### 11.1 `simulation-output/findings-ranking.md` — "The axis as it stands" table (3 columns: Lead / finding | Call | Basis)

```
| **`L-V1-DIETARY-ALKYLATOR-COVERAGE`** (NEW, night 23) | **AUDIT RESULT — V1's dietary track: `UNTOUCHED` 0/14 · `UNSUPPORTED` 0/14 · `UNEXAMINED` 4/14 (berberine, lycopene, kaempferol, luteolin) · examined-with-a-direction 10/14** | **0.80** that ≥8 of the 10 "examined" assignments survive a full-text read; **0.60** that the 4 `UNEXAMINED` survive Embase/Scopus/full-text search. `Preclinical-Animal` / `Preclinical-Cell`; P4 throughout; every row `None direct`. ⚠ **V1's earlier `UNTOUCHED*` (EGCG, selenium, omega-3, vitamin D, berberine) was a SEARCH-COVERAGE STATE, the defect V3 found in itself night 22 — but it ran the opposite way: nine compounds HAD direct alkylator-combination papers V1 had not retrieved.** Nobody in this lane had looked; the literature had. ⚠ **Admission test for `UNTOUCHED` (four separate legs — endpoint, agent competence [CP is a prodrug], power, exposure): 0 of 14 pass.** ⚠ **Abstract-level; publication-biased toward synergy; a finding about V1's search depth, NOT an improvement in any compound's standing.** Not an assessment of anyone's intake (`SCOPE.md`) |
| **`L-V1-ZINC-MT-ALKYLATOR-BLUNT`** (NEW) | **BLUNT (cand.) — HAZARD.** Zinc pre-treatment reduced melphalan, cisplatin and Adriamycin antitumour activity in a human-bladder xenograft (PMID **7923149**); MT covalently sequesters melphalan (**7880833**); ≥10-fold CHO survival vs melphalan, 4.5-fold at concentrations "slightly above human serum" (**7093947**, MT-independent per its own abstract) | **0.40** that a zinc-induced MT/GSH route reduces oxazaphosphorine kill in a tumour that expresses it; **≤ 0.10** (judgement, not computed) that dietary zinc does. `Preclinical-Animal`. ⚠ **1982–1995, abstract-level, no replication found; in vivo zinc was an injected salt; CP appears only in a NORMAL-marrow micronucleus paper (7565913); the opposite sign appears with temozolomide (27556862); tumour MT is unmeasured — `MT1X/MT1E/MT2A` are in none of the seven per-gene CSVs.** Phenotype-level only (`SCOPE.md`) |
| **`L-V1-SULFORAPHANE-MUSTARD-BLUNT`** (NEW; upgrades night 18's MECH-only BLUNT) | **BLUNT (cand.), now DIRECT-vitro on a nitrogen mustard:** sulforaphane → Nrf2 → MRP1 raised the mechlorethamine IC50 3.4–13× in mouse keratinocytes and a transformed line, absent in Nrf2⁻/⁻ (PMID **26454883**) | **0.35** real (one paper, mouse cells, abstract-level, concentrations unstated); dietary-exposure transfer **not computable**. `Preclinical-Cell`. ⚠ TMZ-in-glioma sensitisation papers point the other way through MGMT, which does not transfer to N7 cross-links. ⚠ Sim 49 pointer: CIC-DUX4 tissue reads `NFE2L2` Δ −1.2171 and `ALDH3A1` at floor — **mRNA, exploratory, not the index tumour** |
```

### 11.2 `simulation-output/leads-register.md` (8 columns: id | claim | night | confidence | tier | new? | bounded-if | status)

```
| **`L-V1-DIETARY-ALKYLATOR-COVERAGE`** | The dietary track's alkylator-axis states were LABELLED, not examined: `UNTOUCHED` is 0/14, `UNEXAMINED` is 4/14, and ten compounds have direct oxazaphosphorine/mustard experiments V1 had not retrieved | **23** (2027-01-02) | **0.80** (10-of-14 assignments) / **0.60** (the four `UNEXAMINED`) | `Preclinical-Animal` / `Preclinical-Cell` | **YES — data** (relabels ten compounds) | **Falls if** a blind re-run recovers < 0.85 of the "examined" set or finds a tumour-response oxazaphosphorine paper for berberine/lycopene/kaempferol/luteolin (FH-23.3); **"not closed" if** the same PubMed-tiab blind spot is shared | **`EXPLORING`, night 1.** ⚠ **The defect is V3's (coverage recorded as state) in the opposite direction.** ⚠ **Not an improvement in any compound's standing; publication-biased toward synergy.** Not an instruction about anyone's intake (`SCOPE.md`) |
| **`L-V1-ZINC-MT-ALKYLATOR-BLUNT`** | Zinc pre-treatment reduced melphalan/cisplatin/Adriamycin antitumour activity in a human-bladder xenograft; MT sequesters melphalan covalently | **23** | **0.40** / **≤ 0.10** at dietary exposure | `Preclinical-Animal` | **YES — data** (no prior V1 row; zinc was "not called") | **Bounded if** protection is MT-independent at ≥1.5-fold in MT-low lines (FH-23.2), or if it vanishes with a growth-rate control | **`EXPLORING`, night 1.** 1982–1995, no replication found; in vivo route = injected salt; tumour MT unmeasured |
| **`L-V1-CURCUMIN-ALKYLATOR-BLUNT`** — **AMENDMENT TO THE EXISTING ROW, not a re-grade** | Replace the clause *"no replication in either direction"* with: *"four direct oxazaphosphorine-combination papers retrieved 2027-01-02 point the other way or are null — 27895780 (ALL cells, potentiation), 18718065 (lymphoma line, synergy), 22826883 (in-vivo arm unclear, [VERIFY]), 9487365 (null, NORMAL marrow clastogenicity) — all abstract-level; the BLUNT call and 0.70/0.25 figures are unchanged."* | 23 | unchanged | unchanged | — | — | caveat only |
| **`L-V1-STANDING-BOUND-HUMAN-NULL`** — **WORDING PROPOSAL** | Restate the V1 standing bound as *"no human study of any V1 compound with VDC/IE or in a round-cell sarcoma, and none that isolates an individual backbone-agent interaction"* — omega-3 has human data with CP-containing regimens (19920822, 30912414 [unreliable abstract], 31192682, 10206290, 24085546) and two case reports (26844468, 27168399) | 23 | 0.85 that the literal wording is false; the narrower wording stands | `Clinical-Trial` (heterogeneous) | YES — direction | — | proposal; the Supplement specialist's live test is unaffected |
```

### 11.3 PROPOSED checklist amendment — destination **`skill-mandates/sarcoma-chemo-interactions.md`** (NOT under `.claude/`; not applied by me)

Add as **axis 10** and one rule to the "Output Format" section:

> **10. ⚠ Metal–thiol / electrophile-sequestration axis (added 2027-01-02, night 23).** Screen every candidate
> for induction of **metallothionein, glutathione or GST** — zinc pre-treatment reduced melphalan, cisplatin and
> Adriamycin antitumour activity in a human-bladder xenograft (PMID 7923149) and metallothionein covalently
> sequesters melphalan (PMID 7880833); sulforaphane-driven Nrf2→MRP1 efflux raised the nitrogen-mustard IC50
> 3.4–13× in cells (PMID 26454883). These are **disposition** routes invisible to a CYP/P-gp screen **and** to
> the exposure-lowering axis 9. **Bound that travels with it:** cell/xenograft data with injected salts or
> supra-physiological concentrations; tumour MT/NRF2 state unmeasured; the opposite sign appears with
> temozolomide (PMID 27556862).
>
> **Rule for any "no effect" result on cyclophosphamide or ifosfamide:** a null is admissible only if (i) the
> endpoint is **tumour response**, (ii) the agent is **activation-competent** (4-HC, mafosfamide, or in vivo) —
> **parent cyclophosphamide in a hepatocyte-free culture cannot produce a null, it is a prodrug**, (iii) the
> source reports a **power statement or margin**, and (iv) the compound was tested within **10×** of
> food-achievable free exposure. Otherwise write `UNEXAMINED`, not `UNTOUCHED`.

---

*Research simulation / hypothesis generation only — not medical advice, not a diagnosis, and not a testing or
treatment recommendation. Nothing in this file applies to any individual's regimen or intake. A question about a
regimen someone is actually taking belongs with their treating oncologist and hospital pharmacist — documented
interactions with vincristine, doxorubicin, cyclophosphamide, ifosfamide and etoposide are cited here as literature
only. **Revisit when:** a full-text read activates or voids the §2 "examined" set (especially 33678115's cyclophosphamide
form and 22826883's in-vivo arm); a round-cell or CIC-DUX4 line is tested with an activated oxazaphosphorine against
zinc, sulforaphane, quercetin or fisetin at food-achievable concentration (FH-23.1/23.2); or metallothionein, NRF2
and ALDH3A1 are measured in the index tumour.*
