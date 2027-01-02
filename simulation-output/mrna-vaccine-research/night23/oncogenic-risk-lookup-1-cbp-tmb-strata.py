"""Night 23 oncogenic-risk lookup (NOT a sim; scratch; no sims/ dir).
ADR-0030 declarations, written BEFORE the data were opened:
  Question : do the two cBioPortal-served sarcoma studies carry ANY sample whose provider label names CIC
             (regex  \bCIC\b|CIC-|DUX4 , case-insens.) and, if so, what is its TMB?  And what is the TMB of the
             nearest round-cell strata (labels matching round|Ewing|undifferentiated small)?
  Studies  : sarcoma_mskcc_2022 (TMB field CVR_TMB_SCORE) ; sarcoma_msk_2022 (TMB field TMB_NONSYNONYMOUS)
  Label fields searched : CANCER_TYPE, CANCER_TYPE_DETAILED, ONCOTREE_CODE, FINAL_DIAGNOSIS, INITIAL_DIAGNOSIS
  Estimator: median and IQR (numpy percentile, linear interpolation) of the study's own TMB field, per label stratum.
  n        : n_samples AND n_patients (unique patientId)  (ADR-0033). Where they differ the smaller is the n.
  Detection floor: a label match needs the provider label itself to contain CIC. A zero is a zero for the LABEL
             field only; it does not say no CIC-rearranged tumour is inside another stratum (ADR-0032).
  Verdict rule (pre-committed): zero label hits  => 'not found as a labelled stratum' (NOT 'no CIC cases exist').
"""
import json, re, sys, collections
import numpy as np
cfg={'sarcoma_mskcc_2022':'CVR_TMB_SCORE','sarcoma_msk_2022':'TMB_NONSYNONYMOUS'}
labfields=['CANCER_TYPE','CANCER_TYPE_DETAILED','ONCOTREE_CODE','FINAL_DIAGNOSIS','INITIAL_DIAGNOSIS']
cic=re.compile(r'\bCIC\b|CIC-|DUX4',re.I); rc=re.compile(r'round|ewing|undifferentiated small',re.I)
for s,tf in cfg.items():
    rows=json.load(open(f'/tmp/n23/api/{s}_sample.json'))
    samp=collections.defaultdict(dict)
    for r in rows:
        samp[r['sampleId']].update({r['clinicalAttributeId']:r['value'],'patientId':r['patientId']})
    print('=====',s,'records(clinical-data rows)',len(rows),'n_samples',len(samp),'n_patients',len({v['patientId'] for v in samp.values()}))
    hits=[(sid,f,v[f]) for sid,v in samp.items() for f in labfields if f in v and cic.search(str(v[f]))]
    print('CIC-label hits:',len(hits), hits[:10])
    # strata by best detailed label
    strata=collections.defaultdict(list); pats=collections.defaultdict(set)
    for sid,v in samp.items():
        lab=v.get('CANCER_TYPE_DETAILED') or v.get('ONCOTREE_CODE') or 'NA'
        strata[lab].append(v); pats[lab].add(v['patientId'])
    print('all distinct CANCER_TYPE_DETAILED labels:',len(strata))
    for lab in sorted(strata):
        if rc.search(lab) or cic.search(lab):
            vals=[float(x[tf]) for x in strata[lab] if tf in x and x[tf] not in ('','NA',None)]
            st='n/a' if not vals else f'median {np.median(vals):.2f} IQR {np.percentile(vals,25):.2f}-{np.percentile(vals,75):.2f} max {max(vals):.1f}'
            print(f'  [{lab}] n_samples={len(strata[lab])} n_patients={len(pats[lab])} n_with_TMB={len(vals)} {st}')
    # other label fields with round/Ewing-like
    for f in ['ONCOTREE_CODE','FINAL_DIAGNOSIS','INITIAL_DIAGNOSIS']:
        c=collections.Counter(v[f] for v in samp.values() if f in v and rc.search(str(v[f])))
        if c: print(' ',f,dict(c))
    print('  pan-sarcoma TMB median (all samples with TMB):', end=' ')
    allv=[float(v[tf]) for v in samp.values() if tf in v and v[tf] not in ('','NA',None)]
    print(f'{np.median(allv):.2f} n={len(allv)}')
