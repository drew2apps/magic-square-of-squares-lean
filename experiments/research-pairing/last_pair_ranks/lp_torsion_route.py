#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

What rank 0 on E(14, d) or on E(23, -d) would give for (627,364): the torsion argument of SECOND_DESCENT.md on the
quartics Q14 = q+ (m - n s)(n - m s) and Q23 = q+ (m + n s)(n + m s), d = 521266, K = Q(i), s = -i t.
Experiment, not counted.  Exact arithmetic (Fractions; Gaussian rationals as pairs); PARI only to find the roots
in K of polynomials with rational coefficients (each root is then substituted back exactly).

    python3 -I experiments/research-pairing/last_pair_ranks/lp_torsion_route.py        (from the repository root)

(1) The class: which of the eight products P0 P8^± PL^± PU^± equals a constant times v^4 Q14(-i u/v) (resp. Q23),
    and whether that constant is a square in K (tested at 12 integer points (u, v); a polynomial identity of
    degree 4 in (u, v), so 5 points suffice).  With Lean's class statement this gives: d Q14(-it), d Q23(-it) are
    squares in K at a solution.
(2) The degenerate solution t = 1 (s = -i): P = psi(s, Y) on E = Jac(Y^2 = d Q(s)), its trace P + conj(P) in E(Q)
    and its anti-trace P - conj(P) (a point of the twist).  If rank E(14, d)(Q) = 0 the trace must be torsion; if
    rank E(23, -d)(Q) = 0 the anti-trace must be.  (A trace of infinite order would give rank >= 1.)
(3) The equations.  x = A/(s - r) on the model y^2 = f(x) = x^3 + a2 x^2 + a4 x + a6; conj(P) has s-coordinate -s,
    so x(conj P) = g(x) = -A x/(2 r x + A).  Rank 0 of E(14, d): conj(P) = -P + T; rank 0 of E(23, -d): conj(P) =
    P + T; in both cases T in {O, T2} (the rational torsion is Z/2), and x(conj P) = x(P + T):
        T = O:   g(x) = x;        T = T2 = (x0, 0):  f(x) (2 r x + A) = ((a2 + x + x0)(2 r x + A) - A x)(x - x0)^2.
    Printed: that neither equation is an identity, its roots x in K, the values s = r + A/x and t = i s, and which t
    are rational.  The symmetry s -> 1/s of Q14 and Q23 does not make them identities (s -> -s is not a symmetry).
