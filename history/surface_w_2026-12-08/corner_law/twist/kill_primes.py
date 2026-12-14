# Written with Claude (an AI model). push4_twist: which primes l kill the fibres locally, with (k/l) and l mod 8.
import json, glob, collections, sys
from sympy import legendre_symbol
out = []
for f in sorted(glob.glob('census_k*.jsonl')):
    R = [json.loads(x) for x in open(f)]
    k = R[0]['k']
    c = collections.Counter(); sol = 0; nonempty = 0
    for d in R:
        if d['insol']:
            l = d['insol'][0]; c[(l, l % 8, legendre_symbol(k % l, l))] += 1
        else:
            sol += 1; nonempty += (d['nsel'] > 0)
    out.append((f.split('/')[-1], k, len(R), sol, nonempty, sorted(c.items(), key=lambda x: -x[1])))
for o in out:
    print(o[0], 'k', o[1], 'fibres', o[2], 'locally soluble at all primes used', o[3], 'non-empty Selmer', o[4])
    print('   killing prime (l, l mod 8, (k/l)): count ->', o[5])
