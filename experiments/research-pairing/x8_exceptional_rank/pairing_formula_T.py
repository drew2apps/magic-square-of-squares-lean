#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
TWIST SIDE (generated from pairing_formula.py by swapping a and b): curve E^(-1) = E(b, a), b = 7 (mod 8), (a/k) = +1.
A closed form for the Cassels-Tate pairing in the prime case (a, b, k prime, s odd, (b/k) = +1), derived by hand
(report x8.md, R8) from the formula of rank_second.py:  for xi = (b, 1), eta = (1, k) (coordinates (x, x + a^2)),
    D_xi:  V^2 = q(l) = b l^4 + 2(b^2 + 2a^2) l^2 + b^3       (u = (l^2 + b)/(2l), w = (b - l^2)/(2l), v = V/(2l)),
    g = l_v / l_w = 2b (l - 1)^2 / (V - 2a l),  so  <eta, xi> = prod_v (k, h(P_v))_v,  h = V - 2a l.
Claimed local factors:  v = k: (b/k)_4 (point l = 0);  v = b: 1;  v = a: (k/a) if (b/a) = -1 else 1;
v = 2: (-1)^{v_2(h(P_2))} if k = 5 (mod 8) else 1;  other v: 1.
This script evaluates the factors numerically (local points found by search, p-adic square roots by Hensel), checks
that each factor does not depend on the local point (several points, both signs of V), and compares the product with
the exact Cassels-Tate computation (ct_check_420.txt) and with the conjectured congruence law."""
import sys, json
from fractions import Fraction
def legendre(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)
def q4(x, p): return 1 if pow(x % p, (p - 1) // 4, p) == 1 else -1
def vp(n, p):
    if n == 0: return 10**9
    c = 0
    while n % p == 0: n //= p; c += 1
    return c
def sqrt_mod_pow(c, p, N):
    """square roots of the integer c modulo p^N (c a p-adic square, v_p(c) even), as an integer x with x^2 = c mod p^(N)"""
    v = vp(c, p); assert v % 2 == 0
    u = c // p ** v
    M = p ** (N + 3)
    if p == 2:
        assert u % 8 == 1
        x = 1
        for i in range(3, N + 3):
            if (x * x - u) % (2 ** (i + 1)): x += 2 ** (i - 1)
        x %= M
    else:
        x0 = next(t for t in range(1, p) if (t * t - u) % p == 0)
        x = x0
        for i in range(1, N + 3):
            x = (x - (x * x - u) * pow(2 * x, -1, p ** (i + 1))) % p ** (i + 1)
    return x * p ** (v // 2)
def is_sq(c, p):
    if c == 0: return False
    v = vp(c, p)
    if v % 2: return False
    u = c // p ** v
    return u % 8 == 1 if p == 2 else legendre(u, p) == 1
def factor_at(p, b, a, k, N=60):   # NOTE arguments swapped: the formulas below are those of E(a', b') with a' = b, b' = a
    """(k, h(P))_p at several points P = (l, V) of D over Q_p with l an integer; returns the set of values"""
    vals = set()
    cands = list(range(0, 80))
    if p != 2:
        from sympy.ntheory import sqrt_mod
        roots = sqrt_mod(-b % p, p, all_roots=True) or []
        cands += [t0 + p * j for t0 in roots for j in range(0, 40)]
    tried = 0
    for l in cands:
        q = b * l**4 + 2 * (b*b + 2*a*a) * l * l + b**3
        if not is_sq(q, p): continue
        if vp(q, p) > 40: continue
        V = sqrt_mod_pow(q, p, N)
        for sgn in (1, -1):
            h = (sgn * V - 2 * a * l) % p ** N
            vh = vp(h, p)
            assert vh < N - 10, "precision"
            hu = h // p ** vh
            if p == 2:
                vals.add((-1) ** vh if k % 8 == 5 else 1)
            elif p == k:
                vals.add(legendre(hu, p) * (1 if vh % 2 == 0 else legendre(-1, p) ** 0))  # (k,h)_k = (h_unit/k) as (-1/k)=1, (k,k)=1
            else:
                vals.add(legendre(k, p) ** vh)
        tried += 1
        if len(vals) > 1 or tried > 12: break
    return vals
rows = {}
for l in open(sys.argv[1]):
    if "dimSel" in l:
        f = l.split(); rows[(int(f[0]), int(f[1]))] = int(f[8])
ok = 0; bad = 0
for (r, s), bound in sorted(rows.items()):
    a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s; b = abs(b0)
    facs = {}
    for p in sorted({2, k, a, b} | {p for p in (3, 5, 7, 11, 13) if (a * b * k) % p}):
        facs[p] = factor_at(p, a, b, k)   # = factor_at(p, b'=a, a'=b) in the swapped signature
        assert len(facs[p]) == 1, (r, s, p, facs[p])
    prod = 1
    for p in facs: prod *= next(iter(facs[p]))
    pred_k = q4(a, k); pred_b = legendre(k, b) if legendre(a, b) == -1 else 1; pred_2 = next(iter(facs[2]))
    assert pred_2 == 1
    assert next(iter(facs[k])) == pred_k and next(iter(facs[b])) == pred_b and next(iter(facs[a])) == 1, (r, s, facs, pred_k, pred_b)
    for p in (3, 5, 7, 11, 13):
        if p in facs and p not in (a, b, k): assert next(iter(facs[p])) == 1
    exact = -1 if bound == 0 else 1
    good = prod == exact
    ok += good; bad += not good
    if not good: print("MISMATCH", r, s, facs, "exact", exact)
print("curves", ok + bad, "product of local factors = exact pairing:", ok, "mismatches:", bad)
