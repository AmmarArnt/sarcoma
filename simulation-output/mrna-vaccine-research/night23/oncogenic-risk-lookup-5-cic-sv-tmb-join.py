"""Night 23 scratch lookup 5 (NOT a sim). ADR-0030 / ADR-0032 / ADR-0033 declarations, written after lookup 4 showed CIC SV records
exist but BEFORE any TMB was joined to them:
 Tiering of an SV record (fixed from the repo's own D1/D2 partner list and the literature, NOT from any TMB value):
   T1 = CIC paired with DUX4 (canonical, D1)                             -> 'CIC::DUX4'
   T2 = CIC paired with NUTM1, FOXO4 or LEUTX (repo D2 set; NUTM2A/B absent from the served records) -> 'CIC::non-DUX4 partner'
   T3 = CIC paired with DUX4L4 (a DUX4-family paralog, NOT in the repo's D1/D2 list) -> reported separately, not pooled into T1
   T4 = every other CIC SV record (blank partner, intergenic, intragenic, random partner) -> 'CIC SV of uncertain significance'; NOT
        counted as CIC-rearranged sarcoma.
 Unit     : n_samples AND n_patients per tier per study (ADR-0033; one row per distinct patient; where they differ the smaller is the n).
 Estimator: the individual TMB values are listed (n is small; a median would hide the granularity), plus median and range.
            Study A field CVR_TMB_SCORE (MSK-IMPACT). Study B field MUTATION_LOAD (validated against the paper's own median in lookup 3).
 Label    : provider label = the study's CANCER_TYPE_DETAILED for that sample (ADR-0032); disagreement between SV call and label is reported.
 Detection: TMB granularity = one mutation = ~0.8-0.9 mut/Mb on these panels; a value of 0 and a value of 0.9 differ by one mutation.
 No pooling across studies (patient overlap between two sarcoma programs cannot be excluded).
 Pre-committed reading: nothing here is a CIC-restricted *cohort* TMB; it is the TMB of the samples that carry a served CIC SV call."""
import urllib.request, json, collections, numpy as np
def sv(study):
    body=json.dumps({"molecularProfileIds":[f"{study}_structural_variants"],"entrezGeneIds":[23152]}).encode()
    req=urllib.request.Request('https://www.cbioportal.org/api/structural-variant/fetch?projection=SUMMARY',data=body,headers={'Content-Type':'application/json','Accept':'application/json','User-Agent':'research-client'})
    return json.loads(urllib.request.urlopen(req,timeout=100).read())
def tier(r):
    a,b=r.get('site1HugoSymbol') or '',r.get('site2HugoSymbol') or ''
    p=b if a=='CIC' else a
    if a=='CIC' and b=='CIC': return 'T4'
    if p=='DUX4': return 'T1'
    if p in ('NUTM1','FOXO4','LEUTX'): return 'T2'
    if p=='DUX4L4': return 'T3'
    return 'T4'
for study,tmbf in [('sarcoma_msk_2022','MUTATION_LOAD'),('sarcoma_mskcc_2022','CVR_TMB_SCORE')]:
    rows=json.load(open(f'/tmp/n23/api/{study}_sample.json')); samp=collections.defaultdict(dict)
    for r in rows: samp[r['sampleId']].update({r['clinicalAttributeId']:r['value'],'pid':r['patientId']})
    recs=sv(study); by=collections.defaultdict(dict)
    for r in recs:
        t=tier(r); by[t].setdefault(r['sampleId'],[]).append((r.get('site1HugoSymbol'),r.get('site2HugoSymbol')))
    print('=====',study,'SV records',len(recs))
    for t in ['T1','T2','T3','T4']:
        ids=sorted(by[t]); pats={samp.get(i,{}).get('pid') for i in ids}
        vals=[]; lines=[]
        for i in ids:
            s=samp.get(i,{}); v=s.get(tmbf); lab=s.get('CANCER_TYPE_DETAILED','<sample not in clinical table>')
            partners=sorted({(a if b=='CIC' else b) or '-' for a,b in by[t][i]})
            lines.append(f'      {i} partner={partners} label={lab!r} {tmbf}={v}')
            if v not in (None,''): vals.append(float(v))
        summ='n/a' if not vals else f'median {np.median(vals):.2f} min {min(vals):.2f} max {max(vals):.2f} n_with_TMB {len(vals)}'
        print(f'  {t}: n_samples={len(ids)} n_patients={len(pats)} | {summ}')
        if t in ('T1','T2','T3'): print('\n'.join(lines))
    t4labs=collections.Counter(samp.get(i,{}).get('CANCER_TYPE_DETAILED') for i in by['T4']); print('  T4 label distribution:',dict(t4labs.most_common(6)))
