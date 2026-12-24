# Source sweep — night 8, 2026-12-24

**ADR-0026 provenance record.** A `STALLED` row asserts an **absence**, and an absence claim is only as
good as the search behind it. This file is the search. Every query below was executed tonight against a
live endpoint; counts and accessions are what those endpoints returned.

> Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
> recommendation.

**Why it exists:** three register rows had been blocked for between two and six nights on sources the
register itself named as **"not searched"**. Night 6's lesson was *"when the register says a lane is
blocked on TOOLING, believe it and fix the tooling first."* Night 8's equivalent is: **when the register
says a source was never searched, search it before running anything else.** Two of the three stalls
lifted and one gap closed as a verified absence, and the night's two simulations both came out of the
results.

---

## 1. `L-NAD-cd38` — single-cell / spatial round-cell sarcoma data · **STALL LIFTED**

**Night 7's record:** *"Sources searched: GSE60740, GSE34800 (both bulk arrays, cached). Not searched:
any single-cell or spatial round-cell sarcoma dataset, GEO/SRA/ArrayExpress for one, or the Census
tumour (non-`normal`) partition. The next unsearched source is a GEO sweep for single-cell
Ewing/CIC-rearranged tumour data."*

**Query (GEO DataSets, `db=gds`):**
`(Ewing sarcoma[All Fields] OR CIC-DUX4[All Fields] OR "CIC rearranged"[All Fields]) AND ("single cell"[All Fields] OR scRNA[All Fields] OR "single-cell"[All Fields]) AND gse[Filter]`

**Result: 34 series.** The relevant ones, with sample counts as returned:

| Accession | n | What it is | Usable tonight? |
|---|---|---|---|
| **GSE277083** | 15 | **scRNA-seq of primary Ewing sarcoma tumours + matched blood**, with author cell-type annotations and plain-text processed matrices (20.6 MB + 6.3 MB) | **YES — this became Sim 24** |
| GSE243347 | 27 | Ewing scRNA, *"functionally impaired antigen-presenting cells"*; `RAW.tar` 34.8 MB; the separate annotation file is 1.3 kB (a legend, not per-cell data) | **not used** — next best source |
| GSE332630 | 22 | Multimodal single-cell, fusion-regulated programs; `RAW.tar` only | not used |
| GSE198896 | 18 | Adolescent bone sarcoma immune signatures + intercellular communication; `RAW.tar` 141.6 MB | not used |
| GSE130025 | 996 | Intratumoral heterogeneity at single-cell resolution | not used |
| GSE236284 | 3 | **CITE-seq** of Ewing sarcoma lines — the protein-level readout `L-NAD-cd38` now needs, **but cell lines, not tumours** | cannot answer the microenvironmental question |
| GSE200529 | 26 | *Dissociation protocols bias the sarcoma single-cell transcriptome* | **read as a confound, not as data** |

**Status after tonight:** searched and found. `L-NAD-cd38`'s microenvironmental half is **no longer
stalled on data availability** — it was tested in Sim 24. It is now limited by **assay sensitivity for
CD38 at transcript level**, which is a different block with a different fix (CITE-seq or flow on a
tumour). **Not searched: spatial transcriptomics specifically, ArrayExpress/BioStudies for single-cell
sarcoma, and the Census non-`normal` partition.**

---

## 2. `L-V34-HLAB` / `L-V34-HLAB-fn` — CIC-DUX4 repressive-mark data · **GAP CLOSED AS A VERIFIED ABSENCE**

**Night 6/7's record:** GSE248040 verified to contain no H3K27me3 in any of its 45 files. *"Not searched:
SRA raw reads for the same BioProject, ArrayExpress, ENCODE."* Night 8's brief named the same three.
**All three were searched tonight, plus a complete enumeration of GEO.**

