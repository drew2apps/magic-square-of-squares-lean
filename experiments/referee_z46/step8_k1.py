#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Step 8 on K1's models (root r = 1, from L5, x = c1/(s - 1); int16_k1 d6dd917): the same method as step8.py
(allowed torsion, solve_T2, and the superset E(Q(i))_tors), so that the Lean chain's model and the step-8 data
agree.  Base-point independence (r = 1 versus r = m/n) is argued in the report; this recomputes anyway."""
import sympy as sp
from fractions import Fraction as Fr
import step8 as S8
from curves import quartic, shift
def run(name, m, n, key, d, tw):
    Q = quartic(m, n, key); c = shift([d*x for x in Q], Fr(1)); assert c[0] == 0
    c1, c2, c3, c4 = [sp.Rational(v.numerator, v.denominator) for v in c[1:]]
    A, r = c1, sp.Integer(1)
    a2, a4, a6 = c2, c1*c3, c1*c1*c4
    if tw == 1:
        TQ, cyc = S8.tors_Q(a2, a4, a6); allowed = [None if P is None else P[0] for P in TQ]
    else:
        TQ, cyc = S8.tors_Q(-a2, a4, -a6); allowed = [None if P is None else -P[0] for P in TQ]
    ts = {Fr(0)}; polys = []
    for xT in allowed:
        if xT is None: continue
        dg, roots = S8.solve_T2(A, r, a2, a4, a6, xT); assert dg != 'IDENTITY'
        polys.append((str(xT), dg, [str(z) for z in roots]))
        for z in roots: ts.add(Fr(-int(z.p), int(z.q)))
    for xT in allowed:
        if xT is not None and xT != 0 and r + A/xT == 0: ts.add(Fr(0))
    xsK, cycK = S8.tors_K(a2, a4, a6); tsK = {Fr(0)}
    for xT in xsK:
        if xT is None: continue
        dg, roots = S8.solve_T2(A, r, a2, a4, a6, xT); assert dg != 'IDENTITY'
        for z in roots: tsK.add(Fr(-int(z.p), int(z.q)))
    v = {str(t): S8.five_forms(m, n, t) for t in ts}; vK = {str(t): S8.five_forms(m, n, t) for t in tsK}
    print('%s: r = 1, A = c1 = %s; summand %s, allowed torsion %s; polynomials (x(T), degree, rational roots) %s; t: %s; '
          'superset E(Q(i))_tors %s: t: %s' % (name, A, 'E' if tw == 1 else 'E^(-1)', cyc, polys, v, cycK, vK))
    assert not [t for t, s in list(v.items()) + list(vK.items()) if s.startswith('SOLUTION')]
run('991 case 0 (Einv991)', 991, 263, '1235', 263, -1)
run('719 case 0 (Einv719)', 719, 161, '+35', 322, -1)
run('719 case inf (Einf719)', 719, 161, '+25', 322, +1)
print('step8_k1 OK')
