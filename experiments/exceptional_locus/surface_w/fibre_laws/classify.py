# Written with Claude (an AI model). Aggregate the pair images (e/e0, f) at bad primes by prime type and p mod 16;
# pair-only Selmer set with bad primes only and with good primes < G added. Usage: classify.py R0 R1 G out.json
import sys, json, itertools
from math import gcd
from collections import defaultdict
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import pairs as P, fibre_selmer as F
R0, R1, G, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
agg = defaultdict(set); res = {}
for r in range(R0, R1 + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        A = P.analyse(r, s, goodbound=G)
        tA = A['tA']; good = [p for p in A['kills'] if P.ptype(p, r, s) == 'good']
        badk = {p: k for p, k in A['kills'].items() if p not in good}
        alive_bad = [c for c in A['cands'] if all(c not in k for k in badk.values())]
        for p, img in A['imgs'].items():
            t = P.ptype(p, r, s)
            if t == 'good': continue
            e0 = P.gc(tA, p)
            rel = tuple(sorted((P.mul(e, e0, p), f) for (e, f) in img))
            agg[(t.replace('^2', ''), p % 16 if p != 2 else 2)].add(rel)
        okA = {c[0] for c in alive_bad} == {tA}; okB = {c[1] for c in alive_bad} == {1}
        okA2 = {c[0] for c in A['alive']} == {tA}; okB2 = {c[1] for c in A['alive']} == {1}
        miss = (tA, 1) not in A['alive']
        res[f'{r},{s}'] = dict(alive_bad=alive_bad, alive=A['alive'], tA=tA, und=A['und'], skipped=A['skipped'])
        print((r, s), 'bad-only: A', okA, 'B', okB, len(alive_bad), '| +good: A', okA2, 'B', okB2, 'MISSING' if miss else '', 'und', A['und'], flush=True)
print('--- pair images (e/e0, f) at bad primes by (type, p mod 16) ---')
for k in sorted(agg, key=str): print(k, sorted(agg[k]))
json.dump(dict(res=res, agg={str(k): [list(map(list, x)) for x in v] for k, v in agg.items()}), open(out, 'w'))
