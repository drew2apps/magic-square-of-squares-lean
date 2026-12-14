# Written with Claude (an AI model). Which subsystem forces law A (d1 d2 = |s1^2-s2^2|) and law B (d3 d4 = 1)?
# Subsystems: {C1,C2,Wt} (genus 5), {C3,C4,Wt} (genus 5), {C1,C2,C3,C4} (genus 17). Primes as in fibre_selmer;
# primes with undetermined discs are dropped (upper bound).
import sys, itertools
from math import gcd
sys.path.insert(0, '.')
import fibre_selmer as F
def subsel(r, s, idx):
    s1, s2, fs = F.forms(r, s); sf = [fs[i] for i in idx]
    bad = F.bad_primes(fs)
    primes = [q for q in bad if q <= F.PMAX] + [q for q in range(5, 200, 4) if all(q % k for k in range(2, int(q**.5)+1)) and q not in bad]
    L = F.candidates(fs, s1, s2)
    c = [tuple(x) for x in itertools.product(*[L[i] for i in idx])]
    for p in primes:
        img, u, nd = F.local_image(sf, p)
        if u: continue
        c = [t for t in c if tuple(F.cls_of(d, p) for d in t) in img]
    return c, s1, s2
cA = cB = cA4 = cB4 = n = 0
for r in range(2, 14):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        n += 1
        c1, s1, s2 = subsel(r, s, [0, 1, 4]); c2, _, _ = subsel(r, s, [2, 3, 4]); c3, _, _ = subsel(r, s, [0, 1, 2, 3])
        A = sorted({F.sqfree(t[0]*t[1]) for t in c1}); B = sorted({F.sqfree(t[0]*t[1]) for t in c2})
        A4 = sorted({F.sqfree(t[0]*t[1]) for t in c3}); B4 = sorted({F.sqfree(t[2]*t[3]) for t in c3})
        tA = F.sqfree(s1*s1 - s2*s2)
        cA += A == [tA]; cB += B == [1]; cA4 += A4 == [tA]; cB4 += B4 == [1]
        print((r, s), 'A on {C1,C2,Wt}:', A, '| B on {C3,C4,Wt}:', B, '| on {C1..C4}: A', A4, 'B', B4, '| target A', tA, flush=True)
print(f'of {n}: A forced by {{C1,C2,Wt}}: {cA}; B forced by {{C3,C4,Wt}}: {cB}; A by {{C1..C4}}: {cA4}; B by {{C1..C4}}: {cB4}')
