"""Written by an AI model, not read by a person.

XF_family.py -- counts for Theorem XF-6 of EXCEPTIONAL_FAMILY.md (sub-agent `exc`, 29 November 2026).

All square-type ratios m:n (coprime, m > n > 0, m^2 + n^2 a square) with m <= MMAX.  Each comes from exactly two
normalised pairs (r, s) (r odd > 0, s even of either sign): a = r^2 - 2rs - s^2, b = r^2 + 2rs - s^2, k = r^2 + s^2,
m = (|a| + |b|)/2, n = ||b| - |a||/2; the curve E(a, b): y^2 = x(x + b^2)(x - a^2) is E_b or its twist by -1.
For each: H = (|a| prime, k prime, every prime of b is = 7 mod 8);
          R0 = H and (a = 9 mod 16, or a = 1 mod 16 and the closed form of the pairing is -1)   [rank 0, XF-4]
          S1 = no prime = +-1 mod 8 divides m n                                                     [weak class step, XF-5]
          M0 = the kernel of the matrix M of XF-1 is trivial (Sel^2 = E[2], rank 0; any number of prime factors)
Counts: ratios with R0 for one of the two curves; with R0 and S1 (closed, given step (C)); the same with |b| prime
(prime triples).  No elliptic-curve computation is made here: the script only evaluates the criteria.
Run from the repository root:  python3 -I experiments/exceptional_locus/exceptional_family/XF_family.py
Uses sympy only.  Under a minute.
"""
import sys
from math import gcd, isqrt
from sympy import factorint, isprime
print("Written by an AI model, not read by a person.")
MMAX = 30000
def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
def closed(r, s, a, b, k, fb):
    p = abs(a); t = -1 if (s % 4 == 0 and a < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in fb.items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t
def corank(al, be, k):
    A = sorted(factorint(abs(al))); B = [q for q in sorted(factorint(abs(be))) if q % 8 == 1]; K = sorted(factorint(k))
    P = [(0, p) for p in A] + [(1, q) for q in B] + [(2, l) for l in K]
    n = len(P); M = [[(1 - leg(pj, pi))//2 if ti != tj else 0 for (tj, pj) in P] for (ti, pi) in P]; rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, n) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(n):
            if i != rk and M[i][c]: M[i] = [x ^ y for x, y in zip(M[i], M[rk])]
        rk += 1
    return n - rk
ratios = {}
R = isqrt(2*MMAX) + 2
for r in range(1, R, 2):
    for s in range(-R - (R % 2), R, 2):
        if s == 0 or gcd(r, s) != 1: continue
        a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s
        assert a % 8 == 1 and b % 8 == 1 and a*a + b*b == 2*k*k
        m = (abs(a) + abs(b))//2; n = abs(abs(b) - abs(a))//2
        if m > MMAX: continue
        assert m*m + n*n == k*k and gcd(m, n) == 1 and m > n > 0
        H = abs(a) > 1 and isprime(abs(a)) and isprime(k)
        fb = factorint(abs(b)) if H else {}
        H = H and all(q % 8 == 7 for q in fb)
        sel_min = H and a % 16 == 9
        R0 = sel_min or (H and closed(r, s, a, b, k, fb) == -1)
        tri = H and len(fb) == 1 and sum(fb.values()) == 1
        S1 = not any(q % 8 in (1, 7) for q in factorint(m*n))
        ratios.setdefault((m, n), []).append((H, sel_min, R0, tri, S1, corank(a, b, k) == 0))
assert all(len(v) == 2 for v in ratios.values())
N = len(ratios)
c = lambda f: sum(1 for v in ratios.values() if f(v))
print('square-type ratios with m <= %d: %d (each from exactly two normalised (r, s))' % (MMAX, N))
print('S1 (no prime = +-1 mod 8 divides mn): %d' % c(lambda v: v[0][4]))
print('hypothesis H for at least one of the two curves: %d' % c(lambda v: any(x[0] for x in v)))
print('rank 0 by XF-4 for at least one of the two curves: %d  (Selmer group minimal: %d; only with the pairing: %d)'
      % (c(lambda v: any(x[2] for x in v)), c(lambda v: any(x[1] for x in v)), c(lambda v: any(x[2] for x in v) and not any(x[1] for x in v))))
print('rank 0 by XF-4 with |b| prime (prime triple) for at least one curve: %d' % c(lambda v: any(x[2] and x[3] for x in v)))
print('rank 0 by XF-4 and S1 (closed by XF-6, given step (C)): %d' % c(lambda v: v[0][4] and any(x[2] for x in v)))
print('  of these with a prime triple: %d' % c(lambda v: v[0][4] and any(x[2] and x[3] for x in v)))
print('Sel^2 = E[2] by XF-1 (kernel of M trivial, any number of primes) for at least one curve: %d; with S1: %d'
      % (c(lambda v: any(x[5] for x in v)), c(lambda v: v[0][4] and any(x[5] for x in v))))
print('rank 0 by XF-1 or XF-4 for at least one curve: %d; with S1 (closed, given step (C)): %d'
      % (c(lambda v: any(x[5] or x[2] for x in v)), c(lambda v: v[0][4] and any(x[5] or x[2] for x in v))))
big = max((mn for mn, v in ratios.items() if v[0][4] and any(x[2] for x in v)), default=None)
print('largest such ratio: %s' % (big,))
print('# matches' if N == 5356 else '# DIFFERS')
