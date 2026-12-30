# V3 — PROTAC / ASO Specialist (Clinical / Experimental Track) — night 20 (2026-12-30, second run of the day)

**Clinical / Experimental — not naturally achievable; for awareness only.**

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT a testing or treatment
> recommendation.** `SCOPE.md` is normative: the unit of analysis is a **disease phenotype, not a person**. Nothing here
> assesses any individual's regimen, gives a dose, or tells anyone to start, stop, delay, substitute, sequence or time
> any therapy. **A registered trial is a REGISTRY FACT, never an access route for anyone — eligibility is determined by
> that trial's investigators and by no one else.**

**Role:** PROTAC / ASO Specialist, V3 (Hot Patching). **Extends, does not regenerate,** `v3-summary-v7.md` §5 and §9.1 and
`v7/clinical-experimental.md` (night 17). **No existing artifact was edited.** Era B. Driver **unresolved**: D1 cryptic
CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, 90% CIs overlapping (Sim 13). D1 is not reported as leading; "not CIC-DUX4"
is not written anywhere.

Access date / time stamp for every registry read in this file: **2026-12-30, ~05:30–06:00 UTC** (each table row carries
its own `read_utc`). Perishable from **2026-12-31**.

---

## 0. Plan (written first, appended to as work proceeded)

1. **Task 1** — re-read the perishable spine live (`curl clinicaltrials.gov/api/v2/studies/<NCT>`; no MCP connector, no
   `search_by_eligibility`): TT125-802, inobrodib ×2, `NCT05252416`; then a registry sweep for BET-degrader / CDK-axis
   degrader / solid-tumour ASO registrations. Eligibility text is read only to say which disease a trial enrols.
