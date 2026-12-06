# Written by an AI model (refk12), not read by a person.
"""Exact check that each of K12's 109 closing classes (k12/triage2.jsonl, minimal models from PARI) is closed under
rational 2-isogenies: for every curve and every rational 2-torsion point T, the quotient E/<T> (Velu, after moving T
to (0,0): y^2 = x(x^2 + A x + B) -> y^2 = x(x^2 - 2A x + A^2 - 4B)) is isomorphic over Q to a member of the class
(same j, and c6'c4/(c6 c4') a rational square when c4 c6 != 0).  Odd-degree isogenies need no check: they induce
isomorphisms of E[2] and of Sel^2, so they cannot change dim Sel^2 or dim E(Q)[2].  No PARI.
usage: python3 -I closure_check.py"""
import json, math
import os  # i21
from fractions import Fraction as Fr
import sympy

def invariants(a1, a2, a3, a4, a6):
    b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4; c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    return b2, b4, b6, c4, c6

def is_sq(q):
    q = Fr(q)
    if q <= 0: return False
    return math.isqrt(q.numerator) ** 2 == q.numerator and math.isqrt(q.denominator) ** 2 == q.denominator

def iso(c4, c6, d4, d6):
    if c4 == 0 or c6 == 0:
        if c4 == 0 and d4 == 0:
            # j = 0: need c6/d6 a sixth power... check d6/c6 = u^6
            r = Fr(d6, c6); n, d = r.numerator, r.denominator
            return n > 0 and round(abs(n) ** (1 / 6)) ** 6 == n and round(d ** (1 / 6)) ** 6 == d
        if c6 == 0 and d6 == 0:
            r = Fr(d4, c4); n, d = r.numerator, r.denominator
            return n > 0 and round(n ** 0.25) ** 4 == n and round(d ** 0.25) ** 4 == d
        return False
    if d4 == 0 or d6 == 0: return False
    if Fr(c4 ** 3, c6 ** 2) != Fr(d4 ** 3, d6 ** 2): return False
    return is_sq(Fr(d6 * c4, c6 * d4))

def main():
    rows = [json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'triage2.jsonl'))]  # i21
    classes = {}
    for r in rows:
        for c in r['classes']:
            if all(x['pari'][0] == 0 for x in c['curves']):
                classes[tuple(sorted(tuple(x['ai']) for x in c['curves']))] = 1
    nfail = 0; nedges = 0
    for key in classes:
        inv = [invariants(*ai) for ai in key]
        for ai, (b2, b4, b6, c4, c6) in zip(key, inv):
            # short model y^2 = X^3 + b2 X^2 + 8 b4 X + 16 b6 (X = 4x + b2-shift), 2-torsion: rational roots
            x = sympy.symbols('x')
            P = sympy.Poly(x ** 3 + b2 * x ** 2 + 8 * b4 * x + 16 * b6, x)
            roots = [r for r in sympy.roots(P, filter='Q').keys()]
            roots = [sympy.Rational(r) for r in roots if r.is_rational]
            for e in roots:
                e = int(e)
                A = 3 * e + b2; B = 3 * e * e + 2 * b2 * e + 8 * b4      # y^2 = x(x^2 + A x + B)
                A2, B2 = -2 * A, A * A - 4 * B
                _, _, _, d4, d6 = invariants(0, A2, 0, B2, 0)
                nedges += 1
                if not any(iso(cc4, cc6, d4, d6) for (_, _, _, cc4, cc6) in inv):
                    nfail += 1; print('NOT CLOSED', ai, e)
    print('classes', len(classes), 'curves', sum(len(k) for k in classes), '2-isogenies checked', nedges, 'failures', nfail)

main()
