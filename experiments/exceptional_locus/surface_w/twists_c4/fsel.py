# Written with Claude (an AI model), agent C4K. Exploration: forced 2-Selmer classes on the f-side CM curve E_core(|ab|k)
# (y^2 = x(x-n)(x+n), n = abk) on ab < 0 fibres.  Screening by local point search (may give false negatives).
import sys, itertools, json, math; sys.path.insert(0, '.')
from ct import *
def real_ok(e, a):
    xs = [float(t) for t in e]; M = max(abs(t) for t in xs)
    for j in range(4001):
        x = -3*M - 10 + (6*M + 20)*j/4000
        if all((x - xs[i])/a[i] >= 0 for i in range(3)): return True
    return False
def loc_sol(e, a, p):
    for z in local_points(e, a, p, 30, maxn=1): return True
    return False
k = int(sys.argv[1]); R = int(sys.argv[2]); lim = int(sys.argv[3])
gens = [-1, 2, k]
cands = []
for ex in itertools.product(range(2), repeat=6):
    d1 = 1; d2 = 1
    for g, e_ in zip(gens, ex[:3]): d1 *= g**e_
    for g, e_ in zip(gens, ex[3:]): d2 *= g**e_
    cands.append((d1, d2))
cnt = 0
for (r, s, s1, s2) in fibres(k, 2, R):
    a_, b_ = s1 + s2, s1 - s2
    if a_*b_ > 0: continue
    n = a_*b_*k; e = (0, n, -n); bad = sorted(set(factorint(abs(2*n))))
    E = pari.ellinit([0, 0, 0, -core(n)**2, 0]); rk = pari.ellrank(E, 1); sel = len(pari.ell2cover(E))
    ins = []
    for (d1, d2) in cands:
        a = (d1, d2, core(d1*d2))
        if not real_ok(e, a): continue
        if all(loc_sol(e, a, p) for p in bad): ins.append((d1, d2))
    print((r, s), 'rank', [int(rk[0]), int(rk[1])], 'dim Sel2', sel, 'classes in <-1,2,k>:', ins, flush=True)
    cnt += 1
    if cnt >= lim: break