2. **Task 2** — what is new since night 17, PMIDs fetched this session with `scripts/pubmed_fetch.py`.
3. **Task 3** — degrader / ASO / combination registrations bearing on WEE1 / PKMYT1 / ATR / CHK1 (not duplicating the
   Synthetic-Lethality specialist's WEE1 literature or the clinical status of the checkpoint-kinase inhibitors themselves).
4. Alkylator lens (BLUNT / PROTECT / UNTOUCHED / UNEXAMINED / UNSUPPORTED) on every lead advanced; two or more
   `[Forward Hypothesis]` entries; "What I could not establish"; proposed register rows (in this file only).

*(Sections below are appended as each step completes.)*

---

## 1. Summary, confidence, and the headline (written after the reads)

**Summary.** Covers: a live re-read (2026-12-30, 05:29–05:35 UTC, `clinicaltrials.gov/api/v2`, no MCP connector) of the p300/CBP spine, `NCT05252416`, and the degrader / oligonucleotide / checkpoint-kinase registrations bearing on the WEE1 axis; what is new in PubMed this session; a BLUNT / PROTECT / UNTOUCHED / UNEXAMINED call per lead. Excludes: any construct not in a paper or a registered trial; the WEE1/PKMYT1/ATR/CHK1 *literature and clinical status of the inhibitors themselves* (Synthetic-Lethality specialist); any DepMap/GDSC computation (Sim 52 is the lead's); anything about an individual's care.

**Confidence: medium.** Registry reads are first-hand and dated (high confidence in the status lines). Every biology claim is abstract-level (full text read for none) and mostly from other tumour types; the driver is unresolved (D1 **0.311** ≈ D4 **0.306**, 90% CIs overlapping — neither leads; "not CIC-DUX4" is not written anywhere).

**Headline — six things, ordered by how much they change the file n17 left:**

1. **Night 17's "F4 for the p300/CBP arm" is half right.** *"Not F2"* **stands** (no sarcoma condition on any registered p300/CBP study — **7 of 7** read). *"F4"* **as a blanket label does not fit the layer's own definition** (F4 = programme halted/withdrawn; this class is live: inobrodib RECRUITING in myeloma incl. a Phase 3; pocenbrodib RECRUITING). And the sentence *"no open p300/CBP trial in any solid tumour"* (`v3-summary-v7.md` §5.1; register `L-V3-P300-FEASIBILITY-CLOSED`) is **not supported by tonight's read**: `NCT06785636` (pocenbrodib, mCRPC) is **RECRUITING** and its registry keywords carry "p300-CBP Transcription Factors". The specialist file `v7/clinical-experimental.md` already said F3 for these rows; the lead summary compressed it to F4. **Sarcoma-specific substance unchanged: no registered p300/CBP route for any sarcoma condition; R0-for-sarcoma, no negative biology implied.** Detail §3.
2. **Registry change since n17 on the spine:** `NCT04068597` (inobrodib, haematological) `lastUpdateSubmitDate` moved **2026-06-19 → 2026-12-23**, still haematological only, still RECRUITING. TT125-802 `NCT06403436` and `NCT03568656` **unchanged**.
3. **The first registered CDK-axis *degraders* are now readable, and they are CDK2.** `NCT06586957` (NKT3964) is titled in the registry as a "Novel Oral **CDK2 Degrader**" (n17 left its target `[VERIFY]`); `NCT07029399` (NKT5097, "**CDK2/CDK4 dual degrader**") is new to this lane. Both are **CCNE1-amplification-selected solid-tumour phase 1s with no sarcoma condition** — and the CIC::DUX4 literature links the fusion to *CCNE1* **up-regulation**, not amplification (§4). This is the one place a degrader registration touches tonight's WEE1 axis.
4. **No BET degrader, no p300/CBP degrader, no EZH2/PRC2 degrader, no WEE1/PKMYT1/ATR/CHK1 degrader, and no CIC-DUX4 oligonucleotide is registered** (searches named in §2.4 / §5). In the **240-trial union** of registered WEE1 / PKMYT1 / ATR / CHK1 studies, **none** co-registers a degrader or an oligonucleotide; the only BET-class pairing is an *inhibitor* (ZEN-3694 + tuvusertib, `NCT05950464`, gynaecological).
5. **New in PubMed (indexed after n17's highest PMID):** **PMID 43246215** — UBE3A (an E3 ubiquitin ligase) is a CIC::DUX4-associated coactivator essential for CDS cell proliferation and migration (§6). Also not previously cited anywhere in `simulation-output/`: **PMID 42900185** (selective EP300 degrader in osteosarcoma) and the CDK2-degrader chemistry papers (§6).
6. **Correction to a statement the lane has repeated:** *"BTX-A51 `NCT06414434` is the ONLY registered trial that names CIC-rearranged sarcoma as an eligible target"* (`v3-summary-v7.md` §9.1 row 8) is **false** — `NCT05275426` (LY2880070, a **CHK1** inhibitor, + gemcitabine; **COMPLETED**, results posted) has a pilot cohort whose eligibility text lists *"CIC-rearranged sarcoma"*; and `NCT06820957`, `NCT02389244` carry CIC-rearranged sarcoma as a registered **condition** (both in n17's own table). That checkpoint-kinase trial is in the Synthetic-Lethality specialist's lane: flagged, not mined (§5.3). **Method lesson:** a ClinicalTrials.gov *term* search for "CIC-rearranged" did **not** return it (CIC appears only in eligibility text) — registry term searches under-find eligibility-only mentions.

---

## 2. TASK 1 — registry, re-read live

Fields are exactly what the API returned. `submit` = `lastUpdateSubmitDate`; `post` = `lastUpdatePostDate`. `whyStopped` **null is reported as null — no stop reason is inferred (ADR-0013).** "Sarcoma condition?" = a sarcoma/Ewing/rhabdomyosarcoma/CIC term in `conditions`; eligibility text was read only to say which subtype a trial enrols.

### 2.1 The p300/CBP spine and `NCT05252416`

| NCT | Agent / setting | read_utc | `overallStatus` | submit / post | `whyStopped` | Phase · n | Sarcoma condition? | Δ vs n17 |
|---|---|---|---|---|---|---|---|---|
| **NCT06403436** | TT125-802 (keyword "Bromodomain inhibitor"), advanced solid tumours (conditions: NSCLC, EGFR, KRAS G12C, squamous lung) | 2026-12-30 05:29Z | **COMPLETED** | 2026-07-06 / 2026-07-07 | **null** | P1 · 45 ACTUAL · no results | **No** | none |
| **NCT04068597** | Inobrodib (CCS1477), haematological (AML, NHL, MM, higher-risk MDS, PTCL) | 05:29Z | **RECRUITING** | **2026-12-23** / 2026-12-28 | null | P1/2 · 250 EST | **No** | **submit date moved from 2026-06-19**; interventions now list pomalidomide, dexamethasone, azacitidine, venetoclax, bortezomib, ixazomib, elranatamab; conditions unchanged |
| **NCT03568656** | CCS1477, advanced tumours (mCRPC, metastatic breast, NSCLC, "advanced solid tumours") | 05:29Z | **COMPLETED** | 2026-09-01 / 2026-09-25 | **null** | P1/2 · 219 ACTUAL · results posted | **No** | none |
| NCT06785636 | Pocenbrodib ± darolutamide, mCRPC (sponsor Pathos AI; keyword "p300-CBP Transcription Factors") | 05:32Z | **RECRUITING** | 2026-08-18 / 2026-08-20 | null | P1b/2a | **No** (prostate only; "sarcoma" absent from eligibility text) | none |
| NCT05488548 | EP31670 dual BET + CBP/p300 inhibitor (CRPC, NUT carcinoma, CMML, myelofibrosis) | 05:32Z | **UNKNOWN** | 2025-01-12 / 2025-01-14 | null | P1 | **No** | none (UNKNOWN = not verified within two years; not evidence of activity) |
| NCT07772024 / NCT07096778 | Inobrodib + pomalidomide + dexamethasone, myeloma (P3 / P2) | 05:32Z | RECRUITING / RECRUITING | 2026-12-23 / 2026-09-16 | null | P3 / P2 | **No** | NCT07772024 submit moved from 2026-11-19 |
| **NCT05252416** (VELA, BLU-222, CDK2) | Advanced solid tumours; conditions include HR+ breast, ovarian, endometrial, gastric, oesophageal adenocarcinoma, **"Carcinosarcoma"** (an epithelial malignancy — not a sarcoma lineage here) | 05:29Z | **TERMINATED** | 2026-12-20 / 2026-12-29 | **null** (`statusVerifiedDate` 2025-11) | P1 · 50 ACTUAL · no results | **No** | **No attrition class assigned — night 19's discipline kept.** The registry carries no stop reason; an R-class would be an invention. |

**TT125-802: confirmed COMPLETED, n = 45, Phase 1, last update submitted 2026-07-06** — as night 17 and night 15 read it; `protocol-v4`'s ACTIVE-NOT-RECRUITING stays superseded.

### 2.2 Registered degraders — what each is, per its own registry text

| NCT | Agent · modality · stated target | read_utc | Status · submit | Sarcoma condition? | Notes |
|---|---|---|---|---|---|
| NCT06586957 | **NKT3964** — "Novel Oral **CDK2 Degrader**" (official title; keywords PROTAC / CDK2 Degrader) | 05:30Z | RECRUITING · 2026-11-02 | **No.** Expansion cohorts: ovarian, gastric/GEJ/oesophageal adeno, endometrial, **uterine carcinosarcoma (Part 2E)**, "other solid tumors with **CCNE1 amplification**"; combination arms with paclitaxel and **doxorubicin** (endometrial) | resolves n17's "target not stated" |
| **NCT07029399** | **NKT5097** — "Oral Selective **CDK2/CDK4 Dual Degrader**" | 05:30Z | RECRUITING · 2026-11-03 · P1 · n = 361 EST | **No** (breast, TNBC, "CCNE1 Amplified Advanced Solid Tumors"; sarcoma absent from eligibility text) | **new to this lane** |
| NCT06264921 | NKT3447 — CDK2 *inhibitor* (same sponsor) | 05:30Z | **TERMINATED** · 2025-09-22 · n = 23 | No | `whyStopped`: *"terminated as a result of Sponsor portfolio reprioritization"* → **R5, biology-silent** (a stated reason, unlike VELA) |
| NCT05905341 | PF-07224826 (CDK2 axis; keywords CDK2/4/6) | 05:30Z | **WITHDRAWN** · 2023-11-06 · n = 0 | **Yes — "Liposarcoma"** | `whyStopped`: business considerations, "not due to specific safety reasons". **R5; never enrolled** — the only CDK2-axis registration with a sarcoma condition, and it never opened |
| NCT07197554 | ST-01156, RBM39 degrader | 05:35Z | RECRUITING · 2026-11-10 | **Yes — "Ewing Sarcoma"** | no CIC; unchanged from n17 |
| **NCT06620302** | DT2216 (BCL-XL PROTAC) + irinotecan, COG; conditions childhood fibrolamellar + "Recurrent Childhood Malignant Solid Neoplasm" | 05:35Z | **RECRUITING** · 2026-12-15 / post 2026-12-28 · n = 81 EST | sarcoma not a condition; "sarcoma" absent from eligibility text | **status changed since n17** (n17 recorded ACTIVE_NOT_RECRUITING, submit 2026-12-03) |
| NCT07749586 | ARV-6723 — keywords **PROTAC, HPK1 / MAP4K1** (target now stated) | 05:35Z | RECRUITING · 2026-12-23 | No | resolves n17's "target not stated"; an immune-kinase target, not this lane |
| NCT07244835 | DEG6498 — keywords "BRAF mutation", MPNST, melanoma, etc. | 05:35Z | RECRUITING · 2026-06-29 | MPNST appears as a *keyword* only | target inferred from a keyword → **`[VERIFY]`** |

### 2.3 BET degraders, p300/CBP degraders, EZH2 degraders — searched; none registered

`query.intr` / `query.term` on: BRD4/BET degrader · BET PROTAC · ARV-825 · ARV-771 · dBET · BETd-260 · MZ1 · GNE-987 · ZBC260 → **0 degrader records** (the one `query.term "BET degrader"` hit, `NCT06068868` ABBV-787 in AML, is a Phase 1 whose registry text does not state a BET-degrader mechanism — not an entry). `ARV-825` → 0. p300/EP300/CBP degrader · dCBP-1 → **0**. EZH2/EED/PRC2 degrader · EZH2 PROTAC → **0**. BET *inhibitors* with a sarcoma condition: `NCT05253131` (ZEN-3694 + selumetinib, RECRUITING), `NCT07944105` (ZEN-3694 + radiation, UPS/MFS, NOT_YET_RECRUITING), `NCT03936465` (paediatric, COMPLETED), `NCT02986919` (CPI-0610 MPNST, **WITHDRAWN**). **Not searched:** non-English registries (CTIS, ChiCTR, JRCT, CTRI), company pipelines, patents — a published preclinical or unregistered BET/p300 degrader would not appear here (ADR-0026: *"not found in ClinicalTrials.gov; other registries and pipelines not searched"*).

### 2.4 Antisense / siRNA / shRNA in solid tumours — what is registered (a registry fact, not a route)

Baseline: ASOs are **`Established`** in SMA/DMD (not re-searched tonight); in this tumour class they are **`Theoretical`** and **delivery is the binding constraint** (n17 §5.2 — liver/kidney-dominant systemic biodistribution; no lung-nodule datum).
Searched tonight: `query.intr` "antisense oligonucleotide" (184 interventional), "antisense" × cancer terms (109), siRNA × cancer (24), oligonucleotide × cancer (89), oligonucleotide/ASO/siRNA/shRNA/RNAi × **sarcoma** condition (6).

| NCT | Agent | read_utc 05:31Z | Status · submit | Setting |
|---|---|---|---|---|
| NCT04196257 | BP1001-A, liposomal GRB2 ASO ± paclitaxel | | RECRUITING · 2025-03-06 | advanced solid tumours (ovarian-weighted); **no sarcoma condition** |
| NCT01591356 | EphA2 siRNA (DOPC-encapsulated) | | ACTIVE_NOT_RECRUITING · 2026-07-17 · n = 49 | advanced solid neoplasm; no sarcoma condition |
| NCT07583914 | NCP-CD47 siRNA, **intratumoral injection** | | NOT_YET_RECRUITING · 2026-05-06 · n = 9 EST | solid tumours incl. head & neck |
| NCT06579196 | Trabedersen (TGF-β2 ASO) + pembrolizumab | | ACTIVE_NOT_RECRUITING · 2026-09-22 | **NSCLC** — the only oligonucleotide registered against a *lung* tumour that I found (a primary tumour, not nodules) |
| NCT02983578 | Danvatirsen (STAT3 ASO) + durvalumab | | ACTIVE_NOT_RECRUITING · 2025-05-01 | CRC, NSCLC |
| NCT03608631 | KRAS G12D siRNA in mesenchymal-stromal exosomes | | RECRUITING · 2026-09-02 | pancreas |
| **NCT02736565** | pbi-shRNA **EWS/FLI1** lipoplex | | **COMPLETED** · 2023-11-09 · n = 7 · no results | **Ewing** — `fusion-confirmed only` (EWS/FLI1) |
| **NCT03495921** | Vigil (bi-shRNA-furin + GM-CSF autologous cell vaccine) + irinotecan/temozolomide | | **TERMINATED** · 2023-04-04 · P3 · n = 32 · results posted | **Ewing**; `whyStopped`: *"Slow accrual and as a result, a strategic business decision"* → **R5, biology-silent** |
| NCT01061840 / NCT03842865 | Vigil (Ewing / expanded access) | | COMPLETED / TEMPORARILY_NOT_AVAILABLE | Ewing — **registry fact, not an access route** |

**For CIC::DUX4 / CIC-rearranged: zero registered oligonucleotides.** Combined with n17's PubMed search, the correct statement is: *not found in ClinicalTrials.gov (tonight) or PubMed (n17); preprints, patents, conference abstracts, pipelines, non-US registries not searched.* Every junction-directed line stays **HOLD — `fusion-confirmed only`, driver-contingent, F5 / R0** (live on ≈ 0.36 of the posterior, D1+D2, and additionally requiring a *resolved junction*). **MCL1 "re-arm"**: HOLD, cardio-gated by prior anthracycline, fusion-contingent; drop-out across sweeps 99.1% → 91.3% (Sim 13) — **neither over- nor under-stated**. **`findings-ranking.md`'s MCL1 feasibility cell has been UNMET for nights 17, 18, 19; I assign no band.** What would fill it is unchanged from night 19's own statement and nothing I read tonight supplies it; **Sim 13 §7's cardio-gated F3–F4 is conditioned on a CIC-class driver and was NOT derived as that row's feasibility — not borrowed.**

---

## 3. Does night 17's "p300/CBP arm is F4, not F2/F3" stand?

**Verdict: the substance stands; the label and one sentence do not.** Stated against `translational-feasibility-layer.md` §2 definitions (F3 = *clinical-stage somewhere, no trial open to this disease/geography, no access path*; F4 = *discontinued / withdrawn / on hold — programme halted, drug withdrawn, or regulatory hold*).

| Claim from n17 | Tonight (read 2026-12-30) | Call |
|---|---|---|
| No sarcoma condition on any registered p300/CBP study | **7 of 7 read carry none** (NCT06403436, NCT04068597, NCT03568656, NCT06785636, NCT05488548, NCT07772024, NCT07096778). The one eligibility text read for "sarcoma" (NCT06785636) is clean | **STANDS** → **not F2** for any sarcoma, CIC-class or otherwise |
| `whyStopped` null on both completed solid-tumour studies → **R0-for-sarcoma, not R1/R2, no negative biology** | NCT06403436 and NCT03568656: **null, null** | **STANDS.** (A *completed* study with null `whyStopped` carries no efficacy verdict in the registry; CCS1477 solid-tumour results exist for NCT03568656 but I did not read efficacy by tumour type — `[VERIFY]` any claim from them) |
| "**F4** for the arm" | Class programmes are **active**: inobrodib RECRUITING (haematological; myeloma Phase 3 NCT07772024, submit 2026-12-23); pocenbrodib RECRUITING (mCRPC); EP31670 UNKNOWN | **Overstated as a blanket label.** By the layer's own definition: **inobrodib / pocenbrodib = F3 for this phenotype** (clinical-stage elsewhere; no trial open to any sarcoma); **TT125-802 = F3–F4** (solid-tumour Phase 1 COMPLETED, no results posted; whether the *sponsor programme* is halted is **not established** — registry shows only the study ended); **tool compounds / BT-O2C / JQAD1 = F5** (no registered clinical-stage agent). That reproduces the specialist file's own bands (`v7/clinical-experimental.md` §3.1), not the compressed F4 in `v3-summary-v7.md` §9.1 row 1. |
| "no open p300/CBP trial in any solid tumour" (`v3-summary-v7.md` §5.1) | **`NCT06785636` pocenbrodib, mCRPC — RECRUITING** (a solid tumour); NCT05488548 enrols NUT carcinoma but is UNKNOWN | **NOT SUPPORTED as worded.** Correct wording: *"no registered p300/CBP study enrols any sarcoma; the only open solid-tumour p300/CBP study is in prostate cancer."* Recorded as a proposed correction (§10) — I did **not** edit the register or the summary. |

**Why the label matters and why I am not resolving it:** F3 vs F4 changes nothing about *access for a sarcoma* (none either way) but F4 would imply the programme is closed, which tonight's read does not show. Whether the register row and summary should be re-worded is a **lead / human decision**; my file proposes the wording and moves nothing.

**Two caveats that travel with every p300/CBP sentence (unchanged, restated because they bear on feasibility):**
- **Domain mismatch (`L-V3-IP300W-DOMAIN-MISMATCH`).** All CIC::DUX4 evidence for this target used **HAT-directed** tools — iP300w is a HAT-domain inhibitor (PMID 34642317; PMID **40093518** states BT-O2C recruits p300 "through its HAT domain"), whereas inobrodib is a **bromodomain** inhibitor (Sim 34 mislabels iP300w a bromodomain inhibitor). The CDS→clinical-molecule transfer step is therefore **untested**; this lowers the *Directness* of any sentence that says "inobrodib is the clinical version of the CDS finding".
- **Driver contingency.** The CDS-direct p300/CBP evidence (PMID 34642317, 40093518, 41299516) is `fusion-contingent as evidenced`: it concerns the CIC::DUX4–p300 interaction. On a D4 phenocopy there is no CIC::DUX4/P300 axis to release; the applicability of p300/CBP to D4 is **unchecked** (not "absent"). Fusion-agnostic *in principle* for the generic coactivator dependence, **checked-not-assumed, and unchecked**.

**One new p300/CBP datum, outside the CIC literature:** PMID **42900185** (*J Exp Med* 2026): a cancer-wide chemical-genetic analysis finds *"enhanced dependency on EP300, compared with CBP"* in most lineages including osteosarcoma; the **selective EP300 degrader JQAD1** kills an AKT-dysregulated osteosarcoma subgroup in vitro and in orthotopic xenografts, and combines with AKT inhibition. **Osteosarcoma (P2), not round-cell; no CIC arm; abstract level.** It matters here for two reasons: it is a *second, independently built p300-selective degrader* (BT-O2C is the first, built on HAT-directed iP300w; PMID 40093518 itself notes a "recently disclosed A-485-based degrader" — whether JQAD1 is that one I **cannot say from the abstract → `[VERIFY]`**), and it gives a paralog-selectivity precedent (EP300 > CBP) for FH-N20.3. It does **not** change any F-band: JQAD1 is `Preclinical-Animal`, F5.

**Alkylator lens — p300/CBP arm: HAZARD-FLAG, competing signs, not nettable (carried from n17; not re-examined tonight).** n17's two terms stand: BLUNT-by-arrest (PMID 41299516: p300/CBP inhibition arrests the cell cycle in the CDS mouse model; an alkylator needs cycling cells) versus SENSITISE-by-repair (PMID 42702301, breast, doxorubicin — not an alkylator). **No ifosfamide × p300/CBP datum was found by n17 and I did not re-search it tonight → the *ifosfamide-specific* call is `UNEXAMINED`; the class-level call is a flagged hazard with confidence ≈ 0.25 in either direction.**

---

## 4. CDK2 / CDK2-CDK4 degraders — the one registered degrader class that touches the CIC::DUX4 mechanism

**Modality / tier.** Oral heterobifunctional or glue degraders of CDK2 (NKT3964) and CDK2 + CDK4 (NKT5097). **Tier: `Clinical-Trial` for the molecules (Phase 1, registry only — no efficacy datum exists in what I could read); `Theoretical` for this phenotype.** **No peer-reviewed paper names NKT3964, NKT5097 or NKT3447** (PubMed query on the three names plus the sponsor returned 20 records, **0** containing any of them; read this session) — so mechanism is *class-level* from the chemistry literature, not from the compounds' own data.

**Mechanism at molecular resolution (class level, abstracts only).**
- PMID **42334090** (*J Med Chem* 2026): **cereblon (CRBN)-based molecular-glue degraders B10/B12 selectively degrade CDK2** via a noncanonical ternary-complex mode centred on **CDK2 Glu57** (bypassing the canonical G-loop contacts); degradation **reduces Rb phosphorylation and induces G1/S arrest**; B12 shows measurable oral bioavailability and **intratumoral CDK2 degradation after intraperitoneal dosing** (species and model not stated in the abstract → `[VERIFY]`). `Preclinical-Cell`/`Preclinical-Animal` tool compound, unrelated to the NiKang molecules.
- PMID **42622017** (*ACS Med Chem Lett* 2026, **editorial**): a *patent disclosure* of heterobifunctional CDK-degrading E3-recruiting compounds for cyclin E-driven cancers. Editorial commentary on a patent — **not** data; cited only to show the construct class is disclosed.
- PMID **42828372** (*ACS Pharmacol Transl Sci* 2026): linker geometry changes which CDK a multi-CDK-inhibitor PROTAC degrades (CDK9-selective degraders from AT7519, AML cells; in vitro). Relevant only as evidence that **CDK-family selectivity of a degrader is a design property, not guaranteed by the warhead** — a degrader labelled CDK2 can hit neighbours.

**CIC-direct evidence: none for any degrader.** The CIC-direct CDK evidence is on **inhibitors**: PMID **42972022** (*Commun Med* 2026) — CDK2 + CDK9 co-inhibition is synergistic in patient-derived **CIC::DUX4 and CIC::NUTM1** models, in NSG xenografts (`Preclinical-Animal`, **fusion-contingent as evidenced**); PMID **28404587** (mouse CIC-DUX4 model; palbociclib and trabectedin blocked growth).

**The eligibility mismatch that decides feasibility.** Both NiKang studies select on **CCNE1 amplification** ("by NGS", "CCNE1 Amplified Advanced Solid Tumors"; endometrioid subtype *requires* it). The CIC::DUX4 literature describes **CCNE1 up-regulation by the fusion** (PMID **40760094**, abstract: *"CIC::DUX4-mediated CCNE1 upregulation compromises the G1/S transition"*), and the repository's Sim 41 records *CCNE1* **expression** above the Ewing maximum in all three expression-assayed CIC-DUX4 lines (**`n_lines` = 3, `n_patients` = 2**, ADR-0033; **not re-derived tonight, no DepMap/GDSC computation run — Sim 52 is the lead's**). **Whether a CIC-class or CIC-like tumour carries CCNE1 *copy-number* amplification is `UNEXAMINED`** (nobody here looked; no confidence assignable). So whether such a tumour would *qualify* for these trials is unknown, and — separately — **a registered trial is a registry fact, never an access route; eligibility is for that trial's investigators.**

**F-band / R-reason (verified live 2026-12-30).** NKT3964 / NKT5097: **F3** for this phenotype (clinical-stage; RECRUITING; no sarcoma condition; a CCNE1-amplification gate not measured here) / **R0-for-sarcoma**. NKT3447 (CDK2 inhibitor): **F4 / R5** (stated reason: sponsor portfolio reprioritisation — biology-silent). PF-07224826: **F4 / R5**, never enrolled. **VELA `NCT05252416`: TERMINATED, no stop reason in the record → no R-class (night 19's discipline).** **CDK2 inhibitors/degraders as a class have therefore shown registry-level attrition at three sponsors (VELA, NKT3447, PF-07224826) with no stated efficacy or safety cause in any of the three records** — an observation about the *registry*, **not** negative biology; it is exactly the pattern ADR-0013 says not to read as R1/R2.

**Driver tag.** The mechanism (CDK2 removal blocks G1/S entry) is **fusion-agnostic in principle**; the **rationale for this tumour** (CCNE1 up-regulation making CDK2 the relevant kinase) is **`fusion-confirmed only`** — it is the fusion's product (PMID 40760094). On a D4 phenocopy (≈ 0.306) *CCNE1* status is **unmeasured**. **"CDK4 is driver-robust" remains withdrawn** (`n = 0` CIC-DUX4 lines in the DepMap CRISPR matrix; any CRISPR number is Ewing-proxy P1). Round-cell DepMap sets are 24 Ewing + 3 CIC-DUX4 **pooled**; I make no pooled claim.

**Alkylator lens — CDK2 and CDK2/4 degraders: BLUNT-risk (HAZARD flag), confidence ≈ 0.35.** By mechanism (RB-phosphorylation loss → G1/S arrest, PMID 42334090) a degrader removes cells from S-phase, and the index phenotype's ifosfamide response requires cycling cells (`CASE-BASELINE.md` §4). No degrader × ifosfamide experiment exists in what I read. Opposing term, honestly stated: the CIC::DUX4 line is *CCNE1-high with compromised G1/S* (PMID 40760094), so whether CDK2 removal arrests it in G1 or collapses an S-phase it depends on is **not derivable here**. A hazard until measured; **a lead that would blunt that response is a hazard however good its mechanism looks.** NKT3964's registered combination arms use paclitaxel and doxorubicin — not an alkylator — and say nothing about this axis.

**Lung reachability.** Oral small-molecule degraders; no lung-nodule distribution datum for any CDK2 degrader. Vepdegestrant (first FDA-approved PROTAC, n17 §5.1) is delivery proof-of-concept for an oral degrader in humans, not for CDK2 or for sarcoma.

---

## 5. TASK 3 — registered constructs bearing on the WEE1 axis (degraders, ASOs, combinations only)

The axis: PMID 40760094 (*Oncogene* 2025) states CIC::DUX4-mediated *CCNE1* up-regulation → G1/S compromise → high replication stress → dependence on **WEE1**. That abstract frames the WEE1 dependence as already "defined by us and others" — it is **not itself the primary WEE1 source** (which the abstract does not identify; the Synthetic-Lethality specialist owns that). **Everything below is `UNEXAMINED` as a degrader/ASO question except where a registration is named.**

### 5.1 Is any degrader or ASO registered in combination with a WEE1 / PKMYT1 / ATR / CHK1 agent, or enrolling a sarcoma?

**Search (ADR-0026, named).** ClinicalTrials.gov v2, `query.intr`, read 2026-12-30 05:33Z, four name-lists — WEE1 (adavosertib, azenosertib, ZN-c3, IMP7068, Debio 0123, ACR-2316, "WEE1"), PKMYT1 (lunresertib, RP-6306), ATR (ceralasertib, camonsertib, berzosertib, elimusertib, tuvusertib/M1774, AZD6738, RP-3500, "ATR inhibitor"), CHK1 (prexasertib, SRA737, BBI-355, LY2880070, GDC-0575, "CHK1") → **union of 240 distinct studies**. Every intervention name and title was regex-scanned for degrader / PROTAC / glue / ARV / NKT / BET / BRD4 / CDK2 / CDK4 / antisense / oligonucleotide / siRNA / shRNA / DT2216 / EP300.
- **0 of 240 co-register a degrader, glue, ASO or siRNA.**
- **1 BET-class pairing — an inhibitor:** `NCT05950464` (tuvusertib [M1774, ATR] + ZEN-3694 [BET inhibitor]; ACTIVE_NOT_RECRUITING; submit 2026-11-23; conditions endometrial and ovarian carcinomas; no sarcoma). The only registered ATR × BET co-development I found; it speaks to the *inhibitor* pairing, not to degraders.
- No NKT3964 / NKT5097 arm names a checkpoint-kinase inhibitor (interventions read: NKT3964 + paclitaxel / doxorubicin; NKT5097 + fulvestrant / letrozole).
- **Not searched:** non-US registries; unregistered or pre-IND programmes; company pipelines; patents; bioRxiv/medRxiv. **Statement: "not found in ClinicalTrials.gov by intervention-name search of four named lists; other sources not searched" — not "none exists".** (Registry term recall is imperfect — a `query.intr=WEE1 × query.cond=sarcoma` query returned 0 even though an osteosarcoma azenosertib study exists; only the full-union scan by condition regex is relied on.)

### 5.2 Published constructs (PubMed, fetched this session; abstract level)

| PMID | What it is | Tier | Bearing |
|---|---|---|---|
| **42509556** (*J Cheminform* 2026) | A **computational** workflow for POI–E3 ligase conformations, "application to **WEE1 and PKMYT1 PROTACs**" — design guidance, validated against 34 experimental ternary complexes | `Theoretical` (in silico; I read only the first ~1,500 characters of the abstract, so whether it reports any synthesised WEE1/PKMYT1 degrader is **not established**) | the only WEE1/PKMYT1-**PROTAC** item that surfaced; no wet-lab degrader seen |
| **42462624** (*Eur J Med Chem* 2026) | CRBN-based **ATR** PROTAC; lead **Abd141** is a dual **ATR/AURKA** degrader (DC50 97.7 nM ATR, 6.7 nM AURKA in **MOLT-4 human leukaemia cells, in vitro**); "without affecting ATM, WEE1 or DNA-PKcs" | `Preclinical-Cell` | a published ATR degrader exists; leukaemia cells; no sarcoma, no CIC |
| 42975919 (*Cancer Res Commun* 2026) | Phase I **low-dose gemcitabine + elimusertib** (ATR inhibitor), 14 patients, solid tumours | `Clinical-Trial` (inhibitor, not degrader) | checkpoint-kinase *inhibitor* clinical pairing; Synthetic-Lethality lane |
| 41651400 (*Cancer Lett* 2026) | ATR, CHK1 and WEE1 inhibition synthetic-lethal in **HRD-trait sarcoma** cells; ATRi + WEE1i + PARPi synergy | `Preclinical-Cell` (sarcoma, mixed lineages; CIC not named in the abstract) | Synthetic-Lethality lane — **cited as a pointer only** |
| 43079954 (*Expert Rev Mol Med* 2026) | PKMYT1 inhibition in cyclin E-driven replication stress; rationale built on **cyclin E1 amplification** or low-molecular-weight cyclin E | review | same amplification-vs-upregulation question as §4 |

**PubMed searches run (the first used `--require-abstract`; the last five did not; counts as returned):** WEE1/PKMYT1/ATR/CHK1 × degrader/PROTAC/ASO/oligonucleotide (200); WEE1 × PROTAC (100), PKMYT1 × PROTAC (100), CHK1 × PROTAC (100), ATR × PROTAC (100), CCNE1 × antisense/siRNA/PROTAC (100). The mapped queries are noisy, so I read the top records by title; **no wet-lab WEE1, PKMYT1 or CHK1 degrader and no CCNE1- or WEE1-directed oligonucleotide surfaced** — recorded as "not found in these queries", with preprints and patents unsearched.

### 5.3 Checkpoint-kinase *inhibitors* that enrol a sarcoma condition — registry facts only (status and biology are the Synthetic-Lethality specialist's)

From the same 240-study union, by condition regex (read 2026-12-30 05:33–05:35Z; **no whyStopped on any of these except as noted; none was characterised beyond conditions and, where stated, eligibility subtype**):

| NCT | Agent | Status · submit | Sarcoma enrolment |
|---|---|---|---|
| **NCT05275426** | **LY2880070 (CHK1) + gemcitabine** | **COMPLETED** · 2026-11-06 · **results posted** · `whyStopped` null | Main cohort *EWSR1–ETS Ewing*; **pilot cohort: "Ewing-like sarcomas including CIC-rearranged sarcoma, BCOR-rearranged sarcoma, EWSR1–non-ETS or DSRCT"** — **the first registered checkpoint-kinase study I found that names CIC-rearranged sarcoma** |
| NCT05071209 | Elimusertib (ATR) | ACTIVE_NOT_RECRUITING · 2026-12-02 · results posted | Ewing (histology alone suffices) / EWS-fusion solid tumours; PAX3-FOXO1 ARMS; **no CIC / BCOR wording** |
| NCT04833582 | Azenosertib (WEE1) + gemcitabine | COMPLETED · 2026-03-30 | osteosarcoma |
| NCT02095132 / NCT04095221 | Adavosertib + irinotecan / prexasertib + irinotecan + temozolomide | COMPLETED / COMPLETED | rhabdomyosarcoma ± CNS embryonal / DSRCT + RMS |
| NCT04807816 · NCT03718091 · NCT04417062 | berzosertib + gemcitabine (LMS) · M6620 (LMS/OS) · olaparib + ceralasertib (OS) | COMPLETED · COMPLETED · ACTIVE_NOT_RECRUITING | other sarcoma lineages |
| NCT05827614 | BBI-355 (CHK1) | **TERMINATED** · 2026-08-18 | LMS, UPS among conditions; stop reason not read |
| NCT02632448 | LY2880070 | COMPLETED · 2025-04-29 | soft-tissue sarcoma among conditions |

**PKMYT1: 0 sarcoma-condition studies.** **WEE1 inhibitor × a CIC-named condition: none found.** Two union hits were not characterised (`NCT03678883`, `NCT06531486`) and are omitted. **FLAG TO LEAD / Synthetic-Lethality specialist: `NCT05275426` has posted results and a CIC-rearranged pilot cohort — I did not read the results module (outside my lane; not a degrader or ASO). If it reports any CIC-cohort outcome it is the most direct registry datum on the checkpoint-kinase axis in this entity.** `n` per cohort and any response data: `UNEXAMINED` here.

### 5.4 Position on the axis (what my lane can and cannot say)
- **Degrader/ASO × WEE1-axis combination: `UNEXAMINED`** — searched as named above; nothing registered; one computational WEE1/PKMYT1 PROTAC design paper; **no confidence assignable**. Not `UNSUPPORTED`: no search of a *failed experiment* exists to cite.
- **A mechanistic tension worth testing (FH-N20.1):** a CDK2 degrader and a WEE1 inhibitor pull on opposite arms of the *same* CCNE1-driven replication stress; read naïvely as "two G1/S–G2/M agents, therefore synergy", the dependence logic of PMID 40760094 instead predicts that removing CDK2 could **relieve** the stress that creates the WEE1 dependence.
- **Alkylator lens on WEE1-axis agents themselves: `UNEXAMINED` in this file** — that call belongs with the Synthetic-Lethality specialist.

---

## 6. TASK 2 — what is genuinely new since night 17

Every PMID below was returned by NCBI E-utilities through `scripts/pubmed_fetch.py` **in this session** (23 identifiers re-fetched together by `[uid]` as a final check: 23/23 resolved). **Abstract level only; full text read for none.** "New" is stated two ways, because they differ: **(a) indexed after n17** — a PMID above the highest PMID n17 cited (43224623); **(b) new to this repository** — absent from every `simulation-output/*.md` (a grep of 7–8-digit numbers). I cannot establish an indexing *date* for (b)-only items.

| PMID | Journal / year | Finding (abstract) | Tier · species / system | New as | Bearing on this lane |
|---|---|---|---|---|---|
| **43246215** | *Front Oncol* 2026 | **UBE3A** (ubiquitin ligase E3A) is an additional **coactivator associated with CIC::DUX4**: ChIP and loss-of-function show it binds CIC::DUX4-responsive promoters; **UBE3A depletion reduced CIC::DUX4 occupancy and p300-mediated histone acetylation** at target promoters; UBE3A is "critical for proliferation and migration" of CDS cells in 2D and 3D culture | `Preclinical-Cell` · CDS cell lines (which lines is not stated in the abstract; PMC13911213 exists, **not read**) | **(a) and (b)** | CIC-direct, **`fusion-confirmed only`** (a fusion-associated factor). Ties the **p300 arm** to a second co-factor. **Not stated in the abstract: whether UBE3A's *ligase activity* or only its *presence* is required** → see FH-N20.2. No degrader or drug is proposed in the paper's abstract. |
| **42900185** | *J Exp Med* 2026 | Selective **EP300 degrader JQAD1**; EP300 > CBP dependency across lineages; AKT-dysregulated **osteosarcoma** subgroup sensitive in vitro and in orthotopic xenografts; synergy with AKT inhibition | `Preclinical-Animal` · human OS cell lines, orthotopic xenografts | (b) | Second p300-selective degrader; **osteosarcoma (P2)**, not round-cell, no CIC arm; F5 |
| **42334090** | *J Med Chem* 2026 | CRBN glue degraders **B10/B12 selectively degrade CDK2**; reduce Rb phosphorylation, G1/S arrest; B12 orally available with intratumoral degradation | `Preclinical-Cell` / `Preclinical-Animal` (species not stated) | (b) | The chemistry that class members like NKT3964 sit in (§4) — **not** those compounds |
| 42622017 | *ACS Med Chem Lett* 2026 | **Editorial** on a patent disclosing CDK-degrading heterobifunctionals for cyclin E-driven cancers | commentary, **not data** | (b) | cited only to show the class is disclosed |
| 42828372 | *ACS Pharmacol Transl Sci* 2026 | linker geometry sets CDK-family selectivity of a PROTAC (CDK9-selective, AML cells) | `Preclinical-Cell` | (b) | selectivity is a design property (§4) |
| 42509556 · 42462624 | *J Cheminform* · *Eur J Med Chem* 2026 | computational WEE1/PKMYT1 PROTAC design workflow · ATR/AURKA dual PROTAC Abd141 (MOLT-4 leukaemia, in vitro) | `Theoretical` · `Preclinical-Cell` | (b) | §5.2 |
| 39090568 | *BMC Cancer* 2024 | **BET PROTAC GNE-987** degrades BRD4 in **osteosarcoma** cells at **2–10 nM** (in vitro); **VHL required**; reduced xenograft tumour size "with minimal toxicity", BRD4 only partially degraded in vivo | `Preclinical-Animal` · human OS cells, xenografts | (b) | The only **BET-PROTAC-in-a-sarcoma** item in this lane (osteosarcoma, P2); n17 named GNE-987 without a PMID. Not round-cell; no CIC |
| 43248194 | *Front Pharmacol* 2026 | Review: across menin–DOT1L, PRC2/EZH2, MTAP–PRMT5, SMARCA4–SMARCA2, LSD1, **BET** and **CBP/p300** programmes, translation fails on patient selection, modality–function mismatch, proximal engagement without functional perturbation, exposure/toxicity; frames chromatin dependency as "context-, modality-, and time-dependent" | `Mechanistic` (review) | (b) | Corroborates n17's caution (CFT8634 R2) and the **HAT-vs-bromodomain "modality–function mismatch"** concern in a general form — **not** a CIC statement |
| 40422237 | *Cells* 2025 | small mesoporous silica nanoparticles **accumulate selectively in tumours** in both CAM and mouse xenograft models (the CAM model previously built on patient-derived CIC-DUX4 cells; this paper's tumours include osteosarcoma and extraskeletal osteosarcoma) | `Preclinical-Animal` · intravenous, nanoparticles | (b) | A **delivery** datum for a *particle*, not an oligonucleotide; the CIC-DUX4 link is to the earlier CAM model, not to the particle experiment. Changes no band |

**Nothing new for the headline gap:** the CIC × (degrader | PROTAC | antisense | oligonucleotide | siRNA | shRNA | molecular glue | targeted protein degradation) PubMed pool returned **71** records with abstracts; the CIC-direct therapeutic items in it are n17's (BT-O2C 40093518; knockdown tools) — **no CIC::DUX4 junction ASO, no CIC::DUX4-directed degrader, no CIC oligonucleotide therapeutic.** The wider CIC pool is **252** records (n17: 251); the new one is **43246215**.

**Method lesson carried from PMID 33049208 (applied):** before recording any source as unreadable I tried the PubMed-hosted abstract (PMC13911213 is linked from the 43246215 record) rather than treating the absence of a registry/full-text hit as a nil. **I did not open any publisher front-end tonight**, so no paper is recorded "unreadable" — each is recorded "abstract only; full text not read", which is a different statement.

---

## 7. Lead-by-lead phenotype lens — BLUNT / PROTECT / UNTOUCHED, with confidence

The phenotype: **>95% necrosis to VDC/IE and complete radiographic response of relapsed lung nodules to four cycles of ifosfamide** — cycling, repair-limited, apoptotically primed cells (`CASE-BASELINE.md` §4; the DDR read is **~94% inferred, never measured**; SLFN11 never measured). **Disease-level reasoning only — never about a person, a regimen, a dose or timing.** `UNEXAMINED` = nobody looked, a coverage gap, **no confidence assignable**; `UNSUPPORTED` = looked, with a named search, and it failed. A call is a class-level mechanistic statement from other tumour types.

| # | Lead (published construct or registered trial only) | Driver tag | F / R (live 2026-12-30) | Call | Confidence | Basis (and what is missing) |
|---|---|---|---|---|---|---|
| 1 | **p300/CBP inhibitors and degraders** (inobrodib, pocenbrodib, TT125-802; BT-O2C, JQAD1) | `fusion-confirmed only` as evidenced (CDS-direct); generic coactivator dependence checked-not-assumed, **unchecked** on D4 | inobrodib/pocenbrodib **F3**; TT125-802 **F3–F4**; degraders **F5** / R0-for-sarcoma | **HAZARD-FLAG — competing signs, not nettable** | **≈ 0.25** either way | n17: arrest (41299516) vs repair-suppression (42702301, doxorubicin). **Ifosfamide-specific: `UNEXAMINED`** — no ifosfamide datum found by n17; not re-searched tonight |
| 2 | **CDK2 degraders** (NKT3964) and **CDK2/CDK4 dual degrader** (NKT5097) | mechanism fusion-agnostic in principle; **rationale `fusion-confirmed only`** (fusion-driven CCNE1 ↑); D4 CCNE1 unmeasured | **F3** / R0-for-sarcoma (CCNE1-amp-gated) | **BLUNT-risk (HAZARD)** | **≈ 0.35** | G1/S arrest and loss of Rb phosphorylation (42334090, class-level); alkylator needs S-phase. No degrader × ifosfamide datum. Counter-term stated in §4 |
| 3 | **CDK2 inhibitors** (tagtociclib NCT04553133; VELA/BLU-222; NKT3447; PF-07224826) | as row 2 | F3 (tagtociclib, no sarcoma arm) · **F4 with no assignable R** (VELA) · F4/R5 (NKT3447, PF-07224826) | **BLUNT-risk (HAZARD)** by the same mechanism (n17 §3.4); not re-examined | ≈ 0.35 | carried |
| 4 | **BET degraders** (ARV-771, GNE-987, ZBC260 — none registered) | fusion-agnostic in principle; CIC-branch **unmeasured**; Ewing-proxy P1 | **F5** / R0 | **`UNEXAMINED` this night** (n17: UNTOUCHED-to-PROTECT, low, via HR-gene suppression in ovarian/paediatric-sarcoma models, PARP-inhibitor not alkylator experiments) | none assignable | no ifosfamide datum; GNE-987 (39090568) adds an osteosarcoma degrader but no DDR/alkylator readout |
| 5 | **BCL-XL degrader DT2216** (NCT06620302 now RECRUITING) | fusion-agnostic in principle; BCL-XL dependency unmeasured on either branch | **F3** / R0 (sarcoma not a registered condition) | **PROTECT-direction by mechanism, low** (carried from n17: lowers an anti-apoptotic brake on an intact-priming phenotype) | ≈ 0.3 | clinical combination is with irinotecan (not an alkylator); platelet-sparing is relative, not absent (41225624, n17) |
| 6 | **RBM39 glue ST-01156** (NCT07197554; Ewing named) | mechanism fusion-agnostic in principle; CIC unchecked | **F2–F3** / R0 | **not callable → `UNEXAMINED`** | none | G2/M arrest without apoptosis in non-sarcoma cells is neither BLUNT nor PROTECT |
| 7 | **UBE3A-dependent coactivation** (43246215; no agent) | `fusion-confirmed only` | F5 / R0 | **`UNEXAMINED`** — no agent exists to have a lens | none | an observation, not a lead with a drug |
| 8 | **Junction ASO · fusion-directed degrader/PROTAC · junction vaccine / CAR-T / TCR-T · MCL1 "re-arm"** | **`fusion-confirmed only`, driver-contingent (≈ 0.36 live, silent on the rest), and needs a *resolved junction*** | **F5 / R0** · MCL1: **no band assigned** (feasibility cell UNMET nights 17–19) | **HOLD — not callable → `UNEXAMINED`** | none | nothing registered; MCL1 cardio-gated by prior anthracycline |
| 9 | **Checkpoint-kinase inhibitors (WEE1 / PKMYT1 / ATR / CHK1) and any degrader/ASO partner** | CCNE1→WEE1 dependency `fusion-confirmed only` (PMID 40760094) | not mine | **`UNEXAMINED` in this file** (Synthetic-Lethality owns the inhibitors) | none | §5 |
| 10 | **EZH2 inhibition** (tazemetostat etc.; carried context only) | n17 | **F5-US / F5-EU**; US *approval* (not merely marketing) of NDA 211723 withdrawn **2026-06-22** (FR doc 2026-12367, 91 FR 37120–37121) → off-label route **closed**; **no EU authorisation ever**; **R4**, biology-silent for efficacy. **openFDA lags the Federal Register.** **Not re-read tonight → `[VERIFY]`** — the lead is re-verifying live | n17: UNTOUCHED / PROTECT-direction low, plus a myeloid-SPM hazard on a different axis | ≈ 0.3 | carried, not re-examined. Marketing vs approval: **approval** withdrawn |

**Counts (10 rows):** **BLUNT-risk: 2** (CDK2 degraders; CDK2 inhibitors) · **PROTECT-direction: 2** (DT2216 low-confidence; EZH2i carried) · **competing / hazard-flag, not nettable: 1** (p300/CBP) · **UNTOUCHED: 0** — no lead earned a clean "untouched" this night · **UNEXAMINED / not callable: 5** (BET degraders this night, ST-01156, UBE3A, the HOLD block, the WEE1 axis). **Rows 3, 4, 5, 10 are carried from n17 and were not re-examined tonight; only rows 1 (re-framed), 2 and 8–9 are new reads.** Every call has confidence ≤ 0.35: no ifosfamide (or activated-analogue) experiment was found for any class by n17, and none was searched for tonight. **A lead that would blunt that response is a hazard however good its mechanism looks.**

---

## 8. Forward Hypotheses

All `Theoretical` or `Mechanistic`; none is evidence. Each concerns a **phenotype's option space and a laboratory design**, never a person, schedule, dose or regimen. No construct is invented: every agent class named is a published construct or registered molecule; the experiments are designs, not proposals to build a new therapeutic.

**[Forward Hypothesis] FH-N20.1 — a CDK2 degrader may *remove* the WEE1 dependence a CIC::DUX4 tumour carries, so "CDK2 degrader + WEE1 inhibitor" is a candidate antagonism, not a presumed synergy.**
*Statement (Mechanistic):* PMID 40760094 reports that CIC::DUX4-driven *CCNE1* up-regulation compromises G1/S, creating replication stress and a WEE1 dependence. If CDK2 is the kinase that converts the CCNE1 excess into that stress, degrading CDK2 should lower the stress and therefore **lower** WEE1-inhibitor sensitivity, rather than add to it — the opposite of the usual "two cell-cycle agents, therefore synergy" expectation, and a prediction that the registered NKT3964/NKT5097 and the checkpoint-kinase inhibitors in §5.3 are mechanistically **not** interchangeable partners.
*Basis:* `[no direct citation; mechanism inferred from the abstracts of PMID 40760094 (CCNE1 → G1/S compromise → WEE1 dependence) and PMID 42334090 (CDK2 degradation reduces Rb phosphorylation, G1/S arrest)]`; the direction is an inference, not a reported result.
*Test (in vitro, design only):* in the patient-derived CIC::DUX4 and CIC::NUTM1 lines of PMID 42972022, plus a non-CIC round-cell control (an Ewing line; and, if available, a BCOR-altered line, because the dependency is fusion-contingent), measure WEE1-inhibitor dose-response after CRBN-glue CDK2 degradation (the PMID 42334090 tool class, matched on residual CDK2 protein) versus CDK2 *inhibition*, concurrent and sequential, with *CCNE1* copy number and expression, RB status and γH2AX recorded. Read-out by a declared synergy model (estimator and thresholds fixed before the run, ADR-0030).
*Falsifier:* WEE1-inhibitor sensitivity is unchanged or increased after CDK2 degradation at matched occupancy (synergy, not antagonism), or the WEE1 dependence in these lines does not depend on CCNE1/CDK2 at all.
*Tag:* `fusion-confirmed only` for the premise (fusion → CCNE1). *Alkylator lens:* CDK2 degradation **BLUNT-risk ≈ 0.35**; WEE1-inhibitor arm **`UNEXAMINED`**. *Why untested:* the CDK2 degraders reached the clinic in 2025–26, and the CIC::DUX4–CCNE1–WEE1 dependency is itself recent.

**[Forward Hypothesis] FH-N20.2 — is UBE3A's *ligase* activity or its *scaffold* presence what CIC::DUX4 needs?**
*Statement (Mechanistic):* PMID 43246215 shows UBE3A binds CIC::DUX4-responsive promoters and that its depletion lowers CIC::DUX4 occupancy and p300-mediated acetylation; the abstract does not say which UBE3A property is required. If the HECT-ligase activity is dispensable (scaffold role), UBE3A is a **protein-complex** dependency whose interface — not an enzyme — would be the object to study; if the ligase activity is required, a substrate of UBE3A at the fusion complex would be the object. Either answer is **fusion-complex-directed without needing a resolved junction** (which separates it from the HOLD block), yet **still `fusion-confirmed only`**.
*Basis:* PMID 43246215 abstract; UBE3A is an E3 ubiquitin ligase by definition. `[no direct citation for either alternative; mechanism inferred from the abstract]`.
*Test:* rescue of UBE3A-depleted CDS cells with wild-type versus catalytically-inactive (active-site cysteine mutant) UBE3A; readouts CIC::DUX4 ChIP occupancy at ETV-family targets, H3K27ac, proliferation, with a p300/CBP-inhibitor arm to ask whether UBE3A loss and p300 inhibition are additive or epistatic.
*Falsifier:* the catalytically-inactive protein rescues occupancy and growth equally (scaffold role: no ligase-directed approach follows), **or** neither rescues (a non-UBE3A artefact of the depletion).
*Why untested:* the finding is days old.

**[Forward Hypothesis] FH-N20.3 — does EP300-selective degradation suffice in CIC::DUX4 sarcoma, as the paralog-dependence precedent in osteosarcoma suggests?**
*Statement (Theoretical):* PMID 42900185 finds EP300 > CBP dependence broadly and uses a selective EP300 degrader (JQAD1); CIC::DUX4 is reported to interact with p300 (PMID 43246215 abstract). If CDS depends on EP300 rather than CBP, a selective EP300 degrader should match the dual agent's effect on the *ETV* programme and MHC-I, with less CBP-paralog liability; if CBP compensates, it should not.
*Basis:* PMIDs 42900185, 40093518 (BT-O2C selectivity aim), 41299516. *Caveat that must travel:* BT-O2C is HAT-directed (iP300w-based) and inobrodib is a bromodomain inhibitor — the transfer gap of `L-V3-IP300W-DOMAIN-MISMATCH`.
*Test:* matched degraders (EP300-selective vs dual) in the imChCDS immunocompetent model of PMID 41299516 and human CDS lines; *ETV1/4/5*, surface MHC-I, growth; a CBP-knockout control.
*Falsifier:* the selective EP300 degrader fails where the dual agent succeeds (CBP compensation), or the two are indistinguishable (no selectivity advantage).
*Alkylator lens:* p300/CBP **HAZARD-FLAG, competing signs (≈ 0.25)** — inherited from §3. *Why untested:* the EP300-selective degrader tools date from 2025–26 and CIC::DUX4 models are few.

**Carried from n17, not re-argued:** FH-A (p300 degrade vs inhibit), FH-B (chronic p300/CBP haematopoietic liability), FH-C (BCL-XL degradation vs persisters), FH-D (split BET/EZH2 dependency by branch), **FH-E** (class × activated-ifosfamide matrix — *now has a sharper member: add the CDK2 degrader to its CDK4/6 arm*), **FH-F** (lesion-versus-liver oligonucleotide exposure with a *non-targeting* control gapmer — no CIC-DUX4 construct is proposed). The June dCBP-1 Forward Hypothesis 2 stays retracted for the reason n17 gave (and `L-V3-DCBP1-SOURCE-SWAP`).

---

## 9. What I could not establish

- **Full text was read for no paper.** Every biology claim is abstract level; **PMC13911213 (43246215) was not opened**, so *which* CDS lines, whether UBE3A ligase activity matters, and the effect sizes are unknown. Entailment/rank scores were not used tonight (`research_models.py` not run); nothing clears a `[VERIFY]` tag by score.
- **Registry coverage is ClinicalTrials.gov only.** CTIS, ChiCTR, JRCT, CTRI, company pipelines, patents, bioRxiv/medRxiv: **not searched**. "None registered" always means *not found in ClinicalTrials.gov by the named searches*. **Term-search recall is demonstrably imperfect** (CIC mentioned only in eligibility text was missed by a term search; a WEE1 × "sarcoma" cross-query returned 0 despite an osteosarcoma WEE1 study).
- **`NCT05252416` (VELA):** TERMINATED, `whyStopped` null — **no attrition class assigned** (night 19's discipline kept). I do not know why it ended.
- **The F3-vs-F4 label for the p300/CBP arm is a lead/human call**, as is whether `L-V3-P300-FEASIBILITY-CLOSED` and `v3-summary-v7.md` §5.1 should be re-worded; I propose wording only.
- **MCL1 feasibility cell: no band assigned and none borrowed** (nights 17–19 unmet; Sim 13 §7's F3–F4 is conditioned on a CIC-class driver and was not derived for that row).
- **CCNE1 copy number in CIC-rearranged tumours / the CIC-DUX4 lines: `UNEXAMINED`**; the NiKang trials' amplification gate cannot be mapped to this tumour class. The expression finding (Sim 41, `n_lines` 3, `n_patients` 2) was taken from the repository, **not re-derived**; **no DepMap/GDSC computation was run** (Sim 52 is the lead's). `TE441T` is neither asserted nor denied to be a CIC-DUX4 line; the labelling resource for any DepMap CIC-DUX4 label (ADR-0032) is not invoked here.
- **No `GSE` dataset is read or relied on** (ADR-0038); `GSE279467` is the siPOLE series, not a fusion knockdown.
- **`NCT05275426` results module: unread** (outside lane; flagged §5.3). `NCT05827614`'s stop reason: unread. `NCT03568656` efficacy by tumour type: unread (carried).
- **EZH2/tazemetostat:** not re-read tonight; the lead is re-verifying. I carry **FDA *approval* (not merely marketing) withdrawn effective 2026-06-22** (FR 2026-12367, 91 FR 37120–37121; "Approval is withdrawn as of June 22, 2026" as re-read by n17), **never an EU marketing authorisation, no "worldwide"**, the `2026-03-09` date **retracted** (Ipsen's *announcement*), and **openFDA lags the Federal Register** — all as `[VERIFY]` pending the lead's live read.
- **Which CDK2 properties NKT3964 / NKT5097 share with the published CRBN-glue tool (42334090):** unknown — no paper names them. Selectivity over CDK1/4/5/9 for NKT3964 is **`[VERIFY]`** (and PMID 42828372 shows degrader selectivity is geometry-dependent).
- **Alkylator-lens calls are inferences from other tumours and other agents** (doxorubicin, PARP inhibitors, cisplatin/etoposide, taxanes); **no class was paired with ifosfamide or an activated analogue in a CIC-like or Ewing-like line in anything I read.** RB, SLFN11 and p53 status of the index phenotype are unmeasured; the cell-state read is itself ~94% *inferred*.
- **Grounding:** `scripts/openmed_ner.py --team v3-protac-aso` **ran, exit 0** on an entity list built from this file (144 TSV rows; models `oncology_detection_superclinical`, `protein_detection_pubmed`, `pharma_detection_superclinical`). **Multi-line spans shifted the columns in some rows** (e.g. `WEE1`, `tazemetostat` land in the `model` column at 0.778–0.918), so a clean-text-column parse recovers 38 of 42 spot-checked terms; **`CIC::DUX4` surfaces only as the fragments "DUX4 sarcoma" (Cancer 0.647) and "DUX4" (protein 0.532)**; `UBE3A` is labelled *Organism* (0.330) by the oncology model and `BP1001-A` only as the fragment `BP1001`. This is a parse and model-coverage limitation, **not** evidence the terms are non-biomedical; **grounding is not fact-checking and not tiering.** File: `protac-aso-grounding.tsv`.

**Red-team pass (one pass, ADR-0017):**
1. *Load-bearing assumption:* that the index phenotype's ifosfamide response depends on **cycling, repair-limited** cells (`CASE-BASELINE.md` §4, inferred). If RB is lost, or the response runs through another route, the CDK2 BLUNT-risk calls collapse and the PROTECT-direction calls lose their DDR rationale.
2. *Disconfirmation searched:* for "CDK2 removal blunts the alkylator response" I looked for the opposite — the *CCNE1-high, G1/S-compromised* state in PMID 40760094 could make CDK2 removal collapse an S-phase these cells depend on, which is a PROTECT/sensitise direction; the abstract-level evidence does not decide it, and I wrote both terms. For the p300/CBP F-band, the disconfirmation (a live solid-tumour p300/CBP study) **was found and changes the wording** (§3).
3. *Alternative outside my lane:* the response may be explained by cell-state/DDR biology (`sims/10`) more than by any agent class here, and PMID 41554678 (n17's flag; **not re-read tonight**) bears on `CASE-BASELINE.md` §8's last row — the lead's call.
4. *Flip test:* if D4 (≈ 0.306) is true, every `fusion-confirmed only` row (rows 1–2 rationale, 7, 8, 9's dependency premise) loses its basis; only the generic-mechanism rows survive, resting on Ewing-proxy P1 evidence with CIC/BCOR branch **unmeasured**. Tagged accordingly; neither D1 nor D4 is reported as leading.
5. *Steer audit:* the brief steered me toward confirming n17's F4 and toward looking for degrader/ASO × WEE1 combinations. I **tested** both: F4 was only half confirmed (and a sentence was contradicted by a live recruiting solid-tumour study); the WEE1 search found **no** degrader/ASO combination, and the one CIC-naming checkpoint-kinase trial turned up in a *different* class (CHK1 inhibitor) than the brief expected. The steer supplied no evidence tier.

---

## 10. PROPOSED REGISTER ROWS (in this file only — I edited no register, ranking, handoff or index)

| Proposed ID | Statement | Tier | Proposed confidence | Independent of prior night? | Kill / revisit criterion | Status |
|---|---|---|---|---|---|---|
| **L-V3-P300-F-BAND-WORDING** | The p300/CBP arm is **not F2** (no sarcoma condition on 7/7 registered p300/CBP studies) and its sarcoma-specific R-reason is **R0**; but the *blanket* **F4** and the sentence *"no open p300/CBP trial in any solid tumour"* are **not supported** — `NCT06785636` (pocenbrodib, mCRPC) is RECRUITING; by the layer's definitions inobrodib/pocenbrodib are **F3**, TT125-802 **F3–F4**, degraders **F5** | — (feasibility fact, no tier) | **0.9** that the registry read is correct; the F-label itself is a **human decision** | **data** (two further registry records read, one with a keyword confirming p300/CBP) — **not** a second night of the same read | a registry read showing a sarcoma condition on any p300/CBP study, or a sponsor statement that pocenbrodib/inobrodib are halted | `OBSERVATION`, perishable from 2026-12-31 |
| **L-V3-CIC-ELIGIBILITY-SEARCH-RECALL** | `NCT05275426` (LY2880070/CHK1 + gemcitabine; COMPLETED; results posted) lists "CIC-rearranged sarcoma" in a pilot cohort's eligibility; a ClinicalTrials.gov **term** search for "CIC-rearranged" does not return it; therefore *"BTX-A51 is the only registered trial naming CIC-rearranged sarcoma as an eligible target"* is false and CIC-trial inventories built from term searches under-count | `Established` as a registry fact | **0.9** | **method** (condition-regex scan vs term search) | a registry-wide eligibility-text scan (not done here) returning a different count | `OBSERVATION` |
| **L-V3-CDK2-DEGRADERS-REGISTERED** | The first registered CDK2-axis degraders are **NKT3964** (`NCT06586957`, CDK2) and **NKT5097** (`NCT07029399`, CDK2/CDK4), both RECRUITING, CCNE1-amplification-gated, **no sarcoma condition**; no peer-reviewed paper names either; the CIC::DUX4 literature describes CCNE1 *up-regulation* not amplification, and CCNE1 copy number in this tumour class is `UNEXAMINED` | `Clinical-Trial` (molecule) / `Theoretical` (this phenotype) | **0.9** (registry) / **0.3** (relevance) | **data** | NKT-compound publication; CCNE1 copy-number data in CIC-rearranged tumours | `OBSERVATION`; alkylator call **BLUNT-risk ≈ 0.35** |
| **L-V3-CDK2-REGISTRY-ATTRITION** | Three CDK2-axis programmes closed at the registry level with **no efficacy or safety cause stated** (VELA `NCT05252416`: no stop reason; NKT3447: "portfolio reprioritization"; PF-07224826: "business considerations … not due to specific safety reasons") | — | **0.9** that the records say this | **data** | any of the three sponsors publishing a stop reason | `OBSERVATION` — ⚠ **not R1/R2; carries no negative biology** (ADR-0013) |
| **L-V3-NO-DEG-ASO-CHECKPOINT-COMBO** | In a 240-study union of registered WEE1/PKMYT1/ATR/CHK1 studies, **no** degrader, glue, ASO or siRNA is co-registered; the only BET-class pairing is an inhibitor (`NCT05950464`); the WEE1-axis degrader/ASO question is `UNEXAMINED`, **not** `UNSUPPORTED` | — | **0.75** (recall limited) | **data** | a degrader/ASO × checkpoint-kinase registration, or a wet-lab WEE1/PKMYT1/CHK1 degrader paper | `OBSERVATION` — searched: ClinicalTrials.gov (named lists), PubMed (named queries); not searched: other registries, preprints, patents, pipelines |
| **L-V3-UBE3A-COACTIVATOR** | **PMID 43246215**: UBE3A is a CIC::DUX4-associated coactivator essential for CDS cell proliferation and migration; its depletion reduces fusion occupancy and p300-mediated acetylation | `Preclinical-Cell` | **0.6** that the abstract is correctly represented; **0.0** on any therapeutic implication | **data** (new source) | full text showing the finding is non-CDS-specific or cell-line-limited | `EXPLORING`; **`fusion-confirmed only`**; FH-N20.2 |
| **L-V3-NCT06620302-STATUS** | `NCT06620302` (DT2216 + irinotecan, COG) now reads **RECRUITING**, submit 2026-12-15 (n17: ACTIVE_NOT_RECRUITING, submit 2026-12-03); sarcoma not a registered condition | — | **0.95** | **data** (status refresh) | — | `OBSERVATION`, perishable |
| *(housekeeping)* | `NCT07749586` ARV-6723 = **HPK1/MAP4K1** PROTAC (registry keywords); `NCT06586957` NKT3964 = **CDK2 degrader** (registry title); `NCT07244835` DEG6498 target **`[VERIFY]`** (BRAF-mutation keyword only) — closes three of n17's "target not stated" items | — | 0.9 | **data** | — | `OBSERVATION` |

---

## 11. Method log

- **Registry reads (ClinicalTrials.gov API v2, `curl`/Python `urllib`, no MCP connector, `search_by_eligibility` not used), 2026-12-30 05:29–05:35 UTC.** Individual `studies/<NCT>` reads: NCT06403436, NCT04068597, NCT03568656, NCT05252416 (05:29Z); NCT07029399, NCT06586957, NCT06264921, NCT05905341 (05:30Z); NCT04196257, NCT01591356, NCT07583914, NCT06579196, NCT02736565, NCT03495921, NCT02983578 (05:31Z); NCT06785636, NCT05488548, NCT07772024, NCT07096778 (05:32Z); NCT06620302, NCT07197554, NCT07749586, NCT07244835 (05:35Z). Eligibility-text reads (subtype only): NCT05275426, NCT05071209, NCT04833582, NCT07029399, NCT05950464, NCT06586957, NCT06264921, NCT07749586, NCT07244835, NCT06620302, NCT06785636, NCT05488548. **Search reads:** PROTAC; degrader; four degrader-target lists; ASO / siRNA / oligonucleotide × cancer and × sarcoma; the 240-study checkpoint-kinase union; CIC-named conditions and term search. **`NCT05378425` was not re-verified (instruction).** Sims 44/45/46/47/49 not re-run.
- **PubMed (live, `scripts/pubmed_fetch.py`, exit 0 each):** pools `cic_deg` 71, `cic_all` 252, `cdk2deg` 200, `betdeg` 18, `p300deg` 200, `wee1deg` 200, `wee1cic` 8, `wee1sarc` 56, `wee1prot` / `pkmyt1prot` / `chk1prot` / `atrprot` / `ccne1aso` 100 each, `ube3a` 4, and a 23-PMID `[uid]` verification pool (23/23 resolved). **Every PMID printed in this file is in one of these pools.**
- **Estimators / free choices (ADR-0030):** *no numerical contrast, aggregate or threshold was computed in this file.* Every number is a registry field or a figure quoted from an abstract with its system stated. "7 of 7", "0 of 240", "23/23" are **counts of records read**, not statistics; the 240-study union is by name-list `query.intr` and is not a systematic review.
- **Not done, by instruction:** no DepMap/GDSC computation; no `.claude/` write; no commit/add/push; `handoff/HANDOFF.md`, `leads-register.md`, `findings-ranking.md`, `sims/00-INDEX.md`, `v3-summary-v7.md`, `v7/clinical-experimental.md` untouched; nothing under `sims/`.

---

## 12. Bibliography (all returned by NCBI this session via `pubmed_fetch.py`; abstract read, full text for none)

**CIC-direct:** 43246215 (new) · 34642317 · 40093518 · 41299516 · 42972022 · 28404587 · 32788348 · 40760094
**p300/CBP:** 42900185 (new to repo) · 42911688
**CDK / degraders:** 42334090 · 42622017 (editorial) · 42828372 · 42509556 · 42462624 · 39090568 · 41225624 · 42599162
**Checkpoint-kinase pointers (not mined):** 41651400 · 42975919 · 43079954
**Delivery / landscape:** 40422237 · 43248194 · 25666165
**Carried by identifier from n17 without re-fetch tonight (named only; n17 fetched them):** 42702301 · 32109375 · 41554678 · 33049208 (method lesson)
**Registry:** every NCT in §2, §4, §5 (read 2026-12-30 05:29–05:35 UTC). Regulatory facts (tazemetostat) are carried from n17's Federal Register read and are **`[VERIFY]`** pending the lead's live check.

*Clinical / Experimental — not naturally achievable; for awareness only. Research and hypothesis generation, not medical advice. Experimental/failed/approved status is as stated per entry (no entry here is approved for this phenotype). Nothing here applies to, or evaluates, any individual's care, regimen, dose or timing; such questions belong with the treating oncologist and hospital pharmacist, who hold the full medication list, organ function, cycle timing and the authority to act. **A registered trial is a registry fact, never an access route — eligibility is determined by that trial's investigators.** Revisit when: a CIC-DUX4 junction is resolved by long-read sequencing; `NCT05275426` results are read; the 43246215 full text is read; any BET, p300/CBP or EZH2 degrader is registered; NKT3964/NKT5097 data are published or CCNE1 copy number is measured in CIC-rearranged tumours; the lead's live tazemetostat re-read lands.*
