# V1 Supplement / Literature Specialist — Night 20 (run N=20), 2026-12-30

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis, NOT about any
> individual.** Unit of analysis is a **disease phenotype** (`SCOPE.md`, normative). Nothing here assesses
> anyone's regimen, produces a dose, frames a compound as helping / neutral / harmful **for a person**, or
> says when to start, stop, delay, substitute or sequence anything. Published trial doses appear **in prose
> only, as what a study administered.** Any "consult oncologist" line below is routing, not advice.

**Summary:** (A) the **G1 / G1-S arrest-hazard class generalised** — which supplement-class compounds have
molecularly-resolved arrest evidence, at what concentration, against achievable plasma; and whether any
experiment joins them to an alkylator or other S-phase-dependent cytotoxic; (B) **what peer-reviewed sources
say about `CDKN2A/B` in CIC-rearranged / undifferentiated round-cell sarcoma**, with one preprint used only
as a prompt. **Deliberately excludes:** everything night 18 closed (§3 phenotype lens, §3a
`L-V1-POLYPHENOL-EXPOSURE-DROP`, §3b, §3c piperine per-enzyme, curcumin→cyclophosphamide PMID 12097302,
`L-V1-POLII-THROTTLE`); any new computation; any drug-sensitivity leg; compounds whose arrest evidence I did
not read this session (listed in §A6, not called).

**Confidence: medium.** Every PMID below was resolved live against NCBI E-utilities on 2026-12-30 and its
abstract (several its PMC full text) read; but most Part A joint-experiment evidence is **abstract-level, one
laboratory per compound, in non-sarcoma cell lines or rodent tumours**, and Part B is a literature that is
mostly **silent** rather than affirmative.

**Case framing:** driver unresolved — D1 cryptic CIC-DUX4 **0.311** ≈ D4 phenocopy **0.306**, overlapping 90%
CIs (Sim 13); no P0 anchor (`CASE-BASELINE.md` §5a). Phenotype = chemo-responsive, cycling, repair-limited /
SLFN11-competent, intact apoptotic priming. Reading of calls: **BLUNT** = predicted to reduce alkylator-induced
tumour kill; **PROTECT** = predicted to preserve or *enhance* it; **UNTOUCHED** = no route found (`*` = absence
of evidence, a coverage state); **UNEXAMINED** = the axis was never examined — kept separate from
**UNSUPPORTED** = examined, evidence not there.

---

## 0. The two answers, first

**Part A — the honest answer is "the class is NOT empty, the sign is NOT what the hazard framing predicts, and
the concentrations almost never reach the arrest range."**

1. **Arrest-imposing supplement-class compounds with molecular resolution exist** — EGCG, resveratrol,
   silibinin, berberine, fisetin, lycopene — each shown to arrest tumour cells in G1 via **p21/p27 induction
   and/or loss of cyclin D/E–CDK2/4/6 activity**, at **10–200 µM in vitro**. Against human plasma the gap is
   **~175× (EGCG), ~200–20,000× (berberine), ~5–690× (silibinin), 0.4–21× (resveratrol, one extreme single
   exposure)**; fisetin, lycopene, calcitriol **not computable** (§A2).
2. **Experiments joining a supplement-class compound to an alkylator or other S-phase / DNA-damaging
   cytotoxic DO exist — I read ~17 — and the directions are MIXED, not "arrest ⇒ antagonism".** The three
   *in vivo* cyclophosphamide combinations with an arrest-class compound (calcitriol, fisetin; DIM listed but
   not counted) **all enhanced** the tumour effect; the *in vivo* **blunting** results are **curcumin→CP
   (ROS/JNK mechanism, not arrest)** and **genistein→cisplatin (ER-context, not arrest)**. The one body of work
   that actually tests **S-phase-dependent drugs** (methotrexate, 6-mercaptopurine) found polyphenols
   **antagonised** them (PMID 29285220) — real signal, **wrong drugs for this backbone**.
3. **No experiment holds G1 arrest fixed as the manipulated variable, quantifies it in the same system, and
   reads out alkylator kill in a round-cell sarcoma.** That cell of the matrix is **empty** (§A4).
4. **Drug-grade arrest (palbociclib) shows the sign is schedule- and RB-dependent**: simultaneous = antagonism,
   sequential-with-washout = synergy (also in RB-positive sarcoma lines, with doxorubicin), RB1-null cells not
   protected (§A3). So **no single sign can be assigned to "G1 arrest + S-phase cytotoxic"**.

**Part B — the literature is mostly SILENT on `CDKN2A/B` in CIC-rearranged sarcoma, and where it speaks it
does not contradict the lane.** No peer-reviewed source reports recurrent `CDKN2A/B` deletion, methylation or
p16 loss as a CIC-DUX4 feature; the genomic series report a **low secondary-variant burden**; **one case**
(Lazo de la Vega 2016, PMID 27664537) carried a **two-copy `CDKN2A` loss** with a `TP53` mutation. By
contrast `CDKN2A` homozygous deletion is a **recurrent Ewing and BCOR-rearranged** event (6–32% / frequent) —
so the question is mildly **driver-informative, not driver-decisive**. **Agree / disagree / silent: agree by
silence and by low variant burden; one n=1 counter-instance; no locus-specific methylation or p16-IHC data
exist that I could find.** The GIST preprint adds nothing here (§B1).

---

## PART A — the arrest-hazard class, generalised

### A1. Which supplement-class compounds have molecularly-resolved G1/G1-S arrest, and what did it take?

All **`Preclinical-Cell`**. Directness: **P3–P4** (non-sarcoma cell lines; no CIC-DUX4, no round-cell line).
"Resolution" = how far the molecular mechanism was taken.

