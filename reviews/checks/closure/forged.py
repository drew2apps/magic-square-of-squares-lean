# Written with Claude (an AI model). (d) forged classes: tuples that agree with a degenerate tuple except for a twist
# (one that keeps law A and B, and one that breaks them) must be refused; report the prime that refuses each.
# Also: the symmetries tau -> (1+i)tau, c*tau, conj(tau), i*tau leave the Selmer result unchanged.
import sys, json, math, itertools, random
sys.path.insert(0, '.')
from sel import *
random.seed(3)
names = ['C1','C2','C3','C4','W']
def killer(fl, ps, t):
    for p in ps:
        img, und = local_image(fl, p)
        if und: continue
        if tuple(cls_pm(d, p) for d in t) not in img: return p
    return None
def mulsq(a, b): return sqfree(a*b)
tot = 0; refused = 0; kept_ok = []
for r, s in [(4,1),(5,2),(8,7),(9,4),(12,5),(4,3),(13,10),(10,9)]:
    s1, s2 = r*r - s*s, 2*r*s
    F = forms_tau(s1, s2); fl = [F[k] for k in names]
    ps = prime_list(s1, s2, fl, 200)
    deg = [point_classes(fl, 1, 0), point_classes(fl, 0, 1)]
    P12 = sorted(factorint(2*(s1*s1 - s2*s2)).keys()); P34 = sorted(factorint(2*s1*s2).keys())
    forged = []
    for D in deg:
        for q in P12:        # twist d1, d2 by the same prime: keeps A (d1 d2 unchanged mod squares)
            forged.append(('keepsA', (mulsq(D[0], q), mulsq(D[1], q), D[2], D[3], D[4])))
            forged.append(('breaksA', (mulsq(D[0], q), D[1], D[2], D[3], D[4])))
        for q in P34:        # twist d3, d4 together: keeps B
            forged.append(('keepsB', (D[0], D[1], mulsq(D[2], q), mulsq(D[3], q), D[4])))
            forged.append(('breaksB', (D[0], D[1], D[2], mulsq(D[3], q), D[4])))
        forged.append(('allx2', tuple(mulsq(d, 2) for d in D)))   # common twist by 2 (not a unit scaling)
    forged = [(k, t) for k, t in forged if t not in deg]
    line = []
    for kind, t in forged:
        tot += 1; p = killer(fl, ps, t)
        if p is not None: refused += 1
        else: kept_ok.append(((r, s), kind, t))
        line.append(f"{kind}:{p}")
    print(f"tau=({r},{s}): {len(forged)} forged tuples, refused by primes {sorted(set(x.split(':')[1] for x in line))}", flush=True)
print(f"forged tuples {tot}, refused {refused}, not refused {kept_ok}")
# symmetries
for (r, s), (r2, s2_) in [((2,1),(1,3)), ((2,1),(4,2)), ((2,1),(2,-1)), ((4,1),(3,5)), ((4,1),(-1,4)), ((5,2),(6,9))]:
    out = []
    for (a, b) in [(r, s), (r2, s2_)]:
        s1, s2 = a*a - b*b, 2*a*b
        F = forms_tau(s1, s2); fl = [F[k] for k in names]
        sel, n0, used, dropped = selmer(fl, prime_list(s1, s2, fl, 100))
        deg = [point_classes(fl, 1, 0), point_classes(fl, 0, 1)]
        M = abs(s1*s1 - s2*s2)
        out.append((sorted(sel) == sorted(deg), all(sqfree(t[0]*t[1]*M) == 1 for t in sel), all(sqfree(t[2]*t[3]) == 1 for t in sel)))
    print(f"tau={r}+{s}i vs {r2}+{s2_}i: (Sel=deg, A, B) = {out}")
