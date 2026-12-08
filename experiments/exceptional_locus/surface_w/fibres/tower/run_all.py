# Written with Claude (an AI model). Fake Selmer set of F_tau for all tau=r+is, 0<s<r<=R, gcd 1, r-s odd.
import sys, json, time
from math import gcd
sys.path.insert(0, '.')
from fibre_selmer import selmer
R = int(sys.argv[1]); GB = int(sys.argv[2])
out = {}
for r in range(2, R+1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        t = time.time(); S = selmer(r, s, goodbound=GB)
        und = {p: v[1] for p, v in S['info'].items() if v[1]}
        extra = [c for c in S['sel'] if c not in S['deg']]
        missing = [c for c in S['deg'] if c not in S['sel']]
        out[f"{r},{s}"] = dict(skipped=S['skipped'], s1=S['s1'], s2=S['s2'], bad=S['bad'], ncand=S['ncand'], sel=S['sel'], deg=S['deg'], extra=extra, missing=missing, undet=und)
        print((r, s), 'N=', r*r+s*s, 'ncand', S['ncand'], '|sel|', len(S['sel']), 'extra', extra, 'missing', missing, 'undet', und, 'skipped', S['skipped'], f"{time.time()-t:.1f}s", flush=True)
json.dump(out, open(f'sel_R{R}_G{GB}.json', 'w'))
