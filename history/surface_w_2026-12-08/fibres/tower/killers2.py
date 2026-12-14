# Written with Claude (an AI model). Does a fixed, tau-uniform kind of prime set suffice? Primes: 2, the class primes
# (of 2 s1 s2 (s1^2-s2^2)), the primes of N(tau), and 3, 5, 7, 13 (which divide some resultant for every tau).
import sys, itertools
from math import gcd
sys.path.insert(0, '.')
import fibre_selmer as F
res = []
for r in range(2, 14):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2, fs = F.forms(r, s)
        P = sorted(set(F.primes_of(2*s1*s2*(s1*s1 - s2*s2))) | set(F.primes_of(r*r + s*s)) | {3, 5, 7, 13})
        c = [tuple(x) for x in itertools.product(*F.candidates(fs, s1, s2))]
        for p in P:
            img, u, nd = F.local_image(fs, p)
            if u: continue
            c = [t for t in c if tuple(F.cls_of(d, p) for d in t) in img]
        res.append(((r, s), len(c)))
print(res)
print('fibres cut to 2 by this set:', sum(1 for _, n in res if n == 2), 'of', len(res))
