#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.  X9's sextic routes at the square-type (2331,1300),
(2752,825), (2793,424): the four reciprocal sextics, d from alpha0 alpha8 at t = 1 (and checked at t = -1), own full
2-descent bound on each summand (curves with full 2-torsion), step 8 where 0.  Bounds that hold only on another
member of the isogeny class are not reached by this script."""
import sys
import sympy as sp
import sextic as SX
for arg in sys.argv[1:]:
    m, n = map(int, arg.split(','))
    S = m*m + n*n; assert sp.sqrt(S).is_Integer
    I = sp.I
    for key, f in (('14+-', lambda t: (m + I*n*t)*(n + I*m*t)), ('23+-', lambda t: (m - I*n*t)*(n - I*m*t))):
        cls = []
        for t in (1, -1):
            z = sp.expand(f(t))   # alpha0 alpha8 (or conjugates) at (u, v) = (t, 1)
            cls.append(z)
        # i S ~ 2, -i S ~ 2 in K*/K*^2 when S is a square
        for z in cls: assert sp.re(z) == 0 and sp.im(z) != 0
        for sign in (+1, -1):
            SX.run(m, n, key, 2, sign)
