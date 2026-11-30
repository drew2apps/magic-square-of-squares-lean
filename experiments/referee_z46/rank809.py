#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Item 5: own full 2-descent over Q x Q(sqrt 2) on X9's (809,409) leaf
[0,-1,0,-4350899660484700737,3487581724270396365227526273], and on the other Z/2 curves of its 2-isogeny class."""
import sympy as sp
import descent_sqrt2 as Q2
import descent as D
import cypari2
pari = cypari2.Pari()
def to_form(ai):
    a1, a2, a3, a4, a6 = ai
    assert a1 == 0 and a3 == 0
    x = sp.symbols('x')
    P = sp.Poly(x**3 + a2*x**2 + a4*x + a6, x)
    roots = [r for r in P.ground_roots() if r.is_Integer]
    assert len(roots) == 1
    e1 = int(roots[0])
    q, rem = sp.div(P, sp.Poly(x - e1, x)); assert rem.is_zero
    g2, g1, g0 = [int(c) for c in q.all_coeffs()]; assert g2 == 1
    return e1, g1, g0
leaf = [0, -1, 0, -4350899660484700737, 3487581724270396365227526273]
E = pari.ellinit(leaf)
cls = pari.ellisomat(E, 2, 1)
for F in cls[0]:
    Fm = pari.ellminimalmodel(pari.ellinit(F))
    ai = [int(c) for c in Fm[:5]]
    tors = pari.elltors(Fm)[1]
    # move to a1 = a3 = 0
    if ai[0] or ai[2]:
        b2, b4, b6 = int(Fm[5]), int(Fm[6]), int(Fm[7])
        ai = [0, b2, 0, 8*b4, 16*b6]     # y^2 = x^3 + b2 x^2 + 8 b4 x + 16 b6 (scaled, isomorphic)
    x = sp.symbols('x')
    nroots = len([r for r in sp.Poly(x**3 + ai[1]*x**2 + ai[3]*x + ai[4], x).ground_roots() if r.is_Integer])
    if nroots != 1:
        print('member %s torsion %s: full 2-torsion, skipped here (dim Sel^2 by descent.full_selmer elsewhere)' % (ai, tors)); continue
    e1, g1, g0 = to_form(ai)
    dg = g1*g1 - 4*g0
    sq2 = dg % 2 == 0 and sp.sqrt(dg//2).is_Integer
    if not sq2:
        print('member %s: quadratic field disc %s, not Q(sqrt 2): skipped' % (ai, sp.factorint(dg))); continue
    res = Q2.selmer(e1, g1, g0, seed=809)
    r, R, s, _ = pari.ellrank(pari.ellinit(ai))
    print('member %s torsion %s: e1 = %d, g = x^2 + %d x + %d; own dim Sel^2 = %d, bound %d; S = %s; PARI ellrank (r,R,s) = %s'
          % (ai, tors, e1, g1, g0, res['dim'], res['dim'] - 1, res['S'], (int(r), int(R), int(s))))
