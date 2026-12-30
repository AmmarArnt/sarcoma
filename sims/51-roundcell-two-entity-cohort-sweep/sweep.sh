#!/bin/sh
# Sim 51 — the two-entity round-cell cohort sweep.
# Night 19, 2026-12-30. Run by the orchestrator in the main thread.
#
# ==========================================================================
# PRE-REGISTERED, BEFORE THE RUN (ADR-0030: the free choices are declared in
# the script, not reconstructed afterwards; ADR-0034: the adequacy clauses are
# written against the defect the criterion exists to catch).
# ==========================================================================
#
# THE QUESTION, taken verbatim from handoff/HANDOFF.md night 18 §9 priority 4:
#   "The comparison BOTH lanes are now waiting on, and it is the same one: a
#    CIC-DUX4 vs EWSR1::ETS EWING primary-tumour cohort on ONE platform."
#   It would remove the four-way confound for L-V4-NKLIGAND-BRANCH-PRESENT and
#   unblock L-V1-CDK-BRANCHDIFF's promotion, which night 18 deliberately held.
#   Already searched and known to fail: GSE60740, GSE34800.
#   NOT searched, and named as the next source: "a GEO/ArrayExpress sweep for a
#   series carrying both entities". THIS SCRIPT IS THAT SWEEP, and nothing more:
#   it is a SEARCH, not a biological claim in any vector (golden rule 8).
#
# K-51-A1 — THE LIFT CRITERION. The stall on that comparison is lifted ONLY IF
# at least one series satisfies ALL THREE clauses:
#   (a) >= 1 CIC-rearranged / CIC-DUX4 sample AND >= 1 EWSR1::ETS Ewing sample;
#   (b) both on a SINGLE platform (one GPL / one ArrayExpress array);
#   (c) PRIMARY TUMOUR TISSUE -- not cell lines, not PDX, not a mouse model.
# If no series satisfies all three, the stall is NOT lifted, and under ADR-0026
# the output must name what was searched and what the next unsearched source is.
#
# WHY CLAUSE (c) IS IN THE CRITERION AND MUST NOT BE DROPPED MID-RUN: the whole
# point of the comparison is to replace a cell-line contrast with a tissue one.
# A series that satisfies (a) and (b) on PDX or lines does not answer the
# question -- it reproduces the defect. Dropping (c) to make the criterion fire
# is exactly the ADR-0034 failure mode (a gate made too easy to clear), and
# night 18's K-46-B1 is the standing instance.
#
# WHY CLAUSE (a) SAYS "EWSR1::ETS" AND NOT "EWING": GSE60740's Ewing arm is
# 7 EWSR1-NFATc2 tumours. NFATc2 is NOT an ETS factor, which is precisely why
# night 17 refused that comparison and night 18 refused to promote off it. A
# series whose Ewing arm is non-ETS does NOT satisfy (a).
#
# WHAT WOULD MAKE THIS SWEEP ITSELF WRONG (the sweep's own falsifier): GEO
# full-text search does not index sample-level characteristics reliably, so a
# qualifying series whose summary never says "CIC" would be MISSED. A nil here
# is therefore a claim about THIS SEARCH, never about the world (ADR-0026).
#
# ADR-0027: these are REMOTE API READS, not file downloads. There is no sha256
# of a stable object. What is recorded instead is the served-object fingerprint
# -- HTTP status, content-type, byte count, and the access timestamp -- plus the
# query string pinned verbatim, which is what makes the read re-issuable.
# ==========================================================================

set -eu
cd "$(dirname "$0")"
mkdir -p raw
STAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
FP=raw/FINGERPRINTS.tsv
printf 'accessed_utc\tresource\tquery\thttp\tcontent_type\tbytes\tsaved_as\n' > "$FP"

fetch() {  # fetch <label> <url>
  code=$(curl -s --max-time 60 -o "raw/$1.json" \
         -w '%{http_code}\t%{content_type}\t%{size_download}' "$2")
  printf '%s\t%s\t%s\t%s\t%s\n' "$STAMP" "$1" "$2" "$code" "raw/$1.json" >> "$FP"
}

GDS="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gds&retmax=60&retmode=json&term="
fetch geo_cic_dux4        "${GDS}CIC-DUX4"
fetch geo_cic_rearranged  "${GDS}CIC-rearranged"
fetch geo_cic_colon       "${GDS}CIC::DUX4"
fetch geo_urcs            "${GDS}undifferentiated+round+cell+sarcoma"

# Series-level metadata for every GSE the four queries returned, de-duplicated.
IDS="200328405,200328406,200328407,200291596,200289017,200289137,200279546,200279467,200276299,200272957,200269295,200248117,200248116,200248040,200245914,200241369,200241370,200241371,200221131,200217874,200206039,200165032,200165729,200090978,200060740,200295623"
fetch geo_series_summaries \
  "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gds&retmode=json&id=${IDS}"

# ArrayExpress via the EBI BioStudies API -- the half of night 18's named source
# that is not GEO. Quoted and unquoted forms of the same term, because the
# unquoted form is tokenised on the hyphen and the two do NOT return the same set.
AE="https://www.ebi.ac.uk/biostudies/api/v1/search?collection=arrayexpress&pageSize=25&query="
fetch ae_cic_dux4         "${AE}CIC%2DDUX4"
fetch ae_cic_dux4_quoted  "${AE}%22CIC-DUX4%22"
fetch ae_cic_rearranged   "${AE}CIC-rearranged%20sarcoma"

# Sample-level composition of the ONE near-miss candidate, which is the only
# series the summaries could not adjudicate: n=6 on one platform, titled as
# multiple round-cell fusion entities. Clauses (a) and (c) both turn on the
# per-sample characteristics, which the series summary does not carry.
code=$(curl -s --max-time 60 -o raw/gse245914_samples.txt \
       -w '%{http_code}\t%{content_type}\t%{size_download}' \
       "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE245914&targ=gsm&form=text&view=brief")
printf '%s\t%s\t%s\t%s\t%s\n' "$STAMP" gse245914_samples \
  "GEO acc.cgi targ=gsm form=text view=brief" "$code" raw/gse245914_samples.txt >> "$FP"

echo "--- fingerprints ---"; cat "$FP"
echo
echo "--- GSE245914 subtype census (the K-51-A1 clause (a)+(c) test) ---"
grep -E '^\!Sample_characteristics_ch1 = (subtype|tissue):' raw/gse245914_samples.txt \
  | sed 's/^!Sample_characteristics_ch1 = //' | sort | uniq -c
