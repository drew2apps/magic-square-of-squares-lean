#!/usr/bin/env python3
"""X9: search for rank-0 summands certifiable by a plain 2-descent, on the second-descent quartics.

Written by an AI model (X9), not read by a person.

For a ratio m:n of square type (S = m^2+n^2 a square) or twice-square type, with s = -i t:
  L1 = m - n s, L2 = m + n s, L3 = n + m s, L4 = n - m s, L5 = 1 - s, L6 = 1 + s,
  q+ = S s^2 - 2 D s + S, q- = S s^2 + 2 D s + S          (S = m^2+n^2, D = m^2-n^2)
(SECOND_DESCENT.md section 2).  A quartic Q is a product of four L's or of one q and two L's; one representative
of each orbit of s -> -s (24 quartics; same keys as scripts/census/second_descent/second_descent.py).

Cases.  The local step leaves the two degenerate tuples.  The class of Q(s0) in K*/K*^2 is the class of Q at the
degenerate solution with the same tuple:
  square type:       Q(-i) (t = 1) and Q(i) (t = -1); conjugate, so rational for one iff for the other, and then equal;
  twice-square type: Q(0) (t = 0) and lc(Q) (t = infinity); always rational, possibly different.
For each case with rational class d, the curve Y^2 = d Q(s) has a rational point (a root r of Q); E = its Jacobian,
E^(-1) = Jacobian of Y^2 = -d Q(s).  For each of E, E^(-1) and each curve of its 2-power isogeny class:
PARI ellrank [r, R, s] (2-Selmer bound = R + s = dim Sel2 - dim E[2](Q)), torsion, and whether the curve has full
rational 2-torsion (the shape of lean_rank's RankZeroGen.Cert).

usage: python3 routes.py OUT.jsonl m,n [m,n ...]
"""
import sys, json, time
from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
pari.default("parisizemax", 4 * 10**9)

# ---------- polynomials over Q as lists of Fractions, low degree first ----------
def pmul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def peval(a, x):
    v = 0
    for c in reversed(a):
        v = v * x + c
    return v

def pderiv(a):
    return [i * a[i] for i in range(1, len(a))]

def gauss_eval(a, re, im):
    """Q(re + i im) as a pair of Fractions."""
    vr, vi = Fr(0), Fr(0)
    for c in reversed(a):
        vr, vi = vr * re - vi * im + c, vr * im + vi * re
    return vr, vi

def sqf(q):
    """Squarefree part (with sign) of a nonzero rational, via PARI core()."""
    q = Fr(q)
    z = q.numerator * q.denominator
    return int(pari.core(z))

def is_sq(q):
    q = Fr(q)
    if q < 0:
        return False
    return isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator

def rational_class_gauss(a, b):
    """Rational squarefree d with (a + b i)/d a square in Q(i), or None.  If N = a^2 + b^2 = c^2 then
    a + b i = ((c + a) + b i)^2 / (2 (c + a)), exact identity (c^2 - b^2 = a^2)."""
    if b == 0:
        return abs(sqf(a))
    N = a * a + b * b
    if not is_sq(N):
        return None
    c = Fr(isqrt(N.numerator), isqrt(N.denominator))
    w = (c + a, b)
    # verify the identity exactly
    assert (w[0] * w[0] - w[1] * w[1], 2 * w[0] * w[1]) == (2 * (c + a) * a, 2 * (c + a) * b)
    return abs(sqf(2 * (c + a)))

def family(m, n):
    D = m * m - n * n; S = m * m + n * n
    L = {1: ([Fr(m), Fr(-n)], Fr(m, n)), 2: ([Fr(m), Fr(n)], Fr(-m, n)), 3: ([Fr(n), Fr(m)], Fr(-n, m)),
         4: ([Fr(n), Fr(-m)], Fr(n, m)), 5: ([Fr(1), Fr(-1)], Fr(1)), 6: ([Fr(1), Fr(1)], Fr(-1))}
    quad = {'+': [Fr(S), Fr(-2 * D), Fr(S)], '-': [Fr(S), Fr(2 * D), Fr(S)]}
    swap = {1: 2, 2: 1, 3: 4, 4: 3, 5: 6, 6: 5, '+': '-', '-': '+'}
    out = {}; seen = set()
    cands = [tuple(c) for c in combinations(range(1, 7), 4)] + [(sg,) + tuple(c) for sg in '+-' for c in combinations(range(1, 7), 2)]
    first = [(1, 3, 5, 6), ('+', 5, 6), ('+', 1, 4), ('+', 1, 3), ('+', 2, 4), ('+', 2, 3), (1, 4, 5, 6)]
    for key in first + [c for c in cands if c not in first]:
        norm = tuple(sorted(key, key=str)); img = tuple(sorted((swap[k] for k in key), key=str))
        if norm in seen or img in seen:
            continue
        seen.add(norm); Q = [Fr(1)]; r = None
        for k in key:
            if k in quad:
                Q = pmul(Q, quad[k])
            else:
                Q = pmul(Q, L[k][0])
                if r is None:
                    r = L[k][1]
        out[''.join(str(k) for k in key)] = (Q, r)
    return out

