# Written by an AI model (z51), not read by a person.
"""z51, XF-7: the root number of E(alpha, beta): y^2 = x(x + beta^2)(x - alpha^2) against (-1)^(|A| + |B1| + |K|)
(EXCEPTIONAL_FAMILY.md, XF-1 Corollary 4), PARI ellrootno, on every square-type ratio with r < RMAX, both curves."""
import sys
from math import gcd
import cypari2
pari = cypari2.Pari()
from sympy import factorint
RMAX = int(sys.argv[1]); n = bad = 0; byw = {1: 0, -1: 0}
for r in range(2, RMAX):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        a = r*r + 2*r*s - s*s; b = abs(r*r - 2*r*s - s*s); k = r*r + s*s
        for (al, be) in ((b, a), (a, b)):
            w = int(pari.ellrootno(pari.ellinit([0, be*be - al*al, 0, -al*al*be*be, 0])))
            par = len(factorint(al)) + sum(1 for q in factorint(be) if q % 8 == 1) + len(factorint(k))
            n += 1; byw[w] += 1; bad += (w != (-1) ** par)
print("Written by an AI model (z51), not read by a person.")
print('curves', n, 'root number +1/-1:', byw[1], byw[-1], '; w != (-1)^(|A|+|B1|+|K|):', bad)
print('# matches' if bad == 0 else '# DIFFERS'); sys.exit(1 if bad else 0)
