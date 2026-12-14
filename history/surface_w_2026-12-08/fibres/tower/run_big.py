# Written with Claude (an AI model). Same descent as fibre_selmer.selmer, but candidates are built coordinate by
# coordinate (order d_w, d3, d4, d1, d2) and pruned with the projections of each local image (needed for many primes).
import sys, json, time, itertools
from math import gcd
sys.path.insert(0, '.')
import fibre_selmer as F
ORDER = [4, 2, 3, 0, 1]
def selmer_big(r, s, goodbound=200):
    s1, s2, fs = F.forms(r, s)
    bad = F.bad_primes(fs)
    lists = F.candidates(fs, s1, s2)
    primes = [q for q in bad if q <= F.PMAX] + [q for q in range(5, goodbound, 4) if all(q % k for k in range(2, int(q**.5)+1)) and q not in bad]
    projs = {}
    und = {}
    for p in primes:
        img, u, nd = F.local_image(fs, p, maxdiscs=1500000)
        if u: und[p] = u; continue   # incomplete image: do not use this prime (keeps the upper bound valid)
        projs[p] = [set(tuple(t[j] for j in ORDER[:k]) for t in img) for k in range(1, 6)]
    partial = [()]
    for k in range(5):
        new = []
        for t in partial:
            for d in lists[ORDER[k]]:
                u = t + (d,)
                if all(tuple(F.cls_of(x, p) for x in u) in projs[p][k] for p in projs): new.append(u)
        partial = new
    sel = sorted(tuple(t[ORDER.index(j)] for j in range(5)) for t in partial)
    deg = sorted({tuple(F.sqfree(v) for v in (2*abs(s1+s2), 2*abs(s1-s2), 2, 2, 2)),
                  tuple(F.sqfree(v) for v in (abs(s1-s2), abs(s1+s2), 2, 2, 1))})
    n = 1
    for l in lists: n *= len(l)
    return dict(s1=s1, s2=s2, ncand=n, sel=sel, deg=deg, undet=und, skipped=[q for q in bad if q > F.PMAX])
if __name__ == '__main__':
    R0, R1, GB = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    out = {}
    for r in range(R0, R1 + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
            t = time.time(); S = selmer_big(r, s, GB)
            extra = [c for c in S['sel'] if c not in S['deg']]; missing = [c for c in S['deg'] if c not in S['sel']]
            out[f"{r},{s}"] = dict(S, extra=extra, missing=missing)
            print((r, s), 'ncand', S['ncand'], '|sel|', len(S['sel']), 'extra', extra, 'missing', missing, 'undet', S['undet'], f"{time.time()-t:.1f}s", flush=True)
    json.dump(out, open(f'selbig_{R0}_{R1}_G{GB}.json', 'w'))
