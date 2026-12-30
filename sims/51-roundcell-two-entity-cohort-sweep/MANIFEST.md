# MANIFEST — Sim 51, the two-entity round-cell cohort sweep

**Accessed 2026-12-30T00:20:30Z** (one read re-issued at 00:21:0xZ; see §2). Night 19.
Run by the orchestrator in the main thread.

## 1. ⚠ There is no sha256 in this manifest, and that is the correct form (ADR-0027)

Every read here is a **remote API read against a live query endpoint**, not a download of a stable object.
**There is no fixed artifact to digest**, and a sha256 over a query response would be a fingerprint of one
moment that no later run can reproduce — the counts rise as GEO and ArrayExpress accession new series.
ADR-0027 asks for the **served-object fingerprint** instead:

- **HTTP status**, **content-type** and **byte count** of each response, and the **access timestamp**;
- the **query string pinned verbatim**, which is what makes the read re-issuable;
- the raw response **saved to disk** in `raw/`, so the adjudication in `RESULTS.md` can be checked against
  the bytes that were actually parsed rather than against a re-fetch.

All ten reads are tabulated in **`raw/FINGERPRINTS.tsv`** (written by `sweep.sh`, one row per read).

## 2. Sources

| # | Resource | Endpoint | Query (verbatim) | Response |
|---|---|---|---|---|
| 1 | **NCBI GEO DataSets** | `eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi` `db=gds` `retmax=60` | `term=CIC-DUX4` | 200, `application/json`, 1,010 B → `raw/geo_cic_dux4.json` |
| 2 | " | " | `term=CIC-rearranged` | 200, 672 B → `raw/geo_cic_rearranged.json` |
| 3 | " | " | `term=CIC::DUX4` | 200, 1,145 B → `raw/geo_cic_colon.json` |
| 4 | " | " | `term=undifferentiated+round+cell+sarcoma` | 200, 1,182 B → `raw/geo_urcs.json` |
| 5 | **NCBI GEO DataSets** | `esummary.fcgi` `db=gds` | `id=` 26 de-duplicated GSE UIDs (listed in `sweep.sh`) | ⚠ **attempt 1: HTTP 429, 86 B — RATE-LIMITED, NOT EMPTY.** Re-issued after a pause: **200, 254,909 B, 26 series** → `raw/geo_series_summaries.json`. **Both attempts are rows in `raw/FINGERPRINTS.tsv`.** |
| 6 | **EBI BioStudies / ArrayExpress** | `www.ebi.ac.uk/biostudies/api/v1/search` `collection=arrayexpress` `pageSize=25` | `query=CIC%2DDUX4` | 200, 896 B → `raw/ae_cic_dux4.json` |
| 7 | " | " | `query=%22CIC-DUX4%22` | 200, 900 B → `raw/ae_cic_dux4_quoted.json` |
| 8 | " | " | `query=CIC-rearranged%20sarcoma` | 200, 14,499 B → `raw/ae_cic_rearranged.json` |
| 9 | **NCBI GEO** (sample-level) | `www.ncbi.nlm.nih.gov/geo/query/acc.cgi` `targ=gsm` `form=text` `view=brief` | `acc=GSE245914` | 200, `geo/text`, 12,781 B → `raw/gse245914_samples.txt` |

**Both ArrayExpress query forms were issued deliberately**, quoted and unquoted: the unquoted form is
tokenised on the hyphen and the two do **not** in general return the same set. Here they agree — both
return `totalHits = 1`, the same accession — and the agreement is itself part of the nil.

**Nothing was downloaded into the repository cache**, no series matrix was fetched, and **no expression
value was read**. This sweep reads **catalogue metadata only**: accessions, titles, sample counts,
platform identifiers, assay types, and one series' per-sample characteristics.

## 3. Labelling resources, and who assigned each label (ADR-0032)

⚠ **Every entity label in `RESULTS.md` §4 is a GEO SUBMITTER'S annotation, cross-checked against no second
resource.** There was nothing to cross-check: these are series-level subtype strings, not cell lines with
RRIDs, so the per-line RRID check ADR-0032 asks for on an `n ≤ 5` branch **does not apply and was not run**.
The consequence is recorded rather than glossed:

- **`GSE245914`'s Ewing arm is labelled `subtype: Ewing sarcoma` with NO fusion stated at sample level.**
  Whether it is **EWSR1::ETS** — the clause (a) requirement — is therefore **unestablished.** The resource
  that assigned the label is the **GEO submitter**, and it did not say.
- **`GSE245914`'s CIC arm is one sample labelled `subtype: CIC-DUX4 sarcoma`**, on the same authority, with
  **no junction, no RRID and no second resource.**
- **`n_patients` is unestablished for every series in this manifest** (ADR-0033). `GSE245914`'s 2 Ewing PDX
  may derive from 2 patients or fewer; nothing in the metadata says.

## 4. Grounding

`python scripts/openmed_ner.py --team orchestrator --text-file entities.txt --format tsv` →
**exit 0**, **37 rows** → `grounding.tsv`. 24 entities submitted.

⚠ **A COVERAGE GAP, recorded with no score invented — the third consecutive night one has been recorded
rather than worked around.** **19 of 24 entities grounded. Five returned NO SPAN, and all five are bare
gene symbols: `POLE`, `CDK2`, `CDK9`, `MYC`, `CBP`.** Meanwhile **`DNA polymerase epsilon` — the
spelled-out name of the same gene as `POLE` — DID ground.** So the `orchestrator` team's model grounds
disease names, fusion names, spelled-out protein names and even `patient-derived xenograft`, but **misses
short bare gene symbols**, which are exactly the tokens a sim's `entities.txt` is most likely to contain.
Night 18 recorded a neighbouring gap (`A-673` and `TE-441-T` returned no span while `IB120` did — cell-line
identifiers). **Grounding is not fact-checking and not tiering**, so nothing in `RESULTS.md` rests on it;
the gap is logged because the next night should know the tool's blind spot before relying on a clean exit
code.

## 5. What a re-run will and will not reproduce

⚠ **This sweep is NOT byte-reproducible, by construction, and that is declared here rather than discovered
later** (ADR-0030). `sh sweep.sh` re-issues all ten reads. The **adjudication logic** and the clause
assignments in `RESULTS.md` §4 are reproducible from the saved `raw/` payloads. The **counts are not**:
`count` and `totalHits` rise as the repositories accession new series. **A future run returning MORE is
expected behaviour, not a discrepancy, and must not be read as one.** What pins tonight's read is
`raw/FINGERPRINTS.tsv` plus the saved payloads, not a digest.
