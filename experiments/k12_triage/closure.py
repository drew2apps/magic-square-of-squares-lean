#!/usr/bin/env python3
# Written by an AI model (k12), not read by a person.
"""Exact check that each isogeny class listed in triage2.jsonl (from PARI's ellisomat, untrusted) is closed under
2-isogenies: for every curve and every rational 2-torsion point, the 2-isogenous curve is Q-isomorphic to a curve of
the list (isomorphism tested exactly with c4, c6: c4' = u^4 c4, c6' = u^6 c6 for a rational u)."""
import json, math, sys
import os  # i21
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21

def c46(ai):
    a1, a2, a3, a4, a6 = ai
    b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
    return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6

def is_sq(q):
    q = Fr(q)
    if q < 0: return False
    n, d = q.numerator, q.denominator
    return math.isqrt(n) ** 2 == n and math.isqrt(d) ** 2 == d

def iso(ai, bi):
    c4, c6 = c46(ai); d4, d6 = c46(bi)
    if (c4 == 0) != (d4 == 0) or (c6 == 0) != (d6 == 0): return False
    if c4 and c6:
        if Fr(c4 ** 3, c6 ** 2) != Fr(d4 ** 3, d6 ** 2): return False  # same j
        u2 = Fr(d6, c6) / Fr(d4, c4)          # u^2
        return is_sq(u2) and Fr(d4, c4) == u2 * u2
    if c4:  # j = 1728: c6 = 0, need c4' / c4 a fourth power
        r = Fr(d4, c4)
        if not is_sq(r): return False
        s = Fr(math.isqrt(r.numerator), math.isqrt(r.denominator))
        return is_sq(s)
    r = Fr(d6, c6)  # j = 0: sixth power
    n, d = abs(r.numerator), r.denominator
    return round(n ** (1 / 6)) ** 6 == n and round(d ** (1 / 6)) ** 6 == d and r > 0

def roots_x(ai):
    """rational roots of the 2-division cubic of 4x^3 + b2 x^2 + 2 b4 x + b6 (as Fractions)"""
    a1, a2, a3, a4, a6 = ai
    b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
    # X = 4x: X^3 + b2 X^2 + 8 b4 X + 16 b6, integer roots divide 16 b6 (or 0)
    import sympy
    X = sympy.symbols('X')
    rts = sympy.Poly(X ** 3 + b2 * X ** 2 + 8 * b4 * X + 16 * b6, X).ground_roots()
    return [int(r) for r in rts], (b2, b4, b6)

def two_isog(ai):
    """the curves 2-isogenous to ai (one per rational 2-torsion point), as [0, A, 0, B, 0] models"""
    rts, (b2, b4, b6) = roots_x(ai)
    out = []
    for e in rts:
        a = 3 * e + b2; b = 3 * e * e + 2 * b2 * e + 8 * b4   # Y^2 = X(X^2 + aX + b) after X -> X + e
        out.append([0, -2 * a, 0, a * a - 4 * b, 0])
    return out

def main():
    rows = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'triage2.jsonl'))]  # i21
    classes = {}
    for r in rows:
        for c in r['classes']:
            key = tuple(sorted(tuple(x['ai']) for x in c['curves']))
            classes[key] = c
    bad = 0
    for key, c in classes.items():
        curves = [list(k) for k in key]
        for ai in curves:
            for bi in two_isog(ai):
                if not any(iso(bi, ci) for ci in curves):
                    bad += 1; print('not closed', ai, bi)
    print(len(classes), 'classes,', sum(len(k) for k in classes), 'curves; classes not closed under 2-isogenies:', bad)

if __name__ == '__main__':
    main()
