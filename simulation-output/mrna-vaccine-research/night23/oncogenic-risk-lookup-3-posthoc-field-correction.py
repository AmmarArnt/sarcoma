"""POST-HOC, declared as such. Lookup 1 pre-declared TMB_NONSYNONYMOUS as study B's TMB field. Its values are
multiples of 1/30 (count / 30 Mb), i.e. on a scale that does not match the paper's own stated pan-sarcoma median
(2.4 mut/Mb, IQR 0.8-4.0). MUTATION_LOAD reproduces that published median/IQR exactly (2.4224 / 0.8075-4.0373), so it
is the field used below. Strata, estimator and reading are unchanged; no threshold was moved. Input: the
cBioPortal response saved by lookup 1 (path below)."""
import json,collections,numpy as np,sys
p=sys.argv[1]  # path to sarcoma_msk_2022_sample.json as served 2027-01-02
rows=json.load(open(p)); samp=collections.defaultdict(dict)
for r in rows: samp[r['sampleId']].update({r['clinicalAttributeId']:r['value'],'pid':r['patientId']})
allt=np.array([float(x['MUTATION_LOAD']) for x in samp.values()])
print('pan-sarcoma MUTATION_LOAD median %.4f IQR %.4f-%.4f n=%d (paper states 2.4, 0.8-4.0)'%(np.median(allt),*np.percentile(allt,[25,75]),len(allt)))
for lab in ['Undifferentiated Round Cell Sarcoma/Ewing-Like','Ewing','Desmoplastic Small Round Cell Tumor']:
    v=[x for x in samp.values() if x.get('CANCER_TYPE_DETAILED')==lab]; t=np.array([float(x['MUTATION_LOAD']) for x in v])
    nz=t[t>0]
    print(f"{lab}: n_samples={len(v)} n_patients={len({x['pid'] for x in v})} median={np.median(t):.2f} IQR={np.percentile(t,25):.2f}-{np.percentile(t,75):.2f} max={t.max():.2f} n>=10: {(t>=10).sum()} min_nonzero(1 mutation)={nz.min():.3f}")
