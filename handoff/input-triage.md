# Nightly input triage log

Running log of external inputs (Carol's archive.org scans) and what was done with each.
One row per item, newest night first. **A rejection is a result** — recorded here so a later
night does not re-litigate it.

> Research simulation / hypothesis generation only. **Not medical advice, not a diagnosis.**

Triage verdicts:

| Verdict | Meaning |
|---|---|
| **INGEST** | Enters the evidence base; gets a tier, a Directness rung and a `findings-ranking.md` row |
| **FORWARD-LANE** | Hypothesis-generating only; may seed a Forward Hypothesis, never an evidence claim |
| **NOTE-ONLY** | Recorded as context; changes nothing in the catalog |
| **EXCLUDE** | Does not enter the evidence base at all; reason stated |

---

## Night of 2026-12-18

### Item 1 — Histiocytic sarcoma of the ileum + T-cell lymphoma of the gallbladder

**Verdict: EXCLUDE** (as evidence) · **NOTE-ONLY** (one methodological observation, below)

| Field | Value |
|---|---|
| Title | "Confronting the Uncommon: Histiocytic Sarcoma of the Ileum and T-Cell Lymphoma of the Gallbladder — A Rare Case Series Illuminating Diagnostic and Therapeutic Challenges" |
| Authors | Kavitha A, Kavita V (Metropolis Healthcare Limited, India) |
| Venue | *Open Access Journal of Oncology*, vol. 4 iss. 1, art. 180024 (ISSN 2689-6168), 2024 |
| DOI / PMID | **None present in the article text.** Not found on PubMed. |
| archive.org | `confronting-the-uncommon-histiocytic-sarcoma-of-the-ileum-and-t-cell-lymphoma-of`; uploader `AcademicStrive123`, collection `opensource`. The 2026-12-08 date is the **upload** date, not the publication date (2024-11-20). |
| Full text | Yes — djvu.txt + PDF on the item page; read in full. |

**What it actually is.** Two unrelated patients: (1) a 54-year-old man, T-cell lymphoma-NOS of the
gallbladder (TdT+, BCL-2+, CD3+); (2) a 26-year-old man, histiocytic sarcoma of the ileum after two
years misdiagnosed as IBD (CD68 strong diffuse+, high proliferative index). No clonal relationship or
transdifferentiation is claimed between them — they are separate cases in a series.

**Why it is excluded from the evidence base — four independent reasons, any one sufficient:**

1. **Wrong entity, wrong lineage.** Histiocytic sarcoma is a haematolymphoid neoplasm of
   macrophage/dendritic lineage; this project's case is a **small round-cell sarcoma** of mesenchymal
   type. T-cell lymphoma of the gallbladder is further still. Neither is in the D1–D5 driver
   hypothesis space (`CASE-BASELINE.md` §3).
2. **Zero overlap with this case's molecular content.** The words *round cell*, *CD99*, *NKX2-2*,
   *BCOR*, *CIC*, *EWSR1* do not appear anywhere in the article. There is no fusion, methylation or
   sequencing content of any kind.
3. **No verifiable identifier.** No DOI, no PMID. Golden rule #1 and `docs/09` require a real
   PMID/NCT/DOI/accession; this has none, and the publisher appears to have self-uploaded its own
   article to archive.org (uploader handle matches the publisher name). Provenance is weak.
4. **The diagnosis itself rests on a single marker.** CD68 positivity plus "the remaining antibodies
   from the lymphoma panel produced negative results" — the panel is never named, no CD163, lysozyme,
   S100, ALK, cytokeratin or desmin is listed, and **no molecular testing was performed**. Even taken
   at face value the diagnostic claim is not well supported, so it could not carry an evidence tier
   above `Theoretical` regardless of the other three points.

**The one thing worth keeping (NOTE-ONLY, explicitly not evidence).**

The ileal case is a real-world instance of the failure mode that **D4 — phenocopy / misclassified** is
about, and D4 is currently the *leading* driver hypothesis for this case (posterior 0.386 vs D1 cryptic
CIC-DUX4 0.264). The pattern: a rare tumour in an unexpected site, diagnosed from a **minimal IHC panel
with no molecular confirmation**, after two years of confident misdiagnosis as something common. That is
precisely the generative mechanism by which a tumour ends up in the wrong diagnostic box and stays there.

This is a **methodological analogy, not transferable biology**, and it must not be dressed up as support
for D4. It has **no Directness rung** on the `docs/10` ladder — not even P4 — because there is no shared
mechanism to bridge, only a shared diagnostic-process shortcoming. It changes **nothing** in the catalog:
it adds no finding, no row in `findings-ranking.md`, and no re-weighting of any posterior. The D4
hypothesis was already at 0.386 on `sims/10` evidence and remains exactly there.

**Honest statement of relevance:** low. Searching a broad archive for "sarcoma" will surface many
tumours that share only the word. This is one of them. Recording the exclusion and its reason is the
useful output; manufacturing a connection would have been the failure.

---

### Item 2 — Bulk-uploaded "Second Medical Opinion (2027)" guides

**Verdict: EXCLUDE** — spam, per Carol's own pre-filter.

~45 near-identical AI-written guides uploaded in bulk on 2026-11-30 (Kaposi, synovial, extraosseous
Ewing, bladder sarcoma; English and Spanish). Not researched, per the night's instructions.

**Standing note for later nights:** extraosseous Ewing sarcoma *would* be an on-topic subject under
Era-B weighting (`CASE-BASELINE.md` §5a up-weights the Ewing/round-cell family). These particular items
are still excluded — bulk AI-generated content carries no evidence tier and has no verifiable
identifier — but if a future scan surfaces **genuine** extraosseous-Ewing literature, that is squarely
in scope and should be ingested rather than pattern-matched to this exclusion.

---

## Night 14 — 2026-12-26 (second run of the day): archive.org scan, 18 hits, all 18 dropped

**Verdict: EXCLUDE, all 18. SEVENTH consecutive night with nothing ingested.**

| Field | Value |
|---|---|
| Scan | archive.org advanced search, items mentioning sarcoma added **2026-12-25 → 2026-12-26** |
| Hits | **18** |
| What they are | The same bulk machine-written **"Second Medical Opinion (2027)"** patient-guide series as nights 8–13 — bladder sarcoma, Kaposi sarcoma, extraosseous Ewing sarcoma, in English and Spanish, several near-identical copies of each |
| Ingested | **0** |
| Grounds | Both night-7 grounds, unchanged and either sufficient alone: **(1) no research content** — no data, no method, no citable primary source, no verifiable identifier; **(2) `SCOPE.md` boundary 5 — no second opinion** (ADR-0028). The series' own framing is the thing the boundary forbids |

**The channel observation is repeated because it is the useful part, not because it is new: this is a
property of the input channel, not of the field.** A 24-hour archive.org window keyed on the word
"sarcoma" is dominated by bulk-generated patient guides, and that says nothing about whether real work
was published in the same window. **It does not justify skipping the scan**, which costs little and is
the only external-input channel this lane has.

**The standing night-7 note still holds and is not weakened:** genuine **extraosseous Ewing sarcoma**
literature is on-topic under Era-B weighting (`CASE-BASELINE.md` §5a). Tonight's batch again contains an
extraosseous-Ewing *title*, and it is excluded for being a machine-written patient guide, **not for its
topic. Do not pattern-match a real paper to this exclusion.**

Night 14 therefore ran **entirely from `handoff/HANDOFF.md` and `simulation-output/leads-register.md`**,
and its literature contact was **outbound and query-driven**: live SigCom LINCS metadata queries
(`sims/38-nlrc5-context-breadth/provenance.json`), a 4-query live GEO sweep
(`sims/39-d1-loading-split-gain-of-function/searches.json`), live NCBI E-utilities, live openFDA and
live ClinicalTrials.gov v2. **Both `[VERIFY]` PMIDs night 13 surfaced were read against live sources
tonight** — **41383594** cleared in full from PMC (and found to be an **osteosarcoma-only mini-review**,
not on-lineage) and **40820374** cleared **at abstract level only**, its full text returning **HTTP 403 at
both the DOI and the publisher** with no open copy in Europe PMC.

---
## Night 13 — 2026-12-26: archive.org scan, 18 hits, all 18 dropped

**Verdict: EXCLUDE, all 18. Sixth consecutive night with nothing ingested.**

| Field | Value |
|---|---|
| Scan | archive.org advanced search, items mentioning sarcoma added in the last 24 hours |
| Hits | **18** |
| What they are | The same bulk machine-written **"Second Medical Opinion (2027)"** patient-guide series as nights 8–12 — bladder sarcoma, Kaposi sarcoma, extraosseous Ewing sarcoma, in English and Spanish, several near-identical copies of each |
| Ingested | **0** |
| Grounds | Both night-7 grounds, unchanged: **(1) no research content** — no data, no method, no citable primary source; **(2) `SCOPE.md` boundary 5 — no second opinion.** The series' own framing is the thing the scope boundary forbids |

**Nothing was re-litigated and nothing is owed to a later night.** The night-12 observation stands and
is repeated here because it is the useful part: **this is a property of the input channel, not of the
field** — a 24-hour archive.org window keyed on the word "sarcoma" is dominated by bulk-generated
patient guides, and that says nothing about whether real work was published. **It does not justify
skipping the scan**, which costs little and is the only external-input channel this lane has.

Night 13 therefore ran **entirely from `handoff/HANDOFF.md` and `simulation-output/leads-register.md`**,
as instructed, and its literature contact was **outbound and query-driven** instead: live NCBI
E-utilities and SigCom LINCS queries recorded in `sims/36-nlrc5-perturbation-functional/partA_searches.json`
(31 searches). Two PubMed records surfaced there that a later night should read against live full
sources, both `[VERIFY]`: **PMID 41383594** (antigen-presentation failure in osteosarcoma) and
**PMID 40820374** (*NLRC5* in cancer immune surveillance).

---

## Night 12 — 2026-12-25 (evening): archive.org scan, 18 hits, all 18 dropped

**Verdict: EXCLUDE, all eighteen — the same series as night 11, a second consecutive night.** Carol's
scan returned **18 items, every one the bulk machine-written "Second Medical Opinion (2027)" guide
series**: **bladder sarcoma, Kaposi sarcoma and extraosseous Ewing sarcoma**, in **English and Spanish**,
under `-guide` / `-info` suffixes and bare identifiers. **No real research in the batch.**

Both night-7 grounds apply unchanged, either sufficient on its own: (1) no research content, no evidence
tier, no verifiable identifier; (2) **`SCOPE.md` boundary 5** — second-opinion / individual-care material
is outside this repository regardless of quality (ADR-0028).

**Night 12 therefore ran entirely from `handoff/HANDOFF.md`, `simulation-output/leads-register.md` and
the two owner decisions carried into it.** Nothing from this scan entered the evidence base.

> **Observation worth carrying rather than repeating:** this is the **fifth consecutive night** (8, 9,
> 10, 11, 12) on which the scan returned nothing but this one machine-generated series. That is now a
> property of the input channel, not of the field. It does **not** justify skipping the scan — a real
> paper would be worth more than every night's research combined — but a night that reports "18 items,
> all the guide series" needs no further analysis beyond this row.

**The standing night-7 note still holds:** genuine **extraosseous Ewing sarcoma** literature is on-topic
under Era-B weighting (`CASE-BASELINE.md` §5a). Tonight's batch again contains an extraosseous-Ewing
*title*, excluded for being a machine-written patient guide, **not for its topic**.

---

## Night 11 — 2026-12-25: archive.org scan, 18 hits, all 18 dropped

**Verdict: EXCLUDE, all eighteen.** Carol's scan for items mentioning sarcoma added to archive.org in
the last 24 hours returned **18 items, every one of them the same bulk machine-written "Second Medical
Opinion (2027)" guide series** already excluded under Item 2 and under night 7 — this cycle covering
**bladder sarcoma, Kaposi sarcoma and extraosseous Ewing sarcoma**, in **English and Spanish**, under
`-guide` / `-info` suffixes and bare identifiers. **No real research in the batch.**

Both night-7 grounds apply unchanged, either sufficient on its own: (1) no research content, no
evidence tier, no verifiable identifier; (2) **`SCOPE.md` boundary 5** — second-opinion / individual-care
material is outside this repository regardless of quality (ADR-0028).

**So night 11, like nights 8, 9 and 10, ran entirely from `handoff/HANDOFF.md` and
`simulation-output/leads-register.md`.** Nothing from this scan entered the evidence base.

> **Backlog note (recorded now rather than left implicit):** nights **8, 9 and 10** each reported the
> same verdict on the same series in their `HANDOFF.md` sections but **did not add a row here**. Those
> three scans — Ewing, synovial, undifferentiated pleomorphic, soft-tissue, EN and ES — are
> **EXCLUDE on the same two grounds**, logged retrospectively in this one line so the count is honest
> rather than silently missing.

**The standing night-7 note still holds and is not weakened:** genuine **extraosseous Ewing sarcoma**
literature is on-topic under Era-B weighting (`CASE-BASELINE.md` §5a). Tonight's batch contains an
extraosseous-Ewing *title*, and it is excluded for being a machine-written patient guide, **not for its
topic**. Do not pattern-match a real paper to this exclusion.

---

## Night 7 — 2026-12-23: archive.org scan, 6 hits, all 6 dropped

**Verdict: EXCLUDE, all six** — and the reason is now **two-fold**, where previously it was one.

The scan for items added **2026-12-22 → 2026-12-23** returned six hits, and all six are the **same bulk
machine-written "Second Medical Opinion (2027) / Segunda Opinión Médica (2027)" soft-tissue-sarcoma
guides** already excluded as Item 2 above — re-uploaded repeatedly in English and Spanish under
near-identical identifiers.

Two independent grounds, either sufficient:

1. **No research content.** Bulk AI-generated material carries no evidence tier and no verifiable
   identifier — the Item 2 reasoning, unchanged.
2. **NEW, and it now applies before the first ground is even reached: `SCOPE.md` puts individual-care
   material outside this repository.** These are **second-opinion guides**, which is boundary 5 of the
   new normative scope (ADR-0028, landed on `main` 2026-12-22). Even a *well-researched* second-opinion
   guide would now be out of scope as an input to this evidence base.

**The standing note from Item 2 still holds and is not weakened:** genuine **extraosseous Ewing sarcoma**
literature is on-topic under Era-B weighting (`CASE-BASELINE.md` §5a) and should be ingested if a future
scan surfaces it. **Do not pattern-match a real paper to this exclusion.** What the new boundary adds is
narrower: *patient-facing second-opinion and individual-care material* is out of scope **regardless of
its quality**, which these items in any case do not have.

**Nothing from this scan entered the evidence base. No finding, no row, no re-weighting.**

---

## Night 15 — 2026-12-27. **NOTHING ingested, EIGHTH consecutive night — and this scan is a NIL RETURN, which is different from a rejection.**

**The distinction matters and it is the night's own theme.** The previous seven nights ingested nothing
because **18 items were found and all 18 were rejected**. Tonight the 24-hour window
(**2026-12-26 → 2026-12-27**) returned **ZERO items** from the archive.org advancedsearch API for items
mentioning *sarcoma*. **Nothing was offered, so nothing was rejected.**

The 18 hits still visible in the **wider** window are all dated **2026-12-25** and are all the same bulk
machine-written **"Second Medical Opinion (2027)"** series already dropped on night 14 — bladder sarcoma,
Kaposi sarcoma, extraosseous Ewing, with EN and ES near-duplicates. **They were dropped on night 14 and
are not re-litigated here** (the companion rule at the top of this file). They are counted **once**, on
the night they appeared, and not again each night they remain in the index.

| What | Night 15 |
|---|---|
| Items added in the 24 h window | **0** |
| Items ingested | **0** |
| Items rejected tonight | **0 — there were none to reject** |
| Items visible in the wider window | 18, **all dated 2026-12-25, all already dropped on night 14** |

**Two things this does NOT mean**, both carried forward from night 14 and still binding:

1. **It is not a property of the field.** It is a property of **this input channel**, and it does not
   justify skipping the scan on a later night.
2. **Genuine extraosseous-Ewing literature remains on-topic** under Era-B weighting
   (`CASE-BASELINE.md` §5a) and **must not be pattern-matched to the standing exclusion.** The series
   that keeps appearing happens to include an "extraosseous Ewing" title; a real paper with that subject
   would be a different thing entirely.

**The night's literature contact was OUTBOUND, as on nights 13 and 14** — the **Federal Register API**
(doc 2026-12367 read in full), the **EU Community Register** orphan and authorised-medicines datasets,
**live NCBI E-utilities** via `scripts/pubmed_fetch.py` (25 identifiers re-fetched by the V1 lane),
**ClinicalTrials.gov v2**, and the EMA's own surfaces, which **failed and are recorded as a named BLOCK**
(JavaScript-only medicine finder; HTTP 429 on the orphan page) rather than as an absence (ADR-0026).

**Nothing from this scan entered the evidence base. No finding, no row, no re-weighting.**

---

## Night 16 — 2026-12-27 · **NIL RETURN**, and it is the **NINTH consecutive night**

**⚠ The scan was NOT run by this lane.** The coordinator ran the archive.org `advancedsearch` query
itself before dispatching night 16, reported the result, and **instructed this lane not to spend session
budget re-running it.** That instruction was followed. **So this entry records a result obtained by the
coordinator, not an independent verification by the orchestrator, and a later night must read it that
way.** It is recorded here because the triage log is the canonical place for it, not because this agent
confirmed it.

| | |
|---|---|
| Items added in the last-24 h window (2026-12-26 → 2026-12-28) | **0** |
| Items ingested | **0** |
| Items rejected tonight | **0 — there were none to reject** |
| Items visible in the widened sanity-check window (2026-12-20 → 2026-12-28) | **40**, and **every one** is the same bulk machine-written *"Second Medical Opinion (2027)"* / *"Segunda Opinión Médica"* series — bladder, Kaposi, extraosseous Ewing, synovial, undifferentiated pleomorphic and Ewing, **in English and Spanish duplicates** — all already dropped on earlier nights |

**This is a NIL RETURN, which is a different state from a rejection.** Nothing was evaluated and rejected
tonight; the query returned nothing new. A later night must not read this entry as *"assessed and
excluded"*. The widened window was run **as a sanity check on the query itself**, not as a search — it
confirms the query still returns records, so the zero in the 24 h window is a real zero and not a broken
query.

**The two standing caveats still bind, verbatim from nights 14 and 15:**

1. **It is not a property of the field.** It is a property of **this input channel**, and it does not
   justify skipping the scan on a later night.
2. **Genuine extraosseous-Ewing literature remains on-topic** under Era-B weighting
   (`CASE-BASELINE.md` §5a) and **must not be pattern-matched to the standing exclusion.**

**The night's literature contact was OUTBOUND, as on nights 13, 14 and 15** — **live NCBI E-utilities**
via `scripts/pubmed_fetch.py` (PMIDs **38438376**, **35982377**, **33409716**, **37801505** by the
orchestrator; 7 more read live and individually by the V1 lane, plus the berberine resolution **21637946**
and the Minnelide safety record **38169017**), **ClinicalTrials.gov v2** (4 NCTs re-verified by V1, none
changed; `NCT06414434` confirmed to name *CIC-Rearranged Sarcoma*), **Cellosaurus**, the **Sanger Cell
Model Passport**, **figshare** (DepMap 24Q4 article 27993248), **Europe PMC full text**, and the **GDSC2
bulk release**. Named **BLOCKS**, never zeroes (ADR-0026): `cancerrxgene.org/api` **HTTP 410**;
**PharmacoDB** served an *"Under Maintenance"* page; **BioGRID ORCS** returned HTTP 401 on the key and an
HTTP 403 Cloudflare interstitial on the export link; and the Cell Model Passport **pagination endpoint
500'd on page 4**, so that enumeration was declared **UNSATURATED under the lane's own pre-declared
stopping rule and discarded**.

**Nothing from this scan entered the evidence base. No finding, no row, no re-weighting.**

---

## Night 17 — 2026-12-28 · four sources, one thin keep, three verified nils

**Full write-up: `simulation-output/evidence-refresh-2026-12-28-night17.md`.**

**⚠ Provenance of the scan, stated the same way night 16's was: the four source queries were run by the
COORDINATOR before dispatch, not by this lane, which was instructed not to spend budget re-running them.
So the SEARCH COVERAGE below is a coordinator result, not an independent orchestrator verification.** What
the orchestrator **did** verify itself: **all three kept identifiers were re-fetched live from NCBI
E-utilities this session via `scripts/pubmed_fetch.py`. All three resolve, all three are real, all three
returned abstracts.** No identifier here is taken on trust.

| Source | In-window result | Why the nil is a real nil |
|---|---|---|
| **Europe PMC** | **3 KEPT** (peer-reviewed), **1 dropped**, **0 preprints** | a dedicated `SRC:"PPR"` query over the window returned **0** — a true nil, not an exclusion |
| **ClinicalTrials.gov v2** | **NIL RETURN** | the same query over 7 days returns **16** studies. **2026-12-27 was a Sunday**; the registry does not post weekend updates |
| **CTIS (EU)** | **NIL RETURN** | 114 sarcoma records, **both pages fetched** at size 100, sorted on `lastUpdated` **client-side because CTIS accepts its `sort` parameter and then ignores it**. Newest record **23/12/2026** (`2023-509500-15-00`, REGOMUNE) |
| **archive.org** | **NIL RETURN — the TENTH consecutive night** | the query works (40 items over 7 days) and **every one** is the bulk machine-written *"Second Medical Opinion (2027)"* / *"Segunda Opinión Médica"* series, EN+ES duplicates, one per subtype. **Standing instruction: spend no further budget on this source** |

**Conference abstracts correctly not checked** — ASCO, ESMO and CTOS are all outside their windows in late
December.

**KEPT (3), and NONE of them changes anything:**

- **PMID 43243094** — *Molecular Heterogeneity of Spindle Cell Sarcomas with Tyrosine Kinase
  Rearrangement*, *Lab Invest*, 2026-12-27. **The only one with any bearing, and the bearing is
  methodological, not biological.** n = 12 **fusion-POSITIVE SPINDLE CELL** sarcomas — spindle not round
  cell, fusion-positive being the defining negation of the index phenotype → **Directness P2, confidence
  0.05 that it transfers, alkylator call UNTOUCHED, `[VERIFY]` (abstract only).** Worth one line: it is a
  contemporary demonstration that **a methylation SNP array resolves a morphologically-defined sarcoma
  group into distinct entities**, which is the mechanism `CASE-BASELINE.md` §8 names as able to move this
  baseline in either direction. ⚠ **Its headline — "all detected rearrangements are potentially
  targetable" — is a SELECTION EFFECT of studying fusion-positive cases, and the index phenotype is by
  definition in the complement of that set. Read it as a precise description of what this subgroup is
  EXCLUDED from, not as a route it could take.** ⚠ And **not** as *"fusion-negative means untargetable"* —
  a fusion-negative report is weak evidence of fusion absence and D1 still holds ~0.311.
- **PMID 43241658** — skull base chordoma vs chondrosarcoma imaging review, *Eur J Radiol*. **P3, no
  bearing.** Kept as real subtype research.
- **PMID 43241940** — rectovaginal GIST case report, *BMJ Case Rep*. **P3, no bearing.** Kept as a real
  case report.

**DROPPED (1): PMID 43243040** (*Injury*) — sarcoma appears only in passing in a microvascular
reconstruction series. Not subtype research.

**Also re-verified live tonight:** `NCT05378425` **`ACTIVE_NOT_RECRUITING`**, `lastUpdatePostDate`
**2026-04-30 (ACTUAL)** — unchanged across three verifications. **And one claim REFUTED:**
`vector-comparison.md` asserted that `immune-watchdog-expansion.md` *"is STALE and still says
recruiting"*; **it is not, and was not when that was written** — night 15's PR #61 (`8088ece`) corrected it
before the comparison merged. **Both assertions withdrawn in place.**

**Nothing from this scan entered the evidence base. No finding, no row, no re-weighting, no `protocol-vN`
promotion.**
