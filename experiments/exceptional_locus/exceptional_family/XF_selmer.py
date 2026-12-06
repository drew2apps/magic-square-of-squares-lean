"""Written by an AI model, not read by a person.

XF_selmer.py -- tests of Theorems XF-1 and XF-2 of EXCEPTIONAL_FAMILY.md (sub-agent `exc`, 29 November 2026).

Curve E(al, be): y^2 = x (x + be^2)(x - al^2), al, be odd coprime, al^2 + be^2 = 2 k^2.
For a square-type ratio (m, n) = (r^2 - s^2, 2 r s) up to order: E_b = E(m - n, m + n), its twist by -1 is
E(m + n, m - n).

Part A (the proof step at 2): for all odd residues al, be modulo 64, x = 1/4 gives a point of E(Q_2) whose
        descent image is (1, 5, 5): 1 + 4 be^2 = 5 mod 8 and 1 - 4 al^2 = 5 mod 8.
Part B: XF-1.  dim Sel^2(E(al,be)) - 2 = corank of the symmetric matrix M of Legendre symbols on
        A (primes of al) u B1 (primes = 1 mod 8 of be) u K (primes of k), zero inside each block,
        against PARI ellrank (R + s) on every square-type ratio with r < RMAX, both curves.
Part C: XF-2.  Jacobi symbol (k / |al|) = +1 iff |al| = +-1 mod 16, for the same ratios (both al = a and al = b).
Run from the repository root:  python3 -I experiments/exceptional_locus/exceptional_family/XF_selmer.py
Uses cypari2 and sympy; no Sage.  Not done: nothing is proved by this script; it only tests.
"""
import sys, time
from math import gcd, isqrt
import cypari2
from sympy import factorint, jacobi_symbol
print("Written by an AI model, not read by a person.")
pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True) if hasattr(pari, 'allocatemem') else None
RMAX = 53

def leg(a, p): return 0 if pow(a % p, (p - 1)//2, p) == 1 else 1
def corank(al, be, k):
    A = sorted(factorint(abs(al))); B = [q for q in sorted(factorint(abs(be))) if q % 8 == 1]; K = sorted(factorint(k))
    P = [('A', p) for p in A] + [('B', q) for q in B] + [('K', l) for l in K]
    n = len(P); M = [[0]*n for _ in range(n)]
    for i, (ti, pi) in enumerate(P):
        for j, (tj, pj) in enumerate(P):
            if ti != tj: M[i][j] = leg(pj, pi)
    assert all(M[i][j] == M[j][i] for i in range(n) for j in range(n)), 'M is not symmetric'
    rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, n) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(n):
            if i != rk and M[i][c]: M[i] = [x ^ y for x, y in zip(M[i], M[rk])]
        rk += 1
    return n - rk, len(A), len(B), len(K)

ok = True; t0 = time.time()
# Part A
badA = sum(1 for al in range(1, 64, 2) for be in range(1, 64, 2) if (1 + 4*be*be) % 8 != 5 or (1 - 4*al*al) % 8 != 5)
print('A: odd residues (al, be) mod 64 with 1+4be^2 = 5 and 1-4al^2 = 5 mod 8: %d of 1024; failures %d' % (1024 - badA, badA))
ok &= badA == 0
# Parts B, C
pairs = []
for r in range(2, RMAX):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r - s) % 2 == 1:
            pairs.append((max(r*r - s*s, 2*r*s), min(r*r - s*s, 2*r*s)))
pairs.sort()
diff = 0; curves = 0; parity_bad = 0; lower_bad = 0; hist = {}; jac_bad = 0; jac = 0
for (m, n) in pairs:
    a, b = m - n, m + n; k = isqrt(m*m + n*n); assert k*k == m*m + n*n and a*a + b*b == 2*k*k
    for (al, be) in ((a, b), (b, a)):
        E = pari.ellinit([0, be*be - al*al, 0, -al*al*be*be, 0])
        R = pari.ellrank(E); sel = int(R[1]) + int(R[2])
        c, nA, nB, nK = corank(al, be, k); curves += 1
        if sel != c: diff += 1
        if (c - nA - nB - nK) % 2: parity_bad += 1
        if c < max(nA - nB - nK, nK - nA - nB, nB - nA - nK): lower_bad += 1
        hist[c] = hist.get(c, 0) + 1
        if al > 1:
            jac += 1
            if (jacobi_symbol(k, al) == 1) != (al % 16 in (1, 15)): jac_bad += 1
print('B: square-type ratios with r < %d: %d; curves (E_b and its twist): %d' % (RMAX, len(pairs), curves))
print('B: corank(M) differs from PARI R + s on %d curves' % diff)
print('B: corank(M) = |A|+|B1|+|K| mod 2 fails on %d curves; lower bound max(|A|-|B1|-|K|, ...) fails on %d' % (parity_bad, lower_bad))
print('B: distribution of dim Sel^2 - 2: %s' % sorted(hist.items()))
print('C: Jacobi (k/|al|) = +1 iff |al| = +-1 mod 16: %d curves with |al| > 1, failures %d' % (jac, jac_bad))
ok &= diff == 0 and parity_bad == 0 and lower_bad == 0 and jac_bad == 0
print('run time %s' % ('under 2 minutes' if time.time() - t0 < 120 else 'over 2 minutes'))
print('# matches' if ok else '# DIFFERS')
