# Sim 49 — does the branch-level *POLE* elevation survive provenance discipline?

**Night 19 · 2026-12-30 · V2 (Compiler Protection) lane · `run_sim49.py`, executed ONCE, exit 0**

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis, not about
> any individual.** The unit of analysis is a disease phenotype. Transcript abundance is not protein,
> not enzyme activity, not repair capacity and not drug response; no number below may be read as one.

## 0. One-paragraph answer

Night 18 handed this lane one number: *POLE* **+5.4183** log2 in 14 CIC-DUX4 primary tumours against 7
EWSR1-NFATc2 tumours (Cliff's δ = 1.0). **The elevation is real, it is specific to *POLE* and not the
replication programme, and it survives a change of comparator to Ewing in two further resources — and it
is a FUSION-DRIVEN READ-OUT: *POLE* falls in 4 of 4 fusion-knockdown contrasts on a second provider,
beyond the fall of a 20-gene replication panel.** So the elevation is **driver-CONTINGENT**: a tumour
without a CIC-class fusion is not expected to carry it. **The bridge that would make it matter for
chemotherapy — "*POLE*-high ⇒ resistant to DNA-damaging agents" — is `INDETERMINATE` and numerically
≈ 0 (median partial ρ +0.011 in GDSC2, +0.023 in GDSC1).** Nothing here shows *POLE* abundance blunts,
protects or leaves untouched an alkylator response; **that call is `UNEXAMINED`** — there is no
oxazaphosphorine readout in any resource reached.

## 1. Criteria — pre-registered in `v2-night19-summary.md` §2/§2a before the run; outcomes on their letter

| ID | Outcome | The numbers |
|---|---|---|
| **`K-49-G0`** adequacy gate | **PASS** (credited no night) | (i) probeset `5426_at`, Entrez 5426, GPL17811 description verbatim "polymerase (DNA directed), epsilon, catalytic subunit"; (ii) tissue **+5.4183** and `IB120` **−4.9904** reproduced to 0.0000; (iii) housekeeping `ACTB` +0.1542, `GAPDH` −0.2451, `TUBB` **+1.6153**, `RPL13A` +0.4220, `PPIA` +0.6033 → 1 of 5 moves (bar ≤ 1) |
| **`K-49-A1`** POLE-specific? | **SURVIVES** | Δ(*POLE*) +5.4183 (CIC median 11.9176 vs 6.4993); 20-gene panel median Δ **+1.7385** (20/20 measurable; min +0.4985 *POLE4*, max +3.8693 *GINS2*); **excess +3.6798** (bar > +1.0); 0 of 20 panel genes reach *POLE*'s Δ |
| **`K-49-B1`** vs Ewing | **SURVIVES in both resources** | **DepMap lines:** Ewing median 5.5922 (24 lines / 23 patients; range 3.84–7.44); CIC lines individually `TE441T` **9.9577** / `NCCCDS1X1C1` **8.1476** / `NCCCDS1X3C1` **8.2280** (pan-cancer percentiles 99.9 / 99.7 / 99.8); Δ of medians **+2.6358**; pseudocount-0.5 ratio +2.6484; **without `TE441T` +2.5956**; 3/3 above the Ewing maximum. **GSE165032 models:** *POLE* CPM CIC [4529, 3789, 5684, 8790] vs Ewing [49, 112, 175, 172] → **+5.1594** (pc 0.5: +5.1643) |
| **`K-49-C0`** action gate | **PASS** | *ETV4* **and** *ETV5* fall < −0.5 in 4 of 4 GSE248116 contrasts |
| **`K-49-C1`** driver-independent? | **FIRED — driver-independence is DEAD** | *POLE*: `CDS1`/Q **−3.7998**, `CDS1`/S **−1.7783**, `CDS2`/Q **−1.7616**, `CDS2`/S **−1.9199** (median −1.8491; control CPM 2080.89 / 3047.07). **Specificity leg:** *POLE* minus panel median per contrast −2.2810 / −0.5678 / −0.7099 / −0.6686 → 4 of 4 beyond −0.5 → `POLE_FALLS_BEYOND_THE_PANEL` |
| **`K-49-S1`** *SLFN11* in tissue | **NOT CONFIRMED (ambiguous by declaration)** | CIC median **4.1639** (range 3.02–6.92; 0/14 at floor) vs floor + 1.0 = 3.1546; comparator median 6.3253 (Δ −2.1614) |
| **`K-49-D0`** adequacy gate | **PASS** | `n_both` 714 ≥ 300; 10 adequate agents ≥ 5 (of 33) |
| **`K-49-D1`** POLE ⇒ resistance? | **`INDETERMINATE`** | median partial ρ **+0.0110** over 10 adequate agents (raw −0.1581; solid-only +0.0142); fraction positive 0.70 (bar for `SUPPORTED`: ≥ +0.10 **and** ≥ 2/3 positive; bar for `UNSUPPORTED`: ≤ 0) |
| **`K-49-E1`** *ACSL4* competence | **Ewing: SURVIVES (marginally). CIC-DUX4: KILLED (a direction — 3 lines / 2 patients)** | pan-cancer Q25 3.9326, median 4.6531 (n = 1,673). Ewing median **4.1394** (31.7th percentile; expressed 24/24). CIC median **3.2720** (11.4th percentile): `TE441T` 4.7835 [54.5] / `NCCCDS1X1C1` 2.7634 [6.8] / `NCCCDS1X3C1` 3.2720 [11.4] |

## 2. Arm detail

### 2.1 Arm A — tissue and `IB120` (GSE60740 / GPL17811, array; difference of medians, no pseudocount)

- The elevation is **not** the S-phase programme: the panel is up +1.74, *POLE* is up +5.42.
- On fusion knockdown in `IB120` (new read of the panel; the *POLE* figure itself is Sim 47's): *POLE*
  −4.9904 against a panel median of **−2.5863** → *POLE* minus panel **−2.4041**.
- Other tissue contrasts read in the same pass, **under no criterion**: *CCNE1* **+4.8152**, *CHEK1*
  +2.82, *GCLM* +2.91, *HSP90AB1* +1.77, *GPX4* −1.04, *FTH1* −2.39, *NFE2L2* −1.2171 (Cliff's δ −0.88),
  *HMOX1* −1.1558 (**does not separate: δ −0.16, p = 0.585, CIC range 3.72–11.48**), *ALDH1A1* −2.2813
  (CIC median 2.6542, near the 2.1546 floor, δ −0.71 — **but CIC range 2.46–10.47: heterogeneous, some
  tumours read high**), *ALDH3A1* at floor in 14/14 CIC tumours.

### 2.2 Arm B — the comparator changed to Ewing

- **DepMap 24Q4 lines.** The replication panel is **lower** in the CIC-DUX4 lines than in Ewing lines
  (panel median Δ **−1.0448**), so the POLE-minus-panel excess in lines is **+3.6806**. This is the
  opposite sign of the tissue panel difference and the same sign of the POLE difference: *POLE* is high
  on this branch whether its proliferation programme is higher (tissue, vs EWSR1-NFATc2) or lower
  (lines, vs Ewing) than the comparator's.
- **The accessory subunits are NOT co-elevated in lines:** *POLE2* −1.0645, *POLE3* −0.7736, *POLE4*
  −2.0075. Pol ε is a four-subunit holoenzyme; a catalytic-subunit transcript that rises alone is a weak
  argument for more holoenzyme. `[no direct citation; mechanism inferred from Pol ε's four-subunit
  composition]` — tier `Mechanistic`.
- **GSE165032** (4 CIC-DUX4 vs 4 Ewing patient-derived models, RNA-seq): panel median +0.4918 → excess
  **+4.6676**. `n_patients` NOT ESTABLISHED.
- Other line-level contrasts, **under no criterion**: *CCNE1* +2.2790 (3/3 above the Ewing maximum;
  GSE165032 +3.2425); *CDKN1A* +2.2027; *MGMT* flat; *SLFN11* 0.275 / 0.0286 / 0.903 against an Ewing
  median of 6.5116 (Δ −6.2366); *ALDH1A1* 1.5261 / 0.0 / 0.0 against an Ewing median of 3.5854; *GPX4*
  low (the two `NCC-CDS1` passages at the 5.6th and 9.0th pan-cancer percentile); *SLC7A11* −1.88;
  *AIFM2* −1.48; *FTH1* −1.47; *ACSL3* +1.07; *GCLM* +1.95.

### 2.3 Arm C — GSE248116 (second knockdown provider)

| Gene | `CDS1`/Q | `CDS1`/S | `CDS2`/Q | `CDS2`/S | Median |
|---|---|---|---|---|---|
| *ETV4* (gate) | −2.8590 | −1.0654 | −1.4344 | −1.3966 | −1.4155 |
| *ETV5* (gate) | −3.2462 | −1.2537 | −1.6039 | −1.4570 | −1.5304 |
| ***POLE*** | **−3.7998** | **−1.7783** | **−1.7616** | **−1.9199** | **−1.8491** |
| replication panel (median of 20) | −1.5188 | −1.2105 | −1.0517 | −1.2513 | — |
| housekeeping (median of 5) | −1.3035 | −0.6985 | −0.7934 | −0.4858 | — |
| *CCNE1* | −2.6504 | −1.5831 | −1.4145 | −1.2069 | −1.4988 |
| *HMOX1* | +2.1998 | +1.4875 | +1.9774 | +1.6058 | +1.7916 |
| *SLFN11* | −0.6104 | −0.5053 | +0.6504 | +0.4114 | −0.0469 |

Exploratory, no criterion — p300 degrader (`dGBP1`, `CDS2`, two experiments): *POLE* −1.8602 / −1.4414;
*ETV4* −1.9208 / −0.9859; *CCNE1* −2.2752 / −1.6314; `ACTB` +0.1155 / +0.2394.

### 2.4 Arm P — GSE279467 (siPOLE in `NCC-CDS1-X1-C1`), exploratory

**Positive-control gate FAILED: *POLE* fell −0.4486 and −0.6687 against a declared bar of > 1.0 in both
replicates. The arm supports nothing, and the bar was not lowered.** Whatever else moved in that series
(*CDKN1A* +1.11 / +1.01 is visible in the log) is **not a result of this sim**.

### 2.5 Arms D / D2 — the bridge

| | `n_both` | Agents (adequate / all) | Median partial ρ | Raw ρ | Solid-only | Fraction > 0 | Outcome |
|---|---|---|---|---|---|---|---|
| **D — GDSC2 (the criterion)** | 714 (Ewing 6, CIC 1) | 10 / 33 | **+0.0110** | −0.1581 | +0.0142 | 0.700 | `INDETERMINATE` |
| D2 — GDSC1 (secondary) | 713 (Ewing 6, CIC 1) | 18 / 36 | **+0.0232** | −0.0269 | +0.0449 | 0.667 | `INDETERMINATE` |

- ρ(*POLE*, replication-panel score) across joined lines = **+0.6911**; ρ(*POLE*, general drug
  sensitivity) = −0.2222. **The raw negative correlation (higher *POLE*, lower IC50) reproduces the
  direction PMID 40542203 reported from its own GDSC read, and it disappears once proliferation and
  general sensitivity are residualised out.**
- **Every crosslinker in GDSC2 is INADEQUATE** (fraction of lines with fitted IC50 above the top tested
  concentration: cisplatin 0.759, oxaliplatin 0.789 / 0.852, temozolomide 0.966). The only adequate
  crosslinker anywhere is **Mitomycin-C in GDSC1: partial ρ −0.0015**. GDSC1 doxorubicin +0.0147 /
  +0.0598; etoposide −0.0055.
- Within-Ewing ρ: **NOT COMPUTED** (`n_both` Ewing = 6 < the declared minimum of 8).

### 2.6 Arm E and the HSP90 readout that exists

- **CRISPR, Ewing-proxy P1 (27 lines / 26 patients; CIC-DUX4 n = 0):** *GPX4* median **−1.2085**,
  dependent in **27/27** (all-line median −0.8037, 70.5% dependent); *ACSL4* −0.1026, 0/27; *POLE*
  −1.3724, 27/27 (pan-essential — all-line fraction dependent 1.000, so this is not an Ewing-selective
  finding); *TXNRD1* −0.7997, 22/27; *HSP90AB1* −0.3597, 8/27; *SLFN11* +0.1270, 0/27; *NFE2L2* 0/27;
  *KEAP1* 1/27; *AIFM2* 0/27; *SLC7A11* 0/27.
- **HSP90-inhibitor sensitivity, descriptive, no criterion.** Luminespib: Ewing median z −0.6169 (GDSC2,
  n = 6) and −0.6423 (GDSC1, n = 5) against all-line medians −0.1504 / −0.2357; `TE441T` −0.963 /
  −0.464. SNX-2112 (GDSC1): Ewing −0.6962 vs −0.0040; `TE441T` −0.954. **Tanespimycin runs the other
  way: Ewing +0.5024 (GDSC2) and +0.6053 (GDSC1)** — less sensitive than the average line. Partial
  ρ(*ACSL4*, `LN_IC50`) for luminespib −0.1578 / −0.0875: weak. **None of this is a ferroptosis readout
  and none of it is a chemosensitisation readout** — no ferroptosis inducer is in either file.

## 3. What this does and does not mean

1. **Driver-contingency (golden rule 9, checked not assumed).** The *POLE* elevation is a statement
   about tumours that carry a CIC-class fusion. Under the unresolved posterior (D1 0.311 ≈ D4 0.306,
   neither leading) it applies with weight ~0.36 (D1 + D2) and is **silent** on D4/D5.
2. **The trap, reported in the direction the data point.** The elevation HOLDS on every provenance leg.
   If the driver is CIC-class, the tumour carries very high *POLE* transcript, and the one functional
   study (PMID 40760094, abstract and specialist's read) reports *POLE* knockdown raising replication-
   stress markers in CIC-DUX4 lines — i.e. *POLE* is doing protective work there. **That is mild pressure
   against a "repair-limited" reading conditional on D1.** It is mild because (a) the bridge to drug
   response is ≈ 0 here, (b) the accessory subunits are not co-elevated, (c) Pol ε is a replicative
   polymerase and nothing reached tonight ties its abundance to interstrand-crosslink repair, and (d) the
   same branch reads *SLFN11*-low and *ALDH1A1*-low (absent in two of three lines), which pull in opposite directions on
   oxazaphosphorine response.
3. **Not independent of the source paper.** PMID 40542203's expression evidence uses GSE60740; arm A is
   therefore a re-read of the same tumours with a declared estimator, **not** a replication. Arms B, B2
   and C are different material.

## 4. Limitations and recorded defects (ADR-0025 §1 — recorded, not quietly fixed)

- **`K-49-C1` was not a blind test.** Its outcome was anticipated (prior ≈ 0.90) from PMID 40760094 and
  from Sim 47's `IB120` figure, both known before the criterion was written. It is a replication on a
  second provider.
- **Housekeeping genes also fell in GSE248116** (median −1.30 / −0.70 / −0.79 / −0.49). n = 1 vs 1 per
  contrast on CPM, so a composition shift is not excluded; *POLE*'s margin over the **panel** is the
  declared specificity statistic, and in three of four contrasts that margin is small (−0.57 to −0.71
  against a −0.5 bar). **"Direct regulation" rests on PMID 40760094's ChIP-seq, not on this margin.**
- **`K-49-E1`'s Ewing pass is marginal** (31.7th percentile against a 25th-percentile bar), and the
  criterion's absolute leg is trivially passed by a broadly expressed gene (ADR-0034 self-check made
  before the run). A pass shows a transcript, not ferroptosis competence.
- **`K-49-S1`'s asymmetric design returns "ambiguous" for any infiltrated tumour** — it could only ever
  confirm, not refute. It did not confirm. The corroborating reads (GSE165032 *SLFN11* **−4.9747**;
  `IB120` empty vector 3.1918 ≈ floor + 1.0) were **not** under a criterion and are reported as such.
- **Pan-cancer variation in the drug arms does not span the CIC-branch extreme** — one CIC-labelled line
  is in the join and it is `TE441T`, whose label two resources disagree on. `INDETERMINATE` is a
  statement about *POLE* variation across ~700 lines, **not** about the CIC branch.
- **Arm P is void** (gate failed). **Within-Ewing drug correlations were not computed** (n = 6).
- **`ACSL4` and `XRCC6` are not on GPL17811** — unmeasured in tissue; a coverage gap, never a zero.
- **Cell-line labels:** `TE441T` is Rhabdomyosarcoma in Cellosaurus and CIC-DUX4 Sarcoma in DepMap —
  unresolved; every branch figure is given with and without it where it changes the reading.
- **`n_patients` is not established** for GSE248116 or GSE165032; `NCC-CDS1` material recurs across
  DepMap and GSE279467, and possibly GSE248116 (not established).
- All unplanned observations (*HMOX1* rising on knockdown, *ALDH1A1* low/absent, *CCNE1*, *SLFN11* in
  GSE165032) were read after the fact, under **no** criterion. They are hypothesis-generating only and
  must not be promoted on this run.
- `research_models.py` was **NOT RUN** in this sim. Grounding: `openmed_ner.py --team v2-lead`, exit 0,
  57 rows in `grounding.tsv`; scores are recorded as returned (e.g. *NFE2L2* 0.503, *HMOX1* 0.516) and
  are not evidence.

## 5. Files

`run_sim49.py` · `run_log.txt` · `sim49_verdict.json` · `sim49_per_gene.csv` · `MANIFEST.md` ·
`entities.txt` · `grounding.tsv` · `data/` (git-ignored; checksums in `MANIFEST.md`).
