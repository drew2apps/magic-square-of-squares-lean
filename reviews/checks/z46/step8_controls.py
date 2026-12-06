#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Controls for step8.py: (i) the closures of the chain at square-type ratios, where the degenerate t = +-1 must be
returned by equations with T != O (not put in by hand); (ii) an even quartic, where the equation must be an
identity for some T (SECOND_DESCENT.md section 3)."""
import step8 as S8
from fractions import Fraction as Fr
import sympy as sp
from curves import model_of

def run_ctrl(name, m, n, key, d, tw):
    M = model_of(m, n, key, d, +1)
    A = sp.Rational(str(M['A'])); r = sp.Rational(str(M['r']))
    _, a2, _, a4, a6 = [sp.Rational(str(c)) for c in M['ai']]
    xsK, cycK = S8.tors_K(a2, a4, a6)
    found = {}
    ident = []
    for xT in xsK:
        if xT is None: continue
        dg, roots = S8.solve_T(A, r, a2, a4, a6, xT)
        if dg == 'IDENTITY': ident.append(xT); continue
        for rt in roots:
            t = Fr(-int(sp.Rational(rt).p), int(sp.Rational(rt).q)); found.setdefault(str(t), []).append(str(xT))
    print('%s %s Q=%s d=%d: E(K)_tors %s; t from equations with T != O: %s; identities for %d torsion points'
          % (name, (m, n), key, d, cycK, {t: (S8.five_forms(m, n, Fr(t)), len(v)) for t, v in found.items()}, len(ident)))
    return found, ident

f, i = run_ctrl('195,28', 195, 28, '1356', 1, +1); assert '1' in f and '-1' in f and not i
f, i = run_ctrl('223,167', 223, 167, '1356', 37241, -1); assert '1' in f and '-1' in f and not i
f, i = run_ctrl('861,620', 861, 620, '+23', 713842, -1); assert '1' in f and '-1' in f and not i
f, i = run_ctrl('609,200', 609, 200, '+14', 661762, +1); assert '1' in f and '-1' in f and not i
for mm, nn in ((719, 161), (991, 263)):
    for key in ('1256', '3456'):
        Q = S8.model_of  # noqa
        from curves import quartic
        P = quartic(mm, nn, key); q0 = P[0]; lc = P[4]
        import descent as D
        def sqf(x):
            x = Fr(x); n_ = x.numerator*x.denominator; sg = -1 if n_ < 0 else 1; n_ = abs(n_); o = 1
            for p in D.primes_of(n_):
                if D.vp(n_, p) % 2: o *= p
            return sg*o
        f, i = run_ctrl('%d,%d even' % (mm, nn), mm, nn, key, sqf(q0), +1)
        assert i, 'even quartic without identity'
print('step8 controls OK')
