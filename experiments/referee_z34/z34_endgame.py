"""Written by an AI model (z34), not read by a person.
Review z34, check (d): the numerical end games of NINE_TWO_PRIMES_ALL.md sections 4 and 5, by a method different
from the author's and the checker's (complete factorisations of 2^n +- 1 by sympy, not residues of 2^n mod p^2),
plus the inequality thresholds in exact rational arithmetic, plus one remark found in this review:
for p = 5 (mod 8) neither 2 nor -2 is a square mod p, while in pattern BB (2) gives -c3*kappa0 = +-2 == omega^m
(mod pi), a square because omega = (sig1/sig1bar)^2; so pattern BB is impossible at any p = 5 (mod 8) directly.
Also: sanity checks (PARI) of the two elliptic curves in the uwe-schwarz note (not part of T2's proof).
Run: nice -n 10 python3 -I -B z34_endgame.py"""
import sys
from fractions import Fraction as Fr
from sympy import factorint, isprime
from math import gcd
ok = True

# (1) primes r with r^2 | 2^n +- 1, 1 <= n <= 26, from complete factorisations
sq = {}
for n in range(1, 27):
    for sgn in (-1, 1):
        v = 2**n + sgn
        if v <= 1: continue
        for r, e in factorint(v).items():
            assert isprime(r)
            if e >= 2: sq.setdefault(r, []).append((n, '+' if sgn == 1 else '-', e))
print('(1) primes r with r^2 | 2^n +- 1 for some n <= 26 (from factorint):', sq)
one_mod4 = {r: v for r, v in sq.items() if r % 4 == 1}
print('    of these, r = 1 mod 4:', one_mod4)
ok &= set(one_mod4) == {5} and all(e == 2 for (_, _, e) in one_mod4[5]) and sorted(n for n, _, _ in one_mod4[5]) == [10, 20]
one_mod8 = [r for r in sq if r % 8 == 1]
print('    of these, r = 1 mod 8:', one_mod8)
ok &= one_mod8 == []

# (2) thresholds, exact. BB: q^l <= q^{2l-h} <= 3*C*(4^l + 1) with q >= 5; claimed C = 7, true C = 2 + 3 = 5.
def lmax(C):
    L = [l for l in range(1, 200) if 5**l <= 3*C*(4**l + 1)]
    # monotonicity: (5/4)^l increasing, 3C(1 + 4^-l) decreasing, so the set is an initial segment
    assert L == list(range(1, max(L) + 1)) and Fr(5, 4)**(max(L) + 1) > 3*C*(1 + Fr(1, 4**(max(L) + 1)))
    return max(L)
print('(2) BB: l_max with constant 7: %d (n <= %d); with constant 5: %d' % (lmax(7), 2*lmax(7), lmax(5)))
ok &= lmax(7) == 13 and lmax(5) == 12
# mixed: 25^k <= p^{2k} < 7 q^{2h} <= 7 (2^{n'} + 1) <= 7 (2^{2k-1} + 1) <= 7 (4^k + 1)
K = [k for k in range(1, 200) if 25**k < 7*(4**k + 1)]
print('    mixed: k with 25^k < 7(4^k + 1): %s; sharper 25^k < 7(2^(2k-1) + 1): %s' % (K, [k for k in range(1, 50) if 25**k < 7*(2**(2*k-1) + 1)]))
ok &= K == [1] and Fr(25, 4)**2 > 7*(1 + Fr(1, 16))
# k = 1: g = 1 = k, m' = 1, j in {1}, n' = 1: q^{2h} | 2 +- 1 in {1, 3}: impossible for q >= 5
ok &= all((2**1 + s) % 25 for s in (-1, 1))

# (3) the QR remark: for p = 5 (mod 8), (2/p) = (-2/p) = -1
from sympy import legendre_symbol as ls
P5 = [p for p in range(5, 2000) if isprime(p) and p % 8 == 5]
ok &= all(ls(2, p) == -1 and ls(p - 2, p) == -1 for p in P5)
print('(3) p = 5 mod 8 below 2000 (%d primes): 2 and -2 are non-residues: True' % len(P5))

# (4) the uwe-schwarz curves (sanity check of their stated ranks/torsion; not used by T2)
try:
    import cypari2
    pari = cypari2.Pari()
    for name, coeffs in (('y^2 = x^3 - x^2 - 2x  (their (40))', [0, -1, 0, -2, 0]),
                         ('Y^2 = z(z-1)(z+7) = z^3 + 6z^2 - 7z  (their section 6)', [0, 6, 0, -7, 0])):
        E = pari.ellinit(coeffs)
        r = pari.ellrank(E)
        tors = pari.elltors(E)
        print('(4) %s: ellrank -> [lower, upper] = [%s, %s]; torsion %s; conductor %s'
              % (name, r[0], r[1], tors[0], pari.ellglobalred(E)[0]))
        ok &= int(r[0]) == 0 and int(r[1]) == 0 and int(tors[0]) == 4
except ImportError:
    print('(4) cypari2 not available')
print('# z34 endgame: OK' if ok else '# z34 endgame: FAIL')
sys.exit(0 if ok else 1)
