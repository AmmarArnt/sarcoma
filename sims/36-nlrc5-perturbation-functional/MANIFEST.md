# Sim 36 — data manifest

Night 13, **2026-12-26**. All downloads performed in this session. All sha256 values below were
**computed in this session** from the bytes actually received (ADR-0027). Nothing was copied from a
landing page, a metadata record or a previous night.

Interpreter: `/Users/ammararnautovic/code/sarcoma/.venv/bin/python` (pandas 2.3.3, numpy 2.4.6,
scipy 1.17.1, Python 3.13.18).

---

## 1. GEO — GSE202852 (the paired siRNA knockdown arm, Part B)

**"Transcription and splicing regulation by NLRC5 shape the interferon response in human pancreatic
β-cells [RNA-seq]"**, *Homo sapiens*, 48 samples.
Design, verbatim from the series record: *"Comparative gene expression profiling analysis of RNA-seq
data for EndoC-βH1 cells exposed, or not, to IFNa with or without KD of NLRC5"* —
**2 (siCT / siNLRC5) × 2 (NT / IFNα) × 2 (8 h / 24 h) × 6 biological replicates**
(exp166, exp169, exp175, exp179, exp182, exp185).

| File | URL | bytes | sha256 (computed in session) |
|---|---|---|---|
| `GSE202852_processed_data.tsv.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE202nnn/GSE202852/suppl/GSE202852_processed_data.tsv.gz` | 6,226,765 | `096e90c3fbdeb941ec11b13ffd2dd46dc672ef58347c4825d18868ca5d1bda0a` |
| `GSE202852_family.soft.gz` | `https://ftp.ncbi.nlm.nih.gov/geo/series/GSE202nnn/GSE202852/soft/GSE202852_family.soft.gz` | 6,144 | `243fa26ff7fc68f9401b9cc909e2eba552fb45fdd82416ba8e94071e5e8b42b4` |

**Unit as deposited:** 60,237 rows × 48 sample columns of TPM-like processed expression values
(`ensembl_ID`, `gene_name`, `gene_type` + one column per sample). *INS* reads ≈ 1 × 10⁵ and *ACTB*
≈ 1.8 × 10³, consistent with a per-million-scaled unit; **the deposit does not state the unit in the
supplementary file itself**, and this is recorded rather than assumed away. Every statistic in Part B
is a within-sample paired ratio, which is insensitive to the scale factor but **not** to the
normalisation — see Sim 37, which is about exactly that.

## 2. LINCS L1000 — *NLRC5* CRISPR-knockout signatures (Part C)

Discovered through the **SigCom LINCS metadata API**
(`POST https://maayanlab.cloud/sigcom-lincs/metadata-api/signatures/find`, filter
`{"meta.pert_name": "NLRC5"}`), which returned **21 records: 20 per-well characteristic-direction
(CD) signatures + 1 cross-line mean signature**, all `pert_type = "CRISPR Knockout"`, all
`pert_time = 96 h`, `data_level = 5`, `creation_time 2021-05-24`.

**Cell lines (10, two wells each — H01 and J21, plate family `XPR021`):** A375 (melanoma), A549 (lung
cancer), AGS (gastric adenocarcinoma), BICR6 (carcinoma), ES2 (ovarian carcinoma), HT29 (colon
adenocarcinoma), MCF7 (breast adenocarcinoma), PC3 (prostate adenocarcinoma), U251MG (astrocytoma),
YAPC (pancreatic carcinoma). **None is a sarcoma line.**

Each file: `https://lincs-dcic.s3.amazonaws.com/LINCS-sigs-2021/cd/xpr/L1000_LINCS_DCIC_<local_id>.tsv`,
216–217 kB, two columns (`symbol`, `CD-coefficient`), **12,327 genes**. Per-file sha256 computed in
session is in `provenance.json` (committed, copied from `data/provenance.json`) under `lincs_nlrc5[*].sha256_computed_in_session`.

### ⚠ CHECKSUM DISCREPANCY — recorded, not smoothed over

The SigCom metadata record carries its own `sha256` and `md5` fields. **For all 20 files the
in-session sha256 differs from the sha256 in the metadata record (20/20), and the in-session md5
differs from the metadata `md5` too.** The transfer is nevertheless verified intact:

* **the in-session md5 equals the S3 `ETag` for 20/20 files** (checked by a `HEAD` on each object;
  e.g. `XPR021_A375.311_96H_H01_NLRC5.tsv`, 216,831 bytes, ETag
  `c7bffbe4606a9b9c221b305b24ce3484` = local md5), and `Content-Length` equals the bytes on disk.

So the bytes analysed are byte-for-byte the object the `persistent_id` serves; **the checksums in the
metadata record describe some other serialisation of the same signature and must not be quoted as
checksums of the file used.** This is ADR-0027's "never copy a checksum from a landing page" earning
its keep: had the published value been transcribed, this manifest would have asserted bytes this
session never received.

## 3. LINCS L1000 — line-matched null (Part C and Part D)

**150 further CRISPR-KO CD signatures, 15 per cell line**, selected by a rule declared in
`fetch_sim36.py` **before** the run: the first 15 CRISPR-KO signatures the metadata API returns for
that cell line, in API order, excluding *NLRC5* and any class-I module gene. No reselection and no
filtering on the result. 93 distinct knocked-out genes (*ABCA1* … *TRIM28*; full list in
`provenance.json`). Per-file sha256 computed in session, same file.

`provenance.json` at this sim's root is a **committed copy** of `data/provenance.json` — `data/` is
gitignored (`sims/.gitignore`), so the checksums are preserved outside it rather than lost with the
cache.

## 4. Search provenance (Part A, ADR-0026)

`partA_searches.json` records **31 searches** with the exact query string and the exact count.
Live endpoints used this session: `encodeproject.org/search` (HTTP 200),
`remap.univ-amu.fr/api/v1/info/byTarget` (200 for the *RFX5* control, **HTTP 500 for *NLRC5***),
`maayanlab.cloud/sigcom-lincs/metadata-api` (200), NCBI E-utilities `esearch` on `gds` and `pubmed`
(200), `lincs-dcic.s3.amazonaws.com` (200). **Named blocks, not absences:** clue.io's L1000 API
(account key required, not queried); DepMap PRISM (JS bot gate, ninth night); a combined
`cell_line=A673 AND pert_type=CRISPR Knockout` SigCom query returned **HTTP 504**.

## 5. Grounding

`scripts/openmed_ner.py --check` → **exit 0** (all nine model weights cached, Hub HTTP 200).
`--team v4-lead`, `--team v3-synthetic-lethality` and `--team v1-lead` were each run over
`entities.txt` (49 `". "`-joined entities, the night-9 formatting fix applied) → **exit 0** each,
**249 spans** in the union. **47/49 entities recognised.** The two not recognised are
*"CRISPR knockout"* and *"antigen presentation"* — technique and process phrases, not gene, drug or
disease names, which is the expected failure mode for these models. No score was invented.
