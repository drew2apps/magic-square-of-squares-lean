#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Twist side, closed forms (derived by hand, report R8), checked on the curves of ct_check_T_420.txt
(a, b, k prime, b = 7 mod 8, (a/k) = +1; E^(-1) = E(b, a)):
 (1) (a/b) = (sg/r0)(sg/s0)(-1/s0)      (2) (k/b) = (sg/s0)(-1/s0)(sg/(r+s))(-2/(r+s))
     r0, s0 = odd parts of r, s; (sg/x) = 1 if sg = +1, (-1/x) if sg = -1
 (3) (a/k)_4 = [i/pi]_4 [(1+i)/pi]_4^3 (2/k)^{v2(s)},  [i/pi]_4 = i^((k-1)/4),  [(1+i)/pi]_4 = i^((A-B-B^2-1)/4)
 (4) pairing = (a/k)_4 (k/b)^[(a/b) = -1]  equals the exact Cassels-Tate value, and the law
     rank 0 <=> floor((X + 1)/8) odd, X = r - s (s odd), r + s (s even)."""
from sympy import jacobi_symbol as J
def q4(x, p): return 1 if pow(x % p, (p - 1) // 4, p) == 1 else -1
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
exact = {}
for l in open("ct_check_T_420.txt"):
    if "dimSel" in l:
        f = l.split(); exact[(int(f[0]), int(f[1]))] = -1 if int(f[8]) == 0 else 1
n = bad = 0
for (r, s), ex in sorted(exact.items()):
    a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s; b = abs(b0); sg = 1 if b0 > 0 else -1
    r0, s0 = odd(r), odd(s)
    c = lambda x: 1 if sg == 1 else J(-1, x)
    ok1 = J(a, b) == c(r0) * c(s0) * J(-1, s0)
    ok2 = J(k, b) == c(s0) * J(-1, s0) * c(r + s) * J(-2, r + s)
    A, B = primary(r, s); e = A - B - B*B - 1; assert e % 4 == 0
    val = I[((k - 1) // 4) % 4] * I[(3 * (e // 4)) % 4] * (J(2, k) ** v2(s))
    ok3 = abs(val - q4(a, k)) < 1e-9
    pairing = q4(a, k) * (J(k, b) if J(a, b) == -1 else 1)
    ok4 = pairing == ex
    X = r - s if s % 2 else r + s
    ok5 = (pairing == -1) == (((X + 1) // 8) % 2 == 1)
    n += 1
    if not (ok1 and ok2 and ok3 and ok4 and ok5):
        bad += 1; print("FAIL", r, s, sg, ok1, ok2, ok3, ok4, ok5)
print("curves", n, "all five checks hold on", n - bad)
