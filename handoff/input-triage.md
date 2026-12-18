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
