"""Night 23 scratch lookup 4 (NOT a sim). ADR-0030 declaration written BEFORE the query:
 Question : does the structural-variant profile of each of the two sarcoma studies contain ANY SV record with CIC
            (Entrez 23152) as either partner? If yes: partner, sample's provider label, and that sample's TMB field
            (study A CVR_TMB_SCORE; study B MUTATION_LOAD — the field validated in lookup 3).
 Estimator: a count and a list. No threshold.
 Detection floor: a zero is a zero for the SV PROFILE AS SERVED. CIC::DUX4 lies partly in the D4Z4 repeat where short-read
            DNA capture/callers fail (PMID 24950227; CASE-BASELINE §2 addendum), MSK-IMPACT is a DNA panel, and whether CIC
            is on the FoundationOne Heme RNA bait list is NOT established here. So zero => 'no CIC SV call in the served
            profile', never 'no CIC-rearranged tumour in the cohort'.
 Pre-committed reading: >=1 hit => report n_patients, partner, stratum label; 0 hits => 'not found in the served SV profile'."""
import urllib.request, json, collections, hashlib
for study,tmbf in [('sarcoma_msk_2022','MUTATION_LOAD'),('sarcoma_mskcc_2022','CVR_TMB_SCORE')]:
    body=json.dumps({"molecularProfileIds":[f"{study}_structural_variants"],"entrezGeneIds":[23152]}).encode()
    req=urllib.request.Request('https://www.cbioportal.org/api/structural-variant/fetch?projection=SUMMARY',data=body,headers={'Content-Type':'application/json','Accept':'application/json','User-Agent':'research-client'})
    try:
        raw=urllib.request.urlopen(req,timeout=100).read()
    except Exception as e:
        print(study,'FETCH FAILED',e, getattr(e,'read',lambda:b'')()[:300]); continue
    d=json.loads(raw); print(study,'SV records with CIC as a partner:',len(d),'sha256',hashlib.sha256(raw).hexdigest()[:16])
    for r in d[:50]:
        print('  ',r.get('sampleId'),r.get('site1HugoSymbol'),'|',r.get('site2HugoSymbol'),'|',r.get('variantClass'),'|',r.get('svStatus'),'|',r.get('eventInfo'))
    # control: number of SV records in the profile overall for any gene (to show the endpoint returns data)
    body2=json.dumps({"molecularProfileIds":[f"{study}_structural_variants"],"entrezGeneIds":[2130]}).encode()  # EWSR1 as positive control
    req2=urllib.request.Request('https://www.cbioportal.org/api/structural-variant/fetch?projection=SUMMARY',data=body2,headers={'Content-Type':'application/json','Accept':'application/json','User-Agent':'research-client'})
    try:
        d2=json.loads(urllib.request.urlopen(req2,timeout=100).read()); print('   control (EWSR1 as a partner):',len(d2),'records; partners:',collections.Counter((r.get('site1HugoSymbol'),r.get('site2HugoSymbol')) for r in d2).most_common(4))
    except Exception as e: print('   control FAILED',e)
