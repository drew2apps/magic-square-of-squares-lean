# Written with Claude (an AI model). Tier D. Check of the kappa formula used in the descent lemma, in sigma-coordinates,
# on actual rational points: for points sigma = p + iq (primitive) of {C1 square} (an E_ab-torsor, plenty of points),
# kappa(Z1(sigma)) computed directly (class of 2(w + x), x + iy = Z1(sigma)) versus the formula
# core(gcd(a, t2') gcd(b, t1')) * 2^{[t1' even]} * (2 if t = 2t'), where t' = sigma^2 / gcd made primitive.
import sys
from math import gcd, isqrt
import cypari2
pari = cypari2.Pari()
core = lambda n: int(pari.core(abs(int(n))))
def issq(n): return n >= 0 and isqrt(n)**2 == n
tested = bad = 0
for (r, s) in [(9, 4), (20, 7), (48, 13), (2, 1), (4, 1), (7, 2)]:
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    for p in range(1, 400):
        for q in range(0, 400):
            if gcd(p, q) != 1: continue
            t1, t2 = p*p - q*q, 2*p*q
            C1 = a*a*t1*t1 + b*b*t2*t2
            if not issq(C1) or t1*t2 == 0: continue
            x, y = a*t1, b*t2; w = isqrt(x*x + y*y)
            v = 2*(w + x) if w + x else 2*(x - w)
            direct = core(v)
            g = gcd(t1, t2); u1, u2 = t1 // g, t2 // g
            formula = core(gcd(a, u2) * gcd(b, u1)) * (2 if u1 % 2 == 0 else 1) * (2 if g == 2 else 1)
            formula = core(formula)
            tested += 1; bad += direct != formula
print('points of {C1 square} in sigma-coordinates tested:', tested, 'kappa formula failures:', bad)
