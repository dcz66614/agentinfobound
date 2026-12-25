import json,sys,hashlib,os
sys.path.insert(0,'src')
s=json.load(open('results/summary.json')); rec=json.load(open('results/records.json'))
assert s['records']==len(rec)
# recompute overall rate for oracle from records
import numpy as np
for pol in s['overall']:
    sub=[r for r in rec if r['policy']==pol]
    assert abs(np.mean([r['rate'] for r in sub])-s['overall'][pol]['rate'])<1e-12, pol
assert 'generated from results/summary.json' in open('RESULTS_SUMMARY.md').read()
print('verify_all OK',s['cells'],s['records'])
