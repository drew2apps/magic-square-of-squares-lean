#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

X9's section 2 (the quotient of the genus-2 curve Y^2 = d F(s), F a reciprocal sextic, by s -> 1/s), own check:
 (a) F(s) = s^3 G(U), U = s + 1/s, for the four reciprocal sextics; Y1 = Y0 (s0 + 1)/s0^2 gives
     Y1^2 = d G(U0)(U0 + 2), Y0 (s0 - 1)/s0^2 gives d G(U0)(U0 - 2) (sympy identities);
 (b) the class of v^6 F(s0) at the two degenerate tuples (square type: t = 1, -1) and the d used;
 (c) the Jacobians E+ (U + 2) and E- (U - 2), their twists, own rank bounds (descent.py);
 (d) step 8 for the curve Y^2 = d G(U)(U +- 2) with U0 = i w (w = 1/t0 - t0), sigma U0 = -U0, own solve_T;
     a rational w gives t0 rational iff w^2 + 4 is a square; those t0 are tested in the five forms.
"""
import sys
from fractions import Fraction as Fr
from math import isqrt
import sympy as sp
import descent as D
import step8 as S8
import closecheck as CC

s, U = sp.symbols('s U')

def forms(m, n):
    S = m*m + n*n; Dd = m*m - n*n
    return {'1': m - n*s, '2': m + n*s, '3': n + m*s, '4': n - m*s, '5': 1 - s, '6': 1 + s,
            '+': S*s**2 - 2*Dd*s + S, '-': S*s**2 + 2*Dd*s + S}

def G_of(F):
    """F reciprocal of degree 6: F(s) = s^3 G(s + 1/s)."""
    P = sp.Poly(F, s); f = [P.coeff_monomial(s**k) for k in range(7)]
    assert all(sp.simplify(f[k] - f[6 - k]) == 0 for k in range(7)), 'not reciprocal'
    G = f[6]*(U**3 - 3*U) + f[5]*(U**2 - 2) + f[4]*U + f[3]
    assert sp.expand(s**3*G.subs(U, s + 1/s) - F) == 0
    return sp.expand(G)

def model(Qpoly, d, r):
    """Y^2 = d Qpoly(U) (degree 4), Qpoly(r) = 0: y^2 = x^3 + c2 x^2 + c1 c3 x + c1^2 c4, x = c1/(U - r)."""
    h = sp.symbols('h')
    P = sp.Poly(sp.expand(d*Qpoly.subs(U, r + h)), h)
    c = [P.coeff_monomial(h**k) for k in range(5)]
    assert c[0] == 0 and c[1] != 0
    return c[1], (c[2], c[1]*c[3], c[1]**2*c[4])

def five(m, n, t): return S8.five_forms(m, n, t)

def run(m, n, key, d, sign):
    F = forms(m, n); Fs = sp.Integer(1)
    for k in key: Fs *= F[k]
    Fs = sp.expand(Fs)
    G = G_of(Fs)
    # (a) the identities, symbolic in s0, Y0 with Y0^2 = d F(s0)
    Y0, s0 = sp.symbols('Y0 s0')
    for sg in (+1, -1):
        Y1 = Y0*(s0 + sg)/s0**2
        lhs = sp.expand((Y1**2).subs(Y0**2, d*Fs.subs(s, s0)))
        rhs = d*G.subs(U, s0 + 1/s0)*(s0 + 1/s0 + 2*sg)
        assert sp.simplify(lhs - rhs) == 0
    Q = sp.expand(G*(U + 2*sign))
    r = -2*sign
    A, (a2, a4, a6) = model(Q, d, r)
    res = {}
    for tw in (+1, -1):
        ai = (a2, a4, a6) if tw == 1 else (-a2, a4, -a6)
        bd, how = CC.bound(*ai, edges=False)
        res[tw] = (bd, how)
    print('(%d,%d) sextic %s, d = %d, quotient E%s (U %s 2): bounds E: %s, E^(-1): %s'
          % (m, n, key, d, '+' if sign == 1 else '-', '+' if sign == 1 else '-', res[1], res[-1]))
    # (d) step 8 on the summand(s) of bound 0
    for tw in (+1, -1):
        if res[tw][0] != 0: continue
        A_, r_ = sp.Rational(A), sp.Rational(r)
        a2_, a4_, a6_ = sp.Rational(a2), sp.Rational(a4), sp.Rational(a6)
        if tw == 1:
            TQ, cyc = S8.tors_Q(a2_, a4_, a6_); allowed = [None if P is None else P[0] for P in TQ]
        else:
            TQ, cyc = S8.tors_Q(-a2_, a4_, -a6_); allowed = [None if P is None else -P[0] for P in TQ]
        ws = {sp.Integer(0)}
        for xT in allowed:
            if xT is None: continue
            dg, roots = S8.solve_T2(A_, r_, a2_, a4_, a6_, xT)
            assert dg != 'IDENTITY'
            ws |= set(roots)
        # special points: x = x(T) rational -> U0 = r + A/x real: in iQ only if 0
        for xT in allowed:
            if xT is not None and xT != 0 and r_ + A_/xT == 0: ws.add(sp.Integer(0))
        ts = {}
        for wv in ws:
            wv = Fr(int(sp.Rational(wv).p), int(sp.Rational(wv).q))
            disc = wv*wv + 4
            if isqrt(disc.numerator)**2 == disc.numerator and isqrt(disc.denominator)**2 == disc.denominator:
                rt = Fr(isqrt(disc.numerator), isqrt(disc.denominator))
                for t0 in ((-wv + rt)/2, (-wv - rt)/2):
                    ts[str(t0)] = five(m, n, t0)
            else:
                ts['w=%s' % wv] = 'no rational t'
        print('    step 8 on %s (allowed T: %d): w found %s; t: %s' % ('E' if tw == 1 else 'E^(-1)', len(allowed),
              sorted(str(x) for x in ws), ts))
        assert not [t for t, v in ts.items() if v.startswith('SOLUTION')]
    return res

if __name__ == '__main__':
    # (440,279): class of L1 L4 q+ q- at t = +-1
    m, n = 440, 279
    a0 = {1: m + sp.I*n, -1: m - sp.I*n}; a8 = {1: n + sp.I*m, -1: n - sp.I*m}
    for t in (1, -1):
        print('t = %d: alpha0 alpha8 = %s' % (t, sp.expand(a0[t]*a8[t])))
    run(440, 279, '14+-', 2, +1)
    run(440, 279, '14+-', 2, -1)
    run(440, 279, '23+-', 2, +1)
    run(440, 279, '23+-', 2, -1)
    print('sextic OK')
