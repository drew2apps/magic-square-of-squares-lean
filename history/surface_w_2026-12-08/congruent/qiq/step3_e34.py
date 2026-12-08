# Written with Claude (an AI model). Tier D. Step 3a: E_12 and E_34 ranks over Q(i) (via Q-reductions) on the
# 48 survivors, both fibres. F_tau side uses (tau, kappa); F_sigma side uses (sigma, kappa') with kappa' from gcd form.
import sys, json, time
sys.path.insert(0, '.')
from qiq_lib import *
S = json.load(open('survivors48.json'))
cache = {}
out = []
for x in S:
    row = dict(tau=x['tau'], sigma=x['sigma'])
    for side, (base, other) in (('T', (x['tau'], x['sigma'])), ('S', (x['sigma'], x['tau']))):
        k = kappas_gcd(tuple(base), tuple(other))
        key12 = (tuple(base), core(k[0]*k[1])); key34 = (tuple(base), core(k[2]*k[3]))
        if ('12',) + key12 not in cache: cache[('12',) + key12] = rank_E12(tuple(base), key12[1])
        if ('34',) + key34 not in cache: cache[('34',) + key34] = rank_E34(tuple(base), key34[1])
        row[side] = dict(base=base, kappa=list(k), E12=list(cache[('12',) + key12]), E34=list(cache[('34',) + key34][:2]),
                         E34parts=[list(p) for p in cache[('34',) + key34][2]])
    out.append(row)
    print(x['tau'], x['sigma'], '| F_tau: kappa', row['T']['kappa'], 'E12', row['T']['E12'], 'E34', row['T']['E34'], row['T']['E34parts'],
          '| F_sig: kappa', row['S']['kappa'], 'E12', row['S']['E12'], 'E34', row['S']['E34'], row['S']['E34parts'], flush=True)
json.dump(out, open('step3_e34.json', 'w'))
n0 = sum(1 for r in out if r['T']['E34'][1] == 0 or r['S']['E34'][1] == 0)
print('survivors with a PROVED rank-0 E_34 on some side:', n0, 'of', len(out))
