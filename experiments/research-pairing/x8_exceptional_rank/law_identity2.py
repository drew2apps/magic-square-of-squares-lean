#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Finite check, both sides, that the closed forms of the pairing (closed_form.py, closed_form_T.py) are congruence laws.
The closed forms are functions of: the residues of r, s mod 32, the odd parts r0, s0 mod 4, (r +- s) mod 16, and the
sign sg of b0 = r^2 - 2rs - s^2 (treated here as a free sign).  Every such pattern occurs among 1 <= s < r <= 1100 of
opposite parity, so checking all these pairs with both signs checks the identity for every (r, s).
 E side (s odd, (b/k) = +1):      pairing = -1  <=>  floor(((r + s) mod 16 + 1)/8) = 1
 twist  (b = 7 mod 8, (a/k) = +1): pairing = -1  <=>  floor(((X mod 16) + 1)/8) = 1,  X = r - s (s odd), r + s (s even)."""
from sympy import jacobi_symbol as _J
def J(a, n): return int(_J(a, n))
def odd(x):
    while x % 2 == 0: x //= 2
    return x
def v2(x):
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
def primary(A, B):
    for (x, y) in ((A, B), (-B, A), (-A, -B), (B, -A)):
        if x % 2 == 1 and y % 2 == 0 and (x + y) % 4 == 1: return x, y
I = [1, 1j, -1, -1j]
patterns = set(); nE = nT = 0
for r in range(2, 1101):
    for s in range(1, r):
        if (r - s) % 2 == 0: continue
        k = r*r + s*s
        A, B = primary(r, s); e = (A - B - B*B - 1); assert e % 4 == 0; e //= 4
        for sg in (1, -1):
            b0mod8 = 7 if s % 2 else 1
            bmod8 = b0mod8 if sg == 1 else (-b0mod8) % 8
            c = lambda x: 1 if sg == 1 else J(-1, x)
            # E side
            if s % 2 == 1 and J(2, k) * J(2, r + s) == 1:
                w = I[e % 4]; assert w in (1, -1), (r, s)
                q4b = ((-1) ** ((k - 1) // 4) if sg == -1 else 1) * int(w.real)
                ba = -J(-1, s) * sg
                ka = -J(-1, s) * J(-2, r - s)
                pairing = q4b * (ka if ba == -1 else 1)
                law = -1 if (((r + s) % 16 + 1) // 8) == 1 else 1
                assert pairing == law, ("E", r, s, sg)
                nE += 1
            # twist side
            if bmod8 == 7 and J(2, k) ** (1 + v2(s)) * J(2, r - s) == 1:
                r0, s0 = odd(r), odd(s)
                val = I[((k - 1) // 4) % 4] * I[(3 * e) % 4] * (J(2, k) ** v2(s))
                assert abs(val.imag) < 1e-12 and abs(abs(val.real) - 1) < 1e-12, (r, s)
                q4a = int(round(val.real))
                ab = c(r0) * c(s0) * J(-1, s0)
                kb = c(s0) * J(-1, s0) * c(r + s) * J(-2, r + s)
                pairing = q4a * (kb if ab == -1 else 1)
                X = r - s if s % 2 else r + s
                law = -1 if ((X % 16 + 1) // 8) == 1 else 1
                assert pairing == law, ("T", r, s, sg)
                nT += 1
            patterns.add((r % 32, s % 32, odd(r) % 4, odd(s) % 4, sg))
print("E-side cases", nE, "twist cases", nT, "all equal to the law; residue patterns covered", len(patterns))
