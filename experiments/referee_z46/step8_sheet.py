#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Lean data for step 8 of the routes: the model y^2 = x^3 + a2 x^2 + a4 x + a6 of Y^2 = d Q(s) (x = A/(s - r)), the
allowed torsion (E(Q)_tors or the image of E^(-1)(Q)_tors) with a reduction certificate for its order (#E(F_p)
at good odd p: the gcd), and for each T != O the step-8 polynomial in w (degree <= 4, solve_T2), the gcd of its real
and imaginary parts and the rational roots."""
import sympy as sp
from math import gcd
import step8 as S8
from curves import model_of
w = S8.w; I = sp.I

def count(a2, a4, a6, p):
    a2, a4, a6 = [int(sp.Rational(c).p * pow(int(sp.Rational(c).q), -1, p)) % p for c in (a2, a4, a6)]
    tot = p + 1
    for X in range(p):
        v = (X*X*X + a2*X*X + a4*X + a6) % p
        if v: tot += 1 if pow(v, (p - 1)//2, p) == 1 else -1
    return tot

def tors_cert(a2, a4, a6, want):
    b2, b4, b6 = 4*a2, 2*a4, 4*a6; b8 = 4*a2*a6 - a4*a4
    disc = sp.Rational(-b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6)
    g = 0; used = []
    for p in sp.primerange(3, 400):
        if disc.p % p == 0 or any(sp.Rational(c).q % p == 0 for c in (a2, a4, a6)): continue
        c = count(a2, a4, a6, p); g = gcd(g, c); used.append((p, c))
        if g == want: break
    return g, used

for (name, m, n, key, d, tw) in [('991 case t=0', 991, 263, '1235', 263, -1), ('719 case t=0', 719, 161, '+35', 322, -1),
                                 ('719 case t=inf', 719, 161, '+25', 322, +1), ('809 case t=0', 809, 409, '1345', 809, -1)]:
    M = model_of(m, n, key, d, +1)
    A = sp.Rational(str(M['A'])); r = sp.Rational(str(M['r']))
    _, a2, _, a4, a6 = [sp.Rational(str(c)) for c in M['ai']]
    if tw == 1:
        TQ, cyc = S8.tors_Q(a2, a4, a6); allowed = [P for P in TQ]
        g, used = tors_cert(a2, a4, a6, len(TQ))
    else:
        TQ, cyc = S8.tors_Q(-a2, a4, -a6); allowed = [None if P is None else (-P[0], I*P[1]) for P in TQ]
        g, used = tors_cert(-a2, a4, -a6, len(TQ))
    print('## %s: Q = %s, d = %d, r = %s, A = %s' % (name, key, d, r, A))
    print('   E: a2 = %s, a4 = %s, a6 = %s' % (a2, a4, a6))
    print('   rank-0 summand %s; its torsion %s, certificate gcd #E(F_p) = %d from %s' % ('E' if tw == 1 else 'E^(-1)', cyc, g, used))
    for T in allowed:
        if T is None: print('   T = O: conj(xi) = xi, w = 0 (t = 0)'); continue
        xT = T[0]
        D1 = I*w - r; D2 = -I*w - r
        N1 = sp.expand(2*(A + xT*D1)*(A*xT + a4*D1) + 4*a2*A*xT*D1 + 4*a6*D1**2)
        N2 = sp.expand((A*xT - a4*D1)**2 - 4*a6*(A*D1 + (xT + a2)*D1**2))
        P = sp.Poly(sp.expand(A**2*(A - xT*D1)**2 - A*D2*N1 + D2**2*N2), w)
        cs = P.all_coeffs()
        re = sp.Poly([sp.re(c) for c in cs], w); im = sp.Poly([sp.im(c) for c in cs], w)
        gg = re if im.is_zero else (im if re.is_zero else sp.gcd(re, im))
        roots = [x for x in sp.Poly(gg, w).ground_roots()] if sp.Poly(gg, w).degree() > 0 else []
        print('   T with x = %s: degree %d in w; gcd(Re, Im) = %s; rational roots %s' %
              (xT, P.degree(), sp.factor(gg.as_expr()), roots))
