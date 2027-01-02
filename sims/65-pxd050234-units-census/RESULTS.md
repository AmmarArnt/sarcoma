# RESULTS — Sim 65: the independent-units census of PRIDE `PXD050234`

> **Research simulation / hypothesis generation only. NOT medical advice, NOT a diagnosis.**
> **PROVENANCE, not a biological claim in any vector** (golden rule 8). ⚠⚠ **No protein abundance is read
> anywhere in this sim.**

**Night 23, 2027-01-02. Orchestrator, main thread, `claude-opus-5`.** One file downloaded (255,582 B); the
processed matrix **identified and not downloaded**, which is half the result.

---

## 0. One-paragraph answer

**`K1`'s fourth-night item is now half-discharged and half-re-scoped, and the re-scoping is the more useful
half.** The resource is real, public since **2025-12-30**, and its processed DIA-NN output **exists and is
identified** — **`search_output.7z`, 3,220,172,683 bytes ≈ 3.22 GB.** ⚠⚠ **The handoff has called this item
*"concrete and cheap"* for four consecutive nights; it is concrete and it is NOT cheap, and that
mis-scoping explains four nights better than any lane's budget does.** What *was* cheap is the annotation,
and all three pre-registered criteria on it **FIRE**: the cohort is **332 runs / 179 collapsed samples / 74
inferred donor prefixes** — a **4.49×** gap between rows and independent units (`K-65-A1`); the
community-annotated SDRF carries **`disease = "not available"` on 332 of 332 rows**, so **this file cannot
be used to select a disease cohort** (`K-65-B1`); and its replicate fields **declare `technical
replicate = 1` on every row while 153 samples carry two runs each** (`K-65-C1`). ⚠ Plus one unplanned and
unscored finding that must travel with any use of the file: **`organism part = "adipose tissue"` on all 332
rows of an Ewing sarcoma study.**

---

## 1. `K-65-G0` — adequacy gate, evaluated FIRST, **PASSES 2/2**

| Clause | Result |
|---|---|
| Bytes on disk equal the `Content-Length` from a **separate HEAD** request | ✅ **255,582 = 255,582** |
| The SDRF column `comment[data file]` is present and the file parses as TSV | ✅ **PASS**, 332 data rows, 23 columns |

**sha256, recomputed from the bytes on disk:**
`86e6a0ae38620f0c5ff76200ab14b838e43ba4c1af5dc4392fc7f331f6970dbd`

⚠⚠ **The confounder this gate exists for was LIVE in this session, which is not a hypothetical: the PRIDE
v2 `files/byProject` endpoint returned HTTP 200 with ZERO BYTES — twice, once with a filter and once
without, so it is the endpoint rather than the filter.** Night 22 recorded a 200 carrying 51,713 B of
catalogue default and a 200 carrying a JavaScript shell. **A 200 is not an answer, and the gate's
pre-committed verdict was to record a FETCH FAILURE rather than a nil.** The GET that eventually succeeded
needed **three attempts** — `curl (7)` connect failure, then `curl (52)` empty reply, then 200 with
`--retry-all-errors`. **All of it is in `MANIFEST.md` rather than smoothed into "downloaded the file".**

⭐ **One routing lesson worth more than the gate: the three non-RAW files are NOT on the v3 API's first page
and ARE in the plain HTTPS directory listing.** An agent that asked the API alone would have concluded
there were no processed results. **It would have been wrong.**

---

## 2. `K-65-A1` — **FIRES at 4.49×.** Three counts, and all three must be quoted together

| Level | Count |
|---|---|
| **Runs** (rows in the SDRF) | **332** |
| Distinct `source name` values | **332** — ⚠ **so `source name` is the RUN, not the sample; a reader taking it as a sample id gets 332** |
| **Collapsed samples** (trailing `_CV<d>_<d>[_<d>]ng.raw` stripped) | **179** |
| **Donor prefixes** (`Ews<digits>`) — ⚠ **INFERRED, `[VERIFY]`** | **74** |

- **Runs per collapsed sample: 153 samples have 2 runs, 26 have 1.** The two runs are two compensation-voltage
  settings (`_CV40_60` and `_CV50_65`).
- **Collapsed samples per donor prefix: 30 donors contribute 1, 16 contribute 2, 15 contribute 3, 4
  contribute 4, 5 contribute 5, 1 contributes 6, 2 contribute 8, and 1 contributes 9.**
- **Factors: runs / samples = 1.8547 · runs / donor prefixes = 4.4865.**

⚠ **Per the pre-registered confounder clause, all three are quoted together** — the collapse keys are
**derived rather than declared**, so an over-aggressive regex could manufacture the very finding it tests
for, and **a reader who rejects either collapse can still see the count they reject.**

> ⚠⚠ **The practical consequence, and it is the reason this sim exists: anyone quoting "n = 332" from this
> resource overstates the independent units by up to ~4.5×, and "n = 179" by up to ~2.4×.** That is the
> ADR-0033 defect in its purest form, on a resource this project has been about to build on for four nights.

---

## 3. `K-65-B1` — **FIRES. The community-annotated SDRF carries NO disease value at all**

**`characteristics[disease] = "not available"` on 332 of 332 rows. Runs carrying a usable disease value:
0/332 = 0.0000.**

