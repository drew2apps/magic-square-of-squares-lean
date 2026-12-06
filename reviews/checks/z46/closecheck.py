#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Item 6 (controls), own pipeline for a twice-square ratio m:n (S = 2k^2): for each case (t = 0: d = Q(0); t = inf:
d = lc(Q), classes as checked in classes.py), for the non-even quartics of the family (products of four L's or
q+ with two L's, up to s -> -s), the summands E = Jac(Y^2 = dQ) and E^(-1); own rank bound: full 2-descent
(descent.full_selmer) and the three 2-isogeny descents when the 2-torsion is full, the 2-isogeny descent of the
rational 2-torsion point otherwise (the bound is that of the pair of 2-isogenous curves); a summand with bound 0
is passed to step8.run (own step 8).  A case is closed when one summand of bound 0 passes step 8 with only
degenerate t.  PARI: factoring (primes checked), cubic roots (checked), nothing else.

usage: python3 closecheck.py m,n [m,n ...]
"""
import sys, time, json
from fractions import Fraction as Fr
from itertools import combinations
import sympy as sp
import descent as D
import step8 as S8
from curves import model_of, quartic
import cypari2
pari = cypari2.Pari()


def keys():
    swap = {'1': '2', '2': '1', '3': '4', '4': '3', '5': '6', '6': '5', '+': '-', '-': '+'}
    out, seen = [], set()
    ks = [''.join(c) for c in combinations('123456', 4)] + ['+' + ''.join(c) for c in combinations('123456', 2)] \
        + ['-' + ''.join(c) for c in combinations('123456', 2)]
    for k in ks:
        norm = ''.join(sorted(k)); img = ''.join(sorted(swap[c] for c in k))
        if norm in seen or img in seen: continue
        seen.add(norm)
        if k in ('1234', '1256', '3456'): continue      # even quartics: identity in step 8
        out.append(k)
    return out


def sqf(x):
    x = Fr(x); n_ = x.numerator*x.denominator; sg = -1 if n_ < 0 else 1; n_ = abs(n_); o = 1
    for p in D.primes_of(n_):
        if D.vp(n_, p) % 2: o *= p
    return sg*o


def integral(a2, a4, a6):
    den = 1
    for c in (a2, a4, a6): den = sp.ilcm(den, sp.Rational(c).q)
    u = int(den)
    return int(sp.Rational(a2)*u**2), int(sp.Rational(a4)*u**4), int(sp.Rational(a6)*u**6)


def bound(a2, a4, a6, edges=True):
    A2, A4, A6 = integral(a2, a4, a6)
    x = sp.symbols('x')
    roots = [r for r in sp.Poly(x**3 + A2*x**2 + A4*x + A6, x).ground_roots() if r.is_Integer]
    for r in roots: assert r**3 + A2*r**2 + A4*r + A6 == 0
    roots = [int(r) for r in roots]
    if len(roots) == 3:
        e = sorted(roots)
        F = D.full_selmer(e[0], e[1], e[2], seed=7)
        b_full = F['dim'] - 2
        b_iso = []
        for i in (range(3) if edges else ()):
            o = [e[j] - e[i] for j in range(3) if j != i]
            a, b = -(o[0] + o[1]), o[0]*o[1]
            s1, _ = D.isogeny_selmer(a, b); s2, _ = D.isogeny_selmer(-2*a, a*a - 4*b)
            b_iso.append((len(s1)*len(s2)).bit_length() - 1 - 2)
        return min([b_full] + b_iso), 'full %d, isog %s' % (b_full, b_iso)
    if len(roots) == 1:
        r = roots[0]
        # x -> x + r: x^3 + (3r + A2) x^2 + (3r^2 + 2 A2 r + A4) x
        a = 3*r + A2; b = 3*r*r + 2*A2*r + A4
        s1, _ = D.isogeny_selmer(a, b); s2, _ = D.isogeny_selmer(-2*a, a*a - 4*b)
        bd = (len(s1)*len(s2)).bit_length() - 1 - 2
        return bd, 'isog %d' % bd
    return None, 'no rational 2-torsion'


def run_ratio(m, n, budget=900):
    t0 = time.time()
    S = m*m + n*n; assert S % 2 == 0 and sp.sqrt(S//2).is_Integer
    res = {}
    for case in ('t=0', 't=inf'):
        res[case] = None
        for key in keys():
            if time.time() - t0 > budget: res[case] = res[case] or 'budget'; break
            P = quartic(m, n, key)
            d = sqf(P[0] if case == 't=0' else P[4])
            M = model_of(m, n, key, d, +1)
            _, a2, _, a4, a6 = M['ai']
            for tw in (+1, -1):
                ai = (a2, a4, a6) if tw == 1 else (-a2, a4, -a6)
                bd, how = bound(*ai)
                if bd == 0:
                    out = S8.run('%d,%d %s' % (m, n, case), m, n, key, d, tw)
                    bad = [t for t, v in out['t'].items() if not v.startswith('degenerate') and v != 'not a solution']
                    assert not bad
                    res[case] = dict(key=key, d=d, summand='E' if tw == 1 else 'E^(-1)', how=how,
                                     t=out['t'])
                    break
            if isinstance(res[case], dict): break
    print('RESULT %d,%d: %s   (%.0f s)' % (m, n, json.dumps(res), time.time() - t0), flush=True)
    return res


if __name__ == '__main__':
    budget = 900
    args = sys.argv[1:]
    if args and args[0].startswith('--budget='):
        budget = int(args[0].split('=')[1]); args = args[1:]
    for arg in args:
        m, n = map(int, arg.split(','))
        run_ratio(m, n, budget)