"""
import sys, pathlib
from fractions import Fraction as Fr
from math import isqrt
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9, silent=True)
D0 = 521266; m, n = 627, 364
OK = True
def check(c, msg):
    global OK
    if not c: OK = False; print('  CHECK FAILED:', msg)
class Gz:
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): o = G(o); return Gz(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return Gz(-s.a, -s.b)
    def __sub__(s, o): return s + (-G(o))
    def __rsub__(s, o): return G(o) - s
    def __mul__(s, o): o = G(o); return Gz(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def inv(s): k = s.a * s.a + s.b * s.b; return Gz(s.a / k, -s.b / k)
    def __truediv__(s, o): return s * G(o).inv()
    def __rtruediv__(s, o): return G(o) * s.inv()
    def __eq__(s, o): o = G(o); return s.a == o.a and s.b == o.b
    def conj(s): return Gz(s.a, -s.b)
    def __repr__(s): return '(%s) + (%s) i' % (s.a, s.b)
def G(x): return x if isinstance(x, Gz) else Gz(x)
I = Gz(0, 1)
def qsqrt(x):
    x = Fr(x)
    if x < 0: return None
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    return Fr(a, b) if a * a == x.numerator and b * b == x.denominator else None
def gsqrt(z):
    if z.b == 0:
        r = qsqrt(z.a)
        if r is not None: return Gz(r)
        r = qsqrt(-z.a); return Gz(0, r) if r is not None else None
    w = qsqrt(z.a * z.a + z.b * z.b)
    if w is None: return None
    for sg in (1, -1):
        x = qsqrt((z.a + sg * w) / 2)
        if x is not None and x != 0:
            r = Gz(x, z.b / (2 * x)); assert r * r == z; return r
    return None
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = r[i + j] + x * y
    return r
def peval(p, x):
    v = 0
    for c in reversed(p): v = v * x + c
    return v
S, Dm = m * m + n * n, m * m - n * n
LIN = {1: ([m, -n], Fr(m, n)), 2: ([m, n], Fr(-m, n)), 3: ([n, m], Fr(-n, m)), 4: ([n, -m], Fr(n, m))}
def quartic(key):
    Q = [S, -2 * Dm, S]
    for k in key: Q = pmul(Q, LIN[k][0])
    return Q, LIN[key[0]][1]
def weier(Q, r):
    def der(p): return [i * c for i, c in enumerate(p)][1:]
    d1 = der(Q); d2 = der(d1); d3 = der(d2); d4 = der(d3)
    A, B, C, E = peval(d1, r), peval(d2, r) / 2, peval(d3, r) / 6, peval(d4, r) / 24
    return (B, A * C, A * A * E), A
def fval(co, x): return x * x * x + co[0] * x * x + co[1] * x + co[2]
def add(co, P, Q_):
    if P is None: return Q_
    if Q_ is None: return P
    (x1, y1), (x2, y2) = P, Q_
    if x1 == x2:
        if y1 == -y2: return None
        lam = (3 * x1 * x1 + 2 * co[0] * x1 + co[1]) / (2 * y1)
    else: lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - co[0] - x1 - x2
    return (x3, lam * (x1 - x3) - y1)
def neg(P): return None if P is None else (P[0], -P[1])
def sig(P): return None if P is None else (P[0].conj(), P[1].conj())
def order_le(co, P, N=12):
    Q_ = P
    for k in range(1, N + 1):
        if Q_ is None: return k
        Q_ = add(co, Q_, P)
    return 0

# ---------------------------------------------------------------- (1) the class
print('(1) the eight products against Q14 and Q23 (12 integer points (u, v) each)')
def prods(u, v):
    P0 = Gz(m * v, n * u); P8 = Gz(n * v, m * u)
    PL = Gz((m + n) * (u - v), (m - n) * (u + v)); PU = Gz((m - n) * (u - v), (m + n) * (u + v))
    out = {}
    for e8 in (0, 1):
        for eL in (0, 1):
            for eU in (0, 1):
                out[(e8, eL, eU)] = P0 * (P8.conj() if e8 else P8) * (PL.conj() if eL else PL) * (PU.conj() if eU else PU)
    return out
PTS = [(u, v) for u in range(2, 8) for v in (1, 3) if (u - v) % 2 or True][:12]
for key, nm in (((1, 4), 'Q14'), ((2, 3), 'Q23')):
    Q, r = quartic(key); hits = []
    for sgn in prods(2, 1):
        for cj in (0, 1):
            ratios = set()
            for (u, v) in PTS:
                s0 = Gz(0, Fr(-u, v)); val = peval([G(c) for c in Q], s0) * v ** 4
                pr = prods(u, v)[sgn]; pr = pr.conj() if cj else pr
                c = pr / val; ratios.add((c.a, c.b))
            if len(ratios) == 1:
                c = Gz(*ratios.pop()); hits.append((sgn, cj, c))
    for sgn, cj, c in hits:
        print('  %s: %sP0 %s %s %s%s = (%s) v^4 %s(-iu/v); the constant is a square in K: %s'
              % (nm, 'conj(' if cj else '', 'conj(P8)' if sgn[0] else 'P8', 'conj(PL)' if sgn[1] else 'PL', 'conj(PU)' if sgn[2] else 'PU',
                 ')' if cj else '', c, nm, gsqrt(c) is not None))
    check(len(hits) >= 1 and all(gsqrt(c) is not None for _, _, c in hits), nm + ' is not one of the eight products up to a square')

# ---------------------------------------------------------------- (2), (3)
K = pari.nfinit(pari('i^2 + 1'))
for key, nm, case in (((1, 4), 'Q14', 'E(14,+d)'), ((2, 3), 'Q23', 'E(23,-d)')):
    Q, r = quartic(key); Qd = [D0 * c for c in Q]; co, A = weier(Qd, r)
    print('%s: Y^2 = d %s(s), base point s = r = %s; model y^2 = x^3 + (%s) x^2 + (%s) x + (%s), x = A/(s - r), A = %s' % (case, nm, r, co[0], co[1], co[2], A))
    s0 = -1 * I; Y = gsqrt(G(peval([G(c) for c in Qd], s0)))
    check(Y is not None, 'd Q(-i) is not a square in K')
    w = 1 / (s0 - r); P = (A * w, A * Y * w * w)
    check(P[1] * P[1] == fval(co, P[0]), 'P not on the curve')
    Tr = add(co, P, sig(P)); An = add(co, P, neg(sig(P)))
    oT, oA = order_le(co, Tr) if Tr is not None else 1, order_le(co, An) if An is not None else 1
    print('  (2) degenerate point: order of the trace P + conj(P) in E(%s,+d)(Q): %s; order of the anti-trace (a point of E(%s,-d)(Q)): %s'
          % (nm[1:], oT if oT else 'infinite (not <= 12)', nm[1:], oA if oA else 'infinite (not <= 12)'))
    need = oT if case == 'E(14,+d)' else oA
    print('      the point that must be torsion if rank %s(Q) = 0 is torsion: %s' % (case, bool(need)))
    # rational 2-torsion
    x = pari('x'); f = x**3 + pari(str(co[0])) * x**2 + pari(str(co[1])) * x + pari(str(co[2]))
    rts = [Fr(str(z)) for z in pari.nfroots(None, f)]
    check(len(rts) == 1, 'rational 2-torsion is not Z/2'); x0 = rts[0]
    Dn = 2 * pari(str(r)) * x + pari(str(A))
    eqs = {'T = O': 2 * pari(str(r)) * x**2 + 2 * pari(str(A)) * x,
           'T = T2': f * Dn - ((pari(str(co[0])) + x + pari(str(x0))) * Dn - pari(str(A)) * x) * (x - pari(str(x0)))**2}
    tvals = set()
    for lab, pol in eqs.items():
        check(pol != 0, 'the equation is an identity')
        deg = int(pari.poldegree(pol))
        roots = pari.nfroots(K, pol)
        ts = []
        for z in roots:
            z = pari.lift(z); xr = Gz(Fr(str(pari.polcoef(z, 0, 'i'))), Fr(str(pari.polcoef(z, 1, 'i'))))
            if xr == 0: ts.append('infinity'); tvals.add('infinity'); continue
            s_ = r + A / xr; t_ = I * s_
            ts.append(str(t_.a) if t_.b == 0 else 'not rational'); 
            if t_.b == 0: tvals.add(str(t_.a))
        print('  (3) %s: not an identity (degree %d in x); roots in K: %d; t = i s for them: %s' % (lab, deg, len(roots), ts))
    print('      rational t (or infinity) allowed if the rank is 0: %s' % sorted(tvals))
    check(tvals <= {'1', '-1', '0', 'infinity'}, 'an unexpected rational t')
print('# matches' if OK else '# DIFFERS')
