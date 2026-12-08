# Written with Claude (an AI model). Over-rejection test: on the subsystems D12 = {C1, C2} and D34 = {C3, C4}
# (genus 1, may have many rational points), search rational points with |t1|,|t2| <= B and check that the class of
# every point found lies in the computed fake Selmer set of the subsystem.
import sys, itertools
from math import gcd, isqrt
sys.path.insert(0, '.')
import fibre_selmer as F
def subsel(fs, lists, primes):
    c = [tuple(x) for x in itertools.product(*lists)]
    for p in primes:
        img, u, nd = F.local_image(fs, p)
        if u: continue
        c = [t for t in c if tuple(F.cls_of(d, p) for d in t) in img]
    return set(c)
B = int(sys.argv[1]); tot = 0; badc = 0; nontriv = 0
for (r, s) in [(2,1),(3,2),(4,1),(4,3),(5,2),(5,4),(6,1),(7,4),(8,3),(9,4),(10,3),(12,5)]:
    s1, s2, fs = F.forms(r, s)
    bad = F.bad_primes(fs); primes = [q for q in bad if q <= 5000] + [q for q in range(5, 200, 4) if all(q % k for k in range(2, int(q**.5)+1)) and q not in bad]
    L = F.candidates(fs, s1, s2)
    for idx in ([0, 1], [2, 3]):
        sf = [fs[i] for i in idx]
        S = subsel(sf, [L[i] for i in idx], primes)
        pts = set()
        for t1 in range(-B, B+1):
            for t2 in range(0, B+1):
                if gcd(t1, t2) != 1: continue
                cl = []
                for (A, Bc, C, D) in sf:
                    X = A*t1 + Bc*t2; Y = C*t1 + D*t2; N = X*X + Y*Y; w = isqrt(N)
                    if w*w != N: cl = None; break
                    cl.append(F.sqfree(w + X) if (Y != 0 or X > 0) else F.sqfree(2*w))
                if cl: pts.add(tuple(cl)); tot += 1; nontriv += (t1*t2 != 0)
        miss = [c for c in pts if c not in S]; badc += len(miss)
        print((r, s), idx, 'point classes', sorted(pts), 'in Sel:', not miss, '|Sel|', len(S), flush=True)
print('points found', tot, 'with t1 t2 != 0:', nontriv, 'classes missing from Sel:', badc)