def weierstrass(Q, r):
    """Y^2 = Q(s), Q(r) = 0: s = r + 1/w, (Y w^2)^2 = A w^3 + B w^2 + C w + E0, x = A w:  y^2 = x^3 + B x^2 + A C x + A^2 E0."""
    d1 = pderiv(Q); d2 = pderiv(d1); d3 = pderiv(d2); d4 = pderiv(d3)
    A = peval(d1, r); B = peval(d2, r) / 2; C = peval(d3, r) / 6; E0 = peval(d4, r) / 24
    assert A != 0
    return [Fr(0), B, Fr(0), A * C, A * A * E0], A

def pari_curve(ai):
    return pari.ellinit([pari(str(c)) for c in ai])

def legendre(E):
    """If E has full rational 2-torsion: integers (e2, e3) with E isomorphic over Q to y^2 = x(x - e2)(x - e3)."""
    b2, b4, b6 = int(E[5]), int(E[6]), int(E[7])
    # Y^2 = X^3 + b2 X^2 + 8 b4 X + 16 b6   (X = 4x + ..., Y = 8y + ...)
    f = pari('x^3 + (%d)*x^2 + (%d)*x + (%d)' % (b2, 8 * b4, 16 * b6))
    fa = pari.factor(f)
    roots = []
    for i in range(len(fa[0])):
        g = fa[0][i]
        if int(pari.poldegree(g)) == 1:
            roots.append(Fr(str(-pari.polcoef(g, 0) / pari.polcoef(g, 1))))
    if len(roots) != 3:
        return None
    best = None
    for e1 in roots:
        o = [z - e1 for z in roots if z != e1]
        assert len(o) == 2 and all(z.denominator == 1 for z in o)
        # check: X(X - o0)(X - o1) with X -> X - e1 is f
        cand = (int(o[0]), int(o[1]))
        if best is None or max(map(abs, cand)) < max(map(abs, best)):
            best = cand
    return best

def isoclass(E):
    """The 2-power isogeny class of E (curves as PARI ellinit objects, minimal models)."""
    L = pari.ellisomat(E, 2, 1)
    curves = L[0] if len(L) else [E]
    out = []
    for F in curves:
        Fi = pari.ellinit(F)
        out.append(pari.ellminimalmodel(Fi))
    return out

def analyse_curve(F):
    t0 = time.time()
    rk = pari.ellrank(F)
    tors = [int(c) for c in pari.elltors(F)[1]]
    a = [str(c) for c in F[:5]]
    leg = legendre(F)
    two = sum(1 for c in tors if c % 2 == 0)
    return dict(a=a, rank=[int(rk[0]), int(rk[1]), int(rk[2])], sel=int(rk[1]) + int(rk[2]), tors=tors,
                full2=leg is not None, legendre=list(leg) if leg else None, secs=round(time.time() - t0, 2),
                cond_digits=len(str(int(pari.ellglobalred(F)[0]))))

def run_ratio(m, n, keys=None):
    S = m * m + n * n
    sqtype = isqrt(S) ** 2 == S
    assert sqtype or (S % 2 == 0 and isqrt(S // 2) ** 2 == S // 2)
    res = []
    for key, (Q, r) in family(m, n).items():
        if keys and key not in keys:
            continue
        even = all(Q[k] == 0 for k in range(1, len(Q), 2))
        if sqtype:
            a, b = gauss_eval(Q, Fr(0), Fr(-1))
            d = rational_class_gauss(a, b)
            cases = [('t=+-1', d)]
        else:
            cases = [('t=0', abs(sqf(Q[0]))), ('t=inf', abs(sqf(Q[-1])))]
        for cname, d in cases:
            rec = dict(pair=[m, n], quartic=key, even=even, case=cname, d=d)
            if d is None:
                rec['status'] = 'class not rational'
                res.append(rec); continue
            for tw in (1, -1):
                Qd = [tw * d * c for c in Q]
                ai, A = weierstrass(Qd, r)
                E = pari.ellminimalmodel(pari_curve(ai))
                cls = isoclass(E)
                rec2 = dict(rec, twist=tw, E=[str(c) for c in E[:5]], members=[analyse_curve(F) for F in cls])
                rec2['min_sel'] = min(c['sel'] for c in rec2['members'])
                rec2['min_sel_full2'] = min([c['sel'] for c in rec2['members'] if c['full2']], default=None)
                res.append(rec2)
    return res

if __name__ == '__main__':
    out = open(sys.argv[1], 'a')
    keys = None
    args = sys.argv[2:]
    if args and args[0].startswith('--keys='):
        keys = set(args[0][7:].split(',')); args = args[1:]
    for a in args:
        m, n = map(int, a.split(','))
        t0 = time.time()
        for rec in run_ratio(m, n, keys):
            out.write(json.dumps(rec) + '\n'); out.flush()
        print('%d,%d done in %.1fs' % (m, n, time.time() - t0), flush=True)
