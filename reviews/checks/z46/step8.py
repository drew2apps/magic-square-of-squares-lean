#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Review z46, item 3 (step 8), own formulation, not a re-implementation of second_exact.py / verify_eq.py.

Setting: C: Y^2 = d Q(s) over Q, rational root r, E: y^2 = x^3 + a2 x^2 + a4 x + a6 with x = A/(s - r).  A solution
t0 in Q gives s0 = -i t0 = i w (w = -t0 in Q) and a point P in E(K), x(P) = xi(w) = A/(i w - r); sigma (complex
conjugation) gives x(sigma P) = conj(xi) = A/(-i w - r).
 * If E(Q) has rank 0: P + sigma P in E(Q)_tors, so sigma P = -P + T, T in E(Q)_tors.
 * If E^(-1)(Q) has rank 0: P - sigma P in E(K)^- (sigma acts as -1), whose torsion is the image of E^(-1)(Q)_tors
   under (X, Y) -> (-X, i Y); so sigma P = P - T', T' in that image.
Either way x(sigma P) is x(P + T) or x(P - T) for one T in the allowed set (x(-P + T) = x(P - T)), so for T != O
with x(P) != x(T):   X^2 - S1 X + S2 = 0 at X = conj(xi), where (derived and checked below, symbolically)
   S1 = x(P+T) + x(P-T) = [2 (x1 + x2)(x1 x2 + a4) + 4 a2 x1 x2 + 4 a6] / (x1 - x2)^2,
   S2 = x(P+T) x(P-T)   = [(x1 x2 - a4)^2 - 4 a6 (x1 + x2 + a2)] / (x1 - x2)^2,   x1 = x(P), x2 = x(T).
