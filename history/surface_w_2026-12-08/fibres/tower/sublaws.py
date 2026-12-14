# Written with Claude (an AI model). Laws A and B on the genus-1 subcurves:
# D12 = {w1^2=C1, w2^2=C2}: is the class d1*d2 forced to be |s1^2-s2^2| (law A)?
# D34 = {w3^2=C3, w4^2=C4}: is d3*d4 forced to be 1 (law B)?  Same local-image code, restricted to two forms.
import sys, itertools
from math import gcd
sys.path.insert(0, '.')
import fibre_selmer as F
def sub(r, s, idx, GB=200):
    s1, s2, fs = F.forms(r, s)
    sf = [fs[i] for i in idx]
    bad = F.bad_primes(fs)
    primes = [q for q in bad if q <= F.PMAX] + [q for q in range(5, GB, 4) if all(q % k for k in range(2, int(q**.5)+1)) and q not in bad]
    lists = [F.candidates(fs, s1, s2)[i] for i in idx]
    c = [tuple(x) for x in itertools.product(*lists)]
    und = 0
    for p in primes:
        img, u, nd = F.local_image(sf, p); und += u
        c = [t for t in c if tuple(F.cls_of(d, p) for d in t) in img]
    prods = sorted({F.sqfree(t[0]*t[1]) for t in c})
    return prods, und, s1, s2
for r in range(2, 14):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r - s) % 2:
            A, ua, s1, s2 = sub(r, s, [0, 1]); B, ub, _, _ = sub(r, s, [2, 3])
            print((r, s), 'law A target', F.sqfree(s1*s1 - s2*s2), 'D12 products', A, '| law B target 1, D34 products', B, '| undet', ua, ub, flush=True)
