#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Planted control for the case-split curves (absent from X9's material).  For a twice-square ratio m:n and the
quartic Q = L1 L2 L3 L5 (the (991,263) route's quartic of case t = 0), take rational t0 = u/v (not 0, +-1, inf)
with F8(u,v)(u^2 + v^2) a rational square, so that z = v^4 Q(-i t0) = N(alpha0) conj(alpha8) i conj(gamma4) has a
rational class d in K*/K*^2 (no first descent: these t0 are not solutions).  Then (s0, Y0), s0 = -i t0, is a real
K-point of Y^2 = d Q(s).  If a summand (E or E^(-1)) has own 2-descent bound 0, step 8 (step8.solve_T2 over the
allowed torsion) must return t0: the machinery has to see a point that exists.  Also the wrong twist: with d
replaced by 3d (the point is then not on the curve) the solver need not return t0, and it is recorded whether it does.
"""
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt
import sympy as sp
import descent as D
import step8 as S8
import closecheck as CC
from curves import model_of, quartic
from classes import gsq_free_rational

I = sp.I

def is_sq(n): return n >= 0 and isqrt(n)**2 == n

def returned_ts(m, n, key, d, tw):
    M = model_of(m, n, key, d, +1)
    A = sp.Rational(str(M['A'])); r = sp.Rational(str(M['r']))
    _, a2, _, a4, a6 = [sp.Rational(str(c)) for c in M['ai']]
    if tw == 1:
        TQ, _ = S8.tors_Q(a2, a4, a6); allowed = [None if P is None else P[0] for P in TQ]
    else:
        TQ, _ = S8.tors_Q(-a2, a4, -a6); allowed = [None if P is None else -P[0] for P in TQ]
    ts = {Fr(0)}
    for xT in allowed:
        if xT is None: continue
        dg, roots = S8.solve_T2(A, r, a2, a4, a6, xT)
        assert dg != 'IDENTITY'
        for rt in roots: ts.add(Fr(-int(sp.Rational(rt).p), int(sp.Rational(rt).q)))
    return ts

def main(ratios, H):
    key = '1235'
    tested = seen = wrong_hits = wrong_tests = 0
    for (m, n) in ratios:
        S = m*m + n*n; assert S % 2 == 0 and is_sq(S // 2)
        for v in range(1, H + 1):
            for u in range(1, H + 1):
                if gcd(u, v) != 1 or u == v: continue
                F8 = n*n*v*v + m*m*u*u
                if not is_sq(F8*(u*u + v*v)): continue
                for sgn in (1, -1):
                    t0 = Fr(sgn*u, v)
                    s0 = -I*sp.Rational(t0.numerator, t0.denominator)
                    Q = quartic(m, n, key)
                    z = sum(sp.Rational(Q[k])*s0**k for k in range(5))
                    d = gsq_free_rational(sp.expand(z))
                    if d is None:
                        print("class not rational at", (m, n), t0, z); continue
                    seen += 1
                    for dd in (d, -d):
                        M = model_of(m, n, key, dd, +1)
                        _, a2, _, a4, a6 = M['ai']
                        for tw in (+1, -1):
                            ai = (a2, a4, a6) if tw == 1 else (-a2, a4, -a6)
                            bd, how = CC.bound(*ai, edges=False)
                            if bd != 0: continue
                            ts = returned_ts(m, n, key, dd, tw)
                            tested += 1
                            ok = t0 in ts
                            print('(%d,%d) t0 = %s: d = %d, summand %s of bound 0 (%s): t0 returned: %s'
                                  % (m, n, t0, dd, 'E' if tw == 1 else 'E^(-1)', how, ok), flush=True)
                            assert ok, 'planted point not returned'
                            # wrong class: 3 dd
                            M3 = model_of(m, n, key, 3*dd, +1)
                            ts3 = returned_ts(m, n, key, 3*dd, tw)
                            wrong_tests += 1; wrong_hits += (t0 in ts3)
    print('planted: %d points t0, %d summands of bound 0 tested, all returned t0; with 3d instead of d: %d of %d '
          'return t0 (not required)' % (seen, tested, wrong_hits, wrong_tests))

if __name__ == '__main__':
    H = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    from math import isqrt as _r
    rat = [(m, n) for m in range(2, 260) for n in range(1, m) if gcd(m, n) == 1 and (m*m + n*n) % 2 == 0
           and _r((m*m + n*n)//2)**2 == (m*m + n*n)//2]
    main(rat[:int(sys.argv[2]) if len(sys.argv) > 2 else 12], H)