Clearing denominators gives a polynomial in w with coefficients in Q(i); its rational roots are the common rational
roots of its real and imaginary parts.  T = O: conj(xi) = xi, so w = 0.  Special points: x(P) = x(T) means P = +-T,
torsion with x rational (both allowed sets have rational x), so s0 = r + A/x(T) is real: s0 in iQ only if s0 = 0
(t = 0), or x(T) = 0 (s0 = infinity, t = infinity); P = O or sigma P = O means s0 = +-r, real and nonzero unless
r = 0.  As a superset check (the chain's), the same equation is also solved for every T in E(K)_tors (PARI over
Q(i)), both signs being covered because the equation depends on x(T) only.
Every rational t0 found is tested in the five forms; a solution must also have nine distinct cells.
"""
import sys, json
from fractions import Fraction as Fr
from math import isqrt
import sympy as sp
import cypari2
pari = cypari2.Pari()
from curves import model_of

I = sp.I
w = sp.symbols('w', real=True)


def check_S1S2():
    x1, x2, y1, y2, a2, a4, a6 = sp.symbols('x1 x2 y1 y2 a2 a4 a6')
    f = lambda X: X**3 + a2*X**2 + a4*X + a6
    lp = (y2 - y1)/(x2 - x1); lm = (-y2 - y1)/(x2 - x1)
    xp = lp**2 - a2 - x1 - x2; xm = lm**2 - a2 - x1 - x2
    S1 = (2*(x1 + x2)*(x1*x2 + a4) + 4*a2*x1*x2 + 4*a6)/(x1 - x2)**2
    S2 = ((x1*x2 - a4)**2 - 4*a6*(x1 + x2 + a2))/(x1 - x2)**2
    sub = {y1**2: f(x1), y2**2: f(x2)}
    e1 = sp.expand(sp.numer(sp.together(xp + xm - S1)))
    e2 = sp.expand(sp.numer(sp.together(xp*xm - S2)))
    for e in (e1, e2):
        e = sp.expand(e.subs(y1**2, f(x1)).subs(y2**2, f(x2)))
        # reduce higher powers of y
        e = sp.expand(e.subs({y1**4: f(x1)**2, y2**4: f(x2)**2}))
        assert sp.simplify(e) == 0
    print('S1, S2 formulas: verified symbolically (sympy)')


def five_forms(m, n, t):
    t = Fr(t); u, v = t.numerator, t.denominator
    S = m*m + n*n
    F0 = m*m*v*v + n*n*u*u; F8 = n*n*v*v + m*m*u*u; F4 = Fr(S*(u*u + v*v), 2)
    Lf = F4 - 2*m*n*u*v; Uf = F4 + 2*m*n*u*v
    def sq(q):
        q = Fr(q); return q >= 0 and isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator
    if not all(sq(x) for x in (F0, F8, F4, Lf, Uf)): return 'not a solution'
    cells = [(m*u + n*v)**2, (m*u - n*v)**2, (n*u + m*v)**2, (n*u - m*v)**2, F0, F8, F4, Lf, Uf]
    return 'SOLUTION (distinct cells)' if len(set(cells)) == 9 else 'degenerate (repeated cells)'


def tors_Q(a2, a4, a6):
    """E(Q)_tors via PARI on an integral model, mapped back; each point checked on the curve."""
    den = sp.ilcm(*[sp.Rational(c).q for c in (a2, a4, a6)])
    # scale x = X/u^2: y^2 = x^3 + a2 x^2 + a4 x + a6 -> integral with u = den
    u = int(den)
    A2, A4, A6 = sp.Rational(a2)*u**2, sp.Rational(a4)*u**4, sp.Rational(a6)*u**6
    assert all(c.q == 1 for c in (A2, A4, A6))
    E = pari.ellinit([0, int(A2), 0, int(A4), int(A6)])
    T = pari.elltors(E)
    pts = [None]
    order = int(T[0])
    # enumerate all multiples / combinations of generators
    gens = [list(g) for g in T[2]]
    cyc = [int(c) for c in T[1]]
    allp = []
    import itertools
    for coeffs in itertools.product(*[range(c) for c in cyc]):
        P = pari('[0]')
        for c, g in zip(coeffs, gens):
            P = pari.elladd(E, P, pari.ellmul(E, g, c))
        allp.append(P)
    out = []
    for P in allp:
        if len(P) == 1: out.append(None); continue
        X, Y = sp.Rational(str(P[0])), sp.Rational(str(P[1]))
        x, y = X/u**2, Y/u**3
        assert sp.expand(y**2 - (x**3 + a2*x**2 + a4*x + a6)) == 0
        out.append((x, y))
    assert len(out) == order
    return out, cyc


def tors_K(a2, a4, a6):
    """E(Q(i))_tors via PARI (nfinit(y^2+1)); returns the list of x-coordinates as sympy numbers (None = O)."""
    den = sp.ilcm(*[sp.Rational(c).q for c in (a2, a4, a6)]); u = int(den)
    A2, A4, A6 = sp.Rational(a2)*u**2, sp.Rational(a4)*u**4, sp.Rational(a6)*u**6
    K = pari.nfinit('y^2+1')
    E = pari.ellinit([0, int(A2), 0, int(A4), int(A6)], K)
    T = pari.elltors(E)
    import itertools
    cyc = [int(c) for c in T[1]]; gens = T[2]
    xs = []
    for coeffs in itertools.product(*[range(c) for c in cyc]):
        P = pari('[0]')
        for c, g in zip(coeffs, gens):
            P = pari.elladd(E, P, pari.ellmul(E, g, c))
        if len(P) == 1: xs.append(None); continue
        X = pari.subst(pari.lift(P[0]), 'y', pari('I'))      # exact Gaussian rational
        Xs = sp.Rational(str(pari.real(X))) + sp.I*sp.Rational(str(pari.imag(X)))
        xs.append(sp.expand(Xs/u**2))
    return xs, cyc


def solve_T(A, r, a2, a4, a6, xT):
    xi = A/(I*w - r); xib = A/(-I*w - r)
    x1, x2 = xi, xT
    num1 = 2*(x1 + x2)*(x1*x2 + a4) + 4*a2*x1*x2 + 4*a6
    num2 = (x1*x2 - a4)**2 - 4*a6*(x1 + x2 + a2)
    expr = xib**2*(x1 - x2)**2 - xib*num1 + num2
    num = sp.numer(sp.together(sp.expand(expr)))
    P = sp.Poly(sp.expand(num), w)
    if P.is_zero: return 'IDENTITY', []
    re = sp.Poly([sp.re(c) for c in P.all_coeffs()], w); im = sp.Poly([sp.im(c) for c in P.all_coeffs()], w)
    g = sp.gcd(re, im) if not im.is_zero else re
    if re.is_zero: g = im
    roots = [rt for rt in sp.Poly(g, w).ground_roots().keys()] if g.degree() > 0 else []
    roots = [rt for rt in roots if rt.is_Rational]
    # also exclude spurious roots where a denominator vanishes (none for real w unless r = 0)
    return P.degree(), roots


def run(name, m, n, key, d, tw):
    M = model_of(m, n, key, d, +1)          # E = Jac(Y^2 = d Q)
    A = sp.Rational(str(M['A'])); r = sp.Rational(str(M['r']))
    _, a2, _, a4, a6 = [sp.Rational(str(c)) for c in M['ai']]
    # allowed T
    if tw == +1:
        TQ, cyc = tors_Q(a2, a4, a6)
        allowed = [None if P is None else P[0] for P in TQ]
        desc = 'E(Q)_tors %s' % cyc
    else:
        TQ, cyc = tors_Q(-a2, a4, -a6)       # E^(-1): y^2 = x^3 - a2 x^2 + a4 x - a6
        allowed = [None if P is None else -P[0] for P in TQ]
        desc = 'E^(-1)(Q)_tors %s, mapped by (X,Y) -> (-X, iY)' % cyc
    ts = {Fr(0)}  # T = O gives w = 0
    degs = []
    for xT in allowed:
        if xT is None: continue
        dg, roots = solve_T(A, r, a2, a4, a6, xT)
        if dg == 'IDENTITY': raise AssertionError('identity for T with x = %s' % xT)
        degs.append(dg)
        for rt in roots: ts.add(Fr(-int(sp.Rational(rt).p), int(sp.Rational(rt).q)))
    # special points: P = +-T (x rational): s0 = r + A/xT real
    for xT in allowed:
        if xT is None or xT == 0: continue
        s0 = r + A/xT
        if s0 == 0: ts.add(Fr(0))
    verdict = {str(t): five_forms(m, n, t) for t in sorted(ts)}
    # superset: all of E(K)_tors
    xsK, cycK = tors_K(a2, a4, a6)
    tsK = {Fr(0)}
    for xT in xsK:
        if xT is None: continue
        dg, roots = solve_T(A, r, a2, a4, a6, xT)
        if dg == 'IDENTITY': raise AssertionError('identity (E(K)_tors)')
        for rt in roots: tsK.add(Fr(-int(sp.Rational(rt).p), int(sp.Rational(rt).q)))
    verdictK = {str(t): five_forms(m, n, t) for t in sorted(tsK)}
    print('%s %s Q=%s d=%d rank-0 summand %s: allowed T: %s (%d points); equation degrees in w %s;'
          % (name, (m, n), key, d, 'E' if tw == 1 else 'E^(-1)', desc, len(allowed), degs))
    print('     rational t: %s' % verdict)
    print('     superset with all of E(Q(i))_tors %s (%d points): rational t: %s' % (cycK, len(xsK), verdictK))
    bad = [t for t, v in list(verdict.items()) + list(verdictK.items()) if v.startswith('SOLUTION')]
    assert not bad
    return dict(name=name, allowed=len(allowed), torsK=cycK, t=verdict, tK=verdictK)


ROUTES = [('991_A', 991, 263, '1235', 263, -1), ('991_B', 991, 263, '1346', 263, -1),
          ('719_A', 719, 161, '+35', 322, -1), ('719_B', 719, 161, '+25', 322, +1),
          ('809_A', 809, 409, '1345', 809, -1), ('809_B', 809, 409, '1236', 809, +1),
          # other usable rows of X9's table 3
          ('991_A2', 991, 263, '1236', 263, -1), ('991_B2', 991, 263, '1345', 263, +1),
          ('991_A3', 991, 263, '+35', 526, -1), ('991_B3', 991, 263, '+25', 526, +1),
          ('719_A2', 719, 161, '+45', 322, -1), ('719_B2', 719, 161, '+15', 322, -1)]

if __name__ == '__main__':
    check_S1S2()
    sel = sys.argv[1:] or None
    out = []
    for R in ROUTES:
        if sel and R[0] not in sel: continue
        out.append(run(*R))
    json.dump(out, open('step8_out.json', 'w'), indent=1, default=str)
    print('step8 OK')


def solve_T2(A, r, a2, a4, a6, xT):
    """Same equation as solve_T, multiplied by D1^2 D2^2 (D1 = i w - r, D2 = -i w - r) by hand, so that it is a
    polynomial of degree <= 4 in w:  A^2 (A - x2 D1)^2 - A D2 N1 + D2^2 N2,  where N1 = D1^2 num1(A/D1, x2),
    N2 = D1^2 num2(A/D1, x2) are polynomials in D1.  sympy with exact rationals; rational roots from
    gcd(Re, Im) (w real)."""
    D1 = I*w - r; D2 = -I*w - r
    x2 = xT
    # num1 = 2 (x1 + x2)(x1 x2 + a4) + 4 a2 x1 x2 + 4 a6, x1 = A/D1
    N1 = sp.expand(2*(A + x2*D1)*(A*x2 + a4*D1) + 4*a2*A*x2*D1 + 4*a6*D1**2)
    N2 = sp.expand((A*x2 - a4*D1)**2 - 4*a6*(A*D1 + (x2 + a2)*D1**2))
    expr = sp.expand(A**2*(A - x2*D1)**2 - A*D2*N1 + D2**2*N2)
    P = sp.Poly(expr, w)
    if P.is_zero: return 'IDENTITY', []
    cs = P.all_coeffs()
    re = sp.Poly([sp.re(c) for c in cs], w); im = sp.Poly([sp.im(c) for c in cs], w)
    if re.is_zero: g = im
    elif im.is_zero: g = re
    else: g = sp.gcd(re, im)
    roots = [rt for rt in sp.Poly(g, w).ground_roots().keys() if rt.is_Rational] if sp.Poly(g, w).degree() > 0 else []
    return P.degree(), roots