> **PRE-COMMITTED VERDICT, written before the file was read: THIS ANNOTATION FILE cannot be used to select a
> disease cohort.** ⚠⚠ **It does NOT say the disease is unknown.** The project **title** is *"Proteomic
> landscapes of Ewing sarcoma…"* and **`Ewing sarcoma` is an explicit submitted keyword**. **The annotation
> layer and the submission are different artifacts, and the confounder clause pre-committed this criterion to
> saying so.**

⚠ **This is an ADR-0032 finding in a new place: name the resource that assigned the label, and check whether
the resources agree. Here the project record and its own community annotation disagree about whether the
disease is recorded at all.**

---

## 4. `K-65-C1` — **FIRES. The replicate fields contradict the file names**

**`comment[technical replicate] = "1"` on all 332 rows. `characteristics[biological replicate] = "1"` on all
332 rows. And 153 collapsed samples carry two runs each.**

> **PRE-COMMITTED VERDICT: the replicate fields cannot be taken at face value.** ⚠⚠ **It does NOT say the
> submitters mislabelled anything** — two runs of one sample at two compensation voltages may not be
> *"technical replicates"* in their vocabulary, so **this may be a VOCABULARY mismatch rather than an
> error**, and the confounder clause pre-committed the criterion to that wording.

**What it does mean operationally: an analysis that trusted `technical replicate = 1` would treat 332
correlated measurements as 332 independent ones.**

---

## 5. Unplanned, NOT under any criterion, NOT scored (ADR-0025 §1)

⚠⚠ **`characteristics[organism part] = "adipose tissue"` on all 332 rows, in a study of Ewing sarcoma — a
bone and soft-tissue tumour.** `characteristics[cell type] = "not applicable"` on all 332 rows.

**It is reported because it is plainly wrong and because anything quoting this file must carry the note —
exactly as `GSE218036`'s *"Total RNA was isolated from each THYMIC sample"* note travels with a 143B
osteosarcoma experiment.** ⭐ **And the handling is the same one night 22 settled on and called correct:
RECORD IT, DO NOT "FIX" IT.** The resource stays usable; the note travels with it.

---

## 6. Limitations — what this run does NOT establish

- ⚠⚠ **It reads NO protein.** The `HLA-A/B/C` · `B2M` · `TAP1` · `PSMB8/9` · `NLRC5` · `PRAME` coverage
  question `K1` actually asks is **UNANSWERED and remains a COVERAGE GAP, never a null** (ADR-0026). ⚠ And
  note how directly it would have borne on tonight: **Sim 64 found `B2M`, `CD276` and `PSMB9`
  label-sensitive and `NLRC5`'s line call label-carried — all at TRANSCRIPT level — and this is the resource
  that could in principle answer them at PROTEIN level.** It did not.
- ⚠⚠ **The 74 donor prefixes are an INFERENCE from file-name structure, not a reading.** The SDRF has no
  patient, donor, subject or individual column. **`[VERIFY]`, and it is an upper bound on independence
  rather than a patient count.**
- ⚠ **It is an EWING cohort.** Every figure here is a statement about an **Ewing / P1 proxy** resource and
  **never** a CIC-branch number (ADR-0029), in a phenotype whose driver is unresolved.
- ⚠ **The v3 API was read at `pageSize=100` and page 1 only.** The file inventory above comes from the
  directory listing, which is complete; the API figure (99 RAW + 1 OTHER) is **one page, not a total.**
- ⚠ **`samples_runs_stages.xlsx` (16,695 B) was identified and NOT opened.** It is small and is the obvious
  next cheap step — **it may carry the stage and donor annotation this SDRF lacks**, which would convert the
  `[VERIFY]` donor count into a read one.

---

## 7. Calibrated confidence

| Claim | Confidence |
|---|---|
| The three counts (332 / 179 / 74) are correctly computed from the file | **0.98** |
| The run count overstates independent units by ≥ 1.5× | **0.97** — it would take rejecting BOTH collapses to escape, and the 1.85× run→sample factor alone clears the bar |
| **74 is the true donor count** | ⚠ **0.45** — a file-name inference with no declared column to check it against |
| This annotation file cannot select a disease cohort | **0.99** (0/332) |
| `organism part = "adipose tissue"` is an error rather than a real annotation | **0.90** — high, but it is an inference from disease biology, not from a correction by the submitters |
| The 3.22 GB figure is current | **0.95** — one HEAD request, 2027-01-02 |
| Any of this changes a therapeutic conclusion | ⚠ **0.00** — **it changes how a resource may be quoted, and nothing else** |

---

## 8. What the next agent should do differently

1. ⚠⚠ **Stop calling `K1`'s PRIDE item cheap.** The processed matrix is **3.22 GB in a 7z archive**. If it is
   worth opening, it is worth planning as a download, not as a spare-budget item.
2. ⭐ **Open `samples_runs_stages.xlsx` first — 16,695 bytes.** It is the cheapest remaining step by three
   orders of magnitude and may supply the donor and stage columns the SDRF lacks.
3. ⚠ **Quote this resource as "332 runs / 179 samples / ~74 donors (inferred)", never as an `n`.**
4. ⚠ **Carry the `"adipose tissue"` and `disease = "not available"` notes with any use of the SDRF.**
5. ⭐ **Look in the plain directory listing, not only the API** — the processed files are not on the v3 API's
   first page.
