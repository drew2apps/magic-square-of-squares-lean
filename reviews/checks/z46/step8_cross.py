#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.  solve_T (generic clearing, degree 18) and solve_T2
(cleared by hand, degree <= 4) agree on all T of the route curves; also an own torsion bound over K:
gcd of #E(F_p) over split primes p = 1 mod 4, 5 <= p < 600, of good reduction (reduction is injective on torsion
at unramified odd places, Silverman VII.3.1)."""
import sympy as sp
import step8 as S8
from curves import model_of
from math import gcd
def count(a2, a4, a6, p):
    a2, a4, a6 = [int(sp.Rational(c).p * pow(int(sp.Rational(c).q), -1, p)) % p for c in (a2, a4, a6)]
    tot = p + 1
    for X in range(p):
        v = (X*X*X + a2*X*X + a4*X + a6) % p
        if v: tot += 1 if pow(v, (p - 1)//2, p) == 1 else -1
    return tot
for (name, m, n, key, d, tw) in S8.ROUTES:
    M = model_of(m, n, key, d, +1)
    A = sp.Rational(str(M['A'])); r = sp.Rational(str(M['r']))
    _, a2, _, a4, a6 = [sp.Rational(str(c)) for c in M['ai']]
    xsK, cycK = S8.tors_K(a2, a4, a6)
    for xT in xsK:
        if xT is None: continue
        d1, r1 = S8.solve_T(A, r, a2, a4, a6, xT); d2, r2 = S8.solve_T2(A, r, a2, a4, a6, xT)
        assert sorted(r1) == sorted(r2), (name, xT, r1, r2)
    b2, b4, b6 = 4*a2, 2*a4, 4*a6; b8 = 4*a2*a6 - a4*a4
    disc = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    g = 0
    for p in sp.primerange(5, 600):
        if p % 4 != 1: continue
        if sp.Rational(disc).p % p == 0 or any(sp.Rational(c).q % p == 0 for c in (a2, a4, a6)): continue
        g = gcd(g, count(a2, a4, a6, p))
    print('%s: E(K)_tors PARI %s (%d points), own bound gcd #E(F_p) = %d; solve_T = solve_T2 on all T' % (name, cycK, len(xsK), g))
    assert g == len(xsK)
print('step8_cross OK')
