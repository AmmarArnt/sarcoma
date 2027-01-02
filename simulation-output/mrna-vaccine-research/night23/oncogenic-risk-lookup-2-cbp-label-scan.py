"""Night 23 scratch lookup (not a sim). ADR-0030 declaration written BEFORE the fetch:
 Question: does any sample in the listed public cBioPortal studies carry a provider label naming CIC or DUX4
           (regex  \bCIC\b|CIC-|CIC::|DUX4 , case-insens.) in ANY of its SAMPLE-level clinical values?
 Fields   : every SAMPLE-level clinical attribute value (string match), plus patient-level where returned.
 Output   : per study n_samples, n_patients, n label hits, label strings; and a count of 'Ewing-like|round cell|undifferentiated'
            labels for orientation only.
 Verdict rule: zero hits => 'no CIC-named label in this study' (a LABEL claim; a CIC tumour can sit under another label - ADR-0032).
 Served-object fingerprint (ADR-0027): sha256 of the bytes received is printed; no upstream checksum exists."""
import urllib.request, json, re, hashlib, sys, time, collections
studies=sys.argv[1:]
cic=re.compile(r'\bCIC\b|CIC-|CIC::|DUX4',re.I); oth=re.compile(r'ewing-like|round cell|round-cell|undifferentiated',re.I)
for s in studies:
    url=f'https://www.cbioportal.org/api/studies/{s}/clinical-data?clinicalDataType=SAMPLE&projection=SUMMARY&pageSize=100000&pageNumber=0'
    raw=None
    for attempt in range(3):
        try:
            raw=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-client'}),timeout=100).read(); break
        except Exception as e:
            err=str(e); time.sleep(3)
    if raw is None: print(f'{s}: FETCH FAILED ({err})',flush=True); continue
    rows=json.loads(raw)
    samples={r['sampleId'] for r in rows}; pats={r['patientId'] for r in rows}
    hits=[(r['sampleId'],r['clinicalAttributeId'],r['value']) for r in rows if cic.search(str(r['value']))]
    o=collections.Counter(r['value'] for r in rows if oth.search(str(r['value'])) and r['clinicalAttributeId'] in ('CANCER_TYPE_DETAILED','ONCOTREE_CODE','CANCER_TYPE','FINAL_DIAGNOSIS','DIAGNOSIS','HISTOLOGY'))
    print(f'{s}: sha256={hashlib.sha256(raw).hexdigest()[:16]} bytes={len(raw)} n_samples={len(samples)} n_patients={len(pats)} CIC/DUX4-label hits={len(hits)} {hits[:5]} | round/undiff/Ewing-like labels={dict(o.most_common(6))}',flush=True)
