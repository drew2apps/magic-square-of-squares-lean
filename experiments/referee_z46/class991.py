#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.  The 2-power isogeny class of the (991,263) curve: torsion
of each member, the isogeny-degree matrix, and the Legendre form y^2 = x(x - e2)(x - e3) of each full-2-torsion
member (for RankZeroGen)."""
import cypari2, sympy as sp
pari = cypari2.Pari()
e2, e3 = 42978642333, -43697445792
E = pari.ellinit([0, -(e2 + e3), 0, e2*e3, 0])
cls = pari.ellisomat(E, 2, 1)
print('degree matrix', cls[1])
x = sp.symbols('x')
for i, F in enumerate(cls[0]):
    Fm = pari.ellminimalmodel(pari.ellinit(F))
    b2, b4, b6 = int(Fm[5]), int(Fm[6]), int(Fm[7])
    P = sp.Poly(x**3 + b2*x**2 + 8*b4*x + 16*b6, x)
    rts = sorted(int(r) for r in P.ground_roots() if r.is_Integer)
    leg = None
    if len(rts) == 3:
        # y^2 = (x - r1)(x - r2)(x - r3) with x scaled by 4: shift to r1 = 0, then divide by 4 if possible
        es = [r - rts[0] for r in rts[1:]]
        while all(e % 4 == 0 for e in es): es = [e//4 for e in es]
        leg = es
    print(i, [int(c) for c in Fm[:5]], 'torsion', pari.elltors(Fm)[1], 'Legendre form (x shifted):', leg)
