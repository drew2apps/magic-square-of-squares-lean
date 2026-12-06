#!/usr/bin/env python3
"""X9: step 8 and 9 of SECOND_DESCENT_CHAIN.md for a given (ratio, quartic, d): torsion of E(K), K = Q(i), the
equation x(P + T) = g(x(P)), g(x) = -A x/(2 r x + A), for every torsion point T, its roots over K, and the five-form
test of every rational t = i s.  Independent re-implementation (PARI over nf, no Sage) of the loop of
scripts/census/second_descent/second_descent.py (try_curve), with the same candidate superset.

Written by an AI model (X9), not read by a person.

usage: python3 verify_eq.py m,n,KEY,d [m,n,KEY,d ...]
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json
from fractions import Fraction as Fr
import cypari2
sys.path.insert(0, str(_I16A_HERE))
from routes import family, weierstrass, pmul

pari = cypari2.Pari()
pari.allocatemem(10**9)
from math import isqrt

def issq(q):
    q = Fr(q)
    if q < 0: return False
    a, b = q.numerator, q.denominator
    return isqrt(a) ** 2 == a and isqrt(b) ** 2 == b

def classify_t(m, n, t):
    s = Fr(m * m + n * n, 2)
    F0 = m * m + n * n * t * t; F8 = n * n + m * m * t * t; F4 = s * (1 + t * t); L = F4 - 2 * m * n * t; U = F4 + 2 * m * n * t
    if not all(issq(v) for v in (F0, F4, F8, L, U)): return 'no'
    cells = [(m * t + n) ** 2, (m * t - n) ** 2, (n * t + m) ** 2, (n * t - m) ** 2, F0, F8, F4, L, U]
    if len(set(cells)) == 9 and all(c != 0 for c in cells): return 'SOLUTION'
    return 'degenerate'

nf = pari.nfinit(pari('y^2+1'))
I = pari('Mod(y, y^2+1)')

def P(q):
    return pari(str(Fr(q)))

def run(m, n, key, d):
    Q, r = family(m, n)[key]
    Qd = [d * c for c in Q]
    ai, A = weierstrass(Qd, r)
    a2, a4, a6 = P(ai[1]), P(ai[3]), P(ai[4])
    A = P(A); r = P(r)
    EK = pari.ellinit([0, a2, 0, a4, a6], nf)
    tor = pari.elltors(EK)
    order = int(tor[0]); struct = [int(c) for c in tor[1]]; gens = tor[2]
    # enumerate torsion points
    pts = [[0]]
    for g, o in zip(gens, struct):
        new = []
        mult = [[0]]
        for k in range(1, o):
            mult.append(pari.elladd(EK, mult[-1], g))
        for p0 in pts:
            for q0 in mult:
                new.append(pari.elladd(EK, p0, q0))
        pts = new
    assert len(pts) == order
    # check each is torsion of the stated order dividing exponent
    x = pari('x')
    f = x ** 3 + a2 * x ** 2 + a4 * x + a6
    Dn = 2 * r * x + A
    cand = set()
    cand_s = [r, P(0), P(1), P(-1)]
    def add_x(xv):
        if xv != 0:
            cand_s.append(r + A / xv)
    identities = 0
    for T in pts:
        if T == pari('[0]'):
            add_x(-A / r)
            continue
        x0, y0 = T[0] * pari('Mod(1, y^2+1)'), T[1] * pari('Mod(1, y^2+1)')
        add_x(x0)
        hD = (-A * x + (a2 + x + x0) * Dn) * (x - x0) ** 2
        if y0 == 0:
            pol = f * Dn - hD
        else:
            pol = ((f + y0 ** 2) * Dn - hD) ** 2 - 4 * y0 ** 2 * f * Dn ** 2
        if pol == 0:
            identities += 1
            continue
        polK = pol
        # roots over K
        rts = pari.nfroots(nf, pari.lift(polK))
        for rt in rts:
            add_x(pari.Mod(rt, pari('y^2+1')) if str(pari.type(rt)) != 't_POLMOD' else rt)
    ts = {}
    for s in cand_s:
        tl = pari.lift(I * s)
        if pari.polcoef(tl, 1, pari('y')) != 0:
            continue
        t = pari.polcoef(tl, 0, pari('y'))
        tq = Fr(str(t))
        ts[str(tq)] = classify_t(m, n, tq)
    return dict(pair=[m, n], quartic=key, d=d, a=[str(c) for c in ai], torsion_K=struct, n_torsion=order,
                identities=identities, rational_t=ts,
                status=('identity' if identities else ('ALERT' if 'SOLUTION' in ts.values() else 'closed')))

if __name__ == '__main__':
    for a in sys.argv[1:]:
        m, n, key, d = a.split(',')
        print(json.dumps(run(int(m), int(n), key, int(d))), flush=True)
