#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
X8 R2 symbol formulas as Jacobi-symbol identities, for all square-type (r, s) with r <= 400 (k composite allowed):
  (b/k) = (2/k)^(1+v2(s)) (2/(r+s)),   (a/k) = (2/k)^(1+v2(s)) (2/|r-s|),   (2/k) = 1 <=> 4 | rs.
Also: every prime of a, b is +-1 (mod 8), every prime of k is 1 (mod 4), a, b, k pairwise coprime and odd,
a = 7 (8) <=> s odd, and b = 7 (8) <=> (s odd and b0 > 0) or (s even and b0 < 0)."""
from math import gcd
import sympy as sp
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
n = 0
for r in range(2, 401):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        a = r*r + 2*r*s - s*s; b0 = r*r - 2*r*s - s*s; b = abs(b0); k = r*r + s*s
        J = sp.jacobi_symbol
        e = 1 + v2(s)
        assert J(b, k) == J(2, k)**e * J(2, r + s), (r, s)
        assert J(a, k) == J(2, k)**e * J(2, abs(r - s)), (r, s)
        assert (J(2, k) == 1) == ((r*s) % 4 == 0)
        assert gcd(a, b) == gcd(a, k) == gcd(b, k) == 1 and a % 2 and b % 2
        for p in sp.factorint(a*b): assert p % 8 in (1, 7)
        for p in sp.factorint(k): assert p % 4 == 1
        assert (a % 8 == 7) == (s % 2 == 1)
        assert (b % 8 == 7) == ((s % 2 == 1 and b0 > 0) or (s % 2 == 0 and b0 < 0))
        n += 1
print("all identities hold on", n, "pairs (r <= 400)")
