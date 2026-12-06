#!/usr/bin/env python3
"""X9: own 2-isogeny descent (Silverman AEC X.4.9) with an own p-adic solubility test for the quartics, independent
of PARI's ellrank.  For E: y^2 = x(x^2 + a x + b) and E': Y^2 = X(X^2 - 2a X + a^2 - 4b),
   2^rank = #alpha(E(Q)) #alpha'(E'(Q)) / 4,   alpha(E(Q)) inside Sel = {d | b squarefree : C_d locally soluble},
   C_d : N^2 = d M^4 + a M^2 e^2 + (b/d) e^4,
so  rank <= log2(#Sel(E) #Sel(E')) - 2.  Each excluded d is recorded with a place where C_d has no point.
The solubility test is exact when it answers "insoluble"; an undecided branch (depth cap) counts as soluble, so the
bound can only be too large, never too small.

Written by an AI model (X9), not read by a person.

usage: python3 isog.py a1,a2,a3,a4,a6 [...]     (every rational 2-torsion point of each curve is used)
"""
import sys, json, itertools
from math import comb, log2
from sympy import factorint, legendre_symbol
import cypari2
pari = cypari2.Pari()

def val(x, p):
    if x == 0: return 10**9
    v = 0
    while x % p == 0:
        x //= p; v += 1
    return v

def is_sq_Qp(c, p):
    if c == 0: return True
    v = val(c, p)
    if v % 2: return False
    u = c // p ** v
    if p == 2: return u % 8 == 1
    return legendre_symbol(u % p, p) == 1

def shift(poly, x0, p, k):
    """coefficients of g(z) = poly(x0 + p^k z)"""
    n = len(poly)
    out = []
    for j in range(n):
        c = sum(poly[i] * comb(i, j) * x0 ** (i - j) for i in range(j, n))
        out.append(c * p ** (k * j))
    return out

MAXK = 40
BIGP = 2000
undecided = [0]

def zp_sol(poly, x0, k, p):
    g = shift(poly, x0, p, k)
    c0 = g[0]
    if c0 == 0 or is_sq_Qp(c0, p):
        return True
    v0 = val(c0, p)
    mu = min((val(c, p) for c in g[1:] if c != 0), default=10**9)
    if v0 < mu:
        if v0 % 2: return False
        if p != 2: return False
        if mu - v0 >= 3: return False
    if k >= MAXK or p > BIGP:
        undecided[0] += 1          # conservative: counted as soluble
        return True
    return any(zp_sol(poly, x0 + j * p ** k, k + 1, p) for j in range(p))

def qp_soluble_quartic(d, a, c, p):
    """N^2 = d x^4 + a x^2 z^2 + c z^4 has a point over Q_p (not all zero)."""
    f = [c, 0, a, 0, d]          # z = 1, x in Z_p
    if zp_sol(f, 0, 0, p): return True
    g = [d, 0, a, 0, c]          # x = 1, z in p Z_p  (covers z = 0: d a square)
    return zp_sol(g, 0, 1, p)

def real_soluble(d, a, c):
    return d > 0 or c > 0 or (a > 0 and a * a - 4 * d * c >= 0)

def sqfree_divisors(b):
    P = sorted(factorint(abs(b)))
    out = []
    for k in range(len(P) + 1):
        for cmb in itertools.combinations(P, k):
            d = 1
            for q in cmb: d *= q
            out += [d, -d]
    return out

def selmer(a, b):
    bp = a * a - 4 * b
    places = sorted(set(factorint(abs(2 * b * bp))))
    sel, excl = [], {}
    for d in sqfree_divisors(b):
        c = b // d
        if not real_soluble(d, a, c):
            excl[d] = 'inf'; continue
        bad = None
        for p in places:
            if not qp_soluble_quartic(d, a, c, p):
                bad = p; break
        if bad is None: sel.append(d)
        else: excl[d] = bad
    return sel, excl

def sqf(x):
    return int(pari.core(x))

def isogeny_bound(a, b):
    s1, x1 = selmer(a, b)
    s2, x2 = selmer(-2 * a, a * a - 4 * b)
    assert 1 in s1 and sqf(b) in s1 and 1 in s2 and sqf(a * a - 4 * b) in s2, (s1, s2)
    return dict(a=a, b=b, sel_phi=sorted(s1), sel_phihat=sorted(s2), bound=round(log2(len(s1) * len(s2))) - 2,
                excl_phi={str(k): v for k, v in x1.items()}, excl_phihat={str(k): v for k, v in x2.items()})

def two_torsion_forms(ai):
    """For each rational 2-torsion point: integers (a, b) with E isomorphic over Q to y^2 = x(x^2 + a x + b)."""
    E = pari.ellinit([pari(c) for c in ai])
    b2, b4, b6 = int(E[5]), int(E[6]), int(E[7])
    f = pari('x^3 + (%d)*x^2 + (%d)*x + (%d)' % (b2, 8 * b4, 16 * b6))
    out = []
    fa = pari.factor(f)
    for i in range(len(fa[0])):
        g = fa[0][i]
        if int(pari.poldegree(g)) == 1:
            e = int(-pari.polcoef(g, 0) / pari.polcoef(g, 1))
            a = 3 * e + b2; b = 3 * e * e + 2 * b2 * e + 8 * b4
            # remove square factors u^2 | a, u^4 | b (x -> u^2 x)
            for p, k in factorint(abs(b)).items():
                while a % (p * p) == 0 and b % p ** 4 == 0 and b != 0:
                    a //= p * p; b //= p ** 4
            out.append((a, b))
    return out

if __name__ == '__main__':
    for arg in sys.argv[1:]:
        ai = [int(c) for c in arg.split(',')]
        for (a, b) in two_torsion_forms(ai):
            undecided[0] = 0
            r = isogeny_bound(a, b)
            r['curve'] = ai; r['undecided_branches'] = undecided[0]
            print(json.dumps(r), flush=True)