| Source | Query | Result |
|---|---|---|
| **GEO** | `(CIC-DUX4 OR CIC::DUX4 OR "CIC DUX4") AND (H3K27me3 OR EZH2 OR ChIP OR CUT&RUN) AND gse[Filter]` | **0 series** |
| **GEO** | `(CIC-DUX4 OR "CIC DUX4") AND gse[Filter]` — **all 20 series enumerated and read** | one chromatin series: **GSE248117**, 54 samples, *"CIC-DUX4 chromatin profiling reveals new epigenetic dependencies"* — **the superseries of GSE248040**. All 54 sample titles enumerated: `H3K4me3`, `H3K4me1`, `H3K27Ac`, `Input`, `p300`, `DUX4` (MNase), siCIC-DUX4 H3K27ac, degrader arms. **No H3K27me3, no H2AK119ub, no EZH2 track.** |
| **SRA** | `CIC-DUX4 AND (ChIP-Seq[Strategy] OR CUT&RUN)` → 38 runs, all summaries read | two BioProjects only: **PRJNA1041445** (32 runs — GSE248040/248117's own reads, the same mark set) and **PRJNA1007767** (6 runs — a **mouse** CIC-DUX4 model, H3K27ac and HA-tag only). **No repressive-mark reads exist to re-process.** |
| **ArrayExpress / BioStudies** | `CIC-DUX4` | **1 hit**, `E-GEOD-60740` — the expression series this repo already uses. Broader keyword queries return DUX4/FSHD and unrelated sarcoma noise. |
| **ENCODE** | `type=Experiment, assay_title=Histone ChIP-seq, searchTerm=sarcoma` | **13 experiments**, of which **5 are SK-N-MC** (Ewing) and 8 are colon muscle layer. **No CIC-DUX4 biosample at all.** |

**Status after tonight:** this is no longer a gap with a next source. **No public repressive-mark
chromatin data exists for any CIC-DUX4 model in GEO, SRA, ArrayExpress/BioStudies or ENCODE**, searched
with the queries above. **`L-V34-HLAB`'s caution 2 — "the residual correlation is the driver branch" —
is therefore not fixable by searching harder.** It needs data that has not been generated.

**Two by-products worth recording:**

1. **A correction to the night-5 register.** That night's row says *"A673 is the only round-cell line in
   ENCODE that has [H3K27me3]."* **ENCODE also carries H3K27me3 for SK-N-MC** (`ENCSR143HBU`), alongside
   H3K4me3, H3K4me1, H3K9ac, H3K9me3, H3K36me3 and H3K27ac. It changes nothing now — night 6 moved that
   row to 18 Ewing lines via GSE176400 — but the claim as written was wrong and is corrected here rather
   than left in place.
2. **GSE248117 holds CIC-DUX4 material night 6 did not analyse.** Night 6 used only the three CIC
   primary tumours (CIC2/3/4) for `L-D1-MHCI-chromatin`. The series also contains **CDS1 and CDS2
   CIC-DUX4 cell lines with replicated H3K4me3 / H3K4me1 / H3K27ac**, a **siCIC-DUX4 H3K27ac arm**
   (`CDS1_siQ`, `CDS1_siS`, `CDS1_siCTRL`) and a **degrader arm**. **That is an available, unanalysed
   second sample type for FH-N6.1** — active-mark only, from the same series and the same laboratory, so
   independent on sample type and **correlated on provider**. Named as the next move, not run tonight.

---

## 3. `L-NAD-feed` — NAMPT-inhibitor response in a CIC-rearranged model · **SEARCHED, ABSENT**

**Night 7's record:** *"the unsearched alternatives are a GEO/SRA sweep for NAMPT-inhibitor response in
CIC-rearranged models and published CIC-DUX4 PDX pharmacology."*

| Source | Query | Result |
|---|---|---|
| **GEO** | `(NAMPT OR FK866 OR daporinad OR APO866) AND (sarcoma OR Ewing OR CIC) AND gse[Filter]` | **0 series** |
| **ClinicalTrials.gov v2** | `NAMPT inhibitor sarcoma`, `nicotinamide riboside sarcoma`, `nicotinamide mononucleotide sarcoma`, `daporinad` | **0, 0, 0, 0** |

**Status after tonight:** **no NAMPT-inhibitor response data exists for any CIC-rearranged model in GEO**,
and no trial of the class or of any NAD⁺ precursor exists in any sarcoma. **PRISM Repurposing remains
behind `depmap.org`'s JS bot verification — six consecutive nights.** **Not searched: published CIC-DUX4
PDX pharmacology in the literature** (as opposed to deposited data), which is now the only named route
left and is a PubMed rather than a repository query.

---

## 4. Also searched, as by-products

| Query | Result | Why it was run |
|---|---|---|
| GEO `(tazemetostat OR "EZH2 inhibitor" OR EPZ-6438 OR GSK126) AND sarcoma AND gse[Filter]` | **10 series**, none CIC-DUX4. GSE285015 is the one night 5 used; GSE353314 (GSK126, 24 samples) and GSE213845 (EZH2i resistance, 18) are unexamined and **not** CIC-rearranged | `L-V34-HLAB-fn`'s open move — *"a CIC-DUX4 EZH2i expression series, a different query from the ChIP one"*. **Run, and the answer is that it does not exist.** |
| GEO `GSE291060` provenance | EWS::FLI1 degron titration, 164 samples, processed gene counts; **shares two authors with PMID 43161291** | became **Sim 25 Part C**; the shared-author correlation is disclosed in that sim's pre-registration |

---

## 5. Network egress verified at session start (2026-12-24)

| Endpoint | Status |
|---|---|
| NCBI E-utilities | **200** |
| ClinicalTrials.gov API v2 | **200** |
| `api.cellxgene.cziscience.com` | **200** |
| `www.ebi.ac.uk/biostudies/api/v1/search` | **200** *(night 7 had the separate `gxa/json/experiments` path at 403)* |
| `www.encodeproject.org/search/` | **200** |
| GEO FTP-over-HTTPS (`ftp.ncbi.nlm.nih.gov/geo/`) | **200** |
| `rest.ensembl.org` | **200** (31/31 symbols resolved) |
| `www.ebi.ac.uk/gxa/json/experiments` | **500** |
| `depmap.org` PRISM download | **still JS bot-gated — not attempted again** |

Grounding runnable offline, `--check` exit 0, all weights cached.

**NCBI returns 429 under rapid unthrottled esearch** — every loop in tonight's sweep sleeps between
calls. Carried forward from night 7 and it still applies.

---

*Research simulation only. Not medical advice, not a diagnosis, not a testing or treatment
recommendation.*