| Compound | Cell line (as published) | Arrest read | Molecular resolution | In-vitro concentration | PMID |
|---|---|---|---|---|---|
| **EGCG** | MCF-7 (breast) | G1; Rb hyper→hypophosphorylated; release from aphidicolin stays G1 | cell-free **CDK2 and CDK4 kinase inhibition**; p21 ↑ (tracks p53), p27 ↑; cyclin D1/E slightly ↓ | **30 µM** | 10462699 |
| **Resveratrol** | A431 (epidermoid) | G1 then apoptosis | **p21/WAF1 ↑**; cyclin D1/D2/E ↓; CDK2/4/6 protein and kinase activity ↓ — i.e. D–CDK4/6 **and cyclin E–CDK2** | **1–50 µM, 24 h** | 11350919 |
| **Silibinin** | DU145, 22Rv1 (prostate) | G1 | **p21 and p27 induction is *necessary*** — siRNA reverses the arrest; mechanism = ↑ protein half-life via **Skp2 loss** (p27 Thr187) | **50–100 µg/mL (≈104–207 µM)** in PC3 (MW 482.4); DU145/22Rv1 concentrations not in abstract | 17938263; 16205633 (G1 **and** G2-M via distinct circuitries; cyclin D1/D3/**E**, CDK2/4/6 ↓, Kip1/Cip1 ↑) |
| **Berberine** | DU145, PC-3, LNCaP | G1 then caspase-3 apoptosis | cyclin D1/D2/**E** and **CDK2/4/6** ↓; p21 and p27 ↑; more CDKI bound to CDK | **10–100 µM**, 24–72 h | 16505103 |
| **Fisetin** | LNCaP (also 22Rv1, PC-3) | G1 | cyclin D1/D2/**E** and **CDK2/4/6** ↓; p21, p27 ↑; separately a **CDK6 co-crystal ligand** | **10–60 µM**, 48 h | 18359761; 17387141 |
| **Lycopene** | breast and endometrial lines | G1 (serum-release) | cyclin D1/D3 ↓; **p27 retained in cyclin E–CDK2 complexes**; pRb phosphorylation ↓; CDK4 and CDK2 activity ↓ | not in abstract `[VERIFY]` | 11423993 |
| **Calcitriol** | **RD rhabdomyosarcoma** | **S-phase fraction ↓**, p15INK4b ↑ — but **p21 *down***, then apoptosis at 72 h | the only **sarcoma** line here; **not** the canonical p21-up arrest; outcome is apoptosis, not reversible arrest | not in abstract | 35710090 |

**Two cautions that matter for the next sections.** (i) **Phase of arrest is context-dependent**: silibinin
gives G1 *and* G2-M via different circuits (16205633); quercetin/apigenin gave **S-phase accumulation** in
leukaemia lines (31360305); resveratrol gave G1 in A431. "This compound is a G1 arrester" is a
**cell-line statement, not a compound property.** (ii) **Every compound above lowers cyclin E and/or CDK2
activity** — the complex Okimoto 2019 (**PMID 31329165**) showed CIC-DUX4 tumours depend on (CCNE-CDK2
dependence) — **so the arrest mechanism and the dependency axis are the same axis.** That raises the
*mechanistic* interest and the *hazard* in one move, **but only at the concentrations in §A2.**

### A2. Concentration-mismatch verdicts (plasma, not dose)

Human anchors are **phase I / PK studies (`Clinical-Trial`)**; the in-vitro side is `Preclinical-Cell`.
"Total" plasma is not free plasma; free fractions were **not** read except where stated.

| Compound | Effective in vitro | Human plasma anchor (as published) | Gap | Verdict |
|---|---|---|---|---|
| **EGCG** | **30 µM** (G1, MCF-7) | EGCG **77.9 ± 22.2 ng/mL (≈0.17 µM)** after a single 20 mg tea-solids/kg dose in 8 subjects; EGCG "mostly present in the free form" (**PMID 12376503**, Lee 2002). Higher-dose phase I (200–800 mg EGCG) exists — AUC reported, **Cmax in µM not in abstract** (11205489; 12960117: free-EGCG AUC ↑ >60% after 4 weeks at the highest bolus schedule) | **~175×** | **MISMATCH**; the 800 mg-class Cmax **not read** → gap is an upper-intake-unknown |
| **Resveratrol** | **1–50 µM** (G1, A431) | parent resveratrol **peak 2.4 µM (539 ± 384 ng/mL)** after a **single 5 g** dose, n=10; conjugates 3–8× higher; rapid urinary excretion; the paper itself states in-vitro chemopreventive effects need ≥5 µM (**PMID 17548692**) | **0.4–21×** | **The only compound whose lowest effective concentration is touched** — **transiently, at a single pharmaceutical-scale exposure, as total (not free) plasma.** Dietary: not reached |
| **Silibinin** | **≈104–207 µM** (PC3) | plasma **0.3–4 µM** at the 360–1,440 mg/day (silipide, 7 days, colorectal-cancer patients) **(16675592)**; **peak 19.7 µM / trough 1.2 µM** at **13 g/day silybin-phytosome** (**20127732**), prostate tissue only **496.6 pmol/g**; colorectal tissue 20–141 nmol/g (16675592) | **~5× (single transient peak) to ~690× (low end)** | **MISMATCH** systemically; **gut-confined tissue** reaches range — irrelevant to a lung/soft-tissue tumour |
| **Berberine** | **10–100 µM** | Cmax **1.67 ng/mL (≈5 nM)** standard vs **15.8 ng/mL (≈47 nM)** enhanced formulation, n=10 (**38004546**) | **~210× to ~20,000×** | **MISMATCH — the widest gap** |
| **Fisetin** | 10–60 µM | **no human PK study found** (searched) | — | **NOT COMPUTABLE — `[NOT ESTABLISHED]`** |
| **Lycopene** | `[VERIFY]` | plasma/tissue not verified tonight | — | **NOT COMPUTABLE** |
| **Calcitriol** | concentration not in the RMS abstract | **6.21 ± 1.99 ng/mL (≈14.9 nM) total** after a single **165 µg** oral DN-101 dose; weekly MTD **45 µg**, DLT = hypercalcaemia (**16278401**; **17066293**) | free fraction **not read** | **NOT COMPUTABLE**; any systemic exposure is **calcaemia-capped** by construction |

**Pattern:** for four of five computable compounds, **systemic G1 arrest by the supplement-class mechanism is
concentration-bounded** at 10²–10⁴×. Silibinin and resveratrol are the two where a transient peak at an
extreme single exposure approaches the range, and both are total-not-free. **The mismatch that bounds the
benefit bounds this hazard by the same factor** — the symmetry night 18's FH-18.2 stated for curcumin,
reproduced across the class.

### A3. The class precedent that sets the sign: drug-grade G1 arrest (`Preclinical-Cell`, one `Preclinical-Animal`)

Because supplement-grade arrest rarely reaches range, the *sign question* is best read off **pharmacologic**
arrest, where it is controllable.

| Finding | System | Direction | PMID |
|---|---|---|---|
| Transient **palbociclib** arrest + washout gave **near-complete protection** from gemcitabine and SN-38 | murine gut organoids; **RB1-mutated cancer cells were NOT protected** | arrest ⇒ **protects the arrested, RB-competent cell**; **RB-null tumour cells escape the effect** | 37266562 |
| **Simultaneous** palbociclib + cisplatin: no benefit; **palbociclib 48 h → washout 48 h → cisplatin**: ↑ apoptosis, ↑ γH2AX; **RB-dependent** | MDA-MB-231 (TNBC), RB-knockdown and RB-overexpressing controls | **schedule-dependent**: concurrent = additive/antagonistic, sequential-with-release = **synergy** | 33061853 |
| Simultaneous palbociclib + paclitaxel **antagonistic**; sequential **superior** | RB+ TNBC lines | same pattern | 31506466 |
| Palbociclib G1 arrest **poised RB-positive *sarcoma* cells (SK-LMS1, HT-1080) to be more sensitive to S–G2 agents — doxorubicin and the WEE1 inhibitor AZD1775**; reversible within 6–24 h; WEE1i synergy replicated in SK-LMS1 xenografts and RB+ leiomyosarcoma PDX | soft-tissue sarcoma | arrest-then-release **sensitises** | **28619757** |
| Cyclotherapy framework: effect is **context-dependent**; determinants are tumour sensitivity to the arrester, cycle-dependence of the toxicity, phase-specificity of the partner; RB1 loss and scheduling decisive | review | — | 42335582 |

**Reading:** "G1 arrest + S-phase cytotoxic" has **at least three outcomes in published experiments** —
(i) *protection of the arrested cell* (RB-competent), (ii) *antagonism when concurrent*, (iii) *synergy when
arrest is released first* — **and a fourth non-effect in RB-null cells.** The hazard as written in the lane
("CDK4/6i G1 arrest impairing a cytotoxic response", salvage-0001 S-A3) is **the first two outcomes only.**
It should be stated with its schedule- and RB-contingency.

### A4. Is there ANY experiment joining a supplement-class compound to an alkylator or other S-phase-dependent cytotoxic?

**Yes — about seventeen read tonight; none in a round-cell sarcoma; none with arrest fixed as the variable.**
Night 18's "no replication in either direction" for 12097302 stands **for that exact result**, but the
**class** is not empty. **All are `Preclinical-Cell` or `Preclinical-Animal`, almost all abstract-level.**

**Blunting / antagonism**

| PMID | Compound (arrest status) | Partner | System | Stated mechanism | Caveat |
|---|---|---|---|---|---|
| 12097302 | curcumin (arrest **not** its stated mechanism) | **cyclophosphamide** (+ mechlorethamine, DOX, camptothecin in vitro) | breast, **in vivo** | **ROS scavenging + JNK blockade** | *night 18 — cited, not redone;* the blunting is **redox, not arrest** |
| 34838996 | genistein (G2/M in other work; **not G1**) | **cisplatin** | ER+ breast xenograft, ovariectomised nude mice; tumour tissue 0.27 nmol/g at 5 mg/kg/day | blocked CIS-induced growth inhibition and apoptosis | **ER-context**; authors say exposure comparable to human dietary — **the only item here where the concentration mismatch does NOT protect** |
| 28877739 | estradiol, genistein, daidzein, s-equol | cisplatin, **lomustine (alkylator)**, vincristine | D283 Med medulloblastoma, in vitro | ER-β-mediated cytoprotection | needs ER-β; **ER status of this tumour is UNEXAMINED** |
| 29285220 | quercetin, apigenin, emodin, rhein, cis-stilbene | **methotrexate, 6-mercaptopurine (S-phase-dependent)**; 5-FU mixed | leukaemia lines + normal CD34+/CD133+ HSC | polyphenols **antagonised MTX/6-MP S-phase arrest and apoptosis**; ↓ DNA damage, ↑ glutathione | the closest test of the *S-phase-drug* hypothesis; **one laboratory**; **wrong drugs for VDC/IE**; polyphenol concentrations not extracted |
| 20521268 | resveratrol | **taxol, vinblastine** (M-phase) — **cisplatin NOT blocked** | 5637 bladder | prevented entry into mitosis; **pre-treatment then taxol = synergy** | M-phase drugs; the one **arrest-mediated** antagonism, **schedule-reversible**; DNA-crosslinker unaffected |
| 31360305 | same five polyphenols | cisplatin, **cyclophosphamide, chlorambucil** | lymphoid + myeloid leukaemia + normal HSC | in **normal HSC all polyphenols antagonised all alkylators**; some myeloid antagonism (emodin, rhein, cis-stilbene) | normal-tissue effect — **not counted as PROTECT for tumour** |

**Enhancement / synergy**

| PMID | Compound (arrest status) | Partner | System | Note |
|---|---|---|---|---|
| **9462723** | **calcitriol (topical)** | **cyclophosphamide** | EMT-6 mammary, **in vivo** | pre-treatment **augmented** CP's antitumour effect and reduced alopecia; **arrest not measured in the abstract** |
| 18188568; 17970085 | vitamin D **analogues** (not supplements) | cyclophosphamide, cisplatin, DOX | 16/C, 4T1, LLC mice | CP effect ↑ in 16/C and 4T1; **no benefit at low doses in LLC with DOX+CP**; analogues are drugs → **listed, not counted** |
| **21069336** | **fisetin** (G1: 18359761) | **cyclophosphamide** | Lewis lung carcinoma mice: 92% TGI combined vs 67% / 66% alone | mechanism **antiangiogenic**; fisetin IC50 59 µM (LLC); human PK none |
| 36989898 | DIM (**class membership NOT verified tonight**) | cyclophosphamide | Ehrlich carcinoma mice | potentiation via caspase-3, ↓ MMP-2/9; **not counted as a class member** |
| 14707277 | genistein (G2/M) | **CHOP (CP + DOX + VCR)** | DLCL SCID xenograft; genistein *then* CHOP: log10 kill 2.6 vs 1.2 | NF-κB inhibition, G2/M arrest |
| 24229684 | curcumin, 30 µM | MTX, DDP, ADM, **ifosfamide**, epirubicin | **osteosarcoma** MNNG/HOS/MTX, in vitro + xenograft | **P-gp** down-regulation; a **sarcoma** and **ifosfamide**, opposite sign to 12097302 — and 30 µM is unreachable |
| 31360305; 27551472 | quercetin, apigenin (S-phase accumulation, not G1) | alkylators; **DOX, etoposide** | lymphoid leukaemia lines | synergy tracked **glutathione depletion + DNA damage**; one laboratory |
| 23522185 | resveratrol | **temozolomide** | glioma | **abrogated the TMZ G2 arrest** → mitotic catastrophe, senescence — arrest *removal* sensitises |
| 26100134 | EGCG (p21 ↑) | cisplatin | 8 biliary lines | **synergy in 5, antagonism in 2** — heterogeneity within one study |
| 37596331; 42198233; 41898155; 19236381 | curcumin | melphalan, melphalan, etoposide, cisplatin/oxaliplatin | breast, **retinoblastoma (RB1-null)**, ovarian | synergy; cell-cycle phase **not** the identified mechanism |
| 11293263; 15507846 | genistein | cyclophosphamide | LL2, B16, 16/C mice | **mixed**: fewer lung colonies but **higher primary recurrence** (80% vs 67%); another paper: **growth stimulation** |

**What this table says, and the discipline on reading it.**

- **Publication bias is certain**: synergy is what gets written up. The *in vivo* positive results for
  calcitriol and fisetin are **single-laboratory, abstract-level**, in murine tumours with intact immunity or
  non-round-cell histology.
- **The compounds I can *call* arrest-class (EGCG, resveratrol, silibinin, berberine, fisetin, lycopene,
  calcitriol) have almost no *alkylator* experiment where arrest was the read**: fisetin→CP (antiangiogenic),
  calcitriol→CP (arrest not in abstract), resveratrol→cisplatin (no effect), EGCG→cisplatin (5/8 synergy).
  **Silibinin, berberine and lycopene × cyclophosphamide/ifosfamide/melphalan: nothing found in the in-vivo
  query; the in-vitro silibinin and berberine hits are cisplatin/temozolomide only and abstracts were NOT
  read.**
- **The two best-evidenced blunting routes for supplement-class compounds are NOT arrest**: redox/JNK
  (curcumin) and ER signalling (genistein), plus night 18's absorption route. **That is a V2 / host-biology
  finding, not a V1 cell-cycle finding.**

### A5. Phenotype lens, per candidate (mandatory)

Subtype = chemo-responsive; cells must be cycling for the alkylator CR; **a compound imposing arrest in such a
tumour is a HAZARD however good the mechanism looks.** Calls are **mechanism-predicted from the table above,
never measured in this tumour.**

| Compound | Alkylator limb (CP / IFO) | Basis for the call | Conf. | Chemo screening line (sources named) |
|---|---|---|---|---|
| **EGCG** | **UNTOUCHED\*** on the arrest axis (concentration-bounded ~175×); **UNEXAMINED** for CP/IFO/mafosfamide; *night 18's BLUNT (exposure, oral agents) is unchanged and not re-opened* | arrest only at ≥30 µM; cisplatin synergy 5/8 | **0.80** that arrest is not reached systemically | **CYP3A4:** not screened tonight · **P-gp:** not screened tonight · **ROS-axis:** class (night 18) · **Other:** intestinal OATP1A2 inhibition **(exposure-LOWERING; oral agents only — oral etoposide remains the open cell)**, PMIDs 29480324, 35678032, 43009441 *carried from n18, not re-read* |
| **Resveratrol** | **UNEXAMINED** (no CP/IFO/mafosfamide experiment); nearest alkylator-like data **split**: TMZ sensitised (23522185), cisplatin **unaffected** (20521268) | the **only** compound whose lowest effective concentration is touched, **transiently at a 5 g single exposure** | **0.45** (wide: mixed signs, no CP/IFO data) | **CYP/UGT:** stereoselective P450/UGT interaction work exists in human liver microsomes (**34575495, title-level — direction/magnitude NOT read**) · **P-gp, ROS-axis:** not screened |
| **Silibinin** | **UNEXAMINED** | strongest mechanistic resolution (p21/p27 **necessary**, Skp2); transient peak 19.7 µM at 13 g/day vs ≥104 µM; prostate tissue 497 pmol/g | **0.60** that systemic arrest is not reached | **CYP:** silymarin/silybin interaction with CYP2C9/2C19/2D6/3A4 and mechanism-based hepatic enzyme effects exist (**33706132; 25587127, title-level — NOT read**) · **P-gp:** not screened · **Safety:** hyperbilirubinaemia in 9 of 13 patients at 2.5–20 g/day (17077998) |
| **Berberine** | **UNTOUCHED\*** (concentration-bounded 200–20,000×) · **UNEXAMINED** for alkylators | widest gap in the table | **0.85** | **CYP:** PXR-mediated CYP3A4 up-regulation (**41199315, title-level**); quasi-irreversible CYP2D6 inhibition (32987920); a human goldenseal–midazolam interaction study exists (**37541764, title-level — NOT read**); human berberine metabolism depends on CYP2D6 (**39488825**) · **P-gp:** not screened |
| **Fisetin** | **PROTECT (candidate — enhances) in one mouse model, mechanism antiangiogenic not arrest**; **UNEXAMINED** for arrest | 21069336, single laboratory; **no human PK** | **0.20** | **CYP:** selective CYP2C8 inhibition in human liver microsomes (**29454704, title-level**) · **P-gp, ROS-axis:** not screened |
| **Lycopene** | **UNEXAMINED** all limbs | arrest evidence p27/cyclin E–CDK2 is directly on the CCNE axis; no concentration or PK read | — | **CYP/P-gp:** in-vitro HLM / Caco-2 work (**29322841, title-level**); rat CYP3A ↑ (32016858) |
| **Calcitriol / vitamin D** | **PROTECT (candidate — enhances), `Preclinical-Animal`, topical, mammary**; in the RMS line the outcome was apoptosis not arrest | 9462723; 35710090 | **0.25** | **CYP3A4 / MDR1 induction in vitro** (PMIDs 36736464, 35184385 *carried from n18, not re-read*); systemic exposure **calcaemia-capped** (17066293) |
| **Curcumin** | **BLUNT (in vivo, ROS/JNK)** — *night 18, not redone* | 12097302; **but 24229684 (osteosarcoma, ifosfamide) is opposite in sign and at 30 µM** | night 18's | *night 18* |
| **Genistein** | **UNEXAMINED** for CP/IFO in ER-negative contexts; **BLUNT-capable in an ER+ in-vivo setting** (cisplatin, 34838996) | **ER-context-dependent**; arrest is G2/M, not G1 | **0.30** that it transfers to an ER-negative round-cell tumour | **ER status of this tumour: UNEXAMINED** |
| **Quercetin / apigenin** | **PROTECT (candidate) in lymphoid lines; BLUNT in the S-phase-antimetabolite arm** | 31360305, 29285220 — one laboratory, glutathione-mediated | **0.25** / **0.40** | *night 18 coverage list: UNEXAMINED* |

**Every supplement entry ends:** *consult oncologist before starting — possible interactions with
cyclophosphamide, ifosfamide (CYP-activated prodrugs), vincristine, etoposide and doxorubicin (CYP3A4 /
P-gp substrates).* This is **routing, not an assessment**: the oncologist and hospital pharmacist hold the
full medication list, organ function, cycle timing and the authority to act (`SCOPE.md`).

### A6. Compounds not called, and why (UNEXAMINED, not UNSUPPORTED)

I did **not** verify, read or call arrest evidence for: **DIM / indole-3-carbinol** (the G1 paper I intended —
the 1998 breast-cell CDK6 result — **did not resolve in the search and is NOT cited**); **melatonin;
vitamin A / ATRA; butyrate; selenium; omega-3; sulforaphane** (G2/M dominant in the V1 file, not read);
**apigenin/luteolin G1** (leukaemia work shows S-phase accumulation instead). **UNEXAMINED coverage.**

### A7. Driver-contingency of the hazard, checked rather than assumed (ADR-0029)

The cyclotherapy logic (42335582; 37266562) is that **arrest protects checkpoint-competent cells and spares
checkpoint-decoupled ones.** This tumour's cell-cycle architecture is **driver-conditional**:

- **Under D1 (and D2) — the CIC-fusion branch:** `CCNE1` is a **direct fusion target** whose upregulation
  **compromises G1/S** (Okimoto 2019, **31329165**; restated in 40760094's abstract and introduction
  as established background, with the dependence on **WEE1** attributed to **Ponce 2022, PMID 35315355**).
  A cyclin E–CDK2-driven G1/S is **less coupled to the CDK4/6–RB axis**, so **CDK4/6-axis arrest should be
  incomplete — the hazard weaker**. The lane's own `RB1` **−1.0023** (δ −0.898, night 18) points the same way
  and is **Mechanistic only** (transcript, one comparator).
- **Under D4 (Ewing-/BCOR-like phenocopy):** RB is typically intact and `CDKN2A` is recurrently *deleted*
  (§B3), so CDK4/6-axis arrest is **available** — the hazard is **larger**.
- **Provenance note, so the chain holds:** `CASE-BASELINE.md` §1 attributes the CCNE1→G1/S→WEE1 finding to
  PMID 40760094. **That paper states it in its abstract, but as work "we and others have defined"; the primary
  sources are 31329165 (CCNE1/CDK2) and 35315355 (WEE1).** Cite the primaries.
- **One datum cutting against "CCNE1-high ⇒ CIC-fusion branch":** cyclin E1 IHC was high in **80% of CIC-rearranged
  (n=5), 61.5% of EWSR1-/CIC-negative "unclassified" (n=13) and 4.5% of Ewing (n=22)** tumours (**38703529**,
  tissue microarray, abstract-level). **Fusion-negative round-cell tumours may share the cyclin-E state**, so
  CCNE1-high is **not a clean D1 marker.** Tiny n; abstract only.

**Call for this section: the arrest hazard is `driver-contingent` — weaker under D1/D2, stronger under D4 — and
RB status is the unmeasured deciding variable.**

---

## PART B — `CDKN2A/B` in CIC-rearranged / undifferentiated round-cell sarcoma

### B1. The preprint, as a prompt only

*CDKN2A/B Deletion Predicts Overall Survival in Gastrointestinal Stromal Tumor*, doi
`10.64898/2026.12.21.26371195`, Europe PMC **PPR1404690**. **Confirmed it exists** (Europe PMC REST,
2026-12-30; first-publication date there is **2026-12-22**, not 12-30). Abstract: **470 GIST patients**,
MSK-IMPACT 2026 freeze; deep deletion in **106 (22.6%)**; HR **3.14** unadjusted, **2.15** adjusted; more
common in metastatic than primary specimens (40.0% vs 13.1%); TP53 and PTEN as comparators not associated.
**Not peer reviewed; GIST is a KIT/PDGFRA-driven spindle/epithelioid tumour, not a round-cell sarcoma; a survival
association is not a dependency.** It supplies **no evidence tier for anything below.** What it did supply is
the *direction to check*.

### B2. What peer-reviewed sources actually report

| Source | What it measured | `CDKN2A/B` finding | Read |
|---|---|---|---|
| **Lazo de la Vega 2016**, *Hum Pathol*, **27664537** (full text, PMC5125884) | **11 FFPE CIC-DUX4 samples from 8 patients**, 409-gene Ion AmpliSeq panel | **No recurrent mutations**; recurrent chr8 gain, **1p loss**. **One case — "atypical morphology" — carried deleterious `TP53` mutation *and* `CDKN2A` two-copy loss** | **the only locus-specific CIC-DUX4 `CDKN2A` loss I found: n = 1**; patient-vs-sample denominator ambiguous |
| **Seligson 2025**, *npj Precis Oncol*, **40542203** (full text) | **39 CIC-DUX4 patients, Tempus xT 648-gene DNA panel** (SNV / indel / CNV) | **27 pathogenic secondary variants in 16/39 (41%)**; **only three genes altered in >1 tumour, notably `ARID1A`**; CDS had the **lowest** secondary-variant frequency of **1,417** translocation-associated sarcomas. **`CDKN2A` is not named in the main text** | **`[VERIFY]` — Supplementary Table 3 not read**, so whether `CDKN2A` is one of the two unnamed recurrent genes, and whether the assay calls homozygous deletions, is **NOT ESTABLISHED** |
| **Tumoroid biobank 2025**, *Nat Commun*, **40841360** (full text) | WGS of Ewing, **CIC::DUX4 (CDS)** and **BCOR-rearranged (BRS)** tumours and tumoroids | **`CDKN2A` homozygous deletions "in various ES samples and one BCOR-rearranged sample"**; CDS: **"no additional oncogenic somatic mutations … except an amplification of MYC"**; "additional recurrent driver mutations are scarce in CIC::DUX4 sarcomas" | **no CDS `CDKN2A` loss reported** — absence-of-mention, **CDS WGS denominator not extracted** |
| **Smith 2015**, *Mod Pathol*, **24947144** | 10 CIC-DUX sarcomas: trisomy 8 in 5/7, **MYC amplification 6/7**, MYC IHC 10/10 | "**p21**, but not MTDH, was differentially expressed compared with Ewing sarcomas" | **direction not in abstract `[VERIFY]`**; no `CDKN2A`/p16 in abstract |
| **Methylation / p16 IHC** | classifier-level methylation of CIC-rearranged sarcoma exists (32155762; 41686231; 39442927) | **no locus-specific `CDKN2A` promoter-methylation result and no p16 immunohistochemistry result for CIC-rearranged sarcoma found** (queries b3/b9 returned no relevant record) | **SILENT** |

**Evidence tier.** These are descriptive human-tissue genomic series; none of the seven tier labels fits an
observational genotype count exactly, so I record them as **`Mechanistic` (descriptive genomics — no
perturbation), flagged as a tier-fit compromise**. **Directness: P0-for-D1/D2 only** (CIC-DUX4 tissue), i.e.
**discounted to the D1+D2 posterior (~0.42), not excluded**; it carries nothing for D4.

### B3. The contrast set — where `CDKN2A` deletion *is* recurrent (and why it matters to D1 vs D4)

| Entity | Finding | PMID |
|---|---|---|
| **Ewing sarcoma** | homozygous deletion **13.8% of tumours / 50% of cell lines** (101 EFT) | 25010205 |
| | **6–32% across 15 clinical studies, median ~16.7%**; 6.7% (12/178) in one public cohort, HR 3.7 for OS; **prognostic meaning disputed** — "landmark studies published in 2014 found no significant survival difference"; **high *expression* of `CDKN2A` was a negative prognostic marker in three datasets** | 40080912 |
| | ctDNA, 347 patients: `TP53` / `STAG2` loss-of-function **and/or `CDKN2A` focal deletion** at diagnosis defined a high-risk subgroup (HR 3.6 EFS, 4.3 OS) — a composite, not `CDKN2A` alone | 42981545 |
| **BCOR-rearranged** | `CDKN2A/B` loss "frequent" in tumoroids/tumours; uterine BCOR sarcomas "frequent CDK4 amplification and `CDKN2A` loss" (title-level) | 40841360; 32156473 |
| **NFATc2 sarcomas (EWSR1- and FUS-)** | array-CGH: recurrent `CDKN2A/B` deletions in the **3 FUS-NFATC2** cases; **no homozygous loss** in the one EWSR1-NFATc2 case studied | 32327700 |

### B4. Does the literature agree with the lane? **Agrees by silence — and the silence has a shape.**

The lane's transcript data: **`CDKN2A` +1.9523** (14 CIC-DUX4 primaries vs 7 EWSR1-NFATc2) and **+0.8821**
(GSE165032 patient-derived models) — *away from deletion on the CIC side.*

- **Agrees:** nothing in the peer-reviewed record reports recurrent `CDKN2A/B` loss in CIC-DUX4; the genomic
  series are uniformly "low variant burden"; the one large DNA series (n = 39) names `ARID1A`, not `CDKN2A`.
- **Disagrees (weakly):** **one** two-copy loss in an atypical-morphology case (27664537, n = 1) — so
  *"never deleted"* is **not** supportable; **"no recurrent deletion reported" is.**
- **Silent:** methylation at the locus; p16 IHC; RB status; any `CDKN2A` functional dependency in a CIC-DUX4
  line.
- **A comparator caveat the literature itself raises, and the lane should price:** Ewing **cell lines** are
  **50% `CDKN2A`-deleted** (25010205) and **FUS-NFATC2 tumours 3/3** (32327700). **A positive Δ against a
  comparator containing deleted tumours is expected whether the CIC side is intact or elevated.** So the
  **sign** of +1.95 / +0.88 is **consistent with "not deleted" but is NOT the test of it.** The test that
  addresses deletion is **absolute `CDKN2A` expression above the detection floor in each of the 14 CIC
  primaries** — executable on data already on disk, not run tonight (no new computation in this brief).
- **And an interpretation the transcript data invite, which I mark `Mechanistic`, not established:** high
  `CDKN2A` with low `RB1` is the **compensatory p16 up-regulation seen when pRB is lost** — shown in
  triple-negative and basal-like breast cancer (**39245040**: diffuse p16 IHC resembles pRB deficiency,
  "compensatory upregulation of p16 occurs due to the loss of phosphorylated pRB-mediated negative
  feedback"; **18782450**: low RB1 mRNA with high p16INK4a). **P3–P4 transfer; breast, not sarcoma.** It
  matches the lane's `RB1` −1.0023 but **does not establish it**, and night 16 had *weakened* `RB1`-lower as a
  branch claim.

**Driver call:** `CDKN2A/B` status is **mildly D1-vs-D4 informative** (a homozygous deletion would favour
Ewing/BCOR-like biology over CIC-DUX4) **but the base rate in D1 is not zero** and **status is UNMEASURED in
this tumour.** **Not fusion-agnostic. Not a dependency claim** — no source I read tests `CDKN2A` function in a
CIC line.

---

## Forward Hypotheses

### `[Forward Hypothesis] FH-20.1` — CIC-DUX4 tumours occupy a p16-high / RB-pathway-uncoupled state in which CDK4/6-axis arrest is incomplete and cyclin E–CDK2 carries G1/S
**Tier: `Mechanistic`/`Theoretical`.** **Statement.** The lane's `CDKN2A` ↑ (+1.95), `RB1` ↓ (−1.00) and `CCNE1` ↑ (+4.82, δ 1.0) are three faces of one state: pRB-pathway functional loss with compensatory p16 and fusion-driven cyclin E, so a CDK4/6 inhibitor (or any CDK4/6-axis arrester) arrests these cells **incompletely** relative to an RB-intact Ewing-like line. **Basis.** Okimoto 2019 (31329165: CCNE–CDK2 dependence); p16-for-RB feedback in other tumours (39245040, 18782450); cyclotherapy: RB-null cells escape palbociclib protection (37266562). **Test.** In a CIC-DUX4 line (`NCC-CDS1-X1-C1` / `NCC-CDS2-C1`, each with an RB-intact Ewing control): EdU/pRB-S807/811 after palbociclib, with p16 and pRB IHC on matched tumour. **Falsifier, stated first: if palbociclib arrests the CIC-DUX4 line as fully as the RB-intact control and pRB is hypophosphorylated, FH-20.1 is dead and the `RB1` −1.0 is a transcript curiosity.** **Why untested:** no CIC-DUX4 palbociclib arrest experiment was found. **Driver-contingent (D1/D2).**

### `[Forward Hypothesis] FH-20.2` — the arrest hazard and the arrest efficacy of the supplement class map onto the cyclin E–CDK2 route, not the CDK4/6 route
**Tier: `Theoretical`.** **Statement.** Of the compounds in §A1, those whose resolved mechanism includes **loss of cyclin E / CDK2 activity** (lycopene: p27 retained in cyclin E–CDK2; EGCG: cell-free CDK2 inhibition; silibinin, berberine, fisetin, resveratrol: cyclin E and CDK2 ↓) would arrest a CCNE1-high CIC-DUX4 line where a CDK4/6-axis-only agent does not — **only at the micromolar concentrations of §A2.** **Test.** Matched-arrest dose–response (equal EdU suppression) of palbociclib vs a selective CDK2 inhibitor vs one §A1 compound **at a defined free concentration, not a dose**, in a CIC-DUX4 line. **Falsifier: if the §A1 compound arrests no more than palbociclib and CDK2-selective inhibition adds nothing, the "same axis" claim is dead.** *A concentration statement about a cell plate; it carries no intake and says nothing about any person.*

### `[Forward Hypothesis] FH-20.3` — arrest-then-release sensitisation is a property of the schedule, and the WEE1 dependency makes this tumour a sharp test of it
**Tier: `Theoretical`.** **Statement.** In RB-positive sarcoma lines palbociclib pre-arrest *sensitised* to doxorubicin and AZD1775 (28619757); CIC-DUX4 cells are WEE1-dependent because CCNE1 over-drives S-entry (35315355). **In a CIC-DUX4 line, a reversible G1 arrest followed by release should synchronise entry into S-phase and enhance pre-activated oxazaphosphorine kill (4-hydroperoxycyclophosphamide or mafosfamide), whereas concurrent arrest antagonises it** — and the effect, if present, should **vanish in an RB-null control.** **Test.** A 2 × 3 schedule matrix (concurrent / arrest → washout → drug / drug alone) × (CIC-DUX4 line, RB-null control), pre-activated drug to avoid the GDSC2 null's hepatic-activation failure (+0.0268, p = 0.858, night 18). **Falsifier: no schedule dependence in the CIC-DUX4 line ⇒ dead.** **An in-vitro design only — not a sequencing statement about any therapy or person (`SCOPE.md`).**

---

## Atypical-Case Notes
- **Everything here is fusion-agnostic *as a pharmacology statement* but driver-contingent *as a hazard
  statement*** (§A7): the arrest hazard is weaker under the CIC-fusion branch (D1 + D2 ≈ 0.42, `CCNE1`-driven)
  and stronger under D4 (RB-intact, `CDKN2A`-deleted-prone). **~5% of clinically CIC-like tumours lack a
  confirmed fusion; the cyclin-E-high state may be shared by them (38703529) — so it should not be read as a
  fusion readout.**
- `CDKN2A` status is **not** a junction-specific or fusion-dependent modality; it is a **tumour-state variable**
  — unmeasured here.

## What I Could Not Establish

1. **The load-bearing assumption (Part D.1):** that *"the arrest class is concentration-bounded"* generalises.
   It rests on **five computable gaps**, and it **fails for a transient peak** (resveratrol 5 g, silibinin
   13 g/day) and for **tissue concentrations** I could not read. **Flip test:** if free tumour concentration of
   any §A1 compound reached its in-vitro range, the hazard would be live — **no human tumour-tissue
   concentration of any compound exists for any sarcoma** (night 18's standing gap).
2. **Disconfirmation (D.2):** the strongest published evidence **against** "arrest is a hazard" is the
   **sensitising / synergy direction** in §A3–A4 — which I searched for as hard as the blunting direction,
   and which dominates the *in vivo* CP rows. **The hazard framing survives only with its schedule- and
   RB-contingency attached.** Publication bias would inflate the synergy rows too.
3. **Alternative (D.3):** the best fit for the two *in vivo* blunting results is **not cell-cycle arrest at all**
   (ROS/JNK; ER signalling; and night 18's OATP absorption route). **Flagged to V2 / host-biology — no new
   vector.** A real mechanism fitting none of V1–V4 would be **ER/nuclear-receptor cytoprotection** (28877739,
   34838996) — it needs ER status of the tumour, which is **UNEXAMINED**.
4. **Steer audit (D.5):** the brief asked "is the class empty?"; I tested that and found it **not empty** — I
   did not confirm the lane's prior of "no replication". The preprint was used **only** to direct a search.
5. **Not read:** full texts for 9462723, 21069336, 14707277, 24229684 and every `title-level` CYP/P-gp PMID;
   silibinin/berberine/lycopene × alkylator **in vitro**; polyphenol concentrations in 31360305 / 29285220;
   `Cmax` for EGCG at the 800 mg level; free fractions of every compound; **PMID 40542203's Supplementary
   Table 3**; Smith 2015's p21 direction; **fisetin PK (none found)**; **I3C/DIM G1 evidence (not located)**.
6. **PMC-only retrievals** can be partial: absence of the word `CDKN2A` in a full text I could fetch is not
   absence from its supplements, and **Lazo de la Vega's** "case 1" is **one** observation.
7. **`CDKN2A` function, methylation and p16 IHC in CIC-DUX4: no source** — `UNEXAMINED`, **not** `UNSUPPORTED`.
8. **No CRISPR in the CIC branch (`n_both` = 0); no CIC-DUX4 palbociclib experiment; RB1 protein/phospho
   status of this tumour UNMEASURED.**
9. **Perishable status:** no regulatory or trial status is asserted in this file. **None carried.**

## Cross-Vector Flags
| To | Flag |
|---|---|
| **V2 / host-biology** | the two *in vivo* blunting results in this class are **redox/JNK and ER**, not arrest — **V2's axis** |
| **V3** | CDK2 and **WEE1** (35315355; 28619757) — V3's CDK/WEE1 thread; palbociclib → doxorubicin/AZD1775 sensitisation in RB+ sarcoma |
| **Orchestrator / lead** | provenance fix for `CASE-BASELINE.md` §1: cite **31329165 + 35315355**, not 40760094; and the **comparator-depletion caveat** on the `CDKN2A` Δ (§B4) |
| **Lead (executable, in silico, no new data)** | per-tumour `CDKN2A` vs detection floor in the 14 CIC primaries — the test the Δ is not |

## Grounding
`scripts/openmed_ner.py --team v1-supplement` **ran**; **22 chemical entities recognised by both models,
confidence 0.82–0.95** (lowest: 6-mercaptopurine 0.819 on one model, 0.944 on the other). **The team's models
are chemical-only — genes, cell cycle terms and tumour entities returned no rows**; grounding is
**not fact-checking and not tiering** (ADR-0024). Exit status was captured through a pipe and is **not
independently confirmed**; output was produced.

**Sources, all accessed 2026-12-30:** NCBI E-utilities (`pubmed_fetch.py`, `efetch` db=pubmed and db=pmc);
PMC ID converter; Europe PMC REST (PPR1404690). *No `research_models.py` score was used.*
